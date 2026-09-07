import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SourceLaw

/-!
# L715 support: Transfer.ThreeUnitResidue

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/SyracuseBoundedRealizer.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Uniform bounded realizers for coarse Syracuse residues

The coarse occupation bridge needs a residue-conditioned tail estimate for
the total of a length-`m` positive `Geom(2)` valuation word.  Such an estimate
cannot be obtained by replacing the conditioned law with the ordinary law.

This leaf starts the constructive input used instead.  At one reverse
Syracuse step, a unit residue modulo `3^(n+1)` has a unit predecessor modulo
`3^n` using an exponent in `{1,2,3,4}`.  Iterating this step will give one
length-`m` realizer of every unit residue with total at most `4*m`.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-- A residue modulo a positive power of three is a unit exactly when its
canonical representative is not divisible by three.  We keep the elementary
representative-level predicate because it is the form needed by the reverse
construction. -/
def ndThreeUnitResidue {m : ℕ} (x : ZMod (3 ^ m)) : Prop :=
  x.val % 3 ≠ 0


end

end PositiveDensity
end ND
end Collatz.L715
