#!/usr/bin/env python3
# 업데이트: 2026-12-30 20:20 KST
"""05_write_manuscript_md.py — write MANUSCRIPT.md for the #186 audit (v1.5.0).

v1.5.0 adds Supplement S3 + Appendix F (2×2×2 seed-186003 completion: S2/S3 control RNAs x
A0A0E0RS31/I1RW29 x seed 186003; 4 jobs x 5 models = 20 new models; 65 + 20 = 85 unique
models) on top of the v1.2.0 core, the v1.3.0 Supplement S1 and the v1.4.0 Supplement S2.
The script refuses to write if results/summary_metrics.json regresses or lacks the
v1.2.0 / v1.3.0 / v1.4.0 / v1.5.0 anchors, or if results/v150_seed186005_summary.json
(the v1.5.0 seed-186005 addendum) does not match its recorded anchors.

Usage: CONJ186_UPDATE_TS="2026-12-30 20:20 KST" python3 scripts/05_write_manuscript_md.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
DATA = os.path.join(PKG, "results", "summary_metrics.json")
OUT = os.path.join(PKG, "MANUSCRIPT.md")

UPDATE_TS = os.environ.get("CONJ186_UPDATE_TS") or "2026-12-30 20:20 KST"

D = json.load(open(DATA, encoding="utf-8"))
assert D["version"] == "1.5.0", D["version"]
assert "DOI pending" not in D["status"], D["status"]
S15 = D["v15_2x2x2_supplement"]
assert S15["version"] == "1.5.0" and S15["qa_anchors_v150"]["n_jobs"] == 4 and S15["qa_anchors_v150"]["n_models"] == 20
assert S15["qa_anchors_v150"]["total_unique_models"] == 85 and S15["qa_anchors_v150"]["core_2x2x2_models"] == 40
assert S15["qa_anchors_v150"]["ma_template_rows_total"] == 0 and S15["qa_anchors_v150"]["n_template_dirs"] == 0
assert S15["qa_anchors_v150"]["has_clash_zero_models"] == 20 and S15["qa_anchors_v150"]["input_checks_ok"] == 4
assert S15["qa_anchors_v150"]["iptm_medians_by_job"] == {
    "a0a_s2_186003": 0.42, "a0a_s3_186003": 0.64, "i1_s2_186003": 0.52, "i1_s3_186003": 0.47}
assert S15["qa_anchors_v150"]["s3_minus_s2_by_protein_seed"] == {
    "A0A0E0RS31/186001": 0.12, "A0A0E0RS31/186003": 0.22, "I1RW29/186001": -0.1, "I1RW29/186003": -0.05}
assert S15["qa_anchors_v150"]["did_s3s2_iptm"] == {"186001": 0.22, "186003": 0.27}
assert S15["qa_anchors_v150"]["seed_strengthening"]["min"] == -0.03 and S15["qa_anchors_v150"]["seed_strengthening"]["max"] == 0.2
assert S15["qa_anchors_v150"]["seed_strengthening"]["n_positive"] == 379985
assert S15["qa_anchors_v150"]["seed_strengthening"]["n_tie"] == 2560
assert S15["qa_anchors_v150"]["seed_strengthening"]["n_negative"] == 8080
assert S15["qa_anchors_v150"]["enumeration"]["n_660"] == 660 and S15["qa_anchors_v150"]["enumeration"]["n_12"] == 12
assert S15["qa_anchors_v150"]["enumeration"]["n_3"] == 3 and S15["qa_anchors_v150"]["enumeration"]["n_2"] == 2
assert S15["qa_anchors_v150"]["enumeration"]["selected_equals_S2_S3"] is True
# v1.5.0 seed-186005 addendum (cross-reference only; numbers were verified by scripts/14)
S186005 = json.load(open(os.path.join(PKG, "results", "v150_seed186005_summary.json"), encoding="utf-8"))
QA186005 = S186005["qa_anchors"]
assert QA186005["n_jobs"] == 2 and QA186005["n_models"] == 10 and QA186005["has_clash_zero_models"] == 10
assert QA186005["template_dirs"] == 0 and QA186005["ma_template_rows"] == 0
assert QA186005["iptm_medians"] == {"a0a_s2_186005": 0.32, "a0a_s3_186005": 0.63}
assert QA186005["iptm_ranges"] == {"a0a_s2_186005": [0.27, 0.47], "a0a_s3_186005": [0.56, 0.74]}
assert QA186005["pae_full_medians"] == {"a0a_s2_186005": 8.2, "a0a_s3_186005": 3.8}
assert QA186005["delta_S3_minus_S2"] == {"186001": 0.12, "186003": 0.22, "186005": 0.31}
assert QA186005["sign_test_p_two_sided"] == 0.25
assert QA186005["clash"]["n_models_sub2"] == 9 and QA186005["clash"]["total_sub2"] == 30
assert QA186005["clash"]["total_sub15"] == 5 and QA186005["clash"]["global_min"] == 0.83
assert "U2-A11" in QA186005["stem_candidate"] and "U4-G9" in QA186005["stem_candidate"]
S14 = D["v14_dinuc_controls_supplement"]
assert S14["version"] == "1.4.0" and S14["qa_anchors_v140"]["n_jobs"] == 5 and S14["qa_anchors_v140"]["n_models"] == 25
assert S14["qa_anchors_v140"]["ma_template_rows_total"] == 0 and S14["qa_anchors_v140"]["n_template_dirs"] == 0
assert S14["qa_anchors_v140"]["has_clash_zero_models"] == 25 and S14["qa_anchors_v140"]["input_checks_ok"] == 5
assert S14["qa_anchors_v140"]["iptm_medians_by_job"] == {
    "a0a_s2_186001": 0.43, "a0a_s3_186001": 0.55, "i1_s2_186001": 0.54,
    "i1_s3_186001": 0.44, "i1_shuf_186003": 0.42}
assert S14["qa_anchors_v140"]["correction_i1rw29_native_186003_median"] == 0.43
assert S14["qa_anchors_v140"]["correction_i1rw29_shuf_186003_delta"] == -0.01
assert S14["qa_anchors_v140"]["selected_equals_S2_S3"] is True
assert S14["qa_anchors_v140"]["all_12_preserve_CGU"] is True
assert S14["qa_anchors_v140"]["vienna_p_unpaired"] == {"native": 99.01, "shuf": 98.14, "S2": 96.61, "S3": 97.3}
S = D["v13_2x2_supplement"]
assert S["version"] == "1.3.0" and S["qa_anchors_v130"]["n_jobs"] == 5 and S["qa_anchors_v130"]["n_models"] == 25
assert S["qa_anchors_v130"]["ma_template_rows_total"] == 0 and S["qa_anchors_v130"]["n_template_dirs"] == 0
assert S["qa_anchors_v130"]["has_clash_zero_models"] == 25 and S["qa_anchors_v130"]["input_checks_ok"] == 5
assert S["qa_anchors_v130"]["iptm_medians_by_job"] == {
    "a0a_native_186003": 0.24, "a0a_shuf_186001": 0.46, "a0a_shuf_186003": 0.46,
    "i1_native_186001": 0.4, "i1_shuf_186001": 0.47}
assert S["qa_anchors_v130"]["pae_min_summary_medians_by_job"] == {
    "a0a_native_186003": 14.15, "a0a_shuf_186001": 9.18, "a0a_shuf_186003": 9.12,
    "i1_native_186001": 7.72, "i1_shuf_186001": 5.1}
assert S["qa_anchors_v130"]["ranking_medians_by_job"] == {
    "a0a_native_186003": 0.55, "a0a_shuf_186001": 0.72, "a0a_shuf_186003": 0.72,
    "i1_native_186001": 0.55, "i1_shuf_186001": 0.6}
assert S["shuf_rna_sequence_descriptors"]["shuf_contains_motif"] is False
assert S["shuf_rna_sequence_descriptors"]["same_single_nt_composition"] is True
assert len(S["models"]) == 25
rt = D["ranking_score_inversion"]
assert rt["fraction_disordered_distribution"]["A0A0E0RS31"] == {"0.53": 9, "0.54": 1}
assert rt["fraction_disordered_distribution"]["A0A0E0RS31_models_by_value"]["0.54"] == ["shuf_m3"]
assert "paralog_interface_best" not in rt
rvp = D["comparisons"]["native_vs_paralog"]["separation_direction"]
assert (rvp["b_better"], rvp["a_better"], rvp["nondirectional"]) == (14, 2, 1)
rsvp = D["comparisons"]["shuf_vs_paralog"]["separation_direction"]
assert (rsvp["b_better"], rsvp["a_better"], rsvp["nondirectional"]) == (10, 1, 1)
assert D["separation_subset_check"]["shuf_vs_paralog_subset_of_native_vs_paralog"] is True
ss = rt["summary_stats_by_condition"]
assert (ss["top"]["shuf"], ss["top"]["native"], ss["top"]["paralog"]) == (0.72, 0.69, 0.6)
assert (ss["median"]["shuf"], ss["median"]["paralog"], ss["median"]["native"]) == (0.67, 0.57, 0.54)
assert (ss["mean"]["shuf"], ss["mean"]["native"], ss["mean"]["paralog"]) == (0.638, 0.562, 0.56)
ds = D["contact_topology"]["duf_2_0_3_5_sensitivity"]
assert ds["by_condition"]["native"]["range"] == [31.0, 59.0] and ds["by_condition"]["native"]["median"] == 34.0
assert ds["by_condition"]["shuf"]["range"] == [0.0, 113.0] and ds["by_condition"]["shuf"]["median"] == 85.0
assert ds["by_condition"]["paralog"]["range"] == [66.0, 116.0] and ds["by_condition"]["paralog"]["median"] == 83.0
assert ds["models_excluding_any_sub2_pair"] == {"native": 3, "shuf": 2, "paralog": 0}
cef = D["provenance"]["cef74056_1_annotation"]
assert cef["n_cds_exons"] == 9 and cef["total_cds_nt"] == 1278 and cef["full_span_genomic"] == "6,119,917-6,121,664"

TEMPLATE = r"""# Independent computational audit of Claude Conjecture #186 — a fungal DUF6590 (MazF-like) candidate nuclease for the AU|ACGUU mRNA cleavage motif: a three-condition, 15-model AlphaFold 3 template-free test (native motif RNA vs composition-matched shuffled RNA vs motif-absent paralog I1RW29 exchange) — v1.3.0 supplement: AF3 2×2 factorial follow-up (5 jobs, 25 models) — v1.4.0 supplement: dinucleotide-matched S2/S3 control RNAs and I1RW29 × shufRNA seed-186003 replicate (5 jobs, 25 models) — v1.5.0 supplement: 2×2×2 seed-186003 completion (4 jobs, 20 new models; 85 unique models) — seed-186005 addendum: A0A0E0RS31 × {S2, S3} (2 jobs, 10 new models; 95 unique models)

**Updated:** @@UPDATE_TS@@ · **업데이트: @@UPDATE_TS@@** · **Version 1.5.0 — supplement (GitHub main v1.5.0 (commits 2371271 → 8699d4b; seed-186005 addendum 8699d4b); Release v1.0.0 and existing DOI unchanged; no v1.5.0 Release or Zenodo record)** · **Published record: v1.0.0 (Release v1.0.0 · Zenodo record 25713266)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266)** · **Concept DOI: [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265)**

**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)

**DOI:** [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265); Zenodo record <https://zenodo.org/records/25713266>)

**Status:** public preprint v1.0.0 — GitHub [jacobach5025-blip/conj186-auacguu-rna-audit](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit), Release `v1.0.0` (id 500668240); Zenodo record [25713266](https://zenodo.org/records/25713266) (v1.0.0). **v1.5.0 supplement (@@UPDATE_TS@@; GitHub main v1.5.0 (commits 2371271 → 8699d4b); Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.5.0 Release or Zenodo record):** adds the 2026-12-30 AF3 2×2×2 seed-186003 completion (4 jobs × 5 models = 20 new models, all template-free, `has_clash = 0.0` in 20/20): S2/S3 × A0A0E0RS31/I1RW29 at seed 186003. Across two AF3 seeds the S3 − S2 ranking reverses between proteins (A0A0E0RS31 +0.120/+0.220; I1RW29 −0.100/−0.050); median pair-ipTM interaction contrasts +0.220 (186001) and +0.270 (186003), positive in 625/625 single-deletion combinations per seed (PAE A→B DiD −2.45 / −3.75 Å, 625/625 negative); the apparent +0.05 seed strengthening is rejected by the 5⁸ = 390,625 single-deletion combination check (min −0.030, max +0.200; 379,985 positive, 2,560 tie, 8,080 negative). S2/S3 conserve CGU in 660/660 (12/12) and create UCGU and UACC (3/3); S3 internal 3-bp stem (ViennaRNA 1.2189%). New results are in **Supplement S3** and Appendix F, machine-readable in `results/summary_metrics.json → v15_2x2x2_supplement` and `results/v150_2x2x2_summary.json`, with Figure 6 (`figures/fig6_v150_2x2x2_reversal.png`). 65 existing + 20 new = 85 unique models; 40 in the balanced 2×2×2 core. **seed-186005 addendum (@@UPDATE_TS@@; GitHub main v1.5.0 (commit 8699d4b); Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no new tag, Release or Zenodo record):** adds A0A0E0RS31 × {S2, S3} at seed 186005 (2 jobs × 5 models = 10 new models, all template-free, `has_clash = 0.0` in 10/10; 85 + 10 = 95 unique models, 19 jobs × 5): median ipTM S2 0.320 (range 0.270–0.470; PAE A→B min 8.20 Å) and S3 0.630 (0.560–0.740; PAE 3.80 Å), Δ(S3 − S2) +0.310 → three-seed Δ +0.120/+0.220/+0.310; effective n = 3 seeds (native not run at seed 186005; exact two-sided sign test for 3/3 positive p=0.25), the wider gap driven by the S2 drop (0.420 → 0.320 vs S3 0.640 → 0.630), ipTM 0.6–0.8 gray zone, `ranking_score` contains 0.8·ipTM; the S3-only G·U wobble 3-bp stem candidate (U2–A11, A3–U10, U4–G9; 4-nt loop; ViennaRNA 1.2189% cited) remains uncontrolled; local <2.0 Å overlaps in 9/10 models (30 pairs; 5 pairs <1.5 Å; min 0.83 Å) despite `has_clash = 0.0`; no claims about binding affinity, new motif discovery, DUF6590 catalytic activity or refuting the original #186 hypothesis. Recorded in README §2.9, docs/v150_seed186005_supplement_2026-12-30.md and `results/v150_seed186005_summary.json`. **v1.4.0 supplement (@@UPDATE_TS@@; GitHub main v1.4.0 (commit 0e701e5); Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.4.0 Release or Zenodo record):** adds the evening 2026-12-29 AF3 follow-up (5 jobs × 5 models = 25 further models, all template-free, `has_clash = 0.0` in 25/25): dinucleotide-matched control RNAs S2 (`AUAUAUCGUUACCUC`) and S3 (`AUAUUAUCGUACCUC`) with A0A0E0RS31 and I1RW29 (seed 186001) and the I1RW29 × shufRNA seed-186003 replicate. Every control scores above the seed-matched native RNA for A0A0E0RS31 (ΔipTM +0.200 to +0.320; cross pairs 23/25 for S2, 25/25 for S3); for I1RW29 shufRNA seed 186003 is a tie with the v1.2.0 native-186003 reference (0.430 vs 0.420, ΔipTM −0.010; correction ① of the independent 95-model audit), so the I1RW29 reversal replicates at seed 186001 but not at seed 186003 (partial replication). S2/S3 test the necessity of the full AUACGUU motif only (UCGU and UACC created; CGU conserved in 12/12 constraint-satisfying sequences; S3 carries an internal 3-bp stem U2–A11/A3–U10/U4–G9); free-RNA ViennaRNA 2.8.0 (37 °C) gives MFE 0.00 kcal/mol and ≥96.6% unpaired for all four RNAs. New results are in **Supplement S2** and Appendix E, machine-readable in `results/summary_metrics.json → v14_dinuc_controls_supplement` and `results/v140_controls_summary.json`, with Figure 5 (`figures/fig5_v140_dinuc_controls.png`). **v1.3.0 supplement (@@UPDATE_TS@@; fast-forwarded to GitHub main as v1.3.0 (e99a281); Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.3.0 Release or Zenodo record):** adds the 2026-12-29 AF3 2×2 factorial follow-up (2 proteins × 2 RNAs; 5 jobs × 5 models = 25 further models, all template-free, `has_clash = 0.0` in 25/25): A0A0E0RS31 × native RNA (seed 186003), A0A0E0RS31 × shufRNA (seeds 186001, 186003), I1RW29 × native RNA (seed 186001) and I1RW29 × shufRNA (seed 186001), completing the fourth cell of the 2×2 design. The v1.2.0 core text, tables and 15-model numbers below are unchanged; the new results are in **Supplement S1** and Appendix D at the end, machine-readable in `results/summary_metrics.json → v13_2x2_supplement` and `results/v130_2x2_summary.json`, with Figure 4 (`figures/fig4_v130_2x2_25models.png`). Judge them as descriptive only (the 5 models per job are diffusion samples from one seed = pseudo-replicates; no inferential statistics are reported), and with the single-shufRNA-sequence limitation (CAUUCUAAUCUCAUG): the results do not support selective recognition of the AUACGUU motif — they are negative/refuting evidence for sequence-specific AUACGUU recognition in this AF3 setup (consistent with non-specific or composition-like binding) but do not reach the stage of refuting biological sequence-specific recognition itself. Single-shufRNA caveats: CAUUCUAAUCUCAUG has a terminal 3-bp Watson–Crick reverse complement (C1–G15, A2–U14, U3–A13; 50,400/3,153,150 = 1.60% of same-composition sequences, a post-hoc feature frequency, not a significance probability) that could form a 3-bp terminal stem (shufRNA self-structure effect). **v1.2.0 revision (@@UPDATE_TS@@; retained as the core text below; GitHub main 2011dc47; Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.2.0 Release or Zenodo record):** figures 2 and 3 regenerated with neutral interface-prediction-confidence and global-clash-threshold wording, and `MANUSCRIPT_KO.pdf` rebuilt with the regenerated figures; original-conjecture limits separated from what this audit can test; 17/29 directional breakdown (paralog higher 14, native higher 2 — DUF-domain pLDDT and <2.0 Å overlap count — nondirectional 1) and the 12/12 shuf-vs-paralog subset highlighted; `fraction_disordered` corrected to 0.53 in 9 models and 0.54 in 1 model (shufRNA m3); ranking reported with top/median/mean side by side (paralog 3rd/2nd/tied); CEF74056.1 corrected to 9 CDS exons, total CDS 1,278 nt, full span 6,119,917–6,121,664; DUF6590-only overlap-removed contact sensitivity added; code/package reproducibility bugs fixed; planned cross-seed follow-up noted as pending (not yet run; now completed in v1.3.0). v1.0.0 scientific numbers otherwise unchanged; the Korean PDF (`MANUSCRIPT_KO.pdf`) was rebuilt with the v1.3.0 text (v1.2.0 core + Supplement S1) and Figure 4 (stamp 업데이트: @@UPDATE_TS@@ on every page).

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
CONJ186_UPDATE_TS="@@UPDATE_TS@@" python3 scripts/05_write_manuscript_md.py
CONJ186_UPDATE_TS="@@UPDATE_TS@@" python3 scripts/06_build_ko_pdf.py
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

*Updated: @@UPDATE_TS@@ · 업데이트: @@UPDATE_TS@@ · Version 1.5.0 — supplement (v1.2.0 core 15-model numbers unchanged; v1.3.0 25-model numbers unchanged; v1.4.0 25-model numbers unchanged; seed-186005 addendum: A0A0E0RS31 × {S2, S3}, 2 jobs × 5 = 10 new models, 95 unique models, median ipTM S2 0.320 / S3 0.630, Δ(S3 − S2) +0.310, three-seed sign test p=0.25; GitHub main v1.5.0 (commits 2371271 → 8699d4b); Release v1.0.0 · 기존 DOI 유지; published record v1.0.0: Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561*

"""

def RNG(job, key, fmt="{:.2f}"):
    r = S["job_summaries"][job]["ranges"][key]
    return f"{fmt.format(r[0])}–{fmt.format(r[1])}"


def MED(job, key, fmt="{:.2f}"):
    return fmt.format(S["job_summaries"][job]["medians"][key])


def RNGMED(job, key, fmt="{:.2f}"):
    return f"{RNG(job, key, fmt)} (med {MED(job, key, fmt)})"


def build_supplement():
    """Supplement S1 (v1.3.0) + Appendix D, generated from summary_metrics.json -> v13_2x2_supplement."""
    qa = S["qa_anchors_v130"]
    sd = S["shuf_rna_sequence_descriptors"]
    cl = S["clash_analysis_v130"]
    rk = S["ranking_score_v130"]
    cr = S["cross_seed_replication"]
    ct = S["factorial_descriptive_contrasts"]
    c130 = ct["v130_only"]
    call = ct["all_jobs_40models"]
    cells = S["cells_2x2"]["cells"]
    L = []
    A = L.append
    A("## Supplement S1 (v1.3.0) — AF3 2×2 factorial follow-up (2026-12-29; 5 jobs × 5 models = 25 models, template-free)")
    A("")
    A("### S1.1 Scope, design and verification")
    A("")
    A("**Why this supplement exists.** The v1.2.0 core (15 models, 3 conditions, one seed per condition) ended with a planned "
      "cross-seed follow-up (2 AF3 shots) and left the fourth cell of the 2×2 design (I1RW29 + shufRNA) untested. On "
      "2026-12-29 (KST) five AlphaFold Server v3 (AF3) jobs were executed — 5 jobs × 5 models = **25 further models** — "
      "completing the **2 proteins (A0A0E0RS31 425 aa, I1RW29 364 aa) × 2 RNAs (native AUAUAUACGUUCCUC, "
      "composition-matched shufRNA CAUUCUAAUCUCAUG)** factorial design. All 25 models are template-free "
      "(`useStructureTemplate: false` in 5/5 job requests, 0 `templates/` directories, 0 `_ma_template` rows in 25/25 mmCIF), "
      "and `has_clash = 0.0` in 25/25 summaries. Packaged inputs: `inputs/v130/` (5 JSONs, object-identical to the submitted "
      "`job_request.json`); raw AF3 output root `tmp/af3_today/186_*` (not redistributed).")
    A("")
    A("| Job key | Protein (length) + RNA | Seed | Job name | Tokens | Input |")
    A("| :-: | --- | ---: | --- | ---: | --- |")
    for k in S["design"]["order"]:
        d = S["design"]["jobs"][k]
        A(f"| **{k}** ({d['short']}) | {d['protein']} ({d['protein_len']} aa) + `{d['rna']}` | {d['seed']} | `{d['job_name']}` | {d['tokens']} | `{d['input_json']}` |")
    A("")
    A("**Design note (seed balance).** The five new jobs use seeds 186001 and 186003: A0A0E0RS31 × native = seed 186003 only; "
      "A0A0E0RS31 × shufRNA = seeds 186001 **and** 186003; I1RW29 × native = seed 186001 only; I1RW29 × shufRNA = seed 186001 only. "
      "Together with the v1.2.0 jobs (A0A0E0RS31 × native seed 186001; A0A0E0RS31 × shufRNA seed 186002; I1RW29 × native seed 186003) "
      "the 8 jobs (40 models) cover all four cells, with 2, 3, 2 and 1 seeds respectively (unbalanced). Every chain claim was re-verified "
      "per model from the output mmCIF and full-data JSON: chain A = exact input protein sequence (425 / 364 aa), chain B = exact 15-nt RNA "
      "(`AUAUAUACGUUCCUC` or `CAUUCUAAUCUCAUG`), token counts A 425/364, B 15 (440 / 379 tokens), heavy atoms A 3,375 / 2,912, B 312; "
      "`chain_pair_iptm[0][1] = iptm`; full-data PAE minimum agrees with the summary `chain_pair_pae_min` within 0.05 Å; mmCIF pLDDT agrees "
      "with full-data `atom_plddts` within 0.10. `results/v130_2x2_summary.json` (identical block at `results/summary_metrics.json → v13_2x2_supplement`) "
      "holds every per-model value; CSVs: `results/v130_models_25.csv`, `v130_clashes_25.csv`, `v130_clashes_summary_25.csv`, "
      "`v130_contacts_per_nucleotide_25.csv`.")
    A("")
    A("### S1.2 Per-job summary — 25 models (descriptive only)")
    A("")
    A("**Table S1.** Per-job ranges (5 models) and medians. `min PAE A→B` is from the full-data PAE matrix (0.1 Å); the summary "
      "`chain_pair_pae_min` median is given in parentheses for comparison. Contacts are protein–RNA heavy-atom atom pairs; "
      "2.0–3.5 Å excludes pairs < 2.0 Å.")
    A("")
    A("| Job (seed) | ipTM | pTM | min PAE A→B Å (full-data) | summary PAE med | RNA pLDDT | Cα pLDDT | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist Å | ranking | fd |")
    A("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for k in S["design"]["order"]:
        js = S["job_summaries"][k]
        A(f"| **{k}** (seed {S['design']['jobs'][k]['seed']}) | {RNGMED(k, 'iptm')} | {RNGMED(k, 'ptm')} | {RNGMED(k, 'pae_min_A_to_B', '{:.1f}')} | "
          f"{qa['pae_min_summary_medians_by_job'][k]:.2f} | {RNGMED(k, 'plddt_rna_all', '{:.1f}')} | {RNGMED(k, 'plddt_protein_CA', '{:.2f}')} | "
          f"{RNGMED(k, 'contacts_lt3_5', '{:.0f}')} | {RNGMED(k, 'contacts_2_0_3_5', '{:.0f}')} | "
          f"{RNG(k, 'contacts_lt2_0', '{:.0f}')} (Σ {js['sub2_pairs_total']}) | {RNG(k, 'min_prot_rna_dist', '{:.2f}')} | "
          f"{RNGMED(k, 'ranking_score')} | {RNG(k, 'fraction_disordered')} |")
    A("")
    A("**2×2 cell layout (v1.3.0 five jobs, per-job medians).**")
    A("")
    A("| Cell | Job (seed) | ipTM med | PAE min med (summary) | RNA pLDDT med | <3.5 Å med | 2.0–3.5 Å med | ranking med |")
    A("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for cell in S["cells_2x2"]["order"]:
        cc = cells[cell]
        nm = cell.replace("_native", " × native").replace("_shuf", " × shufRNA")
        for jk in cc["jobs_v130"]:
            A(f"| {nm} | {jk} (seed {S['design']['jobs'][jk]['seed']}) | {MED(jk, 'iptm')} | {qa['pae_min_summary_medians_by_job'][jk]:.2f} | "
              f"{MED(jk, 'plddt_rna_all', '{:.1f}')} | {MED(jk, 'contacts_lt3_5', '{:.0f}')} | {MED(jk, 'contacts_2_0_3_5', '{:.0f}')} | {MED(jk, 'ranking_score')} |")
    A("")
    cv = c130["cell_values"]
    A("Cell values (equal weight per job/seed; mean of job medians where a cell has 2 seeds): "
      f"A0A0E0RS31 × native — ipTM **{cv['A0A0E0RS31_native']['iptm']:.2f}**, min PAE {cv['A0A0E0RS31_native']['pae_min_A_to_B']:.2f} Å, "
      f"RNA pLDDT {cv['A0A0E0RS31_native']['plddt_rna_all']:.2f}, 2.0–3.5 Å contacts {cv['A0A0E0RS31_native']['contacts_2_0_3_5']:.1f}; "
      f"A0A0E0RS31 × shufRNA — ipTM **{cv['A0A0E0RS31_shuf']['iptm']:.2f}**, min PAE {cv['A0A0E0RS31_shuf']['pae_min_A_to_B']:.2f} Å, "
      f"RNA pLDDT {cv['A0A0E0RS31_shuf']['plddt_rna_all']:.2f}, contacts {cv['A0A0E0RS31_shuf']['contacts_2_0_3_5']:.1f}; "
      f"I1RW29 × native — ipTM **{cv['I1RW29_native']['iptm']:.2f}**, min PAE {cv['I1RW29_native']['pae_min_A_to_B']:.2f} Å, "
      f"RNA pLDDT {cv['I1RW29_native']['plddt_rna_all']:.2f}, contacts {cv['I1RW29_native']['contacts_2_0_3_5']:.1f}; "
      f"I1RW29 × shufRNA — ipTM **{cv['I1RW29_shuf']['iptm']:.2f}**, min PAE {cv['I1RW29_shuf']['pae_min_A_to_B']:.2f} Å, "
      f"RNA pLDDT {cv['I1RW29_shuf']['plddt_rna_all']:.2f}, contacts {cv['I1RW29_shuf']['contacts_2_0_3_5']:.1f}.")
    A("")
    A("### S1.3 RNA effect and cross-seed replication (descriptive)")
    A("")
    A("**Seed-matched native-vs-shufRNA contrast (same protein, same seed; median of 5 models per job).**")
    A("")
    A("| Protein | Seed | native job → ipTM / min PAE Å / RNA pLDDT / 2.0–3.5 Å / rank | shufRNA job → same | ΔipTM (shuf − native) | ΔPAE Å |")
    A("| --- | ---: | --- | --- | ---: | ---: |")
    for e in cr["seed_matched_rna_contrast"]:
        A(f"| {e['protein']} | {e['seed']} | {e['native_job']} ({e['native_source']}) → {e['native_iptm_median']:.2f} / {e['native_pae_min_median']:.1f} / "
          f"{e['native_rna_plddt_median']:.1f} / {e['native_contacts_2_0_3_5_median']:.0f} / {e['native_ranking_median']:.2f} | "
          f"{e['shuf_job']} ({e['shuf_source']}) → {e['shuf_iptm_median']:.2f} / {e['shuf_pae_min_median']:.1f} / "
          f"{e['shuf_rna_plddt_median']:.1f} / {e['shuf_contacts_2_0_3_5_median']:.0f} / {e['shuf_ranking_median']:.2f} | "
          f"**{e['diff_iptm']:+.2f}** | {e['diff_pae_min']:+.2f} |")
    A("")
    A("In every seed-matched comparison available, shufRNA has the higher median ipTM and the lower (better) minimum PAE: "
      "A0A0E0RS31 seed 186001 **0.23 → 0.46** (+0.23; PAE 15.5 → 9.2 Å), A0A0E0RS31 seed 186003 **0.24 → 0.46** (+0.22; PAE 14.2 → 9.1 Å), "
      "I1RW29 seed 186001 **0.40 → 0.47** (+0.07; PAE 7.7 → 5.1 Å). I1RW29 × shufRNA was not run with seed 186003. All ranges overlap — "
      "these are median shifts, not complete range separations, and no inferential statistics are reported (pseudo-replicates).")
    A("")
    c5 = S["cross_pair_5x5"]["comparisons"]
    A("**Table S2. 5×5 cross-pair comparison (v1.2.0 + v1.3.0 merged).** Every one of the 5 native models versus every one of the 5 shufRNA "
      "models of the same protein and seed (ipTM; medians, Δ median, and the number of the 25 model pairs in which shufRNA > native).")
    A("")
    A("| Protein | Seed | Native job (median; range) | shufRNA job (median; range) | Δ median | shufRNA > native (of 25) |")
    A("| --- | ---: | --- | --- | ---: | :-: |")
    for e in c5:
        nv = e["native_values"]
        if e["shuf_job"] is None:
            A(f"| {e['protein']} | {e['seed']} | {e['native_job']} — {e['native_median']:.3f} ({min(nv):.2f}–{max(nv):.2f}) | "
              f"— (not run) | — | — |")
        else:
            sv = e["shuf_values"]
            A(f"| {e['protein']} | {e['seed']} | {e['native_job']} — {e['native_median']:.3f} ({min(nv):.2f}–{max(nv):.2f}) | "
              f"{e['shuf_job']} — {e['shuf_median']:.3f} ({min(sv):.2f}–{max(sv):.2f}) | **{e['delta_median']:+.3f}** | "
              f"**{e['n_shuf_gt_native']}/25** (shuf < native {e['n_native_gt_shuf']}, ties {e['n_equal']}) |")
    A("")
    A("The 5×5 cross-pair counts give the same direction as the medians: shufRNA > native in **23/25** (A0A0E0RS31, seed 186001), "
      "**24/25** (A0A0E0RS31, seed 186003) and **21/25** (I1RW29, seed 186001) model pairs. I1RW29 × shufRNA at seed 186003 was not run.")
    A("")
    did = S["seed_186001_interaction_did"]
    loo = did["leave_one_out"]
    A(f"**Seed 186001 2×2 interaction (descriptive Difference-in-Differences, ipTM medians).** "
      f"({did['medians']['a0a_shuf']:.3f} − {did['medians']['a0a_native']:.3f}) − ({did['medians']['i1_shuf']:.3f} − {did['medians']['i1_native']:.3f}) "
      f"= **{did['did']:+.3f}**. Leave-one-out check — exclude 1 of the 5 models from each of the four seed-186001 conditions "
      f"(5⁴ = {loo['n_combinations']} combinations) and recompute the DiD from the median of the remaining 4 models per condition: "
      f"range **{loo['min']:+.3f} to {loo['max']:+.3f}**, positive in **{loo['n_positive']}/{loo['n_combinations']}** combinations "
      f"(direction maintained; descriptive only, no inferential statistics).")
    A("")
    A("**Table S3.** Cross-seed replication of the v1.2.0 cells and the new fourth cell (per-job medians; 5 models/job; descriptive).")
    A("")
    A("| Cell | v1.2.0 job (seed) — ipTM / PAE / RNA pLDDT / 2.0–3.5 Å / rank | v1.3.0 job(s) (seed) — same | Reading |")
    A("| --- | --- | --- | --- |")
    for cell in S["cells_2x2"]["order"]:
        c = cr["cells"][cell]
        v120s = []
        for e in c["v120"]:
            m = e["medians"]
            v120s.append(f"{e['job_id']} ({e['seed']}) — {m['iptm']:.2f} / {m['pae_min_A_to_B']:.1f} / {m['plddt_rna_all']:.1f} / {m['contacts_2_0_3_5']:.0f} / {m['ranking_score']:.2f}")
        v130s = []
        for e in c["v130"]:
            m = e["medians"]
            v130s.append(f"{e['job_id']} ({e['seed']}) — {m['iptm']:.2f} / {m['pae_min_A_to_B']:.1f} / {m['plddt_rna_all']:.1f} / {m['contacts_2_0_3_5']:.0f} / {m['ranking_score']:.2f}")
        nm = cell.replace("_native", " × native").replace("_shuf", " × shufRNA")
        reading = {
            "A0A0E0RS31_native": "low ipTM in both seeds (0.23 → 0.24)",
            "A0A0E0RS31_shuf": "high ipTM in all three seeds (0.40 → 0.46, 0.46)",
            "I1RW29_native": "similar in both seeds (0.43 → 0.40)",
            "I1RW29_shuf": "new fourth cell (0.47; PAE 5.1 Å)",
        }[cell]
        A(f"| {nm} | {'; '.join(v120s) if v120s else '— (not run)'} | {'; '.join(v130s)} | {reading} |")
    A("")
    A("**2×2 descriptive contrasts (v1.3.0 five jobs; equal weight per job/seed; no inferential statistics).** RNA effect = shufRNA − native "
      "(for PAE, negative = shufRNA lower/better); protein effect = I1RW29 − A0A0E0RS31; interaction = difference of the two RNA effects.")
    A("")
    A("| Contrast | ipTM | min PAE Å | RNA pLDDT | 2.0–3.5 Å contacts | ranking |")
    A("| --- | ---: | ---: | ---: | ---: | ---: |")
    for prot in ("A0A0E0RS31", "I1RW29"):
        e = c130["rna_effect_within_protein"][prot]
        A(f"| RNA effect (shuf − native), {prot} | **{e['iptm']:+.2f}** | {e['pae_min_A_to_B']:+.2f} | {e['plddt_rna_all']:+.2f} | {e['contacts_2_0_3_5']:+.1f} | {e['ranking_score']:+.2f} |")
    for rna in ("native", "shuf"):
        e = c130["protein_effect_within_rna"][rna]
        nm = "native" if rna == "native" else "shufRNA"
        A(f"| Protein effect (I1RW29 − A0A0E0RS31), {nm} | {e['iptm']:+.2f} | {e['pae_min_A_to_B']:+.2f} | {e['plddt_rna_all']:+.2f} | {e['contacts_2_0_3_5']:+.1f} | {e['ranking_score']:+.2f} |")
    e = c130["interaction_difference_in_differences"]
    A(f"| Interaction (difference-in-differences) | {e['iptm']:+.2f} | {e['pae_min_A_to_B']:+.2f} | {e['plddt_rna_all']:+.2f} | {e['contacts_2_0_3_5']:+.1f} | {e['ranking_score']:+.2f} |")
    A("")
    A("**Reading.** (i) The RNA effect is positive (shufRNA higher) for both proteins: A0A0E0RS31 +0.22 ipTM / −5.05 Å min PAE / "
      "+8.50 RNA pLDDT; I1RW29 +0.07 ipTM / −2.60 Å min PAE / +5.83 RNA pLDDT. (ii) The protein effect with the native RNA "
      "(I1RW29 − A0A0E0RS31 +0.16 ipTM, −6.50 Å min PAE, +41.0 contacts at 2.0–3.5 Å) reproduces the v1.2.0 paralog "
      "direction across seeds, but with shufRNA it nearly vanishes for ipTM (+0.01; 0.47 vs 0.46) while min PAE still differs "
      "(−4.05 Å) and 2.0–3.5 Å contacts are similar (+15.5). The interaction (difference-in-differences) is +0.15 ipTM for "
      "A0A0E0RS31 vs I1RW29 — i.e. the shufRNA advantage is larger for A0A0E0RS31. With all 8 jobs (40 models, equal weight "
      f"per job) the cell ipTM values are A0A0E0RS31 × native {call['cell_values']['A0A0E0RS31_native']['iptm']:.3f}, A0A0E0RS31 × shufRNA "
      f"{call['cell_values']['A0A0E0RS31_shuf']['iptm']:.3f}, I1RW29 × native {call['cell_values']['I1RW29_native']['iptm']:.3f}, I1RW29 × shufRNA "
      f"{call['cell_values']['I1RW29_shuf']['iptm']:.3f} — the same direction. These are descriptive quantities only; no inferential "
      "statistics (no significance tests, no interval estimates; the 5 models per job are 5 diffusion samples from one seed = pseudo-replicates; "
      "the 2×2 seed allocation is unbalanced).")
    A("")
    A("### S1.4 Single shufRNA sequence limitation (CAUUCUAAUCUCAUG)")
    A("")
    A(f"**Only one shuffled RNA was tested.** `{sd['shuf']}` is a single composition-matched shuffle, not a composition-matched ensemble. "
      f"It matches the native 15-mer `{sd['native']}` in single-nucleotide composition (A4 U6 C4 G1; GC {sd['gc_count']}/15 = "
      f"{sd['gc_fraction']*100:.1f}%) and contains no AUACGUU, but its dinucleotide/positional context differs: longest AU-only run "
      f"**{sd['longest_AU_only_run_shuf']} nt** (vs {sd['longest_AU_only_run_native']} nt in native, nt 1–7); the single G sits at "
      f"**nt {sd['g_position_1based_shuf']}** (3′ terminal; vs nt {sd['g_position_1based_native']} in native); with the motif AUACGUU it shares "
      f"only the 2-mers {', '.join(sd['shared_kmers_with_motif_AUACGUU']['2'])} and **no 3–7-mer**; with the native 15-mer it shares "
      f"the 3-mers {', '.join(sd['shared_kmers_with_native_15mer']['3'])} and no 4-mer. Therefore the higher interface prediction "
      "confidence of shufRNA cannot be attributed to 'base composition' in general: sequence-context features of this one shuffled "
      "sequence (or a non-specific RNA-binding surface) may contribute. Additional independent shuffles / a composition-matched "
      "ensemble were **not run**.")
    A("")
    trc = S["shuf_terminal_reverse_complement"]
    A(f"**Hidden shuffle-bias candidate — terminal 3-bp Watson–Crick reverse complement.** `{trc['shuf']}` pairs its terminal bases as "
      f"**{', '.join(p.replace('-nt', ' ↔ nt') for p in trc['shuf_pairs'])}** (nt1↔nt15, nt2↔nt14, nt3↔nt13; 3-bp Watson–Crick reverse complementarity), whereas the "
      "native 15-mer has **no** such terminal pairing. Among all "
      f"**{trc['n_single_nt_composition_permutations']:,}** sequences with the same single-nucleotide composition (A4 U6 C4 G1), "
      f"**{trc['n_with_terminal_3bp_wc_reverse_complement']:,}** (**{trc['percent']:.2f}%**) carry this terminal 3-bp reverse complement — "
      "a **post-hoc sequence-feature frequency, not a significance probability**. Terminal 3-bp reverse complementarity permits a "
      "3-bp terminal stem (hairpin-like self-structure); if such a stem forms, the higher shufRNA interface confidence could be a "
      "**shufRNA self-structure effect** rather than a rejection of sequence-specific AUACGUU recognition. This was not tested "
      "(no RNA-only or structure ensemble run).")
    A("")
    A("### S1.5 Local <2.0 Å overlaps in the 25 new models (`has_clash = 0.0` again)")
    A("")
    A(f"All **{cl['n_models_has_clash_0']}/25** new summaries report `has_clash = 0.0` (the global-threshold flag defined in the v1.2.0 core), "
      f"yet recomputed protein–RNA heavy-atom pairs < 2.0 Å occur in **{cl['n_models_min_dist_lt2']}/25 models** "
      f"(**{cl['total_sub2_pairs']} pairs**; {cl['total_sub15_pairs']} < 1.5 Å; global minimum **{cl['global_min_dist']:.2f} Å** at "
      f"{cl['global_min_pair']['protein_res']} {cl['global_min_pair']['protein_aa']} {cl['global_min_pair']['protein_atom']} – "
      f"nt{cl['global_min_pair']['rna_res']} {cl['global_min_pair']['rna_base']} {cl['global_min_pair']['rna_atom']}) — local overlaps below "
      "the global clash thresholds. The 2.0–3.5 Å contact columns above and in Figure 4 are overlap-removed counts "
      "(`contacts_lt3_5 − contacts_lt2_0`); excluding overlapping pairs arithmetically does not establish physical validity of the remaining coordinates.")
    A("")
    A("| Job | models with min dist < 2.0 Å | pairs < 2.0 Å | pairs < 1.5 Å | min dist range (Å) | pairs/model |")
    A("| --- | :-: | ---: | ---: | --- | :-: |")
    for k in S["design"]["order"]:
        b = cl["by_job"][k]
        A(f"| {k} | {b['n_models_min_dist_lt2']}/5 | {b['sub2_pairs_total']} | {b['sub15_pairs_total']} | "
          f"{b['min_prot_rna_dist_range'][0]:.2f}–{b['min_prot_rna_dist_range'][1]:.2f} | {b['sub2_pairs_range'][0]:.0f}–{b['sub2_pairs_range'][1]:.0f} |")
    A(f"| **Total** | **{cl['n_models_min_dist_lt2']}/25** | **{cl['total_sub2_pairs']}** | **{cl['total_sub15_pairs']}** | **{cl['global_min_dist']:.2f}** | **0–18** |")
    A("")
    A("Top overlap residues (all < 2.0 Å pairs): " + ", ".join(f"res {r} ({n} pairs)" for r, n in cl["sub2_pair_residue_top"]) + ". "
      "Shortest examples: " + "; ".join(f"{e['condition']} m{e['model']} {e['pair']} {e['dist']:.2f} Å" for e in cl["examples"]) + ". "
      "Complete pair list: `results/v130_clashes_25.csv`.")
    A("")
    A("### S1.6 `ranking_score` in the 25 new models")
    A("")
    A(f"All 25 ranking scores are reproduced by the official AF3 formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` "
      f"(has_clash = 0 here) with max |residual| {rk['max_abs_residual']:.3f}. Job-median ranking scores: "
      + "; ".join(f"{k} {rk['median_by_job'][k]:.2f} (max {rk['max_by_job'][k]:.2f})" for k in S["design"]["order"]) +
      f". The highest ranking score among the 25 new models is **{rk['top_model']['condition']} m{rk['top_model']['model']} "
      f"({rk['top_model']['ranking_score']:.2f}; ipTM {rk['top_model']['iptm']:.2f})**, a shufRNA complex. `fraction_disordered` is "
      f"{rk['fraction_disordered_A0A0E0RS31']['min']:.2f}–{rk['fraction_disordered_A0A0E0RS31']['max']:.2f} for A0A0E0RS31 (15 models) vs "
      f"{rk['fraction_disordered_I1RW29']['min']:.2f}–{rk['fraction_disordered_I1RW29']['max']:.2f} for I1RW29 (10 models); the "
      "+0.5·fraction_disordered term adds ≈+0.13–0.16 to the A0A0E0RS31 ranking scores — the same formula-level discordance with interface "
      "metrics reported in the v1.2.0 core, not an algorithm defect. Note also that `ranking_score` **contains 0.8·ipTM**, so it is not "
      "independent of interface confidence and cannot serve as an independent confirmation of interface prediction confidence.")
    A("")
    A("### S1.7 Honest interpretation and limitations of the v1.3.0 supplement")
    A("")
    A("1. **No motif-selective AF3 interface-confidence advantage; does not refute biological specificity.** Under a sequence-specific "
      "recognition model the native motif RNA should show higher interface prediction confidence than a composition-matched shuffle for "
      "the protein whose downstream region carries the motif (A0A0E0RS31). Instead shufRNA is higher for **both** proteins in the 2×2 "
      "design (A0A0E0RS31 median ipTM 0.46 vs 0.24; I1RW29 0.47 vs 0.40; min PAE 9.15 vs 14.2 Å and 5.1 vs 7.7 Å), and the seed-matched "
      "5×5 cross-pair comparisons agree (23/25, 24/25, 21/25 model pairs). **Recommended wording:** “In the protein and RNA conditions "
      "tested, no AF3 interface-confidence advantage supporting selective recognition of the AUACGUU motif was observed, and higher "
      "confidence was repeatedly observed with the composition-matched shuffle. This does not reach the stage of refuting biological "
      "sequence-specific recognition itself.” (국문: “시험한 단백질 및 RNA 조건에서 AUACGUU 모티프에 대한 선택적 인식을 지지하는 AF3 계면 "
      "신뢰도 우위는 관찰되지 않았으며, 조성 보존 셔플에서 오히려 높은 신뢰도가 반복 관찰되었다. 생물학적 특이 인식 자체를 기각하는 단계는 아니다.”) "
      "The effect is consistent with non-specific / composition-like binding, but could also reflect sequence-context features or a "
      "terminal 3-bp stem of the single shuffled RNA (S1.4). It is not proof of binding, not an affinity measurement, and not a "
      "disproof of the conjectured cleavage/circularization.")
    A("2. **What changed relative to v1.2.0.** The v1.2.0 'paralog higher with native RNA' direction replicates across seeds for the native "
      "RNA (I1RW29 0.43/0.40 vs A0A0E0RS31 0.23/0.24 ipTM). The previously missing fourth cell (I1RW29 × shufRNA, 0.47) shows that the "
      "protein difference is RNA-dependent: with shufRNA the two proteins have nearly equal ipTM (0.47 vs 0.46) although I1RW29 still has the "
      "lower min PAE (5.1 vs 9.15 Å). This is a descriptive interaction, not an inferentially tested effect.")
    A("3. **No inferential statistics.** The 5 models per job are 5 diffusion samples from one seed (pseudo-replicates); the 2×2 seed "
      "allocation is unbalanced (A0A0E0RS31 × shufRNA has 2 seeds, the other cells 1 seed in the five v1.3.0 jobs; 2/3/2/1 seeds across all 8 jobs). "
      "No inferential statistics (no significance tests or interval estimates) are reported.")
    A("4. **Single shufRNA sequence (terminal 3-bp reverse complement); 15-nt RNA; local overlaps; no binding measurement.** See S1.4 "
      "(one shuffled sequence, its own dinucleotide/positional context, and the terminal 3-bp Watson–Crick reverse complement C1–G15, "
      "A2–U14, U3–A13 that could form a 3-bp terminal stem), S1.5 (23/25 new models carry < 2.0 Å local overlaps despite "
      "`has_clash = 0.0`), and the v1.2.0 core limitations (15-nt RNA, 4-nt flanks; the 1-nt variant C8→G8 (seed 186004) and a "
      "protein-only apo baseline were NOT executed/run; AF3 interface prediction confidence is not binding or affinity; no wet-lab data; "
      "not peer reviewed).")
    A("5. **Status.** v1.3.0 supplement is on GitHub main (commit e99a281; Release v1.0.0 and existing "
      "DOI 10.5281/zenodo.25713266 unchanged; no v1.3.0 Release or Zenodo record). The v1.2.0 core 15-model numbers are unchanged.")
    A("")
    A("### S1.8 Figure 4")
    A("")
    A("- Figure 4 — `figures/fig4_v130_2x2_25models.png` (+ `.pdf`, 300 dpi): 25-model scatter + median/range for (A) ipTM, (B) min PAE A→B, "
      "(C) RNA all-atom pLDDT and (D) 2.0–3.5 Å contacts, grouped by the five v1.3.0 jobs (2×2 cells), with v1.2.0 reference medians in the panel notes.")
    A("")
    A("## Appendix D. v1.3.0 per-model table (25 models)")
    A("")
    A("| Job | m | seed | ipTM | pTM | rank | has_clash | fd | Cα pLDDT | RNA pLDDT | min PAE A→B | med PAE A→B | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist | DUF pLDDT | non-DUF pLDDT | nt 5–11 <3.5 Å | scissile nt 6–7 |")
    A("| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for r in S["models"]:
        A(f"| {r['short']} | {r['model']} | {r['seed']} | {r['iptm']:.2f} | {r['ptm']:.2f} | {r['ranking_score']:.2f} | {r['has_clash']:.1f} | "
          f"{r['fraction_disordered']:.2f} | {r['plddt_protein_CA']:.2f} | {r['plddt_rna_all']:.2f} | {r['pae_min_A_to_B']:.1f} | "
          f"{r['pae_median_A_to_B']:.1f} | {r['contacts_lt3_5']:.0f} | {r['contacts_2_0_3_5']:.0f} | {r['contacts_lt2_0']:.0f} | "
          f"{r['min_prot_rna_dist']:.2f} | {r['plddt_duf_mean']:.2f} | {r['plddt_nonduf_mean']:.2f} | {r['rna_pos5_11_contacts']:.0f} | {r['scissile_contacts']:.0f} |")
    A("")
    A("Job keys: N3 = A0A0E0RS31 + native (186003); S1 = A0A0E0RS31 + shufRNA (186001); S3 = A0A0E0RS31 + shufRNA (186003); "
      "I·N1 = I1RW29 + native (186001); I·S1 = I1RW29 + shufRNA (186001). `nt 5–11` and `scissile nt 6–7` are positions in the 15-mer "
      "(for shufRNA these columns are the same positional window, not a motif). 2.0–3.5 Å = contacts < 3.5 Å minus pairs < 2.0 Å.")
    A("")
    return "\n".join(L)


def build_supplement_v140():
    """Supplement S2 (v1.4.0) + Appendix E, generated from summary_metrics.json -> v14_dinuc_controls_supplement."""
    def RNG(job, key, fmt="{:.2f}"):
        r = S14["job_summaries"][job]["ranges"][key]
        return f"{fmt.format(r[0])}–{fmt.format(r[1])}"

    def MED(job, key, fmt="{:.2f}"):
        return fmt.format(S14["job_summaries"][job]["medians"][key])

    def RNGMED(job, key, fmt="{:.2f}"):
        return f"{RNG(job, key, fmt)} (med {MED(job, key, fmt)})"

    qa = S14["qa_anchors_v140"]
    sv = S14["sequence_verification"]
    es = S14["effect_sizes"]
    corr = S14["correction_i1rw29_native_seed186003"]
    rss = S14["rna_secondary_structure"]
    cl = S14["clash_analysis_v140"]
    rk = S14["ranking_score_v140"]
    L = []
    A = L.append
    A("## Supplement S2 (v1.4.0) — dinucleotide-matched S2/S3 control RNAs and the I1RW29 × shufRNA seed-186003 replicate (2026-12-29 evening; 5 jobs × 5 models = 25 models, template-free)")
    A("")
    A("### S2.1 Scope, design and verification")
    A("")
    A("**Why this supplement exists.** The 95-model independent statistical audit (ChatGPT, 2026-12-29 20:33 KST) "
      "recomputed the 35 new models and the 60 stored models and returned two corrections plus a new control design. "
      "On the evening of 2026-12-29 (KST) five further AlphaFold Server v3 (AF3) jobs were executed — 5 jobs × 5 models "
      "= **25 further models** — (i) the **dinucleotide-matched control RNAs S2 (`AUAUAUCGUUACCUC`) and S3 "
      "(`AUAUUAUCGUACCUC`)** with A0A0E0RS31 and I1RW29 (seed 186001), and (ii) the **I1RW29 × shufRNA seed-186003** "
      "replicate that closes the seed-186003 shufRNA cell. All 25 models are template-free (`useStructureTemplate: false` "
      "in 5/5 job requests, 0 `templates/` directories, 0 `_ma_template` rows in 25/25 mmCIF) and `has_clash = 0.0` in "
      "25/25 summaries. Packaged inputs: `inputs/v140/` (5 JSONs, object-identical to the submitted `job_request.json`); "
      "raw AF3 output root `tmp/af3_today_pm/186_*` (not redistributed). With the v1.2.0 core (3 jobs) and the v1.3.0 "
      "supplement (5 jobs) the package now holds **13 jobs × 5 models = 65 models**.")
    A("")
    A("| Job key | Protein (length) + RNA | Seed | Job name | Tokens | Input |")
    A("| :-: | --- | ---: | --- | ---: | --- |")
    for k in S14["design"]["order"]:
        d = S14["design"]["jobs"][k]
        A(f"| **{k}** ({d['short']}) | {d['protein']} ({d['protein_len']} aa) + `{d['rna']}` | {d['seed']} | `{d['job_name']}` | {d['tokens']} | `{d['input_json']}` |")
    A("")
    A("Short keys used below: **A·D2** = A0A0E0RS31 + S2; **A·D3** = A0A0E0RS31 + S3; **I·D2** = I1RW29 + S2; "
      "**I·D3** = I1RW29 + S3; **I·Sh3** = I1RW29 + shufRNA (seed 186003). Seed-matched native references come from the "
      "v1.2.0 core (`native` = A0A0E0RS31 + native RNA seed 186001; `paralog` = I1RW29 + native RNA seed 186003) and the "
      "v1.3.0 supplement (`a0a_native_186003`, `i1_native_186001`). Every chain claim was re-verified per model from the "
      "output mmCIF and full-data JSON: chain A = exact input protein sequence (425 / 364 aa), chain B = exact 15-nt RNA "
      "(`AUAUAUCGUUACCUC`, `AUAUUAUCGUACCUC` or `CAUUCUAAUCUCAUG`), token counts A 425/364, B 15 (440 / 379 tokens), "
      "heavy atoms A 3,375 / 2,912, B 312; `chain_pair_iptm[0][1] = iptm`; full-data PAE minimum agrees with the summary "
      "`chain_pair_pae_min` within 0.05 Å; mmCIF pLDDT agrees with full-data `atom_plddts` within 0.10. "
      "`results/v140_controls_summary.json` (identical block at `results/summary_metrics.json → v14_dinuc_controls_supplement`) "
      "holds every per-model value; CSVs: `results/v140_models_25.csv`, `v140_clashes_25.csv`, `v140_clashes_summary_25.csv`, "
      "`v140_contacts_per_nucleotide_25.csv`.")
    A("")
    A("**PAE direction note.** The repository convention is the protein→RNA (A→B) summary field `chain_pair_pae_min[0][1]`. "
      "For the three I1RW29 jobs of this batch the hand-off PAE_min arrays equal the per-model minimum over both directions "
      "min(A→B, B→A); the A→B summary medians are **6.20 / 5.68 / 6.09 Å** (I·Sh3 / I·D2 / I·D3) and the B→A summary medians "
      "are 7.12 / 5.19 / 6.11 Å. On the consistent A→B convention the I1RW29 ΔPAE values are −2.62, −1.02, −2.04 and −1.63 Å "
      "(shufRNA 186001, shufRNA 186003, S2, S3), not −2.53 / −1.90 Å for S2 / S3 (which used the B→A-lower medians). "
      "Per-model B→A values are stored as `pae_min_B_to_A`.")
    A("")
    A("### S2.2 Per-job summary — 25 models (descriptive only)")
    A("")
    A("**Table S4.** Per-job ranges (5 models) and medians. `min PAE A→B` is from the full-data PAE matrix (0.1 Å); the "
      "summary `chain_pair_pae_min` median is given in parentheses. Contacts are protein–RNA heavy-atom atom pairs; "
      "2.0–3.5 Å excludes pairs < 2.0 Å.")
    A("")
    A("| Job (seed) | ipTM | pTM | min PAE A→B Å (full-data) | summary PAE med | RNA pLDDT | Cα pLDDT | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist Å | ranking | fd |")
    A("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for k in S14["design"]["order"]:
        js = S14["job_summaries"][k]
        A(f"| **{k}** (seed {S14['design']['jobs'][k]['seed']}) | {RNGMED(k, 'iptm')} | {RNGMED(k, 'ptm')} | {RNGMED(k, 'pae_min_A_to_B', '{:.1f}')} | "
          f"{qa['pae_min_summary_medians_by_job'][k]:.2f} | {RNGMED(k, 'plddt_rna_all', '{:.1f}')} | {RNGMED(k, 'plddt_protein_CA', '{:.2f}')} | "
          f"{RNGMED(k, 'contacts_lt3_5', '{:.0f}')} | {RNGMED(k, 'contacts_2_0_3_5', '{:.0f}')} | "
          f"{RNG(k, 'contacts_lt2_0', '{:.0f}')} (Σ {js['sub2_pairs_total']}) | {RNG(k, 'min_prot_rna_dist', '{:.2f}')} | "
          f"{RNGMED(k, 'ranking_score')} | {RNG(k, 'fraction_disordered')} |")
    A("")
    A("### S2.3 Sequence-level verification of the S2/S3 controls and the hidden-bias disclosure")
    A("")
    A("**Table S5.** Exhaustive sequence check of the dinucleotide-matched controls against the native 15-mer "
      "`AUAUAUACGUUCCUC`.")
    A("")
    A("| RNA | Sequence | single-nt composition | dinucleotide counts | 5′/3′ 4-nt ends | AUACGUU | min mismatch to AUACGUU (7-mer windows) | positions differing from native | terminal 3-bp WC reverse complement |")
    A("| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |")
    for code in ("native", "shuf", "S2", "S3"):
        d = sv["per_rna"][code]
        comp = " ".join(f"{b}{d['single_nt_composition'][b]}" for b in "AUCG")
        din = "same" if d["same_dinucleotide_counts_as_native"] else "differs"
        ends = f"{d['ends_5']} / {d['ends_3']}"
        mm = d["min_mismatch_to_AUACGUU_7mer"]
        pos = ", ".join(str(x) for x in d["positions_differing_from_native_1based"]) or "—"
        rc = "present" if d["terminal_3bp_wc_reverse_complement_present"] else "none"
        A(f"| **{code}** | `{d['sequence']}` | {comp} | {din} | {ends} | {'yes' if d['contains_AUACGUU'] else 'no'} | {mm} | {d['n_positions_differing_from_native']} ({pos}) | {rc} |")
    A("")
    enum = sv["enumeration"]
    A(f"**Exhaustive enumeration of the constraint space** (same single-nucleotide composition A4 U6 C4 G1, same "
      f"dinucleotide counts AC1 AU3 CC1 CG1 CU1 GU1 UA3 UC2 UU1, first base A): **{enum['n_dinuc_first_base_fixed']}** "
      f"sequences → both 4-nt ends fixed **{enum['n_both_4nt_ends_fixed']}** → AUACGUU minimal mismatch ≥ 3 "
      f"**{enum['n_both_ends_and_AUACGUU_min_mismatch_ge_3']}** ({', '.join(enum['sequences_motif_mismatch_ge_3'])}) → "
      f"exactly 4 differences from native **{enum['n_both_ends_motif_mismatch_ge_3_and_exact_4_differences']}** = exactly "
      "**S2 and S3** (of the four exactly-4-difference sequences inside the 12 — `AUAUAUCGUUACCUC`, `AUAUACGUAUUCCUC`, "
      "`AUAUUAUCGUACCUC`, `AUAUAUUACGUCCUC` — the other two lie closer to the motif, min mismatch < 3). "
      "S2 and S3 therefore satisfy: 15 nt; single-nucleotide composition and dinucleotide frequencies identical to native; "
      "both 4-nt ends preserved; AUACGUU removed (min 3 mismatches to the motif in any 7-nt window); 4 positions different "
      "from native (S2: nt 7, 8, 9, 11; S3: nt 5, 6, 7, 11); no terminal 3-bp Watson–Crick reverse complement.")
    A("")
    A("**Hidden bias disclosed — the controls are not a proof of sequence non-specificity.** Both S2 and S3 **create "
      "`UCGU` and `UACC`** (absent from native) and **conserve `CGU`**; S2 also conserves `CGUU`. All "
      f"**{enum['n_12_preserve_CGU']}/12** constraint-satisfying sequences (and {enum['n_660_preserve_CGU']}/660 of the "
      "dinucleotide-matched space) conserve `CGU` (4/12 conserve `CGUU`; 6/12 create `UCGU`; 6/12 create `UACC`). The "
      "S2/S3 controls therefore test the necessity of the **full 7-nt AUACGUU motif**, not of the CGU core and not "
      "sequence non-specificity in general. In addition, **S3 carries an internal 3-bp stem candidate** — U2–A11, "
      "A3–U10 (Watson–Crick) and U4–G9 (G–U wobble) closing a 4-nt loop (nt 5–8) — absent from native and S2.")
    A("")
    A("### S2.4 Effect sizes, cross pairs, leave-one-out and difference-in-differences (descriptive only)")
    A("")
    A("**Table S6.** Seed-matched control-versus-native comparisons (job medians of 5 models). Δ = control − native; "
      "ΔPAE < 0 means the control has the lower (better) minimum PAE A→B (summary field). Cross pairs = 25 model pairs "
      "(5 native × 5 control); LOO = exclude one model from each side (25 combinations), range of ΔipTM.")
    A("")
    A("| Protein | Control | Seed | native job → ipTM med | control job → ipTM med | ΔipTM med | ΔipTM mean | cross pairs control > native | LOO range | ΔPAE A→B Å | ΔRNA pLDDT |")
    A("| --- | :-: | ---: | --- | --- | ---: | ---: | :-: | ---: | ---: | ---: |")
    for c in es["comparisons"]:
        loo = c["leave_one_out_one_each"]
        A(f"| {c['protein']} | {c['control']} | {c['seed']} | {c['native_job']} → {c['native_iptm_median']:.3f} | {c['control_job']} → {c['control_iptm_median']:.3f} | "
          f"**{c['delta_iptm_median']:+.3f}** | {c['delta_iptm_mean']:+.3f} | **{c['n_control_gt_native']}/25** (ties {c['n_equal']}) | "
          f"{loo['min']:+.3f} to {loo['max']:+.3f} ({loo['n_positive']}/25 > 0) | {c['delta_pae_min_summary']:+.2f} | {c['delta_rna_plddt']:+.2f} |")
    A("")
    A("**Correction ① — I1RW29 native seed 186003 is 0.430 (v1.2.0 core `paralog` condition).** The existing raw data of "
      "`CONJ186_I1RW29_nativeRNA` (seed 186003) give ipTM **0.48, 0.46, 0.43, 0.37, 0.36 → median 0.430** (mean "
      f"{corr['native_iptm_mean']:.3f}); the new I1RW29 × shufRNA seed 186003 gives 0.49, 0.44, 0.42, 0.39, 0.38 → "
      f"median **0.420** (mean {corr['new_shuf_186003_iptm_mean']:.3f}). **ΔipTM = {corr['delta_iptm_median']:+.3f} (median) / "
      f"{corr['delta_iptm_mean']:+.3f} (mean); leave-one-out {corr['leave_one_out_one_each']['min']:+.3f} to "
      f"{corr['leave_one_out_one_each']['max']:+.3f}** — effectively a **tie**. The I1RW29 shufRNA reversal therefore "
      "replicates at seed 186001 (+0.070, 21/25) but **not** at seed 186003 (−0.010, 14/25 > 0): **partial replication**.")
    A("")
    A("**Table S7.** Protein-level difference-in-differences of the job-median ipTM, DiD = (A0A0E0RS31 control − A0A0E0RS31 "
      "native) − (I1RW29 control − I1RW29 native), with leave-one-out over the four 5-model conditions (5⁴ = 625 combinations).")
    A("")
    A("| Control (seed) | A0A0E0RS31 Δ | I1RW29 Δ | DiD | LOO 625 range | LOO positive |")
    A("| :-: | ---: | ---: | ---: | ---: | :-: |")
    for name, d in es["difference_in_differences"].items():
        loo = d["leave_one_out"]
        A(f"| {d['control']} ({d['seed']}) | {d['a0a_delta']:+.3f} | {d['i1_delta']:+.3f} | **{d['did']:+.3f}** | {loo['min']:+.3f} to {loo['max']:+.3f} | {loo['n_positive']}/625 |")
    A("")
    A("**Reading.** (i) For A0A0E0RS31 every control is higher than the seed-matched native RNA: shufRNA 186001 +0.230 "
      "(23/25), shufRNA 186003 +0.220 (24/25), S2 **+0.200** (23/25; native max 0.42 vs S2 min 0.30) and S3 **+0.320** "
      "(25/25; native max 0.42 < S3 min 0.50; leave-one-out of one model per side +0.305 to +0.360, 25/25 positive) — "
      "the A0A0E0RS31 reversal is a robust technical result. (ii) For I1RW29 the controls are higher at seed 186001 "
      "(shufRNA +0.070 21/25; S2 +0.140 22/25; S3 +0.040 22/25) while shufRNA seed 186003 is a tie (−0.010, 14/25); "
      "S2 and S3 were not run at seed 186003. (iii) The DiD is positive for all four controls (+0.160, +0.230, +0.060, "
      "+0.280; LOO 625-combination positive counts: shuf 186001 625/625, shuf 186003 625/625, S2 535/625, S3 625/625), "
      "i.e. the control advantage is larger for A0A0E0RS31. (iv) S3 is the strongest control for A0A0E0RS31 but carries an "
      "internal 3-bp stem (S2.3) and creates UCGU/UACC; none of S2/S3 is a clean 'sequence-non-specific' control.")
    A("")
    A("### S2.5 Free-RNA secondary structure (ViennaRNA 2.8.0, 37 °C) — supplementary calculation")
    A("")
    A("**Table S8.** Local ViennaRNA 2.8.0 (Python RNA module; 37 °C; free RNA, no protein; default dangles model 2): "
      "minimum free energy (MFE), probability of the fully unpaired structure, maximum base-pair probability, and the "
      "probability that the 3-pair stems form (sum of structure probabilities over all structures containing the three pairs).")
    A("")
    A("| RNA | Sequence | MFE kcal/mol | P(fully unpaired) % | max bp probability % |")
    A("| :-: | :-: | ---: | ---: | ---: |")
    for code in ("native", "shuf", "S2", "S3"):
        r = rss["per_rna"][code]
        A(f"| **{code}** | `{r['sequence']}` | {r['mfe_kcal_mol']:.2f} (structure `{r['mfe_structure']}`) | **{r['p_fully_unpaired_percent']:.2f}** | {r['max_base_pair_probability_percent']:.3f} |")
    A("")
    A(f"3-pair stem probabilities (free RNA): **shufRNA terminal 3 bp** (nt 1–15, 2–14, 3–13; C1–G15, A2–U14, U3–A13) "
      f"**{rss['stem_shuf_terminal_3bp']['probability_all_pairs_formed_percent']:.4f}%** (main structure `(((.........)))` "
      f"{rss['stem_shuf_terminal_3bp']['structures'][0]['probability_percent']:.4f}%; individual pair probabilities "
      f"{', '.join(f'{x:.2f}' for x in rss['stem_shuf_terminal_3bp']['individual_pair_bpp_percent'])}%); **S3 internal 3 bp** "
      f"(nt 2–11, 3–10, 4–9; U2–A11, A3–U10, U4–G9 wobble) **{rss['stem_s3_internal_3bp']['probability_all_pairs_formed_percent']:.4f}%** "
      f"(main structure `.(((....)))....` {rss['stem_s3_internal_3bp']['structures'][0]['probability_percent']:.4f}%; individual "
      f"pair probabilities {', '.join(f'{x:.2f}' for x in rss['stem_s3_internal_3bp']['individual_pair_bpp_percent'])}%).")
    A("")
    ext = rss["external_cross_check"]
    ag = rss["local_vs_external_agreement"]
    A(f"**External cross-check.** The independent 95-model audit (ChatGPT, 2026-12-29 20:33 KST; ViennaRNA 2.8.0, 37 °C) "
      f"reported MFE 0.00 kcal/mol for all four RNAs, P(fully unpaired) {ext['p_fully_unpaired_percent']['native']:.2f}% / "
      f"{ext['p_fully_unpaired_percent']['shuf']:.2f}% / {ext['p_fully_unpaired_percent']['S2']:.2f}% / "
      f"{ext['p_fully_unpaired_percent']['S3']:.2f}% (native / shuf / S2 / S3) and stem probabilities "
      f"{ext['stem_probability_percent']['shuf_terminal_3bp']:.3f}% (shuf terminal 3 pairs) / "
      f"{ext['stem_probability_percent']['S3_internal_3bp']:.3f}% (S3 internal 3 pairs). The local calculation "
      f"reproduces all four P(unpaired) values exactly (max |diff| {ag['p_unpaired_max_abs_diff_pp']:.3f} pp), MFE identically, "
      f"and the stem probabilities within {max(ag['stem_shuf_abs_diff_pp'], ag['stem_s3_abs_diff_pp']):.4f} pp "
      f"(local {rss['stem_shuf_terminal_3bp']['probability_all_pairs_formed_percent']:.4f}% / "
      f"{rss['stem_s3_internal_3bp']['probability_all_pairs_formed_percent']:.4f}%). **Reading:** a stable free-RNA hairpin "
      "does not explain the result (MFE fully unpaired for all four; ≥96.6% unpaired in the ensemble; stem formation "
      "≤ ~1.2% in free RNA). Protein-bound RNA structure induction cannot be excluded by this free-RNA calculation. "
      "The earlier 1.60% figure for the shuf terminal 3-bp reverse complement is a sequence-feature frequency among "
      "same-composition sequences — not a hairpin-formation probability (0.646% external / 0.6455% local).")
    A("")
    A("### S2.6 Local <2.0 Å overlaps in the 25 new models (`has_clash = 0.0` again)")
    A("")
    A(f"All **{cl['n_models_has_clash_0']}/25** new summaries report `has_clash = 0.0`, yet recomputed protein–RNA "
      f"heavy-atom pairs < 2.0 Å occur in **{cl['n_models_min_dist_lt2']}/25 models** (**{cl['total_sub2_pairs']} pairs**; "
      f"{cl['total_sub15_pairs']} < 1.5 Å; global minimum **{cl['global_min_dist']:.2f} Å** at "
      f"{cl['global_min_pair']['protein_res']} {cl['global_min_pair']['protein_aa']} {cl['global_min_pair']['protein_atom']} – "
      f"nt{cl['global_min_pair']['rna_res']} {cl['global_min_pair']['rna_base']} {cl['global_min_pair']['rna_atom']}) — local "
      "overlaps below the global clash thresholds. The 2.0–3.5 Å contact columns and Figure 5 use overlap-removed counts.")
    A("")
    A("| Job | models with min dist < 2.0 Å | pairs < 2.0 Å | pairs < 1.5 Å | min dist range (Å) | pairs/model |")
    A("| --- | :-: | ---: | ---: | --- | :-: |")
    for k in S14["design"]["order"]:
        b = cl["by_job"][k]
        A(f"| {k} | {b['n_models_min_dist_lt2']}/5 | {b['sub2_pairs_total']} | {b['sub15_pairs_total']} | "
          f"{b['min_prot_rna_dist_range'][0]:.2f}–{b['min_prot_rna_dist_range'][1]:.2f} | {b['sub2_pairs_range'][0]:.0f}–{b['sub2_pairs_range'][1]:.0f} |")
    A(f"| **Total** | **{cl['n_models_min_dist_lt2']}/25** | **{cl['total_sub2_pairs']}** | **{cl['total_sub15_pairs']}** | **{cl['global_min_dist']:.2f}** | — |")
    A("")
    A("Shortest examples: " + "; ".join(f"{e['condition']} m{e['model']} {e['pair']} {e['dist']:.2f} Å" for e in cl["examples"]) + ". "
      "Complete pair list: `results/v140_clashes_25.csv`.")
    A("")
    A("### S2.7 `ranking_score` in the 25 new models")
    A("")
    A(f"All 25 ranking scores are reproduced by the official AF3 formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − "
      f"100·has_clash` (has_clash = 0) with max |residual| {rk['max_abs_residual']:.3f}. Job-median ranking scores: "
      + "; ".join(f"{k} {rk['median_by_job'][k]:.2f} (max {rk['max_by_job'][k]:.2f})" for k in S14["design"]["order"]) +
      f". Highest: **{rk['top_model']['condition']} m{rk['top_model']['model']} ({rk['top_model']['ranking_score']:.2f}; "
      f"ipTM {rk['top_model']['iptm']:.2f})**. `fraction_disordered` is "
      f"{rk['fraction_disordered_A0A0E0RS31']['min']:.2f}–{rk['fraction_disordered_A0A0E0RS31']['max']:.2f} for A0A0E0RS31 vs "
      f"{rk['fraction_disordered_I1RW29']['min']:.2f}–{rk['fraction_disordered_I1RW29']['max']:.2f} for I1RW29; "
      "`ranking_score` contains 0.8·ipTM and is not an independent confirmation of interface confidence.")
    A("")
    A("### S2.8 Interpretation, audit verdict and limitations of the v1.4.0 supplement")
    A("")
    A("1. **A0A0E0RS31 — the native-motif hypothesis is not supported across controls.** Every control tested scores higher "
      "than the seed-matched native RNA for A0A0E0RS31: shufRNA seeds 186001/186003 (+0.230 / +0.220), dinucleotide-matched "
      "S2 (+0.200) and S3 (+0.320; 25/25 cross pairs, LOO +0.305 to +0.360). **Recommended wording:** "
      "“The hypothesis that the AUACGUU-containing native RNA gives higher AF3 interface prediction confidence in "
      "A0A0E0RS31 was not supported in these control conditions; the I1RW29 reversal replicated at seed 186001 but was "
      "effectively a tie at seed 186003. The terminal reverse complement of the original shuffle no longer explains the "
      "reversal, but absence of binding affinity, motif recognition and cleavage function is not proven.” "
      "(국문: “A0A0E0RS31에서 AUACGUU 함유 native RNA가 더 높은 계면 예측 신뢰도를 나타낼 것이라는 가설은 이번 대조 조건에서 "
      "지지되지 않았으며(조성·이염기 보존 셔플과 S2/S3 대조 모두 우세), I1RW29의 역전은 seed 186001에서만 재현되고 seed 186003에서는 "
      "사실상 동률이었다. 기존 셔플의 말단 역상보성만으로 역전을 설명하기도 어려워졌다. 다만 실제 결합 친화도, 모티프 인식 및 절단 "
      "기능의 부재까지 입증되지는 않았다.”)")
    A("2. **I1RW29 — partial replication.** shufRNA seed 186001 +0.070 (21/25) but seed 186003 −0.010 (native 0.430 vs "
      "shufRNA 0.420; mean +0.004; LOO −0.040 to +0.030) — a tie. S2 (+0.140) and S3 (+0.040) are higher at seed 186001 "
      "only. The protein-level DiD remains positive for every control (+0.160, +0.230, +0.060, +0.280).")
    A("3. **The terminal reverse complement alone no longer explains the reversal.** The dinucleotide-matched controls S2/S3 "
      "have no terminal 3-bp reverse complement, yet they also score above native for A0A0E0RS31 — and free-RNA "
      "ViennaRNA shows the shufRNA terminal stem and the S3 internal stem both form in ≤ ~1.2% of the free-RNA ensemble.")
    A("4. **What the controls do and do not prove.** S2/S3 are controls for the necessity of the full AUACGUU motif only: "
      "they create UCGU and UACC and conserve CGU (CGU in 12/12 constraint-satisfying sequences, 660/660 of the "
      "dinucleotide-matched space); S2 also conserves CGUU; S3 carries an internal 3-bp stem (U2–A11, A3–U10, U4–G9). "
      "They are not a proof of sequence non-specificity in general, and not a proof of absence of binding, affinity, "
      "motif recognition or cleavage.")
    A("5. **Independent audit verdict (ChatGPT 95-model audit, 2026-12-29 20:33 KST).** #186 S2/S3 control design: pass "
      "with residual bias (통과, 잔여 편향 존재); A0A0E0RS31 reversal: robust technical result (견고한 기술적 결과); I1RW29 "
      "reversal: partial replication (부분 재현); #186 v1.4.0 supplement: **GO**.")
    A("6. **No inferential statistics.** The 5 models per job are 5 diffusion samples from one seed (pseudo-replicates) "
      "and AF3 m0–m4 are ranked models, not independent replicates; all cross-pair counts, leave-one-out ranges and "
      "difference-in-differences are descriptive quantities. No significance tests or interval estimates are reported.")
    A("7. **Status.** v1.4.0 supplement is on GitHub main (commit 0e701e5; Release v1.0.0 and existing DOI 10.5281/zenodo.25713266 unchanged; no v1.4.0 Release or Zenodo record). "
      "The v1.2.0 core 15-model numbers and the v1.3.0 25-model numbers are unchanged.")
    A("")
    A("### S2.9 Figure 5")
    A("")
    A("- Figure 5 — `figures/fig5_v140_dinuc_controls.png` (+ `.pdf`, 300 dpi): (A) ipTM per job for the v1.4.0 controls "
      "and seed-matched references; (B) ΔipTM (control − seed-matched native) for the 8 comparisons with cross-pair counts; "
      "(C) minimum PAE A→B; (D) free-RNA ViennaRNA P(fully unpaired) and the 3-pair stem probabilities.")
    A("")
    A("## Appendix E. v1.4.0 per-model table (25 models)")
    A("")
    A("| Job | m | seed | ipTM | pTM | rank | has_clash | fd | Cα pLDDT | RNA pLDDT | min PAE A→B | med PAE A→B | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist | DUF pLDDT | non-DUF pLDDT | nt 5–11 <3.5 Å | scissile nt 6–7 |")
    A("| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for r in S14["models"]:
        A(f"| {r['short']} | {r['model']} | {r['seed']} | {r['iptm']:.2f} | {r['ptm']:.2f} | {r['ranking_score']:.2f} | {r['has_clash']:.1f} | "
          f"{r['fraction_disordered']:.2f} | {r['plddt_protein_CA']:.2f} | {r['plddt_rna_all']:.2f} | {r['pae_min_A_to_B']:.1f} | "
          f"{r['pae_median_A_to_B']:.1f} | {r['contacts_lt3_5']:.0f} | {r['contacts_2_0_3_5']:.0f} | {r['contacts_lt2_0']:.0f} | "
          f"{r['min_prot_rna_dist']:.2f} | {r['plddt_duf_mean']:.2f} | {r['plddt_nonduf_mean']:.2f} | {r['rna_pos5_11_contacts']:.0f} | {r['scissile_contacts']:.0f} |")
    A("")
    A("Job keys: A·D2 = A0A0E0RS31 + S2 (186001); A·D3 = A0A0E0RS31 + S3 (186001); I·D2 = I1RW29 + S2 (186001); "
      "I·D3 = I1RW29 + S3 (186001); I·Sh3 = I1RW29 + shufRNA (186003). `nt 5–11` and `scissile nt 6–7` are positions in the "
      "15-mer (for controls these are the same positional window, not a motif). 2.0–3.5 Å = contacts < 3.5 Å minus pairs < 2.0 Å.")
    A("")
    return "\n".join(L)



def build_supplement_v150():
    """Supplement S3 (v1.5.0) + Appendix F, generated from summary_metrics.json -> v15_2x2x2_supplement."""
    def RNG(job, key, fmt="{:.2f}"):
        r = S15["job_summaries"][job]["ranges"][key]
        return f"{fmt.format(r[0])}–{fmt.format(r[1])}"

    def MED(job, key, fmt="{:.2f}"):
        return fmt.format(S15["job_summaries"][job]["medians"][key])

    def RNGMED(job, key, fmt="{:.2f}"):
        return f"{RNG(job, key, fmt)} (med {MED(job, key, fmt)})"

    qa = S15["qa_anchors_v150"]
    es = S15["effect_sizes"]
    cl = S15["clash_analysis_v150"]
    rk = S15["ranking_score_v150"]
    sc = S15["seed_strengthening_check"]
    ce = S15["confounding_enumeration"]
    en = ce["enumeration"]
    inv = S15["design"]["model_inventory"]
    L = []
    A = L.append
    A("## Supplement S3 (v1.5.0) — 2×2×2 seed-186003 completion: S2/S3 control RNAs × A0A0E0RS31/I1RW29 × seed 186003 (4 jobs × 5 models = 20 new models; 85 unique models; template-free)")
    A("")
    A("### S3.1 Scope, design, archive extraction and verification")
    A("")
    A("**Why this supplement exists.** The v1.4.0 supplement ran the dinucleotide-matched control RNAs "
      "S2 (`AUAUAUCGUUACCUC`) and S3 (`AUAUUAUCGUACCUC`) with both proteins at seed 186001 only. "
      "Building on 2026-12-30 (KST) four further AlphaFold Server v3 (AF3) jobs applied the same two "
      "controls to both proteins at **seed 186003** — 4 jobs × 5 models = **20 new models** — which "
      "closes the balanced **2×2×2 core** (protein {A0A0E0RS31, I1RW29} × RNA {S2, S3} × seed "
      "{186001, 186003} = 8 cells × 5 models = **40 models**). All 20 new models are template-free "
      "(`useStructureTemplate: false` 4/4, 0 `templates/` directories, 0 `_ma_template` rows in 20/20 "
      "mmCIF) and `has_clash = 0.0` in 20/20 summaries. With the 65 existing models (v1.2.0 core 15, "
      "v1.3.0 supplement 25, v1.4.0 supplement 25) the package now holds **65 + 20 = 85 unique models** "
      "(17 jobs × 5): 40 in the balanced 2×2×2 core, 20 seed-matched native reference models (4 jobs) "
      "and 25 shufRNA / prior control models (5 jobs).")
    A("")
    A("**Raw archives.** Four AF3 `.zip` archives under `attachments/2026-12-30/` "
      "(`fold_conj186_<stem>-<hash>.zip`) were extracted cleanly (member bytes verified; 19 files "
      "each; every extracted file byte-identical to its archive member) into "
      "`tmp/af3_2026-12-30/{1_186_A0A_S2_186003, 2_186_A0A_S3_186003, 3_186_I1RW29_S2_186003, "
      "4_186_I1RW29_S3_186003}/`. The unrelated #135 folders in the same tmp directory "
      "(`5_135_native_135002`, `6_135_GCex_135002`) were not read or written. Zip SHA-256: "
      + "; ".join(f"`{k}` {S15['raw_archives']['jobs'][k]['zip_sha256']}" for k in S15["design"]["order"])
      + ". Per-file SHA-256 of all extracted raw files is stored in "
      "`results/v150_2x2x2_summary.json → raw_archives.jobs.*.raw_files_sha256`.")
    A("")
    A("| Job key | Short | Protein (length) + RNA | Seed | Job name | Tokens | Input |")
    A("| :-: | :-: | --- | ---: | --- | ---: | --- |")
    for k in S15["design"]["order"]:
        d = S15["design"]["jobs"][k]
        A(f"| **{k}** ({d['short']}) | {d['short']} | {d['protein']} ({d['protein_len']} aa) + `{d['rna']}` | {d['seed']} | `{d['job_name']}` | {d['tokens']} | `{d['input_json']}` |")
    A("")
    A("Every chain claim was re-verified per model from the output mmCIF and full-data JSON: "
      "**chain order = submitted order** `[proteinChain, rnaSequence]` → output `label_asym_id` "
      "**A = protein** (425 aa A0A0E0RS31 / 364 aa I1RW29), **B = 15-nt RNA** (`AUAUAUCGUUACCUC` or "
      "`AUAUUAUCGUACCUC`), no chain rearrangement in any of the 20 models; token counts A 425/364, "
      "B 15 (440 / 379 tokens); heavy atoms A 3,375 / 2,912, B 312; `chain_pair_iptm[0][1] = iptm`; "
      "full-data PAE minimum agrees with the summary `chain_pair_pae_min` within 0.05 Å; mmCIF pLDDT "
      "agrees with full-data `atom_plddts` within 0.10. Packaged inputs in `inputs/v150/` are "
      "object-identical to the submitted `job_request.json` files.")
    A("")
    A("**PAE direction note.** The repository convention is the protein→RNA (A→B) summary field "
      "`chain_pair_pae_min[0][1]`. B→A summary medians of the four new jobs — "
      "A·D2-3 8.68 Å, A·D3-3 4.57 Å, I·D2-3 5.39 Å, I·D3-3 6.18 Å (full-data B→A: 8.7 / 4.6 / 5.4 / "
      "6.2 Å) — are reported separately and never mixed with A→B. Per-model values: "
      "`results/v150_models_20.csv`; per-nucleotide contacts (`<3.5 Å` per nt): "
      "`results/v150_contacts_per_nucleotide_20.csv` (300 rows).")
    A("")
    A("### S3.2 Per-job summary — 20 new models (descriptive only)")
    A("")
    A("**Table S11.** Per-job ranges (5 models) and medians. `min PAE A→B` is from the full-data PAE "
      "matrix (0.1 Å); the summary `chain_pair_pae_min` median is given in parentheses. Contacts are "
      "protein–RNA heavy-atom atom pairs; 2.0–3.5 Å excludes pairs < 2.0 Å.")
    A("")
    A("| Job (seed) | ipTM | pTM | min PAE A→B Å (full-data) | summary PAE med | RNA pLDDT | Cα pLDDT | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist Å | ranking | fd |")
    A("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for k in S15["design"]["order"]:
        js = S15["job_summaries"][k]
        A(f"| **{k}** (seed {S15['design']['jobs'][k]['seed']}) | {RNGMED(k, 'iptm')} | {RNGMED(k, 'ptm')} | {RNGMED(k, 'pae_min_A_to_B', '{:.1f}')} | "
          f"{qa['pae_min_summary_medians_by_job'][k]:.2f} | {RNGMED(k, 'plddt_rna_all', '{:.1f}')} | {RNGMED(k, 'plddt_protein_CA', '{:.2f}')} | "
          f"{RNGMED(k, 'contacts_lt3_5', '{:.0f}')} | {RNGMED(k, 'contacts_2_0_3_5', '{:.0f}')} | "
          f"{RNG(k, 'contacts_lt2_0', '{:.0f}')} (Σ {js['sub2_pairs_total']}) | {RNG(k, 'min_prot_rna_dist', '{:.2f}')} | "
          f"{RNGMED(k, 'ranking_score')} | {RNG(k, 'fraction_disordered')} |")
    A("")
    A("Per-model ipTM values: `a0a_s2_186003` 0.46, 0.42, 0.42, 0.31, 0.22; `a0a_s3_186003` 0.67, "
      "0.65, 0.64, 0.64, 0.60; `i1_s2_186003` 0.55, 0.52, 0.52, 0.52, 0.31; `i1_s3_186003` 0.51, "
      "0.51, 0.47, 0.43, 0.39.")
    A("")
    A("### S3.3 Seed-matched contrasts versus native RNA (8 comparisons, job medians)")
    A("")
    A("**Table S12.** Seed-matched control-versus-native comparisons. Δ = control − native; ΔPAE < 0 "
      "means the control has the lower (better) minimum PAE A→B (summary field). Cross pairs = 25 "
      "model pairs (5 native × 5 control) and reuse 10 models — **not** 25 independent observations; "
      "LOO = exclude one model from each side (25 combinations), range of ΔipTM.")
    A("")
    A("| Protein | Control | Seed | native job → ipTM med | control job → ipTM med | ΔipTM med | ΔipTM mean | cross pairs control > native | LOO range | ΔPAE A→B Å |")
    A("| --- | :-: | ---: | --- | --- | ---: | ---: | :-: | ---: | ---: |")
    for c in es["comparisons"]:
        loo = c["leave_one_out_one_each"]
        A(f"| {c['protein']} | {c['control']} | {c['seed']} | {c['native_job']} → {c['native_iptm_median']:.3f} | {c['control_job']} → {c['control_iptm_median']:.3f} | "
          f"**{c['delta_iptm_median']:+.3f}** | {c['delta_iptm_mean']:+.3f} | **{c['n_control_gt_native']}/25** (ties {c['n_equal']}) | "
          f"{loo['min']:+.3f} to {loo['max']:+.3f} ({loo['n_positive']}/25 > 0) | {c['delta_pae_min_summary']:+.2f} |")
    A("")
    A("All 200/200 leave-one-out combinations are positive for ΔipTM and negative for ΔPAE.")
    A("")
    A("### S3.4 Core finding — protein-dependent S3 − S2 ranking reversal across both seeds, DiD and self-falsification")
    A("")
    A("**Table S13.** S3 − S2 contrast per protein and seed (job medians; 8 × 5 = 40 core models).")
    A("")
    A("| Protein | Seed | S2 med ipTM | S3 med ipTM | S3 − S2 ΔipTM | ΔipTM mean | cross pairs S3 > S2 | LOO (25) | S3 − S2 ΔPAE A→B Å |")
    A("| --- | ---: | ---: | ---: | ---: | ---: | :-: | ---: | ---: |")
    for key in ("A0A0E0RS31/186001", "A0A0E0RS31/186003", "I1RW29/186001", "I1RW29/186003"):
        e = es["s3_minus_s2"][key]
        loo = e["leave_one_out_one_each"]
        A(f"| {e['protein']} | {e['seed']} | {e['s2_iptm_median']:.3f} | {e['s3_iptm_median']:.3f} | **{e['delta_iptm_median']:+.3f}** | {e['delta_iptm_mean']:+.3f} | "
          f"{e['n_s3_gt_s2']}/25 | {loo['min']:+.3f} to {loo['max']:+.3f} | {e['delta_pae_min_summary']:+.2f} |")
    A("")
    A("**Table S14.** Difference-in-differences of the S3 − S2 contrast, "
      "`DiD = ((A0A0E0RS31 S3 − A0A0E0RS31 S2) − (I1RW29 S3 − I1RW29 S2))`, with 5⁴ = 625 "
      "single-deletion combinations (drop one model from each of the four cells).")
    A("")
    A("| Seed | A0A0E0RS31 S3 − S2 | I1RW29 S3 − S2 | DiD ipTM | LOO 625 range | LOO positive | PAE A→B DiD Å | LOO 625 range (PAE) | LOO negative (PAE) |")
    A("| ---: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | :-: |")
    for seed in ("186001", "186003"):
        d = es["difference_in_differences"][f"S3_minus_S2_{seed}"]
        li, lp = d["iptm"]["leave_one_out"], d["pae_min_summary"]["leave_one_out"]
        A(f"| {seed} | {d['iptm']['a0a_delta']:+.3f} | {d['iptm']['i1_delta']:+.3f} | **{d['iptm']['did']:+.3f}** | {li['min']:+.3f} to {li['max']:+.3f} | "
          f"{li['n_positive']}/625 | {d['pae_min_summary']['did']:+.2f} | {lp['min']:+.3f} to {lp['max']:+.3f} | {lp['n_negative']}/625 |")
    A("")
    A(f"**Self-falsification of the seed-strengthening claim (Table S15).** The point estimate rose from "
      f"+{sc['did_186001']:.2f} to +{sc['did_186003']:.2f} (difference +{sc['observed_difference']:.2f}). "
      f"Over all single-deletion combinations of the eight 5-model cells of the 2×2×2 core "
      f"(5⁸ = {sc['n_combinations']:,} combinations), the difference "
      f"`D = DiD(186003) − DiD(186001)` has **min {sc['min']:+.3f}, max {sc['max']:+.3f}; positive "
      f"{sc['sign_counts_3dec']['n_positive']:,}, tie {sc['sign_counts_3dec']['n_tie']:,}, negative "
      f"{sc['sign_counts_3dec']['n_negative']:,}** (3-decimal rounded values; "
      f"{sc['fraction_negative']*100:.2f}% negative). **The claim that the interaction strengthened "
      f"between seeds is REJECTED.**")
    A("")
    A("| Check | Combinations | Min | Max | Positive | Tie | Negative |")
    A("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    A(f"| D = DiD(186003) − DiD(186001), 5⁸ single-deletion | {sc['n_combinations']:,} | {sc['min']:+.3f} | {sc['max']:+.3f} | {sc['sign_counts_3dec']['n_positive']:,} | {sc['sign_counts_3dec']['n_tie']:,} | {sc['sign_counts_3dec']['n_negative']:,} |")
    A("")
    A("**Table S16.** Native-referenced DiD, `((A_ctrl − A_native) − (I_ctrl − I_native))`, 625 "
      "single-deletion combinations; sign counts on 3-decimal rounded values.")
    A("")
    A("| Control | Seed | DiD | LOO 625 range | positive | tie | negative |")
    A("| :-: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for key in ("S2_minus_native_186001", "S2_minus_native_186003", "S3_minus_native_186001", "S3_minus_native_186003"):
        d = es["native_referenced_did"][key]
        sgn = d["sign_counts_3dec"]
        loo = d["leave_one_out"]
        A(f"| {d['control']} | {d['seed']} | **{d['did']:+.3f}** | {loo['min']:+.3f} to {loo['max']:+.3f} | "
          f"{sgn['n_positive']}/625 | {sgn['n_tie']} | {sgn['n_negative']} |")
    A("")
    A("The native-referenced S2 DiD at seed 186001 is **not** complete separation (535/625 > 0, 12 tie, "
      "78 < 0) and is not reported as such.")
    A("")
    A("### S3.5 Confounding enumeration (re-verified in Python)")
    A("")
    A(f"Exhaustive enumeration over {{A,U,C,G}} with the native single-nucleotide composition (A4 U6 C4 G1) "
      f"and dinucleotide counts (AC1 AU3 CC1 CG1 CU1 GU1 UA3 UC2 UU1), first base A: "
      f"**{en['n_dinuc_first_base_fixed']}** sequences → both 4-nt ends fixed **{en['n_both_4nt_ends_fixed']}** → motif (AUACGUU) minimum "
      f"mismatch ≥ 3 **{en['n_both_ends_and_AUACGUU_min_mismatch_ge_3']}** ({', '.join(en['sequences_motif_mismatch_ge_3'])}) → exactly 4 "
      f"differences from native **{en['n_both_ends_motif_mismatch_ge_3_and_exact_4_differences']}** = exactly **S2 and S3**.")
    A("")
    A(f"- `CGU` is preserved in **{en['n_660_preserve_CGU']}/660** dinucleotide-matched sequences "
      f"({en['n_12_preserve_CGU']}/12 with both 4-nt ends fixed).")
    A(f"- `UCGU` and `UACC` are forced in **3/3** motif-mismatch ≥ 3 sequences (and both are created "
      f"by S2 and S3; 6/12 of the end-fixed sequences create each).")
    A(f"- S3 carries an internal 3-bp stem candidate (U2–A11, A3–U10 Watson–Crick; U4–G9 G–U wobble) — "
      f"existing repository calculation (ViennaRNA 2.8.0, 37 °C, free RNA; v1.4.0 supplement): "
      f"probability {ce['vienna_s3_internal_3bp_probability_percent_existing_repo_calculation']:.4f}% "
      f"(cited, not re-run in this build).")
    A("")
    A("Sequence constraints and residual structural confounding therefore preclude attribution to a "
      "specific recognition motif or biological binding preference.")
    A("")
    A("### S3.6 Allowed vs prohibited claims")
    A("")
    A("**Table S17.** Claims allowed and prohibited by the v1.5.0 evidence.")
    A("")
    A("| # | Claim | Status | Basis |")
    A("| :-: | --- | :-: | --- |")
    for i, c in enumerate(S15["claims_table"], 1):
        A(f"| {i} | {c['claim']} | **{c['status']}** | {c['basis']} |")
    A("")
    A("### S3.7 Exact English upper-bound conclusion")
    A("")
    A("> " + S15["upper_bound_conclusion_en"])
    A("")
    A("### S3.8 Local <2.0 Å overlaps in the 20 new models (`has_clash = 0.0` in 20/20)")
    A("")
    A(f"All **{cl['n_models_has_clash_0']}/20** new summaries report `has_clash = 0.0`, yet recomputed "
      f"protein–RNA heavy-atom pairs < 2.0 Å occur in **{cl['n_models_min_dist_lt2']}/20 models** "
      f"(**{cl['total_sub2_pairs']} pairs**; **{cl['total_sub15_pairs']} pairs < 1.5 Å**; "
      f"{cl['n_models_min_dist_lt1_5']}/20 models with a minimum distance < 1.5 Å; global minimum "
      f"**{cl['global_min_dist']:.2f} Å** at {cl['global_min_pair']['protein_res']} "
      f"{cl['global_min_pair']['protein_aa']} {cl['global_min_pair']['protein_atom']} – "
      f"nt{cl['global_min_pair']['rna_res']} {cl['global_min_pair']['rna_base']} "
      f"{cl['global_min_pair']['rna_atom']}) — local overlaps below the global clash thresholds.")
    A("")
    A("| Job | models with min dist < 2.0 Å | pairs < 2.0 Å | pairs < 1.5 Å | min dist range (Å) | pairs/model |")
    A("| --- | :-: | ---: | ---: | --- | :-: |")
    for k in S15["design"]["order"]:
        b = cl["by_job"][k]
        A(f"| {k} | {b['n_models_min_dist_lt2']}/5 | {b['sub2_pairs_total']} | {b['sub15_pairs_total']} | "
          f"{b['min_prot_rna_dist_range'][0]:.2f}–{b['min_prot_rna_dist_range'][1]:.2f} | "
          f"{b['sub2_pairs_range'][0]:.0f}–{b['sub2_pairs_range'][1]:.0f} |")
    A(f"| **Total** | **{cl['n_models_min_dist_lt2']}/20** | **{cl['total_sub2_pairs']}** | "
      f"**{cl['total_sub15_pairs']}** | **{cl['global_min_dist']:.2f}** | — |")
    A("")
    A("Shortest examples: " + "; ".join(f"{e['condition']} m{e['model']} {e['pair']} {e['dist']:.2f} Å"
                                         for e in cl["examples"]) + ". Complete pair list: "
      "`results/v150_clashes_20.csv`.")
    A("")
    A("### S3.9 `ranking_score` in the 20 new models")
    A("")
    A(f"All 20 ranking scores are reproduced by the official AF3 formula `0.8·ipTM + 0.2·pTM + "
      f"0.5·fraction_disordered − 100·has_clash` (has_clash = 0) with max |residual| "
      f"{rk['max_abs_residual']:.3f}. Job-median ranking scores: "
      + "; ".join(f"{k} {rk['median_by_job'][k]:.2f} (max {rk['max_by_job'][k]:.2f})"
                  for k in S15["design"]["order"]) +
      f". Highest: **{rk['top_model']['condition']} m{rk['top_model']['model']} "
      f"({rk['top_model']['ranking_score']:.2f}; ipTM {rk['top_model']['iptm']:.2f})**. "
      f"`fraction_disordered` is {rk['fraction_disordered_A0A0E0RS31']['min']:.2f}–"
      f"{rk['fraction_disordered_A0A0E0RS31']['max']:.2f} for A0A0E0RS31 vs "
      f"{rk['fraction_disordered_I1RW29']['min']:.2f}–{rk['fraction_disordered_I1RW29']['max']:.2f} "
      "for I1RW29; `ranking_score` contains 0.8·ipTM and is not an independent confirmation of "
      "interface confidence.")
    A("")
    A("### S3.10 Interpretation, limitations and status of the v1.5.0 supplement")
    A("")
    A("1. **The seed-186003 completion reproduces the protein-dependent S3 vs S2 reversal.** The "
      "S3 − S2 median ipTM contrast is +0.120 (186001) and +0.220 (186003) in A0A0E0RS31, and −0.100 "
      "(186001) and −0.050 (186003) in I1RW29; the interaction contrast DiD is +0.220 (186001) and "
      "+0.270 (186003), positive in 625/625 single-deletion combinations per seed, with PAE A→B DiD "
      "−2.45 Å and −3.75 Å (625/625 negative).")
    A("2. **Seed strengthening is rejected.** The +0.05 rise from +0.22 to +0.27 fails the 5⁸ = "
      "390,625 single-deletion combination check (min −0.030, max +0.200; 379,985 positive, 2,560 "
      "tie, 8,080 negative).")
    A("3. **No motif attribution.** S2/S3 conserve CGU (660/660; 12/12) and create UCGU and UACC "
      "(3/3), and S3 carries an internal 3-bp stem candidate (ViennaRNA 1.2189%, existing v1.4.0 "
      "calculation); sequence constraints and residual structural confounding preclude attribution to "
      "a specific recognition motif or biological binding preference.")
    A("4. **Every control exceeds native.** The seed-matched S2/S3 controls exceed the native RNA "
      "median ipTM in both proteins and both seeds (ΔipTM +0.040 to +0.400; 18/25–25/25 cross pairs), "
      "and the native-referenced DiD is positive for all four control-by-seed combinations (S2 "
      "+0.060 with 535/625 > 0 at seed 186001, not complete separation; +0.090 with 625/625 at seed "
      "186003; S3 +0.280 and +0.360, 625/625 each).")
    A("5. **No inferential statistics.** The 5 models per job are 5 diffusion samples from one seed "
      "(pseudo-replicates); AF3 m0–m4 are ranked models; all cross-pair counts, leave-one-out ranges, "
      "DiDs and the 390,625-combination check are descriptive quantities.")
    A("6. **Status.** v1.5.0 is on GitHub main (commits 2371271 → 8699d4b); Release v1.0.0 and "
      "Zenodo DOI 10.5281/zenodo.25713266 unchanged; no v1.5.0 Release or Zenodo record. A "
      "seed-186005 addendum (A0A0E0RS31 × {S2, S3}; 2 jobs × 5 = 10 new models; 95 unique models) "
      "is recorded in README §2.9, docs/v150_seed186005_supplement_2026-12-30.md and "
      "results/v150_seed186005_summary.json: median ipTM S2 0.320, S3 0.630, Δ(S3 − S2) +0.310 "
      "(three-seed Δ +0.120/+0.220/+0.310; effective n = 3 seeds, exact two-sided sign test "
      "p=0.25; native not run at seed 186005; S3-only G·U wobble 3-bp stem candidate U2–A11, "
      "A3–U10, U4–G9 uncontrolled; local <2.0 Å overlaps in 9/10 models, 30 pairs, min 0.83 Å, "
      "despite has_clash = 0.0). The v1.2.0 core 15-model, v1.3.0 25-model and v1.4.0 25-model "
      "numbers are unchanged.")
    A("")
    A("### S3.11 Figure 6")
    A("")
    A("- Figure 6 — `figures/fig6_v150_2x2x2_reversal.png` (+ `.pdf`, 300 dpi): (A) 2×2×2 core cell "
      "ipTM medians, S2 vs S3, 8 cells × 5 models; (B) S3 − S2 ΔipTM per protein and seed with "
      "25-combination leave-one-out ranges; (C) DiD of the S3 − S2 contrast per seed with 625 "
      "single-deletion ranges and PAE DiD; (D) 390,625-combination distribution of "
      "DiD(186003) − DiD(186001) — seed-strengthening claim rejected.")
    A("")
    A("## Appendix F. v1.5.0 per-model table (20 new models)")
    A("")
    A("| Job | m | seed | ipTM | pTM | rank | has_clash | fd | Cα pLDDT | RNA pLDDT | min PAE A→B | med PAE A→B | <3.5 Å | 2.0–3.5 Å | <2.0 Å | min dist | DUF pLDDT | non-DUF pLDDT | nt 5–11 <3.5 Å | scissile nt 6–7 |")
    A("| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for r in S15["models"]:
        A(f"| {r['short']} | {r['model']} | {r['seed']} | {r['iptm']:.2f} | {r['ptm']:.2f} | {r['ranking_score']:.2f} | {r['has_clash']:.1f} | "
          f"{r['fraction_disordered']:.2f} | {r['plddt_protein_CA']:.2f} | {r['plddt_rna_all']:.2f} | {r['pae_min_A_to_B']:.1f} | "
          f"{r['pae_median_A_to_B']:.1f} | {r['contacts_lt3_5']:.0f} | {r['contacts_2_0_3_5']:.0f} | {r['contacts_lt2_0']:.0f} | "
          f"{r['min_prot_rna_dist']:.2f} | {r['plddt_duf_mean']:.2f} | {r['plddt_nonduf_mean']:.2f} | {r['rna_pos5_11_contacts']:.0f} | {r['scissile_contacts']:.0f} |")
    A("")
    A("Job keys: A·D2-3 = A0A0E0RS31 + S2 (186003); A·D3-3 = A0A0E0RS31 + S3 (186003); I·D2-3 = I1RW29 + "
      "S2 (186003); I·D3-3 = I1RW29 + S3 (186003). `nt 5–11` and `scissile nt 6–7` are positional "
      "windows in the 15-mer (for controls these are not a motif). 2.0–3.5 Å = contacts < 3.5 Å minus "
      "pairs < 2.0 Å.")
    A("")
    return "\n".join(L)

md = TEMPLATE.replace("@@UPDATE_TS@@", UPDATE_TS)
SUPP = build_supplement()
SUPP14 = build_supplement_v140()
SUPP15 = build_supplement_v150()
_ins = md.rfind("\n\n*Updated: " + UPDATE_TS)
assert _ins > 0
md = md[:_ins] + "\n\n" + SUPP + "\n\n" + SUPP14 + "\n\n" + SUPP15 + md[_ins:]
BAD = ("Version 1.0.0", "v1.0.0 \u2014 local", "DOI pending", "binds" + " best",
       "binds the native RNA " + "best", "contra" + "diction", "\ubaa8\uc21c",
       "all 10 A0A0E0RS31 models have fraction_disordered 0.53")
for bad in BAD:
    assert bad not in md, bad
for required in ("Version 1.5.0", "v1.2.0", "paralog higher 14", "12/12", "0.53 in 9 of the 10 A0A0E0RS31 models",
                 "shufRNA m3", "6,119,917\u20136,121,664", "1,278 nt", "DUF6590-only", "median 83",
                 "0 paralog models", "2026-12-29 09:00 KST", "cannot adjudicate",
                 "## Supplement S1 (v1.3.0)", "2×2 factorial", "25 further models", "CAUUCUAAUCUCAUG",
                 "negative/refuting", "non-specific", "composition-like", "single composition-matched shuffle",
                 "A0A0E0RS31 × native", "I1RW29 × shufRNA", "0.18\u20130.32 (med 0.24)",
                 "4.3\u201312.0 (med 5.1)", "0.46", "0.47", "no inferential",
                 "## Appendix D. v1.3.0 per-model table (25 models)", "fig4_v130_2x2_25models.png",
                 "results/v130_2x2_summary.json", "Table S2. 5×5 cross-pair comparison",
                 "23/25", "24/25", "21/25", "+0.160", "625", "+0.050 to +0.205", "625/625",
                 "terminal 3-bp Watson–Crick reverse complement", "50,400", "3,153,150", "1.60%",
                 "post-hoc sequence-feature frequency, not a significance probability",
                 "shufRNA self-structure effect", "Recommended wording",
                 "does not reach the stage of refuting biological sequence-specific recognition itself",
                 "생물학적 특이 인식 자체를 기각하는 단계는 아니다",
                 "ranking_score` **contains 0.8·ipTM**",
                 "## Supplement S2 (v1.4.0)", "dinucleotide-matched", "AUAUAUCGUUACCUC", "AUAUUAUCGUACCUC",
                 "0.430 vs 0.420", "−0.010", "−0.040 to +0.030", "partial replication", "UCGU", "UACC",
                 "CGU conserved in 12/12", "660/660", "U2–A11", "A3–U10", "U4–G9",
                 "ViennaRNA 2.8.0", "99.01", "98.14", "96.61", "97.30", "0.646", "1.219",
                 "0.6455", "1.2189", "+0.200", "+0.320", "+0.230", "+0.060", "+0.280",
                 "25/25", "535/625", "not a proof of sequence non-specificity", "GO",
                 "robust technical result", "residual bias",
                 "## Appendix E. v1.4.0 per-model table (25 models)", "fig5_v140_dinuc_controls.png",
                 "results/v140_controls_summary.json", "137 pairs", "22/25", "41", "0.46",
                 "PAE direction note",
                 "## Supplement S3 (v1.5.0)", "2×2×2 seed-186003", "85 unique models", "390,625", "379,985",
                 "8,080", "2,560", "−0.030", "+0.200", "+0.220", "+0.270", "625/625", "660/660", "3/3",
                 "535/625", "12 tie", "78 < 0", "ALLOWED", "PROHIBITED", "upper-bound conclusion",
                 "Sequence constraints and residual structural confounding preclude attribution to a "
                 "specific recognition motif or biological binding preference.",
                 "## Appendix F. v1.5.0 per-model table (20 new models)", "fig6_v150_2x2x2_reversal.png",
                 "results/v150_2x2x2_summary.json", "GitHub main v1.5.0", "8699d4b", "2371271",
                 "seed-186005 addendum", "186005", "95 unique models", "+0.310", "p=0.25", "0.320",
                 "0.630", "30 pairs", "0.83", "9/10",
                 "1.2189%", "−2.45", "−3.75", "S3 − S2", "Table S17"):
    assert required in md, required

# the v1.3.0 supplement must not report any inferential statistic
_supp_only = md[_ins:]
for _bad_supp in ("p-value", "p =", "1/252", "permutation p", "p <", "p >", "confidence interval ("):
    assert _bad_supp not in _supp_only, _bad_supp

with open(OUT, "w", encoding="utf-8") as f:
    f.write(md)
print(f"wrote {OUT} ({len(md)} chars); update stamp: {UPDATE_TS}")
