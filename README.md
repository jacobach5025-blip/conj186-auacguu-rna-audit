# Claude Conjecture #186 독립 컴퓨테이션 감사 — DUF6590(A0A0E0RS31) × AU|ACGUU RNA: AF3 3조건 × 5모델 = 15모델 (이중 역전, template-free) — v1.0.0 공개 프리프린트 (Zenodo Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) · v1.1.0 Major Revision GitHub main 반영 (2026-12-28 20:45 KST; Release v1.0.0·기존 DOI 유지)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25713266-brightgreen.svg)](https://doi.org/10.5281/zenodo.25713266)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25713265-blue.svg)](https://doi.org/10.5281/zenodo.25713265)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 20:45 KST** · **Version 1.1.0 — Major Revision GitHub main 반영 (Release v1.0.0·기존 DOI 유지; v1.1.0 Release·Zenodo 없음)** · **공개 기록: v1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266)** · **Concept DOI: [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** 공개 기록 v1.0.0 — GitHub [jacobach5025-blip/conj186-auacguu-rna-audit](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit/releases/tag/v1.0.0) (id 500668240) · Zenodo record [25713266](https://zenodo.org/records/25713266) (v1.0.0). **v1.1.0 Major Revision (2026-12-28 20:45 KST; GitHub main 반영 — Release v1.0.0·기존 DOI 10.5281/zenodo.25713266 무변경, v1.1.0 Release·Zenodo 없음):** 초록 내부 불일치 제거(결합·친화도 주장 철회 → 계면 예측 신뢰도만), `has_clash = 0.0`을 전역 충돌 임계치 이하 국소 중첩으로 재정의, 2.0–3.5 Å 접촉 재계산 병기, 단일 seed(실질 n=1) 한계 최상단 명시, 5/5·25/25·17/29를 탐색적 기술 분리로 격하, `ranking_score`를 공식 산식상 예상되는 계면 지표와의 불일치로 재정의. v1.0.0 과학 수치 무변경; `MANUSCRIPT_KO.pdf` 국문 PDF는 v1.1.0 용어·본문으로 재빌드(전 페이지 `업데이트: 2026-12-28 20:45 KST`), `figures/`·`inputs/`·수치 `results/`는 v1.0.0 빌드 그대로.
**동반 방법론 프리프린트:** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI [10.5281/zenodo.25705161](https://doi.org/10.5281/zenodo.25705161)).
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음.
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) (14쪽) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`results/summary_metrics.json`](results/summary_metrics.json)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**Claude Conjecture #186** (*Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, released 2026-12-17T16:20:51Z, <https://conjectures.claude.com/genome-gazing/186>, status conjecture/Open, `content_sha256 21c08e1e…9fe3`)에 대한 **독립 컴퓨테이션 감사**다. 원문은 일부 사상균에서 7-nt 모티프 **AU|ACGUU**의 두 번째 본드 절단과 상류 조각의 원형화를 제안하고, 약하게 **DUF6590** (Pfam PF20233, 서열특이 endoribonuclease MazF 유사 fold로 *예측*)을 절단 효소 후보로 지목한다. 원문은 RNA-seq 원형 junction(원문: *F. graminearum* 1,181개/221자리, *N. crassa* 406, *T. reesei* 278, *F. asiaticum* 246; ±9 nt 대조 1–2), *Clonostachys* 5′-end(87/204 자리, 43%), ortholog 보존(248 vs 52.8), genus 수(31/54), *Clonostachys* DUF6590 mRNA 자체의 5′-end peak(756 reads)를 보고하나 **구조 모델은 없다**.

1. **1단계 — 서열·좌표·기록 범위** (`docs/sequence_provenance_2026-12-28.md`, `docs/prior_audit_scope_2026-12-28.md`, 스냅샷 `data/`):
   - *F. graminearum* PH-1 **A0A0E0RS31** (425 aa; FGRAMPH1_01T04499; HG970332.2 complement 6,119,917..6,120,253; DUF6590 259–403): stop codon **6,119,917–6,119,919**, DNA 모티프 **ATACGTT**(RNA AUACGUU)는 minus 가닥 **6,119,823–6,119,817** — stop codon 끝과 모티프 시작 사이 **93 nt** (모티프 시작 = stop 이후 **94번째 염기**). 15-nt 창 6,119,827–6,119,813 = **`AUAUAUACGUUCCUC`** (5′ flank AUAU + **AUACGUU** nt 5–11 + 3′ flank CCUC; 절단 본드 U6\|A7 = U2\|A3).
   - 같은 게놈의 두 번째 DUF6590 복사본 **I1RW29** (364 aa; FGRAMPH1_01T10073; HG970333.1 complement 1,566,139..1,567,233; DUF6590 204–291): 하류 741-nt 창(gene direction)에 **ATACGTT도 ACGUU도 없음** → **모티프 부재 paralog 교환 대조**. 두 단백질은 전장 정렬 identity **16.2%**(452 정렬 열), 최고 국소 블록 55 aa 23.6% — 같은 DUF6590/PF20233 주석의 **먼 paralog**다.
   - 5차 웨이브 스카우팅 시점(2026-12-28 17:37–18:00 KST)에 확인한 공개 인덱스(DataCite·Zenodo·GitHub repo/issue·Europe PMC·OpenAlex·Crossref·허브 목록·웹)에서 **선행 독립 감사 0팀** (범위 한정, 우선권 주장 아님; GitHub code search 미인증 401 = 미확인). 원문 RNA-seq 통계는 **재계산하지 않음**.
2. **2단계 — AF3 3조건 × 5모델 = 15모델, 전부 `useStructureTemplate: false`**:

| 키 | 조건 | seed | 입력 체인 → 출력 체인 (mmCIF 검증) | 토큰 |
| :-: | --- | ---: | --- | ---: |
| **N** | A0A0E0RS31 (425 aa) + **native** 15-nt RNA `AUAUAUACGUUCCUC` (AU\|ACGUU nt 5–11) | 186001 | 단백질 + RNA → **A=단백질(425 aa) · B=RNA(15 nt)** | 440 |
| **S** | A0A0E0RS31 + **조성 동일 셔플** `CAUUCUAAUCUCAUG` (A4 U6 C4 G1) | 186002 | **A · B** (동일, 재배치 없음) | 440 |
| **P** | **I1RW29** (364 aa, 모티프 부재 paralog) + **native** RNA | 186003 | **A=단백질(364 aa) · B=RNA(15 nt)** | 379 |

- **템플릿-프리 검증:** `useStructureTemplate: false` 3/3; 출력 폴더 3개 모두 `templates/` 없음; **15/15 mmCIF에서 `_ma_template` 행 0**.
- **체인 검증(모델별 assert):** A = 입력 단백질 서열 그대로 (A0A0E0RS31 425 aa / I1RW29 364 aa; CA 서열), B = 입력 15-nt RNA 그대로(P 서열); 토큰 수 A=425/364, B=15; 중원자 수 A=3,375/2,912, B=312; full-data 토큰/원자 수가 mmCIF와 일치. **AF3 체인 재배치 없음**.
- **미실행 1종:** 1nt 변이 RNA `AUAUAUAGGUUCCUC` (C8→G8; seed 186004)는 `inputs/not_executed/`에 **NOT EXECUTED**로 분리. 이 패키지의 모델 수(15)에 포함되지 않음(`inputs/EXECUTION_STATUS.json`).
- **모든 지표는 원시 출력에서 코드로 재계산** → `results/summary_metrics.json` + CSV 4종 + `results/sha256_manifest.txt`.

**주장하지 않는 것:** 난제의 반증; 생체 내 절단·결합·촉매 부재; 결합 강도·친화도(AF3는 결합·친화도를 측정하지 않음); DUF6590의 인과적 효소 동정; 원문 RNA-seq 통계의 재현; 우선권.

**단일 seed 한계(우선 명시):** AF3 조건당 seed 1개(186001/186002/186003), 5모델은 그 한 seed의 확산 표본 5개 — **실질 n=1/조건**이다. 조건 효과와 seed 효과는 분리되지 않으며, 이 문서의 5/5·25/25·17/29는 독립 검증 횟수가 아닌 **탐색적 기술 분리(exploratory descriptive separation)**다. 모든 값은 AF3 계면 예측 신뢰도 지표이며 결합·친화도 측정값이 아니다.

**용어 통일:** AF3 출력에는 '결합 친화도(binding affinity)'라는 표현을 쓰지 않고 **'계면 예측 신뢰도(interface prediction confidence)'**로 표기하며, 저신뢰 계면은 '음성 결합'이 아니라 **'자신 있는 상호작용이 예측되지 않음(no confident interaction predicted)'**으로 쓴다.

---

## 2. 핵심 결과 (3조건 × 5모델 = 15모델, 전부 template-free)

### 2.1 이중 역전(계면 예측 신뢰도) — native 모티프 RNA 최저, 셔플 ≥ native, 모티프 부재 paralog 우세(탐색적 기술 분리)

| 지표 (5모델 범위, 중앙값) | **N** native RNA | **S** shufRNA | **P** paralog I1RW29 + native RNA |
| --- | ---: | ---: | ---: |
| **ipTM** | 0.19–0.42 (med **0.23**; ≥0.40 **1/5**) | 0.18–0.45 (med **0.40**; ≥0.40 **3/5**) | 0.36–0.48 (med **0.43**; ≥0.40 3/5) |
| pTM | 0.44–0.44 | 0.43–0.45 | 0.57–0.59 |
| **PAE A→B 최소 (Å)** | 8.6–15.9 (med **15.5**) | 9.0–17.8 (med **9.4**; 3/5 ≤ 9.4) | **5.6–8.5 (med 7.2)** |
| PAE A→B 중앙값 (Å) | 29.1–30.6 (med 30.5) | 29.5–30.6 (med 30.4) | **18.3–20.6 (med 19.5)** |
| **RNA all-atom pLDDT** | 23.5–34.1 (med **27.6**) | 24.3–36.6 (med **34.4**) | 27.1–38.2 (med 33.9) |
| **접촉 <3.5 Å** | 31–87 (med **36**) | 0–126 (med **85**; 4/5 83–126) | **108–201 (med 154)**; 5/5 ≥ 100 |
| **접촉 2.0–3.5 Å** (<2.0 Å 제외) | 31–83 (med **34**) | 0–113 (med **85**; 4/5 81–113) | **98–177 (med 148)** |
| 접촉 <2.0 Å | 0–4 | 0–13 | 5–26 |
| 최소 단백질–RNA 거리 (Å) | 1.55–2.38 | 1.15–3.66 | 0.76–1.64 |
| protein Cα pLDDT | 66.92–67.99 | 67.44–68.08 | 70.00–70.93 |
| ranking_score | 0.51–0.69 | 0.50–0.72 | 0.50–0.60 |
| fraction_disordered | 0.53–0.53 | 0.53–0.54 | 0.20–0.23 |

- **역전 1 (native vs 셔플):** 모티프를 가진 native RNA는 조성 동일 셔플보다 계면 예측 신뢰도가 높지 않다 — 중앙값 ipTM 0.23 vs 0.40, RNA pLDDT 27.6 vs 34.4, PAE 최소 15.5 vs 9.4 Å, 접촉 36 vs 85(2.0–3.5 Å 접촉 중앙값 34 vs 85). **비교한 29개 지표 중 완전 5-vs-5 범위 분리는 0개**(모든 범위 겹침; 셔플 m4=ipTM 0.18/PAE 17.8 Å/접촉 0쌍으로 저신뢰) — 반전은 **분포 수준**의 탐색적 기술이며 5-vs-5 완전 분리로 과장하지 않는다.
- **역전 2 (native vs paralog):** 모티프 부재 paralog I1RW29 + native RNA가 **PAE A→B 최소 25/25 교차쌍 완전 범위 분리**(5.6–8.5 vs 8.6–15.9 Å; 단측 정확 순열확률 1/252 if exchangeable; 탐색적 기술, 독립 검증 횟수 아님), **접촉 <3.5 Å 완전 분리 25/25**(108–201 vs 31–87), **2.0–3.5 Å 접촉 98–177 vs 31–83 완전 분리 25/25**(<2.0 Å 비물리적 쌍 제외), PAE 중앙값 −10 Å, pTM 0.57–0.59 vs 0.44, Cα pLDDT 25/25. 비교 29개 지표 중 **17개 완전 5-vs-5 범위 분리** — 계면 지표는 전부 paralog 우세(DUF 도메인 pLDDT만 native 약간 높음). **이는 AF3 계면 예측 신뢰도 차이일 뿐 실제 결합 강도·친화도 우위 주장은 철회/유보한다(AF3는 결합·친화도를 측정하지 않음).**
- 비교: `native_vs_shuf` 완전 분리 0/29 · `native_vs_paralog` 17/29 · `shuf_vs_paralog` 12/29. 이 수치들은 탐색적 기술 분리이며 독립 검증 횟수가 아니다.

### 2.2 `has_clash = 0.0` 전역 플래그 vs 2.0 Å 미만 국소 겹침 — 10/15 모델에서 전역 충돌 임계치 이하 국소 중첩

AF3 공식 정의상 `has_clash`는 대규모 충돌 판정 플래그다(한 체인의 원자 50% 초과 또는 체인쌍 100개 초과 원자가 충돌할 때만 상승). 따라서 작은 국소 겹침은 포착하지 않으며, `has_clash = 0.0`은 겹침 없는 인증서가 아니다. 아래 <2.0 Å 쌍은 전역 충돌 임계치 이하의 국소 중첩이다.

| 조건 | has_clash = 0 | 최소 거리 <2.0 Å 모델 | <1.5 Å 모델 | 겹침 <2 Å 쌍(합) | <1.5 Å 쌍(합) | 최소 거리 (Å) | 모델당 쌍 |
| --- | :-: | :-: | :-: | :-: | :-: | --- | :-: |
| N native | 5/5 | 2/5 (m0, m3) | 0/5 | 7 | 0 | 1.55–2.38 | 0–4 |
| S shufRNA | 5/5 | 3/5 (m0, m1, m3) | 1/5 (m1) | 16 | 2 | 1.15–3.66 | 0–13 |
| P paralog | 5/5 | 5/5 | 4/5 | 55 | 25 | 0.76–1.64 | 5–26 |
| **합계** | **15/15** | **10/15** | **5/15** | **78** | **27** | **0.76** | 0–26 |

- 최소: **paralog m1 0.76 Å** (42PHE CD2–nt4 U P; <1.5 Å 14쌍), paralog m0 0.96 Å, paralog m2 0.97 Å; shufRNA m1 1.15 Å; native m0 1.55 Å (419HIS CD2–nt15 C O3').
- 겹침 다발 잔기: res 218 (18쌍), res 42 (17쌍), res 279 (9쌍), res 240 (6쌍), res 242 (4쌍). 전체 78쌍: `results/clashes_15.csv`.
- **2.0–3.5 Å 재계산(<2.0 Å 제외):** native 31–83 (med 34; 평균 43.4), shufRNA 0–113 (med 85; 평균 74.6; 4/5 81–113), paralog 98–177 (med 148; 평균 140.2) — `results/models_15.csv`의 `contacts_lt3_5 − contacts_lt2_0`(mmCIF 좌표에서 직접 재유도와 일치). <2.0 Å 쌍을 제외해도 native–paralog 분리(98 > 83, 25/25)와 native 중앙값(34) < 셔플 중앙값(85)이 유지되어 분리가 중첩 때문만은 아니며, 중첩 좌표 자체의 물리적 신뢰성 한계는 남는다.

### 2.3 `ranking_score`–계면 지표 불일치 — 공식 산식상 예상되는 순위 역전(알고리즘 결함 아님)

| 조건 | m0 | m1 | m2 | m3 | m4 | 최고 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| native | 0.69 | 0.55 | 0.54 | 0.52 | 0.51 | 0.69 |
| shufRNA | **0.72** | 0.69 | 0.67 | 0.61 | 0.50 | **0.72** |
| paralog | 0.60 | 0.60 | 0.57 | 0.53 | 0.50 | 0.60 |

- 15개 중 1위는 **shufRNA m0 (0.72)**, 최고 계면 예측 신뢰도 조건 **paralog는 최하위(0.60)**. 원인은 `fraction_disordered` 0.53 (A0A0E0RS31 10모델 전부) vs 0.20–0.23 (I1RW29 5모델).
- 15개 요약 전부에서 공식 AF3 산식 **`ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`**(여기서 has_clash=0)가 성립(최대 |잔차| 0.007, 소수 2자리 입력) — +0.5·fd 항이 425-aa 모델에 ≈+0.15–0.17 이점을 주어 paralog의 더 높은 ipTM·더 낮은 PAE·더 많은 접촉을 누른다. 이는 순위 점수와 계면 지표 간 불일치이며 알고리즘 결함이 아니다.

### 2.4 접촉 토폴로지 (보조 관찰)

- native 15-mer의 AUACGUU는 nt 5–11, 절단 본드 부위는 nt 6–7. <3.5 Å 접촉 중 native의 nt 5–11 접촉 중앙값 2쌍(0–56), paralog의 nt 5–11 접촉 중앙값 96쌍(85–158); 절단 본드 nt 6–7 접촉 paralog 35–78쌍 (5/5) vs native 중앙값 0 (1/5). 셔플 RNA는 서열이 달라 nt 5–11은 위치 창일 뿐.
- DUF6590은 안정 core(pLDDT 92.8–93.1 [425 aa], 90.9–91.8 [I1RW29])이고 A0A0E0RS31 나머지는 저신뢰(50.0–51.4). native 접촉은 DUF 안(평균 40쌍 vs 밖 5쌍), paralog은 DUF 안 96 + 밖 55쌍.

### 2.5 그림 3장 (300 dpi PNG + PDF)

- **그림 1** `figures/fig1_design_and_sequence.png` — HG970332.2 서열 유래·15-nt RNA 설계, 단백질 구조(DUF6590·disordered·paralog), AF3 입력 4종, 검증 요약.
- **그림 2** `figures/fig2_double_reversal_15models.png` — 15모델 산점+범위 4패널: ipTM · min PAE A→B · RNA pLDDT · <3.5 Å 접촉.
- **그림 3** `figures/fig3_clash_and_ranking_trap.png` — `has_clash = 0.0` vs <2.0 Å 국소 겹침(A), `ranking_score`–계면 지표 불일치(B), +0.5·fraction_disordered 분해(C).

---

## 3. 정직한 자기반증·한계 (핵심)

1. **단일 seed(의사반복)** — 조건당 seed 1개, 5모델 = 한 seed의 확산 표본 5개(실질 n=1/조건); 조건 효과와 seed 효과 분리 불가; 완전 분리 시 정확 순열확률 1/252는 교환가능성 가정의 기술 통계이며, 5/5·25/25·17/29는 독립 검증 횟수가 아닌 탐색적 기술 분리다.
2. **짧은 RNA** — 15 nt(4-nt flank); 원문 모티프는 7 nt(AU|ACGUU); 더 긴 RNA·구조 문맥이면 달라질 수 있음.
3. **단백질 단독 apo · RNA 단독 · 두 번째 seed · 1ntmutRNA 없음** — 1nt 변이 대조(seed 186004)는 NOT EXECUTED.
4. **원문 RNA-seq 통계 미재계산** — junction 1,181/406/278/246, 87/204, 248 vs 52.8, 31/54 등은 배경 인용만.
5. **선행 감사 검색은 범위 한정** — 5차 스카우팅 인덱스; GitHub code 401 미확인; 우선권 아님.
6. **paralog 정의** — I1RW29는 같은 게놈 두 번째 DUF6590/PF20233 복사본이지만 먼 친척(16.2% / 23.6%); gene-swap 대조.
7. **AF3는 친화도·촉매를 측정하지 않음** — 음성 구조 판독은 난제를 반증하지 않음; AF3 신뢰도 지표는 계면 예측 신뢰도일 뿐 측정된 결합·친화도가 아님; 습식 없음; 동료심사 전; v1.1.0 GitHub main 반영(Release v1.0.0·기존 DOI 유지).
8. **구조 예측만** — MazF-like 활성부위·절단 미시험; ‘MazF-like fold’는 원문 예측.

---

## 4. 파일 목록

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 원고 (Abstract·1–7장·부록 A–C) |
| `MANUSCRIPT_KO.pdf` | 국문 완결 PDF (14쪽; 표지·문서정보표·버전 이력·헤더/푸터에 `업데이트: 2026-12-28 20:45 KST`; v1.1.0 재빌드) |
| `NOTICE.md`, `CITATION.cff`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md` | 감사 고지, 인용, 라이선스, AF3 약관 |
| `results/summary_metrics.json` | 단일 파생 수치 파일 (15모델 행·범위·중앙값·비교·clash·`ranking_score` 불일치·접촉 토폴로지·provenance·입력 검증) |
| `results/models_15.csv`, `results/clashes_15.csv` (78행), `results/clashes_summary_15.csv`, `results/contacts_per_nucleotide_15.csv` (225행) | 재현 CSV 4종 |
| `results/sha256_manifest.txt` | 패키지 전 파일 SHA-256 (`.git`·manifest 제외) |
| `figures/fig1_design_and_sequence.{png,pdf}`, `fig2_double_reversal_15models.{png,pdf}`, `fig3_clash_and_ranking_trap.{png,pdf}` | 300 dpi 그림 3장 |
| `inputs/` | 실행 3종 JSON + `CONJ186_inputs_metadata.json` + `CONJ186_sequences.fasta` + `EXECUTION_STATUS.json` + `README_inputs.md`; `inputs/not_executed/` 1ntmutRNA JSON |
| `data/` | 난제 페이지 스냅샷, UniProt 스냅샷 2종, HG970332/HG970333 하류 FASTA 창 2종 |
| `docs/` | 서열 provenance 노트, 선행 감사 범위 노트 |
| `scripts/` | 재현 스크립트 7종 + `README.md` |

---

## 5. 재현 방법

```bash
cd publish/conj186-auacguu-rna-audit
python3 scripts/01_analyze_15models.py --af3-root ../../research/conjecture-186
python3 scripts/02_make_fig1_design_and_sequence.py
python3 scripts/03_make_fig2_double_reversal.py
python3 scripts/04_make_fig3_clash_and_ranking_trap.py
CONJ186_UPDATE_TS="2026-12-28 20:45 KST" python3 scripts/05_write_manuscript_md.py
CONJ186_UPDATE_TS="2026-12-28 20:45 KST" python3 scripts/06_build_ko_pdf.py
python3 scripts/07_verify_package.py --write-manifest
```

- `01_analyze_15models.py`는 `research/conjecture-186/af3_{nativeRNA,shufRNA,I1RW29_nativeRNA}` 원시 출력(`summary_confidences_*.json`, `full_data_*.json`, `model_*.cif`, `job_request.json`)을 직접 파싱·검증한다(템플릿 `_ma_template` 0, 체인 서열·토큰·원자 수 assert, 요약↔PAE 교차 확인, 서열 provenance 재유도).
- 스크립트·수치·문서의 `업데이트` 시각은 `CONJ186_UPDATE_TS` 환경변수(기본 `2026-12-28 20:45 KST`)로 일괄 지정한다.

---

## 6. 검증·QA

`scripts/07_verify_package.py`가 패키지 무결성을 검사한다: 필수 파일, 그림 3장(300 dpi PNG + PDF), `results/summary_metrics.json` 내부 일관성(15모델·3조건·`_ma_template` 0·`templates/` 0·체인 검증 15/15·clash 15/15 has_clash=0 vs 10/15 <2.0 Å·78쌍·27쌍 <1.5 Å·최소 0.76 Å·`ranking_score` 불일치·비교 29지표·완전 분리 0/17/12), `results/sha256_manifest.txt` 전 파일 일치, PDF 페이지·스탬프·여백·글리프·금지 문자열, 텍스트 파일의 금지 문자열·시크릿 패턴 0건, git 상태(단일 커밋, 작업 트리 clean).

---

## 7. 인용·참고

- **이 프리프린트 (v1.0.0):** Gilboda (@gilboda1), Ph.D. — *Independent computational audit of Claude Conjecture #186 — a fungal DUF6590 (MazF-like) candidate nuclease for the AU|ACGUU mRNA cleavage motif: a three-condition, 15-model AlphaFold 3 template-free test (native motif RNA vs composition-matched shuffled RNA vs motif-absent paralog I1RW29 exchange)*, Version 1.0.0, 2026-12-28, Zenodo record [25713266](https://zenodo.org/records/25713266), Version DOI [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266), Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265); GitHub Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit/releases/tag/v1.0.0).
- **동반 방법론 프리프린트 (같은 저자):** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI 10.5281/zenodo.25705161).
- Claude Conjecture #186: <https://conjectures.claude.com/genome-gazing/186> (Version 1, 2026-12-17T16:20:51Z).
- 1단계 서열 provenance: `docs/sequence_provenance_2026-12-28.md` · 선행 감사 범위: `docs/prior_audit_scope_2026-12-28.md`.

---

**업데이트: 2026-12-28 20:45 KST** · v1.1.0 GitHub main 반영(Release v1.0.0·기존 DOI 유지; 공개 기록 v1.0.0: Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
