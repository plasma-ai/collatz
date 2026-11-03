---
name: theory/g1_tower/L769_sparse_dyadic_contact_count
desc: |
  An affine dimension argument bounds the binary words
  admitting a polynomial contact row with a sparse denominator.
  Sublinear denominator support cannot cover every word.
tags: []
sources: []
id: L769
statement: |
  Let M,L,s be integers with M>=1, 0<=L<M,
  and 1<=s<=L+1. For each binary word
  b_0,...,b_(M-2), put c_0=1,
  c_i=2^(sum_(j<i)b_j) for 1<=i<M,
  and H(z)=sum_(i=0)^(M-1)c_i z^i.
  Let N(M,L,s) count those words for which there is a
  nonzero real polynomial pair (P,Q) with
  deg P,deg Q<=L, QH-P divisible by z^M,
  and Q having at most s nonzero coefficients.
  Then
  N(M,L,s) <= 2^(L-1) sum_(j=1)^s 2^j binomial(L+1,j).

  Consequently, if M tends to infinity,
  L<=rho M for a fixed rho<1, and s=o(M), then
  N(M,L,s)/2^(M-1) <= 2^(-(1-rho)M+o(M)).
  In particular the sparse-denominator condition cannot
  be supplied for every binary word at this degree scale,
  even with unrestricted real coefficients and no height bound.
status: proved
tier: 0
lean: Collatz.L769.claim
depends_on: []
created: 2026-10-20T21:17:59Z
updated: 2026-10-20T21:17:59Z
---

# theory/g1_tower/L769_sparse_dyadic_contact_count

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L769_sparse_dyadic_contact_count/_proof|_proof]]: Every genuine binary branch cuts an affine denominator
parameter space by one dimension; summing supports also
accounts for denominators with a vanishing initial segment.

***

## Conventions and scope

There is one word when M=1. Divisibility is in R[z].
The contact and degree bounds imply Q is nonzero.
The statement includes denominators with a nonzero least
exponent, and counts each word once even if many rows
represent it.

This is an upper bound on the words having the stated
rows, not a statement about all rows of all words.
It is independent of the evaluation point and makes no
assumption about a preceding-run congruence.

## Significance

A fixed number of exponent intervals of width o(M)
contains only o(M) possible nonzero coefficients.
Thus the narrow-band class in
[[theory/g1_tower/L767_structured_denominator_evaluation/_index|L767]]
is an arithmetic exception class, not a uniformly
available sparse contact construction.

The conclusion does not refute the combined arithmetic
cover: words outside this class might be excluded by
their actual preceding-run profiles. It also does not
apply to L767's dense denominator factorization class.

## How to verify

Read [_proof.md](_proof.md). The proof counts affine
choices exactly; it does not infer an unbounded result
from a finite search. Small exact controls are retained
with the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/_index|arithmetic-cover
evidence]].

## Current standing

Complete author-recorded argument by Plasma AI. The
declaration named in the `lean:` field,
`Collatz.L769.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that
declaration are retained, and no other independent
verification record is retained, so the card stays
author-recorded (tier 0).

## Roadmap

A uniform arithmetic cover must use additional structure
on the surviving profiles. The counting bound alone
neither identifies those profiles nor proves their
literal nonvanishing.
