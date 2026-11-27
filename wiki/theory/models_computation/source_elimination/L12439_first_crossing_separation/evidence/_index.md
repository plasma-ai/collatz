---
name: theory/models_computation/source_elimination/L12439_first_crossing_separation/evidence
title: "First inverse price crossings cannot expand through the certified clock range: evidence"
desc: "Exact arithmetic and reproducible witnesses for the stated mathematical scope."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:24:54Z
---

# First inverse price crossings cannot expand through the certified clock range: evidence

[[theory/models_computation/source_elimination/L12439_first_crossing_separation/_index|..]]

[[theory/models_computation/source_elimination/L12439_first_crossing_separation/evidence/main.py|main.py]]: ...

***

`assets/log_separation.json` retains the exact separating rational
and its precision/range, not a cached success result. `main.py` rebuilds
the atanh-series intervals with integer division, checks every tail bound,
and checks all the rational inequalities used in the proof. It also
replays a numerical merger and its exact inverse-subtraction identity.
The first-crossing inequality and all-source quantifier are proved in
the text; the finite example is only a mechanism check.

The checker uses exact standard-library integers and fractions plus the
shared harness and numerical-completion utility home. Run from the
repository root as on the claim card; expected runtime is seconds. It
does not enumerate any orbit up to 2^4096 and does not establish a
convergence conclusion.
