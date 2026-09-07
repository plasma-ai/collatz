import Mathlib.Tactic

/-!
# L715 support: Syracuse.SourceLaws.FiveStepCompression

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section5/FiveStepCompression.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 5 Five-Step Exponent Compression

This leaf isolates the natural-number compression behind the deterministic
Section 5 descent estimate.  It compares each five powers of `3` with eight
powers of `2` and turns the inclusive high-weight cutoff into a strict
integral exponent gap.
-/

namespace Collatz.L715
namespace Tao

/-- Five powers of `3` fit below eight powers of `2`, with a coarse
two-bit bound for each remainder step. -/
theorem three_pow_five_mul_add_le_two_pow_eight_mul_add (q r : ℕ) :
    3 ^ (5 * q + r) ≤ 2 ^ (8 * q + 2 * r) := by
  have hbase : (3 : ℕ) ^ 5 < 2 ^ 8 := by norm_num
  have hblocks : 3 ^ (5 * q) ≤ 2 ^ (8 * q) := by
    have h := Nat.pow_le_pow_left hbase.le q
    simpa only [← Nat.pow_mul] using h
  have hrem : 3 ^ r ≤ 2 ^ (2 * r) := by
    have h := Nat.pow_le_pow_left (by norm_num : (3 : ℕ) ≤ 2 ^ 2) r
    simpa only [← Nat.pow_mul] using h
  calc
    3 ^ (5 * q + r) = 3 ^ (5 * q) * 3 ^ r := by rw [Nat.pow_add]
    _ ≤ 2 ^ (8 * q) * 2 ^ (2 * r) := Nat.mul_le_mul hblocks hrem
    _ = 2 ^ (8 * q + 2 * r) := by rw [Nat.pow_add]


end Tao
end Collatz.L715
