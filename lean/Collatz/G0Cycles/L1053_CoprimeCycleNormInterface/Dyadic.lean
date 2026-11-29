/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/Dyadic.lean -- helper module of the
proof of claim L1053: dyadic decomposition of rationals.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.RingPart

open Polynomial

namespace Collatz.L1053

theorem padicValRat_two_zpow (a : ℤ) : padicValRat 2 ((2 : ℚ) ^ a) = a := by
  rw [padicValRat.zpow]
  have : padicValRat 2 (2 : ℚ) = 1 := by
    have := padicValRat.self (p := 2) (by norm_num)
    simpa using this
  rw [this]; simp

theorem padicValRat_odd (o : ℤ) (ho : Odd o) : padicValRat 2 (o : ℚ) = 0 := by
  have : ¬ ((2 : ℕ) : ℤ) ∣ o := by
    rw [Nat.cast_ofNat, ← even_iff_two_dvd, ← Int.not_odd_iff_even, not_not]; exact ho
  rw [padicValRat.of_int, padicValInt.eq_zero_of_not_dvd this]
  simp

theorem padicValRat_odd_mul_zpow (o : ℤ) (ho : Odd o) (a : ℤ) :
    padicValRat 2 ((o : ℚ) * 2 ^ a) = a := by
  have ho0 : (o : ℚ) ≠ 0 := by
    have : o ≠ 0 := by rintro rfl; simp at ho
    exact_mod_cast this
  rw [padicValRat.mul ho0 (zpow_ne_zero _ (by norm_num)), padicValRat_odd o ho,
    padicValRat_two_zpow, zero_add]

theorem dyadic_decomp {c : ℚ} (hc : c ≠ 0) {s : ℕ} {m : ℤ} (h : c = m / 2 ^ s) :
    ∃ (a o : ℤ), Odd o ∧ c = (o : ℚ) * 2 ^ a := by
  have hm : m ≠ 0 := by
    rintro rfl; apply hc; simpa using h
  obtain ⟨k, m', hm', hk⟩ := Nat.exists_eq_two_pow_mul_odd (Int.natAbs_ne_zero.mpr hm)
  have hexists : ∃ o : ℤ, Odd o ∧ m = 2 ^ k * o := by
    rcases Int.natAbs_eq m with h1 | h1
    · refine ⟨m', by exact_mod_cast hm', ?_⟩
      rw [h1, hk]; push_cast; ring
    · refine ⟨-(m' : ℤ), (by exact_mod_cast hm' : Odd (m' : ℤ)).neg, ?_⟩
      rw [h1, hk]; push_cast; ring
  obtain ⟨o, ho, hmo⟩ := hexists
  refine ⟨(k : ℤ) - s, o, ho, ?_⟩
  rw [h, hmo, zpow_sub₀ (by norm_num), zpow_natCast, zpow_natCast]
  push_cast
  ring

end Collatz.L1053
