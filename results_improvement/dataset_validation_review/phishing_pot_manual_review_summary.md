# PhishingPot Manual Review Summary

AI assessments, heuristic labels, and human reviewer decisions are
separate fields. AI assessments are not human-verified labels.

## AI assessments (not human verified)

- AI-assessed rows: 100
- AI label counts:
  - `LEGITIMATE`: 1
  - `PHISHING`: 40
  - `SPAM`: 46
  - `UNCERTAIN`: 13
- `SPAM` means spam was assessed; phishing was not established.
- AI assessment status counts:
  - `AI_REVIEWED_NOT_HUMAN_VERIFIED`: 100
- AI confidence counts:
  - `High`: 76
  - `Low`: 8
  - `Medium`: 16

## Duplicate relationships flagged

- Duplicate groups: 1
- Records flagged: 2
- These are supplied duplicate relationships, not an exhaustive
  assertion that all unflagged messages are unique.
- `PHISHINGPOT-DUP-48-74`: samples 48, 74 (sample-4524.eml, sample-4523.eml)
  - Evidence: Normalized subject, body, and sender match. HTML content differs. Source SHA-256 values differ.
  - Source SHA-256 values: 02316eb5a17315e7b5a803d048fc23dc5d3759ee593796529d7017fa2424ca4c, ddeaa18b853570b5d63c0af9e0047ffdb3dd8d816cd3fcd9a1359de2b651c7ab

## Human review

Human-review results are calculated only from rows marked `COMPLETED`.
AI assessments do not set or substitute for reviewer fields.
The original heuristic label remains unchanged.

- Sample rows: 100
- Completed: 0
- Pending: 100
- Skipped: 0
- Agreement among comparable completed reviews: Not yet computable
- Uncertain decisions among completed reviews: Not yet computable

## Disagreement categories

No disagreements recorded.

No completed human reviews exist yet. Agreement, disagreement,
and uncertain-decision percentages are therefore unavailable,
not zero.
