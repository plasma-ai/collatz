---
name: theory/g2_divergence/L9344_finite_postbit_ge_words/_proof
title: "Binary lifting of the odd-prehistory parameter"
desc: "Powers of nine solve the exact finite-word congruence; the price and bit-boundary calculations expose the remaining infinite-source quantifier gap."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Binary lifting of the odd-prehistory parameter

***

This is an author-recorded argument; no unexamined external theorem is
used. The literal branch of $M_1$ is $(243x+251)/128$, with source
residue 39 modulo 128. Every finite binary parity word of length $l$
has one source residue modulo $2^l$: appending its next bit imposes one
more bit on the original since the odd multiplier is a two-adic unit. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

Let $r_W$ be the least residue for $W$ modulo $2^{7K}$. Because $W$
starts with $M_1$, $r_W\equiv39\pmod{128}$. Set

$$
s=7K-3,\qquad U=(r_W+1)/8.
$$

Then $U$ is an integer with $U\equiv5\pmod{16}$. Since $61\equiv5$
modulo 8, the unit $a=U/61$ satisfies $a\equiv1\pmod8$ modulo
$2^s$.

## Elementary unit-group calculation

For $j\ge0$,

$$
v_2(9^{2^j}-1)=j+3.                            \tag{1}
$$

At $j=0$ this is $v_2(8)=3$. Squaring multiplies the old difference
by $9^{2^j}+1$, of valuation one, proving the induction.
Consequently 9 has order $2^{s-3}$ modulo $2^s$, and its powers
are exactly the $2^{s-3}$ units equal to one modulo 8. There is a
unique $0\le\rho<2^{s-3}$ such that $9^\rho\equiv a\pmod{2^s}$.
Set $h=2\rho$. It is even, $0\le h<2^{s-2}$, and

$$
61\,3^h\equiv U\pmod{2^s}.                   \tag{2}
$$

This calculation is also constructive. Starting with $\rho=0$
modulo one, lift from modulus $2^k$ to $2^{k+1}$ by either leaving
$\rho$ unchanged or adding $2^{k-3}$. Equation (1) shows that the
latter flips exactly the next bit.

## The one ordinary source for a prescribed finite word

Choose $n=61\,2^{h+3}-1$ once. It has $h$ initial odd steps and
then reaches $N=8\,61\,3^h-1$. Equation (2) gives
$N\equiv r_W\pmod{2^{7K}}$, so its next $7K$ literal letters
are $W$. No parity is selected after fixing $n$.

Its bit length is $h+9$, while the final prescribed cut is $h+7K$.
The difference is $7K-9$. Its fixed half-prefix is
$m=61\,2^{h+2}-1$, of smaller original price.

The initial odd run only increases the odd part from 61. Here $h>0$:
$h=0$ would give $N=487\equiv103\pmod{128}$, not 39. Every partial
prefix of either GE block has multiplier at least one and nonnegative
deposit. Thus all states in the prescribed stretch are at least $N$.
At each state strictly before its endpoint the literal word reaches
a zero within at most three ones. For positive three, the number of
consecutive initial odd steps is exactly $v_2(z+1)$. Its depth is
therefore at most three, so its odd part is at least

$$
\frac{N+1}{8}=61\,3^h>61.
$$

This proves price retention strictly before the endpoint. The final
endpoint's depth is not fixed by $W$ alone. Applying the construction
to $W$ followed by any further GE block fixes that depth too and
gives endpoint retention for the original $W$ window. The exponent
bound in the statement belongs to the word actually used for construction.

For $W=M_1M_0^{K-1}$, exact binary lifting gives:

| $K$ | $h$ | $7K-9$ |
| ---: | ---: | ---: |
| 2 | 238 | 5 |
| 3 | 6894 | 12 |
| 4 | 6494958 | 19 |
| 5 | 878910190 | 26 |

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|finite evidence]]
checks these congruences and three further examples. Very large originals
are specified exactly by their exponential formulas; their entire
ordinary futures are not claimed to have been computed.

## What the construction leaves open

Changing or extending $W$ generally changes $h$ and hence the original
$n$. Compatible finite parameters may have a two-adic limit, which is
not shown to be a nonnegative ordinary integer. The theorem therefore
neither constructs an infinite ordinary GE source nor excludes one.
It also does not force a paid merger during the finite word. A theorem
that permits either merger or exit is not refuted merely by long
finite language persistence.

The specific positive-three odd-prehistory identity does not hold on
the same ordinary inputs for signed three or native five. Their first
odd step is followed by an even step. Nothing in (2) supplies a
quinary exclusion or a contradiction to a signed cycle.
