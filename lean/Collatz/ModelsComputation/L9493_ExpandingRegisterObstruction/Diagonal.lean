/-
Collatz/ModelsComputation/L9493_ExpandingRegisterObstruction/Diagonal.lean -- the
diagonal matrix readouts (part (iii)) of claim L9493.

Wiki claim: wiki/theory/models_computation/L9493_expanding_register_obstruction.

Section 5 of the card's proof: a diagonal readout is
`h(n) = SUM_j c_j PROD_i lambda_j(d_i)`. If every surviving coordinate has all
entries one, `h` is constant on the units whose numeral holds all six digits,
against the finite unit sublevels of claim L9492. Otherwise `log h` lies
between the one-state additive readout of a coordinate of largest mean and
the largest coordinate readout, up to constants, on numerals that hold all six
digits; the numerals that miss a digit are charged to the windows that miss
it, which a uniform window does with probability at most `6 (5/6)^ℓ`.
-/
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Windows
import Collatz.ModelsComputation.L9492_RegularBoundedOddHeight.Proof

namespace Collatz.L9493

open L9491

/-! ## One-state additive readouts -/

/-- The one-state base-six additive readout with digit weights `f`. -/
def unitReadout (f : Fin 6 → ℝ) : Readout 6 Unit where
  start := ()
  step _ _ := ()
  weight _ a := f a
  final _ := 0

theorem unitReadout_cost (f : Fin 6 → ℝ) (w : List (Fin 6)) :
    (unitReadout f).cost () w = (w.map f).sum := by
  induction w with
  | nil => rfl
  | cons a w ih => simp only [Readout.cost, List.map_cons, List.sum_cons]; rw [← ih]; rfl

theorem unitReadout_value (f : Fin 6 → ℝ) (n : ℕ) :
    (unitReadout f).value n = ((numeral 6 n).map f).sum := by
  unfold Readout.value
  rw [unitReadout_cost]
  simp [unitReadout]

theorem unitReadout_meanCost (f : Fin 6 → ℝ) (L : ℕ) :
    meanCost (unitReadout f) () L = L * meanCost (unitReadout f) () 1 := by
  induction L with
  | zero => rw [meanCost_zero]; simp
  | succ L ih =>
    rw [meanCost_add, ih]
    have : (avgW 6 L fun u => meanCost (unitReadout f) ((unitReadout f).run () u) 1) =
        meanCost (unitReadout f) () 1 := avgW_const (B := 6) L (meanCost (unitReadout f) () 1)
    rw [this]
    push_cast
    ring

/-- The window concentration of a nonnegative one-state readout. -/
theorem unitReadout_conc {f : Fin 6 → ℝ} (hf : ∀ a, 0 ≤ f a) {W : ℝ} (hW : ∀ a, f a ≤ W)
    {ε : ℝ} (hε : 0 < ε) (ℓ : ℕ) :
    avgW 6 ℓ (devSum (unitReadout f) Finset.univ (meanCost (unitReadout f) () 1)) ≤
      ε * ℓ + W ^ 2 / ε := by
  have hM : (unitReadout f).Nonneg := ⟨fun _ a => hf a, fun _ => le_rfl⟩
  have hμ0 : 0 ≤ meanCost (unitReadout f) () 1 := meanCost_nonneg hM _ _
  have hμW : meanCost (unitReadout f) () 1 ≤ W := by
    have := meanCost_le (M := unitReadout f) (W := W) (fun _ a => hW a) () 1
    simpa using this
  have h := avgW_devSum (S := Finset.univ) (fun _ _ _ => Finset.mem_univ _) hM
    (fun _ a => hW a) hμ0 hμW le_rfl (C' := 0)
    (fun q _ L => by rw [unitReadout_meanCost, mul_comm, sub_self, abs_zero]) hε ℓ
  simpa using h

/-! ## The uniform probability of missing a digit -/

theorem avgW_not_mem (a : Fin 6) (ℓ : ℕ) :
    avgW 6 ℓ (fun w => if a ∈ w then 0 else 1) = (5 / 6) ^ ℓ := by
  induction ℓ with
  | zero => rw [avgW_zero]; simp
  | succ ℓ ih =>
    rw [show ℓ + 1 = 1 + ℓ by ring, avgW_add]
    have h : ∀ u : List (Fin 6), (avgW 6 ℓ fun v => if a ∈ u ++ v then (0 : ℝ) else 1) =
        (if a ∈ u then 0 else 1) * (5 / 6) ^ ℓ := by
      intro u
      have e : (fun v => if a ∈ u ++ v then (0 : ℝ) else 1) =
          fun v => (if a ∈ u then 0 else 1) * (if a ∈ v then 0 else 1) := by
        funext v
        by_cases h1 : a ∈ u <;> by_cases h2 : a ∈ v <;> simp [h1, h2]
      rw [e, avgW_mul_const, ih]
    simp only [h]
    rw [show (fun u : List (Fin 6) => (if a ∈ u then (0 : ℝ) else 1) * (5 / 6) ^ ℓ) =
      fun u => (5 / 6) ^ ℓ * (if a ∈ u then 0 else 1) by funext u; ring, avgW_mul_const]
    have h1 : avgW 6 1 (fun u => if a ∈ u then (0 : ℝ) else 1) = 5 / 6 := by
      unfold avgW
      fin_cases a <;> simp [pad, Finset.sum_range_succ] <;> split_ifs with hc <;>
        first | (simp [Fin.ext_iff] at hc; done) | norm_num
    rw [h1]
    ring

/-! ## Diagonal products -/

section Diagonal

variable {d : ℕ} (R : L9492.MatrixReadout 6 d)

theorem prod_diag (hdiag : ∀ a i j, i ≠ j → R.mat a i j = 0) (l : List (Fin 6)) :
    (l.map R.mat).prod = Matrix.diagonal fun i => (l.map fun a => R.mat a i i).prod := by
  induction l with
  | nil => simp
  | cons a l ih =>
    rw [List.map_cons, List.prod_cons, ih]
    have e : R.mat a = Matrix.diagonal fun i => R.mat a i i := by
      ext i j
      by_cases h : i = j
      · subst h; simp
      · rw [hdiag a i j h, Matrix.diagonal_apply_ne _ h]
    conv_lhs => rw [e]
    rw [Matrix.diagonal_mul_diagonal]
    simp

/-- The coordinate product `PROD_i lambda_j(d_i)` of a word. -/
def lamProd (j : Fin d) (w : List (Fin 6)) : ℕ :=
  (w.map fun a => R.mat a j j).prod

theorem lsbValue_diag (hdiag : ∀ a i j, i ≠ j → R.mat a i j = 0) (n : ℕ) :
    R.lsbValue n = ∑ j, R.out j * R.init j * lamProd R j (numeral 6 n) := by
  unfold L9492.MatrixReadout.lsbValue
  rw [prod_diag R hdiag]
  unfold dotProduct lamProd
  simp only [Matrix.mulVec_diagonal]
  apply Finset.sum_congr rfl
  intro j _
  rw [List.map_reverse, List.prod_reverse]
  change R.out j * ((List.map (fun a => R.mat a j j) (numeral 6 n)).prod * R.init j) = _
  ring

theorem lamProd_pos {j : Fin d} (hj : ∀ a, 0 < R.mat a j j) (w : List (Fin 6)) :
    0 < lamProd R j w := by
  unfold lamProd
  apply List.prod_pos
  intro x hx
  obtain ⟨a, -, rfl⟩ := List.mem_map.mp hx
  exact hj a

theorem log_lamProd {j : Fin d} (hj : ∀ a, 0 < R.mat a j j) (w : List (Fin 6)) :
    Real.log (lamProd R j w) = (w.map fun a => Real.log (R.mat a j j)).sum := by
  induction w with
  | nil => simp [lamProd]
  | cons a w ih =>
    unfold lamProd at ih ⊢
    rw [List.map_cons, List.prod_cons, Nat.cast_mul, Real.log_mul, ih]
    · simp
    · exact_mod_cast (hj a).ne'
    · exact_mod_cast (lamProd_pos R hj w).ne'

theorem lamProd_le {Λ : ℕ} (hΛ : ∀ a j, R.mat a j j ≤ Λ) (j : Fin d) (w : List (Fin 6)) :
    lamProd R j w ≤ Λ ^ w.length := by
  induction w with
  | nil => simp [lamProd]
  | cons a w ih =>
    unfold lamProd at ih ⊢
    rw [List.map_cons, List.prod_cons, List.length_cons, pow_succ']
    exact Nat.mul_le_mul (hΛ a j) ih

theorem lamProd_eq_zero {j : Fin d} {w : List (Fin 6)} {a : Fin 6} (ha : a ∈ w)
    (h0 : R.mat a j j = 0) : lamProd R j w = 0 := by
  unfold lamProd
  exact List.prod_eq_zero (List.mem_map.mpr ⟨a, ha, h0⟩)

end Diagonal

/-! ## The growing case -/

set_option maxHeartbeats 4000000 in
/-- A diagonal readout with a surviving coordinate that has an entry other
than one contradicts the averaged window estimates. -/
theorem diag_growth {d : ℕ} (R : L9492.MatrixReadout 6 d)
    (hdiag : ∀ a i j, i ≠ j → R.mat a i j = 0) (hp : Pays fun n => (R.lsbValue n : ℝ))
    {j₁ : Fin d} (hc₁ : 0 < R.out j₁ * R.init j₁) (hpos₁ : ∀ a, 0 < R.mat a j₁ j₁)
    {a₁ : Fin 6} (ha₁ : R.mat a₁ j₁ j₁ ≠ 1) : False := by
  classical
  set c : Fin d → ℕ := fun j => R.out j * R.init j with hc
  set J := Finset.univ.filter (fun j => 0 < c j ∧ ∀ a, 0 < R.mat a j j) with hJ
  have hj₁J : j₁ ∈ J := Finset.mem_filter.mpr ⟨Finset.mem_univ _, hc₁, hpos₁⟩
  have hJne : J.Nonempty := ⟨j₁, hj₁J⟩
  have hval := lsbValue_diag R hdiag
  set g : Fin d → Readout 6 Unit := fun j => unitReadout fun a => Real.log (R.mat a j j)
    with hg
  set μf : Fin d → ℝ := fun j => meanCost (g j) () 1 with hμf
  obtain ⟨js, hjsJ, hjsmax⟩ := Finset.exists_max_image J μf hJne
  have hjs := (Finset.mem_filter.mp hjsJ).2
  set μ := μf js with hμ
  -- the bound `Λ` on the diagonal entries
  set Λ : ℕ := 1 + ∑ a, ∑ j, R.mat a j j with hΛdef
  have hΛ : ∀ a j, R.mat a j j ≤ Λ := by
    intro a j
    have h1 : R.mat a j j ≤ ∑ j, R.mat a j j :=
      Finset.single_le_sum (f := fun j => R.mat a j j) (fun _ _ => Nat.zero_le _)
        (Finset.mem_univ j)
    have h2 : ∑ j, R.mat a j j ≤ ∑ a, ∑ j, R.mat a j j :=
      Finset.single_le_sum (f := fun a => ∑ j, R.mat a j j) (fun _ _ => Nat.zero_le _)
        (Finset.mem_univ a)
    omega
  have hΛ1 : 1 ≤ Λ := by omega
  set W := Real.log Λ with hWdef
  have hW0 : 0 ≤ W := Real.log_natCast_nonneg _
  have hgM : ∀ j, (g j).Nonneg := fun j =>
    ⟨fun _ a => Real.log_natCast_nonneg _, fun _ => le_rfl⟩
  have hgW : ∀ j, ∀ q a, (g j).weight q a ≤ W := by
    intro j q a
    change Real.log (R.mat a j j) ≤ Real.log Λ
    rcases Nat.eq_zero_or_pos (R.mat a j j) with h0 | h0
    · rw [h0]; simpa using hW0
    · exact Real.log_le_log (by exact_mod_cast h0) (by exact_mod_cast hΛ a j)
  have hgWf : ∀ j, ∀ q, (g j).final q ≤ W := fun j q => hW0
  -- the mean of the largest coordinate is positive
  have hμpos : 0 < μ := by
    have h1 : μf j₁ ≤ μ := hjsmax j₁ hj₁J
    have h2 : 2 ≤ R.mat a₁ j₁ j₁ := by have := hpos₁ a₁; omega
    have h3 : 0 < Real.log (R.mat a₁ j₁ j₁) :=
      Real.log_pos (by exact_mod_cast (by omega : 1 < R.mat a₁ j₁ j₁))
    have h4 := avgW_ge_single (B := 6) (K := 1) (f := (g j₁).cost ()) (c := 0)
      (fun w _ => Readout.cost_nonneg (hgM j₁) () w) (r₀ := a₁.val) (by simp)
    have h5 : (g j₁).cost () (pad 6 1 a₁.val) = Real.log (R.mat a₁ j₁ j₁) := by
      rw [unitReadout_cost]
      simp [pad]
    rw [h5] at h4
    have : μf j₁ = avgW 6 1 ((g j₁).cost ()) := rfl
    have h6 : 0 < Real.log (R.mat a₁ j₁ j₁) / (6 : ℝ) ^ 1 := by positivity
    linarith
  -- the coefficients
  set Ctot : ℕ := ∑ j, c j with hCtot
  have hc₁le : c j₁ ≤ Ctot :=
    Finset.single_le_sum (f := c) (fun _ _ => Nat.zero_le _) (Finset.mem_univ j₁)
  have hCtot1 : (1 : ℝ) ≤ Ctot := by
    have : 1 ≤ c j₁ := hc₁
    exact_mod_cast (by omega : 1 ≤ Ctot)
  have hlogC : 0 ≤ Real.log Ctot := Real.log_nonneg hCtot1
  set D := W + Real.log Ctot with hD
  have hD0 : 0 ≤ D := by positivity
  -- the readout is at least the largest coordinate product
  have hlow1 : ∀ n, (lamProd R js (numeral 6 n) : ℝ) ≤ R.lsbValue n := by
    intro n
    rw [hval]
    have h1 : c js * lamProd R js (numeral 6 n) ≤ ∑ j, c j * lamProd R j (numeral 6 n) :=
      Finset.single_le_sum (f := fun j => c j * lamProd R j (numeral 6 n))
        (fun _ _ => Nat.zero_le _) (Finset.mem_univ js)
    have h2 : lamProd R js (numeral 6 n) ≤ c js * lamProd R js (numeral 6 n) :=
      Nat.le_mul_of_pos_left _ hjs.1
    exact_mod_cast h2.trans h1
  have hlampos : ∀ n, (1 : ℝ) ≤ lamProd R js (numeral 6 n) := by
    intro n
    exact_mod_cast lamProd_pos R hjs.2 _
  have hhpos : ∀ n, (0 : ℝ) < R.lsbValue n := fun n =>
    lt_of_lt_of_le one_pos ((hlampos n).trans (hlow1 n))
  have hgval : ∀ j, (∀ a, 0 < R.mat a j j) → ∀ n,
      Real.log (lamProd R j (numeral 6 n)) = (g j).value n := by
    intro j hj n
    rw [log_lamProd R hj, unitReadout_value]
  refine core_contra (fun n => Real.log (R.lsbValue n)) (c₀ := μ) (κ := 0) hμpos hD0 0 1
    ?_ ?_
  · intro ε hε
    set m := J.card with hm
    set ε' := ε / (2 * (m + 1)) with hε'
    have hε'0 : 0 < ε' := by positivity
    obtain ⟨ℓ₁, hℓ₁⟩ := exists_pow_lt_of_lt_one (show 0 < ε / (24 * (W + 1)) by positivity)
      (show (5 / 6 : ℝ) < 1 by norm_num)
    set ℓ := max ℓ₁ ⌈4 * m * W ^ 2 / (ε' * ε)⌉₊ + 1 with hℓ
    set φ : List (Fin 6) → ℝ := fun w => (∑ j ∈ J, devSum (g j) Finset.univ (μf j) w) +
      if ∀ a, a ∈ w then 0 else W * w.length with hφ
    have hφ0 : ∀ w, 0 ≤ φ w := by
      intro w
      apply add_nonneg (Finset.sum_nonneg fun j _ => devSum_nonneg _ _)
      split_ifs
      · exact le_rfl
      · positivity
    have hdevφ : ∀ j ∈ J, ∀ w, devSum (g j) Finset.univ (μf j) w ≤ φ w := by
      intro j hj w
      have h1 := Finset.single_le_sum (f := fun j => devSum (g j) Finset.univ (μf j) w)
        (fun _ _ => devSum_nonneg _ _) hj
      have h2 : (0 : ℝ) ≤ if ∀ a, a ∈ w then 0 else W * w.length := by
        split_ifs
        · exact le_rfl
        · positivity
      simp only [hφ]
      linarith
    refine ⟨ℓ, by omega, μ * ℓ, φ, le_rfl, hφ0, ?_, by positivity, ?_, ?_⟩
    · -- the uniform average of the deviations and of the missed digits
      have h1 : avgW 6 ℓ φ = (∑ j ∈ J, avgW 6 ℓ (devSum (g j) Finset.univ (μf j))) +
          avgW 6 ℓ (fun w => if ∀ a, a ∈ w then 0 else W * w.length) := by
        rw [avgW_add_fun, avgW_sum]
      have h2 : ∀ j ∈ J, avgW 6 ℓ (devSum (g j) Finset.univ (μf j)) ≤ ε' * ℓ + W ^ 2 / ε' :=
        fun j _ => unitReadout_conc (fun a => Real.log_natCast_nonneg _) (fun a => hgW j () a)
          hε'0 ℓ
      have h3 : avgW 6 ℓ (fun w => if ∀ a, a ∈ w then 0 else W * w.length) ≤
          6 * (W * ℓ) * (5 / 6) ^ ℓ := by
        have e : (6 : ℝ) * (W * ℓ) * (5 / 6) ^ ℓ =
            ∑ a : Fin 6, avgW 6 ℓ (fun w => (W * ℓ) * if a ∈ w then 0 else 1) := by
          simp only [avgW_mul_const, avgW_not_mem, Finset.sum_const, Finset.card_univ,
            Fintype.card_fin, nsmul_eq_mul]
          push_cast; ring
        rw [e, ← avgW_sum]
        apply avgW_mono
        intro w hw
        split_ifs with hall
        · exact Finset.sum_nonneg fun a _ => by split_ifs <;> positivity
        · push Not at hall
          obtain ⟨a, ha⟩ := hall
          have := Finset.single_le_sum (f := fun a => (W * ℓ) * if a ∈ w then (0 : ℝ) else 1)
            (fun a _ => by split_ifs <;> positivity) (Finset.mem_univ a)
          simp only [ha, ite_false, mul_one] at this
          rw [hw]
          exact this
      have hℓr : (ℓ : ℝ) = (max ℓ₁ ⌈4 * m * W ^ 2 / (ε' * ε)⌉₊ : ℕ) + 1 := by
        rw [hℓ]; push_cast; ring
      have hℓ1 : 4 * m * W ^ 2 / (ε' * ε) ≤ ℓ := by
        have := Nat.le_ceil (4 * m * W ^ 2 / (ε' * ε))
        have : (⌈4 * m * W ^ 2 / (ε' * ε)⌉₊ : ℝ) ≤ (max ℓ₁ ⌈4 * m * W ^ 2 / (ε' * ε)⌉₊ : ℕ) := by
          exact_mod_cast le_max_right _ _
        linarith
      have hℓ2 : (5 / 6 : ℝ) ^ ℓ < ε / (24 * (W + 1)) := by
        refine lt_of_le_of_lt (pow_le_pow_of_le_one (by norm_num) (by norm_num) ?_) hℓ₁
        omega
      have hmr : (0 : ℝ) ≤ m := Nat.cast_nonneg _
      have hℓpos : (0 : ℝ) < ℓ := by rw [hℓr]; positivity
      have h4 : (∑ j ∈ J, avgW 6 ℓ (devSum (g j) Finset.univ (μf j))) ≤
          m * (ε' * ℓ + W ^ 2 / ε') := by
        have := Finset.sum_le_sum h2
        rw [Finset.sum_const, nsmul_eq_mul] at this
        exact this
      have h5 : m * (ε' * ℓ) ≤ ε * ℓ / 2 := by
        rw [hε']
        have : (m : ℝ) / (m + 1) ≤ 1 := by
          rw [div_le_one (by positivity)]; linarith
        have e : (m : ℝ) * (ε / (2 * (m + 1)) * ℓ) = ε * ℓ / 2 * (m / (m + 1)) := by
          field_simp
        rw [e]
        have : 0 ≤ ε * ℓ / 2 := by positivity
        nlinarith
      have h6 : m * (W ^ 2 / ε') ≤ ε * ℓ / 4 := by
        rw [div_le_iff₀ (by positivity : (0 : ℝ) < ε' * ε)] at hℓ1
        have e : (m : ℝ) * (W ^ 2 / ε') = m * W ^ 2 / ε' := by ring
        rw [e, div_le_iff₀ hε'0]
        nlinarith
      have h7 : 6 * (W * ℓ) * (5 / 6) ^ ℓ ≤ ε * ℓ / 4 := by
        have h8 : 6 * W * (5 / 6 : ℝ) ^ ℓ ≤ ε / 4 := by
          have : 6 * W * (5 / 6 : ℝ) ^ ℓ ≤ 6 * W * (ε / (24 * (W + 1))) :=
            mul_le_mul_of_nonneg_left hℓ2.le (by positivity)
          have e : 6 * W * (ε / (24 * (W + 1))) = ε / 4 * (W / (W + 1)) := by
            field_simp; ring
          have : W / (W + 1) ≤ 1 := by rw [div_le_one (by positivity)]; linarith
          have : 0 ≤ ε / 4 := by positivity
          nlinarith
        have e : 6 * (W * ℓ) * (5 / 6 : ℝ) ^ ℓ = (6 * W * (5 / 6 : ℝ) ^ ℓ) * ℓ := by ring
        rw [e]
        have := mul_le_mul_of_nonneg_right h8 hℓpos.le
        linarith
      rw [h1]
      nlinarith
    · -- the upper bound
      intro x i₀ J' τ _ hx3 hxlo hxhi
      have hpx := hhpos x
      by_cases hall : ∀ a, a ∈ numeral 6 x
      · obtain ⟨j₂, hj₂J, hj₂max⟩ :=
          Finset.exists_max_image J (fun j => lamProd R j (numeral 6 x)) hJne
        have hj₂ := (Finset.mem_filter.mp hj₂J).2
        have hle : (R.lsbValue x : ℝ) ≤ Ctot * lamProd R j₂ (numeral 6 x) := by
          rw [hval]
          have : ∑ j, c j * lamProd R j (numeral 6 x) ≤ ∑ j, c j * lamProd R j₂ (numeral 6 x) := by
            apply Finset.sum_le_sum
            intro j _
            by_cases hjJ : j ∈ J
            · exact Nat.mul_le_mul_left _ (hj₂max j hjJ)
            · have : c j = 0 ∨ ∃ a, R.mat a j j = 0 := by
                by_contra hcon
                push Not at hcon
                exact hjJ (Finset.mem_filter.mpr ⟨Finset.mem_univ _, Nat.pos_of_ne_zero hcon.1,
                  fun a => Nat.pos_of_ne_zero (hcon.2 a)⟩)
              rcases this with h0 | ⟨a, h0⟩
              · simp [h0]
              · rw [lamProd_eq_zero R (hall a) h0]; simp
          rw [← Finset.sum_mul] at this
          exact_mod_cast this
        have hlog : Real.log (R.lsbValue x) ≤ Real.log Ctot + (g j₂).value x := by
          rw [← hgval j₂ hj₂.2 x, ← Real.log_mul (by positivity)
            (by exact_mod_cast (lamProd_pos R hj₂.2 _).ne')]
          exact Real.log_le_log hpx hle
        have hup := value_upper (by norm_num) (S := Finset.univ) (fun _ _ _ => Finset.mem_univ _)
          (hgM j₂) (hgW j₂) (hgWf j₂) (μf j₂) i₀ J' ℓ τ hxhi (Finset.mem_univ _)
        have hμle : μf j₂ * ((J' * ℓ : ℕ) : ℝ) ≤ μ * ((J' * ℓ : ℕ) : ℝ) :=
          mul_le_mul_of_nonneg_right (hjsmax j₂ hj₂J) (Nat.cast_nonneg _)
        have hsum : (∑ j ∈ Finset.range J', devSum (g j₂) Finset.univ (μf j₂)
            (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ)))) ≤
            ∑ j ∈ Finset.range J', φ (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) :=
          Finset.sum_le_sum fun j _ => hdevφ j₂ hj₂J _
        have hDexp : D * (i₀ + τ + 1) = W * i₀ + W * τ + W + Real.log Ctot * (i₀ + τ + 1) := by
          rw [hD]; ring
        have hlc : Real.log Ctot ≤ Real.log Ctot * (i₀ + τ + 1) := by
          have : (1 : ℝ) ≤ i₀ + τ + 1 := by linarith [(Nat.cast_nonneg i₀ : (0:ℝ) ≤ i₀),
            (Nat.cast_nonneg τ : (0:ℝ) ≤ τ)]
          nlinarith
        have e : ((J' * ℓ : ℕ) : ℝ) * μ = J' * (μ * ℓ + 0) := by push_cast; ring
        show Real.log (R.lsbValue x) ≤ D * (i₀ + τ + 1) + J' * (μ * ℓ + 0) +
          ∑ j ∈ Finset.range J', φ (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ)))
        nlinarith
      · push Not at hall
        obtain ⟨a, ha⟩ := hall
        have hlen : (numeral 6 x).length ≤ i₀ + J' * ℓ + τ := length_numeral_le (by norm_num) hxhi
        have hle : (R.lsbValue x : ℝ) ≤ Ctot * (Λ : ℝ) ^ (numeral 6 x).length := by
          rw [hval]
          have : ∑ j, c j * lamProd R j (numeral 6 x) ≤ ∑ j, c j * Λ ^ (numeral 6 x).length :=
            Finset.sum_le_sum fun j _ => Nat.mul_le_mul_left _ (lamProd_le R hΛ j _)
          rw [← Finset.sum_mul] at this
          exact_mod_cast this
        have hlog : Real.log (R.lsbValue x) ≤ Real.log Ctot + (numeral 6 x).length * W := by
          have h1 : Real.log (Ctot * (Λ : ℝ) ^ (numeral 6 x).length) =
              Real.log Ctot + (numeral 6 x).length * W := by
            rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
          rw [← h1]
          exact Real.log_le_log hpx hle
        have hwin : ∀ j ∈ Finset.range J', W * ℓ ≤ φ (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) := by
          intro j hj
          have hnot : ¬ ∀ b, b ∈ pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ)) := by
            intro hb
            apply ha
            refine mem_numeral_of_window ?_ (hb a)
            calc 6 ^ (i₀ + j * ℓ + ℓ) ≤ 6 ^ (i₀ + J' * ℓ) := by
                  apply Nat.pow_le_pow_right (by norm_num)
                  have := Finset.mem_range.mp hj
                  have : (j + 1) * ℓ ≤ J' * ℓ := Nat.mul_le_mul_right _ this
                  nlinarith
              _ ≤ x := hxlo
          simp only [hφ, hnot, ite_false, length_pad]
          have := Finset.sum_nonneg fun i (_ : i ∈ J) =>
            devSum_nonneg (M := g i) (S := Finset.univ) (μf i) (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ)))
          linarith
        have hsum := Finset.sum_le_sum hwin
        rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
        have hlenr : ((numeral 6 x).length : ℝ) ≤ i₀ + J' * ℓ + τ := by exact_mod_cast hlen
        have hlenW : ((numeral 6 x).length : ℝ) * W ≤ (i₀ + J' * ℓ + τ) * W :=
          mul_le_mul_of_nonneg_right hlenr hW0
        have hlc : Real.log Ctot ≤ Real.log Ctot * (i₀ + τ + 1) := by
          have : (1 : ℝ) ≤ i₀ + τ + 1 := by linarith [(Nat.cast_nonneg i₀ : (0:ℝ) ≤ i₀),
            (Nat.cast_nonneg τ : (0:ℝ) ≤ τ)]
          nlinarith
        have hμJ : 0 ≤ (J' : ℝ) * (μ * ℓ + 0) := by positivity
        show Real.log (R.lsbValue x) ≤ D * (i₀ + τ + 1) + J' * (μ * ℓ + 0) +
          ∑ j ∈ Finset.range J', φ (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ)))
        rw [hD]
        nlinarith
    · -- the lower bound
      intro x i₀ J' _ hx3 hxlo
      have hlow := value_lower (by norm_num) (S := Finset.univ) (fun _ _ _ => Finset.mem_univ _)
        (hgM js) μ i₀ J' ℓ hxlo (Finset.mem_univ _)
      have h1 : (g js).value x ≤ Real.log (R.lsbValue x) := by
        rw [← hgval js hjs.2 x]
        exact Real.log_le_log (by linarith [hlampos x]) (hlow1 x)
      have hsum : (∑ j ∈ Finset.range J', devSum (g js) Finset.univ μ
          (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ)))) ≤
          ∑ j ∈ Finset.range J', φ (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) :=
        Finset.sum_le_sum fun j _ => hdevφ js hjsJ _
      have hDi : 0 ≤ D * (i₀ + 1) := by positivity
      have e : μ * ((J' * ℓ : ℕ) : ℝ) = J' * (μ * ℓ - 0) := by push_cast; ring
      show J' * (μ * ℓ - 0) - D * (i₀ + 1) -
        ∑ j ∈ Finset.range J', φ (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) ≤ Real.log (R.lsbValue x)
      linarith
  · intro R' u hu
    have := log_chain hp R' u hu (hhpos _)
    show Real.log (R.lsbValue (3 ^ (R' + 1) * u - 1)) ≤
      Real.log (R.lsbValue (3 * 2 ^ R' * u - 1)) + D
    linarith

/-! ## Part (iii) -/

/-- The units `1865 + 6^6 (y + 1)`: their numerals begin with the six digits
`5, 4, 3, 2, 1, 0`. -/
theorem allDigits_family (y : ℕ) :
    0 < 1865 + 6 ^ 6 * (y + 1) ∧ ¬ 3 ∣ 1865 + 6 ^ 6 * (y + 1) ∧
      ∀ a : Fin 6, a ∈ numeral 6 (1865 + 6 ^ 6 * (y + 1)) := by
  refine ⟨by positivity, by norm_num; omega, fun a => ?_⟩
  rw [numeral_add (by norm_num) 6 (by norm_num) (by omega)]
  have h : pad 6 6 1865 = [5, 4, 3, 2, 1, 0] := by decide
  rw [h]
  fin_cases a <;> simp

/-- Part (iii) for the least-significant-first reading. -/
theorem diag_lsb {d : ℕ} (R : L9492.MatrixReadout 6 d)
    (hdiag : ∀ a i j, i ≠ j → R.mat a i j = 0) : ¬ Pays fun n => (R.lsbValue n : ℝ) := by
  classical
  intro hp
  set J := Finset.univ.filter (fun j => 0 < R.out j * R.init j ∧ ∀ a, 0 < R.mat a j j) with hJ
  by_cases hcase : ∃ j ∈ J, ∃ a, R.mat a j j ≠ 1
  · obtain ⟨j, hj, a, ha⟩ := hcase
    have hj' := (Finset.mem_filter.mp hj).2
    exact diag_growth R hdiag hp hj'.1 hj'.2 ha
  · push Not at hcase
    -- a constant readout on the numerals that hold all six digits
    have hconst : ∀ n, (∀ a, a ∈ numeral 6 n) →
        R.lsbValue n = ∑ j ∈ J, R.out j * R.init j := by
      intro n hall
      rw [lsbValue_diag R hdiag, Finset.sum_filter]
      apply Finset.sum_congr rfl
      intro j _
      split_ifs with hjJ
      · have h1 : lamProd R j (numeral 6 n) = 1 := by
          unfold lamProd
          apply List.prod_eq_one
          intro x hx
          obtain ⟨a, -, rfl⟩ := List.mem_map.mp hx
          exact hcase j (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hjJ⟩) a
        rw [h1, mul_one]
      · have : R.out j * R.init j = 0 ∨ ∃ a, R.mat a j j = 0 := by
          by_contra hcon
          push Not at hcon
          exact hjJ ⟨Nat.pos_of_ne_zero hcon.1, fun a => Nat.pos_of_ne_zero (hcon.2 a)⟩
        rcases this with h0 | ⟨a, h0⟩
        · rw [h0, zero_mul]
        · rw [lamProd_eq_zero R (hall a) h0, mul_zero]
    have hfin := (L9492.readoutPart_holds 6 (by norm_num) six_ne_two_pow d R).1
      (paysUnitEdges_of_pays hp) (∑ j ∈ J, R.out j * R.init j)
    apply Set.not_infinite.mpr hfin
    refine Set.infinite_of_injective_forall_mem (f := fun y : ℕ => 1865 + 6 ^ 6 * (y + 1))
      (fun y₁ y₂ h => by simp only at h; omega) (fun y => ?_)
    obtain ⟨h1, h2, h3⟩ := allDigits_family y
    exact ⟨h1, h2, (hconst _ h3).le⟩

/-- Part (iii): no diagonal readout pays, in either reading. -/
theorem diagonalPart_holds : diagonalPart := by
  intro d R hdiag
  refine ⟨diag_lsb R hdiag, ?_⟩
  rw [L9492.MatrixReadout.msbValue_eq_transposed]
  refine diag_lsb R.transposed fun a i j hij => ?_
  change R.mat a j i = 0
  exact hdiag a j i (Ne.symm hij)

end Collatz.L9493
