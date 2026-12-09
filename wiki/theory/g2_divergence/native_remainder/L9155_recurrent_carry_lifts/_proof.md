---
name: theory/g2_divergence/native_remainder/L9155_recurrent_carry_lifts/_proof
title: Proof of the recurrent carry lifts
desc: A guarded negative rational pair gives two compatible parity cylinders at every finite length and an exact nonzero state cycle.
tags: []
sources: []
created: 2026-10-28T15:40:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of the recurrent carry lifts

Parity for rationals of odd denominator means numerator parity in
lowest terms. The source $-243/17$ follows the six numerators

$$
-243,\ -113,\ -48,\ -72,\ -108,\ -162
$$

over denominator 17, and returns to $-243/17$. Its word is 001111.
The partner $-56/17$ follows

$$
-56,\ -84,\ -126,\ -189,\ -86,\ -129
$$

over the same denominator and returns to $-56/17$, with word 111010.
Their difference initially is 11.

A prescribed word of length $m$ has one residue class modulo $2^m$:
backward branch substitution determines its parity cylinder, since
each multiplier 3 is invertible modulo powers of two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Equivalently,
two starting states congruent modulo $2^m$ follow the same first
$m$ guarded branches; after each step their difference is divisible
by one fewer factor of two. Thus $r_N$ and $r_N+11$ follow the two
stated repeated words for $6N$ steps.

The residue $r_N$ cannot vanish: that would require $2^{6N}$ to
divide 243. In fact $r_N=61$ modulo 64, so both shifted sources
are at least two. They are literal positive ordinary orbits.

For source bit $b$ and output bit $e$, direct subtraction gives

$$
K'=K+b-e,\qquad
2B'=3^bB+3^{K'}(1-e)-(1-b).
$$

The numerator parity of $B$ determines agreement of the two bits
because $3^K$ is a 2-adic unit. Substituting the displayed words
from state $(0,11)$ gives exactly the six states in the statement.
None has zero carry.

The source six-step map is

$$
F(z)=\frac{81z+243}{64}.
$$

For $z>0$, $F(z)-z=(17z+243)/64>0$, proving strict growth at each
of the $N$ block boundaries. For example, $r_1=61$ and its partner
72 reach 81 and 92. When $N=10$, the source 813826944428362557
reaches 8581881500510773257 after 60 literal steps.

The nested infinite source cylinder is the single 2-adic integer
$-243/17$, since it lies in every cylinder and agreement modulo
every power of two is equality. Thus this periodic construction
has no positive ordinary infinite source. It leaves open a
nonperiodic sequence of different return words for one fixed integer.

If a general state $(K,B)$ returns after equal one counts in two
blocks $z'=Az+c$ and $u'=Au+c'$, its algebraic consequence is only

$$
(A-1)B=c-3^Kc'.
$$

The examples show why that identity does not force $B=0$.
