#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:47 KST
"""09_make_fig4_v130_2x2.py — Figure 4 for the #186 v1.3.0 supplement (AF3 2x2 factorial, 25 models).

Five AF3 jobs x 5 models = 25 models (template-free; all has_clash = 0.0):
  A0A0E0RS31 x native  (seed 186003)
  A0A0E0RS31 x shufRNA (seeds 186001, 186003)
  I1RW29    x native  (seed 186001)
  I1RW29    x shufRNA (seed 186001)

Panels (same metrics as Figure 2):
  (A) ipTM (chain-pair A-B)
  (B) minimum PAE A->B (A; lower is better)
  (C) RNA all-atom pLDDT
  (D) protein-RNA heavy-atom contact pairs 2.0-3.5 A (below-2.0 A pairs excluded)*
*v1.3.0 has local <2.0 A overlaps in 23/25 models (154 pairs; 49 <1.5 A; min 0.30 A);
the 2.0-3.5 A count is the overlap-removed count. Open grey diamond = v1.2.0 same-cell
single-seed median (reference only).

Reads results/summary_metrics.json (v13_2x2_supplement + core v1.2.0); writes
figures/fig4_v130_2x2_25models.{png,pdf} at 300 dpi. Descriptive only — no p-values.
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
S = D["v13_2x2_supplement"]
MODELS = S["models"]
JS = S["job_summaries"]
CORE = D["ranges_means"]

ORDER = S["design"]["order"]
# x positions: A0A native (0); A0A shuf (1, 2); gap; I1 native (4); I1 shuf (5)
XS = {"a0a_native_186003": 0.0, "a0a_shuf_186001": 1.0, "a0a_shuf_186003": 2.0,
      "i1_native_186001": 4.0, "i1_shuf_186001": 5.0}
LAB = {
    "a0a_native_186003": "A0A0E0RS31\n+ native\n(seed 186003)",
    "a0a_shuf_186001": "A0A0E0RS31\n+ shufRNA\n(seed 186001)",
    "a0a_shuf_186003": "A0A0E0RS31\n+ shufRNA\n(seed 186003)",
    "i1_native_186001": "I1RW29\n+ native\n(seed 186001)",
    "i1_shuf_186001": "I1RW29\n+ shufRNA\n(seed 186001)",
}
COL = {"a0a_native_186003": "#1F5F8B", "a0a_shuf_186001": "#C8A45C",
       "a0a_shuf_186003": "#A7863F", "i1_native_186001": "#2B6654",
       "i1_shuf_186001": "#B05A3C"}
# v1.2.0 same-cell single-seed reference medians (core 15-model results)
V120 = {"a0a_native_186003": ("native", 0.0), "a0a_shuf_186001": ("shuf", 1.5),
        "a0a_shuf_186003": ("shuf", 1.5), "i1_native_186001": ("paralog", 4.0),
        "i1_shuf_186001": (None, None)}


def vals(job, key):
    return [r[key] for r in MODELS if r["condition"] == job]


def fmt_med(job, key, fmt):
    v = np.median(vals(job, key))
    return fmt.format(v)


fig = plt.figure(figsize=(13.4, 9.0))
gs = fig.add_gridspec(2, 2, hspace=0.44, wspace=0.20, left=0.065, right=0.985, top=0.865, bottom=0.115)


def panel(ax, key, title, ylabel, fmt, ylim, note, thr=None, thr_label=None):
    for job in ORDER:
        x = XS[job]
        v = vals(job, key)
        dxs = np.linspace(-0.17, 0.17, len(v))
        ax.scatter(x + dxs, v, s=34, color=COL[job], edgecolor="white", linewidth=0.6, zorder=4)
        m = float(np.median(v))
        ax.plot([x - 0.24, x + 0.24], [m, m], color=COL[job], lw=1.9, zorder=3)
        ax.plot([x + 0.27, x + 0.27], [min(v), max(v)], color=COL[job], lw=1.0, zorder=2)
        ax.plot([x + 0.24, x + 0.30], [min(v), min(v)], color=COL[job], lw=1.0)
        ax.plot([x + 0.24, x + 0.30], [max(v), max(v)], color=COL[job], lw=1.0)
        ax.text(x + 0.31, (min(v) + max(v)) / 2.0,
                f"{fmt.format(min(v))}–{fmt.format(max(v))}\nmed {fmt.format(m)}",
                va="center", ha="left", fontsize=5.6, color=COL[job], fontweight="bold",
                linespacing=1.05)
    # group separators
    ax.axvline(2.72, color="#CBD3DD", lw=0.8, ls="-", zorder=0)
    ax.set_xticks([XS[j] for j in ORDER])
    ax.set_xticklabels([LAB[j] for j in ORDER], fontsize=5.9)
    ax.tick_params(axis="x", length=2, pad=1.5)
    ax.set_ylabel(ylabel, fontsize=7.6)
    ax.set_title(title, loc="left", fontsize=8.6, fontweight="bold")
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlim(-0.45, 6.15)
    ax.set_ylim(*ylim)
    if thr is not None:
        ax.axhline(thr, color="#8E4139", lw=0.9, ls="--", alpha=0.85)
        if thr_label:
            ax.text(6.10, thr + 0.012 * (ylim[1] - ylim[0]), thr_label, ha="right", va="bottom",
                    fontsize=5.3, color="#8E4139")
    if note:
        ax.text(0.012, 0.975, note, transform=ax.transAxes, fontsize=5.5, color="#33465C",
                va="top", ha="left", linespacing=1.22,
                bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))


# ---------------- (A) ipTM
axA = fig.add_subplot(gs[0, 0])
panel(axA, "iptm", "A  ipTM (interface predicted TM-score) — 25 models (5 jobs x 5 models)",
      "ipTM (chain-pair A–B)", "{:.2f}", (0.05, 0.68),
      "v1.3.0 medians:  A0A·N 0.24 · A0A·S 0.46 / 0.46 · I1·N 0.40 · I1·S 0.47\n"
      "shufRNA > native for BOTH proteins (median shifts; all ranges overlap)\n"
      "v1.2.0 single-seed reference medians: A0A·N 0.23 · A0A·S 0.40 · I1·N 0.43",
      thr=0.40, thr_label="ipTM 0.40")

# ---------------- (B) PAE A->B min
axB = fig.add_subplot(gs[0, 1])
panel(axB, "pae_min_A_to_B", "B  Minimum PAE A→B (protein→RNA) — lower is better",
      "min PAE A→B (Å, full-data 0.1 Å)", "{:.1f}", (2.5, 21.5),
      "v1.3.0 medians (full-data):  A0A·N 14.2 · A0A·S 9.2 / 9.1 · I1·N 7.7 · I1·S 5.1\n"
      "summary chain_pair_pae_min medians: 14.15 · 9.18 / 9.12 · 7.72 · 5.10 (agree ≤0.05 Å)\n"
      "shufRNA lower (better) than native for both proteins (ranges overlap)")

# ---------------- (C) RNA pLDDT
axC = fig.add_subplot(gs[1, 0])
panel(axC, "plddt_rna_all", "C  RNA all-atom pLDDT (15 nt, all atoms)",
      "mean RNA pLDDT", "{:.1f}", (18.0, 50.0),
      "v1.3.0 medians:  A0A·N 28.2 · A0A·S 36.4 / 37.1 · I1·N 32.5 · I1·S 38.3\n"
      "shufRNA higher than native for both proteins\n"
      "v1.2.0 reference medians: 27.6 · 34.4 · 33.9")

# ---------------- (D) 2.0-3.5 A contacts
axD = fig.add_subplot(gs[1, 1])
panel(axD, "contacts_2_0_3_5", "D  Protein–RNA heavy-atom contact pairs 2.0–3.5 Å (overlap-removed)",
      "atom pairs 2.0–3.5 Å", "{:.0f}", (-5, 200),
      "v1.3.0 medians:  A0A·N 63 · A0A·S 76 / 99 · I1·N 104 · I1·S 103\n"
      "CAUTION: <2.0 Å local overlaps in 23/25 new models (154 pairs; min 0.30 Å)\n"
      "v1.2.0 reference medians: 34 · 85 · 148 (has_clash = 0.0 in 25/25 new models)")

fig.suptitle("Claude Conjecture #186 — v1.3.0 supplement: AF3 2×2 factorial (2 proteins × 2 RNAs; 5 jobs × 5 models = 25 models, template-free)\n"
             "shufRNA > native in both proteins; single shufRNA sequence — negative evidence against sequence-specific AUACGUU recognition",
             fontsize=10.3, fontweight="bold", y=0.975, linespacing=1.25)
fig.text(0.5, 0.028,
         "Filled dot = one AF3 model (m0–m4) of a v1.3.0 job (5 diffusion samples from ONE seed = pseudo-replicates); bar = median; bracket = min–max range. "
         "v1.2.0 single-seed reference medians are in panel notes only.\n"
         "Descriptive only — NO p-values / no inferential test (pseudo-replicates; 2×2 seed allocation unbalanced: A0A0E0RS31 + shufRNA has 2 seeds). "
         "AF3 interface prediction confidence, not binding or affinity.\n"
         "Single shufRNA CAUUCUAAUCUCAUG (same single-nt composition A4 U6 C4 G1; no AUACGUU; longest AU-only run 4 nt vs 7 nt native); 25/25 template-free "
         "(_ma_template = 0); has_clash = 0.0 in 25/25 (local <2.0 Å overlaps present). Data: results/summary_metrics.json → v13_2x2_supplement.",
         ha="center", va="center", fontsize=5.3, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig4_v130_2x2_25models")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
