#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:47 KST
"""02_make_fig1_design_and_sequence.py — Figure 1 for the #186 audit.

(A) Genomic origin of the 15-nt RNA: HG970332.2 complement strand (gene direction), A0A0E0RS31 stop
    codon 6,119,917-6,119,919, motif ATACGTT (RNA AUACGUU) at 6,119,823-6,119,817 = 93 nt downstream
    (94th base after the stop); 15-nt window 6,119,827-6,119,813 -> AUAUAUACGUUCCUC (motif at nt 5-11,
    cleavage bond U6|A7); composition-identical shuffle CAUUCUAAUCUCAUG.
(B) Protein architecture: A0A0E0RS31 (425 aa; DUF6590 259-403; disordered 70-149, 199-233) and the
    motif-absent paralog I1RW29 (364 aa; DUF6590 204-291; disordered 11-33; global identity 16.2%).
(C) AF3 input panel: 3 executed conditions x 5 models = 15 models + 1 prepared NOT EXECUTED control.
(D) Verification summary: template-free 15/15, chain identity per model, input == job_request, etc.

Reads results/summary_metrics.json; writes figures/fig1_design_and_sequence.{png,pdf} at 300 dpi.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(os.path.join(RES, "summary_metrics.json")))
DES = D["dna_design"]
PROTS = D["proteins"]
ALN = D["pairwise_alignment"]
IC = D["input_checks"]

C_NAVY = "#1B2A41"
C_SLATE = "#54657A"
C_GOLD = "#C8A45C"
C_TEAL = "#1F6F8B"
C_GREEN = "#2B6654"
C_RED = "#8E4139"
C_BLUE = "#1F5F8B"
C_ORANGE = "#B05A3C"

fig = plt.figure(figsize=(13.6, 9.6))
gs = fig.add_gridspec(2, 2, width_ratios=[1.32, 1.0], height_ratios=[1.0, 1.0],
                      hspace=0.26, wspace=0.10, left=0.035, right=0.985, top=0.885, bottom=0.05)

# =================================================================== (A) genomic origin + RNA design
axA = fig.add_subplot(gs[0, 0])
axA.set_xlim(0, 100)
axA.set_ylim(0, 100)
axA.axis("off")

y_axis = 80
axA.annotate("", xy=(98, y_axis), xytext=(2, y_axis),
             arrowprops=dict(arrowstyle="-|>", color=C_NAVY, lw=1.6))
axA.text(2, y_axis + 4.5,
         "gene direction (complement strand, 5′→3′ transcription) — genomic coordinate decreases →",
         fontsize=6.2, color=C_SLATE)
for xx, lab in [(14, "6,119,917\nstop codon end"), (30, "6,119,827"), (44, "6,119,823\nmotif start"),
                (58, "6,119,817\nmotif end"), (70, "6,119,813"), (87, "6,119,400\n(window end)")]:
    axA.plot([xx, xx], [y_axis - 1.5, y_axis + 1.5], color=C_SLATE, lw=0.8)
    axA.text(xx, y_axis - 3.2, lab, ha="center", va="top", fontsize=5.2, color=C_SLATE, linespacing=1.08)

axA.add_patch(Rectangle((11.9, y_axis - 2.0), 4.2, 4.0, facecolor=C_RED, edgecolor=C_RED, alpha=0.88))
axA.text(14.0, y_axis + 10.5, "STOP codon\n(6,119,919–6,119,917)", ha="center", va="bottom",
         fontsize=5.5, color=C_RED, fontweight="bold", linespacing=1.1)
axA.add_patch(Rectangle((44, y_axis - 2.0), 14.0, 4.0, facecolor=C_GOLD, edgecolor="#8A6A2C", lw=0.8))
axA.text(51, y_axis + 10.5, "AU|ACGUU motif — DNA ATACGTT\n(minus strand 6,119,823–6,119,817)",
         ha="center", va="bottom", fontsize=5.6, color="#8A6A2C", fontweight="bold", linespacing=1.12)
axA.annotate("", xy=(44, y_axis - 13.5), xytext=(14.2, y_axis - 13.5),
             arrowprops=dict(arrowstyle="<->", color=C_ORANGE, lw=1.0))
axA.text(29.1, y_axis - 16.5,
         "93 nt between stop codon end and motif start\n(motif begins at the 94th base after the stop)",
         ha="center", va="top", fontsize=5.4, color=C_ORANGE, linespacing=1.12)
axA.add_patch(Rectangle((30, y_axis - 2.0), 40.0, 4.0, facecolor="none", edgecolor=C_TEAL, lw=1.3, ls="--"))
axA.text(70.5, y_axis - 16.5, "15-nt window 6,119,827–6,119,813\n→ AUAUAUACGUUCCUC", ha="left", va="top",
         fontsize=5.5, color=C_TEAL, fontweight="bold", linespacing=1.15)

# --- nucleotide letter track (15 nt)
seq = DES["native_rna"]
x0, dx, yl = 16.5, 4.35, 30
axA.text(2, yl + 20.0, "15-nt native RNA (5′→3′): 4-nt 5′ flank + AUACGUU motif + 4-nt 3′ flank",
         fontsize=6.5, color=C_NAVY, fontweight="bold")
for k, ch in enumerate(seq):
    pos = k + 1
    in_motif = DES["motif_positions_1based"][0] <= pos <= DES["motif_positions_1based"][1]
    col = "#8A6A2C" if in_motif else C_SLATE
    fc = "#F5E9CF" if in_motif else "#F4F7FA"
    axA.add_patch(Rectangle((x0 + k * dx, yl - 1.5), dx - 0.35, 11.5, facecolor=fc,
                            edgecolor="#CBD3DD", lw=0.5))
    axA.text(x0 + k * dx + (dx - 0.35) / 2, yl + 4.2, ch, ha="center", va="center", fontsize=13.0,
             fontweight="bold" if in_motif else "normal", color=col, family="DejaVu Sans")
    axA.text(x0 + k * dx + (dx - 0.35) / 2, yl - 3.0, str(pos), ha="center", va="top", fontsize=5.2,
             color=col)
xb = x0 + 6 * dx - 0.175
axA.plot([xb, xb], [yl + 10.2, yl + 13.5], color=C_RED, lw=1.8)
axA.text(xb, yl + 14.0, "▼ cleavage bond  U6|A7  (= U2|A3 of AU|ACGUU)", ha="center", va="bottom",
         fontsize=5.8, color=C_RED, fontweight="bold")
axA.text(x0, yl - 9.0, "5′ flank AUAU (nt 1–4)", ha="left", va="top", fontsize=5.4, color=C_SLATE)
axA.text(x0 + 4 * dx + 1.0, yl - 9.0, "AUACGUU motif (nt 5–11)", ha="left", va="top", fontsize=5.4,
         color="#8A6A2C", fontweight="bold")
axA.text(x0 + 11 * dx + 0.5, yl - 9.0, "3′ flank CCUC (nt 12–15)", ha="left", va="top", fontsize=5.4,
         color=C_SLATE)

# --- composition-matched shuffle
ys = 8.0
axA.text(2, ys + 6.8, "Composition-matched shuffled RNA (control):", fontsize=6.3, color=C_NAVY,
         fontweight="bold")
for k, ch in enumerate(DES["shuf_rna"]):
    axA.text(x0 + k * dx + (dx - 0.35) / 2, ys + 1.2, ch, ha="center", va="center", fontsize=9.2,
             color=C_BLUE, family="DejaVu Sans")
axA.text(x0, ys - 3.2, "same composition A4 U6 C4 G1 as native · prepared but NOT EXECUTED: 1ntmutRNA "
         "AUAUAUAGGUUCCUC (C8→G8; seed 186004) — 0 models in this package.",
         ha="left", va="top", fontsize=5.3, color=C_SLATE)
axA.set_title("A  Sequence provenance — HG970332.2 (A0A0E0RS31) downstream AU|ACGUU → 15-nt RNA design",
              loc="left", fontsize=8.8, fontweight="bold")

# =================================================================== (B) protein architecture
axB = fig.add_subplot(gs[0, 1])
axB.set_xlim(0, 440)
axB.set_ylim(0, 100)
axB.axis("off")
rows = [("A0A0E0RS31 — 425 aa (native / shuf)", "A0A0E0RS31", 72, C_BLUE),
        ("I1RW29 — 364 aa (paralog)", "I1RW29", 46, C_GREEN)]
for lab, key, yc, col in rows:
    p = PROTS[key]
    L = p["length"]
    axB.add_patch(Rectangle((10, yc - 5), L, 10, facecolor="#F4F7FA", edgecolor=col, lw=1.3))
    ds, de = p["duf6590_1based"]
    axB.add_patch(Rectangle((10 + ds - 1, yc - 5), de - ds + 1, 10, facecolor=col, edgecolor=col, alpha=0.72))
    if (de - ds) >= 110:
        axB.text(10 + (ds + de) / 2 - 0.5, yc, f"DUF6590 (PF20233)  {ds}–{de}", ha="center", va="center",
                 fontsize=5.6, color="white", fontweight="bold")
    else:
        axB.text(10 + (ds + de) / 2 - 0.5, yc + 7.0, f"DUF6590 {ds}–{de}", ha="center", va="bottom",
                 fontsize=5.4, color=col, fontweight="bold")
    for (a, b) in p["disordered_regions_1based"]:
        axB.add_patch(Rectangle((10 + a - 1, yc - 5), b - a + 1, 10, facecolor="none",
                                edgecolor="#8A97A8", lw=0.8, hatch="///"))
        axB.text(10 + (a + b) / 2 - 0.5, yc + 6.0, f"disordered {a}–{b}", ha="center", va="bottom",
                 fontsize=4.8, color=C_SLATE)
    axB.text(10, yc + 11.0, f"{lab}\n{p['gene']} · {p['embl']}", ha="left", va="bottom",
             fontsize=6.2, color=col, fontweight="bold", linespacing=1.15)
axB.text(10, 1.5,
         f"Same genome (F. graminearum PH-1); both annotated DUF6590/PF20233.\n"
         f"Pairwise identity: global {100*ALN['global_identity_fraction']:.1f}% over {ALN['global_alignment_columns']} aligned columns;\n"
         f"best local block {ALN['local_best_block_columns']} aa at {100*ALN['local_best_block_identity_fraction']:.1f}% identity "
         f"(A {ALN['local_best_block_A_range']} / B {ALN['local_best_block_B_range']}).\n"
         f"A0A0E0RS31 downstream (HG970332.2, minus strand) carries ATACGTT 93 nt after the stop;\n"
         f"I1RW29 downstream (HG970333.1, 741 nt, gene direction) has no ATACGTT and no ACGUU.\n"
         f"I1RW29 is a motif-absent DUF6590 paralog — the gene-swap control for the native RNA.",
         fontsize=5.3, color="#33465C", va="bottom", linespacing=1.35)
axB.set_title("B  Protein architecture — DUF6590, disordered regions, motif-free paralog",
              loc="left", fontsize=8.8, fontweight="bold")

# =================================================================== (C) AF3 input panel
axC = fig.add_subplot(gs[1, 0])
axC.set_xlim(0, 100)
axC.set_ylim(0, 100)
axC.axis("off")
cards = [
    ("N", "native", "CONJ186_A0A0E0RS31_nativeRNA", "186001", "A0A0E0RS31 (425 aa)",
     "AUAUAUACGUUCCUC  (AU|ACGUU, nt 5–11)", 440, "EXECUTED  ·  af3_nativeRNA/", C_BLUE),
    ("S", "shufRNA", "CONJ186_A0A0E0RS31_shufRNA", "186002", "A0A0E0RS31 (425 aa)",
     "CAUUCUAAUCUCAUG  (same composition A4 U6 C4 G1)", 440, "EXECUTED  ·  af3_shufRNA/", C_GOLD),
    ("P", "paralog", "CONJ186_I1RW29_nativeRNA", "186003", "I1RW29 (364 aa; no downstream motif)",
     "AUAUAUACGUUCCUC  (same native RNA)", 379, "EXECUTED  ·  af3_I1RW29_nativeRNA/", C_GREEN),
    ("—", "1ntmutRNA", "CONJ186_A0A0E0RS31_1ntmutRNA", "186004", "A0A0E0RS31 (425 aa)",
     "AUAUAUAGGUUCCUC  (C8→G8)", 440, "NOT EXECUTED  ·  inputs/not_executed/", C_SLATE),
]
y0 = 92
for i, (short, key, job, seed, prot, rna, tok, status, col) in enumerate(cards):
    yy = y0 - i * 23.6
    fc = "#FFFFFF" if i < 3 else "#F1F3F6"
    ls = "-" if i < 3 else "--"
    axC.add_patch(Rectangle((1, yy - 20.5), 98, 20.0, facecolor=fc, edgecolor=col, lw=1.2, ls=ls))
    axC.add_patch(Rectangle((1, yy - 20.5), 3.0, 20.0, facecolor=col, edgecolor=col))
    axC.text(5, yy - 2.5, f"[{short}]  {key}", fontsize=7.4, color=col, fontweight="bold", va="top")
    axC.text(5, yy - 8.3, f"{job}  ·  seed {seed}  ·  {tok} tokens", fontsize=5.8, color=C_NAVY, va="top")
    axC.text(5, yy - 13.2, f"protein: {prot}", fontsize=5.6, color="#33465C", va="top")
    axC.text(5, yy - 17.7, f"RNA: {rna}", fontsize=5.6, color="#33465C", va="top")
    axC.text(97, yy - 2.5, status, fontsize=5.6, color=col, fontweight="bold", va="top", ha="right")
axC.set_title("C  AF3 v3 input panel — 3 conditions × 5 models = 15 models (+ 1 prepared NOT EXECUTED)",
              loc="left", fontsize=8.7, fontweight="bold")

# =================================================================== (D) verification summary
axD = fig.add_subplot(gs[1, 1])
axD.axis("off")
lines = [
    ("TEMPLATE-FREE — 15/15 MODELS", C_NAVY, 6.6, "bold"),
    ("useStructureTemplate: false in 3/3 job requests; no templates/ directory", "#33465C", 5.5, "normal"),
    ("_ma_template rows: 0 in 15/15 mmCIF (0 per model)", "#33465C", 5.5, "normal"),
    ("", C_NAVY, 3.0, "normal"),
    ("CHAIN IDENTITY — VERIFIED PER MODEL FROM mmCIF", C_NAVY, 6.6, "bold"),
    ("A = protein: CA sequence 425 aa (A0A0E0RS31) / 364 aa (I1RW29); atoms 3,375 / 2,912",
     "#33465C", 5.5, "normal"),
    ("B = RNA: P sequence 15 nt (AUAUAUACGUUCCUC or CAUUCUAAUCUCAUG); atoms 312",
     "#33465C", 5.5, "normal"),
    ("tokens: 425+15 = 440 (native, shuf) · 364+15 = 379 (paralog); chain order A,B = submitted",
     "#33465C", 5.5, "normal"),
    ("full-data token/atom counts == mmCIF; PAE A→B min == summary pae_min (±0.05 A)",
     "#33465C", 5.5, "normal"),
    ("pLDDT: mmCIF B_iso vs full_data atom_plddts max |diff| 0.10 (rounding; metrics use mmCIF)",
     "#33465C", 5.5, "normal"),
    ("", C_NAVY, 3.0, "normal"),
    ("INPUT INTEGRITY", C_NAVY, 6.6, "bold"),
    ("packaged input JSON == submitted job_request.json (3/3, object-level equality)",
     "#33465C", 5.5, "normal"),
    ("dialect alphafoldserver · version 3 · single string modelSeeds · [A-Za-z0-9_]+ names",
     "#33465C", 5.5, "normal"),
    ("", C_NAVY, 3.0, "normal"),
    ("PRIOR-WORK CHECK — SCOPED, HONEST", C_NAVY, 6.6, "bold"),
    ("5th-wave scouting 2026-12-28 17:37–18:00 KST: DataCite 3 queries 0 · Zenodo 0 ·",
     "#33465C", 5.5, "normal"),
    ("GitHub repos 0 (1 unrelated) · issues 0 · Europe PMC 0 · OpenAlex/Crossref unrelated;",
     "#33465C", 5.5, "normal"),
    ("hub lists / web 0. GitHub code search 401 (unauthenticated) → UNVERIFIED.",
     "#33465C", 5.5, "normal"),
    ("Scoped statement, not a priority claim. Original RNA-seq statistics NOT recomputed.",
     "#33465C", 5.5, "normal"),
]
y = 1.0
for txt, col, fs, wt in lines:
    if txt == "":
        y -= 0.032
        continue
    axD.text(0.0, y, txt, transform=axD.transAxes, fontsize=fs, color=col, fontweight=wt,
             va="top", ha="left")
    y -= 0.051 if fs > 6.2 else 0.043
axD.set_title("D  Verification — template-free, chain identity, inputs, prior scope",
              loc="left", fontsize=8.7, fontweight="bold")

fig.suptitle("Claude Conjecture #186 — A0A0E0RS31 (DUF6590) × AU|ACGUU RNA: design, sequence provenance\n"
             "and the AF3 3-condition × 5-model = 15-model input set (all template-free)",
             fontsize=10.6, fontweight="bold", y=0.978, linespacing=1.25)
fig.text(0.5, 0.014,
         "Sources: results/summary_metrics.json (provenance, proteins, pairwise_alignment, input_checks, af3_design); "
         "data/HG970332_down_6119400_6119920.fa; data/uniprot_A0A0E0RS31.json; data/uniprot_I1RW29.json. "
         "AF3 output is subject to the AlphaFold Server Output Terms of Use; no coordinates are redistributed.",
         ha="center", va="center", fontsize=5.7, color="#555555")

out = os.path.join(FIG, "fig1_design_and_sequence")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
