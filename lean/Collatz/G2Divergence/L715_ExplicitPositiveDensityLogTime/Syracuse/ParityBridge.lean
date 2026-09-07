import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Affine
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.StandardMap
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.BigOperators

/-!
# L715 support: Syracuse.ParityBridge

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Syracuse/ParityBridge.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Bridge From Syracuse Valuation Tuples To Terras Parity Lists

This module starts the deterministic convention bridge between Tao's positive valuation tuples and
the Terras accelerated parity-list affine infrastructure.  The initial surface fixes block shape,
length, odd-branch count, and cleared scale.
-/

namespace Collatz.L715
namespace Tao


theorem syracuse_iterate_odd (n N : ℕ) (hN : Odd N) :
    Odd ((syracuse^[n]) N) := by
  induction n generalizing N with
  | zero =>
      simpa using hN
  | succ n ih =>
      rw [Function.iterate_succ_apply]
      exact ih (syracuse N) (syracuse_odd N)


end Tao
end Collatz.L715
