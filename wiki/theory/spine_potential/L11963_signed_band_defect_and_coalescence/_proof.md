---
name: theory/spine_potential/L11963_signed_band_defect_and_coalescence/_proof
desc: "Complete author argument for L11963 at its stated scope."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# theory/spine_potential/L11963_signed_band_defect_and_coalescence/_proof

***

The first-K-step binomial law proves that mu_K and nu_K are
probabilities. They do not depend on future s. Each original E keeps
its original horizon mass; nu_K is the explicit comparison law,
not a replacement of an original source.

The two sides of FF, after cancelling their common positive factor,
are <mu_K,lambda_s^q> and A<nu_K,lambda_s^q>. Since
lambda_s(x)^q=kappa^s f_s(x), Fourier inversion gives their difference
as kappa^s sum_k phi_s(k)(H_(K,s)(k)-A V_(K,s)(k)). The zero mode
equals 1-A, proving the signed identity. A band J>=s is uniform
modulo 2^s; a band J<s contributes its entire finite interval
transform. No short destination or later tail is omitted.

For the finite boundary, apply the positive operator P_q^(s-b) to
P_q^b mu_K<=A P_q^b nu_K and pair with 1. This proves all s>=b.
The separate finite rows s<b are necessary. Positivity keeps all
comparison mass, including sources outside cycles at the boundary.

Initially mu_K is absolutely continuous with respect to nu_K: each
mu atom belongs to a band included positively in nu_K. At any target
y, the next ratio is a positive weighted average of ratios at its
actual predecessors. Hence R_(b+1)<=R_b. The inverse branches are
2y and, only if y=2 mod 3, (2y-1)/3. Forward integer transport
implements these same guards.

The support of nu_K is finite. On it put x~y if T^b(x)=T^b(y) for
some common b. The partitions by equal images coarsen and stabilize:
there are only finitely many pairs, and each pair that ever merges
has a finite first merger time. Take the largest of those times.
After this boundary the same classes persist, whether or not their
common trajectories are periodic. For a reference x_C in class C,
the difference d_C(x)=o_b(x)-o_b(x_C) is then constant in b. Cancelling
the common multiplier of each class yields its ratio

```text
R_C = [sum_(x in C) mu_K(x) z^d_C(x)]
      /[sum_(x in C) nu_K(x) z^d_C(x)].                    (CLASS)
```

Thus R_b is eventually max_C R_C. This provides no bound on the last
merger time or the class ratios, and does not pay the preceding scalar
window. A uniform construction controlling both is still open.

**Verification record.** Complete author argument, tier 0. [[research/spine_potential/late_source_green/band_renewal/evidence/_index|The evidence scope]] distinguishes exact finite certificates from floating diagnostics. Neither supplies independent standing or proves an open uniform supplier.
