/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/RingUnits.lean -- helper module of the
proof of claim L1053: units alpha^c in R.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.RootUnits

open Polynomial

namespace Collatz.L1053

theorem alpha_mem_ringR (α : ℝ) : α ∈ ringR α := Subring.subset_closure (by simp)

theorem half_mem_ringR (α : ℝ) : (1 / 2 : ℝ) ∈ ringR α := Subring.subset_closure (by simp)

section Basics

variable {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
include hK hα0 hαK

theorem alpha_inv_mem_ringR : α⁻¹ ∈ ringR α := by
  have h : α⁻¹ = α ^ (K - 1) * (1 / 2) := by
    have : α ^ (K - 1) * α = 2 := by rw [← pow_succ, Nat.sub_add_cancel hK, hαK]
    field_simp
    linarith
  rw [h]
  exact Subring.mul_mem _ (Subring.pow_mem _ (alpha_mem_ringR α) _)
    (half_mem_ringR α)

theorem alpha_zpow_mem_ringR (c : ℤ) : α ^ c ∈ ringR α := by
  rcases Int.eq_nat_or_neg c with ⟨m, rfl | rfl⟩
  · rw [zpow_natCast]; exact Subring.pow_mem _ (alpha_mem_ringR α) m
  · rw [zpow_neg, zpow_natCast, ← inv_pow]
    exact Subring.pow_mem _ (alpha_inv_mem_ringR hK hα0 hαK) m

end Basics

end Collatz.L1053
