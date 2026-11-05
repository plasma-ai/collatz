import Mathlib.NumberTheory.LSeries.PrimesInAP
import Mathlib.NumberTheory.LSeries.SumCoeff
import Mathlib.NumberTheory.Chebyshev
import Mathlib.MeasureTheory.Integral.IntegralEqImproper
import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals

/-!
# Prime intervals: the Laplace transform of Chebyshev's function

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. These modules prove `PrimeIntervals` from Mathlib, replacing
the source page's premise on primes in short intervals (Dusart's Proposition
6.8): a Wiener–Ikehara argument with the Fejér kernel gives `ψ x ~ x`.

This module sets up the analytic input. `chebE t = ψ (e ^ t) e ^ (-t)` is the
normalized Chebyshev function on the logarithmic scale; it vanishes for
`t ≤ 0` and is bounded by Chebyshev's estimate. For `re s > 1` its Laplace
transform is `L(Λ, s) / s`, by Mathlib's partial-summation formula for
L-series, so `chebE - 1` has Laplace transform `chebH s = (G s - 1) / s`,
where `G s = L(Λ, s) - 1 / (s - 1)` is Mathlib's auxiliary function from
Dirichlet's theorem (`LFunctionResidueClassAux` for the residue class mod
`1`). `G`, and therefore `chebH`, is continuous on the closed half-plane
`re s ≥ 1`; this is the whole of the analytic input.
-/

namespace Collatz.CtFiniteOrbits

open Real Chebyshev MeasureTheory Set Filter Asymptotics
open scoped Topology

/-- The normalized Chebyshev function on the logarithmic scale. -/
noncomputable def chebE (t : ℝ) : ℝ := ψ (exp t) * exp (-t)

/-- `L(Λ, s) - 1 / (s - 1)`, continued to `re s ≥ 1`. -/
noncomputable def chebG (s : ℂ) : ℂ :=
  ArithmeticFunction.vonMangoldt.LFunctionResidueClassAux (0 : ZMod 1) s

/-- The Laplace transform of `chebE - 1`, continued to `re s ≥ 1`. -/
noncomputable def chebH (s : ℂ) : ℂ := (chebG s - 1) / s

/-- Chebyshev's constant bounding `chebE`. -/
noncomputable def chebB : ℝ := log 4 + 4

theorem chebB_pos : 0 < chebB := by
  unfold chebB
  have : 0 < log 4 := log_pos (by norm_num)
  linarith

theorem chebE_nonneg (t : ℝ) : 0 ≤ chebE t :=
  mul_nonneg (psi_nonneg _) (exp_pos _).le

theorem chebE_le (t : ℝ) : chebE t ≤ chebB := by
  unfold chebE chebB
  have h := psi_le_const_mul_self (exp_pos t).le
  calc ψ (exp t) * exp (-t) ≤ (log 4 + 4) * exp t * exp (-t) :=
        mul_le_mul_of_nonneg_right h (exp_pos _).le
    _ = log 4 + 4 := by rw [mul_assoc, ← exp_add, add_neg_cancel, exp_zero, mul_one]

theorem chebE_eq_zero {t : ℝ} (ht : t ≤ 0) : chebE t = 0 := by
  unfold chebE
  rw [psi_eq_zero_of_le_one (exp_le_one_iff.mpr ht), zero_mul]

theorem abs_chebE_le (t : ℝ) : |chebE t| ≤ chebB := by
  rw [abs_of_nonneg (chebE_nonneg t)]
  exact chebE_le t

/-- The monotonicity of `ψ` on the logarithmic scale. -/
theorem chebE_mul_exp_mono {t t' : ℝ} (h : t ≤ t') :
    chebE t * exp t ≤ chebE t' * exp t' := by
  unfold chebE
  simp only [mul_assoc, ← exp_add, neg_add_cancel, exp_zero, mul_one]
  exact psi_mono (exp_le_exp.mpr h)

theorem measurable_chebE : Measurable chebE :=
  (psi_mono.measurable.comp measurable_exp).mul (measurable_exp.comp measurable_neg)

theorem continuousOn_chebG : ContinuousOn chebG {s | 1 ≤ s.re} :=
  ArithmeticFunction.vonMangoldt.continuousOn_LFunctionResidueClassAux _

theorem continuousOn_chebH : ContinuousOn chebH {s | 1 ≤ s.re} := by
  refine (continuousOn_chebG.sub continuousOn_const).div continuousOn_id fun s hs => ?_
  intro h
  subst h
  norm_num at hs

/-- The von Mangoldt function restricted to the residue class `0` mod `1` is
the von Mangoldt function. -/
theorem residueClass_zmod_one (n : ℕ) :
    ArithmeticFunction.vonMangoldt.residueClass (0 : ZMod 1) n =
      ArithmeticFunction.vonMangoldt n := by
  simp [ArithmeticFunction.vonMangoldt.residueClass, Subsingleton.elim (n : ZMod 1) 0]

theorem chebG_eq {s : ℂ} (hs : 1 < s.re) :
    chebG s = LSeries (fun n => (ArithmeticFunction.vonMangoldt n : ℂ)) s - 1 / (s - 1) := by
  have h := ArithmeticFunction.vonMangoldt.eqOn_LFunctionResidueClassAux
    (q := 1) (a := 0) (isUnit_zero_iff.mpr (Subsingleton.elim _ _))
    (show s ∈ {s : ℂ | 1 < s.re} from hs)
  simp only [Nat.totient_one, Nat.cast_one, inv_one] at h
  rw [chebG, h]
  congr 2
  funext n
  rw [residueClass_zmod_one]

theorem sum_Icc_vonMangoldt (x : ℝ) :
    ∑ k ∈ Finset.Icc 1 ⌊x⌋₊, (ArithmeticFunction.vonMangoldt k : ℂ) = (ψ x : ℂ) := by
  rw [psi, Complex.ofReal_sum, ← Finset.Icc_add_one_left_eq_Ioc, zero_add]

theorem psi_isBigO :
    (fun n : ℕ => ∑ k ∈ Finset.Icc 1 n, ArithmeticFunction.vonMangoldt k) =O[atTop]
      fun n : ℕ => (n : ℝ) ^ (1 : ℝ) := by
  refine IsBigO.of_bound chebB (Eventually.of_forall fun n => ?_)
  have h := psi_le_const_mul_self (Nat.cast_nonneg n)
  rw [psi, Nat.floor_natCast, ← Finset.Icc_add_one_left_eq_Ioc] at h
  rw [Real.rpow_one, Real.norm_eq_abs, Real.norm_eq_abs,
    abs_of_nonneg (Finset.sum_nonneg fun _ _ => ArithmeticFunction.vonMangoldt_nonneg),
    abs_of_nonneg (Nat.cast_nonneg n)]
  exact h

theorem integrableOn_cexp {s : ℂ} (hs : 1 < s.re) :
    IntegrableOn (fun t : ℝ => Complex.exp (-(s - 1) * t)) (Ioi 0) :=
  integrableOn_exp_mul_complex_Ioi (by simp; linarith) 0

theorem integrableOn_chebE_cexp {s : ℂ} (hs : 1 < s.re) :
    IntegrableOn (fun t : ℝ => (chebE t : ℂ) * Complex.exp (-(s - 1) * t)) (Ioi 0) := by
  refine Integrable.mono' ((integrableOn_cexp hs).norm.const_mul chebB) ?_ ?_
  · exact (Complex.measurable_ofReal.comp measurable_chebE).aestronglyMeasurable.mul
      (integrableOn_cexp hs).aestronglyMeasurable
  · refine Eventually.of_forall fun t => ?_
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]
    exact mul_le_mul_of_nonneg_right (abs_chebE_le t) (norm_nonneg _)

/-- The Laplace transform of `chebE` is `L(Λ, s) / s`. -/
theorem laplace_chebE {s : ℂ} (hs : 1 < s.re) :
    ∫ t in Ioi (0 : ℝ), (chebE t : ℂ) * Complex.exp (-(s - 1) * t) =
      LSeries (fun n => (ArithmeticFunction.vonMangoldt n : ℂ)) s / s := by
  have hs0 : s ≠ 0 := by
    rintro rfl
    norm_num at hs
  have hL := LSeries_eq_mul_integral_of_nonneg (fun n => ArithmeticFunction.vonMangoldt n)
    zero_le_one (by simpa using hs) psi_isBigO fun n => ArithmeticFunction.vonMangoldt_nonneg
  rw [hL, mul_div_cancel_left₀ _ hs0, ← exp_zero, ← integral_comp_exp_Ioi]
  refine setIntegral_congr_fun measurableSet_Ioi fun t _ => ?_
  have hlog : Complex.log ((exp t : ℝ) : ℂ) = t := by
    rw [← Complex.ofReal_log (exp_pos t).le, log_exp]
  rw [sum_Icc_vonMangoldt, Complex.cpow_def_of_ne_zero (by exact_mod_cast (exp_pos t).ne'), hlog,
    chebE, Complex.real_smul, Complex.ofReal_mul, Complex.ofReal_exp, Complex.ofReal_exp]
  have e1 : Complex.exp (-(t : ℂ)) * Complex.exp (-(s - 1) * t) =
      Complex.exp t * Complex.exp (t * -(s + 1)) := by
    rw [← Complex.exp_add, ← Complex.exp_add]
    ring_nf
  rw [Complex.ofReal_neg, mul_assoc, e1]
  ring

/-- The Laplace transform of `chebE - 1` is `chebH`. -/
theorem laplace_chebH {s : ℂ} (hs : 1 < s.re) :
    ∫ t in Ioi (0 : ℝ), ((chebE t : ℂ) - 1) * Complex.exp (-(s - 1) * t) = chebH s := by
  have hs0 : s ≠ 0 := by
    rintro rfl
    norm_num at hs
  have hs1 : s - 1 ≠ 0 := by
    intro h
    rw [sub_eq_zero] at h
    subst h
    norm_num at hs
  simp_rw [sub_mul, one_mul]
  rw [integral_sub (integrableOn_chebE_cexp hs) (integrableOn_cexp hs), laplace_chebE hs,
    integral_exp_mul_complex_Ioi (by simp; linarith) 0, chebH, chebG_eq hs]
  simp only [Complex.ofReal_zero, mul_zero, Complex.exp_zero]
  field_simp
  ring

end Collatz.CtFiniteOrbits
