import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Basic

/-!
# L715 support: Transfer.CommonZ.PreviousPhysicalCollapse

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/A5HistoricalAdjacentCylinderPreviousPhysicalLowerShellNoGo.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# A physical previous source cannot remain in a positive lower shell

The scalar previous-source projection is not a valid next-stage state.  The
explicit odd sources

```text
N 0       = 0,
N (m + 1) = 4 * N m + 1
```

satisfy `3 * N m + 1 = 4^m`.  Hence every positive member of the family is
sent to `1` by one accelerated Syracuse step, while the family is unbounded.

This is the exact obstruction behind the historical-carrier audit: retaining
only the physical previous source loses the dropped valuation and cannot
support an eventual lower shell whose lower endpoint is strictly above one.
The checked previous-packet label must instead retain the original owner,
source/history, suffix, denominator, and dropped valuation.  No estimate for
the separate anti-spike covariance or geometric mismatch is asserted here.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

/-- The unbounded family `(4^m - 1) / 3`, defined without natural-number
division. -/
def ndA5PreviousPhysicalCollapseSource : ℕ → ℕ
  | 0 => 0
  | m + 1 => 4 * ndA5PreviousPhysicalCollapseSource m + 1

@[simp] theorem ndA5PreviousPhysicalCollapseSource_zero :
    ndA5PreviousPhysicalCollapseSource 0 = 0 := rfl

@[simp] theorem ndA5PreviousPhysicalCollapseSource_succ (m : ℕ) :
    ndA5PreviousPhysicalCollapseSource (m + 1) =
      4 * ndA5PreviousPhysicalCollapseSource m + 1 := rfl

/-- Clearing the geometric-series denominator gives the exact power of four
that the Syracuse map strips. -/
theorem three_mul_ndA5PreviousPhysicalCollapseSource_add_one (m : ℕ) :
    3 * ndA5PreviousPhysicalCollapseSource m + 1 = 4 ^ m := by
  induction m with
  | zero => norm_num
  | succ m ih =>
      rw [ndA5PreviousPhysicalCollapseSource_succ, pow_succ]
      omega

/-- Every positive-depth member of the family is odd. -/
theorem ndA5PreviousPhysicalCollapseSource_odd (m : ℕ) :
    Odd (ndA5PreviousPhysicalCollapseSource (m + 1)) := by
  refine ⟨2 * ndA5PreviousPhysicalCollapseSource m, ?_⟩
  rw [ndA5PreviousPhysicalCollapseSource_succ]
  omega


/-- Every positive-depth source in the family collapses to `1` in exactly
one accelerated Syracuse step. -/
theorem syracuse_ndA5PreviousPhysicalCollapseSource_succ (m : ℕ) :
    Tao.syracuse (ndA5PreviousPhysicalCollapseSource (m + 1)) = 1 := by
  rw [Tao.syracuse_eq_ordCompl_two]
  rw [three_mul_ndA5PreviousPhysicalCollapseSource_add_one]
  rw [show (4 : ℕ) ^ (m + 1) = 2 ^ (2 * (m + 1)) by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, pow_mul]]
  exact Nat.ordCompl_self_pow Nat.prime_two


end PositiveDensity
end ND
end Collatz.L715
