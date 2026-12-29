# #186 — v1.4.0 supplement note: dinucleotide-matched S2/S3 control RNAs and the I1RW29 × shufRNA seed-186003 replicate (2026-12-29 evening)

**업데이트: 2026-12-29 21:30 KST** · Version 1.4.0 (local supplement; not pushed — GitHub main v1.3.0 (e99a281); published record v1.0.0: Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561

This note records the five AlphaFold Server v3 (AF3) jobs executed on the evening of 2026-12-29
(KST) that form the v1.4.0 supplement to the #186 audit. It complements (does not replace) the
v1.2.0 core 15-model results and the v1.3.0 25-model supplement; all earlier numbers are unchanged.
The design follows the 95-model independent statistical audit (ChatGPT, 2026-12-29 20:33 KST):
correction ① (I1RW29 native seed 186003 = 0.430) and the dinucleotide-matched S2/S3 control RNAs.

## 1. What was run

| Job key | Short | Protein + RNA | Seed | Input (`inputs/v140/`) | Raw AF3 output (`tmp/af3_today_pm/`) | Models |
| :-: | :-: | --- | ---: | --- | --- | ---: |
| `a0a_s2_186001` | A·D2 | A0A0E0RS31 (425 aa) + S2 `AUAUAUCGUUACCUC` | 186001 | `CONJ186_A0A0E0RS31_S2_seed186001.json` | `186_A0A_S2_186001/` | 5 |
| `a0a_s3_186001` | A·D3 | A0A0E0RS31 + S3 `AUAUUAUCGUACCUC` | 186001 | `CONJ186_A0A0E0RS31_S3_seed186001.json` | `186_A0A_S3_186001/` | 5 |
| `i1_s2_186001` | I·D2 | I1RW29 (364 aa) + S2 `AUAUAUCGUUACCUC` | 186001 | `CONJ186_I1RW29_S2_seed186001.json` | `186_I1RW29_S2_186001/` | 5 |
| `i1_s3_186001` | I·D3 | I1RW29 + S3 `AUAUUAUCGUACCUC` | 186001 | `CONJ186_I1RW29_S3_seed186001.json` | `186_I1RW29_S3_186001/` | 5 |
| `i1_shuf_186003` | I·Sh3 | I1RW29 + shufRNA `CAUUCUAAUCUCAUG` | 186003 | `CONJ186_I1RW29_shufRNA_seed186003.json` | `186_I1RW29_shuf_186003/` | 5 |

Total: 5 jobs × 5 models = **25 models**, all template-free (`useStructureTemplate: false` 5/5,
0 `templates/` directories, 0 `_ma_template` rows in 25/25 mmCIF), all `has_clash = 0.0` (25/25).
With the v1.2.0 core (3 jobs) and the v1.3.0 supplement (5 jobs) the package holds **13 jobs × 5
models = 65 models**.

## 2. Verification

- Packaged JSONs (`inputs/v140/`) are object-identical to the submitted `job_request.json` files.
- Chain identity asserted per model from the mmCIF/full-data JSON: A = protein (425 / 364 aa), B = 15-nt
  RNA (`AUAUAUCGUUACCUC`, `AUAUUAUCGUACCUC` or `CAUUCUAAUCUCAUG`); tokens 440 / 379; heavy atoms
  A 3,375 / 2,912, B 312; `chain_pair_iptm[0][1] = iptm`; full-data PAE minimum agrees with the summary
  `chain_pair_pae_min` within 0.05 Å; mmCIF pLDDT vs full-data `atom_plddts` ≤ 0.10.
- All 25 ranking scores are reproduced by the official formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered −
  100·has_clash` (max |residual| 0.007). `ranking_score` contains 0.8·ipTM, so it is not an independent
  confirmation of interface confidence.
- Re-derived by `scripts/10_analyze_v140_controls.py` from the raw AF3 output; results in
  `results/summary_metrics.json → v14_dinuc_controls_supplement` and `results/v140_controls_summary.json`
  (+ `results/v140_models_25.csv`, `v140_clashes_25.csv`, `v140_clashes_summary_25.csv`,
  `v140_contacts_per_nucleotide_25.csv`).

## 3. Sequence verification of the S2/S3 controls (and hidden bias)

- S2 `AUAUAUCGUUACCUC` and S3 `AUAUUAUCGUACCUC`: 15 nt; single-nucleotide composition A4 U6 C4 G1 identical
  to native; **dinucleotide counts identical** (AC1 AU3 CC1 CG1 CU1 GU1 UA3 UC2 UU1); both 4-nt ends
  (AUAU / CCUC) preserved; AUACGUU removed (minimum 3 mismatches to the motif in any 7-nt window); exactly
  4 positions different from native (S2: nt 7, 8, 9, 11; S3: nt 5, 6, 7, 11); no terminal 3-bp Watson–Crick
  reverse complement.
- Exhaustive enumeration (same dinucleotide counts, first base A): **660** sequences → both 4-nt ends
  fixed **12** → motif min mismatch ≥ 3 **3** → exactly 4 differences from native **2** = exactly **S2 and S3**.
- **Hidden bias disclosed:** both S2 and S3 **create `UCGU` and `UACC`** and **conserve `CGU`** (S2 also
  conserves `CGUU`); all **12/12** constraint-satisfying sequences (and 660/660 of the dinucleotide-matched
  space) conserve `CGU`. S3 carries an **internal 3-bp stem candidate** (U2–A11, A3–U10 Watson–Crick; U4–G9
  G–U wobble; 4-nt loop nt 5–8). S2/S3 are therefore controls for the necessity of the **full 7-nt AUACGUU
  motif** only — not a proof of sequence non-specificity in general.

## 4. Headline numbers (descriptive only; no inferential statistics)

| Protein | Control | Seed | native med ipTM | control med ipTM | ΔipTM | cross pairs control > native | LOO (one each, 25) | ΔPAE A→B Å |
| --- | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: |
| A0A0E0RS31 | shufRNA | 186001 | 0.230 | 0.460 | +0.230 | 23/25 | +0.195 to +0.250 | −6.33 |
| A0A0E0RS31 | shufRNA | 186003 | 0.240 | 0.460 | +0.220 | 24/25 | +0.160 to +0.265 | −5.03 |
| A0A0E0RS31 | S2 | 186001 | 0.230 | 0.430 | +0.200 | 23/25 | +0.175 to +0.215 | −8.32 |
| A0A0E0RS31 | S3 | 186001 | 0.230 | 0.550 | **+0.320** | **25/25** | +0.305 to +0.360 | −10.36 |
| I1RW29 | shufRNA | 186001 | 0.400 | 0.470 | +0.070 | 21/25 | +0.045 to +0.145 | −2.62 |
| I1RW29 | shufRNA | 186003 | 0.430 | 0.420 | **−0.010** | 14/25 (ties 0) | −0.040 to +0.030 | −1.02 |
| I1RW29 | S2 | 186001 | 0.400 | 0.540 | +0.140 | 22/25 (ties 2) | +0.105 to +0.195 | −2.04 |
| I1RW29 | S3 | 186001 | 0.400 | 0.440 | +0.040 | 22/25 (ties 2) | +0.040 to +0.105 | −1.63 |

- **Correction ①:** the existing raw data of `CONJ186_I1RW29_nativeRNA` (seed 186003; v1.2.0 core
  `paralog` condition) give ipTM 0.48, 0.46, 0.43, 0.37, 0.36 → **median 0.430** (mean 0.420). The new
  I1RW29 × shufRNA seed 186003 gives 0.49, 0.44, 0.42, 0.39, 0.38 → **median 0.420** (mean 0.424).
  **ΔipTM −0.010 (median) / +0.004 (mean); leave-one-out −0.040 to +0.030 — effectively a tie.**
  The I1RW29 reversal replicates at seed 186001 (+0.070, 21/25) but not at seed 186003: **partial
  replication**.
- Protein-level difference-in-differences (5⁴ = 625 leave-one-out combinations): shuf 186001 **+0.160**
  (LOO +0.050 to +0.205, 625/625 positive); shuf 186003 **+0.230** (LOO +0.130 to +0.305, 625/625);
  S2 **+0.060** (LOO −0.020 to +0.110, 535/625); S3 **+0.280** (LOO +0.200 to +0.320, 625/625).
- Local < 2.0 Å overlaps: **22/25 models, 137 pairs, 41 pairs < 1.5 Å, minimum 0.46 Å** — despite
  `has_clash = 0.0` in 25/25.

## 5. Free-RNA secondary structure (ViennaRNA 2.8.0, 37 °C) — local calculation

| RNA | MFE kcal/mol | P(fully unpaired) % | max bp probability % |
| :-: | ---: | ---: | ---: |
| native `AUAUAUACGUUCCUC` | 0.00 | 99.01 | 0.208 |
| shuf `CAUUCUAAUCUCAUG` | 0.00 | 98.14 | 0.770 |
| S2 `AUAUAUCGUUACCUC` | 0.00 | 96.61 | 1.204 |
| S3 `AUAUUAUCGUACCUC` | 0.00 | 97.30 | 1.628 |

Three-pair stem probabilities (sum of structure probabilities over all structures containing the three
pairs): shufRNA terminal 3 bp (1–15, 2–14, 3–13; C1–G15, A2–U14, U3–A13) **0.6455%**; S3 internal 3 bp
(2–11, 3–10, 4–9; U2–A11, A3–U10, U4–G9 wobble) **1.2189%**. External cross-check (ChatGPT 95-model
audit, ViennaRNA 2.8.0, 37 °C): MFE 0.00 all, P(unpaired) 99.01 / 98.14 / 96.61 / 97.30%, stem
probabilities 0.646% / 1.219% — the local calculation reproduces the unpaired probabilities exactly and
the stem probabilities within 0.0005 pp. A stable free-RNA hairpin does not explain the result; protein-
bound RNA structure induction cannot be excluded by this free-RNA calculation. The earlier 1.60% figure
for the shuf terminal 3-bp reverse complement is a sequence-feature frequency, not a hairpin probability.

## 6. Recommended wording and verdict

> A0A0E0RS31에서 AUACGUU 함유 native RNA가 더 높은 계면 예측 신뢰도를 나타낼 것이라는 가설은 이번 대조 조건에서
> 지지되지 않았으며(조성·이염기 보존 셔플과 S2/S3 대조 모두 우세), I1RW29의 역전은 seed 186001에서만 재현되고
> seed 186003에서는 사실상 동률이었다. 기존 셔플의 말단 역상보성만으로 역전을 설명하기도 어려워졌다. 다만 실제
> 결합 친화도, 모티프 인식 및 절단 기능의 부재까지 입증되지는 않았다.

EN: The hypothesis that the AUACGUU-containing native RNA gives higher AF3 interface prediction
confidence in A0A0E0RS31 was not supported in these control conditions; the I1RW29 reversal replicated at
seed 186001 but was effectively a tie at seed 186003. The terminal reverse complement of the original
shuffle no longer explains the reversal, but absence of binding affinity, motif recognition and cleavage
function is not proven.

Independent audit verdict (ChatGPT 95-model audit, 2026-12-29 20:33 KST): #186 S2/S3 control design —
pass with residual bias (통과, 잔여 편향 존재); A0A0E0RS31 reversal — robust technical result (견고한 기술적
결과); I1RW29 reversal — partial replication (부분 재현); #186 v1.4.0 supplement — **GO**.

No inferential p-values are used (5 models per job are 5 diffusion samples from one seed =
pseudo-replicates; AF3 m0–m4 are ranked models). AF3 interface prediction confidence is not binding or
affinity; no wet-lab data; not peer reviewed; v1.4.0 is a local-only supplement (not pushed; GitHub main
v1.3.0 (e99a281); Release v1.0.0 and existing DOI unchanged).
