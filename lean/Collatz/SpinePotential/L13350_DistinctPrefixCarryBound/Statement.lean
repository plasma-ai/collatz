/-
Collatz/SpinePotential/L13350_DistinctPrefixCarryBound/Statement.lean -- the
statement of claim L13350 (distinct prefix carry bound).

Wiki claim: wiki/theory/spine_potential/L13350_distinct_prefix_carry_bound.
Statement field: For the positive shortcut map T(x)=x/2 for even x and
(3x+1)/2 for odd x on the positive integers, and m>=1, put x_j=T^j(m),
let o_t(m) be the number of odd states among x_0,...,x_(t-1),
lambda_t(m)=3^o_t(m)/2^t and E_t(m)=product_(j<t, x_j odd)(1+1/(3x_j)).
Then x_t=m lambda_t(m)E_t(m) for every t>=0. If x_0,...,x_t are
distinct, then E_t(m)^6<=6(t+1), and hence
x_t<=m lambda_t(m)[6(t+1)]^(1/6). No bound is asserted for a prefix
that repeats.

Rendering notes:

* The map is the corpus shortcut map `collatzT` on ℕ, and
  `x_j = T^j(m)` is `orbit m j = collatzT^[j] m`; the positive
  integers enter through the hypothesis `1 ≤ m` (T maps positive
  integers to positive integers).
* `o_t(m)` is `oddCount m t`, the number of `j < t` with `x_j` odd;
  `lambda_t(m)` is `coeffLambda m t` and `E_t(m)` is `carry m t`, the
  product over the `j < t` with `x_j` odd. Both are real-valued, and
  the identity and bounds are read in ℝ.
* "x_0,...,x_t are distinct" is: for `i, j ≤ t`, `x_i = x_j` forces
  `i = j`.
* `[6(t+1)]^(1/6)` is the real power `(6 * (t + 1)) ^ ((1 : ℝ) / 6)`.
* "No bound is asserted for a prefix that repeats" is a scope remark:
  the bounds carry the distinctness hypothesis and nothing is stated
  without it.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Collatz.Core

namespace Collatz.L13350

/-- `x_j = T^j(m)`, the shortcut orbit of `m`. -/
def orbit (m j : ℕ) : ℕ :=
  collatzT^[j] m

/-- `o_t(m)`, the number of odd states among `x_0, …, x_(t-1)`. -/
def oddCount (m t : ℕ) : ℕ :=
  ((Finset.range t).filter (fun j => orbit m j % 2 = 1)).card

/-- `lambda_t(m) = 3^(o_t(m)) / 2^t`. -/
noncomputable def coeffLambda (m t : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount m t / 2 ^ t

/-- `E_t(m) = ∏_(j<t, x_j odd) (1 + 1/(3 x_j))`, the odd-step carry
factor. -/
noncomputable def carry (m t : ℕ) : ℝ :=
  ∏ j ∈ (Finset.range t).filter (fun j => orbit m j % 2 = 1),
    (1 + 1 / (3 * (orbit m j : ℝ)))

/-- The exact carry identity `x_t = m lambda_t(m) E_t(m)` for every
`t ≥ 0`. -/
def carryIdentity : Prop :=
  ∀ m : ℕ, 1 ≤ m → ∀ t : ℕ,
    (orbit m t : ℝ) = m * coeffLambda m t * carry m t

/-- On a distinct prefix `x_0, …, x_t`: `E_t(m)^6 ≤ 6(t+1)` and
`x_t ≤ m lambda_t(m) [6(t+1)]^(1/6)`. -/
def distinctPrefixBound : Prop :=
  ∀ m : ℕ, 1 ≤ m → ∀ t : ℕ,
    (∀ i j : ℕ, i ≤ t → j ≤ t → orbit m i = orbit m j → i = j) →
    carry m t ^ 6 ≤ 6 * ((t : ℝ) + 1) ∧
      (orbit m t : ℝ) ≤ m * coeffLambda m t * (6 * ((t : ℝ) + 1)) ^ ((1 : ℝ) / 6)

/-- The full claim: the exact carry identity and the distinct-prefix
carry bound with its consequence for `x_t`. -/
def statement : Prop :=
  carryIdentity ∧ distinctPrefixBound

end Collatz.L13350
