<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Ted Rall and ChatGPT: unexplained response failures about a public figure

**Ivy Cyber** | Research lead: Sean O'Brien | Case study within *ChatGPT vs. DeepSeek: A Comparative Study of AI Privacy*

## Summary

Historical tests documented instances in which ChatGPT failed to answer questions identifying political cartoonist Ted Rall. The available evidence establishes the observed responses. It does not establish the provider's internal reasons for producing them.

* *Rall's reports.* In March 2023 Rall wrote that ChatGPT had generated false biographical claims about him. In February 2025 he reported that ChatGPT answered questions about him with "I'm unable to produce a response."
* *Ivy Cyber's recordings.* On 2 July 2025 Ivy Cyber recorded the same failure across five ChatGPT model selections. One of them displayed thumbnails of political cartoons before failing.
* *The researcher himself.* The same day, a question about the researcher, who is professionally associated with Rall, produced a partial answer that then failed.
* *Later testing.* Testing from August to December 2025 found the failure recurring intermittently after GPT-5's release, and not reproducible after GPT-5.2's release.

The case raises a question that applies to any centralized generative AI service. When the service gives no reason, a user cannot tell an ordinary model error from a safety restriction, a technical failure or deliberate suppression.

## What is here

| Path | Contents |
|---|---|
| `research/background.md` | Rall's published account and its status as self-reported experience |
| `research/chronology.md` | Dated chronology, with each entry's evidence category |
| `research/methodology.md` | How the historical tests were run and how evidence is classified |
| `research/findings.md` | Findings register, separating observation, self-report, provider statement and interpretation |
| `research/limitations.md` | What the evidence cannot show |
| `research/outstanding-evidence.md` | Evidence still to be added |
| `evidence/original/2025-07-02/` | The 2 July 2025 screen recording (58 seconds), frames extracted from it, and three screenshots |
| `evidence/metadata/test_records.jsonl` | One structured record per observation |
| `evidence/SHA256SUMS` | Checksums of the original evidence files |
| `tests/prompts/protocol.md` | A protocol for new, reproducible testing with control subjects |
| `sources/source-register.csv` | Published sources, with publication and access dates |
| `scripts/verify_checksums.py` | Verifies the evidence files against `SHA256SUMS` (GPL-3.0-or-later) |

## Evidence categories

| Category | Meaning |
|---|---|
| Observed response | An answer, refusal or error preserved in a recording, screenshot or log |
| Self-reported experience | A claim by Rall or another participant not independently reproduced |
| Provider statement | An explanation or policy published by OpenAI |
| Third-party reporting | Journalism or commentary about the incident |
| Research interpretation | A hypothesis about why the behavior occurred |
| Unresolved question | A possible explanation the evidence cannot test |

These categories are never merged. No explanation is treated as established merely because it is consistent with the output.

## Relationship to the ChatGPT and DeepSeek study

This case is independent of the Android static analysis in the rest of the repository. It concerns the behavior of the hosted ChatGPT service, not the Android application's code, and no finding here is evidence about DeepSeek.

## Privacy and rights

* The recordings show the researcher's own signed-in session; no credentials or unrelated personal information are visible.
* Conversation identifiers in the address bar are retained, because they do not grant access without the account.
* The cartoon thumbnails visible in the recordings are Ted Rall's work, shown as ChatGPT displayed them. They are reproduced only as part of the evidence record.
* Rall's articles are listed in `sources/source-register.csv` with their original addresses, not redistributed.
