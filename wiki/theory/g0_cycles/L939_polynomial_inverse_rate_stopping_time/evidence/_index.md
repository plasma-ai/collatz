---
name: theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/evidence
desc: |
  The largest odd stopping time on the verified set, the last-exit
  decomposition and the stopping-time identity on every odd start
  below 400000, and the exponent identities of the converse and of
  the fixed-geometric form.
tags: []
sources: []
created: 2026-10-21T14:32:41Z
updated: 2026-10-21T14:32:41Z
---

# theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/evidence

[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_index|..]]

[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py` path
from the repository root. Default and `--quick` have identical coverage;
expected runtime is a few seconds. No input is fetched and no output
file is written.

The program follows every odd start below `400000` to one, failing on a
repeated value or its step cap. It checks that the largest odd stopping
time on `F` is `141`, attained first at `156159`; the proof uses only
its finiteness. For every odd start outside `F` in that window it takes
the last orbit value outside `F` and checks the decomposition (1) of
the proof. For every visit of such an orbit to a root between `3` and
`2001` it checks the identity `tau(z)=m+tau(n)` behind part (b). It
checks the parameter choice of part (c) with exact rationals and the
exponent identity and threshold of part (d) with 60-digit arithmetic.
The unbounded statements rest on the proof.
