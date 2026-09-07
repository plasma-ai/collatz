import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedSubmass
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HeadGateLocalization
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ValuationDistribution

/-!
# L715 support: Mixing.HeadSubmass

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/HeadSubmass.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 6 Fixed Head Submass

This leaf maps Tao's checked head gate to the source-facing Corollary 6.3
residue as an unnormalized gated submass.  It specializes repaired Corollary
6.3 to obtain the exact collision bound `sum h^2 <= (1/2)^l`.  No tail or
convolution is introduced here.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

noncomputable section

/-- The full `Option` law retaining rejected head mass at `none`. -/
noncomputable def taoSection6HeadOptionPMF
    (CA : ℝ) (n k l : ℕ) : PMF (Option (ZMod (3 ^ n))) :=
  taoGatedOptionPMF
    (geom2PNatListPMF (k + 1))
    (taoSection6HeadGate CA n k l)
    (taoCor63SourceOffsetZMod n l)

/-- The unnormalized accepted head-residue mass. -/
noncomputable def taoSection6HeadSubmass
    (CA : ℝ) (n k l : ℕ) (y : ZMod (3 ^ n)) : ℝ :=
  taoGatedSubmass
    (geom2PNatListPMF (k + 1))
    (taoSection6HeadGate CA n k l)
    (taoCor63SourceOffsetZMod n l)
    y


/-- Every accepted iid Geom(2) head atom has exactly the fixed weight
`(1/2)^l`. -/
theorem geom2PNatListPMF_apply_toReal_eq_headGate_weight
    {CA : ℝ} {n k l : ℕ} {head : List ℕ+}
    (hgate : taoSection6HeadGate CA n k l head) :
    (geom2PNatListPMF (k + 1) head).toReal = (1 / 2 : ℝ) ^ l := by
  rw [← taoSection6HeadGate_length hgate]
  rw [geom2PNatListPMF_apply_length_toReal_eq_weight]
  rw [taoSection6HeadGate_weight hgate]

/-- A fixed head slice with no accepted head has zero head submass. -/
theorem taoSection6HeadSubmass_eq_zero_of_headGate_empty
    {CA : ℝ} {n k l : ℕ}
    (hempty : ¬ ∃ head : List ℕ+,
      taoSection6HeadGate CA n k l head)
    (y : ZMod (3 ^ n)) :
    taoSection6HeadSubmass CA n k l y = 0 := by
  unfold taoSection6HeadSubmass
  exact taoGatedSubmass_eq_zero_of_not_exists_gate
    (geom2PNatListPMF (k + 1))
    (taoSection6HeadGate CA n k l)
    (taoCor63SourceOffsetZMod n l)
    hempty y


end

end Tao
end Collatz.L715
