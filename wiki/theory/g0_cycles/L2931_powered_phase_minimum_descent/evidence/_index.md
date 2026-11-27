---
name: theory/g0_cycles/L2931_powered_phase_minimum_descent/evidence
desc: "Exact affine graph reconstruction, universal minimum-bound iteration, small ordinary descents and native controls."
tags: []
sources: []
created: 2026-10-27T15:31:01Z
updated: 2026-10-27T15:51:47Z
---

# theory/g0_cycles/L2931_powered_phase_minimum_descent/evidence

[[theory/g0_cycles/L2931_powered_phase_minimum_descent/_index|..]]

[[theory/g0_cycles/L2931_powered_phase_minimum_descent/evidence/main.py|main.py]]: ...

***

The entry point regenerates the declared graph from
`wiki/theory/g0_cycles/L2930_paired_phase_state_descent/evidence/graph.py`,
checks every affine identity and all 2767 output prefixes, and performs
94 synchronous exact-rational updates with downward rounding on the
1/4096 grid. It checks the final lower bound 4151/4096 at every state,
900 small ordinary descents, and seven native signed or multiplier-five
control cycles. No cached output is read.

The proof gives the mathematical bridge from these finite inequalities to
all closed paths, including arbitrary positive powers. The checker confers
no source-language coverage or independent verification tier. Runtime is
under one second in the documented environment.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2931_powered_phase_minimum_descent/evidence/main.py
```
