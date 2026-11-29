/-
Collatz/G0Cycles/L2755_GeneralSiblingReduction/Proof.lean -- proof of
claim L2755.

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2755_general_sibling_reduction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Geometric quotients: `(B^k-1)/(B-1)` is exact (`mul_quot`), satisfies
  the recursion `t_{j+1} = B t_j + 1` (`quot_succ`, so `t_j` is odd for
  `j ≥ 1`) and splits as `t_{j+s} = t_s + B^s t_j` (`quot_add`).
* Integrality of `c`: `3 ∣ t_s` because `B = -1` (odd `δ`, `s = 2`) or
  `B = 1` (even `δ`, `s = 3`) modulo three (`three_dvd_quot_shiftS`,
  `shift_integral`).
* The row identity `3M (B^s U - c) - d = B^s (3M U - d)` transfers rows
  from `U` to `B^s U - c` with the index raised by `s`
  (`row_shift_iff`); a 2-adic count rules out rows of `B^s U - c` of
  index below `s` (`no_low_row`).
* The crossing reduction: after clearing `M` and dividing out `B^s`,
  the lower inequality is exactly the reduced one; in the upper one the
  excess is below `1/6`, and the half-integer `d t_{l'} / 2` (odd `d`,
  odd `t_{l'}`) forces strictness, while `l' = 0` leaves an empty
  interval (`crossing_reduce`).
-/
import Mathlib
import Collatz.G0Cycles.L2755_GeneralSiblingReduction.Statement

namespace Collatz.L2755

lemma two_pow_one_add (δ k : ℕ) : (2 : ℤ) ^ (1 + δ * k) = 2 * ((2 : ℤ) ^ δ) ^ k := by
  rw [pow_add, pow_mul]; ring

lemma mul_quot {B : ℤ} (k : ℕ) : (B - 1) * ((B ^ k - 1) / (B - 1)) = B ^ k - 1 := by
  apply Int.mul_ediv_cancel'
  simpa using sub_dvd_pow_sub_pow B 1 k

lemma quot_succ {B : ℤ} (hM : B - 1 ≠ 0) (j : ℕ) :
    (B ^ (j + 1) - 1) / (B - 1) = B * ((B ^ j - 1) / (B - 1)) + 1 := by
  apply mul_left_cancel₀ hM
  have h1 := mul_quot (B := B) (j + 1)
  have h2 := mul_quot (B := B) j
  rw [h1]
  linear_combination (-B) * h2

lemma quot_add {B : ℤ} (hM : B - 1 ≠ 0) (s j : ℕ) :
    (B ^ (s + j) - 1) / (B - 1) =
      (B ^ s - 1) / (B - 1) + B ^ s * ((B ^ j - 1) / (B - 1)) := by
  apply mul_left_cancel₀ hM
  have h1 := mul_quot (B := B) (s + j)
  have h2 := mul_quot (B := B) j
  have h3 := mul_quot (B := B) s
  rw [h1]
  linear_combination (-1) * h3 - B ^ s * h2

lemma row_shift_iff {δ : ℕ} (d : ℕ) (s : ℕ) (c U V : ℤ) (k₀ : ℕ)
    (hM : (2 : ℤ) ^ δ - 1 ≠ 0)
    (hc : 3 * ((2 : ℤ) ^ δ - 1) * c = d * (((2 : ℤ) ^ δ) ^ s - 1)) :
    allowedRow δ d (((2 : ℤ) ^ δ) ^ s * U - c) (k₀ + s) V ↔ allowedRow δ d U k₀ V := by
  unfold allowedRow
  rw [two_pow_one_add, two_pow_one_add]
  have hB0 : ((2 : ℤ) ^ δ) ^ s ≠ 0 := by positivity
  generalize (2 : ℤ) ^ δ = B at *
  have h1 := mul_quot (B := B) (k₀ + s)
  have h2 := mul_quot (B := B) k₀
  generalize (B ^ (k₀ + s) - 1) / (B - 1) = Q1 at *
  generalize (B ^ k₀ - 1) / (B - 1) = Q0 at *
  have key : (B - 1) * B ^ s * (2 * B ^ k₀ * V - (3 * U + d * Q0)) =
      (B - 1) * (2 * B ^ (k₀ + s) * V - (3 * (B ^ s * U - c) + d * Q1)) := by
    linear_combination (-1) * hc + d * h1 - d * B ^ s * h2
  constructor
  · intro h
    have : (B - 1) * B ^ s * (2 * B ^ k₀ * V - (3 * U + d * Q0)) = 0 := by
      rw [key, h]; ring
    have := (mul_eq_zero.mp this).resolve_left (mul_ne_zero hM hB0)
    linarith
  · intro h
    have : (B - 1) * (2 * B ^ (k₀ + s) * V - (3 * (B ^ s * U - c) + d * Q1)) = 0 := by
      rw [← key, h]; ring
    have := (mul_eq_zero.mp this).resolve_left hM
    linarith

lemma no_low_row {δ : ℕ} (d : ℕ) (s : ℕ) (c U V : ℤ) (k : ℕ) (hδ : 1 ≤ δ)
    (hd : Odd d) (hc : 3 * ((2 : ℤ) ^ δ - 1) * c = d * (((2 : ℤ) ^ δ) ^ s - 1))
    (hk : k < s) : ¬ allowedRow δ d (((2 : ℤ) ^ δ) ^ s * U - c) k V := by
  intro h
  unfold allowedRow at h
  rw [two_pow_one_add] at h
  have hB2 : (2 : ℤ) ∣ (2 : ℤ) ^ δ := dvd_pow_self 2 (by omega)
  have hBk : ((2 : ℤ) ^ δ) ^ k ≠ 0 := by positivity
  generalize (2 : ℤ) ^ δ = B at *
  obtain ⟨e, rfl⟩ := hB2
  obtain ⟨j, rfl⟩ : ∃ j, s = k + j + 1 := ⟨s - k - 1, by omega⟩
  have h1 := mul_quot (B := 2 * e) k
  generalize ((2 * e) ^ k - 1) / (2 * e - 1) = Q at *
  have key : (2 * e) ^ k * (2 * (2 * e - 1) * V - d -
      2 * e * (2 * e) ^ j * (3 * (2 * e - 1) * U - d)) = 0 := by
    linear_combination (2 * e - 1) * h - hc + d * h1
  have h2 := (mul_eq_zero.mp key).resolve_left hBk
  obtain ⟨m, hm⟩ := hd
  have hdz : (d : ℤ) = 2 * m + 1 := by exact_mod_cast hm
  have h3 : (d : ℤ) = 2 * ((2 * e - 1) * V - e * (2 * e) ^ j * (3 * (2 * e - 1) * U - d)) := by
    linarith
  generalize (2 * e - 1) * V - e * (2 * e) ^ j * (3 * (2 * e - 1) * U - d) = X at h3
  omega

lemma four_pow_emod (m : ℕ) : (4 : ℤ) ^ m % 3 = 1 := by
  induction m with
  | zero => norm_num
  | succ n ih => rw [pow_succ, Int.mul_emod, ih]; norm_num

lemma quot_eq {B : ℤ} (hM : B - 1 ≠ 0) (n : ℕ) (Q : ℤ) (h : (B - 1) * Q = B ^ n - 1) :
    (B ^ n - 1) / (B - 1) = Q := by
  rw [← h]; exact Int.mul_ediv_cancel_left _ hM

lemma two_pow_sub_one_ne_zero {δ : ℕ} (hδ : 1 ≤ δ) : (2 : ℤ) ^ δ - 1 ≠ 0 := by
  have := one_lt_pow₀ (show (1 : ℤ) < 2 by norm_num) (by omega : δ ≠ 0)
  omega

lemma three_dvd_quot_shiftS {δ : ℕ} (hδ : 1 ≤ δ) :
    (3 : ℤ) ∣ (((2 : ℤ) ^ δ) ^ shiftS δ - 1) / ((2 : ℤ) ^ δ - 1) := by
  have hM := two_pow_sub_one_ne_zero hδ
  unfold shiftS
  split_ifs with hodd
  · obtain ⟨m, hm⟩ := hodd
    have hB : (2 : ℤ) ^ δ = 2 * 4 ^ m := by
      rw [hm, pow_succ, pow_mul]; norm_num; ring
    have h4 := four_pow_emod m
    rw [quot_eq hM 2 ((2 : ℤ) ^ δ + 1) (by ring)]
    omega
  · obtain ⟨m, hm⟩ := Nat.not_odd_iff_even.mp hodd
    have hB : (2 : ℤ) ^ δ = 4 ^ m := by
      rw [hm, ← two_mul, pow_mul]; norm_num
    have h4 := four_pow_emod m
    rw [quot_eq hM 3 (((2 : ℤ) ^ δ) ^ 2 + (2 : ℤ) ^ δ + 1) (by ring)]
    obtain ⟨q, hq⟩ : ∃ q, (2 : ℤ) ^ δ = 3 * q + 1 := ⟨(2 ^ δ) / 3, by omega⟩
    exact ⟨3 * q ^ 2 + 3 * q + 1, by rw [hq]; ring⟩

lemma shift_integral {δ : ℕ} (hδ : 1 ≤ δ) (d : ℕ) :
    3 * ((2 : ℤ) ^ δ - 1) ∣ (d : ℤ) * (((2 : ℤ) ^ δ) ^ shiftS δ - 1) := by
  obtain ⟨q, hq⟩ := three_dvd_quot_shiftS hδ
  have h := mul_quot (B := (2 : ℤ) ^ δ) (shiftS δ)
  rw [hq] at h
  exact ⟨d * q, by linear_combination (-(d : ℤ)) * h⟩

lemma shiftC_spec {δ : ℕ} (hδ : 1 ≤ δ) (d : ℕ) :
    3 * ((2 : ℤ) ^ δ - 1) * shiftC δ d = d * (((2 : ℤ) ^ δ) ^ shiftS δ - 1) := by
  unfold shiftC
  exact Int.mul_ediv_cancel' (shift_integral hδ d)

lemma quot_odd {B : ℤ} (hBe : 2 ∣ B) (hM : B - 1 ≠ 0) (j : ℕ) :
    Odd ((B ^ (j + 1) - 1) / (B - 1)) := by
  rw [quot_succ hM j]
  obtain ⟨e, he⟩ := hBe
  exact ⟨e * ((B ^ j - 1) / (B - 1)), by rw [he]; ring⟩

lemma crossing_core {B : ℤ} {d : ℕ} {s l' : ℕ} {c u a' : ℤ} (hB : 1 < B) (hBe : 2 ∣ B)
    (hs : s ≠ 0) (hd : Odd d) (hd0 : 0 < d) (hdM : (d : ℤ) < B - 1)
    (hc : 3 * (B - 1) * c = d * (B ^ s - 1)) (hu : 0 < u)
    (H1 : (d : ℤ) * (B ^ (s + l') - 1) < 3 * (B - 1) * (B ^ s * a' + c))
    (H2 : 2 * (B - 1) * (B ^ s * a' + c) < (d : ℤ) * (B ^ (s + l') - 1)) :
    1 ≤ l' ∧ 0 < B ^ l' * u - a' ∧ (d : ℤ) * (B ^ l' - 1) < 3 * (B - 1) * a' ∧
      2 * (B - 1) * a' < (d : ℤ) * (B ^ l' - 1) := by
  have hM : 0 < B - 1 := by omega
  have hd0' : (0 : ℤ) < d := by exact_mod_cast hd0
  have hBs : 1 < B ^ s := one_lt_pow₀ hB hs
  have hBs0 : 0 < B ^ s := by omega
  have hBl0 : 0 < B ^ l' := by positivity
  -- the two exact geometric quotients
  have hQs := mul_quot (B := B) s
  have ht := mul_quot (B := B) l'
  have hodd : 1 ≤ l' → Odd ((B ^ l' - 1) / (B - 1)) := by
    intro hl
    obtain ⟨j, rfl⟩ : ∃ j, l' = j + 1 := ⟨l' - 1, by omega⟩
    exact quot_odd hBe (by omega) j
  generalize (B ^ s - 1) / (B - 1) = Q at hQs
  generalize (B ^ l' - 1) / (B - 1) = t at ht hodd
  have hQpos : 0 < Q := by
    by_contra hneg
    nlinarith
  -- lower inequality, cleared of `M` and `B^s`
  have idL : 3 * (B - 1) * (B ^ s * a' + c) - d * (B ^ (s + l') - 1) =
      (B - 1) * B ^ s * (3 * a' - d * t) := by
    linear_combination hc + d * B ^ s * ht
  have L : (d : ℤ) * t < 3 * a' := by
    have h : (B - 1) * B ^ s * 0 < (B - 1) * B ^ s * (3 * a' - d * t) := by
      rw [← idL]; linarith
    have := lt_of_mul_lt_mul_left h (by positivity)
    linarith
  -- upper inequality, cleared of `M`, up to the excess below `1/6`
  have idU : 3 * ((d : ℤ) * (B ^ (s + l') - 1) - 2 * (B - 1) * (B ^ s * a' + c)) =
      (B - 1) * ((d : ℤ) * Q + 3 * d * B ^ s * t - 6 * B ^ s * a') := by
    linear_combination (-2) * hc - d * hQs - 3 * d * B ^ s * ht
  have U : (d : ℤ) * Q + 3 * d * B ^ s * t - 6 * B ^ s * a' > 0 := by
    have h : (B - 1) * 0 < (B - 1) * ((d : ℤ) * Q + 3 * d * B ^ s * t - 6 * B ^ s * a') := by
      rw [← idU]; linarith
    exact lt_of_mul_lt_mul_left h (by omega)
  have hdQ : (d : ℤ) * Q < B ^ s := by nlinarith
  have hle : 2 * a' ≤ (d : ℤ) * t := by
    by_contra hneg
    have h1 : (d : ℤ) * t + 1 ≤ 2 * a' := by omega
    nlinarith [mul_le_mul_of_nonneg_left h1 hBs0.le]
  rcases Nat.eq_zero_or_pos l' with hl | hl
  · subst hl
    have ht0 : t = 0 := by
      have : (B - 1) * t = 0 := by rw [ht]; simp
      exact (mul_eq_zero.mp this).resolve_left (by omega)
    subst ht0
    omega
  · have hl1 : 1 ≤ l' := hl
    have hodd' := Odd.mul ((Int.odd_coe_nat d).mpr hd) (hodd hl1)
    obtain ⟨m, hm⟩ := hodd'
    have hlt : 2 * a' < (d : ℤ) * t := by omega
    have htpos : 0 < t := by
      by_contra hneg
      nlinarith
    have hapos : 0 < a' := by nlinarith
    refine ⟨hl1, ?_, ?_, ?_⟩
    · nlinarith
    · nlinarith
    · nlinarith

lemma shiftS_ne_zero (δ : ℕ) : shiftS δ ≠ 0 := by
  unfold shiftS; split_ifs <;> norm_num

lemma two_pow_gt_one {δ : ℕ} (hδ : 1 ≤ δ) : (1 : ℤ) < 2 ^ δ :=
  one_lt_pow₀ (by norm_num) (by omega)

lemma row_transfer {δ : ℕ} (hδ : 1 ≤ δ) (d : ℕ) (hd : Odd d) (U V : ℤ) (k : ℕ) :
    allowedRow δ d (((2 : ℤ) ^ δ) ^ shiftS δ * U - shiftC δ d) k V ↔
      ∃ k₀ : ℕ, k = k₀ + shiftS δ ∧ allowedRow δ d U k₀ V := by
  have hc := shiftC_spec hδ d
  constructor
  · intro h
    by_cases hk : k < shiftS δ
    · exact absurd h (no_low_row d (shiftS δ) (shiftC δ d) U V k hδ hd hc hk)
    · obtain ⟨k₀, rfl⟩ : ∃ k₀, k = k₀ + shiftS δ := ⟨k - shiftS δ, by omega⟩
      exact ⟨k₀, rfl, (row_shift_iff d (shiftS δ) _ U V k₀ (two_pow_sub_one_ne_zero hδ) hc).mp h⟩
  · rintro ⟨k₀, rfl, h⟩
    exact (row_shift_iff d (shiftS δ) _ U V k₀ (two_pow_sub_one_ne_zero hδ) hc).mpr h

lemma shiftC_lt {δ : ℕ} (hδ : 1 ≤ δ) (d : ℕ) (hd0 : 0 < d) (hdM : (d : ℤ) < 2 ^ δ - 1) :
    shiftC δ d < ((2 : ℤ) ^ δ) ^ shiftS δ := by
  have hc := shiftC_spec hδ d
  have hB := two_pow_gt_one hδ
  have hBs : 1 < ((2 : ℤ) ^ δ) ^ shiftS δ := one_lt_pow₀ hB (shiftS_ne_zero δ)
  generalize ((2 : ℤ) ^ δ) ^ shiftS δ = P at *
  generalize shiftC δ d = c at *
  by_contra hneg
  rw [not_lt] at hneg
  have h1 := mul_le_mul_of_nonneg_left hneg (by omega : (0 : ℤ) ≤ 3 * (2 ^ δ - 1))
  have h2 := mul_lt_mul_of_pos_right hdM (by omega : (0 : ℤ) < P - 1)
  nlinarith

theorem claim : statement := by
  intro δ d hδ hd hd0 hdM
  have hδ1 : 1 ≤ δ := by omega
  have hB := two_pow_gt_one hδ1
  refine ⟨shift_integral hδ1 d, ?_, ?_⟩
  · intro U hU
    refine ⟨?_, fun k V => row_transfer hδ1 d hd U V k⟩
    have hBs : 1 < ((2 : ℤ) ^ δ) ^ shiftS δ := one_lt_pow₀ hB (shiftS_ne_zero δ)
    have hlt := shiftC_lt hδ1 d hd0 hdM
    nlinarith
  · intro u l a a' hsl ha hcross
    obtain ⟨l', rfl⟩ := Nat.exists_eq_add_of_le hsl
    obtain ⟨hu, -, -, H1, H2⟩ := hcross
    subst ha
    have hBe : (2 : ℤ) ∣ (2 : ℤ) ^ δ := dvd_pow_self 2 (by omega)
    obtain ⟨hl1, hpos, hL, hU⟩ :=
      crossing_core (B := (2 : ℤ) ^ δ) (d := d) (s := shiftS δ) (l' := l') (c := shiftC δ d)
        (u := u) (a' := a') hB hBe (shiftS_ne_zero δ) hd hd0 hdM (shiftC_spec hδ1 d) hu H1 H2
    rw [Nat.add_sub_cancel_left]
    refine ⟨by omega, ⟨hu, hl1, hpos, hL, hU⟩, fun k V => ?_⟩
    have hrw : ((2 : ℤ) ^ δ) ^ (shiftS δ + l') * u - (((2 : ℤ) ^ δ) ^ shiftS δ * a' + shiftC δ d) =
        ((2 : ℤ) ^ δ) ^ shiftS δ * (((2 : ℤ) ^ δ) ^ l' * u - a') - shiftC δ d := by
      ring
    rw [hrw]
    exact row_transfer hδ1 d hd _ V k

end Collatz.L2755
