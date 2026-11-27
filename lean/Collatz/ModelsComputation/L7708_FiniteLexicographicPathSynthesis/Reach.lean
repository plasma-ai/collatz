/-
Collatz/ModelsComputation/L7708_FiniteLexicographicPathSynthesis/Reach.lean -- part of the
proof of claim L7708: reachability closure along a list of pairs.
-/
import Collatz.ModelsComputation.L7708_FiniteLexicographicPathSynthesis.Statement

namespace Collatz.L7708

/-! Reachability along a list of pairs -/

/-- One closure round: add the targets of pairs whose source is already reached. -/
def reachStep (P : List (ℕ × ℕ)) (R : List ℕ) : List ℕ :=
  R ++ (P.filter fun pr => pr.1 ∈ R).map Prod.snd

/-- The vertices reached from `s` along the pairs, after `|P| + 1` rounds. -/
def reachSet (P : List (ℕ × ℕ)) (s : ℕ) : List ℕ :=
  (reachStep P)^[P.length + 1] [s]

/-- The relation of the pairs. -/
def PairRel (P : List (ℕ × ℕ)) (a b : ℕ) : Prop :=
  (a, b) ∈ P

lemma mem_reachStep (P : List (ℕ × ℕ)) (R : List ℕ) (v : ℕ) :
    v ∈ reachStep P R ↔ v ∈ R ∨ ∃ u ∈ R, (u, v) ∈ P := by
  unfold reachStep
  simp only [List.mem_append, List.mem_map, List.mem_filter, decide_eq_true_eq]
  constructor
  · rintro (h | ⟨⟨u, w⟩, ⟨hp, hu⟩, rfl⟩)
    · exact Or.inl h
    · exact Or.inr ⟨u, hu, hp⟩
  · rintro (h | ⟨u, hu, hp⟩)
    · exact Or.inl h
    · exact Or.inr ⟨(u, v), ⟨hp, hu⟩, rfl⟩

lemma reach_of_mem_iterate (P : List (ℕ × ℕ)) (s : ℕ) :
    ∀ n v, v ∈ (reachStep P)^[n] [s] → Relation.ReflTransGen (PairRel P) s v := by
  intro n
  induction n with
  | zero =>
    intro v hv
    rw [Function.iterate_zero, id, List.mem_singleton] at hv
    rw [hv]
  | succ n ih =>
    intro v hv
    rw [Function.iterate_succ_apply', mem_reachStep] at hv
    rcases hv with hv | ⟨u, hu, hp⟩
    · exact ih v hv
    · exact (ih u hu).tail hp

lemma mem_iterate_mono (P : List (ℕ × ℕ)) (R : List ℕ) :
    ∀ n, ∀ v ∈ R, v ∈ (reachStep P)^[n] R := by
  intro n
  induction n with
  | zero => exact fun v hv => hv
  | succ n ih =>
    intro v hv
    rw [Function.iterate_succ_apply', mem_reachStep]
    exact Or.inl (ih v hv)

/-- A list closed under the pairs. -/
def Closed (P : List (ℕ × ℕ)) (R : List ℕ) : Prop :=
  ∀ u v, (u, v) ∈ P → u ∈ R → v ∈ R

lemma closed_iterate (P : List (ℕ × ℕ)) (s : ℕ) : Closed P ((reachStep P)^[P.length + 1] [s]) := by
  classical
  -- every round either is closed or has grown
  have key : ∀ n, Closed P ((reachStep P)^[n] [s]) ∨
      n + 1 ≤ ((reachStep P)^[n] [s]).toFinset.card := by
    intro n
    induction n with
    | zero => right; simp
    | succ n ih =>
      rw [Function.iterate_succ_apply']
      set R := (reachStep P)^[n] [s]
      by_cases hc : Closed P R
      · left
        intro u v huv hu
        rw [mem_reachStep] at hu ⊢
        rcases hu with hu | ⟨w, hw, hwu⟩
        · exact Or.inl (hc u v huv hu)
        · exact Or.inl (hc u v huv (hc w u hwu hw))
      · right
        rcases ih with ih | ih
        · exact absurd ih hc
        · have hsub : R.toFinset ⊂ (reachStep P R).toFinset := by
            rw [Finset.ssubset_iff_subset_ne]
            refine ⟨fun v hv => ?_, fun heq => hc ?_⟩
            · rw [List.mem_toFinset] at hv ⊢
              exact (mem_reachStep P R v).2 (Or.inl hv)
            · intro u v huv hu
              have : v ∈ (reachStep P R).toFinset :=
                List.mem_toFinset.2 ((mem_reachStep P R v).2 (Or.inr ⟨u, hu, huv⟩))
              rw [← heq] at this
              exact List.mem_toFinset.1 this
          have := Finset.card_lt_card hsub
          omega
  rcases key (P.length + 1) with h | h
  · exact h
  · -- the reached set lies in the start and the pair targets
    have hsub : ((reachStep P)^[P.length + 1] [s]).toFinset ⊆ (s :: P.map Prod.snd).toFinset := by
      intro v hv
      rw [List.mem_toFinset] at hv ⊢
      have := reach_of_mem_iterate P s _ v hv
      rcases Relation.ReflTransGen.cases_tail this with rfl | ⟨u, -, huv⟩
      · exact List.mem_cons_self
      · exact List.mem_cons_of_mem _ (List.mem_map.2 ⟨(u, v), huv, rfl⟩)
    have h1 := Finset.card_le_card hsub
    have h2 := List.toFinset_card_le (s :: P.map Prod.snd)
    simp only [List.length_cons, List.length_map] at h2
    omega

theorem mem_reachSet (P : List (ℕ × ℕ)) (s v : ℕ) :
    v ∈ reachSet P s ↔ Relation.ReflTransGen (PairRel P) s v := by
  constructor
  · exact reach_of_mem_iterate P s _ v
  · intro h
    induction h with
    | refl => exact mem_iterate_mono P [s] _ s List.mem_cons_self
    | tail _ hbc ih => exact closed_iterate P s _ _ hbc ih

end Collatz.L7708
