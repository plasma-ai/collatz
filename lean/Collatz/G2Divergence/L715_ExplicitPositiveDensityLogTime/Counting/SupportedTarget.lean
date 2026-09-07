import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.MapAlias
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.PathTelescoping
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.ReverseGenerator
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Counting.Target
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SChiActualQ
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.FullL1
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedSubmassPartition
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.FiveStepCompression
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineEnvelope
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineOdd
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineResidue
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineTrajectory
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.OddSource
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationPacking
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ValuationDistribution
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Counting.NaturalCount
import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Algebra.Order.Round
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.SumIntegralComparisons
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Pairwise
import Mathlib.Data.Int.CardIntervalMod
import Mathlib.Data.Int.Interval
import Mathlib.Data.Nat.Lattice
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Real.Basic
import Mathlib.Data.Sym.Card
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Probability.ProbabilityMassFunction.Constructions
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# L715 support: Counting.SupportedTarget

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/A5SupportedTargetCounting.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Target-facing count from a retained supported A5 band

The supported terminal-localization carrier already consists of odd sources
in one fixed-ratio physical band and carries a bounded Syracuse hit.  This
module keeps that exact carrier and converts its cardinality into the
Syracuse-form count sufficient for the public positive-density target.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-- A finite set below `X` and contained in `A` contributes its full
cardinality to the natural count of `A` below `X`. -/
theorem finset_card_le_natCount_of_subset_range
    {S : Finset ℕ} {A : Set ℕ} {X : ℕ}
    (hX : S ⊆ Finset.range X) (hA : ↑S ⊆ A) :
    S.card ≤ Terras.natCount A X := by
  classical
  rw [Terras.natCount_eq_count, Nat.count_eq_card_filter_range]
  apply Finset.card_le_card
  intro N hN
  exact Finset.mem_filter.mpr ⟨hX hN, hA hN⟩


end

end PositiveDensity
end ND
end Collatz.L715
