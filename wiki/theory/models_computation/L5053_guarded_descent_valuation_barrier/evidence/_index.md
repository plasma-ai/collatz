---
name: theory/models_computation/L5053_guarded_descent_valuation_barrier/evidence
desc: Exact first-return, valuation, graph-ball, inverse-block, greedy-cycle, and native control checks for the guarded descent analysis.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# theory/models_computation/L5053_guarded_descent_valuation_barrier/evidence

[[theory/models_computation/L5053_guarded_descent_valuation_barrier/_index|..]]

[[theory/models_computation/L5053_guarded_descent_valuation_barrier/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L5053_guarded_descent_valuation_barrier/evidence/main.py

The full deterministic check takes a few seconds or less and uses integer
and `Fraction` arithmetic. It checks first returns for indices 0 through
10000 in each of the three maps; complete guarded graph balls and affine
rectangles for horizons 1 through 12; and the valuation lemma for indices
1 through 500, all their initial odd prefixes, and inverse words through
depth six. It also checks the inverse block on indices $9q+6$ for
$0\leq q\leq1000$, the family $2^{6t+4}-1$ for $0\leq t\leq20$, the
greedy cycle $(3,4)$, and the specified native control cycles and complete
trajectories of 17 and 20.

Inputs are explicit in `main.py`; there is no cached success input or
required output file. A trajectory that fails to close within its cap
raises an error and is never assigned a zero basin label. Every check
uses `Checker` through an explicit failure guard and remains active under
`python -O`.

The all-horizon theorem is supplied by
[[theory/models_computation/L5053_guarded_descent_valuation_barrier/_proof|the
symbolic proof]]. These finite tests confer no independent tier and do not
prove convergence or the existence of a universal adaptive descent rule.
