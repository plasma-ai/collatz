---
name: wall/foundations/L66_no_affine_linearization/leads/sarithmetic_affine_home/evidence
desc: |
  Machine evidence for the S-arithmetic affine home lead: the
  product-formula height check over all words of length at most 8
  and both signs, the twin-identity of the height layer, the axis
  endpoint = periodic core identification with its sign law, and
  the twin cycle transport checks.
tags: []
sources: []
created: 2026-07-26T09:23:52Z
updated: 2026-07-26T09:40:56Z
---

# wall/foundations/L66_no_affine_linearization/leads/sarithmetic_affine_home/evidence

[[wall/foundations/L66_no_affine_linearization/leads/sarithmetic_affine_home/_index|..]]

[[wall/foundations/L66_no_affine_linearization/leads/sarithmetic_affine_home/evidence/main.py|main.py]]:
Exact rational checks of the five legs over all words with letters 1..3 up to
length 8, both signs: the three Busemann heights sum to zero (the horocyclic
condition is the product formula), the height layer is twin-identical while the
translation coordinate flips sign, the H^2 boundary fixed point equals L261's
periodic core rho/(2^E - 3^k) with its sign law and twin flip, and the four
known signed cycles' axis endpoints equal their cycle values with twin pairs
sharing the same exponent word.

***

main.py is deterministic, standard library, seconds; exit 0 =
every exact check passes. Prints its checks; writes no files.
