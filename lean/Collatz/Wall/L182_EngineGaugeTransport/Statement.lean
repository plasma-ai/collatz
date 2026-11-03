/-
Collatz/Wall/L182_EngineGaugeTransport/Statement.lean -- the statement
of claim L182 (engine gauge transport).

Wiki claim: wiki/theory/wall/wallk/L182_engine_gauge_transport.
Statement field: Setting as in L144: for k >= 2 and eps in {+1, -1},
E_k(eps) is the level-k one-step ancestry engine on unit labels
a mod 3^k (counting format reading backward 3n+eps ancestry of the
charter map C; the shared tools package fixes the map definitions;
E-edge a -> 2a, O-edge from a iff a == 2 eps (mod 3) with unit
determined class c = (2a - eps)/3 mod 3^(k-1), lift trio
{c + t 3^(k-1)}), and rho*(k, eps) is the optimal rate of the
adversarial min-system. Let nu(a) = -a mod 3^k. Then:
(i) GAUGE ON TABLES: nu is an involution of the units carrying
the eps-tables onto the (-eps)-tables -- nu(2a) = 2 nu(a); a is
eps-live iff nu(a) is (-eps)-live; the determined class
transports by negation (c' == -c mod 3^(k-1)); and nu maps the
lift trio of a onto the lift trio of nu(a) as a set, acting on
canonical lift indices (lifts of the reduced class listed as
c + t 3^(k-1), t = 0, 1, 2) by t -> 2 - t, so t = 1 is the
unique nu-fixed lift index.
(ii) EXACT SIGN-BLINDNESS OF THE ONE-STEP RATE: for every rho, a
positive u is feasible for E_k(eps) at rate rho iff u o nu is
feasible for E_k(-eps) at rate rho. Hence
rho*(k, +1) = rho*(k, -1) exactly for every k >= 2, and the
certified one-step counting exponent gamma_k = log2 rho*(k) is a
sign-free quantity [map: counting format on unit labels mod 3^k,
backward 3n+eps ancestry of the charter map C; no integer orbits
are read]

Rendering notes:

* Labels are integers `a : ℤ` in the canonical range `[0, 3^k)`; a
  unit label is `IsUnitLabel k a` (`0 ≤ a < 3^k`, `3 ∤ a`). The
  sign `ε : ℤ` ranges over `ε = 1 ∨ ε = -1`. The engine is rendered
  by its congruence tables exactly as the statement field lists them;
  the map C itself is not read (the bracket "no integer orbits are
  read").
* The E-edge target `2a mod 3^k` is `eMap k a`, and
  `nu(a) = -a mod 3^k` is `nu k a`; both use the nonnegative
  remainder `%` of ℤ, so they return canonical labels. "nu(2a) =
  2 nu(a)" is `nu k (eMap k a) = eMap k (nu k a)`.
* The determined class `c = (2a - eps)/3 mod 3^(k-1)` is
  `detClass k ε a`, the canonical remainder in `[0, 3^(k-1))` (the
  "reduced class"); the division is exact on the labels where the
  class is read (`a ≡ 2 eps (mod 3)`). "a is eps-live" (a has an
  O-edge) is `IsLive k ε a`: `a ≡ 2ε [ZMOD 3]` and `3 ∤ detClass k ε a`.
  The class negation "c' == -c mod 3^(k-1)" is stated at every unit
  label with `a ≡ 2ε (mod 3)`, where the class is defined.
* Canonical lift indexing: `lift k ε a t = detClass k ε a + t 3^(k-1)`
  for `t = 0, 1, 2`, and the lift trio `liftTrio k ε a` is the set of
  these three. "nu maps the lift trio of a onto the lift trio of
  nu(a) as a set" is the set image `nu k '' liftTrio k ε a =
  liftTrio k (-ε) (nu k a)` at every eps-live unit `a`; the index
  action is `nu k (lift k ε a t) = lift k (-ε) (nu k a) (2 - t)` for
  `t < 3` (ℕ subtraction, exact there), and "t = 1 is the unique
  nu-fixed lift index" is that `t ↦ 2 - t` fixes exactly `t = 1`
  among `t < 3`.
* "nu is an involution of the units" is: `nu` maps unit labels to
  unit labels and `nu (nu a) = a` on them.
* The adversarial min-system: for `u : ℤ → ℝ` (read on unit labels),
  `Feasible k ε ρ u` says `u > 0` at every unit label and
  `u(2a) + [a eps-live] min over the lift trio of u ≥ ρ u(a)` at
  every unit label, the inequality of L144's rate definition; the
  bracket `[a live]` is the `if`, and the trio minimum `trioMin` is
  the minimum of the three lift values. `u o nu` is `u ∘ nu k`.
* "the optimal rate" rho*(k, eps) is `rhoStar k ε`, the supremum
  (`sSup`) of the feasible-rate set `feasibleRates k ε`. L144 writes
  max; attainment is not asserted, and the proof needs none:
  part (ii) also states that the two feasible-rate sets are equal,
  so their optima agree under either reading.
* `gamma_k = log2 rho*(k)` is `gammaK k ε = Real.logb 2 (rhoStar k ε)`;
  "sign-free" is `gammaK k 1 = gammaK k (-1)`.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Data.Int.ModEq

namespace Collatz.L182

/-- A unit label at level `k`: a canonical residue `0 ≤ a < 3^k`
prime to 3. -/
def IsUnitLabel (k : ℕ) (a : ℤ) : Prop :=
  0 ≤ a ∧ a < 3 ^ k ∧ ¬ (3 : ℤ) ∣ a

/-- The E-edge target `2a mod 3^k`. -/
def eMap (k : ℕ) (a : ℤ) : ℤ :=
  (2 * a) % 3 ^ k

/-- The negation gauge `nu(a) = -a mod 3^k`. -/
def nu (k : ℕ) (a : ℤ) : ℤ :=
  (-a) % 3 ^ k

/-- The determined class `c = (2a - eps)/3 mod 3^(k-1)`, as the
canonical (reduced) representative in `[0, 3^(k-1))`. -/
def detClass (k : ℕ) (ε a : ℤ) : ℤ :=
  ((2 * a - ε) / 3) % 3 ^ (k - 1)

/-- `a` is eps-live (has an O-edge): `a ≡ 2 eps (mod 3)` and the
determined class is a unit. -/
def IsLive (k : ℕ) (ε a : ℤ) : Prop :=
  a ≡ 2 * ε [ZMOD 3] ∧ ¬ (3 : ℤ) ∣ detClass k ε a

/-- The canonical `t`-lift `c + t 3^(k-1)` of the reduced determined
class. -/
def lift (k : ℕ) (ε a : ℤ) (t : ℕ) : ℤ :=
  detClass k ε a + t * 3 ^ (k - 1)

/-- The lift trio `{c + t 3^(k-1) : t = 0, 1, 2}`. -/
def liftTrio (k : ℕ) (ε a : ℤ) : Set ℤ :=
  {x | ∃ t : ℕ, t < 3 ∧ x = lift k ε a t}

/-- The minimum of `u` over the lift trio. -/
def trioMin (k : ℕ) (ε : ℤ) (u : ℤ → ℝ) (a : ℤ) : ℝ :=
  min (u (lift k ε a 0)) (min (u (lift k ε a 1)) (u (lift k ε a 2)))

open Classical in
/-- `u` is feasible for `E_k(eps)` at rate `rho`: positive at every
unit label, and `u(2a) + [a eps-live] min over the lift trio of u
≥ rho u(a)` at every unit label. -/
def Feasible (k : ℕ) (ε : ℤ) (ρ : ℝ) (u : ℤ → ℝ) : Prop :=
  (∀ a : ℤ, IsUnitLabel k a → 0 < u a) ∧
    ∀ a : ℤ, IsUnitLabel k a →
      ρ * u a ≤ u (eMap k a) + (if IsLive k ε a then trioMin k ε u a else 0)

/-- The feasible-rate set of `E_k(eps)`. -/
def feasibleRates (k : ℕ) (ε : ℤ) : Set ℝ :=
  {ρ | ∃ u : ℤ → ℝ, Feasible k ε ρ u}

/-- The optimal rate `rho*(k, eps)` of the adversarial min-system. -/
noncomputable def rhoStar (k : ℕ) (ε : ℤ) : ℝ :=
  sSup (feasibleRates k ε)

/-- The certified one-step counting exponent `gamma_k = log2 rho*`. -/
noncomputable def gammaK (k : ℕ) (ε : ℤ) : ℝ :=
  Real.logb 2 (rhoStar k ε)

/-- (i) GAUGE ON TABLES: for `k ≥ 2` and `eps = ±1`, `nu` is an
involution of the units; `nu(2a) = 2 nu(a)`; `a` is eps-live iff
`nu(a)` is (-eps)-live; the determined class negates
(`c' ≡ -c mod 3^(k-1)`); `nu` maps the lift trio of `a` onto that of
`nu(a)` as a set, acting on canonical lift indices by `t ↦ 2 - t`;
and `t = 1` is the unique fixed lift index. -/
def gaugeOnTables : Prop :=
  ∀ k : ℕ, 2 ≤ k → ∀ ε : ℤ, (ε = 1 ∨ ε = -1) →
    (∀ a : ℤ, IsUnitLabel k a → IsUnitLabel k (nu k a) ∧ nu k (nu k a) = a) ∧
    (∀ a : ℤ, IsUnitLabel k a → nu k (eMap k a) = eMap k (nu k a)) ∧
    (∀ a : ℤ, IsUnitLabel k a → (IsLive k ε a ↔ IsLive k (-ε) (nu k a))) ∧
    (∀ a : ℤ, IsUnitLabel k a → a ≡ 2 * ε [ZMOD 3] →
      detClass k (-ε) (nu k a) ≡ -detClass k ε a [ZMOD 3 ^ (k - 1)]) ∧
    (∀ a : ℤ, IsUnitLabel k a → IsLive k ε a →
      nu k '' liftTrio k ε a = liftTrio k (-ε) (nu k a)) ∧
    (∀ a : ℤ, IsUnitLabel k a → IsLive k ε a → ∀ t : ℕ, t < 3 →
      nu k (lift k ε a t) = lift k (-ε) (nu k a) (2 - t)) ∧
    (∀ t : ℕ, t < 3 → (2 - t = t ↔ t = 1))

/-- (ii) EXACT SIGN-BLINDNESS OF THE ONE-STEP RATE: for every `rho`,
`u` is feasible for `E_k(eps)` at rate `rho` iff `u ∘ nu` is feasible
for `E_k(-eps)` at rate `rho`; hence the feasible-rate sets of the
two signs coincide, `rho*(k, +1) = rho*(k, -1)`, and
`gamma_k = log2 rho*(k)` is sign-free, for every `k ≥ 2`. -/
def signBlindRate : Prop :=
  (∀ k : ℕ, 2 ≤ k → ∀ ε : ℤ, (ε = 1 ∨ ε = -1) → ∀ ρ : ℝ, ∀ u : ℤ → ℝ,
    (Feasible k ε ρ u ↔ Feasible k (-ε) ρ (u ∘ nu k))) ∧
  (∀ k : ℕ, 2 ≤ k →
    feasibleRates k 1 = feasibleRates k (-1) ∧
    rhoStar k 1 = rhoStar k (-1) ∧
    gammaK k 1 = gammaK k (-1))

/-- The full claim: the gauge on tables and the exact sign-blindness
of the one-step rate. -/
def statement : Prop :=
  gaugeOnTables ∧ signBlindRate

end Collatz.L182
