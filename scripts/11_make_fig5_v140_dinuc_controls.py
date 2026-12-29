#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:30 KST
"""11_make_fig5_v140_dinuc_controls.py — Figure 5 for the #186 v1.4.0 supplement.

Dinucleotide-matched S2/S3 control RNAs and the I1RW29 x shufRNA seed-186003 replicate
(v1.4.0: 5 jobs x 5 models = 25 models; template-free; all has_clash = 0.0).

Panels:
  (A) ipTM per job (5 new v1.4.0 jobs + seed-matched references from the v1.2.0 core / v1.3.0)
  (B) ΔipTM (control − seed-matched native, job medians) for the 8 seed-matched comparisons,
      with 5x5 cross-pair counts (control > native of 25)
  (C) minimum PAE A→B (summary chain_pair_pae_min, protein→RNA; lower is better) per job
  (D) free-RNA secondary structure (ViennaRNA 2.8.0, 37 C): probability of the fully unpaired
      structure (%) for the four 15-nt RNAs; MFE 0.00 kcal/mol for all four; stem probabilities
      (shuf terminal 3 bp, S3 internal 3 bp) annotated.

Reads results/summary_metrics.json; writes figures/fig5_v140_dinuc_controls.{png,pdf} at 300 dpi.
Descriptive only — no p-values.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(os.path.join(RES, "summary_metrics.json")))
V13 = D["v13_2x2_supplement"]
V14 = D["v14_dinuc_controls_supplement"]
CORE = D["models"]


def core_vals(cond, key):
    return [m[key] for m in CORE if m["condition"] == cond]


def v13_vals(job, key):
    return [m[key] for m in V13["models"] if m["condition"] == job]


def v14_vals(job, key):
    return [m[key] for m in V14["models"] if m["condition"] == job]


# (label, color, iptm values, pae-summary values)
JOBS = [
    ("A0A·N1", "#1F5F8B", core_vals("native", "iptm"), core_vals("native", "pair_pae_min_AB_summary")),
    ("A0A·Sh1", "#C8A45C", v13_vals("a0a_shuf_186001", "iptm"), v13_vals("a0a_shuf_186001", "pair_pae_min_AB_summary")),
    ("A0A·S2", "#7A5AA6", v14_vals("a0a_s2_186001", "iptm"), v14_vals("a0a_s2_186001", "pair_pae_min_AB_summary")),
    ("A0A·S3", "#B05A3C", v14_vals("a0a_s3_186001", "iptm"), v14_vals("a0a_s3_186001", "pair_pae_min_AB_summary")),
    ("I1·N1", "#2B6654", v13_vals("i1_native_186001", "iptm"), v13_vals("i1_native_186001", "pair_pae_min_AB_summary")),
    ("I1·Sh1", "#A7863F", v13_vals("i1_shuf_186001", "iptm"), v13_vals("i1_shuf_186001", "pair_pae_min_AB_summary")),
    ("I1·S2", "#7A5AA6", v14_vals("i1_s2_186001", "iptm"), v14_vals("i1_s2_186001", "pair_pae_min_AB_summary")),
    ("I1·S3", "#B05A3C", v14_vals("i1_s3_186001", "iptm"), v14_vals("i1_s3_186001", "pair_pae_min_AB_summary")),
    ("I1·N3", "#2B6654", core_vals("paralog", "iptm"), core_vals("paralog", "pair_pae_min_AB_summary")),
    ("I1·Sh3", "#A7863F", v14_vals("i1_shuf_186003", "iptm"), v14_vals("i1_shuf_186003", "pair_pae_min_AB_summary")),
]

fig = plt.figure(figsize=(13.6, 9.2))
gs = fig.add_gridspec(2, 2, hspace=0.46, wspace=0.20, left=0.065, right=0.985, top=0.855, bottom=0.115)


def scatter_panel(ax, values_idx, title, ylabel, fmt, ylim, note, thr=None, thr_label=None, log=None):
    for i, job in enumerate(JOBS):
        v = job[2 + values_idx]
        ax.scatter(i + np.linspace(-0.17, 0.17, len(v)), v, s=34, color=job[1],
                   edgecolor="white", linewidth=0.6, zorder=4)
        m = float(np.median(v))
        ax.plot([i - 0.25, i + 0.25], [m, m], color=job[1], lw=1.9, zorder=3)
        ax.plot([i + 0.28, i + 0.28], [min(v), max(v)], color=job[1], lw=1.0, zorder=2)
        ax.plot([i + 0.25, i + 0.31], [min(v), min(v)], color=job[1], lw=1.0)
        ax.plot([i + 0.25, i + 0.31], [max(v), max(v)], color=job[1], lw=1.0)
        ax.text(i + 0.33, (min(v) + max(v)) / 2.0, f"{fmt.format(m)}", va="center", ha="left",
                fontsize=5.8, color=job[1], fontweight="bold")
    for sep in (3.5, 7.5):
        ax.axvline(sep, color="#CBD3DD", lw=0.8, zorder=0)
    ax.set_xticks(range(len(JOBS)))
    ax.set_xticklabels([j[0] for j in JOBS], fontsize=6.2, rotation=0)
    ax.tick_params(axis="x", length=2, pad=1.5)
    ax.set_ylabel(ylabel, fontsize=7.6)
    ax.set_title(title, loc="left", fontsize=8.6, fontweight="bold")
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlim(-0.5, len(JOBS) - 0.1)
    ax.set_ylim(*ylim)
    if thr is not None:
        ax.axhline(thr, color="#8E4139", lw=0.9, ls="--", alpha=0.85)
        if thr_label:
            ax.text(len(JOBS) - 0.35, thr + 0.012 * (ylim[1] - ylim[0]), thr_label, ha="right",
                    va="bottom", fontsize=5.3, color="#8E4139")
    if note:
        ax.text(0.012, 0.975, note, transform=ax.transAxes, fontsize=5.4, color="#33465C",
                va="top", ha="left", linespacing=1.22,
                bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))
    if log:
        ax.text(0.985, 0.03, log, transform=ax.transAxes, fontsize=5.0, color="#6B7A8C",
                va="bottom", ha="right")


# ---------------- (A) ipTM
axA = fig.add_subplot(gs[0, 0])
scatter_panel(
    axA, 0, "A  ipTM — v1.4.0 controls (S2, S3, I1·Sh3) + seed-matched references (50 models shown)",
    "ipTM (chain-pair A–B)", "{:.2f}", (0.05, 0.78),
    "medians:  A0A·N1 0.23 · Sh1 0.46 · S2 0.43 · S3 0.55 | I1·N1 0.40 · Sh1 0.47 · S2 0.54 · S3 0.44\n"
    "I1·N3 (native 186003) 0.43 vs I1·Sh3 (shufRNA 186003) 0.42 → Δ −0.010 (tie)\n"
    "controls > seed-matched native in A0A0E0RS31 for all four controls (Δ +0.20 to +0.32)",
    thr=0.40, thr_label="ipTM 0.40")

# ---------------- (B) ΔipTM bars
axB = fig.add_subplot(gs[0, 1])
comps = V14["effect_sizes"]["comparisons"]
order_b = [("A0A0E0RS31", "shufRNA", "186001"), ("A0A0E0RS31", "shufRNA", "186003"),
           ("A0A0E0RS31", "S2", "186001"), ("A0A0E0RS31", "S3", "186001"),
           ("I1RW29", "shufRNA", "186001"), ("I1RW29", "shufRNA", "186003"),
           ("I1RW29", "S2", "186001"), ("I1RW29", "S3", "186001")]
lookup = {(c["protein"], c["control"], c["seed"]): c for c in comps}
labels_b, deltas, gts, cols_b = [], [], [], []
for prot, ctrl, seed in order_b:
    c = lookup[(prot, ctrl, seed)]
    labels_b.append(f"{'A0A' if prot.startswith('A0A') else 'I1'}\n{ctrl}\n{seed[:3]}…")
    deltas.append(c["delta_iptm_median"])
    gts.append(c["n_control_gt_native"])
    cols_b.append("#1F5F8B" if prot.startswith("A0A") else "#2B6654")
x = np.arange(len(labels_b))
bars = axB.bar(x, deltas, width=0.62, color=cols_b, alpha=0.85, edgecolor="white")
axB.axhline(0, color="#54657A", lw=0.9)
for i, (d, g) in enumerate(zip(deltas, gts)):
    va = "bottom" if d >= 0 else "top"
    axB.text(i, d + (0.012 if d >= 0 else -0.012), f"{d:+.3f}\n{g}/25", ha="center", va=va,
             fontsize=5.8, color="#1F2937", linespacing=1.05)
axB.set_xticks(x)
axB.set_xticklabels(labels_b, fontsize=5.9)
axB.set_ylabel("ΔipTM = control − seed-matched native (job medians)", fontsize=7.4)
axB.set_title("B  ΔipTM vs seed-matched native (8 comparisons) · cross pairs control > native /25",
              loc="left", fontsize=8.6, fontweight="bold")
axB.set_ylim(-0.06, 0.42)
axB.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axB.spines[s].set_visible(False)
axB.text(0.012, 0.975,
         "Descriptive only: 5 models/job from one seed = pseudo-replicates; no p-values.\n"
         "DiD (A0A Δ − I1 Δ): shuf 186001 +0.160 · shuf 186003 +0.230 · S2 +0.060 · S3 +0.280\n"
         "I1 shuf 186003: native 0.430 vs shufRNA 0.420 — effectively a tie",
         transform=axB.transAxes, fontsize=5.4, color="#33465C", va="top", ha="left", linespacing=1.22,
         bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

# ---------------- (C) PAE A→B min
axC = fig.add_subplot(gs[1, 0])
scatter_panel(
    axC, 1, "C  Minimum PAE A→B (protein→RNA, summary chain_pair_pae_min; lower is better)",
    "min PAE A→B (Å)", "{:.1f}", (2.5, 22.0),
    "medians:  A0A·N1 15.5 · Sh1 9.18 · S2 7.19 · S3 5.15 | I1·N1 7.72 · Sh1 5.10 · S2 5.68 · S3 6.09\n"
    "I1·N3 7.22 vs I1·Sh3 6.20 → Δ −1.02 Å\n"
    "all controls lower (better) than the seed-matched native; ranges overlap")

# ---------------- (D) free-RNA secondary structure (ViennaRNA)
axD = fig.add_subplot(gs[1, 1])
ss = V14["rna_secondary_structure"]
codes = ["native", "shuf", "S2", "S3"]
p_unp = [ss["per_rna"][c]["p_fully_unpaired_percent"] for c in codes]
cols_d = ["#1F5F8B", "#C8A45C", "#7A5AA6", "#B05A3C"]
xd = np.arange(4)
axD.bar(xd, p_unp, width=0.55, color=cols_d, alpha=0.88, edgecolor="white")
for i, v in enumerate(p_unp):
    axD.text(i, v + 0.25, f"{v:.2f}%", ha="center", va="bottom", fontsize=6.2, color="#1F2937")
axD.set_xticks(xd)
axD.set_xticklabels(["native\nAUAUAUACGUUCCUC", "shufRNA\nCAUUCUAAUCUCAUG",
                     "S2\nAUAUAUCGUUACCUC", "S3\nAUAUUAUCGUACCUC"], fontsize=5.6)
axD.set_ylim(93.0, 101.0)
axD.set_ylabel("P(fully unpaired structure) %", fontsize=7.4)
axD.set_title("D  Free-RNA secondary structure (ViennaRNA 2.8.0, 37 C): P(unpaired) and stems",
              loc="left", fontsize=8.6, fontweight="bold")
axD.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axD.spines[s].set_visible(False)
axD.text(0.012, 0.975,
         "MFE = 0.00 kcal/mol for all four RNAs (fully unpaired MFE structure; 5'→3' 15 nt)\n"
         f"3-pair stem probability: shuf terminal 3 bp (1–15, 2–14, 3–13) {ss['stem_shuf_terminal_3bp']['probability_all_pairs_formed_percent']:.2f}%\n"
         f"S3 internal 3 bp (2–11, 3–10, 4–9; U4–G9 wobble) {ss['stem_s3_internal_3bp']['probability_all_pairs_formed_percent']:.2f}%\n"
         "Free RNA ≠ protein-bound state; protein-induced structure not excluded",
         transform=axD.transAxes, fontsize=5.4, color="#33465C", va="top", ha="left", linespacing=1.22,
         bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

fig.suptitle("Figure 5 — #186 v1.4.0 supplement: dinucleotide-matched S2/S3 control RNAs and the I1RW29 × shufRNA\n"
             "seed-186003 replicate (AF3 5 jobs × 5 models = 25 models, template-free; all has_clash = 0.0)",
             x=0.065, y=0.975, ha="left", fontsize=10.2, fontweight="bold", color="#1B2A41", linespacing=1.18)
fig.text(0.065, 0.915,
         "v1.4.0 local supplement (local-only commit, NOT pushed; GitHub main v1.3.0; Release v1.0.0 and DOI unchanged) · "
         "Updated: 2026-12-29 21:30 KST · data: results/summary_metrics.json → v14_dinuc_controls_supplement\n"
         "(+ v1.2.0 core, v13_2x2_supplement) · descriptive only — no inferential statistics",
         ha="left", fontsize=6.4, color="#54657A", linespacing=1.2)

out_png = os.path.join(FIG, "fig5_v140_dinuc_controls.png")
out_pdf = os.path.join(FIG, "fig5_v140_dinuc_controls.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
print("wrote", out_png, os.path.getsize(out_png), "bytes")
print("wrote", out_pdf, os.path.getsize(out_pdf), "bytes")
