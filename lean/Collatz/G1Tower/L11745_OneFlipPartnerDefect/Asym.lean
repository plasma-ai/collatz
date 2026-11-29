/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Asym.lean -- the asymptotics of the
covolume bound of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* The bound divided by `R_k` and `T/8` is squeezed between two explicit sequences with limit `1`
  (`covolAsymptotic_proof`), from `rho / T -> 1/2`, `k / R_k -> 1/4` and `k / T -> 0`.
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Covol

namespace Collatz.L11745

open Filter Topology

theorem T_real (k : ℕ) : (T k : ℝ) = 4 ^ k - 1 := by
  have h1 : 1 ≤ 2 ^ (2 * k) := Nat.one_le_two_pow
  have : T k = 2 ^ (2 * k) - 1 := rfl
  rw [this, Nat.cast_sub h1]
  push_cast
  rw [pow_mul]; norm_num

theorem rho_real (k : ℕ) (hk : 3 ≤ k) :
    (rho k : ℝ) = ((T k : ℝ) + 1) / 2 - 2 * k - 21 := by
  have h1 := h_lt_T k hk
  have h2 := T_eq_two_c k (by omega)
  have h3 : (rho k : ℝ) = (T k : ℝ) - (h k : ℝ) := by
    unfold rho; rw [Nat.cast_sub h1.le]
  have h4 : (T k : ℝ) = 2 * (c k : ℝ) + 1 := by exact_mod_cast h2
  have h5 : (h k : ℝ) = (c k : ℝ) + 2 * k + 21 := by unfold h; push_cast; ring
  rw [h3, h5]
  linarith

theorem T_tendsto : Tendsto (fun k : ℕ => (T k : ℝ)) atTop atTop := by
  have : Tendsto (fun k : ℕ => (4 : ℝ) ^ k - 1) atTop atTop :=
    tendsto_atTop_add_const_right _ _ (tendsto_pow_atTop_atTop_of_one_lt (by norm_num))
  exact this.congr fun k => (T_real k).symm

theorem T_inv_tendsto : Tendsto (fun k : ℕ => (T k : ℝ)⁻¹) atTop (nhds 0) :=
  tendsto_inv_atTop_zero.comp T_tendsto

theorem k_div_T_tendsto : Tendsto (fun k : ℕ => (k : ℝ) / (T k : ℝ)) atTop (nhds 0) := by
  have h2 : Tendsto (fun k : ℕ => (k : ℝ) / 2 ^ k) atTop (nhds 0) := by
    have := tendsto_pow_const_div_const_pow_of_one_lt 1 (show (1 : ℝ) < 2 by norm_num)
    simpa using this
  refine squeeze_zero' (Eventually.of_forall fun k => by positivity) ?_ h2
  filter_upwards [eventually_ge_atTop 1] with k hk
  have h2k : (2 : ℝ) ≤ 2 ^ k := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ k := pow_le_pow_right₀ (by norm_num) hk
  have hT : (2 : ℝ) ^ k ≤ (T k : ℝ) := by
    rw [T_real, show (4 : ℝ) ^ k = (2 ^ k) ^ 2 by rw [← pow_mul, mul_comm, pow_mul]; norm_num]
    nlinarith
  have hpos : (0 : ℝ) < 2 ^ k := by positivity
  exact div_le_div_of_nonneg_left (Nat.cast_nonneg k) hpos hT

theorem k_inv_tendsto : Tendsto (fun k : ℕ => (k : ℝ)⁻¹) atTop (nhds 0) :=
  tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop

theorem m_tendsto : Tendsto (fun k : ℕ => (k : ℝ) / (Rk k : ℝ)) atTop (nhds (1 / 4)) := by
  have h1 : Tendsto (fun k : ℕ => 1 / (4 + 42 * (k : ℝ)⁻¹)) atTop (nhds (1 / (4 + 42 * 0))) :=
    tendsto_const_nhds.div (tendsto_const_nhds.add (tendsto_const_nhds.mul k_inv_tendsto))
      (by norm_num)
  have h2 : (1 : ℝ) / (4 + 42 * 0) = 1 / 4 := by norm_num
  rw [h2] at h1
  refine h1.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with k hk
  have : (0 : ℝ) < k := by exact_mod_cast hk
  unfold Rk
  push_cast
  field_simp

theorem m'_tendsto : Tendsto (fun k : ℕ => ((k : ℝ) - 1) / (Rk k : ℝ)) atTop (nhds (1 / 4)) := by
  have h1 : Tendsto (fun k : ℕ => (1 - (k : ℝ)⁻¹) / (4 + 42 * (k : ℝ)⁻¹)) atTop
      (nhds ((1 - 0) / (4 + 42 * 0))) :=
    (tendsto_const_nhds.sub k_inv_tendsto).div
      (tendsto_const_nhds.add (tendsto_const_nhds.mul k_inv_tendsto)) (by norm_num)
  have h2 : ((1 : ℝ) - 0) / (4 + 42 * 0) = 1 / 4 := by norm_num
  rw [h2] at h1
  refine h1.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with k hk
  have : (0 : ℝ) < k := by exact_mod_cast hk
  unfold Rk
  push_cast
  field_simp

theorem r_tendsto : Tendsto (fun k : ℕ => (rho k : ℝ) / (T k : ℝ)) atTop (nhds (1 / 2)) := by
  have h1 : Tendsto (fun k : ℕ => 1 / 2 + 1 / 2 * (T k : ℝ)⁻¹ -
      (2 * ((k : ℝ) / (T k : ℝ)) + 21 * (T k : ℝ)⁻¹)) atTop
      (nhds (1 / 2 + 1 / 2 * 0 - (2 * 0 + 21 * 0))) :=
    (tendsto_const_nhds.add (tendsto_const_nhds.mul T_inv_tendsto)).sub
      ((tendsto_const_nhds.mul k_div_T_tendsto).add (tendsto_const_nhds.mul T_inv_tendsto))
  have h2 : (1 : ℝ) / 2 + 1 / 2 * 0 - (2 * 0 + 21 * 0) = 1 / 2 := by norm_num
  rw [h2] at h1
  refine h1.congr' ?_
  filter_upwards [eventually_ge_atTop 3] with k hk
  have hT : (0 : ℝ) < T k := by exact_mod_cast T_pos k (by omega)
  rw [rho_real k hk]
  field_simp
  ring

theorem L1_bounds (k : ℕ) (hk : 1 ≤ k) :
    (k : ℝ) - 1 ≤ Real.logb 2 ((2 : ℝ) ^ (k - 1) + 1) ∧
      Real.logb 2 ((2 : ℝ) ^ (k - 1) + 1) ≤ k := by
  have h1 : (1 : ℝ) ≤ 2 ^ (k - 1) := one_le_pow₀ (by norm_num)
  have hpos : (0 : ℝ) < 2 ^ (k - 1) := by positivity
  constructor
  · have := Real.logb_le_logb_of_le (b := 2) (by norm_num) hpos (le_add_of_nonneg_right
      (zero_le_one' ℝ) : (2 : ℝ) ^ (k - 1) ≤ 2 ^ (k - 1) + 1)
    rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at this
    have e : ((k - 1 : ℕ) : ℝ) = (k : ℝ) - 1 := by rw [Nat.cast_sub hk]; simp
    rw [e] at this
    linarith
  · have h2 : (2 : ℝ) ^ (k - 1) + 1 ≤ 2 ^ k := by
      have : (2 : ℝ) ^ k = 2 * 2 ^ (k - 1) := by rw [← pow_succ']; congr 1; omega
      rw [this]; linarith
    have := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) h2
    rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at this
    linarith

theorem L2_bounds (k : ℕ) (hk : 3 ≤ k) :
    0 ≤ Real.logb 2 (1 + ((h k : ℝ) + 1) ^ 2) ∧
      Real.logb 2 (1 + ((h k : ℝ) + 1) ^ 2) ≤ 4 * k := by
  constructor
  · exact Real.logb_nonneg (by norm_num) (by nlinarith [sq_nonneg ((h k : ℝ) + 1)])
  · have hh : (h k : ℝ) + 2 ≤ (T k : ℝ) + 1 := by
      have := h_lt_T k hk
      have : h k + 1 ≤ T k := this
      have : ((h k + 1 : ℕ) : ℝ) ≤ (T k : ℝ) := by exact_mod_cast this
      push_cast at this
      linarith
    have h2 : 1 + ((h k : ℝ) + 1) ^ 2 ≤ 2 ^ (4 * k) := by
      have e : (2 : ℝ) ^ (4 * k) = ((T k : ℝ) + 1) ^ 2 := by
        rw [T_real, sub_add_cancel, show (4 : ℝ) = 2 ^ 2 by norm_num, ← pow_mul, ← pow_mul]
        congr 1; ring
      rw [e]
      have : (0 : ℝ) ≤ (h k : ℝ) := Nat.cast_nonneg _
      nlinarith
    have := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) h2
    rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at this
    push_cast at this
    linarith

theorem covolAsymptotic_proof : covolAsymptotic := by
  have hlo : Tendsto (fun k : ℕ => 8 * ((rho k : ℝ) / (T k : ℝ)) * (((k : ℝ) - 1) / (Rk k : ℝ)))
      atTop (nhds (8 * (1 / 2) * (1 / 4))) :=
    (tendsto_const_nhds.mul r_tendsto).mul m'_tendsto
  have hhi : Tendsto (fun k : ℕ => 8 * (T k : ℝ)⁻¹ + 8 * ((rho k : ℝ) / (T k : ℝ)) *
      ((k : ℝ) / (Rk k : ℝ)) + 16 * ((k : ℝ) / (T k : ℝ))) atTop
      (nhds (8 * 0 + 8 * (1 / 2) * (1 / 4) + 16 * 0)) :=
    ((tendsto_const_nhds.mul T_inv_tendsto).add ((tendsto_const_nhds.mul r_tendsto).mul
      m_tendsto)).add (tendsto_const_nhds.mul k_div_T_tendsto)
  have e1 : (8 : ℝ) * (1 / 2) * (1 / 4) = 1 := by norm_num
  have e2 : (8 : ℝ) * 0 + 8 * (1 / 2) * (1 / 4) + 16 * 0 = 1 := by norm_num
  rw [e1] at hlo
  rw [e2] at hhi
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo hhi ?_ ?_
  · filter_upwards [eventually_ge_atTop 3] with k hk
    have hT : (0 : ℝ) < T k := by exact_mod_cast T_pos k (by omega)
    have hR : (0 : ℝ) < Rk k := by unfold Rk; positivity
    have hρ : (0 : ℝ) ≤ rho k := Nat.cast_nonneg _
    obtain ⟨hl1, -⟩ := L1_bounds k (by omega)
    obtain ⟨hl2, -⟩ := L2_bounds k hk
    have e : covolBound k / (Rk k : ℝ) / ((T k : ℝ) / 8) =
        8 * (1 + (rho k : ℝ) * Real.logb 2 ((2 : ℝ) ^ (k - 1) + 1) +
          (Rk k : ℝ) / 2 * Real.logb 2 (1 + ((h k : ℝ) + 1) ^ 2)) / ((Rk k : ℝ) * (T k : ℝ)) := by
      unfold covolBound; field_simp
    rw [e]
    have e' : 8 * ((rho k : ℝ) / (T k : ℝ)) * (((k : ℝ) - 1) / (Rk k : ℝ)) =
        8 * ((rho k : ℝ) * ((k : ℝ) - 1)) / ((Rk k : ℝ) * (T k : ℝ)) := by field_simp
    rw [e']
    apply div_le_div_of_nonneg_right _ (by positivity)
    have : (rho k : ℝ) * ((k : ℝ) - 1) ≤ (rho k : ℝ) * Real.logb 2 ((2 : ℝ) ^ (k - 1) + 1) :=
      mul_le_mul_of_nonneg_left hl1 hρ
    have : 0 ≤ (Rk k : ℝ) / 2 * Real.logb 2 (1 + ((h k : ℝ) + 1) ^ 2) := by positivity
    nlinarith
  · filter_upwards [eventually_ge_atTop 3] with k hk
    have hT : (0 : ℝ) < T k := by exact_mod_cast T_pos k (by omega)
    have hR : (0 : ℝ) < Rk k := by unfold Rk; positivity
    have hR1 : (1 : ℝ) ≤ Rk k := by unfold Rk; push_cast; nlinarith
    have hρ : (0 : ℝ) ≤ rho k := Nat.cast_nonneg _
    obtain ⟨-, hu1⟩ := L1_bounds k (by omega)
    obtain ⟨-, hu2⟩ := L2_bounds k hk
    have e : covolBound k / (Rk k : ℝ) / ((T k : ℝ) / 8) =
        8 * (1 + (rho k : ℝ) * Real.logb 2 ((2 : ℝ) ^ (k - 1) + 1) +
          (Rk k : ℝ) / 2 * Real.logb 2 (1 + ((h k : ℝ) + 1) ^ 2)) / ((Rk k : ℝ) * (T k : ℝ)) := by
      unfold covolBound; field_simp
    rw [e]
    have e' : 8 * (T k : ℝ)⁻¹ + 8 * ((rho k : ℝ) / (T k : ℝ)) * ((k : ℝ) / (Rk k : ℝ)) +
        16 * ((k : ℝ) / (T k : ℝ)) =
        (8 * (Rk k : ℝ) + 8 * ((rho k : ℝ) * k) + 16 * k * (Rk k : ℝ)) / ((Rk k : ℝ) * (T k : ℝ)) := by
      field_simp
    rw [e']
    apply div_le_div_of_nonneg_right _ (by positivity)
    have h1 : (rho k : ℝ) * Real.logb 2 ((2 : ℝ) ^ (k - 1) + 1) ≤ (rho k : ℝ) * k :=
      mul_le_mul_of_nonneg_left hu1 hρ
    have h2 : (Rk k : ℝ) / 2 * Real.logb 2 (1 + ((h k : ℝ) + 1) ^ 2) ≤ (Rk k : ℝ) / 2 * (4 * k) :=
      mul_le_mul_of_nonneg_left hu2 (by positivity)
    have h3 : (1 : ℝ) ≤ Rk k := hR1
    nlinarith

end Collatz.L11745
