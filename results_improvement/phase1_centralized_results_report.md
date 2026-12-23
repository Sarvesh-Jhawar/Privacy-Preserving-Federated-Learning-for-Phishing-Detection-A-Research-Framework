# Phase 1 Centralized Baseline Results

## Summary

This report documents the completed five-seed centralized sweep in
`phase1_centralized_seed_sweep_v1_manual/generic_spam/full/` and a separate
validation-only threshold analysis. The task is **generic-spam versus
legitimate email classification, not phishing detection**. The benchmark and
saved sweep artifacts were not modified during analysis.

The derived benchmark passed the existing readiness gate. Its held-out test
source is CEAS_08.csv only, while training and validation use Ling.csv and
SpamAssasin.csv. All reported models use the same fixed train/validation/test
partitions and the validated label field.

## Experimental setup

| Split | Rows | Legitimate | Generic spam | Source families |
|:---|---:|---:|---:|:---|
| Train | 6,924 | 5,191 | 1,733 | Ling.csv; SpamAssasin.csv |
| Validation | 1,732 | 1,297 | 435 | Ling.csv; SpamAssasin.csv |
| Test | 38,758 | 17,280 | 21,478 | CEAS_08.csv |

The benchmark builder grouped exact normalized-content matches, shared
200-character fingerprints, and SimHash matches with Hamming distance ≤3
before assigning development groups to a split. Exact duplicate representatives
were selected deterministically; removed exact duplicates are recorded in the
benchmark. The readiness report found no cross-split exact-content,
fingerprint, or thresholded SimHash overlap. The test set remains exclusive to
CEAS_08.

The run used the full 71-dimensional fixed feature representation, seeds
42–46, validated labels, and these estimator configurations:

- Logistic Regression: `max_iter=1000`, `class_weight="balanced"`, default
  `lbfgs` solver, `random_state=seed`.
- Random Forest: 100 trees, `max_depth=30`, `min_samples_leaf=2`,
  `class_weight="balanced_subsample"`, `n_jobs=1`, `random_state=seed`.

Models are fitted only on training rows. The deterministic feature transform
uses a fixed vocabulary and fixed numeric transformations; it does not fit
corpus-derived vectorizer/scaler parameters on any split. Validation data was
scored after fitting and was not used for model fitting or hyperparameter
selection in the original sweep. Test data was used for final evaluation only.

The sweep fingerprint for the validated manifest is
`c5d944d5f65b750c81bfdaf2cba9c696e154cb38c57c6fb4a369ee7c6047fd0e`.
The SHA-256 of `benchmark_manifest.json` itself is
`49a721641f9778729006238c6e8d944074b71e21b0f77c2b8fac7972f53cd069`.
Partition SHA-256 values:

| Partition | SHA-256 |
|:---|:---|
| Train | `e0071af715ddf575dea48ef47f63340a91195326f8ea0bf5d6f3d595c94fadaa` |
| Validation | `37c8576d7dd60eebdb585ec0fb7a89d35ffbc4bfb50cc2c3b97ddd3afa531048` |
| Test | `7f66a67536c23a609412992204cab35d65692c9da386c0a35548d22873699647` |

## Default-threshold results

The original sweep metrics use the model's default probability threshold of
0.5. Values are mean ± sample standard deviation across the five seeds.
`generic_spam` is the positive class.

| Model | Accuracy | Macro precision | Macro recall | Macro F1 | Spam precision | Spam recall | Spam F1 | ROC-AUC | PR-AUC | FPR |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.5714 ± 0.0000 | 0.6360 ± 0.0000 | 0.6007 ± 0.0000 | 0.5527 ± 0.0000 | 0.7607 ± 0.0000 | 0.3307 ± 0.0000 | 0.4610 ± 0.0000 | 0.6920 ± 0.0000 | 0.7120 ± 0.0000 | 0.1293 ± 0.0000 |
| Random Forest | 0.5991 ± 0.0055 | 0.6633 ± 0.0045 | 0.6267 ± 0.0050 | 0.5845 ± 0.0065 | 0.7963 ± 0.0056 | 0.3716 ± 0.0099 | 0.5067 ± 0.0100 | 0.8280 ± 0.0055 | 0.8134 ± 0.0048 | 0.1181 ± 0.0030 |

Random Forest has higher mean ranking metrics and positive-class recall than
Logistic Regression on this benchmark, but its default-threshold generic-spam
recall is still 0.3716. These findings concern generic-spam classification
only.

### Per-seed default-threshold results

| Model | Seed | Accuracy | Spam precision | Spam recall | Spam F1 | ROC-AUC | PR-AUC |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 42 | 0.5714 | 0.7607 | 0.3307 | 0.4610 | 0.6920 | 0.7120 |
| Logistic Regression | 43 | 0.5714 | 0.7607 | 0.3307 | 0.4610 | 0.6920 | 0.7120 |
| Logistic Regression | 44 | 0.5714 | 0.7607 | 0.3307 | 0.4610 | 0.6920 | 0.7120 |
| Logistic Regression | 45 | 0.5714 | 0.7607 | 0.3307 | 0.4610 | 0.6920 | 0.7120 |
| Logistic Regression | 46 | 0.5714 | 0.7607 | 0.3307 | 0.4610 | 0.6920 | 0.7120 |
| Random Forest | 42 | 0.6086 | 0.8037 | 0.3886 | 0.5239 | 0.8338 | 0.8163 |
| Random Forest | 43 | 0.5969 | 0.7910 | 0.3705 | 0.5046 | 0.8314 | 0.8180 |
| Random Forest | 44 | 0.5945 | 0.7932 | 0.3627 | 0.4978 | 0.8193 | 0.8062 |
| Random Forest | 45 | 0.5987 | 0.8006 | 0.3673 | 0.5035 | 0.8285 | 0.8157 |
| Random Forest | 46 | 0.5968 | 0.7928 | 0.3688 | 0.5034 | 0.8271 | 0.8110 |

### Default-threshold confusion matrices

Confusion matrices use `["legitimate", "generic_spam"]` for row and column
order: `[[TN, FP], [FN, TP]]`.

| Model | Seed | Confusion matrix |
|:---|---:|:---|
| Logistic Regression | 42–46 (identical) | `[[15045, 2235], [14375, 7103]]` |
| Random Forest | 42 | `[[15241, 2039], [13132, 8346]]` |
| Random Forest | 43 | `[[15177, 2103], [13521, 7957]]` |
| Random Forest | 44 | `[[15249, 2031], [13687, 7791]]` |
| Random Forest | 45 | `[[15316, 1964], [13590, 7888]]` |
| Random Forest | 46 | `[[15210, 2070], [13557, 7921]]` |

## Validation-selected thresholds

As a separate post-hoc analysis, a threshold was selected independently for
each saved model/seed by maximizing generic-spam F1 on validation
probabilities. Candidate thresholds were the unique validation scores plus
0, 0.5, and 1; ties preferred higher validation precision and then the higher
threshold. Each selected threshold was applied once to its model's untouched
test probabilities. No test labels or test scores were used for selection.

| Model | Seed | Threshold | Validation spam F1 | Test accuracy | Test spam precision | Test spam recall | Test spam F1 |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 42 | 0.6128 | 0.8421 | 0.5563 | 0.7849 | 0.2746 | 0.4068 |
| Logistic Regression | 43 | 0.6128 | 0.8421 | 0.5563 | 0.7849 | 0.2746 | 0.4068 |
| Logistic Regression | 44 | 0.6128 | 0.8421 | 0.5563 | 0.7849 | 0.2746 | 0.4068 |
| Logistic Regression | 45 | 0.6128 | 0.8421 | 0.5563 | 0.7849 | 0.2746 | 0.4068 |
| Logistic Regression | 46 | 0.6128 | 0.8421 | 0.5563 | 0.7849 | 0.2746 | 0.4068 |
| Random Forest | 42 | 0.4909 | 0.9344 | 0.6173 | 0.8037 | 0.4094 | 0.5425 |
| Random Forest | 43 | 0.4311 | 0.9224 | 0.7249 | 0.8205 | 0.6446 | 0.7220 |
| Random Forest | 44 | 0.4768 | 0.9285 | 0.6055 | 0.7875 | 0.3945 | 0.5257 |
| Random Forest | 45 | 0.4971 | 0.9297 | 0.6012 | 0.8008 | 0.3733 | 0.5092 |
| Random Forest | 46 | 0.5263 | 0.9276 | 0.5810 | 0.7948 | 0.3287 | 0.4651 |

Across the five model/seed-specific selections, Random Forest thresholded test
accuracy was 0.6260 ± 0.0568 and spam F1 was 0.5529 ± 0.0988. Logistic
Regression thresholded test spam F1 was 0.4068 for every seed. This
validation-optimized analysis is exploratory: the thresholds vary across
Random Forest seeds, validation F1 is much higher than test F1, and seed 43
accounts for a large portion of the mean RF test-F1 increase. Do not interpret
the mean as a guaranteed improvement or choose a deployment threshold from
test results.

Per-seed thresholded confusion matrices and RF error patterns are documented
in [`phase1_error_analysis.md`](phase1_error_analysis.md).

## Randomness, interpretation, and limitations

- Logistic Regression coefficients, test probabilities, and test predictions
  are exactly identical across seeds. The default `lbfgs` solver is
  deterministic here; `random_state` does not affect its fit. The five
  Logistic Regression results are repeated deterministic fits, not five
  distinct stochastic outcomes.
- Random Forest used seeds 42–46 and produced five unique test-prediction
  vectors. Mean pairwise test-label disagreement was approximately 4.71%.
- The benchmark is generic-spam versus legitimate email, not confirmed
  phishing. The positive label must not be described as phishing.
- The test source is one family (CEAS_08); broad source generalization is not
  established.
- Validation contains 1,732 examples and is source-composed differently from
  the CEAS_08-only test set. Threshold transfer is therefore sensitive to
  distribution shift and validation-specific patterns.
- The fixed 47-term vocabulary and numeric feature transforms are not a
  train-fitted TF-IDF/scaling pipeline. The experiment does not compare
  learned multimodal representations or establish that added modalities help.
- Benchmark readiness is not legal clearance; upstream dataset reuse terms
  are unresolved in the benchmark documentation.
- Existing run artifacts do not include saved per-example prediction files
  or training/inference timings. No timing or prediction-file claims are made.

Detailed model errors, per-class RF metrics, validation flow verification,
and descriptive feature differences are in
[`phase1_error_analysis.md`](phase1_error_analysis.md).

## Artifacts and reproducibility

- Completed run: `phase1_centralized_seed_sweep_v1_manual/generic_spam/full/`
- Aggregate metrics: `seed_sweep_summary.json` and `seed_sweep_metrics.csv`
- Per-seed outputs: `seed_42` through `seed_46`, each with saved models and
  `baseline_evaluation.json`
- Benchmark: `data/validated/generic_spam_phase1_v1/`
- No model retraining or benchmark modification was performed to prepare this
  report. The original seed-sweep outputs store threshold-0.5 metrics; the
  separately labeled threshold analysis was recomputed from the saved models
  and existing split data in memory.
