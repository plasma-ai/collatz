---
name: research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence
desc: "Rerunnable exact cut, context-lattice, partial-quadratic and repetition checks with full finite coverage."
tags: []
sources: []
created: 2026-10-27T16:20:00Z
updated: 2026-10-27T16:35:26Z
---

# research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence

[[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/main.py
```

Expected result: `ALL CHECKS PASS (14 checks)`. The default runs all retained
finite coverage, typically within a minute on one core with memory well
below 1 GiB. `--quick` intentionally runs the same coverage and says so.
All obligations use explicit checks and fail with nonzero exit, including
under `python -O`. No cached output or private path is read or required.

The entry point uses the repository's `Checker` and `evidence_parser`, Python
integers and `Fraction`. It resolves its four local helper modules and the
adjacent cyclic-minor `evidence/util/` from `__file__`, including that
folder's literal 306-exponent list. It uses no network or numerical library.
The checks recompute all witnesses, contents, basis indices and finite
exceptions rather than consuming the search transcripts.

The [[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/finite_scope|scope page]]
defines all 14 domains. The entry point supports L2954--L2957 and the
scoped lift and transport analysis. The general algebraic statements use
the written arguments. The infinite two-block exclusion is conditional
on L2921 and its complete minimum bound; running this checker does not
independently verify that premise or prove L526.

The inherited input certificates and initial controls can be checked with:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/evidence/main.py --quick
```

That separate quick run expects eight checks and explicitly omits its
larger unchanged minor censuses. Its full command and scope remain in the
[[research/g0_cycles/cyclic_lag_minors/evidence/_index|original evidence]].
No independent mathematical review or tier promotion is asserted by either
execution. All generated output is disposable.
