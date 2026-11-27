---
name: theory/g0_cycles/L9056_binary_minimum_descent
desc: "A binary normalizer lowers the actual cyclic minimum and the refined primitive rank."
tags: []
sources: []
id: L9056
statement: |
  Use T_w(x)=(3^K x+N(w))/2^A, D=2^A-3^K, and let b count
  exponents greater than one; K,A are length and total exponent.
  Put C=12, A=11212 and B=21212. On any cyclic concatenation w of
  these tokens, substitute C->12, A->11221 and B->21122, obtaining t.
  The target preserves K,A,b and satisfies 81N(t)=73N(w)-40D.
  If D>0, its minimum cycle value is strictly smaller than that of w,
  and its full gcd is G*gcd(73,D/G), where G=gcd(N(w),D).
  If a primitive ordinary source turn has this parsing, its positive
  nontrivial ordinary target has smaller primitive rank (A-K,b,m),
  where m is the least odd cycle value. The target need not have this parsing.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:21:05Z
---

# theory/g0_cycles/L9056_binary_minimum_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9056_binary_minimum_descent/_proof|_proof]]: A binary normalizer lowers the actual cyclic minimum and the refined primitive rank.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is the
mathematical warrant; the exact executable checks are author evidence,
not independent verification.

The [[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/_index|cyclic-anchor account]]
explains this claim's role in the complete ordinary-source supplier sketch
and preserves the failed stronger inferences. It does not settle the
arbitrary binary or nonbinary supplier.

**How to verify.** Read the proof and run the command in the
[[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/_index|shared evidence account]],
which states the exact finite coverage and its limitations.

## Roadmap

The stated result is complete at author standing. The research account names
the additional source-selection hypotheses needed for a uniform supplier.
