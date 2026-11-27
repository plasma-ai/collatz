---
name: theory/models_computation/source_elimination/L5275_parent_descent_barriers/_proof
title: "Proof: fixed-horizon and monomial parent descent fail"
desc: "Actual powers of two obstruct every fixed parent horizon, and valuation recharge obstructs every proper separable monomial height."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:40:00Z
---

# Proof: fixed-horizon and monomial parent descent fail

***

This is an author-recorded proof. All integer operations and stated scopes are exact.

[[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies the exact parent formula]].

Write Q=2^i*w with w odd and prime to3. The following are two exact obstructions to universal descent by P.

**No fixed number of parent steps supplies strict rank descent.** Fix k.
For k>=2 take i=1 mod4^(k-1), i>1; for k=1 take odd i>1. Starting
at R=2^i, the first k iterates satisfy

    P^j(2^i)=2+3^j*(3^(i-1)-1)/2^(2j-1),  1<=j<=k.         (23)

The first parent is (3^i+1)/2. For subsequent steps the preceding
value is 2 mod8, hence its parent is (3Q+2)/4. Indeed, for j<k,
LTE gives

    v2(P^j(2^i)-2)=v2(i-1)-2j+3>=3.

This proves the formula and all guards. For fixed k its last value
divided by 2^i tends to infinity along the displayed progression.
The values after the first decrease toward2 by the factor3/4, so all
first k values exceed the original for sufficiently large i. The local
bound fails for actual positive integers, not merely admissible words.

**No monomial valuation/unit height decreases on every parent edge.**
Consider H(2^i*w)=a^i*w^beta with a>1, beta>0, the necessary proper
parameters. Along R=2^i with i odd,

    P(R)=(3^i+1)/2, v2(P(R))=1,
    H(P(R))/H(R) ~ a*4^(-beta)*(3^beta/a)^i.

Nonincrease would require a>=3^beta. On the other hand let k=6t+1,
t>=1, w=(2^(k+1)-1)/3 and R=2w. Here w is odd, prime to3, and

    P(R)=2^k,
    H(P(R))/H(R) ~ 3^beta/(a*2^beta)*(a/2^beta)^k.

Nonincrease requires a<=2^beta, a contradiction. For every permitted
height at least one ratio is unbounded. Any correction bounded above
and away from zero, including a finite-valued residue correction, leaves
the obstruction intact. Nonseparable or unbounded residue-dependent
heights are not excluded. This does not rule out every possible ranking.
