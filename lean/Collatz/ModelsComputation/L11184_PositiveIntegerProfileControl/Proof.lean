/-
Collatz/ModelsComputation/L11184_PositiveIntegerProfileControl/Proof.lean
-- proof of claim L11184.

Wiki claim: wiki/theory/models_computation/L11184_positive_integer_profile_control
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Balances: write `B_k = 2^(a_k) m_k / 3^(b_k)` with `m_k` odd and
  divisible by 3; with `P = 2^(a_(k+1) - a_k)` the choice
  `N_k = 7 P - (m_k mod 6 P)` makes `(m_k + N_k)/P` an integer congruent
  to 1 mod 6, giving positive numerators coprime to 6 within the bound and
  `B_(k+1) - B_k = f*_k` (`numerator`, `numerator_identity`,
  `numerator_factors`, `numerator_spec`, `balance_step`).
* 2-adic limit: `-B_0 = S*`, and `v_2(B_k) = a_k -> infinity`, so the
  deposits telescope to `S*` in the 2-adic numbers with tail `-B_k` of
  valuation exactly `a_k` (`start_balance`, `balance_val`,
  `balance_tendsto`, `interval_limit`, `full_limit`, `neg_balance_val`).
* Profiles and summability: cancelling `q^(k choose 2)` gives both profile
  valuations and `|h*_k| <= 2^42 * 2^k`; since `q <= 1/4` and
  `k choose 2 >= k` for `k >= 3`, the real deposits are dominated by
  `2^42 (1/2)^k` (`profile_eq`, `val2_scaled`, `val3_scaled`,
  `profile_bound`, `choose_two_ge`, `deposits_summable`).
-/
import Collatz.ModelsComputation.L11184_PositiveIntegerProfileControl.Statement
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Collatz.L11184

open Collatz.L11184 Filter
open scoped Topology

private def step2 (ε : ℕ → Bool) (k : ℕ) : ℕ := 10 * k + 38 + (ε (k + 1)).toNat
private def step3 (ε : ℕ → Bool) (k : ℕ) : ℕ := 8 * k + 30 + (ε (k + 1)).toNat

private theorem tapeSum_succ (ε : ℕ → Bool) (k : ℕ) :
    tapeSum ε (k + 1) = tapeSum ε k + (ε (k + 1)).toNat :=
  Finset.sum_range_succ _ _

private theorem choose_step (k : ℕ) : (k + 1).choose 2 = k + k.choose 2 := by
  simpa only [Nat.choose_one_right] using Nat.choose_succ_succ k 1

private theorem expo2_succ (ε : ℕ → Bool) (k : ℕ) :
    expo2 ε (k + 1) = expo2 ε k + step2 ε k := by
  simp only [expo2, step2, tapeSum_succ, choose_step]
  omega

private theorem expo3_succ (ε : ℕ → Bool) (k : ℕ) :
    expo3 ε (k + 1) = expo3 ε k + step3 ε k := by
  simp only [expo3, step3, tapeSum_succ, choose_step]
  omega

-- For a block of width P, lift m/P to an integer congruent to 1 modulo 6.
private def liftQuotient (m P : ℕ) : ℕ := 6 * (m / (6 * P)) + 7
private def digit (m P : ℕ) : ℕ := 7 * P - m % (6 * P)

private theorem digit_add (m P : ℕ) (hP : 0 < P) :
    m + digit m P = P * liftQuotient m P := by
  have hr := Nat.mod_lt m (show 0 < 6 * P by omega)
  have hdecomp := Nat.mod_add_div m (6 * P)
  unfold digit liftQuotient
  rw [show P * (6 * (m / (6 * P)) + 7) = (6 * P) * (m / (6 * P)) + 7 * P by ring]
  omega

-- The rational balance at k has the form 2^a * m / 3^b. The actual
-- 2-adic tail is its negative.
private def state (ε : ℕ → Bool) : ℕ → ℕ
  | 0 => if ε 0 = false then 25 * 3 ^ 22 else 53 * 3 ^ 23
  | k + 1 => 3 ^ step3 ε k * liftQuotient (state ε k) (2 ^ step2 ε k)

private def numerator (ε : ℕ → Bool) (k : ℕ) : ℕ :=
  digit (state ε k) (2 ^ step2 ε k)

private theorem state_factors (ε : ℕ → Bool) (k : ℕ) :
    ¬ 2 ∣ state ε k ∧ 3 ∣ state ε k := by
  cases k with
  | zero => cases h : ε 0 <;> norm_num [state, h]
  | succ k =>
    rw [state]
    constructor
    · intro hd
      rcases Nat.prime_two.dvd_mul.mp hd with hp | hq
      · exact (by decide : ¬ 2 ∣ 3) (Nat.prime_two.dvd_of_dvd_pow hp)
      · unfold liftQuotient at hq
        omega
    · exact dvd_mul_of_dvd_left (dvd_pow_self 3 (by unfold step3; omega)) _

private theorem numerator_identity (ε : ℕ → Bool) (k : ℕ) :
    state ε k + numerator ε k =
      2 ^ step2 ε k * liftQuotient (state ε k) (2 ^ step2 ε k) :=
  digit_add _ _ (by positivity)

private theorem numerator_factors (ε : ℕ → Bool) (k : ℕ) :
    ¬ 2 ∣ numerator ε k ∧ ¬ 3 ∣ numerator ε k := by
  obtain ⟨hm2, hm3⟩ := state_factors ε k
  have heq := numerator_identity ε k
  have h2 : 2 ∣ state ε k + numerator ε k := by
    rw [heq]
    exact dvd_mul_of_dvd_left (dvd_pow_self 2 (by unfold step2; omega)) _
  have h3 : ¬ 3 ∣ state ε k + numerator ε k := by
    rw [heq, Nat.prime_three.dvd_mul]
    intro h
    rcases h with hp | hq
    · exact (by decide : ¬ 3 ∣ 2) (Nat.prime_three.dvd_of_dvd_pow hp)
    · unfold liftQuotient at hq
      omega
  omega

private theorem numerator_spec (ε : ℕ → Bool) (k : ℕ) :
    0 < numerator ε k ∧ Nat.Coprime (numerator ε k) 6 ∧
      numerator ε k < 2 ^ (10 * k + 42) := by
  obtain ⟨h2, h3⟩ := numerator_factors ε k
  refine ⟨by omega, ?_, ?_⟩
  · exact ((Nat.prime_two.coprime_iff_not_dvd.mpr h2).symm).mul_right
      ((Nat.prime_three.coprime_iff_not_dvd.mpr h3).symm)
  · have hstep : step2 ε k ≤ 10 * k + 39 := by
      cases h : ε (k + 1) <;> simp [step2, h]
    calc
      numerator ε k ≤ 7 * 2 ^ step2 ε k := Nat.sub_le _ _
      _ ≤ 7 * 2 ^ (10 * k + 39) :=
        Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hstep)
      _ < 2 ^ (10 * k + 39) * 2 ^ 3 := by
        have hp : 0 < 2 ^ (10 * k + 39) := by positivity
        norm_num
        omega
      _ = 2 ^ (10 * k + 42) := by rw [← pow_add]

private def balance (ε : ℕ → Bool) (k : ℕ) : ℚ := deposit ε k (state ε k)

private theorem start_balance (ε : ℕ → Bool) : -balance ε 0 = Sstar ε := by
  cases h : ε 0 <;> norm_num [balance, deposit, expo2, expo3, tapeSum, state, Sstar, Mstar, h]

private theorem balance_step (ε : ℕ → Bool) (k : ℕ) :
    balance ε (k + 1) = balance ε k + deposit ε k (numerator ε k) := by
  have h : (state ε k : ℚ) + (numerator ε k : ℚ) =
      (2 : ℚ) ^ step2 ε k * (liftQuotient (state ε k) (2 ^ step2 ε k) : ℚ) := by
    exact_mod_cast numerator_identity ε k
  calc
    balance ε (k + 1) =
        (2 : ℚ) ^ expo2 ε k *
          (2 ^ step2 ε k * (liftQuotient (state ε k) (2 ^ step2 ε k) : ℚ)) /
          3 ^ expo3 ε k := by
      simp only [balance, deposit, expo2_succ, expo3_succ, state, Nat.cast_mul, Nat.cast_pow,
        Nat.cast_ofNat, pow_add]
      field_simp
    _ = balance ε k + deposit ε k (numerator ε k) := by
      rw [← h]
      unfold balance deposit
      ring

private theorem val_unit {p n : ℕ} (hn : ¬ p ∣ n) : padicValRat p (n : ℚ) = 0 := by
  simp only [padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd hn, Nat.cast_zero]

private theorem val_scaled (p a b n : ℕ) [Fact p.Prime] (hn : ¬ p ∣ n) :
    padicValRat p ((2 : ℚ) ^ a * n / 3 ^ b) =
      (a : ℤ) * padicValRat p 2 - (b : ℤ) * padicValRat p 3 := by
  have hn0 : n ≠ 0 := fun h => hn (h ▸ dvd_zero _)
  have hnq : (n : ℚ) ≠ 0 := by exact_mod_cast hn0
  rw [padicValRat.div (mul_ne_zero (by positivity) hnq) (by positivity),
    padicValRat.mul (by positivity) hnq, padicValRat.pow, padicValRat.pow, val_unit hn, add_zero]

private theorem val2_scaled (a b n : ℕ) (hn : ¬ 2 ∣ n) :
    padicValRat 2 ((2 : ℚ) ^ a * n / 3 ^ b) = (a : ℤ) := by
  rw [val_scaled 2 a b n hn]
  have h2 : padicValRat 2 (2 : ℚ) = 1 := padicValRat.self (p := 2) (by decide)
  have h3 : padicValRat 2 (3 : ℚ) = 0 := val_unit (by decide : ¬ 2 ∣ (3 : ℕ))
  simp [h2, h3]

private theorem val3_scaled (a b n : ℕ) (hn : ¬ 3 ∣ n) :
    padicValRat 3 ((2 : ℚ) ^ a * n / 3 ^ b) = -(b : ℤ) := by
  rw [val_scaled 3 a b n hn]
  have h2 : padicValRat 3 (2 : ℚ) = 0 := val_unit (by decide : ¬ 3 ∣ (2 : ℕ))
  have h3 : padicValRat 3 (3 : ℚ) = 1 := padicValRat.self (p := 3) (by decide)
  simp [h2, h3]

private theorem balance_val (ε : ℕ → Bool) (k : ℕ) :
    padicValRat 2 (balance ε k) = (expo2 ε k : ℤ) :=
  val2_scaled _ _ _ (state_factors ε k).1

private theorem balance_ne_zero (ε : ℕ → Bool) (k : ℕ) : (balance ε k : ℚ_[2]) ≠ 0 := by
  have h := (state_factors ε k).1
  have hs : state ε k ≠ 0 := by rintro he; exact h (he ▸ dvd_zero _)
  have hb : balance ε k ≠ 0 := by
    unfold balance deposit
    positivity
  exact_mod_cast hb

private theorem balance_tendsto (ε : ℕ → Bool) :
    Tendsto (fun k => (balance ε k : ℚ_[2])) atTop (𝓝 0) := by
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  have hA : Tendsto (expo2 ε) atTop atTop := by
    apply tendsto_atTop_mono (f := fun k : ℕ => k) _ tendsto_id
    intro k
    unfold expo2
    omega
  have hg := tendsto_pow_atTop_nhds_zero_of_lt_one (r := (2 : ℝ)⁻¹) (by norm_num) (by norm_num)
  apply (hg.comp hA).congr
  intro k
  change ((2 : ℝ)⁻¹) ^ expo2 ε k = ‖(balance ε k : ℚ_[2])‖
  rw [Padic.norm_eq_zpow_neg_valuation (balance_ne_zero ε k), Padic.valuation_ratCast, balance_val]
  simp

private theorem padic_difference (ε : ℕ → Bool) (k : ℕ) :
    (deposit ε k (numerator ε k) : ℚ_[2]) =
      (balance ε (k + 1) : ℚ_[2]) - (balance ε k : ℚ_[2]) := by
  have h : deposit ε k (numerator ε k) = balance ε (k + 1) - balance ε k := by
    rw [balance_step, add_sub_cancel_left]
  exact_mod_cast h

private theorem interval_limit (ε : ℕ → Bool) (k : ℕ) :
    Tendsto (fun n => ∑ j ∈ Finset.Ico k n, (deposit ε j (numerator ε j) : ℚ_[2]))
      atTop (𝓝 (-(balance ε k : ℚ_[2]))) := by
  have h := (balance_tendsto ε).sub_const (balance ε k : ℚ_[2])
  rw [zero_sub] at h
  apply h.congr'
  filter_upwards [eventually_ge_atTop k] with n hn
  simp_rw [padic_difference]
  exact (Finset.sum_Ico_sub (fun j => (balance ε j : ℚ_[2])) hn).symm

private theorem full_limit (ε : ℕ → Bool) :
    Tendsto (fun n => ∑ j ∈ Finset.range n, (deposit ε j (numerator ε j) : ℚ_[2]))
      atTop (𝓝 (Sstar ε : ℚ_[2])) := by
  have h0 : -(balance ε 0 : ℚ_[2]) = (Sstar ε : ℚ_[2]) := by exact_mod_cast start_balance ε
  simpa only [Nat.Ico_zero_eq_range, h0] using interval_limit ε 0

private theorem neg_balance_val (ε : ℕ → Bool) (k : ℕ) :
    Padic.valuation (-(balance ε k : ℚ_[2])) = (expo2 ε k : ℤ) := by
  rw [← Rat.cast_neg, Padic.valuation_ratCast, padicValRat.neg, balance_val]

private theorem profile_eq (ε : ℕ → Bool) (k n : ℕ) :
    profile ε k n = 2 ^ (38 * k + tapeSum ε k) * n / 3 ^ (30 * k + tapeSum ε k + 15) := by
  unfold profile deposit expo2 expo3 qRatio
  simp only [pow_add, pow_mul, div_pow]
  field_simp

private theorem profile_bound (ε : ℕ → Bool) (k : ℕ) :
    |(profile ε k (numerator ε k) : ℝ)| ≤ (2 : ℝ) ^ 42 * 2 ^ k := by
  have hn : (numerator ε k : ℝ) ≤ 2 ^ (10 * k + 42) := by
    exact_mod_cast (numerator_spec ε k).2.2.le
  rw [profile_eq]
  push_cast
  rw [abs_of_nonneg (by positivity), div_le_iff₀ (by positivity)]
  calc
    (2 : ℝ) ^ (38 * k + tapeSum ε k) * (numerator ε k : ℝ) ≤
        2 ^ (38 * k + tapeSum ε k) * 2 ^ (10 * k + 42) :=
      mul_le_mul_of_nonneg_left hn (by positivity)
    _ = 2 ^ 42 * ((2 : ℝ) ^ 48) ^ k * 2 ^ tapeSum ε k := by
      rw [← pow_add, ← pow_mul, ← pow_add, ← pow_add]
      congr 1
      omega
    _ ≤ 2 ^ 42 * ((2 : ℝ) * 3 ^ 30) ^ k * 3 ^ tapeSum ε k := by
      gcongr <;> norm_num
    _ = 2 ^ 42 * (2 : ℝ) ^ k * 3 ^ (30 * k + tapeSum ε k) := by
      rw [mul_pow, pow_add, pow_mul]
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (pow_le_pow_right₀ (by norm_num) (by omega)) (by positivity)

private theorem choose_two_ge {k : ℕ} (hk : 3 ≤ k) : k ≤ k.choose 2 := by
  rw [Nat.choose_two_right, Nat.le_div_iff_mul_le (by decide)]
  exact Nat.mul_le_mul_left k (by omega)

private theorem deposits_summable (ε : ℕ → Bool) :
    Summable (fun k => (deposit ε k (numerator ε k) : ℝ)) := by
  have hq0 : (0 : ℝ) ≤ (qRatio : ℝ) := by norm_num [qRatio]
  have hq : (qRatio : ℝ) ≤ 1 / 4 := by norm_num [qRatio]
  have hg : Summable (fun k : ℕ => (2 : ℝ) ^ 42 * (1 / 2 : ℝ) ^ k) :=
    summable_geometric_two.mul_left _
  apply Summable.of_norm_bounded_eventually_nat hg
  filter_upwards [eventually_ge_atTop 3] with k hk
  have hd : deposit ε k (numerator ε k) = profile ε k (numerator ε k) * qRatio ^ k.choose 2 :=
    (div_mul_cancel₀ _ (pow_ne_zero _ (by norm_num [qRatio]))).symm
  have hdr : (deposit ε k (numerator ε k) : ℝ) =
      (profile ε k (numerator ε k) : ℝ) * (qRatio : ℝ) ^ k.choose 2 := by exact_mod_cast hd
  rw [Real.norm_eq_abs, hdr, abs_mul, abs_of_nonneg (pow_nonneg hq0 _)]
  calc
    |(profile ε k (numerator ε k) : ℝ)| * (qRatio : ℝ) ^ k.choose 2 ≤
        ((2 : ℝ) ^ 42 * 2 ^ k) * (1 / 4 : ℝ) ^ k := by
      apply mul_le_mul (profile_bound ε k) _ (pow_nonneg hq0 _) (by positivity)
      calc
        (qRatio : ℝ) ^ k.choose 2 ≤ (1 / 4 : ℝ) ^ k.choose 2 := pow_le_pow_left₀ hq0 hq _
        _ ≤ (1 / 4 : ℝ) ^ k := pow_le_pow_of_le_one (by norm_num) (by norm_num) (choose_two_ge hk)
    _ = (2 : ℝ) ^ 42 * (1 / 2 : ℝ) ^ k := by rw [mul_assoc, ← mul_pow]; norm_num

open Collatz.L11184 in
/-- Claim L11184. -/
theorem claim : statement := by
  intro ε
  refine ⟨numerator ε, numerator_spec ε, full_limit ε, ?_, deposits_summable ε, ?_, ?_, ?_⟩
  · intro k
    exact ⟨-(balance ε k : ℚ_[2]), interval_limit ε k, neg_ne_zero.mpr (balance_ne_zero ε k),
      neg_balance_val ε k⟩
  · intro k
    rw [profile_eq]
    obtain ⟨h2, h3⟩ := numerator_factors ε k
    exact ⟨val2_scaled _ _ _ h2, val3_scaled _ _ _ h3⟩
  · exact ⟨2 ^ 42, 2, by norm_num, by norm_num, profile_bound ε⟩
  · cases h : ε 0 <;> norm_num [Mstar, h]

end Collatz.L11184
