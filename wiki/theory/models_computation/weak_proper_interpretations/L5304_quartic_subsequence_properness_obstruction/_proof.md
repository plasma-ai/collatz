---
name: theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/_proof
desc: "Leading-context degree bounds and four exact Farkas identities force a nonproper pure-t pump."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/_proof

***

## Reduction to a pure-t coefficient

For a pattern p, N_p(w) is the number of strictly increasing index choices
in w spelling p. On t^k,

    P(t^k) = c_empty + sum_(j=1)^4 c_(t^j) binomial(k,j).

If this tends to positive infinity, some c_(t^j) is nonzero and the one
with largest j is positive. It suffices to prove, for each j=4,3,2,1,
that all-context weakness together with c_(t^i)=0 for i>j implies
c_(t^j)<=0.

## Necessary finite and leading-context inequalities

A finite row is the exact vector of coefficients of

    P(u l v) - P(u r v) >= 0

for one allowed rule l -> r and fixed words u,v. For a leading rule B,
u is empty; for an ending rule D, v is empty. These are actual canonical
rule contexts, so no interpretation on a 2-adic tail or abstract ensemble
is substituted for the rule hypothesis.

For the other kind of row fix context seeds u,v and put

    D(k) = P(u^k l v^k) - P(u^k r v^k).

The function N_p(u^k) is a polynomial in k of degree at most |p|: group
an occurrence by the distinct copies of u that it uses. Contributions using
s ordered distinct copies are a fixed coefficient times binomial(k,s).
Expand occurrences across u^k, the local word, and v^k. Contributions using
no local letter cancel between l and r. Hence for |p|<=d the difference
has degree at most d-1. If l and r have the same one-letter counts, the
one-local-letter terms also cancel, leaving degree at most d-2. Among these
rules this occurs for f0 -> 0f and t2 -> 2t.

Let q=d-1 in the first case and q=d-2 in the second. Weakness for all
nonnegative integers k implies that the coefficient of k^q in D(k) is
nonnegative; it is zero if the degree is lower. Its q-th forward difference
at zero is exactly q! times that coefficient:

    sum_(k=0)^q (-1)^(q-k) binomial(q,k) D(k) >= 0.

All coefficients c_p with |p|<d vanish from this expression. A positive
integer common divisor may be removed without changing the inequality.
This proves the validity of the leading rows independently of any numerical
large-k experiment.

## Exact identities

The input in `evidence/assets/quartic_certificate.json` retains four finite
rational identities. Each records nonnegative multipliers of valid finite
or leading-context rows and arbitrary rational multipliers of the assumed
equalities c_(t^i)=0, i>j. The weighted sum is exactly -c_(t^j).

| j | Finite rows | Leading rows | Total nonzero multipliers |
|---|---:|---:|---:|
| 4 | 0 | 70 | 70 |
| 3 | 247 | 529 | 776 |
| 2 | 267 | 511 | 778 |
| 1 | 253 | 520 | 773 |

The checker reconstructs counts by explicit index subsets, validates each
rule and its allowed contexts, computes the indicated finite differences,
checks their positive divisors and degree, then verifies every multiplier
and exact rational identity. It requires all four j values and degree four.
It does not trust a stored coefficient row or a stored success flag.

Each sum has nonnegative left side under the assumed hypotheses, so
-c_(t^j)>=0. This contradicts the positive highest nonzero coefficient
required by the first section. Thus P(t^k) does not tend to positive infinity,
and uniform properness fails.

## Provenance and limits

The identities were found from 5919 distinct finite-context inequalities
with context lengths at most two and 2505 distinct leading-context
inequalities with seed lengths at most two. Floating-point linear programming
suggested supports; those supports were reconstructed by exact rational
linear algebra. Only the retained exact identities, their checker, and the
mathematical validity of their rows are used in this proof.

This result covers arbitrary real coefficients of the stated subsequence
class. It does not classify all polynomial-growth rational series or all
weighted automata of a given dimension. The general top-degree argument in
[[theory/models_computation/weak_proper_interpretations/L5305_subsequence_top_coefficient/_index|L5305]] does not eliminate mixed top-degree terms when
c_(t^d)=0; the identities here handle that degeneration only through d=4.
