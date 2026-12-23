# Research Improvement Report

## Problems Identified

The original experiments were scientifically useful as baselines, but they did
not establish phishing-specific validity. The current label mapping is based
on a secondary Kaggle release description rather than original source-specific
documentation. SpamAssassin is explicitly a generic spam-vs-ham corpus.
Nazario is the strongest current phishing-positive candidate, but it is a
historical personal-inbox corpus and does not provide negatives. CEAS, Ling,
and Nigerian_Fraud require original source documentation before raw label 1
can be promoted to phishing.

The CEAS-only test is source-disjoint and direct-overlap-free, but it is a
one-source test and cannot support multi-source or AI-generated-phishing
generalization. The current source-family clusters contain only two
class-bearing families, so a true multi-source independent source-held-out
evaluation is not possible with the current corpus.

The full multimodal configuration was sparse and source-confounded. Reply-to
was absent from every test row, HTML was present in only 7 rows, and
URL availability differed strongly by source. The current feature pipeline
conflates missing and zero.

The federated client assignment is a controlled simulation. It creates strong
sample and label imbalance: finance has 28,382 samples and 46.0% phishing,
education has 2,832 samples and 15.7% phishing, and general business has
89,215 samples and 53.2% phishing. The assignment does not represent real
organizations.

## Evidence from Existing Results

The preserved seed-42 baseline showed:

- Text-only Logistic Regression phishing F1: `0.792917`
- Full Logistic Regression phishing F1: `0.600254`
- Text-only Random Forest phishing F1: `0.728666`
- Full Random Forest phishing F1: `0.716568`
- Text+URL Random Forest phishing F1: `0.746530`

The original five-round FedAvg result had round-5 global phishing F1
`0.496259`, below the finance local model's `0.605348`. The education local
model nearly predicted only legitimate.

## Proposed Corrections

1. Keep labels unchanged and preserve the current mapping as a secondary
   release baseline.
2. Separate generic spam/ham from phishing-specific tasks.
3. Require original source documentation before changing raw-label semantics.
4. Preserve the CEAS-only split as a baseline and add source-family-aware
   evaluation only after adding independent verified sources.
5. Add explicit modality availability indicators and test scaled Logistic
   Regression.
6. Run multiple seeds and report mean and standard deviation.
7. Preserve existing outputs and write all new outputs to separate directories.
8. Evaluate FedAvg, equal-weight diagnostic aggregation, and verified FedProx
   across multiple seeds and 10 rounds.
9. Never tune on the held-out test set.

## Experiments Conducted

No labels were changed. The existing seed-42 outputs were preserved.

Centralized experiments used seeds `42, 43, 44, 45, 46` for text, text+URL,
and full configurations. The availability-aware diagnostic added four
availability indicators and used a training-fitted StandardScaler for
Logistic Regression.

Federated experiments used the same five seeds and 10 rounds:

- Sample-count-weighted FedAvg
- Equal-weight diagnostic aggregation
- FedProx with fixed `mu = 0.01`

The FedProx implementation uses a proximal term against the shared global
parameters. It was tested and is a verified implementation for this simulation.

## New Results

### Centralized five-seed results

| Configuration | Model | Phishing F1 mean | Std |
| --- | --- | ---: | ---: |
| Text | Logistic Regression | 0.792917 | 0.000000 |
| Text | Random Forest | 0.728002 | 0.003294 |
| Text + URL | Logistic Regression | 0.598816 | 0.000000 |
| Text + URL | Random Forest | 0.706194 | 0.046708 |
| Full | Logistic Regression | 0.600254 | 0.000000 |
| Full | Random Forest | 0.709359 | 0.030683 |

The full Logistic Regression result was stable across seeds. Full Random Forest
showed moderate seed variability.

### Availability-aware/scaled diagnostic

| Model | Phishing F1 mean | Std | FPR mean |
| --- | ---: | ---: | ---: |
| Logistic Regression | 0.691793 | 0.000000 | 0.273163 |
| Random Forest | 0.702083 | 0.029560 | 0.211703 |

The availability-aware/scaled Logistic Regression improved phishing F1 over
the full baseline, but its false-positive rate increased from `0.200901` to
`0.273163`. This is a trade-off, not a clear overall improvement.

### Federated round-10 results

| Algorithm | Accuracy mean | Phishing F1 mean | Std | ROC-AUC mean | PR-AUC mean | FPR mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| FedAvg | 0.594269 | 0.514570 | 0.046119 | 0.681958 | 0.751446 | 0.145437 |
| Equal-weight diagnostic | 0.583910 | 0.444657 | 0.034275 | 0.649873 | 0.739563 | 0.057290 |
| FedProx mu=0.01 | 0.592358 | 0.507229 | 0.042738 | 0.642659 | 0.727985 | 0.137927 |

FedAvg did not outperform the finance local mean on phishing F1 (`0.514570`
versus `0.577306`). FedProx did not provide a clear mean F1 improvement over
FedAvg. Equal-weight aggregation had lower F1 but substantially lower FPR.
These differences are not interpreted as statistically significant because
paired significance testing was not performed.

## Remaining Limitations

- The current label mapping remains a secondary-release baseline.
- No original source documentation was located for CEAS, Ling, or
  Nigerian_Fraud.
- The current corpus cannot support a true multi-source independent
  source-held-out evaluation.
- No AI-generated or generator-held-out dataset is available.
- The current client assignment is synthetic and does not represent real
  organizations.
- FedAvg alone does not guarantee privacy.
- No test-set model selection or hyperparameter tuning was performed.
- Seed variability is reported, but paired bootstrap or significance testing
  remains a future experiment.

## Future Experiments

1. Obtain original source documentation for CEAS, Ling, and Nigerian_Fraud.
2. Add an independent verified phishing-positive source.
3. Add a verified independent legitimate source and create a source-family
   held-out evaluation.
4. Run paired bootstrap confidence intervals and McNemar tests.
5. Evaluate modality availability indicators with a validation partition.
6. Select FedProx mu on a source-family-aware validation split.
7. Add a controlled AI-generated/human-edited dataset with related variants
   grouped to prevent leakage.
8. Repeat the experiments with additional seeds and report confidence intervals.

## Evidence URLs

- SpamAssassin public corpus README:
  https://spamassassin.apache.org/old/publiccorpus/readme.html
- Nazario phishing corpus README:
  https://monkey.org/~jose/phishing/README.txt
- CMU Enron dataset page:
  https://www.cs.cmu.edu/~enron/
- Kaggle combined release description:
  https://www.kaggle.com/api/v1/datasets/view/naserabdullahalam/phishing-email-dataset
