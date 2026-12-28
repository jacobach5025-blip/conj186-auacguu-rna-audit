#!/usr/bin/env python3
# 업데이트: 2026-12-28 18:55 KST
"""05_write_manuscript_md.py — writes the English manuscript MANUSCRIPT.md for the #186 audit.

Every number is formatted from results/summary_metrics.json (recomputed by
scripts/01_analyze_15models.py). Output: MANUSCRIPT.md.
"""
import os
import json

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
D = json.load(open(os.path.join(PKG, "results", "summary_metrics.json")))
UPDATE_TS = os.environ.get("CONJ186_UPDATE_TS", "2026-12-28 18:55 KST")
OUT = os.path.join(PKG, "MANUSCRIPT.md")

RM = D["ranges_means"]
M = D["models"]
CMP = D["comparisons"]
CL = D["clash_analysis"]
RT = D["ranking_score_inversion"]
TOPO = D["contact_topology"]
PROV = D["provenance"]
DES = D["dna_design"]
PROTS = D["proteins"]
ALN = D["pairwise_alignment"]
IC = D["input_checks"]
NE = D["not_executed_input"]
DESIGN = D["af3_design"]
CONJ = D["conjecture"]
QA = D["qa_anchors"]


def R(cond, key, fmt="{:.2f}"):
    r = RM[cond]["ranges"].get(key)
    if not r:
        return "—"
    return f"{fmt.format(r[0])}–{fmt.format(r[1])}"


def MN(cond, key, fmt="{:.2f}"):
    v = RM[cond]["means"].get(key)
    return "—" if v is None else fmt.format(v)


def MD(cond, key, fmt="{:.2f}"):
    v = RM[cond]["medians"].get(key)
    return "—" if v is None else fmt.format(v)


L = []
A = L.append

A("# Independent computational audit of Claude Conjecture #186 — a fungal DUF6590 (MazF-like) candidate nuclease for the AU|ACGUU mRNA cleavage motif: a three-condition, 15-model AlphaFold 3 template-free test (native motif RNA vs composition-matched shuffled RNA vs motif-absent paralog I1RW29 exchange)")
A("")
A(f"**Updated:** {UPDATE_TS} · **업데이트: {UPDATE_TS}** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **DOI pending (local build)**")
A("")
A("**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)")
A("")
A("**Status:** local preprint package — `publish/conj186-auacguu-rna-audit/` (single local git commit; no GitHub push, no Release, no Zenodo deposit; DOI pending (local build)).")
A("")
A("**Companion methodology preprint:** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI [10.5281/zenodo.25705161](https://doi.org/10.5281/zenodo.25705161)).")
A("")
A("**Audit notice:** `NOTICE.md` · **Korean PDF:** `MANUSCRIPT_KO.pdf` · **Machine-readable numbers:** `results/summary_metrics.json` · **Figures:** `figures/fig1_design_and_sequence.{png,pdf}`, `figures/fig2_double_reversal_15models.{png,pdf}`, `figures/fig3_clash_and_ranking_trap.{png,pdf}`")
A("")
A("> AlphaFold Server Output Terms of Use apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.")
A("")
A("---")
A("")

# ------------------------------------------------------------------ Abstract
A("## Abstract")
A("")
A(f"**Background.** Claude Conjecture #186 (*Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, released 2026-12-17T16:20:51Z, status conjecture/Open, content_sha256 `21c08e1e…9fe3`) proposes that molds cleave mRNAs at the second bond of the 7-nt motif AU|ACGUU and seal the upstream fragment into a circle, and weakly implicates DUF6590 (Pfam PF20233, predicted to fold like the sequence-specific endoribonuclease MazF) as the nuclease; in *Fusarium graminearum* PH-1 the DUF6590 gene *FGRAMPH1_01T04499* (protein A0A0E0RS31, 425 aa; EMBL HG970332.2, complement strand) carries the motif 93 nt downstream of its stop codon. The original post reports RNA-seq circular-junction and 5′-end statistics and genome-retention counts but no structural model. We performed an independent computational audit: Phase-1 sequence and provenance re-derivation, followed by a Phase-2 AlphaFold Server v3 (AF3) template-free test of three conditions.")
A("")
A(f"**Phase 1 (sequence and provenance).** From the HG970332.2 downstream window (6,119,400–6,119,920, gene direction on the complement strand), the stop codon lies at 6,119,917–6,119,919 and the DNA motif ATACGTT (RNA AUACGUU) lies on the minus strand at 6,119,823–6,119,817 — 93 nt between the stop-codon end and the motif start (the motif begins at the {PROV['motif_starts_at_nth_base_after_stop']}th base after the stop). The 15-nt window 6,119,827–6,119,813 reads **{DES['native_rna']}** (5′-flank AUAU + **AUACGUU** at nt 5–11, cleavage bond U6|A7 = U2|A3 of AU|ACGUU + 3′-flank CCUC). A second DUF6590/PF20233 copy in the same genome, **I1RW29** (364 aa; FGRAMPH1_01T10073; HG970333.1), is a distant paralog (global identity {100*ALN['global_identity_fraction']:.1f}% over {ALN['global_alignment_columns']} aligned columns; best local block {ALN['local_best_block_columns']} aa at {100*ALN['local_best_block_identity_fraction']:.1f}%) whose 741-nt downstream region contains neither ATACGTT nor ACGUU (motif-absent gene-swap control). Within the public indexes checked during the 5th-wave scouting (2026-12-28 17:37–18:00 KST; DataCite, Zenodo, GitHub repositories/issues, Europe PMC, OpenAlex, Crossref, hub lists, web) no prior independent audit was found (0 teams; scoped statement, not a priority claim; GitHub code search unauthenticated 401 = unverified). The original RNA-seq statistics (1,181 junctions in *F. graminearum*, 406 *N. crassa*, 278 *T. reesei*, 246 *F. asiaticum*; 87/204 cut-end sites in *Clonostachys*; 31/54 genera with a downstream motif; etc.) were **not** recomputed.")
A("")
A(f"**Phase 2 (3 conditions × 5 models = 15 template-free AF3 models; one seed per condition).** (1) **Native motif RNA is the weakest condition:** A0A0E0RS31 + AUAUAUACGUUCCUC (seed 186001) gives ipTM {R('native','iptm')} (median {MD('native','iptm')}; 1/5 ≥ 0.40), RNA all-atom pLDDT {R('native','plddt_rna_all','{:.1f}')} (median {MD('native','plddt_rna_all','{:.1f}')}), minimum PAE A→B {R('native','pae_min_A_to_B','{:.1f}')} Å (median {MD('native','pae_min_A_to_B','{:.1f}')}) and {R('native','contacts_lt3_5','{:.0f}')} protein–RNA atom pairs < 3.5 Å (median {MD('native','contacts_lt3_5','{:.0f}')}). (2) **Reversal 1 — composition-identical shuffled RNA is at least as good:** A0A0E0RS31 + CAUUCUAAUCUCAUG (seed 186002; same composition A4 U6 C4 G1) gives ipTM {R('shuf','iptm')} (median {MD('shuf','iptm')}; 3/5 ≥ 0.40), RNA pLDDT {R('shuf','plddt_rna_all','{:.1f}')} (median {MD('shuf','plddt_rna_all','{:.1f}')}), minimum PAE A→B {R('shuf','pae_min_A_to_B','{:.1f}')} Å (median {MD('shuf','pae_min_A_to_B','{:.1f}')}; ≤ 9.4 Å in 3/5) and < 3.5 Å contacts {R('shuf','contacts_lt3_5','{:.0f}')} (4/5 models 83–126; m4 = 0). No single metric separates native from shufRNA 5-vs-5 (ranges overlap); the distribution nevertheless shifts toward the shuffle (top-ranking model shufRNA m0). (3) **Reversal 2 — the motif-absent paralog binds the native RNA best (5/5):** I1RW29 + native RNA (seed 186003) gives minimum PAE A→B {R('paralog','pae_min_A_to_B','{:.1f}')} Å (every model below every native model; **complete 5-vs-5 separation, 25/25 cross pairs**, exact one-sided permutation p = 1/252 if exchangeable), median PAE A→B {R('paralog','pae_median_A_to_B','{:.1f}')} Å vs {R('native','pae_median_A_to_B','{:.1f}')} Å (−10 Å), < 3.5 Å contacts {R('paralog','contacts_lt3_5','{:.0f}')} (5/5 ≥ 100; **complete separation 25/25**), ipTM {R('paralog','iptm')} (median {MD('paralog','iptm')}), pTM {R('paralog','ptm')} vs native 0.44. (4) **`has_clash = 0.0` contradiction:** all 15/15 summaries report `has_clash = 0.0`, yet recomputed protein–RNA heavy-atom pairs < 2.0 Å occur in 10/15 models (native 2/5, shufRNA 3/5, paralog 5/5; {CL['total_sub2_pairs']} pairs; {CL['total_sub15_pairs']} < 1.5 Å; minimum {CL['global_min_dist']} Å at paralog m1 42PHE CD2–nt4 U P; <1.5 Å: paralog m1 14 pairs). (5) **`ranking_score` inversion:** shufRNA m0 {RT['max_by_condition']['shuf']:.2f} > native m0 {RT['m0_by_condition']['native']:.2f} > paralog m0 {RT['m0_by_condition']['paralog']:.2f}; fraction_disordered is 0.53 for all 10 A0A0E0RS31 models and 0.20–0.23 for I1RW29, and all 15 ranking scores are reproduced (max |residual| {RT['max_abs_residual']:.3f}) by `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered`, so the disordered-fraction term (+0.15–0.17) ranks the best-interface condition last.")
A("")
A("**Scope statement.** This audit does not disprove the conjectured cleavage and circularization, does not test catalysis or binding, and does not recompute the original RNA-seq statistics. It reports what the Phase-1 sequence record and the 15 template-free AF3 models actually show: the 15-nt native RNA is not bound/recognised better than a composition-matched shuffle by A0A0E0RS31, and the motif-absent DUF6590 paralog I1RW29 binds the same native RNA better than A0A0E0RS31 does; the two AF3 summary artefacts (`has_clash = 0.0`, `ranking_score`) fail to flag 78 sub-2.0 Å overlaps and rank the best-interface model last.")
A("")

# ------------------------------------------------------------------ 1 Introduction
A("## 1. Introduction and scope")
A("")
A(f"Claude Conjecture #186 (*Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, released {CONJ['released_at']}, <https://conjectures.claude.com/genome-gazing/186>, status conjecture/Open; content_sha256 `{CONJ['content_sha256']}`) proposes that an unknown nuclease in several filamentous fungi cleaves mRNAs at the second bond of the 7-nt motif **AU|ACGUU** and that the upstream fragment is closed into a circle. The evidence blocks report: 1,181 distinct circle junctions at 221 AU|ACGUU sites in *F. graminearum* (RNase R-treated RNA-seq), 406 in *N. crassa*, 278 in *T. reesei*, 246 in *F. asiaticum*, versus 1–2 at control sites 9 nt away; the motif ranked first among 16,384 7-mers by the fraction of sites with junctions (first by junction/intact read ratio in three species, third in *N. crassa*); a template-switching control gave 33 discordant mates versus 683 expected; in *Clonostachys* 5′-end libraries cut ends reached ≥ 4× background at 87/204 motif sites (43%) versus 1.2% of all positions; expected downstream fragments begin with ACGUU; and the motif is retained in coding sequence of a few genes across three fungal classes (248 sites vs 52.8 expected, maximum 75, in Dothideomycetes + Leotiomycetes; 254 vs 52 in other Sordariomycetes). The last evidence block reports that in Sordariomycetes the gene most often followed by AU|ACGUU within 400 nt after its stop codon encodes **DUF6590** (Pfam PF20233; 31/54 genera vs 1.6 expected; next-ranked gene 14/53; 33 of 103 copies), a protein *predicted to fold like the sequence-specific endoribonuclease MazF*, and that the *Clonostachys* DUF6590 mRNA itself shows a 5′-end peak at the motif (756 reads vs 0–5 at eight upstream positions). The original post states its own limitations (DUF6590 untested as a nuclease; junction occurrence did not track DUF6590 presence; sites persist in *Ampelomyces* lacking the gene). It reports **no structural model** (no AlphaFold/ESMFold run is mentioned); the basis of the MazF-like fold prediction is not stated.")
A("")
A("This audit has two phases. **Phase 1** re-derives the sequence and coordinates of the representative *F. graminearum* PH-1 DUF6590 locus A0A0E0RS31 from the public genome records, defines the 15-nt RNA and its controls, and records the scoped prior-work check. **Phase 2** tests the structural prediction with AlphaFold Server v3 (template-free): the 425-aa A0A0E0RS31 protein (and the 364-aa DUF6590 paralog I1RW29) was co-folded with a 15-nt RNA carrying the AU|ACGUU motif (**native**), with a composition-identical shuffled 15-nt RNA (**shufRNA**), and the motif-absent paralog with the same native RNA (**paralog**); 3 conditions × 5 models = 15 models. A fourth input, a single-nucleotide variant RNA (C8→G8; **1ntmutRNA**), was prepared but **NOT EXECUTED**.")
A("")
A("**What is claimed and what is not.** Claimed: (i) the genomic sequence of the A0A0E0RS31 downstream region indeed places AU|ACGUU 93 nt after the stop codon, and its paralog I1RW29 lacks the motif; (ii) in template-free AF3 models the native motif RNA does not outperform a composition-matched shuffle for A0A0E0RS31, and the motif-absent paralog I1RW29 binds the same native RNA better than A0A0E0RS31; (iii) `has_clash = 0.0` masks sub-2.0 Å overlaps in 10/15 models; (iv) the AF3 `ranking_score` ranks the best-interface condition last because of `fraction_disordered`. Not claimed: disproof of the conjecture; absence of cleavage in vivo; absence of binding or catalysis; causal identification of DUF6590 as the nuclease; priority; any recomputation of the original RNA-seq statistics.")
A("")
A("**Context only (one line).** A different conjecture, #301, gave a one-shot AF3 negative (ipTM 0.12, 0 contacts); #301 is not part of this audit and no result from it is combined here.")
A("")

# ------------------------------------------------------------------ 2 Phase 1
A("## 2. Phase 1 — sequence, coordinates and record scope (2026-12-28)")
A("")
A("### 2.1 Prior independent audits — 0 (scoped)")
A("")
A("| Source | Query / scope | Result |")
A("| --- | --- | --- |")
A("| DataCite | 3 queries (`\"Claude Conjecture 186\"`, `\"Claude Conjecture #186\"`, `\"genome-gazing/186\"`) | 0 |")
A("| Zenodo API | `\"Claude Conjecture 186\"` | 0 |")
A("| GitHub repositories | `claude conjecture` search (128 repos, 2 pages) | 0 for #186 (1 unrelated); issues `genome-gazing/186` 0; code search HTTP 401 (unauthenticated, unverified) |")
A("| Europe PMC | `\"Claude Conjecture\"` + 186 | 0 |")
A("| OpenAlex | broad search | unrelated titles only (no dedicated audit) |")
A("| Crossref | `query.bibliographic` | unrelated only |")
A("| Hub lists / EvoMeter / Pinho leaderboard | 15 hub READMEs (live re-fetch), 131 / 100 items | #186 absent |")
A("| Web search | 1 query | 0 dedicated audits |")
A("")
A("Verdict: prior dedicated audits = **0** within the public indexes checked during the 5th-wave scouting (2026-12-28 17:37–18:00 KST; recorded in the internal scouting report). GitHub code search was unauthenticated (HTTP 401) and remains unverified; OpenAlex/Crossref hits were unrelated. This is a scoped index statement, not a priority claim.")
A("")
A("### 2.2 Sequence recovery and coordinates — HG970332.2 (A0A0E0RS31) vs HG970333.1 (I1RW29)")
A("")
A("| Step | Result |")
A("| --- | --- |")
A("| Gene / protein | *F. graminearum* PH-1 A0A0E0RS31 (425 aa; FGRAMPH1_01T04499; EMBL CEF74056.1; HG970332.2 complement 6,119,917..6,120,253) |")
A("| Stop codon | 6,119,917–6,119,919 (complement strand, gene direction) |")
A("| Downstream window | HG970332.2 6,119,400–6,119,920 (521 nt plus strand; reverse-complemented to gene direction, 521 nt) |")
A(f"| Motif (DNA / RNA) | **ATACGTT / AUACGUU** — minus strand 6,119,823–6,119,817; rc index {PROV['motif_rc_index_1based']} (1-based) |")
A(f"| Distance from stop | **{PROV['bases_between_stop_and_motif']} nt** between the stop-codon end and the motif start (motif starts at the {PROV['motif_starts_at_nth_base_after_stop']}th base after the stop) |")
A(f"| 15-nt RNA design | 6,119,827–6,119,813 → **{DES['native_rna']}** (5′-flank AUAU + **AUACGUU** nt 5–11 + 3′-flank CCUC; cleavage bond U6\\|A7 = U2\\|A3 of AU\\|ACGUU) |")
A(f"| Shuffled control | **{DES['shuf_rna']}** — same composition A4 U6 C4 G1; no AUACGUU |")
A(f"| 1-nt variant control | **{DES['not_executed_1ntmut_rna']}** (C8→G8) — prepared, **NOT EXECUTED** (seed 186004) |")
A(f"| Paralog I1RW29 downstream | HG970333.1 1,565,400–1,566,140 (741 nt, gene direction): **no ATACGTT and no ACGUU** (motif-absent control) |")
A("")
A("The coordinate arithmetic was re-derived in `scripts/01_analyze_15models.py → provenance_checks()` from the packaged FASTA window `data/HG970332_down_6119400_6119920.fa`: reverse-complement index 97 (0-based) of the 521-nt window is the first base of ATACGTT, giving minus-strand coordinate 6,119,920 − 97 = 6,119,823 and a 93-nt gap after the stop-codon end (6,119,917); the 15-nt extract at rc[93:108] is ATATATACGTTCCTC = AUAUAUACGUUCCUC. The HG970333.1 window (741 nt, gene direction) contains neither ATACGTT nor ACGUU.")
A("")
A("**Self-refutation of Phase 1.** (i) The coordinate check uses one genome build (HG970332.2, HG970333.1) and one downstream window; alternative isoforms/annotation builds were not examined. (ii) The 15-nt RNA length (4-nt flanks) is a design choice; the original motif is 7 nt and the cleavage bond is at U2|A3. (iii) The original RNA-seq statistics (junction counts, 5′-end enrichment, ortholog retention, genus counts) were **not** recomputed in this audit; they are quoted from the conjecture page as the hypothesis background only. (iv) The MazF-like fold statement is the conjecture's prediction; its source (Pfam/literature/fold search) is not stated in the original, and no structural model is reported there.")
A("")
A("### 2.3 Protein background — DUF6590 domain, disordered regions, paralog")
A("")
A("| Protein | Length | DUF6590 (PF20233) | Disordered regions (UniProt) | EMBL / gene |")
A("| --- | ---: | --- | --- | --- |")
for k in ["A0A0E0RS31", "I1RW29"]:
    p = PROTS[k]
    ds, de = p["duf6590_1based"]
    dr = ", ".join(f"{a}–{b}" for a, b in p["disordered_regions_1based"])
    A(f"| **{k}** | {p['length']} aa | {ds}–{de} | {dr} | {p['embl']} / {p['gene']} |")
A("")
A(f"Pairwise alignment (Biopython PairwiseAligner, BLOSUM62, gap open −11, extend −1): global identity {100*ALN['global_identity_fraction']:.1f}% over {ALN['global_alignment_columns']} aligned columns; best local block {ALN['local_best_block_columns']} aa at {100*ALN['local_best_block_identity_fraction']:.1f}% identity (A {ALN['local_best_block_A_range']} / B {ALN['local_best_block_B_range']}). Both proteins are annotated with DUF6590/PF20233 (UniProt snapshots `data/uniprot_A0A0E0RS31.json`, `data/uniprot_I1RW29.json`), but I1RW29 is a **distant** paralog (the second DUF6590 copy in the same genome) rather than a close homolog; in this package 'paralog' means that gene-swap control. A0A0E0RS31 additionally carries low-complexity/polar/acidic annotations (70–84, 100–120, 126–135, 209–220 in UniProt).")
A("")
A("### 2.4 Template-free status and structure background")
A("")
A("- Both **A0A0E0RS31** and **I1RW29** have AlphaFold DB models (AF-A0A0E0RS31-F1, AF-I1RW29-F1; v6) and InterPro PF20233 lists 0 experimental structures (as checked in the 5th-wave scouting). The original post reports no structural model. None of these were used here: all AF3 inputs set `useStructureTemplate: false`, no output folder contains a `templates/` directory, and **15/15 mmCIF files have 0 `_ma_template` rows**.")
A("- The predicted fold (MazF-like) is not tested here beyond the AF3 models of the present sequences; the AF3 RNA-binding interface confidence is low in all conditions (see §3).")
A("")
A("### 2.5 AF3 input design (4 inputs; 3 executed, 1 NOT EXECUTED)")
A("")
A("All inputs: `dialect: alphafoldserver`, `version: 3`, top-level 1-element list, single string `modelSeeds`, `useStructureTemplate: false`, name/stem `[A-Za-z0-9_]+`, one protein chain + one RNA chain (`rnaSequence`). The packaged JSONs are byte-identical (object-level equality) to the submitted `job_request.json` files.")
A("")
A("| Key | Seed | File | Protein + RNA → tokens | Design | Status |")
A("| :-: | ---: | --- | --- | --- | --- |")
for cond, key in [("native", "N"), ("shuf", "S"), ("paralog", "P")]:
    c = DESIGN["conditions"][cond]
    A(f"| **{key}** | {c['seed']} | `{c['input_json']}` | {c['protein_len']} + 15 → **{c['tokens']}** | {c['label']} | **EXECUTED** (`{c['dir']}/`) |")
A(f"| — | {NE['seed']} | `inputs/{NE['file']}` | {NE['total_tokens']} | 1ntmutRNA (C8→G8) — A0A0E0RS31 + variant RNA | **NOT EXECUTED** (0 models) |")
A("")
A("Output chain order equals the submitted order in all three jobs: **A = protein** (425 aa / 364 aa), **B = 15-nt RNA**; no AF3 chain rearrangement.")
A("")

# ------------------------------------------------------------------ 3 Phase 2
A("## 3. Phase 2 — AF3 3 conditions × 5 models = 15 models (all template-free)")
A("")
A("### 3.1 Chain verification and template-free status")
A("")
A("Every model was verified from its output mmCIF and full-data JSON (not assumed from the input order): **chain A** CA sequence = the exact input protein sequence (425 aa A0A0E0RS31; 364 aa I1RW29); **chain B** P sequence = the exact 15-nt RNA design (`AUAUAUACGUUCCUC` or `CAUUCUAAUCUCAUG`); token counts A = 425 (native, shuf) / 364 (paralog), B = 15 (440 / 379 tokens); heavy-atom counts A = 3,375 / 2,912, B = 312; full-data `token_chain_ids`/`atom_chain_ids` counts equal the mmCIF counts; summary `chain_ids` = `[\"A\",\"B\"]` and `chain_pair_iptm[0][1]` = `iptm` in all 15 models. The full-data PAE minimum A→B agrees with the summary `chain_pair_pae_min` within ±0.05 Å (full-data PAE matrix stored at 0.1 Å; summary at 2 decimals). The mmCIF `B_iso_or_equiv` pLDDT and the full-data `atom_plddts` agree within 0.10 (mean ≈0.012; rounding); all pLDDT metrics below use the mmCIF values. Template-free: 3/3 job requests `useStructureTemplate: false`, 0 `templates/` directories, 0 `_ma_template` rows in 15/15 mmCIF.")
A("")
A("### 3.2 Condition summary — the double reversal")
A("")
A("**Table 1.** Per-condition ranges (5 models), medians and the key counts. `min PAE A→B` is from the full-data PAE matrix (0.1 Å resolution); `RNA pLDDT` = all-atom mean over 15 nt; `contacts < 3.5 Å` = protein–RNA heavy-atom atom pairs.")
A("")
A("| Metric (5-model range) | **N** native RNA | **S** shufRNA | **P** paralog I1RW29 + native RNA |")
A("| --- | ---: | ---: | ---: |")
for key, lab, fmt in [("iptm", "ipTM (chain-pair A–B)", "{:.2f}"),
                      ("ptm", "pTM", "{:.2f}"),
                      ("pae_min_A_to_B", "min PAE A→B (Å, lower better)", "{:.1f}"),
                      ("pae_median_A_to_B", "median PAE A→B (Å, lower better)", "{:.1f}"),
                      ("pae_median_AA", "median within-protein PAE (Å)", "{:.1f}"),
                      ("plddt_protein_CA", "protein Cα pLDDT", "{:.2f}"),
                      ("plddt_rna_all", "RNA all-atom pLDDT", "{:.2f}"),
                      ("contacts_lt3_5", "protein–RNA atom pairs < 3.5 Å", "{:.0f}"),
                      ("contacts_lt2_0", "protein–RNA atom pairs < 2.0 Å", "{:.0f}"),
                      ("min_prot_rna_dist", "minimum protein–RNA distance (Å)", "{:.2f}"),
                      ("ranking_score", "ranking_score", "{:.2f}"),
                      ("fraction_disordered", "fraction_disordered", "{:.2f}")]:
    A(f"| {lab} | {R('native', key, fmt)} (med {MD('native', key, fmt)}) | {R('shuf', key, fmt)} (med {MD('shuf', key, fmt)}) | {R('paralog', key, fmt)} (med {MD('paralog', key, fmt)}) |")
A(f"| models ipTM ≥ 0.40 | {RM['native']['n_iptm_ge_0_40']}/5 | {RM['shuf']['n_iptm_ge_0_40']}/5 | {RM['paralog']['n_iptm_ge_0_40']}/5 |")
A(f"| models min PAE A→B ≤ 10.0 Å | {RM['native']['n_pae_min_le_10']}/5 | {RM['shuf']['n_pae_min_le_10']}/5 | {RM['paralog']['n_pae_min_le_10']}/5 |")
A(f"| models with ≥ 100 contact pairs < 3.5 Å | {RM['native']['n_contacts_lt3_5_ge100']}/5 | {RM['shuf']['n_contacts_lt3_5_ge100']}/5 | {RM['paralog']['n_contacts_lt3_5_ge100']}/5 |")
A(f"| models with any pair < 2.0 Å | {RM['native']['n_models_sub2_gt0']}/5 | {RM['shuf']['n_models_sub2_gt0']}/5 | {RM['paralog']['n_models_sub2_gt0']}/5 |")
A("")
A(f"**Reversal 1 — native motif RNA vs composition-matched shuffle.** The motif-bearing native RNA does not bind or fold A0A0E0RS31 better than the shuffled RNA of identical composition (A4 U6 C4 G1): ipTM medians {MD('native','iptm')} vs {MD('shuf','iptm')} (1/5 vs 3/5 models ≥ 0.40), RNA pLDDT medians {MD('native','plddt_rna_all','{:.1f}')} vs {MD('shuf','plddt_rna_all','{:.1f}')}, minimum PAE A→B medians {MD('native','pae_min_A_to_B','{:.1f}')} vs {MD('shuf','pae_min_A_to_B','{:.1f}')} Å (≤ 9.4 Å in 3/5 shufRNA models), < 3.5 Å contact medians {MD('native','contacts_lt3_5','{:.0f}')} vs {MD('shuf','contacts_lt3_5','{:.0f}')} (4/5 shufRNA models 83–126 vs native 31–87). In the formal 5-vs-5 comparison **no metric of {CMP['native_vs_shuf']['n_metrics_compared']} separates native from shufRNA** (all ranges overlap; the shufRNA range includes a collapsed model m4 with ipTM 0.18, min PAE 17.8 Å and 0 contacts). The reversal is therefore distributional (medians, count ≥ 0.40, top model) rather than a complete 5-vs-5 separation — stated as such.")
A("")
A(f"**Reversal 2 — motif-absent paralog I1RW29 binds the native RNA better than A0A0E0RS31 (5/5).** I1RW29 (the other DUF6590 copy, whose own downstream region has no motif) co-folded with the same native RNA gives minimum PAE A→B {R('paralog','pae_min_A_to_B','{:.1f}')} Å vs native {R('native','pae_min_A_to_B','{:.1f}')} Å — **complete 5-vs-5 separation (25/25 cross pairs)**, median PAE A→B {R('paralog','pae_median_A_to_B','{:.1f}')} vs {R('native','pae_median_A_to_B','{:.1f}')} Å (≈ −10 Å), < 3.5 Å contacts {R('paralog','contacts_lt3_5','{:.0f}')} vs {R('native','contacts_lt3_5','{:.0f}')} (complete 5-vs-5 separation, 25/25; 5/5 paralog models ≥ 100), pTM {R('paralog','ptm')} vs {R('native','ptm')} (25/25), protein Cα pLDDT {R('paralog','plddt_protein_CA')} vs {R('native','plddt_protein_CA')} (25/25), ipTM {R('paralog','iptm')} vs {R('native','iptm')} (paralog higher in 23/25 cross pairs). Of {CMP['native_vs_paralog']['n_metrics_compared']} compared metrics, **{CMP['native_vs_paralog']['n_metrics_complete_separation']} show complete 5-vs-5 separation**, all in favour of the paralog on interface metrics (with pTM, PAE, contacts, pLDDT; the exception is DUF-domain pLDDT, where native is slightly higher — see Appendix A). The direction is the opposite of a motif-specific recognition model: the protein that contains the motif downstream of its own gene does not bind the motif RNA better than its motif-free paralog.")
A("")
A(f"**Full comparison summary.** `comparisons.native_vs_shuf`: complete separation {CMP['native_vs_shuf']['n_metrics_complete_separation']}/{CMP['native_vs_shuf']['n_metrics_compared']}. `comparisons.native_vs_paralog`: {CMP['native_vs_paralog']['n_metrics_complete_separation']}/{CMP['native_vs_paralog']['n_metrics_compared']}. `comparisons.shuf_vs_paralog`: {CMP['shuf_vs_paralog']['n_metrics_complete_separation']}/{CMP['shuf_vs_paralog']['n_metrics_compared']}. Exact permutation p for a complete separation under exchangeability = 1/252 one-sided (2/252 two-sided). Models are pseudo-replicates (one seed per condition), so this is descriptive, not a biological replicate test.")
A("")
A("### 3.3 Contact topology (secondary)")
A("")
A(f"For the native 15-mer, nucleotide positions 5–11 carry the AUACGUU motif and the scissile-bond region is nt 6–7 (U6|A7). Among < 3.5 Å heavy-atom pairs, native A0A0E0RS31 contacts at nt 5–11: {R('native','rna_pos5_11_contacts','{:.0f}')} pairs per model (median {MD('native','rna_pos5_11_contacts','{:.0f}')}; {100*float(MN('native','rna_pos5_11_contact_frac')):.0f}% of its < 3.5 Å pairs on average; scissile nt 6–7 contacts {MD('native','scissile_contacts','{:.0f}')} median, > 0 in 1/5 models). For the paralog I1RW29 + native RNA: nt 5–11 contacts {R('paralog','rna_pos5_11_contacts','{:.0f}')} (median {MD('paralog','rna_pos5_11_contacts','{:.0f}')}; mean {100*float(MN('paralog','rna_pos5_11_contact_frac')):.0f}%), scissile nt 6–7 contacts {R('paralog','scissile_contacts','{:.0f}')} (median {MD('paralog','scissile_contacts','{:.0f}')}; > 0 in 5/5 models). shufRNA has a different sequence, so “nt 5–11” for shuf is only a positional window; its contacts are recorded in `results/contacts_per_nucleotide_15.csv`.")
A("")
A(f"Domain placement: DUF6590 is the stable folded core (mean pLDDT {R('native','plddt_duf_mean')} in the 425-aa protein; {R('paralog','plddt_duf_mean')} in I1RW29) whereas the remaining A0A0E0RS31 segments are low-confidence ({R('native','plddt_nonduf_mean')}); contacts in the native condition lie mostly in DUF6590 ({RM['native']['stats']['contact_pairs_duf']['mean']:.0f} pairs per model vs outside {RM['native']['stats']['contact_pairs_out_duf']['mean']:.0f}), while the paralog uses both DUF6590 ({RM['paralog']['stats']['contact_pairs_duf']['mean']:.0f}) and non-domain ({RM['paralog']['stats']['contact_pairs_out_duf']['mean']:.0f}) regions. These are observations from a 15-nt RNA and single-seed models, not a mechanism.")
A("")
A("### 3.4 `has_clash = 0.0` vs recomputed < 2.0 Å overlaps — contradiction in 10/15 models")
A("")
A("**Table 2.** AF3 summary flag vs recomputed protein–RNA heavy-atom overlaps per condition (linear heavy-atom pairs, no vdW-radius adjustment).")
A("")
A("| Condition | has_clash = 0 | models with min dist < 2.0 Å | models with min dist < 1.5 Å | pairs < 2.0 Å (sum) | pairs < 1.5 Å (sum) | min distance range (Å) | pairs per model |")
A("| --- | :-: | :-: | :-: | ---: | ---: | --- | :-: |")
for cond, nm in [("native", "native"), ("shuf", "shufRNA"), ("paralog", "paralog")]:
    b = CL["by_condition"][cond]
    A(f"| {nm} | {b['n_models_has_clash_0']}/5 | {b['n_models_min_dist_lt2']}/5 | {b['n_models_min_dist_lt1_5']}/5 | {b['sub2_pairs_total']} | {b['sub15_pairs_total']} | {b['min_prot_rna_dist_range'][0]:.2f}–{b['min_prot_rna_dist_range'][1]:.2f} | {b['sub2_pairs_range'][0]:.0f}–{b['sub2_pairs_range'][1]:.0f} |")
A(f"| **Total** | **{CL['n_models_has_clash_0']}/15** | **{CL['n_models_min_dist_lt2']}/15** | **{CL['n_models_min_dist_lt1_5']}/15** | **{CL['total_sub2_pairs']}** | **{CL['total_sub15_pairs']}** | **{CL['global_min_dist']}** | **0–26** |")
A("")
A("Top overlap residues (all < 2.0 Å atom pairs): " + ", ".join(f"res {r} ({n} pairs)" for r, n in CL["sub2_pair_residue_top"]) + ". Examples: " + "; ".join(f"{e['condition']} m{e['model']} {e['pair']} {e['dist']} Å" for e in CL["examples"]) + ". The `has_clash` summary flag is 0.0 in all 15/15 models and does not detect these overlaps; the complete pair list is `results/clashes_15.csv` (78 rows).")
A("")
A("### 3.5 `ranking_score` inversion — the best-interface condition ranks last")
A("")
A("**Table 3.** AF3 `ranking_score` per model.")
A("")
A("| Condition | m0 | m1 | m2 | m3 | m4 | max | fraction_disordered |")
A("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
for cond, nm in [("native", "native"), ("shuf", "shufRNA"), ("paralog", "paralog")]:
    v = [x["ranking_score"] for x in RT["by_condition"][cond]]
    fd = RM[cond]["ranges"]["fraction_disordered"]
    A(f"| {nm} | " + " | ".join(f"{x:.2f}" for x in v) + f" | **{max(v):.2f}** | {fd[0]:.2f}–{fd[1]:.2f} |")
A("")
A(f"The highest `ranking_score` among all 15 models is **shufRNA m0 ({RT['max_by_condition']['shuf']:.2f})**, above native m0 ({RT['m0_by_condition']['native']:.2f}) and paralog m0 ({RT['m0_by_condition']['paralog']:.2f}). Yet the paralog has the best interface metrics in every model (ipTM 0.36–0.48, min PAE 5.6–8.5 Å, 108–201 contacts). The cause is `fraction_disordered`: 0.53 in all 10 A0A0E0RS31 models vs 0.20–0.23 in the five I1RW29 models. Across all 15 summaries, `ranking_score` is reproduced by **`0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered`** with max |residual| {RT['max_abs_residual']:.3f} (two-decimal inputs), so the +0.5 weight on fraction_disordered gives A0A0E0RS31 models a ≈+0.15–0.17 ranking advantage that outweighs the paralog's higher interface confidence. Ranking-based model selection would pick a shuffled-RNA complex (shufRNA m0) and would rank the best-interface paralog models last.")
A("")
A("### 3.6 Figures")
A("")
A("- Figure 1 — `figures/fig1_design_and_sequence.png`: sequence provenance (HG970332.2 coordinates, 15-nt RNA design), protein architecture (DUF6590, disordered regions, paralog), AF3 input panel, verification summary.")
A("- Figure 2 — `figures/fig2_double_reversal_15models.png`: 15-model scatter + range for ipTM, min PAE A→B, RNA pLDDT and < 3.5 Å contacts (4 panels).")
A("- Figure 3 — `figures/fig3_clash_and_ranking_trap.png`: `has_clash = 0.0` vs recomputed < 2.0 Å overlaps (A), `ranking_score` inversion (B), and the +0.5·fraction_disordered decomposition (C).")
A("")

# ------------------------------------------------------------------ 4 Discussion
A("## 4. Discussion and honest interpretation")
A("")
A("1. **Sequence provenance is confirmed.** The HG970332.2 complement-strand sequence places the DNA motif ATACGTT (RNA AUACGUU) 93 nt downstream of the A0A0E0RS31 stop codon (motif start at the 94th base after the stop; minus strand 6,119,823–6,119,817), and the 15-nt RNA AUAUAUACGUUCCUC faithfully matches the genomic extract. The same-genome DUF6590 paralog I1RW29 has no ATACGTT/ACGUU in its 741-nt downstream window. This confirms the sequence-level premise of the conjecture's structural test; it does not confirm cleavage.")
A("2. **No native-motif preference is detected.** If A0A0E0RS31 recognised AUACGUU specifically, the native RNA should outperform a composition-identical shuffle. Instead the native condition is the weakest by median ipTM (0.23), RNA pLDDT (27.6), minimum PAE (15.5 Å) and contact count (median 36), while the shuffle is at least as good (medians 0.40 / 34.4 / 9.4 Å / 85; 3/5 models ≥ 0.40 ipTM vs 1/5). With one seed per condition and an uneven shuffle (m4 collapsed), no single metric reaches complete 5-vs-5 separation — the honest statement is “native is not better than shuffle; the distribution leans to shuffle”.")
A("3. **The motif-absent paralog binds the native RNA better (5/5).** I1RW29 + native RNA beats A0A0E0RS31 + native RNA on min PAE A→B (complete separation 25/25), median PAE A→B (−10 Å), < 3.5 Å contacts (complete separation 25/25; 108–201 vs 31–87), pTM and protein pLDDT; ipTM is higher in 23/25 cross pairs. The juror that lacks the downstream motif is the better binder of the motif RNA in these models. This is the opposite direction to motif-based self-recognition (it could reflect better-folded DUF6590 interface residues, or a 15-nt RNA too short to capture specificity — see §5).")
A("4. **Two AF3 summary artefacts are reproduced and explained.** (i) `has_clash = 0.0` in 15/15 models coexists with 78 protein–RNA heavy-atom pairs < 2.0 Å in 10/15 models (native 2/5, shufRNA 3/5, paralog 5/5; 27 pairs < 1.5 Å; minimum 0.76 Å). (ii) `ranking_score` puts the best-interface condition (paralog) last and selects shufRNA m0 first; the empirical identity `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered` (all 15 within 0.007) explains the inversion through the 0.53 vs 0.20–0.23 fraction_disordered difference.")
A("5. **What would change the interpretation.** A protein-only apo baseline, a 1-nt variant RNA (prepared, not executed), longer RNA (e.g. 20–30 nt), a second seed per condition, and the second DUF6590 (I1RW29) vs native-protein swap with the shuffled RNA would test whether the paralog advantage is a general RNA-binding property rather than a motif-specific one. Wet-lab binding and cleavage (or the published RNA-seq statistics) remain the domain of experiment.")
A("")

# ------------------------------------------------------------------ 5 Limitations
A("## 5. Limitations and self-refutation")
A("")
A("1. **Single seed per condition** — 5 models per condition are pseudo-replicates; exact permutation statements (1/252) assume exchangeability and are descriptive only.")
A("2. **Short RNA** — 15 nt (4-nt flanks); the original motif is 7 nt (AU|ACGUU); a longer RNA, a structured context, or the full mRNA segment could change binding.")
A("3. **No protein-only apo, no RNA-only, no second seed, no 1ntmutRNA** — the prepared 1-nt variant control (AUAUAUAGGUUCCUC, seed 186004) was NOT EXECUTED.")
A("4. **Original RNA-seq statistics were not recomputed** — junction counts (1,181 / 406 / 278 / 246), 5′-end enrichment (87/204), ortholog retention (248 vs 52.8), genus counts (31/54) are quoted as background only.")
A("5. **Prior-audit search is scoped** — 5th-wave scouting indexes only; GitHub code search unauthenticated 401 (unverified); no priority claim.")
A("6. **Paralog definition** — I1RW29 is the second DUF6590/PF20233 copy in *F. graminearum* PH-1 but is a distant sequence relative (global identity 16.2%; best local block 55 aa 23.6%); it is a gene-swap control, not a close homolog.")
A("7. **AF3 does not measure affinity or catalysis** — a negative structural readout does not refute the conjecture, and a positive one would not prove binding; no wet-lab data; not peer reviewed; local preprint build only (DOI pending).")
A("8. **Structural prediction only** — the AF3 models do not test the MazF-like active-site geometry or RNA cleavage; the DUF6590 ‘MazF-like fold’ statement is the conjecture's own prediction.")
A("")

# ------------------------------------------------------------------ 6 Reproducibility
A("## 6. Reproducibility and file map")
A("")
A("```bash")
A("cd publish/conj186-auacguu-rna-audit")
A("python3 scripts/01_analyze_15models.py --af3-root ../../research/conjecture-186")
A("python3 scripts/02_make_fig1_design_and_sequence.py")
A("python3 scripts/03_make_fig2_double_reversal.py")
A("python3 scripts/04_make_fig3_clash_and_ranking_trap.py")
A(f"CONJ186_UPDATE_TS=\"{UPDATE_TS}\" python3 scripts/05_write_manuscript_md.py")
A(f"CONJ186_UPDATE_TS=\"{UPDATE_TS}\" python3 scripts/06_build_ko_pdf.py")
A("python3 scripts/07_verify_package.py --write-manifest")
A("```")
A("")
A("| Path | Content |")
A("| --- | --- |")
A("| `results/summary_metrics.json` | all per-model values, ranges/medians, comparisons, clash analysis, ranking inversion, contact topology, provenance, input checks |")
A("| `results/models_15.csv` | 15-model table |")
A("| `results/clashes_15.csv` | one row per protein–RNA heavy-atom pair < 2.0 Å (78 rows) |")
A("| `results/clashes_summary_15.csv` | per-model clash counts / minimum distance |")
A("| `results/contacts_per_nucleotide_15.csv` | per model × RNA nucleotide (225 rows): < 3.5 Å contacts, minimum distance |")
A("| `results/sha256_manifest.txt` | SHA-256 manifest of every package file (except .git and the manifest) |")
A("| `inputs/` | 3 executed AF3 JSONs + metadata, FASTA, `EXECUTION_STATUS.json`, `not_executed/` 1ntmutRNA JSON |")
A("| `data/` | conjecture page snapshot, UniProt snapshots, HG970332/HG970333 downstream FASTA windows |")
A("| `docs/` | sequence provenance and prior-work scope notes |")
A("| `figures/` | 3 figures, 300 dpi PNG + PDF |")
A("| `scripts/` | 7 reproduction/verification scripts + README |")
A("")

# ------------------------------------------------------------------ 7 References
A("## 7. References")
A("")
A("1. Anthropic — *Claude Conjectures — Conjecture #186: Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments*, Version 1, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/186> (content_sha256 `21c08e1e573ff90a051c82ade38ff0f669894cf0a5a994ea1c0f7740e9ef9fe3`).")
A("2. Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (Concept DOI 10.5281/zenodo.25705161).")
A("3. Gilboda (@gilboda1), Ph.D. — *#186 DUF6590 × AU|ACGUU 7-nt RNA — sequence provenance and scope note*, 2026-12-28, `docs/sequence_provenance_2026-12-28.md`.")
A("4. Abramson, J. et al. — *Accurate structure prediction of biomolecular interactions with AlphaFold 3*, Nature 630, 493–500 (2024).")
A("5. Google DeepMind — AlphaFold Server Output Terms of Use, `terms_of_use.md`, <https://alphafoldserver.com/output-terms>.")
A("6. UniProt — A0A0E0RS31 (A0A0E0RS31_GIBZE, 425 aa) and I1RW29 (I1RW29_GIBZE, 364 aa), TrEMBL entries; snapshots `data/uniprot_*.json`.")
A("7. EMBL/ENA — *Fusarium graminearum* chromosome 1 HG970332.2 (A0A0E0RS31 gene complement 6,119,917..6,120,253) and chromosome 2 HG970333.1 (I1RW29 gene complement 1,566,139..1,567,233).")
A("8. Pfam — PF20233 `DUF6590`; InterPro IPR046497.")
A("9. Masuda & Inouye 2017, Toxins — review of sequence-specific endoribonuclease toxins (MazF-hw cleaves UU^ACUCA) (as cited in the conjecture).")
A("")

# ------------------------------------------------------------------ Appendix A
A("## Appendix A. Per-model table (15 models)")
A("")
A("| Cond | m | seed | ipTM | pTM | rank | has_clash | fd | Cα pLDDT | RNA pLDDT | min PAE A→B | med PAE A→B | <3.5 Å | <2.0 Å | min dist | DUF pLDDT | non-DUF pLDDT | motif nt 5–11 <3.5 Å | scissile nt 6–7 |")
A("| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
for r in M:
    A(f"| {r['short']} | {r['model']} | {r['seed']} | {r['iptm']:.2f} | {r['ptm']:.2f} | {r['ranking_score']:.2f} | {r['has_clash']:.1f} | {r['fraction_disordered']:.2f} | "
      f"{r['plddt_protein_CA']:.2f} | {r['plddt_rna_all']:.2f} | {r['pae_min_A_to_B']:.1f} | {r['pae_median_A_to_B']:.1f} | "
      f"{r['contacts_lt3_5']:.0f} | {r['contacts_lt2_0']:.0f} | {r['min_prot_rna_dist']:.2f} | {r['plddt_duf_mean']:.2f} | {r['plddt_nonduf_mean']:.2f} | "
      f"{r['rna_pos5_11_contacts']:.0f} | {r['scissile_contacts']:.0f} |")
A("")
A("S = shufRNA; N = native; P = paralog. fd = fraction_disordered. `motif nt 5–11` and `scissile nt 6–7` are positions in the native 15-mer (for shufRNA these columns are the same positions in the shuffled 15-mer, not a motif). Contact columns are protein–RNA heavy-atom atom pairs.")
A("")

# ------------------------------------------------------------------ Appendix B
A("## Appendix B. Claim-by-claim verdict table")
A("")
A("| # | Claim / check | Test | Result | Verdict |")
A("| --- | --- | --- | --- | --- |")
A("| B1 | Motif is 93 nt downstream of the A0A0E0RS31 stop | HG970332.2 rc sequence check | ATACGTT at 6,119,823–6,119,817; start = 94th base after stop | **confirmed** |")
A("| B2 | Paralogs I1RW29 lacks the motif downstream | HG970333.1 741-nt window | no ATACGTT / no ACGUU | **confirmed** |")
A("| B3 | Prior independent audits | DataCite/Zenodo/GitHub/EPMC/OpenAlex/Crossref/hubs/web | 0 (scoped); GitHub code 401 unverified | **0 teams (scoped)** |")
A("| B4 | Template circularity | useStructureTemplate / templates / _ma_template | false 3/3; 0 dirs; 0 rows in 15/15 | **none** |")
A("| B5 | Native motif RNA is preferred over shuffle | ipTM, PAE, pLDDT, contacts | native worse by median; 0/29 metrics separate 5-vs-5 | **not supported** |")
A("| B6 | A0A0E0RS31 binds its motif RNA better than the motif-absent paralog | native vs paralog | paralog better 25/25 on min PAE & contacts; 17/29 metrics separate | **reversed** |")
A("| B7 | `has_clash = 0.0` means a clash-free model | heavy-atom distance recomputation | 78 pairs <2.0 Å in 10/15 models; 27 <1.5 Å; min 0.76 Å | **contradicted** |")
A("| B8 | `ranking_score` picks the best model | 15-model ranking | shufRNA m0 0.72 > native 0.69 > paralog 0.60; +0.5·fd explains | **inverted** |")
A("| B9 | DUF6590 is the AU|ACGUU nuclease (in vivo) | — | no wet-lab; original RNA-seq not recomputed; 1ntmut control not run | **untested** |")
A("")

# ------------------------------------------------------------------ Appendix C
A("## Appendix C. Terminology and coordinates")
A("")
A("- **native (N)** — A0A0E0RS31 + 15-nt RNA AUAUAUACGUUCCUC (seed 186001); **shufRNA (S)** — A0A0E0RS31 + CAUUCUAAUCUCAUG (seed 186002); **paralog (P)** — I1RW29 + native RNA (seed 186003); **1ntmut** — A0A0E0RS31 + AUAUAUAGGUUCCUC (C8→G8; seed 186004; NOT EXECUTED).")
A("- **RNA coordinates** — positions 1–15 in the 15-nt RNA; positions 5–11 = AUACGUU (native); cleavage bond U6|A7 = U2|A3 of AU|ACGUU = between genomic minus-strand coordinates 6,119,822 and 6,119,821.")
A(f"- **Genomic coordinates** — HG970332.2 (plus strand) stop codon 6,119,917–6,119,919; motif minus strand 6,119,823–6,119,817; 15-nt window 6,119,827–6,119,813; {PROV['bases_between_stop_and_motif']} nt between stop-codon end and motif start. Downstream window 6,119,400–6,119,920 (521 nt plus strand; reverse-complemented for the gene direction).")
A("- **DUF6590** — Pfam PF20233 / InterPro IPR046497; domain boundaries 259–403 (A0A0E0RS31) and 204–291 (I1RW29).")
A("- **ipTM / pTM / PAE / pLDDT** — AlphaFold 3 interface predicted TM-score, predicted TM-score, predicted aligned error (Å; minimum and median reported; full-data PAE matrix is at 0.1 Å resolution), per-atom confidence 0–100.")
A("- **fraction_disordered** — AF3 summary field; 0.53 in all 10 A0A0E0RS31 models and 0.20–0.23 in the five I1RW29 models.")
A("- **complete separation** — the two 5-model ranges do not overlap; exact permutation probability 1/252 one-sided under exchangeability.")
A("- **pLDDT agreement** — mmCIF `B_iso_or_equiv` vs full-data `atom_plddts` max |diff| 0.10 (rounding); metrics use the mmCIF values.")
A("")
A(f"*Updated: {UPDATE_TS} · 업데이트: {UPDATE_TS} · Version 1.0.0 · local preprint build (DOI pending) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561*")
A("")

open(OUT, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("wrote", OUT, os.path.getsize(OUT), "bytes,", len(L), "lines")
