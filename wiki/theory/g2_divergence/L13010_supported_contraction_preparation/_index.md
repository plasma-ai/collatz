---
name: theory/g2_divergence/L13010_supported_contraction_preparation
title: "Supported contraction before a source-divisor exchange"
desc: "A longer same-payment preparation acquires the previously unavailable joint divisor through actual supported contractions and native placement."
tags: []
sources: []
id: L13010
statement: |
  Fix the shortcut-three source n=59718906902231428199135911, initial
  (A0,B0)=(133734320049626216811,308396621495008988467), q0=(A0*n+B0)/A0,
  and the body constants C_a=1,C_v=2,c=1/2,C_J=1,eta=15/16, with4Jstar<X.
  There are the explicitly specified21- and18-exchange schedules in the proof,
  both with first payment71, paying every current comparison and actual next
  selected cut, with final payments124 and126. They have21 and18 distinct
  originals, respectively, use the current q and q/2 as paid adaptive auxiliaries,
  and have causal actual-pair-difference support for every output and coefficient.
  They acquire43, then the joint divisor73*3301, and its large-value recovery.
  For each schedule, direct composition from its output at104 to its final large
  original has Jstar>X at every cut105..148. The source first descends at149.
  The complete45305-triple enclosing bank for71..148 has61 triples supported by
  the initial numerator, denominator11 and actual pair differences through148.
  Exactly one of these contains43 or3301: M=1247*2^23,Q=3^21,D=M-Q=73*3301.
  If a completely paid supported path from q0 with all cuts in71..148 acquires
  either43 or3301, its first acquisition of these primes uses M/Q and acquires43.
  No unbounded extension or divergent source is asserted.
status: proved
tier: 0
depends_on: ['L12988', 'L13004']
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T14:12:40Z
---

# Supported contraction before a source-divisor exchange

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13010_supported_contraction_preparation/_proof|_proof]]: Author-recorded proof of L13010, with finite coverage and remaining implications explicit.

[[theory/g2_divergence/L13010_supported_contraction_preparation/evidence/_index|evidence/]]: Exact reproducible checks for the computational clauses of L13010.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md) gives the argument and its scope. No independent verification, formal proof or solution of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 supplies complete prices and source cancellation]]; [[theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/_index|L13004 supplies the exhaustive native continued-fraction enclosure]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13010_supported_contraction_preparation/evidence/main.py
```

Default and `--quick` both rebuild the45305-triple enclosing bank and its61 supported triples, then independently replay the21- and18-exchange schedules. Runtime is about90 seconds on one thread. Exact integers and fractions are used; the explicit ratios are retained in the checker. No saved bank or success flag is consumed.

## Roadmap

The stated result is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|The source-exchange sketch retains the separate whole-H2 acquisition gap]].
