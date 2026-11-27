---
name: theory/g1_tower/L781_tower_mahler_linear_obstruction
desc: |
  The literal cascade tower series satisfies no nonzero finite linear
  Mahler relation over Q(x), at any integer base. A block-start exponent
  collision forces unbounded run-index separation and hence unequal
  coefficient valuations. This also excludes finite common-base affine
  systems recovering its consecutive-block telescopes. Independently verified at tier 1.
tags: []
sources: []
id: L781
statement: |
  Define the cascade tower runs as follows. For each i>=1 put
  L_i=2^(i+4), kappa_i=25(i+1), u_0=3L_i; while u_(h-1)>kappa_i,
  set D_h=floor((u_(h-1)-3)/5) and u_h=u_(h-1)-2D_h-2,
  stopping at r_i. Concatenate (D_(r_i),...,D_1,L_i), in that order,
  over i=1,2,..., to obtain d_0,d_1,... . Put S_-1=0,
  S_j=sum_(h=0)^j d_h and H_*(x)=sum_(j>=0) 2^j x^(S_j).
  For every pair of integers b>=2, m>=0 and P_0,...,P_m,Q in Q[x], the
  formal identity sum_(a=0)^m P_a(x)H_*(x^(b^a))=Q(x) implies
  P_0=...=P_m=Q=0. In particular the order-4, degree-64 dyadic box
  contains no nonzero relation.

  More generally, this implication holds for H(x)=sum_(j>=0)2^j x^(S_j)
  whenever S_j are strictly increasing positive integers,
  S_(j+1)-S_j tends to infinity, and there exist indices k_i tending
  to infinity such that S_(k_i+R)/S_(k_i) tends to 1 for every fixed
  integer R>=0.

  Consequently there is no finite vector G of formal Laurent series
  over Q, integer b>=2, rational-function matrix A and vector P,
  rational-function row R and scalar r satisfying
  G(x)=P(x)+A(x)G(x^b) and H_*(x)=r(x)+R(x)G(x).
  This excludes every finite common-base affine exponent grammar,
  preserving its signed coefficients and recovering the grouped total
  rational-linearly, for q consecutive tower blocks, for every fixed
  q>=1 and every residue-class start. The block telescope and the
  meaning of this class are given in the Conventions paragraph.
  This is a formal-series obstruction, not a statement that the
  2-adic number H_*(2/3) or the tower seed is irrational or nonintegral.
status: proved
tier: 1
lean: Collatz.L781.claim
depends_on: []
created: 2026-10-20T01:14:12Z
updated: 2026-11-26T21:53:56Z
---

# theory/g1_tower/L781_tower_mahler_linear_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L781_tower_mahler_linear_obstruction/_proof|_proof]]: A support-clustering lemma excludes polynomial Mahler relations by a
unique minimum coefficient valuation. The literal tower satisfies its
hypotheses, and finite affine systems reduce to such a relation.

[[theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/_index|evidence/]]: Independent L781 review, grade, exact subject and reproducible finite diagnostics.

***

## Conventions and scope

Let `a_i` be the first run index in block `i`, and `b_i=a_(i+1)-1`.
The signed block polynomial is

\[
 F_i(x)=\sum_{j=a_i}^{b_i}2^j
          \bigl(x^{S_{j-1}}-x^{S_j}\bigr).
\]

For fixed `q>=1` and `1<=a<=q`, grouping consecutive blocks means
`B_m=sum_(i=a+mq)^(a+(m+1)q-1) F_i`, `m>=0`. Its total is
`1+H_*-sum_(i<a)F_i`. A finite affine exponent grammar here means a
finite vector equation with fixed rational-function coefficients at one
integer base, as stated, whose rational-linear output is this total.
Fixed maps `E -> bE+t` with fixed signed weights are included through
monomial matrix entries; finite negative shifts are allowed as Laurent
coefficients. No invertibility of `A` is assumed. A finite set of powers
of one base is included by the explicit state enlargement in the proof.
An exponent-set correspondence without the coefficient identity is not a
repackaging in this class.

The word has one leading zero and one zero between successive one-runs.
Its carry-derived seed identity is
`-nu(w*)/2-1=H_*(2/3)`. The proof re-derives this identity, including its
finite terminal term. It uses the literal construction from
[[research/spine_potential/g1_tower_kill_l527/leads/reanchor_realizer_pinch/_index|THEOREM T's tower definition]],
and does not assume that page's H1, DIV*, or realizer assertions.
L601 and L696--L699 are context, not premises.

## Significance

The
[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/_index|repackaging investigation]]
asks whether signed telescoping or finite auxiliary states can repair the
raw series' failed scalar grammar. This result excludes those repairs in
the stated class, including all ten groupings with `q=1,2,3,4`, and all
polynomial linear relations of any finite order and degree at one base.
Its proof allows cancellation and polynomial shifts; it does not infer a
functional equation from a sorted-support correspondence.

Value-only identities, nonlinear systems, systems at noncommensurable
multiple bases, and infinite or level-dependent systems remain outside
the conclusion. The arithmetic value of the literal tower seed is addressed separately by
[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|L822]];
this formal obstruction supplies no such conclusion.

## How to verify

Read [_proof.md](_proof.md). The conclusion is proved there for all levels;
no finite scan is its premise. The linked research page's
`evidence/main.py` reconstructs the tower, telescopes all ten groupings,
and checks the bounded coefficient matrix with a positive Mahler control.
It also retains the unrelated seed diagnostics at their finite scope.

## Current standing

Proved at tier 1, recording the independent review and its separate
**PASS** grade on 2026-10-20. The independent reviewer and contract grader,
both using gpt-6-astra in distinct fresh contexts, examined the whole
stated formal obstruction: the review gave **refutation-failed** and
the separate contract grade passed that scope.
The [complete verification package](evidence/verify/_index.md) retains the
exact subject, proofs, inputs, full reports and record-based independence
qualifications. No external project claim is consumed.

Acceptance includes the general support criterion, finite common-base
rational-affine systems, signed consecutive-block groupings and literal
carry identity. This supplies no arithmetic-value theorem for the seed
or evaluated series. This page makes no claim of priority. The
mathematical result is credited to Plasma AI.

The declaration named in the `lean:` field, `Collatz.L781.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier rests on the review and grade recorded above.

## Roadmap

The stated formal obstruction has an accepted independent review and
separate PASS grade at its exact scope. The research account records the
untested complement; this obstruction supplies no proof of seed
nonintegrality.
