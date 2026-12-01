<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Evidence ladder: what a finding actually proves

| Evidence type | Supports | Does not by itself support |
| --- | --- | --- |
| Manifest permission | App requested an Android capability | User granted it or app used it |
| Exported component | Registered entry point is externally addressable under stated conditions | Exploitability or a successful attack |
| SDK class or native library | Software is packaged in the binary | SDK initialized, collected, or transmitted data |
| Embedded URL or hostname | Candidate endpoint/string is present | A measured request, data transfer or country-byte proportion |
| Policy or terms | Provider's stated processing rules for that edition | Independent proof of implementation |
| Independent scanner signature | Recognized matching code fingerprint | A specific server contact or payload |
| Dated network capture | Recorded connection or transaction under capture conditions | Universal, continuous behavior across all versions |
| Regulator finding | Agency's finding for examined entities, processing and time | Generalized conclusions about all later releases |

Source claims must be versioned by app, version code, collection period and
source date. Transport and end-to-end behavioral findings require separate tests.
