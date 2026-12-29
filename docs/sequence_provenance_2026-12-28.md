# #186 — Sequence provenance note (A0A0E0RS31 downstream AU|ACGUU; paralog I1RW29)

**업데이트: 2026-12-29 21:30 KST** · Version 1.2.0 (local revision; not pushed — GitHub main v1.3.0 (e99a281); published record v1.0.0: Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561

This note records how the 15-nt RNA and its controls were derived from public genome records (Phase 1),
separate from the AF3 analysis (Phase 2). It is the packaged record behind `data/HG970332_down_6119400_6119920.fa`
and `data/HG970333_down_1565400_1566140.fa`. Numbers below are re-derived by `scripts/01_analyze_15models.py → provenance_checks()`.

## 1. A0A0E0RS31 (representative DUF6590 of *Fusarium graminearum* PH-1)

- UniProt: **A0A0E0RS31** (TrEMBL; 425 aa; gene FGRAMPH1_01T04499; EMBL CDS CEF74056.1; DUF6590 259–403; disordered 70–149, 199–233; snapshot `data/uniprot_A0A0E0RS31.json`).
- EMBL/ENA: **HG970332.2** chromosome 1, complete genome. **CDS CEF74056.1 annotation (verified v1.2.0): 9 exons, total CDS 1,278 nt, full genomic span 6,119,917–6,121,664 on the complement strand** (exons 6,119,917..6,120,253 = 337 nt [first exon], 6,120,299..6,120,444, 6,120,494..6,120,534, 6,120,587..6,120,682, 6,120,738..6,120,887, 6,120,942..6,120,995, 6,121,055..6,121,267, 6,121,360..6,121,503, 6,121,568..6,121,664). *Correction:* 6,119,917..6,120,253 is the first exon only, not the full gene; the gene start, the **93-nt gap**, and the **15-nt RNA extraction remain valid** (see below).
- Stop codon (gene direction, complement strand): **6,119,917–6,119,919**.
- Downstream window fetched: HG970332.2 **6,119,400–6,119,920** (plus strand, 521 nt; `data/HG970332_down_6119400_6119920.fa`).
  Reverse-complemented to gene direction (521 nt), the DNA motif **ATACGTT** starts at **reverse-complement index 97 (0-based)**.
  Minus-strand coordinate of that first base: 6,119,920 − 97 = **6,119,823** (the motif runs 6,119,823 → 6,119,817).
- Gap from the stop codon: bases 6,119,916 down to 6,119,824 lie between the stop end and the motif start = **93 nt**;
  the motif therefore begins at the **94th base** after the stop codon.
- The 15-nt extract (reverse-complement positions 93–107, genomic minus strand **6,119,827–6,119,813**) is
  `ATATATACGTTCCTC` → RNA **`AUAUAUACGUUCCUC`**.
  - 5′-flank `AUAU` (nt 1–4) · **AUACGUU** (nt 5–11) · 3′-flank `CCUC` (nt 12–15).
  - Cleavage bond by the conjecture: U2|A3 of AU|ACGUU = **U6|A7** of the 15-mer (between genomic minus-strand 6,119,822 and 6,119,821).

## 2. Controls

- **shufRNA** — `CAUUCUAAUCUCAUG`: composition-identical shuffle (A4 U6 C4 G1; no AUACGUU), seed 186002.
- **1ntmutRNA** — `AUAUAUAGGUUCCUC` (C8→G8; seed 186004): prepared, **NOT EXECUTED** (0 models in this package).
- **paralog I1RW29** — `MFRNY...` (364 aa; FGRAMPH1_01T10073; UniProt I1RW29; EMBL HG970333.1 complement 1,566,139..1,567,233;
  DUF6590 204–291; disordered 11–33; snapshot `data/uniprot_I1RW29.json`).
  Downstream window HG970333.1 **1,565,400–1,566,140** (plus strand, 741 nt; `data/HG970333_down_1565400_1566140.fa`),
  reverse-complemented to gene direction: **no ATACGTT and no ACGUU** → motif-absent gene-swap control (seed 186003, with native RNA).
  I1RW29 is the second DUF6590/PF20233 copy in the same genome; pairwise identity to A0A0E0RS31 is low (global 16.2% over 452 aligned columns;
  best local block 55 aa at 23.6%, A 291–346 / B 234–289 — `summary_metrics.json → pairwise_alignment`).

## 3. What was NOT done in Phase 1

- No RNA-seq/junction/5′-end statistics were recomputed; the original counts are quoted as background only.
- No alternative genome builds/isoforms were examined.
- No structure was modelled in Phase 1; AF3 (Phase 2) was run template-free (`useStructureTemplate: false`).
