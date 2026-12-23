# Phase 2: Centralized Feature Ablation

## Summary

This experiment compares text-only, numeric/binary-only, and combined features
for **generic-spam versus legitimate email classification**. It is not a
phishing-detection experiment. Logistic Regression and Random Forest were run
with seeds 42–46 on the same readiness-gated partitions.

The highest mean validation macro-F1 selected **full combined features with
Random Forest** (0.9491). On the untouched CEAS_08 test set it achieved mean
accuracy 0.5991, macro-F1 0.5845, generic-spam F1 0.5067, ROC-AUC 0.8280, and
PR-AUC 0.8134. Numeric/binary-only Random Forest had higher test accuracy,
macro-F1, and generic-spam recall, while full combined had higher ROC-AUC and
PR-AUC. The results therefore show a ranking-versus-fixed-threshold tradeoff,
not uniform improvement from adding features.

## Dataset and evaluation protocol

| Split | Rows | Legitimate | Generic spam | Source |
|:---|---:|---:|---:|:---|
| Train | 6,924 | 5,191 | 1,733 | Ling.csv; SpamAssasin.csv |
| Validation | 1,732 | 1,297 | 435 | Ling.csv; SpamAssasin.csv |
| Test | 38,758 | 17,280 | 21,478 | CEAS_08.csv only |

All six configuration/model candidates used the exact same train, validation,
and test partitions. The validated experiment fingerprint was
`c5d944d5f65b750c81bfdaf2cba9c696e154cb38c57c6fb4a369ee7c6047fd0e`.
The SHA-256 of `benchmark_manifest.json` was
`49a721641f9778729006238c6e8d944074b71e21b0f77c2b8fac7972f53cd069`.
Partition hashes were:

| Partition | SHA-256 |
|:---|:---|
| Train | `e0071af715ddf575dea48ef47f63340a91195326f8ea0bf5d6f3d595c94fadaa` |
| Validation | `37c8576d7dd60eebdb585ec0fb7a89d35ffbc4bfb50cc2c3b97ddd3afa531048` |
| Test | `7f66a67536c23a609412992204cab35d65692c9da386c0a35548d22873699647` |

The saved hashes match the benchmark manifest after the experiment. Models fit
only on the training partition. This feature pipeline has no
corpus-fitted preprocessing: lexical features use the existing fixed
47-term vocabulary, whose vectorizer initialization uses a synthetic fixed
vocabulary document rather than any email split; numeric features use fixed
deterministic transforms. Validation was used to select the configuration and
model with the highest mean validation macro-F1 over the five seeds. Test
labels were not used for fitting, preprocessing, threshold selection, or
candidate selection. All six candidates are reported on test for the requested
controlled comparison; only the validation-selected candidate is designated
as selected.

All models used the same parameters as Phase 1:

- Logistic Regression: `max_iter=1000`, `class_weight="balanced"`, default
  `lbfgs` solver.
- Random Forest: 100 trees, `max_depth=30`, `min_samples_leaf=2`,
  `class_weight="balanced_subsample"`, `n_jobs=1`.
- Random state was set to each listed seed. The decision threshold was 0.5.

Confusion matrices use class order
`["legitimate", "generic_spam"]`, with true labels in rows and predictions in
columns: `[[TN, FP], [FN, TP]]`. The positive class is `generic_spam`.

## Feature configurations and leakage checks

The feature groups are disjoint by representation so that no column is
counted in both single-group experiments:

| Configuration | Definition | Count |
|:---|:---|---:|
| Text-only | 47 fixed-vocabulary lexical TF-IDF columns; no handcrafted numeric columns | 47 |
| Numeric/binary-only | 24 deterministic engineered numeric/binary indicators (text, URL, HTML, and sender-derived) | 24 |
| Full combined | Exact union of the 47 lexical and 24 numeric/binary columns | 71 |

Runtime checks confirmed zero feature-name overlap between the first two
configurations, their union exactly equals the full schema, and the full
schema has no duplicate names. Regression tests also verified that projecting
the 71-dimensional full vector reproduces the text-only and numeric-only
vectors exactly. Existing `text` and `text_url` feature modes remain
unchanged.

The numeric/binary group includes engineered text statistics and phrase
indicators (for example text length and urgency phrase count), as well as URL,
HTML, and sender indicators. “Text-only” here means the fixed lexical
representation, not every feature derived from textual content. This
operational definition is used consistently across all seeds and models.

## Test results

Values are mean ± sample standard deviation over five seeds. Precision,
recall, and F1 columns prefixed `Spam` are for the positive `generic_spam`
class.

| Configuration | Model | Features | Accuracy | Macro precision | Macro recall | Macro F1 | ROC-AUC | PR-AUC | Spam precision | Spam recall | Spam F1 |
|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Text-only | Logistic Regression | 47 | 0.4793 ± 0.0000 | 0.5202 ± 0.0000 | 0.5127 ± 0.0000 | 0.4438 ± 0.0000 | 0.5440 ± 0.0000 | 0.5900 ± 0.0000 | 0.5867 ± 0.0000 | 0.2043 ± 0.0000 | 0.3031 ± 0.0000 |
| Text-only | Random Forest | 47 | 0.4936 ± 0.0024 | 0.5618 ± 0.0035 | 0.5319 ± 0.0022 | 0.4451 ± 0.0035 | 0.6094 ± 0.0063 | 0.6416 ± 0.0029 | 0.6593 ± 0.0058 | 0.1785 ± 0.0044 | 0.2809 ± 0.0059 |
| Numeric/binary-only | Logistic Regression | 24 | 0.5971 ± 0.0000 | 0.6346 ± 0.0000 | 0.6182 ± 0.0000 | 0.5904 ± 0.0000 | 0.6813 ± 0.0000 | 0.7141 ± 0.0000 | 0.7378 ± 0.0000 | 0.4233 ± 0.0000 | 0.5380 ± 0.0000 |
| Numeric/binary-only | Random Forest | 24 | 0.6369 ± 0.0205 | 0.6632 ± 0.0159 | 0.6533 ± 0.0185 | 0.6344 ± 0.0218 | 0.7441 ± 0.0092 | 0.7341 ± 0.0075 | 0.7606 ± 0.0135 | 0.5024 ± 0.0370 | 0.6048 ± 0.0309 |
| Full combined | Logistic Regression | 71 | 0.5714 ± 0.0000 | 0.6360 ± 0.0000 | 0.6007 ± 0.0000 | 0.5527 ± 0.0000 | 0.6920 ± 0.0000 | 0.7120 ± 0.0000 | 0.7607 ± 0.0000 | 0.3307 ± 0.0000 | 0.4610 ± 0.0000 |
| Full combined | Random Forest | 71 | 0.5991 ± 0.0055 | 0.6633 ± 0.0045 | 0.6267 ± 0.0050 | 0.5845 ± 0.0065 | 0.8280 ± 0.0055 | 0.8134 ± 0.0048 | 0.7963 ± 0.0056 | 0.3716 ± 0.0099 | 0.5067 ± 0.0100 |

### Per-seed confusion matrices

Each entry is `[[TN, FP], [FN, TP]]`. The corresponding per-seed metric
records, including validation and test metrics, are saved in
[`phase2_feature_ablation_v1/seed_42.json`](phase2_feature_ablation_v1/seed_42.json)
through `seed_46.json`.

| Configuration | Model | Seed 42 | Seed 43 | Seed 44 | Seed 45 | Seed 46 |
|:---|:---|:---|:---|:---|:---|:---|
| Text-only | Logistic Regression | `[[14188,3092],[17089,4389]]` | `[[14188,3092],[17089,4389]]` | `[[14188,3092],[17089,4389]]` | `[[14188,3092],[17089,4389]]` | `[[14188,3092],[17089,4389]]` |
| Text-only | Random Forest | `[[15275,2005],[17571,3907]]` | `[[15317,1963],[17597,3881]]` | `[[15338,1942],[17695,3783]]` | `[[15281,1999],[17573,3905]]` | `[[15286,1994],[17787,3691]]` |
| Numeric/binary-only | Logistic Regression | `[[14049,3231],[12386,9092]]` | `[[14049,3231],[12386,9092]]` | `[[14049,3231],[12386,9092]]` | `[[14049,3231],[12386,9092]]` | `[[14049,3231],[12386,9092]]` |
| Numeric/binary-only | Random Forest | `[[13846,3434],[10251,11227]]` | `[[13861,3419],[11565,9913]]` | `[[13971,3309],[10769,10709]]` | `[[13894,3386],[9584,11894]]` | `[[13903,3377],[11266,10212]]` |
| Full combined | Logistic Regression | `[[15045,2235],[14375,7103]]` | `[[15045,2235],[14375,7103]]` | `[[15045,2235],[14375,7103]]` | `[[15045,2235],[14375,7103]]` | `[[15045,2235],[14375,7103]]` |
| Full combined | Random Forest | `[[15241,2039],[13132,8346]]` | `[[15177,2103],[13521,7957]]` | `[[15249,2031],[13687,7791]]` | `[[15316,1964],[13590,7888]]` | `[[15210,2070],[13557,7921]]` |

Per-seed metric CSV: [`phase2_feature_ablation_v1/per_seed_metrics.csv`](phase2_feature_ablation_v1/per_seed_metrics.csv).
Mean and sample-standard-deviation CSV:
[`phase2_feature_ablation_v1/mean_sample_std.csv`](phase2_feature_ablation_v1/mean_sample_std.csv).

## Validation selection

Selection used the highest mean validation macro-F1 across seeds, with fixed
model parameters and no threshold tuning:

| Configuration | Model | Mean validation macro-F1 |
|:---|:---|---:|
| Text-only | Logistic Regression | 0.7699 |
| Text-only | Random Forest | 0.8602 |
| Numeric/binary-only | Logistic Regression | 0.8398 |
| Numeric/binary-only | Random Forest | 0.9054 |
| Full combined | Logistic Regression | 0.8823 |
| **Full combined** | **Random Forest (selected)** | **0.9491** |

The selected candidate is reported as the validation-selected model, but its
test score does not alter that selection. All candidates' test results above
are final comparisons on the same untouched set.

## Interpretation and limitations

- Both numeric/binary-only models outperform text-only models on test
  accuracy, macro-F1, and generic-spam recall in this benchmark.
- For Random Forest, adding the lexical group to numeric/binary indicators
  increases mean ROC-AUC from 0.7441 to 0.8280 and PR-AUC from 0.7341 to
  0.8134, but decreases accuracy (0.6369 to 0.5991), macro-F1 (0.6344 to
  0.5845), and generic-spam recall (0.5024 to 0.3716) at the common 0.5
  threshold.
- For Logistic Regression, full combined features improve ROC-AUC over
  numeric/binary-only (0.6813 to 0.6920) but lower accuracy, macro-F1, and
  generic-spam recall. Feature addition therefore does not uniformly improve
  the operating-point metrics.
- The fixed 47-term lexical vocabulary is limited and is not corpus-fitted;
  results do not establish the performance of learned text representations.
- Only CEAS_08 is held out as a test source. The experiment does not establish
  generalization to multiple unseen sources.
- This is a generic-spam task, and neither this benchmark nor these results
  establish phishing-detection performance.
- The mean and sample SD summarize five runs; no confidence intervals or
  statistical significance tests were performed.
- Upstream dataset reuse terms remain unresolved as documented by the
  benchmark report.

## Reproducibility and validation

The experiment is reproducible with:

```powershell
python -m scripts.run_phase2_feature_ablation --dataset-dir data/validated/generic_spam_phase1_v1 --seeds 42 43 44 45 46 --output-dir results_improvement/phase2_feature_ablation_v1
```

The runner refuses to overwrite an existing output directory. It saves the
full configuration and metrics in
[`phase2_feature_ablation_v1/experiment_config.json`](phase2_feature_ablation_v1/experiment_config.json)
and [`phase2_feature_ablation_v1/experiment_results.json`](phase2_feature_ablation_v1/experiment_results.json),
per-seed JSON results, a per-seed CSV, and a mean/sample-SD CSV.

Validation completed:

- Feature-pipeline focused tests: **11 passed**.
- Full existing test suite: **71 passed**.
- Partition hashes were recomputed and matched the benchmark manifest.
- All 30 model/configuration/seed evaluations used the same validated manifest,
  positive-class definition, and test rows.
