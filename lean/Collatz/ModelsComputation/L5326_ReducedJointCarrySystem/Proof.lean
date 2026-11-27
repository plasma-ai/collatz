/-
Collatz/ModelsComputation/L5326_ReducedJointCarrySystem/Proof.lean -- proof of
claim L5326.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system
(see Statement.lean for the statement transcription; the card's `_index.md`
carries the prose proof this module renders).

Proof route:

* Reduced consumer: a weak value is non-increasing along the shortcut map
  away from the cycle `1, 2`, and properness makes its sublevel set finite,
  so the orbit stays in that set or in `{1, 2}`; conversely the running
  maximum of an orbit is a proper weak value, since the orbit of `2m` (of
  `2m+1`) contains the orbit of `m` (of `3m+2`) as a tail.
* Joint representation: the digit recursions of `abMat` / `rowState`, then
  `J(2m)`, `J(2m+1)` by expanding `3(2m+x)+c`; the two differences are the
  displayed functionals; the invariant set reaches every `J(m)` by strong
  induction on the binary expansion, and the functionals are the two
  differences.
* Quadratic lift: the monomials `z_i z_j` (`i ≤ j`) satisfy the same digit
  recursions under explicit lifted matrices `F₂`, `T₂`, by splitting the full
  double sum over pairs into its ordered and strictly reversed halves
  (`sum_pairs_eq`); the index count is a triangular sum.
-/
import Collatz.ModelsComputation.L5326_ReducedJointCarrySystem.Statement

namespace Collatz.L5326

open Matrix Filter

/-! The reduced consumer -/

theorem collatzT_two_mul (m : ℕ) : collatzT (2 * m) = m := by
  unfold collatzT
  split_ifs <;> omega

theorem collatzT_two_mul_add_one (m : ℕ) : collatzT (2 * m + 1) = 3 * m + 2 := by
  unfold collatzT
  split_ifs <;> omega

theorem collatzT_pos {a : ℕ} (h : 1 ≤ a) : 1 ≤ collatzT a := by
  unfold collatzT
  split_ifs <;> omega

theorem IsWeak.collatzT_le {W : ℕ → ℝ} (hW : IsWeak W) {a : ℕ} (ha : 2 ≤ a) :
    W (collatzT a) ≤ W a := by
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' a
  · rw [collatzT_two_mul]
    exact (hW m (by omega)).1
  · rw [collatzT_two_mul_add_one]
    exact (hW m (by omega)).2

theorem orbit_bounded_of_weak {W : ℕ → ℝ} (hp : Tendsto W atTop atTop) (hW : IsWeak W)
    {n : ℕ} (hn : 1 ≤ n) : ∃ B : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ B := by
  obtain ⟨N, hN⟩ := (hp.eventually_gt_atTop (W n)).exists_forall_of_atTop
  have key : ∀ k : ℕ, 1 ≤ collatzT^[k] n ∧ (collatzT^[k] n ≤ 2 ∨ W (collatzT^[k] n) ≤ W n) := by
    intro k
    induction k with
    | zero => exact ⟨hn, Or.inr le_rfl⟩
    | succ k ih =>
      obtain ⟨h1, h2⟩ := ih
      rw [Function.iterate_succ_apply']
      refine ⟨collatzT_pos h1, ?_⟩
      generalize collatzT^[k] n = x at h1 h2
      by_cases h : x ≤ 2
      · left
        unfold collatzT
        split_ifs <;> omega
      · right
        have h3 : 2 ≤ x := by omega
        have h4 : W x ≤ W n := by
          rcases h2 with h2 | h2
          · omega
          · exact h2
        exact (hW.collatzT_le h3).trans h4
  refine ⟨max N 2, fun k => ?_⟩
  obtain ⟨_, h2 | h2⟩ := key k
  · exact h2.trans (le_max_right _ _)
  · refine le_max_of_le_left ?_
    by_contra hc
    have := hN (collatzT^[k] n) (by omega)
    linarith

theorem exists_weak_of_bounded (h : AllOrbitsBounded) :
    ∃ W : ℕ → ℝ, Tendsto W atTop atTop ∧ IsWeak W := by
  have hb : ∀ n : ℕ, 1 ≤ n → BddAbove (Set.range fun k : ℕ => (collatzT^[k] n : ℝ)) := by
    intro n hn
    obtain ⟨B, hB⟩ := h n hn
    exact ⟨B, by rintro _ ⟨k, rfl⟩; show (collatzT^[k] n : ℝ) ≤ B; exact_mod_cast hB k⟩
  have hle : ∀ n : ℕ, 1 ≤ n → ∀ k : ℕ,
      (collatzT^[k] n : ℝ) ≤ ⨆ j : ℕ, (collatzT^[j] n : ℝ) := fun n hn k =>
    le_ciSup (hb n hn) k
  refine ⟨fun n => ⨆ j : ℕ, (collatzT^[j] n : ℝ), ?_, ?_⟩
  · refine tendsto_atTop_mono' atTop ?_ tendsto_natCast_atTop_atTop
    filter_upwards [eventually_ge_atTop 1] with n hn
    simpa using hle n hn 0
  · intro m hm
    refine ⟨ciSup_le fun k => ?_, ciSup_le fun k => ?_⟩
    · have := hle (2 * m) (by omega) (k + 1)
      rwa [Function.iterate_succ_apply, collatzT_two_mul] at this
    · have := hle (2 * m + 1) (by omega) (k + 1)
      rwa [Function.iterate_succ_apply, collatzT_two_mul_add_one] at this

theorem reducedConsumer : ReducedConsumer :=
  ⟨fun _ hp hW _ hn => orbit_bounded_of_weak hp hW hn, exists_weak_of_bounded⟩

/-! The joint representation -/

section Joint

variable {ι : Type} [Fintype ι] [DecidableEq ι]

theorem abMat_one (F T : Matrix ι ι ℝ) : abMat F T 1 = 1 := by
  rw [abMat]
  simp

theorem abMat_two_mul (F T : Matrix ι ι ℝ) {m : ℕ} (hm : 1 ≤ m) :
    abMat F T (2 * m) = abMat F T m * F := by
  rw [abMat]
  have h1 : ¬ 2 * m ≤ 1 := by omega
  have h2 : 2 * m / 2 = m := by omega
  simp [h1, h2]

theorem abMat_two_mul_add_one (F T : Matrix ι ι ℝ) {m : ℕ} (hm : 1 ≤ m) :
    abMat F T (2 * m + 1) = abMat F T m * T := by
  rw [abMat]
  have h1 : ¬ 2 * m + 1 ≤ 1 := by omega
  have h2 : (2 * m + 1) / 2 = m := by omega
  simp [h1, h2]

theorem rowState_one (α : ι → ℝ) (F T : Matrix ι ι ℝ) : rowState α F T 1 = α := by
  simp [rowState, abMat_one]

theorem rowState_two_mul (α : ι → ℝ) (F T : Matrix ι ι ℝ) {m : ℕ} (hm : 1 ≤ m) :
    rowState α F T (2 * m) = rowState α F T m ᵥ* F := by
  simp [rowState, abMat_two_mul F T hm, Matrix.vecMul_vecMul]

theorem rowState_two_mul_add_one (α : ι → ℝ) (F T : Matrix ι ι ℝ) {m : ℕ} (hm : 1 ≤ m) :
    rowState α F T (2 * m + 1) = rowState α F T m ᵥ* T := by
  simp [rowState, abMat_two_mul_add_one F T hm, Matrix.vecMul_vecMul]

theorem jointState_one (α : ι → ℝ) (F T : Matrix ι ι ℝ) :
    jointState α F T 1 = ![α, α ᵥ* T, (α ᵥ* F) ᵥ* F, (α ᵥ* F) ᵥ* T] := by
  have h2 : rowState α F T 2 = α ᵥ* F := by
    simpa [rowState_one] using rowState_two_mul α F T (m := 1) le_rfl
  have h3 : rowState α F T 3 = α ᵥ* T := by
    simpa [rowState_one] using rowState_two_mul_add_one α F T (m := 1) le_rfl
  have h4 : rowState α F T 4 = (α ᵥ* F) ᵥ* F := by
    simpa [h2] using rowState_two_mul α F T (m := 2) (by omega)
  have h5 : rowState α F T 5 = (α ᵥ* F) ᵥ* T := by
    simpa [h2] using rowState_two_mul_add_one α F T (m := 2) (by omega)
  simp only [jointState, rowState_one, Nat.reduceMul, Nat.reduceAdd, h3, h4, h5]

theorem jointState_two_mul (α : ι → ℝ) (F T : Matrix ι ι ℝ) {m : ℕ} (hm : 1 ≤ m) :
    jointState α F T (2 * m) = jointMap0 F T (jointState α F T m) := by
  have e1 : rowState α F T (3 * (2 * m)) = rowState α F T (3 * m) ᵥ* F := by
    rw [show 3 * (2 * m) = 2 * (3 * m) by ring]
    exact rowState_two_mul α F T (by omega)
  have e2 : rowState α F T (3 * (2 * m) + 1) = rowState α F T (3 * m) ᵥ* T := by
    rw [show 3 * (2 * m) + 1 = 2 * (3 * m) + 1 by ring]
    exact rowState_two_mul_add_one α F T (by omega)
  have e3 : rowState α F T (3 * (2 * m) + 2) = rowState α F T (3 * m + 1) ᵥ* F := by
    rw [show 3 * (2 * m) + 2 = 2 * (3 * m + 1) by ring]
    exact rowState_two_mul α F T (by omega)
  simp [jointState, jointMap0, rowState_two_mul α F T hm, e1, e2, e3]

theorem jointState_two_mul_add_one (α : ι → ℝ) (F T : Matrix ι ι ℝ) {m : ℕ} (hm : 1 ≤ m) :
    jointState α F T (2 * m + 1) = jointMap1 F T (jointState α F T m) := by
  have e1 : rowState α F T (3 * (2 * m + 1)) = rowState α F T (3 * m + 1) ᵥ* T := by
    rw [show 3 * (2 * m + 1) = 2 * (3 * m + 1) + 1 by ring]
    exact rowState_two_mul_add_one α F T (by omega)
  have e2 : rowState α F T (3 * (2 * m + 1) + 1) = rowState α F T (3 * m + 2) ᵥ* F := by
    rw [show 3 * (2 * m + 1) + 1 = 2 * (3 * m + 2) by ring]
    exact rowState_two_mul α F T (by omega)
  have e3 : rowState α F T (3 * (2 * m + 1) + 2) = rowState α F T (3 * m + 2) ᵥ* T := by
    rw [show 3 * (2 * m + 1) + 2 = 2 * (3 * m + 2) + 1 by ring]
    exact rowState_two_mul_add_one α F T (by omega)
  simp [jointState, jointMap1, rowState_two_mul_add_one α F T hm, e1, e2, e3]

theorem rowSeries_two_mul_sub (α β : ι → ℝ) (F T : Matrix ι ι ℝ) {m : ℕ} (hm : 1 ≤ m) :
    rowSeries α β F T (2 * m) - rowSeries α β F T m = jointE F β (jointState α F T m) := by
  simp [rowSeries, jointE, jointState, rowState_two_mul α F T hm, Matrix.vecMul_sub,
    sub_dotProduct]

theorem rowSeries_two_mul_add_one_sub (α β : ι → ℝ) (F T : Matrix ι ι ℝ) {m : ℕ}
    (hm : 1 ≤ m) :
    rowSeries α β F T (2 * m + 1) - rowSeries α β F T (3 * m + 2)
      = jointO T β (jointState α F T m) := by
  simp [rowSeries, jointO, jointState, rowState_two_mul_add_one α F T hm]

theorem isLinearMap_jointE (F : Matrix ι ι ℝ) (β : ι → ℝ) : IsLinearMap ℝ (jointE F β) := by
  refine ⟨fun x y => ?_, fun c x => ?_⟩
  · simp [jointE, Matrix.add_vecMul, add_dotProduct]
  · simp [jointE, Matrix.smul_vecMul, smul_dotProduct]

omit [DecidableEq ι] in
theorem isLinearMap_jointO (T : Matrix ι ι ℝ) (β : ι → ℝ) : IsLinearMap ℝ (jointO T β) := by
  refine ⟨fun x y => ?_, fun c x => ?_⟩
  · simp [jointO, Matrix.add_vecMul, add_dotProduct]
    ring
  · simp [jointO, Matrix.smul_vecMul, smul_dotProduct]
    ring

omit [DecidableEq ι] in
theorem isLinearMap_jointMap0 (F T : Matrix ι ι ℝ) : IsLinearMap ℝ (jointMap0 F T) := by
  refine ⟨fun x y => ?_, fun c x => ?_⟩
  · ext i j
    fin_cases i <;> simp [jointMap0, Matrix.add_vecMul]
  · ext i j
    fin_cases i <;> simp [jointMap0, Matrix.smul_vecMul]

omit [DecidableEq ι] in
theorem isLinearMap_jointMap1 (F T : Matrix ι ι ℝ) : IsLinearMap ℝ (jointMap1 F T) := by
  refine ⟨fun x y => ?_, fun c x => ?_⟩
  · ext i j
    fin_cases i <;> simp [jointMap1, Matrix.add_vecMul]
  · ext i j
    fin_cases i <;> simp [jointMap1, Matrix.smul_vecMul]

omit [DecidableEq ι] in
theorem finrank_jointSpace : Module.finrank ℝ (JointSpace ι) = 4 * Fintype.card ι := by
  simp [Module.finrank_pi_fintype]

theorem jointState_mem {α : ι → ℝ} {F T : Matrix ι ι ℝ} {C : Set (JointSpace ι)}
    (h1 : jointState α F T 1 ∈ C) (hC : ∀ v ∈ C, jointMap0 F T v ∈ C ∧ jointMap1 F T v ∈ C) :
    ∀ m : ℕ, 1 ≤ m → jointState α F T m ∈ C := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro hm
    by_cases h : m = 1
    · subst h
      exact h1
    · obtain ⟨q, rfl | rfl⟩ := Nat.even_or_odd' m
      · rw [jointState_two_mul α F T (by omega)]
        exact (hC _ (ih q (by omega) (by omega))).1
      · rw [jointState_two_mul_add_one α F T (by omega)]
        exact (hC _ (ih q (by omega) (by omega))).2

theorem isWeak_of_invariant {α β : ι → ℝ} {F T : Matrix ι ι ℝ} {C : Set (JointSpace ι)}
    (h1 : jointState α F T 1 ∈ C) (hC : ∀ v ∈ C, jointMap0 F T v ∈ C ∧ jointMap1 F T v ∈ C)
    (hnn : ∀ v ∈ C, 0 ≤ jointE F β v ∧ 0 ≤ jointO T β v) : IsWeak (rowSeries α β F T) := by
  intro m hm
  have h := hnn _ (jointState_mem h1 hC m hm)
  have e1 := rowSeries_two_mul_sub α β F T hm
  have e2 := rowSeries_two_mul_add_one_sub α β F T hm
  constructor <;> linarith [h.1, h.2]

end Joint

theorem jointRepresentation : JointRepresentation := by
  intro ι _ _ α β F T
  refine ⟨fun m hm => ⟨rowSeries_two_mul_sub α β F T hm, rowSeries_two_mul_add_one_sub α β F T hm⟩,
    isLinearMap_jointE F β, isLinearMap_jointO T β, isLinearMap_jointMap0 F T,
    isLinearMap_jointMap1 F T, jointState_one α F T,
    fun m hm => ⟨jointState_two_mul α F T hm, jointState_two_mul_add_one α F T hm⟩,
    finrank_jointSpace, fun C h1 hC hnn => isWeak_of_invariant h1 hC hnn⟩

/-! The symmetric-square lift -/

section Quadratic

variable {d : ℕ}

/-- The full double sum over pairs, split into the ordered half `i ≤ j` and the
strictly reversed half `j < i` swapped onto it. -/
theorem sum_pairs_eq (G : Fin d → Fin d → ℝ) :
    ∑ k, ∑ l, G k l
      = ∑ p : UpperIdx d, (G p.1.1 p.1.2 + if p.1.1 < p.1.2 then G p.1.2 p.1.1 else 0) := by
  rw [← Finset.sum_subtype (Finset.univ.filter fun p : Fin d × Fin d => p.1 ≤ p.2)
    (p := fun p : Fin d × Fin d => p.1 ≤ p.2) (by simp)
    (fun p : Fin d × Fin d => G p.1 p.2 + if p.1 < p.2 then G p.2 p.1 else 0)]
  rw [Finset.sum_filter, Fintype.sum_prod_type]
  have h1 : ∀ x y : Fin d, (if x ≤ y then G x y + (if x < y then G y x else 0) else 0)
      = (if x ≤ y then G x y else 0) + (if x < y then G y x else 0) := by
    intro x y
    by_cases h : x ≤ y
    · simp [h]
    · simp [h, not_le.mp h |>.not_gt]
  have h2 : ∀ x y : Fin d, G x y = (if x ≤ y then G x y else 0) + (if y < x then G x y else 0) := by
    intro x y
    rcases le_or_gt x y with h | h
    · simp [h, not_lt.mpr h]
    · simp [h, not_le.mpr h]
  have h3 : ∑ x, ∑ y, (if x < y then G y x else 0) = ∑ x, ∑ y, (if y < x then G x y else 0) :=
    Finset.sum_comm
  simp only [h1, Finset.sum_add_distrib, h3]
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun y _ => h2 x y

/-- The monomials `z_i z_j` (`i ≤ j`) of a row state. -/
def monoVec (z : Fin d → ℝ) : UpperIdx d → ℝ :=
  fun p => z p.1.1 * z p.1.2

/-- The lifted matrix acting on monomials. -/
def liftMat (F : Matrix (Fin d) (Fin d) ℝ) : Matrix (UpperIdx d) (UpperIdx d) ℝ :=
  fun p q => F p.1.1 q.1.1 * F p.1.2 q.1.2
    + if p.1.1 < p.1.2 then F p.1.2 q.1.1 * F p.1.1 q.1.2 else 0

/-- The lifted weight vector of a quadratic form `z H zᵀ`. -/
def liftWeight (H : Matrix (Fin d) (Fin d) ℝ) : UpperIdx d → ℝ :=
  fun p => H p.1.1 p.1.2 + if p.1.1 < p.1.2 then H p.1.2 p.1.1 else 0

theorem monoVec_vecMul (z : Fin d → ℝ) (F : Matrix (Fin d) (Fin d) ℝ) :
    monoVec (z ᵥ* F) = monoVec z ᵥ* liftMat F := by
  funext q
  simp only [monoVec, Matrix.vecMul, dotProduct, liftMat]
  rw [Finset.sum_mul_sum, sum_pairs_eq (fun k l => z k * F k q.1.1 * (z l * F l q.1.2))]
  refine Finset.sum_congr rfl fun p _ => ?_
  split_ifs <;> ring

theorem quadForm_eq (z : Fin d → ℝ) (H : Matrix (Fin d) (Fin d) ℝ) :
    (z ᵥ* H) ⬝ᵥ z = monoVec z ⬝ᵥ liftWeight H := by
  simp only [monoVec, liftWeight, Matrix.vecMul, dotProduct]
  have : ∑ l, (∑ k, z k * H k l) * z l = ∑ k, ∑ l, z k * H k l * z l := by
    simp only [Finset.sum_mul]
    exact Finset.sum_comm
  rw [this, sum_pairs_eq (fun k l => z k * H k l * z l)]
  refine Finset.sum_congr rfl fun p _ => ?_
  split_ifs <;> ring

theorem rowState_lift (α : Fin d → ℝ) (F T : Matrix (Fin d) (Fin d) ℝ) :
    ∀ n : ℕ, 1 ≤ n →
      rowState (monoVec α) (liftMat F) (liftMat T) n = monoVec (rowState α F T n) := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    by_cases h : n = 1
    · subst h
      simp [rowState_one]
    · obtain ⟨q, rfl | rfl⟩ := Nat.even_or_odd' n
      · rw [rowState_two_mul _ _ _ (by omega), rowState_two_mul _ _ _ (by omega),
          ih q (by omega) (by omega), monoVec_vecMul]
      · rw [rowState_two_mul_add_one _ _ _ (by omega), rowState_two_mul_add_one _ _ _ (by omega),
          ih q (by omega) (by omega), monoVec_vecMul]

theorem card_upperIdx_mul_two : ∀ d : ℕ, Fintype.card (UpperIdx d) * 2 = d * (d + 1) := by
  have hsum : ∀ d : ℕ, (∑ k ∈ Finset.range d, (d - k)) * 2 = d * (d + 1) := by
    intro d
    induction d with
    | zero => simp
    | succ d ih =>
      rw [Finset.sum_range_succ]
      have h1 : ∑ k ∈ Finset.range d, (d + 1 - k) = ∑ k ∈ Finset.range d, ((d - k) + 1) :=
        Finset.sum_congr rfl fun k hk => by
          have := Finset.mem_range.mp hk
          omega
      have h2 : d + 1 - d = 1 := by omega
      rw [h1, h2, Finset.sum_add_distrib]
      simp only [Finset.sum_const, Finset.card_range, smul_eq_mul, mul_one]
      nlinarith [ih]
  intro d
  rw [Fintype.card_subtype, Finset.card_filter, Fintype.sum_prod_type]
  have : ∑ x : Fin d, ∑ y : Fin d, (if x ≤ y then 1 else 0)
      = ∑ k ∈ Finset.range d, (d - k) := by
    rw [← Fin.sum_univ_eq_sum_range (fun k => d - k) d]
    refine Finset.sum_congr rfl fun x _ => ?_
    have h : (Finset.univ.filter fun i : Fin d => x ≤ i) = Finset.Ici x := by
      ext; simp
    rw [← Finset.card_filter, h, Fin.card_Ici]
  rw [this]
  exact hsum d

theorem quadraticLift : QuadraticLift := by
  intro d α F T H
  refine ⟨?_, ⟨monoVec α, liftWeight H, liftMat F, liftMat T, fun n hn => ?_⟩, ?_⟩
  · have := card_upperIdx_mul_two d
    omega
  · rw [rowState_lift α F T n hn]
    refine ⟨rfl, ?_⟩
    rw [rowSeries, rowState_lift α F T n hn, quadForm_eq]
  · rw [finrank_jointSpace]
    have := card_upperIdx_mul_two d
    omega

end Quadratic

theorem claim : statement :=
  ⟨reducedConsumer, jointRepresentation, quadraticLift⟩

end Collatz.L5326
