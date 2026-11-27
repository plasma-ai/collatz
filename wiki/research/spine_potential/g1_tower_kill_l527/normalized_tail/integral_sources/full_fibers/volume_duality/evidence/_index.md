---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/volume_duality/evidence
desc: |
  Reconstruct exact source kernels, odd indices, quotient volumes and
  bank-duality controls without cached success or asymptotic inference.
tags: []
sources: []
created: 2026-10-28T02:32:00Z
updated: 2026-10-28T02:40:37Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/volume_duality/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/volume_duality/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/volume_duality/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/volume_duality/evidence/main.py
```

Inputs are reconstructed through the retained full-source helpers
in the enclosing `full_fibers/evidence/util/` and
`full_fibers/row_repairs/evidence/util/` directories. The program
uses the repository's `python-flint` dependency and `tools.Checker`.
All mathematical acceptance predicates use exact rational or integer
arithmetic; logarithms only print finite diagnostics. No quick mode,
cached input or private source is used. Runtime is a few seconds.

The cases are literal Thue D16,32 with L=2D,2D-8,2D+1;
the L3311 bank-eight control at D8,16,32 and L=2D; actual seed
seven at D2,3,4,8,16 and L=2D; seed27 at D8,L14 with its full
prefix; and the minus-three and plus-five cyclic sources at D4,L8.
The plus-five graph uses the multiplier-five weights, not just a
changed evaluation point.

For rank-two cases the program verifies the odd-index volume factor,
the complete integral degree-drop kernel, its unimodular comparison
and finite-difference graph map, Gauss inequalities and bank/root
duality. The rank-one controls retain their exact bank. These finite
identities support the author's normalization arguments; they do not
prove a growing volume margin, a root-cost lower bound or L527.
