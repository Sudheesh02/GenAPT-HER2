#!/usr/bin/env python3
"""Stage 2: Thermodynamic and Sequence Quality Filtering with ViennaRNA."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path
import RNA

RESCUE_DIR = Path(__file__).resolve().parents[1]
OUT_DIR = RESCUE_DIR / "generation"
LOG_PATH = RESCUE_DIR / "logs" / "rescue_pipeline.log"

MFE_CUTOFF = -10.0
ED_CUTOFF = 0.18
POLYU_MAX = 3
GC_MIN = 38.0
GC_MAX = 62.0


def log(msg: str) -> None:
    line = msg if msg.endswith("\n") else msg + "\n"
    print(line, end="", flush=True)
    with LOG_PATH.open("a") as fh:
        fh.write(line)


def analyze_sequence(seq: str, target_ss: str) -> dict:
    fc = RNA.fold_compound(seq)
    mfe_struct, mfe_dg = fc.mfe()
    _, ensemble_dg = fc.pf()
    ed = float(fc.ensemble_defect(mfe_struct))
    
    clean_target = target_ss.replace("&", "")
    target_ed = float(fc.ensemble_defect(clean_target)) if len(clean_target) == len(seq) else ed
    
    kT = 0.6163207754999999
    diff = (ensemble_dg - mfe_dg) / kT
    p_mfe = float(min(1.0, max(0.0, math.exp(diff) if diff < 50.0 else 1.0)))
    
    u_runs = [len(m) for m in re.findall(r"U+", seq)]
    poly_u = max(u_runs) if u_runs else 0
    gc = 100.0 * sum(b in "GC" for b in seq) / len(seq)
    
    fails = []
    if mfe_dg >= MFE_CUTOFF:
        fails.append(f"MFE:{mfe_dg:.1f}>={MFE_CUTOFF}")
    if ed > ED_CUTOFF:
        fails.append(f"ED:{ed:.3f}>{ED_CUTOFF}")
    if poly_u > POLYU_MAX:
        fails.append(f"polyU:{poly_u}>{POLYU_MAX}")
    if not (GC_MIN <= gc <= GC_MAX):
        fails.append(f"GC:{gc:.1f}%_out_of_{GC_MIN}-{GC_MAX}")
    
    return {
        "mfe_dg": round(mfe_dg, 2),
        "mfe_struct": mfe_struct,
        "ensemble_dg": round(ensemble_dg, 2),
        "ensemble_defect": round(ed, 4),
        "target_ensemble_defect": round(target_ed, 4),
        "p_mfe": round(p_mfe, 4),
        "poly_u": poly_u,
        "gc_pct": round(gc, 2),
        "vienna_pass": len(fails) == 0,
        "vienna_fails": fails,
    }


def main():
    log("=" * 70)
    log("FINAL RESCUE: STAGE 2 - VIENNARNA THERMODYNAMIC & SYNTHESIS GATING")
    log("=" * 70)
    log(f"Criteria: MFE < {MFE_CUTOFF} kcal/mol, ED <= {ED_CUTOFF}, polyU <= {POLYU_MAX}, GC {GC_MIN}-{GC_MAX}%")
    
    input_json = OUT_DIR / "raw_candidates.json"
    candidates = json.loads(input_json.read_text())
    log(f"Loaded {len(candidates)} raw candidates from {input_json}")
    
    evaluated = []
    survivors = []
    survivor_fasta = []
    
    for c in candidates:
        stats = analyze_sequence(c["sequence"], c["sec_struct"])
        c.update(stats)
        evaluated.append(c)
        if c["vienna_pass"]:
            survivors.append(c)
            survivor_fasta.append(
                f">{c['cand_id']} scaffold={c['scaffold']} MFE={c['mfe_dg']:.1f} ED={c['ensemble_defect']:.3f} GC={c['gc_pct']:.1f}%\n{c['sequence']}\n"
            )
    
    (OUT_DIR / "vienna_evaluated.json").write_text(json.dumps(evaluated, indent=2) + "\n")
    (OUT_DIR / "vienna_survivors.json").write_text(json.dumps(survivors, indent=2) + "\n")
    (OUT_DIR / "vienna_survivors.fasta").write_text("".join(survivor_fasta))
    
    log("\n" + "=" * 70)
    log(f"STAGE 2 COMPLETE: {len(survivors)} / {len(candidates)} candidates passed ViennaRNA gating")
    by_sc = {}
    for s in survivors:
        by_sc[s["scaffold"]] = by_sc.get(s["scaffold"], 0) + 1
    for k, v in sorted(by_sc.items()):
        log(f"  - {k}: {v} survivors")
    log("=" * 70 + "\n")


if __name__ == "__main__":
    main()
