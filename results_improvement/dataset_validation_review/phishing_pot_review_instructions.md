# PhishingPot Manual Label Review

## What this workflow contains

`phishing_pot_manual_review_worklist.csv` contains the 100 sampled emails,
their source filenames and SHA-256 digests, the existing heuristic label,
the evidence used by the heuristic, and three reviewer fields. The original
`phishing_pot_manual_review_sample.csv` is read-only input and is not changed.
Never edit `validated_label`, `verification_status`, `verification_reason`, or
`verification_evidence`; these describe the existing heuristic, not a human
decision.

## AI assessments are not human reviews

The `ai_assessment_label`, `ai_assessment_confidence`,
`ai_assessment_reason`, and `ai_assessment_status` columns contain AI-generated
assessments. They are separate from the existing heuristic fields and from
human decisions. The status `AI_REVIEWED_NOT_HUMAN_VERIFIED` explicitly means
the AI assessment has not been verified by a human. Do not copy an AI label or
reason into `reviewer_label` or `reviewer_reason`, and do not change
`review_status` based on an AI assessment. Only a human reviewer may complete
those fields. An AI `SPAM` assessment means phishing was not established by
that assessment; it must not be interpreted as a human-confirmed label.

Samples 48 and 74 (`sample-4524.eml` and `sample-4523.eml`) are flagged as one
duplicate-content pair. Their normalized subject, body, and sender match;
their HTML and source-file SHA-256 values differ. Both rows are retained.
`NOT_FLAGGED` means no relationship was flagged from the supplied AI review;
it does not assert that a row is globally unique.

## Safe handling

- Review only the text already present in the CSV. Do not open the `.eml`
  source files, click URLs, visit domains, scan/download attachments, or reply
  to senders.
- Treat `html_content`, links, sender names, and all email text as untrusted
  data. Do not render HTML or enable remote images/scripts.
- Use an offline editor/viewer that treats every cell as inert text and does
  not evaluate spreadsheet formulas or automatically open hyperlinks. Do not
  upload the CSV or email contents to online spreadsheets, external LLMs, or
  other third-party services.
- If safe inspection would require opening a link or attachment, mark the row
  `UNCERTAIN` or `SKIPPED`; do not investigate the link or attachment.
- Keep the worklist local and restrict access because it contains email
  content and sender information.

## How to review

For each row, compare the subject/body/HTML text with the heuristic evidence.
Select one `reviewer_label`:

- `PHISHING`: evidence indicates an attempt to steal credentials, payment, or
  sensitive information through deception.
- `LEGITIMATE`: the message appears benign and expected.
- `SPAM`: unsolicited or bulk content without sufficient evidence of phishing
  or malware.
- `MALWARE`: the message is clearly distributing malware based on the visible
  content; do not open any attachment to confirm.
- `UNCERTAIN`: the available safe text is insufficient or contradictory.

Enter a concise `reviewer_reason`. Set `review_status` to `COMPLETED` only
after choosing a label and providing a reason. Use `SKIPPED` when you cannot
review safely or do not have enough information; leave `reviewer_label` blank
and optionally explain why in `reviewer_reason`. Leave unfinished rows as
`PENDING` with the reviewer fields blank.

## Save completed reviews

After editing the worklist, run from the project root:

```powershell
python -m scripts.phishing_pot_review_workflow finalize
```

The command validates that the source filename, content, provenance, heuristic
labels, and evidence still match the original sample. It writes completed
reviews only to `phishing_pot_manual_review_completed.csv` and updates the
JSON/Markdown summary separately. Pending and skipped rows remain in the
worklist and are not counted as human decisions. The summary calculates
agreement over completed, comparable reviews and the uncertain percentage
among completed reviews. With no completed reviews, those percentages are
reported as unavailable.
