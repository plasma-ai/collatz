---
name: theory/g0_cycles/L2914_unguarded_integral_return_fold
desc: "An integer fold puts every P/R/V return cycle into rank rotation; a complete decorated-context bound excludes a large bounded-fold class."
tags: []
sources: []
id: L2914
statement: |
  Put b=2^H and J_H={h in Z:b<=h<2b, h=3 mod4,3h+1>=4b}.
  Consider a primitive positive ordinary 3x+1 odd cycle whose literal
  first returns to J_H, with all states below 4b, have words
  P=(1,2), R=(1,3,1), V=(1,3,1,1). Expand each V into
  A(w)=(9w+5)/8 followed by B(w)=(9w-5)/8 in w=(h+5)/8.
  Let z be the greatest expanded vertex, n=#P+#R+2#V, c=#R,
  and f the number of expanded vertices w>(8z+5)/9. Replacing
  precisely those vertices by 3(w+1)/4 gives n distinct positive
  integers whose successor ranks rotate by c. Their exact rows
  are P,A,B,R,D,E as stated in the proof, with D(w)=(27w+24)/32
  and E(w)=(27w+9)/32. No order guard on the source is assumed.
  With P(w)=9w/8 and R(w)=(27w+7)/32, the folded cyclic word is a
  concatenation of the tiles P,R,AB,DB,AEB, exactly f of them DB
  or AEB. Let K and F be the physical odd period and total exponent
  of the cycle, m its least odd state, and Delta'=z'-a', where a'
  and z' are the least and greatest of those n integers. Then
  K=2n+c, F=3n+2c, gcd(n,c)=gcd(F,K)=1, 9/22<c/n<1/2, m>=47 and
  Delta'<2m/27. These clauses are unconditional.
  If f<=18000000, then, conditional on L328's qualified logarithm
  inequality, n<2^34 and K<5*2^33.
status: proved
tier: 0
lean: Collatz.L2914.claim
depends_on: [L328]
created: 2026-10-26T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/g0_cycles/L2914_unguarded_integral_return_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2914_unguarded_integral_return_fold/_proof|_proof]]: A residue-preserving fold removes the source order guard; sparse edits of the full mechanical language retain an effective period bound.

[[theory/g0_cycles/L2914_unguarded_integral_return_fold/evidence/_index|evidence/]]: Exact checks of the integer fold, boundary path, mechanical tile grammar, context-edit bound, effective tail, and comparison-map controls.

***

**Standing.** Author-recorded, tier 0. The integer fold, its tile
grammar, rank rotation, and the totals, slope, minimum and width
estimates are elementary and unconditional. Only the effective period
bound uses
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's qualified
logarithm inequality]], whose published source is claims checked and
proof unverified. The [proof](_proof.md) and [exact evidence](evidence/_index.md)
give the construction, its complete finite tail inputs and its limits.
The declaration named in the `lean:` field, `Collatz.L2914.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide); it takes
L328's measure, `Collatz.L328.measure`, as the hypothesis of the period
bound. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded.

The fold removes the ordering premise of
[[theory/g0_cycles/L2913_guarded_integral_domino_bound/_index|the guarded
P/R/V consumer]]. It introduces the two additional down rows D,E;
their full carries cannot be discarded. The full grammar is counted
without a fold restriction in
[[theory/g0_cycles/L2916_full_fold_language_consumer/_index|L2916]].
That count gives a stronger minimum bound and a finite exclusion.
The complete dyadic P/R/V return class is excluded by the independent
explicit analytic and finite argument in
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920]],
which uses only this claim's elementary structural fold.

**Qualified exclusion corollary.** With the additional published floor
K>7.20*10^10, the class f<=18000000 is empty. This is Hercher's
Corollary 24, Table 1, final all-m row, consumed at
[[../library/hercher_2023_no_mcycles_91/_index|claims-checked standing,
with its computational inputs unverified]]. It is separate from the
period bound and does not use the paper's corrected Theorem 21.

The construction acts on one ordinary integer cycle. The inserted and
folded vertices are auxiliary integers, not asserted to be physical
Collatz iterates. Rational cycles do not supply its integer rounding or
context spacing. The theorem on this card does not itself exclude the
unrestricted return class, and none of these results proves L526.

## Roadmap

The stated fold and bounded-fold period bound have no remaining proof
obligation at author standing. For the whole target, the
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
sketch]] requires separate control of the return words outside L2920's
dyadic P/R/V class.
