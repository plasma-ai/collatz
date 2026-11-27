/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Arch.lean -- the archimedean values of
`C_U` at the twenty complex embeddings, for inputs with `A_U = 0`: the tail identity at an
embedding and the majorant, the first half of the product formula of claim L3682.
-/
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Tail
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.NormLower

namespace Collatz.L3682

open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650

variable {a : ℕ}

theorem norm_emb_le_tnorm (σ : Fld →ₐ[ℚ] ℂ) (y : Fld) : ‖σ y‖ ≤ tnorm y := by
  conv_lhs => rw [sum_coord y]
  rw [map_sum]
  refine (norm_sum_le _ _).trans ?_
  unfold tnorm
  refine Finset.sum_le_sum fun i _ => ?_
  rw [map_mul, map_pow, norm_mul, norm_pow, norm_emb_tt]
  simp only [eq_ratCast, map_ratCast]
  rw [Complex.norm_ratCast]
  unfold tv
  rfl

theorem summable_emb (σ : Fld →ₐ[ℚ] ℂ) (ha3 : 3 ≤ a) (y : Fld) :
    Summable (fun k => σ (y * Mk a k)) := by
  have hz0 := zplus_pos a ha3
  have hz1 : 2 ^ 14 / (a : ℝ) ^ 10 < 1 := (zplus_le ha3).trans_lt (by norm_num)
  refine Summable.of_norm_bounded
    ((summable_geometric_of_lt_one hz0.le hz1).mul_left (tnorm y * (1 + bb a))) fun k => ?_
  refine (norm_emb_le_tnorm σ _).trans ?_
  refine (tnorm_mul_le y (Mk a k)).trans ?_
  calc tnorm y * tnorm (Mk a k) ≤ tnorm y * ((1 + bb a) * (2 ^ 14 / (a : ℝ) ^ 10) ^ k) :=
        mul_le_mul_of_nonneg_left (tnorm_Mk_le ha3 k) (tnorm_nonneg _)
    _ = _ := by ring

/-- The tail identity at an embedding, for `A_U = 0`. -/
theorem tail_emb (σ : Fld →ₐ[ℚ] ℂ) (ha3 : 3 ≤ a) (η : ℤ) (h m : ℕ) (U : Fld[X])
    (hd : (Hpoly a h m * U).natDegree ≤ m) (hAm : Am a h m U = 0) :
    Summable (fun κ => σ (ck a m (Hpoly a h m * U) (m + 1 + κ))) ∧
    σ (CU a η h m U) = -((η : ℂ) / (a : ℂ) ^ 10 *
      ∑' κ, σ (ck a m (Hpoly a h m * U) (m + 1 + κ))) := by
  set P := Hpoly a h m * U with hP
  set f : ℕ → ℕ → ℂ := fun i k => σ (Tc a P i * Mk a k) with hf
  have hsum : ∀ i ∈ Finset.range (m + 1), Summable (f i) := fun i _ => summable_emb σ ha3 _
  have hcoord : σ (CU a η h m U) = (η : ℂ) / (a : ℂ) ^ 10 *
      (∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n) := by
    rw [CU_eq_Cm a η h m _ hd, Cm_expand, map_mul, map_add, map_mul, ← hP, hAm, map_zero,
      mul_zero, add_zero, map_sum]
    congr 1
    · simp
    · refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum, map_sum]
  have hσ : (0 : ℂ) = ∑ i ∈ Finset.range (m + 1), ∑' k, f i k := by
    rw [← Summable.tsum_finsetSum hsum]
    symm
    rw [← tsum_zero]
    refine tsum_congr fun k => ?_
    have h1 : ∑ i ∈ Finset.range (m + 1), f i k = 0 := by
      simp only [hf]
      rw [← map_sum, ← Finset.sum_mul, ← Am_eq_Tc, hAm, zero_mul, map_zero]
    exact h1
  have hshift : ∀ i ∈ Finset.range (m + 1), ∑' k, f i k - ∑ n ∈ Finset.range (m + 1 - i), f i n =
      ∑' κ, f i (κ + (m + 1 - i)) := by
    intro i hi
    have := (hsum i hi).sum_add_tsum_nat_add (m + 1 - i)
    rw [← this]; ring
  have hswap : ∑ i ∈ Finset.range (m + 1), ∑' κ, f i (κ + (m + 1 - i)) =
      ∑' κ, ∑ i ∈ Finset.range (m + 1), f i (κ + (m + 1 - i)) := by
    rw [Summable.tsum_finsetSum]
    intro i hi
    exact (summable_nat_add_iff (m + 1 - i)).2 (hsum i hi)
  have hck : ∀ κ, ∑ i ∈ Finset.range (m + 1), f i (κ + (m + 1 - i)) =
      σ (ck a m P (m + 1 + κ)) := by
    intro κ
    unfold ck
    rw [map_sum]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [Finset.mem_range] at hi
    have : m + 1 + κ - i = κ + (m + 1 - i) := by omega
    rw [this]; rfl
  have hsg : Summable (fun κ => σ (ck a m P (m + 1 + κ))) := by
    simp only [← hck]
    exact summable_sum fun i hi => (summable_nat_add_iff (m + 1 - i)).2 (hsum i hi)
  refine ⟨hsg, ?_⟩
  have key : -(∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n) =
      ∑' κ, σ (ck a m P (m + 1 + κ)) := by
    have h3 : ∑ i ∈ Finset.range (m + 1), ∑' κ, f i (κ + (m + 1 - i)) =
        -(∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n) := by
      rw [Finset.sum_congr rfl (fun i hi => (hshift i hi).symm), Finset.sum_sub_distrib, ← hσ]
      ring
    rw [← tsum_congr hck, ← hswap, h3]
  rw [hcoord, ← key]
  ring

/-- The archimedean majorant of `C_U` at every embedding, for `A_U = 0`. -/
theorem emb_bound (ha : Odd a) (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ}
    (x : Fin 3 × Fin 20 → ℤ) (hx : AU a h (mm h) (uPoly x) = 0) (σ : Fld →ₐ[ℚ] ℂ)
    {rP zP : ℝ} (hr : tnorm (rr a) ≤ rP) (hr1 : rP ≤ 1) (hz : ∀ s, tnorm (zSrc a s) ≤ zP)
    (hz1 : zP < 1) :
    ‖σ (CU a η h (mm h) (uPoly x))‖ ≤ 1 / (a : ℝ) ^ 10 *
      ((1 + bb a) * (2 * oneNorm x * (9 / 4 : ℝ) ^ (2 * h)) *
        (rP ^ (5 * (h * (h + 1) / 2)) * zP ^ (3 * h + 3)) * (1 - zP)⁻¹) := by
  have hd := natDegree_HuPoly a h x
  have hAm : Am a h (mm h) (uPoly x) = 0 := by rw [← AU_eq_Am a h (mm h) _ hd]; exact hx
  obtain ⟨hs, hid⟩ := tail_emb σ ha3 η h (mm h) (uPoly x) hd hAm
  set F : ℕ → ℂ := fun κ => σ (ck a (mm h) (Hpoly a h (mm h) * uPoly x) (mm h + 1 + κ)) with hF
  set S := ∑' κ, F κ with hSdef
  set K : ℝ := 2 * oneNorm x * (9 / 4 : ℝ) ^ (2 * h) with hK
  set R0 : ℝ := rP ^ (5 * (h * (h + 1) / 2)) with hR0
  have hrP0 : 0 ≤ rP := (tnorm_nonneg _).trans hr
  have hz0 : 0 ≤ zP := (tnorm_nonneg _).trans (hz 0)
  have hb := bb_pos ha3
  have hK0 : 0 ≤ K := by rw [hK]; have := oneNorm_nonneg x; positivity
  have hR00 : 0 ≤ R0 := by rw [hR0]; positivity
  have hS : S = ∑' j, F (j + h) := by
    rw [hSdef, ← hs.sum_add_tsum_nat_add h, Finset.sum_eq_zero fun κ hκ => by
      simp only [hF]; rw [ck_vanish ha h x (Finset.mem_range.1 hκ), map_zero], zero_add]
  have hFj : ∀ j, ‖F (j + h)‖ ≤ (1 + bb a) * K * (R0 * zP ^ (3 * h + 3)) * zP ^ j := by
    intro j
    refine (norm_emb_le_tnorm σ _).trans ?_
    have := tnorm_ck_le' ha ha3 x (h := h) (k := mm h + 1 + (j + h)) (by omega) hr hr1 hz
    rw [show mm h + 1 + (j + h) - (2 * h + 2) = 3 * h + 3 + j by unfold mm; omega, pow_add] at this
    rw [← hK, ← hR0] at this
    calc _ ≤ (1 + bb a) * K * (R0 * (zP ^ (3 * h + 3) * zP ^ j)) := this
      _ = _ := by ring
  have hg := (summable_geometric_of_lt_one hz0 hz1).mul_left
    ((1 + bb a) * K * (R0 * zP ^ (3 * h + 3)))
  have hFs : Summable (fun j => ‖F (j + h)‖) :=
    Summable.of_nonneg_of_le (fun j => norm_nonneg _) hFj hg
  have hSb : ‖S‖ ≤ (1 + bb a) * K * (R0 * zP ^ (3 * h + 3)) * (1 - zP)⁻¹ := by
    rw [hS]
    calc ‖∑' j, F (j + h)‖ ≤ ∑' j, ‖F (j + h)‖ := norm_tsum_le_tsum_norm hFs
      _ ≤ ∑' j, (1 + bb a) * K * (R0 * zP ^ (3 * h + 3)) * zP ^ j :=
          Summable.tsum_le_tsum hFj hFs hg
      _ = _ := by rw [tsum_mul_left, tsum_geometric_of_lt_one hz0 hz1]
  have hη1 : ‖(η : ℂ)‖ = 1 := by rcases hη with rfl | rfl <;> simp
  rw [hid, norm_neg, norm_mul, norm_div, hη1, norm_pow]
  have : ‖(a : ℂ)‖ = (a : ℝ) := by simp
  rw [this]
  have ha10 : (0 : ℝ) < (a : ℝ) ^ 10 := by
    have : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
    positivity
  calc 1 / (a : ℝ) ^ 10 * ‖S‖ ≤ 1 / (a : ℝ) ^ 10 *
        ((1 + bb a) * K * (R0 * zP ^ (3 * h + 3)) * (1 - zP)⁻¹) := by gcongr
    _ = _ := by rw [hK, hR0]

end Collatz.L3682
