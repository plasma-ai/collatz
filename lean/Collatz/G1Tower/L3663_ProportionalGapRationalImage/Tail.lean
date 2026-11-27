/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Tail.lean -- the shift
identity (3) for the terms `r^(-i(i+1)/2) r^((k-i)(k-i-1)/2) z_s^(k-i)`, the
tail coefficients `c_k`, their vanishing for `m < k <= m+h`, and their 2-adic
lower bound for `k >= m+h+1`.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Matrix

namespace Collatz.L3663

open Polynomial

variable {a : ℕ}

/-- `M_k = θ_0(k) - b θ_1(k)` -/
noncomputable def Mk (a k : ℕ) : Fld :=
  thetaCoeff a 0 k - mono (bb a) 0 * thetaCoeff a 1 k

theorem theta0_ord (ha : Odd a) (k : ℕ) : thetaCoeff a 0 k ∈ Wsub (13 * (k : ℤ) ^ 2 + 282 * k) := by
  rw [thetaCoeff_zero']
  refine mono_mem_Wsub (B20_of_norm _ 0 (by simpa using padicNorm_odd_pow_inv ha _) _ ?_)
  have h2 := two_T0_int k
  push_cast
  nlinarith

theorem btheta1_ord (ha : Odd a) (k : ℕ) :
    mono (bb a) 0 * thetaCoeff a 1 k ∈ Wsub (13 * (k : ℤ) ^ 2 + 262 * k - 200) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  rw [thetaCoeff_one, mono_mul, zero_add]
  refine mono_mem_Wsub (B20_of_norm _ ((10 + k : ℕ) : ℤ) ?_ _ ?_)
  · rw [padicNorm.mul, padicNorm.mul, padicNorm_odd_pow_inv ha]
    unfold bb
    rw [padicNorm_a2 ha, padicNorm_a2 ha, one_mul, ← pow_add]
    exact (zpow_natCast _ _).symm
  · have h2 := two_T0_int k
    have : (26 * (k * (k - 1) / 2 : ℕ) + 295 * k : ℕ) = 26 * T0 k + 295 * k := rfl
    rw [this]
    push_cast
    nlinarith

theorem Mk_ord (ha : Odd a) (k : ℕ) : Mk a k ∈ Wsub (13 * (k : ℤ) ^ 2 + 262 * k - 200) := by
  unfold Mk
  refine sub_mem (Wsub_anti (by nlinarith [Nat.zero_le k]) (theta0_ord ha k)) (btheta1_ord ha k)

theorem thetaCoeff_one_eq (a n : ℕ) :
    thetaCoeff a 1 n = thetaCoeff a 0 n * algebraMap ℚ Fld (((a : ℚ) / 2) ^ n) := by
  unfold thetaCoeff
  rw [zSrc_zero, zSrc_one, z1, mul_pow, map_pow, mul_assoc]
  rfl

theorem rootVal_one_eq (ha : a ≠ 0) (k : ℕ) :
    rootVal a k 1 = rootVal a k 0 * algebraMap ℚ Fld (2 / (a : ℚ)) := by
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha
  rw [rootVal_one ha, rootVal_zero ha, ← mono_zero_exp, mono_mul]
  congr 1
  field_simp
  ring


theorem T0_sub_int {i k : ℕ} (hik : i ≤ k) :
    (T0 (k - i) : ℤ) + k * i = T0 k + T1 i := by
  have h1 := two_T0_int (k - i)
  have h2 := two_T0_int k
  have h3 := two_T1_int i
  have c : ((k - i : ℕ) : ℤ) = k - i := by omega
  rw [c] at h1
  nlinarith

theorem theta_shift_zero (ha : Odd a) {i k : ℕ} (hik : i ≤ k) :
    rInvPow a (T1 i) * thetaCoeff a 0 (k - i) = thetaCoeff a 0 k * rootVal a k 0 ^ i := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha0
  have hT := T0_sub_int hik
  rw [rInvPow_eq ha0, thetaCoeff_zero', thetaCoeff_zero', rootVal_zero ha0, mono_pow, mono_mul,
    mono_mul]
  congr 1
  · have e1 : (a : ℚ) ^ (T1 i) * (((a : ℚ) ^ (T0 (k - i) + 11 * (k - i)))⁻¹) =
        (a : ℚ) ^ ((T1 i : ℤ) - ((T0 (k - i) + 11 * (k - i) : ℕ) : ℤ)) := by
      rw [zpow_sub₀ ha', zpow_natCast, zpow_natCast, div_eq_mul_inv]
    have e2 : ((a : ℚ) ^ (T0 k + 11 * k))⁻¹ * ((a : ℚ) ^ (k + 11)) ^ i =
        (a : ℚ) ^ ((((k + 11) * i : ℕ) : ℤ) - ((T0 k + 11 * k : ℕ) : ℤ)) := by
      rw [zpow_sub₀ ha', zpow_natCast, zpow_natCast, ← pow_mul, div_eq_mul_inv, mul_comm]
    rw [e1, e2]
    congr 1
    push_cast
    have : ((k - i : ℕ) : ℤ) = k - i := by omega
    rw [this]
    nlinarith
  · push_cast
    have : ((k - i : ℕ) : ℤ) = k - i := by omega
    rw [this]
    nlinarith


theorem theta_shift_one (ha : Odd a) {i k : ℕ} (hik : i ≤ k) :
    rInvPow a (T1 i) * thetaCoeff a 1 (k - i) = thetaCoeff a 1 k * rootVal a k 1 ^ i := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha0
  have h0 := theta_shift_zero ha hik
  have hpow : (algebraMap ℚ Fld) (((a : ℚ) / 2) ^ (k - i)) =
      (algebraMap ℚ Fld) (((a : ℚ) / 2) ^ k) * (algebraMap ℚ Fld (2 / (a : ℚ))) ^ i := by
    rw [← map_pow, ← map_mul]
    congr 1
    have : (k - i : ℕ) + i = k := by omega
    conv_rhs => rw [← this, pow_add]
    field_simp
    rw [← mul_pow]
    field_simp
    simp
  rw [thetaCoeff_one_eq, thetaCoeff_one_eq, rootVal_one_eq ha0]
  calc rInvPow a (T1 i) * (thetaCoeff a 0 (k - i) * (algebraMap ℚ Fld) (((a : ℚ) / 2) ^ (k - i)))
      = (rInvPow a (T1 i) * thetaCoeff a 0 (k - i)) *
        (algebraMap ℚ Fld) (((a : ℚ) / 2) ^ (k - i)) := by ring
    _ = (thetaCoeff a 0 k * rootVal a k 0 ^ i) *
        ((algebraMap ℚ Fld) (((a : ℚ) / 2) ^ k) * (algebraMap ℚ Fld (2 / (a : ℚ))) ^ i) := by
      rw [h0, hpow]
    _ = _ := by rw [mul_pow]; ring

/-- the tail coefficient `c_k = ∑_i P_i r^{-i(i+1)/2} M_{k-i}` -/
noncomputable def ck (a m : ℕ) (P : Fld[X]) (k : ℕ) : Fld :=
  ∑ i ∈ Finset.range (m + 1), P.coeff i * rInvPow a (T1 i) * Mk a (k - i)

theorem ck_eq (ha : Odd a) {m : ℕ} (P : Fld[X]) (hP : P.natDegree ≤ m) {k : ℕ} (hk : m ≤ k) :
    ck a m P k = thetaCoeff a 0 k * P.eval (rootVal a k 0) -
      mono (bb a) 0 * (thetaCoeff a 1 k * P.eval (rootVal a k 1)) := by
  unfold ck Mk
  have e0 := eval_eq_sum_range' (p := P) (n := m + 1) (by omega) (rootVal a k 0)
  have e1 := eval_eq_sum_range' (p := P) (n := m + 1) (by omega) (rootVal a k 1)
  rw [e0, e1, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hik : i ≤ k := by rw [Finset.mem_range] at hi; omega
  have h0 := theta_shift_zero ha hik
  have h1 := theta_shift_one ha hik
  calc P.coeff i * rInvPow a (T1 i) * (thetaCoeff a 0 (k - i) - mono (bb a) 0 * thetaCoeff a 1 (k - i))
      = P.coeff i * (rInvPow a (T1 i) * thetaCoeff a 0 (k - i)) -
        mono (bb a) 0 * (P.coeff i * (rInvPow a (T1 i) * thetaCoeff a 1 (k - i))) := by ring
    _ = _ := by rw [h0, h1]; ring

theorem eval_Hroot (a h m : ℕ) {k : ℕ} (s : Fin 2) (hk1 : m + 1 ≤ k) (hk2 : k ≤ m + h) :
    (Hpoly a h m).eval (rootVal a k s) = 0 := by
  rw [Hpoly_eq, eval_prod]
  refine Finset.prod_eq_zero (i := (s, k)) ?_ (by simp)
  unfold rootSet
  simp only [Finset.mem_product, Finset.mem_univ, Finset.mem_Icc, true_and]
  omega

/-- the tail lower bound `13k² + 262k - 200 - L (26k + 275)` -/
def nTail (L k : ℕ) : ℤ := 13 * (k : ℤ) ^ 2 + 262 * k - 200 - L * (26 * k + 275)

theorem nTail_mono {L k0 k : ℕ} (hL : L ≤ k0) (hk : k0 ≤ k) : nTail L k0 ≤ nTail L k := by
  unfold nTail
  have h1 : (L : ℤ) ≤ k0 := by exact_mod_cast hL
  have h2 : (k0 : ℤ) ≤ k := by exact_mod_cast hk
  nlinarith


theorem tt_mem_W0 : (tt : Fld) ∈ Wsub 0 := by
  rw [← zpow_one tt, tt_zpow_eq_mono]
  exact mono_mem_Wsub (by unfold B20; simp)

theorem aeval_tt_W (p : ℤ[X]) : (aeval tt p : Fld) ∈ Wsub 0 := by
  rw [aeval_eq_sum_range]
  refine sum_mem fun i _ => ?_
  rw [Algebra.smul_def]
  have h1 : algebraMap ℤ Fld (p.coeff i) ∈ Wsub 0 := by
    have : algebraMap ℤ Fld (p.coeff i) = (p.coeff i) • (1 : Fld) := by simp
    rw [this]
    exact zsmul_mem (Wsub_idx (by simp) Wsub_one) _
  have h2 : tt ^ i ∈ Wsub 0 := by
    have := Wsub_pow tt_mem_W0 i
    rwa [zero_mul] at this
  have := Wsub_mul h1 h2
  rwa [add_zero] at this

theorem liftU_eval_W {U : ℤ[X][X]} {ℓ : ℕ} (hU : U.natDegree ≤ ℓ) {w : ℤ} (hw : 0 ≤ w) {v : Fld}
    (hv : v ∈ Wsub (-w)) : (liftU U).eval v ∈ Wsub (-(ℓ * w)) := by
  unfold liftU
  rw [eval_map, eval₂_eq_sum_range' _ (show U.natDegree < ℓ + 1 by omega)]
  refine sum_mem fun j hj => ?_
  rw [Finset.mem_range] at hj
  have h1 := Wsub_mul (aeval_tt_W (U.coeff j)) (Wsub_pow hv j)
  refine Wsub_anti ?_ h1
  have : (j : ℤ) + 1 ≤ ℓ + 1 := by exact_mod_cast hj
  nlinarith

theorem Heval_W (ha : Odd a) (h m : ℕ) {k : ℕ} (s : Fin 2) (hk : m + h + 1 ≤ k) :
    (Hpoly a h m).eval (rootVal a k s) ∈ Wsub (-(((2 * h : ℕ) : ℤ) * rootW (s, k))) := by
  rw [Hpoly_eq, eval_prod]
  simp only [eval_sub, eval_X, eval_C]
  have := Wsub_prod (rootSet h m) (fun p => rootVal a k s - rootVal a p.2 p.1)
    (fun _ => -rootW (s, k)) (fun p hp => by
      refine sub_mem (rootVal_mem_W ha (s, k)) (Wsub_anti ?_ (rootVal_mem_W ha p))
      unfold rootSet at hp
      simp only [Finset.mem_product, Finset.mem_Icc] at hp
      unfold rootW
      split_ifs <;> dsimp only <;> omega)
  rw [Finset.sum_const, card_rootSet, nsmul_eq_mul] at this
  convert this using 2
  push_cast; ring


theorem Pdeg_le (a h m ℓ : ℕ) (hm : 2 * h + ℓ ≤ m) (U : ℤ[X][X]) (hU : U.natDegree ≤ ℓ) :
    (Hpoly a h m * liftU U).natDegree ≤ m :=
  natDegree_HU_le a h m ℓ (liftU U) ((natDegree_map_le).trans hU) hm

theorem ck_W (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ) (hm : 2 * h + ℓ ≤ m) (U : ℤ[X][X])
    (hU : U.natDegree ≤ ℓ) {k : ℕ} (hk : m + h + 1 ≤ k) :
    ck a m (Hpoly a h m * liftU U) k ∈ Wsub (nTail (2 * h + ℓ) k) := by
  rw [ck_eq ha _ (Pdeg_le a h m ℓ hm U hU) (by omega), eval_mul, eval_mul]
  have hv0 : rootVal a k 0 ∈ Wsub (-rootW (0, k)) := rootVal_mem_W ha (0, k)
  have hv1 : rootVal a k 1 ∈ Wsub (-rootW (1, k)) := rootVal_mem_W ha (1, k)
  have hw0 : (0 : ℤ) ≤ rootW (0, k) := by unfold rootW; dsimp only; split_ifs <;> omega
  have hw1 : (0 : ℤ) ≤ rootW (1, k) := by unfold rootW; dsimp only; split_ifs <;> omega
  have hH0 := Heval_W ha h m (0 : Fin 2) (k := k) hk
  have hH1 := Heval_W ha h m (1 : Fin 2) (k := k) hk
  have hU0 := liftU_eval_W hU hw0 hv0
  have hU1 := liftU_eval_W hU hw1 hv1
  have hk' : 2 * h + ℓ ≤ k := by omega
  have hkz : ((2 * h + ℓ : ℕ) : ℤ) ≤ k := by exact_mod_cast hk'
  refine sub_mem ?_ ?_
  · have := Wsub_mul (theta0_ord ha k) (Wsub_mul hH0 hU0)
    refine Wsub_anti ?_ this
    unfold nTail rootW
    simp only [Fin.isValue, if_true]
    push_cast at hkz ⊢
    nlinarith
  · have := Wsub_mul (btheta1_ord ha k) (Wsub_mul hH1 hU1)
    rw [← mul_assoc]
    refine Wsub_anti ?_ this
    unfold nTail rootW
    simp only [Fin.isValue, if_neg (by decide : ¬ ((1 : Fin 2) = 0))]
    push_cast
    nlinarith

end Collatz.L3663
