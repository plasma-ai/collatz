---
name: theory/models_computation/L5112_no_affine_burst_rank
title: "L5112: no bounded-below unit-ray affine burst rank"
desc: "A seven-burst return to the same odd unit forces a negative slope and rules out two unit-dependent affine rank forms."
tags: []
sources: []
id: L5112
statement: "For positive odd n write n+1=2^k u=2^k 3^s v with u odd and gcd(v,6)=1, and j=k+s. Let P be the complete odd/even burst map for the shortcut Collatz map. No real functions A,B make U(n)=A(u)k+B(u) both bounded below on each fixed-u ray and strictly decreasing under P for every odd n>1. Likewise no real functions C,D make U(n)=C(v)j+D(v) bounded below on every fixed-v ray and strictly decreasing under P for every odd n>1."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# L5112: no bounded-below unit-ray affine burst rank

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5112_no_affine_burst_rank/_proof|_proof]]: The actual path from 41 to 167 raises run length at fixed unit, contradicting a bounded-below affine descent function.

[[theory/models_computation/L5112_no_affine_burst_rank/evidence/_index|evidence/]]: Direct integer replay of the fixed-unit upward return from 41 to 167 and all four control cycles.

***

## Statement

Write n+1=2^k u=2^k 3^s v for positive odd n, with u odd and gcd(v,6)=1,
and let j=k+s. There is no rank A(u)k+B(u) bounded below on each fixed-u
ray and strictly decreasing on every nonterminal complete burst. There is
likewise no rank C(v)j+D(v) with those properties on each fixed-v ray.
The coefficient functions may be arbitrary real-valued functions.

The [proof](_proof.md) is author-recorded, tier 0. It excludes affine
dependence on run length even when its slope and intercept depend arbitrarily
on the unit. It does not exclude nonlinear dependence on run length.

## Roadmap

The stated restrictions are disproved as rank suppliers. The
[[research/models_computation/exact_invariants_and_burst_ranks/_index|joint-rank sketch]]
still requires a nonlinear supplier and a finite original-point bound.
[[theory/models_computation/L5111_no_separated_burst_rank/_index|L5111]]
excludes additive separation by a different cancellation argument.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L5112_no_affine_burst_rank/evidence/main.py

The exact checker reconstructs the seven bursts, their endpoint coordinates,
and all four control cycles. The inputs are embedded, no solver is used, and
runtime is a few seconds or less. The lower-bound contradiction is proved in
prose, not inferred from a finite search. No independent tier is claimed.
