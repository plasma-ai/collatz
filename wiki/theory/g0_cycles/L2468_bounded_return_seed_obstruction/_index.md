---
name: theory/g0_cycles/L2468_bounded_return_seed_obstruction
desc: "Every specified nonidentity periodic seed escapes a free four-return affine grammar, without a state-count cutoff."
tags: []
sources: []
id: L2468
statement: |
  Let O=1 and Z=10 in shortcut bits, and let P=OZ. Consider
  normalized affine states sigma(x)=(a/b)3^(-d)x+
  m/(b3^max(d,0)), with positive odd a<=127 and b<=31,
  both prime to three and gcd(a,b)=1. Among all P-periodic seeds
  with -2<=d<=6 there are exactly 23949. Every nonidentity seed
  has an infinite forward orbit under the free macro alphabet
  {OZ,OZ^2,O^2Z,O^2Z^2}; no finite forward-closed completion
  contains it. The exact certificate reaches either a half-line
  escape or a repeated probe value with changed slope after at
  most two macros and at most 24 further P probes. The result
  does not cover unbounded seed parameters or a height-dependent
  ordinary-source language that forbids arbitrarily long P runs.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:36:52Z
---

# theory/g0_cycles/L2468_bounded_return_seed_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2468_bounded_return_seed_obstruction/_proof|_proof]]: Complete periodic-seed reduction and exact certificates that rule out every finite completion in the stated domain.

[[theory/g0_cycles/L2468_bounded_return_seed_obstruction/evidence/_index|evidence/]]: Every specified native periodic seed, exact affine rows, infinite-escape certificates, and the separate finite-marker control sets.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
reduces seed completeness to a finite native-cycle census and gives
two certificates of infinite escape. The [evidence](evidence/_index.md)
recomputes the census and every escape. No numerical state cutoff is
used as an infinitude conclusion.

**Dependency roles.** All arithmetic and finite certificates are derived
here. [[theory/g0_cycles/L2458_finite_binary_fold_obstruction/_index|The
full-binary finite-state obstruction]] and
[[theory/g0_cycles/L2462_finite_marker_anchor_obstruction/_index|finite
marker separation]] are related formal restrictions, not dependencies.
The [[research/g0_cycles/integral_return_folding/layered_selection|ordinary-source
sketch]] retains a height-dependent language as a distinct possibility.

## Roadmap

The bounded-seed assertion is complete at author standing. Unbounded
parameters and ordinary-source-conditioned grammars remain outside it.
