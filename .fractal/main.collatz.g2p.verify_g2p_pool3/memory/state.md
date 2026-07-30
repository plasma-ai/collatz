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

L571, L584, and L581 are filed in `REPORT.md`. L571 has three runnable
exact-arithmetic harness legs under `harness/lot1_l571/`; L584 has a frozen
baseline and three structurally disjoint legs under `harness/lot2_l584/`;
L581 likewise has a frozen baseline and three independent legs under
`harness/lot3_l581/`.

The open docket is now:

1. The `rung_transfer_break` lead, per asserted result and against all three
   frozen evidence legs. It is deliberately untouched in execute iteration
   46.3 because that iteration's plan was fenced to L581.

The branch remains pinned at
`bfee10d38d829b5326df0e757213070aea9bde8d`; the parent may advance, but the
merge-base must remain that pin and no merge is permitted.
