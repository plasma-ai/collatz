import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.MapAlias
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Counting.NaturalCount
import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Data.Nat.Lattice
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Tactic
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith

/-!
# L715 support: Time.LogTimeSets

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Statement.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Positive-density logarithmic-time target

This module freezes the exact target for the positive-density continuation of
the completed logarithmic-time natural-density chain.  The target is an
eventual linear lower bound, not an asserted theorem.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open Filter

/-- Positive inputs that reach `1` within `Ctime * log N` ordinary Collatz
steps. -/
def rawCollatzLogTimeOneSet (Ctime : ℝ) : Set ℕ :=
  {N : ℕ | 0 < N ∧ ∃ m : ℕ,
    (m : ℝ) ≤ Ctime * Real.log (N : ℝ) ∧
      (collatzStep^[m]) N = 1}


theorem rawCollatzLogTimeOneSet_mono {Ctime Dtime : ℝ}
    (hCD : Ctime ≤ Dtime) :
    rawCollatzLogTimeOneSet Ctime ⊆ rawCollatzLogTimeOneSet Dtime := by
  intro N hN
  rcases hN with ⟨hNpos, m, hm, hreach⟩
  refine ⟨hNpos, m, ?_, hreach⟩
  have hNOne : (1 : ℝ) ≤ (N : ℝ) := by
    exact_mod_cast (Nat.one_le_iff_ne_zero.2 hNpos.ne')
  exact hm.trans (mul_le_mul_of_nonneg_right hCD (Real.log_nonneg hNOne))


end PositiveDensity
end ND
end Collatz.L715
