import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.BranchEquations
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.EndpointPrefixFactorization
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.FullReverseKernel
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedSubmassComplement
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2CenteredMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListReverse
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2TerminalMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.EndpointRatio
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.FiveStepCompression
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineOdd
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineTrajectory
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.FirstPassageInterval
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ParityBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationPacking
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.StandardMap
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Counting.NaturalCount
import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.SumIntegralComparisons
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.List.OfFn
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Real.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# L715 support: Basic.Probability.GatedFiberCovariance

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/GatedFiberCovariance.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Covariance decomposition for a gated PMF fiber

Let `p` be a probability law, `G` an event on its source, and `f` a map to a
finite target.  The unnormalized mass of `G` in the fiber above `y` is Tao's
`taoGatedSubmass p G f y`.  Dividing by the complete mapped mass defines a
totalized conditional event frequency.

This file proves that the complete gated mass against any target coefficient
is exactly

```text
mean coefficient * source event probability
  + covariance(coefficient, conditional event frequency).
```

Empty target fibers cause no exceptional case: both the complete and gated
fiber masses vanish there.  The result is generic finite probability algebra;
no independence or quantitative covariance estimate is asserted.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section


/-- The accepted gated fibers sum to the original source-event probability. -/
theorem sum_taoGatedSubmass_eq_sourceEventProbability
    {alpha beta : Type*} [Fintype beta]
    (p : PMF alpha) (G : alpha → Prop) (f : alpha → beta) :
    (∑ y, Tao.taoGatedSubmass p G f y) =
      (p.toOuterMeasure {a | G a}).toReal := by
  have huniv : p.toOuterMeasure Set.univ = 1 :=
    (p.toOuterMeasure_apply_eq_one_iff Set.univ).2 (Set.subset_univ _)
  have hfinite (S : Set alpha) : p.toOuterMeasure S ≠ ⊤ := by
    apply ne_top_of_le_ne_top ENNReal.one_ne_top
    calc
      p.toOuterMeasure S ≤ p.toOuterMeasure Set.univ :=
        p.toOuterMeasure.mono (Set.subset_univ S)
      _ = 1 := huniv
  have hpartitionEnn :
      p.toOuterMeasure {a | G a} +
          p.toOuterMeasure {a | ¬ G a} = 1 := by
    rw [p.toOuterMeasure_apply, p.toOuterMeasure_apply]
    calc
      (∑' a, {a | G a}.indicator p a) +
          ∑' a, {a | ¬ G a}.indicator p a =
          ∑' a, ({a | G a}.indicator p a +
            {a | ¬ G a}.indicator p a) := ENNReal.tsum_add.symm
      _ = ∑' a, p a := by
        apply tsum_congr
        intro a
        by_cases ha : G a <;> simp [ha]
      _ = 1 := p.tsum_coe
  have hpartitionReal := congrArg ENNReal.toReal hpartitionEnn
  rw [ENNReal.toReal_add (hfinite {a | G a})
      (hfinite {a | ¬ G a}), ENNReal.toReal_one] at hpartitionReal
  have htotal := Tao.taoGatedSubmass_sum_add_rejected_eq_one p G f
  rw [Tao.taoGatedRejectedMass_eq_toOuterMeasure] at htotal
  linarith


end

end PositiveDensity
end ND
end Collatz.L715
