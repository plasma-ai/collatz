/-
The qualitative GT(6) census, `GT6Census`, via a direct synchronized-image
census.  This consumes only `O3dFundamental` (Core + Mathlib) and the
probability-free binomial tail core `CensusCore`, both as plain-namespace local
modules.
-/
import Collatz.SpinePotential.L683_GarciaTalFloor.O3dFundamental
import Collatz.SpinePotential.L683_GarciaTalFloor.CensusCore
import Collatz.SpinePotential.L683_GarciaTalFloor.QualitativeTarget

namespace Collatz

open Finset Real

/-- Cast form of the high-parity-start tail bound. -/
theorem o3d_highParityStarts_cast_le (N : ℕ) :
    ((o3dHighParityStarts N).card : ℝ) ≤
      (2 : ℝ) ^ N * Real.exp (-(N : ℝ) / 200) := by
  have hnat := o3d_card_highParityStarts_le N
  have hcast : ((o3dHighParityStarts N).card : ℝ) ≤
      ((∑ q ∈ Finset.range (N + 1) with 11 * N ≤ 20 * q,
        N.choose q : ℕ) : ℝ) := by
    exact_mod_cast hnat
  calc
    ((o3dHighParityStarts N).card : ℝ)
        ≤ ((∑ q ∈ Finset.range (N + 1) with 11 * N ≤ 20 * q,
          N.choose q : ℕ) : ℝ) := hcast
    _ = ∑ q ∈ Finset.range (N + 1) with 11 * N ≤ 20 * q,
          (N.choose q : ℝ) := by simp
    _ ≤ (2 : ℝ) ^ N * Real.exp (-(N : ℝ) / 200) :=
      binomial_upper_tail_le N

/-- The tail exponential is a genuine geometric power. -/
theorem o3d_exp_tail_eq_pow (N : ℕ) :
    Real.exp (-(N : ℝ) / 200) =
      (Real.exp (-(1 : ℝ) / 200)) ^ N := by
  rw [← Real.exp_nat_mul]
  congr 1
  ring

/-- First cast bound for the low-count image boxes. -/
theorem o3d_imageCount_le_pow (N : ℕ) :
    o3dImageCount N ≤ 2 ^ (18 * (N / 20) + 18) := by
  unfold o3dImageCount
  have heq : 2 ^ (18 * (N / 20) + 18) =
      2 * 2 ^ (18 * (N / 20) + 17) := by
    rw [show 18 * (N / 20) + 18 =
        (18 * (N / 20) + 17) + 1 by omega, pow_succ]
    ring
  rw [heq]
  have hp : 1 ≤ (2 : ℕ) ^ (18 * (N / 20) + 17) :=
    Nat.one_le_pow (18 * (N / 20) + 17) 2 (by norm_num)
  omega

/-- The low-count image boxes are also an exponentially decaying fraction of
`2^N`; the block-of-20 certificate is the exact rational inequality
`2^18 ≤ (19/10)^20`. -/
theorem o3d_imageCount_cast_le (N : ℕ) :
    (o3dImageCount N : ℝ) ≤
      (2 : ℝ) ^ 18 * ((2 : ℝ) ^ N * ((19 : ℝ) / 20) ^ N) := by
  let m := N / 20
  have hmN : 20 * m ≤ N := by
    dsimp [m]
    simpa [Nat.mul_comm] using Nat.div_mul_le_self N 20
  have hbase : (2 : ℝ) ^ 18 ≤ ((19 : ℝ) / 10) ^ 20 := by norm_num
  have hblock : ((2 : ℝ) ^ 18) ^ m ≤ (((19 : ℝ) / 10) ^ 20) ^ m :=
    pow_le_pow_left₀ (by positivity) hbase m
  have hmono : ((19 : ℝ) / 10) ^ (20 * m) ≤
      ((19 : ℝ) / 10) ^ N :=
    pow_le_pow_right₀ (by norm_num) hmN
  have hcast : (o3dImageCount N : ℝ) ≤
      (2 : ℝ) ^ (18 * (N / 20) + 18) := by
    exact_mod_cast o3d_imageCount_le_pow N
  calc
    (o3dImageCount N : ℝ)
        ≤ (2 : ℝ) ^ (18 * (N / 20) + 18) := hcast
    _ = (2 : ℝ) ^ 18 * ((2 : ℝ) ^ 18) ^ m := by
          dsimp [m]
          rw [show 18 * (N / 20) + 18 = 18 + 18 * (N / 20) by omega,
            pow_add, pow_mul]
    _ ≤ (2 : ℝ) ^ 18 * (((19 : ℝ) / 10) ^ 20) ^ m := by
          gcongr
    _ = (2 : ℝ) ^ 18 * ((19 : ℝ) / 10) ^ (20 * m) := by
          rw [pow_mul]
    _ ≤ (2 : ℝ) ^ 18 * ((19 : ℝ) / 10) ^ N := by
          gcongr
    _ = (2 : ℝ) ^ 18 * ((2 : ℝ) ^ N * ((19 : ℝ) / 20) ^ N) := by
          rw [← mul_pow]
          ring

/-! ## Absorb both exponentially small terms and the linear window factor -/

noncomputable def o3dTailRoot : ℝ :=
  Real.exp (-(1 : ℝ) / 400)

noncomputable def o3dImageRoot : ℝ :=
  Real.sqrt ((19 : ℝ) / 20)

noncomputable def o3dCensusRatio : ℝ :=
  max o3dTailRoot o3dImageRoot

noncomputable def o3dLinBound (t : ℝ) : ℝ :=
  ∑' i : ℕ, ((i : ℝ) + 1) * t ^ i

noncomputable def o3dCensusConstant : ℝ :=
  2 * o3dLinBound o3dTailRoot +
    2 * (2 : ℝ) ^ 18 * o3dLinBound o3dImageRoot

theorem o3d_tailRoot_nonneg : 0 ≤ o3dTailRoot := by
  exact le_of_lt (Real.exp_pos _)

theorem o3d_tailRoot_lt_one : o3dTailRoot < 1 := by
  unfold o3dTailRoot
  exact Real.exp_lt_one_iff.mpr (by norm_num)

theorem o3d_tailRoot_sq :
    o3dTailRoot ^ 2 = Real.exp (-(1 : ℝ) / 200) := by
  unfold o3dTailRoot
  rw [pow_two, ← Real.exp_add]
  congr 1
  ring

theorem o3d_imageRoot_nonneg : 0 ≤ o3dImageRoot :=
  Real.sqrt_nonneg _

theorem o3d_imageRoot_lt_one : o3dImageRoot < 1 := by
  have hsquare :
      o3dImageRoot ^ 2 = (19 : ℝ) / 20 := by
    exact Real.sq_sqrt (by norm_num)
  have hnonneg := o3d_imageRoot_nonneg
  nlinarith

theorem o3d_imageRoot_sq :
    o3dImageRoot ^ 2 = (19 : ℝ) / 20 :=
  Real.sq_sqrt (by norm_num)

theorem o3d_censusRatio_nonneg : 0 ≤ o3dCensusRatio := by
  unfold o3dCensusRatio
  exact le_trans o3d_tailRoot_nonneg (le_max_left _ _)

theorem o3d_censusRatio_lt_one : o3dCensusRatio < 1 := by
  unfold o3dCensusRatio
  exact max_lt o3d_tailRoot_lt_one o3d_imageRoot_lt_one

theorem o3d_linBound_nonneg {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1) :
    0 ≤ o3dLinBound t := by
  have h := linGeom_le_tsum ht0 ht1 0
  have h' : (1 : ℝ) ≤ ∑' i : ℕ, ((i : ℝ) + 1) * t ^ i := by
    simpa using h
  unfold o3dLinBound
  exact le_trans (by norm_num) h'

theorem o3d_censusConstant_nonneg : 0 ≤ o3dCensusConstant := by
  unfold o3dCensusConstant
  have hA := o3d_linBound_nonneg o3d_tailRoot_nonneg o3d_tailRoot_lt_one
  have hB := o3d_linBound_nonneg o3d_imageRoot_nonneg o3d_imageRoot_lt_one
  positivity

/-- High-parity starts in the square-root geometric form used to absorb the
linear factor. -/
theorem o3d_highParityStarts_root_le (N : ℕ) :
    ((o3dHighParityStarts N).card : ℝ) ≤
      (2 : ℝ) ^ N * (o3dTailRoot ^ N * o3dTailRoot ^ N) := by
  calc
    ((o3dHighParityStarts N).card : ℝ)
        ≤ (2 : ℝ) ^ N * Real.exp (-(N : ℝ) / 200) :=
      o3d_highParityStarts_cast_le N
    _ = (2 : ℝ) ^ N * (o3dTailRoot ^ N * o3dTailRoot ^ N) := by
      rw [o3d_exp_tail_eq_pow, ← o3d_tailRoot_sq, pow_two, mul_pow]

/-- Low-parity image boxes in the analogous square-root form. -/
theorem o3d_imageCount_root_le (N : ℕ) :
    (o3dImageCount N : ℝ) ≤
      (2 : ℝ) ^ 18 *
        ((2 : ℝ) ^ N * (o3dImageRoot ^ N * o3dImageRoot ^ N)) := by
  calc
    (o3dImageCount N : ℝ)
        ≤ (2 : ℝ) ^ 18 *
          ((2 : ℝ) ^ N * ((19 : ℝ) / 20) ^ N) :=
      o3d_imageCount_cast_le N
    _ = (2 : ℝ) ^ 18 *
        ((2 : ℝ) ^ N * (o3dImageRoot ^ N * o3dImageRoot ^ N)) := by
      rw [← o3d_imageRoot_sq, pow_two, mul_pow]

/-- Generic absorption step:
`(N+1)t^(2N)` is a constant times `R^N` whenever `t ≤ R < 1`. -/
theorem o3d_absorb_linear_square
    {t K : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1)
    (htR : t ≤ o3dCensusRatio) (hK : 0 ≤ K) (N : ℕ) :
    2 * ((N : ℝ) + 1) *
        (K * ((2 : ℝ) ^ N * (t ^ N * t ^ N)))
      ≤ (2 * K * o3dLinBound t) *
        ((2 : ℝ) ^ N * o3dCensusRatio ^ N) := by
  have hlin :
      ((N : ℝ) + 1) * t ^ N ≤ o3dLinBound t := by
    simpa [o3dLinBound] using linGeom_le_tsum ht0 ht1 N
  have hpow : t ^ N ≤ o3dCensusRatio ^ N :=
    pow_le_pow_left₀ ht0 htR N
  have hA0 := o3d_linBound_nonneg ht0 ht1
  have htN0 : 0 ≤ t ^ N := pow_nonneg ht0 N
  have hprod :
      (((N : ℝ) + 1) * t ^ N) * t ^ N
        ≤ o3dLinBound t * o3dCensusRatio ^ N :=
    mul_le_mul hlin hpow htN0 hA0
  have hfactor :
      0 ≤ 2 * K * (2 : ℝ) ^ N := by positivity
  calc
    2 * ((N : ℝ) + 1) *
        (K * ((2 : ℝ) ^ N * (t ^ N * t ^ N)))
        = (2 * K * (2 : ℝ) ^ N) *
          ((((N : ℝ) + 1) * t ^ N) * t ^ N) := by ring
    _ ≤ (2 * K * (2 : ℝ) ^ N) *
          (o3dLinBound t * o3dCensusRatio ^ N) :=
      mul_le_mul_of_nonneg_left hprod hfactor
    _ = (2 * K * o3dLinBound t) *
          ((2 : ℝ) ^ N * o3dCensusRatio ^ N) := by ring

/-- The complete combinatorial threshold is at most one qualitative
`C(2r)^N` majorant. -/
theorem o3d_collisionThreshold_scaled_le (N : ℕ) :
    2 * ((N : ℝ) + 1) * (o3dCollisionThreshold N : ℝ)
      ≤ o3dCensusConstant *
        ((2 : ℝ) ^ N * o3dCensusRatio ^ N) := by
  have huR : o3dTailRoot ≤ o3dCensusRatio := by
    unfold o3dCensusRatio
    exact le_max_left _ _
  have hvR : o3dImageRoot ≤ o3dCensusRatio := by
    unfold o3dCensusRatio
    exact le_max_right _ _
  have hscale : 0 ≤ 2 * ((N : ℝ) + 1) := by positivity
  have htail0 :
      2 * ((N : ℝ) + 1) * ((o3dHighParityStarts N).card : ℝ)
        ≤ 2 * ((N : ℝ) + 1) *
          ((2 : ℝ) ^ N *
            (o3dTailRoot ^ N * o3dTailRoot ^ N)) :=
    mul_le_mul_of_nonneg_left (o3d_highParityStarts_root_le N) hscale
  have htailAbsorb :=
    o3d_absorb_linear_square o3d_tailRoot_nonneg
      o3d_tailRoot_lt_one huR (by norm_num : (0 : ℝ) ≤ 1) N
  have htail :
      2 * ((N : ℝ) + 1) * ((o3dHighParityStarts N).card : ℝ)
        ≤ (2 * o3dLinBound o3dTailRoot) *
          ((2 : ℝ) ^ N * o3dCensusRatio ^ N) := by
    exact htail0.trans (by simpa using htailAbsorb)
  have himage0 :
      2 * ((N : ℝ) + 1) * (o3dImageCount N : ℝ)
        ≤ 2 * ((N : ℝ) + 1) *
          ((2 : ℝ) ^ 18 *
            ((2 : ℝ) ^ N *
              (o3dImageRoot ^ N * o3dImageRoot ^ N))) :=
    mul_le_mul_of_nonneg_left (o3d_imageCount_root_le N) hscale
  have himageAbsorb :=
    o3d_absorb_linear_square o3d_imageRoot_nonneg
      o3d_imageRoot_lt_one hvR
      (by positivity : 0 ≤ (2 : ℝ) ^ 18) N
  have himage :
      2 * ((N : ℝ) + 1) * (o3dImageCount N : ℝ)
        ≤ (2 * (2 : ℝ) ^ 18 * o3dLinBound o3dImageRoot) *
          ((2 : ℝ) ^ N * o3dCensusRatio ^ N) := by
    exact himage0.trans (by simpa using himageAbsorb)
  have hsplit :
      (o3dCollisionThreshold N : ℝ) =
        ((o3dHighParityStarts N).card : ℝ) +
          (o3dImageCount N : ℝ) := by
    simp [o3dCollisionThreshold]
  calc
    2 * ((N : ℝ) + 1) * (o3dCollisionThreshold N : ℝ)
        = 2 * ((N : ℝ) + 1) *
            ((o3dHighParityStarts N).card : ℝ) +
          2 * ((N : ℝ) + 1) * (o3dImageCount N : ℝ) := by
            rw [hsplit]
            ring
    _ ≤ (2 * o3dLinBound o3dTailRoot) *
          ((2 : ℝ) ^ N * o3dCensusRatio ^ N) +
        (2 * (2 : ℝ) ^ 18 * o3dLinBound o3dImageRoot) *
          ((2 : ℝ) ^ N * o3dCensusRatio ^ N) :=
      add_le_add htail himage
    _ = o3dCensusConstant *
          ((2 : ℝ) ^ N * o3dCensusRatio ^ N) := by
      unfold o3dCensusConstant
      ring

/-- **The fixed qualitative target.**  The witness threshold is actually
`J=0`; all constants are existential, as `GT6Census` requires. -/
theorem o3d_gt6Census : GT6Census := by
  refine ⟨o3dCensusConstant, o3dCensusRatio, 0,
    o3d_censusConstant_nonneg, o3d_censusRatio_nonneg,
    o3d_censusRatio_lt_one, ?_⟩
  intro S hfree j _ F hFS hF
  have hraw :
      S.Pairwise (fun x y =>
        ¬ ∃ r : ℕ, collatzT^[r] x = collatzT^[r] y) := by
    simpa [SynchronouslyCollides] using hfree
  have hnat := o3d_dyadic_card_le S hraw j F hFS hF
  have hcast0 :
      (F.card : ℝ) ≤
        ((2 * ((j + 1) * o3dCollisionThreshold j) : ℕ) : ℝ) :=
    Nat.cast_le.mpr hnat
  have hcast :
      (F.card : ℝ) ≤
        2 * ((j : ℝ) + 1) * (o3dCollisionThreshold j : ℝ) := by
    calc
      (F.card : ℝ)
          ≤ ((2 * ((j + 1) * o3dCollisionThreshold j) : ℕ) : ℝ) :=
        hcast0
      _ = 2 * ((j : ℝ) + 1) * (o3dCollisionThreshold j : ℝ) := by
        push_cast
        ring
  exact hcast.trans (o3d_collisionThreshold_scaled_le j)

/-- Full composition through the qualitative reduction
`garciaTalFloor_of_gt6Census`. -/
theorem o3d_garciaTalFloor : GarciaTalFloor :=
  garciaTalFloor_of_gt6Census o3d_gt6Census

#print axioms o3d_highParityStarts_cast_le
#print axioms o3d_imageCount_cast_le
#print axioms o3d_collisionThreshold_scaled_le
#print axioms o3d_gt6Census
#print axioms o3d_garciaTalFloor

end Collatz
