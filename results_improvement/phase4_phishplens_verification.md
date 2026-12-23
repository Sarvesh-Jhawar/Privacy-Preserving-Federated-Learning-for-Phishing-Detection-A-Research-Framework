# PhishPLENS Verification for the Primary Phishing Experiment

**Decision: CONDITIONALLY SUITABLE — NOT READY AND NOT SUFFICIENT AS THE
PROJECT'S SOLE PRIMARY BENCHMARK ON THE EVIDENCE CURRENTLY PUBLISHED.**

PhishPLENS is a promising small, multilingual university email collection, and
the Zenodo record states that it contains phishing, spam, and legitimate
messages with sanitized `.eml` files. However, the available record and
processing repository do not document who assigned the class labels, any
human annotation/adjudication procedure, the channel-by-class matrix, or
per-message source/campaign/duplicate identifiers. Thus the key requirements
for scientifically defensible source-disjoint evaluation cannot presently be
verified. Do not treat the released labels as independently human-verified
ground truth until authors provide evidence.

This assessment did **not** download the ZIP or modify local datasets,
manifests, labels, or experiment results. Statements about message-level
field availability are limited to the Zenodo description and published
processing code; actual per-file contents and coverage percentages were not
inspected.

## Evidence reviewed

1. The [Zenodo v1.0 record](https://zenodo.org/records/23579138), its
   [record export](https://zenodo.org/records/23579138/export/json), and
   [DataCite metadata](https://api.datacite.org/dois/10.5281/zenodo.23579138).
2. The [PhishPLENS processing repository README](https://github.com/alerzaca/phishplens-code/blob/main/README.md),
   [repository file tree](https://api.github.com/repos/alerzaca/phishplens-code/git/trees/main?recursive=1),
   [email processor](https://github.com/alerzaca/phishplens-code/blob/main/anonimization/email_processor.py),
   [processing pipeline](https://github.com/alerzaca/phishplens-code/blob/main/anonimization/email_processing_pipeline.py),
   [recipient anonymizer](https://github.com/alerzaca/phishplens-code/blob/main/anonimization/email_recipient_anonymizer.py),
   and [URL review/export utility](https://github.com/alerzaca/phishplens-code/blob/main/anonimization/export_url_review.py).
3. A search of [OpenAlex for “PhishPLENS”](https://api.openalex.org/works?search=PhishPLENS&per-page=10),
   the [OpenAlex author works for the first listed creator](https://api.openalex.org/works?filter=author.id%3AA5160236235&per-page=50),
   and an [exact-title Crossref query](https://api.crossref.org/works?query.title=PhishPLENS&rows=10).
4. The project’s existing
   [Phase 3 readiness report](./phase3_phishing_readiness_report.md) and
   [dataset acquisition report](./dataset_acquisition_report.md).

## Paper and methodology traceability

### Verified

- Zenodo identifies the resource as a **dataset**, title
  “PhishPLENS - Polish-English university phishing email dataset with
  explainability annotations,” version 1.0, published 22 October 2026.
- The four listed creators are Aleksandra Rząca, Wojciech Matuszyński,
  Łukasz Faber, and Kamil Faber; Zenodo assigns each the role “Data
  collector.”
- DataCite identifies DOI `10.5281/zenodo.23579138` as `IsVersionOf`
  `10.5281/zenodo.23579137`. The relation is to an earlier dataset version,
  not to a research article.
- The current GitHub repository contains a README and five anonymization /
  email-processing scripts. Its README says these scripts implement the
  paper’s preprocessing and pseudonymization section, but the repository
  contains no paper, label-assignment code, annotation interface, adjudication
  code, or split-generation code.
- The Zenodo abstract says each message has a three-class label and seven
  structured explanation attributes, and mentions zero-shot LLM baselines.
  The abstract is not a label protocol or a report of annotator agreement.

### Could not verify

No separate paper link, DOI, preprint, or full-text paper was found in the
Zenodo record metadata, the DataCite related-identifier field, or the
associated code repository. The OpenAlex search results inspected resolve to
the Zenodo dataset record; the exact-title Crossref query returned no work.
This does not prove that no paper exists, but no paper could be reliably
identified and inspected from the supplied record/repository and these
catalog searches. Consequently, no paper section or methodology statement
can be cited for the points below.

**Implication:** the published dataset description is insufficient to
establish how class labels or the explanation attributes were created. Ask
the authors for the paper/preprint and annotation protocol before using the
labels as confirmed ground truth.

## Findings by question

### 1. Who assigned the phishing, spam, and legitimate labels?

**Verified:** The Zenodo record reports 386 phishing, 142 spam, and 259
legitimate messages. The record says each item has a three-class label and
seven explanation attributes. Its creators are listed as data collectors.
The repository is for preprocessing and pseudonymization, not label
assignment.

**Unknown:** No reviewed source identifies the person(s) who labeled
messages, whether labels were inherited from incident reports or assigned
from message content, whether one or multiple reviewers were used, the
phishing/spam decision criteria, whether any expert independently verified
labels, how disagreements were adjudicated, or whether inter-rater agreement
was measured. “Incident report” in the collection description does not by
itself prove a particular email’s phishing label or its adjudication.

The 111-message channel is described as “authored legitimate emails,” which
supports the record’s characterization of those messages as legitimate. It
does not establish the provenance or review procedure for the other 676
labels.

**Conclusion:** Phishing and spam labels cannot currently be described as
human-verified or expert-adjudicated. Keep spam separate from phishing; do
not assume it was relabeled or adjudicated correctly without an author
protocol.

### 2. Are channel-by-class counts available?

The Zenodo record publishes only overall counts and channel totals:

| Collection channel as described by Zenodo | Total | Class counts by channel |
|:---|---:|:---|
| Institutional messages and incident reports, 2022–2026 | 495 | **Not reported** |
| Private student mailbox messages | 181 | **Not reported** |
| Authored legitimate messages delivered through real infrastructure | 111 | Described as legitimate; per-class annotation table not supplied |
| **Total** | **787** | 386 phishing, 142 spam, 259 legitimate overall |

The record also says Polish and English account for 98% of the corpus but
does not give channel × class × language counts. Per-channel class and
language distributions cannot be inferred from aggregate totals.

### 3. Are stable source, campaign, and variant identifiers available?

**Not established by the public metadata or processing code reviewed.**
Zenodo exposes one downloadable ZIP (`PhishPLENS.zip`); its metadata does not
publish a per-message manifest or a channel/class/family mapping. The
repository’s scripts process `.eml` files and retain filenames during
processing, but do not generate or document source-family, collection-channel,
campaign, duplicate-group, or variant identifiers.

Filenames, if present in the archive, may be stable sample names, but without
the archive or an author-provided manifest they cannot be verified as
persistent identifiers or interpreted as source/campaign groups. The
three aggregate collection channels are not enough to establish independent
message-level families. No published duplicate or near-duplicate analysis was
found in the reviewed record/repository.

### 4. What fields are present in the downloadable emails?

The record provides a single 13.1 MB ZIP and describes “sanitized `.eml`
files,” selected headers, HTML structure, and attachment metadata. The
repository code supports the following transformations:

| Field/modality | Evidence in record/code | Limits and unresolved coverage |
|:---|:---|:---|
| Email format | Zenodo explicitly describes sanitized `.eml` files. | Actual message samples were not opened; exact per-record MIME completeness is unknown. |
| Sender and headers | `email_processor.py` whitelists headers including `From`, `To`, `Subject`, `Date`, `Reply-To`, `Cc`, `Bcc`, `Return-Path`, `Delivered-To`, `Content-Type`, `Content-Disposition`, authentication/SPF, DKIM/ARC, and selected list/spam headers. The recipient anonymizer handles identities in recipient headers. | The whitelist is a processing capability, not evidence that every header exists in every file. Exact final header-presence counts and how every sender identifier is treated are not published in the reviewed materials. |
| Subject | Explicitly retained by the header whitelist. | Per-class/channel completeness is unknown. |
| Body/text | The processor decodes text MIME parts and reconstructs message bodies. | Per-record language, body availability, and processing failures are unknown without the archive/manifest. |
| HTML | Zenodo says HTML structure is preserved; the processor handles textual MIME and HTML content. | No class/channel coverage counts are provided; structure preservation does not prove that all original HTML content survives unchanged. |
| URLs | The record says malicious URLs are removed. The repository README says URL sanitization was manual; `export_url_review.py` only exports URLs for review. In `email_processor.py`, `_truncate_urls` is a no-op and does not itself sanitize links. | Final per-message URL presence, defanging/removal rules, URL-to-label availability, and whether non-malicious URLs remain are unknown. Do not assume complete URL fidelity. |
| Attachments | Zenodo states attachment metadata is preserved and malicious attachments removed. The processor replaces attachment payloads with `[ATTACHMENT CONTENT REMOVED]`; it whitelists MIME content type/disposition headers. | No payloads should be expected. Exact metadata fields, counts, and whether every attachment is represented are not reported. |
| IP/PII | Code replaces IP addresses with placeholder addresses and pseudonymizes selected names/addresses; the record claims PII removal. | The anonymization is not a proof of zero residual personal data. No independent privacy audit or field-level completeness report was found. |

Because the archive was not downloaded, these are declared/schema-supported
fields—not verified availability percentages in the final 787 messages.

### 5. License, consent, and research-use restrictions

- **Verified license:** Zenodo and DataCite state **Creative Commons
  Attribution 4.0 International (CC BY 4.0)**. The record is public and the
  ZIP is listed as publicly downloadable. Reuse/redistribution under the
  dataset license requires appropriate attribution.
- **Not established:** The record/repository reviewed do not describe
  participant consent, institutional ethics/IRB approval, the legal basis
  for using private student mailbox messages, privacy notice/withdrawal
  rights, or any separate research-only restriction.
- A CC BY 4.0 record-level license does not by itself establish that the
  dataset creators had authority to grant rights in every underlying email,
  nor does it answer data-protection/consent obligations for third-party
  message content. This is especially important because the collection
  includes private mailbox messages and incident reports.

**Requirement:** obtain written author/institution confirmation of the
consent/ethics and privacy basis, permitted academic uses, redistribution
limits, and whether any personal-data review or takedown process applies.
This is a research-readiness assessment, not legal advice.

### 6. Can it support source-disjoint train, validation, and test splits?

**Not demonstrated with published evidence.**

1. The total is only 787 records across three broad channels, with 142 spam
   records that must remain distinct from phishing.
2. The 111 “authored legitimate” emails are a legitimate-only channel as
   described. The class breakdown for the other two channels is not
   published. Therefore it is not possible to verify that three independent
   channel groups each contain adequate phishing and legitimate examples.
3. The dataset comes from one university setting. The record does not show
   that the three collection channels are independent source families.
4. There is no public per-message channel/source-family/campaign/variant
   manifest to assign groups or keep duplicates and related messages
   together. A random message split would not establish source independence.
5. Even if class-by-channel counts prove two channels contain both classes,
   that alone would not demonstrate three source-independent partitions.
   Authors must identify genuinely independent source/campaign families and
   show both labels in each partition after group-wise allocation.

The dataset might serve as **one external institutional-source evaluation**
after label provenance and test composition are clarified, but it cannot be
counted as three independent clients merely because it has three collection
channels. It is also too small, on current evidence, to establish a
multi-source federated benchmark by itself.

### 7. Additional information required from the authors

Before any primary-model use, request:

1. The full paper/preprint, DOI or stable URL, and the precise sections
   describing collection, inclusion/exclusion, labeling, explanation
   annotation, and baseline evaluation.
2. For each of phishing, spam, and legitimate: the label definition, who
   assigned it, evidence source, human/expert qualifications, number of
   annotators, any independent verification, disagreement/adjudication
   process, and inter-rater agreement. Clarify whether “phishing” labels
   derive from incident reports, human review, technical evidence, or another
   mechanism.
3. A de-identified **collection-channel × class** count table and
   channel × class × language counts, including missing/uncertain labels and
   how the 111 authored legitimate messages were treated.
4. A stable per-message manifest linking each sample identifier to its
   collection channel, independent source family, campaign/incident group,
   and duplicate/variant group. Explain whether family labels correspond to
   genuinely independent origins and what identifiers remain stable across
   versions.
5. A field-presence summary by class/channel for sender, recipient, subject,
   date, text body, HTML, URLs, and attachment metadata; include parser
   failures, sanitization transformations, and fields intentionally removed.
   Clarify exact URL sanitization and attachment metadata retained.
6. Written confirmation of consent/notice or another legal basis for the
   private mailbox and incident-report messages, ethics/IRB review (if
   applicable), academic and redistribution permissions, third-party rights,
   and any additional use restrictions/takedown process.
7. Any source overlap or duplicate/campaign analysis already performed, plus
   permission to create derived split manifests and report aggregate metrics.

## Final decision

### **Conditionally suitable**

PhishPLENS is a **conditional candidate** for a small, multilingual,
multimodal phishing study because the public record reports all three task
classes, a university collection, sanitized `.eml`, selected headers, HTML,
and attachment metadata under CC BY 4.0.

It is **not ready for primary use now**. Label authorship/adjudication,
channel × class counts, message-level independent source/campaign/variant
IDs, final field coverage, and consent/privacy permissions remain
unverified. The current evidence does not establish a source-disjoint split
with both classes in train, validation, and test. As a single university
dataset, it also cannot by itself substantiate the project’s three-client,
independent-source-held-out claim.

If authors cannot provide a documented independent human label protocol and
group/source manifest—or if source groups are class-confounded—treat
PhishPLENS as **unsuitable for primary ground-truth evaluation**. If they
provide those facts and the channel/family counts support group-wise splits,
it may be used as one component or a scoped institutional benchmark; a
broader primary claim still requires additional independent class-crossed
source families.

## Relationship to the project’s prior assessment

The project’s [Phase 3 readiness report](./phase3_phishing_readiness_report.md)
and [dataset acquisition report](./dataset_acquisition_report.md) already
classified PhishPLENS as conditional, based on the record’s overall counts,
CC BY 4.0, and `.eml` description. This verification confirms those facts
but does **not** resolve the open label, channel, source-ID, or consent
questions. No reported class counts or field coverage have been inferred
beyond the published metadata and repository code.
