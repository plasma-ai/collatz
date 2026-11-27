/-
Collatz/ModelsComputation/L5327_CarryComparisonCriterion/Proof.lean -- proof of
claim L5327.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion
(see Statement.lean for the statement transcription; the card's `_index.md`
carries the prose proof this module renders).

Proof route:

* Row inequalities: `z(3m+c) ≤ z(m) B_c` and `z(m) ≥ 0` for all `m ≥ 1`,
  by induction on the binary expansion of `m`; the base case `m = 1` is the
  three initial comparisons and appending a bit is one of the six carry
  comparisons, the nonnegativity of the matrices letting the existing
  inequality be multiplied on the right (`rowState_carry`).
* Weakness: `W(3m+2) ≤ z(m) B_2 β ≤ z(m) T β = W(2m+1)` and
  `W(2m) = z(m) F β ≥ z(m) β = W(m)`, which is weakness at every shortcut
  step from `n ≥ 2` (`weak_step`).
* Row growth: each digit multiplies the row sum of `z` by at least `λ`, so
  `z(n) 1 ≥ (α 1) λ^|b(n)|`, and `W(n) ≥ min(β) z(n) 1` (`growth_bound`).
* Rules: the eleven rules are the carry, initial and terminal comparisons
  read through `wordValue`, using that nonnegative contexts preserve
  entrywise inequalities (`rules_oriented`).
-/
import Collatz.ModelsComputation.L5326_ReducedJointCarrySystem.Proof
import Collatz.ModelsComputation.L5327_CarryComparisonCriterion.Statement

namespace Collatz.L5327

open Matrix Collatz.L5326

/-! Entrywise order helpers -/

section Helpers

variable {d : ℕ}

theorem vecMul_nonneg {v : Fin d → ℝ} {M : Matrix (Fin d) (Fin d) ℝ} (hv : 0 ≤ v)
    (hM : MatNonneg M) : 0 ≤ v ᵥ* M := by
  intro j
  simp only [Matrix.vecMul, dotProduct, Pi.zero_apply]
  exact Finset.sum_nonneg fun i _ => mul_nonneg (hv i) (hM i j)

theorem vecMul_mono_right {v : Fin d → ℝ} {M N : Matrix (Fin d) (Fin d) ℝ} (hv : 0 ≤ v)
    (hMN : MatLE M N) : v ᵥ* M ≤ v ᵥ* N := by
  intro j
  simp only [Matrix.vecMul, dotProduct]
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hMN i j) (hv i)

theorem vecMul_mono_left {v w : Fin d → ℝ} {M : Matrix (Fin d) (Fin d) ℝ} (hvw : v ≤ w)
    (hM : MatNonneg M) : v ᵥ* M ≤ w ᵥ* M := by
  intro j
  simp only [Matrix.vecMul, dotProduct]
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hvw i) (hM i j)

theorem matNonneg_mul {M N : Matrix (Fin d) (Fin d) ℝ} (hM : MatNonneg M) (hN : MatNonneg N) :
    MatNonneg (M * N) := by
  intro i j
  simp only [Matrix.mul_apply]
  exact Finset.sum_nonneg fun k _ => mul_nonneg (hM i k) (hN k j)

theorem matNonneg_one : MatNonneg (1 : Matrix (Fin d) (Fin d) ℝ) := by
  intro i j
  rw [Matrix.one_apply]
  split_ifs <;> norm_num

theorem matNonneg_list_prod {l : List (Matrix (Fin d) (Fin d) ℝ)} (h : ∀ M ∈ l, MatNonneg M) :
    MatNonneg l.prod := by
  induction l with
  | nil => exact matNonneg_one
  | cons M l ih =>
    rw [List.prod_cons]
    exact matNonneg_mul (h M (by simp)) (ih fun N hN => h N (by simp [hN]))

end Helpers

/-! Row inequalities -/

section Rows

variable {d : ℕ}

/-- Multiplying `v ≤ u P` on the right by `Q` and comparing `P Q ≤ R S`. -/
theorem carry_step {u v : Fin d → ℝ} {P Q R S : Matrix (Fin d) (Fin d) ℝ} (hu : 0 ≤ u)
    (hQ : MatNonneg Q) (hv : v ≤ u ᵥ* P) (hPQ : MatLE (P * Q) (R * S)) :
    v ᵥ* Q ≤ (u ᵥ* R) ᵥ* S := by
  calc v ᵥ* Q ≤ (u ᵥ* P) ᵥ* Q := vecMul_mono_left hv hQ
    _ = u ᵥ* (P * Q) := by rw [Matrix.vecMul_vecMul]
    _ ≤ u ᵥ* (R * S) := vecMul_mono_right hu hPQ
    _ = (u ᵥ* R) ᵥ* S := by rw [Matrix.vecMul_vecMul]

theorem rowState_carry {F T : Matrix (Fin d) (Fin d) ℝ} {B : Fin 3 → Matrix (Fin d) (Fin d) ℝ}
    {α β : Fin d → ℝ} {lam : ℝ} (h : Hypotheses F T B α β lam) :
    ∀ m : ℕ, 1 ≤ m →
      0 ≤ rowState α F T m ∧ rowState α F T (3 * m) ≤ rowState α F T m ᵥ* B 0 ∧
        rowState α F T (3 * m + 1) ≤ rowState α F T m ᵥ* B 1 ∧
        rowState α F T (3 * m + 2) ≤ rowState α F T m ᵥ* B 2 := by
  obtain ⟨hF, hT, hB, hα, -, -, -, i0, i1, i2, c0, c1, c2, c3, c4, c5, -⟩ := h
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro hm
    by_cases h1 : m = 1
    · subst h1
      have e2 : rowState α F T 2 = α ᵥ* F := by
        have := rowState_two_mul α F T (m := 1) le_rfl
        simpa [rowState_one] using this
      have e3 : rowState α F T 3 = α ᵥ* T := by
        have := rowState_two_mul_add_one α F T (m := 1) le_rfl
        simpa [rowState_one] using this
      have e4 : rowState α F T 4 = α ᵥ* (F * F) := by
        have := rowState_two_mul α F T (m := 2) (by norm_num)
        rw [e2, Matrix.vecMul_vecMul] at this
        simpa using this
      have e5 : rowState α F T 5 = α ᵥ* (F * T) := by
        have := rowState_two_mul_add_one α F T (m := 2) (by norm_num)
        rw [e2, Matrix.vecMul_vecMul] at this
        simpa using this
      refine ⟨by rw [rowState_one]; exact hα, ?_, ?_, ?_⟩
      · simpa [rowState_one, e3] using i0
      · simpa [rowState_one, e4] using i1
      · simpa [rowState_one, e5] using i2
    · obtain ⟨k, hk⟩ := Nat.even_or_odd' m
      have hk1 : 1 ≤ k := by omega
      obtain ⟨hk0, a0, a1, a2⟩ := ih k (by omega) hk1
      rcases hk with rfl | rfl
      · have z1 : rowState α F T (2 * k) = rowState α F T k ᵥ* F := rowState_two_mul α F T hk1
        refine ⟨?_, ?_, ?_, ?_⟩
        · rw [z1]; exact vecMul_nonneg hk0 hF
        · have e : rowState α F T (3 * (2 * k)) = rowState α F T (3 * k) ᵥ* F := by
            rw [show 3 * (2 * k) = 2 * (3 * k) by ring]
            exact rowState_two_mul α F T (by omega)
          rw [e, z1]
          exact carry_step hk0 hF a0 c0
        · have e : rowState α F T (3 * (2 * k) + 1) = rowState α F T (3 * k) ᵥ* T := by
            rw [show 3 * (2 * k) + 1 = 2 * (3 * k) + 1 by ring]
            exact rowState_two_mul_add_one α F T (by omega)
          rw [e, z1]
          exact carry_step hk0 hT a0 c1
        · have e : rowState α F T (3 * (2 * k) + 2) = rowState α F T (3 * k + 1) ᵥ* F := by
            rw [show 3 * (2 * k) + 2 = 2 * (3 * k + 1) by ring]
            exact rowState_two_mul α F T (by omega)
          rw [e, z1]
          exact carry_step hk0 hF a1 c2
      · have z1 : rowState α F T (2 * k + 1) = rowState α F T k ᵥ* T :=
          rowState_two_mul_add_one α F T hk1
        refine ⟨?_, ?_, ?_, ?_⟩
        · rw [z1]; exact vecMul_nonneg hk0 hT
        · have e : rowState α F T (3 * (2 * k + 1)) = rowState α F T (3 * k + 1) ᵥ* T := by
            rw [show 3 * (2 * k + 1) = 2 * (3 * k + 1) + 1 by ring]
            exact rowState_two_mul_add_one α F T (by omega)
          rw [e, z1]
          exact carry_step hk0 hT a1 c3
        · have e : rowState α F T (3 * (2 * k + 1) + 1) = rowState α F T (3 * k + 2) ᵥ* F := by
            rw [show 3 * (2 * k + 1) + 1 = 2 * (3 * k + 2) by ring]
            exact rowState_two_mul α F T (by omega)
          rw [e, z1]
          exact carry_step hk0 hF a2 c4
        · have e : rowState α F T (3 * (2 * k + 1) + 2) = rowState α F T (3 * k + 2) ᵥ* T := by
            rw [show 3 * (2 * k + 1) + 2 = 2 * (3 * k + 2) + 1 by ring]
            exact rowState_two_mul_add_one α F T (by omega)
          rw [e, z1]
          exact carry_step hk0 hT a2 c5

/-- Weakness at every shortcut step from `n ≥ 2`. -/
theorem weak_step {F T : Matrix (Fin d) (Fin d) ℝ} {B : Fin 3 → Matrix (Fin d) (Fin d) ℝ}
    {α β : Fin d → ℝ} {lam : ℝ} (h : Hypotheses F T B α β lam) :
    ∀ n : ℕ, 2 ≤ n → rowSeries α β F T (collatzT n) ≤ rowSeries α β F T n := by
  have hrow := rowState_carry h
  obtain ⟨hF, hT, hB, hα, -, hβ, -, -, -, -, -, -, -, -, -, -, t0, t1, -⟩ := h
  have hβ0 : 0 ≤ β := fun i => (hβ i).le
  intro n hn
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' n
  · have hk : 1 ≤ k := by omega
    obtain ⟨hk0, -⟩ := hrow k hk
    rw [collatzT_two_mul]
    unfold rowSeries
    rw [rowState_two_mul α F T hk, ← Matrix.dotProduct_mulVec]
    exact dotProduct_le_dotProduct_of_nonneg_left t0 hk0
  · have hk : 1 ≤ k := by omega
    obtain ⟨hk0, -, -, hk2⟩ := hrow k hk
    rw [collatzT_two_mul_add_one]
    unfold rowSeries
    rw [rowState_two_mul_add_one α F T hk, ← Matrix.dotProduct_mulVec]
    calc rowState α F T (3 * k + 2) ⬝ᵥ β ≤ (rowState α F T k ᵥ* B 2) ⬝ᵥ β :=
          dotProduct_le_dotProduct_of_nonneg_right hk2 hβ0
      _ = rowState α F T k ⬝ᵥ (B 2 *ᵥ β) := by rw [Matrix.dotProduct_mulVec]
      _ ≤ rowState α F T k ⬝ᵥ (T *ᵥ β) := dotProduct_le_dotProduct_of_nonneg_left t1 hk0

/-- The row sum of `z(n)` grows by the factor `λ` per binary digit. -/
theorem rowSum_growth {F T : Matrix (Fin d) (Fin d) ℝ} {B : Fin 3 → Matrix (Fin d) (Fin d) ℝ}
    {α β : Fin d → ℝ} {lam : ℝ} (h : Hypotheses F T B α β lam) :
    ∀ n : ℕ, 1 ≤ n →
      (∑ i, α i) * lam ^ Nat.log 2 n ≤ ∑ j, rowState α F T n j := by
  have hrow := rowState_carry h
  obtain ⟨hF, hT, hB, hα, -, -, hlam, -, -, -, -, -, -, -, -, -, -, -, g0, g1⟩ := h
  have hlam0 : 0 ≤ lam := by linarith
  have grow : ∀ {M : Matrix (Fin d) (Fin d) ℝ} {v : Fin d → ℝ}, 0 ≤ v → (∀ i, lam ≤ ∑ j, M i j) →
      lam * ∑ j, v j ≤ ∑ j, (v ᵥ* M) j := by
    intro M v hv hg
    have e : ∑ j, (v ᵥ* M) j = ∑ i, v i * ∑ j, M i j := by
      simp only [Matrix.vecMul, dotProduct]
      rw [Finset.sum_comm]
      simp only [Finset.mul_sum]
    rw [e, Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => by
      rw [mul_comm]; exact mul_le_mul_of_nonneg_left (hg i) (hv i)
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    by_cases h1 : n = 1
    · subst h1
      simp [rowState_one]
    · have hlog : Nat.log 2 n = Nat.log 2 (n / 2) + 1 :=
        Nat.log_of_one_lt_of_le (by norm_num) (by omega)
      obtain ⟨k, hk⟩ := Nat.even_or_odd' n
      have hk1 : 1 ≤ k := by omega
      obtain ⟨hk0, -⟩ := hrow k hk1
      have ihk := ih k (by omega) hk1
      rcases hk with rfl | rfl
      · rw [rowState_two_mul α F T hk1, hlog, pow_succ,
          show 2 * k / 2 = k by omega]
        calc (∑ i, α i) * (lam ^ Nat.log 2 k * lam) = lam * ((∑ i, α i) * lam ^ Nat.log 2 k) := by
              ring
          _ ≤ lam * ∑ j, rowState α F T k j := mul_le_mul_of_nonneg_left ihk hlam0
          _ ≤ _ := grow hk0 g0
      · rw [rowState_two_mul_add_one α F T hk1, hlog, pow_succ,
          show (2 * k + 1) / 2 = k by omega]
        calc (∑ i, α i) * (lam ^ Nat.log 2 k * lam) = lam * ((∑ i, α i) * lam ^ Nat.log 2 k) := by
              ring
          _ ≤ lam * ∑ j, rowState α F T k j := mul_le_mul_of_nonneg_left ihk hlam0
          _ ≤ _ := grow hk0 g1

/-- The growth bound `W(n) ≥ ε (α 1) λ^|b(n)|` with `ε` a least entry of `β`. -/
theorem growth_bound {F T : Matrix (Fin d) (Fin d) ℝ} {B : Fin 3 → Matrix (Fin d) (Fin d) ℝ}
    {α β : Fin d → ℝ} {lam : ℝ} (h : Hypotheses F T B α β lam) :
    ∃ ε : ℝ, IsLeast (Set.range β) ε ∧
      ∀ n : ℕ, 1 ≤ n → ε * (∑ i, α i) * lam ^ Nat.log 2 n ≤ rowSeries α β F T n := by
  have hrow := rowState_carry h
  have hgrow := rowSum_growth h
  obtain ⟨hF, hT, hB, hα, hα0, hβ, hlam, -⟩ := h
  obtain ⟨i0, hi0⟩ := Function.ne_iff.mp hα0
  obtain ⟨im, -, him⟩ := Finset.exists_min_image Finset.univ β ⟨i0, Finset.mem_univ _⟩
  have hεpos : 0 < β im := hβ im
  refine ⟨β im, ⟨⟨im, rfl⟩, ?_⟩, ?_⟩
  · rintro _ ⟨j, rfl⟩
    exact him j (Finset.mem_univ _)
  · intro n hn
    obtain ⟨hz, -⟩ := hrow n hn
    have hs := hgrow n hn
    unfold rowSeries
    calc β im * (∑ i, α i) * lam ^ Nat.log 2 n
        = β im * ((∑ i, α i) * lam ^ Nat.log 2 n) := by ring
      _ ≤ β im * ∑ j, rowState α F T n j := mul_le_mul_of_nonneg_left hs hεpos.le
      _ = ∑ j, rowState α F T n j * β im := by rw [Finset.mul_sum]; simp [mul_comm]
      _ ≤ rowState α F T n ⬝ᵥ β := by
          simp only [dotProduct]
          exact Finset.sum_le_sum fun j _ =>
            mul_le_mul_of_nonneg_left (him j (Finset.mem_univ _)) (hz j)

end Rows

/-! The eleven rules -/

section Rules

variable {d : ℕ}

/-- Entrywise comparison of matrices passes to values in nonnegative contexts. -/
theorem value_mono {p q : Fin d → ℝ} {M N : Matrix (Fin d) (Fin d) ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hMN : MatLE M N) : (p ᵥ* M) ⬝ᵥ q ≤ (p ᵥ* N) ⬝ᵥ q :=
  dotProduct_le_dotProduct_of_nonneg_right (vecMul_mono_right hp hMN) hq

theorem rules_oriented {F T : Matrix (Fin d) (Fin d) ℝ} {B : Fin 3 → Matrix (Fin d) (Fin d) ℝ}
    {α β : Fin d → ℝ} {lam : ℝ} (h : Hypotheses F T B α β lam) :
    ∀ r ∈ elevenRules, ∀ p q : Fin d → ℝ, 0 ≤ p → 0 ≤ q →
      wordValue F T B α β p q r.2 ≤ wordValue F T B α β p q r.1 := by
  obtain ⟨hF, hT, hB, hα, -, hβ, -, i0, i1, i2, c0, c1, c2, c3, c4, c5, t0, t1, -⟩ := h
  intro r hr p q hp hq
  simp only [elevenRules, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp only [wordValue, tokMat, List.head?_cons, List.getLast?_cons_cons,
      List.getLast?_singleton, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil,
      mul_one, one_mul, reduceCtorEq, Option.some.injEq, ite_false, ite_true, Matrix.vecMul_one]
  · exact value_mono hp hq c0
  · exact value_mono hp hq c1
  · exact value_mono hp hq c2
  · exact value_mono hp hq c3
  · exact value_mono hp hq c4
  · exact value_mono hp hq c5
  · exact dotProduct_le_dotProduct_of_nonneg_right i0 hq
  · exact dotProduct_le_dotProduct_of_nonneg_right i1 hq
  · exact dotProduct_le_dotProduct_of_nonneg_right i2 hq
  · rw [← Matrix.dotProduct_mulVec]
    exact dotProduct_le_dotProduct_of_nonneg_left t0 hp
  · rw [← Matrix.dotProduct_mulVec, ← Matrix.dotProduct_mulVec]
    exact dotProduct_le_dotProduct_of_nonneg_left t1 hp

end Rules

theorem claim : statement := by
  intro d F T B α β lam h
  exact ⟨weak_step h, growth_bound h, rules_oriented h⟩

end Collatz.L5327
