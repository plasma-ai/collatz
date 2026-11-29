/-
Collatz/G1Tower/L10773_EqualClockSmallInverse/Statement.lean -- the
statement of claim L10773 (equal-clock small inverse).

Wiki claim: wiki/theory/g1_tower/L10773_equal_clock_small_inverse.
Statement field: Let Q be an odd integer, Q>A=2^h>=2, s in {-1,1}, u,E>=1, H=2^E, X=A^u H, Y=Q^u and g=X-Y, with s*g>0. Suppose U=(h repeated u-1 times,h+E) and a length-u word V with the same total hu+E and every letter at least h form a positive odd integer unit-toll cycle for multiplier Q and toll s. Assume the transformed banks (Q-A)m+s are positive. At the start of U put z=((Q-A)m+s)/A^u. Then z is a positive odd integer, Yz=s+H modulo 2H, A^u z=s modulo Q-A, and z<=(H-1)Q^(u-1)(Q+AH)/abs(X^2-Y^2)<(Q/A)^(2u-1). If Q=3^d and d>=256, then u>d^2 and 0<z/H<1/(Q*2^((h-1/2)(u-1)))<1; in particular z is the least positive residue of s*Y^(-1) modulo H and no larger inverse lift can occur.

Rendering notes:

* `Q`, `s` are integers, `h, u, E` naturals; "`Q>A=2^h>=2`" is
  `1 ≤ h` and `2 ^ h < Q` (so `A = 2 ^ h ≥ 2`), "`s in {-1,1}`" is
  `s = 1 ∨ s = -1`, "`u, E >= 1`" is `1 ≤ u` and `1 ≤ E`. `H = 2 ^ E`,
  `X = A ^ u * H` is `clockX h u E`, `Y = Q ^ u` is `clockY Q u`, and
  `g = X - Y`; "`s*g>0`" is `0 < s * (clockX h u E - clockY Q u)`.
* Words are `List ℕ`. `U` is `seedWord h u E`, `u - 1` letters `h`
  followed by the letter `h + E`. `V` is a list of length `u`, sum
  `h * u + E`, every letter `≥ h`. "`U` and `V` form a positive odd
  integer unit-toll cycle" is a positive integer cycle `m` of the
  concatenated word `U ++ V` of length `2 u`, in the sense of claim
  L10762 (`Collatz.L10762.IsCycle Q s (U ++ V) m`: banks
  `m 0, ..., m (2u-1)` positive, `2 ^ K_i * m (i+1) = Q * m i + s`,
  `m (2u) = m 0`), whose banks are in addition odd (`IsSeedCycle`).
  The bank `m 0` is the bank at the start of `U`.
* "The transformed banks `(Q-A)m+s` are positive" is
  `0 < (Q - 2 ^ h) * m i + s` for every bank `i < 2 * u`.
* "Put `z = ((Q-A)m+s)/A^u`, then `z` is a positive odd integer" is
  the existence of an integer `z` with `A ^ u * z = (Q - A) * m 0 + s`,
  `0 < z` and `Odd z` (`IsCofactor`); every later assertion about `z`
  is made inside that existential.
* "`Yz=s+H` modulo `2H`" and "`A^u z=s` modulo `Q-A`" are
  `Int.ModEq` statements with moduli `2 * 2 ^ E` and `Q - 2 ^ h`.
* The bounds `z ≤ (H-1) Q^(u-1) (Q+AH) / |X^2-Y^2| < (Q/A)^(2u-1)` are
  read in ℝ with the integer quantities cast (the chain is stated as
  its two links `z ≤ ...` and `... < (Q/A)^(2u-1)`, together with their
  consequence `z < (Q/A)^(2u-1)`); the
  exponents `u - 1` and `2 * u - 1` are natural subtractions, harmless
  as `u ≥ 1`.
* "If `Q = 3^d` and `d >= 256`": `∀ d : ℕ, 256 ≤ d → Q = 3 ^ d → ...`.
  `u > d^2` is `d ^ 2 < u` in ℕ; `0 < z/H` and `z/H < 1/(Q 2^((h-1/2)(u-1)))`
  and `1/(Q 2^((h-1/2)(u-1))) < 1` are in ℝ, the power
  `2^((h-1/2)(u-1))` being `Real.rpow` with the real exponent
  `(h - 1/2) * (u - 1)`.
* "`z` is the least positive residue of `s Y^(-1)` modulo `H`" is
  `LeastResidue`: `0 < z < H`, `Y z ≡ s [ZMOD H]` (so `z ≡ s Y^(-1)`,
  `Y` being odd), and every positive `w` with `Y w ≡ s [ZMOD H]` has
  `z ≤ w`. "No larger inverse lift can occur" is read as: the only
  residue class representative in `(0, H)` is `z` itself, i.e. every
  `w` with `0 < w < H` and `Y w ≡ s [ZMOD H]` equals `z`, so a lift
  `z + k H` with `k ≥ 1` is never the cofactor.
-/
import Mathlib
import Collatz.G1Tower.L10762_UnitTollExactClosure.Statement

namespace Collatz.L10773

/-- `X = A^u H = 2^(h u + E)` with `A = 2^h` and `H = 2^E`. -/
def clockX (h u E : ℕ) : ℤ :=
  ((2 : ℤ) ^ h) ^ u * 2 ^ E

/-- `Y = Q^u`. -/
def clockY (Q : ℤ) (u : ℕ) : ℤ :=
  Q ^ u

/-- The seed word `U = (h repeated u-1 times, h+E)`. -/
def seedWord (h u E : ℕ) : List ℕ :=
  List.replicate (u - 1) h ++ [h + E]

/-- The seed `U` and a partner `V` (length `u`, total `h u + E`, every
letter `≥ h`) form a positive odd integer unit-toll cycle `m` for
multiplier `Q` and toll `s`: a positive integer cycle of `U ++ V` in the
sense of L10762 whose `2 u` banks are odd. -/
def IsSeedCycle (Q s : ℤ) (h u E : ℕ) (V : List ℕ) (m : ℕ → ℤ) : Prop :=
  V.length = u ∧ V.sum = h * u + E ∧ (∀ k ∈ V, h ≤ k) ∧
    Collatz.L10762.IsCycle Q s (seedWord h u E ++ V) m ∧ ∀ i < 2 * u, Odd (m i)

/-- `z = ((Q-A)m+s)/A^u` at the start of `U` is a positive odd integer. -/
def IsCofactor (Q s : ℤ) (h u : ℕ) (m : ℕ → ℤ) (z : ℤ) : Prop :=
  ((2 : ℤ) ^ h) ^ u * z = (Q - 2 ^ h) * m 0 + s ∧ 0 < z ∧ Odd z

/-- `z` is the least positive residue of `s Y^(-1)` modulo `H`, and the
only representative of that residue in `(0, H)`. -/
def LeastResidue (Y s H z : ℤ) : Prop :=
  0 < z ∧ z < H ∧ Y * z ≡ s [ZMOD H] ∧
    (∀ w : ℤ, 0 < w → Y * w ≡ s [ZMOD H] → z ≤ w) ∧
    (∀ w : ℤ, 0 < w → w < H → Y * w ≡ s [ZMOD H] → w = z)

/-- The full claim: the cofactor `z` of an equal-clock seed is a positive
odd integer with the stated congruences and bounds, and for `Q = 3^d`,
`d ≥ 256`, the depth bound, the smallness of `z / H` and the
least-residue conclusion. -/
def statement : Prop :=
  ∀ (Q s : ℤ) (h u E : ℕ) (V : List ℕ) (m : ℕ → ℤ),
    Odd Q → 1 ≤ h → (2 : ℤ) ^ h < Q → (s = 1 ∨ s = -1) → 1 ≤ u → 1 ≤ E →
    0 < s * (clockX h u E - clockY Q u) →
    IsSeedCycle Q s h u E V m →
    (∀ i < 2 * u, 0 < (Q - 2 ^ h) * m i + s) →
    ∃ z : ℤ, IsCofactor Q s h u m z ∧
      clockY Q u * z ≡ s + 2 ^ E [ZMOD 2 * 2 ^ E] ∧
      ((2 : ℤ) ^ h) ^ u * z ≡ s [ZMOD Q - 2 ^ h] ∧
      (z : ℝ) ≤ ((2 : ℝ) ^ E - 1) * (Q : ℝ) ^ (u - 1) * ((Q : ℝ) + 2 ^ h * 2 ^ E) /
        |((clockX h u E : ℤ) : ℝ) ^ 2 - ((clockY Q u : ℤ) : ℝ) ^ 2| ∧
      ((2 : ℝ) ^ E - 1) * (Q : ℝ) ^ (u - 1) * ((Q : ℝ) + 2 ^ h * 2 ^ E) /
        |((clockX h u E : ℤ) : ℝ) ^ 2 - ((clockY Q u : ℤ) : ℝ) ^ 2| <
        ((Q : ℝ) / 2 ^ h) ^ (2 * u - 1) ∧
      (z : ℝ) < ((Q : ℝ) / 2 ^ h) ^ (2 * u - 1) ∧
      ∀ d : ℕ, 256 ≤ d → Q = 3 ^ d →
        d ^ 2 < u ∧ 0 < (z : ℝ) / 2 ^ E ∧
          (z : ℝ) / 2 ^ E < 1 / ((Q : ℝ) * (2 : ℝ) ^ (((h : ℝ) - 1 / 2) * ((u : ℝ) - 1))) ∧
          1 / ((Q : ℝ) * (2 : ℝ) ^ (((h : ℝ) - 1 / 2) * ((u : ℝ) - 1))) < 1 ∧
          LeastResidue (clockY Q u) s (2 ^ E) z

end Collatz.L10773
