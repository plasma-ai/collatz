---
name: theory/g1_tower/L3381_slow_cube_free_h1_exclusion
desc: |
  A cube-free, slowly deepening formal H1 word has no positive integer
  realizer. Long substitution blocks are excluded with their full
  rational backward-extension height retained.
tags: []
sources: []
id: L3381
statement: |
  Let t_j=s_2(j) mod 2, b_j=floor(log2(log2(j+2))), and
  d_j=6+2b_j+t_j for j>=0. Form w=1^d_0 0 1^d_1 0 ....
  At time t let a_t be the number of consecutive ones starting there,
  zero at a zero, and B_t=3a_t-2t. Every run anchor is
  present-dominated, meaning B_t=max_(u>=t)B_u, and every fixed depth
  bound is eventually exceeded at all present-dominated times.
  If c_j is the jth run anchor, then d_j/log2(c_j+2) tends to zero.
  The depth word contains no cube uuu with u a nonempty finite word.
  Nevertheless no positive integer shortcut 3x+1 orbit has parity
  word w.
status: proved
tier: 0
depends_on: [L3380]
created: 2026-10-26T10:30:00Z
updated: 2026-10-26T10:38:23Z
---

# theory/g1_tower/L3381_slow_cube_free_h1_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3381_slow_cube_free_h1_exclusion/_proof|_proof]]: Symbolic H1 and cube-freeness, followed by a rational backward
extension of long constant-base Thue-Morse blocks and its height bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the symbolic assertions and the integer exclusion. Its only arithmetic
premise is
[[theory/g1_tower/L3380_thue_morse_reset_budget/_index|the explicit
uniform Thue-Morse block budget]], also at author standing.

This is a class exclusion relevant to L527, not a proof of that pillar.
H1 geometry alone allows arbitrarily slow depth growth; this particular
slow word is removed by its substitution structure, rather than by
deriving logarithmic depth growth.

**Comparison.** The depth word is cube-free, so in a literal description
u_1^L_1 ... u_q^L_q every exponent is at most two. Its un-repeated
depth cost is therefore at least half the represented depth.
[[theory/g1_tower/L3160_repeated_reset_compression/_index|The
vanishing-description-cost criterion for literal powers]] cannot
apply to a positive fraction of this word. Every fixed number of
its runs also has vanishing depth mass per elapsed time.

The whole literal gap series has tending gaps and locally clustered
exponents, the hypotheses of
[[theory/g1_tower/L781_tower_mahler_linear_obstruction/_index|the
general finite linear Mahler obstruction]]. That comparison is not a
premise: the proof uses varying evaluation points on finite constant-base
blocks, not one finite global functional equation for the whole word.

## Roadmap

The explicit word is excluded. Arbitrary H1 words need not contain the
substitution blocks used in this proof. Supplying a corresponding
actual-chain budget remains open.
