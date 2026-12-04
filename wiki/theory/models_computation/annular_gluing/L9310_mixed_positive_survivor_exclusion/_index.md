---
name: theory/models_computation/annular_gluing/L9310_mixed_positive_survivor_exclusion
title: "Positive-real exclusion for the mixed three-digit window"
desc: "An open positive-real power-orbit exclusion sufficient for qualitative native mixed termination."
tags: []
sources: []
id: L9310
statement: "Let S3 be the closed subset {0} union [2/17,10/81] union [15/17,8/9] union [152/153,1] of R/Z, identifying 0 and 1. For every real zeta>0 there is an integer t>=0 such that the fractional part of zeta*(9/8)^t does not lie in S3."
status: open
depends_on: []
created: 2026-10-28T14:00:00Z
updated: 2026-10-28T14:27:56Z
---

# Positive-real exclusion for the mixed three-digit window

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9310_mixed_positive_survivor_exclusion/evidence/_index|evidence/]]: Deterministic exact checks with their finite domain and limitations stated by the shared evidence owner.

***

Call the statement ZQ3. By
[[theory/models_computation/annular_gluing/L9309_mixed_real_window_reduction/_index|the native-to-real reduction]],
it would exclude an infinite f/g orbit from a positive odd integer.
It is not claimed equivalent to Collatz or to MC2, nor independently
established by a cellular-automaton theorem.

For each t the source set surviving times 0,...,t has period 8^t and a
least positive element lambda_t. These minima are nondecreasing and
bounded away from zero. Closed-set compactness shows ZQ3 is equivalent
to lambda_t tending to infinity. The
[[research/models_computation/annular_gluing/coupled_payment/real_windows|exact period recurrence]] computes every finite
stage, but supplies no uniform lower bound tending to infinity.

For every N, zeta=8^N survives times 0,...,N, since all those powers are
integers. This refutes a source-independent finite extinction time. It
does not refute ZQ3, whose time may depend on the one positive original.

## Roadmap

Prove a uniform source-sensitive escape estimate for the exact interval
recurrence, or another positive-real exclusion. The finite period tests
through time 16 and the local boundary tests neither prove nor refute it.


## Standing and verification

Open; no proof, refutation, independent review or Lean warrant. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9310_mixed_positive_survivor_exclusion/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact
finite coverage. Tests of a supplier do not prove its uniform version.
