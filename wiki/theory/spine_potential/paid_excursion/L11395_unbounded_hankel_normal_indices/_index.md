---
name: theory/spine_potential/paid_excursion/L11395_unbounded_hankel_normal_indices
title: "L11395: Unbounded binary Hankel normal indices"
desc: "Aperiodicity supplies unbounded nonsingular leading Hankel matrices and delayed normalization, without a height estimate."
tags: []
sources: []
id: L11395
statement: |
  Let e be a binary sequence that is not eventually periodic, and set
  a_j=e_(j+1). The leading Hankel determinants
  D_h=det(a_(i+j))_(0<=i,j<h) are nonzero at unbounded positive h.
  Consequently, for F(z)=sum_(j>=0)e_j z^j there are unbounded n>=2
  and integer polynomials P,Q with deg P,deg Q<=3n,
  Q=C+z^n R for an integer C>0, and QF-P=0 modulo z^(4n).
  No bound on C or the coefficient heights is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:45:49Z
---

# L11395: Unbounded binary Hankel normal indices

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11395_unbounded_hankel_normal_indices/_proof|_proof]]: Aperiodicity supplies unbounded nonsingular leading Hankel matrices and delayed normalization, without a height estimate.

***

This is an author-recorded theorem, tier 0. The [proof](_proof.md)
closes normalization on an unbounded subsequence, not the quantitative
height condition in [[theory/spine_potential/paid_excursion/L11389_native_delayed_polynomial_lifting/_index|the delayed lifting assertion]].

For native use, [[theory/spine_potential/paid_excursion/L11388_aperiodic_binary_window_lattice/_index|the positive-source aperiodicity theorem]] supplies the separate hypothesis.
The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/hankel_price|weighted-bank construction]] keeps the remaining cost explicit.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact local evidence]] checks the determinant jump identity on 3534 prescribed
finite cases. The infinite assertion is established by the written author
argument; no independent review is claimed.

## Roadmap

The stated qualitative result has no open proof obligation at author
standing. The clearing-denominator and coefficient estimates remain open
in the quantitative lifting problem.
