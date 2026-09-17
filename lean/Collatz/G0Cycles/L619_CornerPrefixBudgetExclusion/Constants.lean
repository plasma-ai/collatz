/-
Plain-namespace constants for the L619 corner-prefix budget core.

This is intentionally not a `Collatz.L619` claim surface: the module holds only
reusable kernel content, the constants that the `CornerPrefixBudget` core
modules and the L619 statement/proof/fidelity triple consume.
-/
import Collatz.Core
import Mathlib.Tactic

namespace Collatz.CornerPrefixBudget

/-- Odd-step count of the `m = 92` corner cell. -/
def cornerK : ℕ := 205632218873398596256

/-- Shortcut period of the `m = 92` corner cell. -/
def cornerA : ℕ := 325919355854421968365

/-- Certified integer immediately below the rational corner threshold. -/
def cornerT0 : ℕ := 11235001691093021257301

/-- Closing-price endpoint of the filed corner window. -/
def cornerXstar : ℕ := 17233559145553948757361

/-- Width from the certified floor to the closing-price endpoint. -/
def cornerD : ℕ := 5998557454460927500060

/-- Exact rational denominator of the corner threshold; positivity is certified
in `CornerFloorCertificate`.  Keeping it in `ℚ` prevents the kernel from ever
trying to normalize the astronomically large natural subtraction. -/
def cornerDelta : ℚ := (2 : ℚ) ^ cornerA - (3 : ℚ) ^ cornerK

/-- Rational corner threshold, with no overloading of Core's shortcut map. -/
def cornerThreshold : ℚ := (3 : ℚ) ^ cornerK / cornerDelta

theorem cornerD_eq_sub : cornerD = cornerXstar - cornerT0 := by
  norm_num [cornerD, cornerXstar, cornerT0]

theorem cornerT0_lt_two_pow_74 : cornerT0 < 2 ^ 74 := by
  norm_num [cornerT0]

theorem cornerK_gt_591 : 591 < cornerK := by
  norm_num [cornerK]

theorem cornerA_odd : Odd cornerA := by
  norm_num [cornerA]

theorem cornerK_even : Even cornerK := by
  norm_num [cornerK]

end Collatz.CornerPrefixBudget
