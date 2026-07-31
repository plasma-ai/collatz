/-
CONVERGE 89.1 fidelity probe for the strengthened target: `GT6Dyadic` restated
inline in primitive Core + Mathlib vocabulary, transcribed by this seat.
-/
import ConvergeGT6Dyadic

namespace ConvergeProbe

open Collatz

theorem converge_dyadic_inline :
    ∀ S : Set ℕ,
      S.Pairwise (fun x y => ¬ ∃ t : ℕ, collatzT^[t] x = collatzT^[t] y) →
      ∀ j : ℕ, 29 ≤ j → ∀ F : Finset ℕ, (↑F : Set ℕ) ⊆ S →
        (∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) →
        (F.card : ℝ) ≤ (2 : ℝ) ^ j *
          (2 * ((j : ℝ) + 1) *
            (((39 : ℝ) / 40) ^ j + 3 * ((399 : ℝ) / 400) ^ j)) :=
  Collatz.cvg_gt6Dyadic

theorem converge_floor_via_dyadic :
    ∀ n : ℕ, 1 ≤ n →
      Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop →
      Summable (fun k : {k : ℕ // Odd (collatzT^[k] n)} =>
        ((collatzT^[k.1] n : ℕ) : ℝ)⁻¹) ∧
      Summable (fun k : ℕ => ((collatzT^[k] n : ℕ) : ℝ)⁻¹) :=
  Collatz.cvg_garciaTalFloor

#print axioms converge_dyadic_inline
#print axioms converge_floor_via_dyadic

end ConvergeProbe
