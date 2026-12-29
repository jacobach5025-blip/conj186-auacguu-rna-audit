#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:30 KST
"""03_make_fig2_double_reversal.py — Figure 2 for the #186 audit.

15 AF3 models (3 conditions x 5 models): the double reversal of the native-motif hypothesis.
  (A) ipTM per model (threshold line 0.40): native 0.19-0.42 (med 0.23, 1/5 >=0.40) vs
      shufRNA 0.18-0.45 (med 0.40, 3/5 >=0.40) vs paralog I1RW29 0.36-0.48 (med 0.43, 3/5 >=0.40)
  (B) PAE A->B minimum (A; lower = better): native 8.6-15.9 (med 15.5) vs
      shufRNA 9.0-17.8 (med 9.4) vs paralog 5.6-8.5 (med 7.2; 5-vs-5 complete separation vs native)
  (C) RNA all-atom pLDDT: native 23.5-34.1 (med 27.6) vs shufRNA 24.3-36.6 (med 34.4) vs
      paralog 27.1-38.2 (med 33.9)
  (D) protein-RNA heavy-atom contact pairs <3.5 A: native 31-87 (med 36) vs
      shufRNA 0-126 (med 85; 4/5 models 83-126) vs paralog 108-201 (med 154; 5/5 >=100)

Reads results/summary_metrics.json; writes figures/fig2_double_reversal_15models.{png,pdf} at 300 dpi.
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
MODELS = D["models"]
RM = D["ranges_means"]
CMP = D["comparisons"]

CONDS = ["native", "shuf", "paralog"]
COL = {"native": "#1F5F8B", "shuf": "#C8A45C", "paralog": "#2B6654"}
LAB = {"native": "native\nA0A0E0RS31 + AU|ACGUU RNA",
       "shuf": "shufRNA\nA0A0E0RS31 + shuffled RNA",
       "paralog": "paralog\nI1RW29 + native RNA"}
SHORT = {"native": "native", "shuf": "shufRNA", "paralog": "paralog"}


def vals(cond, key):
    return [r[key] for r in MODELS if r["condition"] == cond]


def rng(cond, key, fmt="{:.2f}"):
    r = RM[cond]["ranges"][key]
    return f"{fmt.format(r[0])}–{fmt.format(r[1])}"


def med(cond, key, fmt="{:.2f}"):
    return fmt.format(RM[cond]["medians"][key])


fig = plt.figure(figsize=(13.4, 8.8))
gs = fig.add_gridspec(2, 2, hspace=0.40, wspace=0.24, left=0.065, right=0.985, top=0.875, bottom=0.105)


def strip_panel(ax, key, title, ylabel, fmt="{:.2f}", ylim=None, thr=None, thr_label=None,
                note=None):
    for i, cond in enumerate(CONDS):
        v = vals(cond, key)
        xs = i + np.linspace(-0.13, 0.13, len(v))
        ax.scatter(xs, v, s=42, color=COL[cond], edgecolor="white", linewidth=0.7, zorder=4)
        m = float(np.median(v))
        ax.plot([i - 0.26, i + 0.26], [m, m], color=COL[cond], lw=2.0, zorder=3)
        ax.plot([i + 0.34, i + 0.34], [min(v), max(v)], color=COL[cond], lw=1.2, zorder=2)
        ax.plot([i + 0.30, i + 0.38], [min(v), min(v)], color=COL[cond], lw=1.2)
        ax.plot([i + 0.30, i + 0.38], [max(v), max(v)], color=COL[cond], lw=1.2)
        top = max(v)
        span = (ylim[1] - ylim[0]) if ylim else (max(v) - min(v) + 1e-9)
        ax.text(i + 0.40, (min(v) + max(v)) / 2, f"{rng(cond, key, fmt)}\nmed {med(cond, key, fmt)}",
                va="center", ha="left", fontsize=6.1, color=COL[cond], fontweight="bold",
                linespacing=1.1)
    ax.set_xticks(range(3))
    ax.set_xticklabels([LAB[c] for c in CONDS], fontsize=6.4)
    ax.set_ylabel(ylabel, fontsize=7.8)
    ax.set_title(title, loc="left", fontsize=8.8, fontweight="bold")
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlim(-0.5, 3.05)
    if ylim:
        ax.set_ylim(*ylim)
    if thr is not None:
        ax.axhline(thr, color="#8E4139", lw=0.9, ls="--", alpha=0.85)
        if thr_label:
            ax.text(2.98, thr + 0.012 * ((ylim[1] - ylim[0]) if ylim else 1), thr_label,
                    ha="right", va="bottom", fontsize=5.4, color="#8E4139")
    if note:
        ax.text(0.012, 0.975, note, transform=ax.transAxes, fontsize=5.7, color="#33465C", va="top",
                ha="left", linespacing=1.25,
                bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))


# ---------------- (A) ipTM
axA = fig.add_subplot(gs[0, 0])
strip_panel(axA, "iptm", "A  ipTM (interface predicted TM-score) — 15 models",
            "ipTM (chain-pair A–B)", fmt="{:.2f}", ylim=(0.05, 0.58), thr=0.40,
            thr_label="ipTM 0.40",
            note="models ≥ 0.40:  native 1/5   ·   shufRNA 3/5   ·   paralog 3/5\n"
                 "native vs shufRNA: no complete 5-vs-5 separation (ranges overlap; 7/25 cross pairs native > shuf)\n"
                 "native vs paralog: ipTM higher for paralog in 23/25 cross pairs")

# ---------------- (B) PAE A->B min
axB = fig.add_subplot(gs[0, 1])
strip_panel(axB, "pae_min_A_to_B", "B  Minimum PAE A→B (protein→RNA) — lower is better",
            "min PAE A→B (Å)", fmt="{:.1f}", ylim=(3.0, 20.5),
            note="paralog 5.6–8.5  vs  native 8.6–15.9  →  COMPLETE 5-vs-5 separation (25/25 pairs)\n"
                 "native vs shufRNA: ranges overlap (shuf m4 = 17.8); medians 15.5 vs 9.4 Å\n"
                 "shufRNA lower (better) in 16/25 cross pairs")

# ---------------- (C) RNA pLDDT
axC = fig.add_subplot(gs[1, 0])
strip_panel(axC, "plddt_rna_all", "C  RNA all-atom pLDDT (15 nt, all atoms)",
            "mean RNA pLDDT", fmt="{:.1f}", ylim=(18.0, 43.0),
            note="medians:  native 27.6  ·  shufRNA 34.4  ·  paralog 33.9\n"
                 "native vs shufRNA: 5/25 cross pairs native > shuf (no 5-vs-5 separation)\n"
                 "native vs paralog: 5/25 cross pairs native > paralog (20/25 paralog higher)")

# ---------------- (D) <3.5 A contacts
axD = fig.add_subplot(gs[1, 1])
strip_panel(axD, "contacts_lt3_5", "D  Protein–RNA heavy-atom contact pairs < 3.5 Å",
            "atom pairs < 3.5 Å", fmt="{:.0f}", ylim=(-6, 228),
            note="paralog 108–201 (5/5 ≥ 100)  vs  native 31–87  →  COMPLETE 5-vs-5 separation (25/25 pairs)\n"
                 "shufRNA 0–126 (4/5 models 83–126; m4 = 0 contacts)  vs  native 31–87: overlap\n"
                 "within repeat: contacts at motif nt 5–11:  native median 2  ·  paralog median 96  (of <3.5 Å pairs)")

fig.suptitle("Claude Conjecture #186 — AF3 3 conditions × 5 models = 15 models (all template-free): the double reversal\n"
             "native motif RNA does not outperform a composition-matched shuffle; higher interface prediction confidence for paralog input (single seed)",
             fontsize=10.6, fontweight="bold", y=0.975, linespacing=1.25)
fig.text(0.5, 0.030,
         "Each dot = one AF3 model (m0–m4); horizontal bar = median of 5 models; bracket = min–max range. One seed per "
         "condition (native 186001, shufRNA 186002, paralog 186003); 5 models are pseudo-replicates.\n"
         "Chain A = protein (425 aa A0A0E0RS31 / 364 aa I1RW29; verified from mmCIF CA sequence); B = 15-nt RNA "
         "(verified from mmCIF P sequence); _ma_template = 0 in 15/15; 440 / 379 tokens. "
         "Numbers: results/summary_metrics.json (scripts/01_analyze_15models.py).",
         ha="center", va="center", fontsize=5.8, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig2_double_reversal_15models")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
