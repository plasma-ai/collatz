---
name: theory/models_computation/source_elimination/L11115_guarded_long_donor_merger
title: "A guarded long-donor merger for arbitrary odd coefficients"
desc: "A native 61-letter identity gives a normalized smaller donor at a precise actual-cut guard, including a fully original-priced exponential family."
tags: []
sources: []
id: L11115
statement: >-
  For the shortcut 3x+1 map T, let N>=6 be divisible by 3, let u be a
  positive odd integer, put x=2^(N+2)u-5, and suppose
  3^(2N/3+2)u is congruent to 2022413263164742297 modulo 2^61.
  Then M=(x-251)/64 is positive and even. With r=v3(M) and
  Q=2^r*M/3^r, Q is even and 3-free, and
  T^(N+63)(x)=T^(N+57+r)(Q-1).
  If x+1 is 3-free, r=0 and Q<(x+1)/64.
  At an actual cut x=T^s(R-1) of a canonical original R,
  this is a lower-original-rank merger precisely when Q<R,
  with source clock s+N+63 and donor clock N+57+r.
  If instead n=(2^(N+36)u-452462283127)/3^23 is integral and
  positive with canonical R=n+1, the same guard gives r=2,
  Q=4*(2^(N-4)u-4)/9<R and head clocks N+97 and N+59.
  In particular these conclusions hold for u=1,
  N=181549864782+188286357654*j and j=0 modulo 2^57, j>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:10:00Z
updated: 2026-10-28T23:28:55Z
---

# A guarded long-donor merger for arbitrary odd coefficients

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L11115_guarded_long_donor_merger/_proof|_proof]]: Full native entrances, a 61-letter affine identity, donor normalization and exact original-price comparisons.

[[theory/models_computation/source_elimination/L11115_guarded_long_donor_merger/evidence/_index|evidence/]]: Exact native words and arithmetic checks supporting the stated elementary proof, without universal source coverage.

***

The [complete elementary proof](_proof.md) keeps every native entrance,
the full donor normalization and the unchanged original price. Standing
is author-recorded, tier 0; no independent examination is claimed.

The actual-cut theorem is conditional on its explicit binary guard.
It does not assert that every positive orbit enters that guard or that
a smaller current-cut rank is below an earlier original rank.
The proof uses ordinary positive integer divisibility and rank order.
Its initial OO word fails on both the 3x-1 and 5x+1 controls.

**Research role.**
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_donor_payments|The late-donor construction combines this guarded supplier with the original-price induction and isolates the remaining coverage problem]].
The special exponential source is the same family as
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511's terminal companion construction]];
the identity and arithmetic used here are rederived in the proof.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L11115_guarded_long_donor_merger/evidence/main.py
```

The entry replays exact words, full signed coefficients, original CRT
guards and positive arbitrary-coefficient examples. The general result
rests on the displayed algebraic proof, not a finite census.

## Roadmap

The stated guarded identity is closed at author scope. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words|complete source-selected supplier]]
still needs an originally affordable merger or covered continuation for
each input outside the known guards.
