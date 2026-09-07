import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.FullL1
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationPacking

/-!
# L715 support: Syracuse.TruncatedValuationTV

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Syracuse/TruncatedValuationTV.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Sharp full-L1 recovery from strict valuation truncation

The strict packer has a finite accepted image and one overflow atom.  This
module uses that exact fiber structure to recover full L1 with only the two
overflow masses, and then retains the mapped overflow difference to obtain the
sharp `2 * min` remainder.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

noncomputable section

/-- The finite set of exact-length valuation lists accepted below cutoff `M`. -/
noncomputable def shortValuationLists (n M : ℕ) : Finset (List ℕ+) := by
  classical
  exact Finset.univ.image
    (BoundedValuationTuple.toList (n := n) (M := M))

theorem mem_shortValuationLists_iff {n M : ℕ} {as : List ℕ+} :
    as ∈ shortValuationLists n M ↔
      ∃ v : BoundedValuationTuple n M,
        as = BoundedValuationTuple.toList v := by
  classical
  simp [shortValuationLists, eq_comm]


end

end Tao
end Collatz.L715
