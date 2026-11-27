/-
Collatz/ModelsComputation/L10432_SourceCutEnergyIdentity/Proof.lean -- proof of
claim L10432.

Wiki claim: wiki/theory/models_computation/pair_trace/L10432_source_cut_energy_identity
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Cut as atoms: `muCut n B` is the atomic measure of the cut weights `cutW`
  (`muCut_eq`), so `J^2`, `J_p^2` of the cut are the grandchild atoms of
  `Tset n` with weights `cwc` (`stateCdf_JJ_cut`, `stateCdf_JpJp_cut`), and
  every cumulative function is a step function (`stepFn`) of the same
  grandchild phases as in L10430.
* Leakage: appending `3 * 2^k` to a cut source gives the second child, which
  leaves the cut exactly when it lies above `B` (`child_pair`, `Jp_cut`:
  `J_p mu_k^[B] = mu_{k+1}^[B] + leak`). Applying `J_p` twice gives
  `J_p^2 mu_n^[B] = mu_{n+2}^[B] + (leak (n+1) + J_p leak n)`
  (`JpJp_cut`), so `nu` is that sum of atomic measures (`nuCut_eq`,
  `muCut_add_nuCut`).
* Leakage bounds: a leaked child has depth-`(k+1)` phase at least `1/2` and
  its children at least `1/4` (`leak_phase_ge`, `ch_phase_ge`), so
  `F_nu` vanishes below `1/4` (`stateCdf_nu_zero`) and is at most `1`
  (`Fnu_le_one`); the strip bound `integral_{1/4}^1 t^(-3) = 15/2`
  (`strip_bound`) gives `0 <= L <= (15/2) kappa^(2n+4)` (`LCut_nonneg`,
  `LCut_le`).
* Fair packet: the odd child sits at the ideal phase or to its right
  (L10430's `grand_sum_le`), so `F_{J^2 mu^[B]}(t) <= F_{mu^[B]}(4t)/4` below
  `1/4` (`Hc_le_quarter`) and `g <= (15/2) kappa^(2n+4)` follows by the
  substitution `u = 4t` (`cross_le_cut`, `gCut_le`).
* Exact identity: `E_{n+2}^[B] + L = kappa^(2n+4) integral F_{J_p^2 mu^[B]} F_{J_p^2 mu_n}`
  (`ECut_add_LCut`); the pair-kernel expansion of the step products
  (`step_product`) splits over the four-suffix rows `i, v` of the cut
  (`sum_Tset`, `cross_rows`, `rows_alpha`, `rows_beta`), so that the biased
  and fair packet energies are the sums of the `alpha` and `beta` terms of
  `Gamma_n(i)`; the row sum of `E_n(i)` is `E_n^[B]` (`EnRow_sum`), whence
  `RCut_eq` and `identity`.
* Lower bound: all terms of the pair sum of `E_n^[B]` are nonnegative
  (`pairKer_nonneg`, `ECut_eq_sum`); keeping the diagonal of `m` gives
  `(9/2) h_n(m)^2 - (kappa^n mu_n(m))^2 / 2`, and `mu_n(m) <= 1`
  (`diag_term`, `lower_bound`).
-/
import Collatz.ModelsComputation.L10432_SourceCutEnergyIdentity.Statement
import Collatz.ModelsComputation.L10430_QuadraticBlockTransport.Proof

namespace Collatz.L10432

open Filter Topology MeasureTheory Collatz.L10427 Collatz.L10429 Collatz.L10430

/-! The cut weights and the atomic form of the cut measure -/

/-- The weights of the cut: `mu_n(m)` for `m <= B` and `0` above. -/
noncomputable def cutW (n B m : ℕ) : ℝ :=
  if m ≤ B then muWt n m else 0

theorem cutW_nonneg (n B m : ℕ) : 0 ≤ cutW n B m := by
  unfold cutW
  split_ifs
  · exact muWt_nonneg n m
  · exact le_refl _

theorem cutW_le (n B m : ℕ) : cutW n B m ≤ muWt n m := by
  unfold cutW
  split_ifs
  · exact le_refl _
  · exact muWt_nonneg n m

theorem muCut_eq (n B : ℕ) : muCut n B = atoms (M n) (cutW n B) (stateOf n) := by
  unfold muCut atoms cutW
  rw [Finset.sum_filter]
  refine Finset.sum_congr rfl fun m _ => ?_
  split_ifs <;> simp

theorem step_eq : step = ch := by
  funext b z
  rfl

/-- The weights of a grandchild under the branch weights `w` and source weights `c`. -/
noncomputable def cwc (w : Bool → ℝ) (c : ℕ → ℝ) (q : (ℕ × Bool) × Bool) : ℝ :=
  w q.2 * (w q.1.2 * c q.1.1)

theorem cwc_nonneg (w : Bool → ℝ) (hw : ∀ b, 0 ≤ w b) {c : ℕ → ℝ} (hc : ∀ m, 0 ≤ c m)
    (q : (ℕ × Bool) × Bool) : 0 ≤ cwc w c q := by
  unfold cwc
  have := hc q.1.1
  have := hw q.2
  have := hw q.1.2
  positivity

theorem cw_eq (w : Bool → ℝ) (n : ℕ) : cw w n = cwc w (muWt n) := rfl

theorem L2_atoms (w : Bool → ℝ) (hw : ∀ b, 0 ≤ w b) (n : ℕ) (c : ℕ → ℝ) :
    Lw w (Lw w (atoms (M n) c (stateOf n))) = atoms (Tset n) (cwc w c) (gz n) := by
  rw [Lw_atoms w hw, Lw_atoms w hw]
  rfl

theorem stateCdf_L2c (w : Bool → ℝ) (hw : ∀ b, 0 ≤ w b) (n : ℕ) {c : ℕ → ℝ}
    (hc : ∀ m, 0 ≤ c m) (t : ℝ) :
    stateCdf (Lw w (Lw w (atoms (M n) c (stateOf n)))) t =
      stepFn (Tset n) (fun q => phase (gz n q)) (cwc w c) t := by
  rw [L2_atoms w hw]
  exact stateCdf_atoms _ _ _ (fun q hq => (gz_phase_mem hq).1) (fun q _ => cwc_nonneg w hw hc q) t

theorem stateCdf_JJ_cut (n B : ℕ) (t : ℝ) :
    stateCdf (J (J (muCut n B))) t =
      stepFn (Tset n) (fun q => phase (gz n q)) (cwc (fun _ => 1 / 2) (cutW n B)) t := by
  rw [J_eq, J_eq (muCut n B), muCut_eq]
  exact stateCdf_L2c _ half_nonneg n (cutW_nonneg n B) t

theorem stateCdf_JpJp_cut (n B : ℕ) (t : ℝ) :
    stateCdf (Jp (Jp (muCut n B))) t =
      stepFn (Tset n) (fun q => phase (gz n q)) (cwc wP (cutW n B)) t := by
  rw [Jp_eq, Jp_eq (muCut n B), muCut_eq]
  exact stateCdf_L2c _ wP_nonneg n (cutW_nonneg n B) t

theorem stateCdf_JJ_full (n : ℕ) (t : ℝ) :
    stateCdf (J (J (muState n))) t =
      stepFn (Tset n) (fun q => phase (gz n q)) (cwc (fun _ => 1 / 2) (muWt n)) t :=
  Hn_eq n t

theorem stateCdf_JpJp_full (n : ℕ) (t : ℝ) :
    stateCdf (Jp (Jp (muState n))) t =
      stepFn (Tset n) (fun q => phase (gz n q)) (cwc wP (muWt n)) t := by
  rw [Jp_eq, Jp_eq (muState n)]
  exact stateCdf_L2 _ wP_nonneg n t

theorem stateCdf_cut (n B : ℕ) (t : ℝ) :
    stateCdf (muCut n B) t = stepFn (M n) (tn n) (cutW n B) t := by
  rw [muCut_eq, stateCdf_atoms _ _ _ (fun m hm => ?_) (fun m _ => cutW_nonneg n B m)]
  · unfold stepFn
    simp_rw [phase_stateOf]
  · rw [phase_stateOf]; exact (tn_mem hm).1

theorem stateCdf_state (n : ℕ) (t : ℝ) :
    stateCdf (muState n) t = stepFn (M n) (tn n) (muWt n) t := by
  rw [stateCdf_eq, map_phase_muState, cdf_muMeasure]

/-! One step of the cut: `J_p mu_k^[B] = mu_{k+1}^[B] + leak` -/

theorem child_pair (k m : ℕ) : ∃ b : Bool,
    stateOf (k + 1) m = ch b (stateOf k m) ∧
    stateOf (k + 1) (m + 2 ^ k * 3) = ch (!b) (stateOf k m) ∧
    muWt (k + 1) m = wP b * muWt k m ∧
    muWt (k + 1) (m + 2 ^ k * 3) = wP (!b) * muWt k m := by
  have hc := children k m
  have hs := stateOf_shift k m
  have hq := stateOf_snd_odd k m
  have hw1 := muWt_succ k m
  have hw2 := muWt_succ k (m + 2 ^ k * 3)
  rw [muWt_shift] at hw2
  rw [hs] at hw2
  dsimp only at hw2
  by_cases h : (stateOf k m).1 % 2 = 1
  · have h' : ¬ ((stateOf k m).1 + (stateOf k m).2) % 2 = 1 := by omega
    simp only [h, ite_true] at hc hw1
    simp only [h', ite_false] at hw2
    obtain ⟨c1, c2⟩ := Prod.mk.inj hc
    refine ⟨true, ?_, ?_, ?_, ?_⟩
    · rw [c1, ch_true]
    · rw [c2]; simp [ch_false]
    · rw [hw1]; simp [wP]
    · rw [hw2]; simp [wP]
  · have h' : ((stateOf k m).1 + (stateOf k m).2) % 2 = 1 := by omega
    simp only [h, ite_false] at hc hw1
    simp only [h', ite_true] at hw2
    obtain ⟨c1, c2⟩ := Prod.mk.inj hc
    refine ⟨false, ?_, ?_, ?_, ?_⟩
    · rw [c1, ch_false]
    · rw [c2]; simp [ch_true]
    · rw [hw1]; simp [wP]
    · rw [hw2]; simp [wP]

/-- The weight of the leaked child of `m`: the second child of a source in the cut,
when it lies above the cut. -/
noncomputable def leakW (k B m : ℕ) : ℝ :=
  if m ≤ B ∧ B < m + 2 ^ k * 3 then muWt (k + 1) (m + 2 ^ k * 3) else 0

theorem leakW_nonneg (k B m : ℕ) : 0 ≤ leakW k B m := by
  unfold leakW
  split_ifs
  · exact muWt_nonneg _ _
  · exact le_refl _

/-- The leaked children at depth `k + 1`. -/
noncomputable def leak (k B : ℕ) : Measure (ℕ × ℕ) :=
  atoms (M k) (leakW k B) (fun m => stateOf (k + 1) (m + 2 ^ k * 3))

theorem Jp_cut (k B : ℕ) : Jp (muCut k B) = muCut (k + 1) B + leak k B := by
  rw [Jp_eq, muCut_eq, Lw_atoms wP wP_nonneg, muCut_eq (k + 1)]
  unfold leak
  unfold atoms
  rw [M_succ, Finset.sum_union (M_succ_disjoint k),
    Finset.sum_image (fun a _ b _ h => by simpa using h), Finset.sum_product,
    ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun m _ => ?_
  obtain ⟨b, e1, e2, w1, w2⟩ := child_pair k m
  rw [Fintype.sum_bool]
  have hle : m ≤ m + 2 ^ k * 3 := Nat.le_add_right _ _
  by_cases hm1 : m ≤ B
  · by_cases hm2 : m + 2 ^ k * 3 ≤ B
    · have hl : ¬ B < m + 2 ^ k * 3 := by omega
      simp only [cutW, leakW, hm1, hm2, hl, true_and, ite_true, ite_false, e1, e2, w1, w2,
        ENNReal.ofReal_zero, zero_smul, add_zero]
      cases b
      · simp only [ch_false, ch_true, Bool.not_false, wP, Bool.false_eq_true, ite_true,
          ite_false]
        rw [add_comm]
      · simp only [ch_false, ch_true, Bool.not_true, wP, Bool.false_eq_true, ite_true,
          ite_false]
    · have hl : B < m + 2 ^ k * 3 := by omega
      simp only [cutW, leakW, hm1, hm2, hl, and_self, ite_true, ite_false, e1, e2, w1, w2,
        ENNReal.ofReal_zero, zero_smul, add_zero]
      cases b
      · simp only [ch_false, ch_true, Bool.not_false, wP, Bool.false_eq_true, ite_true,
          ite_false]
        rw [add_comm]
      · simp only [ch_false, ch_true, Bool.not_true, wP, Bool.false_eq_true, ite_true,
          ite_false]
  · have hm2 : ¬ m + 2 ^ k * 3 ≤ B := by omega
    have hl : ¬ (m ≤ B ∧ B < m + 2 ^ k * 3) := fun h => hm1 h.1
    simp [cutW, leakW, hm1, hm2]

theorem atoms_finite {ι : Type} (s : Finset ι) (c : ι → ℝ) (z : ι → ℕ × ℕ) :
    IsFiniteMeasure (atoms s c z) := by
  refine ⟨?_⟩
  unfold atoms
  rw [Measure.coe_finsetSum, Finset.sum_apply]
  refine ENNReal.sum_lt_top.mpr fun i _ => ?_
  simp

theorem Lw_add (w : Bool → ℝ) (μ ν : Measure (ℕ × ℕ)) : Lw w (μ + ν) = Lw w μ + Lw w ν := by
  unfold Lw
  simp only [Measure.map_add _ _ (measurable_state _), smul_add, Finset.sum_add_distrib]

theorem Jp_add (μ ν : Measure (ℕ × ℕ)) : Jp (μ + ν) = Jp μ + Jp ν := by
  rw [Jp_eq, Jp_eq, Jp_eq, Lw_add]

theorem JpJp_cut (n B : ℕ) :
    Jp (Jp (muCut n B)) = muCut (n + 2) B + (leak (n + 1) B + Jp (leak n B)) := by
  rw [Jp_cut n B, Jp_add, Jp_cut (n + 1) B, add_assoc]

theorem muCut_finite (n B : ℕ) : IsFiniteMeasure (muCut n B) := by
  rw [muCut_eq]
  exact atoms_finite _ _ _

theorem nuCut_eq (n B : ℕ) : nuCut n B = leak (n + 1) B + Jp (leak n B) := by
  have := muCut_finite (n + 2) B
  unfold nuCut
  rw [JpJp_cut, add_comm, Measure.add_sub_cancel]

theorem muCut_add_nuCut (n B : ℕ) :
    muCut (n + 2) B + nuCut n B = Jp (Jp (muCut n B)) := by
  rw [nuCut_eq, JpJp_cut]

/-! The cumulative function of `nu` -/

theorem stateCdf_add (μ ν : Measure (ℕ × ℕ)) [IsFiniteMeasure μ] [IsFiniteMeasure ν] (t : ℝ) :
    stateCdf (μ + ν) t = stateCdf μ t + stateCdf ν t := by
  unfold stateCdf
  rw [Measure.add_apply, ENNReal.toReal_add (measure_ne_top _ _) (measure_ne_top _ _)]

theorem stateCdf_nonneg (μ : Measure (ℕ × ℕ)) (t : ℝ) : 0 ≤ stateCdf μ t :=
  ENNReal.toReal_nonneg

theorem stepFn_zero_of_lt {ι : Type} (s : Finset ι) (a c : ι → ℝ) {t : ℝ}
    (h : ∀ i ∈ s, t < a i) : stepFn s a c t = 0 := by
  unfold stepFn
  refine Finset.sum_eq_zero fun i hi => ?_
  have := h i hi
  simp [not_le.mpr this]

theorem stepFn_mono {ι : Type} (s : Finset ι) (a c d : ι → ℝ) (h : ∀ i ∈ s, c i ≤ d i) (t : ℝ) :
    stepFn s a c t ≤ stepFn s a d t := by
  unfold stepFn
  refine Finset.sum_le_sum fun i hi => ?_
  split_ifs
  · exact h i hi
  · exact le_refl _

theorem mem_M_shift {k m : ℕ} (hm : m ∈ M k) : m + 2 ^ k * 3 ∈ M (k + 1) := by
  rw [M_succ]
  exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨m, hm, rfl⟩)

theorem leak_phase_ge {k m : ℕ} (hm : m ∈ M k) :
    1 / 2 ≤ phase (stateOf (k + 1) (m + 2 ^ k * 3)) := by
  have h1 := tn_ge (mem_M_shift hm)
  rw [phase_stateOf]
  refine le_trans ?_ h1
  have hk : (0 : ℝ) < 2 ^ k := by positivity
  rw [div_le_div_iff₀ (by norm_num) (by positivity)]
  push_cast
  rw [pow_succ]
  nlinarith

theorem ch_phase_ge {z : ℕ × ℕ} (hq : z.2 % 2 = 1) (b : Bool) :
    phase z / 2 ≤ phase (ch b z) := by
  rcases phase_cases hq with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> cases b <;> simp only [ch_true, ch_false] <;>
    linarith

theorem stateCdf_leak (k B : ℕ) (t : ℝ) :
    stateCdf (leak k B) t =
      stepFn (M k) (fun m => phase (stateOf (k + 1) (m + 2 ^ k * 3))) (leakW k B) t := by
  unfold leak
  refine stateCdf_atoms _ _ _ (fun m hm => ?_) (fun m _ => leakW_nonneg k B m) t
  rw [phase_stateOf]
  exact (tn_mem (mem_M_shift hm)).1

theorem Jp_leak (k B : ℕ) :
    Jp (leak k B) =
      atoms (M k ×ˢ (Finset.univ : Finset Bool)) (fun p => wP p.2 * leakW k B p.1)
        (fun p => ch p.2 (stateOf (k + 1) (p.1 + 2 ^ k * 3))) := by
  rw [Jp_eq]
  exact Lw_atoms wP wP_nonneg _ _ _

theorem stateCdf_Jp_leak (k B : ℕ) (t : ℝ) :
    stateCdf (Jp (leak k B)) t =
      stepFn (M k ×ˢ (Finset.univ : Finset Bool))
        (fun p => phase (ch p.2 (stateOf (k + 1) (p.1 + 2 ^ k * 3))))
        (fun p => wP p.2 * leakW k B p.1) t := by
  rw [Jp_leak]
  refine stateCdf_atoms _ _ _ (fun p hp => ?_) (fun p _ => ?_) t
  · simp only [Finset.mem_product, Finset.mem_univ, and_true] at hp
    obtain ⟨m'', _, e⟩ := ch_state (mem_M_shift hp) p.2
    rw [e, phase_stateOf]
    exact (tn_mem ‹_›).1
  · have := wP_nonneg p.2
    have := leakW_nonneg k B p.1
    positivity

theorem stateCdf_nu_zero (n B : ℕ) {t : ℝ} (ht : t < 1 / 4) : stateCdf (nuCut n B) t = 0 := by
  have := atoms_finite (M (n + 1)) (leakW (n + 1) B)
    (fun m => stateOf (n + 1 + 1) (m + 2 ^ (n + 1) * 3))
  have : IsFiniteMeasure (Jp (leak n B)) := by
    rw [Jp_leak]; exact atoms_finite _ _ _
  rw [nuCut_eq]
  have e1 : IsFiniteMeasure (leak (n + 1) B) := atoms_finite _ _ _
  rw [stateCdf_add, stateCdf_leak, stateCdf_Jp_leak]
  rw [stepFn_zero_of_lt _ _ _ (fun m hm => by have := leak_phase_ge hm; linarith),
    stepFn_zero_of_lt _ _ _ (fun p hp => ?_), add_zero]
  simp only [Finset.mem_product, Finset.mem_univ, and_true] at hp
  have h1 := leak_phase_ge hp
  have h2 := ch_phase_ge (stateOf_snd_odd (n + 1) (p.1 + 2 ^ n * 3)) p.2
  linarith

/-! The cumulative functions at depth `n + 2` and the leakage `L` -/

theorem cdf_muMeasure_le_one (n : ℕ) (t : ℝ) : cdf (muMeasure n) t ≤ 1 := by
  rw [cdf_muMeasure]
  unfold stepFn
  calc _ ≤ ∑ i ∈ M n, muWt n i := by
        refine Finset.sum_le_sum fun i _ => ?_
        split_ifs
        · exact le_refl _
        · exact muWt_nonneg n i
    _ = 1 := sum_muWt n

theorem Y_eq (n : ℕ) (t : ℝ) :
    stateCdf (Jp (Jp (muState n))) t = cdf (muMeasure (n + 2)) t := by
  rw [cdf_muMeasure_succ_succ, HV_eq]

theorem Fm_eq (n : ℕ) (t : ℝ) :
    stateCdf (muState (n + 2)) t = stateCdf (Jp (Jp (muState n))) t := by
  rw [muState_succ, muState_succ]

theorem Y_nonneg (n : ℕ) (t : ℝ) : 0 ≤ stateCdf (Jp (Jp (muState n))) t :=
  stateCdf_nonneg _ t

theorem Y_le_one (n : ℕ) (t : ℝ) : stateCdf (Jp (Jp (muState n))) t ≤ 1 := by
  rw [Y_eq]
  exact cdf_muMeasure_le_one _ t

theorem nuCut_finite (n B : ℕ) : IsFiniteMeasure (nuCut n B) := by
  rw [nuCut_eq]
  have e1 : IsFiniteMeasure (leak (n + 1) B) := atoms_finite _ _ _
  have e2 : IsFiniteMeasure (Jp (leak n B)) := by
    rw [Jp_leak]; exact atoms_finite _ _ _
  infer_instance

theorem Fnu_eq (n B : ℕ) (t : ℝ) :
    stateCdf (nuCut n B) t =
      stateCdf (Jp (Jp (muCut n B))) t - stateCdf (muCut (n + 2) B) t := by
  have := muCut_finite (n + 2) B
  have := nuCut_finite n B
  rw [← muCut_add_nuCut n B, stateCdf_add]
  ring

theorem X_le_Y (n B : ℕ) (t : ℝ) :
    stateCdf (Jp (Jp (muCut n B))) t ≤ stateCdf (Jp (Jp (muState n))) t := by
  rw [stateCdf_JpJp_cut, stateCdf_JpJp_full]
  refine stepFn_mono _ _ _ _ (fun q _ => ?_) t
  unfold cwc
  have := wP_nonneg q.2
  have := wP_nonneg q.1.2
  have := cutW_le n B q.1.1
  have := cutW_nonneg n B q.1.1
  gcongr

theorem Fnu_nonneg (n B : ℕ) (t : ℝ) : 0 ≤ stateCdf (nuCut n B) t :=
  stateCdf_nonneg _ t

theorem Fnu_le_one (n B : ℕ) (t : ℝ) : stateCdf (nuCut n B) t ≤ 1 := by
  rw [Fnu_eq]
  have := stateCdf_nonneg (muCut (n + 2) B) t
  have := X_le_Y n B t
  have := Y_le_one n t
  linarith

/-- Integrability of products of the step functions at the grandchildren. -/
theorem XY_int (n B : ℕ) :
    IntervalIntegrable (fun t => stateCdf (Jp (Jp (muCut n B))) t *
      stateCdf (Jp (Jp (muState n))) t / t ^ 3) volume 0 1 := by
  simp_rw [stateCdf_JpJp_cut, stateCdf_JpJp_full]
  exact step_int n _ _

theorem FcFm_int (n B : ℕ) :
    IntervalIntegrable (fun t => stateCdf (muCut (n + 2) B) t *
      stateCdf (muState (n + 2)) t / t ^ 3) volume 0 1 := by
  simp_rw [stateCdf_cut, stateCdf_state]
  exact (step_product (M (n + 2)) (tn (n + 2)) (fun m hm => ⟨(tn_mem hm).1, (tn_mem hm).2.le⟩)
    _ _).1

theorem LCut_eq (n B : ℕ) :
    LCut n B = kappa ^ (2 * n + 4) *
      ((∫ t in (0 : ℝ)..1, stateCdf (Jp (Jp (muCut n B))) t *
          stateCdf (Jp (Jp (muState n))) t / t ^ 3) -
        ∫ t in (0 : ℝ)..1, stateCdf (muCut (n + 2) B) t *
          stateCdf (muState (n + 2)) t / t ^ 3) := by
  unfold LCut
  congr 1
  rw [← intervalIntegral.integral_sub (XY_int n B) (FcFm_int n B)]
  refine intervalIntegral.integral_congr fun t _ => ?_
  rw [Fnu_eq, Fm_eq]
  ring

theorem ECut_succ_succ (n B : ℕ) :
    ECut (n + 2) B = kappa ^ (2 * n + 4) *
      ∫ t in (0 : ℝ)..1, stateCdf (muCut (n + 2) B) t *
        stateCdf (muState (n + 2)) t / t ^ 3 := by
  unfold ECut
  have e : kappa ^ (2 * (n + 2)) = kappa ^ (2 * n + 4) := by ring_nf
  rw [e]

theorem ECut_add_LCut (n B : ℕ) :
    ECut (n + 2) B + LCut n B = kappa ^ (2 * n + 4) *
      ∫ t in (0 : ℝ)..1, stateCdf (Jp (Jp (muCut n B))) t *
        stateCdf (Jp (Jp (muState n))) t / t ^ 3 := by
  rw [ECut_succ_succ, LCut_eq]
  ring

/-- The strip bound: a product of functions in `[0, 1]`, the first vanishing below `1/4`. -/
theorem strip_bound {u v : ℝ → ℝ}
    (hint : IntervalIntegrable (fun t => u t * v t / t ^ 3) volume 0 1)
    (hu0 : ∀ t, t < 1 / 4 → u t = 0) (hu : ∀ t, 0 ≤ u t ∧ u t ≤ 1)
    (hv : ∀ t, 0 ≤ v t ∧ v t ≤ 1) :
    ∫ t in (0 : ℝ)..1, u t * v t / t ^ 3 ≤ 15 / 2 := by
  have hq : (0 : ℝ) < 1 / 4 := by norm_num
  have hcont : ContinuousOn (fun t : ℝ => (t ^ 3)⁻¹) (Set.Icc (1 / 4) 1) := by
    refine ContinuousOn.inv₀ (by fun_prop) fun t ht => ?_
    have : 0 < t := lt_of_lt_of_le hq ht.1
    positivity
  have hcutint : IntervalIntegrable (fun t : ℝ => if 1 / 4 ≤ t then (t ^ 3)⁻¹ else 0)
      volume 0 1 := by
    rw [intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one]
    exact integrableOn_cut hcont
  have h1 : ∫ t in (0 : ℝ)..1, u t * v t / t ^ 3 ≤
      ∫ t in (0 : ℝ)..1, (if 1 / 4 ≤ t then (t ^ 3)⁻¹ else 0) := by
    refine intervalIntegral.integral_mono_on zero_le_one hint hcutint fun t ht => ?_
    by_cases h : 1 / 4 ≤ t
    · simp only [h, ite_true]
      have h0 : 0 < t := lt_of_lt_of_le hq h
      rw [← one_div, div_le_div_iff_of_pos_right (by positivity)]
      have := hu t
      have := hv t
      nlinarith
    · simp only [h, ite_false]
      rw [hu0 t (not_le.mp h)]
      simp
  rw [integral_cut hq (by norm_num) hcont, integral_inv_cube hq] at h1
  norm_num at h1
  linarith

theorem LCut_nonneg (n B : ℕ) : 0 ≤ LCut n B := by
  unfold LCut
  refine mul_nonneg (pow_nonneg kappa_nonneg _) ?_
  refine intervalIntegral.integral_nonneg zero_le_one fun t ht => ?_
  have h0 : 0 ≤ t := ht.1
  have := Fnu_nonneg n B t
  have := stateCdf_nonneg (muState (n + 2)) t
  positivity

theorem LCut_le (n B : ℕ) : LCut n B ≤ 15 / 2 * kappa ^ (2 * n + 4) := by
  have hint : IntervalIntegrable (fun t => stateCdf (nuCut n B) t *
      stateCdf (muState (n + 2)) t / t ^ 3) volume 0 1 := by
    have h := (XY_int n B).sub (FcFm_int n B)
    convert h using 2 with t
    rw [Fnu_eq, Fm_eq]
    ring
  have h := strip_bound hint (fun t ht => stateCdf_nu_zero n B ht)
    (fun t => ⟨Fnu_nonneg n B t, Fnu_le_one n B t⟩)
    (fun t => ⟨stateCdf_nonneg _ t, by rw [Fm_eq]; exact Y_le_one n t⟩)
  unfold LCut
  have hk : 0 ≤ kappa ^ (2 * n + 4) := pow_nonneg kappa_nonneg _
  nlinarith

/-! The fair-packet bound on `g` -/

theorem cross_le_cut {u v F G : ℝ → ℝ}
    (hF : IntervalIntegrable (fun t => F t * G t / t ^ 3) volume 0 1)
    (huv : IntervalIntegrable (fun t => u t * v t / t ^ 3) volume 0 1)
    (hu : ∀ t, 0 ≤ u t ∧ u t ≤ 1) (hv : ∀ t, 0 ≤ v t ∧ v t ≤ 1)
    (hq : ∀ t, t ≤ 1 / 4 → u t ≤ 1 / 4 * F (4 * t) ∧ v t ≤ 1 / 4 * G (4 * t)) :
    ∫ t in (0 : ℝ)..1, u t * v t / t ^ 3 ≤ (∫ t in (0 : ℝ)..1, F t * G t / t ^ 3) + 15 / 2 := by
  have hq0 : (0 : ℝ) < 1 / 4 := by norm_num
  have hsub1 : Set.uIcc (0 : ℝ) (1 / 4) ⊆ Set.uIcc 0 1 := by
    rw [Set.uIcc_of_le (by norm_num), Set.uIcc_of_le (by norm_num)]
    exact Set.Icc_subset_Icc_right (by norm_num)
  have hsub2 : Set.uIcc (1 / 4 : ℝ) 1 ⊆ Set.uIcc 0 1 := by
    rw [Set.uIcc_of_le (by norm_num), Set.uIcc_of_le (by norm_num)]
    exact Set.Icc_subset_Icc_left (by norm_num)
  have h1 := huv.mono_set hsub1
  have h2 := huv.mono_set hsub2
  rw [← intervalIntegral.integral_add_adjacent_intervals h1 h2]
  have hphi := (hF.comp_mul_left (c := 4) enorm_ne_top enorm_ne_top).const_mul 4
  have e0 : (0 : ℝ) / 4 = 0 := by norm_num
  rw [e0] at hphi
  have hA : ∫ t in (0 : ℝ)..1 / 4, u t * v t / t ^ 3 ≤
      ∫ t in (0 : ℝ)..1 / 4, 4 * (F (4 * t) * G (4 * t) / (4 * t) ^ 3) := by
    refine intervalIntegral.integral_mono_on hq0.le h1 hphi fun t ht => ?_
    rcases eq_or_lt_of_le ht.1 with h0 | h0
    · subst h0; simp
    · obtain ⟨hb1, hb2⟩ := hq t ht.2
      have hu0 := (hu t).1
      have hv0 := (hv t).1
      have hsq : u t * v t ≤ (1 / 4 * F (4 * t)) * (1 / 4 * G (4 * t)) :=
        mul_le_mul hb1 hb2 hv0 (le_trans hu0 hb1)
      calc u t * v t / t ^ 3 ≤ (1 / 4 * F (4 * t)) * (1 / 4 * G (4 * t)) / t ^ 3 :=
            div_le_div_of_nonneg_right hsq (by positivity)
        _ = _ := by field_simp
  have hB : ∫ t in (1 / 4 : ℝ)..1, u t * v t / t ^ 3 ≤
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
  have hC : ∫ t in (0 : ℝ)..1 / 4, 4 * (F (4 * t) * G (4 * t) / (4 * t) ^ 3) =
      ∫ t in (0 : ℝ)..1, F t * G t / t ^ 3 := by
    rw [intervalIntegral.integral_const_mul,
      intervalIntegral.integral_comp_mul_left (fun t => F t * G t / t ^ 3)
        (by norm_num : (4 : ℝ) ≠ 0)]
    norm_num
    ring
  have hD : ∫ t in (1 / 4 : ℝ)..1, (t ^ 3)⁻¹ = 15 / 2 := by
    rw [integral_inv_cube hq0]; norm_num
  linarith

theorem Hc_le_quarter (n : ℕ) {c : ℕ → ℝ} (hc : ∀ m, 0 ≤ c m) {t : ℝ} (ht : t ≤ 1 / 4) :
    stepFn (Tset n) (fun q => phase (gz n q)) (cwc (fun _ => 1 / 2) c) t ≤
      1 / 4 * stepFn (M n) (tn n) c (4 * t) := by
  unfold stepFn Tset
  rw [Finset.sum_product, Finset.sum_product, Finset.mul_sum]
  refine Finset.sum_le_sum fun m hm => ?_
  have h := grand_sum_le (stateOf_fst_pos (pos_of_mem_M hm)) (stateOf_snd_odd n m) ht
  rw [phase_stateOf] at h
  have e : ∀ b1 b2 : Bool,
      (if phase (gz n ((m, b1), b2)) ≤ t then cwc (fun _ => 1 / 2) c ((m, b1), b2) else 0) =
        c m / 4 * (if phase (ch b2 (ch b1 (stateOf n m))) ≤ t then (1 : ℝ) else 0) := by
    intro b1 b2
    unfold cwc gz
    dsimp only
    split_ifs <;> ring
  simp_rw [e, ← Finset.mul_sum]
  have hm0 := hc m
  by_cases hh : tn n m ≤ 4 * t
  · simp only [hh, ite_true] at h ⊢
    nlinarith
  · simp only [hh, ite_false] at h ⊢
    nlinarith

theorem gCut_le (n B : ℕ) : gCut n B ≤ 15 / 2 * kappa ^ (2 * n + 4) := by
  have hrange : ∀ m ∈ M n, 0 < tn n m ∧ tn n m ≤ 1 := fun m hm =>
    ⟨(tn_mem hm).1, (tn_mem hm).2.le⟩
  have hHc : ∀ t, stateCdf (J (J (muCut n B))) t =
      stepFn (Tset n) (fun q => phase (gz n q)) (cwc (fun _ => 1 / 2) (cutW n B)) t :=
    fun t => stateCdf_JJ_cut n B t
  have hHf : ∀ t, stateCdf (J (J (muState n))) t =
      stepFn (Tset n) (fun q => phase (gz n q)) (cwc (fun _ => 1 / 2) (muWt n)) t :=
    fun t => stateCdf_JJ_full n t
  have hint : IntervalIntegrable (fun t => stateCdf (J (J (muCut n B))) t *
      stateCdf (J (J (muState n))) t / t ^ 3) volume 0 1 := by
    simp_rw [hHc, hHf]
    exact step_int n _ _
  have hFG : IntervalIntegrable (fun t => stateCdf (muCut n B) t * stateCdf (muState n) t / t ^ 3)
      volume 0 1 := by
    simp_rw [stateCdf_cut, stateCdf_state]
    exact (step_product (M n) (tn n) hrange _ _).1
  have hle : ∀ t, stateCdf (J (J (muCut n B))) t ≤ stateCdf (J (J (muState n))) t := by
    intro t
    rw [hHc, hHf]
    refine stepFn_mono _ _ _ _ (fun q _ => ?_) t
    unfold cwc
    have := cutW_le n B q.1.1
    have := cutW_nonneg n B q.1.1
    simp only
    nlinarith
  have hf1 : ∀ t, stateCdf (J (J (muState n))) t ≤ 1 := fun t => Hn_le_one n t
  have h := cross_le_cut hFG hint
    (fun t => ⟨stateCdf_nonneg _ t, le_trans (hle t) (hf1 t)⟩)
    (fun t => ⟨stateCdf_nonneg _ t, hf1 t⟩)
    (fun t ht => by
      refine ⟨?_, ?_⟩
      · rw [hHc, stateCdf_cut]; exact Hc_le_quarter n (cutW_nonneg n B) ht
      · rw [hHf, stateCdf_state]; exact Hc_le_quarter n (muWt_nonneg n) ht)
  unfold gCut ECut
  have hk : 0 ≤ kappa ^ (2 * n + 4) := pow_nonneg kappa_nonneg _
  have e2 : kappa ^ 4 * (kappa ^ (2 * n) * ∫ t in (0 : ℝ)..1,
      stateCdf (muCut n B) t * stateCdf (muState n) t / t ^ 3) =
      kappa ^ (2 * n + 4) * ∫ t in (0 : ℝ)..1,
        stateCdf (muCut n B) t * stateCdf (muState n) t / t ^ 3 := by ring
  rw [e2]
  have h3 := mul_le_mul_of_nonneg_left h hk
  refine le_trans (sub_le_sub_right h3 _) (le_of_eq ?_)
  ring

/-! The diagonal lower bound -/

theorem pairKer_nonneg {t u : ℝ} (ht : 0 < t) (ht1 : t ≤ 1) (hu1 : u ≤ 1) :
    0 ≤ pairKer t u := by
  unfold pairKer
  have h0 : 0 < max t u := lt_max_of_lt_left ht
  have h1 : max t u ≤ 1 := max_le ht1 hu1
  have h2 : 1 ≤ (max t u)⁻¹ := by
    rw [one_le_inv₀ h0]; exact h1
  nlinarith

theorem ECut_eq_sum (n B : ℕ) :
    ECut n B = kappa ^ (2 * n) * ∑ i ∈ M n, ∑ j ∈ M n,
      cutW n B i * muWt n j * pairKer (tn n i) (tn n j) := by
  have hrange : ∀ m ∈ M n, 0 < tn n m ∧ tn n m ≤ 1 := fun m hm =>
    ⟨(tn_mem hm).1, (tn_mem hm).2.le⟩
  unfold ECut
  congr 1
  simp_rw [stateCdf_cut, stateCdf_state]
  exact (step_product (M n) (tn n) hrange _ _).2

theorem muWt_le_one {n m : ℕ} (hm : m ∈ M n) : muWt n m ≤ 1 := by
  rw [← sum_muWt n]
  exact Finset.single_le_sum (f := muWt n) (fun i _ => muWt_nonneg n i) hm

theorem diag_term {n m : ℕ} (hm : m ∈ M n) :
    kappa ^ (2 * n) * (muWt n m * muWt n m * pairKer (tn n m) (tn n m)) =
      9 / 2 * energy m n ^ 2 - (kappa ^ n * muWt n m) ^ 2 / 2 := by
  have hk := kappa_mul_muWt n m
  have hθ := theta_pos (pos_of_mem_M hm) n
  have e := kernel_eq n m m
  unfold pairKer
  rw [e, max_self]
  have e2 : kappa ^ (2 * n) * (muWt n m * muWt n m *
      ((9 * (2 ^ n) ^ 2 / theta m n ^ 2 - 1) / 2)) =
      (kappa ^ n * muWt n m) ^ 2 * ((9 * (2 ^ n) ^ 2 / theta m n ^ 2 - 1) / 2) := by ring
  rw [e2, hk, energy_eq_wt_div]
  field_simp

theorem lower_bound {n B m : ℕ} (hm : m ∈ M n) (hmB : m ≤ B) :
    9 / 2 * energy m n ^ 2 - kappa ^ (2 * n) / 2 ≤ ECut n B := by
  have hrange : ∀ m ∈ M n, 0 < tn n m ∧ tn n m ≤ 1 := fun m hm =>
    ⟨(tn_mem hm).1, (tn_mem hm).2.le⟩
  rw [ECut_eq_sum]
  have hterm : ∀ i ∈ M n, ∀ j ∈ M n, 0 ≤ cutW n B i * muWt n j * pairKer (tn n i) (tn n j) := by
    intro i hi j hj
    have := cutW_nonneg n B i
    have := muWt_nonneg n j
    have := pairKer_nonneg (hrange i hi).1 (hrange i hi).2 (hrange j hj).2
    positivity
  have h1 : cutW n B m * muWt n m * pairKer (tn n m) (tn n m) ≤
      ∑ j ∈ M n, cutW n B m * muWt n j * pairKer (tn n m) (tn n j) :=
    Finset.single_le_sum (f := fun j => cutW n B m * muWt n j * pairKer (tn n m) (tn n j))
      (fun j hj => hterm m hm j hj) hm
  have h2 : ∑ j ∈ M n, cutW n B m * muWt n j * pairKer (tn n m) (tn n j) ≤
      ∑ i ∈ M n, ∑ j ∈ M n, cutW n B i * muWt n j * pairKer (tn n i) (tn n j) :=
    Finset.single_le_sum (f := fun i => ∑ j ∈ M n, cutW n B i * muWt n j *
        pairKer (tn n i) (tn n j))
      (fun i hi => Finset.sum_nonneg fun j hj => hterm i hi j hj) hm
  have hc : cutW n B m = muWt n m := by unfold cutW; simp [hmB]
  rw [hc] at h1 h2
  have hk : 0 ≤ kappa ^ (2 * n) := pow_nonneg kappa_nonneg _
  have h3 := mul_le_mul_of_nonneg_left (h1.trans h2) hk
  rw [diag_term hm] at h3
  have h4 : (kappa ^ n * muWt n m) ^ 2 ≤ kappa ^ (2 * n) := by
    have := muWt_nonneg n m
    have := muWt_le_one hm
    have hkn : 0 ≤ kappa ^ n := pow_nonneg kappa_nonneg _
    have : kappa ^ n * muWt n m ≤ kappa ^ n := by nlinarith
    calc (kappa ^ n * muWt n m) ^ 2 ≤ (kappa ^ n) ^ 2 := by
          exact pow_le_pow_left₀ (by positivity) this 2
      _ = kappa ^ (2 * n) := by ring
  linarith

/-! The row sums -/

theorem sum_Tset (n : ℕ) (f : (ℕ × Bool) × Bool → ℝ) :
    ∑ q ∈ Tset n, f q = ∑ i ∈ M n, ∑ v : Bool × Bool, f ((i, v.1), v.2) := by
  unfold Tset
  rw [Finset.sum_product, Finset.sum_product]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Fintype.sum_prod_type]

theorem childPhase_eq (n i : ℕ) (v : Bool × Bool) :
    childPhase n i v = phase (gz n ((i, v.1), v.2)) := by
  unfold childPhase childState gz
  rw [step_eq]

theorem alphaW_eq (n i : ℕ) (v : Bool × Bool) :
    alphaW n i v = kappa ^ (n + 2) * cwc wP (muWt n) ((i, v.1), v.2) := by
  have := cc_pos
  obtain ⟨b1, b2⟩ := v
  unfold alphaW cwc
  cases b1 <;> cases b2 <;> simp [oddLetters, wP] <;> field_simp

theorem betaW_eq (n i : ℕ) (v : Bool × Bool) :
    betaW n i v = kappa ^ (n + 2) * cwc (fun _ => 1 / 2) (muWt n) ((i, v.1), v.2) := by
  unfold betaW cwc
  ring

theorem cwc_cut (w : Bool → ℝ) (n B : ℕ) (q : (ℕ × Bool) × Bool) :
    cwc w (cutW n B) q = if q.1.1 ≤ B then cwc w (muWt n) q else 0 := by
  unfold cwc cutW
  split_ifs <;> ring

theorem cross_rows (n B : ℕ) (w : Bool → ℝ) (z : ℕ → Bool × Bool → ℝ)
    (hz : ∀ i v, z i v = kappa ^ (n + 2) * cwc w (muWt n) ((i, v.1), v.2)) :
    kappa ^ (2 * n + 4) * ∫ t in (0 : ℝ)..1,
      stepFn (Tset n) (fun q => phase (gz n q)) (cwc w (cutW n B)) t *
        stepFn (Tset n) (fun q => phase (gz n q)) (cwc w (muWt n)) t / t ^ 3 =
      ∑ i ∈ (M n).filter (fun m => m ≤ B), ∑ v : Bool × Bool,
        z i v * Uf n z (childPhase n i v) := by
  rw [(step_product (Tset n) _ (fun q hq => ⟨(gz_phase_mem hq).1, (gz_phase_mem hq).2.le⟩)
    _ _).2]
  rw [Finset.mul_sum, Finset.sum_filter]
  simp only [sum_Tset]
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases hiB : i ≤ B
  · simp only [hiB, ite_true]
    refine Finset.sum_congr rfl fun v _ => ?_
    unfold Uf
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun u _ => ?_
    simp only [cwc_cut, hiB, ite_true]
    rw [hz i v, hz j u, childPhase_eq, childPhase_eq]
    unfold pairKer
    ring
  · simp [cwc_cut, hiB]

/-! The exact identity -/

theorem rows_alpha (n B : ℕ) :
    kappa ^ (2 * n + 4) * ∫ t in (0 : ℝ)..1, stateCdf (Jp (Jp (muCut n B))) t *
        stateCdf (Jp (Jp (muState n))) t / t ^ 3 =
      ∑ i ∈ (M n).filter (fun m => m ≤ B), ∑ v : Bool × Bool,
        alphaW n i v * Uf n (alphaW n) (childPhase n i v) := by
  rw [← cross_rows n B wP (alphaW n) (alphaW_eq n)]
  simp_rw [stateCdf_JpJp_cut, stateCdf_JpJp_full]

theorem rows_beta (n B : ℕ) :
    kappa ^ (2 * n + 4) * ∫ t in (0 : ℝ)..1, stateCdf (J (J (muCut n B))) t *
        stateCdf (J (J (muState n))) t / t ^ 3 =
      ∑ i ∈ (M n).filter (fun m => m ≤ B), ∑ v : Bool × Bool,
        betaW n i v * Uf n (betaW n) (childPhase n i v) := by
  rw [← cross_rows n B (fun _ => 1 / 2) (betaW n) (betaW_eq n)]
  simp_rw [stateCdf_JJ_cut, stateCdf_JJ_full]

theorem EnRow_sum (n B : ℕ) :
    ∑ i ∈ (M n).filter (fun m => m ≤ B), EnRow n i = ECut n B := by
  rw [ECut_eq_sum, Finset.sum_filter, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold EnRow cutW
  split_ifs
  · rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  · simp

theorem RCut_eq (n B : ℕ) :
    RCut n B =
      (kappa ^ (2 * n + 4) * ∫ t in (0 : ℝ)..1, stateCdf (Jp (Jp (muCut n B))) t *
          stateCdf (Jp (Jp (muState n))) t / t ^ 3) -
        (kappa ^ (2 * n + 4) * ∫ t in (0 : ℝ)..1, stateCdf (J (J (muCut n B))) t *
          stateCdf (J (J (muState n))) t / t ^ 3) -
      (1 - kappa ^ 4) * ECut n B := by
  rw [rows_alpha, rows_beta, ← EnRow_sum]
  unfold RCut RRow GamRow
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum]
  simp_rw [Finset.sum_sub_distrib]

theorem identity (n B : ℕ) :
    ECut (n + 2) B - ECut n B = RCut n B + gCut n B - LCut n B := by
  have h1 := ECut_add_LCut n B
  rw [RCut_eq]
  unfold gCut
  linarith

theorem claim : statement := by
  intro B _ n
  exact ⟨muCut_add_nuCut n B, identity n B, gCut_le n B, LCut_nonneg n B, LCut_le n B,
    fun m hm hmB => lower_bound hm hmB⟩

end Collatz.L10432
