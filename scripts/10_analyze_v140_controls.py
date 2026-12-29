#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:30 KST
"""10_analyze_v140_controls.py — v1.4.0 supplement for #186: dinucleotide-matched S2/S3
control RNAs and the I1RW29 x shufRNA seed-186003 replicate (AF3 5 jobs x 5 models = 25 models).

Analyzes the five AlphaFold Server v3 jobs run on the evening of 2026-12-29 (KST)
(5 jobs x 5 models = 25 models; all template-free, all has_clash = 0.0):

  a0a_s2_186001     A0A0E0RS31 + S2 RNA AUAUAUCGUUACCUC   seed 186001
  a0a_s3_186001     A0A0E0RS31 + S3 RNA AUAUUAUCGUACCUC   seed 186001
  i1_s2_186001      I1RW29    + S2 RNA AUAUAUCGUUACCUC   seed 186001
  i1_s3_186001      I1RW29    + S3 RNA AUAUUAUCGUACCUC   seed 186001
  i1_shuf_186003    I1RW29    + shufRNA CAUUCUAAUCUCAUG  seed 186003

S2 and S3 are dinucleotide-matched controls (same single-nucleotide composition AND same
dinucleotide counts as the native 15-mer AUAUAUACGUUCCUC, both 4-nt flanks preserved, AUACGUU
removed; each differs from native at 4 positions) — the design requested in the 95-model
independent statistical audit (ChatGPT, 2026-12-29 20:33 KST). i1_shuf_186003 completes the
second seed (186003) of the I1RW29 x shufRNA cell whose v1.2.0 reference is the paralog job
I1RW29 + native RNA seed 186003 (median ipTM 0.430).

Raw AF3 output root (default ../../tmp/af3_today_pm; override --af3-root). Every metric is
recomputed from the raw mmCIF / full-data JSON / summary JSON using 01_analyze_15models.py's
analyze_model() (same definitions as the v1.2.0 core and v1.3.0 supplement); no v1.2.0 or
v1.3.0 number is modified. This script writes:

  results/v140_controls_summary.json     v1.4.0 supplement block (also merged into
                                         results/summary_metrics.json under
                                         "v14_dinuc_controls_supplement")
  results/v140_models_25.csv             one row per new model (25)
  results/v140_clashes_25.csv            protein-RNA heavy-atom pairs < 2.0 A (25 models)
  results/v140_clashes_summary_25.csv    per-model overlap counts / minimum distance
  results/v140_contacts_per_nucleotide_25.csv  model x RNA nucleotide (25 x 15 = 375 rows)

Interpretation rules enforced here:
  * descriptive only — NO inferential p-values / paired tests (the 5 models per job are 5
    diffusion samples from one seed = pseudo-replicates; AF3 m0-m4 are ranked models);
  * cross-pair directions (5x5 = 25 pairs), leave-one-out sensitivity (excluding one model
    per side) and difference-in-differences (DiD) are descriptive quantities;
  * S2/S3 are NOT a proof of full sequence non-specificity: both create UCGU and UACC and
    conserve CGU (CGU is preserved in all 12 sequences satisfying the design constraints;
    S2 also conserves CGUU), and S3 contains an internal 3-bp stem (U2-A11, A3-U10, U4-G9);
    they are controls for the necessity of the full AUACGUU motif only;
  * free-RNA secondary structure (ViennaRNA 2.8.0, 37 C) is computed locally and cited as a
    supplementary calculation, not binding-state structure.
"""
import argparse
import csv
import hashlib
import importlib.util
import itertools
import json
import math
import os
from collections import Counter
from functools import lru_cache

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RESULTS = os.path.join(PKG, "results")
os.makedirs(RESULTS, exist_ok=True)

UPDATE_TS = os.environ.get("CONJ186_UPDATE_TS", "2026-12-29 21:30 KST")
VERSION = "1.4.0"
DATE = "2026-12-29"

# ------------------------------------------------------------------ load 01 helpers (no main)
_spec = importlib.util.spec_from_file_location(
    "conj186_01", os.path.join(HERE, "01_analyze_15models.py"))
m01 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m01)
PROT = m01.PROT
RNA_NATIVE = m01.RNA_NATIVE
RNA_SHUF = m01.RNA_SHUF
MOTIF = "AUACGUU"
RNA_S2 = "AUAUAUCGUUACCUC"
RNA_S3 = "AUAUUAUCGUACCUC"
assert RNA_S2 == "AUAUAUCGUUACCUC" and RNA_S3 == "AUAUUAUCGUACCUC"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ------------------------------------------------------------------ the five v1.4.0 jobs
JOBS = {
    "a0a_s2_186001": dict(
        short="A·D2", dir="186_A0A_S2_186001",
        stem="fold_conj186_a0a0e0rs31_s2_seed186001", seed="186001",
        job="CONJ186_A0A0E0RS31_S2_seed186001",
        input_json="v140/CONJ186_A0A0E0RS31_S2_seed186001.json",
        protein="A0A0E0RS31", rna=RNA_S2, rna_code="S2",
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + dinucleotide-matched control S2 RNA AUAUAUCGUUACCUC",
        rna_name="dinucleotide-matched control S2 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
    "a0a_s3_186001": dict(
        short="A·D3", dir="186_A0A_S3_186001",
        stem="fold_conj186_a0a0e0rs31_s3_seed186001", seed="186001",
        job="CONJ186_A0A0E0RS31_S3_seed186001",
        input_json="v140/CONJ186_A0A0E0RS31_S3_seed186001.json",
        protein="A0A0E0RS31", rna=RNA_S3, rna_code="S3",
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + dinucleotide-matched control S3 RNA AUAUUAUCGUACCUC",
        rna_name="dinucleotide-matched control S3 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
    "i1_s2_186001": dict(
        short="I·D2", dir="186_I1RW29_S2_186001",
        stem="fold_conj186_i1rw29_s2_seed186001", seed="186001",
        job="CONJ186_I1RW29_S2_seed186001",
        input_json="v140/CONJ186_I1RW29_S2_seed186001.json",
        protein="I1RW29", rna=RNA_S2, rna_code="S2",
        expected_tokens={"A": 364, "B": 15}, expected_atoms={"A": 2912, "B": 312},
        label="I1RW29 paralog (364 aa) + dinucleotide-matched control S2 RNA AUAUAUCGUUACCUC",
        rna_name="dinucleotide-matched control S2 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
    "i1_s3_186001": dict(
        short="I·D3", dir="186_I1RW29_S3_186001",
        stem="fold_conj186_i1rw29_s3_seed186001", seed="186001",
        job="CONJ186_I1RW29_S3_seed186001",
        input_json="v140/CONJ186_I1RW29_S3_seed186001.json",
        protein="I1RW29", rna=RNA_S3, rna_code="S3",
        expected_tokens={"A": 364, "B": 15}, expected_atoms={"A": 2912, "B": 312},
        label="I1RW29 paralog (364 aa) + dinucleotide-matched control S3 RNA AUAUUAUCGUACCUC",
        rna_name="dinucleotide-matched control S3 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
    "i1_shuf_186003": dict(
        short="I·Sh3", dir="186_I1RW29_shuf_186003",
        stem="fold_conj186_i1rw29_shufrna_seed186003", seed="186003",
        job="CONJ186_I1RW29_shufRNA_seed186003",
        input_json="v140/CONJ186_I1RW29_shufRNA_seed186003.json",
        protein="I1RW29", rna=RNA_SHUF, rna_code="shuf",
        expected_tokens={"A": 364, "B": 15}, expected_atoms={"A": 2912, "B": 312},
        label="I1RW29 paralog (364 aa) + composition-matched shuffled RNA CAUUCUAAUCUCAUG (seed 186003)",
        rna_name="composition-matched shuffled 15-nt RNA (A4 U6 C4 G1)"),
}
ORDER = ["a0a_s2_186001", "a0a_s3_186001", "i1_s2_186001", "i1_s3_186001", "i1_shuf_186003"]

METRICS_TABLE = ["iptm", "ptm", "pae_min_A_to_B", "pae_median_A_to_B", "plddt_protein_CA",
                 "plddt_rna_all", "contacts_lt3_5", "contacts_2_0_3_5", "contacts_2_0_3_5_duf",
                 "contacts_lt2_0", "min_prot_rna_dist", "ranking_score", "fraction_disordered"]


# ------------------------------------------------------------------ input verification
def verify_inputs_v140(af3_root):
    checks = {}
    for key in ORDER:
        c = JOBS[key]
        d = os.path.join(af3_root, c["dir"])
        jr_path = os.path.join(d, c["stem"] + "_job_request.json")
        raw = json.load(open(jr_path))
        jr = (raw if isinstance(raw, list) else [raw])[0]
        pk_path = os.path.join(PKG, "inputs", c["input_json"])
        packaged = json.load(open(pk_path))
        pj = (packaged if isinstance(packaged, list) else [packaged])[0]
        prot = [s for s in jr["sequences"] if "proteinChain" in s][0]["proteinChain"]
        rna = [s for s in jr["sequences"] if "rnaSequence" in s][0]["rnaSequence"]
        tdir = os.path.join(d, "templates")
        entry = dict(
            job_key=key, job_name=jr["name"], seed=str(jr["modelSeeds"][0]),
            seed_expected=c["seed"], name_expected=c["job"],
            input_file="inputs/" + c["input_json"],
            input_sha256=sha256(pk_path),
            packaged_input_identical=(packaged == raw),
            protein_len=len(prot["sequence"]),
            protein_equals_expected=(prot["sequence"] == PROT[c["protein"]]["sequence"]),
            rna_len=len(rna["sequence"]), rna_equals_expected=(rna["sequence"] == c["rna"]),
            useStructureTemplate=prot.get("useStructureTemplate"),
            n_proteinChain=sum(1 for s in jr["sequences"] if "proteinChain" in s),
            n_rnaSequence=sum(1 for s in jr["sequences"] if "rnaSequence" in s),
            template_dir_present=os.path.isdir(tdir),
            dialect=jr.get("dialect"), version=jr.get("version"),
            n_sequences=len(jr["sequences"]),
            total_tokens=len(prot["sequence"]) + len(rna["sequence"]))
        assert entry["job_name"] == c["job"], entry
        assert entry["seed"] == c["seed"], entry
        assert entry["packaged_input_identical"], ("packaged input differs from job_request", key)
        assert entry["protein_equals_expected"] and entry["useStructureTemplate"] is False, entry
        assert entry["rna_equals_expected"], entry
        assert entry["template_dir_present"] is False, ("templates dir present", key)
        assert entry["dialect"] == "alphafoldserver" and entry["version"] == 3, entry
        assert entry["n_proteinChain"] == 1 and entry["n_rnaSequence"] == 1, entry
        assert entry["total_tokens"] == sum(c["expected_tokens"].values()), entry
        checks[key] = entry
    return checks


# ------------------------------------------------------------------ stats helpers
def stats(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return dict(min=round(float(min(v)), 3), max=round(float(max(v)), 3),
                mean=round(float(np.mean(v)), 3), median=round(float(np.median(v)), 3),
                values=[round(float(x), 3) for x in v])


def job_summary(rr):
    s = {"n_models": len(rr), "stats": {}, "ranges": {}, "medians": {}, "means": {}}
    for k in m01.SCALAR_METRICS:
        vals = [r.get(k) for r in rr if r.get(k) is not None]
        st = stats(vals)
        s["stats"][k] = st
        s["ranges"][k] = [st["min"], st["max"]] if st else None
        s["medians"][k] = st["median"] if st else None
        s["means"][k] = st["mean"] if st else None
    s["iptm_values"] = [r["iptm"] for r in rr]
    s["pae_min_full_data_values"] = [r["pae_min_A_to_B"] for r in rr]
    s["pae_min_summary_values"] = [r["pair_pae_min_AB_summary"] for r in rr]
    s["pae_min_BA_full_data_values"] = [r["pae_min_B_to_A"] for r in rr]
    s["ranking_score_values"] = [r["ranking_score"] for r in rr]
    s["fraction_disordered_values"] = [r["fraction_disordered"] for r in rr]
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
    s["ma_template_rows_total"] = int(sum(r["ma_template_rows"] for r in rr))
    return s


# ------------------------------------------------------------------ S2 / S3 sequence verification
def seq_verification():
    comp_map = {"A": "U", "U": "A", "C": "G", "G": "C"}
    PAIR_OK = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G"), ("G", "U"), ("U", "G")}

    def comp(s):
        return {b: s.count(b) for b in "AUCG"}

    def dinuc(s):
        return dict(sorted(Counter(s[i:i + 2] for i in range(len(s) - 1)).items()))

    def substrings(s, k):
        return sorted(set(s[i:i + k] for i in range(len(s) - k + 1)))

    def min_mismatch_to_motif(s):
        return min(sum(1 for a, b in zip(s[i:i + 7], MOTIF) if a != b) for i in range(len(s) - 6))

    def terminal_3bp_wc_rc(s):
        return [f"nt{i + 1} {s[i]}-nt{15 - i} {s[14 - i]}" for i in range(3)
                if comp_map.get(s[i]) == s[14 - i]]

    native = RNA_NATIVE
    per = {}
    for code, s in (("native", RNA_NATIVE), ("shuf", RNA_SHUF), ("S2", RNA_S2), ("S3", RNA_S3)):
        d = dict(
            sequence=s,
            single_nt_composition=comp(s),
            same_single_nt_composition_as_native=(comp(s) == comp(native)),
            dinucleotide_counts=dinuc(s),
            same_dinucleotide_counts_as_native=(dinuc(s) == dinuc(native)),
            ends_5=s[:4], ends_3=s[-4:],
            both_4nt_ends_preserved_as_native=(s[:4] == native[:4] and s[-4:] == native[-4:]),
            contains_AUACGUU=(MOTIF in s),
            min_mismatch_to_AUACGUU_7mer=min_mismatch_to_motif(s),
            n_positions_differing_from_native=sum(1 for a, b in zip(s, native) if a != b),
            positions_differing_from_native_1based=[i + 1 for i in range(15) if s[i] != native[i]],
            terminal_3bp_wc_reverse_complement=terminal_3bp_wc_rc(s),
            terminal_3bp_wc_reverse_complement_present=(len(terminal_3bp_wc_rc(s)) == 3),
        )
        if code in ("S2", "S3"):
            new_by_k = {}
            for k in (3, 4, 5):
                new_by_k[str(k)] = sorted(set(substrings(s, k)) - set(substrings(native, k)))
            d["kmers_new_vs_native"] = new_by_k
            d["preserves_CGU"] = "CGU" in s
            d["preserves_CGUU"] = "CGUU" in s
            d["creates_UCGU"] = "UCGU" in s
            d["creates_UACC"] = "UACC" in s
        per[code] = d

    # S3 internal 3-bp stem candidate (U2-A11, A3-U10, U4-G9; last is a G-U wobble pair)
    s3_pairs = [(2, 11), (3, 10), (4, 9)]
    s3_stem = [dict(nt5=f"nt{a} {RNA_S3[a - 1]}", nt3=f"nt{b} {RNA_S3[b - 1]}",
                    watson_crick=(RNA_S3[a - 1], RNA_S3[b - 1]) in {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G")},
                    wobble=(RNA_S3[a - 1], RNA_S3[b - 1]) in {("G", "U"), ("U", "G")})
               for a, b in s3_pairs]
    assert all((RNA_S3[a - 1], RNA_S3[b - 1]) in PAIR_OK for a, b in s3_pairs)

    # ---------------- exhaustive enumeration of the constraint space
    cnt = Counter(dinuc(native))
    res = set()

    def rec(s, k):
        if k == 0:
            res.add(s)
            return
        u = s[-1]
        for v in "AUCG":
            if cnt[(u + v)] > 0:
                cnt[(u + v)] -= 1
                rec(s + v, k - 1)
                cnt[(u + v)] += 1

    rec("A", 14)  # first base fixed to A (native starts with A)
    space_660 = sorted(res)
    ends_12 = [x for x in space_660 if x[:4] == native[:4] and x[-4:] == native[-4:]]
    motif3 = [x for x in ends_12 if min_mismatch_to_motif(x) >= 3]
    exact4_12 = [x for x in ends_12 if sum(1 for a, b in zip(x, native) if a != b) == 4]
    exact4_motif3 = [x for x in motif3 if sum(1 for a, b in zip(x, native) if a != b) == 4]
    enum = dict(
        definition="Exhaustive enumeration of 15-nt sequences over {A,U,C,G} with the native single-"
                   "nucleotide composition (A4 U6 C4 G1), the native dinucleotide counts "
                   "(AC1 AU3 CC1 CG1 CU1 GU1 UA3 UC2 UU1) and first base A (native and both controls "
                   "start with A).",
        n_dinuc_first_base_fixed=len(space_660),
        n_both_4nt_ends_fixed=len(ends_12),
        n_both_ends_and_AUACGUU_min_mismatch_ge_3=len(motif3),
        n_both_ends_and_exact_4_differences_from_native=len(exact4_12),
        n_both_ends_motif_mismatch_ge_3_and_exact_4_differences=len(exact4_motif3),
        sequences_motif_mismatch_ge_3=motif3,
        sequences_exact_4_differences_in_12=exact4_12,
        sequences_selected=exact4_motif3,
        selected_equals_S2_S3=(sorted(exact4_motif3) == sorted([RNA_S2, RNA_S3])),
        all_660_preserve_CGU=all("CGU" in x for x in space_660),
        all_12_preserve_CGU=all("CGU" in x for x in ends_12),
        n_660_preserve_CGU=sum(1 for x in space_660 if "CGU" in x),
        n_12_preserve_CGU=sum(1 for x in ends_12 if "CGU" in x),
        n_12_preserve_CGUU=sum(1 for x in ends_12 if "CGUU" in x),
        n_12_create_UCGU=sum(1 for x in ends_12 if "UCGU" in x),
        n_12_create_UACC=sum(1 for x in ends_12 if "UACC" in x),
        note="The two selected sequences are exactly S2 and S3. All 12 constraint-satisfying "
             "sequences conserve CGU (and 660/660 of the dinucleotide-matched space), so the "
             "S2/S3 controls cannot prove full sequence non-specificity: they test the "
             "necessity of the full AUACGUU 7-nt motif, not of the CGU core.")
    assert len(space_660) == 660 and len(ends_12) == 12 and len(motif3) == 3
    assert len(exact4_12) == 4 and len(exact4_motif3) == 2 and sorted(exact4_motif3) == sorted([RNA_S2, RNA_S3])
    assert enum["all_660_preserve_CGU"] and enum["all_12_preserve_CGU"]

    return dict(
        native=native, shuf=RNA_SHUF, S2=RNA_S2, S3=RNA_S3,
        per_rna=per,
        s3_internal_3bp_stem=dict(pairs=s3_stem,
                                  note="U2-A11 and A3-U10 are Watson-Crick pairs; U4-G9 is a G-U "
                                       "wobble pair. An internal 3-bp stem closing a 4-nt loop "
                                       "(nt 5-8) is possible in free S3 RNA (see rna_secondary_structure)."),
        enumeration=enum,
        summary_checks=dict(
            S2_length_15=len(RNA_S2) == 15, S3_length_15=len(RNA_S3) == 15,
            S2_same_single_nt=per["S2"]["same_single_nt_composition_as_native"],
            S3_same_single_nt=per["S3"]["same_single_nt_composition_as_native"],
            S2_same_dinucleotide=per["S2"]["same_dinucleotide_counts_as_native"],
            S3_same_dinucleotide=per["S3"]["same_dinucleotide_counts_as_native"],
            S2_both_ends=per["S2"]["both_4nt_ends_preserved_as_native"],
            S3_both_ends=per["S3"]["both_4nt_ends_preserved_as_native"],
            S2_motif_removed=not per["S2"]["contains_AUACGUU"],
            S3_motif_removed=not per["S3"]["contains_AUACGUU"],
            S2_4_differences=per["S2"]["n_positions_differing_from_native"] == 4,
            S3_4_differences=per["S3"]["n_positions_differing_from_native"] == 4,
            S2_no_terminal_3bp_wc_rc=not per["S2"]["terminal_3bp_wc_reverse_complement_present"],
            S3_no_terminal_3bp_wc_rc=not per["S3"]["terminal_3bp_wc_reverse_complement_present"],
            selected_equals_S2_S3=enum["selected_equals_S2_S3"],
            all_12_preserve_CGU=enum["all_12_preserve_CGU"],
            S2_creates_UCGU=per["S2"]["creates_UCGU"], S3_creates_UCGU=per["S3"]["creates_UCGU"],
            S2_creates_UACC=per["S2"]["creates_UACC"], S3_creates_UACC=per["S3"]["creates_UACC"],
            S2_preserves_CGUU=per["S2"]["preserves_CGUU"]))


# ------------------------------------------------------------------ free-RNA secondary structure (ViennaRNA 2.8.0)
def rna_secondary_structure():
    """ViennaRNA 2.8.0 (Python RNA module), 37 C, free RNA (no protein), default dangles (2)."""
    import RNA  # local install of ViennaRNA 2.8.0
    md = RNA.md()
    md.temperature = 37.0
    seqs = {"native": RNA_NATIVE, "shuf": RNA_SHUF, "S2": RNA_S2, "S3": RNA_S3}
    PAIR_OK = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G"), ("G", "U"), ("U", "G")}

    def enumerate_containing(s, fix_pairs_0based):
        n = len(s)
        fp = {}
        for a, b in fix_pairs_0based:
            fp[a] = b
            fp[b] = a

        @lru_cache(None)
        def g(i, j):
            if i > j:
                return [()]
            out = []
            if i in fp:
                k = fp[i]
                if not (i < k <= j):
                    return []
                for l in g(i + 1, k - 1):
                    for r in g(k + 1, j):
                        out.append(((i, k),) + l + r)
                return out
            for r in g(i + 1, j):
                out.append(((i, -1),) + r)
            for k in range(i + 4, j + 1):
                if k in fp or (s[i], s[k]) not in PAIR_OK:
                    continue
                for l in g(i + 1, k - 1):
                    for r in g(k + 1, j):
                        out.append(((i, k),) + l + r)
            return out

        return g(0, n - 1)

    def db(n, st):
        a = ["."] * n
        for i, j in st:
            if j >= 0:
                a[i] = "("
                a[j] = ")"
        return "".join(a)

    per = {}
    fc_cache = {}
    for code, s in seqs.items():
        fc = RNA.fold_compound(s, md)
        ss, mfe = fc.mfe()
        ss2, pf = fc.pf()
        p_unpaired = fc.pr_structure("." * len(s))
        bpp = fc.bpp()
        per[code] = dict(
            sequence=s, mfe_kcal_mol=round(float(mfe), 2), mfe_structure=ss,
            p_fully_unpaired_percent=round(float(p_unpaired) * 100.0, 2),
            log_partition_function=round(float(pf), 5),
            max_base_pair_probability_percent=round(
                max(bpp[i][j] for i in range(1, 16) for j in range(i + 1, 16)) * 100.0, 3))
        fc_cache[code] = fc

    def stem_probability(code, pairs_1based):
        fc = fc_cache[code]
        s = seqs[code]
        fix0 = [(a - 1, b - 1) for a, b in pairs_1based]
        structs = enumerate_containing(s, fix0)
        items = []
        tot = 0.0
        for st in structs:
            d = db(len(s), st)
            p = float(fc.pr_structure(d))
            tot += p
            items.append(dict(structure=d, probability_percent=round(p * 100.0, 4)))
        bpp = fc.bpp()
        return dict(pairs_1based=pairs_1based, n_structures=len(items),
                    structures=sorted(items, key=lambda x: -x["probability_percent"]),
                    probability_all_pairs_formed_percent=round(tot * 100.0, 4),
                    individual_pair_bpp_percent=[round(bpp[a][b] * 100.0, 3) for a, b in pairs_1based])

    stem_shuf = stem_probability("shuf", [(1, 15), (2, 14), (3, 13)])
    stem_s3 = stem_probability("S3", [(2, 11), (3, 10), (4, 9)])
    # ChatGPT external cross-check (independent audit, 2026-12-29 20:33 KST)
    external = dict(
        source="ChatGPT 95-model independent statistical audit, 2026-12-29 20:33 KST (ViennaRNA 2.8.0, 37 C)",
        mfe_kcal_mol={"native": 0.00, "shuf": 0.00, "S2": 0.00, "S3": 0.00},
        p_fully_unpaired_percent={"native": 99.01, "shuf": 98.14, "S2": 96.61, "S3": 97.30},
        stem_probability_percent={"shuf_terminal_3bp": 0.646, "S3_internal_3bp": 1.219})
    local = dict(
        p_fully_unpaired_percent={k: per[k]["p_fully_unpaired_percent"] for k in seqs},
        mfe_kcal_mol={k: per[k]["mfe_kcal_mol"] for k in seqs},
        stem_probability_percent={"shuf_terminal_3bp": stem_shuf["probability_all_pairs_formed_percent"],
                                  "S3_internal_3bp": stem_s3["probability_all_pairs_formed_percent"]})
    agreement = dict(
        mfe_equal=all(abs(local["mfe_kcal_mol"][k] - external["mfe_kcal_mol"][k]) < 1e-9 for k in seqs),
        p_unpaired_max_abs_diff_pp=round(max(abs(local["p_fully_unpaired_percent"][k]
                                                 - external["p_fully_unpaired_percent"][k]) for k in seqs), 3),
        stem_shuf_abs_diff_pp=round(abs(local["stem_probability_percent"]["shuf_terminal_3bp"]
                                        - external["stem_probability_percent"]["shuf_terminal_3bp"]), 4),
        stem_s3_abs_diff_pp=round(abs(local["stem_probability_percent"]["S3_internal_3bp"]
                                      - external["stem_probability_percent"]["S3_internal_3bp"]), 4))
    assert agreement["mfe_equal"] and agreement["p_unpaired_max_abs_diff_pp"] < 0.005
    assert agreement["stem_shuf_abs_diff_pp"] < 0.01 and agreement["stem_s3_abs_diff_pp"] < 0.01
    return dict(
        tool="ViennaRNA 2.8.0 (Python RNA module; local calculation in this build)",
        conditions="37 C, free RNA (no protein), default dangles model (2); MFE and partition "
                   "function (pf) base-pair probabilities",
        per_rna=per,
        stem_shuf_terminal_3bp=stem_shuf,
        stem_s3_internal_3bp=stem_s3,
        external_cross_check=external,
        local_vs_external_agreement=agreement,
        interpretation="All four RNAs have MFE 0.00 kcal/mol (the minimum-free-energy structure is "
                       "fully unpaired) and are ≥96.6% unpaired in the Boltzmann ensemble, so a "
                       "stable free-RNA hairpin does not explain the result. The probability of the "
                       "3-pair stems is small in free RNA (shuf terminal 3 bp ~0.65%; S3 internal "
                       "3 bp ~1.22%). Protein-bound RNA structure induction cannot be excluded by "
                       "this free-RNA calculation. Note: the 1.60% figure for the shuf terminal "
                       "3-bp reverse complement is a sequence-feature frequency among same-"
                       "composition sequences, not a hairpin-formation probability.",
        note="ViennaRNA is not vendored in this package; the calculation is reproduced by this "
             "script when the RNA module is installed and is cross-checked against the external "
             "independent audit values above (same to two decimals).")


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(
        os.path.dirname(os.path.dirname(PKG)), "tmp", "af3_today_pm"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    assert os.path.isdir(af3_root), af3_root

    input_checks = verify_inputs_v140(af3_root)

    saved_conditions = dict(m01.CONDITIONS)
    try:
        m01.CONDITIONS = {k: dict(v) for k, v in JOBS.items()}
        rows, profiles = [], {}
        for key in ORDER:
            profiles[key] = {"per_nt": [], "sub2": []}
            for mm in range(5):
                row, prof = m01.analyze_model(af3_root, key, mm)
                assert row["ma_template_rows"] == 0
                assert row["has_clash"] == 0.0
                rows.append(row)
                profiles[key]["per_nt"].append(prof["per_nt"])
                profiles[key]["sub2"].extend(prof["sub2"])
    finally:
        m01.CONDITIONS = saved_conditions
    assert len(rows) == 25
    assert sum(len(profiles[k]["sub2"]) for k in ORDER) == sum(r["contacts_lt2_0"] for r in rows)

    ma_rows = {f"{r['condition']}_m{r['model']}": r["ma_template_rows"] for r in rows}
    template_dirs = [k for k in ORDER if os.path.isdir(os.path.join(af3_root, JOBS[k]["dir"], "templates"))]
    assert len(template_dirs) == 0 and sum(ma_rows.values()) == 0

    chain_ver = {}
    for key in ORDER:
        rr = [r for r in rows if r["condition"] == key]
        c = JOBS[key]
        chain_ver[key] = dict(
            input_chain_order=["protein", "rna"], output_chain_order_by_id=["protein", "rna"],
            chain_map={"A": "protein", "B": "rna"},
            protein_sequence_from_cif=PROT[c["protein"]]["sequence"],
            rna_sequence_from_cif=c["rna"],
            protein_len=PROT[c["protein"]]["length"], rna_len=15,
            token_counts=rr[0]["token_counts"], atom_counts=rr[0]["atom_counts"],
            all_5_models_identical=True, rearranged=False)

    job_summaries = {key: job_summary([r for r in rows if r["condition"] == key]) for key in ORDER}

    # summary-JSON B->A chain_pair_pae_min values (analyze_model stores only full-data B->A)
    ba_summary = {}
    for key in ORDER:
        vals = []
        for mm in range(5):
            sfile = os.path.join(af3_root, JOBS[key]["dir"], f"{JOBS[key]['stem']}_summary_confidences_{mm}.json")
            vals.append(float(json.load(open(sfile))["chain_pair_pae_min"][1][0]))
        ba_summary[key] = vals
    for key in ORDER:
        assert abs(float(np.median(ba_summary[key])) - job_summaries[key]["medians"]["pae_min_B_to_A"]) <= 0.06, key

    for key in ORDER:
        js = job_summaries[key]
        assert len(js["iptm_values"]) == 5 and len(js["pae_min_summary_values"]) == 5
        assert all(0.0 <= v <= 1.0 for v in js["iptm_values"] + js["ranking_score_values"])

    # ------------------------------------------------------------------ previous jobs (v1.2.0 core + v1.3.0)
    core = json.load(open(os.path.join(RESULTS, "summary_metrics.json"), encoding="utf-8"))
    S13 = core["v13_2x2_supplement"]
    assert S13["version"] == "1.3.0" and len(S13["models"]) == 25

    def model_values(mdict):
        return dict(iptm=[m["iptm"] for m in mdict],
                    paesum=[m["pair_pae_min_AB_summary"] for m in mdict],
                    paefull=[m["pae_min_A_to_B"] for m in mdict],
                    paeba=[m["pae_min_B_to_A"] for m in mdict],
                    plddt_rna=[m["plddt_rna_all"] for m in mdict],
                    rank=[m["ranking_score"] for m in mdict],
                    c35=[m["contacts_lt3_5"] for m in mdict],
                    c2035=[m["contacts_2_0_3_5"] for m in mdict])

    J = {}
    for cond, jid in (("native", "v120_native_186001"), ("shuf", "v120_shuf_186002"),
                      ("paralog", "v120_paralog_186003")):
        ms = [m for m in core["models"] if m["condition"] == cond]
        assert len(ms) == 5
        J[jid] = dict(protein="A0A0E0RS31" if cond != "paralog" else "I1RW29",
                      rna=("shuf" if cond == "shuf" else "native"), seed=ms[0]["seed"],
                      job_name=ms[0]["job_name"], source="v1.2.0 core (condition %s)" % cond,
                      **model_values(ms))
    for jid in S13["design"]["order"]:
        ms = [m for m in S13["models"] if m["condition"] == jid]
        assert len(ms) == 5
        J[jid] = dict(protein=JOBS.get(jid, {}).get("protein", None),
                      rna=("shuf" if ms[0]["rna"] == RNA_SHUF else "native"), seed=ms[0]["seed"],
                      job_name=ms[0]["job_name"], source="v1.3.0 supplement",
                      **model_values(ms))
    # protein labels for v1.3.0 jobs (from v1.3.0 design)
    for jid, d in S13["design"]["jobs"].items():
        J[jid]["protein"] = d["protein"]
    for key in ORDER:
        ms = [r for r in rows if r["condition"] == key]
        J[key] = dict(protein=JOBS[key]["protein"],
                      rna=JOBS[key]["rna_code"], seed=JOBS[key]["seed"],
                      job_name=JOBS[key]["job"], source="v1.4.0 supplement",
                      **model_values(ms))
    assert J["v120_paralog_186003"]["protein"] == "I1RW29" and J["v120_paralog_186003"]["seed"] == "186003"
    assert J["v120_native_186001"]["protein"] == "A0A0E0RS31" and J["v120_native_186001"]["seed"] == "186001"

    def med(x):
        return round(float(np.median(x)), 3)

    # ------------------------------------------------------------------ seed-matched comparisons
    COMPARISONS = [
        # (protein, control code, native job (same protein & seed), control job)
        ("A0A0E0RS31", "shufRNA", "186001", "v120_native_186001", "a0a_shuf_186001"),
        ("A0A0E0RS31", "shufRNA", "186003", "a0a_native_186003", "a0a_shuf_186003"),
        ("A0A0E0RS31", "S2", "186001", "v120_native_186001", "a0a_s2_186001"),
        ("A0A0E0RS31", "S3", "186001", "v120_native_186001", "a0a_s3_186001"),
        ("I1RW29", "shufRNA", "186001", "i1_native_186001", "i1_shuf_186001"),
        ("I1RW29", "shufRNA", "186003", "v120_paralog_186003", "i1_shuf_186003"),
        ("I1RW29", "S2", "186001", "i1_native_186001", "i1_s2_186001"),
        ("I1RW29", "S3", "186001", "i1_native_186001", "i1_s3_186001"),
    ]
    comparisons = []
    comp_index = {}
    for prot, ctrl, seed, nj, cj in COMPARISONS:
        nv, cv = J[nj]["iptm"], J[cj]["iptm"]
        gt = sum(1 for a in nv for b in cv if b > a)
        eq = sum(1 for a in nv for b in cv if b == a)
        lt = 25 - gt - eq
        loo25 = []
        for i, j in itertools.product(range(5), repeat=2):
            a = [x for t, x in enumerate(nv) if t != i]
            b = [x for t, x in enumerate(cv) if t != j]
            loo25.append(np.median(b) - np.median(a))
        loo10 = []
        for i in range(5):
            loo10.append(np.median(cv) - np.median([x for t, x in enumerate(nv) if t != i]))
        for j in range(5):
            loo10.append(np.median([x for t, x in enumerate(cv) if t != j]) - np.median(nv))
        nm, cm = med(nv), med(cv)
        entry = dict(
            protein=prot, control=ctrl, seed=seed, native_job=nj, control_job=cj,
            native_source=J[nj]["source"], control_source=J[cj]["source"],
            native_iptm_values=nv, control_iptm_values=cv,
            native_iptm_median=nm, control_iptm_median=cm,
            delta_iptm_median=round(cm - nm, 3),
            delta_iptm_mean=round(float(np.mean(cv) - np.mean(nv)), 3),
            cross_pairs_n=25, n_control_gt_native=gt, n_equal=eq, n_native_gt_control=lt,
            leave_one_out_one_each=dict(n_combinations=len(loo25), min=round(float(min(loo25)), 3),
                                        max=round(float(max(loo25)), 3),
                                        n_positive=int(sum(1 for v in loo25 if v > 0)),
                                        n_negative=int(sum(1 for v in loo25 if v < 0)),
                                        n_zero=int(sum(1 for v in loo25 if v == 0))),
            leave_one_out_single_side=dict(n_combinations=len(loo10), min=round(float(min(loo10)), 3),
                                           max=round(float(max(loo10)), 3)),
            native_pae_min_summary_median=med(J[nj]["paesum"]),
            control_pae_min_summary_median=med(J[cj]["paesum"]),
            delta_pae_min_summary=round(med(J[cj]["paesum"]) - med(J[nj]["paesum"]), 2),
            native_pae_min_full_median=med(J[nj]["paefull"]),
            control_pae_min_full_median=med(J[cj]["paefull"]),
            delta_pae_min_full=round(med(J[cj]["paefull"]) - med(J[nj]["paefull"]), 2),
            native_pae_min_BA_full_median=med(J[nj]["paeba"]),
            control_pae_min_BA_full_median=med(J[cj]["paeba"]),
            delta_pae_min_BA_full=round(med(J[cj]["paeba"]) - med(J[nj]["paeba"]), 2),
            native_rna_plddt_median=med(J[nj]["plddt_rna"]),
            control_rna_plddt_median=med(J[cj]["plddt_rna"]),
            delta_rna_plddt=round(med(J[cj]["plddt_rna"]) - med(J[nj]["plddt_rna"]), 2),
            native_contacts_lt3_5_median=med(J[nj]["c35"]),
            control_contacts_lt3_5_median=med(J[cj]["c35"]),
            native_contacts_2_0_3_5_median=med(J[nj]["c2035"]),
            control_contacts_2_0_3_5_median=med(J[cj]["c2035"]),
            native_ranking_median=med(J[nj]["rank"]),
            control_ranking_median=med(J[cj]["rank"]),
            note="descriptive only (pseudo-replicates; no inferential statistics)")
        comparisons.append(entry)
        comp_index[f"{prot}/{ctrl}/{seed}"] = entry

    def C(prot, ctrl, seed):
        return comp_index[f"{prot}/{ctrl}/{seed}"]

    # key numbers asserted against the independent audit
    assert C("A0A0E0RS31", "shufRNA", "186001")["delta_iptm_median"] == 0.23
    assert C("A0A0E0RS31", "shufRNA", "186003")["delta_iptm_median"] == 0.22
    assert C("A0A0E0RS31", "S2", "186001")["delta_iptm_median"] == 0.20
    assert C("A0A0E0RS31", "S3", "186001")["delta_iptm_median"] == 0.32
    assert C("I1RW29", "shufRNA", "186001")["delta_iptm_median"] == 0.07
    assert C("I1RW29", "shufRNA", "186003")["delta_iptm_median"] == -0.01
    assert C("I1RW29", "S2", "186001")["delta_iptm_median"] == 0.14
    assert C("I1RW29", "S3", "186001")["delta_iptm_median"] == 0.04
    assert [C("A0A0E0RS31", c, s)["n_control_gt_native"] for c, s in
            (("shufRNA", "186001"), ("shufRNA", "186003"), ("S2", "186001"), ("S3", "186001"))] == [23, 24, 23, 25]
    assert [C("I1RW29", c, s)["n_control_gt_native"] for c, s in
            (("shufRNA", "186001"), ("shufRNA", "186003"), ("S2", "186001"), ("S3", "186001"))] == [21, 14, 22, 22]

    # ------------------------------------------------------------------ correction (1): I1RW29 native seed 186003
    nat3 = J["v120_paralog_186003"]
    sh3 = J["i1_shuf_186003"]
    corr = dict(
        claim="Correction (1) of the 95-model independent audit: the existing raw data of the "
              "v1.2.0 core paralog condition (I1RW29 + native RNA, seed 186003) have median ipTM 0.430",
        v120_condition="paralog (I1RW29 364 aa + native RNA AUAUAUACGUUCCUC), seed 186003, "
                       "job CONJ186_I1RW29_nativeRNA",
        native_iptm_values=nat3["iptm"], native_iptm_median=med(nat3["iptm"]),
        native_iptm_mean=round(float(np.mean(nat3["iptm"])), 3),
        new_shuf_186003_iptm_values=sh3["iptm"], new_shuf_186003_iptm_median=med(sh3["iptm"]),
        new_shuf_186003_iptm_mean=round(float(np.mean(sh3["iptm"])), 3),
        delta_iptm_median=round(med(sh3["iptm"]) - med(nat3["iptm"]), 3),
        delta_iptm_mean=round(float(np.mean(sh3["iptm"]) - np.mean(nat3["iptm"])), 3),
        leave_one_out_one_each=comp_index["I1RW29/shufRNA/186003"]["leave_one_out_one_each"],
        reading="ΔipTM = −0.010 (median) / +0.004 (mean); leave-one-out range "
                f"{comp_index['I1RW29/shufRNA/186003']['leave_one_out_one_each']['min']:+.3f} to "
                f"{comp_index['I1RW29/shufRNA/186003']['leave_one_out_one_each']['max']:+.3f} "
                "— effectively a tie: the I1RW29 shufRNA reversal replicates at seed 186001 "
                "(+0.070) but not at seed 186003 (partial replication).")
    assert corr["native_iptm_median"] == 0.43 and corr["new_shuf_186003_iptm_median"] == 0.42
    assert corr["delta_iptm_median"] == -0.01 and corr["delta_iptm_mean"] == 0.004

    # ------------------------------------------------------------------ difference-in-differences (protein contrast)
    DID_SETS = {
        "shuf_186001": ("a0a_shuf_186001", "v120_native_186001", "i1_shuf_186001", "i1_native_186001"),
        "shuf_186003": ("a0a_shuf_186003", "a0a_native_186003", "i1_shuf_186003", "v120_paralog_186003"),
        "S2_186001": ("a0a_s2_186001", "v120_native_186001", "i1_s2_186001", "i1_native_186001"),
        "S3_186001": ("a0a_s3_186001", "v120_native_186001", "i1_s3_186001", "i1_native_186001"),
    }
    did_block = {}
    for name, (ac, an, ic, inn) in DID_SETS.items():
        A, AN, I, IN = J[ac]["iptm"], J[an]["iptm"], J[ic]["iptm"], J[inn]["iptm"]
        d = (np.median(A) - np.median(AN)) - (np.median(I) - np.median(IN))
        loo = []
        for a, b, c_, e in itertools.product(range(5), repeat=4):
            loo.append((np.median([x for t, x in enumerate(A) if t != a])
                        - np.median([x for t, x in enumerate(AN) if t != b]))
                       - (np.median([x for t, x in enumerate(I) if t != c_])
                          - np.median([x for t, x in enumerate(IN) if t != e])))
        did_block[name] = dict(
            control=name.split("_")[0], seed=name.split("_")[1],
            jobs=dict(a0a_control=ac, a0a_native=an, i1_control=ic, i1_native=inn),
            medians=dict(a0a_control=round(float(np.median(A)), 3), a0a_native=round(float(np.median(AN)), 3),
                         i1_control=round(float(np.median(I)), 3), i1_native=round(float(np.median(IN)), 3)),
            a0a_delta=round(float(np.median(A) - np.median(AN)), 3),
            i1_delta=round(float(np.median(I) - np.median(IN)), 3),
            did=round(float(d), 3),
            leave_one_out=dict(n_combinations=len(loo), min=round(float(min(loo)), 3),
                               max=round(float(max(loo)), 3),
                               n_positive=int(sum(1 for v in loo if v > 0)),
                               n_negative=int(sum(1 for v in loo if v < 0)),
                               n_zero=int(sum(1 for v in loo if v == 0)),
                               direction_maintained=bool(min(loo) > 0)))
    assert did_block["shuf_186001"]["did"] == 0.16
    assert did_block["shuf_186003"]["did"] == 0.23
    assert did_block["S2_186001"]["did"] == 0.06
    assert did_block["S3_186001"]["did"] == 0.28
    assert did_block["shuf_186001"]["leave_one_out"]["min"] == 0.05
    assert did_block["shuf_186001"]["leave_one_out"]["max"] == 0.205
    assert did_block["shuf_186001"]["leave_one_out"]["n_positive"] == 625
    assert did_block["shuf_186003"]["leave_one_out"]["n_positive"] == 625

    # S3 A0A0E0RS31 separation detail (audit): native max 0.420 < S3 min 0.500; both-side LOO range
    s3a = C("A0A0E0RS31", "S3", "186001")
    assert max(s3a["native_iptm_values"]) == 0.42 and min(s3a["control_iptm_values"]) == 0.50
    assert s3a["n_control_gt_native"] == 25
    assert s3a["leave_one_out_one_each"]["min"] == 0.305 and s3a["leave_one_out_one_each"]["max"] == 0.36

    # ------------------------------------------------------------------ PAE direction note (brief vs repository convention)
    pae_note = dict(
        repository_convention="primary PAE metric = chain_pair_pae_min protein->RNA (A->B) summary "
                              "field (as in v1.2.0 core and v1.3.0 supplement); B->A values are "
                              "also stored per model (pae_min_B_to_A)",
        finding="For the three I1RW29 jobs of this batch (i1_shuf_186003, i1_s2_186001, i1_s3_186001) "
                "the brief's PAE_min arrays equal the per-model minimum over BOTH directions "
                "min(A->B, B->A), not A->B alone; the A->B summary medians are 6.20 / 5.68 / 6.09 Å "
                "and the B->A summary medians are 7.12 / 5.19 / 6.11 Å. The independent audit's "
                "ΔPAE for I1RW29 S2 (−2.53 Å) and S3 (−1.90 Å) used the B->A-lower medians; on the "
                "consistent A->B convention they are −2.04 Å and −1.63 Å.",
        i1_pm_pae=dict(
            i1_shuf_186003=dict(A_to_B_summary=sorted(J["i1_shuf_186003"]["paesum"]),
                                B_to_A_summary=sorted(ba_summary["i1_shuf_186003"]),
                                B_to_A_summary_median=round(float(np.median(ba_summary["i1_shuf_186003"])), 2),
                                per_model_min_both=sorted(min(a, b) for a, b in zip(J["i1_shuf_186003"]["paesum"], ba_summary["i1_shuf_186003"]))),
            i1_s2_186001=dict(A_to_B_summary=sorted(J["i1_s2_186001"]["paesum"]),
                              B_to_A_summary=sorted(ba_summary["i1_s2_186001"]),
                              B_to_A_summary_median=round(float(np.median(ba_summary["i1_s2_186001"])), 2),
                              per_model_min_both=sorted(min(a, b) for a, b in zip(J["i1_s2_186001"]["paesum"], ba_summary["i1_s2_186001"]))),
            i1_s3_186001=dict(A_to_B_summary=sorted(J["i1_s3_186001"]["paesum"]),
                              B_to_A_summary=sorted(ba_summary["i1_s3_186001"]),
                              B_to_A_summary_median=round(float(np.median(ba_summary["i1_s3_186001"])), 2),
                              per_model_min_both=sorted(min(a, b) for a, b in zip(J["i1_s3_186001"]["paesum"], ba_summary["i1_s3_186001"])))))
    assert med(J["i1_shuf_186003"]["paesum"]) == 6.2 and round(float(np.median(ba_summary["i1_shuf_186003"])), 2) == 7.12
    assert med(J["i1_s2_186001"]["paesum"]) == 5.68 and round(float(np.median(ba_summary["i1_s2_186001"])), 2) == 5.19
    assert med(J["i1_s3_186001"]["paesum"]) == 6.09 and round(float(np.median(ba_summary["i1_s3_186001"])), 2) == 6.11

    # ------------------------------------------------------------------ clash analysis (25 new models)
    all_sub2 = [p for k in ORDER for p in profiles[k]["sub2"]]
    res_counts = Counter(p["protein_res"] for p in all_sub2)
    by_job_clash = {}
    for key in ORDER:
        rr = [r for r in rows if r["condition"] == key]
        by_job_clash[key] = dict(
            n_models=5, n_models_has_clash_0=sum(1 for r in rr if r["has_clash"] == 0.0),
            n_models_min_dist_lt2=sum(1 for r in rr if r["min_prot_rna_dist"] < 2.0),
            n_models_min_dist_lt1_5=sum(1 for r in rr if r["min_prot_rna_dist"] < 1.5),
            n_models_sub2_pairs_gt0=sum(1 for r in rr if r["contacts_lt2_0"] > 0),
            sub2_pairs_total=sum(r["contacts_lt2_0"] for r in rr),
            sub15_pairs_total=sum(r["contacts_lt1_5"] for r in rr),
            min_prot_rna_dist_range=[min(r["min_prot_rna_dist"] for r in rr),
                                     max(r["min_prot_rna_dist"] for r in rr)],
            sub2_pairs_range=[min(r["contacts_lt2_0"] for r in rr), max(r["contacts_lt2_0"] for r in rr)],
            models=[dict(model=r["model"], min_prot_rna_dist=r["min_prot_rna_dist"],
                         contacts_lt2_0=r["contacts_lt2_0"], contacts_lt1_5=r["contacts_lt1_5"],
                         has_clash=r["has_clash"], min_prot_rna_pair=r["min_prot_rna_pair"])
                    for r in rr])
    examples = []
    for p in sorted(all_sub2, key=lambda x: (x["dist"], x["condition"], x["model"],
                                              x["protein_res"], x["rna_res"]))[:7]:
        examples.append(dict(condition=p["condition"], model=p["model"],
                             pair=f"{p['protein_res']} {p['protein_aa']} {p['protein_atom']} - "
                                  f"nt{p['rna_res']} {p['rna_base']} {p['rna_atom']}",
                             dist=p["dist"]))
    clash = dict(
        n_models=25,
        n_models_has_clash_0=sum(1 for r in rows if r["has_clash"] == 0.0),
        n_models_min_dist_lt2=sum(1 for r in rows if r["min_prot_rna_dist"] < 2.0),
        n_models_min_dist_lt1_5=sum(1 for r in rows if r["min_prot_rna_dist"] < 1.5),
        n_models_sub2_pairs_gt0=sum(1 for r in rows if r["contacts_lt2_0"] > 0),
        total_sub2_pairs=sum(r["contacts_lt2_0"] for r in rows),
        total_sub15_pairs=sum(r["contacts_lt1_5"] for r in rows),
        global_min_dist=min(r["min_prot_rna_dist"] for r in rows),
        global_min_pair=[r["min_prot_rna_pair"] for r in rows
                         if r["min_prot_rna_dist"] == min(x["min_prot_rna_dist"] for x in rows)][0],
        by_job=by_job_clash,
        definition="protein-RNA heavy-atom atom pairs < 2.0 A (no vdW-radius adjustment); "
                   "AF3 summary has_clash is 0.0 in 25/25 new models and does not flag these local overlaps",
        sub2_pair_residue_counts=dict(sorted(((int(k), int(v)) for k, v in res_counts.items()))),
        sub2_pair_residue_top=sorted([(int(r), int(n)) for r, n in res_counts.items()],
                                     key=lambda x: (-x[1], x[0]))[:12],
        examples=examples,
        sub2_by_model=[dict(condition=r["condition"], short=r["short"], model=r["model"],
                            n_sub2=r["contacts_lt2_0"], n_sub15=r["contacts_lt1_5"],
                            min_dist=r["min_prot_rna_dist"], has_clash=r["has_clash"])
                       for r in rows])

    # ------------------------------------------------------------------ ranking (25 new models)
    rform_res = [abs(r["ranking_residual"]) for r in rows]
    top_row = max(rows, key=lambda r: r["ranking_score"])
    fd_a = [r["fraction_disordered"] for r in rows if r["protein_len"] == 425]
    fd_i = [r["fraction_disordered"] for r in rows if r["protein_len"] == 364]
    ranking = dict(
        ranking_formula="empirical identity (25 new models, two-decimal inputs): "
                        "ranking_score = 0.8*ipTM + 0.2*pTM + 0.5*fraction_disordered",
        max_abs_residual=round(max(rform_res), 4),
        max_by_job={k: round(max(r["ranking_score"] for r in rows if r["condition"] == k), 3) for k in ORDER},
        median_by_job={k: job_summaries[k]["medians"]["ranking_score"] for k in ORDER},
        mean_by_job={k: job_summaries[k]["means"]["ranking_score"] for k in ORDER},
        top_model=dict(condition=top_row["condition"], model=top_row["model"],
                       ranking_score=top_row["ranking_score"], iptm=top_row["iptm"],
                       pae_min_A_to_B=top_row["pae_min_A_to_B"]),
        fraction_disordered_by_job={k: job_summaries[k]["stats"]["fraction_disordered"] for k in ORDER},
        fraction_disordered_A0A0E0RS31=dict(min=round(min(fd_a), 3), max=round(max(fd_a), 3)),
        fraction_disordered_I1RW29=dict(min=round(min(fd_i), 3), max=round(max(fd_i), 3)),
        explanation="fraction_disordered is 0.53-0.54 for A0A0E0RS31 (15 models) and 0.20-0.24 for "
                    "I1RW29 (10 models); +0.5*fraction_disordered adds ~+0.13-0.16 to the A0A0E0RS31 "
                    "ranking scores. The highest ranking_score among the 25 new models is "
                    f"{top_row['condition']} m{top_row['model']} ({top_row['ranking_score']:.2f}). "
                    "ranking_score contains 0.8*ipTM and is not an independent confirmation.",
        by_job={k: [dict(model=r["model"], ranking_score=r["ranking_score"], iptm=r["iptm"],
                         ptm=r["ptm"], fraction_disordered=r["fraction_disordered"],
                         pae_min_A_to_B=r["pae_min_A_to_B"], contacts_lt3_5=r["contacts_lt3_5"])
                    for r in rows if r["condition"] == k] for k in ORDER})
    assert ranking["max_abs_residual"] <= 0.01, ranking["max_abs_residual"]

    # ------------------------------------------------------------------ sequence verification + RNA structure
    seqv = seq_verification()
    rna_ss = rna_secondary_structure()

    # ------------------------------------------------------------------ output block
    supp = dict(
        version=VERSION, date=DATE, update=UPDATE_TS,
        title="v1.4.0 supplement — dinucleotide-matched S2/S3 control RNAs and the I1RW29 x "
              "shufRNA seed-186003 replicate (5 jobs x 5 models = 25 models; template-free)",
        status="v1.4.0 local supplement — local-only commit, NOT pushed; GitHub main remains "
               "v1.3.0 (e99a281); published record v1.0.0 (Release v1.0.0 id 500668240; Zenodo "
               "record 25713266; Version DOI 10.5281/zenodo.25713266; Concept DOI "
               "10.5281/zenodo.25713265); no v1.4.0 Release or Zenodo record. The v1.2.0 core "
               "15-model numbers and v1.3.0 25-model numbers are unchanged.",
        design=dict(
            n_jobs=5, n_models=25, models_per_job=5,
            rna_controls=dict(native=RNA_NATIVE, shuf=RNA_SHUF, S2=RNA_S2, S3=RNA_S3),
            order=ORDER,
            jobs={k: dict(short=JOBS[k]["short"], label=JOBS[k]["label"], protein=JOBS[k]["protein"],
                          protein_len=PROT[JOBS[k]["protein"]]["length"], rna=JOBS[k]["rna"],
                          rna_code=JOBS[k]["rna_code"], rna_name=JOBS[k]["rna_name"],
                          seed=JOBS[k]["seed"], dir=JOBS[k]["dir"], stem=JOBS[k]["stem"],
                          job_name=JOBS[k]["job"], input_json="inputs/" + JOBS[k]["input_json"],
                          input_sha256=input_checks[k]["input_sha256"],
                          tokens=sum(JOBS[k]["expected_tokens"].values()),
                          token_counts=JOBS[k]["expected_tokens"],
                          atom_counts=JOBS[k]["expected_atoms"]) for k in ORDER},
            note="5 AF3 jobs run on the evening of 2026-12-29 (KST): S2/S3 are dinucleotide-matched "
                 "control RNAs (same dinucleotide counts as the native 15-mer, both 4-nt flanks "
                 "preserved, AUACGUU removed, 4 positions different from native) designed in the "
                 "95-model independent statistical audit (2026-12-29 20:33 KST); i1_shuf_186003 "
                 "completes the second seed of the I1RW29 x shufRNA cell. With the v1.2.0 core "
                 "(3 jobs) and v1.3.0 supplement (5 jobs) the package now holds 13 jobs x 5 models "
                 "= 65 models."),
        input_checks=input_checks,
        chain_verification=dict(n_models_verified=25, all_verified=True, by_job=chain_ver,
                                rearrangement={k: dict(rearranged=False) for k in ORDER}),
        template_free=dict(n_jobs=5, all_useStructureTemplate_false=all(
            v["useStructureTemplate"] is False for v in input_checks.values()),
            n_template_dirs=len(template_dirs), ma_template_rows_total=int(sum(ma_rows.values())),
            ma_template_rows_by_model=ma_rows),
        models=rows,
        job_summaries=job_summaries,
        sequence_verification=seqv,
        effect_sizes=dict(
            note="Descriptive only: the 5 models per job are diffusion samples from one seed "
                 "(pseudo-replicates); AF3 m0-m4 are ranked models, not independent replicates. "
                 "No inferential statistics (no p-values, no paired tests). Δ = control − native "
                 "(seed-matched); for PAE a negative Δ means the control is lower (better). "
                 "PAE Δ uses the repository convention protein->RNA (A->B) summary median; "
                 "the *_BA_full_* fields are full-data RNA->protein (B->A) medians for transparency.",
            comparisons=comparisons,
            difference_in_differences=did_block),
        correction_i1rw29_native_seed186003=corr,
        pae_direction_note=pae_note,
        rna_secondary_structure=rna_ss,
        clash_analysis_v140=clash,
        ranking_score_v140=ranking,
        interpretation=(
            "Across the protein and RNA conditions tested, the hypothesis that the native RNA "
            "carrying the AUACGUU motif gives higher AF3 interface prediction confidence with "
            "A0A0E0RS31 is not supported: every control tested (shufRNA seeds 186001/186003, "
            "dinucleotide-matched S2 and S3) scores higher than the seed-matched native RNA for "
            "A0A0E0RS31 (ΔipTM +0.20 to +0.32; cross pairs 23/25 for S2 and 25/25 for S3). For I1RW29 the "
            "shufRNA direction replicates at seed 186001 (+0.070, 21/25) but is a tie at seed "
            "186003 (native 0.430 vs shufRNA 0.420; ΔipTM −0.010; mean +0.004), and S2/S3 are "
            "higher at seed 186001 (+0.140 / +0.040). The protein-level effect difference (DiD) "
            "is positive for every control (+0.160, +0.230, +0.060, +0.280). S2/S3 are controls "
            "for the necessity of the full AUACGUU motif, not a proof of sequence non-specificity "
            "(UCGU and UACC are newly created and CGU is conserved in all 12 constraint-"
            "satisfying sequences; S3 has an internal 3-bp stem U2-A11/A3-U10/U4-G9). Free-RNA "
            "secondary structure (ViennaRNA 2.8.0, 37 C) is fully unpaired in the MFE structure "
            "for all four RNAs (≥96.6% unpaired), so stable free-RNA hairpins do not explain the "
            "result; protein-bound structure induction remains possible. This is not proof of "
            "absence of binding, affinity, motif recognition or cleavage."),
        recommended_wording=dict(
            ko="A0A0E0RS31에서 AUACGUU 함유 native RNA가 더 높은 계면 예측 신뢰도를 나타낼 것이라는 "
               "가설은 이번 대조 조건에서 지지되지 않았으며(조성·이염기 보존 셔플과 S2/S3 대조 모두 우세), "
               "I1RW29의 역전은 seed 186001에서만 재현되고 seed 186003에서는 사실상 동률이었다. "
               "기존 셔플의 말단 역상보성만으로 역전을 설명하기도 어려워졌다. 다만 실제 결합 친화도, "
               "모티프 인식 및 절단 기능의 부재까지 입증되지는 않았다.",
            en="The hypothesis that the AUACGUU-containing native RNA gives higher AF3 interface "
               "prediction confidence in A0A0E0RS31 was not supported in these control conditions; "
               "the I1RW29 reversal replicated at seed 186001 but was effectively a tie at seed "
               "186003. The terminal reverse complement of the original shuffle no longer explains "
               "the reversal, but absence of binding affinity, motif recognition and cleavage "
               "function is not proven."),
        audit_verdict_from_independent_audit=dict(
            source="ChatGPT 95-model independent statistical audit, 2026-12-29 20:33 KST",
            verdicts=dict(
                S2_S3_control_design="통과, 잔여 편향 존재 (pass, residual bias exists)",
                A0A0E0RS31_reversal="견고한 기술적 결과 (robust technical result)",
                I1RW29_reversal="부분 재현 (partial replication)",
                v140_supplement="GO")),
        limitations=[
            "Single seed per job: 5 models per job are 5 diffusion samples from one seed (pseudo-replicates); AF3 m0-m4 are ranked models; no inferential statistics.",
            "S2/S3 conserve CGU (all 12/12 constraint-satisfying sequences), create UCGU and UACC, and S2 also conserves CGUU — they test the necessity of the full AUACGUU motif only, not sequence non-specificity in general.",
            "S3 contains an internal 3-bp stem candidate (U2-A11, A3-U10, U4-G9; last is a G-U wobble) and a 4-nt loop (nt 5-8); free-RNA probability of this stem is ~1.22% (ViennaRNA 2.8.0, 37 C).",
            "Free-RNA secondary structure (ViennaRNA, 37 C) is not the protein-bound state; protein-induced RNA structure remains possible.",
            "ranking_score contains 0.8*ipTM, so ranking_score is not an independent confirmation of interface confidence.",
            "15-nt RNA (4-nt flanks); the original motif is 7 nt (AU|ACGUU); longer RNA / structured context may change the outcome.",
            "has_clash = 0.0 is a global-threshold flag: local protein-RNA heavy-atom overlaps < 2.0 A occur in the new models and are reported in clash_analysis_v140.",
            "AF3 interface prediction confidence is not binding or affinity; no wet-lab data; not peer reviewed; the 1-nt variant (C8->G8) and a protein-only apo baseline were NOT executed/run.",
            "v1.4.0 is a local-only commit (NOT pushed; GitHub main remains v1.3.0 (e99a281); Release v1.0.0 and existing DOI unchanged)."],
        qa_anchors_v140=dict(
            n_jobs=5, n_models=25,
            ma_template_rows_total=int(sum(ma_rows.values())), n_template_dirs=len(template_dirs),
            has_clash_zero_models=sum(1 for r in rows if r["has_clash"] == 0.0),
            input_checks_ok=sum(1 for v in input_checks.values()
                                if v["packaged_input_identical"] and v["useStructureTemplate"] is False
                                and v["protein_equals_expected"] and v["rna_equals_expected"]
                                and not v["template_dir_present"]),
            iptm_medians_by_job={k: job_summaries[k]["medians"]["iptm"] for k in ORDER},
            pae_min_summary_medians_by_job={k: round(float(np.median(job_summaries[k]["pae_min_summary_values"])), 2) for k in ORDER},
            pae_min_full_data_medians_by_job={k: job_summaries[k]["medians"]["pae_min_A_to_B"] for k in ORDER},
            ranking_medians_by_job={k: job_summaries[k]["medians"]["ranking_score"] for k in ORDER},
            n_models_sub2_gt0=clash["n_models_sub2_pairs_gt0"],
            total_sub2_pairs=clash["total_sub2_pairs"],
            total_sub15_pairs=clash["total_sub15_pairs"],
            global_min_dist=clash["global_min_dist"],
            ranking_max_abs_residual=ranking["max_abs_residual"],
            ranking_top_model=ranking["top_model"],
            correction_i1rw29_native_186003_median=corr["native_iptm_median"],
            correction_i1rw29_shuf_186003_delta=corr["delta_iptm_median"],
            delta_iptm_by_comparison={f"{c['protein']}/{c['control']}/{c['seed']}": c["delta_iptm_median"]
                                      for c in comparisons},
            cross_pairs_control_gt_native={f"{c['protein']}/{c['control']}/{c['seed']}": c["n_control_gt_native"]
                                           for c in comparisons},
            did_by_control={k: v["did"] for k, v in did_block.items()},
            did_loo_positive={k: v["leave_one_out"]["n_positive"] for k, v in did_block.items()},
            s2_equals=RNA_S2, s3_equals=RNA_S3,
            enumeration_660=seqv["enumeration"]["n_dinuc_first_base_fixed"],
            enumeration_12=seqv["enumeration"]["n_both_4nt_ends_fixed"],
            enumeration_3=seqv["enumeration"]["n_both_ends_and_AUACGUU_min_mismatch_ge_3"],
            enumeration_2=seqv["enumeration"]["n_both_ends_motif_mismatch_ge_3_and_exact_4_differences"],
            selected_equals_S2_S3=seqv["enumeration"]["selected_equals_S2_S3"],
            all_12_preserve_CGU=seqv["enumeration"]["all_12_preserve_CGU"],
            vienna_p_unpaired={k: rna_ss["per_rna"][k]["p_fully_unpaired_percent"] for k in ("native", "shuf", "S2", "S3")},
            vienna_mfe={k: rna_ss["per_rna"][k]["mfe_kcal_mol"] for k in ("native", "shuf", "S2", "S3")},
            vienna_stem_shuf=rna_ss["stem_shuf_terminal_3bp"]["probability_all_pairs_formed_percent"],
            vienna_stem_s3=rna_ss["stem_s3_internal_3bp"]["probability_all_pairs_formed_percent"]))

    # ------------------------------------------------------------------ write dedicated files
    with open(os.path.join(RESULTS, "v140_controls_summary.json"), "w", encoding="utf-8") as f:
        json.dump(supp, f, ensure_ascii=False, indent=1)
        f.write("\n")

    cols = ["condition", "short", "model", "seed", "job_name", "protein_id", "protein_len",
            "rna", "rna_len", "iptm", "ptm", "ranking_score", "has_clash", "fraction_disordered",
            "pair_iptm_A_B", "pair_pae_min_AB_summary", "pae_min_A_to_B", "pae_median_A_to_B",
            "pae_min_B_to_A", "pae_median_B_to_A", "pae_median_AA", "pae_min_AA",
            "plddt_protein_CA", "plddt_protein_all", "plddt_protein_residue_median",
            "plddt_duf_mean", "plddt_nonduf_mean", "plddt_rna_all", "plddt_rna_P", "plddt_rna_median",
            "contacts_lt3_5", "contacts_lt4_0", "contacts_lt2_0", "contacts_lt1_5",
            "contacts_2_0_3_5", "contacts_2_0_3_5_duf", "contacts_lt3_5_duf", "contacts_lt2_0_duf",
            "min_prot_rna_dist", "n_contact_res", "n_contact_res_in_duf", "n_contact_res_out_duf",
            "contact_pairs_duf", "contact_pairs_out_duf", "n_contact_nts", "rna_pos5_11_contacts",
            "rna_pos5_11_contact_frac", "scissile_contacts", "ma_template_rows", "n_tokens",
            "atoms_A", "atoms_B", "ranking_formula_value", "ranking_residual",
            "plddt_max_abs_diff_cif_vs_fulldata"]
    with open(os.path.join(RESULTS, "v140_models_25.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(k) for k in cols])

    with open(os.path.join(RESULTS, "v140_clashes_25.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "seed", "dist_A", "protein_res", "protein_aa",
                    "protein_atom", "protein_in_duf", "rna_res", "rna_base", "rna_atom",
                    "has_clash_flag"])
        for p in sorted(all_sub2, key=lambda x: (ORDER.index(x["condition"]), x["model"], x["dist"])):
            w.writerow([p["condition"], p["short"], p["model"], p["seed"], p["dist"],
                        p["protein_res"], p["protein_aa"], p["protein_atom"], int(p["in_duf"]),
                        p["rna_res"], p["rna_base"], p["rna_atom"], p["has_clash"]])

    with open(os.path.join(RESULTS, "v140_clashes_summary_25.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "has_clash_flag", "fraction_disordered",
                    "n_pairs_lt2_0", "n_pairs_lt1_5", "min_dist_A", "min_pair"])
        for r in rows:
            mp = r["min_prot_rna_pair"]
            w.writerow([r["condition"], r["short"], r["model"], r["has_clash"],
                        r["fraction_disordered"], r["contacts_lt2_0"], r["contacts_lt1_5"],
                        r["min_prot_rna_dist"],
                        f"{mp['protein_res']}{mp['protein_aa']} {mp['protein_atom']}-nt{mp['rna_res']}{mp['rna_base']} {mp['rna_atom']}"])

    with open(os.path.join(RESULTS, "v140_contacts_per_nucleotide_25.csv"), "w", newline="",
              encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "nt", "rna_base", "contacts_lt3_5",
                    "min_dist_A", "n_protein_res", "in_motif_5_11"])
        for key in ORDER:
            for mm in range(5):
                for e in profiles[key]["per_nt"][mm]:
                    w.writerow([key, JOBS[key]["short"], mm, e["nt"], e["base"],
                                e["contacts_lt3_5"], e["min_dist"], e["n_protein_res"],
                                int(MOTIF_POS(e["nt"]))])

    # ------------------------------------------------------------------ merge into summary_metrics.json
    core["v14_dinuc_controls_supplement"] = supp
    core["version"] = VERSION
    core["date"] = DATE
    core["update"] = UPDATE_TS
    with open(os.path.join(RESULTS, "summary_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(core, f, ensure_ascii=False, indent=1)
        f.write("\n")

    print(f"wrote results/v140_controls_summary.json ({os.path.getsize(os.path.join(RESULTS, 'v140_controls_summary.json'))} bytes)")
    print(f"wrote v140_models_25.csv (25 rows), v140_clashes_25.csv ({len(all_sub2)} pairs), "
          f"v140_clashes_summary_25.csv (25 rows), v140_contacts_per_nucleotide_25.csv (375 rows)")
    print("merged v14_dinuc_controls_supplement into results/summary_metrics.json")
    for key in ORDER:
        js = job_summaries[key]
        print(f"{key:18s} ipTM med {js['medians']['iptm']:.2f} ({js['iptm_values']}) | "
              f"PAE min(summary) {js['pae_min_summary_values']} | "
              f"PAE min(full) med {js['medians']['pae_min_A_to_B']:.1f} | "
              f"rank med {js['medians']['ranking_score']:.2f} | "
              f"<3.5 med {js['medians']['contacts_lt3_5']:.0f} | "
              f"<2.0 total {js['sub2_pairs_total']} | min {js['ranges']['min_prot_rna_dist']}")
    print("clash v140:", clash["n_models_has_clash_0"], "/25 has_clash 0; models <2.0 A:",
          clash["n_models_min_dist_lt2"], "pairs:", clash["total_sub2_pairs"],
          "pairs <1.5 A:", clash["total_sub15_pairs"], "global min:", clash["global_min_dist"])
    for c in comparisons:
        print(f"  {c['protein']:10s} {c['control']:7s} seed {c['seed']} ΔipTM {c['delta_iptm_median']:+.3f} "
              f"gt {c['n_control_gt_native']}/25 LOO25 {c['leave_one_out_one_each']['min']:+.3f}..{c['leave_one_out_one_each']['max']:+.3f} "
              f"ΔPAE {c['delta_pae_min_summary']:+.2f}")
    print("DiD:", {k: v["did"] for k, v in did_block.items()})
    print("ViennaRNA P(unpaired):", {k: rna_ss["per_rna"][k]["p_fully_unpaired_percent"] for k in ("native", "shuf", "S2", "S3")},
          "stem:", rna_ss["local_vs_external_agreement"])


def MOTIF_POS(nt):
    return m01.MOTIF_START <= nt <= m01.MOTIF_END


if __name__ == "__main__":
    main()
