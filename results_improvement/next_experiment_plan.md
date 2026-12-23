# Next Experiment Plan: Scientific Validity Audit

> **Superseded:** This earlier plan predates the full
> [dataset audit](dataset_audit_report.md) and
> [experimental readiness report](experimental_readiness_report.md). Follow
> those reports for the current label, split, and training disposition.

## Scope and decision

This report is a read-only planning document. It does not change labels,
datasets, source files, or previous results. No model training was performed.

The current experiments are scientifically useful as baselines, but they do
not establish a phishing-specific binary evaluation. The current mapping
uses a secondary Kaggle release description as the basis for treating every
raw label `1` as phishing. That policy is not supported by the original
source documentation for every source.

The recommended next phase is a source-label and source-composition
validation phase, followed by a new experiment only after approval.

## Evidence status

The table below distinguishes verified facts, secondary evidence, and
unverified assumptions.

| Source | Original documentation | Verified label meaning | Current raw-label handling | Decision |
| --- | --- | --- | --- | --- |
| CEAS_08.csv | CEAS 2008 challenge rules call the task spam/ham and require a Ham/Spam classification. | Raw `1` is generic spam; raw `0` is ham/legitimate. | Current mapping treats raw `1` as phishing. | Do not use raw `1` as phishing. Keep raw `1` for a generic spam-vs-ham task. |
| Enron.csv | CMU Enron page describes a real-email corpus, not a phishing-labelled dataset. | No original source-specific label definition was found. | Current mapping treats raw `0` as legitimate and raw `1` as phishing. | Exclude the whole source until exact transformed-file provenance and labels are verified. |
| Ling.csv | Ling-Spam `readme.txt` says `spmsg*.txt` are spam and all other files are legitimate. | Raw `1` is generic spam; raw `0` is legitimate. | Current mapping treats raw `1` as phishing. | Use raw `0` as legitimate. Keep raw `1` only in a generic spam task. |
| Nazario.csv | Official Nazario README says the corpus is hand-classified phishing from a personal inbox. | Raw `1` is a confirmed phishing-positive candidate. | Current mapping treats raw `1` as phishing. | Use as a historical human-phishing positive source only. It has no negatives. |
| Nigerian_Fraud.csv | Kaggle's Fraudulent E-mail Corpus description identifies a CLAIR collection of Nigerian/419 fraud letters. | The source is fraud, not verified phishing. | Current mapping treats raw `1` as phishing. | Exclude from phishing-specific training. Keep as a separate fraud category if needed. |
| SpamAssasin.csv | Official SpamAssassin public-corpus README defines spam and ham. | Raw `1` is generic spam; raw `0` is ham/legitimate. | Current mapping treats raw `1` as phishing. | Use raw `0` as legitimate. Keep raw `1` only in a generic spam task. |
| phishing_email.csv | This is a derived combined file in the Kaggle release; no source-specific original documentation is available. | Unknown. | Current mapping treats raw `0` and raw `1` as legitimate/phishing. | Exclude the entire source. |

### Important corrections to previous audit language

The earlier improvement report described `Enron.csv` as a generic-spam
candidate. The original CMU Enron page does not define Enron as a spam corpus.
It describes real email. The current `Enron.csv` label `1` therefore remains
uncertain, and the source should not be used as generic spam or phishing
without exact transformed-file provenance.

The current `label_mapping.json` metadata also lists Enron as a
generic-spam source. That metadata is not original-source evidence.

## Source classification

### Confirmed phishing-positive

- `Nazario.csv`, raw label `1`
  - Official README: https://monkey.org/~jose/phishing/README.txt
  - License: https://monkey.org/~jose/phishing/LICENSE.txt
  - Scope: hand-classified personal-inbox phishing corpus.
  - Limitation: historical, representative rather than exhaustive, and
    positive-only.

### Generic spam

- `CEAS_08.csv`, raw label `1`
- `Ling.csv`, raw label `1`
- `SpamAssasin.csv`, raw label `1`

These are generic spam labels, not confirmed phishing labels.

### Legitimate / ham

- `CEAS_08.csv`, raw label `0`
- `Ling.csv`, raw label `0`
- `SpamAssasin.csv`, raw label `0`

These are source-verified ham or legitimate labels.

### Fraud, not phishing

- `Nigerian_Fraud.csv`, raw label `1`

The original source candidate is the CLAIR collection of Nigerian/419 fraud
letters:

- https://www.kaggle.com/datasets/rtatman/fraudulent-email-corpus
- Kaggle dataset description:
  https://www.kaggle.com/api/v1/datasets/view/rtatman/fraudulent-email-corpus

The source is explicitly described as fraudulent email. It is not a verified
phishing corpus.

### Uncertain

- `Enron.csv`, raw labels `0` and `1`
- `phishing_email.csv`, raw labels `0` and `1`

No original source-specific label documentation was located for these current
file/label mappings.

## Provenance and licensing

The current combined Kaggle release is:

- https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset
- Dataset description:
  https://www.kaggle.com/api/v1/datasets/view/naserabdullahalam/phishing-email-dataset

The release declares CC BY-SA 4.0. All seven local files match the release's
recorded SHA-256 hashes. This verifies file identity for the secondary release,
but it does not verify constituent upstream source licenses or source-specific
label semantics.

| Source | Provenance / license status |
| --- | --- |
| CEAS_08.csv | CEAS challenge rules are available in the Wayback Machine. No explicit dataset license was found in the original challenge documentation. |
| Enron.csv | CMU Enron page is available. It provides no explicit reusable license and cautions about privacy and sensitive use. |
| Ling.csv | Original Ling-Spam archive is available. The readme requires attribution and notification of use, but does not provide a clear reusable redistribution license. |
| Nazario.csv | Official README and CC BY 4.0 license are available. |
| Nigerian_Fraud.csv | Kaggle's Fraudulent E-mail Corpus declares CC BY-SA 4.0. Exact current-file-to-release mapping remains unverified. |
| SpamAssasin.csv | Official SpamAssassin README says copyright remains with original senders. It does not provide a clear reusable dataset license. |
| phishing_email.csv | Derived combined file. The combined Kaggle release declares CC BY-SA 4.0, but source-specific upstream rights remain unverified. |

## Current CEAS-only test split

The existing test partition has:

- 39,154 rows
- 17,312 raw label `0`
- 21,842 raw label `1`
- 100% sender availability
- 0 reply-to availability
- 7 HTML rows

The split is source-disjoint and has no exact processed-row or 200-character
content-group overlap. It is nevertheless not a valid phishing-specific
evaluation:

1. It is a one-source test set.
2. Raw label `1` is generic spam, not confirmed phishing.
3. It cannot establish multi-source generalization.
4. It cannot establish AI-generated or generator-held-out generalization.
5. The test is old and source-confounded.
6. It has almost no HTML or reply-to evidence.

The CEAS test is suitable as a preserved generic spam-vs-ham baseline only.

## Additional public dataset candidates

### Strong real-phishing candidate: Phishing Pot

- Repository: https://github.com/rf-peixoto/phishing_pot
- Dataset card:
  https://github.com/rf-peixoto/phishing_pot/blob/main/DATASET_CARD.md
- License:
  https://github.com/rf-peixoto/phishing_pot/blob/main/LICENSE

The repository describes real-world phishing samples collected via honeypots
and declares CC BY-NC 4.0.

The current main commit is
`9bd4695f987b79e67d72c3b274aa91458b041b52`. The commit contains 12,864
`.eml` files.

Important limitation: the dataset card says the monitored addresses receive
phishing, spam, fraud, malware-delivery attempts, and other unsolicited email.
The repository name is not sufficient evidence that every file is phishing.
Per-sample verification is required before using the whole repository as
phishing-positive data.

### Generated phishing/legitimate candidate: E-PhishLLM

- Repository: https://github.com/pajola/e-phishGen
- Paper: https://arxiv.org/abs/2509.01791
- Dataset:
  https://raw.githubusercontent.com/pajola/e-phishGen/main/ephishLLM.json

The repository declares CC BY 4.0 for `ephishLLM.json`. The pinned commit
`ce620041d56b164d0152c8723ac6d77c5d1f0a94` contains 16,616 entries:

- 8,218 type `1` phishing entries
- 8,398 type `0` legitimate entries

Language codes in the dataset are:

- `en`: 11,502
- `it`: 2,701
- `de`: 2,349
- 64 additional entries across other language codes

The paper abstract says the dataset contains three languages, while the
repository README says English and Italian. This discrepancy is a limitation
that must be documented. The dataset is generated, so it is suitable for a
separate AI-generated phishing stress test, not as proof of unseen-LLM
generalization.

### Candidate pending verification

- English-Arabic Phishing Email Corpus:
  https://github.com/SaidSalloum/English-Arabic-Phishing-Email-Corpus

The repository describes 300 balanced legitimate/phishing emails, but no
dataset license or original paper verification was found in this pass. It
should remain a candidate only.

### Generic spam/ham candidates

- Enron-Spam:
  http://www.aueb.gr/users/ion/data/enron-spam/index.html
- TREC Spam Track:
  https://trec.nist.gov/data/spam.html

These sources define generic spam/ham tasks. They should not be used as
phishing-positive sources.

## Exclusion impact

The current processed training partition has 125,817 rows:

- 61,878 raw label `0`
- 63,939 raw label `1`

The current test partition has 39,154 rows:

- 17,312 raw label `0`
- 21,842 raw label `1`

| Policy | Training rows retained | Result |
| --- | ---: | --- |
| Current mapping | 125,817 | 61,878 label 0; 63,939 label 1 |
| Exclude uncertain sources: Enron, Nigerian_Fraud, phishing_email | 10,233 | 6,492 label 0; 3,741 label 1 |
| Exclude uncertain sources and generic spam positives (Ling/SpamAssassin label 1) | 8,057 | 6,492 legitimate; 1,565 confirmed phishing-positive |
| Generic spam/ham task: Ling + SpamAssassin only | 8,668 | 6,492 ham/legitimate; 2,176 generic spam |

Excluding uncertain sources removes 91.87% of the current training rows.
Excluding uncertain sources and generic spam positives removes 93.60%.

The 8,057-row phishing-specific subset contains only one confirmed phishing
source family, Nazario. It cannot support a source-family-held-out
phishing-specific evaluation.

## Source-disjoint evaluation strategy

The existing pipeline uses:

- source-file disjointness
- exact 200-character normalized subject/body fingerprint
- union-find across sources sharing a fingerprint

This is useful but incomplete. The next protocol should add:

1. Exact source-family grouping.
2. Exact normalized text and exact row matching.
3. Near-duplicate detection using 5-word shingles and MinHash/SimHash.
4. Source-family union across exact and near-duplicate matches.
5. Explicit checks for source, exact-row, content-group, and near-duplicate
   overlap.
6. A test set composed only of complete source families.
7. No test-set use for model selection or hyperparameter tuning.

The current source-family clusters are:

- CEAS_08.csv
- Nazario.csv
- Enron.csv, Ling.csv, Nigerian_Fraud.csv, SpamAssasin.csv,
  phishing_email.csv

The current source-family clustering is evidence that a true multi-source
source-held-out evaluation is not possible without additional verified
independent sources.

## Exact recommended dataset composition

### Primary phishing-specific evaluation

The current available minimum is:

- Training/validation positives:
  - Nazario raw label `1`: 1,565
- Training/validation legitimate negatives:
  - Ling raw label `0`: 2,401
  - SpamAssassin raw label `0`: 4,091

This is 8,057 rows and is not sufficient for a robust source-family-held-out
evaluation because it has only one confirmed phishing source family.

The recommended full composition after per-sample verification is:

- Training/validation:
  - Nazario confirmed phishing positives
  - Verified subset of PhishingPot phishing positives
  - Ling-Spam legitimate negatives
  - SpamAssassin ham negatives
- Held-out test:
  - A third independent verified real-phishing source family
  - A third independent legitimate source family

The full test composition cannot be constructed from the current corpus
because no third independent real-phishing source family is available.

The current preliminary composition is:

- Training/validation:
  - Nazario raw label `1`: 1,565
  - Ling raw label `0`: 2,401
  - SpamAssassin raw label `0`: 4,091
- Preliminary held-out test:
  - CEAS raw label `0`: 17,312
  - A verified subset of PhishingPot phishing positives, count pending

This preliminary test is source-disjoint from the current training sources,
but it is not a fully robust source-family-held-out evaluation. The
PhishingPot subset must be verified per sample, and exact/near-duplicate
overlap must be checked before use.

### Secondary AI-generated stress test

- Use the pinned E-PhishLLM commit and dataset.
- Use its explicit `type` labels.
- Report generated phishing and generated legitimate results separately.
- Do not claim unseen-LLM generalization from this dataset.

### Generic spam diagnostic

- Train: Ling raw label `0/1` and SpamAssassin raw label `0/1`
- Test: CEAS raw label `0/1`
- Train rows: 8,668
- Test rows: 39,154
- Labels: generic spam vs ham

This is a separate task and must not be described as phishing detection.

## Proposed experiment protocol

1. Pin and hash every source file and commit.
2. Preserve current labels and previous results.
3. Verify per-source label semantics from original documentation.
4. Assign every row to one of:
   - confirmed phishing
   - generic spam
   - legitimate/ham
   - fraud
   - uncertain
5. Exclude uncertain and fraud rows from phishing-specific training.
6. Build source-family groups using exact and near-duplicate matching.
7. Create a source-family-held-out test.
8. Use a separate source-family validation split only for hyperparameter
   selection.
9. Never tune on the held-out test.
10. Report source-level counts, class counts, confusion matrices, accuracy,
    phishing precision/recall/F1, ROC-AUC, PR-AUC, and false-positive rate.
11. Run multiple seeds and report mean and standard deviation.
12. Add bootstrap confidence intervals and paired significance tests after the
    source composition is fixed.
13. Keep the generic spam, fraud, real-phishing, and generated-phishing tasks
    separate.

## Evidence URLs

- CEAS 2008 live rules (archived):
  http://web.archive.org/web/20090216191520id_/http://ceas.cc:80/2008/challenge/live_rules.html
- CEAS 2008 lab rules (archived):
  http://web.archive.org/web/20090218011403id_/http://ceas.cc:80/2008/challenge/trec_rules.html
- CEAS 2008 call for participation (archived):
  http://web.archive.org/web/20090218011336id_/http://ceas.cc:80/2008/challenge/cfp.html
- Ling-Spam archive:
  https://www2.aueb.gr/users/ion/data/lingspam_public.tar.gz
- SpamAssassin public corpus README:
  https://spamassassin.apache.org/old/publiccorpus/readme.html
- Nazario README:
  https://monkey.org/~jose/phishing/README.txt
- Nazario license:
  https://monkey.org/~jose/phishing/LICENSE.txt
- CMU Enron dataset:
  https://www.cs.cmu.edu/~enron/
- Fraudulent E-mail Corpus:
  https://www.kaggle.com/datasets/rtatman/fraudulent-email-corpus
- Combined Kaggle release:
  https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset
- Phishing Pot repository:
  https://github.com/rf-peixoto/phishing_pot
- Phishing Pot dataset card:
  https://github.com/rf-peixoto/phishing_pot/blob/main/DATASET_CARD.md
- Phishing Pot license:
  https://github.com/rf-peixoto/phishing_pot/blob/main/LICENSE
- E-PhishGen repository:
  https://github.com/pajola/e-phishGen
- E-PhishGen paper:
  https://arxiv.org/abs/2509.01791
- English-Arabic candidate repository:
  https://github.com/SaidSalloum/English-Arabic-Phishing-Email-Corpus
- Enron-Spam original data page:
  http://www.aueb.gr/users/ion/data/enron-spam/index.html
- TREC Spam Track:
  https://trec.nist.gov/data/spam.html

## Remaining blockers

The current corpus cannot support a scientifically valid phishing-specific
source-held-out evaluation because:

- Only Nazario is a confirmed phishing-positive source.
- No current source provides a verified independent phishing-positive test
  family.
- Enron, Nigerian_Fraud, and phishing_email have uncertain label semantics.
- CEAS label `1` is generic spam.
- The current source-family clusters do not contain enough independent
  class-bearing families.
- PhishingPot requires per-sample verification before use.

No training should start until the source composition and test family are
approved.
