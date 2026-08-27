#!/usr/bin/env python3
"""
Orthogonal Trajectory Interface & Contact Chemistry Analysis
for resc_chimera_kissing_seq20 (2.0 ns explicit solvent MD).
"""

import json
import os
import sys
from pathlib import Path
import numpy as np
import mdtraj as md
from mdtraj.core.element import Element

def fix_elements(top):
    elem_map = {
        'C': Element.getBySymbol('C'),
        'H': Element.getBySymbol('H'),
        'O': Element.getBySymbol('O'),
        'N': Element.getBySymbol('N'),
        'P': Element.getBySymbol('P'),
        'S': Element.getBySymbol('S'),
        'NA': Element.getBySymbol('Na'),
        'CL': Element.getBySymbol('Cl'),
    }
    for a in top.atoms:
        name = a.name.strip().upper()
        if name.startswith('CL'):
            a.element = elem_map['CL']
        elif name.startswith('NA'):
            a.element = elem_map['NA']
        elif name[0] in elem_map:
            a.element = elem_map[name[0]]
        elif len(name) > 1 and name[1] in elem_map and name[0].isdigit():
            a.element = elem_map[name[1]]

def run_orthogonal_analysis():
    md_dir = Path("/home/sudheesh02/bioe3/final_rescue/md/resc_chimera_kissing_seq20")
    top_gro = md_dir / "md_2ns.gro"
    traj_xtc = md_dir / "md_center.xtc"
    
    print(f"Loading trajectory from {traj_xtc} with topology {top_gro}...")
    traj = md.load(str(traj_xtc), top=str(top_gro))
    fix_elements(traj.topology)
    top = traj.topology
    n_frames = traj.n_frames
    times_ps = traj.time
    print(f"Loaded {n_frames} frames ({times_ps[0]} to {times_ps[-1]} ps).")
    
    # 1. Identify selections
    prot_idx = top.select("protein")
    # RNA selection: all non-protein, non-water, non-ion
    rna_idx = top.select("resname G U A C RA RG RC RU or (not protein and not water and not (name NA or name CL))")
    complex_idx = np.concatenate([prot_idx, rna_idx])
    
    print(f"Protein atoms: {len(prot_idx)}, RNA atoms: {len(rna_idx)}, Complex atoms: {len(complex_idx)}")
    
    # Extract sub-trajectories for SASA
    traj_prot = traj.atom_slice(prot_idx)
    traj_rna = traj.atom_slice(rna_idx)
    traj_complex = traj.atom_slice(complex_idx)
    
    # ----------------------------------------------------
    # TASK 1: BURIED SURFACE AREA (SASA) ACROSS 2.0 NS
    # ----------------------------------------------------
    print("Computing Shrake-Rupley SASA for Protein, RNA, and Complex...")
    sasa_prot_atom = md.shrake_rupley(traj_prot, probe_radius=0.14, mode='atom') # nm^2
    sasa_rna_atom = md.shrake_rupley(traj_rna, probe_radius=0.14, mode='atom')
    sasa_complex_atom = md.shrake_rupley(traj_complex, probe_radius=0.14, mode='atom')
    
    # Total SASA per frame in nm^2 and Å^2
    sasa_prot = np.sum(sasa_prot_atom, axis=1) * 100.0 # Å^2
    sasa_rna = np.sum(sasa_rna_atom, axis=1) * 100.0 # Å^2
    sasa_complex = np.sum(sasa_complex_atom, axis=1) * 100.0 # Å^2
    
    # Delta SASA = SASA_prot + SASA_rna - SASA_complex
    delta_sasa = sasa_prot + sasa_rna - sasa_complex # Total buried area in Å^2
    bsa_half = delta_sasa / 2.0 # Interface BSA (canonical definition)
    
    # Protein buried vs RNA buried
    sasa_prot_in_complex = np.sum(sasa_complex_atom[:, :len(prot_idx)], axis=1) * 100.0
    sasa_rna_in_complex = np.sum(sasa_complex_atom[:, len(prot_idx):], axis=1) * 100.0
    prot_buried = sasa_prot - sasa_prot_in_complex
    rna_buried = sasa_rna - sasa_rna_in_complex
    
    sasa_stats = {
        "initial_delta_sasa_A2": float(delta_sasa[0]),
        "mean_delta_sasa_A2": float(np.mean(delta_sasa)),
        "std_delta_sasa_A2": float(np.std(delta_sasa)),
        "min_delta_sasa_A2": float(np.min(delta_sasa)),
        "max_delta_sasa_A2": float(np.max(delta_sasa)),
        "final_delta_sasa_A2": float(delta_sasa[-1]),
        
        "initial_bsa_half_A2": float(bsa_half[0]),
        "mean_bsa_half_A2": float(np.mean(bsa_half)),
        "std_bsa_half_A2": float(np.std(bsa_half)),
        "final_bsa_half_A2": float(bsa_half[-1]),
        
        "initial_prot_sasa_A2": float(sasa_prot[0]),
        "mean_prot_sasa_A2": float(np.mean(sasa_prot)),
        "final_prot_sasa_A2": float(sasa_prot[-1]),
        
        "initial_rna_sasa_A2": float(sasa_rna[0]),
        "mean_rna_sasa_A2": float(np.mean(sasa_rna)),
        "final_rna_sasa_A2": float(sasa_rna[-1]),
        
        "initial_complex_sasa_A2": float(sasa_complex[0]),
        "mean_complex_sasa_A2": float(np.mean(sasa_complex)),
        "final_complex_sasa_A2": float(sasa_complex[-1]),
        
        "initial_prot_buried_A2": float(prot_buried[0]),
        "mean_prot_buried_A2": float(np.mean(prot_buried)),
        "final_prot_buried_A2": float(prot_buried[-1]),
        
        "initial_rna_buried_A2": float(rna_buried[0]),
        "mean_rna_buried_A2": float(np.mean(rna_buried)),
        "final_rna_buried_A2": float(rna_buried[-1]),
        
        # Windows: 0-500ps, 500-1000ps, 1000-1500ps, 1500-2000ps
        "window_0_500ps_delta_sasa_mean": float(np.mean(delta_sasa[:51])),
        "window_500_1000ps_delta_sasa_mean": float(np.mean(delta_sasa[50:101])),
        "window_1000_1500ps_delta_sasa_mean": float(np.mean(delta_sasa[100:151])),
        "window_1500_2000ps_delta_sasa_mean": float(np.mean(delta_sasa[150:])),
    }
    
    print(f"SASA Stats: Initial={sasa_stats['initial_delta_sasa_A2']:.1f} Å^2, Mean={sasa_stats['mean_delta_sasa_A2']:.1f}±{sasa_stats['std_delta_sasa_A2']:.1f} Å^2, Final={sasa_stats['final_delta_sasa_A2']:.1f} Å^2")
    print(f"Interface BSA (half): Initial={sasa_stats['initial_bsa_half_A2']:.1f} Å^2, Mean={sasa_stats['mean_bsa_half_A2']:.1f} Å^2, Final={sasa_stats['final_bsa_half_A2']:.1f} Å^2")
    
    # ----------------------------------------------------
    # TASK 2: INTERFACIAL HYDROGEN BONDS
    # ----------------------------------------------------
    print("Identifying interfacial hydrogen bonds across trajectory...")
    comp_top = traj_complex.topology
    
    # Robust H-bond detection:
    # 1. Using baker_hubbard
    # 2. Also comprehensive geometric search for D-H...A pairs
    # Let's find all D-H groups and Acceptors in complex
    # Donors: N, O with bonded H
    # Acceptors: N, O
    prot_comp_idx = set([i for i in range(len(prot_idx))])
    rna_comp_idx = set([i for i in range(len(prot_idx), len(complex_idx))])
    
    # Pre-identify polar hydrogen donor triplets (D, H)
    donor_triplets = [] # (d_idx, h_idx, is_prot)
    acceptors = [] # (a_idx, is_prot)
    
    for bond in comp_top.bonds:
        a1, a2 = bond.atom1, bond.atom2
        i1, i2 = a1.index, a2.index
        # Check D-H
        if a1.element.symbol in ['N', 'O'] and a2.element.symbol == 'H':
            is_p = (i1 in prot_comp_idx)
            donor_triplets.append((i1, i2, is_p))
        elif a2.element.symbol in ['N', 'O'] and a1.element.symbol == 'H':
            is_p = (i2 in prot_comp_idx)
            donor_triplets.append((i2, i1, is_p))
            
    for a in comp_top.atoms:
        if a.element.symbol in ['N', 'O']:
            is_p = (a.index in prot_comp_idx)
            acceptors.append((a.index, is_p))
            
    print(f"Identified {len(donor_triplets)} D-H groups and {len(acceptors)} potential acceptors.")
    
    # Build candidate interfacial pairs (D-H in prot & A in rna) OR (D-H in rna & A in prot)
    candidate_triplets = [] # (d_idx, h_idx, a_idx, d_is_prot)
    for d_i, h_i, d_is_p in donor_triplets:
        for a_i, a_is_p in acceptors:
            if d_is_p != a_is_p: # interfacial
                candidate_triplets.append((d_i, h_i, a_i, d_is_p))
                
    print(f"Total interfacial candidate D-H...A triplets: {len(candidate_triplets)}")
    
    # Compute distances D...A and H...A, and angle D-H...A
    # To be fast and memory efficient, evaluate per frame or chunked
    # Criteria: D...A <= 3.5 Å (0.35 nm), H...A <= 2.5 Å (0.25 nm), angle D-H-A >= 120 deg (2.094 rad)
    # Let's filter candidate pairs by computing min distance over trajectory first
    da_pairs = [(c[0], c[2]) for c in candidate_triplets]
    da_dists = md.compute_distances(traj_complex, da_pairs) # (n_frames, n_pairs)
    min_da_per_pair = np.min(da_dists, axis=0) # min distance over all frames
    
    # Keep triplets that come within 0.40 nm at least once
    close_mask = min_da_per_pair < 0.40
    filtered_triplets = [candidate_triplets[i] for i in range(len(candidate_triplets)) if close_mask[i]]
    print(f"Filtered to {len(filtered_triplets)} candidate triplets within 4.0 Å.")
    
    # Now compute exact H...A distance and D-H-A angle for filtered triplets
    hbond_records = {}
    n_hbonds_per_frame = np.zeros(n_frames, dtype=int)
    
    if filtered_triplets:
        ha_pairs = [(c[1], c[2]) for c in filtered_triplets]
        angles_triplets = [(c[0], c[1], c[2]) for c in filtered_triplets]
        
        ha_dists = md.compute_distances(traj_complex, ha_pairs) # nm
        angles = md.compute_angles(traj_complex, angles_triplets) # radians
        
        # Criteria: ha_dist <= 0.25 nm (2.5 Å) and angle >= 120 deg (2.094 rad) OR da_dist <= 0.35 nm and angle >= 120 deg
        da_sub_dists = da_dists[:, close_mask]
        
        hb_matrix = (da_sub_dists <= 0.35) & (angles >= (120.0 * np.pi / 180.0)) & (ha_dists <= 0.26)
        n_hbonds_per_frame = np.sum(hb_matrix, axis=1)
        
        for t_i, trip in enumerate(filtered_triplets):
            d_i, h_i, a_i, d_is_p = trip
            frames_active = hb_matrix[:, t_i]
            count = int(np.sum(frames_active))
            if count > 0:
                d_atom = comp_top.atom(d_i)
                a_atom = comp_top.atom(a_i)
                d_res = f"{d_atom.residue.name}{d_atom.residue.resSeq}"
                a_res = f"{a_atom.residue.name}{a_atom.residue.resSeq}"
                key = (d_res, d_atom.name, a_res, a_atom.name, d_is_p)
                
                if key not in hbond_records:
                    hbond_records[key] = {
                        "count": 0,
                        "frame_mask": np.zeros(n_frames, dtype=bool),
                        "d_res": d_res,
                        "d_atom": d_atom.name,
                        "a_res": a_res,
                        "a_atom": a_atom.name,
                        "d_is_prot": d_is_p,
                        "mean_dist_A": float(np.mean(da_sub_dists[frames_active, t_i]) * 10.0),
                        "mean_angle_deg": float(np.mean(angles[frames_active, t_i]) * 180.0 / np.pi),
                    }
                hbond_records[key]["count"] += count
                hbond_records[key]["frame_mask"] |= frames_active
                
    hbond_summary_list = []
    for key, data in hbond_records.items():
        occ_total = (np.sum(data["frame_mask"]) / n_frames) * 100.0
        occ_early = (np.sum(data["frame_mask"][:101]) / 101.0) * 100.0
        occ_late = (np.sum(data["frame_mask"][101:]) / 100.0) * 100.0
        
        prot_partner = data["d_res"] if data["d_is_prot"] else data["a_res"]
        rna_partner = data["a_res"] if data["d_is_prot"] else data["d_res"]
        
        hbond_summary_list.append({
            "donor": f"{data['d_res']}:{data['d_atom']}",
            "acceptor": f"{data['a_res']}:{data['a_atom']}",
            "donor_is_protein": bool(data["d_is_prot"]),
            "protein_partner": prot_partner,
            "rna_partner": rna_partner,
            "occupancy_pct": float(occ_total),
            "occupancy_0_1ns_pct": float(occ_early),
            "occupancy_1_2ns_pct": float(occ_late),
            "mean_dist_A": data["mean_dist_A"],
            "mean_angle_deg": data["mean_angle_deg"],
            "count": int(np.sum(data["frame_mask"]))
        })
        
    hbond_summary_list.sort(key=lambda x: x["occupancy_pct"], reverse=True)
    print(f"Total distinct interfacial H-bonds detected: {len(hbond_summary_list)}")
    for hb in hbond_summary_list[:15]:
        print(f"  {hb['donor']} -> {hb['acceptor']} | Occ: {hb['occupancy_pct']:.1f}% (0-1ns: {hb['occupancy_0_1ns_pct']:.1f}%, 1-2ns: {hb['occupancy_1_2ns_pct']:.1f}%) | d={hb['mean_dist_A']:.2f}Å, θ={hb['mean_angle_deg']:.1f}°")
        
    # ----------------------------------------------------
    # TASK 3: SALT BRIDGES & ELECTROSTATICS (Lys569, His542, Arg577)
    # ----------------------------------------------------
    print("Analyzing Salt Bridges / Electrostatic interactions for Lys569, His542, Arg577...")
    res_dict = {r.resSeq: r for r in top.residues if r.is_protein}
    
    rna_p_atoms = [a.index for a in top.atoms if a.index in rna_idx and a.name in ["P", "OP1", "OP2", "O1P", "O2P", "O5'", "O3'"]]
    rna_all_atoms = rna_idx
    
    electro_stats = {}
    target_basic = [
        (569, "Lys569", ["NZ"]),
        (542, "His542", ["ND1", "NE2", "CG", "CD2", "CE1"]),
        (577, "Arg577", ["NE", "NH1", "NH2", "CZ"]),
        (481, "Arg481", ["NE", "NH1", "NH2", "CZ"]),
        (493, "Lys493", ["NZ"]),
        (495, "Arg495", ["NE", "NH1", "NH2", "CZ"]),
    ]
    
    for res_num, res_label, sidechain_atom_names in target_basic:
        if res_num not in res_dict:
            continue
        r = res_dict[res_num]
        sc_atoms = [a.index for a in r.atoms if a.name in sidechain_atom_names]
        if not sc_atoms:
            sc_atoms = [a.index for a in r.atoms]
            
        pairs_p = []
        for a_sc in sc_atoms:
            for a_p in rna_p_atoms:
                pairs_p.append((a_sc, a_p))
        dists_p = md.compute_distances(traj, pairs_p)
        min_dists_p = np.min(dists_p, axis=1) * 10.0 # in Å
        
        pairs_all = []
        for a_sc in sc_atoms:
            for a_rna in rna_all_atoms:
                pairs_all.append((a_sc, a_rna))
        dists_all = md.compute_distances(traj, pairs_all)
        min_dists_all = np.min(dists_all, axis=1) * 10.0 # in Å
        
        dists_reshaped = dists_all.reshape(n_frames, len(sc_atoms), len(rna_all_atoms))
        min_over_sc = np.min(dists_reshaped, axis=1)
        closest_atom_idx_per_frame = [rna_all_atoms[np.argmin(min_over_sc[f])] for f in range(n_frames)]
        closest_res_per_frame = [top.atom(idx).residue.name + str(top.atom(idx).residue.resSeq) for idx in closest_atom_idx_per_frame]
        
        unique_rna_res, counts = np.unique(closest_res_per_frame, return_counts=True)
        top_interacting_rna = {str(k): float(v/n_frames*100.0) for k, v in sorted(zip(unique_rna_res, counts), key=lambda x: x[1], reverse=True)}
        
        # Closest phosphate residue per frame
        dists_p_reshaped = dists_p.reshape(n_frames, len(sc_atoms), len(rna_p_atoms))
        min_over_sc_p = np.min(dists_p_reshaped, axis=1)
        closest_p_idx_per_frame = [rna_p_atoms[np.argmin(min_over_sc_p[f])] for f in range(n_frames)]
        closest_p_res_per_frame = [top.atom(idx).residue.name + str(top.atom(idx).residue.resSeq) for idx in closest_p_idx_per_frame]
        unique_p_res, counts_p = np.unique(closest_p_res_per_frame, return_counts=True)
        top_phosphate_rna = {str(k): float(v/n_frames*100.0) for k, v in sorted(zip(unique_p_res, counts_p), key=lambda x: x[1], reverse=True)}
        
        occ_salt_bridge_3p5 = float(np.mean(min_dists_p < 3.5) * 100.0)
        occ_salt_bridge_4p0 = float(np.mean(min_dists_p < 4.0) * 100.0)
        occ_salt_bridge_5p0 = float(np.mean(min_dists_p < 5.0) * 100.0)
        
        occ_contact_3p5 = float(np.mean(min_dists_all < 3.5) * 100.0)
        occ_contact_4p0 = float(np.mean(min_dists_all < 4.0) * 100.0)
        occ_contact_5p0 = float(np.mean(min_dists_all < 5.0) * 100.0)
        
        electro_stats[res_label] = {
            "res_name": r.name,
            "res_num": res_num,
            "sc_atoms": sidechain_atom_names,
            "min_dist_phosphate_mean_A": float(np.mean(min_dists_p)),
            "min_dist_phosphate_std_A": float(np.std(min_dists_p)),
            "min_dist_phosphate_min_A": float(np.min(min_dists_p)),
            "min_dist_phosphate_max_A": float(np.max(min_dists_p)),
            "min_dist_phosphate_initial_A": float(min_dists_p[0]),
            "min_dist_phosphate_final_A": float(min_dists_p[-1]),
            
            "salt_bridge_occ_3p5_pct": occ_salt_bridge_3p5,
            "salt_bridge_occ_4p0_pct": occ_salt_bridge_4p0,
            "salt_bridge_occ_5p0_pct": occ_salt_bridge_5p0,
            
            "min_dist_all_rna_mean_A": float(np.mean(min_dists_all)),
            "min_dist_all_rna_std_A": float(np.std(min_dists_all)),
            "min_dist_all_rna_initial_A": float(min_dists_all[0]),
            "min_dist_all_rna_final_A": float(min_dists_all[-1]),
            "contact_occ_3p5_pct": occ_contact_3p5,
            "contact_occ_4p0_pct": occ_contact_4p0,
            "contact_occ_5p0_pct": occ_contact_5p0,
            
            "top_interacting_rna_residues": top_interacting_rna,
            "top_phosphate_rna_residues": top_phosphate_rna,
            "min_dist_p_time_series_A": [float(x) for x in min_dists_p],
            "min_dist_all_time_series_A": [float(x) for x in min_dists_all],
        }
        
    print(f"Lys569: Min Dist to Phosphate={electro_stats['Lys569']['min_dist_phosphate_mean_A']:.2f}±{electro_stats['Lys569']['min_dist_phosphate_std_A']:.2f}Å | Salt Bridge Occ (<4Å)={electro_stats['Lys569']['salt_bridge_occ_4p0_pct']:.1f}%")
    print(f"His542: Min Dist to RNA={electro_stats['His542']['min_dist_all_rna_mean_A']:.2f}±{electro_stats['His542']['min_dist_all_rna_std_A']:.2f}Å | Contact Occ (<4Å)={electro_stats['His542']['contact_occ_4p0_pct']:.1f}%")
    print(f"Arg577: Min Dist to RNA={electro_stats['Arg577']['min_dist_all_rna_mean_A']:.2f}±{electro_stats['Arg577']['min_dist_all_rna_std_A']:.2f}Å | Contact Occ (<4Å)={electro_stats['Arg577']['contact_occ_4p0_pct']:.1f}%")
    
    # ----------------------------------------------------
    # TASK 4: ATOMIC MINIMUM DISTANCE TIME SERIES (Pro557, Glu558, Phe573, etc.)
    # ----------------------------------------------------
    print("Analyzing atomic minimum distance time series for Pro557, Glu558, Phe573, Cys574, Val575, Ala576...")
    
    target_residues_dist = [
        (557, "Pro557"),
        (558, "Glu558"),
        (573, "Phe573"),
        (574, "Cys574"),
        (575, "Val575"),
        (576, "Ala576"),
        (542, "His542"),
        (569, "Lys569"),
        (577, "Arg577"),
    ]
    
    distance_stats = {}
    for res_num, res_label in target_residues_dist:
        if res_num not in res_dict:
            continue
        r = res_dict[res_num]
        r_atoms = [a.index for a in r.atoms]
        
        pairs = []
        for a_p in r_atoms:
            for a_rna in rna_all_atoms:
                pairs.append((a_p, a_rna))
                
        dists = md.compute_distances(traj, pairs)
        min_dists = np.min(dists, axis=1) * 10.0
        
        dists_reshaped = dists.reshape(n_frames, len(r_atoms), len(rna_all_atoms))
        min_over_r = np.min(dists_reshaped, axis=1)
        closest_atom_idx = [rna_all_atoms[np.argmin(min_over_r[f])] for f in range(n_frames)]
        closest_res = [top.atom(idx).residue.name + str(top.atom(idx).residue.resSeq) for idx in closest_atom_idx]
        unique_rna_res, counts = np.unique(closest_res, return_counts=True)
        top_interacting_rna = {str(k): float(v/n_frames*100.0) for k, v in sorted(zip(unique_rna_res, counts), key=lambda x: x[1], reverse=True)}
        
        distance_stats[res_label] = {
            "res_name": r.name,
            "res_num": res_num,
            "initial_dist_A": float(min_dists[0]),
            "final_dist_A": float(min_dists[-1]),
            "mean_dist_A": float(np.mean(min_dists)),
            "std_dist_A": float(np.std(min_dists)),
            "min_dist_A": float(np.min(min_dists)),
            "max_dist_A": float(np.max(min_dists)),
            
            "occ_3p5_pct": float(np.mean(min_dists < 3.5) * 100.0),
            "occ_4p0_pct": float(np.mean(min_dists < 4.0) * 100.0),
            "occ_4p5_pct": float(np.mean(min_dists < 4.5) * 100.0),
            "occ_5p0_pct": float(np.mean(min_dists < 5.0) * 100.0),
            
            "early_mean_dist_A (0-1ns)": float(np.mean(min_dists[:101])),
            "late_mean_dist_A (1-2ns)": float(np.mean(min_dists[101:])),
            "early_occ_4p0_pct": float(np.mean(min_dists[:101] < 4.0) * 100.0),
            "late_occ_4p0_pct": float(np.mean(min_dists[101:] < 4.0) * 100.0),
            
            "top_interacting_rna": top_interacting_rna,
            "time_series_A": [float(x) for x in min_dists]
        }
        
    for k in ["Pro557", "Glu558", "Phe573", "Cys574", "Val575", "Ala576"]:
        st = distance_stats[k]
        print(f"  {k}: Initial={st['initial_dist_A']:.2f}Å, Mean={st['mean_dist_A']:.2f}±{st['std_dist_A']:.2f}Å, Final={st['final_dist_A']:.2f}Å | Occ(<4Å)={st['occ_4p0_pct']:.1f}%")
        
    # ----------------------------------------------------
    # TASK 5: CENTER OF MASS & OVERALL STRUCTURAL DYNAMICS
    # ----------------------------------------------------
    print("Computing Center-of-Mass (COM) distances and RMSDs...")
    com_prot = md.compute_center_of_mass(traj_prot)
    com_rna = md.compute_center_of_mass(traj_rna)
    com_dist_nm = np.linalg.norm(com_prot - com_rna, axis=1)
    com_dist_A = com_dist_nm * 10.0
    
    prot_bb = top.select("protein and (name CA or name C or name N or name O)")
    rmsd_prot_bb = md.rmsd(traj, traj, 0, atom_indices=prot_bb) * 10.0
    
    rna_heavy = top.select("resname G U A C RA RG RC RU and not element H")
    rmsd_rna_heavy = md.rmsd(traj, traj, 0, atom_indices=rna_heavy) * 10.0
    
    complex_heavy = np.concatenate([prot_bb, rna_heavy])
    rmsd_complex = md.rmsd(traj, traj, 0, atom_indices=complex_heavy) * 10.0
    
    dynamics_stats = {
        "com_dist_initial_nm": float(com_dist_nm[0]),
        "com_dist_final_nm": float(com_dist_nm[-1]),
        "com_dist_mean_nm": float(np.mean(com_dist_nm)),
        "delta_com_nm": float(com_dist_nm[-1] - com_dist_nm[0]),
        
        "com_dist_initial_A": float(com_dist_A[0]),
        "com_dist_final_A": float(com_dist_A[-1]),
        "com_dist_mean_A": float(np.mean(com_dist_A)),
        "delta_com_A": float(com_dist_A[-1] - com_dist_A[0]),
        
        "rmsd_prot_bb_mean_A": float(np.mean(rmsd_prot_bb)),
        "rmsd_prot_bb_final_A": float(rmsd_prot_bb[-1]),
        
        "rmsd_rna_heavy_mean_A": float(np.mean(rmsd_rna_heavy)),
        "rmsd_rna_heavy_final_A": float(rmsd_rna_heavy[-1]),
        
        "rmsd_complex_mean_A": float(np.mean(rmsd_complex)),
        "rmsd_complex_final_A": float(rmsd_complex[-1]),
        
        "com_dist_time_series_nm": [float(x) for x in com_dist_nm],
        "rmsd_prot_time_series_A": [float(x) for x in rmsd_prot_bb],
        "rmsd_rna_time_series_A": [float(x) for x in rmsd_rna_heavy],
        "rmsd_complex_time_series_A": [float(x) for x in rmsd_complex],
    }
    
    print(f"COM Distance: Start = {dynamics_stats['com_dist_initial_nm']:.3f} nm ({dynamics_stats['com_dist_initial_A']:.2f} Å), End = {dynamics_stats['com_dist_final_nm']:.3f} nm ({dynamics_stats['com_dist_final_A']:.2f} Å)")
    print(f"Delta COM: {dynamics_stats['delta_com_nm']:.3f} nm ({dynamics_stats['delta_com_A']:.2f} Å)")
    
    # ----------------------------------------------------
    # TASK 6: SAVE JSON RESULTS FOR COMPILATION
    # ----------------------------------------------------
    full_results = {
        "candidate_id": "resc_chimera_kissing_seq20",
        "scaffold": "resc_chimera_kissing",
        "trajectory_frames": n_frames,
        "time_span_ps": [float(times_ps[0]), float(times_ps[-1])],
        "sasa_analysis": sasa_stats,
        "hbond_summary": hbond_summary_list,
        "n_hbonds_per_frame": [int(x) for x in n_hbonds_per_frame],
        "mean_hbonds": float(np.mean(n_hbonds_per_frame)),
        "final_hbonds": int(n_hbonds_per_frame[-1]),
        "initial_hbonds": int(n_hbonds_per_frame[0]),
        "electrostatic_analysis": electro_stats,
        "distance_analysis": distance_stats,
        "dynamics_analysis": dynamics_stats,
        "time_points_ps": [float(t) for t in times_ps],
        "delta_sasa_time_series_A2": [float(x) for x in delta_sasa],
        "prot_sasa_time_series_A2": [float(x) for x in sasa_prot],
        "rna_sasa_time_series_A2": [float(x) for x in sasa_rna],
        "complex_sasa_time_series_A2": [float(x) for x in sasa_complex]
    }
    
    out_json = md_dir / "orthogonal_trajectory_analysis.json"
    with open(out_json, "w") as f:
        json.dump(full_results, f, indent=2)
    print(f"Saved full orthogonal analysis JSON to {out_json}")

if __name__ == "__main__":
    run_orthogonal_analysis()
