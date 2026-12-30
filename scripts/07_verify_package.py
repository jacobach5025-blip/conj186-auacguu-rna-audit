#!/usr/bin/env python3
# 업데이트: 2026-12-30 20:20 KST
"""07_verify_package.py — verify the #186 local preprint package (v1.5.0).

Checks (no network, read-only except optional --out report / --write-manifest):
  * required files exist; 3 figures (PNG 300 dpi + PDF); 3 executed + 1 NOT EXECUTED input JSON
  * results/summary_metrics.json internal consistency (3 conditions x 5 = 15 models, template-free,
    chain verified 15/15, no chain rearrangement, has_clash 0 in 15/15 vs <2.0 A in 10/15 models,
    78 pairs <2.0 A, 27 pairs <1.5 A, min 0.76 A, ranking scores 0.72/0.69/0.60, comparisons 0/17/12
    with directional breakdown 14/2/1 and 12/12 subset, fraction_disordered 0.53 x9 + 0.54 x1,
    DUF-only 2.0-3.5 A sensitivity, CEF74056.1 9 exons / 1,278 nt / 6,119,917-6,121,664,
    provenance coordinates, design sequences etc.)
  * MANUSCRIPT_KO.pdf: pages (10-18), bytes, SHA-256, per-page update stamp, margin check,
    glyph coverage per embedded font (0 missing), forbidden string / secret scan, v1.2.0 key phrases,
    embedded figure images identical to the current regenerated PNGs
  * figure PDFs: no stale wording; regenerated fig2/fig3 wording present
  * text files: update stamp, forbidden degree/exaggeration strings (0 hits), secret patterns (0 hits)
  * results/sha256_manifest.txt: covers every package file except .git/ and the manifest itself;
    every hash matches
  * git (if repo present): clean working tree, branch main, no remote, commit count reported

Usage:
  python3 scripts/07_verify_package.py [--out /path/outside/repo.json] [--write-manifest]
Exit code 0 if all checks pass, 1 otherwise.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
UPDATE_TS = os.environ.get("CONJ186_UPDATE_TS") or "2026-12-30 20:20 KST"
STAMP = f"업데이트: {UPDATE_TS}"

# built from code points/concatenation so that the literal strings never occur in this package
FORBIDDEN = ["Pharm\u002eD\u002e", "\uc138\uacc4 \ucd5c\ucd08", "\ucd5c\ucd08", "world\u0027s first",
             "world\u2019s first", "\ubaa8\uc21c", "contra" + "diction", "binds" + " best"]

REQUIRED = [
    "MANUSCRIPT.md", "MANUSCRIPT_KO.pdf", "README.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "NOTICE.md", "terms_of_use.md", ".gitignore", "requirements.txt",
    "results/summary_metrics.json", "results/models_15.csv", "results/clashes_15.csv",
    "results/clashes_summary_15.csv", "results/contacts_per_nucleotide_15.csv",
    "results/sha256_manifest.txt",
    "data/conjecture_186_v1_page.json", "data/uniprot_A0A0E0RS31.json", "data/uniprot_I1RW29.json",
    "data/HG970332_down_6119400_6119920.fa", "data/HG970333_down_1565400_1566140.fa",
    "docs/sequence_provenance_2026-12-28.md", "docs/prior_audit_scope_2026-12-28.md",
    "inputs/README_inputs.md", "inputs/CONJ186_sequences.fasta", "inputs/CONJ186_inputs_metadata.json",
    "inputs/EXECUTION_STATUS.json",
    "inputs/af3_186_A0A0E0RS31_nativeRNA.json", "inputs/af3_186_A0A0E0RS31_shufRNA.json",
    "inputs/af3_186_I1RW29_nativeRNA.json",
    "inputs/not_executed/af3_186_A0A0E0RS31_1ntmutRNA.json",
    "scripts/01_analyze_15models.py", "scripts/02_make_fig1_design_and_sequence.py",
    "scripts/03_make_fig2_double_reversal.py", "scripts/04_make_fig3_clash_and_ranking_trap.py",
    "scripts/05_write_manuscript_md.py", "scripts/06_build_ko_pdf.py",
    "scripts/07_verify_package.py", "scripts/README.md",
    "figures/fig1_design_and_sequence.png", "figures/fig1_design_and_sequence.pdf",
    "figures/fig2_double_reversal_15models.png", "figures/fig2_double_reversal_15models.pdf",
    "figures/fig3_clash_and_ranking_trap.png", "figures/fig3_clash_and_ranking_trap.pdf",
    "figures/fig4_v130_2x2_25models.png", "figures/fig4_v130_2x2_25models.pdf",
    "CHANGELOG.md", "docs/v130_2x2_supplement_2026-12-29.md",
    "inputs/v130/CONJ186_A0A0E0RS31_nativeRNA_seed186003.json",
    "inputs/v130/CONJ186_A0A0E0RS31_shufRNA_seed186001.json",
    "inputs/v130/CONJ186_A0A0E0RS31_shufRNA_seed186003.json",
    "inputs/v130/CONJ186_I1RW29_nativeRNA_seed186001.json",
    "inputs/v130/CONJ186_I1RW29_shufRNA_seed186001.json",
    "inputs/v130/inputs_metadata_v130.json",
    "results/v130_2x2_summary.json", "results/v130_models_25.csv",
    "results/v130_clashes_25.csv", "results/v130_clashes_summary_25.csv",
    "results/v130_contacts_per_nucleotide_25.csv",
    "scripts/08_analyze_v130_2x2.py", "scripts/09_make_fig4_v130_2x2.py",
    "figures/fig5_v140_dinuc_controls.png", "figures/fig5_v140_dinuc_controls.pdf",
    "docs/v140_controls_supplement_2026-12-29.md",
    "inputs/v140/CONJ186_A0A0E0RS31_S2_seed186001.json",
    "inputs/v140/CONJ186_A0A0E0RS31_S3_seed186001.json",
    "inputs/v140/CONJ186_I1RW29_S2_seed186001.json",
    "inputs/v140/CONJ186_I1RW29_S3_seed186001.json",
    "inputs/v140/CONJ186_I1RW29_shufRNA_seed186003.json",
    "inputs/v140/inputs_metadata_v140.json",
    "results/v140_controls_summary.json", "results/v140_models_25.csv",
    "results/v140_clashes_25.csv", "results/v140_clashes_summary_25.csv",
    "results/v140_contacts_per_nucleotide_25.csv",
    "scripts/10_analyze_v140_controls.py", "scripts/11_make_fig5_v140_dinuc_controls.py",
    "figures/fig6_v150_2x2x2_reversal.png", "figures/fig6_v150_2x2x2_reversal.pdf",
    "docs/v150_2x2x2_supplement_2026-12-30.md",
    "inputs/v150/CONJ186_A0A0E0RS31_S2_seed186003.json",
    "inputs/v150/CONJ186_A0A0E0RS31_S3_seed186003.json",
    "inputs/v150/CONJ186_I1RW29_S2_seed186003.json",
    "inputs/v150/CONJ186_I1RW29_S3_seed186003.json",
    "inputs/v150/inputs_metadata_v150.json",
    "results/v150_2x2x2_summary.json", "results/v150_models_20.csv",
    "results/v150_clashes_20.csv", "results/v150_clashes_summary_20.csv",
    "results/v150_contacts_per_nucleotide_20.csv",
    "scripts/12_analyze_v150_2x2x2.py", "scripts/13_make_fig6_v150_2x2x2_reversal.py",
]

TEXT_FILES = [
    "MANUSCRIPT.md", "README.md", "NOTICE.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "CHANGELOG.md", "terms_of_use.md", "inputs/README_inputs.md", "scripts/README.md", "scripts/07_verify_package.py",
    "scripts/01_analyze_15models.py", "scripts/02_make_fig1_design_and_sequence.py",
    "scripts/03_make_fig2_double_reversal.py", "scripts/04_make_fig3_clash_and_ranking_trap.py",
    "scripts/05_write_manuscript_md.py", "scripts/06_build_ko_pdf.py",
    "scripts/08_analyze_v130_2x2.py", "scripts/09_make_fig4_v130_2x2.py", "requirements.txt", ".gitignore",
    "scripts/10_analyze_v140_controls.py", "scripts/11_make_fig5_v140_dinuc_controls.py",
    "docs/v140_controls_supplement_2026-12-29.md", "inputs/v140/inputs_metadata_v140.json",
    "scripts/12_analyze_v150_2x2x2.py", "scripts/13_make_fig6_v150_2x2x2_reversal.py",
    "docs/v150_2x2x2_supplement_2026-12-30.md", "inputs/v150/inputs_metadata_v150.json",
    "docs/sequence_provenance_2026-12-28.md", "docs/prior_audit_scope_2026-12-28.md",
    "docs/v130_2x2_supplement_2026-12-29.md",
    "inputs/CONJ186_inputs_metadata.json", "inputs/EXECUTION_STATUS.json",
    "inputs/v130/inputs_metadata_v130.json",
]
STAMP_REQUIRED = {
    "MANUSCRIPT.md", "README.md", "NOTICE.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "CHANGELOG.md", "inputs/README_inputs.md", "scripts/README.md",
    "docs/sequence_provenance_2026-12-28.md", "docs/prior_audit_scope_2026-12-28.md",
    "docs/v130_2x2_supplement_2026-12-29.md",
    "docs/v140_controls_supplement_2026-12-29.md",
    "docs/v150_2x2x2_supplement_2026-12-30.md",
}

SECRET_PATTERNS = {
    "github_token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b",
    "openai_sk": r"\bsk-[A-Za-z0-9]{20,}\b",
    "slack_token": r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b",
    "aws_key": r"\bAKIA[0-9A-Z]{16}\b",
    "zenodo_token": r"(?i)zenodo[_-]?token\s*[:=]\s*[A-Za-z0-9]{10,}",
    "phone_kr": r"(?:\+82[ -]?10[ -]?\d{3,4}[ -]?\d{4})|\b010[ -]?\d{4}[ -]?\d{4}\b",
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def package_files():
    """All regular files under PKG excluding .git/ and the manifest itself."""
    out = []
    for dp, dns, fns in os.walk(PKG):
        dns[:] = sorted(d for d in dns if d not in (".git", "__pycache__"))
        for fn in sorted(fns):
            if fn.endswith(".pyc"):
                continue
            rel = os.path.relpath(os.path.join(dp, fn), PKG).replace(os.sep, "/")
            if rel == "results/sha256_manifest.txt":
                continue
            out.append(rel)
    return sorted(out)


def discover_font_cmaps():
    """Cmap of Korean-capable fonts found in env/package/workspace/system locations (may be {})."""
    dirs = []
    env = os.environ.get("CONJ186_FONT_DIR")
    if env:
        dirs.append(env)
    dirs += [os.path.join(PKG, "fonts"), FONT_DIR,
             "/usr/share/fonts", "/usr/local/share/fonts",
             os.path.expanduser("~/.fonts"), os.path.expanduser("~/.local/share/fonts"),
             "/Library/Fonts", "/System/Library/Fonts", "/opt/homebrew/share/fonts"]
    files = []
    for d in dirs:
        if d and os.path.isdir(d):
            for ext in ("ttf", "otf", "TTF", "OTF"):
                files.extend(glob.glob(os.path.join(d, "**", "*." + ext), recursive=True))
    try:
        out = subprocess.run(["fc-list", ":lang=ko", "file"], capture_output=True, text=True,
                             timeout=10).stdout
        for line in out.splitlines():
            path = line.split(":", 1)[0].strip()
            if path and os.path.isfile(path):
                files.append(path)
    except Exception:
        pass
    cmaps = {}
    for f in sorted(set(files)):
        base = os.path.splitext(os.path.basename(f))[0]
        try:
            cm = set(TTFont(f).getBestCmap().keys())
        except Exception:
            continue
        cmaps[base] = cm
        low = base.lower()
        if ("kr" in low or "cjk" in low or "nanum" in low):
            if "sans" in low:
                for role in ("NotoSansKR-Regular", "NotoSansKR-Medium", "NotoSansKR-Bold"):
                    cmaps.setdefault(role, cm)
            if "serif" in low:
                for role in ("NotoSerifKR-Regular", "NotoSerifKR-SemiBold", "NotoSerifKR-Bold", "NotoSerifKR-Black"):
                    cmaps.setdefault(role, cm)
    return cmaps


def write_manifest():
    lines = []
    for rel in package_files():
        lines.append(f"{sha256(os.path.join(PKG, rel))}  {rel}")
    p = os.path.join(PKG, "results", "sha256_manifest.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return len(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None, help="optional path (outside the repo) to write the JSON report")
    ap.add_argument("--write-manifest", action="store_true", help="(re)write results/sha256_manifest.txt before checking")
    args = ap.parse_args()

    if args.write_manifest:
        n = write_manifest()
        print(f"wrote results/sha256_manifest.txt ({n} files)")

    report = {"package": PKG, "update": UPDATE_TS, "checks": {}, "ok": True}

    # ---------- required files
    missing = [p for p in REQUIRED if not os.path.isfile(os.path.join(PKG, p))]
    report["checks"]["required_files"] = {"n_required": len(REQUIRED), "missing": missing, "ok": not missing}
    if missing:
        report["ok"] = False

    # ---------- figures
    figs = {}
    try:
        from PIL import Image
        for name in ["fig1_design_and_sequence", "fig2_double_reversal_15models", "fig3_clash_and_ranking_trap",
                     "fig4_v130_2x2_25models", "fig5_v140_dinuc_controls",
                     "fig6_v150_2x2x2_reversal"]:
            p = os.path.join(PKG, "figures", name + ".png")
            im = Image.open(p)
            dpi = im.info.get("dpi", (0, 0))
            figs[name] = {"pixels": im.size, "dpi": [round(float(dpi[0]), 2), round(float(dpi[1]), 2)],
                          "bytes": os.path.getsize(p), "png_ok": im.format == "PNG" and round(float(dpi[0])) == 300,
                          "pdf_bytes": os.path.getsize(os.path.join(PKG, "figures", name + ".pdf"))}
        figs_ok = all(v["png_ok"] and v["pdf_bytes"] > 20000 for v in figs.values())
    except Exception as e:  # noqa
        figs_ok = False
        figs["error"] = repr(e)
    report["checks"]["figures"] = {"figures": figs, "ok": figs_ok}
    if not figs_ok:
        report["ok"] = False

    # ---------- summary_metrics.json
    D = json.load(open(os.path.join(PKG, "results", "summary_metrics.json")))
    models = D["models"]
    n_models = len(models)
    conds = sorted(set(m["condition"] for m in models))
    rm = D["ranges_means"]
    cmp_ = D["comparisons"]
    clash = D["clash_analysis"]
    rt = D["ranking_score_inversion"]
    prov = D["provenance"]
    des = D["dna_design"]
    design = D["af3_design"]
    chain_ok = (D["chain_verification"].get("n_models_verified") == 15
                and D["chain_verification"].get("all_verified") is True
                and not any(v.get("rearranged") for v in D["chain_verification"]["rearrangement"].values()))
    inputs_ok = (len(D["input_checks"]) == 3 and all(
        v.get("packaged_input_identical") and v.get("useStructureTemplate") is False
        and v.get("protein_equals_expected") and v.get("rna_equals_expected")
        and v.get("template_dir_present") is False
        for v in D["input_checks"].values()))
    ne = D["not_executed_input"]
    ne_ok = (ne.get("executed") is False and ne.get("rna") == "AUAUAUAGGUUCCUC" and ne.get("seed") == "186004")
    n_sep = {k: cmp_[k]["n_metrics_complete_separation"] for k in
             ("native_vs_shuf", "native_vs_paralog", "shuf_vs_paralog")}
    n_cmp = {k: cmp_[k]["n_metrics_compared"] for k in
             ("native_vs_shuf", "native_vs_paralog", "shuf_vs_paralog")}

    sep_dir = {k: cmp_[k].get("separation_direction", {}) for k in
               ("native_vs_shuf", "native_vs_paralog", "shuf_vs_paralog")}
    ss = rt.get("summary_stats_by_condition", {})
    duf_sens = D["contact_topology"].get("duf_2_0_3_5_sensitivity", {})
    fd_dist = rt.get("fraction_disordered_distribution", {})
    subset_check = D.get("separation_subset_check", {})

    def rng_is(cond, key, lo, hi, tol=0.011):
        r = rm[cond]["ranges"][key]
        return abs(r[0] - lo) <= tol and abs(r[1] - hi) <= tol

    def med_is(cond, key, val, tol=0.011):
        return abs(rm[cond]["medians"][key] - val) <= tol

    json_ok = (
        n_models == 15 and conds == ["native", "paralog", "shuf"]
        and design["all_useStructureTemplate_false"] is True
        and design["n_template_dirs"] == 0 and design["ma_template_rows_total"] == 0
        and all(m["ma_template_rows"] == 0 for m in models)
        and all(m["n_tokens"] in (440, 379) for m in models)
        and chain_ok and inputs_ok and ne_ok
        and all(m["has_clash"] == 0.0 for m in models)
        and clash["n_models_has_clash_0"] == 15
        and clash["n_models_min_dist_lt2"] == 10
        and clash["n_models_min_dist_lt1_5"] == 5
        and clash["total_sub2_pairs"] == 78 and clash["total_sub15_pairs"] == 27
        and clash["by_condition"]["native"]["sub2_pairs_total"] == 7
        and clash["by_condition"]["shuf"]["sub2_pairs_total"] == 16
        and clash["by_condition"]["paralog"]["sub2_pairs_total"] == 55
        and clash["by_condition"]["native"]["n_models_min_dist_lt2"] == 2
        and clash["by_condition"]["shuf"]["n_models_min_dist_lt2"] == 3
        and clash["by_condition"]["paralog"]["n_models_min_dist_lt2"] == 5
        and abs(clash["global_min_dist"] - 0.76) < 1e-9
        and rt["top_model"] == {"condition": "shuf", "model": 0, "ranking_score": 0.72}
        and rt["max_by_condition"] == {"native": 0.69, "shuf": 0.72, "paralog": 0.6}
        and rt["max_abs_residual"] <= 0.01
        and "paralog_interface_best" not in rt
        and fd_dist.get("A0A0E0RS31") == {"0.53": 9, "0.54": 1}
        and fd_dist.get("A0A0E0RS31_models_by_value", {}).get("0.54") == ["shuf_m3"]
        and fd_dist.get("I1RW29") == {"0.20": 1, "0.21": 1, "0.22": 1, "0.23": 2}
        and (ss.get("top", {}).get("shuf"), ss.get("top", {}).get("native"), ss.get("top", {}).get("paralog")) == (0.72, 0.69, 0.6)
        and (ss.get("median", {}).get("shuf"), ss.get("median", {}).get("paralog"), ss.get("median", {}).get("native")) == (0.67, 0.57, 0.54)
        and (ss.get("mean", {}).get("shuf"), ss.get("mean", {}).get("native"), ss.get("mean", {}).get("paralog")) == (0.638, 0.562, 0.56)
        and ss.get("mean_native_minus_paralog") == 0.002
        and n_cmp == {"native_vs_shuf": 29, "native_vs_paralog": 29, "shuf_vs_paralog": 29}
        and n_sep == {"native_vs_shuf": 0, "native_vs_paralog": 17, "shuf_vs_paralog": 12}
        and (sep_dir["native_vs_paralog"].get("b_better"), sep_dir["native_vs_paralog"].get("a_better"),
             sep_dir["native_vs_paralog"].get("nondirectional")) == (14, 2, 1)
        and sep_dir["native_vs_paralog"].get("a_better_metrics") == ["contacts_lt2_0", "plddt_duf_mean"]
        and sep_dir["native_vs_paralog"].get("nondirectional_metrics") == ["fraction_disordered"]
        and (sep_dir["shuf_vs_paralog"].get("b_better"), sep_dir["shuf_vs_paralog"].get("a_better"),
             sep_dir["shuf_vs_paralog"].get("nondirectional")) == (10, 1, 1)
        and sep_dir["native_vs_shuf"].get("b_better") == 0 and sep_dir["native_vs_shuf"].get("a_better") == 0
        and subset_check.get("shuf_vs_paralog_subset_of_native_vs_paralog") is True
        and len(subset_check.get("shared_metrics", [])) == 12
        and duf_sens.get("by_condition", {}).get("native", {}).get("range") == [31.0, 59.0]
        and duf_sens.get("by_condition", {}).get("native", {}).get("median") == 34.0
        and duf_sens.get("by_condition", {}).get("shuf", {}).get("range") == [0.0, 113.0]
        and duf_sens.get("by_condition", {}).get("shuf", {}).get("median") == 85.0
        and duf_sens.get("by_condition", {}).get("paralog", {}).get("range") == [66.0, 116.0]
        and duf_sens.get("by_condition", {}).get("paralog", {}).get("median") == 83.0
        and duf_sens.get("native_vs_paralog_separation_holds") is True
        and duf_sens.get("shuf_vs_paralog_median_flip", {}).get("flipped_vs_total_contacts") is True
        and duf_sens.get("models_excluding_any_sub2_pair") == {"native": 3, "shuf": 2, "paralog": 0}
        and D.get("version") == "1.5.0"
        and "DOI pending" not in D.get("status", "")
        and D["provenance"].get("cef74056_1_annotation", {}).get("n_cds_exons") == 9
        and D["provenance"].get("cef74056_1_annotation", {}).get("total_cds_nt") == 1278
        and D["provenance"].get("cef74056_1_annotation", {}).get("full_span_genomic") == "6,119,917-6,121,664"
        and rng_is("native", "iptm", 0.19, 0.42) and med_is("native", "iptm", 0.23)
        and rng_is("shuf", "iptm", 0.18, 0.45) and med_is("shuf", "iptm", 0.40)
        and rng_is("paralog", "iptm", 0.36, 0.48) and med_is("paralog", "iptm", 0.43)
        and rng_is("native", "pae_min_A_to_B", 8.6, 15.9) and med_is("native", "pae_min_A_to_B", 15.5)
        and rng_is("shuf", "pae_min_A_to_B", 9.0, 17.8) and med_is("shuf", "pae_min_A_to_B", 9.4)
        and rng_is("paralog", "pae_min_A_to_B", 5.6, 8.5) and med_is("paralog", "pae_min_A_to_B", 7.2)
        and rng_is("native", "pae_median_A_to_B", 29.1, 30.6)
        and rng_is("paralog", "pae_median_A_to_B", 18.3, 20.6)
        and rng_is("native", "contacts_lt3_5", 31.0, 87.0) and med_is("native", "contacts_lt3_5", 36.0)
        and rng_is("shuf", "contacts_lt3_5", 0.0, 126.0) and med_is("shuf", "contacts_lt3_5", 85.0)
        and rng_is("paralog", "contacts_lt3_5", 108.0, 201.0) and med_is("paralog", "contacts_lt3_5", 154.0)
        and round(rm["native"]["medians"]["plddt_rna_all"], 1) == 27.6
        and round(rm["shuf"]["medians"]["plddt_rna_all"], 1) == 34.4
        and round(rm["paralog"]["medians"]["plddt_rna_all"], 1) == 33.9
        and rm["native"]["n_iptm_ge_0_40"] == 1 and rm["shuf"]["n_iptm_ge_0_40"] == 3
        and rm["paralog"]["n_iptm_ge_0_40"] == 3
        and rm["native"]["n_contacts_lt3_5_ge100"] == 0 and rm["shuf"]["n_contacts_lt3_5_ge100"] == 1
        and rm["paralog"]["n_contacts_lt3_5_ge100"] == 5
        and prov["motif_genomic_minus_strand"] == "6,119,823-6,119,817"
        and prov["bases_between_stop_and_motif"] == 93
        and prov["motif_starts_at_nth_base_after_stop"] == 94
        and prov["hg970333_rc_ATACGTT_found"] is False and prov["hg970333_rc_ACGUU_found"] is False
        and des["native_rna"] == "AUAUAUACGUUCCUC" and des["shuf_rna"] == "CAUUCUAAUCUCAUG"
        and des["not_executed_1ntmut_rna"] == "AUAUAUAGGUUCCUC"
        and D["proteins"]["A0A0E0RS31"]["length"] == 425 and D["proteins"]["I1RW29"]["length"] == 364
        and D["pairwise_alignment"]["global_identity_fraction"] == 0.1615
    )
    report["checks"]["verification_json"] = {
        "n_models": n_models, "conditions": conds, "ma_template_rows_total": design["ma_template_rows_total"],
        "n_template_dirs": design["n_template_dirs"], "all_useStructureTemplate_false": design["all_useStructureTemplate_false"],
        "chain_verified": D["chain_verification"].get("n_models_verified"),
        "inputs_ok": bool(inputs_ok), "not_executed_ok": bool(ne_ok),
        "has_clash_zero_models": clash["n_models_has_clash_0"],
        "min_dist_lt2_models": clash["n_models_min_dist_lt2"], "min_dist_lt1_5_models": clash["n_models_min_dist_lt1_5"],
        "sub2_pairs_total": clash["total_sub2_pairs"], "sub15_pairs_total": clash["total_sub15_pairs"],
        "global_min_dist": clash["global_min_dist"], "ranking_max": rt["max_by_condition"],
        "ranking_top": rt["top_model"], "ranking_max_abs_residual": rt["max_abs_residual"],
        "comparisons_compared": n_cmp, "comparisons_separation": n_sep,
        "separation_direction": sep_dir, "subset_check": subset_check,
        "fraction_disordered_distribution": fd_dist,
        "ranking_summary_stats": ss,
        "duf_2_0_3_5_sensitivity": {k: {"range": duf_sens.get("by_condition", {}).get(k, {}).get("range"),
                                          "median": duf_sens.get("by_condition", {}).get(k, {}).get("median")}
                                      for k in ("native", "shuf", "paralog")},
        "models_excluding_any_sub2_pair": duf_sens.get("models_excluding_any_sub2_pair"),
        "cef74056_1": D["provenance"].get("cef74056_1_annotation"),
        "iptm_medians": {c: rm[c]["medians"]["iptm"] for c in ("native", "shuf", "paralog")},
        "pae_min_ranges": {c: rm[c]["ranges"]["pae_min_A_to_B"] for c in ("native", "shuf", "paralog")},
        "contact_ranges": {c: rm[c]["ranges"]["contacts_lt3_5"] for c in ("native", "shuf", "paralog")},
        "ok": bool(json_ok)}
    if not json_ok:
        report["ok"] = False

    # ---------- v1.3.0 supplement (25 models) consistency
    S = D.get("v13_2x2_supplement", {})
    qa13 = S.get("qa_anchors_v130", {})
    m13 = S.get("models", [])
    js13 = S.get("job_summaries", {})
    exp_jobs13 = ["a0a_native_186003", "a0a_shuf_186001", "a0a_shuf_186003", "i1_native_186001", "i1_shuf_186001"]
    by_job_iptm = {k: sorted(round(r["iptm"], 2) for r in m13 if r["condition"] == k) for k in exp_jobs13}
    by_job_pae = {k: sorted(round(r["pair_pae_min_AB_summary"], 2) for r in m13 if r["condition"] == k) for k in exp_jobs13}
    by_job_rank = {k: sorted(round(r["ranking_score"], 2) for r in m13 if r["condition"] == k) for k in exp_jobs13}
    exp_iptm13 = {"a0a_native_186003": [0.18, 0.22, 0.24, 0.24, 0.32],
                  "a0a_shuf_186001": [0.28, 0.40, 0.46, 0.48, 0.52],
                  "a0a_shuf_186003": [0.31, 0.34, 0.46, 0.53, 0.59],
                  "i1_native_186001": [0.30, 0.31, 0.40, 0.40, 0.44],
                  "i1_shuf_186001": [0.33, 0.42, 0.47, 0.53, 0.58]}
    exp_pae13 = {"a0a_native_186003": [11.26, 14.08, 14.15, 15.50, 19.24],
                 "a0a_shuf_186001": [7.79, 8.35, 9.18, 10.44, 11.08],
                 "a0a_shuf_186003": [7.00, 7.49, 9.12, 12.25, 12.69],
                 "i1_native_186001": [6.66, 7.02, 7.72, 9.25, 10.76],
                 "i1_shuf_186001": [4.28, 5.05, 5.10, 7.46, 12.00]}
    exp_rank13 = {"a0a_native_186003": [0.50, 0.53, 0.55, 0.55, 0.61],
                  "a0a_shuf_186001": [0.59, 0.66, 0.72, 0.74, 0.77],
                  "a0a_shuf_186003": [0.60, 0.61, 0.72, 0.77, 0.83],
                  "i1_native_186001": [0.46, 0.46, 0.55, 0.56, 0.58],
                  "i1_shuf_186001": [0.48, 0.55, 0.60, 0.65, 0.68]}
    med13 = {k: js13.get(k, {}).get("medians", {}) for k in exp_jobs13}
    v13_ok = (
        S.get("version") == "1.3.0" and qa13.get("n_jobs") == 5 and qa13.get("n_models") == 25
        and len(m13) == 25 and len(js13) == 5
        and S.get("design", {}).get("n_jobs") == 5 and S.get("design", {}).get("n_models") == 25
        and S.get("design", {}).get("order") == exp_jobs13
        and S.get("template_free", {}).get("all_useStructureTemplate_false") is True
        and S.get("template_free", {}).get("n_template_dirs") == 0
        and S.get("template_free", {}).get("ma_template_rows_total") == 0
        and S.get("chain_verification", {}).get("n_models_verified") == 25
        and S.get("chain_verification", {}).get("all_verified") is True
        and len(S.get("input_checks", {})) == 5
        and all(v.get("packaged_input_identical") and v.get("useStructureTemplate") is False
                and v.get("protein_equals_expected") and v.get("rna_equals_expected")
                and not v.get("template_dir_present") for v in S.get("input_checks", {}).values())
        and all(m["has_clash"] == 0.0 and m["ma_template_rows"] == 0 and m["n_tokens"] in (440, 379) for m in m13)
        and by_job_iptm == exp_iptm13 and by_job_pae == exp_pae13 and by_job_rank == exp_rank13
        and [round(med13[k]["iptm"], 2) for k in exp_jobs13] == [0.24, 0.46, 0.46, 0.40, 0.47]
        and [round(med13[k]["pae_min_A_to_B"], 1) for k in exp_jobs13] == [14.2, 9.2, 9.1, 7.7, 5.1]
        and [round(med13[k]["ranking_score"], 2) for k in exp_jobs13] == [0.55, 0.72, 0.72, 0.55, 0.60]
        and [round(qa13.get("pae_min_summary_medians_by_job", {}).get(k, 0), 2) for k in exp_jobs13] == [14.15, 9.18, 9.12, 7.72, 5.10]
        and S["clash_analysis_v130"]["n_models_has_clash_0"] == 25
        and S["clash_analysis_v130"]["n_models_min_dist_lt2"] == 23
        and S["clash_analysis_v130"]["total_sub2_pairs"] == 154
        and S["clash_analysis_v130"]["total_sub15_pairs"] == 49
        and abs(S["clash_analysis_v130"]["global_min_dist"] - 0.30) < 1e-9
        and S["clash_analysis_v130"]["by_job"]["i1_shuf_186001"]["sub2_pairs_total"] == 42
        and S["ranking_score_v130"]["max_abs_residual"] <= 0.01
        and S["ranking_score_v130"]["top_model"]["condition"] == "a0a_shuf_186003"
        and S["ranking_score_v130"]["top_model"]["model"] == 0
        and abs(S["ranking_score_v130"]["top_model"]["ranking_score"] - 0.83) < 1e-9
        and len(S["cross_pair_5x5"]["comparisons"]) == 4
        and [S["cross_pair_5x5"]["comparisons"][i]["n_shuf_gt_native"] for i in (0, 1, 2)] == [23, 24, 21]
        and [S["cross_pair_5x5"]["comparisons"][i]["delta_median"] for i in (0, 1, 2)] == [0.23, 0.22, 0.07]
        and S["cross_pair_5x5"]["comparisons"][3]["shuf_job"] is None
        and abs(S["seed_186001_interaction_did"]["did"] - 0.16) < 1e-9
        and S["seed_186001_interaction_did"]["leave_one_out"]["n_combinations"] == 625
        and abs(S["seed_186001_interaction_did"]["leave_one_out"]["min"] - 0.05) < 1e-9
        and abs(S["seed_186001_interaction_did"]["leave_one_out"]["max"] - 0.205) < 1e-9
        and S["seed_186001_interaction_did"]["leave_one_out"]["n_positive"] == 625
        and S["shuf_terminal_reverse_complement"]["shuf_has_terminal_3bp_wc_reverse_complement"] is True
        and S["shuf_terminal_reverse_complement"]["native_has_terminal_3bp_wc_reverse_complement"] is False
        and S["shuf_terminal_reverse_complement"]["n_with_terminal_3bp_wc_reverse_complement"] == 50400
        and S["shuf_terminal_reverse_complement"]["n_single_nt_composition_permutations"] == 3153150
        and abs(S["shuf_terminal_reverse_complement"]["percent"] - 1.6) < 1e-9
        and S["shuf_rna_sequence_descriptors"]["same_single_nt_composition"] is True
        and S["shuf_rna_sequence_descriptors"]["shuf_contains_motif"] is False
        and S["shuf_rna_sequence_descriptors"]["longest_AU_only_run_shuf"] == 4
        and S["shuf_rna_sequence_descriptors"]["longest_AU_only_run_native"] == 7
        and "시험한 단백질 및 RNA 조건에서" in S.get("recommended_wording", {}).get("ko", "")
        and "생물학적 특이 인식 자체를 기각하는 단계는 아니다" in S.get("recommended_wording", {}).get("ko", "")
    )
    report["checks"]["verification_json_v130"] = {
        "n_jobs": qa13.get("n_jobs"), "n_models": len(m13),
        "iptm_medians_by_job": qa13.get("iptm_medians_by_job"),
        "pae_min_summary_medians_by_job": qa13.get("pae_min_summary_medians_by_job"),
        "ranking_medians_by_job": qa13.get("ranking_medians_by_job"),
        "clash": {k: S.get("clash_analysis_v130", {}).get(k) for k in
                  ("n_models_has_clash_0", "n_models_min_dist_lt2", "total_sub2_pairs", "total_sub15_pairs", "global_min_dist")},
        "cross_pair_5x5": [{"protein": c["protein"], "seed": c["seed"], "delta": c["delta_median"],
                            "shuf_gt_native": c["n_shuf_gt_native"]}
                           for c in S.get("cross_pair_5x5", {}).get("comparisons", [])],
        "seed_186001_did": S.get("seed_186001_interaction_did", {}).get("did"),
        "did_loo_range": [S.get("seed_186001_interaction_did", {}).get("leave_one_out", {}).get("min"),
                          S.get("seed_186001_interaction_did", {}).get("leave_one_out", {}).get("max")],
        "did_loo_positive": S.get("seed_186001_interaction_did", {}).get("leave_one_out", {}).get("n_positive"),
        "shuf_terminal_rc_percent": S.get("shuf_terminal_reverse_complement", {}).get("percent"),
        "ranking_max_abs_residual": S.get("ranking_score_v130", {}).get("max_abs_residual"),
        "ok": bool(v13_ok)}
    if not v13_ok:
        report["ok"] = False

    # ---------- v1.4.0 supplement (25 models: S2/S3 controls + I1RW29 shufRNA 186003)
    S14 = D.get("v14_dinuc_controls_supplement", {})
    qa14 = S14.get("qa_anchors_v140", {})
    m14 = S14.get("models", [])
    js14 = S14.get("job_summaries", {})
    exp_jobs14 = ["a0a_s2_186001", "a0a_s3_186001", "i1_s2_186001", "i1_s3_186001", "i1_shuf_186003"]
    by_job_iptm14 = {k: sorted(round(r["iptm"], 2) for r in m14 if r["condition"] == k) for k in exp_jobs14}
    by_job_pae14 = {k: sorted(round(r["pair_pae_min_AB_summary"], 2) for r in m14 if r["condition"] == k) for k in exp_jobs14}
    by_job_rank14 = {k: sorted(round(r["ranking_score"], 2) for r in m14 if r["condition"] == k) for k in exp_jobs14}
    exp_iptm14 = {"a0a_s2_186001": [0.30, 0.39, 0.43, 0.44, 0.47],
                  "a0a_s3_186001": [0.50, 0.53, 0.55, 0.61, 0.67],
                  "i1_s2_186001": [0.40, 0.47, 0.54, 0.56, 0.57],
                  "i1_s3_186001": [0.43, 0.44, 0.44, 0.48, 0.49],
                  "i1_shuf_186003": [0.38, 0.39, 0.42, 0.44, 0.49]}
    exp_pae14 = {"a0a_s2_186001": [6.29, 6.51, 7.19, 7.43, 7.99],
                 "a0a_s3_186001": [3.50, 4.52, 5.15, 5.27, 5.36],
                 "i1_s2_186001": [4.80, 5.54, 5.68, 5.90, 7.02],
                 "i1_s3_186001": [5.27, 5.37, 6.09, 6.75, 6.92],
                 "i1_shuf_186003": [5.06, 5.75, 6.20, 6.64, 8.47]}
    exp_rank14 = {"a0a_s2_186001": [0.59, 0.67, 0.70, 0.71, 0.73],
                  "a0a_s3_186001": [0.75, 0.78, 0.79, 0.85, 0.89],
                  "i1_s2_186001": [0.54, 0.59, 0.66, 0.67, 0.68],
                  "i1_s3_186001": [0.55, 0.56, 0.57, 0.60, 0.63],
                  "i1_shuf_186003": [0.52, 0.53, 0.56, 0.57, 0.63]}
    med14 = {k: js14.get(k, {}).get("medians", {}) for k in exp_jobs14}
    es14 = S14.get("effect_sizes", {})
    comp14 = {f"{c['protein']}/{c['control']}/{c['seed']}": c for c in es14.get("comparisons", [])}
    did14 = es14.get("difference_in_differences", {})
    corr14 = S14.get("correction_i1rw29_native_seed186003", {})
    sv14 = S14.get("sequence_verification", {})
    enum14 = sv14.get("enumeration", {})
    rss14 = S14.get("rna_secondary_structure", {})
    cl14 = S14.get("clash_analysis_v140", {})
    rk14 = S14.get("ranking_score_v140", {})
    v14_ok = (
        S14.get("version") == "1.4.0" and qa14.get("n_jobs") == 5 and qa14.get("n_models") == 25
        and len(m14) == 25 and len(js14) == 5
        and S14.get("design", {}).get("n_jobs") == 5 and S14.get("design", {}).get("n_models") == 25
        and S14.get("design", {}).get("order") == exp_jobs14
        and S14.get("template_free", {}).get("all_useStructureTemplate_false") is True
        and S14.get("template_free", {}).get("n_template_dirs") == 0
        and S14.get("template_free", {}).get("ma_template_rows_total") == 0
        and S14.get("chain_verification", {}).get("n_models_verified") == 25
        and S14.get("chain_verification", {}).get("all_verified") is True
        and len(S14.get("input_checks", {})) == 5
        and all(v.get("packaged_input_identical") and v.get("useStructureTemplate") is False
                and v.get("protein_equals_expected") and v.get("rna_equals_expected")
                and not v.get("template_dir_present") for v in S14.get("input_checks", {}).values())
        and all(m["has_clash"] == 0.0 and m["ma_template_rows"] == 0 and m["n_tokens"] in (440, 379) for m in m14)
        and by_job_iptm14 == exp_iptm14 and by_job_pae14 == exp_pae14 and by_job_rank14 == exp_rank14
        and [round(med14[k]["iptm"], 2) for k in exp_jobs14] == [0.43, 0.55, 0.54, 0.44, 0.42]
        and [round(med14[k]["pae_min_A_to_B"], 1) for k in exp_jobs14] == [7.2, 5.2, 5.7, 6.1, 6.2]
        and [round(med14[k]["ranking_score"], 2) for k in exp_jobs14] == [0.70, 0.79, 0.66, 0.57, 0.56]
        and [round(qa14.get("pae_min_summary_medians_by_job", {}).get(k, 0), 2) for k in exp_jobs14] == [7.19, 5.15, 5.68, 6.09, 6.20]
        and cl14.get("n_models_has_clash_0") == 25 and cl14.get("n_models_min_dist_lt2") == 22
        and cl14.get("total_sub2_pairs") == 137 and cl14.get("total_sub15_pairs") == 41
        and abs(cl14.get("global_min_dist", 0) - 0.46) < 1e-9
        and cl14.get("by_job", {}).get("i1_shuf_186003", {}).get("sub2_pairs_total") == 45
        and rk14.get("max_abs_residual", 1) <= 0.01
        and rk14.get("top_model", {}).get("condition") == "a0a_s3_186001"
        and rk14.get("top_model", {}).get("model") == 0
        and abs(rk14.get("top_model", {}).get("ranking_score", 0) - 0.89) < 1e-9
        and len(comp14) == 8
        and comp14["A0A0E0RS31/shufRNA/186001"]["delta_iptm_median"] == 0.23
        and comp14["A0A0E0RS31/shufRNA/186003"]["delta_iptm_median"] == 0.22
        and comp14["A0A0E0RS31/S2/186001"]["delta_iptm_median"] == 0.20
        and comp14["A0A0E0RS31/S3/186001"]["delta_iptm_median"] == 0.32
        and comp14["I1RW29/shufRNA/186001"]["delta_iptm_median"] == 0.07
        and comp14["I1RW29/shufRNA/186003"]["delta_iptm_median"] == -0.01
        and comp14["I1RW29/S2/186001"]["delta_iptm_median"] == 0.14
        and comp14["I1RW29/S3/186001"]["delta_iptm_median"] == 0.04
        and [comp14[k]["n_control_gt_native"] for k in
             ("A0A0E0RS31/shufRNA/186001", "A0A0E0RS31/shufRNA/186003", "A0A0E0RS31/S2/186001", "A0A0E0RS31/S3/186001",
              "I1RW29/shufRNA/186001", "I1RW29/shufRNA/186003", "I1RW29/S2/186001", "I1RW29/S3/186001")] == [23, 24, 23, 25, 21, 14, 22, 22]
        and comp14["A0A0E0RS31/S3/186001"]["leave_one_out_one_each"]["min"] == 0.305
        and comp14["A0A0E0RS31/S3/186001"]["leave_one_out_one_each"]["max"] == 0.36
        and comp14["I1RW29/shufRNA/186003"]["leave_one_out_one_each"]["min"] == -0.04
        and comp14["I1RW29/shufRNA/186003"]["leave_one_out_one_each"]["max"] == 0.03
        and [comp14[k]["delta_pae_min_summary"] for k in
             ("A0A0E0RS31/shufRNA/186001", "A0A0E0RS31/shufRNA/186003", "A0A0E0RS31/S2/186001", "A0A0E0RS31/S3/186001",
              "I1RW29/shufRNA/186001", "I1RW29/shufRNA/186003", "I1RW29/S2/186001", "I1RW29/S3/186001")] == [-6.33, -5.03, -8.32, -10.36, -2.62, -1.02, -2.04, -1.63]
        and did14["shuf_186001"]["did"] == 0.16 and did14["shuf_186003"]["did"] == 0.23
        and did14["S2_186001"]["did"] == 0.06 and did14["S3_186001"]["did"] == 0.28
        and did14["shuf_186001"]["leave_one_out"]["min"] == 0.05 and did14["shuf_186001"]["leave_one_out"]["max"] == 0.205
        and did14["shuf_186001"]["leave_one_out"]["n_positive"] == 625
        and did14["shuf_186003"]["leave_one_out"]["n_positive"] == 625
        and did14["S2_186001"]["leave_one_out"]["n_positive"] == 535
        and did14["S3_186001"]["leave_one_out"]["n_positive"] == 625
        and corr14.get("native_iptm_median") == 0.43 and corr14.get("new_shuf_186003_iptm_median") == 0.42
        and corr14.get("delta_iptm_median") == -0.01 and corr14.get("delta_iptm_mean") == 0.004
        and corr14.get("native_iptm_values") == [0.48, 0.46, 0.43, 0.37, 0.36]
        and enum14.get("n_dinuc_first_base_fixed") == 660 and enum14.get("n_both_4nt_ends_fixed") == 12
        and enum14.get("n_both_ends_and_AUACGUU_min_mismatch_ge_3") == 3
        and enum14.get("n_both_ends_motif_mismatch_ge_3_and_exact_4_differences") == 2
        and enum14.get("selected_equals_S2_S3") is True and enum14.get("all_12_preserve_CGU") is True
        and enum14.get("all_660_preserve_CGU") is True
        and sv14.get("S2") == "AUAUAUCGUUACCUC" and sv14.get("S3") == "AUAUUAUCGUACCUC"
        and sv14["per_rna"]["S2"]["same_dinucleotide_counts_as_native"] is True
        and sv14["per_rna"]["S3"]["same_dinucleotide_counts_as_native"] is True
        and sv14["per_rna"]["S2"]["both_4nt_ends_preserved_as_native"] is True
        and sv14["per_rna"]["S3"]["both_4nt_ends_preserved_as_native"] is True
        and sv14["per_rna"]["S2"]["contains_AUACGUU"] is False and sv14["per_rna"]["S3"]["contains_AUACGUU"] is False
        and sv14["per_rna"]["S2"]["n_positions_differing_from_native"] == 4
        and sv14["per_rna"]["S3"]["n_positions_differing_from_native"] == 4
        and sv14["per_rna"]["S2"]["terminal_3bp_wc_reverse_complement_present"] is False
        and sv14["per_rna"]["S3"]["terminal_3bp_wc_reverse_complement_present"] is False
        and sv14["per_rna"]["S2"]["creates_UCGU"] and sv14["per_rna"]["S2"]["creates_UACC"]
        and sv14["per_rna"]["S3"]["creates_UCGU"] and sv14["per_rna"]["S3"]["creates_UACC"]
        and sv14["per_rna"]["S2"]["preserves_CGU"] and sv14["per_rna"]["S3"]["preserves_CGU"]
        and sv14["per_rna"]["S2"]["preserves_CGUU"] and not sv14["per_rna"]["S3"]["preserves_CGUU"]
        and len(sv14["s3_internal_3bp_stem"]["pairs"]) == 3
        and rss14["per_rna"]["native"]["mfe_kcal_mol"] == 0.0 and rss14["per_rna"]["shuf"]["mfe_kcal_mol"] == 0.0
        and rss14["per_rna"]["S2"]["mfe_kcal_mol"] == 0.0 and rss14["per_rna"]["S3"]["mfe_kcal_mol"] == 0.0
        and [rss14["per_rna"][c]["p_fully_unpaired_percent"] for c in ("native", "shuf", "S2", "S3")] == [99.01, 98.14, 96.61, 97.3]
        and abs(rss14["stem_shuf_terminal_3bp"]["probability_all_pairs_formed_percent"] - 0.6455) < 1e-9
        and abs(rss14["stem_s3_internal_3bp"]["probability_all_pairs_formed_percent"] - 1.2189) < 1e-9
        and rss14["local_vs_external_agreement"]["mfe_equal"] is True
        and rss14["local_vs_external_agreement"]["p_unpaired_max_abs_diff_pp"] < 0.005
        and "AUACGUU 전체" not in "" and "A0A0E0RS31에서 AUACGUU 함유 native RNA" in S14.get("recommended_wording", {}).get("ko", "")
        and "사실상 동률" in S14.get("recommended_wording", {}).get("ko", "")
    )
    report["checks"]["verification_json_v140"] = {
        "n_jobs": qa14.get("n_jobs"), "n_models": len(m14),
        "iptm_medians_by_job": qa14.get("iptm_medians_by_job"),
        "pae_min_summary_medians_by_job": qa14.get("pae_min_summary_medians_by_job"),
        "ranking_medians_by_job": qa14.get("ranking_medians_by_job"),
        "clash": {k: cl14.get(k) for k in ("n_models_has_clash_0", "n_models_min_dist_lt2", "total_sub2_pairs", "total_sub15_pairs", "global_min_dist")},
        "delta_iptm": qa14.get("delta_iptm_by_comparison"), "cross_pairs": qa14.get("cross_pairs_control_gt_native"),
        "did": qa14.get("did_by_control"), "did_loo_positive": qa14.get("did_loo_positive"),
        "correction_i1_native_186003": corr14.get("native_iptm_median"),
        "correction_i1_shuf_186003_delta": corr14.get("delta_iptm_median"),
        "vienna_p_unpaired": qa14.get("vienna_p_unpaired"),
        "vienna_stem_shuf": qa14.get("vienna_stem_shuf"), "vienna_stem_s3": qa14.get("vienna_stem_s3"),
        "enumeration": [enum14.get("n_dinuc_first_base_fixed"), enum14.get("n_both_4nt_ends_fixed"),
                        enum14.get("n_both_ends_and_AUACGUU_min_mismatch_ge_3"),
                        enum14.get("n_both_ends_motif_mismatch_ge_3_and_exact_4_differences")],
        "ok": bool(v14_ok)}
    if not v14_ok:
        report["ok"] = False

    # ---------- v1.5.0 supplement (20 new models: 2×2×2 seed-186003 completion)
    S15 = D.get("v15_2x2x2_supplement", {})
    qa15 = S15.get("qa_anchors_v150", {})
    m15 = S15.get("models", [])
    js15 = S15.get("job_summaries", {})
    exp_jobs15 = ["a0a_s2_186003", "a0a_s3_186003", "i1_s2_186003", "i1_s3_186003"]
    by_job_iptm15 = {k: sorted(round(r["iptm"], 2) for r in m15 if r["condition"] == k) for k in exp_jobs15}
    by_job_pae15 = {k: sorted(round(r["pair_pae_min_AB_summary"], 2) for r in m15 if r["condition"] == k) for k in exp_jobs15}
    by_job_rank15 = {k: sorted(round(r["ranking_score"], 2) for r in m15 if r["condition"] == k) for k in exp_jobs15}
    exp_iptm15 = {"a0a_s2_186003": [0.22, 0.31, 0.42, 0.42, 0.46],
                  "a0a_s3_186003": [0.60, 0.64, 0.64, 0.65, 0.67],
                  "i1_s2_186003": [0.31, 0.52, 0.52, 0.52, 0.55],
                  "i1_s3_186003": [0.39, 0.43, 0.47, 0.51, 0.51]}
    exp_pae15 = {"a0a_s2_186003": [6.47, 6.92, 7.08, 8.49, 11.88],
                 "a0a_s3_186003": [3.64, 3.66, 3.91, 4.22, 4.42],
                 "i1_s2_186003": [4.63, 5.18, 5.24, 5.81, 10.35],
                 "i1_s3_186003": [4.66, 5.23, 5.82, 6.43, 7.46]}
    exp_rank15 = {"a0a_s2_186003": [0.53, 0.60, 0.69, 0.69, 0.71],
                  "a0a_s3_186003": [0.84, 0.86, 0.87, 0.88, 0.89],
                  "i1_s2_186003": [0.49, 0.64, 0.64, 0.64, 0.66],
                  "i1_s3_186003": [0.54, 0.56, 0.58, 0.63, 0.64]}
    med15 = {k: js15.get(k, {}).get("medians", {}) for k in exp_jobs15}
    es15 = S15.get("effect_sizes", {})
    comp15 = {f"{c['protein']}/{c['control']}/{c['seed']}": c for c in es15.get("comparisons", [])}
    s3s2_15 = es15.get("s3_minus_s2", {})
    did15 = es15.get("difference_in_differences", {})
    ndid15 = es15.get("native_referenced_did", {})
    seed15 = S15.get("seed_strengthening_check", {})
    conf15 = S15.get("confounding_enumeration", {})
    enum15 = conf15.get("enumeration", {})
    cl15 = S15.get("clash_analysis_v150", {})
    rk15 = S15.get("ranking_score_v150", {})
    raw15 = S15.get("raw_archives", {}).get("jobs", {})
    inv15 = S15.get("design", {}).get("model_inventory", {})
    claims15 = S15.get("claims_table", [])
    comp15_keys = ["A0A0E0RS31/S2/186001", "A0A0E0RS31/S3/186001", "I1RW29/S2/186001", "I1RW29/S3/186001",
                   "A0A0E0RS31/S2/186003", "A0A0E0RS31/S3/186003", "I1RW29/S2/186003", "I1RW29/S3/186003"]
    upper15 = S15.get("upper_bound_conclusion_en", "")
    v15_ok = (
        S15.get("version") == "1.5.0" and qa15.get("n_jobs") == 4 and qa15.get("n_models") == 20
        and qa15.get("total_unique_models") == 85 and qa15.get("core_2x2x2_models") == 40
        and inv15.get("total_unique_models") == 85 and inv15.get("existing_models") == 65
        and inv15.get("new_models") == 20 and inv15.get("n_jobs_total") == 17
        and len(m15) == 20 and len(js15) == 4
        and S15.get("design", {}).get("n_jobs") == 4 and S15.get("design", {}).get("n_models") == 20
        and S15.get("design", {}).get("order") == exp_jobs15
        and S15.get("template_free", {}).get("all_useStructureTemplate_false") is True
        and S15.get("template_free", {}).get("n_template_dirs") == 0
        and S15.get("template_free", {}).get("ma_template_rows_total") == 0
        and S15.get("chain_verification", {}).get("n_models_verified") == 20
        and S15.get("chain_verification", {}).get("all_verified") is True
        and len(S15.get("input_checks", {})) == 4
        and all(v.get("packaged_input_identical") and v.get("useStructureTemplate") is False
                and v.get("protein_equals_expected") and v.get("rna_equals_expected")
                and not v.get("template_dir_present") for v in S15.get("input_checks", {}).values())
        and all(m["has_clash"] == 0.0 and m["ma_template_rows"] == 0 and m["n_tokens"] in (440, 379) for m in m15)
        and by_job_iptm15 == exp_iptm15 and by_job_pae15 == exp_pae15 and by_job_rank15 == exp_rank15
        and [round(med15[k]["iptm"], 2) for k in exp_jobs15] == [0.42, 0.64, 0.52, 0.47]
        and [round(med15[k]["pae_min_A_to_B"], 1) for k in exp_jobs15] == [7.1, 3.9, 5.2, 5.8]
        and [round(med15[k]["ranking_score"], 2) for k in exp_jobs15] == [0.69, 0.87, 0.64, 0.58]
        and [round(qa15.get("pae_min_summary_medians_by_job", {}).get(k, 0), 2) for k in exp_jobs15] == [7.08, 3.91, 5.24, 5.82]
        and [round(qa15.get("pae_min_BA_summary_medians_by_job", {}).get(k, 0), 2) for k in exp_jobs15] == [8.68, 4.57, 5.39, 6.18]
        and cl15.get("n_models_has_clash_0") == 20 and cl15.get("n_models_min_dist_lt2") == 18
        and cl15.get("n_models_min_dist_lt1_5") == 14
        and cl15.get("total_sub2_pairs") == 120 and cl15.get("total_sub15_pairs") == 38
        and abs(cl15.get("global_min_dist", 0) - 0.61) < 1e-9
        and [cl15.get("by_job", {}).get(k, {}).get("sub2_pairs_total") for k in exp_jobs15] == [39, 18, 14, 49]
        and rk15.get("max_abs_residual", 1) <= 0.01
        and rk15.get("top_model", {}).get("condition") == "a0a_s3_186003"
        and rk15.get("top_model", {}).get("model") == 0
        and abs(rk15.get("top_model", {}).get("ranking_score", 0) - 0.89) < 1e-9
        and len(comp15) == 8
        and [comp15[k]["delta_iptm_median"] for k in comp15_keys] == [0.2, 0.32, 0.14, 0.04, 0.18, 0.4, 0.09, 0.04]
        and [comp15[k]["n_control_gt_native"] for k in comp15_keys] == [23, 25, 22, 22, 20, 25, 20, 18]
        and [comp15[k]["delta_pae_min_summary"] for k in comp15_keys] == [-8.32, -10.36, -2.04, -1.63, -7.07, -10.24, -1.98, -1.4]
        and [(comp15[k]["leave_one_out_one_each"]["min"], comp15[k]["leave_one_out_one_each"]["max"]) for k in comp15_keys]
            == [(0.175, 0.215), (0.305, 0.36), (0.105, 0.195), (0.04, 0.105),
                (0.125, 0.19), (0.4, 0.415), (0.075, 0.12), (0.005, 0.09)]
        and all(comp15[k]["leave_one_out_one_each"]["n_positive"] == 25 for k in comp15_keys)
        and [s3s2_15[k]["delta_iptm_median"] for k in
             ("A0A0E0RS31/186001", "A0A0E0RS31/186003", "I1RW29/186001", "I1RW29/186003")] == [0.12, 0.22, -0.1, -0.05]
        and did15["S3_minus_S2_186001"]["iptm"]["did"] == 0.22
        and did15["S3_minus_S2_186001"]["iptm"]["leave_one_out"]["min"] == 0.15
        and did15["S3_minus_S2_186001"]["iptm"]["leave_one_out"]["max"] == 0.28
        and did15["S3_minus_S2_186001"]["iptm"]["leave_one_out"]["n_positive"] == 625
        and did15["S3_minus_S2_186003"]["iptm"]["did"] == 0.27
        and did15["S3_minus_S2_186003"]["iptm"]["leave_one_out"]["min"] == 0.25
        and did15["S3_minus_S2_186003"]["iptm"]["leave_one_out"]["max"] == 0.35
        and did15["S3_minus_S2_186003"]["iptm"]["leave_one_out"]["n_positive"] == 625
        and did15["S3_minus_S2_186001"]["pae_min_summary"]["did"] == -2.45
        and did15["S3_minus_S2_186001"]["pae_min_summary"]["leave_one_out"]["n_negative"] == 625
        and did15["S3_minus_S2_186003"]["pae_min_summary"]["did"] == -3.75
        and did15["S3_minus_S2_186003"]["pae_min_summary"]["leave_one_out"]["n_negative"] == 625
        and seed15.get("n_combinations") == 390625
        and seed15.get("min") == -0.03 and seed15.get("max") == 0.2
        and seed15.get("sign_counts_3dec") == {"n_positive": 379985, "n_tie": 2560, "n_negative": 8080, "n_total": 390625}
        and seed15.get("observed_difference") == 0.05
        and "REJECTED" in seed15.get("verdict", "")
        and ndid15["S2_minus_native_186001"]["did"] == 0.06
        and ndid15["S2_minus_native_186001"]["sign_counts_3dec"] == {"n_positive": 535, "n_tie": 12, "n_negative": 78, "n_total": 625}
        and ndid15["S2_minus_native_186003"]["did"] == 0.09
        and ndid15["S2_minus_native_186003"]["sign_counts_3dec"]["n_positive"] == 625
        and ndid15["S3_minus_native_186001"]["did"] == 0.28
        and ndid15["S3_minus_native_186001"]["sign_counts_3dec"]["n_positive"] == 625
        and ndid15["S3_minus_native_186003"]["did"] == 0.36
        and ndid15["S3_minus_native_186003"]["sign_counts_3dec"]["n_positive"] == 625
        and enum15.get("n_dinuc_first_base_fixed") == 660 and enum15.get("n_both_4nt_ends_fixed") == 12
        and enum15.get("n_both_ends_and_AUACGUU_min_mismatch_ge_3") == 3
        and enum15.get("n_both_ends_motif_mismatch_ge_3_and_exact_4_differences") == 2
        and enum15.get("selected_equals_S2_S3") is True
        and enum15.get("n_660_preserve_CGU") == 660 and enum15.get("n_12_preserve_CGU") == 12
        and enum15.get("all_3_motif3_create_UCGU") is True and enum15.get("all_3_motif3_create_UACC") is True
        and conf15.get("s3_internal_3bp_stem_candidate", {}).get("pairs", []) and
            abs(conf15.get("vienna_s3_internal_3bp_probability_percent_existing_repo_calculation", 0) - 1.2189) < 1e-9
        and len(claims15) == 12
        and [c["status"] for c in claims15].count("ALLOWED") == 5
        and [c["status"] for c in claims15].count("PROHIBITED") == 7
        and upper15 == ("Across two AF3 seeds, the relative ranking of the dinucleotide-matched RNA controls S2 and "
                        "S3 reversed between A0A0E0RS31 and I1RW29. The corresponding median pair-ipTM interaction "
                        "contrasts were +0.22 and +0.27, remaining positive in all 625 single-deletion combinations "
                        "per seed. These findings support a reproducible protein-dependent difference in predicted "
                        "interface confidence. Sequence constraints and residual structural confounding preclude "
                        "attribution to a specific recognition motif or biological binding preference.")
        and len(raw15) == 4
        and all(raw15.get(k, {}).get("n_files") == 19 and raw15.get(k, {}).get("all_members_identical_to_zip") is True
                and raw15.get(k, {}).get("zip_sha256") for k in exp_jobs15)
        and "v1.5.0 supplement" in S15.get("status", "") and "GitHub main v1.5.0" in S15.get("status", "")
        and "8699d4b" in S15.get("status", "") and "2371271" in S15.get("status", "")
        and "186005" in S15.get("status", "") and "+0.310" in S15.get("status", "")
        and "NOT pushed" not in S15.get("status", "") and "LOCAL COMMIT" not in S15.get("status", "")
        and "8699d4b" in D.get("status", "") and "NOT pushed" not in D.get("status", "")
    )
    report["checks"]["verification_json_v150"] = {
        "n_jobs": qa15.get("n_jobs"), "n_models": len(m15),
        "total_unique_models": qa15.get("total_unique_models"), "core_2x2x2_models": qa15.get("core_2x2x2_models"),
        "iptm_medians_by_job": qa15.get("iptm_medians_by_job"),
        "pae_min_summary_medians_by_job": qa15.get("pae_min_summary_medians_by_job"),
        "ranking_medians_by_job": qa15.get("ranking_medians_by_job"),
        "clash": {k: cl15.get(k) for k in ("n_models_has_clash_0", "n_models_min_dist_lt2", "n_models_min_dist_lt1_5", "total_sub2_pairs", "total_sub15_pairs", "global_min_dist")},
        "delta_iptm": qa15.get("delta_iptm_by_comparison"), "cross_pairs": qa15.get("cross_pairs_control_gt_native"),
        "s3_minus_s2": qa15.get("s3_minus_s2_by_protein_seed"),
        "did_s3s2": qa15.get("did_s3s2_iptm"), "did_s3s2_loo": qa15.get("did_s3s2_loo"),
        "did_s3s2_pae": qa15.get("did_s3s2_pae_did"),
        "seed_strengthening": qa15.get("seed_strengthening"),
        "native_referenced_did": qa15.get("native_referenced_did"),
        "enumeration": [enum15.get("n_dinuc_first_base_fixed"), enum15.get("n_both_4nt_ends_fixed"),
                        enum15.get("n_both_ends_and_AUACGUU_min_mismatch_ge_3"),
                        enum15.get("n_both_ends_motif_mismatch_ge_3_and_exact_4_differences")],
        "ok": bool(v15_ok)}
    if not v15_ok:
        report["ok"] = False

    # ---------- v1.5.0 seed-186005 addendum (10 new models)
    S186 = json.load(open(os.path.join(PKG, "results", "v150_seed186005_summary.json"), encoding="utf-8"))
    qa186 = S186.get("qa_anchors", {})
    v186_ok = (
        S186.get("version") == "1.5.0 (seed 186005 addendum)"
        and qa186.get("n_jobs") == 2 and qa186.get("n_models") == 10
        and qa186.get("has_clash_zero_models") == 10 and qa186.get("template_dirs") == 0
        and qa186.get("ma_template_rows") == 0
        and qa186.get("iptm_medians") == {"a0a_s2_186005": 0.32, "a0a_s3_186005": 0.63}
        and qa186.get("iptm_ranges") == {"a0a_s2_186005": [0.27, 0.47], "a0a_s3_186005": [0.56, 0.74]}
        and qa186.get("pae_full_medians") == {"a0a_s2_186005": 8.2, "a0a_s3_186005": 3.8}
        and qa186.get("delta_S3_minus_S2") == {"186001": 0.12, "186003": 0.22, "186005": 0.31}
        and qa186.get("sign_test_p_two_sided") == 0.25
        and qa186.get("clash", {}).get("n_models_sub2") == 9
        and qa186.get("clash", {}).get("total_sub2") == 30
        and qa186.get("clash", {}).get("total_sub15") == 5
        and abs(qa186.get("clash", {}).get("global_min", 0) - 0.83) < 1e-9
        and "U2-A11" in qa186.get("stem_candidate", "") and "U4-G9" in qa186.get("stem_candidate", "")
        and "확립되지 않았다" in qa186.get("conclusion_ko", "")
        and "not established" in qa186.get("conclusion_en", "")
    )
    report["checks"]["verification_json_v150_186005"] = {
        "n_jobs": qa186.get("n_jobs"), "n_models": qa186.get("n_models"),
        "iptm_medians": qa186.get("iptm_medians"), "pae_full_medians": qa186.get("pae_full_medians"),
        "delta_S3_minus_S2": qa186.get("delta_S3_minus_S2"),
        "sign_test_p_two_sided": qa186.get("sign_test_p_two_sided"),
        "stem_candidate": qa186.get("stem_candidate"),
        "clash": qa186.get("clash"),
        "ok": bool(v186_ok)}
    if not v186_ok:
        report["ok"] = False

    # ---------- PDF
    import pymupdf
    pdf_path = os.path.join(PKG, "MANUSCRIPT_KO.pdf")
    doc = pymupdf.open(pdf_path)
    pages = doc.page_count
    W, H = doc[0].rect.width, doc[0].rect.height
    full_text = []
    stamp_pages = 0
    margin_bad = []
    glyph_missing = {}
    fonts_needed = discover_font_cmaps()
    for i, page in enumerate(doc):
        t = page.get_text()
        full_text.append(t)
        if STAMP in t:
            stamp_pages += 1
        for b in page.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x0 < 38 or x1 > W - 38 or y0 < 28 or y1 > H - 24:
                margin_bad.append({"page": i + 1, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)],
                                   "text": b[4][:40]})
        d = page.get_text("dict")
        for blk in d["blocks"]:
            for line in blk.get("lines", []):
                for span in line.get("spans", []):
                    fname = span["font"].split("+")[-1]
                    cm = fonts_needed.get(fname)
                    for ch in span["text"]:
                        if ch in "\n\r\t \u00a0":
                            continue
                        if ord(ch) == 0 or ch == "\ufffd" or (cm is not None and ord(ch) not in cm):
                            key = f"{fname}: U+{ord(ch):04X}"
                            glyph_missing[key] = glyph_missing.get(key, 0) + 1
    pdf_text = "\n".join(full_text)
    forbidden_hits = {s: pdf_text.count(s) for s in FORBIDDEN}
    korean_ok = ("초록" in pdf_text and "논의" in pdf_text and "부록" in pdf_text)
    required_phrases = ["12/12", "paralog 우세 14", "shufRNA m3", "6,121,664", "1,278", "2026-12-29 09:00",
                        "0.002", "paralog 3위", "paralog 2위", "31–59", "66–116", "감사 범위 한계", "DUF6590 한정",
                        "v1.3.0", "보충 S1", "2×2", "25모델", "+0.160", "625", "+0.050", "+0.205",
                        "23/25", "24/25", "21/25", "C1–G15", "A2–U14", "U3–A13", "50,400", "3,153,150",
                        "1.60%", "0.30 Å", "154쌍", "시험한 단백질 및 RNA 조건에서",
                        "생물학적 특이 인식 자체를 기각하는 단계는 아니다", "0.8·ipTM",
                        "보충 S2", "부록 E", "v1.4.0", "0.430", "−0.010", "AUAUAUCGUUACCUC", "AUAUUAUCGUACCUC",
                        "이염기 보존", "22/25", "137쌍", "99.01", "0.6455", "1.2189", "U2–A11", "부분 재현",
                        "0.6455%", "1.2189%", "GO", "잔여 편향", "A·D2", "I·Sh3", "E1", "S10",
                        "보충 S3", "부록 F", "v1.5.0", "390,625", "379,985", "8,080", "2,560", "−0.030", "+0.200",
                        "625/625", "660/660", "535/625", "8699d4b", "2371271", "85/85", "2×2×2", "+0.220",
                        "+0.270", "−2.45", "−3.75", "fig6_v150_2x2x2_reversal.png", "seed 186005 addendum",
                        "186005", "95 고유 모델", "0.320", "0.630", "+0.310", "p=0.25", "30쌍", "0.83",
                        "허용 vs 금지", "상한 결론", "F1"]
    phrase_hits = {s: pdf_text.count(s) for s in required_phrases}
    phrases_ok = all(v > 0 for v in phrase_hits.values())
    # embedded figure images must be byte-identical to the CURRENT regenerated PNGs
    from PIL import Image as PILImage
    embedded = []
    for page in doc:
        for img in page.get_images(full=True):
            pix = pymupdf.Pixmap(doc, img[0])
            embedded.append((pix.width, pix.height, bytes(pix.samples)))
    fig_embed = {}
    for name in ["fig1_design_and_sequence", "fig2_double_reversal_15models", "fig3_clash_and_ranking_trap",
                 "fig4_v130_2x2_25models", "fig5_v140_dinuc_controls", "fig6_v150_2x2x2_reversal"]:
        im = PILImage.open(os.path.join(PKG, "figures", name + ".png")).convert("RGB")
        target = im.tobytes()
        fig_embed[name] = any(w == im.width and h == im.height and b == target for w, h, b in embedded)
    embed_ok = all(fig_embed.values())
    pdf_ok = (20 <= pages <= 40 and stamp_pages == pages and not margin_bad and not glyph_missing
              and all(v == 0 for v in forbidden_hits.values()) and "\x00" not in pdf_text and korean_ok
              and phrases_ok and embed_ok)
    report["checks"]["pdf"] = {
        "path": os.path.relpath(pdf_path, PKG), "pages": pages, "bytes": os.path.getsize(pdf_path),
        "sha256": sha256(pdf_path), "update_stamp_pages": f"{stamp_pages}/{pages}",
        "stamp_string": STAMP, "margin_out_of_bounds_blocks": len(margin_bad), "margin_examples": margin_bad[:5],
        "glyph_missing": glyph_missing, "glyph_check_fonts_found": sorted(fonts_needed.keys()),
        "forbidden_hits": forbidden_hits, "nul_chars": pdf_text.count("\x00"),
        "korean_text_ok": bool(korean_ok), "required_phrase_hits": phrase_hits,
        "embedded_figures_match_current_png": fig_embed, "embedded_figures_ok": bool(embed_ok),
        "first_page_title_snippet": full_text[0][:180].replace("\n", " "), "ok": bool(pdf_ok)}
    if not pdf_ok:
        report["ok"] = False

    # ---------- figure PDFs: stale wording / v1.2.0 wording
    stale_fig_terms = ["binds" + " best", "contra" + "diction", "\ubaa8\uc21c", "all 10", "0.53 (all 10)"]
    figtext = {}
    try:
        for name, required in [
            ("fig2_double_reversal_15models", ["higher interface prediction confidence for paralog input"]),
            ("fig3_clash_and_ranking_trap", ["local overlaps below the global clash threshold", "0.53 (9/10)",
                                             "paralog 3rd", "paralog 2nd", "0.002"]),
            ("fig4_v130_2x2_25models", ["v1.3.0 supplement", "2×2 factorial", "25 models",
                                        "shufRNA > native in both proteins", "longest AU-only run 4 nt vs 7 nt native",
                                        "CAUUCUAAUCUCAUG", "local <2.0 Å overlaps present"]),
            ("fig5_v140_dinuc_controls", ["Figure 5", "v1.4.0 supplement", "dinucleotide-matched", "S2/S3",
                                          "ViennaRNA 2.8.0", "ΔipTM", "0.65%", "1.22%", "MFE = 0.00",
                                          "I1·Sh3 (shufRNA 186003) 0.42 → Δ −0.010 (tie)"]),
            ("fig6_v150_2x2x2_reversal", ["Figure 6", "v1.5.0 supplement", "2×2×2 seed-186003", "S3 − S2",
                                          "reversal", "390,625", "379,985", "8,080", "+0.220", "+0.270",
                                          "625/625 > 0", "625/625 < 0", "GitHub main v1.5.0", "8699d4b", "Self-falsification", "seed-strengthening claim rejected"]),
        ]:
            fd = pymupdf.open(os.path.join(PKG, "figures", name + ".pdf"))
            txt = "\n".join(pg.get_text() for pg in fd)
            stale = {s: txt.count(s) for s in stale_fig_terms}
            req = {s: (s in txt) for s in required}
            figtext[name] = {"text_len": len(txt), "stale_hits": stale, "required_present": req,
                             "ok": all(v == 0 for v in stale.values()) and all(req.values())}
        figtext_ok = all(v["ok"] for v in figtext.values())
    except Exception as e:  # noqa
        figtext_ok = False
        figtext["error"] = repr(e)
    report["checks"]["figures_text"] = {"figures": figtext, "ok": bool(figtext_ok)}
    if not figtext_ok:
        report["ok"] = False

    # ---------- supplement text must contain no inferential statistic
    md_txt = open(os.path.join(PKG, "MANUSCRIPT.md"), encoding="utf-8").read()
    _supp_idx = md_txt.find("## Supplement S1 (v1.3.0)")
    _supp_only = md_txt[_supp_idx:] if _supp_idx >= 0 else ""
    _bad_supp_terms = ["p-value", "p =", "1/252", "permutation p", "p <", "p >", "confidence interval ("]
    supp_infer = {s: _supp_only.count(s) for s in _bad_supp_terms}
    supp_text_ok = _supp_idx >= 0 and all(v == 0 for v in supp_infer.values())
    report["checks"]["supplement_no_inferential"] = {"section_found": _supp_idx >= 0,
                                                     "hits": supp_infer, "ok": bool(supp_text_ok)}
    if not supp_text_ok:
        report["ok"] = False

    # ---------- text files: stamp, forbidden, secrets
    text_report = {}
    all_text_for_secret = [pdf_text]
    for rel in TEXT_FILES:
        p = os.path.join(PKG, rel)
        if not os.path.isfile(p):
            continue
        t = open(p, errors="replace").read()
        if rel != "scripts/07_verify_package.py":
            all_text_for_secret.append(t)
        fh = {s: t.count(s) for s in FORBIDDEN}
        must_stamp = rel in STAMP_REQUIRED
        text_report[rel] = {"forbidden": fh, "has_stamp": STAMP in t, "stamp_required": must_stamp,
                            "forbidden_ok": all(v == 0 for v in fh.values()),
                            "stamp_ok": (STAMP in t) if must_stamp else True}
    text_ok = all(v["forbidden_ok"] and v["stamp_ok"] for v in text_report.values())
    report["checks"]["text_files"] = {"files": text_report, "ok": bool(text_ok)}
    if not text_ok:
        report["ok"] = False

    secret_hits = {}
    blob = "\n".join(all_text_for_secret)
    for name, pat in SECRET_PATTERNS.items():
        hits = re.findall(pat, blob)
        if hits:
            secret_hits[name] = len(hits)
    report["checks"]["secrets_scan"] = {"patterns": list(SECRET_PATTERNS), "hits": secret_hits, "ok": not secret_hits}
    if secret_hits:
        report["ok"] = False

    # ---------- sha256 manifest
    man_path = os.path.join(PKG, "results", "sha256_manifest.txt")
    man_ok = os.path.isfile(man_path)
    man_info = {"n_listed": 0, "n_files": 0, "missing_from_manifest": [], "hash_mismatch": [], "extra_in_manifest": []}
    if man_ok:
        listed = {}
        for line in open(man_path, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line:
                continue
            h, rel = line.split("  ", 1)
            listed[rel] = h
        actual = package_files()
        man_info["n_listed"] = len(listed)
        man_info["n_files"] = len(actual)
        man_info["missing_from_manifest"] = [r for r in actual if r not in listed]
        man_info["extra_in_manifest"] = [r for r in listed if r not in actual]
        mism = []
        for rel in actual:
            if rel in listed and sha256(os.path.join(PKG, rel)) != listed[rel]:
                mism.append(rel)
        man_info["hash_mismatch"] = mism
        man_ok = (not man_info["missing_from_manifest"] and not man_info["extra_in_manifest"] and not mism)
    report["checks"]["sha256_manifest"] = {**man_info, "ok": bool(man_ok)}
    if not man_ok:
        report["ok"] = False

    # ---------- git
    git_dir = os.path.join(PKG, ".git")
    git_report = {}
    if os.path.isdir(git_dir):
        def g(*a):
            return subprocess.run(["git", "-C", PKG, *a], capture_output=True, text=True).stdout.strip()
        commits = g("rev-list", "--count", "HEAD")
        sha = g("rev-parse", "HEAD")
        status = g("status", "--porcelain")
        tracked = g("ls-files").splitlines()
        remotes = g("remote")
        branch = g("rev-parse", "--abbrev-ref", "HEAD")
        git_report = {"repo": True, "n_commits": int(commits) if commits.isdigit() else commits, "HEAD": sha,
                      "status_clean": status == "", "tracked_files": len(tracked), "branch": branch,
                      "remotes": remotes.splitlines() if remotes else []}
        git_ok = (git_report["status_clean"] and isinstance(git_report["n_commits"], int)
                  and git_report["n_commits"] >= 1 and branch == "main" and not git_report["remotes"])
    else:
        git_report = {"repo": False, "note": "no .git yet (commit after verification)"}
        git_ok = True
    report["checks"]["git"] = {**git_report, "ok": bool(git_ok)}
    if not git_ok:
        report["ok"] = False

    # ---------- print summary
    print("=" * 78)
    print("PACKAGE VERIFICATION —", PKG)
    print("=" * 78)
    print(f"overall: {'PASS' if report['ok'] else 'FAIL'}")
    for k, v in report["checks"].items():
        print(f"  [{'ok' if v.get('ok') else 'FAIL'}] {k}")
    p = report["checks"]["pdf"]
    print(f"\nPDF: pages={p['pages']} bytes={p['bytes']} sha256={p['sha256']}")
    print(f"     stamp {p['update_stamp_pages']} | margin violations {p['margin_out_of_bounds_blocks']} | "
          f"glyph missing {len(p['glyph_missing'])} | forbidden {p['forbidden_hits']} | korean_ok {p['korean_text_ok']} | "
          f"phrases_ok {all(v > 0 for v in p['required_phrase_hits'].values())} | embedded_figs_ok {p['embedded_figures_ok']}")
    j = report["checks"]["verification_json"]
    print(f"JSON: models={j['n_models']} conditions={j['conditions']} ma_template={j['ma_template_rows_total']} "
          f"template_dirs={j['n_template_dirs']} chain_verified={j['chain_verified']} has_clash0={j['has_clash_zero_models']}/15 "
          f"min<2A={j['min_dist_lt2_models']}/15 min<1.5A={j['min_dist_lt1_5_models']}/15 sub2={j['sub2_pairs_total']} "
          f"sub1.5={j['sub15_pairs_total']} min={j['global_min_dist']} rankmax={j['ranking_max']}")
    print(f"      comparisons sep={j['comparisons_separation']} compared={j['comparisons_compared']} "
          f"ipTM medians={j['iptm_medians']}")
    print("TEXT:", {k: v["forbidden"] for k, v in text_report.items() if any(v["forbidden"].values())} or "forbidden 0 in all scanned text files")
    print("STAMPS missing:", [k for k, v in text_report.items() if v["stamp_required"] and not v["has_stamp"]] or "none")
    print("SECRETS:", secret_hits or "0 hits")
    print("MANIFEST:", f"{man_info['n_listed']} listed / {man_info['n_files']} files; mismatch={len(man_info['hash_mismatch'])} "
                      f"missing={len(man_info['missing_from_manifest'])} extra={len(man_info['extra_in_manifest'])}")
    print("GIT:", git_report)
    print(f"FILES HASHED: {len(package_files())}")

    if args.out:
        with open(args.out, "w") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
        print("wrote", args.out)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
