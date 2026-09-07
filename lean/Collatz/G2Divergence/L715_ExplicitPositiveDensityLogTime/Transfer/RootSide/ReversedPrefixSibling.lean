import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.MapAlias
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.BranchEquations
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.WeightedExpectation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.BoundedDisintegration
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.EndpointPrefixFactorization
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.FullReverseKernel
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.PathTelescoping
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.ProjectionEnergyBound
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedFiberCovariance
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Definitions
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.OscillationAlgebra
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SChiActualQ
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.FullL1
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedSubmassComplement
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedSubmassPartition
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2CenteredMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListProjectivity
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListReverse
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2TerminalMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Endpoint.PascalGaussian
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Outer.Outer736HoldExpectation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Pointwise737
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.AffineSourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.EndpointRatio
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.FiveStepCompression
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.AdjacentOneStep
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.AmbientOffsetAppend
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.AmbientTailDecay
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.EventAggregation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.FiniteFourierCollision
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.FixedAmbientSlice
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.GatePartition
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.GatedSourceConvolution
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Geom2IntervalConcentration
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HeadEntropyScalar
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HighRegimeMixing
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.InversePowerTail
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.ModulusProjection
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.UniformLift
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineEnvelope
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineOdd
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineResidue
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineReverse
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineTrajectory
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.FirstPassageInterval
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.OddSource
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ParityBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationPacking
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationTV
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ValuationDistribution
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.StandardMap
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Counting.NaturalCount
import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Algebra.Order.Round
import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Monotone
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.SumIntegralComparisons
import Mathlib.Combinatorics.Enumerative.Composition
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Pairwise
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Int.CardIntervalMod
import Mathlib.Data.Int.Interval
import Mathlib.Data.Int.NatAbs
import Mathlib.Data.List.GetD
import Mathlib.Data.List.OfFn
import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Nat.Lattice
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.PowersetCard
import Mathlib.Data.Sym.Card
import Mathlib.Data.ZMod.Basic
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Order.Filter.AtTopBot.Archimedean
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Probability.Moments.SubGaussian
import Mathlib.Probability.ProbabilityMassFunction.Constructions
import Mathlib.Probability.ProbabilityMassFunction.Integrals
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# L715 support: Transfer.RootSide.ReversedPrefixSibling

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ReversedPrefixPredictableSibling.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Sibling form of the reversed-prefix predictable drift

The one-step localization theorem identifies the next reversed endpoint law
with an embedded copy of `syracPMF 1`.  This file evaluates that three-point
law exactly.  It keeps the prefix-dependent ambient embedding visible and
rewrites the predictable drift as the `1/3`--`2/3` average of two child
increments.

The next theorem layer will compare this biased two-child average with the
uniform three-child projection average.  No absolute value or mixing estimate
is introduced here.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section


/-- The prefix-dependent ambient child indexed by a level-one residue. -/
noncomputable def ndReversedPrefixAmbientChild
    (q : ℕ) (pre : List ℕ+) (z : ZMod (3 ^ 1)) :
    ZMod (3 ^ (1 + q)) :=
  Tao.taoSection7OffsetPrefix (1 + q) q pre +
    Tao.taoSection6AmbientTailEmbed q 1 (Tao.taoTupleWeight pre) z

/-- The fixed-ambient prefix projects to the ordinary conductor-`q` offset. -/
theorem ndReversedPrefixAmbientHead_projection
    (q : ℕ) (pre : List ℕ+) :
    Tao.taoZModThreeProjection (show q ≤ 1 + q by omega)
        (Tao.taoSection7OffsetPrefix (1 + q) q pre) =
      Tao.taoSection7OffsetZMod q pre := by
  rw [Tao.taoSection7OffsetZMod_eq_offsetPrefix]
  unfold Tao.taoSection7OffsetPrefix
  rw [map_sum]
  apply Finset.sum_congr rfl
  intro i _hi
  unfold Tao.taoSection7OffsetSummand
  rw [map_mul, Tao.taoZModThreeProjection_three_pow,
    Tao.taoZModThreeProjection_inv_two_pow]

/-- A one-trit ambient tail is killed by projection back to the prefix
conductor. -/
theorem ndAmbientTailEmbed_one_projection_eq_zero
    (q l : ℕ) (z : ZMod (3 ^ 1)) :
    Tao.taoZModThreeProjection (show q ≤ 1 + q by omega)
        (Tao.taoSection6AmbientTailEmbed q 1 l z) = 0 := by
  unfold Tao.taoSection6AmbientTailEmbed
  rw [map_mul, map_mul, Tao.taoZModThreeProjection_three_pow]
  have hpow : (3 : ZMod (3 ^ q)) ^ q = 0 := by
    simpa only [Nat.cast_pow, Nat.cast_ofNat] using
      (ZMod.natCast_pow_eq_zero_of_le 3 (Nat.le_refl q))
  rw [hpow]
  simp

/-- Every indexed ambient child lies over the prefix endpoint residue. -/
theorem ndReversedPrefixAmbientChild_projection
    (q : ℕ) (pre : List ℕ+) (z : ZMod (3 ^ 1)) :
    Tao.taoZModThreeProjection (show q ≤ 1 + q by omega)
        (ndReversedPrefixAmbientChild q pre z) =
      Tao.taoSection7OffsetZMod q pre := by
  unfold ndReversedPrefixAmbientChild
  rw [map_add, ndReversedPrefixAmbientHead_projection,
    ndAmbientTailEmbed_one_projection_eq_zero, add_zero]

/-- Multiplication by the normalized one-trit ambient tail embedding is
injective.  This is the finite arithmetic fact that the three child labels
really enumerate three different ambient residues. -/
theorem ndAmbientTailEmbed_one_injective (q l : ℕ) :
    Function.Injective (Tao.taoSection6AmbientTailEmbed q 1 l) := by
  intro z w hzw
  let u : (ZMod (3 ^ (1 + q)))ˣ := Tao.taoCor63TwoPowUnit (1 + q) l
  have hscaled :
      (3 : ZMod (3 ^ (1 + q))) ^ q *
          (z.val : ZMod (3 ^ (1 + q))) =
        (3 : ZMod (3 ^ (1 + q))) ^ q *
          (w.val : ZMod (3 ^ (1 + q))) := by
    change
      (3 : ZMod (3 ^ (1 + q))) ^ q *
          ((u⁻¹ : (ZMod (3 ^ (1 + q)))ˣ) : ZMod (3 ^ (1 + q))) *
            (z.val : ZMod (3 ^ (1 + q))) =
        (3 : ZMod (3 ^ (1 + q))) ^ q *
          ((u⁻¹ : (ZMod (3 ^ (1 + q)))ˣ) : ZMod (3 ^ (1 + q))) *
            (w.val : ZMod (3 ^ (1 + q))) at hzw
    have hunit :
        (u : ZMod (3 ^ (1 + q))) *
          ((u⁻¹ : (ZMod (3 ^ (1 + q)))ˣ) : ZMod (3 ^ (1 + q))) = 1 := by
      simp
    calc
      (3 : ZMod (3 ^ (1 + q))) ^ q *
          (z.val : ZMod (3 ^ (1 + q))) =
          1 * ((3 : ZMod (3 ^ (1 + q))) ^ q *
            (z.val : ZMod (3 ^ (1 + q)))) := by ring
      _ = ((u : ZMod (3 ^ (1 + q))) *
            ((u⁻¹ : (ZMod (3 ^ (1 + q)))ˣ) : ZMod (3 ^ (1 + q)))) *
          ((3 : ZMod (3 ^ (1 + q))) ^ q *
            (z.val : ZMod (3 ^ (1 + q)))) := by rw [hunit]
      _ = (u : ZMod (3 ^ (1 + q))) *
          ((3 : ZMod (3 ^ (1 + q))) ^ q *
            ((u⁻¹ : (ZMod (3 ^ (1 + q)))ˣ) : ZMod (3 ^ (1 + q))) *
              (z.val : ZMod (3 ^ (1 + q)))) := by ring
      _ = (u : ZMod (3 ^ (1 + q))) *
          ((3 : ZMod (3 ^ (1 + q))) ^ q *
            ((u⁻¹ : (ZMod (3 ^ (1 + q)))ˣ) : ZMod (3 ^ (1 + q))) *
              (w.val : ZMod (3 ^ (1 + q)))) := by rw [hzw]
      _ = ((u : ZMod (3 ^ (1 + q))) *
            ((u⁻¹ : (ZMod (3 ^ (1 + q)))ˣ) : ZMod (3 ^ (1 + q)))) *
          ((3 : ZMod (3 ^ (1 + q))) ^ q *
            (w.val : ZMod (3 ^ (1 + q)))) := by ring
      _ = (3 : ZMod (3 ^ (1 + q))) ^ q *
          (w.val : ZMod (3 ^ (1 + q))) := by rw [hunit]; ring
  have hmod :
      3 ^ q * z.val ≡ 3 ^ q * w.val [MOD 3 ^ (1 + q)] := by
    rw [← ZMod.natCast_eq_natCast_iff]
    simpa only [Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] using hscaled
  have hpow : 3 ^ (1 + q) = 3 ^ q * 3 := by
    rw [Nat.add_comm]
    exact pow_succ 3 q
  have hmod' :
      3 ^ q * z.val ≡ 3 ^ q * w.val [MOD 3 ^ q * 3] := by
    rw [← hpow]
    exact hmod
  have hval : z.val ≡ w.val [MOD 3] :=
    Nat.ModEq.mul_left_cancel' (pow_ne_zero q (by decide : 3 ≠ 0)) hmod'
  have hcast : (z.val : ZMod (3 ^ 1)) = (w.val : ZMod (3 ^ 1)) := by
    rw [ZMod.natCast_eq_natCast_iff]
    simpa using hval
  calc
    z = (z.val : ZMod (3 ^ 1)) := (ZMod.natCast_zmod_val z).symm
    _ = (w.val : ZMod (3 ^ 1)) := hcast
    _ = w := ZMod.natCast_zmod_val w

/-- The three ambient children are pairwise distinct. -/
theorem ndReversedPrefixAmbientChild_injective
    (q : ℕ) (pre : List ℕ+) :
    Function.Injective (ndReversedPrefixAmbientChild q pre) := by
  intro z w hzw
  unfold ndReversedPrefixAmbientChild at hzw
  have htail :
      Tao.taoSection6AmbientTailEmbed q 1 (Tao.taoTupleWeight pre) z =
        Tao.taoSection6AmbientTailEmbed q 1 (Tao.taoTupleWeight pre) w := by
    exact add_left_cancel hzw
  exact ndAmbientTailEmbed_one_injective q (Tao.taoTupleWeight pre) htail


end

end PositiveDensity
end ND
end Collatz.L715
