---
name: theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport/_proof
title: "L5190: Compatible transport from a shadow into a new climb \u2014 proof"
desc: "A second unbounded parameter is retained exactly after the negative-five shadow, with whole-progression no-descent certificates on six instances."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# L5190: Compatible transport from a shadow into a new climb — proof

***

Keep $a=44+7p$, $L=67+11p$, and the full source carry $B$ from
L5188. Require the $r=2$ boundary to have $X+1=2^K v$.
Since $X=4\cdot3^{2q}u-5$, this is equivalent to
$u=(1+2^{K-2}v)/3^{2q}$.
Substitution in the original congruence gives

$$
v\equiv\left[3^{2q}(5\cdot2^L+B)-2^{L+3q+2}\right]
 2^{-(L+3q+K)}\pmod {3^{a+2q+1}}.
$$

Take a sufficiently large positive odd representative. The congruence
implies that $u$ is integral and is in L5188's prescribed 3-unit
class; $u$ is odd, and reduction modulo three also gives $v\not\equiv0$.
All original and intermediate guards therefore hold, with unchanged
$n=(2^L(2^{3q+2}u-5)-B)/3^a$ and $m=(3n+11)/4$.
The boundary and its relation are

$$ X=2^K v-1,\quad Y=2^{q+2}3^q u+1,
\qquad X+5=(3/2)^q(Y-1). $$

Its literal clocks are $L+3q,L-2+2q$ and its quotient clocks are
$19+2p+q,13+2p+q$. The next $K$ source steps are odd:
$T^iX=3^i2^{K-i}v-1$ for $0\le i\le K$.
For $i<K$ they have the same quotient state $\pi(X)$.
At $i=K$ the value $3^K v-1$ is even and its further valuation
varies with $v$; the construction does not fix that tail.

## Six whole-progression certificates

The exact evidence uses the least positive odd representative of $v$
in its class for

$$ (p,q,K)=(1,1,4),(1,8,40),(1,40,80),
 (14,1,15),(14,20,40),(14,100,80). $$

The largest resulting source has 603 bits. Their source quotient
clocks at the boundary are 22, 29, 61, 48, 67, 147; the companion
clocks are 16, 23, 55, 42, 61, 141.
Lifting $v$ by $2\cdot3^{a+2q+1}$ increases the original by
$P=3\cdot2^{L+3q+K+1}$.
The following exact finite certificate proves an assertion for all
nonnegative lifts, not just a sample.

At every seed literal clock $t$ through $L+3q+K-1$, let
$x=T^tn$, $d=v_2(x)$, $s=v_3(\operatorname{oddpart}(x)+1)$,
and let $\Delta=3^{a_t}P/2^t$ be its increment, with $a_t$ the
number of preceding odd letters. The evidence checks
$v_2(\Delta)>d$, $v_3(\Delta)>s$, seed rank at least $R$, and

$$ (2/3)^s\frac{\Delta}{2^dP}\ge1. $$

The two valuation inequalities fix the normalization for every lift.
The rank is consequently affine in the lift, with the displayed
slope relative to the original. The seed and slope inequalities prove
no original-rank descent throughout this finite prefix for every lift.
They are checked through the last odd state, not through the variable
even tail. The all-parameter constructor above and these six
whole-progression no-descent certificates have different scopes.


## Verification scope

This is an author-recorded proof. The linked evidence checks exact
finite identities and witnesses; no independent review, all-source
coverage or global positive occupation bound is asserted.
