---
name: research/g0_cycles/shared_integer_values/closed_subsolutions/evidence
desc: >-
  Exact prefix-envelope constructions, physical controls, critical floor
  replay, literal-return windows and signed residue carries.
tags: []
sources: []
created: 2026-10-28T00:02:33Z
updated: 2026-10-28T00:02:33Z
---

# research/g0_cycles/shared_integer_values/closed_subsolutions/evidence

[[research/g0_cycles/shared_integer_values/closed_subsolutions/_index|..]]

[[research/g0_cycles/shared_integer_values/closed_subsolutions/evidence/main.py|main.py]]: ...

***

This is author evidence for
[[research/g0_cycles/shared_integer_values/closed_subsolutions/_index|closed subsolutions]],
[[research/g0_cycles/shared_integer_values/closed_subsolutions/literal_descent|literal-return tests]],
L8660's finite calibrations and the explicit counterexample L8661.
From the repository root run

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/closed_subsolutions/evidence/main.py
```

The default checks all clauses listed below. Allow a few minutes and
provide a C++17 compiler as `c++`; the scalar floor sweep compiles under
ignored `output/`, and its binary is removed afterward. Python integers
and fractions perform all source arithmetic and final row checks.
Overflow, timeout, exhausted search caps and failed exact obligations
give nonzero exits. All checks remain active under optimized Python.
No network, private path, cached success log or held paper is required.
Outputs are disposable, under ignored `output/` only.

`--quick` skips the 93474-word census and the compiled reconstruction
of the critical greatest floor-cycle and its odd/valuation projections.
It retains the small scalar comparisons, all five lanes, exact replay
of every critical witness row and weighted deficit, all prefix tests,
all literal correction windows and all signed residue tests. A quick
critical row replay verifies feasibility and the stated losses, not
greatestness of the retained large vector. The reduced scope is printed.
Both modes replay all six physical controls, and both need the compiler
for the small and lane comparisons.

## Defining inputs and fresh checks

`assets/depth4_countermodel.json` contains the 29 labels, the 29 integer
values and their losses. It is the explicit path beginning at 463,
closed back to 463 instead of its actual endpoint 479. The constructor
regenerates it and checks equality, all rotated prefix domains, greatest
depth-four status and depth-five emptiness. It is a defining witness,
not a saved verdict.

`assets/critical_floor.json` contains all 47468 coordinates of the
greatest ordinary floor-cycle for the source with E=75235 and marks
{1,5,6,11}. Its word is reconstructed from that formula in the code.
Both modes check all closed rows, source upper bounds, exact loss
counts and the weighted-deficit identity. Default mode independently
reconstructs the greatest vector by scalar iteration and compares the
entire vector. The witness supplies the exact seed of the finite
literal-correction tests; no transient discovery output is consumed.

## Coverage

`util/floor_cycles.py` constructs the six physical cycles: 3x-1 at
5 and 17, 5x+1 at 13 and 17, 3x+5 at 187 and 3x+59 at 217.
It retains each multiplier and forcing in the exact closed rows and
valuation test. Positive-D controls have their own greatest constrained
source with zero loss. Negative-D controls use the sign-dual row
identity. The full finite scan covers every primitive composition with
1<=K<=11 and E equal to floor(log2(3^K))+1 or one more, without
quotienting by rotation. It checks 93474 words and no positive
valuation-constrained subsolution with minimum at least three. This
finite observation does not cover the 17-row countermodel.

On the same words it also reconstructs the ordinary and odd scans:
one integral word, 64053 nonintegral zero ordinary vectors, 29420
nonintegral nonzero ordinary vectors, and 1535 nonintegral words with
a positive odd subsolution. These are finite failure diagnostics,
not a density estimate or a uniform exclusion theorem.

`util/floor_tests.py` compares the compiled scalar iteration with
coordinatewise Python propagation on three explicit words in all three
modes, checks the 17-row single-slack countermodel, and constructs the
five exact lane fixtures. The default also reconstructs all three
critical modes. Its whole large computation is single-threaded.

`util/odd_segments.py` follows every odd start 3<=n<10001 to one,
retaining all contracting-affine, nondecreasing-endpoint prefixes,
with a guard of 1000 odd steps. It constructs 148 segments anew.
`util/prefix_envelopes.py` checks their first empty depths, retaining
the full depth-four witness. It also constructs the critical source's
envelopes at depths 5,8,16,24 and checks their empty stopping sweeps
189,7,1,0. These are finite checks; no universal depth-five bound is
inferred.

`util/literal_slack.py` checks the genuine D=1631 return, every new
row and its original maximum decrease. It runs the finite cyclic
constraint solver on the critical seed in all three stated lattices
and windows, with the previous forcing exponent retained in the
state, including the last recovered label. No candidate survives those
windows; neither this failure nor the rational calibration is an
integer-source-wide existence or impossibility result.

`util/least_residues.py` transports the single initial residue through
the entire critical word at sufficient precision, checks divisibility
and closure, and verifies the exact signed carry counts. It repeats
the offset-59 physical control. The small word (1,1,3) refutes
nonnegativity of the least-residue carry.

The general max-closure, overlap divisibility and conditional integral
descent arguments are written proofs. Successful finite checks do not
settle their open strictness or supply questions and do not award an
independent verification tier.
