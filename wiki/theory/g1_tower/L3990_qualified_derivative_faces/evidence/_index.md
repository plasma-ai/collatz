---
name: theory/g1_tower/L3990_qualified_derivative_faces/evidence
desc: "Rebuild complete derivative faces, 2406 nonconsecutive minors and every potentially competitive placement in the stated singular windows."
tags: []
sources: []
created: 2026-10-29T07:45:00Z
updated: 2026-10-29T08:00:06Z
---

# theory/g1_tower/L3990_qualified_derivative_faces/evidence

[[theory/g1_tower/L3990_qualified_derivative_faces/_index|..]]

[[theory/g1_tower/L3990_qualified_derivative_faces/evidence/main.py|main.py]]: ...

***

The replay is author evidence, not independent verification. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3990_qualified_derivative_faces/evidence/main.py
```

The default is the full coverage described in the program's docstring; `--quick` runs its explicitly smaller ranges. The entry point rebuilds its mathematical inputs and writes only to ignored `output/`. Its failure checks survive `python -O`. Passing this finite replay does not remove any quantified hypothesis from the owning claim.

Two auxiliary experiments preserve finite tests outside the proved critical face. They can be rerun separately from the repository root with `uv run --no-sync python` followed by:

- `wiki/theory/g1_tower/L3990_qualified_derivative_faces/evidence/util/content_first.py`: all relevant primes through 200000 for N=24,32,40, testing the whole first-derivative polynomial; typically under one minute.
- `wiki/theory/g1_tower/L3990_qualified_derivative_faces/evidence/util/shift_derivatives.py`: all derivatives at N=4,6,10 for (-45,36),(-60,48),(-43,30),(-37,31), with full primitive gcds and two literal cutoffs; typically under one minute.

These are bounded experiments, not extensions of the quantified derivative theorem to other prime shifts. Their output is regenerated, never treated as a cached certificate.
