import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.DecayStatement
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Definitions
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Corollary63
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.GlobalOscillationBound
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HighRegimeAllScale

/-!
# L715 support: Mixing.Prop114Assembly

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/Prop114Assembly.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Natural-Exponent Proposition 1.14 Assembly

This retained excerpt proves one theorem,
`syracFineScaleMixingAt_of_large_and_global`: an inverse-power bound on the
fine-scale oscillation that holds from some lower scale `M0` on extends to
every positive lower scale, with constant `max C (2 * M0 ^ A)`, by one use of
the global oscillation bound `syracFineScaleOscillation_le_two`. The upstream
implication from Proposition 1.17 to Proposition 1.14 and the two-premise
bridge are not included in this module.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

/-- An eventual lower-scale inverse-power bound extends to every positive
lower scale after one use of the global oscillation bound. -/
theorem syracFineScaleMixingAt_of_large_and_global
    {A M0 : ℕ} {C : ℝ}
    (hlarge : ∀ n m : ℕ, M0 ≤ m → m ≤ n →
      syracFineScaleOscillation m n ≤ C / (m : ℝ) ^ A) :
    syracFineScaleMixingAt A
      (max C (2 * (M0 : ℝ) ^ A)) := by
  intro n m hm hmn
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hden : 0 < (m : ℝ) ^ A := pow_pos hmR A
  by_cases hcut : M0 ≤ m
  · exact (hlarge n m hcut hmn).trans
      (div_le_div_of_nonneg_right
        (le_max_left C (2 * (M0 : ℝ) ^ A)) hden.le)
  · have hmM0 : m ≤ M0 := (Nat.lt_of_not_ge hcut).le
    have hmM0R : (m : ℝ) ≤ (M0 : ℝ) := by exact_mod_cast hmM0
    have hpow : (m : ℝ) ^ A ≤ (M0 : ℝ) ^ A :=
      pow_le_pow_left₀ (Nat.cast_nonneg m) hmM0R A
    have hscaled : 2 * (m : ℝ) ^ A ≤ 2 * (M0 : ℝ) ^ A :=
      mul_le_mul_of_nonneg_left hpow (by norm_num)
    exact (syracFineScaleOscillation_le_two hmn).trans <|
      (le_div_iff₀ hden).2 <|
        hscaled.trans (le_max_right C (2 * (M0 : ℝ) ^ A))


end

end Tao
end Collatz.L715
