---
name: theory/models_computation/L10954_payer_periodic_growth/evidence
title: "Exact evidence"
desc: "Finite domains, exact arithmetic and replay limits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:33:44Z
---

# Exact evidence

[[theory/models_computation/L10954_payer_periodic_growth/_index|..]]

[[theory/models_computation/L10954_payer_periodic_growth/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10954_payer_periodic_growth/evidence/main.py
```

Using Python integers and exact modular arithmetic, the checker replays
300 inverse-lift paths across all 30 binary words of lengths 1 through 4,
e=2 through 6, and two members of each fixed-residue progression. The largest
endpoint has 17937 bits. It verifies 350 cyclic b-window counts for fixed
d_0 in {1,5,7,11,13}, five successive denominator exponents, reduced
numerators from {1,2,7}, and b=1 through 5. It constructs failures for all
five rare periodic readers with patterns 0,1,10,001,1011.

The shared positive-tail tests replay 618 complete paths, with j through
100 and j=300,1000,10000 for six separators, plus the sparse 7 ->11
counterexample. Runtime is about one second. These tests check identities
and finite witnesses, not matrix-growth limits or the universal conclusion.
The displayed normalized-error ratio is diagnostic; the window inequality
is checked after integer cross-multiplication.

Default and `--quick` run the same full finite subject. The shared Checker
records failures with a nonzero exit, including under `python -O`. All
theorem checks use explicit exceptions, not Python assertions. Inputs resolve
relative to the scripts; no scratch file, optimizer, network source or cached
success is used. Disposable results go only to ignored `output/`.

These are author checks. Infinite statements rest on the owning proof, not
on a finite sample; no independent verification tier is supplied.
