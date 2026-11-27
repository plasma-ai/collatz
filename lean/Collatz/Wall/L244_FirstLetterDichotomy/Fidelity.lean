/-
Collatz/Wall/L244_FirstLetterDichotomy/Fidelity.lean --
statement-fidelity suite for claim L244 (first-letter dichotomy).

Wiki statement (wiki/theory/wall/wallb/d1/L244_first_letter_dichotomy):
"for odd v and odd q >= 3, EXACTLY ONE of v_2(qv + 1), v_2(qv - 1)
equals 1, where 'exactly one' is the explicit disjunction (A and
not B) or (B and not A). Companion OWNER form: for c in {+1, -1},
v_2(qv + c) = 1 <-> c == 2 - qv (mod 4). Both statements unfold to
padicValInt 2 (mathlib) plus integer hypotheses ONLY -- no orbit
semantics; the hypotheses are satisfiable (q = 3, v = 1) and the
quantifiers genuine."

The restatement pins land the card prose on the NAMED statement
parts (never a positional projection); consequence probes push the
card's witness (q, v) = (3, 1) and its companions through both
parts, realizing BOTH ownership classes and both signs of v;
value pins fix concrete valuations through the mod-4 test.

Junk-value note: `padicValInt 2` is total (junk 0 at n = 0); the
displays never evaluate it there -- for odd q ≥ 3 and odd v the
product qv is odd and qv ≠ ±1 (else q ∣ 1), so both neighbors
qv ± 1 are nonzero even integers. That nonzeroness is proved inside
the delivering theorems, not assumed.
-/
import Collatz.Wall.L244_FirstLetterDichotomy.Proof
import Mathlib.Tactic.NormNum

namespace Collatz.L244

/-! ### Restatement pins: card prose onto the named parts -/

-- "for odd v and odd q >= 3, EXACTLY ONE of v_2(qv + 1),
-- v_2(qv - 1) equals 1 ... the explicit disjunction (A and not B)
-- or (B and not A)" -- the dichotomy part, verbatim shape.
private theorem pin_1 (h : L244.statement) :
    ∀ q v : ℤ, 3 ≤ q → q % 2 = 1 → v % 2 = 1 →
      (padicValInt 2 (q * v + 1) = 1 ∧ ¬ padicValInt 2 (q * v - 1) = 1) ∨
        (padicValInt 2 (q * v - 1) = 1 ∧ ¬ padicValInt 2 (q * v + 1) = 1) :=
  h.1

-- "for c in {+1, -1}, v_2(qv + c) = 1 <-> c == 2 - qv (mod 4)" --
-- the owner part, verbatim shape.
private theorem pin_2 (h : L244.statement) :
    ∀ q v c : ℤ, 3 ≤ q → q % 2 = 1 → v % 2 = 1 → (c = 1 ∨ c = -1) →
      (padicValInt 2 (q * v + c) = 1 ↔ c ≡ 2 - q * v [ZMOD 4]) :=
  h.2

-- The claim delivers both named parts.
private theorem pin_3 : dichotomy := claim.1
private theorem pin_4 : owner := claim.2

/-! ### Non-vacuity: the card's witness and both ownership classes -/

-- The card's satisfiability witness (q, v) = (3, 1): hypotheses
-- hold, and the dichotomy instantiates.
private theorem pin_5 :
    (padicValInt 2 (3 * 1 + 1) = 1 ∧ ¬ padicValInt 2 (3 * 1 - 1) = 1) ∨
      (padicValInt 2 (3 * 1 - 1) = 1 ∧ ¬ padicValInt 2 (3 * 1 + 1) = 1) :=
  claim.1 3 1 (by norm_num) (by norm_num) (by norm_num)

-- MINUS class realized at (q, v) = (3, 1): qv = 3 ≡ 3 (mod 4), so
-- the owner is c = -1 (-1 ≡ 2 - 3 [ZMOD 4]) and v_2(2) = 1.
private theorem pin_6 : padicValInt 2 (3 * 1 + (-1)) = 1 :=
  (claim.2 3 1 (-1) (by norm_num) (by norm_num) (by norm_num)
    (Or.inr rfl)).mpr (by decide)

-- PLUS class realized at (q, v) = (3, 3): qv = 9 ≡ 1 (mod 4), so
-- the owner is c = +1 (1 ≡ 2 - 9 [ZMOD 4]) and v_2(10) = 1.
private theorem pin_7 : padicValInt 2 (3 * 3 + 1) = 1 :=
  (claim.2 3 3 1 (by norm_num) (by norm_num) (by norm_num)
    (Or.inl rfl)).mpr (by decide)

-- Both signs of v: at (q, v) = (3, -1) the hypothesis v % 2 = 1
-- holds (ℤ emod), qv = -3 ≡ 1 (mod 4), the owner is c = +1
-- (1 ≡ 2 - (-3) = 5 [ZMOD 4]) and v_2(-2) = 1.
private theorem pin_8 : padicValInt 2 (3 * (-1) + 1) = 1 :=
  (claim.2 3 (-1) 1 (by norm_num) (by norm_num) (by norm_num)
    (Or.inl rfl)).mpr (by decide)

-- The owner form also DENIES the non-owner: at (q, v) = (3, 1) the
-- plus sign does not own (1 ≢ 2 - 3 [ZMOD 4]).
private theorem pin_9 : ¬ padicValInt 2 (3 * 1 + 1) = 1 :=
  fun h => absurd ((claim.2 3 1 1 (by norm_num) (by norm_num)
    (by norm_num) (Or.inl rfl)).mp h) (by decide)

/-! ### Value pins: concrete valuations through the mod-4 test -/

-- v_2(2) = 1 and v_2(10) = 1 (the two owned neighbors above);
-- v_2(4) ≠ 1 and v_2(8) ≠ 1 (their non-owned partners).
private theorem pin_10 : padicValInt 2 (2 : ℤ) = 1 :=
  (padicValInt_two_eq_one_iff (by norm_num)).mpr (by norm_num)

private theorem pin_11 : padicValInt 2 (10 : ℤ) = 1 :=
  (padicValInt_two_eq_one_iff (by norm_num)).mpr (by norm_num)

private theorem pin_12 : ¬ padicValInt 2 (4 : ℤ) = 1 :=
  fun h => absurd ((padicValInt_two_eq_one_iff (by norm_num)).mp h)
    (by norm_num)

private theorem pin_13 : ¬ padicValInt 2 (8 : ℤ) = 1 :=
  fun h => absurd ((padicValInt_two_eq_one_iff (by norm_num)).mp h)
    (by norm_num)

-- The owner congruence is exclusive at a fixed (q, v): the two
-- candidate signs are never both owners (2 - qv picks one residue).
private theorem pin_14 (q v : ℤ) :
    ¬ ((1 : ℤ) ≡ 2 - q * v [ZMOD 4] ∧ (-1 : ℤ) ≡ 2 - q * v [ZMOD 4]) := by
  rintro ⟨h1, h2⟩
  have h := h1.trans h2.symm
  rw [Int.ModEq] at h
  omega

end Collatz.L244
