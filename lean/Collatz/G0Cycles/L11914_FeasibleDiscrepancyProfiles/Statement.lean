/-
Collatz/G0Cycles/L11914_FeasibleDiscrepancyProfiles/Statement.lean -- the
statement of claim L11914 (feasible discrepancy profiles with few jumps).

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles.
Statement field: For a positive-closing binary word of length m with n B
letters and gcd(m,n)=1, normalized discrepancy levels satisfy (1) exactly.
With the closing extension k(m)=-1, one jump means k=0 and gcd(D,S)=1; two
jumps are impossible; three jumps occur exactly for k=1 on [h,l) and zero
elsewhere, where 1<=h<l<=min(n,m-n). In the last case gcd(D,S) divides the
nonzero resultant Res(2X^m-3,1-X^h+X^l), whose absolute value is less than
5^m.

Rendering notes:

* A word is a `List Bool`, `true` the letter B (`x = 1`) and `false` the
  letter with `x = 0`. The convention triple is `run w = (P, Q, S)`, the
  fold of the card's append rule from `P = Q = 1`, `S = 0` (all right
  sides use the old values); `D = Q - P` is `wordD w` in ℤ and `S` is
  `wordS w`. "Positive-closing" is `0 < wordD w`; with the length `m`
  and the count `n` of B letters it is `IsPositiveClosing m n w`.
* The hypotheses `0 < n < m` and `gcd(m, n) = 1` of the convention page
  are quantified at the front.
* `discrepancy m n w i = n i - m b_i`, `b_i` the number of B letters among
  the first `i` letters (`List.take`); the card's boundaries are
  `i = 1, ..., m`. `IsMinDiscrepancy` says `μ = min f_i` over that range,
  and `exponent` is `f_i - μ`.
* "The exponents have distinct residues modulo m" is the first conjunct;
  "write the exponent of residue rho as rho + m k(rho)" is `IsLevels`:
  `k : ℕ → ℤ` is read at `0 <= rho < m` (its values elsewhere are free,
  except that the closing extension is the hypothesis `k m = -1`), and the
  second conjunct says such a `k` exists.
* "Then k >= 0 and k(0) = 0. Its exact feasibility condition is (1)" is
  the third and fourth conjuncts: every levels function is nonnegative with
  `k 0 = 0` and satisfies (1) (`Feasible`), and conversely every
  nonnegative `k` with `k 0 = 0` satisfying (1) is the levels function of
  a positive-closing word of length `m` with `n` B letters. (1) is read
  with the case split `rho + n < m` / `rho + n >= m`, and
  `(rho + n) mod m` is `(ρ + n) % m`.
* A jump is `ρ ∈ [1, m]` with `k (ρ - 1) ≠ k ρ`; `jumps m k` counts them,
  with `k m = -1` the closing extension.
* "One jump means k = 0 and gcd(D, S) = 1" is stated as the equivalence
  `jumps = 1 ↔ k = 0 on [0, m)` together with `jumps = 1 → gcd = 1`;
  "two jumps are impossible" is `jumps ≠ 2`; "three jumps occur exactly
  for ..." is the equivalence with the profile `1_{[h, l)}` (`profile`)
  for some `1 <= h < l <= min(n, m - n)`, and the last conjunct says that
  every such profile is the levels function of a positive-closing word.
* "In the last case" is read for every `h, l` in that range whose profile
  is the levels function: the resultant `Res(2X^m - 3, 1 - X^h + X^l)`
  (`levelResultant`, Mathlib's Sylvester-determinant resultant over ℤ with
  the polynomials' own degrees) is nonzero, is divisible by
  `gcd(D, S)` (`Int.gcd`, cast to ℤ), and has absolute value below `5^m`.
-/
import Mathlib.RingTheory.Polynomial.Resultant.Basic

namespace Collatz.L11914

/-- One append step on the triple `(P, Q, S)`: the letter `x` (`true` is
the letter B) sets `P' = 3^(266+x) P`, `Q' = 2^(422+x) Q` and
`S' = 3^(266+x) S + 2^(422+x) Q`, all with the old values on the right. -/
def step (s : ℕ × ℕ × ℕ) (x : Bool) : ℕ × ℕ × ℕ :=
  (3 ^ (266 + x.toNat) * s.1, 2 ^ (422 + x.toNat) * s.2.1,
    3 ^ (266 + x.toNat) * s.2.2 + 2 ^ (422 + x.toNat) * s.2.1)

/-- The triple `(P, Q, S)` of a word, appended letter by letter from
`P = Q = 1`, `S = 0`. -/
def run (w : List Bool) : ℕ × ℕ × ℕ :=
  w.foldl step (1, 1, 0)

/-- `D = Q - P` of a word. -/
def wordD (w : List Bool) : ℤ :=
  ((run w).2.1 : ℤ) - ((run w).1 : ℤ)

/-- `S` of a word. -/
def wordS (w : List Bool) : ℤ :=
  ((run w).2.2 : ℤ)

/-- A positive-closing word of length `m` with `n` B letters: `D > 0`. -/
def IsPositiveClosing (m n : ℕ) (w : List Bool) : Prop :=
  w.length = m ∧ w.count true = n ∧ 0 < wordD w

/-- The discrepancy `f_i = n i - m b_i` at the boundary `i`, `b_i` the
number of B letters among the first `i` letters. -/
def discrepancy (m n : ℕ) (w : List Bool) (i : ℕ) : ℤ :=
  (n : ℤ) * i - (m : ℤ) * ((w.take i).count true : ℕ)

/-- `μ` is the minimum of the discrepancies `f_i`, `i = 1, ..., m`. -/
def IsMinDiscrepancy (m n : ℕ) (w : List Bool) (μ : ℤ) : Prop :=
  IsLeast ((fun i => discrepancy m n w i) '' Set.Icc 1 m) μ

/-- The exponent `f_i - μ` of the boundary `i` after subtracting `μ`. -/
def exponent (m n : ℕ) (w : List Bool) (μ : ℤ) (i : ℕ) : ℤ :=
  discrepancy m n w i - μ

/-- `k` is the levels function of `w`: the exponent of residue `ρ` is
`ρ + m k(ρ)`, after subtracting the minimum discrepancy. -/
def IsLevels (m n : ℕ) (w : List Bool) (k : ℕ → ℤ) : Prop :=
  ∃ μ : ℤ, IsMinDiscrepancy m n w μ ∧ ∀ i ∈ Set.Icc 1 m,
    exponent m n w μ i =
      (((exponent m n w μ i % m).toNat : ℕ) : ℤ)
        + (m : ℤ) * k (exponent m n w μ i % m).toNat

/-- The feasibility condition (1) on a levels function. -/
def Feasible (m n : ℕ) (k : ℕ → ℤ) : Prop :=
  ∀ ρ, ρ < m →
    (ρ + n < m →
      k ((ρ + n) % m) - k ρ = 0 ∨ k ((ρ + n) % m) - k ρ = -1) ∧
    (m ≤ ρ + n →
      k ((ρ + n) % m) - k ρ = 0 ∨ k ((ρ + n) % m) - k ρ = 1)

/-- The number of jumps of `k` on `ρ = 1, ..., m`: the `ρ` with
`k (ρ - 1) ≠ k ρ`. -/
def jumps (m : ℕ) (k : ℕ → ℤ) : ℕ :=
  ((Finset.Icc 1 m).filter (fun ρ => k (ρ - 1) ≠ k ρ)).card

/-- The profile `1_{[h, l)}`. -/
def profile (h l ρ : ℕ) : ℤ :=
  if h ≤ ρ ∧ ρ < l then 1 else 0

/-- The resultant `Res(2X^m - 3, 1 - X^h + X^l)` over ℤ. -/
noncomputable def levelResultant (m h l : ℕ) : ℤ :=
  Polynomial.resultant
    (2 * Polynomial.X ^ m - 3 : Polynomial ℤ)
    (1 - Polynomial.X ^ h + Polynomial.X ^ l : Polynomial ℤ)

/-- Claim L11914: the feasibility classification of levels functions and
the jump classification with the resultant bound. -/
def statement : Prop :=
  ∀ m n : ℕ, 0 < n → n < m → Nat.Coprime m n →
  ∀ w : List Bool, IsPositiveClosing m n w →
    (∀ μ, IsMinDiscrepancy m n w μ →
      ∀ i ∈ Set.Icc 1 m, ∀ j ∈ Set.Icc 1 m,
        exponent m n w μ i % m = exponent m n w μ j % m → i = j) ∧
    (∃ k, IsLevels m n w k) ∧
    (∀ k, IsLevels m n w k →
      (∀ ρ, ρ < m → 0 ≤ k ρ) ∧ k 0 = 0 ∧ Feasible m n k) ∧
    (∀ k : ℕ → ℤ, (∀ ρ, ρ < m → 0 ≤ k ρ) → k 0 = 0 → Feasible m n k →
      ∃ w', IsPositiveClosing m n w' ∧ IsLevels m n w' k) ∧
    (∀ k, IsLevels m n w k → k m = -1 →
      (jumps m k = 1 ↔ ∀ ρ, ρ < m → k ρ = 0) ∧
      (jumps m k = 1 → Int.gcd (wordD w) (wordS w) = 1) ∧
      jumps m k ≠ 2 ∧
      (jumps m k = 3 ↔ ∃ h l, 1 ≤ h ∧ h < l ∧ l ≤ min n (m - n) ∧
        ∀ ρ, ρ < m → k ρ = profile h l ρ) ∧
      ∀ h l, 1 ≤ h → h < l → l ≤ min n (m - n) →
        (∀ ρ, ρ < m → k ρ = profile h l ρ) →
        levelResultant m h l ≠ 0 ∧
        ((Int.gcd (wordD w) (wordS w) : ℕ) : ℤ) ∣ levelResultant m h l ∧
        |levelResultant m h l| < 5 ^ m) ∧
    (∀ h l, 1 ≤ h → h < l → l ≤ min n (m - n) →
      ∃ w', IsPositiveClosing m n w' ∧ IsLevels m n w' (profile h l))

end Collatz.L11914
