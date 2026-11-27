---
name: theory/g1_tower/L8885_cubic_prescribed_precision_bound
title: "Cubic precision bound for prescribed images"
desc: "A cubic algebraic dyadic value gives a degree-independent resultant ceiling and a sharp degree-two precision exponent."
tags: []
sources: []
id: L8885
statement: |
  Let m(z)=z^3+2z-1 and eta its unique root in Z_2.
  For every V in Z[z] not divisible by m and integer nu>=0 with
  v2(V(eta))>=nu, 2^nu<=|Res(m,V)|<=W_3(V)^3,
  where W_3(V)=sum_i |V_i|3^i. The nondivisibility condition holds
  for V congruent to z+1 modulo 2, in any degree, and for every
  nonzero V of degree at most two. For every integer H>=1 with
  (H+1)^3>2^nu there is such a nonzero degree-at-most-two V with
  max |V_i|<=H and v2(V(eta))>=nu. Also eta has an expansion
  sum_(i>=0)c_i(2/3)^i with c_0=1 and all c_i in {0,1}.
  No complete-word or H1 realization is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:52:42Z
---

# Cubic precision bound for prescribed images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8885_cubic_prescribed_precision_bound/_proof|_proof]]: A cubic algebraic dyadic value gives a degree-independent resultant ceiling and a sharp degree-two precision exponent.

***

This extends the mechanism of
[[theory/g1_tower/L3523_quadratic_prescribed_precision_bound/_index|the quadratic
precision control]] to an irreducible cubic, by a self-contained argument.
The exponent $1/3$ is sharp up to a constant for unrestricted quadratic
images. It is a generic algebraic control, not an H1 exclusion.

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean proof is claimed. The [proof](_proof.md) contains the full argument.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|branching specialization sketch]] explains the
role of this statement and the gaps separating it from L527. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] replays finite tests;
it does not prove an infinite assertion.

## How to verify

Read the argument and its stated scope. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining proof gap at its recorded
standing. Its limitations and the remaining whole-target obligations are
explicit in the linked research sketch.
