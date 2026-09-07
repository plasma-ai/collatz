import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.ENNReal.BigOperators
import Mathlib.Probability.Distributions.Uniform
import Mathlib.Probability.ProbabilityMassFunction.Constructions

/-!
# L715 support: Basic.Probability.Finite

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Probability/Finite.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Finite PMF Conventions For Tao's Syracuse Route

This module fixes project-local finite probability notation and Tao's full-L1 total-variation
convention.  It intentionally contains no Syracuse-specific random variables, Fourier analysis, or
renewal estimates.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao


theorem pmf_sum_toReal {α : Type*} [Fintype α] (p : PMF α) :
    (∑ a, (p a).toReal) = 1 := by
  have htsum := congrArg ENNReal.toReal (PMF.tsum_coe p)
  rw [ENNReal.tsum_toReal_eq (PMF.apply_ne_top p)] at htsum
  rw [tsum_fintype] at htsum
  simpa using htsum


end Tao
end Collatz.L715
