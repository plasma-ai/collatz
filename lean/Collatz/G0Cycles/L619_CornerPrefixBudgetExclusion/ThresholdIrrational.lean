/-
The row-461 non-integrality mechanism for the corner threshold.

Row 461 routes its strict `T > t0` through "t0 <= T is the certified floor and T
is not an integer (Delta == 2 mod 3 since A is odd, so gcd(Delta, 3) = 1;
Delta == 7 mod 8 since K is even and A >= 3, so Delta > 1; hence Delta does not
divide 3^K)".  Stage 1's certificate reaches strictness directly, so this module
records the FILED mechanism rather than repairing a missing dependency: the two
residue theorems already in `CornerFloorCertificate` are carried the rest of the
way to `Delta ∤ 3^K` and to the non-integrality of `3^K/Delta`.

Representation warning, established by experiment at this seat: introducing a
`def` for the natural `2^cornerA - 3^cornerK` makes the kernel evaluate the
generated equation lemma and dies with `deep recursion detected`.  This is the
same trap the stage-1 attack recorded for the natural-subtraction route, and it
is why the filed natural delta appears here only as an inline term while the
rational twin `cornerDelta` carries the arithmetic.

Plain declarations only: no claim surface, no pin, no tier assertion.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.CornerFloorCertificate

namespace Collatz.CornerPrefixBudget

theorem cornerNatDelta_pos : 0 < 2 ^ cornerA - 3 ^ cornerK :=
  Nat.sub_pos_of_lt corner_three_pow_lt_two_pow

theorem cornerNatDelta_mod_three_eq :
    (2 ^ cornerA - 3 ^ cornerK) % 3 = 2 := by
  have hcast :
      ((2 ^ cornerA - 3 ^ cornerK : ℕ) : ZMod 3) = ((2 : ℕ) : ZMod 3) := by
    rw [cornerNatDelta_mod_three]
    simp
  calc (2 ^ cornerA - 3 ^ cornerK) % 3
      = 2 % 3 :=
        (ZMod.natCast_eq_natCast_iff' (2 ^ cornerA - 3 ^ cornerK) 2 3).mp hcast
    _ = 2 := by norm_num

theorem cornerNatDelta_mod_eight_eq :
    (2 ^ cornerA - 3 ^ cornerK) % 8 = 7 := by
  have hcast :
      ((2 ^ cornerA - 3 ^ cornerK : ℕ) : ZMod 8) = ((7 : ℕ) : ZMod 8) := by
    rw [cornerNatDelta_mod_eight]
    simp
  calc (2 ^ cornerA - 3 ^ cornerK) % 8
      = 7 % 8 :=
        (ZMod.natCast_eq_natCast_iff' (2 ^ cornerA - 3 ^ cornerK) 7 8).mp hcast
    _ = 7 := by norm_num

/-- `gcd(Delta, 3) = 1`, the row's first residue consequence. -/
theorem three_not_dvd_cornerNatDelta :
    ¬ (3 ∣ 2 ^ cornerA - 3 ^ cornerK) := by
  have h := cornerNatDelta_mod_three_eq
  omega

/-- `Delta > 1`, the row's second residue consequence. -/
theorem one_lt_cornerNatDelta : 1 < 2 ^ cornerA - 3 ^ cornerK := by
  have h := cornerNatDelta_mod_eight_eq
  omega

/-- **The filed mechanism.**  `Delta` does not divide `3^K`. -/
theorem cornerNatDelta_not_dvd_three_pow :
    ¬ ((2 ^ cornerA - 3 ^ cornerK) ∣ 3 ^ cornerK) := by
  intro hdvd
  have hcop :
      Nat.Coprime (2 ^ cornerA - 3 ^ cornerK) (3 ^ cornerK) :=
    Nat.Prime.coprime_pow_of_not_dvd Nat.prime_three
      three_not_dvd_cornerNatDelta
  have hgcd :
      Nat.gcd (2 ^ cornerA - 3 ^ cornerK) (3 ^ cornerK) = 1 := hcop
  have hdvd1 : (2 ^ cornerA - 3 ^ cornerK) ∣ 1 := by
    have h := Nat.dvd_gcd (dvd_refl (2 ^ cornerA - 3 ^ cornerK)) hdvd
    rwa [hgcd] at h
  have hone := Nat.dvd_one.mp hdvd1
  have hgt := one_lt_cornerNatDelta
  omega

/-- **The corner threshold is not an integer.**  With the certified floor
`t0 ≤ T` this is the row's stated route to strict `t0 < T`; the stage-1
certificate `cornerT0_lt_threshold` reaches the same strictness directly, so the
two routes agree. -/
theorem cornerThreshold_ne_natCast (m : ℕ) : cornerThreshold ≠ (m : ℚ) := by
  intro hm
  have hne : cornerDelta ≠ 0 := ne_of_gt cornerDelta_pos
  rw [cornerThreshold, div_eq_iff hne, cornerDelta_eq_natCast] at hm
  have hnat : (3 ^ cornerK : ℕ) = m * (2 ^ cornerA - 3 ^ cornerK) := by
    exact_mod_cast hm
  exact cornerNatDelta_not_dvd_three_pow ⟨m, hnat.trans (Nat.mul_comm m _)⟩

/-- The floor is exact: `⌊T⌋ = t0`, from the strict rational sandwich. -/
theorem cornerThreshold_floor_eq : ⌊cornerThreshold⌋ = (cornerT0 : ℤ) := by
  have hlo := cornerT0_lt_threshold
  have hhi := threshold_lt_cornerT0_add_one
  refine Int.floor_eq_iff.mpr ⟨?_, ?_⟩
  · push_cast
    exact hlo.le
  · push_cast
    exact hhi

end Collatz.CornerPrefixBudget
