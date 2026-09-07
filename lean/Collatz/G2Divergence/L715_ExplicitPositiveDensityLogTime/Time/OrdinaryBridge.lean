import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.BranchEquations
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Basic

/-!
# L715 support: Time.OrdinaryBridge

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Syracuse/CollatzBridge.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Standard Collatz Bridge For Syracuse Orbits

This leaf realizes the deterministic part of Tao's equation (1.1).  It uses
the canonical raw `collatzStep`: one odd step is followed by every division by
two encoded in a Syracuse step.
-/

namespace Collatz.L715
namespace Tao

/-- Raw Collatz iteration removes an initial power of two in exactly that many
steps. -/
theorem collatz_iterate_powTwo_mul (a M : ℕ) :
    (collatzStep^[a]) ((2 : ℕ) ^ a * M) = M := by
  induction a with
  | zero =>
      simp
  | succ a ih =>
      have hEven : Even ((2 : ℕ) ^ (a + 1) * M) := by
        refine ⟨(2 : ℕ) ^ a * M, ?_⟩
        rw [pow_succ]
        ring
      rw [Function.iterate_succ_apply,
        collatzStep_eq_div_two_of_even hEven]
      have hdiv :
          ((2 : ℕ) ^ (a + 1) * M) / 2 = (2 : ℕ) ^ a * M := by
        rw [pow_succ]
        simpa [mul_assoc, mul_comm, mul_left_comm] using
          Nat.mul_div_left ((2 : ℕ) ^ a * M) (by norm_num : 0 < (2 : ℕ))
      rw [hdiv]
      exact ih


/-- One Syracuse step from an odd input is exactly one raw odd Collatz step
followed by `syracuseExponent M` raw halving steps. -/
theorem collatz_iterate_syracuse_block {M : ℕ} (hM : Odd M) :
    (collatzStep^[syracuseExponent M + 1]) M = syracuse M := by
  rw [Function.iterate_add_apply, Function.iterate_one,
    collatzStep_eq_three_mul_add_one_of_not_even
      (Nat.not_even_iff_odd.mpr hM),
    ← two_pow_syracuseExponent_mul_syracuse M]
  exact collatz_iterate_powTwo_mul (syracuseExponent M) (syracuse M)


end Tao
end Collatz.L715
