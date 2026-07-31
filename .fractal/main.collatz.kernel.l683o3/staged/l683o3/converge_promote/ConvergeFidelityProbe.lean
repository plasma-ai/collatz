/-
CONVERGE 89.1 independent statement-fidelity probe.

Nothing here is imported from the seed's definitions: both targets are
restated inline, in Core + Mathlib primitive vocabulary only, transcribed by
the CONVERGE seat from the pinned L683QualitativeTarget.lean text and the
filed L683 statement.  If these typecheck against ATTACK's terms, the compiled
terms carry EXACTLY these statements -- no drift is possible.
-/
import GT6CensusAssembly

namespace ConvergeProbe

open Collatz

/-- The filed L683 positive content, fully inlined. -/
theorem converge_floor_inline :
    ∀ n : ℕ, 1 ≤ n →
      Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop →
      Summable (fun k : {k : ℕ // Odd (collatzT^[k] n)} =>
        ((collatzT^[k.1] n : ℕ) : ℝ)⁻¹) ∧
      Summable (fun k : ℕ => ((collatzT^[k] n : ℕ) : ℝ)⁻¹) :=
  Collatz.o3d_garciaTalFloor

/-- The qualitative GT(6) census target, fully inlined. -/
theorem converge_census_inline :
    ∃ (C r : ℝ) (J : ℕ), 0 ≤ C ∧ 0 ≤ r ∧ r < 1 ∧
      ∀ S : Set ℕ,
        S.Pairwise (fun x y => ¬ ∃ t : ℕ, collatzT^[t] x = collatzT^[t] y) →
        ∀ j : ℕ, J ≤ j → ∀ F : Finset ℕ, (↑F : Set ℕ) ⊆ S →
          (∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) →
          (F.card : ℝ) ≤ C * ((2 : ℝ) ^ j * r ^ j) :=
  Collatz.o3d_gt6Census

/-- Non-vacuity guard: the census hypothesis really is about the shortcut map
`T(n) = n/2` (even) / `(3n+1)/2` (odd), not some other function. -/
example : collatzT 5 = 8 ∧ collatzT 8 = 4 := by decide

#print axioms converge_floor_inline
#print axioms converge_census_inline

end ConvergeProbe
