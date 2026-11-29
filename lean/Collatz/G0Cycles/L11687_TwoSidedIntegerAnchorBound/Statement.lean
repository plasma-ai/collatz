/-
Collatz/G0Cycles/L11687_TwoSidedIntegerAnchorBound/Statement.lean -- the
statement of claim L11687 (two-sided integer anchor bound).

Wiki claim: wiki/theory/g0_cycles/L11687_two_sided_integer_anchor_bound.
Statement field: Let x_j be a closed odd integer orbit satisfying
2^a_i*x_(i+1)=m*x_i+d, with m in {3,5}, odd d!=0, and primitive positive
exponent word w. Let u be a primitive positive exponent word not
conjugate to w, with n letters, sum s, D_u=2^s-m^n and carry C_u at the
chosen anchor phase. If the next q letters agree with periodic u, with
exponent sum f, and the preceding p letters also agree, then
M=D_u*x_j-d*C_u is nonzero and divisible by 2^f*m^p, hence
2^f*m^p<=|D_u|*|x_j|+|d*C_u|. For positive ordinary 3x+1, max
x<=K*2^Delta*exp(Lambda)/(3 Lambda), where Lambda=A log 2-K log 3 and
Delta=range_i(i log2(3)-P_i), and P_i=sum_(j<i) a_j.

Rendering notes:

* Words are bi-infinite periodic sequences `ℤ → ℕ` (a word of `n`
  letters is its periodic extension): `IsPrimitiveWord n w` says the
  letters are positive, `n` is a period, `n > 0`, and no `0 < k < n` is
  a period, i.e. `n` is the least period (the word is primitive).
  "Conjugate" is `Conjugate u w`: `u` is a shift of `w`; for primitive
  words this is conjugacy of the finite words.
* The closed odd integer orbit is `x : ℤ → ℤ` with exponents
  `a : ℤ → ℕ` and `K` the length of `w`: every `x i` is odd,
  `x (i + K) = x i`, and `2 ^ a i * x (i + 1) = m * x i + d`.
* The anchor phase is the phase `0` of `u` (a rotation of a primitive
  word is a primitive word, so `u` ranges over all anchor phases);
  `wordCarry m n u = SUM_{i<n} m^{n-1-i} 2^{E_i}` with `E_i` the prefix
  sums of `u`, the carry for which `rho = d * C_u / D_u` is the
  periodic point of the affine recurrence along `u`. `s` is
  `wordSum n u` and `D_u` is `wordDenom m n u`.
* The source phase is `j : ℤ`. "The next q letters agree with periodic
  u" is `a (j + i) = u i` for `i < q`, "the preceding p letters also
  agree" is `a (j - 1 - i) = u (-1 - i)` for `i < p`; `f` is the sum
  of the next `q` letters of `a`. The conclusion is `M ≠ 0`,
  `2 ^ f * m ^ p ∣ M` and the displayed inequality, in `ℤ`.
* The last sentence is stated for `m = 3`, `d = 1`, positive `x i`
  (positive ordinary 3x+1 closed orbit, primitive word `w`), for
  every phase `i : ℤ` (that is "max x"). `A` is the sum of the `K`
  letters of one period, `P_i` the prefix sum `SUM_{j<i} a_j`,
  `Delta` the range (supremum minus infimum) of
  `i log2(3) - P_i` over the phases `i = 0, ..., K - 1`; `2^Delta` is
  the real power. `Lambda > 0` holds for such orbits (it is a
  positive sum of logarithms), so the quotient is the card's.
-/
import Mathlib

namespace Collatz.L11687

/-- A primitive positive exponent word of `n` letters, given as its
periodic extension to `ℤ`: positive letters, least period `n`. -/
def IsPrimitiveWord (n : ℕ) (w : ℤ → ℕ) : Prop :=
  0 < n ∧ (∀ i, 1 ≤ w i) ∧ (∀ i, w (i + n) = w i) ∧
    ∀ k : ℕ, 0 < k → k < n → ¬ ∀ i, w (i + k) = w i

/-- Two periodic words are conjugate when one is a shift of the other. -/
def Conjugate (u w : ℤ → ℕ) : Prop :=
  ∃ r : ℤ, ∀ i, u i = w (i + r)

/-- A closed odd integer orbit `x` with exponent sequence `a` of period
`K` for the affine recurrence `2^a_i * x_(i+1) = m * x_i + d`. -/
def IsClosedOddOrbit (m : ℕ) (d : ℤ) (K : ℕ) (a : ℤ → ℕ) (x : ℤ → ℤ) : Prop :=
  ∀ i, Odd (x i) ∧ x (i + K) = x i ∧
    (2 : ℤ) ^ a i * x (i + 1) = (m : ℤ) * x i + d

/-- The exponent sum `s` of the `n` letters of `u`. -/
def wordSum (n : ℕ) (u : ℤ → ℕ) : ℕ :=
  ∑ i ∈ Finset.range n, u i

/-- `D_u = 2^s - m^n`. -/
def wordDenom (m n : ℕ) (u : ℤ → ℕ) : ℤ :=
  2 ^ wordSum n u - (m : ℤ) ^ n

/-- The carry `C_u = SUM_{i<n} m^{n-1-i} 2^{E_i}` at phase `0` of `u`,
`E_i` the prefix sums of the letters. -/
def wordCarry (m n : ℕ) (u : ℤ → ℕ) : ℤ :=
  ∑ i ∈ Finset.range n, (m : ℤ) ^ (n - 1 - i) * 2 ^ (∑ l ∈ Finset.range i, u l)

/-- The integer local anchor bound: two-sided agreement with a distinct
periodic anchor. -/
def localBound : Prop :=
  ∀ (m : ℕ) (d : ℤ) (K : ℕ) (a : ℤ → ℕ) (x : ℤ → ℤ),
    (m = 3 ∨ m = 5) → Odd d → d ≠ 0 →
    IsClosedOddOrbit m d K a x → IsPrimitiveWord K a →
    ∀ (n : ℕ) (u : ℤ → ℕ), IsPrimitiveWord n u → ¬ Conjugate u a →
    ∀ (j : ℤ) (p q : ℕ),
      (∀ i : ℕ, i < q → a (j + i) = u i) →
      (∀ i : ℕ, i < p → a (j - 1 - i) = u (-1 - i)) →
      wordDenom m n u * x j - d * wordCarry m n u ≠ 0 ∧
      (2 : ℤ) ^ (∑ i ∈ Finset.range q, a (j + i)) * (m : ℤ) ^ p ∣
        wordDenom m n u * x j - d * wordCarry m n u ∧
      (2 : ℤ) ^ (∑ i ∈ Finset.range q, a (j + i)) * (m : ℤ) ^ p ≤
        |wordDenom m n u| * |x j| + |d * wordCarry m n u|

/-- The prefix height `i log2(3) - P_i`, `P_i = SUM_{j<i} a_j`. -/
noncomputable def prefixHeight (a : ℤ → ℕ) (i : ℕ) : ℝ :=
  (i : ℝ) * Real.logb 2 3 - ∑ l ∈ Finset.range i, (a l : ℝ)

/-- `Delta`, the range of the prefix heights over the phases
`0, ..., K - 1`. -/
noncomputable def heightRange (K : ℕ) (a : ℤ → ℕ) : ℝ :=
  (⨆ i : Fin K, prefixHeight a i) - ⨅ i : Fin K, prefixHeight a i

/-- `Lambda = A log 2 - K log 3`, `A` the exponent sum of one period. -/
noncomputable def clockExcess (K : ℕ) (a : ℤ → ℕ) : ℝ :=
  (∑ i ∈ Finset.range K, (a i : ℝ)) * Real.log 2 - (K : ℝ) * Real.log 3

/-- The maximum estimate for positive ordinary `3x+1` closed orbits. -/
def heightBound : Prop :=
  ∀ (K : ℕ) (a : ℤ → ℕ) (x : ℤ → ℤ),
    IsClosedOddOrbit 3 1 K a x → IsPrimitiveWord K a → (∀ i, 0 < x i) →
    ∀ i : ℤ, (x i : ℝ) ≤
      (K : ℝ) * (2 : ℝ) ^ heightRange K a * Real.exp (clockExcess K a) /
        (3 * clockExcess K a)

/-- The claim: the local integer anchor bound and the maximum estimate
for positive ordinary `3x+1`. -/
def statement : Prop :=
  localBound ∧ heightBound

end Collatz.L11687
