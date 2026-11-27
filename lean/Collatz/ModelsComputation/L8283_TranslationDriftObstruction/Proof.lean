/-
Collatz/ModelsComputation/L8283_TranslationDriftObstruction/Proof.lean -- proof of claim L8283.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Binary words: `popcount` of concatenations and complements; the
  state `z` of a number written as a prefix `m` followed by a word `w`
  of length `k` is `F^(k - popcount w) (z m) + τ` with `τ` independent
  of `m` (`z_concat`), and a prefix followed by `r` ones adds `r v`
  (`z_ones`).
* Two long-tail families: the numbers `(3m+2)`-successors of `m` followed
  by ones give (TC); the numbers `2^N - (h+1)` and `3·2^N - (3h+1)`
  have states `N F^popcount(h) v + const` and `N F^popcount(3h) v + const`
  (`family_state`), whose leading coefficients, compared by weakness at
  the edge `2m+1 -> 3m+2` and by (TC), give the `a`- and `b`-inequalities
  (`weak_longTail`); even weakness on `(2^N-1) 2^j` gives
  `a_j ≤ a_(j+1)`.
* The popcount pairs `(j, 2j)` and the concatenated cycles
  `(2,4), (4,3), (3,2)` make `a_(j+1) = a_j` for `j ≥ 1` and
  `b_(j+1) = b_j` for `j ≥ 2` (`a_step`, `b_step`).
* A recurrence on the finite-dimensional `K` runs backward when `F` is
  injective on `K`: for the linear functionals `b_j` on `K` and `a_j` on
  the bilinear forms of `K` (`back_all`, `b_back`, `a_back`), so
  `F v = v` (`drift_fixed`).
* With `F v = v` the even edges give `u(2m) ≥ u(m)`, with `u(2m+1) = u(m)+1`
  and (TC) the scalar `u = ⟨v, z⟩/‖v‖²` has a positive cycle of
  difference inequalities `47 -> 31 -> 62 -> 41 -> 20 -> 13 -> 26 -> 53 ->
  107 -> 71 -> 47` (`no_cycle`); `v = 0` is the bounded orbit case.
* The bounded orbit case follows the odd chain of `2^(k+1) - 1`
  (`bounded_not_weak`); the singular example is checked coordinatewise
  (`singular_example`).
-/
import Collatz.ModelsComputation.L8283_TranslationDriftObstruction.Statement

namespace Collatz.L8283

open RealInnerProductSpace

/-! ## Popcount -/

lemma popcount_zero : popcount 0 = 0 := by simp [popcount]

lemma popcount_two_mul_add (a b : ℕ) (hb : b < 2) : popcount (2 * a + b) = popcount a + b := by
  rcases Nat.eq_zero_or_pos (2 * a + b) with h0 | hpos
  · have ha : a = 0 := by omega
    have hb0 : b = 0 := by omega
    subst ha; subst hb0; simp [popcount]
  · unfold popcount
    rw [Nat.digits_def' (by norm_num) hpos]
    have h1 : (2 * a + b) % 2 = b := by omega
    have h2 : (2 * a + b) / 2 = a := by omega
    rw [h1, h2, List.sum_cons]; omega

lemma popcount_two_mul (a : ℕ) : popcount (2 * a) = popcount a := by
  simpa using popcount_two_mul_add a 0 (by norm_num)

lemma popcount_two_mul_add_one (a : ℕ) : popcount (2 * a + 1) = popcount a + 1 :=
  popcount_two_mul_add a 1 (by norm_num)

lemma popcount_concat (h g : ℕ) : ∀ w : ℕ, w < 2 ^ g →
    popcount (h * 2 ^ g + w) = popcount h + popcount w := by
  induction g with
  | zero => intro w hw; have : w = 0 := by simpa using hw
            subst this; simp [popcount_zero]
  | succ g ih =>
    intro w hw
    have hw2 : w / 2 < 2 ^ g := by rw [pow_succ] at hw; omega
    have e : h * 2 ^ (g + 1) + w = 2 * (h * 2 ^ g + w / 2) + w % 2 := by
      have : h * 2 ^ (g + 1) = 2 * (h * 2 ^ g) := by ring
      omega
    rw [e, popcount_two_mul_add _ _ (by omega), ih _ hw2]
    have : popcount w = popcount (w / 2) + w % 2 := by
      conv_lhs => rw [show w = 2 * (w / 2) + w % 2 by omega]
      exact popcount_two_mul_add _ _ (by omega)
    omega

lemma popcount_compl (t : ℕ) : ∀ x : ℕ, x < 2 ^ t → popcount (2 ^ t - 1 - x) + popcount x = t := by
  induction t with
  | zero => intro x hx; have : x = 0 := by simpa using hx
            subst this; simp [popcount_zero]
  | succ t ih =>
    intro x hx
    have hP : 1 ≤ 2 ^ t := Nat.one_le_two_pow
    have hx2 : x / 2 < 2 ^ t := by rw [pow_succ] at hx; omega
    have e : 2 ^ (t + 1) - 1 - x = 2 * (2 ^ t - 1 - x / 2) + (1 - x % 2) := by
      rw [pow_succ]; omega
    rw [e, popcount_two_mul_add _ _ (by omega)]
    have : popcount x = popcount (x / 2) + x % 2 := by
      conv_lhs => rw [show x = 2 * (x / 2) + x % 2 by omega]
      exact popcount_two_mul_add _ _ (by omega)
    have := ih _ hx2
    omega

lemma popcount_le {t x : ℕ} (hx : x < 2 ^ t) : popcount x ≤ t := by
  have := popcount_compl t x hx; omega

lemma popcount_ones (j : ℕ) : popcount (2 ^ j - 1) = j := by
  have := popcount_compl j 0 (Nat.two_pow_pos j)
  simpa [popcount_zero] using this

lemma popcount_pos {n : ℕ} (hn : 0 < n) : 1 ≤ popcount n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    have e : popcount n = popcount (n / 2) + n % 2 := by
      conv_lhs => rw [show n = 2 * (n / 2) + n % 2 by omega]
      exact popcount_two_mul_add _ _ (by omega)
    rcases Nat.mod_two_eq_zero_or_one n with h | h
    · have := ih (n / 2) (by omega) (by omega); omega
    · omega

/-- The count pair `(j, 2j)`: `h_j = 1 + 4 + ... + 4^(j-1)` has `j` ones and
`3 h_j = 4^j - 1` has `2j` ones. -/
def hAlt : ℕ → ℕ
  | 0 => 0
  | j + 1 => 4 * hAlt j + 1

lemma popcount_hAlt (j : ℕ) : popcount (hAlt j) = j ∧ popcount (3 * hAlt j) = 2 * j := by
  induction j with
  | zero => simp [hAlt, popcount_zero]
  | succ j ih =>
    obtain ⟨h1, h2⟩ := ih
    constructor
    · have : hAlt (j + 1) = 2 * (2 * hAlt j) + 1 := by simp [hAlt]; ring
      rw [this, popcount_two_mul_add_one, popcount_two_mul, h1]
    · have : 3 * hAlt (j + 1) = 2 * (2 * (3 * hAlt j) + 1) + 1 := by simp [hAlt]; ring
      rw [this, popcount_two_mul_add_one, popcount_two_mul_add_one, h2]
      ring

lemma popcount_5 : popcount 5 = 2 ∧ popcount 15 = 4 := by decide +kernel
lemma popcount_23 : popcount 23 = 4 ∧ popcount 69 = 3 := by decide +kernel
lemma popcount_11 : popcount 11 = 3 ∧ popcount 33 = 2 := by decide +kernel

/-! ## Logarithms and shortcut edges -/

lemma log_concat (m w j : ℕ) (hm : 1 ≤ m) (hw : w < 2 ^ j) :
    Nat.log 2 (m * 2 ^ j + w) = Nat.log 2 m + j := by
  have h1 : 2 ^ Nat.log 2 m ≤ m := Nat.pow_log_le_self 2 (by omega)
  have h2 : m < 2 ^ (Nat.log 2 m + 1) := Nat.lt_pow_succ_log_self (by norm_num) m
  refine (Nat.log_eq_iff (Or.inr ⟨by norm_num, by positivity⟩)).2 ⟨?_, ?_⟩
  · calc 2 ^ (Nat.log 2 m + j) = 2 ^ Nat.log 2 m * 2 ^ j := pow_add _ _ _
      _ ≤ m * 2 ^ j := Nat.mul_le_mul_right _ h1
      _ ≤ m * 2 ^ j + w := Nat.le_add_right _ _
  · calc m * 2 ^ j + w < m * 2 ^ j + 2 ^ j := by omega
      _ = (m + 1) * 2 ^ j := by ring
      _ ≤ 2 ^ (Nat.log 2 m + 1) * 2 ^ j := Nat.mul_le_mul_right _ h2
      _ = 2 ^ (Nat.log 2 m + j + 1) := by rw [← pow_add]; congr 1; omega

lemma log_two_pow_sub_one (r : ℕ) : Nat.log 2 (2 ^ (r + 1) - 1) = r := by
  have : 1 ≤ 2 ^ r := Nat.one_le_two_pow
  refine (Nat.log_eq_iff (Or.inr ⟨by norm_num, by rw [pow_succ]; omega⟩)).2 ⟨?_, ?_⟩ <;>
    rw [pow_succ] <;> omega

lemma log_three_two_pow_sub_one (r : ℕ) : Nat.log 2 (3 * 2 ^ r - 1) = r + 1 := by
  have : 1 ≤ 2 ^ r := Nat.one_le_two_pow
  refine (Nat.log_eq_iff (Or.inr ⟨by norm_num, by omega⟩)).2 ⟨?_, ?_⟩ <;>
    rw [pow_succ] <;> omega

lemma log_two_mul {m : ℕ} (hm : 1 ≤ m) : Nat.log 2 (2 * m) = Nat.log 2 m + 1 := by
  rw [mul_comm]; exact Nat.log_mul_base (by norm_num) (by omega)

lemma collatzT_two_mul (m : ℕ) : collatzT (2 * m) = m := by
  rw [collatzT_of_even (by omega)]; omega

lemma collatzT_two_mul_add_one (m : ℕ) : collatzT (2 * m + 1) = 3 * m + 2 := by
  rw [collatzT_of_odd (by omega)]; omega

/-! ## The state of a number written as a prefix and a word -/

section Words

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

lemma pow_succ_apply (F : E →ₗ[ℝ] E) (a : ℕ) (x : E) : (F ^ (a + 1)) x = (F ^ a) (F x) := by
  rw [pow_succ]; rfl

/-- A prefix followed by `r` ones adds `r v`. -/
lemma z_ones {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (m : ℕ) (hm : 1 ≤ m) (r : ℕ) :
    z (m * 2 ^ r + (2 ^ r - 1)) = z m + (r : ℝ) • v := by
  induction r with
  | zero => simp
  | succ r ih =>
    have hP : 1 ≤ 2 ^ r := Nat.one_le_two_pow
    have e : m * 2 ^ (r + 1) + (2 ^ (r + 1) - 1) = 2 * (m * 2 ^ r + (2 ^ r - 1)) + 1 := by
      have h2 : 2 ^ (r + 1) = 2 * 2 ^ r := by ring
      have h3 : m * 2 ^ (r + 1) = 2 * (m * 2 ^ r) := by ring
      omega
    have hpos : 1 ≤ m * 2 ^ r + (2 ^ r - 1) := by nlinarith
    rw [e, (hz.2 _ hpos).2, ih]
    push_cast; module

/-- A prefix `m` followed by a word `w` of length `k` has state
`F^(k - popcount w) (z m) + τ`, `τ` independent of `m`. -/
lemma z_concat {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (k : ℕ) :
    ∀ w : ℕ, w < 2 ^ k → ∃ τ : E, ∀ m : ℕ, 1 ≤ m →
      z (m * 2 ^ k + w) = (F ^ (k - popcount w)) (z m) + τ := by
  induction k with
  | zero =>
    intro w hw
    have : w = 0 := by simpa using hw
    subst this
    exact ⟨0, fun m _ => by simp [popcount_zero]⟩
  | succ k ih =>
    intro w hw
    have hP : 0 < 2 ^ k := Nat.two_pow_pos k
    have hw' : w % 2 ^ k < 2 ^ k := Nat.mod_lt _ hP
    have hb : w / 2 ^ k < 2 := by
      rw [Nat.div_lt_iff_lt_mul hP]; rw [pow_succ] at hw; omega
    obtain ⟨τ', hτ'⟩ := ih (w % 2 ^ k) hw'
    have hweq : w = (w / 2 ^ k) * 2 ^ k + w % 2 ^ k := by
      have := Nat.div_add_mod w (2 ^ k); rw [Nat.mul_comm] at this; omega
    generalize w / 2 ^ k = b at hb hweq
    generalize w % 2 ^ k = w' at hw' hweq hτ'
    subst hweq
    have hpc : popcount (b * 2 ^ k + w') = b + popcount w' := by
      rw [popcount_concat b k w' hw']
      rcases (by omega : b = 0 ∨ b = 1) with h0 | h1
      · rw [h0]; simp [popcount_zero]
      · rw [h1]; simp [popcount]
    have hle := popcount_le hw'
    rcases (by omega : b = 0 ∨ b = 1) with h0 | h1
    · subst h0
      refine ⟨(F ^ (k - popcount w')) c + τ', fun m hm => ?_⟩
      have e : m * 2 ^ (k + 1) + (0 * 2 ^ k + w') = (2 * m) * 2 ^ k + w' := by
        have : m * 2 ^ (k + 1) = 2 * m * 2 ^ k := by ring
        omega
      rw [e, hτ' _ (by omega), (hz.2 m hm).1, map_add, hpc,
        show k + 1 - (0 + popcount w') = (k - popcount w') + 1 by omega, pow_succ_apply]
      abel
    · subst h1
      refine ⟨(F ^ (k - popcount w')) v + τ', fun m hm => ?_⟩
      have e : m * 2 ^ (k + 1) + (1 * 2 ^ k + w') = (2 * m + 1) * 2 ^ k + w' := by ring
      rw [e, hτ' _ (by omega), (hz.2 m hm).2, map_add, hpc,
        show k + 1 - (1 + popcount w') = k - popcount w' by omega]
      abel

end Words

/-! ## Leading coefficients of polynomial inequalities -/

lemma lin_nonneg {B C : ℝ} {N0 : ℕ} (h : ∀ N : ℕ, N0 ≤ N → 0 ≤ B * N + C) : 0 ≤ B := by
  by_contra hB
  replace hB := not_le.mp hB
  obtain ⟨N, hN⟩ := exists_nat_gt (max (N0 : ℝ) (C / -B))
  have h1 : (N0 : ℝ) < N := lt_of_le_of_lt (le_max_left _ _) hN
  have h2 : C / -B < N := lt_of_le_of_lt (le_max_right _ _) hN
  rw [div_lt_iff₀ (by linarith)] at h2
  have := h N (by exact_mod_cast h1.le)
  nlinarith

lemma quad_nonneg {A B C : ℝ} {N0 : ℕ} (h : ∀ N : ℕ, N0 ≤ N → 0 ≤ A * N ^ 2 + B * N + C) :
    0 ≤ A := by
  by_contra hA
  replace hA := not_le.mp hA
  obtain ⟨N, hN⟩ := exists_nat_gt (max (max (N0 : ℝ) 1) ((|B| + |C|) / -A))
  have h1 : (N0 : ℝ) < N := lt_of_le_of_lt (le_trans (le_max_left _ _) (le_max_left _ _)) hN
  have h0 : (1 : ℝ) < N := lt_of_le_of_lt (le_trans (le_max_right _ _) (le_max_left _ _)) hN
  have h2 : (|B| + |C|) / -A < N := lt_of_le_of_lt (le_max_right _ _) hN
  rw [div_lt_iff₀ (by linarith)] at h2
  have := h N (by exact_mod_cast h1.le)
  have hB : B * N ≤ |B| * N := mul_le_mul_of_nonneg_right (le_abs_self B) (by linarith)
  have hC : C ≤ |C| * N := by
    have := le_abs_self C
    nlinarith [abs_nonneg C]
  nlinarith [abs_nonneg B, abs_nonneg C]

section Analysis

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

lemma nsq (Q P : E) (t : ℝ) :
    ‖Q + t • P‖ ^ 2 = ‖Q‖ ^ 2 + 2 * t * ⟪Q, P⟫ + t ^ 2 * ‖P‖ ^ 2 := by
  rw [norm_add_sq_real, norm_smul, real_inner_smul_right, mul_pow, Real.norm_eq_abs, sq_abs]
  ring

end Analysis

/-! ## The two long-tail families -/

section Families

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- `2^N - (h+1)` written as the prefix `2^r - 1` followed by a word of length `t`. -/
def mseq (h t r : ℕ) : ℕ := (2 ^ r - 1) * 2 ^ t + (2 ^ t - (h + 1))

lemma family {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (h t : ℕ) (ht : 3 * h + 1 ≤ 2 ^ t) :
    ∃ Q1 Q3 : E, ∀ r : ℕ, 1 ≤ r →
      1 ≤ mseq h t r ∧ z (mseq h t r) = Q1 + (r : ℝ) • (F ^ popcount h) v ∧
      z (3 * mseq h t r + 2) = Q3 + (r : ℝ) • (F ^ popcount (3 * h)) v ∧
      Nat.log 2 (mseq h t r) = (r - 1) + t ∧
      Nat.log 2 (3 * mseq h t r + 2) = r + 1 + t := by
  have hP : 3 * h + 1 ≤ 2 ^ t := ht
  obtain ⟨τ1, hτ1⟩ := z_concat hz t (2 ^ t - (h + 1)) (by omega)
  obtain ⟨τ3, hτ3⟩ := z_concat hz t (2 ^ t - (3 * h + 1)) (by omega)
  have hc1 : t - popcount (2 ^ t - (h + 1)) = popcount h := by
    have := popcount_compl t h (by omega)
    rw [show 2 ^ t - (h + 1) = 2 ^ t - 1 - h by omega]; omega
  have hc3 : t - popcount (2 ^ t - (3 * h + 1)) = popcount (3 * h) := by
    have := popcount_compl t (3 * h) (by omega)
    rw [show 2 ^ t - (3 * h + 1) = 2 ^ t - 1 - 3 * h by omega]; omega
  refine ⟨(F ^ popcount h) s + τ1 - (F ^ popcount h) v, (F ^ popcount (3 * h)) (F s + c) + τ3,
    fun r hr => ?_⟩
  obtain ⟨r', rfl⟩ : ∃ r', r = r' + 1 := ⟨r - 1, by omega⟩
  have hR : 1 ≤ 2 ^ r' := Nat.one_le_two_pow
  have hR' : 2 ^ (r' + 1) = 2 * 2 ^ r' := by ring
  have hm0 : 1 ≤ 2 ^ (r' + 1) - 1 := by omega
  have hz0 : z (2 ^ (r' + 1) - 1) = s + (r' : ℝ) • v := by
    have := z_ones hz 1 le_rfl r'
    rw [show 2 ^ (r' + 1) - 1 = 1 * 2 ^ r' + (2 ^ r' - 1) by omega, this, hz.1]
  have hm3 : 2 * 2 ^ (r' + 1) + (2 ^ (r' + 1) - 1) = 3 * 2 ^ (r' + 1) - 1 := by omega
  have h3e : 3 * mseq h t (r' + 1) + 2 =
      (2 * 2 ^ (r' + 1) + (2 ^ (r' + 1) - 1)) * 2 ^ t + (2 ^ t - (3 * h + 1)) := by
    have e2 : 2 * 2 ^ (r' + 1) + (2 ^ (r' + 1) - 1) = 3 * (2 ^ (r' + 1) - 1) + 2 := by omega
    rw [e2]; unfold mseq
    have e3 : (3 * (2 ^ (r' + 1) - 1) + 2) * 2 ^ t
        = 3 * ((2 ^ (r' + 1) - 1) * 2 ^ t) + 2 * 2 ^ t := by ring
    rw [e3]; omega
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · unfold mseq
    have : 1 * 2 ^ t ≤ (2 ^ (r' + 1) - 1) * 2 ^ t := Nat.mul_le_mul_right _ hm0
    have : 0 < 2 ^ t := Nat.two_pow_pos t
    omega
  · unfold mseq
    rw [hτ1 _ hm0, hc1, hz0, map_add, map_smul]
    push_cast; module
  · rw [h3e, hτ3 _ (by omega), hc3, hm3]
    have h2 : z (2 * 2 ^ (r' + 1) + (2 ^ (r' + 1) - 1)) = (F s + c) + ((r' + 1 : ℕ) : ℝ) • v := by
      have := z_ones hz 2 (by norm_num) (r' + 1)
      rw [this, (hz.2 1 le_rfl).1, hz.1]
    rw [hm3] at h2
    rw [h2, map_add, map_smul]; abel
  · unfold mseq
    rw [log_concat _ _ _ hm0 (by omega), log_two_pow_sub_one]; simp
  · rw [h3e, log_concat _ _ _ (by omega) (by omega), hm3, log_three_two_pow_sub_one]

lemma z_two_pow_sub_one {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (N : ℕ) :
    z (2 ^ (N + 1) - 1) = s + (N : ℝ) • v := by
  have hR : 1 ≤ 2 ^ N := Nat.one_le_two_pow
  have hR' : 2 ^ (N + 1) = 2 * 2 ^ N := by ring
  have := z_ones hz 1 le_rfl N
  rw [show 2 ^ (N + 1) - 1 = 1 * 2 ^ N + (2 ^ N - 1) by omega, this, hz.1]

/-- (TC): the tail inequality from the numbers `m` followed by ones. -/
lemma tc_weak {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (hw : WeakOnShortcutEdges z)
    (m : ℕ) (hm : 1 ≤ m) : ⟪v, z (3 * m + 2) - z m⟫ ≤ ‖v‖ ^ 2 := by
  have key : ∀ k : ℕ, 0 ≤ (2 * ⟪z m, v⟫ - 2 * ⟪z (3 * m + 2), v⟫ + 2 * ‖v‖ ^ 2) * (k : ℝ) +
      ((Nat.log 2 m : ℝ) + 1 + ‖z m‖ ^ 2 + 2 * ⟪z m, v⟫ + ‖v‖ ^ 2
        - (Nat.log 2 (3 * m + 2) : ℝ) - ‖z (3 * m + 2)‖ ^ 2) := by
    intro k
    have hP : 1 ≤ 2 ^ k := Nat.one_le_two_pow
    have h2 : 2 ^ (k + 1) = 2 * 2 ^ k := by ring
    have e3 : (3 * m + 2) * 2 ^ k = 3 * (m * 2 ^ k) + 2 * 2 ^ k := by ring
    have e4 : m * 2 ^ (k + 1) = 2 * (m * 2 ^ k) := by ring
    have e5 : 1 * 2 ^ k ≤ m * 2 ^ k := Nat.mul_le_mul_right _ hm
    have hn : collatzT (m * 2 ^ (k + 1) + (2 ^ (k + 1) - 1)) = (3 * m + 2) * 2 ^ k + (2 ^ k - 1) := by
      rw [collatzT_of_odd (by omega)]; omega
    have hweak := hw (m * 2 ^ (k + 1) + (2 ^ (k + 1) - 1)) (by omega)
    unfold readout at hweak
    rw [hn, log_concat m (2 ^ (k + 1) - 1) (k + 1) hm (by omega),
      log_concat (3 * m + 2) (2 ^ k - 1) k (by omega) (by omega),
      z_ones hz (3 * m + 2) (by omega) k, z_ones hz m hm (k + 1)] at hweak
    push_cast at hweak
    rw [nsq, nsq] at hweak
    nlinarith
  have := lin_nonneg (N0 := 0) (fun N _ => key N)
  rw [inner_sub_right, real_inner_comm (z (3 * m + 2)) v, real_inner_comm (z m) v]
  linarith

/-- Even weakness on `(2^(N+1)-1) 2^(j+1)` gives `a_j ≤ a_(j+1)`. -/
lemma a_mono {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (hw : WeakOnShortcutEdges z) (j : ℕ) :
    ‖(F ^ j) v‖ ^ 2 ≤ ‖(F ^ (j + 1)) v‖ ^ 2 := by
  obtain ⟨τ0, h0⟩ := z_concat hz j 0 (Nat.two_pow_pos j)
  obtain ⟨τ1, h1⟩ := z_concat hz (j + 1) 0 (Nat.two_pow_pos _)
  have key : ∀ N : ℕ, 0 ≤ (‖(F ^ (j + 1)) v‖ ^ 2 - ‖(F ^ j) v‖ ^ 2) * (N : ℝ) ^ 2 +
      (2 * ⟪(F ^ (j + 1)) s + τ1, (F ^ (j + 1)) v⟫ - 2 * ⟪(F ^ j) s + τ0, (F ^ j) v⟫) * (N : ℝ) +
      (‖(F ^ (j + 1)) s + τ1‖ ^ 2 - ‖(F ^ j) s + τ0‖ ^ 2 + 1) := by
    intro N
    have hR : 1 ≤ 2 ^ N := Nat.one_le_two_pow
    have hR' : 2 ^ (N + 1) = 2 * 2 ^ N := by ring
    have hm1 : 1 ≤ 2 ^ (N + 1) - 1 := by omega
    have hj : 2 ^ (j + 1) = 2 * 2 ^ j := by ring
    have hP : 1 ≤ 2 ^ j := Nat.one_le_two_pow
    have e4 : (2 ^ (N + 1) - 1) * 2 ^ (j + 1) = 2 * ((2 ^ (N + 1) - 1) * 2 ^ j) := by ring
    have e5 : 1 * 2 ^ j ≤ (2 ^ (N + 1) - 1) * 2 ^ j := Nat.mul_le_mul_right _ hm1
    have hn : collatzT ((2 ^ (N + 1) - 1) * 2 ^ (j + 1) + 0) = (2 ^ (N + 1) - 1) * 2 ^ j + 0 := by
      rw [collatzT_of_even (by omega)]; omega
    have hweak := hw ((2 ^ (N + 1) - 1) * 2 ^ (j + 1) + 0) (by omega)
    unfold readout at hweak
    rw [hn, log_concat _ 0 (j + 1) hm1 (by omega), log_concat _ 0 j hm1 (by omega),
      h0 _ hm1, h1 _ hm1, z_two_pow_sub_one hz N, popcount_zero, Nat.sub_zero, Nat.sub_zero,
      map_add, map_add, map_smul, map_smul] at hweak
    rw [show (F ^ j) s + (N : ℝ) • (F ^ j) v + τ0 = ((F ^ j) s + τ0) + (N : ℝ) • (F ^ j) v by abel,
      show (F ^ (j + 1)) s + (N : ℝ) • (F ^ (j + 1)) v + τ1
        = ((F ^ (j + 1)) s + τ1) + (N : ℝ) • (F ^ (j + 1)) v by abel, nsq, nsq] at hweak
    push_cast at hweak
    nlinarith
  exact sub_nonneg.mp (quad_nonneg (N0 := 0) (fun N _ => key N))

lemma family_ineq {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (hw : WeakOnShortcutEdges z) (h : ℕ) :
    ‖(F ^ popcount (3 * h)) v‖ ^ 2 ≤ ‖(F ^ popcount h) v‖ ^ 2 ∧
      ⟪v, (F ^ popcount (3 * h)) v⟫ ≤ ⟪v, (F ^ popcount h) v⟫ := by
  obtain ⟨t, ht⟩ : ∃ t, 3 * h + 1 ≤ 2 ^ t := ⟨3 * h + 1, (Nat.lt_two_pow_self).le⟩
  obtain ⟨Q1, Q3, hf⟩ := family hz h t ht
  constructor
  · have key : ∀ r : ℕ, 1 ≤ r →
        0 ≤ (‖(F ^ popcount h) v‖ ^ 2 - ‖(F ^ popcount (3 * h)) v‖ ^ 2) * (r : ℝ) ^ 2 +
          (2 * ⟪Q1 + v, (F ^ popcount h) v⟫ - 2 * ⟪Q3, (F ^ popcount (3 * h)) v⟫) * (r : ℝ) +
          (‖Q1 + v‖ ^ 2 - ‖Q3‖ ^ 2 - 1) := by
      intro r hr
      obtain ⟨hm, hz1, hz3, hl1, hl3⟩ := hf r hr
      have hweak := hw (2 * mseq h t r + 1) (by omega)
      unfold readout at hweak
      rw [collatzT_two_mul_add_one, hl3, hz3, (hz.2 _ hm).2, hz1] at hweak
      beta_reduce at hweak
      rw [show 2 * mseq h t r + 1 = mseq h t r * 2 ^ 1 + 1 by ring,
        log_concat _ 1 1 hm (by norm_num), hl1,
        show Q1 + (r : ℝ) • (F ^ popcount h) v + v = (Q1 + v) + (r : ℝ) • (F ^ popcount h) v by abel,
        nsq, nsq] at hweak
      have hr1 : ((r - 1 : ℕ) : ℝ) = (r : ℝ) - 1 := by rw [Nat.cast_sub hr]; simp
      push_cast at hweak
      rw [hr1] at hweak
      nlinarith
    have := quad_nonneg (N0 := 1) (fun N hN => key N hN)
    linarith
  · have key : ∀ r : ℕ, 1 ≤ r →
        0 ≤ (⟪v, (F ^ popcount h) v⟫ - ⟪v, (F ^ popcount (3 * h)) v⟫) * (r : ℝ) +
          (‖v‖ ^ 2 - ⟪v, Q3⟫ + ⟪v, Q1⟫) := by
      intro r hr
      obtain ⟨hm, hz1, hz3, -, -⟩ := hf r hr
      have := tc_weak hz hw (mseq h t r) hm
      rw [hz1, hz3, inner_sub_right, inner_add_right, inner_add_right, real_inner_smul_right,
        real_inner_smul_right] at this
      linarith
    have := lin_nonneg (N0 := 1) (fun N hN => key N hN)
    linarith

lemma weak_longTail {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (hw : WeakOnShortcutEdges z) :
    LongTailLeading F v z :=
  ⟨fun m hm => tc_weak hz hw m hm, a_mono hz hw, fun h => (family_ineq hz hw h).1,
    fun h => (family_ineq hz hw h).2⟩

end Families

/-! ## Constancy of `a_j` and `b_j` -/

lemma a_step (a : ℕ → ℝ) (hmono : ∀ j, a j ≤ a (j + 1))
    (hpc : ∀ h, a (popcount (3 * h)) ≤ a (popcount h)) : ∀ j, 1 ≤ j → a (j + 1) = a j := by
  have hM : Monotone a := monotone_nat_of_le_succ hmono
  intro j hj
  have h1 := hpc (hAlt j)
  rw [(popcount_hAlt j).1, (popcount_hAlt j).2] at h1
  exact le_antisymm (le_trans (hM (by omega : j + 1 ≤ 2 * j)) h1) (hmono j)

lemma popcount_shift (h j : ℕ) (hj : 2 ≤ j) :
    popcount (h * 2 ^ (j + 3) + (2 ^ j - 1)) = popcount h + j ∧
      popcount (3 * (h * 2 ^ (j + 3) + (2 ^ j - 1))) = popcount (3 * h) + j := by
  have hP : 4 ≤ 2 ^ j := by
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) hj
  have h8 : 2 ^ (j + 3) = 8 * 2 ^ j := by ring
  have h2 : 2 ^ (j + 1) = 2 * 2 ^ j := by ring
  constructor
  · rw [popcount_concat _ _ _ (by omega), popcount_ones]
  · have e : 3 * (h * 2 ^ (j + 3) + (2 ^ j - 1)) = (3 * h) * 2 ^ (j + 3) + (3 * (2 ^ j - 1)) := by
      ring
    have e2 : 3 * (2 ^ j - 1) = 1 * 2 ^ (j + 1) + (2 ^ j - 1 - 2) := by omega
    have e3 : popcount (3 * (2 ^ j - 1)) = j := by
      rw [e2, popcount_concat _ _ _ (by omega)]
      have := popcount_compl j 2 (by omega)
      have h2' : popcount 2 = 1 := by decide +kernel
      have h1' : popcount 1 = 1 := by decide +kernel
      omega
    rw [e, popcount_concat _ _ _ (by omega), e3]

lemma b_step (b : ℕ → ℝ) (hpc : ∀ h, b (popcount (3 * h)) ≤ b (popcount h)) :
    ∀ j, 2 ≤ j → b (j + 1) = b j := by
  have p5 := hpc 5
  have p23 := hpc 23
  have p11 := hpc 11
  rw [popcount_5.1, show 3 * 5 = 15 by norm_num, popcount_5.2] at p5
  rw [popcount_23.1, show 3 * 23 = 69 by norm_num, popcount_23.2] at p23
  rw [popcount_11.1, show 3 * 11 = 33 by norm_num, popcount_11.2] at p11
  intro i hi
  by_cases hi4 : i < 4
  · interval_cases i
    · exact le_antisymm (by linarith) (by linarith)
    · exact le_antisymm (by linarith) (by linarith)
  · obtain ⟨j, rfl⟩ : ∃ j, i = j + 2 := ⟨i - 2, by omega⟩
    have hj : 2 ≤ j := by omega
    have q5 := hpc (5 * 2 ^ (j + 3) + (2 ^ j - 1))
    have q23 := hpc (23 * 2 ^ (j + 3) + (2 ^ j - 1))
    have q11 := hpc (11 * 2 ^ (j + 3) + (2 ^ j - 1))
    rw [(popcount_shift 5 j hj).1, (popcount_shift 5 j hj).2, show 3 * 5 = 15 by norm_num,
      popcount_5.1, popcount_5.2] at q5
    rw [(popcount_shift 23 j hj).1, (popcount_shift 23 j hj).2, show 3 * 23 = 69 by norm_num,
      popcount_23.1, popcount_23.2] at q23
    rw [(popcount_shift 11 j hj).1, (popcount_shift 11 j hj).2, show 3 * 11 = 33 by norm_num,
      popcount_11.1, popcount_11.2] at q11
    have e1 : 2 + j = j + 2 := by ring
    have e2 : 4 + j = j + 4 := by ring
    have e3 : 3 + j = j + 3 := by ring
    rw [e1, e2] at q5
    rw [e2, e3] at q23
    rw [e3, e1] at q11
    exact le_antisymm (by linarith) (by linarith)

/-! ## The recurrence runs backward under injectivity -/

section Back

variable {V : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

lemma back_zero (T : V →ₗ[ℝ] V) (hT : Function.Injective T) (l : V →ₗ[ℝ] ℝ) (y : V)
    (h : ∀ i, 1 ≤ i → l ((T ^ i) y) = 0) : l y = 0 := by
  let U : Submodule ℝ V := ⨅ i : ℕ, LinearMap.ker (l ∘ₗ (T ^ (i + 1)))
  have hmem : ∀ x, x ∈ U ↔ ∀ i, 1 ≤ i → l ((T ^ i) x) = 0 := by
    intro x
    simp only [U, Submodule.mem_iInf, LinearMap.mem_ker, LinearMap.comp_apply]
    constructor
    · intro hx i hi
      obtain ⟨i', rfl⟩ : ∃ i', i = i' + 1 := ⟨i - 1, by omega⟩
      exact hx i'
    · intro hx i
      exact hx (i + 1) (by omega)
  have hmaps : ∀ x ∈ U, T x ∈ U := by
    intro x hx
    rw [hmem] at hx ⊢
    intro i hi
    have := hx (i + 1) (by omega)
    rwa [pow_succ, Module.End.mul_apply] at this
  let T' : U →ₗ[ℝ] U := T.restrict hmaps
  have hinj : Function.Injective T' := by
    intro a b hab
    apply Subtype.ext
    apply hT
    exact congrArg Subtype.val hab
  have hsurj := LinearMap.injective_iff_surjective.mp hinj
  obtain ⟨⟨y', hy'⟩, e⟩ := hsurj ⟨y, (hmem y).2 h⟩
  have hTy : T y' = y := congrArg Subtype.val e
  have := (hmem y').1 hy' 1 le_rfl
  rw [pow_one] at this
  rwa [hTy] at this

lemma back_all (T : V →ₗ[ℝ] V) (hT : Function.Injective T) (l : V →ₗ[ℝ] ℝ) (x : V) (j0 : ℕ)
    (h : ∀ j, j0 ≤ j → l ((T ^ (j + 1)) x) = l ((T ^ j) x)) :
    ∀ j, l ((T ^ (j + 1)) x) = l ((T ^ j) x) := by
  have he : ∀ j, l ((T ^ j) (T x - x)) = l ((T ^ (j + 1)) x) - l ((T ^ j) x) := by
    intro j
    rw [map_sub, map_sub, pow_succ, Module.End.mul_apply]
  have h0 : ∀ j, j0 ≤ j → l ((T ^ j) (T x - x)) = 0 := by
    intro j hj; rw [he, h j hj, sub_self]
  have step : ∀ j, (∀ i, j + 1 ≤ i → l ((T ^ i) (T x - x)) = 0) → l ((T ^ j) (T x - x)) = 0 := by
    intro j hj
    have := back_zero T hT (l ∘ₗ (T ^ j)) (T x - x) (fun i hi => by
      rw [LinearMap.comp_apply, ← Module.End.mul_apply, ← pow_add]
      exact hj (j + i) (by omega))
    simpa using this
  have all : ∀ d j, j0 ≤ j + d → l ((T ^ j) (T x - x)) = 0 := by
    intro d
    induction d with
    | zero => intro j hj; exact h0 j (by omega)
    | succ d ih =>
      intro j hj
      apply step
      intro i hi
      exact ih i (by omega)
  intro j
  have := all j0 j (by omega)
  rw [he] at this
  linarith

end Back

section BackK

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]

omit [FiniteDimensional ℝ E] in
lemma mem_driftSpace_self (F : E →ₗ[ℝ] E) (v : E) : v ∈ driftSpace F v :=
  Submodule.subset_span ⟨0, by simp⟩

/-- Restriction of `F` to the drift space. -/
noncomputable def driftMap (F : E →ₗ[ℝ] E) (v : E)
    (hbij : Set.BijOn F (driftSpace F v : Set E) (driftSpace F v : Set E)) :
    driftSpace F v →ₗ[ℝ] driftSpace F v :=
  F.restrict (fun _ hx => hbij.mapsTo hx)

omit [FiniteDimensional ℝ E] in
lemma driftMap_pow_coe (F : E →ₗ[ℝ] E) (v : E)
    (hbij : Set.BijOn F (driftSpace F v : Set E) (driftSpace F v : Set E)) (j : ℕ)
    (x : driftSpace F v) : (((driftMap F v hbij) ^ j) x : E) = (F ^ j) (x : E) := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ', Module.End.mul_apply, pow_succ', Module.End.mul_apply, ← ih]
    rfl

omit [FiniteDimensional ℝ E] in
lemma driftMap_injective (F : E →ₗ[ℝ] E) (v : E)
    (hbij : Set.BijOn F (driftSpace F v : Set E) (driftSpace F v : Set E)) :
    Function.Injective (driftMap F v hbij) := by
  intro a b hab
  apply Subtype.ext
  exact hbij.injOn a.2 b.2 (congrArg Subtype.val hab)

omit [FiniteDimensional ℝ E] in
lemma driftMap_surjective (F : E →ₗ[ℝ] E) (v : E)
    (hbij : Set.BijOn F (driftSpace F v : Set E) (driftSpace F v : Set E)) :
    Function.Surjective (driftMap F v hbij) := by
  intro y
  obtain ⟨x, hx, e⟩ := hbij.surjOn y.2
  exact ⟨⟨x, hx⟩, Subtype.ext e⟩

lemma b_back (F : E →ₗ[ℝ] E) (v : E)
    (hbij : Set.BijOn F (driftSpace F v : Set E) (driftSpace F v : Set E)) (j0 : ℕ)
    (h : ∀ j, j0 ≤ j → ⟪v, (F ^ (j + 1)) v⟫ = ⟪v, (F ^ j) v⟫) :
    ⟪v, F v⟫ = ⟪v, v⟫ := by
  let x0 : driftSpace F v := ⟨v, mem_driftSpace_self F v⟩
  let l : driftSpace F v →ₗ[ℝ] ℝ := (innerₗ E v).comp (driftSpace F v).subtype
  have hl : ∀ j, l (((driftMap F v hbij) ^ j) x0) = ⟪v, (F ^ j) v⟫ := by
    intro j
    simp only [l, LinearMap.comp_apply, Submodule.subtype_apply, innerₗ_apply_apply]
    rw [driftMap_pow_coe]
  have := back_all (driftMap F v hbij) (driftMap_injective F v hbij) l x0 j0
    (fun j hj => by rw [hl, hl]; exact h j hj) 0
  rw [hl, hl] at this
  simpa using this

lemma a_back (F : E →ₗ[ℝ] E) (v : E)
    (hbij : Set.BijOn F (driftSpace F v : Set E) (driftSpace F v : Set E)) (j0 : ℕ)
    (h : ∀ j, j0 ≤ j → ‖(F ^ (j + 1)) v‖ ^ 2 = ‖(F ^ j) v‖ ^ 2) :
    ‖F v‖ ^ 2 = ‖v‖ ^ 2 := by
  let K := driftSpace F v
  let Fk := driftMap F v hbij
  let x0 : K := ⟨v, mem_driftSpace_self F v⟩
  let B0 : K →ₗ[ℝ] K →ₗ[ℝ] ℝ := (innerₗ E).compl₁₂ K.subtype K.subtype
  let Φ : (K →ₗ[ℝ] K →ₗ[ℝ] ℝ) →ₗ[ℝ] (K →ₗ[ℝ] K →ₗ[ℝ] ℝ) :=
    { toFun := fun B => B.compl₁₂ Fk Fk
      map_add' := by intro B B'; ext x y; simp
      map_smul' := by intro r B; ext x y; simp }
  have hΦ : ∀ B x y, (Φ B) x y = B (Fk x) (Fk y) := fun B x y => rfl
  have hinj : Function.Injective Φ := by
    rw [injective_iff_map_eq_zero]
    intro B hB
    ext x y
    obtain ⟨x', rfl⟩ := driftMap_surjective F v hbij x
    obtain ⟨y', rfl⟩ := driftMap_surjective F v hbij y
    have := LinearMap.congr_fun₂ hB x' y'
    simpa [hΦ] using this
  have hpow : ∀ j (x y : K), ((Φ ^ j) B0) x y = B0 ((Fk ^ j) x) ((Fk ^ j) y) := by
    intro j
    induction j with
    | zero => intro x y; simp
    | succ j ih =>
      intro x y
      rw [pow_succ', Module.End.mul_apply, hΦ, ih, pow_succ, Module.End.mul_apply,
        Module.End.mul_apply]
  let l : (K →ₗ[ℝ] K →ₗ[ℝ] ℝ) →ₗ[ℝ] ℝ :=
    { toFun := fun B => B x0 x0
      map_add' := by intro B B'; simp
      map_smul' := by intro r B; simp }
  have hl : ∀ j, l ((Φ ^ j) B0) = ‖(F ^ j) v‖ ^ 2 := by
    intro j
    show ((Φ ^ j) B0) x0 x0 = _
    rw [hpow]
    simp only [B0, LinearMap.compl₁₂_apply, Submodule.subtype_apply, innerₗ_apply_apply,
      real_inner_self_eq_norm_sq]
    rw [show (((Fk ^ j) x0 : K) : E) = (F ^ j) v from driftMap_pow_coe F v hbij j x0]
  have := back_all Φ hinj l B0 j0 (fun j hj => by rw [hl, hl]; exact h j hj) 0
  rw [hl, hl] at this
  simpa using this

end BackK

/-! ## Invertible drift: `F v = v`, then a positive cycle -/

section Drift

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]

lemma drift_fixed {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (hw : WeakOnShortcutEdges z)
    (hbij : Set.BijOn F (driftSpace F v : Set E) (driftSpace F v : Set E)) : F v = v := by
  obtain ⟨-, hmono, hpa, hpb⟩ := weak_longTail hz hw
  have ha := a_step (fun j => ‖(F ^ j) v‖ ^ 2) hmono hpa
  have hb := b_step (fun j => ⟪v, (F ^ j) v⟫) hpb
  have h1 := a_back F v hbij 1 (fun j hj => ha j hj)
  have h2 := b_back F v hbij 2 (fun j hj => hb j hj)
  have h3 : ‖F v - v‖ ^ 2 = 0 := by
    rw [norm_sub_sq_real, h1, real_inner_comm, h2, real_inner_self_eq_norm_sq]; ring
  have := pow_eq_zero_iff (two_ne_zero) |>.1 h3
  exact sub_eq_zero.mp (norm_eq_zero.mp this)

omit [FiniteDimensional ℝ E] in
/-- With `F v = v`, the even edges give `⟨v, z m⟩ ≤ ⟨v, F z m + c⟩`. -/
lemma even_cmp {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (hw : WeakOnShortcutEdges z) (hFv : F v = v)
    (m : ℕ) (hm : 1 ≤ m) : ⟪v, z m⟫ ≤ ⟪v, F (z m) + c⟫ := by
  have key : ∀ k : ℕ, 0 ≤ (2 * ⟪F (z m) + c, v⟫ - 2 * ⟪z m, v⟫) * (k : ℝ) +
      (‖F (z m) + c‖ ^ 2 - ‖z m‖ ^ 2 + 1) := by
    intro k
    have hP : 1 ≤ 2 ^ k := Nat.one_le_two_pow
    have e5 : 1 * 2 ^ k ≤ m * 2 ^ k := Nat.mul_le_mul_right _ hm
    have hM : 1 ≤ m * 2 ^ k + (2 ^ k - 1) := by omega
    have hweak := hw (2 * (m * 2 ^ k + (2 ^ k - 1))) (by omega)
    unfold readout at hweak
    rw [collatzT_two_mul, log_two_mul hM, log_concat m _ k hm (by omega),
      (hz.2 _ hM).1, z_ones hz m hm k, map_add, map_smul, hFv] at hweak
    rw [show F (z m) + (k : ℝ) • v + c = (F (z m) + c) + (k : ℝ) • v by abel, nsq, nsq] at hweak
    push_cast at hweak
    nlinarith
  have := lin_nonneg (N0 := 0) (fun N _ => key N)
  rw [real_inner_comm v (z m), real_inner_comm v (F (z m) + c)] at this
  linarith

omit [FiniteDimensional ℝ E] in
lemma no_cycle {F : E →ₗ[ℝ] E} {c v s : E} {z : ℕ → E}
    (hz : IsActual F c (fun x => x + v) s z) (hw : WeakOnShortcutEdges z) (hFv : F v = v)
    (hv : v ≠ 0) : False := by
  have hν : 0 < ‖v‖ ^ 2 := by positivity
  have hE : ∀ m, 1 ≤ m → ⟪v, z m⟫ ≤ ⟪v, z (2 * m)⟫ := by
    intro m hm
    rw [(hz.2 m hm).1]; exact even_cmp hz hw hFv m hm
  have hO : ∀ m, 1 ≤ m → ⟪v, z (2 * m + 1)⟫ = ⟪v, z m⟫ + ‖v‖ ^ 2 := by
    intro m hm
    rw [(hz.2 m hm).2]
    show ⟪v, z m + v⟫ = _
    rw [inner_add_right, real_inner_self_eq_norm_sq]
  have hT : ∀ m, 1 ≤ m → ⟪v, z (3 * m + 2)⟫ ≤ ⟪v, z m⟫ + ‖v‖ ^ 2 := by
    intro m hm
    have := tc_weak hz hw m hm
    rw [inner_sub_right] at this
    linarith
  have t15 := hT 15 (by norm_num)
  have t20 := hT 20 (by norm_num)
  have t6 := hT 6 (by norm_num)
  have t35 := hT 35 (by norm_num)
  have t23 := hT 23 (by norm_num)
  have o15 := hO 15 (by norm_num)
  have o20 := hO 20 (by norm_num)
  have o6 := hO 6 (by norm_num)
  have o26 := hO 26 (by norm_num)
  have o53 := hO 53 (by norm_num)
  have o35 := hO 35 (by norm_num)
  have o23 := hO 23 (by norm_num)
  have e31 := hE 31 (by norm_num)
  have e13 := hE 13 (by norm_num)
  norm_num at t15 t20 t6 t35 t23 o15 o20 o6 o26 o53 o35 o23 e31 e13
  linarith

end Drift

/-! ## A bounded odd orbit -/

section Bounded

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

lemma bounded_not_weak {F : E →ₗ[ℝ] E} {c s : E} {G : E → E} {z : ℕ → E}
    (hz : IsActual F c G s z) (hb : Bornology.IsBounded (Set.range fun k : ℕ => G^[k] s)) :
    ¬ WeakOnShortcutEdges z := by
  intro hw
  obtain ⟨B, hB⟩ := isBounded_iff_forall_norm_le.1 hb
  have hB' : ∀ k, ‖G^[k] s‖ ≤ B := fun k => hB _ ⟨k, rfl⟩
  obtain ⟨j, hj⟩ := exists_nat_gt (B ^ 2)
  have hzk : ∀ r : ℕ, z (2 ^ (r + 1) - 1) = G^[r] s := by
    intro r
    induction r with
    | zero => simpa using hz.1
    | succ r ih =>
      have hR : 1 ≤ 2 ^ r := Nat.one_le_two_pow
      have hR' : 2 ^ (r + 1) = 2 * 2 ^ r := by ring
      have hR'' : 2 ^ (r + 1 + 1) = 2 * 2 ^ (r + 1) := by ring
      have hpos : 1 ≤ 2 ^ (r + 1) - 1 := by omega
      rw [show 2 ^ (r + 1 + 1) - 1 = 2 * (2 ^ (r + 1) - 1) + 1 by omega, (hz.2 _ hpos).2, ih,
        Function.iterate_succ_apply']
  have hchain : ∀ i, i ≤ 2 * j →
      readout z (2 * (2 ^ (2 * j - i) * 3 ^ i) - 1) ≤ readout z (2 ^ (2 * j + 1) - 1) := by
    intro i
    induction i with
    | zero =>
      intro _
      apply le_of_eq
      congr 2
      simp [pow_succ, Nat.mul_comm]
    | succ i ih =>
      intro hi
      refine le_trans ?_ (ih (by omega))
      have h1 : 2 ^ (2 * j - i) = 2 * 2 ^ (2 * j - (i + 1)) := by
        rw [← pow_succ']; congr 1; omega
      have hA : 2 * (2 ^ (2 * j - (i + 1)) * 3 ^ (i + 1)) = 3 * (2 ^ (2 * j - i) * 3 ^ i) := by
        rw [h1, pow_succ']; ring
      have hP : 1 ≤ 2 ^ (2 * j - (i + 1)) := Nat.one_le_two_pow
      have hQ : 1 ≤ 3 ^ i := Nat.one_le_pow _ _ (by norm_num)
      have hA2 : 2 ≤ 2 ^ (2 * j - i) * 3 ^ i := by
        rw [h1]; nlinarith
      have hn : collatzT (2 * (2 ^ (2 * j - i) * 3 ^ i) - 1)
          = 2 * (2 ^ (2 * j - (i + 1)) * 3 ^ (i + 1)) - 1 := by
        rw [collatzT_of_odd (by omega)]; omega
      have := hw (2 * (2 ^ (2 * j - i) * 3 ^ i) - 1) (by omega)
      rwa [hn] at this
  have hlow : 3 * j ≤ Nat.log 2 (2 * (2 ^ (2 * j - 2 * j) * 3 ^ (2 * j)) - 1) := by
    apply Nat.le_log_of_pow_le (by norm_num)
    have h1 : 2 ^ (3 * j) ≤ 3 ^ (2 * j) := by
      rw [pow_mul, pow_mul]
      exact Nat.pow_le_pow_left (by norm_num) j
    have : 1 ≤ 3 ^ (2 * j) := Nat.one_le_pow _ _ (by norm_num)
    simp only [Nat.sub_self, pow_zero, one_mul]
    omega
  have h2 := hchain (2 * j) le_rfl
  unfold readout at h2
  rw [hzk (2 * j), log_two_pow_sub_one] at h2
  have h3 : ((3 * j : ℕ) : ℝ) ≤ (Nat.log 2 (2 * (2 ^ (2 * j - 2 * j) * 3 ^ (2 * j)) - 1) : ℝ) := by
    exact_mod_cast hlow
  have h4 : ‖G^[2 * j] s‖ ^ 2 ≤ B ^ 2 := pow_le_pow_left₀ (norm_nonneg _) (hB' _) 2
  have h5 : 0 ≤ ‖z (2 * (2 ^ (2 * j - 2 * j) * 3 ^ (2 * j)) - 1)‖ ^ 2 := by positivity
  push_cast at h3 h2
  linarith

end Bounded

/-! ## The singular boundary example -/

section Singular

lemma exF_zero (x : EuclideanSpace ℝ (Fin 3)) : exF x 0 = x 0 + x 2 := by
  simp [exF, Matrix.toLpLin_apply, dotProduct, Fin.sum_univ_three]

lemma exF_one (x : EuclideanSpace ℝ (Fin 3)) : exF x 1 = -x 1 + x 2 := by
  simp [exF, Matrix.toLpLin_apply, dotProduct, Fin.sum_univ_three]

lemma exF_two (x : EuclideanSpace ℝ (Fin 3)) : exF x 2 = 0 := by
  simp [exF, Matrix.toLpLin_apply, dotProduct, Fin.sum_univ_three]

lemma exV_zero : exV 0 = 0 := by simp [exV]
lemma exV_one : exV 1 = 0 := by simp [exV]
lemma exV_two : exV 2 = 1 := by simp [exV]

lemma norm_sq3 (x : EuclideanSpace ℝ (Fin 3)) : ‖x‖ ^ 2 = x 0 ^ 2 + x 1 ^ 2 + x 2 ^ 2 := by
  rw [EuclideanSpace.norm_sq_eq]; simp [Fin.sum_univ_three]

lemma inner_exV (x : EuclideanSpace ℝ (Fin 3)) : ⟪exV, x⟫ = x 2 := by
  simp [exV, EuclideanSpace.inner_single_left]

lemma exV_norm_sq : ‖exV‖ ^ 2 = 1 := by
  rw [norm_sq3, exV_zero, exV_one, exV_two]; norm_num

lemma ex_pow (j : ℕ) :
    ((exF ^ (j + 1)) exV) 0 = 1 ∧ ((exF ^ (j + 1)) exV) 2 = 0 ∧
      (((exF ^ (j + 1)) exV) 1) ^ 2 = 1 := by
  induction j with
  | zero =>
    rw [pow_one, exF_zero, exF_one, exF_two, exV_zero, exV_one, exV_two]; norm_num
  | succ j ih =>
    obtain ⟨h0, h2, h1⟩ := ih
    rw [pow_succ' exF (j + 1), Module.End.mul_apply, exF_zero, exF_one, exF_two, h0, h2]
    refine ⟨by norm_num, rfl, ?_⟩
    nlinarith

lemma ex_a (j : ℕ) : ‖(exF ^ j) exV‖ ^ 2 = if j = 0 then 1 else 2 := by
  rcases j with _ | j
  · simp [exV_norm_sq]
  · obtain ⟨h0, h2, h1⟩ := ex_pow j
    rw [norm_sq3, h0, h2, h1]; norm_num

lemma ex_b (j : ℕ) : ⟪exV, (exF ^ j) exV⟫ = if j = 0 then 1 else 0 := by
  rcases j with _ | j
  · simp [exV_norm_sq]
  · obtain ⟨h0, h2, h1⟩ := ex_pow j
    rw [inner_exV, h2]; simp

section Orbit

variable {z : ℕ → EuclideanSpace ℝ (Fin 3)} (hz : IsActual exF 0 (fun x => x + exV) 0 z)
include hz

lemma ex_even (m : ℕ) (hm : 1 ≤ m) :
    z (2 * m) 0 = z m 0 + z m 2 ∧ z (2 * m) 1 = -z m 1 + z m 2 ∧ z (2 * m) 2 = 0 := by
  rw [(hz.2 m hm).1]
  simp [exF_zero, exF_one, exF_two]

lemma ex_odd (m : ℕ) (hm : 1 ≤ m) :
    z (2 * m + 1) 0 = z m 0 ∧ z (2 * m + 1) 1 = z m 1 ∧ z (2 * m + 1) 2 = z m 2 + 1 := by
  rw [(hz.2 m hm).2]
  simp [exV_zero, exV_one, exV_two]

lemma ex_cone (n : ℕ) : 1 ≤ n → |z n 1| ≤ z n 0 ∧ 0 ≤ z n 2 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    by_cases h1 : n = 1
    · subst h1; rw [hz.1]; simp
    · obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
      · have hm : 1 ≤ m := by omega
        obtain ⟨a, b, c⟩ := ex_even hz m hm
        obtain ⟨ih1, ih2⟩ := ih m (by omega) hm
        rw [a, b, c]
        refine ⟨?_, le_refl _⟩
        rw [abs_le] at ih1 ⊢
        constructor <;> linarith [ih1.1, ih1.2]
      · have hm : 1 ≤ m := by omega
        obtain ⟨a, b, c⟩ := ex_odd hz m hm
        obtain ⟨ih1, ih2⟩ := ih m (by omega) hm
        rw [a, b, c]
        exact ⟨ih1, by linarith⟩

lemma ex_tc (m : ℕ) (hm : 1 ≤ m) : z (3 * m + 2) 2 - z m 2 ≤ 1 := by
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    obtain ⟨m', rfl | rfl⟩ := Nat.even_or_odd' m
    · have hm' : 1 ≤ m' := by omega
      have e : 3 * (2 * m') + 2 = 2 * (3 * m' + 1) := by ring
      rw [e, (ex_even hz _ (by omega)).2.2, (ex_even hz m' hm').2.2]; norm_num
    · by_cases h0 : m' = 0
      · subst h0
        have e5 : 3 * (2 * 0 + 1) + 2 = 2 * 2 + 1 := by norm_num
        rw [e5, (ex_odd hz 2 (by norm_num)).2.2, (ex_even hz 1 le_rfl).2.2]
        simp [hz.1]
      · have hm' : 1 ≤ m' := by omega
        have e : 3 * (2 * m' + 1) + 2 = 2 * (3 * m' + 2) + 1 := by ring
        rw [e, (ex_odd hz _ (by omega)).2.2, (ex_odd hz m' hm').2.2]
        have := ih m' (by omega) hm'
        linarith

end Orbit

lemma singular_example : singularExample := by
  intro z hz
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ?_, ?_⟩
  · intro m hm
    rw [inner_exV, exV_norm_sq]
    simpa using ex_tc hz m hm
  · intro j
    rw [ex_a, ex_a]
    by_cases hj : j = 0
    · subst hj; norm_num
    · simp [hj]
  · intro h
    rw [ex_a, ex_a]
    by_cases hh : h = 0
    · subst hh; simp
    · have h1 := popcount_pos (Nat.pos_of_ne_zero hh)
      have h2 := popcount_pos (by omega : 0 < 3 * h)
      have e1 : popcount h ≠ 0 := by omega
      have e2 : popcount (3 * h) ≠ 0 := by omega
      simp [e1, e2]
  · intro h
    rw [ex_b, ex_b]
    by_cases hh : h = 0
    · subst hh; simp
    · have h1 := popcount_pos (Nat.pos_of_ne_zero hh)
      have h2 := popcount_pos (by omega : 0 < 3 * h)
      have e1 : popcount h ≠ 0 := by omega
      have e2 : popcount (3 * h) ≠ 0 := by omega
      simp [e1, e2]
  · intro n hn he
    obtain ⟨m, rfl⟩ : ∃ m, n = 2 * m := ⟨n / 2, by omega⟩
    have hm : 1 ≤ m := by omega
    unfold readout
    rw [collatzT_two_mul, log_two_mul hm]
    obtain ⟨a, b, c⟩ := ex_even hz m hm
    obtain ⟨c1, c2⟩ := ex_cone hz m hm
    rw [norm_sq3, norm_sq3, a, b, c]
    rw [abs_le] at c1
    push_cast
    nlinarith [mul_nonneg c2 (by linarith [c1.1, c1.2] : 0 ≤ z m 0 - z m 1)]
  · have h2 : z 2 = 0 := by
      have := (hz.2 1 le_rfl).1
      rw [hz.1] at this
      simpa using this
    have h3 : z 3 = exV := by
      have := (hz.2 1 le_rfl).2
      rw [hz.1] at this
      simpa using this
    have h5 : z 5 = exV := by
      have := (hz.2 2 (by norm_num)).2
      rw [h2] at this
      simpa using this
    unfold readout
    rw [h3, h5, exV_norm_sq]
    have l3 : Nat.log 2 3 = 1 := by
      refine (Nat.log_eq_iff (Or.inr ⟨by norm_num, by norm_num⟩)).2 ⟨by norm_num, by norm_num⟩
    have l5 : Nat.log 2 5 = 2 := by
      refine (Nat.log_eq_iff (Or.inr ⟨by norm_num, by norm_num⟩)).2 ⟨by norm_num, by norm_num⟩
    rw [l3, l5]; norm_num

end Singular

/-! ## The claim -/

theorem claim : statement := by
  refine ⟨?_, ?_, singular_example⟩
  · intro E _ _ _ F v c s z hz hbij hw
    by_cases hv : v = 0
    · subst hv
      refine bounded_not_weak hz ?_ hw
      have : (fun x : E => x + 0) = id := by funext x; simp
      rw [this]
      simp only [Function.iterate_id, id_eq, Set.range_const]
      exact Bornology.isBounded_singleton
    · have hFv := drift_fixed hz hw hbij
      exact no_cycle hz hw hFv hv
  · intro E _ _ _ F c s G z hz hb
    exact bounded_not_weak hz hb

end Collatz.L8283
