/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/RingMembership.lean -- helper module of the
proof of claim L1053: membership in R = Z[1/2][alpha].

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.NormOdd

open Polynomial

namespace Collatz.L1053

theorem mem_ringR_iff (α : ℝ) (x : ℝ) :
    x ∈ ringR α ↔ ∃ (s : ℕ) (p : ℤ[X]), x = aeval α p / 2 ^ s := by
  constructor
  · intro hx
    unfold ringR at hx
    induction hx using Subring.closure_induction with
    | mem x hx =>
      rcases hx with rfl | rfl
      · exact ⟨1, 1, by simp⟩
      · exact ⟨0, X, by simp⟩
    | zero => exact ⟨0, 0, by simp⟩
    | one => exact ⟨0, 1, by simp⟩
    | add x y _ _ hx hy =>
      obtain ⟨s, p, rfl⟩ := hx
      obtain ⟨t, q, rfl⟩ := hy
      refine ⟨s + t, p * 2 ^ t + q * 2 ^ s, ?_⟩
      simp only [map_add, map_mul, map_pow, map_ofNat]
      field_simp
      ring
    | neg x _ hx =>
      obtain ⟨s, p, rfl⟩ := hx
      exact ⟨s, -p, by simp [neg_div]⟩
    | mul x y _ _ hx hy =>
      obtain ⟨s, p, rfl⟩ := hx
      obtain ⟨t, q, rfl⟩ := hy
      refine ⟨s + t, p * q, ?_⟩
      simp only [map_mul]
      rw [pow_add]; field_simp
  · rintro ⟨s, p, rfl⟩
    have hα : α ∈ ringR α := Subring.subset_closure (by simp)
    have h2 : (1 / 2 : ℝ) ∈ ringR α := Subring.subset_closure (by simp)
    have hp : aeval α p ∈ ringR α := by
      rw [aeval_eq_sum_range]
      exact Subring.sum_mem _ fun i _ => Subring.zsmul_mem _ (Subring.pow_mem _ hα i) _
    have : aeval α p / 2 ^ s = aeval α p * (1 / 2) ^ s := by
      rw [one_div, inv_pow, div_eq_mul_inv]
    rw [this]
    exact Subring.mul_mem _ hp (Subring.pow_mem _ h2 s)

end Collatz.L1053
