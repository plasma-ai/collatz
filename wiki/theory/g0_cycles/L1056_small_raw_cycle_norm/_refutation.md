---
name: theory/g0_cycles/L1056_small_raw_cycle_norm/_refutation
desc: "Argument and exact scope for L1056."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1056_small_raw_cycle_norm/_refutation

***

Use the word

```text
(1,2,1,2,2,1,2,1,2,1,2,2,2,1,2,2,
 1,1,2,1,2,2,2,1,2,1,2,2,1,2,1,2,
 2,1,1,2,1,3,1,1,2,1,2,2,1,2,1,2,
 2,1,2,2,1,1,2,2,2,1,2,2,1).
```

It has $K=61$, $A=97$, hence is primitive: a proper repetition would
divide both $K$ and $A$. Direct exact computation gives

$$
\Delta=31282850202880064644204601069,\qquad
\rho=2652452537590595843768498026207,
$$

and $\gcd(\rho,\Delta)=1$, $0<\Delta<3^{61}$.
For $\alpha^{61}=2$ and $F=\sum_i\alpha^{61E_i-97i}$,

$$
\operatorname{oddpart}|N(F)|
=8410066209171275866270308341683>\Delta.
$$

The checker constructs the multiplication matrix in the power basis,
computes its determinant by fraction-free Bareiss elimination, and verifies
the same odd norm after multiplication by $\alpha-1$.
No floating-point determinant is used.

Its prefixes satisfy $E_i=\lfloor97i/61\rfloor+b_i$, where $b_i=1$
at exactly

```text
5,13,15,16,22,23,25,27,28,30,32,33,38,44,49,52,57,59,60.
```

The rational periodic odd values all lie strictly between 56 and 158,
and have spread less than 16. No cyclic run of ones exceeds two letters,
so $k_i\le3$ and $(x_i+1)/2^{k_i}>1$ at every block.
These assertions are checked by integer numerator recurrence with the
common odd denominator $\Delta$. The orbit is nonintegral.

For every nonzero $h\in\mathbb Z[1/2][\alpha]$, its norm is a nonzero
dyadic rational, with positive integer odd part. Multiplicativity therefore
gives

$$
\operatorname{oddpart}|N(hF)|
=\operatorname{oddpart}|N(h)|\operatorname{oddpart}|N(F)|
\ge\operatorname{oddpart}|N(F)|.
$$

Field units and nonunit multipliers, followed only by dyadic normalization,
cannot meet the norm threshold. The displayed odd norm is also prime to 3,
so merely allowing powers of 3 in scaling does not fix it.
Division by a genuine nonunit factor of $F$ is a different operation.

Let $P=(\alpha-1)F^*$, where $F^*$ is normalized as in L1053.
It is already normalized, has 21 nonzero coefficients, and each is $1$ or $-1$.
Since $\beta=2\alpha^{36}-3$, multiplication of one basis monomial
by $\beta$ affects exactly two coefficients. For a $g$ with at most
$s$ nonzero basis coefficients, $P+\beta g$ therefore has at least
$21-2s$ nonzero coefficients. Normalization preserves support size.
For $s\le6$, its normalized energy is at least 9, incompatible with
the strict first-cell energy bound. This allows arbitrary dyadic
coefficients of $g$ and does not assert that an unrestricted correction fails.

For integer monomial corrections there is also a local obstruction:
the two affected magnitudes in the $\beta$ column are 3 and either 2 or 4.
Adding a nonzero integer multiple cannot decrease the squares of ternary
coefficients of $P$, and the coefficient with multiplier 3 increases strictly.
A greedy decrease of unnormalized weighted energy cannot start. This
observation is not about energy after renormalization.

Balanced words are a successful control. Their normalized polynomial is
$1+\alpha+\cdots+\alpha^{K-1}$, whose product with $\alpha-1$ is 1.
Thus their odd norm is 1. The counterexample refutes a uniform supplier,
not every useful multiplicative simplification.
