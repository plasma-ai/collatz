---
name: theory/models_computation/L10962_uniform_ancestor_steering/evidence
title: "Exact finite replay"
desc: "Exact arithmetic checks, finite coverage, replay command and limitations."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:42:20Z
---

# Exact finite replay

[[theory/models_computation/L10962_uniform_ancestor_steering/_index|..]]

[[theory/models_computation/L10962_uniform_ancestor_steering/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10962_uniform_ancestor_steering/evidence/main.py
```

The shared exact arithmetic replay retained with L10961 checks all-one length steering and uniform two-zero popcount steering for e=1,...,6. Every actual valuation and ordinary source/image guard is checked. It includes the nonunit minimal inverse at y=5, the shrinking 5x+1 inverse, and all four complete native cycles. The universal telescoping implication is a prose proof, not a finite computation.

The existing Python environment suffices; arithmetic is exact, and all
inputs and deterministic seeds are contained in the retained scripts.
Runtime is several seconds. Explicit failures and the shared Checker
remain active under `python -O`; `--quick` has identical finite coverage.
Reports are regenerated only under ignored `output/` and are not inputs.
These are author checks, not independent review or a proof of C.
