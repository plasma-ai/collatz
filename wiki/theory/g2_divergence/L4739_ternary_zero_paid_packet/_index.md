---
name: theory/g2_divergence/L4739_ternary_zero_paid_packet
title: "A literal paid packet defeats the uniform zero-residue premise"
desc: "A positive-prefix word without a tape-only supplier admits ordinary suppliers of excess four on the zero ternary class, with full gain 81/64."
tags: []
sources: []
id: L4739
statement: >-
  Let T be the shortcut 3x+1 map, with word price 3^k/2^L.
  Put tau=111111101001100 and V=011011000101101. Every positive n
  with n=18559 modulo 32768 has literal prefix tau. For h>=3 with
  3^(h-2) dividing n, the positive odd source m_h=2^h*n/3^(h-2)-1
  follows 1^h V to the same endpoint, with complete relative price
  3^(h-2)/2^h, which exceeds one exactly for h>=6. Every nonempty
  prefix price of tau exceeds one, yet no strict supplier with at most
  ten odd steps exists. In particular n=1820799+2654208t and
  m=1438655+2097152t, t>=0, have excess four and full gain 81/64.
  Thus the assertion that formal ternary zero survives every depth
  for every positive-prefix word without a tape-only supplier is false.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:34:19Z
---

# A literal paid packet defeats the uniform zero-residue premise

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4739_ternary_zero_paid_packet/_proof|_proof]]: Affine word identities construct the positive source; a complete short-word enumeration excludes every tape-only supplier.

***

A tape-only supplier means a word with no more odd steps than the original
whose complete price is strictly larger. The [congruence factorization](../../../research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/ternary_selection/congruences.md)
explains why its integrality does not depend on additional ternary digits.
The explicit family is distinct from L4733: its intercept, original word and
ternary divisibility guard differ. It establishes a finite-cylinder operation,
not its occurrence on every exceptional orbit.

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
