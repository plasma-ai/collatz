import CollatzPosDens
import Solution.Basic

/-!
Our check file, kept outside the repository's tree. It prints the type and the
axioms of the four main theorems and of the inner declarations that the
reduction uses. Only `propext`, `Quot.sound` and `Classical.choice` are allowed.
-/

-- The four main theorems of the challenge.
#check @positive_density_collatz_reaches_one
#print axioms positive_density_collatz_reaches_one
#check @positive_density_collatz_and_collatzAccel_reaches_one
#print axioms positive_density_collatz_and_collatzAccel_reaches_one
#check @positive_density_collatz_and_collatzAccel_reaches_of_coprime_six
#print axioms positive_density_collatz_and_collatzAccel_reaches_of_coprime_six
#check @positive_density_collatz_and_collatzAccel_reaches_of_not_three_dvd
#print axioms positive_density_collatz_and_collatzAccel_reaches_of_not_three_dvd

-- The inner declarations.
#check @CollatzPosDens.div_rpow_mul_towerConstant_le_ncard_reach
#print axioms CollatzPosDens.div_rpow_mul_towerConstant_le_ncard_reach
#check @CollatzPosDens.sources_subset_Ico_of_odd
#print axioms CollatzPosDens.sources_subset_Ico_of_odd
#check @CollatzPosDens.exists_goodSeed
#print axioms CollatzPosDens.exists_goodSeed
#check @CollatzPosDens.historyEndpointAt_large
#print axioms CollatzPosDens.historyEndpointAt_large
#check @CollatzPosDens.length_le_hb_of_mem_firstCrossing
#print axioms CollatzPosDens.length_le_hb_of_mem_firstCrossing
#check @CollatzPosDens.hb_eq
#print axioms CollatzPosDens.hb_eq
#check @CollatzPosDens.hundred_one_mul_scale_le
#print axioms CollatzPosDens.hundred_one_mul_scale_le
#check @CollatzPosDens.sum_range_scale_add_le
#print axioms CollatzPosDens.sum_range_scale_add_le

-- Named in the inspection as the public statement that holds the private step.
#check @CollatzPosDens.four_thousand_ninety_six_le_inverseOrbit_fullWord
#print axioms CollatzPosDens.four_thousand_ninety_six_le_inverseOrbit_fullWord
