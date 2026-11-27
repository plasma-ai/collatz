---
name: theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/evidence
title: "Exact comparison of the entry recurrences"
desc: "Integer comparisons of recursive conductor deletion with an independent backward-column dynamic program."
tags: []
sources: []
created: "2026-10-24T13:14:20Z"
updated: 2026-10-24T13:14:24Z
---

# Exact comparison of the entry recurrences

[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|..]]

[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/evidence/main.py|main.py]]: ...

***

The full domain is eight frequencies at each of levels 4, 5, 6, 8, 10 and 12, three penalties 0, 1 and 4, height 4n, and epsilon 1/128. Quick mode uses levels 6 and 8 with all penalties. The two implementations organize the same finite optimization differently. They verify indexing, terminal conventions and strict column order, not existence of a uniform supersolution. Runtime is a few seconds.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/evidence/main.py

All failures produce a nonzero exit, including under optimized Python. These are author checks, not independent review.
