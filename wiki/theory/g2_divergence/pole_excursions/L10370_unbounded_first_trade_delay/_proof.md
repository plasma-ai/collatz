---
name: theory/g2_divergence/pole_excursions/L10370_unbounded_first_trade_delay/_proof
title: "Unbounded first trade delay: construction"
desc: "A repeated signed-cycle prefix preserves an exact residual and delays the first possible equal-count trade."
tags: []
sources: []
created: 2026-10-28T11:00:00Z
updated: 2026-10-28T11:00:00Z
---

# Unbounded first trade delay: construction

***

Put $Z=110$, $W_0=11001101001000$ and $V_0=101010101010$.
The actual histories from $19$ and $1$ follow $W_0,V_0$ and both end
at $1$. Their lengths are $14,12$, their odd counts are both $6$, and

$$
C_{W_0}=2533,\quad C_{V_0}=3367,\quad
4C_{V_0}-C_{W_0}=15\cdot3^6.                 \tag{1}
$$

For a prefix $U$ of length $l$ and odd count $b$, prepending $U$ to a
trade of saving $D$ and residual $R$ changes the residual to

$$
R_U=\frac{(2^D-1)C_U+2^lR}{3^b}.           \tag{2}
$$

This follows from $C_{UV}=3^{O(V)}C_U+2^lC_V$.
For $U=Z$, $C_Z=5$, $l=3$, $b=2$, $D=2$ and $R=15$, the right side
is again $15$. Induction therefore gives, for
$W_r=Z^rW_0$, $V_r=Z^rV_0$, and $a=2r+6$,

$$
4C_{V_r}-C_{W_r}=15\cdot3^a.                \tag{3}
$$

## One positive ordinary original for each parameter

Let $L=3r+14$ and choose a nonnegative integer $M$ such that

$$
2^M\equiv C_{W_r}2^{-L}\pmod{3^a},\qquad
2^{L+M}>C_{W_r}+15\cdot3^a.                 \tag{4}
$$

The right side of the congruence is a ternary unit: modulo three the
last odd letter contributes a nonzero power of two to $C_{W_r}$.
The number $2$ generates the units modulo $3^a$. Indeed
$v_3(2^{2\cdot3^j}-1)=j+1$, by cubing $1+3^k u$ with $3\nmid u$;
this gives order $2\cdot3^{a-1}$, the number of units.
An exponent solution therefore exists, and adding multiples of that
order ensures the strict size inequality in (4).

Define the ordinary integer

$$
n=\frac{2^{L+M}-C_{W_r}}{3^a}>15.
$$

The integral inverse-word lemma gives a positive literal $W_r$ history
from $n$ to $2^M$. Equation (3) gives the positive literal $V_r$ history
from $m=(n-15)/4$ to the same endpoint; in particular the binary division
is paid. Both continue down the powers of two to the $1,2$ cycle.
Thus these are convergent positive originals with their whole future
specified, rather than unspecified completions of formal words.

All odd runs of $W_r$ have length at most two, it ends in zeroes, and
the remaining future consists of zeroes and then alternating $10$.
Every depth $v_2(T^t(n)+1)$ is at most two, and its initial depth is
exactly two. Hence $D_n(0)=6$.

## Floors and delay

Each prefix of $Z^r$ has multiplier at least one. The minimum prefix
multiplier of $W_0$ is $3^6/2^{14}$, attained at its endpoint.
Consequently every multiplier through $L$ is at least one when

$$
(9/8)^r\frac{3^6}{2^{14}}\ge1.
$$

This holds for $r\ge27$, since $3^{60}>2^{95}$, and each added copy
of $Z$ increases the left side. The exact complete ratio of (3) is
$1/4$, independently of the endpoint's height.

Every endpoint $u\le3r$ lies in the prefix of $(110)^\infty$.
[[theory/g2_divergence/pole_excursions/L10369_signed_cycle_shortening_obstruction/_index|L10369 excludes all cut-zero equal-count shortenings there]].
At $u=L$ equation (3) supplies one. Thus the first such endpoint is in
$(3r,3r+14]$, proving unbounded delay even with the uniform full depth
bound six and all the stated floors.

For a concrete smaller realization, the least positive representative
of $W_{27}$ is

$$
n=24662086720138435164005990395.
$$

Its retained check follows all $95$ prefix steps, the companion's $93$
steps, and the entire original orbit to $1$ at clock $424$; its full
original depth is also six. This particular source is separate from
the power-of-two construction used for the universal family.

## Controls and exact limitation

For $3x-1$, the same word equation has residual $-15$, and a native
positive realization has companion $(n+15)/4$. Changing the terminal
unit to $-C_{W_r}2^{-L}$ constructs such positive realizations ending
at powers of two. For $5x+1$, already the base pair has residual
$37277/15625$, so the required odd-prime division fails. In fact the
base numerator is $2$ modulo five and (2) preserves its nondivisibility
after any $Z$ prefix; this particular trade is never a native quinary
trade.

The family changes its original with $r$. For one fixed positive $n$,
following $Z^r$ requires $2^{3r}\mid n+5$, and so permits only finitely
many $r$. Neither (4) nor the unbounded family chooses a trade on a
hypothetical divergent minimum source. That is the unresolved supplier.
