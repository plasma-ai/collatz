/-
Collatz/G1Tower/L849_ChronologicalHeightSupplier/Statement.lean -- the
statement of claim L849 (chronological height supplier).

Wiki claim: wiki/theory/g1_tower/L849_chronological_height_supplier.
Statement field: Let epsilon be any infinite binary word. Put X_0=1 and
X_(n+1)=(3X_n+1)/2 if epsilon_n=1, and X_(n+1)=X_n/2 otherwise.
Suppose X_n tends to infinity. Write O_b=sum_(i<b)epsilon_i and
F_N(z)=sum_(i<N)epsilon_i z^i/3^(O_(i+1)). Then there are
arbitrarily large integers N and integers u with
(3/5)N-2 <= u <= (24/29)N+2, and nonzero W in Z^u, such that,
on setting Q(z)=sum_(b=1)^u 3^(O_b)W_b z^(u-b) and
P(z)=trunc_(degree<u)[Q(z)F_N(z)], both P,Q are in Z[z],
Q is nonzero, deg P,deg Q <= u-1, and QF_N-P is divisible
by z^N in Q[z]. The same W satisfies
sum_(b=1)^u |W_b|X_b <= 2^(N-u-N/400), and
max(||P||_infinity,||Q||_infinity) <= 2^(2N).
No nonvanishing of P(2), Q(2), or of a literal seed form is asserted.

Rendering notes:

* The word is `ε : ℕ → Bool` (`true` is the letter 1); `X_n` is the
  rational `orbitX ε n`, and `O_b` is `oddCount ε b`.
* `W ∈ ℤ^u` is `W : Fin u → ℤ` with `W_b = W ⟨b-1, _⟩` for
  `b = 1, …, u`; `u` is a natural number (the range forces `u ≥ 1`).
  `Q` and `P` are `polyQ` and `polyP`, with the index `b = i + 1`.
* `trunc_(degree<u)` keeps the coefficients of `z^k` for `k < u`
  (`polyP`); `deg ≤ u-1` is `degree < u`.
* `||·||_∞` is the largest absolute value of a coefficient, so the
  bound is stated for every coefficient.
* "Arbitrarily large integers N" is `∀ N₀, ∃ N, N₀ ≤ N ∧ …`;
  "`X_n` tends to infinity" is `Filter.Tendsto (orbitX ε) atTop atTop`.
* The two displayed bounds are real-valued: the weighted height sum and
  the exponent `N - u - N/400` are read in ℝ (real power of 2), and the
  window `(3/5)N - 2 ≤ u ≤ (24/29)N + 2` is stated over ℝ.
* The assertions "both P, Q are in Z[z]" are that every coefficient is an
  integer; no nonvanishing of P(2), Q(2), or of a literal seed form is
  part of `statement`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L849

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

/-- The full claim: for every infinite binary word whose orbit tends to
infinity, cofinally many N admit an integral chronological row `W` with
the stated degree window, divisibility, height and coefficient bounds. -/
def statement : Prop :=
  ∀ ε : ℕ → Bool,
    Filter.Tendsto (orbitX ε) Filter.atTop Filter.atTop →
    ∀ N₀ : ℕ, ∃ N : ℕ, N₀ ≤ N ∧ ∃ u : ℕ,
      (3 / 5 : ℝ) * N - 2 ≤ u ∧ (u : ℝ) ≤ (24 / 29 : ℝ) * N + 2 ∧
      ∃ W : Fin u → ℤ, W ≠ 0 ∧
        (∀ k, ∃ m : ℤ, (polyP ε N u W).coeff k = m) ∧
        (∀ k, ∃ m : ℤ, (polyQ ε u W).coeff k = m) ∧
        polyQ ε u W ≠ 0 ∧
        (polyP ε N u W).degree < u ∧
        (polyQ ε u W).degree < u ∧
        (X : ℚ[X]) ^ N ∣ polyQ ε u W * seriesF ε N - polyP ε N u W ∧
        ∑ i : Fin u, |(W i : ℝ)| * (orbitX ε (i + 1) : ℝ) ≤
          (2 : ℝ) ^ ((N : ℝ) - u - (N : ℝ) / 400) ∧
        (∀ k, |((polyP ε N u W).coeff k : ℝ)| ≤ (2 : ℝ) ^ (2 * N)) ∧
        (∀ k, |((polyQ ε u W).coeff k : ℝ)| ≤ (2 : ℝ) ^ (2 * N))

end Collatz.L849
