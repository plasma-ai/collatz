---
name: theory/g0_cycles/L2837_both_half_noaddition_reversal_exclusion
desc: "No additions in both inverse half-word recursions do not exclude an ordinary sum-closed reversal."
tags: []
sources: []
id: L2837
statement: |
  Let d be positive odd and coprime to 3. Let e,f be positive
  t-letter words of sums a+h,a-h with h>=0 and 3^t<2^a<4^t.
  Suppose ef is primitive, its cyclic half-height is nonconstant,
  and two ordinary 3x+d paths have these exact words, with all 2t
  initial values distinct and greater than one. Suppose their
  normalized sums agree, x+2^h*y=2^h*X+Y, and neither half-word
  inverse residue recursion ever needs to add a modulus.
  Then (x-2^h*y)(2^h*X-Y)>=0.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T13:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2837_both_half_noaddition_reversal_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2837_both_half_noaddition_reversal_exclusion/_refutation|_refutation]]: No additions in both inverse half-word recursions do not exclude an ordinary sum-closed reversal.

***

The no-addition recursion is the one defined in
[[theory/g0_cycles/L2830_complementary_path_lattice/_index|L2830]].
The refutation has $d=7$ and is not a full cycle. It therefore refutes
this forcing-uniform surrogate, not the literal-unit assertion
[[theory/g0_cycles/L2831_unit_complementary_reversal_exclusion/_index|L2831]].
The same word also has integral periodic sum at unit forcing; that
additional one-sided condition does not rescue the displayed claim.

**Standing.** Author-recorded exact refutation, tier 0. The [refutation](_refutation.md)
contains the argument. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/_index|exact evidence]] checks the retained witnesses
and finite domains without asserting the open unit exclusion.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|joint-defect and cyclic-phase sketch]] states the
remaining source-to-target gap and the scope of the controls.

## Roadmap

The stated refutation of the forcing-uniform no-addition surrogate is closed at author standing (tier 0; no independent review or Lean formalization). Resolving [[theory/g0_cycles/L2831_unit_complementary_reversal_exclusion/_index|the literal-unit assertion L2831]] in [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|the joint-defect and cyclic-phase sketch]] remains open.
