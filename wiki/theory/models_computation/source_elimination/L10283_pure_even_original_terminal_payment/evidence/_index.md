---
name: theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/evidence
desc: Exact replay of original terminal branches, complete valuations, strict price thresholds and control cycles.
tags: []
sources: []
created: 2026-10-28T04:59:08Z
updated: 2026-10-28T04:59:08Z
---

# theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/evidence

[[theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/_index|..]]

[[theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/evidence/main.py|main.py]]: ...

***

`main.py` invokes the repository-local shared terminal-branch checker.
From the repository root run `uv run --no-sync python` with its path.
It uses exact integers and propagates every failure, including under `-O`.
The all-parameter argument is the owning claim's proof; these finite checks
do not certify a global original-source supplier.
