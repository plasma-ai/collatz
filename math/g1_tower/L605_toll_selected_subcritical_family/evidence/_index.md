---
name: g1_tower/L605_toll_selected_subcritical_family/evidence
desc: |
  Structural checks of the theorem's five conclusions on ATS0 and
  ATS2 (d_0 = 24, 25 run pairs each): toll activity with density one,
  strictly decreasing anchor scores, positive growing clearances, the
  carry contraction, the exact sub-critical test (first holds at pair
  20 and 23, then contiguously), growing seed floors, sampled and
  whole-prefix seed lifts; the adjacent-gap brute audit with the
  odd-U scope guard; the fixed-gap falsifier labeled finite
  counterexample search. Three mutation controls must exit nonzero.
tags: []
sources: []
created: 2026-07-31T23:20:00Z
updated: 2026-08-04T23:34:06Z
---

# g1_tower/L605_toll_selected_subcritical_family/evidence

[[g1_tower/L605_toll_selected_subcritical_family/_index|..]]

[[g1_tower/L605_toll_selected_subcritical_family/evidence/main.py|main.py]]: The entry point: builds ATS0 and ATS2 with the adjacent-gap toll
selector and checks the five conclusions structurally on every run
pair (activity, scores, clearances, carry contraction, exact
sub-critical test, seed floors, sampled and whole-prefix seed
lifts), the certificates 3^12 > 2^19 and 2^5 > 3^3 exactly, the
adjacent-gap brute audit with the odd-U scope guard, and the
fixed-gap falsifier (labeled finite counterexample search), then
writes the JSON report under output/. Exit 0 = green.

[[g1_tower/L605_toll_selected_subcritical_family/evidence/verify/_index|verify/]]: The independent verify steward's instruments, adopted unchanged as
keeper legs beside the card's verification_record: the exact
independent reproduction of the RESTRICTED-family mathematics
(precision-doubling Hensel inverse, suffix-max clearances, Fraction
height bounds, binary-lift representative search; green on the live
tree, named red control at ATS0 pair 19), and the pinned-defect
gating reproducer for the ungated subcritical decisions and selector
counts.

***

Run `python3 main.py` from this directory (exact Python integers
only, no floating point; well under two minutes). The run writes its
JSON report under `output/` and closes with the family counts on its
PASS line; any failed check aborts the run nonzero. The fixed-gap
scan is LABELED a finite counterexample search: its recorded
emptiness through `d = 4000` is a reproduced finite observation,
never part of the theorem — the selector exists because that search
proves nothing about the tail.

The mutation contract: each of

```sh
python3 main.py --mutation drop_sign_site
python3 main.py --mutation inverse_direction
python3 main.py --mutation modulus_plus_one
```

corrupts one load-bearing piece of the claimed residue law inside the
sampled and whole-prefix seed lifts and must make the run exit
nonzero, each writing its firing record under `output/`. The finite
runs are evidence for the structural steps, never the theorem.
