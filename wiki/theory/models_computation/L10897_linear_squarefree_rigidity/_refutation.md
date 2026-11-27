---
name: theory/models_computation/L10897_linear_squarefree_rigidity/_refutation
title: "No linear threshold forces squarefree binary recurrences: refutation"
desc: "Numerical-semigroup coefficients give binary prefixes of unbounded length-to-degree ratio with a repeated unit root."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-10-28T22:54:28Z
---

# No linear threshold forces squarefree binary recurrences: refutation

***

For coprime a,b, let b_n count nonnegative solutions of ai+bj=n. Its
generating function is

    1/((1-X^a)(1-X^b)).

For 0<=n<ab there is at most one solution: the difference of two solutions
would be a multiple of (b,-a). At n=ab there are two. Thus the first ab
coefficients are binary, and the next coefficient is 2. The rational
function is reduced and its minimal recurrence order is h=a+b. The
recurrence is already uniquely determined by its first 2h coefficients
when ab>=2h: a lower-order rational representation agreeing there would
give a nonzero numerator of degree below 2h with 2h zero initial terms.

Take a=8,b=9. Then h=17 and B=72>4h, but the minimal polynomial
(X^8-1)(X^9-1) contains (X-1)^2. More generally a=m,b=m+1 gives
B/h tending to infinity. Therefore replacing 4 by any fixed constant
does not repair the squarefree assertion. This does not contradict FR's
quadratic bound h(h+3)/2.

The counterexample does not refute a classification allowing multiplicities or a useful geometric evaluation estimate. [[theory/models_computation/L10899_quadratic_binary_recurrence_rigidity/_index|The quadratic rigidity theorem]] has a different threshold.
