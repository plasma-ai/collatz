/-
Collatz/G0Cycles/L6_CycleAlgebraPackage/Statement.lean -- the statement
of claim L6 (cycle algebra package).

Wiki claim: wiki/theory/g0_cycles/L6_cycle_algebra_package.
Statement field: For d in {+1, -1} let T_d(x) = x/2 (x even), (3x + d)/2 (x odd) on
the odd-denominator rationals Q_odd (parity = numerator parity),
and C_d(x) = x/2 (x even), 3x + d (x odd); T_{+1} is the shortcut
map T. Package: (i) s-driven iterates satisfy 2^n x_n = 3^k x_0 +
d rho(s), rho(s) = sum_{s_j = 1} 3^{a_j} 2^j, a_j = #{i > j :
s_i = 1}; (ii) for n >= 1 the s-driven map has the unique rational
fixed point x_0(s, d) = d rho(s) / (2^n - 3^k); (iii) x_0(s, d)
lies in Q_odd and its genuine parity-driven T_d-orbit has parity
vector exactly s -- EVERY parity vector is realized by a rational
T_d-cycle; (iv) that cycle is integral iff (2^n - 3^k) | rho(s),
and every integer T_d-cycle arises this way; (v) a positive
integer T_{+1}-cycle satisfies 2^n = prod over odd steps
(3 + 1/x_j), hence 3^k < 2^n <= (3 + 1/x_min)^k, with right
equality iff the orbit is the trivial cycle traversed repeatedly;
negative T_{+1}-cycles (equivalently positive 3x-1 cousins) force
2^n < 3^k; (vi) under floor hypothesis H(V), (3V + 1)^k <=
V^k 2^n excludes every nontrivial positive integer T_{+1}-cycle
with n steps and k odd steps, deadness is monotone in n, and
the single test at n_min(k) = min{n : 2^n > 3^k} decides the whole
column k; (vii) contracting odd steps is a bijection between
C_d-cycles and T_d-cycles on nonzero integers with N = n + k,
K = k, minimum element preserved for positive cycles but NOT
necessarily for negative ones. [map: shortcut T_d + C bridge]

Rendering notes:

* `d : ℤ` with `d = 1 ∨ d = -1` throughout. `Td d` is T_d on `ℚ`, the
  parity of `x` being the parity of `x.num` (`Td` is defined on all of
  `ℚ`; Q_odd is `IsQOdd x := Odd x.den`). `Cd d` is C_d on `ℤ`. T = `Td 1`.
* A parity vector is `s : List Bool` (`true` is 1); `n = s.length`,
  `k = weight s = s.count true`. `rho` is the literal sum over positions
  `j < n` with `s_j = 1`, `a_j = (s.drop (j+1)).count true`. The s-driven
  map is `drive d s` (branch `s_j` at step `j`, whatever the parity).
* (i) is stated for `x_0 ∈ Q_odd` and for every prefix `s.take m`,
  `m ≤ n`, i.e. for every s-driven iterate `x_m`; `m = n` is the card's
  `x_n`.
* (ii) quantifies over `s ≠ []` (`n ≥ 1`); "the unique rational fixed
  point" is `drive d s x = x ↔ x = fixedPt d s` for all `x : ℚ`.
* (iii) quantifies over `s ≠ []` (where `x_0(s, d)` is defined by (ii)):
  `IsQOdd`, the genuine orbit's parity vector `parityVec d x n` is `s`,
  and the orbit returns after `n` steps (so it is a rational `T_d`-cycle).
* (iv): "that cycle is integral" is "every element of the orbit has
  denominator 1"; "every integer T_d-cycle arises this way" is: for an
  integer `x` with `T_d^n x = x`, `n ≥ 1` (a cycle of period `n`, not
  necessarily minimal), `x = x_0(s, d)` for `s` its own parity vector.
* (v): an integer `T_{+1}`-cycle of `n ≥ 1` steps through `x` is
  `(Td 1)^[n] x = x`; its elements are `(Td 1)^[j] x`, `j < n`; the odd
  steps are `oddSteps 1 x n` (the `j < n` with odd element), `k` is their
  number; `x_min` is any integer `m` that is attained by the orbit and is
  a lower bound for it. "Trivial cycle traversed repeatedly" is "every
  orbit element is 1 or 2". The 3x-1 cousin is `Td (-1)` on positive `x`;
  the card's "equivalently" (negation symmetry) is stated as both
  conclusions.
* (vi): `FloorHyp V` is H(V) (every `m` with `1 ≤ m ≤ V` has 1 in its
  `Td 1`-orbit). `IsPosCycle n k x` is a positive integer cycle with
  `n ≥ 1` steps and `k` odd steps; nontrivial is `x ∉ {1, 2}`. The dead
  test `(3V+1)^k ≤ V^k 2^n` is in ℕ. `nMin k = sInf {n | 3^k < 2^n}`. The
  unconditional dead range `n < nMin k` has no cycle at all (trivial ones
  included); "decides the whole column" is: passing the test at `nMin k`
  excludes every nontrivial positive cycle with `k` odd steps and any `n`.
* (vii): a `C_d`-cycle (`T_d`-cycle) on nonzero integers is its element
  set `S : Finset ℤ`: nonempty, `0 ∉ S`, closed under the map, and the map
  acts transitively on it (a single minimal-period orbit). "Contracting
  odd steps" is `contract d S`, removing the intermediates `3x + d`
  (`x` odd in `S`). `N = |S|` of the C-cycle, `n = |S'|` and `k` the
  number of odd elements of the T-cycle `S'`, `K` the number of odd
  elements of `S`. "Minimum preserved" is `IsLeast` transferring both
  ways for positive cycles; "NOT necessarily for negative" is the
  explicit witness `d = 1`, the `-17` cycle, whose C-minimum `-272` differs
  from its T-minimum `-136`.
-/
import Mathlib

namespace Collatz.L6

/-- `Q_odd`: the rationals with odd denominator. -/
def IsQOdd (x : ℚ) : Prop := Odd x.den

/-- `T_d` on `ℚ`: `x/2` for even numerator, `(3x + d)/2` for odd. -/
def Td (d : ℤ) (x : ℚ) : ℚ := if Even x.num then x / 2 else (3 * x + d) / 2

/-- `C_d` on `ℤ`: `x/2` for even `x`, `3x + d` for odd `x`. -/
def Cd (d : ℤ) (x : ℤ) : ℤ := if Even x then x / 2 else 3 * x + d

/-- The parity bit of a rational (`true` iff the numerator is odd). -/
def parity (x : ℚ) : Bool := decide (¬ Even x.num)

/-- The parity vector of the genuine `T_d`-orbit of `x`, first `n` steps. -/
def parityVec (d : ℤ) (x : ℚ) (n : ℕ) : List Bool :=
  (List.range n).map fun i => parity ((Td d)^[i] x)

/-- One s-driven step: branch `b` regardless of the actual parity. -/
def stepD (d : ℤ) (b : Bool) (x : ℚ) : ℚ := if b then (3 * x + d) / 2 else x / 2

/-- The s-driven map: the branches of `s` applied in order. -/
def drive (d : ℤ) : List Bool → ℚ → ℚ
  | [], x => x
  | b :: t, x => drive d t (stepD d b x)

/-- `k`: the number of ones of the parity vector. -/
def weight (s : List Bool) : ℕ := s.count true

/-- `rho(s) = sum_{s_j = 1} 3^{a_j} 2^j`, `a_j = #{i > j : s_i = 1}`. -/
def rho (s : List Bool) : ℤ :=
  ∑ j ∈ Finset.range s.length,
    if s.getD j false = true then 3 ^ ((s.drop (j + 1)).count true) * 2 ^ j else 0

/-- `x_0(s, d) = d rho(s) / (2^n - 3^k)`. -/
def fixedPt (d : ℤ) (s : List Bool) : ℚ :=
  ((d * rho s : ℤ) : ℚ) / (((2 : ℤ) ^ s.length - 3 ^ weight s : ℤ) : ℚ)

/-- The odd steps `j < n` of the `T_d`-orbit of the integer `x`. -/
def oddSteps (d : ℤ) (x : ℤ) (n : ℕ) : Finset ℕ :=
  (Finset.range n).filter fun j => parity ((Td d)^[j] (x : ℚ)) = true

/-- A positive integer `T_{+1}`-cycle with `n ≥ 1` steps and `k` odd steps. -/
def IsPosCycle (n k : ℕ) (x : ℤ) : Prop :=
  0 < x ∧ 1 ≤ n ∧ (Td 1)^[n] (x : ℚ) = x ∧ (oddSteps 1 x n).card = k

/-- The floor hypothesis `H(V)`: every positive integer `≤ V` has 1 in its
`T_{+1}`-orbit. -/
def FloorHyp (V : ℕ) : Prop :=
  ∀ m : ℕ, 1 ≤ m → m ≤ V → ∃ i : ℕ, (Td 1)^[i] (m : ℚ) = 1

/-- The exact integer dead test `(3V + 1)^k ≤ V^k 2^n`. -/
def DeadTest (V n k : ℕ) : Prop := (3 * V + 1) ^ k ≤ V ^ k * 2 ^ n

/-- `n_min(k) = min {n : 2^n > 3^k}`. -/
noncomputable def nMin (k : ℕ) : ℕ := sInf {n : ℕ | 3 ^ k < 2 ^ n}

/-- A `C_d`-cycle on nonzero integers, as its element set. -/
def IsCCycle (d : ℤ) (S : Finset ℤ) : Prop :=
  S.Nonempty ∧ 0 ∉ S ∧ (∀ x ∈ S, Cd d x ∈ S) ∧
    ∀ x ∈ S, ∀ y ∈ S, ∃ i : ℕ, (Cd d)^[i] x = y

/-- A `T_d`-cycle on nonzero integers, as its element set. -/
def IsTCycle (d : ℤ) (S : Finset ℤ) : Prop :=
  S.Nonempty ∧ 0 ∉ S ∧ (∀ x ∈ S, ∃ y ∈ S, Td d (x : ℚ) = (y : ℚ)) ∧
    ∀ x ∈ S, ∀ y ∈ S, ∃ i : ℕ, (Td d)^[i] (x : ℚ) = (y : ℚ)

/-- The number of odd elements of `S`. -/
def oddCount (S : Finset ℤ) : ℕ := (S.filter fun x => ¬ Even x).card

/-- The intermediates `3x + d`, `x` an odd element of `S`. -/
def intermediates (d : ℤ) (S : Finset ℤ) : Finset ℤ :=
  (S.filter fun x => ¬ Even x).image fun x => 3 * x + d

/-- Contracting the odd steps: `S` without its intermediates. -/
def contract (d : ℤ) (S : Finset ℤ) : Finset ℤ := S \ intermediates d S

/-- (i) The composition formula for every s-driven iterate. -/
def compositionFormula : Prop :=
  ∀ d : ℤ, (d = 1 ∨ d = -1) → ∀ (s : List Bool) (x₀ : ℚ), IsQOdd x₀ →
    ∀ m : ℕ, m ≤ s.length →
      (2 : ℚ) ^ m * drive d (s.take m) x₀ =
        3 ^ weight (s.take m) * x₀ + d * (rho (s.take m) : ℚ)

/-- (ii) For `n ≥ 1` the unique rational fixed point of the s-driven map. -/
def uniqueFixedPoint : Prop :=
  ∀ d : ℤ, (d = 1 ∨ d = -1) → ∀ s : List Bool, s ≠ [] →
    ∀ x : ℚ, drive d s x = x ↔ x = fixedPt d s

/-- (iii) Every parity vector is realized by a rational `T_d`-cycle. -/
def realization : Prop :=
  ∀ d : ℤ, (d = 1 ∨ d = -1) → ∀ s : List Bool, s ≠ [] →
    IsQOdd (fixedPt d s) ∧ parityVec d (fixedPt d s) s.length = s ∧
      (Td d)^[s.length] (fixedPt d s) = fixedPt d s

/-- (iv) The integrality criterion, and every integer cycle arises. -/
def integrality : Prop :=
  ∀ d : ℤ, (d = 1 ∨ d = -1) →
    (∀ s : List Bool, s ≠ [] →
      ((∀ i : ℕ, ((Td d)^[i] (fixedPt d s)).den = 1) ↔
        ((2 : ℤ) ^ s.length - 3 ^ weight s) ∣ rho s)) ∧
    (∀ (x : ℤ) (n : ℕ), 1 ≤ n → (Td d)^[n] (x : ℚ) = x →
      (x : ℚ) = fixedPt d (parityVec d (x : ℚ) n))

/-- (v) Product form and pinch for positive `T_{+1}`-cycles, and the
negative and cousin pinch. -/
def pinch : Prop :=
  (∀ x : ℤ, 0 < x → ∀ n : ℕ, 1 ≤ n → (Td 1)^[n] (x : ℚ) = x →
    (2 : ℚ) ^ n = ∏ j ∈ oddSteps 1 x n, (3 + 1 / (Td 1)^[j] (x : ℚ)) ∧
    ∀ m : ℤ, (∃ j < n, (Td 1)^[j] (x : ℚ) = m) → (∀ j < n, (m : ℚ) ≤ (Td 1)^[j] (x : ℚ)) →
      3 ^ (oddSteps 1 x n).card < 2 ^ n ∧
      (2 : ℚ) ^ n ≤ (3 + 1 / (m : ℚ)) ^ (oddSteps 1 x n).card ∧
      ((2 : ℚ) ^ n = (3 + 1 / (m : ℚ)) ^ (oddSteps 1 x n).card ↔
        ∀ j : ℕ, (Td 1)^[j] (x : ℚ) = 1 ∨ (Td 1)^[j] (x : ℚ) = 2)) ∧
  (∀ x : ℤ, x < 0 → ∀ n : ℕ, 1 ≤ n → (Td 1)^[n] (x : ℚ) = x →
    2 ^ n < 3 ^ (oddSteps 1 x n).card) ∧
  (∀ x : ℤ, 0 < x → ∀ n : ℕ, 1 ≤ n → (Td (-1))^[n] (x : ℚ) = x →
    2 ^ n < 3 ^ (oddSteps (-1) x n).card)

/-- (vi) The floor dead test, its monotonicity, and the column decision. -/
def deadTest : Prop :=
  (∀ k n : ℕ, n < nMin k → ∀ x : ℤ, ¬ IsPosCycle n k x) ∧
  ∀ V : ℕ, FloorHyp V →
    (∀ n k : ℕ, DeadTest V n k → ∀ x : ℤ, IsPosCycle n k x → x = 1 ∨ x = 2) ∧
    (∀ n n' k : ℕ, n ≤ n' → DeadTest V n k → DeadTest V n' k) ∧
    (∀ k : ℕ, DeadTest V (nMin k) k →
      ∀ n : ℕ, ∀ x : ℤ, IsPosCycle n k x → x = 1 ∨ x = 2)

/-- (vii) The `C ↔ T` bridge. -/
def bridge : Prop :=
  (∀ d : ℤ, (d = 1 ∨ d = -1) →
    Set.BijOn (contract d) {S | IsCCycle d S} {S | IsTCycle d S} ∧
    (∀ S : Finset ℤ, IsCCycle d S →
      S.card = (contract d S).card + oddCount (contract d S) ∧
        oddCount S = oddCount (contract d S)) ∧
    (∀ S : Finset ℤ, IsCCycle d S → (∀ x ∈ S, 0 < x) →
      ∀ m : ℤ, IsLeast (S : Set ℤ) m ↔ IsLeast ((contract d S : Finset ℤ) : Set ℤ) m)) ∧
  ∃ S : Finset ℤ, IsCCycle 1 S ∧ (∀ x ∈ S, x < 0) ∧
    ∃ m m' : ℤ, IsLeast (S : Set ℤ) m ∧ IsLeast ((contract 1 S : Finset ℤ) : Set ℤ) m' ∧
      m ≠ m'

/-- The full claim: the seven parts of the cycle algebra package. -/
def statement : Prop :=
  compositionFormula ∧ uniqueFixedPoint ∧ realization ∧ integrality ∧ pinch ∧
    deadTest ∧ bridge

end Collatz.L6
