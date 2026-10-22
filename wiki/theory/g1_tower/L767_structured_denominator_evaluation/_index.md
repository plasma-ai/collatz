---
name: theory/g1_tower/L767_structured_denominator_evaluation
desc: |
  Near-unit approximation gives subexponential real loss for
  integer polynomials with a bounded number of narrow exponent
  bands, or a tight distribution of irreducible factor degrees.
tags: []
sources: []
id: L767
statement: |
  Let d_n and M_n be positive integers tending to infinity,
  D_n=3^d_n, x_n=2^a_n with a_n positive integers, and
  q_n=x_n/D_n in [c_0,c_1], where 0<c_0<c_1<1 are fixed.
  Let F_n be nonzero integer polynomials with
  deg F_n<=A M_n for a fixed A>0 and
  log max(1,||F_n||_infinity)=o(M_n d_n).
  Suppose either of the following conditions holds.
  (B) For some fixed integer T, the coefficient support of F_n
  is contained in at most T intervals of integer exponents,
  each of width o(M_n).
  (F) Factor F_n over Q into its integer content and primitive
  nonconstant irreducible integer factors F_(n,j), counted
  with multiplicity. Then
  lim_(T->infinity) limsup_(n->infinity)
  M_n^(-1) sum_(deg F_(n,j)>T) deg F_(n,j)=0.
  If F_n(q_n) is nonzero for all n, then
  log max(1,|F_n(q_n)|^(-1))=o(M_n d_n).

  More generally, let mu_n be the multiplicity of the root q_n
  in F_n and put
  Fbar_n=F_n/(D_n z-x_n)^mu_n in Z[z].
  The same evaluation conclusion holds for Fbar_n(q_n).
  Its degree is no larger and its coefficient height satisfies
  ||Fbar_n||_infinity <=
  ||F_n||_infinity/(D_n-x_n)^mu_n.
  No effective onset is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-20T21:17:59Z
updated: 2026-10-20T21:17:59Z
---

# theory/g1_tower/L767_structured_denominator_evaluation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L767_structured_denominator_evaluation/_proof|_proof]]: Separated evaluated bands satisfy the near-unit theorem.
A uniform fixed-degree estimate and a factor-height budget
give the second class; common evaluation roots cost no height.

***

## Conventions and scope

All logarithms are natural. The coefficient norm is the largest
absolute coefficient. An exponent interval has width equal to
its largest exponent minus its smallest exponent. Coefficients
inside it may vanish. The number of intervals in (B) is fixed
before n varies. In (F), factor degrees are counted with
multiplicity; constant factors do not enter the sum.

The conclusion is along the stated sequence. The constants and
onset may depend on that sequence and on the displayed fixed
parameters. It does not apply to arbitrary polynomials with
growing support or to all polynomials of small coefficient height.

The external input is the full near-unit form of
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]], at the real place, with its scalar-product
height and nonvanishing-subsum hypothesis. The proof verifies
these hypotheses for its actual evaluated terms.

## Significance

The [[theory/g1_tower/L768_structured_denominator_model_exit/_index|literal
model exit]] uses this bound to separate a rational model of
either sign from the growing shifted seed. Condition (B) includes
fixed-term denominators. Condition (F) also permits dense
denominators such as products of a growing number of factors of
bounded degree.

Neither condition is asserted for every short dyadic contact row.
The [[theory/g1_tower/L769_sparse_dyadic_contact_count/_index|sparse
contact count]] rules out an unconditional supplier of (B) for
every binary word at the stated degree scale.

## How to verify

Read [_proof.md](_proof.md). It treats tied 3-adic faces inside
each exponent band, vanishing band evaluations, common rational
roots, and the uniform fixed-degree estimate needed for (F).
The result is an unbounded argument; finite controls are not a
premise.

## Current standing

Complete author-recorded argument by Plasma AI, tier 0.
The cited published theorem is an external premise.
No independent verification or formal proof is retained.

## Roadmap

The remaining arithmetic-cover question is whether actual
surviving profiles supply a denominator in one of these classes,
or another priced non-equality class. This theorem does not
resolve that question.
