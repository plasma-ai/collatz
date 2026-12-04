---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/evidence
title: Exact complete-source construction tests
desc: Full-return moments, primitive minors, root-of-unity scaling, signed reset identities, adaptive factors and complete Schur witnesses.
tags: []
sources: []
created: 2026-10-27T15:50:47Z
updated: 2026-12-04T02:12:50Z
---

# Exact complete-source construction tests

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/evidence/main.py
```

Allow one minute, one thread and 4 GiB. `--quick` covers the same full
finite domain. Nothing is written. Checks remain active under `python -O`.

The exact input files under `assets/` specify five complete odd-run/return
prefixes, their moment certificates and sampled primitive Hankel minors;
nine cyclotomic norm calculations at three depths each; four sequences of
four adaptive factors; five normalized joint-Schur witnesses; and four
actual-source past-code phase witnesses. The driver recomputes products,
normal equations, resultants and source identities from those inputs.
No saved success output substitutes for a check.

The additive arithmetic comes from L3720's evidence; the exact Hermite
majorant and outward logarithms come from L3718 and L3717. Their locations
are resolved relative to this entry point's repository path. Every upper
certificate uses rational arithmetic. Any decimal display on the
[mathematical page](../tested_repairs.md) is rounded.

These are author checks of the stated finite domains. They establish no
prefix monotonicity, same-source cofinal estimate or independent standing.
