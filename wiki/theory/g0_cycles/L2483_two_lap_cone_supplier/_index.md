---
name: theory/g0_cycles/L2483_two_lap_cone_supplier
desc: >-
  L2483: open existential supplier of a strict subunit affine-cone
  comparison on two actual laps of every primitive positive unit
  rational cycle above one.
tags: []
sources: []
id: L2483
statement: >-
  Every primitive positive rational unit cycle 3y_i+1=2^e_i*y_(i+1)
  with K distinct values, integer e_i>=1, and all y_i>1 has, after
  choosing a minimum y_0 as initial value, some coefficients
  c_0,...,c_(2K-1) in {-1,0,1} such that x=sum_(j<2K)c_j*y_(j mod K)
  satisfies 0<x<1 and its actual two-lap affine prefix expression
  x=A*y_0+B has A>0 and B>=0. The coefficients A,B are obtained by
  composing the literal rows in occurrence order, not by independently
  choosing representations of the same rational values.
status: open
depends_on: []
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T09:00:21Z
---

# theory/g0_cycles/L2483_two_lap_cone_supplier

[[theory/g0_cycles/_index|..]]

***

This is a proposed supplier, not a proved consequence of the
[[theory/g0_cycles/L2480_selective_lap_cone/_index|conditional cone consumer]]
or the [[theory/g0_cycles/L2481_cyclic_cone_completion/_index|eventual
completion theorem]]. It would exclude every nontrivial positive integer
cycle: the displayed x is an integer combination of its very same integer
values. Thus it is at least as strong as the cycle target on the required
domain; no strictly weaker keystone status is claimed.

The [[research/g0_cycles/shared_integer_values/cyclic_transport/finite_tests|finite
tests]] check all primitive words up to rotation with exponents 1..4 and
K<=4, and exponents {1,2} with 5<=K<=8, restricted to 2^E>3^K.
Of 105 words, 28 have all values above one, and all 28 satisfy the
proposed conclusion. Explicit witnesses also cover the four-state,
ten-state, seventeen-state, 306-state and 15,601-state fixtures in
[[theory/g0_cycles/L2480_selective_lap_cone/certificates|the certificate page]].
Finite success provides no universal existence estimate.

**Standing.** Open, without a proof or independent review. The executable
[[research/g0_cycles/shared_integer_values/cyclic_transport/evidence/_index|finite
evidence]] is reproducible but cannot certify this statement.

## Roadmap

Prove a matching-dependent order or interval-transversal estimate for the
full two-lap subset-point set, or find a counterexample to this precise
existential claim. The exact-zero branch with small denominator remains
the main unresolved case. The [[theory/g0_cycles/L2482_universal_two_lap_placement/_index|refuted
universal placement variant]] does not settle this quantifier. The
[[research/g0_cycles/shared_integer_values/cyclic_transport/_index|whole-target
sketch]] explains the arithmetic implication and the required controls.
