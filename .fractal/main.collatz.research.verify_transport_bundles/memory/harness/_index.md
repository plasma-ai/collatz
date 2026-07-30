---
name: harness
desc: |
  Independent exact-arithmetic reproduction and attack legs for each
  frozen lot.
tags: []
sources: []
created: 2026-07-30T14:07:11Z
updated: 2026-07-30T14:33:44Z
---

# harness

[[_index|..]]

[[harness/README|README]]: Exact, structurally disjoint verification legs and negative controls for
LOSSLAW, BARRIER, and STEPCL.

[[harness/frozen_surface_audit.py|frozen_surface_audit.py]]: Literal,
mutation-tested audit of the three frozen statement and reproduction surfaces.

[[harness/lot_a/_index|lot_a/]]: Descending-recurrence and universal-box checks for the LOSSLAW
transport package.

[[harness/lot_b/_index|lot_b/]]: Forward-greedy, induced-map, and logical consistency checks for the
BARRIER portfolio.

[[harness/lot_c/_index|lot_c/]]: Target-directed Stern--Brocot certificates, BSGS quotient checks, and
Bezout-generated fan checks for the STEPCL package.

***

Each lot is implemented without imports from the frozen author evidence and
documents a mutation input that makes its checks fail.
