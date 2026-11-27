---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/evidence
desc: "Portable exact boundary, pole, graph and seed checks with complete inputs, fresh compilation and no cached-success dependency."
tags: []
sources: []
created: 2026-10-28T19:10:21Z
updated: 2026-10-28T20:45:23Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/evidence

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/evidence/main.py
```

The full check is the default; there is no reduced quick mode. It requires
the prepared Python environment, SymPy and a C++17 compiler. It is single
threaded, uses less than 1 GiB and ordinarily takes under a minute.
All Python obligations remain active under `-O`. The C++ implementation
is embedded in the retained helper and rebuilt on every run.

The inputs have the following roles:

- `assets/boundary_carry_inputs.json` retains complete source words,
  forcings, full admission moduli and the 22 bounded empty-face examples.
  The source equations, counts and witnesses are recomputed.
- `assets/maximum_face_expected.json` specifies the four complete
  fixed-count faces, their exact counts and best retained targets.
  Enumeration counts face memberships, including duplicate words that
  occur at different choices of free edges.
- `assets/boundary_kernel_expected.json` specifies 24 complete graph
  patterns and exact expected statistics and witnesses. Every graph is
  rebuilt; an expected record or saved success output is never accepted
  without recomputation. Empty phase intervals certify acyclicity directly;
  their skipped edge scans are represented by null, not zero.
- `assets/source_current_expected.json` specifies eleven complete native
  source-current graphs and eleven unit-forcing comparisons with every
  normalization defect retained. The replay computes three seed weights,
  escape-rank pairings and all surviving basin masses from scratch.
- `assets/literal_mixture_inputs.json` holds thirty exact pole-eight
  mixture certificates, two pole-four separating functionals and the
  nonbinary rank guard. Every component word, rational coefficient,
  complete integer cycle, forcing coordinate and cofactor coordinate is
  checked. No numerical optimizer or cached feasibility result is used.

The boundary leg reconstructs the source and target equations, complete
G241 exchange minimum, lowest-bit legality tests, full-modulus congruence
failures and the relation-lattice and dyadic-norm calculations. The pole
leg enumerates words of lengths 2 through 7 with letters 1 through 4,
containing a one and another letter, at three dominating poles each:
55,674 cases, of which 102 are scalar-literal. It also checks two-factor
Mersenne products with exponents through 30 and the exact native controls.

The graph leg audits every finite escape rank and every cyclic-basin edge.
The two largest graphs have 40,851,250 and 43,696,787 vertices. Nine
smaller graphs also receive structurally separate Python indegree pruning.
Every retained cycle is independently reconstructed as exact integer
3x+c rows. The final leg completes all 1,728 declared source-coordinate
seed walks, with no unresolved walk accepted as a failure or success.

The source-current leg audits all 22 additional graphs, including those
with an empty phase, and checks the complete dual identities. Its integer
threshold ceil(M/c) and general strict-maximum interval retain every
permitted odd state in the normalized comparison. The mixture leg
reconstructs the complete 24-source binary census through K=12 and six
explicit larger sources. Sixteen do not admit any one-exit target. The
negative legs check every strict admitted word in the two separator cells
and all 3003 words in the nonbinary guard. Positive-cofactor and geometric
smoothing controls retain their distinct limitations.

Python uses unbounded integer and rational arithmetic. The C++ graph
implementation uses unsigned 64-bit integers; the entry point checks its
input ranges before invoking it. The fixed graph-size ceiling is a failure
condition, never a certificate for an unprocessed graph. Disposable code,
executables and computed output stay under ignored `output/`.

These tests support the exact finite statements in the
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/maximum_returns|maximum-return experiments]]
and test instances of L2948 and L2949. Their infinite statements are
justified by their written proofs. No ordinary-source selector,
independent review, verification tier above author standing or solution
of L526 follows from a successful replay.
