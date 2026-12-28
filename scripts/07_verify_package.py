#!/usr/bin/env python3
# 업데이트: 2026-12-28 22:45 KST
"""07_verify_package.py — verify the #186 local preprint package (v1.2.0).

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
UPDATE_TS = os.environ.get("CONJ186_UPDATE_TS") or "2026-12-28 22:45 KST"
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
]

TEXT_FILES = [
    "MANUSCRIPT.md", "README.md", "NOTICE.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "terms_of_use.md", "inputs/README_inputs.md", "scripts/README.md", "scripts/07_verify_package.py",
    "scripts/01_analyze_15models.py", "scripts/02_make_fig1_design_and_sequence.py",
    "scripts/03_make_fig2_double_reversal.py", "scripts/04_make_fig3_clash_and_ranking_trap.py",
    "scripts/05_write_manuscript_md.py", "scripts/06_build_ko_pdf.py", "requirements.txt", ".gitignore",
    "docs/sequence_provenance_2026-12-28.md", "docs/prior_audit_scope_2026-12-28.md",
    "inputs/CONJ186_inputs_metadata.json", "inputs/EXECUTION_STATUS.json",
]
STAMP_REQUIRED = {
    "MANUSCRIPT.md", "README.md", "NOTICE.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "inputs/README_inputs.md", "scripts/README.md",
    "docs/sequence_provenance_2026-12-28.md", "docs/prior_audit_scope_2026-12-28.md",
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
        for name in ["fig1_design_and_sequence", "fig2_double_reversal_15models", "fig3_clash_and_ranking_trap"]:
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
        and D.get("version") == "1.2.0"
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
                        "0.002", "paralog 3위", "paralog 2위", "31–59", "66–116", "감사 범위 한계", "DUF6590 한정"]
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
    for name in ["fig1_design_and_sequence", "fig2_double_reversal_15models", "fig3_clash_and_ranking_trap"]:
        im = PILImage.open(os.path.join(PKG, "figures", name + ".png")).convert("RGB")
        target = im.tobytes()
        fig_embed[name] = any(w == im.width and h == im.height and b == target for w, h, b in embedded)
    embed_ok = all(fig_embed.values())
    pdf_ok = (10 <= pages <= 18 and stamp_pages == pages and not margin_bad and not glyph_missing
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
