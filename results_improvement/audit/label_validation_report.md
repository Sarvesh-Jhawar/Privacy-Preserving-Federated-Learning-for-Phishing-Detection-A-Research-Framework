# Label Validation

No labels were changed. The current mapping is retained as a secondary-release
baseline, but it is not sufficient evidence for a phishing-specific claim.

The official SpamAssassin public-corpus README defines generic spam versus ham.
The official Nazario README defines a hand-classified personal-inbox phishing
corpus. The CMU Enron page describes a real-email corpus without phishing
labels. CEAS, Ling, and Nigerian_Fraud require original source-specific
documentation before their raw label 1 values can be promoted to phishing.

The derived `phishing_email.csv` file does not establish source semantics.
The defensible policy is to keep generic spam/ham and phishing-specific tasks
separate and require an additional verified phishing-positive source before
training a robust phishing-specific binary dataset.
