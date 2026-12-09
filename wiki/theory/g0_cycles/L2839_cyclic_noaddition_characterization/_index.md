---
name: theory/g0_cycles/L2839_cyclic_noaddition_characterization
desc: "Below mean exponent two, all-cut no-addition selects unit forcing or forcing seven with no exponent two."
tags: []
sources: []
id: L2839
statement: |
  Let d be positive odd and coprime to 3, and w a nonempty
  positive integer word whose total is less than twice its length.
  Let C_d(w) mean that every inverse insertion in every cyclic
  rotation of w has zero modulus addition in the residue recursion
  of L2830. Then C_d(w) holds if and only if d=1 or
  (d=7 and w has no letter 2). In particular every weight depending
  only on the complete array of these additions is constant on
  each unit word cell of fixed length and total.
status: proved
tier: 0
depends_on: [L2830]
created: 2026-10-27T13:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2839_cyclic_noaddition_characterization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2839_cyclic_noaddition_characterization/_proof|_proof]]: Below mean exponent two, all-cut no-addition selects unit forcing or forcing seven with no exponent two.

***

**Dependency role.**
[[theory/g0_cycles/L2830_complementary_path_lattice/_index|L2830]] defines
the inverse residue recursion and proves its unit no-addition clause.
The present theorem characterizes the stronger condition using every
cyclic cut. It is a statement about words, not a source-exclusion theorem.
The conclusion about weights is restricted to the addition array; it
places no restriction on weights using the prefix digits or residues.

**Standing.** Complete author-recorded arithmetic proof, tier 0. The [proof](_proof.md)
contains the argument. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/_index|exact evidence]] checks the retained witnesses
and finite domains without asserting the open unit exclusion.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|joint-defect and cyclic-phase sketch]] states the
remaining source-to-target gap and the scope of the controls.

## Roadmap

The stated all-cut no-addition characterization is closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-to-target gap using prefix digits or residues in [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|the joint-defect and cyclic-phase sketch]] remains open.
