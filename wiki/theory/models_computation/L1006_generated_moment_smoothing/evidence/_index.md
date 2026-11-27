---
name: theory/models_computation/L1006_generated_moment_smoothing/evidence
title: "Exact generated-moment evidence"
desc: "Rational cyclic laws and finite branch witnesses; separate optional floating diagnostics reproduce larger finite tests."
tags: []
sources: []
created: 2026-10-25T02:30:00Z
updated: 2026-10-25T02:27:30Z
---

# Exact generated-moment evidence

[[theory/models_computation/L1006_generated_moment_smoothing/_index|..]]

[[theory/models_computation/L1006_generated_moment_smoothing/evidence/main.py|main.py]]: ...

[[theory/models_computation/L1006_generated_moment_smoothing/evidence/produce.py|produce.py]]: ...

***

The default command is `uv run --no-sync python wiki/theory/models_computation/L1006_generated_moment_smoothing/evidence/main.py`.
It uses the shared Checker protocol and explicit exceptions; `python -O`
retains every check. No cached result is an input. The two exact groups use
integers and Fraction throughout the comparisons, with floating conversion
only for descriptive output.

- Positive laws: construct n=1,2,3,4 by exact cyclic geometric resolvents;
  check every adjacent ternary projection and symmetry. Compute primitive
  moments for p=1,2,8,32 at n=2,4 by integer cyclic convolution and Ramanujan
  sums. Check cyclic Pascal formulas for periods 1 through 20, the complete
  32-branch expansion at n=4, its zero first-order term, the quadratic
  bound below four fifths, and failure of the separate-Holder and
  phase-discarding suppliers. The group has 978 explicit obligations.
- Height gaps: reconstruct the original fields at child conductors m=2,4,
  for p=32,64, and exact quarter-geometric resolvents at gaps 0,3,6,9.
  Check the failed sign and constant-margin suppliers, failure of the all-m
  smoothing bound at m=2, its success at m=4, the two coherent-history
  constants greater than 99/100, and the rational conditional-rate constants.
  The group has 985 explicit obligations.

The driver writes only ignored `output/positive_law.json` and
`output/height_gap.json`. Infinite limits, all parameters and the eventual
conditional implications are supplied by the written proof, not this finite
calculation.

## Optional numerical production

`uv run --no-sync python wiki/theory/models_computation/L1006_generated_moment_smoothing/evidence/produce.py` reproduces the
floating full-unit census through n=14 at base three and n=8 at base five,
the quadratic comparisons, the height-gap census through child conductor
m=12, and the actual-boundary power window through n=1024. These diagnostics
require NumPy and SciPy. They write JSON only under ignored `output/`, or an
explicit `--out-dir`. They do not constitute additional exact checks.

The cyclic half-geometric filter discards at most 2^(-128) per application
before roundoff; the quarter-geometric filter has its own finite padding.
The power window uses e=-4096 through ceil(1.7*1024). For starting e>=0,
the missing path mass is bounded by 2^n*(3/4)^(e+4096), as proved in (PQ9).
None of these truncation bounds certifies floating arithmetic. In particular,
the selected power-window ratio is not the whole-unit smoothing ratio.
