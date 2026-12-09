---
name: theory/g0_cycles/L2838_canonical_unit_defect_wedge
desc: "A negative endpoint-sum defect can coexist with reversal even for canonical ordinary unit half paths."
tags: []
sources: []
id: L2838
statement: |
  Let e,f be positive t-letter words of sums a+h,a-h, h>=0,
  3^t<2^a<4^t. Suppose ef is primitive with nonconstant cyclic
  half-height. Start the ordinary 3x+1 paths at their least positive
  odd itinerary residues x,y. Suppose all 2t initial values are
  distinct and greater than one. Put epsilon=x+2^h*y-2^h*X-Y.
  If epsilon<=0, then (x-2^h*y)(2^h*X-Y)>=0.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T13:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2838_canonical_unit_defect_wedge

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2838_canonical_unit_defect_wedge/_refutation|_refutation]]: A negative endpoint-sum defect can coexist with reversal even for canonical ordinary unit half paths.

***

The witness has $\varepsilon=-66$ and nonintegral periodic sum.
It refutes a proposed one-sided neighborhood of the sum-closed face;
it does not refute the exact $\varepsilon=0$ assertion L2831.
[[theory/g0_cycles/L2836_joint_defect_terminal_count/_index|L2836's defect quantization]]
explains why ordinary lifts cannot move this example onto that face.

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

The stated refutation of the one-sided negative-defect wedge is closed at author standing (tier 0; no independent review or Lean formalization). Resolving the exact $\varepsilon = 0$ assertion L2831 in [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|the joint-defect and cyclic-phase sketch]] remains open.
