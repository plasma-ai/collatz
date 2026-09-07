/-
Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/FidelityBridge.lean
-- the native L715 constants are exactly the reviewer's transcribed recipe
   (fidelity_v2 examination).

This module imports only `Constants.lean` and the transcription `FidelitySpec.lean`,
so it elaborates in the same instance environment as `Constants.lean` and the
literal arguments `2 ^ 170`, `2 ^ 80` can be written directly.

All proofs are syntactic and layered: at each layer the native definition and the
corresponding `Spec` definition are unfolded by their equation lemmas, the
already-established inner equalities are used as rewrite rules, and the goal
closes only when both sides are literally the same term. Simprocs are disabled,
so no numeral is ever evaluated; nothing here evaluates an astronomical natural,
and every kernel check is small. A wrong literal, rounding, subtraction,
iteration count, `max` branch, argument order, or nesting on either side leaves
an unsolved goal. No axiom, `sorry`, `native_decide`, or metaprogramming.
-/
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Constants
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.FidelitySpec

namespace Collatz.L715.Fidelity

set_option simprocs false

theorem b_eq : densityFloor = Spec.b := by
  simp only [densityFloor, Spec.b]

theorem renewalPriority_eq : renewalPriority (2 ^ 170) = Spec.T_star := by
  simp only [renewalPriority, Spec.T_star, Spec.A_star, Spec.E_star]

theorem renewalWhiteStops_eq : renewalWhiteStops (2 ^ 170) = Spec.R_star := by
  unfold renewalWhiteStops Spec.R_star Spec.E_star
  simp only [renewalPriority_eq]

/-- The survival iterate: `g` iterated `R_star - 1` times from `T_star`, `g` being the flattened
composite of the source's five `taoSection7Case3…` step bounds. -/
theorem renewalPmax_eq : renewalPmax (2 ^ 170) = Spec.P_star := by
  unfold renewalPmax survivalMaxTime survivalNext Spec.P_star Spec.g Spec.base Spec.Kcut
  simp only [renewalPriority_eq, renewalWhiteStops_eq]

theorem renewalCase1_eq : renewalCase1 6409 (2 ^ 170) = Spec.D1 := by
  simp only [renewalCase1, Spec.D1, Spec.A_star, Spec.E_star]

theorem renewalCase2_eq : renewalCase2 6409 (2 ^ 80) (2 ^ 170) = Spec.D2 := by
  unfold renewalCase2 renewalCase2Point renewalCase2Moment Spec.D2 Spec.Dpt Spec.Dexp Spec.A_star
    Spec.E_star Spec.L_star
  simp only [renewalCase1_eq]

/-- `D_star = max(D1, D2, D3)` with the case-three threshold `max(1, Dsc, Dbad)` unfolded in place. -/
theorem renewalThreshold_eq : renewalThreshold (2 ^ 170) (2 ^ 80) = Spec.D_star := by
  unfold renewalThreshold renewalCase3 renewalCase3Scale renewalOuterBad
    Spec.D_star Spec.D3 Spec.Dsc Spec.Dbad Spec.P Spec.S_star Spec.Aw Spec.A_star
  simp only [renewalPmax_eq, renewalCase1_eq, renewalCase2_eq]

theorem primitiveCoefficient_eq : primitiveCoefficient = Spec.C_star := by
  unfold primitiveCoefficient primitiveCoefficientAt Spec.C_star Spec.A_star
  simp only [renewalThreshold_eq]

theorem mixingCoefficient_eq : mixingCoefficient = Spec.Cmix := by
  unfold mixingCoefficient mixingCoefficientAt Spec.Cmix
  simp only [primitiveCoefficient_eq]

theorem coreEnvelope_eq : coreEnvelope Spec.b Spec.Cmix = Spec.F := by
  unfold coreEnvelope Spec.F
  simp only [b_eq]

theorem seedGeneration_eq : seedGeneration Spec.b Spec.Cmix = Spec.N := by
  unfold seedGeneration Spec.N
  simp only [coreEnvelope_eq]

/-- `Nt = 20000 (ell(21 F) + 96)`; the native passes `e = 0` into `(e + 21) * F`. -/
theorem terminalStart_eq : terminalStart Spec.b Spec.Cmix 0 = Spec.Nt := by
  unfold terminalStart Spec.Nt
  simp only [coreEnvelope_eq, Nat.zero_add]

theorem seedFloor_eq (n : ℕ) : seedFloor Spec.b n = Spec.beta n := by
  induction n with
  | zero => simp only [seedFloor, Spec.beta]
  | succ n ih => simp only [seedFloor, Spec.beta, ih]

theorem backwardConductor_eq (n : ℕ) : ∀ u k : ℕ, backwardConductor u k n = Spec.Q u k n := by
  induction n with
  | zero => intro u k; simp only [backwardConductor, Spec.Q]
  | succ n ih => intro u k; simp only [backwardConductor, Spec.Q, ih]

theorem ternaryAccumulatedExponent_eq (n : ℕ) :
    ternaryAccumulatedExponent Spec.b n = Spec.Eacc n := by
  induction n with
  | zero => simp only [ternaryAccumulatedExponent, Spec.Eacc]
  | succ n ih =>
    simp only [ternaryAccumulatedExponent, Spec.Eacc, ih, ternaryGrowthExponent, Spec.t,
      seedFloor_eq]

theorem exactSeedConductor_eq : exactSeedConductor Spec.b Spec.N = Spec.q := by
  unfold exactSeedConductor Spec.q
  simp only [seedFloor_eq, backwardConductor_eq]

theorem seedRootBound_eq : seedRootBound Spec.b Spec.N = Spec.M_bound := by
  unfold seedRootBound onePeriodRootBound Spec.M_bound
  simp only [exactSeedConductor_eq]

theorem unitSeedConductor_eq : unitSeedConductor Spec.M_bound Spec.Cmix = Spec.m := by
  unfold unitSeedConductor Spec.m
  simp only [b_eq]

theorem publicGeneration_eq : publicGeneration Spec.b Spec.Cmix Spec.N Spec.m = Spec.J := by
  unfold publicGeneration goodMarkedStart roomStart Spec.J
  simp only [terminalStart_eq]

theorem publicCutoff_eq : publicCutoff Spec.b Spec.M_bound Spec.J = Spec.X0 := by
  unfold publicCutoff ternaryIntervalHeight Spec.X0 Spec.B
  simp only [ternaryAccumulatedExponent_eq, seedFloor_eq]

/-- The fixed rational coefficient is exactly `Spec.c` (closed; no caller input). -/
theorem densityConstant_eq : densityConstant = Spec.c := by
  unfold densityConstant densityConstantAt Spec.c
  simp only [b_eq, mixingCoefficient_eq, seedGeneration_eq, seedRootBound_eq, unitSeedConductor_eq]

/-- The fixed natural cutoff is exactly `Spec.X0` (closed; no caller input). -/
theorem cutoff_eq : cutoff = Spec.X0 := by
  unfold cutoff cutoffAt
  simp only [b_eq, mixingCoefficient_eq, seedGeneration_eq, seedRootBound_eq, unitSeedConductor_eq,
    publicGeneration_eq, publicCutoff_eq]

end Collatz.L715.Fidelity
