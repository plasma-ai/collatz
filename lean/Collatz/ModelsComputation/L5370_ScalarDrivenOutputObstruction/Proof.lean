/-
Collatz/ModelsComputation/L5370_ScalarDrivenOutputObstruction/Proof.lean -- proof of
claim L5370.

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5370_scalar_driven_output_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Scalar part: with `D0 = k0 + c(f-1)` and `D1 = k1 + c(t-1)` one has
  `H(2n) = H(n) + D0 Z(n)` and `H(2n+1) = H(n) + D1 Z(n)`, so `H` is
  constant exactly when `D0 = D1 = 0`; the even comparison is `D0 ≥ 0`
  and the odd step `3 -> 5` is `D1 (1-f) ≥ D0`. For `f > 1` the
  nonnegativity of `k0, k1, c` finishes at once; for `f = 1` the odd
  steps `11 -> 17` and `41 -> 62` give `D1 ≥ 0` and `D1 ≤ 0`; for `f < 1`
  the odd steps `2m+1 -> 3m+2` along the family `m = 4 (4^k - 1)/3` (input
  word `(01)^(k-1)001`, output word `1^(2k)0`, closed forms `aSeq`,
  `pSeq`) bound `D1` by the limit `k -> ∞` when `t < 1` and by the
  growth of the all-ones output when `t ≥ 1`.
* Matrix part: the canonical states `st` (`X_1 = a`, `X_2n = F X_n`,
  `X_(2n+1) = T X_n`) are positive, the six carries and three
  leading-unit comparisons normalize a ternary digit
  (`X_(3n+c) ≤ M_c X_n`), and the potential `r X_n` is the scalar `H`
  of the projection `Y = ell X_top`, `Z = X_bottom`; constancy of `H`
  forces both dynamic rows to vanish against the positive states.
* Permutation part: for a permutation `P` the even row `ell P - ell ≥ 0`
  sums to zero, so `ell P = ell`; transitivity makes `ell` constant, and
  then `ell Q = ell` for every permutation `Q`.
-/
import Collatz.ModelsComputation.L5370_ScalarDrivenOutputObstruction.Statement
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Algebra.Field.GeomSum
import Mathlib.Algebra.Order.Field.GeomSum

namespace Collatz.L5370

open Matrix

/-- Induction over the positive integers by appending binary digits. -/
theorem bin_induction {P : ℕ → Prop} (h1 : P 1)
    (h2 : ∀ m, 1 ≤ m → P m → P (2 * m) ∧ P (2 * m + 1)) : ∀ n, 1 ≤ n → P n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    rcases Nat.lt_or_ge n 2 with h | h
    · obtain rfl : n = 1 := by omega
      exact h1
    · have hm : 1 ≤ n / 2 := by omega
      have hP := h2 (n / 2) hm (ih (n / 2) (by omega) hm)
      rcases Nat.even_or_odd' n with ⟨k, hk | hk⟩
      · have e : n / 2 = k := by omega
        rw [e] at hP
        rw [hk]
        exact hP.1
      · have e : n / 2 = k := by omega
        rw [e] at hP
        rw [hk]
        exact hP.2

/-! Scalar part -/

/-- The hypotheses of `scalarDriven` that the proof uses. -/
structure Scalar (f t k0 k1 c z1 : ℝ) (Y Z : ℕ → ℝ) : Prop where
  hf : 0 < f
  ht : 0 < t
  hk0 : 0 ≤ k0
  hk1 : 0 ≤ k1
  hc : 0 ≤ c
  hz : 0 < z1
  z_one : Z 1 = z1
  yE : ∀ n, 1 ≤ n → Y (2 * n) = Y n + k0 * Z n
  yO : ∀ n, 1 ≤ n → Y (2 * n + 1) = Y n + k1 * Z n
  zE : ∀ n, 1 ≤ n → Z (2 * n) = f * Z n
  zO : ∀ n, 1 ≤ n → Z (2 * n + 1) = t * Z n
  even : ∀ n, 1 ≤ n → Y n + c * Z n ≤ Y (2 * n) + c * Z (2 * n)
  odd : ∀ n, 1 ≤ n →
    Y (3 * n + 2) + c * Z (3 * n + 2) ≤ Y (2 * n + 1) + c * Z (2 * n + 1)

section Scalar

variable {f t k0 k1 c z1 : ℝ} {Y Z : ℕ → ℝ}

/-- The output `H = Y + c Z`. -/
def hh (c : ℝ) (Y Z : ℕ → ℝ) (n : ℕ) : ℝ := Y n + c * Z n

theorem Scalar.z_pos (S : Scalar f t k0 k1 c z1 Y Z) : ∀ n, 1 ≤ n → 0 < Z n := by
  refine bin_induction ?_ ?_
  · rw [S.z_one]; exact S.hz
  · intro m hm ih
    rw [S.zE m hm, S.zO m hm]
    exact ⟨mul_pos S.hf ih, mul_pos S.ht ih⟩

theorem Scalar.hh_even (S : Scalar f t k0 k1 c z1 Y Z) {n : ℕ} (hn : 1 ≤ n) :
    hh c Y Z (2 * n) = hh c Y Z n + (k0 + c * (f - 1)) * Z n := by
  unfold hh
  rw [S.yE n hn, S.zE n hn]; ring

theorem Scalar.hh_odd (S : Scalar f t k0 k1 c z1 Y Z) {n : ℕ} (hn : 1 ≤ n) :
    hh c Y Z (2 * n + 1) = hh c Y Z n + (k1 + c * (t - 1)) * Z n := by
  unfold hh
  rw [S.yO n hn, S.zO n hn]; ring

theorem Scalar.d0_nonneg (S : Scalar f t k0 k1 c z1 Y Z) : 0 ≤ k0 + c * (f - 1) := by
  have h := S.even 1 le_rfl
  have h2 := S.hh_even (le_refl 1)
  have hz := S.z_pos 1 le_rfl
  unfold hh at h2
  by_contra hneg
  push Not at hneg
  nlinarith [mul_neg_of_neg_of_pos hneg hz]

/-- The odd step `3 -> 5`: `D1 (1 - f) ≥ D0`. -/
theorem Scalar.step_three (S : Scalar f t k0 k1 c z1 Y Z) :
    k0 + c * (f - 1) ≤ (k1 + c * (t - 1)) * (1 - f) := by
  have h := S.odd 1 le_rfl
  have h3 : hh c Y Z 3 = hh c Y Z 1 + (k1 + c * (t - 1)) * Z 1 := S.hh_odd (le_refl 1)
  have h2 : hh c Y Z 2 = hh c Y Z 1 + (k0 + c * (f - 1)) * Z 1 := S.hh_even (le_refl 1)
  have h5 : hh c Y Z 5 = hh c Y Z 2 + (k1 + c * (t - 1)) * Z 2 :=
    S.hh_odd (n := 2) (by norm_num)
  have hz2 : Z 2 = f * Z 1 := S.zE 1 le_rfl
  have hz := S.z_pos 1 le_rfl
  have h' : hh c Y Z 5 ≤ hh c Y Z 3 := h
  rw [h5, h2, hz2, h3] at h'
  have : 0 ≤ ((k1 + c * (t - 1)) * (1 - f) - (k0 + c * (f - 1))) * Z 1 := by nlinarith
  by_contra hneg
  push Not at hneg
  nlinarith [mul_neg_of_neg_of_pos (sub_neg.mpr hneg) hz]

/-- The integers `(4^(j+1) - 1)/3`, with binary word `(01)^j` after the
leading unit. -/
def aSeq : ℕ → ℕ
  | 0 => 1
  | j + 1 => 4 * aSeq j + 1

/-- The integers `2^(n+1) - 1`, with binary word `1^n` after the leading
unit. -/
def pSeq : ℕ → ℕ
  | 0 => 1
  | n + 1 => 2 * pSeq n + 1

theorem aSeq_eq (j : ℕ) : 3 * aSeq j + 1 = 4 ^ (j + 1) := by
  induction j with
  | zero => simp [aSeq]
  | succ j ih => simp only [aSeq]; rw [pow_succ 4 (j + 1)]; omega

theorem pSeq_eq (n : ℕ) : pSeq n + 1 = 2 ^ (n + 1) := by
  induction n with
  | zero => simp [pSeq]
  | succ n ih => simp only [pSeq]; rw [pow_succ 2 (n + 1)]; omega

theorem aSeq_pos (j : ℕ) : 1 ≤ aSeq j := by
  cases j <;> simp [aSeq]

theorem pSeq_pos (n : ℕ) : 1 ≤ pSeq n := by
  cases n <;> simp [pSeq]

/-- The odd step input `2m+1` and output `3m+2` for `m = 4 aSeq j`: the
output is `2 pSeq (2j+2)`. -/
theorem three_four_aSeq (j : ℕ) : 3 * (4 * aSeq j) + 2 = 2 * pSeq (2 * j + 2) := by
  have h1 := aSeq_eq j
  have h2 := pSeq_eq (2 * j + 2)
  have h3 : (2 : ℕ) ^ (2 * j + 2 + 1) = 2 * 4 ^ (j + 1) := by
    rw [show 2 * j + 2 + 1 = 2 * (j + 1) + 1 by ring, pow_succ, pow_mul]; norm_num; ring
  omega

theorem Scalar.z_aSeq (S : Scalar f t k0 k1 c z1 Y Z) (j : ℕ) :
    Z (aSeq j) = z1 * (f * t) ^ j := by
  induction j with
  | zero => simp [aSeq, S.z_one]
  | succ j ih =>
    have e : aSeq (j + 1) = 2 * (2 * aSeq j) + 1 := by simp only [aSeq]; ring
    have h1 := aSeq_pos j
    rw [e, S.zO _ (by omega), S.zE _ (by omega), ih]; ring

theorem Scalar.z_pSeq (S : Scalar f t k0 k1 c z1 Y Z) (n : ℕ) :
    Z (pSeq n) = z1 * t ^ n := by
  induction n with
  | zero => simp [pSeq, S.z_one]
  | succ n ih =>
    have h1 := pSeq_pos n
    rw [show pSeq (n + 1) = 2 * pSeq n + 1 by simp only [pSeq], S.zO _ h1, ih]; ring

theorem Scalar.hh_aSeq (S : Scalar f t k0 k1 c z1 Y Z) (j : ℕ) :
    hh c Y Z (aSeq j) = hh c Y Z 1 + z1 * ((k0 + c * (f - 1)) + (k1 + c * (t - 1)) * f) *
      ∑ i ∈ Finset.range j, (f * t) ^ i := by
  induction j with
  | zero => simp [aSeq]
  | succ j ih =>
    have e : aSeq (j + 1) = 2 * (2 * aSeq j) + 1 := by simp only [aSeq]; ring
    have h1 := aSeq_pos j
    rw [e, S.hh_odd (n := 2 * aSeq j) (by omega), S.hh_even (n := aSeq j) h1,
      S.zE (aSeq j) h1, ih, S.z_aSeq j, Finset.sum_range_succ]
    ring

theorem Scalar.hh_pSeq (S : Scalar f t k0 k1 c z1 Y Z) (n : ℕ) :
    hh c Y Z (pSeq n) = hh c Y Z 1 + z1 * (k1 + c * (t - 1)) *
      ∑ i ∈ Finset.range n, t ^ i := by
  induction n with
  | zero => simp [pSeq]
  | succ n ih =>
    have h1 := pSeq_pos n
    rw [show pSeq (n + 1) = 2 * pSeq n + 1 by simp only [pSeq], S.hh_odd h1, ih,
      S.z_pSeq n, Finset.sum_range_succ]
    ring

/-- The odd step `2m+1 -> 3m+2` at `m = 4 aSeq j` (input word
`(01)^j 001`, output word `1^(2j+2) 0`). -/
theorem Scalar.family (S : Scalar f t k0 k1 c z1 Y Z) (j : ℕ) :
    z1 * ((k1 + c * (t - 1)) * ∑ i ∈ Finset.range (2 * j + 2), t ^ i +
      (k0 + c * (f - 1)) * t ^ (2 * j + 2)) ≤
    z1 * (((k0 + c * (f - 1)) + (k1 + c * (t - 1)) * f) *
        ∑ i ∈ Finset.range j, (f * t) ^ i +
      (f * t) ^ j * ((k0 + c * (f - 1)) * (1 + f) + (k1 + c * (t - 1)) * f ^ 2)) := by
  have h1 := aSeq_pos j
  have hodd : hh c Y Z (3 * (4 * aSeq j) + 2) ≤ hh c Y Z (2 * (4 * aSeq j) + 1) :=
    S.odd (4 * aSeq j) (by omega)
  rw [three_four_aSeq, S.hh_even (pSeq_pos _), S.hh_pSeq, S.z_pSeq,
    show 2 * (4 * aSeq j) + 1 = 2 * (2 * (2 * aSeq j)) + 1 by ring,
    S.hh_odd (n := 2 * (2 * aSeq j)) (by omega), S.hh_even (n := 2 * aSeq j) (by omega),
    S.hh_even (n := aSeq j) h1, S.zE (2 * aSeq j) (by omega), S.zE (aSeq j) h1,
    S.hh_aSeq, S.z_aSeq] at hodd
  nlinarith [hodd]

/-! Pure real inequalities for the scalar part -/

section Pure

/-- Both rates below one: the family inequality in the limit with `D0 ≥ 0` and the
step `3 -> 5`. -/
theorem pure_lt {f t D0 D1 : ℝ} (hf0 : 0 < f) (hf1 : f < 1) (ht0 : 0 < t) (ht1 : t < 1)
    (hD0 : 0 ≤ D0) (h3 : D0 ≤ D1 * (1 - f))
    (hF : ∀ j : ℕ, D1 * ∑ i ∈ Finset.range (2 * j + 2), t ^ i + D0 * t ^ (2 * j + 2) ≤
      (D0 + D1 * f) * ∑ i ∈ Finset.range j, (f * t) ^ i +
        (f * t) ^ j * (D0 * (1 + f) + D1 * f ^ 2)) : D0 = 0 ∧ D1 = 0 := by
  have hg0 : 0 < f * t := mul_pos hf0 ht0
  have hg1 : f * t < 1 := by nlinarith
  have hs2 : Filter.Tendsto (fun j : ℕ => 2 * j + 2) Filter.atTop Filter.atTop :=
    Filter.tendsto_atTop_mono (fun j : ℕ => (by omega : j ≤ 2 * j + 2)) Filter.tendsto_id
  have hT1 : Filter.Tendsto (fun n : ℕ => ∑ i ∈ Finset.range n, t ^ i) Filter.atTop
      (nhds (1 - t)⁻¹) := (hasSum_geometric_of_lt_one ht0.le ht1).tendsto_sum_nat
  have hG1 : Filter.Tendsto (fun n : ℕ => ∑ i ∈ Finset.range n, (f * t) ^ i) Filter.atTop
      (nhds (1 - f * t)⁻¹) := (hasSum_geometric_of_lt_one hg0.le hg1).tendsto_sum_nat
  have hT2 : Filter.Tendsto (fun j : ℕ => t ^ (2 * j + 2)) Filter.atTop (nhds 0) :=
    (tendsto_pow_atTop_nhds_zero_of_lt_one ht0.le ht1).comp hs2
  have hG2 : Filter.Tendsto (fun j : ℕ => (f * t) ^ j) Filter.atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one hg0.le hg1
  have hL : Filter.Tendsto (fun j : ℕ => D1 * ∑ i ∈ Finset.range (2 * j + 2), t ^ i +
      D0 * t ^ (2 * j + 2)) Filter.atTop (nhds (D1 * (1 - t)⁻¹ + D0 * 0)) :=
    ((hT1.comp hs2).const_mul D1).add (hT2.const_mul D0)
  have hR : Filter.Tendsto (fun j : ℕ => (D0 + D1 * f) * ∑ i ∈ Finset.range j, (f * t) ^ i +
      (f * t) ^ j * (D0 * (1 + f) + D1 * f ^ 2)) Filter.atTop
      (nhds ((D0 + D1 * f) * (1 - f * t)⁻¹ + 0 * (D0 * (1 + f) + D1 * f ^ 2))) :=
    (hG1.const_mul _).add (hG2.mul_const _)
  have hlim := le_of_tendsto_of_tendsto hL hR (Filter.Eventually.of_forall hF)
  have h1t : 0 < 1 - t := by linarith
  have h1g : 0 < 1 - f * t := by linarith
  rw [mul_zero, add_zero, zero_mul, add_zero, ← div_eq_mul_inv, ← div_eq_mul_inv,
    div_le_div_iff₀ h1t h1g] at hlim
  have h1f : 0 < 1 - f := by linarith
  have key : D1 * (1 - f) ≤ D0 * (1 - t) := by nlinarith
  have hD0z : D0 = 0 := by nlinarith
  refine ⟨hD0z, ?_⟩
  have : D1 * (1 - f) = 0 := le_antisymm (by nlinarith) (by nlinarith)
  rcases mul_eq_zero.mp this with h | h
  · exact h
  · linarith

theorem geom_le_inv {f : ℝ} (hf0 : 0 < f) (hf1 : f < 1) (j : ℕ) :
    ∑ i ∈ Finset.range j, f ^ i ≤ (1 - f)⁻¹ := by
  have h : (∑ i ∈ Finset.range j, f ^ i) * (1 - f) = 1 - f ^ j := geom_sum_mul_neg f j
  have h1f : 0 < 1 - f := by linarith
  have hp : 0 ≤ f ^ j := pow_nonneg hf0.le j
  rw [← one_div, le_div_iff₀ h1f]
  linarith

theorem sum_ge_nsmul {t : ℝ} (ht : 1 ≤ t) (j n : ℕ) :
    (n : ℝ) * t ^ j ≤ ∑ i ∈ Finset.range (j + n), t ^ i := by
  induction n with
  | zero =>
    simp only [Nat.cast_zero, zero_mul, add_zero]
    exact Finset.sum_nonneg (fun i _ => pow_nonneg (by linarith) i)
  | succ n ih =>
    rw [← add_assoc, Finset.sum_range_succ, Nat.cast_succ]
    have : t ^ j ≤ t ^ (j + n) := pow_le_pow_right₀ ht (by omega)
    nlinarith

/-- A rate `f < 1` and `t ≥ 1`: the all-ones output outgrows the input. -/
theorem pure_ge {f t D0 D1 : ℝ} (hf0 : 0 < f) (hf1 : f < 1) (ht1 : 1 ≤ t)
    (hD0 : 0 ≤ D0) (h3 : D0 ≤ D1 * (1 - f))
    (hF : ∀ j : ℕ, D1 * ∑ i ∈ Finset.range (2 * j + 2), t ^ i + D0 * t ^ (2 * j + 2) ≤
      (D0 + D1 * f) * ∑ i ∈ Finset.range j, (f * t) ^ i +
        (f * t) ^ j * (D0 * (1 + f) + D1 * f ^ 2)) : D0 = 0 ∧ D1 = 0 := by
  have h1f : 0 < 1 - f := by linarith
  have ht0 : 0 < t := by linarith
  have hD1 : 0 ≤ D1 := by
    by_contra hneg
    push Not at hneg
    nlinarith [mul_neg_of_neg_of_pos hneg h1f]
  have hD1z : D1 = 0 := by
    by_contra hne
    have hpos : 0 < D1 := lt_of_le_of_ne hD1 (Ne.symm hne)
    set A := D0 + D1 * f with hA
    set B := D0 * (1 + f) + D1 * f ^ 2 with hB
    have hA0 : 0 ≤ A := by positivity
    have hB0 : 0 ≤ B := by positivity
    obtain ⟨j, hj⟩ := exists_nat_gt ((A * (1 - f)⁻¹ + B) / D1)
    have h := hF j
    have htj : 0 < t ^ j := pow_pos ht0 j
    -- the sum of the input powers
    have hS1 : ∑ i ∈ Finset.range j, (f * t) ^ i ≤ t ^ j * (1 - f)⁻¹ := by
      calc ∑ i ∈ Finset.range j, (f * t) ^ i
          ≤ ∑ i ∈ Finset.range j, f ^ i * t ^ j := by
            refine Finset.sum_le_sum (fun i hi => ?_)
            rw [mul_pow]
            exact mul_le_mul_of_nonneg_left
              (pow_le_pow_right₀ ht1 (Finset.mem_range.mp hi).le) (pow_nonneg hf0.le i)
        _ = (∑ i ∈ Finset.range j, f ^ i) * t ^ j := by rw [Finset.sum_mul]
        _ ≤ (1 - f)⁻¹ * t ^ j :=
            mul_le_mul_of_nonneg_right (geom_le_inv hf0 hf1 j) htj.le
        _ = t ^ j * (1 - f)⁻¹ := by ring
    have hgj : (f * t) ^ j ≤ t ^ j := by
      rw [mul_pow]
      exact mul_le_of_le_one_left htj.le (pow_le_one₀ hf0.le hf1.le)
    have hS2 : ((j + 2 : ℕ) : ℝ) * t ^ j ≤ ∑ i ∈ Finset.range (2 * j + 2), t ^ i := by
      have := sum_ge_nsmul ht1 j (j + 2)
      rwa [show j + (j + 2) = 2 * j + 2 by ring] at this
    have hP : 0 ≤ D0 * t ^ (2 * j + 2) := by positivity
    have hlow : D1 * (((j + 2 : ℕ) : ℝ) * t ^ j) ≤
        D1 * ∑ i ∈ Finset.range (2 * j + 2), t ^ i := mul_le_mul_of_nonneg_left hS2 hpos.le
    have hup : A * ∑ i ∈ Finset.range j, (f * t) ^ i + (f * t) ^ j * B ≤
        t ^ j * (A * (1 - f)⁻¹ + B) := by
      have h1 := mul_le_mul_of_nonneg_left hS1 hA0
      have h2 := mul_le_mul_of_nonneg_right hgj hB0
      nlinarith
    have hfin : D1 * ((j + 2 : ℕ) : ℝ) * t ^ j ≤ (A * (1 - f)⁻¹ + B) * t ^ j := by
      nlinarith
    have hfin2 := le_of_mul_le_mul_right hfin htj
    have hj2 : (A * (1 - f)⁻¹ + B) / D1 < ((j + 2 : ℕ) : ℝ) := by
      push_cast; linarith
    rw [div_lt_iff₀ hpos] at hj2
    nlinarith
  refine ⟨?_, hD1z⟩
  rw [hD1z] at h3
  linarith

end Pure

/-- The odd step `11 -> 17`. -/
theorem Scalar.step_eleven (S : Scalar f t k0 k1 c z1 Y Z) :
    (k0 + c * (f - 1)) * (1 + f + f ^ 2) + (k1 + c * (t - 1)) * f ^ 3 ≤
      (k0 + c * (f - 1)) + (k1 + c * (t - 1)) * f + (k1 + c * (t - 1)) * f * t := by
  have h : hh c Y Z 17 ≤ hh c Y Z 11 := S.odd 5 (by norm_num)
  have h2 : hh c Y Z 2 = hh c Y Z 1 + (k0 + c * (f - 1)) * Z 1 := S.hh_even (n := 1) (by norm_num)
  have h4 : hh c Y Z 4 = hh c Y Z 2 + (k0 + c * (f - 1)) * Z 2 := S.hh_even (n := 2) (by norm_num)
  have h8 : hh c Y Z 8 = hh c Y Z 4 + (k0 + c * (f - 1)) * Z 4 := S.hh_even (n := 4) (by norm_num)
  have h17 : hh c Y Z 17 = hh c Y Z 8 + (k1 + c * (t - 1)) * Z 8 := S.hh_odd (n := 8) (by norm_num)
  have h5 : hh c Y Z 5 = hh c Y Z 2 + (k1 + c * (t - 1)) * Z 2 := S.hh_odd (n := 2) (by norm_num)
  have h11 : hh c Y Z 11 = hh c Y Z 5 + (k1 + c * (t - 1)) * Z 5 := S.hh_odd (n := 5) (by norm_num)
  have z2 : Z 2 = f * Z 1 := S.zE 1 (by norm_num)
  have z4 : Z 4 = f * Z 2 := S.zE 2 (by norm_num)
  have z8 : Z 8 = f * Z 4 := S.zE 4 (by norm_num)
  have z5 : Z 5 = t * Z 2 := S.zO 2 (by norm_num)
  have hz := S.hz
  rw [S.z_one] at z2
  rw [h17, h8, h4, h2, h11, h5, h2, z8, z4, z5, z2] at h
  rw [S.z_one] at h
  have : 0 ≤ z1 * ((k0 + c * (f - 1)) + (k1 + c * (t - 1)) * f + (k1 + c * (t - 1)) * f * t -
      ((k0 + c * (f - 1)) * (1 + f + f ^ 2) + (k1 + c * (t - 1)) * f ^ 3)) := by nlinarith
  have := nonneg_of_mul_nonneg_right this hz
  linarith

/-- No rate above one: the odd step `3 -> 5` and nonnegativity force
`k0 = k1 = c = 0`. -/
theorem Scalar.f_gt_one (S : Scalar f t k0 k1 c z1 Y Z) (hf : 1 < f) :
    k0 = 0 ∧ k1 = 0 ∧ c = 0 := by
  have h := S.step_three
  have hct : 0 ≤ (f - 1) * c * t := by
    have := S.hc; have := S.ht; have : 0 < f - 1 := by linarith
    positivity
  have hk1 : 0 ≤ (f - 1) * k1 := mul_nonneg (by linarith) S.hk1
  have hs : k0 + (f - 1) * k1 + (f - 1) * c * t ≤ 0 := by nlinarith
  have hk0 := S.hk0
  have e0 : k0 = 0 := by linarith
  have e1 : (f - 1) * k1 = 0 := by linarith
  have e2 : (f - 1) * c * t = 0 := by linarith
  refine ⟨e0, ?_, ?_⟩
  · rcases mul_eq_zero.mp e1 with h' | h'
    · linarith
    · exact h'
  · rcases mul_eq_zero.mp e2 with h' | h'
    · rcases mul_eq_zero.mp h' with h'' | h''
      · linarith
      · exact h''
    · linarith [S.ht]

/-- The critical rate `f = 1`: `D0 = 0` from `3 -> 5`, `D1 ≥ 0` from `11 -> 17`
and `D1 ≤ 0` from `41 -> 62`. -/
theorem Scalar.case_one (S : Scalar f t k0 k1 c z1 Y Z) (hf : f = 1) :
    k0 + c * (f - 1) = 0 ∧ k1 + c * (t - 1) = 0 := by
  have h3 := S.step_three
  have hd0 := S.d0_nonneg
  have h11 := S.step_eleven
  have hF := le_of_mul_le_mul_left (S.family 1) S.hz
  have ht := S.ht
  generalize k0 + c * (f - 1) = D0 at *
  generalize k1 + c * (t - 1) = D1 at *
  subst hf
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at hF
  norm_num at hF h3 h11
  have hD0 : D0 = 0 := by linarith
  subst hD0
  have hD1a : 0 ≤ D1 * t := by nlinarith
  have hD1b : D1 * (t ^ 2 + t ^ 3) ≤ 0 := by nlinarith
  have hpos : 0 < t ^ 2 + t ^ 3 := by positivity
  refine ⟨rfl, ?_⟩
  have h1 : D1 ≤ 0 := by
    by_contra hneg
    push Not at hneg
    nlinarith [mul_pos hneg hpos]
  have h2 : 0 ≤ D1 := by
    by_contra hneg
    push Not at hneg
    nlinarith [mul_pos_of_neg_of_neg hneg (neg_neg_of_pos ht)]
  linarith

/-- Both increments of `H` vanish. -/
theorem Scalar.d_zero (S : Scalar f t k0 k1 c z1 Y Z) :
    k0 + c * (f - 1) = 0 ∧ k1 + c * (t - 1) = 0 := by
  rcases lt_trichotomy f 1 with hf | hf | hf
  · have h3 := S.step_three
    have hd0 := S.d0_nonneg
    have hF : ∀ j : ℕ, (k1 + c * (t - 1)) * ∑ i ∈ Finset.range (2 * j + 2), t ^ i +
        (k0 + c * (f - 1)) * t ^ (2 * j + 2) ≤
        ((k0 + c * (f - 1)) + (k1 + c * (t - 1)) * f) *
          ∑ i ∈ Finset.range j, (f * t) ^ i +
        (f * t) ^ j * ((k0 + c * (f - 1)) * (1 + f) + (k1 + c * (t - 1)) * f ^ 2) :=
      fun j => le_of_mul_le_mul_left (S.family j) S.hz
    generalize k0 + c * (f - 1) = D0 at *
    generalize k1 + c * (t - 1) = D1 at *
    rcases lt_or_ge t 1 with ht | ht
    · exact pure_lt S.hf hf S.ht ht hd0 h3 hF
    · exact pure_ge S.hf hf ht hd0 h3 hF
  · exact S.case_one hf
  · obtain ⟨h0, h1, h2⟩ := S.f_gt_one hf
    rw [h0, h1, h2]; constructor <;> ring

/-- With both increments zero, `H` is constant. -/
theorem Scalar.const (S : Scalar f t k0 k1 c z1 Y Z) :
    ∀ n, 1 ≤ n → hh c Y Z n = hh c Y Z 1 := by
  obtain ⟨h0, h1⟩ := S.d_zero
  refine bin_induction rfl ?_
  intro m hm ih
  rw [S.hh_even hm, S.hh_odd hm, h0, h1, zero_mul, add_zero]
  exact ⟨ih, ih⟩

end Scalar

/-- The scalar theorem. -/
theorem scalar_driven : scalarDriven := by
  intro f t k0 k1 c y1 z1 Y Z hf ht hk0 hk1 hc hz hY hZ yE yO zE zO hev hod m n hm hn
  have S : Scalar f t k0 k1 c z1 Y Z :=
    ⟨hf, ht, hk0, hk1, hc, hz, hZ, yE, yO, zE, zO, hev, hod⟩
  exact (S.const m hm).trans (S.const n hn).symm

/-! Matrix part: canonical states -/

section States

variable {ι : Type} [Fintype ι]

theorem IsNonneg.mulVec_mono {M : Matrix ι ι ℝ} (hM : IsNonneg M)
    {v w : ι → ℝ} (h : ∀ i, v i ≤ w i) : ∀ i, (M *ᵥ v) i ≤ (M *ᵥ w) i := fun i => by
  simp only [Matrix.mulVec, dotProduct]
  exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (h j) (hM i j)

theorem mulVec_le_of_entry {M N : Matrix ι ι ℝ} (h : ∀ i j, M i j ≤ N i j)
    {v : ι → ℝ} (hv : ∀ i, 0 ≤ v i) : ∀ i, (M *ᵥ v) i ≤ (N *ᵥ v) i := fun i => by
  simp only [Matrix.mulVec, dotProduct]
  exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_right (h i j) (hv j)

theorem dotProduct_mono_right {v x y : ι → ℝ} (hv : ∀ i, 0 ≤ v i) (h : ∀ i, x i ≤ y i) :
    v ⬝ᵥ x ≤ v ⬝ᵥ y :=
  Finset.sum_le_sum fun k _ => mul_le_mul_of_nonneg_left (h k) (hv k)

/-- A positive-row-sum nonnegative matrix sends positive vectors to
positive vectors. -/
theorem posRow_mulVec_pos {M : Matrix ι ι ℝ} (hM : IsNonneg M)
    (hR : HasPosRowSums M) {w : ι → ℝ} (hw : ∀ j, 0 < w j) :
    ∀ i, 0 < (M *ᵥ w) i := fun i => by
  by_contra hcon
  have hle : (M *ᵥ w) i ≤ 0 := not_lt.mp hcon
  have hz : ∑ j, M i j * w j = 0 := by
    have h0 : 0 ≤ ∑ j, M i j * w j :=
      Finset.sum_nonneg fun j _ => mul_nonneg (hM i j) (hw j).le
    simp only [Matrix.mulVec, dotProduct] at hle
    linarith
  rw [Finset.sum_eq_zero_iff_of_nonneg fun j _ => mul_nonneg (hM i j) (hw j).le] at hz
  have : ∑ j, M i j = 0 := Finset.sum_eq_zero fun j hj => by
    rcases mul_eq_zero.mp (hz j hj) with h | h
    · exact h
    · exact absurd h (hw j).ne'
  exact (hR i).ne' this

/-- The state of a positive integer read in binary from its leading
digit: `st v 1 = v`, `st v (2m) = F (st v m)` and
`st v (2m + 1) = T (st v m)`. -/
def st (F T : Matrix ι ι ℝ) (v : ι → ℝ) : ℕ → ι → ℝ
  | 0 => v
  | 1 => v
  | n + 2 => (if (n + 2) % 2 = 0 then F else T) *ᵥ st F T v ((n + 2) / 2)
decreasing_by omega

theorem st_one (F T : Matrix ι ι ℝ) (v : ι → ℝ) : st F T v 1 = v := by
  rw [st]

theorem st_even (F T : Matrix ι ι ℝ) (v : ι → ℝ) {m : ℕ} (hm : 1 ≤ m) :
    st F T v (2 * m) = F *ᵥ st F T v m := by
  obtain ⟨n, hn⟩ : ∃ n, 2 * m = n + 2 := ⟨2 * m - 2, by omega⟩
  have h : (n + 2) % 2 = 0 := by omega
  rw [hn, st]
  simp only [h, ↓reduceIte, show (n + 2) / 2 = m by omega]

theorem st_odd (F T : Matrix ι ι ℝ) (v : ι → ℝ) {m : ℕ} (hm : 1 ≤ m) :
    st F T v (2 * m + 1) = T *ᵥ st F T v m := by
  obtain ⟨n, hn⟩ : ∃ n, 2 * m + 1 = n + 2 := ⟨2 * m - 1, by omega⟩
  have h : ¬ (n + 2) % 2 = 0 := by omega
  rw [hn, st]
  simp only [h, ↓reduceIte, show (n + 2) / 2 = m by omega]

theorem st_two (F T : Matrix ι ι ℝ) (v : ι → ℝ) :
    st F T v 2 = F *ᵥ v := by
  simpa [st_one] using st_even F T v (le_refl 1)

theorem st_three (F T : Matrix ι ι ℝ) (v : ι → ℝ) :
    st F T v 3 = T *ᵥ v := by
  simpa [st_one] using st_odd F T v (le_refl 1)

theorem st_four (F T : Matrix ι ι ℝ) (v : ι → ℝ) :
    st F T v 4 = F *ᵥ (F *ᵥ v) := by
  simpa [st_two] using st_even F T v (m := 2) (by norm_num)

theorem st_five (F T : Matrix ι ι ℝ) (v : ι → ℝ) :
    st F T v 5 = T *ᵥ (F *ᵥ v) := by
  simpa [st_two] using st_odd F T v (m := 2) (by norm_num)

theorem st_pos {F T : Matrix ι ι ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) {v : ι → ℝ} (hv : ∀ i, 0 < v i) :
    ∀ n, 1 ≤ n → ∀ i, 0 < st F T v n i := by
  refine bin_induction ?_ ?_
  · rw [st_one]; exact hv
  · intro m hm ih
    rw [st_even F T v hm, st_odd F T v hm]
    exact ⟨posRow_mulVec_pos hF hFR ih, posRow_mulVec_pos hT hTR ih⟩

theorem step_le {M X Y Z : Matrix ι ι ℝ} (hM : IsNonneg M) {s u : ι → ℝ}
    (hs : ∀ i, s i ≤ (X *ᵥ u) i) (hc : ∀ i j, (M * X) i j ≤ (Y * Z) i j)
    (hu : ∀ i, 0 ≤ u i) : ∀ i, (M *ᵥ s) i ≤ (Y *ᵥ (Z *ᵥ u)) i := fun i => by
  calc (M *ᵥ s) i ≤ (M *ᵥ (X *ᵥ u)) i := hM.mulVec_mono hs i
    _ = ((M * X) *ᵥ u) i := by rw [Matrix.mulVec_mulVec]
    _ ≤ ((Y * Z) *ᵥ u) i := mulVec_le_of_entry hc hu i
    _ = (Y *ᵥ (Z *ᵥ u)) i := by rw [Matrix.mulVec_mulVec]

/-- Normalization of a ternary digit: `Y_(3n+c) ≤ M_c Y_n` for
`n ≥ 1`, from the six carries and the three leading-unit comparisons. -/
theorem st_norm [DecidableEq ι] {F T A B C : Matrix ι ι ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) {a : ι → ℝ} (ha : ∀ i, 0 < a i)
    (h1 : ∀ i j, (F * A) i j ≤ (A * F) i j) (h2 : ∀ i j, (T * A) i j ≤ (B * F) i j)
    (h3 : ∀ i j, (F * B) i j ≤ (C * F) i j) (h4 : ∀ i j, (T * B) i j ≤ (A * T) i j)
    (h5 : ∀ i j, (F * C) i j ≤ (B * T) i j) (h6 : ∀ i j, (T * C) i j ≤ (C * T) i j)
    (hl1 : ∀ i, (T *ᵥ a) i ≤ (A *ᵥ a) i) (hl2 : ∀ i, ((F ^ 2) *ᵥ a) i ≤ (B *ᵥ a) i)
    (hl3 : ∀ i, ((T * F) *ᵥ a) i ≤ (C *ᵥ a) i) :
    ∀ n, 1 ≤ n → (∀ i, st F T a (3 * n) i ≤ (A *ᵥ st F T a n) i) ∧
      (∀ i, st F T a (3 * n + 1) i ≤ (B *ᵥ st F T a n) i) ∧
      (∀ i, st F T a (3 * n + 2) i ≤ (C *ᵥ st F T a n) i) := by
  refine bin_induction ?_ ?_
  · rw [st_one]
    refine ⟨?_, ?_, ?_⟩
    · rw [show 3 * 1 = 3 by rfl, st_three]; exact hl1
    · rw [show 3 * 1 + 1 = 4 by rfl, st_four, Matrix.mulVec_mulVec, ← pow_two]; exact hl2
    · rw [show 3 * 1 + 2 = 5 by rfl, st_five, Matrix.mulVec_mulVec]; exact hl3
  · intro m hm ⟨ih0, ih1, ih2⟩
    have hu : ∀ i, 0 ≤ st F T a m i := fun i => (st_pos hF hT hFR hTR ha m hm i).le
    refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩
    · rw [show 3 * (2 * m) = 2 * (3 * m) by ring, st_even F T a (by omega),
        st_even F T a hm]
      exact step_le hF ih0 h1 hu
    · rw [show 3 * (2 * m) + 1 = 2 * (3 * m) + 1 by ring, st_odd F T a (by omega),
        st_even F T a hm]
      exact step_le hT ih0 h2 hu
    · rw [show 3 * (2 * m) + 2 = 2 * (3 * m + 1) by ring, st_even F T a (by omega),
        st_even F T a hm]
      exact step_le hF ih1 h3 hu
    · rw [show 3 * (2 * m + 1) = 2 * (3 * m + 1) + 1 by ring, st_odd F T a (by omega),
        st_odd F T a hm]
      exact step_le hT ih1 h4 hu
    · rw [show 3 * (2 * m + 1) + 1 = 2 * (3 * m + 2) by ring, st_even F T a (by omega),
        st_odd F T a hm]
      exact step_le hF ih2 h5 hu
    · rw [show 3 * (2 * m + 1) + 2 = 2 * (3 * m + 2) + 1 by ring, st_odd F T a (by omega),
        st_odd F T a hm]
      exact step_le hT ih2 h6 hu

end States

/-! Matrix part: the block form -/

section Block

variable {d : ℕ}

theorem tri_mulVec_inl (P : Matrix (Fin d) (Fin d) ℝ) (u : Fin d → ℝ) (f : ℝ)
    (x : Fin d ⊕ Unit → ℝ) (i : Fin d) :
    (triBlock P u f *ᵥ x) (Sum.inl i) =
      (∑ j, P i j * x (Sum.inl j)) + u i * x (Sum.inr ()) := by
  simp [triBlock, Matrix.mulVec, dotProduct, Fintype.sum_sum_type]

theorem tri_mulVec_inr (P : Matrix (Fin d) (Fin d) ℝ) (u : Fin d → ℝ) (f : ℝ)
    (x : Fin d ⊕ Unit → ℝ) :
    (triBlock P u f *ᵥ x) (Sum.inr ()) = f * x (Sum.inr ()) := by
  simp [triBlock, Matrix.mulVec, dotProduct, Fintype.sum_sum_type]

theorem tri_vecMul_inl (P : Matrix (Fin d) (Fin d) ℝ) (u : Fin d → ℝ) (f : ℝ)
    (r : Fin d ⊕ Unit → ℝ) (j : Fin d) :
    (r ᵥ* triBlock P u f) (Sum.inl j) = ∑ i, r (Sum.inl i) * P i j := by
  simp [triBlock, Matrix.vecMul, dotProduct, Fintype.sum_sum_type]

theorem out_dot (ell : Fin d → ℝ) (c : ℝ) (x : Fin d ⊕ Unit → ℝ) :
    outRow ell c ⬝ᵥ x = ∑ i, ell i * x (Sum.inl i) + c * x (Sum.inr ()) := by
  simp [outRow, dotProduct, Fintype.sum_sum_type]

theorem top_step (P : Matrix (Fin d) (Fin d) ℝ) (u ell : Fin d → ℝ) (f : ℝ)
    (hP : ell ᵥ* P = ell) (x : Fin d ⊕ Unit → ℝ) :
    ∑ i, ell i * (triBlock P u f *ᵥ x) (Sum.inl i) =
      ∑ j, ell j * x (Sum.inl j) + (∑ i, ell i * u i) * x (Sum.inr ()) := by
  simp_rw [tri_mulVec_inl, mul_add, Finset.sum_add_distrib]
  congr 1
  · have h1 : ∑ i, ell i * ∑ j, P i j * x (Sum.inl j) =
        ∑ j, (∑ i, ell i * P i j) * x (Sum.inl j) := by
      simp_rw [Finset.mul_sum, Finset.sum_mul]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring
    rw [h1]
    refine Finset.sum_congr rfl fun j _ => ?_
    have := congrFun hP j
    simp only [Matrix.vecMul, dotProduct] at this
    rw [this]
  · rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => by ring

theorem eq_zero_of_dot {ι : Type} [Fintype ι] {e a : ι → ℝ} (he : ∀ i, 0 ≤ e i)
    (ha : ∀ i, 0 < a i) (h : e ⬝ᵥ a = 0) : e = 0 := by
  have hz := (Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (he i) (ha i).le)).mp h
  funext i
  rcases mul_eq_zero.mp (hz i (Finset.mem_univ i)) with h' | h'
  · exact h'
  · exact absurd h' (ha i).ne'

theorem dot_le_of_row {ι : Type} [Fintype ι] {r x : ι → ℝ} {M N : Matrix ι ι ℝ}
    (hr : ∀ i, 0 ≤ (r ᵥ* M - r ᵥ* N) i) (hx : ∀ i, 0 ≤ x i) :
    r ⬝ᵥ (N *ᵥ x) ≤ r ⬝ᵥ (M *ᵥ x) := by
  have h : 0 ≤ (r ᵥ* M - r ᵥ* N) ⬝ᵥ x :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hr i) (hx i)
  rw [sub_dotProduct, ← Matrix.dotProduct_mulVec, ← Matrix.dotProduct_mulVec] at h
  linarith

theorem dot_le_of_row_one {ι : Type} [Fintype ι] {r x : ι → ℝ} {M : Matrix ι ι ℝ}
    (hr : ∀ i, 0 ≤ (r ᵥ* M - r) i) (hx : ∀ i, 0 ≤ x i) :
    r ⬝ᵥ x ≤ r ⬝ᵥ (M *ᵥ x) := by
  have h : 0 ≤ (r ᵥ* M - r) ⬝ᵥ x :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hr i) (hx i)
  rw [sub_dotProduct, ← Matrix.dotProduct_mulVec] at h
  linarith

/-- The matrix consequence of the scalar theorem. -/
theorem matrix_core : matrixProjection := by
  intro d P Q u v ell f t c A B C a hFn hTn hAn hBn hCn hFR hTR hu hv hP hQ hcert
  obtain ⟨ha, hr, hrne, h1, h2, h3, h4, h5, h6, hl1, hl2, hl3, he, ho⟩ := hcert
  have hN := st_norm hFn hTn hFR hTR ha h1 h2 h3 h4 h5 h6 hl1 hl2 hl3
  have hpos := st_pos hFn hTn hFR hTR ha
  have hf : 0 < f := by
    have := hFR (Sum.inr ())
    simpa [triBlock, Fintype.sum_sum_type] using this
  have ht : 0 < t := by
    have := hTR (Sum.inr ())
    simpa [triBlock, Fintype.sum_sum_type] using this
  have hell : ∀ i, 0 ≤ ell i := fun i => by simpa [outRow] using hr (Sum.inl i)
  have hc : 0 ≤ c := by simpa [outRow] using hr (Sum.inr ())
  have hk0 : 0 ≤ ∑ i, ell i * u i := Finset.sum_nonneg fun i _ => mul_nonneg (hell i) (hu i)
  have hk1 : 0 ≤ ∑ i, ell i * v i := Finset.sum_nonneg fun i _ => mul_nonneg (hell i) (hv i)
  have hz : 0 < a (Sum.inr ()) := ha _
  set F := triBlock P u f with hFdef
  set T := triBlock Q v t with hTdef
  have hX : ∀ n, 1 ≤ n → ∀ i, 0 ≤ st F T a n i := fun n hn i => (hpos n hn i).le
  have hpot : ∀ n, outRow ell c ⬝ᵥ st F T a n =
      ∑ i, ell i * st F T a n (Sum.inl i) + c * st F T a n (Sum.inr ()) :=
    fun n => out_dot ell c _
  have key := scalar_driven f t (∑ i, ell i * u i) (∑ i, ell i * v i) c
    (∑ i, ell i * st F T a 1 (Sum.inl i)) (a (Sum.inr ()))
    (fun n => ∑ i, ell i * st F T a n (Sum.inl i)) (fun n => st F T a n (Sum.inr ()))
    hf ht hk0 hk1 hc hz rfl (by rw [st_one])
    (fun n hn => by
      simp only [st_even F T a hn]
      exact top_step P u ell f hP _)
    (fun n hn => by
      simp only [st_odd F T a hn]
      exact top_step Q v ell t hQ _)
    (fun n hn => by
      simp only [st_even F T a hn]
      exact tri_mulVec_inr P u f _)
    (fun n hn => by
      simp only [st_odd F T a hn]
      exact tri_mulVec_inr Q v t _)
    (fun n hn => by
      have h := dot_le_of_row_one he (hX n hn)
      rw [← st_even F T a hn] at h
      have e1 := hpot n
      have e2 := hpot (2 * n)
      linarith)
    (fun n hn => by
      have h1 := dotProduct_mono_right hr (hN n hn).2.2
      have h2 := dot_le_of_row ho (hX n hn)
      rw [← st_odd F T a hn] at h2
      have e1 := hpot (3 * n + 2)
      have e2 := hpot (2 * n + 1)
      linarith)
  have hconst : ∀ n, 1 ≤ n → outRow ell c ⬝ᵥ st F T a n = outRow ell c ⬝ᵥ a := by
    intro n hn
    have := key n 1 hn le_rfl
    have e1 := hpot n
    have e2 := hpot 1
    simp only [st_one] at this e2
    linarith
  have hr2 : outRow ell c ⬝ᵥ (F *ᵥ a) = outRow ell c ⬝ᵥ a := by
    have := hconst 2 (by norm_num)
    rwa [st_two] at this
  have hr3 : outRow ell c ⬝ᵥ (T *ᵥ a) = outRow ell c ⬝ᵥ a := by
    have := hconst 3 (by norm_num)
    rwa [st_three] at this
  have hr5 : outRow ell c ⬝ᵥ a ≤ outRow ell c ⬝ᵥ (C *ᵥ a) := by
    have h1 := dotProduct_mono_right hr (hN 1 le_rfl).2.2
    have h2 := hconst 5 (by norm_num)
    rw [st_one] at h1
    have h1' : outRow ell c ⬝ᵥ st F T a (3 * 1 + 2) ≤ outRow ell c ⬝ᵥ (C *ᵥ a) := h1
    norm_num at h1'
    linarith
  constructor
  · refine eq_zero_of_dot he ha ?_
    rw [sub_dotProduct, ← Matrix.dotProduct_mulVec]
    linarith
  · refine eq_zero_of_dot ho ha ?_
    rw [sub_dotProduct, ← Matrix.dotProduct_mulVec, ← Matrix.dotProduct_mulVec]
    have h6 : 0 ≤ (outRow ell c ᵥ* T - outRow ell c ᵥ* C) ⬝ᵥ a :=
      Finset.sum_nonneg fun i _ => mul_nonneg (ho i) (ha i).le
    rw [sub_dotProduct, ← Matrix.dotProduct_mulVec, ← Matrix.dotProduct_mulVec] at h6
    linarith

end Block

/-! Permutation part -/

theorem vecMul_permMat {d : ℕ} (ell : Fin d → ℝ) (σ : Equiv.Perm (Fin d)) (j : Fin d) :
    ∑ i, ell i * permMat σ i j = ell (σ.symm j) := by
  have h : ∀ i, ell i * permMat σ i j = if i = σ.symm j then ell i else 0 := fun i => by
    simp only [permMat, Matrix.of_apply, ← Equiv.eq_symm_apply]
    split_ifs <;> simp
  simp [h]

/-- For a permutation, the even row `ell P - ell ≥ 0` has coordinate sum
zero, so `ell P = ell`. -/
theorem perm_fixed {d : ℕ} (ell : Fin d → ℝ) (σ : Equiv.Perm (Fin d))
    (hle : ∀ j, ell j ≤ ∑ i, ell i * permMat σ i j) : ∀ j, ell (σ.symm j) = ell j := by
  simp_rw [vecMul_permMat] at hle
  have hsum : ∑ j, ell (σ.symm j) = ∑ j, ell j := Equiv.sum_comp σ.symm ell
  have := (Finset.sum_eq_sum_iff_of_le (s := Finset.univ) (f := ell)
    (g := fun j => ell (σ.symm j)) fun j _ => hle j).mp hsum.symm
  exact fun j => (this j (Finset.mem_univ j)).symm

theorem const_of_cycle {d : ℕ} (ell : Fin d → ℝ) (σ : Equiv.Perm (Fin d))
    (hσ : ∀ i j, ∃ k : ℕ, (σ ^ k) i = j) (hfix : ∀ j, ell (σ.symm j) = ell j) :
    ∀ i j, ell i = ell j := by
  have h1 : ∀ i, ell (σ i) = ell i := fun i => by
    have := hfix (σ i)
    exact (by simpa using this : ell i = ell (σ i)).symm
  have h2 : ∀ (k : ℕ) i, ell ((σ ^ k) i) = ell i := by
    intro k
    induction k with
    | zero => intro i; simp
    | succ k ih =>
      intro i
      rw [pow_succ, Equiv.Perm.mul_apply, ih, h1]
  intro i j
  obtain ⟨k, hk⟩ := hσ i j
  rw [← hk, h2]

/-- The permutation family. -/
theorem perm_proj : permProjection := by
  intro d σ τ hσ u v ell f t c A B C a hFn hTn hAn hBn hCn hFR hTR hu hv hcert
  have he : ∀ i, 0 ≤ (outRow ell c ᵥ* triBlock (permMat σ) u f - outRow ell c) i := by
    obtain ⟨-, -, -, -, -, -, -, -, -, -, -, -, he, -⟩ := hcert
    exact he
  have hle : ∀ j, ell j ≤ ∑ i, ell i * permMat σ i j := fun j => by
    have := he (Sum.inl j)
    rw [Pi.sub_apply, tri_vecMul_inl] at this
    simpa [outRow] using this
  have hfix := perm_fixed ell σ hle
  have hconst := const_of_cycle ell σ hσ hfix
  refine matrix_core d (permMat σ) (permMat τ) u v ell f t c A B C a hFn hTn hAn hBn hCn
    hFR hTR hu hv ?_ ?_ hcert
  · funext j
    have : (ell ᵥ* permMat σ) j = ∑ i, ell i * permMat σ i j := rfl
    rw [this, vecMul_permMat, hfix]
  · funext j
    have : (ell ᵥ* permMat τ) j = ∑ i, ell i * permMat τ i j := rfl
    rw [this, vecMul_permMat, hconst]

/-- The claim. -/
theorem claim : statement := ⟨scalar_driven, matrix_core, perm_proj⟩

end Collatz.L5370
