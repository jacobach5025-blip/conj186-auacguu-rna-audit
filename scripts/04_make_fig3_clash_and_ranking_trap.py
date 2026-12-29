#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:30 KST
"""04_make_fig3_clash_and_ranking_trap.py — Figure 3 for the #186 audit.

(A) has_clash = 0.0 (15/15 models) vs recomputed protein-RNA heavy-atom pairs <2.0 A
    (10/15 models: native 2/5, shufRNA 3/5, paralog 5/5; 78 pairs total; 27 <1.5 A; min 0.76 A
    at paralog m1 42PHE CD2 - nt4 U P) and the minimum heavy-atom distance per model.
(B) ranking_score per model (m0-m4) by condition: shufRNA m0 0.72 > native m0 0.69 >
    paralog m0 0.60, although the paralog has the best interface metrics (ipTM 0.48, PAE A->B min 5.6 A,
    154 contacts <3.5 A).
(C) ranking_score decomposition (m0): empirical identity ranking_score = 0.8*ipTM + 0.2*pTM +
    0.5*fraction_disordered reproduces all 15 summaries (max |residual| 0.007). The 0.53 vs 0.21
    fraction_disordered gap gives the 425-aa A0A0E0RS31 models a ~+0.16 ranking advantage that
    outweighs the paralog's better interface — the ranking trap.

Reads results/summary_metrics.json; writes figures/fig3_clash_and_ranking_trap.{png,pdf} at 300 dpi.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(os.path.join(RES, "summary_metrics.json")))
MODELS = D["models"]
CL = D["clash_analysis"]
RT = D["ranking_score_inversion"]
RM = D["ranges_means"]

CONDS = ["native", "shuf", "paralog"]
COL = {"native": "#1F5F8B", "shuf": "#C8A45C", "paralog": "#2B6654"}
SHORT = {"native": "N", "shuf": "S", "paralog": "P"}
LAB = {"native": "native", "shuf": "shufRNA", "paralog": "paralog"}
C_NAVY = "#1B2A41"
C_RED = "#8E4139"

fig = plt.figure(figsize=(13.6, 9.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.0], hspace=0.42, wspace=0.22,
                      left=0.06, right=0.955, top=0.885, bottom=0.085)

# =================================================================== (A) local overlaps below the global clash threshold
axA = fig.add_subplot(gs[0, :])
order = [r for cond in CONDS for r in MODELS if r["condition"] == cond]
xs = np.arange(len(order))
nsub2 = [r["contacts_lt2_0"] for r in order]
mind = [r["min_prot_rna_dist"] for r in order]
cols = [COL[r["condition"]] for r in order]
bars = axA.bar(xs, nsub2, color=cols, alpha=0.88, width=0.70,
               label="recomputed protein–RNA pairs < 2.0 Å (count)")
for x, r in zip(xs, order):
    v = r["contacts_lt2_0"]
    axA.text(x, v + 0.7, str(v), ha="center", va="bottom", fontsize=6.3,
             color=(C_RED if v > 0 else "#8A97A8"), fontweight="bold")
axA.set_ylabel("protein–RNA heavy-atom pairs < 2.0 Å (count)", fontsize=8.0)
axA.set_xticks(xs)
axA.set_xticklabels([f"{SHORT[r['condition']]} m{r['model']}" for r in order], fontsize=7.0)
axA.set_ylim(0, 42)
axA.set_xlabel("AF3 model  (N = native A0A0E0RS31 + AU|ACGUU RNA · S = A0A0E0RS31 + shufRNA · P = paralog I1RW29 + native RNA)",
               fontsize=7.6)
# condition separators
for bnd in (4.5, 9.5):
    axA.axvline(bnd, color="#CBD3DD", lw=0.9, ls=":")
axA.axhline(0, color=C_NAVY, lw=0.8)
axA.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axA.spines[s].set_visible(False)

axA2 = axA.twinx()
axA2.plot(xs, mind, "o-", color=C_RED, lw=1.4, ms=4.8, label="minimum heavy-atom distance (Å)")
axA2.axhline(2.0, color=C_RED, lw=0.9, ls="--", alpha=0.8)
axA2.set_ylabel("minimum protein–RNA heavy-atom distance (Å)", fontsize=7.8, color=C_RED)
axA2.set_ylim(0.0, 4.2)
axA2.text(14.4, 2.06, "2.0 Å", fontsize=5.9, color=C_RED, ha="right", va="bottom")
axA2.spines["top"].set_visible(False)

axA.set_title("A  has_clash = 0.0 in 15/15 models vs recomputed <2.0 Å protein–RNA overlaps in 10/15 models",
              loc="left", fontsize=9.2, fontweight="bold")
axA.text(0.008, 0.975,
         "has_clash = 0.0 in all 15/15 summaries  ·  overlaps <2.0 Å: 10/15 models (native 2/5, shufRNA 3/5, paralog 5/5)\n"
         "total 78 pairs (native 7 · shufRNA 16 · paralog 55)  ·  27 pairs <1.5 Å (paralog 25, shufRNA 2)\n"
         "minimum 0.76 Å = paralog m1 42PHE CD2 – nt4 U P  ·  native minimum 1.55 Å (m0 419HIS CD2 – nt15 C O3')",
         transform=axA.transAxes, fontsize=5.9, color="#33465C", va="top", ha="left",
         linespacing=1.3,
         bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))
h1, l1 = axA.get_legend_handles_labels()
h2, l2 = axA2.get_legend_handles_labels()
axA.legend(h1 + h2, l1 + l2, fontsize=5.9, frameon=False, loc="upper right", bbox_to_anchor=(0.997, 1.0))

# =================================================================== (B) ranking_score per model
axB = fig.add_subplot(gs[1, 0])
for cond, mk in [("native", "o"), ("shuf", "s"), ("paralog", "D")]:
    v = [r["ranking_score"] for r in MODELS if r["condition"] == cond]
    axB.plot(range(5), v, "-", marker=mk, ms=5.2, lw=1.5, color=COL[cond],
             label=f"{LAB[cond]} (max {max(v):.2f})")
axB.scatter([0], [RT["max_by_condition"]["shuf"]], s=170, facecolor="none", edgecolor=C_RED, lw=1.9, zorder=5)
axB.annotate("ranking top (m0): shufRNA 0.72\n> native 0.69\n> paralog 0.60 (lowest ranking_score\n   but highest interface confidence)",
             xy=(0.08, 0.72), xytext=(1.42, 0.735), fontsize=6.0, color=C_RED, fontweight="bold",
             linespacing=1.2, arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0))
axB.set_xticks(range(5))
axB.set_xticklabels([f"m{i}" for i in range(5)], fontsize=7.0)
axB.set_xlabel("model index within condition (one seed per condition)", fontsize=7.6)
axB.set_ylabel("AF3 ranking_score", fontsize=7.8)
axB.set_ylim(0.44, 0.90)
axB.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axB.spines[s].set_visible(False)
axB.set_title("B  ranking_score vs interface metrics — top-model, median and mean summaries differ",
              loc="left", fontsize=8.9, fontweight="bold")
axB.legend(fontsize=5.9, frameon=False, loc="lower right", bbox_to_anchor=(1.0, 0.0))
ss = RT["summary_stats_by_condition"]
axB.text(0.012, 0.975,
         f"top model:  shufRNA {ss['top']['shuf']:.2f} > native {ss['top']['native']:.2f} > paralog {ss['top']['paralog']:.2f}  (paralog 3rd)\n"
         f"median:     shufRNA {ss['median']['shuf']:.2f} > paralog {ss['median']['paralog']:.2f} > native {ss['median']['native']:.2f}  (paralog 2nd)\n"
         f"mean:       shufRNA {ss['mean']['shuf']:.3f} > native {ss['mean']['native']:.3f} ≈ paralog {ss['mean']['paralog']:.3f}  (diff {ss['mean_native_minus_paralog']:.3f})\n"
         "interface metrics at m0:  paralog ipTM 0.48, PAE min 5.6 Å, 154 contacts\n"
         "                          shufRNA ipTM 0.45, PAE min 9.0 Å,  95 contacts\n"
         "                          native  ipTM 0.42, PAE min 8.6 Å,  87 contacts",
         transform=axB.transAxes, fontsize=5.5, color="#33465C", va="top", ha="left", linespacing=1.25,
         bbox=dict(boxstyle="round,pad=0.28", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

# =================================================================== (C) decomposition
axC = fig.add_subplot(gs[1, 1])
m0 = {r["condition"]: r for r in MODELS if r["model"] == 0}
x = np.arange(3)
parts = [("0.8·ipTM", lambda r: 0.8 * r["iptm"], "#1F5F8B"),
         ("0.2·pTM", lambda r: 0.2 * r["ptm"], "#8FB0C8"),
         ("0.5·fraction_disordered", lambda r: 0.5 * r["fraction_disordered"], "#B05A3C")]
bottom = np.zeros(3)
for name, fn, c in parts:
    vals = np.array([fn(m0[cond]) for cond in CONDS])
    axC.bar(x, vals, bottom=bottom, color=c, width=0.58, edgecolor="white", lw=0.6, label=name)
    for i, v in enumerate(vals):
        if v > 0.04:
            axC.text(i, bottom[i] + v / 2, f"{v:.2f}", ha="center", va="center", fontsize=6.0,
                     color="white" if c != "#8FB0C8" else C_NAVY, fontweight="bold")
    bottom += vals
obs = [m0[cond]["ranking_score"] for cond in CONDS]
axC.scatter(x, obs, s=60, marker="_", color=C_NAVY, zorder=5, linewidths=3.0,
            label="observed ranking_score")
for i, (cond, o) in enumerate(zip(CONDS, obs)):
    axC.text(i, bottom[i] + 0.012, f"obs {o:.2f}\n(formula {bottom[i]:.3f})", ha="center", va="bottom",
             fontsize=5.8, color=C_NAVY)
axC.set_xticks(x)
axC.set_xticklabels([f"{LAB[c]}\nm0  ·  fd {m0[c]['fraction_disordered']:.2f}" for c in CONDS], fontsize=6.6)
axC.set_xlim(-0.55, 4.15)
axC.set_ylabel("ranking_score (m0 decomposition)", fontsize=7.8)
axC.set_ylim(0.0, 0.98)
axC.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axC.spines[s].set_visible(False)
axC.set_title("C  +0.5·fraction_disordered outweighs the paralog's higher interface metrics (m0)",
              loc="left", fontsize=8.9, fontweight="bold")
axC.legend(fontsize=5.4, frameon=True, framealpha=0.9, edgecolor="#CBD3DD", loc="upper left",
           ncol=2, bbox_to_anchor=(0.0, 1.0))
axC.text(2.52, 0.52,
         f"ranking_score =\n0.8·ipTM + 0.2·pTM\n+ 0.5·fraction_disordered\n\n"
         f"reproduces all 15 summaries\n(max |residual| = {RT['max_abs_residual']:.3f};\n2-decimal inputs)\n\n"
         f"fraction_disordered:\nA0A0E0RS31 0.53 (9/10), 0.54 (1: shuf m3)\nI1RW29 0.20–0.23\n\n"
         f"⇒ +0.15–0.17 ranking\nadvantage to 425-aa models",
         fontsize=5.5, color="#8A6A2C", va="center", ha="left", linespacing=1.3, fontweight="bold")

fig.suptitle("Claude Conjecture #186 — AF3 15-model audit: local overlaps below the global clash threshold (78 sub-2.0 Å pairs)\n"
             "and ranking_score–interface discordance driven by fraction_disordered (official formula)",
             fontsize=10.8, fontweight="bold", y=0.975, linespacing=1.25)
fig.text(0.5, 0.024,
         "All numbers recomputed from local AF3 outputs by scripts/01_analyze_15models.py → results/summary_metrics.json "
         "(clash_analysis, ranking_score_inversion); clash pairs: results/clashes_15.csv; per-model counts: results/models_15.csv. "
         "AF3 output is subject to the AlphaFold Server Output Terms of Use; no coordinates are redistributed.",
         ha="center", va="center", fontsize=5.8, color="#555555")

out = os.path.join(FIG, "fig3_clash_and_ranking_trap")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
