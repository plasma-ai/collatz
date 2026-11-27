---
name: theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/evidence
desc: "Exact affine constants, uniform integrality and price, both native terminal guards and altered-map controls for the prefixed funnel."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:56:07Z
---

# theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/evidence

[[theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/_index|..]]

[[theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/evidence/main.py
```

Default and `--quick` have the same coverage and run in a few seconds.
The checker uses exact integers and fractions, with `tools.Checker`;
checks survive `python -O`. It reads no scratch files and writes none.

It reconstructs the literal source and helper carries, their full
integrality congruence and the strict original-price bounds. Native
ordinary CRT fixtures cover e=4 through 12 and both terminal guards;
the full progression is used only through L8272's exact constructor.
Four additional full-source fixtures support the linked research's
second-escape composition and its strict original-price counterexample.
The exact one-block identity repairs that counterexample using the
already paid head. A complete eight-letter suffix census states the
limited failure of the same clock choice for larger block counts.
The infinite scope follows from the proof's modular reduction and
unbounded native macro, not from those fixtures. General guard
coverage, convergence of the residual mixed pair and a global trace
are outside the evidence's scope.
