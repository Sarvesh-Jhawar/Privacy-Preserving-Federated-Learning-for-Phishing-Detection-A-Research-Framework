# Validated Dataset Report

## Decision

No model training was performed. The real-phishing test status is
`sufficient_for_single_source_held_out_test`.

## Label verification

The current mapping was not changed. Source-specific documentation was used
to classify existing sources:

- Nazario raw label 1 is a confirmed phishing-positive candidate.
- Ling raw label 0 is legitimate; raw label 1 is generic spam.
- SpamAssassin raw label 0 is legitimate/ham; raw label 1 is generic spam.
- CEAS raw label 0 is legitimate/ham; raw label 1 is generic spam.
- Nigerian_Fraud is fraud, not verified phishing.
- Enron and phishing_email remain uncertain and were excluded.

PhishingPot was classified per sample using deterministic evidence rules.
The run recorded `1975` verified phishing
samples, `7313` uncertain samples, and separate
spam/fraud/malware counts. Uncertain samples were excluded.

## HTML parsing diagnostics

- PhishingPot emails with parsing warnings: `3`.
- Fallback parser used: `3` email(s).
- HTML extraction failed with raw HTML retained: `0` email(s).
- Other `.eml` parsing errors: `11`.
- Warning counts by type: `{"html_parser_failed": 3, "html_parser_fallback_used": 3}`.

Affected sample filenames, SHA-256 digests, and warning details are recorded in
`label_verification_report.json`; email contents are not copied into the report.

E-PhishLLM original `type` labels were preserved.

## Dataset composition

### Real phishing

- Train/validation: Nazario positive, Ling legitimate, SpamAssassin ham.
- Test: CEAS legitimate plus verified PhishingPot phishing samples.
- Test sufficiency: `True`.

### Generic spam

- Train/validation: Ling and SpamAssassin raw labels 0/1.
- Test: CEAS raw labels 0/1.
- Task: generic spam vs ham, not phishing.

### AI-generated

- E-PhishLLM test dataset only.
- Original type labels preserved.
- Completely separate from real-phishing training.

## Leakage checks

The report records source, exact content, 200-character fingerprint, and
SimHash near-duplicate overlap. The real-phishing test is source-held-out only
when the source-family overlap check is false.

Current overlap report:

```json
{
  "real_phishing": {
    "partition_overlap": {
      "train_validation": {
        "source_overlap": [
          "Ling.csv",
          "Nazario.csv",
          "SpamAssasin.csv"
        ],
        "exact_content_overlap": 0,
        "fingerprint_200_overlap": 32,
        "near_duplicate_overlap": 1
      },
      "train_test": {
        "source_overlap": [],
        "exact_content_overlap": 0,
        "fingerprint_200_overlap": 0,
        "near_duplicate_overlap": 0
      },
      "validation_test": {
        "source_overlap": [],
        "exact_content_overlap": 0,
        "fingerprint_200_overlap": 0,
        "near_duplicate_overlap": 0
      }
    },
    "source_family_overlap": {
      "train_validation": true,
      "train_test": false,
      "validation_test": false
    },
    "independent_evaluation_status": "sufficient_for_single_source_held_out_test",
    "duplicate_statistics": {
      "train": {
        "row_count": 6443,
        "exact_raw_row_duplicates": 0,
        "exact_normalized_content_duplicates": 15,
        "fingerprint_200_duplicates": 59,
        "simhash_near_duplicate_pairs": 26,
        "source_family_count": 3
      },
      "validation": {
        "row_count": 1614,
        "exact_raw_row_duplicates": 1,
        "exact_normalized_content_duplicates": 6,
        "fingerprint_200_duplicates": 7,
        "simhash_near_duplicate_pairs": 6,
        "source_family_count": 3
      },
      "test": {
        "row_count": 19287,
        "exact_raw_row_duplicates": 4,
        "exact_normalized_content_duplicates": 215,
        "fingerprint_200_duplicates": 1232,
        "simhash_near_duplicate_pairs": 1189,
        "source_family_count": 2
      }
    }
  },
  "generic_spam": {
    "partition_overlap": {
      "train_validation": {
        "source_overlap": [
          "Ling.csv",
          "SpamAssasin.csv"
        ],
        "exact_content_overlap": 0,
        "fingerprint_200_overlap": 33,
        "near_duplicate_overlap": 1
      },
      "train_test": {
        "source_overlap": [],
        "exact_content_overlap": 0,
        "fingerprint_200_overlap": 0,
        "near_duplicate_overlap": 0
      },
      "validation_test": {
        "source_overlap": [],
        "exact_content_overlap": 0,
        "fingerprint_200_overlap": 0,
        "near_duplicate_overlap": 0
      }
    },
    "source_family_overlap": {
      "train_validation": true,
      "train_test": false,
      "validation_test": false
    },
    "duplicate_statistics": {
      "train": {
        "row_count": 6934,
        "exact_raw_row_duplicates": 2,
        "exact_normalized_content_duplicates": 10,
        "fingerprint_200_duplicates": 82,
        "simhash_near_duplicate_pairs": 75,
        "source_family_count": 2
      },
      "validation": {
        "row_count": 1734,
        "exact_raw_row_duplicates": 0,
        "exact_normalized_content_duplicates": 2,
        "fingerprint_200_duplicates": 8,
        "simhash_near_duplicate_pairs": 5,
        "source_family_count": 2
      },
      "test": {
        "row_count": 39154,
        "exact_raw_row_duplicates": 5,
        "exact_normalized_content_duplicates": 396,
        "fingerprint_200_duplicates": 4867,
        "simhash_near_duplicate_pairs": 1435512,
        "source_family_count": 1
      }
    }
  },
  "ai_generated": {
    "partition_overlap": {
      "source_overlap": [],
      "exact_content_overlap": 0,
      "fingerprint_200_overlap": 0,
      "near_duplicate_overlap": 0
    },
    "source_family_overlap": {
      "train_validation": false,
      "train_test": false,
      "validation_test": false
    },
    "duplicate_statistics": {
      "test": {
        "row_count": 16616,
        "exact_raw_row_duplicates": 0,
        "exact_normalized_content_duplicates": 0,
        "fingerprint_200_duplicates": 0,
        "simhash_near_duplicate_pairs": 0,
        "source_family_count": 1
      }
    }
  }
}
```

## Limitations

- PhishingPot verification is conservative evidence triage, not human review.
- A source-held-out test is not valid if the PhishingPot verified subset is
  too small or overlaps training source families.
- The current source-family structure may not support repeated independent
  source-held-out evaluation.
- E-PhishLLM is generated and cannot establish unseen-LLM generalization.

## Next approval gate

Do not train until the source composition and test-family sufficiency are
approved.
