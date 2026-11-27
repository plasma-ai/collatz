import GradeProbe

/-! Mutation: the count range read as `1 ≤ n ≤ X` instead of the strict
`1 ≤ n < X`. The count-equality script of P6 must fail. -/

open L715Grade Collatz Collatz.L715

noncomputable def mutCount (X : ℕ) : ℕ := by
  classical
  exact ((Finset.Icc 1 X).filter
    (fun n : ℕ => ∃ k : ℕ, (k : ℝ) ≤ (523 / 50 : ℚ) * Real.log (n : ℝ) ∧ proseMap^[k] n = 1)).card

example (X : ℕ) : mutCount X = countBelow (523 / 50) X := by
  classical
  unfold mutCount countBelow
  rw [Nat.count_eq_card_filter_range]
  apply congrArg Finset.card
  ext n
  rw [Finset.mem_filter, Finset.mem_filter, Finset.mem_Icc, Finset.mem_range]
  simp only [fastConvergent, proseMap_eq]
  push_cast
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    exact ⟨by omega, by omega, h3⟩
  · rintro ⟨h1, h2, h3⟩
    exact ⟨⟨by omega, by omega⟩, h3⟩
