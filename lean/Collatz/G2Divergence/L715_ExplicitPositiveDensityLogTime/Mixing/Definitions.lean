import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.Basic
import Mathlib.Analysis.Complex.Norm

/-!
# L715 support: Mixing.Definitions

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Fourier/MixingStatement.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Proposition 1.14 Statement Surface

This module records Tao's fine-scale mixing statement surface for
`Syrac(Z/3^nZ)`.  It intentionally proves no mixing estimate and no Fourier
decay theorem.
-/

open scoped BigOperators
open scoped ZMod

namespace Collatz.L715
namespace Tao

/--
Congruence of two residues in `ZMod (3^n)` after projection to modulus `3^m`.

This is a statement-facing version of the source condition `Y' = Y mod 3^m`
inside `Z/3^nZ`.  Consumers should use it under the source-side hypothesis
`m <= n`.
-/
def zmodSameResidueModPow (m n : ℕ) (x y : ZMod (3 ^ n)) : Prop :=
  x.val % (3 ^ m) = y.val % (3 ^ m)

/-- Sum of a mass vector over the `3^m`-residue fiber through `y` in `ZMod (3^n)`. -/
noncomputable def zmodPowFiberSum (m n : ℕ) (c : ZMod (3 ^ n) → ℝ)
    (y : ZMod (3 ^ n)) : ℝ := by
  classical
  exact ∑ y' : ZMod (3 ^ n), if zmodSameResidueModPow m n y' y then c y' else 0

/-- Tao's source factor `3^(m-n)` written as a real ratio. -/
noncomputable def zmodPowFiberAverageScale (m n : ℕ) : ℝ :=
  ((3 ^ m : ℕ) : ℝ) / ((3 ^ n : ℕ) : ℝ)

/-- Source oscillation `Osc_{m,n}` from equation (1.27). -/
noncomputable def taoZModPowOscillation (m n : ℕ)
    (c : ZMod (3 ^ n) → ℝ) : ℝ := by
  classical
  exact
    ∑ y : ZMod (3 ^ n),
      |c y - zmodPowFiberAverageScale m n * zmodPowFiberSum m n c y|

/-- The zero mass vector has zero oscillation at every pair of scales. -/
@[simp] theorem taoZModPowOscillation_zero (m n : ℕ) :
    taoZModPowOscillation m n (fun _ => 0) = 0 := by
  simp [taoZModPowOscillation, zmodPowFiberSum]

/-- The source mass vector for `Syrac(Z/3^n Z)`. -/
noncomputable def syracPMFMassVector (n : ℕ) : ZMod (3 ^ n) → ℝ :=
  fun y => (syracPMF n y).toReal

/-- The left-hand side of Tao Proposition 1.14, equation (1.26). -/
noncomputable def syracFineScaleOscillation (m n : ℕ) : ℝ :=
  taoZModPowOscillation m n (syracPMFMassVector n)

/--
Fixed-polynomial-rate fine-scale mixing bound for `Syrac(Z/3^n Z)`.

The source has `≪_A m^{-A}` for every fixed positive exponent `A`; the constant
`C` below is the corresponding hidden constant.
-/
def syracFineScaleMixingAt (A : ℕ) (C : ℝ) : Prop :=
  ∀ n m : ℕ, 1 ≤ m → m ≤ n →
    syracFineScaleOscillation m n ≤ C / (m : ℝ) ^ A


end Tao
end Collatz.L715
