---
name: theory/g0_cycles/L8615_full_conductor_chart_admission
desc: "Full-conductor admission is exactly a target-word congruence, with complete affine and zero-chart reconstruction."
tags: []
sources: []
id: L8615
statement: |
  Let a positive rational paired source have primitive counts K,A,
  0<K<A<2K, Delta=2^A-3^K>0, and at a boundary w=D/Delta=n/q>0
  in lowest terms. Put g=Delta/q. For every positive exponent word v
  of counts K,A, its native rational cycle has denominator dividing q
  if and only if g divides rho(v). Whenever this holds, there is an
  exact affine path Y=p_i w+b_i around that actual source, with positive
  dyadic slopes, dyadic intercepts, zero ternary clock, and both slope
  and intercept closed; the target word is v. If the source has a zero
  boundary and v has strict primitive rank, some p>0 in Z[1/6] makes
  1+p*w at that boundary enter a rotation of this cycle after a finite
  native preperiod. Conversely such an entry implies the same full-g
  divisibility. No bound on p or on the preperiod is asserted, and no
  existence of a strict target word for every source is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8615_full_conductor_chart_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8615_full_conductor_chart_admission/_proof|_proof]]: Full-conductor admission is exactly a target-word congruence, with complete affine and zero-chart reconstruction.

[[theory/g0_cycles/L8615_full_conductor_chart_admission/evidence/_index|evidence/]]: Exact author checks and complete replay inputs for L8615.

***

**Standing.** Author-recorded equivalence and construction, tier 0.
The target-word congruence remains an existence problem. At an ordinary
source it reads $\Delta\mid\rho(v)$, so it cannot be assumed merely
from the local construction.

The
[[research/g0_cycles/nonone_returns/arithmetic_selection|arithmetic selection account]]
uses the criterion to separate full-conductor admission from bounded
chart searches. It also records the explicit $g=7$ construction, the
failed forced-half choice, and the exact proper-divisor criterion.


## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8615_full_conductor_chart_admission/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/nonone_returns/_index|ordinary paired-source selection problem]]
still needs a complete strict return at its full conductor.
