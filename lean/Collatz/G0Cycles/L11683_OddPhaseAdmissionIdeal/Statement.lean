/-
Collatz/G0Cycles/L11683_OddPhaseAdmissionIdeal/Statement.lean -- the
statement of claim L11683 (odd phase combinations and the admission
ideal).

Wiki claim: wiki/theory/g0_cycles/L11683_odd_phase_admission_ideal.
Statement field: Let w be a positive exponent word of length K and total
A, D=2^A-3^K>0, C_i its rotated forcing numerators and g=gcd(D,C_0). For
every integer coefficient vector of odd sum, N=sum_i c_i C_i is odd and
nonzero; if D divides C_0, then D divides N and core6(N)>=D. Moreover the
minimum of core6(N) over all such vectors is exactly g, where core6
removes all factors of 2 and 3 from the absolute value.

Rendering notes:

* A word is a `List ℕ`; "positive exponent word of length K" is
  `w ≠ []` (so K ≥ 1) with every letter `≥ 1`. `D > 0` is the
  hypothesis `0 < wordDenom w`, with `A = w.sum` and `K = w.length`.
* `C_i` is `phaseNumerator w i = wordRho (w.rotate i)`, the forcing
  numerator `sum_{j<K} 3^{K-1-j} 2^{P_j}` (`P_j` the prefix sums, as in
  the card's proof) of the i-th rotation of w; `wordRho` is written in
  that prefix-sum display form. `C_0` is `phaseNumerator w 0` and
  `g = Int.gcd D C_0`.
* An integer coefficient vector is `c : ℕ → ℤ`, of which only the
  entries `c 0, ..., c (K-1)` are used (sums run over `Finset.range K`);
  every vector `Fin K → ℤ` arises, so quantifying over `c : ℕ → ℤ` is
  quantifying over all coefficient vectors. "Odd sum" is
  `Odd (∑ i ∈ range K, c i)`.
* `core6 n` is `|n|` divided by its full 2-part and its full 3-part (the
  `Nat.factorization` exponents of 2 and 3), so it removes all factors of
  2 and 3; it is a natural number.
* "The minimum of core6(N) over all such vectors is exactly g" is
  `IsLeast` of the set of values `core6 N` over odd-sum vectors at `g`:
  the minimum exists, is attained, and equals g.
-/
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.List.Rotate
import Mathlib.Algebra.Ring.Parity

namespace Collatz.L11683

/-- The forcing numerator `sum_{i<|w|} 3^{|w|-1-i} 2^{P_i}` of a word,
`P_i` the sum of its first `i` letters. -/
def wordRho (w : List ℕ) : ℤ :=
  ∑ i ∈ Finset.range w.length, 3 ^ (w.length - 1 - i) * 2 ^ (w.take i).sum

/-- `D = 2^A - 3^K` with `A` the letter sum and `K` the length. -/
def wordDenom (w : List ℕ) : ℤ :=
  2 ^ w.sum - 3 ^ w.length

/-- `C_i`: the forcing numerator of the `i`-th rotation of `w`. -/
def phaseNumerator (w : List ℕ) (i : ℕ) : ℤ :=
  wordRho (w.rotate i)

/-- `N = sum_i c_i C_i` for the coefficient vector `c`. -/
def phaseCombination (w : List ℕ) (c : ℕ → ℤ) : ℤ :=
  ∑ i ∈ Finset.range w.length, c i * phaseNumerator w i

/-- `core6 n`: the absolute value of `n` with all factors of 2 and 3
removed. -/
def core6 (n : ℤ) : ℕ :=
  n.natAbs / (2 ^ n.natAbs.factorization 2 * 3 ^ n.natAbs.factorization 3)

/-- The statement of claim L11683. -/
def statement : Prop :=
  ∀ w : List ℕ, w ≠ [] → (∀ a ∈ w, 1 ≤ a) → 0 < wordDenom w →
    (∀ c : ℕ → ℤ, Odd (∑ i ∈ Finset.range w.length, c i) →
      Odd (phaseCombination w c) ∧ phaseCombination w c ≠ 0) ∧
    (wordDenom w ∣ phaseNumerator w 0 →
      ∀ c : ℕ → ℤ, Odd (∑ i ∈ Finset.range w.length, c i) →
        wordDenom w ∣ phaseCombination w c ∧
          wordDenom w ≤ (core6 (phaseCombination w c) : ℤ)) ∧
    IsLeast {m : ℕ | ∃ c : ℕ → ℤ, Odd (∑ i ∈ Finset.range w.length, c i) ∧
        m = core6 (phaseCombination w c)}
      (Int.gcd (wordDenom w) (phaseNumerator w 0))

end Collatz.L11683
