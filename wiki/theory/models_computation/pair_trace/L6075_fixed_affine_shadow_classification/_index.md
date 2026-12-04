---
name: theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification
desc: "A finite cycle reduction classifies fixed affine copies of the compressed GE language for every common block length."
tags: []
sources: []
id: L6075
statement: |
  Consider the two rational affine maps h'=(243h+d)/128,
  d in {106,107}. Let a>0 and b be real constants. Suppose that
  for some integer k>=1, on every positive integer arithmetic
  cylinder realizing k such maps, x=ah+b is a positive integer
  for all sufficiently large h, and a fixed shortcut 3x+1 word
  for that cylinder sends x to ah'+b. The same a,b are used
  at every chunk boundary and the word is independent of h
  within its cylinder. Then (a,b) is exactly one of
  (17,12),(26,21),(32,27),(36,31),(39,32),(48,41),
  (54,47),(58,51),(72,62),(81,71),(87,77),(91,81).
  Every listed pair already works with k=1, and every output
  word for a k-block chunk has length 7k and odd count 5k.
  This class does not include source-dependent meeting times,
  variable affine coefficients or an arbitrary incoming-memory rule.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/_proof|_proof]]: Coefficient comparison, an exact cycle-minimum bound and complete finite walks prove the all-chunk affine classification.

[[theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/evidence/_index|evidence/]]: Complete bounded-minimum cycle enumeration and guarded affine classes with one and two incoming blocks.

[[theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/guarded_memory|guarded_memory]]: Complete one- and two-block incoming-memory affine tests retain all ternary divisors; neither finite class supplies a joining-compatible improvement.

***

The [proof](_proof.md) reduces every chunk length to positive cycles of
the integer map with odd branch (3z-115)/2. A justified bound on their
minimum makes the finite enumeration complete. It is not an extrapolation
from short words.

The [incoming-memory tests](guarded_memory.md) retain one and two incoming
ternary blocks and give their exact finite classifications. They leave
arbitrary memory open. The
[[theory/models_computation/pair_trace/L6074_guarded_source_shadows/_index|actual source construction]]
uses the a=17 copy and separate unequal heads; those heads lie outside
this fixed-clock classification.

## Verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) completes all
318 bounded-minimum walks, checks every resulting pair and every literal
one-block guard, and reproduces the two stated memory tests. No independent
review or formal verification is asserted.

## Roadmap

The fixed-affine classification is complete. It supplies no impossibility
theorem for nonlinear constructions, unbounded incoming memory or actual
head choices depending on the source.
