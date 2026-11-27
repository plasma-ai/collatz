---
name: theory/spine_potential/L8940_finite_green_polynomial_failures/_proof
desc: "Proof of L8940: Exact source-row counterexamples to specific finite Green-polynomial potentials."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:32:25Z
---

# theory/spine_potential/L8940_finite_green_polynomial_failures/_proof

***

Use [[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|L8933's exact source expansion]].
The evidence retains fourteen finite row certificates. Each names a
depth N, endpoint y, distinct positive source integers m, their actual
ordinary times t and odd counts o after N renewals, and nonnegative
integers ell_m on a denominator d=2^32. The checker reconstructs every
orbit and verifies

```text
(ell_m/d)^4 <= (3^o/2^t)
     2^(4v_3(m+1)-4v_3(y+1)) [(y+1)/(m+1)]^5,
sum_m ell_m > d.                                       (1)
```

Consequently the named finite source subset already contributes more
than v(y). Nonnegativity includes all omitted sources. The exterior
certificates have y>=3 and sources m>=3; the closed core cannot lie
on any such path. The checker requires exactly the full and exterior
depth sets in the statement.

Three small examples describe the relevant failure modes:

| Depth and endpoint | Sources | Lower row ratio |
| --- | --- | --- |
| N=12, y=2308 | 63422, 42281 | 7197083902/4294967296 |
| N=14, y=2308 | 18 retained sources | 4360934103/4294967296 |
| N=16, y=2 | 2,8,3,4 | 4602263911/4294967296 |

For u=c sum_(i=0)^(N-1)P^i v, c>0, subtraction gives
u-Pu=c(v-P^N v) whenever u is pointwise finite. At a certified endpoint
this is negative, so u>=v+Pu is impossible. If u is not finite, it
already fails the stated finite-potential requirement.

The result does not cover every N, and the full-P failure at N=16 is
inside the core. A separate
[[theory/spine_potential/L8936_nonstrict_exterior_comparison/_index|single-source certificate refutes the depth-16 exterior comparison]].
Neither collection refutes arbitrary source-dependent potentials or fixed-v
Green summability.
