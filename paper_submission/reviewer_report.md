# Final Review Report: `main_final.tex`

Reviewer-style assessment of the 6-page version of *Privacy-Preserving Multimodal Federated Learning for Robust Detection of AI-Generated Phishing Attacks*. The earlier versions (`main (1).tex` 9 pages, `main_6page.tex` 5 pages) are preserved. The only edit made to them is the PhishPLENS DOI correction.

Compiled PDF: `main_final.pdf`, 6 pages including references, no overfull boxes, no unresolved references.
Tools: portable Tectonic 0.17.0. The layout is at the page limit, so re-check the page count once with the venue's TeX distribution.

## 1. Remaining weaknesses (what a reviewer would still criticise)

| # | Weakness | Severity | Can it be fixed with existing evidence? |
|---|---|---|---|
| W1 | No phishing result exists. All measurements are generic spam versus legitimate email on one held-out source (CEAS_08). The title promises more than the evidence supports. | Critical | No. It needs new, verified data. The paper states this in the abstract, introduction and Section VII. A subtitle such as "A Review and Research Framework with Preliminary Baselines" is advisable. |
| W2 | No federated, privacy, robustness, multimodal-learning or AI-generated-text experiment. These are proposed only. | Critical | No. They need implementation and data. |
| W3 | The proposed bucketed secure aggregation is not novel as an algorithm (bucketing, secure aggregation, DP and privacy-preserving Byzantine-robust FL all exist). It is argued, not proven or tested. | Major | Partly. The paper now says this explicitly and gives conditions (breakdown bound, noise-versus-Krum distance), but there is no experiment. |
| W4 | The QFedPhish section is conceptual. The uploaded base-paper PDF is not in the project, so its hyperparameters, results and exact secure-aggregation/Krum arrangement could not be checked. "To our reading" qualifiers mark the claims that depend on this. | Major | No, until the PDF is available to cross-check. |
| W5 | The literature review is a single-reviewer, relevance-ranked scoping search (200 records screened by title/abstract, 6 retained). It is not a systematic review and gives no recall guarantee. | Major | No. It is disclosed in the paper. |
| W6 | Statistical power. LR runs are deterministic, so five seeds give no variance for LR. There are no confidence intervals or significance tests. Validation has only 1,732 emails. | Moderate | Partly. Intervals could be bootstrapped from saved models, but no per-example predictions were saved and I did not add new analyses to the paper. |
| W7 | The explanation of the validation-to-test gap is hypothesis, not demonstration (source shift, prior shift, lexical cues). No controlled experiment separates the causes. | Moderate | Not without new experiments (for example, re-training with test-prior-matched resampling, or per-source ablations). |
| W8 | Features are a fixed 47-term vocabulary plus 24 numeric indicators. This is not learned text or multimodal representation. | Moderate | No. |
| W9 | PhishPLENS, the only promising mixed-class source, is unacquired and its annotation, per-channel counts, source-family IDs and consent are unverified. | Major | No. Needs the author response (see the earlier author-request draft). |
| W10 | The related-work table has many "n/s" cells, because the paper's evaluation details were only available from abstracts for several works. | Minor | Partly, by reading the full texts. |
| W11 | Upstream reuse rights for CEAS_08, Ling-Spam and SpamAssassin are unresolved. | Minor | No. |

## 2. Changes made in `main_final.tex`

1. **Literature-review method (priority 1).** Added a verifiable method paragraph with the five exact queries, databases (Crossref journal articles from 2017, and arXiv), search date (20 December 2026), top-20 screening per query and database (200 records, 153 unique titles), inclusion and exclusion criteria, the six retained works, and an explicit "not a systematic review" disclaimer. The raw log is saved in `literature_search_log.json`, produced by `literature_search.py`.
2. **Structured comparison table (priority 2).** Added Table I with modality, learning approach, privacy mechanism, evaluation reported and limitation for nine prior works plus two rows for this paper (implemented versus proposed). Unstated items are marked "n/s".
3. **Dataset validity as a contribution (priority 3).** Added a dedicated section with six criteria (V1 to V6), a table assessing seven corpora, and a confound analysis. All of its counts are re-verified (Section 4).
4. **Bucketed secure aggregation (priority 4).** Rewrote Section V to state the visibility conflict (secure aggregation exposes only sums, Krum needs pairwise distances) and the bucketed composition. It adds the Krum breakdown condition B ≥ 2f+3, the noise-versus-Krum-distance cost (2dσ²C²/s²), post-processing of the DP guarantee, and an explicit "no new algorithm" novelty statement.
5. **Numerical audit (priority 5).** Recomputed the error counts from the saved models (Section 4 below). The text now separates error occurrences from distinct records and from duplicate components.
6. **PhishPLENS DOI (priority 6).** Corrected the v1.0 DOI to 10.5281/zenodo.23579138. The previous 10.5281/zenodo.23579137 is the concept DOI. DataCite confirms 138 has version 1.0 and "IsVersionOf" 137. The correction was also applied to `main_6page.tex` and `main (1).tex`.
7. **Interpretation (priority 7).** The gap, low recall and ablation findings now have concrete supporting numbers:
   - Lexical features raise validation macro-F1 by 4.37 points but lower test macro-F1 by 4.99.
   - 55.3% of test spam is missed in every RF run.
   - Duplicate leakage is ruled out as the cause of the gap, so in-source optimism is the leading hypothesis.
8. **Abstract, introduction, contributions, discussion, conclusion (priority 8).** Added RQ1 to RQ3, a restated contribution list, and a threats-to-validity list that now includes the review limitation.
9. **Consistent proposed-versus-implemented labelling (priority 9).** Applied across the abstract, status table (Table II), Table I, Section V and the conclusion.
10. **Formatting (priority 10).** IEEEtran template and notation checked. The attention equation was converted to inline form. Tables were checked for overflow (Table V's overfull box was fixed). The figure panel was checked for readability, and the legend that overlapped the bars was moved.

The 6-page limit was met by removing the QFedPhish concept figure and the proposed-architecture figure (both remain in `main_6page.tex` and `main (1).tex`), the split table (folded into text) and the standalone confusion table.

## 3. Reference verification (priority 6)

| Verification source | References |
|---|---|
| Crossref metadata (title, authors, venue, volume/pages) | QFedPhish (vol. 72 no. 1 pp. 211–222), Heiding, Sahingoz, Benavides-Astudillo, Brissett, Ayodele, Thapa (Sensors 23(9) 4346), Yi (Cybersecurity 9(1) 10), Craven (Future Internet 18(12) 653), Zhu/BPFLH (TDSC 23(3) 6103–6118), Yuan (Electronics 15(2)), Oseledets, Klimt, Bonawitz, Abadi, Mironov (by DOI) |
| Publisher/proceedings page | McMahan (PMLR 54:1273–1282), Bagdasaryan (PMLR 108:2938–2948), Yin (PMLR 80:5650–5659) |
| arXiv metadata | Hazell 2305.06972, Sanh 1910.01108, Androutsopoulos cs/0006013, Stoudenmire 1605.05775, Sun (FedPB) 2110.06025. The arXiv comments confirm Li (MLSys 2020), Karimireddy (ICLR 2022) and Mehta (ICLR 2022). |
| Not independently re-verified this session | Blanchard (NeurIPS 30, 2017; the arXiv title differs from the published title, which is cited from the NeurIPS record), Rahimi & Recht (NeurIPS 20, pp. 1177–1184). Please spot-check them. |
| Repository or web sources | Nazario, SpamAssassin, phishing_pot, e-phishGen (commit ce62004 from the local manifest), PhishPLENS (Zenodo and DataCite). Web pages were accessed in earlier sessions. |

Removed because the 6-page text no longer uses them: Nie et al., Zhu (deep leakage), Bagdasaryan (threat) and Rodríguez-Barroso, the Lyu survey, Hsu, and PhishHaven. They remain in the longer versions.

## 4. Numerical audit (priority 5)

`audit_numbers.py` reloads the five saved models per task and the benchmark, then compares against the saved results. Output is in `numeric_audit.json`.

| Claim | Result |
|---|---|
| Per-seed confusion matrices | All 10 recomputed matrices equal the saved `baseline_evaluation.json` values. |
| RF false negatives per seed | 13,132 / 13,521 / 13,687 / 13,590 / 13,557. Summed occurrences: 67,487. |
| **11,882 recurring false negatives** | **Confirmed.** It is the number of distinct test spam records missed in all five RF runs (11,882 unique benchmark IDs, 55.32% of 21,478 test spam). |
| Union of false negatives | 14,662 distinct records missed at least once. |
| False positives | 1,567 distinct in all five runs, 2,613 in at least one run. |
| Unique emails versus occurrences | The 11,882 are unique records but not independent emails: they fall in 8,080 duplicate components, and the 14,662 fall in 10,685. The paper now says so. |
| Error features | Text characters 1,043 versus 383, URL characters 401 versus 12, "click" 0.79% versus 39.38%: confirmed. |
| Validation-selected thresholds | All 10 thresholds and test results reproduced. For RF: threshold mean 0.4844 (SD 0.0348), test spam F1 55.29% (SD 9.88), accuracy 62.60% (SD 5.68). |
| Baseline and ablation tables | Generated from the saved CSVs, so they cannot drift from them. They match the values you supplied. |
| Confounding counts | Recomputed from the legacy `real_phishing` test split: HTML in 1,945 of 1,975 PhishingPot candidates and 6 of 17,312 CEAS legitimate emails; Reply-To in 392 candidates and in no CEAS legitimate email. |
| Search counts | 200 records screened, 153 unique titles (computed from the log). |

Note on wording: "recurring false negatives" means distinct records missed in all five runs. It does not mean 11,882 independent emails.

## 5. Issues that cannot be resolved with existing evidence

- Whether the validation-to-test gap is due to source shift, prior shift, lexical cues, or all three.
- How QFedPhish combines secure aggregation with Krum, and its exact hyperparameters. This needs the base-paper PDF.
- PhishPLENS label provenance, per-channel counts, source-family IDs, field coverage and consent.
- Any claim about phishing, AI-generated phishing, multimodal benefit, FL benefit, privacy or robustness.
- Per-example predictions and timings, which were not saved by the earlier runs.

## 6. Files

- `main_final.tex` / `main_final.pdf`: final 6-page version.
- `literature_search.py` / `literature_search_log.json`: search log and its script.
- `audit_numbers.py` / `numeric_audit.json`: numerical audit and its output.
- `make_6page_assets.py`, `make_tables.py`, `make_figures.py`: generate the figures and tables from saved artifacts.
- `figures/` and `generated/`: figures and table fragments generated from the saved artifacts.
