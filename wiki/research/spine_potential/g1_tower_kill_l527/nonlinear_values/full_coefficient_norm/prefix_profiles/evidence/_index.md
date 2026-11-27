---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence
title: Exact evidence for paid prefix profiles
desc: |
  Portable reconstruction of graded lifts, original-prefix valuation, residue covering, degree release and signed products.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:31:25Z
---

# Exact evidence for paid prefix profiles

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/main.py
```

The default run is the full check and takes several minutes. It uses exact
integer/rational arithmetic and one-threaded python-flint. Failure guards
remain active under optimized Python. The helper package reads maintained
word and full-coefficient definitions from the sibling evidence directory,
by paths relative to its files. No workspace path or private input is used.

`assets/witnesses.json` retains ten complete base source lifts and three
odd-content source spaces, including every original coefficient vector,
actual numerator, full image, content, cost, order and combination input.
These are mathematical witnesses extracted from deterministic integer
kernel reduction on the parameter sets below. `util/witness_checks.py`
reconstructs their contact equations, actual numerator, full evaluation,
content and prefix valuation directly, without rerunning lattice reduction.
The asset is not a success summary.

The full run then reconstructs these finite domains:

- Original cubic renewal at every horizon $M=27,\ldots,71$, on strict TM
  and the specified shallow-burst word, retaining exact graded exclusions.
- Cubic residue-cover combinations at $(L,M)=(10,27),(15,42),\ldots,(40,117)$,
  and all triples of evaluation vectors in $\mathbb F_3^3$.
- Both offset signs, multipliers three and five, with the exact integer
  bank, source coefficients, actual roots and nonzero-value ceilings.
- Eight critical depth shifts $-3,\ldots,4$, each through 512 anchors,
  plus the explicit deep-integer reciprocal countermodel.
- Consecutive original-prefix profiles $M=27,\ldots,94$, first with the
  conservative valuation cap and then with the exact uniform ball order.
- Degree release in 64 spaces; actual signed pairs and triples are tested
  for coefficient content, clearing, order and primitive residue guards.
- Primitive polynomials of degree at most four with coefficients between
  minus two and two, for the stated dyadic balls; sharp falling-factorial
  examples through degree 16; independent additional sample integers.
- Eight signed products per retained base space, with factor counts
  $2,3,4,6$, including every formal source coefficient, full norm, content,
  uniform prefix order and the exact common polynomial factor.

All generated JSON and transcripts go to ignored `output/`. The entry point
rebuilds them before consuming them. The infinite norm, order, counting and
product statements rest on their written proofs. These finite checks prove
no cofinal H1 supplier and confer no independent verification tier.
