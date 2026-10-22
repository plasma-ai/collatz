---
name: theory/g1_tower/L821_primitive_matrix_seed_transcendence/_proof
desc: |
  Perron growth of literal block starts verifies L823's lacunarity
  hypothesis and gives seed transcendence for the whole stated
  primitive-matrix class, with finite prefixes restored exactly.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T06:09:00Z
---

# theory/g1_tower/L821_primitive_matrix_seed_transcendence/_proof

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

This proof has a whole-conclusion independent review and passing grade
through L823, accepted first at tier 1 under its explicit correction
condition. The [[theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/_index|shared
record]] retains the published source, exact subject and qualifications.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_matrix_transcendence|signed-carrier
account]] retains the bounded-gap, singular and outside-cone examples,
and an alternative coset argument conditional on (CZ-unit).
That alternative does not discharge its premise and is not needed here.
