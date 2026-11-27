/-
Collatz/ModelsComputation/L1216_S3ArithmeticProgressionMixing/Statement.lean
-- the statement of claim L1216 (S3 arithmetic-progression mixing).

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing.
Statement field: Let g(w) be the ordered permutation product with digit 0 acting by
S=(01) and digit 1 by R=(012) on {0,1,2}. There is an absolute C
such that for every nonempty finite interval I of nonnegative integers,
M>=1, residue r modulo M and h in S3, the absolute difference between
the number of n in I with n=r modulo M and g(bin(n))=h and one sixth
of the number with n=r modulo M is at most C |I|^alpha,
alpha=(2+log_2(3))/4<1. Binary representations may be canonical
(bin(0)=0) or padded to any fixed width sufficient for I. The same
bound holds after adjoining fixed prefix and suffix group products.

Rendering notes:

* S3 is `Equiv.Perm (Fin 3)` with the points 0, 1, 2 of the prose
  being `0, 1, 2 : Fin 3`; `S` is `swap 0 1` and `R` is `finRotate 3`,
  the cycle 0 -> 1 -> 2 -> 0. A digit `d` acts by `S` when `d = 0` and
  by `R` otherwise (the digits that occur are 0 and 1).
* "Ordered permutation product" is the product in the group `Perm (Fin 3)`
  of the digit permutations in the order the digits are read, most
  significant first: `g [d_1, ..., d_k] = act d_1 * ... * act d_k`
  (`gWord`, a `List.prod` over the mapped word). The opposite reading
  of the group product is not rendered.
* A binary word is a `List ℕ` of digits, most significant first.
  `bin n` is the canonical numeral, `Nat.digits 2 n` reversed, with
  `bin 0 = [0]` (the card's `bin(0)=0`).
* A word padded to width `w` is `padBin w n`: `w - |bin n|` leading
  zero digits followed by `bin n`. "A fixed width sufficient for I" is
  `∀ n ∈ I, (bin n).length ≤ w`, i.e. every number of `I` has at most
  `w` binary digits; the width `w` is then the same for all `n` in `I`.
  The padding digits are digits 0 and so act by `S`.
* A nonempty finite interval of nonnegative integers is
  `Finset.Icc a b` with `a ≤ b` (`a b : ℕ`); `|I|` is its cardinality.
  The residue `r` is a natural number and `n = r modulo M` is
  `n ≡ r [MOD M]`, which covers every residue class.
* The absolute constant `C` is a real number chosen before `I`, `M`,
  `r`, `h`, the width `w` and the prefix/suffix; `alpha` is
  `(2 + logb 2 3) / 4`, the real power `|I|^alpha` being `rpow`.
  The counts are cast to ℝ and the difference `count_h - count / 6` is
  `disc`.
* "After adjoining fixed prefix and suffix group products" is the
  quantification over `p q : Perm (Fin 3)`: the product is
  `p * g(word) * q`. The bound is stated for every pair `(p, q)`
  (the pair `(1, 1)` is the unadorned `g`), both for the canonical
  numerals and for every padded width sufficient for `I`.
-/
import Mathlib

namespace Collatz.L1216

open Equiv

/-- The digit-0 permutation `S = (0 1)` of `{0, 1, 2}`. -/
def S : Perm (Fin 3) := swap 0 1

/-- The digit-1 permutation `R = (0 1 2)` of `{0, 1, 2}`. -/
def R : Perm (Fin 3) := finRotate 3

/-- The permutation acted by a digit: `S` for the digit 0, `R` for the
digit 1. -/
def act (d : ℕ) : Perm (Fin 3) := if d = 0 then S else R

/-- The ordered product of the digit permutations of a word, read most
significant digit first. -/
def gWord (w : List ℕ) : Perm (Fin 3) := (w.map act).prod

/-- The canonical binary numeral of `n`, most significant digit first,
with `bin 0 = [0]`. -/
def bin (n : ℕ) : List ℕ := if n = 0 then [0] else (Nat.digits 2 n).reverse

/-- The numeral of `n` padded with leading zeros to width `w`. -/
def padBin (w n : ℕ) : List ℕ := List.replicate (w - (bin n).length) 0 ++ bin n

/-- The exponent `alpha = (2 + log_2 3) / 4`. -/
noncomputable def alpha : ℝ := (2 + Real.logb 2 3) / 4

/-- The discrepancy on the interval `I` of the progression `n = r mod M`:
`|#{n in I : n = r mod M, f n = h} - (1/6) #{n in I : n = r mod M}|`. -/
noncomputable def disc (I : Finset ℕ) (M r : ℕ) (f : ℕ → Perm (Fin 3))
    (h : Perm (Fin 3)) : ℝ :=
  |((I.filter (fun n => n ≡ r [MOD M] ∧ f n = h)).card : ℝ)
    - (1 / 6) * ((I.filter (fun n => n ≡ r [MOD M])).card : ℝ)|

/-- Uniform sublinear discrepancy of the S3 digit action against every
integer congruence, for canonical and padded numerals and every prefix
and suffix product. -/
def statement : Prop :=
  ∃ C : ℝ, ∀ a b : ℕ, a ≤ b → ∀ M : ℕ, 1 ≤ M → ∀ r : ℕ, ∀ h : Perm (Fin 3),
    ∀ p q : Perm (Fin 3),
      disc (Finset.Icc a b) M r (fun n => p * gWord (bin n) * q) h
          ≤ C * ((Finset.Icc a b).card : ℝ) ^ alpha ∧
        ∀ w : ℕ, (∀ n ∈ Finset.Icc a b, (bin n).length ≤ w) →
          disc (Finset.Icc a b) M r (fun n => p * gWord (padBin w n) * q) h
            ≤ C * ((Finset.Icc a b).card : ℝ) ^ alpha

end Collatz.L1216
