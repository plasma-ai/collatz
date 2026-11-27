---
name: theory/models_computation/source_elimination/L5497_paired_guard_returns/evidence
desc: "Exact paired-word identities, native guards, original exponent lifts, counterexamples and a bounded word-constant test."
tags: []
sources: []
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T11:12:08Z
---

# theory/models_computation/source_elimination/L5497_paired_guard_returns/evidence

[[theory/models_computation/source_elimination/L5497_paired_guard_returns/_index|..]]

[[theory/models_computation/source_elimination/L5497_paired_guard_returns/evidence/main.py|main.py]]: ...

***

Run `main.py` with the repository Python environment. It uses exact
integers and fractions, requires no external input and writes diagnostic
JSON only under ignored `output/`. Expected runtime is a few seconds
and peak memory below1 GiB. It checks the native successor tables,
four G returns, the F_3 and H repairs, both counterexamples,234 original
parameter instances and all native control cycles. A separate exact
word-constant test covers prospective expansive ordered G returns of
length at most24. The universal assertions use the owning proof;
none of these finite panels proves global coverage.
