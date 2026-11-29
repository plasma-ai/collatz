/-
Collatz/G1Tower/L11696_ModularSourceImage/Proof.lean -- proof of claim L11696.

Wiki claim: wiki/theory/g1_tower/L11696_modular_source_image (see Statement.lean
for the statement transcription; the card's _proof.md and deflation.md pages
carry the prose proof this module renders).

Proof route:

* 2-adic bookkeeping: `Dv e x` (2-adic norm of `x` at most `2^(-e)`) with its
  closure lemmas, and the native recursion `source_identity`
  (`3^(P_L)(3^d u_0 + F_L(z)) = 3^d 2^(K_L) u_L`, from `Pn_succ_eq`, `Kn_eq`,
  `fz_term`).
* Common-root deflation (`deflate_step`, `chain_exists`): dividing out
  `1 - X/z` (`defl_poly`) keeps the coefficient profile `2^(mj) a_j / 3^(h_j)`
  (`defl_int`, two closed forms of the quotient coefficients), the coefficientwise
  carry precision `E - t s` (`defl_tail`) and the weight bound with the factor
  `n!/(n-t)!` (`defl_W`); the invariant is `Good`.
* Weighted box (`kernel_exists`): the congruences on `[X^k]QF`, `m < k <= m+n`,
  are integer linear forms modulo `2^((m+d+2)(n+1-s))` (`form_exists`); a
  pigeonhole on the weighted box (`pigeon`, `count_ineq`, `prod_ratio`,
  `key_sum`) gives a nonzero vector with `sum_j |q_j| z^j <= (n+1) 2^C`.
* Final pair (`final_pair`): ternary clearing exponent `Nexp` (`denom_bound`,
  `int_Q`, `int_P`), the bounds `|Q(z)| <= W`, `|P(z)| <= 2W` (`abs_eval_Q`,
  `abs_eval_P`), the 2-adic bound of `3^d Q(z) u_0 + P(z)` through the
  endpoint and carry residuals (`theta_dv`, `residual_dv`), primitive division.
  `per_r` and `real_bound` turn this into the precision-height gain `G_r`.
* Asymptotics: `Gval_eq` expands `G_r`; `Gval_err` bounds the error and
  `Gval_tendsto` uses `3^17 < 2^27` (`alpha_lt`).
-/
import Collatz.G1Tower.L11696_ModularSourceImage.Statement

open Polynomial

namespace Collatz.L11696

theorem ifp {α : Type*} {c : Prop} [Decidable c] {a b : α} (h : c) : (if c then a else b) = a := by
  simp [h]

theorem ifn {α : Type*} {c : Prop} [Decidable c] {a b : α} (h : ¬ c) : (if c then a else b) = b := by
  simp [h]

/-! ### 2-adic bookkeeping -/

/-- `Dv e x`: the 2-adic norm of `x` is at most `2^(-e)`, i.e. `2^e ∣ x` in the 2-adic integers. -/
def Dv (e : ℤ) (x : ℚ) : Prop := padicNorm 2 x ≤ (2 : ℚ) ^ (-e)

theorem Dv_zero (e : ℤ) : Dv e 0 := by
  unfold Dv; rw [padicNorm.zero]; positivity

theorem Dv_add {e : ℤ} {x y : ℚ} (hx : Dv e x) (hy : Dv e y) : Dv e (x + y) := by
  unfold Dv at *
  exact le_trans padicNorm.nonarchimedean (max_le hx hy)

theorem Dv_neg {e : ℤ} {x : ℚ} (hx : Dv e x) : Dv e (-x) := by
  unfold Dv at *; rwa [padicNorm.neg]

theorem Dv_sub {e : ℤ} {x y : ℚ} (hx : Dv e x) (hy : Dv e y) : Dv e (x - y) := by
  rw [sub_eq_add_neg]; exact Dv_add hx (Dv_neg hy)

theorem Dv_sum {ι : Type*} {e : ℤ} (s : Finset ι) (f : ι → ℚ) (h : ∀ i ∈ s, Dv e (f i)) :
    Dv e (∑ i ∈ s, f i) := by
  unfold Dv at *
  exact padicNorm.sum_le' h (by positivity)

theorem Dv_mono {e e' : ℤ} {x : ℚ} (h : e ≤ e') (hx : Dv e' x) : Dv e x := by
  unfold Dv at *
  refine le_trans hx ?_
  exact zpow_le_zpow_right₀ (by norm_num) (by omega)

theorem norm_two_pow (a : ℕ) : padicNorm 2 ((2 : ℚ) ^ a) = (2 : ℚ) ^ (-(a : ℤ)) := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [pow_succ, padicNorm.mul, ih]
    have h2 : padicNorm 2 (2 : ℚ) = (2 : ℚ)⁻¹ := by
      have := padicNorm.padicNorm_p_of_prime (p := 2)
      simpa using this
    rw [h2]
    have : (2 : ℚ) ^ (-((a + 1 : ℕ) : ℤ)) = (2 : ℚ) ^ (-(a : ℤ)) * (2 : ℚ)⁻¹ := by
      rw [show (-((a + 1 : ℕ) : ℤ)) = -(a : ℤ) + (-1) by push_cast; ring,
        zpow_add₀ (by norm_num)]
      simp
    rw [this]

theorem norm_three_pow (a : ℕ) : padicNorm 2 ((3 : ℚ) ^ a) = 1 := by
  have h : padicNorm 2 ((3 ^ a : ℕ) : ℚ) = 1 := by
    rw [padicNorm.nat_eq_one_iff]
    intro hd
    have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_two hd)
    omega
  simpa using h

theorem norm_two_zpow_pos (e : ℤ) : (0 : ℚ) < (2 : ℚ) ^ e := by positivity

theorem Dv_mul {e e' : ℤ} {x y : ℚ} (hx : Dv e x) (hy : Dv e' y) : Dv (e + e') (x * y) := by
  unfold Dv at *
  rw [padicNorm.mul, neg_add, zpow_add₀ (by norm_num)]
  exact mul_le_mul hx hy (padicNorm.nonneg _) (by positivity)

theorem Dv_int (z : ℤ) : Dv 0 (z : ℚ) := by
  unfold Dv; simpa using padicNorm.of_int (p := 2) z

theorem Dv_mul_three_pow {e : ℤ} {x : ℚ} (hx : Dv e x) (a : ℕ) : Dv e (x * 3 ^ a) := by
  unfold Dv at *
  rw [padicNorm.mul, norm_three_pow, mul_one]; exact hx

theorem Dv_div_three_pow {e : ℤ} {x : ℚ} (hx : Dv e x) (a : ℕ) : Dv e (x / 3 ^ a) := by
  unfold Dv at *
  rw [padicNorm.div, norm_three_pow, div_one]; exact hx

theorem Dv_two_pow_mul {e : ℤ} {x : ℚ} (hx : Dv e x) (a : ℕ) :
    Dv (a + e) ((2 : ℚ) ^ a * x) := by
  have h2 : Dv a ((2 : ℚ) ^ a) := by
    unfold Dv; rw [norm_two_pow]
  have := Dv_mul h2 hx
  simpa using this

theorem Dv_int_two_pow_mul (a : ℕ) (z : ℤ) : Dv a ((2 : ℚ) ^ a * z) := by
  have := Dv_two_pow_mul (Dv_int z) a
  simpa using this

/-- An integer divisible by `2^b` has `Dv b`. -/
theorem Dv_of_dvd {b : ℕ} {z : ℤ} (h : (2 : ℤ) ^ b ∣ z) : Dv b (z : ℚ) := by
  unfold Dv
  have := (padicNorm.dvd_iff_norm_le (p := 2) (n := b) (z := z)).1 (by exact_mod_cast h)
  simpa using this

/-- Conversion of `Dv` for an integer to `v2Ge`. -/
theorem v2Ge_of_Dv {z e : ℤ} (h : Dv e (z : ℚ)) : v2Ge z e := by
  by_cases hz : z = 0
  · exact Or.inl hz
  · right
    unfold Dv at h
    have hq : (z : ℚ) ≠ 0 := by exact_mod_cast hz
    rw [padicNorm.eq_zpow_of_nonzero hq] at h
    have h' : (2 : ℚ) ^ (-padicValRat 2 (z : ℚ)) ≤ (2 : ℚ) ^ (-e) := by exact_mod_cast h
    have := (zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℚ) < 2)).1 h'
    rw [padicValRat.of_int] at this
    omega

/-! ### Elementary facts on `sqrtSum`, `cexp`, `depth` -/

theorem two_mul_tri_pred (i : ℕ) : 2 * (i * (i - 1) / 2) = i * (i - 1) := by
  apply Nat.mul_div_cancel'
  exact (Nat.even_mul_pred_self i).two_dvd

theorem two_mul_tri_succ (i : ℕ) : 2 * (i * (i + 1) / 2) = i * (i + 1) := by
  apply Nat.mul_div_cancel'
  exact (Nat.even_mul_succ_self i).two_dvd

theorem sqrtSum_succ (i : ℕ) : sqrtSum (i + 1) = sqrtSum i + Nat.sqrt (i + 1) := by
  unfold sqrtSum
  rw [Finset.sum_range_succ _ (i + 1)]

theorem sqrtSum_zero : sqrtSum 0 = 0 := by simp [sqrtSum]

theorem sqrtSum_mono {i j : ℕ} (h : i ≤ j) : sqrtSum i ≤ sqrtSum j := by
  unfold sqrtSum
  exact Finset.sum_le_sum_of_subset (Finset.range_mono (by omega))

theorem cexp_zero : cexp 0 = 0 := by simp [cexp, sqrtSum_zero]

theorem cexp_succ (i : ℕ) : cexp (i + 1) = cexp i + i + Nat.sqrt (i + 1) := by
  unfold cexp
  rw [sqrtSum_succ]
  rcases i with _ | j
  · simp [sqrtSum_zero]
  · have h : (j + 1 + 1) * (j + 1 + 1 - 1) = (j + 1) * (j + 1 - 1) + 2 * (j + 1) := by
      simp only [Nat.add_sub_cancel]; ring
    rw [h, show 2 * (j + 1) = 2 * (j + 1) from rfl, Nat.add_mul_div_left _ _ (by norm_num)]
    omega

theorem cexp_mono {i j : ℕ} (h : i ≤ j) : cexp i ≤ cexp j := by
  unfold cexp
  have h1 : i * (i - 1) / 2 ≤ j * (j - 1) / 2 :=
    Nat.div_le_div_right (Nat.mul_le_mul h (by omega))
  have := sqrtSum_mono h
  omega

theorem two_mul_cexp (i : ℕ) : i * (i - 1) ≤ 2 * cexp i := by
  unfold cexp
  have := two_mul_tri_pred i
  omega

theorem depth_succ (i : ℕ) : depth (i + 1) = dd + (i + 1) + Nat.sqrt (i + 1) := rfl

/-- `P_i = ∑_{l<i} d_l`. -/
def Pn : ℕ → ℕ
  | 0 => 0
  | i + 1 => Pn i + depth i

/-- `K_i = ∑_{l<i} (d_(l+1) + 1)`. -/
def Kn : ℕ → ℕ
  | 0 => 0
  | i + 1 => Kn i + depth (i + 1) + 1

theorem Pn_succ_eq (i : ℕ) : Pn (i + 1) = cexp i + (dd + 1) * i + dd := by
  induction i with
  | zero => simp [Pn, cexp_zero, depth, dd]
  | succ i ih =>
    rw [Pn, ih, cexp_succ, depth_succ]
    ring

theorem Kn_eq (i : ℕ) : Kn i = cexp i + (dd + 2) * i := by
  induction i with
  | zero => simp [Kn, cexp_zero]
  | succ i ih =>
    rw [Kn, ih, cexp_succ, depth_succ]
    ring

/-- `F_i(z) = ∑_{l<i} f_l z^l`. -/
def Fp (i : ℕ) : ℚ := ∑ l ∈ Finset.range i, fcoef l * zz ^ l

theorem fz_term (i : ℕ) :
    fcoef i * zz ^ i * 3 ^ (Pn (i + 1)) = 3 ^ dd * 2 ^ (Kn i) := by
  rw [Pn_succ_eq, Kn_eq]
  unfold fcoef zz
  rw [div_pow, div_pow, ← pow_mul]
  have h3 : (3 : ℚ) ^ (cexp i + (dd + 1) * i + dd)
      = 3 ^ cexp i * 3 ^ ((dd + 1) * i) * 3 ^ dd := by
    rw [pow_add, pow_add]
  have h2 : (2 : ℚ) ^ (cexp i + (dd + 2) * i) = 2 ^ cexp i * 2 ^ ((dd + 2) * i) := by
    rw [pow_add]
  rw [h3, h2]
  field_simp
  ring

/-- The native recursion: `3^(P_L) (3^d u_0 + F_L(z)) = 3^d 2^(K_L) u_L`. -/
theorem source_identity {L : ℕ} {u0 : ℤ} (h : Realizes L u0) :
    ∃ uL : ℤ, (3 : ℚ) ^ (Pn L) * (3 ^ dd * u0 + Fp L) = 3 ^ dd * 2 ^ (Kn L) * uL := by
  obtain ⟨u, hu0, -, hrow⟩ := h
  have key : ∀ i, i ≤ L →
      (3 : ℚ) ^ (Pn i) * (3 ^ dd * u0 + Fp i) = 3 ^ dd * 2 ^ (Kn i) * u i := by
    intro i
    induction i with
    | zero => intro _; simp [Pn, Kn, Fp, hu0]
    | succ i ih =>
      intro hi
      have ih := ih (by omega)
      have hr := hrow i (by omega)
      have hr' : (3 : ℚ) ^ depth i * u i + 1 = 2 ^ (depth (i + 1) + 1) * u (i + 1) := by
        exact_mod_cast hr
      have ht := fz_term i
      have hFp : Fp (i + 1) = Fp i + fcoef i * zz ^ i := by
        unfold Fp; rw [Finset.sum_range_succ]
      rw [Pn, Kn, hFp]
      have e1 : (3 : ℚ) ^ (Pn i + depth i) * (3 ^ dd * u0 + (Fp i + fcoef i * zz ^ i))
          = 3 ^ depth i * ((3 : ℚ) ^ (Pn i) * (3 ^ dd * u0 + Fp i))
            + fcoef i * zz ^ i * 3 ^ (Pn (i + 1)) := by
        rw [Pn]; ring
      rw [e1, ih, ht]
      have e2 : (2 : ℚ) ^ (Kn i + depth (i + 1) + 1) = 2 ^ (Kn i) * 2 ^ (depth (i + 1) + 1) := by
        rw [pow_add, pow_add]; ring
      rw [e2]
      linear_combination (3 : ℚ) ^ dd * 2 ^ (Kn i) * hr'
  exact ⟨u L, key L le_rfl⟩

/-! ### Facts on `zz` -/

theorem zz_pos : (0 : ℚ) < zz := by unfold zz; positivity

theorem zz_ne : zz ≠ 0 := zz_pos.ne'

theorem zz_lt_half : zz < 1 / 2 := by
  unfold zz dd; norm_num

theorem zz_inv : zz⁻¹ = 3 ^ (dd + 1) / 2 ^ (dd + 2) := by
  unfold zz; rw [inv_div]

theorem Dv_zz_pow (k : ℕ) : Dv (((dd : ℤ) + 2) * k) (zz ^ k) := by
  unfold Dv
  have : padicNorm 2 (zz ^ k) = (2 : ℚ) ^ (-(((dd + 2) * k : ℕ) : ℤ)) := by
    unfold zz
    rw [div_pow, padicNorm.div, ← pow_mul, ← pow_mul, norm_two_pow, norm_three_pow, div_one]
  rw [this]
  push_cast
  exact le_rfl

theorem norm_zz_pow (k : ℕ) : padicNorm 2 (zz ^ k) = (2 : ℚ) ^ (-(((dd + 2) * k : ℕ) : ℤ)) := by
  unfold zz
  rw [div_pow, padicNorm.div, ← pow_mul, ← pow_mul, norm_two_pow, norm_three_pow, div_one]

/-! ### `Dv` cancellation -/

theorem Dv_cancel {e : ℤ} {c : ℕ} {y x : ℚ} (hy : padicNorm 2 y = (2 : ℚ) ^ (-(c : ℤ)))
    (h : Dv e (y * x)) : Dv (e - c) x := by
  unfold Dv at *
  rw [padicNorm.mul, hy] at h
  have hpos : (0 : ℚ) < (2 : ℚ) ^ (-(c : ℤ)) := by positivity
  have : padicNorm 2 x ≤ (2 : ℚ) ^ (-e) / (2 : ℚ) ^ (-(c : ℤ)) := by
    rw [le_div_iff₀ hpos]; linarith
  rw [← zpow_sub₀ (by norm_num)] at this
  have e2 : -e - -(c : ℤ) = -(e - c) := by ring
  rwa [e2] at this

/-! ### Coefficients of `coeffQ` -/

theorem coeffQ_coeff (m n : ℕ) (a : ℕ → ℤ) (j : ℕ) :
    (coeffQ m n a).coeff j =
      if j ≤ n then (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j)) else 0 := by
  unfold coeffQ
  rw [Polynomial.finsetSum_coeff]
  simp only [coeff_C_mul, coeff_X_pow]
  by_cases hj : j ≤ n
  · rw [ifp hj, Finset.sum_eq_single j]
    · simp
    · intro b _ hb; simp [Ne.symm hb]
    · intro h; exact absurd (Finset.mem_range.2 (by omega)) h
  · rw [ifn hj]
    apply Finset.sum_eq_zero
    intro b hb
    have : b ≠ j := by
      intro h; subst h; exact hj (by have := Finset.mem_range.1 hb; omega)
    simp [Ne.symm this]

/-! ### The good invariant -/

/-- Wq: the weight `∑_j |q_j| z^j`. -/
def Wq (n : ℕ) (Q : ℚ[X]) : ℚ := ∑ j ∈ Finset.range (n + 1), |Q.coeff j| * zz ^ j

/-- Invariant of the `t`-th stage polynomial. -/
def Good (m n t : ℕ) (W0 : ℝ) (Q : ℚ[X]) : Prop :=
  Q ≠ 0 ∧
  (∃ a : ℕ → ℤ, (∀ j, n - t < j → a j = 0) ∧
    ∀ j, Q.coeff j = (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j))) ∧
  (∀ k, m - t < k → k < m + n + 1 →
    Dv ((Eex m n : ℤ) - (t : ℤ) * ((m : ℤ) + dd + 2) - ((dd : ℤ) + 2) * k) (gcoef Q k)) ∧
  (Wq n Q : ℝ) * (2 : ℝ) ^ (t * (m + dd + 2)) ≤ (n.descFactorial t : ℝ) * W0

/-! ### Dividing out a common root -/

theorem defl_poly (Q : ℚ[X]) (hz : Q.eval zz = 0) (s : ℕ) :
    ∃ Q' : ℚ[X], Q = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ s) * Q') := by
  have hd : (X - C zz) ∣ Q := Polynomial.dvd_iff_isRoot.2 hz
  obtain ⟨R, hR⟩ := hd
  refine ⟨C (-zz / 2 ^ s) * R, ?_⟩
  have h2 : (2 : ℚ) ^ s ≠ 0 := by positivity
  have h1 : C zz⁻¹ * C zz = (1 : ℚ[X]) := by
    rw [← C_mul, inv_mul_cancel₀ zz_ne, C_1]
  have h3 : C ((2 : ℚ) ^ s) * C (-zz / 2 ^ s) = -C zz := by
    rw [← C_mul, ← C_neg]
    congr 1
    field_simp
  rw [hR, ← mul_assoc (C ((2 : ℚ) ^ s)), h3]
  have h4 : (1 - C zz⁻¹ * X) * (-C zz) = X - C zz := by
    linear_combination X * h1
  linear_combination (-R) * h4

theorem coeff_defl_zero {Q Q' : ℚ[X]} {c κ : ℚ}
    (h : Q = (1 - C c * X) * (C κ * Q')) : Q.coeff 0 = κ * Q'.coeff 0 := by
  rw [h, sub_mul, one_mul, mul_assoc, coeff_sub, coeff_C_mul, coeff_C_mul, coeff_X_mul_zero]
  ring

theorem coeff_defl_succ {Q Q' : ℚ[X]} {c κ : ℚ}
    (h : Q = (1 - C c * X) * (C κ * Q')) (j : ℕ) :
    Q.coeff (j + 1) = κ * (Q'.coeff (j + 1) - c * Q'.coeff j) := by
  rw [h, sub_mul, one_mul, mul_assoc, coeff_sub, coeff_C_mul, coeff_C_mul, coeff_X_mul,
    coeff_C_mul]
  ring

theorem defl_closed {Q Q' : ℚ[X]} {c κ : ℚ}
    (h : Q = (1 - C c * X) * (C κ * Q')) (j : ℕ) :
    κ * Q'.coeff j = ∑ k ∈ Finset.range (j + 1), Q.coeff k * c ^ (j - k) := by
  induction j with
  | zero => simp [coeff_defl_zero h]
  | succ j ih =>
    rw [Finset.sum_range_succ, Nat.sub_self, pow_zero, mul_one]
    have e : ∑ k ∈ Finset.range (j + 1), Q.coeff k * c ^ (j + 1 - k)
        = c * ∑ k ∈ Finset.range (j + 1), Q.coeff k * c ^ (j - k) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro k hk
      have : j + 1 - k = (j - k) + 1 := by have := Finset.mem_range.1 hk; omega
      rw [this, pow_succ]; ring
    rw [e, ← ih, coeff_defl_succ h j]
    ring

theorem gcoef_defl_zero {Q Q' : ℚ[X]} {c κ : ℚ}
    (h : Q = (1 - C c * X) * (C κ * Q')) : gcoef Q 0 = κ * gcoef Q' 0 := by
  simp [gcoef, coeff_defl_zero h]
  ring

theorem gcoef_defl_succ {Q Q' : ℚ[X]} {c κ : ℚ}
    (h : Q = (1 - C c * X) * (C κ * Q')) (k : ℕ) :
    gcoef Q (k + 1) = κ * (gcoef Q' (k + 1) - c * gcoef Q' k) := by
  unfold gcoef
  rw [Finset.sum_range_succ' _ (k + 1), Finset.sum_range_succ' (fun j => Q'.coeff j * fcoef (k + 1 - j)) (k + 1)]
  simp only [coeff_defl_succ h, coeff_defl_zero h, Nat.add_sub_add_right, Nat.sub_zero]
  have e1 : ∑ x ∈ Finset.range (k + 1), κ * (Q'.coeff (x + 1) - c * Q'.coeff x) * fcoef (k - x)
      = κ * ∑ x ∈ Finset.range (k + 1), Q'.coeff (x + 1) * fcoef (k - x)
        - κ * (c * ∑ i ∈ Finset.range (k + 1), Q'.coeff i * fcoef (k - i)) := by
    simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intros
    ring
  rw [e1]
  ring

section Deflation

variable {m n t : ℕ} {Q Q' : ℚ[X]} {a : ℕ → ℤ}

theorem natDegree_le_of_prof (ha0 : ∀ j, n - t < j → a j = 0)
    (haQ : ∀ j, Q.coeff j = (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j))) :
    Q.natDegree ≤ n - t := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro N hN
  rw [haQ, ha0 N hN]
  simp

theorem eval_eq_sum_of_deg (hdeg : Q.natDegree ≤ n - t) {N : ℕ} (hN : n - t ≤ N) :
    Q.eval zz = ∑ k ∈ Finset.range (N + 1), Q.coeff k * zz ^ k :=
  Polynomial.eval_eq_sum_range' (by omega) zz

theorem zinv_pow_mul (k i : ℕ) : zz⁻¹ ^ i * zz ^ (k + i) = zz ^ k := by
  have := zz_ne
  have h : zz⁻¹ ^ i * zz ^ i = 1 := by
    rw [← mul_pow, inv_mul_cancel₀ zz_ne, one_pow]
  rw [pow_add]
  calc zz⁻¹ ^ i * (zz ^ k * zz ^ i) = (zz⁻¹ ^ i * zz ^ i) * zz ^ k := by ring
    _ = zz ^ k := by rw [h, one_mul]

theorem defl_closed_mul {s : ℕ} (hQQ : Q = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ s) * Q')) (j : ℕ) :
    (2 : ℚ) ^ s * Q'.coeff j * zz ^ j = ∑ k ∈ Finset.range (j + 1), Q.coeff k * zz ^ k := by
  rw [defl_closed hQQ j, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro k hk
  have hk' := Finset.mem_range.1 hk
  obtain ⟨i, rfl⟩ : ∃ i, j = k + i := ⟨j - k, by omega⟩
  rw [Nat.add_sub_cancel_left, mul_assoc, zinv_pow_mul]

theorem defl_zero_tail {s : ℕ} (hdeg : Q.natDegree ≤ n - t) (hz : Q.eval zz = 0)
    (hQQ : Q = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ s) * Q')) {j : ℕ} (hj : n - t ≤ j) :
    Q'.coeff j = 0 := by
  have h2 := defl_closed_mul hQQ j
  rw [← eval_eq_sum_of_deg hdeg hj, hz] at h2
  have := zz_ne
  have h3 : (2 : ℚ) ^ s ≠ 0 := by positivity
  rcases mul_eq_zero.1 h2 with h | h
  · rcases mul_eq_zero.1 h with h | h
    · exact absurd h h3
    · exact h
  · exact absurd h (pow_ne_zero _ this)

theorem defl_upper {s : ℕ} (hdeg : Q.natDegree ≤ n - t) (hz : Q.eval zz = 0)
    (hQQ : Q = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ s) * Q')) {j : ℕ} (hj : j ≤ n) :
    (2 : ℚ) ^ s * Q'.coeff j * zz ^ j = -∑ k ∈ Finset.Ico (j + 1) (n + 1), Q.coeff k * zz ^ k := by
  have h2 := defl_closed_mul hQQ j
  have h3 := eval_eq_sum_of_deg hdeg (N := n) (by omega)
  rw [hz] at h3
  rw [h2]
  have := Finset.sum_range_add_sum_Ico (fun k => Q.coeff k * zz ^ k) (show j + 1 ≤ n + 1 by omega)
  linarith

theorem int_of_two_pow {x : ℚ} (M0 : ℕ) (y : ℤ) (hy : (y : ℚ) = (2 : ℚ) ^ M0 * x) (hx : Dv 0 x) :
    ∃ w : ℤ, (w : ℚ) = x := by
  have h1 : Dv (M0 : ℤ) (y : ℚ) := by
    rw [hy]
    have := Dv_mul (show Dv (M0 : ℤ) ((2 : ℚ) ^ M0) by unfold Dv; rw [norm_two_pow]) hx
    simpa using this
  have h2 : ((2 ^ M0 : ℕ) : ℤ) ∣ y := by
    unfold Dv at h1
    exact (padicNorm.dvd_iff_norm_le (p := 2) (n := M0) (z := y)).2 (by simpa using h1)
  obtain ⟨w, hw⟩ := h2
  refine ⟨w, ?_⟩
  have h3 : (2 : ℚ) ^ M0 * (w : ℚ) = 2 ^ M0 * x := by
    rw [← hy, hw]; push_cast; ring
  exact mul_left_cancel₀ (by positivity) h3

theorem hh_mono (hnm : n ≤ m) {k j : ℕ} (hk : k ≤ j) (hj : j ≤ n) :
    k * (m + n - k) ≤ j * (m + n - j) := by
  have h1 : k ≤ m + n := by omega
  have h2 : j ≤ m + n := by omega
  zify [h1, h2]
  have : (0 : ℤ) ≤ ((j : ℤ) - k) * ((m : ℤ) + n - j - k) :=
    mul_nonneg (by omega) (by omega)
  nlinarith

theorem norm_two_mul_zz (s j : ℕ) :
    padicNorm 2 ((2 : ℚ) ^ s * zz ^ j) = (2 : ℚ) ^ (-((s + (dd + 2) * j : ℕ) : ℤ)) := by
  rw [padicNorm.mul, norm_two_pow, norm_zz_pow, ← zpow_add₀ (by norm_num)]
  congr 1
  push_cast
  ring

theorem defl_term (hnm : n ≤ m) {k i : ℕ} (hki : k + i ≤ n) (ak : ℤ) :
    (ak : ℚ) * 3 ^ ((k + i) * (m + n - (k + i)) - k * (m + n - k) + (dd + 1) * i)
        * 2 ^ ((m + dd + 2) * k)
      = 2 ^ ((m + dd + 2) * (k + i)) * 3 ^ ((k + i) * (m + n - (k + i))) / 2 ^ (m * (k + i)) *
        ((2 : ℚ) ^ (m * k) * ak / 3 ^ (k * (m + n - k)) * zz⁻¹ ^ i) := by
  have hmono := hh_mono hnm (show k ≤ k + i by omega) hki
  obtain ⟨δ, hδ⟩ : ∃ δ, (k + i) * (m + n - (k + i)) = k * (m + n - k) + δ :=
    ⟨_, (Nat.add_sub_of_le hmono).symm⟩
  rw [hδ, Nat.add_sub_cancel_left, zz_inv, div_pow, ← pow_mul, ← pow_mul]
  field_simp
  ring

theorem defl_int (hnm : n ≤ m) (ha0 : ∀ j, n - t < j → a j = 0)
    (haQ : ∀ j, Q.coeff j = (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j)))
    (hz : Q.eval zz = 0)
    (hQQ : Q = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ (m + dd + 2)) * Q')) (j : ℕ) :
    ∃ y : ℤ, (y : ℚ) = Q'.coeff j * 3 ^ (j * (m + n - j)) / 2 ^ (m * j) := by
  have hdeg := natDegree_le_of_prof ha0 haQ
  by_cases hj : n - t ≤ j
  · refine ⟨0, ?_⟩
    rw [defl_zero_tail hdeg hz hQQ hj]; simp
  · push Not at hj
    have hjn : j ≤ n := by omega
    -- the 2-adic integrality of the quotient
    have hB : Dv 0 (Q'.coeff j * 3 ^ (j * (m + n - j)) / 2 ^ (m * j)) := by
      have hup := defl_upper hdeg hz hQQ hjn
      have hterm : ∀ k ∈ Finset.Ico (j + 1) (n + 1),
          Dv (((m + dd + 2 : ℕ) : ℤ) * (j + 1)) (Q.coeff k * zz ^ k) := by
        intro k hk
        have hk' := Finset.mem_Ico.1 hk
        have h1 : Dv ((m * k : ℕ) : ℤ) (Q.coeff k) := by
          rw [haQ k]; exact Dv_div_three_pow (Dv_int_two_pow_mul (m * k) (a k)) _
        have h2 := Dv_mul h1 (Dv_zz_pow k)
        refine Dv_mono ?_ h2
        have : (j : ℤ) + 1 ≤ k := by omega
        push_cast
        nlinarith
      have hsum : Dv (((m + dd + 2 : ℕ) : ℤ) * (j + 1))
          ((2 : ℚ) ^ (m + dd + 2) * zz ^ j * Q'.coeff j) := by
        have : (2 : ℚ) ^ (m + dd + 2) * zz ^ j * Q'.coeff j
            = 2 ^ (m + dd + 2) * Q'.coeff j * zz ^ j := by ring
        rw [this, hup]
        exact Dv_neg (Dv_sum _ _ hterm)
      have h3 := Dv_cancel (norm_two_mul_zz (m + dd + 2) j) hsum
      have h4 : Dv ((m * j : ℕ) : ℤ) (Q'.coeff j) := by
        refine Dv_mono ?_ h3
        push_cast
        nlinarith
      have h5 : Dv ((m * j : ℕ) : ℤ) (Q'.coeff j * 3 ^ (j * (m + n - j))) :=
        Dv_mul_three_pow h4 _
      have h6 : (2 : ℚ) ^ (m * j) * (Q'.coeff j * 3 ^ (j * (m + n - j)) / 2 ^ (m * j))
          = Q'.coeff j * 3 ^ (j * (m + n - j)) := by
        field_simp
      have h7 : Dv ((m * j : ℕ) : ℤ)
          ((2 : ℚ) ^ (m * j) * (Q'.coeff j * 3 ^ (j * (m + n - j)) / 2 ^ (m * j))) := by
        rw [h6]; exact h5
      have h8 := Dv_cancel (y := (2 : ℚ) ^ (m * j)) (c := m * j) (by rw [norm_two_pow]) h7
      simpa using h8
    refine int_of_two_pow ((m + dd + 2) + (m + dd + 2) * j)
      (∑ k ∈ Finset.range (j + 1),
        a k * 3 ^ (j * (m + n - j) - k * (m + n - k) + (dd + 1) * (j - k))
          * 2 ^ ((m + dd + 2) * k)) ?_ hB
    have key : (2 : ℚ) ^ ((m + dd + 2) + (m + dd + 2) * j)
          * (Q'.coeff j * 3 ^ (j * (m + n - j)) / 2 ^ (m * j))
        = (2 : ℚ) ^ ((m + dd + 2) * j) * 3 ^ (j * (m + n - j)) / 2 ^ (m * j)
          * ((2 : ℚ) ^ (m + dd + 2) * Q'.coeff j) := by
      rw [pow_add]; ring
    rw [key, defl_closed hQQ j, Finset.mul_sum]
    push_cast
    apply Finset.sum_congr rfl
    intro k hk
    have hk' := Finset.mem_range.1 hk
    obtain ⟨i, hi⟩ : ∃ i, j = k + i := ⟨j - k, by omega⟩
    have hj' : j - k = i := by omega
    subst hi
    rw [hj', haQ k]
    exact defl_term (m := m) (n := n) hnm (k := k) (i := i) (by omega) (a k)

end Deflation

section Deflation

variable {m n t : ℕ} {Q Q' : ℚ[X]} {a : ℕ → ℤ}

theorem eval_truncProd (M : ℕ) (Q : ℚ[X]) :
    (truncProd M Q).eval zz = ∑ k ∈ Finset.range (M + 1), gcoef Q k * zz ^ k := by
  unfold truncProd
  simp [eval_finsetSum]

theorem defl_gsum (hQQ : Q = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ (m + dd + 2)) * Q')) (k : ℕ) :
    (2 : ℚ) ^ (m + dd + 2) * gcoef Q' k * zz ^ k
      = ∑ l ∈ Finset.range (k + 1), gcoef Q l * zz ^ l := by
  induction k with
  | zero => simp [gcoef_defl_zero hQQ]
  | succ k ih =>
    rw [Finset.sum_range_succ, ← ih, gcoef_defl_succ hQQ k]
    have h : zz⁻¹ * zz ^ (k + 1) = zz ^ k := by
      rw [pow_succ]
      field_simp [zz_ne]
    linear_combination ((2 : ℚ) ^ (m + dd + 2) * gcoef Q' k) * h

theorem defl_tail (ht : t < m)
    (hQQ : Q = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ (m + dd + 2)) * Q'))
    (hP : (truncProd (m - t) Q).eval zz = 0)
    (hT : ∀ k, m - t < k → k < m + n + 1 →
      Dv ((Eex m n : ℤ) - (t : ℤ) * ((m : ℤ) + dd + 2) - ((dd : ℤ) + 2) * k) (gcoef Q k)) :
    ∀ k, m - (t + 1) < k → k < m + n + 1 →
      Dv ((Eex m n : ℤ) - ((t + 1 : ℕ) : ℤ) * ((m : ℤ) + dd + 2) - ((dd : ℤ) + 2) * k)
        (gcoef Q' k) := by
  intro k hk hkL
  have hMk : m - t ≤ k := by omega
  have hs := defl_gsum hQQ k
  have hsplit := Finset.sum_range_add_sum_Ico (fun l => gcoef Q l * zz ^ l)
    (show m - t + 1 ≤ k + 1 by omega)
  rw [← eval_truncProd, hP, zero_add] at hsplit
  rw [← hsplit] at hs
  have hterm : ∀ l ∈ Finset.Ico (m - t + 1) (k + 1),
      Dv ((Eex m n : ℤ) - (t : ℤ) * ((m : ℤ) + dd + 2)) (gcoef Q l * zz ^ l) := by
    intro l hl
    have hl' := Finset.mem_Ico.1 hl
    have h1 := Dv_mul (hT l (by omega) (by omega)) (Dv_zz_pow l)
    refine Dv_mono ?_ h1
    linarith
  have hsum := Dv_sum _ _ hterm
  have hsum2 : Dv ((Eex m n : ℤ) - (t : ℤ) * ((m : ℤ) + dd + 2))
      ((2 : ℚ) ^ (m + dd + 2) * zz ^ k * gcoef Q' k) := by
    have : (2 : ℚ) ^ (m + dd + 2) * zz ^ k * gcoef Q' k
        = 2 ^ (m + dd + 2) * gcoef Q' k * zz ^ k := by ring
    rw [this, hs]
    exact hsum
  have h3 := Dv_cancel (norm_two_mul_zz (m + dd + 2) k) hsum2
  refine Dv_mono ?_ h3
  push_cast
  linarith

theorem defl_W (hdeg : Q.natDegree ≤ n - t) (hz : Q.eval zz = 0)
    (hQQ : Q = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ (m + dd + 2)) * Q')) :
    Wq n Q' * 2 ^ (m + dd + 2) ≤ ((n - t : ℕ) : ℚ) * Wq n Q := by
  have hterm : ∀ j, (2 : ℚ) ^ (m + dd + 2) * (|Q'.coeff j| * zz ^ j)
      ≤ ∑ k ∈ Finset.range (j + 1), |Q.coeff k| * zz ^ k := by
    intro j
    have h := defl_closed_mul hQQ j
    have hz' : (0 : ℚ) < zz ^ j := pow_pos zz_pos j
    calc (2 : ℚ) ^ (m + dd + 2) * (|Q'.coeff j| * zz ^ j)
        = |(2 : ℚ) ^ (m + dd + 2) * Q'.coeff j * zz ^ j| := by
          rw [abs_mul, abs_mul, abs_of_pos hz', abs_of_pos (show (0 : ℚ) < 2 ^ (m + dd + 2) by positivity)]; ring
      _ = |∑ k ∈ Finset.range (j + 1), Q.coeff k * zz ^ k| := by rw [h]
      _ ≤ ∑ k ∈ Finset.range (j + 1), |Q.coeff k * zz ^ k| := Finset.abs_sum_le_sum_abs _ _
      _ = ∑ k ∈ Finset.range (j + 1), |Q.coeff k| * zz ^ k := by
          apply Finset.sum_congr rfl
          intro k _
          rw [abs_mul, abs_of_pos (pow_pos zz_pos k)]
  unfold Wq
  rw [Finset.sum_mul]
  have h0 : ∀ j ∈ Finset.range (n + 1), j ∉ Finset.range (n - t) →
      |Q'.coeff j| * zz ^ j * 2 ^ (m + dd + 2) = 0 := by
    intro j _ hj
    have : n - t ≤ j := by simpa using hj
    rw [defl_zero_tail hdeg hz hQQ this]; simp
  rw [← Finset.sum_subset (Finset.range_mono (by omega : n - t ≤ n + 1)) h0]
  calc ∑ j ∈ Finset.range (n - t), |Q'.coeff j| * zz ^ j * 2 ^ (m + dd + 2)
      ≤ ∑ j ∈ Finset.range (n - t), ∑ k ∈ Finset.range (n + 1), |Q.coeff k| * zz ^ k := by
        apply Finset.sum_le_sum
        intro j hj
        have hj' := Finset.mem_range.1 hj
        have := hterm j
        refine le_trans (by linarith) (le_trans this ?_)
        exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (by omega))
          (fun _ _ _ => mul_nonneg (abs_nonneg _) (pow_pos zz_pos _).le)
    _ = ((n - t : ℕ) : ℚ) * ∑ k ∈ Finset.range (n + 1), |Q.coeff k| * zz ^ k := by
        simp

end Deflation

section Deflation

variable {m n t : ℕ} {Q Q' : ℚ[X]} {W0 : ℝ}

theorem good_t_lt (hG : Good m n t W0 Q) (hz : Q.eval zz = 0) : t < n := by
  by_contra hcon
  push Not at hcon
  obtain ⟨hQ0, ⟨a, ha0, haQ⟩, -, -⟩ := hG
  have hdeg := natDegree_le_of_prof ha0 haQ
  have h0 : Q.natDegree ≤ 0 := by omega
  have hC := eq_C_of_natDegree_le_zero h0
  rw [hC, eval_C] at hz
  apply hQ0
  rw [hC, hz]
  simp

theorem deflate_step (hnm : n ≤ m) (hG : Good m n t W0 Q) (hz : Q.eval zz = 0)
    (hP : (truncProd (m - t) Q).eval zz = 0) :
    ∃ Q' : ℚ[X], Good m n (t + 1) W0 Q' ∧
      Q = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ (m + dd + 2)) * Q') := by
  have htn := good_t_lt hG hz
  obtain ⟨Q', hQQ⟩ := defl_poly Q hz (m + dd + 2)
  obtain ⟨hQ0, ⟨a, ha0, haQ⟩, hT, hW⟩ := hG
  have hdeg := natDegree_le_of_prof ha0 haQ
  refine ⟨Q', ⟨?_, ?_, defl_tail (by omega) hQQ hP hT, ?_⟩, hQQ⟩
  · intro h
    apply hQ0
    rw [hQQ, h]; simp
  · choose a' ha' using defl_int hnm ha0 haQ hz hQQ
    refine ⟨a', ?_, ?_⟩
    · intro j hj
      have h1 : Q'.coeff j = 0 := defl_zero_tail hdeg hz hQQ (by omega)
      have h2 := ha' j
      rw [h1] at h2
      simp at h2
      exact_mod_cast h2
    · intro j
      have h2 := ha' j
      have h3 : (3 : ℚ) ^ (j * (m + n - j)) ≠ 0 := by positivity
      have h4 : (2 : ℚ) ^ (m * j) ≠ 0 := by positivity
      rw [h2]
      field_simp
  · have hw := defl_W hdeg hz hQQ
    have hw' : (Wq n Q' : ℝ) * 2 ^ (m + dd + 2) ≤ ((n - t : ℕ) : ℝ) * (Wq n Q : ℝ) := by
      exact_mod_cast hw
    have hpow : (2 : ℝ) ^ ((t + 1) * (m + dd + 2)) = 2 ^ (t * (m + dd + 2)) * 2 ^ (m + dd + 2) := by
      rw [← pow_add]; congr 1; ring
    rw [hpow, Nat.descFactorial_succ, Nat.cast_mul]
    calc (Wq n Q' : ℝ) * (2 ^ (t * (m + dd + 2)) * 2 ^ (m + dd + 2))
        = ((Wq n Q' : ℝ) * 2 ^ (m + dd + 2)) * 2 ^ (t * (m + dd + 2)) := by ring
      _ ≤ (((n - t : ℕ) : ℝ) * (Wq n Q : ℝ)) * 2 ^ (t * (m + dd + 2)) := by
          gcongr
      _ = ((n - t : ℕ) : ℝ) * ((Wq n Q : ℝ) * 2 ^ (t * (m + dd + 2))) := by ring
      _ ≤ ((n - t : ℕ) : ℝ) * ((n.descFactorial t : ℝ) * W0) := by
          gcongr
      _ = ((n - t : ℕ) : ℝ) * (n.descFactorial t : ℝ) * W0 := by ring

/-- The whole deflation chain, down to the first stage whose evaluated pair is nonzero. -/
theorem chain_exists (hnm : n ≤ m) :
    ∀ (c t : ℕ) (Q : ℚ[X]), t ≤ n → n - t = c → Good m n t W0 Q →
      ∃ (T : ℕ) (Qs : ℕ → ℚ[X]), t ≤ T ∧ T ≤ n ∧ Qs t = Q ∧ Good m n T W0 (Qs T) ∧
        (∀ i, t ≤ i → i < T →
          (Qs i).eval zz = 0 ∧ (truncProd (m - i) (Qs i)).eval zz = 0 ∧
          Qs i = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ (m + dd + 2)) * Qs (i + 1))) ∧
        ¬ ((Qs T).eval zz = 0 ∧ (truncProd (m - T) (Qs T)).eval zz = 0) := by
  intro c
  induction c using Nat.strong_induction_on with
  | _ c ih =>
    intro t Q htn' hc hG
    by_cases hv : Q.eval zz = 0 ∧ (truncProd (m - t) Q).eval zz = 0
    · obtain ⟨Q1, hG1, hQQ⟩ := deflate_step hnm hG hv.1 hv.2
      have htn := good_t_lt hG hv.1
      obtain ⟨T, Qs, hT, hTn, hQs, hGT, hchain, hnv⟩ := ih (n - (t + 1)) (by omega) (t + 1) Q1 (by omega) rfl hG1
      refine ⟨T, fun i => if i = t then Q else Qs i, by omega, hTn, by simp, ?_, ?_, ?_⟩
      · have : T ≠ t := by omega
        simpa [this] using hGT
      · intro i hi hiT
        by_cases hit : i = t
        · subst hit
          simp only [ite_true]
          refine ⟨hv.1, hv.2, ?_⟩
          rw [ifn (by omega), hQs]
          exact hQQ
        · have h1 : t + 1 ≤ i := by omega
          have := hchain i h1 hiT
          have h2 : i + 1 ≠ t := by omega
          simp only [ifn hit, ifn h2]
          exact this
      · have : T ≠ t := by omega
        simpa [this] using hnv
    · exact ⟨t, fun _ => Q, le_rfl, htn', rfl, hG, fun i hi hiT => by omega, hv⟩

end Deflation

/-! ### The pigeonhole step -/

theorem pigeon (n : ℕ) (b : ℕ → ℕ) (κ : ℕ → ℕ → ℤ) (w : ℕ → ℝ) (hw : ∀ j, 0 < w j) (R : ℝ) (hR : 0 ≤ R)
    (hcount : (2 : ℝ) ^ (∑ s ∈ Finset.range n, b s)
      < ∏ j ∈ Finset.range (n + 1), ((⌊R / w j⌋₊ : ℝ) + 1)) :
    ∃ a : ℕ → ℤ, (∃ j ≤ n, a j ≠ 0) ∧ (∀ j, n < j → a j = 0) ∧
      (∀ s, s < n → (2 : ℤ) ^ (b s) ∣ ∑ j ∈ Finset.range (n + 1), a j * κ s j) ∧
      ∀ j ≤ n, w j * |(a j : ℝ)| ≤ R := by
  classical
  -- the box of points and the map to the residues
  let box : Finset (Fin (n + 1) → ℕ) :=
    Fintype.piFinset (fun j : Fin (n + 1) => Finset.range (⌊R / w j⌋₊ + 1))
  let φ : (Fin (n + 1) → ℕ) → (∀ s : Fin n, ZMod (2 ^ (b s))) :=
    fun x s => ((∑ j : Fin (n + 1), (x j : ℤ) * κ s j : ℤ) : ZMod (2 ^ (b s)))
  have hcard : (Finset.univ : Finset (∀ s : Fin n, ZMod (2 ^ (b s)))).card < box.card := by
    rw [Finset.card_univ, Fintype.card_pi]
    have e1 : ∏ s : Fin n, Fintype.card (ZMod (2 ^ (b s))) = 2 ^ (∑ s ∈ Finset.range n, b s) := by
      simp only [ZMod.card]
      rw [Finset.prod_pow_eq_pow_sum, Finset.sum_range]
    have e2 : box.card = ∏ j ∈ Finset.range (n + 1), (⌊R / w j⌋₊ + 1) := by
      simp only [box, Fintype.card_piFinset, Finset.card_range]
      rw [Finset.prod_range]
    rw [e1, e2]
    have : ((2 ^ (∑ s ∈ Finset.range n, b s) : ℕ) : ℝ)
        < ((∏ j ∈ Finset.range (n + 1), (⌊R / w j⌋₊ + 1) : ℕ) : ℝ) := by
      push_cast; exact hcount
    exact_mod_cast this
  obtain ⟨x, hx, y, hy, hxy, hφ⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to (f := φ) hcard
      (fun _ _ => Finset.mem_univ _)
  have hxb : ∀ j, x j ≤ ⌊R / w j⌋₊ := fun j => by
    have := (Fintype.mem_piFinset.1 hx) j
    have := Finset.mem_range.1 this
    omega
  have hyb : ∀ j, y j ≤ ⌊R / w j⌋₊ := fun j => by
    have := (Fintype.mem_piFinset.1 hy) j
    have := Finset.mem_range.1 this
    omega
  refine ⟨fun j => if h : j < n + 1 then (x ⟨j, h⟩ : ℤ) - y ⟨j, h⟩ else 0, ?_, ?_, ?_, ?_⟩
  · obtain ⟨j, hj⟩ := Function.ne_iff.1 hxy
    refine ⟨j, by omega, ?_⟩
    simp only [j.2, ↓reduceDIte, Fin.eta]
    intro h
    apply hj
    have : (x j : ℤ) = y j := by omega
    exact_mod_cast this
  · intro j hj
    simp only [show ¬ j < n + 1 by omega, ↓reduceDIte]
  · intro s hs
    have h1 := congrFun hφ ⟨s, hs⟩
    simp only [φ] at h1
    rw [ZMod.intCast_eq_intCast_iff_dvd_sub] at h1
    have e : ∑ j ∈ Finset.range (n + 1),
        (if h : j < n + 1 then (x ⟨j, h⟩ : ℤ) - y ⟨j, h⟩ else 0) * κ s j
        = (∑ j : Fin (n + 1), (x j : ℤ) * κ s j) - ∑ j : Fin (n + 1), (y j : ℤ) * κ s j := by
      rw [Finset.sum_range, ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro j _
      simp only [Fin.is_lt, ↓reduceDIte]
      ring
    rw [e]
    have h2 := (dvd_sub_comm).1 h1
    simpa using h2
  · intro j hj
    have hj' : j < n + 1 := by omega
    simp only [hj', ↓reduceDIte]
    have h1 : x ⟨j, hj'⟩ ≤ ⌊R / w j⌋₊ := hxb ⟨j, hj'⟩
    have h2 : y ⟨j, hj'⟩ ≤ ⌊R / w j⌋₊ := hyb ⟨j, hj'⟩
    have h3 : |((x ⟨j, hj'⟩ : ℤ) - y ⟨j, hj'⟩ : ℤ)| ≤ (⌊R / w j⌋₊ : ℤ) := by
      rw [abs_le]; constructor <;> omega
    have h4 : (|(((x ⟨j, hj'⟩ : ℤ) - y ⟨j, hj'⟩ : ℤ) : ℝ)|) ≤ (⌊R / w j⌋₊ : ℝ) := by
      have := (Int.cast_le (R := ℝ)).2 h3
      simpa using this
    have h5 : (⌊R / w j⌋₊ : ℝ) ≤ R / w j := Nat.floor_le (div_nonneg hR (hw j).le)
    have h6 := mul_le_mul_of_nonneg_left (h4.trans h5) (hw j).le
    rw [mul_div_cancel₀ _ (hw j).ne'] at h6
    exact h6

section Forms

variable {m n : ℕ}

theorem mu_le (hnm : n ≤ m) (hn : 1 ≤ n) {s j : ℕ} (hs1 : 1 ≤ s) (hj : j ≤ n) :
    m * (m - 1) / 2 + m * s ≤ m * j + cexp (m + s - j) := by
  have hm : 1 ≤ m := by omega
  have hA := two_mul_tri_pred m
  have hC := two_mul_cexp (m + s - j)
  have hx : 1 ≤ m + s - j := by omega
  have key : m * (m - 1) + 2 * (m * s) ≤ 2 * (m * j) + (m + s - j) * (m + s - j - 1) := by
    have h1 : j ≤ m + s := by omega
    zify [hm, hx, h1]
    have h2 : (j : ℤ) ≤ m + s - 1 + 1 := by omega
    have : (0 : ℤ) ≤ ((s : ℤ) - j) * ((s : ℤ) - j - 1) := by
      rcases le_or_gt (j : ℤ) s with h | h
      · rcases eq_or_lt_of_le h with h' | h'
        · rw [h']; simp
        · exact mul_nonneg (by omega) (by omega)
      · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    nlinarith
  omega

theorem eex_split (_hn : 1 ≤ n) (hnm : n ≤ m) {s : ℕ} (hs1 : 1 ≤ s) (hsn : s ≤ n) :
    m * (m - 1) / 2 + m * s + (m + dd + 2) * (n + 1 - s) + (dd + 2) * (m + s) = Eex m n := by
  have hm : 1 ≤ m := by omega
  have hA := two_mul_tri_pred m
  have hB := two_mul_tri_succ m
  have hrel : m * (m + 1) = m * (m - 1) + 2 * m := by
    obtain ⟨m', rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show m ≠ 0 by omega)
    simp only [Nat.succ_eq_add_one, Nat.add_sub_cancel]
    ring
  obtain ⟨p, hp⟩ : ∃ p, n + 1 = s + p := ⟨n + 1 - s, by omega⟩
  have hp' : n + 1 - s = p := by omega
  have hmn : m * (n + 1) = m * s + m * p := by rw [hp]; ring
  have hB' : m * (m + 1) / 2 = m * (m - 1) / 2 + m := by omega
  unfold Eex
  rw [hp', hB']
  have hdd : dd = 16 := rfl
  rw [hdd]
  have e1 : m * n + m = m * s + m * p := by linarith [hmn, Nat.mul_succ m n]
  nlinarith

theorem form_exists (hnm : n ≤ m) (hn : 1 ≤ n) {s : ℕ} (hs1 : 1 ≤ s) (hsn : s ≤ n) :
    ∃ (μ N : ℕ) (κ : ℕ → ℤ),
      μ + (m + dd + 2) * (n + 1 - s) + (dd + 2) * (m + s) = Eex m n ∧
      ∀ a : ℕ → ℤ, gcoef (coeffQ m n a) (m + s) =
        2 ^ μ * ((∑ j ∈ Finset.range (n + 1), a j * κ j : ℤ) : ℚ) / 3 ^ N := by
  refine ⟨m * (m - 1) / 2 + m * s,
    ∑ j ∈ Finset.range (n + 1), (j * (m + n - j) + cexp (m + s - j)),
    fun j => 2 ^ (m * j + cexp (m + s - j) - (m * (m - 1) / 2 + m * s)) *
      3 ^ ((∑ j ∈ Finset.range (n + 1), (j * (m + n - j) + cexp (m + s - j)))
        - (j * (m + n - j) + cexp (m + s - j))),
    eex_split hn hnm hs1 hsn, ?_⟩
  intro a
  unfold gcoef
  rw [← Finset.sum_subset (Finset.range_mono (by omega : n + 1 ≤ m + s + 1))]
  · push_cast
    rw [Finset.mul_sum, Finset.sum_div]
    apply Finset.sum_congr rfl
    intro j hj
    have hjn : j ≤ n := by have := Finset.mem_range.1 hj; omega
    rw [coeffQ_coeff, ifp hjn]
    set N := ∑ j ∈ Finset.range (n + 1), (j * (m + n - j) + cexp (m + s - j)) with hN
    set μ := m * (m - 1) / 2 + m * s with hμ
    have h1 : μ ≤ m * j + cexp (m + s - j) := mu_le hnm hn hs1 hjn
    have h2 : j * (m + n - j) + cexp (m + s - j) ≤ N :=
      Finset.single_le_sum (f := fun j => j * (m + n - j) + cexp (m + s - j))
        (fun _ _ => Nat.zero_le _) hj
    obtain ⟨δ1, hδ1⟩ : ∃ δ, m * j + cexp (m + s - j) = μ + δ := ⟨_, (Nat.add_sub_of_le h1).symm⟩
    obtain ⟨δ2, hδ2⟩ : ∃ δ, N = j * (m + n - j) + cexp (m + s - j) + δ :=
      ⟨_, (Nat.add_sub_of_le h2).symm⟩
    clear_value μ N
    rw [hδ1, Nat.add_sub_cancel_left]
    rw [hδ2, Nat.add_sub_cancel_left]
    unfold fcoef
    rw [div_pow]
    have e : (2 : ℚ) ^ (m * j) * 2 ^ (cexp (m + s - j)) = 2 ^ μ * 2 ^ δ1 := by
      rw [← pow_add, hδ1, pow_add]
    rw [pow_add, pow_add]
    calc (2 : ℚ) ^ (m * j) * ↑(a j) / 3 ^ (j * (m + n - j)) *
          (2 ^ cexp (m + s - j) / 3 ^ cexp (m + s - j))
        = ((2 : ℚ) ^ (m * j) * 2 ^ (cexp (m + s - j))) * ↑(a j) /
            (3 ^ (j * (m + n - j)) * 3 ^ cexp (m + s - j)) := by
          field_simp
      _ = 2 ^ μ * 2 ^ δ1 * ↑(a j) / (3 ^ (j * (m + n - j)) * 3 ^ cexp (m + s - j)) := by rw [e]
      _ = _ := by
          field_simp
  · intro j _ hj
    rw [coeffQ_coeff, ifn (by have := Finset.mem_range.1 ‹j ∈ _›; simp at hj; omega)]
    simp

end Forms

section Counting

variable {m n : ℕ}

theorem tail_of_dvd {s μ N : ℕ} {κ : ℕ → ℤ} {a : ℕ → ℤ}
    (hμ : μ + (m + dd + 2) * (n + 1 - s) + (dd + 2) * (m + s) = Eex m n)
    (hdvd : (2 : ℤ) ^ ((m + dd + 2) * (n + 1 - s)) ∣ ∑ j ∈ Finset.range (n + 1), a j * κ j)
    (hform : gcoef (coeffQ m n a) (m + s) =
      2 ^ μ * ((∑ j ∈ Finset.range (n + 1), a j * κ j : ℤ) : ℚ) / 3 ^ N) :
    Dv ((Eex m n : ℤ) - ((dd : ℤ) + 2) * ((m + s : ℕ) : ℤ)) (gcoef (coeffQ m n a) (m + s)) := by
  obtain ⟨S, hS⟩ := hdvd
  rw [hform, hS]
  have h1 : Dv ((μ + (m + dd + 2) * (n + 1 - s) : ℕ) : ℤ)
      ((2 : ℚ) ^ (μ + (m + dd + 2) * (n + 1 - s)) * (S : ℚ)) := Dv_int_two_pow_mul _ S
  have h2 := Dv_div_three_pow h1 N
  have e : (2 : ℚ) ^ μ * (((2 : ℤ) ^ ((m + dd + 2) * (n + 1 - s)) * S : ℤ) : ℚ) / 3 ^ N
      = 2 ^ (μ + (m + dd + 2) * (n + 1 - s)) * (S : ℚ) / 3 ^ N := by
    push_cast; ring
  rw [e]
  refine Dv_mono ?_ h2
  have : ((Eex m n : ℕ) : ℤ) = ((μ + (m + dd + 2) * (n + 1 - s) + (dd + 2) * (m + s) : ℕ) : ℤ) := by
    rw [hμ]
  rw [this]
  push_cast
  linarith

/-! ### Real sums -/

theorem sum_id_real (n : ℕ) : ∑ j ∈ Finset.range (n + 1), (j : ℝ) = n * (n + 1) / 2 := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih]; push_cast; ring

theorem sum_sq_real (n : ℕ) :
    ∑ j ∈ Finset.range (n + 1), (j : ℝ) ^ 2 = n * (n + 1) * (2 * n + 1) / 6 := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih]; push_cast; ring

theorem sum_tail_nat (n : ℕ) : 2 * ∑ s ∈ Finset.range n, (n - s) = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have h1 : ∑ x ∈ Finset.range n, (n + 1 - x) = ∑ x ∈ Finset.range n, ((n - x) + 1) :=
      Finset.sum_congr rfl (fun x hx => by have := Finset.mem_range.1 hx; omega)
    rw [h1, Finset.sum_add_distrib]
    simp only [Finset.sum_const, Finset.card_range, smul_eq_mul, mul_one]
    have h2 : n + 1 - n = 1 := by omega
    rw [h2]
    nlinarith [ih]

/-- The real weight `w_j = 2^(mj) z^j / 3^(j(m+n-j))`. -/
noncomputable def wgt (m n j : ℕ) : ℝ := 2 ^ (m * j) * (zz : ℝ) ^ j / 3 ^ (j * (m + n - j))

theorem zz_real : (zz : ℝ) = 2 ^ (dd + 2) / 3 ^ (dd + 1) := by
  unfold zz; push_cast; rfl

theorem wgt_eq (m n j : ℕ) :
    wgt m n j = 2 ^ (m * j + (dd + 2) * j) / 3 ^ ((dd + 1) * j + j * (m + n - j)) := by
  unfold wgt
  rw [zz_real, div_pow, ← pow_mul, ← pow_mul, pow_add, pow_add]
  field_simp

theorem wgt_pos (m n j : ℕ) : 0 < wgt m n j := by
  rw [wgt_eq]; positivity

theorem log_wgt (m n j : ℕ) :
    Real.log (wgt m n j) = ((m * j + (dd + 2) * j : ℕ) : ℝ) * Real.log 2
      - (((dd + 1) * j + j * (m + n - j) : ℕ) : ℝ) * Real.log 3 := by
  rw [wgt_eq, Real.log_div (by positivity) (by positivity), Real.log_pow, Real.log_pow]

theorem log_three : Real.log 3 = alpha * Real.log 2 := by
  unfold alpha Real.logb
  have : Real.log 2 ≠ 0 := by positivity
  field_simp

theorem key_sum (_hnm : n ≤ m) :
    ∑ j ∈ Finset.range (n + 1), (Cval m n * Real.log 2 - Real.log (wgt m n j))
      = ((∑ s ∈ Finset.range n, (m + dd + 2) * (n - s) : ℕ) : ℝ) * Real.log 2 := by
  have hI : ((∑ s ∈ Finset.range n, (m + dd + 2) * (n - s) : ℕ) : ℝ)
      = (m + dd + 2) * ((n : ℝ) * (n + 1) / 2) := by
    rw [← Finset.mul_sum, Nat.cast_mul]
    have := sum_tail_nat n
    have h2 : (2 : ℝ) * ((∑ s ∈ Finset.range n, (n - s) : ℕ) : ℝ) = n * (n + 1) := by
      exact_mod_cast this
    have h3 : ((m + dd + 2 : ℕ) : ℝ) = m + dd + 2 := by push_cast; ring
    rw [h3]
    congr 1
    linarith [h2]
  have hterm : ∀ j ∈ Finset.range (n + 1),
      Cval m n * Real.log 2 - Real.log (wgt m n j)
      = Real.log 2 * (Cval m n - (m + dd + 2) * (j : ℝ)
          + alpha * ((dd + 1 + m + n) * (j : ℝ) - (j : ℝ) ^ 2)) := by
    intro j hj
    have hjn : j ≤ n := by have := Finset.mem_range.1 hj; omega
    have hc : ((m + n - j : ℕ) : ℝ) = m + n - j := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    rw [log_wgt, log_three]
    push_cast [Nat.cast_add, Nat.cast_mul]
    rw [hc]
    ring
  rw [Finset.sum_congr rfl hterm, ← Finset.mul_sum, hI]
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_const,
    Finset.card_range, nsmul_eq_mul]
  rw [sum_id_real, sum_sq_real]
  unfold Cval
  push_cast
  ring

theorem prod_ratio (hnm : n ≤ m) :
    ∏ j ∈ Finset.range (n + 1), ((2 : ℝ) ^ (Cval m n) / wgt m n j)
      = (2 : ℝ) ^ (∑ s ∈ Finset.range n, (m + dd + 2) * (n - s)) := by
  have h1 : ∀ j ∈ Finset.range (n + 1), (2 : ℝ) ^ (Cval m n) / wgt m n j
      = Real.exp (Cval m n * Real.log 2 - Real.log (wgt m n j)) := by
    intro j _
    rw [Real.exp_sub, Real.exp_log (wgt_pos m n j), ← Real.log_rpow (by norm_num : (0 : ℝ) < 2),
      Real.exp_log (by positivity)]
  rw [Finset.prod_congr rfl h1, ← Real.exp_sum, key_sum hnm]
  rw [← Real.exp_log (by positivity : (0 : ℝ) < 2 ^ (∑ s ∈ Finset.range n, (m + dd + 2) * (n - s))),
    Real.log_pow]

theorem count_ineq (hnm : n ≤ m) :
    (2 : ℝ) ^ (∑ s ∈ Finset.range n, (m + dd + 2) * (n - s))
      < ∏ j ∈ Finset.range (n + 1), ((⌊(2 : ℝ) ^ (Cval m n) / wgt m n j⌋₊ : ℝ) + 1) := by
  rw [← prod_ratio hnm]
  apply Finset.prod_lt_prod_of_nonempty₀
  · intro j _
    have := wgt_pos m n j
    positivity
  · intro j _
    exact Nat.lt_floor_add_one _
  · exact ⟨0, by simp⟩

end Counting

section Kernel

variable {m n : ℕ}

theorem Wq_term (a : ℕ → ℤ) (j : ℕ) :
    (((|(coeffQ m n a).coeff j| * zz ^ j : ℚ)) : ℝ) = wgt m n j * |(a j : ℝ)|
      ∨ n < j := by
  by_cases hj : j ≤ n
  · left
    rw [coeffQ_coeff, ifp hj]
    unfold wgt
    push_cast
    rw [abs_div, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ (m * j)),
      abs_of_pos (by positivity : (0 : ℝ) < 3 ^ (j * (m + n - j)))]
    ring
  · right; omega

theorem kernel_exists (hnm : n ≤ m) (hn : 1 ≤ n) :
    ∃ a : ℕ → ℤ, Good m n 0 (((n : ℝ) + 1) * (2 : ℝ) ^ (Cval m n)) (coeffQ m n a) := by
  have hf : ∀ s : ℕ, ∃ (μ N : ℕ) (κ : ℕ → ℤ), s < n →
      (μ + (m + dd + 2) * (n + 1 - (s + 1)) + (dd + 2) * (m + (s + 1)) = Eex m n ∧
        ∀ a : ℕ → ℤ, gcoef (coeffQ m n a) (m + (s + 1)) =
          2 ^ μ * ((∑ j ∈ Finset.range (n + 1), a j * κ j : ℤ) : ℚ) / 3 ^ N) := by
    intro s
    by_cases hs : s < n
    · obtain ⟨μ, N, κ, h1, h2⟩ := form_exists hnm hn (s := s + 1) (by omega) (by omega)
      exact ⟨μ, N, κ, fun _ => ⟨h1, h2⟩⟩
    · exact ⟨0, 0, fun _ => 0, fun h => absurd h hs⟩
  choose μ N κ hspec using hf
  have hcount := count_ineq (m := m) (n := n) hnm
  obtain ⟨a, ⟨j0, hj0, hj0ne⟩, ha0, hdvd, hw⟩ :=
    pigeon n (fun s => (m + dd + 2) * (n - s)) κ (wgt m n) (wgt_pos m n)
      ((2 : ℝ) ^ (Cval m n)) (by positivity) hcount
  refine ⟨a, ?_, ⟨a, fun j hj => ha0 j (by omega), fun j => ?_⟩, ?_, ?_⟩
  · intro h
    have h2 : (coeffQ m n a).coeff j0 ≠ 0 := by
      rw [coeffQ_coeff, ifp hj0]
      exact div_ne_zero (mul_ne_zero (by positivity) (by exact_mod_cast hj0ne)) (by positivity)
    apply h2
    rw [h]; simp
  · rw [coeffQ_coeff]
    by_cases hj : j ≤ n
    · rw [ifp hj]
    · rw [ifn hj, ha0 j (by omega)]; simp
  · intro k hk hkL
    obtain ⟨s, rfl⟩ : ∃ s, k = m + (s + 1) := ⟨k - m - 1, by omega⟩
    have hs : s < n := by omega
    obtain ⟨hμ, hform⟩ := hspec s hs
    have := tail_of_dvd (hμ) (a := a) (by simpa [show n + 1 - (s + 1) = n - s by omega] using hdvd s hs) (hform a)
    simpa using this
  · simp only [zero_mul, pow_zero, mul_one, Nat.descFactorial_zero, Nat.cast_one, one_mul]
    unfold Wq
    rw [Rat.cast_sum]
    calc ∑ j ∈ Finset.range (n + 1), (((|(coeffQ m n a).coeff j| * zz ^ j : ℚ)) : ℝ)
        ≤ ∑ j ∈ Finset.range (n + 1), (2 : ℝ) ^ (Cval m n) := by
          apply Finset.sum_le_sum
          intro j hj
          have hjn : j ≤ n := by have := Finset.mem_range.1 hj; omega
          rcases Wq_term (m := m) (n := n) a j with h | h
          · rw [h]; exact hw j hjn
          · omega
      _ = ((n : ℝ) + 1) * (2 : ℝ) ^ (Cval m n) := by
          simp

end Kernel

section Final

variable {m n T : ℕ}

theorem tri_cast (x : ℕ) : ((x * (x - 1) : ℕ) : ℤ) = (x : ℤ) * ((x : ℤ) - 1) := by
  rcases x with _ | x
  · simp
  · push_cast
    ring

theorem Hex_eq (_hm : 1 ≤ m) :
    2 * Hex m n = m * (m - 1) + n * (n + 1) + 2 * ((dd + 1) * m) + 2 * sqrtSum m := by
  have hA := two_mul_tri_pred m
  have hB := two_mul_tri_succ n
  unfold Hex
  omega

theorem denom_poly (m n T j k d1 : ℤ) (hT0 : 0 ≤ T) (_hTn : T ≤ n) (_hnm : n ≤ m) (_hj0 : 0 ≤ j)
    (hj : j ≤ n - T) (hk : k ≤ m - T) (hjk : j ≤ k) (hd : 0 ≤ d1) :
    2 * (j * (m + n - j)) + (k - j) * (k - j - 1) + 2 * (d1 * k)
      + 2 * (T * (m - n + d1) + T * T) ≤ m * (m - 1) + n * (n + 1) + 2 * (d1 * m) := by
  have ha : 0 ≤ (m - T) - k := by omega
  have hx : 0 ≤ k - j := by omega
  have hδ : 0 ≤ (n - T) - j := by omega
  have p1 : 0 ≤ ((m - T) - k) * (2 * (k - j) + ((m - T) - k) - 1) := by
    rcases eq_or_lt_of_le ha with h | h
    · rw [← h]; simp
    · exact mul_nonneg ha (by omega)
  have p2 : 0 ≤ ((n - T) - j) * (4 * T + ((n - T) - j) + 1) :=
    mul_nonneg hδ (by omega)
  nlinarith [p1, p2, mul_nonneg hd ha]

theorem denom_bound (hnm : n ≤ m) (hT : T ≤ n) {j k : ℕ} (hj : j ≤ n - T) (hk : k ≤ m - T)
    (hjk : j ≤ k) :
    j * (m + n - j) + cexp (k - j) + (dd + 1) * k + (T * (m - n + dd + 1) + T * T)
      ≤ Hex m n := by
  have hm : 1 ≤ m ∨ m = 0 := by omega
  have hsq : sqrtSum (k - j) ≤ sqrtSum m := sqrtSum_mono (by omega)
  have hH : 2 * Hex m n = m * (m - 1) + n * (n + 1) + 2 * ((dd + 1) * m) + 2 * sqrtSum m := by
    rcases hm with hm | hm
    · exact Hex_eq hm
    · subst hm
      have : n = 0 := by omega
      subst this
      simp [Hex, sqrtSum]
  have hc : 2 * cexp (k - j) ≤ (k - j) * (k - j - 1) + 2 * sqrtSum m := by
    have := two_mul_tri_pred (k - j)
    unfold cexp
    omega
  have key : 2 * (j * (m + n - j)) + (k - j) * (k - j - 1) + 2 * ((dd + 1) * k)
      + 2 * (T * (m - n + dd + 1) + T * T) ≤ m * (m - 1) + n * (n + 1) + 2 * ((dd + 1) * m) := by
    have e1 : ((m + n - j : ℕ) : ℤ) = m + n - j := by omega
    have e2 : ((m - n : ℕ) : ℤ) = m - n := by omega
    have h := denom_poly m n T j k (dd + 1) (by omega) (by omega) (by omega) (by omega)
      (by omega) (by omega) (by omega) (by omega)
    have t1 := tri_cast (k - j)
    have t2 := tri_cast m
    have e3 : ((k - j : ℕ) : ℤ) = k - j := by omega
    rw [e3] at t1
    obtain ⟨P1, hP1⟩ : ∃ P1, P1 = (k - j) * (k - j - 1) := ⟨_, rfl⟩
    obtain ⟨P2, hP2⟩ : ∃ P2, P2 = m * (m - 1) := ⟨_, rfl⟩
    rw [← hP1] at t1 ⊢
    rw [← hP2] at t2 ⊢
    zify
    rw [e1, e2, t1, t2]
    nlinarith [h]
  omega

end Final

section Integrality

variable {m n T : ℕ} {Q : ℚ[X]} {a : ℕ → ℤ}

/-- The ternary clearing exponent of the `T`-th stage. -/
def Nexp (m n T : ℕ) : ℕ := Hex m n - (T * (m - n + dd + 1) + T * T)

theorem Nexp_add (hnm : n ≤ m) (hT : T ≤ n) :
    Nexp m n T + (T * (m - n + dd + 1) + T * T) = Hex m n := by
  have := denom_bound hnm hT (j := 0) (k := 0) (by omega) (by omega) le_rfl
  unfold Nexp
  omega

theorem term_int (N' j : ℕ) (aj : ℤ) (hle : j * (m + n - j) + (dd + 1) * j ≤ N') :
    (3 : ℚ) ^ N' * ((2 : ℚ) ^ (m * j) * aj / 3 ^ (j * (m + n - j)) * zz ^ j)
      ∈ (Int.castRingHom ℚ).range := by
  obtain ⟨δ, hδ⟩ : ∃ δ, N' = j * (m + n - j) + (dd + 1) * j + δ := ⟨_, (Nat.add_sub_of_le hle).symm⟩
  refine ⟨aj * 2 ^ (m * j + (dd + 2) * j) * 3 ^ δ, ?_⟩
  rw [hδ]
  unfold zz
  rw [div_pow, ← pow_mul, ← pow_mul]
  simp only [eq_intCast, Int.cast_mul, Int.cast_pow, Int.cast_ofNat]
  simp only [pow_add]
  field_simp

theorem term_int2 (N j k : ℕ) (aj : ℤ)
    (hle : j * (m + n - j) + cexp (k - j) + (dd + 1) * k ≤ N) :
    (3 : ℚ) ^ N * ((2 : ℚ) ^ (m * j) * aj / 3 ^ (j * (m + n - j)) * fcoef (k - j) * zz ^ k)
      ∈ (Int.castRingHom ℚ).range := by
  obtain ⟨δ, hδ⟩ : ∃ δ, N = j * (m + n - j) + cexp (k - j) + (dd + 1) * k + δ :=
    ⟨_, (Nat.add_sub_of_le hle).symm⟩
  refine ⟨aj * 2 ^ (m * j + cexp (k - j) + (dd + 2) * k) * 3 ^ δ, ?_⟩
  rw [hδ]
  unfold zz fcoef
  rw [div_pow, div_pow, ← pow_mul, ← pow_mul]
  simp only [eq_intCast, Int.cast_mul, Int.cast_pow, Int.cast_ofNat]
  simp only [pow_add]
  field_simp

theorem int_Q (hnm : n ≤ m) (hT : T ≤ n) (ha0 : ∀ j, n - T < j → a j = 0)
    (haQ : ∀ j, Q.coeff j = (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j))) :
    ∃ y : ℤ, (y : ℚ) = 3 ^ (Nexp m n T + dd) * Q.eval zz := by
  have hdeg := natDegree_le_of_prof ha0 haQ
  have hmem : (3 : ℚ) ^ (Nexp m n T + dd) * Q.eval zz ∈ (Int.castRingHom ℚ).range := by
    rw [eval_eq_sum_of_deg hdeg (show n - T ≤ n by omega), Finset.mul_sum]
    apply Subring.sum_mem
    intro j hj
    by_cases hjT : j ≤ n - T
    · rw [haQ j]
      refine term_int _ j (a j) ?_
      have := denom_bound hnm hT (j := j) (k := j) hjT (by omega) le_rfl
      have h2 := Nexp_add hnm hT
      rw [Nat.sub_self, cexp_zero] at this
      omega
    · rw [haQ j, ha0 j (by omega)]
      simp
  obtain ⟨y, hy⟩ := hmem
  exact ⟨y, by simpa using hy⟩

theorem int_P (hnm : n ≤ m) (hT : T ≤ n) (ha0 : ∀ j, n - T < j → a j = 0)
    (haQ : ∀ j, Q.coeff j = (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j))) :
    ∃ y : ℤ, (y : ℚ) = 3 ^ (Nexp m n T) * (truncProd (m - T) Q).eval zz := by
  have hmem : (3 : ℚ) ^ (Nexp m n T) * (truncProd (m - T) Q).eval zz
      ∈ (Int.castRingHom ℚ).range := by
    rw [eval_truncProd, Finset.mul_sum]
    apply Subring.sum_mem
    intro k hk
    unfold gcoef
    rw [Finset.sum_mul, Finset.mul_sum]
    apply Subring.sum_mem
    intro j hj
    have hk' : k ≤ m - T := by have := Finset.mem_range.1 hk; omega
    have hj' : j ≤ k := by have := Finset.mem_range.1 hj; omega
    by_cases hjT : j ≤ n - T
    · rw [haQ j]
      refine term_int2 _ j k (a j) ?_
      have := denom_bound hnm hT hjT hk' hj'
      have h2 := Nexp_add hnm hT
      omega
    · rw [haQ j, ha0 j (by omega)]
      simp
  obtain ⟨y, hy⟩ := hmem
  exact ⟨y, by simpa using hy⟩

end Integrality

section Bounds

variable {m n T : ℕ} {Q : ℚ[X]}

theorem fcoef_le_one (i : ℕ) : fcoef i ≤ 1 := by
  unfold fcoef
  exact pow_le_one₀ (by norm_num) (by norm_num)

theorem fcoef_nonneg (i : ℕ) : 0 ≤ fcoef i := by
  unfold fcoef; positivity

theorem abs_eval_Q (hdeg : Q.natDegree ≤ n) : |Q.eval zz| ≤ Wq n Q := by
  rw [eval_eq_sum_of_deg (t := 0) (n := n) (by simpa using hdeg) (N := n) (by omega)]
  unfold Wq
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) (le_of_eq ?_)
  apply Finset.sum_congr rfl
  intro k _
  rw [abs_mul, abs_of_pos (pow_pos zz_pos k)]

theorem sum_range_le_Wq (hq : ∀ j, n < j → Q.coeff j = 0) (M : ℕ) :
    ∑ j ∈ Finset.range (M + 1), |Q.coeff j| * zz ^ j ≤ Wq n Q := by
  unfold Wq
  by_cases hMn : M ≤ n
  · exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (by omega))
      (fun _ _ _ => mul_nonneg (abs_nonneg _) (pow_pos zz_pos _).le)
  · push Not at hMn
    refine le_of_eq (Finset.sum_subset (Finset.range_mono (by omega)) ?_).symm
    intro j _ hj
    have : n < j := by simpa using hj
    rw [hq j this]; simp

theorem sum_zz_le_two (N : ℕ) : ∑ i ∈ Finset.range N, zz ^ i ≤ 2 := by
  have h1 : ∑ i ∈ Finset.range N, zz ^ i ≤ ∑ i ∈ Finset.range N, (1 / 2 : ℚ) ^ i := by
    apply Finset.sum_le_sum
    intro i _
    exact pow_le_pow_left₀ zz_pos.le zz_lt_half.le i
  have h2 : ∑ i ∈ Finset.range N, (1 / 2 : ℚ) ^ i ≤ 2 := by
    have := sum_geometric_two_le N
    have h3 : ((∑ i ∈ Finset.range N, (1 / 2 : ℝ) ^ i : ℝ)) = ((∑ i ∈ Finset.range N, (1 / 2 : ℚ) ^ i : ℚ) : ℝ) := by
      push_cast; rfl
    rw [h3] at this
    exact_mod_cast this
  linarith

theorem abs_eval_P (hq : ∀ j, n < j → Q.coeff j = 0) (M : ℕ) :
    |(truncProd M Q).eval zz| ≤ 2 * Wq n Q := by
  rw [eval_truncProd]
  have h1 : ∀ k ∈ Finset.range (M + 1), |gcoef Q k * zz ^ k|
      ≤ ∑ j ∈ Finset.range (k + 1), (|Q.coeff j| * zz ^ j) * zz ^ (k - j) := by
    intro k _
    unfold gcoef
    rw [Finset.sum_mul]
    refine le_trans (Finset.abs_sum_le_sum_abs _ _) (Finset.sum_le_sum ?_)
    intro j hj
    have hjk : j ≤ k := by have := Finset.mem_range.1 hj; omega
    have hzk : zz ^ k = zz ^ j * zz ^ (k - j) := by rw [← pow_add]; congr 1; omega
    rw [abs_mul, abs_mul, abs_of_pos (pow_pos zz_pos k), abs_of_nonneg (fcoef_nonneg _), hzk]
    have := fcoef_le_one (k - j)
    have h0 : 0 ≤ |Q.coeff j| * (zz ^ j * zz ^ (k - j)) :=
      mul_nonneg (abs_nonneg _) (mul_pos (pow_pos zz_pos _) (pow_pos zz_pos _)).le
    calc |Q.coeff j| * fcoef (k - j) * (zz ^ j * zz ^ (k - j))
        = fcoef (k - j) * (|Q.coeff j| * (zz ^ j * zz ^ (k - j))) := by ring
      _ ≤ 1 * (|Q.coeff j| * (zz ^ j * zz ^ (k - j))) :=
          mul_le_mul_of_nonneg_right this h0
      _ = |Q.coeff j| * zz ^ j * zz ^ (k - j) := by ring
  calc |∑ k ∈ Finset.range (M + 1), gcoef Q k * zz ^ k|
      ≤ ∑ k ∈ Finset.range (M + 1), |gcoef Q k * zz ^ k| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ k ∈ Finset.range (M + 1),
          ∑ j ∈ Finset.range (k + 1), (|Q.coeff j| * zz ^ j) * zz ^ (k - j) :=
        Finset.sum_le_sum h1
    _ = ∑ j ∈ Finset.range (M + 1), ∑ i ∈ Finset.range (M + 1 - j),
          (|Q.coeff j| * zz ^ j) * zz ^ i :=
        Finset.sum_range_diag_flip (M + 1) (fun j i => (|Q.coeff j| * zz ^ j) * zz ^ i)
    _ ≤ ∑ j ∈ Finset.range (M + 1), (|Q.coeff j| * zz ^ j) * 2 := by
        apply Finset.sum_le_sum
        intro j _
        rw [← Finset.mul_sum]
        exact mul_le_mul_of_nonneg_left (sum_zz_le_two _)
          (mul_nonneg (abs_nonneg _) (pow_pos zz_pos j).le)
    _ = 2 * ∑ j ∈ Finset.range (M + 1), |Q.coeff j| * zz ^ j := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro j _; ring
    _ ≤ 2 * Wq n Q := by
        have := sum_range_le_Wq hq M
        linarith

end Bounds

section TwoAdic

variable {m n T : ℕ} {Q : ℚ[X]} {W0 : ℝ}

theorem big_poly (m n j k d2 : ℤ) (hm : 0 ≤ m) (hjn : j ≤ n) (hk : m + n + 1 ≤ k) (hd : 0 ≤ d2) :
    m * (m + 1) + 2 * m * n + 2 * d2 * (m + n + 1) ≤ 2 * m * j + (k - j) * (k - j - 1) + 2 * d2 * k := by
  have he : 0 ≤ k - (m + n + 1) := by omega
  have hb : 0 ≤ n - j := by omega
  nlinarith [mul_nonneg hm he, mul_nonneg hd he, mul_nonneg he hb, mul_nonneg hb hb,
    mul_nonneg he he]

theorem big_ineq (_hnm : n ≤ m) {j k : ℕ} (hj : j ≤ n) (hk : m + n + 1 ≤ k) :
    Eex m n ≤ m * j + cexp (k - j) + (dd + 2) * k := by
  have h1 := two_mul_tri_succ m
  have h2 := two_mul_cexp (k - j)
  have h3 : ((k - j) * (k - j - 1) : ℕ) = (k - j) * (k - j - 1) := rfl
  have key : m * (m + 1) + 2 * m * n + 2 * (dd + 2) * (m + n + 1)
      ≤ 2 * m * j + (k - j) * (k - j - 1) + 2 * (dd + 2) * k := by
    have h := big_poly m n j k (dd + 2) (by omega) (by omega) (by omega) (by omega)
    have t1 := tri_cast (k - j)
    have e3 : ((k - j : ℕ) : ℤ) = k - j := by omega
    rw [e3] at t1
    obtain ⟨P1, hP1⟩ : ∃ P1, P1 = (k - j) * (k - j - 1) := ⟨_, rfl⟩
    rw [← hP1] at t1 ⊢
    zify
    rw [t1]
    nlinarith [h]
  unfold Eex
  nlinarith [key]

theorem Eex_le_Kn : Eex m n ≤ Kn (m + n + 1) := by
  rw [Kn_eq]
  have h1 := two_mul_tri_succ m
  have h2 := two_mul_cexp (m + n + 1)
  unfold Eex
  have : (m + n + 1) * (m + n + 1 - 1) = m * (m + 1) + 2 * m * n + n * (n + 1) := by
    simp only [Nat.add_sub_cancel]; ring
  rw [this] at h2
  nlinarith [h1, h2, Nat.zero_le (n * (n + 1))]

theorem Dv_fcoef (i : ℕ) : Dv (cexp i : ℤ) (fcoef i) := by
  unfold fcoef
  rw [div_pow]
  have : Dv (cexp i : ℤ) ((2 : ℚ) ^ cexp i) := by unfold Dv; rw [norm_two_pow]
  exact Dv_div_three_pow this _

end TwoAdic

section TwoAdic2

variable {m n T : ℕ} {Q : ℚ[X]} {W0 : ℝ}

theorem Dv_coeff {a : ℕ → ℤ} (haQ : ∀ j, Q.coeff j = (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j)))
    (j : ℕ) : Dv ((m * j : ℕ) : ℤ) (Q.coeff j) := by
  rw [haQ j]
  exact Dv_div_three_pow (Dv_int_two_pow_mul (m * j) (a j)) _

theorem Dv_eval_Q {a : ℕ → ℤ} (ha0 : ∀ j, n - T < j → a j = 0)
    (haQ : ∀ j, Q.coeff j = (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j))) :
    Dv 0 (Q.eval zz) := by
  have hdeg := natDegree_le_of_prof ha0 haQ
  rw [eval_eq_sum_of_deg hdeg (show n - T ≤ n by omega)]
  apply Dv_sum
  intro k _
  have h := Dv_mul (Dv_coeff haQ k) (Dv_zz_pow k)
  refine Dv_mono ?_ h
  push_cast
  have : (0 : ℤ) ≤ m * k := by positivity
  have : (0 : ℤ) ≤ ((dd : ℤ) + 2) * k := by positivity
  linarith

theorem Fpoly_facts (L : ℕ) :
    ((∑ i ∈ Finset.range L, C (fcoef i) * X ^ i : ℚ[X]).eval zz = Fp L) ∧
    (∀ i, (∑ i ∈ Finset.range L, C (fcoef i) * X ^ i : ℚ[X]).coeff i
      = if i < L then fcoef i else 0) := by
  constructor
  · simp [Fp, eval_finsetSum]
  · intro i
    rw [finsetSum_coeff]
    simp only [coeff_C_mul, coeff_X_pow]
    by_cases hi : i < L
    · rw [ifp hi, Finset.sum_eq_single i]
      · simp
      · intro b _ hb; simp [Ne.symm hb]
      · intro h; exact absurd (Finset.mem_range.2 hi) h
    · rw [ifn hi]
      apply Finset.sum_eq_zero
      intro b hb
      have : b ≠ i := by
        intro h; subst h; exact hi (Finset.mem_range.1 hb)
      simp [Ne.symm this]

theorem residual_dv (hnm : n ≤ m) (hTn : T ≤ n) (hG : Good m n T W0 Q) :
    Dv ((Eex m n : ℤ) - (T : ℤ) * ((m : ℤ) + dd + 2))
      (Q.eval zz * Fp (m + n + 1) - (truncProd (m - T) Q).eval zz) := by
  obtain ⟨hQ0, ⟨a, ha0, haQ⟩, hT, hW⟩ := hG
  have hdeg := natDegree_le_of_prof ha0 haQ
  obtain ⟨hFe, hFc⟩ := Fpoly_facts (m + n + 1)
  set Fp' : ℚ[X] := ∑ i ∈ Finset.range (m + n + 1), C (fcoef i) * X ^ i with hFp'
  have hFdeg : Fp'.natDegree ≤ m + n + 1 - 1 := by
    rw [natDegree_le_iff_coeff_eq_zero]
    intro N hN
    rw [hFc N, ifn (by omega)]
  have hcdeg : (Q * Fp').natDegree < n + (m + n + 1) := by
    have := natDegree_mul_le (p := Q) (q := Fp')
    omega
  have hcoef : ∀ k, (Q * Fp').coeff k = ∑ j ∈ Finset.range (k + 1),
      Q.coeff j * (if k - j < m + n + 1 then fcoef (k - j) else 0) := by
    intro k
    rw [coeff_mul,
      Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => Q.coeff i * Fp'.coeff j) k]
    apply Finset.sum_congr rfl
    intro j _
    rw [hFc]
  have hev : Q.eval zz * Fp (m + n + 1)
      = ∑ k ∈ Finset.range (n + (m + n + 1)), (Q * Fp').coeff k * zz ^ k := by
    rw [← hFe, ← eval_mul, eval_eq_sum_range' hcdeg]
  have hsplit := Finset.sum_range_add_sum_Ico (fun k => (Q * Fp').coeff k * zz ^ k)
    (show m - T + 1 ≤ n + (m + n + 1) by omega)
  have hhead : ∑ k ∈ Finset.range (m - T + 1), (Q * Fp').coeff k * zz ^ k
      = (truncProd (m - T) Q).eval zz := by
    rw [eval_truncProd]
    apply Finset.sum_congr rfl
    intro k hk
    have hk' : k ≤ m - T := by have := Finset.mem_range.1 hk; omega
    rw [hcoef k]
    unfold gcoef
    congr 1
    apply Finset.sum_congr rfl
    intro j hj
    rw [ifp (by omega)]
  have hres : Q.eval zz * Fp (m + n + 1) - (truncProd (m - T) Q).eval zz
      = ∑ k ∈ Finset.Ico (m - T + 1) (n + (m + n + 1)), (Q * Fp').coeff k * zz ^ k := by
    rw [hev, ← hsplit, hhead]
    ring
  rw [hres]
  apply Dv_sum
  intro k hk
  have hk' := Finset.mem_Ico.1 hk
  by_cases hkL : k < m + n + 1
  · -- the lattice conditions
    have hck : (Q * Fp').coeff k = gcoef Q k := by
      rw [hcoef k]
      unfold gcoef
      apply Finset.sum_congr rfl
      intro j hj
      rw [ifp (by omega)]
    rw [hck]
    have h1 := Dv_mul (hT k (by omega) hkL) (Dv_zz_pow k)
    refine Dv_mono ?_ h1
    linarith
  · push Not at hkL
    rw [hcoef k, Finset.sum_mul]
    apply Dv_sum
    intro j hj
    by_cases hjn : j ≤ n
    · have h1 := Dv_mul (Dv_coeff haQ j) (Dv_zz_pow k)
      by_cases hkj : k - j < m + n + 1
      · rw [ifp hkj]
        have h2 := Dv_mul h1 (Dv_fcoef (k - j))
        have hineq := big_ineq hnm hjn hkL (j := j)
        rw [show Q.coeff j * fcoef (k - j) * zz ^ k = Q.coeff j * zz ^ k * fcoef (k - j) by ring]
        refine Dv_mono ?_ h2
        have : ((Eex m n : ℕ) : ℤ) ≤ ((m * j + cexp (k - j) + (dd + 2) * k : ℕ) : ℤ) := by
          exact_mod_cast hineq
        push_cast at this ⊢
        have : (0 : ℤ) ≤ T * ((m : ℤ) + dd + 2) := by positivity
        linarith
      · rw [ifn hkj]
        simp only [mul_zero, zero_mul]
        exact Dv_zero _
    · have : Q.coeff j = 0 := by rw [haQ j, ha0 j (by omega)]; simp
      rw [this]
      simp only [zero_mul]
      exact Dv_zero _

end TwoAdic2

section FinalPair

variable {m n T : ℕ} {Q : ℚ[X]} {W0 : ℝ}

theorem theta_dv (hnm : n ≤ m) (hTn : T ≤ n) (hG : Good m n T W0 Q) {u0 : ℤ}
    (hu : Realizes (m + n + 1) u0) :
    Dv ((Eex m n : ℤ) - (T : ℤ) * ((m : ℤ) + dd + 2))
      ((3 : ℚ) ^ dd * Q.eval zz * u0 + (truncProd (m - T) Q).eval zz) := by
  obtain ⟨uL, hs⟩ := source_identity hu
  have hres := residual_dv hnm hTn hG
  obtain ⟨hQ0, ⟨a, ha0, haQ⟩, hT, hW⟩ := hG
  have hX := Dv_eval_Q ha0 haQ
  have h3 : (3 : ℚ) ^ Pn (m + n + 1) ≠ 0 := by positivity
  have h1 : (3 : ℚ) ^ dd * u0 + Fp (m + n + 1)
      = (2 : ℚ) ^ Kn (m + n + 1) * ((3 ^ dd * uL : ℤ) : ℚ) / 3 ^ Pn (m + n + 1) := by
    push_cast
    field_simp
    linear_combination hs
  have h2 : Dv (Kn (m + n + 1) : ℤ)
      (Q.eval zz * ((3 : ℚ) ^ dd * u0 + Fp (m + n + 1))) := by
    rw [h1]
    have := Dv_mul hX (Dv_div_three_pow (Dv_int_two_pow_mul (Kn (m + n + 1)) (3 ^ dd * uL))
      (Pn (m + n + 1)))
    rw [mul_div_assoc] at this
    simpa [mul_div_assoc] using this
  have hE : (Eex m n : ℤ) ≤ (Kn (m + n + 1) : ℤ) := by exact_mod_cast Eex_le_Kn
  have h4 : Dv ((Eex m n : ℤ) - (T : ℤ) * ((m : ℤ) + dd + 2))
      (Q.eval zz * ((3 : ℚ) ^ dd * u0 + Fp (m + n + 1))) := by
    refine Dv_mono ?_ h2
    have : (0 : ℤ) ≤ T * ((m : ℤ) + dd + 2) := by positivity
    linarith
  have e : (3 : ℚ) ^ dd * Q.eval zz * u0 + (truncProd (m - T) Q).eval zz
      = Q.eval zz * ((3 : ℚ) ^ dd * u0 + Fp (m + n + 1))
        - (Q.eval zz * Fp (m + n + 1) - (truncProd (m - T) Q).eval zz) := by ring
  rw [e]
  exact Dv_sub h4 hres

theorem Wq_nonneg (n : ℕ) (Q : ℚ[X]) : 0 ≤ Wq n Q := by
  unfold Wq
  exact Finset.sum_nonneg (fun _ _ => mul_nonneg (abs_nonneg _) (pow_pos zz_pos _).le)

theorem norm_nat_two (g : ℕ) (hg : g ≠ 0) :
    padicNorm 2 (g : ℚ) = (2 : ℚ) ^ (-(padicValNat 2 g : ℤ)) := by
  have hq : (g : ℚ) ≠ 0 := by exact_mod_cast hg
  rw [padicNorm.eq_zpow_of_nonzero hq, padicValRat.of_nat]
  push_cast; rfl

theorem final_pair (hnm : n ≤ m) (hTn : T ≤ n) (hG : Good m n T W0 Q)
    (hnv : ¬ (Q.eval zz = 0 ∧ (truncProd (m - T) Q).eval zz = 0)) :
    ∃ (A B : ℤ) (k : ℕ), Int.gcd A B = 1 ∧ (A ≠ 0 ∨ B ≠ 0) ∧
      (∃ lam : ℚ, 0 < lam ∧ (A : ℚ) = lam * 3 ^ dd * Q.eval zz ∧
        (B : ℚ) = lam * (truncProd (m - T) Q).eval zz) ∧
      (∀ u0 : ℤ, Realizes (m + n + 1) u0 →
        v2Ge (A * u0 + B) ((Eex m n : ℤ) - (T : ℤ) * ((m : ℤ) + dd + 2) - k)) ∧
      ((max |A| |B| : ℤ) : ℚ) * 2 ^ k ≤ 3 ^ (Nexp m n T + dd) * Wq n Q := by
  have hG' := hG
  obtain ⟨hQ0, ⟨a, ha0, haQ⟩, hT, hW⟩ := hG
  obtain ⟨y1, hy1⟩ := int_Q hnm hTn ha0 haQ
  obtain ⟨y2, hy2⟩ := int_P hnm hTn ha0 haQ
  have hdeg := natDegree_le_of_prof ha0 haQ
  set N := Nexp m n T with hN
  set X := Q.eval zz with hX
  set P := (truncProd (m - T) Q).eval zz with hP
  have h3N : (3 : ℚ) ^ N ≠ 0 := by positivity
  have h3Nd : (3 : ℚ) ^ (N + dd) ≠ 0 := by positivity
  have hne : y1 ≠ 0 ∨ y2 ≠ 0 := by
    by_contra h
    push Not at h
    apply hnv
    rw [h.1] at hy1
    rw [h.2] at hy2
    constructor
    · simpa [h3Nd] using hy1.symm
    · simpa [h3N] using hy2.symm
  have hgpos : 0 < Int.gcd y1 y2 := by
    rcases hne with h | h
    · exact Int.gcd_pos_of_ne_zero_left _ h
    · exact Int.gcd_pos_of_ne_zero_right _ h
  set g := Int.gcd y1 y2 with hg
  have hgne : (g : ℤ) ≠ 0 := by exact_mod_cast hgpos.ne'
  have hd1 : (g : ℤ) ∣ y1 := Int.gcd_dvd_left y1 y2
  have hd2 : (g : ℤ) ∣ y2 := Int.gcd_dvd_right y1 y2
  obtain ⟨A, hA⟩ := hd1
  obtain ⟨B, hB⟩ := hd2
  have hcop : Int.gcd A B = 1 := by
    have := Int.gcd_div_gcd_div_gcd (i := y1) (j := y2) hgpos
    rw [← hg] at this
    have e1 : y1 / (g : ℤ) = A := by rw [hA]; exact Int.mul_ediv_cancel_left _ hgne
    have e2 : y2 / (g : ℤ) = B := by rw [hB]; exact Int.mul_ediv_cancel_left _ hgne
    rwa [e1, e2] at this
  have hAB : A ≠ 0 ∨ B ≠ 0 := by
    by_contra h
    push Not at h
    rw [h.1] at hA
    rw [h.2] at hB
    rcases hne with h' | h'
    · exact h' (by simpa using hA)
    · exact h' (by simpa using hB)
  have hgq : (g : ℚ) ≠ 0 := by exact_mod_cast hgpos.ne'
  have hAq : (A : ℚ) = (3 ^ N / g) * 3 ^ dd * X := by
    have : (y1 : ℚ) = g * A := by exact_mod_cast hA
    rw [hy1, pow_add] at this
    field_simp
    linear_combination -this
  have hBq : (B : ℚ) = (3 ^ N / g) * P := by
    have : (y2 : ℚ) = g * B := by exact_mod_cast hB
    rw [hy2] at this
    field_simp
    linear_combination -this
  refine ⟨A, B, padicValNat 2 g, hcop, hAB, ⟨3 ^ N / g, by positivity, hAq, hBq⟩, ?_, ?_⟩
  · intro u0 hu
    have hθ := theta_dv hnm hTn hG' hu
    have h1 : Dv ((Eex m n : ℤ) - (T : ℤ) * ((m : ℤ) + dd + 2))
        ((g : ℚ) * ((A * u0 + B : ℤ) : ℚ)) := by
      have e : (g : ℚ) * ((A * u0 + B : ℤ) : ℚ)
          = ((3 : ℚ) ^ dd * X * u0 + P) * 3 ^ N := by
        push_cast
        have ha : (g : ℚ) * A = 3 ^ N * 3 ^ dd * X := by
          have : (y1 : ℚ) = g * A := by exact_mod_cast hA
          rw [hy1, pow_add] at this
          linarith
        have hb : (g : ℚ) * B = 3 ^ N * P := by
          have : (y2 : ℚ) = g * B := by exact_mod_cast hB
          rw [hy2] at this
          linarith
        linear_combination (u0 : ℚ) * ha + hb
      rw [e]
      exact Dv_mul_three_pow hθ N
    have h2 := Dv_cancel (norm_nat_two g hgpos.ne') h1
    exact v2Ge_of_Dv h2
  · have hk : (2 : ℚ) ^ (padicValNat 2 g) ≤ g := by
      exact_mod_cast Nat.le_of_dvd hgpos pow_padicValNat_dvd
    have hW0 := Wq_nonneg n Q
    have hXle : |X| ≤ Wq n Q := abs_eval_Q (by omega)
    have hq : ∀ j, n < j → Q.coeff j = 0 := fun j hj => by
      rw [haQ j, ha0 j (by omega)]; simp
    have hPle : |P| ≤ 2 * Wq n Q := abs_eval_P hq (m - T)
    have hg0 : (0 : ℚ) < g := by exact_mod_cast hgpos
    have h2k : (0 : ℚ) < 2 ^ (padicValNat 2 g) := by positivity
    have hA' : |(A : ℚ)| * g = 3 ^ (N + dd) * |X| := by
      have : (y1 : ℚ) = g * A := by exact_mod_cast hA
      rw [hy1] at this
      have h := congrArg abs this
      rw [abs_mul, abs_mul, abs_of_pos (by positivity : (0 : ℚ) < 3 ^ (N + dd)),
        abs_of_pos hg0] at h
      linarith
    have hB' : |(B : ℚ)| * g = 3 ^ N * |P| := by
      have : (y2 : ℚ) = g * B := by exact_mod_cast hB
      rw [hy2] at this
      have h := congrArg abs this
      rw [abs_mul, abs_mul, abs_of_pos (by positivity : (0 : ℚ) < 3 ^ N),
        abs_of_pos hg0] at h
      linarith
    have h3 : (2 : ℚ) ≤ 3 ^ dd := by unfold dd; norm_num
    have hboundA : |(A : ℚ)| * 2 ^ (padicValNat 2 g) ≤ 3 ^ (N + dd) * Wq n Q := by
      calc |(A : ℚ)| * 2 ^ (padicValNat 2 g) ≤ |(A : ℚ)| * g :=
            mul_le_mul_of_nonneg_left hk (abs_nonneg _)
        _ = 3 ^ (N + dd) * |X| := hA'
        _ ≤ 3 ^ (N + dd) * Wq n Q := mul_le_mul_of_nonneg_left hXle (by positivity)
    have hboundB : |(B : ℚ)| * 2 ^ (padicValNat 2 g) ≤ 3 ^ (N + dd) * Wq n Q := by
      calc |(B : ℚ)| * 2 ^ (padicValNat 2 g) ≤ |(B : ℚ)| * g :=
            mul_le_mul_of_nonneg_left hk (abs_nonneg _)
        _ = 3 ^ N * |P| := hB'
        _ ≤ 3 ^ N * (2 * Wq n Q) := mul_le_mul_of_nonneg_left hPle (by positivity)
        _ ≤ 3 ^ N * (3 ^ dd * Wq n Q) := by
            apply mul_le_mul_of_nonneg_left _ (by positivity)
            exact mul_le_mul_of_nonneg_right h3 hW0
        _ = 3 ^ (N + dd) * Wq n Q := by rw [pow_add]; ring
    have hmax : (((max |A| |B| : ℤ)) : ℚ) = max |(A : ℚ)| |(B : ℚ)| := by
      push_cast; rfl
    rw [hmax]
    rcases max_cases |(A : ℚ)| |(B : ℚ)| with ⟨h, _⟩ | ⟨h, _⟩
    · rw [h]; exact hboundA
    · rw [h]; exact hboundB

end FinalPair

theorem rpow_alpha (y : ℕ) : (2 : ℝ) ^ (alpha * (y : ℝ)) = 3 ^ y := by
  unfold alpha
  rw [Real.rpow_mul (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) (by norm_num),
    Real.rpow_natCast]

theorem real_bound (r : ℕ) (T k N : ℕ) (Mx Wq' : ℝ) (_hMx : 0 < Mx) (_hWq : 0 ≤ Wq')
    (hbound : Mx * 2 ^ k ≤ 3 ^ (N + dd) * Wq')
    (hW : Wq' * 2 ^ (T * (3 * r + dd + 2))
      ≤ ((2 * r).descFactorial T : ℝ) * (((2 * r : ℕ) + 1 : ℝ) * (2 : ℝ) ^ (Cval (3 * r) (2 * r))))
    (hdesc : ((2 * r).descFactorial T : ℝ) ≤ 3 ^ (T * (3 * r - 2 * r + dd + 1)))
    (hN : N + T * (3 * r - 2 * r + dd + 1) ≤ Hex (3 * r) (2 * r)) :
    Mx ≤ (2 : ℝ) ^ ((((Eex (3 * r) (2 * r) : ℤ) - (T : ℤ) * (((3 * r : ℕ) : ℤ) + dd + 2) - k : ℤ) : ℝ)
        - Gval r) := by
  have h1 : (((Eex (3 * r) (2 * r) : ℤ) - (T : ℤ) * (((3 * r : ℕ) : ℤ) + dd + 2) - k : ℤ) : ℝ)
      - Gval r
      = -(((T * (3 * r + dd + 2) + k : ℕ)) : ℝ) + alpha * ((Hex (3 * r) (2 * r) + dd : ℕ) : ℝ)
        + 1 + Real.logb 2 (2 * r + 1) + Cval (3 * r) (2 * r) := by
    unfold Gval
    push_cast
    ring
  rw [h1, Real.rpow_add (by norm_num), Real.rpow_add (by norm_num), Real.rpow_add (by norm_num),
    Real.rpow_add (by norm_num), Real.rpow_neg (by norm_num), Real.rpow_natCast, rpow_alpha,
    Real.rpow_one, Real.rpow_logb (by norm_num) (by norm_num) (by positivity)]
  have hS : (0 : ℝ) < 2 ^ (T * (3 * r + dd + 2) + k) := by positivity
  have e2 : ((2 : ℝ) ^ (T * (3 * r + dd + 2) + k))⁻¹ * 3 ^ (Hex (3 * r) (2 * r) + dd) * 2
        * (2 * ↑r + 1) * 2 ^ Cval (3 * r) (2 * r)
      = ((3 : ℝ) ^ (Hex (3 * r) (2 * r) + dd) * 2 * (2 * ↑r + 1) * 2 ^ Cval (3 * r) (2 * r))
        / 2 ^ (T * (3 * r + dd + 2) + k) := by ring
  rw [e2, le_div_iff₀ hS, pow_add (2 : ℝ) (T * (3 * r + dd + 2)) k]
  have hSpos : (0 : ℝ) < 2 ^ (T * (3 * r + dd + 2)) := by positivity
  have hW0 : 0 ≤ (((2 * r : ℕ) : ℝ) + 1) * (2 : ℝ) ^ (Cval (3 * r) (2 * r)) := by positivity
  have h3pos : (0 : ℝ) < 3 ^ (N + dd) := by positivity
  calc Mx * (2 ^ (T * (3 * r + dd + 2)) * 2 ^ k)
      = (Mx * 2 ^ k) * 2 ^ (T * (3 * r + dd + 2)) := by ring
    _ ≤ (3 ^ (N + dd) * Wq') * 2 ^ (T * (3 * r + dd + 2)) :=
        mul_le_mul_of_nonneg_right hbound hSpos.le
    _ = 3 ^ (N + dd) * (Wq' * 2 ^ (T * (3 * r + dd + 2))) := by ring
    _ ≤ 3 ^ (N + dd) * (((2 * r).descFactorial T : ℝ) * (((2 * r : ℕ) + 1 : ℝ)
          * (2 : ℝ) ^ (Cval (3 * r) (2 * r)))) := mul_le_mul_of_nonneg_left hW h3pos.le
    _ ≤ 3 ^ (N + dd) * (3 ^ (T * (3 * r - 2 * r + dd + 1)) * (((2 * r : ℕ) + 1 : ℝ)
          * (2 : ℝ) ^ (Cval (3 * r) (2 * r)))) := by
        apply mul_le_mul_of_nonneg_left _ h3pos.le
        exact mul_le_mul_of_nonneg_right hdesc hW0
    _ = 3 ^ (N + dd + T * (3 * r - 2 * r + dd + 1)) * (((2 * r : ℕ) + 1 : ℝ)
          * (2 : ℝ) ^ (Cval (3 * r) (2 * r))) := by rw [pow_add]; ring
    _ ≤ 3 ^ (Hex (3 * r) (2 * r) + dd) * (((2 * r : ℕ) + 1 : ℝ)
          * (2 : ℝ) ^ (Cval (3 * r) (2 * r))) := by
        apply mul_le_mul_of_nonneg_right _ hW0
        exact pow_le_pow_right₀ (by norm_num) (by omega)
    _ ≤ 3 ^ (Hex (3 * r) (2 * r) + dd) * 2 * (2 * ↑r + 1) * 2 ^ Cval (3 * r) (2 * r) := by
        push_cast
        have : (0 : ℝ) ≤ 3 ^ (Hex (3 * r) (2 * r) + dd) * ((2 * (r : ℝ) + 1)
          * (2 : ℝ) ^ (Cval (3 * r) (2 * r))) := by positivity
        nlinarith [this]

theorem two_r_le (r : ℕ) : 2 * r ≤ 3 ^ (3 * r - 2 * r + dd + 1) := by
  have h := Nat.lt_pow_self (by norm_num : 1 < 3) (n := r)
  have e : 3 ^ (3 * r - 2 * r + dd + 1) = 3 ^ r * 3 ^ 17 := by
    rw [← pow_add]; congr 1; unfold dd; omega
  rw [e]
  norm_num
  omega

theorem per_r (r : ℕ) (hr : 1 ≤ r) :
    ∃ A B e : ℤ, Int.gcd A B = 1 ∧ (A ≠ 0 ∨ B ≠ 0) ∧ Provenance r A B ∧
      (∀ u0 : ℤ, Realizes (3 * r + 2 * r + 1) u0 → v2Ge (A * u0 + B) e) ∧
      Gval r ≤ (e : ℝ) - Real.logb 2 ((max |A| |B| : ℤ) : ℝ) := by
  have hnm : 2 * r ≤ 3 * r := by omega
  have hn : 1 ≤ 2 * r := by omega
  obtain ⟨a, hGood⟩ := kernel_exists hnm hn
  obtain ⟨T, Qs, hT0, hTn, hQ0, hGT, hchain, hnv⟩ :=
    chain_exists hnm (2 * r - 0) 0 (coeffQ (3 * r) (2 * r) a) (Nat.zero_le _) rfl hGood
  obtain ⟨A, B, k, hg, hAB, ⟨lam, hlam, hAq, hBq⟩, hv2, hbound⟩ := final_pair hnm hTn hGT hnv
  have hW := hGT.2.2.2
  have hMx : (0 : ℝ) < ((max |A| |B| : ℤ) : ℝ) := by
    have : 0 < max |A| |B| := by
      rcases hAB with h | h
      · exact lt_of_lt_of_le (abs_pos.2 h) (le_max_left _ _)
      · exact lt_of_lt_of_le (abs_pos.2 h) (le_max_right _ _)
    exact_mod_cast this
  refine ⟨A, B, (Eex (3 * r) (2 * r) : ℤ) - (T : ℤ) * (((3 * r : ℕ) : ℤ) + dd + 2) - k, hg, hAB,
    ⟨a, T, Qs, hQ0, fun i hi => hchain i (Nat.zero_le i) hi, lam, hlam, hAq, hBq⟩, hv2, ?_⟩
  have hdesc : (((2 * r).descFactorial T : ℕ) : ℝ) ≤ 3 ^ (T * (3 * r - 2 * r + dd + 1)) := by
    have h1 : (2 * r).descFactorial T ≤ (2 * r) ^ T := Nat.descFactorial_le_pow _ _
    have h2 : (2 * r) ^ T ≤ (3 ^ (3 * r - 2 * r + dd + 1)) ^ T :=
      Nat.pow_le_pow_left (two_r_le r) T
    rw [← pow_mul, Nat.mul_comm (3 * r - 2 * r + dd + 1) T] at h2
    exact_mod_cast h1.trans h2
  have hN : Nexp (3 * r) (2 * r) T + T * (3 * r - 2 * r + dd + 1)
      ≤ Hex (3 * r) (2 * r) := by
    have := Nexp_add hnm hTn
    omega
  have hbound' : ((max |A| |B| : ℤ) : ℝ) * 2 ^ k
      ≤ 3 ^ (Nexp (3 * r) (2 * r) T + dd) * (Wq (2 * r) (Qs T) : ℝ) := by
    exact_mod_cast hbound
  have key := real_bound r T k (Nexp (3 * r) (2 * r) T) _ _ hMx
    (by exact_mod_cast Wq_nonneg (2 * r) (Qs T)) hbound' hW hdesc hN
  have := (Real.logb_le_iff_le_rpow (by norm_num : (1 : ℝ) < 2) hMx).2 key
  linarith

theorem Eex_real (r : ℕ) :
    (Eex (3 * r) (2 * r) : ℝ) = 21 / 2 * (r : ℝ) ^ 2 + 183 / 2 * r + 18 := by
  have h := two_mul_tri_succ (3 * r)
  have h' : (2 : ℝ) * ((3 * r * (3 * r + 1) / 2 : ℕ) : ℝ) = 3 * r * (3 * r + 1) := by
    exact_mod_cast h
  unfold Eex dd
  push_cast
  nlinarith [h']

theorem Hex_real (r : ℕ) (hr : 1 ≤ r) :
    (Hex (3 * r) (2 * r) : ℝ) = 13 / 2 * (r : ℝ) ^ 2 + 101 / 2 * r + (sqrtSum (3 * r) : ℝ) := by
  have h := Hex_eq (m := 3 * r) (n := 2 * r) (by omega)
  have hc : ((3 * r - 1 : ℕ) : ℝ) = 3 * r - 1 := by
    rw [Nat.cast_sub (by omega)]; push_cast; ring
  have h' : (2 : ℝ) * (Hex (3 * r) (2 * r) : ℝ) = (3 * r : ℕ) * ((3 * r - 1 : ℕ) : ℝ)
      + (2 * r : ℕ) * ((2 * r : ℕ) + 1) + 2 * (((dd + 1 : ℕ) : ℝ) * ((3 * r : ℕ) : ℝ))
      + 2 * (sqrtSum (3 * r) : ℝ) := by
    exact_mod_cast h
  rw [hc] at h'
  unfold dd at h'
  push_cast at h'
  nlinarith [h']

theorem Gval_eq (r : ℕ) (hr : 1 ≤ r) :
    Gval r = (27 - 17 * alpha) / 6 * (r : ℝ) ^ 2 + (111 / 2 - 203 * alpha / 6) * r
      + (17 - 16 * alpha) - alpha * (sqrtSum (3 * r) : ℝ) - Real.logb 2 (2 * r + 1) := by
  unfold Gval Cval
  rw [Eex_real, Hex_real r hr]
  unfold dd
  push_cast
  ring

theorem alpha_pos : 0 < alpha := by
  unfold alpha; exact Real.logb_pos (by norm_num) (by norm_num)

theorem alpha_lt_two : alpha < 2 := by
  unfold alpha
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  norm_num

theorem alpha_lt : alpha < 27 / 17 := by
  unfold alpha
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  by_contra h
  push Not at h
  have h2 : ((2 : ℝ) ^ ((27 : ℝ) / 17)) ^ 17 ≤ 3 ^ 17 :=
    pow_le_pow_left₀ (by positivity) h 17
  have h3 : ((2 : ℝ) ^ ((27 : ℝ) / 17)) ^ 17 = 2 ^ 27 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  rw [h3] at h2
  norm_num at h2

theorem sqrtSum_le (m : ℕ) : sqrtSum m ≤ (m + 1) * Nat.sqrt m := by
  unfold sqrtSum
  calc ∑ j ∈ Finset.range (m + 1), Nat.sqrt j ≤ ∑ j ∈ Finset.range (m + 1), Nat.sqrt m :=
        Finset.sum_le_sum (fun j hj => Nat.sqrt_le_sqrt (by have := Finset.mem_range.1 hj; omega))
    _ = (m + 1) * Nat.sqrt m := by simp

theorem sqrtSum_real_le (r : ℕ) (hr : 1 ≤ r) :
    (sqrtSum (3 * r) : ℝ) ≤ 8 * ((r : ℝ) * Real.sqrt r) := by
  have h1 := sqrtSum_le (3 * r)
  have h2 : (sqrtSum (3 * r) : ℝ) ≤ ((3 * r : ℕ) + 1) * (Nat.sqrt (3 * r) : ℝ) := by
    exact_mod_cast h1
  have hq : ((Nat.sqrt (3 * r) : ℝ)) ^ 2 ≤ 3 * r := by
    have := Nat.sqrt_le' (3 * r)
    exact_mod_cast this
  have hs : Real.sqrt r ^ 2 = r := Real.sq_sqrt (by positivity)
  have hs0 : 0 ≤ Real.sqrt r := Real.sqrt_nonneg _
  have hq0 : (0 : ℝ) ≤ (Nat.sqrt (3 * r) : ℝ) := by positivity
  have hq2 : (Nat.sqrt (3 * r) : ℝ) ≤ 2 * Real.sqrt r := by
    by_contra h
    push Not at h
    nlinarith
  have hr1 : (1 : ℝ) ≤ r := by exact_mod_cast hr
  push_cast at h2
  calc (sqrtSum (3 * r) : ℝ) ≤ (3 * r + 1) * (Nat.sqrt (3 * r) : ℝ) := h2
    _ ≤ (3 * r + 1) * (2 * Real.sqrt r) := mul_le_mul_of_nonneg_left hq2 (by positivity)
    _ ≤ 8 * ((r : ℝ) * Real.sqrt r) := by nlinarith

theorem rpow_three_half (r : ℕ) (hr : 1 ≤ r) :
    (r : ℝ) ^ ((3 : ℝ) / 2) = (r : ℝ) * Real.sqrt r := by
  have hr0 : (0 : ℝ) < r := by positivity
  rw [show ((3 : ℝ) / 2) = 1 + 1 / 2 by norm_num, Real.rpow_add hr0, Real.rpow_one,
    Real.sqrt_eq_rpow]

theorem Gval_err (r : ℕ) (hr : 1 ≤ r) :
    |Gval r - (27 - 17 * alpha) / 6 * (r : ℝ) ^ 2|
      ≤ 60 * ((r : ℝ) ^ ((3 : ℝ) / 2) + r + Real.log r) := by
  rw [Gval_eq r hr, rpow_three_half r hr]
  have hr1 : (1 : ℝ) ≤ r := by exact_mod_cast hr
  have hs1 : (1 : ℝ) ≤ Real.sqrt r := by
    rw [show (1 : ℝ) = Real.sqrt 1 by simp]
    exact Real.sqrt_le_sqrt hr1
  have hB := sqrtSum_real_le r hr
  have hB0 : (0 : ℝ) ≤ (sqrtSum (3 * r) : ℝ) := by positivity
  have hlb0 : 0 ≤ Real.logb 2 (2 * r + 1) :=
    Real.logb_nonneg (by norm_num) (by linarith)
  have hlb1 : Real.logb 2 (2 * r + 1) ≤ 2 * r + 1 := by
    rw [Real.logb_le_iff_le_rpow (by norm_num) (by positivity)]
    have : (2 * r + 1 : ℕ) < 2 ^ (2 * r + 1) := Nat.lt_two_pow_self
    have h2 : ((2 * r + 1 : ℕ) : ℝ) ≤ (2 : ℝ) ^ (((2 * r + 1 : ℕ) : ℝ)) := by
      rw [Real.rpow_natCast]; exact_mod_cast this.le
    push_cast at h2
    exact h2
  have hlog : 0 ≤ Real.log r := Real.log_nonneg hr1
  have hα0 := alpha_pos
  have hα2 := alpha_lt_two
  have hRs : (1 : ℝ) ≤ (r : ℝ) * Real.sqrt r := by nlinarith
  have h1 : alpha * (r : ℝ) ≤ 2 * r := by nlinarith
  have h2 : 0 ≤ alpha * (r : ℝ) := by positivity
  have h3 : alpha * (sqrtSum (3 * r) : ℝ) ≤ 2 * (sqrtSum (3 * r) : ℝ) := by nlinarith
  have h4 : 0 ≤ alpha * (sqrtSum (3 * r) : ℝ) := by positivity
  rw [abs_le]
  constructor <;> nlinarith

theorem Gval_ge (r : ℕ) (hr : 1 ≤ r) :
    (27 - 17 * alpha) / 6 * (r : ℝ) ^ 2 - 60 * ((r : ℝ) * Real.sqrt r) - 120 * r ≤ Gval r := by
  have h := Gval_err r hr
  rw [rpow_three_half r hr] at h
  have hr1 : (1 : ℝ) ≤ r := by exact_mod_cast hr
  have hlog : Real.log r ≤ r := by
    have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < r by positivity)
    linarith
  have := (abs_le.1 h).1
  nlinarith

theorem Gval_tendsto : Filter.Tendsto Gval Filter.atTop Filter.atTop := by
  set c : ℝ := (27 - 17 * alpha) / 6 with hc
  have hcpos : 0 < c := by
    have := alpha_lt
    rw [hc]; linarith
  set S0 : ℝ := (180 + c) / c with hS0
  have hS0pos : 0 < S0 := by positivity
  obtain ⟨N0, hN0⟩ := exists_nat_ge (S0 ^ 2 + 1)
  have hev : ∀ᶠ r : ℕ in Filter.atTop, c / 2 * (r : ℝ) ≤ Gval r := by
    refine Filter.eventually_atTop.2 ⟨max N0 1, fun r hr => ?_⟩
    have hr1 : 1 ≤ r := le_trans (le_max_right _ _) hr
    have hrN : (N0 : ℝ) ≤ r := by exact_mod_cast le_trans (le_max_left _ _) hr
    have hrS : S0 ^ 2 ≤ (r : ℝ) := by linarith
    have hsr : S0 ≤ Real.sqrt r := by
      calc S0 = Real.sqrt (S0 ^ 2) := (Real.sqrt_sq hS0pos.le).symm
        _ ≤ Real.sqrt r := Real.sqrt_le_sqrt hrS
    have hs1 : (1 : ℝ) ≤ Real.sqrt r := by
      have : (1 : ℝ) ≤ S0 := by
        rw [hS0, le_div_iff₀ hcpos]; nlinarith
      linarith
    have hcs : c * Real.sqrt r ≥ 180 + c := by
      have : c * S0 = 180 + c := by rw [hS0]; field_simp
      nlinarith
    have hsq : Real.sqrt r ^ 2 = r := Real.sq_sqrt (by positivity)
    have hg := Gval_ge r hr1
    have hr0 : (0 : ℝ) ≤ r := by positivity
    have e : (r : ℝ) = Real.sqrt r ^ 2 := hsq.symm
    set s := Real.sqrt r with hs
    rw [e] at hg ⊢
    have h5 : 0 ≤ s ^ 2 * (c * s ^ 2 - 60 * s - 120 - c / 2) := by
      apply mul_nonneg (by positivity)
      nlinarith
    nlinarith
  exact Filter.tendsto_atTop_mono' _ hev
    (Filter.Tendsto.const_mul_atTop (by positivity) tendsto_natCast_atTop_atTop)

theorem claim : statement :=
  ⟨⟨60, fun r hr => Gval_err r hr⟩, Gval_tendsto, per_r⟩

end Collatz.L11696
