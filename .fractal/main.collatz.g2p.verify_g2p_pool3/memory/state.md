---
name: state
desc: |
  Current verification frontier for the frozen four-lot docket.
tags: []
sources: []
created: 2026-07-30T12:28:21Z
updated: 2026-07-30T12:28:21Z
---

# state

L571 is filed in `REPORT.md` with three runnable exact-arithmetic harness
legs under `harness/lot1_l571/`.

The open docket remains, in dependency order:

1. L584, including Lemma P, Lemma D+, Theorem C, Theorem U, and U-prime.
2. L581 whole, with its corollary dependency evaluated against L584's
   preceding result.
3. The `rung_transfer_break` lead, per asserted result and against all three
   frozen evidence legs.

The branch remains pinned at
`bfee10d38d829b5326df0e757213070aea9bde8d`; the parent may advance, but the
merge-base must remain that pin and no merge is permitted.
