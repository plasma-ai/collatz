/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/OrbitQuotient.lean -- helper module of the
proof of claim L1053: the quotient identity F/beta = sum x_i alpha^(c_i).

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.OrbitExists

open Polynomial

namespace Collatz.L1053

/-- The exponent `c_i = K E_i - A i` of `F`. -/
def cexp (K : ℕ) (e : ℕ → ℕ) (i : ℕ) : ℤ := (K : ℤ) * prefixSum e i - prefixSum e K * i

theorem cexp_succ (K : ℕ) (e : ℕ → ℕ) (i : ℕ) :
    cexp K e (i + 1) = cexp K e i + K * e i - prefixSum e K := by
  unfold cexp
  rw [prefixSum_succ]; push_cast; ring

theorem cexp_zero (K : ℕ) (e : ℕ → ℕ) : cexp K e 0 = 0 := by simp [cexp, prefixSum]

theorem cexp_K (K : ℕ) (e : ℕ → ℕ) : cexp K e K = 0 := by
  unfold cexp; ring

theorem bigF_eq_sum (K : ℕ) (e : ℕ → ℕ) (α : ℝ) :
    bigF K e α = ∑ i ∈ Finset.range K, α ^ cexp K e i := rfl

section Quot

variable {K : ℕ} (e : ℕ → ℕ) (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
  (hΔ : delta K e ≠ 0)
include hK hα0 hαK hΔ

omit hK hα0 in
theorem beta_ne_zero : α ^ prefixSum e K - 3 ≠ 0 := by
  intro h
  apply hΔ
  have h1 : α ^ prefixSum e K = 3 := by linarith
  have h2 : ((α ^ prefixSum e K) ^ K : ℝ) = 2 ^ prefixSum e K := by
    rw [← pow_mul, mul_comm, pow_mul, hαK]
  rw [h1] at h2
  unfold delta
  have : (3 : ℝ) ^ K = 2 ^ prefixSum e K := h2
  have : ((3 : ℤ) ^ K : ℤ) = 2 ^ prefixSum e K := by exact_mod_cast this
  linarith

omit hK in
theorem quotient_sum {x : ℕ → ℚ} (hx : IsOrbit K e x) :
    bigF K e α / (α ^ prefixSum e K - 3) =
      ∑ i ∈ Finset.range K, (x i : ℝ) * α ^ ((K : ℤ) * prefixSum e i - prefixSum e K * i) := by
  obtain ⟨hrec, hper⟩ := hx
  rw [div_eq_iff (beta_ne_zero e hαK hΔ)]
  show bigF K e α = (∑ i ∈ Finset.range K, (x i : ℝ) * α ^ cexp K e i) * (α ^ prefixSum e K - 3)
  set g : ℕ → ℝ := fun i => (x i : ℝ) * α ^ (cexp K e i + prefixSum e K) with hg
  have hperg : g K = g 0 := by
    simp only [hg, hper, cexp_K, cexp_zero]
  have hshift : ∑ i ∈ Finset.range K, g (i + 1) = ∑ i ∈ Finset.range K, g i := by
    have h1 := Finset.sum_range_succ' g K
    have h2 := Finset.sum_range_succ g K
    linarith
  have hterm : ∀ i ∈ Finset.range K, ((x i : ℝ) * α ^ cexp K e i) * 3 =
      g (i + 1) - α ^ cexp K e i := by
    intro i hi
    have hi' := Finset.mem_range.mp hi
    have h1 : (2 : ℝ) ^ e i * (x (i + 1) : ℝ) = 3 * (x i : ℝ) + 1 := by exact_mod_cast hrec i hi'
    have h2 : (2 : ℝ) ^ e i * α ^ cexp K e i = α ^ (cexp K e (i + 1) + prefixSum e K) := by
      rw [cexp_succ]
      have : α ^ (K * e i : ℕ) = (2 : ℝ) ^ e i := by rw [pow_mul, hαK]
      rw [← this, ← zpow_natCast, ← zpow_add₀ hα0.ne']
      congr 1; push_cast; ring
    calc ((x i : ℝ) * α ^ cexp K e i) * 3
        = (2 : ℝ) ^ e i * (x (i + 1) : ℝ) * α ^ cexp K e i - α ^ cexp K e i := by rw [h1]; ring
      _ = (x (i + 1) : ℝ) * ((2 : ℝ) ^ e i * α ^ cexp K e i) - α ^ cexp K e i := by ring
      _ = g (i + 1) - α ^ cexp K e i := by rw [h2]
  have hA : ∀ i : ℕ, (x i : ℝ) * α ^ cexp K e i * α ^ prefixSum e K = g i := by
    intro i
    simp only [hg]
    rw [mul_assoc, ← zpow_natCast, ← zpow_add₀ hα0.ne']
  rw [bigF_eq_sum, mul_sub, Finset.sum_mul, Finset.sum_mul]
  simp_rw [hA]
  rw [Finset.sum_congr rfl hterm, Finset.sum_sub_distrib, hshift]
  ring

end Quot

end Collatz.L1053
