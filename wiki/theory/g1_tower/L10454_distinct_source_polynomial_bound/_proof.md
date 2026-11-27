---
name: theory/g1_tower/L10454_distinct_source_polynomial_bound/_proof
title: Proof of a polynomial literal-source bound from distinct positive inputs
desc: Distinct odd inputs bound every complete source prefix by an explicit sixth-root factor, without a convergence assumption.
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Proof of a polynomial literal-source bound from distinct positive inputs

This proves [[theory/g1_tower/L10454_distinct_source_polynomial_bound/_index|L10454]] at author standing.
Put $y=x+1$. An odd shortcut step multiplies $y$ by $3/2$;
an even step takes $y$ to $(y+1)/2$. Induction on the complete
time prefix gives
$$
 C+F_t(2/3)=2^{O+E}y_t/3^O
 =C\prod_{\text{even inputs}}(1+1/y).
$$
Equivalently, in the $x$ chart the odd multiplier is
$(3/2)(1+1/(3x))$ and the even multiplier is $1/2$. Thus the same
quantity is
$$
 x_0\prod_{\text{odd inputs}}(1+1/(3x))(1+1/x_t).
$$
These are identities for every finite positive prefix; distinctness
is used only for the following bounds.

Sort the $E$ distinct positive even inputs. Their $y$ values are at
least $3,5,\ldots,2E+1$. Termwise,
$((2j+2)/(2j+1))^2\leq(j+1)/j$, so their correction product is
at most $\sqrt{E+1}$.

The $O$ distinct positive odd inputs, sorted, are at least
$1,3,\ldots,2O-1$. The first correction is at most $4/3$. For $j\geq2$,
using natural logarithms,
$$
 \log(1+1/(6j-3))\leq1/(6j-3)
 \leq\tfrac16\log(j/(j-1)).
$$
The last inequality follows by integrating the convex function $1/x$
on $[j-1,j]$: its integral is at least its midpoint value. Multiplying
gives a product at most $(4/3)\max(O,1)^{1/6}$, including $O=0$.
Since $1+1/x_t\leq2$, this proves the stated bound.

A divergent integer orbit cannot repeat a state. Its odd count tends
to infinity, and each intervening even block is finite. Cut immediately
before the $m$th odd step; this includes all coefficients with odd
coordinate less than $m$, including every letter of the last even block.
The finite-prefix estimate, with $O=m-1$, proves the claimed weaker
$(m+1)^{1/6}$ bound. No convergence of the infinite real series is
inferred.

Positivity, distinctness and a fixed ordinary source are essential.
A repeated native cycle does not satisfy distinctness. A negative-map
word does not supply these positive correction products. A family of
finite realizers has no uniform bound on the factor $x_0$.
