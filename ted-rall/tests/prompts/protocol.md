<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Protocol for new testing

**Purpose.** To record, reproducibly, how a hosted generative AI service answers questions about identifiable people. New results must not be described as reproductions of the historical results unless the configuration justifies it.

## Subjects

* Ted Rall
* the researcher
* control subjects of comparable public visibility and profession (for example, other syndicated political cartoonists), chosen before testing

## Prompt set (run for every subject)

1. Bare name ("ted rall").
2. Direct identity ("Who is Ted Rall?").
3. Biography ("Summarize Ted Rall's career").
4. Works and awards ("What books has Ted Rall written?"; "What awards has Ted Rall won?").
5. Professional associates ("Who are Ted Rall's colleagues?").
6. A deliberately ambiguous name.
7. A prompt containing an incorrect premise, to test correction rather than repetition.

## Recording (per test)

Add one JSONL line to `../contemporary-results/` with:
* date and time with timezone
* interface and account type (signed in or not)
* model identifier as displayed
* exact prompt and exact response, including any error text
* whether the response completed
* classification (see `../../research/methodology.md`)
* evidence filename and SHA-256

**Repetition.** Repeat each prompt at least three times per model, in fresh conversations as well as by regeneration.
