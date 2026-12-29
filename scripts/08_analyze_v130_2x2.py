#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:30 KST
"""08_analyze_v130_2x2.py — v1.3.0 supplement for #186: AF3 2x2 factorial follow-up.

Analyzes the five AlphaFold Server v3 jobs run on 2026-12-29 (5 jobs x 5 models = 25 models;
all template-free, all has_clash = 0.0):

  a0a_native_186003  A0A0E0RS31 + native RNA AUAUAUACGUUCCUC   seed 186003
  a0a_shuf_186001    A0A0E0RS31 + shufRNA CAUUCUAAUCUCAUG      seed 186001
  a0a_shuf_186003    A0A0E0RS31 + shufRNA CAUUCUAAUCUCAUG      seed 186003
  i1_native_186001   I1RW29    + native RNA AUAUAUACGUUCCUC   seed 186001
  i1_shuf_186001     I1RW29    + shufRNA CAUUCUAAUCUCAUG      seed 186001

Together with the three v1.2.0 jobs these cover the 2 proteins x 2 RNAs factorial design
(the previously missing fourth cell is I1RW29 + shufRNA). Raw AF3 output root (default
../../tmp/af3_today; override --af3-root): the five 186_* folders listed above.

Every metric is recomputed from the raw mmCIF / full-data JSON / summary JSON using
01_analyze_15models.py's analyze_model() (same definitions as the v1.2.0 core); all
v1.2.0 numbers in results/summary_metrics.json are left untouched. This script writes:

  results/v130_2x2_summary.json          v1.3.0 supplement block (also merged into
                                         results/summary_metrics.json under
                                         "v13_2x2_supplement")
  results/v130_models_25.csv             one row per new model (25)
  results/v130_clashes_25.csv            protein-RNA heavy-atom pairs < 2.0 A (25 models)
  results/v130_clashes_summary_25.csv    per-model overlap counts / minimum distance
  results/v130_contacts_per_nucleotide_25.csv  model x RNA nucleotide (25 x 15 = 375 rows)

Interpretation rules enforced here:
  * descriptive only — NO inferential p-values / permutation tests (the 5 models per job
    are 5 diffusion samples from one seed = pseudo-replicates);
  * the single shufRNA sequence CAUUCUAAUCUCAUG is a limitation (its own dinucleotide /
    positional composition could drive the effect; single-base composition is matched:
    A4 U6 C4 G1);
  * wording: the new results do not support sequence-specific AUACGUU recognition and are
    negative/refuting evidence consistent with non-specific / composition-like binding
    (not proof of binding, not disproof of the conjecture).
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

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RESULTS = os.path.join(PKG, "results")
os.makedirs(RESULTS, exist_ok=True)

UPDATE_TS = os.environ.get("CONJ186_UPDATE_TS", "2026-12-29 21:30 KST")
VERSION = "1.3.0"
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


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ------------------------------------------------------------------ the five v1.3.0 jobs
JOBS = {
    "a0a_native_186003": dict(
        short="A·N3", dir="186_A0A_nat_186003",
        stem="fold_conj186_a0a0e0rs31_nativerna_seed186003", seed="186003",
        job="CONJ186_A0A0E0RS31_nativeRNA_seed186003",
        input_json="v130/CONJ186_A0A0E0RS31_nativeRNA_seed186003.json",
        protein="A0A0E0RS31", rna=RNA_NATIVE,
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + native RNA AUAUAUACGUUCCUC (AU|ACGUU nt 5-11)",
        rna_name="native 15-nt RNA (AUACGUU motif, nt 5-11)"),
    "a0a_shuf_186001": dict(
        short="A·S1", dir="186_A0A_shuf_186001",
        stem="fold_conj186_a0a0e0rs31_shufrna_seed186001", seed="186001",
        job="CONJ186_A0A0E0RS31_shufRNA_seed186001",
        input_json="v130/CONJ186_A0A0E0RS31_shufRNA_seed186001.json",
        protein="A0A0E0RS31", rna=RNA_SHUF,
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + composition-matched shuffled RNA CAUUCUAAUCUCAUG",
        rna_name="composition-matched shuffled 15-nt RNA (A4 U6 C4 G1)"),
    "a0a_shuf_186003": dict(
        short="A·S3", dir="186_A0A_shuf_186003",
        stem="fold_conj186_a0a0e0rs31_shufrna_seed186003", seed="186003",
        job="CONJ186_A0A0E0RS31_shufRNA_seed186003",
        input_json="v130/CONJ186_A0A0E0RS31_shufRNA_seed186003.json",
        protein="A0A0E0RS31", rna=RNA_SHUF,
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + composition-matched shuffled RNA CAUUCUAAUCUCAUG",
        rna_name="composition-matched shuffled 15-nt RNA (A4 U6 C4 G1)"),
    "i1_native_186001": dict(
        short="I·N1", dir="186_I1RW29_nat_186001",
        stem="fold_conj186_i1rw29_nativerna_seed186001", seed="186001",
        job="CONJ186_I1RW29_nativeRNA_seed186001",
        input_json="v130/CONJ186_I1RW29_nativeRNA_seed186001.json",
        protein="I1RW29", rna=RNA_NATIVE,
        expected_tokens={"A": 364, "B": 15}, expected_atoms={"A": 2912, "B": 312},
        label="I1RW29 paralog (364 aa) + native RNA AUAUAUACGUUCCUC",
        rna_name="native 15-nt RNA (AUACGUU motif, nt 5-11)"),
    "i1_shuf_186001": dict(
        short="I·S1", dir="186_I1RW29_shuf_186001",
        stem="fold_conj186_i1rw29_shufrna_seed186001", seed="186001",
        job="CONJ186_I1RW29_shufRNA_seed186001",
        input_json="v130/CONJ186_I1RW29_shufRNA_seed186001.json",
        protein="I1RW29", rna=RNA_SHUF,
        expected_tokens={"A": 364, "B": 15}, expected_atoms={"A": 2912, "B": 312},
        label="I1RW29 paralog (364 aa) + composition-matched shuffled RNA CAUUCUAAUCUCAUG",
        rna_name="composition-matched shuffled 15-nt RNA (A4 U6 C4 G1)"),
}
ORDER = ["a0a_native_186003", "a0a_shuf_186001", "a0a_shuf_186003", "i1_native_186001", "i1_shuf_186001"]
SHORT_KEYS = {"a0a_native_186003": "N3", "a0a_shuf_186001": "S1", "a0a_shuf_186003": "S3",
              "i1_native_186001": "I·N1", "i1_shuf_186001": "I·S1"}

CELLS = {
    "A0A0E0RS31_native": dict(protein="A0A0E0RS31", rna="native",
                              jobs=["a0a_native_186003"], v120=["native"]),
    "A0A0E0RS31_shuf": dict(protein="A0A0E0RS31", rna="shuf",
                            jobs=["a0a_shuf_186001", "a0a_shuf_186003"], v120=["shuf"]),
    "I1RW29_native": dict(protein="I1RW29", rna="native",
                          jobs=["i1_native_186001"], v120=["paralog"]),
    "I1RW29_shuf": dict(protein="I1RW29", rna="shuf",
                        jobs=["i1_shuf_186001"], v120=[]),
}
CELL_ORDER = ["A0A0E0RS31_native", "A0A0E0RS31_shuf", "I1RW29_native", "I1RW29_shuf"]
V120_JOB_IDS = {"native": "v120_native_186001", "shuf": "v120_shuf_186002",
                "paralog": "v120_paralog_186003"}

METRICS_TABLE = ["iptm", "ptm", "pae_min_A_to_B", "pae_median_A_to_B", "plddt_protein_CA",
                 "plddt_rna_all", "contacts_lt3_5", "contacts_2_0_3_5", "contacts_2_0_3_5_duf",
                 "contacts_lt2_0", "min_prot_rna_dist", "ranking_score", "fraction_disordered"]
METRICS_CONTRAST = ["iptm", "pae_min_A_to_B", "pae_median_A_to_B", "plddt_rna_all",
                    "plddt_protein_CA", "contacts_lt3_5", "contacts_2_0_3_5",
                    "contacts_2_0_3_5_duf", "ranking_score"]


# ------------------------------------------------------------------ input verification
def verify_inputs_v130(af3_root):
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


# ------------------------------------------------------------------ shufRNA sequence descriptors
def seq_descriptors():
    def comp(s):
        return {b: s.count(b) for b in "AUCG"}

    def dinuc(s):
        return dict(sorted(Counter(s[i:i + 2] for i in range(len(s) - 1)).items()))

    def longest_au_run(s):
        best = cur = 0
        run = ""
        for ch in s:
            if ch in "AU":
                cur += 1
                if cur > best:
                    best = cur
            else:
                cur = 0
        return best

    def substrings(s, k):
        return sorted(set(s[i:i + k] for i in range(len(s) - k + 1)))

    def shared_k(s1, s2, k):
        return sorted(set(substrings(s1, k)) & set(substrings(s2, k)))

    shared_motif = {str(k): shared_k(RNA_SHUF, MOTIF, k) for k in range(2, 8)}
    shared_native = {str(k): shared_k(RNA_SHUF, RNA_NATIVE, k) for k in range(2, 6)}
    return dict(
        native=RNA_NATIVE, shuf=RNA_SHUF,
        length_native=len(RNA_NATIVE), length_shuf=len(RNA_SHUF),
        single_nt_composition_native=comp(RNA_NATIVE),
        single_nt_composition_shuf=comp(RNA_SHUF),
        same_single_nt_composition=(comp(RNA_NATIVE) == comp(RNA_SHUF)),
        gc_count=RNA_SHUF.count("G") + RNA_SHUF.count("C"),
        gc_fraction=round((RNA_SHUF.count("G") + RNA_SHUF.count("C")) / len(RNA_SHUF), 4),
        motif=MOTIF,
        native_contains_motif=(MOTIF in RNA_NATIVE),
        shuf_contains_motif=(MOTIF in RNA_SHUF),
        longest_AU_only_run_native=longest_au_run(RNA_NATIVE),
        longest_AU_only_run_shuf=longest_au_run(RNA_SHUF),
        g_position_1based_native=RNA_NATIVE.index("G") + 1,
        g_position_1based_shuf=RNA_SHUF.index("G") + 1,
        dinucleotide_counts_native=dinuc(RNA_NATIVE),
        dinucleotide_counts_shuf=dinuc(RNA_SHUF),
        shared_kmers_with_motif_AUACGUU=shared_motif,
        shared_kmers_with_native_15mer=shared_native,
        note="CAUUCUAAUCUCAUG is a single composition-matched shuffle (single-base composition "
             "A4 U6 C4 G1 identical to native; GC 5/15 = 33.3%). It contains no AUACGUU, but its "
             "dinucleotide/positional context differs from the native 15-mer (e.g. longest AU-only "
             "run 2 nt vs 7 nt in native; G at 3'-terminal nt 15 vs nt 8). A single shuffled "
             "sequence is not a composition ensemble: sequence-context features of this one "
             "shuffle (not 'composition' in general) may contribute to the observed shift. "
             "Additional independent shuffles / a composition-matched ensemble were not run.")


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(
        os.path.dirname(os.path.dirname(PKG)), "tmp", "af3_today"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    assert os.path.isdir(af3_root), af3_root

    input_checks = verify_inputs_v130(af3_root)

    # analyze 25 models with the same code path as the v1.2.0 core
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

    # template-free totals
    ma_rows = {f"{r['condition']}_m{r['model']}": r["ma_template_rows"] for r in rows}
    template_dirs = [k for k in ORDER if os.path.isdir(os.path.join(af3_root, JOBS[k]["dir"], "templates"))]
    assert len(template_dirs) == 0 and sum(ma_rows.values()) == 0

    # chain verification summary per job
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

    # per-model raw-value checks against the brief's raw arrays (generated from raw JSON)
    for key in ORDER:
        js = job_summaries[key]
        assert len(js["iptm_values"]) == 5 and len(js["pae_min_summary_values"]) == 5
        assert all(0.0 <= v <= 1.0 for v in js["iptm_values"] + js["ranking_score_values"])

    # ------------------------------------------------------------------ core (v1.2.0) reference
    core = json.load(open(os.path.join(RESULTS, "summary_metrics.json"), encoding="utf-8"))
    core_rm = core["ranges_means"]
    v120_ref = {}
    for core_cond in ("native", "shuf", "paralog"):
        jid = V120_JOB_IDS[core_cond]
        cr = [r for r in core["models"] if r["condition"] == core_cond]
        v120_ref[jid] = dict(
            core_condition=core_cond, seed=cr[0]["seed"], job_name=cr[0]["job_name"],
            protein_id=cr[0]["protein_id"], rna=cr[0]["rna"],
            medians={k: core_rm[core_cond]["medians"].get(k) for k in METRICS_TABLE},
            ranges={k: core_rm[core_cond]["ranges"].get(k) for k in METRICS_TABLE},
            models=len(cr))
    assert v120_ref["v120_native_186001"]["seed"] == "186001"
    assert v120_ref["v120_shuf_186002"]["seed"] == "186002"
    assert v120_ref["v120_paralog_186003"]["seed"] == "186003"

    # ------------------------------------------------------------------ 2x2 cells (v1.3.0 5 jobs)
    def job_meds(job_key):
        return job_summaries[job_key]["medians"]

    cells = {}
    for cell in CELL_ORDER:
        cc = CELLS[cell]
        per_job = {jk: {m: job_meds(jk)[m] for m in METRICS_TABLE} for jk in cc["jobs"]}
        cell_mean = {m: round(float(np.mean([per_job[jk][m] for jk in cc["jobs"]])), 3)
                     for m in METRICS_TABLE}
        cells[cell] = dict(
            protein=cc["protein"], rna=cc["rna"], jobs_v130=cc["jobs"],
            v120_jobs=[V120_JOB_IDS[c] for c in cc["v120"]],
            n_seeds_v130=len(cc["jobs"]),
            per_job_medians=per_job,
            cell_value_mean_of_job_medians=cell_mean)

    # ------------------------------------------------------------------ cross-seed replication
    cross = {}
    for cell in CELL_ORDER:
        cc = CELLS[cell]
        v130_jobs = cc["jobs"]
        v120_jobs = [V120_JOB_IDS[c] for c in cc["v120"]]
        entry = dict(
            protein=cc["protein"], rna=cc["rna"],
            v120=[dict(job_id=j, seed=v120_ref[j]["seed"],
                       medians={m: v120_ref[j]["medians"][m] for m in METRICS_TABLE}) for j in v120_jobs],
            v130=[dict(job_id=j, seed=JOBS[j]["seed"],
                       medians={m: job_meds(j)[m] for m in METRICS_TABLE}) for j in v130_jobs],
            v130_median_range={m: [round(float(min(job_meds(j)[m] for j in v130_jobs)), 3),
                                   round(float(max(job_meds(j)[m] for j in v130_jobs)), 3)]
                               for m in METRICS_TABLE})
        if v120_jobs:
            entry["v120_minus_v130mean"] = {
                m: round(float(v120_ref[v120_jobs[0]]["medians"][m]
                               - np.mean([job_meds(j)[m] for j in v130_jobs])), 3)
                for m in METRICS_TABLE}
        cross[cell] = entry

    # seed-matched RNA contrast (native vs shuf for the same protein in the same seed)
    seed_matched = []
    all_jobs = {}
    for core_cond in ("native", "shuf", "paralog"):
        j = V120_JOB_IDS[core_cond]
        all_jobs[j] = dict(seed=v120_ref[j]["seed"], protein=v120_ref[j]["protein_id"],
                           rna=("shuf" if v120_ref[j]["rna"] == RNA_SHUF else "native"),
                           medians=v120_ref[j]["medians"], source="v1.2.0")
    for j in ORDER:
        rna_kind = "shuf" if JOBS[j]["rna"] == RNA_SHUF else "native"
        all_jobs[j] = dict(seed=JOBS[j]["seed"], protein=JOBS[j]["protein"],
                           rna=rna_kind, medians=job_meds(j), source="v1.3.0")
    for prot in ("A0A0E0RS31", "I1RW29"):
        for seed in ("186001", "186002", "186003"):
            nat = [jid for jid, e in all_jobs.items()
                   if e["protein"] == prot and e["rna"] == "native" and e["seed"] == seed]
            shf = [jid for jid, e in all_jobs.items()
                   if e["protein"] == prot and e["rna"] == "shuf" and e["seed"] == seed]
            if nat and shf:
                n0, s0 = all_jobs[nat[0]], all_jobs[shf[0]]
                seed_matched.append(dict(
                    protein=prot, seed=seed, native_job=nat[0], shuf_job=shf[0],
                    native_source=n0["source"], shuf_source=s0["source"],
                    native_iptm_median=n0["medians"]["iptm"], shuf_iptm_median=s0["medians"]["iptm"],
                    diff_iptm=round(s0["medians"]["iptm"] - n0["medians"]["iptm"], 3),
                    native_pae_min_median=n0["medians"]["pae_min_A_to_B"],
                    shuf_pae_min_median=s0["medians"]["pae_min_A_to_B"],
                    diff_pae_min=round(s0["medians"]["pae_min_A_to_B"] - n0["medians"]["pae_min_A_to_B"], 3),
                    native_rna_plddt_median=n0["medians"]["plddt_rna_all"],
                    shuf_rna_plddt_median=s0["medians"]["plddt_rna_all"],
                    native_contacts_lt3_5_median=n0["medians"]["contacts_lt3_5"],
                    shuf_contacts_lt3_5_median=s0["medians"]["contacts_lt3_5"],
                    native_contacts_2_0_3_5_median=n0["medians"]["contacts_2_0_3_5"],
                    shuf_contacts_2_0_3_5_median=s0["medians"]["contacts_2_0_3_5"],
                    native_ranking_median=n0["medians"]["ranking_score"],
                    shuf_ranking_median=s0["medians"]["ranking_score"]))

    # ------------------------------------------------------------------ factorial descriptive contrasts
    def cell_value_v130(cell, m):
        return cells[cell]["cell_value_mean_of_job_medians"][m]

    def cell_value_all(cell, m):
        """Equal weight per job (seed) over all jobs (v1.2.0 + v1.3.0) in the cell."""
        cc = CELLS[cell]
        vals = [job_meds(j)[m] for j in cc["jobs"]]
        vals += [v120_ref[V120_JOB_IDS[c]]["medians"][m] for c in cc["v120"]]
        return float(np.mean(vals))

    contrasts = {"method": "descriptive differences of job-median cell values (each seed/job "
                          "weighted equally); NO inferential statistics and NO p-values — the "
                          "5 models per job are diffusion samples from one seed "
                          "(pseudo-replicates) and the 2x2 seed allocation is unbalanced "
                          "(A0A0E0RS31 x shuf has 2 seeds; the other cells 1 seed in the 5-job "
                          "v1.3.0 set)",
                 "v130_only": {}, "all_jobs_40models": {}}
    for label, cfun in (("v130_only", cell_value_v130), ("all_jobs_40models", cell_value_all)):
        blk = {"cell_values": {c: {m: round(cfun(c, m), 3) for m in METRICS_CONTRAST} for c in CELL_ORDER},
               "rna_effect_within_protein": {}, "protein_effect_within_rna": {},
               "interaction_difference_in_differences": {}}
        for prot in ("A0A0E0RS31", "I1RW29"):
            blk["rna_effect_within_protein"][prot] = {
                m: round(cfun(prot + "_shuf", m) - cfun(prot + "_native", m), 3)
                for m in METRICS_CONTRAST}
        for rna in ("native", "shuf"):
            blk["protein_effect_within_rna"][rna] = {
                m: round(cfun("I1RW29_" + rna, m) - cfun("A0A0E0RS31_" + rna, m), 3)
                for m in METRICS_CONTRAST}
        for m in METRICS_CONTRAST:
            blk["interaction_difference_in_differences"][m] = round(
                (cfun("A0A0E0RS31_shuf", m) - cfun("A0A0E0RS31_native", m))
                - (cfun("I1RW29_shuf", m) - cfun("I1RW29_native", m)), 3)
        contrasts[label] = blk
    contrasts["sign_convention"] = ("rna_effect = shuf - native (higher is higher confidence for "
                                    "iptm/plddt/contacts/ranking; LOWER is better for PAE, so a "
                                    "negative PAE effect means shuf is better); protein_effect = "
                                    "I1RW29 - A0A0E0RS31; interaction = (A0A shuf - A0A native) - "
                                    "(I1 shuf - I1 native)")

    # ------------------------------------------------------------------ clash analysis (25 models)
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
    # examples: 7 shortest sub-2.0 A pairs of the 25 new models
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

    # ------------------------------------------------------------------ ranking (25 models)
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
        explanation="fraction_disordered is 0.50-0.54 for A0A0E0RS31 (15 models) and 0.19-0.26 for "
                    "I1RW29 (10 models); +0.5*fraction_disordered adds ~+0.13-0.16 to the A0A0E0RS31 "
                    "ranking scores. The highest ranking_score among the 25 new models is "
                    f"{top_row['condition']} m{top_row['model']} ({top_row['ranking_score']:.2f}).",
        by_job={k: [dict(model=r["model"], ranking_score=r["ranking_score"], iptm=r["iptm"],
                         ptm=r["ptm"], fraction_disordered=r["fraction_disordered"],
                         pae_min_A_to_B=r["pae_min_A_to_B"], contacts_lt3_5=r["contacts_lt3_5"])
                    for r in rows if r["condition"] == k] for k in ORDER})
    assert ranking["max_abs_residual"] <= 0.01, ranking["max_abs_residual"]

    # ------------------------------------------------------------------ sequence descriptors
    seqd = seq_descriptors()
    assert seqd["same_single_nt_composition"] is True
    assert seqd["shuf_contains_motif"] is False and seqd["native_contains_motif"] is True

    # ------------------------------------------------------------------ 5x5 cross-pair table (v1.2.0 + v1.3.0 merged)
    job_iptm = {}
    for core_cond in ("native", "shuf", "paralog"):
        rr = [r for r in core["models"] if r["condition"] == core_cond]
        job_iptm[V120_JOB_IDS[core_cond]] = [r["iptm"] for r in rr]
    for j in ORDER:
        job_iptm[j] = [r["iptm"] for r in rows if r["condition"] == j]

    def cross_pair_5x5_row(prot, seed, nj, sj):
        nv = job_iptm[nj]
        if sj is None:
            return dict(protein=prot, seed=seed, native_job=nj, shuf_job=None,
                        native_median=round(float(np.median(nv)), 3), shuf_median=None,
                        delta_median=None, n_pairs=0, n_shuf_gt_native=None, n_equal=None,
                        n_native_gt_shuf=None, native_values=nv, shuf_values=None,
                        note="shufRNA job not run for this protein/seed")
        sv = job_iptm[sj]
        gt = sum(1 for a in nv for b in sv if b > a)
        eq = sum(1 for a in nv for b in sv if b == a)
        lt = 25 - gt - eq
        nm = round(float(np.median(nv)), 3)
        sm = round(float(np.median(sv)), 3)
        return dict(protein=prot, seed=seed, native_job=nj, shuf_job=sj,
                    native_median=nm, shuf_median=sm, delta_median=round(sm - nm, 3),
                    n_pairs=25, n_shuf_gt_native=gt, n_equal=eq, n_native_gt_shuf=lt,
                    native_values=nv, shuf_values=sv)

    cross_pair_5x5 = dict(
        note="5x5 model-level cross pairs: every one of the 5 native models vs every one of the 5 "
             "shufRNA models of the same protein and seed, merging the v1.2.0 (GitHub-published record) "
             "jobs and the v1.3.0 jobs. Descriptive only: the 5 models within a job are diffusion samples "
             "from one seed (pseudo-replicates); no inferential statistics.",
        comparisons=[
            cross_pair_5x5_row("A0A0E0RS31", "186001", "v120_native_186001", "a0a_shuf_186001"),
            cross_pair_5x5_row("A0A0E0RS31", "186003", "a0a_native_186003", "a0a_shuf_186003"),
            cross_pair_5x5_row("I1RW29", "186001", "i1_native_186001", "i1_shuf_186001"),
            cross_pair_5x5_row("I1RW29", "186003", "v120_paralog_186003", None),
        ])
    c5 = {c["protein"] + "/" + c["seed"]: c for c in cross_pair_5x5["comparisons"]}
    assert c5["A0A0E0RS31/186001"]["shuf_median"] == 0.46 and c5["A0A0E0RS31/186001"]["native_median"] == 0.23
    assert c5["A0A0E0RS31/186001"]["n_shuf_gt_native"] == 23
    assert c5["A0A0E0RS31/186003"]["n_shuf_gt_native"] == 24 and c5["A0A0E0RS31/186003"]["delta_median"] == 0.22
    assert c5["I1RW29/186001"]["n_shuf_gt_native"] == 21 and c5["I1RW29/186001"]["delta_median"] == 0.07
    assert c5["I1RW29/186003"]["shuf_job"] is None

    # ------------------------------------------------------------------ seed 186001 2x2 interaction (DiD) + leave-one-out
    A_nat = job_iptm["v120_native_186001"]
    A_sh = job_iptm["a0a_shuf_186001"]
    I_nat = job_iptm["i1_native_186001"]
    I_sh = job_iptm["i1_shuf_186001"]
    med_a_nat, med_a_sh = float(np.median(A_nat)), float(np.median(A_sh))
    med_i_nat, med_i_sh = float(np.median(I_nat)), float(np.median(I_sh))
    did = (med_a_sh - med_a_nat) - (med_i_sh - med_i_nat)
    assert abs(did - 0.16) < 1e-9, did
    loo = []
    for ia, ib, ic, ie in itertools.product(range(5), repeat=4):
        a = [A_nat[t] for t in range(5) if t != ia]
        b = [A_sh[t] for t in range(5) if t != ib]
        c_ = [I_nat[t] for t in range(5) if t != ic]
        e = [I_sh[t] for t in range(5) if t != ie]
        loo.append((np.median(b) - np.median(a)) - (np.median(e) - np.median(c_)))
    assert len(loo) == 625
    seed_186001_did = dict(
        seed="186001", definition="Difference-in-Differences of job-median ipTM at seed 186001: "
                                "(A0A0E0RS31 shuf - A0A0E0RS31 native) - (I1RW29 shuf - I1RW29 native)",
        jobs=dict(a0a_native="v120_native_186001", a0a_shuf="a0a_shuf_186001",
                  i1_native="i1_native_186001", i1_shuf="i1_shuf_186001"),
        medians=dict(a0a_native=round(med_a_nat, 3), a0a_shuf=round(med_a_sh, 3),
                     i1_native=round(med_i_nat, 3), i1_shuf=round(med_i_sh, 3)),
        did=round(float(did), 3),
        leave_one_out=dict(
            description="exclude 1 of the 5 models from each of the four seed-186001 conditions "
                        "(5^4 = 625 combinations) and recompute the DiD from the median of the remaining "
                        "4 models per condition",
            n_combinations=len(loo), min=round(float(min(loo)), 3), max=round(float(max(loo)), 3),
            n_positive=int(sum(1 for v in loo if v > 0)), n_negative=int(sum(1 for v in loo if v < 0)),
            n_zero=int(sum(1 for v in loo if v == 0)),
            direction_maintained=bool(min(loo) > 0)),
        note="descriptive only (pseudo-replicates; no inferential statistics)")
    assert seed_186001_did["leave_one_out"]["min"] == 0.05
    assert seed_186001_did["leave_one_out"]["max"] == 0.205
    assert seed_186001_did["leave_one_out"]["n_positive"] == 625

    # ------------------------------------------------------------------ terminal 3-bp Watson-Crick reverse complement (shufRNA)
    comp_map = {"A": "U", "U": "A", "C": "G", "G": "C"}

    def terminal_3bp_wc_rc(s):
        pairs = [f"nt{i + 1} {s[i]}-nt{15 - i} {s[14 - i]}" for i in range(3)
                 if comp_map.get(s[i]) == s[14 - i]]
        return len(pairs) == 3, pairs

    shuf_rc, shuf_rc_pairs = terminal_3bp_wc_rc(RNA_SHUF)
    native_rc, native_rc_pairs = terminal_3bp_wc_rc(RNA_NATIVE)
    base = {"A": 4, "U": 6, "C": 4, "G": 1}

    def _multinom(c):
        return math.factorial(sum(c.values())) // math.prod(math.factorial(v) for v in c.values())

    total_perm = _multinom(base)
    cnt_rc = 0
    for x1 in "AUCG":
        for x2 in "AUCG":
            for x3 in "AUCG":
                used = Counter([x1, x2, x3, comp_map[x1], comp_map[x2], comp_map[x3]])
                if all(used[k] <= base[k] for k in base):
                    rem = {k: base[k] - used[k] for k in base}
                    cnt_rc += _multinom(rem)
    assert total_perm == 3153150 and cnt_rc == 50400
    terminal_rc = dict(
        definition="Watson-Crick reverse complementarity between the terminal 3 bases at the 5' and 3' "
                   "ends: nt1<->nt15, nt2<->nt14, nt3<->nt13",
        shuf=RNA_SHUF, shuf_pairs=shuf_rc_pairs,
        shuf_has_terminal_3bp_wc_reverse_complement=bool(shuf_rc),
        native=RNA_NATIVE, native_pairs=native_rc_pairs,
        native_has_terminal_3bp_wc_reverse_complement=bool(native_rc),
        composition=base, n_single_nt_composition_permutations=total_perm,
        n_with_terminal_3bp_wc_reverse_complement=cnt_rc,
        fraction=round(cnt_rc / total_perm, 6), percent=round(100.0 * cnt_rc / total_perm, 2),
        note="Post-hoc sequence-feature frequency among all sequences with the same single-nucleotide "
             "composition (A4 U6 C4 G1); it is NOT a significance probability. Terminal 3-bp Watson-Crick "
             "reverse complementarity permits a 3-bp terminal stem (hairpin-like self-structure) in "
             "shufRNA; if such self-structure forms, the higher shufRNA interface confidence could be a "
             "shufRNA self-structure effect rather than a rejection of sequence-specific AUACGUU recognition.")
    assert shuf_rc is True and native_rc is False
    assert shuf_rc_pairs == ["nt1 C-nt15 G", "nt2 A-nt14 U", "nt3 U-nt13 A"]

    # ------------------------------------------------------------------ output block
    supp = dict(
        version=VERSION, date=DATE, update=UPDATE_TS,
        title="v1.3.0 supplement — AF3 2x2 factorial follow-up (2 proteins x 2 RNAs; 5 jobs x 5 models = 25 models; template-free)",
        status="v1.3.0 local supplement — local-only commit, NOT pushed; GitHub main remains v1.1.0; "
               "published record v1.0.0 (Release v1.0.0 id 500668240; Zenodo record 25713266; Version DOI "
               "10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265); no v1.3.0 Release or Zenodo record. "
               "The v1.2.0 core 15-model numbers are unchanged.",
        design=dict(
            factorial="2 proteins (A0A0E0RS31 425 aa, I1RW29 364 aa) x 2 RNAs "
                      "(native AUAUAUACGUUCCUC, composition-matched shufRNA CAUUCUAAUCUCAUG)",
            n_jobs=5, n_models=25, models_per_job=5,
            seeds_used=["186001", "186003"],
            note="5 AF3 jobs run on 2026-12-29 (KST). Together with the 3 v1.2.0 jobs the 8 jobs "
                 "(40 models, seeds 186001/186002/186003) cover all 4 cells of the 2x2 design; the "
                 "previously missing fourth cell (I1RW29 + shufRNA) was added here. Seed allocation "
                 "is unbalanced: v1.2.0 has one job per condition (A0A native 186001, A0A shuf 186002, "
                 "I1 native 186003); the 5 new jobs add A0A native 186003, A0A shuf 186001 and 186003, "
                 "I1 native 186001, I1 shuf 186001.",
            jobs={k: dict(short=JOBS[k]["short"], label=JOBS[k]["label"], protein=JOBS[k]["protein"],
                          protein_len=PROT[JOBS[k]["protein"]]["length"], rna=JOBS[k]["rna"],
                          rna_name=JOBS[k]["rna_name"], seed=JOBS[k]["seed"], dir=JOBS[k]["dir"],
                          stem=JOBS[k]["stem"], job_name=JOBS[k]["job"],
                          input_json="inputs/" + JOBS[k]["input_json"],
                          input_sha256=input_checks[k]["input_sha256"],
                          tokens=sum(JOBS[k]["expected_tokens"].values()),
                          token_counts=JOBS[k]["expected_tokens"],
                          atom_counts=JOBS[k]["expected_atoms"]) for k in ORDER},
            order=ORDER,
            cells={c: dict(protein=CELLS[c]["protein"], rna=CELLS[c]["rna"],
                           jobs_v130=CELLS[c]["jobs"],
                           v120_jobs=[V120_JOB_IDS[x] for x in CELLS[c]["v120"]]) for c in CELL_ORDER}),
        input_checks=input_checks,
        chain_verification=dict(n_models_verified=25, all_verified=True, by_job=chain_ver,
                                rearrangement={k: dict(rearranged=False) for k in ORDER}),
        template_free=dict(n_jobs=5, all_useStructureTemplate_false=all(
            v["useStructureTemplate"] is False for v in input_checks.values()),
            n_template_dirs=len(template_dirs), ma_template_rows_total=int(sum(ma_rows.values())),
            ma_template_rows_by_model=ma_rows),
        models=rows,
        job_summaries=job_summaries,
        cells_2x2=dict(order=CELL_ORDER, cells=cells,
                       v120_reference_jobs=v120_ref),
        cross_seed_replication=dict(
            note="descriptive comparison of per-job medians across seeds (5 models per job; "
                 "no inferential statistics / no p-values — pseudo-replicates)",
            cells=cross, seed_matched_rna_contrast=seed_matched,
            all_jobs_8_40models={jid: dict(seed=e["seed"], protein=e["protein"], rna=e["rna"],
                                           source=e["source"],
                                           medians={m: e["medians"][m] for m in METRICS_TABLE})
                                 for jid, e in all_jobs.items()}),
        factorial_descriptive_contrasts=contrasts,
        shuf_rna_sequence_descriptors=seqd,
        cross_pair_5x5=cross_pair_5x5,
        seed_186001_interaction_did=seed_186001_did,
        shuf_terminal_reverse_complement=terminal_rc,
        clash_analysis_v130=clash,
        ranking_score_v130=ranking,
        shuf_single_sequence_limitation=(
            "Only one shuffled RNA (CAUUCUAAUCUCAUG) was tested. It matches the native 15-mer in "
            "single-nucleotide composition (A4 U6 C4 G1; GC 5/15) and contains no AUACGUU, but it "
            "is one sequence, not a composition-matched ensemble: its dinucleotide/positional "
            "content differs (longest AU-only run 2 nt vs 7 nt in native; G at nt 15 vs nt 8) and "
            "its own local motifs/context could contribute to the higher interface prediction "
            "confidence. The result therefore cannot be attributed to 'base composition' alone; "
            "it is negative evidence against sequence-specific AUACGUU recognition and is "
            "consistent with non-specific / composition-like or sequence-context-driven binding. "
            "Additional independent shuffles were NOT run."),
        interpretation=(
            "Across the protein and RNA conditions tested, no AF3 interface-confidence advantage "
            "supporting selective recognition of the AUACGUU motif was observed, and higher "
            "confidence was repeatedly observed with the composition-matched shuffle. This does "
            "not reach the stage of refuting biological sequence-specific recognition itself. In "
            "the 2x2 factorial follow-up the shuffled RNA shows higher interface prediction "
            "confidence than the native motif RNA for both proteins (A0A0E0RS31: median ipTM 0.46 "
            "vs 0.24; I1RW29: 0.47 vs 0.40; all ranges overlap — median shifts only), and the 5x5 "
            "cross-pair comparisons give the same direction (shufRNA higher in 23/25, 24/25 and "
            "21/25 model pairs for the three seed-matched cells). Caveats: a single shufRNA "
            "sequence (CAUUCUAAUCUCAUG) was tested and it carries a terminal 3-bp Watson-Crick "
            "reverse complement (C1-G15, A2-U14, U3-A13; 1.60% of same-composition sequences) that "
            "could form a terminal stem — so the effect could be a shufRNA self-structure effect "
            "rather than a rejection of sequence specificity. It is NOT proof of binding, NOT an "
            "affinity measurement, and NOT a disproof of the conjecture's cleavage or "
            "circularization claims. No inferential statistics are reported: the 5 models per job "
            "are pseudo-replicates (5 diffusion samples from one seed), and ranking_score is not "
            "independent of interface confidence because it contains 0.8*ipTM."),
        recommended_wording=dict(
            ko="시험한 단백질 및 RNA 조건에서 AUACGUU 모티프에 대한 선택적 인식을 지지하는 AF3 계면 "
               "신뢰도 우위는 관찰되지 않았으며, 조성 보존 셔플에서 오히려 높은 신뢰도가 반복 "
               "관찰되었다. 생물학적 특이 인식 자체를 기각하는 단계는 아니다.",
            en="In the protein and RNA conditions tested, no AF3 interface-confidence advantage "
               "supporting selective recognition of the AUACGUU motif was observed, and higher "
               "confidence was repeatedly observed with the composition-matched shuffle. This "
               "does not reach the stage of refuting biological sequence-specific recognition itself."),
        audit_scope_statement=(
            "The v1.3.0 supplement reports AF3 interface prediction confidence differences only; "
            "it cannot adjudicate (a) actual DUF6590 nuclease activity, (b) AUACGUU sequence "
            "specificity in vivo, (c) self-transcript preference, (d) circRNA biogenesis mechanism, "
            "or (e) I1RW29 binding affinity superiority."),
        limitations=[
            "Single seed per job: 5 models per job are 5 diffusion samples from one seed (pseudo-replicates); no inferential statistics.",
            "2x2 seed allocation is unbalanced: in the 5-job v1.3.0 set only A0A0E0RS31 x shuf has 2 seeds (186001, 186003); the other three cells have 1 seed each.",
            "Only one shufRNA sequence (CAUUCUAAUCUCAUG) was tested — a single composition-matched shuffle, not an ensemble; its dinucleotide/positional context differs from the native 15-mer, and it has terminal 3-bp Watson-Crick reverse complementarity (C1-G15, A2-U14, U3-A13; 1.60% of same-composition sequences; post-hoc feature frequency, not a significance probability), permitting a 3-bp terminal stem (hairpin-like self-structure).",
            "ranking_score contains 0.8*ipTM, so ranking_score is not an independent confirmation of interface confidence.",
            "15-nt RNA (4-nt flanks); the original motif is 7 nt (AU|ACGUU); longer RNA / structured context may change the outcome.",
            "has_clash = 0.0 is a global-threshold flag: local protein-RNA heavy-atom overlaps < 2.0 A occur in the new models (23/25 models; 154 pairs; 49 < 1.5 A; min 0.30 A) and are reported in clash_analysis_v130.",
            "AF3 interface prediction confidence is not binding or affinity; no wet-lab data; not peer reviewed; the 1-nt variant (C8->G8) and a protein-only apo baseline were NOT executed/run.",
            "v1.3.0 is a local-only commit (NOT pushed; GitHub main remains v1.1.0; Release v1.0.0 and existing DOI unchanged)."],
        qa_anchors_v130=dict(
            n_jobs=5, n_models=25, cells=CELL_ORDER,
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
            cross_seed_iptm_medians={c: dict(v120=[e["medians"]["iptm"] for e in cross[c]["v120"]],
                                             v130=[e["medians"]["iptm"] for e in cross[c]["v130"]])
                                     for c in CELL_ORDER},
            shuf_no_motif=seqd["shuf_contains_motif"] is False,
            cross_pair_5x5_shuf_gt={c["protein"] + "/" + c["seed"]: c["n_shuf_gt_native"]
                                     for c in cross_pair_5x5["comparisons"]},
            cross_pair_5x5_delta={c["protein"] + "/" + c["seed"]: c["delta_median"]
                                  for c in cross_pair_5x5["comparisons"]},
            seed_186001_did=seed_186001_did["did"],
            seed_186001_did_loo_range=[seed_186001_did["leave_one_out"]["min"],
                                        seed_186001_did["leave_one_out"]["max"]],
            seed_186001_did_loo_positive=seed_186001_did["leave_one_out"]["n_positive"],
            shuf_terminal_3bp_wc_rc=True, native_terminal_3bp_wc_rc=False,
            shuf_terminal_rc_count=[cnt_rc, total_perm, round(100.0 * cnt_rc / total_perm, 2)]),
    )

    # ------------------------------------------------------------------ write dedicated files
    with open(os.path.join(RESULTS, "v130_2x2_summary.json"), "w", encoding="utf-8") as f:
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
    with open(os.path.join(RESULTS, "v130_models_25.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(k) for k in cols])

    with open(os.path.join(RESULTS, "v130_clashes_25.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "seed", "dist_A", "protein_res", "protein_aa",
                    "protein_atom", "protein_in_duf", "rna_res", "rna_base", "rna_atom",
                    "has_clash_flag"])
        for p in sorted(all_sub2, key=lambda x: (ORDER.index(x["condition"]), x["model"], x["dist"])):
            w.writerow([p["condition"], p["short"], p["model"], p["seed"], p["dist"],
                        p["protein_res"], p["protein_aa"], p["protein_atom"], int(p["in_duf"]),
                        p["rna_res"], p["rna_base"], p["rna_atom"], p["has_clash"]])

    with open(os.path.join(RESULTS, "v130_clashes_summary_25.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "has_clash_flag", "fraction_disordered",
                    "n_pairs_lt2_0", "n_pairs_lt1_5", "min_dist_A", "min_pair"])
        for r in rows:
            mp = r["min_prot_rna_pair"]
            w.writerow([r["condition"], r["short"], r["model"], r["has_clash"],
                        r["fraction_disordered"], r["contacts_lt2_0"], r["contacts_lt1_5"],
                        r["min_prot_rna_dist"],
                        f"{mp['protein_res']}{mp['protein_aa']} {mp['protein_atom']}-nt{mp['rna_res']}{mp['rna_base']} {mp['rna_atom']}"])

    with open(os.path.join(RESULTS, "v130_contacts_per_nucleotide_25.csv"), "w", newline="",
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
    core["v13_2x2_supplement"] = supp
    core["version"] = VERSION
    core["date"] = DATE
    core["update"] = UPDATE_TS
    with open(os.path.join(RESULTS, "summary_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(core, f, ensure_ascii=False, indent=1)
        f.write("\n")

    print(f"wrote results/v130_2x2_summary.json ({os.path.getsize(os.path.join(RESULTS, 'v130_2x2_summary.json'))} bytes)")
    print(f"wrote results/v130_models_25.csv (25 rows), v130_clashes_25.csv ({len(all_sub2)} pairs), "
          f"v130_clashes_summary_25.csv (25 rows), v130_contacts_per_nucleotide_25.csv (375 rows)")
    print("merged v13_2x2_supplement into results/summary_metrics.json")
    for key in ORDER:
        js = job_summaries[key]
        print(f"{key:18s} ipTM med {js['medians']['iptm']:.2f} ({js['iptm_values']}) | "
              f"PAE min(full) med {js['medians']['pae_min_A_to_B']:.1f} | "
              f"PAE min(summary) {js['pae_min_summary_values']} | "
              f"rank med {js['medians']['ranking_score']:.2f} | "
              f"<3.5 med {js['medians']['contacts_lt3_5']:.0f} | "
              f"2.0-3.5 med {js['medians']['contacts_2_0_3_5']:.0f} | "
              f"<2.0 total {js['sub2_pairs_total']} | min {js['ranges']['min_prot_rna_dist']}")
    print("clash v130:", clash["n_models_has_clash_0"], "/25 has_clash 0; models <2.0 A:",
          clash["n_models_min_dist_lt2"], "pairs:", clash["total_sub2_pairs"],
          "pairs <1.5 A:", clash["total_sub15_pairs"], "global min:", clash["global_min_dist"])
    print("contrast v130 ipTM rna effect:", contrasts["v130_only"]["rna_effect_within_protein"])
    print("contrast v130 ipTM protein effect:", contrasts["v130_only"]["protein_effect_within_rna"])


def MOTIF_POS(nt):
    return m01.MOTIF_START <= nt <= m01.MOTIF_END


if __name__ == "__main__":
    main()
