/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/NormalizeF.lean -- helper module of the
proof of claim L1053: the normalization f* of an element f.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.Normalize

open Polynomial

namespace Collatz.L1053

theorem normShift_spec {K : ℕ} {c : ℕ → ℚ} (hne : ∃ j < K, c j ≠ 0) :
    (∃ j0 < K, c j0 ≠ 0 ∧ normShift K c = K * padicValRat 2 (c j0) + j0) ∧
      ∀ j < K, c j ≠ 0 → normShift K c ≤ K * padicValRat 2 (c j) + j := by
  have hfin : {z : ℤ | ∃ j < K, c j ≠ 0 ∧ z = K * padicValRat 2 (c j) + j}.Finite := by
    refine ((Set.finite_Iio K).image (fun j : ℕ => (K : ℤ) * padicValRat 2 (c j) + j)).subset ?_
    rintro z ⟨j, hj, -, rfl⟩
    exact ⟨j, hj, rfl⟩
  obtain ⟨j1, hj1, hc1⟩ := hne
  have hnonempty : {z : ℤ | ∃ j < K, c j ≠ 0 ∧ z = K * padicValRat 2 (c j) + j}.Nonempty :=
    ⟨_, j1, hj1, hc1, rfl⟩
  constructor
  · have := Int.csInf_mem hnonempty hfin.bddBelow
    exact this
  · intro j hj hcj
    exact csInf_le hfin.bddBelow ⟨j, hj, hcj, rfl⟩

theorem normalize_f {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
    {c : ℕ → ℚ} {s : ℕ} {n : ℕ → ℤ} (hc : ∀ j < K, c j = n j / 2 ^ s)
    (hne : ∃ j < K, c j ≠ 0) :
    ∃ m : ℕ → ℤ, α ^ (-normShift K c) * expansion K α c = expansionInt K α m ∧ Odd (m 0) := by
  have hdec : ∀ j : ℕ, ∃ (a o : ℤ), (j < K → c j ≠ 0 → Odd o ∧ c j = (o : ℚ) * 2 ^ a) := by
    intro j
    by_cases h : j < K ∧ c j ≠ 0
    · obtain ⟨a, o, ho, hco⟩ := dyadic_decomp h.2 (hc j h.1)
      exact ⟨a, o, fun _ _ => ⟨ho, hco⟩⟩
    · exact ⟨0, 0, fun h1 h2 => absurd ⟨h1, h2⟩ h⟩
  choose a o hao using hdec
  set S : Finset ℕ := (Finset.range K).filter (fun j => c j ≠ 0) with hS
  have hmemS : ∀ j, j ∈ S ↔ j < K ∧ c j ≠ 0 := by
    intro j; simp [hS]
  have hval : ∀ j ∈ S, padicValRat 2 (c j) = a j := by
    intro j hj
    obtain ⟨hj1, hj2⟩ := (hmemS j).mp hj
    obtain ⟨ho, hco⟩ := hao j hj1 hj2
    rw [hco]; exact padicValRat_odd_mul_zpow _ ho _
  obtain ⟨⟨j0, hj0, hc0, hv0⟩, hmin⟩ := normShift_spec hne
  set v := normShift K c with hv
  set d : ℕ → ℤ := fun j => K * a j + j with hd
  have hvd : ∀ j ∈ S, v ≤ d j := by
    intro j hj
    obtain ⟨hj1, hj2⟩ := (hmemS j).mp hj
    have := hmin j hj1 hj2
    rw [hval j hj] at this
    exact this
  have hj0S : j0 ∈ S := (hmemS j0).mpr ⟨hj0, hc0⟩
  have hvj0 : v = d j0 := by
    rw [hv0, hval j0 hj0S]
  -- the expansion as a sum of monomials
  have hf : expansion K α c = ∑ j ∈ S, ((o j : ℚ) : ℝ) * α ^ (d j) := by
    unfold expansion
    rw [hS, Finset.sum_filter]
    refine Finset.sum_congr rfl fun j hj => ?_
    have hjK := Finset.mem_range.mp hj
    by_cases hcj : c j = 0
    · simp [hcj]
    · obtain ⟨ho, hco⟩ := hao j hjK hcj
      simp only [hcj, ne_eq, not_false_eq_true, ↓reduceIte]
      rw [hco]
      simp only [hd]
      rw [zpow_add₀ hα0.ne', zpow_mul, zpow_natCast]
      rw [hαK, zpow_natCast]
      push_cast
      ring
  have hnorm := normalize_expansion hK hα0 hαK S (fun j => (o j : ℚ)) d v hvd
  refine ⟨fun r => ∑ j ∈ S, if (d j - v).toNat % K = r then o j * 2 ^ ((d j - v).toNat / K) else 0,
    ?_, ?_⟩
  · rw [hf, hnorm]
    unfold expansion expansionInt
    refine Finset.sum_congr rfl fun r _ => ?_
    push_cast
    congr 1
    refine Finset.sum_congr rfl fun j _ => ?_
    split_ifs <;> push_cast <;> rfl
  · beta_reduce
    have hT0 : (d j0 - v).toNat = 0 := by rw [hvj0]; simp
    rw [Finset.sum_eq_single j0]
    · rw [hT0]; simpa using (hao j0 hj0 hc0).1
    · intro j hj hne0
      rw [ite_eq_right_iff]
      intro hmod
      exfalso
      obtain ⟨hj1, hj2⟩ := (hmemS j).mp hj
      have h1 : (K : ℤ) ∣ d j - v := by
        have h2 : ((d j - v).toNat : ℤ) = d j - v := Int.toNat_of_nonneg (by have := hvd j hj; omega)
        rw [← h2]
        exact Int.natCast_dvd_natCast.mpr (Nat.dvd_of_mod_eq_zero hmod)
      rw [hvj0] at h1
      have h3 : (K : ℤ) ∣ (j : ℤ) - j0 := by
        have : d j - d j0 = K * (a j - a j0) + ((j : ℤ) - j0) := by simp only [hd]; ring
        rw [this] at h1
        exact (dvd_add_right (dvd_mul_right _ _)).mp h1
      apply hne0
      have h4 : |(j : ℤ) - j0| < K := by
        rw [abs_lt]; constructor <;> omega
      have := Int.eq_zero_of_abs_lt_dvd h3 h4
      omega
    · intro h; exact absurd hj0S h

end Collatz.L1053
