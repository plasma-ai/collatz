---
name: theory/models_computation/source_elimination/L10054_binary_ceiling_survivors
desc: The open positive-integer two-block survivor question is exactly a two-residue stopped approximate-multiplication problem.
tags: []
sources: []
id: L10054
statement: "GE_bin: no ordinary positive integer has an infinite shortcut parity word in {1101110,1110110}^omega, where 1 is the odd (3x+1)/2 branch and 0 is the even x/2 branch. Equivalently, every positive integer v eventually leaves the residues {18,87} modulo 128 under iteration of v -> ceil(243v/128). The whole positive-integer assertion, including aperiodic survivors, is open here."
status: open
depends_on: []
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T20:21:08Z
---

# theory/models_computation/source_elimination/L10054_binary_ceiling_survivors

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10054_binary_ceiling_survivors/_equivalence|_equivalence]]: Exact native maps, the after-first-block integer lattice, both directions of the stopped-ceiling correspondence and its limitations.

***

The [integer equivalence](_equivalence.md) is proved by exact native
maps and the entry lattice after the first block. It does not prove
the survivor exclusion. Eventual periodicity, rational returns, finite
binary coverage and almost-sure coalescence leave this target open.

The parameter case is DM(243,128,{18,87}) of the stopped map (1.1) in
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas–Mossinghoff's approximate-multiplication problem]].
The general conjecture posed there implies this case. No reverse
implication to the general conjecture is asserted. Collatz implies
GE_bin because each allowed seven-step map strictly increases positive
inputs, but no implication from GE_bin back to Collatz is proved.

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part power`
to check the exact maps, native residue classes, integer coordinate
identities and finite counterexamples. This computation does not decide
the all-height target.

## Roadmap

The missing input is a positive-integer exclusion for both allowed
ceiling residues at all heights. The
[[research/models_computation/native_quotient/_index|whole-source sketch]]
retains this as a separate obligation. A finite-cylinder minimum
criterion and the failure of periodic-only exclusion are recorded in
the equivalence page.

[[theory/models_computation/source_elimination/L10055_signed_binary_survivors/_index|The signed-coordinate theorem]]
retains both state orientations and proves a repetition constraint. The
[[research/models_computation/native_quotient/_integer_survivors|exact lift recurrence and its scalar counterexample]]
show why finite native lifts and multiplicative minimum-height estimates
do not currently give the required all-height exclusion.
