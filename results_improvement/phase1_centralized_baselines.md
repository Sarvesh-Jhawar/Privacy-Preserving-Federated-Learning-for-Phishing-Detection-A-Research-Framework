# Phase 1 Centralized Baselines — Readiness Disposition

**Assessment date:** 2026-12-17  
**Task assessed:** `generic_spam` versus `legitimate`  
**Disposition:** **BLOCKED — no model training or test evaluation performed**

## Decision

The current `generic_spam` partitions are **not eligible for centralized training under the repository's readiness gate**. The live, read-only gate reports `training_allowed: false` for validated manifest `2ba0fd32346824398e7e89fd0de68a653bd54f3e0fd6714f29da73593f8f3e5e`.

The source-specific labels and class coverage are correct, and there is no detected train/test or validation/test overlap. However, the existing training/validation partitions have duplicate-similarity candidates crossing them, and all three partitions contain repeated exact-content rows. The loader deliberately refuses to fit models in this state. I did not bypass that gate.

This is a **generic spam detection** task only. No result from it would be called phishing detection.

## Dataset labels and class distribution

The experiment loader consumes `validated_label` and verifies source-specific semantics. It does not use `data/label_mapping.json` or globally map raw label `1` to phishing.

| Split | Rows | Legitimate | Generic spam | Generic-spam share |
|---|---:|---:|---:|---:|
| Train | 6,934 | 5,197 (74.95%) | 1,737 (25.05%) | 25.05% |
| Validation | 1,734 | 1,295 (74.68%) | 439 (25.32%) | 25.32% |
| Test | 39,154 | 17,312 (44.22%) | 21,842 (55.78%) | 55.78% |

| Split | Source family | Legitimate | Generic spam | Total |
|---|---|---:|---:|---:|
| Train | Ling.csv | 1,912 | 370 | 2,282 |
| Train | SpamAssasin.csv | 3,285 | 1,367 | 4,652 |
| Validation | Ling.csv | 489 | 88 | 577 |
| Validation | SpamAssasin.csv | 806 | 351 | 1,157 |
| Test | CEAS_08.csv | 17,312 | 21,842 | 39,154 |

All sources represented in each split contain both task labels. Raw source label `0` maps to legitimate/ham; raw source label `1` maps to `generic_spam` for Ling, SpamAssassin, and CEAS. These are source-documented ham/spam meanings, not phishing labels.

## Split and duplicate audit

| Split pair | Shared source families | Exact-content groups crossing | Shared 200-character fingerprints | SimHash signature pairs (Hamming distance ≤3) | SimHash row pairs |
|---|---|---:|---:|---:|---:|
| Train / validation | Ling.csv, SpamAssasin.csv | 0 | **33** | **17** | **22** |
| Train / test | None | 0 | 0 | 0 | 0 |
| Validation / test | None | 0 | 0 | 0 | 0 |

| Partition | Repeated exact-content rows | Exact duplicate groups | Repeated 200-character-fingerprint rows |
|---|---:|---:|---:|
| Train | **10** | 10 | 82 |
| Validation | **2** | 2 | 8 |
| Test | **396** | 113 | 4,867 |

Train and validation intentionally share the two development sources. CEAS_08 is source-held-out for testing, and both classes occur within that test source. The similarity report finds **no train/test or validation/test leakage** by its exact-content, fingerprint, or SimHash-distance checks. It does find 33 shared fingerprints and 17 SimHash signature pairs (22 row pairs) between train and validation. Those fingerprint/SimHash matches are candidates, not adjudicated duplicate messages; the readiness gate nevertheless blocks them pending group-aware resolution. Exact duplicate rows within train, validation, and test are also gate blockers.

## Exact readiness blockers

The current loader returned these five blockers:

1. Train/validation have **33 shared 200-character fingerprints**.
2. Train/validation have **17 SimHash signature pairs at Hamming distance ≤3** (22 matching row pairs).
3. Train contains **10 repeated exact-content rows**.
4. Validation contains **2 repeated exact-content rows**.
5. Test contains **396 repeated exact-content rows** across 113 exact-content groups.

No class-mapping, class-coverage, weak-label, or test-source-family-overlap blocker was found for this task. Separate from these computational gates, the source manifest says CEAS has no explicit license located, Ling has no clear reusable redistribution license, and SpamAssassin retains original-sender copyright/no clear reusable license. Resolve those terms before redistribution or publication of data; do not interpret this report as legal clearance.

## Model support and requested metrics

The existing centralized runner supports Logistic Regression and Random Forest using the validated partitions, but it cannot run until the gate passes. Its current outputs do not include per-example prediction files or measured training/inference time.

The repository's PyTorch `FederatedEmailMLP` has a fixed output label tuple `("legitimate", "phishing")` and is used by the federated pipeline. There is no existing centralized generic-spam neural baseline wired to this task. Reusing that model for generic spam would require changing its label contract and adding a centralized training/evaluation path; it is not an already-supported neural baseline for this experiment.

| Model | Training status | Accuracy / precision / recall / F1 / ROC-AUC | Confusion matrix | Training / inference time | Predictions |
|---|---|---|---|---|---|
| Logistic Regression | Not run — blocked | Not measured | Not generated | Not measured | Not generated |
| Random Forest | Not run — blocked | Not measured | Not generated | Not measured | Not generated |
| Neural baseline | Not run — no centralized generic-spam implementation | Not measured | Not generated | Not measured | Not generated |

No model configuration, predictions, model artifacts, or metric CSV/JSON were generated because no eligible experiment ran. Reporting estimates or placeholder values as results would be misleading.

## Smallest safe correction

Preserve the existing source files and partitions. Create a **new, derived, versioned group-aware benchmark** and rerun the readiness check:

1. Resolve train/validation similarity components. Keep each exact-content, shared-fingerprint, and Hamming-distance-≤3 candidate component wholly in one split. Because approximate matches can be false positives, retain the evidence and group them conservatively rather than relabeling or silently deleting them. Investigate any component that mixes labels; do not reconcile conflicting labels automatically.
2. Remove repeated exact-content rows from each derived partition using a deterministic representative policy, or implement an explicitly validated group-weighted evaluation path. Keep the original CSVs untouched and retain source/provenance/hash fields in the derived manifest.
3. Recheck both classes in every split and within every represented source; recompute all cross-split exact, fingerprint, and SimHash checks; hash the new manifests. Keep CEAS_08 wholly held out and do not use test results for tuning.
4. Resolve data-use terms for the three source corpora before publication or redistribution.
5. Only after the unchanged readiness gate passes, fit Logistic Regression and Random Forest on the same train manifest, use validation only for prespecified choices, and evaluate once on the held-out test manifest. Add prediction and timing outputs before claiming those requested deliverables. Treat a neural baseline as out of scope unless a generic-spam-compatible centralized implementation already exists or is separately approved and validated.

## Evidence inspected

- [Dataset audit](./dataset_audit_report.md)
- [Experimental readiness report](./experimental_readiness_report.md)
- [Dataset acquisition report](./dataset_acquisition_report.md)
- [Validated generic-spam summary](../data/validated/generic_spam/summary.json)
- [Validated generic-spam source manifest](../data/validated/generic_spam/source_manifest.json)
- [Validated-experiment readiness gate](../ml/evaluation/validated_experiments.py)
- [Centralized baseline implementation](../ml/models/baseline.py)
- [Centralized runner](../scripts/run_centralized_seed_sweep.py)
- [PyTorch model](../ml/models/federated_model.py)

No source CSV, split, label, model, or existing result artifact was changed for this assessment. No model training was attempted.
