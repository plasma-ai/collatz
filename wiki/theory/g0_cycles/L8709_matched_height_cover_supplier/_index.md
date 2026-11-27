---
name: theory/g0_cycles/L8709_matched_height_cover_supplier
desc: "L8709: Open uniform coverage of possible ordinary minimum heights by actual matched path-image windows."
id: L8709
statement: >-
  For every positive rational two-sheet unit physical cycle of an odd R_B padding word, with k=4N+sum a_i, e=8N+sum a_i, D=2^e-3^k>0, G=(C+D)/258, v_43(G)=v_43(D)-1, physical minimum greater than five and 2k distinct values, rotate the physical word to its least phase and put U=k*2^e/(3D). For each rectangle (i,j,i+k,j+k), 0<=i<j<k, construct the L8706 endpoint lattice and its first actual connecting-path section. Empty sections exclude all heights. For a nonempty section substitute the first two literal prefix coordinates X_i(M),X_j(M), from a formal initial height M, into its already matched affine partition form H(X,Y); exclude M when |H(M)| is less than the least nonzero image magnitude and H(M) is not an allowed zero. Then these exclusion sets cover every odd integer M with 5<=M<U. The constant image {0} excludes no height.
status: open
depends_on: [L8706]
created: 2026-10-29T03:20:48Z
updated: 2026-10-29T05:11:14Z
---

# theory/g0_cycles/L8709_matched_height_cover_supplier

[[theory/g0_cycles/_index|..]]

***

The [[theory/g0_cycles/L8706_matched_path_image_consumer/_index|conditional consumer]]
would turn this cover into exclusion of every ordinary source in the
stated missing-43 grammar. The bound comes from the same full closed
source, with literal forcing one. The supplier quantifies over rational
words and is stronger than the ordinary-source-conditional version.
No implication from L526 to this rational supplier is claimed.

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/_index|first exact test]]
covers all 1453 odd minimum heights on the complete source that
[[theory/g0_cycles/L8708_height_independent_matched_supplier/_index|defeats height-independent supply]].
That word is also excluded by its ordinary prefix residue. The finite
test establishes neither a new infinite supplier nor an improvement
over bounded-prefix arithmetic.

## Roadmap

The missing input is a bound on the uncovered height intervals uniform
in the padding word, its period and its labels. An actual-source-only
repair could instead supply a strict window at its particular closed
height. Neither input is proved. Increasing finite certificate counts
does not supply either theorem.

The all-depth nonperiodic return statement
[[theory/g0_cycles/L8705_minimum_return_survival/_index|L8705]] is not
required by this closure-specific sketch. Other return grammars, odd
composite tuples and the coprime matched-norm branch remain separate
gaps toward L526. No strictly weaker-keystone ruling is asserted.

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/prefix_scope|qualified local analysis]] does not imply an obstruction to this uniform assertion. Adaptive divisors and additional same-word prefix constraints give a more flexible consumer in the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/calibrations|complete calibrations]]; they do not establish the fixed-consumer statement here.
