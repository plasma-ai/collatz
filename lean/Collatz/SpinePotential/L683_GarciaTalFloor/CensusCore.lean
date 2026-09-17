/-
The probability-free binomial tail bound behind the L683 census.

The census needs one estimate: the binomial upper tail at displacement `N/20`.
A Hoeffding route through Mathlib's measure-theoretic stack
(`measure_sum_range_ge_le_of_iIndepFun`, sub-Gaussian MGFs) would prove it, but
no probability space is needed: the statement is a pure `Nat.choose`
inequality. This file proves that inequality with `Finset` sums, the binomial
theorem, and `Real.cosh_le_exp_half_sq` only.

Plain `namespace Collatz`, Mathlib-only imports, no claim surface.
-/
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series

namespace Collatz

open Finset Real

/-- The binomial generating identity, in the weighted form the tail bound uses. -/
theorem sum_choose_mul_exp (N : ℕ) (t : ℝ) :
    ∑ q ∈ range (N + 1), (N.choose q : ℝ) * exp ((q : ℝ) * t)
      = (1 + exp t) ^ N := by
  rw [add_comm (1 : ℝ) (exp t), add_pow]
  refine Finset.sum_congr rfl fun q _ => ?_
  rw [one_pow, mul_one, ← Real.exp_nat_mul]
  ring

/-- `1 + e^t` split symmetrically about `t/2` — the step that turns the
generating function into a hyperbolic cosine. -/
theorem one_add_exp_eq (t : ℝ) :
    1 + exp t = exp (t / 2) * (exp (t / 2) + exp (-(t / 2))) := by
  have h1 : exp (t / 2) * exp (t / 2) = exp t := by
    rw [← Real.exp_add]; ring_nf
  have h2 : exp (t / 2) * exp (-(t / 2)) = 1 := by
    rw [← Real.exp_add]; simp
  rw [mul_add, h1, h2, add_comm]

/-- The Hoeffding lemma in elementary form: `e^u + e^{-u} ≤ 2 e^{u²/2}`. -/
theorem exp_add_exp_neg_le (u : ℝ) : exp u + exp (-u) ≤ 2 * exp (u ^ 2 / 2) := by
  have h := Real.cosh_le_exp_half_sq u
  rw [Real.cosh_eq] at h
  linarith

/-- **The census core.** The binomial upper tail at displacement `N/20`:

`∑_{q : 20q ≥ 11N} C(N,q) ≤ 2^N e^{-N/200}`.

This is exactly the inequality the census uses to bound its exceptional set of
high-parity starts (`o3d_highParityStarts_cast_le` in `CensusAssembly.lean`),
and it is proved here with no probability space, no measure, and no
independence hypothesis — only the binomial theorem and `cosh u ≤ e^{u²/2}`.
The exponent `-N/200` is exactly sharp for this route: `t = 1/5` gives
`t²/8 - t/20 = 1/200 - 1/100 = -1/200`. -/
theorem binomial_upper_tail_le (N : ℕ) :
    ∑ q ∈ range (N + 1) with 11 * N ≤ 20 * q, (N.choose q : ℝ)
      ≤ 2 ^ N * exp (-(N : ℝ) / 200) := by
  classical
  set t : ℝ := 1 / 5 with ht
  set c : ℝ := 11 * (N : ℝ) / 20 with hc
  have htpos : (0:ℝ) < t := by rw [ht]; norm_num
  -- (1) on the tail the exponential weight is at least one
  have step1 : ∑ q ∈ range (N + 1) with 11 * N ≤ 20 * q, (N.choose q : ℝ)
      ≤ ∑ q ∈ range (N + 1) with 11 * N ≤ 20 * q,
          (N.choose q : ℝ) * exp ((q : ℝ) * t - c * t) := by
    refine Finset.sum_le_sum fun q hq => ?_
    have hq' : 11 * N ≤ 20 * q := (Finset.mem_filter.1 hq).2
    have hqR : (11 : ℝ) * (N : ℝ) ≤ 20 * (q : ℝ) := by exact_mod_cast hq'
    have hqc : c ≤ (q : ℝ) := by rw [hc]; linarith
    have hone : (1:ℝ) ≤ exp ((q : ℝ) * t - c * t) := by
      refine Real.one_le_exp ?_
      nlinarith
    nlinarith [Nat.cast_nonneg (α := ℝ) (N.choose q)]
  -- (2) extend the sum to the full range: all terms are nonnegative
  have step2 : ∑ q ∈ range (N + 1) with 11 * N ≤ 20 * q,
        (N.choose q : ℝ) * exp ((q : ℝ) * t - c * t)
      ≤ ∑ q ∈ range (N + 1), (N.choose q : ℝ) * exp ((q : ℝ) * t - c * t) := by
    refine Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) ?_
    intro i _ _
    positivity
  -- (3) factor the constant weight out and apply the binomial theorem
  have step3 : ∑ q ∈ range (N + 1), (N.choose q : ℝ) * exp ((q : ℝ) * t - c * t)
      = exp (-(c * t)) * (1 + exp t) ^ N := by
    rw [← sum_choose_mul_exp N t, Finset.mul_sum]
    refine Finset.sum_congr rfl fun q _ => ?_
    rw [show (q : ℝ) * t - c * t = -(c * t) + (q : ℝ) * t from by ring, Real.exp_add]
    ring
  -- (4) the Hoeffding step
  have step4 : (1 + exp t) ^ N
      ≤ exp ((N : ℝ) * t / 2) * (2 ^ N * exp ((N : ℝ) * t ^ 2 / 8)) := by
    rw [one_add_exp_eq t, mul_pow]
    have hleft : exp (t / 2) ^ N = exp ((N : ℝ) * t / 2) := by
      rw [← Real.exp_nat_mul]; ring_nf
    have hright : (exp (t / 2) + exp (-(t / 2))) ^ N
        ≤ 2 ^ N * exp ((N : ℝ) * t ^ 2 / 8) := by
      have hbase := exp_add_exp_neg_le (t / 2)
      have hnn : (0:ℝ) ≤ exp (t / 2) + exp (-(t / 2)) := by positivity
      calc (exp (t / 2) + exp (-(t / 2))) ^ N
          ≤ (2 * exp ((t / 2) ^ 2 / 2)) ^ N := by gcongr
        _ = 2 ^ N * (exp ((t / 2) ^ 2 / 2)) ^ N := by rw [mul_pow]
        _ = 2 ^ N * exp ((N : ℝ) * t ^ 2 / 8) := by
            rw [← Real.exp_nat_mul]; ring_nf
    rw [hleft]
    have hposl : (0:ℝ) < exp ((N : ℝ) * t / 2) := Real.exp_pos _
    exact mul_le_mul_of_nonneg_left hright (le_of_lt hposl)
  -- (5) the exponents cancel exactly to -N/200
  have hexp : -(c * t) + ((N : ℝ) * t / 2) + ((N : ℝ) * t ^ 2 / 8) = -(N : ℝ) / 200 := by
    rw [hc, ht]; ring
  have step5 : exp (-(c * t)) * (exp ((N : ℝ) * t / 2) * (2 ^ N * exp ((N : ℝ) * t ^ 2 / 8)))
      = 2 ^ N * exp (-(N : ℝ) / 200) := by
    rw [← hexp, Real.exp_add, Real.exp_add]
    ring
  calc ∑ q ∈ range (N + 1) with 11 * N ≤ 20 * q, (N.choose q : ℝ)
      ≤ ∑ q ∈ range (N + 1) with 11 * N ≤ 20 * q,
          (N.choose q : ℝ) * exp ((q : ℝ) * t - c * t) := step1
    _ ≤ ∑ q ∈ range (N + 1), (N.choose q : ℝ) * exp ((q : ℝ) * t - c * t) := step2
    _ = exp (-(c * t)) * (1 + exp t) ^ N := step3
    _ ≤ exp (-(c * t)) * (exp ((N : ℝ) * t / 2) * (2 ^ N * exp ((N : ℝ) * t ^ 2 / 8))) := by
        exact mul_le_mul_of_nonneg_left step4 (le_of_lt (Real.exp_pos _))
    _ = 2 ^ N * exp (-(N : ℝ) / 200) := step5

#print axioms binomial_upper_tail_le

end Collatz
