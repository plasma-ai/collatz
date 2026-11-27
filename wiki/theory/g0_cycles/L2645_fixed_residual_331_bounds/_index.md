---
name: theory/g0_cycles/L2645_fixed_residual_331_bounds
desc: "An ordinary two-letter source with residual 331 has minimum at least 14609375450014855200767 and odd period at least 6667214361676."
tags: []
sources: []
id: L2645
statement: |
  Let a primitive positive odd integer 3x+1 cycle use both exponent letters
  1 and 31 and have the actual state residual Q=331 of L2641.
  Put J=(2^30-1)/331=3243933 and z_i=(x_i+1)/(2J).
  Every high state z_i with e_i=31 is at least
  1611901092819505566274791. The original minimum is at least
  14609375450014855200767, and its number K of odd states satisfies
  K>=6667214361676. No coprimality assumption on K and sum(e_i),
  external irrationality measure or unbounded exclusion is asserted.
status: proved
tier: 0
depends_on: [L2641]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:55:54Z
---

# theory/g0_cycles/L2645_fixed_residual_331_bounds

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2645_fixed_residual_331_bounds/_proof|_proof]]: An ordinary two-letter source with residual 331 has minimum at least 14609375450014855200767 and odd period at least 6667214361676. Proof and scope.

***

The bounds isolate the unbounded integer anchoring problem in the first surviving fixed-residual case. Extending a small high-row census cannot reach a surviving ordinary source.

**Dependency roles.** [[theory/g0_cycles/L2641_two_letter_state_residual/_index|L2641 supplies integer normalized rows and the exact residual order dividing K]].

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. L526 and ordinary-source target existence
remain open.

**Verification.** Read [_proof.md](_proof.md), then run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_transport/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_transport/evidence/_index|shared exact evidence]] records its complete
domains, retained inputs and controls. Finite observations do not replace
the written universal argument.

## Roadmap

The proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_transport/_index|ordinary-source transport sketch]] separates its use
from the missing target-existence implication.
