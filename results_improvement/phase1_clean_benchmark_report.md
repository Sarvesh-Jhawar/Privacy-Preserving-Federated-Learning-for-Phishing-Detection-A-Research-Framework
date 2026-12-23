# Phase 1 Clean Generic-Spam Benchmark

**Created:** 2026-12-17  
**Benchmark:** `generic_spam_phase1_v1`  
**Task:** Generic spam versus legitimate email; **not phishing detection**  
**Model training:** Not performed  
**Readiness:** **PASS — centralized Logistic Regression and Random Forest are eligible under the existing data gate**

## Result

A new derived benchmark was created at [`data/validated/generic_spam_phase1_v1/`](../data/validated/generic_spam_phase1_v1/). The original validated partitions, original source manifest, and source records were preserved. All 47,822 input rows are accounted for: 47,414 selected representatives remain in the new split files, and 408 exact-content duplicate rows are itemized in `removed_duplicates.csv`.

The existing `inspect_validated_experiment` gate was run against the new directory during generation and rerun independently afterward. It reports `status: ready`, `training_allowed: true`, and no blockers. CEAS_08 remains the exclusive held-out test source. No test records were used to fit a model or tune any setting.

## Before/after rows and class distributions

| Split | Original rows | Original legitimate | Original generic spam | Derived rows | Derived legitimate | Derived generic spam | Net rows |
|---|---:|---:|---:|---:|---:|---:|---:|
| Train | 6,934 | 5,197 | 1,737 | 6,924 | 5,191 | 1,733 | -10 |
| Validation | 1,734 | 1,295 | 439 | 1,732 | 1,297 | 435 | -2 |
| Test | 39,154 | 17,312 | 21,842 | 38,758 | 17,280 | 21,478 | -396 |
| **Total** | **47,822** | **23,804** | **24,018** | **47,414** | **23,768** | **23,646** | **-408** |

The train/validation class counts changed slightly because components that crossed the original boundary were assigned wholly to one side before exact duplicates were reduced. Both classes remain in every split.

## Source composition after grouping and exact deduplication

| Split | Source family | Legitimate | Generic spam | Total |
|---|---|---:|---:|---:|
| Train | Ling.csv | 1,909 | 372 | 2,281 |
| Train | SpamAssasin.csv | 3,282 | 1,361 | 4,643 |
| Validation | Ling.csv | 489 | 86 | 575 |
| Validation | SpamAssasin.csv | 808 | 349 | 1,157 |
| Test | CEAS_08.csv | 17,280 | 21,478 | 38,758 |

Each source present in each split contains both task classes. Test contains only CEAS_08; no train or validation source family appears in test. Source-specific `source_label`, `validated_label`, verification status, `source_sha256`, and other provenance fields were retained. No label was changed.

## Duplicate grouping and representative policy

The builder creates connected components using:

1. Exact normalized-content hash (`content_group`).
2. Equal 200-character fingerprints.
3. SimHash Hamming distance of at most 3. Four 16-bit bands are used to find candidates; exact Hamming distance is checked before joining signatures.

Across all original partitions, the grouping produced **41,643 components**, including **1,669 multirow components containing 7,848 rows**. **37 components** crossed the original train/validation boundary; no component connected development data to the held-out CEAS_08 test source. The 37 components were kept intact, moving 19 original validation rows to train and 19 original train rows to validation before exact deduplication. No component had a validated-label conflict.

The data's SimHash is based on a truncated token prefix, and shared fingerprints/near SimHash matches are candidate similarity evidence rather than proof of identical emails. Accordingly:

- Every connected candidate component is kept wholly in one split.
- Within each component, exact normalized-content groups with a single label retain one deterministic representative, ordered by source, source hash, source filename, content hash, label, content, and stable record ID.
- The **408 removed rows** are exact normalized-content duplicates only. Each is recorded with its original row fields, source provenance, component ID, reason, and retained representative ID in `removed_duplicates.csv`.
- Distinct-content messages connected only by a shared fingerprint or near SimHash are retained together in their assigned split, not silently discarded as duplicates. `duplicate_groups.csv` records the components, methods, sources, labels, and split assignment; each retained record also carries its component ID and group evidence.
- Conflicting exact-content labels are never collapsed. None occurred in this dataset.

## Readiness output

| Gate check | Result |
|---|---|
| Status / training allowed | `ready` / `true` |
| Blockers | None |
| Classes in train, validation, and test | `legitimate`, `generic_spam` |
| Class coverage within every source in each split | Pass |
| Test source family | CEAS_08.csv only |
| Test source-family overlap with train/validation | None |
| Exact-content overlap across split pairs | 0 |
| Shared 200-character fingerprints across split pairs | 0 |
| SimHash ≤3 row/signature pairs across split pairs | 0 |
| Repeated exact-content rows within derived partitions | 0 |
| Weak or relabeled examples | 0 |

Readiness manifest SHA-256: `c5d944d5f65b750c81bfdaf2cba9c696e154cb38c57c6fb4a369ee7c6047fd0e`

| Partition | SHA-256 |
|---|---|
| Train | `e0071af715ddf575dea48ef47f63340a91195326f8ea0bf5d6f3d595c94fadaa` |
| Validation | `37c8576d7dd60eebdb585ec0fb7a89d35ffbc4bfb50cc2c3b97ddd3afa531048` |
| Test | `7f66a67536c23a609412992204cab35d65692c9da386c0a35548d22873699647` |

## Eligibility and next command

The unchanged readiness gate now permits centralized Logistic Regression and Random Forest on this derived generic-spam benchmark using the same fixed train/validation/test manifests. The existing PyTorch classifier remains phishing-specific and is not a generic-spam neural baseline. **No models have been trained yet.**

The centralized sweep runner now accepts an explicit validated task directory through `--dataset-dir`; its default behavior is unchanged. The command below is provided for a later, separately authorized training step and was **not run**:

```powershell
python -m scripts.run_centralized_seed_sweep --task generic_spam --feature-mode full --dataset-dir data/validated/generic_spam_phase1_v1 --seeds 42 43 44 45 46 --output-dir results_improvement/phase1_centralized_seed_sweep_v1
```

The source manifest documents unresolved reuse terms for the upstream corpora. Readiness is a computational/data-integrity pass, not legal clearance; resolve those terms before redistributing source data or publishing it.

## Reproducibility and artifacts

- Builder: [`scripts/create_phase1_clean_benchmark.py`](../scripts/create_phase1_clean_benchmark.py)
- Benchmark manifest and source hashes: [`benchmark_manifest.json`](../data/validated/generic_spam_phase1_v1/benchmark_manifest.json)
- Saved readiness evidence: [`readiness_report.json`](../data/validated/generic_spam_phase1_v1/readiness_report.json)
- Removed-row audit: [`removed_duplicates.csv`](../data/validated/generic_spam_phase1_v1/removed_duplicates.csv)
- Duplicate components: [`duplicate_groups.csv`](../data/validated/generic_spam_phase1_v1/duplicate_groups.csv)
- Input source manifest copy: [`input_source_manifest.json`](../data/validated/generic_spam_phase1_v1/input_source_manifest.json)
- Focused tests: `python -m unittest discover -s tests -p test_phase1_clean_benchmark.py -v`
- Complete test suite: **69 tests passed**

The builder refuses to overwrite an existing output directory and verifies that original partition, summary, and source-manifest hashes remain unchanged during generation.
