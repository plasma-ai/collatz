/-
Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Constants.lean
-- closed arithmetic constants for claim L715.

Wiki claim: collatz/theory/g2_divergence/L715_explicit_positive_density_log_time.
The fixed rational coefficient c and natural threshold X0 are named by
`densityConstant` and `cutoff`. The Section8/ConstantsBridge.lean equations
connect these arithmetic recipes to the adapted source proof.
-/
import Mathlib.Data.Nat.Log
import Mathlib.Data.Nat.NthRoot.Defs
import Mathlib.Data.Rat.Defs
import Mathlib.Logic.Function.Iterate

/-!
# Fixed constants for explicit positive-density logarithmic-time convergence

Adapted from Lech Mazur's Apache-2.0 formalization, corrected release
`0aef8b0cfaaf6959500063472f2e328c60df8d54`. The source mapping and retained
notices accompany this claim. These are the unit-seed Section 8 constants.

Only arithmetic recipes appear here. No chosen orbit, analytic theorem packet,
or proof of the count bound is needed to name the coefficient and cutoff.
`Section8/ConstantsBridge.lean` proves correspondence to the adapted proof.
The closed naturals are enormous: reason through symbolic equations rather
than evaluating them. The irreducibility boundaries preserve that discipline.
-/

namespace Collatz.L715

/-- Renewal priority `10 * 6409 * 2 ^ (3 * E)`. -/
def renewalPriority (E : ℕ) : ℕ := 10 * 6409 * 2 ^ (3 * E)

/-- Renewal white-stop count determined by `E` and `renewalPriority E`. -/
def renewalWhiteStops (E : ℕ) : ℕ :=
  2 ^ E * (renewalPriority E + 3 * (8192 + 3) + 1) + 1

/-- The next survival bound `q + 10 * base ^ Kcut * (q + 1) ^ 3 + 1 + T`. -/
def survivalNext (base Kcut T q : ℕ) : ℕ :=
  q + 10 * base ^ Kcut * (q + 1) ^ 3 + 1 + T

/-- The survival bound after `R - 1` iterations of `survivalNext`, starting at `T`. -/
def survivalMaxTime (base Kcut T R : ℕ) : ℕ :=
  ((survivalNext base Kcut T)^[R - 1]) T

/-- The survival maximum for `base = 8`, `Kcut = 32768` and renewal parameters at `E`. -/
def renewalPmax (E : ℕ) : ℕ :=
  survivalMaxTime 8 32768 (renewalPriority E) (renewalWhiteStops E)

/-- Case-one threshold `(128 * A * 2 ^ (3 * E)) ^ 2 + 2`. -/
def renewalCase1 (A E : ℕ) : ℕ :=
  (128 * A * 2 ^ (3 * E)) ^ 2 + 2

/-- Case-two point threshold from `renewalCase1 A E` and the squared scale `L ^ 2`. -/
def renewalCase2Point (A L E : ℕ) : ℕ :=
  2 * (renewalCase1 A E + L ^ 2 + 1) + 4

/-- Case-two moment threshold `2 ^ (8192 * A * 2 ^ (3 * E))`. -/
def renewalCase2Moment (A E : ℕ) : ℕ :=
  2 ^ (8192 * A * 2 ^ (3 * E))

/-- The maximum of the case-two point threshold, moment threshold and `2`. -/
def renewalCase2 (A L E : ℕ) : ℕ :=
  max (renewalCase2Point A L E) (max (renewalCase2Moment A E) 2)

/-- Case-three scale threshold from packet projections `Aweight`, `Pmax`, `P` and scale `S0`. -/
def renewalCase3Scale (Aweight Pmax P S0 : ℕ) : ℕ :=
  2 + P + Pmax ^ 10 +
    (8 ^ (4 * Aweight) * (1 + Pmax) ^ 3) ^ 3 + (100 * S0) ^ 2

/-- Outer-bad-index threshold `(2 ^ 38 * A) ^ 2 + 2 ^ 38 * (P + 65)`. -/
def renewalOuterBad (A P : ℕ) : ℕ :=
  (2 ^ 38 * A) ^ 2 + 2 ^ 38 * (P + 65)

/-- The maximum of `1`, the case-three scale threshold and the outer-bad-index threshold. -/
def renewalCase3 (A Aweight Pmax P S0 : ℕ) : ℕ :=
  max 1 (max (renewalCase3Scale Aweight Pmax P S0) (renewalOuterBad A P))

/-- The maximum renewal threshold, using the three case thresholds at fixed weights. -/
def renewalThreshold (E L : ℕ) : ℕ :=
  let Pmax := renewalPmax E
  let P := Pmax + 1
  let S0 := 2 ^ 34 * (Pmax + 1)
  max (renewalCase1 6409 E)
    (max (renewalCase2 6409 L E) (renewalCase3 6409 8192 Pmax P S0))

/-- Primitive coefficient `(32 * 6409 * renewalThreshold E L) ^ 6409`. -/
@[irreducible] def primitiveCoefficientAt (E L : ℕ) : ℕ :=
  (32 * 6409 * renewalThreshold E L) ^ 6409

/-- The primitive coefficient specialized to `E = 2 ^ 170` and `L = 2 ^ 80`. -/
@[irreducible] def primitiveCoefficient : ℕ :=
  primitiveCoefficientAt (2 ^ 170) (2 ^ 80)

/-- Mixing coefficient `2 * (C * 20 ^ 6409) + 2 + 2 ^ 481` from primitive input `C`. -/
@[irreducible] def mixingCoefficientAt (C : ℕ) : ℕ :=
  2 * (C * 20 ^ 6409) + 2 + 2 ^ 481

/-- The mixing coefficient obtained from the fixed `primitiveCoefficient`. -/
@[irreducible] def mixingCoefficient : ℕ :=
  mixingCoefficientAt primitiveCoefficient

/-- The fixed seed-floor parameter `2 ^ 80`. -/
@[irreducible] def densityFloor : ℕ := 2 ^ 80

/-- Core envelope `2 ^ 467 * b * 16 ^ b * (C + 1)`. -/
@[irreducible] def coreEnvelope (b C : ℕ) : ℕ :=
  2 ^ 467 * b * 16 ^ b * (C + 1)

/-- The seed generation `20000 * (Nat.clog 2 (coreEnvelope b C) + 64)`. -/
@[irreducible] def seedGeneration (b C : ℕ) : ℕ :=
  20000 * (Nat.clog 2 (coreEnvelope b C) + 64)

/-- The terminal-start generation from `Nat.clog 2 ((e + 21) * coreEnvelope b C)`. -/
@[irreducible] def terminalStart (b C e : ℕ) : ℕ :=
  20000 * (Nat.clog 2 ((e + 21) * coreEnvelope b C) + 96)

/-- The seed-floor recurrence starting at `b` and adding its integer quotient by `100`. -/
def seedFloor (b : ℕ) : ℕ → ℕ
  | 0 => b
  | n + 1 => seedFloor b n + seedFloor b n / 100

/-- The backward conductor recurrence with initial floor `b` and terminal conductor `k`. -/
def backwardConductor (b k : ℕ) : ℕ → ℕ
  | 0 => k
  | n + 1 => b + 3 * b / 5 + backwardConductor (b + b / 100) k n

/-- The backward conductor at depth `N` with terminal value `seedFloor b N / 4`. -/
@[irreducible] def exactSeedConductor (b N : ℕ) : ℕ :=
  backwardConductor b (seedFloor b N / 4) N

/-- The one-period root bound `4 ^ (2 * b + 1 + 3 ^ q)`. -/
@[irreducible] def onePeriodRootBound (b q : ℕ) : ℕ :=
  4 ^ (2 * b + 1 + 3 ^ q)

/-- The root bound using the exact seed conductor for floor `b` and generation `N`. -/
@[irreducible] def seedRootBound (b N : ℕ) : ℕ :=
  onePeriodRootBound b (exactSeedConductor b N)

/-- The unit-seed conductor `Nat.nthRoot 6 (88 * M * C) + 1`. -/
@[irreducible] def unitSeedConductor (M C : ℕ) : ℕ :=
  Nat.nthRoot 6 (88 * M * C) + 1

/-- The room-start generation `200 * (Nat.clog 2 m - 78)`, with natural subtraction. -/
def roomStart (m : ℕ) : ℕ := 200 * (Nat.clog 2 m - 78)

/-- The marked-start generation `N + terminalStart b C 0`. -/
@[irreducible] def goodMarkedStart (b C N : ℕ) : ℕ :=
  N + terminalStart b C 0

/-- The maximum of the marked start, room start and fixed generation `20 * 10 ^ 9`. -/
@[irreducible] def publicGeneration (b C N m : ℕ) : ℕ :=
  max (goodMarkedStart b C N) (max (roomStart m) (20 * 10 ^ 9))

/-- The ternary growth exponent `2 * b - 19 * b / 12`, using natural arithmetic. -/
def ternaryGrowthExponent (b : ℕ) : ℕ := 2 * b - 19 * b / 12

/-- The accumulated ternary exponent over the first `n` seed-floor generations. -/
def ternaryAccumulatedExponent (b : ℕ) : ℕ → ℕ
  | 0 => 0
  | n + 1 => ternaryAccumulatedExponent b n + 17 + n / 100 +
      ternaryGrowthExponent (seedFloor b n)

/-- The interval height `2 ^ (accumulated exponent + 2 * seedFloor b N / 3) * M`. -/
@[irreducible] def ternaryIntervalHeight (b M N : ℕ) : ℕ :=
  2 ^ (ternaryAccumulatedExponent b N + 2 * seedFloor b N / 3) * M

/-- The ternary-height cutoff `32 * (ternaryIntervalHeight b M N + 1)`. -/
@[irreducible] def publicCutoff (b M N : ℕ) : ℕ :=
  32 * (ternaryIntervalHeight b M N + 1)

/-- The rational coefficient `3 / (256 * M * 2 ^ m)` from the seed recipes at `b` and `C`. -/
@[irreducible] def densityConstantAt (b C : ℕ) : ℚ :=
  let N := seedGeneration b C
  let M := seedRootBound b N
  let m := unitSeedConductor M C
  3 / (256 * (M : ℚ) * ((2 ^ m : ℕ) : ℚ))

/-- The natural threshold from the public-generation and ternary-height recipes at `b` and `C`. -/
@[irreducible] def cutoffAt (b C : ℕ) : ℕ :=
  let N := seedGeneration b C
  let M := seedRootBound b N
  let m := unitSeedConductor M C
  publicCutoff b M (publicGeneration b C N m)

/-- The fixed rational coefficient `c`, at `densityFloor` and `mixingCoefficient`. -/
@[irreducible] def densityConstant : ℚ :=
  densityConstantAt densityFloor mixingCoefficient

/-- The fixed natural threshold `X0`, at `densityFloor` and `mixingCoefficient`. -/
@[irreducible] def cutoff : ℕ :=
  cutoffAt densityFloor mixingCoefficient

end Collatz.L715
