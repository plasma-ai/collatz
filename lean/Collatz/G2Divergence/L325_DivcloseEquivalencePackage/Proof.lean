/-
Collatz/G2Divergence/L325_DivcloseEquivalencePackage/Proof.lean
-- kernel proof of L325 (DIV-CLOSE equivalence package).

This file only assembles the plain-namespace package.  It reaches no other
`Collatz.L<m>` namespace.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.Statement

namespace Collatz.L325

open scoped BigOperators Topology

theorem partA_proof : partA := by
  constructor
  · intro n hn
    exact divclose_unbounded_iff_tendsto n hn
  · intro n hn haper
    exact divclose_injective_of_not_eventually_periodic n hn haper

theorem partB_proof : partB := by
  intro n hn
  exact ⟨fun j hj => oddPoint_mod_three_exact_of_pos n j hj,
    fun j hd => oddPoint_dvd_three_only_at_zero n j hd,
    fun a b j ha hj => oddPoint_positive_window_not_dvd_three n a b j ha hj⟩

theorem partC_proof : partC := by
  intro n hn hinj
  exact ⟨divclose_five_way_equivalent hn hinj,
    divclose_finite_log_bounds hn,
    divcloseY_eq_initial_mul_P hn,
    divclose_sum_inv_R hn,
    fun hsum => divclose_dyadic_tsum_bracket hn hinj hsum⟩

theorem partE_proof : partE := by
  constructor
  · intro hfloor n hn hdiv s₀ W
    have hm : 1 ≤ collatzT^[s₀] n := collatzT_iterate_pos_plain hn s₀
    have hmdiv : TOrbitDiverges (collatzT^[s₀] n) :=
      TOrbitDiverges_iterate hdiv s₀
    have hsum : divcloseOddReciprocalSummable (collatzT^[s₀] n) :=
      hfloor _ hm hmdiv
    have hfin : divcloseProductFinite (collatzT^[s₀] n) :=
      (divclose_odd_reciprocal_iff_product_finite hm).1 hsum
    refine ⟨divclose_finite_tame_times hfloor hn hdiv s₀ W, ?_, ?_⟩
    · have hinj : Function.Injective (fun k : ℕ => collatzT^[k] n) :=
        orbit_injective_of_tendsto_atTop_plain collatzT n hdiv
      intro a b hab
      apply Subtype.ext
      exact hinj hab
    · intro k hsk htame
      constructor
      · exact collatzT_iterate_pos_plain hn k
      · have hbound := tame_value_le_PInf hm hfin htame
        have htail :
            collatzT^[k - s₀] (collatzT^[s₀] n) = collatzT^[k] n := by
          rw [← Function.iterate_add_apply, Nat.sub_add_cancel hsk.le]
        rw [htail] at hbound
        exact hbound
  · intro m hm hdiv W hinf
    exact divclose_infinite_tame_forces_divergence hm hdiv hinf

/-- **L325, kernel proof.** -/
theorem claim : L325.statement :=
  ⟨partA_proof, partB_proof, partC_proof, partE_proof⟩

end Collatz.L325
