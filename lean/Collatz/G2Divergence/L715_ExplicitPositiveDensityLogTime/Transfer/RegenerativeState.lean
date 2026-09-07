import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Selection.Crossing.BalancedCrossingAffineDensity
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Selection.Crossing.FirstCrossingOvershootRate
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Selection.Crossing.OutwardBaseGrowth

/-!
# L715 support: Transfer.RegenerativeState

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricRegenerativeState.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# An all-depth shifted symmetric regenerative state

This file iterates one *central shifted symmetric* bounded-overshoot packet
on a finite labelled carrier.  The next label is the complete physical
incidence, so the parent label, shift, least chronological hit, and valuation
word remain present at every generation.  The next outer weight is literally
the parent weight times the selected Common-Z atom.

The point of using the central member of the shifted family is that its
reference success probability is exponentially near one, while the decoded
physical source has root-derived dyadic base at least two larger than its
parent.  Hence the checked one-step estimate can be applied at every depth
with a linearly increasing base floor.  The selected-minus-reference
covariance remains a separate signed term in every recurrence.

This is a rate-bearing history invariant, not yet a public-count theorem:
no cross-generation source-fibre capacity or lower bound for the signed
covariance is asserted here.  In particular, the decoded source may lie an
unbounded multiplicative distance above its parent root.  A later density
consumer must therefore use an absolute first-paid/interpolation mechanism;
this recurrence alone does not provide bounded gaps between public cutoffs.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section

universe u

/-- A finite history carrier on which the central shifted symmetric packet
can be regenerated.  The base is required to be the literal root-derived
base, rather than a free scheduling label. -/
structure NDGeom2ShiftedWideSymmetricRegenerativeState where
  Label : Type u
  [labelFintype : Fintype Label]
  root : Label → ℕ
  base : Label → ℕ
  outerWeight : Label → ℝ
  weight_nonneg : ∀ i, 0 ≤ outerWeight i
  root_odd : ∀ i, Odd (root i)
  base_eq : ∀ i, base i = ndA5QOneRootDyadicBase (root i)
  base_twoHundred : ∀ i, 200 ≤ base i


/-- Root-derived bases put every root above the `16^base` room threshold. -/
theorem NDGeom2ShiftedWideSymmetricRegenerativeState.rootLower
    (S : NDGeom2ShiftedWideSymmetricRegenerativeState)
    (i : S.Label) :
    16 ^ S.base i ≤ S.root i := by
  rw [S.base_eq i]
  exact (rootDyadicBase_bounds (Odd.pos (S.root_odd i))).1


/-- Literal outer denominator of the current fully labelled generation. -/
noncomputable def NDGeom2ShiftedWideSymmetricRegenerativeState.denominator
    (S : NDGeom2ShiftedWideSymmetricRegenerativeState) : ℝ := by
  letI := S.labelFintype
  exact ndGeom2PredictableOuterDenominator
    (Finset.univ : Finset S.Label) S.outerWeight


end

end PositiveDensity
end ND
end Collatz.L715
