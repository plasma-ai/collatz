---
name: theory/spine_potential/paid_excursion/L11389_native_delayed_polynomial_lifting
title: "L11389: Native delayed polynomial lifting"
desc: "The open construction of integer approximants with paid height at unbounded horizons of one native positive source."
tags: []
sources: []
id: L11389
statement: |
  For each (p,q,r) in {(9,8,0),(2187,2048,0),(243,128,106)},
  suppose one fixed positive ordinary integer v_0 admits an infinite
  recurrence qv_(j+1)=pv_j+r+e_j with e_j in {0,1}.
  Put F(z)=sum_(j>=0)e_j z^j. There are unbounded positive integers
  n and integer polynomials P_n,Q_n with degrees at most 3n,
  Q_n=C_n+z^n R_n, C_n a positive integer, and
  Q_n F-P_n=0 modulo z^(4n), whose full coefficient heights H_n
  satisfy log(H_n/C_n)=o(n) and
  limsup log(H_n)/n < log(q^4/p^3) along those n.
  The same v_0 and tape are retained throughout; clearing rational
  denominators is included in C_n and H_n.
status: open
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:45:49Z
---

# L11389: Native delayed polynomial lifting

[[theory/spine_potential/paid_excursion/_index|..]]

***

This construction is open. It is not an asserted theorem about
arbitrary binary words or every horizon. Together with
[[theory/spine_potential/paid_excursion/L11387_source_paid_polynomial_bound/_index|L11387's proved conditional consumer]],
it would exclude all three specified infinite block languages:
set d=p-q, Z_j=dv_j+r and c=d. Each has q^4>p^3.
Those exclusions are necessary instances of L529; no implication
from them to all of L529 is supplied.

Conversely, exclusion of all three positive infinite languages
makes this assertion about their hypothetical tapes vacuous.
Thus the stated lifting assertion is logically equivalent to
those exclusions at the conditional consumer. This equivalence
does not refute the assertion or retire constructions for it.
The full-alphabet ceiling control of
[[theory/spine_potential/paid_excursion/L11390_dominant_window_certificate/_index|L11390]]
rules out a construction from shared hypotheses alone; it does
not satisfy the additional binary restriction. A quantitative
binary-sensitive lifting estimate remains unknown.

[[theory/spine_potential/paid_excursion/L11388_aperiodic_binary_window_lattice/_index|L11388 supplies qualitative window-lattice generation]],
while [[theory/spine_potential/paid_excursion/L11395_unbounded_hankel_normal_indices/_index|L11395 supplies nonsingular leading Hankel matrices at unbounded sizes]].
The latter proves consistency with positive C at an unbounded subsequence
of the required horizons. It supplies neither height limit in the
statement. No strictly weaker classification relative to L529 is claimed.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|first tests]]
include delayed certificates for three 64-letter tapes with full
native original and endpoint admission, a moving-source word forcing
C=0, and several horizons of one unchanged finite original. They
establish neither an infinite realizer nor the stated height limits.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/polynomial_lifts|explicit integer system]]
isolates the missing quantitative lifting input. The
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/hankel_price|weighted window formulation]]
retains a linear source-paid cost and the actual target's denominator.
The remaining task is to bound integer coefficients and C on a suitable
unbounded subsequence; rational consistency alone does not do so.
