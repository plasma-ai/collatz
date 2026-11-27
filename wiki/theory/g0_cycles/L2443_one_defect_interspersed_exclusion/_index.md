---
name: theory/g0_cycles/L2443_one_defect_interspersed_exclusion
desc: "Exact inverse return rows exclude a single transposed P block among arbitrarily long P and Q runs, with at most sixty-four Q runs."
tags: []
sources: []
id: L2443
statement: |
  Put P=(1,2), P'=(2,1), and Q=(1,2,2). No positive ordinary
  odd 3x+1 cycle has, up to cyclic rotation, an exponent word obtained
  from P^r_1 Q^s_1 ... P^r_t Q^s_t by replacing exactly one P by P',
  where 1<=t<=64 and every r_j,s_j is a positive integer.
  The run lengths and the position of the replacement are unrestricted;
  no coprimality or least-exit hypothesis is imposed.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-27T14:52:14Z
updated: 2026-10-27T14:52:14Z
---

# theory/g0_cycles/L2443_one_defect_interspersed_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2443_one_defect_interspersed_exclusion/_proof|_proof]]: Coupled terminal moduli, two certified logarithm approximants, and a complete inverse-row census.

[[theory/g0_cycles/L2443_one_defect_interspersed_exclusion/evidence/_index|evidence/]]: Exact logarithm enclosures and exhaustive integer valley inversion, including unrestricted intermediate heights.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) consumes
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's
all-cycle minimum bound]] at its retained standing. Two explicitly
certified rational approximations and a complete finite integer-boundary
check finish the reduction. No independent verification or proof of L526
is asserted.

The previous run is uniquely recoverable from an ordinary Q-run endpoint.
Its 3-adic valuations recover both run lengths and, when present, the
position of P'. This preserves every boundary equation, including those
whose endpoints lie above the finite search interval. The bound is on the
smallest endpoint only.

This supplies the interspersed-run extension of the
[[theory/g0_cycles/L2442_one_defect_two_run_exclusion/_index|single-Q-run
terminal-congruence exclusion]]. The
[[research/g0_cycles/integral_return_folding/run_cells|unbounded inverse
return construction]] explains its remaining closure problem.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2443_one_defect_interspersed_exclusion/evidence/main.py
```

## Roadmap

The stated class is excluded. Unboundedly many Q runs, several transposed
blocks, and other literal returns remain outside the conclusion.
