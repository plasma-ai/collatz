---
name: theory/g0_cycles/L11498_relaxed_terminal_attachment/_proof
title: "Terminal attachment in two relaxed chart classes \u2014 argument"
desc: "Author-recorded argument, precise premises, and exact computational reduction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Terminal attachment in two relaxed chart classes — argument

***

Use the palette and schedule conventions in
[[research/g0_cycles/native_boundary_occupation/definitions|the native chart definitions]].

## Arbitrary rational contents

The palette `P` contains both parities and is closed under `a^+=-T(-a)`.
At a pair `(x,z)` on supplied source and terminal cycles, choose an input
anchor `a` with the same parity as `x`. The identity
`x'+a^+=(3^p/2)(x+a)` supplies a chart transport advancing the source one
step while holding `z` fixed; its new slope is `2*rho/3^p`.
Before each step switch anchors freely at the same point. After one source
winding, hold the input fixed and advance the terminal output one winding
using the analogous output-anchor identity. Switch back to the original
chart. All slopes are positive rational, every guard uses actual rows,
both affine coefficients hold, both clocks are positive, and output maximum
2 is strictly below the nonterminal source maximum.

Let `Q` be the least common multiple of prime-to-six numerators and
denominators of these finitely many slopes. Since `gcd(Q,6)=1`, taking
`w=phi(Q)` gives `Q | 2^(wN)-3^(wK)` by Euler's theorem. Repeating the
schedule `w` times shows why allowing both numerator and denominator content
to divide an arbitrarily chosen winding determinant removes the primitive
restriction. This does not prove that the primitive determinant pays it.

## Positive means of actual phases

Choose an even phase `x=2u` of `X`, with actual successor `u>1`.
A convex mean of its two phases and `-1` is

    F(t)=alpha*t+beta*(t/2)-gamma,
    alpha,beta,gamma>0, alpha+beta+gamma=1.

It sends `x` to 1 exactly when its slope `rho=alpha+beta/2` lies in
`I=(1/(u+1),2/(2u+1))`, with

    alpha=2(u+1)*rho-2,
    beta=4-2(2u+1)*rho,
    gamma=2u*rho-1.

All these weights are positive on `I`. Let `A=3^K/2^N` be the source
return slope and `B=3/4` the terminal return slope. Both lie in `(0,1)`.
Their logarithm ratio is irrational: rationality would give positive
integers `r,s` with `A^r=B^s`, hence `rK=s`, `rN=2s`, forcing `N=2K`,
impossible for a nonterminal unit cycle by the positive product identity.
Rational approximation of this irrational ratio gives positive `r,s` with
`lambda=B^s/A^r` arbitrarily close to 1.

Choose `rho_0` in the nonempty open interval `I intersect lambda^-1 I`
from the dense ring `Z[1/6]`; then `rho_1=lambda*rho_0` is in the same ring
and in `I`. The two means have positive rational weights with common
2,3-smooth denominators and both send the same actual `x` to 1.
Their slopes and shared return points imply both coefficients of
`T_terminal^s F_0=F_1 T_X^r`. A point switch closes the schedule.

For `u>=34` neither map has a mixed representation in `P`. An output anchor
`b=1` would require input anchor `a=2/rho-2u`, strictly between 1 and 2.
For `b>=5` it would require `a=(b+1)/rho-2u>4u+3>136`.
Thus the input-core and run invariants of L11493 are inapplicable.

There is also an unconditional family disproving fixed input-height
recovery for these means. For `r>=2`, put

    u=2^r-1, x=2u, C=2^(2r+1),
    A_0=2^r, B_0=2^(r+1)+1, G=C-A_0-B_0>0.

The actual unit step is `x -> u`, and
`(A_0*x+B_0*u-G)/C=1`. Both positive source rows grow without bound.
This is a finite-prefix counterexample, not a nonterminal unit cycle.

The shared helpers `unrestricted_attachment.py`, `mean_attachment.py`, and
`supply_probes.py` check both affine coefficients and all weights on the
stated offset and sign/multiplier controls, and the unconditional family
at `r=20,60,200`. A conditional construction from a hypothetical unit cycle
is proved by the argument above, not by pretending such a cycle is a fixture.


## Verification record

Author-recorded. The accompanying exact evidence checks the stated finite
obligations; the mathematical reduction and any published input have not
received independent review here.
