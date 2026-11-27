---
name: theory/g0_cycles/L2657_unbounded_near_run_controls
desc: "Explicit changed-forcing near cycles have unbounded transversal run count and arbitrarily large normalized minimum."
tags: []
sources: []
id: L2657
statement: |
  For each odd prime K>=5 let A be the least even integer with
  2^A>3^K, t=A-K, D=2^A-3^K, and
  E={r+K*1_(r<t and r even):0<=r<K}. Order E by temporal residue
  successor r -> r-t modulo K and decode adjacent elements by
  e_i=(n_(i+1)-n_i+A)/K. The resulting positive word has primitive
  period K, its transversal has exactly t runs, and its unit-forcing
  positive rational cycle satisfies maximum/minimum<8 and minimum>K/36.
  Every rotated carry is coprime to the entire D. Clearing denominators
  therefore gives a positive integer 3x+D cycle of primitive period K;
  D>1. In particular the run counts and normalized minima are unbounded.
status: proved
tier: 0
depends_on: ['L2651', 'L2655']
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:46:03Z
---

# theory/g0_cycles/L2657_unbounded_near_run_controls

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2657_unbounded_near_run_controls/_proof|_proof]]: An explicit rational near-cycle family has unbounded runs, large normalized minimum and full-determinant unit carries.

***

**Dependency roles.** [[theory/g0_cycles/L2651_selected_ideal_norm_barrier/_index|L2651 identifies the selected coprime quotient]], and [[theory/g0_cycles/L2655_exact_band_admission/_index|L2655 supplies the positive inverse-weight bounds for finite-height forcing]].

**Standing.** Author-recorded mathematics by Plasma AI, tier 0. No
independent review or Lean warrant is claimed. The complete argument is
in [_proof.md](_proof.md). The [[research/g0_cycles/trace_integrality/cofactor_descent/_index|cofactor descent argument]]
states the implication toward ordinary cycle exclusion and its remaining gaps.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_descent/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/cofactor_descent/evidence/_index|evidence contract]] separates finite checks
from the written infinite reductions. No ordinary cycle exclusion is
inferred from a finite sample or from a changed-forcing control.

## Roadmap

The stated result is complete at author standing. The ordinary periodic
supplier and the far/all-gcd cases remain open in the linked research.
