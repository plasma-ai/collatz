---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/inverse_price
title: "Complete dyadic inverse prices and rigidity"
desc: "Derived finite inverse bounds, periodic controls and an open arithmetic replacement."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# Complete dyadic inverse prices and rigidity

***

At the paired B target after $K$ blocks, put $t=7K,O=5K,Z=2K$.
An inverse word of length $L$ and odd count $A$ has relative B price
$$
\lambda=2^{L-t}3^{O-A}
       =(3/2)^{O-A}2^{G-Z},\qquad G=L-A.
$$
Whole-cylinder dyadic integrality forces $A\le O$, because the
leading numerator 17 supplies no extra factor three. A final price
$\lambda\le1$ forces $G\le Z$. These are derived bounds covering
every cheap inverse word, not chosen cutoffs. Intermediate prices
may exceed one.

For a target $(an+b)/D$ with dyadic $D$, the inverse even branch
halves $D$. The inverse odd branch requires $3\mid a$ and
$3\mid(b-D/2)$ and gives coefficients
$(a/3,(b-D/2)/3,D/2)$. A complete search uses only the optimistic
price $2^{G-Z}$, obtained by spending every remaining odd branch,
to prune. The source binary cylinder supplies integer values; each
reported best word is replayed on a positive ordinary finite lift.

The exact minimum relative B prices are:

| Code prefix | K=1 | K=2 | Each K=3,...,8 |
|---|---|---|---|
| Constant 0 | 1/2 | 1/4 | 1/4 |
| Constant 1 | 1/2 | 9/32 | 9/32 |
| Alternating 01 | 1/2 | 1/2 | 1/2 |
| Thue–Morse | 1/2 | 27/64 | 27/64 |
| Fibonacci | 1/2 | 1/2 | 1/2 |

The finite aperiodic plateaus give no infinite bound. The exact
K=8 original-source formulas represented by these minima are,
respectively,
$(17n-139)/128$, $(153n-975)/1024$, $(17n-75)/64$,
$(459n-1833)/2048$, and $(17n-75)/64$.

[[theory/g2_divergence/L8792_periodic_shadow_inverse_price_floor/_index|The periodic-shadow lattice argument]]
proves a positive price floor at every horizon for each periodic
code. It refutes uniform symbolic price decay independently of this
finite table. The negative rational controls have no positive
ordinary realizers. Extra ternary source congruences permit $A>O$
and are outside that theorem.

## A sufficient replacement, still open

Consider the precise rigidity statement:

> If a paired code's complete whole-cylinder B inverse-price envelope
> is bounded away from zero, then the code is eventually periodic.

No proof, counterexample or recognized equivalence is supplied.
Periodic controls and the finite aperiodic first tests above have
been carried out. An attempted lattice-potential proof fails at the
missing inference from a price floor to a finite shadow set or
positive separation. A bounded real interval is not a finite set.

This statement would imply GE_bin. If one positive ordinary $n$ had
the code, B would be positive, divergent, and have finite normalized
height $R_B$: its block multiplier is $243/128$ and its per-block
additive terms are bounded multiples of $(128/243)^K$.
For a whole-cylinder inverse source $m$ at a later B target, all
inverse intermediate values remain positive ordinary integers.
Indeed an even inverse doubles a positive value, and a permitted
odd inverse $(2y-1)/3$ is a positive integer. Positive forward carry
therefore gives
$$
1\le m\le\lambda H_B(7K)\le\lambda R_B.
$$
Equality is allowed for the empty or all-even inverse word.
Thus the entire price envelope is at least $1/R_B$. Rigidity would
force an eventually periodic parity tape. Its periodic tail is a
negative rational cycle with multiplier greater than one, and each
finite inverse branch of a negative value remains negative. The
unique 2-adic realizer cannot be a positive integer, a contradiction.

This deduction uses the **same ordinary n** and no density argument.
It does not prove the proposed rigidity. Even proving GE_bin would
leave the general H2 paid-bank supplier open. The alternate escape is
to extract extra ternary payment from the source-specific arithmetic,
outside the whole-cylinder model, while still proving the strict
original inequality $0<m<n$.
