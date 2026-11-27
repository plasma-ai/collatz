/-
Collatz/G0Cycles/L2360_OneExceptionalLetterBound/Proof.lean -- proof of
claim L2360.

Wiki claim: wiki/theory/g0_cycles/L2360_one_exceptional_letter_bound (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Run calculus: a run splits along its word (`NormalRun.split`), a block of
  ones has the closed form `2^n (y - d) = 3^n (x - d)` (`NormalRun.ones`),
  and the four blocks of `(1^(J-1), delta+1, 1^k, ell)` are read off by
  `word_blocks`.
* Exact clocks (`run_facts`): the blocks give the numerator identity (1)
  `d R = 3^m v + 2^(P+ell) s`; the head clock (2) `2^J | d - v` gives
  `2^J < d`; the valuation clock (3) `2^(m+delta) | dp - qv` gives
  `2^(m+delta) < dp`; the positive terminal term gives
  `2^(m+delta+ell-1) < d 3^(m-J) p`.
* Logarithmic bounds: `log_core` turns the clocks into (4)
  `ell-1 < log2(3) log2(dp/2^(J+delta))`; with `F/2^delta <= 5/6`
  (`six_refNum_le`), `J < log2 d` and the exact inequalities
  `3^5 < 2^8`, `3^12 > 2^19`, `6^95 > 2^24 5^95` (`lam_lt`, `lt_lam`,
  `lt_log_six_fifths`), `power_core` gives (6) `d^64 > 2^(25(ell-1)+10)`,
  and `size_core` gives (5) `(dp)^8 > 2^(8(J+delta)+5(ell-1))`.
* The height-49 decision: the kernel-decided `certOK_eq` runs the pair
  test (5) at `ell-1 >= 99` over `1 <= J <= 42`, `1 <= delta <= 66`, and
  over every surviving cylinder `m < 111` solves `3^m r = d R` modulo
  `2^(m+delta-1+100)` and finds `3r >= d` (`cylOK_sound`: the seed is
  unique below the modulus). `height_cert` bounds `J` by the head clock,
  `delta` by the large-letter cut (`2^(J+delta) >= 3^J` contradicts (5)),
  and `m` by the valuation clock.
* `claim` composes these; the height form follows from (6) by
  monotonicity.
-/
import Collatz.G0Cycles.L2360_OneExceptionalLetterBound.Statement

namespace Collatz.L2360

/-! Run calculus -/

/-- A run along `u ++ w` passes through an intermediate state. -/
theorem NormalRun.split {d : ℤ} : ∀ {u w : List ℕ} {x y : ℤ},
    NormalRun d (u ++ w) x y → ∃ z, NormalRun d u x z ∧ NormalRun d w z y
  | [], _, x, _, h => ⟨x, rfl, h⟩
  | _ :: _, _, _, _, h => by
    obtain ⟨x₁, h₁, ho, h₂⟩ := h
    obtain ⟨z, hz₁, hz₂⟩ := NormalRun.split h₂
    exact ⟨z, ⟨x₁, h₁, ho, hz₁⟩, hz₂⟩

/-- A block of `n` unit letters: `2^n (y - d) = 3^n (x - d)`. -/
theorem NormalRun.ones {d : ℤ} : ∀ (n : ℕ) {x y : ℤ},
    NormalRun d (List.replicate n 1) x y → 2 ^ n * (y - d) = 3 ^ n * (x - d)
  | 0, x, y, h => by
    have h' : y = x := h
    simp [h']
  | n + 1, _, _, h => by
    obtain ⟨x₁, h₁, -, h₂⟩ := h
    have ih := NormalRun.ones n h₂
    rw [pow_succ, pow_succ]
    linear_combination 2 * ih + 3 ^ n * h₁

/-- A single letter `e`: `2^e y = 3x - d`. -/
theorem NormalRun.single {d : ℤ} {e : ℕ} {x y : ℤ} (h : NormalRun d [e] x y) :
    2 ^ e * y = 3 * x - d := by
  obtain ⟨x₁, h₁, -, h₂⟩ := h
  have h₂' : y = x₁ := h₂
  rw [h₂']
  exact h₁

/-- The four blocks of the word `(1^j, delta+1, 1^k, ell)`. -/
theorem word_blocks {d v y : ℤ} {j δ k ℓ : ℕ} (h : NormalRun d (word (j + 1) δ k ℓ) v y) :
    ∃ a b c : ℤ, 2 ^ j * (a - d) = 3 ^ j * (v - d) ∧ 2 ^ (δ + 1) * b = 3 * a - d ∧
      2 ^ k * (c - d) = 3 ^ k * (b - d) ∧ 2 ^ ℓ * y = 3 * c - d := by
  unfold word at h
  simp only [Nat.add_sub_cancel] at h
  obtain ⟨c, h123, h4⟩ := NormalRun.split h
  obtain ⟨b, h12, h3⟩ := NormalRun.split h123
  obtain ⟨a, h1, h2⟩ := NormalRun.split h12
  exact ⟨a, b, c, NormalRun.ones j h1, NormalRun.single h2, NormalRun.ones k h3,
    NormalRun.single h4⟩

/-- The cast of `p` to ℤ. -/
theorem refNum_cast (J δ : ℕ) :
    ((refNum J δ : ℕ) : ℤ) = 3 ^ J + (2 ^ δ - 1) * 2 ^ J := by
  rw [refNum, Nat.cast_add, Nat.cast_mul, Nat.cast_sub Nat.one_le_two_pow]
  push_cast
  ring

/-! The exact clocks -/

/-- The integer facts of a one-exceptional run, with `n = k + 1 = m - J` and
`l = ell - 1`: the head clock (2) `2^J < d`, the valuation clock (3)
`2^(m+delta) < d p`, the terminal bound `2^(m+delta+l) < d 3^n p`, and the
numerator identity (1) `d R = 3^m v + 2^(P+ell) s`. -/
theorem run_facts {d v s : ℤ} {J δ k ℓ : ℕ} (h : OneExceptionalRun d v s J δ k ℓ) :
    (2 : ℤ) ^ J < d ∧ (2 : ℤ) ^ (J + (k + 1) + δ) < d * refNum J δ ∧
      (2 : ℤ) ^ (J + (k + 1) + δ + (ℓ - 1)) < d * 3 ^ (k + 1) * refNum J δ ∧
      d * (3 ^ (k + 1) * refNum J δ - 2 ^ (J + (k + 1) + δ)) =
        3 ^ (J + (k + 1)) * v + 2 ^ (J + (k + 1) + δ + (ℓ - 1)) * s := by
  obtain ⟨hd, -, hv, -, h3v, hs, -, hJ, hδ, hℓ, hrun⟩ := h
  obtain ⟨j, rfl⟩ : ∃ j, J = j + 1 := ⟨J - 1, by omega⟩
  obtain ⟨l, rfl⟩ : ∃ l, ℓ = l + 1 := ⟨ℓ - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  obtain ⟨a, b, c, h1, h2, h3, h4⟩ := word_blocks hrun
  rw [refNum_cast]
  -- (1): the numerator identity
  have hid : d * (3 ^ (k + 1) * (3 ^ (j + 1) + (2 ^ δ - 1) * 2 ^ (j + 1)) -
      2 ^ (j + 1 + (k + 1) + δ)) =
      3 ^ (j + 1 + (k + 1)) * v + 2 ^ (j + 1 + (k + 1) + δ + l) * s := by
    linear_combination 3 ^ (k + 2) * h1 + 3 ^ (k + 1) * 2 ^ j * h2 +
      3 * 2 ^ (j + 1 + δ) * h3 + 2 ^ (j + k + 1 + δ) * h4
  set p : ℤ := 3 ^ (j + 1) + (2 ^ δ - 1) * 2 ^ (j + 1) with hp
  have hp0 : 0 < p := by
    have : (1 : ℤ) ≤ 2 ^ δ := one_le_pow₀ (by norm_num)
    have : (0 : ℤ) ≤ (2 ^ δ - 1) * 2 ^ (j + 1) := by
      apply mul_nonneg <;> [linarith; positivity]
    have : (0 : ℤ) < 3 ^ (j + 1) := by positivity
    linarith
  have hcop : ∀ a b : ℕ, IsCoprime ((2 : ℤ) ^ a) (3 ^ b) := fun a b =>
    IsCoprime.pow (⟨-1, 1, by norm_num⟩ : IsCoprime (2 : ℤ) 3)
  refine ⟨?_, ?_, ?_, hid⟩
  -- (2): the head clock `2^J | d - v`
  · have hclock : 2 ^ (j + δ + 1) * b = 3 ^ (j + 1) * (v - d) + 2 ^ (j + 1) * d := by
      linear_combination 3 * h1 + 2 ^ j * h2
    have hdvd : (2 : ℤ) ^ (j + 1) ∣ 3 ^ (j + 1) * (d - v) :=
      ⟨d - 2 ^ δ * b, by linear_combination hclock⟩
    have := Int.le_of_dvd (by linarith) ((hcop _ _).dvd_of_dvd_mul_left hdvd)
    linarith
  -- (3): the valuation clock `2^(m+delta) | d p - q v`
  · have hval : 3 ^ (j + 1 + (k + 1)) * (d * p - 3 ^ (j + 1) * v) =
        3 ^ (j + 1) * (2 ^ (j + 1 + (k + 1) + δ) * (d + 2 ^ l * s)) := by
      linear_combination 3 ^ (j + 1) * hid
    have hpos : 0 < d * p - 3 ^ (j + 1) * v := by
      have : 0 < 3 ^ (j + 1) * (2 ^ (j + 1 + (k + 1) + δ) * (d + 2 ^ l * s)) := by
        have : 0 < 2 ^ l * s := by positivity
        have : 0 < d + 2 ^ l * s := by linarith
        positivity
      rw [← hval] at this
      exact pos_of_mul_pos_right this (by positivity)
    have hdvd : (2 : ℤ) ^ (j + 1 + (k + 1) + δ) ∣ 3 ^ (j + 1 + (k + 1)) *
        (d * p - 3 ^ (j + 1) * v) := by
      rw [hval]
      exact Dvd.dvd.mul_left (Dvd.intro _ rfl) _
    have := Int.le_of_dvd hpos ((hcop _ _).dvd_of_dvd_mul_left hdvd)
    have : 0 < 3 ^ (j + 1) * v := by positivity
    linarith
  -- the terminal bound
  · have : 0 < d * 2 ^ (j + 1 + (k + 1) + δ) := by positivity
    have : 0 < 3 ^ (j + 1 + (k + 1)) * v := by positivity
    have : (2 : ℤ) ^ (j + 1 + (k + 1) + δ + l) ≤ 2 ^ (j + 1 + (k + 1) + δ + l) * s :=
      le_mul_of_one_le_right (by positivity) hs
    linarith

/-! The logarithmic bounds -/

/-- `log2(3) > 1`. -/
theorem one_lt_lam : 1 < Real.logb 2 3 := by
  rw [← Real.logb_self_eq_one one_lt_two]
  exact Real.logb_lt_logb one_lt_two (by norm_num) (by norm_num)

/-- `log2(3) < 8/5`, from `3^5 < 2^8`. -/
theorem lam_lt : 5 * Real.logb 2 3 < 8 := by
  have h := Real.logb_lt_logb one_lt_two (by norm_num : (0 : ℝ) < 3 ^ 5)
    (by norm_num : (3 : ℝ) ^ 5 < 2 ^ 8)
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one one_lt_two] at h
  push_cast at h
  linarith

/-- `log2(3) > 19/12`, from `3^12 > 2^19`. -/
theorem lt_lam : 19 < 12 * Real.logb 2 3 := by
  have h := Real.logb_lt_logb one_lt_two (by norm_num : (0 : ℝ) < 2 ^ 19)
    (by norm_num : (2 : ℝ) ^ 19 < 3 ^ 12)
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one one_lt_two] at h
  push_cast at h
  linarith

/-- `log2(6/5) > 24/95`, from `6^95 > 2^24 5^95`, in the form
`24 + 95 log2(5) < 95 (1 + log2(3))`. -/
theorem lt_log_six_fifths : 24 + 95 * Real.logb 2 5 < 95 * (1 + Real.logb 2 3) := by
  have h := Real.logb_lt_logb one_lt_two (by norm_num : (0 : ℝ) < 2 ^ 24 * 5 ^ 95)
    (by norm_num : (2 : ℝ) ^ 24 * 5 ^ 95 < (2 * 3) ^ 95)
  rw [Real.logb_mul (by norm_num) (by norm_num), Real.logb_pow, Real.logb_pow, Real.logb_pow,
    Real.logb_mul (by norm_num) (by norm_num), Real.logb_self_eq_one one_lt_two] at h
  push_cast at h
  linarith

/-- (4): from the valuation clock `2^(J+n+delta) < d p` and the terminal
bound `2^(J+n+delta+l) < d 3^n p`, with `X = d p / 2^(J+delta)`:
`log2 X > n >= 1` and `l < log2(3) log2 X`. -/
theorem log_core {d p : ℝ} {J δ n l : ℕ} (hd : 0 < d) (hp : 0 < p) (hn : 1 ≤ n)
    (hB : (2 : ℝ) ^ (J + n + δ) < d * p) (hC : (2 : ℝ) ^ (J + n + δ + l) < d * 3 ^ n * p) :
    1 < Real.logb 2 (d * p / 2 ^ (J + δ)) ∧
      (l : ℝ) < Real.logb 2 3 * Real.logb 2 (d * p / 2 ^ (J + δ)) := by
  have h2 : (0 : ℝ) < 2 ^ (J + δ) := by positivity
  have hX : 0 < d * p / 2 ^ (J + δ) := by positivity
  have hnX : (2 : ℝ) ^ n < d * p / 2 ^ (J + δ) := by
    rw [lt_div_iff₀ h2, ← pow_add]
    calc (2 : ℝ) ^ (n + (J + δ)) = 2 ^ (J + n + δ) := by ring_nf
      _ < d * p := hB
  have hlX : (2 : ℝ) ^ l * 2 ^ n < d * p / 2 ^ (J + δ) * 3 ^ n := by
    rw [div_mul_eq_mul_div, lt_div_iff₀ h2]
    calc (2 : ℝ) ^ l * 2 ^ n * 2 ^ (J + δ) = 2 ^ (J + n + δ + l) := by ring_nf
      _ < d * 3 ^ n * p := hC
      _ = d * p * 3 ^ n := by ring
  have h1 : (n : ℝ) < Real.logb 2 (d * p / 2 ^ (J + δ)) := by
    have := Real.logb_lt_logb one_lt_two (by positivity) hnX
    rwa [Real.logb_pow, Real.logb_self_eq_one one_lt_two, mul_one] at this
  have h2' : (l : ℝ) + n < Real.logb 2 (d * p / 2 ^ (J + δ)) + n * Real.logb 2 3 := by
    have := Real.logb_lt_logb one_lt_two (by positivity) hlX
    rwa [Real.logb_mul (by positivity) (by positivity),
      Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
      Real.logb_pow, Real.logb_self_eq_one one_lt_two, mul_one, mul_one] at this
  have hn' : (1 : ℝ) ≤ n := by exact_mod_cast hn
  refine ⟨by linarith, ?_⟩
  nlinarith [mul_lt_mul_of_pos_right h1 (sub_pos.mpr one_lt_lam)]

/-- `F / 2^delta <= 5/6`, as `6 p <= 5 3^J 2^delta`. -/
theorem six_refNum_le {J δ : ℕ} (hJ : 1 ≤ J) (hδ : 1 ≤ δ) :
    6 * (refNum J δ : ℝ) ≤ 5 * 3 ^ J * 2 ^ δ := by
  have h1 : 3 * 2 ^ J ≤ 2 * 3 ^ J :=
    Nat.le_induction (by norm_num) (fun n _ ih => by rw [pow_succ, pow_succ]; omega) J hJ
  have h1' : (3 : ℝ) * 2 ^ J ≤ 2 * 3 ^ J := by exact_mod_cast h1
  have h2 : (2 : ℝ) ≤ 2 ^ δ := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ δ := pow_le_pow_right₀ (by norm_num) hδ
  have hc : (0 : ℝ) ≤ 3 ^ J := by positivity
  have hcast : (refNum J δ : ℝ) = 3 ^ J + (2 ^ δ - 1) * 2 ^ J := by
    rw [refNum, Nat.cast_add, Nat.cast_mul, Nat.cast_sub Nat.one_le_two_pow]
    push_cast
    ring
  rw [hcast]
  nlinarith [mul_nonneg (sub_nonneg.2 h2) (sub_nonneg.2 h1'), mul_nonneg (sub_nonneg.2 h2) hc]

/-- (6): with the head clock `2^J < d` and `F/2^delta <= 5/6`, the bound (4)
gives `d^64 > 2^(25 l + 10)`. -/
theorem power_core {d p : ℝ} {J δ l : ℕ} (hd : 3 < d) (hp : 0 < p) (hJ : (2 : ℝ) ^ J < d)
    (hD : 6 * p ≤ 5 * 3 ^ J * 2 ^ δ)
    (hlog : (l : ℝ) < Real.logb 2 3 * Real.logb 2 (d * p / 2 ^ (J + δ))) :
    (2 : ℝ) ^ (25 * l + 10) < d ^ 64 := by
  have hd0 : 0 < d := by linarith
  have hLX : Real.logb 2 (d * p / 2 ^ (J + δ)) =
      Real.logb 2 d + Real.logb 2 p - (J + δ) := by
    rw [Real.logb_div (by positivity) (by positivity), Real.logb_mul hd0.ne' hp.ne',
      Real.logb_pow, Real.logb_self_eq_one one_lt_two]
    push_cast
    ring
  have hD' : 1 + Real.logb 2 3 + Real.logb 2 p ≤ Real.logb 2 5 + J * Real.logb 2 3 + δ := by
    have := (Real.logb_le_logb one_lt_two (by positivity) (by positivity)).2 hD
    rwa [Real.logb_mul (by norm_num) hp.ne', Real.logb_mul (by positivity) (by positivity),
      Real.logb_mul (by norm_num) (by positivity), Real.logb_pow, Real.logb_pow,
      Real.logb_self_eq_one one_lt_two, mul_one,
      show (6 : ℝ) = 2 * 3 by norm_num, Real.logb_mul (by norm_num) (by norm_num),
      Real.logb_self_eq_one one_lt_two] at this
  have hJ' : (J : ℝ) < Real.logb 2 d := by
    have := Real.logb_lt_logb one_lt_two (by positivity) hJ
    rwa [Real.logb_pow, Real.logb_self_eq_one one_lt_two, mul_one] at this
  have hL : 0 < Real.logb 2 d := Real.logb_pos one_lt_two (by linarith)
  have hl1 := one_lt_lam
  have hl8 := lam_lt
  have hl19 := lt_lam
  have hc := lt_log_six_fifths
  -- `log2 X < lambda L - c` with `c = 1 + lambda - log2 5`
  have hX : Real.logb 2 (d * p / 2 ^ (J + δ)) <
      Real.logb 2 3 * Real.logb 2 d - (1 + Real.logb 2 3 - Real.logb 2 5) := by
    rw [hLX]
    nlinarith [mul_lt_mul_of_pos_right hJ' (sub_pos.mpr hl1)]
  have hstep : (l : ℝ) < Real.logb 2 3 *
      (Real.logb 2 3 * Real.logb 2 d - (1 + Real.logb 2 3 - Real.logb 2 5)) := by
    nlinarith [mul_lt_mul_of_pos_left hX (by linarith : (0 : ℝ) < Real.logb 2 3)]
  have hsq : Real.logb 2 3 * Real.logb 2 3 * Real.logb 2 d ≤ 64 / 25 * Real.logb 2 d := by
    have : Real.logb 2 3 * Real.logb 2 3 ≤ 64 / 25 := by nlinarith
    nlinarith
  have hprod : 2 / 5 < Real.logb 2 3 * (1 + Real.logb 2 3 - Real.logb 2 5) := by
    nlinarith [mul_pos (by linarith : (0 : ℝ) < 12 * Real.logb 2 3 - 19)
      (by linarith : (0 : ℝ) < 95 * (1 + Real.logb 2 3 - Real.logb 2 5) - 24)]
  have hfin : ((25 * l + 10 : ℕ) : ℝ) < Real.logb 2 (d ^ 64) := by
    rw [Real.logb_pow]
    push_cast
    nlinarith
  rw [Real.lt_logb_iff_rpow_lt one_lt_two (by positivity), Real.rpow_natCast] at hfin
  exact hfin

/-- (5): `(d p)^8 > 2^(8(J+delta) + 5 l)`, from (4) and `log2(3) < 8/5`. -/
theorem size_core {d p : ℝ} {J δ l : ℕ} (hd : 0 < d) (hp : 0 < p)
    (hpos : 1 < Real.logb 2 (d * p / 2 ^ (J + δ)))
    (hlog : (l : ℝ) < Real.logb 2 3 * Real.logb 2 (d * p / 2 ^ (J + δ))) :
    (2 : ℝ) ^ (5 * l) * 2 ^ (8 * (J + δ)) < (d * p) ^ 8 := by
  have h8 : ((5 * l : ℕ) : ℝ) < Real.logb 2 ((d * p / 2 ^ (J + δ)) ^ 8) := by
    rw [Real.logb_pow]
    push_cast
    nlinarith [lam_lt]
  rw [Real.lt_logb_iff_rpow_lt one_lt_two (by positivity), Real.rpow_natCast, div_pow,
    lt_div_iff₀ (by positivity), ← pow_mul, mul_comm (J + δ) 8] at h8
  exact h8

/-! The targeted height-49 decision -/

/-- The targeted denominator `d = 4432676798593`. -/
def dH : ℕ := 4432676798593

/-- An inverse of 3 modulo `2 ^ N`. -/
def inv3 (N : ℕ) : ℕ :=
  if N % 2 = 0 then (2 ^ (N + 1) + 1) / 3 else (2 ^ N + 1) / 3

/-- The seed modulus `2^(P+2H+2)` with `P = m+delta-1` and `2H+2 = 100`. -/
def seedMod (δ m : ℕ) : ℕ :=
  2 ^ (m + δ - 1 + 100)

/-- The numerator `R = 3^m F - 2^(m+delta) = 3^(m-J) p - 2^(m+delta)`. -/
def cylR (J δ m : ℕ) : ℕ :=
  3 ^ (m - J) * refNum J δ - 2 ^ (m + δ)

/-- The candidate seed `d R (3^m)^(-1)` modulo the seed modulus. -/
def seed (J δ m : ℕ) : ℕ :=
  dH * cylR J δ m % seedMod δ m * (inv3 (m + δ - 1 + 100) ^ m % seedMod δ m) % seedMod δ m

/-- The cylinder test for `(J, delta, m)`: either `m` is out of range,
`2^(m+delta) < d p` fails, or the candidate seed solves `3^m r = d R`
modulo the seed modulus and is not a crossing seed (`3r >= d`). -/
def cylOK (J δ m : ℕ) : Bool :=
  decide (m < J + 1) || decide (dH * refNum J δ ≤ 2 ^ (m + δ)) ||
    (decide (3 ^ m * seed J δ m % seedMod δ m = dH * cylR J δ m % seedMod δ m) &&
      decide (dH ≤ 3 * seed J δ m))

/-- The pair test for `(J, delta)`: inequality (5) at `ell - 1 >= 99` fails,
or `d p < 2^111` and every cylinder `m < 111` passes. -/
def pairOK (J δ : ℕ) : Bool :=
  decide ((dH * refNum J δ) ^ 8 ≤ 2 ^ (8 * (J + δ) + 495)) ||
    (decide (dH * refNum J δ < 2 ^ 111) && (List.range 111).all (cylOK J δ))

/-- The complete targeted decision over `1 <= J <= 42`, `1 <= delta <= 66`. -/
def certOK : Bool :=
  (List.range' 1 42).all fun J => (List.range' 1 66).all fun δ => pairOK J δ

/-- The targeted decision passes, by kernel evaluation. -/
theorem certOK_eq : certOK = true := by decide +kernel

/-- A passing cylinder has no crossing seed: the seed is unique modulo
`2^(m+delta-1+100)`, which exceeds `d`, and the computed residue `r` has
`3r >= d`. -/
theorem cylOK_sound {J δ m v s E : ℕ} (hc : cylOK J δ m = true) (hm : J + 1 ≤ m)
    (hlt : 2 ^ (m + δ) < dH * refNum J δ) (h3v : 3 * v < dH) (hE : m + δ - 1 + 100 ≤ E)
    (hid : dH * cylR J δ m = 3 ^ m * v + 2 ^ E * s) : False := by
  simp only [cylOK, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at hc
  rcases hc with (hc | hc) | ⟨h1, h2⟩
  · omega
  · omega
  · have hE' : 2 ^ E * s = seedMod δ m * (2 ^ (E - (m + δ - 1 + 100)) * s) := by
      rw [seedMod, ← mul_assoc, ← pow_add, Nat.add_sub_cancel' hE]
    have hmod : 3 ^ m * v % seedMod δ m = dH * cylR J δ m % seedMod δ m := by
      rw [hid, hE', Nat.add_mul_mod_self_left]
    have hcop : Nat.gcd (seedMod δ m) (3 ^ m) = 1 :=
      Nat.Coprime.pow _ _ (by norm_num : Nat.Coprime 2 3)
    have heq : v % seedMod δ m = seed J δ m % seedMod δ m :=
      Nat.ModEq.cancel_left_of_coprime hcop (hmod.trans h1.symm)
    have hbig : dH < seedMod δ m := by
      calc dH < 2 ^ 100 := by norm_num [dH]
        _ ≤ seedMod δ m := Nat.pow_le_pow_right (by norm_num) (by omega)
    rw [Nat.mod_eq_of_lt (by omega), seed, Nat.mod_mod] at heq
    rw [← seed] at heq
    omega

/-- The targeted decision: at `d = 4432676798593` no one-exceptional run
has `l = ell - 1 >= 99`. -/
theorem height_cert {J δ k l v s : ℕ} (hJ1 : 1 ≤ J) (hJ : 2 ^ J < dH) (hδ : 1 ≤ δ)
    (hl : 99 ≤ l) (h5 : 2 ^ (5 * l) * 2 ^ (8 * (J + δ)) < (dH * refNum J δ) ^ 8)
    (hB : 2 ^ (J + (k + 1) + δ) < dH * refNum J δ) (h3v : 3 * v < dH)
    (hid : dH * (3 ^ (k + 1) * refNum J δ - 2 ^ (J + (k + 1) + δ)) =
      3 ^ (J + (k + 1)) * v + 2 ^ (J + (k + 1) + δ + l) * s) : False := by
  have hJ43 : J < 43 :=
    (Nat.pow_lt_pow_iff_right (by norm_num)).1 (hJ.trans (by norm_num [dH]))
  have h5' : 2 ^ (8 * (J + δ) + 495) < (dH * refNum J δ) ^ 8 := by
    calc 2 ^ (8 * (J + δ) + 495) = 2 ^ 495 * 2 ^ (8 * (J + δ)) := by rw [pow_add, mul_comm]
      _ ≤ 2 ^ (5 * l) * 2 ^ (8 * (J + δ)) :=
        Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) (by omega))
      _ < _ := h5
  -- the large-letter cut: `2^(J+delta) >= 3^J` is impossible
  have hδ67 : δ < 67 := by
    by_contra hδ'
    have h3 : 3 ^ J < 2 ^ δ :=
      calc 3 ^ J ≤ 3 ^ 42 := Nat.pow_le_pow_right (by norm_num) (by omega)
        _ < 2 ^ 67 := by norm_num
        _ ≤ 2 ^ δ := Nat.pow_le_pow_right (by norm_num) (by omega)
    have hp : refNum J δ < 2 ^ (J + δ + 1) := by
      have e1 : (2 ^ δ - 1) * 2 ^ J ≤ 2 ^ δ * 2 ^ J :=
        Nat.mul_le_mul_right _ (Nat.sub_le _ _)
      have e2 : 2 ^ δ ≤ 2 ^ δ * 2 ^ J := Nat.le_mul_of_pos_right _ (by positivity)
      have e3 : 2 ^ (J + δ + 1) = 2 * (2 ^ δ * 2 ^ J) := by ring
      rw [refNum, e3]
      omega
    have : (dH * refNum J δ) ^ 8 < 2 ^ (8 * (J + δ) + 495) := by
      calc (dH * refNum J δ) ^ 8 < (dH * 2 ^ (J + δ + 1)) ^ 8 :=
            Nat.pow_lt_pow_left (Nat.mul_lt_mul_of_pos_left hp (by norm_num [dH])) (by norm_num)
        _ = dH ^ 8 * 2 ^ 8 * 2 ^ (8 * (J + δ)) := by ring
        _ < 2 ^ 495 * 2 ^ (8 * (J + δ)) :=
            Nat.mul_lt_mul_of_pos_right (by decide +kernel) (by positivity)
        _ = 2 ^ (8 * (J + δ) + 495) := by rw [pow_add, mul_comm]
    omega
  have hpair : pairOK J δ = true := by
    have := certOK_eq
    simp only [certOK, List.all_eq_true, List.mem_range'_1] at this
    exact this J ⟨hJ1, by omega⟩ δ ⟨hδ, by omega⟩
  simp only [pairOK, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    List.mem_range] at hpair
  rcases hpair with hpair | ⟨h111, hall⟩
  · omega
  · have hm : J + (k + 1) + δ < 111 :=
      (Nat.pow_lt_pow_iff_right (by norm_num)).1 (hB.trans h111)
    refine cylOK_sound (J := J) (δ := δ) (m := J + (k + 1)) (hall _ (by omega)) (by omega) hB h3v
      (E := J + (k + 1) + δ + l) (s := s) (by omega) ?_
    rw [cylR, Nat.add_sub_cancel_left]
    exact hid

/-! The claim -/

/-- `p > 0`. -/
theorem refNum_pos (J δ : ℕ) : (0 : ℝ) < refNum J δ := by
  have : 0 < refNum J δ := by unfold refNum; positivity
  exact_mod_cast this

/-- The real form (4) of a run's clocks, with `log2 X > 1`. -/
theorem run_log {d v s : ℤ} {J δ k ℓ : ℕ} (h : OneExceptionalRun d v s J δ k ℓ) :
    1 < Real.logb 2 ((d : ℝ) * refNum J δ / 2 ^ (J + δ)) ∧
      ((ℓ - 1 : ℕ) : ℝ) < Real.logb 2 3 * Real.logb 2 ((d : ℝ) * refNum J δ / 2 ^ (J + δ)) := by
  obtain ⟨-, hB, hC, -⟩ := run_facts h
  have hd : (0 : ℝ) < d := by
    have : (0 : ℤ) < d := by linarith [h.1]
    exact_mod_cast this
  exact log_core (n := k + 1) (l := ℓ - 1) hd (refNum_pos J δ) (by omega) (by exact_mod_cast hB)
    (by exact_mod_cast hC)

/-- The power bound (6) of a run. -/
theorem run_power {d v s : ℤ} {J δ k ℓ : ℕ} (h : OneExceptionalRun d v s J δ k ℓ) :
    (2 : ℤ) ^ (25 * (ℓ - 1) + 10) < d ^ 64 := by
  obtain ⟨hA, -, -, -⟩ := run_facts h
  have hlog := (run_log h).2
  obtain ⟨hd, -, -, -, -, -, -, hJ, hδ, -, -⟩ := h
  have hd' : (3 : ℝ) < d := by exact_mod_cast hd
  have := power_core hd' (refNum_pos J δ) (by exact_mod_cast hA) (six_refNum_le hJ hδ) hlog
  exact_mod_cast this

/-- The full claim: (4), (6), the height form (7), and the targeted
height-49 decision. -/
theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro d v s J δ k ℓ h
    have hℓ : 2 ≤ ℓ := h.2.2.2.2.2.2.2.2.2.1
    have := (run_log h).2
    rwa [Nat.cast_sub (by omega), Nat.cast_one] at this
  · intro d v s J δ k ℓ h
    exact run_power h
  · intro d v s J δ k ℓ h H hH
    calc (2 : ℤ) ^ (50 * H + 35) ≤ 2 ^ (25 * (ℓ - 1) + 10) :=
          pow_le_pow_right₀ (by norm_num) (by omega)
      _ < d ^ 64 := run_power h
  · intro v s J δ k ℓ h hℓ
    obtain ⟨hA, hB, -, hid⟩ := run_facts h
    obtain ⟨hpos, hlog⟩ := run_log h
    have h5 := size_core (by norm_num) (refNum_pos J δ) hpos hlog
    obtain ⟨-, -, hv, -, h3v, hs, -, hJ, hδ, -, -⟩ := h
    lift v to ℕ using hv.le
    lift s to ℕ using hs.le
    have hdH : ((dH : ℕ) : ℤ) = 4432676798593 := rfl
    have hdH' : ((dH : ℕ) : ℝ) = ((4432676798593 : ℤ) : ℝ) := by norm_num [dH]
    rw [← hdH] at hA hB hid h3v
    rw [← hdH'] at h5
    have hle : 2 ^ (J + (k + 1) + δ) ≤ 3 ^ (k + 1) * refNum J δ := by
      by_contra hc
      have hc' : (3 : ℤ) ^ (k + 1) * refNum J δ < 2 ^ (J + (k + 1) + δ) := by
        exact_mod_cast not_le.mp hc
      have : ((dH : ℕ) : ℤ) * (3 ^ (k + 1) * refNum J δ - 2 ^ (J + (k + 1) + δ)) < 0 :=
        mul_neg_of_pos_of_neg (by norm_num [dH]) (by linarith)
      have : (0 : ℤ) ≤ 3 ^ (J + (k + 1)) * v + 2 ^ (J + (k + 1) + δ + (ℓ - 1)) * s := by
        positivity
      linarith
    refine height_cert (k := k) (l := ℓ - 1) (v := v) (s := s) hJ (by exact_mod_cast hA) hδ
      (by omega) (by exact_mod_cast h5) (by exact_mod_cast hB) (by exact_mod_cast h3v) ?_
    zify [hle]
    exact hid

end Collatz.L2360
