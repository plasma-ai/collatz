---
name: theory/g1_tower/L3318_local_quadratic_windows/evidence
desc: |
  Reconstruct local-window identities, infinite-tail precision bounds,
  full prefix prices, internal-defect failures and cyclic roots.
tags: []
sources: []
created: 2026-10-28T03:58:00Z
updated: 2026-10-28T04:11:04Z
---

# theory/g1_tower/L3318_local_quadratic_windows/evidence

[[theory/g1_tower/L3318_local_quadratic_windows/_index|..]]

[[theory/g1_tower/L3318_local_quadratic_windows/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3318_local_quadratic_windows/evidence/main.py
```

The deterministic driver uses exact integral polynomial and rational
arithmetic. It reconstructs every input, checks boundary defects and
bounded variable clocks, retains a nonzero original prefix, and
certifies that omitted infinite-tail terms have greater dyadic order
than the displayed order. It also reconstructs both internal-defect
failures in the proof and the three cyclic controls. Runtime is a
few seconds. There is no quick mode or cached success input.

These are finite author checks. The written argument supplies the
cofinal theorem; neither the driver nor its output supplies the missing
selection theorem for arbitrary H1 words.
