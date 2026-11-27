/-
Collatz/G1Tower/L3667_ProportionalGapWeightedDescent/Height.lean -- the sizes of
the constraint rows and of the raw output functional of claim L3667.
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.RealTail

namespace Collatz.L3667

open Polynomial Collatz.L3663 Collatz.L3650

variable {a : ℕ}

/-! Coefficients of `H` by elementary symmetric functions in the inverse roots. -/

theorem tnorm_coeff_prod_le {ι : Type*} [DecidableEq ι] (S : Finset ι) (ρ : ι → Fld) {μ : ℝ}
    (hμ0 : 0 ≤ μ) (hμ : ∀ p ∈ S, 1 ≤ μ * tnorm (ρ p)) (i : ℕ) :
    tnorm ((∏ p ∈ S, (X - C (ρ p))).coeff i) ≤
      (∏ p ∈ S, tnorm (ρ p)) * 2 ^ S.card * μ ^ i := by
  induction S using Finset.induction_on generalizing i with
  | empty =>
    simp only [Finset.prod_empty, coeff_one, Finset.card_empty, pow_zero, mul_one, one_mul]
    split_ifs with h0
    · subst h0; simp [tnorm_one]
    · simp only [tnorm_zero]; positivity
  | insert q S hq ih =>
    have ih' := ih (fun p hp => hμ p (Finset.mem_insert_of_mem hp))
    have hq1 := hμ q (Finset.mem_insert_self q S)
    rw [Finset.prod_insert hq, Finset.prod_insert hq, Finset.card_insert_of_notMem hq,
      mul_comm (X - C (ρ q))]
    have hP : 0 ≤ ∏ p ∈ S, tnorm (ρ p) := Finset.prod_nonneg fun _ _ => tnorm_nonneg _
    generalize ∏ p ∈ S, (X - C (ρ p)) = Q at ih' ⊢
    generalize ∏ p ∈ S, tnorm (ρ p) = P at ih' hP ⊢
    have hρ := tnorm_nonneg (ρ q)
    have h2 : (0 : ℝ) ≤ 2 ^ S.card := by positivity
    rcases i with _ | i
    · rw [mul_coeff_zero, coeff_sub, coeff_X_zero, coeff_C_zero, zero_sub, mul_neg, tnorm_neg]
      refine (tnorm_mul_le _ _).trans ?_
      have := ih' 0
      rw [pow_zero, mul_one] at this ⊢
      calc tnorm (Q.coeff 0) * tnorm (ρ q) ≤ P * 2 ^ S.card * tnorm (ρ q) :=
            mul_le_mul_of_nonneg_right this hρ
        _ ≤ tnorm (ρ q) * P * 2 ^ (S.card + 1) := by
          rw [pow_succ]; nlinarith [mul_nonneg (mul_nonneg hP h2) hρ]
    · rw [coeff_mul_X_sub_C]
      refine (tnorm_sub_le _ _).trans ?_
      have hi := ih' i
      have hi1 := (tnorm_mul_le (Q.coeff (i + 1)) (ρ q)).trans
        (mul_le_mul_of_nonneg_right (ih' (i + 1)) hρ)
      have hμi : (0 : ℝ) ≤ μ ^ i := pow_nonneg hμ0 i
      have hA : P * 2 ^ S.card * μ ^ i ≤ P * 2 ^ S.card * μ ^ i * (μ * tnorm (ρ q)) :=
        le_mul_of_one_le_right (by positivity) hq1
      calc tnorm (Q.coeff i) + tnorm (Q.coeff (i + 1) * ρ q)
          ≤ P * 2 ^ S.card * μ ^ i * (μ * tnorm (ρ q)) +
            P * 2 ^ S.card * μ ^ (i + 1) * tnorm (ρ q) := by linarith
        _ = tnorm (ρ q) * P * 2 ^ (S.card + 1) * μ ^ (i + 1) := by ring

/-- The smallest root of `H` is `r^(-(m+1))/z_1`. -/
theorem rootVal_min (ha : 3 ≤ a) {m k : ℕ} (hk : m + 1 ≤ k) (s : Fin 2) :
    tnorm (rootVal a (m + 1) 1) ≤ tnorm (rootVal a k s) := by
  obtain ⟨j, rfl⟩ : ∃ j, k = m + 1 + j := ⟨k - (m + 1), by omega⟩
  rw [tnorm_rootVal ha, tnorm_rootVal ha]
  have hsh := rootCoef_shift (a := a) (s, m + 1) j
  simp only at hsh
  rw [hsh]
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have hc : (rootCoef a (1, m + 1) : ℝ) ≤ (rootCoef a (s, m + 1) : ℝ) := by
    unfold rootCoef
    have h10 : ¬((1 : Fin 2) = 0) := by decide
    simp only [h10, ite_false]
    split_ifs
    · have key : (2 : ℝ) * (a : ℝ) ^ (m + 1 + 10) ≤ (a : ℝ) ^ (m + 1 + 11) := by
        rw [show (a : ℝ) ^ (m + 1 + 11) = (a : ℝ) ^ (m + 1 + 10) * a by
          rw [← pow_succ]]
        nlinarith [pow_pos (show (0 : ℝ) < a by linarith) (m + 1 + 10)]
      exact_mod_cast key
    · exact le_refl _
  have hT : (0 : ℝ) < tv ^ (26 * (m + 1) + 295) := pow_pos tv_pos _
  have hpow : tv ^ (26 * (m + 1 + j) + 295) = tv ^ (26 * (m + 1) + 295) * (tv ^ 26) ^ j := by
    ring
  rw [hpow, div_le_div_iff₀ hT (mul_pos hT (pow_pos (pow_pos tv_pos _) _))]
  have hu : (tv ^ 26) ^ j ≤ (a : ℝ) ^ j := pow_le_pow_left₀ (pow_nonneg tv_pos.le _) (tv26_le_a ha) j
  have hc0 : (0 : ℝ) ≤ rootCoef a (1, m + 1) := (rootCoef_pos ha _).le
  have hcs : (0 : ℝ) ≤ rootCoef a (s, m + 1) := (rootCoef_pos ha _).le
  calc (rootCoef a (1, m + 1) : ℝ) * (tv ^ (26 * (m + 1) + 295) * (tv ^ 26) ^ j)
      ≤ (rootCoef a (s, m + 1) : ℝ) * (a : ℝ) ^ j * tv ^ (26 * (m + 1) + 295) := by
        rw [show (rootCoef a (1, m + 1) : ℝ) * (tv ^ (26 * (m + 1) + 295) * (tv ^ 26) ^ j) =
          (rootCoef a (1, m + 1) : ℝ) * (tv ^ 26) ^ j * tv ^ (26 * (m + 1) + 295) by ring]
        gcongr
    _ = _ := by ring

/-- `μ = 1 / tnorm(r^(-(m+1))/z_1)`, the largest inverse root. -/
noncomputable def muInv (a m : ℕ) : ℝ := (tnorm (rootVal a (m + 1) 1))⁻¹

theorem muInv_pos (ha : 3 ≤ a) (m : ℕ) : 0 < muInv a m :=
  inv_pos.2 (lt_of_lt_of_le one_pos (one_le_tnorm_rootVal ha _ _))

theorem tnorm_Hcoeff_le (ha : 3 ≤ a) (h m i : ℕ) :
    tnorm ((Hpoly a h m).coeff i) ≤
      (∏ p ∈ rootSet h m, tnorm (rootVal a p.2 p.1)) * 2 ^ (2 * h) * muInv a m ^ i := by
  rw [Hpoly_eq, ← card_rootSet h m]
  refine tnorm_coeff_prod_le _ _ (muInv_pos ha m).le (fun p hp => ?_) i
  unfold L3663.rootSet at hp
  simp only [Finset.mem_product, Finset.mem_univ, Finset.mem_Icc, true_and] at hp
  unfold muInv
  rw [inv_mul_eq_div, one_le_div (lt_of_lt_of_le one_pos (one_le_tnorm_rootVal ha _ _))]
  exact rootVal_min ha hp.1 p.1

/-! The coefficients `A_j = A_(v^j)` of the raw output. -/

/-- `w = 1/r = a / 2^(26/20)`. -/
noncomputable def wR (a : ℕ) : ℝ := (tnorm (rr a))⁻¹

theorem tnorm_rInvPow (ha : 3 ≤ a) (p : ℕ) : tnorm (rInvPow a p) = wR a ^ p := by
  have ha0 : a ≠ 0 := by omega
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  rw [rInvPow_eq ha0, tnorm_mono, wR, tnorm_rr ha]
  push_cast
  rw [abs_of_pos (by positivity), zpow_neg, ← zpow_natCast, ← zpow_natCast, ← zpow_natCast,
    inv_div, div_zpow, ← zpow_mul]
  push_cast
  ring

theorem one_le_wR (ha : 3 ≤ a) : 1 ≤ wR a := by
  unfold wR
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have hpos : 0 < tnorm (rr a) := by
    rw [tnorm_rr ha]; exact div_pos (pow_pos tv_pos _) (by linarith)
  rw [one_le_inv₀ hpos]
  exact tnorm_rr_le_one ha

theorem wR_le (ha : 3 ≤ a) : wR a ≤ a := by
  unfold wR
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  rw [tnorm_rr ha, inv_div, div_le_iff₀ (pow_pos tv_pos _)]
  have := one_le_tv_pow 26
  nlinarith

theorem muInv_wR (ha : 3 ≤ a) (m : ℕ) : muInv a m * wR a ^ (m + 1) ≤ 1 := by
  unfold muInv
  have hv := one_le_tnorm_rootVal ha (m + 1) 1
  rw [inv_mul_le_iff₀ (by linarith), mul_one]
  rw [tnorm_rootVal ha, wR, tnorm_rr ha, inv_div, div_pow, le_div_iff₀ (pow_pos tv_pos _)]
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have hc : (rootCoef a (1, m + 1) : ℝ) = 2 * (a : ℝ) ^ (m + 1) * (a : ℝ) ^ 10 := by
    simp [rootCoef]; ring
  rw [hc]
  have h295 : tv ^ 295 ≤ 2 * (a : ℝ) ^ 10 := by
    refine tv_pow_295.trans ?_
    have : (3 : ℝ) ^ 10 ≤ (a : ℝ) ^ 10 := pow_le_pow_left₀ (by norm_num) h3 10
    linarith
  have e : (tv ^ 26) ^ (m + 1) * tv ^ (26 * (m + 1) + 295) =
      tv ^ (26 * (m + 1)) * (tv ^ 26) ^ (m + 1) * tv ^ 295 := by ring
  rw [div_mul_eq_mul_div, div_le_iff₀ (pow_pos (pow_pos tv_pos _) _)]
  have hpos : (0 : ℝ) ≤ (a : ℝ) ^ (m + 1) * (tv ^ 26) ^ (m + 1) := by
    have := tv_pos; positivity
  calc (a : ℝ) ^ (m + 1) * tv ^ (26 * (m + 1) + 295)
      = ((a : ℝ) ^ (m + 1) * (tv ^ 26) ^ (m + 1)) * tv ^ 295 := by ring
    _ ≤ ((a : ℝ) ^ (m + 1) * (tv ^ 26) ^ (m + 1)) * (2 * (a : ℝ) ^ 10) :=
        mul_le_mul_of_nonneg_left h295 hpos
    _ = 2 * (a : ℝ) ^ (m + 1) * (a : ℝ) ^ 10 * (tv ^ 26) ^ (m + 1) := by ring

theorem T1_row {h j i' : ℕ} (hj : j ≤ 2) (hi : i' ≤ 2 * h) :
    T1 (i' + j) ≤ T1 j + (mm h + 1) * i' := by
  have e1 := two_T1 (i' + j)
  have e2 := two_T1 j
  unfold mm
  nlinarith

/-- `P_0 = ∏ |roots of H|`. -/
noncomputable def P0 (a h m : ℕ) : ℝ := ∏ p ∈ rootSet h m, tnorm (rootVal a p.2 p.1)

theorem P0_nonneg (a h m : ℕ) : 0 ≤ P0 a h m :=
  Finset.prod_nonneg fun _ _ => tnorm_nonneg _

theorem tnorm_Tj_le (ha : 3 ≤ a) {h j : ℕ} (hj : j ≤ 2) (i : ℕ) :
    tnorm (Tj a h (mm h) j i) ≤ P0 a h (mm h) * 2 ^ (2 * h) * wR a ^ T1 j := by
  have hw := one_le_wR ha
  have hP := P0_nonneg a h (mm h)
  rcases Tj_zero_or a h (mm h) j i with h0 | ⟨h1, h2⟩
  · rw [h0, tnorm_zero]; positivity
  rw [Tj_ge a h (mm h) h1]
  refine (tnorm_mul_le _ _).trans ?_
  rw [tnorm_rInvPow ha]
  obtain ⟨i', rfl⟩ : ∃ i', i = i' + j := ⟨i - j, by omega⟩
  rw [Nat.add_sub_cancel]
  have hH := tnorm_Hcoeff_le ha h (mm h) i'
  have hT := T1_row (h := h) hj (show i' ≤ 2 * h by omega)
  have hμ := muInv_wR ha (mm h)
  have hμ0 := (muInv_pos ha (mm h)).le
  have hwp : wR a ^ T1 (i' + j) ≤ wR a ^ T1 j * (wR a ^ (mm h + 1)) ^ i' := by
    rw [← pow_mul, ← pow_add]; exact pow_le_pow_right₀ hw hT
  have hkey : muInv a (mm h) ^ i' * wR a ^ T1 (i' + j) ≤ wR a ^ T1 j := by
    calc muInv a (mm h) ^ i' * wR a ^ T1 (i' + j)
        ≤ muInv a (mm h) ^ i' * (wR a ^ T1 j * (wR a ^ (mm h + 1)) ^ i') :=
          mul_le_mul_of_nonneg_left hwp (pow_nonneg hμ0 _)
      _ = (muInv a (mm h) * wR a ^ (mm h + 1)) ^ i' * wR a ^ T1 j := by ring
      _ ≤ 1 * wR a ^ T1 j := by
          gcongr
          · exact pow_le_one₀ (by positivity) hμ
      _ = _ := one_mul _
  have hw0 : (0 : ℝ) ≤ wR a ^ T1 (i' + j) := by positivity
  calc tnorm ((Hpoly a h (mm h)).coeff i') * wR a ^ T1 (i' + j)
      ≤ (P0 a h (mm h) * 2 ^ (2 * h) * muInv a (mm h) ^ i') * wR a ^ T1 (i' + j) :=
        mul_le_mul_of_nonneg_right hH hw0
    _ = P0 a h (mm h) * 2 ^ (2 * h) * (muInv a (mm h) ^ i' * wR a ^ T1 (i' + j)) := by ring
    _ ≤ P0 a h (mm h) * 2 ^ (2 * h) * wR a ^ T1 j :=
        mul_le_mul_of_nonneg_left hkey (by positivity)

theorem tnorm_Aj_le (ha : 3 ≤ a) {h j : ℕ} (hj : j ≤ 2) :
    tnorm (Aj a h (mm h) j) ≤ (mm h + 1) * (P0 a h (mm h) * 2 ^ (2 * h) * a ^ 3) := by
  rw [Aj_eq]
  refine (tnorm_sum_le _ _).trans ?_
  have hw3 : wR a ^ T1 j ≤ (a : ℝ) ^ 3 := by
    have hT : T1 j ≤ 3 := by
      have := two_T1 j
      interval_cases j <;> omega
    exact (pow_le_pow_right₀ (one_le_wR ha) hT).trans
      (pow_le_pow_left₀ (by linarith [one_le_wR ha]) (wR_le ha) 3)
  have hP := P0_nonneg a h (mm h)
  calc ∑ i ∈ Finset.range (mm h + 1), tnorm (Tj a h (mm h) j i)
      ≤ ∑ i ∈ Finset.range (mm h + 1), P0 a h (mm h) * 2 ^ (2 * h) * (a : ℝ) ^ 3 :=
        Finset.sum_le_sum fun i _ => (tnorm_Tj_le ha hj i).trans
          (mul_le_mul_of_nonneg_left hw3 (by positivity))
    _ = _ := by rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]; push_cast; ring

/-! The product formula for `|H_0|` and the denominator. -/

theorem sum_rootExp (m h : ℕ) :
    ∑ k ∈ Finset.Icc (m + 1) (m + h), (k + 11) + ∑ k ∈ Finset.Icc (m + 1) (m + h), (k + 10) =
      2 * h * m + h ^ 2 + 22 * h := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [show m + (h + 1) = m + h + 1 by ring, Finset.sum_Icc_succ_top (by omega),
      Finset.sum_Icc_succ_top (by omega)]
    nlinarith [ih]

theorem prod_rootCoef (a h m : ℕ) :
    ∏ p ∈ rootSet h m, (rootCoef a p : ℝ) = 2 ^ h * (a : ℝ) ^ (2 * h * m + h ^ 2 + 22 * h) := by
  unfold L3663.rootSet
  rw [Finset.prod_product, Fin.prod_univ_two]
  simp only [rootCoef, Fin.isValue, ite_true, show ¬((1 : Fin 2) = 0) by decide, ite_false]
  push_cast
  rw [Finset.prod_mul_distrib, Finset.prod_const, Nat.card_Icc, Finset.prod_pow_eq_pow_sum,
    Finset.prod_pow_eq_pow_sum, ← sum_rootExp m h, pow_add]
  rw [show m + h + 1 - (m + 1) = h by omega]
  ring

theorem sum_rootW_nat (h m : ℕ) :
    ∑ p ∈ rootSet h m, (26 * p.2 + 295) = 52 * h * m + 26 * h ^ 2 + 596 * h + 20 * h := by
  have := sum_N0 h m
  unfold Wsum at this
  exact_mod_cast this

/-- `|H_0| 2^(Wsum/20) = a^(2hm + h^2 + 22h)`. -/
theorem P0_eq (ha : 3 ≤ a) (h m : ℕ) :
    P0 a h m * tv ^ (52 * h * m + 26 * h ^ 2 + 596 * h) = (a : ℝ) ^ (2 * h * m + h ^ 2 + 22 * h) := by
  unfold P0
  have e : ∀ p ∈ rootSet h m, tnorm (rootVal a p.2 p.1) =
      (rootCoef a p : ℝ) / tv ^ (26 * p.2 + 295) := fun p _ => by rw [tnorm_rootVal ha]
  rw [Finset.prod_congr rfl e, Finset.prod_div_distrib, prod_rootCoef,
    Finset.prod_pow_eq_pow_sum, sum_rootW_nat, pow_add tv (52 * h * m + 26 * h ^ 2 + 596 * h)]
  have h20 : tv ^ (20 * h) = 2 ^ h := by rw [pow_mul, tv_pow_twenty]
  rw [h20]
  have : (0 : ℝ) < tv ^ (52 * h * m + 26 * h ^ 2 + 596 * h) := pow_pos tv_pos _
  field_simp

theorem dd_eq (h : ℕ) : dExp h 2 (mm h) = dd h := by
  unfold dd dExp mm
  congr 2
  push_cast; ring

theorem two_pow_dd_le {h : ℕ} (hh : 1 ≤ h) :
    (2 : ℝ) ^ dd h ≤ 32 * tv ^ (52 * h * mm h + 26 * h ^ 2 + 596 * h) := by
  have hd := dExp_eq hh 2 (mm h)
  rw [dd_eq] at hd
  have h20 : 20 * dd h ≤ 52 * h * mm h + 26 * h ^ 2 + 596 * h + 97 := by
    rw [hd]
    have := Nat.div_mul_le_self (52 * h * mm h + 26 * h ^ 2 + 596 * h + 13 * 2 * (2 + 1) + 19) 20
    omega
  have e : (2 : ℝ) ^ dd h = tv ^ (20 * dd h) := by rw [pow_mul, tv_pow_twenty]
  rw [e]
  refine (pow_le_pow_right₀ one_le_tv h20).trans ?_
  rw [pow_add]
  have h97 : tv ^ 97 ≤ 32 := by
    have : tv ^ 97 = (tv ^ 20) ^ 4 * tv ^ 17 := by ring
    rw [this, tv_pow_twenty]
    have := tv_pow_le_two (n := 17) (by norm_num)
    nlinarith
  have := pow_pos tv_pos (52 * h * mm h + 26 * h ^ 2 + 596 * h)
  nlinarith

/-! Integrality of the scaled constraint rows. -/

theorem projA_int_div (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (f j : ℕ) (hj : j ≤ 2) :
    ∃ z : ℤ, (2 : ℚ) ^ dd h / (a : ℚ) ^ T1 (2 * h) * proj (tt ^ f * Aj a h (mm h) j) = z := by
  have hjm : 2 * h + j ≤ mm h := by unfold mm; omega
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha0
  have hAW : tt ^ f * Aj a h (mm h) j ∈ Wsub (-(Wsum h (mm h) + 13 * 2 * (2 + 1))) :=
    tt_pow_W f (Wsub_anti (nj_ge h (mm h) hj) (Aj_W ha h (mm h) j (by omega)))
  have hAI : InA a (T1 (2 * h + j) : ℤ) (tt ^ f * Aj a h (mm h) j) := by
    have := InA_mul_Ssub (LeadA_InA (tt_zpow_mem_Ssub _) (Aj_lead ha hh (mm h) j hjm))
      (tt_pow_Ssub f)
    rwa [mul_comm (Aj a h (mm h) j)] at this
  obtain ⟨s, hs, hx⟩ := InA_exists hAI
  have hn := norm_le_of_B20 (proj_B20 hAW)
  rw [sub_neg_eq_add, hx, proj_smul] at hn
  rw [hx, proj_smul]
  have hT : T1 (2 * h) ≤ T1 (2 * h + j) := T1_mono (by omega)
  obtain ⟨c, hc⟩ : ∃ c : ℕ, T1 (2 * h + j) = T1 (2 * h) + c := ⟨T1 (2 * h + j) - T1 (2 * h), by omega⟩
  have hd : ((3 : ℤ) + (Wsum h (mm h) + 13 * 2 * (2 + 1))) / 20 ≤ (dd h : ℤ) := by
    rw [← dd_eq]; exact d_bound hh 2 (mm h) 3 (by omega)
  have hn' : padicNorm 2 ((a : ℚ) ^ (c : ℤ) * proj s) ≤ (2 : ℚ) ^ ((dd h : ℕ) : ℤ) := by
    rw [padicNorm.mul, padicNorm_odd_zpow ha, one_mul]
    rw [padicNorm.mul, padicNorm_odd_zpow ha, one_mul] at hn
    exact hn.trans (zpow_le_zpow_right₀ (by norm_num) hd)
  obtain ⟨z, hz⟩ := int_of ha (dd h) 0 (c : ℤ) (by omega) (proj s) (proj_DyQ hs) hn'
  refine ⟨z, ?_⟩
  rw [← hz, hc]
  push_cast
  rw [zpow_add₀ ha', zpow_natCast, zpow_natCast]
  field_simp

end Collatz.L3667
