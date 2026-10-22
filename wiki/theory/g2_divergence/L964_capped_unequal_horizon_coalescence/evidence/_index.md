---
name: theory/g2_divergence/L964_capped_unequal_horizon_coalescence/evidence
desc: |
  Six exact parameter controls construct twelve positive coalescences
  and replay both full capped paths; damaged integer, gain, parity
  and positive-boundary conditions are rejected.
tags: []
sources: []
created: 2026-10-21T20:38:45Z
updated: 2026-10-21T20:38:45Z
---

# theory/g2_divergence/L964_capped_unequal_horizon_coalescence/evidence

[[theory/g2_divergence/L964_capped_unequal_horizon_coalescence/_index|..]]

[[theory/g2_divergence/L964_capped_unequal_horizon_coalescence/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L964_capped_unequal_horizon_coalescence/evidence/main.py
```

The exact inputs are `assets/controls.json`. The cases are
`(B,r,S,j)=(2,1,8,36),(2,2,8,318),(3,1,6,24),`
`(3,2,6,644),(4,1,7,41),(5,1,8,85)`.
For each case the driver constructs the first CRT solution with
A>=1 and the next member of its progression. It derives n,m,y
by exact division, then evaluates T on every step of both
prescribed words, checking positivity, actual parity and the
depth guard, including the common endpoint. It also checks the
strict size and shifted contraction inequalities and the exact
progression step.

These twelve actual coalescences test the construction. The written
proof carries arbitrary B,r,S,j; the driver does not infer that
statement from its cases. It supplies no recurrence on a fixed
orbit and no whole-future cap beyond the shared endpoint.

Negative controls change the binary endpoint congruence, the
three-adic divisibility, the extra-block gain and the smaller
start's parity; a negative start is also rejected by the actual
replay. Full and quick modes have the same scope and write no
files. Dependencies are the standard library and `tools`, with
integer arithmetic throughout and no solver. Expected runtime is
a few seconds. Every failed obligation exits nonzero, including
under `python -O`.
