# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.0.0 · 업데이트: 2026-12-28 19:14 KST**

> **Status note.** This is a **public preprint package** — GitHub [jacobach5025-blip/conj186-auacguu-rna-audit](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit) (Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj186-auacguu-rna-audit/releases/tag/v1.0.0), id 500668240; tag → `1e757af`) · Zenodo record [25713266](https://zenodo.org/records/25713266) (v1.0.0 Version DOI [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266); Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265)). **Three** AlphaFold Server complex jobs were executed by the author (each 5 models, 15 models in total): `CONJ186_A0A0E0RS31_nativeRNA` (seed **186001**), `CONJ186_A0A0E0RS31_shufRNA` (seed **186002**) and `CONJ186_I1RW29_nativeRNA` (seed **186003**), all `useStructureTemplate: false`. One further prepared input (**1ntmutRNA** `AUAUAUAGGUUCCUC`, C8→G8, seed 186004) was **NOT EXECUTED** and is kept in `inputs/not_executed/` for reproducibility only.

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-28 (KST) that independently audits Claude Conjecture #186 (*Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** public preprint — GitHub Release v1.0.0 (id 500668240) · Zenodo record 25713266 (Version DOI [10.5281/zenodo.25713266](https://doi.org/10.5281/zenodo.25713266); Concept DOI [10.5281/zenodo.25713265](https://doi.org/10.5281/zenodo.25713265)).

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON in `results/` and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #186 was searched in public indexes on 2026-12-28 (5th-wave scouting window 17:37–18:00 KST; DataCite, Zenodo, GitHub repositories and issues, Europe PMC, OpenAlex, Crossref, hub lists and web; GitHub code search unauthenticated HTTP 401): **no prior independent audit was found (0 teams)** within those indexes. This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #186: Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/186> (status conjecture/Open; content_sha256 21c08e1e…9fe3; page snapshot `data/conjecture_186_v1_page.json`).
- **UniProt** — A0A0E0RS31 (A0A0E0RS31_GIBZE, 425 aa; FGRAMPH1_01T04499) and I1RW29 (I1RW29_GIBZE, 364 aa; FGRAMPH1_01T10073), TrEMBL entries; snapshots `data/uniprot_A0A0E0RS31.json`, `data/uniprot_I1RW29.json`.
- **EMBL/ENA** — *Fusarium graminearum* PH-1 chromosome 1 `HG970332.2` (A0A0E0RS31 gene complement 6,119,917..6,120,253) and chromosome 2 `HG970333.1` (I1RW29 gene complement 1,566,139..1,567,233); downstream windows `data/HG970332_down_6119400_6119920.fa` (521 nt) and `data/HG970333_down_1565400_1566140.fa` (741 nt).
- **Pfam / InterPro** — `PF20233` (`DUF6590`), `IPR046497`.
- **Masuda & Inouye (2017), Toxins** — sequence-specific endoribonuclease toxins; MazF-hw cleaves UU^ACUCA (as cited in the conjecture).
- **Abramson, J. et al.** — *Nature* **630**, 493–500 (2024) — AlphaFold 3; **Google DeepMind** — AlphaFold Server Output Terms of Use (`terms_of_use.md`).
- **Companion methodology preprint (same author)** — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI 10.5281/zenodo.25705161; cited as reference [2]).

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here. The original post's RNA-seq statistics were quoted as background only and were **not** recomputed.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (three completed jobs, 5 models each, 15 models total; seeds 186001, 186002, 186003).** The summary confidence metrics (ipTM/pTM, ranking_score, chain-pair ipTM, chain-pair PAE minimum, fraction_disordered, has_clash), full-data PAE matrix minima and medians, pLDDT values, distances, contacts and clash statistics reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/summary_metrics.json` and `figures/fig1…fig3` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.** AF3 reports neither ΔΔG nor binding affinity. AF3 does not prove binding or catalysis: **RNA binding and cleavage were not tested.**
- **Template-free and chain-verification status.** All 3 submitted job requests have `useStructureTemplate: false`; no output folder contains a `templates/` directory; all 15 model mmCIFs have 0 `_ma_template` rows. Chain identity was asserted per model from the output mmCIF sequences and full-data token/atom counts: **A = protein (425 aa A0A0E0RS31 / 364 aa I1RW29), B = 15-nt RNA**; 440 tokens (native, shufRNA) / 379 tokens (paralog); atom counts A 3,375 / 2,912, B 312. Output chain order matched the submitted order in all three jobs (no AF3 chain rearrangement); this is recorded in `results/summary_metrics.json → chain_verification`.
- **Honest-scope status.** (i) **No native-motif preference:** the native motif RNA is the weakest condition by median ipTM (0.23), RNA pLDDT (27.6), min PAE A→B (15.5 Å) and <3.5 Å contacts (median 36); the composition-identical shufRNA is at least as good (medians 0.40 / 34.4 / 9.4 Å / 85; 3/5 vs 1/5 models ipTM ≥ 0.40) with **0/29 metrics showing complete 5-vs-5 separation**. (ii) **Paralog reversal:** the motif-absent DUF6590 paralog I1RW29 + native RNA beats A0A0E0RS31 + native RNA 5/5 on min PAE A→B (5.6–8.5 vs 8.6–15.9 Å; complete 25/25 separation), median PAE A→B (18.3–20.6 vs 29.1–30.6 Å, −10 Å) and <3.5 Å contacts (108–201 vs 31–87; complete 25/25 separation); 17/29 compared metrics separate 5-vs-5 in favour of the paralog on interface metrics. (iii) **`has_clash = 0.0` in 15/15 models** despite protein–RNA heavy-atom overlaps <2.0 Å in 10/15 models (78 pairs; 27 <1.5 Å; minimum 0.76 Å at paralog m1 42PHE CD2–nt4 U P). (iv) **ranking_score inversion:** shufRNA m0 (0.72) > native m0 (0.69) > paralog m0 (0.60); fraction_disordered 0.53 (A0A0E0RS31) vs 0.20–0.23 (I1RW29); all 15 ranking scores are reproduced (max |residual| 0.007) by `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered`. (v) The prepared 1nt variant control was NOT EXECUTED; the original RNA-seq statistics were not recomputed; 15-nt RNA; single seed per condition.

## 5. Licence scope

- **Text, scripts, figures, derived data, AF3 input JSONs:** CC BY 4.0 (`LICENSE`, `LICENSE-DATA`), copyright 2026 Gilboda (@gilboda1), to the extent they are authored works of the author.
- **AF3-derived numbers/figures:** under the AlphaFold Server Output Terms of Use and **not relicensed** under CC BY 4.0.
- **Public database records cited:** remain subject to their providers' terms; not relicensed here.
- **Raw AF3 outputs** (mmCIF, full_data, summary_confidences, msas) are **not included** in this package.

## 6. Data and privacy

No secrets, tokens, API keys, phone numbers or personal contact details are included. The package contains only public database-derived sequences/metadata and locally computed derived numbers.

---

**업데이트: 2026-12-28 19:14 KST** · v1.0.0 · published preprint · Version DOI 10.5281/zenodo.25713266 (Concept DOI 10.5281/zenodo.25713265) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
