---
name: theory/g2_divergence/L809_principal_block_certificate/bounded_score_extension
title: A computable bounded-score continuation
desc: |
  Conditional probabilities give an aperiodic bounded-score extension of every finite sign prefix.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# A computable bounded-score continuation

***

This is an elementary author argument by Plasma AI, used only to
complete the finite witness of [the pulse-window proof](_proof.md). Fix arbitrary
signs a_0,...,a_L, where L>=1. There is a computable continuation
with bounded complete signed scores

    7R-beta j, beta=log_2(243/128),
    1<=i<j, a_(i+t)=sigma a_(j+t) for 0<=t<R,
    sigma in {-1,1}.

In particular it is not eventually periodic, and it has E_r<r/10
at every sufficiently large level. This makes no assertion about the
occurrence of short principal spaces or good first discrepancies at
those levels.

## A summable set of forbidden agreements

Start with independent fair signs after the prescribed prefix. For
each j>=2, each 1<=i<j, and each sigma, forbid an agreement of
length

    R_j=L+10+ceil(j/14).                                (1)

Before conditioning the prefix, a signed agreement of length R is
an event of probability 2^(-R), even when its intervals overlap.
Its constraint edges join x to x+(j-i); they form a forest of
paths with exactly R edges. For either fixed sigma the constraints
are consistent and remove exactly R binary degrees of freedom.

Conditioning L specified signs a_1,...,a_L can increase this
probability by at most 2^L. The probability of the union of all
events in (1) is therefore at most

    2^(-10) * 2 sum_(j>=2) (j-1) 2^(-ceil(j/14))
      =574/1024 <1.                                    (2)

For the exact sum, write j=14m+s with m>=0, 1<=s<=14. The
sum over s of j-1 is 196m+91; summing (196m+91)2^(-m-1)
gives 287. The omitted j=1 term is zero. The sign a_0 is not
used by any event and causes no conditioning cost.

An extension avoiding these events exists. If a signed run has length
R, avoidance gives R<=L+9+ceil(j/14). Since beta>1/2, proved by
243^2>2^15, it follows that

    7R-beta j < 7(L+10)+(1/2-beta)j < 7(L+10).          (3)

Thus the complete score is uniformly bounded above. An eventually
periodic word would have agreements of arbitrary length at one fixed
pair i<j in its periodic tail, contradicting (1). This proves the
claimed aperiodicity and eventual low-score condition.

## A fully specified computable choice

The existence need not rely on an unspecified random tail. Let Phi(P)
be the sum of the conditional probabilities of all events (1), given
a finite extension P of the original prefix. Initially Phi<3/4 by
(2). For the two one-sign extensions P- and P+,

    (Phi(P-)+Phi(P+))/2=Phi(P).

Each finite conditional probability is an exactly computable dyadic
rational: check the path constraints against the fixed signs; an
inconsistency gives zero, otherwise count the unconstrained components.
For a current prefix through position T, the terms with j>J have
the computable rational upper bound

    2^(T-L-10) * 2 sum_(j>J)(j-1)2^(-ceil(j/14)),       (4)

which tends to zero as J grows. Its tail is a sum of elementary
geometric series, using the same blocks as in (2).

At each step enumerate J=2,3,..., calculate the finite sum through J
and add (4) for each candidate next sign (using its new prefix length).
Stop at the first J for which at least one candidate's upper bound
is strictly below 3/4; choose -1 if both are certified, and otherwise
choose the certified sign. Some child has Phi<3/4 by averaging, and
its upper bounds converge to Phi, so this search always terminates.
The rule determines one computable infinite continuation. It need not
be efficient, and no large computation of that continuation is part
of the evidence.

If a forbidden finite event ever occurred in the completed word, it
would be fully specified at some finite stage. Its conditional
probability would then be one, contradicting Phi<3/4. The defined
source therefore obeys (3).

For the pulse witness take L=N+1 and retain the exact prefix in
`evidence/assets/pulse_window.json` by its reconstruction formula.
This fixes one source carrying the qualified failure and the two-term
certificate. It supplies no sequence of unbounded principal-space
levels, good or bad. In particular, one cannot combine the finite
witness with the eventual-score conclusion to infer an unbounded
noncancellation supplier.
