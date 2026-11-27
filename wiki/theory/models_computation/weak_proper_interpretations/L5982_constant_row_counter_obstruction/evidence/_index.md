---
name: theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/evidence
desc: "Exact suffix-lifting, complete zero-reset, constant-minimum and bounded-defect interface checks."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:20:33Z
---

# theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/evidence/main.py|main.py]]: ...

***

The suffix check covers all 510 binary suffixes of lengths 1 through 8 at K=80. The reset check covers 4,096 input/model combinations, 4,096 zero-ending concatenations, 512 constant-minimum suffix bounds, and both displayed B=8 integer segments. NumPy uses bounded exact int64 quantities in these reset operations; the orbit arithmetic uses Python integers. No numerical rate estimate is treated as proof.

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/evidence/main.py`.
The full deterministic check takes about a few seconds; there is no reduced
quick mode. It uses the repository environment, exact integers and rational
arithmetic except where explicitly stated. Inputs resolve relative to the
checker, and failed obligations exit nonzero even under `python -O`.
No success logs are inputs. These finite checks do not prove the universal
asymptotic argument and confer no independent verification tier.
