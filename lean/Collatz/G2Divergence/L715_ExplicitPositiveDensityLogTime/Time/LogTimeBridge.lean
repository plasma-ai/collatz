import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Time.OrdinaryBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ParityBridge

/-!
# L715 support: Time.LogTimeBridge

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Syracuse/LogTimeCollatzBridge.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Quantitative Syracuse-to-Collatz clock bridge

The existing reachability bridge forgets its raw step count.  Here the actual
valuation list retains that count and a coarse telescoping estimate bounds it
by a fixed linear combination of the Syracuse time and the source logarithm.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

/-- The raw Collatz time of a finite odd Syracuse trajectory is its number of
Syracuse steps plus the sum of the stripped two-adic valuations. -/
theorem collatz_iterate_syracuseValuationTime
    (n M : ℕ) (hM : Odd M) :
    (collatzStep^[n +
      taoTupleWeight (syracuseValuationPNatList n M hM)]) M =
        (syracuse^[n]) M := by
  induction n generalizing M with
  | zero =>
      simp [syracuseValuationPNatList, taoTupleWeight]
  | succ n ih =>
      let a : ℕ := syracuseExponent M
      let W : ℕ := taoTupleWeight
        (syracuseValuationPNatList n (syracuse M) (syracuse_odd M))
      have htime :
          n + 1 + (a + W) = (n + W) + (a + 1) := by omega
      simp only [syracuseValuationPNatList, taoTupleWeight,
        Function.iterate_succ_apply]
      change (collatzStep^[n + 1 + (a + W)]) M =
        (syracuse^[n]) (syracuse M)
      rw [htime, Function.iterate_add_apply]
      rw [collatz_iterate_syracuse_block hM]
      exact ih (syracuse M) (syracuse_odd M)


end

end Tao
end Collatz.L715
