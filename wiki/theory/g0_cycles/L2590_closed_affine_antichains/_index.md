---
name: theory/g0_cycles/L2590_closed_affine_antichains
desc: 'L2590: primitive coprime closed rational unit sources have exponentially large affine antichains in one short residue interval.'
tags: []
sources: []
id: L2590
statement: >-
  For R>=4, the word consisting of one exponent 1 followed by R
  exponents 2 defines a primitive positive rational cycle of
  2^e_i y_(i+1)=3y_i+1, with all values greater than one and
  gcd(K,E)=1. Anchor at x=y_1. For 1<=m<=R-2, the affine
  points (A_T,B_T) of the m-element subsets T of phases 2,...,R,
  where sum_(i in T)y_i=A_T x+B_T, are binomial(R-1,m) distinct
  points on B_T=m-A_T, hence an antichain for coordinatewise
  order. All their values have residue m modulo 24 in the rational
  localization with denominators prime to six and occupy an interval
  of length less than 6. Every difference between two distinct points has
  unique zero root x=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:56:00Z
updated: 2026-10-27T15:08:19Z
---

# theory/g0_cycles/L2590_closed_affine_antichains

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2590_closed_affine_antichains/_proof|_proof]]: A constant exponent-two block gives distinct subset slopes on a negative affine line, with a short common residue interval.

***

The [proof](_proof.md) gives an exponential class width inside actual
closed rational sources. It rules out a subexponential upper bound under
only these hypotheses. It does not rule out changing the class or using
the admissible domain x>1: the common zero root 1 is already excluded by
that domain.

**Verification record.** Complete author-recorded proof, tier 0; no
independent review or formalization. From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`.
It reconstructs R=24, checks both incidence residues and the exact
width, and checks the explicit domain repair y_2-y_3.

## Roadmap

The class-width obstruction and its domain repair are proved. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/root_continuation|root
continuation argument]] requires information beyond the size of one class.
