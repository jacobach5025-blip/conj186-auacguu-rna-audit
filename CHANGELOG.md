# CHANGELOG — #186 independent computational audit (`conj186-auacguu-rna-audit`)

**업데이트: 2026-12-30 20:20 KST** · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561

All versions after v1.0.0 were built locally and then fast-forwarded to GitHub main: v1.2.0 (2011dc47),
v1.3.0 (e99a281), v1.4.0 (0e701e5) and v1.4.1 (727f4879). GitHub main is now **v1.5.0 supplement**
(2371271 2×2×2 seed 186003 + this seed 186005 addendum); the published record (Release v1.0.0,
Zenodo record 25713266, Version DOI 10.5281/zenodo.25713266, Concept DOI 10.5281/zenodo.25713265) is
unchanged; no v1.5.0 Release or Zenodo record.

## v1.5.0 supplement addendum (2026-12-30 19:56 KST) — A0A0E0RS31 seed 186005: S2/S3 controls, 2 jobs × 5 models = 10 new models (95 unique models); GitHub main

- **Status:** GitHub main (fast-forward 727f4879 → 2371271 → this addendum); Release v1.0.0 and Zenodo DOI
  10.5281/zenodo.25713266 unchanged; no new Release, tag or Zenodo record.
- Independent replication seed **186005** for the dinucleotide-matched control RNAs S2 `AUAUAUCGUUACCUC` and
  S3 `AUAUUAUCGUACCUC` on A0A0E0RS31 only: `a0a_s2_186005`, `a0a_s3_186005` (2 jobs × 5 models = 10 new
  models; 85 + 10 = **95 unique models**, 19 jobs × 5). Native reference and I1RW29 were not run at seed
  186005. Raw zips `attachments/2026-12-30/fold_conj186_a0a0e0rs31_{s2,s3}_seed186005-*.zip` verified member
  by member (19 files each; zip SHA-256 S2 `bf8a5d3c…c037a`, S3 `873779d2…f2875`) → `tmp/af3_2026-12-30_eve/`;
  inputs `inputs/v150_186005/`; all template-free, `has_clash = 0.0` 10/10 (5/5 each), `_ma_template` 0 rows.
- **Seed 186005 medians:** S2 ipTM **0.320** (range 0.270–0.470; PAE A→B full-data 8.20 Å; summary 8.17 Å;
  ranking 0.61) · S3 ipTM **0.630** (range 0.560–0.740; PAE 3.80 Å; summary 3.79 Å; ranking 0.87);
  Δ(S3 − S2) **+0.310**.
- **3-seed integrated table (A0A0E0RS31, median ipTM):** 186001 native 0.230 / S2 0.430 / S3 0.550 →
  Δ +0.120; 186003 native 0.240 / S2 0.420 / S3 0.640 → Δ +0.220; 186005 (native not run) S2 0.320 /
  S3 0.630 → Δ +0.310. Existing seeds re-read from the repository CSVs and asserted. I1RW29 shows the
  opposite sign (−0.100 at 186001, −0.050 at 186003).
- **Approved one-line conclusion:** "A0A0E0RS31에서 단일염기·이염기 조성과 양측 말단을 보존한 두 RNA 대조군 간
  AF3 중앙 ipTM 차이(S3 > S2, Δ=+0.120~+0.310)가 세 시드에서 일관되게 재현되었으나, 이러한 차이의 구조적 원인과
  생물학적 서열 특이성은 확립되지 않았다."
- **Limitations / non-claims:** pseudo-replication (effective n = 3 seeds; exact two-sided sign test for
  3/3 positive p = 0.25); the wider gap at 186005 is driven by the S2 drop (0.420 → 0.320 vs S3 0.640 →
  0.630); ipTM 0.6–0.8 is the gray zone; `ranking_score` contains 0.8·ipTM (not independent); the S3-only
  G·U wobble 3-bp stem candidate (U2–A11, A3–U10, U4–G9; 4-nt loop; programmatically verified: S2 none,
  S3 one) remains uncontrolled; no claims about binding affinity, new motif discovery, DUF6590 catalytic
  activity, or refuting the original #186 hypothesis. Local <2.0 Å overlaps in 9/10 models (30 pairs;
  5 pairs <1.5 Å; min 0.83 Å) despite `has_clash = 0.0`.
- New files: `results/v150_seed186005_summary.json`, `results/v150_seed186005_models_10.csv`,
  `results/v150_seed186005_clashes_10.csv`, `results/v150_seed186005_clashes_summary_10.csv`,
  `results/v150_seed186005_contacts_per_nucleotide_10.csv`, `inputs/v150_186005/` (2 JSON + metadata),
  `docs/v150_seed186005_supplement_2026-12-30.md`, `scripts/14_analyze_v150_seed186005.py`; README §2.9;
  sha256 manifest regenerated.

## v1.5.0 — supplement (2026-12-30 01:30 KST build, 2371271; fast-forwarded to GitHub main with the seed 186005 addendum) — 2×2×2 seed-186003 completion: S2/S3 control RNAs × A0A0E0RS31/I1RW29 × seed 186003, 4 jobs × 5 models = 20 new models (85 unique models)

- **Status:** built on 2026-12-30 01:30 KST (git commit 2371271) and fast-forwarded to GitHub main
  together with the seed 186005 addendum (2026-12-30 19:56 KST; 8699d4b); Release v1.0.0 and Zenodo DOI
  10.5281/zenodo.25713266 unchanged; no v1.5.0 Release or Zenodo record; no external comment, issue or tag.
- Four further AF3 jobs run for 2026-12-30 (KST), raw archives `attachments/2026-12-30/fold_conj186_*.zip` extracted
  cleanly (19 files each, byte-identical to archive members; unrelated #135 folders/archives untouched) into
  `tmp/af3_2026-12-30/` (`1_186_A0A_S2_186003`, `2_186_A0A_S3_186003`, `3_186_I1RW29_S2_186003`,
  `4_186_I1RW29_S3_186003`); packaged inputs in `inputs/v150/`: `a0a_s2_186003`, `a0a_s3_186003`,
  `i1_s2_186003`, `i1_s3_186003` (all template-free, `has_clash = 0.0` 20/20, 0 `_ma_template` rows; chain order
  A = protein 425/364 aa, B = 15-nt RNA; seed 186003 4/4).
- **Balanced 2×2×2 core closed:** protein {A0A0E0RS31, I1RW29} × RNA {S2, S3} × seed {186001, 186003} =
  8 cells × 5 models = 40 models. Total unique models: 65 existing + 20 new = **85** (17 jobs × 5).
- **Key results (descriptive only, no inferential statistics):** median ipTM a0a_s2 0.42, a0a_s3 0.64, i1_s2 0.52,
  i1_s3 0.47; median ipTM contrasts vs seed-matched native: A0A·S2 186001 +0.200 (23/25), 186003 +0.180 (20/25);
  A0A·S3 +0.320 (25/25), +0.400 (25/25); I1·S2 +0.140 (22/25), +0.090 (20/25); I1·S3 +0.040 (22/25), +0.040
  (18/25). ΔPAE A→B (summary): −8.32 / −10.36 / −2.04 / −1.63 Å (186001) and −7.07 / −10.24 / −1.98 / −1.40 Å
  (186003). All 200/200 leave-one-out combinations positive for ΔipTM and negative for ΔPAE.
- **Core finding — protein-dependent S3 − S2 ranking reversal across both seeds:** S3 − S2 = +0.120 (186001) and
  +0.220 (186003) in A0A0E0RS31, −0.100 and −0.050 in I1RW29. DiD of the S3 − S2 contrast: seed 186001 **+0.220**
  (625 LOO +0.150 to +0.280, 625/625 > 0; PAE DiD −2.45 Å, 625/625 < 0); seed 186003 **+0.270** (625 LOO +0.250 to
  +0.350, 625/625 > 0; PAE DiD −3.75 Å, 625/625 < 0).
- **Self-falsification of seed strengthening:** the +0.05 point-estimate rise (0.27 − 0.22) fails the 5⁸ = 390,625
  single-deletion combination check — min −0.030, max +0.200; positive 379,985, tie 2,560, negative 8,080
  (3-decimal rounded values) → claim REJECTED.
- **Native-referenced DiD:** S2 186001 +0.060 (535/625 > 0, 12 tie, 78 < 0 — not complete separation), 186003
  +0.090 (625/625); S3 186001 +0.280 (625/625), 186003 +0.360 (625/625).
- **Confounding enumeration re-verified:** 660 → 12 → 3 → 2 = exactly S2 and S3; CGU conserved 660/660 (12/12);
  UCGU + UACC forced in 3/3 motif-mismatch ≥ 3 sequences; S3 internal 3-bp stem candidate (U2–A11, A3–U10,
  U4–G9 wobble; existing ViennaRNA probability **1.2189%**, cited, not re-run). Allowed vs prohibited claims table
  and the exact English upper-bound conclusion included.
- **Local <2.0 Å overlaps:** `has_clash = 0.0` 20/20, yet 18/20 models have **120 pairs** (38 pairs <1.5 Å;
  min 0.61 Å, a0a_s2_186003 m4 279 SER OG – nt11 A C2); ranking_score formula reproduced (max |residual| 0.007).
- **New files:** `scripts/12_analyze_v150_2x2x2.py` (clean archive extraction, overlap check, 2×2×2 + 625-LOO +
  390,625-combination stats, confounding enumeration), `scripts/13_make_fig6_v150_2x2x2_reversal.py`,
  `figures/fig6_v150_2x2x2_reversal.{png,pdf}`, `results/v150_2x2x2_summary.json`, `results/v150_models_20.csv`,
  `results/v150_clashes_20.csv`, `results/v150_clashes_summary_20.csv`, `results/v150_contacts_per_nucleotide_20.csv`,
  `inputs/v150/` (4 JSON + metadata), `docs/v150_2x2x2_supplement_2026-12-30.md`; MANUSCRIPT.md + Supplement S3 +
  Appendix F; MANUSCRIPT_KO.pdf (stamp on every page); README status table aligned to GitHub main
  (v1.5.0 on GitHub main; Release v1.0.0 / Zenodo DOI unchanged); manifest regenerated.
  v1.2.0 / v1.3.0 / v1.4.0 numbers unchanged. The version-status alignment pass (MANUSCRIPT.md, PDF,
  NOTICE, CITATION, LICENSE, docs, scripts, results metadata, manifest) is recorded in the commit that
  followed 8699d4b.

## v1.4.0 — supplement (2026-12-29 21:47 KST) — dinucleotide-matched S2/S3 control RNAs and the I1RW29 × shufRNA seed-186003 replicate, 5 jobs × 5 models = 25 models

- Reflects the 95-model independent statistical audit (ChatGPT, 2026-12-29 20:33 KST): correction ①
  (I1RW29 native seed 186003 = 0.430) and the dinucleotide-matched control RNAs S2 `AUAUAUCGUUACCUC`
  and S3 `AUAUUAUCGUACCUC`. Five further AF3 jobs (25 models, all template-free, `has_clash = 0.0`
  25/25), raw output root `tmp/af3_today_pm/186_*`, inputs packaged in `inputs/v140/`:
  `a0a_s2_186001`, `a0a_s3_186001`, `i1_s2_186001`, `i1_s3_186001`, `i1_shuf_186003`.
- New scripts: `10_analyze_v140_controls.py` (writes `results/v140_controls_summary.json`,
  `v140_models_25.csv`, `v140_clashes_25.csv`, `v140_clashes_summary_25.csv`,
  `v140_contacts_per_nucleotide_25.csv`; merges `v14_dinuc_controls_supplement` into
  `results/summary_metrics.json`), `11_make_fig5_v140_dinuc_controls.py` (Figure 5, 300 dpi PNG + PDF).
- Key results (descriptive only, no inferential statistics): median ipTM a0a_s2 0.43, a0a_s3 0.55,
  i1_s2 0.54, i1_s3 0.44, i1_shuf_186003 0.42. Seed-matched ΔipTM (job medians): A0A0E0RS31 shufRNA
  186001 +0.230 (23/25), 186003 +0.220 (24/25), S2 +0.200 (23/25), S3 +0.320 (25/25; LOO +0.305 to
  +0.360); I1RW29 shufRNA 186001 +0.070 (21/25), shufRNA 186003 **−0.010** (14/25; native 0.430 vs
  shufRNA 0.420, mean +0.004, LOO −0.040 to +0.030) — effectively a tie (partial replication), S2
  +0.140 (22/25), S3 +0.040 (22/25). DiD +0.160 / +0.230 / +0.060 (535/625) / +0.280.
- Sequence verification: S2/S3 match native in single-nucleotide composition and dinucleotide counts,
  preserve both 4-nt ends, remove AUACGUU (min 3 mismatches), differ at 4 positions, no terminal 3-bp
  reverse complement; exhaustive enumeration 660 → 12 → 3 → 2 = exactly S2 and S3. Hidden bias: both
  create UCGU and UACC and conserve CGU (12/12 of the constraint space; 660/660 dinucleotide space);
  S2 conserves CGUU; S3 has an internal 3-bp stem candidate (U2–A11, A3–U10, U4–G9 wobble) — controls
  for the necessity of the full AUACGUU motif only.
- Free-RNA secondary structure (ViennaRNA 2.8.0, 37 °C, local): MFE 0.00 kcal/mol for all four RNAs;
  P(fully unpaired) native 99.01%, shuf 98.14%, S2 96.61%, S3 97.30%; 3-pair stem probabilities
  shuf terminal 0.6455% and S3 internal 1.2189% (external audit 0.646% / 1.219%).
- Local <2.0 Å overlaps: 22/25 models, 137 pairs, 41 pairs <1.5 Å, min 0.46 Å despite has_clash = 0.0.
  ranking_score residual ≤0.01 (top a0a_s3 m0 0.89); ranking_score contains 0.8·ipTM.
- Independent audit verdict recorded: S2/S3 design pass with residual bias; A0A0E0RS31 reversal robust;
  I1RW29 partial replication; v1.4.0 supplement GO.
- Updated `MANUSCRIPT.md` (Supplement S2 + Appendix E), `MANUSCRIPT_KO.pdf` (25 pages, Korean Supplement S2
  + Appendix E + Figure 5; stamp on every page), `README.md`, `NOTICE.md`, `CITATION.cff`, `LICENSE`,
  `LICENSE-DATA`, `docs/v140_controls_supplement_2026-12-29.md`, `inputs/`, `scripts/README.md`,
  `scripts/07_verify_package.py`, `results/sha256_manifest.txt`. v1.2.0 core and v1.3.0 numbers unchanged.

## v1.3.0 — supplement (2026-12-29 13:30 KST) — AF3 2×2 factorial follow-up, 5 jobs × 5 models = 25 models

- Added the 2026-12-29 AF3 2×2 factorial follow-up (2 proteins × 2 RNAs; 5 jobs × 5 models = 25 models,
  all template-free, `has_clash = 0.0` in 25/25): `a0a_native_186003`, `a0a_shuf_186001`, `a0a_shuf_186003`,
  `i1_native_186001`, `i1_shuf_186001`; completes the fourth cell (I1RW29 + shufRNA) and cross-seed
  replicates; inputs packaged in `inputs/v130/`; raw output root `tmp/af3_today/186_*` (not redistributed).
- New scripts: `08_analyze_v130_2x2.py` (recomputes every metric from raw mmCIF/full-data/summary JSON;
  writes `results/v130_2x2_summary.json`, `v130_models_25.csv`, `v130_clashes_25.csv`,
  `v130_clashes_summary_25.csv`, `v130_contacts_per_nucleotide_25.csv` and merges `v13_2x2_supplement` into
  `results/summary_metrics.json`), `09_make_fig4_v130_2x2.py` (Figure 4, 300 dpi PNG + PDF).
- Key descriptive results: median ipTM shufRNA > native for both proteins (A0A0E0RS31 0.46 vs 0.24; I1RW29
  0.47 vs 0.40); 5×5 cross-pair counts 23/25, 24/25, 21/25 shufRNA > native; seed 186001 Difference-in-
  Differences +0.160 (leave-one-out 625 combinations, +0.050 to +0.205, 625/625 positive).
- Honest caveats: single shufRNA sequence `CAUUCUAAUCUCAUG` has a terminal 3-bp Watson–Crick reverse
  complement (C1–G15, A2–U14, U3–A13; 50,400 / 3,153,150 = 1.60% of same-composition sequences; post-hoc
  feature frequency, not a significance probability) permitting a 3-bp terminal stem (shufRNA self-structure
  effect); 23/25 new models have local <2.0 Å overlaps (154 pairs; 49 <1.5 Å; min 0.30 Å) despite
  `has_clash = 0.0`; `ranking_score` contains 0.8·ipTM (not an independent confirmation); no inferential
  statistics (pseudo-replicates); unbalanced 2×2 seed allocation; 15-nt RNA; AF3 is not binding/affinity.
- Recommended wording: "시험한 단백질 및 RNA 조건에서 AUACGUU 모티프에 대한 선택적 인식을 지지하는 AF3 계면
  신뢰도 우위는 관찰되지 않았으며, 조성 보존 셔플에서 오히려 높은 신뢰도가 반복 관찰되었다. 생물학적 특이
  인식 자체를 기각하는 단계는 아니다."
- Updated `MANUSCRIPT.md` (Supplement S1 + Appendix D), `MANUSCRIPT_KO.pdf` (19 pages, Korean Supplement S1 +
  Appendix D + Figure 4; stamp on every page), `README.md`, `NOTICE.md`, `CITATION.cff`, `LICENSE`,
  `LICENSE-DATA`, `docs/v130_2x2_supplement_2026-12-29.md`, `inputs/`, `scripts/README.md`,
  `scripts/07_verify_package.py`, `results/sha256_manifest.txt`. v1.2.0 core 15-model numbers unchanged.

## v1.2.0 — mathematical/statistical correction (2026-12-28 22:45 KST)

- fig2/fig3 regenerated with neutral interface-prediction-confidence and global-clash-threshold wording;
  `MANUSCRIPT_KO.pdf` rebuilt (14 pages).
- Original-conjecture limits separated from audit scope (a–e); 17/29 directional breakdown (paralog higher
  14, native higher 2, nondirectional 1); 12/12 shuf-vs-paralog subset; `fraction_disordered` 0.53 ×9 +
  0.54 ×1 (shufRNA m3); ranking top/median/mean side by side; CEF74056.1 corrected to 9 CDS exons, 1,278 nt,
  6,119,917–6,121,664; DUF6590-only overlap-removed contact sensitivity; code/package fixes; cross-seed
  follow-up noted pending.

## v1.1.0 — major revision (2026-12-28 20:45 KST; GitHub main)

- Abstract inconsistency removed (interface prediction confidence only; binding/affinity claim withdrawn),
  `has_clash = 0.0` re-framed as local overlaps below global clash thresholds, 2.0–3.5 Å contacts added,
  single-seed n=1 limitation stated first, 5/5·25/25·17/29 demoted to exploratory descriptive, ranking_score
  discordance with interface metrics clarified.

## v1.0.0 — published record (2026-12-28)

- GitHub Release v1.0.0 (id 500668240), Zenodo record 25713266 (Version DOI 10.5281/zenodo.25713266;
  Concept DOI 10.5281/zenodo.25713265). 3 AF3 conditions × 5 models = 15 models (template-free), Phase 1
  sequence/coordinate re-derivation, Figures 1–3, Appendices A–C.
