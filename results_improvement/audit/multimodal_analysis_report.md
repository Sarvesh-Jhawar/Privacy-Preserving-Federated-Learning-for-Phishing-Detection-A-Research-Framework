# Multimodal Analysis

The existing ablation is not evidence that more modalities improve detection.
Text-only Logistic Regression is substantially stronger than the full
configuration, and full Random Forest is weaker than text+URL.

The test set has no reply-to availability and only 7 HTML rows. HTML and sender
mismatch features are therefore effectively zero. URL availability is
source-dependent. Full Random Forest has no URL/HTML/sender feature in its top
20 importances.

The current feature pipeline conflates missing with zero. The justified next
step is to add explicit availability indicators, run pairwise modality
ablations, and compare scaled Logistic Regression on a validation partition
without using the test set for model selection.
