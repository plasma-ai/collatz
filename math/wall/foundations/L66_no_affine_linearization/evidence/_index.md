---
name: wall/foundations/L66_no_affine_linearization/evidence
desc: |
  Machine evidence for L66: the cylinder collapse and closure of
  the 3-semigroup, the forced-solution system and commutation
  defect, the no-extension witnesses, orbit algebra, slaving
  congruence and past formula (all-odd past and the -7 cycle), the
  solenoid coboundary identity in Z[1/6], the one-cylinder
  realizing sets, and the window/Chernoff certificate chain.
  Exact arithmetic; quick ~0.1 s, full ~0.2 s; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T21:35:15Z
updated: 2026-07-23T21:35:15Z
---

# wall/foundations/L66_no_affine_linearization/evidence

[[wall/foundations/L66_no_affine_linearization/_index|..]]

[[wall/foundations/L66_no_affine_linearization/evidence/main.py|main.py]]: Exact
integer/Fraction verifier of all five clauses (25 checks): the cylinder
collapse with ord(3 mod 2^k) = 2^(k-2) and the closure of the 3-semigroup,
the branch-matching system forcing no unit solution plus the commutation
defect and golden word-count recursion, the no-3-adic-extension witnesses
with the orbit algebra, slaving congruence, and past formula (all-odd past
and every phase of the -7 cycle), the solenoid coboundary identity in
Z[1/6], and the one-cylinder realizing sets with the window and Chernoff
certificate chain down to the summable proxy-measure bound.

***

Check protocol: `python3 main.py --quick` runs the subgroup fill to
k = 12, the one-cylinder words of length 8 over Z/2^12, and the
proxy chain to k = 14 (~0.1 s); default = full runs k = 16, length
10 over Z/2^16, and the chain to k = 20 (~0.2 s). Both modes cover
the orbit-algebra, slaving, past-formula, solenoid, and certificate
legs identically; 25 checks, exit 0 = green.
