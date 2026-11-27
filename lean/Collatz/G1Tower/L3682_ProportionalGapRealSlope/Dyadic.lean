/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Dyadic.lean -- the coordinatewise
dyadic tail identity for inputs with `A_U = 0`, and the dyadic divisibility of `D C_U`
at the uniformizer `t`, the second half of the product formula of claim L3682.
-/
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.NormLower
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Statement

namespace Collatz.L3682

open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650 Filter Topology

variable {a : ℕ}

theorem norm_coord_le {N : ℤ} {x : Fld} (hx : x ∈ Wsub N) (i0 : ℕ) :
    ‖((coord x i0 : ℚ) : ℚ_[2])‖ ≤ (2 : ℝ) ^ (((i0 : ℤ) - N) / 20) := by
  rw [Padic.eq_padicNorm]
  have := norm_le_of_B20 (Wsub_coord hx i0)
  have h2 : ((padicNorm 2 (coord x i0) : ℚ) : ℝ) ≤ (((2 : ℚ) ^ (((i0 : ℤ) - N) / 20) : ℚ) : ℝ) := by
    exact_mod_cast this
  simpa using h2

theorem norm_coord_f_le {N : ℤ} {k : ℕ} {x : Fld}
    (hx : x ∈ Wsub (N + (13 * (k : ℤ) ^ 2 + 262 * k - 200))) (i0 : ℕ) :
    ‖((coord x i0 : ℚ) : ℚ_[2])‖ ≤ (2 : ℝ) ^ (((i0 : ℤ) + 200 - N) / 20) * (1 / 2) ^ k := by
  refine (norm_coord_le hx i0).trans ?_
  have h1 : ((i0 : ℤ) - (N + (13 * (k : ℤ) ^ 2 + 262 * k - 200))) / 20 ≤
      ((i0 : ℤ) + 200 - N) / 20 - k := by
    have : (0 : ℤ) ≤ 13 * (k : ℤ) ^ 2 + 242 * k := by positivity
    omega
  calc (2 : ℝ) ^ (((i0 : ℤ) - (N + (13 * (k : ℤ) ^ 2 + 262 * k - 200))) / 20)
      ≤ (2 : ℝ) ^ (((i0 : ℤ) + 200 - N) / 20 - k) := zpow_le_zpow_right₀ (by norm_num) h1
    _ = _ := by
      rw [zpow_sub₀ (by norm_num), zpow_natCast, div_eq_mul_inv, one_div, inv_pow]

theorem summable_fc (ha : Odd a) (h m : ℕ) (U : ℤ[X][X]) {i : ℕ} (hi : i ≤ m) (i0 : ℕ) :
    Summable (fun k => ((coord (Tc a (Hpoly a h m * liftU U) i * Mk a k) i0 : ℚ) : ℚ_[2])) := by
  refine Summable.of_norm_bounded
    (g := fun k => (2 : ℝ) ^ (((i0 : ℤ) + 200 - (-Wsum h m - 26 * (T1 m : ℤ))) / 20) * (1 / 2) ^ k)
    (summable_geometric_two.mul_left _) fun k => ?_
  exact norm_coord_f_le (Wsub_mul (Tc_W ha h m U hi) (Mk_ord ha k)) i0

/-- The coordinatewise tail identity for `A_U = 0`: `C_U = -η a^(-10) ∑_κ c_(m+1+κ)`. -/
theorem coord_tail (ha : Odd a) (η : ℤ) {h : ℕ} (ℓ m : ℕ) (hm : 2 * h + ℓ ≤ m)
    (U : ℤ[X][X]) (hU : U.natDegree ≤ ℓ) (hq : AU a h m (liftU U) = 0) (i0 : ℕ) :
    Summable (fun κ => ((coord (ck a m (Hpoly a h m * liftU U) (m + 1 + κ)) i0 : ℚ) : ℚ_[2])) ∧
    ((coord (CU a η h m (liftU U)) i0 : ℚ) : ℚ_[2]) =
      -((η : ℚ_[2]) * ((a : ℚ_[2]) ^ 10)⁻¹ *
        ∑' κ, ((coord (ck a m (Hpoly a h m * liftU U) (m + 1 + κ)) i0 : ℚ) : ℚ_[2])) := by
  have hd := Pdeg_le a h m ℓ hm U hU
  set P := Hpoly a h m * liftU U with hP
  have hAm : Am a h m (liftU U) = 0 := by
    rw [← AU_eq_Am a h m _ hd]; exact hq
  set f : ℕ → ℕ → ℚ_[2] := fun i k => ((coord (Tc a P i * Mk a k) i0 : ℚ) : ℚ_[2]) with hf
  have hsum : ∀ i ∈ Finset.range (m + 1), Summable (f i) := fun i hi =>
    summable_fc ha h m U (by rw [Finset.mem_range] at hi; omega) i0
  have hcoord : coord (CU a η h m (liftU U)) i0 = (η : ℚ) / (a : ℚ) ^ 10 *
      (∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), coord (Tc a P i * Mk a n) i0) := by
    rw [CU_eq_Cm a η h m _ hd, Cm_expand, coord_smul, coord_add, coord_smul, ← hP, hAm,
      coord_sum]
    simp only [coord_zero, mul_zero, add_zero]
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, coord_sum]
  have hσ : (0 : ℚ_[2]) = ∑ i ∈ Finset.range (m + 1), ∑' k, f i k := by
    rw [← Summable.tsum_finsetSum hsum]
    symm
    rw [← tsum_zero]
    refine tsum_congr fun k => ?_
    have h1 : ∑ i ∈ Finset.range (m + 1), coord (Tc a P i * Mk a k) i0 = 0 := by
      rw [← coord_sum, ← Finset.sum_mul, ← Am_eq_Tc, hAm, zero_mul, coord_zero]
    have h2 := congrArg (fun x : ℚ => (x : ℚ_[2])) h1
    simp only [Rat.cast_sum, Rat.cast_zero] at h2
    exact h2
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
      ((coord (ck a m P (m + 1 + κ)) i0 : ℚ) : ℚ_[2]) := by
    intro κ
    unfold ck
    rw [coord_sum]
    push_cast
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [Finset.mem_range] at hi
    have : m + 1 + κ - i = κ + (m + 1 - i) := by omega
    rw [this]; rfl
  have hsg : Summable (fun κ => ((coord (ck a m P (m + 1 + κ)) i0 : ℚ) : ℚ_[2])) := by
    simp only [← hck]
    exact summable_sum fun i hi => (summable_nat_add_iff (m + 1 - i)).2 (hsum i hi)
  refine ⟨hsg, ?_⟩
  have key : -(∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n) =
      ∑' κ, ((coord (ck a m P (m + 1 + κ)) i0 : ℚ) : ℚ_[2]) := by
    have h3 : ∑ i ∈ Finset.range (m + 1), ∑' κ, f i (κ + (m + 1 - i)) =
        -(∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n) := by
      rw [Finset.sum_congr rfl (fun i hi => (hshift i hi).symm), Finset.sum_sub_distrib, ← hσ]
      ring
    rw [← tsum_congr hck, ← hswap, h3]
  have hcast : ((coord (CU a η h m (liftU U)) i0 : ℚ) : ℚ_[2]) = (η : ℚ_[2]) * ((a : ℚ_[2]) ^ 10)⁻¹ *
      (∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n) := by
    rw [hcoord]
    push_cast
    simp only [hf]
    ring
  rw [hcast, ← key]
  ring

end Collatz.L3682
