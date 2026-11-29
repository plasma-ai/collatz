/-
Collatz/G2Divergence/L4882_ActualReturnCenterCorrection/Statement.lean --
the statement of claim L4882 (actual return centers and their boundary
correction).

Wiki claim: wiki/theory/g2_divergence/L4882_actual_return_center_correction.
Statement field: For one ordinary half-source pair of shortcut 3x+1, let c=q(X+1)-p(Y+1)
with p=3^max(a,0), q=3^max(-a,0). Between two actual cuts with the
same lag a=A, the input/output words u,v have equal length L>=1 and
weight s. Define Cplus(w)=sum_(j:w_j=0)2^j 3^(ones after j),
E=q Cplus(u)-p Cplus(v), lambda=3^s/2^L and theta=E/(2^L-3^s).
Then c_next=lambda c+(1-lambda)theta and theta has odd denominator.
If consecutive cofinal chosen returns share one rational center theta,
every return carry equals theta, which is an integer. A nonzero
D c-N for theta=N/D in lowest terms permits at most v2(D c-N)
total clocks in such consecutive returns.
Equal input words and equal endpoint lag do not force equal centers,
even at actual complete quiet cuts with a displayed original floor.
For n=89699160430410405692244999537038304068810181899900037155124969315064776392963046055,
h=(n-1)/2, output clocks 250,262,274 have a=1 and carries
-727117344,-14379030,-284352. Both input blocks are 010000000111,
but the return centers are -2016/4015 and -4362/4015. Their joined
center differs from the first by -9609216/16770655, of ternary valuation
one. The complete D_n at input clocks 251,263,275 equals one, and
every input state through clock 275 is at least n.

Rendering notes:

* The "ordinary half-source pair" is the pair of shortcut orbits of an
  odd `n` and of `h = (n-1)/2` (`half n`), as in L4880: at clock `t` the
  states are `X_t = T^(t+1)(n)` (`inStart n t`, the input) and
  `Y_t = T^t(h)` (`outStart n t`, the output), the lag is
  `a_t = s_n(t+1) - s_h(t)` (`lag n t`, odd-step counts `weight`), and
  the carry is `c_t = q(X_t+1) - p(Y_t+1)` (`carry n t`), with
  `p = 3^(a.toNat)` and `q = 3^((-a).toNat)`. The statement quantifies
  over every odd `n` (no lower bound), which contains the ordinary
  `n >= 3` case.
* A cut is a clock; "two actual cuts with the same lag" are clocks
  `t < t'` with `lag n t = lag n t'`. The input word of the window is
  the parity sequence of the first `L = t'-t` states of the orbit
  from `X_t`, the output word that from `Y_t`; they are not passed as
  data but read off the orbit (`par x j = T^j(x) mod 2`), so
  `weight x L` is the weight and `cplus x L` is Cplus of the length-`L`
  word of `x`, exactly `sum_(j<L, w_j=0) 2^j 3^(ones after j)`.
  `windowE`, `center` are `E` and `theta` (the center is a rational; it
  is `E/(2^L-3^s)` with `s = weight (inStart n t) L`).
* Part 1 states the equal weights, the recurrence
  `c_next = lambda c + (1-lambda) theta` in `ℚ` with
  `lambda = 3^s/2^L`, and `Odd theta.den`.
* "Consecutive cofinal chosen returns share one rational center" is an
  infinite strictly increasing sequence of cuts `ts` at one lag `A`
  whose consecutive centers all equal `theta`; the conclusion is that
  every carry `c_(ts i)` equals `theta` and `theta` is an integer. The
  finite bound is for a chain of `k` consecutive returns (cuts `ts 0 <
  ... < ts k`, centers `theta`, one lag), with `theta = N/D` in lowest
  terms read as `theta.num`, `theta.den`: when `D c - N` for `c` the
  carry at the first cut is nonzero, the total elapsed clocks
  `ts k - ts 0` are at most `v2(D c - N)` (`padicValInt 2`).
* The witness part is stated for the displayed `n` (`witness`), odd,
  with `h = half n`. "Output clocks 250, 262, 274 have a = 1 and carries
  ..." is `lag = 1` and `carry = ...` there; the input blocks are the
  parity lists of the first 12 states of `inStart n t` at `t = 250,
  262`; the return centers are `center n 250 262` and `center n 262
  274`. The "joined center" is `(lambda theta_1 + theta_2)/(1 + lambda)`
  with `lambda = 3^4/2^12` the common ratio of the two returns (the
  center of the 24-window), and its difference from the first has
  `padicValRat 3 = 1`. "The complete `D_n`" at input clock `t` is the
  attained maximum `max_(s>=0) (3 d_(t+s) - 2 s)`, `d_k = v2(T^k(n)+1)`
  (L4506), asserted equal to one by `IsGreatest ... 1`. "Every input
  state through clock 275 is at least `n`" is `n <= T^k(n)` for all
  `k <= 275`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L4882

open Finset

/-- The half-source `h = (n-1)/2` of `n`. -/
def half (n : ℕ) : ℕ :=
  (n - 1) / 2

/-- The parity of the `j`-th shortcut-orbit state of `x`: the `j`-th
letter of the word of `x`. -/
def par (x j : ℕ) : ℕ :=
  collatzT^[j] x % 2

/-- The weight (number of odd states) of the length-`L` word of `x`. -/
def weight (x L : ℕ) : ℕ :=
  ∑ j ∈ range L, par x j

/-- `Cplus(w) = sum_(j : w_j = 0) 2^j 3^(ones after j)` of the
length-`L` word of `x`. -/
def cplus (x L : ℕ) : ℤ :=
  ∑ j ∈ range L, if par x j = 0 then 2 ^ j * 3 ^ (∑ i ∈ Ico (j + 1) L, par x i) else 0

/-- The input state `X_t = T^(t+1)(n)` at clock `t`. -/
def inStart (n t : ℕ) : ℕ :=
  collatzT^[t + 1] n

/-- The output state `Y_t = T^t(h)` at clock `t`. -/
def outStart (n t : ℕ) : ℕ :=
  collatzT^[t] (half n)

/-- The lag `a_t = s_n(t+1) - s_h(t)`. -/
def lag (n t : ℕ) : ℤ :=
  (weight n (t + 1) : ℤ) - weight (half n) t

/-- The carry `c_t = q(X_t+1) - p(Y_t+1)`, `p = 3^max(a,0)`,
`q = 3^max(-a,0)`. -/
def carry (n t : ℕ) : ℤ :=
  3 ^ (-lag n t).toNat * ((inStart n t : ℤ) + 1) - 3 ^ (lag n t).toNat * ((outStart n t : ℤ) + 1)

/-- `E = q Cplus(u) - p Cplus(v)` for the window of cuts `t < t'`. -/
def windowE (n t t' : ℕ) : ℤ :=
  3 ^ (-lag n t).toNat * cplus (inStart n t) (t' - t) -
    3 ^ (lag n t).toNat * cplus (outStart n t) (t' - t)

/-- The center `theta = E/(2^L - 3^s)` of the return from `t` to `t'`,
`L = t' - t`, `s` the weight of the input word. -/
def center (n t t' : ℕ) : ℚ :=
  (windowE n t t' : ℚ) / ((2 : ℚ) ^ (t' - t) - 3 ^ weight (inStart n t) (t' - t))

/-- The depth `d_k = v2(T^k(n) + 1)`. -/
def depth (n k : ℕ) : ℕ :=
  padicValNat 2 (collatzT^[k] n + 1)

/-- The score `3 d_(k+s) - 2 s`, whose maximum over `s >= 0` is `D_n(k)`. -/
def score (n k s : ℕ) : ℤ :=
  3 * (depth n (k + s) : ℤ) - 2 * s

/-- The displayed large original. -/
def witnessN : ℕ :=
  89699160430410405692244999537038304068810181899900037155124969315064776392963046055

/-- Part 1: equal weights, the affine recurrence, odd denominator. -/
def affineReturn : Prop :=
  ∀ n : ℕ, n % 2 = 1 → ∀ t t' : ℕ, t < t' → lag n t = lag n t' →
    weight (inStart n t) (t' - t) = weight (outStart n t) (t' - t) ∧
    (carry n t' : ℚ) =
      (3 : ℚ) ^ weight (inStart n t) (t' - t) / 2 ^ (t' - t) * carry n t +
        (1 - (3 : ℚ) ^ weight (inStart n t) (t' - t) / 2 ^ (t' - t)) * center n t t' ∧
    Odd (center n t t').den

/-- Part 2: cofinal consecutive returns sharing one center. -/
def commonCenter : Prop :=
  ∀ n : ℕ, n % 2 = 1 → ∀ (A : ℤ) (θ : ℚ) (ts : ℕ → ℕ), StrictMono ts →
    (∀ i, lag n (ts i) = A) → (∀ i, center n (ts i) (ts (i + 1)) = θ) →
      (∀ i, (carry n (ts i) : ℚ) = θ) ∧ ∃ z : ℤ, θ = z

/-- Part 3: a nonzero `D c - N` bounds the total clocks. -/
def clockBound : Prop :=
  ∀ n : ℕ, n % 2 = 1 → ∀ (A : ℤ) (θ : ℚ) (ts : ℕ → ℕ) (k : ℕ),
    (∀ i < k, ts i < ts (i + 1)) → (∀ i ≤ k, lag n (ts i) = A) →
    (∀ i < k, center n (ts i) (ts (i + 1)) = θ) →
    (θ.den : ℤ) * carry n (ts 0) - θ.num ≠ 0 →
      ts k - ts 0 ≤ padicValInt 2 ((θ.den : ℤ) * carry n (ts 0) - θ.num)

/-- Part 4: the ordinary witness with changing centers. -/
def witness : Prop :=
  witnessN % 2 = 1 ∧
  (lag witnessN 250 = 1 ∧ lag witnessN 262 = 1 ∧ lag witnessN 274 = 1) ∧
  (carry witnessN 250 = -727117344 ∧ carry witnessN 262 = -14379030 ∧
    carry witnessN 274 = -284352) ∧
  ((List.range 12).map (par (inStart witnessN 250)) = [0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1] ∧
    (List.range 12).map (par (inStart witnessN 262)) = [0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1]) ∧
  (center witnessN 250 262 = -2016 / 4015 ∧ center witnessN 262 274 = -4362 / 4015) ∧
  ((((81 : ℚ) / 4096 * center witnessN 250 262 + center witnessN 262 274) /
      (1 + 81 / 4096) - center witnessN 250 262 = -9609216 / 16770655) ∧
    padicValRat 3 (((81 : ℚ) / 4096 * center witnessN 250 262 + center witnessN 262 274) /
      (1 + 81 / 4096) - center witnessN 250 262) = 1) ∧
  (IsGreatest (Set.range (score witnessN 251)) 1 ∧
    IsGreatest (Set.range (score witnessN 263)) 1 ∧
    IsGreatest (Set.range (score witnessN 275)) 1) ∧
  (∀ k ≤ 275, witnessN ≤ collatzT^[k] witnessN)

/-- The full claim of L4882. -/
def statement : Prop :=
  affineReturn ∧ commonCenter ∧ clockBound ∧ witness

end Collatz.L4882
