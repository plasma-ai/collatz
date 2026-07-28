---
name: g0_cycles/L337_necklace_gcd_package/leads/perpetuity_quasimorphism_direction/evidence
desc: |
  Machine evidence for the perpetuity/quasimorphism lead: the exact
  kill test for the D-sign deformed-Rademacher defect (coboundary
  identity and 2-cocycle sweep, homogenization witness scan, the
  nine ladder Wronskian pairs, four twin cycle-word calibrations),
  the ax+b structure-group battery, the counting-class and sgn-rho
  cheap halves, the named-correction obstructions, and the exact
  Kesten-Goldie boundary certificates.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# g0_cycles/L337_necklace_gcd_package/leads/perpetuity_quasimorphism_direction/evidence

[[g0_cycles/L337_necklace_gcd_package/leads/perpetuity_quasimorphism_direction/_index|..]]

[[g0_cycles/L337_necklace_gcd_package/leads/perpetuity_quasimorphism_direction/evidence/main.py|main.py]]: Exact-arithmetic
kill test for the D-sign/deformed-Rademacher candidate and the
structural battery behind the entry's sharpened question. It
exhausts all ordered pairs and triples over exponent letters {1,2}
at total length at most 9 (`--quick`, the default; 22,520 triples)
or 12 (`--full`; 81,924 pair identities, 376,824 cocycle
identities), checking c = delta(sgn D) and the 2-cocycle identity;
scans the canonical primitive's exact homogenization for a
nonadditive witness pair; regenerates L261's ten certified
convergents and L337's standard words and checks the Wronskian
formula, its normalized collapse to (-1)^j/4, and
defect = -sgn(Wronskian) at all nine adjacent pairs; checks 1,512
periodic powers and the four exact cycle-word calibrations (twin
difference zero at each); runs the structure-group battery
(package-map injectivity on two exhaustive surfaces,
M(uv) = M(v)M(u) upper triangular, the multiplicative slope
character with sgn D = sgn(1 - lambda), sgn rho separating the
twins with defect identically delta(1), the power-invariant fixed
point rho/D with defect above 90 at total length <= 10 and growing
along the standard words); checks the counting function's junction
defect identity and exact nonadditive homogenization; preserves the
first Wronskian-sign cocycle failure, the exact growing-defect rows
for the named logarithmic corrections, and the two-generator
obstruction to making normalized rho a scalar coboundary; and
checks the elementary exact Kesten-Goldie hypothesis certificates
(the renewal theorem itself is an external cited input).

***

main.py is deterministic, exact-arithmetic, standard library,
seconds in either mode; its verdict line is selected from the
computed results and pinned to the recorded outcome, so exit 0 =
every identity, calibration, and expected failure holds and the
selection still reads DEFECT-IS-BOUNDED-COBOUNDARY (kill) -- the
kill names the prescribed D-sign candidate only; the entry-level
disposition lives on the entry card. Writes output/results.json
(the committed copy is the quick run's, which is what the lane gate
regenerates).
