# CHANGELOG — #186 independent computational audit (`conj186-auacguu-rna-audit`)

**업데이트: 2026-12-29 13:30 KST** · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561

All versions after v1.0.0 are **local-only commits (NOT pushed)**; GitHub main remains v1.1.0 and the
published record (Release v1.0.0, Zenodo record 25713266, Version DOI 10.5281/zenodo.25713266, Concept DOI
10.5281/zenodo.25713265) is unchanged.

## v1.3.0 — local supplement (2026-12-29 13:30 KST) — AF3 2×2 factorial follow-up, 5 jobs × 5 models = 25 models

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

## v1.2.0 — local mathematical/statistical correction (2026-12-28 22:45 KST)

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
