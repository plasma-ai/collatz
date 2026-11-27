---
name: theory/g0_cycles/L2909_finite_adic_profile_obstruction/evidence
desc: "Exact finite codes, their covariance, CRT lifts to literal ordinary returns, and the named signed and multiplier controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:18:29Z
---

# theory/g0_cycles/L2909_finite_adic_profile_obstruction/evidence

[[theory/g0_cycles/L2909_finite_adic_profile_obstruction/_index|..]]

[[theory/g0_cycles/L2909_finite_adic_profile_obstruction/evidence/main.py|main.py]]: ...

***

The standard-library checker in `main.py` derives finite binary future
and ternary past codes using exact rational rotation points. For
binary/ternary precisions (7,2), (9,4), (11,5), and prime-to-six
moduli 5,7,1 respectively, it constructs 52 CRT-selected ordinary
returns at four exact normalized positions. It checks every physical
valuation, intermediate interval, hole condition, source and target
residue, and membership in the same open coding cells as the limiting
points. Both P and Q branches occur.

It also checks the positive 3x-1 cycles through 5 and 17, the 5x+1
cycles through 13 and 17, the trivial 3x+1 cycle, and the dyadic
conjugacy on those actual finite cycles. These are controls on the
representation; the theorem asserts no cycle exclusion.

All inputs are in the checker and all assertions remain active under
Python optimization. The finite checks support the coding and lifting
interfaces only. Density, measure preservation, local constancy and
the all-modulus conclusion are established in the proof, not by a
finite census.
