---
name: research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/evidence
desc: |
  Exact-integer check of the cofactor law on 77,245 anchor hops:
  the identity s·(b·2^{d'+g} − a·3^d) = 2^g − 1, s = gcd(m, m'), the
  divisibility s | 2^g − 1 (attained at s = 31 = 2^5 − 1), the
  trivial-cycle arithmetic core, and two mutation controls that fire.
tags: []
sources: []
created: 2026-07-29T14:30:41Z
updated: 2026-09-17T09:33:17Z
---

# research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/evidence

[[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/evidence/main.py|main.py]]: ...

[[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/evidence/saturation_family.py|saturation_family.py]]: ...

[[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/evidence/saturation_proof|saturation_proof]]: Euclidean proof that the family (d,g,d') = (1,2,2),
m = 3(5+32t), m' = 3(1+6t) attains gcd(m, m') = 2^g - 1 = 3 for
every t: the cofactor law is exactly saturated at every height.

[[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/evidence/window_census_probe.py|window_census_probe.py]]: ...

***

***

`main.py` recomputes anchors, depths, gaps, and mantissas from raw orbits
over the seeds [1, 4000), checks the substituted THEOREM U identity, that
the cofactor is the gcd, the divisibility `gcd(m, m') | 2^g − 1` with
`2^g > s`, the arithmetic core `v_2(3^d + 1) ∈ {1, 2}` for all `d < 400`
with the complete solution set of `2^k = 3^d + 1`, and two mutation
controls (reversed carry sign; `s | 2^g + 1`) that must fail. Standard
library/_index.md only, exact integers, deterministic, seconds. Exit 0 = green.

`saturation_family.py` takes its bounds and output path on the command
line; the recorded run was

    python3 saturation_family.py --t-max 100000 --pd-t-max 20000 \
      --hop-cap 10000 --output <scratch>/saturation_results.json

(100,001 family members checked; in the 20,001-orbit pd scan under a
10,000-hop cap no orbit hits the cap and 18,650 pairs are consecutive pd
anchors with clearance `Q = 2`). No result file is retained; the run
prints `PASS` and exits 0.
