---
name: theory/g0_cycles/L2430_complete_short_return_fold
desc: "A residue-dependent integer fold gives rank rotation for the complete P/Q/D/R/V return alphabet while retaining all affine carries."
tags: []
sources: []
id: L2430
statement: |
  Let b=2^H, H>=8, and J_H={h in Z:b<=h<2b,h=3 mod4,3h+1>=4b}.
  Suppose one primitive positive ordinary odd Collatz cycle has all
  states below 4b and every literal first return to J_H is one of
  P=(1,2), Q=(1,1,3), D=(1,2,2), R=(1,3,1), V=(1,3,1,1).
  Use U=(h+5)/4 and expand V into A(U)=(9U+10)/8 followed by
  B(U)=(9U-10)/8. Let z be the largest expanded vertex and T=(8z+10)/9.
  Replace each vertex U>T, of type Q,D,R respectively, by
  (3U-1)/4, 3U/4, (3U+6)/4, transforming both incident rows.
  The resulting n vertices are distinct positive integers, both incident
  affine equations are preserved, and sorted successor ranks rotate by c,
  where c is the number of 27/32 rows and gcd(n,c)=1.
  If K,A_tot,m are the physical odd period, exponent sum and minimum,
  then K=2n+c, A_tot=3n+2c, 9/22<c/n<1/2, and the folded width is
  less than 4m/27. The full labelled length-l context count is less than
  17(l+1)(15/2)^(l/2) for every l>=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:15:43Z
---

# theory/g0_cycles/L2430_complete_short_return_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2430_complete_short_return_fold/_proof|_proof]]: Exact residue classes, incident-row identities, group separation, rank rotation, and a minimum-to-width comparison.

[[theory/g0_cycles/L2430_complete_short_return_fold/consumer|consumer]]: The unresolved full-language consumer, its exact finite survivors, the rank-break bound and signed gap transport.

[[theory/g0_cycles/L2430_complete_short_return_fold/evidence/_index|evidence/]]: Exact short rows, every new fold type, finite candidate universes, complete grammar counts, gap identities and the unresolved numerical consumer.

[[theory/g0_cycles/L2430_complete_short_return_fold/grammar|grammar]]: The complete enlarged tile grammar, its three down decorations, and an explicit context bound with both boundary states.

***

**Standing.** Author-recorded, tier 0. The [fold proof](_proof.md)
preserves original and inserted vertices and proves rank rotation and
the width comparison. The [grammar](grammar.md) retains every carry
decoration. Exact [evidence](evidence/_index.md) checks the identities,
integer witnesses, finite supersets, and rational controls. No independent
review or cycle exclusion is claimed.

Here D is the physical return (1,2,2); it is different from the auxiliary
down row in the [[theory/g0_cycles/L2914_unguarded_integral_return_fold/_index|P/R/V
fold]]. The alphabet includes every literal return of at most three odd
steps and the additional word V. It does not cover arbitrary return words.

The [consumer analysis](consumer.md) explains why the larger decorated
language does not close the whole short class, records the surviving finite
instances, and gives the exact signed gap equations. It belongs to the
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
argument]], whose target still requires unrestricted old suffixes.

## Roadmap

The stated fold and count have no remaining mathematical obligation at
author standing. The cycle-exclusion consumer still needs a stronger
ordinary-source restriction on the carry labels; its finite remainder
and infinite tail are both unresolved. The rational controls refute
neither the integer-source restriction nor the target.
