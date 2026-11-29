/-
Collatz/ModelsComputation/L11867_SharpNativeDifferenceThreshold/Statement.lean
-- the statement of claim L11867 (sharp native difference threshold).

Wiki claim: wiki/theory/models_computation/L11867_sharp_native_difference_threshold.
Statement field: Let positive integers g_n satisfy 8g_(n+1)=9g_n+e_n, e_n in {0,1},
on a finite consecutive interval, and let K_n=(g_n+e_n)/8 and
Delta a_n=a_(n+1)-a_n. Put T_q=(16^q-(-1)^q)/17 for q>=0.
Whenever the indicated terms are available,
8^q Delta^q K_n=K_n+sum_(j=1)^q 8^(j-1) Delta^j e_n, and the
absolute value of the sum is at most T_q. Both extremes occur on binary
words. K is nondecreasing, so K_u>T_q makes every available
Delta^q K_(u+j) positive. For each q>=1 the positive native source
g_0=8T_q-e_0, with e_i=(q-i) mod2 for 0<=i<=q, realizes
K_0=T_q and Delta^q K_0=0. Thus the strict threshold cannot be lowered.

Rendering notes:

* The finite consecutive interval is the index range `a ≤ n ≤ b`:
  `g, e : ℕ → ℤ`, the native relation and `e_n ∈ {0,1}` hold for
  `a ≤ n < b`, and every `g_n` with `a ≤ n ≤ b` is positive
  (`IsNativeData g e a b`).
* `K_n` is the rational `K g e n = (g_n + e_n)/8`; `Δ^q f` at `n` is
  `fdiffN f q n`, defined by `Δ^0 f = f` and
  `Δ^(q+1) f (n) = Δ^q f (n+1) - Δ^q f (n)`; `Δ^j e_n` is `fdiffN` of
  the rational cast of `e`. `T_q` is `Tq q` in ℚ.
* "Whenever the indicated terms are available" is `a ≤ n` and
  `n + q < b`: then `K_n, …, K_(n+q)` and `e_n, …, e_(n+q)` are all
  defined by the data. The sum is `∑ j ∈ Icc 1 q`.
* "Both extremes occur on binary words" is: for each `q ≥ 0` there are
  `e` with `e_i ∈ {0,1}` for `i ≤ q` whose sum at `n = 0` is `T_q`, and
  `e` whose sum at `n = 0` is `-T_q` (the extremes of the bound).
* "K is nondecreasing" is `K_n ≤ K_(n+1)` for `a ≤ n`, `n + 1 < b`; the
  positivity consequence is `K_u > T_q → Δ^q K_(u+j) > 0` for `a ≤ u`,
  `u + j + q < b`, any `j ≥ 0`, and every `q ≥ 0`.
* The sharpness clause is for every `q ≥ 1` and every `e` with
  `e_i = (q-i) mod 2` for `i ≤ q`: there is an integer sequence `g` with
  `g_0 = 8T_q - e_0` (an equality in ℚ, so `g_0` is an integer), the
  native data property on `0 ≤ n ≤ q+1`, `K_0 = T_q` and `Δ^q K_0 = 0`.
  The remaining `g_n` are forced by the native relation.
-/
import Mathlib

namespace Collatz.L11867

/-- `T_q = (16^q - (-1)^q)/17`. -/
def Tq (q : ℕ) : ℚ := ((16 : ℚ) ^ q - (-1) ^ q) / 17

/-- Iterated forward difference: `Δ^0 f = f`,
`Δ^(q+1) f (n) = Δ^q f (n+1) - Δ^q f (n)`. -/
def fdiffN (f : ℕ → ℚ) : ℕ → ℕ → ℚ
  | 0, n => f n
  | q + 1, n => fdiffN f q (n + 1) - fdiffN f q n

/-- `K_n = (g_n + e_n)/8`. -/
def K (g e : ℕ → ℤ) (n : ℕ) : ℚ := ((g n : ℚ) + (e n : ℚ)) / 8

/-- Native data on the consecutive interval `a ≤ n ≤ b`: positive integers
`g_n` with `8 g_(n+1) = 9 g_n + e_n` and `e_n ∈ {0,1}` for `a ≤ n < b`. -/
def IsNativeData (g e : ℕ → ℤ) (a b : ℕ) : Prop :=
  (∀ n, a ≤ n → n < b → 8 * g (n + 1) = 9 * g n + e n ∧ (e n = 0 ∨ e n = 1)) ∧
    ∀ n, a ≤ n → n ≤ b → 0 < g n

/-- The remainder `∑_{j=1}^q 8^(j-1) Δ^j e_n`. -/
def remainder (e : ℕ → ℤ) (q n : ℕ) : ℚ :=
  ∑ j ∈ Finset.Icc 1 q, (8 : ℚ) ^ (j - 1) * fdiffN (fun i => (e i : ℚ)) j n

/-- The full claim: the identity and the bound `T_q`, attainment of both
extremes on binary words, monotonicity of `K` and the positivity
consequence, and the sharpness witness for every `q ≥ 1`. -/
def statement : Prop :=
  (∀ (g e : ℕ → ℤ) (a b : ℕ), IsNativeData g e a b → ∀ q n : ℕ, a ≤ n → n + q < b →
    (8 : ℚ) ^ q * fdiffN (K g e) q n = K g e n + remainder e q n ∧
      |remainder e q n| ≤ Tq q) ∧
  (∀ q : ℕ,
    (∃ e : ℕ → ℤ, (∀ i, i ≤ q → e i = 0 ∨ e i = 1) ∧ remainder e q 0 = Tq q) ∧
    (∃ e : ℕ → ℤ, (∀ i, i ≤ q → e i = 0 ∨ e i = 1) ∧ remainder e q 0 = -Tq q)) ∧
  (∀ (g e : ℕ → ℤ) (a b : ℕ), IsNativeData g e a b →
    ∀ n : ℕ, a ≤ n → n + 1 < b → K g e n ≤ K g e (n + 1)) ∧
  (∀ (g e : ℕ → ℤ) (a b : ℕ), IsNativeData g e a b →
    ∀ q u j : ℕ, a ≤ u → u + j + q < b → Tq q < K g e u →
      0 < fdiffN (K g e) q (u + j)) ∧
  (∀ q : ℕ, 1 ≤ q → ∀ e : ℕ → ℤ, (∀ i, i ≤ q → e i = ((q : ℤ) - i) % 2) →
    ∃ g : ℕ → ℤ, (g 0 : ℚ) = 8 * Tq q - (e 0 : ℚ) ∧ IsNativeData g e 0 (q + 1) ∧
      K g e 0 = Tq q ∧ fdiffN (K g e) q 0 = 0)

end Collatz.L11867
