---
name: research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence
title: "Exact evidence for residue lifts"
desc: "Self-contained integer and Fraction checks for the lift interface, terminating windows, packet obstructions, theta identities, and control cycles."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Exact evidence for residue lifts

[[research/spine_potential/g1_tower_kill_l527/residue_lifts/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/main.py
```

The default and only mode performs the full finite check. Expected runtime
is under a minute; no network, Lean, or external data is required. Exact
inputs are specified in the local generators and loops. Disposable JSON
diagnostics go only to ignored `output/`, or a supplied `--outdir`.
The shared Checker gives a nonzero exit on any failure, also under
`python -O`. This is author evidence, not an independent verification record.

The [[research/spine_potential/g1_tower_kill_l527/residue_lifts/interface|lift interface]] is checked on actual seeds 7 and 27
through 80 reset cuts and on 40-cut h=3, strict TM, and irregular words.
The quotient recurrence, ternary class, nested residues, and one original
bank are tested explicitly. Control cycles retain their stabilized banks,
including the multiplier-five state congruence.

The packet checks test all 2046 nonempty proper subsets of each eleven-term
row for three ten-row prefixes, realized with terminal oddness fixed. The
joining-bank product identity uses Fractions. Integer dynamic programming
optimizes every consecutive partition with 1 through 8 groups at lengths
24,48,96 for three words. It does not establish an infinite grouping bound;
that is proved in L3232. Positional sharpness gaps are constructed at
parameters D=32,128,512,2048,8192,32768, with next depth D+1 and the
stronger depth-D domination constraint. Domination and toll bounds are exact.

The window checks construct the three terminating witnesses documented on
the interface page, prepend inverse blocks, and check depth, pd, D3,
state, and stable congruences. They include the seed-9 counterexample to
preservation of pd annotations by a least prefix lift. The universal
window result is the proof of L3230, not a consequence of these examples.

Theta checks compare 32 phase identities and exact bank truncations;
24 shifted and 20 iterated branching identities; shift sets through
256 states; operator products through 128 terms and their explicit false
numerical-product alternative; 64 nonperiodicity witnesses and a passing
period-three control; all 16 inverse-phase tests; and seven primitive-height
comparisons. Floating logarithms only describe output and never decide a
check. No irrationality or positive-integer exclusion is asserted.

The six [[theory/g1_tower/residue_lifts/_index|claim proofs]] state the universal mathematics and
its limits. Their standing remains author-recorded.
