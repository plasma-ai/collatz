---
name: theory/g2_divergence/L4740_protected_ge_formal_survivors
title: "Formal sources zero, one and three survive protected GE words"
desc: "A nonnegative same-count entry comparison and small ordinary positive paths prove formal ternary survivors at every excess and every allowed GE horizon."
tags: []
sources: []
id: L4740
statement: >-
  Use T and c_w defined by 2^L*T^L(n)=3^k*n+c_w on a literal
  word w of length L with k odd steps. Let tau be a nonempty string of
  blocks from {1101110,1110110}, or one of 111110,1111011011011110,1110
  followed by zero or more such blocks. Write its length and odd count
  as T0,o. For every N in {0,1,3} and every binary word w with
  3^k*2^T0>3^o*2^L, the integer
  2^L*(3^o*N+c_tau)-2^T0*c_w is not divisible by 3^k.
  Equivalently N modulo 3^K survives all paid-word tests of odd excess
  at most K for every K. This is a formal residue statement and does
  not assert that N has tau as its ordinary parity prefix.
status: proved
tier: 0
depends_on: [L4730]
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:34:19Z
---

# Formal sources zero, one and three survive protected GE words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4740_protected_ge_formal_survivors/_proof|_proof]]: A first negative-scale crossing contradicts explicit suffix bounds; a paid formal supplier would start at one of three small positive integers.

***

**Dependency roles.** The finite-word forcing estimates and reverse-scale
comparison in [[theory/g2_divergence/L4730_ge_inverse_entry_factorization/_index|L4730]]
are repeated in the proof and extended through the three explicit entries.
Only these finite-word ingredients are used, not a universal supplier premise.
[[theory/g2_divergence/L4739_ternary_zero_paid_packet/_index|L4739 supplies a counterexample outside this protected word family]].

**Standing.** Author-recorded proof and exact computational evidence, tier 0.
No independent verification or target exclusion is asserted.

The [_proof.md](_proof.md) states the argument and its scope.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/ternary_selection/_index|source-selection sketch]] keeps the unproved ordinary-source
existence step separate from this claim.

## How to verify

Read the proof and run the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/ternary_selection/evidence/_index|exact evidence with its declared finite domains]]
from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/ternary_selection/evidence/main.py
```

## Roadmap

The stated claim is closed at author scope. Coverage of a hypothetical
potential minimum and arbitrary divergent H2 remains open in the linked sketch.
