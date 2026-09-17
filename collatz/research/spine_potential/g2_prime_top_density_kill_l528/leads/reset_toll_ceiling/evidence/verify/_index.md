---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/verify
desc: |
  Preserved structurally disjoint verifier leg from the independent
  refutation cycle this lead survived (refutation-failed verdict):
  autonomous anchor hops generated backwards, the inclusive max-plus
  recursion over bounded integer boxes, block-level anchor chains,
  and suffix-score dynamic programming -- exact integers and
  Fractions throughout, no shortcut-T orbit enumeration.
tags: []
sources: []
created: 2026-07-30T13:35:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/verify

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/verify/HARNESS_NOTES|HARNESS_NOTES]]: How to run the structurally disjoint verification harness
(verify_reset_toll.py) — backward-generated honest hops, the autonomous
anchor recurrence, exhaustive max-plus recursion, suffix-score
dynamic programming — and the catalog of inputs that make each
leg fail, from the exclusive reset/carry counterexample to the
seed-4 tiling boundary.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/verify/verify_reset_toll.py|verify_reset_toll.py]]: ...

***

The keeper harness of the independent verification cycle this lead
survived, preserved with its printed batch label named for the subject
(`verify_reset_toll.py`, notes in
`HARNESS_NOTES.md`). Run from the repository root:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/verify/verify_reset_toll.py
```

Exit 0 with the printed PASS line is the record; a failed assertion
prints the exact refuting input.
