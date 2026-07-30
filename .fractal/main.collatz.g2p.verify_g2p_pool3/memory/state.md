---
name: state
desc: |
  Current verification frontier for the frozen four-lot docket.
tags: []
sources: []
created: 2026-07-30T12:28:21Z
updated: 2026-07-30T13:19:29Z
---

# state

L571 and L584 are filed in `REPORT.md`. L571 has three runnable
exact-arithmetic harness legs under `harness/lot1_l571/`; L584 has a frozen
baseline and three structurally disjoint legs under `harness/lot2_l584/`.

The open docket remains, in dependency order:

1. L581 whole, with its corollary dependency evaluated against L584's
   preceding result.
2. The `rung_transfer_break` lead, per asserted result and against all three
   frozen evidence legs.

The branch remains pinned at
`bfee10d38d829b5326df0e757213070aea9bde8d`; the parent may advance, but the
merge-base must remain that pin and no merge is permitted.
