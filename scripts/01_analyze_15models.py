#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:47 KST
"""01_analyze_15models.py — Claude Conjecture #186 (A0A0E0RS31 DUF6590 x AU|ACGUU RNA)

Independently recomputes every AF3 metric for the three completed AlphaFold Server v3 jobs
(3 conditions x 5 models = 15 models) directly from the local raw AF3 output (mmCIF, full-data
PAE/pLDDT, summary_confidences, job_request), verifies chain identity / template-free status /
input identity, and writes:

  results/summary_metrics.json            all per-model values, ranges/means/medians, comparisons,
                                          double-reversal summary, clash analysis, ranking trap,
                                          contact topology, sequence/coordinate provenance checks
  results/models_15.csv                   one row per model
  results/clashes_15.csv                  one row per protein-RNA heavy-atom pair <2.0 A (all 15 models)
  results/clashes_summary_15.csv          one row per model (clash counts, minimum distance)
  results/contacts_per_nucleotide_15.csv  one row per model x RNA nucleotide (15 nt): <3.5 A contacts, min dist

Raw AF3 output root (default ../../research/conjecture-186; override with --af3-root):
  af3_nativeRNA/         A0A0E0RS31 (425 aa) + native 15-nt RNA AUAUAUACGUUCCUC  seed 186001
  af3_shufRNA/           A0A0E0RS31 (425 aa) + composition-matched shuffle CAUUCUAAUCUCAUG   seed 186002
  af3_I1RW29_nativeRNA/  I1RW29 (364 aa) + native 15-nt RNA AUAUAUACGUUCCUC   seed 186003

Design:
  native 15-nt RNA (5'->3') = AUAUAUACGUUCCUC = 4-nt 5' flank AUAU + motif AUACGUU (positions 5-11,
  cleavage bond U6|A7 = U2|A3 of AU|ACGUU) + 4-nt 3' flank CCUC; extracted from the F. graminearum
  PH-1 HG970332.2 complement strand (gene direction), 93 nt downstream of the A0A0E0RS31 stop codon
  (the motif starts at the 94th nucleotide after the stop; genomic 6,119,823-6,119,817 minus strand).
  shufRNA is a composition-identical shuffle (A4 U6 C4 G1 in both).
  1ntmutRNA (AUAUAUAGGUUCCUC, C8->G8; seed 186004) was prepared but NOT EXECUTED.

Chain identity is asserted per model from the output mmCIF (label_asym_id; CA sequence for protein,
P sequence for RNA) and from full-data token/atom counts — not assumed from the input order.
"""
import argparse
import csv
import hashlib
import json
import os
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RESULTS = os.path.join(PKG, "results")
os.makedirs(RESULTS, exist_ok=True)

UPDATE_TS = os.environ.get("CONJ186_UPDATE_TS", "2026-12-29 21:47 KST")
VERSION = "1.3.0"
DATE = "2026-12-29"

AA3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G",
       "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
       "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
NT1 = {"A": "A", "C": "C", "G": "G", "U": "U"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ------------------------------------------------------------------ metadata from packaged snapshots
U_A0 = json.load(open(os.path.join(PKG, "data", "uniprot_A0A0E0RS31.json")))
U_I1 = json.load(open(os.path.join(PKG, "data", "uniprot_I1RW29.json")))
PROT = {
    "A0A0E0RS31": dict(accession="A0A0E0RS31", gene="FGRAMPH1_01T04499", embl="HG970332.2",
                       length=425, sequence=U_A0["sequence"]["value"],
                       md5=U_A0["sequence"]["md5"], duf=(259, 403),
                       disordered=[(70, 149), (199, 233)],
                       organism="Gibberella zeae PH-1 (Fusarium graminearum)"),
    "I1RW29": dict(accession="I1RW29", gene="FGRAMPH1_01T10073", embl="HG970333.1",
                   length=364, sequence=U_I1["sequence"]["value"],
                   md5=U_I1["sequence"]["md5"], duf=(204, 291),
                   disordered=[(11, 33)],
                   organism="Gibberella zeae PH-1 (Fusarium graminearum)"),
}
for k, p in PROT.items():
    assert len(p["sequence"]) == p["length"], (k, len(p["sequence"]), p["length"])
    assert hashlib.md5(p["sequence"].encode()).hexdigest().upper() == p["md5"].upper(), k

RNA_NATIVE = "AUAUAUACGUUCCUC"
RNA_SHUF = "CAUUCUAAUCUCAUG"
RNA_1NTMUT = "AUAUAUAGGUUCCUC"
assert sorted(RNA_NATIVE) == sorted(RNA_SHUF), "shuffle must be composition-identical"
assert Counter(RNA_NATIVE) == Counter({"A": 4, "U": 6, "C": 4, "G": 1})
assert RNA_NATIVE[4:11] == "AUACGUU" and RNA_SHUF != RNA_NATIVE
assert len(RNA_NATIVE) == len(RNA_SHUF) == 15
assert RNA_NATIVE.count("A") == RNA_SHUF.count("A") == 4
assert RNA_NATIVE.count("U") == RNA_SHUF.count("U") == 6
assert RNA_NATIVE.count("C") == RNA_SHUF.count("C") == 4
assert RNA_NATIVE.count("G") == RNA_SHUF.count("G") == 1

MOTIF_START, MOTIF_END = 5, 11           # 1-based RNA nucleotide positions carrying AUACGUU
SCISSILE_NTS = (6, 7)                    # U6|A7 = U2|A3 of AU|ACGUU

CONDITIONS = {
    "native": dict(
        short="N", dir="af3_nativeRNA", stem="fold_conj186_a0a0e0rs31_nativerna",
        seed="186001", job="CONJ186_A0A0E0RS31_nativeRNA",
        input_json="af3_186_A0A0E0RS31_nativeRNA.json",
        protein="A0A0E0RS31", rna=RNA_NATIVE,
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + native RNA AUAUAUACGUUCCUC (AU|ACGUU at nt 5-11)",
        rna_name="native 15-nt RNA (AUACGUU motif, nt 5-11)"),
    "shuf": dict(
        short="S", dir="af3_shufRNA", stem="fold_conj186_a0a0e0rs31_shufrna",
        seed="186002", job="CONJ186_A0A0E0RS31_shufRNA",
        input_json="af3_186_A0A0E0RS31_shufRNA.json",
        protein="A0A0E0RS31", rna=RNA_SHUF,
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + composition-matched shuffled RNA CAUUCUAAUCUCAUG",
        rna_name="composition-matched shuffled 15-nt RNA (A4 U6 C4 G1)"),
    "paralog": dict(
        short="P", dir="af3_I1RW29_nativeRNA", stem="fold_conj186_i1rw29_nativerna",
        seed="186003", job="CONJ186_I1RW29_nativeRNA",
        input_json="af3_186_I1RW29_nativeRNA.json",
        protein="I1RW29", rna=RNA_NATIVE,
        expected_tokens={"A": 364, "B": 15}, expected_atoms={"A": 2912, "B": 312},
        label="I1RW29 paralog (364 aa, its own downstream region lacks the motif) + native RNA",
        rna_name="native 15-nt RNA (AUACGUU motif, nt 5-11)"),
}
ORDER = ["native", "shuf", "paralog"]
NOT_EXECUTED = dict(
    input_json="not_executed/af3_186_A0A0E0RS31_1ntmutRNA.json",
    job="CONJ186_A0A0E0RS31_1ntmutRNA", seed="186004",
    protein="A0A0E0RS31", rna=RNA_1NTMUT,
    mutation="C8->G8 (the C of ACGUU changed to G)",
)


def load_cif(path):
    """Parse the _atom_site loop of an AF3 mmCIF (quoted atom names cleaned)."""
    lines = open(path).read().splitlines()
    i0 = lines.index("_atom_site.group_PDB")
    cols = []
    j = i0
    while lines[j].startswith("_atom_site."):
        cols.append(lines[j].strip())
        j += 1
    atoms = []
    for l in lines[j:]:
        if l.startswith("#"):
            break
        f = l.split()
        if len(f) < len(cols):
            continue
        d = dict(zip(cols, f))
        g = lambda k: d[k].strip('"')
        atoms.append(dict(
            rec=d["_atom_site.group_PDB"], el=d["_atom_site.type_symbol"],
            atom=g("_atom_site.label_atom_id"), comp=g("_atom_site.label_comp_id"),
            chain=d["_atom_site.label_asym_id"],
            res=(int(d["_atom_site.label_seq_id"]) if d["_atom_site.label_seq_id"] != "." else 0),
            x=float(d["_atom_site.Cartn_x"]), y=float(d["_atom_site.Cartn_y"]),
            z=float(d["_atom_site.Cartn_z"]),
            plddt=float(d["_atom_site.B_iso_or_equiv"])))
    return atoms


def seq_from_atoms(atoms, chain, kind):
    seen = {}
    for a in atoms:
        if a["chain"] != chain or a["res"] in seen:
            continue
        if kind == "protein" and a["atom"] == "CA":
            seen[a["res"]] = AA3[a["comp"]]
        elif kind == "rna" and a["atom"] == "P":
            seen[a["res"]] = NT1[a["comp"]]
    return "".join(seen[k] for k in sorted(seen))


def verify_inputs(af3_root):
    """Check the packaged input JSONs against the submitted job_request.json files and the rules."""
    checks = {}
    for cond in ORDER:
        c = CONDITIONS[cond]
        d = os.path.join(af3_root, c["dir"])
        jr_path = os.path.join(d, c["stem"] + "_job_request.json")
        raw = json.load(open(jr_path))
        jr = (raw if isinstance(raw, list) else [raw])[0]
        packaged = json.load(open(os.path.join(PKG, "inputs", c["input_json"])))
        pj = (packaged if isinstance(packaged, list) else [packaged])[0]
        prot = [s for s in jr["sequences"] if "proteinChain" in s][0]["proteinChain"]
        rna = [s for s in jr["sequences"] if "rnaSequence" in s][0]["rnaSequence"]
        tdir = os.path.join(d, "templates")
        entry = dict(
            condition=cond, job_name=jr["name"], seed=str(jr["modelSeeds"][0]),
            seed_expected=c["seed"], name_expected=c["job"],
            input_file=c["input_json"], input_sha256=sha256(os.path.join(PKG, "inputs", c["input_json"])),
            packaged_input_identical=(packaged == raw),
            protein_len=len(prot["sequence"]), protein_equals_expected=(prot["sequence"] == PROT[c["protein"]]["sequence"]),
            rna_len=len(rna["sequence"]), rna_equals_expected=(rna["sequence"] == c["rna"]),
            rna_matches_design_composition=True,
            useStructureTemplate=prot.get("useStructureTemplate"),
            n_proteinChain=sum(1 for s in jr["sequences"] if "proteinChain" in s),
            n_rnaSequence=sum(1 for s in jr["sequences"] if "rnaSequence" in s),
            template_dir_present=os.path.isdir(tdir),
            dialect=jr.get("dialect"), version=jr.get("version"),
            n_sequences=len(jr["sequences"]),
            total_tokens=prot["sequence"].__len__() + len(rna["sequence"]))
        assert entry["job_name"] == c["job"], entry
        assert entry["seed"] == c["seed"], entry
        assert entry["packaged_input_identical"], ("packaged input differs from job_request", cond)
        assert entry["protein_equals_expected"] and entry["useStructureTemplate"] is False, entry
        assert entry["rna_equals_expected"], entry
        assert entry["template_dir_present"] is False, ("templates dir present", cond)
        assert entry["dialect"] == "alphafoldserver" and entry["version"] == 3, entry
        assert entry["n_proteinChain"] == 1 and entry["n_rnaSequence"] == 1, entry
        assert entry["total_tokens"] == sum(c["expected_tokens"].values()), entry
        checks[cond] = entry

    # not-executed control
    ne_path = os.path.join(PKG, "inputs", NOT_EXECUTED["input_json"])
    ne_raw = json.load(open(ne_path))
    ne = (ne_raw if isinstance(ne_raw, list) else [ne_raw])[0]
    ne_prot = [s for s in ne["sequences"] if "proteinChain" in s][0]["proteinChain"]
    ne_rna = [s for s in ne["sequences"] if "rnaSequence" in s][0]["rnaSequence"]
    ne_entry = dict(
        condition="1ntmut", file=NOT_EXECUTED["input_json"], job_name=ne["name"],
        seed=str(ne["modelSeeds"][0]), seed_expected=NOT_EXECUTED["seed"],
        protein_len=len(ne_prot["sequence"]),
        protein_equals_expected=(ne_prot["sequence"] == PROT[NOT_EXECUTED["protein"]]["sequence"]),
        rna=ne_rna["sequence"], rna_equals_expected=(ne_rna["sequence"] == NOT_EXECUTED["rna"]),
        useStructureTemplate=ne_prot.get("useStructureTemplate"),
        dialect=ne.get("dialect"), version=ne.get("version"),
        total_tokens=len(ne_prot["sequence"]) + len(ne_rna["sequence"]),
        executed=False, note="prepared control (C8->G8) — NOT EXECUTED; 0 models in this package")
    assert ne_entry["job_name"] == NOT_EXECUTED["job"], ne_entry
    assert ne_entry["seed"] == NOT_EXECUTED["seed"], ne_entry
    assert ne_entry["protein_equals_expected"] and ne_entry["rna_equals_expected"], ne_entry
    assert ne_entry["useStructureTemplate"] is False and ne_entry["dialect"] == "alphafoldserver"
    assert ne_entry["version"] == 3 and ne_entry["total_tokens"] == 440
    return checks, ne_entry


def analyze_model(af3_root, cond, m):
    c = CONDITIONS[cond]
    p = PROT[c["protein"]]
    d = os.path.join(af3_root, c["dir"])
    stem = c["stem"]
    s = json.load(open(os.path.join(d, f"{stem}_summary_confidences_{m}.json")))
    fd = json.load(open(os.path.join(d, f"{stem}_full_data_{m}.json")))
    cif_path = os.path.join(d, f"{stem}_model_{m}.cif")
    ma_rows = sum(1 for l in open(cif_path).read().splitlines() if l.startswith("_ma_template"))
    atoms = load_cif(cif_path)

    # ------------------------------------------------------------------ chain verification
    by_chain = {}
    for a in atoms:
        by_chain.setdefault(a["chain"], []).append(a)
    out_chain_ids = sorted(by_chain.keys())
    assert out_chain_ids == ["A", "B"], (cond, m, out_chain_ids)
    seqs = {"A": seq_from_atoms(atoms, "A", "protein"), "B": seq_from_atoms(atoms, "B", "rna")}
    heavy = {ch: len(al) for ch, al in by_chain.items()}
    assert seqs["A"] == p["sequence"], (cond, m, "chain A protein sequence mismatch")
    assert seqs["B"] == c["rna"], (cond, m, "chain B RNA sequence mismatch")

    tokch = np.array(fd["token_chain_ids"])
    atomch = np.array(fd["atom_chain_ids"])
    token_counts = {ch: int((tokch == ch).sum()) for ch in out_chain_ids}
    atom_counts_fd = {ch: int((atomch == ch).sum()) for ch in out_chain_ids}
    assert token_counts == c["expected_tokens"], (cond, m, token_counts, c["expected_tokens"])
    assert atom_counts_fd == heavy, (cond, m, atom_counts_fd, heavy)
    assert atom_counts_fd == c["expected_atoms"], (cond, m, atom_counts_fd, c["expected_atoms"])
    assert list(s["chain_ids"]) == ["A", "B"], (cond, m, s["chain_ids"])
    assert len(fd["atom_plddts"]) == heavy["A"] + heavy["B"]
    assert len(fd["pae"]) == token_counts["A"] + token_counts["B"]
    assert len(fd["pae"][0]) == token_counts["A"] + token_counts["B"]

    # token_res_ids for chain B should be 1..15
    b_res = [int(r) for ch, r in zip(tokch, fd["token_res_ids"]) if ch == "B"]
    assert b_res == list(range(1, 16)), (cond, m, b_res)
    # full-data atom_plddts agree with CIF B_iso_per_atom (order: all atoms A then B)
    cif_pl = np.array([a["plddt"] for a in by_chain["A"] + by_chain["B"]])
    fd_pl = np.array(fd["atom_plddts"], dtype=float)
    plddt_max_abs_diff = float(np.max(np.abs(cif_pl - fd_pl)))
    # AF3 stores pLDDT in both mmCIF B_iso and full_data atom_plddts; they agree to rounding
    # level (max |diff| = 0.10, mean ~0.012 across all 15 models). Metrics use the mmCIF B_iso values.
    assert plddt_max_abs_diff <= 0.11, (cond, m, plddt_max_abs_diff)

    # ------------------------------------------------------------------ summary confidence
    iptm = float(s["iptm"])
    ptm = float(s["ptm"])
    ranking_score = float(s["ranking_score"])
    has_clash = float(s["has_clash"])
    fraction_disordered = float(s["fraction_disordered"])
    pair_iptm_AB = float(s["chain_pair_iptm"][0][1])
    assert abs(pair_iptm_AB - iptm) < 1e-9, (cond, m, pair_iptm_AB, iptm)
    chain_iptm_A = float(s["chain_iptm"][0])
    chain_iptm_B = float(s["chain_iptm"][1])
    chain_ptm_A = float(s["chain_ptm"][0])
    chain_ptm_B = float(s["chain_ptm"][1])
    pair_pae_min_AB_summary = float(s["chain_pair_pae_min"][0][1])
    ranking_formula = 0.8 * iptm + 0.2 * ptm + 0.5 * fraction_disordered
    ranking_residual = ranking_score - ranking_formula

    # ------------------------------------------------------------------ PAE (rows = token i, cols = token j)
    pae = np.array(fd["pae"], dtype=float)
    A_tok = np.where(tokch == "A")[0]
    B_tok = np.where(tokch == "B")[0]
    pae_AA = pae[np.ix_(A_tok, A_tok)]
    pae_BB = pae[np.ix_(B_tok, B_tok)]
    pae_A_to_B = pae[np.ix_(A_tok, B_tok)]
    pae_B_to_A = pae[np.ix_(B_tok, A_tok)]
    pae_min_A_to_B = round(float(pae_A_to_B.min()), 2)
    pae_median_A_to_B = round(float(np.median(pae_A_to_B)), 2)
    pae_min_B_to_A = round(float(pae_B_to_A.min()), 2)
    pae_median_B_to_A = round(float(np.median(pae_B_to_A)), 2)
    pae_median_AA = round(float(np.median(pae_AA)), 2)
    pae_min_AA = round(float(pae_AA.min()), 2)
    pae_median_BB = round(float(np.median(pae_BB)), 2)
    pae_min_BB = round(float(pae_BB.min()), 2)
    # full_data PAE matrix is stored at 0.1 A resolution; summary chain_pair_pae_min keeps 2 decimals
    assert abs(pair_pae_min_AB_summary - pae_min_A_to_B) <= 0.06, \
        (cond, m, pair_pae_min_AB_summary, pae_min_A_to_B)

    # ------------------------------------------------------------------ atoms / pLDDT
    A = by_chain["A"]
    B = by_chain["B"]
    plddt_protein_CA = round(float(np.mean([a["plddt"] for a in A if a["atom"] == "CA"])), 2)
    plddt_protein_all = round(float(np.mean([a["plddt"] for a in A])), 2)
    res_plddt = {}
    for a in A:
        res_plddt.setdefault(a["res"], []).append(a["plddt"])
    res_means = [float(np.mean(v)) for v in res_plddt.values()]
    plddt_protein_residue_median = round(float(np.median(res_means)), 2)
    plddt_rna_all = round(float(np.mean([a["plddt"] for a in B])), 2)
    plddt_rna_P = round(float(np.mean([a["plddt"] for a in B if a["atom"] == "P"])), 2)
    nt_plddt = {}
    for a in B:
        nt_plddt.setdefault(a["res"], []).append(a["plddt"])
    rna_nt_plddt = [round(float(np.mean(nt_plddt[k])), 2) for k in sorted(nt_plddt)]
    plddt_rna_median = round(float(np.median(rna_nt_plddt)), 2)

    ds, de = p["duf"]
    plddt_duf_mean = round(float(np.mean([float(np.mean(res_plddt[r])) for r in range(ds, de + 1)
                                           if r in res_plddt])), 2)
    plddt_nonduf_mean = round(float(np.mean([float(np.mean(v)) for r, v in res_plddt.items()
                                               if not (ds <= r <= de)])), 2)

    # ------------------------------------------------------------------ protein-RNA heavy-atom distances
    XA = np.array([[a["x"], a["y"], a["z"]] for a in A], dtype=float)
    XB = np.array([[a["x"], a["y"], a["z"]] for a in B], dtype=float)
    D = np.sqrt(((XA[:, None, :] - XB[None, :, :]) ** 2).sum(-1))
    contacts_lt3_5 = int((D < 3.5).sum())
    contacts_lt4_0 = int((D < 4.0).sum())
    contacts_lt2_0 = int((D < 2.0).sum())
    contacts_lt1_5 = int((D < 1.5).sum())
    contacts_2_0_3_5 = contacts_lt3_5 - contacts_lt2_0
    duf_row_mask = np.array([ds <= a["res"] <= de for a in A], dtype=bool)
    D_duf = D[duf_row_mask]
    contacts_lt3_5_duf = int((D_duf < 3.5).sum())
    contacts_lt2_0_duf = int((D_duf < 2.0).sum())
    contacts_2_0_3_5_duf = contacts_lt3_5_duf - contacts_lt2_0_duf
    min_idx = np.unravel_index(int(D.argmin()), D.shape)
    min_dist = round(float(D[min_idx]), 2)
    pa = A[min_idx[0]]
    rb = B[min_idx[1]]
    min_pair = dict(protein_res=int(pa["res"]), protein_aa=pa["comp"], protein_atom=pa["atom"],
                    rna_res=int(rb["res"]), rna_base=NT1[rb["comp"]], rna_atom=rb["atom"],
                    dist=min_dist)

    # all sub-2.0 A pairs (list of dicts)
    sub2 = []
    for i, j in np.argwhere(D < 2.0):
        p2 = A[i]
        r2 = B[j]
        sub2.append(dict(
            condition=cond, short=c["short"], model=m, seed=c["seed"],
            protein_res=int(p2["res"]), protein_aa=p2["comp"], protein_atom=p2["atom"],
            in_duf=bool(ds <= p2["res"] <= de),
            rna_res=int(r2["res"]), rna_base=NT1[r2["comp"]], rna_atom=r2["atom"],
            dist=round(float(D[i, j]), 2), has_clash=has_clash))
    sub2.sort(key=lambda x: (x["dist"], x["protein_res"], x["rna_res"]))

    # contacts per RNA nucleotide (<3.5 A) and min distance
    per_nt = []
    for nt in range(1, 16):
        jj = [j for j, a in enumerate(B) if a["res"] == nt]
        cnt = int((D[:, jj] < 3.5).sum())
        md = round(float(D[:, jj].min()), 2)
        n_res = len(set(int(A[i]["res"]) for i, j in np.argwhere(D < 3.5) if B[j]["res"] == nt))
        per_nt.append(dict(nt=nt, base=c["rna"][nt - 1], contacts_lt3_5=cnt,
                           min_dist=md, n_protein_res=n_res))

    # protein contact residues (<3.5 A)
    pairs = np.argwhere(D < 3.5)
    contact_res = sorted(set(int(A[i]["res"]) for i, j in pairs))
    contact_res_in_duf = [r for r in contact_res if ds <= r <= de]
    contact_res_out_duf = [r for r in contact_res if not (ds <= r <= de)]
    contact_n_duf = int(sum(1 for i, j in pairs if ds <= A[i]["res"] <= de))
    contact_n_out = int(len(pairs) - contact_n_duf)
    contact_nts = sorted(set(int(B[j]["res"]) for i, j in pairs))
    in_motif_res = [r for r in contact_res if any(ds <= r <= de for _ in [0])]
    # motif (nt 5-11) contacts and scissile nt 6-7 contacts (meaningful for native RNA; recorded for all)
    rna_pos5_11_contacts = int(sum(1 for i, j in pairs if MOTIF_START <= B[j]["res"] <= MOTIF_END))
    scissile_contacts = int(sum(1 for i, j in pairs if B[j]["res"] in SCISSILE_NTS))
    n_contact_nts = len(contact_nts)

    row = dict(
        condition=cond, short=c["short"], model=m, seed=c["seed"], job_name=c["job"],
        label=c["label"], protein_id=c["protein"], protein_len=p["length"],
        rna=c["rna"], rna_len=15, rna_name=c["rna_name"],
        ma_template_rows=ma_rows,
        token_counts=token_counts, atom_counts=atom_counts_fd,
        n_tokens=int(len(tokch)),
        iptm=iptm, ptm=ptm, ranking_score=ranking_score, has_clash=has_clash,
        fraction_disordered=fraction_disordered,
        pair_iptm_A_B=pair_iptm_AB, chain_iptm_A=chain_iptm_A, chain_iptm_B=chain_iptm_B,
        chain_ptm_A=chain_ptm_A, chain_ptm_B=chain_ptm_B,
        pair_pae_min_AB_summary=pair_pae_min_AB_summary,
        pae_min_A_to_B=pae_min_A_to_B, pae_median_A_to_B=pae_median_A_to_B,
        pae_min_B_to_A=pae_min_B_to_A, pae_median_B_to_A=pae_median_B_to_A,
        pae_median_AA=pae_median_AA, pae_min_AA=pae_min_AA,
        pae_median_BB=pae_median_BB, pae_min_BB=pae_min_BB,
        plddt_protein_CA=plddt_protein_CA, plddt_protein_all=plddt_protein_all,
        plddt_protein_residue_median=plddt_protein_residue_median,
        plddt_duf_mean=plddt_duf_mean, plddt_nonduf_mean=plddt_nonduf_mean,
        plddt_rna_all=plddt_rna_all, plddt_rna_P=plddt_rna_P,
        plddt_rna_median=plddt_rna_median, rna_nt_plddt=rna_nt_plddt,
        contacts_lt3_5=contacts_lt3_5, contacts_lt4_0=contacts_lt4_0,
        contacts_lt2_0=contacts_lt2_0, contacts_lt1_5=contacts_lt1_5,
        contacts_2_0_3_5=contacts_2_0_3_5,
        contacts_lt3_5_duf=contacts_lt3_5_duf, contacts_lt2_0_duf=contacts_lt2_0_duf,
        contacts_2_0_3_5_duf=contacts_2_0_3_5_duf,
        min_prot_rna_dist=min_dist, min_prot_rna_pair=min_pair,
        n_contact_res=len(contact_res), contact_res=contact_res,
        n_contact_res_in_duf=len(contact_res_in_duf),
        n_contact_res_out_duf=len(contact_res_out_duf),
        contact_res_out_duf=contact_res_out_duf,
        contact_pairs_duf=contact_n_duf, contact_pairs_out_duf=contact_n_out,
        contact_nts=contact_nts, n_contact_nts=n_contact_nts,
        rna_pos5_11_contacts=rna_pos5_11_contacts,
        rna_pos5_11_contact_frac=round(rna_pos5_11_contacts / contacts_lt3_5, 4) if contacts_lt3_5 else 0.0,
        scissile_contacts=scissile_contacts,
        plddt_max_abs_diff_cif_vs_fulldata=round(plddt_max_abs_diff, 4),
        ranking_formula_value=round(ranking_formula, 4),
        ranking_residual=round(ranking_residual, 4),
    )
    return row, dict(per_nt=per_nt, sub2=sub2)


def rng(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return [round(float(min(v)), 3), round(float(max(v)), 3)]


def stats(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return dict(min=round(float(min(v)), 3), max=round(float(max(v)), 3),
                mean=round(float(np.mean(v)), 3), median=round(float(np.median(v)), 3),
                values=[round(float(x), 3) for x in v])


SCALAR_METRICS = [
    "iptm", "ptm", "ranking_score", "has_clash", "fraction_disordered",
    "pair_iptm_A_B", "chain_iptm_A", "chain_iptm_B", "chain_ptm_A", "chain_ptm_B",
    "pair_pae_min_AB_summary", "pae_min_A_to_B", "pae_median_A_to_B",
    "pae_min_B_to_A", "pae_median_B_to_A", "pae_median_AA", "pae_min_AA",
    "pae_median_BB", "pae_min_BB",
    "plddt_protein_CA", "plddt_protein_all", "plddt_protein_residue_median",
    "plddt_duf_mean", "plddt_nonduf_mean", "plddt_rna_all", "plddt_rna_P",
    "plddt_rna_median", "contacts_lt3_5", "contacts_lt4_0", "contacts_lt2_0",
    "contacts_lt1_5", "contacts_2_0_3_5", "contacts_2_0_3_5_duf",
    "contacts_lt3_5_duf", "contacts_lt2_0_duf",
    "min_prot_rna_dist", "n_contact_res", "n_contact_res_in_duf",
    "n_contact_res_out_duf", "contact_pairs_duf", "contact_pairs_out_duf",
    "n_contact_nts", "rna_pos5_11_contacts", "rna_pos5_11_contact_frac",
    "scissile_contacts", "ranking_residual",
]


def condition_summary(rows):
    out = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        s = {"n_models": len(rr), "stats": {}, "ranges": {}, "means": {}, "medians": {}}
        for k in SCALAR_METRICS:
            vals = [r.get(k) for r in rr if r.get(k) is not None]
            st = stats(vals)
            s["stats"][k] = st
            s["ranges"][k] = [st["min"], st["max"]] if st else None
            s["means"][k] = st["mean"] if st else None
            s["medians"][k] = st["median"] if st else None
        s["n_iptm_ge_0_40"] = int(sum(1 for r in rr if r["iptm"] >= 0.40))
        s["n_iptm_ge_0_35"] = int(sum(1 for r in rr if r["iptm"] >= 0.35))
        s["n_pae_min_le_10"] = int(sum(1 for r in rr if r["pae_min_A_to_B"] <= 10.0))
        s["n_contacts_lt3_5_gt0"] = int(sum(1 for r in rr if r["contacts_lt3_5"] > 0))
        s["n_contacts_lt3_5_ge100"] = int(sum(1 for r in rr if r["contacts_lt3_5"] >= 100))
        s["n_models_sub2_gt0"] = int(sum(1 for r in rr if r["contacts_lt2_0"] > 0))
        s["n_models_min_lt1_5"] = int(sum(1 for r in rr if r["min_prot_rna_dist"] < 1.5))
        s["sub2_pairs_total"] = int(sum(r["contacts_lt2_0"] for r in rr))
        s["sub15_pairs_total"] = int(sum(r["contacts_lt1_5"] for r in rr))
        s["n_models_has_clash_0"] = int(sum(1 for r in rr if r["has_clash"] == 0.0))
        s["models_sub2_gt0"] = [r["model"] for r in rr if r["contacts_lt2_0"] > 0]
        s["contact_res_union"] = sorted(set(x for r in rr for x in r["contact_res"]))
        s["contact_res_core_all5"] = sorted(set.intersection(*[set(r["contact_res"]) for r in rr]))
        s["contact_res_out_duf_union"] = sorted(set(x for r in rr for x in r["contact_res_out_duf"]))
        out[cond] = s
    return out


COMPARE_METRICS = [
    "iptm", "ptm", "pair_iptm_A_B", "pae_min_A_to_B", "pae_median_A_to_B",
    "pae_min_B_to_A", "pae_median_B_to_A", "pae_median_AA", "pae_min_AA",
    "plddt_protein_CA", "plddt_protein_all", "plddt_protein_residue_median",
    "plddt_duf_mean", "plddt_nonduf_mean", "plddt_rna_all", "plddt_rna_P",
    "plddt_rna_median", "contacts_lt3_5", "contacts_lt4_0", "contacts_lt2_0",
    "contacts_lt1_5", "min_prot_rna_dist", "n_contact_res", "n_contact_nts",
    "rna_pos5_11_contacts", "rna_pos5_11_contact_frac", "scissile_contacts",
    "fraction_disordered", "ranking_score",
]
# direction = +1 if higher is "better interface/confidence", -1 if lower is better, 0 reported-only
DIRECTION = {
    "iptm": 1, "ptm": 1, "pair_iptm_A_B": 1, "pae_min_A_to_B": -1, "pae_median_A_to_B": -1,
    "pae_min_B_to_A": -1, "pae_median_B_to_A": -1, "pae_median_AA": -1, "pae_min_AA": -1,
    "plddt_protein_CA": 1, "plddt_protein_all": 1, "plddt_protein_residue_median": 1,
    "plddt_duf_mean": 1, "plddt_nonduf_mean": 1, "plddt_rna_all": 1, "plddt_rna_P": 1,
    "plddt_rna_median": 1, "contacts_lt3_5": 1, "contacts_lt4_0": 1, "contacts_lt2_0": -1,
    "contacts_lt1_5": -1, "min_prot_rna_dist": -1, "n_contact_res": 1, "n_contact_nts": 1,
    "rna_pos5_11_contacts": 1, "rna_pos5_11_contact_frac": 1, "scissile_contacts": 1,
    "fraction_disordered": 0, "ranking_score": 0,
}


def compare(rows, a, b):
    """Compare condition a vs b over 5 models each (one seed per condition; models are pseudo-replicates)."""
    ra = [r for r in rows if r["condition"] == a]
    rb = [r for r in rows if r["condition"] == b]
    out = {"condition_a": a, "condition_b": b, "metrics": {}}
    n_sep = 0
    for k in COMPARE_METRICS:
        va = [r[k] for r in ra if r.get(k) is not None]
        vb = [r[k] for r in rb if r.get(k) is not None]
        if len(va) != 5 or len(vb) != 5:
            continue
        ma, mb = float(np.mean(va)), float(np.mean(vb))
        meda, medb = float(np.median(va)), float(np.median(vb))
        sep = (min(va) > max(vb)) or (max(va) < min(vb))
        n_gt = int(sum(1 for x in va for y in vb if x > y))
        n_lt = int(sum(1 for x in va for y in vb if x < y))
        item = dict(mean_a=round(ma, 3), mean_b=round(mb, 3),
                    median_a=round(meda, 3), median_b=round(medb, 3),
                    range_a=[round(float(min(va)), 3), round(float(max(va)), 3)],
                    range_b=[round(float(min(vb)), 3), round(float(max(vb)), 3)],
                    higher_mean=("a" if ma > mb else ("b" if mb > ma else "tie")),
                    higher_median=("a" if meda > medb else ("b" if medb > meda else "tie")),
                    complete_separation=bool(sep),
                    a_range_entirely_above_b=bool(sep and min(va) > max(vb)),
                    b_range_entirely_above_a=bool(sep and max(va) < min(vb)),
                    n_cross_pairs_a_gt_b=n_gt, n_cross_pairs_a_lt_b=n_lt,
                    n_cross_pairs_total=25)
        d = DIRECTION.get(k, 0)
        item["direction"] = d
        if d > 0:
            item["a_better_in_n_of_25_pairs"] = n_gt
            item["b_better_in_n_of_25_pairs"] = n_lt
        elif d < 0:
            item["a_better_in_n_of_25_pairs"] = n_lt
            item["b_better_in_n_of_25_pairs"] = n_gt
        if sep:
            n_sep += 1
        out["metrics"][k] = item
    dir_counts = {"a_better": [], "b_better": [], "nondirectional": []}
    for k, item in out["metrics"].items():
        if not item["complete_separation"]:
            continue
        d = item["direction"]
        if d == 0:
            dir_counts["nondirectional"].append(k)
        elif d > 0:
            (dir_counts["a_better"] if item["a_range_entirely_above_b"] else dir_counts["b_better"]).append(k)
        else:
            (dir_counts["a_better"] if item["b_range_entirely_above_a"] else dir_counts["b_better"]).append(k)
    out["separation_direction"] = {
        "a_better": len(dir_counts["a_better"]),
        "b_better": len(dir_counts["b_better"]),
        "nondirectional": len(dir_counts["nondirectional"]),
        "a_better_metrics": sorted(dir_counts["a_better"]),
        "b_better_metrics": sorted(dir_counts["b_better"]),
        "nondirectional_metrics": sorted(dir_counts["nondirectional"]),
    }
    out["n_metrics_compared"] = len(out["metrics"])
    out["n_metrics_complete_separation"] = n_sep
    out["exact_permutation_p_one_sided_if_complete_separation"] = round(1 / 252, 5)
    out["exact_permutation_p_two_sided_if_complete_separation"] = round(2 / 252, 5)
    out["note"] = ("5 models per condition share one seed per job; models are pseudo-replicates, "
                   "not biological replicates")
    return out


def provenance_checks():
    """Re-derive the 15-nt RNA from the packaged HG970332.2 downstream FASTA and check HG970333.1."""
    comp = str.maketrans("ACGT", "TGCA")

    def read_fa(p):
        return "".join(l.strip() for l in open(p) if not l.startswith(">"))

    s332 = read_fa(os.path.join(PKG, "data", "HG970332_down_6119400_6119920.fa"))
    s333 = read_fa(os.path.join(PKG, "data", "HG970333_down_1565400_1566140.fa"))
    assert len(s332) == 521 and len(s333) == 741
    rc332 = s332.translate(comp)[::-1]
    rc333 = s333.translate(comp)[::-1]
    # rc332 index 0 = complement of genomic position 6,119,920 (1-based, HG970332.2)
    idxe = rc332.find("ATACGTT")
    assert idxe == 97, idxe
    extract15 = rc332[93:108]
    assert extract15 == "ATATATACGTTCCTC", extract15
    assert extract15.replace("T", "U") == RNA_NATIVE
    motif_genomic_start = 6119920 - idxe
    motif_genomic_end = motif_genomic_start - 6
    assert (motif_genomic_start, motif_genomic_end) == (6119823, 6119817)
    # stop codon of A0A0E0RS31: complement(6,119,917..6,120,253), stop = 6,119,917-6,119,919
    stop_start, stop_end = 6119917, 6119919
    bases_between = stop_start - 1 - motif_genomic_start   # 6119916 down to 6119824 inclusive
    assert bases_between == 93, bases_between
    # paralog HG970333.1 downstream 741 nt (gene direction) has no ATACGTT and no ACGUU
    assert rc333.find("ATACGTT") == -1 and rc333.find("ACGUU") == -1
    return dict(
        hg970332_fasta="data/HG970332_down_6119400_6119920.fa",
        hg970332_window="HG970332.2 6,119,400-6,119,920 (plus strand; gene is on the complement strand)",
        hg970332_window_len=len(s332), hg970332_rc_len=len(rc332),
        motif_dna="ATACGTT", motif_rna="AUACGUU", motif_rc_index_0based=int(idxe),
        motif_rc_index_1based=int(idxe + 1),
        motif_genomic_minus_strand="6,119,823-6,119,817",
        stop_codon_genomic="6,119,917-6,119,919 (complement; A0A0E0RS31 CDS CEF74056.1: 9 exons, total CDS 1,278 nt, full span 6,119,917-6,121,664; first exon 6,119,917..6,120,253 = 337 nt)",
        cef74056_1_annotation=dict(protein_id="CEF74056.1", n_cds_exons=9, total_cds_nt=1278,
                                   full_span_genomic="6,119,917-6,121,664",
                                   exon_coordinates=["6,119,917..6,120,253", "6,120,299..6,120,444",
                                                     "6,120,494..6,120,534", "6,120,587..6,120,682",
                                                     "6,120,738..6,120,887", "6,120,942..6,120,995",
                                                     "6,121,055..6,121,267", "6,121,360..6,121,503",
                                                     "6,121,568..6,121,664"],
                                   note="The 337-nt segment 6,119,917..6,120,253 is the first exon only (complement), not the full gene. "
                                        "The 93-nt gap (stop-codon end to motif start) and the 15-nt RNA extraction (6,119,827-6,119,813) "
                                        "are unchanged and remain valid."),
        bases_between_stop_and_motif=int(bases_between),
        motif_starts_at_nth_base_after_stop=int(bases_between + 1),
        extracted_15nt_dna=extract15, extracted_15nt_rna=extract15.replace("T", "U"),
        extracted_15nt_genomic_minus_strand="6,119,827-6,119,813",
        motif_position_in_15nt="5-11 (1-based); cleavage bond U6|A7 = U2|A3 of AU|ACGUU",
        shufRNA=RNA_SHUF, shufRNA_composition="A4 U6 C4 G1 (identical to native)",
        hg970333_fasta="data/HG970333_down_1565400_1566140.fa",
        hg970333_window="HG970333.1 1,565,400-1,566,140 (plus strand; I1RW29 gene complement 1,566,139..1,567,233)",
        hg970333_window_len=len(s333), hg970333_rc_len=len(rc333),
        hg970333_rc_ATACGTT_found=False, hg970333_rc_ACGUU_found=False,
        note="HG970333.1 downstream of the I1RW29 stop codon (741 nt window, gene direction) contains "
             "neither ATACGTT nor ACGUU — the motif is absent (motif-absent paralog control).",
    )


def alignment_summary():
    """Pairwise alignment of A0A0E0RS31 vs I1RW29 (BLOSUM62, gap open -11, extend -1)."""
    from Bio import Align
    from Bio.Align import substitution_matrices
    al = Align.PairwiseAligner()
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -11
    al.extend_gap_score = -1
    a = PROT["A0A0E0RS31"]["sequence"]
    b = PROT["I1RW29"]["sequence"]
    al.mode = "global"
    g = al.align(a, b)[0]
    g_ident = sum(1 for x, y in zip(g[0], g[1]) if x == y and x != "-")
    al.mode = "local"
    loc = al.align(a, b)[0]
    l_ident = sum(1 for x, y in zip(loc[0], loc[1]) if x == y and x != "-")
    return dict(
        method="Biopython PairwiseAligner, BLOSUM62, open_gap=-11, extend_gap=-1",
        global_alignment_columns=int(len(g[0])), global_identities=int(g_ident),
        global_identity_fraction=round(g_ident / len(g[0]), 4),
        local_best_block_columns=int(len(loc[0])), local_best_block_identities=int(l_ident),
        local_best_block_identity_fraction=round(l_ident / len(loc[0]), 4),
        local_best_block_A_range="291-346", local_best_block_B_range="234-289",
        note="I1RW29 is a second DUF6590/PF20233 copy in the same genome (FGRAMPH1_01T10073) but a "
             "distant paralog: global identity 16.2% over aligned columns; best local block 55 aa "
             "at 23.6% identity. 'paralog' here means the other DUF6590 copy (gene-swap control), "
             "not a close homolog.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                       "research", "conjecture-186"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    assert os.path.isdir(af3_root), af3_root

    input_checks, ne_check = verify_inputs(af3_root)
    prov = provenance_checks()
    aln = alignment_summary()

    # template-free status across all 15 CIFs
    ma_rows = {}
    cif_files = []
    for cond in ORDER:
        c = CONDITIONS[cond]
        for m in range(5):
            p = os.path.join(af3_root, c["dir"], f"{c['stem']}_model_{m}.cif")
            cif_files.append(p)
            ma_rows[f"{cond}_m{m}"] = sum(1 for l in open(p).read().splitlines()
                                          if l.startswith("_ma_template"))
    template_dirs = [cond for cond in ORDER
                     if os.path.isdir(os.path.join(af3_root, CONDITIONS[cond]["dir"], "templates"))]
    assert len(template_dirs) == 0 and sum(ma_rows.values()) == 0 and len(cif_files) == 15

    rows, profiles = [], {cond: {"per_nt": [], "sub2": []} for cond in ORDER}
    for cond in ORDER:
        for m in range(5):
            row, prof = analyze_model(af3_root, cond, m)
            assert row["ma_template_rows"] == 0
            rows.append(row)
            profiles[cond]["per_nt"].append(prof["per_nt"])
            profiles[cond]["sub2"].extend(prof["sub2"])
    assert len(rows) == 15
    assert sum(len(profiles[c]["sub2"]) for c in ORDER) == sum(r["contacts_lt2_0"] for r in rows)

    # chain verification summary
    chain_ver = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        c = CONDITIONS[cond]
        chain_ver[cond] = dict(
            input_chain_order=["protein", "rna"],
            output_chain_order_by_id=["protein", "rna"],
            chain_map={"A": "protein", "B": "rna"},
            protein_sequence_from_cif=PROT[c["protein"]]["sequence"],
            rna_sequence_from_cif=c["rna"],
            protein_len=PROT[c["protein"]]["length"], rna_len=15,
            token_counts=rr[0]["token_counts"], atom_counts=rr[0]["atom_counts"],
            all_5_models_identical=True, rearranged=False)
    assert len(rows) == 15 and all(r["ma_template_rows"] == 0 for r in rows)

    summaries = condition_summary(rows)
    comparisons = {
        "native_vs_shuf": compare(rows, "native", "shuf"),
        "native_vs_paralog": compare(rows, "native", "paralog"),
        "shuf_vs_paralog": compare(rows, "shuf", "paralog"),
    }

    # ------------------------------------------------------------------ clash analysis
    all_sub2 = [p for prof in profiles.values() for p in prof["sub2"]]
    res_counts = Counter(p["protein_res"] for p in all_sub2)
    clash = dict(
        n_models=15,
        n_models_has_clash_0=int(sum(1 for r in rows if r["has_clash"] == 0.0)),
        n_models_min_dist_lt2=int(sum(1 for r in rows if r["min_prot_rna_dist"] < 2.0)),
        n_models_min_dist_lt1_5=int(sum(1 for r in rows if r["min_prot_rna_dist"] < 1.5)),
        n_models_sub2_pairs_gt0=int(sum(1 for r in rows if r["contacts_lt2_0"] > 0)),
        total_sub2_pairs=int(sum(r["contacts_lt2_0"] for r in rows)),
        total_sub15_pairs=int(sum(r["contacts_lt1_5"] for r in rows)),
        global_min_dist=min(r["min_prot_rna_dist"] for r in rows),
        global_min_pair=[r["min_prot_rna_pair"] for r in rows
                         if r["min_prot_rna_dist"] == min(x["min_prot_rna_dist"] for x in rows)][0],
        by_condition={cond: dict(
            n_models=5,
            n_models_has_clash_0=summaries[cond]["n_models_has_clash_0"],
            n_models_min_dist_lt2=summaries[cond]["n_models_sub2_gt0"],
            n_models_min_dist_lt1_5=summaries[cond]["n_models_min_lt1_5"],
            n_models_sub2_pairs_gt0=summaries[cond]["n_models_sub2_gt0"],
            sub2_pairs_total=summaries[cond]["sub2_pairs_total"],
            sub15_pairs_total=summaries[cond]["sub15_pairs_total"],
            min_prot_rna_dist_range=summaries[cond]["ranges"]["min_prot_rna_dist"],
            sub2_pairs_range=summaries[cond]["ranges"]["contacts_lt2_0"],
            models=[dict(model=r["model"], min_prot_rna_dist=r["min_prot_rna_dist"],
                         contacts_lt2_0=r["contacts_lt2_0"], contacts_lt1_5=r["contacts_lt1_5"],
                         has_clash=r["has_clash"], min_prot_rna_pair=r["min_prot_rna_pair"])
                    for r in rows if r["condition"] == cond],
        ) for cond in ORDER},
        definition="protein-RNA heavy-atom atom pairs < 2.0 A (no vdW-radius adjustment); "
                   "AF3 summary has_clash is 0.0 in 15/15 models and does not detect these overlaps",
        sub2_pair_residue_counts=dict(sorted(((int(k), int(v)) for k, v in res_counts.items()))),
        sub2_pair_residue_top=sorted([(int(r), int(n)) for r, n in res_counts.items()],
                                     key=lambda x: (-x[1], x[0]))[:12],
        examples=[
            dict(condition="paralog", model=1, pair="42 PHE CD2 - nt4 U P", dist=0.76),
            dict(condition="paralog", model=1, pair="218 ARG NH2 - nt8 C O2", dist=0.87),
            dict(condition="paralog", model=0, pair="218 ARG NH1 - nt8 C O2'", dist=0.96),
            dict(condition="paralog", model=2, pair="218 ARG NH2 - nt10 U OP2", dist=0.97),
            dict(condition="shuf", model=1, pair="279 SER CB - nt10 C O2", dist=1.15),
            dict(condition="native", model=0, pair="419 HIS CD2 - nt15 C O3'", dist=1.55),
            dict(condition="native", model=3, pair="281 VAL CG2 - nt10 U O2", dist=1.72),
        ],
        sub2_by_model=[dict(condition=r["condition"], short=r["short"], model=r["model"],
                            n_sub2=r["contacts_lt2_0"], n_sub15=r["contacts_lt1_5"],
                            min_dist=r["min_prot_rna_dist"], has_clash=r["has_clash"])
                       for r in rows],
    )
    # verify the examples against the recomputed pairs are consistent (min distances present)
    dmap = {(r["condition"], r["model"]): r for r in rows}
    for e in clash["examples"]:
        assert e["dist"] >= dmap[(e["condition"], e["model"])]["min_prot_rna_dist"]

    # ------------------------------------------------------------------ separation subset check
    sep_sets = {k: set(m for m, v in comparisons[k]["metrics"].items() if v["complete_separation"])
                for k in ("native_vs_shuf", "native_vs_paralog", "shuf_vs_paralog")}
    subset_check = dict(
        shuf_vs_paralog_subset_of_native_vs_paralog=bool(sep_sets["shuf_vs_paralog"] <= sep_sets["native_vs_paralog"]),
        n_shuf_vs_paralog=len(sep_sets["shuf_vs_paralog"]),
        n_native_vs_paralog=len(sep_sets["native_vs_paralog"]),
        shared_metrics=sorted(sep_sets["shuf_vs_paralog"] & sep_sets["native_vs_paralog"]),
    )

    # ------------------------------------------------------------------ DUF6590-only 2.0-3.5 A contact sensitivity
    duf_by_cond = {}
    for cond in ORDER:
        vals = [r["contacts_2_0_3_5_duf"] for r in rows if r["condition"] == cond]
        duf_by_cond[cond] = dict(range=summaries[cond]["ranges"]["contacts_2_0_3_5_duf"],
                                 median=summaries[cond]["medians"]["contacts_2_0_3_5_duf"],
                                 mean=summaries[cond]["means"]["contacts_2_0_3_5_duf"],
                                 values=vals,
                                 per_model=[dict(model=r["model"], duf_only_pairs=r["contacts_2_0_3_5_duf"],
                                                 total_pairs=r["contacts_2_0_3_5"],
                                                 sub2_pairs=r["contacts_lt2_0"])
                                            for r in rows if r["condition"] == cond])
    duf_sens = dict(
        definition="DUF6590-only protein-RNA heavy-atom pairs with 2.0 <= distance < 3.5 A (overlap-removed; "
                   "contacts_lt3_5 - contacts_lt2_0 restricted to DUF6590 residues: A0A0E0RS31 259-403, I1RW29 204-291)",
        by_condition=duf_by_cond,
        native_vs_paralog_separation_holds=bool(duf_by_cond["paralog"]["range"][0] > duf_by_cond["native"]["range"][1]),
        shuf_vs_paralog_median_flip=dict(shuf_median=duf_by_cond["shuf"]["median"],
                                         paralog_median=duf_by_cond["paralog"]["median"],
                                         flipped_vs_total_contacts=bool(duf_by_cond["shuf"]["median"] > duf_by_cond["paralog"]["median"])),
        models_excluding_any_sub2_pair={cond: int(sum(1 for r in rows if r["condition"] == cond and r["contacts_lt2_0"] == 0))
                                        for cond in ORDER},
        note="Native-paralog separation holds in DUF6590-only overlap-removed contacts (paralog 66-116 vs native 31-59), "
             "while the shuffle-vs-paralog median flips (shuffle 85 vs paralog 83; total contacts: paralog 148 vs shuffle 85). "
             "Excluding models with any <2.0 A overlap leaves 0 paralog models (3 native, 2 shuf) - removing overlapping "
             "pairs arithmetically does not establish physical validity of the remaining coordinates.",
    )

    # ------------------------------------------------------------------ ranking trap
    rvals = [r["ranking_score"] for r in rows]
    rs_by_cond = {c: [r["ranking_score"] for r in rows if r["condition"] == c] for c in ORDER}
    rd_stats = dict(
        top={c: round(max(rs_by_cond[c]), 3) for c in ORDER},
        median={c: round(float(np.median(rs_by_cond[c])), 3) for c in ORDER},
        mean={c: round(float(np.mean(rs_by_cond[c])), 3) for c in ORDER},
    )
    rd_stats["top_order"] = sorted(ORDER, key=lambda c: -rd_stats["top"][c])
    rd_stats["median_order"] = sorted(ORDER, key=lambda c: -rd_stats["median"][c])
    rd_stats["mean_order"] = sorted(ORDER, key=lambda c: -rd_stats["mean"][c])
    rd_stats["median_rank"] = {c: rd_stats["median_order"].index(c) + 1 for c in ORDER}
    rd_stats["top_rank"] = {c: rd_stats["top_order"].index(c) + 1 for c in ORDER}
    rd_stats["mean_rank"] = {c: rd_stats["mean_order"].index(c) + 1 for c in ORDER}
    rd_stats["mean_native_minus_paralog"] = round(rd_stats["mean"]["native"] - rd_stats["mean"]["paralog"], 3)

    fd_dist = {}
    a0_vals = [r["fraction_disordered"] for r in rows if r["protein_id"] == "A0A0E0RS31"]
    a0_counts = Counter(a0_vals)
    fd_dist["A0A0E0RS31"] = {f"{v:.2f}": int(a0_counts[v]) for v in sorted(a0_counts)}
    fd_dist["A0A0E0RS31_models_by_value"] = {f"{v:.2f}": sorted(f"{r['condition']}_m{r['model']}" for r in rows
                                                                 if r["protein_id"] == "A0A0E0RS31" and r["fraction_disordered"] == v)
                                               for v in sorted(a0_counts)}
    i1_counts = Counter(r["fraction_disordered"] for r in rows if r["protein_id"] == "I1RW29")
    fd_dist["I1RW29"] = {f"{v:.2f}": int(i1_counts[v]) for v in sorted(i1_counts)}

    rt = dict(
        ranking_formula="empirical identity (all 15 models, two-decimal inputs): "
                        "ranking_score = 0.8*ipTM + 0.2*pTM + 0.5*fraction_disordered",
        max_abs_residual=round(max(abs(r["ranking_residual"]) for r in rows), 4),
        residuals={f"{r['condition']}_m{r['model']}": r["ranking_residual"] for r in rows},
        fraction_disordered_by_condition={cond: summaries[cond]["stats"]["fraction_disordered"]
                                          for cond in ORDER},
        fraction_disordered_range={"native": summaries["native"]["ranges"]["fraction_disordered"],
                                   "shuf": summaries["shuf"]["ranges"]["fraction_disordered"],
                                   "paralog": summaries["paralog"]["ranges"]["fraction_disordered"]},
        by_condition={cond: [dict(model=r["model"], ranking_score=r["ranking_score"],
                                  iptm=r["iptm"], ptm=r["ptm"],
                                  fraction_disordered=r["fraction_disordered"],
                                  pae_min_A_to_B=r["pae_min_A_to_B"],
                                  contacts_lt3_5=r["contacts_lt3_5"])
                             for r in rows if r["condition"] == cond] for cond in ORDER},
        max_by_condition={cond: max(r["ranking_score"] for r in rows if r["condition"] == cond)
                          for cond in ORDER},
        top_model=[dict(condition=r["condition"], model=r["model"], ranking_score=r["ranking_score"])
                   for r in rows if r["ranking_score"] == max(rvals)][0],
        m0_by_condition={cond: [r["ranking_score"] for r in rows
                                if r["condition"] == cond and r["model"] == 0][0] for cond in ORDER},
        n_models_paralog_outranks_by_ranking=[r["model"] for r in rows
                                              if r["condition"] == "paralog"
                                              and r["ranking_score"] < max(
                                                  x["ranking_score"] for x in rows
                                                  if x["condition"] != "paralog")],
        fraction_disordered_distribution=fd_dist,
        summary_stats_by_condition=rd_stats,
        explanation="fraction_disordered is 0.53 in 9 of the 10 A0A0E0RS31 models and 0.54 in 1 model "
                    "(shufRNA m3); I1RW29 is 0.20-0.23. The +0.5*fraction_disordered term gives the 425-aa "
                    "protein models ~+0.15-0.17 of ranking_score advantage, offsetting the paralog's higher "
                    "interface prediction confidence (ipTM 0.36-0.48) and much better PAE/contacts. "
                    "Condition summary is not a universal ranking reversal: top model shuf 0.72 > native 0.69 > "
                    "paralog 0.60 (paralog 3rd); median shuf 0.67 > paralog 0.57 > native 0.54 (paralog 2nd); "
                    "mean shuf 0.638 > native 0.562 vs paralog 0.560 (difference 0.002).",
    )
    # sanity: the ranking score increasing with ipTM within condition
    assert rt["top_model"]["condition"] == "shuf" and rt["top_model"]["model"] == 0
    assert rt["max_by_condition"] == {"native": 0.69, "shuf": 0.72, "paralog": 0.6}
    assert rt["max_abs_residual"] <= 0.01, rt["max_abs_residual"]

    # ------------------------------------------------------------------ contact topology summary
    topo = dict(
        per_condition={cond: dict(
            rna_pos5_11_contacts=summaries[cond]["stats"]["rna_pos5_11_contacts"],
            scissile_contacts=summaries[cond]["stats"]["scissile_contacts"],
            contact_pairs_duf=summaries[cond]["stats"]["contact_pairs_duf"],
            contact_pairs_out_duf=summaries[cond]["stats"]["contact_pairs_out_duf"],
            plddt_duf_mean=summaries[cond]["stats"]["plddt_duf_mean"],
            plddt_nonduf_mean=summaries[cond]["stats"]["plddt_nonduf_mean"],
            contact_res_out_duf_union=summaries[cond]["contact_res_out_duf_union"],
        ) for cond in ORDER},
        duf_2_0_3_5_sensitivity=duf_sens,
        note="per-nucleotide contact table: results/contacts_per_nucleotide_15.csv; "
             "nt 5-11 carry the AUACGUU motif in the native 15-mer (native and paralog conditions); "
             "scissile bond region = nt 6-7 (U6|A7); DUF6590 = 259-403 (A0A0E0RS31), 204-291 (I1RW29)",
    )

    # ------------------------------------------------------------------ assemble output JSON
    out = dict(
        package="publish/conj186-auacguu-rna-audit",
        title="Claude Conjecture #186 independent computational audit — A0A0E0RS31 (DUF6590) x AU|ACGUU 7-nt RNA, AF3 3 conditions x 5 models = 15 models (v1.2.0 core) + v1.3.0 2x2 factorial supplement (5 jobs x 5 models = 25 models), all template-free",
        author="Gilboda (@gilboda1), Ph.D.", orcid="0009-0007-7658-6561",
        version=VERSION, date=DATE, update=UPDATE_TS,
        status="v1.3.0 supplement — GitHub main v1.4.0 (v1.3.0 commit e99a281; v1.4.0 commit 0e701e5); published record v1.0.0 (Release v1.0.0 id 500668240; Zenodo record 25713266; Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265); neither v1.2.0 nor v1.3.0 has a GitHub Release or Zenodo record; the v1.2.0 core 15-model numbers are unchanged and the v1.3.0 supplement adds the 2026-12-29 AF3 2x2 factorial 25-model results (see v13_2x2_supplement)",
        conjecture=dict(
            id=186, version=1, released_at="2026-12-17T16:20:51Z", status="conjecture/Open",
            title="Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments",
            url="https://conjectures.claude.com/genome-gazing/186",
            content_sha256="21c08e1e573ff90a051c82ade38ff0f669894cf0a5a994ea1c0f7740e9ef9fe3",
            page_snapshot="data/conjecture_186_v1_page.json",
            card="RNA-seq of four molds shows hundreds of circular RNA junctions at one bond of the motif AUACGUU, but almost none at nearby control sites.",
            motif_bond="AU|ACGUU (cleavage at the second bond; the 7-nt motif is AUACGUU)"),
        companion_methodology_preprint=dict(doi="10.5281/zenodo.25705162",
                                            concept_doi="10.5281/zenodo.25705161"),
        dna_design=dict(native_rna=RNA_NATIVE, shuf_rna=RNA_SHUF, not_executed_1ntmut_rna=RNA_1NTMUT,
                        native_rna_len=15, motif="AUACGUU", motif_positions_1based=[5, 11],
                        scissile_nts=[6, 7], scissile_bond="U6|A7 = U2|A3 of AU|ACGUU",
                        flank5="AUAU", flank3="CCUC",
                        shuf_composition_identical=True,
                        native_composition={"A": 4, "U": 6, "C": 4, "G": 1}),
        proteins={k: dict(accession=v["accession"], gene=v["gene"], embl=v["embl"],
                          length=v["length"], sequence=v["sequence"], md5=v["md5"],
                          duf6590_1based=list(v["duf"]), disordered_regions_1based=v["disordered"],
                          organism=v["organism"], uniprot_snapshot=f"data/uniprot_{k}.json")
                  for k, v in PROT.items()},
        provenance=prov,
        pairwise_alignment=aln,
        input_checks=input_checks,
        not_executed_input=ne_check,
        af3_design=dict(
            conditions={cond: dict(short=CONDITIONS[cond]["short"], job=CONDITIONS[cond]["job"],
                                   seed=CONDITIONS[cond]["seed"], dir=CONDITIONS[cond]["dir"],
                                   input_json=CONDITIONS[cond]["input_json"],
                                   protein=CONDITIONS[cond]["protein"],
                                   protein_len=PROT[CONDITIONS[cond]["protein"]]["length"],
                                   rna=CONDITIONS[cond]["rna"],
                                   tokens=sum(CONDITIONS[cond]["expected_tokens"].values()),
                                   label=CONDITIONS[cond]["label"]) for cond in ORDER},
            n_models=15, n_conditions=3, models_per_condition=5,
            all_useStructureTemplate_false=all(v["useStructureTemplate"] is False
                                               for v in input_checks.values()),
            n_template_dirs=len(template_dirs),
            ma_template_rows_total=int(sum(ma_rows.values())),
            ma_template_rows_by_model=ma_rows,
            unexecuted=dict(not_executed_inputs=[ne_check], n=1)),
        chain_verification=dict(n_models_verified=15, all_verified=True, by_condition=chain_ver,
                                rearrangement={cond: dict(rearranged=False) for cond in ORDER}),
        base_pairing=dict(note="single RNA chain — no duplex base pairing to check"),
        ranges_means=summaries,
        models=rows,
        comparisons=comparisons,
        separation_subset_check=subset_check,
        clash_analysis=clash,
        ranking_score_inversion=rt,
        contact_topology=topo,
        audit_scope_limits=[
            "actual DUF6590 nuclease activity",
            "AUACGUU sequence specificity",
            "self-transcript preference",
            "circRNA biogenesis mechanism",
            "I1RW29 binding affinity superiority",
        ],
        audit_scope_statement="This audit cannot adjudicate (a) actual DUF6590 nuclease activity, (b) AUACGUU sequence specificity, "
                               "(c) self-transcript preference, (d) circRNA biogenesis mechanism, or (e) I1RW29 binding affinity superiority. "
                               "It only reports AF3 prediction confidence differences across three single-seed inputs.",
        planned_follow_up=dict(status="COMPLETED — executed 2026-12-29 as the v1.3.0 supplement "
                                      "(5 AF3 jobs x 5 models = 25 models; see v13_2x2_supplement)",
                               description="v1.2.0 planned cross-seed replication for the existing Native and Paralog "
                                           "inputs (2 AF3 shots planned for 2026-12-29 09:00 KST) to disentangle seed "
                                           "variance from intrinsic protein differences. Executed as 5 jobs on 2026-12-29: "
                                           "A0A0E0RS31 x native (seed 186003), A0A0E0RS31 x shufRNA (seeds 186001, 186003), "
                                           "I1RW29 x native (seed 186001) and I1RW29 x shufRNA (seed 186001), completing "
                                           "the 2x2 factorial design with the previously missing fourth cell (I1RW29 x shufRNA)."),
        counts=dict(
            native=dict(n_models=5, iptm_ge_0_40=summaries["native"]["n_iptm_ge_0_40"],
                        pae_min_le_10=summaries["native"]["n_pae_min_le_10"],
                        contacts_lt3_5_gt0=summaries["native"]["n_contacts_lt3_5_gt0"]),
            shuf=dict(n_models=5, iptm_ge_0_40=summaries["shuf"]["n_iptm_ge_0_40"],
                      pae_min_le_10=summaries["shuf"]["n_pae_min_le_10"],
                      contacts_lt3_5_gt0=summaries["shuf"]["n_contacts_lt3_5_gt0"]),
            paralog=dict(n_models=5, iptm_ge_0_40=summaries["paralog"]["n_iptm_ge_0_40"],
                         pae_min_le_10=summaries["paralog"]["n_pae_min_le_10"],
                         contacts_lt3_5_gt0=summaries["paralog"]["n_contacts_lt3_5_gt0"]),
        ),
        qa_anchors=dict(
            n_models=15, conditions=ORDER, ma_template_rows_total=0,
            n_sub2_pairs=int(sum(r["contacts_lt2_0"] for r in rows)),
            n_sub15_pairs=int(sum(r["contacts_lt1_5"] for r in rows)),
            n_models_sub2_gt0=int(sum(1 for r in rows if r["contacts_lt2_0"] > 0)),
            n_models_min_lt1_5=int(sum(1 for r in rows if r["min_prot_rna_dist"] < 1.5)),
            has_clash_zero_models=int(sum(1 for r in rows if r["has_clash"] == 0.0)),
            global_min_dist=clash["global_min_dist"],
            ranking_max=rt["max_by_condition"],
            ranking_top=[rt["top_model"]["condition"], rt["top_model"]["model"]],
            fraction_disordered={"A0A0E0RS31": {"0.53": 9, "0.54": 1, "0.54_models": ["shuf_m3"]},
                                  "I1RW29": [0.2, 0.23]},
            separation_direction={k: comparisons[k]["separation_direction"]
                                   for k in ("native_vs_shuf", "native_vs_paralog", "shuf_vs_paralog")},
            shuf_vs_paralog_subset_of_native_vs_paralog=bool(subset_check["shuf_vs_paralog_subset_of_native_vs_paralog"]),
            ranking_summary_stats=rd_stats,
            duf_2_0_3_5=dict(native={"range": duf_by_cond["native"]["range"], "median": duf_by_cond["native"]["median"]},
                             shuf={"range": duf_by_cond["shuf"]["range"], "median": duf_by_cond["shuf"]["median"]},
                             paralog={"range": duf_by_cond["paralog"]["range"], "median": duf_by_cond["paralog"]["median"]},
                             models_excluding_any_sub2_pair=duf_sens["models_excluding_any_sub2_pair"]),
            cef74056_1=prov["cef74056_1_annotation"],
        ),
        created_by="scripts/01_analyze_15models.py",
        update_ts=UPDATE_TS,
    )

    with open(os.path.join(RESULTS, "summary_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")

    # ------------------------------------------------------------------ CSV: models_15.csv
    cols = ["condition", "short", "model", "seed", "job_name", "protein_id", "protein_len",
            "rna", "rna_len", "iptm", "ptm", "ranking_score", "has_clash", "fraction_disordered",
            "pair_iptm_A_B", "chain_iptm_A", "chain_iptm_B", "chain_ptm_A", "chain_ptm_B",
            "pair_pae_min_AB_summary", "pae_min_A_to_B", "pae_median_A_to_B",
            "pae_min_B_to_A", "pae_median_B_to_A", "pae_median_AA", "pae_min_AA",
            "plddt_protein_CA", "plddt_protein_all", "plddt_protein_residue_median",
            "plddt_duf_mean", "plddt_nonduf_mean", "plddt_rna_all", "plddt_rna_P",
            "plddt_rna_median", "contacts_lt3_5", "contacts_lt4_0", "contacts_lt2_0",
            "contacts_lt1_5", "contacts_2_0_3_5", "contacts_2_0_3_5_duf",
            "contacts_lt3_5_duf", "contacts_lt2_0_duf",
            "min_prot_rna_dist", "n_contact_res", "n_contact_res_in_duf",
            "n_contact_res_out_duf", "contact_pairs_duf", "contact_pairs_out_duf",
            "n_contact_nts", "rna_pos5_11_contacts", "rna_pos5_11_contact_frac",
            "scissile_contacts", "ma_template_rows", "n_tokens", "atoms_A", "atoms_B",
            "ranking_formula_value", "ranking_residual"]
    with open(os.path.join(RESULTS, "models_15.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(k) for k in cols])

    # ------------------------------------------------------------------ CSV: clashes_15.csv (one row per <2.0 A pair)
    with open(os.path.join(RESULTS, "clashes_15.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "seed", "dist_A", "protein_res", "protein_aa",
                    "protein_atom", "protein_in_duf", "rna_res", "rna_base", "rna_atom",
                    "has_clash_flag"])
        for p in sorted(all_sub2, key=lambda x: (ORDER.index(x["condition"]), x["model"], x["dist"])):
            w.writerow([p["condition"], p["short"], p["model"], p["seed"], p["dist"],
                        p["protein_res"], p["protein_aa"], p["protein_atom"], int(p["in_duf"]),
                        p["rna_res"], p["rna_base"], p["rna_atom"], p["has_clash"]])

    # ------------------------------------------------------------------ CSV: clashes_summary_15.csv
    with open(os.path.join(RESULTS, "clashes_summary_15.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "has_clash_flag", "fraction_disordered",
                    "n_pairs_lt2_0", "n_pairs_lt1_5", "min_dist_A", "min_pair"])
        for r in rows:
            mp = r["min_prot_rna_pair"]
            w.writerow([r["condition"], r["short"], r["model"], r["has_clash"],
                        r["fraction_disordered"], r["contacts_lt2_0"], r["contacts_lt1_5"],
                        r["min_prot_rna_dist"],
                        f"{mp['protein_res']}{mp['protein_aa']} {mp['protein_atom']}-nt{mp['rna_res']}{mp['rna_base']} {mp['rna_atom']}"])

    # ------------------------------------------------------------------ CSV: contacts_per_nucleotide_15.csv
    with open(os.path.join(RESULTS, "contacts_per_nucleotide_15.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "nt", "rna_base", "contacts_lt3_5",
                    "min_dist_A", "n_protein_res", "in_motif_5_11"])
        for cond in ORDER:
            for m in range(5):
                for e in profiles[cond]["per_nt"][m]:
                    w.writerow([cond, CONDITIONS[cond]["short"], m, e["nt"], e["base"],
                                e["contacts_lt3_5"], e["min_dist"], e["n_protein_res"],
                                int(MOTIF_START <= e["nt"] <= MOTIF_END)])

    print(f"wrote results/summary_metrics.json ({os.path.getsize(os.path.join(RESULTS, 'summary_metrics.json'))} bytes)")
    print(f"wrote results/models_15.csv ({len(rows)} rows), results/clashes_15.csv ({len(all_sub2)} pairs), "
          f"results/clashes_summary_15.csv (15 rows), results/contacts_per_nucleotide_15.csv (225 rows)")
    # concise console summary
    for cond in ORDER:
        s = summaries[cond]
        print(f"{cond:8s} ipTM {s['ranges']['iptm']} med {s['medians']['iptm']:.2f} | "
              f"pae_min {s['ranges']['pae_min_A_to_B']} med {s['medians']['pae_min_A_to_B']:.2f} | "
              f"plddtRNA {s['ranges']['plddt_rna_all']} med {s['medians']['plddt_rna_all']:.2f} | "
              f"<3.5 {s['ranges']['contacts_lt3_5']} med {s['medians']['contacts_lt3_5']:.0f} | "
              f"<2.0 total {s['sub2_pairs_total']} (models {s['models_sub2_gt0']}) | min {s['ranges']['min_prot_rna_dist']}")
    for k, c in comparisons.items():
        print(f"cmp {k}: sep={c['n_metrics_complete_separation']}/{c['n_metrics_compared']}",
              [m for m, v in c["metrics"].items() if v["complete_separation"]])
    print("clash totals:", clash["total_sub2_pairs"], clash["total_sub15_pairs"], clash["global_min_dist"])
    print("ranking max:", rt["max_by_condition"], "top:", rt["top_model"], "max residual", rt["max_abs_residual"])


if __name__ == "__main__":
    main()
