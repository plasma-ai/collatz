---
name: theory/g2_divergence/L4903_thue_morse_depth_word_exclusion
title: The Thue-Morse depth word has no positive integer realizer
desc: Pairing consecutive depths in one specified automatic word gives complementary return prefixes with unbounded original-seed precision surplus.
tags: []
sources: []
id: L4903
statement: |
  Let tau(i) be the parity of the number of ones in the binary expansion
  of i>=0. Under the shortcut map T(x)=(3x+1)/2 for odd x and x/2
  for even x, no positive integer n has the infinite parity word
  obtained by concatenating 1^(2+tau(i))0 for i=0,1,2,... .
  More precisely, if n realizes the first 4k depth blocks, where
  k=2^j and j>=0, then log_2(n+1)>6k-10. This is a statement about
  this specified depth word only, not arbitrary automatic words or H2.
status: proved
tier: 0
depends_on: [L1020]
created: 2026-10-27T06:09:17Z
updated: 2026-10-27T06:09:17Z
---

# The Thue-Morse depth word has no positive integer realizer

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/_proof|_proof]]: Binary digit parity pairs the depth word into 23/32 macros and supplies an unbounded positive-seed separator.

[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/evidence/_index|evidence/]]: Deterministic integer checks of the ten half-macro lengths 1 through 512 at powers of two, with their complete literal realizers.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination, grade or Lean warrant is claimed. The infinite exclusion follows
from the written argument; the finite checks have only their stated scope.

**Conventions.** A parity bit 1 denotes an odd shortcut step and 0 an even
step. Thus a depth block consists of its stated number of consecutive odd
steps followed by one even step. The source n is one fixed positive integer.

**Dependency roles.**
[[theory/g2_divergence/L1020_complementary_return_certificates/_index|L1020 supplies the positive-seed separator for complementary 23/32 return words]].
The [proof](_proof.md) shows why the particular depth word supplies those
complementary prefixes at unbounded lengths.

**Scope.** This excludes the named automatic calibration without assuming
divergence. It gives no automaticity theorem for Collatz orbits and no
occurrence theorem for arbitrary H2 histories. In particular it leaves
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|the full bounded-depth divergent-orbit target]] open.

**How to verify.** Read the [proof](_proof.md). The
[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/evidence/_index|exact finite replay]]
checks the encoding, deposits and same-source divisibility for ten prescribed
prefixes, rebuilding their least positive legal shifted seeds.

## Roadmap

The stated calibration is excluded at author standing. Excluding other
automatic depth words requires their own occurrence or arithmetic argument.
