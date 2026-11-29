/-
Collatz/ModelsComputation/L11887_NewtonSourceDefectBudget/Proof.lean -- proof of
claim L11887.

Wiki claim: wiki/theory/models_computation/L11887_newton_source_defect_budget (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The recursion `W (k+1) = 1 + 8 (X - 1) W k` and its coefficient form
  (`W_succ`, `coeff_W_zero`, `coeff_W_succ`), the vanishing above degree
  `k` and the alternating signs of the coefficients (`coeff_W_eq_zero`,
  `coeff_W_sign`).
* Coefficient sums: `∑ w_i = W_k(1) = 1` and
  `∑ |w_i| = (-1)^k W_k(-1) = [16^(k+1) + (-1)^k] / 17`
  (`sum_coeff_W`, `sum_abs_coeff_W`), so the negative coefficient mass
  `Lz k` is the integer `L_k` (`thirtyfour_Lz`).
* The operator identity (NS) `8^(k+1) Δ^k f_j = g_j + ∑ w_i e_(j+i)`
  by induction on `k` with the shift index free (`ns_identity`), and its
  rewriting through the negative-coefficient indicator into (NSD)
  (`sum_coeff_mul_digit`).
* The budget, the integrality rounding `Δ^k f_j ≥ -floor(2^k/17)`,
  nonnegativity through order four, and the failure at order five from
  the explicit source 42432 with digits 001000 (`core`, `fifth_fails`).
-/
import Collatz.ModelsComputation.L11887_NewtonSourceDefectBudget.Statement
import Mathlib

namespace Collatz.L11887

open Polynomial

theorem W_succ (k : ℕ) : W (k + 1) = 1 + 8 * (X - 1) * W k := by
  unfold W
  rw [Finset.sum_range_succ' _ (k + 1), Finset.mul_sum]
  simp only [pow_succ', pow_zero, mul_assoc]
  rw [add_comm]

theorem coeff_W_zero (k : ℕ) : (W (k + 1)).coeff 0 = 1 - 8 * (W k).coeff 0 := by
  rw [W_succ]
  simp [coeff_add, mul_sub, coeff_one]
  ring

theorem coeff_W_succ (k m : ℕ) :
    (W (k + 1)).coeff (m + 1) = 8 * ((W k).coeff m - (W k).coeff (m + 1)) := by
  rw [W_succ]
  have h : (1 : ℤ[X]) + 8 * (X - 1) * W k = 1 + (C 8 * (X * W k) - C 8 * W k) := by
    simp only [map_ofNat]
    ring
  rw [h]
  simp [coeff_add, coeff_X_mul, coeff_one]
  ring

theorem W_zero : W 0 = 1 := by
  simp [W]

theorem coeff_W_eq_zero (k : ℕ) : ∀ i, k < i → (W k).coeff i = 0 := by
  induction k with
  | zero =>
    intro i hi
    rw [W_zero, coeff_one]
    simp [Nat.pos_iff_ne_zero.mp hi]
  | succ k ih =>
    intro i hi
    obtain ⟨m, rfl⟩ : ∃ m, i = m + 1 := ⟨i - 1, by omega⟩
    rw [coeff_W_succ, ih m (by omega), ih (m + 1) (by omega)]
    simp

theorem coeff_W_sign (k : ℕ) : ∀ i, i ≤ k → 0 < (-1 : ℤ) ^ (k + i) * (W k).coeff i := by
  induction k with
  | zero =>
    intro i hi
    obtain rfl : i = 0 := by omega
    simp [W_zero]
  | succ k ih =>
    intro i hi
    rcases i with _ | m
    · rw [coeff_W_zero]
      have h0 := ih 0 (by omega)
      have hp : (-1 : ℤ) ^ (k + 1 + 0) = -(-1) ^ (k + 0) := by ring
      rw [hp]
      have h1 : (-1 : ℤ) ^ (k + 0) * (-1) ^ (k + 0) = 1 := by
        rw [← pow_add, ← two_mul, pow_mul]; simp
      nlinarith
    · rw [coeff_W_succ]
      have hm := ih m (by omega)
      have hp1 : (-1 : ℤ) ^ (k + 1 + (m + 1)) = (-1) ^ (k + m) := by
        rw [show k + 1 + (m + 1) = (k + m) + 2 by ring, pow_add]; simp
      have hp2 : (-1 : ℤ) ^ (k + 1 + (m + 1)) = (-1) ^ (k + (m + 1)) * (-1) := by
        rw [show k + 1 + (m + 1) = (k + (m + 1)) + 1 by ring, pow_succ]
      rw [mul_sub, mul_sub]
      rcases Nat.lt_or_ge k (m + 1) with h | h
      · have : (W k).coeff (m + 1) = 0 := coeff_W_eq_zero k _ h
        rw [this]
        rw [hp1]
        linarith
      · have h2 := ih (m + 1) h
        have h3 : (-1 : ℤ) ^ (k + 1 + (m + 1)) * (W k).coeff (m + 1)
            = -((-1) ^ (k + (m + 1)) * (W k).coeff (m + 1)) := by
          rw [hp2]; ring
        rw [hp1] at *
        nlinarith

theorem natDegree_W_le (k : ℕ) : (W k).natDegree ≤ k := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro i hi
  exact coeff_W_eq_zero k i hi

theorem abs_coeff_W (k i : ℕ) (hi : i ≤ k) :
    |(W k).coeff i| = (-1) ^ (k + i) * (W k).coeff i := by
  have h := coeff_W_sign k i hi
  rcases neg_one_pow_eq_or ℤ (k + i) with h1 | h1
  · rw [h1] at h ⊢
    rw [abs_of_pos (by simpa using h)]
    simp
  · rw [h1] at h ⊢
    rw [abs_of_neg (by linarith)]
    simp

theorem sum_coeff_W (k : ℕ) : ∑ i ∈ Finset.range (k + 1), (W k).coeff i = 1 := by
  have h := eval_eq_sum_range' (p := W k) (n := k + 1) (by have := natDegree_W_le k; omega) 1
  simp only [one_pow, mul_one] at h
  rw [← h]
  unfold W
  rw [eval_finsetSum, Finset.sum_range_succ']
  simp

theorem sum_abs_coeff_W (k : ℕ) :
    17 * ∑ i ∈ Finset.range (k + 1), |(W k).coeff i| = 16 ^ (k + 1) + (-1) ^ k := by
  have h := eval_eq_sum_range' (p := W k) (n := k + 1) (by have := natDegree_W_le k; omega) (-1)
  have hs : ∑ i ∈ Finset.range (k + 1), |(W k).coeff i|
      = (-1) ^ k * (W k).eval (-1) := by
    rw [h, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [abs_coeff_W k i (by simpa [Nat.lt_succ_iff] using hi), pow_add]
    ring
  have hg : (W k).eval (-1) = ∑ j ∈ Finset.range (k + 1), (-16 : ℤ) ^ j := by
    unfold W
    rw [eval_finsetSum]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp
  have hgeo := geom_sum_mul (-16 : ℤ) (k + 1)
  rw [hs, hg]
  have h2 : (-1 : ℤ) ^ k * (-1) ^ k = 1 := by
    rw [← pow_add, ← two_mul, pow_mul]; simp
  have h3 : (16 : ℤ) ^ (k + 1) = (-1) ^ (k + 1) * (-16) ^ (k + 1) := by
    rw [← mul_pow]; norm_num
  have h4 : (-1 : ℤ) ^ (k + 1) = -(-1) ^ k := by ring
  rw [h3, h4]
  generalize (∑ j ∈ Finset.range (k + 1), (-16 : ℤ) ^ j) = G at *
  have h5 : G * (-16 - 1) = (-16) ^ (k + 1) - 1 := hgeo
  have h6 : (-16 : ℤ) ^ (k + 1) = 1 - 17 * G := by linarith
  rw [h6]
  ring

/-- The negative coefficient mass of `W_k`, an integer. -/
noncomputable def Lz (k : ℕ) : ℤ :=
  -∑ i ∈ Finset.range (k + 1), (W k).coeff i * negInd k i

theorem coeff_mul_negInd (k i : ℕ) (hi : i ≤ k) :
    2 * ((W k).coeff i * negInd k i) = (W k).coeff i - |(W k).coeff i| := by
  have h := coeff_W_sign k i hi
  unfold negInd
  split_ifs with hn
  · rw [abs_of_neg hn]; ring
  · rw [abs_of_nonneg (not_lt.mp hn)]; ring

theorem thirtyfour_Lz (k : ℕ) : 34 * Lz k = 16 ^ (k + 1) + (-1) ^ k - 17 := by
  have h1 := sum_coeff_W k
  have h2 := sum_abs_coeff_W k
  have h3 : 2 * ∑ i ∈ Finset.range (k + 1), (W k).coeff i * negInd k i
      = ∑ i ∈ Finset.range (k + 1), (W k).coeff i
        - ∑ i ∈ Finset.range (k + 1), |(W k).coeff i| := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i hi =>
      coeff_mul_negInd k i (by simpa [Nat.lt_succ_iff] using hi)
  unfold Lz
  rw [h1] at h3
  linarith

theorem coeff_digit (k i : ℕ) (hi : i ≤ k) (e : ℕ → ℤ) (he : e i = 0 ∨ e i = 1) :
    (W k).coeff i * e i
      = (W k).coeff i * negInd k i + (if e i ≠ negInd k i then |(W k).coeff i| else 0) := by
  have h := coeff_W_sign k i hi
  unfold negInd at *
  by_cases hn : (W k).coeff i < 0
  · simp only [hn, ↓reduceIte]
    rw [abs_of_neg hn]
    rcases he with h0 | h1
    · simp [h0]
    · simp [h1]
  · have hp : 0 < (W k).coeff i := by
      rcases lt_or_eq_of_le (not_lt.mp hn) with h' | h'
      · exact h'
      · rw [← h'] at h; simp at h
    simp only [hn, ↓reduceIte]
    rw [abs_of_pos hp]
    rcases he with h0 | h1
    · simp [h0]
    · simp [h1]

theorem sum_coeff_mul_digit (k : ℕ) (e : ℕ → ℤ) (he : ∀ i, i ≤ k → e i = 0 ∨ e i = 1) :
    ∑ i ∈ Finset.range (k + 1), (W k).coeff i * e i = -Lz k + D k e := by
  unfold Lz D
  rw [neg_neg, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i hi =>
    coeff_digit k i (by simpa [Nat.lt_succ_iff] using hi) e (he i (by simpa [Nat.lt_succ_iff] using hi))

theorem fwd_iter_succ (k : ℕ) (h : ℕ → ℤ) (j : ℕ) :
    fwd^[k + 1] h j = fwd^[k] h (j + 1) - fwd^[k] h j := by
  rw [Function.iterate_succ_apply']
  rfl

theorem ns_identity (n : ℕ) (g e : ℕ → ℤ) (hw : IsWindow n g e) (k : ℕ) :
    ∀ j, j + k + 1 ≤ n →
      8 ^ (k + 1) * fwd^[k] (fwd g) j
        = g j + ∑ i ∈ Finset.range (k + 1), (W k).coeff i * e (j + i) := by
  induction k with
  | zero =>
    intro j hj
    have h := (hw.2 j (by omega)).2
    simp [W_zero, fwd]
    linarith
  | succ k ih =>
    intro j hj
    have h1 := ih j (by omega)
    have h2 := ih (j + 1) (by omega)
    have hg := (hw.2 j (by omega)).2
    rw [fwd_iter_succ]
    have hs : ∑ i ∈ Finset.range (k + 2), (W (k + 1)).coeff i * e (j + i)
        = (1 - 8 * (W k).coeff 0) * e j
          + ∑ m ∈ Finset.range (k + 1),
              8 * ((W k).coeff m - (W k).coeff (m + 1)) * e (j + (m + 1)) := by
      rw [Finset.sum_range_succ']
      simp only [coeff_W_succ, coeff_W_zero, add_zero]
      ring
    have hw1 : ∑ i ∈ Finset.range (k + 1), (W k).coeff i * e (j + i)
        = (W k).coeff 0 * e j
          + ∑ m ∈ Finset.range (k + 1), (W k).coeff (m + 1) * e (j + (m + 1)) := by
      have := Finset.sum_range_succ' (fun i => (W k).coeff i * e (j + i)) (k + 1)
      rw [Finset.sum_range_succ, coeff_W_eq_zero k (k + 1) (by omega)] at this
      simp only [zero_mul, add_zero] at this
      rw [this, add_comm]
    have hw2 : ∑ i ∈ Finset.range (k + 1), (W k).coeff i * e (j + 1 + i)
        = ∑ m ∈ Finset.range (k + 1), (W k).coeff m * e (j + (m + 1)) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [show j + 1 + i = j + (i + 1) by ring]
    rw [hs]
    have hw3 : ∑ m ∈ Finset.range (k + 1),
          8 * ((W k).coeff m - (W k).coeff (m + 1)) * e (j + (m + 1))
        = 8 * ∑ m ∈ Finset.range (k + 1), (W k).coeff m * e (j + (m + 1))
          - 8 * ∑ m ∈ Finset.range (k + 1), (W k).coeff (m + 1) * e (j + (m + 1)) := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun m _ => by ring
    rw [hw3]
    rw [hw2] at h2
    have : (8 : ℤ) ^ (k + 1 + 1) = 8 * 8 ^ (k + 1) := by ring
    rw [this]
    nlinarith

theorem D_nonneg (k : ℕ) (e : ℕ → ℤ) : 0 ≤ D k e := by
  unfold D
  exact Finset.sum_nonneg fun i _ => by split_ifs <;> simp

theorem core (k j n : ℕ) (g e : ℕ → ℤ) (hw : IsWindow n g e) (hj : j + k + 1 ≤ n) :
    8 ^ (k + 1) * fwd^[k] (fwd g) j = g j - Lz k + D k (fun i => e (j + i)) ∧
      -(2 ^ k : ℤ) ≤ 17 * fwd^[k] (fwd g) j := by
  have hns := ns_identity n g e hw k j hj
  have hbk := sum_coeff_mul_digit k (fun i => e (j + i))
    (fun i hi => (hw.2 (j + i) (by omega)).1)
  have hid : 8 ^ (k + 1) * fwd^[k] (fwd g) j = g j - Lz k + D k (fun i => e (j + i)) := by
    rw [hns]
    linarith
  refine ⟨hid, ?_⟩
  have hg := hw.1 j (by omega)
  have hD := D_nonneg k (fun i => e (j + i))
  have h34 := thirtyfour_Lz k
  have hneg : (-1 : ℤ) ^ k ≤ 1 := by
    rcases neg_one_pow_eq_or ℤ k with h | h <;> simp [h]
  have hM : (0 : ℤ) < 8 ^ (k + 1) := by positivity
  have h16 : (16 : ℤ) ^ (k + 1) = 8 ^ (k + 1) * 2 ^ (k + 1) := by
    rw [← mul_pow]; norm_num
  have h2 : (2 : ℤ) ^ (k + 1) = 2 * 2 ^ k := by ring
  by_contra hlt
  push Not at hlt
  have h3 : 17 * (8 ^ (k + 1) * fwd^[k] (fwd g) j) < -(8 ^ (k + 1) * 2 ^ k) := by
    nlinarith
  have h4 : 34 * (8 ^ (k + 1) * fwd^[k] (fwd g) j) ≥ 34 * (1 - Lz k) := by
    rw [hid]; linarith
  rw [h16, h2] at h34
  nlinarith

/-- The explicit source `g_0 = 42432` with digits `001000`. -/
def gEx (j : ℕ) : ℤ :=
  ([42432, 47736, 53703, 60416, 67968, 76464, 86022] : List ℤ).getD j 1

def eEx (j : ℕ) : ℤ :=
  if j = 2 then 1 else 0

theorem fifth_fails : fifth_order_fails := by
  intro h
  have hwin : IsWindow 6 gEx eEx := by
    refine ⟨fun j hj => ?_, fun j hj => ?_⟩
    · interval_cases j <;> simp [gEx]
    · interval_cases j <;> simp [gEx, eEx]
  have := h 6 le_rfl gEx eEx hwin
  have hv : fwd^[5] (fwd gEx) 0 = -1 := by
    simp [Function.iterate_succ_apply', fwd, gEx]
  rw [hv] at this
  omega

theorem L_eq (k : ℕ) : L k = (Lz k : ℚ) := by
  have h : (34 : ℚ) * (Lz k : ℚ) = 16 ^ (k + 1) + (-1) ^ k - 17 := by
    exact_mod_cast thirtyfour_Lz k
  unfold L
  rw [← h]
  ring

theorem budget_proof : budget := by
  intro k n hk g e hw
  obtain ⟨hid, hlow⟩ := core k 0 n g e hw (by omega)
  have hD : D k (fun i => e (0 + i)) = D k e := by simp
  rw [hD] at hid
  have hq : (8 : ℚ) ^ (k + 1) * (fwd^[k] (fwd g) 0 : ℤ) = (g 0 : ℚ) - L k + (D k e : ℤ) := by
    rw [L_eq]
    exact_mod_cast hid
  refine ⟨hq, fun hneg => ?_, ?_⟩
  · have h1 : fwd^[k] (fwd g) 0 ≤ -1 := by omega
    have hM : (0 : ℤ) < 8 ^ (k + 1) := by positivity
    have h2 : g 0 - Lz k + D k e ≤ -8 ^ (k + 1) := by
      rw [← hid]
      nlinarith
    rw [L_eq]
    have h3 : (((g 0 - Lz k + D k e : ℤ)) : ℚ) ≤ ((-8 ^ (k + 1) : ℤ) : ℚ) := by
      exact_mod_cast h2
    push_cast at h3
    linarith
  · have h1 : -fwd^[k] (fwd g) 0 ≤ ⌊(2 : ℚ) ^ k / 17⌋ := by
      rw [Int.le_floor]
      have h2 : (17 : ℚ) * ((fwd^[k] (fwd g) 0 : ℤ) : ℚ) ≥ -(2 : ℚ) ^ k := by
        exact_mod_cast hlow
      push_cast
      rw [le_div_iff₀ (by norm_num)]
      linarith
    omega

theorem nonneg_proof : nonneg_through_four := by
  intro k hk n g e hw j hj
  obtain ⟨-, hlow⟩ := core k j n g e hw hj
  have : (17 : ℤ) * fwd^[k] (fwd g) j > -17 := by
    have : (2 : ℤ) ^ k ≤ 16 := by
      calc (2 : ℤ) ^ k ≤ 2 ^ 4 := pow_le_pow_right₀ (by norm_num) hk
        _ = 16 := by norm_num
    omega
  omega

/-- The claim: the source-defect budget, nonnegativity through order four
and failure at order five. -/
theorem claim : statement :=
  ⟨budget_proof, nonneg_proof, fifth_fails⟩

end Collatz.L11887
