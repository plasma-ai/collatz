---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/evidence
desc: "Exact replay of L2302 through L2306, literal controls and retained comparison inputs."
tags: []
sources: []
created: 2026-10-27T07:40:00Z
updated: 2026-10-27T08:08:53Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/evidence/main.py|main.py]]: ...

***

Run the default full replay from the repository root:

```
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/evidence/main.py
```

The program reconstructs every rational source by its literal cyclic rows.
It checks the two real-small refutations, exact-zero quotient examples and
the unbounded-family formula at four stated parameters, five-label rounding
on every qualifying labelled word of lengths three through seven over
$\{1,2,3,4\}$, all phases of the held pencil counterexample, and all three
phases per canonical triple on W2, W4 and P. It also checks actual larger
family repairs, temporal and phase identities, the four integer controls,
same-run spacing, 492 explicit comparison inputs and three complete
fixed-support coefficient boxes with supremum at most 128.

`util/exact.py` implements literal reconstruction, annular placement and
arithmetic. `util/algebra.py`, `util/rounding.py`, `util/phases.py` and
`util/comparisons.py` implement the respective checks. They use the common
`tools.Checker` harness and remain active under `python -O`.

The run-length encoded C and F words are held with
[[theory/g0_cycles/L2305_phase_pencil_supplier/evidence/_index|L2305]].
W1/W2, W3/W4 and P are read from the existing L2289, L2300 and L2301
word assets. The 492 additional sources are explicit inputs in
`assets/small_denominator_words.json`; they are not a complete census and
are never used to infer absence. Cached output, disposable search files
and external libraries supply no mathematical premises.

All inequalities deciding an obligation use exact integer or rational
arithmetic. Successful finite replays do not verify a uniform supplier,
promote a verification tier, or prove the integer-cycle target. Symbolic
statements have their author-recorded proofs on the owning pages.
