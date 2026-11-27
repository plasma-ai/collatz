---
name: theory/g0_cycles/shifted_gcd/L10113_zero_offset_tail
title: "L10113: A conditional zero-offset tail with unbounded reference prefixes"
desc: "A conditional zero-offset tail with unbounded reference prefixes."
tags: []
sources: []
id: L10113
statement: "In cell (3,5), remove the finite common exponent-one run from the positive ordinary pair S(l,0), l>=1, and let the next low exponent be 1+3k, k>=1. Put X_l=2*3^(3l-1)-1. If its literal 3x+1 orbit first has an exponent not congruent to one modulo three after total exponent sum s_l, including that row, then no infinite permitted pair path has k>=ceil(s_l/3). For every N>=1 there nevertheless exists a positive even l for which the first 5N exact exponents of X_l are N copies of (4,1,1,1,1)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:52:21Z
---

# L10113: A conditional zero-offset tail with unbounded reference prefixes

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10113_zero_offset_tail/_proof|_proof]]: Exact scope and argument for the author-recorded claim.

***

The tail reduction is conditional on a proved finite rejection of
one explicit ordinary reference orbit. At levels 4, 6 and 8 it excludes
all k>=2. Complete continuation of the remaining k=1 branches is open.
The second assertion refutes a uniform finite observation horizon,
without asserting that any reference orbit continues forever.

**Dependency roles.** The proof derives both assertions directly from
the physical 3n+5 row and an elementary power-of-729 congruence.

The [proof](_proof.md) gives the argument. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/_index|The shared exact evidence]] retains exact parameters and checks.

**Standing.** Author-recorded, tier 0; no independent examination or Lean warrant.

## Roadmap

The stated conclusion is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/_index|The complete-closing sketch]] records the remaining whole-word divisor and ordinary return obligations. No unrestricted cycle exclusion follows.
