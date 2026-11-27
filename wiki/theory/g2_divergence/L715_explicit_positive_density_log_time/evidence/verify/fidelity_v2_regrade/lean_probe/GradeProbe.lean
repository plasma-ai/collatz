import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Statement
import Mathlib.Analysis.SpecialFunctions.Pow.NthRootLemmas
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Tactic

/-!
# Grader's probe for the L715 whole-statement fidelity grade

Written by the grader from the card's `statement:` field, its two Scope
paragraphs, and the Section 8 recipe (library page and paper extract). Nothing
here is copied from the corpus's Lean files except the names it compares
against.

* P1 prints the elaborated statement parts.
* P2 runs the reviewer's suggested one-line checks.
* P3 proves that `Nat.nthRoot 6` is the real floor sixth root and that
  `Nat.clog 2` is the real ceiling base-2 logarithm on positive inputs.
* P4 proves the two truncated subtractions in the recipe never truncate in a
  way that differs from the paper's integer reading.
* P5 transcribes the Section 8 recipe symbol by symbol (with the paper's own
  integer readings of `(.)_+` and `t(u)`) and proves it equal to
  `densityConstant` and `cutoff`.
* P6 transcribes the prose statement and proves it equivalent to
  `Collatz.L715.statement`.
* P7 checks spot values of the counted predicate (the start 1 at time 0, the
  start 0 excluded, the start 3 at time 7).

The files in `mutations/` each change one clause of these transcriptions; each
must fail, so every leg above has an input that makes it fail.
-/

namespace L715Grade

open Collatz

/-! ## P1. Elaborated statement parts -/

set_option pp.numericTypes true in
#print Collatz.L715.sharpCountingBound
set_option pp.numericTypes true in
#print Collatz.L715.fastConvergent
#print Collatz.L715.countBelow
#print Collatz.L715.coefficientPositive
#print Collatz.L715.cutoffPositive
#print Collatz.L715.statement

/-! ## P2. The reviewer's one-line checks -/

#eval (Nat.nthRoot 6 64, Nat.nthRoot 6 63, Nat.clog 2 5, Nat.clog 2 4, Nat.clog 2 1)
example : Nat.nthRoot 6 64 = 2 := by decide
example : Nat.nthRoot 6 63 = 1 := by decide

/-! ## P3. Floor sixth root and ceiling base-2 logarithm -/

/-- `Nat.nthRoot 6 a = ⌊a^(1/6)⌋`, the paper's floor root. -/
theorem nthRoot_six_eq_floor (a : ℕ) :
    Nat.nthRoot 6 a = ⌊(a : ℝ) ^ ((1 : ℝ) / 6)⌋₊ := by
  set r := Nat.nthRoot 6 a
  have h1 : r ^ 6 ≤ a := Nat.pow_nthRoot_le_iff.mpr (Or.inl (by norm_num))
  have h2 : a < (r + 1) ^ 6 := Nat.lt_pow_nthRoot_add_one (by norm_num) a
  have root : ∀ x : ℝ, 0 ≤ x → (x ^ 6) ^ ((1 : ℝ) / 6) = x := by
    intro x hx
    rw [← Real.rpow_natCast, ← Real.rpow_mul hx]
    norm_num
  symm
  rw [Nat.floor_eq_iff (by positivity)]
  constructor
  · calc (r : ℝ) = ((r : ℝ) ^ 6) ^ ((1 : ℝ) / 6) := (root _ (by positivity)).symm
      _ ≤ (a : ℝ) ^ ((1 : ℝ) / 6) :=
        Real.rpow_le_rpow (by positivity) (by exact_mod_cast h1) (by norm_num)
  · calc (a : ℝ) ^ ((1 : ℝ) / 6) < (((r : ℝ) + 1) ^ 6) ^ ((1 : ℝ) / 6) :=
          Real.rpow_lt_rpow (by positivity) (by exact_mod_cast h2) (by norm_num)
      _ = (r : ℝ) + 1 := root _ (by positivity)

/-- `Nat.clog 2 u = ⌈log₂ u⌉` for every positive natural `u`, the paper's `ℓ`. -/
theorem clog_two_eq_ceil_logb (u : ℕ) (hu : 1 ≤ u) :
    Nat.clog 2 u = ⌈Real.logb 2 (u : ℝ)⌉₊ := by
  rcases Nat.eq_or_lt_of_le hu with h | h
  · subst h
    simp [Nat.clog_one_right]
  set k := Nat.clog 2 u
  have hle : u ≤ 2 ^ k := Nat.le_pow_clog (by norm_num) u
  have hlt : 2 ^ (k - 1) < u := Nat.pow_pred_clog_lt_self (by norm_num) h
  have hk : k ≠ 0 := by
    intro h0
    rw [h0, pow_zero] at hle
    omega
  have hu0 : (0 : ℝ) < u := by exact_mod_cast (by omega : 0 < u)
  symm
  rw [Nat.ceil_eq_iff hk]
  constructor
  · rw [Real.lt_logb_iff_rpow_lt (by norm_num) hu0, Real.rpow_natCast]
    exact_mod_cast hlt
  · rw [Real.logb_le_iff_le_rpow (by norm_num) hu0, Real.rpow_natCast]
    exact_mod_cast hle

/-! ## P4. The recipe's subtractions -/

/-- `t(u) = 2u - ⌊19u/12⌋` never truncates in natural numbers. -/
theorem t_exact (u : ℕ) :
    ((2 * u - 19 * u / 12 : ℕ) : ℤ) = 2 * (u : ℤ) - ((19 * u / 12 : ℕ) : ℤ) := by
  have h : 19 * u / 12 ≤ 2 * u := by omega
  rw [Nat.cast_sub h, Nat.cast_mul, Nat.cast_ofNat]

/-- Natural subtraction `v - 78` is the paper's `(v - 78)_+ = max(v - 78, 0)`. -/
theorem sub78_eq_posPart (v : ℕ) : ((v - 78 : ℕ) : ℤ) = max ((v : ℤ) - 78) 0 := by
  omega

/-! ## P5. The Section 8 recipe, transcribed from the paper

Each recipe quantity is written as a function of the recipe's free inputs (the
exponents `E_*`, `L_*` in Section 8.1; the floor `b` and coefficient `C` in
Section 8.2), so that its equality with the corpus definition is checked for
every input by unfolding alone. The paper's fixed inputs are substituted at
the end. Exponents with literal bases and exponents (such as `8 ^ 32768`) may
be evaluated exactly; the threshold below only allows that. -/

set_option exponentiation.threshold 40000

namespace Recipe

/-! Section 8.1 display, with `E_*` and `L_*` as inputs `Es` and `Ls`. -/
def Astar : ℕ := 6409
def Tstar (Es : ℕ) : ℕ := 10 * Astar * 2 ^ (3 * Es)
def Rstar (Es : ℕ) : ℕ := 2 ^ Es * (Tstar Es + 3 * (8192 + 3) + 1) + 1
def g (Es t : ℕ) : ℕ := t + 10 * 8 ^ 32768 * (t + 1) ^ 3 + 1 + Tstar Es
/-- `P_* = g^(R_* - 1)(T_*)`, exactly `R_* - 1` compositions. -/
def Pstar (Es : ℕ) : ℕ := (g Es)^[Rstar Es - 1] (Tstar Es)
def P (Es : ℕ) : ℕ := Pstar Es + 1
def Sstar (Es : ℕ) : ℕ := 2 ^ 34 * (Pstar Es + 1)
def D1 (Es : ℕ) : ℕ := (128 * Astar * 2 ^ (3 * Es)) ^ 2 + 2
def Dpt (Es Ls : ℕ) : ℕ := 2 * (D1 Es + Ls ^ 2 + 1) + 4
def Dexp (Es : ℕ) : ℕ := 2 ^ (8192 * Astar * 2 ^ (3 * Es))
def D2 (Es Ls : ℕ) : ℕ := max (Dpt Es Ls) (max (Dexp Es) 2)
def Dsc (Es : ℕ) : ℕ :=
  2 + P Es + Pstar Es ^ 10 + (8 ^ 32768 * (1 + Pstar Es) ^ 3) ^ 3 + (100 * Sstar Es) ^ 2
def Dbad (Es : ℕ) : ℕ := (2 ^ 38 * Astar) ^ 2 + 2 ^ 38 * (P Es + 65)
def D3 (Es : ℕ) : ℕ := max 1 (max (Dsc Es) (Dbad Es))
def Dstar (Es Ls : ℕ) : ℕ := max (D1 Es) (max (D2 Es Ls) (D3 Es))
def Cstar (Es Ls : ℕ) : ℕ := (32 * Astar * Dstar Es Ls) ^ Astar
/-- `C = 2 C_* 20^6409 + 2 + 2^481`, read left to right. -/
def CAt (Es Ls : ℕ) : ℕ := 2 * Cstar Es Ls * 20 ^ 6409 + 2 + 2 ^ 481
/-- The paper's `C`, at `E_* = 2^170` and `L_* = 2^80`. -/
def C : ℕ := CAt (2 ^ 170) (2 ^ 80)

/-! Section 8.2, equations (8.1)-(8.6), with `b` and `C` as inputs. -/
/-- `ℓ(u) = ⌈log₂ u⌉` on positive integers (P3). -/
def ell (u : ℕ) : ℕ := Nat.clog 2 u
def F (b C : ℕ) : ℕ := 2 ^ 467 * b * 16 ^ b * (C + 1)
def N (b C : ℕ) : ℕ := 20000 * (ell (F b C) + 64)
def Nt (b C : ℕ) : ℕ := 20000 * (ell (21 * F b C) + 96)
def beta (b : ℕ) : ℕ → ℕ
  | 0 => b
  | j + 1 => beta b j + beta b j / 100
def Q : ℕ → ℕ → ℕ → ℕ
  | _, k, 0 => k
  | u, k, j + 1 => u + 3 * u / 5 + Q (u + u / 100) k j
def q (b C : ℕ) : ℕ := Q b (beta b (N b C) / 4) (N b C)
/-- The paper's calligraphic `M` (the library page's `M_bound`). -/
def Mcal (b C : ℕ) : ℕ := 4 ^ (2 * b + 1 + 3 ^ q b C)
/-- `m = ⌊(88 M C)^(1/6)⌋ + 1` (P3 gives the floor root). -/
def m (b C : ℕ) : ℕ := Nat.nthRoot 6 (88 * Mcal b C * C) + 1
/-- `J = max(N + N_t, 200 (ℓ(m) - 78)_+, 20·10^9)`, the positive part taken in `ℤ`. -/
def J (b C : ℕ) : ℕ :=
  max (N b C + Nt b C) (max (200 * max ((ell (m b C) : ℤ) - 78) 0).toNat (20 * 10 ^ 9))
/-- `t(u) = 2u - ⌊19u/12⌋`, taken in `ℤ`. -/
def t (u : ℕ) : ℤ := 2 * (u : ℤ) - ((19 * u / 12 : ℕ) : ℤ)
def E (b : ℕ) : ℕ → ℤ
  | 0 => 0
  | j + 1 => E b j + 17 + ((j / 100 : ℕ) : ℤ) + t (beta b j)
/-- `B = E(J) + ⌊2 β(J) / 3⌋`, in `ℤ`. -/
def B (b C : ℕ) : ℤ := E b (J b C) + ((2 * beta b (J b C) / 3 : ℕ) : ℤ)
/-- `c = 3 / (256 M 2^m)`, rational division. -/
def cAt (b C : ℕ) : ℚ := 3 / (256 * (Mcal b C : ℚ) * 2 ^ m b C)
/-- `X0 = 32 (2^B M + 1)`; `B` is a nonnegative integer exponent. -/
def X0At (b C : ℕ) : ℕ := 32 * (2 ^ (B b C).toNat * Mcal b C + 1)

/-- The paper's `b = 2^80`. -/
def b : ℕ := 2 ^ 80
/-- The paper's `c` and `X0`. -/
def c : ℚ := cAt b C
def X0 : ℕ := X0At b C

end Recipe

/-- Every `ℓ` argument in the recipe is positive whenever `b ≥ 1`: `F`, `21 F`,
and `m = ⌊.⌋ + 1`. -/
theorem ell_args_pos (b C : ℕ) (hb : 0 < b) :
    0 < Recipe.F b C ∧ 0 < 21 * Recipe.F b C ∧ 0 < Recipe.m b C := by
  unfold Recipe.F Recipe.m
  refine ⟨by positivity, by positivity, by omega⟩

example : 0 < Recipe.b := by unfold Recipe.b; norm_num

open Collatz.L715

/-! Section 8.1 against the corpus, for every `E_*` and `L_*`. -/

theorem Pstar_eq (Es : ℕ) : Recipe.Pstar Es = renewalPmax Es := rfl

theorem Dstar_eq (Es Ls : ℕ) : Recipe.Dstar Es Ls = renewalThreshold Es Ls := by
  unfold Recipe.Dstar Recipe.D1 Recipe.D2 Recipe.D3 Recipe.Dpt Recipe.Dexp Recipe.Dsc
    Recipe.Dbad Recipe.P Recipe.Sstar
  rw [Pstar_eq]
  -- Left besides delta: `8 ^ 32768` against the corpus's `8 ^ (4 * 8192)`.
  rfl

theorem CAt_eq (Es Ls : ℕ) :
    Recipe.CAt Es Ls = mixingCoefficientAt (primitiveCoefficientAt Es Ls) := by
  unfold Recipe.CAt Recipe.Cstar mixingCoefficientAt primitiveCoefficientAt
  -- The paper's `2 C_* 20^6409` reads `(2 C_*) 20^6409`; the corpus groups
  -- `2 (C_* 20^6409)`.
  rw [Dstar_eq, Nat.mul_assoc 2]
  rfl

theorem C_eq : Recipe.C = mixingCoefficient := by
  unfold Recipe.C mixingCoefficient primitiveCoefficient
  rw [CAt_eq]

/-! Section 8.2 against the corpus, for every `b` and `C`. -/

theorem beta_eq (b j : ℕ) : Recipe.beta b j = seedFloor b j := by
  induction j with
  | zero => rfl
  | succ j ih => simp only [Recipe.beta, seedFloor, ih]

theorem Q_eq (j : ℕ) : ∀ u k, Recipe.Q u k j = backwardConductor u k j := by
  induction j with
  | zero => intro u k; rfl
  | succ j ih => intro u k; simp only [Recipe.Q, backwardConductor, ih]

theorem E_eq (b j : ℕ) : Recipe.E b j = (ternaryAccumulatedExponent b j : ℤ) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    simp only [Recipe.E, ternaryAccumulatedExponent, ih, Recipe.t, beta_eq,
      ternaryGrowthExponent, Nat.cast_add, Nat.cast_ofNat, t_exact]

theorem N_eq (b C : ℕ) : Recipe.N b C = seedGeneration b C := by
  unfold Recipe.N Recipe.ell Recipe.F seedGeneration coreEnvelope
  rfl

theorem Nt_eq (b C : ℕ) : Recipe.Nt b C = terminalStart b C 0 := by
  unfold Recipe.Nt Recipe.ell Recipe.F terminalStart coreEnvelope
  rw [Nat.zero_add]

theorem Mcal_eq (b C : ℕ) : Recipe.Mcal b C = seedRootBound b (seedGeneration b C) := by
  unfold Recipe.Mcal Recipe.q seedRootBound onePeriodRootBound exactSeedConductor
  rw [Q_eq, beta_eq, N_eq]

theorem m_eq (b C : ℕ) :
    Recipe.m b C = unitSeedConductor (seedRootBound b (seedGeneration b C)) C := by
  unfold Recipe.m unitSeedConductor
  rw [Mcal_eq]

theorem J_eq (b C : ℕ) : Recipe.J b C = publicGeneration b C (seedGeneration b C)
    (unitSeedConductor (seedRootBound b (seedGeneration b C)) C) := by
  unfold Recipe.J publicGeneration goodMarkedStart roomStart
  rw [← m_eq, ← Nt_eq, ← N_eq, Recipe.ell, ← sub78_eq_posPart]
  have h : ∀ v : ℕ, (200 * ((v : ℕ) : ℤ)).toNat = 200 * v := by intro v; omega
  rw [h]

theorem B_eq (b C : ℕ) : Recipe.B b C = ((ternaryAccumulatedExponent b (Recipe.J b C)
    + 2 * seedFloor b (Recipe.J b C) / 3 : ℕ) : ℤ) := by
  unfold Recipe.B
  rw [E_eq, beta_eq, Nat.cast_add]

theorem cAt_eq (b C : ℕ) : Recipe.cAt b C = densityConstantAt b C := by
  unfold Recipe.cAt densityConstantAt
  simp only [Nat.cast_pow, Nat.cast_ofNat]
  rw [m_eq, Mcal_eq]

theorem X0At_eq (b C : ℕ) : Recipe.X0At b C = cutoffAt b C := by
  unfold Recipe.X0At cutoffAt publicCutoff ternaryIntervalHeight
  rw [B_eq, Int.toNat_natCast, J_eq, Mcal_eq]

/-! The paper's fixed inputs. -/

/-- The recipe's `c` is the corpus's `densityConstant`. -/
theorem c_eq : Recipe.c = densityConstant := by
  unfold Recipe.c densityConstant Recipe.b densityFloor
  rw [cAt_eq, C_eq]

/-- The recipe's `X0` is the corpus's `cutoff`. -/
theorem X0_eq : Recipe.X0 = cutoff := by
  unfold Recipe.X0 cutoff Recipe.b densityFloor
  rw [X0At_eq, C_eq]

/-! ## P6. The prose statement, transcribed, and its equivalence -/

/-- The prose map: `C(n) = n/2` for even `n`, `3n + 1` for odd `n`. -/
def proseMap (n : ℕ) : ℕ := if Even n then n / 2 else 3 * n + 1

theorem proseMap_eq : proseMap = collatzC := by
  funext n
  unfold proseMap collatzC
  simp only [Nat.even_iff]

/-- `#{n ∈ ℕ : 1 ≤ n < X, ∃ k ∈ ℕ, k ≤ (523/50) log n ∧ C^k(n) = 1}`, natural log. -/
noncomputable def proseCount (X : ℕ) : ℕ := by
  classical
  exact ((Finset.Ico 1 X).filter
    (fun n : ℕ => ∃ k : ℕ, (k : ℝ) ≤ (523 / 50 : ℚ) * Real.log (n : ℝ) ∧ proseMap^[k] n = 1)).card

/-- The prose: `c > 0`, `X0 > 0`, and the count is at least `c X` for every `X ≥ X0`. -/
def proseStatement : Prop :=
  Recipe.c > 0 ∧ Recipe.X0 > 0 ∧
    ∀ X : ℕ, X ≥ Recipe.X0 → (proseCount X : ℝ) ≥ (Recipe.c : ℝ) * (X : ℝ)

theorem count_eq (X : ℕ) : proseCount X = countBelow (523 / 50) X := by
  classical
  unfold proseCount countBelow
  rw [Nat.count_eq_card_filter_range]
  apply congrArg Finset.card
  ext n
  rw [Finset.mem_filter, Finset.mem_filter, Finset.mem_Ico, Finset.mem_range]
  simp only [fastConvergent, proseMap_eq]
  push_cast
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    exact ⟨h2, by omega, h3⟩
  · rintro ⟨h1, h2, h3⟩
    exact ⟨⟨by omega, h1⟩, h3⟩

/-- The grader's transcription of the prose is equivalent to `Collatz.L715.statement`. -/
theorem statement_iff_prose : Collatz.L715.statement ↔ proseStatement := by
  unfold Collatz.L715.statement coefficientPositive cutoffPositive sharpCountingBound
    proseStatement
  simp only [c_eq, X0_eq, count_eq, gt_iff_lt, ge_iff_le]

#print axioms statement_iff_prose
#print axioms c_eq
#print axioms X0_eq
#print axioms nthRoot_six_eq_floor
#print axioms clog_two_eq_ceil_logb

/-! ## P7. Spot values of the predicate the count uses -/

/-- `1` qualifies at time `0`; `0` never qualifies. -/
example : Collatz.L715.fastConvergent (523 / 50) 1 := ⟨by norm_num, 0, by simp, rfl⟩
example : ¬ Collatz.L715.fastConvergent (523 / 50) 0 := fun h => absurd h.1 (by norm_num)

/-- `3` reaches `1` in exactly 7 ordinary steps (3 10 5 16 8 4 2 1). -/
example : collatzC^[7] 3 = 1 := by decide
example : ∀ k < 7, collatzC^[k] 3 ≠ 1 := by decide

end L715Grade
