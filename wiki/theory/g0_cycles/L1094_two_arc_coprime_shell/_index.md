---
name: theory/g0_cycles/L1094_two_arc_coprime_shell
title: "One or two cyclic level arcs cannot close positively"
desc: "Positive-conductor exclusion of every admissible binary Christoffel decoration with at most two proper cyclic level arcs."
tags: []
sources: []
id: L1094
statement: "Let gcd(A,K)=1, K<A<2K and Delta=2^A-3^K>1. Put C_i=floor(Ai/K), r_i=Ai mod K, and choose b_i in {0,1} so that q_i=C_i+b_0-b_i are strictly increasing, q_0=0 and q_(K-1)<A. If S={r_i:b_i=0} is nonempty, proper, and has at most two cyclic interval components in Z/KZ, then Delta does not divide sum_i 3^(K-1-i)2^q_i. The same conclusion holds after rotation of the cyclic word."
status: proved
tier: 0
depends_on: ["L1093"]
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T10:57:39Z
---

# One or two cyclic level arcs cannot close positively

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1094_two_arc_coprime_shell/_proof|_proof]]: Proof of the stated claim, with its exact scope and inputs.

[[theory/g0_cycles/L1094_two_arc_coprime_shell/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks; finite coverage is stated explicitly.

***

## Statement

Let gcd(A,K)=1, K<A<2K and Delta=2^A-3^K>1. Put C_i=floor(Ai/K), r_i=Ai mod K, and choose b_i in {0,1} so that q_i=C_i+b_0-b_i are strictly increasing, q_0=0 and q_(K-1)<A. If S={r_i:b_i=0} is nonempty, proper, and has at most two cyclic interval components in Z/KZ, then Delta does not divide sum_i 3^(K-1-i)2^q_i. The same conclusion holds after rotation of the cyclic word.

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant
is asserted. The argument is in [_proof.md](_proof.md).

The quantitative input is
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
Proposition, p. 160, giving the all-height exponent 13.3]]. Its recorded
read status is **claims checked; proof not verified**. The source proof and
computation are not reverified here; this qualification is inherited by the
conclusions using it. Specifically, for A>=K and A>=2,

    |A ln 2-K ln 3| >= A^(-13.3).

For positive conductor, writing M=2^A and Lambda=A ln2-K ln3 gives
`Delta/M=1-exp(-Lambda)>=1/(2A^13.3)`. The same bound with
`M=max(2^A,3^K)` holds for either sign. This follows from
`1-exp(-x)>=x/2` for 0<=x<=1 and monotonicity for x>=1.

No reduction of an unrestricted integer word to this shell is asserted. Two level arcs are not the block condition m=2.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1094_two_arc_coprime_shell/evidence/main.py
```

The checker re-executes the two_arc checks described in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
These are author checks, not independent verification. Their finite coverage
does not replace any unbounded deduction in the proof.

## Roadmap

The stated claim has no remaining mathematical obligation. The
[[research/g0_cycles/integer_cycle_divisibility/_index|whole-cycle sketch]] still lacks an integer-preserving
reduction for unrestricted words; this claim does not supply that reduction.

**Dependency roles.** [[theory/g0_cycles/L1093_one_arc_coprime_shell/_index|L1093 supplies the one-arc exclusion and shell coordinates]].
