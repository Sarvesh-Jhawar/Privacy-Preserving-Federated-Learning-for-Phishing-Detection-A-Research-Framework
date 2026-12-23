# Experimental Readiness Report

**Report date:** 2026-12-16  
**Overall status:** **BLOCKED**  
**Model training performed:** No  
**Metrics generated:** No

## Executive decision

No current performance experiment is authorized by the scientific readiness gates. Dataset audit and manual PhishingPot review may continue; prior legacy-path results are not accepted as validated research results.

## Experiment status

| Experiment | Status | Dataset / labels |
|---|---|---|
| `centralized_real_phishing` | **blocked** | `real_phishing`: legitimate, phishing |
| `centralized_generic_spam` | **blocked** | `generic_spam`: legitimate, generic_spam |
| `federated_real_phishing` | **blocked** | `real_phishing`: legitimate, phishing |
| `federated_generic_spam` | **blocked** | `generic_spam`: legitimate, generic_spam |
| `e_phishllm_external_evaluation` | **blocked** | `ai_generated`: legitimate, phishing |

### Centralized Real Phishing

- train source 'Ling.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- train source 'Nazario.csv' is class-confounded: found ['phishing'], expected ['legitimate', 'phishing'].
- train source 'SpamAssasin.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- validation source 'Ling.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- validation source 'Nazario.csv' is class-confounded: found ['phishing'], expected ['legitimate', 'phishing'].
- validation source 'SpamAssasin.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- test source 'CEAS_08.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- test source 'PhishingPot' is class-confounded: found ['phishing'], expected ['legitimate', 'phishing'].
- train/validation has 32 shared 200-character fingerprints.
- train/validation has 5 SimHash signature pairs at Hamming distance <= 3.
- train contains 15 repeated exact-content rows; use group-aware manifests/weights.
- validation contains 6 repeated exact-content rows; use group-aware manifests/weights.
- test contains 215 repeated exact-content rows; use group-aware manifests/weights.
- PhishingPot heuristic candidates are weak labels, not human-verified phishing; this benchmark requires independently adjudicated positives.

Label policy: source-specific validated_label; PhishingPot heuristics remain weak and are ineligible for primary ground-truth metrics

### Centralized Generic Spam

- train/validation has 33 shared 200-character fingerprints.
- train/validation has 17 SimHash signature pairs at Hamming distance <= 3.
- train contains 10 repeated exact-content rows; use group-aware manifests/weights.
- validation contains 2 repeated exact-content rows; use group-aware manifests/weights.
- test contains 396 repeated exact-content rows; use group-aware manifests/weights.

Label policy: CEAS/Ling/SpamAssassin source semantics; generic spam is not phishing

### Federated Real Phishing

- train source 'Ling.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- train source 'Nazario.csv' is class-confounded: found ['phishing'], expected ['legitimate', 'phishing'].
- train source 'SpamAssasin.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- validation source 'Ling.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- validation source 'Nazario.csv' is class-confounded: found ['phishing'], expected ['legitimate', 'phishing'].
- validation source 'SpamAssasin.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- test source 'CEAS_08.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- test source 'PhishingPot' is class-confounded: found ['phishing'], expected ['legitimate', 'phishing'].
- train/validation has 32 shared 200-character fingerprints.
- train/validation has 5 SimHash signature pairs at Hamming distance <= 3.
- train contains 15 repeated exact-content rows; use group-aware manifests/weights.
- validation contains 6 repeated exact-content rows; use group-aware manifests/weights.
- test contains 215 repeated exact-content rows; use group-aware manifests/weights.
- PhishingPot heuristic candidates are weak labels, not human-verified phishing; this benchmark requires independently adjudicated positives.
- No validated source-family client assignment exists at D:\final_year_project\data\validated\client_assignment.json.

### Federated Generic Spam

- train/validation has 33 shared 200-character fingerprints.
- train/validation has 17 SimHash signature pairs at Hamming distance <= 3.
- train contains 10 repeated exact-content rows; use group-aware manifests/weights.
- validation contains 2 repeated exact-content rows; use group-aware manifests/weights.
- test contains 396 repeated exact-content rows; use group-aware manifests/weights.
- The validated training data contain fewer than three independent source families for the three simulated clients.
- No validated source-family client assignment exists at D:\final_year_project\data\validated\client_assignment.json.

### E Phishllm External Evaluation

- No validated real-phishing model is currently available.
- A dedicated external-test evaluator that binds evaluation to the validated training manifest is not implemented.

Label policy: E-PhishLLM original type labels remain external, test-only, and not human-adjudicated

## Partition evidence

### real_phishing

Status: **blocked**  
Validated manifest SHA-256: `632f1b106d183c1c63da681b7b86f7e3347b0f530cdcf741e84aa204c5a59b72`

| Split | Rows | Class counts | Source × class counts |
|---|---:|---|---|
| train | 6443 | `{"legitimate": 5196, "phishing": 1247}` | `{"Ling.csv": {"legitimate": 1927}, "Nazario.csv": {"phishing": 1247}, "SpamAssasin.csv": {"legitimate": 3269}}` |
| validation | 1614 | `{"legitimate": 1296, "phishing": 318}` | `{"Ling.csv": {"legitimate": 474}, "Nazario.csv": {"phishing": 318}, "SpamAssasin.csv": {"legitimate": 822}}` |
| test | 19287 | `{"legitimate": 17312, "phishing": 1975}` | `{"CEAS_08.csv": {"legitimate": 17312}, "PhishingPot": {"phishing": 1975}}` |

Blockers:
- train source 'Ling.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- train source 'Nazario.csv' is class-confounded: found ['phishing'], expected ['legitimate', 'phishing'].
- train source 'SpamAssasin.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- validation source 'Ling.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- validation source 'Nazario.csv' is class-confounded: found ['phishing'], expected ['legitimate', 'phishing'].
- validation source 'SpamAssasin.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- test source 'CEAS_08.csv' is class-confounded: found ['legitimate'], expected ['legitimate', 'phishing'].
- test source 'PhishingPot' is class-confounded: found ['phishing'], expected ['legitimate', 'phishing'].
- train/validation has 32 shared 200-character fingerprints.
- train/validation has 5 SimHash signature pairs at Hamming distance <= 3.
- train contains 15 repeated exact-content rows; use group-aware manifests/weights.
- validation contains 6 repeated exact-content rows; use group-aware manifests/weights.
- test contains 215 repeated exact-content rows; use group-aware manifests/weights.
- PhishingPot heuristic candidates are weak labels, not human-verified phishing; this benchmark requires independently adjudicated positives.
### generic_spam

Status: **blocked**  
Validated manifest SHA-256: `2ba0fd32346824398e7e89fd0de68a653bd54f3e0fd6714f29da73593f8f3e5e`

| Split | Rows | Class counts | Source × class counts |
|---|---:|---|---|
| train | 6934 | `{"generic_spam": 1737, "legitimate": 5197}` | `{"Ling.csv": {"generic_spam": 370, "legitimate": 1912}, "SpamAssasin.csv": {"generic_spam": 1367, "legitimate": 3285}}` |
| validation | 1734 | `{"generic_spam": 439, "legitimate": 1295}` | `{"Ling.csv": {"generic_spam": 88, "legitimate": 489}, "SpamAssasin.csv": {"generic_spam": 351, "legitimate": 806}}` |
| test | 39154 | `{"generic_spam": 21842, "legitimate": 17312}` | `{"CEAS_08.csv": {"generic_spam": 21842, "legitimate": 17312}}` |

Blockers:
- train/validation has 33 shared 200-character fingerprints.
- train/validation has 17 SimHash signature pairs at Hamming distance <= 3.
- train contains 10 repeated exact-content rows; use group-aware manifests/weights.
- validation contains 2 repeated exact-content rows; use group-aware manifests/weights.
- test contains 396 repeated exact-content rows; use group-aware manifests/weights.
### ai_generated

Status: **external_test_only**  
Validated manifest SHA-256: `b6628fcfa20badf61f6b13c6bf40077507a288d93505445d5eb2cc3c9fbb4e35`

| Split | Rows | Class counts | Source × class counts |
|---|---:|---|---|
| train | 0 | `{}` | `{}` |
| validation | 0 | `{}` | `{}` |
| test | 16616 | `{"legitimate": 8398, "phishing": 8218}` | `{"E-PhishLLM": {"legitimate": 8398, "phishing": 8218}}` |

Blockers:
- None.

## Pipeline corrections applied

- Centralized and federated loaders read validated_label from data/validated, never data/processed or data/label_mapping.json.
- Source-specific raw-label semantics are checked against the task policy; generic_spam is a distinct class and cannot become phishing.
- PhishingPot heuristic candidates are recorded as weak labels and block primary phishing readiness; AI assessments are not used as labels.
- E-PhishLLM is test-only and cannot be loaded as a training task.
- The common loader checks class and per-source class coverage, test source-family holdout, exact/fingerprint/SimHash cross-split overlap, and repeated exact rows before model fitting.
- Centralized and federated reports carry the same SHA-256 fingerprint over the task's train, validation, and test CSV manifests.
- Federated assignment is source-family based; each of three clients must contain both classes. Experiment runners use sample-count-weighted aggregation only.
- Legacy model artifacts and evaluation reports without validated-manifest provenance are rejected by serving/report endpoints.

## Corrections still required before training

- Obtain independently adjudicated phishing positives and legitimate examples from multiple source families; do not promote PhishingPot heuristic or AI labels.
- Regenerate train/validation/test assignment by exact and near-duplicate connected groups, then remove or group-weight repeated rows so each split's units are defensible.
- Ensure every source family in each benchmark split contains both task classes and that the held-out test contains at least one independently sourced, class-crossed family.
- For three-client FL, provide at least three independently justified training source families with both classes and a separately held-out source-family test; document the client assignment.
- Resolve upstream academic-use/redistribution permissions for CEAS, Ling, and SpamAssassin before release or broader reuse.
- Implement the separate evaluator for E-PhishLLM and compare its test manifest with the trained model's manifest before reporting external results.

## Commands after readiness passes

These commands are not authorized until the readiness checker reports a pass. The E-PhishLLM external evaluator still needs to be implemented.

```powershell
python -m scripts.check_experimental_readiness --force
python -m scripts.run_centralized_seed_sweep --task real_phishing --feature-mode text --seeds 42 43 44 45 46
python -m scripts.run_centralized_seed_sweep --task real_phishing --feature-mode text_url --seeds 42 43 44 45 46
python -m scripts.run_centralized_seed_sweep --task real_phishing --feature-mode full --seeds 42 43 44 45 46
python -m scripts.run_centralized_seed_sweep --task generic_spam --feature-mode full --seeds 42 43 44 45 46
python -m scripts.run_centralized_seed_sweep --task generic_spam --feature-mode text --seeds 42 43 44 45 46
python -m scripts.run_centralized_seed_sweep --task generic_spam --feature-mode text_url --seeds 42 43 44 45 46
python -m scripts.run_improved_centralized --task real_phishing --seeds 42 43 44 45 46
python -m scripts.run_federated_seed_sweep --task real_phishing --algorithm fedavg --client-assignment data/validated/client_assignment.json --rounds 10 --seeds 42 43 44 45 46
python -m scripts.run_federated_seed_sweep --task real_phishing --algorithm fedprox --client-assignment data/validated/client_assignment.json --rounds 10 --proximal-mu 0.01 --seeds 42 43 44 45 46
python -m scripts.run_federated_seed_sweep --task generic_spam --algorithm fedavg --client-assignment data/validated/client_assignment.json --rounds 10 --seeds 42 43 44 45 46
python -m scripts.run_federated_seed_sweep --task generic_spam --algorithm fedprox --client-assignment data/validated/client_assignment.json --rounds 10 --proximal-mu 0.01 --seeds 42 43 44 45 46
```

Centralized and federated runs use the exact same task partition files and `validated_manifest_sha256`. Generic spam runs use `generic_spam` as the positive class and are not phishing experiments. FedAvg/FedProx runs are simulations; aggregation alone does not guarantee privacy.

## Source and split gate details

The machine-readable JSON contains per-partition source/class and verification-status counts, file digests, duplicate overlap evidence, and every blocker. PhishingPot AI assessments and human review fields are not used to derive the model target. E-PhishLLM remains test-only with its original labels.
