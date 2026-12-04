---
name: theory/models_computation/L10961_fractional_maximum_deficit/evidence
title: "Exact finite replay"
desc: "Exact arithmetic checks, finite coverage, replay command and limitations."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:42:20Z
---

# Exact finite replay

[[theory/models_computation/L10961_fractional_maximum_deficit/_index|..]]

[[theory/models_computation/L10961_fractional_maximum_deficit/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10961_fractional_maximum_deficit/evidence/main.py
```

The exact integral identity and binary ordinary gate are checked on all 4094 nonempty active words of lengths at most 11. Complete accepted encodings through binary length 52 and equal-run cubic families are evaluated. The same replay includes the literal counterexample 3041 -> 2281, all-one steering and two-zero popcount steering for e=1,...,6, plus all four complete native control cycles. The permutation-layer cubic reader is additionally checked by L10963's replay. These finite samples do not prove the asymptotic bounds.

The existing Python environment suffices; arithmetic is exact, and all
inputs and deterministic seeds are contained in the retained scripts.
Runtime is several seconds. Explicit failures and the shared Checker
remain active under `python -O`; `--quick` has identical finite coverage.
Reports are regenerated only under ignored `output/` and are not inputs.
These are author checks, not independent review or a proof of C.
