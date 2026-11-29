/-
Collatz/ModelsComputation/L12437_InversePriceMeasure/Proof.lean -- proof of
claim L12437.

Wiki claim: wiki/theory/models_computation/source_elimination/L12437_inverse_price_measure
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Admission cylinders: `admits W` is the set of `H` admitting `W`;
  admission composes along concatenation (`run_append`), so
  `admits (V ++ U) ⊆ admits V`.
* Cylinder shape: `admits W` lies in one residue class modulo
  `3 ^ (W.count O)` (`exists_cylinder`), by dividing out the unit 2.
* Haar mass of a residue class: the `3 ^ b` classes modulo `3 ^ b` are
  translates of one another and partition `ℤ_[3]`, so each has measure
  `3 ^ (-b)` (`measure_residueClass`), hence
  `μ (admits W) ≤ 3 ^ (-b)` (`measure_admits_le`).
* Weight conservation: the truncated first-hitting tree `T K n V`
  (stop at the first word with `2^l/3^b < 1/K`) satisfies
  `μ (T K n V) ≤ 3^b/(4^l K^2)` by induction on the depth, since the two
  children carry weights `1/4` and `3/4` of the parent
  (`measure_T_le`).
* Every admitted hitting word is hit at some depth, the truncations
  increase, and monotone continuity of `μ` finishes (`T_mono`,
  `subset_iUnion_T`, `claim`).
-/
import Collatz.ModelsComputation.L12437_InversePriceMeasure.Statement

open MeasureTheory

namespace Collatz.L12437

open Classical

/-- The set of `H` admitting the word `W`. -/
def admits (W : List Letter) : Set ℤ_[3] :=
  {H | ∃ H', Run W H H'}

lemma run_cons_iff {a : Letter} {W : List Letter} {H H'' : ℤ_[3]} :
    Run (a :: W) H H'' ↔ ∃ H', Step a H H' ∧ Run W H' H'' := by
  constructor
  · intro h
    cases h with
    | cons _ _ _ H' _ hs hr => exact ⟨H', hs, hr⟩
  · rintro ⟨H', hs, hr⟩
    exact Run.cons a W H H' H'' hs hr

lemma run_append {V U : List Letter} {H H'' : ℤ_[3]} :
    Run (V ++ U) H H'' ↔ ∃ H', Run V H H' ∧ Run U H' H'' := by
  induction V generalizing H with
  | nil =>
    constructor
    · intro h
      exact ⟨H, Run.nil H, by simpa using h⟩
    · rintro ⟨H', hr, hu⟩
      cases hr
      simpa using hu
  | cons a V ih =>
    rw [List.cons_append, run_cons_iff]
    constructor
    · rintro ⟨H₁, hs, hr⟩
      obtain ⟨H', h1, h2⟩ := ih.1 hr
      exact ⟨H', Run.cons a V H H₁ H' hs h1, h2⟩
    · rintro ⟨H', hr, hu⟩
      obtain ⟨H₁, hs, hr'⟩ := run_cons_iff.1 hr
      exact ⟨H₁, hs, ih.2 ⟨H', hr', hu⟩⟩

lemma admits_append_subset (V U : List Letter) : admits (V ++ U) ⊆ admits V := by
  rintro H ⟨H'', h⟩
  obtain ⟨H', h1, -⟩ := run_append.1 h
  exact ⟨H', h1⟩

lemma exists_half : ∃ u : ℤ_[3], 2 * u = 1 := by
  have h2 : IsUnit (2 : ℤ_[3]) := by
    rw [PadicInt.isUnit_iff]
    have := (PadicInt.norm_natCast_eq_one_iff (p := 3) (n := 2)).2 (by decide)
    simpa using this
  obtain ⟨v, hv⟩ := h2
  exact ⟨↑v⁻¹, by rw [← hv]; simp⟩

lemma exists_cylinder (W : List Letter) :
    ∃ c : ℤ_[3], ∀ H ∈ admits W, (3 : ℤ_[3]) ^ (W.count Letter.O) ∣ H - c := by
  obtain ⟨u, hu⟩ := exists_half
  induction W with
  | nil =>
    exact ⟨0, fun H _ => by simp⟩
  | cons a W ih =>
    obtain ⟨c', hc'⟩ := ih
    cases a with
    | E =>
      refine ⟨u * (c' + 1), ?_⟩
      rintro H ⟨H'', h⟩
      obtain ⟨H', hs, hr⟩ := run_cons_iff.1 h
      have h1 := hc' H' ⟨H'', hr⟩
      have hs' : H' = 2 * H - 1 := hs
      have : H - u * (c' + 1) = u * (H' - c') := by
        rw [hs']
        linear_combination (-H) * hu
      rw [this, List.count_cons_of_ne (by simp)]
      exact Dvd.dvd.mul_left h1 u
    | O =>
      refine ⟨3 * u * c', ?_⟩
      rintro H ⟨H'', h⟩
      obtain ⟨H', hs, hr⟩ := run_cons_iff.1 h
      obtain ⟨k, hk, hk'⟩ := hs
      have h1 := hc' H' ⟨H'', hr⟩
      have : H - 3 * u * c' = 3 * (u * (H' - c')) := by
        rw [hk, hk']
        linear_combination (-3 * k) * hu
      rw [this, List.count_cons_self, pow_succ, mul_comm]
      exact mul_dvd_mul_left 3 (Dvd.dvd.mul_left h1 u)

/-- The residue class of `c` modulo `3 ^ b`. -/
def residueClass (b : ℕ) (c : ℤ_[3]) : Set ℤ_[3] :=
  {H | (3 : ℤ_[3]) ^ b ∣ H - c}

lemma mem_residueClass_iff (b : ℕ) (c H : ℤ_[3]) :
    H ∈ residueClass b c ↔ PadicInt.toZModPow b H = PadicInt.toZModPow b c := by
  have := PadicInt.ker_toZModPow (p := 3) b
  rw [← sub_eq_zero, ← map_sub, ← RingHom.mem_ker, this, Ideal.mem_span_singleton]
  simp [residueClass]

lemma isClosed_residueClass (b : ℕ) (c : ℤ_[3]) : IsClosed (residueClass b c) := by
  have : residueClass b c = (fun H : ℤ_[3] => ‖H - c‖) ⁻¹' Set.Iic ((3 : ℝ) ^ (-(b : ℤ))) := by
    ext H
    simp only [residueClass, Set.mem_ofPred_eq, Set.mem_preimage, Set.mem_Iic]
    have := PadicInt.norm_le_pow_iff_mem_span_pow (p := 3) (H - c) b
    rw [Ideal.mem_span_singleton] at this
    simpa using this.symm
  rw [this]
  exact isClosed_Iic.preimage (by fun_prop)

lemma measure_residueClass (m : MeasurableSpace ℤ_[3]) [BorelSpace ℤ_[3]]
    (μ : Measure ℤ_[3]) [μ.IsAddHaarMeasure] [IsProbabilityMeasure μ] (b : ℕ) (c : ℤ_[3]) :
    μ (residueClass b c) = ((3 ^ b : ℕ) : ENNReal)⁻¹ := by
  have hc : ∀ c : ℤ_[3], μ (residueClass b c) = μ (residueClass b 0) := by
    intro c
    have : residueClass b c = (fun H => H + (-c)) ⁻¹' residueClass b 0 := by
      ext H
      simp [residueClass, sub_eq_add_neg]
    rw [this, measure_preimage_add_right]
  have : NeZero (3 ^ b) := ⟨by positivity⟩
  have hunion : (⋃ r : ZMod (3 ^ b), residueClass b ((r.val : ℕ) : ℤ_[3])) = Set.univ := by
    apply Set.eq_univ_of_forall
    intro H
    refine Set.mem_iUnion.2 ⟨PadicInt.toZModPow b H, ?_⟩
    rw [mem_residueClass_iff]
    simp
  have hdisj : Pairwise (Function.onFun Disjoint
      (fun r : ZMod (3 ^ b) => residueClass b ((r.val : ℕ) : ℤ_[3]))) := by
    intro r s hrs
    rw [Function.onFun, Set.disjoint_left]
    intro H h1 h2
    rw [mem_residueClass_iff] at h1 h2
    apply hrs
    have := h1.symm.trans h2
    simpa using this
  have hsum : μ Set.univ = ∑ r : ZMod (3 ^ b), μ (residueClass b 0) := by
    rw [← hunion, measure_iUnion hdisj (fun r => (isClosed_residueClass b _).measurableSet),
      tsum_fintype]
    exact Finset.sum_congr rfl (fun r _ => hc _)
  rw [measure_univ, Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul] at hsum
  rw [hc c]
  exact ENNReal.eq_inv_of_mul_eq_one_left (by rw [mul_comm]; exact hsum.symm)

lemma measure_admits_le (m : MeasurableSpace ℤ_[3]) [BorelSpace ℤ_[3]]
    (μ : Measure ℤ_[3]) [μ.IsAddHaarMeasure] [IsProbabilityMeasure μ] (W : List Letter) :
    μ (admits W) ≤ ENNReal.ofReal (((3 : ℝ) ^ (W.count Letter.O))⁻¹) := by
  obtain ⟨c, hc⟩ := exists_cylinder W
  calc μ (admits W) ≤ μ (residueClass (W.count Letter.O) c) := measure_mono hc
    _ = ENNReal.ofReal (((3 : ℝ) ^ (W.count Letter.O))⁻¹) := by
      rw [measure_residueClass m μ]
      rw [ENNReal.ofReal_inv_of_pos (by positivity)]
      simp [ENNReal.ofReal_pow]

/-- The stopping condition `2^l/3^b < 1/K` on a word. -/
def Hit (K : ℝ) (V : List Letter) : Prop :=
  (2 : ℝ) ^ V.length / 3 ^ (V.count Letter.O) < 1 / K

/-- The truncated first-hitting tree below `V`: the admission cylinder of
the first hit on each branch, searching `n` further letters. -/
noncomputable def T (K : ℝ) : ℕ → List Letter → Set ℤ_[3]
  | 0, V => if Hit K V then admits V else ∅
  | n + 1, V =>
    if Hit K V then admits V else T K n (V ++ [Letter.E]) ∪ T K n (V ++ [Letter.O])

/-- The weight `3^b/(4^l K^2)` of a word. -/
noncomputable def weight (K : ℝ) (V : List Letter) : ℝ :=
  (3 : ℝ) ^ (V.count Letter.O) / (4 ^ V.length * K ^ 2)

lemma weight_children (K : ℝ) (V : List Letter) :
    weight K (V ++ [Letter.E]) + weight K (V ++ [Letter.O]) = weight K V := by
  simp only [weight, List.length_append, List.count_append, List.length_singleton]
  simp [pow_succ]
  ring

lemma weight_nonneg (K : ℝ) (V : List Letter) : 0 ≤ weight K V := by
  unfold weight
  positivity

lemma measure_T_le (m : MeasurableSpace ℤ_[3]) [BorelSpace ℤ_[3]]
    (μ : Measure ℤ_[3]) [μ.IsAddHaarMeasure] [IsProbabilityMeasure μ] (K : ℝ) (hK : 0 < K) :
    ∀ (n : ℕ) (V : List Letter), μ (T K n V) ≤ ENNReal.ofReal (weight K V) := by
  have hhit : ∀ V, Hit K V → μ (admits V) ≤ ENNReal.ofReal (weight K V) := by
    intro V hV
    refine (measure_admits_le m μ V).trans (ENNReal.ofReal_le_ofReal ?_)
    unfold Hit at hV
    unfold weight
    rw [div_lt_div_iff₀ (by positivity) hK] at hV
    have h3 : (0 : ℝ) < 3 ^ (V.count Letter.O) := by positivity
    have h4 : (K * 2 ^ V.length) ^ 2 < (3 ^ (V.count Letter.O)) ^ 2 := by
      have : 0 < K * 2 ^ V.length := by positivity
      nlinarith
    rw [inv_eq_one_div, div_le_div_iff₀ h3 (by positivity)]
    have : (K * 2 ^ V.length) ^ 2 = K ^ 2 * 4 ^ V.length := by
      rw [mul_pow, ← pow_mul, mul_comm V.length 2, pow_mul]; norm_num
    nlinarith [pow_pos hK 2]
  intro n
  induction n with
  | zero =>
    intro V
    by_cases h : Hit K V
    · simp only [T, h, ↓reduceIte]
      exact hhit V h
    · simp [T, h]
  | succ n ih =>
    intro V
    by_cases h : Hit K V
    · simp only [T, h, ↓reduceIte]
      exact hhit V h
    · simp only [T, h, ↓reduceIte]
      calc μ (T K n (V ++ [Letter.E]) ∪ T K n (V ++ [Letter.O]))
          ≤ μ (T K n (V ++ [Letter.E])) + μ (T K n (V ++ [Letter.O])) := measure_union_le _ _
        _ ≤ ENNReal.ofReal (weight K (V ++ [Letter.E])) +
              ENNReal.ofReal (weight K (V ++ [Letter.O])) := add_le_add (ih _) (ih _)
        _ = ENNReal.ofReal (weight K V) := by
          rw [← ENNReal.ofReal_add (weight_nonneg _ _) (weight_nonneg _ _), weight_children]

lemma T_succ_subset (K : ℝ) : ∀ (n : ℕ) (V : List Letter), T K n V ⊆ T K (n + 1) V := by
  intro n
  induction n with
  | zero =>
    intro V
    by_cases h : Hit K V
    · simp [T, h]
    · simp only [T, h, ↓reduceIte]
      exact Set.empty_subset _
  | succ n ih =>
    intro V
    by_cases h : Hit K V
    · simp [T, h]
    · simp only [T, h, ↓reduceIte]
      exact Set.union_subset_union (ih _) (ih _)

lemma T_mono (K : ℝ) (V : List Letter) : Monotone (fun n => T K n V) :=
  monotone_nat_of_le_succ (fun n => T_succ_subset K n V)

lemma mem_T_of_run (K : ℝ) : ∀ (U V : List Letter) (H : ℤ_[3]),
    Hit K (V ++ U) → H ∈ admits (V ++ U) → H ∈ T K U.length V := by
  intro U
  induction U with
  | nil =>
    intro V H hh hH
    simp only [List.append_nil] at hh hH
    simp [T, hh, hH]
  | cons a U ih =>
    intro V H hh hH
    have hmem : H ∈ T K U.length (V ++ [a]) := ih (V ++ [a]) H (by simpa using hh) (by simpa using hH)
    by_cases h : Hit K V
    · simp only [List.length_cons, T, h, ↓reduceIte]
      exact admits_append_subset V _ hH
    · simp only [List.length_cons, T, h, ↓reduceIte]
      cases a
      · exact Or.inl hmem
      · exact Or.inr hmem

theorem claim : statement := by
  intro m _ μ _ _ K hK
  have hK0 : 0 < K := by linarith
  have hsub : {H : ℤ_[3] | ∃ W : List Letter,
      (2 : ℝ) ^ W.length / 3 ^ (W.count Letter.O) < 1 / K ∧ ∃ H' : ℤ_[3], Run W H H'} ⊆
      ⋃ n, T K n [] := by
    rintro H ⟨W, hW, H', hr⟩
    refine Set.mem_iUnion.2 ⟨W.length, ?_⟩
    have := mem_T_of_run K W [] H (by simpa [Hit] using hW) (by simpa [admits] using ⟨H', hr⟩)
    simpa using this
  calc _ ≤ μ (⋃ n, T K n []) := measure_mono hsub
    _ = ⨆ n, μ (T K n []) := (T_mono K []).measure_iUnion
    _ ≤ ENNReal.ofReal (weight K []) := iSup_le fun n => measure_T_le m μ K hK0 n []
    _ = ENNReal.ofReal ((K ^ 2)⁻¹) := by simp [weight]

end Collatz.L12437
