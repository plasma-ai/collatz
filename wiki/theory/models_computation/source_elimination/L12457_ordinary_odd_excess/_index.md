---
name: theory/models_computation/source_elimination/L12457_ordinary_odd_excess
title: "Ordinary convergence and odd-count excess"
desc: "A bounded lower subsequence of odd-count excess characterizes convergence; nonconvergence forces a positive linear excess relative to a convergent donor."
tags: []
sources: []
id: L12457
statement: >-
  For the shortcut map T(n)=n/2 for even n and (3n+1)/2 for odd n,
  let o_y(t) count odd states among the first t steps from a positive
  integer y. Then y reaches 1 if and only if
  liminf as t tends to infinity of o_y(t)-t/2 is less than positive
  infinity. If y never reaches 1, then
  3^(o_y(t)+1)*2^t <= y*10^o_y(t) for every integer t>=0.
  Consequently, for any positive integer x that reaches 1, any integer
  d0 and d_t=d0+o_y(t)-o_x(t), convergence of y is equivalent both to
  liminf d_t < positive infinity and to liminf d_t/t < eta, where
  eta=log(2)/log(10/3)-1/2>0. If y never reaches 1, there is a constant
  C depending on x,y,d0 such that d_t>=eta*t-C for every t>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T06:37:04Z
updated: 2026-11-26T21:53:56Z
---

# Ordinary convergence and odd-count excess

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12457_ordinary_odd_excess/_proof|_proof]]: A finite-set argument identifies bounded odd excess, and a positive-state multiplier bound gives linear relative escape.

[[theory/models_computation/source_elimination/L12457_ordinary_odd_excess/evidence/_index|evidence/]]: Replays the originally priced return counterexample, finite multiplier bounds and four complete signed control cycles.

***

## Standing and scope

The [proof](_proof.md) is elementary and author-recorded, tier 0. No
independent verification, external theorem, formalization or claim of
priority is supplied. These are convergence criteria, not a proof that
their
predicates hold for every positive ordinary input.

The relative count is transported from two fixed literal trajectories.
Its initial value is not reset. The donor's convergence is a premise of
the relative-count conclusions. The proof uses positive ordinary integers
both for the factor bounds and for repetition in a finite set.

The originally priced pair R=328,Q=86 shows that convergence does not
require infinitely many returns to the initial relative level 2. Its
source and donor reach 1 at full clocks 91 and 8, and their eventual
relative levels are 10 and 11. The proof and executable evidence retain
the literal prefixes and the exact cycle tails.

## Roadmap

The stated criteria have complete author proofs. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_and_clock_selection|source-conditioned merger sketch]]
still requires an actual return or upper-rate estimate, or a different
original-priced donor construction, for every prescribed original.

## How to verify

Read the proof and run:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12457_ordinary_odd_excess/evidence/main.py
```

The finite checks test arithmetic and the explicit counterexample. They
do not establish the universal criteria without the mathematical proof.
