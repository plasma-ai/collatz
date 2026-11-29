/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/NormInterface.lean -- helper module of the
proof of claim L1053: the norm interface part.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.Energy

open Polynomial

namespace Collatz.L1053

section Interface

variable {K : ℕ} (e : ℕ → ℕ) (hK : 0 < K) (he : ∀ i < K, 1 ≤ e i) {α : ℝ} (hα0 : 0 < α)
  (hαK : α ^ K = 2) (hcop : Nat.Coprime (prefixSum e K) K)
include hK he hα0 hαK hcop

theorem norm_interface_part : normInterface K e α := by
  intro h g f c hf hfc hf0 hdiv
  obtain ⟨hFmem, hiff⟩ := divisibility_part e hK he hα0 hαK hcop
  obtain ⟨r0, hr0, hFr⟩ := hiff.mp hdiv
  have hβR : (α ^ prefixSum e K - 3) ∈ ringR α := (betaR α (prefixSum e K)).2
  have hrr : (h : ℝ) * r0 + g ∈ ringR α := Subring.add_mem _ (Subring.mul_mem _ h.2 hr0) g.2
  have hfβ : f = (α ^ prefixSum e K - 3) * ((h : ℝ) * r0 + g) := by
    rw [hf, hFr]; ring
  have hfR : f ∈ ringR α := by rw [hfβ]; exact Subring.mul_mem _ hβR hrr
  obtain ⟨s, n, hn⟩ := ringR_expansion hK hαK hfR
  have hc : ∀ j < K, c j = n j / 2 ^ s := by
    have : expansion K α c = expansion K α (fun j => (n j : ℚ) / 2 ^ s) := by
      rw [← hfc, hn]
      unfold expansion expansionInt
      rw [Finset.sum_div]
      refine Finset.sum_congr rfl fun j _ => ?_
      push_cast; ring
    exact expansion_unique hK hαK this
  have hne : ∃ j < K, c j ≠ 0 := by
    by_contra hcon
    push Not at hcon
    apply hf0
    rw [hfc]
    unfold expansion
    exact Finset.sum_eq_zero fun j hj => by simp [hcon j (Finset.mem_range.mp hj)]
  obtain ⟨m, hm, hodd⟩ := normalize_f hK hα0 hαK hc hne
  have hnorm_eq : normalized K α c f = expansionInt K α m := by
    unfold normalized; rw [hfc]; exact hm
  obtain ⟨N, hN, hNodd⟩ := normQ_odd hK hαK m hodd
  have hN' : normQ α (normalized K α c f) = N := by rw [hnorm_eq]; exact hN
  have hfL : normalized K α c f ∈ IntermediateField.adjoin ℚ {α} := by
    rw [hnorm_eq, expansionInt_eq_aeval]; exact aeval_int_mem_adjoin _
  have hΔodd := (delta_facts e hK he).1
  -- the divisibility `Δ ∣ N`
  have hdvd : delta K e ∣ N := by
    have hβL : (α ^ prefixSum e K - 3) ∈ IntermediateField.adjoin ℚ {α} := ringR_mem_adjoin hβR
    have hhs : α ^ (-normShift K c) * ((h : ℝ) * r0 + g) ∈ ringR α :=
      Subring.mul_mem _ (alpha_zpow_mem_ringR hK hα0 hαK _) hrr
    have hfstar : normalized K α c f =
        (α ^ prefixSum e K - 3) * (α ^ (-normShift K c) * ((h : ℝ) * r0 + g)) := by
      unfold normalized; rw [hfβ]; ring
    have hmul : normQ α (normalized K α c f) =
        normQ α (α ^ prefixSum e K - 3) * normQ α (α ^ (-normShift K c) * ((h : ℝ) * r0 + g)) := by
      rw [hfstar]; exact normQ_mul hβL (ringR_mem_adjoin hhs)
    have hβint : IsIntegral ℤ (α ^ prefixSum e K - 3) := by
      have := isIntegral_aeval_int hK hαK (X ^ prefixSum e K - C (3 : ℤ))
      simpa [map_ofNat] using this
    obtain ⟨Nb, hNb⟩ := normQ_int_of_isIntegral hβL hβint
    have habs : |Nb| = |delta K e| := by
      have h1 := abs_normQ_beta hK hα0 hαK hcop
      rw [hNb] at h1
      have h2 : (|(Nb : ℝ)|) = |((delta K e : ℤ) : ℝ)| := by
        have : (((|(Nb : ℚ)| : ℚ)) : ℝ) = |(Nb : ℝ)| := by push_cast; rfl
        rw [← this, h1]; unfold delta; push_cast; rfl
      exact_mod_cast h2
    obtain ⟨s2, M2, hM2⟩ := normQ_ringR_dyadic hK hαK hhs
    have hprod : (N : ℚ) * 2 ^ s2 = (Nb : ℚ) * M2 := by
      rw [← hN', hmul, hNb, mul_assoc, hM2]
    have hint : N * 2 ^ s2 = Nb * M2 := by exact_mod_cast hprod
    have hΔNb : delta K e ∣ Nb := by
      rcases abs_eq_abs.mp habs with h1 | h1
      · rw [h1]
      · rw [h1]; exact (dvd_neg).mpr dvd_rfl
    have h3 : delta K e ∣ N * 2 ^ s2 := by rw [hint]; exact Dvd.dvd.mul_right hΔNb _
    exact (hΔodd.isCoprime_two.pow_right).dvd_of_dvd_mul_right h3
  have hfv : f = α ^ normShift K c * normalized K α c f := by
    unfold normalized
    rw [← mul_assoc, ← zpow_add₀ hα0.ne']
    simp
  have habsf : |normQ α f| = 2 ^ normShift K c * |(N : ℚ)| := by
    calc |normQ α f| = |normQ α (α ^ normShift K c * normalized K α c f)| := by rw [← hfv]
      _ = 2 ^ normShift K c * |normQ α (normalized K α c f)| :=
          abs_normQ_zpow_mul hK hα0 hαK hfL _
      _ = 2 ^ normShift K c * |(N : ℚ)| := by rw [hN']
  have hM : Odd N.natAbs := Int.natAbs_odd.mpr hNodd
  have hMabs : ((N.natAbs : ℕ) : ℚ) = |(N : ℚ)| := by
    rw [Nat.cast_natAbs, Int.cast_abs]
  have hodd_eq : oddPart |normQ α f| = N.natAbs := by
    rw [habsf, ← hMabs]
    exact oddPart_zpow_mul_odd _ _ hM
  have hN0 : N ≠ 0 := by rintro rfl; simp at hNodd
  refine ⟨⟨m, hnorm_eq, hodd⟩, ⟨N, hN', hdvd⟩, ?_, ?_, ?_⟩
  · rw [hodd_eq]
    exact_mod_cast Nat.le_of_dvd (Int.natAbs_pos.mpr hN0) (Int.natAbs_dvd_natAbs.mpr hdvd)
  · rw [hodd_eq, hN', hMabs]
  · have h1 := abs_normQ_le hK hα0 hαK c
    rw [← hfc] at h1
    rw [energy_rpow_eq hK hα0 hαK c, hN']
    have h2 : (((|(N : ℚ)| : ℚ)) : ℝ) = 2 ^ (-normShift K c) * (((|normQ α f| : ℚ)) : ℝ) := by
      rw [habsf]; push_cast
      rw [← mul_assoc, ← zpow_add₀ (by norm_num), neg_add_cancel, zpow_zero, one_mul]
    rw [h2]
    exact mul_le_mul_of_nonneg_left h1 (zpow_pos (by norm_num) _).le

end Interface

end Collatz.L1053
