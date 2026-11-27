---
name: theory/g0_cycles/L12284_component_forcing_lattice/_proof
desc: "A component-relative forcing gives complete native feasibility and nonvanishing."
tags: []
sources: []
created: 2026-10-29T14:40:00Z
updated: 2026-10-29T14:40:00Z
---

# theory/g0_cycles/L12284_component_forcing_lattice/_proof

Write R_p=R tensor Z_p. The source denominators divide D and are
prime to 2 and mu, so gamma belongs to R_2 and R_mu. Since h is
irreducible and lambda(gamma)=s_i is nonzero, gamma is nonzero in
the field. Its multiplication matrix is invertible over Q_mu;
thus gamma*R_mu is an open full lattice in R_mu.

Necessity follows from lambda(gamma-P)=s_i. For sufficiency choose
U_2 in I_2 with lambda(U_2)=s_i. Then P_2=gamma-U_2 lies in the
2-adic extension of G=ker(lambda:R -> Z). This integer kernel is
saturated and free. Dividing the row coefficients by their gcd makes
it primitive without changing G, so its 2-adic extension equals the
2-adic kernel. Choose a free integer basis of G.

Choose n with 2^n R_2 contained in I_2 and m with mu^m R_mu
contained in gamma*R_mu. CRT on the basis coordinates supplies an
integer P in G matching P_2 modulo 2^n G_2 and zero modulo mu^m G_mu.
Then gamma-P belongs to I_2 and P belongs to gamma*R_mu, giving
(gamma-P)/gamma in R_mu. This proves sufficiency. Intersecting these
finite congruences in G gives the complete affine solution lattice.

The fixed value lambda(U)=s_i proves U nonzero. Its field norm is
therefore nonzero. The binary lower bound is the specified property
of I_2. At mu write U=gamma*v with v in R_mu; its multiplication
matrix has integral determinant, so v_mu N(U)>=v_mu N(gamma).

For a basis H_2 of I_2, lambda(I_2) is generated over Z_2 by the
entries of lambda*H_2. Their minimum valuation gives an exact
feasibility test. It supplies no strict real height estimate.
