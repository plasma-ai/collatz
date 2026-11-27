---
name: theory/g2_divergence/L4928_finite_representation_prime_anchor_obstruction/_proof
title: "Proof of L4928"
desc: "A finite collection of nonzero rational affine representations has a unit-gap pole whose image retains a nonternary denominator under every later transport and source step."
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# Proof of L4928

***

## A denominator invariant

Let $\mathcal P$ be the finite set of primes other than two and three
dividing an initial slope numerator or an initial slope or intercept
denominator. Choose $r\ge3$ divisible by every $p-1$, $p\in\mathcal P$;
if the set is empty any $r\ge3$ suffices. Put

$$
Q_r=3^r-2^{r+1},\qquad q_r=-2^r/Q_r.
$$

Then $Q_r>1$, $\gcd(Q_r,6)=1$, and Fermat's theorem gives

$$
Q_r\equiv1-2=-1\pmod p\qquad(p\in\mathcal P).
$$

Exact affine transport changes a slope only by powers of two and three.
The intercept update uses sums, products by powers of three and division
by powers of two, with the old slope. Its denominator therefore contains
no primes outside the original denominator primes and two and three.
Reduction can remove such primes but cannot add others.

Consequently, for every transported map $az+b$, both denominators are
units modulo $Q_r$, as is the slope numerator. Writing $a=A/C$, $b=B/D$,

$$
a q_r+b=\frac{-A2^rD+BCQ_r}{CDQ_r}
$$

has numerator coprime to $Q_r$. Its reduced denominator retains the
entire factor $Q_r$. Subtracting one to pass to native $x$ does not
change this conclusion.

For each prime $p\mid Q_r$, a native rational state with $v_p(x)<0$
has the same valuation after either branch $x/2$ or $(3x+1)/2$:
$p$ divides neither two nor three, and in the odd numerator the negative
valuation of $3x$ cannot cancel with the valuation zero of 1.
Every later iterate retains the full denominator factor. No integer
anchor is reached.

## Two concrete scopes

Use $I=110$, $R_d=1^d0$ and $U=I^4 0 I^2$ in the concrete
word examples below. Their original payment is the
[[theory/g2_divergence/L4924_guarded_original_graph_acquisition/_index|guarded construction of L4924]];
the denominator theorem itself is independent of that construction.

For the deep state
$\Gamma_d(z)=1+17(2z-1)/3^d$, the depth-three return pole gives

$$
\Gamma_d(-8/11)-1=-\frac{17}{11\cdot3^{d-3}}.
$$

Powers of three can clear, but the denominator eleven cannot. For
$d=7,8,16,32,64,123$, the first states after clearing the ternary factors
are respectively
$18/11,72/11,278/11,14/11,24/11,30/11$.

For the finite prime set $\{7,17,43,73\}$ one may take $r=1008$;
$Q_r$ has 1598 binary digits. Both $\Gamma_7$ and the positive-centre
state $2+(73/1152)(z+4)$ retain this factor at $q_r$.
The evidence also realizes the finite shadow on an actual paid positive
pair: take the least positive three-divisible original with prefix

$$
UR_3 I^{2016}R_7 R_{1008} I^8\,0^{2H},
$$

where $H$ is the length before padding. Its original full depth is six,
and the source follows all 1009 predicted letters of the $R_{1008}$
shadow. This verifies that the local obstruction is compatible with an
ordinary positive original. It does not realize an infinite periodic
shadow by a positive integer.

## What the obstruction does not say

A finite original bank is not the same object as a finite list of fixed
affine representations. At an actual integer pair $X,Y$, one can change
the slope and intercept while preserving $Y=aX+b$. New slope numerators
may contain primes of $Q_r$, so this proof no longer applies.
[[theory/g2_divergence/L4929_same_original_reanchoring_factor/_index|The re-anchoring identity]]
keeps the exact cost of such a change.

The theorem also does not prohibit leaving a constant-depth shadow,
waiting for another input block, or constructing a true common future.
It is a denominator obstruction to a specified integer-anchor rule, not
an obstruction to all original-source transport and not a refutation of
L528. This elementary valuation argument is generic; analogous obstructions
for other multipliers do not exclude their native control cycles.
