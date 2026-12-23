# Dataset Validation Follow-up

## Scope and reproducibility

This is a non-destructive review of the prepared CSV splits. No model was
trained, no labels were changed, and source records and original splits
were not modified. The deduplicated and group-aware CSVs are derived
review artifacts; provenance columns and source SHA-256 values are retained.

- Input directory: `data\validated`
- Review sample seed: `42`
- PhishingPot manual-review sample size: `100`
- Candidate population: `1975`

## SimHash pair-count diagnosis

The candidate-band algorithm uses four disjoint 16-bit bands. Any two
64-bit signatures with Hamming distance at most 3 must share at least one
band; candidate pairs are deduplicated before the exact distance check.
The count is therefore not inflated by repeated bucket visits.

The large generic-spam count is dominated by rows with exactly identical
SimHash signatures, not by distinct-signature near matches. The SimHash
builder uses only the first 200 normalized tokens and samples five-token
shingles at five-token intervals. Repeated prefixes/templates can therefore
produce repeated signatures even when normalized full contents differ;
this is prefix truncation, not a cryptographic hash collision.
Treat this count as signature-level similarity evidence, not as a count of
confirmed duplicate emails.

| Partition | Rows | Same-signature pairs | Distinct-signature pairs (Hamming <= 3) | Total SimHash pairs | Exact normalized duplicate rows |
|---|---:|---:|---:|---:|---:|
| generic_spam/test | 39,154 | 1,433,982 | 1,530 | 1,435,512 | 396 |
| real_phishing/test | 19,287 | 997 | 192 | 1,189 | 215 |

The three most frequent generic-spam signatures show content
diversity despite identical signatures:

| Signature | Rows | Unique normalized content groups | Unique first-200-token prefixes | Median body characters |
|---|---:|---:|---:|---:|
| `cfd35b4dfef4ce6d` | 986 | 986 | 1 | 3,879.0 |
| `4855d3d086189a3d` | 980 | 980 | 1 | 3,898.0 |
| `7d43f3a81f1c8e6d` | 960 | 960 | 1 | 3,895.0 |

The profile is based on normalized token prefixes; email text is not
reproduced in this report. This diagnostic does not assert that
those emails are exact duplicates.

## Real-phishing test deduplication and groups

- Original test rows: `19,287`.
- Exact normalized-content duplicate groups: `117`.
- Duplicate rows beyond one representative per label: `215`.
- Exact-deduplicated test rows: `19,072`.
- Exact duplicate label-conflict groups: `0`.
- SimHash connected components: `18,667` total, `432` multirow; `1,052` rows are in multirow components.
- SimHash component label-conflict groups: `0`.

The exact-deduplicated dataset keeps one deterministic row per
normalized-content hash and label. Conflicting labels, if present,
are retained separately and flagged rather than reconciled. The
group-aware file keeps every original test row and adds SimHash
connected-component IDs; component membership is transitive.

### Real-phishing test composition

| Version | Source | Label | Rows | Share of test |
|---|---|---|---:|---:|
| Original | CEAS_08.csv | legitimate | 17,312 | 89.76% |
| Original | PhishingPot | phishing | 1,975 | 10.24% |
| Exact-deduplicated | CEAS_08.csv | legitimate | 17,280 | 90.60% |
| Exact-deduplicated | PhishingPot | phishing | 1,792 | 9.40% |

## Source and label composition across all splits

PhishingPot's existing `verified_phishing` status denotes deterministic
evidence-rule classification only; it is not human adjudication.

| Dataset | Split | Source | Source label | Validated label | Status | Rows |
|---|---|---|---|---|---|---:|
| real_phishing | train | Ling.csv | 0 | legitimate | source_documented | 1,927 |
| real_phishing | train | Nazario.csv | 1 | phishing | source_documented | 1,247 |
| real_phishing | train | SpamAssasin.csv | 0 | legitimate | source_documented | 3,269 |
| real_phishing | validation | Ling.csv | 0 | legitimate | source_documented | 474 |
| real_phishing | validation | Nazario.csv | 1 | phishing | source_documented | 318 |
| real_phishing | validation | SpamAssasin.csv | 0 | legitimate | source_documented | 822 |
| real_phishing | test | CEAS_08.csv | 0 | legitimate | source_documented | 17,312 |
| real_phishing | test | PhishingPot |  | phishing | verified_phishing | 1,975 |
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

### Split-level class distribution

| Dataset | Split | Validated label | Rows | Split share |
|---|---|---|---:|---:|
| ai_generated | test | legitimate | 8,398 | 50.54% |
| ai_generated | test | phishing | 8,218 | 49.46% |
| generic_spam | test | generic_spam | 21,842 | 55.78% |
| generic_spam | test | legitimate | 17,312 | 44.22% |
| generic_spam | train | generic_spam | 1,737 | 25.05% |
| generic_spam | train | legitimate | 5,197 | 74.95% |
| generic_spam | validation | generic_spam | 439 | 25.32% |
| generic_spam | validation | legitimate | 1,295 | 74.68% |
| real_phishing | test | legitimate | 17,312 | 89.76% |
| real_phishing | test | phishing | 1,975 | 10.24% |
| real_phishing | train | legitimate | 5,196 | 80.65% |
| real_phishing | train | phishing | 1,247 | 19.35% |
| real_phishing | validation | legitimate | 1,296 | 80.30% |
| real_phishing | validation | phishing | 318 | 19.70% |

## Leakage re-check

Source, exact normalized-content, 200-character fingerprint, and
SimHash checks were recomputed for the original partitions. The same
checks were repeated for real-phishing train/validation against the
exact-deduplicated test artifact. Full pairwise details are in
`dataset_validation_review.json`; zero source overlap is not claimed
for train versus validation because those splits intentionally share
training sources.

| Dataset / test version | Split pair | Source overlap | Exact content overlap | 200-char fingerprint overlap | Same-signature row pairs | Distinct-signature near row pairs | Total SimHash row pairs | Source-family overlap |
|---|---|---|---:|---:|---:|---:|---:|---|
| real_phishing / original | train_validation | Ling.csv, Nazario.csv, SpamAssasin.csv | 0 | 32 | 3 | 2 | 5 | True |
| real_phishing / original | train_test | none | 0 | 0 | 0 | 0 | 0 | False |
| real_phishing / original | validation_test | none | 0 | 0 | 0 | 0 | 0 | False |
| generic_spam / original | train_validation | Ling.csv, SpamAssasin.csv | 0 | 33 | 16 | 6 | 22 | True |
| generic_spam / original | train_test | none | 0 | 0 | 0 | 0 | 0 | False |
| generic_spam / original | validation_test | none | 0 | 0 | 0 | 0 | 0 | False |
| ai_generated / original | train_validation | none | 0 | 0 | 0 | 0 | 0 | False |
| ai_generated / original | train_test | none | 0 | 0 | 0 | 0 | 0 | False |
| ai_generated / original | validation_test | none | 0 | 0 | 0 | 0 | 0 | False |
| real_phishing / exact-deduplicated | train_validation | Ling.csv, Nazario.csv, SpamAssasin.csv | 0 | 32 | 3 | 2 | 5 | True |
| real_phishing / exact-deduplicated | train_test | none | 0 | 0 | 0 | 0 | 0 | False |
| real_phishing / exact-deduplicated | validation_test | none | 0 | 0 | 0 | 0 | 0 | False |

Train/validation splits intentionally share source datasets. Their
exact normalized-content overlap is zero, but real-phishing has 5
SimHash candidate row pairs (3 equal-signature and 2 distinct-signature)
and 32 shared 200-character fingerprints; generic spam has 22 candidate
pairs (16 equal-signature and 6 distinct-signature) and 33 shared
fingerprints. These are review candidates, not confirmed duplicate
emails; no rows were removed based on these weak similarity signals.

## PhishingPot manual review

A deterministic SHA-256-ranked sample of `100` from `1975` PhishingPot heuristic phishing candidates is in
`phishing_pot_manual_review_sample.csv`. The existing label is named
`validated_label`; reviewer fields are blank/pending. The evidence
rules are not human review, and no labels were automatically changed.

## Limitations

- Exact normalized-content deduplication does not establish semantic identity.
- SimHash connected components are candidate groups, not adjudicated duplicates.
- PhishingPot labels remain heuristic until a reviewer records an independent decision.
- This review did not train or evaluate a model.
