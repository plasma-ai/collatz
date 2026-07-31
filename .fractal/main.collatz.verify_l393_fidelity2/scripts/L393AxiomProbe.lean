import Collatz.G2Divergence.L393_ExactFactorization.FakeDiv

/-
Independent transcription-audit probe for the 17 load-bearing theorem
declarations in the L393(a)+(b) hypothesis-form fragment.  This is deliberately
not part of the artifact and does not use the repository audit executable.
-/

set_option pp.universes false
set_option pp.explicit false

#check Collatz.l393_exact_factorization
#check Collatz.l393_exact_factorization_syracuse
#check Collatz.l393_fakeDIV_empty_syracuse
#check Collatz.l393_quantified_dip_cost_syracuse

#print axioms Collatz.l393_syracuse_transfer
#print axioms Collatz.l393Ratio_pos
#print axioms Collatz.l393Y_eq_x0_mul_product_syracuse
#print axioms Collatz.l393_ratioDrifts_iff_not_cofinallyTame
#print axioms Collatz.l393_four_cell_classification
#print axioms Collatz.l393_cells_pairwise_disjoint
#print axioms Collatz.l393_exact_factorization
#print axioms Collatz.l393_exact_factorization_syracuse
#print axioms Collatz.l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV
#print axioms Collatz.l393_l325c_lower_constant
#print axioms Collatz.l393Product_bounded_of_reciprocalConvergent
#print axioms Collatz.l393_fakeDIV_empty
#print axioms Collatz.l393_fakeDIV_empty_syracuse
#print axioms Collatz.l393_killDIV_iff_wholeTameSideEmpty
#print axioms Collatz.l393_killDIV_iff_wholeTameSideEmpty_syracuse
#print axioms Collatz.l393_quantified_dip_cost
#print axioms Collatz.l393_quantified_dip_cost_syracuse
