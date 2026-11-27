---
name: theory/g0_cycles/L1098_near_far_cycle_dichotomy
title: "Near-cell positivity and a far-cell minimum bound"
desc: "An all-cell sign dichotomy for actual cycle transforms, with an elementary stronger necessary bound in far cells."
tags: []
sources: []
id: "L1098"
statement: "Let an actual positive odd-denominator rational shortcut 3x+1 cycle have A steps, K>=2 odd entries y_i at q_i, and K<A<2K. Put g=gcd(A,K), C_i=floor(Ai/K), d_i=q_i-C_i and S=2^(-min d_i). Choose 1<=h<K with Ah-Ku=g, set j=i-h mod K and ell_i=q_i-q_j+A*1_(i<h). If 3^h>2^u, every x_i=2S*2^d_i*(y_i-2^(u-ell_i)*y_j) is positive; these x_i are integers for an original integer cycle. If 2^u>3^h, the least odd entry satisfies y_min<Kh/(3g ln 2)."
status: "proved"
tier: 0
depends_on: ["L1090", "L1092"]
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Near-cell positivity and a far-cell minimum bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1098_near_far_cycle_dichotomy/_proof|_proof]]: Complete author argument with its hypotheses, controls, and remaining scope limits.

[[theory/g0_cycles/L1098_near_far_cycle_dichotomy/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks, with finite scope explicit.

***

## Statement

Let an actual positive odd-denominator rational shortcut 3x+1 cycle have A steps, K>=2 odd entries y_i at q_i, and K<A<2K. Put g=gcd(A,K), C_i=floor(Ai/K), d_i=q_i-C_i and S=2^(-min d_i). Choose 1<=h<K with Ah-Ku=g, set j=i-h mod K and ell_i=q_i-q_j+A*1_(i<h). If 3^h>2^u, every x_i=2S*2^d_i*(y_i-2^(u-ell_i)*y_j) is positive; these x_i are integers for an original integer cycle. If 2^u>3^h, the least odd entry satisfies y_min<Kh/(3g ln 2).

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant is asserted.
The argument is in [_proof.md](_proof.md).

The dichotomy holds for positive rational points; it does not exclude them.
Original integrality enters the integer transform and the auxiliary head bound.
The far-cell refinement uses only elementary portions of the cited head argument, not Rhin.

**Dependency roles.** [[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 supplies the actual all-cell transform and nonzero heads]];
[[theory/g0_cycles/L1092_cycle_jump_complexity_bound/_index|L1092 supplies the elementary head-chain and coefficient estimates]], before its separate logarithmic-forms input.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1098_near_far_cycle_dichotomy/evidence/main.py
```

The entry point re-executes the geometry checks in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
Finite checks have the stated scope and do not replace the unbounded deductions.

## Roadmap

The stated claim has no remaining mathematical obligation.
[[research/g0_cycles/integer_cycle_divisibility/_index|The whole-cycle sketch]]
still lacks a uniform operation preserving positive integer closure.
