---
name: theory/g1_tower/L3740_mixed_conditional_grams/evidence
desc: Fixed rational and quadratic-field witnesses check complete mixed norms, causal-row bounds and the full incidence Gram.
tags: []
sources: []
created: 2026-10-28T05:41:08Z
updated: 2026-10-28T05:41:08Z
---

# theory/g1_tower/L3740_mixed_conditional_grams/evidence

[[theory/g1_tower/L3740_mixed_conditional_grams/_index|..]]

[[theory/g1_tower/L3740_mixed_conditional_grams/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3740_mixed_conditional_grams/evidence/main.py
```

Default and `--quick` have identical coverage. The deterministic checker
uses standard-library exact arithmetic and the shared `tools` harness,
takes under ten seconds on an ordinary workstation, and writes nothing.
It tests finite obligations; the analytic reductions and infinite scopes
are proved in the owning pages. This is author evidence, not independent
verification. Every failed check is fatal even with Python optimization.

`assets/mixed_trials.json` retains exact rational coefficients selected
by finite complete-Gram solves, then rounded and checked exactly. It is
mathematical input, not a cached success record. The checker performs no
floating solve. The short ten-direction correction and its degree-six
polynomial are also reconstructed independently from the displayed
formula. Higher-support trial norms are evaluated in Q(gamma), and the
deep-return polynomial is convolved directly with every source row.
All time-zero rows, supports, rational domains and terminal degrees are
checked. Causal-row square completion and the complete 253-column
incidence Gram are checked separately. No numerical optimum is claimed.
