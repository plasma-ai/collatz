/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/DeltaFacts.lean -- helper module of the
proof of claim L1053: parity and 3-adic facts on Delta.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.RingIso

open Polynomial

namespace Collatz.L1053

theorem prefixSum_ge (e : ℕ → ℕ) {K : ℕ} (he : ∀ i < K, 1 ≤ e i) {i : ℕ} (hi : i ≤ K) : i ≤ prefixSum e i := by
  induction i with
  | zero => simp [prefixSum]
  | succ i ih =>
    have h1 := ih (by omega)
    have h2 := he i (by omega)
    simp only [prefixSum, Finset.sum_range_succ] at *
    omega

theorem prefixSum_succ (e : ℕ → ℕ) (i : ℕ) : prefixSum e (i + 1) = prefixSum e i + e i := by
  simp [prefixSum, Finset.sum_range_succ]

theorem prefixSum_mono (e : ℕ → ℕ) {i j : ℕ} (h : i ≤ j) : prefixSum e i ≤ prefixSum e j := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => rw [prefixSum_succ]; omega

theorem delta_facts {K : ℕ} (e : ℕ → ℕ) (hK : 0 < K) (he : ∀ i < K, 1 ≤ e i) :
    Odd (delta K e) ∧ ¬ (3 : ℤ) ∣ delta K e := by
  have hA : prefixSum e K ≠ 0 := by
    have := le_trans hK (prefixSum_ge e he le_rfl)
    omega
  constructor
  · exact Even.sub_odd (even_two.pow_of_ne_zero hA) (Odd.pow (by decide))
  · intro h
    have h3 : (3 : ℤ) ∣ 3 ^ K := dvd_pow_self 3 hK.ne'
    have h4 : (3 : ℤ) ∣ 2 ^ prefixSum e K := by
      have e : (2 : ℤ) ^ prefixSum e K = delta K e + 3 ^ K := by unfold delta; ring
      rw [e]; exact dvd_add h h3
    have := Int.prime_three.dvd_of_dvd_pow h4
    omega

end Collatz.L1053
