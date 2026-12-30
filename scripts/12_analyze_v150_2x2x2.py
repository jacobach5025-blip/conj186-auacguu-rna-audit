#!/usr/bin/env python3
# 업데이트: 2026-12-30 20:20 KST
"""12_analyze_v150_2x2x2.py — v1.5.0 supplement for #186: the 2×2×2 seed-186003 completion.

Analyzes the four AlphaFold Server v3 (AF3) jobs executed for 2026-12-30 (KST) — seed 186003
with the dinucleotide-matched control RNAs S2 / S3 on both proteins (4 jobs × 5 models = 20
new models):

  a0a_s2_186003    A0A0E0RS31 + S2 RNA AUAUAUCGUUACCUC   seed 186003
  a0a_s3_186003    A0A0E0RS31 + S3 RNA AUAUUAUCGUACCUC   seed 186003
  i1_s2_186003     I1RW29    + S2 RNA AUAUAUCGUUACCUC   seed 186003
  i1_s3_186003     I1RW29    + S3 RNA AUAUUAUCGUACCUC   seed 186003

Together with the v1.4.0 jobs at seed 186001 (a0a_s2_186001, a0a_s3_186001, i1_s2_186001,
i1_s3_186001) these close the balanced 2×2×2 core: protein {A0A0E0RS31, I1RW29} × RNA {S2, S3}
× seed {186001, 186003} = 8 cells × 5 models = 40 models. With the 45 prior models (v1.2.0
core 15, v1.3.0 supplement 25, v1.4.0 non-core job i1_shuf_186003 5) the package now holds
65 + 20 = 85 unique models (17 jobs × 5).

Raw archives: four AF3 `.zip` archives under `<workspace>/attachments/2026-12-30/`
(`fold_conj186_<stem>-<hash>.zip`); extracted cleanly (zip-member bytes, verified) into
`<workspace>/tmp/af3_2026-12-30/{1_186_A0A_S2_186003, 2_186_A0A_S3_186003,
3_186_I1RW29_S2_186003, 4_186_I1RW29_S3_186003}/`. The unrelated `#135` folders in the same
tmp directory (`5_135_native_135002`, `6_135_GCex_135002`) are never read or written.

Outputs:
  results/v150_2x2x2_summary.json            v1.5.0 supplement block (also merged into
                                              results/summary_metrics.json under
                                              "v15_2x2x2_supplement")
  results/v150_models_20.csv                  one row per new model (20)
  results/v150_clashes_20.csv                 protein–RNA heavy-atom pairs < 2.0 Å (20 models)
  results/v150_clashes_summary_20.csv         per-model overlap counts / minimum distance
  results/v150_contacts_per_nucleotide_20.csv model × RNA nucleotide (20 × 15 = 300 rows)

Interpretation rules enforced here:
  * descriptive only — NO inferential statistics / paired tests (5 models per job are 5
    diffusion samples from one seed = pseudo-replicates; AF3 m0–m4 are ranked models);
  * the 25 cross-pairs of a 5-vs-5 comparison reuse 10 models and are NOT 25 independent
    observations;
  * the 625 leave-one-out combinations (drop one model from each of four cells) and the
    5^8 = 390,625 single-deletion combination check of the seed difference are descriptive
    sensitivity quantities; sign counts use the 3-decimal rounded values;
  * claims are limited to a reproducible protein-dependent difference in predicted interface
    confidence. Attribution to a specific recognition motif or biological binding preference
    is NOT supported (see claims_table and upper_bound_conclusion_en).
"""
import argparse
import csv
import glob
import hashlib
import importlib.util
import itertools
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
VERSION = "1.5.0"
DATE = "2026-12-30"

# ------------------------------------------------------------------ load 01 helpers (no main)
_spec = importlib.util.spec_from_file_location(
    "conj186_01", os.path.join(HERE, "01_analyze_15models.py"))
m01 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m01)
PROT = m01.PROT
RNA_NATIVE = m01.RNA_NATIVE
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


# ------------------------------------------------------------------ the four v1.5.0 jobs
JOBS = {
    "a0a_s2_186003": dict(
        short="A·D2-3", dir="1_186_A0A_S2_186003",
        stem="fold_conj186_a0a0e0rs31_s2_seed186003", seed="186003",
        job="CONJ186_A0A0E0RS31_S2_seed186003",
        input_json="v150/CONJ186_A0A0E0RS31_S2_seed186003.json",
        protein="A0A0E0RS31", rna=RNA_S2, rna_code="S2",
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + dinucleotide-matched control S2 RNA AUAUAUCGUUACCUC (seed 186003)",
        rna_name="dinucleotide-matched control S2 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
    "a0a_s3_186003": dict(
        short="A·D3-3", dir="2_186_A0A_S3_186003",
        stem="fold_conj186_a0a0e0rs31_s3_seed186003", seed="186003",
        job="CONJ186_A0A0E0RS31_S3_seed186003",
        input_json="v150/CONJ186_A0A0E0RS31_S3_seed186003.json",
        protein="A0A0E0RS31", rna=RNA_S3, rna_code="S3",
        expected_tokens={"A": 425, "B": 15}, expected_atoms={"A": 3375, "B": 312},
        label="A0A0E0RS31 (425 aa) + dinucleotide-matched control S3 RNA AUAUUAUCGUACCUC (seed 186003)",
        rna_name="dinucleotide-matched control S3 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
    "i1_s2_186003": dict(
        short="I·D2-3", dir="3_186_I1RW29_S2_186003",
        stem="fold_conj186_i1rw29_s2_seed186003", seed="186003",
        job="CONJ186_I1RW29_S2_seed186003",
        input_json="v150/CONJ186_I1RW29_S2_seed186003.json",
        protein="I1RW29", rna=RNA_S2, rna_code="S2",
        expected_tokens={"A": 364, "B": 15}, expected_atoms={"A": 2912, "B": 312},
        label="I1RW29 paralog (364 aa) + dinucleotide-matched control S2 RNA AUAUAUCGUUACCUC (seed 186003)",
        rna_name="dinucleotide-matched control S2 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
    "i1_s3_186003": dict(
        short="I·D3-3", dir="4_186_I1RW29_S3_186003",
        stem="fold_conj186_i1rw29_s3_seed186003", seed="186003",
        job="CONJ186_I1RW29_S3_seed186003",
        input_json="v150/CONJ186_I1RW29_S3_seed186003.json",
        protein="I1RW29", rna=RNA_S3, rna_code="S3",
        expected_tokens={"A": 364, "B": 15}, expected_atoms={"A": 2912, "B": 312},
        label="I1RW29 paralog (364 aa) + dinucleotide-matched control S3 RNA AUAUUAUCGUACCUC (seed 186003)",
        rna_name="dinucleotide-matched control S3 15-nt RNA (A4 U6 C4 G1; AUACGUU removed)"),
}
ORDER = ["a0a_s2_186003", "a0a_s3_186003", "i1_s2_186003", "i1_s3_186003"]


# ------------------------------------------------------------------ clean archive extraction
def ensure_extracted(af3_root, zip_dir):
    """Extract the four #186 zip archives cleanly (member bytes only) and verify every file.

    Only the four job folders (1_186_*, 2_186_*, 3_186_*, 4_186_*) are touched; other folders
    in af3_root (e.g. the unrelated #135 runs 5_135_*, 6_135_*) are never read or written.
    Existing files are kept only if their bytes equal the archive member; otherwise they are
    (re)written from the archive.
    """
    out = {}
    for key in ORDER:
        c = JOBS[key]
        target = os.path.join(af3_root, c["dir"])
        assert os.path.basename(target) == c["dir"] and "_186_" in c["dir"]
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
        out[key] = dict(zip_file=os.path.basename(zp), zip_sha256=sha256(zp),
                        extracted_dir=os.path.relpath(target, WS).replace(os.sep, "/") + "/",
                        n_files=len(hashes), n_existing_identical=n_existing_ok,
                        n_written_now=n_written, all_members_identical_to_zip=True,
                        raw_files_sha256=dict(sorted(hashes.items())))
    return out


# ------------------------------------------------------------------ input verification
def verify_inputs_v150(af3_root):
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
        input_chain_order = []
        for s in jr["sequences"]:
            input_chain_order.append("protein" if "proteinChain" in s else "rna")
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
            input_chain_order=input_chain_order,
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


def sign_counts(vals):
    """Sign counts on the 3-decimal rounded values (repository convention)."""
    r = np.round(np.asarray(vals, dtype=float), 3)
    return dict(n_positive=int((r > 0).sum()), n_tie=int((r == 0).sum()),
                n_negative=int((r < 0).sum()), n_total=int(r.size))


def sign_counts_raw(vals):
    v = np.asarray(vals, dtype=float)
    return dict(n_positive=int((v > 0).sum()), n_zero=int((v == 0).sum()),
                n_negative=int((v < 0).sum()), n_total=int(v.size))


def loo_did(a_c, a_n, i_c, i_n, key="iptm"):
    """Difference-in-differences with single-deletion leave-one-out over four 5-model cells.

    DiD = (median(A_control) - median(A_native)) - (median(I_control) - median(I_native)).
    LOO: drop one model from each of the four cells (5^4 = 625 combinations).
    """
    A, AN, I, IN = (np.array([m[key] for m in z], float) for z in (a_c, a_n, i_c, i_n))
    did = (np.median(A) - np.median(AN)) - (np.median(I) - np.median(IN))
    loo = np.array([(np.median(np.delete(A, a)) - np.median(np.delete(AN, b)))
                    - (np.median(np.delete(I, c_)) - np.median(np.delete(IN, e)))
                    for a, b, c_, e in itertools.product(range(5), repeat=4)])
    sc = sign_counts(loo)
    if round(float(did), 3) > 0:
        maintained = bool(sc["n_positive"] == loo.size)
    elif round(float(did), 3) < 0:
        maintained = bool(sc["n_negative"] == loo.size)
    else:
        maintained = False
    return dict(did=round(float(did), 3), components=dict(a_control=round(float(np.median(A)), 3),
                                                          a_native=round(float(np.median(AN)), 3),
                                                          i_control=round(float(np.median(I)), 3),
                                                          i_native=round(float(np.median(IN)), 3)),
                a_delta=round(float(np.median(A) - np.median(AN)), 3),
                i_delta=round(float(np.median(I) - np.median(IN)), 3),
                leave_one_out=dict(n_combinations=int(loo.size),
                                   min=round(float(loo.min()), 3), max=round(float(loo.max()), 3),
                                   n_positive=sc["n_positive"], n_tie=sc["n_tie"],
                                   n_negative=sc["n_negative"],
                                   direction_maintained=maintained),
                sign_counts_3dec=sc, sign_counts_raw=sign_counts_raw(loo))


def loo25(cv, nv, key="iptm"):
    """Both-side single-deletion (drop one model from each 5-model cell, 5x5 = 25)."""
    c = np.array([m[key] if isinstance(m, dict) else m for m in cv], float)
    n = np.array([m[key] if isinstance(m, dict) else m for m in nv], float)
    loo = np.array([np.median(np.delete(c, j)) - np.median(np.delete(n, i))
                    for i, j in itertools.product(range(5), repeat=2)])
    sc = sign_counts(loo)
    return dict(n_combinations=int(loo.size), min=round(float(loo.min()), 3),
                max=round(float(loo.max()), 3), n_positive=sc["n_positive"],
                n_negative=sc["n_negative"], n_zero=sc["n_tie"])


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(WS, "tmp", "af3_2026-12-30"))
    ap.add_argument("--zip-dir", default=os.path.join(WS, "attachments", "2026-12-30"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    zip_dir = os.path.abspath(args.zip_dir)
    assert os.path.isdir(af3_root), af3_root
    assert os.path.isdir(zip_dir), zip_dir

    raw_archives = ensure_extracted(af3_root, zip_dir)
    input_checks = verify_inputs_v150(af3_root)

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
    assert len(rows) == 20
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

    # ------------------------------------------------------------------ previous jobs (65 models)
    core = json.load(open(os.path.join(RESULTS, "summary_metrics.json"), encoding="utf-8"))
    S13 = core["v13_2x2_supplement"]
    S14 = core["v14_dinuc_controls_supplement"]
    assert S13["version"] == "1.3.0" and len(S13["models"]) == 25
    assert S14["version"] == "1.4.0" and len(S14["models"]) == 25
    assert core["models"] and len(core["models"]) == 15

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
        J[jid] = dict(protein=S13["design"]["jobs"][jid]["protein"],
                      rna=("shuf" if ms[0]["rna"] == m01.RNA_SHUF else "native"), seed=ms[0]["seed"],
                      job_name=ms[0]["job_name"], source="v1.3.0 supplement",
                      **model_values(ms))
    for jid in S14["design"]["order"]:
        ms = [m for m in S14["models"] if m["condition"] == jid]
        assert len(ms) == 5
        J[jid] = dict(protein=JOBS.get(jid, {}).get("protein") or S14["design"]["jobs"][jid]["protein"],
                      rna=JOBS.get(jid, {}).get("rna_code") or S14["design"]["jobs"][jid]["rna_code"],
                      seed=ms[0]["seed"], job_name=ms[0]["job_name"],
                      source="v1.4.0 supplement", **model_values(ms))
    for key in ORDER:
        ms = [r for r in rows if r["condition"] == key]
        J[key] = dict(protein=JOBS[key]["protein"], rna=JOBS[key]["rna_code"],
                      seed=JOBS[key]["seed"], job_name=JOBS[key]["job"],
                      source="v1.5.0 supplement", **model_values(ms))
    assert J["v120_paralog_186003"]["protein"] == "I1RW29" and J["v120_paralog_186003"]["seed"] == "186003"
    assert J["v120_native_186001"]["protein"] == "A0A0E0RS31" and J["v120_native_186001"]["seed"] == "186001"

    # ------------------------------------------------------------------ 85 unique models, 2x2x2 core
    all_models = ([("v1.2.0", m["job_name"], m["model"]) for m in core["models"]]
                  + [("v1.3.0", m["job_name"], m["model"]) for m in S13["models"]]
                  + [("v1.4.0", m["job_name"], m["model"]) for m in S14["models"]]
                  + [("v1.5.0", r["job_name"], r["model"]) for r in rows])
    keyset = [(j, mm) for _, j, mm in all_models]
    assert len(keyset) == 85 and len(set(keyset)) == 85, (len(keyset), len(set(keyset)))

    NATIVE = {("A0A0E0RS31", "186001"): ("v120_native_186001", "v1.2.0 core `native`"),
              ("I1RW29", "186001"): ("i1_native_186001", "v1.3.0 supplement"),
              ("A0A0E0RS31", "186003"): ("a0a_native_186003", "v1.3.0 supplement"),
              ("I1RW29", "186003"): ("v120_paralog_186003", "v1.2.0 core `paralog`")}
    CORE_CELLS = {
        ("A0A0E0RS31", "S2", "186001"): ("a0a_s2_186001", "v1.4.0 supplement", "A·D2"),
        ("A0A0E0RS31", "S3", "186001"): ("a0a_s3_186001", "v1.4.0 supplement", "A·D3"),
        ("I1RW29", "S2", "186001"): ("i1_s2_186001", "v1.4.0 supplement", "I·D2"),
        ("I1RW29", "S3", "186001"): ("i1_s3_186001", "v1.4.0 supplement", "I·D3"),
        ("A0A0E0RS31", "S2", "186003"): ("a0a_s2_186003", "v1.5.0 supplement", "A·D2-3"),
        ("A0A0E0RS31", "S3", "186003"): ("a0a_s3_186003", "v1.5.0 supplement", "A·D3-3"),
        ("I1RW29", "S2", "186003"): ("i1_s2_186003", "v1.5.0 supplement", "I·D2-3"),
        ("I1RW29", "S3", "186003"): ("i1_s3_186003", "v1.5.0 supplement", "I·D3-3"),
    }
    assert sum(len(J[j]["iptm"]) for j, _, _ in CORE_CELLS.values()) == 40
    n_native_ref = sum(len(J[NATIVE[k][0]]["iptm"]) for k in NATIVE)  # 4 x 5 = 20
    shuf_jobs = ["v120_shuf_186002", "a0a_shuf_186001", "a0a_shuf_186003",
                 "i1_shuf_186001", "i1_shuf_186003"]
    assert n_native_ref == 20 and sum(len(J[j]["iptm"]) for j in shuf_jobs) == 25
    assert 40 + n_native_ref + 25 == 85
    model_inventory = dict(
        total_unique_models=85, existing_models=65, new_models=20, n_jobs_total=17,
        core_2x2x2=dict(design="protein {A0A0E0RS31, I1RW29} × RNA {S2, S3} × seed {186001, 186003}",
                        n_cells=8, models_per_cell=5, n_models=40),
        seed_matched_native_references=dict(
            n_jobs=4, n_models=20,
            jobs={"A0A0E0RS31_186001": NATIVE[("A0A0E0RS31", "186001")][0],
                  "I1RW29_186001": NATIVE[("I1RW29", "186001")][0],
                  "A0A0E0RS31_186003": NATIVE[("A0A0E0RS31", "186003")][0],
                  "I1RW29_186003": NATIVE[("I1RW29", "186003")][0]}),
        shufRNA_and_prior_controls=dict(n_jobs=5, n_models=25, jobs=shuf_jobs),
        note="65 existing (v1.2.0 core 15 + v1.3.0 25 + v1.4.0 25) + 20 new = 85 unique models; "
             "40 in the balanced 2×2×2 core (8 cells × 5), 20 seed-matched native reference models "
             "(4 jobs) and 25 shufRNA / prior control models (5 jobs).")

    def med(x):
        return round(float(np.median(x)), 3)

    # ------------------------------------------------------------------ pairwise vs native (8)
    COMPARISONS = [
        ("A0A0E0RS31", "S2", "186001", "a0a_s2_186001"),
        ("A0A0E0RS31", "S3", "186001", "a0a_s3_186001"),
        ("I1RW29", "S2", "186001", "i1_s2_186001"),
        ("I1RW29", "S3", "186001", "i1_s3_186001"),
        ("A0A0E0RS31", "S2", "186003", "a0a_s2_186003"),
        ("A0A0E0RS31", "S3", "186003", "a0a_s3_186003"),
        ("I1RW29", "S2", "186003", "i1_s2_186003"),
        ("I1RW29", "S3", "186003", "i1_s3_186003"),
    ]
    comparisons = []
    comp_index = {}
    for prot, ctrl, seed, cj in COMPARISONS:
        nj, nsrc = NATIVE[(prot, seed)]
        nv, cv = J[nj]["iptm"], J[cj]["iptm"]
        gt = sum(1 for a in nv for b in cv if b > a)
        eq = sum(1 for a in nv for b in cv if b == a)
        lt = 25 - gt - eq
        loo25_e = loo25(cv, nv)
        loo10 = []
        for i in range(5):
            loo10.append(np.median(cv) - np.median([x for t, x in enumerate(nv) if t != i]))
        for j in range(5):
            loo10.append(np.median([x for t, x in enumerate(cv) if t != j]) - np.median(nv))
        nm, cm = med(nv), med(cv)
        entry = dict(
            protein=prot, control=ctrl, seed=seed, native_job=nj, control_job=cj,
            native_source=nsrc, control_source=J[cj]["source"],
            native_iptm_values=nv, control_iptm_values=cv,
            native_iptm_median=nm, control_iptm_median=cm,
            delta_iptm_median=round(cm - nm, 3),
            delta_iptm_mean=round(float(np.mean(cv) - np.mean(nv)), 3),
            cross_pairs_n=25, n_control_gt_native=gt, n_equal=eq, n_native_gt_control=lt,
            leave_one_out_one_each=loo25_e,
            leave_one_out_single_side=dict(n_combinations=len(loo10),
                                           min=round(float(min(loo10)), 3),
                                           max=round(float(max(loo10)), 3)),
            native_pae_min_summary_median=med(J[nj]["paesum"]),
            control_pae_min_summary_median=med(J[cj]["paesum"]),
            delta_pae_min_summary=round(med(J[cj]["paesum"]) - med(J[nj]["paesum"]), 2),
            native_pae_min_full_median=med(J[nj]["paefull"]),
            control_pae_min_full_median=med(J[cj]["paefull"]),
            delta_pae_min_full=round(med(J[cj]["paefull"]) - med(J[nj]["paefull"]), 2),
            native_pae_min_BA_summary_median=round(float(np.median(ba_summary[nj])), 2) if nj in ba_summary else None,
            control_pae_min_BA_summary_median=round(float(np.median(ba_summary[cj])), 2) if cj in ba_summary else None,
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
            note="descriptive only (pseudo-replicates; no inferential statistics); the 25 cross "
                 "pairs reuse 5+5 models and are not 25 independent observations")
        comparisons.append(entry)
        comp_index[f"{prot}/{ctrl}/{seed}"] = entry

    def C(prot, ctrl, seed):
        return comp_index[f"{prot}/{ctrl}/{seed}"]

    # brief anchors — pairwise vs native
    assert C("A0A0E0RS31", "S2", "186001")["delta_iptm_median"] == 0.20
    assert C("I1RW29", "S2", "186001")["delta_iptm_median"] == 0.14
    assert C("A0A0E0RS31", "S3", "186001")["delta_iptm_median"] == 0.32
    assert C("I1RW29", "S3", "186001")["delta_iptm_median"] == 0.04
    assert C("A0A0E0RS31", "S2", "186003")["delta_iptm_median"] == 0.18
    assert C("I1RW29", "S2", "186003")["delta_iptm_median"] == 0.09
    assert C("A0A0E0RS31", "S3", "186003")["delta_iptm_median"] == 0.40
    assert C("I1RW29", "S3", "186003")["delta_iptm_median"] == 0.04
    assert [C(p, r, s)["n_control_gt_native"] for p, r, s, _ in COMPARISONS] == [23, 25, 22, 22, 20, 25, 20, 18]
    assert [C(p, r, s)["control_iptm_median"] for p, r, s, _ in COMPARISONS] == [0.43, 0.55, 0.54, 0.44, 0.42, 0.64, 0.52, 0.47]
    assert [C(p, r, s)["native_iptm_median"] for p, r, s, _ in COMPARISONS] == [0.23, 0.23, 0.40, 0.40, 0.24, 0.24, 0.43, 0.43]
    assert [C(p, r, s)["delta_pae_min_summary"] for p, r, s, _ in COMPARISONS] == [-8.32, -10.36, -2.04, -1.63, -7.07, -10.24, -1.98, -1.40]
    assert (C("A0A0E0RS31", "S2", "186001")["leave_one_out_one_each"]["min"],
            C("A0A0E0RS31", "S2", "186001")["leave_one_out_one_each"]["max"]) == (0.175, 0.215)
    assert (C("I1RW29", "S2", "186001")["leave_one_out_one_each"]["min"],
            C("I1RW29", "S2", "186001")["leave_one_out_one_each"]["max"]) == (0.105, 0.195)
    assert (C("A0A0E0RS31", "S3", "186001")["leave_one_out_one_each"]["min"],
            C("A0A0E0RS31", "S3", "186001")["leave_one_out_one_each"]["max"]) == (0.305, 0.360)
    assert (C("I1RW29", "S3", "186001")["leave_one_out_one_each"]["min"],
            C("I1RW29", "S3", "186001")["leave_one_out_one_each"]["max"]) == (0.040, 0.105)
    assert (C("A0A0E0RS31", "S2", "186003")["leave_one_out_one_each"]["min"],
            C("A0A0E0RS31", "S2", "186003")["leave_one_out_one_each"]["max"]) == (0.125, 0.190)
    assert (C("I1RW29", "S2", "186003")["leave_one_out_one_each"]["min"],
            C("I1RW29", "S2", "186003")["leave_one_out_one_each"]["max"]) == (0.075, 0.120)
    assert (C("A0A0E0RS31", "S3", "186003")["leave_one_out_one_each"]["min"],
            C("A0A0E0RS31", "S3", "186003")["leave_one_out_one_each"]["max"]) == (0.400, 0.415)
    assert (C("I1RW29", "S3", "186003")["leave_one_out_one_each"]["min"],
            C("I1RW29", "S3", "186003")["leave_one_out_one_each"]["max"]) == (0.005, 0.090)
    assert all(C(p, r, s)["leave_one_out_one_each"]["n_positive"] == 25 for p, r, s, _ in COMPARISONS)

    # ------------------------------------------------------------------ S3 − S2 per protein and seed
    s3_minus_s2 = {}
    for prot in ("A0A0E0RS31", "I1RW29"):
        for seed in ("186001", "186003"):
            j2 = CORE_CELLS[(prot, "S2", seed)][0]
            j3 = CORE_CELLS[(prot, "S3", seed)][0]
            v2, v3 = J[j2]["iptm"], J[j3]["iptm"]
            gt = sum(1 for a in v2 for b in v3 if b > a)
            eq = sum(1 for a in v2 for b in v3 if b == a)
            ent = dict(
                protein=prot, seed=seed, s2_job=j2, s3_job=j3,
                s2_iptm_values=v2, s3_iptm_values=v3,
                s2_iptm_median=med(v2), s3_iptm_median=med(v3),
                delta_iptm_median=round(med(v3) - med(v2), 3),
                delta_iptm_mean=round(float(np.mean(v3) - np.mean(v2)), 3),
                n_s3_gt_s2=gt, n_equal=eq, n_s2_gt_s3=25 - gt - eq,
                leave_one_out_one_each=loo25(v3, v2),
                s2_pae_min_summary_median=med(J[j2]["paesum"]),
                s3_pae_min_summary_median=med(J[j3]["paesum"]),
                delta_pae_min_summary=round(med(J[j3]["paesum"]) - med(J[j2]["paesum"]), 2),
                delta_pae_min_full=round(med(J[j3]["paefull"]) - med(J[j2]["paefull"]), 2),
                delta_pae_min_BA_full=round(med(J[j3]["paeba"]) - med(J[j2]["paeba"]), 2),
                s2_rna_plddt_median=med(J[j2]["plddt_rna"]),
                s3_rna_plddt_median=med(J[j3]["plddt_rna"]),
                delta_rna_plddt=round(med(J[j3]["plddt_rna"]) - med(J[j2]["plddt_rna"]), 2))
            s3_minus_s2[f"{prot}/{seed}"] = ent
    assert s3_minus_s2["A0A0E0RS31/186001"]["delta_iptm_median"] == 0.12
    assert s3_minus_s2["A0A0E0RS31/186003"]["delta_iptm_median"] == 0.22
    assert s3_minus_s2["I1RW29/186001"]["delta_iptm_median"] == -0.10
    assert s3_minus_s2["I1RW29/186003"]["delta_iptm_median"] == -0.05
    # ranking reversal across both seeds
    assert (s3_minus_s2["A0A0E0RS31/186001"]["delta_iptm_median"] > 0
            and s3_minus_s2["A0A0E0RS31/186003"]["delta_iptm_median"] > 0)
    assert (s3_minus_s2["I1RW29/186001"]["delta_iptm_median"] < 0
            and s3_minus_s2["I1RW29/186003"]["delta_iptm_median"] < 0)

    # ------------------------------------------------------------------ DiD (S3 − S2) per seed
    did_s3s2 = {}
    for seed in ("186001", "186003"):
        a2 = J[CORE_CELLS[("A0A0E0RS31", "S2", seed)][0]]
        a3 = J[CORE_CELLS[("A0A0E0RS31", "S3", seed)][0]]
        i2 = J[CORE_CELLS[("I1RW29", "S2", seed)][0]]
        i3 = J[CORE_CELLS[("I1RW29", "S3", seed)][0]]

        d_ip = loo_did(*[[{"v": x} for x in a3["iptm"]], [{"v": x} for x in a2["iptm"]],
                         [{"v": x} for x in i3["iptm"]], [{"v": x} for x in i2["iptm"]]], key="v")
        d_pae = loo_did(*[[{"v": x} for x in a3["paesum"]], [{"v": x} for x in a2["paesum"]],
                          [{"v": x} for x in i3["paesum"]], [{"v": x} for x in i2["paesum"]]], key="v")
        d_paef = loo_did(*[[{"v": x} for x in a3["paefull"]], [{"v": x} for x in a2["paefull"]],
                           [{"v": x} for x in i3["paefull"]], [{"v": x} for x in i2["paefull"]]], key="v")
        d_paeba = loo_did(*[[{"v": x} for x in a3["paeba"]], [{"v": x} for x in a2["paeba"]],
                            [{"v": x} for x in i3["paeba"]], [{"v": x} for x in i2["paeba"]]], key="v")
        did_s3s2[f"S3_minus_S2_{seed}"] = dict(
            seed=seed, contrast="((A0A0E0RS31 S3 − A0A0E0RS31 S2) − (I1RW29 S3 − I1RW29 S2))",
            jobs=dict(a0a_s3=CORE_CELLS[("A0A0E0RS31", "S3", seed)][0],
                      a0a_s2=CORE_CELLS[("A0A0E0RS31", "S2", seed)][0],
                      i1_s3=CORE_CELLS[("I1RW29", "S3", seed)][0],
                      i1_s2=CORE_CELLS[("I1RW29", "S2", seed)][0]),
            iptm=dict(did=d_ip["did"], components=d_ip["components"],
                      a0a_delta=d_ip["a_delta"], i1_delta=d_ip["i_delta"],
                      polarity="positive = S3 − S2 contrast larger for A0A0E0RS31",
                      leave_one_out=d_ip["leave_one_out"],
                      sign_counts_3dec=d_ip["sign_counts_3dec"]),
            pae_min_summary=dict(did=d_pae["did"], components=d_pae["components"],
                                 a0a_delta=d_pae["a_delta"], i1_delta=d_pae["i_delta"],
                                 polarity="negative = S3 − S2 PAE contrast lower (better) for A0A0E0RS31",
                                 leave_one_out=d_pae["leave_one_out"],
                                 sign_counts_3dec=d_pae["sign_counts_3dec"]),
            pae_min_full=dict(did=d_paef["did"], leave_one_out=d_paef["leave_one_out"]),
            pae_min_BA_full=dict(did=d_paeba["did"], leave_one_out=d_paeba["leave_one_out"],
                                 note="RNA→protein (B→A) full-data convention, reported separately"),
            note="descriptive only (pseudo-replicates; no inferential statistics)")
    a = did_s3s2["S3_minus_S2_186001"]
    b = did_s3s2["S3_minus_S2_186003"]
    assert a["iptm"]["did"] == 0.22 and a["iptm"]["leave_one_out"]["min"] == 0.15 and a["iptm"]["leave_one_out"]["max"] == 0.28
    assert a["iptm"]["leave_one_out"]["n_positive"] == 625 and a["iptm"]["leave_one_out"]["n_negative"] == 0
    assert a["pae_min_summary"]["did"] == -2.45 and a["pae_min_summary"]["leave_one_out"]["n_negative"] == 625
    assert b["iptm"]["did"] == 0.27 and b["iptm"]["leave_one_out"]["min"] == 0.25 and b["iptm"]["leave_one_out"]["max"] == 0.35
    assert b["iptm"]["leave_one_out"]["n_positive"] == 625 and b["iptm"]["leave_one_out"]["n_negative"] == 0
    assert b["pae_min_summary"]["did"] == -3.75 and b["pae_min_summary"]["leave_one_out"]["n_negative"] == 625

    # ------------------------------------------------------------------ native-referenced DiD (4)
    native_did = {}
    for ctrl in ("S2", "S3"):
        for seed in ("186001", "186003"):
            nj, _ = NATIVE[("A0A0E0RS31", seed)]
            nj_i, _ = NATIVE[("I1RW29", seed)]
            cj_a = CORE_CELLS[("A0A0E0RS31", ctrl, seed)][0]
            cj_i = CORE_CELLS[("I1RW29", ctrl, seed)][0]
            d = loo_did([{"v": x} for x in J[cj_a]["iptm"]], [{"v": x} for x in J[nj]["iptm"]],
                        [{"v": x} for x in J[cj_i]["iptm"]], [{"v": x} for x in J[nj_i]["iptm"]],
                        key="v")
            key = f"{ctrl}_minus_native_{seed}"
            native_did[key] = dict(
                control=ctrl, seed=seed,
                contrast=f"((A0A0E0RS31 {ctrl} − A0A0E0RS31 native) − (I1RW29 {ctrl} − I1RW29 native))",
                jobs=dict(a0a_control=cj_a, a0a_native=nj, i1_control=cj_i, i1_native=nj_i),
                did=d["did"], components=d["components"], a0a_delta=d["a_delta"], i1_delta=d["i_delta"],
                leave_one_out=d["leave_one_out"], sign_counts_3dec=d["sign_counts_3dec"],
                note="descriptive only; sign counts use 3-decimal rounded values")
    assert native_did["S2_minus_native_186001"]["did"] == 0.06
    assert native_did["S2_minus_native_186001"]["sign_counts_3dec"] == {"n_positive": 535, "n_tie": 12, "n_negative": 78, "n_total": 625}
    assert native_did["S2_minus_native_186003"]["did"] == 0.09
    assert native_did["S2_minus_native_186003"]["sign_counts_3dec"]["n_positive"] == 625
    assert native_did["S3_minus_native_186001"]["did"] == 0.28
    assert native_did["S3_minus_native_186001"]["sign_counts_3dec"]["n_positive"] == 625
    assert native_did["S3_minus_native_186003"]["did"] == 0.36
    assert native_did["S3_minus_native_186003"]["sign_counts_3dec"]["n_positive"] == 625

    # ------------------------------------------------------------------ seed-strengthening self-falsification
    # D = DiD(186003) − DiD(186001) over all single-deletion combinations of the eight cells (5^8).
    def loo_meds(job):
        v = np.array(J[job]["iptm"], float)
        return np.array([np.median(np.delete(v, i)) for i in range(5)])

    L = [loo_meds(CORE_CELLS[("A0A0E0RS31", "S3", "186001")][0]),
         loo_meds(CORE_CELLS[("A0A0E0RS31", "S2", "186001")][0]),
         loo_meds(CORE_CELLS[("I1RW29", "S3", "186001")][0]),
         loo_meds(CORE_CELLS[("I1RW29", "S2", "186001")][0]),
         loo_meds(CORE_CELLS[("A0A0E0RS31", "S3", "186003")][0]),
         loo_meds(CORE_CELLS[("A0A0E0RS31", "S2", "186003")][0]),
         loo_meds(CORE_CELLS[("I1RW29", "S3", "186003")][0]),
         loo_meds(CORE_CELLS[("I1RW29", "S2", "186003")][0])]
    d1 = L[0][:, None, None, None] - L[1][None, :, None, None] - L[2][None, None, :, None] + L[3][None, None, None, :]
    d3 = L[4][:, None, None, None] - L[5][None, :, None, None] - L[6][None, None, :, None] + L[7][None, None, None, :]
    D = (d3[:, :, :, :, None, None, None, None] - d1[None, None, None, None, :, :, :, :]).ravel()
    assert D.size == 5 ** 8 == 390625
    rD = np.round(D, 3)
    sc_seed = dict(n_positive=int((rD > 0).sum()), n_tie=int((rD == 0).sum()),
                   n_negative=int((rD < 0).sum()), n_total=int(rD.size))
    observed_diff = round(did_s3s2["S3_minus_S2_186003"]["iptm"]["did"]
                          - did_s3s2["S3_minus_S2_186001"]["iptm"]["did"], 3)
    seed_check = dict(
        question="Does the S3 − S2 interaction strengthen between seeds 186001 and 186003 "
                 "(point estimate 0.22 → 0.27, difference +0.05)?",
        did_186001=did_s3s2["S3_minus_S2_186001"]["iptm"]["did"],
        did_186003=did_s3s2["S3_minus_S2_186003"]["iptm"]["did"],
        observed_difference=observed_diff,
        method="For every single-deletion combination of the eight 5-model cells of the 2×2×2 core "
               "(drop one model per cell; 5^8 = 390,625 combinations) recompute "
               "D = DiD(186003) − DiD(186001); sign counts on 3-decimal rounded values.",
        n_combinations=int(D.size),
        min=round(float(rD.min()), 3), max=round(float(rD.max()), 3),
        sign_counts_3dec=sc_seed,
        sign_counts_raw=sign_counts_raw(D),
        fraction_negative=round(sc_seed["n_negative"] / sc_seed["n_total"], 4),
        fraction_tie=round(sc_seed["n_tie"] / sc_seed["n_total"], 4),
        verdict="REJECTED — the claim that the interaction strengthened between seeds is not "
                "supported: the 390,625 single-deletion combinations include "
                f"{sc_seed['n_negative']} negative ({sc_seed['n_negative']/D.size*100:.2f}%) and "
                f"{sc_seed['n_tie']} tie values (range {round(float(rD.min()),3):+.3f} to "
                f"{round(float(rD.max()),3):+.3f}). The +0.05 difference in the point estimate "
                "must not be reported as seed strengthening.",
        note="Self-falsification check: the observed +0.05 increase fails the robustness check; "
             "no claim of a larger interaction at seed 186003 is made.")
    assert seed_check["min"] == -0.030 and seed_check["max"] == 0.200
    assert seed_check["sign_counts_3dec"] == {"n_positive": 379985, "n_tie": 2560, "n_negative": 8080, "n_total": 390625}

    # ------------------------------------------------------------------ confounding enumeration (re-verified)
    _spec10 = importlib.util.spec_from_file_location(
        "conj186_10", os.path.join(HERE, "10_analyze_v140_controls.py"))
    m10 = importlib.util.module_from_spec(_spec10)
    _spec10.loader.exec_module(m10)
    sv = m10.seq_verification()
    enum = sv["enumeration"]
    seq3 = enum["sequences_motif_mismatch_ge_3"]
    assert len(seq3) == 3
    confounding = dict(
        enumeration=dict(
            definition=enum["definition"],
            n_dinuc_first_base_fixed=enum["n_dinuc_first_base_fixed"],
            n_both_4nt_ends_fixed=enum["n_both_4nt_ends_fixed"],
            n_both_ends_and_AUACGUU_min_mismatch_ge_3=enum["n_both_ends_and_AUACGUU_min_mismatch_ge_3"],
            n_both_ends_and_exact_4_differences_from_native=enum["n_both_ends_and_exact_4_differences_from_native"],
            n_both_ends_motif_mismatch_ge_3_and_exact_4_differences=enum["n_both_ends_motif_mismatch_ge_3_and_exact_4_differences"],
            sequences_motif_mismatch_ge_3=seq3,
            sequences_selected=enum["sequences_selected"],
            selected_equals_S2_S3=enum["selected_equals_S2_S3"],
            n_660_preserve_CGU=enum["n_660_preserve_CGU"],
            n_12_preserve_CGU=enum["n_12_preserve_CGU"],
            all_660_preserve_CGU=enum["all_660_preserve_CGU"],
            all_12_preserve_CGU=enum["all_12_preserve_CGU"],
            n_12_preserve_CGUU=enum["n_12_preserve_CGUU"],
            n_12_create_UCGU=enum["n_12_create_UCGU"],
            n_12_create_UACC=enum["n_12_create_UACC"],
            n_motif3_with_UCGU=sum(1 for s in seq3 if "UCGU" in s),
            n_motif3_with_UACC=sum(1 for s in seq3 if "UACC" in s),
            all_3_motif3_create_UCGU=all("UCGU" in s for s in seq3),
            all_3_motif3_create_UACC=all("UACC" in s for s in seq3),
            S2_sequence=RNA_S2, S3_sequence=RNA_S3),
        s3_internal_3bp_stem_candidate=sv["s3_internal_3bp_stem"],
        vienna_s3_internal_3bp_probability_percent_existing_repo_calculation=S14["rna_secondary_structure"]["stem_s3_internal_3bp"]["probability_all_pairs_formed_percent"],
        vienna_source="existing repository calculation — v1.4.0 supplement, ViennaRNA 2.8.0, 37 °C, "
                      "free RNA (scripts/10_analyze_v140_controls.py); cited here, not re-run in this build",
        hidden_confounding_statement="S2 and S3 both conserve CGU (660/660 dinucleotide-matched "
                                     "sequences; 12/12 with both 4-nt ends fixed) and both create UCGU "
                                     "and UACC; all 3 motif-mismatch≥3 sequences carry UCGU and UACC. "
                                     "S3 also has an internal 3-bp stem candidate (U2–A11, A3–U10, "
                                     "U4–G9 wobble; existing ViennaRNA probability 1.2189% in free RNA). "
                                     "Therefore S2/S3 test the necessity of the full AUACGUU motif only; "
                                     "sequence constraints and residual structural confounding preclude "
                                     "attribution to a specific recognition motif or biological binding "
                                     "preference.")
    assert enum["n_dinuc_first_base_fixed"] == 660 and enum["n_both_4nt_ends_fixed"] == 12
    assert enum["n_both_ends_and_AUACGUU_min_mismatch_ge_3"] == 3
    assert enum["n_both_ends_motif_mismatch_ge_3_and_exact_4_differences"] == 2
    assert enum["n_660_preserve_CGU"] == 660 and enum["n_12_preserve_CGU"] == 12
    assert confounding["enumeration"]["all_3_motif3_create_UCGU"] and confounding["enumeration"]["all_3_motif3_create_UACC"]
    assert enum["selected_equals_S2_S3"] is True

    # ------------------------------------------------------------------ clash analysis (20 new models)
    all_sub2 = [p for k in ORDER for p in profiles[k]["sub2"]]
    res_counts = {}
    for p in all_sub2:
        res_counts[str(int(p["protein_res"]))] = res_counts.get(str(int(p["protein_res"])), 0) + 1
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
    gmin = min(r["min_prot_rna_dist"] for r in rows)
    clash = dict(
        n_models=20,
        n_models_has_clash_0=sum(1 for r in rows if r["has_clash"] == 0.0),
        n_models_min_dist_lt2=sum(1 for r in rows if r["min_prot_rna_dist"] < 2.0),
        n_models_min_dist_lt1_5=sum(1 for r in rows if r["min_prot_rna_dist"] < 1.5),
        n_models_sub2_pairs_gt0=sum(1 for r in rows if r["contacts_lt2_0"] > 0),
        total_sub2_pairs=sum(r["contacts_lt2_0"] for r in rows),
        total_sub15_pairs=sum(r["contacts_lt1_5"] for r in rows),
        global_min_dist=gmin,
        global_min_pair=[r["min_prot_rna_pair"] for r in rows
                         if r["min_prot_rna_dist"] == gmin][0],
        by_job=by_job_clash,
        definition="protein-RNA heavy-atom atom pairs < 2.0 A (no vdW-radius adjustment); "
                   "AF3 summary has_clash is 0.0 in 20/20 new models and does not flag these local overlaps",
        sub2_pair_residue_counts=dict(sorted(((int(k), int(v)) for k, v in res_counts.items()))),
        sub2_pair_residue_top=sorted([(int(r), int(n)) for r, n in res_counts.items()],
                                     key=lambda x: (-x[1], x[0]))[:12],
        examples=examples,
        sub2_by_model=[dict(condition=r["condition"], short=r["short"], model=r["model"],
                            n_sub2=r["contacts_lt2_0"], n_sub15=r["contacts_lt1_5"],
                            min_dist=r["min_prot_rna_dist"], has_clash=r["has_clash"])
                       for r in rows])
    assert clash["n_models_has_clash_0"] == 20 and clash["n_models_min_dist_lt2"] == 18
    assert clash["n_models_min_dist_lt1_5"] == 14 and clash["total_sub2_pairs"] == 120

    # ------------------------------------------------------------------ ranking (20 new models)
    rform_res = [abs(r["ranking_residual"]) for r in rows]
    top_row = max(rows, key=lambda r: r["ranking_score"])
    fd_a = [r["fraction_disordered"] for r in rows if r["protein_len"] == 425]
    fd_i = [r["fraction_disordered"] for r in rows if r["protein_len"] == 364]
    ranking = dict(
        ranking_formula="empirical identity (20 new models, two-decimal inputs): "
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
        explanation="fraction_disordered is 0.51-0.52 for A0A0E0RS31 (10 models) and 0.20-0.24 for "
                    "I1RW29 (10 models); +0.5*fraction_disordered adds ~+0.13-0.16 to the A0A0E0RS31 "
                    "ranking scores. The highest ranking_score among the 20 new models is "
                    f"{top_row['condition']} m{top_row['model']} ({top_row['ranking_score']:.2f}). "
                    "ranking_score contains 0.8*ipTM and is not an independent confirmation.",
        by_job={k: [dict(model=r["model"], ranking_score=r["ranking_score"], iptm=r["iptm"],
                         ptm=r["ptm"], fraction_disordered=r["fraction_disordered"],
                         pae_min_A_to_B=r["pae_min_A_to_B"], contacts_lt3_5=r["contacts_lt3_5"])
                    for r in rows if r["condition"] == k] for k in ORDER})
    assert ranking["max_abs_residual"] <= 0.01, ranking["max_abs_residual"]

    # ------------------------------------------------------------------ allowed vs prohibited claims
    claims_table = [
        dict(claim="Across two AF3 seeds, the relative ranking of the dinucleotide-matched RNA controls S2 and S3 reversed between A0A0E0RS31 and I1RW29 (S3 − S2 median ipTM +0.120 at 186001 and +0.220 at 186003 in A0A0E0RS31; −0.100 and −0.050 in I1RW29).",
             status="ALLOWED", basis="s3_minus_s2 (8 cells × 5 models); descriptive medians"),
        dict(claim="The median pair-ipTM interaction contrasts (DiD) were +0.22 (seed 186001) and +0.27 (seed 186003), remaining positive in all 625 single-deletion combinations per seed (PAE DiD −2.45 Å and −3.75 Å, negative in 625/625).",
             status="ALLOWED", basis="difference_in_differences: 625/625 positive (ipTM) and 625/625 negative (PAE A→B) for each seed"),
        dict(claim="Every S2/S3 control exceeds the seed-matched native RNA in median ipTM for both proteins and both seeds (ΔipTM +0.040 to +0.400; 18/25–25/25 cross pairs).",
             status="ALLOWED", basis="effect_sizes.comparisons (8 seed-matched comparisons)"),
        dict(claim="These findings support a reproducible protein-dependent difference in predicted interface confidence.",
             status="ALLOWED", basis="upper_bound_conclusion_en"),
        dict(claim="The seed-186003 completion reproduces the seed-186001 ordering: S3 > S2 in A0A0E0RS31 and S2 > S3 in I1RW29.",
             status="ALLOWED", basis="s3_minus_s2: +0.120/+0.220 (A0A) vs −0.100/−0.050 (I1)"),
        dict(claim="The S3 − S2 interaction strengthened between seeds (0.22 → 0.27).",
             status="PROHIBITED", basis="seed_strengthening_check: 390,625 single-deletion combinations range −0.030 to +0.200, with 8,080 negative (2.07%) and 2,560 ties; the +0.05 increase fails the robustness check"),
        dict(claim="Attribution to a specific recognition motif (AUACGUU, CGU, UCGU or UACC) or to a biological binding preference.",
             status="PROHIBITED", basis="confounding_enumeration: CGU conserved 660/660 (12/12 end-fixed); UCGU + UACC forced in 3/3 motif-mismatch≥3 sequences; S3 internal 3-bp stem candidate (ViennaRNA 1.2189% existing calculation); sequence constraints and residual structural confounding remain"),
        dict(claim="Complete separation of S2 from native at seed 186001 (or of any comparison by cross-pair count alone).",
             status="PROHIBITED", basis="native-referenced DiD S2 186001: 535/625 >0, 12 tie, 78 <0; cross pairs 20/25 at seed 186003 (S2, both proteins)"),
        dict(claim="25 independent observations from the 25 cross pairs.",
             status="PROHIBITED", basis="the 25 cross pairs reuse 5 + 5 = 10 models (5 diffusion samples from one seed per job; pseudo-replicates)"),
        dict(claim="S2/S3 prove sequence non-specificity or absence of binding, affinity, motif recognition or cleavage.",
             status="PROHIBITED", basis="S2/S3 are controls for the necessity of the full AUACGUU motif only; AF3 interface confidence is not binding or affinity; no wet-lab data"),
        dict(claim="Inferential statistics (significance tests, paired tests, interval estimates).",
             status="PROHIBITED", basis="5 models per job are diffusion samples from one seed (pseudo-replicates); all ranges and LOO combinations are descriptive"),
        dict(claim="A claim that the seed-186003 results replicate sequence-specific recognition.",
             status="PROHIBITED", basis="the native-referenced contrasts are positive for every control (S2 +0.180/+0.090; S3 +0.400/+0.040), so no native preference is detected in either protein"),
    ]
    upper = ("Across two AF3 seeds, the relative ranking of the dinucleotide-matched RNA controls S2 and "
             "S3 reversed between A0A0E0RS31 and I1RW29. The corresponding median pair-ipTM interaction "
             "contrasts were +0.22 and +0.27, remaining positive in all 625 single-deletion combinations "
             "per seed. These findings support a reproducible protein-dependent difference in predicted "
             "interface confidence. Sequence constraints and residual structural confounding preclude "
             "attribution to a specific recognition motif or biological binding preference.")

    # ------------------------------------------------------------------ output block
    supp = dict(
        version=VERSION, date=DATE, update=UPDATE_TS,
        title="v1.5.0 supplement — 2×2×2 seed-186003 completion: S2/S3 control RNAs × "
              "{A0A0E0RS31, I1RW29} × seed 186003 (4 jobs × 5 models = 20 models; template-free)",
        status="v1.5.0 supplement — GitHub main v1.5.0 (commits 2371271 → 8699d4b); published "
               "record v1.0.0 (Release v1.0.0 id 500668240; Zenodo record 25713266; Version DOI "
               "10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) unchanged; no v1.5.0 "
               "Release or Zenodo record. Seed-186005 addendum (A0A0E0RS31 × {S2, S3}, 2 jobs × 5 = "
               "10 models; 95 unique models): median ipTM S2 0.320, S3 0.630, Δ(S3 − S2) +0.310; "
               "three-seed Δ +0.120/+0.220/+0.310; effective n = 3 seeds (exact two-sided sign test "
               "p=0.25); S3-only G·U wobble 3-bp stem candidate (U2–A11, A3–U10, U4–G9) uncontrolled; "
               "see results/v150_seed186005_summary.json. The v1.2.0 core 15-model, v1.3.0 25-model "
               "and v1.4.0 25-model numbers are unchanged.",
        design=dict(
            n_jobs=4, n_models=20, models_per_job=5,
            rna_controls=dict(native=RNA_NATIVE, S2=RNA_S2, S3=RNA_S3),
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
            core_2x2x2=dict(
                factors=dict(protein=["A0A0E0RS31", "I1RW29"], rna=["S2", "S3"],
                             seed=["186001", "186003"]),
                n_cells=8, models_per_cell=5, n_models=40,
                cells={f"{p}/{r}/{s}": dict(job=CORE_CELLS[(p, r, s)][0],
                                             source=CORE_CELLS[(p, r, s)][1],
                                             short=CORE_CELLS[(p, r, s)][2],
                                             iptm_median=med(J[CORE_CELLS[(p, r, s)][0]]["iptm"]),
                                             pae_min_summary_median=med(J[CORE_CELLS[(p, r, s)][0]]["paesum"]))
                       for p in ("A0A0E0RS31", "I1RW29") for r in ("S2", "S3")
                       for s in ("186001", "186003")}),
            model_inventory=model_inventory,
            note="4 AF3 jobs executed for 2026-12-30 (KST): seed 186003 with the dinucleotide-matched "
                 "control RNAs S2/S3 on both proteins. With the four v1.4.0 seed-186001 jobs this "
                 "closes the balanced 2×2×2 core (8 cells × 5 = 40 models). Total unique models: "
                 "65 existing + 20 new = 85 (17 jobs × 5)."),
        raw_archives=dict(zip_dir="attachments/2026-12-30/ (zip SHA-256 per job; unrelated #135 "
                                  "archives not touched)",
                          af3_root="tmp/af3_2026-12-30/ (unrelated #135 folders 5_135_native_135002 "
                                   "and 6_135_GCex_135002 not read or written)",
                          jobs=raw_archives),
        input_checks=input_checks,
        chain_verification=dict(n_models_verified=20, all_verified=True, by_job=chain_ver,
                                chain_order="submitted order [proteinChain, rnaSequence] → output "
                                            "label_asym_id A = protein (425/364 aa), B = 15-nt RNA; "
                                            "no chain rearrangement in any of the 20 models",
                                rearrangement={k: dict(rearranged=False) for k in ORDER}),
        template_free=dict(n_jobs=4, all_useStructureTemplate_false=all(
            v["useStructureTemplate"] is False for v in input_checks.values()),
            n_template_dirs=len(template_dirs), ma_template_rows_total=int(sum(ma_rows.values())),
            ma_template_rows_by_model=ma_rows),
        models=rows,
        job_summaries=job_summaries,
        pae_direction_note=dict(
            convention="primary PAE metric = chain_pair_pae_min protein→RNA (A→B) summary field "
                       "chain_pair_pae_min[0][1] (as in v1.2.0 core, v1.3.0 and v1.4.0); B→A summary "
                       "and full-data values are reported separately (never mixed)",
            a_to_b_summary_medians_by_job={k: round(float(np.median(job_summaries[k]["pae_min_summary_values"])), 2) for k in ORDER},
            b_to_a_summary_medians_by_job={k: round(float(np.median(ba_summary[k])), 2) for k in ORDER},
            b_to_a_full_data_medians_by_job={k: job_summaries[k]["medians"]["pae_min_B_to_A"] for k in ORDER}),
        effect_sizes=dict(
            note="Descriptive only: the 5 models per job are diffusion samples from one seed "
                 "(pseudo-replicates); AF3 m0-m4 are ranked models, not independent replicates. "
                 "No inferential statistics (no significance tests, no paired tests). Δ = control − native "
                 "(seed-matched); for PAE a negative Δ means the control is lower (better). "
                 "PAE Δ uses the repository convention protein→RNA (A→B) summary median; the *_BA_* "
                 "fields are RNA→protein (B→A) values for transparency. The 25 cross pairs reuse "
                 "5 + 5 = 10 models and are NOT 25 independent observations.",
            comparisons=comparisons,
            s3_minus_s2=s3_minus_s2,
            difference_in_differences=did_s3s2,
            native_referenced_did=native_did),
        seed_strengthening_check=seed_check,
        confounding_enumeration=confounding,
        clash_analysis_v150=clash,
        ranking_score_v150=ranking,
        claims_table=claims_table,
        upper_bound_conclusion_en=upper,
        interpretation=(
            "The seed-186003 completion reproduces the protein-dependent S3 vs S2 ranking reversal "
            "seen at seed 186001: the S3 − S2 median ipTM contrast is +0.120 (186001) and +0.220 "
            "(186003) in A0A0E0RS31, and −0.100 (186001) and −0.050 (186003) in I1RW29. The "
            "difference-in-differences of the S3 − S2 contrast is +0.220 (186001; 625 LOO +0.150 to "
            "+0.280, 625/625 positive; PAE DiD −2.45 Å, 625/625 negative) and +0.270 (186003; 625 LOO "
            "+0.250 to +0.350, 625/625 positive; PAE DiD −3.75 Å, 625/625 negative). The apparent "
            "strengthening of the interaction from +0.22 to +0.27 (+0.05) is rejected by the 5^8 = "
            "390,625 single-deletion combination check (range −0.030 to +0.200; 379,985 positive, "
            "2,560 tie, 8,080 negative). Every seed-matched S2/S3 control also exceeds the native RNA "
            "median ipTM in both proteins and seeds (Δ +0.040 to +0.400). S2/S3 conserve CGU (660/660; "
            "12/12) and create UCGU and UACC (all 3/3 motif-mismatch≥3 sequences), and S3 has an "
            "internal 3-bp stem candidate (ViennaRNA probability 1.2189% in free RNA, existing "
            "v1.4.0 calculation); sequence constraints and residual structural confounding preclude "
            "attribution to a specific recognition motif or biological binding preference. This is not "
            "proof of binding affinity, motif recognition or cleavage."),
        limitations=[
            "Single seed per job: 5 models per job are 5 diffusion samples from one seed (pseudo-replicates); AF3 m0-m4 are ranked models; no inferential statistics.",
            "The 25 cross pairs of a 5-vs-5 comparison reuse 10 models and are NOT 25 independent observations.",
            "The +0.05 change in the S3 − S2 DiD between seeds fails the 390,625-combination check (min −0.030, max +0.200; 8,080 negative, 2,560 tie) — no seed-strengthening claim.",
            "Native-referenced DiD for S2 at seed 186001 is not complete separation (535/625 >0, 12 tie, 78 <0); S2 cross pairs 20/25 at seed 186003.",
            "S2/S3 conserve CGU (660/660; 12/12 end-fixed) and create UCGU and UACC (3/3 motif-mismatch≥3 sequences); S3 carries an internal 3-bp stem candidate (U2–A11, A3–U10, U4–G9; ViennaRNA 1.2189%, existing v1.4.0 calculation). They test the necessity of the full AUACGUU motif only.",
            "ranking_score contains 0.8*ipTM, so ranking_score is not an independent confirmation of interface confidence.",
            "has_clash = 0.0 is a global-threshold flag: local protein-RNA heavy-atom overlaps < 2.0 Å occur in 18/20 new models (120 pairs; 38 < 1.5 Å; min 0.61 Å) and are reported in clash_analysis_v150.",
            "AF3 interface prediction confidence is not binding or affinity; no wet-lab data; not peer reviewed; the 1-nt variant (C8->G8) and a protein-only apo baseline were NOT executed.",
            "v1.5.0 is on GitHub main (commits 2371271 → 8699d4b); Release v1.0.0 and Zenodo DOI 10.5281/zenodo.25713266 are unchanged; seed-186005 addendum: 2 jobs × 5 = 10 further models (95 unique models) in results/v150_seed186005_summary.json."],
        qa_anchors_v150=dict(
            n_jobs=4, n_models=20, total_unique_models=85, core_2x2x2_models=40,
            ma_template_rows_total=int(sum(ma_rows.values())), n_template_dirs=len(template_dirs),
            has_clash_zero_models=sum(1 for r in rows if r["has_clash"] == 0.0),
            input_checks_ok=sum(1 for v in input_checks.values()
                                if v["packaged_input_identical"] and v["useStructureTemplate"] is False
                                and v["protein_equals_expected"] and v["rna_equals_expected"]
                                and not v["template_dir_present"]),
            iptm_medians_by_job={k: job_summaries[k]["medians"]["iptm"] for k in ORDER},
            pae_min_summary_medians_by_job={k: round(float(np.median(job_summaries[k]["pae_min_summary_values"])), 2) for k in ORDER},
            pae_min_full_data_medians_by_job={k: job_summaries[k]["medians"]["pae_min_A_to_B"] for k in ORDER},
            pae_min_BA_summary_medians_by_job={k: round(float(np.median(ba_summary[k])), 2) for k in ORDER},
            ranking_medians_by_job={k: job_summaries[k]["medians"]["ranking_score"] for k in ORDER},
            n_models_sub2_gt0=clash["n_models_sub2_pairs_gt0"],
            n_models_min_dist_lt2=clash["n_models_min_dist_lt2"],
            n_models_min_dist_lt1_5=clash["n_models_min_dist_lt1_5"],
            total_sub2_pairs=clash["total_sub2_pairs"],
            total_sub15_pairs=clash["total_sub15_pairs"],
            global_min_dist=clash["global_min_dist"],
            ranking_max_abs_residual=ranking["max_abs_residual"],
            ranking_top_model=ranking["top_model"],
            delta_iptm_by_comparison={f"{c['protein']}/{c['control']}/{c['seed']}": c["delta_iptm_median"]
                                      for c in comparisons},
            cross_pairs_control_gt_native={f"{c['protein']}/{c['control']}/{c['seed']}": c["n_control_gt_native"]
                                           for c in comparisons},
            delta_pae_min_summary_by_comparison={f"{c['protein']}/{c['control']}/{c['seed']}": c["delta_pae_min_summary"]
                                                 for c in comparisons},
            s3_minus_s2_by_protein_seed={k: v["delta_iptm_median"] for k, v in s3_minus_s2.items()},
            did_s3s2_iptm={"186001": a["iptm"]["did"], "186003": b["iptm"]["did"]},
            did_s3s2_loo={"186001": [a["iptm"]["leave_one_out"]["min"], a["iptm"]["leave_one_out"]["max"]],
                          "186003": [b["iptm"]["leave_one_out"]["min"], b["iptm"]["leave_one_out"]["max"]]},
            did_s3s2_positive={"186001": a["iptm"]["leave_one_out"]["n_positive"],
                               "186003": b["iptm"]["leave_one_out"]["n_positive"]},
            did_s3s2_pae_did={"186001": a["pae_min_summary"]["did"], "186003": b["pae_min_summary"]["did"]},
            did_s3s2_pae_negative={"186001": a["pae_min_summary"]["leave_one_out"]["n_negative"],
                                   "186003": b["pae_min_summary"]["leave_one_out"]["n_negative"]},
            native_referenced_did={k: dict(did=v["did"], **v["sign_counts_3dec"]) for k, v in native_did.items()},
            seed_strengthening=dict(observed_difference=observed_diff, min=seed_check["min"],
                                    max=seed_check["max"], **sc_seed),
            enumeration=dict(n_660=enum["n_dinuc_first_base_fixed"], n_12=enum["n_both_4nt_ends_fixed"],
                             n_3=enum["n_both_ends_and_AUACGUU_min_mismatch_ge_3"],
                             n_2=enum["n_both_ends_motif_mismatch_ge_3_and_exact_4_differences"],
                             n_660_preserve_CGU=enum["n_660_preserve_CGU"],
                             n_12_preserve_CGU=enum["n_12_preserve_CGU"],
                             all_3_create_UCGU=confounding["enumeration"]["all_3_motif3_create_UCGU"],
                             all_3_create_UACC=confounding["enumeration"]["all_3_motif3_create_UACC"],
                             selected_equals_S2_S3=enum["selected_equals_S2_S3"]),
            upper_bound_conclusion_en=upper))

    # ------------------------------------------------------------------ write dedicated files
    with open(os.path.join(RESULTS, "v150_2x2x2_summary.json"), "w", encoding="utf-8") as f:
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
    with open(os.path.join(RESULTS, "v150_models_20.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(k) for k in cols])

    with open(os.path.join(RESULTS, "v150_clashes_20.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "seed", "dist_A", "protein_res", "protein_aa",
                    "protein_atom", "protein_in_duf", "rna_res", "rna_base", "rna_atom",
                    "has_clash_flag"])
        for p in sorted(all_sub2, key=lambda x: (ORDER.index(x["condition"]), x["model"], x["dist"])):
            w.writerow([p["condition"], p["short"], p["model"], p["seed"], p["dist"],
                        p["protein_res"], p["protein_aa"], p["protein_atom"], int(p["in_duf"]),
                        p["rna_res"], p["rna_base"], p["rna_atom"], p["has_clash"]])

    with open(os.path.join(RESULTS, "v150_clashes_summary_20.csv"), "w", newline="", encoding="utf-8") as f:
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

    with open(os.path.join(RESULTS, "v150_contacts_per_nucleotide_20.csv"), "w", newline="",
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
    core["v15_2x2x2_supplement"] = supp
    core["version"] = VERSION
    core["date"] = DATE
    core["update"] = UPDATE_TS
    core["title"] = (
        "Claude Conjecture #186 independent computational audit — A0A0E0RS31 (DUF6590) x AU|ACGUU "
        "7-nt RNA, AF3 3 conditions x 5 models = 15 models (v1.2.0 core) + v1.3.0 2x2 factorial "
        "supplement (5 jobs x 5 models = 25 models) + v1.4.0 dinucleotide-matched S2/S3 controls "
        "supplement (5 jobs x 5 models = 25 models) + v1.5.0 2x2x2 seed-186003 completion "
        "(4 jobs x 5 models = 20 models) + seed-186005 addendum (2 jobs x 5 models = 10 models), "
        "all template-free; 95 unique models")
    core["status"] = (
        "v1.5.0 supplement — GitHub main v1.5.0 (commits 2371271 → 8699d4b); published record "
        "v1.0.0 (Release v1.0.0 id 500668240; Zenodo record 25713266; Version DOI "
        "10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) unchanged; no v1.5.0 "
        "Release or Zenodo record. v1.2.0 core 15-model, v1.3.0 25-model and v1.4.0 25-model "
        "numbers unchanged; 65 existing + 20 new = 85 unique models (v1.5.0 2×2×2 seed-186003); "
        "seed-186005 addendum: A0A0E0RS31 × {S2, S3}, 2 jobs × 5 = 10 further models (95 unique "
        "models in total), median ipTM S2 0.320 / S3 0.630, Δ(S3 − S2) +0.310, three-seed Δ "
        "+0.120/+0.220/+0.310, effective n = 3 seeds (exact two-sided sign test p=0.25), S3-only "
        "G·U wobble 3-bp stem candidate (U2–A11, A3–U10, U4–G9) uncontrolled; see "
        "results/v150_seed186005_summary.json.")
    with open(os.path.join(RESULTS, "summary_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(core, f, ensure_ascii=False, indent=1)
        f.write("\n")

    print(f"wrote results/v150_2x2x2_summary.json ({os.path.getsize(os.path.join(RESULTS, 'v150_2x2x2_summary.json'))} bytes)")
    print(f"wrote v150_models_20.csv (20 rows), v150_clashes_20.csv ({len(all_sub2)} pairs), "
          f"v150_clashes_summary_20.csv (20 rows), v150_contacts_per_nucleotide_20.csv (300 rows)")
    print("merged v15_2x2x2_supplement into results/summary_metrics.json")
    for key in ORDER:
        js = job_summaries[key]
        print(f"{key:16s} ipTM med {js['medians']['iptm']:.2f} ({js['iptm_values']}) | "
              f"PAE min(summary) med {round(float(np.median(js['pae_min_summary_values'])),2):.2f} | "
              f"PAE min(full) med {js['medians']['pae_min_A_to_B']:.1f} | B->A med {js['medians']['pae_min_B_to_A']:.1f} | "
              f"rank med {js['medians']['ranking_score']:.2f} | <2.0 total {js['sub2_pairs_total']} | min {js['ranges']['min_prot_rna_dist']}")
    print("clash v150:", clash["n_models_has_clash_0"], "/20 has_clash 0; models <2.0 A:",
          clash["n_models_min_dist_lt2"], "pairs:", clash["total_sub2_pairs"],
          "pairs <1.5 A:", clash["total_sub15_pairs"], "global min:", clash["global_min_dist"])
    for c in comparisons:
        print(f"  {c['protein']:10s} {c['control']:2s} seed {c['seed']} ΔipTM {c['delta_iptm_median']:+.3f} "
              f"gt {c['n_control_gt_native']}/25 LOO25 {c['leave_one_out_one_each']['min']:+.3f}..{c['leave_one_out_one_each']['max']:+.3f} "
              f"ΔPAE {c['delta_pae_min_summary']:+.2f}")
    print("S3-S2:", {k: v["delta_iptm_median"] for k, v in s3_minus_s2.items()})
    print("DiD S3-S2 ipTM:", a["iptm"]["did"], b["iptm"]["did"],
          "LOO:", a["iptm"]["leave_one_out"]["min"], a["iptm"]["leave_one_out"]["max"], "/",
          b["iptm"]["leave_one_out"]["min"], b["iptm"]["leave_one_out"]["max"])
    print("DiD S3-S2 PAE:", a["pae_min_summary"]["did"], b["pae_min_summary"]["did"])
    print("seed strengthening 390625:", seed_check["min"], seed_check["max"], sc_seed)
    print("enumeration:", confounding["enumeration"]["n_dinuc_first_base_fixed"],
          confounding["enumeration"]["n_both_4nt_ends_fixed"],
          confounding["enumeration"]["n_both_ends_and_AUACGUU_min_mismatch_ge_3"],
          confounding["enumeration"]["n_both_ends_motif_mismatch_ge_3_and_exact_4_differences"])


if __name__ == "__main__":
    main()
