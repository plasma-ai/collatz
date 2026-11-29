/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/OddPart.lean -- helper module of the
proof of claim L1053: the odd part of a dyadic rational.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.RingNorms

open Polynomial

namespace Collatz.L1053

theorem oddPart_zpow_mul_odd (v : ℤ) (M : ℕ) (hM : Odd M) :
    oddPart ((2 : ℚ) ^ v * (M : ℚ)) = M := by
  have hM0 : M ≠ 0 := by rintro rfl; simp at hM
  have hf : M.factorization 2 = 0 := Nat.factorization_eq_zero_of_not_dvd (by
    rw [← even_iff_two_dvd, ← Nat.not_odd_iff_even, not_not]; exact hM)
  rcases Int.eq_nat_or_neg v with ⟨k, rfl | rfl⟩
  · have : (2 : ℚ) ^ (k : ℤ) * (M : ℚ) = ((2 ^ k * M : ℕ) : ℚ) := by
      rw [zpow_natCast]; push_cast; ring
    rw [this]
    unfold oddPart
    rw [Rat.num_natCast]
    simp only [Int.natAbs_natCast]
    rw [Nat.factorization_mul (by positivity) hM0, Nat.Prime.factorization_pow Nat.prime_two]
    simp [hf]
  · have : (2 : ℚ) ^ (-(k : ℤ)) * (M : ℚ) = ((M : ℤ) : ℚ) / (((2 ^ k : ℕ) : ℤ) : ℚ) := by
      rw [zpow_neg, zpow_natCast]; push_cast; ring
    rw [this]
    unfold oddPart
    have hcop : Nat.Coprime (M : ℤ).natAbs (((2 ^ k : ℕ) : ℤ)).natAbs := by
      simp only [Int.natAbs_natCast]
      exact Nat.Coprime.pow_right _ (Nat.coprime_two_right.mpr hM)
    rw [Rat.num_div_eq_of_coprime (by positivity) hcop]
    simp [hf]

end Collatz.L1053
