---
name: theory/g0_cycles/L9055_inserted_run_descent
desc: "A common multiplier61 gives strict literal descent for padded lone ones and long two insertions."
tags: []
sources: []
id: L9055
statement: |
  Use T_w(x)=(3^K x+N(w))/2^A, with K=length(w) and A=sum(w).
  Put C=12. For any cyclic concatenation w of C, 1C^2, and 2^j C^2
  with j>=2, replace these tokens respectively by C, 11311, and
  211 2^(j-2)114. The target t has the same K,A as w and
  81N(t)=61N(w)-100D, where D=2^A-3^K.
  If D>0 and G=gcd(N(w),D), then t is positive and nonbinary and
  gcd(N(t),D)=G*gcd(61,D/G). If one primitive ordinary source turn
  has this parsing, its target has smaller primitive rank (A-K,b),
  where b counts exponents greater than one, and is nontrivial.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:21:05Z
---

# theory/g0_cycles/L9055_inserted_run_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9055_inserted_run_descent/_proof|_proof]]: A common multiplier61 gives strict literal descent for padded lone ones and long two insertions.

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
