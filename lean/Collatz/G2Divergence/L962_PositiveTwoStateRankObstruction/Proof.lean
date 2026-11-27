/-
Collatz/G2Divergence/L962_PositiveTwoStateRankObstruction/Proof.lean
-- proof of claim L962.

Wiki claim: wiki/theory/g2_divergence/L962_positive_two_state_rank_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Binary-word calculus: `Nat.digits 2` of `2 * m` and `2 * m + 1`, of
  `2 ^ k - 1`, `2 ^ k - 5` and `2 ^ k - 6`, and of a concatenation
  `n + 2 ^ len(n) * m` (`W_even`, `W_odd`, `W_m5`, `W_m6`, `W_split`,
  `L_split`), giving the product of digit matrices along each word.
* Chaining: three consecutive steps of the shortcut map from `8 y - 5`
  (`8 y - 5 -> 12 y - 7 -> 18 y - 10 -> 9 y - 5`, each of 2-adic depth
  at most 2) show `f (9 y - 5) <= f (8 y - 5)` under the hypothesis, and
  `chain` iterates this to `f (9^K a - 5) <= f (8^K a - 5)`.
* Positive-matrix estimates: with `sz` the entry sum, a strictly
  positive pair has a column-ratio constant `gamma`, so `sz` is
  submultiplicative and, up to factors `2 gamma`, supermultiplicative
  (`sz_mul_le`, `sz_mul_ge`); `bil_bounds` bounds `H n` above and below
  by constant multiples of `sz (wordProd n)`, the constants coming from
  the least and greatest entries of `u` and `v`.
* Bounded case: if `sz (A_1 ^ m) <= 4 gamma` for all `m`, then `H` at
  `2 ^ (3 K) - 5` is bounded while the binary length of `9 ^ K - 5` is
  unbounded, so `R (9 ^ K - 5) > R (8 ^ K - 5)` for large `K`,
  contradicting `chain`.
* Growing case: if `sz (A_1 ^ m) > 4 gamma` for some `m`, then
  `sz (A_1 ^ N)` grows exponentially in `N` (`bigN`). Choose `K` large,
  `j = log_2 (9 ^ K) - 1`, `D = 9 ^ K - 2 ^ j` (odd) and
  `t = (2 ^ M - 1) / D` by Euler's theorem, so that
  `9 ^ K t - 5` has the binary word `(2 ^ j - 6) ++ x ++ 2 ^ z` and
  `8 ^ K t - 5` has `(2 ^ (3 K) - 5) ++ x`, with `x = t - 1`.
  The product estimates make `H (9 ^ K t - 5)` exceed
  `H (8 ^ K t - 5)` while the length is also larger, again
  contradicting `chain`.
* `claim` assembles the two cases.
-/
import Collatz.G2Divergence.L962_PositiveTwoStateRankObstruction.Statement
import Mathlib

namespace Collatz.L962

open Matrix

/-- Real two-by-two matrices. -/
abbrev M2 := Matrix (Fin 2) (Fin 2) ℝ

theorem D_even (m : ℕ) (hm : 0 < m) : Nat.digits 2 (2*m) = 0 :: Nat.digits 2 m := by
  rw [Nat.digits_def' (by norm_num) (by omega)]
  have h1 : (2*m) % 2 = 0 := by omega
  have h2 : 2*m/2 = m := by omega
  rw [h1, h2]

theorem D_odd (m : ℕ) : Nat.digits 2 (2*m+1) = 1 :: Nat.digits 2 m := by
  rw [Nat.digits_def' (by norm_num) (by omega)]
  have h1 : (2*m+1) % 2 = 1 := by omega
  have h2 : (2*m+1)/2 = m := by omega
  rw [h1, h2]

theorem D_ones (m : ℕ) : Nat.digits 2 (2^m - 1) = List.replicate m 1 := by
  induction m with
  | zero => simp
  | succ m ih =>
    have h : 2^(m+1) - 1 = 2*(2^m-1)+1 := by
      have := Nat.one_le_two_pow (n := m); rw [pow_succ]; omega
    rw [h, D_odd, ih, List.replicate_succ]

theorem D_m5 (m : ℕ) (hm : 1 ≤ m) :
    Nat.digits 2 (2^(m+3) - 5) = 1 :: 1 :: 0 :: List.replicate m 1 := by
  have hp : 2 ≤ 2^m := by
    calc 2 = 2^1 := by norm_num
      _ ≤ 2^m := Nat.pow_le_pow_right (by norm_num) hm
  have h : 2^(m+3) - 5 = 2*(2*(2*(2^m-1))+1)+1 := by
    have : 2^(m+3) = 8 * 2^m := by ring
    omega
  rw [h, D_odd, D_odd, D_even _ (by omega), D_ones]

theorem D_m6 (m : ℕ) (hm : 1 ≤ m) :
    Nat.digits 2 (2^(m+3) - 6) = 0 :: 1 :: 0 :: List.replicate m 1 := by
  have hp : 2 ≤ 2^m := by
    calc 2 = 2^1 := by norm_num
      _ ≤ 2^m := Nat.pow_le_pow_right (by norm_num) hm
  have h : 2^(m+3) - 6 = 2*(2*(2*(2^m-1))+1) := by
    have : 2^(m+3) = 8 * 2^m := by ring
    omega
  rw [h, D_even _ (by omega), D_odd, D_even _ (by omega), D_ones]

theorem W_split (A₀ A₁ : M2) (n m : ℕ) :
    wordProd A₀ A₁ (n + 2^(Nat.digits 2 n).length * m) = wordProd A₀ A₁ n * wordProd A₀ A₁ m := by
  unfold wordProd
  rw [← Nat.digits_append_digits (by norm_num)]
  simp [List.map_append, List.prod_append]

theorem L_split (n m : ℕ) :
    (Nat.digits 2 (n + 2^(Nat.digits 2 n).length * m)).length
      = (Nat.digits 2 n).length + (Nat.digits 2 m).length := by
  rw [← Nat.digits_append_digits (by norm_num)]
  simp

theorem W_m5 (A₀ A₁ : M2) (m : ℕ) (hm : 1 ≤ m) :
    wordProd A₀ A₁ (2^(m+3) - 5) = A₁ * (A₁ * (A₀ * A₁^m)) := by
  unfold wordProd; rw [D_m5 m hm]; simp [digitMat, List.prod_replicate]

theorem W_m6 (A₀ A₁ : M2) (m : ℕ) (hm : 1 ≤ m) :
    wordProd A₀ A₁ (2^(m+3) - 6) = A₀ * (A₁ * (A₀ * A₁^m)) := by
  unfold wordProd; rw [D_m6 m hm]; simp [digitMat, List.prod_replicate]

theorem W_even (A₀ A₁ : M2) (m : ℕ) (hm : 0 < m) :
    wordProd A₀ A₁ (2*m) = A₀ * wordProd A₀ A₁ m := by
  unfold wordProd; rw [D_even m hm]; simp [digitMat]

theorem W_odd (A₀ A₁ : M2) (m : ℕ) :
    wordProd A₀ A₁ (2*m+1) = A₁ * wordProd A₀ A₁ m := by
  unfold wordProd; rw [D_odd m]; simp [digitMat]

theorem W_zero (A₀ A₁ : M2) : wordProd A₀ A₁ 0 = 1 := by simp [wordProd]


/-- The entry sum of a two-by-two matrix. -/
def sz (M : M2) : ℝ := ∑ i, ∑ j, M i j
/-- Entrywise nonnegativity. -/
def NN (M : M2) : Prop := ∀ i j, 0 ≤ M i j
/-- Column entries are within the factor `γ` of one another. -/
def CC (γ : ℝ) (Z : M2) : Prop := ∀ j j' k, Z j k ≤ γ * Z j' k

theorem NN_mul {X Y : M2} (hX : NN X) (hY : NN Y) : NN (X*Y) := by
  intro i j; simp only [mul_apply, Fin.sum_univ_two]
  have := hX i 0; have := hX i 1; have := hY 0 j; have := hY 1 j; positivity

theorem NN_one : NN (1 : M2) := by
  intro i j; by_cases h : i = j
  · subst h; simp
  · simp [one_apply_ne h]

theorem NN_pow {A : M2} (hA : NN A) (n : ℕ) : NN (A^n) := by
  induction n with
  | zero => simpa using NN_one
  | succ n ih => rw [pow_succ]; exact NN_mul ih hA

theorem sz_mul_le {X Y : M2} (hX : NN X) (hY : NN Y) : sz (X*Y) ≤ sz X * sz Y := by
  simp only [sz, mul_apply, Fin.sum_univ_two]
  have := hX 0 0; have := hX 0 1; have := hX 1 0; have := hX 1 1
  have := hY 0 0; have := hY 0 1; have := hY 1 0; have := hY 1 1
  nlinarith [mul_nonneg (hX 0 0) (hY 1 0), mul_nonneg (hX 0 0) (hY 1 1),
    mul_nonneg (hX 0 1) (hY 0 0), mul_nonneg (hX 0 1) (hY 0 1),
    mul_nonneg (hX 1 0) (hY 1 0), mul_nonneg (hX 1 0) (hY 1 1),
    mul_nonneg (hX 1 1) (hY 0 0), mul_nonneg (hX 1 1) (hY 0 1)]

theorem CC_mul {γ : ℝ} {A Y : M2} (hA : ∀ j j' l, A j l ≤ γ * A j' l) (hY : NN Y) :
    CC γ (A * Y) := by
  intro j j' k
  simp only [mul_apply, Fin.sum_univ_two]
  nlinarith [mul_le_mul_of_nonneg_right (hA j j' 0) (hY 0 k),
    mul_le_mul_of_nonneg_right (hA j j' 1) (hY 1 k)]

theorem col_le {γ : ℝ} (hγ : 1 ≤ γ) {Z : M2} (hZ : NN Z) (hc : CC γ Z) (j k : Fin 2) :
    Z 0 k + Z 1 k ≤ 2*γ * Z j k := by
  have h0 := hc 0 j k; have h1 := hc 1 j k
  linarith

theorem sz_mul_ge {γ : ℝ} (hγ : 1 ≤ γ) {X Z : M2} (hX : NN X) (hZ : NN Z) (hc : CC γ Z) :
    sz X * sz Z ≤ 2*γ * sz (X*Z) := by
  have key : ∀ i j k, X i j * (Z 0 k + Z 1 k) ≤ X i j * (2*γ * Z j k) := fun i j k =>
    mul_le_mul_of_nonneg_left (col_le hγ hZ hc j k) (hX i j)
  simp only [sz, mul_apply, Fin.sum_univ_two]
  nlinarith [key 0 0 0, key 0 0 1, key 0 1 0, key 0 1 1, key 1 0 0, key 1 0 1, key 1 1 0,
    key 1 1 1]

theorem bil_bounds {W : M2} (hW : NN W) {u w : Fin 2 → ℝ} {a b c d : ℝ}
    (ha : 0 ≤ a) (hc : 0 ≤ c) (hu : ∀ i, a ≤ u i ∧ u i ≤ b) (hw : ∀ i, c ≤ w i ∧ w i ≤ d) :
    a * c * sz W ≤ dotProduct u (W *ᵥ w) ∧ dotProduct u (W *ᵥ w) ≤ b * d * sz W := by
  have lo : ∀ i j, a * c * W i j ≤ u i * (W i j * w j) := by
    intro i j
    have h1 : a * c ≤ u i * w j := mul_le_mul (hu i).1 (hw j).1 hc (by linarith [(hu i).1])
    nlinarith [hW i j]
  have hi : ∀ i j, u i * (W i j * w j) ≤ b * d * W i j := by
    intro i j
    have h1 : u i * w j ≤ b * d := mul_le_mul (hu i).2 (hw j).2 (by linarith [(hw j).1])
      (by linarith [(hu i).1, (hu i).2])
    nlinarith [hW i j]
  simp only [dotProduct, mulVec, sz, Fin.sum_univ_two, mul_add]
  constructor
  · linarith [lo 0 0, lo 0 1, lo 1 0, lo 1 1]
  · linarith [hi 0 0, hi 0 1, hi 1 0, hi 1 1]

theorem v2_le (n : ℕ) (h : (n+1) % 8 ≠ 0) : padicValNat 2 (n+1) ≤ 2 := by
  by_contra hc
  have : 2^3 ∣ n+1 := (padicValNat_dvd_iff_le (by omega)).mpr (by omega)
  omega

theorem step3 (f : ℕ → ℝ) (d : ℕ) (hd : 2 ≤ d)
    (hT : ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d → f (collatzT n) ≤ f n)
    (y : ℕ) (hy : 1 ≤ y) : f (9*y - 5) ≤ f (8*y - 5) := by
  have e1 : collatzT (8*y-5) = 12*y - 7 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e2 : collatzT (12*y-7) = 18*y - 10 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e3 : collatzT (18*y-10) = 9*y - 5 := by
    rw [collatzT_of_even (by omega)]; omega
  have h1 := hT (8*y-5) (by omega) (le_trans (v2_le _ (by omega)) hd)
  have h2 := hT (12*y-7) (by omega) (le_trans (v2_le _ (by omega)) hd)
  have h3 := hT (18*y-10) (by omega) (le_trans (v2_le _ (by omega)) hd)
  rw [e1] at h1; rw [e2] at h2; rw [e3] at h3
  linarith

theorem chain (f : ℕ → ℝ) (d : ℕ) (hd : 2 ≤ d)
    (hT : ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d → f (collatzT n) ≤ f n) :
    ∀ K a : ℕ, 1 ≤ a → f (9^K*a - 5) ≤ f (8^K*a - 5) := by
  intro K
  induction K with
  | zero => intro a _; simp
  | succ K ih =>
    intro a ha
    have hpos : 1 ≤ 9^K*a := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have s := step3 f d hd hT (9^K*a) hpos
    have i := ih (8*a) (by omega)
    have e1 : 9^(K+1)*a = 9*(9^K*a) := by ring
    have e2 : 8*(9^K*a) = 9^K*(8*a) := by ring
    have e3 : 8^K*(8*a) = 8^(K+1)*a := by ring
    rw [e1]; rw [e2] at s; rw [e3] at i
    linarith


theorem sz_nonneg {M : M2} (h : NN M) : 0 ≤ sz M := by
  simp only [sz, Fin.sum_univ_two]; have := h 0 0; have := h 0 1; have := h 1 0; have := h 1 1
  linarith

theorem sz_one : sz (1 : M2) = 2 := by
  simp [sz, Fin.sum_univ_two]; norm_num

theorem sz_mul_ge_left {μ : ℝ} {A Y : M2} (hA : ∀ i l, μ ≤ A i l) (hY : NN Y) :
    2*μ*sz Y ≤ sz (A*Y) := by
  simp only [sz, mul_apply, Fin.sum_univ_two]
  nlinarith [mul_le_mul_of_nonneg_right (hA 0 0) (hY 0 0), mul_le_mul_of_nonneg_right (hA 0 0) (hY 0 1),
    mul_le_mul_of_nonneg_right (hA 0 1) (hY 1 0), mul_le_mul_of_nonneg_right (hA 0 1) (hY 1 1),
    mul_le_mul_of_nonneg_right (hA 1 0) (hY 0 0), mul_le_mul_of_nonneg_right (hA 1 0) (hY 0 1),
    mul_le_mul_of_nonneg_right (hA 1 1) (hY 1 0), mul_le_mul_of_nonneg_right (hA 1 1) (hY 1 1)]

theorem NN_digitMat {A₀ A₁ : M2} (h0 : NN A₀) (h1 : NN A₁) (b : ℕ) : NN (digitMat A₀ A₁ b) := by
  unfold digitMat; split_ifs <;> assumption

theorem NN_W {A₀ A₁ : M2} (h0 : NN A₀) (h1 : NN A₁) (n : ℕ) : NN (wordProd A₀ A₁ n) := by
  unfold wordProd
  generalize Nat.digits 2 n = l
  induction l with
  | nil => simpa using NN_one
  | cons b l ih => simp only [List.map_cons, List.prod_cons]; exact NN_mul (NN_digitMat h0 h1 b) ih

theorem sz_W_pos {A₀ A₁ : M2} {μ : ℝ} (hμ : 0 < μ) (h0 : ∀ i j, μ ≤ A₀ i j) (h1 : ∀ i j, μ ≤ A₁ i j)
    (n : ℕ) : 0 < sz (wordProd A₀ A₁ n) := by
  have n0 : NN A₀ := fun i j => le_trans hμ.le (h0 i j)
  have n1 : NN A₁ := fun i j => le_trans hμ.le (h1 i j)
  unfold wordProd
  generalize Nat.digits 2 n = l
  induction l with
  | nil => simp [sz_one]
  | cons b l ih =>
    simp only [List.map_cons, List.prod_cons]
    have hN : NN (l.map (digitMat A₀ A₁)).prod := by
      clear ih
      induction l with
      | nil => simpa using NN_one
      | cons b' l ih' => simp only [List.map_cons, List.prod_cons]; exact NN_mul (NN_digitMat n0 n1 b') ih'
    have hd : ∀ i j, μ ≤ digitMat A₀ A₁ b i j := by
      unfold digitMat; split_ifs <;> assumption
    have := sz_mul_ge_left hd hN
    nlinarith

theorem sz_pow_pos {A : M2} {μ : ℝ} (hμ : 0 < μ) (h : ∀ i j, μ ≤ A i j) (n : ℕ) : 0 < sz (A^n) := by
  have nA : NN A := fun i j => le_trans hμ.le (h i j)
  induction n with
  | zero => simp [sz_one]
  | succ n ih =>
    rw [pow_succ']
    have := sz_mul_ge_left h (NN_pow nA n)
    nlinarith

theorem CC_W {γ : ℝ} {A₀ A₁ : M2} (h0 : NN A₀) (h1 : NN A₁) (g0 : ∀ j j' l, A₀ j l ≤ γ * A₀ j' l)
    (g1 : ∀ j j' l, A₁ j l ≤ γ * A₁ j' l) (n : ℕ) (hn : 1 ≤ n) : CC γ (wordProd A₀ A₁ n) := by
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
  · rw [W_even _ _ m (by omega)]; exact CC_mul g0 (NN_W h0 h1 m)
  · rw [W_odd]; exact CC_mul g1 (NN_W h0 h1 m)

theorem CC_pow {γ : ℝ} {A : M2} (h : NN A) (g : ∀ j j' l, A j l ≤ γ * A j' l) (n : ℕ) (hn : 1 ≤ n) :
    CC γ (A^n) := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  rw [pow_succ']; exact CC_mul g (NN_pow h k)

theorem W5 (A₀ A₁ : M2) (k : ℕ) (hk : 4 ≤ k) :
    wordProd A₀ A₁ (2^k - 5) = A₁ * (A₁ * (A₀ * A₁^(k-3))) ∧ (Nat.digits 2 (2^k-5)).length = k := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 3 := ⟨k - 3, by omega⟩
  refine ⟨?_, ?_⟩
  · rw [W_m5 A₀ A₁ m (by omega)]; simp
  · rw [D_m5 m (by omega)]; simp

theorem W6 (A₀ A₁ : M2) (k : ℕ) (hk : 4 ≤ k) :
    wordProd A₀ A₁ (2^k - 6) = A₀ * (A₁ * (A₀ * A₁^(k-3))) ∧ (Nat.digits 2 (2^k-6)).length = k := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 3 := ⟨k - 3, by omega⟩
  refine ⟨?_, ?_⟩
  · rw [W_m6 A₀ A₁ m (by omega)]; simp
  · rw [D_m6 m (by omega)]; simp

theorem finite_min_pos (f : ℕ → ℝ) (hf : ∀ r, 0 < f r) (m : ℕ) : ∃ c > 0, ∀ r < m, c ≤ f r := by
  induction m with
  | zero => exact ⟨1, one_pos, fun r hr => absurd hr (Nat.not_lt_zero _)⟩
  | succ m ih =>
    obtain ⟨c, hc, hcr⟩ := ih
    refine ⟨min c (f m), lt_min hc (hf m), fun r hr => ?_⟩
    rcases Nat.lt_succ_iff_lt_or_eq.mp hr with h | h
    · exact le_trans (min_le_left _ _) (hcr r h)
    · subst h; exact min_le_right _ _

theorem len_ge {n k : ℕ} (h : 2^k ≤ n) : k + 1 ≤ (Nat.digits 2 n).length := by
  by_contra hc
  have : (Nat.digits 2 n).length ≤ k := by omega
  have := (Nat.digits_length_le_iff (by norm_num) n).mp this
  omega

theorem len_le {n k : ℕ} (h : n < 2^k) : (Nat.digits 2 n).length ≤ k :=
  (Nat.digits_length_le_iff (by norm_num) n).mpr h

theorem pow_big (Q : ℕ) : 2^(3*(8*Q)+Q) ≤ 9^(8*Q) := by
  have e1 : 3*(8*Q) + Q = 25*Q := by ring
  rw [e1, pow_mul, pow_mul]
  exact Nat.pow_le_pow_left (by norm_num) Q


theorem sz5 {A₀ A₁ Y : M2} (h0 : NN A₀) (h1 : NN A₁) (hY : NN Y) :
    sz (A₁ * (A₁ * (A₀ * Y))) ≤ sz A₁ * (sz A₁ * (sz A₀ * sz Y)) := by
  have a1 := sz_mul_le h0 hY
  have a2 := sz_mul_le h1 (NN_mul h0 hY)
  have a3 := sz_mul_le h1 (NN_mul h1 (NN_mul h0 hY))
  have p0 := sz_nonneg h0; have p1 := sz_nonneg h1
  calc sz (A₁ * (A₁ * (A₀ * Y))) ≤ sz A₁ * sz (A₁ * (A₀ * Y)) := a3
    _ ≤ sz A₁ * (sz A₁ * sz (A₀ * Y)) := mul_le_mul_of_nonneg_left a2 p1
    _ ≤ sz A₁ * (sz A₁ * (sz A₀ * sz Y)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left a1 p1) p1

theorem sz6 {γ : ℝ} (hγ : 1 ≤ γ) {A₀ A₁ Y : M2} (h0 : NN A₀) (h1 : NN A₁) (hY : NN Y)
    (g0 : ∀ j j' l, A₀ j l ≤ γ * A₀ j' l) (g1 : ∀ j j' l, A₁ j l ≤ γ * A₁ j' l) (cY : CC γ Y) :
    sz A₀ * (sz A₁ * (sz A₀ * sz Y)) ≤ (2*γ)^3 * sz (A₀ * (A₁ * (A₀ * Y))) := by
  have a1 := sz_mul_ge hγ h0 hY cY
  have a2 := sz_mul_ge hγ h1 (NN_mul h0 hY) (CC_mul g0 hY)
  have a3 := sz_mul_ge hγ h0 (NN_mul h1 (NN_mul h0 hY)) (CC_mul g1 (NN_mul h0 hY))
  have p0 := sz_nonneg h0; have p1 := sz_nonneg h1
  have hg : 0 ≤ 2*γ := by linarith
  calc sz A₀ * (sz A₁ * (sz A₀ * sz Y)) ≤ sz A₀ * (sz A₁ * (2*γ * sz (A₀ * Y))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left a1 p1) p0
    _ = 2*γ * (sz A₀ * (sz A₁ * sz (A₀ * Y))) := by ring
    _ ≤ 2*γ * (sz A₀ * (2*γ * sz (A₁ * (A₀ * Y)))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left a2 p0) hg
    _ = (2*γ)^2 * (sz A₀ * sz (A₁ * (A₀ * Y))) := by ring
    _ ≤ (2*γ)^2 * (2*γ * sz (A₀ * (A₁ * (A₀ * Y)))) :=
        mul_le_mul_of_nonneg_left a3 (by positivity)
    _ = (2*γ)^3 * sz (A₀ * (A₁ * (A₀ * Y))) := by ring

theorem W_one (A₀ A₁ : M2) : wordProd A₀ A₁ 1 = A₁ := by
  have h := W_odd A₀ A₁ 0
  rw [W_zero, mul_one] at h
  simpa using h

theorem W_two (A₀ A₁ : M2) : wordProd A₀ A₁ 2 = A₀ * A₁ := by
  have h := W_even A₀ A₁ 1 one_pos
  rw [W_one] at h
  simpa using h

set_option maxHeartbeats 4000000 in
theorem claim : statement := by
  intro s hs A₀ A₁ hA₀ hA₁ u v hu hv d hd hT
  have hch := chain (R s A₀ A₁ u v) d hd hT
  -- matrix entry bounds
  obtain ⟨pm, hpm⟩ := Finite.exists_min (fun p : Fin 2 × Fin 2 => min (A₀ p.1 p.2) (A₁ p.1 p.2))
  obtain ⟨pM, hpM⟩ := Finite.exists_max (fun p : Fin 2 × Fin 2 => max (A₀ p.1 p.2) (A₁ p.1 p.2))
  set μ := min (A₀ pm.1 pm.2) (A₁ pm.1 pm.2) with hμdef
  set Mx := max (A₀ pM.1 pM.2) (A₁ pM.1 pM.2) with hMdef
  have hμ : 0 < μ := lt_min (hA₀ _ _) (hA₁ _ _)
  have hμ0 : ∀ i j, μ ≤ A₀ i j := fun i j => le_trans (hpm (i,j)) (min_le_left _ _)
  have hμ1 : ∀ i j, μ ≤ A₁ i j := fun i j => le_trans (hpm (i,j)) (min_le_right _ _)
  have hM0 : ∀ i j, A₀ i j ≤ Mx := fun i j => le_trans (le_max_left _ _) (hpM (i,j))
  have hM1 : ∀ i j, A₁ i j ≤ Mx := fun i j => le_trans (le_max_right _ _) (hpM (i,j))
  set γ := Mx / μ with hγdef
  have hγμ : γ * μ = Mx := div_mul_cancel₀ _ hμ.ne'
  have hγ : 1 ≤ γ := (one_le_div hμ).mpr (le_trans (hμ0 0 0) (hM0 0 0))
  have g0 : ∀ j j' l, A₀ j l ≤ γ * A₀ j' l := fun j j' l =>
    calc A₀ j l ≤ Mx := hM0 j l
      _ = γ * μ := hγμ.symm
      _ ≤ γ * A₀ j' l := mul_le_mul_of_nonneg_left (hμ0 j' l) (by linarith)
  have g1 : ∀ j j' l, A₁ j l ≤ γ * A₁ j' l := fun j j' l =>
    calc A₁ j l ≤ Mx := hM1 j l
      _ = γ * μ := hγμ.symm
      _ ≤ γ * A₁ j' l := mul_le_mul_of_nonneg_left (hμ1 j' l) (by linarith)
  have n0 : NN A₀ := fun i j => (hA₀ i j).le
  have n1 : NN A₁ := fun i j => (hA₁ i j).le
  -- vector bounds
  haveI : Nonempty (Fin (2^s)) := ⟨⟨0, by positivity⟩⟩
  obtain ⟨pu, hpu⟩ := Finite.exists_min (fun p : Fin (2^s) × Fin 2 => u p.1 p.2)
  obtain ⟨pU, hpU⟩ := Finite.exists_max (fun p : Fin (2^s) × Fin 2 => u p.1 p.2)
  obtain ⟨pv, hpv⟩ := Finite.exists_min (fun p : Fin (2^s) × Fin 2 => v p.1 p.2)
  obtain ⟨pV, hpV⟩ := Finite.exists_max (fun p : Fin (2^s) × Fin 2 => v p.1 p.2)
  set ua := u pu.1 pu.2
  set ub := u pU.1 pU.2
  set va := v pv.1 pv.2
  set vb := v pV.1 pV.2
  have hua : 0 < ua := hu _ _
  have hva : 0 < va := hv _ _
  have Hb : ∀ n, ua * va * sz (wordProd A₀ A₁ n) ≤ H s A₀ A₁ u v n ∧
      H s A₀ A₁ u v n ≤ ub * vb * sz (wordProd A₀ A₁ n) := by
    intro n
    unfold H
    exact bil_bounds (NN_W n0 n1 n) hua.le hva.le (fun i => ⟨hpu (_, i), hpU (_, i)⟩)
      (fun i => ⟨hpv (_, i), hpV (_, i)⟩)
  have hR : ∀ n, R s A₀ A₁ u v n = max ((Nat.digits 2 n).length : ℝ) (H s A₀ A₁ u v n) :=
    fun n => rfl
  have szA1 : 0 < sz A₁ := by simpa using sz_pow_pos hμ hμ1 1
  have szA0 : 0 < sz A₀ := by simpa using sz_pow_pos hμ hμ0 1
  have hg : 0 < 2*γ := by linarith
  have h8 : ∀ K : ℕ, 8^K = 2^(3*K) := fun K => by rw [pow_mul]; norm_num
  by_cases hB : ∃ m, 4*γ < sz (A₁^m)
  swap
  · -- bounded case
    push Not at hB
    obtain ⟨q, hq⟩ := exists_nat_gt (ub * vb * (sz A₁ * (sz A₁ * (sz A₀ * (4*γ)))))
    have hbig := pow_big (q+4)
    obtain ⟨K, hK⟩ : ∃ K, K = 8*(q+4) := ⟨_, rfl⟩
    rw [← hK] at hbig
    have hK4 : 4 ≤ 3*K := by omega
    obtain ⟨hW5, hL5⟩ := W5 A₀ A₁ (3*K) hK4
    have hle := hch K 1 le_rfl
    rw [h8 K, mul_one, mul_one] at hle
    have hsplit : 2^(3*K+(q+4)) = 2 * 2^(3*K+(q+4)-1) := by
      rw [← pow_succ']; congr 1
    have h5 : 2^4 ≤ 2^(3*K+(q+4)-1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have hlenE : 3*K+(q+4) ≤ (Nat.digits 2 (9^K - 5)).length := by
      have := len_ge (k := 3*K+(q+4)-1) (n := 9^K-5) (by omega)
      omega
    have hHS : H s A₀ A₁ u v (2^(3*K) - 5) ≤ ub * vb * (sz A₁ * (sz A₁ * (sz A₀ * (4*γ)))) := by
      refine (Hb _).2.trans ?_
      rw [hW5]
      have hub : 0 ≤ ub * vb := by
        have := hu pU.1 pU.2; have := hv pV.1 pV.2; positivity
      apply mul_le_mul_of_nonneg_left _ hub
      refine (sz5 n0 n1 (NN_pow n1 _)).trans ?_
      apply mul_le_mul_of_nonneg_left _ szA1.le
      apply mul_le_mul_of_nonneg_left _ szA1.le
      exact mul_le_mul_of_nonneg_left (hB _) szA0.le
    have hlt : R s A₀ A₁ u v (2^(3*K) - 5) < R s A₀ A₁ u v (9^K - 5) := by
      rw [hR, hR, hL5]
      apply lt_of_lt_of_le _ (le_max_left _ _)
      have c1 : ((3*K : ℕ) : ℝ) < ((Nat.digits 2 (9^K - 5)).length : ℝ) := by
        exact_mod_cast (show 3*K < (Nat.digits 2 (9^K - 5)).length by omega)
      have c2 : (q : ℝ) ≤ ((Nat.digits 2 (9^K - 5)).length : ℝ) := by
        exact_mod_cast (show q ≤ (Nat.digits 2 (9^K - 5)).length by omega)
      exact max_lt c1 (by linarith)
    linarith
  -- growing case
  obtain ⟨m, hm⟩ := hB
  have hm1 : 1 ≤ m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · subst h; rw [pow_zero, sz_one] at hm; linarith
    · exact h
  have grow : ∀ k, (2:ℝ)^k ≤ sz (A₁^(m*k)) := by
    intro k
    induction k with
    | zero => rw [Nat.mul_zero, pow_zero, pow_zero, sz_one]; norm_num
    | succ k ih =>
      have e : A₁^(m*(k+1)) = A₁^(m*k) * A₁^m := by rw [Nat.mul_succ, pow_add]
      rw [e]
      have h := sz_mul_ge hγ (NN_pow n1 (m*k)) (NN_pow n1 m) (CC_pow n1 g1 m hm1)
      have hX : (0:ℝ) ≤ sz (A₁^(m*k)) := le_trans (by positivity) ih
      have h2 : sz (A₁^(m*k)) * (4*γ) ≤ sz (A₁^(m*k)) * sz (A₁^m) :=
        mul_le_mul_of_nonneg_left hm.le hX
      have h3 : (2*γ) * (2^(k+1)) ≤ (2*γ) * sz (A₁^(m*k) * A₁^m) := by
        rw [pow_succ]; nlinarith
      exact le_of_mul_le_mul_left h3 hg
  obtain ⟨c0, hc0, hc0r⟩ := finite_min_pos (fun r => sz (A₁^r)) (sz_pow_pos hμ hμ1) m
  have bigN : ∀ N, m ≤ N → c0 * 2^(N/m) ≤ 2*γ * sz (A₁^N) := by
    intro N hN
    have hq : 1 ≤ N/m := (Nat.le_div_iff_mul_le (by omega)).mpr (by omega)
    have e : A₁^N = A₁^(N%m) * A₁^(m*(N/m)) := by rw [← pow_add, Nat.mod_add_div]
    rw [e]
    have h := sz_mul_ge hγ (NN_pow n1 (N%m)) (NN_pow n1 (m*(N/m)))
      (CC_pow n1 g1 (m*(N/m)) (le_trans (by norm_num) (Nat.mul_le_mul hm1 hq)))
    have h1 := hc0r (N%m) (Nat.mod_lt _ (by omega))
    have h2 := grow (N/m)
    calc c0 * 2^(N/m) ≤ sz (A₁^(N%m)) * sz (A₁^(m*(N/m))) :=
          mul_le_mul h1 h2 (by positivity) (sz_nonneg (NN_pow n1 _))
      _ ≤ _ := h
  have hA01 : 0 < sz (A₀ * A₁) := by
    have := sz_mul_ge_left hμ0 n1; nlinarith
  obtain ⟨ctop, hctop⟩ : ∃ c, c = min (sz A₁) (sz (A₀ * A₁)) := ⟨_, rfl⟩
  have hct : 0 < ctop := by rw [hctop]; exact lt_min szA1 hA01
  have hub : 0 < ub * vb := by
    have := hu pU.1 pU.2; have := hv pV.1 pV.2; positivity
  have hua' : 0 < ua * va := mul_pos hua hva
  obtain ⟨α5, hα5⟩ : ∃ c, c = sz A₁ * (sz A₁ * sz A₀) := ⟨_, rfl⟩
  obtain ⟨α6, hα6⟩ : ∃ c, c = sz A₀ * (sz A₁ * sz A₀) := ⟨_, rfl⟩
  have hα6p : 0 < α6 := by rw [hα6]; positivity
  have hα5p : 0 < α5 := by rw [hα5]; positivity
  obtain ⟨k0, hk0⟩ := pow_unbounded_of_one_lt
    (ub * vb * α5 * (2*γ)^7 / (ua * va * α6 * ctop * c0)) (by norm_num : (1:ℝ) < 2)
  have hden : 0 < ua * va * α6 * ctop * c0 := by positivity
  have hk0' : ub * vb * α5 * (2*γ)^7 < (ua * va * α6 * ctop * c0) * 2^k0 := by
    rw [div_lt_iff₀ hden] at hk0; linarith
  obtain ⟨Q, hQ⟩ : ∃ Q, Q = m*k0 + m + 4 := ⟨_, rfl⟩
  obtain ⟨K, hK⟩ : ∃ K, K = 8*Q := ⟨_, rfl⟩
  have hbig := pow_big Q
  rw [← hK] at hbig
  obtain ⟨p, hp⟩ : ∃ p, p = Nat.log 2 (9^K) := ⟨_, rfl⟩
  have hp1 : 2^p ≤ 9^K := by rw [hp]; exact Nat.pow_log_le_self 2 (by positivity)
  have hp2 : 9^K < 2^(p+1) := by rw [hp]; exact Nat.lt_pow_succ_log_self (by norm_num) _
  have hpQ : 3*K+Q ≤ p := by
    by_contra h
    have : 2^(p+1) ≤ 2^(3*K+Q) := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  obtain ⟨j, hj⟩ : ∃ j, j = p - 1 := ⟨_, rfl⟩
  have hPp : 2^p = 2 * 2^j := by
    rw [← pow_succ']; congr 1; omega
  have hP16 : 16 ≤ 2^j := by
    calc 16 = 2^4 := by norm_num
      _ ≤ 2^j := Nat.pow_le_pow_right (by norm_num) (by omega)
  obtain ⟨D, hD⟩ : ∃ D, D = 9^K - 2^j := ⟨_, rfl⟩
  have hD1 : 2^j ≤ D := by omega
  have hD2 : D < 3 * 2^j := by omega
  have h9odd : 9^K % 2 = 1 := by rw [Nat.pow_mod]; norm_num
  have hPeven : 2 ∣ 2^j := dvd_pow_self 2 (by omega)
  have hDodd : D % 2 = 1 := by omega
  obtain ⟨M', hM'⟩ : ∃ M', M' = Nat.totient D * (j+4) := ⟨_, rfl⟩
  have hφ : 0 < Nat.totient D := Nat.totient_pos.mpr (by omega)
  have hM'j : j + 4 ≤ M' := by rw [hM']; exact Nat.le_mul_of_pos_left _ hφ
  have hdiv : D ∣ 2^M' - 1 := by
    have h1 : 2 ^ Nat.totient D ≡ 1 [MOD D] :=
      Nat.ModEq.pow_totient (Nat.coprime_two_left.mpr (Nat.odd_iff.mpr hDodd))
    have h2 : 2^M' ≡ 1 [MOD D] := by
      rw [hM', pow_mul]; simpa using h1.pow (j+4)
    exact (Nat.modEq_iff_dvd' Nat.one_le_two_pow).mp h2.symm
  obtain ⟨L, hL⟩ : ∃ L, L = M' - j := ⟨_, rfl⟩
  have hPG : 2^M' = 2^j * 2^L := by rw [← pow_add]; congr 1; omega
  have hG16 : 16 ≤ 2^L := by
    calc 16 = 2^4 := by norm_num
      _ ≤ 2^L := Nat.pow_le_pow_right (by norm_num) (by omega)
  obtain ⟨t, ht⟩ : ∃ t, t = (2^M' - 1)/D := ⟨_, rfl⟩
  have hDt : D * t = 2^M' - 1 := by rw [ht]; exact Nat.mul_div_cancel' hdiv
  have hDt' : D * t + 1 = 2^j * 2^L := by have := Nat.one_le_two_pow (n := M'); omega
  have htG : t < 2^L := by
    by_contra h; push Not at h; nlinarith [Nat.mul_le_mul hD1 h]
  have htG3 : 2^L ≤ 3*t := by
    by_contra h; push Not at h
    nlinarith [Nat.mul_le_mul_left (2^j) (show 3*t+1 ≤ 2^L by omega),
      Nat.mul_le_mul_right t (show D+1 ≤ 3*2^j by omega)]
  obtain ⟨x, hx⟩ : ∃ x, t = x + 1 := ⟨t - 1, by omega⟩
  have hx1 : 1 ≤ x := by omega
  have hxG : x < 2^L := by omega
  have hx4 : 2^L ≤ 4*x := by omega
  have hlx1 : (Nat.digits 2 x).length ≤ L := len_le hxG
  have hlx2 : L ≤ (Nat.digits 2 x).length + 1 := by
    have e : 2^L = 4 * 2^(L-2) := by
      rw [show (4:ℕ) = 2^2 by norm_num, ← pow_add]; congr 1; omega
    have := len_ge (k := L-2) (n := x) (by omega)
    omega
  obtain ⟨z, hz⟩ : ∃ z, z = L - (Nat.digits 2 x).length := ⟨_, rfl⟩
  have hz1 : z ≤ 1 := by omega
  obtain ⟨N, hN⟩ : ∃ N, N = j - 3*K := ⟨_, rfl⟩
  have hNm : m*k0 + m ≤ N := by omega
  obtain ⟨hW6, hL6⟩ := W6 A₀ A₁ j (by omega)
  obtain ⟨hW5, hL5⟩ := W5 A₀ A₁ (3*K) (by omega)
  have hE : 9^K * t - 5 = (2^j - 6) + 2^((Nat.digits 2 (2^j-6)).length) *
      (x + 2^((Nat.digits 2 x).length) * 2^z) := by
    rw [hL6, ← pow_add, show (Nat.digits 2 x).length + z = L by omega]
    have e9 : 9^K = D + 2^j := by omega
    rw [e9, hx]
    have a1 : (D + 2^j) * (x+1) = D * (x+1) + 2^j * x + 2^j := by ring
    have a2 : 2^j * (x + 2^L) = 2^j * x + 2^j * 2^L := by ring
    rw [hx] at hDt'
    omega
  have hS : 8^K * t - 5 = (2^(3*K) - 5) + 2^((Nat.digits 2 (2^(3*K)-5)).length) * x := by
    rw [hL5, h8, hx]
    have a1 : 2^(3*K) * (x+1) = 2^(3*K) * x + 2^(3*K) := by ring
    have : 16 ≤ 2^(3*K) := by
      calc 16 = 2^4 := by norm_num
        _ ≤ 2^(3*K) := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hle := hch K t (by omega)
  have WE : wordProd A₀ A₁ (9^K * t - 5) =
      wordProd A₀ A₁ (2^j - 6) * (wordProd A₀ A₁ x * wordProd A₀ A₁ (2^z)) := by
    rw [hE, W_split, W_split]
  have LE : (Nat.digits 2 (9^K * t - 5)).length =
      j + ((Nat.digits 2 x).length + (Nat.digits 2 (2^z)).length) := by
    rw [hE, L_split, L_split, hL6]
  have WS : wordProd A₀ A₁ (8^K * t - 5) = wordProd A₀ A₁ (2^(3*K) - 5) * wordProd A₀ A₁ x := by
    rw [hS, W_split]
  have LS : (Nat.digits 2 (8^K * t - 5)).length = 3*K + (Nat.digits 2 x).length := by
    rw [hS, L_split, hL5]
  have hl2z : 1 ≤ (Nat.digits 2 (2^z)).length := by
    have := len_ge (k := 0) (n := 2^z) (by simpa using Nat.one_le_two_pow); omega
  -- size estimates
  have nX := NN_W n0 n1 x
  have nZ := NN_W n0 n1 (2^z)
  have cX : CC γ (wordProd A₀ A₁ x) := CC_W n0 n1 g0 g1 x hx1
  have cZ : CC γ (wordProd A₀ A₁ (2^z)) := CC_W n0 n1 g0 g1 _ Nat.one_le_two_pow
  have hZ : ctop ≤ sz (wordProd A₀ A₁ (2^z)) := by
    rw [hctop]
    interval_cases z
    · rw [pow_zero, W_one]; exact min_le_left _ _
    · rw [pow_one, W_two]; exact min_le_right _ _
  have Xw := sz_W_pos hμ hμ0 hμ1 x
  have Y3 := sz_pow_pos hμ hμ1 (3*K-3)
  -- upper bound on start
  have hHS : H s A₀ A₁ u v (8^K * t - 5) ≤
      ub * vb * (α5 * sz (A₁^(3*K-3)) * sz (wordProd A₀ A₁ x)) := by
    refine (Hb _).2.trans (mul_le_mul_of_nonneg_left ?_ hub.le)
    rw [WS]
    refine (sz_mul_le (NN_W n0 n1 _) nX).trans ?_
    rw [hW5]
    have := sz5 n0 n1 (NN_pow n1 (3*K-3))
    have e : sz A₁ * (sz A₁ * (sz A₀ * sz (A₁^(3*K-3)))) = α5 * sz (A₁^(3*K-3)) := by
      rw [hα5]; ring
    rw [e] at this
    exact mul_le_mul_of_nonneg_right this Xw.le
  -- lower bound on end
  have nY := NN_pow n1 (j-3)
  have i1 := sz_mul_ge hγ (NN_W n0 n1 (2^j-6)) (NN_mul nX nZ) (CC_mul cX nZ)
  rw [← WE] at i1
  have i2 := sz_mul_ge hγ nX nZ cZ
  have i3 := sz6 hγ n0 n1 nY g0 g1 (CC_pow n1 g1 (j-3) (by omega))
  rw [← hW6] at i3
  have eN : A₁^(j-3) = A₁^(3*K-3) * A₁^N := by rw [← pow_add]; congr 1; omega
  have i4 := sz_mul_ge hγ (NN_pow n1 (3*K-3)) (NN_pow n1 N) (CC_pow n1 g1 N (by nlinarith))
  rw [← eN] at i4
  have i5 := bigN N (by nlinarith)
  have i6 : (2:ℝ)^k0 ≤ 2^(N/m) := by
    apply pow_le_pow_right₀ (by norm_num)
    exact (Nat.le_div_iff_mul_le (by omega)).mpr (by nlinarith)
  have hHE := (Hb (9^K * t - 5)).1
  -- combine
  set g := 2*γ with hgdef
  set SE := sz (wordProd A₀ A₁ (9^K * t - 5))
  set S6 := sz (wordProd A₀ A₁ (2^j - 6))
  set Shi := sz (wordProd A₀ A₁ x * wordProd A₀ A₁ (2^z))
  set Sx := sz (wordProd A₀ A₁ x)
  set Sz := sz (wordProd A₀ A₁ (2^z))
  set Yj := sz (A₁^(j-3))
  set Y := sz (A₁^(3*K-3))
  set PN := sz (A₁^N)
  have pS6 : 0 ≤ S6 := sz_nonneg (NN_W n0 n1 _)
  have pYj : 0 ≤ Yj := sz_nonneg nY
  have pPN : 0 ≤ PN := sz_nonneg (NN_pow n1 N)
  have T1 : c0 * 2^k0 ≤ g * PN := le_trans (mul_le_mul_of_nonneg_left i6 hc0.le) i5
  have T2 : Y * (c0 * 2^k0) ≤ g^2 * Yj := by
    calc Y * (c0 * 2^k0) ≤ Y * (g * PN) := mul_le_mul_of_nonneg_left T1 Y3.le
      _ = g * (Y * PN) := by ring
      _ ≤ g * (g * Yj) := mul_le_mul_of_nonneg_left i4 hg.le
      _ = g^2 * Yj := by ring
  have T3 : α6 * (Y * (c0 * 2^k0)) ≤ g^5 * S6 := by
    calc α6 * (Y * (c0 * 2^k0)) ≤ α6 * (g^2 * Yj) := mul_le_mul_of_nonneg_left T2 hα6p.le
      _ = g^2 * (sz A₀ * (sz A₁ * (sz A₀ * Yj))) := by rw [hα6]; ring
      _ ≤ g^2 * (g^3 * S6) := mul_le_mul_of_nonneg_left i3 (by positivity)
      _ = g^5 * S6 := by ring
  have T4 : ctop * Sx ≤ g * Shi := le_trans (mul_le_mul_of_nonneg_right hZ Xw.le) (by linarith)
  have T5 : (α6 * (Y * (c0 * 2^k0))) * (ctop * Sx) ≤ g^7 * SE := by
    calc (α6 * (Y * (c0 * 2^k0))) * (ctop * Sx) ≤ (g^5 * S6) * (g * Shi) :=
          mul_le_mul T3 T4 (by positivity) (by positivity)
      _ = g^6 * (S6 * Shi) := by ring
      _ ≤ g^6 * (g * SE) := mul_le_mul_of_nonneg_left i1 (by positivity)
      _ = g^7 * SE := by ring
  have T6 : ub * vb * α5 * g^7 * (Y * Sx) < (ua * va * α6 * ctop * c0) * 2^k0 * (Y * Sx) :=
    mul_lt_mul_of_pos_right hk0' (mul_pos Y3 Xw)
  have T7 : (ua * va * α6 * ctop * c0) * 2^k0 * (Y * Sx) ≤ g^7 * H s A₀ A₁ u v (9^K * t - 5) := by
    calc (ua * va * α6 * ctop * c0) * 2^k0 * (Y * Sx)
        = (ua * va) * ((α6 * (Y * (c0 * 2^k0))) * (ctop * Sx)) := by ring
      _ ≤ (ua * va) * (g^7 * SE) := mul_le_mul_of_nonneg_left T5 hua'.le
      _ = g^7 * (ua * va * SE) := by ring
      _ ≤ g^7 * H s A₀ A₁ u v (9^K * t - 5) := mul_le_mul_of_nonneg_left hHE (by positivity)
  have hHlt : H s A₀ A₁ u v (8^K * t - 5) < H s A₀ A₁ u v (9^K * t - 5) := by
    have h7 : 0 < g^7 := by positivity
    have : g^7 * (ub * vb * (α5 * Y * Sx)) < g^7 * H s A₀ A₁ u v (9^K * t - 5) := by
      have e : g^7 * (ub * vb * (α5 * Y * Sx)) = ub * vb * α5 * g^7 * (Y * Sx) := by ring
      rw [e]; exact lt_of_lt_of_le T6 T7
    have := lt_of_mul_lt_mul_left this h7.le
    linarith
  have hLlt : ((Nat.digits 2 (8^K * t - 5)).length : ℝ) < ((Nat.digits 2 (9^K * t - 5)).length : ℝ) := by
    rw [LS, LE]; exact_mod_cast (show 3*K + (Nat.digits 2 x).length <
      j + ((Nat.digits 2 x).length + (Nat.digits 2 (2^z)).length) by omega)
  have hlt : R s A₀ A₁ u v (8^K * t - 5) < R s A₀ A₁ u v (9^K * t - 5) := by
    rw [hR, hR]
    exact max_lt (lt_of_lt_of_le hLlt (le_max_left _ _)) (lt_of_lt_of_le hHlt (le_max_right _ _))
  linarith

end Collatz.L962
