---
name: theory/g0_cycles/L2799_quotient_window_threshold
desc: "An all-scale interval reduction gives the exact radius-eleven nonconstant descent threshold and its forcing-scaled obstruction."
tags: []
sources: []
id: L2799
statement: |
  For the centered-residue constructor of L2798 with canonical powers on
  the 3x+295 source word (1,1,2,2,1,3), the least integer lift radius R
  allowing a positive nonconstant target of lower original rank, over all
  odd p>0 and dyadic q>=2, is eleven. The same minimum holds over every
  admissible integer modulus q>=2. Its exact minimax rounding error is
  47495/4506. Scaling the source and forcing by 3^n, for n>=0, gives the
  sharp radius floor(3^n*47495/4506+1/2). Thus no radius depending only on
  this source word and its counts works uniformly under forcing scale.
  Dividing an integer source and forcing by their common odd content,
  applying an admitted constructor row, and scaling the output back
  preserves every literal row, decorated inverse and original rank.
status: proved
tier: 0
depends_on: [L2798]
created: 2026-10-27T18:23:55Z
updated: 2026-10-27T18:30:11Z
---

# theory/g0_cycles/L2799_quotient_window_threshold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2799_quotient_window_threshold/_proof|_proof]]: Binary normalization, a complete small-period census, exact minimax errors and the common-content repair.

***

**Dependency roles.**
[[theory/g0_cycles/L2798_changed_count_quotient_images/_index|L2798 defines the candidate images, cyclic embedding and conditional consumer]].

Here nonconstant means primitive odd period at least two. On positive
integer 3x+1 this is exactly exclusion of the fixed point 1. On 3x+295
it is an explicit additional control convention: the admitted constant
outputs 59 and 295 are not ruled out by the theorem.

The [proof](_proof.md) reduces all scales and all possible lower-rank
targets to finite exact checks. The
[[research/g0_cycles/nonaffine_words/quotient_images/evidence/_index|evidence re-enumerates the complete census and rational interval optima]].
It also checks a source-only adaptive search, which reaches the period-three
mate at p=9,q=8,R=16. That search schedule is not the sharp optimum.

**Standing.** Author-recorded proof with finite exact evidence, tier 0.
The universal scale and forcing reductions are explicit in the proof;
no independent or formal verification is claimed.

## Roadmap

The stated threshold and content repair are proved. The failure varies
forcing and does not refute an ordinary-only supplier. On d=1 the common
content is already one, so that repair adds no ordinary coverage theorem.
