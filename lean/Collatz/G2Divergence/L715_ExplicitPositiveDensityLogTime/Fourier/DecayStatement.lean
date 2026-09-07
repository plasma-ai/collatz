import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.Basic
import Mathlib.Analysis.Complex.Norm

/-!
# L715 support: Fourier.DecayStatement

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Fourier/DecayStatement.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Proposition 1.17 Statement Surfaces

This module records source-shaped target predicates for Tao's primitive
frequency Fourier decay.  It proves no coefficient decay and does not turn the
primitive-frequency statement into the stronger all-nonzero bound consumed by
the coarse full-L1 TV bridge.
-/

open scoped BigOperators
open scoped ZMod

namespace Collatz.L715
namespace Tao

/-- Frequencies divisible by `3` inside `ZMod (3^n)`. -/
def zmodThreeMultiple (n : ℕ) (ξ : ZMod (3 ^ n)) : Prop :=
  ∃ η : ZMod (3 ^ n), ξ = (3 : ZMod (3 ^ n)) * η

/-- Primitive, or high-frequency, classes in `ZMod (3^n)`: not divisible by `3`. -/
def zmodThreePrimitive (n : ℕ) (ξ : ZMod (3 ^ n)) : Prop :=
  ¬ zmodThreeMultiple n ξ


/-- Fixed-level primitive-frequency coefficient bound for `syracPMF n`. -/
def syracPMFPrimitiveDFTBound (n : ℕ) (B : ℝ) : Prop :=
  ∀ ξ : ZMod (3 ^ n), zmodThreePrimitive n ξ →
    ‖ZMod.dft (pmfComplexMass (syracPMF n)) ξ‖ ≤ B


/--
Polynomial primitive-frequency decay at a fixed exponent.

This uses natural exponents `A`; it is the formal analogue of a source bound
`≪_A n^{-A}` and avoids committing to a real-power API at the statement layer.
-/
def syracPMFPrimitivePolynomialDecayAt (A : ℕ) (C : ℝ) : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    syracPMFPrimitiveDFTBound n (C / (n : ℝ) ^ A)


theorem syracPMFPrimitivePolynomialDecayAt.apply
    {A n : ℕ} {C : ℝ}
    (h : syracPMFPrimitivePolynomialDecayAt A C) (hn : 1 ≤ n)
    {ξ : ZMod (3 ^ n)} (hξ : zmodThreePrimitive n ξ) :
    ‖ZMod.dft (pmfComplexMass (syracPMF n)) ξ‖ ≤ C / (n : ℝ) ^ A :=
  h n hn ξ hξ


end Tao
end Collatz.L715
