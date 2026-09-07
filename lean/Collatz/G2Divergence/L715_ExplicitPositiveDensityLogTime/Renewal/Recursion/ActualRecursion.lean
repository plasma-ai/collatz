import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Recursion.Expectation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Recursion.FiniteApprox

/-!
# L715 support: Renewal.Recursion.ActualRecursion

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QActualRecursion.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Actual Q Recursion Combiner

This module proves Tao's full-Hold recursion `(7.35)` for a supplied actual
`Q` already identified as the pointwise finite limit of the terminal-one
finite approximants.  It does not construct that limit or instantiate the
source cutoff `Q`.
-/

open scoped BigOperators Topology

namespace Collatz.L715
namespace Tao

theorem taoSection7ActualQ_fullHoldQRecursion_of_finiteLimit
    {epsilon : ℝ} (hepsilon : 0 ≤ epsilon)
    {W : TaoSection7RenewalPoint → Prop}
    {Q : TaoSection7RenewalPoint → ℝ}
    (hQ : TaoSection7ActualQFiniteLimitStatement epsilon W Q)
    (p : TaoSection7RenewalPoint) :
    Q p = taoSection7FullHoldQRecursionRHS epsilon W Q p := by
  let A : ℕ → TaoSection7RenewalPoint → ℝ :=
    fun K q => taoSection7QFiniteTerminalOneApprox K epsilon W q
  have hshift :
      Filter.Tendsto (fun K : ℕ => A (K + 1) p)
        Filter.atTop (𝓝 (Q p)) := by
    exact (hQ p).comp (Filter.tendsto_add_atTop_nat 1)
  have hleft :
      Filter.Tendsto
        (fun K : ℕ =>
          taoSection7QWhiteFactor epsilon W p *
            taoSection7HoldExpectationFull (fun h => A K (p + h)))
        Filter.atTop (𝓝 (Q p)) := by
    refine hshift.congr' ?_
    exact Filter.Eventually.of_forall fun K => by
      dsimp [A]
      exact taoSection7QFiniteTerminalOneApprox_succ hepsilon K W p
  have hexp :
      Filter.Tendsto
        (fun K : ℕ =>
          taoSection7HoldExpectationFull (fun h => A K (p + h)))
        Filter.atTop
        (𝓝 (taoSection7HoldExpectationFull (fun h => Q (p + h)))) := by
    refine taoSection7HoldExpectationFull_tendsto_of_bounded01 ?_ ?_ ?_
    · intro h
      exact hQ (p + h)
    · intro K h
      exact taoSection7QFiniteTerminalOneApprox_nonneg K epsilon W (p + h)
    · intro K h
      exact taoSection7QFiniteTerminalOneApprox_le_one (K := K) hepsilon W (p + h)
  have hright :
      Filter.Tendsto
        (fun K : ℕ =>
          taoSection7QWhiteFactor epsilon W p *
            taoSection7HoldExpectationFull (fun h => A K (p + h)))
        Filter.atTop
        (𝓝 (taoSection7FullHoldQRecursionRHS epsilon W Q p)) := by
    unfold taoSection7FullHoldQRecursionRHS
    exact tendsto_const_nhds.mul hexp
  exact tendsto_nhds_unique hleft hright

end Tao
end Collatz.L715
