---
name: theory/g2_divergence/L801_residue_cover_height_separation
desc: |
  L801: a complete 16-column residue cover yields a full integral span
  below 2^13483 at r=12288. At actual r=613 every anchor choice in a
  natural chart fails the small-cover premise, but integral anchor
  completion still supplies a full span below 2^708.
tags: []
sources: []
id: L801
statement: |
  For M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r, the two
  retained literal sign inputs at r=613 and r=12288 have actual
  F_5 difference-complexity jumps at N_1=1224 and 24574,
  respectively, complexities r-1 to r, window ranks r and r+1,
  and complete signed agreement excess E_r<r/10. For r=12288,
  normalize the sign rows by retaining row zero and halving each
  other row's difference from it, and use pivot columns r+1,...,2r.
  The pivot quotient is cyclic of order d, 2^64270<=d<2^64271,
  with unit free column zero. On free columns 0,...,15 the retained
  basis of the complete congruence lattice has T<2^4018 and
  twice its certified covering radius less than 2^4021. L800
  supplies r+1 integer vectors spanning ker_Q M_r, all of height
  below 2^13483<2^((9/2)r). L802 also completes these anchors
  directly in the original coordinates below 2^13485.
  For r=613 let G=(1-X^302)(1+X^2+...+X^312), let R be the
  retained primitive generator of the degree-below-614 kernel,
  and use pivot {0,...,613}\{298}. The exact common content g
  has 1300 bits and g/2^612 has 688 bits. The column-image pivot
  quotient is cyclic of order d=|R_298|, with 708 bits. Its whole
  free-column character has values in {-1,0,1} and total absolute
  weight seven. Every selection of anchors covering all residues
  has radius greater than 2^703, and every rationally full family
  in this congruence lattice has height greater than 2^704.
  Thus no selection satisfies T,R_cover<=2^(r/2) in this chart.
  Nevertheless a single integral anchor relation, together with
  column-image generation, gives by L802 a full rational kernel
  span below 2^708<2^((9/2)r). Neither finite conclusion asserts
  an unbounded-level selection theorem or an all-chart obstruction.
status: proved
tier: 0
depends_on: [L799, L800, L802]
created: 2026-10-20T21:36:16Z
updated: 2026-10-20T21:36:16Z
---

# theory/g2_divergence/L801_residue_cover_height_separation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L801_residue_cover_height_separation/_proof|_proof]]: Exact finite residue-cover separation, the image-content computation,
and two integral full-span constructions in the original coordinates.

[[theory/g2_divergence/L801_residue_cover_height_separation/evidence/_index|evidence/]]: Full exact replay of two actual qualifying windows, the complete
residue-cover obstruction, the retained sixteen-column lattice basis,
and both original-coordinate integral spanning bounds.

***

**Standing.** Exact finite author result by Plasma AI, tier 0.
The [proof](_proof.md) identifies every algebraic implication, and
the [evidence](evidence/_index.md) rechecks the literal inputs and
integer inequalities. No stored success output, private input or
unheld height theorem is a premise.

The small-cover hypothesis asks for a fundamental domain bounded by
2^(r/2), not merely a short vector or a determinant of the expected
size. The r=613 example rules out that hypothesis for every anchor
subset in its specified chart. It does not rule out the fixed
exponential rate c=9/2: the actual integer construction lies well
inside that rate. The r=12288 example supplies a complete positive
certificate for a 16-dimensional cover, improving the two-coordinate
span of [[theory/g2_divergence/L799_minor_content_height_separation/_index|L799]].
The complete residue representatives and their integral full-span height
bound are supplied by
[[theory/g2_divergence/L800_image_quotient_residue_cover/_index|L800's
image-relative covering construction]].

The supported construction measures a full anchor span in the original
integer coordinates and proves that the anchor columns generate the
whole column image. The conditional theorem is
[[theory/g2_divergence/L802_integral_anchor_completion/_index|L802]],
and the editable route and same-level SM interface are in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/residue_cover|residue-cover
investigation]]. The universal low-collision height link remains open.

## Roadmap

The finite comparison is complete at author tier 0. The linked
investigation retains the open unbounded-level anchor-height estimate;
neither finite input settles it.
