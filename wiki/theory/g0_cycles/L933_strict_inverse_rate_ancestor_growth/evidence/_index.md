---
name: theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/evidence
desc: |
  Literal finite entry through 200000, the exact path identity and the
  distinct-value product bound on every actual path from small starts,
  a periodic negative control, and the constants of the geometric form.
tags: []
sources: []
created: 2026-10-21T11:41:48Z
updated: 2026-10-21T11:41:48Z
---

# theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/evidence

[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|..]]

[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py` path
from the repository root. Default and `--quick` have identical coverage;
expected runtime is a few seconds. No input is fetched and no output file
is written.

The program follows all 100000 odd starts at most `199999` under the odd
map to one, failing on a repeated value or its step cap; this is the
finite entry of part (f) and of the cycle fence in part (d). For every odd
start at most `4001` and every prefix of its path to one, it checks the
telescoping identity of part (a) exactly in rational arithmetic, and the
product bound through its sixth power against the rational lower bound
`7389/1000` for `e^2`. A negative control checks that the self-loop at the
periodic root one exceeds that bound for every depth from `3` to `199`.
The normalization and the exponent identity of part (e) are checked with
80-digit decimal logarithms, and the threshold choices of part (d) with
exact rationals. The unbounded statements rest on the proof.
