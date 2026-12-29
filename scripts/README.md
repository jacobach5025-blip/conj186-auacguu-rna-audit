# scripts/ — #186 로컬 프리프린트 패키지 재현 스크립트

**업데이트: 2026-12-29 21:30 KST** · Version 1.4.0 (local supplement; not pushed — GitHub main v1.3.0 (e99a281); published record v1.0.0: Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265)

실행 순서:

| # | 스크립트 | 입력 → 출력 |
| :-: | --- | --- |
| 01 | `01_analyze_15models.py` | `../../research/conjecture-186/af3_{nativeRNA,shufRNA,I1RW29_nativeRNA}/` 원시 AF3 출력 + `inputs/` + `data/` → `results/summary_metrics.json`(v1.2.0 코어), `results/models_15.csv`, `results/clashes_15.csv`, `results/clashes_summary_15.csv`, `results/contacts_per_nucleotide_15.csv` |
| 02 | `02_make_fig1_design_and_sequence.py` | `results/summary_metrics.json` → `figures/fig1_design_and_sequence.{png,pdf}` (HG970332.2 서열 유래·15-nt RNA 설계·단백질 구조·입력 패널·검증 요약) |
| 03 | `03_make_fig2_double_reversal.py` | → `figures/fig2_double_reversal_15models.{png,pdf}` (ipTM·min PAE A→B·RNA pLDDT·<3.5 Å 접촉 4패널 15모델 산점+범위) |
| 04 | `04_make_fig3_clash_and_ranking_trap.py` | → `figures/fig3_clash_and_ranking_trap.{png,pdf}` (has_clash 전역 임계치 vs 국소 중첩·ranking_score–계면 지표 불일치·+0.5·fd 분해) |
| 05 | `05_write_manuscript_md.py` | → `MANUSCRIPT.md` (v1.2.0 영문 원고 + v1.3.0 Supplement S1·부록 D + v1.4.0 Supplement S2·부록 E; JSON 앵커를 assert하고 회귀를 차단) |
| 06 | `06_build_ko_pdf.py` | → `MANUSCRIPT_KO.pdf` (국문 ReportLab 조판; 모든 페이지에 `업데이트: 2026-12-29 21:30 KST`; v1.3.0 보충 S1·그림 4·부록 D + v1.4.0 보충 S2·그림 5·부록 E 포함; 한국어 폰트 자동 탐색 + 시스템 폰트/CID 폴백) |
| 07 | `07_verify_package.py` | 패키지 무결성·PDF·금지 문자열·manifest·git 검사 (`--write-manifest`로 `results/sha256_manifest.txt` 재생성) |
| 08 | `08_analyze_v130_2x2.py` | `../../tmp/af3_today/186_{A0A_nat_186003,A0A_shuf_186001,A0A_shuf_186003,I1RW29_nat_186001,I1RW29_shuf_186001}/` 원시 출력 + `inputs/v130/` → `results/v130_2x2_summary.json`, `results/v130_models_25.csv`, `results/v130_clashes_25.csv`, `results/v130_clashes_summary_25.csv`, `results/v130_contacts_per_nucleotide_25.csv`, 그리고 `results/summary_metrics.json → v13_2x2_supplement` 병합 |
| 09 | `09_make_fig4_v130_2x2.py` | `results/summary_metrics.json → v13_2x2_supplement` → `figures/fig4_v130_2x2_25models.{png,pdf}` (2×2 요인설계 25모델 4패널) |
| 10 | `10_analyze_v140_controls.py` | `../../tmp/af3_today_pm/186_{A0A_S2,A0A_S3,I1RW29_S2,I1RW29_S3}_186001, I1RW29_shuf_186003}/` 원시 출력 + `inputs/v140/` → `results/v140_controls_summary.json`, `results/v140_models_25.csv`, `results/v140_clashes_25.csv`, `results/v140_clashes_summary_25.csv`, `results/v140_contacts_per_nucleotide_25.csv`, `results/summary_metrics.json → v14_dinuc_controls_supplement` 병합; S2/S3 서열 전수 검증·효과 크기·LOO·DiD·ViennaRNA 2.8.0 자유 RNA 2차구조(로컬) 포함 |
| 11 | `11_make_fig5_v140_dinuc_controls.py` | `results/summary_metrics.json → v14_dinuc_controls_supplement` → `figures/fig5_v140_dinuc_controls.{png,pdf}` (v1.4.0 대조 25모델 4패널) |

- 01은 원시 AF3 출력에서 템플릿 `_ma_template` 0, 체인 서열·토큰·원자 수를 모델별로 assert하고, 요약 confidences의 chain-pair PAE 최소값과 full-data PAE 재계산을 교차 확인하며(±0.05 Å), mmCIF pLDDT와 full-data atom_plddts의 반올림 차이(최대 0.10)를 기록한다. HG970332.2/HG970333.1 FASTA에서 서열 provenance도 재유도한다. v1.2.0에서 `paralog_interface_best` 하드코딩을 제거하고, 비교별 방향성 분해(`separation_direction`), 12/12 부분집합 검사, DUF6590 한정 2.0–3.5 Å 접촉 민감도, `fraction_disordered` 정확 분포, ranking top/median/mean 요약을 데이터에서 계산한다.
- 08은 01의 `analyze_model()`을 그대로 재사용해 v1.3.0 5작업 25모델을 재계산한다(같은 정의; v1.2.0 코어 수치는 불변). 입력 5종이 `inputs/v130/` 포장 JSON과 `job_request.json`에 객체 수준으로 동일한지 assert하고, 25/25 `has_clash = 0.0`·`_ma_template` 0행을 확인한다. 추가로 5×5 교차쌍(v1.2.0+v1.3.0 병합), seed 186001 Difference-in-Differences(+0.160; 625조합 leave-one-out +0.050~+0.205, 625/625 양성), shufRNA 말단 3-bp Watson–Crick 역상보(C1–G15·A2–U14·U3–A13; 50,400/3,153,150 = 1.60%, 사후 특징 빈도)를 데이터에서 계산한다. 추론적 p-값은 쓰지 않는다.
- 10은 01의 `analyze_model()`을 그대로 재사용해 v1.4.0 5작업 25모델을 재계산한다(v1.2.0·v1.3.0 수치 불변). S2/S3 서열 검증(단일염기·이염기·양쪽 4-nt·AUACGUU 제거·4자리 차이·말단 3-bp 역상보)과 제약 공간 전수 열거(660→12→3→2 = S2·S3), 숨은 편향(UCGU·UACC 생성, CGU 보존 12/12), 8개 seed 일치 비교(ΔipTM·교차쌍·양쪽 1모델 삭제 민감도), DiD 4종(625조합 LOO), 정정 ①(I1RW29 native 186003 0.430 vs shufRNA 0.420), ViennaRNA 2.8.0(37°C) 자유 RNA MFE·비결합 확률·3쌍 줄기 확률을 계산한다. 추론적 p-값은 쓰지 않는다.
- 06은 한국어 폰트를 `CONJ186_FONT_DIR` → 패키지 `fonts/` → `reports/assets/fonts/` → 시스템 폰트 디렉터리(`fc-list`/글롭) 순으로 탐색하고, 없으면 ReportLab CID 폰트로 폴백한다. 07은 같은 탐색기를 쓰고 폰트 파일이 없어도 PDF 임베드 폰트 확인으로 통과한다.
- 스크립트·수치·문서의 `업데이트` 시각은 `CONJ186_UPDATE_TS` 환경변수(기본 `2026-12-29 21:30 KST`)로 일괄 지정한다.
- 실행 예:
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
CONJ186_UPDATE_TS="2026-12-29 21:30 KST" python3 scripts/05_write_manuscript_md.py
CONJ186_UPDATE_TS="2026-12-29 21:30 KST" python3 scripts/06_build_ko_pdf.py
python3 scripts/07_verify_package.py --write-manifest
```
