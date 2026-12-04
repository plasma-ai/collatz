---
name: theory/models_computation/L10963_neutral_edit_payer_obstruction/evidence
title: "Exact finite replay"
desc: "Exact arithmetic checks, finite coverage, replay command and limitations."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:42:20Z
---

# Exact finite replay

[[theory/models_computation/L10963_neutral_edit_payer_obstruction/_index|..]]

[[theory/models_computation/L10963_neutral_edit_payer_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10963_neutral_edit_payer_obstruction/evidence/main.py
```

The replay checks 436 additive sets (all subsets containing zero in Z/9 and 180 seeded sets in Z/27,Z/81,Z/243), 200 S3 replacements at width 42, 16,388 local edits through length 10, 400 cubic matrix/direct comparisons, and 12 full steering cases at depths 1,3,5 on four specified word patterns. The largest has 425,939 bits; each case uses at most three edits. It checks cycle/reset unique products through width 10, the width-four unique noneditable block, all alive inverse paths with valuations at most four through depths 1,...,4 for the fixed-depth counterfamily, adaptive repairs for R=1,...,8, and four ordinary cubic equal-run families. No finite check proves the universal edit or density hypotheses.

The existing Python environment suffices; arithmetic is exact, and all
inputs and deterministic seeds are contained in the retained scripts.
Runtime is several seconds. Explicit failures and the shared Checker
remain active under `python -O`; `--quick` has identical finite coverage.
Reports are regenerated only under ignored `output/` and are not inputs.
These are author checks, not independent review or a proof of C.
