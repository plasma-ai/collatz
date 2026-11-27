---
name: theory/g0_cycles/L2640_integer_gap_source_bound
desc: "Positive ordinary cycles obey a quantitative integer-gap path bound and have at least five odd states below half their maximum."
tags: []
sources: []
id: L2640
statement: |
  Let (x_i) be a primitive nontrivial positive integer odd 3x+1 cycle,
  with length K>1, exponents e_i>=1, A=sum e_i, minimum m and maximum M.
  Let q=#{i:2*x_i<M}, L=floor((K-1)/(3*q+2)), and C_q=3*(3/2)^q.
  Then 3^L<=M<C_q*m<180*C_q*K^(143/10), and
  2^A<(3+C_q/3^L)^K. In particular q>=5, with no condition on gcd(K,A).
  The transcendence input is the all-denominator effective measure
  |log_2(3)-p/n|>1/(360*n^(143/10)) imported through L328, with that
  claim's published-source qualification. The q>=5 deduction uses the
  complete finite arithmetic and convergence check described in the proof.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:18:24Z
---

# theory/g0_cycles/L2640_integer_gap_source_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2640_integer_gap_source_bound/_proof|_proof]]: Positive ordinary cycles obey a quantitative integer-gap path bound and have at least five odd states below half their maximum. Proof and scope.

***

The integer-gap law uses differences of actual source values. It excludes
the single-low-phase shape in which the bounded-height construction has
only one nonzero profile and that profile cannot be integral. The general
source-conditioned construction is still missing.

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. The universal ordinary-source supplier and
L526 remain open.

**Verification.** Read [_proof.md](_proof.md), then run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_arithmetic/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_arithmetic/evidence/_index|shared exact evidence]] states the complete
finite domains and controls. The written argument supplies each reduction
from an unbounded source to the finite arithmetic; the checker does not
infer such reductions from a census.

## Roadmap

The proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_arithmetic/_index|source-arithmetic sketch]] records the remaining
ordinary target-existence problem and the tested repairs.
