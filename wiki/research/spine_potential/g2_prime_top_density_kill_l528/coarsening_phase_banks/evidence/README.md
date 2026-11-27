---
name: research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/README
title: Exact finite checks for adjacent coarsening banks
desc: Full finite input domains, exact arithmetic, complete replay command and limits of the ten coarsening-bank probes.
tags: []
sources: []
created: 2026-10-27T10:03:01Z
updated: 2026-10-27T10:49:29Z
---

# Exact finite checks for adjacent coarsening banks

Run the full check from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/main.py
```

The entry point runs all ten probes sequentially. It exposes no reduced mode.
The complete run typically takes under one minute.
All exact inputs are the integer parameters, palettes, words and rational phase
points in `util/`; no cached output is an input. Dependencies are the repository
environment, SymPy and python-flint. Integer matrices, polynomial arithmetic and
fractions are exact. Reported logarithmic surplus intervals have rational
endpoints of width at most $2^{-24}$, supplied by the repository's certified logarithm
routine. Selection and ranking compare exact quality fractions.

| Probe | Finite domain and checked clauses |
| --- | --- |
| `multijump_test` | Scalar jump polynomial identities, the integral ideal $3\mathbb Z$, the two-channel identity on 240 exact phase points, and complete histories of eight specified positive integers in canonical and self normalization. Checks every original affine identity, full denominator clearing, primitive image, and boundary price. |
| `multithreshold_test` | 809 banks on nine specified ordinary sources, seven threshold palettes, stated selected starts and bank lengths. Computes saturated integer kernels and whole-content optima for nonzero source coefficients; checks complete original images, annihilation of every prior row, phase agreement and the common ternary source bound. The source-free constant image is outside the reported optimization domain. |
| `phase_lattice_test` | Seven palettes with 192 initial interior or even-boundary profiles. Records exact Smith diagonals and kernel shapes, including failures of the tested Smith formula. Its rotational covering certificate is a finite phase calculation, not a claim of ordinary orbit occurrence. |
| `boundary_torsion_test` | All 3533 specified subsets of the finite formal alphabets for palettes of widths one, two and three; records saturated target generators and valuation witnesses. Separately checks the actual first firing of two coefficient vectors on the specified ordinary source. Formal row subsets are not called realized. |
| `moving_threshold_test` | 168 banks from the same eight specified source histories. Thresholds are selected from exact even-step boundary events, with or without the target event. Checks full numerator charging at negative levels, complete original rows, saturated prefix kernels and displayed literal image lifts. These displayed lifts are not claimed globally optimal. |
| `source_guard_test` | Nine specified convergent source controls divisible by three, their finite inverse guards and paid forward joins; two tuned phase exponents 89 and 191. Checks the complete inverse words, exact price and source congruence. |
| `proper_height_test` | Four controls in each of two explicit arithmetic progressions. Checks both literal donor words, integer source guards, full common endpoints and the proper-height payment inequalities; the progression of the first donor fixes its full parity residue. Computes full original depth on each convergent control. |
| `phase_kernel_pressure` | 354 exact profiles across eight palettes, including 10092 boundary rows; checks the preceding-cut owner direction, full rational rank and every boundary firing value. Separately tests 56926 chronological banks on eight complete ordinary histories, with 42366 covered banks and 45 covered firings. |
| `chronological_boundary_pressure` | Every proper subset of the ideal rows for the three specified palettes of widths three, five and seven. Separately checks 110818 chronological banks on 240 complete boundary-rich sources, maintaining saturated kernels after every row. |
| `chronological_pulses` | Fourteen exact sources with $2\leq\ell\leq8$ and odd-prefix length $\ell+2$ or $\ell+3$. Generates each long prefix algebraically from its exact parameters, checks all original carries, literal target-eight and target-nine first firings, all-content price bounds and the corrected unit image. Full pd labels use complete ordinary suffixes; two cases have both selected cuts full pd. Includes signed and quinary negative-carry controls. |

The eight recurrent sources are 27, 23547, 837799,
1980976057694848447 and
$7(3^{3a+2}-1)/22-1$ for $a\in\{6,11,16,31\}$.
The additional source used by the fixed-palette test is 401.

Each helper calls the same `Checker` through an explicit obligation function.
It raises immediately when an obligation fails, including under optimized
Python. `main.py` also checks that every leg ran nonempty checks and propagates
the complete verdict. An exhausted finite orbit limit fails; it does not
produce a terminal-depth label. Output JSON and per-leg transcripts are written
only to ignored `output/`, where `summary.json` records replay counts and
elapsed milliseconds.

These computations verify the stated finite domains and exact witnesses. The
universal phase-kernel theorem, arbitrary-prefix bounds and arithmetic
progression conclusions require their accompanying proofs. No finite test
asserts a divergent positive Collatz orbit, a cofinal supplier, a universal
Smith formula or a bound for all chronological target multiplicities.
