# Independent computational audit of Claude Conjecture #186 — a fungal DUF6590 (MazF-like) candidate nuclease for the AU|ACGUU mRNA cleavage motif: a three-condition, 15-model AlphaFold 3 template-free test (native motif RNA vs composition-matched shuffled RNA vs motif-absent paralog I1RW29 exchange) — v1.3.0 supplement: AF3 2×2 factorial follow-up (5 jobs, 25 models) — v1.4.0 supplement: dinucleotide-matched S2/S3 control RNAs and I1RW29 × shufRNA seed-186003 replicate (5 jobs, 25 models) — v1.5.0 supplement: 2×2×2 seed-186003 completion (4 jobs, 20 new models; 85 unique models) — seed-186005 addendum: A0A0E0RS31 × {S2, S3} (2 jobs, 10 new models; 95 unique models)

**Updated:** 2026-12-30 20:20 KST · **업데이트: 2026-12-30 20:20 KST** · **Version 1.5.0 — supplement (GitHub main v1.5.0 (commits 2371271 → 8699d4b; seed-186005 addendum 8699d4b); Release v1.0.0 and existing DOI unchanged; no v1.5.0 Release or Zenodo record)** · **Published record: v1.0.0 (Release v1.0.0 · Zenodo record 25713266)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266)** · **Concept DOI: [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265)**

**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)

**DOI:** [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265); Zenodo record <https://zenodo.org/records/25713266>)

**Status:** public preprint v1.0.0 — GitHub [jacobach5025-blip/conj186-auacguu-rna-audit](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit), Release `v1.0.0` (id 500668240); Zenodo record [25713266](https://zenodo.org/records/25713266) (v1.0.0). **v1.5.0 supplement (2026-12-30 20:20 KST; GitHub main v1.5.0 (commits 2371271 → 8699d4b); Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.5.0 Release or Zenodo record):** adds the 2026-12-30 AF3 2×2×2 seed-186003 completion (4 jobs × 5 models = 20 new models, all template-free, `has_clash = 0.0` in 20/20): S2/S3 × A0A0E0RS31/I1RW29 at seed 186003. Across two AF3 seeds the S3 − S2 ranking reverses between proteins (A0A0E0RS31 +0.120/+0.220; I1RW29 −0.100/−0.050); median pair-ipTM interaction contrasts +0.220 (186001) and +0.270 (186003), positive in 625/625 single-deletion combinations per seed (PAE A→B DiD −2.45 / −3.75 Å, 625/625 negative); the apparent +0.05 seed strengthening is rejected by the 5⁸ = 390,625 single-deletion combination check (min −0.030, max +0.200; 379,985 positive, 2,560 tie, 8,080 negative). S2/S3 conserve CGU in 660/660 (12/12) and create UCGU and UACC (3/3); S3 internal 3-bp stem (ViennaRNA 1.2189%). New results are in **Supplement S3** and Appendix F, machine-readable in `results/summary_metrics.json → v15_2x2x2_supplement` and `results/v150_2x2x2_summary.json`, with Figure 6 (`figures/fig6_v150_2x2x2_reversal.png`). 65 existing + 20 new = 85 unique models; 40 in the balanced 2×2×2 core. **seed-186005 addendum (2026-12-30 20:20 KST; GitHub main v1.5.0 (commit 8699d4b); Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no new tag, Release or Zenodo record):** adds A0A0E0RS31 × {S2, S3} at seed 186005 (2 jobs × 5 models = 10 new models, all template-free, `has_clash = 0.0` in 10/10; 85 + 10 = 95 unique models, 19 jobs × 5): median ipTM S2 0.320 (range 0.270–0.470; PAE A→B min 8.20 Å) and S3 0.630 (0.560–0.740; PAE 3.80 Å), Δ(S3 − S2) +0.310 → three-seed Δ +0.120/+0.220/+0.310; effective n = 3 seeds (native not run at seed 186005; exact two-sided sign test for 3/3 positive p=0.25), the wider gap driven by the S2 drop (0.420 → 0.320 vs S3 0.640 → 0.630), ipTM 0.6–0.8 gray zone, `ranking_score` contains 0.8·ipTM; the S3-only G·U wobble 3-bp stem candidate (U2–A11, A3–U10, U4–G9; 4-nt loop; ViennaRNA 1.2189% cited) remains uncontrolled; local <2.0 Å overlaps in 9/10 models (30 pairs; 5 pairs <1.5 Å; min 0.83 Å) despite `has_clash = 0.0`; no claims about binding affinity, new motif discovery, DUF6590 catalytic activity or refuting the original #186 hypothesis. Recorded in README §2.9, docs/v150_seed186005_supplement_2026-12-30.md and `results/v150_seed186005_summary.json`. **v1.4.0 supplement (2026-12-30 20:20 KST; GitHub main v1.4.0 (commit 0e701e5); Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.4.0 Release or Zenodo record):** adds the evening 2026-12-29 AF3 follow-up (5 jobs × 5 models = 25 further models, all template-free, `has_clash = 0.0` in 25/25): dinucleotide-matched control RNAs S2 (`AUAUAUCGUUACCUC`) and S3 (`AUAUUAUCGUACCUC`) with A0A0E0RS31 and I1RW29 (seed 186001) and the I1RW29 × shufRNA seed-186003 replicate. Every control scores above the seed-matched native RNA for A0A0E0RS31 (ΔipTM +0.200 to +0.320; cross pairs 23/25 for S2, 25/25 for S3); for I1RW29 shufRNA seed 186003 is a tie with the v1.2.0 native-186003 reference (0.430 vs 0.420, ΔipTM −0.010; correction ① of the independent 95-model audit), so the I1RW29 reversal replicates at seed 186001 but not at seed 186003 (partial replication). S2/S3 test the necessity of the full AUACGUU motif only (UCGU and UACC created; CGU conserved in 12/12 constraint-satisfying sequences; S3 carries an internal 3-bp stem U2–A11/A3–U10/U4–G9); free-RNA ViennaRNA 2.8.0 (37 °C) gives MFE 0.00 kcal/mol and ≥96.6% unpaired for all four RNAs. New results are in **Supplement S2** and Appendix E, machine-readable in `results/summary_metrics.json → v14_dinuc_controls_supplement` and `results/v140_controls_summary.json`, with Figure 5 (`figures/fig5_v140_dinuc_controls.png`). **v1.3.0 supplement (2026-12-30 20:20 KST; fast-forwarded to GitHub main as v1.3.0 (e99a281); Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.3.0 Release or Zenodo record):** adds the 2026-12-29 AF3 2×2 factorial follow-up (2 proteins × 2 RNAs; 5 jobs × 5 models = 25 further models, all template-free, `has_clash = 0.0` in 25/25): A0A0E0RS31 × native RNA (seed 186003), A0A0E0RS31 × shufRNA (seeds 186001, 186003), I1RW29 × native RNA (seed 186001) and I1RW29 × shufRNA (seed 186001), completing the fourth cell of the 2×2 design. The v1.2.0 core text, tables and 15-model numbers below are unchanged; the new results are in **Supplement S1** and Appendix D at the end, machine-readable in `results/summary_metrics.json → v13_2x2_supplement` and `results/v130_2x2_summary.json`, with Figure 4 (`figures/fig4_v130_2x2_25models.png`). Judge them as descriptive only (the 5 models per job are diffusion samples from one seed = pseudo-replicates; no inferential statistics are reported), and with the single-shufRNA-sequence limitation (CAUUCUAAUCUCAUG): the results do not support selective recognition of the AUACGUU motif — they are negative/refuting evidence for sequence-specific AUACGUU recognition in this AF3 setup (consistent with non-specific or composition-like binding) but do not reach the stage of refuting biological sequence-specific recognition itself. Single-shufRNA caveats: CAUUCUAAUCUCAUG has a terminal 3-bp Watson–Crick reverse complement (C1–G15, A2–U14, U3–A13; 50,400/3,153,150 = 1.60% of same-composition sequences, a post-hoc feature frequency, not a significance probability) that could form a 3-bp terminal stem (shufRNA self-structure effect). **v1.2.0 revision (2026-12-30 20:20 KST; retained as the core text below; GitHub main 2011dc47; Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.2.0 Release or Zenodo record):** figures 2 and 3 regenerated with neutral interface-prediction-confidence and global-clash-threshold wording, and `MANUSCRIPT_KO.pdf` rebuilt with the regenerated figures; original-conjecture limits separated from what this audit can test; 17/29 directional breakdown (paralog higher 14, native higher 2 — DUF-domain pLDDT and <2.0 Å overlap count — nondirectional 1) and the 12/12 shuf-vs-paralog subset highlighted; `fraction_disordered` corrected to 0.53 in 9 models and 0.54 in 1 model (shufRNA m3); ranking reported with top/median/mean side by side (paralog 3rd/2nd/tied); CEF74056.1 corrected to 9 CDS exons, total CDS 1,278 nt, full span 6,119,917–6,121,664; DUF6590-only overlap-removed contact sensitivity added; code/package reproducibility bugs fixed; planned cross-seed follow-up noted as pending (not yet run; now completed in v1.3.0). v1.0.0 scientific numbers otherwise unchanged; the Korean PDF (`MANUSCRIPT_KO.pdf`) was rebuilt with the v1.3.0 text (v1.2.0 core + Supplement S1) and Figure 4 (stamp 업데이트: 2026-12-30 20:20 KST on every page).

**Companion methodology preprint:** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI [10.5281/zenodo.25705161](https://doi.org/10.5281/zenodo.25705161)).

**Audit notice:** `NOTICE.md` · **Korean PDF:** `MANUSCRIPT_KO.pdf` · **Machine-readable numbers:** `results/summary_metrics.json` (+ `results/v130_2x2_summary.json` for the v1.3.0 supplement; + `results/v140_controls_summary.json` for the v1.4.0 supplement; + `results/v150_2x2x2_summary.json` for the v1.5.0 supplement) · **Figures:** `figures/fig1_design_and_sequence.{png,pdf}`, `figures/fig2_double_reversal_15models.{png,pdf}`, `figures/fig3_clash_and_ranking_trap.{png,pdf}`, `figures/fig4_v130_2x2_25models.{png,pdf}`, `figures/fig5_v140_dinuc_controls.{png,pdf}`, `figures/fig6_v150_2x2x2_reversal.{png,pdf}`

> AlphaFold Server Output Terms of Use apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## Abstract

**Background.** Claude Conjecture #186 (*Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, released 2026-12-17T16:20:51Z, status conjecture/Open, content_sha256 `21c08e1e…9fe3`) proposes that molds cleave mRNAs at the second bond of the 7-nt motif AU|ACGUU and seal the upstream fragment into a circle, and weakly implicates DUF6590 (Pfam PF20233, predicted to fold like the sequence-specific endoribonuclease MazF) as the nuclease; in *Fusarium graminearum* PH-1 the DUF6590 gene *FGRAMPH1_01T04499* (protein A0A0E0RS31, 425 aa; EMBL HG970332.2, complement strand) carries the motif 93 nt downstream of its stop codon. The original post reports RNA-seq circular-junction and 5′-end statistics and genome-retention counts but no structural model. We performed an independent computational audit: Phase-1 sequence and provenance re-derivation, followed by a Phase-2 AlphaFold Server v3 (AF3) template-free test of three conditions.

**Phase 1 (sequence and provenance).** From the HG970332.2 downstream window (6,119,400–6,119,920, gene direction on the complement strand), the stop codon lies at 6,119,917–6,119,919 and the DNA motif ATACGTT (RNA AUACGUU) lies on the minus strand at 6,119,823–6,119,817 — 93 nt between the stop-codon end and the motif start (the motif begins at the 94th base after the stop). The 15-nt window 6,119,827–6,119,813 reads **AUAUAUACGUUCCUC** (5′-flank AUAU + **AUACGUU** at nt 5–11, cleavage bond U6|A7 = U2|A3 of AU|ACGUU + 3′-flank CCUC). The CDS CEF74056.1 annotation has 9 exons (total CDS 1,278 nt, full span 6,119,917–6,121,664; the 337-nt segment 6,119,917..6,120,253 is the first exon only). A second DUF6590/PF20233 copy in the same genome, **I1RW29** (364 aa; FGRAMPH1_01T10073; HG970333.1), is a distant paralog (global identity 16.2% over 452 aligned columns; best local block 55 aa at 23.6%) whose 741-nt downstream region contains neither ATACGTT nor ACGUU (motif-absent gene-swap control). Within the public indexes checked during the 5th-wave scouting (2026-12-28 17:37–18:00 KST; DataCite, Zenodo, GitHub repositories/issues, Europe PMC, OpenAlex, Crossref, hub lists, web) no prior independent audit was found (0 teams; scoped statement, not a priority claim; GitHub code search unauthenticated 401 = unverified). The original RNA-seq statistics (1,181 junctions in *F. graminearum*, 406 *N. crassa*, 278 *T. reesei*, 246 *F. asiaticum*; 87/204 cut-end sites in *Clonostachys*; 31/54 genera with a downstream motif; etc.) were **not** recomputed.

**Phase 2 (3 conditions × 5 models = 15 template-free AF3 models; one seed per condition).** **Single-seed limitation (stated first):** each condition was run with one seed (186001 / 186002 / 186003); its 5 models are 5 diffusion samples from that one seed — effectively n = 1 per condition. Condition effects and seed effects are not separated, and every "5/5", "25/25" or "17/29" statement below is an exploratory descriptive separation, not a count of independent validations. All values below are AF3 interface prediction confidence metrics, not binding or affinity measurements. (1) **Native motif RNA shows the lowest interface prediction confidence:** A0A0E0RS31 + AUAUAUACGUUCCUC (seed 186001) gives ipTM 0.19–0.42 (median 0.23; 1/5 ≥ 0.40), RNA all-atom pLDDT 23.5–34.1 (median 27.6), minimum PAE A→B 8.6–15.9 Å (median 15.5), 31–87 protein–RNA atom pairs < 3.5 Å (median 36) and 31–83 pairs at 2.0–3.5 Å after excluding < 2.0 Å overlaps (median 34). (2) **Reversal 1 — composition-identical shuffled RNA is at least as high:** A0A0E0RS31 + CAUUCUAAUCUCAUG (seed 186002; same composition A4 U6 C4 G1) gives ipTM 0.18–0.45 (median 0.40; 3/5 ≥ 0.40), RNA pLDDT 24.2–36.5 (median 34.4), minimum PAE A→B 9.0–17.8 Å (median 9.4; ≤ 9.4 Å in 3/5), < 3.5 Å contacts 0–126 (4/5 models 83–126; m4 = 0) and 2.0–3.5 Å contacts 0–113 (4/5 models 81–113; median 85). No single metric separates native from shufRNA 5-vs-5 (ranges overlap); the distribution nevertheless shifts toward the shuffle (top-ranking model shufRNA m0). (3) **Reversal 2 — the motif-absent paralog I1RW29 shows higher interface prediction confidence with the native RNA (exploratory descriptive 5-vs-5 separation):** I1RW29 + native RNA (seed 186003) gives minimum PAE A→B 5.6–8.5 Å (all five values below all five native values; complete range separation, 25/25 cross pairs; exact one-sided permutation p = 1/252 if exchangeable — exploratory, not independent validation), median PAE A→B 18.3–20.6 Å vs 29.1–30.6 Å (−10 Å), < 3.5 Å contacts 108–201 (5/5 ≥ 100; complete range separation) and 2.0–3.5 Å contacts 98–177 vs native 31–83 (complete range separation), ipTM 0.36–0.48 (median 0.43), pTM 0.57–0.59 vs native 0.44. **This is a difference in AF3 interface prediction confidence only; binding strength or affinity superiority is not claimed (AF3 does not measure binding or affinity).** Of the 17 metrics separating native from paralog, 14 favour the paralog, 2 favour native (DUF-domain pLDDT and the <2.0 Å overlap count), and 1 is nondirectional (`fraction_disordered`); all 12/12 metrics separating shufRNA from paralog are a strict subset of the 17 separating native from paralog, implicating intrinsic protein differences rather than RNA motif identity. In DUF6590-only overlap-removed contacts (2.0–3.5 Å), native 31–59 (median 34), shufRNA 0–113 (median 85), paralog 66–116 (median 83): the native–paralog separation holds while the shufRNA–paralog median flips (85 vs 83); excluding models with any <2.0 Å overlap leaves 0 paralog models. (4) **`has_clash = 0.0` is a global-threshold flag, not a clash-free certificate:** all 15/15 summaries report `has_clash = 0.0` (under the official AF3 definition the flag is raised only for large-scale clashes — > 50% of a chain's atoms or > 100 clashing atoms in a chain pair), yet recomputed protein–RNA heavy-atom pairs < 2.0 Å occur in 10/15 models (native 2/5, shufRNA 3/5, paralog 5/5; 78 pairs; 27 < 1.5 Å; minimum 0.76 Å at paralog m1 42PHE CD2–nt4 U P; <1.5 Å: paralog m1 14 pairs) — local overlaps below the global clash thresholds. Excluding these < 2.0 Å pairs, the native-versus-paralog separation in 2.0–3.5 Å contacts persists (25/25), so the separation is not only an overlap effect, while the physical reliability limit of the overlapping coordinates themselves remains. (5) **`ranking_score` discordance with interface metrics:** shufRNA m0 0.72 > native m0 0.69 > paralog m0 0.60 (paralog 3rd by top model; median shufRNA 0.67 > paralog 0.57 > native 0.54, paralog 2nd; mean shufRNA 0.638 > native 0.562 ≈ paralog 0.560, difference 0.002); `fraction_disordered` is 0.53 in 9 of the 10 A0A0E0RS31 models and 0.54 in 1 model (shufRNA m3), and 0.20–0.23 for I1RW29, and all 15 ranking scores are reproduced (max |residual| 0.007) by the official AF3 formula `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` (has_clash = 0 here), so the +0.5·fraction_disordered term (+0.15–0.17) puts the highest-interface-confidence paralog last by top model but second by median and essentially tied with native by mean (not a universal ranking reversal across all models). This is a discordance between the ranking score and the interface metrics expected from the official formula, not an algorithm defect.

**Scope statement.** This audit does not disprove the conjectured cleavage and circularization, does not test catalysis or binding, and does not recompute the original RNA-seq statistics. It reports what the Phase-1 sequence record and the 15 template-free AF3 models actually show: the 15-nt native RNA does not receive higher interface prediction confidence than a composition-matched shuffle with A0A0E0RS31, and the motif-absent DUF6590 paralog I1RW29 shows higher interface prediction confidence with the same native RNA than A0A0E0RS31 does (no binding or affinity claim); the `has_clash = 0.0` global flag does not flag 78 local sub-2.0 Å overlaps (below the global clash thresholds), and `ranking_score` gives the highest-interface-confidence paralog the lowest top-model score (median 2nd; mean tied with native; discordance with interface metrics, as expected from the official formula). **This audit cannot adjudicate** (a) actual DUF6590 nuclease activity, (b) AUACGUU sequence specificity, (c) self-transcript preference, (d) circRNA biogenesis mechanism, or (e) I1RW29 binding affinity superiority; it only reports AF3 prediction confidence differences across three single-seed inputs.

## 1. Introduction and scope

Claude Conjecture #186 (*Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, released 2026-12-17T16:20:51Z, <https://conjectures.claude.com/genome-gazing/186>, status conjecture/Open; content_sha256 `21c08e1e573ff90a051c82ade38ff0f669894cf0a5a994ea1c0f7740e9ef9fe3`) proposes that an unknown nuclease in several filamentous fungi cleaves mRNAs at the second bond of the 7-nt motif **AU|ACGUU** and that the upstream fragment is closed into a circle. The evidence blocks report: 1,181 distinct circle junctions at 221 AU|ACGUU sites in *F. graminearum* (RNase R-treated RNA-seq), 406 in *N. crassa*, 278 in *T. reesei*, 246 in *F. asiaticum*, versus 1–2 at control sites 9 nt away; the motif ranked first among 16,384 7-mers by the fraction of sites with junctions (first by junction/intact read ratio in three species, third in *N. crassa*); a template-switching control gave 33 discordant mates versus 683 expected; in *Clonostachys* 5′-end libraries cut ends reached ≥ 4× background at 87/204 motif sites (43%) versus 1.2% of all positions; expected downstream fragments begin with ACGUU; and the motif is retained in coding sequence of a few genes across three fungal classes (248 sites vs 52.8 expected, maximum 75, in Dothideomycetes + Leotiomycetes; 254 vs 52 in other Sordariomycetes). The last evidence block reports that in Sordariomycetes the gene most often followed by AU|ACGUU within 400 nt after its stop codon encodes **DUF6590** (Pfam PF20233; 31/54 genera vs 1.6 expected; next-ranked gene 14/53; 33 of 103 copies), a protein *predicted to fold like the sequence-specific endoribonuclease MazF*, and that the *Clonostachys* DUF6590 mRNA itself shows a 5′-end peak at the motif (756 reads vs 0–5 at eight upstream positions). The original post states its own limitations (DUF6590 untested as a nuclease; junction occurrence did not track DUF6590 presence; sites persist in *Ampelomyces* lacking the gene). It reports **no structural model** (no AlphaFold/ESMFold run is mentioned); the basis of the MazF-like fold prediction is not stated.

This audit has two phases. **Phase 1** re-derives the sequence and coordinates of the representative *F. graminearum* PH-1 DUF6590 locus A0A0E0RS31 from the public genome records, defines the 15-nt RNA and its controls, and records the scoped prior-work check. **Phase 2** tests the structural prediction with AlphaFold Server v3 (template-free): the 425-aa A0A0E0RS31 protein (and the 364-aa DUF6590 paralog I1RW29) was co-folded with a 15-nt RNA carrying the AU|ACGUU motif (**native**), with a composition-identical shuffled 15-nt RNA (**shufRNA**), and the motif-absent paralog with the same native RNA (**paralog**); 3 conditions × 5 models = 15 models. A fourth input, a single-nucleotide variant RNA (C8→G8; **1ntmutRNA**), was prepared but **NOT EXECUTED**.

**What is claimed and what is not.** Claimed: (i) the genomic sequence of the A0A0E0RS31 downstream region indeed places AU|ACGUU 93 nt after the stop codon, and its paralog I1RW29 lacks the motif; (ii) in template-free AF3 models the native motif RNA does not show higher interface prediction confidence than a composition-matched shuffle for A0A0E0RS31, and the motif-absent paralog I1RW29 shows higher interface prediction confidence with the same native RNA than A0A0E0RS31; (iii) the `has_clash = 0.0` global flag does not flag local sub-2.0 Å overlaps in 10/15 models (local overlaps below the global clash thresholds); (iv) AF3 `ranking_score` values are discordant with interface metrics — the highest-interface-confidence paralog is last by top model (median 2nd; mean tied with native) — as expected from the official formula (`… + 0.5·fraction_disordered − 100·has_clash`), not because of an algorithm defect. Not claimed: disproof of the conjecture; absence of cleavage in vivo; absence of binding or catalysis; binding strength or affinity of any condition (AF3 does not measure binding or affinity); causal identification of DUF6590 as the nuclease; priority; any recomputation of the original RNA-seq statistics. **Out of scope (this audit cannot adjudicate):** (a) actual DUF6590 nuclease activity, (b) AUACGUU sequence specificity, (c) self-transcript preference, (d) circRNA biogenesis mechanism, (e) I1RW29 binding affinity superiority. It only reports AF3 prediction confidence differences across three single-seed inputs. **Planned follow-up (pending — NOT yet run):** cross-seed replication for the existing Native and Paralog inputs (2 AF3 shots planned for 2026-12-29 09:00 KST) to disentangle seed variance from intrinsic protein differences before attempting 1-nt swaps or length trims.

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
| Gene / protein | *F. graminearum* PH-1 A0A0E0RS31 (425 aa; FGRAMPH1_01T04499; EMBL CDS CEF74056.1: 9 exons, total CDS 1,278 nt, full span 6,119,917–6,121,664, complement; first exon 6,119,917..6,120,253 = 337 nt; HG970332.2) |
| Stop codon | 6,119,917–6,119,919 (complement strand, gene direction) |
| Downstream window | HG970332.2 6,119,400–6,119,920 (521 nt plus strand; reverse-complemented to gene direction, 521 nt) |
| Motif (DNA / RNA) | **ATACGTT / AUACGUU** — minus strand 6,119,823–6,119,817; rc index 98 (1-based) |
| Distance from stop | **93 nt** between the stop-codon end and the motif start (motif starts at the 94th base after the stop) |
| 15-nt RNA design | 6,119,827–6,119,813 → **AUAUAUACGUUCCUC** (5′-flank AUAU + **AUACGUU** nt 5–11 + 3′-flank CCUC; cleavage bond U6\|A7 = U2\|A3 of AU\|ACGUU) |
| Shuffled control | **CAUUCUAAUCUCAUG** — same composition A4 U6 C4 G1; no AUACGUU |
| 1-nt variant control | **AUAUAUAGGUUCCUC** (C8→G8) — prepared, **NOT EXECUTED** (seed 186004) |
| Paralog I1RW29 downstream | HG970333.1 1,565,400–1,566,140 (741 nt, gene direction): **no ATACGTT and no ACGUU** (motif-absent control) |

**Coordinate correction (v1.2.0).** Earlier versions gave 6,119,917..6,120,253 as the gene range; that segment (337 nt) is only the first exon. The NCBI/ENA CEF74056.1 CDS annotation has **9 exons, total CDS 1,278 nt, full genomic span 6,119,917–6,121,664** on the complement strand (exons: 6,119,917..6,120,253, 6,120,299..6,120,444, 6,120,494..6,120,534, 6,120,587..6,120,682, 6,120,738..6,120,887, 6,120,942..6,120,995, 6,121,055..6,121,267, 6,121,360..6,121,503, 6,121,568..6,121,664). The gene start (stop codon 6,119,917–6,119,919), the **93-nt gap** to the motif, and the **15-nt RNA extraction** (6,119,827–6,119,813) are unchanged and remain valid.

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
- The predicted fold (MazF-like) is not tested here beyond the AF3 models of the present sequences; the AF3 interface prediction confidence for RNA is low in all conditions (see §3).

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

### 3.2 Condition summary — the double reversal (interface prediction confidence)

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
| protein–RNA atom pairs 2.0–3.5 Å (excluding < 2.0 Å pairs) | 31–83 (med 34) | 0–113 (med 85) | 98–177 (med 148) |
| protein–RNA atom pairs < 2.0 Å | 0–4 (med 0) | 0–13 (med 1) | 5–26 (med 8) |
| minimum protein–RNA distance (Å) | 1.55–2.38 (med 2.01) | 1.15–3.66 (med 1.76) | 0.76–1.64 (med 0.97) |
| ranking_score | 0.51–0.69 (med 0.54) | 0.50–0.72 (med 0.67) | 0.50–0.60 (med 0.57) |
| fraction_disordered | 0.53–0.53 (med 0.53) | 0.53–0.54 (med 0.53) | 0.20–0.23 (med 0.22) |
| models ipTM ≥ 0.40 | 1/5 | 3/5 | 3/5 |
| models min PAE A→B ≤ 10.0 Å | 1/5 | 3/5 | 5/5 |
| models with ≥ 100 contact pairs < 3.5 Å | 0/5 | 1/5 | 5/5 |
| models with any pair < 2.0 Å | 2/5 | 3/5 | 5/5 |

**Reversal 1 — native motif RNA vs composition-matched shuffle (interface prediction confidence).** The motif-bearing native RNA does not show higher interface prediction confidence or folding confidence with A0A0E0RS31 than the shuffled RNA of identical composition (A4 U6 C4 G1): ipTM medians 0.23 vs 0.40 (1/5 vs 3/5 models ≥ 0.40), RNA pLDDT medians 27.6 vs 34.4, minimum PAE A→B medians 15.5 vs 9.4 Å (≤ 9.4 Å in 3/5 shufRNA models), < 3.5 Å contact medians 36 vs 85 (4/5 shufRNA models 83–126 vs native 31–87; after excluding the sub-2.0 Å overlaps, 2.0–3.5 Å contact counts 31–83, median 34 vs 0–113, median 85, 4/5 shufRNA models 81–113). In the formal 5-vs-5 comparison **no metric of 29 shows complete range separation between native and shufRNA** (all ranges overlap; the shufRNA range includes a low-confidence model m4 with ipTM 0.18, min PAE 17.8 Å and 0 contacts). The reversal is therefore distributional (medians, count ≥ 0.40, top model) rather than a complete 5-vs-5 separation — stated as such (exploratory descriptive separation; one seed per condition).

**Reversal 2 — motif-absent paralog I1RW29 shows higher interface prediction confidence with the native RNA than A0A0E0RS31 (exploratory descriptive 5-vs-5 separation).** I1RW29 (the other DUF6590 copy, whose own downstream region has no motif) co-folded with the same native RNA gives minimum PAE A→B 5.6–8.5 Å vs native 8.6–15.9 Å — **complete range separation (25/25 cross pairs; exploratory descriptive separation, not a count of independent validations)**, median PAE A→B 18.3–20.6 vs 29.1–30.6 Å (≈ −10 Å), < 3.5 Å contacts 108–201 vs 31–87 (complete range separation, 25/25; 5/5 paralog models ≥ 100), 2.0–3.5 Å contacts 98–177 vs 31–83 (complete range separation, 25/25, after excluding the unphysical < 2.0 Å pairs), pTM 0.57–0.59 vs 0.44–0.44 (25/25), protein Cα pLDDT 70.00–70.93 vs 66.92–67.99 (25/25), ipTM 0.36–0.48 vs 0.19–0.42 (paralog higher in 23/25 cross pairs). Of 29 compared metrics, **17 show complete range separation** (exploratory descriptive separation, not independent validation counts): **paralog higher in 14, native higher in 2** (DUF-domain pLDDT and the <2.0 Å overlap count), **nondirectional in 1** (`fraction_disordered`; see Appendix A). **All 12/12 metrics separating shufRNA from paralog are a strict subset of the 17 separating native from paralog** (ptm, 5 PAE metrics, 3 protein pLDDT metrics, non-DUF pLDDT, DUF pLDDT, `fraction_disordered`), implicating intrinsic protein differences rather than RNA motif identity. In DUF6590-only overlap-removed contacts (2.0–3.5 Å): native 31–59 (median 34), shufRNA 0–113 (median 85), paralog 66–116 (median 83) — the native–paralog separation holds, while the shufRNA–paralog median flips (85 vs 83); excluding models with any <2.0 Å overlap leaves 0 paralog models (3 native, 2 shufRNA), so removing overlapping pairs arithmetically does not establish physical validity. The direction is the opposite of a motif-specific recognition model: the protein that contains the motif downstream of its own gene does not show higher interface prediction confidence with the motif RNA than its motif-free paralog. These are AF3 confidence metrics, not measured binding or affinity.

**Full comparison summary.** `comparisons.native_vs_shuf`: complete separation 0/29. `comparisons.native_vs_paralog`: 17/29 (paralog higher 14 · native higher 2 [DUF-domain pLDDT, <2.0 Å overlap count] · nondirectional 1). `comparisons.shuf_vs_paralog`: 12/29 (paralog higher 10 · shufRNA higher 1 [DUF-domain pLDDT] · nondirectional 1), and all 12/12 are a strict subset of the native-vs-paralog 17. Exact permutation p for a complete separation under exchangeability = 1/252 one-sided (2/252 two-sided). Models are pseudo-replicates (one seed per condition), so this is descriptive, not a biological replicate test; these counts (5/5, 25/25, 17/29) are exploratory descriptive separations, not counts of independent validations.

### 3.3 Contact topology (secondary)

For the native 15-mer, nucleotide positions 5–11 carry the AUACGUU motif and the scissile-bond region is nt 6–7 (U6|A7). Among < 3.5 Å heavy-atom pairs, native A0A0E0RS31 contacts at nt 5–11: 0–56 pairs per model (median 2; 33% of its < 3.5 Å pairs on average; scissile nt 6–7 contacts 0 median, > 0 in 1/5 models). For the paralog I1RW29 + native RNA: nt 5–11 contacts 85–158 (median 96; mean 77%), scissile nt 6–7 contacts 35–78 (median 47; > 0 in 5/5 models). shufRNA has a different sequence, so “nt 5–11” for shuf is only a positional window; its contacts are recorded in `results/contacts_per_nucleotide_15.csv`.

Domain placement: DUF6590 is the stable folded core (mean pLDDT 92.76–93.06 in the 425-aa protein; 90.86–91.79 in I1RW29) whereas the remaining A0A0E0RS31 segments are low-confidence (49.95–51.43); contacts in the native condition lie mostly in DUF6590 (40 pairs per model vs outside 5), while the paralog uses both DUF6590 (96) and non-domain (55) regions. These are observations from a 15-nt RNA and single-seed models, not a mechanism.

### 3.4 `has_clash = 0.0` vs recomputed < 2.0 Å overlaps — local overlaps below the global clash thresholds (10/15 models)

**AF3 definition of `has_clash`.** Under the official AlphaFold 3 definition, `has_clash` is a global large-scale-clash flag: a chain pair is marked as clashing only if more than 50% of the atoms of one chain, or more than 100 atoms in the chain pair, clash. It is therefore not expected to flag small local overlaps, and a value of 0.0 is not a clash-free certificate. The recomputed protein–RNA pairs < 2.0 Å below are local overlaps below these global clash thresholds; they are consistent with the flag's global-threshold definition.

**Table 2.** AF3 summary flag vs recomputed protein–RNA heavy-atom overlaps per condition (linear heavy-atom pairs, no vdW-radius adjustment).

| Condition | has_clash = 0 | models with min dist < 2.0 Å | models with min dist < 1.5 Å | pairs < 2.0 Å (sum) | pairs < 1.5 Å (sum) | min distance range (Å) | pairs per model |
| --- | :-: | :-: | :-: | ---: | ---: | --- | :-: |
| native | 5/5 | 2/5 | 0/5 | 7 | 0 | 1.55–2.38 | 0–4 |
| shufRNA | 5/5 | 3/5 | 1/5 | 16 | 2 | 1.15–3.66 | 0–13 |
| paralog | 5/5 | 5/5 | 4/5 | 55 | 25 | 0.76–1.64 | 5–26 |
| **Total** | **15/15** | **10/15** | **5/15** | **78** | **27** | **0.76** | **0–26** |

Top overlap residues (all < 2.0 Å atom pairs): res 218 (18 pairs), res 42 (17 pairs), res 279 (9 pairs), res 240 (6 pairs), res 242 (4 pairs), res 44 (2 pairs), res 53 (2 pairs), res 161 (2 pairs), res 280 (2 pairs), res 314 (2 pairs), res 326 (2 pairs), res 330 (2 pairs). Examples: paralog m1 42 PHE CD2 - nt4 U P 0.76 Å; paralog m1 218 ARG NH2 - nt8 C O2 0.87 Å; paralog m0 218 ARG NH1 - nt8 C O2' 0.96 Å; paralog m2 218 ARG NH2 - nt10 U OP2 0.97 Å; shuf m1 279 SER CB - nt10 C O2 1.15 Å; native m0 419 HIS CD2 - nt15 C O3' 1.55 Å; native m3 281 VAL CG2 - nt10 U O2 1.72 Å. The `has_clash` summary flag is 0.0 in all 15/15 models and does not flag these local overlaps (below the global clash thresholds); the complete pair list is `results/clashes_15.csv` (78 rows).

**Recalculation excluding the < 2.0 Å pairs (2.0–3.5 Å contacts).** Computed per model as `contacts_lt3_5 − contacts_lt2_0` from `results/models_15.csv` and re-derived directly from the mmCIF heavy-atom coordinates: native 31–83 pairs (median 34; mean 43.4; per model 83, 31, 33, 34, 36), shufRNA 0–113 (median 85; mean 74.6; per model 94, 113, 85, 81, 0), paralog 98–177 (median 148; mean 140.2; per model 148, 175, 177, 103, 98). The native-vs-paralog separation persists after excluding the unphysical < 2.0 Å pairs (paralog minimum 98 > native maximum 83, 25/25 cross pairs), and the native median (34) remains below the shufRNA median (85, 4/5 models 81–113), so the separation is not caused only by the overlaps; the physical reliability limit of the overlapping coordinates themselves remains.

**DUF6590-only sensitivity (overlap-removed).** Restricting the 2.0–3.5 Å count to DUF6590 residues gives native **31–59 (median 34)**, shufRNA **0–113 (median 85)**, and paralog **66–116 (median 83)** (per model 66, 108, 116, 83, 78; means 38.6 / 74.6 / 90.2). The native–paralog separation holds (paralog minimum 66 > native maximum 59), while the **shufRNA–paralog median flips (85 vs 83)** (total contacts: paralog median 154 vs shufRNA 85). Excluding models with any <2.0 Å overlap leaves **0 paralog models** (3 native, 2 shufRNA); removing overlapping pairs arithmetically does not establish physical validity of the remaining coordinates.

### 3.5 `ranking_score` discordance with interface metrics — top model is shufRNA m0, median paralog 2nd, mean tied with native

**Table 3.** AF3 `ranking_score` per model.

| Condition | m0 | m1 | m2 | m3 | m4 | max | fraction_disordered |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| native | 0.69 | 0.55 | 0.54 | 0.52 | 0.51 | **0.69** | 0.53–0.53 |
| shufRNA | 0.72 | 0.69 | 0.67 | 0.61 | 0.50 | **0.72** | 0.53–0.54 |
| paralog | 0.60 | 0.60 | 0.57 | 0.53 | 0.50 | **0.60** | 0.20–0.23 |

The highest `ranking_score` among all 15 models is **shufRNA m0 (0.72)**, above native m0 (0.69) and paralog m0 (0.60). Yet the paralog has the highest interface prediction confidence in every model (ipTM 0.36–0.48, min PAE 5.6–8.5 Å, 108–201 contacts; 98–177 contacts at 2.0–3.5 Å). The cause is `fraction_disordered`: **0.53 in 9 of the 10 A0A0E0RS31 models and 0.54 in 1 model (shufRNA m3)**, vs 0.20–0.23 in the five I1RW29 models. **Condition-level summary (all three statistics side by side):** top model — shufRNA 0.72 > native 0.69 > paralog 0.60 (paralog **3rd**); median — shufRNA 0.67 > paralog 0.57 > native 0.54 (paralog **2nd**); mean — shufRNA 0.638 > native 0.562 ≈ paralog 0.560 (difference **0.002**). Across all 15 summaries, `ranking_score` is reproduced by the official AF3 formula **`0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`** (has_clash = 0 here) with max |residual| 0.007 (two-decimal inputs), so the +0.5 weight on fraction_disordered gives A0A0E0RS31 models a ≈+0.15–0.17 ranking advantage that offsets the paralog's higher interface confidence. The top-model ordering is therefore not a universal ranking reversal across all models: ranking-based model selection picks a shuffled-RNA complex (shufRNA m0) as the top model, and places the highest-interface-confidence paralog 3rd by top model, 2nd by median, and essentially tied with native by mean. This is a discordance between the ranking score and the interface metrics expected from the official formula — not an algorithm defect.

### 3.6 Figures

- Figure 1 — `figures/fig1_design_and_sequence.png`: sequence provenance (HG970332.2 coordinates, 15-nt RNA design), protein architecture (DUF6590, disordered regions, paralog), AF3 input panel, verification summary.
- Figure 2 — `figures/fig2_double_reversal_15models.png`: 15-model scatter + range for ipTM, min PAE A→B, RNA pLDDT and < 3.5 Å contacts (4 panels).
- Figure 3 — `figures/fig3_clash_and_ranking_trap.png`: `has_clash = 0.0` vs recomputed < 2.0 Å local overlaps (A), `ranking_score`–interface discordance (B), and the +0.5·fraction_disordered decomposition (C).

## 4. Discussion and honest interpretation

1. **Sequence provenance is confirmed.** The HG970332.2 complement-strand sequence places the DNA motif ATACGTT (RNA AUACGUU) 93 nt downstream of the A0A0E0RS31 stop codon (motif start at the 94th base after the stop; minus strand 6,119,823–6,119,817), and the 15-nt RNA AUAUAUACGUUCCUC faithfully matches the genomic extract. The same-genome DUF6590 paralog I1RW29 has no ATACGTT/ACGUU in its 741-nt downstream window. This confirms the sequence-level premise of the conjecture's structural test; it does not confirm cleavage.
2. **No native-motif preference is detected in interface prediction confidence.** If A0A0E0RS31 recognised AUACGUU specifically, the native RNA should show higher interface prediction confidence than a composition-identical shuffle. Instead the native condition is the lowest by median ipTM (0.23), RNA pLDDT (27.6), minimum PAE (15.5 Å), contact count (median 36) and 2.0–3.5 Å contacts (median 34), while the shuffle is at least as high (medians 0.40 / 34.4 / 9.4 Å / 85 / 85; 3/5 models ≥ 0.40 ipTM vs 1/5). With one seed per condition (5 diffusion samples = effectively n = 1) and an uneven shuffle (m4 low-confidence), no single metric reaches complete 5-vs-5 separation — the honest statement is “native is not higher than shuffle; the distribution leans to shuffle” (exploratory descriptive).
3. **The motif-absent paralog shows higher interface prediction confidence with the native RNA (exploratory descriptive 5-vs-5 separation).** I1RW29 + native RNA is higher than A0A0E0RS31 + native RNA on min PAE A→B (complete range separation 25/25), median PAE A→B (−10 Å), < 3.5 Å contacts (complete range separation 25/25; 108–201 vs 31–87), 2.0–3.5 Å contacts (98–177 vs 31–83; complete range separation 25/25), pTM and protein pLDDT; ipTM is higher in 23/25 cross pairs. The paralog that lacks the downstream motif shows the higher AF3 interface prediction confidence for the motif RNA in these models. This is the opposite direction to motif-based self-recognition (it could reflect a more confidently modelled DUF6590 interface, or a 15-nt RNA too short to capture specificity — see §5). It does not establish stronger binding or affinity: AF3 interface confidence is not a binding measurement.
4. **Two AF3 summary behaviours are reproduced and explained.** (i) `has_clash = 0.0` in 15/15 models coexists with 78 protein–RNA heavy-atom pairs < 2.0 Å in 10/15 models (native 2/5, shufRNA 3/5, paralog 5/5; 27 pairs < 1.5 Å; minimum 0.76 Å) — local overlaps below the global clash thresholds; after excluding them, 2.0–3.5 Å contacts still separate native (31–83) from paralog (98–177). (ii) `ranking_score` selects shufRNA m0 first and places the highest-interface-confidence paralog last by top model (median 2nd; mean 0.560 vs native 0.562, difference 0.002); the official formula `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` (all 15 within 0.007 with has_clash = 0) explains the discordance through the fraction_disordered difference (0.53 in 9 / 0.54 in 1 A0A0E0RS31 model vs 0.20–0.23 in I1RW29) — expected from the formula, not an algorithm defect.
5. **What would change the interpretation.** A protein-only apo baseline, a 1-nt variant RNA (prepared, not executed), longer RNA (e.g. 20–30 nt), a second seed per condition, and the second DUF6590 (I1RW29) vs native-protein swap with the shuffled RNA would test whether the paralog advantage in interface prediction confidence is a general RNA-interface property rather than a motif-specific one. Wet-lab binding and cleavage (or the published RNA-seq statistics) remain the domain of experiment. **Planned follow-up (pending — NOT yet run):** cross-seed replication for the existing Native and Paralog inputs (2 AF3 shots planned for 2026-12-29 09:00 KST) to disentangle seed variance from intrinsic protein differences before attempting 1-nt swaps or length trims.

## 5. Limitations and self-refutation

1. **Single seed per condition** — 5 models per condition are 5 diffusion samples from one seed, effectively n = 1 per condition; pseudo-replicates, so condition and seed effects are not separated; 5/5, 25/25 and 17/29 are exploratory descriptive separations, not counts of independent validations; exact permutation statements (1/252) assume exchangeability and are descriptive only.
2. **Short RNA** — 15 nt (4-nt flanks); the original motif is 7 nt (AU|ACGUU); a longer RNA, a structured context, or the full mRNA segment could change the interface prediction outcome.
3. **No protein-only apo, no RNA-only, no second seed (yet), no 1ntmutRNA** — the prepared 1-nt variant control (AUAUAUAGGUUCCUC, seed 186004) was NOT EXECUTED; cross-seed replication for the existing Native and Paralog inputs is planned (2 AF3 shots for 2026-12-29 09:00 KST) but **NOT yet run**.
4. **Original RNA-seq statistics were not recomputed** — junction counts (1,181 / 406 / 278 / 246), 5′-end enrichment (87/204), ortholog retention (248 vs 52.8), genus counts (31/54) are quoted as background only.
5. **Prior-audit search is scoped** — 5th-wave scouting indexes only; GitHub code search unauthenticated 401 (unverified); no priority claim.
6. **Paralog definition** — I1RW29 is the second DUF6590/PF20233 copy in *F. graminearum* PH-1 but is a distant sequence relative (global identity 16.2%; best local block 55 aa 23.6%); it is a gene-swap control, not a close homolog.
7. **AF3 does not measure affinity or catalysis** — a negative structural readout does not refute the conjecture, and a positive one would not prove binding or affinity; AF3 confidence metrics are interface prediction confidence, not measured binding or affinity; no wet-lab data; not peer reviewed; v1.2.0 revision (GitHub main 2011dc47) — Release v1.0.0 and existing DOI unchanged (published record v1.0.0: Version DOI [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266); Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265)).
8. **Structural prediction only** — the AF3 models do not test the MazF-like active-site geometry or RNA cleavage; the DUF6590 ‘MazF-like fold’ statement is the conjecture's own prediction.

## 6. Reproducibility and file map

- **Package:** `publish/conj186-auacguu-rna-audit/` — public preprint: GitHub [jacobach5025-blip/conj186-auacguu-rna-audit](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit), Release v1.0.0 (id 500668240); Zenodo v1.0.0 Version DOI [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266) (Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265); record [25713266](https://zenodo.org/records/25713266)).

```bash
cd publish/conj186-auacguu-rna-audit
python3 scripts/01_analyze_15models.py --af3-root ../../research/conjecture-186
python3 scripts/02_make_fig1_design_and_sequence.py
python3 scripts/03_make_fig2_double_reversal.py
python3 scripts/04_make_fig3_clash_and_ranking_trap.py
CONJ186_UPDATE_TS="2026-12-30 20:20 KST" python3 scripts/05_write_manuscript_md.py
CONJ186_UPDATE_TS="2026-12-30 20:20 KST" python3 scripts/06_build_ko_pdf.py
python3 scripts/07_verify_package.py --write-manifest
```

| Path | Content |
| --- | --- |
| `results/summary_metrics.json` | all per-model values, ranges/medians, comparisons, clash analysis, `ranking_score`–interface discordance, contact topology, provenance, input checks |
| `results/models_15.csv` | 15-model table (`contacts_lt3_5 − contacts_lt2_0` gives the 2.0–3.5 Å contact count per model) |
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
7. EMBL/ENA — *Fusarium graminearum* chromosome 1 HG970332.2 (A0A0E0RS31 CDS CEF74056.1: 9 exons, total CDS 1,278 nt, full span 6,119,917–6,121,664, complement; first exon 6,119,917..6,120,253 = 337 nt) and chromosome 2 HG970333.1 (I1RW29 gene complement 1,566,139..1,567,233).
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
| B5 | Native motif RNA shows higher interface prediction confidence than shuffle | ipTM, PAE, pLDDT, contacts | native lower by median; 0/29 metrics show complete range separation (exploratory descriptive) | **not supported** |
| B6 | A0A0E0RS31 shows higher interface prediction confidence with its motif RNA than the motif-absent paralog | native vs paralog | paralog higher 25/25 on min PAE & contacts (2.0–3.5 Å contacts 98–177 vs 31–83); 17/29 metrics show complete range separation (paralog higher 14, native higher 2 [DUF pLDDT, <2.0 Å overlap count], nondirectional 1); 12/12 shuf-vs-paralog metrics are a subset | **reversed in interface prediction confidence (binding not tested)** |
| B7 | `has_clash = 0.0` means a clash-free model | heavy-atom distance recomputation | 78 pairs <2.0 Å in 10/15 models; 27 <1.5 Å; min 0.76 Å — local overlaps below the global clash thresholds | **not a clash-free certificate (global-threshold flag only)** |
| B8 | `ranking_score` picks the best model | 15-model ranking | top: shufRNA m0 0.72 > native 0.69 > paralog 0.60 (paralog 3rd); median: shufRNA 0.67 > paralog 0.57 > native 0.54 (paralog 2nd); mean: 0.638 > 0.562 ≈ 0.560 (diff 0.002); +0.5·fd (0.53 in 9 / 0.54 in 1 model) − 100·has_clash = 0 explains | **discordant with interface metrics (official formula; not an algorithm defect)** |
| B9 | DUF6590 is the AU|ACGUU nuclease (in vivo) | — | no wet-lab; original RNA-seq not recomputed; 1ntmut control not run | **untested** |
| B10 | This audit can adjudicate DUF6590 nuclease activity, AUACGUU specificity, self-transcript preference, circRNA biogenesis, or I1RW29 affinity | — | it reports only AF3 prediction confidence differences across three single-seed inputs (a–e out of scope) | **out of scope** |
| B11 | Cross-seed replication | planned follow-up | 2 AF3 shots for existing Native and Paralog inputs planned 2026-12-29 09:00 KST — NOT yet run | **pending** |

## Appendix C. Terminology and coordinates

- **native (N)** — A0A0E0RS31 + 15-nt RNA AUAUAUACGUUCCUC (seed 186001); **shufRNA (S)** — A0A0E0RS31 + CAUUCUAAUCUCAUG (seed 186002); **paralog (P)** — I1RW29 + native RNA (seed 186003); **1ntmut** — A0A0E0RS31 + AUAUAUAGGUUCCUC (C8→G8; seed 186004; NOT EXECUTED).
- **RNA coordinates** — positions 1–15 in the 15-nt RNA; positions 5–11 = AUACGUU (native); cleavage bond U6|A7 = U2|A3 of AU|ACGUU = between genomic minus-strand coordinates 6,119,822 and 6,119,821.
- **Genomic coordinates** — HG970332.2 (plus strand) stop codon 6,119,917–6,119,919; motif minus strand 6,119,823–6,119,817; 15-nt window 6,119,827–6,119,813; 93 nt between stop-codon end and motif start. Downstream window 6,119,400–6,119,920 (521 nt plus strand; reverse-complemented for the gene direction).
- **DUF6590** — Pfam PF20233 / InterPro IPR046497; domain boundaries 259–403 (A0A0E0RS31) and 204–291 (I1RW29).
- **ipTM / pTM / PAE / pLDDT** — AlphaFold 3 interface predicted TM-score, predicted TM-score, predicted aligned error (Å; minimum and median reported; full-data PAE matrix is at 0.1 Å resolution), per-atom confidence 0–100.
- **fraction_disordered** — AF3 summary field; 0.53 in 9 of the 10 A0A0E0RS31 models, 0.54 in 1 model (shufRNA m3), and 0.20–0.23 in the five I1RW29 models.
- **complete separation** — the two 5-model ranges do not overlap; exact permutation probability 1/252 one-sided under exchangeability (exploratory descriptive separation; one seed per condition — not an independent validation count).
- **2.0–3.5 Å contacts** — protein–RNA heavy-atom pairs with 2.0 ≤ distance < 3.5 Å (= contacts < 3.5 Å minus pairs < 2.0 Å); per-model value `contacts_lt3_5 − contacts_lt2_0` in `results/models_15.csv`.
- **Terminology** — `binding affinity` is not used for AF3 outputs (reported as **interface prediction confidence**); a low-confidence interface is described as **no confident interaction predicted**, not as negative binding.
- **pLDDT agreement** — mmCIF `B_iso_or_equiv` vs full-data `atom_plddts` max |diff| 0.10 (rounding); metrics use the mmCIF values.

## Supplement S1 (v1.3.0) — AF3 2×2 factorial follow-up (2026-12-29; 5 jobs × 5 models = 25 models, template-free)

### S1.1 Scope, design and verification

**Why this supplement exists.** The v1.2.0 core (15 models, 3 conditions, one seed per condition) ended with a planned cross-seed follow-up (2 AF3 shots) and left the fourth cell of the 2×2 design (I1RW29 + shufRNA) untested. On 2026-12-29 (KST) five AlphaFold Server v3 (AF3) jobs were executed — 5 jobs × 5 models = **25 further models** — completing the **2 proteins (A0A0E0RS31 425 aa, I1RW29 364 aa) × 2 RNAs (native AUAUAUACGUUCCUC, composition-matched shufRNA CAUUCUAAUCUCAUG)** factorial design. All 25 models are template-free (`useStructureTemplate: false` in 5/5 job requests, 0 `templates/` directories, 0 `_ma_template` rows in 25/25 mmCIF), and `has_clash = 0.0` in 25/25 summaries. Packaged inputs: `inputs/v130/` (5 JSONs, object-identical to the submitted `job_request.json`); raw AF3 output root `tmp/af3_today/186_*` (not redistributed).

| Job key | Protein (length) + RNA | Seed | Job name | Tokens | Input |
| :-: | --- | ---: | --- | ---: | --- |
| **a0a_native_186003** (A·N3) | A0A0E0RS31 (425 aa) + `AUAUAUACGUUCCUC` | 186003 | `CONJ186_A0A0E0RS31_nativeRNA_seed186003` | 440 | `inputs/v130/CONJ186_A0A0E0RS31_nativeRNA_seed186003.json` |
| **a0a_shuf_186001** (A·S1) | A0A0E0RS31 (425 aa) + `CAUUCUAAUCUCAUG` | 186001 | `CONJ186_A0A0E0RS31_shufRNA_seed186001` | 440 | `inputs/v130/CONJ186_A0A0E0RS31_shufRNA_seed186001.json` |
| **a0a_shuf_186003** (A·S3) | A0A0E0RS31 (425 aa) + `CAUUCUAAUCUCAUG` | 186003 | `CONJ186_A0A0E0RS31_shufRNA_seed186003` | 440 | `inputs/v130/CONJ186_A0A0E0RS31_shufRNA_seed186003.json` |
| **i1_native_186001** (I·N1) | I1RW29 (364 aa) + `AUAUAUACGUUCCUC` | 186001 | `CONJ186_I1RW29_nativeRNA_seed186001` | 379 | `inputs/v130/CONJ186_I1RW29_nativeRNA_seed186001.json` |
| **i1_shuf_186001** (I·S1) | I1RW29 (364 aa) + `CAUUCUAAUCUCAUG` | 186001 | `CONJ186_I1RW29_shufRNA_seed186001` | 379 | `inputs/v130/CONJ186_I1RW29_shufRNA_seed186001.json` |

**Design note (seed balance).** The five new jobs use seeds 186001 and 186003: A0A0E0RS31 × native = seed 186003 only; A0A0E0RS31 × shufRNA = seeds 186001 **and** 186003; I1RW29 × native = seed 186001 only; I1RW29 × shufRNA = seed 186001 only. Together with the v1.2.0 jobs (A0A0E0RS31 × native seed 186001; A0A0E0RS31 × shufRNA seed 186002; I1RW29 × native seed 186003) the 8 jobs (40 models) cover all four cells, with 2, 3, 2 and 1 seeds respectively (unbalanced). Every chain claim was re-verified per model from the output mmCIF and full-data JSON: chain A = exact input protein sequence (425 / 364 aa), chain B = exact 15-nt RNA (`AUAUAUACGUUCCUC` or `CAUUCUAAUCUCAUG`), token counts A 425/364, B 15 (440 / 379 tokens), heavy atoms A 3,375 / 2,912, B 312; `chain_pair_iptm[0][1] = iptm`; full-data PAE minimum agrees with the summary `chain_pair_pae_min` within 0.05 Å; mmCIF pLDDT agrees with full-data `atom_plddts` within 0.10. `results/v130_2x2_summary.json` (identical block at `results/summary_metrics.json → v13_2x2_supplement`) holds every per-model value; CSVs: `results/v130_models_25.csv`, `v130_clashes_25.csv`, `v130_clashes_summary_25.csv`, `v130_contacts_per_nucleotide_25.csv`.

### S1.2 Per-job summary — 25 models (descriptive only)

**Table S1.** Per-job ranges (5 models) and medians. `min PAE A→B` is from the full-data PAE matrix (0.1 Å); the summary `chain_pair_pae_min` median is given in parentheses for comparison. Contacts are protein–RNA heavy-atom atom pairs; 2.0–3.5 Å excludes pairs < 2.0 Å.

| Job (seed) | ipTM | pTM | min PAE A→B Å (full-data) | summary PAE med | RNA pLDDT | Cα pLDDT | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist Å | ranking | fd |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **a0a_native_186003** (seed 186003) | 0.18–0.32 (med 0.24) | 0.43–0.44 (med 0.44) | 11.3–19.2 (med 14.2) | 14.15 | 24.4–31.3 (med 28.2) | 67.30–68.15 (med 67.72) | 1–153 (med 64) | 1–135 (med 63) | 0–18 (Σ 32) | 0.79–3.33 | 0.50–0.61 (med 0.55) | 0.53–0.54 |
| **a0a_shuf_186001** (seed 186001) | 0.28–0.52 (med 0.46) | 0.44–0.45 (med 0.44) | 7.8–11.1 (med 9.2) | 9.18 | 28.7–40.1 (med 36.4) | 66.99–67.92 (med 67.30) | 65–97 (med 78) | 60–96 (med 76) | 1–5 (Σ 16) | 0.88–1.99 | 0.59–0.77 (med 0.72) | 0.51–0.54 |
| **a0a_shuf_186003** (seed 186003) | 0.31–0.59 (med 0.46) | 0.44–0.46 (med 0.44) | 7.0–12.7 (med 9.1) | 9.12 | 31.9–45.7 (med 37.1) | 67.28–69.14 (med 67.82) | 64–128 (med 110) | 62–116 (med 99) | 2–12 (Σ 33) | 0.63–1.60 | 0.60–0.83 (med 0.72) | 0.50–0.53 |
| **i1_native_186001** (seed 186001) | 0.30–0.44 (med 0.40) | 0.56–0.58 (med 0.57) | 6.7–10.8 (med 7.7) | 7.72 | 25.1–34.2 (med 32.5) | 69.66–70.59 (med 70.30) | 82–134 (med 116) | 79–128 (med 104) | 3–12 (Σ 31) | 1.12–1.33 | 0.46–0.58 (med 0.55) | 0.20–0.26 |
| **i1_shuf_186001** (seed 186001) | 0.33–0.58 (med 0.47) | 0.58–0.59 (med 0.58) | 4.3–12.0 (med 5.1) | 5.10 | 28.0–44.5 (med 38.3) | 69.93–70.34 (med 70.17) | 71–195 (med 106) | 66–177 (med 103) | 3–18 (Σ 42) | 0.30–1.42 | 0.48–0.68 (med 0.60) | 0.19–0.22 |

**2×2 cell layout (v1.3.0 five jobs, per-job medians).**

| Cell | Job (seed) | ipTM med | PAE min med (summary) | RNA pLDDT med | <3.5 Å med | 2.0–3.5 Å med | ranking med |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A0A0E0RS31 × native | a0a_native_186003 (seed 186003) | 0.24 | 14.15 | 28.2 | 64 | 63 | 0.55 |
| A0A0E0RS31 × shufRNA | a0a_shuf_186001 (seed 186001) | 0.46 | 9.18 | 36.4 | 78 | 76 | 0.72 |
| A0A0E0RS31 × shufRNA | a0a_shuf_186003 (seed 186003) | 0.46 | 9.12 | 37.1 | 110 | 99 | 0.72 |
| I1RW29 × native | i1_native_186001 (seed 186001) | 0.40 | 7.72 | 32.5 | 116 | 104 | 0.55 |
| I1RW29 × shufRNA | i1_shuf_186001 (seed 186001) | 0.47 | 5.10 | 38.3 | 106 | 103 | 0.60 |

Cell values (equal weight per job/seed; mean of job medians where a cell has 2 seeds): A0A0E0RS31 × native — ipTM **0.24**, min PAE 14.20 Å, RNA pLDDT 28.24, 2.0–3.5 Å contacts 63.0; A0A0E0RS31 × shufRNA — ipTM **0.46**, min PAE 9.15 Å, RNA pLDDT 36.74, contacts 87.5; I1RW29 × native — ipTM **0.40**, min PAE 7.70 Å, RNA pLDDT 32.47, contacts 104.0; I1RW29 × shufRNA — ipTM **0.47**, min PAE 5.10 Å, RNA pLDDT 38.30, contacts 103.0.

### S1.3 RNA effect and cross-seed replication (descriptive)

**Seed-matched native-vs-shufRNA contrast (same protein, same seed; median of 5 models per job).**

| Protein | Seed | native job → ipTM / min PAE Å / RNA pLDDT / 2.0–3.5 Å / rank | shufRNA job → same | ΔipTM (shuf − native) | ΔPAE Å |
| --- | ---: | --- | --- | ---: | ---: |
| A0A0E0RS31 | 186001 | v120_native_186001 (v1.2.0) → 0.23 / 15.5 / 27.6 / 34 / 0.54 | a0a_shuf_186001 (v1.3.0) → 0.46 / 9.2 / 36.4 / 76 / 0.72 | **+0.23** | -6.30 |
| A0A0E0RS31 | 186003 | a0a_native_186003 (v1.3.0) → 0.24 / 14.2 / 28.2 / 63 / 0.55 | a0a_shuf_186003 (v1.3.0) → 0.46 / 9.1 / 37.1 / 99 / 0.72 | **+0.22** | -5.10 |
| I1RW29 | 186001 | i1_native_186001 (v1.3.0) → 0.40 / 7.7 / 32.5 / 104 / 0.55 | i1_shuf_186001 (v1.3.0) → 0.47 / 5.1 / 38.3 / 103 / 0.60 | **+0.07** | -2.60 |

In every seed-matched comparison available, shufRNA has the higher median ipTM and the lower (better) minimum PAE: A0A0E0RS31 seed 186001 **0.23 → 0.46** (+0.23; PAE 15.5 → 9.2 Å), A0A0E0RS31 seed 186003 **0.24 → 0.46** (+0.22; PAE 14.2 → 9.1 Å), I1RW29 seed 186001 **0.40 → 0.47** (+0.07; PAE 7.7 → 5.1 Å). I1RW29 × shufRNA was not run with seed 186003. All ranges overlap — these are median shifts, not complete range separations, and no inferential statistics are reported (pseudo-replicates).

**Table S2. 5×5 cross-pair comparison (v1.2.0 + v1.3.0 merged).** Every one of the 5 native models versus every one of the 5 shufRNA models of the same protein and seed (ipTM; medians, Δ median, and the number of the 25 model pairs in which shufRNA > native).

| Protein | Seed | Native job (median; range) | shufRNA job (median; range) | Δ median | shufRNA > native (of 25) |
| --- | ---: | --- | --- | ---: | :-: |
| A0A0E0RS31 | 186001 | v120_native_186001 — 0.230 (0.19–0.42) | a0a_shuf_186001 — 0.460 (0.28–0.52) | **+0.230** | **23/25** (shuf < native 2, ties 0) |
| A0A0E0RS31 | 186003 | a0a_native_186003 — 0.240 (0.18–0.32) | a0a_shuf_186003 — 0.460 (0.31–0.59) | **+0.220** | **24/25** (shuf < native 1, ties 0) |
| I1RW29 | 186001 | i1_native_186001 — 0.400 (0.30–0.44) | i1_shuf_186001 — 0.470 (0.33–0.58) | **+0.070** | **21/25** (shuf < native 4, ties 0) |
| I1RW29 | 186003 | v120_paralog_186003 — 0.430 (0.36–0.48) | — (not run) | — | — |

The 5×5 cross-pair counts give the same direction as the medians: shufRNA > native in **23/25** (A0A0E0RS31, seed 186001), **24/25** (A0A0E0RS31, seed 186003) and **21/25** (I1RW29, seed 186001) model pairs. I1RW29 × shufRNA at seed 186003 was not run.

**Seed 186001 2×2 interaction (descriptive Difference-in-Differences, ipTM medians).** (0.460 − 0.230) − (0.470 − 0.400) = **+0.160**. Leave-one-out check — exclude 1 of the 5 models from each of the four seed-186001 conditions (5⁴ = 625 combinations) and recompute the DiD from the median of the remaining 4 models per condition: range **+0.050 to +0.205**, positive in **625/625** combinations (direction maintained; descriptive only, no inferential statistics).

**Table S3.** Cross-seed replication of the v1.2.0 cells and the new fourth cell (per-job medians; 5 models/job; descriptive).

| Cell | v1.2.0 job (seed) — ipTM / PAE / RNA pLDDT / 2.0–3.5 Å / rank | v1.3.0 job(s) (seed) — same | Reading |
| --- | --- | --- | --- |
| A0A0E0RS31 × native | v120_native_186001 (186001) — 0.23 / 15.5 / 27.6 / 34 / 0.54 | a0a_native_186003 (186003) — 0.24 / 14.2 / 28.2 / 63 / 0.55 | low ipTM in both seeds (0.23 → 0.24) |
| A0A0E0RS31 × shufRNA | v120_shuf_186002 (186002) — 0.40 / 9.4 / 34.4 / 85 / 0.67 | a0a_shuf_186001 (186001) — 0.46 / 9.2 / 36.4 / 76 / 0.72; a0a_shuf_186003 (186003) — 0.46 / 9.1 / 37.1 / 99 / 0.72 | high ipTM in all three seeds (0.40 → 0.46, 0.46) |
| I1RW29 × native | v120_paralog_186003 (186003) — 0.43 / 7.2 / 33.9 / 148 / 0.57 | i1_native_186001 (186001) — 0.40 / 7.7 / 32.5 / 104 / 0.55 | similar in both seeds (0.43 → 0.40) |
| I1RW29 × shufRNA | — (not run) | i1_shuf_186001 (186001) — 0.47 / 5.1 / 38.3 / 103 / 0.60 | new fourth cell (0.47; PAE 5.1 Å) |

**2×2 descriptive contrasts (v1.3.0 five jobs; equal weight per job/seed; no inferential statistics).** RNA effect = shufRNA − native (for PAE, negative = shufRNA lower/better); protein effect = I1RW29 − A0A0E0RS31; interaction = difference of the two RNA effects.

| Contrast | ipTM | min PAE Å | RNA pLDDT | 2.0–3.5 Å contacts | ranking |
| --- | ---: | ---: | ---: | ---: | ---: |
| RNA effect (shuf − native), A0A0E0RS31 | **+0.22** | -5.05 | +8.50 | +24.5 | +0.17 |
| RNA effect (shuf − native), I1RW29 | **+0.07** | -2.60 | +5.83 | -1.0 | +0.05 |
| Protein effect (I1RW29 − A0A0E0RS31), native | +0.16 | -6.50 | +4.23 | +41.0 | +0.00 |
| Protein effect (I1RW29 − A0A0E0RS31), shufRNA | +0.01 | -4.05 | +1.56 | +15.5 | -0.12 |
| Interaction (difference-in-differences) | +0.15 | -2.45 | +2.67 | +25.5 | +0.12 |

**Reading.** (i) The RNA effect is positive (shufRNA higher) for both proteins: A0A0E0RS31 +0.22 ipTM / −5.05 Å min PAE / +8.50 RNA pLDDT; I1RW29 +0.07 ipTM / −2.60 Å min PAE / +5.83 RNA pLDDT. (ii) The protein effect with the native RNA (I1RW29 − A0A0E0RS31 +0.16 ipTM, −6.50 Å min PAE, +41.0 contacts at 2.0–3.5 Å) reproduces the v1.2.0 paralog direction across seeds, but with shufRNA it nearly vanishes for ipTM (+0.01; 0.47 vs 0.46) while min PAE still differs (−4.05 Å) and 2.0–3.5 Å contacts are similar (+15.5). The interaction (difference-in-differences) is +0.15 ipTM for A0A0E0RS31 vs I1RW29 — i.e. the shufRNA advantage is larger for A0A0E0RS31. With all 8 jobs (40 models, equal weight per job) the cell ipTM values are A0A0E0RS31 × native 0.235, A0A0E0RS31 × shufRNA 0.440, I1RW29 × native 0.415, I1RW29 × shufRNA 0.470 — the same direction. These are descriptive quantities only; no inferential statistics (no significance tests, no interval estimates; the 5 models per job are 5 diffusion samples from one seed = pseudo-replicates; the 2×2 seed allocation is unbalanced).

### S1.4 Single shufRNA sequence limitation (CAUUCUAAUCUCAUG)

**Only one shuffled RNA was tested.** `CAUUCUAAUCUCAUG` is a single composition-matched shuffle, not a composition-matched ensemble. It matches the native 15-mer `AUAUAUACGUUCCUC` in single-nucleotide composition (A4 U6 C4 G1; GC 5/15 = 33.3%) and contains no AUACGUU, but its dinucleotide/positional context differs: longest AU-only run **4 nt** (vs 7 nt in native, nt 1–7); the single G sits at **nt 15** (3′ terminal; vs nt 9 in native); with the motif AUACGUU it shares only the 2-mers AU, UA, UU and **no 3–7-mer**; with the native 15-mer it shares the 3-mers CUC, UUC and no 4-mer. Therefore the higher interface prediction confidence of shufRNA cannot be attributed to 'base composition' in general: sequence-context features of this one shuffled sequence (or a non-specific RNA-binding surface) may contribute. Additional independent shuffles / a composition-matched ensemble were **not run**.

**Hidden shuffle-bias candidate — terminal 3-bp Watson–Crick reverse complement.** `CAUUCUAAUCUCAUG` pairs its terminal bases as **nt1 C ↔ nt15 G, nt2 A ↔ nt14 U, nt3 U ↔ nt13 A** (nt1↔nt15, nt2↔nt14, nt3↔nt13; 3-bp Watson–Crick reverse complementarity), whereas the native 15-mer has **no** such terminal pairing. Among all **3,153,150** sequences with the same single-nucleotide composition (A4 U6 C4 G1), **50,400** (**1.60%**) carry this terminal 3-bp reverse complement — a **post-hoc sequence-feature frequency, not a significance probability**. Terminal 3-bp reverse complementarity permits a 3-bp terminal stem (hairpin-like self-structure); if such a stem forms, the higher shufRNA interface confidence could be a **shufRNA self-structure effect** rather than a rejection of sequence-specific AUACGUU recognition. This was not tested (no RNA-only or structure ensemble run).

### S1.5 Local <2.0 Å overlaps in the 25 new models (`has_clash = 0.0` again)

All **25/25** new summaries report `has_clash = 0.0` (the global-threshold flag defined in the v1.2.0 core), yet recomputed protein–RNA heavy-atom pairs < 2.0 Å occur in **23/25 models** (**154 pairs**; 49 < 1.5 Å; global minimum **0.30 Å** at 240 LYS NZ – nt8 A OP1) — local overlaps below the global clash thresholds. The 2.0–3.5 Å contact columns above and in Figure 4 are overlap-removed counts (`contacts_lt3_5 − contacts_lt2_0`); excluding overlapping pairs arithmetically does not establish physical validity of the remaining coordinates.

| Job | models with min dist < 2.0 Å | pairs < 2.0 Å | pairs < 1.5 Å | min dist range (Å) | pairs/model |
| --- | :-: | ---: | ---: | --- | :-: |
| a0a_native_186003 | 3/5 | 32 | 11 | 0.79–3.33 | 0–18 |
| a0a_shuf_186001 | 5/5 | 16 | 3 | 0.88–1.99 | 1–5 |
| a0a_shuf_186003 | 5/5 | 33 | 6 | 0.63–1.60 | 2–12 |
| i1_native_186001 | 5/5 | 31 | 11 | 1.12–1.33 | 3–12 |
| i1_shuf_186001 | 5/5 | 42 | 18 | 0.30–1.42 | 3–18 |
| **Total** | **23/25** | **154** | **49** | **0.30** | **0–18** |

Top overlap residues (all < 2.0 Å pairs): res 218 (22 pairs), res 326 (21 pairs), res 240 (11 pairs), res 279 (10 pairs), res 59 (8 pairs), res 280 (8 pairs), res 320 (8 pairs), res 38 (6 pairs), res 42 (5 pairs), res 242 (5 pairs), res 282 (5 pairs), res 321 (5 pairs). Shortest examples: i1_shuf_186001 m1 240 LYS NZ - nt8 A OP1 0.30 Å; i1_shuf_186001 m0 218 ARG CZ - nt9 U OP1 0.45 Å; a0a_shuf_186003 m4 326 LYS NZ - nt14 U C5' 0.63 Å; a0a_native_186003 m0 326 LYS NZ - nt9 G O5' 0.79 Å; a0a_native_186003 m0 326 LYS CD - nt9 G OP1 0.81 Å; a0a_native_186003 m3 280 ILE CG1 - nt11 U C4 0.88 Å; a0a_shuf_186001 m0 295 PHE CD1 - nt12 C N4 0.88 Å. Complete pair list: `results/v130_clashes_25.csv`.

### S1.6 `ranking_score` in the 25 new models

All 25 ranking scores are reproduced by the official AF3 formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` (has_clash = 0 here) with max |residual| 0.008. Job-median ranking scores: a0a_native_186003 0.55 (max 0.61); a0a_shuf_186001 0.72 (max 0.77); a0a_shuf_186003 0.72 (max 0.83); i1_native_186001 0.55 (max 0.58); i1_shuf_186001 0.60 (max 0.68). The highest ranking score among the 25 new models is **a0a_shuf_186003 m0 (0.83; ipTM 0.59)**, a shufRNA complex. `fraction_disordered` is 0.50–0.54 for A0A0E0RS31 (15 models) vs 0.19–0.26 for I1RW29 (10 models); the +0.5·fraction_disordered term adds ≈+0.13–0.16 to the A0A0E0RS31 ranking scores — the same formula-level discordance with interface metrics reported in the v1.2.0 core, not an algorithm defect. Note also that `ranking_score` **contains 0.8·ipTM**, so it is not independent of interface confidence and cannot serve as an independent confirmation of interface prediction confidence.

### S1.7 Honest interpretation and limitations of the v1.3.0 supplement

1. **No motif-selective AF3 interface-confidence advantage; does not refute biological specificity.** Under a sequence-specific recognition model the native motif RNA should show higher interface prediction confidence than a composition-matched shuffle for the protein whose downstream region carries the motif (A0A0E0RS31). Instead shufRNA is higher for **both** proteins in the 2×2 design (A0A0E0RS31 median ipTM 0.46 vs 0.24; I1RW29 0.47 vs 0.40; min PAE 9.15 vs 14.2 Å and 5.1 vs 7.7 Å), and the seed-matched 5×5 cross-pair comparisons agree (23/25, 24/25, 21/25 model pairs). **Recommended wording:** “In the protein and RNA conditions tested, no AF3 interface-confidence advantage supporting selective recognition of the AUACGUU motif was observed, and higher confidence was repeatedly observed with the composition-matched shuffle. This does not reach the stage of refuting biological sequence-specific recognition itself.” (국문: “시험한 단백질 및 RNA 조건에서 AUACGUU 모티프에 대한 선택적 인식을 지지하는 AF3 계면 신뢰도 우위는 관찰되지 않았으며, 조성 보존 셔플에서 오히려 높은 신뢰도가 반복 관찰되었다. 생물학적 특이 인식 자체를 기각하는 단계는 아니다.”) The effect is consistent with non-specific / composition-like binding, but could also reflect sequence-context features or a terminal 3-bp stem of the single shuffled RNA (S1.4). It is not proof of binding, not an affinity measurement, and not a disproof of the conjectured cleavage/circularization.
2. **What changed relative to v1.2.0.** The v1.2.0 'paralog higher with native RNA' direction replicates across seeds for the native RNA (I1RW29 0.43/0.40 vs A0A0E0RS31 0.23/0.24 ipTM). The previously missing fourth cell (I1RW29 × shufRNA, 0.47) shows that the protein difference is RNA-dependent: with shufRNA the two proteins have nearly equal ipTM (0.47 vs 0.46) although I1RW29 still has the lower min PAE (5.1 vs 9.15 Å). This is a descriptive interaction, not an inferentially tested effect.
3. **No inferential statistics.** The 5 models per job are 5 diffusion samples from one seed (pseudo-replicates); the 2×2 seed allocation is unbalanced (A0A0E0RS31 × shufRNA has 2 seeds, the other cells 1 seed in the five v1.3.0 jobs; 2/3/2/1 seeds across all 8 jobs). No inferential statistics (no significance tests or interval estimates) are reported.
4. **Single shufRNA sequence (terminal 3-bp reverse complement); 15-nt RNA; local overlaps; no binding measurement.** See S1.4 (one shuffled sequence, its own dinucleotide/positional context, and the terminal 3-bp Watson–Crick reverse complement C1–G15, A2–U14, U3–A13 that could form a 3-bp terminal stem), S1.5 (23/25 new models carry < 2.0 Å local overlaps despite `has_clash = 0.0`), and the v1.2.0 core limitations (15-nt RNA, 4-nt flanks; the 1-nt variant C8→G8 (seed 186004) and a protein-only apo baseline were NOT executed/run; AF3 interface prediction confidence is not binding or affinity; no wet-lab data; not peer reviewed).
5. **Status.** v1.3.0 supplement is on GitHub main (commit e99a281; Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.3.0 Release or Zenodo record). The v1.2.0 core 15-model numbers are unchanged.

### S1.8 Figure 4

- Figure 4 — `figures/fig4_v130_2x2_25models.png` (+ `.pdf`, 300 dpi): 25-model scatter + median/range for (A) ipTM, (B) min PAE A→B, (C) RNA all-atom pLDDT and (D) 2.0–3.5 Å contacts, grouped by the five v1.3.0 jobs (2×2 cells), with v1.2.0 reference medians in the panel notes.

## Appendix D. v1.3.0 per-model table (25 models)

| Job | m | seed | ipTM | pTM | rank | has_clash | fd | Cα pLDDT | RNA pLDDT | min PAE A→B | med PAE A→B | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist | DUF pLDDT | non-DUF pLDDT | nt 5–11 <3.5 Å | scissile nt 6–7 |
| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A·N3 | 0 | 186003 | 0.32 | 0.44 | 0.61 | 0.0 | 0.53 | 67.30 | 31.28 | 11.3 | 28.8 | 77 | 64 | 13 | 0.79 | 93.14 | 50.39 | 75 | 2 |
| A·N3 | 1 | 186003 | 0.24 | 0.44 | 0.55 | 0.0 | 0.53 | 67.99 | 28.24 | 15.5 | 28.6 | 45 | 45 | 0 | 2.15 | 93.35 | 51.36 | 38 | 23 |
| A·N3 | 2 | 186003 | 0.24 | 0.44 | 0.55 | 0.0 | 0.53 | 67.55 | 28.26 | 14.1 | 30.1 | 64 | 63 | 1 | 1.93 | 93.16 | 50.73 | 16 | 0 |
| A·N3 | 3 | 186003 | 0.22 | 0.44 | 0.53 | 0.0 | 0.53 | 68.15 | 26.86 | 14.2 | 28.7 | 153 | 135 | 18 | 0.88 | 92.42 | 52.02 | 67 | 0 |
| A·N3 | 4 | 186003 | 0.18 | 0.43 | 0.50 | 0.0 | 0.54 | 67.72 | 24.44 | 19.2 | 30.8 | 1 | 1 | 0 | 3.33 | 92.73 | 51.21 | 1 | 1 |
| A·S1 | 0 | 186001 | 0.52 | 0.45 | 0.77 | 0.0 | 0.53 | 67.30 | 40.09 | 8.3 | 30.0 | 65 | 60 | 5 | 0.88 | 93.08 | 50.29 | 25 | 0 |
| A·S1 | 1 | 186001 | 0.48 | 0.44 | 0.74 | 0.0 | 0.53 | 67.92 | 39.91 | 7.8 | 30.6 | 78 | 76 | 2 | 1.80 | 92.58 | 51.43 | 32 | 0 |
| A·S1 | 2 | 186001 | 0.46 | 0.44 | 0.72 | 0.0 | 0.54 | 67.35 | 36.41 | 9.2 | 30.3 | 97 | 96 | 1 | 1.99 | 92.19 | 50.81 | 82 | 36 |
| A·S1 | 3 | 186001 | 0.40 | 0.44 | 0.66 | 0.0 | 0.51 | 66.99 | 31.97 | 10.4 | 29.9 | 84 | 80 | 4 | 1.28 | 92.67 | 50.02 | 82 | 41 |
| A·S1 | 4 | 186001 | 0.28 | 0.44 | 0.59 | 0.0 | 0.54 | 67.02 | 28.70 | 11.1 | 29.6 | 72 | 68 | 4 | 1.67 | 92.54 | 50.12 | 68 | 45 |
| A·S3 | 0 | 186003 | 0.59 | 0.46 | 0.83 | 0.0 | 0.53 | 69.14 | 45.68 | 7.5 | 28.5 | 83 | 81 | 2 | 1.60 | 92.89 | 53.06 | 53 | 21 |
| A·S3 | 1 | 186003 | 0.53 | 0.45 | 0.77 | 0.0 | 0.52 | 68.03 | 45.26 | 7.0 | 29.2 | 64 | 62 | 2 | 1.45 | 92.31 | 51.66 | 39 | 3 |
| A·S3 | 2 | 186003 | 0.46 | 0.44 | 0.72 | 0.0 | 0.53 | 67.82 | 37.07 | 9.1 | 28.8 | 110 | 104 | 6 | 1.21 | 92.36 | 51.49 | 104 | 48 |
| A·S3 | 3 | 186003 | 0.34 | 0.44 | 0.61 | 0.0 | 0.50 | 67.38 | 31.89 | 12.2 | 28.9 | 128 | 116 | 12 | 1.27 | 92.48 | 50.62 | 120 | 36 |
| A·S3 | 4 | 186003 | 0.31 | 0.44 | 0.60 | 0.0 | 0.53 | 67.28 | 32.68 | 12.7 | 29.8 | 110 | 99 | 11 | 0.63 | 92.54 | 50.54 | 14 | 0 |
| I·N1 | 0 | 186001 | 0.44 | 0.58 | 0.58 | 0.0 | 0.23 | 70.59 | 33.65 | 6.7 | 20.9 | 116 | 104 | 12 | 1.12 | 91.61 | 59.56 | 79 | 39 |
| I·N1 | 1 | 186001 | 0.40 | 0.56 | 0.56 | 0.0 | 0.26 | 69.66 | 34.23 | 7.0 | 20.1 | 134 | 128 | 6 | 1.24 | 91.05 | 58.56 | 131 | 74 |
| I·N1 | 2 | 186001 | 0.40 | 0.57 | 0.55 | 0.0 | 0.24 | 70.18 | 32.47 | 7.7 | 22.2 | 82 | 79 | 3 | 1.19 | 91.25 | 59.17 | 62 | 39 |
| I·N1 | 3 | 186001 | 0.31 | 0.58 | 0.46 | 0.0 | 0.20 | 70.41 | 27.17 | 10.8 | 24.7 | 127 | 120 | 7 | 1.33 | 91.31 | 59.40 | 81 | 1 |
| I·N1 | 4 | 186001 | 0.30 | 0.56 | 0.46 | 0.0 | 0.21 | 70.30 | 25.15 | 9.2 | 22.5 | 89 | 86 | 3 | 1.14 | 90.94 | 59.36 | 61 | 33 |
| I·S1 | 0 | 186001 | 0.58 | 0.59 | 0.68 | 0.0 | 0.19 | 70.17 | 44.45 | 4.3 | 13.6 | 195 | 177 | 18 | 0.45 | 91.03 | 59.11 | 153 | 74 |
| I·S1 | 1 | 186001 | 0.53 | 0.58 | 0.65 | 0.0 | 0.22 | 69.93 | 41.24 | 5.1 | 19.8 | 71 | 66 | 5 | 0.30 | 90.86 | 58.90 | 68 | 20 |
| I·S1 | 2 | 186001 | 0.47 | 0.58 | 0.60 | 0.0 | 0.22 | 70.34 | 38.30 | 5.0 | 20.9 | 86 | 80 | 6 | 0.88 | 91.27 | 59.28 | 56 | 39 |
| I·S1 | 3 | 186001 | 0.42 | 0.58 | 0.55 | 0.0 | 0.19 | 70.21 | 37.30 | 7.5 | 17.5 | 118 | 108 | 10 | 1.33 | 90.27 | 59.40 | 118 | 65 |
| I·S1 | 4 | 186001 | 0.33 | 0.58 | 0.48 | 0.0 | 0.21 | 69.94 | 27.98 | 12.0 | 17.9 | 106 | 103 | 3 | 1.42 | 90.04 | 59.03 | 64 | 1 |

Job keys: N3 = A0A0E0RS31 + native (186003); S1 = A0A0E0RS31 + shufRNA (186001); S3 = A0A0E0RS31 + shufRNA (186003); I·N1 = I1RW29 + native (186001); I·S1 = I1RW29 + shufRNA (186001). `nt 5–11` and `scissile nt 6–7` are positions in the 15-mer (for shufRNA these columns are the same positional window, not a motif). 2.0–3.5 Å = contacts < 3.5 Å minus pairs < 2.0 Å.


## Supplement S2 (v1.4.0) — dinucleotide-matched S2/S3 control RNAs and the I1RW29 × shufRNA seed-186003 replicate (2026-12-29 evening; 5 jobs × 5 models = 25 models, template-free)

### S2.1 Scope, design and verification

**Why this supplement exists.** The 95-model independent statistical audit (ChatGPT, 2026-12-29 20:33 KST) recomputed the 35 new models and the 60 stored models and returned two corrections plus a new control design. On the evening of 2026-12-29 (KST) five further AlphaFold Server v3 (AF3) jobs were executed — 5 jobs × 5 models = **25 further models** — (i) the **dinucleotide-matched control RNAs S2 (`AUAUAUCGUUACCUC`) and S3 (`AUAUUAUCGUACCUC`)** with A0A0E0RS31 and I1RW29 (seed 186001), and (ii) the **I1RW29 × shufRNA seed-186003** replicate that closes the seed-186003 shufRNA cell. All 25 models are template-free (`useStructureTemplate: false` in 5/5 job requests, 0 `templates/` directories, 0 `_ma_template` rows in 25/25 mmCIF) and `has_clash = 0.0` in 25/25 summaries. Packaged inputs: `inputs/v140/` (5 JSONs, object-identical to the submitted `job_request.json`); raw AF3 output root `tmp/af3_today_pm/186_*` (not redistributed). With the v1.2.0 core (3 jobs) and the v1.3.0 supplement (5 jobs) the package now holds **13 jobs × 5 models = 65 models**.

| Job key | Protein (length) + RNA | Seed | Job name | Tokens | Input |
| :-: | --- | ---: | --- | ---: | --- |
| **a0a_s2_186001** (A·D2) | A0A0E0RS31 (425 aa) + `AUAUAUCGUUACCUC` | 186001 | `CONJ186_A0A0E0RS31_S2_seed186001` | 440 | `inputs/v140/CONJ186_A0A0E0RS31_S2_seed186001.json` |
| **a0a_s3_186001** (A·D3) | A0A0E0RS31 (425 aa) + `AUAUUAUCGUACCUC` | 186001 | `CONJ186_A0A0E0RS31_S3_seed186001` | 440 | `inputs/v140/CONJ186_A0A0E0RS31_S3_seed186001.json` |
| **i1_s2_186001** (I·D2) | I1RW29 (364 aa) + `AUAUAUCGUUACCUC` | 186001 | `CONJ186_I1RW29_S2_seed186001` | 379 | `inputs/v140/CONJ186_I1RW29_S2_seed186001.json` |
| **i1_s3_186001** (I·D3) | I1RW29 (364 aa) + `AUAUUAUCGUACCUC` | 186001 | `CONJ186_I1RW29_S3_seed186001` | 379 | `inputs/v140/CONJ186_I1RW29_S3_seed186001.json` |
| **i1_shuf_186003** (I·Sh3) | I1RW29 (364 aa) + `CAUUCUAAUCUCAUG` | 186003 | `CONJ186_I1RW29_shufRNA_seed186003` | 379 | `inputs/v140/CONJ186_I1RW29_shufRNA_seed186003.json` |

Short keys used below: **A·D2** = A0A0E0RS31 + S2; **A·D3** = A0A0E0RS31 + S3; **I·D2** = I1RW29 + S2; **I·D3** = I1RW29 + S3; **I·Sh3** = I1RW29 + shufRNA (seed 186003). Seed-matched native references come from the v1.2.0 core (`native` = A0A0E0RS31 + native RNA seed 186001; `paralog` = I1RW29 + native RNA seed 186003) and the v1.3.0 supplement (`a0a_native_186003`, `i1_native_186001`). Every chain claim was re-verified per model from the output mmCIF and full-data JSON: chain A = exact input protein sequence (425 / 364 aa), chain B = exact 15-nt RNA (`AUAUAUCGUUACCUC`, `AUAUUAUCGUACCUC` or `CAUUCUAAUCUCAUG`), token counts A 425/364, B 15 (440 / 379 tokens), heavy atoms A 3,375 / 2,912, B 312; `chain_pair_iptm[0][1] = iptm`; full-data PAE minimum agrees with the summary `chain_pair_pae_min` within 0.05 Å; mmCIF pLDDT agrees with full-data `atom_plddts` within 0.10. `results/v140_controls_summary.json` (identical block at `results/summary_metrics.json → v14_dinuc_controls_supplement`) holds every per-model value; CSVs: `results/v140_models_25.csv`, `v140_clashes_25.csv`, `v140_clashes_summary_25.csv`, `v140_contacts_per_nucleotide_25.csv`.

**PAE direction note.** The repository convention is the protein→RNA (A→B) summary field `chain_pair_pae_min[0][1]`. For the three I1RW29 jobs of this batch the hand-off PAE_min arrays equal the per-model minimum over both directions min(A→B, B→A); the A→B summary medians are **6.20 / 5.68 / 6.09 Å** (I·Sh3 / I·D2 / I·D3) and the B→A summary medians are 7.12 / 5.19 / 6.11 Å. On the consistent A→B convention the I1RW29 ΔPAE values are −2.62, −1.02, −2.04 and −1.63 Å (shufRNA 186001, shufRNA 186003, S2, S3), not −2.53 / −1.90 Å for S2 / S3 (which used the B→A-lower medians). Per-model B→A values are stored as `pae_min_B_to_A`.

### S2.2 Per-job summary — 25 models (descriptive only)

**Table S4.** Per-job ranges (5 models) and medians. `min PAE A→B` is from the full-data PAE matrix (0.1 Å); the summary `chain_pair_pae_min` median is given in parentheses. Contacts are protein–RNA heavy-atom atom pairs; 2.0–3.5 Å excludes pairs < 2.0 Å.

| Job (seed) | ipTM | pTM | min PAE A→B Å (full-data) | summary PAE med | RNA pLDDT | Cα pLDDT | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist Å | ranking | fd |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **a0a_s2_186001** (seed 186001) | 0.30–0.47 (med 0.43) | 0.44–0.45 (med 0.44) | 6.3–8.0 (med 7.2) | 7.19 | 30.8–42.8 (med 40.4) | 67.54–68.32 (med 67.89) | 35–85 (med 59) | 33–79 (med 58) | 0–13 (Σ 22) | 0.59–2.09 | 0.59–0.73 (med 0.70) | 0.53–0.54 |
| **a0a_s3_186001** (seed 186001) | 0.50–0.67 (med 0.55) | 0.45–0.45 (med 0.45) | 3.5–5.4 (med 5.2) | 5.15 | 43.1–54.8 (med 46.5) | 68.19–68.89 (med 68.25) | 64–92 (med 85) | 64–90 (med 82) | 0–3 (Σ 6) | 1.44–2.15 | 0.75–0.89 (med 0.79) | 0.53–0.54 |
| **i1_s2_186001** (seed 186001) | 0.40–0.57 (med 0.54) | 0.58–0.61 (med 0.60) | 4.8–7.0 (med 5.7) | 5.68 | 33.1–46.9 (med 43.7) | 71.34–73.03 (med 72.15) | 106–183 (med 129) | 101–171 (med 124) | 3–12 (Σ 35) | 0.56–1.48 | 0.54–0.68 (med 0.66) | 0.20–0.22 |
| **i1_s3_186001** (seed 186001) | 0.43–0.49 (med 0.44) | 0.56–0.58 (med 0.57) | 5.3–6.9 (med 6.1) | 6.09 | 34.3–36.8 (med 35.9) | 70.37–70.77 (med 70.60) | 79–138 (med 121) | 78–130 (med 117) | 1–14 (Σ 29) | 0.75–1.68 | 0.55–0.63 (med 0.57) | 0.20–0.23 |
| **i1_shuf_186003** (seed 186003) | 0.38–0.49 (med 0.42) | 0.57–0.58 (med 0.57) | 5.1–8.5 (med 6.2) | 6.20 | 32.2–38.1 (med 35.0) | 69.26–69.95 (med 69.74) | 85–215 (med 121) | 83–199 (med 113) | 2–17 (Σ 45) | 0.46–1.85 | 0.52–0.63 (med 0.56) | 0.21–0.24 |

### S2.3 Sequence-level verification of the S2/S3 controls and the hidden-bias disclosure

**Table S5.** Exhaustive sequence check of the dinucleotide-matched controls against the native 15-mer `AUAUAUACGUUCCUC`.

| RNA | Sequence | single-nt composition | dinucleotide counts | 5′/3′ 4-nt ends | AUACGUU | min mismatch to AUACGUU (7-mer windows) | positions differing from native | terminal 3-bp WC reverse complement |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **native** | `AUAUAUACGUUCCUC` | A4 U6 C4 G1 | same | AUAU / CCUC | yes | 0 | 0 (—) | none |
| **shuf** | `CAUUCUAAUCUCAUG` | A4 U6 C4 G1 | differs | CAUU / CAUG | no | 4 | 9 (1, 2, 3, 5, 8, 9, 10, 13, 15) | present |
| **S2** | `AUAUAUCGUUACCUC` | A4 U6 C4 G1 | same | AUAU / CCUC | no | 3 | 4 (7, 8, 9, 11) | none |
| **S3** | `AUAUUAUCGUACCUC` | A4 U6 C4 G1 | same | AUAU / CCUC | no | 3 | 4 (5, 6, 7, 11) | none |

**Exhaustive enumeration of the constraint space** (same single-nucleotide composition A4 U6 C4 G1, same dinucleotide counts AC1 AU3 CC1 CG1 CU1 GU1 UA3 UC2 UU1, first base A): **660** sequences → both 4-nt ends fixed **12** → AUACGUU minimal mismatch ≥ 3 **3** (AUAUAUCGUUACCUC, AUAUCGUAUUACCUC, AUAUUAUCGUACCUC) → exactly 4 differences from native **2** = exactly **S2 and S3** (of the four exactly-4-difference sequences inside the 12 — `AUAUAUCGUUACCUC`, `AUAUACGUAUUCCUC`, `AUAUUAUCGUACCUC`, `AUAUAUUACGUCCUC` — the other two lie closer to the motif, min mismatch < 3). S2 and S3 therefore satisfy: 15 nt; single-nucleotide composition and dinucleotide frequencies identical to native; both 4-nt ends preserved; AUACGUU removed (min 3 mismatches to the motif in any 7-nt window); 4 positions different from native (S2: nt 7, 8, 9, 11; S3: nt 5, 6, 7, 11); no terminal 3-bp Watson–Crick reverse complement.

**Hidden bias disclosed — the controls are not a proof of sequence non-specificity.** Both S2 and S3 **create `UCGU` and `UACC`** (absent from native) and **conserve `CGU`**; S2 also conserves `CGUU`. All **12/12** constraint-satisfying sequences (and 660/660 of the dinucleotide-matched space) conserve `CGU` (4/12 conserve `CGUU`; 6/12 create `UCGU`; 6/12 create `UACC`). The S2/S3 controls therefore test the necessity of the **full 7-nt AUACGUU motif**, not of the CGU core and not sequence non-specificity in general. In addition, **S3 carries an internal 3-bp stem candidate** — U2–A11, A3–U10 (Watson–Crick) and U4–G9 (G–U wobble) closing a 4-nt loop (nt 5–8) — absent from native and S2.

### S2.4 Effect sizes, cross pairs, leave-one-out and difference-in-differences (descriptive only)

**Table S6.** Seed-matched control-versus-native comparisons (job medians of 5 models). Δ = control − native; ΔPAE < 0 means the control has the lower (better) minimum PAE A→B (summary field). Cross pairs = 25 model pairs (5 native × 5 control); LOO = exclude one model from each side (25 combinations), range of ΔipTM.

| Protein | Control | Seed | native job → ipTM med | control job → ipTM med | ΔipTM med | ΔipTM mean | cross pairs control > native | LOO range | ΔPAE A→B Å | ΔRNA pLDDT |
| --- | :-: | ---: | --- | --- | ---: | ---: | :-: | ---: | ---: | ---: |
| A0A0E0RS31 | shufRNA | 186001 | v120_native_186001 → 0.230 | a0a_shuf_186001 → 0.460 | **+0.230** | +0.170 | **23/25** (ties 0) | +0.195 to +0.250 (25/25 > 0) | -6.33 | +8.78 |
| A0A0E0RS31 | shufRNA | 186003 | a0a_native_186003 → 0.240 | a0a_shuf_186003 → 0.460 | **+0.220** | +0.206 | **24/25** (ties 0) | +0.160 to +0.265 (25/25 > 0) | -5.03 | +8.83 |
| A0A0E0RS31 | S2 | 186001 | v120_native_186001 → 0.230 | a0a_s2_186001 → 0.430 | **+0.200** | +0.148 | **23/25** (ties 0) | +0.175 to +0.215 (25/25 > 0) | -8.32 | +12.77 |
| A0A0E0RS31 | S3 | 186001 | v120_native_186001 → 0.230 | a0a_s3_186001 → 0.550 | **+0.320** | +0.314 | **25/25** (ties 0) | +0.305 to +0.360 (25/25 > 0) | -10.36 | +18.84 |
| I1RW29 | shufRNA | 186001 | i1_native_186001 → 0.400 | i1_shuf_186001 → 0.470 | **+0.070** | +0.096 | **21/25** (ties 0) | +0.045 to +0.145 (25/25 > 0) | -2.62 | +5.83 |
| I1RW29 | shufRNA | 186003 | v120_paralog_186003 → 0.430 | i1_shuf_186003 → 0.420 | **-0.010** | +0.004 | **14/25** (ties 0) | -0.040 to +0.030 (12/25 > 0) | -1.02 | +1.16 |
| I1RW29 | S2 | 186001 | i1_native_186001 → 0.400 | i1_s2_186001 → 0.540 | **+0.140** | +0.138 | **22/25** (ties 2) | +0.105 to +0.195 (25/25 > 0) | -2.04 | +11.25 |
| I1RW29 | S3 | 186001 | i1_native_186001 → 0.400 | i1_s3_186001 → 0.440 | **+0.040** | +0.086 | **22/25** (ties 2) | +0.040 to +0.105 (25/25 > 0) | -1.63 | +3.45 |

**Correction ① — I1RW29 native seed 186003 is 0.430 (v1.2.0 core `paralog` condition).** The existing raw data of `CONJ186_I1RW29_nativeRNA` (seed 186003) give ipTM **0.48, 0.46, 0.43, 0.37, 0.36 → median 0.430** (mean 0.420); the new I1RW29 × shufRNA seed 186003 gives 0.49, 0.44, 0.42, 0.39, 0.38 → median **0.420** (mean 0.424). **ΔipTM = -0.010 (median) / +0.004 (mean); leave-one-out -0.040 to +0.030** — effectively a **tie**. The I1RW29 shufRNA reversal therefore replicates at seed 186001 (+0.070, 21/25) but **not** at seed 186003 (−0.010, 14/25 > 0): **partial replication**.

**Table S7.** Protein-level difference-in-differences of the job-median ipTM, DiD = (A0A0E0RS31 control − A0A0E0RS31 native) − (I1RW29 control − I1RW29 native), with leave-one-out over the four 5-model conditions (5⁴ = 625 combinations).

| Control (seed) | A0A0E0RS31 Δ | I1RW29 Δ | DiD | LOO 625 range | LOO positive |
| :-: | ---: | ---: | ---: | ---: | :-: |
| shuf (186001) | +0.230 | +0.070 | **+0.160** | +0.050 to +0.205 | 625/625 |
| shuf (186003) | +0.220 | -0.010 | **+0.230** | +0.130 to +0.305 | 625/625 |
| S2 (186001) | +0.200 | +0.140 | **+0.060** | -0.020 to +0.110 | 535/625 |
| S3 (186001) | +0.320 | +0.040 | **+0.280** | +0.200 to +0.320 | 625/625 |

**Reading.** (i) For A0A0E0RS31 every control is higher than the seed-matched native RNA: shufRNA 186001 +0.230 (23/25), shufRNA 186003 +0.220 (24/25), S2 **+0.200** (23/25; native max 0.42 vs S2 min 0.30) and S3 **+0.320** (25/25; native max 0.42 < S3 min 0.50; leave-one-out of one model per side +0.305 to +0.360, 25/25 positive) — the A0A0E0RS31 reversal is a robust technical result. (ii) For I1RW29 the controls are higher at seed 186001 (shufRNA +0.070 21/25; S2 +0.140 22/25; S3 +0.040 22/25) while shufRNA seed 186003 is a tie (−0.010, 14/25); S2 and S3 were not run at seed 186003. (iii) The DiD is positive for all four controls (+0.160, +0.230, +0.060, +0.280; LOO 625-combination positive counts: shuf 186001 625/625, shuf 186003 625/625, S2 535/625, S3 625/625), i.e. the control advantage is larger for A0A0E0RS31. (iv) S3 is the strongest control for A0A0E0RS31 but carries an internal 3-bp stem (S2.3) and creates UCGU/UACC; none of S2/S3 is a clean 'sequence-non-specific' control.

### S2.5 Free-RNA secondary structure (ViennaRNA 2.8.0, 37 °C) — supplementary calculation

**Table S8.** Local ViennaRNA 2.8.0 (Python RNA module; 37 °C; free RNA, no protein; default dangles model 2): minimum free energy (MFE), probability of the fully unpaired structure, maximum base-pair probability, and the probability that the 3-pair stems form (sum of structure probabilities over all structures containing the three pairs).

| RNA | Sequence | MFE kcal/mol | P(fully unpaired) % | max bp probability % |
| :-: | :-: | ---: | ---: | ---: |
| **native** | `AUAUAUACGUUCCUC` | 0.00 (structure `...............`) | **99.01** | 0.208 |
| **shuf** | `CAUUCUAAUCUCAUG` | 0.00 (structure `...............`) | **98.14** | 0.770 |
| **S2** | `AUAUAUCGUUACCUC` | 0.00 (structure `...............`) | **96.61** | 1.204 |
| **S3** | `AUAUUAUCGUACCUC` | 0.00 (structure `...............`) | **97.30** | 1.628 |

3-pair stem probabilities (free RNA): **shufRNA terminal 3 bp** (nt 1–15, 2–14, 3–13; C1–G15, A2–U14, U3–A13) **0.6455%** (main structure `(((.........)))` 0.6418%; individual pair probabilities 0.75, 0.77, 0.69%); **S3 internal 3 bp** (nt 2–11, 3–10, 4–9; U2–A11, A3–U10, U4–G9 wobble) **1.2189%** (main structure `.(((....)))....` 1.2177%; individual pair probabilities 1.42, 1.63, 1.44%).

**External cross-check.** The independent 95-model audit (ChatGPT, 2026-12-29 20:33 KST; ViennaRNA 2.8.0, 37 °C) reported MFE 0.00 kcal/mol for all four RNAs, P(fully unpaired) 99.01% / 98.14% / 96.61% / 97.30% (native / shuf / S2 / S3) and stem probabilities 0.646% (shuf terminal 3 pairs) / 1.219% (S3 internal 3 pairs). The local calculation reproduces all four P(unpaired) values exactly (max |diff| 0.000 pp), MFE identically, and the stem probabilities within 0.0005 pp (local 0.6455% / 1.2189%). **Reading:** a stable free-RNA hairpin does not explain the result (MFE fully unpaired for all four; ≥96.6% unpaired in the ensemble; stem formation ≤ ~1.2% in free RNA). Protein-bound RNA structure induction cannot be excluded by this free-RNA calculation. The earlier 1.60% figure for the shuf terminal 3-bp reverse complement is a sequence-feature frequency among same-composition sequences — not a hairpin-formation probability (0.646% external / 0.6455% local).

### S2.6 Local <2.0 Å overlaps in the 25 new models (`has_clash = 0.0` again)

All **25/25** new summaries report `has_clash = 0.0`, yet recomputed protein–RNA heavy-atom pairs < 2.0 Å occur in **22/25 models** (**137 pairs**; 41 < 1.5 Å; global minimum **0.46 Å** at 8 ARG CZ – nt9 U O2') — local overlaps below the global clash thresholds. The 2.0–3.5 Å contact columns and Figure 5 use overlap-removed counts.

| Job | models with min dist < 2.0 Å | pairs < 2.0 Å | pairs < 1.5 Å | min dist range (Å) | pairs/model |
| --- | :-: | ---: | ---: | --- | :-: |
| a0a_s2_186001 | 4/5 | 22 | 7 | 0.59–2.09 | 0–13 |
| a0a_s3_186001 | 3/5 | 6 | 1 | 1.44–2.15 | 0–3 |
| i1_s2_186001 | 5/5 | 35 | 9 | 0.56–1.48 | 3–12 |
| i1_s3_186001 | 5/5 | 29 | 5 | 0.75–1.68 | 1–14 |
| i1_shuf_186003 | 5/5 | 45 | 19 | 0.46–1.85 | 2–17 |
| **Total** | **22/25** | **137** | **41** | **0.46** | — |

Shortest examples: i1_shuf_186003 m4 8 ARG CZ - nt9 U O2' 0.46 Å; i1_shuf_186003 m0 228 ASN OD1 - nt9 U OP2 0.47 Å; i1_s2_186001 m0 261 THR OG1 - nt4 U O2' 0.56 Å; a0a_s2_186001 m0 328 GLY CA - nt8 G OP2 0.59 Å; i1_shuf_186003 m4 8 ARG NH2 - nt9 U C2' 0.66 Å; a0a_s2_186001 m0 328 GLY O - nt8 G P 0.68 Å; i1_shuf_186003 m2 163 ARG CZ - nt11 U O4 0.69 Å. Complete pair list: `results/v140_clashes_25.csv`.

### S2.7 `ranking_score` in the 25 new models

All 25 ranking scores are reproduced by the official AF3 formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` (has_clash = 0) with max |residual| 0.007. Job-median ranking scores: a0a_s2_186001 0.70 (max 0.73); a0a_s3_186001 0.79 (max 0.89); i1_s2_186001 0.66 (max 0.68); i1_s3_186001 0.57 (max 0.63); i1_shuf_186003 0.56 (max 0.63). Highest: **a0a_s3_186001 m0 (0.89; ipTM 0.67)**. `fraction_disordered` is 0.53–0.54 for A0A0E0RS31 vs 0.20–0.24 for I1RW29; `ranking_score` contains 0.8·ipTM and is not an independent confirmation of interface confidence.

### S2.8 Interpretation, audit verdict and limitations of the v1.4.0 supplement

1. **A0A0E0RS31 — the native-motif hypothesis is not supported across controls.** Every control tested scores higher than the seed-matched native RNA for A0A0E0RS31: shufRNA seeds 186001/186003 (+0.230 / +0.220), dinucleotide-matched S2 (+0.200) and S3 (+0.320; 25/25 cross pairs, LOO +0.305 to +0.360). **Recommended wording:** “The hypothesis that the AUACGUU-containing native RNA gives higher AF3 interface prediction confidence in A0A0E0RS31 was not supported in these control conditions; the I1RW29 reversal replicated at seed 186001 but was effectively a tie at seed 186003. The terminal reverse complement of the original shuffle no longer explains the reversal, but absence of binding affinity, motif recognition and cleavage function is not proven.” (국문: “A0A0E0RS31에서 AUACGUU 함유 native RNA가 더 높은 계면 예측 신뢰도를 나타낼 것이라는 가설은 이번 대조 조건에서 지지되지 않았으며(조성·이염기 보존 셔플과 S2/S3 대조 모두 우세), I1RW29의 역전은 seed 186001에서만 재현되고 seed 186003에서는 사실상 동률이었다. 기존 셔플의 말단 역상보성만으로 역전을 설명하기도 어려워졌다. 다만 실제 결합 친화도, 모티프 인식 및 절단 기능의 부재까지 입증되지는 않았다.”)
2. **I1RW29 — partial replication.** shufRNA seed 186001 +0.070 (21/25) but seed 186003 −0.010 (native 0.430 vs shufRNA 0.420; mean +0.004; LOO −0.040 to +0.030) — a tie. S2 (+0.140) and S3 (+0.040) are higher at seed 186001 only. The protein-level DiD remains positive for every control (+0.160, +0.230, +0.060, +0.280).
3. **The terminal reverse complement alone no longer explains the reversal.** The dinucleotide-matched controls S2/S3 have no terminal 3-bp reverse complement, yet they also score above native for A0A0E0RS31 — and free-RNA ViennaRNA shows the shufRNA terminal stem and the S3 internal stem both form in ≤ ~1.2% of the free-RNA ensemble.
4. **What the controls do and do not prove.** S2/S3 are controls for the necessity of the full AUACGUU motif only: they create UCGU and UACC and conserve CGU (CGU in 12/12 constraint-satisfying sequences, 660/660 of the dinucleotide-matched space); S2 also conserves CGUU; S3 carries an internal 3-bp stem (U2–A11, A3–U10, U4–G9). They are not a proof of sequence non-specificity in general, and not a proof of absence of binding, affinity, motif recognition or cleavage.
5. **Independent audit verdict (ChatGPT 95-model audit, 2026-12-29 20:33 KST).** #186 S2/S3 control design: pass with residual bias (통과, 잔여 편향 존재); A0A0E0RS31 reversal: robust technical result (견고한 기술적 결과); I1RW29 reversal: partial replication (부분 재현); #186 v1.4.0 supplement: **GO**.
6. **No inferential statistics.** The 5 models per job are 5 diffusion samples from one seed (pseudo-replicates) and AF3 m0–m4 are ranked models, not independent replicates; all cross-pair counts, leave-one-out ranges and difference-in-differences are descriptive quantities. No significance tests or interval estimates are reported.
7. **Status.** v1.4.0 supplement is on GitHub main (commit 0e701e5; Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.4.0 Release or Zenodo record). The v1.2.0 core 15-model numbers and the v1.3.0 25-model numbers are unchanged.

### S2.9 Figure 5

- Figure 5 — `figures/fig5_v140_dinuc_controls.png` (+ `.pdf`, 300 dpi): (A) ipTM per job for the v1.4.0 controls and seed-matched references; (B) ΔipTM (control − seed-matched native) for the 8 comparisons with cross-pair counts; (C) minimum PAE A→B; (D) free-RNA ViennaRNA P(fully unpaired) and the 3-pair stem probabilities.

## Appendix E. v1.4.0 per-model table (25 models)

| Job | m | seed | ipTM | pTM | rank | has_clash | fd | Cα pLDDT | RNA pLDDT | min PAE A→B | med PAE A→B | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist | DUF pLDDT | non-DUF pLDDT | nt 5–11 <3.5 Å | scissile nt 6–7 |
| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A·D2 | 0 | 186001 | 0.47 | 0.45 | 0.73 | 0.0 | 0.54 | 67.89 | 42.84 | 6.3 | 30.4 | 78 | 65 | 13 | 0.59 | 92.55 | 51.46 | 71 | 6 |
| A·D2 | 1 | 186001 | 0.44 | 0.44 | 0.71 | 0.0 | 0.54 | 68.32 | 40.98 | 6.5 | 28.6 | 59 | 58 | 1 | 1.57 | 93.13 | 51.82 | 49 | 5 |
| A·D2 | 2 | 186001 | 0.43 | 0.45 | 0.70 | 0.0 | 0.53 | 67.81 | 40.40 | 7.2 | 29.6 | 39 | 39 | 0 | 2.09 | 92.85 | 51.20 | 30 | 0 |
| A·D2 | 3 | 186001 | 0.39 | 0.44 | 0.67 | 0.0 | 0.54 | 67.54 | 37.29 | 8.0 | 29.4 | 35 | 33 | 2 | 1.82 | 92.73 | 50.90 | 29 | 0 |
| A·D2 | 4 | 186001 | 0.30 | 0.44 | 0.59 | 0.0 | 0.53 | 67.92 | 30.78 | 7.4 | 29.5 | 85 | 79 | 6 | 1.17 | 92.32 | 51.78 | 85 | 6 |
| A·D3 | 0 | 186001 | 0.67 | 0.45 | 0.89 | 0.0 | 0.53 | 68.89 | 54.80 | 3.5 | 29.9 | 74 | 74 | 0 | 2.15 | 92.81 | 52.67 | 74 | 12 |
| A·D3 | 1 | 186001 | 0.61 | 0.45 | 0.85 | 0.0 | 0.54 | 68.38 | 49.75 | 4.5 | 28.8 | 85 | 82 | 3 | 1.57 | 92.24 | 52.31 | 75 | 5 |
| A·D3 | 2 | 186001 | 0.55 | 0.45 | 0.79 | 0.0 | 0.53 | 68.25 | 45.99 | 5.3 | 29.6 | 88 | 87 | 1 | 1.95 | 93.25 | 51.54 | 88 | 16 |
| A·D3 | 3 | 186001 | 0.53 | 0.45 | 0.78 | 0.0 | 0.53 | 68.20 | 46.47 | 5.2 | 29.1 | 92 | 90 | 2 | 1.44 | 93.16 | 51.49 | 88 | 21 |
| A·D3 | 4 | 186001 | 0.50 | 0.45 | 0.75 | 0.0 | 0.53 | 68.19 | 43.13 | 5.4 | 29.9 | 64 | 64 | 0 | 2.14 | 93.27 | 51.50 | 64 | 6 |
| I·D2 | 0 | 186001 | 0.57 | 0.60 | 0.68 | 0.0 | 0.22 | 72.37 | 46.85 | 5.9 | 14.3 | 183 | 171 | 12 | 0.56 | 91.53 | 61.76 | 94 | 13 |
| I·D2 | 1 | 186001 | 0.56 | 0.61 | 0.67 | 0.0 | 0.21 | 73.03 | 45.81 | 4.8 | 15.8 | 129 | 124 | 5 | 1.26 | 91.66 | 62.56 | 62 | 26 |
| I·D2 | 2 | 186001 | 0.54 | 0.60 | 0.66 | 0.0 | 0.21 | 72.15 | 43.72 | 5.5 | 15.6 | 121 | 118 | 3 | 1.00 | 91.65 | 61.44 | 64 | 18 |
| I·D2 | 3 | 186001 | 0.47 | 0.58 | 0.59 | 0.0 | 0.20 | 71.34 | 37.54 | 5.7 | 19.6 | 106 | 101 | 5 | 1.48 | 90.58 | 60.71 | 36 | 21 |
| I·D2 | 4 | 186001 | 0.40 | 0.58 | 0.54 | 0.0 | 0.21 | 71.61 | 33.15 | 7.0 | 20.5 | 144 | 134 | 10 | 1.27 | 90.80 | 60.97 | 50 | 18 |
| I·D3 | 0 | 186001 | 0.49 | 0.58 | 0.63 | 0.0 | 0.23 | 70.60 | 36.77 | 5.3 | 19.1 | 134 | 130 | 4 | 1.30 | 91.45 | 59.63 | 79 | 16 |
| I·D3 | 1 | 186001 | 0.48 | 0.57 | 0.60 | 0.0 | 0.21 | 70.57 | 36.57 | 6.9 | 19.3 | 79 | 78 | 1 | 1.68 | 91.53 | 59.54 | 52 | 12 |
| I·D3 | 2 | 186001 | 0.44 | 0.57 | 0.57 | 0.0 | 0.21 | 70.71 | 34.30 | 6.7 | 20.9 | 121 | 117 | 4 | 0.75 | 91.40 | 59.72 | 53 | 12 |
| I·D3 | 3 | 186001 | 0.44 | 0.57 | 0.56 | 0.0 | 0.20 | 70.77 | 34.65 | 5.4 | 21.2 | 138 | 124 | 14 | 1.07 | 91.60 | 59.76 | 46 | 21 |
| I·D3 | 4 | 186001 | 0.43 | 0.56 | 0.55 | 0.0 | 0.20 | 70.37 | 35.92 | 6.1 | 21.2 | 100 | 94 | 6 | 1.34 | 91.28 | 59.38 | 35 | 5 |
| I·Sh3 | 0 | 186003 | 0.49 | 0.57 | 0.63 | 0.0 | 0.24 | 69.26 | 38.09 | 5.8 | 15.3 | 215 | 199 | 16 | 0.47 | 90.89 | 58.02 | 195 | 52 |
| I·Sh3 | 1 | 186003 | 0.44 | 0.57 | 0.57 | 0.0 | 0.21 | 69.95 | 35.99 | 5.1 | 18.5 | 121 | 117 | 4 | 1.79 | 91.12 | 58.85 | 119 | 42 |
| I·Sh3 | 2 | 186003 | 0.42 | 0.58 | 0.56 | 0.0 | 0.22 | 69.82 | 35.02 | 6.2 | 19.4 | 93 | 87 | 6 | 0.69 | 91.08 | 58.71 | 90 | 38 |
| I·Sh3 | 3 | 186003 | 0.39 | 0.58 | 0.53 | 0.0 | 0.21 | 69.59 | 32.78 | 8.5 | 21.5 | 85 | 83 | 2 | 1.85 | 90.38 | 58.56 | 82 | 33 |
| I·Sh3 | 4 | 186003 | 0.38 | 0.57 | 0.52 | 0.0 | 0.21 | 69.74 | 32.18 | 6.6 | 17.3 | 130 | 113 | 17 | 0.46 | 90.42 | 58.77 | 128 | 42 |

Job keys: A·D2 = A0A0E0RS31 + S2 (186001); A·D3 = A0A0E0RS31 + S3 (186001); I·D2 = I1RW29 + S2 (186001); I·D3 = I1RW29 + S3 (186001); I·Sh3 = I1RW29 + shufRNA (186003). `nt 5–11` and `scissile nt 6–7` are positions in the 15-mer (for controls these are the same positional window, not a motif). 2.0–3.5 Å = contacts < 3.5 Å minus pairs < 2.0 Å.


## Supplement S3 (v1.5.0) — 2×2×2 seed-186003 completion: S2/S3 control RNAs × A0A0E0RS31/I1RW29 × seed 186003 (4 jobs × 5 models = 20 new models; 85 unique models; template-free)

### S3.1 Scope, design, archive extraction and verification

**Why this supplement exists.** The v1.4.0 supplement ran the dinucleotide-matched control RNAs S2 (`AUAUAUCGUUACCUC`) and S3 (`AUAUUAUCGUACCUC`) with both proteins at seed 186001 only. Building on 2026-12-30 (KST) four further AlphaFold Server v3 (AF3) jobs applied the same two controls to both proteins at **seed 186003** — 4 jobs × 5 models = **20 new models** — which closes the balanced **2×2×2 core** (protein {A0A0E0RS31, I1RW29} × RNA {S2, S3} × seed {186001, 186003} = 8 cells × 5 models = **40 models**). All 20 new models are template-free (`useStructureTemplate: false` 4/4, 0 `templates/` directories, 0 `_ma_template` rows in 20/20 mmCIF) and `has_clash = 0.0` in 20/20 summaries. With the 65 existing models (v1.2.0 core 15, v1.3.0 supplement 25, v1.4.0 supplement 25) the package now holds **65 + 20 = 85 unique models** (17 jobs × 5): 40 in the balanced 2×2×2 core, 20 seed-matched native reference models (4 jobs) and 25 shufRNA / prior control models (5 jobs).

**Raw archives.** Four AF3 `.zip` archives under `attachments/2026-12-30/` (`fold_conj186_<stem>-<hash>.zip`) were extracted cleanly (member bytes verified; 19 files each; every extracted file byte-identical to its archive member) into `tmp/af3_2026-12-30/{1_186_A0A_S2_186003, 2_186_A0A_S3_186003, 3_186_I1RW29_S2_186003, 4_186_I1RW29_S3_186003}/`. The unrelated #135 folders in the same tmp directory (`5_135_native_135002`, `6_135_GCex_135002`) were not read or written. Zip SHA-256: `a0a_s2_186003` 5dbc06b4252890b04eb34be985c183fb4982453426388916fa79eaf1bd134d35; `a0a_s3_186003` ff1234dfceccd879280a3b1cb3e278361e9989d8d401355eeedb31c9f7327206; `i1_s2_186003` 83a18db5cc774e28ad7413fdcb977f06c95471428009d5e79e1f030cbb1f70a1; `i1_s3_186003` 33dabd4bb6e959bbb46a5a0b9ca087e45e5af3af23598a977eaec486270f4f59. Per-file SHA-256 of all extracted raw files is stored in `results/v150_2x2x2_summary.json → raw_archives.jobs.*.raw_files_sha256`.

| Job key | Short | Protein (length) + RNA | Seed | Job name | Tokens | Input |
| :-: | :-: | --- | ---: | --- | ---: | --- |
| **a0a_s2_186003** (A·D2-3) | A·D2-3 | A0A0E0RS31 (425 aa) + `AUAUAUCGUUACCUC` | 186003 | `CONJ186_A0A0E0RS31_S2_seed186003` | 440 | `inputs/v150/CONJ186_A0A0E0RS31_S2_seed186003.json` |
| **a0a_s3_186003** (A·D3-3) | A·D3-3 | A0A0E0RS31 (425 aa) + `AUAUUAUCGUACCUC` | 186003 | `CONJ186_A0A0E0RS31_S3_seed186003` | 440 | `inputs/v150/CONJ186_A0A0E0RS31_S3_seed186003.json` |
| **i1_s2_186003** (I·D2-3) | I·D2-3 | I1RW29 (364 aa) + `AUAUAUCGUUACCUC` | 186003 | `CONJ186_I1RW29_S2_seed186003` | 379 | `inputs/v150/CONJ186_I1RW29_S2_seed186003.json` |
| **i1_s3_186003** (I·D3-3) | I·D3-3 | I1RW29 (364 aa) + `AUAUUAUCGUACCUC` | 186003 | `CONJ186_I1RW29_S3_seed186003` | 379 | `inputs/v150/CONJ186_I1RW29_S3_seed186003.json` |

Every chain claim was re-verified per model from the output mmCIF and full-data JSON: **chain order = submitted order** `[proteinChain, rnaSequence]` → output `label_asym_id` **A = protein** (425 aa A0A0E0RS31 / 364 aa I1RW29), **B = 15-nt RNA** (`AUAUAUCGUUACCUC` or `AUAUUAUCGUACCUC`), no chain rearrangement in any of the 20 models; token counts A 425/364, B 15 (440 / 379 tokens); heavy atoms A 3,375 / 2,912, B 312; `chain_pair_iptm[0][1] = iptm`; full-data PAE minimum agrees with the summary `chain_pair_pae_min` within 0.05 Å; mmCIF pLDDT agrees with full-data `atom_plddts` within 0.10. Packaged inputs in `inputs/v150/` are object-identical to the submitted `job_request.json` files.

**PAE direction note.** The repository convention is the protein→RNA (A→B) summary field `chain_pair_pae_min[0][1]`. B→A summary medians of the four new jobs — A·D2-3 8.68 Å, A·D3-3 4.57 Å, I·D2-3 5.39 Å, I·D3-3 6.18 Å (full-data B→A: 8.7 / 4.6 / 5.4 / 6.2 Å) — are reported separately and never mixed with A→B. Per-model values: `results/v150_models_20.csv`; per-nucleotide contacts (`<3.5 Å` per nt): `results/v150_contacts_per_nucleotide_20.csv` (300 rows).

### S3.2 Per-job summary — 20 new models (descriptive only)

**Table S11.** Per-job ranges (5 models) and medians. `min PAE A→B` is from the full-data PAE matrix (0.1 Å); the summary `chain_pair_pae_min` median is given in parentheses. Contacts are protein–RNA heavy-atom atom pairs; 2.0–3.5 Å excludes pairs < 2.0 Å.

| Job (seed) | ipTM | pTM | min PAE A→B Å (full-data) | summary PAE med | RNA pLDDT | Cα pLDDT | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist Å | ranking | fd |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **a0a_s2_186003** (seed 186003) | 0.22–0.46 (med 0.42) | 0.44–0.45 (med 0.44) | 6.5–11.9 (med 7.1) | 7.08 | 26.6–41.8 (med 40.0) | 67.62–69.06 (med 68.12) | 45–155 (med 80) | 43–143 (med 73) | 2–12 (Σ 39) | 0.61–1.77 | 0.53–0.71 (med 0.69) | 0.51–0.54 |
| **a0a_s3_186003** (seed 186003) | 0.60–0.67 (med 0.64) | 0.45–0.46 (med 0.45) | 3.6–4.4 (med 3.9) | 3.91 | 51.4–55.5 (med 53.2) | 68.34–69.48 (med 68.91) | 67–127 (med 73) | 65–117 (med 71) | 0–10 (Σ 18) | 1.06–2.04 | 0.84–0.89 (med 0.87) | 0.51–0.54 |
| **i1_s2_186003** (seed 186003) | 0.31–0.55 (med 0.52) | 0.59–0.60 (med 0.60) | 4.6–10.3 (med 5.2) | 5.24 | 27.3–42.8 (med 40.5) | 71.09–72.06 (med 71.73) | 79–144 (med 124) | 78–136 (med 121) | 0–8 (Σ 14) | 0.84–2.10 | 0.49–0.66 (med 0.64) | 0.20–0.24 |
| **i1_s3_186003** (seed 186003) | 0.39–0.51 (med 0.47) | 0.57–0.60 (med 0.58) | 4.7–7.5 (med 5.8) | 5.82 | 29.8–38.5 (med 36.3) | 69.95–71.23 (med 70.06) | 116–179 (med 154) | 110–169 (med 142) | 6–15 (Σ 49) | 0.65–1.47 | 0.54–0.64 (med 0.58) | 0.18–0.23 |

Per-model ipTM values: `a0a_s2_186003` 0.46, 0.42, 0.42, 0.31, 0.22; `a0a_s3_186003` 0.67, 0.65, 0.64, 0.64, 0.60; `i1_s2_186003` 0.55, 0.52, 0.52, 0.52, 0.31; `i1_s3_186003` 0.51, 0.51, 0.47, 0.43, 0.39.

### S3.3 Seed-matched contrasts versus native RNA (8 comparisons, job medians)

**Table S12.** Seed-matched control-versus-native comparisons. Δ = control − native; ΔPAE < 0 means the control has the lower (better) minimum PAE A→B (summary field). Cross pairs = 25 model pairs (5 native × 5 control) and reuse 10 models — **not** 25 independent observations; LOO = exclude one model from each side (25 combinations), range of ΔipTM.

| Protein | Control | Seed | native job → ipTM med | control job → ipTM med | ΔipTM med | ΔipTM mean | cross pairs control > native | LOO range | ΔPAE A→B Å |
| --- | :-: | ---: | --- | --- | ---: | ---: | :-: | ---: | ---: |
| A0A0E0RS31 | S2 | 186001 | v120_native_186001 → 0.230 | a0a_s2_186001 → 0.430 | **+0.200** | +0.148 | **23/25** (ties 0) | +0.175 to +0.215 (25/25 > 0) | -8.32 |
| A0A0E0RS31 | S3 | 186001 | v120_native_186001 → 0.230 | a0a_s3_186001 → 0.550 | **+0.320** | +0.314 | **25/25** (ties 0) | +0.305 to +0.360 (25/25 > 0) | -10.36 |
| I1RW29 | S2 | 186001 | i1_native_186001 → 0.400 | i1_s2_186001 → 0.540 | **+0.140** | +0.138 | **22/25** (ties 2) | +0.105 to +0.195 (25/25 > 0) | -2.04 |
| I1RW29 | S3 | 186001 | i1_native_186001 → 0.400 | i1_s3_186001 → 0.440 | **+0.040** | +0.086 | **22/25** (ties 2) | +0.040 to +0.105 (25/25 > 0) | -1.63 |
| A0A0E0RS31 | S2 | 186003 | a0a_native_186003 → 0.240 | a0a_s2_186003 → 0.420 | **+0.180** | +0.126 | **20/25** (ties 1) | +0.125 to +0.190 (25/25 > 0) | -7.07 |
| A0A0E0RS31 | S3 | 186003 | a0a_native_186003 → 0.240 | a0a_s3_186003 → 0.640 | **+0.400** | +0.400 | **25/25** (ties 0) | +0.400 to +0.415 (25/25 > 0) | -10.24 |
| I1RW29 | S2 | 186003 | v120_paralog_186003 → 0.430 | i1_s2_186003 → 0.520 | **+0.090** | +0.064 | **20/25** (ties 0) | +0.075 to +0.120 (25/25 > 0) | -1.98 |
| I1RW29 | S3 | 186003 | v120_paralog_186003 → 0.430 | i1_s3_186003 → 0.470 | **+0.040** | +0.042 | **18/25** (ties 1) | +0.005 to +0.090 (25/25 > 0) | -1.40 |

All 200/200 leave-one-out combinations are positive for ΔipTM and negative for ΔPAE.

### S3.4 Core finding — protein-dependent S3 − S2 ranking reversal across both seeds, DiD and self-falsification

**Table S13.** S3 − S2 contrast per protein and seed (job medians; 8 × 5 = 40 core models).

| Protein | Seed | S2 med ipTM | S3 med ipTM | S3 − S2 ΔipTM | ΔipTM mean | cross pairs S3 > S2 | LOO (25) | S3 − S2 ΔPAE A→B Å |
| --- | ---: | ---: | ---: | ---: | ---: | :-: | ---: | ---: |
| A0A0E0RS31 | 186001 | 0.430 | 0.550 | **+0.120** | +0.166 | 25/25 | +0.105 to +0.170 | -2.04 |
| A0A0E0RS31 | 186003 | 0.420 | 0.640 | **+0.220** | +0.274 | 25/25 | +0.220 to +0.280 | -3.17 |
| I1RW29 | 186001 | 0.540 | 0.440 | **-0.100** | -0.052 | 7/25 | -0.110 to -0.045 | +0.41 |
| I1RW29 | 186003 | 0.520 | 0.470 | **-0.050** | -0.022 | 5/25 | -0.070 to -0.030 | +0.58 |

**Table S14.** Difference-in-differences of the S3 − S2 contrast, `DiD = ((A0A0E0RS31 S3 − A0A0E0RS31 S2) − (I1RW29 S3 − I1RW29 S2))`, with 5⁴ = 625 single-deletion combinations (drop one model from each of the four cells).

| Seed | A0A0E0RS31 S3 − S2 | I1RW29 S3 − S2 | DiD ipTM | LOO 625 range | LOO positive | PAE A→B DiD Å | LOO 625 range (PAE) | LOO negative (PAE) |
| ---: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | :-: |
| 186001 | +0.120 | -0.100 | **+0.220** | +0.150 to +0.280 | 625/625 | -2.45 | -3.285 to -1.580 | 625/625 |
| 186003 | +0.220 | -0.050 | **+0.270** | +0.250 to +0.350 | 625/625 | -3.75 | -4.915 to -2.935 | 625/625 |

**Self-falsification of the seed-strengthening claim (Table S15).** The point estimate rose from +0.22 to +0.27 (difference +0.05). Over all single-deletion combinations of the eight 5-model cells of the 2×2×2 core (5⁸ = 390,625 combinations), the difference `D = DiD(186003) − DiD(186001)` has **min -0.030, max +0.200; positive 379,985, tie 2,560, negative 8,080** (3-decimal rounded values; 2.07% negative). **The claim that the interaction strengthened between seeds is REJECTED.**

| Check | Combinations | Min | Max | Positive | Tie | Negative |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| D = DiD(186003) − DiD(186001), 5⁸ single-deletion | 390,625 | -0.030 | +0.200 | 379,985 | 2,560 | 8,080 |

**Table S16.** Native-referenced DiD, `((A_ctrl − A_native) − (I_ctrl − I_native))`, 625 single-deletion combinations; sign counts on 3-decimal rounded values.

| Control | Seed | DiD | LOO 625 range | positive | tie | negative |
| :-: | ---: | ---: | ---: | ---: | ---: | ---: |
| S2 | 186001 | **+0.060** | -0.020 to +0.110 | 535/625 | 12 | 78 |
| S2 | 186003 | **+0.090** | +0.005 to +0.115 | 625/625 | 0 | 0 |
| S3 | 186001 | **+0.280** | +0.200 to +0.320 | 625/625 | 0 | 0 |
| S3 | 186003 | **+0.360** | +0.310 to +0.410 | 625/625 | 0 | 0 |

The native-referenced S2 DiD at seed 186001 is **not** complete separation (535/625 > 0, 12 tie, 78 < 0) and is not reported as such.

### S3.5 Confounding enumeration (re-verified in Python)

Exhaustive enumeration over {A,U,C,G} with the native single-nucleotide composition (A4 U6 C4 G1) and dinucleotide counts (AC1 AU3 CC1 CG1 CU1 GU1 UA3 UC2 UU1), first base A: **660** sequences → both 4-nt ends fixed **12** → motif (AUACGUU) minimum mismatch ≥ 3 **3** (AUAUAUCGUUACCUC, AUAUCGUAUUACCUC, AUAUUAUCGUACCUC) → exactly 4 differences from native **2** = exactly **S2 and S3**.

- `CGU` is preserved in **660/660** dinucleotide-matched sequences (12/12 with both 4-nt ends fixed).
- `UCGU` and `UACC` are forced in **3/3** motif-mismatch ≥ 3 sequences (and both are created by S2 and S3; 6/12 of the end-fixed sequences create each).
- S3 carries an internal 3-bp stem candidate (U2–A11, A3–U10 Watson–Crick; U4–G9 G–U wobble) — existing repository calculation (ViennaRNA 2.8.0, 37 °C, free RNA; v1.4.0 supplement): probability 1.2189% (cited, not re-run in this build).

Sequence constraints and residual structural confounding therefore preclude attribution to a specific recognition motif or biological binding preference.

### S3.6 Allowed vs prohibited claims

**Table S17.** Claims allowed and prohibited by the v1.5.0 evidence.

| # | Claim | Status | Basis |
| :-: | --- | :-: | --- |
| 1 | Across two AF3 seeds, the relative ranking of the dinucleotide-matched RNA controls S2 and S3 reversed between A0A0E0RS31 and I1RW29 (S3 − S2 median ipTM +0.120 at 186001 and +0.220 at 186003 in A0A0E0RS31; −0.100 and −0.050 in I1RW29). | **ALLOWED** | s3_minus_s2 (8 cells × 5 models); descriptive medians |
| 2 | The median pair-ipTM interaction contrasts (DiD) were +0.22 (seed 186001) and +0.27 (seed 186003), remaining positive in all 625 single-deletion combinations per seed (PAE DiD −2.45 Å and −3.75 Å, negative in 625/625). | **ALLOWED** | difference_in_differences: 625/625 positive (ipTM) and 625/625 negative (PAE A→B) for each seed |
| 3 | Every S2/S3 control exceeds the seed-matched native RNA in median ipTM for both proteins and both seeds (ΔipTM +0.040 to +0.400; 18/25–25/25 cross pairs). | **ALLOWED** | effect_sizes.comparisons (8 seed-matched comparisons) |
| 4 | These findings support a reproducible protein-dependent difference in predicted interface confidence. | **ALLOWED** | upper_bound_conclusion_en |
| 5 | The seed-186003 completion reproduces the seed-186001 ordering: S3 > S2 in A0A0E0RS31 and S2 > S3 in I1RW29. | **ALLOWED** | s3_minus_s2: +0.120/+0.220 (A0A) vs −0.100/−0.050 (I1) |
| 6 | The S3 − S2 interaction strengthened between seeds (0.22 → 0.27). | **PROHIBITED** | seed_strengthening_check: 390,625 single-deletion combinations range −0.030 to +0.200, with 8,080 negative (2.07%) and 2,560 ties; the +0.05 increase fails the robustness check |
| 7 | Attribution to a specific recognition motif (AUACGUU, CGU, UCGU or UACC) or to a biological binding preference. | **PROHIBITED** | confounding_enumeration: CGU conserved 660/660 (12/12 end-fixed); UCGU + UACC forced in 3/3 motif-mismatch≥3 sequences; S3 internal 3-bp stem candidate (ViennaRNA 1.2189% existing calculation); sequence constraints and residual structural confounding remain |
| 8 | Complete separation of S2 from native at seed 186001 (or of any comparison by cross-pair count alone). | **PROHIBITED** | native-referenced DiD S2 186001: 535/625 >0, 12 tie, 78 <0; cross pairs 20/25 at seed 186003 (S2, both proteins) |
| 9 | 25 independent observations from the 25 cross pairs. | **PROHIBITED** | the 25 cross pairs reuse 5 + 5 = 10 models (5 diffusion samples from one seed per job; pseudo-replicates) |
| 10 | S2/S3 prove sequence non-specificity or absence of binding, affinity, motif recognition or cleavage. | **PROHIBITED** | S2/S3 are controls for the necessity of the full AUACGUU motif only; AF3 interface confidence is not binding or affinity; no wet-lab data |
| 11 | Inferential statistics (significance tests, paired tests, interval estimates). | **PROHIBITED** | 5 models per job are diffusion samples from one seed (pseudo-replicates); all ranges and LOO combinations are descriptive |
| 12 | A claim that the seed-186003 results replicate sequence-specific recognition. | **PROHIBITED** | the native-referenced contrasts are positive for every control (S2 +0.180/+0.090; S3 +0.400/+0.040), so no native preference is detected in either protein |

### S3.7 Exact English upper-bound conclusion

> Across two AF3 seeds, the relative ranking of the dinucleotide-matched RNA controls S2 and S3 reversed between A0A0E0RS31 and I1RW29. The corresponding median pair-ipTM interaction contrasts were +0.22 and +0.27, remaining positive in all 625 single-deletion combinations per seed. These findings support a reproducible protein-dependent difference in predicted interface confidence. Sequence constraints and residual structural confounding preclude attribution to a specific recognition motif or biological binding preference.

### S3.8 Local <2.0 Å overlaps in the 20 new models (`has_clash = 0.0` in 20/20)

All **20/20** new summaries report `has_clash = 0.0`, yet recomputed protein–RNA heavy-atom pairs < 2.0 Å occur in **18/20 models** (**120 pairs**; **38 pairs < 1.5 Å**; 14/20 models with a minimum distance < 1.5 Å; global minimum **0.61 Å** at 279 SER OG – nt11 A C2) — local overlaps below the global clash thresholds.

| Job | models with min dist < 2.0 Å | pairs < 2.0 Å | pairs < 1.5 Å | min dist range (Å) | pairs/model |
| --- | :-: | ---: | ---: | --- | :-: |
| a0a_s2_186003 | 5/5 | 39 | 14 | 0.61–1.77 | 2–12 |
| a0a_s3_186003 | 4/5 | 18 | 4 | 1.06–2.04 | 0–10 |
| i1_s2_186003 | 4/5 | 14 | 5 | 0.84–2.10 | 0–8 |
| i1_s3_186003 | 5/5 | 49 | 15 | 0.65–1.47 | 6–15 |
| **Total** | **18/20** | **120** | **38** | **0.61** | — |

Shortest examples: a0a_s2_186003 m4 279 SER OG - nt11 A C2 0.61 Å; i1_s3_186003 m2 4 ASN OD1 - nt8 C O2' 0.65 Å; a0a_s2_186003 m1 326 LYS CE - nt9 U OP1 0.72 Å; i1_s2_186003 m0 169 GLN OE1 - nt10 U O2' 0.84 Å; i1_s3_186003 m1 240 LYS NZ - nt3 A O2' 0.85 Å; a0a_s2_186003 m0 326 LYS NZ - nt9 U P 0.88 Å; i1_s2_186003 m0 163 ARG NH1 - nt8 G C6 0.89 Å. Complete pair list: `results/v150_clashes_20.csv`.

### S3.9 `ranking_score` in the 20 new models

All 20 ranking scores are reproduced by the official AF3 formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` (has_clash = 0) with max |residual| 0.007. Job-median ranking scores: a0a_s2_186003 0.69 (max 0.71); a0a_s3_186003 0.87 (max 0.89); i1_s2_186003 0.64 (max 0.66); i1_s3_186003 0.58 (max 0.64). Highest: **a0a_s3_186003 m0 (0.89; ipTM 0.67)**. `fraction_disordered` is 0.51–0.54 for A0A0E0RS31 vs 0.18–0.24 for I1RW29; `ranking_score` contains 0.8·ipTM and is not an independent confirmation of interface confidence.

### S3.10 Interpretation, limitations and status of the v1.5.0 supplement

1. **The seed-186003 completion reproduces the protein-dependent S3 vs S2 reversal.** The S3 − S2 median ipTM contrast is +0.120 (186001) and +0.220 (186003) in A0A0E0RS31, and −0.100 (186001) and −0.050 (186003) in I1RW29; the interaction contrast DiD is +0.220 (186001) and +0.270 (186003), positive in 625/625 single-deletion combinations per seed, with PAE A→B DiD −2.45 Å and −3.75 Å (625/625 negative).
2. **Seed strengthening is rejected.** The +0.05 rise from +0.22 to +0.27 fails the 5⁸ = 390,625 single-deletion combination check (min −0.030, max +0.200; 379,985 positive, 2,560 tie, 8,080 negative).
3. **No motif attribution.** S2/S3 conserve CGU (660/660; 12/12) and create UCGU and UACC (3/3), and S3 carries an internal 3-bp stem candidate (ViennaRNA 1.2189%, existing v1.4.0 calculation); sequence constraints and residual structural confounding preclude attribution to a specific recognition motif or biological binding preference.
4. **Every control exceeds native.** The seed-matched S2/S3 controls exceed the native RNA median ipTM in both proteins and both seeds (ΔipTM +0.040 to +0.400; 18/25–25/25 cross pairs), and the native-referenced DiD is positive for all four control-by-seed combinations (S2 +0.060 with 535/625 > 0 at seed 186001, not complete separation; +0.090 with 625/625 at seed 186003; S3 +0.280 and +0.360, 625/625 each).
5. **No inferential statistics.** The 5 models per job are 5 diffusion samples from one seed (pseudo-replicates); AF3 m0–m4 are ranked models; all cross-pair counts, leave-one-out ranges, DiDs and the 390,625-combination check are descriptive quantities.
6. **Status.** v1.5.0 is on GitHub main (commits 2371271 → 8699d4b); Release v1.0.0 and Zenodo DOI 10.5281/zenodo.25713266 unchanged; no v1.5.0 Release or Zenodo record. A seed-186005 addendum (A0A0E0RS31 × {S2, S3}; 2 jobs × 5 = 10 new models; 95 unique models) is recorded in README §2.9, docs/v150_seed186005_supplement_2026-12-30.md and results/v150_seed186005_summary.json: median ipTM S2 0.320, S3 0.630, Δ(S3 − S2) +0.310 (three-seed Δ +0.120/+0.220/+0.310; effective n = 3 seeds, exact two-sided sign test p=0.25; native not run at seed 186005; S3-only G·U wobble 3-bp stem candidate U2–A11, A3–U10, U4–G9 uncontrolled; local <2.0 Å overlaps in 9/10 models, 30 pairs, min 0.83 Å, despite has_clash = 0.0). The v1.2.0 core 15-model, v1.3.0 25-model and v1.4.0 25-model numbers are unchanged.

### S3.11 Figure 6

- Figure 6 — `figures/fig6_v150_2x2x2_reversal.png` (+ `.pdf`, 300 dpi): (A) 2×2×2 core cell ipTM medians, S2 vs S3, 8 cells × 5 models; (B) S3 − S2 ΔipTM per protein and seed with 25-combination leave-one-out ranges; (C) DiD of the S3 − S2 contrast per seed with 625 single-deletion ranges and PAE DiD; (D) 390,625-combination distribution of DiD(186003) − DiD(186001) — seed-strengthening claim rejected.

## Appendix F. v1.5.0 per-model table (20 new models)

| Job | m | seed | ipTM | pTM | rank | has_clash | fd | Cα pLDDT | RNA pLDDT | min PAE A→B | med PAE A→B | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist | DUF pLDDT | non-DUF pLDDT | nt 5–11 <3.5 Å | scissile nt 6–7 |
| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A·D2-3 | 0 | 186003 | 0.46 | 0.45 | 0.71 | 0.0 | 0.51 | 68.12 | 41.75 | 6.5 | 29.0 | 83 | 73 | 10 | 0.88 | 93.06 | 51.48 | 79 | 8 |
| A·D2-3 | 1 | 186003 | 0.42 | 0.44 | 0.69 | 0.0 | 0.54 | 68.29 | 39.99 | 7.1 | 29.0 | 80 | 73 | 7 | 0.72 | 92.69 | 52.04 | 64 | 3 |
| A·D2-3 | 2 | 186003 | 0.42 | 0.44 | 0.69 | 0.0 | 0.53 | 68.10 | 40.83 | 6.9 | 29.4 | 155 | 143 | 12 | 1.05 | 92.06 | 52.14 | 137 | 1 |
| A·D2-3 | 3 | 186003 | 0.31 | 0.45 | 0.60 | 0.0 | 0.53 | 69.06 | 30.95 | 8.5 | 27.4 | 45 | 43 | 2 | 1.77 | 92.66 | 53.13 | 45 | 8 |
| A·D2-3 | 4 | 186003 | 0.22 | 0.44 | 0.53 | 0.0 | 0.54 | 67.62 | 26.64 | 11.9 | 29.3 | 73 | 65 | 8 | 0.61 | 92.27 | 51.30 | 57 | 1 |
| A·D3-3 | 0 | 186003 | 0.67 | 0.45 | 0.89 | 0.0 | 0.53 | 68.91 | 55.47 | 3.7 | 27.5 | 67 | 65 | 2 | 1.80 | 93.00 | 52.83 | 65 | 9 |
| A·D3-3 | 1 | 186003 | 0.65 | 0.45 | 0.88 | 0.0 | 0.54 | 69.06 | 53.21 | 3.6 | 29.5 | 73 | 71 | 2 | 1.06 | 93.19 | 52.98 | 60 | 10 |
| A·D3-3 | 2 | 186003 | 0.64 | 0.46 | 0.87 | 0.0 | 0.53 | 69.48 | 52.86 | 4.2 | 27.5 | 70 | 70 | 0 | 2.04 | 93.04 | 53.63 | 66 | 15 |
| A·D3-3 | 3 | 186003 | 0.64 | 0.46 | 0.86 | 0.0 | 0.51 | 68.47 | 53.80 | 3.9 | 29.0 | 127 | 117 | 10 | 1.44 | 93.48 | 51.86 | 118 | 17 |
| A·D3-3 | 4 | 186003 | 0.60 | 0.45 | 0.84 | 0.0 | 0.54 | 68.34 | 51.44 | 4.4 | 28.6 | 93 | 89 | 4 | 1.38 | 92.73 | 52.19 | 93 | 15 |
| I·D2-3 | 0 | 186003 | 0.55 | 0.60 | 0.66 | 0.0 | 0.21 | 71.73 | 42.84 | 4.6 | 16.5 | 144 | 136 | 8 | 0.84 | 91.25 | 61.00 | 91 | 16 |
| I·D2-3 | 1 | 186003 | 0.52 | 0.60 | 0.64 | 0.0 | 0.21 | 71.85 | 41.73 | 5.2 | 18.0 | 124 | 121 | 3 | 1.20 | 91.52 | 61.09 | 58 | 34 |
| I·D2-3 | 2 | 186003 | 0.52 | 0.60 | 0.64 | 0.0 | 0.20 | 72.06 | 39.41 | 5.2 | 16.9 | 128 | 128 | 0 | 2.10 | 91.86 | 61.25 | 79 | 38 |
| I·D2-3 | 3 | 186003 | 0.52 | 0.60 | 0.64 | 0.0 | 0.20 | 71.69 | 40.53 | 5.8 | 17.2 | 117 | 115 | 2 | 1.61 | 91.24 | 60.96 | 61 | 13 |
| I·D2-3 | 4 | 186003 | 0.31 | 0.59 | 0.49 | 0.0 | 0.24 | 71.09 | 27.28 | 10.3 | 21.1 | 79 | 78 | 1 | 1.86 | 91.18 | 60.20 | 74 | 12 |
| I·D3-3 | 0 | 186003 | 0.51 | 0.60 | 0.64 | 0.0 | 0.22 | 71.17 | 38.46 | 4.7 | 19.2 | 154 | 142 | 12 | 0.96 | 91.37 | 60.34 | 75 | 4 |
| I·D3-3 | 1 | 186003 | 0.51 | 0.57 | 0.63 | 0.0 | 0.23 | 69.95 | 37.76 | 5.2 | 16.7 | 135 | 129 | 6 | 0.85 | 91.23 | 58.84 | 92 | 10 |
| I·D3-3 | 2 | 186003 | 0.47 | 0.59 | 0.58 | 0.0 | 0.18 | 71.23 | 36.34 | 5.8 | 19.6 | 179 | 169 | 10 | 0.65 | 91.12 | 60.47 | 111 | 5 |
| I·D3-3 | 3 | 186003 | 0.43 | 0.57 | 0.56 | 0.0 | 0.21 | 69.95 | 33.18 | 6.4 | 19.3 | 116 | 110 | 6 | 1.47 | 91.34 | 58.80 | 59 | 16 |
| I·D3-3 | 4 | 186003 | 0.39 | 0.58 | 0.54 | 0.0 | 0.23 | 70.06 | 29.78 | 7.5 | 17.6 | 157 | 142 | 15 | 1.21 | 91.14 | 59.03 | 47 | 35 |

Job keys: A·D2-3 = A0A0E0RS31 + S2 (186003); A·D3-3 = A0A0E0RS31 + S3 (186003); I·D2-3 = I1RW29 + S2 (186003); I·D3-3 = I1RW29 + S3 (186003). `nt 5–11` and `scissile nt 6–7` are positional windows in the 15-mer (for controls these are not a motif). 2.0–3.5 Å = contacts < 3.5 Å minus pairs < 2.0 Å.


*Updated: 2026-12-30 20:20 KST · 업데이트: 2026-12-30 20:20 KST · Version 1.5.0 — supplement (v1.2.0 core 15-model numbers unchanged; v1.3.0 25-model numbers unchanged; v1.4.0 25-model numbers unchanged; seed-186005 addendum: A0A0E0RS31 × {S2, S3}, 2 jobs × 5 = 10 new models, 95 unique models, median ipTM S2 0.320 / S3 0.630, Δ(S3 − S2) +0.310, three-seed sign test p=0.25; GitHub main v1.5.0 (commits 2371271 → 8699d4b); Release v1.0.0 · 기존 DOI 유지; published record v1.0.0: Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561*

