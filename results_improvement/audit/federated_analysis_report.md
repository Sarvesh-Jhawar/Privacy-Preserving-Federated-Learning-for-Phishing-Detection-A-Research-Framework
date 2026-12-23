# Federated Analysis

The current client assignment is a controlled simulation only. The education
client has 2,832 samples and 15.7% phishing, while the general-business client
has 89,215 samples and 53.2% phishing. The general-business client dominates
sample-count-weighted FedAvg.

Round-5 FedAvg is weaker than the finance local model on accuracy and phishing
F1. FedAvg is a compromise across heterogeneous clients and does not guarantee
improvement over every local model.

The next experiment should preserve this baseline, run multiple seeds and
more rounds, and compare FedAvg, equal-weight diagnostic aggregation, and
verified FedProx without tuning on the test set.
