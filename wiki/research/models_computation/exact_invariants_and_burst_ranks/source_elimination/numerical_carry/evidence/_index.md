---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence
title: "Numerical-carry exact evidence"
desc: "Portable exact carry, anchor, inverse-minimum, two-block and terminal-closure checks with complete finite reductions and explicit all-length scope."
tags: []
sources: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-30T01:27:00Z
---

# Numerical-carry exact evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/main.py|main.py]]: ...

***

Run the entire exact author check from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/main.py
```

The default is the full check. A clause can be selected with
--group bank, anchors, minimum, normal, terminal or middle. There is no reduced
quick mode. The only dependencies are Python's standard library and the
repository's installed tools package. Every input is an explicit ordinary
integer, finite domain or native word in the retained code. No output file,
scratch path, external service or unretained witness is read as a premise.

## Coverage

| Group | Complete checked domain and purpose |
|---|---|
| bank | 11,088 literal-versus-carry parser panels, all 84 witnesses; all 26 complete smaller-original paths below 27; the nonnative relaxed carry at v=10; four control cycles; two distinct large originals and the full-clock nonpower donor. This supports L13038 and L13039 and the linked calibration. |
| anchors | Every S_k=3^k-1 for 1<=k<=527 and every rational x_h=3^(-h)-1 for 1<=h<=256, with native clocks, first ordinary integers and exact charges; the adjacent rational mergers in that range. These are the finite observations on the anchor page. |
| minimum | The 16 exact shadow bounds; 2,592 comparisons with an independent literal recurrence; t* minima at even budgets 3,4,6,8,10,12,14,16; distinct t0 minima at 4 and 8; the N+1 comparison anchor at 4,8,12,16 with the unchanged price. Monotonicity and the attaining 3-E and 0-E words supply every intervening budget in L13040. |
| normal | The entire one/two-even-block family with total E budget 64, including every eligible reserve and odd count, with 1,447 two-block candidates and exact minimum n. It also runs 1,008 literal normal-form panels with 9 payers and the shared terminal/control comparisons. The general normal form in L13041 is proved algebraically. |
| terminal | 6,320 ordinary literal terminal panels with 242 affordable pairs; all six fixed intermediate closures for first E lengths at most 3; the first-length-4 reserve cutoff at 3,786; all remaining 3,785 positive reserves at precision 3,794, with 1,224 small finite-log checks and 42 direct high-precision modular guard replays. The closing and jump theorems in L13042 justify the all-length conclusion of L13043. |
| middle | 1,275 literal three-block compositions; all 64 specified middle states with 1<=d<=8, 1<=e<=4 and two least-root representatives. The 24 nonunit states have no terminal odd inverse; each of the other 40 closes at ternary precision 3,784 through 3,787. All 15 price candidates fail. Only those middle states are covered. |

The terminal and normal groups also replay the full 3x-1 cycles through
5 and 17 and 5x+1 cycles through 13 and 17. The literal 5x+1 payer
7 --O E--> 9, affordable to original 8, refutes transplanting the
3x+1 necessary inequality s<v to that control.

## Exact arithmetic and refusal behavior

The exponent N=527+243*2^3940*(7429+2^2048) is stored as an ordinary
integer. The much larger 2^N is never expanded. States use exact
rational affine coefficients, modular exponentiation and certified
bit-length comparisons. The minimum recursion uses the proved shadow
cutoff, not a chosen odd-run truncation. The terminal calculation
computes least positive ternary exponents and finite modular logarithms;
the mathematical proof explains every omitted precision and series tail.

All failed obligations exit nonzero, including under Python -O. A state
cap, valuation cap, unresolved finite trajectory or insufficient closing
precision is a failure, never a complete negative answer. The shared
Checker records the requested groups, and their internal obligations use
explicit checked exceptions. No bare assertion is a verification step.

Disposable results go only to ignored evidence/output/. They may be
deleted; the entry point recomputes them. Expected full runtime is under
six minutes on a comparable host, with memory below 1 GiB. The repeated
terminal logarithm calculations in the middle group dominate the runtime.

## Mathematical scope

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/_index|The research sketch states every open link and the exact role of the six claims]].
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/calibration|The full-clock calibration explains why nonpower originals and nonzero numerical defects must remain admissible]].
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/anchors|The anchor analysis gives the finite charge tests and the proof of denominator clearing without an all-anchor convergence claim]].
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/middle_states|The middle-state page defines the complete finite panel and the terminal reductions used for each member]].

These are author checks, not independent verification. L13043 excludes
only genuinely separated two-even-block words with first length at most
four at the displayed actual source segment. The zero middle odd run,
larger first blocks, additional even blocks and later source segments
remain outside that statement. No universal acquisition theorem, pillar
result or proof of Collatz follows from these checks.
