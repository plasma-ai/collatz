---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence
title: "Exact checks for source-aware terminal lifts"
desc: "Reproducible integer dual certificates, whole-source images, packet bounds and finite control checks."
tags: []
sources: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T12:26:04Z
---

# Exact checks for source-aware terminal lifts

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/main.py
```

The repository Python environment provides python-flint for exact HNF,
integer matrices and rational polynomials. The remaining arithmetic uses
Python integers and fractions. The program uses one arithmetic thread and
normally finishes in about two to three minutes. It writes no success artifact and needs no
private path, internet access, cached Gram inverse or Lean build. Its
`--quick` mode has the same coverage as the default full check.

The first seven legs check 4096 binary reciprocal inputs, the extremal series,
eight packet bases at four weights, six sparse proxy examples, every
coefficient of the specified quotient transitions, all 1448 finite GE
source-bound inequalities, both integer-dual certificates, whole-source
pair and triple images, eight native price rows,36 fixed-dimensional
product examples, and the declared repetition/balance/rational domains.
All failures produce a nonzero exit, including under Python's `-O` mode.

`assets/dual_certificates.json` retains only the final words,D,V and strict
lower thresholds. The verifier regenerates the fixed-source words,
certifies the unimodular kernel transformation, and checks the integral
pairings and rational norms directly. A former weighted-Gram search is
irrelevant to these checks.

`assets/native_rows.json` holds primitive canonical rows and the two
previously retained primal witnesses. Their provenance is the canonical
source-remainder construction of L11599 and the directional primal-dual
evidence of L8202. This verifier proves their kernel, source and price
properties; it does not repeat the independent optimality comparison.
`assets/source_images.json` supplies the exact HNF images to reconstruct;
the path, kernel and images are recomputed. `assets/finite_product_inputs.json`
keeps the exact originals, burst parameters and primitive content, all of
which are recomputed. `assets/control_inputs.json` fixes the finite control
domains and witnesses, including the original ordinary lifts. No cached
PASS field is a premise.

Five further legs retain the native-direction and source-dual tests:

- `assets/joint_lifts.json` and `assets/nested_prices.json` contain 15
  weighted l1 optimum certificates: primitive primal rows, exact rational
  supporting forms, spanning kernel bases and integral image generators.
  `util/native_charge.py` reconstructs the entire original path and both
  affine-bank coefficients, checks every constraint and verifies the lower
  bound on the full rational kernel. No numerical optimizer is imported.
  These include the strict unrestricted width-growth counterexamples at
  original27,N26,N28 and original837799,N84. Old reference prices come from
  feasible rows in `native_rows.json`; their optimality is not needed for
  those strict counterexamples.
- `assets/source_fibers.json` and `assets/source_zero_optima.json` retain
  the preceding fixed-value lifts and their complete source-zero repairs.
  Both source-zero optima have exact primal-dual certificates. Selected
  image-generator preimages are not claimed to minimize their fiber norm.
- `assets/source_dual_minima.json` contains seven intrinsic first-dual
  minimum certificates on the unchanged ceiling source2 at N24 through72.
  `util/source_duals.py` checks the actual source functional, whole rational
  kernel, primitive value1, corank-one zero rows, supporting form and strict
  norm comparison. `assets/source_dual_tests.json` keeps the finite GE
  examples with a shorter independent coordinate functional.
- `assets/source_repairs.json` records the exact coherence, drift, CRT,
  nonlinear-residue and original-block inputs. The checker recomputes all
  these integer fields. The source-dual perturbation has exact rank three
  at N8 and N10. All60,140,220 ordinary steps of the three block witnesses
  are checked, with their proper cosets and original offset banks.
- `util/residue_wraps.py` enumerates all literal words of lengths h+1 for
  h1 through6 in each required chart and in the3/2 control. It checks all
  charged depths and shifts on the retained sources, the common rank-one
  high-wrap ray at ceiling source2,N24, and the actual GE quotient witness
  with initial quotients0,0,1 and carries0,128. These probes regenerate
  their data and write nothing.

The optimum assets were discovered by numerical active-set searches and
then converted to exact rational certificates. Only the latter are retained
as required evidence; discovery acceptance is not an obligation. The literal
source witnesses and tables were constructed by exact residue arithmetic.
Both the ordinary invocation and `python -O` run all12 legs and must pass.
The short coefficient and burst-six comparisons in the mathematical account
are exposed integer inequalities; no cached diagnostic decimal is a premise.

The infinite reciprocal, proxy, gluing and terminal-rate statements rest
on their written proofs. These finite checks are not independent review,
and prove neither L529 nor any infinite binary-chart exclusion.
