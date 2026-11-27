---
name: research/models_computation/source_arithmetic_tools/rigidity/contact_flags/evidence
title: "Contact-flag evidence"
desc: "Exact integral flag layers, complete smallest-value minimization, spectral counterexamples and native endpoint controls."
tags: []
sources: []
created: 2026-10-30T07:06:38Z
updated: 2026-10-30T07:06:38Z
---

# Contact-flag evidence

[[research/models_computation/source_arithmetic_tools/rigidity/contact_flags/_index|..]]

[[research/models_computation/source_arithmetic_tools/rigidity/contact_flags/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/contact_flags/evidence/main.py
```

Allow several seconds and 1 GiB. The default is the full retained check;
there is no reduced mode. All mathematical checks use explicit guards that
remain active under Python optimization. Exact arithmetic uses Python
integers, Fraction and the pinned python-flint dependency.

`assets/windows.json` retains the complete 100-digit input for the three
native projection examples and four explicit spectral witnesses, including
the shortened windows, primitive generators, odd-normal completions,
original charts, sources and full endpoints. The small value-layer input
and its full exact minimization are explicit in `util/flags.py`. The
normal-window kernel utilities and quotient-transport cycle fixtures are
declared sibling dependencies, resolved relative to the program.

The checks reconstruct all contacts, projected squared norms and spacings;
terminal covering terms; the four-cut coefficient bounds at each retained
source; the entire one-parameter family for the smallest positive value
layer; the strict spectral ratios; and the four cycle and signed controls.
An exact finite witness replaces discovery search. Products under `output/`
are ignored and never read as evidence. The geometric asymptotics and
limitations are proved in the owning prose, not extrapolated from this run.
