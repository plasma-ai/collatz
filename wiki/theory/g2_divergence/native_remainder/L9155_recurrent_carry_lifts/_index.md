---
name: theory/g2_divergence/native_remainder/L9155_recurrent_carry_lifts
title: L9155 Positive finite lifts with recurrent nonzero carry
desc: Arbitrarily long positive ordinary pairs repeat a bounded six-step count/carry state without merging; the unique infinite periodic lift is negative rational.
tags: []
sources: []
id: L9155
statement: |
  For each integer N>=1, let r_N be the residue of -243 times the
  inverse of 17 modulo 2^(6N), in [0,2^(6N)), and put u_N=r_N+11.
  Under S(z)=3z/2 for even z and (z+1)/2 for odd z, these are positive
  ordinary shifted sources with words (001111)^N and (111010)^N for
  their first 6N steps. With O,V their one counts, K=O-V and
  B=3^K S^t(u_N)-S^t(r_N), the state initially (0,11) repeats every
  six steps, traversing (-1,5),(-2,2),(-2,3),(-1,14/3),(-1,7),(0,11).
  It never has zero carry, and source block-boundary values strictly
  increase. The unique 2-adic source with word (001111)^infinity
  is -243/17, whose paired source is -56/17. No positive ordinary
  infinite realization of that periodic pair is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:40:00Z
updated: 2026-10-28T15:56:01Z
---

# L9155 Positive finite lifts with recurrent nonzero carry

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9155_recurrent_carry_lifts/_proof|_proof]]: A guarded negative rational pair gives two compatible parity cylinders at every finite length and an exact nonzero state cycle.

***

The [[theory/g2_divergence/native_remainder/L9155_recurrent_carry_lifts/_proof|proof]]
gives arbitrarily long literal positive witnesses to the failure of
inferring zero carry from recurrence and positivity. The originals vary
with $N$; the result does not refute rigidity for one divergent positive
ordinary pair.

**Standing.** Author-recorded, tier 0, without independent review or
formal verification. The distinction between finite ordinary lifts and
an infinite ordinary source is part of the statement.

**How to verify.** Read the proof and run, from the repository root:

    uv run --no-sync python wiki/research/g2_native_remainder/native_returns/evidence/main.py

The [[research/g2_native_remainder/native_returns/evidence/_index|evidence]]
replays $N=1,2,5,10,20,50$, the full state recurrence, and the exact
ordinary parity guards.

## Roadmap

The finite-lift statement is closed at author standing.
[[research/g2_native_remainder/native_returns/rigidity|Ordinary divergent-pair rigidity]]
remains open when count changes occur infinitely often.
