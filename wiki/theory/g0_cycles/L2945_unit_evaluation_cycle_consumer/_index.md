---
name: theory/g0_cycles/L2945_unit_evaluation_cycle_consumer
desc: "A dyadic polynomial relation whose denominator evaluates to a unit at three pays every odd divisor of the literal target determinant."
tags: []
sources: []
id: L2945
statement: |
  Let K and e_0,...,e_(K-1) be positive integers, A=sum e_i and
  D=2^A-3^K>0. Let b be a
  positive odd integer and x_i positive odd integers satisfying
  3x_i+b=2^e_i x_(i+1) cyclically. Put B_i=sum_(j<i)e_j,
  W_i=2^B_i, C_i=W_i x_i, and let Y be the twisted shift
  (Yv)_i=v_(i+1), (Yv)_(K-1)=2^A v_0. Put S=Z[1/2].
  Suppose a,q in S[Y], q(3)=+/-2^s for an integer s, and
  q(Y)T=a(Y)W. If T_i=2^t_i with integers t_i and all
  f_i=t_((i+1) mod K)-t_i+A*1[i=K-1] are positive, then
  C'=(Y-3)^(-1)bT exists and y_i=C'_i/T_i are positive odd
  integers satisfying 3y_i+b=2^f_i y_(i+1). In particular b=1
  preserves ordinary closure. No strict rank conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T14:49:34Z
---

# theory/g0_cycles/L2945_unit_evaluation_cycle_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2945_unit_evaluation_cycle_consumer/_proof|_proof]]: Polynomial division at three and the intersection of dyadic and odd-denominator rational numbers give the literal consumer.

***

**Standing.** Complete author proof, tier 0. No independent verification or whole-cycle exclusion is claimed.

Read [_proof.md](_proof.md) for the complete author argument.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/_index|cyclic-filter route]] states how this result is
used, its finite tests, and the unresolved ordinary-source selection step.

**How to verify.** From the repository root run `uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/evidence/main.py`.
The entry point checks the declared finite inputs and controls. The general
statement is justified by the written algebra, not by the finite replay.

## Roadmap

The stated result is complete at author standing. Ordinary full-determinant
selection and coverage of arbitrary nonbinary least sources remain open.
