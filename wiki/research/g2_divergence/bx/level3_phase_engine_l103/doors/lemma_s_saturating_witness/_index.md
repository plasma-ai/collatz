---
name: research/g2_divergence/bx/level3_phase_engine_l103/doors/lemma_s_saturating_witness
desc: |
  Walled door: exhibit a class-A member whose odd backward steps
  saturate Lemma S's 2-Lipschitz bound s~(O(x)) = 2 s~(x), making the
  one-step format's booking sharp. Cannot work: the saturation is
  Ax2-infeasible -- the algebraic gap is (4/3)(s + C1) > 0, and the
  relaxed corner s = C1 = 0 would pin an infinite backward orbit at
  size 0, violating size properness.
tags: []
sources: []
status: walled
created: 2026-07-23T21:10:00Z
updated: 2026-10-07T21:02:42Z
---

# research/g2_divergence/bx/level3_phase_engine_l103/doors/lemma_s_saturating_witness

[[research/g2_divergence/bx/level3_phase_engine_l103/doors/_index|..]]

***

**Status: walled.**

**The idea.** The ceiling theorem bounds what the one-step engine
format certifies, booking every backward step at the Lemma-S
normalization s~(child) <= 2 s~(parent). If some class-A member
realized the odd-step bound with EQUALITY -- s~(O(x)) = 2 s~(x) along
its backward trees -- the format's booking would be sharp on a genuine
member, and the engine-format gap would collapse into a member-level
wall: no windowed refinement could beat the one-step count on that
member, and the format question behind
[[theory/g2_divergence/bx/L103_level3_phase_engine/_index|L103]]'s ceiling
would close negatively.

**Why this cannot work (the brick is elementary algebra on Ax2).** Ax2
gives the odd backward step s(O(x)) <= (2/3)(s(x) + C1), so

    s~(O(x)) = s(O(x)) + 2 C1 <= (2/3) s(x) + (8/3) C1,

while saturation demands s~(O(x)) = 2 s~(x) = 2 s(x) + 4 C1. The
requirement 2 s(x) + 4 C1 <= (2/3) s(x) + (8/3) C1 simplifies to
s(x) + C1 <= 0 -- the algebraic gap between the Lemma-S booking and
what Ax2 permits is exactly (4/3)(s(x) + C1), strictly positive
whenever s(x) + C1 > 0. At the frozen class interface (s takes values
in Z_{>=1}, C1 >= 1) the gap is always >= 8/3: no member saturates any
single odd step, let alone a backward tree of them. Even in a relaxed
framing allowing s >= 0 and C1 >= 0, the corner s = C1 = 0 would
require an infinite backward orbit pinned at size 0, violating size
properness (Ax1's sublevel sets are finite) -- so no member exists
there either.

**What survives.** The saturation target was the wrong witness shape;
the live residual is the Ax2-WINDOW-saturating witness (odd steps at
s(O) = (2/3)(s + C1)), which prices the additive constant of SL(i)'s
upper face rather than the 2-Lipschitz booking. That program is
carried at the W-SAT witness claim
[[theory/g2_divergence/bx/L156_wsat_engine_witness/_index|L156]] (this
theme), fenced to non-periodic roots and proved for the engines'
hypothesis set only: W-SAT is a size-surgered structure, not a
class-A member, and the full-class non-entailment is open there.
