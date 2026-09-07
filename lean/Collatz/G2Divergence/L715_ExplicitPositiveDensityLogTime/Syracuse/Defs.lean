import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.StandardMap

/-!
# L715 support: Syracuse.Defs

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Syracuse/Defs.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Syracuse Map Definitions For The Tao Lane

This module keeps the first Syracuse surface Nat-valued and independent of logarithmic density.
Real threshold and density statement targets live in `Erdos1135.Tao.Syracuse.Statement`.
-/

namespace Collatz.L715
namespace Tao

/-- Tao's Syracuse map, represented by the Terras odd-only map. -/
abbrev syracuse : ℕ → ℕ :=
  Terras.oddOnly


end Tao
end Collatz.L715
