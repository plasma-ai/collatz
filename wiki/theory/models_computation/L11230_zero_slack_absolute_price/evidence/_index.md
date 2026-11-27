---
name: theory/models_computation/L11230_zero_slack_absolute_price/evidence
desc: "Exact modular lifts through precision 84 check the native root congruence and the one-switch counterfamily without materializing huge integers."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:06:08Z
---

# theory/models_computation/L11230_zero_slack_absolute_price/evidence

[[theory/models_computation/L11230_zero_slack_absolute_price/_index|..]]

[[theory/models_computation/L11230_zero_slack_absolute_price/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L11230_zero_slack_absolute_price/evidence/main.py`.
Every binary lift from precision 4 through 84 is checked with exact
modular arithmetic. The eight declared witness exponents are emitted.
Runtime is below one second. The unbounded family is proved by the
written lifting argument; these finite checks do not replace it.
