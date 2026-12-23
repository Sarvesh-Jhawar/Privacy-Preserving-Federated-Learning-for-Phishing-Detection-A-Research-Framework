# Validated Dataset Audit

**Audit date:** 2026-12-16  
**Scope:** Read-only review of dataset preparation, source/label mappings, split composition, duplicate and leakage checks, preprocessing, provenance artifacts, and the inputs used by current model runners.  
**Disposition:** **Do not use the current pipeline for phishing-specific model training or claims.** No datasets, labels, mappings, models, or prior reports were changed, and no training was run.

Machine-readable evidence and all source/split count records are in [dataset_audit_report.json](./dataset_audit_report.json).

## Executive findings

1. The newer `data/validated` partitions have no detected exact-content, 200-character-fingerprint, or SimHash-distance-3 overlap between train/test or validation/test for the real-phishing and generic-spam tasks. Train/validation still has weak-similarity candidates.
2. The real-phishing test is technically source-disjoint, but class and source are perfectly confounded: all 1,975 positive rows are PhishingPot heuristic candidates and all 17,312 negative rows are CEAS ham. Each test class comes from only one source. This does not isolate phishing behavior from source style or collection artifacts.
3. PhishingPot's `verified_phishing` status is produced by deterministic evidence rules, not human review. The existing AI-reviewed sample contains 40 AI assessments of PHISHING, 46 SPAM, 13 UNCERTAIN, and 1 LEGITIMATE; all 100 human-review statuses remain `PENDING`. No candidate is human-confirmed. AI assessments must remain distinct from ground-truth labels.
4. The current centralized and federated runner scripts use `data/processed` with `data/label_mapping.json`, not `data/validated`. The legacy mapping treats raw label `1` as phishing for generic spam, fraud, and sources whose phishing semantics are not established. Results from that path cannot support phishing-specific claims.
5. PhishingPot review samples 48 and 74 are part of a three-row exact normalized-content group with `sample-4543.eml`. This is within-test duplication, not train/test leakage.

## Scope and artifacts inspected

The audit examined the validated preparation and split logic in [scripts/prepare_validated_datasets.py](../scripts/prepare_validated_datasets.py) and [ml/preprocessing/validated_datasets.py](../ml/preprocessing/validated_datasets.py); the legacy loader and split logic in [ml/preprocessing/prepare_datasets.py](../ml/preprocessing/prepare_datasets.py); and validation, review, and runner logic in [scripts/review_validated_datasets.py](../scripts/review_validated_datasets.py), [scripts/dataset_audit.py](../scripts/dataset_audit.py), [scripts/run_centralized_seed_sweep.py](../scripts/run_centralized_seed_sweep.py), [scripts/run_improved_centralized.py](../scripts/run_improved_centralized.py), [scripts/run_federated_seed_sweep.py](../scripts/run_federated_seed_sweep.py), and [ml/evaluation/labels.py](../ml/evaluation/labels.py).

Relevant data and prior evidence reviewed include `data/label_mapping.json`, `data/processed/summary.json`, the current validated CSV partitions and manifests, `results_improvement/validated_dataset_report.md`, `results_improvement/dataset_validation_review/updated_dataset_validation_report.md`, the PhishingPot AI/manual worklists and review summary, the duplicate-group report, `results_improvement/audit/label_validation_report.md`, older `results/dataset_statistics/dataset_audit_report.*`, and `results/generalization/generalization_report.md`.

The validated split CSVs were recounted directly. Existing audit/review artifacts were compared with those counts. The audit did not edit or regenerate any source data.

## Label semantics and review status

| Source | Source label meaning | Current validated interpretation | Evidence status / limitation |
|---|---|---|---|
| CEAS 2008 | `0` ham; `1` spam | `0` legitimate/ham for real-phishing negatives; `0/1` legitimate/generic spam in the spam task | Source documents spam-versus-ham, not phishing. |
| Ling | `0` legitimate; `1` spam | `0` legitimate; `1` generic spam | Must not map raw `1` to phishing. |
| SpamAssassin | `0` ham; `1` spam | `0` legitimate; `1` generic spam | Must not map raw `1` to phishing. |
| Nazario | Positive-only corpus of hand-classified phishing messages | Source-documented phishing positives | No negative examples from this source in the validated splits. |
| PhishingPot | Mixed unsolicited mail; no original binary phishing ground truth | 1,975 deterministic phishing candidates | `verified_phishing` means a rule matched, not human verification. The dataset includes spam, fraud, malware, and other unsolicited mail. |
| E-PhishLLM | Original `type`: `0` legitimate, `1` phishing | Original types preserved in separate test-only data | Not human adjudication; no generator-heldout identifier. |
| Enron | Local raw `0/1` semantics not established by the source documentation reviewed | Excluded from validated splits | Still included in legacy training data. |
| Nigerian_Fraud | Fraud/419 examples, not established phishing | Excluded from validated splits | Still included as raw-positive legacy training data. |
| `phishing_email.csv` | Derived combined file; local name does not prove component labels | Excluded from validated splits | Still included in legacy training data. |

### PhishingPot AI and human review

The 100-row AI worklist reports **40 PHISHING, 46 SPAM, 13 UNCERTAIN, and 1 LEGITIMATE**. These are AI assessments, not human labels. The worklist records `AI_REVIEWED_NOT_HUMAN_VERIFIED` for AI status, while the separate human fields remain `PENDING` on all 100 records; completed human decisions are zero.

Accordingly:

- The 46 AI-SPAM, 13 AI-UNCERTAIN, and 1 AI-LEGITIMATE records are not counted as confirmed phishing.
- The 40 AI-PHISHING records are also not counted as human-confirmed.
- The 100-record sample must not be extrapolated to all 1,975 heuristic candidates.
- The original heuristic labels remain unchanged in the source dataset. No label was changed during this audit.

### Legacy mapping conflict

[data/label_mapping.json](../data/label_mapping.json) sets `confirm_label_semantics: true` and maps raw label `1` to phishing for CEAS, Enron, Ling, Nigerian_Fraud, SpamAssassin, and `phishing_email`. This contradicts the source-specific meanings above and the newer validated pipeline, which separates generic spam and excludes uncertain/fraud sources.

The current label guard checks the confirmation flag and mapping completeness; it does not establish that the mapping matches each source's provenance. The corresponding audit gate also treats the flag and non-null mappings as sufficient. This allows semantically invalid labels to pass.

## Validated split totals and source composition

### Class totals

| Dataset | Split | Rows | Legitimate | Phishing | Generic spam |
|---|---:|---:|---:|---:|---:|
| real_phishing | train | 6,443 | 5,196 | 1,247 | 0 |
| real_phishing | validation | 1,614 | 1,296 | 318 | 0 |
| real_phishing | test | 19,287 | 17,312 | 1,975* | 0 |
| generic_spam | train | 6,934 | 5,197 | 0 | 1,737 |
| generic_spam | validation | 1,734 | 1,295 | 0 | 439 |
| generic_spam | test | 39,154 | 17,312 | 0 | 21,842 |
| ai_generated | train | 0 | 0 | 0 | 0 |
| ai_generated | validation | 0 | 0 | 0 | 0 |
| ai_generated | test | 16,616 | 8,398 | 8,218 | 0 |

`*` All 1,975 positive rows are PhishingPot heuristic candidates, not independently human-confirmed phishing.

### Per-source and per-label counts

The following table gives source-level counts for every non-empty validated split. `verification_status` is retained to distinguish source-documented labels from deterministic heuristic candidates and original E-PhishLLM types.

| Dataset | Split | Source | Source label | Validated label | Verification status | Rows |
|---|---|---|---:|---|---|---:|
| real_phishing | train | Ling.csv | 0 | legitimate | source_documented | 1,927 |
| real_phishing | train | Nazario.csv | 1 | phishing | source_documented | 1,247 |
| real_phishing | train | SpamAssasin.csv | 0 | legitimate | source_documented | 3,269 |
| real_phishing | validation | Ling.csv | 0 | legitimate | source_documented | 474 |
| real_phishing | validation | Nazario.csv | 1 | phishing | source_documented | 318 |
| real_phishing | validation | SpamAssasin.csv | 0 | legitimate | source_documented | 822 |
| real_phishing | test | CEAS_08.csv | 0 | legitimate | source_documented | 17,312 |
| real_phishing | test | PhishingPot | n/a | phishing* | verified_phishing (rule-based) | 1,975 |
| generic_spam | train | Ling.csv | 0 | legitimate | source_documented | 1,912 |
| generic_spam | train | Ling.csv | 1 | generic_spam | source_documented | 370 |
| generic_spam | train | SpamAssasin.csv | 0 | legitimate | source_documented | 3,285 |
| generic_spam | train | SpamAssasin.csv | 1 | generic_spam | source_documented | 1,367 |
| generic_spam | validation | Ling.csv | 0 | legitimate | source_documented | 489 |
| generic_spam | validation | Ling.csv | 1 | generic_spam | source_documented | 88 |
| generic_spam | validation | SpamAssasin.csv | 0 | legitimate | source_documented | 806 |
| generic_spam | validation | SpamAssasin.csv | 1 | generic_spam | source_documented | 351 |
| generic_spam | test | CEAS_08.csv | 0 | legitimate | source_documented | 17,312 |
| generic_spam | test | CEAS_08.csv | 1 | generic_spam | source_documented | 21,842 |
| ai_generated | test | E-PhishLLM | 0 | legitimate | original_type_preserved | 8,398 |
| ai_generated | test | E-PhishLLM | 1 | phishing | original_type_preserved | 8,218 |

### Legacy `data/processed` path

Legacy processed train contains **125,817** rows from six sources; its test contains **39,154** CEAS-only rows. The raw per-source label counts and effective results under the current mapping are:

| Source | Raw label 0 | Raw label 1 | Split |
|---|---:|---:|---|
| Enron.csv | 15,791 | 13,976 | train |
| Ling.csv | 2,401 | 458 | train |
| Nazario.csv | 0 | 1,565 | train |
| Nigerian_Fraud.csv | 0 | 3,332 | train |
| SpamAssasin.csv | 4,091 | 1,718 | train |
| phishing_email.csv | 39,595 | 42,890 | train source file; 82,485 rows retained after one empty-content rejection |
| CEAS_08.csv | 17,312 | 21,842 | test |

Applying the current global mapping makes legacy train **61,878 raw-0 legitimate / 63,939 raw-1 phishing** and test **17,312 ham / 21,842 generic spam labeled phishing**. These are mapped counts, not valid phishing class counts. The three active runner families and baseline defaults read this legacy path rather than `data/validated`.

## Source-held-out test validity

The real-phishing test has no source overlap with train/validation, but:

- Train/validation positives are all from Nazario; negatives are Ling and SpamAssassin.
- Test positives are all from PhishingPot; negatives are all from CEAS.
- There is exactly one source per test class.
- PhishingPot positives are rule-derived, not human-adjudicated.

Therefore source-disjointness is true in the narrow sense, but the test cannot distinguish phishing signal from source, collection-era, formatting, and modality artifacts. The current `sufficient_for_single_source_held_out_test` status is not sufficient evidence for a robust phishing benchmark; it is based on row thresholds and source-family separation rather than source/class crossing and label independence.

## Exact and near-duplicate leakage

The current checks compare full normalized content groups, 200-character fingerprints, and SimHash candidate pairs at Hamming distance at most 3. Exact normalized-content groups are the strongest signal here; fingerprint and SimHash counts are candidate matches, not adjudicated duplicate emails.

### Between splits

| Dataset | Split pair | Shared exact groups | Shared 200-char fingerprints | SimHash candidate row pairs |
|---|---|---:|---:|---:|
| real_phishing | train / validation | 0 | 32 | 5 (3 identical signatures, 2 distinct near pairs) |
| real_phishing | train / test | 0 | 0 | 0 |
| real_phishing | validation / test | 0 | 0 | 0 |
| generic_spam | train / validation | 0 | 33 | 22 (16 identical signatures, 6 distinct near pairs) |
| generic_spam | train / test | 0 | 0 | 0 |
| generic_spam | validation / test | 0 | 0 | 0 |

No exact, fingerprint, or SimHash-distance-3 train/test or validation/test overlap was detected for these validated tasks. Train/validation candidates remain and should be inspected before treating validation results as independent.

### Within-split duplicates

| Dataset | Split | Extra exact normalized-content rows | Extra 200-char fingerprint rows | SimHash candidate pairs |
|---|---|---:|---:|---:|
| real_phishing | train | 15 | 59 | 26 |
| real_phishing | validation | 6 | 7 | 6 |
| real_phishing | test | 215 across 117 groups | 1,232 | 1,189 |
| generic_spam | train | 10 | 82 | 75 |
| generic_spam | validation | 2 | 8 | 5 |
| generic_spam | test | 396 | 4,867 | 1,435,512 |
| ai_generated | test | 0 | 0 | 0 |

The generic-spam test's 1,435,512 SimHash pairs consist of **1,433,982 same-signature pairs** and 1,530 distinct-signature near pairs. The implementation uses the first 200 normalized tokens and 5-token shingles sampled at 5-token intervals; repeated prefixes/templates can generate many pairs without full-message equality. Do not equate this pair count with 1.4 million confirmed duplicate emails.

The separately generated exact-deduplicated real-phishing test has 19,072 rows (215 fewer than the original 19,287). It does not modify the original split, and existing runners do not currently use that deduplicated copy.

### Samples 48 and 74

The AI review worklist identifiers are stable sample indices, not row positions:

| Review sample | Source file | Source SHA-256 |
|---:|---|---|
| 48 | sample-4524.eml | `02316eb5a17315e7b5a803d048fc23dc5d3759ee593796529d7017fa2424ca4c` |
| 74 | sample-4523.eml | `ddeaa18b853570b5d63c0af9e0047ffdb3dd8d816cd3fcd9a1359de2b651c7ab` |
| additional test member | sample-4543.eml | `5c087d1e0350d7e3da604852132e20007f8d660be46f981e8bcc2ea2bd7a9e18` |

All three are present in real_phishing/test. They have distinct source-file hashes but share exact normalized subject/body content and the same three-row SimHash component. All retain the current heuristic phishing label; this audit did not remove or relabel them.

## E-PhishLLM test isolation and scope

The E-PhishLLM partition is **test-only**: 8,398 legitimate and 8,218 phishing rows, with zero internal train/validation rows. The recorded comparisons found zero exact-content, 200-character-fingerprint, or SimHash-distance-3 overlap with validated real/generic train/validation and legacy processed train/test.

This supports an isolated external test set, not an unseen-generator claim. It is one source/commit and has no whole-generator holdout identifier. The inspected records have no sender, Reply-To, or HTML content; 358 records have a URL regex match. The local `Language` values contain ten language codes, whereas the repository description says English and Italian; resolve that metadata discrepancy before making language-coverage claims.

The existing generalization report appropriately leaves human-written, AI-generated, and human-edited evaluations pending. No generalization results were created in this audit.

## Feature and preprocessing leakage

### Direct target leakage

No direct target/metadata feature leakage was found in the inspected baseline featurizer: the `EmailRecord` is built from subject, body, sender, Reply-To, and HTML. The transform does not pass validated labels, raw source labels, verification fields, source-file identifiers, source names, or AI assessment fields as features.

### Label circularity and source proxies

Direct target leakage is not the primary concern. Instead, the PhishingPot rules inspect credential and urgency phrases, URL signals, sender/link mismatch, external HTML forms, and IP-host URLs. The numeric model features include the corresponding credential, urgency, mismatch, suspicious-token, external-form, and IP-host indicators. A test against these rule labels therefore measures rule replication, not independent human-verified phishing detection.

Modality availability is also source-associated:

| Partition | HTML-bearing rows | Reply-To-bearing rows |
|---|---|---|
| real-phishing train | 4, all legitimate Ling; 0 Nazario positives | 0 |
| real-phishing validation | 2, all legitimate Ling; 0 Nazario positives | 0 |
| real-phishing test | 1,945 PhishingPot positives and 6 CEAS negatives | 392 PhishingPot positives and 0 CEAS negatives |

Thus HTML and Reply-To availability can act as source/class proxies, and positive-class training has little or no support for those modalities. Report modality availability by source and include missingness controls before interpreting any ablation gain.

The inspected fixed-vocabulary TF-IDF setup is not fitted to held-out email content, so direct test-fit leakage was not found. However, the vocabulary/IDF is fitted to a synthetic vocabulary string rather than the training corpus; it is a fixed term representation, not corpus-estimated TF-IDF. The improved diagnostic's scaler is inside a training pipeline.

## Provenance and license limitations

Workspace provenance artifacts record dataset origins and source-file digests. The license information reviewed is not uniform:

- Nazario: CC BY 4.0.
- PhishingPot: CC BY-NC 4.0.
- E-PhishLLM dataset: CC BY 4.0.
- CEAS: no explicit dataset license found in the reviewed materials.
- Ling: no clear general redistribution license; attribution/use agreement is noted.
- SpamAssassin corpus messages remain copyrighted by their original senders; no clear reusable license was found.

A combined secondary-release license does not resolve rights for every upstream component. Preserve source attribution and consult institutional guidance before redistribution or commercial use. PhishingPot's non-commercial condition is especially relevant.

## Material issues and recommended corrections

| ID | Severity | Issue | Evidence / recommended correction |
|---|---|---|---|
| AUDIT-001 | **BLOCKER** | Active model runners use the legacy all-raw-1-is-phishing mapping. | The default runners use `data/processed` and `data/label_mapping.json`; the test's raw-1 CEAS examples are generic spam. Block phishing claims until the active path and source mappings are corrected and evidenced. |
| AUDIT-002 | **BLOCKER** | PhishingPot positives are heuristic, not human-confirmed. | All 1,975 positives are rule-derived; all 100 human review records are pending. Keep heuristic, AI, and human labels separate; obtain independent adjudication. |
| AUDIT-003 | **BLOCKER** | Real-phishing test perfectly confounds source and class. | Nazario/Ling/SpamAssassin train/validation versus PhishingPot-positive/CEAS-negative test. Design a multi-source, class-crossed evaluation. |
| AUDIT-004 | **HIGH** | PhishingPot labels use signals also supplied as model features. | This is circular weak-label evaluation. Use independently adjudicated targets for primary metrics; report weak-label replication separately. |
| AUDIT-005 | **HIGH** | HTML and Reply-To availability are source/class proxies. | Almost all test HTML and all test Reply-To occur in PhishingPot positives; these are absent from positive training. Add source-balanced modality coverage and missingness controls. |
| AUDIT-006 | **MEDIUM** | Exact duplicate-content rows remain in real-phishing test. | 215 extra rows across 117 groups; samples 48/74 share a group with sample-4543. Use a preserved deduplicated copy or group-aware reporting, without deleting raw records. |
| AUDIT-007 | **MEDIUM** | Train/validation weak-similarity candidates remain. | Real: 32 shared fingerprints and 5 SimHash pairs; generic spam: 33 and 22. Inspect candidates or split by validated similarity groups. |
| AUDIT-008 | **HIGH** | Audit reports disagree and readiness gates are too weak. | Older report says ready; later label audit says mapping is insufficient; current validated report only checks minima/source separation. Supersede older readiness claims and strengthen the gate. |
| AUDIT-009 | **MEDIUM** | E-PhishLLM isolation does not establish unseen-generator generalization. | Test-only, one source, no generator holdout, and no HTML/sender fields. Keep it as a separate external stress test; add whole-generator holdouts for generalization claims. |
| AUDIT-010 | **MEDIUM** | Constituent dataset licenses vary or are unclear. | Combined-release metadata does not settle upstream rights. Preserve provenance and obtain rights guidance before redistribution or commercial use. |

## Existing report consistency

- [results/dataset_statistics/dataset_audit_report.md](../results/dataset_statistics/dataset_audit_report.md) and [data/README.md](../data/README.md) say the raw `1` mapping is confirmed and the dataset is ready; this conflicts with CEAS/Ling/SpamAssassin source semantics and later evidence.
- [results_improvement/audit/label_validation_report.md](./audit/label_validation_report.md) correctly cautions that the mapping is insufficient for phishing-specific claims.
- [results_improvement/validated_dataset_report.md](./validated_dataset_report.md) calls the single-source-held-out test sufficient. The source-disjoint observation is true, but the conclusion omits class/source confounding and heuristic positive labels.
- [results_improvement/dataset_validation_review/updated_dataset_validation_report.md](./dataset_validation_review/updated_dataset_validation_report.md) contains the detailed duplicate/composition review; its counts agree with the direct recount.
- [results/generalization/generalization_report.md](../results/generalization/generalization_report.md) correctly leaves generalization pending.

Older readiness conclusions should be marked superseded so they do not conflict with this audit.

## Overall conclusion

The validated splits improve label separation and show no detected exact or near-duplicate test leakage across their split boundaries. That does **not** make the current phishing benchmark ready: the active model runners still use the legacy mapping, the primary test has one source per class, and PhishingPot's positive labels are heuristic and feature-overlapping rather than human-adjudicated. AI assessments are not human labels, and no PhishingPot candidate is currently human-confirmed.

**Keep phishing-specific training and thesis performance claims blocked** until the active training path uses source-verified labels, PhishingPot labels are independently adjudicated or explicitly treated as weak labels, and evaluation addresses source/class and modality confounding. Generic spam-versus-ham and the isolated E-PhishLLM stress test must remain separate tasks. No training was performed.

## External source references

- [CEAS 2008 challenge rules](https://web.archive.org/web/20090216191520id_/http://ceas.cc:80/2008/challenge/live_rules.html)
- [SpamAssassin public corpus README](https://spamassassin.apache.org/old/publiccorpus/readme.html)
- [Nazario phishing corpus README](https://monkey.org/~jose/phishing/README.txt)
- [PhishingPot dataset card at the pinned source revision](https://github.com/rf-peixoto/phishing_pot/blob/9bd4695f987b79e67d72c3b274aa91458b041b52/DATASET_CARD.md)
- [E-PhishGen repository at the pinned source revision](https://github.com/pajola/e-phishGen/tree/ce620041d56b164d0152c8723ac6d77c5d1f0a94)
- [Ling-Spam public archive](https://www2.aueb.gr/users/ion/data/lingspam_public.tar.gz)
