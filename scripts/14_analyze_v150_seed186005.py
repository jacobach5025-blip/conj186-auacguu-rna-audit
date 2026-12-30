#!/usr/bin/env python3
# 업데이트: 2026-12-30 20:20 KST
"""14_analyze_v150_seed186005.py — v1.5.0 supplement addendum for #186: A0A0E0RS31 seed 186005.

Analyzes the two AlphaFold Server v3 (AF3) jobs executed for 2026-12-30 evening (KST) — an
independent replication seed (186005) for the dinucleotide-matched control RNAs S2 / S3 on
A0A0E0RS31 (2 jobs x 5 models = 10 new models):

  a0a_s2_186005    A0A0E0RS31 + S2 RNA AUAUAUCGUUACCUC   seed 186005
  a0a_s3_186005    A0A0E0RS31 + S3 RNA AUAUUAUCGUACCUC   seed 186005

Raw archives: two AF3 `.zip` archives under `<workspace>/attachments/2026-12-30/`
(`fold_conj186_a0a0e0rs31_s2_seed186005-89bdb0da94184efda85687b1f759e671.zip`,
 `fold_conj186_a0a0e0rs31_s3_seed186005-8d83711330104e3bbf77595a991a60f2.zip`); extracted cleanly
(zip-member bytes, verified) into `<workspace>/tmp/af3_2026-12-30_eve/{1_s2_186005, 2_s3_186005}/`.
Raw AF3 outputs are NOT redistributed (AlphaFold Server Output Terms of Use); only the zip
SHA-256 and the member SHA-256 values are recorded.

Outputs:
  results/v150_seed186005_summary.json                   addendum summary block
  results/v150_seed186005_models_10.csv                  one row per new model (10)
  results/v150_seed186005_clashes_10.csv                 protein-RNA heavy-atom pairs < 2.0 A
  results/v150_seed186005_clashes_summary_10.csv         per-model overlap counts / min distance
  results/v150_seed186005_contacts_per_nucleotide_10.csv model x RNA nucleotide (10 x 15 = 150)

Interpretation rules enforced here:
  * descriptive only — the 5 models per job are 5 diffusion samples from one seed
    (pseudo-replicates); effective n = 3 seeds (186001, 186003, 186005); no inferential claims
    beyond the exact two-sided sign test reported for completeness (3/3 positive -> p = 0.25);
  * the existing seeds 186001 / 186003 values are re-read from the existing repository CSVs
    (v140_models_25.csv, v150_models_20.csv, v130_models_25.csv, models_15.csv) and asserted;
  * the S3-only G·U wobble 3-bp stem candidate (U2-A11, A3-U10, U4-G9; 4-nt loop) is verified
    programmatically by exhaustive hairpin-stem enumeration;
  * no claims about binding affinity, new motif discovery, DUF6590 catalytic activity, or
    refuting the original #186 hypothesis.
"""
import argparse
import csv
import glob
import hashlib
import importlib.util
import json
import os
import zipfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
WS = os.path.dirname(os.path.dirname(PKG))
RESULTS = os.path.join(PKG, "results")
os.makedirs(RESULTS, exist_ok=True)

UPDATE_TS = os.environ.get("CONJ186_UPDATE_TS", "2026-12-30 20:20 KST")
VERSION = "1.5.0 (seed 186005 addendum)"
DATE = "2026-12-30"

_spec = importlib.util.spec_from_file_location(
    "conj186_01", os.path.join(HERE, "01_analyze_15models.py"))
m01 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m01)
PROT = m01.PROT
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


# ------------------------------------------------------------------ the two seed-186005 jobs
JOBS = {
    "a0a_s2_186005": dict(
        short="A·D2-5", dir="1_s2_186005",
        stem="fold_conj186_a0a0e0rs31_s2_seed186005", seed="186005",
        job="CONJ186_A0A0E0RS31_S2_seed186005",
        input_json="v150_186005/CONJ186_A0A0E0RS31_S2_seed186005.json",
        protein="A0A0E0RS31", rna=RNA_S2, rna_code="S2",
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + dinucleotide-matched control S2 RNA AUAUAUCGUUACCUC (seed 186005)",
        rna_name="dinucleotide-matched control S2 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
    "a0a_s3_186005": dict(
        short="A·D3-5", dir="2_s3_186005",
        stem="fold_conj186_a0a0e0rs31_s3_seed186005", seed="186005",
        job="CONJ186_A0A0E0RS31_S3_seed186005",
        input_json="v150_186005/CONJ186_A0A0E0RS31_S3_seed186005.json",
        protein="A0A0E0RS31", rna=RNA_S3, rna_code="S3",
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + dinucleotide-matched control S3 RNA AUAUUAUCGUACCUC (seed 186005)",
        rna_name="dinucleotide-matched control S3 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
}
ORDER = ["a0a_s2_186005", "a0a_s3_186005"]

COLS = ["condition", "short", "model", "seed", "job_name", "protein_id", "protein_len",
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


# ------------------------------------------------------------------ clean archive extraction
def ensure_extracted(af3_root, zip_dir):
    """Verify the two seed-186005 zip archives against the extracted folders (member bytes)."""
    out = {}
    for key in ORDER:
        c = JOBS[key]
        target = os.path.join(af3_root, c["dir"])
        assert os.path.basename(target) == c["dir"], target
        zips = sorted(glob.glob(os.path.join(zip_dir, c["stem"] + "-*.zip")))
        assert len(zips) == 1, ("zip archive not uniquely found", key, zips)
        zp = zips[0]
        z = zipfile.ZipFile(zp)
        os.makedirs(target, exist_ok=True)
        hashes, n_existing_ok, n_written = {}, 0, 0
        members = set()
        for info in z.infolist():
            if info.is_dir():
                continue
            rel = info.filename.replace("\\", "/")
            assert not rel.startswith("/") and ".." not in rel.split("/") and ":" not in rel
            members.add(rel)
            dst = os.path.join(target, rel)
            zbytes = z.read(info)
            cur = open(dst, "rb").read() if os.path.isfile(dst) else None
            if cur != zbytes:
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(dst, "wb") as f:
                    f.write(zbytes)
                n_written += 1
            else:
                n_existing_ok += 1
            assert open(dst, "rb").read() == zbytes
            hashes[rel] = hashlib.sha256(zbytes).hexdigest()
        extra = []
        for dp, _dn, fns in os.walk(target):
            for fn in fns:
                rel = os.path.relpath(os.path.join(dp, fn), target).replace(os.sep, "/")
                if rel not in members:
                    extra.append(rel)
        assert not extra, ("unexpected extra files in extracted folder", key, extra)
        assert len(hashes) == 19, (key, len(hashes))
        out[key] = dict(zip_file=os.path.basename(zp), zip_sha256=sha256(zp),
                        extracted_dir=os.path.relpath(target, WS).replace(os.sep, "/") + "/",
                        n_files=len(hashes), n_existing_identical=n_existing_ok,
                        n_written_now=n_written, all_members_identical_to_zip=True,
                        raw_files_sha256=dict(sorted(hashes.items())))
    return out


# ------------------------------------------------------------------ input verification
def verify_inputs(af3_root):
    checks = {}
    for key in ORDER:
        c = JOBS[key]
        d = os.path.join(af3_root, c["dir"])
        jr_path = os.path.join(d, c["stem"] + "_job_request.json")
        raw = json.load(open(jr_path))
        jr = (raw if isinstance(raw, list) else [raw])[0]
        pk_path = os.path.join(PKG, "inputs", c["input_json"])
        packaged = json.load(open(pk_path))
        prot = [s for s in jr["sequences"] if "proteinChain" in s][0]["proteinChain"]
        rna = [s for s in jr["sequences"] if "rnaSequence" in s][0]["rnaSequence"]
        input_chain_order = ["protein" if "proteinChain" in s else "rna" for s in jr["sequences"]]
        tdir = os.path.join(d, "templates")
        entry = dict(
            job_key=key, job_name=jr["name"], seed=str(jr["modelSeeds"][0]),
            seed_expected=c["seed"], name_expected=c["job"],
            input_file="inputs/" + c["input_json"], input_sha256=sha256(pk_path),
            packaged_input_identical=(packaged == raw),
            protein_len=len(prot["sequence"]),
            protein_equals_expected=(prot["sequence"] == PROT[c["protein"]]["sequence"]),
            rna_len=len(rna["sequence"]), rna_equals_expected=(rna["sequence"] == c["rna"]),
            useStructureTemplate=prot.get("useStructureTemplate"),
            n_proteinChain=sum(1 for s in jr["sequences"] if "proteinChain" in s),
            n_rnaSequence=sum(1 for s in jr["sequences"] if "rnaSequence" in s),
            template_dir_present=os.path.isdir(tdir),
            dialect=jr.get("dialect"), version=jr.get("version"),
            n_sequences=len(jr["sequences"]), input_chain_order=input_chain_order,
            total_tokens=len(prot["sequence"]) + len(rna["sequence"]))
        assert entry["job_name"] == c["job"], entry
        assert entry["seed"] == c["seed"], entry
        assert entry["packaged_input_identical"], ("packaged input differs from job_request", key)
        assert entry["protein_equals_expected"] and entry["useStructureTemplate"] is False, entry
        assert entry["rna_equals_expected"], entry
        assert entry["template_dir_present"] is False, ("templates dir present", key)
        assert entry["dialect"] == "alphafoldserver" and entry["version"] == 3, entry
        assert entry["n_proteinChain"] == 1 and entry["n_rnaSequence"] == 1, entry
        assert entry["input_chain_order"] == ["protein", "rna"], entry
        assert entry["total_tokens"] == sum(c["expected_tokens"].values()), entry
        checks[key] = entry
    return checks


# ------------------------------------------------------------------ stem-candidate enumeration
CANON = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G")}
WOBBLE = {("G", "U"), ("U", "G")}


def hairpin_stems(seq, min_stem=3, min_loop=3, allow_wobble=True):
    """Exhaustive contiguous hairpin stems: >= min_stem stacked pairs, loop >= min_loop nt."""
    ok = CANON | (WOBBLE if allow_wobble else set())
    out = []
    n = len(seq)
    for i in range(n):
        for j in range(i + 1, n):
            k, pairs, has_wob = 0, [], False
            while i + k < j - k and (seq[i + k], seq[j - k]) in ok:
                wob = (seq[i + k], seq[j - k]) in WOBBLE
                pairs.append(dict(nt5=i + k + 1, base5=seq[i + k], nt3=j - k + 1, base3=seq[j - k],
                                  pair=seq[i + k] + "-" + seq[j - k], wobble=wob,
                                  watson_crick=(seq[i + k], seq[j - k]) in CANON))
                has_wob = has_wob or wob
                k += 1
            if k >= min_stem:
                loop = (pairs[-1]["nt3"] - 1) - (pairs[-1]["nt5"] - 1) - 1
                if loop >= min_loop:
                    out.append(dict(stem_len=k, loop_len=loop, has_wobble=has_wob, pairs=pairs))
    return out


def stem_candidate_check():
    s2_w = hairpin_stems(RNA_S2, allow_wobble=True)
    s3_w = hairpin_stems(RNA_S3, allow_wobble=True)
    s2_c = hairpin_stems(RNA_S2, allow_wobble=False)
    s3_c = hairpin_stems(RNA_S3, allow_wobble=False)
    assert len(s2_w) == 0 and len(s2_c) == 0, (s2_w, s2_c)
    assert len(s3_w) == 1 and len(s3_c) == 0, (s3_w, s3_c)
    cand = s3_w[0]
    assert cand["stem_len"] == 3 and cand["loop_len"] == 4 and cand["has_wobble"] is True
    assert [(p["nt5"], p["nt3"], p["pair"]) for p in cand["pairs"]] == [
        (2, 11, "U-A"), (3, 10, "A-U"), (4, 9, "U-G")]
    return dict(
        definition="Exhaustive enumeration of contiguous hairpin stems (>=3 stacked pairs, loop "
                   ">=3 nt) in each free 15-nt RNA; pairs allowed = Watson-Crick AU/UA/GC/CG plus "
                   "G-U/U-G wobble. Each stem is enumerated from its outermost pair.",
        S2_sequence=RNA_S2, S3_sequence=RNA_S3,
        S2_candidates_with_wobble=len(s2_w), S3_candidates_with_wobble=len(s3_w),
        S2_candidates_WC_only=len(s2_c), S3_candidates_WC_only=len(s3_c),
        S3_candidate=cand,
        S3_candidate_text="U2-A11 (U-A), A3-U10 (A-U), U4-G9 (G-U wobble); closes a 4-nt loop "
                          "(nt 5-8: U A U C); min loop criterion >=3 nt satisfied",
        wobble_required=True,
        vienna_s3_internal_3bp_probability_percent_existing_repo_calculation=1.2189,
        vienna_source="existing repository calculation (v1.4.0 supplement, ViennaRNA 2.8.0, 37 C, "
                      "free RNA; scripts/10_analyze_v140_controls.py); cited here, not re-run",
        conclusion="The S3-only 3-bp hairpin-stem candidate is programmatically reproduced and "
                   "requires the U4-G9 G-U wobble pair; S2 has no >=3-bp hairpin stem candidate "
                   "under the same criteria. This structural difference between S2 and S3 remains "
                   "an uncontrolled confound of the 3-seed S3 > S2 difference.")


# ------------------------------------------------------------------ stats helpers
def stats(v):
    v = [x for x in v if x is not None]
    return dict(min=round(float(min(v)), 3), max=round(float(max(v)), 3),
                mean=round(float(np.mean(v)), 3), median=round(float(np.median(v)), 3),
                values=[round(float(x), 3) for x in v])


def job_summary(rr):
    keys = ["iptm", "ptm", "ranking_score", "fraction_disordered", "pair_iptm_A_B",
            "pair_pae_min_AB_summary", "pae_min_A_to_B", "pae_median_A_to_B",
            "pae_min_B_to_A", "pae_median_B_to_A", "plddt_protein_CA", "plddt_rna_all",
            "contacts_lt3_5", "contacts_2_0_3_5", "contacts_lt2_0", "contacts_lt1_5",
            "min_prot_rna_dist"]
    s = {"n_models": len(rr), "medians": {}, "ranges": {}, "stats": {}}
    for k in keys:
        st = stats([r.get(k) for r in rr])
        s["stats"][k] = st
        s["medians"][k] = st["median"]
        s["ranges"][k] = [st["min"], st["max"]]
    s["iptm_values"] = [r["iptm"] for r in rr]
    s["pae_min_full_values"] = [r["pae_min_A_to_B"] for r in rr]
    s["pae_min_summary_values"] = [r["pair_pae_min_AB_summary"] for r in rr]
    s["ranking_score_values"] = [r["ranking_score"] for r in rr]
    s["n_models_has_clash_0"] = int(sum(1 for r in rr if r["has_clash"] == 0.0))
    s["n_models_sub2_pairs_gt0"] = int(sum(1 for r in rr if r["contacts_lt2_0"] > 0))
    s["sub2_pairs_total"] = int(sum(r["contacts_lt2_0"] for r in rr))
    s["sub15_pairs_total"] = int(sum(r["contacts_lt1_5"] for r in rr))
    s["ma_template_rows_total"] = int(sum(r["ma_template_rows"] for r in rr))
    return s


# ------------------------------------------------------------------ 3-seed table from repo CSVs
def read_cond(path, cond, expect_n=5):
    rows = list(csv.DictReader(open(os.path.join(RESULTS, path), encoding="utf-8")))
    sel = [r for r in rows if r["condition"] == cond]
    assert len(sel) == expect_n, (path, cond, len(sel))
    return dict(
        n=len(sel),
        iptm_median=round(float(np.median([float(r["iptm"]) for r in sel])), 3),
        iptm_min=round(min(float(r["iptm"]) for r in sel), 3),
        iptm_max=round(max(float(r["iptm"]) for r in sel), 3),
        pae_full_median=round(float(np.median([float(r["pae_min_A_to_B"]) for r in sel])), 2),
        pae_summary_median=round(float(np.median([float(r["pair_pae_min_AB_summary"]) for r in sel])), 2),
        ranking_median=round(float(np.median([float(r["ranking_score"]) for r in sel])), 3))


def sign_test_two_sided(n_pos, n_total):
    """Exact two-sided sign test (p=0.5) probability."""
    from math import comb
    k = max(n_pos, n_total - n_pos)
    tail = sum(comb(n_total, i) for i in range(k, n_total + 1)) / 2 ** n_total
    return min(1.0, round(2 * tail, 6))


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(WS, "tmp", "af3_2026-12-30_eve"))
    ap.add_argument("--zip-dir", default=os.path.join(WS, "attachments", "2026-12-30"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    zip_dir = os.path.abspath(args.zip_dir)
    assert os.path.isdir(af3_root) and os.path.isdir(zip_dir)

    raw_archives = ensure_extracted(af3_root, zip_dir)
    input_checks = verify_inputs(af3_root)

    saved = dict(m01.CONDITIONS)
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
        m01.CONDITIONS = saved
    assert len(rows) == 10
    assert sum(len(profiles[k]["sub2"]) for k in ORDER) == sum(r["contacts_lt2_0"] for r in rows)
    assert sum(1 for r in rows if r["has_clash"] == 0.0) == 10
    assert sum(r["ma_template_rows"] for r in rows) == 0

    job_summaries = {key: job_summary([r for r in rows if r["condition"] == key]) for key in ORDER}

    # ---------------- anchors (brief) ----------------
    s2, s3 = job_summaries["a0a_s2_186005"], job_summaries["a0a_s3_186005"]
    assert s2["medians"]["iptm"] == 0.32 and s2["ranges"]["iptm"] == [0.27, 0.47]
    assert s3["medians"]["iptm"] == 0.63 and s3["ranges"]["iptm"] == [0.56, 0.74]
    assert round(float(np.median(s2["pae_min_full_values"])), 2) == 8.20
    assert round(float(np.median(s3["pae_min_full_values"])), 2) == 3.80
    assert round(float(np.median(s2["pae_min_summary_values"])), 2) == 8.17
    assert round(float(np.median(s3["pae_min_summary_values"])), 2) == 3.79
    assert s2["medians"]["ranking_score"] == 0.61 and s3["medians"]["ranking_score"] == 0.87
    assert s2["n_models_has_clash_0"] == 5 and s3["n_models_has_clash_0"] == 5
    delta_186005 = round(s3["medians"]["iptm"] - s2["medians"]["iptm"], 3)
    assert delta_186005 == 0.31

    # ---------------- 3-seed integrated table (existing CSVs + new rows) ----------------
    def new_med(key):
        rr = [r for r in rows if r["condition"] == key]
        return dict(n=len(rr),
                    iptm_median=round(float(np.median([r["iptm"] for r in rr])), 3),
                    iptm_min=round(min(r["iptm"] for r in rr), 3),
                    iptm_max=round(max(r["iptm"] for r in rr), 3),
                    pae_full_median=round(float(np.median([r["pae_min_A_to_B"] for r in rr])), 2),
                    pae_summary_median=round(float(np.median([r["pair_pae_min_AB_summary"] for r in rr])), 2),
                    ranking_median=round(float(np.median([r["ranking_score"] for r in rr])), 3))

    existing = {
        "A0A0E0RS31|native|186001": read_cond("models_15.csv", "native"),
        "A0A0E0RS31|native|186003": read_cond("v130_models_25.csv", "a0a_native_186003"),
        "A0A0E0RS31|S2|186001": read_cond("v140_models_25.csv", "a0a_s2_186001"),
        "A0A0E0RS31|S3|186001": read_cond("v140_models_25.csv", "a0a_s3_186001"),
        "I1RW29|native|186001": read_cond("v130_models_25.csv", "i1_native_186001"),
        "I1RW29|native|186003": read_cond("models_15.csv", "paralog"),
        "I1RW29|S2|186001": read_cond("v140_models_25.csv", "i1_s2_186001"),
        "I1RW29|S3|186001": read_cond("v140_models_25.csv", "i1_s3_186001"),
        "A0A0E0RS31|S2|186003": read_cond("v150_models_20.csv", "a0a_s2_186003"),
        "A0A0E0RS31|S3|186003": read_cond("v150_models_20.csv", "a0a_s3_186003"),
        "I1RW29|S2|186003": read_cond("v150_models_20.csv", "i1_s2_186003"),
        "I1RW29|S3|186003": read_cond("v150_models_20.csv", "i1_s3_186003"),
    }
    existing["A0A0E0RS31|S2|186005"] = new_med("a0a_s2_186005")
    existing["A0A0E0RS31|S3|186005"] = new_med("a0a_s3_186005")

    # anchor assertions for the 3-seed table
    assert existing["A0A0E0RS31|native|186001"]["iptm_median"] == 0.23
    assert existing["A0A0E0RS31|S2|186001"]["iptm_median"] == 0.43
    assert existing["A0A0E0RS31|S3|186001"]["iptm_median"] == 0.55
    assert existing["A0A0E0RS31|native|186003"]["iptm_median"] == 0.24
    assert existing["A0A0E0RS31|S2|186003"]["iptm_median"] == 0.42
    assert existing["A0A0E0RS31|S3|186003"]["iptm_median"] == 0.64
    assert existing["A0A0E0RS31|S2|186005"]["iptm_median"] == 0.32
    assert existing["A0A0E0RS31|S3|186005"]["iptm_median"] == 0.63
    assert existing["I1RW29|S2|186001"]["iptm_median"] == 0.54
    assert existing["I1RW29|S3|186001"]["iptm_median"] == 0.44
    assert existing["I1RW29|S2|186003"]["iptm_median"] == 0.52
    assert existing["I1RW29|S3|186003"]["iptm_median"] == 0.47

    three_seed = {"A0A0E0RS31": {}, "I1RW29": {}}
    for prot, seeds in (("A0A0E0RS31", ["186001", "186003", "186005"]),
                        ("I1RW29", ["186001", "186003"])):
        for seed in seeds:
            e = {"S2": existing[f"{prot}|S2|{seed}"], "S3": existing[f"{prot}|S3|{seed}"]}
            nat = existing.get(f"{prot}|native|{seed}")
            e["native"] = nat
            e["delta_S3_minus_S2"] = round(e["S3"]["iptm_median"] - e["S2"]["iptm_median"], 3)
            e["delta_S2_minus_native"] = (None if nat is None
                                          else round(e["S2"]["iptm_median"] - nat["iptm_median"], 3))
            e["delta_S3_minus_native"] = (None if nat is None
                                          else round(e["S3"]["iptm_median"] - nat["iptm_median"], 3))
            three_seed[prot][seed] = e

    deltas_a0a = [three_seed["A0A0E0RS31"][s]["delta_S3_minus_S2"] for s in ("186001", "186003", "186005")]
    assert deltas_a0a == [0.12, 0.22, 0.31], deltas_a0a
    deltas_i1 = [three_seed["I1RW29"][s]["delta_S3_minus_S2"] for s in ("186001", "186003")]
    assert deltas_i1 == [-0.10, -0.05], deltas_i1
    n_pos = sum(1 for d in deltas_a0a if d > 0)
    p_sign = sign_test_two_sided(n_pos, len(deltas_a0a))
    assert n_pos == 3 and p_sign == 0.25, (n_pos, p_sign)

    # gap decomposition: S2 drop drove the wider gap at seed 186005
    s2_186003 = three_seed["A0A0E0RS31"]["186003"]["S2"]["iptm_median"]
    s2_186005 = three_seed["A0A0E0RS31"]["186005"]["S2"]["iptm_median"]
    s3_186003 = three_seed["A0A0E0RS31"]["186003"]["S3"]["iptm_median"]
    s3_186005 = three_seed["A0A0E0RS31"]["186005"]["S3"]["iptm_median"]
    gap_change = round(delta_186005 - three_seed["A0A0E0RS31"]["186003"]["delta_S3_minus_S2"], 3)
    d_s2 = round(s2_186005 - s2_186003, 3)
    d_s3 = round(s3_186005 - s3_186003, 3)
    assert gap_change == 0.09 and d_s2 == -0.10 and d_s3 == -0.01
    assert round(d_s3 - d_s2, 3) == gap_change
    gap_decomposition = dict(
        gap_186003=three_seed["A0A0E0RS31"]["186003"]["delta_S3_minus_S2"],
        gap_186005=delta_186005, gap_change=gap_change,
        S2_186003=s2_186003, S2_186005=s2_186005, S2_change=d_s2,
        S3_186003=s3_186003, S3_186005=s3_186005, S3_change=d_s3,
        statement="The wider S3 - S2 gap at seed 186005 (0.310 vs 0.220) is driven by the S2 drop "
                  "(0.420 -> 0.320, change -0.100) while S3 was stable (0.640 -> 0.630, change "
                  "-0.010). No claim that the S3 effect strengthened.")

    # ---------------- stem candidate check ----------------
    stem = stem_candidate_check()

    # ---------------- clash analysis (10 new models) ----------------
    all_sub2 = [p for k in ORDER for p in profiles[k]["sub2"]]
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
                                     max(r["min_prot_rna_dist"] for r in rr)])
    gmin = min(r["min_prot_rna_dist"] for r in rows)
    clash = dict(
        n_models=10,
        n_models_has_clash_0=sum(1 for r in rows if r["has_clash"] == 0.0),
        n_models_min_dist_lt2=sum(1 for r in rows if r["min_prot_rna_dist"] < 2.0),
        n_models_min_dist_lt1_5=sum(1 for r in rows if r["min_prot_rna_dist"] < 1.5),
        n_models_sub2_pairs_gt0=sum(1 for r in rows if r["contacts_lt2_0"] > 0),
        total_sub2_pairs=sum(r["contacts_lt2_0"] for r in rows),
        total_sub15_pairs=sum(r["contacts_lt1_5"] for r in rows),
        global_min_dist=gmin,
        global_min_pair=[r["min_prot_rna_pair"] for r in rows if r["min_prot_rna_dist"] == gmin][0],
        by_job=by_job_clash,
        definition="protein-RNA heavy-atom atom pairs < 2.0 A (no vdW-radius adjustment); AF3 "
                   "summary has_clash is 0.0 in 10/10 new models and does not flag these local overlaps",
        sub2_by_model=[dict(condition=r["condition"], short=r["short"], model=r["model"],
                            n_sub2=r["contacts_lt2_0"], n_sub15=r["contacts_lt1_5"],
                            min_dist=r["min_prot_rna_dist"], has_clash=r["has_clash"])
                       for r in rows])
    assert clash["n_models_has_clash_0"] == 10 and clash["n_models_min_dist_lt2"] == 9
    assert clash["n_models_min_dist_lt1_5"] == 4 and clash["total_sub2_pairs"] == 30
    assert clash["total_sub15_pairs"] == 5 and clash["global_min_dist"] == 0.83
    assert [by_job_clash[k]["sub2_pairs_total"] for k in ORDER] == [15, 15]

    # ---------------- per-model seed-186005 table ----------------
    per_model = [dict(condition=r["condition"], short=r["short"], model=r["model"],
                      seed=r["seed"], rna=r["rna"], iptm=r["iptm"], ptm=r["ptm"],
                      ranking_score=r["ranking_score"], has_clash=r["has_clash"],
                      pair_pae_min_AB_summary=r["pair_pae_min_AB_summary"],
                      pae_min_A_to_B=r["pae_min_A_to_B"],
                      pae_min_B_to_A=r["pae_min_B_to_A"],
                      ranking_formula_value=r["ranking_formula_value"],
                      ranking_residual=r["ranking_residual"],
                      fraction_disordered=r["fraction_disordered"],
                      contacts_lt3_5=r["contacts_lt3_5"],
                      contacts_lt2_0=r["contacts_lt2_0"],
                      min_prot_rna_dist=r["min_prot_rna_dist"])
                  for r in rows]

    conclusion_ko = ("A0A0E0RS31에서 단일염기·이염기 조성과 양측 말단을 보존한 두 RNA 대조군 간 AF3 "
                     "중앙 ipTM 차이(S3 > S2, Δ=+0.120~+0.310)가 세 시드에서 일관되게 재현되었으나, "
                     "이러한 차이의 구조적 원인과 생물학적 서열 특이성은 확립되지 않았다.")
    conclusion_en = ("In A0A0E0RS31, the AF3 median ipTM difference between the two RNA controls "
                     "that preserve single-nucleotide and dinucleotide composition and both termini "
                     "(S3 > S2, Δ=+0.120 to +0.310) was consistently reproduced across three seeds; "
                     "however, the structural cause of this difference and its biological sequence "
                     "specificity were not established.")

    limitations = [
        "Pseudo-replication: the 5 models per job are diffusion samples from one seed; effective n = 3 seeds (186005 native not run); exact two-sided sign test for 3/3 positive = 0.25 (not significant); no other inferential statistics.",
        "Seed 186005 native RNA reference was not run, so native-referenced contrasts are available only for seeds 186001 and 186003.",
        "The wider S3 - S2 gap at seed 186005 (0.310 vs 0.220) is driven by the S2 drop (0.420 -> 0.320) while S3 was stable (0.640 -> 0.630); no seed-strengthening claim.",
        "ipTM values 0.6-0.8 are the AF3 gray zone (low-to-moderate confidence); median ipTM 0.63 for S3 lies in this gray zone.",
        "ranking_score contains 0.8*ipTM (plus 0.2*pTM + 0.5*fraction_disordered), so ranking_score is not independent evidence.",
        "The S3-only G·U wobble 3-bp stem candidate (U2-A11, A3-U10, U4-G9; 4-nt loop; ViennaRNA free-RNA probability 1.2189% from the existing v1.4.0 calculation) remains uncontrolled; S2 has no >=3-bp hairpin stem candidate.",
        "Comparison protein I1RW29 shows the opposite sign (S3 - S2 = -0.100 at 186001, -0.050 at 186003), consistent with a protein-dependent difference rather than a sequence-specific S3 effect.",
        "has_clash = 0.0 in 10/10 models, but local protein-RNA heavy-atom overlaps <2.0 A occur in 9/10 models (30 pairs; 5 pairs <1.5 A; min 0.83 A).",
        "No claims about binding affinity, new motif discovery, DUF6590 catalytic activity, or refuting the original #186 hypothesis; no wet-lab data; not peer reviewed.",
        "Raw AF3 outputs (mmCIF, full-data JSON, PAE matrices, MSAs) are not redistributed; only the zip SHA-256 and member SHA-256 values are recorded.",
    ]

    supp = dict(
        version=VERSION, date=DATE, update=UPDATE_TS,
        title="v1.5.0 supplement addendum — A0A0E0RS31 seed 186005: S2/S3 control RNAs "
              "(2 jobs x 5 models = 10 new models; template-free)",
        status="v1.5.0 supplement (seed 186005 addendum) — GitHub main (commits 2371271 → 8699d4b); "
               "published record v1.0.0 "
               "(Release v1.0.0 id 500668240; Zenodo record 25713266; Version DOI "
               "10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) unchanged; no v1.5.0 "
               "Release or Zenodo record. v1.2.0 / v1.3.0 / v1.4.0 / v1.5.0 (2x2x2 seed 186003) "
               "numbers unchanged.",
        design=dict(
            n_jobs=2, n_models=10, models_per_job=5,
            rna_controls=dict(S2=RNA_S2, S3=RNA_S3),
            order=ORDER,
            jobs={k: dict(short=JOBS[k]["short"], label=JOBS[k]["label"],
                          protein=JOBS[k]["protein"], protein_len=PROT[JOBS[k]["protein"]]["length"],
                          rna=JOBS[k]["rna"], rna_code=JOBS[k]["rna_code"],
                          rna_name=JOBS[k]["rna_name"], seed=JOBS[k]["seed"], dir=JOBS[k]["dir"],
                          stem=JOBS[k]["stem"], job_name=JOBS[k]["job"],
                          input_json="inputs/" + JOBS[k]["input_json"],
                          input_sha256=input_checks[k]["input_sha256"],
                          tokens=sum(JOBS[k]["expected_tokens"].values()),
                          token_counts=JOBS[k]["expected_tokens"],
                          atom_counts=JOBS[k]["expected_atoms"]) for k in ORDER},
            note="Independent replication seed 186005 for the dinucleotide-matched S2/S3 control "
                 "RNAs on A0A0E0RS31 only (native reference and I1RW29 not run at this seed). For "
                 "seeds 186001 and 186003 the existing repository CSVs (v140_models_25.csv, "
                 "v150_models_20.csv, v130_models_25.csv, models_15.csv) were re-read and asserted."),
        raw_archives=dict(zip_dir="attachments/2026-12-30/ (2 zip archives; SHA-256 per job)",
                          af3_root="tmp/af3_2026-12-30_eve/{1_s2_186005, 2_s3_186005}/",
                          jobs=raw_archives),
        input_checks=input_checks,
        chain_verification=dict(
            n_models_verified=10, all_verified=True,
            chain_map={"A": "protein", "B": "rna"},
            chain_order="submitted order [proteinChain, rnaSequence] -> output label_asym_id "
                        "A = protein (425 aa), B = 15-nt RNA; no chain rearrangement in any model",
            protein_len=425, rna_len=15),
        template_free=dict(n_jobs=2, all_useStructureTemplate_false=True,
                           n_template_dirs=0, ma_template_rows_total=0),
        models=per_model,
        job_summaries=job_summaries,
        pae_direction_note="primary per-model PAE field reported in the README table = full-data "
                           "min PAE A->B (pae_min_A_to_B); summary chain_pair_pae_min[0][1] is "
                           "reported alongside; B->A values are reported separately",
        three_seed_integrated=dict(
            table=three_seed,
            delta_S3_minus_S2_A0A0E0RS31=deltas_a0a,
            delta_S3_minus_S2_I1RW29=deltas_i1,
            sign_test=dict(test="exact two-sided sign test (p=0.5) on 3/3 positive seeds",
                           n_seeds=3, n_positive=n_pos, p_two_sided=p_sign,
                           note="descriptive; not evidence of significance"),
            gap_decomposition_186005_vs_186003=gap_decomposition,
            note="Descriptive medians only; the 5 models per job are pseudo-replicates from one "
                 "seed. 186005 native was not run."),
        stem_candidate_check=stem,
        clash_analysis=clash,
        conclusion_ko=conclusion_ko,
        conclusion_en=conclusion_en,
        limitations=limitations,
        claims_table=[
            dict(claim="In A0A0E0RS31, the median ipTM difference between the dinucleotide-matched "
                       "RNA controls S3 and S2 was positive at all three seeds (186001 +0.120, "
                       "186003 +0.220, 186005 +0.310; median +0.220).",
                 status="ALLOWED", basis="three_seed_integrated.table (medians of 5 models per job)"),
            dict(claim="The seed-186005 S3 median ipTM (0.630) and S2 median ipTM (0.320) reproduce "
                       "the direction and magnitude of the seed-186003 S3 > S2 difference "
                       "(0.640 vs 0.420).",
                 status="ALLOWED", basis="job_summaries + three_seed_integrated.table"),
            dict(claim="The two controls preserve single-nucleotide and dinucleotide composition "
                       "and both 4-nt ends (enumeration 660 -> 12 -> 3 -> 2; existing v1.4.0/v1.5.0 "
                       "calculations).",
                 status="ALLOWED", basis="existing repository enumeration (re-cited, not re-run)"),
            dict(claim="S3 > S2 across three seeds establishes a reproducible structural cause or "
                       "biological sequence specificity of the difference.",
                 status="PROHIBITED", basis="effective n = 3 seeds, two-sided sign test p = 0.25; "
                       "S3-only G·U wobble 3-bp stem candidate (U2-A11, A3-U10, U4-G9) uncontrolled; "
                       "I1RW29 shows the opposite sign (-0.100, -0.050); sequence constraints remain"),
            dict(claim="The S3 - S2 gap widened because the S3 effect strengthened (0.220 -> 0.310).",
                 status="PROHIBITED", basis="gap_decomposition: S2 dropped 0.420 -> 0.320 (-0.100) "
                       "while S3 was stable 0.640 -> 0.630 (-0.010); change +0.090 = -0.010 - (-0.100)"),
            dict(claim="ranking_score independently confirms the S3 > S2 difference.",
                 status="PROHIBITED", basis="ranking_score contains 0.8*ipTM (not independent evidence)"),
            dict(claim="ipTM 0.63 (S3) indicates high confidence.",
                 status="PROHIBITED", basis="0.6-0.8 is the AF3 gray zone (low-to-moderate confidence); "
                       "AF3 interface confidence is not binding affinity or catalytic activity"),
            dict(claim="Binding affinity, new motif discovery, DUF6590 catalytic activity, or "
                       "refutation of the original #186 hypothesis.",
                 status="PROHIBITED", basis="AF3 interface prediction confidence only; no wet-lab data; "
                       "not peer reviewed"),
        ],
        qa_anchors=dict(
            n_jobs=2, n_models=10, has_clash_zero_models=10, template_dirs=0, ma_template_rows=0,
            iptm_medians={"a0a_s2_186005": 0.32, "a0a_s3_186005": 0.63},
            iptm_ranges={"a0a_s2_186005": [0.27, 0.47], "a0a_s3_186005": [0.56, 0.74]},
            pae_full_medians={"a0a_s2_186005": 8.20, "a0a_s3_186005": 3.80},
            pae_summary_medians={"a0a_s2_186005": 8.17, "a0a_s3_186005": 3.79},
            ranking_medians={"a0a_s2_186005": 0.61, "a0a_s3_186005": 0.87},
            delta_S3_minus_S2={"186001": 0.12, "186003": 0.22, "186005": 0.31},
            sign_test_p_two_sided=0.25,
            stem_candidate="U2-A11 (U-A), A3-U10 (A-U), U4-G9 (G-U wobble), loop 4 nt; S2: none",
            clash=dict(n_models_sub2=9, n_models_lt1_5=4, total_sub2=30, total_sub15=5, global_min=0.83),
            conclusion_ko=conclusion_ko, conclusion_en=conclusion_en))

    # ---------------- write outputs ----------------
    with open(os.path.join(RESULTS, "v150_seed186005_summary.json"), "w", encoding="utf-8") as f:
        json.dump(supp, f, ensure_ascii=False, indent=1)
        f.write("\n")

    with open(os.path.join(RESULTS, "v150_seed186005_models_10.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for r in rows:
            w.writerow([r.get(k) for k in COLS])

    with open(os.path.join(RESULTS, "v150_seed186005_clashes_10.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "seed", "dist_A", "protein_res", "protein_aa",
                    "protein_atom", "protein_in_duf", "rna_res", "rna_base", "rna_atom",
                    "has_clash_flag"])
        for p in sorted(all_sub2, key=lambda x: (ORDER.index(x["condition"]), x["model"], x["dist"])):
            w.writerow([p["condition"], p["short"], p["model"], p["seed"], p["dist"],
                        p["protein_res"], p["protein_aa"], p["protein_atom"], int(p["in_duf"]),
                        p["rna_res"], p["rna_base"], p["rna_atom"], p["has_clash"]])

    with open(os.path.join(RESULTS, "v150_seed186005_clashes_summary_10.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "has_clash_flag", "fraction_disordered",
                    "n_pairs_lt2_0", "n_pairs_lt1_5", "min_dist_A", "min_pair"])
        for r in rows:
            mp = r["min_prot_rna_pair"]
            w.writerow([r["condition"], r["short"], r["model"], r["has_clash"],
                        r["fraction_disordered"], r["contacts_lt2_0"], r["contacts_lt1_5"],
                        r["min_prot_rna_dist"],
                        f"{mp['protein_res']}{mp['protein_aa']} {mp['protein_atom']}-nt{mp['rna_res']}{mp['rna_base']} {mp['rna_atom']}"])

    def MOTIF_POS(nt):
        return m01.MOTIF_START <= nt <= m01.MOTIF_END

    with open(os.path.join(RESULTS, "v150_seed186005_contacts_per_nucleotide_10.csv"), "w",
              newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "nt", "rna_base", "contacts_lt3_5",
                    "min_dist_A", "n_protein_res", "in_motif_5_11"])
        for key in ORDER:
            for mm in range(5):
                for e in profiles[key]["per_nt"][mm]:
                    w.writerow([key, JOBS[key]["short"], mm, e["nt"], e["base"],
                                e["contacts_lt3_5"], e["min_dist"], e["n_protein_res"],
                                int(MOTIF_POS(e["nt"]))])

    print("wrote results/v150_seed186005_summary.json")
    print("wrote v150_seed186005_models_10.csv (10 rows), v150_seed186005_clashes_10.csv",
          f"({len(all_sub2)} pairs), v150_seed186005_clashes_summary_10.csv (10 rows),",
          "v150_seed186005_contacts_per_nucleotide_10.csv (150 rows)")
    for key in ORDER:
        js = job_summaries[key]
        print(f"{key:15s} ipTM med {js['medians']['iptm']:.2f} range {js['ranges']['iptm']} | "
              f"PAE full med {round(float(np.median(js['pae_min_full_values'])),2):.2f} | "
              f"PAE summary med {round(float(np.median(js['pae_min_summary_values'])),2):.2f} | "
              f"rank med {js['medians']['ranking_score']:.2f} | has_clash0 {js['n_models_has_clash_0']}/5 | "
              f"<2.0 A pairs {js['sub2_pairs_total']} | min dist {js['ranges']['min_prot_rna_dist'][0]}")
    print("3-seed S3-S2 (A0A):", deltas_a0a, "| I1:", deltas_i1, "| sign test p =", p_sign)
    print("gap decomposition:", gap_decomposition["statement"])
    print("stem candidate:", stem["S3_candidate_text"])
    print("conclusion (KO):", conclusion_ko)


if __name__ == "__main__":
    main()
