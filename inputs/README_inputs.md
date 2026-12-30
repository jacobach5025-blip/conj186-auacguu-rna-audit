# #186 A0A0E0RS31 DUF6590 × AU|ACGUU RNA — AlphaFold Server v3 입력 4종 (실행 3종 · 미실행 1종)

> **업데이트: 2026-12-30 20:20 KST**
> 작성: Gilboda (@gilboda1), Ph.D. · 로컬 preprint 패키지(`publish/conj186-auacguu-rna-audit/`) · **실행 3종(각 5모델, 15모델) · 미실행 1종(NOT EXECUTED)**

## 무엇이 들어 있나

이 폴더의 JSON 4종은 `research/conjecture-186/inputs/`에서 가져온 AlphaFold Server v3 입력이며, 그중 **3종만 실제로 제출·실행**했다(각 5모델, 15모델; `results/summary_metrics.json → input_checks`). 나머지 1종(1nt 변이 RNA)은 **미실행**으로 `inputs/not_executed/`에 분리해 두었다(`inputs/EXECUTION_STATUS.json`). 포장 JSON은 제출된 `job_request.json`과 객체 수준에서 동일하다. 전부 `useStructureTemplate: false`, `dialect: alphafoldserver`, `version: 3`, 모델 seed 1개씩 고유하다.

### 실행 3종 (이 패키지의 Phase 2 데이터)

| # | 파일 | seed | 작업 이름(`name`) | 체인 → 토큰 | 설계 |
| :-: | --- | ---: | --- | --- | --- |
| N | `af3_186_A0A0E0RS31_nativeRNA.json` | 186001 | `CONJ186_A0A0E0RS31_nativeRNA` | 단백질 425 + RNA 15 → **440** | A0A0E0RS31 + **native** 15-nt RNA `AUAUAUACGUUCCUC` (AU\|ACGUU nt 5–11) — 본실험 |
| S | `af3_186_A0A0E0RS31_shufRNA.json` | 186002 | `CONJ186_A0A0E0RS31_shufRNA` | 425 + 15 → **440** | 같은 단백질 + **조성 동일 셔플** `CAUUCUAAUCUCAUG` (A4 U6 C4 G1) — 염기 서열 대조 |
| P | `af3_186_I1RW29_nativeRNA.json` | 186003 | `CONJ186_I1RW29_nativeRNA` | 364 + 15 → **379** | **I1RW29** (364 aa; 모티프 부재 paralog) + native RNA — gene-swap 대조 |

### 미실행 1종 (`inputs/not_executed/` — NOT EXECUTED)

| seed | 파일 | 체인 → 토큰 | 설계 | 상태 |
| ---: | --- | --- | --- | --- |
| 186004 | `not_executed/af3_186_A0A0E0RS31_1ntmutRNA.json` | 440 | A0A0E0RS31 + 1-nt 변이 RNA `AUAUAUAGGUUCCUC` (C8→G8) | **NOT EXECUTED** |

## 핵심 서열

- **A0A0E0RS31** (*F. graminearum* PH-1; FGRAMPH1_01T04499; EMBL HG970332.2 complement 6,119,917..6,120,253; 425 aa; DUF6590 259–403)
  `MYQTSRSGWSEWSQWIWNTDYQQYYRQRVDVSGNSDIQWQSEYEAVQNNQTPRTPVEQMTQQFGAVNIRSPEQTVGDEQNNDDYTVTSSSSKVKSRSSRSHSSSSKSKSKSSKTSTGKGKAPVQEDIPEDDEQDYDDRHTQRKVSIPQEEMYYDEATQQYLAYPQTAQGVSTPTPAQPYTETSGEYEDPVLQDALAQSKQYTRDRYGSGESSSATYTAYTQDDEDQPTPAVSAGNQEHIIGTSGESETLDPRYTVAPSHMFQPGEVFKVLWPEPAGGGSIVEETVYRDQYGGRIFVHFRRFIVVANDLGHCTCIPISTYGKKGCKKSGVKAEQHGIVAESSNRNPVPLSNEPRLGFPPVRVHISEPGERISKESRVNYSKLTTVEHNVKVLFIGRVVGSDWDVVTEAVNTSWANKMHTHKKKHRR`
- **I1RW29** (FGRAMPH1_01T10073; EMBL HG970333.1 complement 1,566,139..1,567,233; 364 aa; DUF6590 204–291; 하류에 모티프 없음)
  `MFRNYGYRIEKASSQRSDYGPRSAFDNKPVRNRPTKKKVKYFAHIHFTPSDPKRGPEKREAAWLQAEKLDAPALMSASIKEAADDWDCKGCSLKVRMLADKFNLKLHDELSATPTPQFTPSLGTSDGHIDVNPPPLSSGEIYEGLSSFVSRNIEGHRRQTLERDAGDGQPFYGIHQAHFDLSRGESVKVHMRQSDRVYGRHDLTPGTIISAPFHSQYRYNTVSTDNHNTAVSAFGAIHSKYRKMVIIESWDEHVSCLPIYTYNGCGLASRLDMVSEYMDIRDADERNPLEGDTGEEPLLAVRDDEWFGKNTFIAGRSVVKLTERTAHMLFQKCSIEGRVKTAHFRRLYKELNKLIQAKALEFCP`
- **native 15-nt RNA**: `AUAUAUACGUUCCUC` = 5′ flank `AUAU` + **AUACGUU** (nt 5–11) + 3′ flank `CCUC`; 절단 본드 U6\|A7 (= U2\|A3 of AU\|ACGUU). 게놈 유래: HG970332.2 minus 가닥 6,119,827–6,119,813 (모티프 6,119,823–6,119,817; stop codon 6,119,917–6,119,919에서 93 nt 하류 = stop 이후 94번째 염기에서 시작).
- **shufRNA 15-nt**: `CAUUCUAAUCUCAUG` — 동일 조성 A4 U6 C4 G1, AUACGUU 없음.
- **1ntmutRNA 15-nt**: `AUAUAUAGGUUCCUC` (C8→G8) — 미실행.
- `CONJ186_sequences.fasta`: 단백질 2개 + RNA 3개 (5 레코드). `CONJ186_inputs_metadata.json`: 4작업 메타·좌표·서열·SHA-256.

## 형식·주의

- top-level 1-element list · `dialect: "alphafoldserver"` · `version: 3` · `name`은 `[A-Za-z0-9_]+` · `modelSeeds` 문자열 1개 · RNA는 `ACGU`만 · 전부 `useStructureTemplate: false`.
- **출력 체인 순서(실행 3작업):** 제출 순서 그대로 **A = 단백질(425 aa / 364 aa), B = 15-nt RNA**; AF3 체인 재배치 없음(모델별 mmCIF 서열·토큰 수로 검증).
- **AlphaFold Server 출력(mmCIF, full-data JSON, PAE 행렬, MSA)은 약관상 재배포하지 않는다**(`../terms_of_use.md`). 파생 수치는 `../results/summary_metrics.json`에 있다.
- 미실행 1종은 이 감사의 모델 수(15)에 포함되지 않는다.


---

## v1.3.0 보충 입력 5종 (`inputs/v130/` — 2026-12-29 실행, 5작업 × 5모델 = 25모델)

**업데이트: 2026-12-30 20:20 KST** · v1.3.0 보충 · 전부 `useStructureTemplate: false`, `dialect: alphafoldserver`, `version: 3`, 단백질 1체인 + RNA 1체인, 각 5모델 = **25모델**. 포장 JSON은 제출된 `job_request.json`과 객체 수준에서 동일하다.

| # | 파일 (`inputs/v130/`) | seed | 작업 이름(`name`) | 체인 → 토큰 | 설계 | 원시 출력 폴더(`tmp/af3_today/`) |
| :-: | --- | ---: | --- | --- | --- | --- |
| A·N3 | `CONJ186_A0A0E0RS31_nativeRNA_seed186003.json` | 186003 | `CONJ186_A0A0E0RS31_nativeRNA_seed186003` | 425 + 15 → **440** | A0A0E0RS31 + native RNA `AUAUAUACGUUCCUC` | `186_A0A_nat_186003/` |
| A·S1 | `CONJ186_A0A0E0RS31_shufRNA_seed186001.json` | 186001 | `CONJ186_A0A0E0RS31_shufRNA_seed186001` | 425 + 15 → **440** | A0A0E0RS31 + shufRNA `CAUUCUAAUCUCAUG` | `186_A0A_shuf_186001/` |
| A·S3 | `CONJ186_A0A0E0RS31_shufRNA_seed186003.json` | 186003 | `CONJ186_A0A0E0RS31_shufRNA_seed186003` | 425 + 15 → **440** | A0A0E0RS31 + shufRNA `CAUUCUAAUCUCAUG` | `186_A0A_shuf_186003/` |
| I·N1 | `CONJ186_I1RW29_nativeRNA_seed186001.json` | 186001 | `CONJ186_I1RW29_nativeRNA_seed186001` | 364 + 15 → **379** | I1RW29 + native RNA `AUAUAUACGUUCCUC` | `186_I1RW29_nat_186001/` |
| I·S1 | `CONJ186_I1RW29_shufRNA_seed186001.json` | 186001 | `CONJ186_I1RW29_shufRNA_seed186001` | 364 + 15 → **379** | I1RW29 + shufRNA `CAUUCUAAUCUCAUG` | `186_I1RW29_shuf_186001/` |

- 2×2 요인설계의 미실행 4번째 칸(I1RW29 + shufRNA)과 교차 seed를 완성한다(전체 8작업 40모델 → 4세포; seed 배분 2/3/2/1 불균형).
- 검증: 25/25 mmCIF `_ma_template` 0행, `templates/` 디렉터리 0, 25/25 요약 `has_clash = 0.0`; 체인 A/B 서열·토큰·원자 수는 v1.2.0과 동일 절차로 모델별 assert.
- 메타: `inputs/v130/inputs_metadata_v130.json` (5작업 SHA-256·설계·원시 폴더 매핑). 결과: `results/v130_2x2_summary.json`, `results/v130_models_25.csv`, `results/v130_clashes_25.csv`, `results/v130_clashes_summary_25.csv`, `results/v130_contacts_per_nucleotide_25.csv`.
- 해석 주의: 단일 shufRNA 서열(`CAUUCUAAUCUCAUG`) 한계 — 말단 3-bp Watson–Crick 역상보(C1–G15, A2–U14, U3–A13; 동일 조성 3,153,150개 중 50,400개 = 1.60%, 사후 특징 빈도)로 3-bp 말단 줄기 가능; 추론적 p-값 없음(의사반복); AF3 계면 예측 신뢰도는 결합·친화도가 아니다.


---

## v1.4.0 보충 입력 5종 (`inputs/v140/` — 2026-12-29 저녁 실행, 5작업 × 5모델 = 25모델)

**업데이트: 2026-12-30 20:20 KST** · v1.4.0 보충 · 전부 `useStructureTemplate: false`, `dialect: alphafoldserver`, `version: 3`, 단백질 1체인 + RNA 1체인, 각 5모델 = **25모델**. 포장 JSON은 제출된 `job_request.json`과 객체 수준에서 동일하다.

| 키 | 파일 (`inputs/v140/`) | seed | 작업 이름(`name`) | 체인 → 토큰 | 설계 | 원시 출력 폴더(`tmp/af3_today_pm/`) |
| :-: | --- | ---: | --- | --- | --- | --- |
| A·D2 | `CONJ186_A0A0E0RS31_S2_seed186001.json` | 186001 | `CONJ186_A0A0E0RS31_S2_seed186001` | 425 + 15 → **440** | A0A0E0RS31 + 이염기 보존 대조 S2 `AUAUAUCGUUACCUC` | `186_A0A_S2_186001/` |
| A·D3 | `CONJ186_A0A0E0RS31_S3_seed186001.json` | 186001 | `CONJ186_A0A0E0RS31_S3_seed186001` | 425 + 15 → **440** | A0A0E0RS31 + 이염기 보존 대조 S3 `AUAUUAUCGUACCUC` | `186_A0A_S3_186001/` |
| I·D2 | `CONJ186_I1RW29_S2_seed186001.json` | 186001 | `CONJ186_I1RW29_S2_seed186001` | 364 + 15 → **379** | I1RW29 + S2 `AUAUAUCGUUACCUC` | `186_I1RW29_S2_186001/` |
| I·D3 | `CONJ186_I1RW29_S3_seed186001.json` | 186001 | `CONJ186_I1RW29_S3_seed186001` | 364 + 15 → **379** | I1RW29 + S3 `AUAUUAUCGUACCUC` | `186_I1RW29_S3_186001/` |
| I·Sh3 | `CONJ186_I1RW29_shufRNA_seed186003.json` | 186003 | `CONJ186_I1RW29_shufRNA_seed186003` | 364 + 15 → **379** | I1RW29 + shufRNA `CAUUCUAAUCUCAUG` | `186_I1RW29_shuf_186003/` |

- S2/S3는 native와 단일염기 조성·**이염기 빈도**가 같고 양쪽 4-nt 말단을 보존하며 AUACGUU를 제거한 대조(제약 공간 전수 열거 660→12→3→2 = 정확히 S2·S3). 단 S2·S3 모두 UCGU·UACC를 새로 만들고 CGU를 보존(12/12)하며 S3에는 내부 3-bp 줄기(U2–A11·A3–U10·U4–G9)가 있다 — **AUACGUU 전체 모티프 필요성 대조군**에 한정.
- I1RW29×shufRNA seed 186003은 v1.2.0 코어 `paralog`(I1RW29×native seed 186003, 중앙값 0.430)과 짝을 이뤄 정정 ①을 반영한다(신규 0.420 → ΔipTM −0.010).
- 검증: 25/25 mmCIF `_ma_template` 0행, `templates/` 0, 25/25 `has_clash = 0.0`; 체인 A/B 서열·토큰·원자 수 모델별 assert.
- 메타: `inputs/v140/inputs_metadata_v140.json`. 결과: `results/v140_controls_summary.json`(+ `v140_models_25.csv`, `v140_clashes_25.csv`, `v140_clashes_summary_25.csv`, `v140_contacts_per_nucleotide_25.csv`). 그림 5 `figures/fig5_v140_dinuc_controls.png`. 자유 RNA ViennaRNA 2.8.0 보충 계산 포함. 추론적 p-값 없음.


---

## v1.5.0 보충 입력 4종 (`inputs/v150/` — 2026-12-30 실행, 4작업 × 5모델 = 20 신규 모델)

**업데이트: 2026-12-30 20:20 KST** · v1.5.0 보충 (GitHub main: 2371271 → 8699d4b; seed 186005 addendum 포함 전체 95 고유 모델; Release v1.0.0·기존 DOI 유지) · 전부 `useStructureTemplate: false`, `dialect: alphafoldserver`, `version: 3`, 단백질 1체인 + RNA 1체인, seed 186003, 각 5모델 = **20모델**. 포장 JSON은 제출된 `job_request.json`과 객체 수준에서 동일하다.

| 키 | 파일 (`inputs/v150/`) | seed | 작업 이름(`name`) | 체인 → 토큰 | 설계 | 원시 출력 폴더(`tmp/af3_2026-12-30/`) |
| :-: | --- | ---: | --- | --- | --- | --- |
| A·D2-3 | `CONJ186_A0A0E0RS31_S2_seed186003.json` | 186003 | `CONJ186_A0A0E0RS31_S2_seed186003` | 425 + 15 → **440** | A0A0E0RS31 + S2 `AUAUAUCGUUACCUC` | `1_186_A0A_S2_186003/` |
| A·D3-3 | `CONJ186_A0A0E0RS31_S3_seed186003.json` | 186003 | `CONJ186_A0A0E0RS31_S3_seed186003` | 425 + 15 → **440** | A0A0E0RS31 + S3 `AUAUUAUCGUACCUC` | `2_186_A0A_S3_186003/` |
| I·D2-3 | `CONJ186_I1RW29_S2_seed186003.json` | 186003 | `CONJ186_I1RW29_S2_seed186003` | 364 + 15 → **379** | I1RW29 + S2 `AUAUAUCGUUACCUC` | `3_186_I1RW29_S2_186003/` |
| I·D3-3 | `CONJ186_I1RW29_S3_seed186003.json` | 186003 | `CONJ186_I1RW29_S3_seed186003` | 364 + 15 → **379** | I1RW29 + S3 `AUAUUAUCGUACCUC` | `4_186_I1RW29_S3_186003/` |

- 원시 zip 4종은 `attachments/2026-12-30/fold_conj186_*_seed186003-*.zip`(zip SHA-256는 `results/v150_2x2x2_summary.json → raw_archives`에 기록)이며, 멤버 바이트 단위로 깨끗하게 추출·검증했다(각 19파일). 같은 폴더의 무관한 #135 폴더·아카이브는 건드리지 않았다.
- seed-186003 완성으로 균형 2×2×2 코어(단백질 {A0A0E0RS31, I1RW29} × RNA {S2, S3} × seed {186001, 186003} = 8세포 × 5 = **40모델**)가 닫히고, 패키지 전체는 65 + 20 = **85 고유 모델**(17작업 × 5)이 된다.
- 검증: 20/20 mmCIF `_ma_template` 0행, `templates/` 0, 20/20 `has_clash = 0.0`; 체인 순서 A=단백질(425/364 aa)·B=15-nt RNA, 토큰·원자 수 모델별 assert.
- 메타: `inputs/v150/inputs_metadata_v150.json`. 결과: `results/v150_2x2x2_summary.json`(+ `v150_models_20.csv`, `v150_clashes_20.csv`, `v150_clashes_summary_20.csv`, `v150_contacts_per_nucleotide_20.csv`). 그림 6 `figures/fig6_v150_2x2x2_reversal.png`. 추론적 p-값 없음.

---

## v1.5.0 seed 186005 addendum 입력 2종 (`inputs/v150_186005/` — 2026-12-30 저녁 실행, 2작업 × 5모델 = 10 신규 모델)

**업데이트: 2026-12-30 20:20 KST** · v1.5.0 보충 seed 186005 addendum (GitHub main 2371271 → 8699d4b; 전체 95 고유 모델; Release v1.0.0·기존 DOI 유지) · 전부 `useStructureTemplate: false`, `dialect: alphafoldserver`, `version: 3`, 단백질 1체인 + RNA 1체인, seed 186005, 각 5모델 = **10모델**. 포장 JSON은 제출된 `job_request.json`과 객체 수준에서 동일하다.

| 키 | 파일 (`inputs/v150_186005/`) | seed | 작업 이름(`name`) | 체인 → 토큰 | 설계 | 원시 출력 폴더(`tmp/af3_2026-12-30_eve/`) |
| :-: | --- | ---: | --- | --- | --- | --- |
| A·D2-5 | `CONJ186_A0A0E0RS31_S2_seed186005.json` | 186005 | `CONJ186_A0A0E0RS31_S2_seed186005` | 425 + 15 → **440** | A0A0E0RS31 + S2 `AUAUAUCGUUACCUC` | `1_s2_186005/` |
| A·D3-5 | `CONJ186_A0A0E0RS31_S3_seed186005.json` | 186005 | `CONJ186_A0A0E0RS31_S3_seed186005` | 425 + 15 → **440** | A0A0E0RS31 + S3 `AUAUUAUCGUACCUC` | `2_s3_186005/` |

- 원시 zip 2종은 `attachments/2026-12-30/fold_conj186_a0a0e0rs31_{s2,s3}_seed186005-*.zip`(zip SHA-256: S2 `bf8a5d3c…c037a`, S3 `873779d2…f2875`; `results/v150_seed186005_summary.json → raw_archives`에 전체 기록)이며, 멤버 바이트 단위로 깨끗하게 추출·검증했다(각 19파일). seed 186005의 native 참조와 I1RW29는 실행하지 않았다.
- 검증: 10/10 mmCIF `_ma_template` 0행, `templates/` 0, 10/10 `has_clash = 0.0`; 체인 순서 A=단백질(425 aa)·B=15-nt RNA, 토큰·원자 수 모델별 assert. 85 + 10 = **95 고유 모델**(19작업 × 5).
- 결과 요약: 중앙값 ipTM S2 **0.320**(0.270–0.470)·S3 **0.630**(0.560–0.740), Δ(S3 − S2) **+0.310** → 세 시드 Δ +0.120/+0.220/+0.310; 실질 n=3 시드(정확 양측 부호검정 p=0.25); S3 고유 G·U wobble 3-bp 줄기 후보(U2–A11·A3–U10·U4–G9) 미통제; 국소 <2.0 Å 중첩 9/10·30쌍(5쌍 <1.5 Å, 최소 0.83 Å)이 `has_clash = 0.0` 아래.
- 메타: `inputs/v150_186005/inputs_metadata_v150_186005.json`. 결과: `results/v150_seed186005_summary.json`(+ `v150_seed186005_models_10.csv`, `v150_seed186005_clashes_10.csv`, `v150_seed186005_clashes_summary_10.csv`, `v150_seed186005_contacts_per_nucleotide_10.csv`). 보충 노트 `docs/v150_seed186005_supplement_2026-12-30.md`, README §2.9.
