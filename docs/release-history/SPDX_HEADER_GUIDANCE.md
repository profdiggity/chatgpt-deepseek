<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# SPDX/REUSE conventions

This project uses the same REUSE/SPDX strategy as the PrivacySafe payments
source tree, but is a mixed-license research repository.

**Original Ivy Cyber source/code/data/docs:** `AGPL-3.0-or-later`.

**Original Ivy Cyber published reports in `reports/`:** `CC0-1.0`.

**Original third-party text/policies/scanner outputs:** preserve third-party
rights; no license granted by the project.

**Ivy Cyber logos and trademark artwork:** `LicenseRef-IvyCyber-Trademark`.

Typical original source files begin with two lines:

```python
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
```

Or, for Markdown/HTML:

```html
<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
```

In original research reports, the identifier is `CC0-1.0` instead.
Do not edit historical third-party evidence or inject SPDX lines into CSV,
JSON, XML originals, PDFs, screenshots or vendor terms just to add a header.
REUSE.toml carries the file-level metadata for those formats.
