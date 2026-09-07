import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.SeparatedWindow.Sum

/-!
# L715 support: Renewal.SeparatedWindow.Geometry

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/SeparatedWindowGeometry.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Exact Integer Window Geometry

This neutral leaf supplies exact-cardinality half-open integer windows and the
spacing-to-disjointness facts used by the signed sparse-kernel argument.
-/

namespace Collatz.L715
namespace Tao

open scoped BigOperators

noncomputable section

/-- Centered half-open integer window of exact cardinality `d`. -/
def taoSection7CenteredHalfOpenIntWindow (d : ℕ) (center : ℤ) : Finset ℤ :=
  let lower := center - ((d / 2 : ℕ) : ℤ)
  Finset.Ico lower (lower + (d : ℤ))

@[simp] theorem card_taoSection7CenteredHalfOpenIntWindow
    (d : ℕ) (center : ℤ) :
    (taoSection7CenteredHalfOpenIntWindow d center).card = d := by
  unfold taoSection7CenteredHalfOpenIntWindow
  rw [Int.card_Ico]
  have hdiff :
      center - ((d / 2 : ℕ) : ℤ) + (d : ℤ) -
          (center - ((d / 2 : ℕ) : ℤ)) = (d : ℤ) := by
    ring
  rw [hdiff, Int.toNat_natCast]

/-- Every point of the centered window lies within its full width of the
center. -/
theorem abs_sub_center_le_of_mem_taoSection7CenteredHalfOpenIntWindow
    {d : ℕ} {center z : ℤ}
    (hz : z ∈ taoSection7CenteredHalfOpenIntWindow d center) :
    |center - z| ≤ (d : ℤ) := by
  simp only [taoSection7CenteredHalfOpenIntWindow, Finset.mem_Ico] at hz
  have hhalf : ((d / 2 : ℕ) : ℤ) ≤ (d : ℤ) := by
    exact_mod_cast Nat.div_le_self d 2
  rw [abs_le]
  constructor <;> omega


/-- Equality in the center-gap lower bound is enough for disjointness because
the windows are half-open. -/
theorem taoSection7CenteredHalfOpenIntWindow_disjoint_of_width_le_abs_sub
    {d : ℕ} {c₁ c₂ : ℤ}
    (hsep : (d : ℤ) ≤ |c₁ - c₂|) :
    Disjoint (taoSection7CenteredHalfOpenIntWindow d c₁)
      (taoSection7CenteredHalfOpenIntWindow d c₂) := by
  rw [Finset.disjoint_left]
  intro z hz₁ hz₂
  simp only [taoSection7CenteredHalfOpenIntWindow, Finset.mem_Ico] at hz₁ hz₂
  rcases le_total c₁ c₂ with h₁₂ | h₂₁
  · rw [abs_of_nonpos (sub_nonpos.mpr h₁₂)] at hsep
    omega
  · rw [abs_of_nonneg (sub_nonneg.mpr h₂₁)] at hsep
    omega


end
end Tao
end Collatz.L715
