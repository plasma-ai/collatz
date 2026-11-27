/-
Collatz/G2Divergence/L4676_CompletedCarryExcess/Statement.lean -- the
statement of claim L4676 (completed carry coordinates on divergent
integer orbits).

Wiki claim: wiki/theory/g2_divergence/L4676_completed_carry_excess.
Statement field: For the positive shortcut map T, put P_n(t)=3^O_n(t)/2^t and
 L_n(t)=(T^t(n)+1)/P_n(t). The extended limit Lambda(n)=lim L_n(t)
 is finite exactly when the positive integer orbit of n diverges to
 infinity. In that case P_n(t) tends to infinity. For two divergent
 originals n,m, any a0>0, a_t=a0*P_m(t)/P_n(t), and
 b_t=T^t(m)+1-a_t*(T^t(n)+1), put C=Lambda(m)-a0*Lambda(n).
 Then b_t tends to minus infinity if C<0, and to plus infinity if C>0.
 If C=0, b_t=P_m(t)*(a0*R_n(t)-R_m(t)), where R=Lambda-L.
 Thus bounded carry on a cofinal sequence forces C=0, but this
 identity supplies neither a bounded carry rate nor a return-gap bound.
 The finite excess H(x)=Lambda(x)-(x+1) satisfies H(Tx)=3H(x)/2
 for odd x and H(Tx)=(H(x)-1)/2 for even x, and
 b_t=C*P_m(t)+a_t*H(T^t(n))-H(T^t(m)).

Rendering notes:

* `T` is the corpus shortcut map `collatzT`, iterated as `collatzT^[t]`;
  "positive" integers are `n : ℕ` with `1 ≤ n`, and every part is
  quantified over positive originals.
* `O_n(t)` is `oddCount n t`, the number of odd states among
  `T^0(n), ..., T^(t-1)(n)`; `P n t`, `L n t` are `P_n(t)`, `L_n(t)`
  as reals (so `P n t = 3 ^ oddCount n t / 2 ^ t`).
* The extended limit `Lambda(n)` is `Lam n : ENNReal`, the supremum of
  the increasing sequence `L n t`; that it is the limit of `L n t` in
  the order topology of `[0, ∞]` is the first conjunct
  (`limitPart`). "Finite" is `Lam n ≠ ⊤`. Where the card uses
  `Lambda(n)` as a number (the constant `C`, the remainders `R`, the
  excess `H`) it is `lam n = (Lam n).toReal`, which is the value of
  `Lambda(n)` exactly where `Lam n ≠ ⊤`; every such use below is
  under a hypothesis that forces `Lam n ≠ ⊤` (divergence, or
  `Lam x ≠ ⊤` itself in the excess recursion).
* "The positive integer orbit of n diverges to infinity" is `Diverges
  n`: `T^t(n) → ∞` along `ℕ`. "P_n(t) tends to infinity" and the
  limits of `b_t` are `Filter.Tendsto` along `atTop` to `atTop` or
  `atBot` in `ℝ`.
* `a0` is a real number with `0 < a0`. `a_t`, `b_t`, `C` are
  `carryA a0 n m t`, `carryB a0 n m t`, `carryC a0 n m`; `R_n(t)` is
  `R n t = lam n - L n t`; `H(x)` is `excess x = lam x - (x + 1)`.
* "bounded carry on a cofinal sequence forces C=0": a cofinal
  sequence is a set of times unbounded in `ℕ`, and the hypothesis is
  `∃ B, ∃ᶠ t in atTop, |b_t| ≤ B` (equivalent to a bounded subsequence
  along strictly increasing times). The clause "but this identity
  supplies neither a bounded carry rate nor a return-gap bound" is a
  remark about what the identity does not give; it states no
  mathematical assertion and has no formal counterpart.
* The excess recursion is stated for positive `x` with `Lam x ≠ ⊤`
  (the finiteness under which `H(x)` is a number); odd and even `x`
  are `x % 2 = 1` and `x % 2 = 0`.
-/
import Collatz.Core
import Mathlib.Order.Filter.AtTopBot.Basic
import Mathlib.Topology.Instances.ENNReal.Lemmas
import Mathlib.Data.Finset.Card

namespace Collatz.L4676

open Filter Topology

/-- `O_n(t)`: the number of odd states among `T^0(n), ..., T^(t-1)(n)`. -/
def oddCount (n t : ℕ) : ℕ :=
  ((Finset.range t).filter (fun s => collatzT^[s] n % 2 = 1)).card

/-- `P_n(t) = 3^O_n(t) / 2^t`. -/
noncomputable def P (n t : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount n t / 2 ^ t

/-- `L_n(t) = (T^t(n) + 1) / P_n(t)`. -/
noncomputable def L (n t : ℕ) : ℝ :=
  ((collatzT^[t] n : ℕ) + 1 : ℝ) / P n t

/-- The extended limit `Lambda(n) = lim L_n(t)` of the increasing
sequence `L_n`, as the supremum in `[0, ∞]`. -/
noncomputable def Lam (n : ℕ) : ENNReal :=
  ⨆ t, ENNReal.ofReal (L n t)

/-- `Lambda(n)` as a real number (its value where `Lam n ≠ ⊤`). -/
noncomputable def lam (n : ℕ) : ℝ :=
  (Lam n).toReal

/-- "The positive integer orbit of n diverges to infinity". -/
def Diverges (n : ℕ) : Prop :=
  Tendsto (fun t => collatzT^[t] n) atTop atTop

/-- `R_n(t) = Lambda(n) - L_n(t)`. -/
noncomputable def R (n t : ℕ) : ℝ :=
  lam n - L n t

/-- The finite excess `H(x) = Lambda(x) - (x + 1)`. -/
noncomputable def excess (x : ℕ) : ℝ :=
  lam x - ((x : ℝ) + 1)

/-- `a_t = a0 * P_m(t) / P_n(t)`. -/
noncomputable def carryA (a0 : ℝ) (n m t : ℕ) : ℝ :=
  a0 * P m t / P n t

/-- `b_t = T^t(m) + 1 - a_t * (T^t(n) + 1)`. -/
noncomputable def carryB (a0 : ℝ) (n m t : ℕ) : ℝ :=
  ((collatzT^[t] m : ℕ) + 1 : ℝ) - carryA a0 n m t * ((collatzT^[t] n : ℕ) + 1)

/-- `C = Lambda(m) - a0 * Lambda(n)`. -/
noncomputable def carryC (a0 : ℝ) (n m : ℕ) : ℝ :=
  lam m - a0 * lam n

/-- "The extended limit Lambda(n)=lim L_n(t)": `L_n(t)` tends to
`Lam n` in `[0, ∞]`. -/
def limitPart : Prop :=
  ∀ n : ℕ, 1 ≤ n → Tendsto (fun t => ENNReal.ofReal (L n t)) atTop (𝓝 (Lam n))

/-- "Lambda(n) is finite exactly when the positive integer orbit of n
diverges to infinity." -/
def finitePart : Prop :=
  ∀ n : ℕ, 1 ≤ n → (Lam n ≠ ⊤ ↔ Diverges n)

/-- "In that case P_n(t) tends to infinity." -/
def multiplierPart : Prop :=
  ∀ n : ℕ, 1 ≤ n → Diverges n → Tendsto (P n) atTop atTop

/-- The two-source comparison for divergent originals `n, m` and
`a0 > 0`: `b_t → -∞` if `C < 0`, `b_t → +∞` if `C > 0`, the identity
for `C = 0`, bounded carry on a cofinal sequence forces `C = 0`, and
the excess form of `b_t`. -/
def carryPart : Prop :=
  ∀ n m : ℕ, 1 ≤ n → 1 ≤ m → Diverges n → Diverges m → ∀ a0 : ℝ, 0 < a0 →
    (carryC a0 n m < 0 → Tendsto (carryB a0 n m) atTop atBot) ∧
    (0 < carryC a0 n m → Tendsto (carryB a0 n m) atTop atTop) ∧
    (carryC a0 n m = 0 →
      ∀ t, carryB a0 n m t = P m t * (a0 * R n t - R m t)) ∧
    ((∃ B : ℝ, ∃ᶠ t in atTop, |carryB a0 n m t| ≤ B) → carryC a0 n m = 0) ∧
    (∀ t, carryB a0 n m t = carryC a0 n m * P m t
      + carryA a0 n m t * excess (collatzT^[t] n) - excess (collatzT^[t] m))

/-- "The finite excess H(x)=Lambda(x)-(x+1) satisfies H(Tx)=3H(x)/2
for odd x and H(Tx)=(H(x)-1)/2 for even x." -/
def excessPart : Prop :=
  ∀ x : ℕ, 1 ≤ x → Lam x ≠ ⊤ →
    (x % 2 = 1 → excess (collatzT x) = 3 * excess x / 2) ∧
    (x % 2 = 0 → excess (collatzT x) = (excess x - 1) / 2)

/-- The full claim: the extended limit, the finiteness criterion, the
divergence of the multiplier, the two-source carry comparison, and the
excess recursion. -/
def statement : Prop :=
  limitPart ∧ finitePart ∧ multiplierPart ∧ carryPart ∧ excessPart

end Collatz.L4676
