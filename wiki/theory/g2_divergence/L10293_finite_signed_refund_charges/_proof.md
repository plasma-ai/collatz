---
name: theory/g2_divergence/L10293_finite_signed_refund_charges/_proof
title: "Finite signed refunds with summable approximation charges: argument"
desc: "Exact rational Fourier conjugate gradients construct valid logarithmic charges with certified summable slack; their boundedness remains an arithmetic question."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T19:50:00Z
---

# Finite signed refunds with summable approximation charges: argument

***

Let S and S+ be the semigroup and its nonconstant part from
[[theory/g2_divergence/L10292_lexicographic_density_optimizer/_index|L10292,
which supplies the normalized optimum E*_N=exp W_N]]. On the constant-zero
space define D=P_+ M_(b_N), r=P_+ b_N and C_N=2N+1. Because
1<=b_N<=M=1+2N^2,

    I<=D<=M I,
    E_N(1+z)=C_N+2 Re<r,z>+<z,Dz>.                     (1)

The unique minimizer is z*=-D^(-1)r. Starting with h_old=1+z_old,
let g=P_+(b_N h_old) and p=-g. At a nonzero residual, perform the usual
exact conjugate-gradient step

    alpha=||g||^2/<p,Dp>,
    h_new=h+alpha p,
    g_new=g+alpha Dp,
    p_new=-g_new+(||g_new||^2/||g||^2)p.                (2)

All Fourier coefficients of b_N are integers. Projection, finite
convolution and these rational operations preserve finite rational
support. Positive-time spatial signs are retained. From h=1, the time
degree after k iterations is at most k(N-1) and the absolute spatial
degree at most k(max x_t-min x_t). No finite support is imposed on D itself.

For completeness, the conjugate-gradient orthogonality in (2) gives
<g,p>=-||g||^2 and D-conjugate search directions. The k-th iterate minimizes
the quadratic over its k-step Krylov space. Its energy error is the
D-norm squared of z_k-z*. A degree-k polynomial q with q(0)=1 changes
that error to q(D)(z_old-z*) within this space. The Chebyshev polynomial
rescaled from [1,M] has sup norm at most 2 rho^k, where
rho=(sqrt M-1)/(sqrt M+1). Therefore

    E_N(h_k)-E*_N<=4 E_N(h_old) rho^(2k).               (3)

This proof uses only polynomials in the bounded positive operator D,
so it applies without a finite-dimensional truncation. Since sqrt M<=2N,
rho<=r_N=(2N-1)/(2N+1)<1. For rational delta>0 the stopping comparison

    4 E_N(h_old) r_N^(2k)<=delta                        (4)

is exact and holds for a finite k. A zero residual gives the optimum
before this certificate is needed. No feasible large-N cost is promised.

Expanding (2), with <g,p>=-||g||^2, proves the exact nonnegative refund

    E_N(h)-E_N(h_new)=||g||^4/<p,Dp>.                   (5)

At a window A<B start from the stored h_A. Every old row, the D channel,
head reinsertion and both endpoints enter the same b_B. Thus

    E_B(h_B)-E_A(h_A)
      =[E_B(h_A)-E_A(h_A)]-sum_refits ||g||^4/<p,D_Bp>. (6)

This is a calculated signed correction, not a renamed unknown increment.

At cut N_j enforce (4) with delta_j=2^(-j-2), starting from the stored
previous predictor (or 1 for j=0). Since E*_N>=1,

    0<=sigma_j=log A_j-W_(N_j)<=delta_j.

Consequently Delta W=log(A_(j+1)/A_j)+sigma_j-sigma_(j+1)
<=log(A_(j+1)/A_j)+delta_j. Summing and using sum_j delta_j=1/2 proves
the charge statement. The log ratio can be evaluated from the exact
energies or from (6); neither unknown W nor an unknown optimizer is an
input to the finite construction.

The generic estimate is only A_j<=2N_j+1+delta_j. Uniform boundedness
of A_j is equivalent to boundedness of E* on these cuts, not a consequence
of (6). On the entire source 1 cycle, L10292 gives A_j<=10+delta_j,
so the constructed charges do have bounded partial sums there. The
period-three positive signed cycle has the analogous bound 14+delta_j.

The exact small tests use two to four steps and verify (1), (2), (5) and
(6) with rational coefficients. They are not claimed to attain the small
tolerances in (4); their role is to check the finite calculation, while
(3) and (4) prove termination of the theoretical construction.
