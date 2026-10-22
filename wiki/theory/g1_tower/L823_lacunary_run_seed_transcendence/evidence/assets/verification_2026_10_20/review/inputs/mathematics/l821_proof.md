[cut]

Use the matrix and word conventions of
[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_index|L821]].
Let ell be a positive left Perron eigenvector. Primitivity gives

```text
S^j q_0 = c rho^j v+o(rho^j),
c=(ell^t q_0)/(ell^t v)>0.
```

Since a^t v>0, `N_j=c(a^t v)rho^j+o(rho^j)`. The literal
block starts are

```text
r_j=sum_(i<j)(d_i+g_i)=N_j-N_0.
```

They therefore satisfy `r_(j+1)/r_j -> rho>1`. Choose any
eta with 1<eta<rho. For all sufficiently large j,
`r_(j+1)>=eta r_j`, which is exactly
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823's
lacunarity hypothesis]] with h=1. Both run lengths and gaps are
positive by the card's assumptions, and the seed conventions agree
literally. L823 proves transcendence of nu(w) and every finite
prefix extension.

If the matrix description starts only after finitely many blocks,
apply this argument to that tail and use L823's rational affine
prefix identity. Neither invertibility of S nor irreducibility
of its characteristic polynomial is used. The Perron projection
of the gap stream need not be positive, so bounded positive gaps
remain allowed.

[cut]
