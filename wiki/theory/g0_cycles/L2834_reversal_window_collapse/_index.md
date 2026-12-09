---
name: theory/g0_cycles/L2834_reversal_window_collapse
desc: "A sufficiently small difference numerator makes every ordinary complementary reversal a closed cycle."
tags: []
sources: []
id: L2834
statement: |
  Use the complementary-path setting of L2830, and write A=3^t,
  M=2^a+A, G=rho(e)-2^h rho(f), delta=y-X and Gamma=-dG.
  Every strict reversal has delta even. If Gamma>0, then
  -Gamma/(2^(h+1)A)<delta<Gamma/2^(a+h+1); if Gamma<0,
  -abs(Gamma)/2^(a+h+1)<delta<abs(Gamma)/(2^(h+1)A).
  There is no reversal when Gamma=0. If abs(dG)<=2^(h+2)A,
  the reversing pairs are exactly the positive ordinary closed pairs
  X=y,Y=x with x!=2^h y. For G!=0 the number of possible nonzero
  even delta values in the reversal window is
  ceil(abs(dG)/(2^(h+2)A))+ceil(abs(dG)/2^(a+h+2))-2.
status: proved
tier: 0
depends_on: [L2830]
created: 2026-10-27T13:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2834_reversal_window_collapse

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2834_reversal_window_collapse/_proof|_proof]]: A sufficiently small difference numerator makes every ordinary complementary reversal a closed cycle.

***

**Dependency role.**
[[theory/g0_cycles/L2830_complementary_path_lattice/_index|L2830]] supplies
the ordinary complementary pair domain, the normalized differences and
their exact closing-defect relation. This is a wordwise collapse of an
interval, not a cycle-exclusion theorem. In particular it keeps the
actual-source case $\delta=0$; it does not remove it by an induction rank.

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

The stated reversal-window collapse theorem is closed at author standing (tier 0; no independent review or Lean formalization). Excluding the actual-source case $\delta = 0$ and closing the source-to-target gap in [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|the joint-defect and cyclic-phase sketch]] remain open.
