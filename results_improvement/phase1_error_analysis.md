# Phase 1 Error Analysis: Generic-Spam Classification

## Scope

This analysis uses the completed five-seed run in
`phase1_centralized_seed_sweep_v1_manual/generic_spam/full/` and the derived
`generic_spam_phase1_v1` benchmark. It does not modify the benchmark, saved
models, or original sweep results. This is **generic-spam versus legitimate
email classification, not phishing detection**.

The test set contains 38,758 CEAS_08 records: 17,280 legitimate and 21,478
generic spam. The validation set has 1,732 records (1,297 legitimate and 435
generic spam). The validated readiness-manifest fingerprint is
`c5d944d5f65b750c81bfdaf2cba9c696e154cb38c57c6fb4a369ee7c6047fd0e`.

## Evaluation-flow and label audit

- The readiness-gated loader supplies `validated_label`; the sweep does not
  train from raw source labels.
- `train_and_evaluate` calls `model.fit(train_features, y_train)` only.
  Validation and test features are scored after fitting; neither split is
  passed to `fit`.
- Feature generation is deterministic. Its TF-IDF vocabulary is a fixed list;
  the vectorizer is initialized using a synthetic document containing those
  fixed terms, not emails from any split. Numeric features use fixed
  transformations. Therefore, no validation/test corpus statistics are fitted
  or leaked. This is not a train-fitted TF-IDF/IDF or scaling pipeline.
- The original sweep did not choose hyperparameters or thresholds using
  validation data. The separate threshold analysis below uses validation
  probabilities only to select a decision threshold.
- Test labels are used for reported final metrics only. The selected threshold
  is applied once to test probabilities after being selected on validation;
  test labels are not used in threshold selection.
- Class order is `["legitimate", "generic_spam"]`; the positive class is
  `generic_spam`. Confusion matrices have true labels in rows and predictions
  in columns, so `[[TN, FP], [FN, TP]]`.

The derived benchmark has no cross-split exact-content, shared-200-character
fingerprint, or SimHash-distance-≤3 leakage according to its readiness report.
Train and validation contain Ling.csv and SpamAssasin.csv; the test set is
exclusively CEAS_08.csv. Source-held-out evaluation is therefore represented,
but this remains one held-out source family and one generic-spam task.

## Random Forest default-threshold errors

At the saved default threshold of 0.5, per-seed confusion counts are:

| Seed | TN | FP | FN | TP | Confusion matrix |
|---:|---:|---:|---:|---:|:---|
| 42 | 15,241 | 2,039 | 13,132 | 8,346 | `[[15241, 2039], [13132, 8346]]` |
| 43 | 15,177 | 2,103 | 13,521 | 7,957 | `[[15177, 2103], [13521, 7957]]` |
| 44 | 15,249 | 2,031 | 13,687 | 7,791 | `[[15249, 2031], [13687, 7791]]` |
| 45 | 15,316 | 1,964 | 13,590 | 7,888 | `[[15316, 1964], [13590, 7888]]` |
| 46 | 15,210 | 2,070 | 13,557 | 7,921 | `[[15210, 2070], [13557, 7921]]` |

Class-wise precision, recall, and F1 at threshold 0.5:

| Seed | Legitimate P | Legitimate R | Legitimate F1 | Generic-spam P | Generic-spam R | Generic-spam F1 |
|---:|---:|---:|---:|---:|---:|---:|
| 42 | 0.5372 | 0.8820 | 0.6677 | 0.8037 | 0.3886 | 0.5239 |
| 43 | 0.5289 | 0.8783 | 0.6602 | 0.7910 | 0.3705 | 0.5046 |
| 44 | 0.5270 | 0.8825 | 0.6599 | 0.7932 | 0.3627 | 0.4978 |
| 45 | 0.5299 | 0.8863 | 0.6632 | 0.8006 | 0.3673 | 0.5035 |
| 46 | 0.5287 | 0.8802 | 0.6606 | 0.7928 | 0.3688 | 0.5034 |

False negatives are substantially more frequent than false positives at this
threshold. Across RF seeds, 11,882 test records were false negatives in all
five runs; 1,567 were false positives in all five. At least one RF seed made a
false-negative error on 14,662 distinct spam records and a false-positive
error on 2,613 distinct legitimate records. These counts describe the union
of per-seed errors, not additional independent test examples.

### Observed feature differences

For descriptive comparison, error records are those misclassified in at least
one RF seed; the comparison group consists of records of the same true class
classified correctly in all five seeds. These aggregates indicate associations
with model errors, not causal explanations or semantic judgments.

- **False negatives (true generic spam):** error records averaged about 1,043
  text characters, 401 URL characters, and 169 words, versus about 383
  characters, 12 URL characters, and 68 words for records correctly classified
  in all five seeds. The fixed-vocabulary `click` feature was present in about
  0.8% of these error records versus 39.4% of consistently correct records.
- **False positives (true legitimate):** error records averaged about 2,979
  text characters versus 2,520 for consistently correct legitimate records.
  They had shorter URL text (about 78 versus 161 characters) and fewer URLs
  (about 1.31 versus 2.76). The fixed-vocabulary `click` and `free` features
  appeared in about 32.9% and 28.6% of errors, compared with about 2.7% and
  7.6% of consistently correct legitimate records.

The fixed vocabulary is small and the feature differences may reflect dataset
composition or collection conventions. They should not be read as
generalizable phishing indicators.

## Validation-only threshold analysis

For each saved model and seed, candidate cutoffs were the distinct validation
probability values plus 0, 0.5, and 1. The selected cutoff maximized
validation generic-spam F1; ties were resolved by higher validation precision,
then by the higher cutoff. The selected cutoff was then applied once to that
model's held-out test probabilities. No test labels or test metrics entered
the selection criterion.

The table reports validation-selected cutoffs and the resulting test metrics.
The thresholds are model/seed-specific; these are not estimates of one
universal operating threshold.

| Model | Seed | Selected threshold | Validation spam F1 | Test accuracy | Test spam precision | Test spam recall | Test spam F1 |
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

Selected-threshold test confusion matrices, in `[[TN, FP], [FN, TP]]` order:

| Model | Seed | Confusion matrix |
|:---|---:|:---|
| Logistic Regression | 42–46 (identical) | `[[15664, 1616], [15581, 5897]]` |
| Random Forest | 42 | `[[15132, 2148], [12684, 8794]]` |
| Random Forest | 43 | `[[14252, 3028], [7633, 13845]]` |
| Random Forest | 44 | `[[14994, 2286], [13005, 8473]]` |
| Random Forest | 45 | `[[15286, 1994], [13461, 8017]]` |
| Random Forest | 46 | `[[15457, 1823], [14418, 7060]]` |

Across seeds, the validation-selected RF thresholds averaged 0.4844
(sample SD 0.0348). Resulting test generic-spam F1 averaged 0.5529
(sample SD 0.0988), compared with the default-threshold average of 0.5067
(sample SD 0.0100). The large variation, especially seed 43, means the
apparent average change should not be presented as a stable improvement.
Logistic Regression's selected threshold was identical for all seeds; its test
generic-spam F1 fell from 0.4610 at 0.5 to 0.4068 at the validation-selected
cutoff.

## Seed behavior

The Logistic Regression coefficient arrays, test probabilities, and test
predictions were identical across all five runs. The estimator uses the
`lbfgs` solver by default; `random_state` does not introduce stochastic
initialization for this solver. With the same fixed data and configuration,
identical results are expected, so the five Logistic Regression runs do not
represent five independent stochastic fits.

Random Forest used the requested seed values (42–46), produced five distinct
test-prediction vectors, and had mean pairwise prediction disagreement of
about 4.71% across seed pairs. Its nonzero metric standard deviations
therefore reflect actual model randomness.

## Limitations

1. The labels distinguish generic spam from legitimate mail; no result here
   establishes phishing-detection performance.
2. The external test source is CEAS_08 only. One held-out source family does
   not establish broad source generalization.
3. Validation is small relative to test and comes from development sources,
   while test is CEAS_08. Threshold selection can adapt to validation-specific
   patterns and then shift on test.
4. The feature representation uses a fixed 47-term vocabulary and fixed
   numeric transforms; TF-IDF weights are not learned from the training
   corpus, and unlisted vocabulary is not represented by those text columns.
5. Error-feature comparisons are aggregate and correlational; message-level
   manual review would be needed to establish semantic error categories.
6. The existing runner artifacts do not contain per-example prediction files
   or training/inference timings. The threshold and error summaries here were
   recomputed from saved models and split data in memory; no predictions or
   timing values are claimed as saved experiment outputs.
7. Benchmark readiness is a data-integrity gate, not legal clearance for
   redistribution; upstream reuse terms remain unresolved in the benchmark
   documentation.

## Conclusion

The analysis confirms the split and evaluation flow are leakage-controlled
under the current readiness checks, with model fitting restricted to training
data and generic spam treated as the positive class. The main observed
performance weakness is low generic-spam recall at the default threshold.
Validation-based threshold selection is informative but unstable across seeds
on the held-out source and must be treated as exploratory. No phishing or
AI-generated-phishing generalization claim is supported by this experiment.
