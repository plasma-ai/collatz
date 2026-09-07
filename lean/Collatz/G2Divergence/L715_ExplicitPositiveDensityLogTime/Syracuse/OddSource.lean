import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Affine

/-!
# L715 support: Syracuse.OddSource

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Syracuse/OddSource.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Odd Syracuse Sources

This dependency-light leaf owns the odd natural source carrier shared by the
deterministic Section 5 event partition and the Proposition 1.9 probability
laws.
-/

namespace Collatz.L715
namespace Tao

/-- Odd natural numbers as the generic Syracuse source type. -/
abbrev TaoOddNat : Type :=
  {N : ℕ // Odd N}

end Tao
end Collatz.L715
