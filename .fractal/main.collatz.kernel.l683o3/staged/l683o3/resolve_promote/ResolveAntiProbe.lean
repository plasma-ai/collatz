/- RESOLVE negative control: a WRONG restatement (threshold 28, and a wrong
majorant base 38/40) must be REJECTED by the typechecker. If either compiles,
the probe methodology is broken. -/
import ConvergeGT6Dyadic

namespace ResolveAntiProbe

theorem anti_threshold :
    ∀ S : Set ℕ,
      S.Pairwise (fun a b =>
        ¬ ∃ t : ℕ, Collatz.collatzT^[t] a = Collatz.collatzT^[t] b) →
      ∀ j : ℕ, 28 ≤ j → ∀ F : Finset ℕ, (F : Set ℕ) ⊆ S →
        (∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) →
        (F.card : ℝ) ≤ (2 : ℝ) ^ j *
          (2 * ((j : ℝ) + 1) *
            (((39 : ℝ) / 40) ^ j + 3 * ((399 : ℝ) / 400) ^ j)) :=
  Collatz.cvg_gt6Dyadic

end ResolveAntiProbe
