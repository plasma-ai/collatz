/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/Normalize.lean -- helper module of the
proof of claim L1053: normalization identities for sums of monomials.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.Dyadic

open Polynomial

namespace Collatz.L1053

theorem alpha_pow_split {K : ℕ} {α : ℝ} (hαK : α ^ K = 2) (T : ℕ) :
    α ^ T = 2 ^ (T / K) * α ^ (T % K) := by
  conv_lhs => rw [← Nat.div_add_mod T K, pow_add, pow_mul, hαK]

theorem sum_alpha_pow_eq_expansion {K : ℕ} (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2)
    (ι : Finset ℕ) (T : ℕ → ℕ) (u : ℕ → ℚ) :
    ∑ j ∈ ι, (u j : ℝ) * α ^ T j =
      expansion K α (fun r => ∑ j ∈ ι, if T j % K = r then u j * 2 ^ (T j / K) else 0) := by
  unfold expansion
  have h1 : ∀ r : ℕ, (((∑ j ∈ ι, if T j % K = r then u j * 2 ^ (T j / K) else 0 : ℚ)) : ℝ) * α ^ r =
      ∑ j ∈ ι, if T j % K = r then (u j : ℝ) * 2 ^ (T j / K) * α ^ r else 0 := by
    intro r
    push_cast
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun j _ => ?_
    split_ifs <;> simp
  simp_rw [h1]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hmem : T j % K ∈ Finset.range K := Finset.mem_range.mpr (Nat.mod_lt _ hK)
  rw [Finset.sum_ite_eq]
  simp only [hmem, ↓reduceIte]
  rw [alpha_pow_split hαK]
  ring

theorem normalize_expansion {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
    (ι : Finset ℕ) (u : ℕ → ℚ) (d : ℕ → ℤ) (v : ℤ) (hv : ∀ j ∈ ι, v ≤ d j) :
    α ^ (-v) * ∑ j ∈ ι, (u j : ℝ) * α ^ (d j) =
      expansion K α (fun r => ∑ j ∈ ι,
        if (d j - v).toNat % K = r then u j * 2 ^ ((d j - v).toNat / K) else 0) := by
  rw [← sum_alpha_pow_eq_expansion hK hαK, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j hj => ?_
  have h := hv j hj
  have h1 : α ^ (-v) * α ^ (d j) = α ^ ((d j - v).toNat) := by
    rw [← zpow_add₀ hα0.ne', ← zpow_natCast, Int.toNat_of_nonneg (by omega)]
    congr 1; ring
  rw [← h1]; ring

end Collatz.L1053
