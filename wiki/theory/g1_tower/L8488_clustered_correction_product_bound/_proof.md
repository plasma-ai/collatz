---
name: theory/g1_tower/L8488_clustered_correction_product_bound/_proof
desc: Constant-exponent cycles with toll changes confined to one short block have a uniform product obstruction.
tags: []
sources: []
created: 2026-10-28T02:08:38Z
updated: 2026-10-28T02:08:38Z
---

# theory/g1_tower/L8488_clustered_correction_product_bound/_proof

***

Put
$$
G=\frac{b^t-a^t}{b-a}=\sum_{i=0}^{t-1}a^{t-1-i}b^i.
$$
The closure determinant has absolute value $gG$, so integer closure
implies that $G$ divides the weighted toll sum. Rotate the exceptional
block to positions $0,\ldots,r-1$. Subtract the all-one weighted sum $G$
and cancel $a^{t-r}$, which is prime to $G$. Thus
$$
H=\sum_{i=0}^{r-1}a^{r-1-i}b^i(C_i-1)
$$
is a multiple of $G$. Every term is nonnegative. If $H=0$, all tolls
equal one and closure would force every bank to equal $1/g$, contrary
to integrality and $g>1$. Therefore $H\ge G$.

Let $c=\max(a,b)$. Since every coefficient in $H$ is at most $c^{r-1}$,
$$
\sum_{i=0}^{r-1}(C_i-1)\ge G/c^{r-1}\ge c^{t-r}.
$$
Expanding the product of the nonnegative increments gives
$$
\prod_i C_i\ge1+\sum_{i=0}^{r-1}(C_i-1)>c^{t-r}\ge2^{(t-r)K}.
$$
Taking logarithms proves the mean bound.

## Necessary hypotheses and remaining scope

The gap condition cannot be removed: $q=3,D=1,K=2$, with every bank
and toll one, has mean $99/50$ at every period. The argument's use of
integer closure is exactly the divisibility by $G$; rational-bank cycles
need not obey it.

The positivity of a polynomial of degree $r-1$ uses consecutive support.
With separated corrections the corresponding degree is controlled by
their cyclic span, not their number. A finite search with two separated
corrections finds no counterexample to the stronger count-only bound,
but does not prove it. Nonconstant exponents also lie outside this result.

The proof is identical for the negative-three and natural-five controls.
It is a restricted obstruction to a period-growth construction, not the
general supplier and not an assertion about actual Collatz orbits.
