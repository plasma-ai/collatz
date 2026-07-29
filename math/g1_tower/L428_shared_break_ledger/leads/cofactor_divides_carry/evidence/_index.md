---
name: g1_tower/L428_shared_break_ledger/leads/cofactor_divides_carry/evidence
desc: |
  Exact-integer check of the cofactor law on 77,245 anchor hops:
  the identity s·(b·2^{d'+g} − a·3^d) = 2^g − 1, s = gcd(m, m'), the
  divisibility s | 2^g − 1 (attained at s = 31 = 2^5 − 1), the
  trivial-cycle arithmetic core, and two mutation controls that fire.
tags: []
sources: []
created: 2026-07-29T14:30:41Z
updated: 2026-07-29T14:30:41Z
---

# g1_tower/L428_shared_break_ledger/leads/cofactor_divides_carry/evidence

[[g1_tower/L428_shared_break_ledger/leads/cofactor_divides_carry/_index|..]]

[[g1_tower/L428_shared_break_ledger/leads/cofactor_divides_carry/evidence/main.py|main.py]]: ...

***

***

`main.py` recomputes anchors, depths, gaps, and mantissas from raw orbits
over the seeds [1, 4000), checks the substituted THEOREM U identity, that
the cofactor is the gcd, the divisibility `gcd(m, m') | 2^g − 1` with
`2^g > s`, the arithmetic core `v_2(3^d + 1) ∈ {1, 2}` for all `d < 400`
with the complete solution set of `2^k = 3^d + 1`, and two mutation
controls (reversed carry sign; `s | 2^g + 1`) that must fail. Standard
library only, exact integers, deterministic, seconds. Exit 0 = green.
