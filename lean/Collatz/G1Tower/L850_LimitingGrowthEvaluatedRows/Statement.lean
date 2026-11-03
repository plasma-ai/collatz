/-
Collatz/G1Tower/L850_LimitingGrowthEvaluatedRows/Statement.lean -- the
statement of claim L850 (limiting-growth evaluated rows).

Wiki claim: wiki/theory/g1_tower/L850_limiting_growth_evaluated_rows.
Statement field: Let epsilon be an infinite binary word. Put X_0=1 and
X_(n+1)=(3X_n+1)/2 if epsilon_n=1, and X_(n+1)=X_n/2 otherwise.
Suppose X_n tends to infinity and d=lim_(n to infinity)
log_2(X_n)/n exists. Write O_b=sum_(i<b)epsilon_i and
F_N(z)=sum_(i<N)epsilon_i z^i/3^(O_(i+1)). For every eta>0
and every sufficiently large integer N there are an integer
1<=u<N with u<=(1/2+eta)N and nonzero W in Z^u such that
Q(z)=sum_(b=1)^u 3^(O_b)W_b z^(u-b) and
P(z)=trunc_(degree<u)[Q(z)F_N(z)] are integral polynomials,
Q is nonzero, QF_N-P is divisible by z^N in Q[z], and
(P(2),Q(2)) is not (0,0). The same row satisfies
max(||P||_infinity,||Q||_infinity)<=2^(5N/6) and
2^u sum_(b=1)^u |W_b|X_b<=2^(11N/12).
More precisely, rows can be chosen with price at most
2^[gamma(d)N+o(N)], where gamma(d)=(1/2)log_2(2^(1+d)+1/2).
In particular, if d=0 their price is at most 2^(2N/3)
for all sufficiently large N. No nonvanishing of
cP(2)+aQ(2) for a fixed rational literal seed a/c is asserted.

Rendering notes:

* The word is `ε : ℕ → Bool` (`true` is the letter 1); `X_n` is the
  rational `orbitX ε n`, `O_b` is `oddCount ε b`, and `F_N` is
  `seriesF ε N`. "X_n tends to infinity" is
  `Filter.Tendsto (orbitX ε) atTop atTop`; the existence of the limit
  `d` is the hypothesis `Tendsto (fun n => log_2 X_n / n) atTop (𝓝 d)`
  with `d : ℝ` universally quantified (the limit is unique, so this is
  "the limit exists and equals `d`"); `X_n > 0` for every `n`, so the
  logarithm is the genuine one.
* `W ∈ ℤ^u` is `W : Fin u → ℤ` with `W_b = W ⟨b-1, _⟩` for
  `b = 1, …, u`; `u` is a natural number and `1 ≤ u < N` is stated
  explicitly. `Q` and `P` are `polyQ` and `polyP`, with the index
  `b = i + 1`; `trunc_(degree<u)` keeps the coefficients of `z^k` for
  `k < u`.
* "P, Q are integral polynomials" is that every coefficient is an
  integer; `||·||_∞` is the largest absolute value of a coefficient, so
  the height bound is stated for every coefficient of `P` and of `Q`
  (real power of 2). "`QF_N - P` is divisible by `z^N` in `ℚ[z]`" is
  `X ^ N ∣ polyQ * seriesF - polyP` in `ℚ[X]`.
* "`(P(2), Q(2))` is not `(0, 0)`" is that `P(2) = 0` and `Q(2) = 0`
  do not both hold, evaluated in `ℚ`.
* The "price" of a row is `price ε u W = 2^u ∑_b |W_b| X_b`; the bound
  `2^(11N/12)` is on the price, and `X_b` is read in ℝ.
* "For every eta > 0 and every sufficiently large N" is
  `∀ η > 0, ∀ᶠ N in atTop`; "`price ≤ 2^[γ(d)N + o(N)]`" is rendered as
  "for every `θ > 0` and every sufficiently large `N`, the row has price
  at most `2^((γ(d) + θ) N)`", the standard unfolding of an `o(N)`
  error with the row chosen for each `N`; `γ(d)` is `gamma d` (real
  power `2^(1+d)`, base-2 logarithm `Real.logb 2`).
* The three assertions about price (the bound `2^(11N/12)`, the bound
  with exponent `γ(d)N + θN`, and for `d = 0` the bound `2^(2N/3)`) are
  stated for one common row, together with the integrality, height and
  contact conclusions and the width bound `u ≤ (1/2 + η) N`; this is at
  least as strong as the separate readings (the proof supplies one row
  with all of them, the width being `N/2 + o(N)`).
* The closing sentence (no nonvanishing of `cP(2) + aQ(2)` for a fixed
  rational literal seed is asserted) is a disclaimer, not a clause of
  `statement`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L850

open Polynomial

/-- The prescribed rational orbit `X_n`. -/
def orbitX (ε : ℕ → Bool) : ℕ → ℚ
  | 0 => 1
  | n + 1 => if ε n then (3 * orbitX ε n + 1) / 2 else orbitX ε n / 2

/-- `O_b = ∑_{i<b} ε_i`. -/
def oddCount (ε : ℕ → Bool) (b : ℕ) : ℕ :=
  ((Finset.range b).filter (fun i => ε i = true)).card

/-- `F_N(z) = ∑_{i<N} ε_i z^i / 3^(O_(i+1))`. -/
noncomputable def seriesF (ε : ℕ → Bool) (N : ℕ) : ℚ[X] :=
  ∑ i ∈ Finset.range N,
    if ε i then C ((1 : ℚ) / 3 ^ oddCount ε (i + 1)) * X ^ i else 0

/-- `Q(z) = ∑_{b=1}^u 3^(O_b) W_b z^(u-b)`, with `b = i + 1`. -/
noncomputable def polyQ (ε : ℕ → Bool) (u : ℕ) (W : Fin u → ℤ) : ℚ[X] :=
  ∑ i : Fin u, C ((3 : ℚ) ^ oddCount ε (i + 1) * (W i : ℚ)) * X ^ (u - (i + 1))

/-- `P(z) = trunc_(degree<u)[Q(z) F_N(z)]`. -/
noncomputable def polyP (ε : ℕ → Bool) (N u : ℕ) (W : Fin u → ℤ) : ℚ[X] :=
  ∑ k ∈ Finset.range u, C ((polyQ ε u W * seriesF ε N).coeff k) * X ^ k

/-- The price `2^u ∑_{b=1}^u |W_b| X_b` of the weights `W`. -/
noncomputable def price (ε : ℕ → Bool) (u : ℕ) (W : Fin u → ℤ) : ℝ :=
  (2 : ℝ) ^ u * ∑ i : Fin u, |(W i : ℝ)| * (orbitX ε (i + 1) : ℝ)

/-- `γ(d) = (1/2) log_2 (2^(1+d) + 1/2)`. -/
noncomputable def gamma (d : ℝ) : ℝ :=
  (1 / 2 : ℝ) * Real.logb 2 ((2 : ℝ) ^ (1 + d) + 1 / 2)

/-- The full claim: for a word whose orbit tends to infinity with
limiting logarithmic growth rate `d`, for every `η, θ > 0` and every
large `N` there is a width `u` and weights `W` giving an integral
chronological contact row with nonzero evaluated pair, the stated
coefficient height, and the three price bounds. -/
def statement : Prop :=
  ∀ ε : ℕ → Bool,
    Filter.Tendsto (orbitX ε) Filter.atTop Filter.atTop →
    ∀ d : ℝ,
      Filter.Tendsto (fun n : ℕ => Real.logb 2 (orbitX ε n : ℝ) / (n : ℝ))
        Filter.atTop (nhds d) →
      ∀ η : ℝ, 0 < η → ∀ θ : ℝ, 0 < θ →
        ∀ᶠ N : ℕ in Filter.atTop, ∃ u : ℕ,
          1 ≤ u ∧ u < N ∧ (u : ℝ) ≤ (1 / 2 + η) * N ∧
          ∃ W : Fin u → ℤ, W ≠ 0 ∧
            (∀ k, ∃ m : ℤ, (polyP ε N u W).coeff k = m) ∧
            (∀ k, ∃ m : ℤ, (polyQ ε u W).coeff k = m) ∧
            polyQ ε u W ≠ 0 ∧
            (X : ℚ[X]) ^ N ∣ polyQ ε u W * seriesF ε N - polyP ε N u W ∧
            ¬ ((polyP ε N u W).eval 2 = 0 ∧ (polyQ ε u W).eval 2 = 0) ∧
            (∀ k, |((polyP ε N u W).coeff k : ℝ)| ≤ (2 : ℝ) ^ ((5 : ℝ) * N / 6)) ∧
            (∀ k, |((polyQ ε u W).coeff k : ℝ)| ≤ (2 : ℝ) ^ ((5 : ℝ) * N / 6)) ∧
            price ε u W ≤ (2 : ℝ) ^ ((11 : ℝ) * N / 12) ∧
            price ε u W ≤ (2 : ℝ) ^ ((gamma d + θ) * N) ∧
            (d = 0 → price ε u W ≤ (2 : ℝ) ^ ((2 : ℝ) * N / 3))

end Collatz.L850
