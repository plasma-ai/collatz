/-
Collatz/G0Cycles/L77_CycleValuationBalance/Statement.lean -- the
statement of claim L77 (cycle valuation balance).

Wiki claim: wiki/theory/g0_cycles/L77_cycle_valuation_balance.
Statement field: Cycle valuation balance. Map convention: T, the shortcut map
T(x) = x/2 for even x and (3x + 1)/2 for odd x, on the nonzero
integers. Let x_0, ..., x_n = x_0 be a T-cycle traversal of period
n on Z \ {0} (n need not be the minimal period), with k >= 1 odd
steps, and let y_1, ..., y_k be its odd elements, listed with
multiplicity in traversal order. Then:
(i) (product identity, integer form)
Pi_{i=1..k} (3 y_i + 1) = 2^n * Pi_{i=1..k} y_i.
(ii) (valuation balance) For every odd prime p,
Sigma_{i=1..k} v_p(3 y_i + 1) = Sigma_{i=1..k} v_p(y_i),
and for p = 2, Sigma_{i=1..k} v_2(3 y_i + 1) = n (each y_i odd).
(iii) (support closure) Every odd prime dividing some 3 y_i + 1
divides some y_j, and conversely: a T-cycle's odd prime support is
closed under the odd-part-of-(3y + 1) step, in both directions.
Sign-free: the statement quantifies over ALL T-cycles on Z \ {0}
and holds verbatim on the negative cousin cycles; the
sign-explicitness burden falls on any future imbalance input
consumed against (ii).

Rendering notes:

* The traversal is L3's displayed traversal: `X : ℕ → ℤ` with
  `IsNonzeroTCycleTraversal X n` (`0 < n`, `X j ≠ 0` for `j ≤ n`,
  `X (j + 1) = collatzTZ (X j)` for `j < n`, `X n = X 0`), where
  `collatzTZ` is L2's ℤ-side shortcut map T. No minimality, positivity
  or sign hypothesis is imposed, so the negative cousin cycles are
  instances ("Sign-free ... holds verbatim" is this quantification).
* `y_1, ..., y_k` is the list `oddElements X n`: the values `X j` at
  the positions `j < n` with `X j` odd, in increasing `j` (traversal
  order), repeated positions counted separately (multiplicity); `k` is
  its length. "With k >= 1 odd steps" is read as describing every
  such traversal (L2 (a)), not as an extra hypothesis: the parts are
  stated for every traversal, a superset of the prose's scope.
* `Pi` and `Sigma` are `List.prod` and `List.sum` over that list.
* `v_p` is Mathlib's `padicValInt p`, the valuation of the absolute
  value (`v_p(-m) = v_p(m)`), with values in ℕ; "odd prime" is
  `p.Prime ∧ p ≠ 2`. The parenthetical "(each y_i odd)" is stated as
  the conjunct `∀ y ∈ oddElements X n, Odd y`.
* (iii)'s first sentence is the equivalence
  `(∃ y ∈ ys, p ∣ 3y + 1) ↔ (∃ y ∈ ys, p ∣ y)` for every odd prime p.
  The gloss after the colon is stated as its own conjunct: the cycle's
  odd prime support is the set of odd primes dividing some element
  `X j`, `j < n` (`oddPrimeSupport`), and an odd prime divides the
  odd part `oddPartZ (3 y_i + 1)` of some `3 y_i + 1` iff it lies in
  that support -- closure of the support under the step
  `y ↦ oddPartZ (3y + 1)` in both directions. `oddPartZ z` is
  `z / 2 ^ v_2(z)`, an exact division.
* "The sign-explicitness burden falls on any future imbalance input"
  is commentary with no formal counterpart.
-/
import Collatz.G0Cycles.L3_CycleProductIdentity.Statement

namespace Collatz.L77

/-- The odd elements `y_1, ..., y_k` of the displayed traversal
`X 0, ..., X n`: the values at the odd positions `j < n`, in traversal
order and with multiplicity. -/
def oddElements (X : ℕ → ℤ) (n : ℕ) : List ℤ :=
  ((List.range n).filter fun j => X j % 2 = 1).map X

/-- The odd part `z / 2 ^ v_2(z)` of an integer (exact division). -/
def oddPartZ (z : ℤ) : ℤ :=
  z / 2 ^ padicValInt 2 z

/-- `p` lies in the odd prime support of the traversal: it divides some
element `X j`, `j < n`. -/
def oddPrimeSupport (X : ℕ → ℤ) (n p : ℕ) : Prop :=
  ∃ j < n, (p : ℤ) ∣ X j

/-- (i) "Pi_{i=1..k} (3 y_i + 1) = 2^n * Pi_{i=1..k} y_i". -/
def productIdentity : Prop :=
  ∀ (X : ℕ → ℤ) (n : ℕ), IsNonzeroTCycleTraversal X n →
    ((oddElements X n).map fun y => 3 * y + 1).prod = 2 ^ n * (oddElements X n).prod

/-- (ii) "For every odd prime p, Sigma v_p(3 y_i + 1) = Sigma v_p(y_i),
and for p = 2, Sigma v_2(3 y_i + 1) = n (each y_i odd)". -/
def valuationBalance : Prop :=
  ∀ (X : ℕ → ℤ) (n : ℕ), IsNonzeroTCycleTraversal X n →
    (∀ p : ℕ, p.Prime → p ≠ 2 →
      ((oddElements X n).map fun y => padicValInt p (3 * y + 1)).sum =
        ((oddElements X n).map fun y => padicValInt p y).sum) ∧
    ((oddElements X n).map fun y => padicValInt 2 (3 * y + 1)).sum = n ∧
    (∀ y ∈ oddElements X n, Odd y)

/-- (iii) "Every odd prime dividing some 3 y_i + 1 divides some y_j, and
conversely: a T-cycle's odd prime support is closed under the
odd-part-of-(3y + 1) step, in both directions". -/
def supportClosure : Prop :=
  ∀ (X : ℕ → ℤ) (n : ℕ), IsNonzeroTCycleTraversal X n →
    ∀ p : ℕ, p.Prime → p ≠ 2 →
      ((∃ y ∈ oddElements X n, (p : ℤ) ∣ 3 * y + 1) ↔
        (∃ y ∈ oddElements X n, (p : ℤ) ∣ y)) ∧
      ((∃ y ∈ oddElements X n, (p : ℤ) ∣ oddPartZ (3 * y + 1)) ↔
        oddPrimeSupport X n p)

/-- L77: the integer product identity, the per-prime valuation balance,
and support closure over every nonzero T-cycle traversal. -/
def statement : Prop :=
  productIdentity ∧ valuationBalance ∧ supportClosure

end Collatz.L77
