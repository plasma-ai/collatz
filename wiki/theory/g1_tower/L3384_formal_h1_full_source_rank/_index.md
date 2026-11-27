---
name: theory/g1_tower/L3384_formal_h1_full_source_rank
desc: |
  A quadratic-depth formal H1 word has unbounded three-step source
  rank, with an exact determinant valuation at every order.
tags: []
sources: []
id: L3384
statement: |
  Let q=3/2, d_j=j^2+2 and g_j=1 for j>=0. For j>=3 set
  u_j=2^j+2^(j-1)q^d_j+2^(j-2)q^(d_j+d_(j-1)).
  For every n>=1 and integer c>=3 define U_ik=u_(c+i+3k),
  0<=i,k<n. Put e_J=2J^2-2J+5. Then
  v2(det U)=n(c-2)+2n(n-1)-sum_(i=0..n-1)e_(c+4i),
  and in particular U has rank n. The formal shortcut word with
  consecutive odd-run depths d_j and single even gaps has H1:
  its present-dominated depths tend to infinity. No positive integer
  realizer of this infinite word is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T15:40:00Z
updated: 2026-10-26T15:47:18Z
---

# theory/g1_tower/L3384_formal_h1_full_source_rank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3384_formal_h1_full_source_rank/_proof|_proof]]: A unique least-valuation determinant term proves full source rank;
comparison with the next anchor proves formal H1.

[[theory/g1_tower/L3384_formal_h1_full_source_rank/evidence/_index|evidence/]]: Exact rational determinant checks for the all-order quadratic-depth
source-rank formula and the interior pd comparison.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
an all-order valuation argument. The
[finite replay](evidence/_index.md) checks selected exact determinants
but is not the reason for the universal quantifier.

Here a formal word assigns depth d_j-r to offset r in an odd run,
and depth zero at an even time. With score B_t=3a_t-2t, a
present-dominated time attains the maximum of B on its future tail.
H1 means these present-dominated depths tend to infinity. These
symbolic assignments do not assert an orbit of one positive integer.

The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/source_minor_images|source-minor
construction]] uses the full integer source kernel to avoid assuming
bounded source rank. This example explains why that repair is needed
when transporting a fixed-width operator beyond an exact phase ramp.

**Controls.** The statement supplies no arithmetic exclusion of this
word, of positive cyclic words, or of a fixed seed. It cannot discard
the seed-seven root, and it makes no claim about the 3x-1 or 5x+1 maps.

## Roadmap

Formal H1 alone does not supply a bounded source rank on this grid.
Different grids or word-dependent operators are not ruled out.
Their integral coefficient costs, and their use on an actual H1
integer orbit, remain separate arithmetic questions.
