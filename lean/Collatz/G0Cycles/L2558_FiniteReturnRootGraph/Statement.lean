/-
Collatz/G0Cycles/L2558_FiniteReturnRootGraph/Statement.lean -- the
statement of claim L2558 (finite return-root graph).

Wiki claim: wiki/theory/g0_cycles/L2558_finite_return_root_graph.
Statement field: Fix odd m>=3, nonzero integer b, and d>=1. For positive exponent words
u of length d define z(u)=b*N(u)/(2^sum(u)-m^d). Among z(u)>0 the maximum
is attained at u=(a-d+1,1,...,1), where a=ceil(log_2(m^d)) for b>0 and
a=floor(log_2(m^d)) for b<0. Its numerator is
m^(d-1)+2^(a-d+1)*(m^(d-1)-2^(d-1))/(m-2). Projection of these roots
to either adjacent positive odd numerator point on grids of denominator
g dividing a fixed positive odd q yields a finite graph inside (0,H_d+2].
This bounds the refinement graph, not complete ordinary orbits. For odd
integer b>0, a positive odd-rational seed whose actual d-word has a positive
root cannot project back to itself on a divisor of its reduced denominator
unless it actually returns after d steps.

Rendering notes:

* A positive exponent word of length d is a `List ℕ` with `IsWord`
  (length d, every letter at least 1). `N(u)` is `numer`, the prose's
  `SUM_{j<d} m^(d-1-j) 2^(u_0+...+u_{j-1})` (the proof page's display
  of `N`); `sum(u)` is `u.sum`; `z(u)` is `root`, computed in ℚ (its
  denominator `2^sum(u) - m^d` never vanishes since m is odd and at
  least 3).
* `a` is `topExp`: `⌈log_2 (m^d)⌉` (for b > 0) or `⌊log_2 (m^d)⌋`
  (for b < 0) of the real logarithm `Real.logb 2`, as natural numbers
  (`⌈ ⌉₊`, `⌊ ⌋₊`); the maximizing word is `maxWord` and `H_d` is
  `Hd = z(maxWord)`.
* The maximum clause states that `maxWord` is a positive word with
  `z > 0`, that every positive word with `z > 0` has `z ≤ z(maxWord)`,
  and the displayed numerator formula for `N(maxWord)` in ℚ (the
  exponent `a - d + 1` is a natural subtraction; the proof shows
  `a ≥ d`).
* The projection of a root `z` to the grid of denominator `g` is
  `Proj g z`: the points `h/g` with `h` an odd positive integer that
  are the odd-numerator point `h0/g` with `h0 ≤ z g < h0 + 2` (`h0`
  the largest odd integer below `z g`) or its upper neighbour
  `(h0 + 2)/g`; points with nonpositive numerator are dropped.
* "Grids of denominator g dividing a fixed positive odd q": `q` is
  `Odd q`, `g ∣ q` ranges over all divisors. The native refinement
  graph's own choices (`g = gcd(den x, |2^s - m^d|)` with `den x ∣ q`,
  or the restored source grid `gcd(q, |2^s - m^d|)`) are among these
  divisors, so the graph rendered here contains both variants.
* The graph: `Edge m b d q x y` holds when `x` has an actual d-word
  `u` (so `z(u)` is the root of the actual word of `x`), the root is
  positive, and `y` projects it on a grid `g ∣ q`. Returns are not
  pruned (more edges only strengthens finiteness). "Yields a finite
  graph inside (0, H_d + 2]" is rendered as four conjuncts: every
  projected point of every positive root of a length-d word lies in
  `(0, H_d + 2]`; the set of all such points over all grids `g ∣ q` is
  finite; every edge target lies in `(0, H_d + 2]`; and the set of
  states reachable by edges from any finite set of seeds is finite.
* The actual d-word of an odd rational `x` is `Run m b d x u e`: `x`
  is positive with odd numerator and denominator (`OddRat`), and d odd
  steps `x_{i+1} = (m x_i + b)/2^{u_i}` stay positive and
  odd-rational (so `u_i` is the exact 2-adic valuation of
  `m x_i + b`, the word is unique, and a step with zero exponent or a
  nonpositive value makes the word undefined); `e = x_d` is the
  endpoint. "Actually returns after d steps" is `e = x`.
* The final clause: `Odd b`, `0 < b`; seeds `n` with `Run m b d n u e`,
  `0 < z(u)`, `g ∣ n.den` (the reduced denominator), and a projected
  point `y ∈ Proj g z(u)` with `y = n` have `e = n`.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Data.Rat.Defs

namespace Collatz.L2558

/-- A positive exponent word of length `d`. -/
def IsWord (d : ℕ) (u : List ℕ) : Prop :=
  u.length = d ∧ ∀ e ∈ u, 1 ≤ e

/-- `N(u) = SUM_{j<d} m^(d-1-j) 2^(u_0+...+u_{j-1})`. -/
def numer (m d : ℕ) (u : List ℕ) : ℚ :=
  ∑ j ∈ Finset.range d, (m : ℚ) ^ (d - 1 - j) * 2 ^ (u.take j).sum

/-- `z(u) = b N(u) / (2^sum(u) - m^d)`. -/
def root (m : ℕ) (b : ℤ) (d : ℕ) (u : List ℕ) : ℚ :=
  b * numer m d u / (2 ^ u.sum - (m : ℚ) ^ d)

/-- `a = ceil(log_2 (m^d))` for `b > 0` and `floor(log_2 (m^d))` for
`b < 0`. -/
noncomputable def topExp (m : ℕ) (b : ℤ) (d : ℕ) : ℕ :=
  if 0 < b then ⌈Real.logb 2 ((m : ℝ) ^ d)⌉₊ else ⌊Real.logb 2 ((m : ℝ) ^ d)⌋₊

/-- The word `(a-d+1, 1, ..., 1)` of length `d`. -/
def maxWord (d a : ℕ) : List ℕ :=
  (a - d + 1) :: List.replicate (d - 1) 1

/-- `H_d`, the root of the maximizing word. -/
noncomputable def Hd (m : ℕ) (b : ℤ) (d : ℕ) : ℚ :=
  root m b d (maxWord d (topExp m b d))

/-- The two adjacent positive odd-numerator points of the grid of
denominator `g` around `z`. -/
def Proj (g : ℕ) (z : ℚ) : Set ℚ :=
  {y | ∃ h : ℤ, Odd h ∧ 0 < h ∧ y = h / g ∧
    ((h ≤ z * g ∧ z * g < h + 2) ∨ (h - 2 ≤ z * g ∧ z * g < h))}

/-- An odd rational: odd numerator and odd denominator. -/
def OddRat (x : ℚ) : Prop :=
  Odd x.num ∧ Odd x.den

/-- The actual `d`-word `u` of the positive odd rational `x` under
`x -> (m x + b) / 2^e`, with endpoint `e` after `d` steps. -/
def Run (m : ℕ) (b : ℤ) (d : ℕ) (x : ℚ) (u : List ℕ) (e : ℚ) : Prop :=
  0 < x ∧ OddRat x ∧ IsWord d u ∧ ∃ xs : ℕ → ℚ, xs 0 = x ∧ xs d = e ∧
    ∀ i < d, 0 < xs (i + 1) ∧ OddRat (xs (i + 1)) ∧
      xs (i + 1) = (m * xs i + b) / 2 ^ (u.getD i 0)

/-- Root refinement: `x` has an actual d-word with positive root, and
`y` projects that root on a grid of denominator dividing `q`. -/
def Edge (m : ℕ) (b : ℤ) (d q : ℕ) (x y : ℚ) : Prop :=
  ∃ u e, Run m b d x u e ∧ 0 < root m b d u ∧
    ∃ g, g ∣ q ∧ y ∈ Proj g (root m b d u)

/-- L2558. -/
def statement : Prop :=
  ∀ m : ℕ, Odd m → 3 ≤ m → ∀ b : ℤ, b ≠ 0 → ∀ d : ℕ, 1 ≤ d →
    (IsWord d (maxWord d (topExp m b d)) ∧
      0 < Hd m b d ∧
      (∀ u, IsWord d u → 0 < root m b d u → root m b d u ≤ Hd m b d) ∧
      numer m d (maxWord d (topExp m b d)) =
        (m : ℚ) ^ (d - 1) + 2 ^ (topExp m b d - d + 1) *
          ((m : ℚ) ^ (d - 1) - 2 ^ (d - 1)) / (m - 2)) ∧
    (∀ q : ℕ, Odd q →
      (∀ u g y, IsWord d u → 0 < root m b d u → g ∣ q →
        y ∈ Proj g (root m b d u) → 0 < y ∧ y ≤ Hd m b d + 2) ∧
      {y | ∃ u g, IsWord d u ∧ 0 < root m b d u ∧ g ∣ q ∧
        y ∈ Proj g (root m b d u)}.Finite ∧
      (∀ x y, Edge m b d q x y → 0 < y ∧ y ≤ Hd m b d + 2) ∧
      (∀ S : Set ℚ, S.Finite →
        {y | ∃ x ∈ S, Relation.ReflTransGen (Edge m b d q) x y}.Finite)) ∧
    (Odd b → 0 < b → ∀ n : ℚ, ∀ u e g y, Run m b d n u e → 0 < root m b d u →
      g ∣ n.den → y ∈ Proj g (root m b d u) → y = n → e = n)

end Collatz.L2558
