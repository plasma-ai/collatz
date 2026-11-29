/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/Residues.lean -- helper module of the
proof of claim L1053: distinct residues of the exponents c_i.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.OrbitQuotient

open Polynomial

namespace Collatz.L1053

theorem cexp_dvd_inj {K : ℕ} (e : ℕ → ℕ) (hcop : Nat.Coprime (prefixSum e K) K) {i i' : ℕ}
    (hi : i < K) (hi' : i' < K) (h : (K : ℤ) ∣ cexp K e i - cexp K e i') : i = i' := by
  have h1 : (K : ℤ) ∣ (prefixSum e K : ℤ) * ((i : ℤ) - i') := by
    have : (prefixSum e K : ℤ) * ((i : ℤ) - i') =
        (K : ℤ) * ((prefixSum e i : ℤ) - prefixSum e i') - (cexp K e i - cexp K e i') := by
      unfold cexp; ring
    rw [this]
    exact dvd_sub (dvd_mul_right _ _) h
  have hc : IsCoprime (K : ℤ) (prefixSum e K : ℤ) := by
    rw [Nat.isCoprime_iff_coprime]; exact hcop.symm
  have h2 : (K : ℤ) ∣ (i : ℤ) - i' := hc.dvd_of_dvd_mul_left h1
  have h3 : |(i : ℤ) - i'| < K := by rw [abs_lt]; constructor <;> omega
  have := Int.eq_zero_of_abs_lt_dvd h2 h3
  omega

theorem alpha_zpow_split {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2) (c : ℤ) :
    α ^ c = (2 : ℝ) ^ (c / K) * α ^ ((c % K).toNat) := by
  have hKz : (K : ℤ) ≠ 0 := by exact_mod_cast hK.ne'
  have h1 : c = (K : ℤ) * (c / K) + c % K := (Int.mul_ediv_add_emod c K).symm
  have h2 : (0 : ℤ) ≤ c % K := Int.emod_nonneg c hKz
  conv_lhs => rw [h1]
  rw [zpow_add₀ hα0.ne', zpow_mul, zpow_natCast, hαK, ← zpow_natCast α, Int.toNat_of_nonneg h2]

theorem sum_alpha_zpow_eq_expansion {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
    (ι : Finset ℕ) (T : ℕ → ℤ) (u : ℕ → ℚ) :
    ∑ j ∈ ι, (u j : ℝ) * α ^ (T j) =
      expansion K α (fun r => ∑ j ∈ ι,
        if (T j % K).toNat = r then u j * (2 : ℚ) ^ (T j / K) else 0) := by
  unfold expansion
  have h1 : ∀ r : ℕ, (((∑ j ∈ ι, if (T j % K).toNat = r then u j * (2 : ℚ) ^ (T j / K) else 0 : ℚ)) : ℝ) *
      α ^ r =
      ∑ j ∈ ι, if (T j % K).toNat = r then (u j : ℝ) * 2 ^ (T j / K) * α ^ r else 0 := by
    intro r
    push_cast
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun j _ => ?_
    split_ifs <;> simp
  simp_rw [h1]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hlt : (T j % K).toNat < K := by
    have := Int.emod_lt_of_pos (T j) (by exact_mod_cast hK : (0 : ℤ) < K)
    omega
  have hmem : (T j % K).toNat ∈ Finset.range K := Finset.mem_range.mpr hlt
  rw [Finset.sum_ite_eq]
  simp only [hmem, ↓reduceIte]
  rw [alpha_zpow_split hK hα0 hαK]
  ring

end Collatz.L1053
