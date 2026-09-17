/-
GT(6) in its explicitly constanted dyadic form, from the collision census.

`CensusAssembly.lean` proves the weakest of the three GT(6) targets defined in
`QualitativeTarget.lean`, `GT6Census`.  This module proves the STRONGEST one,
`GT6Dyadic` -- the explicitly-constanted form with the fixed threshold 29 --
from the same collision census, and derives the other two from it through the
implications `QualitativeTarget.lean` proves between the targets.

Only two estimates are needed beyond `CensusAssembly.lean`:

* `exp(-1/200) <= 399/400`, so the binomial tail fits the majorant's
  `3*(399/400)^j` term;
* `2^18 <= (39/38)^j` for `j >= 486`, so the image-box count fits its
  `(39/40)^j` term.

Below `j = 486` the majorant exceeds 1 and the trivial block bound
`card_le_two_pow` closes the range, which meets 29 with room to spare.

Plain `namespace Collatz`; Core + Mathlib only; no claim-surface name.
-/
import Collatz.SpinePotential.L683_GarciaTalFloor.CensusAssembly

namespace Collatz

open Finset Real

/-! ## The two new estimates -/

/-- The tail root fits the majorant's `399/400` base. -/
theorem cvg_exp_le_399 : Real.exp (-(1 : ℝ) / 200) ≤ 399 / 400 := by
  have h1 : (201 : ℝ) / 200 ≤ Real.exp (1 / 200) := by
    have := Real.add_one_le_exp (1 / 200 : ℝ)
    linarith
  have hpos : (0 : ℝ) < Real.exp (1 / 200) := Real.exp_pos _
  have hepos : (0 : ℝ) < Real.exp (-(1 : ℝ) / 200) := Real.exp_pos _
  have heq : Real.exp (-(1 : ℝ) / 200) * Real.exp (1 / 200) = 1 := by
    rw [← Real.exp_add]
    norm_num
  nlinarith

/-- Block certificate: `2 <= (39/38)^27`. -/
theorem cvg_block27 : (2 : ℝ) ≤ ((39 : ℝ) / 38) ^ 27 := by norm_num

/-- Hence `2^18 <= (39/38)^j` once `j >= 486 = 27 * 18`. -/
theorem cvg_two_pow_18_le {j : ℕ} (hj : 486 ≤ j) :
    (2 : ℝ) ^ 18 ≤ ((39 : ℝ) / 38) ^ j := by
  have hb : ((39 : ℝ) / 38) ^ 486 = (((39 : ℝ) / 38) ^ 27) ^ 18 := by
    rw [← pow_mul]
  have h1 : (2 : ℝ) ^ 18 ≤ (((39 : ℝ) / 38) ^ 27) ^ 18 :=
    pow_le_pow_left₀ (by norm_num) cvg_block27 18
  have h2 : ((39 : ℝ) / 38) ^ 486 ≤ ((39 : ℝ) / 38) ^ j :=
    pow_le_pow_right₀ (by norm_num) hj
  rw [hb] at h2
  linarith

/-! ## The two component fits -/

/-- High-parity starts fit the majorant's `3*(399/400)^j` term. -/
theorem cvg_highParityStarts_le (j : ℕ) :
    ((o3dHighParityStarts j).card : ℝ) ≤
      (2 : ℝ) ^ j * (3 * ((399 : ℝ) / 400) ^ j) := by
  have h0 := o3d_highParityStarts_cast_le j
  have hpow : Real.exp (-(j : ℝ) / 200) ≤ ((399 : ℝ) / 400) ^ j := by
    rw [o3d_exp_tail_eq_pow]
    exact pow_le_pow_left₀ (le_of_lt (Real.exp_pos _)) cvg_exp_le_399 j
  have hbase : (0 : ℝ) ≤ ((399 : ℝ) / 400) ^ j := by positivity
  have h2 : (0 : ℝ) < (2 : ℝ) ^ j := by positivity
  calc ((o3dHighParityStarts j).card : ℝ)
      ≤ (2 : ℝ) ^ j * Real.exp (-(j : ℝ) / 200) := h0
    _ ≤ (2 : ℝ) ^ j * ((399 : ℝ) / 400) ^ j := by
        exact mul_le_mul_of_nonneg_left hpow h2.le
    _ ≤ (2 : ℝ) ^ j * (3 * ((399 : ℝ) / 400) ^ j) := by nlinarith

/-- Image boxes fit the majorant's `(39/40)^j` term once `j >= 486`. -/
theorem cvg_imageCount_le {j : ℕ} (hj : 486 ≤ j) :
    (o3dImageCount j : ℝ) ≤ (2 : ℝ) ^ j * ((39 : ℝ) / 40) ^ j := by
  have h0 := o3d_imageCount_cast_le j
  have hsplit : ((39 : ℝ) / 40) ^ j
      = ((19 : ℝ) / 20) ^ j * ((39 : ℝ) / 38) ^ j := by
    rw [← mul_pow]
    norm_num
  have hfac : (2 : ℝ) ^ 18 * ((19 : ℝ) / 20) ^ j ≤ ((39 : ℝ) / 40) ^ j := by
    rw [hsplit]
    have hnn : (0 : ℝ) ≤ ((19 : ℝ) / 20) ^ j := by positivity
    have := cvg_two_pow_18_le hj
    nlinarith
  have h2 : (0 : ℝ) < (2 : ℝ) ^ j := by positivity
  calc (o3dImageCount j : ℝ)
      ≤ (2 : ℝ) ^ 18 * ((2 : ℝ) ^ j * ((19 : ℝ) / 20) ^ j) := h0
    _ = (2 : ℝ) ^ j * ((2 : ℝ) ^ 18 * ((19 : ℝ) / 20) ^ j) := by ring
    _ ≤ (2 : ℝ) ^ j * ((39 : ℝ) / 40) ^ j := by
        exact mul_le_mul_of_nonneg_left hfac h2.le

/-! ## The low range: the majorant exceeds 1 well past 486 -/

/-- Block certificate: `4/5 <= (399/400)^80`. -/
theorem cvg_block80 : (4 : ℝ) / 5 ≤ ((399 : ℝ) / 400) ^ 80 := by norm_num

/-- On `29 <= j <= 485` the majorant is at least 1, so the trivial block bound
already gives `GT6Dyadic`'s inequality. -/
theorem cvg_one_le_gtMajorant {j : ℕ} (hlo : 29 ≤ j) (hhi : j ≤ 485) :
    (1 : ℝ) ≤ gtMajorant j := by
  have hchain : ((399 : ℝ) / 400) ^ 560 ≤ ((399 : ℝ) / 400) ^ j :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
  have hb : ((399 : ℝ) / 400) ^ 560 = (((399 : ℝ) / 400) ^ 80) ^ 7 := by
    rw [← pow_mul]
  have hc : ((4 : ℝ) / 5) ^ 7 ≤ (((399 : ℝ) / 400) ^ 80) ^ 7 :=
    pow_le_pow_left₀ (by norm_num) cvg_block80 7
  have hlow : ((4 : ℝ) / 5) ^ 7 ≤ ((399 : ℝ) / 400) ^ j := by
    rw [← hb] at hc
    exact le_trans hc hchain
  have hjr : (30 : ℝ) ≤ (j : ℝ) + 1 := by
    have : (29 : ℝ) ≤ (j : ℝ) := by exact_mod_cast hlo
    linarith
  have hp399 : (0 : ℝ) ≤ ((399 : ℝ) / 400) ^ j := by positivity
  have hposA : (0 : ℝ) ≤ 2 * ((j : ℝ) + 1) * ((39 : ℝ) / 40) ^ j := by positivity
  have hstep1 : (180 : ℝ) * ((399 : ℝ) / 400) ^ j
      ≤ 2 * ((j : ℝ) + 1) * (3 * ((399 : ℝ) / 400) ^ j) := by
    nlinarith [hjr, hp399]
  have hstep2 : (1 : ℝ) ≤ 180 * ((399 : ℝ) / 400) ^ j := by
    have hmul : (180 : ℝ) * ((4 : ℝ) / 5) ^ 7 ≤ 180 * ((399 : ℝ) / 400) ^ j :=
      mul_le_mul_of_nonneg_left hlow (by norm_num)
    have hnum : (1 : ℝ) ≤ 180 * ((4 : ℝ) / 5) ^ 7 := by norm_num
    linarith
  unfold gtMajorant
  have hexpand : 2 * ((j : ℝ) + 1) *
        (((39 : ℝ) / 40) ^ j + 3 * ((399 : ℝ) / 400) ^ j)
      = 2 * ((j : ℝ) + 1) * ((39 : ℝ) / 40) ^ j
        + 2 * ((j : ℝ) + 1) * (3 * ((399 : ℝ) / 400) ^ j) := by ring
  rw [hexpand]
  linarith

/-! ## GT(6) in the explicitly-constanted dyadic form -/

/-- **The strongest of the three GT(6) targets.**  Same census, both ranges
covered: the trivial block bound below 486, the collision census above it. -/
theorem cvg_gt6Dyadic : GT6Dyadic := by
  intro S hfree j hj F hFS hF
  have hraw :
      S.Pairwise (fun x y =>
        ¬ ∃ r : ℕ, collatzT^[r] x = collatzT^[r] y) := by
    simpa [SynchronouslyCollides] using hfree
  by_cases hbig : 486 ≤ j
  · have hnat := o3d_dyadic_card_le S hraw j F hFS hF
    have hcast : (F.card : ℝ) ≤ 2 * ((j : ℝ) + 1) * (o3dCollisionThreshold j : ℝ) := by
      calc (F.card : ℝ)
          ≤ ((2 * ((j + 1) * o3dCollisionThreshold j) : ℕ) : ℝ) := Nat.cast_le.mpr hnat
        _ = 2 * ((j : ℝ) + 1) * (o3dCollisionThreshold j : ℝ) := by push_cast; ring
    have hsplit : (o3dCollisionThreshold j : ℝ) =
        ((o3dHighParityStarts j).card : ℝ) + (o3dImageCount j : ℝ) := by
      simp [o3dCollisionThreshold]
    have hscale : (0 : ℝ) ≤ 2 * ((j : ℝ) + 1) := by positivity
    have hcomp : (o3dCollisionThreshold j : ℝ)
        ≤ (2 : ℝ) ^ j * (3 * ((399 : ℝ) / 400) ^ j)
          + (2 : ℝ) ^ j * ((39 : ℝ) / 40) ^ j := by
      rw [hsplit]
      exact add_le_add (cvg_highParityStarts_le j) (cvg_imageCount_le hbig)
    calc (F.card : ℝ)
        ≤ 2 * ((j : ℝ) + 1) * (o3dCollisionThreshold j : ℝ) := hcast
      _ ≤ 2 * ((j : ℝ) + 1) *
            ((2 : ℝ) ^ j * (3 * ((399 : ℝ) / 400) ^ j)
              + (2 : ℝ) ^ j * ((39 : ℝ) / 40) ^ j) :=
          mul_le_mul_of_nonneg_left hcomp hscale
      _ = (2 : ℝ) ^ j * gtMajorant j := by unfold gtMajorant; ring
  · have hcd := card_le_two_pow F j hF
    have hone := cvg_one_le_gtMajorant hj (by omega)
    have h2 : (0 : ℝ) < (2 : ℝ) ^ j := by positivity
    nlinarith

/-! ## The other two targets, through the implications between the targets -/

theorem cvg_gt6DyadicEventual : GT6DyadicEventual :=
  gt6DyadicEventual_of_gt6Dyadic cvg_gt6Dyadic

theorem cvg_gt6Census : GT6Census :=
  gt6Census_of_gt6Dyadic cvg_gt6Dyadic

/-- The filed L683 content, reached through the strongest target. -/
theorem cvg_garciaTalFloor : GarciaTalFloor :=
  garciaTalFloor_of_gt6 cvg_gt6Dyadic

#print axioms cvg_exp_le_399
#print axioms cvg_two_pow_18_le
#print axioms cvg_one_le_gtMajorant
#print axioms cvg_gt6Dyadic
#print axioms cvg_gt6DyadicEventual
#print axioms cvg_gt6Census
#print axioms cvg_garciaTalFloor

end Collatz
