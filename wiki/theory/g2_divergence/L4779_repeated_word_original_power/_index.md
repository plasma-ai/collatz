---
name: theory/g2_divergence/L4779_repeated_word_original_power
title: "Original-power bound for arbitrary repeated-word pieces"
desc: "A two-logarithm estimate bounds a literal power future by its repeated-word factorization, charging each period length and the unchanged original exponent."
tags: []
sources:
- "Bugeaud and Laurent, J. Number Theory 61 (1996), Theorem 3."
id: L4779
statement: |
  Let N>=20 be an ordinary integer congruent to 20 modulo 30 with
  v_2(N) in {1,2}. Put Z_N=7(3^N-1)/22 and
  D={z>=4:v_2(z) in {2,3}}. Suppose a literal word w from Z_N under
  f_d(z)=(3^d*z+2^d)/2^(d+1) has every departure and endpoint in D,
  and w=u_1^(n_1)...u_R^(n_R), where R>=1, each u_i is a nonempty
  word over {2,3}, and each n_i>=1. Let t_i=sum_(d in u_i)(d+1),
  T=sum_i n_i*t_i, B=301(log(N+1)+10)^2, with natural logarithm,
  and C=max_i(t_i+5). Then
  T<=(B-1)*sum_(i=1)^R B^(R-i)*(t_i+5), and T+C<=C*B^R.
  In particular, if w encodes m macros, each 23 or 32, and D_ell
  counts differences between code letters j and j-ell for ell<=j<m,
  then for every integer ell>=1,
  7m<=(7ell+5)*(B^(D_ell+1)-1)+7(ell-1).
  Thus fixed ell and bounded D_ell give T=o(N) as N tends to infinity.
  The published Bugeaud-Laurent two-logarithm theorem is the external
  premise; every period length and the original N are retained.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:27:54Z
---

# Original-power bound for arbitrary repeated-word pieces

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4779_repeated_word_original_power/_proof|_proof]]: Invariant reverse centres keep the same original power through repeated words; the published valuation bound charges preceding time and each new period.

***

**Standing.** Author-recorded proof, tier 0, using the published
Bugeaud-Laurent theorem. Its source statement is checked in the
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|library interface supplying the valuation bound]];
its published proof is not reconstructed here. The finite evidence
checks the application algebra and literal hypotheses, not that theorem.

Periods may vary with N, need not be primitive, and need not have equal
counts or belong to a fixed alphabet. The displayed weighted sum pays
their lengths separately. Every cut belongs to the same ordinary Z_N.

## Roadmap

The stated restricted bound is proved at author level. It supplies no
uniform upper bound on R or on the period lengths. Taking w itself as
one period costs C=T+5 and gives no exclusion. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/_index|remaining construction seeks a global price beyond this repeated multiplication by B]].
The [[theory/g2_divergence/L4780_uniform_macro_price/_index|uniform macro price D12]]
and W6 remain open, as do general boundary sources and unrestricted H2.

[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024 gives the corresponding bound for constant-depth runs]].
The present factorization can have fewer pieces, for example one
piece (32)^n despite arbitrarily many constant-depth runs.

## How to verify

Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/evidence/_index|shared exact evidence, including fixed original powers and both nonpowers]].
The evidence page gives the full command and the finite scope.
