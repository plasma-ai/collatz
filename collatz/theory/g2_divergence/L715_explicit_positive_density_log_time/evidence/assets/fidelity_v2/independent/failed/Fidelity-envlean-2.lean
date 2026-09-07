/-
Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Fidelity.lean
-- independent statement-fidelity keeper for claim L715 (fidelity_v2 examination).

Written blind by the fidelity_v2 reviewer from the frozen extraction only:
the claim's prose statement and consequence extracts, the arithmetic
specification transcript, the licensed source expression excerpts, and the
frozen `Statement.lean` / `Constants.lean` / `Core` bytes. No author proof,
correspondence, or bridge file was read or copied.

Imports only the claim's `Statement` (hence `Core`, `Constants`, and the
mathlib modules it already loads). No axioms, `sorry`, `native_decide`,
`unsafe`, or metaprogramming.

Contents
1. `Spec.*` — a hand transcription of the Section 8 recipe in the reviewer's
   own names, following the mathematical specification transcript
   (A_star, E_star, ..., c, X0), with the source excerpts as the primary check.
2. Equalities `densityConstant = Spec.c` and `cutoff = Spec.X0`, proved by
   unfolding and structural rewriting only — nothing evaluates the closed
   astronomical naturals. Any change to a rounding, a natural subtraction, an
   iteration count, a max-branch, a literal, or a nesting on either side breaks
   these proofs.
3. `Spec.theorem11` — a hand transcription of the prose statement using a
   `Finset.range` filter, and `statement_iff_spec : L715.statement ↔ Spec.theorem11`.
4. Interface checks: the sharp clock is the real number 10.46 (not natural
   division); `collatzC` equals the source's `step`; the `262/25` corollary
   follows from the sharp part with the same constants; least-hitting-time
   equivalence; the zero-time case; small-value non-vacuity probes in both
   directions (2 qualifies, 27 does not).
-/
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Statement
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.FidelitySpec

namespace Collatz.L715.Fidelity

/-! ## 1. The recipe transcription lives in `FidelitySpec.lean` (same imports as `Constants.lean`). -/

/-! ## 2. The native constants are exactly the transcribed recipe

All proofs below are syntactic: definitions are unfolded by their equation
lemmas, the three recursive functions are matched by induction, and the goal
closes only when both sides are literally the same term. Simprocs are disabled
so no numeral is ever evaluated; nothing here evaluates an astronomical natural.
A wrong literal, rounding, subtraction, iteration count, `max` branch, or
nesting on either side leaves an unsolved goal. -/

set_option simprocs false

theorem b_eq : densityFloor = Spec.b := by
  simp only [densityFloor, Spec.b]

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

/-- `4 · 8192 = 32768`: the transcript's `8^32768` is the source's `8^(4·Aweight)`. -/
theorem four_mul_Aw : 4 * Spec.Aw = 32768 := by
  norm_num [Spec.Aw]

/-- The fixed rational coefficient is exactly `Spec.c` (closed; no caller input). -/
theorem densityConstant_eq : densityConstant = Spec.c := by
  -- outer definitions first, so that every inner occurrence is exposed before it is unfolded
  unfold densityConstant densityConstantAt seedRootBound onePeriodRootBound exactSeedConductor
    unitSeedConductor seedGeneration coreEnvelope mixingCoefficient mixingCoefficientAt
    primitiveCoefficient primitiveCoefficientAt renewalThreshold renewalCase2 renewalCase3
    renewalCase2Point renewalCase2Moment renewalCase3Scale renewalOuterBad renewalCase1
    renewalPmax survivalMaxTime survivalNext renewalWhiteStops renewalPriority
  unfold Spec.c Spec.m Spec.M_bound Spec.q Spec.N Spec.F Spec.Cmix Spec.C_star Spec.D_star
    Spec.D3 Spec.Dbad Spec.Dsc Spec.D2 Spec.Dexp Spec.Dpt Spec.D1 Spec.Aw Spec.S_star Spec.P
    Spec.P_star Spec.g Spec.Kcut Spec.base Spec.R_star Spec.T_star Spec.L_star Spec.E_star
    Spec.A_star
  simp only [b_eq, seedFloor_eq, backwardConductor_eq]

/-- The fixed natural cutoff is exactly `Spec.X0` (closed; no caller input). -/
theorem cutoff_eq : cutoff = Spec.X0 := by
  unfold cutoff cutoffAt publicCutoff ternaryIntervalHeight publicGeneration goodMarkedStart
    roomStart terminalStart seedRootBound onePeriodRootBound exactSeedConductor
    unitSeedConductor seedGeneration coreEnvelope mixingCoefficient mixingCoefficientAt
    primitiveCoefficient primitiveCoefficientAt renewalThreshold renewalCase2 renewalCase3
    renewalCase2Point renewalCase2Moment renewalCase3Scale renewalOuterBad renewalCase1
    renewalPmax survivalMaxTime survivalNext renewalWhiteStops renewalPriority
  unfold Spec.X0 Spec.B Spec.J Spec.Nt Spec.m Spec.M_bound Spec.q Spec.N Spec.F Spec.Cmix
    Spec.C_star Spec.D_star Spec.D3 Spec.Dbad Spec.Dsc Spec.D2 Spec.Dexp Spec.Dpt Spec.D1
    Spec.Aw Spec.S_star Spec.P Spec.P_star Spec.g Spec.Kcut Spec.base Spec.R_star Spec.T_star
    Spec.L_star Spec.E_star Spec.A_star
  simp only [b_eq, seedFloor_eq, backwardConductor_eq, ternaryAccumulatedExponent_eq,
    Nat.zero_add]

set_option simprocs true

/-! ## 3. Reviewer's transcription of the prose statement -/

namespace Spec

/-- "1 <= n and there exists k in N with k <= K log n and C^k(n) = 1" (natural log, ordinary map,
one step per application, k = 0 allowed). -/
def qualifies (K : ℝ) (n : ℕ) : Prop :=
  1 ≤ n ∧ ∃ k : ℕ, (k : ℝ) ≤ K * Real.log (n : ℝ) ∧ collatzC^[k] n = 1

/-- `A(K, X) = #{n : n < X and qualifies K n}` — strict upper endpoint via `Finset.range`. -/
noncomputable def A (K : ℝ) (X : ℕ) : ℕ := by
  classical exact ((Finset.range X).filter (qualifies K)).card

/-- Theorem 1.1 as transcribed: `c > 0`, `X0 > 0`, and `A(523/50, X) >= c X` for all `X >= X0`. -/
def theorem11 : Prop :=
  0 < c ∧ 0 < X0 ∧ ∀ X : ℕ, X0 ≤ X → (c : ℝ) * (X : ℝ) ≤ (A (523 / 50) X : ℝ)

/-- Corollary 1.2 as transcribed: the same inequality for `A(262/25, X)`, same `c`, `X0`. -/
def corollary12 : Prop :=
  ∀ X : ℕ, X0 ≤ X → (c : ℝ) * (X : ℝ) ≤ (A (262 / 25) X : ℝ)

/-- The source's ordinary map, transcribed from the licensed excerpt (`Even` test). -/
def step (n : ℕ) : ℕ := if Even n then n / 2 else 3 * n + 1

end Spec

theorem fastConvergent_iff (K : ℝ) (n : ℕ) : fastConvergent K n ↔ Spec.qualifies K n := Iff.rfl

theorem countBelow_eq (K : ℝ) (X : ℕ) : countBelow K X = Spec.A K X := by
  classical
  unfold countBelow Spec.A
  rw [Nat.count_eq_card_filter_range]
  exact congrArg Finset.card (Finset.filter_congr fun n _ => fastConvergent_iff K n)

/-- The whole native statement is exactly the transcribed Theorem 1.1. -/
theorem statement_iff_spec : Collatz.L715.statement ↔ Spec.theorem11 := by
  unfold Collatz.L715.statement coefficientPositive cutoffPositive sharpCountingBound Spec.theorem11
  rw [densityConstant_eq, cutoff_eq]
  simp only [countBelow_eq]

/-! ## 4. Interface checks -/

/-- The sharp clock literal is the real number 10.46 ... -/
theorem sharp_clock_value : (523 / 50 : ℝ) = 10.46 := by norm_num
/-- ... the weak clock literal is 10.48 ... -/
theorem weak_clock_value : (262 / 25 : ℝ) = 10.48 := by norm_num
/-- ... and natural-number division would have given a different clock. -/
theorem nat_division_would_differ : ((523 / 50 : ℕ) : ℝ) ≠ (523 / 50 : ℝ) := by norm_num

/-- `sharpCountingBound` literally quantifies the real clock `10.46` (this `Iff.rfl` fails if the
statement's `523 / 50` were anything but real division of these literals). -/
theorem sharpCountingBound_iff :
    sharpCountingBound ↔
      ∀ X : ℕ, cutoff ≤ X → (densityConstant : ℝ) * X ≤ (countBelow (10.46 : ℝ) X : ℝ) := by
  rw [show (10.46 : ℝ) = 523 / 50 by norm_num]; exact Iff.rfl

/-- The corpus map equals the source's `step` (parity test by `% 2` versus `Even`). -/
theorem collatzC_eq_step : collatzC = Spec.step := by
  funext n
  unfold collatzC Spec.step
  by_cases h : n % 2 = 0
  · rw [if_pos h, if_pos (Nat.even_iff.mpr h)]
  · rw [if_neg h, if_neg (fun he => h (Nat.even_iff.mp he))]

/-- The same-constant `262/25` corollary follows from the sharp part alone: a larger clock admits
every witness of the smaller one because `log n ≥ 0` for `n ≥ 1`. -/
theorem ten48_of_sharp (h : sharpCountingBound) (X : ℕ) (hX : cutoff ≤ X) :
    (densityConstant : ℝ) * X ≤ (countBelow (262 / 25) X : ℝ) := by
  classical
  refine (h X hX).trans ?_
  unfold countBelow
  exact_mod_cast Nat.count_mono_left (fun n _ hn => by
    obtain ⟨hn0, k, hk, hk1⟩ := hn
    refine ⟨hn0, k, hk.trans ?_, hk1⟩
    have hlog : 0 ≤ Real.log (n : ℝ) := Real.log_nonneg (by exact_mod_cast hn0)
    exact mul_le_mul_of_nonneg_right (by norm_num) hlog)

theorem corollary12_of_statement (h : Collatz.L715.statement) : Spec.corollary12 := by
  intro X hX
  rw [← cutoff_eq] at hX
  have := ten48_of_sharp h.2.2 X hX
  rwa [densityConstant_eq, countBelow_eq] at this

/-- A bounded witness exists iff the least witness is bounded (least-hitting-time reading). -/
theorem exists_le_iff_find_le (p : ℕ → Prop) [DecidablePred p] (t : ℝ) :
    (∃ k : ℕ, (k : ℝ) ≤ t ∧ p k) ↔ ∃ h : ∃ k, p k, ((Nat.find h : ℕ) : ℝ) ≤ t := by
  constructor
  · rintro ⟨k, hk, hpk⟩
    exact ⟨⟨k, hpk⟩, le_trans (by exact_mod_cast Nat.find_min' ⟨k, hpk⟩ hpk) hk⟩
  · rintro ⟨h, hle⟩
    exact ⟨Nat.find h, hle, Nat.find_spec h⟩

/-- Zero is never counted (positive starts only). -/
theorem not_fastConvergent_zero (K : ℝ) : ¬ fastConvergent K 0 := fun h => lt_irrefl 0 h.1

/-- The start 1 qualifies at time 0 for every clock, including negative ones. -/
theorem fastConvergent_one (K : ℝ) : fastConvergent K 1 :=
  ⟨Nat.one_pos, 0, by simp, rfl⟩

/-- 2 qualifies under the sharp clock: one ordinary step, and `1 ≤ 10.46 · log 2`. -/
theorem fastConvergent_two : fastConvergent (523 / 50) 2 := by
  refine ⟨by norm_num, 1, ?_, by decide⟩
  have h : (1 : ℝ) - (2 : ℝ)⁻¹ ≤ Real.log 2 := Real.one_sub_inv_le_log_of_pos (by norm_num)
  push_cast
  nlinarith [h]

/-- The ordinary orbit of 27 does not hit 1 within 62 steps (it first does at step 111). -/
theorem orbit27_not_one_before_63 : ∀ k < 63, collatzC^[k] 27 ≠ 1 := by decide

/-- 27 does not qualify under the sharp clock: `10.46 · log 27 ≤ 10.46 · 6 < 63`. -/
theorem not_fastConvergent_27 : ¬ fastConvergent (523 / 50) 27 := by
  rintro ⟨-, k, hk, hk1⟩
  have h3 : Real.log (3 : ℝ) ≤ 2 := by
    have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 3 by norm_num); linarith
  have hlog : Real.log ((27 : ℕ) : ℝ) ≤ 6 := by
    rw [show ((27 : ℕ) : ℝ) = (3 : ℝ) ^ 3 by norm_num, Real.log_pow]; push_cast; linarith
  have hk' : (k : ℝ) < 63 := by
    have := mul_le_mul_of_nonneg_left hlog (show (0 : ℝ) ≤ 523 / 50 by norm_num)
    linarith
  exact orbit27_not_one_before_63 k (by exact_mod_cast hk') hk1

/- Parts (1) and (2) of the statement (`0 < c`, `0 < X0`) are structural consequences of the
recipe shape (`3 / positive` and `32 * (_ + 1)`); they are argued in the report and deliberately
not re-proved here, because instance-path differences between this module's imports and
`Constants.lean` make definitional positivity proofs over the closed constants attempt to
evaluate the astronomical powers. -/

end Collatz.L715.Fidelity
