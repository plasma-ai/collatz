/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/OrbitIff.lean -- helper module of the
proof of claim L1053: integrality of the normalized quotient coefficients.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.NormShiftF

open Polynomial

namespace Collatz.L1053

theorem int_of_mul_two_pow (x : ℚ) (q : ℕ) (n : ℤ) (h : x * 2 ^ q = n) (hd : Odd x.den) :
    ∃ m : ℤ, x = m := by
  have hx : x = (n : ℚ) / ((2 : ℤ) ^ q : ℤ) := by
    push_cast
    field_simp
    exact h
  have h1 : (x.den : ℤ) ∣ (2 : ℤ) ^ q := by
    have := Rat.den_dvd n ((2 : ℤ) ^ q)
    rw [Rat.divInt_eq_div, ← hx] at this
    exact this
  have h2 : x.den ∣ 2 ^ q := by exact_mod_cast h1
  have h3 : Nat.Coprime x.den (2 ^ q) := Nat.Coprime.pow_right _ (Nat.coprime_two_right.mpr hd)
  have h4 : x.den = 1 := Nat.Coprime.eq_one_of_dvd h3 h2
  exact ⟨x.num, ((Rat.den_eq_one_iff x).mp h4).symm⟩

section OrbitIff

variable {K : ℕ} (e : ℕ → ℕ) (hK : 0 < K) (he : ∀ i < K, 1 ≤ e i) {α : ℝ} (hα0 : 0 < α)
  (hαK : α ^ K = 2) (hcop : Nat.Coprime (prefixSum e K) K) (hΔ : delta K e ≠ 0)
include hK he hα0 hαK hcop hΔ

theorem orbit_iff {x : ℕ → ℚ} (hx : IsOrbit K e x) {cF : ℕ → ℚ}
    (hF : bigF K e α = expansion K α cF) :
    (∃ n : ℕ → ℤ, α ^ (-normShift K cF) * (bigF K e α / (α ^ prefixSum e K - 3)) =
        expansionInt K α n) ↔ ∀ i < K, ∃ m : ℤ, x i = m := by
  have hKz : (0 : ℤ) < K := by exact_mod_cast hK
  set v := normShift K cF with hv
  have hvle : ∀ i ∈ Finset.range K, v ≤ cexp K e i := fun i hi =>
    normShift_F_le e hK hα0 hαK hcop hF i (Finset.mem_range.mp hi)
  have hq := quotient_sum e hα0 hαK hΔ hx
  have hnorm := normalize_expansion hK hα0 hαK (Finset.range K) x (cexp K e) v hvle
  have hq' : α ^ (-v) * (bigF K e α / (α ^ prefixSum e K - 3)) = expansion K α
      (fun r => ∑ j ∈ Finset.range K,
        if (cexp K e j - v).toNat % K = r then x j * 2 ^ ((cexp K e j - v).toNat / K) else 0) := by
    rw [hq, ← hnorm]; rfl
  rw [hq']
  have hodd := orbit_odd hK e he hx
  have hnum : ∀ j < K, (∃ m : ℤ, x j = m) → x j = ((x j).num : ℚ) := by
    rintro j - ⟨m, hm⟩
    rw [hm]; simp
  constructor
  · rintro ⟨n, hn⟩ i hi
    have hcoef := expansion_unique hK hαK (c := fun r => ∑ j ∈ Finset.range K,
        if (cexp K e j - v).toNat % K = r then x j * 2 ^ ((cexp K e j - v).toNat / K) else 0)
      (c' := fun r => (n r : ℚ)) (by rw [hn]; unfold expansion expansionInt; push_cast; rfl)
    set r := (cexp K e i - v).toNat % K with hr
    have hrK : r < K := Nat.mod_lt _ hK
    have hnn : ∀ j ∈ Finset.range K, 0 ≤ cexp K e j - v := fun j hj => by
      have := hvle j hj; omega
    have hcr := hcoef r hrK
    rw [Finset.sum_eq_single i] at hcr
    · have hc2 : (if (cexp K e i - v).toNat % K = r then x i * 2 ^ ((cexp K e i - v).toNat / K)
          else 0) = x i * 2 ^ ((cexp K e i - v).toNat / K) := by simp [hr]
      rw [hc2] at hcr
      refine int_of_mul_two_pow (x i) ((cexp K e i - v).toNat / K) (n r) ?_ (hodd i hi).2
      simpa using hcr
    · intro j hj hne
      rw [ite_eq_right_iff]
      intro hjr
      exfalso
      apply hne
      have hj' := Finset.mem_range.mp hj
      have hmod : ((cexp K e j - v).toNat : ℤ) % K = ((cexp K e i - v).toNat : ℤ) % K := by
        have h1 : (((cexp K e j - v).toNat % K : ℕ) : ℤ) = (((cexp K e i - v).toNat % K : ℕ) : ℤ) := by
          rw [hjr]
        push_cast at h1
        exact h1
      have hd : (K : ℤ) ∣ ((cexp K e j - v).toNat : ℤ) - ((cexp K e i - v).toNat : ℤ) :=
        Int.dvd_of_emod_eq_zero (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hmod)
      rw [Int.toNat_of_nonneg (hnn j hj), Int.toNat_of_nonneg (hnn i (Finset.mem_range.mpr hi))] at hd
      exact cexp_dvd_inj e hcop hj' hi (by simpa using hd)
    · intro h; exact absurd (Finset.mem_range.mpr hi) h
  · intro h
    refine ⟨fun r => ∑ j ∈ Finset.range K,
      if (cexp K e j - v).toNat % K = r then (x j).num * 2 ^ ((cexp K e j - v).toNat / K) else 0, ?_⟩
    unfold expansion expansionInt
    refine Finset.sum_congr rfl fun r _ => ?_
    push_cast
    congr 1
    refine Finset.sum_congr rfl fun j hj => ?_
    have := hnum j (Finset.mem_range.mp hj) (h j (Finset.mem_range.mp hj))
    split_ifs
    · have h' : ((x j : ℚ) : ℝ) = (((x j).num : ℤ) : ℝ) := by exact_mod_cast this
      push_cast; rw [h']
    · simp

end OrbitIff

end Collatz.L1053
