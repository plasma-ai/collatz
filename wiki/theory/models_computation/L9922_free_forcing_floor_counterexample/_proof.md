---
name: theory/models_computation/L9922_free_forcing_floor_counterexample/_proof
title: "Proof: A bounded integer forcing need not preserve the native floor"
desc: "An actual GE root and seven native edges extend to integer carries satisfying the absolute forcing bound but violating the floor after binary reconstruction fails."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Proof: A bounded integer forcing need not preserve the native floor

***

Take the actual GE arc root k=76*128^7=42784196460019712,e_0=0.
It satisfies (128k) mod 115=106 and has no positive predecessor.
The first seven edges are the actual homogeneous native path with all
e_j=0; they are replayed on the original positive integers. Define an
artificial carry continuation by

```text
A_0=k,  A_(B+1)=floor(115 A_B/128),
c_B=128 A_(B+1)-115 A_B.
```

Every A_B is a nonnegative integer. For B<7, c_B=0, matching the
actual prefix. At B=7, c_7=-76; thereafter |c_B|<=127<=2^B.
Thus the integer carry recurrence and the binary absolute bound hold
at every depth. Nevertheless binary reconstruction would require

```text
e_n=e_0+sum_(j=0)^(n-1) binom(n,j+1)c_j,
e_8=-76.
```

This is the exact first exit from the native domain. The artificial
carry reaches 0 at B=341 and remains 0. Even granting maximal formal
switch credit r_B=B, its max reserve at B=2048 is

```text
k^5 (7/8)^2048 <1.
```

All constants, the initial root, its seven native edges, first-zero
depth and final rational inequality are recomputed by the evidence.
The example refutes the relaxation that replaces c_B=Delta^(B+1)e_0
from one binary history by freely bounded integer forcing. It does
not refute MF, HA, GE_bin or the Collatz conjecture. Positivity of an
original root and a genuine finite prefix do not restore the lost
binary reconstruction condition.


## Verification record

Author-recorded argument. The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|exact evidence]]
checks only its stated finite inputs and arithmetic reductions. No independent
review or formal verification is asserted.
