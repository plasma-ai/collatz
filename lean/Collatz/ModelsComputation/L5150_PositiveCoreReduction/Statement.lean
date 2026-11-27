/-
Collatz/ModelsComputation/L5150_PositiveCoreReduction/Statement.lean -- the
statement of claim L5150 (positive source reduction with bounded
occupation error).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5150_positive_core_reduction.
Statement field: For X={(j,v): j>=1, v>=1, gcd(v,6)=1} minus o=(1,1),
let pi(n)=(k+s,v) when n+1=2^k 3^s v with n positive odd and
gcd(v,6)=1. Let Q(j,v)=pi(oddpart(3^j v-1)), let L be its pushforward
on X killed at o, set a(j,v)=2^(-j)v^(-2), and write
w_N(g)=sum_{0<=t<N} L^t g. Partition X into A={j=1},
B={j>=2, 3^j v=1 mod 4}, and D={j>=2, 3^j v=3 mod 4}, and set
f=a_A+a_B/2. There exist explicitly constructed b_D in ell1 supported
on D and H in ell1(X) such that a_D<=b_D<=27a_D, a-b_D=(I-L)H, and
||H||_1<=120||f||_1. Consequently, for every integer N>=1,
||w_N(a_D)||_2<=||w_N(a)||_2<=27||w_N(a_D)||_2+240||f||_1.

Rendering notes:

* `X` is the subtype `State` of `ℕ × ℕ` (first coordinate `j`, second
  `v`); `gcd(v,6)=1` is `Nat.Coprime v 6` and the removed point
  `o = (1,1)` is the inequation `x ≠ (1, 1)`.
* `pi` is `burstAddr`: `k` and `s` are the 2- and 3-adic valuations of
  `n + 1` and `v` is `n + 1` divided by `2^k 3^s`, which is the unique
  decomposition of the prose for positive odd `n` (the definition is
  total on `ℕ`; only odd arguments occur). `oddpart` is the corpus
  `oddPart`, and `Q` is `burstSucc` on pairs; for `(j,v)` in `X` the
  subtraction `3^j v - 1` is exact.
* "its pushforward on X killed at o" is `pushL`: `(L g)(y)` is the sum
  over all `x` in `X` with `Q x = y` of `g x`, for `y` in `X`, as a
  `tsum`; mass that `Q` sends to `o` is dropped because `o` is not a
  state. `L^t` is the iterate `pushL^[t]` and `w_N` is `occupation N`.
* `a` is `source`, `a(j,v) = 1 / (2^j v^2)` in `ℝ`. The restriction
  `a_S` is `S.indicator source`, and `f` is `coreF`.
* "Partition X into A, B, D" is stated and proved as the part
  `partition`: every state lies in exactly one of `setA`, `setB`,
  `setD`.
* "explicitly constructed" is rendered as existence of `b_D` and `H`
  (the proof constructs them). "In ell1" is `Summable` (in `ℝ` this is
  absolute summability); "supported on D" is `b_D x = 0` off `setD`;
  the inequalities `a_D <= b_D <= 27 a_D` are pointwise, and
  `a - b_D = (I - L) H` is the pointwise identity
  `a x - b_D x = H x - (L H) x`.
* `||g||_1` is `l1norm g = ∑' x, |g x|` and `||g||_2` is
  `l2norm g = √(∑' x, g x ^ 2)`; every function they are applied to in
  `statement` is in `ell1` (hence in `ell2`).
* "Consequently, for every integer N>=1" is the part `occupationBound`,
  stated for every natural `N ≥ 1`; it is asserted unconditionally (it
  is a statement about `a` alone).
-/
import Collatz.Core
import Mathlib

namespace Collatz.L5150

/-- `pi(n) = (k + s, v)` where `n + 1 = 2^k 3^s v` with `gcd(v, 6) = 1`:
`k`, `s` are the 2- and 3-adic valuations of `n + 1`. -/
def burstAddr (n : ℕ) : ℕ × ℕ :=
  (padicValNat 2 (n + 1) + padicValNat 3 (n + 1),
    (n + 1) / (2 ^ padicValNat 2 (n + 1) * 3 ^ padicValNat 3 (n + 1)))

/-- `Q(j, v) = pi(oddpart(3^j v - 1))`. -/
def burstSucc (x : ℕ × ℕ) : ℕ × ℕ :=
  burstAddr (oddPart (3 ^ x.1 * x.2 - 1))

/-- The state space `X = {(j, v) : j ≥ 1, v ≥ 1, gcd(v, 6) = 1}` minus
`o = (1, 1)`. -/
abbrev State : Type :=
  {x : ℕ × ℕ // 1 ≤ x.1 ∧ 1 ≤ x.2 ∧ Nat.Coprime x.2 6 ∧ x ≠ (1, 1)}

/-- The pushforward `L` of `Q` on `X`, killed at `o`:
`(L g)(y) = ∑_{x ∈ X, Q x = y} g x`. -/
noncomputable def pushL (g : State → ℝ) (y : State) : ℝ :=
  ∑' x : State, if burstSucc x.1 = y.1 then g x else 0

/-- The source `a(j, v) = 2^(-j) v^(-2)`. -/
noncomputable def source (x : State) : ℝ :=
  1 / (2 ^ x.1.1 * (x.1.2 : ℝ) ^ 2)

/-- The occupation `w_N(g) = ∑_{0 ≤ t < N} L^t g`. -/
noncomputable def occupation (N : ℕ) (g : State → ℝ) : State → ℝ :=
  ∑ t ∈ Finset.range N, pushL^[t] g

/-- `A = {j = 1}`. -/
def setA : Set State :=
  {x | x.1.1 = 1}

/-- `B = {j ≥ 2, 3^j v ≡ 1 mod 4}`. -/
def setB : Set State :=
  {x | 2 ≤ x.1.1 ∧ 3 ^ x.1.1 * x.1.2 % 4 = 1}

/-- `D = {j ≥ 2, 3^j v ≡ 3 mod 4}`. -/
def setD : Set State :=
  {x | 2 ≤ x.1.1 ∧ 3 ^ x.1.1 * x.1.2 % 4 = 3}

/-- `f = a_A + a_B / 2`. -/
noncomputable def coreF (x : State) : ℝ :=
  setA.indicator source x + setB.indicator source x / 2

/-- `||g||_1 = ∑ |g x|`. -/
noncomputable def l1norm (g : State → ℝ) : ℝ :=
  ∑' x, |g x|

/-- `||g||_2 = (∑ g x ^ 2)^(1/2)`. -/
noncomputable def l2norm (g : State → ℝ) : ℝ :=
  √(∑' x, g x ^ 2)

/-- "Partition X into A, B and D": every state lies in exactly one of
the three sets. -/
def partition : Prop :=
  ∀ x : State, (x ∈ setA ∨ x ∈ setB ∨ x ∈ setD) ∧
    (x ∈ setA → x ∉ setB ∧ x ∉ setD) ∧ (x ∈ setB → x ∉ setD)

/-- "There exist b_D in ell1 supported on D and H in ell1(X) such that
a_D <= b_D <= 27 a_D, a - b_D = (I - L) H, and ||H||_1 <= 120 ||f||_1". -/
def reduction : Prop :=
  ∃ bD H : State → ℝ, Summable bD ∧ (∀ x, x ∉ setD → bD x = 0) ∧ Summable H ∧
    (∀ x, setD.indicator source x ≤ bD x ∧ bD x ≤ 27 * setD.indicator source x) ∧
    (∀ x, source x - bD x = H x - pushL H x) ∧
    l1norm H ≤ 120 * l1norm coreF

/-- "for every integer N >= 1,
||w_N(a_D)||_2 <= ||w_N(a)||_2 <= 27 ||w_N(a_D)||_2 + 240 ||f||_1". -/
def occupationBound : Prop :=
  ∀ N : ℕ, 1 ≤ N →
    l2norm (occupation N (setD.indicator source)) ≤ l2norm (occupation N source) ∧
      l2norm (occupation N source) ≤
        27 * l2norm (occupation N (setD.indicator source)) + 240 * l1norm coreF

/-- The full claim: the partition, the positive source reduction with
its bounded coboundary, and the two-sided occupation comparison. -/
def statement : Prop :=
  partition ∧ reduction ∧ occupationBound

end Collatz.L5150
