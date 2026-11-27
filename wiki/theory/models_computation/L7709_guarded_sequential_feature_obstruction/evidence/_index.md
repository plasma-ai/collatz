---
name: theory/models_computation/L7709_guarded_sequential_feature_obstruction/evidence
title: "Exact feature-balance replay"
desc: "Three transition tables and a positive 228-edge integer combination certify the fixed-machine obstruction."
tags: []
sources: []
created: 2026-10-27T12:10:11Z
updated: 2026-10-27T12:10:43Z
---

# Exact feature-balance replay

[[theory/models_computation/L7709_guarded_sequential_feature_obstruction/_index|..]]

[[theory/models_computation/L7709_guarded_sequential_feature_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L7709_guarded_sequential_feature_obstruction/evidence/main.py
```

Full and `--quick` have identical coverage and normally take a few seconds.
The replay uses Python integers only and no optimizer. All obligations remain
active under `python -O`; changing a witness coefficient is checked to fail.
This is author evidence, not independent verification.

The exact inputs are:

- `assets/projective_0.json` and `assets/projective_1.json`: complete
  15-state and 21-state ternary transition tables, normalized projective
  states, reachability words, and natural transition/final weights.
- `assets/mod8.json`: the residue update \(r\mapsto3r+d\pmod8\).
- `assets/feature_balance.json`: all 228 literal source/target/coefficient
  triples, with a positive integer coefficient on every edge. They were
  obtained by finite linear-program support discovery followed by exact
  rational elimination and clearing denominators. The replay does not use
  the discovery verdict or a cached success summary.
- `assets/tropical_model.json`: the original two-coordinate, three-state
  max-plus parameters, all 25 training sources and eight failed later edges.
  A parameter of minus one denotes an absent transition, never a finite
  negative weight.

The verifier enumerates the product in breadth-first digit order, checks
230 states and all 920 zero feature coordinates, verifies both parities
occur, and checks the displayed source, target and coefficient maxima.
The two-component product has 44 states. Every transition of both projective
closures is checked, as are reachability, shortest-prefix reweighting and
finite output. The closure identities give exact function equality at all
canonical words; evaluations at every integer from 2 through 9999 provide
an additional cross-check. The model passes its 25 training edges and first
fails at \(43\to65\), with tuples \((7,3)\to(8,7)\).

The same replay reconstructs two literal cycles for each signed and quinary
control using their native quotient and odd suffix. It also checks the
diagonal sparse-matrix family with normalized states \((0,-k)\) and its
failure at \(5\to8\). The symbolic family in the
[[research/models_computation/automatic_order_compatibility/sequential_ranks|construction account]]
shows why finite projective closure is an additional hypothesis.
The parity-count calibration at 1564063 is replayed to one, verifying
197 odd steps, 136 even steps and ternary length 13. This checks the single
trajectory used to explain why an unrestricted intercept prevents inferring
a coefficient lower bound; it is not an extremal stopping-time census.

The mathematical bridge from the integer identity to exclusion of arbitrary
signed linear lexicographic tuples is the
[[theory/models_computation/L7709_guarded_sequential_feature_obstruction/_proof|positive-combination argument]].
The checker neither constructs a global Collatz comparison nor excludes
other transition structures.
