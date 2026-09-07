import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListProjectivity
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineReverse

/-!
# L715 support: Basic.Probability.Geom2ListReverse

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Probability/Geom2ListReverse.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Geom(2) List Reversal

The fixed-length iid positive Geom(2) list law is invariant under list
reversal.  The proof is pointwise and includes wrong-length lists.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

theorem geom2PNatListMass_reverse (as : List ℕ+) :
    geom2PNatListMass as.reverse = geom2PNatListMass as := by
  simp only [geom2PNatListMass_eq_inv_pow, taoTupleWeight_reverse]

theorem geom2PNatListPMF_apply_reverse (n : ℕ) (as : List ℕ+) :
    geom2PNatListPMF n as.reverse = geom2PNatListPMF n as := by
  by_cases hlen : as.length = n
  · apply (ENNReal.toReal_eq_toReal_iff'
      (PMF.apply_ne_top (geom2PNatListPMF n) as.reverse)
      (PMF.apply_ne_top (geom2PNatListPMF n) as)).mp
    have hlenr : as.reverse.length = n := by simpa using hlen
    calc
      (geom2PNatListPMF n as.reverse).toReal =
          geom2PNatListMass as.reverse := by
        simpa only [hlenr] using
          geom2PNatListPMF_apply_length_toReal as.reverse
      _ = geom2PNatListMass as := geom2PNatListMass_reverse as
      _ = (geom2PNatListPMF n as).toReal := by
        simpa only [hlen] using
          (geom2PNatListPMF_apply_length_toReal as).symm
  · have hlenr : as.reverse.length ≠ n := by simpa using hlen
    rw [geom2PNatListPMF_apply_eq_zero_of_length_ne n as.reverse hlenr,
      geom2PNatListPMF_apply_eq_zero_of_length_ne n as hlen]


end

end Tao
end Collatz.L715
