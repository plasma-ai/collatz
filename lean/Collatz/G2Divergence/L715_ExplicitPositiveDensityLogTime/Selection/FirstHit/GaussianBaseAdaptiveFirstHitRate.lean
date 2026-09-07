import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Selection.FirstHit.GaussianFirstHitRate

/-!
# L715 support: Selection.FirstHit.GaussianBaseAdaptiveFirstHitRate

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2OneLawGaussianBaseAdaptiveFirstHitRate.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# A dense-base one-law Gaussian first-hit rate

The first explicit balanced scheduler used the triangular base `K*(K+1)`.
That proves nonvacuity, but consecutive triangular bases have growing gaps,
so their affine scales cannot anchor an arbitrary fixed-ratio physical shell.

This file decouples the central base from the square-root window width.  At
base `b` we take width `sqrt(b)+1` and the same balanced target staircase.
The sharper displacement estimate

```text
2*j - clog_2(3^j) <= j - floor(j/2)
```

makes every integer base `b >= 9` admissible.  Hence the fixed first-hit rate
is available at consecutive affine exponents, not merely at a sparse
triangular subsequence.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-! ## The half-displacement estimate -/

/-- Pairing two ternary steps against three binary steps gives the elementary
all-depth lower bound needed for the sharper central displacement. -/
theorem two_pow_add_half_le_three_pow (j : ℕ) :
    2 ^ (j + j / 2) ≤ 3 ^ j := by
  let q := j / 2
  let r := j % 2
  have hr : r < 2 := by
    dsimp only [r]
    exact Nat.mod_lt _ (by norm_num)
  have hj : j = 2 * q + r := by
    dsimp only [q, r]
    omega
  have hblock : 8 ^ q ≤ 9 ^ q := Nat.pow_le_pow_left (by norm_num) q
  have htail : 2 ^ r ≤ 3 ^ r := Nat.pow_le_pow_left (by norm_num) r
  calc
    2 ^ (j + j / 2) = 2 ^ (3 * q + r) := by
      congr 1
      omega
    _ = 2 ^ (3 * q) * 2 ^ r := by rw [pow_add]
    _ = 8 ^ q * 2 ^ r := by
      rw [show 2 ^ (3 * q) = 8 ^ q by
        calc
          2 ^ (3 * q) = (2 ^ 3) ^ q := pow_mul 2 3 q
          _ = 8 ^ q := by norm_num]
    _ ≤ 9 ^ q * 3 ^ r := Nat.mul_le_mul hblock htail
    _ = 3 ^ (2 * q + r) := by
      rw [pow_add]
      rw [show 3 ^ (2 * q) = 9 ^ q by
        calc
          3 ^ (2 * q) = (3 ^ 2) ^ q := pow_mul 3 2 q
          _ = 9 ^ q := by norm_num]
    _ = 3 ^ j := by rw [hj]

/-- The balanced total contains at least one and a half binary units per
ternary step, with the half rounded down. -/
theorem add_half_le_ndBalancedTotal (j : ℕ) :
    j + j / 2 ≤ ndBalancedTotal j := by
  have hmono := Nat.clog_monotone 2 (two_pow_add_half_le_three_pow j)
  rw [Nat.clog_pow 2 (j + j / 2) (by norm_num)] at hmono
  exact hmono


/-! ## Consecutive-base scheduler -/


end

end PositiveDensity
end ND
end Collatz.L715
