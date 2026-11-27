---
name: theory/models_computation/L11230_zero_slack_absolute_price
title: "An absolute source price without endpoint slack"
desc: "A native two-run family refutes an absolute zero-slack price while leaving source-dependent constants and positive endpoint slack open."
tags: []
sources: []
id: "L11230"
statement: "There exist constants C>0 and kappa, independent of the positive ordinary inverse root and of the prefix, such that every switched native GE prefix has M<=C*2^(kappa*r)*P, where M is the maximum of its full primitive switch tuple, P is the product of all its outside-{2,3} parts, and r is its switch count."
status: "refuted"
tier: 0
depends_on: [L11228]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:06:08Z
---

# An absolute source price without endpoint slack

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11230_zero_slack_absolute_price/_refutation|_refutation]]: Binary lifting gives arbitrarily large endpoint valuation with one switch and varying positive ordinary inverse roots.

[[theory/models_computation/L11230_zero_slack_absolute_price/evidence/_index|evidence/]]: Exact modular lifts through precision 84 check the native root congruence and the one-switch counterfamily without materializing huge integers.

***

**Standing.** Author-recorded refutation, tier 0. The counterfamily has
one switch and M/P unbounded. Its positive ordinary roots vary.
It does not refute a constant depending on the original source,
positive endpoint slack, or an assertion about one infinite orbit.

[[theory/models_computation/L11228_exact_switch_content_source_price/_index|L11228 supplies the complete primitive tuple, retaining both endpoints]].
The refutation tests the absolute, zero-slack strengthening of that
conditional estimate. The uniform premise actually used in L11228
allows both of the qualifications excluded by this statement.

**How to verify.** Read the refutation and run
`uv run --no-sync python wiki/theory/models_computation/L11230_zero_slack_absolute_price/evidence/main.py`.

## Roadmap

The displayed absolute estimate is false. Quantitative separation
with a paid source constant and positive slack remains open.
