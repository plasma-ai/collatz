import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.SourceMap
import Mathlib.Tactic

/-!
# L715 support: Basic.Ordinary.MapAlias

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Basic.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Ordinary Collatz map alias

The retained interface abbreviates the ordinary Collatz step defined in
`Basic.Ordinary.SourceMap`.
-/

open Function

namespace Collatz.L715

/-- Local abbreviation for the canonical Collatz step function. -/
abbrev collatzStep : ℕ → ℕ :=
  Collatz.L715.SourceMap.collatzStep


end Collatz.L715
