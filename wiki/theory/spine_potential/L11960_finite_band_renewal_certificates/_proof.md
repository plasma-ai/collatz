---
name: theory/spine_potential/L11960_finite_band_renewal_certificates/_proof
desc: "Complete author argument for L11960 at its stated scope."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# theory/spine_potential/L11960_finite_band_renewal_certificates/_proof

***

All computations below retain every original source, with integer orbit
states and odd counts. For n/d>0, compute r using two integer square
roots, then verify

```text
r^4 d <= n 2^320 < (r+1)^4 d.
```

This bounds (n/d)^(1/4) between r/2^80 and (r+1)/2^80.
Every asserted inequality is checked on rational enclosures, not on
the floating values used to display their size.

For Base(8), enumerate 1<=E<512 until its first visit to 1. The largest
arrival times in bands 0 through 8 are
0,5,11,13,70,71,75,81,91. For each band certify every moment through
one beyond its latest arrival, with upper fourth-root bounds for
3^o/2^t. Each upper mean is at most 9/8. At and after the boundary
every source is in {1,2}, and both possible phases satisfy
lambda_(t+2)^q=(3/4)^q lambda_t^q. The last two checked rows therefore
pay every later time, without killing any cycle tail.

For FF(9,9/8), form the exact horizon images and all destination bands
0,2,3,4,5,6,7,8,9,10,11,12,13,15. They contain 49,149 comparison
sources. With z=3^(1/4), cancel the common factors in the two laws of
L11963. At future s the left polynomial is

```text
L_s(z)=sum_(E in B_9) z^o_(9+s)(E),
R_s(z)=sum_J 2^(-J) C_J(z) sum_(y in B_J)z^o_s(y),
C_J(z)=sum_(E in B_9, J(Y_E)=J)z^o_9(E).
```

Certify 8 L_s<=9 R_s for every s=0,...,103. At s=103 group each
polynomial by its actual endpoint and certify the same inequality at
every endpoint with nonzero left mass; all other right atoms remain
nonnegative. The left endpoints are 1 and 2. Their ratio upper bounds
are below 1.010611 and 1.007624, respectively. The largest scalar ratio
in the window is below 1.109590, at s=28. This gives
P^103 mu_9<=(9/8)P^103 nu_9 pointwise. The positive-operator boundary
lemma L11963 pays all later s, regardless of whether all comparison
sources have reached a cycle. An additional radical enclosure proves
(9/8)kappa^9<9/10.

For the delayed resets, at H=K+b form the exact endpoint mass of
P^H beta_K. In each destination band J, its least constant-density
cover has coefficient 2^J times its largest atom. Enclose each atom
from above and sum those coefficients. The results are:

| K | b | H | reset-cost upper bound | largest image | original images outside {1,2} |
|---|---|---|---|---|---|
| 9 | 84 | 93 | 0.697966 | 433 | 6 |
| 12 | 100 | 112 | 0.751995 | 3349 | 136 |
| 14 | 127 | 141 | 0.875675 | 3644 | 182 |

Every preceding u_t(K), including H, has upper enclosure at most 9/8.
L11965 explains why these cover coefficients pay the full subsequent
future. For K=9 every destination has J<=8, so the already-proved base
bounds the complete later moment by (9/10)(9/8). Together with its
finite window this proves Base(9). For the other rows no general
uniform descent or band theorem is inferred.

The evidence entry point recomputes all integer states, root intervals,
finite rows and positive boundaries. Checks remain active under Python
optimization. These are finite certificates with proved tail accounting,
at author standing; they do not certify L11958 or L11968.

**Verification record.** Complete author argument, tier 0. [[research/spine_potential/late_source_green/band_renewal/evidence/_index|The evidence scope]] distinguishes exact finite certificates from floating diagnostics. Neither supplies independent standing or proves an open uniform supplier.
