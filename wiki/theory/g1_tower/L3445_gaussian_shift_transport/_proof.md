---
name: theory/g1_tower/L3445_gaussian_shift_transport/_proof
desc: Splitting the convergent series and transporting both multiplier evaluations gives the exact shifted-window identity.
tags: []
sources: []
created: 2026-10-26T23:45:00Z
updated: 2026-10-26T23:45:00Z
---

# theory/g1_tower/L3445_gaussian_shift_transport/_proof

***

The quadratic term in the exponent gives dyadic convergence, including after
any fixed integer shift of the summation index. Directly splitting at s gives
F(z,c)=P_s+A_s F(z h^(2s),c h^s), with the signed finite prefix in the
statement. The negative-s identity is the inverse of a positive shift.

The basis at window m and shifted parameters has

    z_s h^(2(m-t))=z h^(2(m+s-t)).

Its q0 prefactor is h^(-s) times the original prefactor at m+s; its q1
prefactor 1/c_s has exactly the same factor. Therefore both polynomial
multipliers, and delta_t, scale by h^(-s). Each pairing U_ij scales by
h^(-2s).

For s>=0, split each original ladder into its degree-below-s prefix and
shifted tail before evaluating at one. A degree-N multiplier times the
prefix has degree at most s+N-1<m+s. It is therefore entirely retained by
the numerator truncation. The pairing's multiplier evaluations agree, so
the two prefix contributions combine to P_s b'. The tail contribution is
A_s a', by the shifted truncation below m. This proves

    (P_s b'+A_s a',b')=h^(-2s)(a,b).

For negative s apply this argument in reverse; both window inequalities
ensure the same truncation condition. Multiplication of a rational pair by
a nonzero rational scalar does not change its primitive normalization with
positive second coordinate. The conclusion therefore includes full evaluated
content and all three primitive pairings. All forms still refer to the one
original bank; no unrelated dyadic or finite positive realizer is introduced.
