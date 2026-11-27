/-
Collatz/SpinePotential/L8972_SizeWindowWalshIdentity/Statement.lean -- the
statement of claim L8972 (size-window Walsh identity).

Wiki claim: wiki/theory/spine_potential/L8972_size_window_walsh_identity.
Statement field: Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x
on the positive integers, s=1/4, lambda_t(x)=3^o_t(x)/2^t with o_t(x)
the number of odd states among x,...,T^(t-1)(x), and parity(y)=y mod 2.
Put B_H=[2^H,2^(H+1)) intersect the positive integers,
ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), r(x)=lambda_ell(x)(x)^s
and (Ga)(y)=sum_(R(x)=y)r(x)a(x).
Let c0=2^(-1/4), c1=(3/2)^(1/4), phi=(c0+c1)/2 and
kappa=(c0-c1)/(c0+c1). For a finite set xi of nonnegative integers put
chi_xi(x)=(-1)^(sum_(i in xi) parity(T^i x)) and a_hat(xi)=sum_x a(x)chi_xi(x).
For any nonnegative a on the positive integers with finite total mass,
sum_x a(x)lambda_t(x)^(1/4)=phi^t sum_(xi subset [0,t))kappa^|xi|a_hat(xi).
If a is supported on B_H, H>=1, then
(Ga)_hat(xi)=phi^H sum_(eta subset [0,H))kappa^|eta|a_hat(eta union (xi+H)).
These are finite identities, not a renewal of the source distribution.

Rendering notes:

* `T` is the corpus shortcut map `collatzT` on ℕ, applied to positive
  integers through the coercion `ℕ+ → ℕ`; `T^i` is `collatzT^[i]` and
  `parity(y)` is `y % 2`.
* `o_t(x)` is the corpus `oddSteps x t`, the sum of the parities of
  `x, …, T^(t-1)(x)`, i.e. the number of odd states among them;
  `lambda_t(x)` is the real `lam t x = 3 ^ o_t(x) / 2 ^ t`.
* `s = 1/4` is the real exponent `s`; `lambda^s` and `lambda^(1/4)` are
  `Real.rpow`; `c0 = 2 ^ (-(1/4))` and `c1 = (3/2) ^ (1/4)` are real
  powers; `phi ^ t`, `kappa ^ |xi|` are natural powers.
* `ell(x) = max 1 (Nat.log 2 x)` (`Nat.log 2` is `floor(log_2)` on
  positive integers); `R(x) = T^ell(x)(x)` is `retR`, `r(x)` is
  `rWeight`.
* A function on the positive integers is `a : ℕ+ → ℝ`; every `sum_x`
  is the `tsum` over `ℕ+`. "Nonnegative ... with finite total mass" is
  `∀ x, 0 ≤ a x` and `Summable a`. `(Ga)(y)` is `opG a y`, the `tsum`
  over the positive `x` with `R(x) = y` of `r(x) a(x)`.
* Finite sets `xi` of nonnegative integers are `Finset ℕ`;
  `xi subset [0,t)` ranges over `(Finset.range t).powerset`; `|xi|` is
  `xi.card`; `xi + H` is `xi.image (· + H)`; `chi_xi` is `chi xi` and
  `a_hat(xi)` is `walsh a xi`.
* "If a is supported on B_H, H>=1" refers to the same nonnegative
  finite-mass `a` of the first identity: `a x = 0` for every positive
  `x` outside `B_H = {x | 2^H ≤ x < 2^(H+1)}`, with `1 ≤ H`; the
  second identity holds for every finite set `xi`.
* The closing sentence ("These are finite identities, not a renewal of
  the source distribution") is a scope remark and asserts nothing.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L8972

/-- `s = 1/4`. -/
noncomputable def s : ℝ := 1 / 4

/-- `lambda_t(x) = 3^(o_t(x)) / 2^t`, with `o_t(x)` the number of odd
states among `x, …, T^(t-1)(x)`. -/
noncomputable def lam (t x : ℕ) : ℝ :=
  3 ^ oddSteps x t / 2 ^ t

/-- `ell(x) = max(1, floor(log_2 x))`. -/
def ell (x : ℕ) : ℕ :=
  max 1 (Nat.log 2 x)

/-- `R(x) = T^ell(x)(x)`. -/
def retR (x : ℕ) : ℕ :=
  collatzT^[ell x] x

/-- `r(x) = lambda_ell(x)(x)^s`. -/
noncomputable def rWeight (x : ℕ) : ℝ :=
  lam (ell x) x ^ s

/-- `(Ga)(y) = sum_(R(x)=y) r(x) a(x)`, over the positive integers `x`. -/
noncomputable def opG (a : ℕ+ → ℝ) (y : ℕ+) : ℝ :=
  ∑' x : ℕ+, if retR x = (y : ℕ) then rWeight x * a x else 0

/-- `c0 = 2^(-1/4)`. -/
noncomputable def c0 : ℝ := (2 : ℝ) ^ (-(1 / 4 : ℝ))

/-- `c1 = (3/2)^(1/4)`. -/
noncomputable def c1 : ℝ := (3 / 2 : ℝ) ^ (1 / 4 : ℝ)

/-- `phi = (c0 + c1) / 2`. -/
noncomputable def phi : ℝ := (c0 + c1) / 2

/-- `kappa = (c0 - c1) / (c0 + c1)`. -/
noncomputable def kappa : ℝ := (c0 - c1) / (c0 + c1)

/-- `chi_xi(x) = (-1)^(sum_(i in xi) parity(T^i x))`. -/
def chi (xi : Finset ℕ) (x : ℕ) : ℝ :=
  (-1) ^ (∑ i ∈ xi, collatzT^[i] x % 2)

/-- `a_hat(xi) = sum_x a(x) chi_xi(x)`, over the positive integers. -/
noncomputable def walsh (a : ℕ+ → ℝ) (xi : Finset ℕ) : ℝ :=
  ∑' x : ℕ+, a x * chi xi x

/-- The size band `B_H = [2^H, 2^(H+1))`. -/
def sizeBand (H : ℕ) : Set ℕ :=
  {x | 2 ^ H ≤ x ∧ x < 2 ^ (H + 1)}

/-- "For any nonnegative a on the positive integers with finite total
mass, sum_x a(x)lambda_t(x)^(1/4) = phi^t sum_(xi subset [0,t))
kappa^|xi| a_hat(xi)". -/
def productIdentity : Prop :=
  ∀ a : ℕ+ → ℝ, (∀ x, 0 ≤ a x) → Summable a → ∀ t : ℕ,
    ∑' x : ℕ+, a x * lam t x ^ (1 / 4 : ℝ) =
      phi ^ t * ∑ xi ∈ (Finset.range t).powerset, kappa ^ xi.card * walsh a xi

/-- "If a is supported on B_H, H>=1, then (Ga)_hat(xi) = phi^H
sum_(eta subset [0,H)) kappa^|eta| a_hat(eta union (xi+H))". -/
def windowRecursion : Prop :=
  ∀ a : ℕ+ → ℝ, (∀ x, 0 ≤ a x) → Summable a → ∀ H : ℕ, 1 ≤ H →
    (∀ x : ℕ+, (x : ℕ) ∉ sizeBand H → a x = 0) → ∀ xi : Finset ℕ,
      walsh (opG a) xi =
        phi ^ H * ∑ eta ∈ (Finset.range H).powerset,
          kappa ^ eta.card * walsh a (eta ∪ xi.image (· + H))

/-- The full claim: the finite Walsh product identity and the shifted
size-window recursion. -/
def statement : Prop :=
  productIdentity ∧ windowRecursion

end Collatz.L8972
