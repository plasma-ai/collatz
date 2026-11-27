/-
Collatz/G2Divergence/L811_CofinalComplexitySurplus/Statement.lean -- the
statement of claim L811 (cofinal jump levels with difference-complexity
surplus).

Wiki claim: wiki/theory/g2_divergence/L811_cofinal_complexity_surplus.
Statement field: Fix p in{5,23} and a sign sequence a_0,a_1,... that is not
eventually periodic. Put g_j=a_j-a_(j-1) for j>=2, and let
L_p(m) be its recurrence complexity on g_2,...,g_(m+1), with
normalized constant coefficient and recurrence required from
zero-based index equal to the order. Call r eligible if for
some n>=1, L_p(n)>L_p(n-1) and r=ceil(n/2).
There are unbounded eligible r with L_p(3r-1)>=6r/5-1.
At each eligible r the matrix M_r[i,k]=a_(2r+1+i-k),
0<=i<r,0<=k<=2r, has F_p rank r and has rank r+1 after
appending its all-ones row. Define beta=log_2(243/128) and
E_r as the maximum of 7t-beta(i+k) over i,k,t>=1 and
sigma in{-1,1}, i+k+t-1<=3r, with
a_(i+j)=sigma a_(i+k+j) for0<=j<t.
If E_r<r/10 eventually, then unbounded such eligible r have
S0={Q in Q[X]:deg Q<=2r, M_r Q=0,Q(1)=0} not equal to
G Q[X]_(degree<=r-1) for any nonzero G in Q[X].
More precisely, at any eligible low-score r>=3 with such a
principal representation one has L_p(3r-1)=r; the next
difference-complexity jump occurs at length n>=3r and yields
an eligible t=ceil(n/2)>=ceil(3r/2) with L_p(3t-1)>t.
If that successor is also low-score, its whole S0 is nonprincipal.
No integral-height estimate is asserted.

Rendering notes:

* The sign sequence is `a : ℕ → ℤ` with every `a j` equal to `1` or `-1`;
  "not eventually periodic" is the negation of `EventuallyPeriodic a`
  (some period `P ≥ 1` holds from some index on).
* `L_p(m)` is `Lg p a m`, the `sInf` of the orders of normalized
  recurrences (`e 0 = 1`, coefficients `e 1 ... e h`) on the `m` terms
  `g_2, ..., g_{m+1}`; the equation at zero-based term `k ≥ h` is
  `∑_{i ≤ h} e_i g_{k-i+2} = 0` over `ZMod p`. This is the recurrence
  convention of the sibling claim L805.
* A jump at length `n` is `IsJump p a n` (`n ≥ 1` and
  `L_p(n) > L_p(n-1)`); "r eligible" is `IsEligible p a r`, with
  `ceil(n/2)` the natural ceiling `⌈(n : ℚ) / 2⌉₊`. Every `ceil` of the
  statement is rendered this way.
* "Unbounded" is `∀ R, ∃ r, R ≤ r ∧ …`. The bound `L_p(3r-1) ≥ 6r/5 - 1`
  is read in ℝ; `3r - 1` is natural subtraction, and eligible levels have
  `r ≥ 1`.
* `M_r` is `Mr a r` over ℤ; its `F_p` rank is the `Matrix.rank` over
  `ZMod p` of its reduction, and the appended all-ones row gives
  `MrOnes p a r` (the shape of L805).
* `beta` is `Real.logb 2 (243 / 128)`; `E_r` is `score a r`, the `sSup`
  of the set `scoreSet a r` of the values `7t - beta(i+k)` over the
  admissible `(i, k, t, sigma)`. That set is finite, and nonempty for
  `r ≥ 1` (`i = k = t = 1` with `sigma = a_1 a_2`), so its `sSup` is the
  maximum of the prose. "Low-score" at `r` is `score a r < r / 10` in ℝ,
  and "E_r < r/10 eventually" is `∃ R₀, ∀ r ≥ R₀, score a r < r / 10`.
* `S0` is `S0 a r : Set ℚ[X]`: `degree Q ≤ 2r`, the rational `M_r`
  applied to the coefficient vector `(Q_0, ..., Q_{2r})` vanishes, and
  `Q.eval 1 = 0`. `Q[X]_(degree<=r-1)` is `{H | H.degree < r}`, the same
  space as `degree ≤ r - 1` for `r ≥ 1`. "Principal" at `r` is
  `IsPrincipal a r`: `S0 a r = G · Q[X]_(degree<r)` for some nonzero `G`.
* "Unbounded such eligible r" are eligible levels that also satisfy the
  surplus bound `L_p(3r-1) ≥ 6r/5 - 1`; the part `nonprincipalCofinal`
  asserts both properties together with nonprincipality.
* "The next difference-complexity jump occurs at length n ≥ 3r" is a jump
  `n ≥ 3r` such that every jump below `n` has length at most `2r` (so
  `n` is the first jump after those that make `r` eligible, since such a
  jump `n₀` has `⌈n₀/2⌉ = r`, hence `n₀ ≤ 2r`). The part
  `principalTransition` is stated pointwise, without the eventual
  low-score hypothesis, which its prose does not use.
* "No integral-height estimate is asserted" adds nothing to `statement`.
-/
import Mathlib
import Collatz.Core

open Polynomial

namespace Collatz.L811

/-- `g_j = a_j - a_{j-1}`. -/
def g (a : ℕ → ℤ) (j : ℕ) : ℤ := a j - a (j - 1)

/-- A normalized order-`h` linear recurrence over `F_p` on `g_2, …, g_{m+1}`
(the `m` terms with zero-based indices `0, …, m-1`), required from zero-based
term `h`. -/
def HasRec (p : ℕ) (a : ℕ → ℤ) (m h : ℕ) : Prop :=
  ∃ e : ℕ → ZMod p, e 0 = 1 ∧ ∀ k, h ≤ k → k < m →
    ∑ i ∈ Finset.range (h + 1), e i * ((g a (k - i + 2) : ℤ) : ZMod p) = 0

/-- `L_p(m)`: the least order of a normalized linear recurrence over `F_p` on
`g_2, …, g_{m+1}`. -/
noncomputable def Lg (p : ℕ) (a : ℕ → ℤ) (m : ℕ) : ℕ :=
  sInf {h | HasRec p a m h}

/-- The sequence `a` is eventually periodic: some period `P ≥ 1` holds from
some index on. -/
def EventuallyPeriodic (a : ℕ → ℤ) : Prop :=
  ∃ N P : ℕ, 1 ≤ P ∧ ∀ n, N ≤ n → a (n + P) = a n

/-- The difference complexity jumps at length `n ≥ 1`:
`L_p(n) > L_p(n-1)`. -/
def IsJump (p : ℕ) (a : ℕ → ℤ) (n : ℕ) : Prop :=
  1 ≤ n ∧ Lg p a (n - 1) < Lg p a n

/-- `r` is eligible: `r = ceil(n/2)` for some jump length `n`. -/
def IsEligible (p : ℕ) (a : ℕ → ℤ) (r : ℕ) : Prop :=
  ∃ n, IsJump p a n ∧ r = ⌈(n : ℚ) / 2⌉₊

/-- `M_r[i,k] = a_{2r+1+i-k}`, `0 ≤ i < r`, `0 ≤ k ≤ 2r`. -/
def Mr (a : ℕ → ℤ) (r : ℕ) : Matrix (Fin r) (Fin (2 * r + 1)) ℤ :=
  Matrix.of fun i k => a (2 * r + 1 + i - k)

/-- `M_r` modulo `p` with an appended all-ones row. -/
def MrOnes (p : ℕ) (a : ℕ → ℤ) (r : ℕ) : Matrix (Fin r ⊕ Unit) (Fin (2 * r + 1)) (ZMod p) :=
  Matrix.fromRows ((Mr a r).map (Int.cast : ℤ → ZMod p)) (Matrix.of fun _ _ => 1)

/-- `beta = log_2(243/128)`. -/
noncomputable def beta : ℝ := Real.logb 2 (243 / 128)

/-- The values `7t - beta(i+k)` over `i, k, t ≥ 1` and `sigma ∈ {-1, 1}` with
`i + k + t - 1 ≤ 3r` and `a_{i+j} = sigma a_{i+k+j}` for `0 ≤ j < t`. -/
def scoreSet (a : ℕ → ℤ) (r : ℕ) : Set ℝ :=
  {x | ∃ i k t : ℕ, 1 ≤ i ∧ 1 ≤ k ∧ 1 ≤ t ∧ i + k + t - 1 ≤ 3 * r ∧
    ∃ σ : ℤ, (σ = 1 ∨ σ = -1) ∧ (∀ j, j < t → a (i + j) = σ * a (i + k + j)) ∧
      x = 7 * (t : ℝ) - beta * ((i : ℝ) + k)}

/-- `E_r`: the maximum of `scoreSet a r`. -/
noncomputable def score (a : ℕ → ℤ) (r : ℕ) : ℝ :=
  sSup (scoreSet a r)

/-- `S0 = {Q ∈ ℚ[X] : deg Q ≤ 2r, M_r Q = 0, Q(1) = 0}`. -/
def S0 (a : ℕ → ℤ) (r : ℕ) : Set ℚ[X] :=
  {Q | Q.degree ≤ (2 * r : ℕ) ∧
    ((Mr a r).map (Int.cast : ℤ → ℚ)).mulVec (fun k : Fin (2 * r + 1) => Q.coeff k) = 0 ∧
    Q.eval 1 = 0}

/-- `S0 = G · Q[X]_(degree<r)` for some nonzero `G ∈ ℚ[X]`. -/
def IsPrincipal (a : ℕ → ℤ) (r : ℕ) : Prop :=
  ∃ G : ℚ[X], G ≠ 0 ∧ S0 a r = {Q | ∃ H : ℚ[X], H.degree < r ∧ Q = G * H}

/-- "There are unbounded eligible r with L_p(3r-1) ≥ 6r/5 - 1". -/
def surplusCofinal (p : ℕ) (a : ℕ → ℤ) : Prop :=
  ∀ R : ℕ, ∃ r, R ≤ r ∧ IsEligible p a r ∧
    (6 * (r : ℝ) / 5 - 1) ≤ (Lg p a (3 * r - 1) : ℝ)

/-- "At each eligible r the matrix M_r has F_p rank r and has rank r+1 after
appending its all-ones row". -/
def ranksFull (p : ℕ) (a : ℕ → ℤ) : Prop :=
  ∀ r, IsEligible p a r →
    ((Mr a r).map (Int.cast : ℤ → ZMod p)).rank = r ∧ (MrOnes p a r).rank = r + 1

/-- "If E_r < r/10 eventually, then unbounded such eligible r have S0 not equal
to G Q[X]_(degree<=r-1) for any nonzero G in Q[X]". -/
def nonprincipalCofinal (p : ℕ) (a : ℕ → ℤ) : Prop :=
  (∃ R₀ : ℕ, ∀ r, R₀ ≤ r → score a r < (r : ℝ) / 10) →
    ∀ R : ℕ, ∃ r, R ≤ r ∧ IsEligible p a r ∧
      (6 * (r : ℝ) / 5 - 1) ≤ (Lg p a (3 * r - 1) : ℝ) ∧ ¬ IsPrincipal a r

/-- "At any eligible low-score r ≥ 3 with such a principal representation one
has L_p(3r-1) = r; the next difference-complexity jump occurs at length
n ≥ 3r and yields an eligible t = ceil(n/2) ≥ ceil(3r/2) with
L_p(3t-1) > t. If that successor is also low-score, its whole S0 is
nonprincipal". -/
def principalTransition (p : ℕ) (a : ℕ → ℤ) : Prop :=
  ∀ r, 3 ≤ r → IsEligible p a r → score a r < (r : ℝ) / 10 → IsPrincipal a r →
    Lg p a (3 * r - 1) = r ∧
    ∃ n, 3 * r ≤ n ∧ IsJump p a n ∧ (∀ m, m < n → IsJump p a m → m ≤ 2 * r) ∧
      IsEligible p a ⌈(n : ℚ) / 2⌉₊ ∧
      ⌈(3 * r : ℚ) / 2⌉₊ ≤ ⌈(n : ℚ) / 2⌉₊ ∧
      ⌈(n : ℚ) / 2⌉₊ < Lg p a (3 * ⌈(n : ℚ) / 2⌉₊ - 1) ∧
      (score a ⌈(n : ℚ) / 2⌉₊ < (⌈(n : ℚ) / 2⌉₊ : ℝ) / 10 →
        ¬ IsPrincipal a ⌈(n : ℚ) / 2⌉₊)

/-- The full claim: for `p ∈ {5, 23}` and every sign sequence that is not
eventually periodic, the cofinal surplus levels, the two ranks at every
eligible level, the cofinal nonprincipal levels under eventual low score,
and the principal transition. -/
def statement : Prop :=
  ∀ (p : ℕ) (a : ℕ → ℤ), (p = 5 ∨ p = 23) → (∀ j, a j = 1 ∨ a j = -1) →
    ¬ EventuallyPeriodic a →
    surplusCofinal p a ∧ ranksFull p a ∧ nonprincipalCofinal p a ∧
      principalTransition p a

end Collatz.L811
