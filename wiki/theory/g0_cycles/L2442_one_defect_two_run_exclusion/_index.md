---
name: theory/g0_cycles/L2442_one_defect_two_run_exclusion
desc: "A terminal congruence and a source height comparison exclude every one-defect two-run ordinary cycle."
tags: []
sources: []
id: L2442
statement: |
  Put P=(1,2), P'=(2,1), and Q=(1,2,2). There is no positive
  ordinary odd 3x+1 cycle whose exponent word, up to cyclic rotation,
  is P^i P' P^(r-i-1) Q^s, for integers r,s>=1 and 0<=i<r.
  No upper bound on r,s,i, no coprimality of its exponent totals,
  and no least-exit assumption are imposed.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-27T13:56:00Z
updated: 2026-10-27T14:52:14Z
---

# theory/g0_cycles/L2442_one_defect_two_run_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2442_one_defect_two_run_exclusion/_proof|_proof]]: A common-source terminal modulus, a maximum-to-minimum comparison, and seven exact residual exponent pairs.

[[theory/g0_cycles/L2442_one_defect_two_run_exclusion/evidence/_index|evidence/]]: The complete finite minimum census, all 32767 period tests, and exact branch and comparison-map checks.

***

**Standing.** Author-recorded, tier 0, inheriting
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's
all-cycle minimum bound]] at its retained standing. The
[proof](_proof.md) gives an infinite reduction and an exact finite
remainder. No independent review or solution of L526 is asserted.

This excludes an unbounded family of words with a transposed P block.
It needs neither least-exit choice nor a finite affine target pool.
The integer terminal congruence consumes the same closed source as
the minimum bound. The
[[research/g0_cycles/integral_return_folding/_index|whole-source
folding sketch]] still owes arbitrary mixtures and old suffixes.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2442_one_defect_two_run_exclusion/evidence/main.py
```

## Roadmap

The stated class is excluded. The
[[theory/g0_cycles/L2443_one_defect_interspersed_exclusion/_index|complete
inverse-row extension]] handles at most sixty-four interspersed Q runs
with one transposition. Several transpositions, unboundedly many runs,
and other return words remain outside those conclusions.
