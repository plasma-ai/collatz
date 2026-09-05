/-
Collatz/Wall/L244_FirstLetterDichotomy/NeighborValuations.lean --
2-adic neighbor-valuation vocabulary: the valuation-1 test in mod-4
coordinates and the first-letter dichotomy/owner theorems over the
integers.

Shared-vocabulary staging: the theorems here ARE claim L244's two
displays (the claim's card, at
collatz/theory/wall/wallb/d1/L244_first_letter_dichotomy, names both
declarations; the ledger row is collatz/lemmas.md). They live in this
claim folder as plain `namespace Collatz` vocabulary until a third
committed Wall consumer prompts the area manager to promote them to
area-shared vocabulary. The wider wall swap-domain vocabulary (the
wall-datum point, the anchor/sign swap chart, the named (q, c)
instances) does not live here -- L244 does not consume it.

The load-bearing 2-adic fact: "for odd v and odd q >= 3, exactly one
of v_2(q v + 1), v_2(q v - 1) equals 1 (consecutive evens; mod-4
form: the unique e = 1 owner is c == 2 - q v mod 4)". The dichotomy
is pinned as the primitive in its own right, not read through a
determinacy lemma (L255's F2-D). v_2 is `padicValInt 2` (the two
2-adic valuations of mathlib agree with Core's `padicValNat` on
naturals). The dichotomy is stated over ℤ (odd v of either sign --
no positivity hypothesis on v); "exactly one" is the explicit
disjunction (P ∧ ¬Q) ∨ (Q ∧ ¬P), no `Xor'` dependency (a disclosed,
intentional deviation of form, not content; the claim card carries
the disclosure).
-/
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.NormNum

namespace Collatz

/-- The valuation-1 test in mod-4 coordinates: for nonzero `n`,
`v_2(n) = 1` iff `n ≡ 2 (mod 4)` (an even number whose half is
odd). The dichotomy and owner lemmas below are this test read along
the "consecutive evens" `qv - 1, qv + 1`. -/
theorem padicValInt_two_eq_one_iff {n : ℤ} (hn : n ≠ 0) :
    padicValInt 2 n = 1 ↔ n % 4 = 2 := by
  have h1 := padicValInt_dvd_iff (p := 2) 1 n
  have h2 := padicValInt_dvd_iff (p := 2) 2 n
  norm_num at h1 h2
  constructor
  · intro hv
    have hd1 : (2 : ℤ) ∣ n := h1.mpr (Or.inr (by omega))
    have hd2 : ¬ (4 : ℤ) ∣ n := fun hd => by
      rcases h2.mp hd with h | h
      · exact hn h
      · omega
    omega
  · intro hm
    have hd1 : 1 ≤ padicValInt 2 n := by
      rcases h1.mp (by omega) with h | h
      · exact absurd h hn
      · exact h
    have hd2 : ¬ 2 ≤ padicValInt 2 n := fun hle =>
      absurd (h2.mpr (Or.inr hle)) (by omega)
    omega

/-- **The first-letter dichotomy** (claim L244, first display): "for
odd v and odd q >= 3, exactly one of v_2(q v + 1), v_2(q v - 1)
equals 1" -- the two neighbors of the odd number `qv` are
consecutive evens, exactly one of which is `2 mod 4`. "Exactly one"
is the explicit disjunction (a disclosed deviation of form, not
content -- the claim card carries the disclosure). -/
theorem wallFirstLetter_dichotomy {q v : ℤ} (hq3 : 3 ≤ q)
    (hq : q % 2 = 1) (hv : v % 2 = 1) :
    (padicValInt 2 (q * v + 1) = 1 ∧ ¬ padicValInt 2 (q * v - 1) = 1) ∨
      (padicValInt 2 (q * v - 1) = 1 ∧ ¬ padicValInt 2 (q * v + 1) = 1) := by
  have hodd : (q * v) % 2 = 1 := by
    rw [Int.mul_emod, hq, hv]
    norm_num
  have hne1 : q * v ≠ 1 := fun h => by
    have hd : q ∣ 1 := ⟨v, h.symm⟩
    have := Int.le_of_dvd (by norm_num) hd
    omega
  have hnem1 : q * v ≠ -1 := fun h => by
    have hd : q ∣ 1 := (dvd_neg).mp ⟨v, h.symm⟩
    have := Int.le_of_dvd (by norm_num) hd
    omega
  rw [padicValInt_two_eq_one_iff (by omega),
    padicValInt_two_eq_one_iff (by omega)]
  omega

/-- **The dichotomy's mod-4 owner form** (claim L244, second
display): "the unique e = 1 owner is c == 2 - q v mod 4" -- for a
sign `c in {+1, -1}`, the neighbor `qv + c` has `v_2 = 1` exactly
when `c ≡ 2 - qv (mod 4)`. -/
theorem wallFirstLetter_owner {q v c : ℤ} (hq3 : 3 ≤ q)
    (hq : q % 2 = 1) (hv : v % 2 = 1) (hc : c = 1 ∨ c = -1) :
    padicValInt 2 (q * v + c) = 1 ↔ c ≡ 2 - q * v [ZMOD 4] := by
  have hodd : (q * v) % 2 = 1 := by
    rw [Int.mul_emod, hq, hv]
    norm_num
  have hne1 : q * v ≠ 1 := fun h => by
    have hd : q ∣ 1 := ⟨v, h.symm⟩
    have := Int.le_of_dvd (by norm_num) hd
    omega
  have hnem1 : q * v ≠ -1 := fun h => by
    have hd : q ∣ 1 := (dvd_neg).mp ⟨v, h.symm⟩
    have := Int.le_of_dvd (by norm_num) hd
    omega
  rcases hc with rfl | rfl <;>
    rw [padicValInt_two_eq_one_iff (by omega), Int.modEq_iff_dvd] <;>
    omega

end Collatz
