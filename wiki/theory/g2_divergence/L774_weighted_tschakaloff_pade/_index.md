---
name: theory/g2_divergence/L774_weighted_tschakaloff_pade
title: Weighted Tschakaloff forms at 512/729
desc: |
  L774: explicit integer Padé polynomials for cumulative-event weights
  at 512/729 have order 2n+1, controlled coefficient height, and an
  exact nonzero 2-adic remainder. Their quadratic valuation margin
  proves irrationality for every stated parameter pair. Author tier 0.
tags: []
sources: []
id: L774
statement: |
  Put x=512/729. For integers m,p>=1 let q=x^m, u=(2/3)x^p,
  T_q(Y)=sum_{ell>=0} q^{ell(ell-1)/2}Y^ell, and F_w(Z)=T_q(uZ).
  For every integer n>=1 define
  Q_n(Y)=sum_{k=0}^n (-1)^k [n;k]_q q^{kn}Y^k,
  where [n;k]_q is the Gaussian binomial, and let P_n be the
  degree-n truncation of Q_n T_q. Set D_n=mn^2+pn,
  Lambda_n=3^n 729^{D_n}, Qhat_n(Z)=Lambda_n Q_n(uZ), and
  Phat_n(Z)=Lambda_n P_n(uZ). Then Qhat_n,Phat_n are integer
  polynomials of degree at most n, Qhat_n F_w-Phat_n has exact
  formal order 2n+1, and their coefficient l1 norms are less than
  1024 Lambda_n and 2048 Lambda_n, respectively. Lambda_n is odd
  and Qhat_n(1) is odd. With evaluation in Q_2,
  v_2(Qhat_n(1)T_q(u)-Phat_n(1))
  =V_n=9mn(3n+1)/2+(1+9p)(2n+1)<infinity.
  Moreover log_2 Lambda_n<10D_n+2n and
  V_n-(10D_n+2n)=(7m/2)n^2+(9m/2+8p)n+9p+1.
  Consequently T_q(u) is irrational in Q_2 for every m,p>=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-20T19:40:53Z
updated: 2026-10-20T19:40:53Z
---

# Weighted Tschakaloff forms at 512/729

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L774_weighted_tschakaloff_pade/_proof|_proof]]: A finite q-binomial identity gives the order and exact remainder;
polynomial degree accounting clears every denominator, and a
positive quadratic valuation margin excludes rational values.

***

**Standing.** An author-recorded proof by Plasma AI, tier 0. The
polynomial identity, denominator clearing, coefficient bounds, and
remainder valuation are proved together in [_proof.md](_proof.md).
There is no independent verification or Lean warrant.

The extra weight `2/3` is part of the evaluation point. In particular,
the clearing multiplier needs `3^n` as well as `729^{D_n}`. The formal
variable `Z` counts events; it does not count the positions of an
unweighted sign source. These forms supply the arithmetic input for
[[theory/g2_divergence/L775_quadratic_event_block_exclusion/_index|the
varying-composition 222/322 exclusion]].

**Provenance.** This is a specialization and elementary adaptation of the
classical Tschakaloff–Szász Padé construction, whose finite algebra is
recorded in
[[../library/zudilin_2005_tschakaloff_irrationality/displays_3_10|Zudilin's
displays (3)–(10)]]. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady-drift
lead's Lemma TQ]] uses the same pair at different parameters. Its
irrationality theorem is not invoked with changed parameters: the proof
here supplies the required bounds. No external theorem or other claim
is a premise.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/evidence/_index|exact
weighted-relation evidence]]. Its finite checks corroborate the formulas
and include a falsifying wrong-exponent control; the displayed argument
proves the unbounded-level conclusion.

## Roadmap

The stated arithmetic package is complete at author standing. Its
application to a specific varying-composition class is L775. Uniform
selection for arbitrary cumulative weights remains a separate problem.
