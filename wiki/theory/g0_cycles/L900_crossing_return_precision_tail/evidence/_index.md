---
name: theory/g0_cycles/L900_crossing_return_precision_tail/evidence
desc: |
  Exact cyclic-window enumeration checks the return-count formula
  on 21 small cells and the long-return class at (24,14).
  The infinite moment obstruction rests on the reflection proof.
tags: []
sources: []
created: 2026-10-21T02:00:45Z
updated: 2026-10-21T02:00:45Z
---

# theory/g0_cycles/L900_crossing_return_precision_tail/evidence

[[theory/g0_cycles/L900_crossing_return_precision_tail/_index|..]]

[[theory/g0_cycles/L900_crossing_return_precision_tail/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py`
path from the repository root. Default and `--quick` agree. The
checker enumerates every pair for `m=3,...,8`, `k=2,...,m-1`:
21 cells and 4671 words. It computes each cyclic window directly,
without the reflection formula, and compares every `(r,h)` with
`1<=r<=m-2`. It separately enumerates all 166320 words at `(24,14)`
and verifies that exactly 5292 have `(r,h)=(10,5)`.

Boundary cases of the reflection bijection are checked directly on
the two prefix words through length eight, including the empty
prefix. The formula, integer conventions and named finite control
are explicit inputs in the code; there are no external files.
The evidence uses Python, `tools.Checker`, integers and `Fraction`,
runs in a few seconds, and writes nothing. Its checks remain active
under `python -O`. The infinite statement is proved in the claim's
proof page, not inferred from the finite coverage.
