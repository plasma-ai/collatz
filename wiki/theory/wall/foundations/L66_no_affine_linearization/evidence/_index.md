---
name: theory/wall/foundations/L66_no_affine_linearization/evidence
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
updated: 2026-12-04T02:12:50Z
---

# theory/wall/foundations/L66_no_affine_linearization/evidence

[[theory/wall/foundations/L66_no_affine_linearization/_index|..]]

[[theory/wall/foundations/L66_no_affine_linearization/evidence/main.py|main.py]]: ...

***

Check protocol, from the repository root:
`uv run --no-sync python wiki/theory/wall/foundations/L66_no_affine_linearization/evidence/main.py --quick` runs the subgroup fill to
k = 12, the one-cylinder words of length 8 over Z/2^12, and the
proxy chain to k = 14 (~0.1 s); default = full runs k = 16, length
10 over Z/2^16, and the chain to k = 20 (~0.2 s). Both modes cover
the orbit-algebra, slaving, past-formula, solenoid, and certificate
legs identically; 25 checks, exit 0 = green.
