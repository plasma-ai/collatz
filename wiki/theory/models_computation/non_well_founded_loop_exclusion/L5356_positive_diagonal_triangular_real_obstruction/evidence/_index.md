---
name: theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/evidence
desc: "Exact expanding integer fibers and rational triangular-product identities."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T21:01:43Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
It checks every residue modulo 2^s for 1<=s<=6 and four odd-block lengths,
then checks the dimension-three formulas on all binary words of length
at most eight, the exact binomial formula for critical Jordan chains in
dimensions two through seven, and a four-dimensional contracting bridge. All arithmetic is integral or rational. The proof, rather
than these finite checks, supplies the limiting and normality arguments.
The length increase is checked for block lengths 16, 32 and 64. A block
of eight odd steps need not outweigh the fixed initial parity prefix;
the proof only requires expansion as the odd block length tends to infinity.
