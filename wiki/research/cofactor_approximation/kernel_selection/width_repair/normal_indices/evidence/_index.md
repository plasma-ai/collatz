---
name: research/cofactor_approximation/kernel_selection/width_repair/normal_indices/evidence
title: "Boundary and normal-index evidence"
desc: "Exact retained pairs, finite binary sources, primitive minors and ordinary controls."
tags: []
sources: []
created: 2026-10-28T22:15:00Z
updated: 2026-10-28T22:24:28Z
---

# Boundary and normal-index evidence

[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/_index|..]]

[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/width_repair/normal_indices/evidence/main.py`
from the repository root. The same full check works with `python -O`.
It uses the prepared Python environment and python-flint, normally takes
under two minutes, and fits within 4 GiB. Every obligation has an explicit
failure path; a nonzero exit is required on failure. Generated products
are disposable files under ignored `output/`.

The entry point checks eight boundary identities, fifteen retained finite
gcd pairs, fifteen first-discrepancy determinant identities, four native
cycles with every parity guard, sharp-evaluation and constant-reduction
examples, four finite-height interval endpoint pairs, 36 same-tape kernel
tests and 336 normal-index tests. There are 296 nonsingular certificates.
The four finite binary sources also replay all 1040 literal seven-step
blocks, checking each parity guard and each physical endpoint x=36v-5.
All arithmetic assertions use integers or rational numbers. Printed
logarithms are diagnostic only. The tests establish finite statements,
not the universal suppliers in the owning argument.

The mathematical inputs are:

- `assets/boundary_pairs.json`: four pairs constructed from exact ordinary
  ternary nullspaces at (b_0,J)=(3,12),(7,18),(106,16),(1000,20). Both
  members are doubled to test nonunit leading gcds. Four further pairs
  are read from the adjacent width-repair `assets/shift_pairs.json`.
- `assets/gcd_pairs.json`: fifteen actual short pairs on the ternary
  sources b_0=1,7. The checker uses their actual degrees, independently
  recomputes their gcds and checks every claimed zero shift.
- `assets/binary_sources.json`: four tapes of length 260, their finite
  positive source b_0 and the corresponding original v_0. The families
  are seeded random, a period-29 terminal defect, two defects in that
  period, and the mechanical word of slope sqrt(2)-1. Source residues are
  reconstructed and every ordinary endpoint is checked. These are finite
  sources. Zero continuation is separately shown to leave the integers.
- `assets/primitive_height_witness.json`: the exact primitive relation,
  determinant, full minor gcd and source value at r=128 on the random
  tape. The checker recomputes them and verifies the norm lower bound;
  a cached success record is not used as a check.

The normal-index code computes every signed minor separately for r<=12.
For larger r it verifies exact rank, a primitive integer kernel vector
and one nonzero minor; one-dimensionality then determines the common
integer multiplier of all minors. This certifies the complete gcd. It
does not infer minima from a failed lattice reduction search. The
one-dimensional primitive-height counterexample needs no LLL search.

The finite selector diagnostics reuse the adjacent `width_tools.py` for
exact matrices and rationally spanning kernel vectors. Norms of these
vectors are upper bounds; the code never turns the number of short LLL
basis vectors into a nonexistence assertion. The other helpers and all
required inputs resolve relative to their own files in an ordinary clone.

These checks are author evidence. They confer no independent tier and
do not replace the written proofs of the conditional infinite statements.
