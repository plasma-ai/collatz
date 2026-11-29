/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/NormShiftF.lean -- helper module of the
proof of claim L1053: the shift of F is at most every exponent.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.Residues

open Polynomial

namespace Collatz.L1053

theorem normShift_F_le {K : ℕ} (e : ℕ → ℕ) (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
    (hcop : Nat.Coprime (prefixSum e K) K) {cF : ℕ → ℚ}
    (hF : bigF K e α = expansion K α cF) : ∀ i < K, normShift K cF ≤ cexp K e i := by
  intro i hi
  have hKz : (0 : ℤ) < K := by exact_mod_cast hK
  have h1 := sum_alpha_zpow_eq_expansion hK hα0 hαK (Finset.range K) (cexp K e) (fun _ => 1)
  have h2 : bigF K e α = expansion K α (fun r => ∑ j ∈ Finset.range K,
      if (cexp K e j % K).toNat = r then (1 : ℚ) * (2 : ℚ) ^ (cexp K e j / K) else 0) := by
    rw [← h1, bigF_eq_sum]; simp
  have hcoef := expansion_unique hK hαK (h2.symm.trans hF)
  set r := (cexp K e i % K).toNat with hr
  have hrK : r < K := by
    have := Int.emod_lt_of_pos (cexp K e i) hKz
    omega
  have hr0 : (r : ℤ) = cexp K e i % K := Int.toNat_of_nonneg (Int.emod_nonneg _ hKz.ne')
  have hcr : cF r = (2 : ℚ) ^ (cexp K e i / K) := by
    rw [← hcoef r hrK]
    rw [Finset.sum_eq_single i]
    · simp [hr]
    · intro j hj hne
      rw [ite_eq_right_iff]
      intro hjr
      exfalso
      apply hne
      have hj' := Finset.mem_range.mp hj
      have hmod : cexp K e j % K = cexp K e i % K := by
        have := Int.toNat_of_nonneg (Int.emod_nonneg (cexp K e j) hKz.ne')
        omega
      have hd : (K : ℤ) ∣ cexp K e j - cexp K e i :=
        Int.dvd_of_emod_eq_zero (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hmod)
      exact cexp_dvd_inj e hcop hj' hi hd
    · intro h; exact absurd (Finset.mem_range.mpr hi) h
  have hne : cF r ≠ 0 := by rw [hcr]; exact zpow_ne_zero _ (by norm_num)
  have := (normShift_spec ⟨r, hrK, hne⟩).2 r hrK hne
  rw [hcr, padicValRat_two_zpow, hr0] at this
  have h3 : (K : ℤ) * (cexp K e i / K) + cexp K e i % K = cexp K e i := Int.mul_ediv_add_emod _ _
  linarith

end Collatz.L1053
