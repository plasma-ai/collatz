---
name: theory/models_computation/L9500_guarded_signed_radix_product/evidence
title: "Exact guarded products and finite block controls"
desc: "Complete carry products, two failed finite readouts and exhaustive original block minima through length twenty."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:09:44Z
---

# Exact guarded products and finite block controls

[[theory/models_computation/L9500_guarded_signed_radix_product/_index|..]]

[[theory/models_computation/L9500_guarded_signed_radix_product/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L9500_guarded_signed_radix_product/evidence/main.py
```

The driver uses exact standard-library arithmetic, the shared evidence harness
and no optimizer. Quick mode has full coverage. Runtime is on the order of
tens of seconds. Guards remain active under Python optimization.

It reconstructs both entire finite products and the four-prefix table, checks
the residue and literal endpoint relation on the specified finite window,
and flushes the target carry canonically. The semantic proof is on the owner.

`assets/finite_readouts.json` contains both complete rational readouts, 559
fit constraints each, and exact fresh failures. Every affine register is
recomputed with integers. Nonpositive drops refute a readout even after
scaling; positive subunit margins are kept separately.

`assets/block_minima.json` contains exact minima and attaining original words
through length twenty. A depth-first residue construction visits all 2097150
words at these lengths with bounded storage and checks the complete shortcut
path and actual finite exit of each minimizer. These minima do not prove
unbounded growth. No universal matrix payer or infinite-input exclusion is
asserted; all retained results have author standing.
