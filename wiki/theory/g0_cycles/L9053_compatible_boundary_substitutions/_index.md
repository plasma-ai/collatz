---
name: theory/g0_cycles/L9053_compatible_boundary_substitutions
desc: "A six-length common-map substitution and a two-state short/long substitution, with full ordinary transport."
tags: []
sources: []
id: L9053
statement: |
  Use T_w(x)=(3^K x+N(w))/2^A and D=2^A-3^K, with
  K the word length and A its exponent sum.
  Two literal substitutions have the following complete-source properties.
  (I) For every cyclic concatenation of 1^r 2^n with 1<=r<=6 and n>=4,
  replace each block by X_r 2^(n-4), using the six cores in the proof.
  The target has the same K,A and satisfies 81 N(t)=121 N(w)-40 D.
  It is nonbinary, hence has fewer letters above one, if at least one
  run length is at most five. The length-six core alone is neutral.
  (II) For every nonempty closed path in the two-state graph in the proof,
  replace 1^r 2^n by X 2^(n-h). The complete target preserves K,A,
  is positive and nonbinary, and satisfies
  3^12 N(t)=2^i 614269 N(w)+(3^12-2^i 614269)D,
  where i is the initial state. In either case, for D>0 and
  G=gcd(N(w),D), the target gcd is G gcd(p,D/G), with p=121
  or p=614269 respectively. A primitive ordinary source in either
  strict language has a nontrivial positive ordinary target of
  smaller primitive rank (A-K,b).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:08:14Z
---

# theory/g0_cycles/L9053_compatible_boundary_substitutions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9053_compatible_boundary_substitutions/_proof|_proof]]: Explicit neutral and strict cores, telescoping count charges and the original primitive rank.

[[theory/g0_cycles/L9053_compatible_boundary_substitutions/evidence/_index|evidence/]]: Six common-map cores and ten state bridges, with exact whole-word composition checks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) lists
every finite core and proves unbounded composition. The
[evidence](evidence/_index.md) checks their exact coefficients,
complete divisors and primitive rank.

The neutral length-six core permits arbitrary placements of that
length among the strict shorter blocks. The second construction joins
lengths one, two and three to unbounded lengths under an explicit
state-compatibility condition. These are restricted languages in the
[[research/g0_cycles/recursive_denominator_targets/_index|ordinary supplier sketch]].
They do not supply arbitrary binary mixing or nonbinary ordinary sources.

## Roadmap

Both stated languages are complete at author standing. A source-dependent
choice of compatible maps for arbitrary binary words remains open.
