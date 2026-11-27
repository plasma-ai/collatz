---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank
title: A signed terminal bank for the exact P5 boundary family
desc: The arbitrary-switch estimate remains open; exact denominator growth and fixed-integer countermodels identify what a power-specific repair must add.
tags: []
sources: []
created: 2026-10-26T06:13:25Z
updated: 2026-10-26T06:13:25Z
---

# A signed terminal bank for the exact P5 boundary family

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/controls|controls]]: The signed bank transports to odd affine maps, but the depth-two negative-offset cycle and the positive five-map lattice block an automatic conclusion.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/_index|evidence/]]: A deterministic integer checker reconstructs true-power histories, verifies two retained non-power witnesses, and checks the control maps.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/exact_power_gap|exact_power_gap]]: A congruence at three distinguishes true powers from countermodels, but the available real bounds do not give the pointwise separation needed for future exclusion.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/switch_profiles|switch_profiles]]: Full fixed-parameter histories retain every signed target change and their nonzero endpoints.

***

The target is the pointwise inequality

```text
W: fut(Z_a) < floor(log_2 Z_a)+1,
Z_a=7(3^(3a+2)-1)/22 in D={z>=4:v_2(z) in {2,3}},
a>=6, a=1 mod 5.
```

Every use of a history freezes this same ordinary integer a. Its admissible
classes are a=16 modulo 20 and a=6 modulo 40, with initial depths two and
three respectively. Complete blocks use f_d(z)=(3^d z+2^d)/2^(d+1),
d=v_2(z). Future time is the sum of d+1 over blocks staying in D; the exit
block is excluded. The stronger bound W+: fut(Z_a)<4a suffices because
Z_a>16^a. W and W+ are not asserted equivalent.

**Current standing.** W remains open. The signed bank is exact, but its
cumulative target cannot cancel away the previous base-three height. There
is no new exclusion of actual family members beyond the existing runwise
result. All new mathematics has author standing only.

## Argument and broken link

1. [[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]]
   supplies the positive integer root R_a=(28*16^a-8)/11, its exact maximal
   past word 3^a 2, and past time 4a+3. Its varying-parameter cylinder density
   supplies no fixed infinite realizer.
2. [[theory/g2_divergence/L4050_signed_terminal_bank_denominator/_index|L4050]]
   combines all switches and the positive real endpoint in one exact identity.
   After a switch at odd count O the reduced target denominator is exactly
   3^(O-2) or 7*3^(O-2). This link is proved.
3. [[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024]]
   supplies T_s+8<=8*B(k)^s, where k=3a+2 and
   B(k)=301*(ln(k+1)+10)^2. It proves W+ for at most three runs and, by its
   complete finite cover, for all admissible a<=10^19. Its use of
   [[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|published Bugeaud-Laurent Theorem 3]]
   is an external premise through L1024. The source extraction is
   claims-checked; no new source-proof verification or finite-cover rerun is
   asserted here.
4. **[GAP 1]** For a>10^19 and arbitrarily many runs, bound the cumulative
   cost to prove W+. Reduction of the signed sum alone cannot save height.
   [[theory/g2_divergence/L4051_rational_boundary_countermodels/_index|L4051]]
   refutes the implication from the bank, real size, positivity, and a uniform
   approximation bound against every rational after exact power equality is
   omitted. It does not refute W+ for true powers.
5. **[GAP 2]** Prove W at its larger threshold if W+ cannot be proved. There
   is a finite countermodel to the same weakened premises, but no asymptotic
   countermodel theorem for this threshold. The true-family statement is open.
6. **[OUTSIDE GAP 3]** Cover all P5 boundary histories using a suitable family
   estimate. **[OUTSIDE GAP 4]** Transfer P5 exclusion to general H2 returns.
   Both bridges remain separate. No universal Hankel supplier or
   rational-exclusion premise is imported.

The failed cancellation has an exact algebraic reason and actual
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/switch_profiles|four-run and five-run tests]].
The concrete repair keeps the power at the prime three, but stops at the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/exact_power_gap|unproved least-residue separation]].
Its strictness relative to W is unknown; it is not a confirmed weaker keystone.

## What the obstruction permits

L4051 omits U=3^k and the specified root. It does not prohibit other uses of
the full logarithmic-form theorem, simultaneous equations, nonlinear forms, or
growing-degree constructions. A precision bound verified at one true power
also says nothing about what a hypothetical much longer future at another
power would force. Fixed finite cylinders do not settle a statistic whose
precision grows with the same a.

The elementary pointwise repair has no independent residue estimate to use.
A [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/exact_power_gap|periodic-root comparison]]
produces different affine power families and different slopes, not a reduction
of all boundaries to Z_a. Increasing only the allowed run count or bounding
real signed variation again leaves the same unresolved pointwise link.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/controls|controls]]
retain the vanished linearizer on the depth-two 3x-1 cycle and identify the
positivity and lattice conditions lost by the normalized 5x+1 root. A fresh
attempt needs an additional estimate exploiting the exact power/root
arithmetic. None is supplied by the identities retained here.
