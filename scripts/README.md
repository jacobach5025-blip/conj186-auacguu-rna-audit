# scripts/ — #186 로컬 프리프린트 패키지 재현 스크립트

**업데이트: 2026-12-28 22:45 KST** · Version 1.2.0 (local revision; not pushed — GitHub main v1.1.0; published record v1.0.0: Version DOI 10.5281/zenodo.25713266; Concept DOI 10.5281/zenodo.25713265)

실행 순서:

| # | 스크립트 | 입력 → 출력 |
| :-: | --- | --- |
| 01 | `01_analyze_15models.py` | `../../research/conjecture-186/af3_{nativeRNA,shufRNA,I1RW29_nativeRNA}/` 원시 AF3 출력 + `inputs/` + `data/` → `results/summary_metrics.json`, `results/models_15.csv`, `results/clashes_15.csv`, `results/clashes_summary_15.csv`, `results/contacts_per_nucleotide_15.csv` |
| 02 | `02_make_fig1_design_and_sequence.py` | `results/summary_metrics.json` → `figures/fig1_design_and_sequence.{png,pdf}` (HG970332.2 서열 유래·15-nt RNA 설계·단백질 구조·입력 패널·검증 요약) |
| 03 | `03_make_fig2_double_reversal.py` | → `figures/fig2_double_reversal_15models.{png,pdf}` (ipTM·min PAE A→B·RNA pLDDT·<3.5 Å 접촉 4패널 15모델 산점+범위) |
| 04 | `04_make_fig3_clash_and_ranking_trap.py` | → `figures/fig3_clash_and_ranking_trap.{png,pdf}` (has_clash 전역 임계치 vs 국소 중첩·ranking_score–계면 지표 불일치·+0.5·fd 분해) |
| 05 | `05_write_manuscript_md.py` | → `MANUSCRIPT.md` (v1.2.0 영문 원고; JSON 앵커를 assert하고 v1.0.0 미출판 상태로의 회귀를 차단) |
| 06 | `06_build_ko_pdf.py` | → `MANUSCRIPT_KO.pdf` (국문 ReportLab 조판; 모든 페이지에 `업데이트: 2026-12-28 22:45 KST`; 한국어 폰트 자동 탐색 + 시스템 폰트/CID 폴백으로 격리 환경에서도 빌드) |
| 07 | `07_verify_package.py` | 패키지 무결성·PDF·금지 문자열·manifest·git 검사 (`--write-manifest`로 `results/sha256_manifest.txt` 재생성) |

- 01은 원시 AF3 출력에서 템플릿 `_ma_template` 0, 체인 서열·토큰·원자 수를 모델별로 assert하고, 요약 confidences의 chain-pair PAE 최소값과 full-data PAE 재계산을 교차 확인하며(±0.05 Å), mmCIF pLDDT와 full-data atom_plddts의 반올림 차이(최대 0.10)를 기록한다. HG970332.2/HG970333.1 FASTA에서 서열 provenance도 재유도한다. v1.2.0에서 `paralog_interface_best` 하드코딩을 제거하고, 비교별 방향성 분해(`separation_direction`), 12/12 부분집합 검사, DUF6590 한정 2.0–3.5 Å 접촉 민감도, `fraction_disordered` 정확 분포, ranking top/median/mean 요약을 데이터에서 계산한다.
- 06은 한국어 폰트를 `CONJ186_FONT_DIR` → 패키지 `fonts/` → `reports/assets/fonts/` → 시스템 폰트 디렉터리(`fc-list`/글롭) 순으로 탐색하고, 없으면 ReportLab CID 폰트로 폴백한다. 07은 같은 탐색기를 쓰고 폰트 파일이 없어도 PDF 임베드 폰트 확인으로 통과한다.
- 스크립트·수치·문서의 `업데이트` 시각은 `CONJ186_UPDATE_TS` 환경변수(기본 `2026-12-28 22:45 KST`)로 일괄 지정한다.
- 실행 예:
```bash
cd publish/conj186-auacguu-rna-audit
python3 scripts/01_analyze_15models.py --af3-root ../../research/conjecture-186
python3 scripts/02_make_fig1_design_and_sequence.py
python3 scripts/03_make_fig2_double_reversal.py
python3 scripts/04_make_fig3_clash_and_ranking_trap.py
CONJ186_UPDATE_TS="2026-12-28 22:45 KST" python3 scripts/05_write_manuscript_md.py
CONJ186_UPDATE_TS="2026-12-28 22:45 KST" python3 scripts/06_build_ko_pdf.py
python3 scripts/07_verify_package.py --write-manifest
```
