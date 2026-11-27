---
name: theory/g2_divergence/L10290_true_weight_transport_identity/_proof
title: "True-weight transported integration by parts: argument"
desc: "An exact native reset identity for the complete original density, with a bounded endpoint and all logarithmic curvature retained."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T19:50:00Z
---

# True-weight transported integration by parts: argument

***

All inner products are <f,g>=integral conjugate(f) dot g. The spatial
exponents in the reset may be negative Fourier indices; only the actual
orbit is required to consist of positive integers. Write

    R(E(s,u^2)+u O(s,u^2))=s[E(s,u)+u^((a+c)/2)O(s,u^a)].

The parity split is orthogonal and each covering map is an L2 isometry,
so R is bounded with norm at most sqrt(2). Its adjoint exists on L2.
For the one fixed source v=(u^n,1), every original row gives

    Z_(j+1)=P Z_j+v=Z_j+delta_j,
    delta_j=s^j(u^(x_j),1), |delta_j|^2=2.                 (1)

Expansion of b_(j+1)-b_j, followed by log r=r-1-h(r), gives

    W_(j+1)-W_j=T_j+2 Re<w_j,v>+E_j-H_j.                (2)

To transport the weight and numerator jointly, insert
v=Z_(j+1)-P Z_j and shift the first finite sum:

    2 Re sum_(j<N)<w_j,v>=B_N-sum_(1<=j<N)Q_j.          (3)

There is no initial contribution because Z_0=0. Summing (2) proves the
statement. Since Z_N=Z_(N-1)+delta_(N-1), pointwise

    2 Re(conjugate(Z) dot (Z+delta))/(1+|Z|^2)
      =2|Z|^2/(1+|Z|^2)+2 Re(conjugate(Z) dot delta)/(1+|Z|^2),

and |Z|/(1+|Z|^2)<=1/2, the second summand is between -sqrt(2) and
sqrt(2), while the first is between 0 and 2. This proves the endpoint bound.

For positive b,b', let r=b'/b, h(r)=r-1-log r and

    C=(b-1)(b'^(-1/2)-b^(-1/2))^2,
    D=sqrt r+1/sqrt r-2+(b'^(-1/2)-b^(-1/2))^2,
    a(r)=1/r-r+sqrt r-1/sqrt r+log r.

[[theory/g2_divergence/L10289_original_density_variation/_index|L10289
supplies h=C+D-a and the fixed-cycle obstructions to dropping its terms]].
The H_j in (2) and (3) is the integral of this entire expression. Neither
joining, reinsertion, old-row variation nor either endpoint is omitted.

For j>=1 there is also the algebraic identity

    T_j-Q_j=-2 Re<w_j-w_(j-1),Z_j>.                     (4)

Thus formal cancellation of P is not an arithmetic bound: its actual orbit
still enters both fields. For general A_(j+1)=P_j A_j+S_j the same argument is

    sum_(j<J)<w_j,S_j>=<w_(J-1),A_J>-<P_0* w_0,A_0>
       -sum_(1<=j<J)<P_j* w_j-w_(j-1),A_j>.             (5)

In particular a vanishing selected incoming row does not remove the final
sum. Transporting a numerator and then substituting a new scalar weight is
not (5). For a ternary reset, if w=w_e(u^2)+u w_o(u^2),
F=E(u^2)+u O(u^2), and tilde_w is the proposed new scalar weight, the
missing commutator is exactly

    R(wF)-tilde_w RF
      =s[(w_e(u)-tilde_w(u))E(u)+u w_o(u)O(u)
          +u^2(w_e(u^3)-tilde_w(u))O(u^3)
          +u^2 w_o(u^3)E(u^3)].                         (6)

The polynomial identity extends to the inverse-density weight by L2
approximation; F is bounded and R is bounded. No sign is assigned to (6).
The formulas also hold natively for the signed and five-map controls;
they therefore cannot themselves be the missing ternary mass estimate.
