---
name: theory/g2_divergence/L10292_lexicographic_density_optimizer/_proof
title: "Lexicographic optimizer and complete density refund: argument"
desc: "Two explicit outer factors attain exp of the full logarithmic mass, and give the exact signed refund for an original window."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T19:50:00Z
---

# Lexicographic optimizer and complete density refund: argument

***

Write ell=log b, m(u)=integral_s ell and W=integral_u m. The real smooth
function ell has time Fourier coefficients ell_hat_k(u). Construct

    p(s,u)=exp(-sum_(k>=1)ell_hat_k(u)s^k),
    a(u)=exp(-sum_(d>=1)m_hat_d u^d),
    H_b(s,u)=a(u)p(s,u).                                (1)

The series can equivalently be defined radially in the disks. The boundary
identities are

    p(0,u)=1, |p|^2 b=exp m,
    a(0)=1, |a|^2=exp(W-m),
    b|H_b|^2=exp W.                                    (2)

Positive lower and finite upper bounds on b give bounded boundary values
for p,a and their reciprocals. Positive time coefficients may have any
spatial sign, and the time-zero coefficient a is analytic in u. Thus H_b
belongs to H_S with constant 1. Rectangular Fejer approximants retain this
support and constant and converge in b-weighted L2.

For a finite S-polynomial h, Jensen in time gives
integral_s log|h|>=log|h_0(u)|; Jensen in space gives
integral_u log|h_0|>=0. Hence

    integral b|h|^2 >= exp(integral log b+2 integral log|h|)>=exp W.

Density extends the bound to H_S, while (2) attains it. Strict positivity
of b makes the minimum unique. This also gives orthogonality:

    integral b conjugate(H_b) v=0

for all v in H_S of Fourier constant zero. Apply it to v=H_A-H_B for b_B.
Pythagoras in the b_B norm gives

    integral b_B|H_A|^2=E*_B+integral b_B|H_A-H_B|^2.    (3)

By (2), the left side is E*_A integral r. Also
E*_B/E*_A=exp(integral log r). These facts prove the refund and update
formulas. Finally, subtracting h(exp(integral log r)) from integral h(r)
cancels the logarithmic terms and gives exactly integral r-exp(integral
log r). This is the entire curvature, not a selected lower payment.

[[theory/g2_divergence/L10289_original_density_variation/_index|L10289
expresses this h as C+D-a and records the obstructions to discarding D
or assigning a sign to a]]. The exact refund keeps all original density
cross terms and both endpoints. Jensen makes the refund nonnegative but
does not bound its unpaid cumulative residual.

For the original source 1 cycle, (1-s^2)F_N and (1-s^2)D_N have at most
four unit coefficients each. For N>=2 each squared norm is 4, and
||1-s^2||^2=2, so the total comparison energy is 10 (it is 6 for N=1).
Consequently E*_N<=10 throughout this entire cycle. For the positive
3x-1 cycle at 5, the analogous period-three filter gives E*_N<=14.
These are all-time cycle controls. The optimizer formulas themselves
apply equally to the five map and contain no arithmetic exclusion.
