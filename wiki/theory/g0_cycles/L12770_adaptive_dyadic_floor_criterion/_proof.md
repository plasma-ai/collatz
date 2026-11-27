---
name: theory/g0_cycles/L12770_adaptive_dyadic_floor_criterion/_proof
desc: "An unbounded dyadic residue floor detects nonintegrality exactly, including on complete paid sources."
tags: []
sources: []
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:29:38Z
---

# theory/g0_cycles/L12770_adaptive_dyadic_floor_criterion/_proof

***

If $z=Y/c$ is an integer, each $r_n$ is its positive odd remainder
modulo $2^n$, and $r_n\le z$. Conversely suppose $c$ does not divide
$Y$, and choose $2^n>Y$. If $r_n\le Y/c$, then $Y-cr_n$ is a
nonnegative integer smaller than $2^n$ and divisible by $2^n$.
It must vanish, contradicting $c\nmid Y$.

Let a strict subunit prefix have length $h$, cumulative sums $S_i$
and total $F$. The rational point $Y/c$ and the integer $r_{F+1}$
agree modulo $2^{F+1}$ in the rationals with odd denominator.
After $i$ common steps their difference is $3^i/2^{S_i}$ times
the initial difference. Inductively this ensures the next exact
valuation agrees: the available modulus before that step has at least
one binary digit beyond its required exponent. Thus both follow the
same prefix. The endpoint from $r_{F+1}$ is a positive integer,
at least one, whereas the endpoint from $Y/c$ is below one.
Their common composed affine map is strictly increasing, so
$r_{F+1}>Y/c$.

If $A<2K$, some source exponent is one. Its adjacent difference is
nonzero, since an equal positive phase in an exponent-one step would
solve $2X=3X+c$. By
[[theory/g0_cycles/L12769_paid_seed_conductor_transport/_index|L12769's proper-arc gcd identity]],
the adjacent paid seed is coprime to $c$. If $c>1$, it is not divisible
by $c$, so the first part supplies a floor. If $c=1$, every paid seed
is an integer and the first part prohibits every such floor.

The converse from a floor to an actual subunit crossing for the same
seed is false: source122 at $c=5$ pays $Y=7$, with $r_2=3>7/5$,
but the entire orbit is $7,13,11,19,31,49,19,\ldots$, always above
$c$. The evidence reconstructs this witness and both retained long
prefix floors. Unlimited precision does not supply a uniform ordinary
selector: its existence criterion is already equivalent to
nonordinarity on the stated complete source domain.
