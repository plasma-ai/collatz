---
name: theory/g0_cycles/L2446_cluster_window_literal_descent
desc: "An exact two-state identity absorbs arbitrary chains of reversed P blocks followed by Q and strictly reduces primitive exits."
tags: []
sources: []
id: L2446
statement: |
  Put P=(1,2), J=(2,1), Q=(1,2,2). Suppose one primitive turn
  of a positive ordinary odd 3x+1 cycle has a cyclic block coding
  over P,J,Q, with at least one Q and with every J immediately
  followed by Q. There is then a nontrivial positive ordinary
  target cycle with the same presented odd-step count K and
  exponent sum A and strictly fewer primitive exits, where an
  exit is an exponent greater than one. Chains (JQ)^m have no
  length bound. For a coding that is not entirely (JQ)^m, the
  complete source is partitioned into P,Q and B(JQ)^m, B in
  {P,Q}, m>=1, with one common affine relation H(x)=(9x-11)/8.
  The entirely alternating case uses G(x)=(2x-5)/3 instead.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:20:01Z
updated: 2026-10-27T16:20:01Z
---

# theory/g0_cycles/L2446_cluster_window_literal_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2446_cluster_window_literal_descent/_proof|_proof]]: Six affine identities, a complete cyclic cluster partition and full-conductor transfer give ordinary primitive exit descent.

[[theory/g0_cycles/L2446_cluster_window_literal_descent/evidence/_index|evidence/]]: Exact affine generators, complete small cyclic parsings, ordinary open-window replays and signed or changed-multiplier controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) constructs
every target word and proves complete cyclic parsing, ordinary
integrality, positivity and the primitive exit comparison. Its finite
evidence checks the affine identities, cyclic parsing and comparison
cycles. No independent review or whole-target exclusion is asserted.

This extends the
[[research/g0_cycles/integral_return_folding/coupled_cycles|coupled-cycle
construction]] to adjacent defect chains. A least-exit countercycle
cannot have this coding. An unrestricted P/J/Q word can contain JP or
JJ and need not be covered. The theorem is a descent, not an
unconditional exclusion of every positive cycle with the coding.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2446_cluster_window_literal_descent/evidence/main.py
```

## Roadmap

The stated infinite-language descent is complete at author standing.
A supplier for arbitrary JP contexts, further defects and nonbinary
sources remains open in the
[[research/g0_cycles/integral_return_folding/_index|whole-source sketch]].
