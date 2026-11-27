---
name: theory/g0_cycles/L2334_uniform_seed_return_families
desc: "Uniform seed-return certificates for fixed cores, positive minus-cycle prefixes, and two elementary prefix classes."
tags: []
sources: []
id: L2334
statement: |
  The seed-return comparison of L2332 holds for every H and actual
  denominator d whenever the normal prefix before its terminal high
  letter belongs to any of these classes: (a) all normal nonunit letters
  are among the first five positions and are at most four; (b) there is
  exactly one normal two, at position at most 33, and all other normal
  letters are one; (c) any prefix, starting at any phase, of the periodic
  exponent word of a positive 3x-1 cycle through 1, 5 or 17;
  (d) every normal letter is at least two; (e) its full affine numerator
  R is less than N=3^m. These assertions are uniform in height and
  normal-prefix length, with no restriction on the last letter except ell>H.
status: proved
tier: 0
depends_on: [L2333, L1084]
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2334_uniform_seed_return_families

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2334_uniform_seed_return_families/_proof|_proof]]: Finite bases and explicit growth comparisons prove the stated infinite prefix families.

[[theory/g0_cycles/L2334_uniform_seed_return_families/evidence/_index|evidence/]]: Exact finite bases for 1052 fixed cores and the three periodic minus-reference families.

***

**Dependency roles.** [[theory/g0_cycles/L2333_fixed_core_tail_certificate/_index|L2333 supplies the finite height and fixed-core tail reductions]].
[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084 supplies the elementary numerator classification when R is less than N]].
The [proof](_proof.md) states the remaining elementary inequalities and
the finite bases. No coverage of arbitrary mixed prefixes is asserted.

**Standing.** Author-recorded, tier 0. This is a proof with exact finite
base cases, not an independent review or a proof of the cycle target.
From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2334_uniform_seed_return_families/evidence/main.py
```

The evidence constructs all $1052$ fixed cores, performs the proof-derived
finite tests, and checks the minus-cycle prefix bases and small heights.

## Roadmap

The stated families are closed. Arbitrarily late or repeated nonunit
letters remain outside these certificates. [[theory/g0_cycles/L2332_seed_return_comparison/_index|SD for that class remains open]].
