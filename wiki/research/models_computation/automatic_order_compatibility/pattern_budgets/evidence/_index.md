---
name: research/models_computation/automatic_order_compatibility/pattern_budgets/evidence
title: "Exact pattern-budget evidence"
desc: "Portable integer and rational checks replay guarded closures, polynomial approximants, literal controls, return catalogues and finite countermodels."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-12-04T04:00:12Z
---

# Exact pattern-budget evidence

[[research/models_computation/automatic_order_compatibility/pattern_budgets/_index|..]]

[[research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/main.py
```

The full check uses exact Python integers and rationals and the installed
SymPy package. It normally takes a few minutes. `--quick` omits only the
complete selected return enumeration; its retained literal witnesses
still run. `python -O` retains all checks: helpers raise explicit
exceptions on failed obligations, and the entry point records each leg
with `tools.Checker` and exits nonzero on failure. No external solver or
network input is needed.

`util/core.py` implements guarded source construction, exact native replay,
maximal-phase compression and the suffix-closed basin. Separate helpers
check periodic and adaptive closure, the progression parser, rapid-growth
payment, partial-theta polynomials and Thue-Morse product approximants.
The full domain includes $624992$ prefix comparisons on $39062$ words,
$47714$ generated factors, all $9216$ edges in the eight-phase cube,
partial-theta parameters $1\le N\le12$, twenty-four evaluated
approximants, six product approximants, and the stated native families.

The exact sources and countermodels are retained in `assets/`. They are
mathematical inputs, not PASS summaries. Four nonperiodic fixture files
are regenerated and compared during a run. The suffix-boundary witness,
adaptive cube, return paths and seven complete synchronous tables are
replayed directly. The full return search repeats its stated finite
domain and compares the mathematical catalogue. `output/` is ignored,
disposable and never used as a substitute for a fresh check.

The proofs and scope are in
[[research/models_computation/automatic_order_compatibility/pattern_budgets/_index|the construction]]
and its linked claim cards. These finite checks do not certify the
general proofs, complete edge coverage or the Collatz conjecture.

`assets/README.md` and `util/README.md` describe the files in those
folders.
