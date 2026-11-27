/-
Collatz/SpinePotential/L11956_UniformBandMomentConsumer/Statement.lean --
the statement of claim L11956 (uniform band-moment consumer).

Wiki claim: wiki/theory/spine_potential/L11956_uniform_band_moment_consumer.
Statement field: For the positive shortcut Collatz map, put
B_K=[2^K,2^(K+1)), lambda_t(E)=3^o_t(E)/2^t and
u_t(K)=2^(-K)sum_(E in B_K)lambda_t(E)^q. Fix q>0. If u_t(K)<=U<infinity
for all K,t>=0, every orbit repeats, and its first repetition index and
largest value are at most C_(q,U) E^(6(1+q)/(5q)). In particular L529
follows. Moreover, L529 is equivalent to sup_t u_t(K)<infinity for each
fixed K; this equivalence supplies no bound uniform in K.

Rendering notes:

* The map is `collatzT` (the shortcut map T, on ℕ); "orbit of E" is
  `collatzT^[t] E`, and E ranges over positive integers `1 ≤ E`.
  `o_t(E)` is `oddCount E t`, the number of odd states among
  `T^i(E)`, `i < t` (the odd steps among the first `t` steps).
* `B_K` is `band K = Finset.Ico (2 ^ K) (2 ^ (K + 1))`;
  `lambda_t(E)` is `lam E t` in ℝ; `u_t(K)` is `u q t K`, with the real
  power `lam E t ^ q` (`Real.rpow`, `q : ℝ`) and the factor `2^(-K)`
  written `(2 ^ K)⁻¹`.
* "Fix q>0" is the leading `∀ q : ℝ, 0 < q`; "U < infinity" is
  `U : ℝ`. The hypothesis `u_t(K) <= U for all K, t >= 0` is
  `UniformBound q U`. The constant `C_(q,U)` is the existential
  `∃ C, 0 < C` placed after `q` and `U` and before the hypothesis and
  before `E`, so it depends on `q` and `U` only (and not on `E`, `K`
  or `t`).
* "every orbit repeats" is `∃ i j, i < j ∧ T^i(E) = T^j(E)` for every
  `1 ≤ E`; "its first repetition index" is the least `j` for which some
  `i < j` has `T^i(E) = T^j(E)` (`FirstRepetition E j`), and the card
  asserts that this `j` is at most `C E^(6(1+q)/(5q))`; "its largest
  value" is the bound `T^t(E) <= C E^(6(1+q)/(5q))` for every `t`
  (the orbit being eventually periodic, its set of values has a
  maximum, and the bound on every value is the bound on the maximum).
  The exponent is a real power: `(E : ℝ) ^ (6 * (1 + q) / (5 * q))`.
* "In particular L529 follows" is the conjunct `L529.statement`
  (imported from claim L529's statement module) under the same
  hypothesis `UniformBound q U`.
* "L529 is equivalent to sup_t u_t(K) < infinity for each fixed K" is
  `L529.statement ↔ ∀ K, ∃ M, ∀ t, u q t K ≤ M`, for the fixed `q > 0`
  (`sup_t u_t(K) < ∞` is boundedness above of the real sequence
  `t ↦ u_t(K)`, the terms being nonnegative). The closing remark "this
  equivalence supplies no bound uniform in K" is a remark about the
  scope of the equivalence, not a further assertion: the right-hand
  side bounds `M` depend on `K` (`∀ K, ∃ M`), and the formal statement
  asserts no bound `M` independent of `K`.
-/
import Collatz.Core
import Collatz.SpinePotential.L529_NoDivergentOrbit.Statement
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Collatz.L11956

/-- `o_t(E)`: the number of odd states among the first `t` states
`T^i(E)`, `i < t`, of the shortcut orbit of `E`. -/
def oddCount (E t : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] E % 2 = 1).card

/-- `lambda_t(E) = 3^{o_t(E)} / 2^t`. -/
noncomputable def lam (E t : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount E t / 2 ^ t

/-- The band `B_K = [2^K, 2^(K+1))`. -/
def band (K : ℕ) : Finset ℕ :=
  Finset.Ico (2 ^ K) (2 ^ (K + 1))

/-- `u_t(K) = 2^(-K) sum_{E in B_K} lambda_t(E)^q`. -/
noncomputable def u (q : ℝ) (t K : ℕ) : ℝ :=
  ((2 : ℝ) ^ K)⁻¹ * ∑ E ∈ band K, lam E t ^ q

/-- The hypothesis `u_t(K) <= U` for all `K, t >= 0`. -/
def UniformBound (q U : ℝ) : Prop :=
  ∀ K t : ℕ, u q t K ≤ U

/-- `j` is the first repetition index of the orbit of `E`: the least
`j` such that `T^j(E) = T^i(E)` for some `i < j`. -/
def FirstRepetition (E j : ℕ) : Prop :=
  (∃ i, i < j ∧ collatzT^[i] E = collatzT^[j] E) ∧
    ∀ j' < j, ∀ i, i < j' → collatzT^[i] E ≠ collatzT^[j'] E

/-- **L11956 (uniform band-moment consumer).** For each `q > 0` and
`U` there is a constant `C > 0` such that, if `u_t(K) <= U` for all
`K, t`, then every orbit of a positive integer `E` repeats, with first
repetition index and every value at most `C E^(6(1+q)/(5q))`, and L529
follows; and L529 is equivalent to `sup_t u_t(K) < ∞` for each fixed
`K`. -/
def statement : Prop :=
  ∀ q : ℝ, 0 < q →
    (∀ U : ℝ, ∃ C : ℝ, 0 < C ∧ (UniformBound q U →
      (∀ E : ℕ, 1 ≤ E →
        (∃ i j, i < j ∧ collatzT^[i] E = collatzT^[j] E) ∧
        ∃ j, FirstRepetition E j ∧
          (j : ℝ) ≤ C * (E : ℝ) ^ (6 * (1 + q) / (5 * q)) ∧
          ∀ t, (collatzT^[t] E : ℝ) ≤ C * (E : ℝ) ^ (6 * (1 + q) / (5 * q))) ∧
      L529.statement)) ∧
    (L529.statement ↔ ∀ K : ℕ, ∃ M : ℝ, ∀ t : ℕ, u q t K ≤ M)

end Collatz.L11956
