import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineEnvelope

/-!
# L715 support: Syracuse.AffineTrajectory

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Syracuse/AffineTrajectory.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Syracuse Affine Trajectory Projectivity

This neutral leaf identifies prefix and tail valuation lists and applies the
exact affine formula to arbitrary trajectory segments. It contains no
Section 5 schedule, source window, or probability definitions.
-/

namespace Collatz.L715
namespace Tao

/-- Every iterate of an odd source is odd. -/
theorem syracuse_iterate_odd_trajectory
    (n N : ℕ) (hN : Odd N) : Odd ((syracuse^[n]) N) := by
  induction n generalizing N with
  | zero => simpa using hN
  | succ n ih =>
      rw [Function.iterate_succ_apply]
      exact ih (syracuse N) (syracuse_odd N)

/-- Actual positive valuation lists split at an arbitrary time. -/
theorem syracuseValuationPNatList_add
    (m n N : ℕ) (hN : Odd N) :
    syracuseValuationPNatList (m + n) N hN =
      syracuseValuationPNatList m N hN ++
        syracuseValuationPNatList n ((syracuse^[m]) N)
          (syracuse_iterate_odd_trajectory m N hN) := by
  induction m generalizing N with
  | zero =>
      simp [syracuseValuationPNatList]
  | succ m ih =>
      rw [Nat.succ_add]
      simp only [syracuseValuationPNatList, List.cons_append]
      rw [ih (syracuse N) (syracuse_odd N)]
      congr 2


/-- Tuple weight is additive across concatenation. -/
theorem taoTupleWeight_append_trajectory (xs ys : List ℕ+) :
    taoTupleWeight (xs ++ ys) = taoTupleWeight xs + taoTupleWeight ys := by
  simp [taoTupleWeight]


end Tao
end Collatz.L715
