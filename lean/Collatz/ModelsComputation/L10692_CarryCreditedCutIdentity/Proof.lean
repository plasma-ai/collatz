/-
Collatz/ModelsComputation/L10692_CarryCreditedCutIdentity/Proof.lean -- proof of
claim L10692.

Wiki claim: wiki/theory/models_computation/pair_trace/L10692_carry_credited_cut_identity
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Ideal split as step functions: `idealSplit` of an atomic measure is the atomic
  measure at the points `(a + j)/4` with weights `c/4` (`idealSplit_atoms`), so its
  cumulative function is the step function `idF` (`cdf_ideal_cut`,
  `cdf_ideal_full`), which equals `F(4t)/4` below `1/4` (`idF_small`).
* Carry credit: the four grandchildren of a state dominate the ideal phases
  `(t + j)/4` one level at a time (`level_ideal`, `grand_ideal`), so the actual fair
  cumulative functions lie below the ideal ones (`idF_dom`) and `C_n >= 0`
  (`Ccred_nonneg`).
* Strip identity: the substitution `v = 4t` on `(0, 1/4)` (`split_ideal`) gives
  `I_n = kappa^(2n+4) integral_{1/4}^1` of the ideal product, in `[0, u_n]` since the
  cumulative functions lie in `[0, 1]` (`Icred_eq`, `Icred_nonneg`, `Icred_le`).
  `g_n = I_n - C_n` is a rearrangement and L10432's recurrence gives the corrected
  recurrence (`gCut_eq`, `recurrence_hat`).
* Parity sums: iterating the recurrence along `r + 2j` bounds
  `E_(r+2K) - E_r - Bhat_(r,K)` by the geometric sum of `u` (`E_expand`,
  `sum_d_abs`), which gives the boundedness equivalence (`bounded_iff`); summing once
  more, `Ssum` and the positive part of `What` differ by at most `K` times a constant
  (`row_expand`, `Ssum_expand`, `Ssum_le`, `What_le`), which transfers the zero lower
  limit (`freq_transfer`, `lim_iff`).
* Summable debt: `(R_n)_+ <= E_(n+2) + u_n` (`Rpos_gen`); the envelope of L10435
  holds for every cut (`ECut_le_gen`), and a source that reaches 1 contracts the
  envelope by `243/256` every two steps (`lam_tail`, `summable_src`), so `E_n` is
  summable (`summable_ECut`, `summable_Rpos`). Since `C_n >= 0`, L10435's bound
  transfers to `Rhat` (`Rhat47`).
* Consumers: the zero lower limit for every cut contradicts the occupation bound of
  L10427 for any unbounded orbit through a source `y = 2 mod 3`, because
  `E_n^[y] >= (9/2) h_n(y)^2 - kappa^(2n)/2` (L10432) and the finitely many earlier
  terms and the geometric tail are bounded (`Ssum_lower`, `bounded_of_cond`); every
  positive integer reaches such a source, so no orbit diverges, and L6001's bridge
  gives finite coefficient stopping (`claim`).
-/
import Collatz.ModelsComputation.L10692_CarryCreditedCutIdentity.Statement
import Collatz.ModelsComputation.L10435_FixedCutCompleteCompanionBound.Proof
import Collatz.ModelsComputation.L6001_CoefficientStoppingDivergenceBridge.Proof

namespace Collatz.L10692

open Filter Topology MeasureTheory Collatz.L10427 Collatz.L10429 Collatz.L10430 Collatz.L10432

theorem map_atomsR {ι : Type} (s : Finset ι) (c a : ι → ℝ) (f : ℝ → ℝ) (hf : Measurable f) :
    (∑ i ∈ s, ENNReal.ofReal (c i) • Measure.dirac (a i)).map f =
      ∑ i ∈ s, ENNReal.ofReal (c i) • Measure.dirac (f (a i)) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert i s hi ih =>
    rw [Finset.sum_insert hi, Finset.sum_insert hi, Measure.map_add _ _ hf, ih,
      Measure.map_smul, Measure.map_dirac' hf]
    exact hf.aemeasurable

theorem idealSplit_atoms {ι : Type} (s : Finset ι) (c a : ι → ℝ) :
    idealSplit (∑ i ∈ s, ENNReal.ofReal (c i) • Measure.dirac (a i)) =
      ∑ p ∈ s ×ˢ Finset.range 4,
        ENNReal.ofReal (c p.1 / 4) • Measure.dirac ((a p.1 + (p.2 : ℝ)) / 4) := by
  unfold idealSplit
  have hm : ∀ j : ℕ, Measurable (fun t : ℝ => (t + (j : ℝ)) / 4) := fun j => by fun_prop
  simp_rw [fun j : ℕ => map_atomsR s c a _ (hm j)]
  rw [Finset.sum_product, Finset.sum_comm, Finset.smul_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [Finset.smul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [smul_smul]
  congr 1
  rw [ENNReal.ofReal_div_of_pos (by norm_num)]
  simp [div_eq_mul_inv, mul_comm]

theorem ind_mono {a b t : ℝ} (h : a ≤ b) :
    (if b ≤ t then (1 : ℝ) else 0) ≤ if a ≤ t then 1 else 0 := by
  by_cases hb : b ≤ t
  · have : a ≤ t := le_trans h hb
    simp [hb, this]
  · simp only [hb, ite_false]
    split_ifs <;> norm_num

theorem level_ideal {z : ℕ × ℕ} (hq : z.2 % 2 = 1) (s : ℝ) :
    (if phase (Ev z) ≤ s then (1 : ℝ) else 0) + (if phase (Od z) ≤ s then 1 else 0) ≤
      (if phase z / 2 ≤ s then 1 else 0) + (if (phase z + 1) / 2 ≤ s then 1 else 0) := by
  rcases phase_cases hq with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · have := ind_mono (t := s) h1
    have := ind_mono (t := s) h2
    linarith
  · have := ind_mono (t := s) h1
    have := ind_mono (t := s) h2
    linarith

theorem grand_ideal {z : ℕ × ℕ} (hq : z.2 % 2 = 1) (t : ℝ) :
    ∑ b1 : Bool, ∑ b2 : Bool, (if phase (ch b2 (ch b1 z)) ≤ t then (1 : ℝ) else 0) ≤
      ∑ j ∈ Finset.range 4, if (phase z + (j : ℝ)) / 4 ≤ t then (1 : ℝ) else 0 := by
  have hE := level_ideal (Ev_snd_odd hq) t
  have hO := level_ideal (Od_snd_odd hq) t
  rw [Fintype.sum_bool, Fintype.sum_bool, Fintype.sum_bool]
  simp only [ch_true, ch_false]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.cast_zero, Nat.cast_one,
    Nat.cast_ofNat, zero_add, add_zero]
  rcases phase_cases hq with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · have a1 := ind_mono (t := t) (a := phase z / 4) (b := phase (Ev z) / 2) (by linarith)
    have a2 := ind_mono (t := t) (a := (phase z + 2) / 4) (b := (phase (Ev z) + 1) / 2)
      (by linarith)
    have a3 := ind_mono (t := t) (a := (phase z + 1) / 4) (b := phase (Od z) / 2) (by linarith)
    have a4 := ind_mono (t := t) (a := (phase z + 3) / 4) (b := (phase (Od z) + 1) / 2)
      (by linarith)
    linarith
  · have a1 := ind_mono (t := t) (a := (phase z + 1) / 4) (b := phase (Ev z) / 2) (by linarith)
    have a2 := ind_mono (t := t) (a := (phase z + 3) / 4) (b := (phase (Ev z) + 1) / 2)
      (by linarith)
    have a3 := ind_mono (t := t) (a := phase z / 4) (b := phase (Od z) / 2) (by linarith)
    have a4 := ind_mono (t := t) (a := (phase z + 2) / 4) (b := (phase (Od z) + 1) / 2)
      (by linarith)
    linarith

/-- The ideal cumulative function of a source weight `c`. -/
noncomputable def idF (n : ℕ) (c : ℕ → ℝ) (t : ℝ) : ℝ :=
  stepFn (M n ×ˢ Finset.range 4) (fun p => (tn n p.1 + (p.2 : ℝ)) / 4) (fun p => c p.1 / 4) t

theorem idF_range (n : ℕ) : ∀ p ∈ M n ×ˢ Finset.range 4,
    0 < (tn n p.1 + (p.2 : ℝ)) / 4 ∧ (tn n p.1 + (p.2 : ℝ)) / 4 ≤ 1 := by
  intro p hp
  rw [Finset.mem_product, Finset.mem_range] at hp
  have h := tn_mem hp.1
  have h2 : (p.2 : ℝ) ≤ 3 := by exact_mod_cast Nat.lt_succ_iff.mp hp.2
  have h3 : (0 : ℝ) ≤ p.2 := Nat.cast_nonneg _
  constructor <;> linarith [h.1, h.2]

theorem map_phase_cut (n B : ℕ) :
    Measure.map phase (muCut n B) =
      ∑ m ∈ M n, ENNReal.ofReal (cutW n B m) • Measure.dirac (tn n m) := by
  rw [muCut_eq, map_atoms_gen]
  simp_rw [phase_stateOf]

theorem cdf_ideal_cut (n B : ℕ) (t : ℝ) :
    cdf (idealSplit (Measure.map phase (muCut n B))) t = idF n (cutW n B) t := by
  rw [map_phase_cut, idealSplit_atoms]
  exact cdf_atoms _ _ _ (fun p hp => (idF_range n p hp).1)
    (fun p _ => by have := cutW_nonneg n B p.1; positivity) t

theorem cdf_ideal_full (n : ℕ) (t : ℝ) :
    cdf (idealSplit (muMeasure n)) t = idF n (muWt n) t := by
  unfold muMeasure
  rw [idealSplit_atoms]
  exact cdf_atoms _ _ _ (fun p hp => (idF_range n p hp).1)
    (fun p _ => by have := muWt_nonneg n p.1; positivity) t

theorem idF_nonneg (n : ℕ) {c : ℕ → ℝ} (hc : ∀ m, 0 ≤ c m) (t : ℝ) : 0 ≤ idF n c t := by
  unfold idF stepFn
  refine Finset.sum_nonneg fun p _ => ?_
  split_ifs
  · have := hc p.1; positivity
  · exact le_refl _

theorem idF_le_one (n : ℕ) {c : ℕ → ℝ} (hc : ∀ m, 0 ≤ c m) (hs : ∑ m ∈ M n, c m ≤ 1) (t : ℝ) :
    idF n c t ≤ 1 := by
  unfold idF stepFn
  calc ∑ p ∈ M n ×ˢ Finset.range 4, (if (tn n p.1 + (p.2 : ℝ)) / 4 ≤ t then c p.1 / 4 else 0)
      ≤ ∑ p ∈ M n ×ˢ Finset.range 4, c p.1 / 4 := by
        refine Finset.sum_le_sum fun p _ => ?_
        split_ifs
        · exact le_refl _
        · have := hc p.1; positivity
    _ = ∑ m ∈ M n, c m := by
        rw [Finset.sum_product]
        refine Finset.sum_congr rfl fun m _ => ?_
        simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
        push_cast
        ring
    _ ≤ 1 := hs

theorem idF_small (n : ℕ) (c : ℕ → ℝ) {t : ℝ} (ht : t ≤ 1 / 4) :
    idF n c t = 1 / 4 * stepFn (M n) (tn n) c (4 * t) := by
  unfold idF stepFn
  rw [Finset.sum_product, Finset.mul_sum]
  refine Finset.sum_congr rfl fun m hm => ?_
  have h := tn_mem hm
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.cast_zero, Nat.cast_one,
    Nat.cast_ofNat, zero_add, add_zero]
  have n1 : ¬ (tn n m + 1) / 4 ≤ t := by intro h'; linarith [h.1]
  have n2 : ¬ (tn n m + 2) / 4 ≤ t := by intro h'; linarith [h.1]
  have n3 : ¬ (tn n m + 3) / 4 ≤ t := by intro h'; linarith [h.1]
  have e0 : (tn n m) / 4 ≤ t ↔ tn n m ≤ 4 * t := by constructor <;> intro h' <;> linarith
  simp only [n1, n2, n3, ite_false, add_zero]
  by_cases h0 : tn n m ≤ 4 * t
  · simp [h0, e0.mpr h0]; ring
  · simp [h0, mt e0.mp h0]

theorem idF_dom (n : ℕ) {c : ℕ → ℝ} (hc : ∀ m, 0 ≤ c m) (t : ℝ) :
    stepFn (Tset n) (fun q => phase (gz n q)) (cwc (fun _ => 1 / 2) c) t ≤ idF n c t := by
  unfold stepFn Tset idF stepFn
  rw [Finset.sum_product, Finset.sum_product, Finset.sum_product]
  refine Finset.sum_le_sum fun m hm => ?_
  have hz := grand_ideal (stateOf_snd_odd n m) t
  rw [phase_stateOf] at hz
  have e1 : ∀ b1 b2 : Bool,
      (if phase (gz n ((m, b1), b2)) ≤ t then cwc (fun _ => 1 / 2) c ((m, b1), b2) else 0) =
        c m / 4 * (if phase (ch b2 (ch b1 (stateOf n m))) ≤ t then (1 : ℝ) else 0) := by
    intro b1 b2
    unfold cwc gz
    dsimp only
    split_ifs <;> ring
  have e2 : ∀ j : ℕ, (if (tn n (m, j).1 + ((m, j).2 : ℝ)) / 4 ≤ t then c (m, j).1 / 4 else 0) =
      c m / 4 * (if (tn n m + (j : ℝ)) / 4 ≤ t then (1 : ℝ) else 0) := by
    intro j
    dsimp only
    split_ifs <;> ring
  simp_rw [e1, e2, ← Finset.mul_sum]
  exact mul_le_mul_of_nonneg_left hz (by have := hc m; positivity)

theorem split_ideal {u v F G : ℝ → ℝ}
    (huv : IntervalIntegrable (fun t => u t * v t / t ^ 3) volume 0 1)
    (hq : ∀ t, t ≤ 1 / 4 → u t = 1 / 4 * F (4 * t) ∧ v t = 1 / 4 * G (4 * t)) :
    ∫ t in (0 : ℝ)..1, u t * v t / t ^ 3 =
      (∫ t in (0 : ℝ)..1, F t * G t / t ^ 3) + ∫ t in (1 / 4 : ℝ)..1, u t * v t / t ^ 3 := by
  have hsub1 : Set.uIcc (0 : ℝ) (1 / 4) ⊆ Set.uIcc 0 1 := by
    rw [Set.uIcc_of_le (by norm_num), Set.uIcc_of_le (by norm_num)]
    exact Set.Icc_subset_Icc_right (by norm_num)
  have hsub2 : Set.uIcc (1 / 4 : ℝ) 1 ⊆ Set.uIcc 0 1 := by
    rw [Set.uIcc_of_le (by norm_num), Set.uIcc_of_le (by norm_num)]
    exact Set.Icc_subset_Icc_left (by norm_num)
  have h1 := huv.mono_set hsub1
  have h2 := huv.mono_set hsub2
  rw [← intervalIntegral.integral_add_adjacent_intervals h1 h2]
  congr 1
  have hC : ∫ t in (0 : ℝ)..1 / 4, 4 * (F (4 * t) * G (4 * t) / (4 * t) ^ 3) =
      ∫ t in (0 : ℝ)..1, F t * G t / t ^ 3 := by
    rw [intervalIntegral.integral_const_mul,
      intervalIntegral.integral_comp_mul_left (fun t => F t * G t / t ^ 3)
        (by norm_num : (4 : ℝ) ≠ 0)]
    norm_num
    ring
  rw [← hC]
  refine intervalIntegral.integral_congr fun t ht => ?_
  rw [Set.uIcc_of_le (by norm_num)] at ht
  obtain ⟨h1, h2⟩ := hq t ht.2
  rw [h1, h2]
  rcases eq_or_lt_of_le ht.1 with h0 | h0
  · subst h0; simp
  · field_simp

theorem strip_range {u v : ℝ → ℝ}
    (huv : IntervalIntegrable (fun t => u t * v t / t ^ 3) volume 0 1)
    (hu : ∀ t, 0 ≤ u t ∧ u t ≤ 1) (hv : ∀ t, 0 ≤ v t ∧ v t ≤ 1) :
    0 ≤ ∫ t in (1 / 4 : ℝ)..1, u t * v t / t ^ 3 ∧
      ∫ t in (1 / 4 : ℝ)..1, u t * v t / t ^ 3 ≤ 15 / 2 := by
  have hq0 : (0 : ℝ) < 1 / 4 := by norm_num
  have hsub2 : Set.uIcc (1 / 4 : ℝ) 1 ⊆ Set.uIcc 0 1 := by
    rw [Set.uIcc_of_le (by norm_num), Set.uIcc_of_le (by norm_num)]
    exact Set.Icc_subset_Icc_left (by norm_num)
  have h2 := huv.mono_set hsub2
  constructor
  · refine intervalIntegral.integral_nonneg (by norm_num) fun t ht => ?_
    have h0 : 0 < t := lt_of_lt_of_le hq0 ht.1
    have := (hu t).1
    have := (hv t).1
    positivity
  · have hB : ∫ t in (1 / 4 : ℝ)..1, u t * v t / t ^ 3 ≤
        ∫ t in (1 / 4 : ℝ)..1, (t ^ 3)⁻¹ := by
      refine intervalIntegral.integral_mono_on (by norm_num) h2 ?_ fun t ht => ?_
      · refine ContinuousOn.intervalIntegrable ?_
        refine ContinuousOn.inv₀ (by fun_prop) fun t ht => ?_
        rw [Set.uIcc_of_le (by norm_num)] at ht
        have : 0 < t := lt_of_lt_of_le hq0 ht.1
        positivity
      · have h0 : 0 < t := lt_of_lt_of_le hq0 ht.1
        have := hu t
        have := hv t
        rw [← one_div, div_le_div_iff_of_pos_right (by positivity)]
        nlinarith
    have hD : ∫ t in (1 / 4 : ℝ)..1, (t ^ 3)⁻¹ = 15 / 2 := by
      rw [integral_inv_cube hq0]; norm_num
    linarith

theorem hrange_tn (n : ℕ) : ∀ m ∈ M n, 0 < tn n m ∧ tn n m ≤ 1 := fun _ hm =>
  ⟨(tn_mem hm).1, (tn_mem hm).2.le⟩

theorem Vid_eq (n B : ℕ) :
    Vid n B = kappa ^ (2 * n + 4) *
      ∫ t in (0 : ℝ)..1, idF n (cutW n B) t * idF n (muWt n) t / t ^ 3 := by
  unfold Vid
  simp_rw [cdf_ideal_cut, cdf_ideal_full]

theorem ECut_eq_int (n B : ℕ) :
    ECut n B = kappa ^ (2 * n) *
      ∫ t in (0 : ℝ)..1, stepFn (M n) (tn n) (cutW n B) t * stepFn (M n) (tn n) (muWt n) t /
        t ^ 3 := by
  unfold ECut
  simp_rw [stateCdf_cut, stateCdf_state]

theorem idF_int (n : ℕ) (c d : ℕ → ℝ) :
    IntervalIntegrable (fun t => idF n c t * idF n d t / t ^ 3) volume 0 1 :=
  (step_product (M n ×ˢ Finset.range 4) _ (idF_range n) (fun p => c p.1 / 4)
    (fun p => d p.1 / 4)).1

theorem sum_cutW_le (n B : ℕ) : ∑ m ∈ M n, cutW n B m ≤ 1 := by
  rw [← sum_muWt n]
  exact Finset.sum_le_sum fun m _ => cutW_le n B m

theorem Icred_eq (n B : ℕ) :
    Icred n B = kappa ^ (2 * n + 4) *
      ∫ t in (1 / 4 : ℝ)..1, idF n (cutW n B) t * idF n (muWt n) t / t ^ 3 := by
  have hFG : IntervalIntegrable (fun t => stepFn (M n) (tn n) (cutW n B) t *
      stepFn (M n) (tn n) (muWt n) t / t ^ 3) volume 0 1 :=
    (step_product (M n) (tn n) (hrange_tn n) _ _).1
  have h := split_ideal (u := idF n (cutW n B)) (v := idF n (muWt n)) (idF_int n _ _)
    (F := stepFn (M n) (tn n) (cutW n B)) (G := stepFn (M n) (tn n) (muWt n))
    (fun t ht => ⟨idF_small n _ ht, idF_small n _ ht⟩)
  unfold Icred
  rw [Vid_eq, ECut_eq_int, h]
  ring

theorem Icred_nonneg (n B : ℕ) : 0 ≤ Icred n B := by
  rw [Icred_eq]
  refine mul_nonneg (pow_nonneg kappa_nonneg _) ?_
  exact (strip_range (idF_int n _ _)
    (fun t => ⟨idF_nonneg n (cutW_nonneg n B) t, idF_le_one n (cutW_nonneg n B)
      (sum_cutW_le n B) t⟩)
    (fun t => ⟨idF_nonneg n (muWt_nonneg n) t, idF_le_one n (muWt_nonneg n)
      (le_of_eq (sum_muWt n)) t⟩)).1

theorem Icred_le (n B : ℕ) : Icred n B ≤ uBound n := by
  rw [Icred_eq]
  have h := (strip_range (idF_int n (cutW n B) (muWt n))
    (fun t => ⟨idF_nonneg n (cutW_nonneg n B) t, idF_le_one n (cutW_nonneg n B)
      (sum_cutW_le n B) t⟩)
    (fun t => ⟨idF_nonneg n (muWt_nonneg n) t, idF_le_one n (muWt_nonneg n)
      (le_of_eq (sum_muWt n)) t⟩)).2
  unfold uBound
  have hk : 0 ≤ kappa ^ (2 * n + 4) := pow_nonneg kappa_nonneg _
  nlinarith

theorem Ccred_nonneg (n B : ℕ) : 0 ≤ Ccred n B := by
  unfold Ccred Afair
  rw [Vid_eq]
  rw [sub_nonneg]
  refine mul_le_mul_of_nonneg_left ?_ (pow_nonneg kappa_nonneg _)
  have hHc : ∀ t, stateCdf (J (J (muCut n B))) t ≤ idF n (cutW n B) t := by
    intro t
    rw [stateCdf_JJ_cut]
    exact idF_dom n (cutW_nonneg n B) t
  have hHf : ∀ t, stateCdf (J (J (muState n))) t ≤ idF n (muWt n) t := by
    intro t
    rw [stateCdf_JJ_full]
    exact idF_dom n (muWt_nonneg n) t
  have hint : IntervalIntegrable (fun t => stateCdf (J (J (muCut n B))) t *
      stateCdf (J (J (muState n))) t / t ^ 3) volume 0 1 := by
    simp_rw [stateCdf_JJ_cut, stateCdf_JJ_full]
    exact step_int n _ _
  refine intervalIntegral.integral_mono_on zero_le_one hint (idF_int n _ _) fun t ht => ?_
  have h0 : 0 ≤ t := ht.1
  have a1 := stateCdf_nonneg (J (J (muCut n B))) t
  have a2 := stateCdf_nonneg (J (J (muState n))) t
  have b1 := hHc t
  have b2 := hHf t
  refine div_le_div_of_nonneg_right ?_ (by positivity)
  exact mul_le_mul b1 b2 a2 (le_trans a1 b1)

theorem gCut_eq (n B : ℕ) : gCut n B = Icred n B - Ccred n B := by
  unfold gCut Icred Ccred Afair
  ring

theorem recurrence_hat (n B : ℕ) :
    ECut (n + 2) B - ECut n B = Rhat n B + Icred n B - LCut n B := by
  have h := identity n B
  rw [gCut_eq] at h
  unfold Rhat
  linarith

/-! The parity sums -/

theorem kappa4_lt_one : kappa ^ 4 < 1 := pow_lt_one₀ kappa_nonneg kappa_lt_one (by norm_num)

theorem kappa4_nonneg : 0 ≤ kappa ^ 4 := pow_nonneg kappa_nonneg 4

theorem uBound_nonneg (n : ℕ) : 0 ≤ uBound n := by
  unfold uBound
  have := pow_nonneg kappa_nonneg (2 * n + 4)
  positivity

theorem uBound_add (r j : ℕ) : uBound (r + 2 * j) = uBound r * (kappa ^ 4) ^ j := by
  unfold uBound
  ring

theorem sum_u_le (r K : ℕ) :
    ∑ j ∈ Finset.range K, uBound (r + 2 * j) ≤ uBound r / (1 - kappa ^ 4) := by
  have hρ := kappa4_lt_one
  have hρ0 := kappa4_nonneg
  simp_rw [uBound_add]
  rw [← Finset.mul_sum]
  have hu := uBound_nonneg r
  have hg := mul_neg_geom_sum (kappa ^ 4) K
  have h1 : 0 < 1 - kappa ^ 4 := by linarith
  rw [le_div_iff₀ h1]
  have hk := pow_nonneg hρ0 K
  have e : uBound r * (∑ i ∈ Finset.range K, (kappa ^ 4) ^ i) * (1 - kappa ^ 4) =
      uBound r * (1 - (kappa ^ 4) ^ K) := by
    rw [← hg]; ring
  rw [e]
  nlinarith

theorem abs_d_le (n B : ℕ) : |Icred n B - LCut n B| ≤ uBound n := by
  have h1 := Icred_nonneg n B
  have h2 := Icred_le n B
  have h3 := LCut_nonneg n B
  have h4 := LCut_le n B
  unfold uBound at *
  rw [abs_le]
  constructor <;> linarith

theorem E_expand (B r K : ℕ) :
    ECut (r + 2 * K) B = ECut r B + Bhat B r K +
      ∑ j ∈ Finset.range K, (Icred (r + 2 * j) B - LCut (r + 2 * j) B) := by
  induction K with
  | zero => simp [Bhat]
  | succ K ih =>
    have h := recurrence_hat (r + 2 * K) B
    have e : r + 2 * (K + 1) = r + 2 * K + 2 := by ring
    rw [e]
    simp only [Bhat, Finset.sum_range_succ] at ih ⊢
    linarith

theorem sum_d_abs (B r K : ℕ) :
    |∑ j ∈ Finset.range K, (Icred (r + 2 * j) B - LCut (r + 2 * j) B)| ≤
      uBound r / (1 - kappa ^ 4) :=
  le_trans (Finset.abs_sum_le_sum_abs _ _)
    (le_trans (Finset.sum_le_sum fun j _ => abs_d_le (r + 2 * j) B) (sum_u_le r K))

theorem bounded_iff (B : ℕ) :
    (∀ r : ℕ, r ≤ 1 → ∃ C : ℝ, ∀ K : ℕ, Bhat B r K ≤ C) ↔ ∃ C : ℝ, ∀ n : ℕ, ECut n B ≤ C := by
  constructor
  · intro h
    obtain ⟨C0, h0⟩ := h 0 (by norm_num)
    obtain ⟨C1, h1⟩ := h 1 (by norm_num)
    refine ⟨max (ECut 0 B + C0 + uBound 0 / (1 - kappa ^ 4))
      (ECut 1 B + C1 + uBound 1 / (1 - kappa ^ 4)), fun n => ?_⟩
    have hn : n = n % 2 + 2 * (n / 2) := by omega
    rcases Nat.mod_two_eq_zero_or_one n with h2 | h2
    · rw [hn, h2, E_expand]
      have := sum_d_abs B 0 (n / 2)
      have := h0 (n / 2)
      refine le_trans ?_ (le_max_left _ _)
      linarith [le_abs_self (∑ j ∈ Finset.range (n / 2),
        (Icred (0 + 2 * j) B - LCut (0 + 2 * j) B))]
    · rw [hn, h2, E_expand]
      have := sum_d_abs B 1 (n / 2)
      have := h1 (n / 2)
      refine le_trans ?_ (le_max_right _ _)
      linarith [le_abs_self (∑ j ∈ Finset.range (n / 2),
        (Icred (1 + 2 * j) B - LCut (1 + 2 * j) B))]
  · rintro ⟨C, hC⟩ r hr
    refine ⟨C + uBound r / (1 - kappa ^ 4), fun K => ?_⟩
    have h := E_expand B r K
    have h1 := sum_d_abs B r K
    have h2 := hC (r + 2 * K)
    have h3 := Collatz.L10435.ECut_nonneg r B
    linarith [neg_abs_le (∑ j ∈ Finset.range K, (Icred (r + 2 * j) B - LCut (r + 2 * j) B))]

theorem tri_sum (f : ℕ → ℝ) (K : ℕ) :
    ∑ j ∈ Finset.Icc 1 K, ∑ i ∈ Finset.range j, f i =
      ∑ i ∈ Finset.range K, ((K : ℝ) - i) * f i := by
  induction K with
  | zero => simp
  | succ K ih =>
    rw [Finset.sum_Icc_succ_top (by omega), ih]
    have e : ∀ i : ℕ, (((K + 1 : ℕ) : ℝ) - i) * f i = ((K : ℝ) - i) * f i + f i := by
      intro i; push_cast; ring
    simp_rw [e]
    rw [Finset.sum_add_distrib, Finset.sum_range_succ (fun i => ((K : ℝ) - i) * f i) K]
    simp

theorem row_expand (B r K : ℕ) :
    ∑ j ∈ Finset.Icc 1 K, ECut (r + 2 * j) B =
      K * ECut r B + ∑ i ∈ Finset.range K, ((K : ℝ) - i) * Rhat (r + 2 * i) B +
        ∑ i ∈ Finset.range K, ((K : ℝ) - i) * (Icred (r + 2 * i) B - LCut (r + 2 * i) B) := by
  simp_rw [E_expand]
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
  have h1 := tri_sum (fun i => Rhat (r + 2 * i) B) K
  have h2 := tri_sum (fun i => Icred (r + 2 * i) B - LCut (r + 2 * i) B) K
  unfold Bhat
  rw [h1, h2]
  simp

theorem Ssum_expand (B K : ℕ) :
    Ssum B K = K * (ECut 0 B + ECut 1 B) + What B K +
      ∑ r ∈ Finset.range 2, ∑ i ∈ Finset.range K,
        ((K : ℝ) - i) * (Icred (r + 2 * i) B - LCut (r + 2 * i) B) := by
  unfold Ssum What
  simp_rw [row_expand]
  simp only [Finset.sum_add_distrib, Finset.sum_range_succ, Finset.sum_range_zero]
  ring

theorem tri_err (B r K : ℕ) :
    |∑ i ∈ Finset.range K, ((K : ℝ) - i) * (Icred (r + 2 * i) B - LCut (r + 2 * i) B)| ≤
      K * (uBound r / (1 - kappa ^ 4)) := by
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
  have h1 : ∀ i ∈ Finset.range K,
      |((K : ℝ) - i) * (Icred (r + 2 * i) B - LCut (r + 2 * i) B)| ≤ K * uBound (r + 2 * i) := by
    intro i hi
    have hi' : (i : ℝ) ≤ K := by exact_mod_cast (Finset.mem_range.mp hi).le
    rw [abs_mul]
    have h0 : 0 ≤ (K : ℝ) - i := by linarith
    rw [abs_of_nonneg h0]
    have := abs_d_le (r + 2 * i) B
    have h2 : (K : ℝ) - i ≤ K := by have : (0 : ℝ) ≤ i := Nat.cast_nonneg _; linarith
    calc ((K : ℝ) - i) * |Icred (r + 2 * i) B - LCut (r + 2 * i) B|
        ≤ ((K : ℝ) - i) * uBound (r + 2 * i) := mul_le_mul_of_nonneg_left this h0
      _ ≤ K * uBound (r + 2 * i) :=
        mul_le_mul_of_nonneg_right h2 (uBound_nonneg _)
  refine le_trans (Finset.sum_le_sum h1) ?_
  rw [← Finset.mul_sum]
  exact mul_le_mul_of_nonneg_left (sum_u_le r K) (Nat.cast_nonneg _)

theorem Ssum_nonneg (B K : ℕ) : 0 ≤ Ssum B K := by
  unfold Ssum
  exact Finset.sum_nonneg fun r _ => Finset.sum_nonneg fun j _ =>
    Collatz.L10435.ECut_nonneg _ B

/-- The constant comparing `Ssum` and the positive part of `What`. -/
noncomputable def cmp (B : ℕ) : ℝ :=
  ECut 0 B + ECut 1 B + uBound 0 / (1 - kappa ^ 4) + uBound 1 / (1 - kappa ^ 4)

theorem cmp_nonneg (B : ℕ) : 0 ≤ cmp B := by
  have h1 := Collatz.L10435.ECut_nonneg 0 B
  have h2 := Collatz.L10435.ECut_nonneg 1 B
  have h3 : 0 < 1 - kappa ^ 4 := by linarith [kappa4_lt_one]
  have := uBound_nonneg 0
  have := uBound_nonneg 1
  unfold cmp
  positivity

theorem Ssum_le (B K : ℕ) : Ssum B K ≤ max (What B K) 0 + K * cmp B := by
  have h := Ssum_expand B K
  have h0 := tri_err B 0 K
  have h1 := tri_err B 1 K
  rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_zero, zero_add] at h
  have e0 := Collatz.L10435.ECut_nonneg 0 B
  have e1 := Collatz.L10435.ECut_nonneg 1 B
  have hK : (0 : ℝ) ≤ K := Nat.cast_nonneg _
  have := le_max_left (What B K) 0
  unfold cmp
  have := le_abs_self (∑ i ∈ Finset.range K,
    ((K : ℝ) - i) * (Icred (0 + 2 * i) B - LCut (0 + 2 * i) B))
  have := le_abs_self (∑ i ∈ Finset.range K,
    ((K : ℝ) - i) * (Icred (1 + 2 * i) B - LCut (1 + 2 * i) B))
  nlinarith

theorem What_le (B K : ℕ) : max (What B K) 0 ≤ Ssum B K + K * cmp B := by
  have h := Ssum_expand B K
  have h0 := tri_err B 0 K
  have h1 := tri_err B 1 K
  rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_zero, zero_add] at h
  have e0 := Collatz.L10435.ECut_nonneg 0 B
  have e1 := Collatz.L10435.ECut_nonneg 1 B
  have hS := Ssum_nonneg B K
  have hc := cmp_nonneg B
  have hK : (0 : ℝ) ≤ K := Nat.cast_nonneg _
  have hKc : 0 ≤ (K : ℝ) * cmp B := mul_nonneg hK hc
  refine max_le ?_ (by linarith)
  unfold cmp at hKc ⊢
  have := neg_abs_le (∑ i ∈ Finset.range K,
    ((K : ℝ) - i) * (Icred (0 + 2 * i) B - LCut (0 + 2 * i) B))
  have := neg_abs_le (∑ i ∈ Finset.range K,
    ((K : ℝ) - i) * (Icred (1 + 2 * i) B - LCut (1 + 2 * i) B))
  nlinarith

theorem freq_transfer {X Y : ℕ → ℝ} {c : ℝ} (hXY : ∀ K : ℕ, Y K ≤ X K + K * c)
    (hX : ∀ ε : ℝ, 0 < ε → ∃ᶠ K : ℕ in atTop, X K / (K : ℝ) ^ ((11 : ℝ) / 9) < ε) :
    ∀ ε : ℝ, 0 < ε → ∃ᶠ K : ℕ in atTop, Y K / (K : ℝ) ^ ((11 : ℝ) / 9) < ε := by
  intro ε hε
  have hlim : Tendsto (fun K : ℕ => c * (K : ℝ) ^ (-((2 : ℝ) / 9))) atTop (𝓝 0) := by
    have := ((tendsto_rpow_neg_atTop (by norm_num : (0 : ℝ) < 2 / 9)).comp
      tendsto_natCast_atTop_atTop).const_mul c
    simpa using this
  have hev : ∀ᶠ K : ℕ in atTop, c * (K : ℝ) ^ (-((2 : ℝ) / 9)) < ε / 2 :=
    hlim.eventually (gt_mem_nhds (by linarith))
  refine ((hX (ε / 2) (by linarith)).and_eventually
    (hev.and (eventually_gt_atTop 0))).mono ?_
  rintro K ⟨h1, h2, hK⟩
  have hKp : (0 : ℝ) < K := by exact_mod_cast hK
  have hpos : (0 : ℝ) < (K : ℝ) ^ ((11 : ℝ) / 9) := Real.rpow_pos_of_pos hKp _
  have e : (K : ℝ) / (K : ℝ) ^ ((11 : ℝ) / 9) = (K : ℝ) ^ (-((2 : ℝ) / 9)) := by
    have e1 : (K : ℝ) ^ ((11 : ℝ) / 9) = K * (K : ℝ) ^ ((2 : ℝ) / 9) := by
      rw [show (11 : ℝ) / 9 = 1 + 2 / 9 by norm_num, Real.rpow_add hKp, Real.rpow_one]
    have hq : 0 < (K : ℝ) ^ ((2 : ℝ) / 9) := Real.rpow_pos_of_pos hKp _
    rw [e1, Real.rpow_neg hKp.le]
    field_simp
  have h3 : Y K / (K : ℝ) ^ ((11 : ℝ) / 9) ≤
      X K / (K : ℝ) ^ ((11 : ℝ) / 9) + c * (K : ℝ) ^ (-((2 : ℝ) / 9)) := by
    calc Y K / (K : ℝ) ^ ((11 : ℝ) / 9) ≤ (X K + K * c) / (K : ℝ) ^ ((11 : ℝ) / 9) :=
          div_le_div_of_nonneg_right (hXY K) hpos.le
      _ = X K / (K : ℝ) ^ ((11 : ℝ) / 9) + c * ((K : ℝ) / (K : ℝ) ^ ((11 : ℝ) / 9)) := by ring
      _ = _ := by rw [e]
  linarith

theorem lim_iff (B : ℕ) :
    (∀ ε : ℝ, 0 < ε → ∃ᶠ K : ℕ in atTop,
        max (What B K) 0 / (K : ℝ) ^ ((11 : ℝ) / 9) < ε) ↔
      (∀ ε : ℝ, 0 < ε → ∃ᶠ K : ℕ in atTop,
        Ssum B K / (K : ℝ) ^ ((11 : ℝ) / 9) < ε) :=
  ⟨freq_transfer (Ssum_le B · ), freq_transfer (What_le B ·)⟩

/-! The bound for the cut `47` -/

theorem Rhat_pos_le (n B : ℕ) : max (Rhat n B) 0 ≤ max (RCut n B) 0 := by
  have := Ccred_nonneg n B
  unfold Rhat
  exact max_le_max (by linarith) (le_refl _)

theorem Rhat47 :
    Summable (fun n : ℕ => max (Rhat n 47) 0) ∧ ∑' n : ℕ, max (Rhat n 47) 0 < 4730649 := by
  obtain ⟨hs, ht, -⟩ := Collatz.L10435.claim
  have hs' : Summable (fun n : ℕ => max (Rhat n 47) 0) :=
    Summable.of_nonneg_of_le (fun n => le_max_right _ _) (fun n => Rhat_pos_le n 47) hs
  exact ⟨hs', lt_of_le_of_lt (Summable.tsum_le_tsum (fun n => Rhat_pos_le n 47) hs' hs) ht⟩

/-! Summability of the positive debt when the sources reach 1 -/

theorem Rpos_gen (n B : ℕ) :
    max (RCut n B) 0 ≤ ECut (n + 2) B + uBound n := by
  have hid := identity n B
  have hL := LCut_le n B
  have hE0 := Collatz.L10435.ECut_nonneg n B
  have hE2 := Collatz.L10435.ECut_nonneg (n + 2) B
  have hg := Collatz.L10435.gCut_add_nonneg n B
  have hk4 : kappa ^ 4 ≤ 1 := pow_le_one₀ kappa_nonneg kappa_lt_one.le
  have hkE : kappa ^ 4 * ECut n B ≤ ECut n B := by nlinarith
  have hu := uBound_nonneg n
  unfold uBound at *
  apply max_le
  · linarith
  · linarith

theorem ECut_le_gen (n B : ℕ) :
    ECut n B ≤ 45 / 2 * (9 / 8 : ℝ) ^ n *
      ∑ m ∈ (Finset.range (B + 1)).filter (fun m => m % 3 = 2), lam m n := by
  rw [ECut_eq_sum, Finset.mul_sum]
  have h1 : ∀ i ∈ M n, kappa ^ (2 * n) * ∑ j ∈ M n,
      cutW n B i * muWt n j * pairKer (tn n i) (tn n j) ≤
      if i ≤ B then 9 / 2 * (wt i n * ∑ j ∈ M n,
        (wt j n / (max (theta i n) (theta j n)) ^ 2)) else 0 := by
    intro i hi
    rw [Finset.mul_sum]
    by_cases hB : i ≤ B
    · simp only [hB, ite_true]
      calc ∑ j ∈ M n, kappa ^ (2 * n) *
            (cutW n B i * muWt n j * pairKer (tn n i) (tn n j))
          ≤ ∑ j ∈ M n, 9 / 2 * (wt i n * (wt j n /
              (max (theta i n) (theta j n)) ^ 2)) := by
            apply Finset.sum_le_sum
            intro j hj
            have := Collatz.L10435.term_le (B := B) hi hj
            simpa only [hB, ite_true] using this
        _ = 9 / 2 * (wt i n * ∑ j ∈ M n, wt j n / (max (theta i n) (theta j n)) ^ 2) := by
            rw [← Finset.mul_sum, ← Finset.mul_sum]
    · simp only [hB, ite_false]
      apply Finset.sum_nonpos
      intro j hj
      have := Collatz.L10435.term_le (B := B) hi hj
      simpa only [hB, ite_false] using this
  refine (Finset.sum_le_sum h1).trans ?_
  rw [← Finset.sum_filter]
  have h2 : ∀ i ∈ (M n).filter (fun m => m ≤ B),
      9 / 2 * (wt i n * ∑ j ∈ M n, (wt j n / (max (theta i n) (theta j n)) ^ 2)) ≤
        45 / 2 * (9 / 8 : ℝ) ^ n * lam i n := by
    intro i hi
    rw [Finset.mem_filter] at hi
    have hi0 := pos_of_mem_M hi.1
    have hw : 0 ≤ wt i n := Collatz.L10435.wt_nonneg _ _
    have h3 := Collatz.L10435.inner_le hi.1
    have h4 := Collatz.L10435.wt_theta_le hi0 n
    calc 9 / 2 * (wt i n * ∑ j ∈ M n, (wt j n / (max (theta i n) (theta j n)) ^ 2))
        ≤ 9 / 2 * (wt i n * (5 * (9 / 8 : ℝ) ^ n * theta i n ^ (-((3 : ℝ) / 4)))) := by
          gcongr
      _ = 45 / 2 * (9 / 8 : ℝ) ^ n * (wt i n * theta i n ^ (-((3 : ℝ) / 4))) := by ring
      _ ≤ 45 / 2 * (9 / 8 : ℝ) ^ n * lam i n := by gcongr
  refine (Finset.sum_le_sum h2).trans ?_
  rw [← Finset.mul_sum]
  have hsub : (M n).filter (fun m => m ≤ B) ⊆
      (Finset.range (B + 1)).filter (fun m => m % 3 = 2) := by
    intro m hm
    rw [Finset.mem_filter] at hm ⊢
    obtain ⟨k, _, rfl⟩ := mem_M.mp hm.1
    exact ⟨Finset.mem_range.mpr (by omega), by omega⟩
  have : ∑ i ∈ (M n).filter (fun m => m ≤ B), lam i n ≤
      ∑ i ∈ (Finset.range (B + 1)).filter (fun m => m % 3 = 2), lam i n :=
    Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => (lam_pos _ _).le)
  gcongr

theorem orbit_cycle {m k : ℕ} (hk : orbit m k = 1) :
    ∀ j, orbit m (k + j) = 1 ∨ orbit m (k + j) = 2 := by
  intro j
  induction j with
  | zero => left; simpa using hk
  | succ j ih =>
    rw [← add_assoc, orbit_succ_back]
    rcases ih with h | h <;> rw [h]
    · right; decide
    · left; decide

theorem lam_tail {m k : ℕ} (hk : orbit m k = 1) {n : ℕ} (hn : k ≤ n) :
    lam m (n + 2) = 3 / 4 * lam m n := by
  have h := orbit_cycle hk (n - k)
  rw [Nat.add_sub_cancel' hn] at h
  rcases h with h | h
  · have h1 : orbit m n % 2 = 1 := by rw [h]
    have h2 : orbit m (n + 1) = 2 := by rw [orbit_succ_back, h]; decide
    have h3 : ¬ orbit m (n + 1) % 2 = 1 := by rw [h2]; decide
    rw [lam_succ_even h3, lam_succ_odd h1]
    ring
  · have h1 : ¬ orbit m n % 2 = 1 := by rw [h]; decide
    have h2 : orbit m (n + 1) = 1 := by rw [orbit_succ_back, h]; decide
    have h3 : orbit m (n + 1) % 2 = 1 := by rw [h2]
    rw [lam_succ_odd h3, lam_succ_even h1]
    ring

theorem summable_of_tail {f : ℕ → ℝ} {k : ℕ} {ρ : ℝ} (hρ0 : 0 ≤ ρ)
    (hρ : ρ < 1) (hf : ∀ n, k ≤ n → f (n + 2) = ρ * f n) : Summable f := by
  rw [← summable_nat_add_iff k]
  set g : ℕ → ℝ := fun n => f (n + k) with hg
  have hg2 : ∀ n, g (n + 2) = ρ * g n := by
    intro n
    simp only [hg]
    rw [show n + 2 + k = n + k + 2 by ring]
    exact hf _ (by omega)
  have he : ∀ j, g (2 * j) = ρ ^ j * g 0 := by
    intro j
    induction j with
    | zero => simp
    | succ j ih => rw [show 2 * (j + 1) = 2 * j + 2 by ring, hg2, ih]; ring
  have ho : ∀ j, g (2 * j + 1) = ρ ^ j * g 1 := by
    intro j
    induction j with
    | zero => simp
    | succ j ih => rw [show 2 * (j + 1) + 1 = 2 * j + 1 + 2 by ring, hg2, ih]; ring
  refine Summable.even_add_odd ?_ ?_
  · simp_rw [he]
    exact (summable_geometric_of_lt_one hρ0 hρ).mul_right _
  · simp_rw [ho]
    exact (summable_geometric_of_lt_one hρ0 hρ).mul_right _

theorem summable_src {m k : ℕ} (hk : orbit m k = 1) :
    Summable (fun n : ℕ => (9 / 8 : ℝ) ^ n * lam m n) := by
  refine summable_of_tail (k := k)
    (ρ := 243 / 256) (by norm_num) (by norm_num) fun n hn => ?_
  rw [lam_tail hk hn, pow_add]
  ring

theorem summable_ECut {B : ℕ} (h : ∀ m : ℕ, m % 3 = 2 → m ≤ B → ∃ k : ℕ, orbit m k = 1) :
    Summable (fun n : ℕ => ECut n B) := by
  have hs : Summable (fun n : ℕ => 45 / 2 * ∑ m ∈ (Finset.range (B + 1)).filter
      (fun m => m % 3 = 2), (9 / 8 : ℝ) ^ n * lam m n) := by
    refine (summable_sum fun m hm => ?_).mul_left _
    rw [Finset.mem_filter, Finset.mem_range] at hm
    obtain ⟨k, hk⟩ := h m hm.2 (by omega)
    exact summable_src hk
  refine Summable.of_nonneg_of_le (fun n => Collatz.L10435.ECut_nonneg n B) (fun n => ?_) hs
  refine le_trans (ECut_le_gen n B) (le_of_eq ?_)
  rw [Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun m _ => ?_
  ring

theorem summable_Rpos {B : ℕ} (h : ∀ m : ℕ, m % 3 = 2 → m ≤ B → ∃ k : ℕ, orbit m k = 1) :
    Summable (fun n : ℕ => max (RCut n B) 0) := by
  have h1 : Summable (fun n : ℕ => ECut (n + 2) B) := (summable_nat_add_iff 2).mpr (summable_ECut h)
  have h2 : Summable (fun n : ℕ => uBound n) := by
    have := (summable_geometric_of_lt_one (sq_nonneg kappa)
      (by nlinarith [kappa_lt_one, kappa_nonneg] : kappa ^ 2 < 1)).mul_left (15 / 2 * kappa ^ 4)
    refine this.congr fun n => ?_
    unfold uBound
    ring
  exact Summable.of_nonneg_of_le (fun n => le_max_right _ _) (fun n => Rpos_gen n B) (h1.add h2)

/-! No divergence from the zero lower limit -/

theorem Ssum_succ (B K : ℕ) :
    Ssum B (K + 1) = Ssum B K + ECut (2 * K + 1 + 1) B + ECut (2 * K + 1 + 1 + 1) B := by
  unfold Ssum
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add]
  rw [Finset.sum_Icc_succ_top (by omega), Finset.sum_Icc_succ_top (by omega)]
  have e1 : 2 * (K + 1) = 2 * K + 1 + 1 := by ring
  have e2 : 1 + (2 * K + 1 + 1) = 2 * K + 1 + 1 + 1 := by ring
  rw [e1, e2]
  ring

theorem Ssum_lower (B : ℕ) (q : ℕ → ℝ) (hq : ∀ n, q n ≤ ECut n B) (K : ℕ) :
    ∑ n ∈ Finset.Icc 1 (2 * K + 1), q n - q 1 ≤ Ssum B K := by
  induction K with
  | zero => simp [Ssum]
  | succ K ih =>
    rw [Ssum_succ, show 2 * (K + 1) + 1 = 2 * K + 1 + 1 + 1 by ring,
      Finset.sum_Icc_succ_top (by omega), Finset.sum_Icc_succ_top (by omega)]
    have h1 := hq (2 * K + 1 + 1)
    have h2 := hq (2 * K + 1 + 1 + 1)
    linarith

theorem geom_sum_le' {ρ : ℝ} (h0 : 0 ≤ ρ) (h1 : ρ < 1) (K : ℕ) :
    ∑ i ∈ Finset.range K, ρ ^ i ≤ 1 / (1 - ρ) := by
  have h2 : 0 < 1 - ρ := by linarith
  rw [le_div_iff₀ h2]
  have hg := mul_neg_geom_sum ρ K
  have hk := pow_nonneg h0 K
  have e : (∑ i ∈ Finset.range K, ρ ^ i) * (1 - ρ) = 1 - ρ ^ K := by
    rw [← hg]; ring
  rw [e]
  linarith

theorem bounded_of_cond
    (hcond : ∀ B : ℕ, 2 ≤ B → ∀ ε : ℝ, 0 < ε → ∃ᶠ K : ℕ in atTop,
      Ssum B K / (K : ℝ) ^ ((11 : ℝ) / 9) < ε) {y : ℕ} (hy : y % 3 = 2) : BoundedOrbit y := by
  by_contra hnb
  have hy0 : 0 < y := by omega
  obtain ⟨k0, hk0⟩ : ∃ k, y = 3 * k + 2 := ⟨y / 3, by omega⟩
  have occ := (Collatz.L10427.claim y hy0).2.2.2.2.1 hnb
  set c0 : ℝ := (2 / 3 : ℝ) * Real.exp (-10 / 9) * (3 : ℝ) ^ (-(5 / 18 : ℝ)) *
    (y : ℝ) ^ (-(5 / 2 : ℝ)) with hc0
  have hyR : (0 : ℝ) < y := by exact_mod_cast hy0
  have hc0pos : 0 < c0 := by positivity
  set d : ℕ → ℝ := fun n => kappa ^ (2 * n) / 2 +
    (if n < k0 then 9 / 2 * energy y n ^ 2 else 0) with hd
  have hdnn : ∀ n, 0 ≤ d n := fun n => by
    simp only [hd]
    have := pow_nonneg kappa_nonneg (2 * n)
    split_ifs <;> positivity
  set q : ℕ → ℝ := fun n => 9 / 2 * energy y n ^ 2 - d n with hqd
  have hq : ∀ n, q n ≤ ECut n y := by
    intro n
    by_cases hn : n < k0
    · have h0 := Collatz.L10435.ECut_nonneg n y
      have h1 := pow_nonneg kappa_nonneg (2 * n)
      simp only [hqd, hd, hn, ite_true]
      linarith
    · have hm : y ∈ M n := by
        rw [mem_M]
        exact ⟨k0, lt_of_lt_of_le Nat.lt_two_pow_self
          (Nat.pow_le_pow_right (by norm_num) (not_lt.mp hn)), hk0⟩
      have := lower_bound hm (le_refl y)
      simp only [hqd, hd, hn, ite_false, add_zero]
      linarith
  have hκ2 : kappa ^ 2 < 1 := by nlinarith [kappa_lt_one, kappa_nonneg]
  have hκ20 : 0 ≤ kappa ^ 2 := sq_nonneg _
  set D0 : ℝ := 1 / (2 * (1 - kappa ^ 2)) + ∑ n ∈ Finset.range k0, 9 / 2 * energy y n ^ 2
    with hD0
  have hdsum : ∀ N, ∑ n ∈ Finset.Icc 1 N, d n ≤ D0 := by
    intro N
    simp only [hd]
    rw [Finset.sum_add_distrib]
    refine add_le_add ?_ ?_
    · have h1 : ∑ n ∈ Finset.Icc 1 N, kappa ^ (2 * n) / 2 ≤
          ∑ n ∈ Finset.range (N + 1), (kappa ^ 2) ^ n / 2 := by
        refine le_trans (le_of_eq (Finset.sum_congr rfl fun n _ => by rw [pow_mul])) ?_
        refine Finset.sum_le_sum_of_subset_of_nonneg ?_ (fun n _ _ => by positivity)
        intro n hn
        rw [Finset.mem_Icc] at hn
        rw [Finset.mem_range]; omega
      refine le_trans h1 ?_
      rw [← Finset.sum_div]
      have := geom_sum_le' hκ20 hκ2 (N + 1)
      have h2 : 0 < 1 - kappa ^ 2 := by linarith
      calc (∑ n ∈ Finset.range (N + 1), (kappa ^ 2) ^ n) / 2 ≤ 1 / (1 - kappa ^ 2) / 2 := by
            gcongr
        _ = 1 / (2 * (1 - kappa ^ 2)) := by field_simp
    · rw [← Finset.sum_filter]
      refine Finset.sum_le_sum_of_subset_of_nonneg ?_ (fun n _ _ => by positivity)
      intro n hn
      rw [Finset.mem_filter] at hn
      exact Finset.mem_range.mpr hn.2
  set D1 : ℝ := D0 + 9 / 2 * energy y 1 ^ 2 with hD1
  have hlow : ∀ K : ℕ, 9 / 2 * c0 * (K : ℝ) ^ ((11 : ℝ) / 9) - D1 ≤ Ssum y K := by
    intro K
    have h1 := Ssum_lower y q hq K
    have h2 := occ (2 * K + 1) (by omega)
    have h3 : ∑ n ∈ Finset.Icc 1 (2 * K + 1), q n =
        9 / 2 * ∑ n ∈ Finset.Icc 1 (2 * K + 1), energy y n ^ 2 -
          ∑ n ∈ Finset.Icc 1 (2 * K + 1), d n := by
      simp only [hqd]
      rw [Finset.sum_sub_distrib, Finset.mul_sum]
    have h4 : (K : ℝ) ^ ((11 : ℝ) / 9) ≤ ((2 * K + 1 : ℕ) : ℝ) ^ ((11 : ℝ) / 9) :=
      Real.rpow_le_rpow (Nat.cast_nonneg _) (by push_cast; linarith [(Nat.cast_nonneg K : (0 : ℝ) ≤ K)])
        (by norm_num)
    have h5 := hdsum (2 * K + 1)
    have h6 : q 1 ≤ 9 / 2 * energy y 1 ^ 2 := by
      have := hdnn 1
      simp only [hqd]; linarith
    have h7 : c0 * (K : ℝ) ^ ((11 : ℝ) / 9) ≤ c0 * ((2 * K + 1 : ℕ) : ℝ) ^ ((11 : ℝ) / 9) :=
      mul_le_mul_of_nonneg_left h4 hc0pos.le
    rw [h3] at h1
    simp only [hD1]
    nlinarith
  have hK : Tendsto (fun K : ℕ => (K : ℝ) ^ ((11 : ℝ) / 9)) atTop atTop :=
    (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 11 / 9)).comp tendsto_natCast_atTop_atTop
  have hlim : Tendsto (fun K : ℕ => D1 / (K : ℝ) ^ ((11 : ℝ) / 9)) atTop (𝓝 0) :=
    Tendsto.div_atTop tendsto_const_nhds hK
  have hev : ∀ᶠ K : ℕ in atTop, D1 / (K : ℝ) ^ ((11 : ℝ) / 9) < 9 / 4 * c0 :=
    hlim.eventually (gt_mem_nhds (by linarith))
  obtain ⟨K, hK1, hK2, hK3⟩ := ((hcond y (by omega) (9 / 4 * c0) (by positivity)).and_eventually
    (hev.and (hK.eventually_gt_atTop 0))).exists
  have h := hlow K
  have hpos := hK3
  have : 9 / 4 * c0 ≤ Ssum y K / (K : ℝ) ^ ((11 : ℝ) / 9) := by
    rw [le_div_iff₀ hpos]
    rw [div_lt_iff₀ hpos] at hK2
    nlinarith
  linarith

theorem claim : statement := by
  refine ⟨fun B _ => ⟨fun n => ⟨Ccred_nonneg n B, Icred_nonneg n B, Icred_le n B, gCut_eq n B,
    recurrence_hat n B⟩, bounded_iff B, lim_iff B, fun h => summable_Rpos h⟩, fun hcond => ?_,
    Rhat47⟩
  have hnd : ∀ m : ℕ, 0 < m → ¬ Collatz.L6001.Diverges m := by
    intro m hm
    obtain ⟨j, hj⟩ := exists_two_mod_three hm
    exact not_divergent_of_bounded (bounded_of_cond hcond hj)
  exact ⟨hnd, fun N m hN _ => Collatz.L6001.claim.1.1 hnd m (by omega)⟩

end Collatz.L10692
