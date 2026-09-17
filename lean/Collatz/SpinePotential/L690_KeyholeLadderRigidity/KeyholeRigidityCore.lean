import Mathlib

/-!
# The finite core of keyhole ladder rigidity

Kernel core of claim L690 (keyhole ladder rigidity), whose card is
`collatz/theory/spine_potential/L690_keyhole_ladder_rigidity`.  This is a
fragment landing in `namespace Collatz.KeyholeRigidity`, not a claim surface:
it proves the two single-rung results below, while Lemma 1 (the single-rung
fiber) and Theorem 2 (ladder rigidity) of the filed statement remain
prose-side, on the card and in its derivation package.

Everything here is a single rung, stated over `ℕ` with no 2-adic machinery: the
rung is a modulus `2 ^ A` and an odd conductor `D` with `1 < D < 2 ^ A` (on the
card's ladder `D = |2 ^ A - 3 ^ K|`).  Two results:

* `res_zero_eq_res_one` — the **universal adjacent collision**: the seeds `0`
  and `1` both carry residue `0` at every admissible rung, so no ladder makes
  the residue family a faithful coordinate.
* `res_succ_iff` — the **single-rung translate criterion**, iff-shaped: `R` and
  `R + 1` share a rung's residue exactly when that rung's canonical bridge
  numerator at `R` is below `2 ^ A - D`.

The criterion is what drives the ladder optimum: on a *tight* rung (one with
`2 ^ A - D` small) it is a sharp constraint, and intersecting it over a ladder
of tight rungs leaves exactly the collision `res_zero_eq_res_one` forces.
-/

namespace Collatz.KeyholeRigidity

/-- The canonical bridge numerator at a rung: `[D * R]_{2 ^ A}`. -/
def xhat (A D R : ℕ) : ℕ := D * R % 2 ^ A

/-- The keyhole-visible residue at a rung: the bridge numerator mod `D`. -/
def res (A D R : ℕ) : ℕ := xhat A D R % D

lemma two_pow_pos (A : ℕ) : 0 < 2 ^ A := pow_pos (by norm_num) A

@[simp] lemma xhat_lt (A D R : ℕ) : xhat A D R < 2 ^ A :=
  Nat.mod_lt _ (two_pow_pos A)

/-- The seed `0` carries residue `0` at every rung. -/
@[simp] theorem res_zero (A D : ℕ) : res A D 0 = 0 := by
  simp [res, xhat]

/-- The seed `1` carries residue `0` at every rung with `D < 2 ^ A`: the
conductor is its own canonical representative, and it vanishes mod `D`. -/
@[simp] theorem res_one {A D : ℕ} (h : D < 2 ^ A) : res A D 1 = 0 := by
  simp [res, xhat, Nat.mod_eq_of_lt h]

/-- **The universal adjacent collision.**  At every admissible rung the two
distinct seeds `0` and `1` are indistinguishable to the keyhole reading.  No
ladder condition, no S-unit form and no infinitude of rungs can remove this, so
the residue family is never a faithful coordinate on all of `ℤ₂`. -/
theorem res_zero_eq_res_one {A D : ℕ} (h : D < 2 ^ A) :
    res A D 0 = res A D 1 := by
  rw [res_zero, res_one h]

/-- An odd `D > 1` never divides a power of two. -/
theorem not_dvd_two_pow {D : ℕ} (hodd : Odd D) (h1 : 1 < D) (A : ℕ) :
    ¬ D ∣ 2 ^ A := by
  intro hdvd
  obtain ⟨k, -, hkeq⟩ := (Nat.dvd_prime_pow Nat.prime_two).1 hdvd
  obtain ⟨m, hm⟩ := hodd
  rcases Nat.eq_zero_or_pos k with rfl | hkpos
  · simp at hkeq; omega
  · have h2 : 2 ∣ D := hkeq ▸ dvd_pow_self 2 hkpos.ne'
    omega

/-- Moving one step up the seed adds the conductor to the numerator. -/
lemma xhat_succ {A D R : ℕ} (hlt : D < 2 ^ A) :
    xhat A D (R + 1) = (xhat A D R + D) % 2 ^ A := by
  unfold xhat
  rw [Nat.mul_succ, Nat.add_mod, Nat.mod_eq_of_lt hlt]

/-- **The single-rung translate criterion**, iff-shaped.  The seeds `R` and
`R + 1` share this rung's keyhole residue exactly when the rung's canonical
bridge numerator at `R` lies below `2 ^ A - D`.

The hypothesis `¬ D ∣ 2 ^ A` is exactly what the wrap-around branch needs; on
the lead's ladder it is `not_dvd_two_pow` applied to an odd `D > 1`. -/
theorem res_succ_iff {A D R : ℕ} (hlt : D < 2 ^ A) (hnd : ¬ D ∣ 2 ^ A) :
    res A D (R + 1) = res A D R ↔ xhat A D R < 2 ^ A - D := by
  have hX : xhat A D R < 2 ^ A := xhat_lt A D R
  constructor
  · intro heq
    by_contra hge
    -- wrap-around branch: `2 ^ A ≤ xhat A D R + D`
    have hsum : 2 ^ A ≤ xhat A D R + D := by omega
    have hwrap : xhat A D (R + 1) = xhat A D R + D - 2 ^ A := by
      rw [xhat_succ hlt]
      exact Nat.mod_eq_sub_mod hsum ▸ Nat.mod_eq_of_lt (by omega)
    have hkey : xhat A D (R + 1) + 2 ^ A = xhat A D R + D := by omega
    -- `xhat (R+1) ≡ xhat R [MOD D]` by hypothesis, so `2 ^ A ≡ 0 [MOD D]`
    have hmod : xhat A D (R + 1) ≡ xhat A D R [MOD D] := heq
    have hA : xhat A D R + 2 ^ A ≡ xhat A D R + 0 [MOD D] := by
      calc xhat A D R + 2 ^ A
          ≡ xhat A D (R + 1) + 2 ^ A [MOD D] := (hmod.add_right _).symm
        _ = xhat A D R + D := hkey
        _ ≡ xhat A D R + 0 [MOD D] :=
            Nat.ModEq.add_left _ ((Nat.modEq_zero_iff_dvd).2 dvd_rfl)
    exact hnd ((Nat.modEq_zero_iff_dvd).1 (Nat.ModEq.add_left_cancel' _ hA))
  · intro hsmall
    -- no wrap-around: the numerator just moves up by `D`
    have hno : xhat A D (R + 1) = xhat A D R + D := by
      rw [xhat_succ hlt, Nat.mod_eq_of_lt (by omega)]
    rw [res, res, hno, Nat.add_mod_right]

end Collatz.KeyholeRigidity
