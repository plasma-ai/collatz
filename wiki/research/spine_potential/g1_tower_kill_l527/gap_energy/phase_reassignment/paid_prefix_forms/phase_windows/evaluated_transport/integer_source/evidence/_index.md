---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/evidence
desc: Exact source-class counterexamples, full pd rows, occupation bounds and controlled native grammars.
tags: []
sources: []
created: 2026-10-28T23:00:53Z
updated: 2026-10-28T23:18:54Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/evidence

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/evidence/main.py

The repository environment and Python standard library suffice. The entry
point uses Checker, runs all three checkers with python -O, and fails whenever
an obligation or subprocess fails. Expected runtime is below one minute
with a 2 GiB ceiling. --quick retains the full small suite. Output goes
only to ignored evidence/output; no success log is a required input.

## Domains and obligations

The source checker solves the hidden-initial-phase congruence at
g=3,4,5,6,7,8,12,24,48,96, and executes the full terminating orbits for
g=3,...,7 to identify globally pd rows, including every shallow letter.
It checks complete row identities and luck, the seed-21819 norm ratio
and grouping failure, and the affine Delta(7)=0 control. Source-scope
tests cover positive seeds below 100, five-chart seeds below 80, the
negative zero-bank row, the m=2,...,6 bank-norm family, seven constant-depth
escape residues, and restricted eligibility at N=1,2,4,8. It reconstructs
512 logarithmic-depth critical rows, 256 nonlinear nonrepeated rows and
twelve exact positive prefix residues. All failure branches are explicit.

The occupation checker reconstructs complete pd segments of the terminating
orbits from 7,27,703,21819,77031 and the initial-phase fixtures g=3,4,5.
It verifies the rational depth weight, the exact additive product, and
weighted distinct-state packing. It rejects the same packing applied to
eighteen repetitions of the 1-cycle and permits the actual repeated bank
at different depths from seed 7. It constructs 1,024 slow balanced rows
and 256 nonlinear growing-phase rows. Prefixes of lengths 16,64,256,1024
for the former and 16,64,128,256 for the latter are reconstructed with
the terminal odd-bank bit and checked by independent forward orbit execution.

The exact product is repeated on the negative-toll cycle through 17 in
the x-1 chart and 25 five-map rows from 7 in the 3x+1 chart, including
every mod-3 chart restriction. Whole-prefix grouping checks both full
primitive norms and gcd refunds on seed 21819 and nonlinear prefixes
of lengths 2,4,8. The affine zero at seven is checked again.

The epoch checker retains all original-column lifts and boundary
connectors when partitioning seed 21819 and nonlinear prefixes of
lengths 2,4,8,12. At each fixed triple count it minimizes the exact
exponentiated price for epsilon=1/64, comparing the dynamic program
with every partition through eight rows. It repeats this operation on
two negative-toll rows from 17 and eight five-map rows from 7. Every
primitive outside factor and gcd is recomputed; the unknown constant
per triple is kept separate, not estimated by this test.

## Arithmetic, dependencies and limits

All decisive comparisons use integers or fractions. Floating logarithms
display diagnostics only. Constructors and parameters are in the retained
helpers; no machine-local path, external data, random search or archived
output is required. The native helper contains only shared row and prefix
arithmetic, with optimization-safe guards.

The written proofs, not finite tests, establish unbounded families,
occupation limits and nonrealizability consequences. The evidence does
not supply an H1 orbit, an upper signed-transport price, independent
verification or a higher claim tier. The parent
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/evidence/_index|transport evidence]] retains the full cubic
and two-phase ledgers; this suite does not replace their checks.
