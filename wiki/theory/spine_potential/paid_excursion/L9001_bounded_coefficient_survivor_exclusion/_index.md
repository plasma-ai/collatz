---
name: theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion
desc: "A positive shortcut orbit with all coefficient prefixes at least one cannot have bounded coefficients."
tags: []
sources: []
id: L9001
statement: |
  For each odd integer A>=3, let T_A(x)=(Ax+1)/2 at odd positive
  integers and x/2 at even positive integers. For one positive integer
  m put x_u=T_A^u(m) and lambda_u=A^(o_u)/2^u, where o_u counts
  odd inputs before u. If lambda_u>=1 for every u, then
  sup_u lambda_u is infinite.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:43:22Z
---

# theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion/_proof|_proof]]: Proof of L9001.

***

This self-contained census removes the need for a sharp clock exponent
when an actual fixed-source coefficient bound is available. The
[[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|clock-free supplier]] remains open. The lemma's validity
for five is a control: its missing upper supplier cannot be inferred
from this bounded-coefficient exclusion.

## Verification

Author-recorded proof, with the dependencies stated below; no independent
verification tier or whole-target conclusion beyond the stated implication
is asserted. Read [the argument](_proof.md). The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/primitive_rank/_index|rank route]] retains its open integer-height supplier.
