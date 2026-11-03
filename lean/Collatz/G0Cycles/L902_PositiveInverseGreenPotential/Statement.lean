/-
Collatz/G0Cycles/L902_PositiveInverseGreenPotential/Statement.lean -- the
statement of claim L902 (positive inverse Green potential).

Wiki claim: wiki/theory/g0_cycles/L902_positive_inverse_green_potential.
Statement field: Let 1/2<p<1, b=1-p, sigma=-log_2(b)>1, and
Lambda=3p(2/3)^sigma. On positive odd integers define
(P_p f)(n)=sum_{a>=1, 3 divides 2^a n-1}
3p b^(a-1) f((2^a n-1)/3). Put f_m=P_p^m 1,
Z_sigma=sum_{z>=1 odd} z^(-sigma), and
q_sigma(n)=(3n/(3n+1))^sigma. Then
f_m(n)<=Lambda^m n^sigma Z_sigma for every m>=0,
Z_sigma<=1+1/(2(sigma-1)), and the series
V(n)=sum_{m>=0} Lambda^(-m) f_m(n) converges with
1<=V(n)<=n^sigma Z_sigma/(1-q_sigma(n))
<=(3n+1)n^sigma Z_sigma. It satisfies
P_p V=Lambda(V-1). Moreover, for n_t=2*3^t-1,
V(n_t)>=(3/2)^(sigma t); consequently
sup_{n>=1 odd} (P_p V)(n)/V(n)=Lambda, so this V
admits no uniform contraction factor smaller than Lambda.

Rendering notes:

* "Positive odd" is `Odd` on ℕ, which forces positivity. Functions on
  positive odd integers are `ℕ → ℝ≥0∞`; every assertion is made at odd
  `n` only, and the operator reads its argument only at the children
  `(2^a n - 1)/3` of an odd `n`, which are odd, so values at other
  naturals never enter an asserted quantity.
* `transfer p f n` is `(P_p f)(n)`: a sum of nonnegative terms read as a
  `tsum` in `[0, ∞]`, over the `a ≥ 1` with `3 ∣ 2^a n - 1`, with the
  exact quotient `(2^a n - 1) / 3` as child; `b^(a-1)` is a natural
  power of `b = 1 - p`. `f_m = P_p^m 1` is `iter p m`, the `m`-fold
  iterate applied to the constant function `1`.
* All infinite sums (`P_p`, `Z_sigma`, `V`) are `[0, ∞]`-valued
  `tsum`s of nonnegative terms, so they always exist; "the series V(n)
  converges" is `greenV p n < ⊤`, and the finiteness of `Z_sigma` is
  carried by its stated bound. Real constants enter through
  `ENNReal.ofReal`; `Lambda^(-m)` is `(Lambda ^ m)⁻¹`.
* "sigma=-log_2(b)>1" is stated as the part `1 < sigma p`.
* The chain `1 <= V(n) <= n^sigma Z_sigma/(1-q_sigma(n)) <=
  (3n+1)n^sigma Z_sigma` is stated link by link at every odd `n`, the
  division in `[0, ∞]` (`1 - q_sigma(n) > 0` there).
* `P_p V = Lambda(V-1)` is stated pointwise at every odd `n`, with the
  truncated subtraction of `[0, ∞]` (`V(n) >= 1`, so it is exact).
* `n_t = 2*3^t - 1` for every natural `t`, and `(3/2)^(sigma t)` is the
  real power with exponent `sigma * t`.
* The supremum is `⨆` over odd `n` in `[0, ∞]` of the ratio
  `(P_p V)(n) / V(n)`. "Admits no uniform contraction factor smaller
  than Lambda" is the separate part: for no real `c < Lambda` does
  `(P_p V)(n) <= c V(n)` hold at every odd `n`.
-/
import Mathlib

namespace Collatz.L902

open scoped ENNReal

/-- `sigma = -log_2(b)` with `b = 1 - p`. -/
noncomputable def sigma (p : ℝ) : ℝ :=
  -Real.logb 2 (1 - p)

/-- `Lambda = 3p(2/3)^sigma`. -/
noncomputable def lam (p : ℝ) : ℝ :=
  3 * p * (2 / 3 : ℝ) ^ sigma p

/-- `(P_p f)(n) = sum_{a>=1, 3 | 2^a n - 1} 3p b^(a-1) f((2^a n - 1)/3)`,
a sum of nonnegative terms in `[0, ∞]`. -/
noncomputable def transfer (p : ℝ) (f : ℕ → ℝ≥0∞) (n : ℕ) : ℝ≥0∞ :=
  ∑' a : ℕ, if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then
    ENNReal.ofReal (3 * p * (1 - p) ^ (a - 1)) * f ((2 ^ a * n - 1) / 3) else 0

/-- `f_m = P_p^m 1`. -/
noncomputable def iter (p : ℝ) (m : ℕ) : ℕ → ℝ≥0∞ :=
  (transfer p)^[m] fun _ => 1

/-- `Z_sigma = sum_{z>=1 odd} z^(-sigma)`. -/
noncomputable def zeta (σ : ℝ) : ℝ≥0∞ :=
  ∑' z : ℕ, if Odd z then ENNReal.ofReal ((z : ℝ) ^ (-σ)) else 0

/-- `q_sigma(n) = (3n/(3n+1))^sigma`. -/
noncomputable def qSigma (σ : ℝ) (n : ℕ) : ℝ :=
  (3 * (n : ℝ) / (3 * n + 1)) ^ σ

/-- `V(n) = sum_{m>=0} Lambda^(-m) f_m(n)`. -/
noncomputable def greenV (p : ℝ) (n : ℕ) : ℝ≥0∞ :=
  ∑' m : ℕ, ENNReal.ofReal ((lam p ^ m)⁻¹) * iter p m n

/-- "sigma=-log_2(b)>1". -/
def sigmaGt : Prop :=
  ∀ p : ℝ, 1 / 2 < p → p < 1 → 1 < sigma p

/-- "f_m(n)<=Lambda^m n^sigma Z_sigma for every m>=0". -/
def iterBound : Prop :=
  ∀ p : ℝ, 1 / 2 < p → p < 1 → ∀ m n : ℕ, Odd n →
    iter p m n ≤ ENNReal.ofReal (lam p ^ m * (n : ℝ) ^ sigma p) * zeta (sigma p)

/-- "Z_sigma<=1+1/(2(sigma-1))". -/
def zetaBound : Prop :=
  ∀ p : ℝ, 1 / 2 < p → p < 1 →
    zeta (sigma p) ≤ ENNReal.ofReal (1 + 1 / (2 * (sigma p - 1)))

/-- "the series V(n) converges with
1<=V(n)<=n^sigma Z_sigma/(1-q_sigma(n))<=(3n+1)n^sigma Z_sigma". -/
def greenBounds : Prop :=
  ∀ p : ℝ, 1 / 2 < p → p < 1 → ∀ n : ℕ, Odd n →
    greenV p n < ⊤ ∧ 1 ≤ greenV p n ∧
    greenV p n ≤ ENNReal.ofReal ((n : ℝ) ^ sigma p) * zeta (sigma p) /
      ENNReal.ofReal (1 - qSigma (sigma p) n) ∧
    ENNReal.ofReal ((n : ℝ) ^ sigma p) * zeta (sigma p) /
        ENNReal.ofReal (1 - qSigma (sigma p) n) ≤
      ENNReal.ofReal ((3 * n + 1) * (n : ℝ) ^ sigma p) * zeta (sigma p)

/-- "It satisfies P_p V=Lambda(V-1)". -/
def drift : Prop :=
  ∀ p : ℝ, 1 / 2 < p → p < 1 → ∀ n : ℕ, Odd n →
    transfer p (greenV p) n = ENNReal.ofReal (lam p) * (greenV p n - 1)

/-- "for n_t=2*3^t-1, V(n_t)>=(3/2)^(sigma t)". -/
def growth : Prop :=
  ∀ p : ℝ, 1 / 2 < p → p < 1 → ∀ t : ℕ,
    ENNReal.ofReal ((3 / 2 : ℝ) ^ (sigma p * t)) ≤ greenV p (2 * 3 ^ t - 1)

/-- "sup_{n>=1 odd} (P_p V)(n)/V(n)=Lambda". -/
def supRatio : Prop :=
  ∀ p : ℝ, 1 / 2 < p → p < 1 →
    (⨆ n : ℕ, ⨆ (_ : Odd n), transfer p (greenV p) n / greenV p n) =
      ENNReal.ofReal (lam p)

/-- "this V admits no uniform contraction factor smaller than Lambda". -/
def noContraction : Prop :=
  ∀ p : ℝ, 1 / 2 < p → p < 1 → ∀ c : ℝ, c < lam p →
    ¬ ∀ n : ℕ, Odd n → transfer p (greenV p) n ≤ ENNReal.ofReal c * greenV p n

/-- The full claim: `sigma > 1`, the iterate bound, the zeta bound, the
convergence and bounds of the Green potential, its drift identity, its
growth along `n_t`, the ratio supremum, and the absence of a smaller
uniform contraction factor. -/
def statement : Prop :=
  sigmaGt ∧ iterBound ∧ zetaBound ∧ greenBounds ∧ drift ∧ growth ∧ supRatio ∧
    noContraction

end Collatz.L902
