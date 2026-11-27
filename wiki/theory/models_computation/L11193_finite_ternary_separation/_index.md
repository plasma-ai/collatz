---
name: theory/models_computation/L11193_finite_ternary_separation
title: "Exact finite separation from the ternary zero container"
desc: "Complete lattice bases and rational Gram bounds certify sixteen strict separations; four positive-integer controls have exact zero balls."
tags: []
sources: []
id: L11193
statement: |
  Use the infinity norm of W lambda and Gamma3 from L11192, at
  d=ceil(5n/3), J=floor(12n/5). For the sixteen actual-source prefixes
  specified in the evidence ternary manifest (Thue at n=6,8,10,12,
  and the zero, one, Thue and three explicit seeded prefixes at n=14,16),
  lambda_1(W Gamma3)>lambda_1(W Gamma). This also holds for every
  continuation of each retained prefix. At n=12 the four specified
  positive-original M=1895 controls instead satisfy equality of these
  minima: every shortest vector has zero original value.
  These are finite parameter and prefix assertions, not a uniform
  statement over n or all binary prefixes.
status: proved
tier: 0
depends_on: [L11178, L11192, L13280]
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T22:10:48Z
---

# Exact finite separation from the ternary zero container

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11193_finite_ternary_separation/_proof|_proof]]: Complete lattice bases and rational Gram bounds certify sixteen strict separations; four positive-integer controls have exact zero balls.

***

**Standing.** Author-recorded, tier 0. The inputs are the 23 exact
case files named by `ternary_manifest.json` under the
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|shared evidence assets]].
Sixteen certify separation, four certify its failure at n=12, and
three smaller least-twist cases calibrate complete control prices.
The literal stored binary prefixes define the seeded cases; no
pseudorandom generator or prior session is required.

[[theory/models_computation/L11192_ternary_integer_zero_container/_index|The cyclic-container theorem]]
supplies the index and integer-root implication.
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178 defines the source, the kernel Gamma and the weights W]],
and [[theory/models_computation/L13280_quadratic_source_full_spark/_index|L13280's nonzero leftmost pivot minor makes the proof's coordinate projection nonsingular]].
The finite controls
are reconstructed by their exact deterministic definitions in
`evidence/util/ternary.py:source_data`; the common-twist mechanism is
[[theory/models_computation/L11189_positive_common_twist_control/_index|the positive-integer twist control]].
The checker directly verifies their needed local conditions.

**How to verify.** Run the command below. No lattice reduction search
is used. Every comparison deciding separation is rational and strict.

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part ternary
```

## Roadmap

The finite instances are settled at author standing. Extending them
to a cofinal or uniform actual-source theorem is open.
