---
name: theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_proof
desc: "Unrolling both modes gives the exact charge; zero charge would force a return to an original odd value in half the primitive period."
tags: []
sources: []
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T12:05:14Z
---

# theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_proof

***

All coordinates in this proof are at the actual forcing d. Write
b_i=d(2^ell_i-2^r_i) for the U forcing. Then
$$2^{\alpha_i}U_{i+1}=3U_i+b_i,\qquad U_t=-U_0.$$
For any interval [k,k'), telescoping after multiplication by
2^A_i/3^i gives
$$\sum_{i=k}^{k'-1}c_i b_i
 =3^t(\widehat U_{k'}-\widehat U_k).$$

Unrolling the target recurrence gives
2^a R_t=3^t R_0+dN, so the unique rational periodic target for q
has R_0=dN/D. Set W=S-2R. Its forcing is
d(1+2^H_i-2^(q_i+1))=d sigma_i(2^H_i-1)=-epsilon_i b_i,
where epsilon_i=sigma_i*s_i. Since sum c_i b_i=-M U_0,
with M=2^a+3^t, unrolling W yields
$$D W_0=M U_0+2\cdot3^t
       \sum_{[k,k')\subset J}(\widehat U_{k'}-\widehat U_k).$$
Use dN=D R_0=D(S_0-W_0)/2 and
(D S_0-M U_0)/2=D Q_0-3^t U_0 to obtain
$$dN=D Q_0-3^t\Phi_d.$$
When H_i=0 the forcing b_i vanishes, so the choice of sign there
does not change the interval sum.

Suppose Phi_d=0. Then R_0=Q_0. Put
y_i=R_i/2^q_i. Cyclic reconstruction gives
y_0=d rho(v)/D and the corresponding rotated formulas. Each numerator
and denominator is odd, so every y_i has 2-adic valuation zero.
Consequently R_0 has valuation q_0, whereas Q_0=2^r_0 x_t has
valuation r_0. Thus q_0=r_0 and y_0=x_t.

The target equations give the exact accelerated valuations v_i,
because every y_(i+1) has valuation zero. The source and target
therefore follow the same deterministic rational 3x+d map from x_t.
The target returns after t steps. The source has primitive period
2t, a contradiction. This argument does not need ordinary integrality.

If the source is ordinary, every U_k is an integer. Each term
3^t Uhat_k=3^(t-k)2^A_k U_k, including k=t, is integral.
Thus I=3^t Phi_d is integral. Since Q_0 is integral, the exact
identity makes D|dN equivalent to D|I. The preceding argument
shows I is nonzero.

For J=[0,k), Phi_d=Uhat_k. For an internal interval [k,k'),
the expression is instead U_0+Uhat_k'-Uhat_k. A rotation must
also preserve the changed seam; it cannot simply discard U_0
or either endpoint. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_sources|forcing-2617 witness]]
has D|I while D does not divide U_8. It tests this distinction
on a complete ordinary source and target.
