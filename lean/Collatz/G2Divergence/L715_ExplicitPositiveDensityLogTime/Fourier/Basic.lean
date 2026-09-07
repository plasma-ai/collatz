import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Syrac
import Mathlib.Analysis.Fourier.ZMod

/-!
# L715 support: Fourier.Basic

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Fourier/Basic.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Finite Fourier Conventions For Tao's Syracuse Route

This module fixes the first project-local interface between finite PMFs and
mathlib's `ZMod.dft`.  It only records mass-function normalization at frequency
zero; it does not prove Fourier decay, mixing, renewal, or Proposition 1.9
estimates.
-/

open scoped BigOperators
open scoped ZMod

namespace Collatz.L715
namespace Tao

/-- Complex-valued mass function attached to a finite PMF. -/
noncomputable def pmfComplexMass {α : Type*} (p : PMF α) : α → ℂ :=
  fun x => ((p x).toReal : ℂ)

/--
The project forward DFT convention on `ZMod N`: unnormalized, with the paper
character represented by `stdAddChar (-(x * xi))`.
-/
noncomputable def taoForwardDFTKernel {N : ℕ} [NeZero N] (x ξ : ZMod N) : ℂ :=
  ZMod.stdAddChar (-(x * ξ))

/--
Named forward-transform convention for the Tao lane.

This is `ZMod.dft_apply`, restated so Section 6/7 modules can cite one
project-local theorem instead of restating the sign convention.
-/
theorem tao_dft_apply {N : ℕ} [NeZero N] (Φ : ZMod N → ℂ) (ξ : ZMod N) :
    ZMod.dft Φ ξ = ∑ x : ZMod N, taoForwardDFTKernel x ξ • Φ x := by
  rw [ZMod.dft_apply]
  simp [taoForwardDFTKernel]


/-- DFT of a finite PMF mass function in the project convention. -/
theorem tao_dft_pmfComplexMass_apply {N : ℕ} [NeZero N]
    (p : PMF (ZMod N)) (ξ : ZMod N) :
    ZMod.dft (pmfComplexMass p) ξ =
      ∑ x : ZMod N, taoForwardDFTKernel x ξ * (((p x).toReal : ℝ) : ℂ) := by
  rw [tao_dft_apply]
  simp [taoForwardDFTKernel, pmfComplexMass, smul_eq_mul]


end Tao
end Collatz.L715
