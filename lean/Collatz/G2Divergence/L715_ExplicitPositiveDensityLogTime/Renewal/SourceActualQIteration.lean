import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Recursion.FiniteIteration
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.SourceActualQ

/-!
# L715 support: Renewal.SourceActualQIteration

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/SourceActualQIteration.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Source Actual Q Finite-Horizon Iteration

This thin leaf specializes deterministic-horizon actual-`Q` iteration to
Tao's source cutoff predicate and samples the prefix from any longer iid Hold
master.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Source actual `Q` after `P` fresh steps, represented on a length-`J` iid
Hold master with `P ≤ J`. -/
theorem taoSection7SourceActualQ_eq_holdListContinuation_master_of_le
    {n : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    (hepsilon : 0 ≤ epsilon)
    {P J : ℕ} (hPJ : P ≤ J)
    (start : TaoSection7RenewalPoint) :
    taoSection7SourceActualQ n xi epsilon start =
      ∑' full : List TaoSection7RenewalPoint,
        (taoSection7HoldListPMF J full).toReal *
          (taoSection7QPrefixFactor epsilon
              (taoSection7SourceActualW n xi epsilon)
              start (full.take P) *
            taoSection7SourceActualQ n xi epsilon
              (taoSection7RenewalPathPoint start full P)) := by
  exact taoSection7ActualQ_eq_holdListQContinuationExpectation_master_of_le
    hPJ hepsilon (taoSection7SourceActualQ_finiteLimit hepsilon) start


end

end Tao
end Collatz.L715
