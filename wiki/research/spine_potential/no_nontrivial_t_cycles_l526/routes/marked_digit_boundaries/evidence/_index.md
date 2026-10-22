---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/evidence
desc: |
  Exact integer verification of the fifty-row padded cost circulation,
  its complete marked-feature balances, and elementary six-tile,
  polynomial and rational-cycle controls.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T14:03:03Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/evidence/main.py
```

The default is the full deterministic check, taking a few seconds.
It uses the repository's shared `Checker` and Python exact integers
and rationals. It also works under `python -O`. No optimizer,
download, private input, or cached success is needed.

The asset `assets/cost_circulation.tsv` stores fifty tuples
\((p,s,e,m)\) constructed by a linear search and exact rational
reconstruction. The checker independently verifies their
domains, exponents, fixed upper and lower binary words, complete
feature balances at \(h=16\), and negative total cost.
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/local_cost_certificate|padding
proof]] makes that finite certificate apply at every \(h\ge16\).
Extra checks at \(h=17,31,80\) are implementation controls.
Mutating a weight or an affine tail must break the relevant check.

The smaller four-row illustration, the six tiles and coefficient
identity on 512 odd inputs below 1024, the trivial positive cycle,
the minus-sign \(5,7\) cycle, and the rational word \((1,1,3)\)
are separate controls. The latter has the exact values
\((19,31,49)/5\); its nonzero scalar division tail is retained.
The written algebra, rather than sampling, proves the universal
diagram equivalence, group normal form and fixed-word rigidity.

The checks are author evidence for a failed cycle-cost proposal.
They exclude no positive cycle, do not prove an obstruction at
all pattern lengths, and do not confer independent standing.
