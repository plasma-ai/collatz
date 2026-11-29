/-
Collatz/ModelsComputation/L10420_NegativeMarkedCoefficients/Statement.lean --
the statement of claim L10420 (negative marked coefficients).

Wiki claim: wiki/theory/models_computation/pair_trace/L10420_negative_marked_coefficients.
Statement field: For n>=1, 0<=h<=n, 0<=k<n define
eta_{n,k}(h)=binom(h,k)(2h-n-k)/[(n-k)binom(n,k)2^{n-k}],
with binom(h,k)=0 for k>h. For 0<p<1 let
tau_{n,k}(p)=Pr(Bin(n,p)>k) and
W_{n,h}(p)=sum_{k<n}tau_{n,k}(p)(-eta_{n,k}(h))_+.
Then W_{n,h}(p)<=[np/(1-p)]2^{-n}
[p+sqrt(p^2+(1-p)^2)]^n.
For rho=487/500 and gamma=99/100,
rho^n W_{n,h}(1/7)<=n gamma^n/(6*2^n).

Rendering notes:

* `n`, `h`, `k` are natural numbers cast to ℝ; `p` is a real number.
  `eta n k h` is the displayed fraction, with `Nat.choose h k`, which
  is `0` for `k > h` as the card prescribes; the exponent `n - k` is
  natural subtraction, which is the true difference on the range
  `k < n` where `eta` is defined and used.
* `Pr(Bin(n,p)>k)` is the sum of the binomial probabilities
  `binom(n,j) p^j (1-p)^(n-j)` over `k < j <= n` (`tau`).
* `(x)_+` is `max x 0`; `W n h p` sums over `k < n` as
  `Finset.range n` (`marked`).
* `sqrt` is `Real.sqrt`; the base `p + sqrt(p^2+(1-p)^2)` is `base p`.
* The first bound is asserted for every natural `n >= 1`, `h <= n` and
  real `0 < p < 1`; the second is asserted for the same `n` and `h`,
  with `rho = 487/500`, `gamma = 99/100` and `p = 1/7` written out as
  rational constants.
-/
import Mathlib

namespace Collatz.L10420

/-- `eta_{n,k}(h) = binom(h,k)(2h-n-k) / [(n-k) binom(n,k) 2^(n-k)]`. -/
noncomputable def eta (n k h : ℕ) : ℝ :=
  (h.choose k : ℝ) * (2 * h - n - k) /
    (((n : ℝ) - k) * (n.choose k : ℝ) * 2 ^ (n - k))

/-- `tau_{n,k}(p) = Pr(Bin(n,p) > k)`, the sum of the binomial
probabilities over `k < j <= n`. -/
noncomputable def tau (n k : ℕ) (p : ℝ) : ℝ :=
  ∑ j ∈ (Finset.range (n + 1)).filter (fun j => k < j),
    (n.choose j : ℝ) * p ^ j * (1 - p) ^ (n - j)

/-- `W_{n,h}(p) = sum_{k<n} tau_{n,k}(p) (-eta_{n,k}(h))_+`. -/
noncomputable def marked (n h : ℕ) (p : ℝ) : ℝ :=
  ∑ k ∈ Finset.range n, tau n k p * max (-eta n k h) 0

/-- The base `p + sqrt(p^2 + (1-p)^2)`. -/
noncomputable def base (p : ℝ) : ℝ :=
  p + Real.sqrt (p ^ 2 + (1 - p) ^ 2)

/-- The full claim: the uniform bound for every `0 < p < 1`, and the
discounted bound at `p = 1/7` with `rho = 487/500`, `gamma = 99/100`. -/
def statement : Prop :=
  (∀ n : ℕ, 1 ≤ n → ∀ h : ℕ, h ≤ n → ∀ p : ℝ, 0 < p → p < 1 →
    marked n h p ≤ (n * p / (1 - p)) * (2 ^ n)⁻¹ * base p ^ n) ∧
  (∀ n : ℕ, 1 ≤ n → ∀ h : ℕ, h ≤ n →
    (487 / 500 : ℝ) ^ n * marked n h (1 / 7) ≤
      n * (99 / 100 : ℝ) ^ n / (6 * 2 ^ n))

end Collatz.L10420
