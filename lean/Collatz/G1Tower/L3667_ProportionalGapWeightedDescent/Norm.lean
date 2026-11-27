/-
Collatz/G1Tower/L3667_ProportionalGapWeightedDescent/Norm.lean -- the weighted
coefficient norm `‖x‖_t = ∑ |x_i| 2^(i/20)` on `ℚ(t)` of claim L3667.
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Descent

namespace Collatz.L3667

open Polynomial Collatz.L3663 Collatz.L3650

/-- `2^(1/20)`, the real value of `t`. -/
noncomputable def tv : ℝ := (2 : ℝ) ^ ((1 : ℝ) / 20)

theorem tv_pos : 0 < tv := by unfold tv; positivity

theorem tv_pow_twenty : tv ^ 20 = 2 := by
  unfold tv
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  norm_num

theorem one_le_tv : 1 ≤ tv := Real.one_le_rpow (by norm_num) (by norm_num)

theorem one_le_tv_pow (n : ℕ) : 1 ≤ tv ^ n := one_le_pow₀ one_le_tv

theorem tv_pow_le_two {n : ℕ} (hn : n ≤ 20) : tv ^ n ≤ 2 := by
  rw [← tv_pow_twenty]; exact pow_le_pow_right₀ one_le_tv hn

/-- `t^6 ≤ 5/4`, from `2^3 ≤ (5/4)^10`. -/
theorem tv_pow_six : tv ^ 6 ≤ 5 / 4 := by
  have h : (tv ^ 6) ^ 10 ≤ (5 / 4 : ℝ) ^ 10 := by
    have : (tv ^ 6) ^ 10 = (tv ^ 20) ^ 3 := by ring
    rw [this, tv_pow_twenty]; norm_num
  exact (pow_le_pow_iff_left₀ (by have := tv_pos; positivity) (by norm_num) (by norm_num)).1 h

/-- The weighted coefficient norm `‖x‖_t = ∑ |x_i| 2^(i/20)`. -/
noncomputable def tnorm (x : Fld) : ℝ := ∑ i ∈ Finset.range 20, |(coord x i : ℝ)| * tv ^ i

theorem tnorm_nonneg (x : Fld) : 0 ≤ tnorm x :=
  Finset.sum_nonneg fun _ _ => mul_nonneg (abs_nonneg _) (pow_nonneg tv_pos.le _)

theorem tnorm_zero : tnorm 0 = 0 := by simp [tnorm, coord_zero]

theorem tnorm_add_le (x y : Fld) : tnorm (x + y) ≤ tnorm x + tnorm y := by
  unfold tnorm
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [coord_add, Rat.cast_add, ← add_mul]
  exact mul_le_mul_of_nonneg_right (abs_add_le _ _) (pow_nonneg tv_pos.le _)

theorem tnorm_neg (x : Fld) : tnorm (-x) = tnorm x := by
  simp [tnorm, coord_neg]

theorem tnorm_sub_le (x y : Fld) : tnorm (x - y) ≤ tnorm x + tnorm y := by
  rw [sub_eq_add_neg]; exact (tnorm_add_le _ _).trans (by rw [tnorm_neg])

theorem tnorm_sum_le {ι : Type*} (s : Finset ι) (f : ι → Fld) :
    tnorm (∑ i ∈ s, f i) ≤ ∑ i ∈ s, tnorm (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [tnorm_zero]
  | insert x s hx ih =>
    rw [Finset.sum_insert hx, Finset.sum_insert hx]
    exact (tnorm_add_le _ _).trans (by linarith)

theorem tnorm_mono (c : ℚ) (n : ℤ) : tnorm (mono c n) = |(c : ℝ)| * tv ^ n := by
  obtain ⟨ρ, hρ, hρ20⟩ : ∃ ρ : ℕ, n % 20 = (ρ : ℤ) ∧ ρ < 20 :=
    ⟨(n % 20).toNat, by omega, by omega⟩
  have h4 : (n % 20).toNat = ρ := by rw [hρ]; simp
  unfold tnorm
  simp only [coord_mono, h4]
  rw [Finset.sum_eq_single ρ (fun i _ hi => by simp [hi])
    (fun h => absurd (Finset.mem_range.2 hρ20) h)]
  simp only [ite_true]
  have hn : n = (ρ : ℤ) + 20 * (n / 20) := by omega
  have ht : tv ^ n = tv ^ ρ * 2 ^ (n / 20) := by
    conv_lhs => rw [hn]
    rw [zpow_add₀ tv_pos.ne', zpow_mul, zpow_natCast, show ((20 : ℤ)) = ((20 : ℕ) : ℤ) by rfl,
      zpow_natCast, tv_pow_twenty]
  rw [ht]
  push_cast
  rw [abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ (n / 20))]
  ring

theorem alg_tt_pow_eq_mono (q : ℚ) (i : ℕ) : algebraMap ℚ Fld q * tt ^ i = mono q i := by
  simp [mono]

theorem tnorm_mono_mul (c : ℚ) (n : ℤ) (y : Fld) :
    tnorm (mono c n * y) ≤ |(c : ℝ)| * tv ^ n * tnorm y := by
  conv_lhs => rw [sum_coord y]
  rw [Finset.mul_sum]
  refine (tnorm_sum_le _ _).trans (le_of_eq ?_)
  unfold tnorm
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [alg_tt_pow_eq_mono, mono_mul, ← tnorm, tnorm_mono, zpow_add₀ tv_pos.ne', zpow_natCast]
  push_cast
  rw [abs_mul]
  ring

theorem tnorm_eq_sum (x : Fld) : tnorm x = ∑ i ∈ Finset.range 20, tnorm (mono (coord x i) i) := by
  unfold tnorm
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← tnorm, tnorm_mono, zpow_natCast]

theorem tnorm_mul_le (x y : Fld) : tnorm (x * y) ≤ tnorm x * tnorm y := by
  conv_lhs => rw [sum_coord x]
  rw [Finset.sum_mul]
  refine (tnorm_sum_le _ _).trans ?_
  rw [tnorm_eq_sum x, Finset.sum_mul]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [alg_tt_pow_eq_mono, tnorm_mono]
  exact tnorm_mono_mul _ _ _

theorem tnorm_one : tnorm 1 = 1 := by
  rw [← mono_one, tnorm_mono]; simp

theorem tnorm_pow_le (x : Fld) (k : ℕ) : tnorm (x ^ k) ≤ tnorm x ^ k := by
  induction k with
  | zero => simp [tnorm_one]
  | succ k ih =>
    rw [pow_succ, pow_succ]
    exact (tnorm_mul_le _ _).trans (mul_le_mul_of_nonneg_right ih (tnorm_nonneg _))

theorem tnorm_prod_le {ι : Type*} (s : Finset ι) (f : ι → Fld) :
    tnorm (∏ i ∈ s, f i) ≤ ∏ i ∈ s, tnorm (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [tnorm_one]
  | insert x s hx ih =>
    rw [Finset.prod_insert hx, Finset.prod_insert hx]
    exact (tnorm_mul_le _ _).trans (mul_le_mul_of_nonneg_left ih (tnorm_nonneg _))

theorem tnorm_alg (q : ℚ) : tnorm (algebraMap ℚ Fld q) = |(q : ℝ)| := by
  rw [← mono_zero_exp, tnorm_mono]; simp

theorem tnorm_smul_le (q : ℚ) (y : Fld) :
    tnorm (algebraMap ℚ Fld q * y) ≤ |(q : ℝ)| * tnorm y := by
  refine (tnorm_mul_le _ _).trans ?_
  rw [tnorm_alg]

theorem projWeight_abs_le (i : ℕ) : |(projWeight i : ℝ)| ≤ 2 := by
  rcases coord_proj_weight i with h | h | h <;> rw [h] <;> norm_num

/-- `|π(x)| ≤ 2 ‖x‖_t`. -/
theorem abs_proj_le (x : Fld) : |((proj x : ℚ) : ℝ)| ≤ 2 * tnorm x := by
  unfold proj tnorm
  push_cast
  rw [Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ => ?_)
  rw [abs_mul]
  have h1 := projWeight_abs_le i
  have h2 := one_le_tv_pow i
  have h3 := abs_nonneg (coord x i : ℝ)
  nlinarith

theorem tnorm_eval_le (P : Fld[X]) (v : Fld) {n : ℕ} (hn : P.natDegree < n) :
    tnorm (P.eval v) ≤ ∑ i ∈ Finset.range n, tnorm (P.coeff i) * tnorm v ^ i := by
  rw [eval_eq_sum_range' hn]
  refine (tnorm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => ?_)
  exact (tnorm_mul_le _ _).trans (mul_le_mul_of_nonneg_left (tnorm_pow_le _ _) (tnorm_nonneg _))

theorem tnorm_tt_pow (e : ℕ) : tnorm (tt ^ e) = tv ^ e := by
  have : (tt : Fld) ^ e = mono 1 e := by simp [mono]
  rw [this, tnorm_mono]; simp

/-! Monomials. -/

/-- `x` is a monomial `c t^n`. -/
def IsMono (x : Fld) : Prop := ∃ (c : ℚ) (n : ℤ), x = mono c n

theorem IsMono.mul {x y : Fld} (hx : IsMono x) (hy : IsMono y) : IsMono (x * y) := by
  obtain ⟨c, n, rfl⟩ := hx
  obtain ⟨c', n', rfl⟩ := hy
  exact ⟨c * c', n + n', mono_mul _ _ _ _⟩

theorem IsMono.pow {x : Fld} (hx : IsMono x) (k : ℕ) : IsMono (x ^ k) := by
  obtain ⟨c, n, rfl⟩ := hx
  exact ⟨c ^ k, n * k, mono_pow _ _ _⟩

theorem tnorm_mul_mono {x y : Fld} (hx : IsMono x) (hy : IsMono y) :
    tnorm (x * y) = tnorm x * tnorm y := by
  obtain ⟨c, n, rfl⟩ := hx
  obtain ⟨c', n', rfl⟩ := hy
  rw [mono_mul, tnorm_mono, tnorm_mono, tnorm_mono, zpow_add₀ tv_pos.ne']
  push_cast
  rw [abs_mul]; ring

theorem tnorm_pow_mono {x : Fld} (hx : IsMono x) (k : ℕ) : tnorm (x ^ k) = tnorm x ^ k := by
  induction k with
  | zero => simp [tnorm_one]
  | succ k ih => rw [pow_succ, tnorm_mul_mono (hx.pow k) hx, ih, pow_succ]

/-! The real sizes of `r`, `z_s`, the roots and the source coefficients. -/

variable {a : ℕ}

theorem tv_pow_26 : tv ^ 26 ≤ 5 / 2 := by
  have : tv ^ 26 = tv ^ 20 * tv ^ 6 := by ring
  rw [this, tv_pow_twenty]; linarith [tv_pow_six]

theorem tv_pow_295 : tv ^ 295 ≤ 2 ^ 15 := by
  have : tv ^ 295 = (tv ^ 20) ^ 14 * tv ^ 15 := by ring
  rw [this, tv_pow_twenty]
  have := tv_pow_le_two (n := 15) (by norm_num)
  nlinarith

theorem isMono_rr (a : ℕ) : IsMono (rr a) := ⟨_, _, rr_eq⟩

theorem isMono_zSrc (a : ℕ) (s : Fin 2) : IsMono (zSrc a s) := by
  fin_cases s
  · exact ⟨((a : ℚ) ^ 11)⁻¹, 295, by simp [zSrc_zero, z0_eq]⟩
  · exact ⟨((a : ℚ) ^ 11)⁻¹ * ((a : ℚ) / 2), 295, by simp [zSrc_one, z1_eq]⟩

theorem tnorm_rr (ha : 3 ≤ a) : tnorm (rr a) = tv ^ 26 / a := by
  rw [rr_eq, tnorm_mono]
  have : (0 : ℝ) < a := by positivity
  push_cast
  rw [abs_of_pos (by positivity)]
  norm_num [div_eq_inv_mul]

/-- `r ≤ r_+ = 5/(2a)`. -/
theorem tnorm_rr_le (ha : 3 ≤ a) : tnorm (rr a) ≤ 5 / (2 * a) := by
  rw [tnorm_rr ha]
  have : (0 : ℝ) < a := by positivity
  rw [div_le_div_iff₀ this (by positivity)]
  nlinarith [tv_pow_26]

theorem rplus_le (ha : 3 ≤ a) : 5 / (2 * (a : ℝ)) ≤ 5 / 6 := by
  have : (3 : ℝ) ≤ a := by exact_mod_cast ha
  rw [div_le_div_iff₀ (by positivity) (by norm_num)]; nlinarith

theorem tnorm_rr_le_one (ha : 3 ≤ a) : tnorm (rr a) ≤ 1 :=
  (tnorm_rr_le ha).trans ((rplus_le ha).trans (by norm_num))

theorem tv26_le_a (ha : 3 ≤ a) : tv ^ 26 ≤ a := by
  have : (3 : ℝ) ≤ a := by exact_mod_cast ha
  linarith [tv_pow_26]

/-- `z_s ≤ z_+ = 2^14/a^10`. -/
theorem tnorm_zSrc_le (ha : 3 ≤ a) (s : Fin 2) : tnorm (zSrc a s) ≤ 2 ^ 14 / (a : ℝ) ^ 10 := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have hp : (0 : ℝ) < a := by positivity
  have h295 := tv_pow_295
  have ht : (0 : ℝ) ≤ tv ^ 295 := by have := tv_pos; positivity
  fin_cases s
  · simp only [Fin.zero_eta, zSrc_zero, z0_eq, tnorm_mono]
    push_cast
    rw [abs_of_pos (by positivity), inv_mul_eq_div,
      div_le_div_iff₀ (by positivity) (by positivity)]
    have : (2 : ℝ) ^ 14 * (a : ℝ) ^ 11 = 2 ^ 14 * a * (a : ℝ) ^ 10 := by ring
    rw [this]
    have h4 : (0 : ℝ) ≤ (a : ℝ) ^ 10 := by positivity
    have h5 : tv ^ 295 ≤ 2 ^ 14 * a := by nlinarith
    exact mul_le_mul_of_nonneg_right h5 h4
  · simp only [Fin.mk_one, zSrc_one, z1_eq, tnorm_mono]
    push_cast
    rw [abs_of_pos (by positivity)]
    calc _ = tv ^ 295 / (2 * (a : ℝ) ^ 10) := by field_simp
      _ ≤ _ := by
        rw [div_le_div_iff₀ (by positivity) (by positivity)]
        have h4 : (0 : ℝ) ≤ (a : ℝ) ^ 10 := by positivity
        nlinarith

theorem zplus_le (ha : 3 ≤ a) : 2 ^ 14 / (a : ℝ) ^ 10 ≤ 1 / 3 := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  rw [div_le_div_iff₀ (by positivity) (by norm_num)]
  have : (3 : ℝ) ^ 10 ≤ (a : ℝ) ^ 10 := pow_le_pow_left₀ (by norm_num) h3 10
  nlinarith

theorem zplus_pos (a : ℕ) (ha : 3 ≤ a) : 0 < 2 ^ 14 / (a : ℝ) ^ 10 := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have : (0 : ℝ) < a := by linarith
  positivity

theorem tnorm_theta_le (ha : 3 ≤ a) (s : Fin 2) (n : ℕ) :
    tnorm (thetaCoeff a s n) ≤ (2 ^ 14 / (a : ℝ) ^ 10) ^ n := by
  unfold thetaCoeff
  refine (tnorm_mul_le _ _).trans ?_
  have h1 : tnorm (rr a ^ (n * (n - 1) / 2)) ≤ 1 :=
    (tnorm_pow_le _ _).trans (pow_le_one₀ (tnorm_nonneg _) (tnorm_rr_le_one ha))
  have h2 : tnorm (zSrc a s ^ n) ≤ (2 ^ 14 / (a : ℝ) ^ 10) ^ n :=
    (tnorm_pow_le _ _).trans (pow_le_pow_left₀ (tnorm_nonneg _) (tnorm_zSrc_le ha s) n)
  calc _ ≤ 1 * (2 ^ 14 / (a : ℝ) ^ 10) ^ n :=
        mul_le_mul h1 h2 (tnorm_nonneg _) zero_le_one
    _ = _ := one_mul _

theorem bb_pos (ha : 3 ≤ a) : (0 : ℝ) < (bb a : ℝ) := by
  unfold bb; push_cast
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have : (0 : ℝ) < a := by linarith
  positivity

theorem tnorm_Mk_le (ha : 3 ≤ a) (n : ℕ) :
    tnorm (Mk a n) ≤ (1 + bb a) * (2 ^ 14 / (a : ℝ) ^ 10) ^ n := by
  unfold Mk
  rw [mono_zero_exp]
  refine (tnorm_sub_le _ _).trans ?_
  have h1 := tnorm_theta_le ha 0 n
  have h2 := (tnorm_smul_le (bb a) (thetaCoeff a 1 n)).trans
    (mul_le_mul_of_nonneg_left (tnorm_theta_le ha 1 n) (abs_nonneg _))
  rw [abs_of_pos (bb_pos ha)] at h2
  linarith

/-! The roots of `H` and the omitted source points. -/

theorem rootCoef_pos (ha : 3 ≤ a) (p : Fin 2 × ℕ) : (0 : ℝ) < (rootCoef a p : ℝ) := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have : (0 : ℝ) < a := by linarith
  unfold rootCoef; split_ifs <;> push_cast <;> positivity

theorem tnorm_rootVal (ha : 3 ≤ a) (k : ℕ) (s : Fin 2) :
    tnorm (rootVal a k s) = (rootCoef a (s, k) : ℝ) / tv ^ (26 * k + 295) := by
  have ha0 : a ≠ 0 := by omega
  rw [show rootVal a k s = rootVal a (s, k).2 (s, k).1 from rfl, rootVal_eq ha0, tnorm_mono,
    abs_of_pos (rootCoef_pos ha _)]
  rw [show (-(26 * (((s, k) : Fin 2 × ℕ).2 : ℤ) + 295)) = -((26 * k + 295 : ℕ) : ℤ) by
    push_cast; ring, zpow_neg, zpow_natCast, div_eq_mul_inv]

theorem rootCoef_shift (p : Fin 2 × ℕ) (j : ℕ) :
    (rootCoef a (p.1, p.2 + j) : ℝ) = (rootCoef a p : ℝ) * (a : ℝ) ^ j := by
  unfold rootCoef
  split_ifs <;> push_cast <;> ring

theorem rootCoef_swap (ha : 3 ≤ a) (s s' : Fin 2) (k : ℕ) :
    (rootCoef a (s, k) : ℝ) ≤ (a / 2) * (rootCoef a (s', k) : ℝ) := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have hk : (0 : ℝ) < (a : ℝ) ^ k := by positivity
  unfold rootCoef
  have ha0 : (0 : ℝ) < a := by linarith
  fin_cases s <;> fin_cases s' <;> simp
  · have hP := pow_pos ha0 (k + 11); nlinarith
  · rw [pow_add, pow_add]; nlinarith [pow_pos (show (0 : ℝ) < a by linarith) 10]
  · rw [pow_add, pow_add]
    have hQ : (0 : ℝ) < (a : ℝ) ^ k * (a : ℝ) ^ 10 := by positivity
    have e : (a : ℝ) / 2 * ((a : ℝ) ^ k * (a : ℝ) ^ 11) =
        ((a : ℝ) * a / 2) * ((a : ℝ) ^ k * (a : ℝ) ^ 10) := by ring
    rw [e]
    exact mul_le_mul_of_nonneg_right (by nlinarith) hQ.le
  · have hP := pow_pos ha0 (k + 10); nlinarith

/-- Each root of `H` is at most `5/4` times an omitted source point. -/
theorem root_ratio (ha : 3 ≤ a) {k' k : ℕ} (hk : k' < k) (s s' : Fin 2) :
    tnorm (rootVal a k' s) ≤ 5 / 4 * tnorm (rootVal a k s') := by
  obtain ⟨j, rfl⟩ : ∃ j, k = k' + (j + 1) := ⟨k - k' - 1, by omega⟩
  rw [tnorm_rootVal ha, tnorm_rootVal ha]
  have hsh := rootCoef_shift (a := a) (s', k') (j + 1)
  simp only at hsh
  rw [hsh]
  have hT : (0 : ℝ) < tv ^ (26 * k' + 295) := pow_pos tv_pos _
  have hu0 : (0 : ℝ) ≤ tv ^ 26 := pow_nonneg tv_pos.le _
  have hpow : tv ^ (26 * (k' + (j + 1)) + 295) = tv ^ (26 * k' + 295) * (tv ^ 26) ^ (j + 1) := by
    rw [← pow_mul, ← pow_add]; congr 1; ring
  rw [hpow]
  set c := (rootCoef a (s, k') : ℝ)
  set c' := (rootCoef a (s', k') : ℝ)
  have hc' : 0 < c' := rootCoef_pos ha _
  have hc : c ≤ (a / 2) * c' := rootCoef_swap ha s s' k'
  have hu : (tv ^ 26) ^ j ≤ (a : ℝ) ^ j := pow_le_pow_left₀ hu0 (tv26_le_a ha) j
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have key : c * (tv ^ 26) ^ (j + 1) ≤ 5 / 4 * (c' * (a : ℝ) ^ (j + 1)) := by
    have hc0 : 0 ≤ c := (rootCoef_pos ha _).le
    calc c * (tv ^ 26) ^ (j + 1) = c * tv ^ 26 * (tv ^ 26) ^ j := by ring
      _ ≤ ((a / 2) * c') * (5 / 2) * (a : ℝ) ^ j := by
        gcongr
        exact tv_pow_26
      _ = 5 / 4 * (c' * (a : ℝ) ^ (j + 1)) := by ring
  have hu1 : (0 : ℝ) < (tv ^ 26) ^ (j + 1) := pow_pos (pow_pos tv_pos _) _
  rw [mul_div_assoc', div_le_div_iff₀ hT (by positivity)]
  calc c * (tv ^ (26 * k' + 295) * (tv ^ 26) ^ (j + 1))
      = (c * (tv ^ 26) ^ (j + 1)) * tv ^ (26 * k' + 295) := by ring
    _ ≤ (5 / 4 * (c' * (a : ℝ) ^ (j + 1))) * tv ^ (26 * k' + 295) :=
        mul_le_mul_of_nonneg_right key hT.le
    _ = _ := by ring

theorem one_le_tnorm_rootVal (ha : 3 ≤ a) (k : ℕ) (s : Fin 2) : 1 ≤ tnorm (rootVal a k s) := by
  rw [tnorm_rootVal ha, le_div_iff₀ (pow_pos tv_pos _), one_mul]
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha
  have hge : (a : ℝ) ^ (k + 10) ≤ (rootCoef a (s, k) : ℝ) := by
    unfold rootCoef
    split_ifs
    · push_cast; exact pow_le_pow_right₀ (by linarith) (by omega)
    · push_cast; nlinarith [pow_pos (show (0 : ℝ) < a by linarith) (k + 10)]
  refine le_trans ?_ hge
  rw [pow_add, pow_add, pow_mul]
  have h1 : (tv ^ 26) ^ k ≤ (a : ℝ) ^ k := pow_le_pow_left₀ (pow_nonneg tv_pos.le _) (tv26_le_a ha) k
  have h2 : tv ^ 295 ≤ (a : ℝ) ^ 10 := by
    refine tv_pow_295.trans ?_
    have : (3 : ℝ) ^ 10 ≤ (a : ℝ) ^ 10 := pow_le_pow_left₀ (by norm_num) h3 10
    linarith
  exact mul_le_mul h1 h2 (pow_nonneg tv_pos.le _) (by positivity)

theorem isMono_rootVal (ha : 3 ≤ a) (k : ℕ) (s : Fin 2) : IsMono (rootVal a k s) :=
  ⟨_, _, rootVal_eq (a := a) (by omega) (s, k)⟩

theorem isMono_theta (a : ℕ) (s : Fin 2) (n : ℕ) : IsMono (thetaCoeff a s n) :=
  ((isMono_rr a).pow _).mul ((isMono_zSrc a s).pow _)

theorem tnorm_Heval_le (ha : 3 ≤ a) (h m : ℕ) {k : ℕ} (hk : m + h + 1 ≤ k) (s : Fin 2) :
    tnorm ((Hpoly a h m).eval (rootVal a k s)) ≤ (9 / 4 * tnorm (rootVal a k s)) ^ (2 * h) := by
  rw [Hpoly_eq, eval_prod]
  refine (tnorm_prod_le _ _).trans ?_
  rw [← card_rootSet h m, ← Finset.prod_const]
  refine Finset.prod_le_prod₀ (fun _ _ => tnorm_nonneg _) fun p hp => ?_
  simp only [eval_sub, eval_X, eval_C]
  refine (tnorm_sub_le _ _).trans ?_
  unfold L3663.rootSet at hp
  simp only [Finset.mem_product, Finset.mem_univ, Finset.mem_Icc, true_and] at hp
  have := root_ratio ha (k' := p.2) (k := k) (by omega) p.1 s
  linarith

theorem abs_le_coordMax (x : Fin 3 × Fin 20 → ℤ) (p : Fin 3 × Fin 20) : |(x p : ℝ)| ≤ coordMax x :=
  Finset.le_sup' (fun p => |(x p : ℝ)|) (Finset.mem_univ p)

theorem coordMax_nonneg (x : Fin 3 × Fin 20 → ℤ) : 0 ≤ coordMax x :=
  (abs_nonneg _).trans (abs_le_coordMax x (0, 0))

theorem tnorm_Ueval_le (x : Fin 3 × Fin 20 → ℤ) {v : Fld} (hv : 1 ≤ tnorm v) :
    tnorm ((uPoly x).eval v) ≤ 120 * coordMax x * tnorm v ^ 2 := by
  unfold uPoly
  rw [eval_finsetSum]
  refine (tnorm_sum_le _ _).trans ?_
  have hterm : ∀ p : Fin 3 × Fin 20, tnorm (eval v (C ((x p : Fld) * tt ^ (p.2 : ℕ)) *
      X ^ (p.1 : ℕ))) ≤ 2 * coordMax x * tnorm v ^ 2 := by
    intro p
    simp only [eval_mul, eval_C, eval_pow, eval_X]
    rw [← map_intCast (algebraMap ℚ Fld), mul_assoc]
    refine (tnorm_smul_le _ _).trans ?_
    have h1 : tnorm (tt ^ (p.2 : ℕ) * v ^ (p.1 : ℕ)) ≤ 2 * tnorm v ^ 2 := by
      refine (tnorm_mul_le _ _).trans ?_
      rw [tnorm_tt_pow]
      have := tv_pow_le_two (n := p.2) (by have := p.2.isLt; omega)
      have h2 : tnorm (v ^ (p.1 : ℕ)) ≤ tnorm v ^ 2 :=
        (tnorm_pow_le _ _).trans (pow_le_pow_right₀ hv (by have := p.1.isLt; omega))
      exact mul_le_mul this h2 (tnorm_nonneg _) (by norm_num)
    have h3 := abs_le_coordMax x p
    push_cast
    calc |(x p : ℝ)| * tnorm (tt ^ (p.2 : ℕ) * v ^ (p.1 : ℕ)) ≤ coordMax x * (2 * tnorm v ^ 2) :=
          mul_le_mul h3 h1 (tnorm_nonneg _) (coordMax_nonneg x)
      _ = _ := by ring
  refine (Finset.sum_le_sum fun p _ => hterm p).trans (le_of_eq ?_)
  rw [Finset.sum_const, Finset.card_univ]
  simp
  ring

theorem rr_ne (ha : 3 ≤ a) : rr a ≠ 0 := by
  have : (a : ℚ) ≠ 0 := by exact_mod_cast (show a ≠ 0 by omega)
  rw [rr_eq]
  exact mono_ne_zero (inv_ne_zero this) _

theorem zSrc_ne (ha : 3 ≤ a) (s : Fin 2) : zSrc a s ≠ 0 := by
  have : (a : ℚ) ≠ 0 := by exact_mod_cast (show a ≠ 0 by omega)
  fin_cases s
  · simp only [Fin.zero_eta, zSrc_zero, z0_eq]
    exact mono_ne_zero (by positivity) _
  · simp only [Fin.mk_one, zSrc_one, z1_eq]
    exact mono_ne_zero (by positivity) _

theorem theta_mul_root_pow (ha : 3 ≤ a) (s : Fin 2) {k L N M : ℕ} (hN : T0 k = N + k * L)
    (hM : k = M + L) : thetaCoeff a s k * rootVal a k s ^ L = rr a ^ N * zSrc a s ^ M := by
  have hN' : k * (k - 1) / 2 = N + k * L := hN
  unfold thetaCoeff rootVal
  rw [ring_inverse_eq, hN']
  have hr := rr_ne ha
  have hz := zSrc_ne ha s
  subst hM
  rw [inv_pow, mul_pow, ← pow_mul, pow_add, pow_add]
  field_simp

end Collatz.L3667
