---
name: theory/g1_tower/coherent_carry/L12608_real_cell_integrality
desc: A rational source entering an integer tail refutes full-height real interval survival as a substitute for source integrality.
tags: []
sources: []
id: L12608
statement: |
  For every integer H>=1 and every infinite binary word beginning with 1,
  if all full-height candidates f_N of L12607 belong to the real interval
  [1,H], then the word is the shortcut-3x+1 word of one positive integer
  M in [1,H].
status: refuted
tier: 0
depends_on: [L12607]
created: 2026-10-29T16:53:56Z
updated: 2026-10-29T16:53:56Z
---

# theory/g1_tower/coherent_carry/L12608_real_cell_integrality

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12608_real_cell_integrality/_refutation|_refutation]]: Exact rational counterexamples and the completion of a finite real survivor to an integer tail.

***

**Standing.** Refuted by the exact source $25/9$ and $H=3$, at author
standing, tier 0. Its candidates are $1,1,1,25/9,25/9,\ldots$.
The [refutation](_refutation.md) proves the infinite tail and gives a
rational completion of every finite relaxed survivor. No H1 hypothesis
is imposed on this refuted statement, and the example does not refute
L527.

**Dependency roles.** [[theory/g1_tower/coherent_carry/L12607_full_height_cells/_index|L12607 defines the cells, proves nested precision, and supplies their exact source relation]].

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/_index|complete-word sketch]]
therefore retains integrality at every full-height cell.

## How to verify

Read the refutation and run the [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|shared exact witnesses]]
from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/main.py
```

## Roadmap

The refutation is complete. It leaves H1-conditioned restrictions on real
survivors open; it is not a blanket obstruction to growing quotient memory.
