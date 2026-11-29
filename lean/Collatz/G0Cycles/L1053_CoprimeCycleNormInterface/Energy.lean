/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/Energy.lean -- helper module of the
proof of claim L1053: the energy E(f) as a power of the coefficient mean square.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.OddPart

open Polynomial

namespace Collatz.L1053

section Energy

variable {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
include hK hα0 hαK

theorem alpha_eq_rpow : α = (2 : ℝ) ^ ((1 : ℝ) / K) := by
  have hKne : (K : ℝ) ≠ 0 := by exact_mod_cast hK.ne'
  rw [← hαK, ← Real.rpow_natCast, ← Real.rpow_mul hα0.le]
  field_simp
  simp

theorem four_rpow_div (x : ℝ) : (4 : ℝ) ^ (x / K) = α ^ (2 * x) := by
  rw [alpha_eq_rpow hK hα0 hαK, ← Real.rpow_mul (by norm_num)]
  have : (4 : ℝ) = 2 ^ (2 : ℝ) := by norm_num
  rw [this, ← Real.rpow_mul (by norm_num)]
  congr 1
  ring

theorem energy_rpow_eq (c : ℕ → ℚ) :
    energy K c ^ ((K : ℝ) / 2) =
      (2 : ℝ) ^ (-normShift K c) *
        (∑ j ∈ Finset.range K, (c j : ℝ) ^ 2 * α ^ (2 * j)) ^ ((K : ℝ) / 2) := by
  set v := normShift K c with hv
  have hy0 : 0 ≤ α ^ (-v) := (zpow_pos hα0 _).le
  have hS0 : 0 ≤ ∑ j ∈ Finset.range K, (c j : ℝ) ^ 2 * α ^ (2 * j) :=
    Finset.sum_nonneg fun j _ => by positivity
  have h1 : energy K c = (α ^ (-v)) ^ 2 * ∑ j ∈ Finset.range K, (c j : ℝ) ^ 2 * α ^ (2 * j) := by
    unfold energy
    rw [← hv, four_rpow_div hK hα0 hαK]
    congr 1
    · rw [← zpow_natCast, ← zpow_mul, ← Real.rpow_intCast]
      congr 1
      push_cast; ring
    · refine Finset.sum_congr rfl fun j _ => ?_
      rw [four_rpow_div hK hα0 hαK]
      have : (2 : ℝ) * (j : ℝ) = ((2 * j : ℕ) : ℝ) := by push_cast; ring
      rw [this, Real.rpow_natCast]
  rw [h1, Real.mul_rpow (by positivity) hS0]
  congr 1
  rw [← Real.rpow_natCast, ← Real.rpow_mul hy0]
  have : (2 : ℝ) * (K / 2) = K := by ring
  rw [Nat.cast_ofNat, this, Real.rpow_natCast, ← zpow_natCast, ← zpow_mul, mul_comm, zpow_mul,
    zpow_natCast, hαK]

end Energy

end Collatz.L1053
