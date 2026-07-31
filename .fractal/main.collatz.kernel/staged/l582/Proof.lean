/-
Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/Proof.lean
-- kernel proof of L582 (finite-word convergent completion).

The realization step reaches L260(T1) through
`l582_completion_realizes`; that declaration consumes
`Collatz.L260.claim`'s named affine-composite and realizer-existence
parts.  Thus the manifest dependency on L260 is a kernel dependency,
not merely a prose citation.
-/
import Collatz.G2Divergence.L582_FiniteWordConvergentCompletion.Statement

namespace Collatz.L582

theorem partI_proof : partI := by
  intro u hu
  exact l582_wordC_gcd_three u hu

theorem partII_proof : partII := by
  intro O hO
  exact ⟨l582_orderOf_two_mod_three_pow O hO,
    l582_two_mul_three_pow_eq_totient O hO⟩

theorem partIII_proof : partIII := by
  constructor
  · intro u hu B
    obtain ⟨E, hBE, hcong⟩ :=
      l582_exists_large_power_two_eq_wordC u hu B
    exact ⟨E, hBE, hcong⟩
  · intro u E hu hcong hEN2 hgt
    exact l582_completion_package hEN2 hgt hcong

theorem partIV_proof : partIV := by
  constructor
  · intro u hu
    exact l582_every_nonzero_word_has_convergent_completion u hu
  · intro u E hu hcong hEN2 hgt
    have hEN : u.length ≤ E := by omega
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · intro s hNs hsE
      exact l582_completion_tail_before_terminal
        hEN hNs hsE hcong hgt
    · intro t
      exact ⟨l582_completion_tail_one hEN hcong hgt t,
        l582_completion_tail_two hEN hcong hgt t⟩
    · intro j hj M hdisplay
      exact l582_completion_preserves_displayed_d3
        hEN2 hcong hgt j hj M hdisplay
    · intro j hj hdisplay
      exact l582_completion_preserves_displayed_pd
        hEN2 hcong hgt j hj hdisplay
    · intro j hj t
      exact l582_terminal_one_contribution_neg hj hEN2

/-- **L582, kernel proof.** -/
theorem claim : L582.statement :=
  ⟨partI_proof, partII_proof, partIII_proof, partIV_proof⟩

end Collatz.L582
