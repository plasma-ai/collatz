---
name: theory/g0_cycles/L2118_proper_run_swap_minimum_descent/evidence
desc: "Complete subset checks in both coordinates, with longer A-runs, run merging, and the minimal zero-sum modulo-seven control."
tags: []
sources: []
created: 2026-10-26T17:20:00Z
updated: 2026-10-26T17:24:15Z
---

# theory/g0_cycles/L2118_proper_run_swap_minimum_descent/evidence

[[theory/g0_cycles/L2118_proper_run_swap_minimum_descent/_index|..]]

[[theory/g0_cycles/L2118_proper_run_swap_minimum_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2118_proper_run_swap_minimum_descent/evidence/main.py
```

The six cyclic run lists are ((1,13),(1,14)),
((1,12),(1,13),(1,14),(1,17)), ((2,26),(1,14),(2,28)),
((3,39),(2,28),(1,15)), ((1,1),(1,13),(1,14),(1,28)), and
((1,15),(1,13),(1,12),(1,15),(1,14),(1,12)).
Each pair records the length of an A-run followed by its B-run.
Each list is tested in both W and Y. The forcing is the reduced
denominator of that coordinate's unit fixed point; clearing it gives
ordinary controls. These are explicitly changed-forcing cycles.

For every nonempty subset the program checks the unreduced numerator
defect. For every integral proper subset it selects the subset or
complement that omits the initial block, checks all edited ordinary
boundaries and verifies a strict decrease of the global minimum.
There are 72 proper-subset cases across the twelve controls. Longer A-runs
test the geometric factor E_k, and the fifth list includes edits that
merge A-runs. In each coordinate the second list has reduced modulus
seven and admits only the full subset, so the consumer makes no descent
assertion on that control. The final list also has reduced modulus
seven, but has eight proper integral subsets in each coordinate; all
eight give the asserted minimum decrease. Thus successful subset tests
are not confined to a trivial reduced modulus.

The standard-library script uses tools.Checker and writes no files. It runs in seconds.
These are exact checks of the construction, not evidence for a uniform
unit-source proper-subset supplier. The universal implication is proved
in the proof page.
