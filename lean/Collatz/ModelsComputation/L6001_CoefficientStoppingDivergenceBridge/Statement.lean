/-
Collatz/ModelsComputation/L6001_CoefficientStoppingDivergenceBridge/Statement.lean -- the
statement of claim L6001 (coefficient stopping divergence bridge).

Wiki claim: wiki/theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge.
Statement field: For shortcut T, put A_t(m)=#{0<=j<t:T^j(m) odd} and
 chi(m)=min{t>=1:3^A_t(m)<2^t}, with infinity if this set is empty.
 No positive T-orbit tends to infinity if and only if chi(m)<infinity
 for every positive integer m. More precisely, every divergent orbit
 has a suffix all of whose nonempty coefficient prefixes exceed one,
 and an integer with chi(m)=infinity has a divergent orbit.

Rendering notes:

* `T` is the corpus shortcut map `collatzT` on `ℕ`; `T^j(m)` is
  `collatzT^[j] m`, and "odd" is `% 2 = 1`. `A_t(m)` is `oddCount m t`,
  the card of the filter of `Finset.range t`.
* `chi(m)` is `chi m : ℕ∞`, the infimum of the naturals `t` with
  `1 ≤ t` and `3 ^ A_t(m) < 2 ^ t` (compared in `ℕ`): a nonempty set of
  naturals attains its infimum, which is then its minimum, and the
  infimum of the empty set is `⊤`, the prose's infinity.
  `chi(m) < infinity` is `chi m < ⊤`.
* "The T-orbit of m tends to infinity" and "m has a divergent orbit" are
  both `Diverges m`: `Filter.Tendsto (fun n => collatzT^[n] m) atTop atTop`.
  A positive T-orbit is the orbit of a positive integer `m`, `0 < m`.
* The coefficient of the length-`t` prefix of the orbit of `y` is the
  real number `coeff y t = 3 ^ A_t(y) / 2 ^ t`. "Every divergent orbit
  has a suffix all of whose nonempty coefficient prefixes exceed one" is
  `divergentSuffix`: for a divergent orbit of `m` there is a time `u`
  such that the orbit suffix starting at the integer `T^u(m)` has
  `1 < coeff (T^u(m)) t` for every `t ≥ 1`.
* The two "more precisely" parts are stated for every `m : ℕ`, without
  a positivity hypothesis (at `m = 0` the orbit is constant and
  `chi 0 = 1`, so they hold there as well); the equivalence quantifies
  over positive `m` on both sides, as the prose does.
-/
import Collatz.Core
import Mathlib.Data.ENat.Lattice
import Mathlib.Basic.Real.Basic
import Mathlib.Order.Filter.AtTopBot.Basic

namespace Collatz.L6001

open Filter

/-- `A_t(m) = #{0 <= j < t : T^j(m) odd}`. -/
def oddCount (m t : ℕ) : ℕ :=
  ((Finset.range t).filter (fun j => collatzT^[j] m % 2 = 1)).card

/-- `chi(m) = min{t >= 1 : 3^A_t(m) < 2^t}`, with infinity (`⊤`) if this set
is empty. -/
noncomputable def chi (m : ℕ) : ℕ∞ :=
  ⨅ (t : ℕ) (_ : 1 ≤ t ∧ 3 ^ oddCount m t < 2 ^ t), (t : ℕ∞)

/-- The T-orbit of `m` tends to infinity. -/
def Diverges (m : ℕ) : Prop :=
  Tendsto (fun n => collatzT^[n] m) atTop atTop

/-- The coefficient `3^A_t(y) / 2^t` of the length-`t` prefix of the orbit
of `y`. -/
noncomputable def coeff (y t : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount y t / 2 ^ t

/-- "No positive T-orbit tends to infinity if and only if chi(m)<infinity
for every positive integer m". -/
def bridge : Prop :=
  (∀ m : ℕ, 0 < m → ¬ Diverges m) ↔ ∀ m : ℕ, 0 < m → chi m < ⊤

/-- "every divergent orbit has a suffix all of whose nonempty coefficient
prefixes exceed one". -/
def divergentSuffix : Prop :=
  ∀ m : ℕ, Diverges m → ∃ u : ℕ, ∀ t : ℕ, 1 ≤ t → 1 < coeff (collatzT^[u] m) t

/-- "an integer with chi(m)=infinity has a divergent orbit". -/
def infiniteChiDiverges : Prop :=
  ∀ m : ℕ, chi m = ⊤ → Diverges m

/-- The full claim: the equivalence and its two precise halves. -/
def statement : Prop :=
  bridge ∧ divergentSuffix ∧ infiniteChiDiverges

end Collatz.L6001
