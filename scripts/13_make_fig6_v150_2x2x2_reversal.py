#!/usr/bin/env python3
# 업데이트: 2026-12-30 20:20 KST
"""13_make_fig6_v150_2x2x2_reversal.py — Figure 6 for the #186 v1.5.0 supplement.

2×2×2 seed-186003 completion: dinucleotide-matched S2/S3 control RNAs × {A0A0E0RS31, I1RW29}
× seed {186001, 186003} (8 cells × 5 models = 40 core models; 4 new jobs × 5 = 20 new models).

Panels:
  (A) 2×2×2 cell ipTM medians (8 cells): S2 (purple) vs S3 (terracotta) by protein and seed,
      individual models shown as dots — S3 > S2 in A0A0E0RS31, S2 > S3 in I1RW29 (both seeds).
  (B) S3 − S2 ΔipTM (job medians) per protein and seed: +0.120 / +0.220 (A0A0E0RS31) vs
      −0.100 / −0.050 (I1RW29) — protein-dependent ranking reversal across both seeds.
  (C) Difference-in-differences of the S3 − S2 contrast per seed with the 625 single-deletion
      leave-one-out range: +0.22 (0.15–0.28) and +0.27 (0.25–0.35); PAE A→B DiD −2.45 Å and
      −3.75 Å (625/625 negative) annotated.
  (D) Self-falsification of the seed-strengthening claim: distribution of D =
      DiD(186003) − DiD(186001) over all 5^8 = 390,625 single-deletion combinations of the
      eight cells (min −0.030, max +0.200; 379,985 positive, 2,560 tie, 8,080 negative) —
      the +0.05 point-estimate increase is rejected.

Reads results/summary_metrics.json → v15_2x2x2_supplement; writes
figures/fig6_v150_2x2x2_reversal.{png,pdf} at 300 dpi. Descriptive only — no p-values.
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

D = json.load(open(os.path.join(RES, "summary_metrics.json"), encoding="utf-8"))
S15 = D["v15_2x2x2_supplement"]
QA = S15["qa_anchors_v150"]
UPDATE_TS = S15["update"]
AI = {"A0A0E0RS31": "A0A0E0RS31", "I1RW29": "I1RW29"}
C_S2 = "#7A5AA6"
C_S3 = "#B05A3C"
C_A = "#1F5F8B"
C_I = "#2B6654"
NAVY = "#1B2A41"

S3S2 = S15["effect_sizes"]["s3_minus_s2"]
DID = S15["effect_sizes"]["difference_in_differences"]
SEED = S15["seed_strengthening_check"]

combos = [("A0A0E0RS31", "186001"), ("A0A0E0RS31", "186003"),
          ("I1RW29", "186001"), ("I1RW29", "186003")]
labels = ["A0A·186001", "A0A·186003", "I1·186001", "I1·186003"]

fig = plt.figure(figsize=(13.6, 9.4))
gs = fig.add_gridspec(2, 2, hspace=0.42, wspace=0.22, left=0.065, right=0.985, top=0.845, bottom=0.105)


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", alpha=0.16)


# ---------------- (A) 2×2×2 cell ipTM medians
axA = fig.add_subplot(gs[0, 0])
w = 0.34
x = np.arange(4)
for i, (prot, seed) in enumerate(combos):
    e = S3S2[f"{prot}/{seed}"]
    v2 = e["s2_iptm_values"]
    v3 = e["s3_iptm_values"]
    axA.bar(i - w / 2, np.median(v2), width=w, color=C_S2, alpha=0.88, edgecolor="white", zorder=2)
    axA.bar(i + w / 2, np.median(v3), width=w, color=C_S3, alpha=0.88, edgecolor="white", zorder=2)
    axA.scatter(i - w / 2 + np.linspace(-0.07, 0.07, 5), v2, s=22, color="#3D2A5C", zorder=4,
                edgecolor="white", linewidth=0.5)
    axA.scatter(i + w / 2 + np.linspace(-0.07, 0.07, 5), v3, s=22, color="#6B2E18", zorder=4,
                edgecolor="white", linewidth=0.5)
    axA.text(i - w / 2, np.median(v2) + 0.015, f"{np.median(v2):.2f}", ha="center", va="bottom",
             fontsize=7.0, color=C_S2, fontweight="bold")
    axA.text(i + w / 2, np.median(v3) + 0.015, f"{np.median(v3):.2f}", ha="center", va="bottom",
             fontsize=7.0, color=C_S3, fontweight="bold")
axA.set_xticks(x)
axA.set_xticklabels(labels, fontsize=7.4)
axA.set_ylabel("ipTM (chain-pair A–B) — bar = median, dots = 5 models", fontsize=7.6)
axA.set_title("A  2×2×2 core cells: ipTM median, S2 vs S3 (8 cells × 5 models = 40)", loc="left",
              fontsize=8.8, fontweight="bold")
axA.set_ylim(0.0, 0.80)
clean(axA)
axA.axhline(0.40, color="#8E4139", lw=0.9, ls="--", alpha=0.85)
axA.text(1.5, 0.412, "ipTM 0.40", ha="center", va="bottom", fontsize=5.4, color="#8E4139",
           bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))
axA.plot([], [], color=C_S2, lw=5, label="S2  AUAUAUCGUUACCUC")
axA.plot([], [], color=C_S3, lw=5, label="S3  AUAUUAUCGUACCUC")
axA.legend(fontsize=5.8, loc="upper right", frameon=False)
axA.text(0.012, 0.975,
         "S3 > S2 in A0A0E0RS31 at both seeds; S2 > S3 in I1RW29 at both seeds\n"
         "seed 186001 cells = v1.4.0 (4 jobs); seed 186003 cells = v1.5.0 (4 new jobs)\n"
         "descriptive only: 5 models/job from one seed = pseudo-replicates",
         transform=axA.transAxes, fontsize=5.3, color="#33465C", va="top", ha="left",
         linespacing=1.22, bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

# ---------------- (B) S3 − S2 ΔipTM per protein and seed
axB = fig.add_subplot(gs[0, 1])
d_b = [S3S2[f"{p}/{s}"]["delta_iptm_median"] for p, s in combos]
cols_b = [C_A, C_A, C_I, C_I]
bars = axB.bar(x, d_b, width=0.56, color=cols_b, alpha=0.88, edgecolor="white")
axB.axhline(0, color="#54657A", lw=0.9)
for i, (prot, seed) in enumerate(combos):
    e = S3S2[f"{prot}/{seed}"]
    loo = e["leave_one_out_one_each"]
    d = e["delta_iptm_median"]
    axB.text(i, d + (0.008 if d >= 0 else -0.008), f"{d:+.3f}\n{loo['min']:+.3f}..{loo['max']:+.3f}",
             ha="center", va="bottom" if d >= 0 else "top", fontsize=5.9, color="#1F2937",
             linespacing=1.05)
    axB.text(i, d + (0.062 if d >= 0 else -0.062),
             f"PAE {e['delta_pae_min_summary']:+.2f} Å", ha="center",
             va="bottom" if d >= 0 else "top", fontsize=5.4, color="#54657A")
axB.set_xticks(x)
axB.set_xticklabels(labels, fontsize=7.4)
axB.set_ylabel("S3 − S2 ΔipTM (job medians)", fontsize=7.6)
axB.set_title("B  S3 − S2 ranking reversal is protein-dependent and reproduced at both seeds",
              loc="left", fontsize=8.8, fontweight="bold")
axB.set_ylim(-0.20, 0.36)
clean(axB)
axB.text(0.012, 0.975,
         "A0A0E0RS31: S3 − S2 = +0.120 (186001), +0.220 (186003)\n"
         "I1RW29:       S3 − S2 = −0.100 (186001), −0.050 (186003)\n"
         "labels: median ΔipTM and 25-combination leave-one-out range",
         transform=axB.transAxes, fontsize=5.3, color="#33465C", va="top", ha="left",
         linespacing=1.22, bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

# ---------------- (C) DiD S3 − S2 per seed with 625 LOO range
axC = fig.add_subplot(gs[1, 0])
seeds = ["186001", "186003"]
did_v = [DID[f"S3_minus_S2_{s}"]["iptm"]["did"] for s in seeds]
lo = [DID[f"S3_minus_S2_{s}"]["iptm"]["leave_one_out"]["min"] for s in seeds]
hi = [DID[f"S3_minus_S2_{s}"]["iptm"]["leave_one_out"]["max"] for s in seeds]
pos = [DID[f"S3_minus_S2_{s}"]["iptm"]["leave_one_out"]["n_positive"] for s in seeds]
pae_d = [DID[f"S3_minus_S2_{s}"]["pae_min_summary"]["did"] for s in seeds]
axC.bar([0, 1], did_v, width=0.5, color=["#4C6E91", "#4C6E91"], alpha=0.9, edgecolor="white")
axC.errorbar([0, 1], did_v, yerr=[[d - l for d, l in zip(did_v, lo)], [h - d for d, h in zip(did_v, hi)]],
             fmt="none", ecolor=NAVY, elinewidth=1.4, capsize=5)
for i, s in enumerate(seeds):
    axC.text(i, hi[i] + 0.012, f"DiD {did_v[i]:+.3f}\n625 LOO {lo[i]:+.3f}..{hi[i]:+.3f}\n{pos[i]}/625 > 0",
             ha="center", va="bottom", fontsize=6.0, color="#1F2937", linespacing=1.1)
    axC.text(i, 0.02, f"PAE DiD {pae_d[i]:+.2f} Å\n625/625 < 0", ha="center", va="bottom",
             fontsize=5.8, color="#FFFFFF", fontweight="bold")
axC.set_xticks([0, 1])
axC.set_xticklabels(["seed 186001", "seed 186003"], fontsize=7.4)
axC.set_ylabel("DiD of S3 − S2: (A0A S3−S2) − (I1 S3−S2), ipTM", fontsize=7.4)
axC.set_title("C  Interaction contrast (DiD) per seed, 625 single-deletion combinations",
              loc="left", fontsize=8.8, fontweight="bold")
axC.set_ylim(0, 0.42)
clean(axC)
axC.text(0.985, 0.975,
         "positive DiD = S3 − S2 contrast larger for A0A0E0RS31\n"
         "PAE A→B DiD negative (better for A0A0E0RS31) at both seeds\n"
         "observed seed difference: 0.27 − 0.22 = +0.05 (see panel D)",
         transform=axC.transAxes, fontsize=5.3, color="#33465C", va="top", ha="right",
         linespacing=1.22, bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

# ---------------- (D) 390,625 single-deletion distribution of DiD(003) − DiD(001)
axD = fig.add_subplot(gs[1, 1])


def loo_meds(vals):
    v = np.array(vals, float)
    return np.array([np.median(np.delete(v, i)) for i in range(5)])


L = [loo_meds(S3S2["A0A0E0RS31/186001"]["s3_iptm_values"]),
     loo_meds(S3S2["A0A0E0RS31/186001"]["s2_iptm_values"]),
     loo_meds(S3S2["I1RW29/186001"]["s3_iptm_values"]),
     loo_meds(S3S2["I1RW29/186001"]["s2_iptm_values"]),
     loo_meds(S3S2["A0A0E0RS31/186003"]["s3_iptm_values"]),
     loo_meds(S3S2["A0A0E0RS31/186003"]["s2_iptm_values"]),
     loo_meds(S3S2["I1RW29/186003"]["s3_iptm_values"]),
     loo_meds(S3S2["I1RW29/186003"]["s2_iptm_values"])]
d1 = L[0][:, None, None, None] - L[1][None, :, None, None] - L[2][None, None, :, None] + L[3][None, None, None, :]
d3 = L[4][:, None, None, None] - L[5][None, :, None, None] - L[6][None, None, :, None] + L[7][None, None, None, :]
Dv = np.round((d3[:, :, :, :, None, None, None, None] - d1[None, None, None, None, :, :, :, :]).ravel(), 3)
assert Dv.size == 390625
vals, cnts = np.unique(Dv, return_counts=True)
axD.bar(vals, cnts, width=0.0042, color="#8C9BB0", edgecolor="none")
neg = vals < 0
axD.bar(vals[neg], cnts[neg], width=0.0042, color="#B05A3C", edgecolor="none")
axD.axvline(0, color=NAVY, lw=1.0)
axD.axvline(SEED["observed_difference"], color="#1F5F8B", lw=1.3, ls="--")
axD.text(SEED["observed_difference"] + 0.004, max(cnts) * 0.97,
         f"observed +{SEED['observed_difference']:.2f}", fontsize=5.8, color="#1F5F8B", va="top")
axD.set_xlim(-0.06, 0.22)
axD.set_ylabel("number of single-deletion combinations", fontsize=7.4)
axD.set_xlabel("D = DiD(186003) − DiD(186001), ipTM (5⁸ = 390,625 combinations)", fontsize=7.4)
axD.set_title("D  Self-falsification: seed-strengthening claim rejected (390,625 combinations)",
              loc="left", fontsize=8.8, fontweight="bold")
clean(axD)
sc = SEED["sign_counts_3dec"]
axD.text(0.985, 0.975,
         f"min {SEED['min']:+.3f} · max {SEED['max']:+.3f}\n"
         f"positive {sc['n_positive']:,} · tie {sc['n_tie']:,} · negative {sc['n_negative']:,}\n"
         f"negative mass {sc['n_negative']/sc['n_total']*100:.2f}% (orange) — the +0.05\n"
         "point-estimate increase is NOT a robust seed strengthening",
         transform=axD.transAxes, fontsize=5.3, color="#33465C", va="top", ha="right",
         linespacing=1.22, bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

fig.suptitle("Figure 6 — #186 v1.5.0 supplement: 2×2×2 seed-186003 completion — protein-dependent S3 − S2\n"
             "ranking reversal across both seeds (AF3 4 new jobs × 5 models = 20; core 8 cells × 5 = 40; total 85 models)",
             x=0.065, y=0.978, ha="left", fontsize=10.2, fontweight="bold", color=NAVY, linespacing=1.18)
fig.text(0.065, 0.910,
         "v1.5.0 supplement (GitHub main v1.5.0, commits 2371271 → 8699d4b; Release v1.0.0 and DOI 10.5281/zenodo.25713266 unchanged; seed 186005 addendum 10 models, 95 unique models) · "
         f"Updated: {UPDATE_TS} · data: results/summary_metrics.json → v15_2x2x2_supplement\n"
         "(+ v1.4.0 seed-186001 S2/S3 cells, v1.3.0 native references, v1.2.0 core) · descriptive only — no inferential statistics · "
         "upper bound: reproducible protein-dependent difference in predicted interface confidence (no motif attribution)",
         ha="left", fontsize=6.3, color="#54657A", linespacing=1.2)

out_png = os.path.join(FIG, "fig6_v150_2x2x2_reversal.png")
out_pdf = os.path.join(FIG, "fig6_v150_2x2x2_reversal.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
print("wrote", out_png, os.path.getsize(out_png), "bytes")
print("wrote", out_pdf, os.path.getsize(out_pdf), "bytes")
