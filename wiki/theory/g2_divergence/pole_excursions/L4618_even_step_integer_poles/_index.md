---
name: theory/g2_divergence/pole_excursions/L4618_even_step_integer_poles
title: "Integer poles can clear at paid output-even cuts"
desc: "Integer poles can clear at paid output-even cuts."
tags: []
sources: []
id: "L4618"
statement: "For an actual positive integer pair y+1=(3^J/206)(x-c), the reduced ternary denominator exponent of c is max(0,J-v3(y+1)) when J>0, and c is integral for J<=0. Integer clearing need not occur in an output odd run: a retained positive original A/G pair has n=6 mod 103, 0<m=A(T^36(n))<n, every input prefix multiplier through time 1050 at least one, and y_1014+1=(27/206)(x_1050+7), with an output-even final transition, full D_m(1014)=0, full D_n(953)=3, and K_m(1014)/K_n(953)<1/10. Both original trajectories converge. Moreover, for every J>=5 and odd v>=1, the local positive state x=412v-20, y=2*3^J*v-2, c=-20+206/3^J clears in one even/even step to pole-10 at the same J. No bridge from every original source to this local family is asserted."
status: "proved"
tier: 0
depends_on: ["L4602", "L4617"]
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# Integer poles can clear at paid output-even cuts

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4618_even_step_integer_poles/_proof|_proof]]: Exact argument, original guards, controls and scope.

***

**Statement.** For an actual positive integer pair y+1=(3^J/206)(x-c), the reduced ternary denominator exponent of c is max(0,J-v3(y+1)) when J>0, and c is integral for J<=0. Integer clearing need not occur in an output odd run: a retained positive original A/G pair has n=6 mod 103, 0<m=A(T^36(n))<n, every input prefix multiplier through time 1050 at least one, and y_1014+1=(27/206)(x_1050+7), with an output-even final transition, full D_m(1014)=0, full D_n(953)=3, and K_m(1014)/K_n(953)<1/10. Both original trajectories converge. Moreover, for every J>=5 and odd v>=1, the local positive state x=412v-20, y=2*3^J*v-2, c=-20+206/3^J clears in one even/even step to pole-10 at the same J. No bridge from every original source to this local family is asserted.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4617_fixed_source_residual_guard/_index|L4617]] fixes the original source, residual and pole convention; [[theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport/_index|L4602]] supplies the ordinary complete-depth interpretation. The displayed finite trajectories are independently replayed within this author evidence.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/residual_arithmetic/_index|The source-descent sketch]] gives the consequence and the remaining ordinary-source gap.

## Roadmap

The stated result is complete at author standing. It supplies no actual cofinal entrance or bounded-depth exit theorem for a divergent ordinary source.

## How to verify

Read the [argument](_proof.md) and replay [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/residual_arithmetic/evidence/_index|the owned exact evidence]]. Finite tests do not imply an infinite realization or an all-parameter speed estimate.
