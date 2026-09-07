import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.BranchEquations
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.BoundedDisintegration
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.EndpointPrefixFactorization
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.FullReverseKernel
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedFiberCovariance
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.FullL1
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2CenteredMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListProjectivity
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListReverse
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2TerminalMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.AffineSourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.EndpointRatio
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.FiveStepCompression
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.AmbientOffsetAppend
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.UniformLift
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
import Mathlib.Data.List.GetD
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
# L715 support: Transfer.CommonZ.KCapLongTailFiberCentering

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/CommonZKCapLongTailFiberCentering.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Uniform-fiber centering of the K/cap long-tail residual

The long iid suffix enters the terminal residue through the ambient tail
embedding.  This file proves that its uniform reference law parametrizes the
entire ternary projection fiber exactly.  Consequently the uniform average of
the fine payload-free coefficient is the coarse level-`d` coefficient.

The remaining long-tail residual is therefore a literal Syracuse-minus-Haar
pairing on one complete projection fiber.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section

/-- Translate one ambient embedded tail by a fixed fine-level base point. -/
noncomputable def ndCommonZAmbientTailFiberPoint
    (d q l : ℕ) (base : ZMod (3 ^ (q + d)))
    (z : ZMod (3 ^ q)) : ZMod (3 ^ (q + d)) :=
  base + Tao.taoSection6AmbientTailEmbed d q l z

/-- Every ambient embedded tail vanishes after projection to the head
conductor. -/
theorem ndCommonZAmbientTailEmbed_projection_eq_zero
    (d q l : ℕ) (z : ZMod (3 ^ q)) :
    Tao.taoZModThreeProjection (show d ≤ q + d by omega)
        (Tao.taoSection6AmbientTailEmbed d q l z) = 0 := by
  unfold Tao.taoSection6AmbientTailEmbed
  rw [map_mul, map_mul, Tao.taoZModThreeProjection_three_pow]
  have hpow : (3 : ZMod (3 ^ d)) ^ d = 0 := by
    simpa only [Nat.cast_pow, Nat.cast_ofNat] using
      (ZMod.natCast_pow_eq_zero_of_le 3 (Nat.le_refl d))
  rw [hpow]
  simp

/-- Ambient tail embedding is injective at every tail depth, including
depth zero. -/
theorem ndCommonZAmbientTailEmbed_injective (d q l : ℕ) :
    Function.Injective (Tao.taoSection6AmbientTailEmbed d q l) := by
  intro z w hzw
  let u : (ZMod (3 ^ (q + d)))ˣ := Tao.taoCor63TwoPowUnit (q + d) l
  have hscaled :
      (3 : ZMod (3 ^ (q + d))) ^ d *
          (z.val : ZMod (3 ^ (q + d))) =
        (3 : ZMod (3 ^ (q + d))) ^ d *
          (w.val : ZMod (3 ^ (q + d))) := by
    change
      (3 : ZMod (3 ^ (q + d))) ^ d *
          ((u⁻¹ : (ZMod (3 ^ (q + d)))ˣ) : ZMod (3 ^ (q + d))) *
            (z.val : ZMod (3 ^ (q + d))) =
        (3 : ZMod (3 ^ (q + d))) ^ d *
          ((u⁻¹ : (ZMod (3 ^ (q + d)))ˣ) : ZMod (3 ^ (q + d))) *
            (w.val : ZMod (3 ^ (q + d))) at hzw
    have hunit :
        (u : ZMod (3 ^ (q + d))) *
          ((u⁻¹ : (ZMod (3 ^ (q + d)))ˣ) : ZMod (3 ^ (q + d))) =
            1 := by simp
    calc
      (3 : ZMod (3 ^ (q + d))) ^ d *
          (z.val : ZMod (3 ^ (q + d))) =
          1 * ((3 : ZMod (3 ^ (q + d))) ^ d *
            (z.val : ZMod (3 ^ (q + d)))) := by ring
      _ = ((u : ZMod (3 ^ (q + d))) *
            ((u⁻¹ : (ZMod (3 ^ (q + d)))ˣ) : ZMod (3 ^ (q + d)))) *
          ((3 : ZMod (3 ^ (q + d))) ^ d *
            (z.val : ZMod (3 ^ (q + d)))) := by rw [hunit]
      _ = (u : ZMod (3 ^ (q + d))) *
          ((3 : ZMod (3 ^ (q + d))) ^ d *
            ((u⁻¹ : (ZMod (3 ^ (q + d)))ˣ) : ZMod (3 ^ (q + d))) *
              (z.val : ZMod (3 ^ (q + d)))) := by ring
      _ = (u : ZMod (3 ^ (q + d))) *
          ((3 : ZMod (3 ^ (q + d))) ^ d *
            ((u⁻¹ : (ZMod (3 ^ (q + d)))ˣ) : ZMod (3 ^ (q + d))) *
              (w.val : ZMod (3 ^ (q + d)))) := by rw [hzw]
      _ = ((u : ZMod (3 ^ (q + d))) *
            ((u⁻¹ : (ZMod (3 ^ (q + d)))ˣ) : ZMod (3 ^ (q + d)))) *
          ((3 : ZMod (3 ^ (q + d))) ^ d *
            (w.val : ZMod (3 ^ (q + d)))) := by ring
      _ = (3 : ZMod (3 ^ (q + d))) ^ d *
          (w.val : ZMod (3 ^ (q + d))) := by rw [hunit]; ring
  have hmod :
      3 ^ d * z.val ≡ 3 ^ d * w.val [MOD 3 ^ (q + d)] := by
    rw [← ZMod.natCast_eq_natCast_iff]
    simpa only [Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] using hscaled
  have hpow : 3 ^ (q + d) = 3 ^ d * 3 ^ q := by
    rw [pow_add, Nat.mul_comm]
  have hmod' :
      3 ^ d * z.val ≡ 3 ^ d * w.val [MOD 3 ^ d * 3 ^ q] := by
    rw [← hpow]
    exact hmod
  have hval : z.val ≡ w.val [MOD 3 ^ q] :=
    Nat.ModEq.mul_left_cancel' (pow_ne_zero d (by decide : 3 ≠ 0)) hmod'
  have hcast : (z.val : ZMod (3 ^ q)) = (w.val : ZMod (3 ^ q)) := by
    rw [ZMod.natCast_eq_natCast_iff]
    exact hval
  calc
    z = (z.val : ZMod (3 ^ q)) := (ZMod.natCast_zmod_val z).symm
    _ = (w.val : ZMod (3 ^ q)) := hcast
    _ = w := ZMod.natCast_zmod_val w

/-- Every translated ambient tail point lies over the projection of its base
point. -/
theorem ndCommonZAmbientTailFiberPoint_projection
    (d q l : ℕ) (base : ZMod (3 ^ (q + d))) (z : ZMod (3 ^ q)) :
    Tao.taoZModThreeProjection (show d ≤ q + d by omega)
        (ndCommonZAmbientTailFiberPoint d q l base z) =
      Tao.taoZModThreeProjection (show d ≤ q + d by omega) base := by
  unfold ndCommonZAmbientTailFiberPoint
  rw [map_add, ndCommonZAmbientTailEmbed_projection_eq_zero, add_zero]

/-- Translating the embedded ambient tail remains injective. -/
theorem ndCommonZAmbientTailFiberPoint_injective
    (d q l : ℕ) (base : ZMod (3 ^ (q + d))) :
    Function.Injective (ndCommonZAmbientTailFiberPoint d q l base) := by
  intro z w hzw
  unfold ndCommonZAmbientTailFiberPoint at hzw
  apply ndCommonZAmbientTailEmbed_injective d q l
  exact add_left_cancel hzw


/-- Projecting the fixed-ambient head prefix recovers its ordinary
level-`d` Syracuse offset. -/
theorem ndCommonZHeadPrefix_projection_eq_offset
    (d q : ℕ) (head : List ℕ+) :
    Tao.taoZModThreeProjection (show d ≤ q + d by omega)
        (Tao.taoSection7OffsetPrefix (q + d) d head) =
      Tao.taoSection7OffsetZMod d head := by
  rw [Tao.taoSection7OffsetZMod_eq_offsetPrefix]
  unfold Tao.taoSection7OffsetPrefix
  rw [map_sum]
  apply Finset.sum_congr rfl
  intro i _hi
  unfold Tao.taoSection7OffsetSummand
  rw [map_mul, Tao.taoZModThreeProjection_three_pow,
    Tao.taoZModThreeProjection_inv_two_pow]


end

end PositiveDensity
end ND
end Collatz.L715
