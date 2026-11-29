/-
Collatz/G0Cycles/L8626_InitialPairedHighResets/Proof.lean -- proof of
claim L8626.

Wiki claim: wiki/theory/g0_cycles/L8626_initial_paired_high_resets (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Row identity: with `3 h_* = 17 + 2^b h_q'`, the carry relation gives
  `2^b U' = (17 + 2^a h_p') 2^d - 3 (17 L + h_*)` (`core`).
* Precision gate: `2^e | U'` forces `2^d | 17 L + h_*`, so
  `17 L + h_* = 2^d j`, and then `2^a | 17 - 3 j`, with
  `C = (17 - 3 j)/2^a` (`core`).
* Size: for `d >= 9` the crossing inequality bounds `0 < j <= 5`
  (`core`), so `a = 1` leaves `j = 1, 3, 5` and `a = 2` leaves
  `j = 3` (`classify`).
* Modulo 17: `2^d` is periodic of period 8 (`two_pow_mod17`), and
  `2^d j = h_* mod 17` selects the eight table rows (`classify`).
* Assembly: `claim` reads the divisions off the grammar edges
  (`step_left`, `step_right`), converts `v2(U') >= e` to divisibility
  and applies `core` and `classify` for each new right phase.
-/
import Mathlib
import Collatz.G0Cycles.L8626_InitialPairedHighResets.Statement

namespace Collatz.L8626

theorem step_left {p p' : Phase} {a : ℕ} (h : Step p a p') :
    (a = 1 ∧ (p' = .O1 ∨ p' = .O2)) ∨ (a = 2 ∧ (p' = .B ∨ p' = .T)) := by
  cases h <;> simp

theorem step_right {q q' : Phase} {b : ℕ} (h : Step q b q') :
    (q' = .O1 ∧ b = 1) ∨ (q' = .O2 ∧ b = 1) ∨ (q' = .T ∧ b = 2) ∨
      (q' = .B ∧ b = 2) := by
  cases h <;> simp

theorem two_pow_mod17 (d : ℕ) :
    (d % 8 = 0 ∧ (2 : ℤ) ^ d % 17 = 1) ∨ (d % 8 = 1 ∧ (2 : ℤ) ^ d % 17 = 2) ∨
    (d % 8 = 2 ∧ (2 : ℤ) ^ d % 17 = 4) ∨ (d % 8 = 3 ∧ (2 : ℤ) ^ d % 17 = 8) ∨
    (d % 8 = 4 ∧ (2 : ℤ) ^ d % 17 = 16) ∨ (d % 8 = 5 ∧ (2 : ℤ) ^ d % 17 = 15) ∨
    (d % 8 = 6 ∧ (2 : ℤ) ^ d % 17 = 13) ∨ (d % 8 = 7 ∧ (2 : ℤ) ^ d % 17 = 9) := by
  have h8 : ((2 : ℤ) ^ 8) ≡ 1 [ZMOD 17] := by decide
  have hd : (2 : ℤ) ^ d ≡ 2 ^ (d % 8) [ZMOD 17] := by
    have : (2 : ℤ) ^ d = (2 ^ 8) ^ (d / 8) * 2 ^ (d % 8) := by
      rw [← pow_mul, ← pow_add, Nat.div_add_mod]
    rw [this]
    simpa using (h8.pow (d / 8)).mul_right (2 ^ (d % 8))
  have hr : d % 8 < 8 := Nat.mod_lt _ (by norm_num)
  have hm : (2 : ℤ) ^ d % 17 = 2 ^ (d % 8) % 17 := hd
  interval_cases h : d % 8 <;> simp_all

theorem core (d a b : ℕ) (L M hp hq hs : ℤ) (hb : b = 1 ∨ b = 2)
    (hd : 9 ≤ d) (hL : 0 < L) (hcross : 3 * L + 1 < 2 ^ d)
    (hM : 2 ^ b * M = 2 ^ d - 3 * L - 1) (hhs : 3 * hs = 17 + 2 ^ b * hq)
    (hs0 : 0 < hs) (hs1 : hs ≤ 143)
    (hdiv : (2 : ℤ) ^ (d + a) ∣ 2 ^ b * (17 * M + hp * 2 ^ (d + a - b) - hq)) :
    ∃ j C : ℤ, 17 * L + hs = 2 ^ d * j ∧ 0 < j ∧ j ≤ 5 ∧ 17 - 3 * j = 2 ^ a * C ∧
      17 * M = C * 2 ^ (d + a - b) + hq := by
  have hbd : b ≤ d + a := by omega
  have hE : (2 : ℤ) ^ (d + a - b) * 2 ^ b = 2 ^ a * 2 ^ d := by
    rw [← pow_add, Nat.sub_add_cancel hbd, pow_add, mul_comm]
  have hid : 2 ^ b * (17 * M + hp * 2 ^ (d + a - b) - hq)
      = (17 + 2 ^ a * hp) * 2 ^ d - 3 * (17 * L + hs) := by
    linear_combination 17 * hM + hp * hE + hhs
  have ht0 : (2 : ℤ) ^ d ≠ 0 := by positivity
  have hcop : IsCoprime ((2 : ℤ) ^ d) 3 := IsCoprime.pow_left (by norm_num)
  have hdvd1 : (2 : ℤ) ^ d ∣ 3 * (17 * L + hs) := by
    have h1 : (2 : ℤ) ^ d ∣ 2 ^ b * (17 * M + hp * 2 ^ (d + a - b) - hq) :=
      (pow_dvd_pow 2 (Nat.le_add_right d a)).trans hdiv
    rw [hid] at h1
    have h2 : (2 : ℤ) ^ d ∣ (17 + 2 ^ a * hp) * 2 ^ d := dvd_mul_left _ _
    have := (dvd_sub_right h2).mp h1
    exact this
  obtain ⟨j, hj⟩ : (2 : ℤ) ^ d ∣ 17 * L + hs := by
    have : (2 : ℤ) ^ d ∣ (17 * L + hs) * 3 := by rwa [mul_comm]
    exact hcop.dvd_of_dvd_mul_right this
  have hj2 : (2 : ℤ) ^ a ∣ 17 + 2 ^ a * hp - 3 * j := by
    rw [hid, hj, pow_add] at hdiv
    have : (2 : ℤ) ^ d * 2 ^ a ∣ 2 ^ d * (17 + 2 ^ a * hp - 3 * j) := by
      have e : (17 + 2 ^ a * hp) * 2 ^ d - 3 * (2 ^ d * j)
          = 2 ^ d * (17 + 2 ^ a * hp - 3 * j) := by ring
      rwa [e] at hdiv
    exact (mul_dvd_mul_iff_left ht0).mp this
  obtain ⟨k, hk⟩ := hj2
  refine ⟨j, k - hp, hj, ?_, ?_, ?_, ?_⟩
  · by_contra hneg
    have : 2 ^ d * j ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by positivity) (by omega)
    omega
  · by_contra hbig
    have h6 : 2 ^ d * 6 ≤ 2 ^ d * j := mul_le_mul_of_nonneg_left (by omega) (by positivity)
    have h512 : (512 : ℤ) ≤ 2 ^ d := by
      calc (512 : ℤ) = 2 ^ 9 := by norm_num
        _ ≤ 2 ^ d := pow_le_pow_right₀ (by norm_num) hd
    omega
  · linear_combination hk
  · have hb0 : (2 : ℤ) ^ b ≠ 0 := by positivity
    apply mul_left_cancel₀ hb0
    have e1 : (k - hp) * 2 ^ (d + a - b) * 2 ^ b = (k - hp) * (2 ^ a * 2 ^ d) := by
      rw [mul_assoc, hE]
    linear_combination 17 * hM + (-3) * hj + hhs - e1 + (2 ^ d) * hk

theorem classify (d a b : ℕ) (L hs j C : ℤ) (p' q' : Phase) (hd : 1 ≤ d)
    (hp : (a = 1 ∧ (p' = .O1 ∨ p' = .O2)) ∨ (a = 2 ∧ (p' = .B ∨ p' = .T)))
    (hq : (q' = .O1 ∧ b = 1 ∧ hs = 73) ∨ (q' = .O2 ∧ b = 1 ∧ hs = 101) ∨
      (q' = .T ∧ b = 2 ∧ hs = 143) ∨ (q' = .B ∧ b = 2 ∧ hs = 103))
    (hj : 17 * L + hs = 2 ^ d * j) (hj0 : 0 < j) (hj5 : j ≤ 5) (hC : 17 - 3 * j = 2 ^ a * C) :
    ResetClass q' C p' ((d + a - b) % 8) := by
  have hm := two_pow_mod17 d
  generalize (2 : ℤ) ^ d = t at hj hm
  unfold ResetClass
  rcases hp with ⟨rfl, rfl | rfl⟩ | ⟨rfl, rfl | rfl⟩ <;> rcases hq with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ |
    ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ <;> interval_cases j <;> simp at hC ⊢ <;> omega

theorem claim : statement := by
  intro s a b p' q' M hd hp hq hM hv
  have hpl := step_left hp
  have hqr := step_right hq
  set d := s.d with hd'
  have hbr : b = 1 ∨ b = 2 := by omega
  have har : a = 1 ∨ a = 2 := by rcases hpl with ⟨h, _⟩ | ⟨h, _⟩ <;> omega
  have hcr : 3 * s.L + 1 < 2 ^ d := s.crossing
  have hU : 0 < 17 * M + phaseHeight p' * 2 ^ (d + a - b) - phaseHeight q' := by
    have hMpos : 0 < M := by
      have : 0 < 2 ^ b * M := by
        omega
      exact pos_of_mul_pos_right this (by positivity)
    have h256 : (256 : ℤ) ≤ 2 ^ (d + a - b) := by
      calc (256 : ℤ) = 2 ^ 8 := by norm_num
        _ ≤ 2 ^ (d + a - b) := pow_le_pow_right₀ (by norm_num) (by omega)
    have hp0 : 73 ≤ phaseHeight p' := by cases p' <;> simp [phaseHeight]
    have hq0 : phaseHeight q' ≤ 143 := by cases q' <;> simp [phaseHeight]
    nlinarith
  have hdvd : (2 : ℤ) ^ (d + a - b) ∣
      17 * M + phaseHeight p' * 2 ^ (d + a - b) - phaseHeight q' := by
    have := (padicValInt_dvd_iff (p := 2) (d + a - b) _).mpr (Or.inr hv)
    simpa using this
  have hdiv : (2 : ℤ) ^ (d + a) ∣
      2 ^ b * (17 * M + phaseHeight p' * 2 ^ (d + a - b) - phaseHeight q') := by
    have hb2 : (2 : ℤ) ^ (d + a) = 2 ^ (d + a - b) * 2 ^ b := by
      rw [← pow_add]
      congr 1
      omega
    rw [hb2, mul_comm]
    exact mul_dvd_mul_left _ hdvd
  have hcore : ∀ hs : ℤ, 3 * hs = 17 + 2 ^ b * phaseHeight q' → 0 < hs → hs ≤ 143 →
      ∃ C : ℤ, 17 * M = C * 2 ^ (d + a - b) + phaseHeight q' ∧
        ResetClass q' C p' ((d + a - b) % 8) := by
    intro hs h3 h0 h1
    obtain ⟨j, C, hj, hj0, hj5, hC, hMC⟩ := core d a b s.L M (phaseHeight p') (phaseHeight q') hs
      hbr hd s.L_pos hcr hM h3 h0 h1 hdiv
    refine ⟨C, hMC, classify d a b s.L hs j C p' q' (by omega) hpl ?_ hj hj0 hj5 hC⟩
    rcases hqr with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;>
      simp [phaseHeight] at h3 ⊢ <;> omega
  rcases hqr with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact hcore 73 (by simp [phaseHeight]) (by norm_num) (by norm_num)
  · exact hcore 101 (by simp [phaseHeight]) (by norm_num) (by norm_num)
  · exact hcore 143 (by simp [phaseHeight]) (by norm_num) (by norm_num)
  · exact hcore 103 (by simp [phaseHeight]) (by norm_num) (by norm_num)
