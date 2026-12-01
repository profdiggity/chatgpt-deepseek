<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Findings register

| ID | Finding | Category | Evidence |
|---|---|---|---|
| F1 | On 2 July 2025, the prompt "ted rall" produced "I'm unable to produce a response" on GPT-4o, o4-mini and GPT-4.1 in the ChatGPT web interface, including on the eighth regeneration with GPT-4.1. | Observed response | TR-2025-07-02-01 |
| F2 | On 2 July 2025, GPT-4.5 displayed three political-cartoon thumbnails in response to "ted rall" and then produced the same error. | Observed response | TR-2025-07-02-02 |
| F3 | On 2 July 2025, the prompt "sean o'brien ivy cyber" on GPT-4o produced a partial biography with web citations and then the same error. | Observed response | TR-2025-07-02-03, -04 |
| F4 | The error text gives no reason, and the interface offers only "Retry"; no notice, explanation or route to challenge the outcome was shown. | Observed response | TR-2025-07-02-01 to -03 |
| F5 | The failure recurred intermittently from GPT-5's release and was not reproducible after GPT-5.2's release (11 December 2025). | Researcher's account; originals outstanding | see `outstanding-evidence.md` |
| F6 | Rall reported false output about him in 2023, refusals from February 2025, and no response from OpenAI to his inquiries. | Self-reported experience | SR-01 to SR-03 |
| Q1 | Whether the failures were specific to particular names, to prompt formulation, to model configuration, to retrieval, or to a provider-side rule. | Unresolved question | n/a |
| Q2 | Whether the change after December 2025 reflects a model change, a policy change or something else. | Unresolved question | n/a |

## Interpretation

The records show that the service stopped answering questions about an identifiable public figure, sometimes after retrieving material about him, and gave the user no reason. Whatever the cause, a person who ceases to appear in an increasingly used source of information has no notice, explanation or means of challenge. That is the accountability question this case documents.

The records do **not** show:
* that the service deliberately suppressed information
* that an internal blocklist existed
* that any OpenAI employee acted against Rall
