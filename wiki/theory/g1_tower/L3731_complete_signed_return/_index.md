---
name: theory/g1_tower/L3731_complete_signed_return
title: Complete signed return correction with summable error
desc: Exact full-cost factorization, a shorter-block phase radius, and a Gaussian representation isolate the cumulative source estimate without losing normalization or endpoint rows.
tags: []
sources: []
id: L3731
statement: |
  Let F=sum_(t<N)s^t u^x_t, B=sum_(N<=t<M)s^t u^x_t for one
  integer sequence, 1<=N<M, and let M_k=integral log(1+|F_k|^2).
  Put W=1+|F|^2, C=B conjugate(F),
  A=W+|B|^2, D=(A+sqrt(A^2-4|C|^2))/2, r=C/D, m=min(N,M-N),
  Q=integral log(D/W), S=-2 integral log|1+r|. Then D>=W,
  M_M-M_N=Q-S, Q>=0, and |r|<=rho_m=m/(sqrt(1+m^2)+1).
  The signed series S_J=2 Re sum_(j=1)^J integral(-r)^j/j has
  error at most 2rho_m^(J+1)/((J+1)(1-rho_m)). At successive cuts,
  choose 0<epsilon_i<=1 with summable total and
  J_i=ceil((m_i+1)log(2(m_i+1)/epsilon_i)). The updates
  U_(i+1)=U_i+Q_i-S_(i,J_i)+epsilon_i, U_0>=M_(N_0),
  give H_i=exp(U_i/2)/G_(N_i), where G is the positive-at-zero
  time outer factor, with complete energy exp(U_i), nonnegative
  logarithmic normalization, and
  0<=U_i-M_(N_i)<=U_0-M_(N_0)+2sum_(j<i)epsilon_j.
  Moreover S=integral_0^infinity exp(-t)K(t)dt/t, where K is the
  difference of the actual and independent-return-phase heat kernels;
  |K(t)|<=min(1,M^4 t^2). These identities charge all original rows.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# Complete signed return correction with summable error

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3731_complete_signed_return/_proof|_proof]]: Full relative-phase factorization, summable Taylor and heat tails, and explicit outer ratios preserve every coefficient of a return.

[[theory/g1_tower/L3731_complete_signed_return/phase_symmetry|phase_symmetry]]: Internal exponent lattices filter the fully weighted phase series, but a mixed ternary prefix with repeated adjacent parity has trivial rotation symmetry.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
elementary factorization and integration argument. It includes an explicit
outer-factor correction and both error tails. The
[phase-symmetry calculation](phase_symmetry.md) describes a possible
simplification and proves why it disappears on late mixed ternary prefixes.

Every graph in a cut family uses one integer sequence; in an orbit
application this is one ordinary source. The finite identities hold for
both toll signs and for odd multipliers a>=3. They supply no special
ternary lower bound on S. The correction may have Laurent spatial
coefficients: its normalization is the logarithmic mean of the time-zero
row, not the value at the bidisk origin.

All integrals use normalized Haar measure in (s,u). Complete energy
means ||H||_2^2+||HF||_2^2, and logarithmic normalization means
integral_u log|H(0,u)|. The heat contrast is defined explicitly in
the proof by averaging an independent circle phase on B alone.

## Roadmap

The identities and summable-error construction are closed. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/signed_returns|cumulative return argument]]
needs a bounded cofinal subsequence of sum_i(Q_i-S_(i,J_i)) on one
actual H1 source. Finite local signs do not provide that bound.
