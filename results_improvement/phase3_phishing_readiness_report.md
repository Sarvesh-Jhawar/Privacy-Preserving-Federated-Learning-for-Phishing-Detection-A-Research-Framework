# Phase 3: Phishing Dataset Readiness Assessment

**Assessment:** Current local data do **not** support a scientifically
defensible primary phishing experiment. No model training was performed and no
dataset, label, manifest, or prior result was changed for this assessment.

## Executive decision

There is **no currently available, independently labeled source family with
both confirmed phishing and legitimate messages** in the project inventory.
The existing `real_phishing` partitions contain both class names, but class
and source are perfectly confounded: Nazario supplies the development
phishing positives, Ling and SpamAssassin supply development negatives, and
the test combines heuristic PhishingPot positives with CEAS ham. PhishingPot
labels are not human-verified. This design cannot distinguish phishing
behavior from source, collection, or modality artifacts.

The local E-PhishLLM dataset does contain source-labeled phishing and
legitimate examples, including English examples, but it is a separate
AI-generated external-test corpus. It has no sender/HTML/attachment fields,
no per-record generator identity, and no whole-generator holdout. It cannot
replace a human-phishing primary benchmark or support unseen-generator
generalization.

**Verdict:** Primary confirmed-label phishing evaluation, source-held-out
phishing evaluation, phishing multimodal ablation, and phishing federated
learning are **blocked**. A separate E-PhishLLM external evaluation may be
possible only after a valid human-phishing model and a dedicated external
evaluator exist. Human-edited/paraphrased phishing evaluation is not currently
possible because no such labeled, provenance-tracked set is present.

## Direct findings

### Verified phishing and legitimate labels

- **Nazario** is the only local corpus identified as a
  source-documented, hand-classified phishing-positive corpus. It has 1,565
  phishing messages and no legitimate class.
- **CEAS_08, Ling-Spam, and SpamAssassin** have documented ham/spam semantics.
  Their ham examples can be considered legitimate for their documented
  corpus context, but their spam examples are **generic spam, not verified
  phishing**. None supplies the missing confirmed phishing class.
- **PhishingPot** contains real-world unsolicited emails, but the project's
  1,975 “phishing” examples are deterministic-rule candidates. The 100-row AI
  worklist has 40 AI PHISHING, 46 SPAM, 13 UNCERTAIN, and 1 LEGITIMATE
  assessment; all 100 human-review records remain pending. Neither the
  heuristic labels nor AI assessments are human-verified ground truth.
- **Enron** and the aggregate `phishing_email.csv` have unresolved
  source-specific label semantics/provenance. **Nigerian_Fraud** is fraud,
  not automatically phishing.
- Therefore, **no local source contains both independently verified phishing
  and legitimate examples**. The combined validated split is not evidence to
  the contrary because its classes come from different sources.

### AI-generated and human-edited phishing

- **E-PhishLLM:** 8,218 records with original `type=1` phishing and 8,398
  with `type=0` legitimate, kept test-only. Direct inspection of the pinned
  local JSON shows only `Subject`, `Body`, `type`, and `Language`. Of these,
  English records include 5,996 type-1 and 5,506 type-0 messages; other
  languages are also present. The source manifest identifies a single
  E-PhishGen repository commit, but records do not identify a generator/model
  per message. These are dataset-provided types, not human-adjudicated labels.
- **AIGPED** is mentioned in the acquisition survey as a possible source of
  LLM-rewritten phishing, but it is not present locally and its class counts,
  per-message generator provenance, and source-family holdout are unverified.
  “LLM-rewritten” must not be reported as human-edited.
- **No human-edited/paraphrased phishing dataset or variant group identifiers
  are present locally.** No result can currently be reported separately for
  human-written, AI-generated, and human-edited phishing with comparable,
  verified labels and controlled provenance. The existing real-world
  collections do not include an explicit writer-origin field that proves
  messages are human-written.

## Local dataset inventory and readiness

Classifications below are for **phishing research**. “Suitable for
exploratory analysis” does not mean suitable for primary ground-truth metrics.
Counts are local inventory counts from the audit/acquisition reports and
validated manifests; they are not claims that every record is usable for
every purpose.

| Dataset / source | Available labels and provenance | Modalities available or established | License / source independence | Classification |
|:---|:---|:---|:---|:---|
| **Nazario** (1,565) | Source-documented, hand-classified phishing positives only; no legitimate examples. | Local CSV has sender/recipient/date/subject/body and URL-related fields. Balanced HTML or attachments are not established. | Local manifest records CC BY 4.0. A distinct phishing source, but positive-only. | **Suitable for exploratory analysis** (positive-only; cannot form a two-class split alone). |
| **CEAS_08** (39,154) | 17,312 ham and 21,842 generic spam, not phishing. | Sender/receiver/date/subject/body and URL-related column in source CSV; useful balanced phishing HTML is not established. | No explicit dataset license found in reviewed local records. | **Unsuitable** for phishing labels; retain only for generic ham/spam work. |
| **Ling-Spam** (2,859) | 2,401 ham and 458 generic spam. | Subject/body text; sender headers and balanced URL/HTML/attachment coverage are absent or unestablished in the local representation. | No clear general redistribution license; local manifest notes attribution/use agreement. | **Unsuitable** as phishing data. |
| **SpamAssassin** (5,809) | 4,091 ham and 1,718 generic spam. | Text and some sender/header fields; class-balanced HTML, URL, and attachment evidence is not established. | No clear reusable license in reviewed records; original messages may remain copyrighted. | **Unsuitable** as phishing data. |
| **Enron** (29,767 local rows) | Raw-label semantics are not sufficiently verified for a phishing/legitimate mapping. | Subject/body; some source exports include other fields, but balanced multimodal coverage is not established. | License/rights unresolved; no validated per-message source family for this use. | **Unsuitable** until label and row-level provenance are verified. |
| **Nigerian_Fraud** (3,332) | Fraud/419 examples; no verified phishing or legitimate class. | Text and some sender/URL-related fields in the local representation; HTML/attachments not established. | License/rights unresolved. | **Unsuitable**; fraud must remain distinct from phishing. |
| **`phishing_email.csv`** (82,485) | Aggregated binary labels and row-level provenance are unresolved; overlap with Enron and component corpora is documented. | Combined text; consistent raw subject, headers, HTML, URLs, and MIME are not established. | The enclosing Kaggle release records CC BY-SA 4.0, but that does not resolve rights or label semantics for each upstream component. | **Unsuitable** as-is. |
| **PhishingPot** (12,862 raw `.eml`) | Mixed unsolicited mail. The current rule-based pipeline marks 1,975 candidates; this is weak labeling, not independent review. The 100-record AI/manual worklist is all pending human review. | Variable raw MIME may contain body, headers, sender, HTML, URLs, attachment metadata, and timestamps. In the current phishing test extraction, HTML occurs in 1,945/1,975 PhishingPot positives versus 6/17,312 CEAS negatives; Reply-To occurs in 392 positives and no CEAS negatives. This is severe modality/source confounding. Attachments are not represented in the validated feature table. | Pinned repository commit; CC BY-NC 4.0 dataset card (non-commercial only). One monitored-address collection family; campaign/source independence is not established by the current manifest. | **Suitable for exploratory analysis** only; not primary ground truth. |
| **E-PhishLLM** (16,616) | 8,218 original type-1 phishing and 8,398 type-0 legitimate examples in a distinct test-only dataset. Labels are source-provided, not human adjudication. | Subject/body/language. URL regex matches are present in some text; sender headers, HTML, and attachments are not established in the current data. | Pinned E-PhishGen commit; dataset manifest records CC BY 4.0. Single corpus/commit; no whole-generator holdout or per-record generator ID. | **Suitable for external evaluation only**, after a valid phishing model/evaluator exists; not for primary training or unseen-generator claims. |
| **`real_phishing` validated aggregate** (6,443 train / 1,614 validation / 19,287 test) | Train/validation phishing all Nazario; legitimate all Ling/SpamAssassin. Test phishing all PhishingPot heuristic; legitimate all CEAS. | Sparse and highly source-skewed HTML and Reply-To fields; modality availability can identify the source/class. | Source-disjoint by partition in a narrow sense, but each source is class-confounded. Existing audit/readiness gate blocks this task. | **Suitable for exploratory analysis** only as a weak-label/source-confounding diagnostic; not primary evaluation. |
| **`generic_spam_phase1_v1`** | Legitimate/ham versus generic-spam labels; source-held-out CEAS test; no phishing labels. | Fixed 71-feature pipeline on the derived CSV fields; underlying modality availability remains source-skewed. | Derived, grouped/deduplicated benchmark; CEAS remains test source. | **Unsuitable** for phishing claims; valid only for the separately named generic-spam task. |

Other root CSVs such as the telecom churn and Android malware datasets are not
email phishing datasets and are excluded from this assessment.

## Public candidates already surveyed

These are acquisition leads, not local data or ready-to-use benchmarks. Their
status and limitations come from the existing
[dataset acquisition report](./dataset_acquisition_report.md); properties
marked unknown there remain unknown here.

| Candidate | Relevant evidence | Classification for this project |
|:---|:---|:---|
| **PhishPLENS** (not acquired) | Zenodo record reports 386 phishing, 259 legitimate, and 142 spam, CC BY 4.0, sanitized `.eml`. Who assigned/adjudicated labels, channel × class counts, and per-message source-family IDs are unresolved. | **Suitable for exploratory analysis** only after author clarification, field audit, consent/privacy review, and deduplication. Not currently valid primary/source-held-out data. |
| **SpearPhishMX** (not acquired) | Spanish-language phishing/legitimate collection, CC BY 4.0 per record; exact class counts and annotation/adjudication details were not verified. Raw HTML/full MIME is not established. | **Suitable for exploratory analysis** after label/count verification, or a separately scoped Spanish external test; not an English primary benchmark today. |
| **English/Arabic parallel corpus** (not acquired) | Paper reports both classes and parallel text; exact per-language counts, original source lineage, and redistribution rights are unverified. | **Suitable for exploratory analysis** as possible text-only language shift only after rights, labels, lineage, and translation-group IDs are verified. |
| **Nine-corpus Phishing Email Detection merge** (not acquired) | The release groups spam, scam, and phishing under one label and includes sources overlapping this repository; row-level source lineage/raw MIME are unavailable in reviewed evidence. | **Unsuitable** as-is. |
| **AIGPED** (not acquired) | Includes an LLM-rewritten phishing category according to the survey, but counts, model identity, per-record provenance, label verification, and family holdout are unresolved. | **Suitable for exploratory analysis** only after generator, source, and label verification; not human-edited data. |
| **CPM-CC Email Metadata** (not acquired) | 62 phishing and 47 legitimate metadata records, including a synthetic/pattern-validated portion; raw body/HTML detector modalities are not established. CC BY 4.0 per record. | **Suitable for exploratory analysis** for a separate metadata-method study, not this text/HTML email detector. |
| **Tri-class multilingual email dataset** (not acquired) | Phishing/spam/valid classes are described, but counts, label method, family identifiers, practical access, and redistribution rights are unresolved; access is marked embargoed in the survey. | **Unsuitable** until access and provenance are verified. |
| **Education-targeted dataset** (not acquired) | Counts, annotation, format, and license were not identified in reviewed metadata. | **Unsuitable** until these facts are established. |
| **PhishSus-BD** (not acquired) | Survey of 883 respondents judging six scenarios, not 883 independently collected emails. CC BY 4.0 per record. | **Unsuitable** for email-model training/evaluation; a separate human-susceptibility study is possible. |

No public candidate in the surveyed report is already verified to meet the
primary benchmark criteria. Do not interpret a release-level CC BY statement
as settling licensing for all upstream constituents.

## Source-disjoint split feasibility

| Available data/design | Both task classes in partitions? | Source-disjoint? | Scientifically valid phishing evaluation? |
|:---|:---|:---|:---|
| Current `real_phishing` | Yes by aggregate row counts. | Test source families are disjoint from development families. | **No.** Every class is tied to a different source; test positives are heuristic PhishingPot and negatives are CEAS ham. |
| Phase 1 generic-spam benchmark | Yes: legitimate and generic spam in train, validation, and CEAS test. | CEAS is held out from Ling/SpamAssassin development sources. | **No for phishing.** It is a defensible, separately named generic-spam task only. |
| E-PhishLLM | Both original type labels in its test-only partition. | One external corpus; no source-family or generator-level holdout evidence. | **No primary human-phishing claim.** It may support an external AI-corpus test after a valid human-phishing model exists. |
| Available combined human/real-world sources | No source provides both verified phishing and legitimate labels. | A source-held-out split can be made mechanically, but classes are source-confounded. | **No.** More rows or stricter row splitting cannot resolve the label/source confounding. |

The older
[validated dataset report](./validated_dataset_report.md) calls the
real-phishing test “sufficient” based on row counts and source disjointness.
The later [dataset audit](./dataset_audit_report.md) documents why that
technical status is not a scientifically valid phishing benchmark; its
class/source and label-provenance findings should govern readiness.

## Multimodal and leakage assessment

- The validated partitions contain subject, body, sender, Reply-To, and HTML
  columns, but column presence does not mean useful or balanced modality
  coverage. URL features are extracted from body/HTML rather than being a
  uniformly populated field. Attachments and recipient headers are not
  available in the normalized validated schema.
- Development phishing positives are Nazario and have no useful HTML coverage
  established; the test's PhishingPot positives are HTML-rich while CEAS
  negatives are nearly all HTML-absent. Reply-To is likewise present only in
  a subset of PhishingPot positives. A model could learn source or missingness
  rather than modality-specific phishing behavior.
- The legacy source files and merged `phishing_email.csv` have expected
  content overlap. The Phase 1 generic-spam benchmark solved its own
  duplicate-group problem, but that does not convert its labels into phishing.
- Existing audit evidence found zero exact/fingerprint/SimHash overlap between
  current real-phishing train/test or validation/test partitions, but found
  train/validation weak-similarity candidates and 215 extra exact-content rows
  across 117 groups within the real-phishing test. The PhishingPot samples 48
  and 74 also belong to a same-content group with sample-4543.
- These checks address message duplication, not source/class confounding,
  uncertain annotation, or generated-variant leakage. New data must carry
  stable campaign, source-family, and related-variant group identifiers.

## Minimum additional data required

To unblock the core study, acquire or obtain permissioned access to a
benchmark with:

1. **At least four independent source families**, each containing both
   independently documented phishing and legitimate emails. For three-client
   federated simulation, assign three class-crossed families to clients and
   reserve at least one entire independent family for source-held-out test.
   If a separately source-held-out validation set is also required, add at
   least one further family rather than borrowing test data.
2. **Independent annotation evidence:** documented phishing-vs-legitimate
   definitions, human/expert annotation and adjudication procedure, and
   spam, fraud, malware, and uncertain labels kept separate. Preserve
   reviewer-level evidence and do not substitute AI labels for human labels.
3. **Message-level provenance:** stable source-family, collection method/time,
   campaign/variant group, and source identifiers. Keep duplicate emails,
   campaigns, translations, generated messages, and human-edited derivatives
   together when splitting.
4. **Comparable modality coverage:** subject/body, sender/header fields,
   HTML when present, URLs in a safe/defanged form, and attachment metadata.
   Report missingness by source and label; ensure modality presence does not
   identify a source or class. Do not require redistribution of executable
   attachments.
5. **Explicit research-use rights, consent/privacy basis, and attribution**
   for every component source, not only the container or merged release.

For **human-written vs AI-generated vs human-edited** comparisons, also
acquire a labeled, controlled evaluation set with writing-origin provenance.
Human-edited items need links to their base message and edit provenance;
keep each base/edited pair in one group. For an **unseen-generator** claim,
record generator/model/version per message and hold out an entire generator
from all training and validation.

Four source families are the minimum for the three-client/source-held-out-test
design, not a guarantee of statistical power or broad generalization. Five or
six or more independent families would permit multiple held-out-family
evaluations and stronger uncertainty reporting.

## Final recommendation

Do **not** proceed to primary phishing model training or report current
generic-spam results as phishing results. Keep the existing generic-spam
benchmark separate. Keep PhishingPot weak labels and AI worklist values
separate from human review. Keep E-PhishLLM test-only and restrict any later
claim to the corpus, languages, and labels actually documented. The smallest
defensible next step is to secure a mixed-class, source-identified,
human-annotated collection meeting the conditions above; PhishPLENS is a
candidate for author clarification, not a verified solution.

## Evidence and provenance inspected

- [Dataset audit](./dataset_audit_report.md) and
  [machine-readable audit](./dataset_audit_report.json)
- [Dataset acquisition report](./dataset_acquisition_report.md) and
  [machine-readable acquisition evidence](./dataset_acquisition_report.json)
- [Experimental readiness report](./experimental_readiness_report.md)
- [Local data inventory and cautions](../data/README.md),
  [release provenance](../data/dataset_provenance.json), and
  [source-specific label mapping record](../data/label_mapping.json)
- [Real-phishing source manifest](../data/validated/real_phishing/source_manifest.json)
  and [summary](../data/validated/real_phishing/summary.json)
- [E-PhishLLM source manifest](../data/validated/ai_generated/source_manifest.json),
  [summary](../data/validated/ai_generated/summary.json), and pinned
  [local source JSON](../data/raw/e_phish_llm/ephishLLM_ce620041.json)
- PhishingPot pinned [dataset card](../data/raw/phishing_pot/rf-peixoto-phishing_pot-9bd4695/DATASET_CARD.md)
  and [manual review summary](./dataset_validation_review/phishing_pot_manual_review_summary.md)
- The public candidate sources and uncertainty qualifications are listed in
  the acquisition report; no data was downloaded for this assessment.
