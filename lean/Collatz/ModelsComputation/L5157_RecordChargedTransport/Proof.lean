/-
Collatz/ModelsComputation/L5157_RecordChargedTransport/Proof.lean -- proof of
claim L5157.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5157_record_charged_transport
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The source moment: `log m <= sqrt m`, the telescoping tail bound
  `log (m+1)/(m+1)^2 <= 2 (1/sqrt m - 1/sqrt (m+1))`, and the product sums
  over `(j - 1, v - 1)` give `J(a) <= 4 log 2 + 2` (`momentG_summable`,
  `jMoment_le`, `momentBound_holds`).
* Weighted sums of label vectors (`wsum`, `WOK`): summability and the `ell1`
  bound by Fubini (`wsum_summable`, `wsum_l1`), and commutation with `L`,
  its iterates and the occupation (`pushL_wsum`, `iter_wsum`,
  `occupation_wsum`).
* The abstract record summation: from `F_0 = g - (I-L) k_0` and
  `F_(t+1) = L F_t - (I-L) k_(t+1)` the occupation error is
  `sum_(s<=M) k_s - L Phi_M` with `Phi_(t+1) = L Phi_t + k_(t+1)`, so its
  `ell1` norm is at most `2 sum ||k_s||_1` (`abstract_diff`, `abstract_bound`).
* One label: a list of admitted resets contributes a vector `k` with
  `||k||_1 <= 8 c` and updates the position by `-(I-L) k` while the stored
  record shrinks by `(8/9)^c` (`list_lemma`); `L` of a point mass is the point
  mass of the actual `Q` step, killing included (`pushL_posVec`). The record
  stays a positive integer, hence the total charge is at most
  `log(H(x)+1)/log(9/8)` (`preCfg_record_pos`, `charge_budget`) and the label
  error is at most `16` times its charge (`label_bound`).
* The transport bound sums the label errors against `a` (`recordTransport_holds`).
* The three rule families: the W rule and the excursion rule from L5155 and
  L5156 (`wFamily_holds`, `excursionFamily_holds`); the `(OOE)^k` rule is
  built here: the literal word (`ooe_pow`), the burst chain
  `Q(pi(8u-5)) = pi(9u-5)` (`burst_step`, `burst_chain`), the address of
  `y = 8^k q - 5`, membership in `D` and the height gain
  (`ooeFamily_holds`); the correction vector `-sum_(i<k) L^i delta_p`
  (`corr_of_iter`).
-/
import Collatz.ModelsComputation.L5157_RecordChargedTransport.Statement
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Proof
import Collatz.ModelsComputation.L5155_ShiftedHeadTransport.Proof
import Collatz.ModelsComputation.L5156_ExcursionHeadFamily.Proof
import Mathlib

namespace Collatz.L5157

open Collatz.L5150

/-! ## The source moment -/

theorem log_le_sqrt {m : ℝ} (hm : 0 < m) : Real.log m ≤ Real.sqrt m := by
  have ha : 0 < Real.sqrt m := Real.sqrt_pos.mpr hm
  have h1 : Real.log (Real.sqrt m / 2) ≤ Real.sqrt m / 2 - 1 :=
    Real.log_le_sub_one_of_pos (by positivity)
  have h2 : Real.log (Real.sqrt m / 2) = Real.log (Real.sqrt m) - Real.log 2 := by
    rw [Real.log_div ha.ne' (by norm_num)]
  have h3 : Real.log m = 2 * Real.log (Real.sqrt m) := by
    conv_lhs => rw [← Real.sq_sqrt hm.le]
    rw [Real.log_pow]; norm_num
  have h4 := Real.log_two_lt_d9
  linarith

/-- The telescoping bound `log (m+1) / (m+1)^2 <= 2 (1/sqrt m - 1/sqrt (m+1))`. -/
theorem log_tail_le {m : ℝ} (hm : 1 ≤ m) :
    Real.log (m + 1) / (m + 1) ^ 2 ≤ 2 * (1 / Real.sqrt m - 1 / Real.sqrt (m + 1)) := by
  have hm0 : 0 < m := by linarith
  set a := Real.sqrt (m + 1) with ha_def
  set b := Real.sqrt m with hb_def
  have hb : 0 < b := Real.sqrt_pos.mpr hm0
  have ha : 0 < a := Real.sqrt_pos.mpr (by linarith)
  have hab2 : a ^ 2 = b ^ 2 + 1 := by
    rw [ha_def, hb_def, Real.sq_sqrt (by linarith), Real.sq_sqrt hm0.le]
  have hba : b ≤ a := by nlinarith
  have hlog : Real.log (m + 1) ≤ a := log_le_sqrt (by linarith)
  have hm1 : m + 1 = a ^ 2 := by rw [ha_def, Real.sq_sqrt (by linarith)]
  rw [hm1]
  have h1 : Real.log (a ^ 2) / (a ^ 2) ^ 2 ≤ 1 / a ^ 3 := by
    rw [← hm1, div_le_div_iff₀ (by positivity) (by positivity)]
    rw [hm1]
    have : Real.log (a ^ 2) ≤ a := by rw [← hm1]; exact hlog
    nlinarith [pow_pos ha 3, pow_pos ha 4]
  refine h1.trans ?_
  rw [div_sub_div _ _ hb.ne' ha.ne', ← mul_div_assoc, div_le_div_iff₀ (by positivity)
    (by positivity)]
  nlinarith [mul_pos hb ha, pow_pos ha 3, pow_pos hb 2, mul_pos (mul_pos hb ha) ha]

/-- `log (b+1) / (b+1)^2`. -/
noncomputable def termD (b : ℕ) : ℝ :=
  Real.log ((b : ℝ) + 1) / ((b : ℝ) + 1) ^ 2

theorem termD_nonneg (b : ℕ) : 0 ≤ termD b := by
  unfold termD
  have : 0 ≤ Real.log ((b : ℝ) + 1) := Real.log_nonneg (by linarith [Nat.cast_nonneg (α := ℝ) b])
  positivity

theorem sum_termD_le (M : ℕ) (hM : 1 ≤ M) :
    ∑ b ∈ Finset.range M, termD b ≤ 2 - 2 / Real.sqrt M := by
  induction M, hM using Nat.le_induction with
  | base => simp [termD]
  | succ M hM ih =>
    rw [Finset.sum_range_succ]
    have h := log_tail_le (m := (M : ℝ)) (by exact_mod_cast hM)
    have h2 : termD M ≤ 2 * (1 / Real.sqrt M - 1 / Real.sqrt ((M : ℝ) + 1)) := h
    push_cast
    have e1 : 2 / Real.sqrt M = 2 * (1 / Real.sqrt M) := by ring
    have e2 : 2 / Real.sqrt ((M : ℝ) + 1) = 2 * (1 / Real.sqrt ((M : ℝ) + 1)) := by ring
    linarith

theorem termD_summable : Summable termD := by
  refine summable_of_sum_range_le termD_nonneg (c := 2) (fun M => ?_)
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp
  · have := sum_termD_le M hM
    have : 0 ≤ 2 / Real.sqrt M := by positivity
    linarith

theorem termD_tsum_le : ∑' b, termD b ≤ 2 := by
  refine Real.tsum_le_of_sum_range_le termD_nonneg (fun M => ?_)
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp
  · have := sum_termD_le M hM
    have : 0 ≤ 2 / Real.sqrt M := by positivity
    linarith

theorem sum_inv_sq_le :
    Summable (fun b : ℕ => 1 / ((b : ℝ) + 1) ^ 2) ∧ ∑' b : ℕ, 1 / ((b : ℝ) + 1) ^ 2 ≤ 2 := by
  have h := (hasSum_nat_add_iff' 1).mpr hasSum_zeta_two
  have h' : HasSum (fun b : ℕ => 1 / ((b : ℝ) + 1) ^ 2) (Real.pi ^ 2 / 6) := by
    simpa using h
  refine ⟨h'.summable, ?_⟩
  rw [h'.tsum_eq]
  have := Real.pi_lt_d2
  have := Real.pi_pos
  nlinarith

theorem sum_nat_mul_half :
    HasSum (fun a : ℕ => ((a : ℝ) + 1) * (1 / 2 : ℝ) ^ (a + 1)) 2 := by
  have h := hasSum_coe_mul_geometric_of_norm_lt_one (𝕜 := ℝ) (r := (1 / 2 : ℝ))
    (by rw [Real.norm_eq_abs, abs_of_pos (by norm_num)]; norm_num)
  have h2 := (hasSum_nat_add_iff' 1).mpr h
  have h3 : (1 / 2 : ℝ) / (1 - 1 / 2) ^ 2 = 2 := by norm_num
  rw [h3] at h2
  simpa using h2

theorem sum_half :
    HasSum (fun a : ℕ => (1 / 2 : ℝ) ^ (a + 1)) 1 := by
  have h := hasSum_geometric_two
  have h2 := (hasSum_nat_add_iff' 1).mpr h
  norm_num at h2
  simpa [one_div, inv_pow] using h2

/-- The two pieces of the moment, over indices `(j - 1, v - 1)`. -/
noncomputable def momentG (p : ℕ × ℕ) : ℝ :=
  (((p.1 : ℝ) + 1) * (1 / 2 : ℝ) ^ (p.1 + 1) * Real.log 2) * (1 / ((p.2 : ℝ) + 1) ^ 2) +
    (1 / 2 : ℝ) ^ (p.1 + 1) * termD p.2

theorem momentG_eq (x : State) :
    source x * Real.log (recordOf x) = momentG (x.1.1 - 1, x.1.2 - 1) := by
  obtain ⟨⟨j, v⟩, hj, hv, -, -⟩ := x
  obtain ⟨a, rfl⟩ : ∃ a, j = a + 1 := ⟨j - 1, by omega⟩
  obtain ⟨b, rfl⟩ : ∃ b, v = b + 1 := ⟨v - 1, by omega⟩
  have hpos : 1 ≤ 2 ^ (a + 1) * (b + 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hrec : (recordOf ⟨(a + 1, b + 1), hj, hv, by assumption, by assumption⟩ : ℝ) =
      2 ^ (a + 1) * ((b : ℝ) + 1) := by
    simp only [recordOf, L5155.shiftH]
    rw [Nat.sub_add_cancel hpos]
    push_cast; ring
  rw [hrec, Real.log_mul (by positivity) (by positivity), Real.log_pow]
  simp only [source, momentG, Nat.add_sub_cancel]
  push_cast
  unfold termD
  simp only [one_div, inv_pow]
  field_simp

theorem momentG_nonneg (p : ℕ × ℕ) : 0 ≤ momentG p := by
  unfold momentG
  have := termD_nonneg p.2
  have := Real.log_pos (by norm_num : (1 : ℝ) < 2)
  positivity

theorem momentG_summable : Summable momentG ∧ ∑' p, momentG p ≤ 4 * Real.log 2 + 2 := by
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num : (1 : ℝ) < 2)
  obtain ⟨hB, hBle⟩ := sum_inv_sq_le
  have hA := sum_nat_mul_half.mul_right (Real.log 2)
  have hC := sum_half
  have hA0 : ∀ a : ℕ, 0 ≤ ((a : ℝ) + 1) * (1 / 2 : ℝ) ^ (a + 1) * Real.log 2 := fun a => by
    positivity
  have hB0 : ∀ b : ℕ, 0 ≤ 1 / ((b : ℝ) + 1) ^ 2 := fun b => by positivity
  have hC0 : ∀ a : ℕ, 0 ≤ (1 / 2 : ℝ) ^ (a + 1) := fun a => by positivity
  have h1 := Summable.mul_of_nonneg hA.summable hB hA0 hB0
  have h2 := Summable.mul_of_nonneg hC.summable termD_summable hC0 termD_nonneg
  have hs : Summable momentG := h1.add h2
  refine ⟨hs, ?_⟩
  have e1 := tsum_mul_tsum_of_summable_norm (f := fun a : ℕ =>
      ((a : ℝ) + 1) * (1 / 2 : ℝ) ^ (a + 1) * Real.log 2) (g := fun b : ℕ =>
      1 / ((b : ℝ) + 1) ^ 2)
    (by simpa only [Real.norm_eq_abs, abs_of_nonneg (hA0 _)] using hA.summable)
    (by simpa only [Real.norm_eq_abs, abs_of_nonneg (hB0 _)] using hB)
  have e2 := tsum_mul_tsum_of_summable_norm (f := fun a : ℕ => (1 / 2 : ℝ) ^ (a + 1))
    (g := termD)
    (by simpa only [Real.norm_eq_abs, abs_of_nonneg (hC0 _)] using hC.summable)
    (by simpa only [Real.norm_eq_abs, abs_of_nonneg (termD_nonneg _)] using termD_summable)
  have hsplit : ∑' p, momentG p = (∑' a : ℕ, ((a : ℝ) + 1) * (1 / 2 : ℝ) ^ (a + 1) *
        Real.log 2) * (∑' b : ℕ, 1 / ((b : ℝ) + 1) ^ 2) +
      (∑' a : ℕ, (1 / 2 : ℝ) ^ (a + 1)) * ∑' b, termD b := by
    rw [e1, e2, ← Summable.tsum_add h1 h2]
    rfl
  rw [hsplit, hA.tsum_eq, hC.tsum_eq]
  have hBnn : 0 ≤ ∑' b : ℕ, 1 / ((b : ℝ) + 1) ^ 2 := tsum_nonneg hB0
  nlinarith [termD_tsum_le]

/-- The index `(j - 1, v - 1)` of a state. -/
def stateIdx (x : State) : ℕ × ℕ :=
  (x.1.1 - 1, x.1.2 - 1)

theorem stateIdx_injective : Function.Injective stateIdx := by
  intro x y h
  have h1 := congrArg Prod.fst h
  have h2 := congrArg Prod.snd h
  simp only [stateIdx] at h1 h2
  have := x.2.1; have := x.2.2.1; have := y.2.1; have := y.2.2.1
  exact Subtype.ext (Prod.ext (by omega) (by omega))

theorem jTerm_eq : (fun x : State => source x * Real.log (recordOf x)) =
    momentG ∘ stateIdx := funext momentG_eq

theorem jTerm_summable : Summable (fun x : State => source x * Real.log (recordOf x)) := by
  rw [jTerm_eq]
  exact momentG_summable.1.comp_injective stateIdx_injective

theorem jMoment_le : jMoment ≤ 4 * Real.log 2 + 2 := by
  unfold jMoment
  rw [jTerm_eq]
  exact (tsum_comp_le_tsum_of_inj momentG_summable.1 momentG_nonneg
    stateIdx_injective).trans momentG_summable.2

theorem log_nine_eighths_pos : 0 < Real.log (9 / 8) := Real.log_pos (by norm_num)

theorem momentBound_holds : momentBound := by
  refine ⟨jTerm_summable, jMoment_le, ?_⟩
  exact div_le_div_of_nonneg_right (by linarith [jMoment_le]) log_nine_eighths_pos.le

/-! ## Weighted sums of label vectors -/

/-- The weighted sum `y ↦ ∑' x, a(x) G_x(y)` of a family of label vectors. -/
noncomputable def wsum (G : State → State → ℝ) (y : State) : ℝ :=
  ∑' x : State, source x * G x y

/-- The family is summable label by label and in the weighted `ell1` norm. -/
structure WOK (G : State → State → ℝ) : Prop where
  summ : ∀ x, Summable (G x)
  wnorm : Summable (fun x => source x * l1norm (G x))

theorem wok_summable {G : State → State → ℝ} (h : WOK G) :
    Summable (Function.uncurry fun x y => source x * G x y) := by
  refine Summable.of_norm ?_
  have h0 : 0 ≤ fun p : State × State => ‖Function.uncurry (fun x y => source x * G x y) p‖ :=
    fun p => norm_nonneg _
  refine (summable_prod_of_nonneg h0).mpr ⟨fun x => ?_, ?_⟩
  · simp only [Function.uncurry_apply_pair, norm_mul, Real.norm_eq_abs,
      abs_of_pos (source_pos x)]
    exact ((h.summ x).abs).mul_left _
  · refine (h.wnorm).congr (fun x => ?_)
    simp only [Function.uncurry_apply_pair, norm_mul, Real.norm_eq_abs,
      abs_of_pos (source_pos x), l1norm]
    rw [tsum_mul_left]

theorem wsum_summable {G : State → State → ℝ} (h : WOK G) : Summable (wsum G) := by
  have h1 := wok_summable h
  have h2 : Summable (fun p : State × State => source p.2 * G p.2 p.1) :=
    (Equiv.prodComm State State).summable_iff.mpr h1
  exact h2.prod

theorem wsum_l1 {G : State → State → ℝ} (h : WOK G) :
    l1norm (wsum G) ≤ ∑' x, source x * l1norm (G x) := by
  have h1 := wok_summable h
  have habs : Summable (Function.uncurry fun x y => |source x * G x y|) := by
    exact h1.abs
  have hs : Summable (wsum G) := wsum_summable h
  unfold l1norm
  calc ∑' y, |wsum G y| ≤ ∑' y, ∑' x, |source x * G x y| := by
        refine Summable.tsum_le_tsum (fun y => ?_) hs.abs ?_
        · unfold wsum
          have : Summable fun x => |source x * G x y| := by
            have := habs.prod_symm.prod_factor y
            simpa using this
          simpa using norm_tsum_le_tsum_norm (f := fun x => source x * G x y) (by simpa using this)
        · have := habs.prod_symm.prod
          simpa using this
    _ = ∑' x, ∑' y, |source x * G x y| := habs.tsum_comm
    _ = ∑' x, source x * ∑' y, |G x y| := by
        refine tsum_congr (fun x => ?_)
        simp only [abs_mul, abs_of_pos (source_pos x)]
        rw [tsum_mul_left]

theorem wok_of_bound {G : State → State → ℝ} (hs : ∀ x, Summable (G x)) {B : ℝ}
    (hB : ∀ x, l1norm (G x) ≤ B) : WOK G :=
  ⟨hs, Summable.of_nonneg_of_le
    (fun x => mul_nonneg (source_pos x).le (L5155.l1norm_nonneg _))
    (fun x => mul_le_mul_of_nonneg_left (hB x) (source_pos x).le)
    (source_summable.mul_right B)⟩

theorem wok_pushL {G : State → State → ℝ} (h : WOK G) : WOK (fun x => pushL (G x)) :=
  ⟨fun x => (pushL_summable (h.summ x)).1,
    Summable.of_nonneg_of_le
      (fun x => mul_nonneg (source_pos x).le (L5155.l1norm_nonneg _))
      (fun x => mul_le_mul_of_nonneg_left (pushL_summable (h.summ x)).2 (source_pos x).le)
      h.wnorm⟩

theorem wsum_term_summable {G : State → State → ℝ} (h : WOK G) (y : State) :
    Summable (fun x => source x * G x y) := by
  have := (wok_summable h).prod_symm.prod_factor y
  simpa using this

theorem pushL_wsum {G : State → State → ℝ} (h : WOK G) :
    pushL (wsum G) = wsum (fun x => pushL (G x)) := by
  funext y
  have hu : Summable (Function.uncurry fun x z =>
      if burstSucc z.1 = y.1 then source x * G x z else 0) :=
    Summable.of_norm_bounded (wok_summable h).abs (fun p => by
      show ‖if burstSucc p.2.1 = y.1 then source p.1 * G p.1 p.2 else 0‖ ≤
        |source p.1 * G p.1 p.2|
      rw [Real.norm_eq_abs]
      split_ifs
      · exact le_rfl
      · rw [abs_zero]; exact abs_nonneg _)
  unfold pushL wsum
  calc ∑' z : State, (if burstSucc z.1 = y.1 then ∑' x : State, source x * G x z else 0)
      = ∑' z : State, ∑' x : State, (if burstSucc z.1 = y.1 then source x * G x z else 0) := by
        refine tsum_congr (fun z => ?_)
        split_ifs <;> simp
    _ = ∑' x : State, ∑' z : State, (if burstSucc z.1 = y.1 then source x * G x z else 0) :=
        hu.tsum_comm
    _ = ∑' x : State, source x * ∑' z : State, (if burstSucc z.1 = y.1 then G x z else 0) := by
        refine tsum_congr (fun x => ?_)
        rw [← tsum_mul_left]
        refine tsum_congr (fun z => ?_)
        split_ifs <;> simp

theorem wok_iter {G : State → State → ℝ} (h : WOK G) (t : ℕ) :
    WOK (fun x => pushL^[t] (G x)) := by
  induction t with
  | zero => exact h
  | succ t ih =>
    have := wok_pushL ih
    simpa only [Function.iterate_succ_apply'] using this

theorem iter_wsum {G : State → State → ℝ} (h : WOK G) (t : ℕ) :
    pushL^[t] (wsum G) = wsum (fun x => pushL^[t] (G x)) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [Function.iterate_succ_apply', ih, pushL_wsum (wok_iter h t)]
    simp only [Function.iterate_succ_apply']

theorem wsum_sub {G G' : State → State → ℝ} (h : WOK G) (h' : WOK G') :
    wsum G - wsum G' = wsum (fun x => G x - G' x) := by
  funext y
  simp only [wsum, Pi.sub_apply, mul_sub]
  rw [Summable.tsum_sub (wsum_term_summable h y) (wsum_term_summable h' y)]

theorem wsum_add {G G' : State → State → ℝ} (h : WOK G) (h' : WOK G') :
    wsum G + wsum G' = wsum (fun x => G x + G' x) := by
  funext y
  simp only [wsum, Pi.add_apply, mul_add]
  rw [Summable.tsum_add (wsum_term_summable h y) (wsum_term_summable h' y)]

theorem wok_add {G G' : State → State → ℝ} (h : WOK G) (h' : WOK G') :
    WOK (fun x => G x + G' x) :=
  ⟨fun x => (h.summ x).add (h'.summ x),
    Summable.of_nonneg_of_le
      (fun x => mul_nonneg (source_pos x).le (L5155.l1norm_nonneg _))
      (fun x => by
        rw [← mul_add]
        exact mul_le_mul_of_nonneg_left (L5155.l1norm_add_le (h.summ x) (h'.summ x))
          (source_pos x).le)
      (h.wnorm.add h'.wnorm)⟩

theorem wok_occupation {G : State → State → ℝ} (h : WOK G) (N : ℕ) :
    WOK (fun x => occupation N (G x)) := by
  induction N with
  | zero =>
    refine wok_of_bound (B := 0) (fun x => ?_) (fun x => ?_)
    · have : occupation 0 (G x) = 0 := by funext y; simp [occupation]
      rw [this]; exact summable_zero
    · simp [occupation, l1norm]
  | succ N ih =>
    have := wok_add ih (wok_iter h N)
    simpa only [L5155.occupation_succ] using this

theorem occupation_wsum {G : State → State → ℝ} (h : WOK G) (N : ℕ) :
    occupation N (wsum G) = wsum (fun x => occupation N (G x)) := by
  induction N with
  | zero => funext y; simp [occupation, wsum]
  | succ N ih =>
    rw [L5155.occupation_succ, ih, iter_wsum h N, wsum_add (wok_occupation h N) (wok_iter h N)]
    simp only [L5155.occupation_succ]

/-! ## The abstract record summation -/

/-- `Φ_0 = κ_0`, `Φ_(t+1) = L Φ_t + κ_(t+1)`. -/
noncomputable def phiSeq (κ : ℕ → State → ℝ) : ℕ → State → ℝ
  | 0 => κ 0
  | t + 1 => pushL (phiSeq κ t) + κ (t + 1)

theorem phiSeq_summable {κ : ℕ → State → ℝ} (hκ : ∀ t, Summable (κ t)) (t : ℕ) :
    Summable (phiSeq κ t) := by
  induction t with
  | zero => exact hκ 0
  | succ t ih => exact (pushL_summable ih).1.add (hκ (t + 1))

theorem l1norm_sum_le {κ : ℕ → State → ℝ} (hκ : ∀ t, Summable (κ t)) (M : ℕ) :
    Summable (∑ s ∈ Finset.range M, κ s) ∧
      l1norm (∑ s ∈ Finset.range M, κ s) ≤ ∑ s ∈ Finset.range M, l1norm (κ s) := by
  induction M with
  | zero => simp [l1norm]; exact summable_zero
  | succ M ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    exact ⟨ih.1.add (hκ M), (L5155.l1norm_add_le ih.1 (hκ M)).trans (by linarith [ih.2])⟩

theorem phiSeq_l1 {κ : ℕ → State → ℝ} (hκ : ∀ t, Summable (κ t)) (t : ℕ) :
    l1norm (phiSeq κ t) ≤ ∑ s ∈ Finset.range (t + 1), l1norm (κ s) := by
  induction t with
  | zero => simp [phiSeq]
  | succ t ih =>
    have h1 := L5155.l1norm_add_le (pushL_summable (phiSeq_summable hκ t)).1 (hκ (t + 1))
    have h2 := (pushL_summable (phiSeq_summable hκ t)).2
    rw [Finset.sum_range_succ _ (t + 1)]
    show l1norm (pushL (phiSeq κ t) + κ (t + 1)) ≤ _
    linarith

theorem abstract_diff {g : State → ℝ} (hg : Summable g) {F κ : ℕ → State → ℝ}
    (hF : ∀ t, Summable (F t)) (hκ : ∀ t, Summable (κ t))
    (h0 : ∀ y, F 0 y = g y - (κ 0 y - pushL (κ 0) y))
    (hs : ∀ t y, F (t + 1) y = pushL (F t) y - (κ (t + 1) y - pushL (κ (t + 1)) y)) (M : ℕ) :
    ∑ t ∈ Finset.range (M + 1), (pushL^[t] g - F t) =
      ∑ s ∈ Finset.range (M + 1), κ s - pushL (phiSeq κ M) := by
  have hd : ∀ t, pushL^[t] g - F t = phiSeq κ t - pushL (phiSeq κ t) := by
    intro t
    induction t with
    | zero =>
      funext y
      simp only [Function.iterate_zero, id, Pi.sub_apply, phiSeq]
      rw [h0 y]; ring
    | succ t ih =>
      have e1 : pushL (pushL^[t] g - F t) = pushL (phiSeq κ t - pushL (phiSeq κ t)) := by
        rw [ih]
      rw [pushL_sub (iter_summable hg t) (hF t), pushL_sub (phiSeq_summable hκ t)
        (pushL_summable (phiSeq_summable hκ t)).1] at e1
      funext y
      have e2 := congrFun e1 y
      simp only [Pi.sub_apply] at e2
      have e3 : pushL (phiSeq κ (t + 1)) y = pushL (pushL (phiSeq κ t)) y + pushL (κ (t + 1)) y := by
        show pushL (pushL (phiSeq κ t) + κ (t + 1)) y = _
        rw [pushL_add (pushL_summable (phiSeq_summable hκ t)).1 (hκ (t + 1))]; rfl
      have e4 : phiSeq κ (t + 1) y = pushL (phiSeq κ t) y + κ (t + 1) y := rfl
      simp only [Function.iterate_succ_apply', Pi.sub_apply]
      rw [hs t y, e3, e4]
      linarith
  induction M with
  | zero =>
    simp only [zero_add, Finset.range_one, Finset.sum_singleton]
    rw [hd 0]; rfl
  | succ M ih =>
    rw [Finset.sum_range_succ, ih, hd (M + 1), Finset.sum_range_succ _ (M + 1)]
    funext y
    simp only [Pi.add_apply, Pi.sub_apply]
    have e4 : phiSeq κ (M + 1) y = pushL (phiSeq κ M) y + κ (M + 1) y := rfl
    rw [e4]; ring

theorem abstract_bound {g : State → ℝ} (hg : Summable g) {F κ : ℕ → State → ℝ}
    (hF : ∀ t, Summable (F t)) (hκ : ∀ t, Summable (κ t))
    (h0 : ∀ y, F 0 y = g y - (κ 0 y - pushL (κ 0) y))
    (hs : ∀ t y, F (t + 1) y = pushL (F t) y - (κ (t + 1) y - pushL (κ (t + 1)) y)) (N : ℕ) :
    l1norm (occupation N g - ∑ t ∈ Finset.range N, F t) ≤
      2 * ∑ s ∈ Finset.range N, l1norm (κ s) := by
  rcases N with _ | M
  · simp [occupation, l1norm]
  · have hsplit : occupation (M + 1) g - ∑ t ∈ Finset.range (M + 1), F t =
        ∑ t ∈ Finset.range (M + 1), (pushL^[t] g - F t) := by
      simp only [occupation, Finset.sum_sub_distrib]
    rw [hsplit, abstract_diff hg hF hκ h0 hs M]
    have hsum := l1norm_sum_le hκ (M + 1)
    have hphi := (pushL_summable (phiSeq_summable hκ M))
    have h1 := L5150.l1norm_sub_le hsum.1 hphi.1
    have h2 := phiSeq_l1 hκ M
    linarith [hphi.2, hsum.2]

/-! ## Positions and the admitted resets -/

/-- The point mass at a position, zero once the label is killed. -/
noncomputable def posVec : Option State → State → ℝ
  | none => 0
  | some z => L5155.delta z.1

theorem posVec_apply (o : Option State) (y : State) :
    posVec o y = if o = some y then 1 else 0 := by
  cases o with
  | none => simp [posVec]
  | some z =>
    simp only [posVec, L5155.delta, Option.some.injEq]
    by_cases h : y = z
    · subst h; simp
    · have : ¬ y.1 = z.1 := fun h' => h (Subtype.ext h')
      simp [this, Ne.symm h]

theorem posVec_summable (o : Option State) : Summable (posVec o) := by
  cases o with
  | none => exact summable_zero
  | some z => exact L5155.delta_summable z.1

theorem posVec_l1 (o : Option State) : l1norm (posVec o) ≤ 1 := by
  cases o with
  | none => simp [posVec, l1norm]
  | some z => exact L5155.l1norm_delta_le z.1

theorem pushL_zero : pushL (0 : State → ℝ) = 0 := by
  funext y; simp [pushL]

theorem delta_nonstate {q : ℕ × ℕ}
    (h : ¬ (1 ≤ q.1 ∧ 1 ≤ q.2 ∧ Nat.Coprime q.2 6 ∧ q ≠ (1, 1))) :
    L5155.delta q = 0 := by
  funext y
  have : ¬ y.1 = q := fun h' => h (h' ▸ y.2)
  simp [L5155.delta, this]

theorem pushL_posVec (o : Option State) : pushL (posVec o) = posVec (stepPos o) := by
  cases o with
  | none => simpa [posVec, stepPos] using pushL_zero
  | some z =>
    simp only [posVec]
    rw [L5155.pushL_delta (L5155.valid_state z)]
    unfold stepPos
    simp only [Option.bind_some]
    split_ifs with h
    · rfl
    · exact delta_nonstate h

theorem one_le_recordOf (x : State) : 1 ≤ recordOf x := Nat.le_add_left _ _

theorem list_lemma {Rules : Set ResetRule} (hR : ∀ r ∈ Rules, correctionHyp r) :
    ∀ (l : List ResetRule) (c : Cfg), listValid Rules c l → 1 ≤ c.2 →
      ∃ κ : State → ℝ, Summable κ ∧ l1norm κ ≤ 8 * (((l.map ResetRule.charge).sum : ℕ) : ℝ) ∧
        (∀ y, posVec (l.foldl applyRule c).1 y = posVec c.1 y - (κ y - pushL κ y)) ∧
        1 ≤ (l.foldl applyRule c).2 ∧
        (((l.foldl applyRule c).2 : ℕ) : ℝ) ≤ (8 / 9 : ℝ) ^ (l.map ResetRule.charge).sum * c.2 := by
  intro l
  induction l with
  | nil =>
    intro c _ hc
    refine ⟨0, summable_zero, by simp [l1norm], fun y => ?_, hc, by simp⟩
    simp [pushL_zero]
  | cons r rs ih =>
    intro c hv hc
    obtain ⟨⟨hrR, hsrc, hg⟩, hv'⟩ := hv
    obtain ⟨hc1, k, hks, hkid, hkn⟩ := hR r hrR
    obtain ⟨κ', hκs, hκn, hκid, hκ1, hκr⟩ :=
      ih (applyRule c r) hv' (one_le_recordOf r.tgt)
    refine ⟨k + κ', hks.add hκs, ?_, fun y => ?_, hκ1, ?_⟩
    · have := L5155.l1norm_add_le hks hκs
      simp only [List.map_cons, List.sum_cons]
      rw [Nat.cast_add]
      linarith
    · have e1 := hκid y
      have e2 : posVec (applyRule c r).1 y = L5155.delta r.tgt.1 y := rfl
      have e3 : posVec c.1 y = L5155.delta r.src.1 y := by rw [hsrc]; rfl
      have e4 := hkid y
      have e5 : pushL (k + κ') y = pushL k y + pushL κ' y := by
        rw [pushL_add hks hκs]; rfl
      simp only [List.foldl_cons, Pi.add_apply]
      rw [e1, e2, e3, e5]
      linarith
    · simp only [List.foldl_cons, List.map_cons, List.sum_cons, pow_add]
      have h1 : ((recordOf r.tgt : ℕ) : ℝ) ≤ (8 / 9 : ℝ) ^ r.charge * c.2 := hg
      have h2 : (0 : ℝ) ≤ (8 / 9 : ℝ) ^ (rs.map ResetRule.charge).sum := by positivity
      calc (((rs.foldl applyRule (applyRule c r)).2 : ℕ) : ℝ)
          ≤ (8 / 9 : ℝ) ^ (rs.map ResetRule.charge).sum * (applyRule c r).2 := hκr
        _ ≤ (8 / 9 : ℝ) ^ (rs.map ResetRule.charge).sum * ((8 / 9 : ℝ) ^ r.charge * c.2) :=
            mul_le_mul_of_nonneg_left h1 h2
        _ = _ := by ring

/-! ## One label -/

theorem postCfg_eq (P : Plan) (x : State) (t : ℕ) :
    postCfg P x t = (P x t).foldl applyRule (preCfg P x t) := by
  cases t <;> rfl

theorem chargeUpTo_succ (P : Plan) (x : State) (N : ℕ) :
    chargeUpTo P x (N + 1) = chargeUpTo P x N + ((P x N).map ResetRule.charge).sum := by
  simp [chargeUpTo, Finset.sum_range_succ]

theorem preCfg_record_pos {Rules : Set ResetRule} {P : Plan} (x : State)
    (hv : runValid Rules P) (hR : ∀ r ∈ Rules, correctionHyp r) :
    ∀ t, 1 ≤ (postCfg P x t).2 ∧
      (((postCfg P x t).2 : ℕ) : ℝ) ≤ (8 / 9 : ℝ) ^ chargeUpTo P x (t + 1) * recordOf x := by
  intro t
  induction t with
  | zero =>
    obtain ⟨-, -, -, -, h1, h2⟩ := list_lemma hR (P x 0) (preCfg P x 0) (hv x 0)
      (one_le_recordOf x)
    rw [postCfg_eq]
    refine ⟨h1, ?_⟩
    simpa [chargeUpTo, preCfg, initCfg] using h2
  | succ t ih =>
    obtain ⟨-, -, -, -, h1, h2⟩ := list_lemma hR (P x (t + 1)) (preCfg P x (t + 1)) (hv x (t + 1))
      ih.1
    rw [postCfg_eq]
    refine ⟨h1, ?_⟩
    rw [chargeUpTo_succ P x (t + 1), pow_add]
    have h3 : (((preCfg P x (t + 1)).2 : ℕ) : ℝ) ≤ (8 / 9 : ℝ) ^ chargeUpTo P x (t + 1) *
        recordOf x := ih.2
    have h4 : (0 : ℝ) ≤ (8 / 9 : ℝ) ^ ((P x (t + 1)).map ResetRule.charge).sum := by positivity
    calc (((List.foldl applyRule (preCfg P x (t + 1)) (P x (t + 1))).2 : ℕ) : ℝ)
        ≤ (8 / 9 : ℝ) ^ ((P x (t + 1)).map ResetRule.charge).sum *
          ((preCfg P x (t + 1)).2 : ℕ) := h2
      _ ≤ (8 / 9 : ℝ) ^ ((P x (t + 1)).map ResetRule.charge).sum *
          ((8 / 9 : ℝ) ^ chargeUpTo P x (t + 1) * recordOf x) :=
          mul_le_mul_of_nonneg_left h3 h4
      _ = _ := by ring

theorem charge_budget {Rules : Set ResetRule} {P : Plan} (x : State)
    (hv : runValid Rules P) (hR : ∀ r ∈ Rules, correctionHyp r) (N : ℕ) :
    (chargeUpTo P x N : ℝ) ≤ Real.log (recordOf x) / Real.log (9 / 8) := by
  have hlog := log_nine_eighths_pos
  have hrec : (0 : ℝ) < recordOf x := by exact_mod_cast one_le_recordOf x
  rcases N with _ | t
  · simp only [chargeUpTo, Finset.range_zero, Finset.sum_empty, Nat.cast_zero]
    exact div_nonneg (Real.log_nonneg (by exact_mod_cast one_le_recordOf x)) hlog.le
  · obtain ⟨h1, h2⟩ := preCfg_record_pos x hv hR t
    have h1' : (1 : ℝ) ≤ (8 / 9 : ℝ) ^ chargeUpTo P x (t + 1) * recordOf x := by
      have : (1 : ℝ) ≤ (((postCfg P x t).2 : ℕ) : ℝ) := by exact_mod_cast h1
      linarith
    have h3 : (9 / 8 : ℝ) ^ chargeUpTo P x (t + 1) ≤ recordOf x := by
      have hp : (0 : ℝ) < (9 / 8 : ℝ) ^ chargeUpTo P x (t + 1) := by positivity
      have e : (9 / 8 : ℝ) ^ chargeUpTo P x (t + 1) * (8 / 9 : ℝ) ^ chargeUpTo P x (t + 1) = 1 := by
        rw [← mul_pow]; norm_num
      calc (9 / 8 : ℝ) ^ chargeUpTo P x (t + 1)
          = (9 / 8 : ℝ) ^ chargeUpTo P x (t + 1) * 1 := (mul_one _).symm
        _ ≤ (9 / 8 : ℝ) ^ chargeUpTo P x (t + 1) *
            ((8 / 9 : ℝ) ^ chargeUpTo P x (t + 1) * recordOf x) :=
            mul_le_mul_of_nonneg_left h1' hp.le
        _ = recordOf x := by rw [← mul_assoc, e, one_mul]
    have h4 := Real.log_le_log (by positivity) h3
    rw [Real.log_pow] at h4
    rw [le_div_iff₀ hlog]
    exact h4

theorem label_bound {Rules : Set ResetRule} {P : Plan} (x : State)
    (hv : runValid Rules P) (hR : ∀ r ∈ Rules, correctionHyp r) (N : ℕ) :
    l1norm (occupation N (L5155.delta x.1) - ∑ t ∈ Finset.range N, posVec (postCfg P x t).1) ≤
      16 * (chargeUpTo P x N : ℝ) := by
  have hrec : ∀ t, 1 ≤ (preCfg P x t).2 := by
    intro t
    cases t with
    | zero => exact one_le_recordOf x
    | succ t => exact (preCfg_record_pos x hv hR t).1
  have key : ∀ t, ∃ κ : State → ℝ, Summable κ ∧
      l1norm κ ≤ 8 * (((P x t).map ResetRule.charge).sum : ℝ) ∧
      ∀ y, posVec (postCfg P x t).1 y = posVec (preCfg P x t).1 y - (κ y - pushL κ y) := by
    intro t
    obtain ⟨κ, h1, h2, h3, -, -⟩ := list_lemma hR (P x t) (preCfg P x t) (hv x t) (hrec t)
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
  have : ∑ s ∈ Finset.range N, l1norm (κ s) ≤
      ∑ s ∈ Finset.range N, 8 * (((P x s).map ResetRule.charge).sum : ℝ) :=
    Finset.sum_le_sum (fun s _ => hκn s)
  rw [← Finset.mul_sum] at this
  have e : (chargeUpTo P x N : ℝ) = ∑ s ∈ Finset.range N, (((P x s).map ResetRule.charge).sum : ℝ) := by
    simp [chargeUpTo]
  rw [e]
  linarith

/-! ## Assembly of the transport bound -/

theorem wok_finsum {G : ℕ → State → State → ℝ} (h : ∀ t, WOK (G t)) (N : ℕ) :
    WOK (fun x => ∑ t ∈ Finset.range N, G t x) := by
  induction N with
  | zero =>
    refine wok_of_bound (B := 0) (fun x => ?_) (fun x => ?_)
    · simp only [Finset.range_zero, Finset.sum_empty]
      exact summable_zero
    · simp [l1norm]
  | succ N ih =>
    have := wok_add ih (h N)
    simpa only [Finset.sum_range_succ] using this

theorem wsum_finsum {G : ℕ → State → State → ℝ} (h : ∀ t, WOK (G t)) (N : ℕ) :
    ∑ t ∈ Finset.range N, wsum (G t) = wsum (fun x => ∑ t ∈ Finset.range N, G t x) := by
  induction N with
  | zero => funext y; simp [wsum]
  | succ N ih =>
    rw [Finset.sum_range_succ, ih, wsum_add (wok_finsum h N) (h N)]
    simp only [Finset.sum_range_succ]

theorem posVec_wok (G : State → Option State) : WOK (fun x => posVec (G x)) :=
  wok_of_bound (B := 1) (fun _ => posVec_summable _) (fun _ => posVec_l1 _)

theorem source_eq_wsum : source = wsum (fun x => L5155.delta x.1) := by
  funext y
  unfold wsum
  rw [tsum_eq_single y]
  · simp [L5155.delta]
  · intro b hb
    have : ¬ y.1 = b.1 := fun h => hb (Subtype.ext h.symm)
    simp [L5155.delta, this]

theorem delta_wok : WOK (fun x : State => L5155.delta x.1) :=
  wok_of_bound (B := 1) (fun x => L5155.delta_summable x.1) (fun x => L5155.l1norm_delta_le x.1)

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

theorem recordTransport_holds : recordTransport := by
  intro Rules P hR hv
  refine ⟨fun x N => charge_budget x hv hR N, fun t => ?_, fun N => ?_⟩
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
    have hEb : ∀ x, l1norm (labelErr P N x) ≤ 16 / Real.log (9 / 8) * Real.log (recordOf x) := by
      intro x
      refine (label_bound x hv hR N).trans ?_
      have := charge_budget x hv hR N
      calc 16 * (chargeUpTo P x N : ℝ) ≤ 16 * (Real.log (recordOf x) / Real.log (9 / 8)) := by
            linarith
        _ = _ := by ring
    have hc : 0 ≤ 16 / Real.log (9 / 8) := div_nonneg (by norm_num) log_nine_eighths_pos.le
    have hEw : WOK (labelErr P N) := by
      refine ⟨hEs, Summable.of_nonneg_of_le
        (fun x => mul_nonneg (source_pos x).le (L5155.l1norm_nonneg _)) (fun x => ?_)
        (jTerm_summable.mul_left (16 / Real.log (9 / 8)))⟩
      calc source x * l1norm (labelErr P N x) ≤ source x * (16 / Real.log (9 / 8) * Real.log (recordOf x)) :=
            mul_le_mul_of_nonneg_left (hEb x) (source_pos x).le
        _ = 16 / Real.log (9 / 8) * (source x * Real.log (recordOf x)) := by ring
    rw [hdiff]
    refine (L5150.sq_summable (wsum_summable hEw)).2.trans ?_
    refine (wsum_l1 hEw).trans ?_
    calc ∑' x, source x * l1norm (labelErr P N x)
        ≤ ∑' x, 16 / Real.log (9 / 8) * (source x * Real.log (recordOf x)) := by
          refine Summable.tsum_le_tsum (fun x => ?_) hEw.wnorm
            (jTerm_summable.mul_left (16 / Real.log (9 / 8)))
          calc source x * l1norm (labelErr P N x)
              ≤ source x * (16 / Real.log (9 / 8) * Real.log (recordOf x)) :=
                mul_le_mul_of_nonneg_left (hEb x) (source_pos x).le
            _ = _ := by ring
      _ = 16 * jMoment / Real.log (9 / 8) := by
          rw [tsum_mul_left]
          unfold jMoment
          ring

/-! ## The three rule families -/

theorem ruleHyps_of {r : ResetRule} (hc : correctionHyp r) (hlt : heightContraction r) :
    ruleHyps r := by
  refine ⟨hc, hlt, fun R hR => ?_⟩
  have h1 : ((recordOf r.src : ℕ) : ℝ) ≤ (R : ℝ) := by exact_mod_cast hR
  have h2 : (0 : ℝ) ≤ (8 / 9 : ℝ) ^ r.charge := by positivity
  exact hlt.le.trans (mul_le_mul_of_nonneg_left h1 h2)

theorem recordOf_eq (x : State) : (recordOf x : ℝ) = 2 ^ x.1.1 * (x.1.2 : ℝ) := by
  have hpos : 1 ≤ 2 ^ x.1.1 * x.1.2 :=
    Nat.one_le_iff_ne_zero.mpr (by have := x.2.2.1; positivity)
  simp only [recordOf, L5155.shiftH]
  rw [Nat.sub_add_cancel hpos]
  push_cast; ring

theorem wFamily_holds : wFamily := by
  intro x hx
  obtain ⟨y, hyD, hy⟩ := L5155.headP_mem hx
  refine ⟨y, hyD, hy, ruleHyps_of ?_ ?_⟩
  · obtain ⟨k, hfin, hid, hn⟩ := L5155.correction_vector hx
    refine ⟨le_rfl, k, summable_of_hasFiniteSupport hfin, fun z => ?_, ?_⟩
    · show L5155.delta x.1 z - L5155.delta y.1 z = _
      rw [hy]; exact hid z
    · simpa using hn
  · have h1 := L5155.head_lt hx
    have h2 : (recordOf y : ℝ) < ((L5155.constA : ℝ) / L5155.constM) * (recordOf x : ℝ) := by
      have : y.1 = L5155.headP x := hy
      simp only [recordOf, this]
      exact h1
    have h3 : ((L5155.constA : ℝ) / L5155.constM) ≤ 8 / 9 := by
      norm_num [L5155.constA, L5155.constM]
    have h4 : (0 : ℝ) < (recordOf x : ℝ) := by exact_mod_cast one_le_recordOf x
    show (recordOf y : ℝ) < (8 / 9 : ℝ) ^ 1 * (recordOf x : ℝ)
    rw [pow_one]
    exact h2.trans_le (mul_le_mul_of_nonneg_right h3 h4.le)

theorem excursionFamily_holds : excursionFamily := by
  intro x hx
  obtain ⟨⟨y, hy, hyD⟩, -, -, hlt, hid, hn⟩ := L5156.headFamily_holds x hx
  refine ⟨y, hyD, hy, ruleHyps_of ⟨hx.2.1, L5156.kVec x.1, ?_, fun z => ?_, ?_⟩ ?_⟩
  · by_contra hns
    have : L5150.l1norm (L5156.kVec x.1) = 0 := by
      unfold L5150.l1norm
      exact tsum_eq_zero_of_not_summable (fun h => hns h.of_abs)
    have h1 : (1 : ℝ) ≤ (L5156.depth x.1 : ℝ) := by exact_mod_cast hx.2.1
    linarith
  · have := hid z
    show L5155.delta x.1 z - L5155.delta y.1 z = _
    rw [hy]
    exact this
  · rw [hn]
    have h1 : (1 : ℝ) ≤ (L5156.depth x.1 : ℝ) := by exact_mod_cast hx.2.1
    linarith
  · show (recordOf y : ℝ) < (8 / 9 : ℝ) ^ L5156.depth x.1 * (recordOf x : ℝ)
    have e1 : (recordOf y : ℝ) = (L5156.headVal y.1 : ℝ) + 1 := by
      rw [recordOf, Nat.cast_add, Nat.cast_one]; rfl
    have e2 : (recordOf x : ℝ) = (L5156.tVal x.1 : ℝ) := by
      rw [recordOf_eq]; simp [L5156.tVal]
    rw [e1, e2, hy]
    exact hlt

theorem corr_of_iter {x p : State} {k : ℕ} (hk : 1 ≤ k) (hit : burstSucc^[k] p.1 = x.1) :
    correctionHyp ⟨x, p, k⟩ := by
  have hg := L5155.delta_summable p.1
  refine ⟨hk, -(occupation k (L5155.delta p.1)), (occupation_summable hg k).neg, fun z => ?_, ?_⟩
  · have h1 := congrFun (L5155.occupation_sub_push hg k) z
    have h2 := congrFun (L5155.iter_delta (L5155.valid_state p) k) z
    rw [hit] at h2
    simp only [Pi.sub_apply] at h1
    have h3 : pushL (-occupation k (L5155.delta p.1)) z =
        -pushL (occupation k (L5155.delta p.1)) z := by
      rw [L5155.pushL_neg]; rfl
    simp only [Pi.neg_apply]
    rw [h3]
    show L5155.delta x.1 z - L5155.delta p.1 z = _
    linarith
  · rw [L5155.l1norm_neg]
    have h1 := L5155.l1norm_occupation_le hg k
    have h2 := L5155.l1norm_delta_le p.1
    have h3 : (0 : ℝ) ≤ (k : ℝ) := Nat.cast_nonneg k
    show _ ≤ 8 * (k : ℝ)
    nlinarith

theorem ooe_step {u : ℕ} (hu : 1 ≤ u) : ooeLiteral (8 * u - 5) (9 * u - 5) := by
  unfold ooeLiteral oStep eStep
  omega

theorem ooe_pow (n : ℕ) : ∀ q : ℕ, 0 < q → ooeLiteralPow n (8 ^ n * q - 5) (9 ^ n * q - 5) := by
  induction n with
  | zero => intro q _; simp [ooeLiteralPow]
  | succ n ih =>
    intro q hq
    refine ⟨8 ^ n * (9 * q) - 5, ?_, ?_⟩
    · have hu : 1 ≤ 8 ^ n * q := Nat.one_le_iff_ne_zero.mpr (by positivity)
      have := ooe_step hu
      rw [show 8 ^ (n + 1) * q = 8 * (8 ^ n * q) by ring,
        show 8 ^ n * (9 * q) = 9 * (8 ^ n * q) by ring]
      exact this
    · have := ih (9 * q) (by omega)
      rw [show 9 ^ (n + 1) * q = 9 ^ n * (9 * q) by ring]
      exact this

theorem burst_step {u : ℕ} (hu : 2 ≤ u) (he : u % 2 = 0) :
    burstSucc (burstAddr (8 * u - 5)) = burstAddr (9 * u - 5) := by
  refine L5155.burstSucc_burstAddr (k := 2) (m := 2 * u - 1) (e := 1) (by omega)
    (by rw [show (2 : ℕ) ^ 2 = 4 by norm_num]; omega) (by omega)
    (by rw [show (3 : ℕ) ^ 2 = 9 by norm_num, pow_one]; omega)

theorem burst_chain (n : ℕ) : ∀ q : ℕ, 0 < q → q % 2 = 0 →
    burstSucc^[n] (burstAddr (8 ^ n * q - 5)) = burstAddr (9 ^ n * q - 5) := by
  induction n with
  | zero => intro q _ _; simp
  | succ n ih =>
    intro q hq he
    have hu : 1 ≤ 8 ^ n * q := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have hue : 8 ^ n * q % 2 = 0 := by
      have : 2 ∣ 8 ^ n * q := Dvd.dvd.mul_left (by omega) _
      omega
    have hu2 : 2 ≤ 8 ^ n * q := by omega
    rw [Function.iterate_succ_apply, show 8 ^ (n + 1) * q = 8 * (8 ^ n * q) by ring,
      burst_step hu2 hue, show 9 * (8 ^ n * q) = 8 ^ n * (9 * q) by ring,
      ih (9 * q) (by omega) (by omega)]
    rw [show 9 ^ (n + 1) * q = 9 ^ n * (9 * q) by ring]

theorem burstAddr_shiftH (x : State) : burstAddr (L5155.shiftH x.1.1 x.1.2) = x.1 := by
  have hpos : 1 ≤ 2 ^ x.1.1 * x.1.2 :=
    Nat.one_le_iff_ne_zero.mpr (by have := x.2.2.1; positivity)
  rw [burstAddr_eq, L5155.shiftH, Nat.sub_add_cancel hpos,
    show 2 ^ x.1.1 * x.1.2 = 2 ^ x.1.1 * 3 ^ 0 * x.1.2 by ring, addr_eq _ _ _ x.2.2.2.1]
  simp

theorem recordOf_nat (x : State) : recordOf x = 2 ^ x.1.1 * x.1.2 := by
  have hpos : 1 ≤ 2 ^ x.1.1 * x.1.2 :=
    Nat.one_le_iff_ne_zero.mpr (by have := x.2.2.1; positivity)
  simp only [recordOf, L5155.shiftH]
  omega

theorem ooeFamily_holds : ooeFamily := by
  intro x hxD k hk hdvd
  obtain ⟨q, hq⟩ := hdvd
  have hq' : (recordOf x + 4) / 9 ^ k = q := by
    rw [hq]; exact Nat.mul_div_cancel_left _ (by positivity)
  have hseed : ooeSeed x k = 8 ^ k * q - 5 := by unfold ooeSeed; rw [hq']
  -- `4 ∣ q`
  have hj : 2 ≤ x.1.1 := hxD.1
  have h4t : 4 ∣ recordOf x := by
    rw [recordOf_nat]
    exact Dvd.dvd.mul_right (by
      have := pow_dvd_pow 2 hj
      simpa using this) _
  have h4q : 4 ∣ q := by
    have h1 : 4 ∣ 9 ^ k * q := by rw [← hq]; exact dvd_add h4t (dvd_refl 4)
    exact (Nat.Coprime.pow_right k (by norm_num : Nat.Coprime 4 9)).dvd_of_dvd_mul_left h1
  obtain ⟨q', rfl⟩ := h4q
  have hrec1 := one_le_recordOf x
  have hq0 : 0 < 4 * q' := by
    rcases Nat.eq_zero_or_pos q' with h | h
    · subst h; simp at hq
    · omega
  have hq'0 : 0 < q' := by omega
  -- the number `u0 = 8^k q'`
  have h8 : 8 ∣ 8 ^ k := dvd_pow_self 8 (by omega)
  have hu0m : 8 ^ k * q' % 8 = 0 := Nat.mod_eq_zero_of_dvd (Dvd.dvd.mul_right h8 _)
  have hu0ge : 8 ≤ 8 ^ k * q' := by
    have h1 : 8 ^ 1 ≤ 8 ^ k := Nat.pow_le_pow_right (by norm_num) hk
    calc 8 = 8 ^ 1 * 1 := by norm_num
      _ ≤ 8 ^ k * q' := Nat.mul_le_mul h1 hq'0
  have hy : 8 ^ k * (4 * q') = 4 * (8 ^ k * q') := by ring
  -- `y + 1 = 4 w`, `w = u0 - 1`
  obtain ⟨s, c, hc3, hw⟩ := L5155.v3_decomp (Y := 8 ^ k * q' - 1) (by omega)
  have hwodd : (8 ^ k * q' - 1) % 2 = 1 := by omega
  have hcodd : c % 2 = 1 := by
    have : Odd (3 ^ s * c) := by rw [← hw]; exact Nat.odd_iff.mpr hwodd
    exact Nat.odd_iff.mp (Nat.odd_mul.mp this).2
  have hcop : Nat.Coprime c 6 := coprime_six_iff.mpr ⟨by omega, hc3⟩
  have hc1 : 1 ≤ c := by
    rcases Nat.eq_zero_or_pos c with h | h
    · subst h; simp at hw; omega
    · exact h
  have hyc : 8 ^ k * (4 * q') - 5 + 1 = 2 ^ 2 * 3 ^ s * c := by
    have : 2 ^ 2 * 3 ^ s * c = 4 * (3 ^ s * c) := by ring
    rw [this, ← hw, hy]; omega
  have haddr : burstAddr (8 ^ k * (4 * q') - 5) = (2 + s, c) := by
    rw [burstAddr_eq, hyc, addr_eq _ _ _ hcop]
  have hw4 : 3 ^ (2 + s) * c % 4 = 3 := by
    rw [show 3 ^ (2 + s) * c = 9 * (3 ^ s * c) by ring, ← hw]
    omega
  let p : State := ⟨(2 + s, c), by show 1 ≤ 2 + s; omega, hc1, hcop, fun h => by
    have := congrArg Prod.fst h; simp at this; omega⟩
  have hpD : p ∈ setD := ⟨by show 2 ≤ 2 + s; omega, hw4⟩
  have hp1 : p.1 = burstAddr (ooeSeed x k) := by rw [hseed, haddr]
  have hshift : 9 ^ k * (4 * q') - 5 = L5155.shiftH x.1.1 x.1.2 := by
    simp only [recordOf] at hq
    omega
  have hit : burstSucc^[k] p.1 = x.1 := by
    rw [hp1, hseed, burst_chain k (4 * q') hq0 (by omega), hshift, burstAddr_shiftH]
  refine ⟨p, hpD, hp1, ?_, hit, ruleHyps_of (corr_of_iter hk hit) ?_⟩
  · rw [hseed, ← hshift]; exact ooe_pow k (4 * q') hq0
  · show (recordOf p : ℝ) < (8 / 9 : ℝ) ^ k * (recordOf x : ℝ)
    have hrp : recordOf p ≤ 8 ^ k * (4 * q') - 5 + 1 := by
      rw [recordOf_nat, hyc]
      show 2 ^ (2 + s) * c ≤ _
      rw [show 2 ^ (2 + s) * c = 2 ^ 2 * 2 ^ s * c by ring]
      exact Nat.mul_le_mul_right c (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by norm_num) s))
    have hrp' : (recordOf p : ℝ) ≤ ((8 ^ k * (4 * q') - 5 + 1 : ℕ) : ℝ) := by exact_mod_cast hrp
    have hge : 4 ≤ 8 ^ k * (4 * q') := by nlinarith
    have e1 : ((8 ^ k * (4 * q') - 5 + 1 : ℕ) : ℝ) = 8 ^ k * (4 * (q' : ℝ)) - 4 := by
      rw [show 8 ^ k * (4 * q') - 5 + 1 = 8 ^ k * (4 * q') - 4 by omega,
        Nat.cast_sub (by omega)]
      push_cast; ring
    have e2 : (recordOf x : ℝ) = 9 ^ k * (4 * (q' : ℝ)) - 4 := by
      have : (recordOf x : ℝ) + 4 = 9 ^ k * (4 * (q' : ℝ)) := by exact_mod_cast hq
      linarith
    have e3 : (8 / 9 : ℝ) ^ k * 9 ^ k = 8 ^ k := by rw [← mul_pow]; norm_num
    have e4 : (8 / 9 : ℝ) ^ k < 1 := pow_lt_one₀ (by norm_num) (by norm_num) (by omega)
    rw [e2]
    calc (recordOf p : ℝ) ≤ 8 ^ k * (4 * (q' : ℝ)) - 4 := e1 ▸ hrp'
      _ < 8 ^ k * (4 * (q' : ℝ)) - 4 * (8 / 9 : ℝ) ^ k := by linarith
      _ = (8 / 9 : ℝ) ^ k * (9 ^ k * (4 * (q' : ℝ)) - 4) := by
          have e5 : (8 / 9 : ℝ) ^ k * (9 ^ k * (4 * (q' : ℝ))) = 8 ^ k * (4 * (q' : ℝ)) := by
            rw [← mul_assoc, e3]
          rw [mul_sub, e5]; ring

/-! ## The claim -/

theorem claim : statement :=
  ⟨recordTransport_holds, momentBound_holds, wFamily_holds, excursionFamily_holds,
    ooeFamily_holds⟩

end Collatz.L5157
