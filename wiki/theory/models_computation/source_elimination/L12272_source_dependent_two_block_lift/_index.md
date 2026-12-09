---
name: theory/models_computation/source_elimination/L12272_source_dependent_two_block_lift
title: "Source-dependent two-block native lift"
desc: "Two full ternary divisors and a canonical endpoint can be solved by an exact exponent lift, without a bound on the source price."
tags: []
sources: []
id: L12272
statement: >-
  Let H0>=2 be an integer, q>=0 and r,c,s>=1 be integers,
  3^q divide H0, H1=2^q H0/3^q, and 3 not divide H1-1.
  For shifted inverse letters E(H)=2H-1 and O(H)=2H/3, put
  M=2*3^(r-1). There is a unique b0 modulo M making
  3^r divide 2^b0(H1-1)+1. For b=b0+Mt, t>=0, the state
  H3(t)=2^r(2^b(H1-1)+1)/3^r induces a bijection modulo 3^k
  for every k>=1. For each c,s, exactly two of the three lifts
  modulo 3^(s+1) of the solution t modulo 3^s give
  v3(2^c(H3(t)-1)+1)=s. Every such class has b>=1 representatives,
  and O^q E^b O^r E^c O^s is then a native positive integer path
  ending at a positive even rank not divisible by 3. No upper
  bound on b or inequality against a prescribed original rank is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:10:00Z
updated: 2026-12-09T08:08:24Z
---

# Source-dependent two-block native lift

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12272_source_dependent_two_block_lift/_proof|_proof]]: Two full ternary divisors and a canonical endpoint can be solved by an exact exponent lift, without a bound on the source price.

***

## Conventions

Words are read from a meeting back toward a possible donor. The shifted
rank is H=x+1 for positive physical x. An O letter is permitted only
when the entire current H is divisible by 3; it then gives the ordinary
integer 2H/3. A canonical endpoint is positive, even, and not divisible
by 3. The valuation v3 is the exponent of 3 in a nonzero integer.
Choose b0 in {0,...,M-1}. All exponent representatives used as paths
are ordinary integers, not infinite ternary strings.

## Statement and standing

The [complete proof](_proof.md) is author-recorded, tier 0. No independent
verification, keystone grade or solution of Collatz is claimed. The result supplies full native admission only; selecting a representative that pays the unchanged original remains open.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_lifting|The source-selection sketch explains the exact consumer and the remaining original-price gap]].

## How to verify

Read the proof for the quantified assertion. From the repository root run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/_index|The shared evidence describes its exact finite coverage and required inputs]].
The executable tests supplement the argument; they do not replace its
unbounded quantifiers.

## Roadmap

The stated two-block ternary admission lift is closed at author standing (tier 0; no independent review or Lean formalization). Selecting a representative that pays the unchanged original source in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_lifting|the carry-lifting sketch]] remains open.
