---
name: theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction
desc: "A rate-one accumulator cannot supply strictness when its remainder's even matrix and binary average contract."
tags: []
sources: []
id: L5368
statement: |
  Let d>=2 and F,T,A,B,C be nonnegative real d by d matrices, a>0 a
  column, and r>=0 a nonzero row. Assume every binary row has positive
  sum, AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC, CT>=TC,
  Aa>=Ta, Ba>=F^2a, Ca>=TFa, e=rF-r>=0 and o=rT-rC>=0, entrywise.
  Suppose F=((1,p0),(0,U0)) and T=((1,p1),(0,U1)), with spectral
  radii rho(U0)<1 and rho(U0+U1)<2. Then p0=p1=0 and e=o=0.
  In particular, no such system supplies either globally strict dynamic
  parity. This includes every jointly contracting remainder, but allows
  U1 itself to have spectral radius greater than one. If rho(U0)<1 is
  replaced by the assumption r1>0, while rho(U0+U1)<2 is retained,
  the conclusion p0=p1=0 still holds, without asserting e=o=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:19:42Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction/_proof|_proof]]: An integrable boundary limit and observable Perron conservation force exact semantics and exclude a subcritical remainder.

***

The [proof](_proof.md) excludes a block whose even matrix and binary
average contract, below a scalar accumulator with general nonnegative
output. In particular it excludes every jointly contracting block. The block
need not be triangular, irreducible, invertible, or entrywise positive.
The result allows vanishing strict margins and genuinely weak carries
in its hypotheses.

An integrable scalar boundary limit and an observable left Perron row force every
carry and boundary comparison to be exact on the coordinates the
accumulator can reach. The resulting integer sequences are regular in
both bases 2 and 3.
[[../library/adamczewski_bell_2017_mahler_functions/theorem_1_3|Adamczewski--Bell's simultaneous Mahler theorem supplies rationality]];
the proof derives why a bounded nonnegative rational regular sequence
whose dyadic averages tend to zero must eventually vanish. Positive states then rule
out any coupling from the accumulator.

This closes one supplier in the
[[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|reducible-coupling construction]].
It does not exclude a signed shrinking binary function without ternary
completion, and does not resolve the integer cycle problem.

## Standing and verification

Author-recorded, tier 0. The analytic proof is the warrant; it has no
computational premise. Its simultaneous-base input is the published
2017 theorem over a characteristic-zero field, specialized to the
same generating series in bases 2 and 3. Theorem 1.3 and Definition 1.1
were checked against printed pages 1306 and 1303 of the held edition.
The source proof is invoked, not reconstructed. No independent review
or Lean verification is asserted.

## Roadmap

The stated class is closed at author standing. Driven components whose
even matrix or binary average fails the spectral bound, and other interpretation domains,
remain outside its hypotheses.
