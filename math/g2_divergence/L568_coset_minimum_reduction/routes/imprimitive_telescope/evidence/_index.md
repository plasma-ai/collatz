---
name: g2_divergence/L568_coset_minimum_reduction/routes/imprimitive_telescope/evidence
desc: |
  One self-contained exact probe: the full 47,532-value deep census
  at (130,82) with its two-root refutation and the block-mutation
  check of the fiber-product identity, plus the (110,66) root
  memberships; the exhaustive 1,023,613-value scan re-runs from
  util/.  main.py pins the recorded verdicts.
tags: []
sources: []
created: 2026-07-31T09:00:00Z
updated: 2026-07-31T09:00:00Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/imprimitive_telescope/evidence

[[g2_divergence/L568_coset_minimum_reduction/routes/imprimitive_telescope/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/imprimitive_telescope/evidence/main.py|main.py]]: Entry point: reproduces the (130,82) census (exactly two nonanchor
roots on the plus sign, twin empty), the fiber-product block
mutation (17 admitted without cross-block compatibility vs 8 with),
and the (110,66) recorded root memberships; exit 0 only if every
recorded figure reproduces.

***

`main.py` is self-contained, stdlib-only, exact integer arithmetic: the
membership machinery embeds product-checked factorizations of both
imprimitive conductors and every prime's p-1 table, recomputes each
local order by verified exponentiation, and decides diagonal-subgroup
membership by local membership plus generalized-CRT compatibility of
reduced local logs.  It exits 0 only if the (130,82) plus census is
exactly the 3^2-anchor chain with nonanchor roots {21903, 91171}, the
twin census is empty, the block mutation admits exactly 17 of 47,532
values (9 rejected by the compatibility leg), and the (110,66) members
{1, 180999, 294849} verify with control 3 rejected.

- `util/full_scan_110_66.py` -- the exhaustive 1,023,613-value census at
  (110,66) (regenerate-on-demand, minutes of exact arithmetic): asserts
  the plus census is exactly {1, 180999, 294849} with the twin census
  empty.  Outputs are never committed.
- `util/across_rung_genesis_probe.py` -- the across-rung membership
  battery (regenerate-on-demand, minutes): decides +-y*3^a in <2> at
  every pre-registered root-by-predecessor cell (463, 4571, 17787
  against three predecessors each; both signs; a below the
  predecessor's anchor exponent) by exact Pohlig-Hellman local dlogs
  over the certified factorizations (loaded from the strata-closure
  route's byte-copied certified membership engine), with planted-member,
  planted-non-member, seeded null-cohort, and anchored controls; the
  recorded verdict is 0 events in all 9 cells,
  REFUTES_AT_RECORDED_SCOPE under the pre-registered grammar.
  Outputs are never committed.
