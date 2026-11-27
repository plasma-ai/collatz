/-
Collatz/SpinePotential/L8953_HalfDescentGreenIdentity/Statement.lean -- the
statement of claim L8953 (half-descent Green identity).

Wiki claim: wiki/theory/spine_potential/L8953_half_descent_green_identity.
Statement field: For positive shortcut Collatz T and lambda_t(n)=3^o_t(n)/2^t, put s=1/4, v(n)=2^v_3(n+1)/(n+1)^(5/4), sigma(n)=inf{t>=1:T^t(n)<=n/2}, allowing infinity, and g(n)=sum_(0<=t<sigma(n))lambda_t(n)^s. For completed descents define D(n)=T^sigma(n)(n), q(n)=lambda_sigma(n)(n)^s and (Qa)(y)=sum_(D(n)=y)a(n)q(n). Then 2D(n)<=n<4D(n), lambda_sigma(n)(n)<=D(n)/n<=1/2 and ||Q||_(l1->l1)=2^(-s). The resolvent b=sum_(j>=0)Q^j v is the unique l1 solution b=v+Qb, has tail sum_(n>=R)b(n)<=C_B R^(-s) for R>=1, C_B=4/[(1-2^(-s))(1-2^(-2s))], and satisfies ||b||_theta<=||v||_theta/(1-2^(-s-theta)) for 0<=theta<1/4, where ||a||_theta=sum_n n^theta|a(n)|. The exact finite-horizon partition gives sum_m v(m)sum_(t>=0)lambda_t(m)^s=sum_n b(n)g(n) as extended nonnegative sums. No finiteness of this last sum is asserted.

Rendering notes:

* `T` is `collatzT`; `o_t(n)` is `oddCount t n` (the odd inputs among the
  steps `T^i n`, `i < t`), `lambda_t(n)` is the real `lam t n`, and
  `s = 1/4`, `alpha = 5/4` are `sExp`, `alphaExp`.
* Sequences are `a : ℕ → ℝ` indexed by the naturals, with the positive
  integers carrying the prose's sequences: `v 0 = 0`, and `Q` sums over
  `n ≥ 1` only, so it never reads index `0` and `(Q a) 0 = 0`. Sums over
  `n`, `m`, `j`, `t` are `tsum`s; the l1 sequences are the `Summable`
  ones, with `l1Norm a = sum_n |a n|` and
  `momentNorm theta a = sum_n n^theta |a n|`.
* `sigma n` is the infimum in `ℕ∞` of the set of `t ≥ 1` with
  `T^t(n) <= n/2`, written `2 * T^t(n) <= n` (equivalent on ℕ), so
  `sigma n = ⊤` when the set is empty. `D n`, `q n` are the prose's
  values when `sigma n ≠ ⊤` (the junk value at `sigma n = ⊤` is never
  read: every use carries the guard `sigma n ≠ ⊤`). `g n` is the `ℝ≥0∞`
  sum of `lambda_t(n)^s` over the `t < sigma n`, so it may be `⊤`.
* `Q a (y)` is the `tsum` over `n ≥ 1` with `sigma n ≠ ⊤` and `D n = y`
  of `a n * q n`. `||Q||_(l1->l1) = 2^(-s)` is rendered as: `Q` maps
  summable sequences to summable sequences with
  `l1Norm (Q a) <= 2^(-s) * l1Norm a`, and `2^(-s)` is the least such
  constant (any `c` bounding `l1Norm (Q a)` by `c * l1Norm a` for every
  summable `a` satisfies `2^(-s) <= c`).
* `b = sum_(j>=0) Q^j v` is `resolvent`, the pointwise `tsum` over `j` of
  `(Q^[j] v) n`, whose summability in `j` is part of the statement. "The
  unique l1 solution of `b = v + Qb`" is: it is summable, solves the
  equation at every index, and every summable solution equals it. The
  tail bound is for every real `R >= 1`, the tail sum being
  `sum_n [R <= n] b n`. The moment bound holds for every real
  `0 <= theta < 1/4`, with finiteness of `||v||_theta` and `||b||_theta`
  stated as summability.
* The Green identity is the equality in `ℝ≥0∞` of
  `sum_m v(m) sum_(t >= 0) lambda_t(m)^s` and `sum_n b(n) g(n)`, with `v`
  and `b` carried by `ENNReal.ofReal`; no finiteness is asserted.
-/
import Mathlib
import Collatz.Core

open scoped ENNReal

namespace Collatz.L8953

/-- `s = 1/4`. -/
noncomputable def sExp : ℝ := 1 / 4

/-- `alpha = 5/4`. -/
noncomputable def alphaExp : ℝ := 5 / 4

/-- `o_t(n)`: the number of odd inputs among the first `t` steps of the
shortcut map from `n`. -/
def oddCount (t n : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] n % 2 = 1).card

/-- `lambda_t(n) = 3^(o_t(n)) / 2^t`. -/
noncomputable def lam (t n : ℕ) : ℝ := (3 : ℝ) ^ oddCount t n / 2 ^ t

/-- `v(n) = 2^(v_3(n+1)) / (n+1)^(5/4)` for `n ≥ 1`, and `v 0 = 0`. -/
noncomputable def v (n : ℕ) : ℝ :=
  if 1 ≤ n then (2 : ℝ) ^ padicValNat 3 (n + 1) / ((n : ℝ) + 1) ^ alphaExp else 0

/-- `sigma(n) = inf{t >= 1 : T^t(n) <= n/2}` in `ℕ∞`, `⊤` when the set is
empty. -/
noncomputable def sigma (n : ℕ) : ℕ∞ :=
  ⨅ t ∈ {t : ℕ | 1 ≤ t ∧ 2 * collatzT^[t] n ≤ n}, (t : ℕ∞)

/-- `D(n) = T^sigma(n)(n)`, read only when `sigma n ≠ ⊤`. -/
noncomputable def D (n : ℕ) : ℕ := collatzT^[(sigma n).toNat] n

/-- `q(n) = lambda_sigma(n)(n)^s`, read only when `sigma n ≠ ⊤`. -/
noncomputable def q (n : ℕ) : ℝ := lam (sigma n).toNat n ^ sExp

/-- `g(n) = sum_(0 <= t < sigma(n)) lambda_t(n)^s`, an extended
nonnegative sum. -/
noncomputable def g (n : ℕ) : ℝ≥0∞ :=
  ∑' t : ℕ, if (t : ℕ∞) < sigma n then ENNReal.ofReal (lam t n ^ sExp) else 0

/-- `(Q a)(y) = sum_(D(n) = y) a(n) q(n)` over the positive integers `n`
whose descent completes. -/
noncomputable def Q (a : ℕ → ℝ) (y : ℕ) : ℝ :=
  ∑' n : ℕ, if 1 ≤ n ∧ sigma n ≠ ⊤ ∧ D n = y then a n * q n else 0

/-- `||a||_1 = sum_n |a(n)|`. -/
noncomputable def l1Norm (a : ℕ → ℝ) : ℝ := ∑' n : ℕ, |a n|

/-- `||a||_theta = sum_n n^theta |a(n)|`. -/
noncomputable def momentNorm (θ : ℝ) (a : ℕ → ℝ) : ℝ := ∑' n : ℕ, (n : ℝ) ^ θ * |a n|

/-- The resolvent `b = sum_(j >= 0) Q^j v`. -/
noncomputable def resolvent (n : ℕ) : ℝ := ∑' j : ℕ, (Q^[j] v) n

/-- `C_B = 4 / [(1 - 2^(-s)) (1 - 2^(-2s))]`. -/
noncomputable def CB : ℝ := 4 / ((1 - (2 : ℝ) ^ (-sExp)) * (1 - (2 : ℝ) ^ (-(2 * sExp))))

/-- A completed descent satisfies `2 D(n) <= n < 4 D(n)` and
`lambda_sigma(n)(n) <= D(n)/n <= 1/2`. -/
def completedDescent : Prop :=
  ∀ n : ℕ, 1 ≤ n → sigma n ≠ ⊤ →
    2 * D n ≤ n ∧ n < 4 * D n ∧
      lam (sigma n).toNat n ≤ (D n : ℝ) / n ∧ (D n : ℝ) / n ≤ 1 / 2

/-- `||Q||_(l1 -> l1) = 2^(-s)`: `Q` maps l1 to l1 with that bound, and no
smaller constant bounds it. -/
def transferNorm : Prop :=
  (∀ a : ℕ → ℝ, Summable a →
    Summable (Q a) ∧ l1Norm (Q a) ≤ (2 : ℝ) ^ (-sExp) * l1Norm a) ∧
  (∀ c : ℝ, (∀ a : ℕ → ℝ, Summable a → l1Norm (Q a) ≤ c * l1Norm a) →
    (2 : ℝ) ^ (-sExp) ≤ c)

/-- The resolvent is the unique l1 solution of `b = v + Qb`, with its
complete source tail and its subcritical moment bound. -/
def resolventBounds : Prop :=
  (∀ n : ℕ, Summable fun j : ℕ => (Q^[j] v) n) ∧
  Summable resolvent ∧
  (∀ n : ℕ, resolvent n = v n + Q resolvent n) ∧
  (∀ b : ℕ → ℝ, Summable b → (∀ n : ℕ, b n = v n + Q b n) → b = resolvent) ∧
  (∀ R : ℝ, 1 ≤ R →
    ∑' n : ℕ, (if R ≤ (n : ℝ) then resolvent n else 0) ≤ CB * R ^ (-sExp)) ∧
  (∀ θ : ℝ, 0 ≤ θ → θ < 1 / 4 →
    Summable (fun n : ℕ => (n : ℝ) ^ θ * |v n|) ∧
    Summable (fun n : ℕ => (n : ℝ) ^ θ * |resolvent n|) ∧
    momentNorm θ resolvent ≤ momentNorm θ v / (1 - (2 : ℝ) ^ (-(sExp + θ))))

/-- The exact full Green identity, as an equality of extended nonnegative
sums. -/
def greenIdentity : Prop :=
  ∑' m : ℕ, ENNReal.ofReal (v m) * ∑' t : ℕ, ENNReal.ofReal (lam t m ^ sExp) =
    ∑' n : ℕ, ENNReal.ofReal (resolvent n) * g n

/-- Claim L8953: the first actual half descent gives a contracting
completed transfer, a summable incoming source measure, and an exact
full Green identity. -/
def statement : Prop :=
  completedDescent ∧ transferNorm ∧ resolventBounds ∧ greenIdentity

end Collatz.L8953
