/-
Collatz/G2Divergence/L4523_DepthWeightedSourceMinimum/Statement.lean -- the
statement of claim L4523 (depth-weighted minimum for ordinary H2 sources).

Wiki claim: wiki/theory/g2_divergence/L4523_depth_weighted_source_minimum.
Statement field: For the positive shortcut Collatz map put d(n)=v2(n+1),
u(n)=(n+1)/2^d(n), J_p(n)=2^d(n) u(n)^p, and
D(n)=max_{h>=0}(3d(T^h(n))-2h). For every integer p>=9,
J_p is a positive integer height with finite sublevel sets. If the
set S of divergent positive integer H2 sources is nonempty, any
minimizer of J_p on S is 3 modulo 4, is not 2 modulo 3, and is pd, meaning
D(n)=3d(n). Here H2 means cofinal pd times of bounded depth.
More generally fix any positive integer n. Suppose there are
positive integers m_j with J_p(m_j)<J_p(n), integers 0<=r_j<=s_j,
and a fixed finite W, such that T^r_j(m_j) tends to infinity
and D(T^s_j(m_j))<=W for every j. Then one of the m_j is a
divergent H2 source with smaller J_p than n. Consequently these
supplied data are impossible when n minimizes J_p on S.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; integers are naturals
  (positivity is stated where the card says "positive").
* `d n = v2(n+1)` is `dd n = padicValNat 2 (n + 1)`, `u n` is
  `uu n = (n + 1) / 2 ^ dd n` (exact division), and `J_p(n)` is
  `J p n = 2 ^ dd n * uu n ^ p`, a natural number, so "integer height"
  is its type.
* `D n` is `DD n`, the envelope at time `0` of claim L4506
  (`Collatz.L4506.envelope n 0`, the `sSup` in ℤ of
  `3 d(T^h n) - 2 h` over `h ≥ 0`); L4506 proves that this maximum is
  attained. It is read in ℤ, and "a fixed finite W" is an integer `W`
  (`D` is integer valued, so a real bound is equivalent).
* "pd" for a source `n` is the card's own gloss `D(n) = 3 d(n)`
  (`DD n = 3 * dd n`); "H2" is `Collatz.L4506.IsH2` (one bound `B` and
  cofinal pd times `k` with depth `≤ B`), the card's "cofinal pd times
  of bounded depth".
* "divergent" is `Tendsto (fun k => collatzT^[k] n) atTop atTop`; a
  "divergent positive integer H2 source" is `IsSource n`: `0 < n`,
  divergent, and H2.
* "Minimizer of J_p on S" is `IsMinimizer p n`: `n ∈ S` and
  `J p n ≤ J p m` for every `m ∈ S`. The hypothesis "S nonempty" is
  implicit in the universal quantification over minimizers.
* "J_p is a positive integer height with finite sublevel sets" is
  `0 < J p n` for positive `n` and finiteness of
  `{n | 0 < n ∧ J p n ≤ c}` for every natural `c` (every sublevel
  set of an integer-valued function is of this form).
* The supplied data are `ConsumerData p n m r s W`: sequences
  `m r s : ℕ → ℕ` indexed by `j`, with `0 < m j`,
  `J p (m j) < J p n`, `r j ≤ s j`, `T^{r_j}(m_j) → ∞` as `j → ∞`
  (`Tendsto ... atTop atTop`), and `D(T^{s_j}(m_j)) ≤ W` for every `j`.
* The conclusion "one of the m_j is a divergent H2 source with smaller
  J_p than n" is `∃ j, IsSource (m j) ∧ J p (m j) < J p n`; the
  "consequently" part is that no such data exist for a minimizer `n`.
* The integer `p ≥ 9` is a natural number with `9 ≤ p`, quantified
  over every part of the statement.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Statement

namespace Collatz.L4523

open Filter

/-- `d(n) = v2(n + 1)`. -/
def dd (n : ℕ) : ℕ :=
  padicValNat 2 (n + 1)

/-- `u(n) = (n + 1) / 2^{d(n)}`, the odd part of `n + 1`. -/
def uu (n : ℕ) : ℕ :=
  (n + 1) / 2 ^ dd n

/-- The depth-weighted height `J_p(n) = 2^{d(n)} u(n)^p`. -/
def J (p n : ℕ) : ℕ :=
  2 ^ dd n * uu n ^ p

/-- `D(n) = max_{h ≥ 0} (3 d(T^h n) - 2 h)`, the L4506 envelope at time
`0`. -/
noncomputable def DD (n : ℕ) : ℤ :=
  Collatz.L4506.envelope n 0

/-- `n` is divergent: its shortcut orbit tends to infinity. -/
def IsDivergent (n : ℕ) : Prop :=
  Tendsto (fun k => collatzT^[k] n) atTop atTop

/-- A divergent positive integer H2 source. -/
def IsSource (n : ℕ) : Prop :=
  0 < n ∧ IsDivergent n ∧ Collatz.L4506.IsH2 n

/-- `n` minimizes `J_p` on the set of sources. -/
def IsMinimizer (p n : ℕ) : Prop :=
  IsSource n ∧ ∀ m : ℕ, IsSource m → J p n ≤ J p m

/-- "`J_p` is a positive integer height with finite sublevel sets". -/
def heightPart : Prop :=
  ∀ p : ℕ, 9 ≤ p →
    (∀ n : ℕ, 0 < n → 0 < J p n) ∧ ∀ c : ℕ, {n : ℕ | 0 < n ∧ J p n ≤ c}.Finite

/-- "Any minimizer of `J_p` on `S` is 3 modulo 4, is not 2 modulo 3, and
is pd, meaning `D(n) = 3 d(n)`". -/
def minimizerPart : Prop :=
  ∀ p : ℕ, 9 ≤ p → ∀ n : ℕ, IsMinimizer p n →
    n % 4 = 3 ∧ n % 3 ≠ 2 ∧ DD n = 3 * (dd n : ℤ)

/-- The supplied data of the finite-source extraction. -/
def ConsumerData (p n : ℕ) (m r s : ℕ → ℕ) (W : ℤ) : Prop :=
  (∀ j, 0 < m j) ∧ (∀ j, J p (m j) < J p n) ∧ (∀ j, r j ≤ s j) ∧
    Tendsto (fun j => collatzT^[r j] (m j)) atTop atTop ∧
    ∀ j, DD (collatzT^[s j] (m j)) ≤ W

/-- "Then one of the `m_j` is a divergent H2 source with smaller `J_p`
than `n`". -/
def consumerPart : Prop :=
  ∀ p : ℕ, 9 ≤ p → ∀ n : ℕ, 0 < n → ∀ (m r s : ℕ → ℕ) (W : ℤ),
    ConsumerData p n m r s W → ∃ j, IsSource (m j) ∧ J p (m j) < J p n

/-- "These supplied data are impossible when `n` minimizes `J_p` on
`S`". -/
def impossiblePart : Prop :=
  ∀ p : ℕ, 9 ≤ p → ∀ n : ℕ, IsMinimizer p n →
    ∀ (m r s : ℕ → ℕ) (W : ℤ), ¬ ConsumerData p n m r s W

/-- The full claim: height, minimizer, extraction, and impossibility. -/
def statement : Prop :=
  heightPart ∧ minimizerPart ∧ consumerPart ∧ impossiblePart

end Collatz.L4523
