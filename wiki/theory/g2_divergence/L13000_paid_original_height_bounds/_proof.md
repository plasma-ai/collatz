---
name: theory/g2_divergence/L13000_paid_original_height_bounds/_proof
title: "Proof of paid-original height bounds"
desc: "Exact reduction bounds original height above and below on every complete positive-source row."
tags: []
sources: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Proof of paid-original height bounds

Let E,A be coprime positive integers. Reduction of
3^s E/(2^t A) gives

    a=2^t A/[gcd(E,2^t) gcd(A,3^s)],
    aE=2^t [A/gcd(A,3^s)] [E/gcd(E,2^t)] >=2^t.

Both bracketed quantities are positive integers. Hence
H(q)>=E>=2^t/a>=2^t/(C_a X^B).

Conversely q=N2^t/(a3^s), so its reduced numerator and denominator
satisfy E<=N2^t and A<=a3^s. The actual positive affine identity is

    2^t X=3^s n+C_t, C_t>=0,

and n>=1 gives3^s<=2^t X. Since N<=C_v aX, the claimed upper bound
follows. This uses one positive ordinary source; the analogous inequality
fails for the signed-three cycle5,7,10,5, where3^2*5>2^3*5.

Every positive shortcut-three step satisfies

    T(x)+1 <= (3/2)(x+1),

so log X_t<=t log(3/2)+log(n+1). Insert this into the two bounds with
B=3/2 to obtain alpha t-O(1)<=h(q)<=beta t+O(1). The constants are
uniform over all rows paying with the fixed body constants. Dividing
the lower estimate for one row by the upper for another proves the
positive liminf bound. If log X_t=o(t), the two sharper estimates both
give h(q)=t log 2+o(t).

Finally E=(E-nA)+nA and E-nA is an integer, so the maximum norms of
(E,A) and(E-nA,A) differ by multiplicative factors at most n+1. Their
logarithmic heights differ by O_n(1).

The native-five growth bound would replace alpha by
log 2-(3/2)log(5/2)<0. Thus the positive ratio conclusion is not obtained
from that control by the same reasoning. No convergence conclusion for
either map is asserted.
