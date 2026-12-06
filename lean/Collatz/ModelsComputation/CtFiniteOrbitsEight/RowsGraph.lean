import Collatz.ModelsComputation.CtFiniteOrbitsEight.Rows

/-!
# The graph of the seven rows

Part of the eight-generator package (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits.SevenRows` (the auxiliary namespace of the
seven-row interpreter), no claim surface. The graph facts of the
source page's Sections 8 and 10 that do not run the interpreter.

* A deterministic graph with a clock that rises along every edge and finitely
  many predecessors per vertex has a finite weak component around every vertex
  whose forward path ends (`finite_component_of_halts`): the component is the
  set of ancestors of that end, of depth at most its clock.
* A component outside the intended sector is finite
  (`finite_component_of_not_intended`): grow and restart are disabled there, so
  the counter sum is constant on it.
* The intended sector is deterministic (`edge_det`), and a forward path that
  ends from a configuration still ends with less reserve
  (`halts_of_halts_bump`).
* Every forward path ends or reaches the target of a restart
  (`reach_restart_or_halts`), by a rank every other row lowers.
-/

namespace Collatz.CtFiniteOrbits.SevenRows

open Relation

/-! ### Clocked deterministic graphs -/

section graph

variable {α : Type*} (E : α → α → Prop)

/-- The forward path from `x` reaches a vertex without successor. -/
def Halts (x : α) : Prop := ∃ z, ReflTransGen E x z ∧ ∀ w, ¬E z w

variable {E} {clock : α → ℕ}

lemma eq_or_clock_lt (hclock : ∀ x y, E x y → clock y = clock x + 1) {x y : α}
    (h : ReflTransGen E x y) : x = y ∨ clock x < clock y := by
  induction h with
  | refl => exact Or.inl rfl
  | tail _ hyz ih =>
    right
    rw [hclock _ _ hyz]
    rcases ih with rfl | ih <;> omega

/-- The ancestors of `z` at most `n` clock ticks earlier form a finite set. -/
lemma finite_ancestors (hclock : ∀ x y, E x y → clock y = clock x + 1)
    (hpred : ∀ y, {x | E x y}.Finite) (z : α) (n : ℕ) :
    {x | ReflTransGen E x z ∧ clock z ≤ clock x + n}.Finite := by
  induction n with
  | zero =>
    refine (Set.finite_singleton z).subset fun x hx => ?_
    rcases eq_or_clock_lt hclock hx.1 with h | h
    · exact h
    · have := hx.2
      omega
  | succ n ih =>
    refine (ih.union (ih.biUnion fun w _ => hpred w)).subset fun x hx => ?_
    rcases hx.1.cases_head with rfl | ⟨w, hxw, hwz⟩
    · exact Or.inl ⟨ReflTransGen.refl, by omega⟩
    · have := hx.2
      have := hclock _ _ hxw
      exact Or.inr (Set.mem_biUnion (x := w) ⟨hwz, by omega⟩ hxw)

/-- In a clocked graph with finitely many predecessors per vertex, deterministic
on a set `S` closed under edges, the weak component of a vertex of `S` whose
forward path ends is finite. -/
theorem finite_component_of_halts {S : Set α} (hS : ∀ x y, x ∈ S → (E x y ∨ E y x) → y ∈ S)
    (hdet : ∀ x y y', x ∈ S → E x y → E x y' → y = y')
    (hclock : ∀ x y, E x y → clock y = clock x + 1) (hpred : ∀ y, {x | E x y}.Finite)
    {x : α} (hx : x ∈ S) (hh : Halts E x) :
    {y | ReflTransGen (fun a b => E a b ∨ E b a) x y}.Finite := by
  obtain ⟨z, hxz, hz⟩ := hh
  -- every vertex of the component lies in `S` and reaches the same end `z`
  have key : ∀ y, ReflTransGen (fun a b => E a b ∨ E b a) x y → y ∈ S ∧ ReflTransGen E y z := by
    intro y hy
    induction hy with
    | refl => exact ⟨hx, hxz⟩
    | tail _ hyy' ih =>
      obtain ⟨hyS, hyz⟩ := ih
      refine ⟨hS _ _ hyS hyy', ?_⟩
      rcases hyy' with h | h
      · rcases hyz.cases_head with rfl | ⟨w, hyw, hwz⟩
        · exact absurd h (hz _)
        · rwa [hdet _ _ _ hyS h hyw]
      · exact ReflTransGen.head h hyz
  refine (finite_ancestors hclock hpred z (clock z)).subset fun y hy => ?_
  exact ⟨(key y hy).2, by omega⟩

end graph

/-- A vertex has finitely many predecessors in a guarded translation system. -/
lemma finite_pred {K : ℕ} (R : List (Row K)) (y : Fin K → ℕ) : {x | Edge R x y}.Finite := by
  refine Set.Finite.subset (R.finite_toSet.biUnion fun ρ _ => ?_)
    (fun x ⟨ρ, hρ, h⟩ => Set.mem_biUnion (x := ρ) hρ (show x ∈ {x | ρ.Fires x y} from h))
  refine Set.Subsingleton.finite fun x hx x' hx' => funext fun i => ?_
  have h1 := hx.2 i
  have h2 := hx'.2 i
  omega

/-! ### Sectors -/

variable {M d : ℕ} {ρ : Row 11} {c c' : Fin 11 → ℕ}

lemma intended_of_edge (hd : 1 ≤ d) (hc : Intended M d c) (h : Edge (rows M d) c c') :
    Intended M d c' := by
  obtain ⟨ρ, hρ, h⟩ := h
  rw [intended_iff hd] at hc ⊢
  rw [fires_sector hρ h, hc]

lemma intended_of_edge' (hd : 1 ≤ d) (hc : Intended M d c) (h : Edge (rows M d) c' c) :
    Intended M d c' := by
  obtain ⟨ρ, hρ, h⟩ := h
  rw [intended_iff hd] at hc ⊢
  rw [← fires_sector hρ h, hc]

/-- A component outside the intended sector is finite: it keeps the sector and
the counter sum. -/
theorem finite_component_of_not_intended (hd : 1 ≤ d) (hc : ¬Intended M d c) :
    (component (rows M d) c).Finite := by
  have hn : ∀ y, sector y = sector c → ¬Intended M d y := fun y hy h =>
    hc (by rw [intended_iff hd] at h ⊢; rwa [← hy])
  have key : ∀ y ∈ component (rows M d) c, sector y = sector c ∧ total y = total c := by
    intro y hy
    induction hy with
    | refl => exact ⟨rfl, rfl⟩
    | tail _ hyy' ih =>
      obtain ⟨hs, ht⟩ := ih
      have hy := hn _ hs
      rcases hyy' with ⟨ρ, hρ, h⟩ | ⟨ρ, hρ, h⟩
      · refine ⟨(fires_sector hρ h).trans hs, ?_⟩
        by_cases hg : ρ = growRow M d
        · exact absurd (intended_of_fires (Or.inl hg) h) hy
        · exact (fires_total hρ hg h).trans ht
      · have hs' := fires_sector hρ h
        refine ⟨hs'.symm.trans hs, ?_⟩
        by_cases hg : ρ = growRow M d
        · exact absurd (intended_of_fires (Or.inl hg) h) (hn _ (hs'.symm.trans hs))
        · exact (fires_total hρ hg h).symm.trans ht
  refine (Set.Finite.pi (t := fun _ => Set.Iic (total c)) fun _ => Set.finite_Iic _).subset
    fun y hy i _ => ?_
  rw [Set.mem_Iic, ← (key y hy).2]
  exact coord_le_total y i

/-! ### Determinism and reserve -/

lemma Row.fires_unique {K : ℕ} {ρ : Row K} {c c₁ c₂ : Fin K → ℕ} (h₁ : ρ.Fires c c₁)
    (h₂ : ρ.Fires c c₂) : c₁ = c₂ := by
  funext i
  have := h₁.2 i
  have := h₂.2 i
  omega

/-- In the intended sector, two distinct rows are never both enabled. -/
lemma not_enabled_two {ρ₁ ρ₂ : Row 11} (hρ₁ : ρ₁ ∈ rows M d) (hρ₂ : ρ₂ ∈ rows M d)
    (hne : ρ₁ ≠ ρ₂) (hc : Intended M d c) (h₁ : ρ₁.Enabled c) (h₂ : ρ₂.Enabled c) : False := by
  obtain ⟨hc1, -, -⟩ := hc
  rcases mem_rows.1 hρ₁ with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    rcases mem_rows.1 hρ₂ with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  all_goals first
    | exact hne rfl
    | have g0 := h₁ 0; have g1 := h₁ 1; have g2 := h₁ 2; have g3 := h₁ 3
      have g4 := h₁ 4; have g5 := h₁ 5; have g6 := h₁ 6; have g7 := h₁ 7
      have g8 := h₁ 8; have g9 := h₁ 9; have g10 := h₁ 10
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g0 g1 g2 g3 g4 g5
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g6 g7 g8 g9 g10
      have g0 := h₂ 0; have g1 := h₂ 1; have g2 := h₂ 2; have g3 := h₂ 3
      have g4 := h₂ 4; have g5 := h₂ 5; have g6 := h₂ 6; have g7 := h₂ 7
      have g8 := h₂ 8; have g9 := h₂ 9; have g10 := h₂ 10
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g0 g1 g2 g3 g4 g5
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g6 g7 g8 g9 g10
      omega

/-- The intended sector is deterministic. -/
theorem edge_det {c₁ c₂ : Fin 11 → ℕ} (hc : Intended M d c) (h₁ : Edge (rows M d) c c₁)
    (h₂ : Edge (rows M d) c c₂) : c₁ = c₂ := by
  obtain ⟨ρ₁, hρ₁, h₁⟩ := h₁
  obtain ⟨ρ₂, hρ₂, h₂⟩ := h₂
  by_cases hne : ρ₁ = ρ₂
  · subst hne
    exact Row.fires_unique h₁ h₂
  · exact (not_enabled_two hρ₁ hρ₂ hne hc h₁.1 h₂.1).elim

/-- Add `k` to the reserve `E`. -/
def bump (c : Fin 11 → ℕ) (k : ℕ) : Fin 11 → ℕ := Function.update c 9 (c 9 + k)

lemma intended_bump (hc : Intended M d c) (k : ℕ) : Intended M d (bump c k) := by
  simpa [Intended, bump, Function.update_apply] using hc

/-- More reserve keeps every edge. -/
lemma edge_bump (h : Edge (rows M d) c c') (k : ℕ) : Edge (rows M d) (bump c k) (bump c' k) := by
  obtain ⟨ρ, hρ, h⟩ := h
  have h9 : ρ.eqv 9 = none := by
    rcases mem_rows.1 hρ with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> rfl
  refine ⟨ρ, hρ, fun i => ?_, fun i => ?_⟩
  · by_cases hi : i = 9
    · subst hi
      simp only [bump, Function.update_self, h9, reduceCtorEq, false_implies, implies_true,
        and_true]
      exact (h.1 9).1.trans (Nat.le_add_right _ _)
    · simp only [bump, Function.update_of_ne hi]
      exact h.1 i
  · by_cases hi : i = 9
    · subst hi
      simp only [bump, Function.update_self]
      have := h.2 9
      push_cast
      omega
    · simp only [bump, Function.update_of_ne hi]
      exact h.2 i

/-- In the intended sector, a forward path that ends with more reserve ends
with less. -/
theorem halts_of_halts_bump (hd : 1 ≤ d) (hc : Intended M d c) (k : ℕ)
    (h : Halts (Edge (rows M d)) (bump c k)) : Halts (Edge (rows M d)) c := by
  obtain ⟨z, hz, hend⟩ := h
  suffices ∀ x, ReflTransGen (Edge (rows M d)) x z → ∀ c, Intended M d c → x = bump c k →
      Halts (Edge (rows M d)) c from this _ hz c hc rfl
  intro x hx
  induction hx using ReflTransGen.head_induction_on with
  | refl =>
    rintro c - rfl
    exact ⟨c, ReflTransGen.refl, fun w hw => hend _ (edge_bump hw k)⟩
  | head hxw _ ih =>
    rintro c hc rfl
    by_cases hs : ∃ c', Edge (rows M d) c c'
    · obtain ⟨c', hc'⟩ := hs
      have := edge_det (intended_bump hc k) hxw (edge_bump hc' k)
      obtain ⟨z', hz', hend'⟩ := ih c' (intended_of_edge hd hc hc') this
      exact ⟨z', ReflTransGen.head hc' hz', hend'⟩
    · exact ⟨c, ReflTransGen.refl, fun w hw => hs ⟨w, hw⟩⟩

/-! ### Restarts -/

/-- A rank every row but restart lowers: `Y + 2 Z`, then `Y`, then, with `Z ≥ 1`,
the copy phase (`W = 0`, rank `Q`; `W ≥ 1`, rank `D`), and with `Z = 0` the
restoration (`W`). -/
def rank (c : Fin 11 → ℕ) : ℕ ×ₗ ℕ ×ₗ ℕ ×ₗ ℕ :=
  toLex (c 1 + 2 * c 2, toLex (c 1, toLex ((if 1 ≤ c 2 ∧ c 3 = 0 then 1 else 0),
    if c 2 = 0 then c 3 else if c 3 = 0 then c 4 else c 0)))

lemma rank_lt (hρ : ρ ∈ rows M d) (hr : ρ ≠ restartRow M d) (h : ρ.Fires c c') :
    rank c' < rank c := by
  simp only [rank, Prod.Lex.toLex_lt_toLex]
  rcases mem_rows.1 hρ with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  all_goals first | exact absurd rfl hr | skip
  all_goals
    have e0 := h.2 0; have e1 := h.2 1; have e2 := h.2 2; have e3 := h.2 3
    have e4 := h.2 4; have e5 := h.2 5; have e6 := h.2 6; have e7 := h.2 7
    have e8 := h.2 8; have e9 := h.2 9; have e10 := h.2 10
    simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
      restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
      and_true, forall_eq', zero_le, true_and] at e0 e1 e2 e3 e4 e5
    simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
      restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
      and_true, forall_eq', zero_le, true_and] at e6 e7 e8 e9 e10
    have g0 := h.1 0; have g1 := h.1 1; have g2 := h.1 2; have g3 := h.1 3
    have g4 := h.1 4; have g5 := h.1 5; have g6 := h.1 6; have g7 := h.1 7
    have g8 := h.1 8; have g9 := h.1 9; have g10 := h.1 10
    simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
      restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
      and_true, forall_eq', zero_le, true_and] at g0 g1 g2 g3 g4 g5
    simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
      restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
      and_true, forall_eq', zero_le, true_and] at g6 g7 g8 g9 g10
    split_ifs <;> omega

/-- Every forward path ends or reaches the target of a restart. -/
theorem reach_restart_or_halts (c : Fin 11 → ℕ) :
    ∃ c', ReflTransGen (Edge (rows M d)) c c' ∧
      ((∃ c₀, (restartRow M d).Fires c₀ c') ∨ ∀ w, ¬Edge (rows M d) c' w) := by
  induction c using (InvImage.wf rank wellFounded_lt).induction with
  | _ c ih =>
  by_cases hs : ∃ w, Edge (rows M d) c w
  · obtain ⟨w, ρ, hρ, h⟩ := hs
    by_cases hr : ρ = restartRow M d
    · subst hr
      exact ⟨w, ReflTransGen.single ⟨_, hρ, h⟩, Or.inl ⟨c, h⟩⟩
    · obtain ⟨c', hwc', hc'⟩ := ih w (rank_lt hρ hr h)
      exact ⟨c', ReflTransGen.head ⟨ρ, hρ, h⟩ hwc', hc'⟩
  · exact ⟨c, ReflTransGen.refl, Or.inr fun w hw => hs ⟨w, hw⟩⟩

/-- The target of a restart is a canonical configuration with positive `D`. -/
lemma restart_target {c₀ : Fin 11 → ℕ} (h : (restartRow M d).Fires c₀ c) :
    1 ≤ c 0 ∧ c = cfg M d (c 0) (M + 1) (c 2) 0 0 0 (c 9) (c 10) := by
  have e0 := h.2 0; have e1 := h.2 1; have e2 := h.2 2; have e3 := h.2 3
  have e4 := h.2 4; have e5 := h.2 5; have e6 := h.2 6; have e7 := h.2 7
  have e8 := h.2 8; have e9 := h.2 9; have e10 := h.2 10
  simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
    restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
    and_true, forall_eq', zero_le, true_and] at e0 e1 e2 e3 e4 e5
  simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
    restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
    and_true, forall_eq', zero_le, true_and] at e6 e7 e8 e9 e10
  have g0 := h.1 0; have g1 := h.1 1; have g2 := h.1 2; have g3 := h.1 3
  have g4 := h.1 4; have g5 := h.1 5; have g6 := h.1 6; have g7 := h.1 7
  have g8 := h.1 8; have g9 := h.1 9; have g10 := h.1 10
  simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
    restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
    and_true, forall_eq', zero_le, true_and] at g0 g1 g2 g3 g4 g5
  simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
    restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
    and_true, forall_eq', zero_le, true_and] at g6 g7 g8 g9 g10
  refine ⟨by omega, funext fun i => ?_⟩
  fin_cases i <;> simp [cfg] <;> omega

end Collatz.CtFiniteOrbits.SevenRows
