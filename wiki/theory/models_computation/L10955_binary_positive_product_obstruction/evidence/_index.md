---
name: theory/models_computation/L10955_binary_positive_product_obstruction/evidence
title: "Exact evidence"
desc: "Finite domains, exact arithmetic and replay limits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:33:44Z
---

# Exact evidence

[[theory/models_computation/L10955_binary_positive_product_obstruction/_index|..]]

[[theory/models_computation/L10955_binary_positive_product_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10955_binary_positive_product_obstruction/evidence/main.py
```

This entry point replays the exact construction helper retained with
L10954 at `L10954_payer_periodic_growth/evidence/util/periodic_lift.py`
relative to the models_computation directory. In particular, it checks all
618 steered paths, both end words, the fixed bounded interval for theta,
every odd edge, and the sparse constant-radius counterexample. It also
replays the 300 inverse lifts and 350 period-window tests on which that
helper's identity coverage is based. Every checked obligation uses exact
Python integer arithmetic; diagnostic ratios are only printed. Runtime is
about one second. The spectral argument and the
arbitrary-j quantifier are supplied by the proof, not finite testing.

Default and `--quick` run the same full finite subject. The shared Checker
records failures with a nonzero exit, including under `python -O`. All
theorem checks use explicit exceptions, not Python assertions. Inputs resolve
relative to the scripts; no scratch file, optimizer, network source or cached
success is used. Disposable results go only to ignored `output/`.

These are author checks. Infinite statements rest on the owning proof, not
on a finite sample; no independent verification tier is supplied.
