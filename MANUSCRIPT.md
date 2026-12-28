# Independent computational audit of Claude Conjecture #186 — a fungal DUF6590 (MazF-like) candidate nuclease for the AU|ACGUU mRNA cleavage motif: a three-condition, 15-model AlphaFold 3 template-free test (native motif RNA vs composition-matched shuffled RNA vs motif-absent paralog I1RW29 exchange)

**Updated:** 2026-12-28 19:14 KST · **업데이트: 2026-12-28 19:14 KST** · **Version 1.0.0 — published (Release v1.0.0 · Zenodo record 25713266)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266)** · **Concept DOI: [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265)**

**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)

**DOI:** [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265); Zenodo record <https://zenodo.org/records/25713266>)

**Status:** public preprint — GitHub [jacobach5025-blip/conj186-auacguu-rna-audit](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit), Release `v1.0.0` (id 500668240); Zenodo record [25713266](https://zenodo.org/records/25713266) (v1.0.0). Metadata-only DOI update 2026-12-28 19:14 KST; frozen build files (`MANUSCRIPT_KO.pdf`, `figures/`, `scripts/`, `inputs/`, numeric `results/`) retain the build stamp 업데이트: 2026-12-28 18:55 KST.

**Companion methodology preprint:** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI [10.5281/zenodo.25705161](https://doi.org/10.5281/zenodo.25705161)).

**Audit notice:** `NOTICE.md` · **Korean PDF:** `MANUSCRIPT_KO.pdf` · **Machine-readable numbers:** `results/summary_metrics.json` · **Figures:** `figures/fig1_design_and_sequence.{png,pdf}`, `figures/fig2_double_reversal_15models.{png,pdf}`, `figures/fig3_clash_and_ranking_trap.{png,pdf}`

> AlphaFold Server Output Terms of Use apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## Abstract

**Background.** Claude Conjecture #186 (*Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, released 2026-12-17T16:20:51Z, status conjecture/Open, content_sha256 `21c08e1e…9fe3`) proposes that molds cleave mRNAs at the second bond of the 7-nt motif AU|ACGUU and seal the upstream fragment into a circle, and weakly implicates DUF6590 (Pfam PF20233, predicted to fold like the sequence-specific endoribonuclease MazF) as the nuclease; in *Fusarium graminearum* PH-1 the DUF6590 gene *FGRAMPH1_01T04499* (protein A0A0E0RS31, 425 aa; EMBL HG970332.2, complement strand) carries the motif 93 nt downstream of its stop codon. The original post reports RNA-seq circular-junction and 5′-end statistics and genome-retention counts but no structural model. We performed an independent computational audit: Phase-1 sequence and provenance re-derivation, followed by a Phase-2 AlphaFold Server v3 (AF3) template-free test of three conditions.

**Phase 1 (sequence and provenance).** From the HG970332.2 downstream window (6,119,400–6,119,920, gene direction on the complement strand), the stop codon lies at 6,119,917–6,119,919 and the DNA motif ATACGTT (RNA AUACGUU) lies on the minus strand at 6,119,823–6,119,817 — 93 nt between the stop-codon end and the motif start (the motif begins at the 94th base after the stop). The 15-nt window 6,119,827–6,119,813 reads **AUAUAUACGUUCCUC** (5′-flank AUAU + **AUACGUU** at nt 5–11, cleavage bond U6|A7 = U2|A3 of AU|ACGUU + 3′-flank CCUC). A second DUF6590/PF20233 copy in the same genome, **I1RW29** (364 aa; FGRAMPH1_01T10073; HG970333.1), is a distant paralog (global identity 16.2% over 452 aligned columns; best local block 55 aa at 23.6%) whose 741-nt downstream region contains neither ATACGTT nor ACGUU (motif-absent gene-swap control). Within the public indexes checked during the 5th-wave scouting (2026-12-28 17:37–18:00 KST; DataCite, Zenodo, GitHub repositories/issues, Europe PMC, OpenAlex, Crossref, hub lists, web) no prior independent audit was found (0 teams; scoped statement, not a priority claim; GitHub code search unauthenticated 401 = unverified). The original RNA-seq statistics (1,181 junctions in *F. graminearum*, 406 *N. crassa*, 278 *T. reesei*, 246 *F. asiaticum*; 87/204 cut-end sites in *Clonostachys*; 31/54 genera with a downstream motif; etc.) were **not** recomputed.

**Phase 2 (3 conditions × 5 models = 15 template-free AF3 models; one seed per condition).** (1) **Native motif RNA is the weakest condition:** A0A0E0RS31 + AUAUAUACGUUCCUC (seed 186001) gives ipTM 0.19–0.42 (median 0.23; 1/5 ≥ 0.40), RNA all-atom pLDDT 23.5–34.1 (median 27.6), minimum PAE A→B 8.6–15.9 Å (median 15.5) and 31–87 protein–RNA atom pairs < 3.5 Å (median 36). (2) **Reversal 1 — composition-identical shuffled RNA is at least as good:** A0A0E0RS31 + CAUUCUAAUCUCAUG (seed 186002; same composition A4 U6 C4 G1) gives ipTM 0.18–0.45 (median 0.40; 3/5 ≥ 0.40), RNA pLDDT 24.2–36.5 (median 34.4), minimum PAE A→B 9.0–17.8 Å (median 9.4; ≤ 9.4 Å in 3/5) and < 3.5 Å contacts 0–126 (4/5 models 83–126; m4 = 0). No single metric separates native from shufRNA 5-vs-5 (ranges overlap); the distribution nevertheless shifts toward the shuffle (top-ranking model shufRNA m0). (3) **Reversal 2 — the motif-absent paralog binds the native RNA best (5/5):** I1RW29 + native RNA (seed 186003) gives minimum PAE A→B 5.6–8.5 Å (every model below every native model; **complete 5-vs-5 separation, 25/25 cross pairs**, exact one-sided permutation p = 1/252 if exchangeable), median PAE A→B 18.3–20.6 Å vs 29.1–30.6 Å (−10 Å), < 3.5 Å contacts 108–201 (5/5 ≥ 100; **complete separation 25/25**), ipTM 0.36–0.48 (median 0.43), pTM 0.57–0.59 vs native 0.44. (4) **`has_clash = 0.0` contradiction:** all 15/15 summaries report `has_clash = 0.0`, yet recomputed protein–RNA heavy-atom pairs < 2.0 Å occur in 10/15 models (native 2/5, shufRNA 3/5, paralog 5/5; 78 pairs; 27 < 1.5 Å; minimum 0.76 Å at paralog m1 42PHE CD2–nt4 U P; <1.5 Å: paralog m1 14 pairs). (5) **`ranking_score` inversion:** shufRNA m0 0.72 > native m0 0.69 > paralog m0 0.60; fraction_disordered is 0.53 for all 10 A0A0E0RS31 models and 0.20–0.23 for I1RW29, and all 15 ranking scores are reproduced (max |residual| 0.007) by `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered`, so the disordered-fraction term (+0.15–0.17) ranks the best-interface condition last.

**Scope statement.** This audit does not disprove the conjectured cleavage and circularization, does not test catalysis or binding, and does not recompute the original RNA-seq statistics. It reports what the Phase-1 sequence record and the 15 template-free AF3 models actually show: the 15-nt native RNA is not bound/recognised better than a composition-matched shuffle by A0A0E0RS31, and the motif-absent DUF6590 paralog I1RW29 binds the same native RNA better than A0A0E0RS31 does; the two AF3 summary artefacts (`has_clash = 0.0`, `ranking_score`) fail to flag 78 sub-2.0 Å overlaps and rank the best-interface model last.

## 1. Introduction and scope

Claude Conjecture #186 (*Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, released 2026-12-17T16:20:51Z, <https://conjectures.claude.com/genome-gazing/186>, status conjecture/Open; content_sha256 `21c08e1e573ff90a051c82ade38ff0f669894cf0a5a994ea1c0f7740e9ef9fe3`) proposes that an unknown nuclease in several filamentous fungi cleaves mRNAs at the second bond of the 7-nt motif **AU|ACGUU** and that the upstream fragment is closed into a circle. The evidence blocks report: 1,181 distinct circle junctions at 221 AU|ACGUU sites in *F. graminearum* (RNase R-treated RNA-seq), 406 in *N. crassa*, 278 in *T. reesei*, 246 in *F. asiaticum*, versus 1–2 at control sites 9 nt away; the motif ranked first among 16,384 7-mers by the fraction of sites with junctions (first by junction/intact read ratio in three species, third in *N. crassa*); a template-switching control gave 33 discordant mates versus 683 expected; in *Clonostachys* 5′-end libraries cut ends reached ≥ 4× background at 87/204 motif sites (43%) versus 1.2% of all positions; expected downstream fragments begin with ACGUU; and the motif is retained in coding sequence of a few genes across three fungal classes (248 sites vs 52.8 expected, maximum 75, in Dothideomycetes + Leotiomycetes; 254 vs 52 in other Sordariomycetes). The last evidence block reports that in Sordariomycetes the gene most often followed by AU|ACGUU within 400 nt after its stop codon encodes **DUF6590** (Pfam PF20233; 31/54 genera vs 1.6 expected; next-ranked gene 14/53; 33 of 103 copies), a protein *predicted to fold like the sequence-specific endoribonuclease MazF*, and that the *Clonostachys* DUF6590 mRNA itself shows a 5′-end peak at the motif (756 reads vs 0–5 at eight upstream positions). The original post states its own limitations (DUF6590 untested as a nuclease; junction occurrence did not track DUF6590 presence; sites persist in *Ampelomyces* lacking the gene). It reports **no structural model** (no AlphaFold/ESMFold run is mentioned); the basis of the MazF-like fold prediction is not stated.

This audit has two phases. **Phase 1** re-derives the sequence and coordinates of the representative *F. graminearum* PH-1 DUF6590 locus A0A0E0RS31 from the public genome records, defines the 15-nt RNA and its controls, and records the scoped prior-work check. **Phase 2** tests the structural prediction with AlphaFold Server v3 (template-free): the 425-aa A0A0E0RS31 protein (and the 364-aa DUF6590 paralog I1RW29) was co-folded with a 15-nt RNA carrying the AU|ACGUU motif (**native**), with a composition-identical shuffled 15-nt RNA (**shufRNA**), and the motif-absent paralog with the same native RNA (**paralog**); 3 conditions × 5 models = 15 models. A fourth input, a single-nucleotide variant RNA (C8→G8; **1ntmutRNA**), was prepared but **NOT EXECUTED**.

**What is claimed and what is not.** Claimed: (i) the genomic sequence of the A0A0E0RS31 downstream region indeed places AU|ACGUU 93 nt after the stop codon, and its paralog I1RW29 lacks the motif; (ii) in template-free AF3 models the native motif RNA does not outperform a composition-matched shuffle for A0A0E0RS31, and the motif-absent paralog I1RW29 binds the same native RNA better than A0A0E0RS31; (iii) `has_clash = 0.0` masks sub-2.0 Å overlaps in 10/15 models; (iv) the AF3 `ranking_score` ranks the best-interface condition last because of `fraction_disordered`. Not claimed: disproof of the conjecture; absence of cleavage in vivo; absence of binding or catalysis; causal identification of DUF6590 as the nuclease; priority; any recomputation of the original RNA-seq statistics.

**Context only (one line).** A different conjecture, #301, gave a one-shot AF3 negative (ipTM 0.12, 0 contacts); #301 is not part of this audit and no result from it is combined here.

## 2. Phase 1 — sequence, coordinates and record scope (2026-12-28)

### 2.1 Prior independent audits — 0 (scoped)

| Source | Query / scope | Result |
| --- | --- | --- |
| DataCite | 3 queries (`"Claude Conjecture 186"`, `"Claude Conjecture #186"`, `"genome-gazing/186"`) | 0 |
| Zenodo API | `"Claude Conjecture 186"` | 0 |
| GitHub repositories | `claude conjecture` search (128 repos, 2 pages) | 0 for #186 (1 unrelated); issues `genome-gazing/186` 0; code search HTTP 401 (unauthenticated, unverified) |
| Europe PMC | `"Claude Conjecture"` + 186 | 0 |
| OpenAlex | broad search | unrelated titles only (no dedicated audit) |
| Crossref | `query.bibliographic` | unrelated only |
| Hub lists / EvoMeter / Pinho leaderboard | 15 hub READMEs (live re-fetch), 131 / 100 items | #186 absent |
| Web search | 1 query | 0 dedicated audits |

Verdict: prior dedicated audits = **0** within the public indexes checked during the 5th-wave scouting (2026-12-28 17:37–18:00 KST; recorded in the internal scouting report). GitHub code search was unauthenticated (HTTP 401) and remains unverified; OpenAlex/Crossref hits were unrelated. This is a scoped index statement, not a priority claim.

### 2.2 Sequence recovery and coordinates — HG970332.2 (A0A0E0RS31) vs HG970333.1 (I1RW29)

| Step | Result |
| --- | --- |
| Gene / protein | *F. graminearum* PH-1 A0A0E0RS31 (425 aa; FGRAMPH1_01T04499; EMBL CEF74056.1; HG970332.2 complement 6,119,917..6,120,253) |
| Stop codon | 6,119,917–6,119,919 (complement strand, gene direction) |
| Downstream window | HG970332.2 6,119,400–6,119,920 (521 nt plus strand; reverse-complemented to gene direction, 521 nt) |
| Motif (DNA / RNA) | **ATACGTT / AUACGUU** — minus strand 6,119,823–6,119,817; rc index 98 (1-based) |
| Distance from stop | **93 nt** between the stop-codon end and the motif start (motif starts at the 94th base after the stop) |
| 15-nt RNA design | 6,119,827–6,119,813 → **AUAUAUACGUUCCUC** (5′-flank AUAU + **AUACGUU** nt 5–11 + 3′-flank CCUC; cleavage bond U6\|A7 = U2\|A3 of AU\|ACGUU) |
| Shuffled control | **CAUUCUAAUCUCAUG** — same composition A4 U6 C4 G1; no AUACGUU |
| 1-nt variant control | **AUAUAUAGGUUCCUC** (C8→G8) — prepared, **NOT EXECUTED** (seed 186004) |
| Paralog I1RW29 downstream | HG970333.1 1,565,400–1,566,140 (741 nt, gene direction): **no ATACGTT and no ACGUU** (motif-absent control) |

The coordinate arithmetic was re-derived in `scripts/01_analyze_15models.py → provenance_checks()` from the packaged FASTA window `data/HG970332_down_6119400_6119920.fa`: reverse-complement index 97 (0-based) of the 521-nt window is the first base of ATACGTT, giving minus-strand coordinate 6,119,920 − 97 = 6,119,823 and a 93-nt gap after the stop-codon end (6,119,917); the 15-nt extract at rc[93:108] is ATATATACGTTCCTC = AUAUAUACGUUCCUC. The HG970333.1 window (741 nt, gene direction) contains neither ATACGTT nor ACGUU.

**Self-refutation of Phase 1.** (i) The coordinate check uses one genome build (HG970332.2, HG970333.1) and one downstream window; alternative isoforms/annotation builds were not examined. (ii) The 15-nt RNA length (4-nt flanks) is a design choice; the original motif is 7 nt and the cleavage bond is at U2|A3. (iii) The original RNA-seq statistics (junction counts, 5′-end enrichment, ortholog retention, genus counts) were **not** recomputed in this audit; they are quoted from the conjecture page as the hypothesis background only. (iv) The MazF-like fold statement is the conjecture's prediction; its source (Pfam/literature/fold search) is not stated in the original, and no structural model is reported there.

### 2.3 Protein background — DUF6590 domain, disordered regions, paralog

| Protein | Length | DUF6590 (PF20233) | Disordered regions (UniProt) | EMBL / gene |
| --- | ---: | --- | --- | --- |
| **A0A0E0RS31** | 425 aa | 259–403 | 70–149, 199–233 | HG970332.2 / FGRAMPH1_01T04499 |
| **I1RW29** | 364 aa | 204–291 | 11–33 | HG970333.1 / FGRAMPH1_01T10073 |

Pairwise alignment (Biopython PairwiseAligner, BLOSUM62, gap open −11, extend −1): global identity 16.2% over 452 aligned columns; best local block 55 aa at 23.6% identity (A 291-346 / B 234-289). Both proteins are annotated with DUF6590/PF20233 (UniProt snapshots `data/uniprot_A0A0E0RS31.json`, `data/uniprot_I1RW29.json`), but I1RW29 is a **distant** paralog (the second DUF6590 copy in the same genome) rather than a close homolog; in this package 'paralog' means that gene-swap control. A0A0E0RS31 additionally carries low-complexity/polar/acidic annotations (70–84, 100–120, 126–135, 209–220 in UniProt).

### 2.4 Template-free status and structure background

- Both **A0A0E0RS31** and **I1RW29** have AlphaFold DB models (AF-A0A0E0RS31-F1, AF-I1RW29-F1; v6) and InterPro PF20233 lists 0 experimental structures (as checked in the 5th-wave scouting). The original post reports no structural model. None of these were used here: all AF3 inputs set `useStructureTemplate: false`, no output folder contains a `templates/` directory, and **15/15 mmCIF files have 0 `_ma_template` rows**.
- The predicted fold (MazF-like) is not tested here beyond the AF3 models of the present sequences; the AF3 RNA-binding interface confidence is low in all conditions (see §3).

### 2.5 AF3 input design (4 inputs; 3 executed, 1 NOT EXECUTED)

All inputs: `dialect: alphafoldserver`, `version: 3`, top-level 1-element list, single string `modelSeeds`, `useStructureTemplate: false`, name/stem `[A-Za-z0-9_]+`, one protein chain + one RNA chain (`rnaSequence`). The packaged JSONs are byte-identical (object-level equality) to the submitted `job_request.json` files.

| Key | Seed | File | Protein + RNA → tokens | Design | Status |
| :-: | ---: | --- | --- | --- | --- |
| **N** | 186001 | `af3_186_A0A0E0RS31_nativeRNA.json` | 425 + 15 → **440** | A0A0E0RS31 (425 aa) + native RNA AUAUAUACGUUCCUC (AU|ACGUU at nt 5-11) | **EXECUTED** (`af3_nativeRNA/`) |
| **S** | 186002 | `af3_186_A0A0E0RS31_shufRNA.json` | 425 + 15 → **440** | A0A0E0RS31 (425 aa) + composition-matched shuffled RNA CAUUCUAAUCUCAUG | **EXECUTED** (`af3_shufRNA/`) |
| **P** | 186003 | `af3_186_I1RW29_nativeRNA.json` | 364 + 15 → **379** | I1RW29 paralog (364 aa, its own downstream region lacks the motif) + native RNA | **EXECUTED** (`af3_I1RW29_nativeRNA/`) |
| — | 186004 | `inputs/not_executed/af3_186_A0A0E0RS31_1ntmutRNA.json` | 440 | 1ntmutRNA (C8→G8) — A0A0E0RS31 + variant RNA | **NOT EXECUTED** (0 models) |

Output chain order equals the submitted order in all three jobs: **A = protein** (425 aa / 364 aa), **B = 15-nt RNA**; no AF3 chain rearrangement.

## 3. Phase 2 — AF3 3 conditions × 5 models = 15 models (all template-free)

### 3.1 Chain verification and template-free status

Every model was verified from its output mmCIF and full-data JSON (not assumed from the input order): **chain A** CA sequence = the exact input protein sequence (425 aa A0A0E0RS31; 364 aa I1RW29); **chain B** P sequence = the exact 15-nt RNA design (`AUAUAUACGUUCCUC` or `CAUUCUAAUCUCAUG`); token counts A = 425 (native, shuf) / 364 (paralog), B = 15 (440 / 379 tokens); heavy-atom counts A = 3,375 / 2,912, B = 312; full-data `token_chain_ids`/`atom_chain_ids` counts equal the mmCIF counts; summary `chain_ids` = `["A","B"]` and `chain_pair_iptm[0][1]` = `iptm` in all 15 models. The full-data PAE minimum A→B agrees with the summary `chain_pair_pae_min` within ±0.05 Å (full-data PAE matrix stored at 0.1 Å; summary at 2 decimals). The mmCIF `B_iso_or_equiv` pLDDT and the full-data `atom_plddts` agree within 0.10 (mean ≈0.012; rounding); all pLDDT metrics below use the mmCIF values. Template-free: 3/3 job requests `useStructureTemplate: false`, 0 `templates/` directories, 0 `_ma_template` rows in 15/15 mmCIF.

### 3.2 Condition summary — the double reversal

**Table 1.** Per-condition ranges (5 models), medians and the key counts. `min PAE A→B` is from the full-data PAE matrix (0.1 Å resolution); `RNA pLDDT` = all-atom mean over 15 nt; `contacts < 3.5 Å` = protein–RNA heavy-atom atom pairs.

| Metric (5-model range) | **N** native RNA | **S** shufRNA | **P** paralog I1RW29 + native RNA |
| --- | ---: | ---: | ---: |
| ipTM (chain-pair A–B) | 0.19–0.42 (med 0.23) | 0.18–0.45 (med 0.40) | 0.36–0.48 (med 0.43) |
| pTM | 0.44–0.44 (med 0.44) | 0.43–0.45 (med 0.44) | 0.57–0.59 (med 0.58) |
| min PAE A→B (Å, lower better) | 8.6–15.9 (med 15.5) | 9.0–17.8 (med 9.4) | 5.6–8.5 (med 7.2) |
| median PAE A→B (Å, lower better) | 29.1–30.6 (med 30.5) | 29.5–30.6 (med 30.4) | 18.3–20.6 (med 19.5) |
| median within-protein PAE (Å) | 30.4–30.9 (med 30.8) | 30.5–30.9 (med 30.7) | 20.6–22.2 (med 21.6) |
| protein Cα pLDDT | 66.92–67.99 (med 67.17) | 67.44–68.08 (med 67.77) | 70.00–70.93 (med 70.62) |
| RNA all-atom pLDDT | 23.48–34.12 (med 27.63) | 24.25–36.55 (med 34.39) | 27.10–38.15 (med 33.86) |
| protein–RNA atom pairs < 3.5 Å | 31–87 (med 36) | 0–126 (med 85) | 108–201 (med 154) |
| protein–RNA atom pairs < 2.0 Å | 0–4 (med 0) | 0–13 (med 1) | 5–26 (med 8) |
| minimum protein–RNA distance (Å) | 1.55–2.38 (med 2.01) | 1.15–3.66 (med 1.76) | 0.76–1.64 (med 0.97) |
| ranking_score | 0.51–0.69 (med 0.54) | 0.50–0.72 (med 0.67) | 0.50–0.60 (med 0.57) |
| fraction_disordered | 0.53–0.53 (med 0.53) | 0.53–0.54 (med 0.53) | 0.20–0.23 (med 0.22) |
| models ipTM ≥ 0.40 | 1/5 | 3/5 | 3/5 |
| models min PAE A→B ≤ 10.0 Å | 1/5 | 3/5 | 5/5 |
| models with ≥ 100 contact pairs < 3.5 Å | 0/5 | 1/5 | 5/5 |
| models with any pair < 2.0 Å | 2/5 | 3/5 | 5/5 |

**Reversal 1 — native motif RNA vs composition-matched shuffle.** The motif-bearing native RNA does not bind or fold A0A0E0RS31 better than the shuffled RNA of identical composition (A4 U6 C4 G1): ipTM medians 0.23 vs 0.40 (1/5 vs 3/5 models ≥ 0.40), RNA pLDDT medians 27.6 vs 34.4, minimum PAE A→B medians 15.5 vs 9.4 Å (≤ 9.4 Å in 3/5 shufRNA models), < 3.5 Å contact medians 36 vs 85 (4/5 shufRNA models 83–126 vs native 31–87). In the formal 5-vs-5 comparison **no metric of 29 separates native from shufRNA** (all ranges overlap; the shufRNA range includes a collapsed model m4 with ipTM 0.18, min PAE 17.8 Å and 0 contacts). The reversal is therefore distributional (medians, count ≥ 0.40, top model) rather than a complete 5-vs-5 separation — stated as such.

**Reversal 2 — motif-absent paralog I1RW29 binds the native RNA better than A0A0E0RS31 (5/5).** I1RW29 (the other DUF6590 copy, whose own downstream region has no motif) co-folded with the same native RNA gives minimum PAE A→B 5.6–8.5 Å vs native 8.6–15.9 Å — **complete 5-vs-5 separation (25/25 cross pairs)**, median PAE A→B 18.3–20.6 vs 29.1–30.6 Å (≈ −10 Å), < 3.5 Å contacts 108–201 vs 31–87 (complete 5-vs-5 separation, 25/25; 5/5 paralog models ≥ 100), pTM 0.57–0.59 vs 0.44–0.44 (25/25), protein Cα pLDDT 70.00–70.93 vs 66.92–67.99 (25/25), ipTM 0.36–0.48 vs 0.19–0.42 (paralog higher in 23/25 cross pairs). Of 29 compared metrics, **17 show complete 5-vs-5 separation**, all in favour of the paralog on interface metrics (with pTM, PAE, contacts, pLDDT; the exception is DUF-domain pLDDT, where native is slightly higher — see Appendix A). The direction is the opposite of a motif-specific recognition model: the protein that contains the motif downstream of its own gene does not bind the motif RNA better than its motif-free paralog.

**Full comparison summary.** `comparisons.native_vs_shuf`: complete separation 0/29. `comparisons.native_vs_paralog`: 17/29. `comparisons.shuf_vs_paralog`: 12/29. Exact permutation p for a complete separation under exchangeability = 1/252 one-sided (2/252 two-sided). Models are pseudo-replicates (one seed per condition), so this is descriptive, not a biological replicate test.

### 3.3 Contact topology (secondary)

For the native 15-mer, nucleotide positions 5–11 carry the AUACGUU motif and the scissile-bond region is nt 6–7 (U6|A7). Among < 3.5 Å heavy-atom pairs, native A0A0E0RS31 contacts at nt 5–11: 0–56 pairs per model (median 2; 33% of its < 3.5 Å pairs on average; scissile nt 6–7 contacts 0 median, > 0 in 1/5 models). For the paralog I1RW29 + native RNA: nt 5–11 contacts 85–158 (median 96; mean 77%), scissile nt 6–7 contacts 35–78 (median 47; > 0 in 5/5 models). shufRNA has a different sequence, so “nt 5–11” for shuf is only a positional window; its contacts are recorded in `results/contacts_per_nucleotide_15.csv`.

Domain placement: DUF6590 is the stable folded core (mean pLDDT 92.76–93.06 in the 425-aa protein; 90.86–91.79 in I1RW29) whereas the remaining A0A0E0RS31 segments are low-confidence (49.95–51.43); contacts in the native condition lie mostly in DUF6590 (40 pairs per model vs outside 5), while the paralog uses both DUF6590 (96) and non-domain (55) regions. These are observations from a 15-nt RNA and single-seed models, not a mechanism.

### 3.4 `has_clash = 0.0` vs recomputed < 2.0 Å overlaps — contradiction in 10/15 models

**Table 2.** AF3 summary flag vs recomputed protein–RNA heavy-atom overlaps per condition (linear heavy-atom pairs, no vdW-radius adjustment).

| Condition | has_clash = 0 | models with min dist < 2.0 Å | models with min dist < 1.5 Å | pairs < 2.0 Å (sum) | pairs < 1.5 Å (sum) | min distance range (Å) | pairs per model |
| --- | :-: | :-: | :-: | ---: | ---: | --- | :-: |
| native | 5/5 | 2/5 | 0/5 | 7 | 0 | 1.55–2.38 | 0–4 |
| shufRNA | 5/5 | 3/5 | 1/5 | 16 | 2 | 1.15–3.66 | 0–13 |
| paralog | 5/5 | 5/5 | 4/5 | 55 | 25 | 0.76–1.64 | 5–26 |
| **Total** | **15/15** | **10/15** | **5/15** | **78** | **27** | **0.76** | **0–26** |

Top overlap residues (all < 2.0 Å atom pairs): res 218 (18 pairs), res 42 (17 pairs), res 279 (9 pairs), res 240 (6 pairs), res 242 (4 pairs), res 44 (2 pairs), res 53 (2 pairs), res 161 (2 pairs), res 280 (2 pairs), res 314 (2 pairs), res 326 (2 pairs), res 330 (2 pairs). Examples: paralog m1 42 PHE CD2 - nt4 U P 0.76 Å; paralog m1 218 ARG NH2 - nt8 C O2 0.87 Å; paralog m0 218 ARG NH1 - nt8 C O2' 0.96 Å; paralog m2 218 ARG NH2 - nt10 U OP2 0.97 Å; shuf m1 279 SER CB - nt10 C O2 1.15 Å; native m0 419 HIS CD2 - nt15 C O3' 1.55 Å; native m3 281 VAL CG2 - nt10 U O2 1.72 Å. The `has_clash` summary flag is 0.0 in all 15/15 models and does not detect these overlaps; the complete pair list is `results/clashes_15.csv` (78 rows).

### 3.5 `ranking_score` inversion — the best-interface condition ranks last

**Table 3.** AF3 `ranking_score` per model.

| Condition | m0 | m1 | m2 | m3 | m4 | max | fraction_disordered |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| native | 0.69 | 0.55 | 0.54 | 0.52 | 0.51 | **0.69** | 0.53–0.53 |
| shufRNA | 0.72 | 0.69 | 0.67 | 0.61 | 0.50 | **0.72** | 0.53–0.54 |
| paralog | 0.60 | 0.60 | 0.57 | 0.53 | 0.50 | **0.60** | 0.20–0.23 |

The highest `ranking_score` among all 15 models is **shufRNA m0 (0.72)**, above native m0 (0.69) and paralog m0 (0.60). Yet the paralog has the best interface metrics in every model (ipTM 0.36–0.48, min PAE 5.6–8.5 Å, 108–201 contacts). The cause is `fraction_disordered`: 0.53 in all 10 A0A0E0RS31 models vs 0.20–0.23 in the five I1RW29 models. Across all 15 summaries, `ranking_score` is reproduced by **`0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered`** with max |residual| 0.007 (two-decimal inputs), so the +0.5 weight on fraction_disordered gives A0A0E0RS31 models a ≈+0.15–0.17 ranking advantage that outweighs the paralog's higher interface confidence. Ranking-based model selection would pick a shuffled-RNA complex (shufRNA m0) and would rank the best-interface paralog models last.

### 3.6 Figures

- Figure 1 — `figures/fig1_design_and_sequence.png`: sequence provenance (HG970332.2 coordinates, 15-nt RNA design), protein architecture (DUF6590, disordered regions, paralog), AF3 input panel, verification summary.
- Figure 2 — `figures/fig2_double_reversal_15models.png`: 15-model scatter + range for ipTM, min PAE A→B, RNA pLDDT and < 3.5 Å contacts (4 panels).
- Figure 3 — `figures/fig3_clash_and_ranking_trap.png`: `has_clash = 0.0` vs recomputed < 2.0 Å overlaps (A), `ranking_score` inversion (B), and the +0.5·fraction_disordered decomposition (C).

## 4. Discussion and honest interpretation

1. **Sequence provenance is confirmed.** The HG970332.2 complement-strand sequence places the DNA motif ATACGTT (RNA AUACGUU) 93 nt downstream of the A0A0E0RS31 stop codon (motif start at the 94th base after the stop; minus strand 6,119,823–6,119,817), and the 15-nt RNA AUAUAUACGUUCCUC faithfully matches the genomic extract. The same-genome DUF6590 paralog I1RW29 has no ATACGTT/ACGUU in its 741-nt downstream window. This confirms the sequence-level premise of the conjecture's structural test; it does not confirm cleavage.
2. **No native-motif preference is detected.** If A0A0E0RS31 recognised AUACGUU specifically, the native RNA should outperform a composition-identical shuffle. Instead the native condition is the weakest by median ipTM (0.23), RNA pLDDT (27.6), minimum PAE (15.5 Å) and contact count (median 36), while the shuffle is at least as good (medians 0.40 / 34.4 / 9.4 Å / 85; 3/5 models ≥ 0.40 ipTM vs 1/5). With one seed per condition and an uneven shuffle (m4 collapsed), no single metric reaches complete 5-vs-5 separation — the honest statement is “native is not better than shuffle; the distribution leans to shuffle”.
3. **The motif-absent paralog binds the native RNA better (5/5).** I1RW29 + native RNA beats A0A0E0RS31 + native RNA on min PAE A→B (complete separation 25/25), median PAE A→B (−10 Å), < 3.5 Å contacts (complete separation 25/25; 108–201 vs 31–87), pTM and protein pLDDT; ipTM is higher in 23/25 cross pairs. The juror that lacks the downstream motif is the better binder of the motif RNA in these models. This is the opposite direction to motif-based self-recognition (it could reflect better-folded DUF6590 interface residues, or a 15-nt RNA too short to capture specificity — see §5).
4. **Two AF3 summary artefacts are reproduced and explained.** (i) `has_clash = 0.0` in 15/15 models coexists with 78 protein–RNA heavy-atom pairs < 2.0 Å in 10/15 models (native 2/5, shufRNA 3/5, paralog 5/5; 27 pairs < 1.5 Å; minimum 0.76 Å). (ii) `ranking_score` puts the best-interface condition (paralog) last and selects shufRNA m0 first; the empirical identity `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered` (all 15 within 0.007) explains the inversion through the 0.53 vs 0.20–0.23 fraction_disordered difference.
5. **What would change the interpretation.** A protein-only apo baseline, a 1-nt variant RNA (prepared, not executed), longer RNA (e.g. 20–30 nt), a second seed per condition, and the second DUF6590 (I1RW29) vs native-protein swap with the shuffled RNA would test whether the paralog advantage is a general RNA-binding property rather than a motif-specific one. Wet-lab binding and cleavage (or the published RNA-seq statistics) remain the domain of experiment.

## 5. Limitations and self-refutation

1. **Single seed per condition** — 5 models per condition are pseudo-replicates; exact permutation statements (1/252) assume exchangeability and are descriptive only.
2. **Short RNA** — 15 nt (4-nt flanks); the original motif is 7 nt (AU|ACGUU); a longer RNA, a structured context, or the full mRNA segment could change binding.
3. **No protein-only apo, no RNA-only, no second seed, no 1ntmutRNA** — the prepared 1-nt variant control (AUAUAUAGGUUCCUC, seed 186004) was NOT EXECUTED.
4. **Original RNA-seq statistics were not recomputed** — junction counts (1,181 / 406 / 278 / 246), 5′-end enrichment (87/204), ortholog retention (248 vs 52.8), genus counts (31/54) are quoted as background only.
5. **Prior-audit search is scoped** — 5th-wave scouting indexes only; GitHub code search unauthenticated 401 (unverified); no priority claim.
6. **Paralog definition** — I1RW29 is the second DUF6590/PF20233 copy in *F. graminearum* PH-1 but is a distant sequence relative (global identity 16.2%; best local block 55 aa 23.6%); it is a gene-swap control, not a close homolog.
7. **AF3 does not measure affinity or catalysis** — a negative structural readout does not refute the conjecture, and a positive one would not prove binding; no wet-lab data; not peer reviewed; public preprint v1.0.0 (Version DOI [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266); Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265)).
8. **Structural prediction only** — the AF3 models do not test the MazF-like active-site geometry or RNA cleavage; the DUF6590 ‘MazF-like fold’ statement is the conjecture's own prediction.

## 6. Reproducibility and file map

- **Package:** `publish/conj186-auacguu-rna-audit/` — public preprint: GitHub [jacobach5025-blip/conj186-auacguu-rna-audit](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit), Release v1.0.0 (id 500668240); Zenodo v1.0.0 Version DOI [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266) (Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265); record [25713266](https://zenodo.org/records/25713266)).

```bash
cd publish/conj186-auacguu-rna-audit
python3 scripts/01_analyze_15models.py --af3-root ../../research/conjecture-186
python3 scripts/02_make_fig1_design_and_sequence.py
python3 scripts/03_make_fig2_double_reversal.py
python3 scripts/04_make_fig3_clash_and_ranking_trap.py
CONJ186_UPDATE_TS="2026-12-28 18:55 KST" python3 scripts/05_write_manuscript_md.py
CONJ186_UPDATE_TS="2026-12-28 18:55 KST" python3 scripts/06_build_ko_pdf.py
python3 scripts/07_verify_package.py --write-manifest
```

| Path | Content |
| --- | --- |
| `results/summary_metrics.json` | all per-model values, ranges/medians, comparisons, clash analysis, ranking inversion, contact topology, provenance, input checks |
| `results/models_15.csv` | 15-model table |
| `results/clashes_15.csv` | one row per protein–RNA heavy-atom pair < 2.0 Å (78 rows) |
| `results/clashes_summary_15.csv` | per-model clash counts / minimum distance |
| `results/contacts_per_nucleotide_15.csv` | per model × RNA nucleotide (225 rows): < 3.5 Å contacts, minimum distance |
| `results/sha256_manifest.txt` | SHA-256 manifest of every package file (except .git and the manifest) |
| `inputs/` | 3 executed AF3 JSONs + metadata, FASTA, `EXECUTION_STATUS.json`, `not_executed/` 1ntmutRNA JSON |
| `data/` | conjecture page snapshot, UniProt snapshots, HG970332/HG970333 downstream FASTA windows |
| `docs/` | sequence provenance and prior-work scope notes |
| `figures/` | 3 figures, 300 dpi PNG + PDF |
| `scripts/` | 7 reproduction/verification scripts + README |

## 7. References

1. Anthropic — *Claude Conjectures — Conjecture #186: Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/186> (content_sha256 `21c08e1e573ff90a051c82ade38ff0f669894cf0a5a994ea1c0f7740e9ef9fe3`).
2. Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI 10.5281/zenodo.25705161).
3. Gilboda (@gilboda1), Ph.D. — *#186 DUF6590 × AU|ACGUU 7-nt RNA — sequence provenance and scope note*, 2026-12-28, `docs/sequence_provenance_2026-12-28.md`.
4. Abramson, J. et al. — *Accurate structure prediction of biomolecular interactions with AlphaFold 3*, Nature 630, 493–500 (2024).
5. Google DeepMind — AlphaFold Server Output Terms of Use, `terms_of_use.md`, <https://alphafoldserver.com/output-terms>.
6. UniProt — A0A0E0RS31 (A0A0E0RS31_GIBZE, 425 aa) and I1RW29 (I1RW29_GIBZE, 364 aa), TrEMBL entries; snapshots `data/uniprot_*.json`.
7. EMBL/ENA — *Fusarium graminearum* chromosome 1 HG970332.2 (A0A0E0RS31 gene complement 6,119,917..6,120,253) and chromosome 2 HG970333.1 (I1RW29 gene complement 1,566,139..1,567,233).
8. Pfam — PF20233 `DUF6590`; InterPro IPR046497.
9. Masuda & Inouye 2017, Toxins — review of sequence-specific endoribonuclease toxins (MazF-hw cleaves UU^ACUCA) (as cited in the conjecture).

## Appendix A. Per-model table (15 models)

| Cond | m | seed | ipTM | pTM | rank | has_clash | fd | Cα pLDDT | RNA pLDDT | min PAE A→B | med PAE A→B | <3.5 Å | <2.0 Å | min dist | DUF pLDDT | non-DUF pLDDT | motif nt 5–11 <3.5 Å | scissile nt 6–7 |
| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| N | 0 | 186001 | 0.42 | 0.44 | 0.69 | 0.0 | 0.53 | 67.45 | 34.12 | 8.6 | 29.1 | 87 | 4 | 1.55 | 93.01 | 50.63 | 56 | 6 |
| N | 1 | 186001 | 0.24 | 0.44 | 0.55 | 0.0 | 0.53 | 66.92 | 27.73 | 15.2 | 30.5 | 31 | 0 | 2.38 | 92.76 | 49.95 | 2 | 0 |
| N | 2 | 186001 | 0.23 | 0.44 | 0.54 | 0.0 | 0.53 | 67.99 | 25.82 | 15.5 | 30.5 | 33 | 0 | 2.01 | 92.93 | 51.43 | 0 | 0 |
| N | 3 | 186001 | 0.21 | 0.44 | 0.52 | 0.0 | 0.53 | 67.17 | 27.63 | 15.9 | 30.6 | 37 | 3 | 1.72 | 92.91 | 50.32 | 35 | 0 |
| N | 4 | 186001 | 0.19 | 0.44 | 0.51 | 0.0 | 0.53 | 67.12 | 23.48 | 15.9 | 30.5 | 36 | 0 | 2.03 | 93.06 | 50.08 | 0 | 0 |
| S | 0 | 186002 | 0.45 | 0.45 | 0.72 | 0.0 | 0.53 | 67.83 | 36.55 | 9.0 | 29.5 | 95 | 1 | 1.76 | 92.53 | 51.25 | 91 | 43 |
| S | 1 | 186002 | 0.42 | 0.44 | 0.69 | 0.0 | 0.53 | 68.08 | 34.39 | 9.4 | 30.5 | 126 | 13 | 1.15 | 92.53 | 51.64 | 120 | 64 |
| S | 2 | 186002 | 0.40 | 0.44 | 0.67 | 0.0 | 0.53 | 67.77 | 34.85 | 9.2 | 30.0 | 85 | 0 | 2.26 | 92.76 | 51.12 | 80 | 16 |
| S | 3 | 186002 | 0.32 | 0.44 | 0.61 | 0.0 | 0.54 | 67.44 | 30.93 | 11.8 | 30.6 | 83 | 2 | 1.53 | 92.42 | 50.79 | 83 | 32 |
| S | 4 | 186002 | 0.18 | 0.43 | 0.50 | 0.0 | 0.53 | 67.76 | 24.25 | 17.8 | 30.4 | 0 | 0 | 3.66 | 92.26 | 51.32 | 0 | 0 |
| P | 0 | 186003 | 0.48 | 0.59 | 0.60 | 0.0 | 0.21 | 70.62 | 36.42 | 5.6 | 18.7 | 154 | 6 | 0.96 | 91.79 | 59.54 | 85 | 45 |
| P | 1 | 186003 | 0.46 | 0.58 | 0.60 | 0.0 | 0.23 | 70.18 | 38.15 | 6.6 | 18.3 | 201 | 26 | 0.76 | 91.44 | 59.09 | 138 | 55 |
| P | 2 | 186003 | 0.43 | 0.58 | 0.57 | 0.0 | 0.22 | 70.77 | 33.86 | 7.2 | 19.5 | 185 | 8 | 0.97 | 91.64 | 59.75 | 158 | 78 |
| P | 3 | 186003 | 0.37 | 0.57 | 0.53 | 0.0 | 0.23 | 70.00 | 31.25 | 8.0 | 20.3 | 108 | 5 | 1.64 | 90.86 | 59.01 | 96 | 47 |
| P | 4 | 186003 | 0.36 | 0.59 | 0.50 | 0.0 | 0.20 | 70.93 | 27.10 | 8.5 | 20.6 | 108 | 10 | 1.15 | 90.91 | 60.18 | 92 | 35 |

S = shufRNA; N = native; P = paralog. fd = fraction_disordered. `motif nt 5–11` and `scissile nt 6–7` are positions in the native 15-mer (for shufRNA these columns are the same positions in the shuffled 15-mer, not a motif). Contact columns are protein–RNA heavy-atom atom pairs.

## Appendix B. Claim-by-claim verdict table

| # | Claim / check | Test | Result | Verdict |
| --- | --- | --- | --- | --- |
| B1 | Motif is 93 nt downstream of the A0A0E0RS31 stop | HG970332.2 rc sequence check | ATACGTT at 6,119,823–6,119,817; start = 94th base after stop | **confirmed** |
| B2 | Paralogs I1RW29 lacks the motif downstream | HG970333.1 741-nt window | no ATACGTT / no ACGUU | **confirmed** |
| B3 | Prior independent audits | DataCite/Zenodo/GitHub/EPMC/OpenAlex/Crossref/hubs/web | 0 (scoped); GitHub code 401 unverified | **0 teams (scoped)** |
| B4 | Template circularity | useStructureTemplate / templates / _ma_template | false 3/3; 0 dirs; 0 rows in 15/15 | **none** |
| B5 | Native motif RNA is preferred over shuffle | ipTM, PAE, pLDDT, contacts | native worse by median; 0/29 metrics separate 5-vs-5 | **not supported** |
| B6 | A0A0E0RS31 binds its motif RNA better than the motif-absent paralog | native vs paralog | paralog better 25/25 on min PAE & contacts; 17/29 metrics separate | **reversed** |
| B7 | `has_clash = 0.0` means a clash-free model | heavy-atom distance recomputation | 78 pairs <2.0 Å in 10/15 models; 27 <1.5 Å; min 0.76 Å | **contradicted** |
| B8 | `ranking_score` picks the best model | 15-model ranking | shufRNA m0 0.72 > native 0.69 > paralog 0.60; +0.5·fd explains | **inverted** |
| B9 | DUF6590 is the AU|ACGUU nuclease (in vivo) | — | no wet-lab; original RNA-seq not recomputed; 1ntmut control not run | **untested** |

## Appendix C. Terminology and coordinates

- **native (N)** — A0A0E0RS31 + 15-nt RNA AUAUAUACGUUCCUC (seed 186001); **shufRNA (S)** — A0A0E0RS31 + CAUUCUAAUCUCAUG (seed 186002); **paralog (P)** — I1RW29 + native RNA (seed 186003); **1ntmut** — A0A0E0RS31 + AUAUAUAGGUUCCUC (C8→G8; seed 186004; NOT EXECUTED).
- **RNA coordinates** — positions 1–15 in the 15-nt RNA; positions 5–11 = AUACGUU (native); cleavage bond U6|A7 = U2|A3 of AU|ACGUU = between genomic minus-strand coordinates 6,119,822 and 6,119,821.
- **Genomic coordinates** — HG970332.2 (plus strand) stop codon 6,119,917–6,119,919; motif minus strand 6,119,823–6,119,817; 15-nt window 6,119,827–6,119,813; 93 nt between stop-codon end and motif start. Downstream window 6,119,400–6,119,920 (521 nt plus strand; reverse-complemented for the gene direction).
- **DUF6590** — Pfam PF20233 / InterPro IPR046497; domain boundaries 259–403 (A0A0E0RS31) and 204–291 (I1RW29).
- **ipTM / pTM / PAE / pLDDT** — AlphaFold 3 interface predicted TM-score, predicted TM-score, predicted aligned error (Å; minimum and median reported; full-data PAE matrix is at 0.1 Å resolution), per-atom confidence 0–100.
- **fraction_disordered** — AF3 summary field; 0.53 in all 10 A0A0E0RS31 models and 0.20–0.23 in the five I1RW29 models.
- **complete separation** — the two 5-model ranges do not overlap; exact permutation probability 1/252 one-sided under exchangeability.
- **pLDDT agreement** — mmCIF `B_iso_or_equiv` vs full-data `atom_plddts` max |diff| 0.10 (rounding); metrics use the mmCIF values.

*Updated: 2026-12-28 19:14 KST · 업데이트: 2026-12-28 19:14 KST · Version 1.0.0 · published preprint (Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561*

