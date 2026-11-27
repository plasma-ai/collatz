/-
Collatz/G0Cycles/L2759_UnboundedSameStateReturns/Statement.lean -- the
statement of claim L2759 (unbounded same-state returns and the shifted
valuation repair).

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns.
Statement field: In the ordinary integer cell (delta,d)=(2,1), let
S(4,32)=(u,256u-32). For every t>=11, every positive odd integer z with
3^t z=-1 modulo eight, and u=2^(t+5)z, the pair has its first subsequent
strict crossing after t exact allowed rows on each path, with roles
swapped, again at S(4,32) with parameter R_t(u)=3^t u/2^(t+8)+1/8. Every
finite number of consecutive t=14 returns is realized by some positive
ordinary input; both coordinates grow at each such return. No one positive
ordinary input can repeat R_14 forever, since v2(588665u+524288) decreases
by 22 per return. The maps R_t have different rational fixed points, so
this common affine-center valuation does not extend to arbitrary
switching.

Rendering notes:

* The cell (delta,d)=(2,1) has B=4, M=3, r=d/M=1/3. A state is a positive
  integer `U` (the shifted value of the odd numerator `n = 6U - 1`); an
  exact allowed row `U -> V` is `Row U V`, the card's partial-map row
  `2^(1+2k) V = 3U + (4^k-1)/3` with `k >= 0` (odd exponent `1+2k`),
  cleared of its denominator as `3 * 2^(1+2k) * V = 9U + (4^k - 1)` over
  ℕ, with `V` a positive integer. The next row of a state is unique
  when it exists, so the paths below are determined by their start.
* A strict crossing `(lo, hi)` at level `l >= 1` with offset `a` is
  `hi = 4^l lo - a` with `(4^l-1)/9 < a < (4^l-1)/6` (the interval
  `(r/3)(B^l-1) < a < (r/2)(B^l-1)` at r = 1/3), cleared of
  denominators in `StrictCrossing`; the offset `a` is a natural number
  since the interval is positive. `HasCrossing x y` is a strict crossing
  of the unordered pair in either order. `S(4,32)=(u,256u-32)` is the
  pair `(lo, hi) = (u, 256u-32)`: the strict crossing at level 4,
  offset 32 (32 lies in (28.33.., 42.5)).
* `FirstReturn t u v` is "the pair `(u, 256u-32)` has its first
  subsequent strict crossing after `t` exact allowed rows on each path,
  with roles swapped, again at S(4,32), with new parameter `v`": the
  two paths `x` (from `u`) and `y` (from `256u-32`) take `t` allowed
  rows each, no pair `(x j, y j)` with `1 <= j < t` is a strict
  crossing at any level or offset, and at `j = t` the lower value is
  `y t = v` and the higher is `x t`, a strict crossing at level 4,
  offset 32 (`x t = 256 v - 32`).
* `Cyl t u` is the card's hypothesis: `u = 2^(t+5) z` with `z` a
  positive odd integer (`Odd z` over ℕ) and `3^t z = -1 mod 8`
  (`3^t z % 8 = 7`). `R t` is the affine map `R_t` over ℚ; `Return t u v`
  asserts the hypothesis, the first return with parameter `v`, and
  `v = R_t(u)`, so the first conjunct of `statement` also records that
  `R_t(u)` is a positive integer.
* "Every finite number of consecutive t=14 returns is realized by some
  positive ordinary input; both coordinates grow" is the second
  conjunct: for every `N` a positive `u` with a chain `w` of `N`
  consecutive `Return 14` steps from `u`, at each of which both
  coordinates of the pair `(w, 256 w - 32)` strictly increase (the
  second coordinate is read over ℤ).
* The valuation repair is the third conjunct: for `Z(u) = 588665u +
  524288`, each `Return 14 u v` has `Z(v) = (3^14/2^22) Z(u)` over ℚ and
  `v2(Z v) + 22 = v2(Z u)` (`padicValNat`; both values are positive).
  The fourth conjunct is "no positive ordinary input repeats R_14
  forever": no sequence `w` of naturals with `0 < w 0` and a `Return 14`
  from every `w i` to `w (i+1)`.
* The last conjunct is the distinct fixed points: for each `t >= 11` the
  map `R_t` has a unique rational fixed point, and two maps `R_t`, `R_s`
  with `t, s >= 11` sharing a fixed point have `t = s`. The closing
  clause "so this common affine-center valuation does not extend to
  arbitrary switching" is the card's interpretation of that fact and is
  not a separate formal assertion.
-/
import Mathlib

namespace Collatz.L2759

/-- An exact allowed row `U -> V` of the integer cell `(2, 1)`:
`2^(1+2k) V = 3U + (4^k-1)/3` with `V` a positive integer, written
without the denominator. -/
def Row (U V : ℕ) : Prop :=
  0 < V ∧ ∃ k : ℕ, 3 * 2 ^ (1 + 2 * k) * V = 9 * U + (4 ^ k - 1)

/-- The strict crossing `hi = 4^l lo - a` at level `l >= 1` with
`(4^l-1)/9 < a < (4^l-1)/6`. -/
def StrictCrossing (lo hi l a : ℕ) : Prop :=
  1 ≤ l ∧ hi + a = 4 ^ l * lo ∧ 4 ^ l < 9 * a + 1 ∧ 6 * a + 1 < 4 ^ l

/-- The pair `x, y` is a strict crossing at some level and offset, in
either order. -/
def HasCrossing (x y : ℕ) : Prop :=
  ∃ l a : ℕ, StrictCrossing x y l a ∨ StrictCrossing y x l a

/-- The pair `(u, 256u-32)` has its first subsequent strict crossing
after `t` exact allowed rows on each path, with roles swapped, again at
`S(4,32)`, with new parameter `v`. -/
def FirstReturn (t u v : ℕ) : Prop :=
  ∃ x y : ℕ → ℕ, x 0 = u ∧ y 0 + 32 = 256 * u ∧
    (∀ i < t, Row (x i) (x (i + 1)) ∧ Row (y i) (y (i + 1))) ∧
    (∀ j, 1 ≤ j → j < t → ¬ HasCrossing (x j) (y j)) ∧
    y t = v ∧ StrictCrossing (y t) (x t) 4 32

/-- The hypothesis of the return: `u = 2^(t+5) z`, `z` positive odd,
`3^t z = -1` modulo eight. -/
def Cyl (t u : ℕ) : Prop :=
  ∃ z : ℕ, Odd z ∧ 3 ^ t * z % 8 = 7 ∧ u = 2 ^ (t + 5) * z

/-- The return map `R_t(u) = 3^t u / 2^(t+8) + 1/8`. -/
def R (t : ℕ) (u : ℚ) : ℚ := 3 ^ t * u / 2 ^ (t + 8) + 1 / 8

/-- A `t`-return from `u` with parameter `v = R_t(u)`. -/
def Return (t u v : ℕ) : Prop :=
  Cyl t u ∧ FirstReturn t u v ∧ (v : ℚ) = R t (u : ℚ)

/-- The affine center `588665 u + 524288` of the map `R_14`. -/
def Z (u : ℕ) : ℕ := 588665 * u + 524288

/-- The statement of claim L2759. -/
def statement : Prop :=
  (∀ t : ℕ, 11 ≤ t → ∀ u : ℕ, Cyl t u → ∃ v : ℕ, Return t u v) ∧
  (∀ N : ℕ, ∃ u : ℕ, 0 < u ∧ ∃ w : ℕ → ℕ, w 0 = u ∧
    ∀ i < N, Return 14 (w i) (w (i + 1)) ∧ w i < w (i + 1) ∧
      256 * (w i : ℤ) - 32 < 256 * (w (i + 1) : ℤ) - 32) ∧
  (∀ u v : ℕ, Return 14 u v →
    (Z v : ℚ) = 3 ^ 14 / 2 ^ 22 * (Z u : ℚ) ∧
      padicValNat 2 (Z v) + 22 = padicValNat 2 (Z u)) ∧
  (¬ ∃ w : ℕ → ℕ, 0 < w 0 ∧ ∀ i : ℕ, Return 14 (w i) (w (i + 1))) ∧
  (∀ t : ℕ, 11 ≤ t → ∃! p : ℚ, R t p = p) ∧
  (∀ t s : ℕ, 11 ≤ t → 11 ≤ s → ∀ p : ℚ, R t p = p → R s p = p → t = s)

end Collatz.L2759
