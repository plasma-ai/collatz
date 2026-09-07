import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.BranchEquations
import Mathlib.Data.Nat.Factorization.Basic

/-!
# L715 support: Basic.Ordinary.StandardMap

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Terras/Core/Defs.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Terras/Everett Core Maps

This module starts the independent Terras/Everett theorem stack.  It records the standard,
accelerated, and odd-only Collatz maps with small branch equations for the accelerated map.
-/

namespace Collatz.L715
namespace Terras


/-- The exponent of two in `n`, using Mathlib's prime factorization convention. -/
def twoAdicExponent (n : ℕ) : ℕ :=
  n.factorization 2

/-- The odd-only Collatz map, intended for odd inputs. -/
def oddOnly (n : ℕ) : ℕ :=
  (3 * n + 1) / 2 ^ twoAdicExponent (3 * n + 1)


end Terras
end Collatz.L715
