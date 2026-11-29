/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/FieldBasics.lean -- helper module of the
proof of claim L1053: irreducibility of X^K - 2 and the minimal polynomial of alpha.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.Statement

open Polynomial

namespace Collatz.L1053

section Field

variable {K : ℕ} (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2)

theorem irreducible_XK_int (hK : 0 < K) : Irreducible (X ^ K - C (2 : ℤ)) := by
  have hmon : (X ^ K - C (2 : ℤ)).Monic := monic_X_pow_sub_C _ hK.ne'
  apply irreducible_of_eisenstein_criterion (P := Ideal.span {(2 : ℤ)})
  · rw [Ideal.span_singleton_prime (by norm_num)]; exact Int.prime_two
  · rw [hmon.leadingCoeff]; simp [Ideal.mem_span_singleton]
  · intro n hn
    rw [degree_X_pow_sub_C hK] at hn
    have hnK : n < K := by exact_mod_cast hn
    rw [coeff_sub, coeff_X_pow, coeff_C]
    by_cases h0 : n = 0
    · subst h0; simp [hK.ne'.symm, Ideal.mem_span_singleton]
    · simp [h0, hnK.ne]
  · rw [degree_X_pow_sub_C hK]; exact_mod_cast hK
  · rw [coeff_sub, coeff_X_pow, coeff_C]
    simp [hK.ne'.symm, Ideal.span_singleton_pow, Ideal.mem_span_singleton]
  · exact hmon.isPrimitive

theorem irreducible_XK (hK : 0 < K) : Irreducible (X ^ K - C (2 : ℚ) : ℚ[X]) := by
  have h := irreducible_XK_int hK
  have hprim : (X ^ K - C (2 : ℤ)).IsPrimitive := (monic_X_pow_sub_C _ hK.ne').isPrimitive
  have := (hprim.irreducible_iff_irreducible_map_fraction_map (K := ℚ)).mp h
  have h2 : (X ^ K - C (2 : ℤ)).map (algebraMap ℤ ℚ) = X ^ K - C (2 : ℚ) := by
    simp [map_ofNat]
  rwa [h2] at this

theorem minpoly_alpha (hK : 0 < K) (hαK : α ^ K = 2) : minpoly ℚ α = X ^ K - C (2 : ℚ) := by
  symm
  apply minpoly.eq_of_irreducible_of_monic (irreducible_XK hK)
  · simp [hαK]
  · exact monic_X_pow_sub_C _ hK.ne'

end Field

end Collatz.L1053
