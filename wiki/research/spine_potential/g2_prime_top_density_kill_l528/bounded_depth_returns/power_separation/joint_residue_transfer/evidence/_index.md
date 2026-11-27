---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence
title: Evidence for the joint residue constructions
desc: Reconstructs the fixed histories, finite band censuses, exponent carries, canonical inverse and entropy certificates without reading cached successes.
tags: []
sources: []
created: 2026-10-27T09:08:46Z
updated: 2026-10-27T09:11:49Z
---

# Evidence for the joint residue constructions

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/produce.py|produce.py]]: ...

***

The entry point [main.py](main.py) checks finite supporting calculations
for L4750, L4751 and L4753 and the finite tests of the open L4752 and
L4754. It supplies no independent review and no asymptotic correlation
bound. Every accepted cut is replayed on its own fixed positive root.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/main.py
```

The full check uses exact Python integers and fractions, the standard
library and the repository Checker harness. Allow several minutes on one
CPU, primarily for the original-root replay, the large powers and the
band-83 enumeration. Memory is below 4 GiB. The optional `--quick` omits
large fixed powers and nonpowers, the original-root replay and the largest
band censuses; it explicitly reports reduced scope. Failure exits nonzero
also under Python optimization. Disposable output is written to
`output/checks.json`; no cached output is read.

## Checked clauses and inputs

- [util/cuts.py](util/cuts.py) reconstructs the two powers a=40806 and
  a=1778076; the nonpower integers from the existing terminal-bank
  `evidence/assets/weak_fake.json` and `strong_fake.json`; all six fixed
  periodic boundaries in [the dictionary](../periodic_coverage.md); and
  the a=40806 original root R=(28*16^a-8)/11. It verifies carry splits,
  row elimination, determinants and valuations. Consecutive pairs are
  exhaustive for the weak nonpower and sampled every 97 cuts for the
  strong nonpower, with initial/final pairs also retained. Actual future
  generation is complete for both. Large inputs resolve from this file's
  repository ancestors, independently of the working directory.
- [util/p5.py](util/p5.py) checks 63,488 terminal-cylinder comparisons,
  504 logarithmic phase extensions, ten actual tail cuts, the low-state
  counterexample, both literal dynamical controls, and full P5 censuses
  at b=10,12,16,18,30,37,56,83. It independently compares direct integer
  scans at b=10,12,16 and reconstructs periodic coefficients and the
  constant-four and deep-buffer finite lifts. Exact profile ratios are
  calculated from fresh census results in memory.
- [util/grammar.py](util/grammar.py) checks P5 multiplicity through K=32
  and complete inverse trees through K=18; the canonical grammar and
  state counts on 46,363 formal words with 2<=K<=20; the Haar recurrence
  against all residues for each 1<=T<=12 and all three states; and full
  G censuses at b=10,12,18,30,37,40. The b=30 full hit and all fixed
  power, nonpower and periodic fixtures are replayed. The entropy signs
  are checked by integer powers, and the four-codeword witness of L4753
  is reconstructed from its exact cylinder and replayed.
- [util/code_search.py](util/code_search.py) supplies an exact carry
  dynamic program, the complete 19/12 enumeration and literal replay of
  the 539 height-edge roots in the 68/43 instance. The 68/43 interior
  remains unresolved. No solver conclusion is required for `main.py`.

The canonical nonpower inputs remain with
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/_index|the terminal-bank evidence that owns them]].
All other required inputs are the displayed integers, finite words and
bounded domains in these pages and programs. No saved-success file or remote input is required.

## Optional discovery search

The repository's `z3-solver` dependency supports [produce.py](produce.py).
It is optional discovery, not a theorem checker. For the unresolved case:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/produce.py --large --taper --timeout 20000
```

It is single threaded, with a solver memory cap of 1536 MiB. The timeout
is milliseconds. Without `--large` it uses the 19/12 cross-check; without
`--taper` it uses the fixed-width representation. SAT witnesses receive
ordinary-integer replay. Unknown and uncertified UNSAT do not discharge a
mathematical obligation. Output goes to stdout and may be saved in ignored
working storage. The fixed finite instance and its exact root interval are
specified in [the coverage analysis](../h2_coverage.md).
