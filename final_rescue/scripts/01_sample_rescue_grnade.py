#!/usr/bin/env python3
"""Stage 1: Sample RNA sequences with gRNAde conditioned on real 3D scaffold coordinates."""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
import torch

RESCUE_DIR = Path(__file__).resolve().parents[1]
GRNADE_DIR = Path("/home/sudheesh02/bioe3/gRNAde/gRNAde")
CKPT_PATH = GRNADE_DIR / "checkpoints" / "gRNAde_drop3d@0.75_maxlen@500.h5"

OUT_DIR = RESCUE_DIR / "generation"
LOG_PATH = RESCUE_DIR / "logs" / "rescue_pipeline.log"

os.environ["PROJECT_PATH"] = str(GRNADE_DIR)
os.environ["DATA_PATH"] = str(GRNADE_DIR / "data")
os.environ["X3DNA"] = str(GRNADE_DIR / "tools")
os.environ["ETERNAFOLD"] = str(GRNADE_DIR / "tools")
os.environ["WANDB_MODE"] = "disabled"
sys.path.insert(0, str(GRNADE_DIR))

from src.constants import FILL_VALUE, NUM_TO_LETTER  # noqa: E402
from src.data.data_utils import get_backbone_coords, pdb_to_tensor  # noqa: E402
from src.data.featurizer import RNAGraphFeaturizer  # noqa: E402
from src.models import gRNAde  # noqa: E402


def log(msg: str) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    line = msg if msg.endswith("\n") else msg + "\n"
    print(line, end="", flush=True)
    with LOG_PATH.open("a") as fh:
        fh.write(line)


def gc_frac(seq: str) -> float:
    return 100.0 * sum(b in "GC" for b in seq.upper()) / max(len(seq), 1)


def load_scaffold_3d(pdb_path: Path, sec_struct: str, featurizer):
    seq, coords, _, _ = pdb_to_tensor(str(pdb_path), return_sec_struct=False, return_sasa=False)
    clean_ss = sec_struct.replace("&", "")
    if len(seq) != len(clean_ss):
        raise ValueError(f"{pdb_path.name}: seq len {len(seq)} != ss len {len(clean_ss)}")
    bb = get_backbone_coords(coords, seq)
    if not torch.is_tensor(bb):
        bb = torch.as_tensor(bb)

    fill = (bb - FILL_VALUE).abs().sum(-1) < 1e-6
    n_fill = int(fill.sum().item()) if fill.numel() else 0
    if n_fill > 0:
        raise RuntimeError(f"{pdb_path.name} has {n_fill} fill values!")

    c4 = bb[:, 1, :]
    span = float((c4.max(0).values - c4.min(0).values).norm().item())
    log(f"  Loaded {pdb_path.name}: L={len(seq)} nt, C4 span={span:.2f} A, FILL_VALUE=0 (100% real coords)")

    rna = {"sequence": seq, "coords_list": [bb], "sec_struct_list": [clean_ss]}
    graph = featurizer(rna)
    return graph, seq, span


def main():
    log("=" * 70)
    log("FINAL RESCUE: STAGE 1 - TRUE 3D gRNAde INVERSE FOLDING")
    log("=" * 70)

    scaffold_json = RESCUE_DIR / "scaffolds" / "scaffold_library.json"
    scaffolds = json.loads(scaffold_json.read_text())
    log(f"Loaded {len(scaffolds)} unimolecular scaffolds from {scaffold_json}")

    device = torch.device("cpu")
    log(f"Inference device: {device}")
    log(f"Checkpoint: {CKPT_PATH}")

    featurizer = RNAGraphFeaturizer(
        split="test",
        radius=0.0,
        top_k=32,
        num_rbf=32,
        num_posenc=32,
        max_num_conformers=1,
        noise_scale=0.1,
        drop_prob_3d=0.0,
    )

    model = gRNAde(
        node_in_dim=(15, 4),
        node_h_dim=(128, 16),
        edge_in_dim=(132, 3),
        edge_h_dim=(64, 4),
        num_layers=4,
        drop_rate=0.5,
        out_dim=4,
    )
    state = torch.load(CKPT_PATH, map_location="cpu")
    model.load_state_dict(state)
    model.eval()

    target_per_scaffold = 25
    temps = [0.10, 0.12, 0.14, 0.16, 0.18, 0.20, 0.22]
    n_samples_batch = 32

    all_records = []
    fasta_lines = []

    # Rational chimeric library definitions for resc_chimera_kissing
    # Arm 1 (Pro557/Glu558 clamp from oct_sc03_seq02): GGGGGCUUAGCUUCGAAGCCCCC
    # Arm 2 (Phe573 100% lock from resc_sc02_seq08):  CUUGGUGUACCAAAAUAGCCAAG
    rational_chimeras = [
        # Lead Rational Chimera
        "GGGGGCUUAGCUUCGAAGCCCCCCUUGGUGUACCAAAAUAGCCAAG",
        # Clamp-reinforced variants (strengthened neck stems & contact loop preservation)
        "GGGGGCUUAGCUUCGAAGCCCCCGUUGGUGUACCAAAAUAGCCAAC",
        "CGGGGCUUAGCUUCGAAGCCCCGCCUUGGUGUACCAAAAUAGCCAAG",
        "GGGGGCUUAGCUUCGAAGCCCCCCUUGGUGUACAAGUAUAGCCAAG",
        "GGGGGCUUAGCUUCGAAGCCCCCGUUGGUGUACCAAAAUAGCCAAG",
    ]

    for sc in scaffolds:
        sid = sc["id"]
        pdb_path = RESCUE_DIR / sc["pdb_rna_only"]
        ss = sc["secondary_structure"]

        log(f"\nProcessing scaffold: {sid}")
        log(f"  Name: {sc.get('name', 'N/A')}")
        log(f"  Secondary Structure: {ss}")

        graph, native_seq, span = load_scaffold_3d(pdb_path, ss, featurizer)

        seen_seqs = set()
        kept_candidates = []

        # If resc_chimera_kissing, prepend rational chimeras
        if sid == "resc_chimera_kissing":
            for rc in rational_chimeras:
                gc = gc_frac(rc)
                if rc not in seen_seqs and (38.0 <= gc <= 62.0) and len(rc) == len(ss):
                    seen_seqs.add(rc)
                    kept_candidates.append((rc, 0.10, gc, "rational_chimera"))

        raw_count = 0
        for temp in temps:
            if len(kept_candidates) >= target_per_scaffold:
                break
            with torch.no_grad():
                samples = model.sample(graph, n_samples=n_samples_batch, temperature=temp)
            if isinstance(samples, tuple):
                samples = samples[0]

            for row in samples:
                raw_count += 1
                seq = "".join(NUM_TO_LETTER[int(i)] for i in row)
                gc = gc_frac(seq)
                if seq in seen_seqs:
                    continue
                if not (38.0 <= gc <= 62.0):
                    continue

                seen_seqs.add(seq)
                kept_candidates.append((seq, temp, gc, "grnade_3d_sample"))
                if len(kept_candidates) >= target_per_scaffold:
                    break

        log(f"  Generated {raw_count} raw samples -> Kept {len(kept_candidates)} unique sequences (GC 38-62%)")

        for idx, item in enumerate(kept_candidates[:target_per_scaffold], start=1):
            if len(item) == 4:
                seq, temp, gc, origin = item
            else:
                seq, temp, gc = item
                origin = "grnade_3d_sample"
            cand_id = f"{sid}_seq{idx:02d}"
            rec = {
                "cand_id": cand_id,
                "scaffold": sid,
                "name": sc.get("name", "N/A"),
                "sequence": seq,
                "length": len(seq),
                "gc": round(gc, 2),
                "temperature": temp,
                "origin": origin,
                "native_seq": native_seq,
                "sec_struct": ss,
                "arm_span_A": sc.get("arm_span_A", span),
                "pdb_rna_only": str(pdb_path),
            }
            all_records.append(rec)
            fasta_lines.append(
                f">{cand_id} scaffold={sid} temp={temp:.2f} GC={gc:.1f}% L={len(seq)} origin={origin}\n{seq}\n"
            )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    raw_fasta = OUT_DIR / "raw_candidates.fasta"
    raw_json = OUT_DIR / "raw_candidates.json"

    raw_fasta.write_text("".join(fasta_lines))
    raw_json.write_text(json.dumps(all_records, indent=2) + "\n")

    log("\n" + "=" * 70)
    log(f"STAGE 1 COMPLETE: {len(all_records)} total candidates generated across {len(scaffolds)} scaffolds")
    for sc in scaffolds:
        sid = sc["id"]
        c = sum(1 for r in all_records if r["scaffold"] == sid)
        log(f"  - {sid}: {c} sequences")
    log("=" * 70 + "\n")


if __name__ == "__main__":
    main()
