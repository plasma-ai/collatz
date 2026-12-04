---
name: theory/g0_cycles/L8592_gap_invariance_cutoffs/_refutation
desc: "Literal counterexamples to two stronger gap-fiber invariance cutoffs."
tags: []
sources: []
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8592_gap_invariance_cutoffs/_refutation

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the literal mixed source and original-family conventions]].
Here D=2^E-3^K, n_i=D*x_i, h_i=floor(log2 x_i), alpha=log2(3), and
N(z)=|z|*|z|_2*|z|_3. A nonzero form is strict when N(T)<1.
Every primitive divisor is the actual integer gcd. Heights and coefficient
recipes are proposed before exposing free block permutations; realization
remains part of the event. These are rational-source statements, with no
assertion that a source is an integer cycle.

Let sigma_p=v_p(A_G), with A_G nonzero. If S_min is the first free block's
binary offset and d_min the last free block's ternary distance, a sufficient
condition that a realized valuation is fixed throughout the gap fiber is

    v2(DT) < sigma2 + S_min + 1,
    v3(DT) < sigma3 + d_min - 3.

The proposed stronger cutoffs use +5 in the first test and no -3 in the
second. Both are false. A concrete word, with parentheses denoting four-step blocks, is

    w=(1111)^2 (1131) (1111)^6 (1311), 21.

It has K=41 and E=65 and is a literal small BOD source.

* For T=x0-x1 and G=1->0, permuting block 2 gives binary valuations
  [11,10,9,8] in the listed four-block order. At the retained word,
  v2(DT)=10, A=-1, S_min=7. The proposed cutoff is 12, so it falsely declares
  this value fixed. The sufficient cutoff is 8 and does not do so.
* For T=x0-x11 and G=11->0, permuting block 9 gives ternary valuations
  [2,3,3,3]. The retained valuation is 3, sigma3=0 and d_min=5. The proposed
  cutoff is 5 and falsely declares it fixed; the sufficient cutoff is 2.


These are counterexamples to the stated invariance assertions. They do not
refute the decoder of L8591, the eventual supplier estimate, or L526.


## Evidence and scope

[[theory/g0_cycles/L8591_single_gap_decoding/_index|L8591 supplies the fixed-recipe affine decoder and type average]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The literal exact replay]] preserves the declared
finite domains and counterexamples. The probability estimates are the author
arguments above, not consequences of a finite pass. The q=3,c=1 source and
its ternary decoder do not exclude the native 3x-1 or 5x+1 control cycles.
