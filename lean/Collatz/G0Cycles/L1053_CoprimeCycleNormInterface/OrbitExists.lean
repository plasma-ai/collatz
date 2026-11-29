/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/OrbitExists.lean -- helper module of the
proof of claim L1053: existence of the rational periodic orbit.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.OrbitOdd

open Polynomial

namespace Collatz.L1053

/-- The partial sums `sum_{j<i} 3^(i-1-j) 2^(E_j)` (so `rho = rhoPart K`). -/
def rhoPart (e : ℕ → ℕ) (i : ℕ) : ℤ :=
  ∑ j ∈ Finset.range i, 3 ^ (i - 1 - j) * 2 ^ prefixSum e j

theorem rhoPart_succ (e : ℕ → ℕ) (i : ℕ) :
    rhoPart e (i + 1) = 3 * rhoPart e i + 2 ^ prefixSum e i := by
  unfold rhoPart
  rw [Finset.sum_range_succ, Finset.mul_sum]
  simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul]
  congr 1
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj' : j < i := Finset.mem_range.mp hj
  have : i - j = (i - 1 - j) + 1 := by omega
  rw [this, pow_succ]; ring

/-- The rational periodic orbit: `x_0 = rho / Delta`, `x_(i+1) = (3 x_i + 1) / 2^(e_i)`. -/
noncomputable def orbitSeq (K : ℕ) (e : ℕ → ℕ) : ℕ → ℚ
  | 0 => (rho K e : ℚ) / (delta K e : ℚ)
  | (i + 1) => (3 * orbitSeq K e i + 1) / 2 ^ e i

theorem orbitSeq_closed (K : ℕ) (e : ℕ → ℕ) (i : ℕ) :
    (2 : ℚ) ^ prefixSum e i * orbitSeq K e i =
      3 ^ i * orbitSeq K e 0 + (rhoPart e i : ℚ) := by
  induction i with
  | zero => simp [rhoPart, prefixSum]
  | succ i ih =>
    have h2 : (2 : ℚ) ^ e i ≠ 0 := by positivity
    have : orbitSeq K e (i + 1) = (3 * orbitSeq K e i + 1) / 2 ^ e i := rfl
    rw [this, prefixSum_succ, pow_add, rhoPart_succ]
    push_cast
    field_simp
    linear_combination 3 * ih

theorem exists_orbit {K : ℕ} (e : ℕ → ℕ) (hΔ : delta K e ≠ 0) (he : ∀ i < K, 1 ≤ e i) :
    ∃ x : ℕ → ℚ, IsOrbit K e x := by
  refine ⟨orbitSeq K e, fun i _ => ?_, ?_⟩
  · have : orbitSeq K e (i + 1) = (3 * orbitSeq K e i + 1) / 2 ^ e i := rfl
    rw [this]
    field_simp
  · have h := orbitSeq_closed K e K
    have hρ : (rhoPart e K : ℚ) = (rho K e : ℚ) := rfl
    have hΔq : (delta K e : ℚ) ≠ 0 := by exact_mod_cast hΔ
    have h2 : (2 : ℚ) ^ prefixSum e K ≠ 0 := by positivity
    apply mul_left_cancel₀ h2
    rw [h, hρ]
    have hx0 : orbitSeq K e 0 = (rho K e : ℚ) / (delta K e : ℚ) := rfl
    have hΔ' : (delta K e : ℚ) = 2 ^ prefixSum e K - 3 ^ K := by unfold delta; push_cast; ring
    rw [hx0]
    field_simp
    rw [hΔ']
    ring

end Collatz.L1053
