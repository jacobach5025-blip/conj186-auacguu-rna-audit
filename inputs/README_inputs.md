# #186 A0A0E0RS31 DUF6590 × AU|ACGUU RNA — AlphaFold Server v3 입력 4종 (실행 3종 · 미실행 1종)

> **업데이트: 2026-12-28 22:45 KST**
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
