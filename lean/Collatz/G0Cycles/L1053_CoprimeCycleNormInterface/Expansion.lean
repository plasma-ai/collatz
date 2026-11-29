/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/Expansion.lean -- helper module of the
proof of claim L1053: uniqueness of the expansions sum c_j alpha^j.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.FieldBasics

open Polynomial

namespace Collatz.L1053

/-- The polynomial `sum_{j<K} c_j X^j`. -/
noncomputable def expPoly (K : ℕ) (c : ℕ → ℚ) : ℚ[X] :=
  ∑ j ∈ Finset.range K, C (c j) * X ^ j

theorem expansion_eq_aeval (K : ℕ) (α : ℝ) (c : ℕ → ℚ) :
    expansion K α c = aeval α (expPoly K c) := by
  simp [expansion, expPoly, map_sum]

theorem coeff_expPoly {K : ℕ} (c : ℕ → ℚ) {j : ℕ} (hj : j < K) : (expPoly K c).coeff j = c j := by
  simp [expPoly, finsetSum_coeff, coeff_C_mul, coeff_X_pow, hj]

theorem degree_expPoly_lt (K : ℕ) (c : ℕ → ℚ) : (expPoly K c).degree < K := by
  have := degree_sum_fin_lt (fun i : Fin K => c i)
  simpa [expPoly, Finset.sum_range] using this

theorem expansion_eq_zero {K : ℕ} (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2) {c : ℕ → ℚ}
    (h : expansion K α c = 0) : ∀ j < K, c j = 0 := by
  intro j hj
  rw [expansion_eq_aeval] at h
  by_cases hp : expPoly K c = 0
  · rw [← coeff_expPoly c hj, hp]; simp
  · have h1 := minpoly.degree_le_of_ne_zero ℚ α hp h
    rw [minpoly_alpha hK hαK, degree_X_pow_sub_C hK] at h1
    exact absurd (lt_of_lt_of_le (degree_expPoly_lt K c) h1) (lt_irrefl _)

theorem expansion_sub (K : ℕ) (α : ℝ) (c c' : ℕ → ℚ) :
    expansion K α c - expansion K α c' = expansion K α (fun j => c j - c' j) := by
  simp [expansion, ← Finset.sum_sub_distrib, sub_mul]

theorem expansion_unique {K : ℕ} (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2) {c c' : ℕ → ℚ}
    (h : expansion K α c = expansion K α c') : ∀ j < K, c j = c' j := by
  intro j hj
  have := expansion_eq_zero hK hαK (c := fun j => c j - c' j)
    (by rw [← expansion_sub, h, sub_self]) j hj
  linarith

end Collatz.L1053
