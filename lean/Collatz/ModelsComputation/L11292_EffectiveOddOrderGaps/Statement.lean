/-
Collatz/ModelsComputation/L11292_EffectiveOddOrderGaps/Statement.lean --
the statement of claim L11292 (effective gaps between odd digit Hankel
orders).

Wiki claim: wiki/theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps.
Statement field: Let 2<=q<p<2q be coprime integers and suppose one
positive ordinary integer y0 has an infinite integral path
q*y_(j+1)=p*y_j+(p-q)*e_j with e_j in {0,1}. Put B=bitlen(y0), and for
s>=0 let D_(s,d)=det(e_(s+i+j+1))_(0<=i,j<d). At each s the positive
orders with D_(s,d) odd are unbounded. Their first order is at most
B+s+1. If d is such an order, the next such order is at most
2^(d+1)+B+s+2. The bounds retain one unchanged original source and all
its endpoints. They bound locations of odd orders, not locations of
orders satisfying an additional height estimate, and give no survivor
exclusion.

Rendering notes:

* `p` and `q` are natural numbers (the hypotheses force `q >= 2`);
  coprimality is `Nat.Coprime p q`. The path is `y : ℕ → ℤ` with digits
  `e : ℕ → ℤ`, each `0` or `1`, satisfying the recurrence
  `q * y (j + 1) = p * y j + (p - q) * e j` in ℤ for every `j`. "One
  positive ordinary integer y0" is `y 0 = y0` with `0 < y0`, `y0 : ℕ`,
  and `B = bitlen(y0)` is `Nat.size y0` (so `y0 < 2 ^ B`).
* `hankelDet e s d` is the integer determinant of the `d x d` matrix
  `(e (s + i + j + 1))`; "`D_(s,d)` odd" is `Odd` of that integer.
  Orders are indexed by `d : ℕ`.
* "The positive orders with `D_(s,d)` odd are unbounded" is: for every
  `N` there is an order `d > N` (hence positive) with odd determinant.
* "Their first order is at most `B + s + 1`" is: some positive order
  `d <= B + s + 1` has odd determinant (the least positive odd order is
  at most the bound exactly when some positive odd order is).
* "If `d` is such an order, the next such order is at most
  `2^(d+1) + B + s + 2`" is: for every positive odd order `d` there is
  an odd order `d'` with `d < d' <= 2^(d+1) + B + s + 2` (the next odd
  order is at most the bound exactly when some odd order lies in
  `(d, bound]`).
* The three bounds are quantified at every `s : ℕ`, for every such `p`,
  `q`, `y0`, `y`, `e`. The closing sentences of the statement field (the
  bounds retain the one unchanged original source, bound locations of
  odd orders rather than of height-good orders, and give no survivor
  exclusion) are scope remarks, not mathematical assertions; the
  rendering retains the source by taking `B` from `y0` alone and
  asserts only the three bounds.
-/
import Mathlib

namespace Collatz.L11292

/-- The integer determinant `D_(s,d) = det (e_(s+i+j+1))_(0<=i,j<d)`. -/
def hankelDet (e : ℕ → ℤ) (s d : ℕ) : ℤ :=
  (Matrix.of fun i j : Fin d => e (s + i + j + 1)).det

/-- The statement of claim L11292. -/
def statement : Prop :=
  ∀ (p q : ℕ), 2 ≤ q → q < p → p < 2 * q → Nat.Coprime p q →
  ∀ (y0 : ℕ), 0 < y0 → ∀ (y e : ℕ → ℤ), y 0 = y0 →
  (∀ j, e j = 0 ∨ e j = 1) →
  (∀ j, (q : ℤ) * y (j + 1) = p * y j + ((p : ℤ) - q) * e j) →
  ∀ s : ℕ,
    (∀ N : ℕ, ∃ d, N < d ∧ Odd (hankelDet e s d)) ∧
    (∃ d, 0 < d ∧ d ≤ Nat.size y0 + s + 1 ∧ Odd (hankelDet e s d)) ∧
    (∀ d, 0 < d → Odd (hankelDet e s d) →
      ∃ d', d < d' ∧ d' ≤ 2 ^ (d + 1) + Nat.size y0 + s + 2 ∧
        Odd (hankelDet e s d'))

end Collatz.L11292
