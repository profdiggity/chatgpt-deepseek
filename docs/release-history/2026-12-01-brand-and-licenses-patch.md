<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Incremental patch - official Ivy Cyber logo and study licensing

**Apply to:** `Ivy_Cyber_ChatGPT_DeepSeek_WITH_AI_Toys_Chart_Free_README_2026-12-01.zip`.

This archive is an **overlay patch**, not a standalone repository. Extract the
original repository first, then extract the patch into the **same parent
directory**, allowing matching paths to be replaced. All paths in the patch
begin with `chatgpt-deepseek/` and correspond to the original repository tree.

The banner uses the exact original artwork from `assets/ivy-cyber-logo-white.svg`.
No model-generated replacement logo was used. The original supplied white and
dark SVGs and all existing report PDFs remain unchanged.

Updated license references: `REUSE.toml`, `LICENSING.md`, `NOTICE.md` and
`studies/ai-companion-toys/LICENSE.md`. The CC0 report designation applies
only to publisher-owned original expression; third-party materials keep their
source rights. Earlier valid licenses are not withdrawn.

Reverify after overlay:

```sh
cd chatgpt-deepseek
python3 tools/verify_repo.py
python3 tools/check_research_data.py
```

See `CHANGELOG.md` for history, `REUSE.toml` for paths, and `SHA256SUMS.txt`
for the post-overlay whole-repository file manifest.
