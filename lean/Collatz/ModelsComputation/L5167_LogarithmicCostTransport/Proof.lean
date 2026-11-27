/-
Collatz/ModelsComputation/L5167_LogarithmicCostTransport/Proof.lean -- proof of
claim L5167.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5167_logarithmic_cost_transport
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The log-square moment: `J <= 4 log 2 + 2` is the L5157 bound; for
  `J2`, `1 + ln (2^j v) <= (1 + j)(1 + ln v)`, the exact sum
  `sum 2^(-j) (1 + j)^2 = 11` by telescoping (`sum_termA_eq`) and the
  telescoping bound `(1 + ln v)^2/v^2 <= G(v - 1) - G(v)` for
  `G(x) = ((1 + ln x)^2 + 2 (1 + ln x) + 2)/x`, which has derivative
  `-(1 + ln x)^2/x^2` (`gAnti_hasDerivAt`), by the mean value theorem and
  the monotonicity of `(1 + ln x)^2/x^2` (`gFun_anti`,
  `gFun_le_gAnti_sub`), give `sum_(v >= 1) (1 + ln v)^2/v^2 <= 6`
  (`sum_termB_le`); the product over `(j, v)` gives `J2 <= 66`
  (`j2Moment_le`).
* One reset: the logarithm of the stored record drops by `D` with
  `ln(9/8) <= 8 D` (type A: the eighth-power guard and `g >= 1`; type B:
  `Rnew <= (8/9) Rold`), and `||k||_1 <= (8 + c ln Rold + d) D/ln(9/8)`
  (`reset_step`).
* One list of resets: the corrections add up, the position vector changes by
  `-(I-L) k`, and the total correction norm and the number of resets are
  bounded by the total drop of the logarithm (`list_lemma`); along a label the
  drops telescope (`label_inv`), so the total correction of a label is at most
  `[8 ln R0 + (c+d)(1 + ln R0)^2]/ln(9/8)` (`corr_bound`, `corr_le_cbd`)
  and the number of its resets is at most `8 ln R0/ln(9/8)`, hence finite
  (`len_bound`, `finitely_many_resets`).
* The occupation comparison: the abstract record summation of L5157
  (`abstract_bound`) bounds each label's error by twice its total correction
  (`label_bound`); the weighted `ell1` bound over labels, with the moments,
  gives the total weighted correction and the `ell2` bound
  (`transport_holds`).
-/
import Collatz.ModelsComputation.L5167_LogarithmicCostTransport.Statement
import Collatz.ModelsComputation.L5157_RecordChargedTransport.Proof
import Mathlib

namespace Collatz.L5167

open Collatz.L5150 Collatz.L5157

/-! ## The log-square moment -/

/-- `g(x) = (1 + ln x)^2 / x^2`. -/
noncomputable def gFun (x : ℝ) : ℝ :=
  (1 + Real.log x) ^ 2 / x ^ 2

/-- The antiderivative `G(x) = ((1 + ln x)^2 + 2 (1 + ln x) + 2) / x`. -/
noncomputable def gAnti (x : ℝ) : ℝ :=
  ((1 + Real.log x) ^ 2 + 2 * (1 + Real.log x) + 2) / x

theorem gAnti_hasDerivAt {x : ℝ} (hx : 0 < x) : HasDerivAt gAnti (-(gFun x)) x := by
  have hl : HasDerivAt (fun x : ℝ => 1 + Real.log x) (x⁻¹) x := by
    simpa using (Real.hasDerivAt_log hx.ne').const_add 1
  have hp : HasDerivAt (fun x : ℝ => (1 + Real.log x) ^ 2 + 2 * (1 + Real.log x) + 2)
      (2 * (1 + Real.log x) * x⁻¹ + 2 * x⁻¹) x := by
    have h1 := hl.pow 2
    have h2 := (hl.const_mul 2)
    have := (h1.add h2).add_const 2
    convert this using 1
    simp
  have h := hp.div (hasDerivAt_id x) hx.ne'
  refine h.congr_deriv ?_
  unfold gFun
  simp only [id]
  field_simp
  ring

theorem gFun_anti {y x : ℝ} (hy : 1 ≤ y) (hxy : y ≤ x) : gFun x ≤ gFun y := by
  have hy0 : 0 < y := by linarith
  have hx0 : 0 < x := by linarith
  have hly : 0 ≤ Real.log y := Real.log_nonneg hy
  have hlx : Real.log x ≤ Real.log y + (x - y) / y := by
    have := Real.log_le_sub_one_of_pos (div_pos hx0 hy0)
    rw [Real.log_div hx0.ne' hy0.ne'] at this
    have e : x / y - 1 = (x - y) / y := by field_simp
    linarith
  have h1 : (1 + Real.log x) / x ≤ (1 + Real.log y) / y := by
    rw [div_le_div_iff₀ hx0 hy0]
    have : y * Real.log x ≤ y * Real.log y + (x - y) := by
      have := mul_le_mul_of_nonneg_left hlx hy0.le
      have e : y * ((x - y) / y) = x - y := by field_simp
      linarith
    nlinarith [mul_nonneg (sub_nonneg.mpr hxy) hly]
  have h0 : 0 ≤ (1 + Real.log x) / x := by
    have : 0 ≤ Real.log x := Real.log_nonneg (by linarith)
    positivity
  unfold gFun
  have e : ∀ z : ℝ, (1 + Real.log z) ^ 2 / z ^ 2 = ((1 + Real.log z) / z) ^ 2 := by
    intro z; rw [div_pow]
  rw [e, e]
  exact pow_le_pow_left₀ h0 h1 2

theorem gFun_le_gAnti_sub {v : ℝ} (hv : 2 ≤ v) : gFun v ≤ gAnti (v - 1) - gAnti v := by
  have hab : v - 1 < v := by linarith
  have hd : ∀ x ∈ Set.Ioo (v - 1) v, HasDerivAt gAnti (-(gFun x)) x := fun x hx =>
    gAnti_hasDerivAt (by linarith [hx.1])
  have hc : ContinuousOn gAnti (Set.Icc (v - 1) v) := fun x hx =>
    (gAnti_hasDerivAt (by linarith [hx.1])).continuousAt.continuousWithinAt
  obtain ⟨ξ, hξ, hξe⟩ := exists_hasDerivAt_eq_slope gAnti (fun x => -(gFun x)) hab hc hd
  have : gAnti (v - 1) - gAnti v = gFun ξ := by
    have : -(gFun ξ) = (gAnti v - gAnti (v - 1)) / (v - (v - 1)) := hξe
    rw [show v - (v - 1) = 1 by ring, div_one] at this
    linarith
  rw [this]
  exact gFun_anti (by linarith [hξ.1]) hξ.2.le

theorem gAnti_one : gAnti 1 = 5 := by
  simp [gAnti]; norm_num

theorem gAnti_nonneg {x : ℝ} (hx : 1 ≤ x) : 0 ≤ gAnti x := by
  have : 0 ≤ Real.log x := Real.log_nonneg hx
  unfold gAnti
  positivity

/-- `(1 + ln (b+1))^2 / (b+1)^2`. -/
noncomputable def termB (b : ℕ) : ℝ :=
  gFun ((b : ℝ) + 1)

theorem termB_nonneg (b : ℕ) : 0 ≤ termB b := by
  unfold termB gFun; positivity

theorem sum_termB_le (M : ℕ) (hM : 1 ≤ M) :
    ∑ b ∈ Finset.range M, termB b ≤ 6 - gAnti M := by
  induction M, hM using Nat.le_induction with
  | base => simp [termB, gFun, gAnti_one]; norm_num
  | succ M hM ih =>
    rw [Finset.sum_range_succ]
    have h := gFun_le_gAnti_sub (v := (M : ℝ) + 1) (by
      have : (1 : ℝ) ≤ M := by exact_mod_cast hM
      linarith)
    have h2 : termB M ≤ gAnti M - gAnti ((M : ℝ) + 1) := by
      unfold termB
      simpa using h
    push_cast
    linarith

theorem termB_summable : Summable termB := by
  refine summable_of_sum_range_le termB_nonneg (c := 6) (fun M => ?_)
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp
  · have := sum_termB_le M hM
    have := gAnti_nonneg (x := (M : ℝ)) (by exact_mod_cast hM)
    linarith

theorem termB_tsum_le : ∑' b, termB b ≤ 6 := by
  refine Real.tsum_le_of_sum_range_le termB_nonneg (fun M => ?_)
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp
  · have := sum_termB_le M hM
    have := gAnti_nonneg (x := (M : ℝ)) (by exact_mod_cast hM)
    linarith

/-- `(1/2)^(a+1) (a+2)^2`. -/
noncomputable def termA (a : ℕ) : ℝ :=
  (1 / 2 : ℝ) ^ (a + 1) * ((a : ℝ) + 2) ^ 2

theorem termA_nonneg (a : ℕ) : 0 ≤ termA a := by
  unfold termA; positivity

theorem sum_termA_eq (M : ℕ) :
    ∑ a ∈ Finset.range M, termA a = 11 - (1 / 2 : ℝ) ^ M * ((M : ℝ) ^ 2 + 6 * M + 11) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [Finset.sum_range_succ, ih]
    unfold termA
    push_cast
    rw [pow_succ, pow_succ]
    ring

theorem termA_summable : Summable termA := by
  refine summable_of_sum_range_le termA_nonneg (c := 11) (fun M => ?_)
  rw [sum_termA_eq]
  have : 0 ≤ (1 / 2 : ℝ) ^ M * ((M : ℝ) ^ 2 + 6 * M + 11) := by positivity
  linarith

theorem termA_tsum_le : ∑' a, termA a ≤ 11 := by
  refine Real.tsum_le_of_sum_range_le termA_nonneg (fun M => ?_)
  rw [sum_termA_eq]
  have : 0 ≤ (1 / 2 : ℝ) ^ M * ((M : ℝ) ^ 2 + 6 * M + 11) := by positivity
  linarith

theorem record_cast (x : State) : (record x : ℝ) = 2 ^ x.1.1 * (x.1.2 : ℝ) := by
  simp [record]

theorem record_pos (x : State) : 1 ≤ record x := by
  have := x.2.2.1
  exact Nat.one_le_iff_ne_zero.mpr (by unfold record; positivity)

theorem record_eq_recordOf (x : State) : record x = recordOf x := (recordOf_nat x).symm

theorem log_record (x : State) :
    Real.log (record x) = x.1.1 * Real.log 2 + Real.log x.1.2 := by
  have hv : (0 : ℝ) < x.1.2 := by exact_mod_cast x.2.2.1
  rw [record_cast, Real.log_mul (by positivity) hv.ne', Real.log_pow]

theorem log_record_nonneg (x : State) : 0 ≤ Real.log (record x) :=
  Real.log_nonneg (by exact_mod_cast record_pos x)

theorem jMoment_eq : jMoment = L5157.jMoment := by
  unfold jMoment L5157.jMoment
  exact tsum_congr (fun x => by rw [record_eq_recordOf])

theorem j2_term_le (x : State) :
    source x * (1 + Real.log (record x)) ^ 2 ≤
      termA (x.1.1 - 1) * termB (x.1.2 - 1) := by
  obtain ⟨⟨j, v⟩, hj, hv, -, -⟩ := x
  obtain ⟨a, rfl⟩ : ∃ a, j = a + 1 := ⟨j - 1, by omega⟩
  obtain ⟨b, rfl⟩ : ∃ b, v = b + 1 := ⟨v - 1, by omega⟩
  set y : State := ⟨(a + 1, b + 1), ‹_›, ‹_›, ‹_›, ‹_›⟩ with hy
  have hL := log_record y
  have hlog2 : Real.log 2 ≤ 1 := by linarith [Real.log_two_lt_d9]
  have hlb : 0 ≤ Real.log ((b : ℝ) + 1) := Real.log_nonneg (by linarith [Nat.cast_nonneg (α := ℝ) b])
  have hLe : 1 + Real.log (record y) ≤ ((a : ℝ) + 2) * (1 + Real.log ((b : ℝ) + 1)) := by
    rw [hL]
    simp only [hy]
    push_cast
    have : (a : ℝ) + 1 ≥ 0 := by positivity
    nlinarith [mul_le_mul_of_nonneg_left hlog2 this, mul_nonneg this hlb]
  have h0 : 0 ≤ 1 + Real.log (record y) := by linarith [log_record_nonneg y]
  have hsq := pow_le_pow_left₀ h0 hLe 2
  have hs : source y = (1 / 2 : ℝ) ^ (a + 1) / ((b : ℝ) + 1) ^ 2 := by
    simp only [source, hy]
    push_cast
    rw [one_div_pow, div_div, one_div]
  rw [hs]
  simp only [hy, termA, termB, gFun]
  push_cast
  calc (1 / 2 : ℝ) ^ (a + 1) / ((b : ℝ) + 1) ^ 2 * (1 + Real.log (record y)) ^ 2
      ≤ (1 / 2 : ℝ) ^ (a + 1) / ((b : ℝ) + 1) ^ 2 *
        (((a : ℝ) + 2) * (1 + Real.log ((b : ℝ) + 1))) ^ 2 :=
        mul_le_mul_of_nonneg_left hsq (by positivity)
    _ = _ := by ring

theorem j2_term_nonneg (x : State) : 0 ≤ source x * (1 + Real.log (record x)) ^ 2 :=
  mul_nonneg (source_pos x).le (sq_nonneg _)

theorem j2_summable : Summable (fun x : State => source x * (1 + Real.log (record x)) ^ 2) := by
  have hAB := Summable.mul_of_nonneg termA_summable termB_summable termA_nonneg termB_nonneg
  refine Summable.of_nonneg_of_le j2_term_nonneg (fun x => ?_)
    (hAB.comp_injective stateIdx_injective)
  exact j2_term_le x

theorem j2Moment_le : j2Moment ≤ 66 := by
  have hAB := Summable.mul_of_nonneg termA_summable termB_summable termA_nonneg termB_nonneg
  have hnn : ∀ p : ℕ × ℕ, 0 ≤ termA p.1 * termB p.2 := fun p =>
    mul_nonneg (termA_nonneg _) (termB_nonneg _)
  have e1 := tsum_mul_tsum_of_summable_norm (f := termA) (g := termB)
    (by simpa only [Real.norm_eq_abs, abs_of_nonneg (termA_nonneg _)] using termA_summable)
    (by simpa only [Real.norm_eq_abs, abs_of_nonneg (termB_nonneg _)] using termB_summable)
  have h1 : j2Moment ≤ ∑' x : State, termA (stateIdx x).1 * termB (stateIdx x).2 :=
    Summable.tsum_le_tsum (fun x => j2_term_le x) j2_summable
      (hAB.comp_injective stateIdx_injective)
  have h2 := tsum_comp_le_tsum_of_inj hAB hnn stateIdx_injective
  have hA0 : 0 ≤ ∑' a, termA a := tsum_nonneg termA_nonneg
  have hB0 : 0 ≤ ∑' b, termB b := tsum_nonneg termB_nonneg
  have h3 : (∑' a, termA a) * (∑' b, termB b) ≤ 11 * 6 :=
    mul_le_mul termA_tsum_le termB_tsum_le hB0 (by norm_num)
  have h4 : ∑' p : ℕ × ℕ, termA p.1 * termB p.2 = (∑' a, termA a) * (∑' b, termB b) := e1.symm
  calc j2Moment ≤ _ := h1
    _ ≤ ∑' p : ℕ × ℕ, termA p.1 * termB p.2 := h2
    _ ≤ 66 := by rw [h4]; linarith

theorem jMoment_bound : Summable (fun x : State => source x * Real.log (record x)) ∧
    jMoment ≤ 4 * Real.log 2 + 2 := by
  refine ⟨?_, ?_⟩
  · have := jTerm_summable
    simpa only [record_eq_recordOf] using this
  · rw [jMoment_eq]; exact jMoment_le

theorem moments_holds : moments :=
  ⟨jMoment_bound.1, jMoment_bound.2, j2_summable, j2Moment_le⟩

/-! ## One reset -/

/-- The total correction norm of a list of resets. -/
noncomputable def ksum (l : List Reset) : ℝ :=
  (l.map fun r => l1norm r.k).sum

theorem ksum_nil : ksum [] = 0 := by simp [ksum]

theorem ksum_cons (r : Reset) (l : List Reset) : ksum (r :: l) = l1norm r.k + ksum l := by
  simp [ksum]

theorem ksum_nonneg (l : List Reset) : 0 ≤ ksum l := by
  induction l with
  | nil => simp [ksum_nil]
  | cons r l ih => rw [ksum_cons]; exact add_nonneg (L5155.l1norm_nonneg _) ih

theorem reset_step {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) {cfg : L5157.Cfg} {r : Reset}
    (hr : admitted c d cfg r) (hR : 1 ≤ cfg.2) :
    record r.tgt ≤ cfg.2 ∧
      Real.log (9 / 8) ≤ 8 * (Real.log cfg.2 - Real.log (record r.tgt)) ∧
      l1norm r.k ≤ (8 + c * Real.log cfg.2 + d) *
        (Real.log cfg.2 - Real.log (record r.tgt)) / Real.log (9 / 8) := by
  obtain ⟨-, -, -, hg⟩ := hr
  have hδ := log_nine_eighths_pos
  have hRpos : (0 : ℝ) < cfg.2 := by exact_mod_cast hR
  have hTpos : (0 : ℝ) < record r.tgt := by exact_mod_cast record_pos r.tgt
  have hL0 : 0 ≤ Real.log cfg.2 := Real.log_nonneg (by exact_mod_cast hR)
  have hext : 0 ≤ 8 + c * Real.log cfg.2 + d := by positivity
  have hδe : Real.log (9 / 8) = Real.log 9 - Real.log 8 := Real.log_div (by norm_num) (by norm_num)
  have hl0k := L5155.l1norm_nonneg r.k
  set D := Real.log cfg.2 - Real.log (record r.tgt) with hDdef
  have key : 0 ≤ D ∧ Real.log (9 / 8) ≤ 8 * D ∧
      l1norm r.k ≤ (8 + c * Real.log cfg.2 + d) * D / Real.log (9 / 8) := by
    unfold ruleGuard at hg
    cases hch : r.charge with
    | some g =>
      rw [hch] at hg
      obtain ⟨hg1, hk, hguard⟩ := hg
      have h1 : (9 : ℝ) ^ g * (record r.tgt : ℝ) ^ 8 ≤ 8 ^ g * (cfg.2 : ℝ) ^ 8 := by
        exact_mod_cast hguard
      have h2 := Real.log_le_log (by positivity) h1
      rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
        Real.log_pow, Real.log_pow, Real.log_pow, Real.log_pow] at h2
      have hg1' : (1 : ℝ) ≤ g := by exact_mod_cast hg1
      have h3 : (g : ℝ) * Real.log (9 / 8) ≤ 8 * D := by
        rw [hδe, hDdef]; push_cast at h2; linarith
      have hD : 0 ≤ D := by nlinarith
      refine ⟨hD, by nlinarith, ?_⟩
      rw [le_div_iff₀ hδ]
      calc l1norm r.k * Real.log (9 / 8) ≤ g * Real.log (9 / 8) := by gcongr
        _ ≤ 8 * D := h3
        _ ≤ _ := by nlinarith [mul_nonneg (add_nonneg (mul_nonneg hc hL0) hd) hD]
    | none =>
      rw [hch] at hg
      obtain ⟨hguard, hk⟩ := hg
      have h2 := Real.log_le_log hTpos hguard
      rw [Real.log_mul (by norm_num) hRpos.ne', Real.log_div (by norm_num) (by norm_num)] at h2
      have h8 : Real.log (9 / 8) = Real.log 9 - Real.log 8 := hδe
      have hD : Real.log (9 / 8) ≤ D := by
        rw [h8, hDdef]; linarith
      refine ⟨by linarith, by linarith, ?_⟩
      rw [le_div_iff₀ hδ]
      have hk' : l1norm r.k ≤ c * Real.log cfg.2 + d := hk
      calc l1norm r.k * Real.log (9 / 8)
          ≤ (c * Real.log cfg.2 + d) * D :=
            mul_le_mul hk' hD hδ.le (by positivity)
        _ ≤ _ := by nlinarith
  obtain ⟨hD0, h8D, hk⟩ := key
  refine ⟨?_, h8D, hk⟩
  have : Real.log (record r.tgt) < Real.log cfg.2 := by
    have : 0 < D := by linarith
    linarith
  have h := (Real.log_lt_log_iff hTpos hRpos).mp this
  exact_mod_cast h.le

/-! ## One list of resets -/

theorem list_lemma {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) (M : ℝ) :
    ∀ (l : List Reset) (cfg : L5157.Cfg), listValid c d cfg l → 1 ≤ cfg.2 →
      Real.log cfg.2 ≤ M →
      ∃ κ : State → ℝ, Summable κ ∧ l1norm κ ≤ ksum l ∧
        (∀ y, posVec (l.foldl applyReset cfg).1 y = posVec cfg.1 y - (κ y - pushL κ y)) ∧
        1 ≤ (l.foldl applyReset cfg).2 ∧ (l.foldl applyReset cfg).2 ≤ cfg.2 ∧
        ksum l ≤ (8 + c * M + d) *
          (Real.log cfg.2 - Real.log (l.foldl applyReset cfg).2) / Real.log (9 / 8) ∧
        (l.length : ℝ) * Real.log (9 / 8) ≤
          8 * (Real.log cfg.2 - Real.log (l.foldl applyReset cfg).2) := by
  intro l
  induction l with
  | nil =>
    intro cfg _ hR _
    refine ⟨0, summable_zero, by simp [l1norm, ksum_nil], fun y => ?_, hR, le_rfl, ?_, ?_⟩
    · simp [pushL_zero]
    · simp [ksum_nil]
    · simp
  | cons r rs ih =>
    intro cfg hv hR hM
    obtain ⟨hadm, hv'⟩ := hv
    obtain ⟨hsrc, hks, hkid, -⟩ := id hadm
    obtain ⟨hle, hδD, hkn⟩ := reset_step hc hd hadm hR
    have hδ := log_nine_eighths_pos
    have hTpos : (0 : ℝ) < record r.tgt := by exact_mod_cast record_pos r.tgt
    have hRpos : (0 : ℝ) < cfg.2 := by exact_mod_cast hR
    have hlogle : Real.log (record r.tgt) ≤ Real.log cfg.2 :=
      Real.log_le_log hTpos (by exact_mod_cast hle)
    obtain ⟨κ', hκs, hκn, hκid, hκ1, hκr, hκk, hκl⟩ :=
      ih (applyReset cfg r) hv' (record_pos r.tgt) (hlogle.trans hM)
    have hD1 : 0 ≤ Real.log cfg.2 - Real.log (record r.tgt) := by linarith
    have hL0 : 0 ≤ Real.log cfg.2 := Real.log_nonneg (by exact_mod_cast hR)
    have hcM : c * Real.log cfg.2 ≤ c * M := mul_le_mul_of_nonneg_left hM hc
    refine ⟨r.k + κ', hks.add hκs, ?_, fun y => ?_, hκ1, hκr.trans hle, ?_, ?_⟩
    · have := L5155.l1norm_add_le hks hκs
      rw [ksum_cons]
      linarith
    · have e1 := hκid y
      have e2 : posVec (applyReset cfg r).1 y = L5155.delta r.tgt.1 y := rfl
      have e3 : posVec cfg.1 y = L5155.delta r.src.1 y := by rw [hsrc]; rfl
      have e4 := hkid y
      have e5 : pushL (r.k + κ') y = pushL r.k y + pushL κ' y := by
        rw [pushL_add hks hκs]; rfl
      simp only [List.foldl_cons, Pi.add_apply]
      rw [e1, e2, e3, e5]
      linarith
    · rw [ksum_cons]
      simp only [List.foldl_cons]
      have h1 : l1norm r.k ≤ (8 + c * M + d) *
          (Real.log cfg.2 - Real.log (record r.tgt)) / Real.log (9 / 8) := by
        refine hkn.trans ?_
        gcongr
      have e : (8 + c * M + d) * (Real.log cfg.2 - Real.log (record r.tgt)) / Real.log (9 / 8) +
          (8 + c * M + d) * (Real.log (applyReset cfg r).2 -
            Real.log (rs.foldl applyReset (applyReset cfg r)).2) / Real.log (9 / 8) =
          (8 + c * M + d) * (Real.log cfg.2 -
            Real.log (rs.foldl applyReset (applyReset cfg r)).2) / Real.log (9 / 8) := by
        have : Real.log (applyReset cfg r).2 = Real.log (record r.tgt) := rfl
        rw [this]; ring
      linarith
    · simp only [List.foldl_cons, List.length_cons, Nat.cast_add, Nat.cast_one]
      have : Real.log (applyReset cfg r).2 = Real.log (record r.tgt) := rfl
      rw [this] at hκl
      linarith

/-! ## One label -/

theorem postCfg_eq (P : Plan) (x : State) (t : ℕ) :
    postCfg P x t = (P x t).foldl applyReset (preCfg P x t) := by
  cases t <;> rfl

theorem label_inv {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) {P : Plan} (hv : runValid c d P)
    (x : State) :
    ∀ t, 1 ≤ (preCfg P x t).2 ∧ (preCfg P x t).2 ≤ record x ∧
      ∑ s ∈ Finset.range t, ksum (P x s) ≤ (8 + c * Real.log (record x) + d) *
        (Real.log (record x) - Real.log (preCfg P x t).2) / Real.log (9 / 8) ∧
      ((∑ s ∈ Finset.range t, (P x s).length : ℕ) : ℝ) * Real.log (9 / 8) ≤
        8 * (Real.log (record x) - Real.log (preCfg P x t).2) := by
  intro t
  induction t with
  | zero =>
    refine ⟨record_pos x, le_rfl, ?_, ?_⟩
    · simp [preCfg, initCfg]
    · simp [preCfg, initCfg]
  | succ t ih =>
    obtain ⟨h1, h2, h3, h4⟩ := ih
    have hlog : Real.log (preCfg P x t).2 ≤ Real.log (record x) :=
      Real.log_le_log (by exact_mod_cast h1) (by exact_mod_cast h2)
    obtain ⟨-, -, -, -, h5, h6, h7, h8⟩ := list_lemma hc hd (Real.log (record x)) (P x t)
      (preCfg P x t) (hv x t) h1 hlog
    have e : (preCfg P x (t + 1)).2 = ((P x t).foldl applyReset (preCfg P x t)).2 := by
      rw [← postCfg_eq]; rfl
    rw [e, Finset.sum_range_succ, Finset.sum_range_succ, Nat.cast_add]
    refine ⟨h5, h6.trans h2, ?_, ?_⟩
    · have : (8 + c * Real.log (record x) + d) * (Real.log (record x) - Real.log (preCfg P x t).2) /
          Real.log (9 / 8) + (8 + c * Real.log (record x) + d) *
          (Real.log (preCfg P x t).2 - Real.log ((P x t).foldl applyReset (preCfg P x t)).2) /
            Real.log (9 / 8) = (8 + c * Real.log (record x) + d) *
          (Real.log (record x) - Real.log ((P x t).foldl applyReset (preCfg P x t)).2) /
            Real.log (9 / 8) := by ring
      linarith
    · linarith

theorem corr_bound {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) {P : Plan} (hv : runValid c d P)
    (x : State) (N : ℕ) :
    corrUpTo P x N ≤ (8 + c * Real.log (record x) + d) * Real.log (record x) /
      Real.log (9 / 8) := by
  obtain ⟨h1, -, h3, -⟩ := label_inv hc hd hv x N
  have hδ := log_nine_eighths_pos
  have h0 : 0 ≤ Real.log (preCfg P x N).2 := Real.log_nonneg (by exact_mod_cast h1)
  have hL0 := log_record_nonneg x
  have hext : 0 ≤ 8 + c * Real.log (record x) + d := by positivity
  refine le_trans h3 ?_
  gcongr
  linarith

theorem len_bound {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) {P : Plan} (hv : runValid c d P)
    (x : State) (N : ℕ) :
    ((∑ s ∈ Finset.range N, (P x s).length : ℕ) : ℝ) ≤
      8 * Real.log (record x) / Real.log (9 / 8) := by
  obtain ⟨h1, -, -, h4⟩ := label_inv hc hd hv x N
  have hδ := log_nine_eighths_pos
  have h0 : 0 ≤ Real.log (preCfg P x N).2 := Real.log_nonneg (by exact_mod_cast h1)
  rw [le_div_iff₀ hδ]
  linarith

theorem finitely_many_resets {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) {P : Plan}
    (hv : runValid c d P) (x : State) : ∃ N, ∀ t, N ≤ t → P x t = [] := by
  by_contra hcon'
  have hcon : ∀ N, ∃ t, N ≤ t ∧ P x t ≠ [] := fun N => by
    by_contra h
    exact hcon' ⟨N, fun t ht => by_contra fun hne => h ⟨t, ht, hne⟩⟩
  have hS : ∀ n : ℕ, ∃ N, n ≤ ∑ s ∈ Finset.range N, (P x s).length := by
    intro n
    induction n with
    | zero => exact ⟨0, Nat.zero_le _⟩
    | succ n ih =>
      obtain ⟨N, hN⟩ := ih
      obtain ⟨t, ht, hne⟩ := hcon N
      refine ⟨t + 1, ?_⟩
      have h1 : ∑ s ∈ Finset.range N, (P x s).length ≤ ∑ s ∈ Finset.range t, (P x s).length :=
        Finset.sum_le_sum_of_subset (Finset.range_mono ht)
      rw [Finset.sum_range_succ]
      have : 0 < (P x t).length := List.length_pos_of_ne_nil hne
      omega
  have hδ := log_nine_eighths_pos
  obtain ⟨N, hN⟩ := hS (⌈8 * Real.log (record x) / Real.log (9 / 8)⌉₊ + 1)
  have h1 := len_bound hc hd hv x N
  have h2 : ((⌈8 * Real.log (record x) / Real.log (9 / 8)⌉₊ + 1 : ℕ) : ℝ) ≤
      ((∑ s ∈ Finset.range N, (P x s).length : ℕ) : ℝ) := by exact_mod_cast hN
  have h3 := Nat.le_ceil (8 * Real.log (record x) / Real.log (9 / 8))
  rw [Nat.cast_add, Nat.cast_one] at h2
  linarith

theorem corrUpTo_nonneg (P : Plan) (x : State) (N : ℕ) : 0 ≤ corrUpTo P x N :=
  Finset.sum_nonneg (fun _ _ => ksum_nonneg _)

theorem corrUpTo_eq (P : Plan) (x : State) (N : ℕ) :
    corrUpTo P x N = ∑ s ∈ Finset.range N, ksum (P x s) := rfl

/-- The per-label bound `[8 ln R0 + (c+d)(1 + ln R0)^2] / ln(9/8)`. -/
noncomputable def cbd (c d : ℝ) (x : State) : ℝ :=
  (8 * Real.log (record x) + (c + d) * (1 + Real.log (record x)) ^ 2) / Real.log (9 / 8)

theorem cbd_nonneg {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) (x : State) : 0 ≤ cbd c d x := by
  have := log_record_nonneg x
  have := log_nine_eighths_pos
  unfold cbd
  positivity

theorem cbd_summable (c d : ℝ) :
    Summable (fun x : State => source x * cbd c d x) ∧
      ∑' x : State, source x * cbd c d x =
        (8 * jMoment + (c + d) * j2Moment) / Real.log (9 / 8) := by
  have h1 := jMoment_bound.1
  have h2 := j2_summable
  have e : (fun x : State => source x * cbd c d x) = fun x =>
      (8 / Real.log (9 / 8)) * (source x * Real.log (record x)) +
        ((c + d) / Real.log (9 / 8)) * (source x * (1 + Real.log (record x)) ^ 2) := by
    funext x; unfold cbd; ring
  rw [e]
  refine ⟨(h1.mul_left _).add (h2.mul_left _), ?_⟩
  rw [Summable.tsum_add (h1.mul_left _) (h2.mul_left _), tsum_mul_left, tsum_mul_left]
  unfold jMoment j2Moment
  ring

theorem corr_le_cbd {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) {P : Plan} (hv : runValid c d P)
    (x : State) (N : ℕ) : corrUpTo P x N ≤ cbd c d x := by
  refine (corr_bound hc hd hv x N).trans ?_
  have hδ := log_nine_eighths_pos
  have hL0 := log_record_nonneg x
  unfold cbd
  gcongr
  nlinarith [mul_nonneg hc hL0, mul_nonneg hd hL0, mul_nonneg hc (sq_nonneg (Real.log (record x))),
    mul_nonneg hd (sq_nonneg (Real.log (record x)))]

theorem label_bound {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) {P : Plan} (hv : runValid c d P)
    (x : State) (N : ℕ) :
    l1norm (occupation N (L5155.delta x.1) -
      ∑ t ∈ Finset.range N, posVec (postCfg P x t).1) ≤ 2 * cbd c d x := by
  have key : ∀ t, ∃ κ : State → ℝ, Summable κ ∧ l1norm κ ≤ ksum (P x t) ∧
      ∀ y, posVec (postCfg P x t).1 y = posVec (preCfg P x t).1 y - (κ y - pushL κ y) := by
    intro t
    obtain ⟨h1, h2, -, -⟩ := label_inv hc hd hv x t
    obtain ⟨κ, h1, h2, h3, -⟩ := list_lemma hc hd (Real.log (record x)) (P x t) (preCfg P x t)
      (hv x t) h1 (Real.log_le_log (by exact_mod_cast h1) (by exact_mod_cast h2))
    rw [← postCfg_eq] at h3
    exact ⟨κ, h1, h2, h3⟩
  choose κ hκs hκn hκid using key
  have hF : ∀ t, Summable (posVec (postCfg P x t).1) := fun t => posVec_summable _
  have h0 : ∀ y, posVec (postCfg P x 0).1 y =
      L5155.delta x.1 y - (κ 0 y - pushL (κ 0) y) := fun y => hκid 0 y
  have hs : ∀ t y, posVec (postCfg P x (t + 1)).1 y =
      pushL (posVec (postCfg P x t).1) y - (κ (t + 1) y - pushL (κ (t + 1)) y) := by
    intro t y
    rw [hκid (t + 1) y]
    show posVec (stepPos (postCfg P x t).1) y - _ = _
    rw [← pushL_posVec]
  refine (abstract_bound (L5155.delta_summable x.1) hF hκs h0 hs N).trans ?_
  have : ∑ s ∈ Finset.range N, l1norm (κ s) ≤ ∑ s ∈ Finset.range N, ksum (P x s) :=
    Finset.sum_le_sum (fun s _ => hκn s)
  have h2 := corr_le_cbd hc hd hv x N
  rw [corrUpTo_eq] at h2
  linarith

theorem projSource_eq (P : Plan) (t : ℕ) :
    projSource P t = wsum (fun x => posVec (postCfg P x t).1) := by
  funext y
  unfold projSource wsum
  refine tsum_congr (fun x => ?_)
  show _ = source x * posVec (postCfg P x t).1 y
  rw [posVec_apply]

/-- The error vector of one label up to time `N`. -/
noncomputable def labelErr (P : Plan) (N : ℕ) (x : State) : State → ℝ :=
  occupation N (L5155.delta x.1) - ∑ t ∈ Finset.range N, posVec (postCfg P x t).1

theorem transport_holds : transport := by
  intro c d hc hd P hv
  refine ⟨fun x => finitely_many_resets hc hd hv x, fun N => ?_, fun t => ?_, fun N => ?_⟩
  · have hs := (cbd_summable c d).1
    have hnn : ∀ x : State, 0 ≤ source x * corrUpTo P x N := fun x =>
      mul_nonneg (source_pos x).le (corrUpTo_nonneg P x N)
    have hle : ∀ x : State, source x * corrUpTo P x N ≤ source x * cbd c d x := fun x =>
      mul_le_mul_of_nonneg_left (corr_le_cbd hc hd hv x N) (source_pos x).le
    refine ⟨Summable.of_nonneg_of_le hnn hle hs, ?_⟩
    rw [← (cbd_summable c d).2]
    exact Summable.tsum_le_tsum hle (Summable.of_nonneg_of_le hnn hle hs) hs
  · rw [projSource_eq]
    refine ⟨wsum_summable (posVec_wok _), fun y => ?_⟩
    unfold wsum
    refine tsum_nonneg (fun x => ?_)
    show 0 ≤ source x * posVec (postCfg P x t).1 y
    rw [posVec_apply]
    have := (source_pos x).le
    split_ifs <;> simp [this]
  · have hA := wok_occupation delta_wok N
    have hB := wok_finsum (G := fun t x => posVec (postCfg P x t).1)
      (fun t => posVec_wok _) N
    have hdiff : occupation N source - ∑ t ∈ Finset.range N, projSource P t =
        wsum (labelErr P N) := by
      have e1 : occupation N source = wsum (fun x => occupation N (L5155.delta x.1)) := by
        rw [source_eq_wsum, occupation_wsum delta_wok N]
      have e2 : ∑ t ∈ Finset.range N, projSource P t =
          wsum (fun x => ∑ t ∈ Finset.range N, posVec (postCfg P x t).1) := by
        simp only [projSource_eq]
        exact wsum_finsum (G := fun t x => posVec (postCfg P x t).1) (fun t => posVec_wok _) N
      rw [e1, e2, wsum_sub hA hB]
      rfl
    have hEs : ∀ x, Summable (labelErr P N x) := fun x =>
      (occupation_summable (L5155.delta_summable x.1) N).sub
        (l1norm_sum_le (κ := fun t => posVec (postCfg P x t).1) (fun t => posVec_summable _) N).1
    have hEb : ∀ x, l1norm (labelErr P N x) ≤ 2 * cbd c d x := fun x => label_bound hc hd hv x N
    have hs2 : Summable (fun x : State => source x * (2 * cbd c d x)) := by
      have := (cbd_summable c d).1.mul_left 2
      refine this.congr (fun x => ?_)
      ring
    have hEw : WOK (labelErr P N) := by
      refine ⟨hEs, Summable.of_nonneg_of_le
        (fun x => mul_nonneg (source_pos x).le (L5155.l1norm_nonneg _)) (fun x => ?_) hs2⟩
      exact mul_le_mul_of_nonneg_left (hEb x) (source_pos x).le
    rw [hdiff]
    refine (L5150.sq_summable (wsum_summable hEw)).2.trans ?_
    refine (wsum_l1 hEw).trans ?_
    calc ∑' x, source x * l1norm (labelErr P N x)
        ≤ ∑' x, source x * (2 * cbd c d x) :=
          Summable.tsum_le_tsum (fun x => mul_le_mul_of_nonneg_left (hEb x) (source_pos x).le)
            hEw.wnorm hs2
      _ = 2 * ∑' x, source x * cbd c d x := by
          rw [← tsum_mul_left]
          exact tsum_congr (fun x => by ring)
      _ = (16 * jMoment + 2 * (c + d) * j2Moment) / Real.log (9 / 8) := by
          rw [(cbd_summable c d).2]
          ring

theorem claim : statement := ⟨moments_holds, transport_holds⟩

end Collatz.L5167
