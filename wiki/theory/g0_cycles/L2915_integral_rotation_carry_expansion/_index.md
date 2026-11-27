---
name: theory/g0_cycles/L2915_integral_rotation_carry_expansion
desc: "A guarded integral rotation-and-carry graph represents every W(k,r) return cycle and preserves distinct endpoints and complete-context spacing."
tags: []
sources: []
id: L2915
statement: |
  Let b=2^H, H>=1, and J_H={h in Z:b<=h<2b,h=3 mod4,
  3h+1>=4b}. A primitive positive ordinary odd Collatz cycle whose
  literal first returns to J_H, with all states below 4b, have words
  W(k,r)=(1,k,1^r), k>=2,r>=0, admits the following integral
  expansion. A hole h becomes Z=9(h+1)/4. Put q=v2(Z-1),
  C_q(Z)=Z-1+2^q, and on I_H=[3b,6b) use F_H(u)=3u/2 for
  u<4b and F_H(u)=3u/4 for u>=4b. Each return becomes C_q
  followed by s=r+2 integral F_H rows, exactly q of the latter
  using division by four, ending at its first odd vertex. Conversely,
  an integral C_q/F_H segment ending at its first odd vertex, with
  endpoints in J'_H={Z an odd multiple of nine:3b+3/2<=Z<=9b/2},
  s>=2, exactly q division-by-four rows and
  (Z-1)/2^q>=3 reconstructs the literal W(q+1,s-2) return.
  For n returns and physical odd period K, all N=K+n expanded
  vertices are distinct ordinary integers in I_H. Equal complete
  contexts containing J homogeneous rows have distinct terminal
  vertices whose difference is a nonzero multiple of 3^J; each
  complete context retains the q label of every carry row.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T02:33:08Z
---

# theory/g0_cycles/L2915_integral_rotation_carry_expansion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_proof|_proof]]: Literal integer conjugacy, its essential division-count guard, distinctness, and the exact nested-carry obstruction.

[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/evidence/_index|evidence/]]: Exact literal paths, homogeneous expansions, division-count and nested-order failures, and the comparison-map controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary.
The [exact evidence](evidence/_index.md) reconstructs ordinary deep paths,
the unequal-division rational control, and the two explicit failures of
dropping a guard or imposing monotone carry order. The finite tests are
not an independent verification or a cycle exclusion.

This provides a common integral graph for the whole W family in the
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
sketch]]. It retains the unbounded Mersenne carry. The construction is
different from the finite six-row
[[theory/g0_cycles/L2914_unguarded_integral_return_fold/_index|P/R/V fold]].
It requires neither a fixed k nor a geometric order premise.

## Roadmap

The expansion and spacing theorem have no remaining obligation at author
standing. A uniform bound on the complete decorated context language is
missing for the whole W family. A separate
[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_index|physical-word
count excludes the subclass with every k>=17]], retaining arbitrary return
depth. Its [[theory/g0_cycles/L2432_short_w_return_frequency/_index|weighted
extension]] forces more than K/2048 returns with r<=23 in any whole W
cycle of physical period K. The remaining frequent-short regime is open.
Dyadic carry intervals can nest and reverse order. Their shadow
gaps admit the transformed 3x-1 control, so monotone gap descent is false.
The proof states the remaining finite-clock interaction explicitly.
Old suffixes with further large divisions are outside this W family;
neither whole-boundary coverage nor L526 follows from the representation.
