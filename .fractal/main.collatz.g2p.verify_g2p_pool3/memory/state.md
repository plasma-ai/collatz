---
name: state
desc: |
  Current verification frontier for the frozen four-lot docket.
tags: []
sources: []
created: 2026-07-30T12:28:21Z
updated: 2026-07-30T14:10:45Z
---

# state

All four frozen lots are filed in `REPORT.md`. L571 has three runnable
exact-arithmetic harness legs under `harness/lot1_l571/`; L584 has a frozen
baseline and three structurally disjoint legs under `harness/lot2_l584/`;
L581 likewise has a frozen baseline and three independent legs under
`harness/lot3_l581/`; the `rung_transfer_break` lead has a five-blob baseline
and two independent exact legs under `harness/lot4_rung_transfer_break/`.

The filed lot-level outcomes are: L571 refutation-failed; L584
refuted-as-stated; L581 refuted-as-stated; `rung_transfer_break`
refuted-as-stated. The remaining work is the attached report audit, gated
commit, and parent summary; no mathematical lot remains open.

The branch remains pinned at
`bfee10d38d829b5326df0e757213070aea9bde8d`; the parent may advance, but the
merge-base must remain that pin and no merge is permitted.
