---
name: theory/models_computation/source_elimination/L12339_four_even_payment_guards
title: "Two four-even payment guards"
desc: "Two exact congruences give native cheaper canonical mergers at the fourth actual cut, with both clocks retained."
tags: []
sources: []
id: L12339
statement: >-
  For every positive integer R=12 modulo16, if 729 divides 64R-43
  or 729 divides 8R-5, there is a canonical rank Q<R with
  T^4(R-1)=T^(13+s)(Q-1). In the first case
  Q0=(512R-344)/729; in the second Q0=(512R-320)/729;
  in either case s=v3(Q0) and Q=(2/3)^s Q0. The inverse tails at
  H=(27R+12)/16 are respectively EE O^3 E O^3 E O^3 and
  O E O EE O E O^6. On R(j)=
  (2^(181549864782+188286357654*j+36)-452462283127)/3^23+1,
  j>=0, the two guards are exactly j=7 and j=156 modulo243.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:41:35Z
---

# Two four-even payment guards

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12339_four_even_payment_guards/_proof|_proof]]: Two exact congruences give native cheaper canonical mergers at the fourth actual cut, with both clocks retained.

***

## Conventions and scope

T is the shortcut 3x+1 map. Inverse E(H)=2H-1 and O(H)=2H/3
are read in written order with their complete integer divisors. A canonical
rank is a positive even integer not divisible by3. The source is the one
ordinary integer R-1, and the price is always Q<R.

These are two sufficient paying guards, not a classification of all
four-E tails or a cover of all sources. The fixed source of the shared
family misses both guards. Their complement remains open.

## Roadmap

The [complete argument](_proof.md) has author standing, tier 0; its
quantified scope has no asserted open proof obligation. The universal
original-priced merger selector remains open in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the complete target sketch]].
No independent verification, keystone grade or Collatz conclusion is claimed.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/_index|The shared evidence specifies the exact inputs, finite cutoff certificates and control checks]].
Its generated output is not an input to the check. The finite tests use the
bounds proved in the text and do not turn an arbitrary bounded search
into an unbounded exclusion.
