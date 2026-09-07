import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.Cancellation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.Geometry

/-!
# L715 support: Fourier.SourcePredicates

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Fourier/Section7SourcePredicates.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Source Predicates

This low Fourier leaf defines the raw source black/white predicates and their
finite horizontal domain gate. It intentionally imports no renewal modules.
-/

namespace Collatz.L715
namespace Tao

/-- Raw source blackness at a Section 7 point, before the source-domain gate. -/
noncomputable def taoSection7SourceBlackPoint
    (n : ℕ) (xi : ZMod (3 ^ n)) (epsilon : ℝ)
    (p : TaoSection7Point) : Prop :=
  taoSection7Black epsilon (taoSection7ThetaResidue n xi p.j p.l)

/-- Raw source whiteness at a Section 7 point, before the source cutoff gate. -/
noncomputable def taoSection7SourceWhitePoint
    (n : ℕ) (xi : ZMod (3 ^ n)) (epsilon : ℝ)
    (p : TaoSection7Point) : Prop :=
  taoSection7White epsilon (taoSection7ThetaResidue n xi p.j p.l)

/-- Source-domain membership for Section 7 points. -/
def taoSection7SourcePointInDomain (J : ℕ) (p : TaoSection7Point) : Prop :=
  (p.j : ℕ) ≤ J

/-- Source blackness restricted to Tao's finite source domain. -/
noncomputable def taoSection7SourceBlackInDomain
    (n : ℕ) (xi : ZMod (3 ^ n)) (epsilon : ℝ) (J : ℕ)
    (p : TaoSection7Point) : Prop :=
  taoSection7SourcePointInDomain J p ∧
    taoSection7SourceBlackPoint n xi epsilon p


theorem taoSection7SourceBlackInDomain_domain
    {n J : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    {p : TaoSection7Point}
    (hp : taoSection7SourceBlackInDomain n xi epsilon J p) :
    (p.j : ℕ) ≤ J :=
  hp.1


end Tao
end Collatz.L715
