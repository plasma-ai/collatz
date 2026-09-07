/-
Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Section8/ConstantsBridge.lean
-- arithmetic/source correspondence for the constants of claim L715.

Wiki claim: collatz/theory/g2_divergence/L715_explicit_positive_density_log_time.
The equations identify the adapted source definitions with the native recipes
for the rational coefficient c and natural threshold X0. Parameters remain
symbolic until their fixed numerical specialization.
-/
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Constants
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.PublicSourceInterface

/-!
# Equality of the arithmetic constants and Mazur's source recipe

The public density and cutoff follow the unit-seed recipes in Lech Mazur's
corrected Apache-2.0 formalization, release
`0aef8b0cfaaf6959500063472f2e328c60df8d54`. These symbolic bridges connect the
arithmetic-only definitions in `Constants.lean` to the adapted native copies
of the source definitions. The attribution source map ties those copies to the
corrected release; see the accompanying attribution and license materials.

The arithmetic formulas, maximum nesting, rounded divisions, and finite
recurrences are preserved. First establish equations with symbolic parameters;
only then specialize the numerical mixing parameters. No favorable seed is
selected here, and no astronomical closed natural is evaluated.
-/

namespace Collatz.L715.ConstantsBridge

open Collatz.L715 Collatz.L715.ND.PositiveDensity Collatz.L715.Tao
open Collatz.L715.Tao.TaoSection7Case3SourceStoppingRun.Lemma79TailExpectation

/-- Identifies `taoSection7Case3BaseKcutNextBound` with `survivalNext`. -/
theorem survivalNext_eq (base Kcut T q : ℕ) :
    taoSection7Case3BaseKcutNextBound base Kcut T q = survivalNext base Kcut T q := by
  rfl

/-- Identifies `lemma79CanonicalSurvivalMaxTime` with `survivalMaxTime`. -/
theorem survivalMaxTime_eq (base Kcut T R : ℕ) :
    lemma79CanonicalSurvivalMaxTime base Kcut T R = survivalMaxTime base Kcut T R := by
  rfl

/-- Identifies `explicitRenewalPriority E` with `renewalPriority E`. -/
theorem priority_eq (E : ℕ) : explicitRenewalPriority E = renewalPriority E := rfl

/-- Identifies `explicitRenewalWhiteStops E` with `renewalWhiteStops E`. -/
theorem whiteStops_eq (E : ℕ) : explicitRenewalWhiteStops E = renewalWhiteStops E := rfl

/-- The fixed renewal packet has `Aweight = 8192`. -/
theorem fixed_Aweight {E : ℕ} (hE : 20 ≤ E) :
    (explicitRenewal_fixed hE).Aweight = 8192 := rfl

/-- The fixed renewal packet has `T = renewalPriority E`. -/
theorem fixed_T {E : ℕ} (hE : 20 ≤ E) :
    (explicitRenewal_fixed hE).T = renewalPriority E := rfl

/-- The fixed renewal packet has `Amarkov = 8193`. -/
theorem fixed_Amarkov {E : ℕ} (hE : 20 ≤ E) :
    (explicitRenewal_fixed hE).Amarkov = 8193 := rfl

/-- The fixed renewal packet has `R = renewalWhiteStops E`. -/
theorem fixed_R {E : ℕ} (hE : 20 ≤ E) :
    (explicitRenewal_fixed hE).R = renewalWhiteStops E := rfl

/-- The fixed renewal packet has `Pmax = renewalPmax E`. -/
theorem fixed_Pmax {E : ℕ} (hE : 20 ≤ E) :
    (explicitRenewal_fixed hE).Pmax = renewalPmax E := by
  -- Use the packet's equation rather than normalize the survival iterate.
  unfold renewalPmax
  rw [(explicitRenewal_fixed hE).Pmax_eq, fixed_Aweight, fixed_T, fixed_R,
    survivalMaxTime_eq]

/-- The fixed renewal packet has `P = renewalPmax E + 1`. -/
theorem fixed_P {E : ℕ} (hE : 20 ≤ E) :
    (explicitRenewal_fixed hE).P = renewalPmax E + 1 := by
  rw [(explicitRenewal_fixed hE).P_eq, fixed_Pmax]

/-- Identifies `explicitRenewalCase1Threshold` with `renewalCase1`. -/
theorem case1_eq (A E : ℕ) : explicitRenewalCase1Threshold A E = renewalCase1 A E := rfl

/-- Identifies `explicitRenewalCase2PointThreshold` with `renewalCase2Point`. -/
theorem case2Point_eq (A L E : ℕ) :
    explicitRenewalCase2PointThreshold A L E = renewalCase2Point A L E := rfl

/-- Identifies `explicitRenewalCase2MomentThreshold` with `renewalCase2Moment`. -/
theorem case2Moment_eq (A E : ℕ) :
    explicitRenewalCase2MomentThreshold A E = renewalCase2Moment A E := rfl

/-- Identifies `explicitRenewalCase2Threshold` with `renewalCase2`. -/
theorem case2_eq (A L E : ℕ) :
    explicitRenewalCase2Threshold A L E = renewalCase2 A L E := rfl

/-- Identifies the adapted case-three scale with `renewalCase3Scale` of the packet projections. -/
theorem case3Scale_eq {constants : TaoSection7Lemma710Constants} {A : ℕ} {epsilon : ℝ}
    (fixed : TaoSection7Case3FixedParameters constants A epsilon) (S0 : ℕ) :
    explicitRenewalCase3ScaleThreshold fixed S0 =
      renewalCase3Scale fixed.Aweight fixed.Pmax fixed.P S0 := rfl

/-- Identifies `explicitRenewalOuterBadJThreshold` with `renewalOuterBad`. -/
theorem outerBad_eq (A P : ℕ) :
    explicitRenewalOuterBadJThreshold A P = renewalOuterBad A P := rfl

/-- Identifies `explicitRenewalCase3Threshold` with `renewalCase3` of the packet projections. -/
theorem case3_eq {constants : TaoSection7Lemma710Constants} {A : ℕ} {epsilon : ℝ}
    (fixed : TaoSection7Case3FixedParameters constants A epsilon) (S0 : ℕ) :
    explicitRenewalCase3Threshold fixed S0 =
      renewalCase3 A fixed.Aweight fixed.Pmax fixed.P S0 := rfl

/-- Identifies the fixed-packet `explicitRenewalMonotonicityThreshold` with `renewalThreshold E L`. -/
theorem threshold_eq {E : ℕ} (hE : 20 ≤ E) (L : ℕ) :
    explicitRenewalMonotonicityThreshold (explicitRenewal_fixed hE)
      (2 ^ 34 * ((explicitRenewal_fixed hE).Pmax + 1)) L = renewalThreshold E L := by
  unfold explicitRenewalMonotonicityThreshold renewalThreshold
  rw [case1_eq, case2_eq, case3_eq, fixed_Aweight, fixed_Pmax, fixed_P]

/-- Identifies `explicitRenewalPrimitiveCoefficientAt hE L` with `primitiveCoefficientAt E L`. -/
theorem primitiveAt_eq {E : ℕ} (hE : 20 ≤ E) (L : ℕ) :
    explicitRenewalPrimitiveCoefficientAt hE L = primitiveCoefficientAt E L := by
  unfold explicitRenewalPrimitiveCoefficientAt primitiveCoefficientAt
  dsimp only
  rw [threshold_eq]


/-- Identifies `explicitRenewalPrimitiveCoefficient` with the fixed `primitiveCoefficient`. -/
theorem primitive_eq : explicitRenewalPrimitiveCoefficient = primitiveCoefficient := by
  unfold explicitRenewalPrimitiveCoefficient primitiveCoefficient
  exact primitiveAt_eq _ _

/-- Identifies `explicitSection6MixingCoefficientAt C` with `mixingCoefficientAt C`. -/
theorem mixingAt_eq (C : ℕ) :
    explicitSection6MixingCoefficientAt C = mixingCoefficientAt C := by
  unfold explicitSection6MixingCoefficientAt mixingCoefficientAt
  rfl

/-- Identifies `explicitSyracuseMixingCoefficient` with the fixed `mixingCoefficient`. -/
theorem mixing_eq : explicitSyracuseMixingCoefficient = mixingCoefficient := by
  unfold explicitSyracuseMixingCoefficient mixingCoefficient
  rw [primitive_eq]
  exact mixingAt_eq _


/-- Identifies `explicitDensityFloor` with the fixed `densityFloor`. -/
theorem densityFloor_eq : explicitDensityFloor = densityFloor := by
  unfold explicitDensityFloor densityFloor
  rfl

/-- Identifies `explicitCoreEnvelope b C` with `coreEnvelope b C`. -/
theorem coreEnvelope_eq (b C : ℕ) : explicitCoreEnvelope b C = coreEnvelope b C := by
  unfold explicitCoreEnvelope coreEnvelope
  rfl

/-- Identifies `explicitLogarithmicSeedGeneration` with `seedGeneration`. -/
theorem seedGeneration_eq (b C : ℕ) :
    explicitLogarithmicSeedGeneration b C = seedGeneration b C := by
  unfold explicitLogarithmicSeedGeneration seedGeneration
  rw [coreEnvelope_eq]

/-- Identifies `explicitLogarithmicTerminalStart` with `terminalStart`. -/
theorem terminalStart_eq (b C e : ℕ) :
    explicitLogarithmicTerminalStart b C e = terminalStart b C e := by
  unfold explicitLogarithmicTerminalStart terminalStart
  rw [coreEnvelope_eq]

/-- Identifies the adapted seed-floor recurrence `explicitSeedFloor` with `seedFloor`. -/
theorem seedFloor_eq (b n : ℕ) : explicitSeedFloor b n = seedFloor b n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [explicitSeedFloor, seedFloor, ih]

/-- Identifies the adapted recurrence `ndRootCoreBackwardConductor` with `backwardConductor`. -/
theorem backwardConductor_eq (b k n : ℕ) :
    ndRootCoreBackwardConductor b k n = backwardConductor b k n := by
  induction n generalizing b with
  | zero => rfl
  | succ n ih =>
    simp only [ndRootCoreBackwardConductor, backwardConductor,
      ndGeom2ShiftedWideSymmetricHorizon, ndGeom2ShiftedWideSymmetricWidth, ih]

/-- Identifies `explicitExactSeedConductor b N` with `exactSeedConductor b N`. -/
theorem exactSeedConductor_eq (b N : ℕ) :
    explicitExactSeedConductor b N = exactSeedConductor b N := by
  unfold explicitExactSeedConductor exactSeedConductor
  rw [seedFloor_eq, backwardConductor_eq]

/-- Identifies `explicitOnePeriodSuccessfulRootBound` with `onePeriodRootBound`. -/
theorem onePeriodRootBound_eq (b q : ℕ) :
    explicitOnePeriodSuccessfulRootBound b q = onePeriodRootBound b q := by
  unfold explicitOnePeriodSuccessfulRootBound onePeriodRootBound
  rfl

/-- Identifies `explicitOnePeriodSeedRootBound` with `seedRootBound`. -/
theorem seedRootBound_eq (b N : ℕ) :
    explicitOnePeriodSeedRootBound b N = seedRootBound b N := by
  unfold explicitOnePeriodSeedRootBound seedRootBound
  rw [exactSeedConductor_eq, onePeriodRootBound_eq]

/-- Identifies `explicitUnitSeedConductorFor M C` with `unitSeedConductor M C`. -/
theorem unitSeedConductor_eq (M C : ℕ) :
    explicitUnitSeedConductorFor M C = unitSeedConductor M C := by
  unfold explicitUnitSeedConductorFor unitSeedConductor
  rfl

/-- Identifies `explicitLogarithmicRoomStart m` with `roomStart m`. -/
theorem roomStart_eq (m : ℕ) : explicitLogarithmicRoomStart m = roomStart m := rfl

/-- Identifies `explicitLogarithmicGoodMarkedStart` with `goodMarkedStart`. -/
theorem goodMarkedStart_eq (b C N : ℕ) :
    explicitLogarithmicGoodMarkedStart b C N = goodMarkedStart b C N := by
  unfold explicitLogarithmicGoodMarkedStart goodMarkedStart
  rw [terminalStart_eq]

/-- Identifies `explicitMaximumPublicGeneration` with `publicGeneration`. -/
theorem publicGeneration_eq (b C N m : ℕ) :
    explicitMaximumPublicGeneration b C N m = publicGeneration b C N m := by
  unfold explicitMaximumPublicGeneration publicGeneration
  rw [goodMarkedStart_eq, roomStart_eq]

/-- Identifies `explicitTernaryGrowthExponent b` with `ternaryGrowthExponent b`. -/
theorem ternaryGrowthExponent_eq (b : ℕ) :
    explicitTernaryGrowthExponent b = ternaryGrowthExponent b := rfl

/-- Identifies `explicitTernaryAccumulatedExponent` with `ternaryAccumulatedExponent`. -/
theorem ternaryAccumulatedExponent_eq (b n : ℕ) :
    explicitTernaryAccumulatedExponent b n = ternaryAccumulatedExponent b n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [explicitTernaryAccumulatedExponent, ternaryAccumulatedExponent,
      ternaryGrowthExponent_eq, seedFloor_eq, ih]

/-- Identifies `explicitTernaryIntervalHeight` with `ternaryIntervalHeight`. -/
theorem ternaryIntervalHeight_eq (b M N : ℕ) :
    explicitTernaryIntervalHeight b M N = ternaryIntervalHeight b M N := by
  unfold explicitTernaryIntervalHeight ternaryIntervalHeight
  rw [ternaryAccumulatedExponent_eq, seedFloor_eq]

/-- Identifies the adapted ternary intermediary `explicitTernaryPublicCutoff` with `publicCutoff`. -/
theorem ternaryPublicCutoff_eq (b M N : ℕ) :
    explicitTernaryPublicCutoff b M N = publicCutoff b M N := by
  unfold explicitTernaryPublicCutoff publicCutoff
  rw [ternaryIntervalHeight_eq]

/-- Identifies `explicitUnitSeedDensityConstantAt b C` with `densityConstantAt b C`. -/
theorem densityConstantAt_eq (b C : ℕ) :
    explicitUnitSeedDensityConstantAt b C = densityConstantAt b C := by
  unfold explicitUnitSeedDensityConstantAt densityConstantAt
  dsimp only
  simp only [seedGeneration_eq, seedRootBound_eq, unitSeedConductor_eq]

/-- Identifies `explicitUnitSeedDensityCutoffAt b C` with `cutoffAt b C`. -/
theorem cutoffAt_eq (b C : ℕ) :
    explicitUnitSeedDensityCutoffAt b C = cutoffAt b C := by
  unfold explicitUnitSeedDensityCutoffAt cutoffAt
  dsimp only
  simp only [seedGeneration_eq, seedRootBound_eq, unitSeedConductor_eq,
    publicGeneration_eq, ternaryPublicCutoff_eq]

/-- Identifies `explicitPositiveDensityUnitSeedConstant` with the fixed `densityConstant`. -/
theorem densityConstant_eq :
    explicitPositiveDensityUnitSeedConstant = densityConstant := by
  unfold explicitPositiveDensityUnitSeedConstant densityConstant
  rw [densityConstantAt_eq, densityFloor_eq, mixing_eq]

/-- Identifies `explicitPositiveDensityUnitSeedCutoff` with the fixed natural `cutoff`. -/
theorem cutoff_eq : explicitPositiveDensityUnitSeedCutoff = cutoff := by
  unfold explicitPositiveDensityUnitSeedCutoff cutoff
  rw [cutoffAt_eq, densityFloor_eq, mixing_eq]

/-- Identifies adapted `SourcePublic.densityConstant` with the native fixed rational coefficient. -/
theorem publicDensityConstant_eq : Collatz.L715.SourcePublic.densityConstant = densityConstant := by
  unfold Collatz.L715.SourcePublic.densityConstant
  exact densityConstant_eq

/-- Identifies adapted `SourcePublic.cutoff` with the native fixed natural threshold `cutoff`. -/
theorem publicCutoff_eq : Collatz.L715.SourcePublic.cutoff = cutoff := by
  unfold Collatz.L715.SourcePublic.cutoff
  exact cutoff_eq


end Collatz.L715.ConstantsBridge
