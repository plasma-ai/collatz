---
name: g2_divergence/c1/L163_affine_filtration_growth/evidence
desc: |
  Machine evidence for L163: both adjacent-x witness pairs verified
  end-to-end from raw integers (every sigma_1 bit, full D2 with an
  all-coordinates exactness scan, decider in child and parent form,
  exact-equality anatomy), plus a sweep corroboration of the
  one-generation exactness the reduction consumes. Exact integers
  only.
tags: []
sources: []
created: 2026-07-23T21:04:26Z
updated: 2026-07-23T21:04:26Z
---

# g2_divergence/c1/L163_affine_filtration_growth/evidence

[[g2_divergence/c1/L163_affine_filtration_growth/_index|..]]

[[g2_divergence/c1/L163_affine_filtration_growth/evidence/main.py|main.py]]: Exact
integer verifier (no floats, well under 1 s): both u = 5 witness pairs
(K = 24 and K = 30) rebuilt end-to-end from raw integers -- every sigma_1
affine bit equal across the pair, the full D2 exactness scan finding exactly
one differing aligned coordinate, well-formedness of selector and pullback
bits, and the (v = 13, m' = 2) decider agreeing per node in child and parent
form while differing across the pair, with the exact-equality anatomy at both
scales. Default mode adds the x = 100003 sweep corroborating sigma_1's
one-generation exactness.

***

One script, exact integers only: main.py rebuilds both adjacent-x
witness pairs from raw integers (every sigma_1 bit, full D2 exactness
scan, decider in child and parent form) and corroborates the
one-generation exactness the reduction consumes by sweep. Both modes
check the full witness anatomy; the corroborating sweep runs in full
mode only.
