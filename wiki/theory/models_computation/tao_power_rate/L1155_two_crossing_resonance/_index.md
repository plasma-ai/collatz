---
name: theory/models_computation/tao_power_rate/L1155_two_crossing_resonance
title: "L1155: two-crossing resonance with unbounded logarithmic excess"
desc: "A genuine one-frequency stopped chain defeats the n log_2 3 plus bounded entry-cost strengthening, while leaving a linear margin open."
tags: []
sources: []
id: "L1155"
statement: "For every fixed epsilon in (0,1/100), arbitrarily large n admit a primitive frequency modulo 3^n and an actual stopped chain with exactly two entries, all tops below 4n and top span below 2n, whose remaining-depth sum is at least n log_2 3+log_2 n-C_epsilon. Both maximal corners have column one. Thus no bound n log_2 3+lambda R+C holds uniformly for fixed lambda,C."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# L1155: two-crossing resonance with unbounded logarithmic excess

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/_proof|_proof]]: A genuine one-frequency stopped chain defeats the n log_2 3 plus bounded entry-cost strengthening, while leaving a linear margin open.

[[theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/evidence/_index|evidence/]]: Eight retained near-power pairs checked for common-frequency entries, maximal corners and an actual two-mark word.

***

## Statement

For every fixed $0<\epsilon<1/100$, there are arbitrarily large $n$,
a primitive frequency modulo $3^n$, and an
[[theory/models_computation/tao_power_rate/notation|actual stopped marked chain]]
with exactly two entries, all tops below $4n$ and top span below $2n$, such that

$$d_1+d_2\geq n\log_2 3+\log_2 n-C_\epsilon.$$

Both original maximal triangle corners have column one.
Consequently no uniform inequality
$\sum d_i\leq n\log_2 3+\lambda R+C$ holds for fixed $\lambda,C$.
This does not refute a coefficient $\beta>\log_2 3$ or
[[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|the open sparse-chain budget]].

## Standing and verification

**Proved, author-recorded (tier 0).**
The [[theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/_proof|construction]]
uses Dirichlet approximation and exact integer congruences, and supplies
an actual Pascal word with precisely the two marked entries.
No independent review or Lean proof is retained.

At $\epsilon=1/256$, an exact witness is $n=190537,D=301994$,
$\rho=2^D-3^n$, depths $(15,301979)$, entries $(1,3),(3,33)$,
tops $(18,302012)$, and Pascal prefix $(3,27,3)$ followed by twos.
The evidence retains eight input pairs and their expected entry data.
From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/evidence/main.py

The integer checks verify the finite witnesses; the infinite unbounded
excess is established by the proof, not by those samples.

## Roadmap

No mathematical obligation remains for this counterexample at author standing.
The [[research/models_computation/tao_power_rate/_index|density sketch]]
must keep a positive linear margin above $\log_2 3$ and must allow
cancellation even when the difference of the original corner columns is zero.
