/-
Collatz/G0Cycles/L13057_PairedSubcriticalHeight/Statement.lean -- the
statement of claim L13057 (paired subcritical height).

Wiki claim: wiki/theory/g0_cycles/L13057_paired_subcritical_height.
Statement field: Let a nonbase positive ordinary 3x+1 cycle have cyclic
odd-exponent word in (22|122|1122)*, minimum m, and maximum M. Then
M/m > 5333/2000. More generally, for every rational 1<=R<8/3 there
is a computable H(R) such that M/m<=R implies m<=H(R).
An explicit bound is H=(21N+23Gamma-24)/(24-9RGamma), where
N>=2, Gamma bounds the largest multiplicative circular gap of
the N+1 numbers (9/16)^j modulo multiplication by 3/2, and
9RGamma<24.

Rendering notes:

* An ordinary positive 3x+1 cycle is a periodic orbit of the Syracuse
  map `syracuse` (Core) through an odd `x₀`: `syracuse^[n] x₀ = x₀`
  with `0 < n`. Its states are `syracuse^[i] x₀` for `i < n`, `m` and
  `M` are the least and greatest state (`IsCycle` records that every
  state lies in `[m, M]` and that both bounds are attained). The period
  `n` is any period of the orbit, not necessarily the least one; for the
  least period this is the card's cycle, and the longer periods only
  repeat it. "Nonbase" is `NonBase`: no state is 1 (the base cycle is
  the fixed point 1).
* The odd-exponent word is `stepExp` (the 2-adic valuation of
  `3x+1`) read along the states `i < n`. "Cyclic word in (22|122|1122)*"
  is `PairedWord`: some rotation of the word (`List.rotate`) is the
  concatenation of blocks drawn from `blockWords = [[2,2],[1,2,2],
  [1,1,2,2]]`.
* The ratio `M/m` is real division of the casts.
* The three conjuncts of `statement` are: `ratioBound` (the first
  sentence); `computableHeight` (the second sentence: the computable
  `H(R)`); `subcriticalGap` and `explicitHeight` (the third: the
  explicit bound, and that its parameters exist).
* "Computable `H(R)` for every rational `1 <= R < 8/3`" is a function
  `H : ℕ → ℕ → ℕ` of numerator and denominator (`Computable₂`, Mathlib's
  computability) with `R = p/q`, `0 < q <= p`, `3p < 8q`; the
  conclusion `m <= H p q` is for every such cycle with `M/m <= p/q`.
* "Gamma bounds the largest multiplicative circular gap of the N+1
  numbers (9/16)^j (0 <= j <= N) modulo multiplication by 3/2" is
  `GapBound N Γ`: the points are the lifted set `{(9/16)^j (3/2)^k}`
  (`gapPoints`) with `j <= N` and `k` any integer; the circular gap
  after a point `t` is the ratio to the next larger lifted point, so
  the largest gap is at most `Γ` exactly when every lifted point `t` has
  a lifted point in `(t, Γ t]`. `Γ` is a real number in `explicitHeight`
  and a rational in `subcriticalGap`.
* `explicitHeight` quantifies over all `N >= 2`, all real `Γ` with
  `GapBound N Γ` and `9RΓ < 24`, and states `m <= (21N+23Γ-24)/(24-9RΓ)`
  for every such cycle with `M <= R m` (the same as `M/m <= R`, as
  `m > 0`). `subcriticalGap` states that such rational `N, Γ` exist for
  every rational `1 <= R < 8/3`, so the explicit bound is not vacuous.
-/
import Collatz.Core
import Mathlib.Data.List.Rotate
import Mathlib.Computability.Partrec
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Collatz.L13057

/-- The 2-adic step exponent `v2(3x+1)` of the state `x`. -/
def stepExp (x : ℕ) : ℕ :=
  padicValNat 2 (3 * x + 1)

/-- `IsCycle x₀ n m M`: `x₀` is odd, the Syracuse orbit of `x₀` returns
to `x₀` after `n > 0` steps, and `m`, `M` are the least and greatest
state among the states `syracuse^[i] x₀` (`i < n`). -/
def IsCycle (x₀ n m M : ℕ) : Prop :=
  0 < n ∧ Odd x₀ ∧ syracuse^[n] x₀ = x₀ ∧
    (∀ i < n, m ≤ syracuse^[i] x₀ ∧ syracuse^[i] x₀ ≤ M) ∧
    (∃ i < n, syracuse^[i] x₀ = m) ∧ (∃ i < n, syracuse^[i] x₀ = M)

/-- The cycle is nonbase: it does not contain the base state 1. -/
def NonBase (x₀ n : ℕ) : Prop :=
  ∀ i < n, syracuse^[i] x₀ ≠ 1

/-- The three blocks `22`, `122`, `1122` of the grammar `(22|122|1122)*`. -/
def blockWords : List (List ℕ) :=
  [[2, 2], [1, 2, 2], [1, 1, 2, 2]]

/-- The cyclic odd-exponent word of the cycle lies in `(22|122|1122)*`:
some rotation of the word of step exponents along the states
`i < n` is a concatenation of blocks of `blockWords`. -/
def PairedWord (x₀ n : ℕ) : Prop :=
  ∃ s : ℕ, ∃ bs : List (List ℕ), (∀ b ∈ bs, b ∈ blockWords) ∧
    ((List.range n).map fun i => stepExp (syracuse^[i] x₀)).rotate s = bs.flatten

/-- The lifted points of the numbers `(9/16)^j`, `0 <= j <= N`, modulo
multiplication by `3/2`: all `(9/16)^j (3/2)^k` with `j <= N`, `k ∈ ℤ`. -/
def gapPoints (N : ℕ) : Set ℝ :=
  {p | ∃ j : ℕ, j ≤ N ∧ ∃ k : ℤ, p = (9 / 16 : ℝ) ^ j * (3 / 2 : ℝ) ^ k}

/-- `Γ` bounds the largest multiplicative circular gap of the `N+1`
numbers `(9/16)^j` modulo multiplication by `3/2`: every lifted point
`t` has a lifted point `p` with `t < p <= Γ t`. -/
def GapBound (N : ℕ) (Γ : ℝ) : Prop :=
  ∀ t ∈ gapPoints N, ∃ p ∈ gapPoints N, t < p ∧ p ≤ Γ * t

/-- "`M/m > 5333/2000`" for a nonbase positive ordinary 3x+1 cycle with
cyclic odd-exponent word in `(22|122|1122)*`. -/
def ratioBound : Prop :=
  ∀ x₀ n m M : ℕ, IsCycle x₀ n m M → NonBase x₀ n → PairedWord x₀ n →
    (5333 / 2000 : ℝ) < (M : ℝ) / m

/-- "for every rational `1 <= R < 8/3` there is a computable `H(R)` such
that `M/m <= R` implies `m <= H(R)`", with `R = p/q`. -/
def computableHeight : Prop :=
  ∃ H : ℕ → ℕ → ℕ, Computable₂ H ∧
    ∀ p q : ℕ, 0 < q → q ≤ p → 3 * p < 8 * q →
      ∀ x₀ n m M : ℕ, IsCycle x₀ n m M → NonBase x₀ n → PairedWord x₀ n →
        (M : ℝ) / m ≤ (p : ℝ) / q → (m : ℝ) ≤ H p q

/-- The parameters `N >= 2` and `Γ` of the explicit bound exist for every
rational `1 <= R < 8/3` (`Γ` rational). -/
def subcriticalGap : Prop :=
  ∀ R : ℚ, 1 ≤ R → R < 8 / 3 →
    ∃ N : ℕ, 2 ≤ N ∧ ∃ Γ : ℚ, GapBound N (Γ : ℝ) ∧ 9 * R * Γ < 24

/-- "An explicit bound is `H = (21N+23Γ-24)/(24-9RΓ)`, where `N >= 2`,
`Γ` bounds the largest multiplicative circular gap of the `N+1` numbers
`(9/16)^j` modulo multiplication by `3/2`, and `9RΓ < 24`." -/
def explicitHeight : Prop :=
  ∀ R : ℚ, 1 ≤ R → R < 8 / 3 → ∀ N : ℕ, 2 ≤ N → ∀ Γ : ℝ, GapBound N Γ →
    9 * (R : ℝ) * Γ < 24 →
      ∀ x₀ n m M : ℕ, IsCycle x₀ n m M → NonBase x₀ n → PairedWord x₀ n →
        (M : ℝ) / m ≤ (R : ℝ) →
          (m : ℝ) ≤ (21 * (N : ℝ) + 23 * Γ - 24) / (24 - 9 * (R : ℝ) * Γ)

/-- The full claim: the ratio bound, the computable height, the
existence of the explicit parameters, and the explicit height bound. -/
def statement : Prop :=
  ratioBound ∧ computableHeight ∧ subcriticalGap ∧ explicitHeight

end Collatz.L13057
