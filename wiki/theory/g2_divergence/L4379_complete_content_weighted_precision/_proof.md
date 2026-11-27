---
name: theory/g2_divergence/L4379_complete_content_weighted_precision/_proof
title: "Argument: Complete content and weighted precision without repetition"
desc: "The exact primitive ratio retains its odd cofactor; one original pd bank has 23 weighted divisibility bits while every pair agrees for at most two bits."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Argument: Complete content and weighted precision without repetition

***

## Full odd content

At every odd prime dividing A, the identity B=2^T N-zA implies
min(v_p(A),v_p(B))=min(v_p(A),v_p(N)). Thus h is the odd
part of gcd(A,N), divides N, and kappa is integral and odd. The primitive
evaluation has absolute value 2^(T+v_2(N)-e) kappa. Dividing this by
the primitive height gives exactly the ratio in the statement. Finally
|az+b|<=z(|a|+|b|), giving the inequality.

In particular the logarithmic surplus satisfies

```text
sigma <= log_2 z + v_2(N) - log_2 |N| + log_2 h.
```

The last term cannot be omitted. The complete pair
(z,A,B,T,N)=(2,3,3,0,9) reduces to (1,1), with surplus -1;
the proposed bound without h is 1-log_2 9<-2. The failure also occurs
with primitive coefficient vectors on a literal positive orbit: for
x_0=8^150-5, original pd starts (439,448,471) and coefficients (1,-3,2),
v_2(N)=17 and gcd(A,B)=18. The exact checker compares the two ratios
as rational numbers and verifies that dropping h=9 gives a false bound.

For N=1 one has h=kappa=1. The source denominator
|s|+|1-zs| has real minimum 1/z. On a discrete arithmetic source class,
the two neighbors of s=1/z must both be tested: the slopes have different
magnitudes. With z=5,T=7,A=3K, K=8 gives raw height 32, whereas the
nearest-integer choice K=9 gives height 34.

## Literal weighted counterexample

Recompute the shortcut orbit of the stated seed to its 1,2 cycle. The
three states z_t are, in the order of the stated times,

```text
40556687753858527338421050,
25664778969238599331344572,
43309314510590136371643966.
```

Their depths are (1,2,1), and the suffix-maximum scores 3v_2(z_t)-2t
certify that all three times are globally pd. The continuing 1,2 cycle
has decreasing scores, so the finite computation to that cycle certifies
the infinite predicate. Their weighted sum is
32536444325971465047375872, of valuation 23. The maximum pairwise
difference valuation is two and the minimum is one.

Two distinct shortcut states have common parity-prefix length exactly
v_2 of their difference: at each common branch their difference loses
one dyadic factor and its numerator gains only an odd multiplier.
The explicit future words in the checker also verify each first mismatch.

At T=104 the full prefix calculation gives

```text
A=333127444071015572027880266624263042467,
B=88175482793970303730083658297176364736,
A z_0+B=2^104 N,  gcd(A,B)=1.
```

Thus the primitive precision is 104+23=127. This is a finite
counterexample to word necessity, not a supercritical certificate.
The arithmetic family (5,2^L+1,3) with coefficients (1,1,-2) has
weighted valuation L and all pairwise agreement lengths at most two
for L>=3; this latter family is not asserted to lie on one orbit.

The fixed positive integer enters both literal orbit reconstruction and
the final primitive evaluation. The content identity also holds for the
signed and quinary maps and therefore does not itself distinguish their
dynamics. A seed-ceiling identity does not preclude a contradiction proof
whose structural hypothesis would force a pair above that ceiling.
