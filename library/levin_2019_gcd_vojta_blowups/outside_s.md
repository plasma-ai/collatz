---
name: levin_2019_gcd_vojta_blowups/outside_s
desc: |
  Theorem 3.2 bounds the gcd away from S for two coprime
  polynomials evaluated at S-units.
tags: []
sources: []
created: 2026-12-16T20:32:28Z
updated: 2026-12-16T20:32:28Z
---

# levin_2019_gcd_vojta_blowups/outside_s

[[levin_2019_gcd_vojta_blowups/_index|..]]

***

## Gcd outside a finite set of places

Aaron Levin, *Greatest common divisors and Vojta's conjecture for
blowups of algebraic tori*, Invent. Math. 215 (2019), 493 to 533,
[doi:10.1007/s00222-018-0831-z](https://doi.org/10.1007/s00222-018-0831-z).
Theorem 3.2, p. 513. Conventions from Section 2.3, p. 508.

Let $k$ be a number field and $S$ a finite set of places containing
the archimedean ones. Fix coprime $F,G$ in $k[X_1,\ldots,X_n]$.
For each $\varepsilon>0$ there is a finite union of translates of
proper algebraic subgroups of the coordinate torus outside which
every tuple $u$ of $S$-units satisfies
$$
 \sum_{v\notin S}\max\{0,-\log\max(|F(u)|_v,|G(u)|_v)\}
 <\varepsilon\max_i h(u_i).
$$
Here $h$ is absolute logarithmic height with the place
normalizations of the paper. Over the rationals use
$|p|_p=1/p$ and $h(A/B)=\log\max(|A|,|B|)$ for a reduced
fraction. This outside-$S$ assertion allows both polynomials
to vanish at the origin.

[[../wiki/theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof|L14023, Section 1]]
uses $k=\mathbb Q$, $S=\{\infty,2,3\}$ and the coprime pair
left after removing a common polynomial on each translate.
For coefficients integral away from $S$, the left side sums
the smaller of the two valuations times $\log p$ over $p>3$.

**Read status.** Claims checked against the printed statement
and conventions. The proof on pp. 514 to 517 is unverified here.
