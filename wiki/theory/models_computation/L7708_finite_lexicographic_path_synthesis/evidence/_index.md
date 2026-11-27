---
name: theory/models_computation/L7708_finite_lexicographic_path_synthesis/evidence
title: "Exact path-certificate diagnostics"
desc: "Paid resets and incompatible loops distinguish layered lexicographic synthesis from uniform edge payment."
tags: []
sources: []
created: 2026-10-27T12:10:11Z
updated: 2026-10-27T12:10:43Z
---

# Exact path-certificate diagnostics

[[theory/models_computation/L7708_finite_lexicographic_path_synthesis/_index|..]]

[[theory/models_computation/L7708_finite_lexicographic_path_synthesis/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L7708_finite_lexicographic_path_synthesis/evidence/main.py
```

The default and `--quick` run the same six small fixtures. Z3, supplied by the
repository environment, solves exact linear integer constraints. All extracted
positive certificates are replayed using integer reduced costs and actual
reachability. A five-second query timeout fails the diagnostic rather than
certifying infeasibility. The whole check normally takes a few seconds and
writes nothing; obligations remain active under `python -O`.

`util/path_potentials.py` implements the layered fixed-tuple constraints and
integer certificate replay. `util/greedy_paths.py` implements maximal scalar
payment in a homogeneous parameter cone. Their reusable interfaces consume
an explicit finite graph; the caller must provide a trimmed graph for the
fixed-tuple encoder and an absorbing finish distinct from the start.

The fixtures accept completed costs \((1,-k)\), reject their unpaid variant,
reject a zero completed path, and accept payment solely in coordinate two.
The two-branch family \(a-kb\) and \(b\), \(a,b\ge0\), requires two
coordinates. Adding a loop of cost \(-a\) on the second branch excludes
every tuple. The proof explains both verdicts independently of the tests.
This is author evidence for the implementation; the general completeness
argument is on the [[theory/models_computation/L7708_finite_lexicographic_path_synthesis/_proof|proof page]].
