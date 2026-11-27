/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Rows.lean -- the inputs
`v^j`: `A_j`, `C_j`, their 2-adic lower bounds, the `a`-adic exponent
arithmetic, and the leading `a`-adic terms `a^(alpha_j)(t^(-26 alpha_j) + a S)`
of `A_j` and `a^(beta_j)(eta t^(gamma_j)(1 - t^(-6)) + a S)` of `C_j`.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Roots

namespace Collatz.L3663

open Polynomial

variable {a : ℕ}

def T1 (i : ℕ) : ℕ := i * (i + 1) / 2

def T0 (n : ℕ) : ℕ := n * (n - 1) / 2

theorem two_T1 (i : ℕ) : 2 * T1 i = i * (i + 1) := by
  have : Even (i * (i + 1)) := Nat.even_mul_succ_self i
  obtain ⟨r, hr⟩ := this
  unfold T1; omega

theorem two_T0 (n : ℕ) : 2 * T0 n = n * (n - 1) := tri_two_mul n

/-- `A` as a sum over `range (m+1)`. -/
noncomputable def Am (a h m : ℕ) (U : Fld[X]) : Fld :=
  ∑ i ∈ Finset.range (m + 1), (Hpoly a h m * U).coeff i * rInvPow a (T1 i)

theorem AU_eq_Am (a h m : ℕ) (U : Fld[X]) (hd : (Hpoly a h m * U).natDegree ≤ m) :
    AU a h m U = Am a h m U := by
  unfold AU Am
  refine Finset.sum_subset ?_ ?_
  · intro i hi; simp only [Finset.mem_range] at hi ⊢; omega
  · intro i _ hi
    simp only [Finset.mem_range] at hi
    rw [coeff_eq_zero_of_natDegree_lt (by omega), zero_mul]

theorem natDegree_HU_le (a h m ℓ : ℕ) (U : Fld[X]) (hU : U.natDegree ≤ ℓ) (hm : 2 * h + ℓ ≤ m) :
    (Hpoly a h m * U).natDegree ≤ m := by
  refine le_trans natDegree_mul_le ?_
  have : (Hpoly a h m).natDegree = 2 * h := by
    rw [Hpoly_eq]; simp [card_rootSet]
  omega

theorem Am_add (a h m : ℕ) (U V : Fld[X]) : Am a h m (U + V) = Am a h m U + Am a h m V := by
  unfold Am
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [mul_add, coeff_add]; ring

theorem Am_Cmul (a h m : ℕ) (c : Fld) (U : Fld[X]) : Am a h m (C c * U) = c * Am a h m U := by
  unfold Am
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [mul_left_comm, coeff_C_mul]; ring

theorem BU_add (a h m : ℕ) (s : Fin 2) (U V : Fld[X]) :
    BU a h m s (U + V) = BU a h m s U + BU a h m s V := by
  unfold BU
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [mul_add, coeff_add]; ring

theorem BU_Cmul (a h m : ℕ) (s : Fin 2) (c : Fld) (U : Fld[X]) :
    BU a h m s (C c * U) = c * BU a h m s U := by
  unfold BU
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [mul_left_comm, coeff_C_mul]; ring

/-- `C_U` with `A` as a sum over `range (m+1)`. -/
noncomputable def Cm (a : ℕ) (η : ℤ) (h m : ℕ) (U : Fld[X]) : Fld :=
  algebraMap ℚ Fld ((η : ℚ) / (a : ℚ) ^ 10) *
    (BU a h m 0 U - algebraMap ℚ Fld (bb a) * BU a h m 1 U +
      algebraMap ℚ Fld (bb a) * Am a h m U)

theorem CU_eq_Cm (a : ℕ) (η : ℤ) (h m : ℕ) (U : Fld[X]) (hd : (Hpoly a h m * U).natDegree ≤ m) :
    CU a η h m U = Cm a η h m U := by
  unfold CU Cm; rw [AU_eq_Am a h m U hd]; rfl

theorem Cm_add (a : ℕ) (η : ℤ) (h m : ℕ) (U V : Fld[X]) :
    Cm a η h m (U + V) = Cm a η h m U + Cm a η h m V := by
  unfold Cm; rw [BU_add, BU_add, Am_add]; ring

theorem Cm_Cmul (a : ℕ) (η : ℤ) (h m : ℕ) (c : Fld) (U : Fld[X]) :
    Cm a η h m (C c * U) = c * Cm a η h m U := by
  unfold Cm; rw [BU_Cmul, BU_Cmul, Am_Cmul]; ring

/-- the `j`-th generator `v^j` -/
noncomputable def Tj (a h m j i : ℕ) : Fld := (Hpoly a h m * X ^ j).coeff i * rInvPow a (T1 i)

theorem Tj_lt (a h m : ℕ) {j i : ℕ} (hij : i < j) : Tj a h m j i = 0 := by
  unfold Tj; rw [coeff_mul_X_pow', if_neg (by omega), zero_mul]

theorem Tj_ge (a h m : ℕ) {j i : ℕ} (hij : j ≤ i) :
    Tj a h m j i = (Hpoly a h m).coeff (i - j) * rInvPow a (T1 i) := by
  unfold Tj; rw [coeff_mul_X_pow', if_pos hij]

theorem Tj_gt (a h m : ℕ) {j i : ℕ} (hij : 2 * h + j < i) : Tj a h m j i = 0 := by
  rw [Tj_ge a h m (by omega)]
  have : (Hpoly a h m).natDegree = 2 * h := by rw [Hpoly_eq]; simp [card_rootSet]
  rw [coeff_eq_zero_of_natDegree_lt (by omega), zero_mul]

noncomputable def Aj (a h m j : ℕ) : Fld := Am a h m (X ^ j)

theorem Aj_eq (a h m j : ℕ) : Aj a h m j = ∑ i ∈ Finset.range (m + 1), Tj a h m j i := rfl


theorem two_T1_int (i : ℕ) : 2 * (T1 i : ℤ) = i * (i + 1) := by exact_mod_cast two_T1 i

theorem two_T0_int (n : ℕ) : 2 * (T0 n : ℤ) = n * (n - 1) := by
  cases n with
  | zero => simp [T0]
  | succ n =>
    have := two_T0 (n + 1)
    simp only [Nat.add_sub_cancel] at this
    push_cast
    have h2 : ((2 * T0 (n + 1) : ℕ) : ℤ) = (((n + 1) * n : ℕ) : ℤ) := by rw [this]
    push_cast at h2
    linarith

/-- `W` sum of the roots: `52hm + 26h² + 596h`. -/
def Wsum (h m : ℕ) : ℤ := 52 * h * m + 26 * h ^ 2 + 596 * h

def uW (m : ℕ) : ℤ := 26 * ((m : ℤ) + 1) + 275

/-- the 2-adic order `-Wsum - 13 j (j+1)` of `A_j` -/
def nj (h m j : ℕ) : ℤ := -Wsum h m - 13 * j * (j + 1)

theorem rInvPow_W (ha : Odd a) (p : ℕ) : rInvPow a p ∈ Wsub (-26 * p) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  rw [rInvPow_eq ha0]
  exact mono_mem_Wsub (by simpa using B20_odd_pow ha p (le_refl 0))

theorem Tj_W (ha : Odd a) (h m : ℕ) {j i : ℕ} (hji : j ≤ i) :
    Tj a h m j i ∈ Wsub (-Wsum h m + ((i : ℤ) - j) * uW m - 13 * i * (i + 1)) := by
  rw [Tj_ge a h m hji]
  refine Wsub_idx ?_ (Wsub_mul (Hcoeff_W ha h m (i - j)) (rInvPow_W ha (T1 i)))
  have h1 := two_T1_int i
  have h2 : ((i - j : ℕ) : ℤ) = (i : ℤ) - j := by omega
  rw [h2]; unfold Wsum uW at *; push_cast; nlinarith

theorem Tj_W_ge (ha : Odd a) (h m : ℕ) {j i : ℕ} (hji : j ≤ i) (him : i ≤ m) :
    Tj a h m j i ∈ Wsub (nj h m j) := by
  refine Wsub_anti ?_ (Tj_W ha h m hji)
  unfold nj uW
  obtain ⟨c, rfl⟩ : ∃ c, i = j + c := ⟨i - j, by omega⟩
  push_cast
  nlinarith [Nat.zero_le c, Nat.zero_le j]

theorem Tj_W_strict (ha : Odd a) (h m : ℕ) {j i : ℕ} (hji : j < i) (him : i ≤ m) :
    Tj a h m j i ∈ Wsub (nj h m j + 1) := by
  refine Wsub_anti ?_ (Tj_W ha h m hji.le)
  unfold nj uW
  obtain ⟨c, rfl⟩ : ∃ c, i = j + (c + 1) := ⟨i - j - 1, by omega⟩
  have hc : c + 1 + j ≤ m := by omega
  push_cast
  nlinarith [Nat.zero_le c, Nat.zero_le j]


theorem sum_N0 (h m : ℕ) :
    ∑ p ∈ rootSet h m, (26 * (p.2 : ℤ) + 295) = Wsum h m + 20 * h := by
  unfold rootSet Wsum
  rw [Finset.sum_product, Fin.sum_univ_two]
  rw [sum_Icc_range (fun k => 26 * (k : ℤ) + 295)]
  have e0 := sum_range_lin (26 * (m + 1) + 295) 26 h
  have c0 : ∑ i ∈ Finset.range h, (26 * ((m + 1 + i : ℕ) : ℤ) + 295) =
      ∑ i ∈ Finset.range h, ((26 * (m + 1) + 295 : ℤ) + 26 * (i : ℤ)) :=
    Finset.sum_congr rfl fun i _ => by push_cast; ring
  rw [c0]
  nlinarith

theorem Tj_exact (ha : Odd a) (h m j : ℕ) :
    Tj a h m j j = mono ((∏ p ∈ rootSet h m, rootCoef a p) * (a : ℚ) ^ (T1 j))
      (-(Wsum h m + 20 * h) - 26 * T1 j) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  rw [Tj_ge a h m le_rfl, Nat.sub_self, Hcoeff_zero ha, rInvPow_eq ha0, mono_mul, sum_N0]
  congr 1

theorem Aj_split (ha : Odd a) (h m j : ℕ) (hjm : j ≤ m) :
    ∃ R ∈ Wsub (nj h m j + 1), Aj a h m j = Tj a h m j j + R := by
  refine ⟨∑ i ∈ (Finset.range (m + 1)).erase j, Tj a h m j i, ?_, ?_⟩
  · refine sum_mem fun i hi => ?_
    rw [Finset.mem_erase, Finset.mem_range] at hi
    rcases lt_or_gt_of_ne hi.1 with hlt | hgt
    · rw [Tj_lt a h m hlt]; exact zero_mem _
    · exact Tj_W_strict ha h m hgt (by omega)
  · rw [Aj_eq, Finset.add_sum_erase _ _ (Finset.mem_range.2 (by omega))]

theorem Aj_W (ha : Odd a) (h m j : ℕ) (hjm : j ≤ m) : Aj a h m j ∈ Wsub (nj h m j) := by
  obtain ⟨R, hR, hA⟩ := Aj_split ha h m j hjm
  rw [hA]
  exact add_mem (Tj_W_ge ha h m le_rfl hjm) (Wsub_anti (by omega) hR)

theorem padicNorm_odd_pow_inv {a : ℕ} (ha : Odd a) (n : ℕ) : padicNorm 2 (((a : ℚ) ^ n)⁻¹) = 1 := by
  rw [← one_div, padicNorm.div, padicNorm.one, padicNorm_odd_pow ha, div_one]

theorem padicNorm_a2 {a : ℕ} (ha : Odd a) (k : ℕ) : padicNorm 2 (((a : ℚ) / 2) ^ k) = 2 ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, padicNorm.mul, ih, padicNorm.div, padicNorm_two, pow_succ]
    have := padicNorm_odd_pow ha 1
    rw [pow_one] at this
    rw [this]; simp

theorem B20_of_norm (c : ℚ) (k : ℤ) (hn : padicNorm 2 c = (2 : ℚ) ^ k) (e : ℤ) (he : 20 * k ≤ e) :
    B20 c e := by
  unfold B20
  rw [hn, ← zpow_natCast, ← zpow_mul]
  exact zpow_le_zpow_right₀ (by norm_num) (by push_cast; omega)

theorem theta0_W (ha : Odd a) (n : ℕ) : thetaCoeff a 0 n ∈ Wsub 0 := by
  rw [thetaCoeff_zero]
  refine mono_mem_Wsub (B20_of_norm _ 0 (by simpa using padicNorm_odd_pow_inv ha _) _ ?_)
  have := Int.natCast_nonneg (26 * (n * (n - 1) / 2) + 295 * n)
  linarith

theorem btheta1_W (ha : Odd a) (n : ℕ) :
    mono (bb a) 0 * thetaCoeff a 1 (n + 1) ∈ Wsub 0 := by
  rw [thetaCoeff_one, mono_mul]
  refine mono_mem_Wsub (B20_of_norm _ (((10 + (n + 1) : ℕ)) : ℤ) ?_ _ ?_)
  · rw [padicNorm.mul, padicNorm.mul, padicNorm_odd_pow_inv ha]
    unfold bb
    rw [padicNorm_a2 ha, padicNorm_a2 ha, one_mul, ← pow_add]
    exact (zpow_natCast _ _).symm
  · have : (20 : ℤ) * ((10 + (n + 1) : ℕ) : ℤ) ≤
        ((26 * ((n + 1) * (n + 1 - 1) / 2) + 295 * (n + 1) : ℕ) : ℤ) := by
      exact_mod_cast (by omega : 20 * (10 + (n + 1)) ≤ 26 * ((n + 1) * (n + 1 - 1) / 2) + 295 * (n + 1))
    simpa using this

/-- the inner bracket of `C` -/
noncomputable def Phi (a h m i : ℕ) : Fld :=
  ∑ n ∈ Finset.range (m + 1 - i), thetaCoeff a 0 n -
    mono (bb a) 0 * ∑ n ∈ Finset.range (m - i), thetaCoeff a 1 (n + 1)

theorem Phi_W (ha : Odd a) (h m i : ℕ) : Phi a h m i ∈ Wsub 0 := by
  unfold Phi
  refine sub_mem (sum_mem fun n _ => theta0_W ha n) ?_
  rw [Finset.mul_sum]
  exact sum_mem fun n _ => btheta1_W ha n

theorem thetaCoeff_one_zero (a : ℕ) : thetaCoeff a 1 0 = 1 := by simp [thetaCoeff]

theorem BAC_eq (a h m j : ℕ) :
    BU a h m 0 (X ^ j) - algebraMap ℚ Fld (bb a) * BU a h m 1 (X ^ j) +
      algebraMap ℚ Fld (bb a) * Aj a h m j =
    ∑ i ∈ Finset.range (m + 1), Tj a h m j i * Phi a h m i := by
  unfold BU
  rw [Aj_eq, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ m := by simpa [Nat.lt_succ_iff] using hi
  have e : m + 1 - i = (m - i) + 1 := by omega
  unfold Phi
  rw [e, Finset.sum_range_succ' (fun n => thetaCoeff a 1 n), thetaCoeff_one_zero]
  unfold Tj T1
  rw [mono_zero_exp]
  ring


theorem Cm_Xj (a : ℕ) (η : ℤ) (h m j : ℕ) :
    Cm a η h m (X ^ j) = mono ((η : ℚ) / (a : ℚ) ^ 10) 0 *
      ∑ i ∈ Finset.range (m + 1), Tj a h m j i * Phi a h m i := by
  unfold Cm
  have h1 := BAC_eq a h m j
  unfold Aj at h1
  rw [h1, mono_zero_exp]

theorem etaC_W (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) :
    mono ((η : ℚ) / (a : ℚ) ^ 10) 0 ∈ Wsub 0 := by
  refine mono_mem_Wsub (B20_of_norm _ 0 ?_ _ (by norm_num))
  rw [padicNorm.div, zpow_zero]
  have : padicNorm 2 (η : ℚ) = 1 := by
    rcases hη with rfl | rfl <;> simp
  rw [this, padicNorm_odd_pow ha]; simp

theorem Cm_Xj_W (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) (h m j : ℕ) :
    Cm a η h m (X ^ j) ∈ Wsub (nj h m j) := by
  rw [Cm_Xj]
  have hsum : ∑ i ∈ Finset.range (m + 1), Tj a h m j i * Phi a h m i ∈ Wsub (nj h m j) := by
    refine sum_mem fun i hi => ?_
    have hi' : i ≤ m := by simpa [Nat.lt_succ_iff] using hi
    rcases lt_or_ge i j with hlt | hge
    · rw [Tj_lt a h m hlt, zero_mul]; exact zero_mem _
    · have := Wsub_mul (Tj_W_ge ha h m hge hi') (Phi_W ha h m i)
      rwa [add_zero] at this
  have := Wsub_mul (etaC_W ha hη) hsum
  rwa [zero_add] at this

/-! Exponent arithmetic. -/

theorem two_half (m : ℕ) : 2 * (m * (m + 21) / 2) = m * (m + 21) := by
  obtain ⟨r, hr⟩ := Nat.even_mul_succ_self m
  have e : m * (m + 21) = m * (m + 1) + 20 * m := by ring
  omega


/-- the minimal `a`-exponent `L (m+11) - m(m+21)/2`, `L = 2h + j` -/
def Emin (h m j : ℕ) : ℤ := ((2 * h + j : ℕ) : ℤ) * ((m : ℤ) + 11) - ((m * (m + 21) / 2 : ℕ) : ℤ)

/-- the `a`-exponent of `T_i`: `(L - i)(m+11) + i(i+1)/2`, plus one off the two top terms -/
def expT (h m j i : ℕ) : ℤ :=
  ((2 * h + j - i : ℕ) : ℤ) * ((m : ℤ) + 11) + (T1 i : ℤ) + (if i + 1 < 2 * h + j then 1 else 0)

theorem T0_mono {n n' : ℕ} (hn : n ≤ n') : T0 n ≤ T0 n' := by
  unfold T0
  exact Nat.div_le_div_right (Nat.mul_le_mul hn (Nat.sub_le_sub_right hn 1))

theorem crude_eq (h m j i : ℕ) (hL : 2 * h + j ≤ m) (hiL : i ≤ 2 * h + j) :
    ((2 * h + j - i : ℕ) : ℤ) * ((m : ℤ) + 11) + (T1 i : ℤ) - (T0 (m - i) : ℤ) -
      11 * ((m - i : ℕ) : ℤ) = Emin h m j := by
  have e1 := two_T1_int i
  have e2 := two_T0_int (m - i)
  have e3 : (2 * ((m * (m + 21) / 2 : ℕ) : ℤ)) = (m : ℤ) * (m + 21) := by
    exact_mod_cast two_half m
  have c1 : ((m - i : ℕ) : ℤ) = (m : ℤ) - i := by omega
  have c2 : ((2 * h + j - i : ℕ) : ℤ) = ((2 * h + j : ℕ) : ℤ) - i := by omega
  rw [c1] at e2 ⊢
  rw [c2]
  unfold Emin
  nlinarith

theorem pair_diff (h m j i n : ℕ) (hL : 2 * h + j ≤ m) (hiL : i ≤ 2 * h + j) (hn : i + n ≤ m) :
    expT h m j i - (T0 n : ℤ) - 11 * (n : ℤ) = Emin h m j +
      (if i + 1 < 2 * h + j then 1 else 0) + ((T0 (m - i) : ℤ) - T0 n) + 11 * (((m - i : ℕ) : ℤ) - n) := by
  have := crude_eq h m j i hL hiL
  unfold expT
  linarith

theorem pair_lower (h m j i n : ℕ) (hL : 2 * h + j ≤ m) (hiL : i ≤ 2 * h + j) (hn : i + n ≤ m) :
    Emin h m j ≤ expT h m j i - (T0 n : ℤ) - 11 * (n : ℤ) := by
  rw [pair_diff h m j i n hL hiL hn]
  have h1 : (T0 n : ℤ) ≤ T0 (m - i) := by exact_mod_cast T0_mono (by omega)
  have h2 : (n : ℤ) ≤ ((m - i : ℕ) : ℤ) := by exact_mod_cast (by omega : n ≤ m - i)
  split_ifs <;> linarith

theorem pair_strict (h m j i n : ℕ) (hL : 2 * h + j ≤ m) (hiL : i ≤ 2 * h + j) (hn : i + n ≤ m)
    (hne1 : ¬(i = 2 * h + j ∧ n = m - (2 * h + j)))
    (hne2 : ¬(i + 1 = 2 * h + j ∧ n = m - (2 * h + j) + 1)) :
    Emin h m j + 1 ≤ expT h m j i - (T0 n : ℤ) - 11 * (n : ℤ) := by
  rw [pair_diff h m j i n hL hiL hn]
  have h1 : (T0 n : ℤ) ≤ T0 (m - i) := by exact_mod_cast T0_mono (by omega)
  have h2 : (n : ℤ) ≤ ((m - i : ℕ) : ℤ) := by exact_mod_cast (by omega : n ≤ m - i)
  by_cases hlt : n < m - i
  · have h3 : (n : ℤ) + 1 ≤ ((m - i : ℕ) : ℤ) := by exact_mod_cast hlt
    split_ifs <;> linarith
  · have hn' : n = m - i := by omega
    by_cases hb : i + 1 < 2 * h + j
    · rw [if_pos hb]; subst hn'; linarith
    · exfalso
      rcases (by omega : i = 2 * h + j ∨ i + 1 = 2 * h + j) with hi | hi
      · exact hne1 ⟨hi, by omega⟩
      · exact hne2 ⟨hi, by omega⟩

theorem pair_eq_top (h m j : ℕ) (hL : 2 * h + j ≤ m) :
    expT h m j (2 * h + j) - (T0 (m - (2 * h + j)) : ℤ) - 11 * ((m - (2 * h + j) : ℕ) : ℤ) =
      Emin h m j := by
  rw [pair_diff h m j (2 * h + j) _ hL le_rfl (by omega)]
  simp

theorem pair_eq_pred (h m j : ℕ) (hL : 2 * h + j ≤ m) (hj : 1 ≤ 2 * h + j) :
    expT h m j (2 * h + j - 1) - (T0 (m - (2 * h + j) + 1) : ℤ) -
      11 * ((m - (2 * h + j) + 1 : ℕ) : ℤ) = Emin h m j := by
  rw [pair_diff h m j (2 * h + j - 1) _ hL (by omega) (by omega)]
  have e : m - (2 * h + j - 1) = m - (2 * h + j) + 1 := by omega
  rw [e, if_neg (by omega)]
  simp


theorem DyQ_one : DyQ 1 := ⟨1, 0, by simp⟩

theorem DyQ_two : DyQ 2 := ⟨2, 0, by simp⟩

theorem rInvPow_InA (ha : Odd a) (p : ℕ) : InA a (p : ℤ) (rInvPow a p) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  rw [rInvPow_eq ha0]
  have := InA_mono (a := a) ha0 (e := (p : ℤ)) (c := 1) DyQ_one (-(26 * (p : ℤ)))
  rwa [zpow_natCast, mul_one] at this

theorem Tj_InA (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (m j i : ℕ) :
    InA a (expT h m j i) (Tj a h m j i) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  by_cases h1 : i < j
  · rw [Tj_lt a h m h1]; exact InA_zero ha0 _
  by_cases h2 : 2 * h + j < i
  · rw [Tj_gt a h m h2]; exact InA_zero ha0 _
  rw [Tj_ge a h m (by omega)]
  have hr := rInvPow_InA ha (T1 i)
  by_cases h3 : i = 2 * h + j
  · have e : i - j = 2 * h := by omega
    rw [e, Hcoeff_top hh m]
    refine InA_idx ?_ (InA_mul ha0 (InA_of_Ssub Ssub_one) hr)
    unfold expT; rw [if_neg (by omega), h3, Nat.sub_self]; push_cast; ring
  by_cases h4 : i + 1 = 2 * h + j
  · have e : i - j = 2 * h - 1 := by omega
    rw [e]
    obtain ⟨y, hy, hc⟩ := Hcoeff_pred ha0 hh m
    rw [hc]
    refine InA_idx ?_ (InA_mul ha0 (InA_add (InA_neg (star_InA ha0 m))
      (InA_mono_exp ha0 (by omega) hy)) hr)
    unfold expT; rw [if_neg (by omega)]
    have e2 : 2 * h + j - i = 1 := by omega
    rw [e2]; push_cast; ring
  · have e : i - j + 2 ≤ 2 * h := by omega
    refine InA_idx ?_ (InA_mul ha0 (Hcoeff_low ha0 hh m (i - j) e) hr)
    unfold expT; rw [if_pos (by omega)]
    have e2 : 2 * h - (i - j) = 2 * h + j - i := by omega
    rw [e2]; push_cast; ring

theorem theta0_InA (ha : Odd a) (n : ℕ) :
    InA a (-((T0 n + 11 * n : ℕ) : ℤ)) (thetaCoeff a 0 n) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  rw [thetaCoeff_zero]
  have := InA_mono (a := a) ha0 (e := -((T0 n + 11 * n : ℕ) : ℤ)) (c := 1) DyQ_one
    ((26 * (n * (n - 1) / 2 : ℕ) + 295 * n : ℕ) : ℤ)
  rwa [zpow_neg, zpow_natCast, mul_one] at this

theorem btheta1_InA (ha : Odd a) (n : ℕ) :
    InA a (-((T0 (n + 1) + 11 * (n + 1) : ℕ) : ℤ) + 10 + ((n : ℤ) + 1))
      (mono (bb a) 0 * thetaCoeff a 1 (n + 1)) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha0
  rw [thetaCoeff_one, mono_mul, zero_add]
  have := InA_mono (a := a) ha0 (e := -((T0 (n + 1) + 11 * (n + 1) : ℕ) : ℤ) + 10 + ((n : ℤ) + 1))
    (c := ((1 : ℚ) / 2) ^ (10 + (n + 1))) ⟨1, 10 + (n + 1), by simp⟩
    ((26 * ((n + 1) * (n + 1 - 1) / 2 : ℕ) + 295 * (n + 1) : ℕ) : ℤ)
  convert this using 2
  have hz : (a : ℚ) ^ (-((T0 (n + 1) + 11 * (n + 1) : ℕ) : ℤ) + 10 + ((n : ℤ) + 1)) =
      ((a : ℚ) ^ 10 * (a : ℚ) ^ (n + 1)) / (a : ℚ) ^ (T0 (n + 1) + 11 * (n + 1)) := by
    rw [zpow_add₀ ha', zpow_add₀ ha', zpow_neg, zpow_natCast]
    simp only [zpow_ofNat, zpow_add₀ ha', zpow_one, zpow_natCast]
    field_simp
    ring
  rw [hz]
  unfold bb T0
  field_simp
  rw [pow_add (1 / 2 : ℚ), div_pow, one_div, inv_pow, inv_pow]
  field_simp


theorem sum_split (ha0 : a ≠ 0) {ι : Type*} [DecidableEq ι] (s : Finset ι) (f : ι → Fld) (x0 : ι)
    (hx0 : x0 ∈ s) (e : ℤ) (h : ∀ x ∈ s, x ≠ x0 → InA a e (f x)) :
    ∃ r, InA a e r ∧ ∑ x ∈ s, f x = f x0 + r := by
  refine ⟨∑ x ∈ s.erase x0, f x, ?_, (Finset.add_sum_erase s f hx0).symm⟩
  exact InA_sum ha0 _ _ _ fun x hx => h x (Finset.mem_of_mem_erase hx) (Finset.ne_of_mem_erase hx)

theorem Tj_zero_or (a h m j i : ℕ) : Tj a h m j i = 0 ∨ (j ≤ i ∧ i ≤ 2 * h + j) := by
  by_cases h1 : i < j
  · left; exact Tj_lt a h m h1
  by_cases h2 : 2 * h + j < i
  · left; exact Tj_gt a h m h2
  right; omega

theorem term_InA (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (m j : ℕ) (hL : 2 * h + j ≤ m) (i n : ℕ)
    (hin : i + n ≤ m) (hne1 : ¬(i = 2 * h + j ∧ n = m - (2 * h + j)))
    (hne2 : ¬(i + 1 = 2 * h + j ∧ n = m - (2 * h + j) + 1)) :
    InA a (Emin h m j + 1) (Tj a h m j i * thetaCoeff a 0 n) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  rcases Tj_zero_or a h m j i with h0 | ⟨h1, h2⟩
  · rw [h0, zero_mul]; exact InA_zero ha0 _
  · refine InA_mono_exp ha0 ?_ (InA_mul ha0 (Tj_InA ha hh m j i) (theta0_InA ha n))
    have := pair_strict h m j i n hL h2 hin hne1 hne2
    push_cast
    linarith

theorem Tj_top (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (m j : ℕ) :
    Tj a h m j (2 * h + j) = rInvPow a (T1 (2 * h + j)) := by
  rw [Tj_ge a h m (by omega), show 2 * h + j - j = 2 * h by omega, Hcoeff_top hh m, one_mul]

theorem Aj_lead (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (m j : ℕ) (hL : 2 * h + j ≤ m) :
    LeadA a (T1 (2 * h + j) : ℤ) (tt ^ (-(26 * (T1 (2 * h + j) : ℤ)))) (Aj a h m j) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  obtain ⟨r, hr, hsum⟩ := sum_split ha0 (Finset.range (m + 1)) (Tj a h m j) (2 * h + j)
    (Finset.mem_range.2 (by omega)) ((T1 (2 * h + j) : ℤ) + 1) (by
      intro i hi hne
      rw [Finset.mem_range] at hi
      rcases Tj_zero_or a h m j i with h0 | ⟨h1, h2⟩
      · rw [h0]; exact InA_zero ha0 _
      · refine InA_mono_exp ha0 ?_ (Tj_InA ha hh m j i)
        have h3 : i + 1 ≤ 2 * h + j := by omega
        have e1 := two_T1_int i
        have e2 := two_T1_int (2 * h + j)
        unfold expT
        have c2 : ((2 * h + j - i : ℕ) : ℤ) = ((2 * h + j : ℕ) : ℤ) - i := by omega
        rw [c2]
        have hm : ((2 * h + j : ℕ) : ℤ) ≤ m := by exact_mod_cast hL
        have hi' : (i : ℤ) + 1 ≤ ((2 * h + j : ℕ) : ℤ) := by exact_mod_cast h3
        have hi0 : (0 : ℤ) ≤ i := by positivity
        split_ifs <;> nlinarith)
  have hmain := LeadA_of (a := a) (e := (T1 (2 * h + j) : ℤ)) ha0
    (tt_zpow_mem_Ssub (-(26 * (T1 (2 * h + j) : ℤ)))) hr
  rw [Aj_eq, hsum, Tj_top ha hh m j, rInvPow_eq ha0]
  convert hmain using 1
  rw [tt_zpow_eq_mono, mono_zero_exp, ← mono_zero_exp, mono_mul]
  simp


theorem T1_succ (n : ℕ) : T1 (n + 1) = T1 n + (n + 1) := by
  have h1 := two_T1_int (n + 1)
  have h2 := two_T1_int n
  have : (T1 (n + 1) : ℤ) = T1 n + (n + 1) := by push_cast at h1 h2; nlinarith
  exact_mod_cast this

theorem T0_succ (n : ℕ) : T0 (n + 1) = T0 n + n := by
  have h1 := two_T0_int (n + 1)
  have h2 := two_T0_int n
  have : (T0 (n + 1) : ℤ) = T0 n + n := by push_cast at h1 h2; nlinarith
  exact_mod_cast this

/-- the exponent of the leading `t`-monomial -/
def gam (h m j : ℕ) : ℤ :=
  -26 * (T1 (2 * h + j) : ℤ) + 26 * (T0 (m - (2 * h + j)) : ℤ) +
    295 * ((m - (2 * h + j) : ℕ) : ℤ)

theorem Emin_top (h m j : ℕ) (hL : 2 * h + j ≤ m) :
    Emin h m j = (T1 (2 * h + j) : ℤ) - (T0 (m - (2 * h + j)) : ℤ) -
      11 * ((m - (2 * h + j) : ℕ) : ℤ) := by
  have := pair_eq_top h m j hL
  unfold expT at this
  simp at this
  linarith

theorem Emin_pred (h m j : ℕ) (hL : 2 * h + j ≤ m) (hj : 1 ≤ 2 * h + j) :
    Emin h m j = ((m : ℤ) + 11) + (T1 (2 * h + j - 1) : ℤ) - (T0 (m - (2 * h + j) + 1) : ℤ) -
      11 * ((m - (2 * h + j) + 1 : ℕ) : ℤ) := by
  have := pair_eq_pred h m j hL hj
  unfold expT at this
  have e : 2 * h + j - (2 * h + j - 1) = 1 := by omega
  rw [e, if_neg (by omega)] at this
  push_cast at this ⊢
  linarith

theorem main1 (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (m j : ℕ) (hL : 2 * h + j ≤ m) :
    Tj a h m j (2 * h + j) * thetaCoeff a 0 (m - (2 * h + j)) =
      mono ((a : ℚ) ^ (Emin h m j)) (gam h m j) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha0
  rw [Tj_top ha hh m j, rInvPow_eq ha0, thetaCoeff_zero, mono_mul]
  congr 1
  · rw [Emin_top h m j hL]
    have : (T1 (2 * h + j) : ℤ) - (T0 (m - (2 * h + j)) : ℤ) - 11 * ((m - (2 * h + j) : ℕ) : ℤ) =
        (T1 (2 * h + j) : ℤ) - ((T0 (m - (2 * h + j)) + 11 * (m - (2 * h + j)) : ℕ) : ℤ) := by
      push_cast; ring
    rw [this, zpow_sub₀ ha', zpow_natCast, zpow_natCast]
    rw [div_eq_mul_inv]
    rfl
  · rw [show (26 * ((m - (2 * h + j)) * (m - (2 * h + j) - 1) / 2) + 295 * (m - (2 * h + j))) =
        26 * T0 (m - (2 * h + j)) + 295 * (m - (2 * h + j)) from rfl]
    unfold gam; push_cast; ring


theorem thetaCoeff_zero' (a n : ℕ) :
    thetaCoeff a 0 n = mono (((a : ℚ) ^ (T0 n + 11 * n))⁻¹) ((26 * T0 n + 295 * n : ℕ)) :=
  thetaCoeff_zero n

theorem main2 (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (m j : ℕ) (hL : 2 * h + j ≤ m) :
    ∃ y', InA a (Emin h m j + 1) y' ∧
      Tj a h m j (2 * h + j - 1) * thetaCoeff a 0 (m - (2 * h + j) + 1) =
        mono (-((a : ℚ) ^ (Emin h m j))) (gam h m j - 6) + y' := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha0
  obtain ⟨y, hy, hc⟩ := Hcoeff_pred ha0 hh m
  rw [Tj_ge a h m (by omega), show 2 * h + j - 1 - j = 2 * h - 1 by omega, hc]
  refine ⟨y * rInvPow a (T1 (2 * h + j - 1)) * thetaCoeff a 0 (m - (2 * h + j) + 1), ?_, ?_⟩
  · have := InA_mul ha0 (InA_mul ha0 hy (rInvPow_InA ha (T1 (2 * h + j - 1))))
      (theta0_InA ha (m - (2 * h + j) + 1))
    refine InA_mono_exp ha0 ?_ this
    rw [Emin_pred h m j hL (by omega)]
    push_cast
    linarith
  · rw [add_mul, add_mul, rootVal_one ha0, rInvPow_eq ha0, thetaCoeff_zero', mono_neg]
    refine (add_left_inj _).mpr ?_
    rw [mono_mul, mono_mul]
    have e1 : gam h m j - 6 = (gam h m j - 26) + 20 * 1 := by ring
    rw [e1, mono_shift]
    congr 1
    · rw [Emin_pred h m j hL (by omega)]
      have : ((m : ℤ) + 11) + (T1 (2 * h + j - 1) : ℤ) - (T0 (m - (2 * h + j) + 1) : ℤ) -
          11 * ((m - (2 * h + j) + 1 : ℕ) : ℤ) =
          ((m + 11 + T1 (2 * h + j - 1) : ℕ) : ℤ) -
            ((T0 (m - (2 * h + j) + 1) + 11 * (m - (2 * h + j) + 1) : ℕ) : ℤ) := by
        push_cast; ring
      rw [this, zpow_sub₀ ha', zpow_natCast, zpow_natCast]
      rw [div_eq_mul_inv]
      simp only [zpow_one]
      rw [pow_add, pow_add]
      ring
    · have t1 : T1 (2 * h + j) = T1 (2 * h + j - 1) + (2 * h + j) := by
        have := T1_succ (2 * h + j - 1)
        rw [show 2 * h + j - 1 + 1 = 2 * h + j by omega] at this
        rw [this]
      have t0 := T0_succ (m - (2 * h + j))
      unfold gam
      rw [t1]
      push_cast [t0]
      have : ((m - (2 * h + j) : ℕ) : ℤ) = m - (2 * h + j : ℕ) := by
        push_cast; omega
      push_cast at this ⊢
      nlinarith


noncomputable def P0 (a h m j : ℕ) : Fld :=
  ∑ i ∈ Finset.range (m + 1), Tj a h m j i * ∑ n ∈ Finset.range (m + 1 - i), thetaCoeff a 0 n

noncomputable def P1 (a h m j : ℕ) : Fld :=
  ∑ i ∈ Finset.range (m + 1), Tj a h m j i *
    (mono (bb a) 0 * ∑ n ∈ Finset.range (m - i), thetaCoeff a 1 (n + 1))

theorem sum_Phi (a h m j : ℕ) :
    ∑ i ∈ Finset.range (m + 1), Tj a h m j i * Phi a h m i = P0 a h m j - P1 a h m j := by
  unfold P0 P1 Phi
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun i _ => by rw [mul_sub, mono_zero_exp]

theorem P1_InA (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (m j : ℕ) (hL : 2 * h + j ≤ m) :
    InA a (Emin h m j + 1) (P1 a h m j) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  unfold P1
  refine InA_sum ha0 _ _ _ fun i hi => ?_
  rw [Finset.mul_sum, Finset.mul_sum]
  refine InA_sum ha0 _ _ _ fun n hn => ?_
  rw [Finset.mem_range] at hi hn
  rcases Tj_zero_or a h m j i with h0 | ⟨h1, h2⟩
  · rw [h0, zero_mul]; exact InA_zero ha0 _
  · refine InA_mono_exp ha0 ?_ (InA_mul ha0 (Tj_InA ha hh m j i) (btheta1_InA ha n))
    have := pair_lower h m j i (n + 1) hL h2 (by omega)
    push_cast at this ⊢
    have hn0 : (0 : ℤ) ≤ n := by positivity
    linarith

theorem P0_lead (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (m j : ℕ) (hL : 2 * h + j ≤ m) :
    LeadA a (Emin h m j) (mono 1 (gam h m j) - mono 1 (gam h m j - 6)) (P0 a h m j) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  -- the three kinds of rows
  obtain ⟨r1, hr1, h1⟩ := sum_split ha0 (Finset.range (m + 1 - (2 * h + j)))
    (fun n => Tj a h m j (2 * h + j) * thetaCoeff a 0 n) (m - (2 * h + j))
    (Finset.mem_range.2 (by omega)) (Emin h m j + 1) (by
      intro n hn hne
      rw [Finset.mem_range] at hn
      exact term_InA ha hh m j hL _ n (by omega) (fun hc => hne hc.2) (fun hc => by omega))
  obtain ⟨r2, hr2, h2⟩ := sum_split ha0 (Finset.range (m + 1 - (2 * h + j - 1)))
    (fun n => Tj a h m j (2 * h + j - 1) * thetaCoeff a 0 n) (m - (2 * h + j) + 1)
    (Finset.mem_range.2 (by omega)) (Emin h m j + 1) (by
      intro n hn hne
      rw [Finset.mem_range] at hn
      exact term_InA ha hh m j hL _ n (by omega) (fun hc => by omega) (fun hc => hne hc.2))
  have hF : ∀ i ∈ (Finset.range (m + 1)).erase (2 * h + j), i ≠ 2 * h + j - 1 →
      InA a (Emin h m j + 1)
        (Tj a h m j i * ∑ n ∈ Finset.range (m + 1 - i), thetaCoeff a 0 n) := by
    intro i hi hne
    rw [Finset.mem_erase, Finset.mem_range] at hi
    rw [Finset.mul_sum]
    refine InA_sum ha0 _ _ _ fun n hn => ?_
    rw [Finset.mem_range] at hn
    exact term_InA ha hh m j hL i n (by omega) (fun hc => hi.1 hc.1)
      (fun hc => by omega)
  obtain ⟨r3, hr3, h3⟩ := sum_split ha0 ((Finset.range (m + 1)).erase (2 * h + j))
    (fun i => Tj a h m j i * ∑ n ∈ Finset.range (m + 1 - i), thetaCoeff a 0 n) (2 * h + j - 1)
    (by rw [Finset.mem_erase, Finset.mem_range]; omega) (Emin h m j + 1) hF
  obtain ⟨y', hy', hm2⟩ := main2 ha hh m j hL
  have hm1 := main1 ha hh m j hL
  have hP : P0 a h m j = mono ((a : ℚ) ^ (Emin h m j)) (gam h m j) +
      mono (-((a : ℚ) ^ (Emin h m j))) (gam h m j - 6) + (y' + r1 + r2 + r3) := by
    unfold P0
    rw [← Finset.add_sum_erase _ _ (Finset.mem_range.2 (by omega) : 2 * h + j ∈ Finset.range (m + 1)),
      h3]
    simp only [← Finset.mul_sum] at h1 h2 ⊢
    rw [h1, h2, hm1, hm2]; ring
  rw [hP]
  have hcc : mono 1 (gam h m j) - mono 1 (gam h m j - 6) ∈ Ssub :=
    sub_mem (mono_mem_Ssub DyQ_one _) (mono_mem_Ssub DyQ_one _)
  have := LeadA_of (a := a) (e := Emin h m j) ha0 hcc
    (y := y' + r1 + r2 + r3) (InA_add (InA_add (InA_add hy' hr1) hr2) hr3)
  convert this using 1
  rw [mul_sub, mono_mul, mono_mul, ← mono_neg]
  simp only [mul_one, zero_add]
  ring


/-- the leading coefficient `t^γ (1 - t^{-6})` -/
noncomputable def ccLead (h m j : ℕ) : Fld := mono 1 (gam h m j) - mono 1 (gam h m j - 6)

theorem ccLead_mem (h m j : ℕ) : ccLead h m j ∈ Ssub :=
  sub_mem (mono_mem_Ssub DyQ_one _) (mono_mem_Ssub DyQ_one _)

theorem Cm_lead (ha : Odd a) {η : ℤ} {h : ℕ} (hh : 1 ≤ h) (m j : ℕ) (hL : 2 * h + j ≤ m) :
    LeadA a (Emin h m j - 10) (algebraMap ℚ Fld (η : ℚ) * ccLead h m j)
      (Cm a η h m (X ^ j)) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have h0 : LeadA a (Emin h m j) (ccLead h m j) (P0 a h m j - P1 a h m j) := by
    rw [sub_eq_add_neg]
    exact LeadA_add_InA (P0_lead ha hh m j hL) (InA_neg (InA_mono_exp ha0 (by omega) (P1_InA ha hh m j hL)))
      ha0
  have h1 : LeadA a (-10) (algebraMap ℚ Fld (η : ℚ)) (mono ((η : ℚ) / (a : ℚ) ^ 10) 0) := by
    refine ⟨0, zero_mem _, ?_⟩
    rw [mul_zero, add_zero, mono_zero_exp, mono_zero_exp, ← map_mul]
    congr 1
    rw [zpow_neg]; push_cast; field_simp
  have := LeadA_mul ha0 (algebraMap_mem_Ssub (DyQ_int η)) (ccLead_mem h m j) h1 h0
  rw [Cm_Xj, sum_Phi]
  convert this using 2
  ring

end Collatz.L3663
