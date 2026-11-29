/-
Collatz/ModelsComputation/L9233_ExactCofactorCenters/Proof.lean -- proof of
claim L9233.

Wiki claim: wiki/theory/models_computation/L9233_exact_cofactor_centers (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* 2-adic analysis from scratch on the series `padicExp`, `padicLog`: term
  norm bounds (`‖n!‖⁻¹ ≤ 2^n`, `‖1/n‖ ≤ n`), summability for arguments of
  norm at most `1/8`, the exact norms `‖exp w - 1‖ = ‖w‖` and
  `‖log(1+t)‖ = ‖t‖`, and additivity of `exp` through the Cauchy product
  (`padicExp_add`, `padicExp_natCast_mul`, `padicExp_injOn`).
* `exp ∘ log = id` on `1 + 8ℤ_2` (`padicExp_padicLog`): Mathlib's formal
  identity `PowerSeries.subst_exp_log` transported to `ℚ_[2]` by a Gauss-norm
  coefficient bound on `log^n` (`norm_coeff_log_pow_le`), the Cauchy powers of
  the evaluated series (`tsum_coeff_log_pow`) and a Fubini swap of the double
  series; `log ∘ exp = id` follows from injectivity of `exp`.
* The limit and the root: `log 9 = 8 L` from `log(9^(2^h)) = 2^h log 9`
  against `9^(2^h) = 1 + 2^(h+3) A_h(1)` (`norm_L_sub_Aseq`,
  `tendsto_Aseq`, `norm_L_sub_five`); existence and uniqueness of the even
  root `η` through `exp` as an isometric group isomorphism
  (`root_exists`, `root_unique`).
* The exact center: `A_h(u) = u L E(z)` (`Aseq_eq`), `3^(h+2) = exp((h+2) λ)`
  (`three_pow_eq`), and the factorization
  `3^(h+3) A_h(u) + 1 = 3 L exp((η+2) λ) (exp((h-x*) λ) - 1)`
  (`main_identity`), whence `s = v2 (h - x*)` and `v2 (x* - η(u)) = h`
  (`main_vals`); the exact norm `‖E(z) - 1‖ = 2‖z‖` comes from the sharp
  second-order term of `exp` (`norm_padicExp_sub_one_sub`).
* The three cases for `s` by the ultrametric trichotomy, and the tie bound
  from two units of `ℤ_2` differing by an even element (`case_analysis`,
  `unit_sub_le_half`); sharpness at `(h, u) = (2, 57)` by kernel evaluation of
  the integer `3^5 A_2(57) + 1` (`attains_tie`).
* The actual successor and the boundary pair: arithmetic of the odd letter
  `o` on `x + 1 = 2^t w` (`oStep_iterate`, `oStep_run`), the exact power of two
  in `N` (`split_two_pow`, `run_from_N`), the `u` letter at `Z`
  (`dvd_Z`) and the two branches of the even letter at `B` (`succ_general`).
-/
import Collatz.ModelsComputation.L9233_ExactCofactorCenters.Statement

open Filter Topology

namespace Collatz.L9233

lemma norm_natCast_le_one (n : ℕ) : ‖(n : ℚ_[2])‖ ≤ 1 := by
  exact_mod_cast Padic.norm_int_le_one (p := 2) (n : ℤ)

lemma norm_inv_natCast_le (n : ℕ) (hn : n ≠ 0) : ‖((n : ℚ_[2]))⁻¹‖ ≤ n := by
  have h0 : (n : ℚ_[2]) ≠ 0 := by exact_mod_cast hn
  rw [norm_inv, Padic.norm_eq_zpow_neg_valuation h0, Padic.valuation_natCast, zpow_neg, inv_inv]
  have : (2 : ℕ) ^ padicValNat 2 n ≤ n := Nat.le_of_dvd (Nat.pos_of_ne_zero hn) pow_padicValNat_dvd
  have h2 : ((2 : ℕ) : ℝ) ^ padicValNat 2 n ≤ (n : ℝ) := by exact_mod_cast this
  simpa using h2

lemma norm_inv_factorial_le (n : ℕ) : ‖((n.factorial : ℕ) : ℚ_[2])⁻¹‖ ≤ 2 ^ n := by
  have hn : n.factorial ≠ 0 := Nat.factorial_ne_zero n
  have h0 : ((n.factorial : ℕ) : ℚ_[2]) ≠ 0 := by exact_mod_cast hn
  rw [norm_inv, Padic.norm_eq_zpow_neg_valuation h0, Padic.valuation_natCast, zpow_neg, inv_inv]
  have hv : padicValNat 2 n.factorial ≤ n := by
    have := sub_one_mul_padicValNat_factorial (p := 2) n
    omega
  have : ((2 : ℕ) : ℝ) ^ padicValNat 2 n.factorial ≤ 2 ^ n := by
    simpa using pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) hv
  simpa using this

lemma norm_exp_term_le (z : ℚ_[2]) (n : ℕ) :
    ‖z ^ n / (n.factorial : ℚ_[2])‖ ≤ (2 * ‖z‖) ^ n := by
  rw [div_eq_mul_inv, norm_mul, norm_pow, mul_pow, mul_comm (2 ^ n)]
  exact mul_le_mul_of_nonneg_left (by simpa using norm_inv_factorial_le n) (by positivity)

lemma norm_log_term_le (t : ℚ_[2]) (n : ℕ) :
    ‖(-1) ^ n * t ^ (n + 1) / ((n + 1 : ℕ) : ℚ_[2])‖ ≤ ‖t‖ ^ (n + 1) * (n + 1) := by
  rw [div_eq_mul_inv, norm_mul, norm_mul, norm_pow, norm_neg, norm_one, one_pow, one_mul, norm_pow]
  exact mul_le_mul_of_nonneg_left (by simpa using norm_inv_natCast_le (n + 1) (by omega)) (by positivity)

lemma norm_log_term_le' (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) (n : ℕ) :
    ‖(-1) ^ n * t ^ (n + 1) / ((n + 1 : ℕ) : ℚ_[2])‖ ≤ (1 / 4) ^ (n + 1) := by
  refine (norm_log_term_le t n).trans ?_
  have h1 : ‖t‖ ^ (n + 1) ≤ (1 / 8) ^ (n + 1) := pow_le_pow_left₀ (norm_nonneg _) ht _
  have h2 : ((n : ℝ) + 1) ≤ 2 ^ (n + 1) := by
    have : n + 1 < 2 ^ (n + 1) := Nat.lt_two_pow_self
    exact_mod_cast this.le
  calc ‖t‖ ^ (n + 1) * ((n : ℝ) + 1) ≤ (1 / 8) ^ (n + 1) * 2 ^ (n + 1) :=
        mul_le_mul h1 h2 (by positivity) (by positivity)
    _ = (1 / 4) ^ (n + 1) := by rw [← mul_pow]; norm_num

lemma summable_exp (z : ℚ_[2]) (hz : ‖z‖ ≤ 1 / 8) :
    Summable fun n : ℕ => z ^ n / (n.factorial : ℚ_[2]) := by
  refine Summable.of_norm_bounded (g := fun n : ℕ => (1 / 4 : ℝ) ^ n)
    (summable_geometric_of_lt_one (by norm_num) (by norm_num)) fun n => ?_
  refine (norm_exp_term_le z n).trans ?_
  exact pow_le_pow_left₀ (by positivity) (by linarith) n

lemma summable_log (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) :
    Summable fun n : ℕ => (-1) ^ n * t ^ (n + 1) / ((n + 1 : ℕ) : ℚ_[2]) := by
  refine Summable.of_norm_bounded (g := fun n : ℕ => (1 / 4 : ℝ) ^ (n + 1))
    ((summable_nat_add_iff 1).2 (summable_geometric_of_lt_one (by norm_num) (by norm_num)))
    fun n => norm_log_term_le' t ht n

lemma padicExp_zero : padicExp 0 = 1 := by
  unfold padicExp
  rw [tsum_eq_single 0]
  · simp
  · intro n hn; simp [zero_pow hn]

lemma padicExp_sub_one_sub (z : ℚ_[2]) (hz : ‖z‖ ≤ 1 / 8) :
    ‖padicExp z - 1 - z‖ ≤ 4 * ‖z‖ ^ 2 := by
  have hs := summable_exp z hz
  have h := hs.sum_add_tsum_nat_add 2
  have e : padicExp z - 1 - z = ∑' n : ℕ, z ^ (n + 2) / ((n + 2).factorial : ℚ_[2]) := by
    unfold padicExp
    rw [← h]
    simp [Finset.sum_range_succ]
    ring
  rw [e]
  refine IsUltrametricDist.norm_tsum_le_of_forall_le_of_nonneg (by positivity) fun n => ?_
  refine (norm_exp_term_le z (n + 2)).trans ?_
  have h2 : 2 * ‖z‖ ≤ 1 / 4 := by linarith
  calc (2 * ‖z‖) ^ (n + 2) ≤ (2 * ‖z‖) ^ 2 :=
        pow_le_pow_of_le_one (by positivity) (by linarith) (by omega)
    _ = 4 * ‖z‖ ^ 2 := by ring

lemma norm_padicExp_sub_one (z : ℚ_[2]) (hz : ‖z‖ ≤ 1 / 8) : ‖padicExp z - 1‖ = ‖z‖ := by
  rcases eq_or_ne z 0 with rfl | hz0
  · simp [padicExp_zero]
  have hpos : 0 < ‖z‖ := norm_pos_iff.2 hz0
  have h := padicExp_sub_one_sub z hz
  refine Padic.norm_eq_of_norm_sub_lt_right ?_
  have : 4 * ‖z‖ ^ 2 < ‖z‖ := by nlinarith
  linarith

lemma norm_padicExp (z : ℚ_[2]) (hz : ‖z‖ ≤ 1 / 8) : ‖padicExp z‖ = 1 := by
  have h := norm_padicExp_sub_one z hz
  have : padicExp z = 1 + (padicExp z - 1) := by ring
  rw [this, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm (by rw [h]; norm_num; linarith)]
  rw [h]; simp; linarith

lemma padicLog_sub (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) :
    ‖padicLog (1 + t) - t‖ ≤ 4 * ‖t‖ ^ 2 := by
  have hs := summable_log t ht
  have h := hs.sum_add_tsum_nat_add 1
  have e : padicLog (1 + t) - t = ∑' n : ℕ, (-1) ^ (n + 1) * t ^ (n + 1 + 1) / ((n + 1 + 1 : ℕ) : ℚ_[2]) := by
    unfold padicLog
    rw [add_sub_cancel_left, ← h]
    simp
  rw [e]
  refine IsUltrametricDist.norm_tsum_le_of_forall_le_of_nonneg (by positivity) fun n => ?_
  refine (norm_log_term_le t (n + 1)).trans ?_
  have h2 : ((n + 1 : ℕ) : ℝ) + 1 ≤ 2 ^ (n + 2) := by
    have : n + 1 + 1 < 2 ^ (n + 1 + 1) := Nat.lt_two_pow_self
    exact_mod_cast this.le
  have h3 : ‖t‖ ^ n ≤ (1 / 8) ^ n := pow_le_pow_left₀ (norm_nonneg _) ht _
  calc ‖t‖ ^ (n + 1 + 1) * (((n + 1 : ℕ) : ℝ) + 1)
      = ‖t‖ ^ 2 * (‖t‖ ^ n * (((n + 1 : ℕ) : ℝ) + 1)) := by ring
    _ ≤ ‖t‖ ^ 2 * ((1 / 8) ^ n * 2 ^ (n + 2)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul h3 h2 (by positivity) (by positivity)) (by positivity)
    _ = ‖t‖ ^ 2 * (4 * (1 / 4) ^ n) := by
        have e4 : ((1 : ℝ) / 8) ^ n * 2 ^ n = (1 / 4) ^ n := by rw [← mul_pow]; norm_num
        congr 1
        calc (1 / 8 : ℝ) ^ n * 2 ^ (n + 2) = 4 * ((1 / 8) ^ n * 2 ^ n) := by rw [pow_add]; ring
          _ = 4 * (1 / 4) ^ n := by rw [e4]
    _ ≤ 4 * ‖t‖ ^ 2 := by
        have : (1 / 4 : ℝ) ^ n ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
        nlinarith [sq_nonneg ‖t‖]


lemma norm_padicLog_one_add (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) : ‖padicLog (1 + t)‖ = ‖t‖ := by
  rcases eq_or_ne t 0 with rfl | ht0
  · simp [padicLog]
  have hpos : 0 < ‖t‖ := norm_pos_iff.2 ht0
  have h := padicLog_sub t ht
  have : 4 * ‖t‖ ^ 2 < ‖t‖ := by nlinarith
  exact Padic.norm_eq_of_norm_sub_lt_right (by linarith)

lemma norm_padicLog (y : ℚ_[2]) (hy : ‖y - 1‖ ≤ 1 / 8) : ‖padicLog y‖ = ‖y - 1‖ := by
  have := norm_padicLog_one_add (y - 1) hy
  simpa using this

lemma summable_norm_exp (z : ℚ_[2]) (hz : ‖z‖ ≤ 1 / 8) :
    Summable fun n : ℕ => ‖z ^ n / (n.factorial : ℚ_[2])‖ := by
  refine Summable.of_nonneg_of_le (fun n => norm_nonneg _) (fun n => ?_)
    (summable_geometric_of_lt_one (r := 1 / 4) (by norm_num) (by norm_num))
  refine (norm_exp_term_le z n).trans ?_
  exact pow_le_pow_left₀ (by positivity) (by linarith) n

lemma exp_term_add (a b : ℚ_[2]) (n : ℕ) :
    ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n,
      a ^ kl.1 / (kl.1.factorial : ℚ_[2]) * (b ^ kl.2 / (kl.2.factorial : ℚ_[2])) =
      (a + b) ^ n / (n.factorial : ℚ_[2]) := by
  rw [(Commute.all a b).add_pow', Finset.sum_div]
  refine Finset.sum_congr rfl fun kl hkl => ?_
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hkl
  obtain ⟨i, j⟩ := kl
  simp only at hkl ⊢
  subst hkl
  have h := Nat.choose_mul_factorial_mul_factorial (Nat.le_add_right i j)
  rw [Nat.add_sub_cancel_left] at h
  have hi : (i.factorial : ℚ_[2]) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero i
  have hj : (j.factorial : ℚ_[2]) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero j
  have hij : ((i + j).factorial : ℚ_[2]) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero _
  have h' : (((i + j).choose i : ℕ) : ℚ_[2]) * i.factorial * j.factorial = (i + j).factorial := by
    exact_mod_cast h
  rw [nsmul_eq_mul]
  field_simp
  rw [← h']
  ring

lemma padicExp_add (a b : ℚ_[2]) (ha : ‖a‖ ≤ 1 / 8) (hb : ‖b‖ ≤ 1 / 8) :
    padicExp (a + b) = padicExp a * padicExp b := by
  unfold padicExp
  rw [tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm (summable_norm_exp a ha)
    (summable_norm_exp b hb)]
  exact tsum_congr fun n => (exp_term_add a b n).symm

lemma norm_add_le_eighth (a b : ℚ_[2]) (ha : ‖a‖ ≤ 1 / 8) (hb : ‖b‖ ≤ 1 / 8) :
    ‖a + b‖ ≤ 1 / 8 :=
  (IsUltrametricDist.norm_add_le_max a b).trans (max_le ha hb)

lemma norm_natCast_mul_le (m : ℕ) (w : ℚ_[2]) : ‖(m : ℚ_[2]) * w‖ ≤ ‖w‖ := by
  rw [norm_mul]
  exact mul_le_of_le_one_left (norm_nonneg _) (norm_natCast_le_one m)

lemma padicExp_natCast_mul (m : ℕ) (w : ℚ_[2]) (hw : ‖w‖ ≤ 1 / 8) :
    padicExp ((m : ℚ_[2]) * w) = padicExp w ^ m := by
  induction m with
  | zero => simp [padicExp_zero]
  | succ m ih =>
    have e : ((m + 1 : ℕ) : ℚ_[2]) * w = (m : ℚ_[2]) * w + w := by push_cast; ring
    rw [e, padicExp_add _ _ ((norm_natCast_mul_le m w).trans hw) hw, ih, pow_succ]

lemma padicExp_sub (a b : ℚ_[2]) (ha : ‖a‖ ≤ 1 / 8) (hb : ‖b‖ ≤ 1 / 8) :
    padicExp (a - b) * padicExp b = padicExp a := by
  have hb' : ‖-b‖ ≤ 1 / 8 := by rwa [norm_neg]
  rw [sub_eq_add_neg, ← padicExp_add _ _ (norm_add_le_eighth a (-b) ha hb') hb, neg_add_cancel_right]

lemma padicExp_injOn (a b : ℚ_[2]) (ha : ‖a‖ ≤ 1 / 8) (hb : ‖b‖ ≤ 1 / 8)
    (h : padicExp a = padicExp b) : a = b := by
  have hab : ‖a - b‖ ≤ 1 / 8 := by
    have := norm_add_le_eighth a (-b) ha (by rwa [norm_neg])
    simpa [sub_eq_add_neg] using this
  have h1 := padicExp_sub a b ha hb
  rw [h] at h1
  have hb0 : padicExp b ≠ 0 := by
    intro h0; have := norm_padicExp b hb; rw [h0] at this; simp at this
  have h2 : padicExp (a - b) = 1 := by
    have : padicExp (a - b) * padicExp b = 1 * padicExp b := by rw [h1, one_mul]
    exact mul_right_cancel₀ hb0 this
  have h3 := norm_padicExp_sub_one (a - b) hab
  rw [h2, sub_self, norm_zero] at h3
  exact sub_eq_zero.1 (norm_eq_zero.1 h3.symm)


open PowerSeries in
lemma norm_coeff_log_le (j : ℕ) : ‖coeff j (PowerSeries.log ℚ_[2])‖ ≤ (1 / 4) * 4 ^ j := by
  rw [PowerSeries.coeff_log]
  split_ifs with hj
  · subst hj; simp
  · have e : (algebraMap ℚ ℚ_[2]) ((-1 : ℚ) ^ (j + 1) / j) = (-1) ^ (j + 1) / (j : ℚ_[2]) := by
      simp
    rw [e, norm_div, norm_pow, norm_neg, norm_one, one_pow]
    have h1 : ‖((j : ℕ) : ℚ_[2])⁻¹‖ ≤ j := norm_inv_natCast_le j hj
    rw [norm_inv] at h1
    obtain ⟨i, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hj
    have h2 : (i : ℝ) + 1 ≤ 4 ^ i := by
      have : i < 2 ^ i := Nat.lt_two_pow_self
      have h3 : 2 ^ i ≤ 4 ^ i := Nat.pow_le_pow_left (by norm_num) i
      have : i + 1 ≤ 4 ^ i := by omega
      exact_mod_cast this
    rw [one_div]
    refine h1.trans ?_
    push_cast
    rw [pow_succ]
    linarith


open PowerSeries in
lemma norm_coeff_log_pow_le (n k : ℕ) :
    ‖coeff k (PowerSeries.log ℚ_[2] ^ n)‖ ≤ (1 / 4) ^ n * 4 ^ k := by
  induction n generalizing k with
  | zero =>
    rw [pow_zero, coeff_one, pow_zero, one_mul]
    split_ifs
    · simpa using one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 4) (n := k)
    · simp
  | succ n ih =>
    rw [pow_succ, coeff_mul]
    refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity) fun kl hkl => ?_
    rw [Finset.HasAntidiagonal.mem_antidiagonal] at hkl
    rw [norm_mul]
    calc ‖coeff kl.1 (PowerSeries.log ℚ_[2] ^ n)‖ * ‖coeff kl.2 (PowerSeries.log ℚ_[2])‖
        ≤ ((1 / 4) ^ n * 4 ^ kl.1) * ((1 / 4) * 4 ^ kl.2) :=
          mul_le_mul (ih _) (norm_coeff_log_le _) (norm_nonneg _) (by positivity)
      _ = (1 / 4) ^ (n + 1) * 4 ^ k := by rw [← hkl, pow_add, pow_succ]; ring

open PowerSeries in
lemma norm_coeff_mul_pow_le (f : PowerSeries ℚ_[2]) (C : ℝ) (hC : 0 ≤ C)
    (hf : ∀ k, ‖coeff k f‖ ≤ C * 4 ^ k) (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) (k : ℕ) :
    ‖coeff k f * t ^ k‖ ≤ C * (1 / 2) ^ k := by
  rw [norm_mul, norm_pow]
  calc ‖coeff k f‖ * ‖t‖ ^ k ≤ (C * 4 ^ k) * (1 / 8) ^ k :=
        mul_le_mul (hf k) (pow_le_pow_left₀ (norm_nonneg _) ht k) (by positivity) (by positivity)
    _ = C * (1 / 2) ^ k := by
        rw [mul_assoc, ← mul_pow]; norm_num

open PowerSeries in
lemma summable_norm_coeff_mul_pow (f : PowerSeries ℚ_[2]) (C : ℝ) (hC : 0 ≤ C)
    (hf : ∀ k, ‖coeff k f‖ ≤ C * 4 ^ k) (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) :
    Summable fun k => ‖coeff k f * t ^ k‖ :=
  Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (norm_coeff_mul_pow_le f C hC hf t ht)
    ((summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left C)

open PowerSeries in
lemma tsum_coeff_mul (f g : PowerSeries ℚ_[2]) (C D : ℝ) (hC : 0 ≤ C) (hD : 0 ≤ D)
    (hf : ∀ k, ‖coeff k f‖ ≤ C * 4 ^ k) (hg : ∀ k, ‖coeff k g‖ ≤ D * 4 ^ k)
    (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) :
    (∑' k, coeff k f * t ^ k) * (∑' k, coeff k g * t ^ k) = ∑' k, coeff k (f * g) * t ^ k := by
  rw [tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm
    (summable_norm_coeff_mul_pow f C hC hf t ht) (summable_norm_coeff_mul_pow g D hD hg t ht)]
  refine tsum_congr fun n => ?_
  rw [coeff_mul, Finset.sum_mul]
  refine Finset.sum_congr rfl fun kl hkl => ?_
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hkl
  rw [← hkl, pow_add]; ring

open PowerSeries in
lemma tsum_coeff_log_pow (n : ℕ) (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) :
    (∑' k, coeff k (PowerSeries.log ℚ_[2]) * t ^ k) ^ n =
      ∑' k, coeff k (PowerSeries.log ℚ_[2] ^ n) * t ^ k := by
  induction n with
  | zero =>
    rw [pow_zero, pow_zero]
    rw [tsum_eq_single 0]
    · simp
    · intro k hk; simp [coeff_one, hk]
  | succ n ih =>
    rw [pow_succ, ih, pow_succ]
    refine tsum_coeff_mul _ _ ((1 / 4) ^ n) (1 / 4) (by positivity) (by positivity)
      (fun k => norm_coeff_log_pow_le n k) (fun k => ?_) t ht
    simpa using norm_coeff_log_le k


open PowerSeries in
lemma padicLog_eq_tsum (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) :
    padicLog (1 + t) = ∑' k, coeff k (PowerSeries.log ℚ_[2]) * t ^ k := by
  have hs : Summable fun k => coeff k (PowerSeries.log ℚ_[2]) * t ^ k :=
    (summable_norm_coeff_mul_pow _ (1 / 4) (by norm_num)
      (fun k => norm_coeff_log_le k) t ht).of_norm
  rw [hs.tsum_eq_zero_add]
  simp only [PowerSeries.coeff_log, ite_true, zero_mul, zero_add, Nat.succ_ne_zero, ite_false]
  unfold padicLog
  refine tsum_congr fun n => ?_
  rw [add_sub_cancel_left]
  have e : (algebraMap ℚ ℚ_[2]) ((-1 : ℚ) ^ (n + 1 + 1) / ((n + 1 : ℕ) : ℚ)) =
      (-1) ^ n / ((n + 1 : ℕ) : ℚ_[2]) := by
    simp [pow_succ]
  rw [e]; ring

open PowerSeries in
lemma padicExp_padicLog (t : ℚ_[2]) (ht : ‖t‖ ≤ 1 / 8) : padicExp (padicLog (1 + t)) = 1 + t := by
  rw [padicLog_eq_tsum t ht]
  -- expand w ^ n / n! as a double series
  have h1 : ∀ n : ℕ, (∑' k, coeff k (PowerSeries.log ℚ_[2]) * t ^ k) ^ n / (n.factorial : ℚ_[2]) =
      ∑' k, ((n.factorial : ℚ_[2]))⁻¹ * (coeff k (PowerSeries.log ℚ_[2] ^ n) * t ^ k) := by
    intro n
    rw [tsum_mul_left, div_eq_mul_inv, mul_comm, tsum_coeff_log_pow n t ht]
  unfold padicExp
  simp_rw [h1]
  -- Fubini
  have hsum : Summable (Function.uncurry fun (n k : ℕ) =>
      ((n.factorial : ℚ_[2]))⁻¹ * (coeff k (PowerSeries.log ℚ_[2] ^ n) * t ^ k)) := by
    refine Summable.of_norm_bounded (g := fun p : ℕ × ℕ => (1 / 2 : ℝ) ^ p.1 * (1 / 2 : ℝ) ^ p.2)
      (Summable.mul_of_nonneg (summable_geometric_of_lt_one (by norm_num) (by norm_num))
        (summable_geometric_of_lt_one (by norm_num) (by norm_num))
        (fun _ => by positivity) (fun _ => by positivity)) ?_
    rintro ⟨n, k⟩
    simp only [Function.uncurry_apply_pair]
    rw [norm_mul]
    have h2 : ‖coeff k (PowerSeries.log ℚ_[2] ^ n) * t ^ k‖ ≤ (1 / 4) ^ n * (1 / 2) ^ k :=
      norm_coeff_mul_pow_le (PowerSeries.log ℚ_[2] ^ n) ((1 / 4) ^ n) (by positivity)
        (fun k => norm_coeff_log_pow_le n k) t ht k
    calc ‖((n.factorial : ℚ_[2]))⁻¹‖ * ‖coeff k (PowerSeries.log ℚ_[2] ^ n) * t ^ k‖
        ≤ 2 ^ n * ((1 / 4) ^ n * (1 / 2) ^ k) :=
          mul_le_mul (norm_inv_factorial_le n) h2 (norm_nonneg _) (by positivity)
      _ = (1 / 2) ^ n * (1 / 2) ^ k := by
          rw [← mul_assoc, ← mul_pow]; norm_num
  rw [← Summable.tsum_comm hsum]
  -- the inner sums are the coefficients of exp ∘ log
  have h3 : ∀ k : ℕ, ∑' n : ℕ, ((n.factorial : ℚ_[2]))⁻¹ *
      (coeff k (PowerSeries.log ℚ_[2] ^ n) * t ^ k) =
      coeff k (1 + (X : PowerSeries ℚ_[2])) * t ^ k := by
    intro k
    rw [← PowerSeries.subst_exp_log ℚ_[2], PowerSeries.coeff_subst' HasSubst.log]
    have hfin := tsum_eq_finsum (L := SummationFilter.unconditional ℕ)
      (PowerSeries.coeff_subst_finite' (HasSubst.log (A := ℚ_[2])) (PowerSeries.exp ℚ_[2]) k)
    rw [← hfin, ← tsum_mul_right]
    refine tsum_congr fun n => ?_
    rw [PowerSeries.coeff_exp]
    simp [mul_assoc]
  simp_rw [h3]
  rw [tsum_eq_sum (s := Finset.range 2)]
  · simp [Finset.sum_range_succ, coeff_one, coeff_X]
  · intro k hk
    have h2 : 1 < k := by simpa using hk
    have h0 : k ≠ 0 := by omega
    have h1' : k ≠ 1 := by omega
    simp [coeff_one, coeff_X, h0, h1']


lemma padicExp_padicLog' (y : ℚ_[2]) (hy : ‖y - 1‖ ≤ 1 / 8) : padicExp (padicLog y) = y := by
  have := padicExp_padicLog (y - 1) hy
  simpa using this

lemma norm_padicLog_le (y : ℚ_[2]) (hy : ‖y - 1‖ ≤ 1 / 8) : ‖padicLog y‖ ≤ 1 / 8 := by
  rw [norm_padicLog y hy]; exact hy

lemma padicLog_padicExp (w : ℚ_[2]) (hw : ‖w‖ ≤ 1 / 8) : padicLog (padicExp w) = w := by
  have h1 : ‖padicExp w - 1‖ = ‖w‖ := norm_padicExp_sub_one w hw
  have h2 : ‖padicExp w - 1‖ ≤ 1 / 8 := by rw [h1]; exact hw
  have h3 : ‖padicLog (padicExp w)‖ ≤ 1 / 8 := norm_padicLog_le _ h2
  exact padicExp_injOn _ _ h3 hw (by rw [padicExp_padicLog' _ h2])

lemma norm_two_pow (n : ℕ) : ‖(2 : ℚ_[2]) ^ n‖ = (1 / 2) ^ n := by
  have := Padic.norm_p_pow (p := 2) n
  simp only [Nat.cast_ofNat] at this
  rw [this]
  simp

lemma norm_eight : ‖(8 : ℚ_[2])‖ = 1 / 8 := by
  have := norm_two_pow 3
  norm_num at this
  norm_num [this]
  


lemma two_pow_dvd_nine_pow_one (h : ℕ) : 2 ^ (h + 3) ∣ 9 ^ (2 ^ h) - 1 := by
  induction h with
  | zero => norm_num
  | succ h ih =>
    obtain ⟨k, hk⟩ := ih
    have h1 : 1 ≤ 9 ^ (2 ^ h) := Nat.one_le_pow _ _ (by norm_num)
    have h2 : 9 ^ (2 ^ h) = 1 + 2 ^ (h + 3) * k := by omega
    have h3 : 9 ^ (2 ^ (h + 1)) = 1 + 2 ^ (h + 1 + 3) * (k + 2 ^ (h + 2) * k ^ 2) := by
      rw [pow_succ, pow_mul, h2]; ring
    rw [h3]
    exact ⟨k + 2 ^ (h + 2) * k ^ 2, by omega⟩

lemma two_pow_dvd_nine_pow (h u : ℕ) : 2 ^ (h + 3) ∣ 9 ^ (2 ^ h * u) - 1 := by
  refine (two_pow_dvd_nine_pow_one h).trans ?_
  rw [pow_mul]
  simpa using Nat.sub_dvd_pow_sub_pow (9 ^ 2 ^ h) 1 u

lemma Aseq_spec (h u : ℕ) : 2 ^ (h + 3) * Aseq h u + 1 = 9 ^ (2 ^ h * u) := by
  have h1 : 1 ≤ 9 ^ (2 ^ h * u) := Nat.one_le_pow _ _ (by norm_num)
  unfold Aseq
  rw [Nat.mul_div_cancel' (two_pow_dvd_nine_pow h u)]
  omega

lemma nine_pow_cast (h u : ℕ) :
    (9 : ℚ_[2]) ^ (2 ^ h * u) = 1 + 2 ^ (h + 3) * (Aseq h u : ℚ_[2]) := by
  have := congrArg (Nat.cast : ℕ → ℚ_[2]) (Aseq_spec h u)
  push_cast at this
  rw [← this]; ring

lemma norm_nine_sub_one : ‖(9 : ℚ_[2]) - 1‖ = 1 / 8 := by
  have : (9 : ℚ_[2]) - 1 = 8 := by norm_num
  rw [this, norm_eight]

lemma padicExp_padicLog_nine : padicExp (padicLog 9) = 9 :=
  padicExp_padicLog' 9 (by rw [norm_nine_sub_one])

lemma norm_padicLog_nine : ‖padicLog 9‖ = 1 / 8 := by
  rw [norm_padicLog 9 (by rw [norm_nine_sub_one]), norm_nine_sub_one]

lemma padicLog_nine_pow (m : ℕ) : padicLog (9 ^ m) = (m : ℚ_[2]) * padicLog 9 := by
  have hw : ‖(m : ℚ_[2]) * padicLog 9‖ ≤ 1 / 8 :=
    (norm_natCast_mul_le m _).trans (by rw [norm_padicLog_nine])
  have h1 : padicExp ((m : ℚ_[2]) * padicLog 9) = 9 ^ m := by
    rw [padicExp_natCast_mul m _ (by rw [norm_padicLog_nine]), padicExp_padicLog_nine]
  rw [← h1, padicLog_padicExp _ hw]

lemma norm_L_sub_Aseq (h : ℕ) :
    ‖padicLog 9 / 8 - (Aseq h 1 : ℚ_[2])‖ ≤ (1 / 2) ^ (h + 1) := by
  set A : ℚ_[2] := (Aseq h 1 : ℚ_[2]) with hA
  set s : ℚ_[2] := 2 ^ (h + 3) * A with hs
  set r : ℝ := (1 / 2) ^ h with hr
  have hrpos : 0 < r := by positivity
  have hAn : ‖A‖ ≤ 1 := norm_natCast_le_one _
  have hsn : ‖s‖ ≤ r / 8 := by
    rw [hs, norm_mul, norm_two_pow]
    calc (1 / 2 : ℝ) ^ (h + 3) * ‖A‖ ≤ (1 / 2) ^ (h + 3) * 1 :=
          mul_le_mul_of_nonneg_left hAn (by positivity)
      _ = r / 8 := by rw [hr, pow_add]; norm_num; ring
  have hr1 : r ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have hs8 : ‖s‖ ≤ 1 / 8 := by linarith
  have e9 : (9 : ℚ_[2]) ^ (2 ^ h * 1) = 1 + s := nine_pow_cast h 1
  have hlog : padicLog (1 + s) = ((2 ^ h * 1 : ℕ) : ℚ_[2]) * padicLog 9 := by
    rw [← e9]; exact padicLog_nine_pow _
  have h1 := padicLog_sub s hs8
  rw [hlog] at h1
  have e2 : ((2 ^ h * 1 : ℕ) : ℚ_[2]) * padicLog 9 - s = 2 ^ h * (padicLog 9 - 8 * A) := by
    rw [hs]; push_cast; ring
  rw [e2, norm_mul, norm_two_pow] at h1
  have h2 : ‖s‖ ^ 2 ≤ (r / 8) ^ 2 := pow_le_pow_left₀ (norm_nonneg _) hsn 2
  have h3 : r * ‖padicLog 9 - 8 * A‖ ≤ r * (r / 16) := by
    have : (1 / 2 : ℝ) ^ h = r := hr.symm
    rw [this] at h1
    nlinarith
  have h4 : ‖padicLog 9 - 8 * A‖ ≤ r / 16 := le_of_mul_le_mul_left h3 hrpos
  have e3 : padicLog 9 / 8 - A = (padicLog 9 - 8 * A) / 8 := by ring
  rw [e3, norm_div, norm_eight]
  rw [pow_succ]
  have : r / 16 * 8 ≤ r * (1 / 2) := by linarith
  calc ‖padicLog 9 - 8 * A‖ / (1 / 8) = ‖padicLog 9 - 8 * A‖ * 8 := by ring
    _ ≤ r / 16 * 8 := by linarith
    _ ≤ r * (1 / 2) := this


lemma tendsto_Aseq : Tendsto (fun h : ℕ => (Aseq h 1 : ℚ_[2])) atTop (𝓝 (padicLog 9 / 8)) := by
  rw [tendsto_iff_norm_sub_tendsto_zero]
  have h0 : Tendsto (fun h : ℕ => ((1 : ℝ) / 2) ^ (h + 1)) atTop (𝓝 0) :=
    (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)).comp
      (tendsto_add_atTop_nat 1)
  refine squeeze_zero (fun _ => norm_nonneg _) (fun h => ?_) h0
  rw [norm_sub_rev]
  exact norm_L_sub_Aseq h

lemma norm_L_sub_five : ‖padicLog 9 / 8 - 5‖ ≤ 1 / 8 := by
  have h1 := norm_L_sub_Aseq 2
  have hA : (Aseq 2 1 : ℚ_[2]) = 205 := by
    have : Aseq 2 1 = 205 := by decide +kernel
    rw [this]; norm_num
  rw [hA] at h1
  have h2 : ‖(205 : ℚ_[2]) - 5‖ ≤ 1 / 8 := by
    have : (205 : ℚ_[2]) - 5 = 8 * 25 := by norm_num
    rw [this, norm_mul, norm_eight]
    have : ‖(25 : ℚ_[2])‖ ≤ 1 := by exact_mod_cast norm_natCast_le_one 25
    nlinarith [norm_nonneg (25 : ℚ_[2])]
  have : padicLog 9 / 8 - 5 = (padicLog 9 / 8 - 205) + (205 - 5) := by ring
  rw [this]
  refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le ?_ h2)
  refine h1.trans ?_
  norm_num

lemma norm_five : ‖(5 : ℚ_[2])‖ = 1 := by
  exact_mod_cast (Padic.norm_natCast_eq_one_iff (p := 2) (n := 5)).2 (by norm_num)

lemma norm_three : ‖(3 : ℚ_[2])‖ = 1 := by
  exact_mod_cast (Padic.norm_natCast_eq_one_iff (p := 2) (n := 3)).2 (by norm_num)

lemma norm_L (L : ℚ_[2]) (hL : ‖L - 5‖ ≤ 1 / 8) : ‖L‖ = 1 := by
  have := Padic.norm_eq_of_norm_sub_lt_right (z1 := L) (z2 := 5) (by rw [norm_five]; linarith)
  rw [this, norm_five]

lemma norm_two : ‖(2 : ℚ_[2])‖ = 1 / 2 := by
  simpa using norm_two_pow 1

lemma norm_four : ‖(4 : ℚ_[2])‖ = 1 / 4 := by
  have := norm_two_pow 2
  norm_num at this ⊢
  exact this

lemma pow3_odd (η : ℚ_[2]) (hη : ‖η‖ ≤ 1 / 2) :
    pow3 (η + 3) = 3 * padicExp ((η + 2) * (padicLog 9 / 2)) := by
  have h1 : ‖η + 3‖ = 1 := by
    have := Padic.norm_eq_of_norm_sub_lt_right (z1 := η + 3) (z2 := 3)
      (by rw [norm_three, add_sub_cancel_right]; linarith)
    rw [this, norm_three]
  have hn : ¬ ‖η + 3‖ ≤ 1 / 2 := by rw [h1]; norm_num
  unfold pow3
  simp only [hn, ↓reduceIte]
  congr 2
  ring

lemma norm_lam : ‖padicLog 9 / 2‖ = 1 / 4 := by
  rw [norm_div, norm_padicLog_nine, norm_two]; norm_num


lemma norm_sub_le_max' (a b : ℚ_[2]) : ‖a - b‖ ≤ max ‖a‖ ‖b‖ := by
  rw [sub_eq_add_neg, ← norm_neg b]
  exact IsUltrametricDist.norm_add_le_max _ _

lemma log_nine_ne_zero : padicLog 9 ≠ 0 := by
  intro h; have := norm_padicLog_nine; rw [h] at this; norm_num at this

lemma lam_ne_zero : padicLog 9 / 2 ≠ 0 := by
  intro h; have := norm_lam; rw [h] at this; norm_num at this

lemma norm_mul_lam_le (x : ℚ_[2]) (hx : ‖x‖ ≤ 1 / 2) : ‖x * (padicLog 9 / 2)‖ ≤ 1 / 8 := by
  rw [norm_mul, norm_lam]
  nlinarith [norm_nonneg x]

lemma norm_two_add (η : ℚ_[2]) (hη : ‖η‖ ≤ 1 / 2) : ‖η + 2‖ ≤ 1 / 2 := by
  refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le hη ?_)
  rw [norm_two]

lemma root_unique (L : ℚ_[2]) (hL : ‖L - 5‖ ≤ 1 / 8) (η η' : ℚ_[2])
    (hη : ‖η‖ ≤ 1 / 2) (hη' : ‖η'‖ ≤ 1 / 2)
    (h : pow3 (η + 3) * L = -1) (h' : pow3 (η' + 3) * L = -1) : η = η' := by
  have hL0 : L ≠ 0 := by intro h0; have := norm_L L hL; rw [h0] at this; simp at this
  rw [pow3_odd η hη] at h
  rw [pow3_odd η' hη'] at h'
  have e : padicExp ((η + 2) * (padicLog 9 / 2)) = padicExp ((η' + 2) * (padicLog 9 / 2)) := by
    have h3 : (3 : ℚ_[2]) * L ≠ 0 := mul_ne_zero (by norm_num) hL0
    refine mul_left_cancel₀ h3 ?_
    linear_combination h - h'
  have := padicExp_injOn _ _ (norm_mul_lam_le _ (norm_two_add η hη))
    (norm_mul_lam_le _ (norm_two_add η' hη')) e
  have := mul_right_cancel₀ lam_ne_zero this
  linear_combination this

lemma root_exists (L : ℚ_[2]) (hL : ‖L - 5‖ ≤ 1 / 8) :
    ∃ η : ℚ_[2], ‖η‖ ≤ 1 / 2 ∧ pow3 (η + 3) * L = -1 := by
  have hL0 : L ≠ 0 := by intro h0; have := norm_L L hL; rw [h0] at this; simp at this
  have h3L : ‖(3 : ℚ_[2]) * L‖ = 1 := by rw [norm_mul, norm_three, norm_L L hL, one_mul]
  have h3L0 : (3 : ℚ_[2]) * L ≠ 0 := mul_ne_zero (by norm_num) hL0
  set y0 : ℚ_[2] := -1 / (3 * L) with hy0
  have h16 : ‖(16 : ℚ_[2])‖ = 1 / 16 := by
    have := norm_two_pow 4; norm_num at this; exact this
  have h1 : ‖y0 - 1‖ ≤ 1 / 8 := by
    have e : y0 - 1 = -(3 * (L - 5) + 16) / (3 * L) := by
      rw [hy0]; field_simp; ring
    rw [e, norm_div, norm_neg, h3L, div_one]
    refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le ?_ (by rw [h16]; norm_num))
    rw [norm_mul, norm_three, one_mul]; exact hL
  refine ⟨padicLog y0 / (padicLog 9 / 2) - 2, ?_, ?_⟩
  · refine (norm_sub_le_max' _ _).trans (max_le ?_ (by rw [norm_two]))
    rw [norm_div, norm_lam, norm_padicLog y0 h1]
    linarith
  · have e1 : (padicLog y0 / (padicLog 9 / 2) - 2 + 2) * (padicLog 9 / 2) = padicLog y0 := by
      have := log_nine_ne_zero
      field_simp
      ring
    have hη : ‖padicLog y0 / (padicLog 9 / 2) - 2‖ ≤ 1 / 2 := by
      refine (norm_sub_le_max' _ _).trans (max_le ?_ (by rw [norm_two]))
      rw [norm_div, norm_lam, norm_padicLog y0 h1]
      linarith
    rw [pow3_odd _ hη, e1, padicExp_padicLog' y0 h1, hy0]
    field_simp


lemma padicExp_sub_one_sub_sq (z : ℚ_[2]) (hz : ‖z‖ ≤ 1 / 8) :
    ‖padicExp z - 1 - z - z ^ 2 / 2‖ ≤ 8 * ‖z‖ ^ 3 := by
  have hs := summable_exp z hz
  have h := hs.sum_add_tsum_nat_add 3
  have e : padicExp z - 1 - z - z ^ 2 / 2 =
      ∑' n : ℕ, z ^ (n + 3) / ((n + 3).factorial : ℚ_[2]) := by
    unfold padicExp
    rw [← h]
    simp [Finset.sum_range_succ]
    ring
  rw [e]
  refine IsUltrametricDist.norm_tsum_le_of_forall_le_of_nonneg (by positivity) fun n => ?_
  refine (norm_exp_term_le z (n + 3)).trans ?_
  have h2 : 2 * ‖z‖ ≤ 1 / 4 := by linarith
  calc (2 * ‖z‖) ^ (n + 3) ≤ (2 * ‖z‖) ^ 3 :=
        pow_le_pow_of_le_one (by positivity) (by linarith) (by omega)
    _ = 8 * ‖z‖ ^ 3 := by ring

lemma norm_padicExp_sub_one_sub (z : ℚ_[2]) (hz : ‖z‖ ≤ 1 / 8) (hz0 : z ≠ 0) :
    ‖padicExp z - 1 - z‖ = 2 * ‖z‖ ^ 2 := by
  have hpos : 0 < ‖z‖ := norm_pos_iff.2 hz0
  have h := padicExp_sub_one_sub_sq z hz
  have h2 : ‖z ^ 2 / 2‖ = 2 * ‖z‖ ^ 2 := by
    rw [norm_div, norm_pow, norm_two]; ring
  have : 8 * ‖z‖ ^ 3 < ‖z ^ 2 / 2‖ := by
    rw [h2]; nlinarith [sq_nonneg ‖z‖, mul_pos hpos hpos]
  have := Padic.norm_eq_of_norm_sub_lt_right (z1 := padicExp z - 1 - z) (z2 := z ^ 2 / 2)
    (by linarith)
  rw [this, h2]

lemma norm_expRatio_sub_one (z : ℚ_[2]) (hz : ‖z‖ ≤ 1 / 8) (hz0 : z ≠ 0) :
    ‖(padicExp z - 1) / z - 1‖ = 2 * ‖z‖ := by
  have hpos : 0 < ‖z‖ := norm_pos_iff.2 hz0
  have e : (padicExp z - 1) / z - 1 = (padicExp z - 1 - z) / z := by field_simp
  rw [e, norm_div, norm_padicExp_sub_one_sub z hz hz0]
  field_simp


lemma norm_nat_sub_one_le (u : ℕ) (hu : u % 8 = 1) : ‖(u : ℚ_[2]) - 1‖ ≤ 1 / 8 := by
  obtain ⟨k, hk⟩ : ∃ k, u = 8 * k + 1 := ⟨u / 8, by omega⟩
  have : (u : ℚ_[2]) - 1 = 8 * k := by rw [hk]; push_cast; ring
  rw [this, norm_mul, norm_eight]
  have := norm_natCast_le_one k
  nlinarith [norm_nonneg (k : ℚ_[2])]

lemma norm_nat_eq_one (u : ℕ) (hu : u % 8 = 1) : ‖(u : ℚ_[2])‖ = 1 := by
  exact (Padic.norm_natCast_eq_one_iff (p := 2) (n := u)).2
    ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 (by omega))

lemma norm_zArg (L : ℚ_[2]) (hL : ‖L‖ = 1) (h u : ℕ) (hu : u % 8 = 1) :
    ‖zArg L h u‖ = (1 / 2) ^ (h + 3) := by
  unfold zArg
  rw [norm_mul, norm_mul, norm_two_pow, norm_nat_eq_one u hu, hL]; ring

lemma padicExp_zArg (L : ℚ_[2]) (hL : L = padicLog 9 / 8) (h u : ℕ) :
    padicExp (zArg L h u) = 9 ^ (2 ^ h * u) := by
  have e : zArg L h u = ((2 ^ h * u : ℕ) : ℚ_[2]) * padicLog 9 := by
    unfold zArg; rw [hL]; push_cast; ring
  rw [e, padicExp_natCast_mul _ _ (by rw [norm_padicLog_nine]), padicExp_padicLog_nine]

lemma Aseq_eq (L : ℚ_[2]) (hL : L = padicLog 9 / 8) (hL0 : L ≠ 0) (h u : ℕ) (hu : 0 < u) :
    (Aseq h u : ℚ_[2]) = u * L * expRatio (zArg L h u) := by
  have hz0 : zArg L h u ≠ 0 := by
    unfold zArg
    exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ (by norm_num)) (by exact_mod_cast hu.ne')) hL0
  have h1 := nine_pow_cast h u
  rw [← padicExp_zArg L hL h u] at h1
  unfold expRatio
  have h2 : padicExp (zArg L h u) - 1 = 2 ^ (h + 3) * (Aseq h u : ℚ_[2]) := by linear_combination h1
  rw [h2]
  unfold zArg
  have : (2 : ℚ_[2]) ^ (h + 3) ≠ 0 := pow_ne_zero _ (by norm_num)
  have : (u : ℚ_[2]) ≠ 0 := by exact_mod_cast hu.ne'
  field_simp

lemma three_pow_eq (h : ℕ) (hh : Even h) :
    (3 : ℚ_[2]) ^ (h + 3) = 3 * padicExp (((h : ℚ_[2]) + 2) * (padicLog 9 / 2)) := by
  obtain ⟨m, rfl⟩ := hh
  have e : (((m + m : ℕ) : ℚ_[2]) + 2) * (padicLog 9 / 2) = ((m + 1 : ℕ) : ℚ_[2]) * padicLog 9 := by
    push_cast; ring
  rw [e, padicExp_natCast_mul _ _ (by rw [norm_padicLog_nine]), padicExp_padicLog_nine]
  have : (9 : ℚ_[2]) = 3 ^ 2 := by norm_num
  rw [this, ← pow_mul]
  rw [show m + m + 3 = (m + m + 2) + 1 by ring, pow_succ, mul_comm]
  congr 2; ring


lemma norm_natCast_even_le (h : ℕ) (hh : Even h) : ‖(h : ℚ_[2])‖ ≤ 1 / 2 := by
  obtain ⟨m, rfl⟩ := hh
  have : ((m + m : ℕ) : ℚ_[2]) = 2 * m := by push_cast; ring
  rw [this, norm_mul, norm_two]
  have := norm_natCast_le_one m
  nlinarith [norm_nonneg (m : ℚ_[2])]

lemma main_identity (L η : ℚ_[2]) (hL : L = padicLog 9 / 8) (hη : ‖η‖ ≤ 1 / 2)
    (hroot : pow3 (η + 3) * L = -1) (h u : ℕ) (hh : Even h) (h2 : 2 ≤ h) (hu0 : 0 < u)
    (hu8 : u % 8 = 1) :
    (((3 ^ (h + 3) * Aseq h u + 1 : ℕ)) : ℚ_[2]) =
      3 * L * padicExp ((η + 2) * (padicLog 9 / 2)) *
        (padicExp (((h : ℚ_[2]) - xStar L η h u) * (padicLog 9 / 2)) - 1) ∧
    ‖(h : ℚ_[2]) - xStar L η h u‖ ≤ 1 / 2 ∧ ‖xStar L η h u - etaOf L η u‖ = (1 / 2) ^ h := by
  have hL5 : ‖L - 5‖ ≤ 1 / 8 := hL ▸ norm_L_sub_five
  have hL1 : ‖L‖ = 1 := norm_L L hL5
  have hL0 : L ≠ 0 := by intro h0; rw [h0] at hL1; simp at hL1
  have hlam : 4 * L = padicLog 9 / 2 := by rw [hL]; ring
  have hlam0 : (4 * L) ≠ 0 := by rw [hlam]; exact lam_ne_zero
  have hnl : ‖4 * L‖ = 1 / 4 := by rw [hlam, norm_lam]
  -- the arguments
  set z := zArg L h u with hzdef
  have hz : ‖z‖ = (1 / 2) ^ (h + 3) := norm_zArg L hL1 h u hu8
  have hz32 : ‖z‖ ≤ 1 / 32 := by
    rw [hz]
    calc (1 / 2 : ℝ) ^ (h + 3) ≤ (1 / 2) ^ 5 :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
      _ = 1 / 32 := by norm_num
  have hz0 : z ≠ 0 := by
    intro h0; rw [h0, norm_zero] at hz
    have : (0 : ℝ) < (1 / 2) ^ (h + 3) := by positivity
    linarith
  have hEn : ‖expRatio z - 1‖ = 2 * ‖z‖ := norm_expRatio_sub_one z (by linarith) hz0
  have hE8 : ‖expRatio z - 1‖ ≤ 1 / 8 := by rw [hEn]; linarith
  have hlogE : ‖padicLog (expRatio z)‖ = 2 * ‖z‖ := by
    rw [norm_padicLog _ hE8, hEn]
  have hu1 : ‖(u : ℚ_[2]) - 1‖ ≤ 1 / 8 := norm_nat_sub_one_le u hu8
  have hlogu : ‖padicLog u‖ ≤ 1 / 8 := norm_padicLog_le _ hu1
  have hlogE8 : ‖padicLog (expRatio z)‖ ≤ 1 / 8 := by rw [hlogE]; linarith
  have hdiv_u : ‖padicLog u / (4 * L)‖ ≤ 1 / 2 := by
    rw [norm_div, hnl]; linarith
  have hdiv_E : ‖padicLog (expRatio z) / (4 * L)‖ = (1 / 2) ^ h := by
    rw [norm_div, hnl, hlogE, hz, pow_add]; norm_num; ring
  have hxe : xStar L η h u - etaOf L η u = -(padicLog (expRatio z) / (4 * L)) := by
    unfold xStar; ring
  have hh2 : ‖(h : ℚ_[2]) - η‖ ≤ 1 / 2 :=
    (norm_sub_le_max' _ _).trans (max_le (norm_natCast_even_le h hh) hη)
  have hhE : (1 / 2 : ℝ) ^ h ≤ 1 / 4 :=
    calc (1 / 2 : ℝ) ^ h ≤ (1 / 2) ^ 2 := pow_le_pow_of_le_one (by norm_num) (by norm_num) h2
      _ = 1 / 4 := by norm_num
  have hxs : (h : ℚ_[2]) - xStar L η h u =
      ((h : ℚ_[2]) - η) + padicLog u / (4 * L) + padicLog (expRatio z) / (4 * L) := by
    unfold xStar etaOf; ring
  have hxs2 : ‖(h : ℚ_[2]) - xStar L η h u‖ ≤ 1 / 2 := by
    rw [hxs]
    refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le ?_ (by rw [hdiv_E]; linarith))
    exact (IsUltrametricDist.norm_add_le_max _ _).trans (max_le hh2 hdiv_u)
  refine ⟨?_, hxs2, ?_⟩
  swap
  · rw [hxe, norm_neg, hdiv_E]
  -- the identity
  have hA : (Aseq h u : ℚ_[2]) = u * L * expRatio z := Aseq_eq L hL hL0 h u hu0
  have h3 := three_pow_eq h hh
  have hlam_n : ‖(η + 2) * (padicLog 9 / 2)‖ ≤ 1 / 8 := norm_mul_lam_le _ (norm_two_add η hη)
  have hlam_h : ‖((h : ℚ_[2]) - η) * (padicLog 9 / 2)‖ ≤ 1 / 8 := norm_mul_lam_le _ hh2
  have hexp1 : padicExp (((h : ℚ_[2]) + 2) * (padicLog 9 / 2)) =
      padicExp (((h : ℚ_[2]) - η) * (padicLog 9 / 2)) * padicExp ((η + 2) * (padicLog 9 / 2)) := by
    rw [← padicExp_add _ _ hlam_h hlam_n]; congr 1; ring
  have hu_exp : (u : ℚ_[2]) = padicExp (padicLog u) := (padicExp_padicLog' _ hu1).symm
  have hE_exp : expRatio z = padicExp (padicLog (expRatio z)) :=
    (padicExp_padicLog' _ hE8).symm
  have hexp2 : padicExp (((h : ℚ_[2]) - xStar L η h u) * (padicLog 9 / 2)) =
      padicExp (((h : ℚ_[2]) - η) * (padicLog 9 / 2)) *
        ((u : ℚ_[2]) * expRatio z) := by
    have e : ((h : ℚ_[2]) - xStar L η h u) * (padicLog 9 / 2) =
        ((h : ℚ_[2]) - η) * (padicLog 9 / 2) + (padicLog u + padicLog (expRatio z)) := by
      rw [hxs, ← hlam]; field_simp; ring
    rw [e, padicExp_add _ _ hlam_h (norm_add_le_eighth _ _ hlogu hlogE8),
      padicExp_add _ _ hlogu hlogE8, ← hu_exp, ← hE_exp]
  have hroot' : 3 * padicExp ((η + 2) * (padicLog 9 / 2)) * L = -1 := by
    rw [pow3_odd η hη] at hroot; exact hroot
  push_cast
  rw [hA, h3, hexp1, hexp2]
  linear_combination hroot'


lemma v2_zero : v2 0 = ⊤ := by simp [v2]

lemma v2_of_ne (x : ℚ_[2]) (hx : x ≠ 0) : v2 x = ((Padic.valuation x : ℤ) : WithTop ℤ) := by
  simp [v2, hx]

lemma half_pow_eq_zpow (n : ℕ) : ((1 : ℝ) / 2) ^ n = (2 : ℝ) ^ (-(n : ℤ)) := by
  rw [zpow_neg, zpow_natCast, one_div, inv_pow]

lemma norm_eq_two_zpow (x : ℚ_[2]) (hx : x ≠ 0) : ‖x‖ = (2 : ℝ) ^ (-(Padic.valuation x)) := by
  have := Padic.norm_eq_zpow_neg_valuation hx
  simpa using this

lemma v2_of_norm (x : ℚ_[2]) (n : ℕ) (hx : ‖x‖ = (1 / 2) ^ n) : v2 x = (n : WithTop ℤ) := by
  have hx0 : x ≠ 0 := by
    intro h0; rw [h0, norm_zero] at hx
    have : (0 : ℝ) < (1 / 2) ^ n := by positivity
    linarith
  rw [v2_of_ne x hx0]
  rw [norm_eq_two_zpow x hx0, half_pow_eq_zpow] at hx
  have := zpow_right_injective₀ (by norm_num : (0 : ℝ) < 2) (by norm_num : (2 : ℝ) ≠ 1) hx
  have h2 : Padic.valuation x = (n : ℤ) := by omega
  rw [h2]; rfl

lemma norm_of_v2 (x : ℚ_[2]) (n : ℕ) (hx : v2 x = (n : WithTop ℤ)) : ‖x‖ = (1 / 2) ^ n := by
  have hx0 : x ≠ 0 := by
    intro h0; rw [h0, v2_zero] at hx
    exact WithTop.top_ne_coe hx
  rw [v2_of_ne x hx0] at hx
  have h2 : Padic.valuation x = (n : ℤ) := by exact_mod_cast hx
  rw [norm_eq_two_zpow x hx0, h2, half_pow_eq_zpow]

lemma norm_lt_of_v2_lt (x y : ℚ_[2]) (n : ℕ) (hx : v2 x = (n : WithTop ℤ)) (hxy : v2 x < v2 y) :
    ‖y‖ < ‖x‖ := by
  rw [norm_of_v2 x n hx]
  by_cases hy0 : y = 0
  · rw [hy0, norm_zero]; positivity
  have hv : v2 y = ((Padic.valuation y : ℤ) : WithTop ℤ) := v2_of_ne y hy0
  rw [hx, hv] at hxy
  have h1 : (n : ℤ) < Padic.valuation y := by exact_mod_cast hxy
  rw [norm_eq_two_zpow y hy0, half_pow_eq_zpow]
  exact zpow_lt_zpow_right₀ (by norm_num) (by omega)

lemma unit_sub_le_half (a b : ℚ_[2]) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) : ‖a - b‖ ≤ 1 / 2 := by
  obtain ⟨a', rfl⟩ : ∃ a' : ℤ_[2], (a' : ℚ_[2]) = a := ⟨⟨a, ha.le⟩, rfl⟩
  obtain ⟨b', rfl⟩ : ∃ b' : ℤ_[2], (b' : ℚ_[2]) = b := ⟨⟨b, hb.le⟩, rfl⟩
  have key : ∀ x : ℤ_[2], ‖x‖ = 1 → ‖x - 1‖ < 1 := by
    intro x hx
    obtain ⟨n, hn, hnx⟩ := PadicInt.exists_mem_range x
    rw [IsLocalRing.mem_maximalIdeal, PadicInt.mem_nonunits] at hnx
    interval_cases n
    · simp at hnx; rw [hx] at hnx; exact absurd hnx (lt_irrefl _)
    · simpa using hnx
  have h1 := key a' (by rwa [PadicInt.norm_def])
  have h2 := key b' (by rwa [PadicInt.norm_def])
  have h3 : ‖a' - b'‖ < 1 := by
    have : a' - b' = (a' - 1) - (b' - 1) := by ring
    rw [this, PadicInt.norm_def] at *
    push_cast
    refine lt_of_le_of_lt (norm_sub_le_max' _ _) (max_lt ?_ ?_)
    · simpa [PadicInt.norm_def] using h1
    · simpa [PadicInt.norm_def] using h2
  rw [PadicInt.norm_lt_one_iff_dvd] at h3
  obtain ⟨y, hy⟩ := h3
  have : ‖(a' : ℚ_[2]) - b'‖ = ‖((2 : ℤ_[2]) : ℚ_[2]) * y‖ := by
    rw [← PadicInt.coe_sub, hy]; push_cast; rfl
  rw [this, norm_mul]
  have h4 : ‖(y : ℚ_[2])‖ ≤ 1 := y.norm_le_one
  have : ‖((2 : ℤ_[2]) : ℚ_[2])‖ = 1 / 2 := by
    exact norm_two
  rw [this]
  nlinarith [norm_nonneg (y : ℚ_[2])]


lemma oStep_succ (y c : ℕ) (hy : y + 1 = 2 * c) : Odd y ∧ oStep y + 1 = 3 * c := by
  refine ⟨⟨c - 1, by omega⟩, ?_⟩
  unfold oStep; omega

lemma oStep_iterate (t w x : ℕ) (hx : x + 1 = 2 ^ t * w) (j : ℕ) (hj : j ≤ t) :
    oStep^[j] x + 1 = 3 ^ j * 2 ^ (t - j) * w := by
  induction j with
  | zero => simpa using hx
  | succ j ih =>
    have ih := ih (by omega)
    have h2 : oStep^[j] x + 1 = 2 * (3 ^ j * 2 ^ (t - (j + 1)) * w) := by
      rw [ih]
      have : t - j = (t - (j + 1)) + 1 := by omega
      rw [this, pow_succ]; ring
    rw [Function.iterate_succ_apply']
    have := (oStep_succ _ _ h2).2
    rw [this, pow_succ]; ring

lemma oStep_run (t w x : ℕ) (hx : x + 1 = 2 ^ t * w) :
    (∀ j < t, Odd (oStep^[j] x)) ∧ oStep^[t] x = 3 ^ t * w - 1 := by
  refine ⟨fun j hj => ?_, ?_⟩
  · have h1 := oStep_iterate t w x hx j hj.le
    have h2 : oStep^[j] x + 1 = 2 * (3 ^ j * 2 ^ (t - j - 1) * w) := by
      rw [h1]
      have : t - j = (t - j - 1) + 1 := by omega
      conv_lhs => rw [this, pow_succ]
      ring
    exact (oStep_succ _ _ h2).1
  · have h1 := oStep_iterate t w x hx t le_rfl
    rw [Nat.sub_self, pow_zero, mul_one] at h1
    omega


lemma norm_natCast_eq (N : ℕ) (hN : N ≠ 0) :
    ‖(N : ℚ_[2])‖ = (1 / 2) ^ padicValNat 2 N := by
  have h0 : (N : ℚ_[2]) ≠ 0 := by exact_mod_cast hN
  rw [norm_eq_two_zpow _ h0, Padic.valuation_natCast, half_pow_eq_zpow]

lemma vals_of_norm (N : ℕ) (hN : N ≠ 0) (P : ℚ_[2]) (hP : ‖P‖ ≤ 1 / 2)
    (h : ‖(N : ℚ_[2])‖ = ‖P‖ / 4) :
    2 ≤ padicValNat 2 N ∧ v2 P = ((padicValNat 2 N - 2 : ℕ) : WithTop ℤ) := by
  rw [norm_natCast_eq N hN] at h
  have hv : 2 ≤ padicValNat 2 N := by
    by_contra hlt
    have h1 : padicValNat 2 N ≤ 1 := by omega
    have h2 : (1 / 2 : ℝ) ^ 1 ≤ (1 / 2) ^ padicValNat 2 N :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) h1
    have h3 : ‖P‖ / 4 ≤ 1 / 8 := by linarith
    have h4 : (1 / 2 : ℝ) ^ 1 ≤ 1 / 8 := by linarith
    norm_num at h4
  refine ⟨hv, v2_of_norm P _ ?_⟩
  obtain ⟨m, hm⟩ : ∃ m, padicValNat 2 N = m + 2 := ⟨padicValNat 2 N - 2, by omega⟩
  rw [hm] at h ⊢
  simp only [Nat.add_sub_cancel]
  rw [pow_add] at h
  nlinarith

lemma main_vals (L η : ℚ_[2]) (hL : L = padicLog 9 / 8) (hη : ‖η‖ ≤ 1 / 2)
    (hroot : pow3 (η + 3) * L = -1) (h u : ℕ) (hh : Even h) (h2 : 2 ≤ h) (hu0 : 0 < u)
    (hu8 : u % 8 = 1) :
    2 ≤ padicValNat 2 (3 ^ (h + 3) * Aseq h u + 1) ∧
    v2 ((h : ℚ_[2]) - xStar L η h u) =
      ((padicValNat 2 (3 ^ (h + 3) * Aseq h u + 1) - 2 : ℕ) : WithTop ℤ) ∧
    v2 (xStar L η h u - etaOf L η u) = (h : WithTop ℤ) ∧
    ‖xStar L η h u - etaOf L η u‖ = (1 / 2) ^ h ∧ ‖(h : ℚ_[2]) - xStar L η h u‖ ≤ 1 / 2 := by
  obtain ⟨hid, hP, hdel⟩ := main_identity L η hL hη hroot h u hh h2 hu0 hu8
  have hL5 : ‖L - 5‖ ≤ 1 / 8 := hL ▸ norm_L_sub_five
  have hL1 : ‖L‖ = 1 := norm_L L hL5
  have hN : 3 ^ (h + 3) * Aseq h u + 1 ≠ 0 := by omega
  have hlam8 := norm_mul_lam_le _ hP
  have hnorm : ‖(((3 ^ (h + 3) * Aseq h u + 1 : ℕ)) : ℚ_[2])‖ = ‖(h : ℚ_[2]) - xStar L η h u‖ / 4 := by
    rw [hid, norm_mul, norm_mul, norm_mul, norm_three, hL1,
      norm_padicExp _ (norm_mul_lam_le _ (norm_two_add η hη)), one_mul, one_mul, one_mul]
    rw [norm_padicExp_sub_one _ hlam8, norm_mul, norm_lam]
    ring
  obtain ⟨hv, hv2⟩ := vals_of_norm _ hN _ hP hnorm
  exact ⟨hv, hv2, v2_of_norm _ _ hdel, hdel, hP⟩


lemma v2_eq_of_norm_eq (x y : ℚ_[2]) (hxy : ‖x‖ = ‖y‖) : v2 x = v2 y := by
  by_cases hx : x = 0
  · have : y = 0 := by rw [hx, norm_zero] at hxy; exact norm_eq_zero.1 hxy.symm
    rw [hx, this]
  · have hy : y ≠ 0 := by
      intro hy; rw [hy, norm_zero] at hxy; exact hx (norm_eq_zero.1 hxy)
    rw [v2_of_ne x hx, v2_of_ne y hy]
    rw [norm_eq_two_zpow x hx, norm_eq_two_zpow y hy] at hxy
    have := zpow_right_injective₀ (by norm_num : (0 : ℝ) < 2) (by norm_num : (2 : ℝ) ≠ 1) hxy
    rw [show Padic.valuation x = Padic.valuation y by omega]

lemma case_analysis (P β δ : ℚ_[2]) (h s : ℕ) (hPe : P = β - δ) (hδ : ‖δ‖ = (1 / 2) ^ h)
    (hP : v2 P = (s : WithTop ℤ)) :
    (v2 β < (h : WithTop ℤ) → (s : WithTop ℤ) = v2 β) ∧
    ((h : WithTop ℤ) < v2 β → s = h) ∧ (v2 β = (h : WithTop ℤ) → h + 1 ≤ s) := by
  have hvδ : v2 δ = (h : WithTop ℤ) := v2_of_norm δ h hδ
  refine ⟨fun hlt => ?_, fun hgt => ?_, fun heq => ?_⟩
  · have hβ : v2 β ≠ ⊤ := ne_top_of_lt hlt
    have hnorm : ‖δ‖ < ‖β‖ := by
      by_cases hb0 : β = 0
      · exact absurd (by rw [hb0, v2_zero]) hβ
      have hv : v2 β = ((Padic.valuation β : ℤ) : WithTop ℤ) := v2_of_ne β hb0
      rw [hv] at hlt
      have h1 : Padic.valuation β < (h : ℤ) := by exact_mod_cast hlt
      rw [hδ, norm_eq_two_zpow β hb0, half_pow_eq_zpow]
      exact zpow_lt_zpow_right₀ (by norm_num) (by omega)
    have h2 : ‖P‖ = ‖β‖ := by
      rw [hPe, sub_eq_add_neg, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm
        (by rw [norm_neg]; exact hnorm.ne'), norm_neg]
      exact max_eq_left hnorm.le
    rw [← hP]; exact v2_eq_of_norm_eq _ _ h2
  · have hnorm : ‖β‖ < ‖δ‖ := norm_lt_of_v2_lt δ β h hvδ (by rw [hvδ]; exact hgt)
    have h2 : ‖P‖ = ‖δ‖ := by
      rw [hPe, sub_eq_add_neg, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm
        (by rw [norm_neg]; exact hnorm.ne), norm_neg]
      exact max_eq_right hnorm.le
    have := v2_of_norm P h (by rw [h2, hδ])
    rw [hP] at this
    exact_mod_cast this
  · have hβn : ‖β‖ = (1 / 2) ^ h := norm_of_v2 β h heq
    have h2p : (2 : ℚ_[2]) ^ h ≠ 0 := pow_ne_zero _ (by norm_num)
    have hn2 : ‖(2 : ℚ_[2]) ^ h‖ = (1 / 2) ^ h := norm_two_pow h
    have hpos : (0 : ℝ) < (1 / 2) ^ h := by positivity
    have ha : ‖β / 2 ^ h‖ = 1 := by rw [norm_div, hn2, hβn]; field_simp
    have hb : ‖δ / 2 ^ h‖ = 1 := by rw [norm_div, hn2, hδ]; field_simp
    have h3 := unit_sub_le_half _ _ ha hb
    have e : P = 2 ^ h * (β / 2 ^ h - δ / 2 ^ h) := by rw [hPe]; field_simp
    have h4 : ‖P‖ ≤ (1 / 2) ^ (h + 1) := by
      rw [e, norm_mul, hn2, pow_succ]
      nlinarith
    rw [norm_of_v2 P s hP] at h4
    exact (pow_le_pow_iff_right_of_lt_one₀ (by norm_num) (by norm_num)).1 h4


lemma split_two_pow (N : ℕ) (hN0 : N ≠ 0) (h4 : 4 ∣ N) :
    2 ^ (padicValNat 2 N - 2 + 2) * (N / 2 ^ (padicValNat 2 N - 2 + 2)) = N ∧
    Odd (N / 2 ^ (padicValNat 2 N - 2 + 2)) := by
  have hv : 2 ≤ padicValNat 2 N := (padicValNat_dvd_iff_le hN0).1 (by simpa using h4)
  have e : padicValNat 2 N - 2 + 2 = padicValNat 2 N := by omega
  rw [e]
  have hd : 2 ^ padicValNat 2 N ∣ N := pow_padicValNat_dvd
  refine ⟨Nat.mul_div_cancel' hd, ?_⟩
  by_contra hodd
  rw [Nat.not_odd_iff_even] at hodd
  obtain ⟨c, hc⟩ := hodd
  have hmul := Nat.mul_div_cancel' hd
  rw [hc] at hmul
  have : 2 ^ (padicValNat 2 N + 1) ∣ N := ⟨c, by rw [pow_succ]; linarith⟩
  exact pow_succ_padicValNat_not_dvd hN0 this

lemma run_from_N (N x : ℕ) (hN0 : N ≠ 0) (h4 : 4 ∣ N) (hx : x + 1 = N / 4) :
    (∀ j < padicValNat 2 N - 2, Odd (oStep^[j] x)) ∧
    oStep^[padicValNat 2 N - 2] x =
      3 ^ (padicValNat 2 N - 2) * (N / 2 ^ (padicValNat 2 N - 2 + 2)) - 1 := by
  obtain ⟨hsplit, -⟩ := split_two_pow N hN0 h4
  set t := padicValNat 2 N - 2 with ht
  set wn := N / 2 ^ (t + 2) with hwn
  refine oStep_run t wn x ?_
  rw [hx]
  have h5 : N = 4 * (2 ^ t * wn) := by rw [← hsplit, pow_add]; ring
  omega

lemma dvd_Z (h A : ℕ) (h4 : 4 ∣ 3 ^ (h + 3) * A + 1) :
    1 ≤ 3 ^ (h + 2) * A ∧ 4 ∣ 3 ^ (h + 2) * A - 1 ∧
    uStep (3 ^ (h + 2) * A - 1) + 1 = (3 ^ (h + 3) * A + 1) / 4 := by
  have e : 3 ^ (h + 3) * A = 3 * (3 ^ (h + 2) * A) := by ring
  rw [e] at h4 ⊢
  generalize 3 ^ (h + 2) * A = c at *
  unfold uStep
  omega

lemma succ_general (s w B : ℕ) (hw : Odd w) (hB0 : 0 < B) (hBe : Even B)
    (hB : B = 3 ^ s * w - 1) :
    4 ∣ 3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1 ∧
    2 ^ (padicValNat 2 (3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) - 2 + 2) *
      ((3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) /
        2 ^ (padicValNat 2 (3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) - 2 + 2)) =
      3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1 ∧
    Odd ((3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) /
        2 ^ (padicValNat 2 (3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) - 2 + 2)) ∧
    (∀ j < padicValNat 2 (3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) - 2,
      Odd (oStep^[j] (if 4 ∣ B then uStep B else pStep B))) ∧
    oStep^[padicValNat 2 (3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) - 2]
        (if 4 ∣ B then uStep B else pStep B) =
      3 ^ (padicValNat 2 (3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) - 2) *
        ((3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) /
          2 ^ (padicValNat 2 (3 ^ (s + (if 4 ∣ B then 1 else 0)) * w + 1) - 2 + 2)) - 1 := by
  have hm : 1 ≤ 3 ^ s * w := Nat.one_le_iff_ne_zero.2 (mul_ne_zero (by positivity) hw.pos.ne')
  have hmB : 3 ^ s * w = B + 1 := by omega
  by_cases h4B : 4 ∣ B
  · simp only [h4B, ↓reduceIte]
    have e3 : 3 ^ (s + 1) * w = 3 * (3 ^ s * w) := by ring
    have e : 3 ^ (s + 1) * w + 1 = 3 * B + 4 := by omega
    rw [e]
    have hd : 4 ∣ 3 * B + 4 := by omega
    have hx : uStep B + 1 = (3 * B + 4) / 4 := by unfold uStep; omega
    refine ⟨hd, (split_two_pow _ (by omega) hd).1, (split_two_pow _ (by omega) hd).2, ?_⟩
    exact run_from_N _ _ (by omega) hd hx
  · simp only [h4B, ↓reduceIte]
    have e : 3 ^ (s + 0) * w + 1 = B + 2 := by rw [add_zero]; omega
    rw [e]
    have hB2 : B % 4 = 2 := by obtain ⟨c, hc⟩ := hBe; omega
    have hd : 4 ∣ B + 2 := by omega
    have hx : pStep B + 1 = (B + 2) / 4 := by unfold pStep; omega
    refine ⟨hd, (split_two_pow _ (by omega) hd).1, (split_two_pow _ (by omega) hd).2, ?_⟩
    exact run_from_N _ _ (by omega) hd hx


lemma center_and_successor (L η : ℚ_[2]) (hL : L = padicLog 9 / 8) (hη : ‖η‖ ≤ 1 / 2)
    (hroot : pow3 (η + 3) * L = -1) (h u : ℕ) (hadm : Admissible h u) :
    CenterAndSuccessor L η h u := by
  obtain ⟨hh, h2, hu0, hu8⟩ := hadm
  obtain ⟨hv, hP, hδ, hδn, hPn⟩ := main_vals L η hL hη hroot h u hh h2 hu0 hu8
  have hca := case_analysis ((h : ℚ_[2]) - xStar L η h u) ((h : ℚ_[2]) - etaOf L η u)
    (xStar L η h u - etaOf L η u) h (padicValNat 2 (3 ^ (h + 3) * Aseq h u + 1) - 2)
    (by ring) hδn hP
  have hspec := Aseq_spec h u
  have hN4 : 4 ∣ 3 ^ (h + 3) * Aseq h u + 1 := by
    have := (padicValNat_dvd_iff_le (p := 2) (a := 3 ^ (h + 3) * Aseq h u + 1) (n := 2)
      (by omega)).2 hv
    simpa using this
  obtain ⟨hZ1, hZ4, hZu⟩ := dvd_Z h (Aseq h u) hN4
  obtain ⟨hsplit, hodd⟩ := split_two_pow _ (by omega) hN4
  obtain ⟨hrun1, hrun2⟩ := run_from_N _ (uStep (3 ^ (h + 2) * Aseq h u - 1)) (by omega) hN4 hZu
  refine ⟨by omega, hP.symm, hδ, hca.1, hca.2.1, hca.2.2, hsplit, hodd, hZ4, hrun1, hrun2⟩

lemma attains_tie (L η : ℚ_[2]) (hL : L = padicLog 9 / 8) (hη : ‖η‖ ≤ 1 / 2)
    (hroot : pow3 (η + 3) * L = -1) : AttainsTie L η := by
  have hadm : Admissible 2 57 := ⟨⟨1, rfl⟩, le_rfl, by norm_num, by norm_num⟩
  obtain ⟨hh, h2, hu0, hu8⟩ := hadm
  obtain ⟨hv, hP, hδ, hδn, hPn⟩ := main_vals L η hL hη hroot 2 57 hh h2 hu0 hu8
  have hs5 : padicValNat 2 (3 ^ (2 + 3) * Aseq 2 57 + 1) = 5 := by
    have hN0 : 3 ^ (2 + 3) * Aseq 2 57 + 1 ≠ 0 := by omega
    have h1 : 2 ^ 5 ∣ 3 ^ (2 + 3) * Aseq 2 57 + 1 := by decide +kernel
    have h2 : ¬ 2 ^ 6 ∣ 3 ^ (2 + 3) * Aseq 2 57 + 1 := by decide +kernel
    have h3 := (padicValNat_dvd_iff_le (p := 2) hN0 (n := 5)).1 h1
    have h4 : ¬ 6 ≤ padicValNat 2 (3 ^ (2 + 3) * Aseq 2 57 + 1) :=
      fun h => h2 ((padicValNat_dvd_iff_le (p := 2) hN0 (n := 6)).2 h)
    omega
  have hs3 : padicValNat 2 (3 ^ (2 + 3) * Aseq 2 57 + 1) - 2 = 3 := by omega
  have hca := case_analysis (((2 : ℕ) : ℚ_[2]) - xStar L η 2 57) (((2 : ℕ) : ℚ_[2]) - etaOf L η 57)
    (xStar L η 2 57 - etaOf L η 57) 2 3 (by ring) hδn (by rw [← hs3]; exact hP)
  refine ⟨2, 57, ⟨hh, h2, hu0, hu8⟩, ?_, by rw [hs3]⟩
  rcases lt_trichotomy (v2 (((2 : ℕ) : ℚ_[2]) - etaOf L η 57)) ((2 : ℕ) : WithTop ℤ) with hlt | heq | hgt
  · have := hca.1 hlt
    rw [← this] at hlt
    norm_cast at hlt
  · exact heq
  · have := hca.2.1 hgt
    omega

theorem claim : statement := by
  refine ⟨⟨padicLog 9 / 8, tendsto_Aseq⟩, fun L hLt => ?_, ?_⟩
  · have hL : L = padicLog 9 / 8 := tendsto_nhds_unique hLt tendsto_Aseq
    have hL5 : ‖L - 5‖ ≤ 1 / 8 := hL ▸ norm_L_sub_five
    refine ⟨?_, fun η hη => ⟨attains_tie L η hL hη.1 hη.2, fun h u hadm =>
      center_and_successor L η hL hη.1 hη.2 h u hadm⟩⟩
    obtain ⟨η, hη⟩ := root_exists L hL5
    exact ⟨η, hη, fun η' hη' => root_unique L hL5 η' η hη'.1 hη.1 hη'.2 hη.2⟩
  · intro s w B hw hB0 hBe hB
    exact succ_general s w B hw hB0 hBe hB

end Collatz.L9233
