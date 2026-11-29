/-
Collatz/SpinePotential/L8945_DominantStreamPartition/Statement.lean -- the
statement of claim L8945 (dominant stream partition).

Wiki claim: wiki/theory/spine_potential/L8945_dominant_stream_partition.
Statement field: For the positive shortcut T, lambda_t(n)=3^o_t(n)/2^t and the transported price u of L8943, let K(y)=sup_(T^t(n)=y)u(n)lambda_t(n)^(1/4). Then K is finite, K>=v, and every endpoint has finitely many maximizing pairs. Choosing least n then least t, each source owns an initial segment [0,sigma*(n)) with distinct endpoints, and sum_y K(y)^2=sum_n u(n)^2 sum_(t<sigma*(n))lambda_t(n)^(1/2), as an extended nonnegative equality. With delta(n)=min{t:T^t(n)+1<(n+1)^(11/12)/(2^(1/6)13^(2/3))} and rho(n) the first repeat time, each infinite when no such t exists, sigma*(n)<=min(delta(n),rho(n)). Finiteness of DESC=sum_n 169(n+1)^(-9/4)sum_(t<min(delta,rho)(n))(T^t(n)/n)^(1/2) implies square summability of K and eventual periodicity of every orbit. If S=sum_y K(y)^2 is finite, lambda_t(m)<=S^2(m+1)^5/2^(4v_3(m+1)) for all m,t. No displayed infinite norm is asserted finite.

Rendering notes:

* `T` is `collatzT`; `lambda_t(n)`, `u`, `v` are `lam t n`, `u n`, `v n`
  of claim L8943, whose conventions (index `0` is junk with `u 0 = 0`,
  `v 0 = 0`; real powers) are inherited. The sources `n` and the
  sources of the pairs `(n, t)` are the positive integers: the pair
  `(n, t)` ranges over `1 ≤ n`.
* `valSet y` is the set of the real numbers `u(n) lambda_t(n)^(1/4)` over
  the pairs `(n, t)` with `1 ≤ n` and `T^t(n) = y`, and `K y` is its
  real supremum `sSup`. "K is finite" is `BddAbove (valSet y)` for every
  `y` (so that `sSup` is the true supremum); for `y = 0` the set is empty
  and `K 0 = 0`, and `K ≥ v` is stated for every `y` (at `y = 0` both are
  `0`). "Attained" is the existence of a maximizing pair for `y ≥ 1`
  (there are no pairs for `y = 0`); a maximizing pair is a pair of the
  set with value `K y`.
* "Choosing least n then least t" is `IsOwned n t`: the pair `(n, t)` is a
  maximizing pair of its endpoint `T^t(n)` and is least among the
  maximizing pairs of that endpoint in the lexicographic order (`n`
  first, then `t`). `sigmaStar n` is `sigma*(n)`, the first time that is
  not owned, as an extended natural number (`⊤` if every time is owned);
  "owns an initial segment `[0, sigma*(n))`" is `IsOwned n t ↔ t <
  sigmaStar n` for every `t`, and "distinct endpoints" is injectivity of
  `t ↦ T^t(n)` on that segment.
* The sum identity is an equality in `ℝ≥0∞` with the sums over
  `y : ℕ` and `n : ℕ` (the terms `y = 0`, `n = 0` vanish), the inner
  sum over `t` being restricted to `t < sigmaStar n` by an `if`.
* `delta(n)` is `descTime n` and `rho(n)` is `repeatTime n`, both in
  `ℕ∞` as the infimum of the qualifying times (`⊤` when none), the first
  repeat time being the least `t` with `T^t(n) = T^s(n)` for some
  `s < t`. The thresholds use real powers, `(n+1)^(11/12)`, `2^(1/6)`,
  `13^(2/3)`.
* `DESC` is `descSum` in `ℝ≥0∞`, summed over the positive `n` (the
  term `n = 0` is `0`), with the inner sum over `t < min(delta, rho)(n)`.
  "DESC finite" is `descSum ≠ ⊤`; "square summability of K" and "S is
  finite" are `∑' y, ofReal (K y ^ 2) ≠ ⊤`, and `S` in the coefficient
  bound is the real number `(∑' y, ofReal (K y ^ 2)).toReal`. "Eventual
  periodicity of every orbit" is `∃ a p, 0 < p ∧ T^(a+p)(n) = T^a(n)` for
  every `n`.
* The coefficient bound is stated for every `m ≥ 1` and every `t`;
  `v_3` is `padicValNat 3`. The closing sentence "No displayed infinite
  norm is asserted finite" is a remark on the scope of the claim and
  has no formal content: the statement contains no finiteness
  assertion other than the displayed implications.
-/
import Mathlib
import Collatz.Core
import Collatz.SpinePotential.L8943_AllOddSourceTransport.Statement

open scoped ENNReal

namespace Collatz.L8945

open Collatz.L8943

/-- The value `u(n) lambda_t(n)^(1/4)` of a pair `(n, t)`. -/
noncomputable def val (p : ℕ × ℕ) : ℝ := u p.1 * lam p.2 p.1 ^ sExp

/-- The values of the pairs `(n, t)`, `n ≥ 1`, with endpoint
`T^t(n) = y`. -/
def valSet (y : ℕ) : Set ℝ :=
  {x | ∃ n t : ℕ, 1 ≤ n ∧ collatzT^[t] n = y ∧ x = val (n, t)}

/-- `K(y) = sup_(T^t(n)=y) u(n) lambda_t(n)^(1/4)`. -/
noncomputable def K (y : ℕ) : ℝ := sSup (valSet y)

/-- A maximizing pair of the endpoint `y`. -/
def IsMaximizer (y : ℕ) (p : ℕ × ℕ) : Prop :=
  1 ≤ p.1 ∧ collatzT^[p.2] p.1 = y ∧ val p = K y

/-- The pair `(n, t)` is the chosen maximizer of its endpoint: least `n`,
then least `t`, among the maximizing pairs. -/
def IsOwned (n t : ℕ) : Prop :=
  IsMaximizer (collatzT^[t] n) (n, t) ∧
    ∀ q : ℕ × ℕ, IsMaximizer (collatzT^[t] n) q → n < q.1 ∨ (n = q.1 ∧ t ≤ q.2)

/-- `sigma*(n)`: the first time not owned by `n`, `⊤` if all are owned. -/
noncomputable def sigmaStar (n : ℕ) : ℕ∞ :=
  ⨅ t : ℕ, ⨅ _ : ¬ IsOwned n t, (t : ℕ∞)

/-- `delta(n)`: the first `t` with
`T^t(n) + 1 < (n+1)^(11/12) / (2^(1/6) 13^(2/3))`, `⊤` if none. -/
noncomputable def descTime (n : ℕ) : ℕ∞ :=
  ⨅ t : ℕ, ⨅ _ : ((collatzT^[t] n : ℕ) : ℝ) + 1 <
      ((n : ℝ) + 1) ^ (11 / 12 : ℝ) / ((2 : ℝ) ^ (1 / 6 : ℝ) * (13 : ℝ) ^ (2 / 3 : ℝ)),
    (t : ℕ∞)

/-- `rho(n)`: the first repeat time, the least `t` with `T^t(n) = T^s(n)`
for some `s < t`, `⊤` if none. -/
noncomputable def repeatTime (n : ℕ) : ℕ∞ :=
  ⨅ t : ℕ, ⨅ _ : ∃ s : ℕ, s < t ∧ collatzT^[s] n = collatzT^[t] n, (t : ℕ∞)

/-- `DESC = sum_n 169 (n+1)^(-9/4) sum_(t < min(delta, rho)(n))
(T^t(n)/n)^(1/2)`, over the positive `n`. -/
noncomputable def descSum : ℝ≥0∞ :=
  ∑' n : ℕ, if 1 ≤ n then
    ENNReal.ofReal (169 * ((n : ℝ) + 1) ^ (-(9 / 4 : ℝ))) *
      ∑' t : ℕ, if (t : ℕ∞) < min (descTime n) (repeatTime n) then
        ENNReal.ofReal ((((collatzT^[t] n : ℕ) : ℝ) / n) ^ (1 / 2 : ℝ)) else 0
  else 0

/-- Claim L8945: the transported maximum `K` is finite, dominates `v` and
has attained, finitely many maximizers; the owned segments partition the
endpoints with the exact extended identity for `sum K^2`, bounded by
`min(delta, rho)`; finiteness of `DESC` gives square summability and
eventual periodicity; finiteness of `S` gives the coefficient bound. -/
def statement : Prop :=
  (∀ y : ℕ, BddAbove (valSet y)) ∧
  (∀ y : ℕ, v y ≤ K y) ∧
  (∀ y : ℕ, 1 ≤ y → ∃ p : ℕ × ℕ, IsMaximizer y p) ∧
  (∀ y : ℕ, {p : ℕ × ℕ | IsMaximizer y p}.Finite) ∧
  (∀ n t : ℕ, IsOwned n t ↔ (t : ℕ∞) < sigmaStar n) ∧
  (∀ n t t' : ℕ, (t : ℕ∞) < sigmaStar n → (t' : ℕ∞) < sigmaStar n →
    collatzT^[t] n = collatzT^[t'] n → t = t') ∧
  (∑' y : ℕ, ENNReal.ofReal (K y ^ 2) =
    ∑' n : ℕ, ENNReal.ofReal (u n ^ 2) *
      ∑' t : ℕ, (if (t : ℕ∞) < sigmaStar n then
        ENNReal.ofReal (lam t n ^ (1 / 2 : ℝ)) else 0)) ∧
  (∀ n : ℕ, 1 ≤ n → sigmaStar n ≤ min (descTime n) (repeatTime n)) ∧
  (descSum ≠ ⊤ →
    ∑' y : ℕ, ENNReal.ofReal (K y ^ 2) ≠ ⊤ ∧
      ∀ n : ℕ, ∃ a p : ℕ, 0 < p ∧ collatzT^[a + p] n = collatzT^[a] n) ∧
  (∑' y : ℕ, ENNReal.ofReal (K y ^ 2) ≠ ⊤ →
    ∀ m t : ℕ, 1 ≤ m →
      lam t m ≤ (∑' y : ℕ, ENNReal.ofReal (K y ^ 2)).toReal ^ 2 * ((m : ℝ) + 1) ^ 5 /
        2 ^ (4 * padicValNat 3 (m + 1)))

end Collatz.L8945
