---
name: theory/g0_cycles/L2342_difference_conditioned_unit_ceiling
desc: "An open normalized-unit ceiling conditioned on the entire actual difference return survives the retained height-31 test."
tags: []
sources: []
id: L2342
statement: |
  For every pattern satisfying L2338 with H>=21 and primitive original
  positive rational literal return of length 2t, use q_D,q_M,Q,K_i and
  v_i=K_i/Q from L2339. If the actual complete difference condition
  q_M divides K_i holds at one, hence every, reversal cut, then some
  v_i<1; equivalently some integer J_i=K_i/q_M is less than q_D.
  No coarse gcd guard or ordinary sum integrality is assumed.
status: open
depends_on: ["L2339"]
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T08:39:33Z
---

# theory/g0_cycles/L2342_difference_conditioned_unit_ceiling

[[theory/g0_cycles/_index|..]]

***

**Dependency roles.** [[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|L2339 identifies the actual complete difference condition and the remaining normalized units]].

**Standing.** Open; no tier is asserted. Positivity and primitive original rank are required on one closed return. This sufficient supplier is broader than the guarded ordinary target, but no formal strictness comparison has been proved. It is not a classified keystone.

**First test.** The held $H=31$ difference return has $t=11545611$, $a=23091106$, $g_D=1$, $g_M=2^{31}-1$, and $K=M/(2^{31}-1)=q_M$. Thus $J=1$ and $v=1/D<1$. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/_index|The source-conditioned sketch]] records its held premises and the failed residual sum guard. The long trajectory is not independently verified by this short normalization check.

**Scope of the known failure.** [[theory/g0_cycles/L2340_rational_normalized_unit_ceiling/_index|The broad rational ceiling counterexample]] has a forbidden difference denominator factor 79 and therefore does not refute this assertion.

**How to test.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/_index|The evidence contract]] separates the universal prose arguments from finite checks.

**Proved subcase.** [[theory/g0_cycles/L2348_long_reversal_gap_unit_bound/_index|A long reversal gap forces a small unit]]: one whole primitive sum period suffices when $g\le2^H-1$, and two periods suffice without that extra condition. In particular this proves the supplier for $h\le2,g\le2^H-1$, with the L328 qualification. [[theory/g0_cycles/L2345_cyclic_quotient_correction/_index|The cyclic quotient construction]] retains the complete cancellation condition, but its uniform sign estimate and ordinary word transformation are open.

## Roadmap

Prove or refute $\min_i J_i<q_D$ after the entire $q_M$ cancellation on the same closed source. Arbitrary finite inverse windows and the two coarse guards do not replace that hypothesis.
