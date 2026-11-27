/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Dyadic2.lean -- the coordinates of
`D C_U` are integers divisible by the power of `2` that the dyadic tail bound gives, for
inputs with `A_U = 0`.
-/
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Dyadic

namespace Collatz.L3682

open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650 Filter Topology

variable {a : ℕ}

theorem nTail_eq (h : ℕ) :
    nTail (2 * h + 2) (mm h + h + 1) = 65 * (h : ℤ) ^ 2 + 890 * h + 625 := by
  unfold nTail mm; push_cast; ring

/-- the tail bound at the first omitted index, for the coordinates of `C_U` -/
theorem norm_coordC_le (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (x : Fin 3 × Fin 20 → ℤ) (hx : AU a h (mm h) (uPoly x) = 0) (i : ℕ) :
    ‖((coord (CU a η h (mm h) (uPoly x)) i : ℚ) : ℚ_[2])‖ ≤
      (2 : ℝ) ^ (((i : ℤ) - nTail (2 * h + 2) (mm h + h + 1)) / 20) := by
  have hm : 2 * h + 2 ≤ mm h := by unfold mm; omega
  rw [← liftU_Uint] at hx ⊢
  obtain ⟨hs, hid⟩ := coord_tail ha η 2 (mm h) hm (Uint x) (natDegree_Uint x) hx i
  rw [hid, norm_neg, norm_mul, norm_mul, norm_eta hη, norm_inv, norm_pow, norm_odd ha, one_pow,
    inv_one, one_mul, one_mul]
  refine norm_tsum_le_of hs (by positivity) fun κ => ?_
  by_cases hκ : κ < h
  · rw [ck_eq ha _ (Pdeg_le a h (mm h) 2 hm (Uint x) (natDegree_Uint x)) (by omega), eval_mul,
      eval_mul, eval_Hroot a h (mm h) (0 : Fin 2) (by omega) (by omega),
      eval_Hroot a h (mm h) (1 : Fin 2) (by omega) (by omega)]
    simp [coord_zero]
    positivity
  · have hW := ck_W ha hh 2 (mm h) hm (Uint x) (natDegree_Uint x) (k := mm h + 1 + κ) (by omega)
    have hmono : nTail (2 * h + 2) (mm h + h + 1) ≤ nTail (2 * h + 2) (mm h + 1 + κ) :=
      nTail_mono (by omega) (by omega)
    exact norm_coord_le (Wsub_anti hmono hW) i

/-- the coordinates of `D C_U` are integers, for an arbitrary integral input -/
theorem coordC_int (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) (U : ℤ[X][X]) (hU : U.natDegree ≤ ℓ) (i : ℕ) (hi : i < 20) :
    (denomD a h ℓ m : ℚ) * coord (CU a η h m (liftU U)) i ∈ ZQ := by
  obtain ⟨z, hz⟩ := liftU_decomp U ℓ hU
  have hd := Pdeg_le a h m ℓ hm U hU
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have hCm2 : Cm a η h m (liftU U) =
      ∑ j ∈ Finset.range (ℓ + 1), ∑ e ∈ Finset.range 20, ((z j e : ℤ) : Fld) *
        (tt ^ e * Cm a η h m (X ^ j)) := by
    rw [hz, Cm_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Cm_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Cm_Cmul, CmRow]
  have hjl : ∀ j ∈ Finset.range (ℓ + 1), j ≤ ℓ := fun j hj => by
    rw [Finset.mem_range] at hj; omega
  have hrow : ∀ e j : ℕ, j ≤ ℓ →
      (denomD a h ℓ m : ℚ) * coord (tt ^ e * Cm a η h m (X ^ j)) i ∈ ZQ := by
    intro e j hj
    have hjm : 2 * h + j ≤ m := by omega
    have hCW : tt ^ e * Cm a η h m (X ^ j) ∈ Wsub (-(Wsum h m + 13 * ℓ * (ℓ + 1))) :=
      tt_pow_W e (Wsub_anti (nj_ge h m hj) (Cm_Xj_W ha hη h m j))
    have hCI : InA a (Emin h m j - 10) (tt ^ e * Cm a η h m (X ^ j)) := by
      have := InA_mul_Ssub (LeadA_InA (Ssub_mul (algebraMap_mem_Ssub (DyQ_int η)) (ccLead_mem h m j))
        (Cm_lead ha hh m j hjm)) (tt_pow_Ssub e)
      rwa [mul_comm (Cm a η h m (X ^ j))] at this
    have hb := b0Exp_cast h m
    have hEm := Emin_mono h m (j := j)
    obtain ⟨w, hw⟩ := coord_int ha hCI hCW (by linarith) i (d_bound hh ℓ m i (by omega))
    exact mem_ZQ.2 ⟨w, by unfold denomD; rw [← hw]⟩
  rw [CU_eq_Cm a η h m _ hd, hCm2, coord_sum, Finset.mul_sum]
  refine sum_mem fun j hj => ?_
  rw [coord_sum, Finset.mul_sum]
  refine sum_mem fun e _ => ?_
  rw [← map_intCast (algebraMap ℚ Fld), coord_smul]
  have := mul_mem (intCast_mem_ZQ (z j e)) (hrow e j (hjl j hj))
  convert this using 1; ring

/-- the exponent `n = 20 d + 65h^2 + 890h + 625` of the divisibility of `D C_U` -/
noncomputable def nn (h : ℕ) : ℕ := 20 * dd h + (65 * h ^ 2 + 890 * h + 625)

theorem DC_divisible (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (x : Fin 3 × Fin 20 → ℤ) (hx : AU a h (mm h) (uPoly x) = 0) :
    ∀ i < 20, ∃ w : ℤ, (DD a h : ℚ) * coord (CU a η h (mm h) (uPoly x)) i =
      (2 : ℚ) ^ ((nn h + 19 - i) / 20) * w := by
  intro i hi
  have hm : 2 * h + 2 ≤ mm h := by unfold mm; omega
  obtain ⟨z, hz⟩ := mem_ZQ.1 (coordC_int ha hη hh 2 (mm h) hm (Uint x) (natDegree_Uint x) i hi)
  rw [← DD_eq, liftU_Uint] at hz
  have hle := norm_coordC_le ha hη hh x hx i
  have hdvd : (((2 : ℕ) : ℤ) ^ ((nn h + 19 - i) / 20)) ∣ z := by
    rw [← Padic.norm_int_le_pow_iff_dvd]
    have hzq : (z : ℚ_[2]) = ((DD a h : ℕ) : ℚ_[2]) *
        ((coord (CU a η h (mm h) (uPoly x)) i : ℚ) : ℚ_[2]) := by
      have := congrArg (fun y : ℚ => (y : ℚ_[2])) hz
      simp only [Rat.cast_mul, Rat.cast_natCast, Rat.cast_intCast] at this
      exact this
    have hD : ‖((DD a h : ℕ) : ℚ_[2])‖ = (2⁻¹ : ℝ) ^ (dd h) := by
      unfold DD
      push_cast
      rw [norm_mul, norm_pow, norm_pow, norm_two, norm_odd ha]
      simp
    rw [hzq, norm_mul, hD]
    calc (2⁻¹ : ℝ) ^ (dd h) * ‖((coord (CU a η h (mm h) (uPoly x)) i : ℚ) : ℚ_[2])‖
        ≤ (2⁻¹ : ℝ) ^ (dd h) * (2 : ℝ) ^ (((i : ℤ) - nTail (2 * h + 2) (mm h + h + 1)) / 20) := by
          gcongr
      _ ≤ ((2 : ℕ) : ℝ) ^ (-(((nn h + 19 - i) / 20 : ℕ) : ℤ)) := by
          rw [inv_pow, ← zpow_natCast, ← zpow_neg, ← zpow_add₀ (by norm_num), Nat.cast_ofNat]
          apply zpow_le_zpow_right₀ (by norm_num)
          rw [nTail_eq]
          have hk : ((h ^ 2 : ℕ) : ℤ) = (h : ℤ) ^ 2 := by push_cast; ring
          unfold nn
          omega
  obtain ⟨w, hw⟩ := hdvd
  refine ⟨w, ?_⟩
  rw [← hz, hw]
  push_cast
  ring

end Collatz.L3682
