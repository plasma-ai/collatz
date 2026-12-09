---
name: theory/g2_divergence/L4755_exact_power_repeated_future_bound
title: Exact-power bound for arbitrary repeated future words
desc: A two-logarithm estimate bounds repetitions of any P5 word after an actual prefix, with every prefix and period height charged.
tags: []
sources:
- Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques, J. Number Theory 61 (1996), 311-342, Theorem 3.
id: L4755
statement: |
  Put D={z>=4:v_2(z) in {2,3}} and f_d(z)=(3^d*z+2^d)/2^(d+1).
  Fix an integer a>=6, a=1 modulo 5, such that
  Z_a=7*(3^(3*a+2)-1)/22 belongs to D, and put k=3*a+2.
  For a word w on {2,3} define T_w=sum(d+1), O_w=sum(d), E_empty=0 and
  E_wd=3^d*E_w+2^(T_w+d). Suppose one actual future of Z_a
  begins v u^m, all its block endpoints belonging to D, where
  v may be empty, u is nonempty, and m>=1. Write
  (T_0,O_0,E_0)=(T_v,O_v,E_v), (t,o,E)=(T_u,O_u,E_u),
  Q=3^o-2^t, H=Q*(22*E_0-7*3^O_0)+22*2^T_0*E,
  B=max(10,log(k+O_0+1)), with natural logarithms. Then
  T_0+m*t+1 <= v_2(7*Q*3^(k+O_0)+H)
  <= 252*(O_0+o+4)*B^2. In particular, if v is empty,
  m < 504*max(10,log(k+1))^2.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:41:20Z
updated: 2026-12-09T08:08:24Z
---

# Exact-power bound for arbitrary repeated future words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4755_exact_power_repeated_future_bound/_proof|_proof]]: An invariant interval excludes all dependent targets and controls their heights; ordinary endpoint integrality supplies the precision.

***

**Standing.** Author-recorded proof, tier 0, using the published
Bugeaud--Laurent theorem. No independent examination or Lean warrant is
claimed. This is a partial exclusion, not a proof of the unrestricted
boundary estimate or L528.

The [proof](_proof.md) establishes the interval, multiplicative independence,
height and precision bounds before applying the external theorem. It keeps
one ordinary parameter throughout. The empty-prefix corollary excludes
periodic futures with a growing range of possible period lengths.

The theorem generalizes the repeated single-depth step underlying
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024's constant-run bound]].
It does not bound the number of changes of period. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/periodic_repetition|periodic-past companion]]
retains the original period and coefficient, including dependent exceptions.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/repetition_limits|entropy calculation and nonpower control]]
show why deleting these repetitions supplies neither a full counting bound
nor a power-insensitive theorem.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/evidence/_index|executable evidence]]
checks finite specializations, literal histories and the controls. The
universal proof and the published source are not certified by those checks.

## Roadmap

The stated P5 repetition bound is closed at author standing (tier 0, consuming the published Bugeaud–Laurent two-logarithm theorem; no independent review or Lean formalization). Bounding period changes and obtaining full boundary coverage in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/repetition_limits|the repetition-limits analysis]] remain open.
