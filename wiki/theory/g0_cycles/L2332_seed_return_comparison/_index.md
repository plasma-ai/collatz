---
name: theory/g0_cycles/L2332_seed_return_comparison
desc: "Open non-strict comparison between a high normal return and its own crossing seed."
tags: []
sources: []
id: L2332
statement: |
  For every H>=1, every odd d>3 prime to three dividing 2^H-1,
  every odd v with 0<3v<d, and every Y on the orbit of oddpart(d-3v)
  under Y -> oddpart(3Y+d), if ell=v_2(3Y+d)>H, then
  s=oddpart(3Y+d)<=v. The assertion includes finite prefixes of infinite orbits.
status: open
depends_on: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T23:03:59Z
---

# theory/g0_cycles/L2332_seed_return_comparison

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open. This is the seed-return comparison SD. A counterexample
would refute SD, not automatically the eligible-valuation bound or the
ordinary cycle-exclusion target.

For $d\mid n_H$, odd scaling takes each excursion to one at $n_H$ and
preserves $s\le v$. Hence it suffices to prove SD for $d=n_H$.
SD implies $3s<d$ at every event with $\ell>H$, and therefore implies
[[theory/g0_cycles/L2336_uniform_height_valuation_bound/_index|the uniform eligible-valuation bound]].
This implication does not require orbit termination.

The strict replacement $s<v$ is false. The height-$31$ word retained in
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|L1083's difference-only counterexample]]
returns from seed $1$ to output $1$ at final valuation $32$.
Its failure of ordinary source integrality remains essential.

## Roadmap

[[theory/g0_cycles/L2334_uniform_seed_return_families/_index|Uniform prefix families satisfy SD]], using [[theory/g0_cycles/L2333_fixed_core_tail_certificate/_index|a finite certificate for each fixed core and an arbitrary ones tail]].
The missing input is a bound or arithmetic exclusion uniform as that core
varies. [[theory/g0_cycles/L2337_single_two_joint_clocks/_index|The joint-clock reduction]]
also proves the single-two strips $H-J\le3$, but its neighboring-height
induction loses the high-event premise. Full seed closures verify SD through height $31$; this finite
support does not address arbitrary cores or infinite orbits. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/_index|research argument]] retains the exact
one-normal-two diagnostic and the alternative ordinary-sum route.
