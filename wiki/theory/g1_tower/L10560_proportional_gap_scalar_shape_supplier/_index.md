---
name: theory/g1_tower/L10560_proportional_gap_scalar_shape_supplier
desc: "A cofinal scalar shape excess at most 37/10 would exclude the fixed tape."
tags: []
sources: []
id: L10560
statement: "For a=3,eta=1 and the actual safe scalar lattices H_h with the original quotient norms defined in L10557, liminf as h tends through integers to infinity of h^-2(log2 lambda2(H_h)-(1/2)log2 covol(H_h)) is at most 37/10."
status: open
depends_on:
- L10557
- L10558
created: 2026-10-29T02:00:00Z
updated: 2026-10-29T04:28:34Z
---

# theory/g1_tower/L10560_proportional_gap_scalar_shape_supplier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10560_proportional_gap_scalar_shape_supplier/_proof|_proof]]: A cofinal scalar shape excess at most 37/10 would exclude the fixed tape.

***

**Standing.** Open. The implication to the fixed-tape target is proved conditionally; the asserted estimate is not established. Strict weakness relative to that target is unknown.

[[theory/g1_tower/L10561_proportional_gap_phase_irrationality/_index|The conditional phase-equivalence argument]]
identifies this precise assertion with irrationality of the compatible bank,
relative to L10557/L10558's retained estimates. It proves neither assertion.

The precise conventions and argument are in the [supporting argument](_proof.md).

## How to verify

Read the argument and its named premises. Reconstruct the finite checks with:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --scalar-output-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page specifies exact domains and limitations]]. Finite checks do not prove a cofinal estimate.

## Roadmap

Prove the actual scalar phase estimate, or refute it at its stated scope. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_output|The scalar-output sketch]] keeps the remaining shape, actual phase and source-lift obligations separate. The fixed tape and L527 remain open.
