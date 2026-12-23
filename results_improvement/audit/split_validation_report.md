# Split Validation

The current CEAS-only test split is source-disjoint and has no exact processed
row or 200-character content-group overlap. It remains a useful preserved
baseline.

The current source-family clusters are CEAS, Nazario, and one large cluster
containing Enron, Ling, Nigerian_Fraud, SpamAssassin, and phishing_email.
Only two source families contain both labels. A true multi-source independent
source-held-out evaluation is therefore not possible with the current corpus.

The test set has 39,154 rows, sender availability for all rows, no reply-to
availability, and only 7 HTML rows. It cannot establish modern or
generator-held-out generalization.
