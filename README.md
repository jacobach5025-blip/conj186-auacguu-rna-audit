# Claude Conjecture #186 독립 컴퓨테이션 감사 — DUF6590(A0A0E0RS31) × AU|ACGUU RNA: AF3 3조건 × 5모델 = 15모델 (이중 역전, template-free) — v1.0.0 공개 프리프린트 (Zenodo Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) · v1.2.0 수학·통계 교정 (GitHub main 반영 2011dc47; Release v1.0.0·기존 DOI 유지) · v1.3.0 보충 (2026-12-29 13:30 KST; AF3 2×2 요인설계 5작업 × 5모델 = 25모델; 이후 GitHub main에 fast-forward 반영 e99a281) · v1.4.0 보충 (2026-12-29 21:47 KST; 이염기 보존 S2/S3 대조·I1RW29 shuf 186003 5작업 × 5모델 = 25모델; GitHub main 반영 0e701e5; Release v1.0.0·기존 DOI 유지) · v1.5.0 보충 (2026-12-30; 2×2×2 seed-186003 완성 4작업 × 5모델 = 20모델 + seed-186005 A0A0E0RS31 2작업 × 5모델 = 10모델; GitHub main 반영; Release v1.0.0·기존 DOI 유지)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25713266-brightgreen.svg)](https://doi.org/10.5281/zenodo.25713266)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25713265-blue.svg)](https://doi.org/10.5281/zenodo.25713265)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

## 공개 상태 (한눈에)

| 구분 | 상태 |
| --- | --- |
| **GitHub `main`** | **v1.5.0 보충 반영 완료** — [jacobach5025-blip/conj186-auacguu-rna-audit](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit) `main` · 이력 `727f4879` (v1.4.1) → `2371271` (v1.5.0 2×2×2 seed 186003) → seed 186005 addendum (본 커밋; HEAD 해시는 GitHub `main`에서 확인) |
| **v1.5.0 보충 (seed 186005)** | 2026-12-30 저녁 A0A0E0RS31 × {S2, S3} **seed 186005** 2작업 × 5모델 = 10 신규 모델 (85 + 10 = **95 고유 모델**, 19작업 × 5). Release `v1.0.0` / Zenodo DOI `10.5281/zenodo.25713266` unchanged |
| **GitHub Release** | **`v1.0.0`** (id 500668240 · tag `v1.0.0` → `1e757af`) — v1.1.0~v1.5.0은 새 Release 없음 |
| **Zenodo DOI** | **Version DOI `10.5281/zenodo.25713266`** (v1.0.0 · Zenodo record 25713266) · Concept DOI `10.5281/zenodo.25713265` — v1.1.0~v1.5.0은 새 Zenodo record·DOI 없음 |
| **무결성 검증 (SHA-256)** | `results/sha256_manifest.txt` — 패키지 파일 전체의 SHA-256이 GitHub `main` 파일과 1:1 일치 (파일 무결성만 의미) |
| **과학적 검증** | **별개 항목** — SHA-256 일치는 연구 가설의 정확성·대조군의 적절성·통계적 독립성·계산 정의의 타당성·일반화 가능성을 검증하지 않는다. 본 감사는 AF3 구조 예측 기반의 탐색적 기술통계(조건당 단일 seed), 습식 없음, 동료심사 전이다 |

> **세 줄 상태 구분:** GitHub `main`의 최신 공개 본문은 **v1.5.0 보충**(2×2×2 seed 186003 + seed 186005 addendum; 95 고유 모델)이고, GitHub Release `v1.0.0`과 Zenodo DOI `10.5281/zenodo.25713266`은 v1.0.0 시점 기록을 가리킨다(v1.1.0~v1.5.0은 새 Release·Zenodo 없음).

**업데이트: 2026-12-30 19:56 KST** · **Version 1.5.0 — GitHub main 반영 (2×2×2 seed 186003 + seed 186005 addendum; 95 고유 모델; Release v1.0.0·Zenodo DOI 10.5281/zenodo.25713266 무변경; v1.2.0·v1.3.0·v1.4.0·v1.5.0 Release·Zenodo 없음)** · **공개 기록: v1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266)** · **Concept DOI: [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** 공개 기록 v1.0.0 — GitHub [jacobach5025-blip/conj186-auacguu-rna-audit](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit/releases/tag/v1.0.0) (id 500668240) · Zenodo record [25713266](https://zenodo.org/records/25713266) (v1.0.0). **v1.5.0 보충 (2026-12-30; GitHub main 반영; Release v1.0.0·기존 DOI 10.5281/zenodo.25713266 무변경; v1.5.0 Release·Zenodo 없음):** 2026-12-30 AF3 4작업 × 5모델 = 20 신규 모델(전부 template-free, `has_clash = 0.0` 20/20)로 이염기 보존 S2/S3 대조를 A0A0E0RS31·I1RW29에 seed 186003으로 적용해 균형 **2×2×2 코어**(8세포 × 5 = 40모델)를 완성했다(65 + 20 = **85 고유 모델**). 두 seed 모두에서 **S3 − S2 순위가 단백질에 따라 역전**된다(A0A0E0RS31 +0.120/+0.220; I1RW29 −0.100/−0.050). 중앙값 ipTM 상호작용 대비(DiD)는 **+0.220**(186001)·**+0.270**(186003)이며 625/625 단일 삭제 조합 양성(PAE A→B DiD −2.45·−3.75 Å, 625/625 음성). 점추정 +0.05 «seed 강화»는 5⁸ = **390,625** 조합 검사(최소 −0.030, 최대 +0.200; 양성 379,985, 동률 2,560, 음성 8,080)로 **기각**. 열거 660→12→3→2, CGU 660/660, UCGU·UACC 3/3; 국소 <2.0 Å 중첩 18/20·120쌍(38쌍 <1.5 Å, 최소 0.61 Å). 그림 6·보충 S3·부록 F 추가. **seed 186005 addendum (2026-12-30 19:56 KST; GitHub main 반영):** A0A0E0RS31 × {S2, S3} seed 186005 2작업 × 5모델 = 10 신규 모델(`has_clash = 0.0` 10/10, template-free)에서 중앙 ipTM S2 **0.320**(0.270–0.470, PAE 8.20 Å)·S3 **0.630**(0.560–0.740, PAE 3.80 Å), Δ(S3−S2) **+0.310** → 세 시드 Δ **+0.120/+0.220/+0.310**(95 고유 모델). 실질 n=3 시드(양측 부호검정 p=0.25), S2 하락(0.420→0.320)이 격차 확대를 주도, S3-only G·U wobble 3-bp 줄기 후보(U2–A11·A3–U10·U4–G9) 미통제 — 구조적 원인·생물학적 서열 특이성은 미확립. **v1.4.0 보충 (2026-12-29 21:47 KST; GitHub main 반영 0e701e5; Release v1.0.0·기존 DOI 10.5281/zenodo.25713266 무변경, v1.4.0 Release·Zenodo 없음):** 챗지피티 95모델 독립 통계감사(2026-12-29 20:33 KST)의 정정 ①과 S2/S3 대조 설계를 반영해 저녁 AF3 5작업 × 5모델 = 25모델 추가(전부 template-free, `has_clash = 0.0` 25/25): 이염기 보존 대조 **S2** `AUAUAUCGUUACCUC`·**S3** `AUAUUAUCGUACCUC` × A0A0E0RS31·I1RW29(seed 186001) 4작업 + **I1RW29×shufRNA seed 186003** 1작업. A0A0E0RS31에서는 모든 대조가 native보다 높다(ΔipTM +0.200~+0.320; S3 25/25 교차쌍, 삭제 민감도 +0.305~+0.360). **정정 ①:** I1RW29 native seed 186003 중앙값 0.430 vs 신규 shufRNA 0.420 → ΔipTM **−0.010**(평균 +0.004; −0.040~+0.030) — 사실상 동률(**부분 재현**). S2/S3는 UCGU·UACC를 새로 만들고 CGU를 보존(12/12, 660/660)하며 S3에는 내부 3-bp 줄기(U2–A11·A3–U10·U4–G9)가 있다 — **AUACGUU 전체 모티프 필요성 대조군**에 한정. 자유 RNA ViennaRNA 2.8.0(37°C): MFE 0.00 전부, 완전 비결합 99.01/98.14/96.61/97.30%, 3쌍 줄기 0.6455%(shuf 말단)·1.2189%(S3 내부) — 외부 감사(0.646%/1.219%)와 일치. 국소 <2.0 Å 중첩 22/25 모델·137쌍(41쌍 <1.5 Å, 최소 0.46 Å). 추론적 p-값 없음; v1.2.0·v1.3.0 수치 무변경; 그림 5·Supplement S2·부록 E 추가. **v1.3.0 보충 (2026-12-29 13:30 KST; GitHub main에 fast-forward 반영 e99a281; Release v1.0.0·기존 DOI 10.5281/zenodo.25713266 무변경, v1.3.0 Release·Zenodo 없음):** 2026-12-29 AF3 2×2 요인설계 5작업 × 5모델 = 25모델 추가(전부 template-free, `has_clash = 0.0` 25/25) — A0A0E0RS31×native 186003 · A0A0E0RS31×shufRNA 186001·186003 · I1RW29×native 186001 · I1RW29×shufRNA 186001로 미실행 4번째 칸(I1RW29×shufRNA)과 교차 seed를 완성; 중앙값 ipTM shufRNA 우세(A0A0E0RS31 0.46 vs 0.24; I1RW29 0.47 vs 0.40), 5×5 교차쌍 23/25·24/25·21/25, seed 186001 DiD +0.160(625조합 +0.050~+0.205, 625/625 양성); 단일 shufRNA 말단 3-bp WC 역상보(C1–G15·A2–U14·U3–A13; 50,400/3,153,150 = 1.60%, 사후 빈도)와 국소 <2.0 Å 중첩 23/25·154쌍(최소 0.30 Å) 명시; 추론적 p-값 없음; v1.2.0 코어 15모델 수치 무변경; 그림 4·Supplement S1·부록 D 추가. **v1.2.0 교정 (2026-12-29 13:30 KST; GitHub main 반영 2011dc47; Release v1.0.0·기존 DOI 10.5281/zenodo.25713266 무변경, v1.2.0 Release·Zenodo 없음):** fig2·fig3를 중립적 계면 예측 신뢰도·전역 충돌 임계치 용어로 재생성하고 `MANUSCRIPT_KO.pdf`를 새 그림으로 재빌드; 원 난제의 한계와 이 감사가 시험할 수 있는 범위를 분리; 17/29 방향성 분해(paralog 우세 14 · native 우세 2 [DUF 도메인 pLDDT, <2.0 Å 겹침 수] · 무방향 1)와 12/12 shuf-vs-paralog 부분집합 강조; `fraction_disordered`를 0.53 9모델 · 0.54 1모델(shufRNA m3)로 정정; ranking은 top·median·mean을 나란히 보고(paralog 3위/2위/동률); CEF74056.1을 9 CDS exon, 총 CDS 1,278 nt, 전체 범위 6,119,917–6,121,664로 정정; DUF6590 한정 겹침 제거 접촉 민감도 추가; 코드·패키지 재현성 버그 수정; 교차 seed 후속 실험을 대기(pending, 미실행)→v1.3.0에서 실행 완료. v1.0.0 공개 기록의 과학 수치 자체는 그대로다. `MANUSCRIPT.md`·`README.md`·`CHANGELOG.md`·`CITATION.cff`·`NOTICE.md`·`docs/`·`results/`·`figures/`·`MANUSCRIPT_KO.pdf` 모두 v1.3.0 기준으로 갱신(모든 문서·PDF 페이지 `업데이트: 2026-12-29 13:30 KST`). **v1.4.0 보충(2026-12-29 21:47 KST)**에서 `MANUSCRIPT.md`(Supplement S2·Appendix E)·`MANUSCRIPT_KO.pdf`(25쪽; 보충 S2·그림 5·부록 E)·`README.md`·`CHANGELOG.md`·`NOTICE.md`·`CITATION.cff`·`LICENSE`·`LICENSE-DATA`·`docs/`·`inputs/v140/`·`results/v140_*`·`figures/fig5_*`·`scripts/10–11`을 갱신(모든 문서·PDF 페이지 `업데이트: 2026-12-29 21:47 KST`).
**동반 방법론 프리프린트:** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI [10.5281/zenodo.25705161](https://doi.org/10.5281/zenodo.25705161)).
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음.
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) (25쪽) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`results/summary_metrics.json`](results/summary_metrics.json) (+ `results/v130_2x2_summary.json`, `results/v140_controls_summary.json`)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**Claude Conjecture #186** (*Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, released 2026-12-17T16:20:51Z, <https://conjectures.claude.com/genome-gazing/186>, status conjecture/Open, `content_sha256 21c08e1e…9fe3`)에 대한 **독립 컴퓨테이션 감사**다. 원문은 일부 사상균에서 7-nt 모티프 **AU|ACGUU**의 두 번째 본드 절단과 상류 조각의 원형화를 제안하고, 약하게 **DUF6590** (Pfam PF20233, 서열특이 endoribonuclease MazF 유사 fold로 *예측*)을 절단 효소 후보로 지목한다. 원문은 RNA-seq 원형 junction(원문: *F. graminearum* 1,181개/221자리, *N. crassa* 406, *T. reesei* 278, *F. asiaticum* 246; ±9 nt 대조 1–2), *Clonostachys* 5′-end(87/204 자리, 43%), ortholog 보존(248 vs 52.8), genus 수(31/54), *Clonostachys* DUF6590 mRNA 자체의 5′-end peak(756 reads)를 보고하나 **구조 모델은 없다**.

1. **1단계 — 서열·좌표·기록 범위** (`docs/sequence_provenance_2026-12-28.md`, `docs/prior_audit_scope_2026-12-28.md`, 스냅샷 `data/`):
   - *F. graminearum* PH-1 **A0A0E0RS31** (425 aa; FGRAMPH1_01T04499; HG970332.2 complement; CDS CEF74056.1: 9 exon, 총 CDS 1,278 nt, 전체 범위 6,119,917–6,121,664 [첫 exon 6,119,917..6,120,253 = 337 nt]; DUF6590 259–403): stop codon **6,119,917–6,119,919**, DNA 모티프 **ATACGTT**(RNA AUACGUU)는 minus 가닥 **6,119,823–6,119,817** — stop codon 끝과 모티프 시작 사이 **93 nt** (모티프 시작 = stop 이후 **94번째 염기**). 15-nt 창 6,119,827–6,119,813 = **`AUAUAUACGUUCCUC`** (5′ flank AUAU + **AUACGUU** nt 5–11 + 3′ flank CCUC; 절단 본드 U6\|A7 = U2\|A3).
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

**이 감사가 판정할 수 없는 것 (원 난제의 한계와 감사 범위 분리):** (a) DUF6590의 실제 nuclease 활성, (b) AUACGUU 염기서열 특이성, (c) 자기 전사체(self-transcript) 선호, (d) circRNA 생합성 기전, (e) I1RW29 결합 친화도 우위. 이 감사는 **세 단일-seed 입력 사이의 AF3 예측 신뢰도 차이만** 보고한다.

**계획된 후속 실험 (대기 — 아직 실행 안 함):** 기존 Native·Paralog 입력의 교차 seed 반복(2회 AF3 shot, 2026-12-29 09:00 KST 예정)으로 seed 분산과 단백질 고유 차이를 분리한 뒤 1-nt 교체·길이 절단을 시도한다.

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
- **역전 2 (native vs paralog):** 모티프 부재 paralog I1RW29 + native RNA가 **PAE A→B 최소 25/25 교차쌍 완전 범위 분리**(5.6–8.5 vs 8.6–15.9 Å; 단측 정확 순열확률 1/252 if exchangeable; 탐색적 기술, 독립 검증 횟수 아님), **접촉 <3.5 Å 완전 분리 25/25**(108–201 vs 31–87), **2.0–3.5 Å 접촉 98–177 vs 31–83 완전 분리 25/25**(<2.0 Å 비물리적 쌍 제외), PAE 중앙값 −10 Å, pTM 0.57–0.59 vs 0.44, Cα pLDDT 25/25. 비교 29개 지표 중 **17개 완전 5-vs-5 범위 분리 — paralog 우세 14, native 우세 2(DUF 도메인 pLDDT, <2.0 Å 겹침 수), 무방향 1(`fraction_disordered`)**. **shuf-vs-paralog를 분리하는 12/12 지표는 이 17개 지표의 진부분집합**이어서, 이 분리는 RNA 모티프 동일성보다 단백질 고유 차이를 시사한다. DUF6590 한정 2.0–3.5 Å 접촉은 native 31–59(중앙값 34), shufRNA 0–113(85), paralog 66–116(83) — native–paralog 분리는 유지되나 shufRNA–paralog 중앙값은 뒤집히고(85 vs 83), <2.0 Å 겹침이 있는 모델을 제외하면 paralog 모델은 0개가 남는다(3 native, 2 shufRNA). **이는 AF3 계면 예측 신뢰도 차이일 뿐 실제 결합 강도·친화도 우위 주장은 철회/유보한다(AF3는 결합·친화도를 측정하지 않음).**
- 비교: `native_vs_shuf` 완전 분리 0/29 · `native_vs_paralog` 17/29 (paralog 우세 14 · native 우세 2 · 무방향 1) · `shuf_vs_paralog` 12/29 (paralog 우세 10 · shufRNA 우세 1 · 무방향 1; 12/12 모두 17개의 부분집합). 이 수치들은 탐색적 기술 분리이며 독립 검증 횟수가 아니다.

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
- **DUF6590 한정 겹침 제거 민감도(2.0–3.5 Å):** native 31–59(중앙값 34; 평균 38.6), shufRNA 0–113(85; 74.6), paralog 66–116(83; 90.2; 모델별 66, 108, 116, 83, 78). native–paralog 분리 유지(paralog 최소 66 > native 최대 59), **shufRNA–paralog 중앙값은 뒤집힘(85 vs 83)**(전체 접촉 중앙값은 paralog 154 vs shufRNA 85). **<2.0 Å 겹침이 있는 모델을 제외하면 paralog 모델은 0개**(native 3, shufRNA 2) — 겹치는 쌍을 산술적으로 제거하는 것은 나머지 좌표의 물리적 타당성을 확립하지 못한다.

### 2.3 `ranking_score`–계면 지표 불일치 — top/median/mean 요약을 나란히 보고(공식 산식상 예상, 알고리즘 결함 아님)

| 조건 | m0 | m1 | m2 | m3 | m4 | 최고 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| native | 0.69 | 0.55 | 0.54 | 0.52 | 0.51 | 0.69 |
| shufRNA | **0.72** | 0.69 | 0.67 | 0.61 | 0.50 | **0.72** |
| paralog | 0.60 | 0.60 | 0.57 | 0.53 | 0.50 | 0.60 |

- **조건 요약 3종을 나란히 비교(선택 편향 방지):** 최고 모델 기준 `shuf 0.72 > native 0.69 > paralog 0.60`(paralog **3위**), 중앙값 기준 `shuf 0.67 > paralog 0.57 > native 0.54`(paralog **2위**), 평균 기준 `shuf 0.638 > native 0.562 ≈ paralog 0.560`(차이 **0.002**). 따라서 “모든 모델에서 보편적 순위 역전”으로 일반화하지 않는다.
- 원인은 `fraction_disordered`: **A0A0E0RS31 10모델 중 9모델 0.53, 1모델(shufRNA m3) 0.54** vs I1RW29 5모델 0.20–0.23.
- 15개 요약 전부에서 공식 AF3 산식 **`ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`**(여기서 has_clash=0)가 성립(최대 |잔차| 0.007, 소수 2자리 입력) — +0.5·fd 항이 425-aa 모델에 ≈+0.15–0.17 이점을 주어 paralog의 더 높은 ipTM·더 낮은 PAE·더 많은 접촉을 상쇄한다(최고 모델 기준 paralog 3위, 중앙값 기준 2위, 평균 기준 native와 0.002 차 동률). 이는 순위 점수와 계면 지표 간 불일치이며 알고리즘 결함이 아니다.

### 2.4 접촉 토폴로지 (보조 관찰)

- native 15-mer의 AUACGUU는 nt 5–11, 절단 본드 부위는 nt 6–7. <3.5 Å 접촉 중 native의 nt 5–11 접촉 중앙값 2쌍(0–56), paralog의 nt 5–11 접촉 중앙값 96쌍(85–158); 절단 본드 nt 6–7 접촉 paralog 35–78쌍 (5/5) vs native 중앙값 0 (1/5). 셔플 RNA는 서열이 달라 nt 5–11은 위치 창일 뿐.
- DUF6590은 안정 core(pLDDT 92.8–93.1 [425 aa], 90.9–91.8 [I1RW29])이고 A0A0E0RS31 나머지는 저신뢰(50.0–51.4). native 접촉은 DUF 안(평균 40쌍 vs 밖 5쌍), paralog은 DUF 안 96 + 밖 55쌍.

### 2.5 그림 3장 (300 dpi PNG + PDF)

- **그림 1** `figures/fig1_design_and_sequence.png` — HG970332.2 서열 유래·15-nt RNA 설계, 단백질 구조(DUF6590·disordered·paralog), AF3 입력 4종, 검증 요약.
- **그림 2** `figures/fig2_double_reversal_15models.png` — 15모델 산점+범위 4패널: ipTM · min PAE A→B · RNA pLDDT · <3.5 Å 접촉.
- **그림 3** `figures/fig3_clash_and_ranking_trap.png` — `has_clash = 0.0` vs <2.0 Å 국소 겹침(A), `ranking_score`–계면 지표 불일치(B), +0.5·fraction_disordered 분해(C).

### 2.6 v1.3.0 보충 — AF3 2×2 요인설계 후속 25모델 (2026-12-29, 전부 template-free)

2026-12-29 AF3 5작업 × 5모델 = **25모델**을 추가해 2단백질 × 2RNA 2×2 요인설계의 4번째 칸(I1RW29 × shufRNA)과 교차 seed를 완성했다(입력 `inputs/v130/`, 데이터 `results/summary_metrics.json → v13_2x2_supplement`·`results/v130_2x2_summary.json`·`results/v130_models_25.csv`, 그림 4 `figures/fig4_v130_2x2_25models.png`).

| 작업 (seed) | ipTM 중앙값 (범위) | min PAE A→B Å 중앙값 (full; summary) | RNA pLDDT 중앙값 | 2.0–3.5 Å 접촉 중앙값 | ranking 중앙값 |
| --- | ---: | ---: | ---: | ---: | ---: |
| a0a_native_186003 (186003) | 0.24 (0.18–0.32) | 14.2 (14.15) | 28.2 | 63 | 0.55 |
| a0a_shuf_186001 (186001) | 0.46 (0.28–0.52) | 9.2 (9.18) | 36.4 | 76 | 0.72 |
| a0a_shuf_186003 (186003) | 0.46 (0.31–0.59) | 9.1 (9.12) | 37.1 | 99 | 0.72 |
| i1_native_186001 (186001) | 0.40 (0.30–0.44) | 7.7 (7.72) | 32.5 | 104 | 0.55 |
| i1_shuf_186001 (186001) | 0.47 (0.33–0.58) | 5.1 (5.10) | 38.3 | 103 | 0.60 |

- **5×5 교차쌍 (v1.2.0 + v1.3.0 병합, ipTM):** A0A0E0RS31/186001 native 0.230 vs shufRNA 0.460 (**+0.230**, 23/25 쌍 shufRNA 우위); A0A0E0RS31/186003 0.240 vs 0.460 (**+0.220**, 24/25); I1RW29/186001 0.400 vs 0.470 (**+0.070**, 21/25); I1RW29/186003 native 0.430 vs shufRNA 미실행.
- **seed 186001 상호작용 (DiD):** (0.460−0.230)−(0.470−0.400) = **+0.160**; 네 조건 1모델씩 제외 5⁴ = 625조합 범위 **+0.050 ~ +0.205**, 625/625 양성.
- **숨은 셔플 편향 후보:** `CAUUCUAAUCUCAUG`는 말단 3-bp Watson–Crick 역상보(C1–G15, A2–U14, U3–A13; 동일 조성 3,153,150개 중 50,400개 = **1.60%**, 사후 특징 빈도이며 유의확률 아님)가 있어 3-bp 말단 줄기(헤어핀 유사 자기구조)를 형성할 수 있다(native는 없음). 따라서 shufRNA 우위는 서열 특이성 기각이 아니라 shufRNA 자기구조 효과일 가능성을 배제하지 않는다.
- **국소 <2.0 Å 중첩:** `has_clash = 0.0` 25/25이지만 23/25 모델에 **154쌍**(49쌍 <1.5 Å; 최소 0.30 Å, i1_shuf m1 240 LYS NZ–nt8 A OP1)의 국소 중첩.
- **ranking:** 25개 전부 공식 산식으로 재현(최대 |잔차| 0.008); `ranking_score`는 0.8·ipTM을 포함하므로 독립 검증이 아니다. 최고 ranking은 a0a_shuf_186003 m0 0.83.
- **해석(권장 문구):** «시험한 단백질 및 RNA 조건에서 AUACGUU 모티프에 대한 선택적 인식을 지지하는 AF3 계면 신뢰도 우위는 관찰되지 않았으며, 조성 보존 셔플에서 오히려 높은 신뢰도가 반복 관찰되었다. 생물학적 특이 인식 자체를 기각하는 단계는 아니다.»
- **한계:** 작업당 seed 1개(의사반복), 2×2 seed 배분 불균형(2/3/2/1), 단일 shufRNA, 15-nt RNA, 추론적 p-값 없음, AF3는 결합·친화도 측정 아님; GitHub main v1.4.0 공개(Release v1.0.0·기존 DOI 유지).

### 2.7 v1.4.0 보충 — 이염기 보존 S2/S3 대조 RNA와 I1RW29×shufRNA seed 186003 (2026-12-29 저녁, 5작업 × 5모델 = 25모델, 전부 template-free)

- **S2/S3 대조 서열:** S2 `AUAUAUCGUUACCUC`, S3 `AUAUUAUCGUACCUC` — native와 단일염기 조성(A4 U6 C4 G1)·**이염기 빈도** 동일, 양쪽 4-nt 말단(AUAU/CCUC) 보존, AUACGUU 제거(최소 불일치 3), native와 4자리 차이, 말단 3-bp 역상보 없음. 제약 공간 전수 열거 660→12→3→2 = 정확히 S2·S3.
- **숨은 편향:** S2·S3 모두 UCGU·UACC를 새로 만들고 CGU를 보존(제약 만족 12/12, 660/660); S2는 CGUU도 보존; S3에 내부 3-bp 줄기 후보(U2–A11·A3–U10·U4–G9 wobble). → **AUACGUU 전체 모티프 필요성 대조군**에 한정.
- **효과 크기(작업 중앙값 ipTM, seed 일치 native 대비):** A0A0E0RS31 shufRNA 186001 +0.230(23/25) · 186003 +0.220(24/25) · **S2 +0.200(23/25)** · **S3 +0.320(25/25; 삭제 민감도 +0.305~+0.360)**; I1RW29 shufRNA 186001 +0.070(21/25) · **shufRNA 186003 −0.010(14/25; native 0.430 vs shufRNA 0.420, 평균 +0.004, LOO −0.040~+0.030)** · S2 +0.140(22/25) · S3 +0.040(22/25).
- **정정 ①:** 기존 v1.2.0 `paralog`(I1RW29×native seed 186003) 중앙값 0.430 — 신규 shufRNA 0.420은 사실상 동률 → I1RW29 역전은 **부분 재현**.
- **DiD(단백질 차이, 625조합 LOO):** shuf 186001 +0.160(625/625) · shuf 186003 +0.230(625/625) · S2 +0.060(535/625) · S3 +0.280(625/625).
- **자유 RNA 2차구조(ViennaRNA 2.8.0, 37°C, 로컬):** MFE 0.00 전부, 완전 비결합 native 99.01% · shuf 98.14% · S2 96.61% · S3 97.30%, 3쌍 줄기 shuf 말단 0.6455% · S3 내부 1.2189% (외부 감사 0.646% / 1.219%와 일치).
- **국소 <2.0 Å 중첩:** `has_clash = 0.0` 25/25이지만 **22/25 모델·137쌍**(41쌍 <1.5 Å; 최소 0.46 Å).
- **그림 5** `figures/fig5_v140_dinuc_controls.png` · 입력 `inputs/v140/` · 데이터 `results/v140_*`·`summary_metrics.json → v14_dinuc_controls_supplement` · 보충 S2·부록 E.

### 2.8 v1.5.0 보충 — 2×2×2 seed-186003 완성 (2026-12-30, 4작업 × 5모델 = 20 신규 모델, 전부 template-free; 전체 85 고유 모델)

- **무엇을 실행했나:** 이염기 보존 대조 S2 `AUAUAUCGUUACCUC`·S3 `AUAUUAUCGUACCUC`를 두 단백질(A0A0E0RS31·I1RW29)에 **seed 186003**으로 4작업 × 5모델 = **20 신규 모델**(`a0a_s2_186003`, `a0a_s3_186003`, `i1_s2_186003`, `i1_s3_186003`). 원시 zip 4종(`attachments/2026-12-30/fold_conj186_*.zip`)을 멤버 바이트 단위로 깨끗하게 추출·검증(각 19파일, zip SHA-256 기록; 무관한 #135 폴더 `5_135_*`·`6_135_*`는 미접촉) → `tmp/af3_2026-12-30/{1_186_A0A_S2_186003, 2_186_A0A_S3_186003, 3_186_I1RW29_S2_186003, 4_186_I1RW29_S3_186003}/`. 입력 `inputs/v150/`(4 JSON, 제출 `job_request.json`과 객체 동일). **20/20 template-free**(`useStructureTemplate: false`, `_ma_template` 0행), **`has_clash = 0.0` 20/20**, 체인 순서 A=단백질(425/364 aa)·B=15-nt RNA(재배치 없음).
- **2×2×2 코어 완성:** 단백질 {A0A0E0RS31, I1RW29} × RNA {S2, S3} × seed {186001, 186003} = 8세포 × 5 = **40모델**. 패키지 전체 = 65 기존(v1.2.0 15 + v1.3.0 25 + v1.4.0 25) + 20 신규 = **85 고유 모델**(17작업 × 5): 40(코어) + 20(seed 일치 native 참조 4작업) + 25(shufRNA·이전 대조 5작업).
- **작업별 중앙값(신규 4작업):** ipTM A·D2-3 **0.42** · A·D3-3 **0.64** · I·D2-3 **0.52** · I·D3-3 **0.47**; PAE A→B 요약 중앙값 7.08 / 3.91 / 5.24 / 5.82 Å(B→A 요약 중앙값 8.68 / 4.57 / 5.39 / 6.18 Å, 별도 보고); ranking 중앙값 0.69 / 0.87 / 0.64 / 0.58.
- **seed 일치 native 대비(8비교):** A0A0E0RS31 S2 186001 **+0.200**(23/25), 186003 **+0.180**(20/25); S3 186001 **+0.320**(25/25), 186003 **+0.400**(25/25); I1RW29 S2 **+0.140**(22/25), **+0.090**(20/25); S3 **+0.040**(22/25), **+0.040**(18/25). ΔPAE A→B(요약) −8.32 / −10.36 / −2.04 / −1.63 Å(186001), −7.07 / −10.24 / −1.98 / −1.40 Å(186003). 200/200 LOO 조합 ΔipTM 양성·ΔPAE 음성. 교차쌍 25쌍은 10모델 재사용 — 25 독립 관측 아님.
- **핵심 — 단백질 의존적 `S3 − S2` 순위 역전(두 seed 모두):** S3 − S2 = **+0.120**(186001)·**+0.220**(186003) in A0A0E0RS31, **−0.100**·**−0.050** in I1RW29. **DiD** `((A_S3 − A_S2) − (I_S3 − I_S2))`: 186001 **+0.220**(625 LOO +0.150~+0.280, 625/625 > 0; PAE DiD −2.45 Å, 625/625 < 0), 186003 **+0.270**(625 LOO +0.250~+0.350, 625/625 > 0; PAE DiD −3.75 Å, 625/625 < 0).
- **자기반증 — seed 강화 주장 기각:** 점추정 0.22 → 0.27(+0.05)은 5⁸ = **390,625** 단일 삭제 조합 검사에서 최소 **−0.030**, 최대 **+0.200**, 양성 **379,985**, 동률 **2,560**, 음성 **8,080**(소수 3자리 반올림) → "seed 사이에 상호작용이 강화되었다"는 주장은 기각한다.
- **native 참조 DiD:** S2 186001 **+0.060**(535/625 > 0, 12 동률, 78 < 0 — 완전 분리 아님), 186003 **+0.090**(625/625); S3 186001 **+0.280**(625/625), 186003 **+0.360**(625/625).
- **숨은 혼란 열거 재검증:** 660 → 12 → 3 → 2 = 정확히 S2·S3; CGU 660/660(12/12) 보존; UCGU·UACC 3/3 강제; S3 내부 3-bp 줄기(U2–A11·A3–U10·U4–G9; 기존 ViennaRNA 1.2189% — 인용, 재실행 안 함). 허용 vs 금지 주장 표·상한 결론(영문)은 `MANUSCRIPT.md` Supplement S3·`docs/v150_2x2x2_supplement_2026-12-30.md`.
- **국소 <2.0 Å 중첩:** `has_clash = 0.0` 20/20이지만 **18/20 모델·120쌍**(38쌍 <1.5 Å; 최소 0.61 Å, a0a_s2_186003 m4 279 SER OG – nt11 A C2). ranking_score 공식 산식 재현(최대 |잔차| 0.007).
- **그림 6** `figures/fig6_v150_2x2x2_reversal.png` · 입력 `inputs/v150/` · 데이터 `results/v150_*`·`summary_metrics.json → v15_2x2x2_supplement` · 보충 S3·부록 F.
- **상한 결론(정확한 영문):** "Across two AF3 seeds, the relative ranking of the dinucleotide-matched RNA controls S2 and S3 reversed between A0A0E0RS31 and I1RW29. The corresponding median pair-ipTM interaction contrasts were +0.22 and +0.27, remaining positive in all 625 single-deletion combinations per seed. These findings support a reproducible protein-dependent difference in predicted interface confidence. Sequence constraints and residual structural confounding preclude attribution to a specific recognition motif or biological binding preference."

### 2.9 v1.5.0 Supplement (2026-12-30): A0A0E0RS31 seed 186005 — 3-시드 통합 (2작업 × 5모델 = 10 신규 모델, 전부 template-free; 전체 95 고유 모델)

**업데이트: 2026-12-30 19:56 KST** · GitHub main 반영 (Release v1.0.0·Zenodo DOI 10.5281/zenodo.25713266 무변경)

- **무엇을 실행했나:** 독립 재현 시드 **186005**로 이염기 보존 대조 RNA **S2** `AUAUAUCGUUACCUC` · **S3** `AUAUUAUCGUACCUC`를 **A0A0E0RS31**에만 적용한 2작업 × 5모델 = **10 신규 모델**(`a0a_s2_186005`, `a0a_s3_186005`). 원시 zip 2종(`attachments/2026-12-30/fold_conj186_a0a0e0rs31_{s2,s3}_seed186005-*.zip`) 멤버 19파일 바이트 일치 검증(zip SHA-256: S2 `bf8a5d3c…c037a`, S3 `873779d2…f2875`) → `tmp/af3_2026-12-30_eve/{1_s2_186005, 2_s3_186005}/`. 입력 `inputs/v150_186005/`(2 JSON, 제출 `job_request.json`과 객체 동일). **10/10 template-free**(`useStructureTemplate: false`, `_ma_template` 0행), **`has_clash = 0.0` 10/10**(5/5 clash-free each), 체인 A = 단백질(425 aa)·B = 15-nt RNA(재배치 없음). AF3 원시 출력은 재배포하지 않는다.
- **3-시드 통합 표 (A0A0E0RS31, S3 − S2; 중앙값 ipTM):**

| seed | native | S2 | S3 | Δ(S3 − S2) |
| --- | --- | --- | --- | --- |
| 186001 | 0.230 | 0.430 | 0.550 | +0.120 |
| 186003 | 0.240 | 0.420 | 0.640 | +0.220 |
| 186005 | — (미실행) | **0.320** (0.270–0.470; PAE 8.20 Å) | **0.630** (0.560–0.740; PAE 3.80 Å) | **+0.310** |

  - PAE = full-data `pae_min_A_to_B` 중앙값(Å); 요약 `chain_pair_pae_min[0][1]` 중앙값은 186005 S2 8.17 Å · S3 3.79 Å. 186001·186003 값은 기존 저장소 CSV(`v140_models_25.csv`·`v150_models_20.csv`·`v130_models_25.csv`·`models_15.csv`)에서 다시 읽어 assert했다.
  - 비교 단백질 **I1RW29는 반대 부호**: 186001 S2 0.540 · S3 0.440 → Δ **−0.100**; 186003 S2 0.520 · S3 0.470 → Δ **−0.050**.
- **seed 186005 10모델 (전부 template-free, `has_clash = 0.0` 5/5 clash-free each):**

| RNA | model | ipTM | pTM | ranking_score | has_clash | PAE A→B min (Å) |
| --- | --- | --- | --- | --- | --- | --- |
| S2 | 0 | 0.47 | 0.44 | 0.73 | 0.0 | 6.20 |
| S2 | 1 | 0.42 | 0.44 | 0.69 | 0.0 | 7.40 |
| S2 | 2 | 0.32 | 0.44 | 0.61 | 0.0 | 8.20 |
| S2 | 3 | 0.28 | 0.44 | 0.58 | 0.0 | 8.20 |
| S2 | 4 | 0.27 | 0.44 | 0.57 | 0.0 | 11.30 |
| S3 | 0 | 0.74 | 0.45 | 0.93 | 0.0 | 2.70 |
| S3 | 1 | 0.67 | 0.45 | 0.90 | 0.0 | 2.90 |
| S3 | 2 | 0.63 | 0.45 | 0.87 | 0.0 | 3.80 |
| S3 | 3 | 0.56 | 0.45 | 0.81 | 0.0 | 4.20 |
| S3 | 4 | 0.58 | 0.45 | 0.81 | 0.0 | 4.30 |

  - PAE A→B min = full-data `pae_min_A_to_B`; 요약 필드 값은 CSV `pair_pae_min_AB_summary` 열에 별도 기록. 중앙값 ipTM S2 0.320 · S3 0.630; ranking 중앙값 0.61 · 0.87.
  - **S3 고유 `G·U wobble` 3-bp 줄기 후보 코드 검증:** 자유 15-nt RNA에서 연속 염기쌍 ≥3개·고리 ≥3 nt 헤어핀 줄기를 전수 열거하면 **S2 0개, S3 1개** — `U2–A11` (U–A) · `A3–U10` (A–U) · `U4–G9` (G–U wobble), 고리 4 nt (nt 5–8: U A U C). `U4–G9` wobble 쌍이 있어야만 성립(Watson–Crick만 허용하면 S3도 0개). 기존 ViennaRNA 자유 RNA 확률 1.2189%는 v1.4.0 계산 인용.
  - 국소 <2.0 Å 원자 중첩: `has_clash = 0.0` 10/10이지만 **9/10 모델·30쌍**(4모델·5쌍 <1.5 Å; 최소 0.83 Å, a0a_s2_186005 m0 328 GLY O – nt8 G OP1).
- **승인된 한 줄 결론:** "A0A0E0RS31에서 단일염기·이염기 조성과 양측 말단을 보존한 두 RNA 대조군 간 AF3 중앙 ipTM 차이(S3 > S2, Δ=+0.120~+0.310)가 세 시드에서 일관되게 재현되었으나, 이러한 차이의 구조적 원인과 생물학적 서열 특이성은 확립되지 않았다."
- **English:** "In A0A0E0RS31, the AF3 median ipTM difference between the two RNA controls that preserve single-nucleotide and dinucleotide composition and both termini (S3 > S2, Δ=+0.120 to +0.310) was consistently reproduced across three seeds; however, the structural cause of this difference and its biological sequence specificity were not established."
- **명시적 한계·비주장:**
  - **의사반복:** 작업당 5모델은 한 시드의 확산 표본 5개 — 실질 **n = 3 시드**(186005 native 미실행); 3/3 양성에 대한 정확 양측 부호검정 **p = 0.25**(유의하지 않음); 그 밖의 추론적 통계 없음.
  - **격차 확대의 원인:** 186005 격차(+0.310)가 186003(+0.220)보다 넓은 것은 **S2 하락**(0.420 → 0.320, −0.100)이 주도했고 S3는 안정(0.640 → 0.630, −0.010)이었다. «S3 효과 강화» 주장 금지.
  - **ipTM 0.6–0.8 회색 구간:** S3 중앙값 0.63은 AF3 저~중 신뢰도 회색 구간; `ranking_score`는 0.8·ipTM을 포함하므로 독립 증거가 아니다.
  - **S3 고유 G·U wobble 3-bp 줄기 후보**(U2–A11·A3–U10·U4–G9)는 통제되지 않은 교란으로 남는다.
  - **I1RW29는 반대 부호**(−0.100, −0.050).
  - **금지 주장:** 결합 친화도, 새 모티프 발견, DUF6590 촉매 활성, 원 #186 가설의 반증. 습식 실험 없음, 동료심사 전.
- **파일:** `results/v150_seed186005_summary.json` · `v150_seed186005_models_10.csv` (10행) · `v150_seed186005_clashes_10.csv` (30행) · `v150_seed186005_clashes_summary_10.csv` · `v150_seed186005_contacts_per_nucleotide_10.csv` (150행) · `inputs/v150_186005/` · `docs/v150_seed186005_supplement_2026-12-30.md` · `scripts/14_analyze_v150_seed186005.py`.

---

## 3. 정직한 자기반증·한계 (핵심)

1. **단일 seed(의사반복)** — 조건당 seed 1개, 5모델 = 한 seed의 확산 표본 5개(실질 n=1/조건); 조건 효과와 seed 효과 분리 불가; 완전 분리 시 정확 순열확률 1/252는 교환가능성 가정의 기술 통계이며, 5/5·25/25·17/29는 독립 검증 횟수가 아닌 탐색적 기술 분리다.
2. **짧은 RNA** — 15 nt(4-nt flank); 원문 모티프는 7 nt(AU|ACGUU); 더 긴 RNA·구조 문맥이면 달라질 수 있음.
3. **단백질 단독 apo · RNA 단독 · 두 번째 seed(예정) · 1ntmutRNA 없음** — 1nt 변이 대조(seed 186004)는 NOT EXECUTED; 기존 Native·Paralog 입력의 교차 seed 반복(2회 AF3 shot, 2026-12-29 09:00 KST)은 **대기(pending), 아직 실행 안 함**.
4. **원문 RNA-seq 통계 미재계산** — junction 1,181/406/278/246, 87/204, 248 vs 52.8, 31/54 등은 배경 인용만.
5. **선행 감사 검색은 범위 한정** — 5차 스카우팅 인덱스; GitHub code 401 미확인; 우선권 아님.
6. **paralog 정의** — I1RW29는 같은 게놈 두 번째 DUF6590/PF20233 복사본이지만 먼 친척(16.2% / 23.6%); gene-swap 대조.
7. **AF3는 친화도·촉매를 측정하지 않음** — 음성 구조 판독은 난제를 반증하지 않음; AF3 신뢰도 지표는 계면 예측 신뢰도일 뿐 측정된 결합·친화도가 아님; 습식 없음; 동료심사 전; v1.2.0 교정(GitHub main 반영 2011dc47; Release v1.0.0·기존 DOI 유지).
8. **구조 예측만** — MazF-like 활성부위·절단 미시험; ‘MazF-like fold’는 원문 예측.

---

## 4. 파일 목록

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 원고 (Abstract·1–7장·부록 A–C + v1.3.0 Supplement S1·부록 D + v1.4.0 Supplement S2·부록 E + v1.5.0 Supplement S3·부록 F) |
| `MANUSCRIPT_KO.pdf` | 국문 완결 PDF (29쪽; 표지·문서정보표·버전 이력·헤더/푸터에 `업데이트: 2026-12-30 01:30 KST`; v1.3.0 보충 S1·그림 4·부록 D + v1.4.0 보충 S2·그림 5·부록 E + v1.5.0 보충 S3·그림 6·부록 F 포함) |
| `CHANGELOG.md` | 버전 이력 (v1.5.0 + seed 186005 addendum·v1.4.0·v1.3.0·v1.2.0·v1.1.0·v1.0.0) |
| `NOTICE.md`, `CITATION.cff`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md` | 감사 고지, 인용, 라이선스, AF3 약관 |
| `results/summary_metrics.json` | 단일 파생 수치 파일 (v1.2.0 15모델 + `v13_2x2_supplement` 25모델 + `v14_dinuc_controls_supplement` 25모델 + `v15_2x2x2_supplement` 20모델; 총 85 고유 모델) |
| `results/models_15.csv`, `results/clashes_15.csv` (78행), `results/clashes_summary_15.csv`, `results/contacts_per_nucleotide_15.csv` (225행) | v1.2.0 재현 CSV 4종 |
| `results/v130_2x2_summary.json`, `results/v130_models_25.csv` (25행), `results/v130_clashes_25.csv` (154행), `results/v130_clashes_summary_25.csv`, `results/v130_contacts_per_nucleotide_25.csv` (375행) | v1.3.0 보충 파생 데이터 |
| `results/v140_controls_summary.json`, `results/v140_models_25.csv` (25행), `results/v140_clashes_25.csv` (137행), `results/v140_clashes_summary_25.csv`, `results/v140_contacts_per_nucleotide_25.csv` (375행) | v1.4.0 보충 파생 데이터 |
| `results/v150_2x2x2_summary.json`, `results/v150_models_20.csv` (20행), `results/v150_clashes_20.csv` (120행), `results/v150_clashes_summary_20.csv`, `results/v150_contacts_per_nucleotide_20.csv` (300행) | v1.5.0 보충 파생 데이터 |
| `results/v150_seed186005_summary.json`, `results/v150_seed186005_models_10.csv` (10행), `results/v150_seed186005_clashes_10.csv` (30행), `results/v150_seed186005_clashes_summary_10.csv`, `results/v150_seed186005_contacts_per_nucleotide_10.csv` (150행) | v1.5.0 보충 seed 186005 addendum 파생 데이터 |
| `results/sha256_manifest.txt` | 패키지 전 파일 SHA-256 (`.git`·manifest 제외) |
| `figures/fig1_design_and_sequence.{png,pdf}`, `fig2_double_reversal_15models.{png,pdf}`, `fig3_clash_and_ranking_trap.{png,pdf}`, `fig4_v130_2x2_25models.{png,pdf}`, `fig5_v140_dinuc_controls.{png,pdf}`, `fig6_v150_2x2x2_reversal.{png,pdf}` | 300 dpi 그림 6장 |
| `inputs/` · `inputs/not_executed/` · `inputs/v130/` · `inputs/v140/` · `inputs/v150/` · `inputs/v150_186005/` | v1.2.0 실행 3종 JSON + 메타·FASTA·`EXECUTION_STATUS.json` + 미실행 1ntmutRNA JSON + v1.3.0 입력 5종 JSON·`inputs_metadata_v130.json` + v1.4.0 입력 5종 JSON·`inputs_metadata_v140.json` + v1.5.0 입력 4종 JSON·`inputs_metadata_v150.json` + seed 186005 입력 2종 JSON·`inputs_metadata_v150_186005.json` |
| `data/` | 난제 페이지 스냅샷, UniProt 스냅샷 2종, HG970332/HG970333 하류 FASTA 창 2종 |
| `docs/` | 서열 provenance 노트, 선행 감사 범위 노트, v1.3.0 보충 노트, v1.4.0 보충 노트, v1.5.0 보충 노트 (`docs/v150_2x2x2_supplement_2026-12-30.md`), seed 186005 보충 노트 (`docs/v150_seed186005_supplement_2026-12-30.md`) |
| `scripts/` | 재현 스크립트 14종 + `README.md` |

---

## 5. 재현 방법

```bash
cd publish/conj186-auacguu-rna-audit
python3 scripts/01_analyze_15models.py --af3-root ../../research/conjecture-186
python3 scripts/02_make_fig1_design_and_sequence.py
python3 scripts/03_make_fig2_double_reversal.py
python3 scripts/04_make_fig3_clash_and_ranking_trap.py
python3 scripts/08_analyze_v130_2x2.py --af3-root ../../tmp/af3_today
python3 scripts/09_make_fig4_v130_2x2.py
python3 scripts/10_analyze_v140_controls.py --af3-root ../../tmp/af3_today_pm
python3 scripts/11_make_fig5_v140_dinuc_controls.py
python3 scripts/12_analyze_v150_2x2x2.py --af3-root ../../tmp/af3_2026-12-30 --zip-dir ../../attachments/2026-12-30
python3 scripts/13_make_fig6_v150_2x2x2_reversal.py
python3 scripts/14_analyze_v150_seed186005.py --af3-root ../../tmp/af3_2026-12-30_eve --zip-dir ../../attachments/2026-12-30
CONJ186_UPDATE_TS="2026-12-30 01:30 KST" python3 scripts/05_write_manuscript_md.py
CONJ186_UPDATE_TS="2026-12-30 01:30 KST" python3 scripts/06_build_ko_pdf.py
python3 scripts/07_verify_package.py --write-manifest
```

- `01_analyze_15models.py`는 `research/conjecture-186/af3_{nativeRNA,shufRNA,I1RW29_nativeRNA}` 원시 출력(`summary_confidences_*.json`, `full_data_*.json`, `model_*.cif`, `job_request.json`)을 직접 파싱·검증한다(템플릿 `_ma_template` 0, 체인 서열·토큰·원자 수 assert, 요약↔PAE 교차 확인, 서열 provenance 재유도).
- `08_analyze_v130_2x2.py`는 `tmp/af3_today/186_*` 원시 출력 5폴더(25모델)를 같은 함수로 재분석하고 `results/v130_*`와 `summary_metrics.json → v13_2x2_supplement`를 생성한다.
- `10_analyze_v140_controls.py`는 `tmp/af3_today_pm/186_*` 원시 출력 5폴더(25모델)를 같은 함수로 재분석하고 `results/v140_*`와 `summary_metrics.json → v14_dinuc_controls_supplement`를 생성한다(ViennaRNA 2.8.0 Python 모듈이 있으면 자유 RNA 2차구조도 로컬 계산).
- `12_analyze_v150_2x2x2.py`는 `attachments/2026-12-30/fold_conj186_*.zip` 4종을 멤버 바이트 단위로 깨끗하게 추출·검증하고(#135 폴더는 미접촉), `tmp/af3_2026-12-30/` 원시 출력 4폴더(20모델)를 같은 함수로 재분석해 `results/v150_*`와 `summary_metrics.json → v15_2x2x2_supplement`를 생성한다(2×2×2 8세포·625조합 LOO DiD·5⁸ = 390,625 단일 삭제 조합 검사·660→12→3→2 열거 재검증·허용 vs 금지 주장 표 포함).
- `14_analyze_v150_seed186005.py`는 seed 186005 zip 2종을 멤버 바이트 단위로 검증하고 `tmp/af3_2026-12-30_eve/` 원시 출력 2폴더(10모델)를 같은 함수로 재분석해 `results/v150_seed186005_*`를 생성하며, 기존 CSV 4종에서 3-시드 표를 재확인(assert)하고 S3 고유 G·U wobble 3-bp 줄기 후보를 전수 열거로 검증한다.
- 스크립트·수치·문서의 `업데이트` 시각은 `CONJ186_UPDATE_TS` 환경변수(v1.5.0 빌드 기본 `2026-12-30 01:30 KST`; seed 186005 addendum `2026-12-30 19:56 KST`)로 일괄 지정한다.

---

## 6. 검증·QA

`scripts/07_verify_package.py`가 패키지 무결성을 검사한다: 필수 파일, 그림 6장(300 dpi PNG + PDF), `results/summary_metrics.json` 내부 일관성(v1.2.0 15모델·3조건·`_ma_template` 0·`templates/` 0·체인 검증 15/15·clash 15/15 has_clash=0 vs 10/15 <2.0 Å·78쌍·27쌍 <1.5 Å·최소 0.76 Å·`ranking_score` 불일치·비교 29지표·완전 분리 0/17/12·방향성 분해 14/2/1·12/12 부분집합·`fraction_disordered` 0.53 9모델+0.54 1모델·DUF 한정 2.0–3.5 Å 접촉·CEF74056.1 1,278 nt/6,119,917–6,121,664 + **v1.3.0 보충 5작업·25모델·4번째 칸·`_ma_template` 0·25/25 has_clash=0·5×5 교차쌍 23/24/21·DiD +0.160·625조합 +0.050~+0.205·625/625 양성·말단 3-bp WC 역상보 50,400/3,153,150=1.60%·국소 <2.0 Å 23/25·154쌍·최소 0.30 Å·ranking 잔차 ≤0.01** + **v1.4.0 보충 5작업·25모델·`_ma_template` 0·25/25 has_clash=0·ipTM 중앙 0.43/0.55/0.54/0.44/0.42·S2/S3 열거 660/12/3/2·ΔipTM +0.230/+0.220/+0.200/+0.320/+0.070/−0.010/+0.140/+0.040·교차쌍 23/24/23/25/21/14/22/22·정정 ① 0.430 vs 0.420·DiD +0.160/+0.230/+0.060/+0.280·ViennaRNA 99.01/98.14/96.61/97.30%·줄기 0.6455%/1.2189%·국소 <2.0 Å 22/25·137쌍·41쌍 <1.5 Å·최소 0.46 Å·ranking 잔차 ≤0.01** + **v1.5.0 보충 4작업·20모델·전체 85 고유 모델·2×2×2 코어 40모델·`_ma_template` 0·20/20 has_clash=0·ipTM 중앙 0.42/0.64/0.52/0.47·S3 − S2 +0.120/+0.220/−0.100/−0.050·DiD +0.220/+0.270(625/625 양성)·PAE DiD −2.45/−3.75 Å(625/625 음성)·390,625조합 최소 −0.030·최대 +0.200·양성 379,985·동률 2,560·음성 8,080·native 참조 DiD 535/12/78·+0.090·+0.280·+0.360·열거 660/12/3/2·CGU 660/660·UCGU·UACC 3/3·국소 <2.0 Å 18/20·120쌍·38쌍 <1.5 Å·최소 0.61 Å·허용 vs 금지 주장 표·상한 결론**), `results/sha256_manifest.txt` 전 파일 일치, PDF 29쪽·스탬프·여백·글리프·금지 문자열, 재생성 fig2·fig3·fig4·fig5·fig6 PDF 텍스트의 금지 문구 0건, Supplement S1·S2·S3에 추론적 p-값 0건, 텍스트 파일의 금지 문자열·시크릿 패턴 0건, git 상태(branch main, 작업 트리 clean, remote 없음). **무결성 검증(sha256_manifest)은 파일 무결성만 뜻하며 과학적 타당성 검증과 별개다.**

---

## 7. 인용·참고

- **이 프리프린트 (v1.0.0):** Gilboda (@gilboda1), Ph.D. — *Independent computational audit of Claude Conjecture #186 — a fungal DUF6590 (MazF-like) candidate nuclease for the AU|ACGUU mRNA cleavage motif: a three-condition, 15-model AlphaFold 3 template-free test (native motif RNA vs composition-matched shuffled RNA vs motif-absent paralog I1RW29 exchange)*, Version 1.0.0, 2026-12-28, Zenodo record [25713266](https://zenodo.org/records/25713266), Version DOI [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266), Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265); GitHub Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit/releases/tag/v1.0.0).
- **동반 방법론 프리프린트 (같은 저자):** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI 10.5281/zenodo.25705161).
- Claude Conjecture #186: <https://conjectures.claude.com/genome-gazing/186> (Version 1, 2026-12-17T16:20:51Z).
- 1단계 서열 provenance: `docs/sequence_provenance_2026-12-28.md` · 선행 감사 범위: `docs/prior_audit_scope_2026-12-28.md`.

---

**업데이트: 2026-12-30 19:56 KST** · v1.5.0 보충(GitHub main 반영: 2×2×2 seed 186003 + seed 186005 addendum; 95 고유 모델; Release v1.0.0·기존 DOI 유지; 공개 기록 v1.0.0: Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · v1.2.0 코어 15모델·v1.3.0 25모델·v1.4.0 25모델 수치 무변경.
