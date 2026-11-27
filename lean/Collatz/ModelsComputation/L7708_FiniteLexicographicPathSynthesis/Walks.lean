/-
Collatz/ModelsComputation/L7708_FiniteLexicographicPathSynthesis/Walks.lean -- part of the
proof of claim L7708: walks, trimming, the scalar potential lemma,
lexicographic positivity, the layered characterization and integer scaling.
-/
import Collatz.ModelsComputation.L7708_FiniteLexicographicPathSynthesis.Statement

namespace Collatz.L7708

namespace Graph

variable {V E : Type} (G : Graph V E)

/-! Walks -/

lemma isWalk_nil (H : Set E) (u v : V) : G.IsWalk H u [] v ↔ u = v := Iff.rfl

lemma isWalk_cons (H : Set E) (u v : V) (e : E) (w : List E) :
    G.IsWalk H u (e :: w) v ↔ e ∈ H ∧ G.src e = u ∧ G.IsWalk H (G.tgt e) w v := Iff.rfl

lemma isWalk_append (H : Set E) (u v : V) (w₁ w₂ : List E) :
    G.IsWalk H u (w₁ ++ w₂) v ↔ ∃ m, G.IsWalk H u w₁ m ∧ G.IsWalk H m w₂ v := by
  induction w₁ generalizing u with
  | nil => simp [isWalk_nil]
  | cons e w ih =>
    simp only [List.cons_append, isWalk_cons, ih]
    constructor
    · rintro ⟨h1, h2, m, h3, h4⟩
      exact ⟨m, ⟨h1, h2, h3⟩, h4⟩
    · rintro ⟨m, ⟨h1, h2, h3⟩, h4⟩
      exact ⟨h1, h2, m, h3, h4⟩

lemma walk_mem {H : Set E} {u v : V} {w : List E} (hw : G.IsWalk H u w v) :
    ∀ e ∈ w, e ∈ H := by
  induction w generalizing u with
  | nil => simp
  | cons e w ih =>
    intro f hf
    rcases List.mem_cons.mp hf with rfl | hf
    · exact hw.1
    · exact ih hw.2.2 f hf

lemma walk_of_mem {H H' : Set E} {u v : V} {w : List E} (hw : G.IsWalk H u w v)
    (h : ∀ e ∈ w, e ∈ H') : G.IsWalk H' u w v := by
  induction w generalizing u with
  | nil => exact hw
  | cons e w ih =>
    exact ⟨h e (by simp), hw.2.1, ih hw.2.2 fun f hf => h f (by simp [hf])⟩

lemma walk_mono {H H' : Set E} {u v : V} {w : List E} (hw : G.IsWalk H u w v)
    (h : H ⊆ H') : G.IsWalk H' u w v :=
  G.walk_of_mem hw fun e he => h (G.walk_mem hw e he)

lemma HasComplete.mono {H H' : Set E} (h : G.HasComplete H) (hs : H ⊆ H') :
    G.HasComplete H' := by
  obtain ⟨w, hw⟩ := h
  exact ⟨w, G.walk_mono hw hs⟩

lemma isWalk_replicate (H : Set E) (u : V) (w : List E) (hw : G.IsWalk H u w u) (n : ℕ) :
    G.IsWalk H u (List.replicate n w).flatten u := by
  induction n with
  | zero => exact (isWalk_nil _ _ _ _).2 rfl
  | succ n ih =>
    rw [List.replicate_succ, List.flatten_cons, isWalk_append]
    exact ⟨u, hw, ih⟩

/-! Trimming -/

lemma trim_subset (H : Set E) : G.trim H ⊆ H := fun _ he => he.1

lemma mem_trim_of_complete {H : Set E} {w : List E} (hw : G.IsWalk H G.start w G.finish)
    {e : E} (he : e ∈ w) : e ∈ G.trim H := by
  obtain ⟨a, b, rfl⟩ := List.append_of_mem he
  obtain ⟨m, ha, hb⟩ := (G.isWalk_append H _ _ a (e :: b)).1 hw
  refine ⟨hb.1, ⟨a, ?_⟩, ⟨b, hb.2.2⟩⟩
  rw [hb.2.1]
  exact ha

lemma walk_trim {H : Set E} {w : List E} (hw : G.IsWalk H G.start w G.finish) :
    G.IsWalk (G.trim H) G.start w G.finish :=
  G.walk_of_mem hw fun _ he => G.mem_trim_of_complete hw he

lemma hasComplete_trim_iff (H : Set E) : G.HasComplete (G.trim H) ↔ G.HasComplete H := by
  constructor
  · intro h
    exact h.mono G (G.trim_subset H)
  · rintro ⟨w, hw⟩
    exact ⟨w, G.walk_trim hw⟩

/-- Every edge of `trim H` lies on a complete walk of `H`. -/
lemma exists_complete_of_mem_trim {H : Set E} {e : E} (he : e ∈ G.trim H) :
    ∃ a b : List E, G.IsWalk H G.start (a ++ e :: b) G.finish := by
  obtain ⟨he, ⟨a, ha⟩, ⟨b, hb⟩⟩ := he
  refine ⟨a, b, (G.isWalk_append H _ _ a (e :: b)).2 ⟨G.src e, ha, he, rfl, hb⟩⟩

lemma trim_trim (H : Set E) : G.trim (G.trim H) = G.trim H := by
  apply Set.Subset.antisymm (G.trim_subset _)
  intro e he
  obtain ⟨a, b, hw⟩ := G.exists_complete_of_mem_trim he
  have hw' := G.walk_trim hw
  obtain ⟨m, ha, hb⟩ := (G.isWalk_append _ _ _ a (e :: b)).1 hw'
  refine ⟨hb.1, ⟨a, ?_⟩, ⟨b, hb.2.2⟩⟩
  rw [hb.2.1]
  exact ha

lemma trim_mono {H H' : Set E} (h : H ⊆ H') : G.trim H ⊆ G.trim H' := by
  rintro e ⟨he, ⟨a, ha⟩, ⟨b, hb⟩⟩
  exact ⟨h he, ⟨a, G.walk_mono ha h⟩, ⟨b, G.walk_mono hb h⟩⟩

lemma trim_univ_of_trimmed (hT : G.Trimmed) : G.trim Set.univ = Set.univ := by
  ext e
  simp only [Set.mem_univ, iff_true]
  exact ⟨trivial, (hT (G.src e)).1, (hT (G.tgt e)).2⟩

/-- A trimmed set with distinct start and finish has a complete walk exactly when it is
nonempty. -/
lemma hasComplete_trim_iff_nonempty (hSZ : G.start ≠ G.finish) (H : Set E) :
    G.HasComplete (G.trim H) ↔ (G.trim H).Nonempty := by
  constructor
  · rintro ⟨w, hw⟩
    cases w with
    | nil => exact absurd hw hSZ
    | cons e w => exact ⟨e, hw.1⟩
  · rintro ⟨e, he⟩
    obtain ⟨a, b, hw⟩ := G.exists_complete_of_mem_trim he
    exact ⟨_, G.walk_trim hw⟩

/-! Costs and potentials -/

lemma walkCost_nil {R : Type} [AddCommMonoid R] (c : E → R) : walkCost c [] = 0 := rfl

lemma walkCost_cons {R : Type} [AddCommMonoid R] (c : E → R) (e : E) (w : List E) :
    walkCost c (e :: w) = c e + walkCost c w := by
  simp [walkCost]

lemma walkCost_append {R : Type} [AddCommMonoid R] (c : E → R) (w₁ w₂ : List E) :
    walkCost c (w₁ ++ w₂) = walkCost c w₁ + walkCost c w₂ := by
  simp [walkCost]

lemma walkCost_replicate {R : Type} [AddCommMonoid R] (c : E → R) (w : List E) (n : ℕ) :
    walkCost c (List.replicate n w).flatten = n • walkCost c w := by
  induction n with
  | zero => simp [walkCost]
  | succ n ih => rw [List.replicate_succ, List.flatten_cons, walkCost_append, ih, succ_nsmul']

/-- Telescoping: the reduced cost of a walk is its cost plus the potential difference of its
ends. -/
lemma walkCost_reduced {R : Type} [AddCommGroup R] (c : E → R) (p : V → R) {H : Set E}
    {u v : V} {w : List E} (hw : G.IsWalk H u w v) :
    walkCost (G.reduced c p) w = walkCost c w + p u - p v := by
  induction w generalizing u with
  | nil =>
    rw [(isWalk_nil _ _ _ _).1 hw]
    simp [walkCost]
  | cons e w ih =>
    rw [walkCost_cons, walkCost_cons, ih hw.2.2, reduced, hw.2.1]
    abel

lemma walkCost_reduced_complete {R : Type} [AddCommGroup R] (c : E → R) (p : V → R)
    (hS : p G.start = 0) (hZ : p G.finish = 0) {H : Set E} {w : List E}
    (hw : G.IsWalk H G.start w G.finish) : walkCost (G.reduced c p) w = walkCost c w := by
  rw [G.walkCost_reduced c p hw, hS, hZ]
  abel

lemma walkCost_nonneg {R : Type} [AddCommGroup R] [PartialOrder R] [IsOrderedAddMonoid R]
    (c : E → R) (w : List E) (h : ∀ e ∈ w, 0 ≤ c e) : 0 ≤ walkCost c w := by
  induction w with
  | nil => simp [walkCost]
  | cons e w ih =>
    rw [walkCost_cons]
    exact add_nonneg (h e (by simp)) (ih fun f hf => h f (by simp [hf]))

lemma walkCost_pos {R : Type} [AddCommGroup R] [PartialOrder R] [IsOrderedAddMonoid R]
    (c : E → R) (w : List E) (h : ∀ e ∈ w, 0 ≤ c e) {e : E} (he : e ∈ w) (hpos : 0 < c e) :
    0 < walkCost c w := by
  induction w with
  | nil => simp at he
  | cons f w ih =>
    rw [walkCost_cons]
    rcases List.mem_cons.mp he with rfl | he
    · exact add_pos_of_pos_of_nonneg hpos (walkCost_nonneg c w fun g hg => h g (by simp [hg]))
    · exact add_pos_of_nonneg_of_pos (h f (by simp)) (ih (fun g hg => h g (by simp [hg])) he)

lemma walkCost_eq_zero {R : Type} [AddCommGroup R] (c : E → R) (w : List E)
    (h : ∀ e ∈ w, c e = 0) : walkCost c w = 0 := by
  induction w with
  | nil => simp [walkCost]
  | cons e w ih =>
    rw [walkCost_cons, h e (by simp), ih fun f hf => h f (by simp [hf]), add_zero]

/-- Nonnegative edge costs summing to zero along a walk vanish on it. -/
lemma eq_zero_of_walkCost_eq_zero {R : Type} [AddCommGroup R] [PartialOrder R]
    [IsOrderedAddMonoid R] (c : E → R) (w : List E) (h : ∀ e ∈ w, 0 ≤ c e)
    (h0 : walkCost c w = 0) : ∀ e ∈ w, c e = 0 := by
  intro e he
  by_contra hne
  have := walkCost_pos c w h he (lt_of_le_of_ne (h e he) (Ne.symm hne))
  rw [h0] at this
  exact lt_irrefl _ this

end Graph

namespace Graph

variable {V E : Type} (G : Graph V E)

/-! The scalar potential lemma -/

/-- Closed walks at the start have nonnegative cost when the start reaches the finish and
every complete walk has nonnegative cost: otherwise enough repetitions would make a
complete walk negative. -/
lemma closed_nonneg {H : Set E} (c : E → ℤ)
    (hc : ∀ w, G.IsWalk H G.start w G.finish → 0 ≤ walkCost c w)
    (hSZ : G.Reach H G.start G.finish) {w : List E} (hw : G.IsWalk H G.start w G.start) :
    0 ≤ walkCost c w := by
  obtain ⟨b, hb⟩ := hSZ
  by_contra hneg
  rw [not_le] at hneg
  set n := (walkCost c b).natAbs + 1
  have hcw := hc ((List.replicate n w).flatten ++ b)
    ((G.isWalk_append H _ _ _ _).2 ⟨G.start, G.isWalk_replicate H _ w hw n, hb⟩)
  rw [walkCost_append, walkCost_replicate, nsmul_eq_mul] at hcw
  have h1 : (n : ℤ) * walkCost c w ≤ -(n : ℤ) := by nlinarith
  have h2 : (n : ℤ) = ((walkCost c b).natAbs : ℤ) + 1 := by simp [n]
  have h3 : walkCost c b ≤ ((walkCost c b).natAbs : ℤ) := Int.le_natAbs
  omega

/-- The scalar potential lemma over the integers: on a trimmed current graph with absorbing
finish, nonnegative complete walk costs give integer potentials, zero at the start and the
finish, with nonnegative reduced costs. -/
theorem exists_potential_int (hA : G.Absorbing) {H : Set E} (hH : G.trim H = H) (c : E → ℤ)
    (hc : ∀ w, G.IsWalk H G.start w G.finish → 0 ≤ walkCost c w) :
    ∃ p : V → ℤ, p G.start = 0 ∧ p G.finish = 0 ∧ ∀ e ∈ H, 0 ≤ G.reduced c p e := by
  classical
  let A : V → Set ℤ := fun v => {z | ∃ w, G.IsWalk H G.start w v ∧ walkCost c w = z}
  have hbdd : ∀ v, G.Reach H v G.finish → BddBelow (A v) := by
    rintro v ⟨b, hb⟩
    refine ⟨-walkCost c b, ?_⟩
    rintro z ⟨w, hw, rfl⟩
    have := hc (w ++ b) ((G.isWalk_append H _ _ _ _).2 ⟨v, hw, hb⟩)
    rw [walkCost_append] at this
    linarith
  let p : V → ℤ := fun v => if v = G.start ∨ v = G.finish then 0 else sInf (A v)
  refine ⟨p, by simp [p], by simp [p], ?_⟩
  intro e he
  have he' : e ∈ G.trim H := hH.symm ▸ he
  obtain ⟨-, hSu, hvZ⟩ := he'
  have huZ : G.Reach H (G.src e) G.finish := by
    obtain ⟨b, hb⟩ := hvZ
    exact ⟨e :: b, he, rfl, hb⟩
  -- a walk from the start to the source of `e` costing `p (src e)`
  have hwu : ∃ w, G.IsWalk H G.start w (G.src e) ∧ walkCost c w = p (G.src e) := by
    by_cases hu : G.src e = G.start
    · refine ⟨[], hu.symm, ?_⟩
      simp [p, hu, walkCost]
    · have hne : ¬ (G.src e = G.start ∨ G.src e = G.finish) := by
        rintro (h | h)
        · exact hu h
        · exact hA e h
      have hmem := Int.csInf_mem (s := A (G.src e)) (by
        obtain ⟨w, hw⟩ := hSu
        exact ⟨_, w, hw, rfl⟩) (hbdd _ huZ)
      obtain ⟨w, hw, hcw⟩ := hmem
      refine ⟨w, hw, ?_⟩
      simp only [p, hne, ↓reduceIte]
      exact hcw
  obtain ⟨wu, hwu, hcu⟩ := hwu
  have hwv : G.IsWalk H G.start (wu ++ [e]) (G.tgt e) :=
    (G.isWalk_append H _ _ _ _).2 ⟨G.src e, hwu, he, rfl, rfl⟩
  have hcv : walkCost c (wu ++ [e]) = p (G.src e) + c e := by
    rw [walkCost_append, hcu]
    simp [walkCost]
  unfold reduced
  by_cases hvZ' : G.tgt e = G.finish
  · have := hc _ (hvZ' ▸ hwv)
    rw [hcv] at this
    simp only [p, hvZ', or_true, ite_true]
    linarith
  · by_cases hvS : G.tgt e = G.start
    · have hSZ : G.Reach H G.start G.finish := hvS ▸ hvZ
      have := G.closed_nonneg c hc hSZ (hvS ▸ hwv)
      rw [hcv] at this
      simp only [p, hvS, true_or, ite_true]
      linarith
    · have hne : ¬ (G.tgt e = G.start ∨ G.tgt e = G.finish) := by
        rintro (h | h)
        · exact hvS h
        · exact hvZ' h
      have hle : sInf (A (G.tgt e)) ≤ p (G.src e) + c e :=
        csInf_le (hbdd _ hvZ) ⟨_, hwv, hcv⟩
      simp only [p, hne, ↓reduceIte] at hle ⊢
      linarith

/-- The scalar potential lemma over the rationals, by clearing denominators. -/
theorem exists_potential_rat [Fintype E] (hA : G.Absorbing) {H : Set E} (hH : G.trim H = H)
    (c : E → ℚ) (hc : ∀ w, G.IsWalk H G.start w G.finish → 0 ≤ walkCost c w) :
    ∃ p : V → ℚ, p G.start = 0 ∧ p G.finish = 0 ∧ ∀ e ∈ H, 0 ≤ G.reduced c p e := by
  classical
  set N : ℕ := ∏ e, (c e).den with hN
  have hNpos : 0 < N := Finset.prod_pos fun e _ => (c e).den_pos
  have hdvd : ∀ e, (c e).den ∣ N := fun e => Finset.dvd_prod_of_mem _ (Finset.mem_univ e)
  let c' : E → ℤ := fun e => (c e).num * ((N / (c e).den : ℕ) : ℤ)
  have hc' : ∀ e, (c' e : ℚ) = N * c e := by
    intro e
    obtain ⟨m, hm⟩ := hdvd e
    have hden : ((c e).den : ℚ) ≠ 0 := by exact_mod_cast (c e).den_pos.ne'
    simp only [c', hm, Nat.mul_div_cancel_left _ (c e).den_pos]
    push_cast
    rw [← Rat.mul_den_eq_num (c e)]
    ring
  have hwc : ∀ w : List E, ((walkCost c' w : ℤ) : ℚ) = N * walkCost c w := by
    intro w
    induction w with
    | nil => simp [walkCost]
    | cons e w ih =>
      rw [walkCost_cons, walkCost_cons]
      push_cast
      rw [ih, hc']
      ring
  obtain ⟨p, hS, hZ, hp⟩ := G.exists_potential_int hA hH c' (by
    intro w hw
    have h1 := hc w hw
    have h2 : (0 : ℚ) ≤ ((walkCost c' w : ℤ) : ℚ) := by
      rw [hwc]
      positivity
    exact_mod_cast h2)
  refine ⟨fun v => (p v : ℚ) / N, by simp [hS], by simp [hZ], ?_⟩
  intro e he
  have h := hp e he
  have hNq : (0 : ℚ) < N := by exact_mod_cast hNpos
  have : G.reduced c (fun v => (p v : ℚ) / N) e = ((G.reduced c' p e : ℤ) : ℚ) / N := by
    unfold reduced
    push_cast
    rw [hc']
    field_simp
  rw [this]
  have : (0 : ℚ) ≤ ((G.reduced c' p e : ℤ) : ℚ) := by exact_mod_cast h
  positivity

end Graph

/-! Lexicographic positivity -/

lemma not_lexPos_zero {R : Type} [Zero R] [LT R] (x : Fin 0 → R) : ¬ LexPos x := by
  rintro ⟨h, -⟩
  exact h.elim0

lemma lexPos_succ {R : Type} [Zero R] [LT R] {d : ℕ} (x : Fin (d + 1) → R) :
    LexPos x ↔ 0 < x 0 ∨ (x 0 = 0 ∧ LexPos (Fin.tail x)) := by
  constructor
  · rintro ⟨h, hz, hp⟩
    cases h using Fin.cases with
    | zero => exact Or.inl hp
    | succ h =>
      refine Or.inr ⟨hz 0 (Fin.succ_pos h), h, fun j hj => hz j.succ (Fin.succ_lt_succ_iff.2 hj),
        hp⟩
  · rintro (hp | ⟨h0, h, hz, hp⟩)
    · exact ⟨0, fun j hj => absurd hj (Fin.not_lt_zero j), hp⟩
    · refine ⟨h.succ, fun j hj => ?_, hp⟩
      cases j using Fin.cases with
      | zero => exact h0
      | succ j => exact hz j (Fin.succ_lt_succ_iff.1 hj)

lemma LexPos.head_nonneg {d : ℕ} {x : Fin (d + 1) → ℚ} (h : LexPos x) : 0 ≤ x 0 := by
  rcases (lexPos_succ x).1 h with h | ⟨h, -⟩
  · exact h.le
  · exact h.ge

lemma lexPos_mul_iff {d : ℕ} (a x : Fin d → ℚ) (ha : ∀ h, 0 < a h) :
    LexPos (fun h => a h * x h) ↔ LexPos x := by
  unfold LexPos
  apply exists_congr
  intro h
  apply and_congr
  · apply forall_congr'
    intro j
    apply imp_congr_right
    intro _
    exact mul_eq_zero_iff_left (ha j).ne'
  · exact mul_pos_iff_of_pos_left (ha h)

lemma lexPos_cast_iff {d : ℕ} (x : Fin d → ℤ) :
    LexPos (fun h => (x h : ℚ)) ↔ LexPos x := by
  unfold LexPos
  apply exists_congr
  intro h
  apply and_congr
  · apply forall_congr'
    intro j
    apply imp_congr_right
    intro _
    exact Int.cast_eq_zero
  · exact Int.cast_pos

/-! Clearing denominators -/

lemma exists_int_scale {E : Type} [Fintype E] (c : E → ℚ) :
    ∃ N : ℕ, 0 < N ∧ ∃ c' : E → ℤ, ∀ e, (c' e : ℚ) = N * c e := by
  classical
  refine ⟨∏ e, (c e).den, Finset.prod_pos fun e _ => (c e).den_pos,
    fun e => (c e).num * (((∏ e, (c e).den) / (c e).den : ℕ) : ℤ), fun e => ?_⟩
  obtain ⟨m, hm⟩ := Finset.dvd_prod_of_mem (fun e => (c e).den) (Finset.mem_univ e)
  simp only [hm, Nat.mul_div_cancel_left _ (c e).den_pos]
  push_cast
  rw [← Rat.mul_den_eq_num (c e)]
  ring

lemma walkCost_scale {E : Type} (c : E → ℚ) (c' : E → ℤ) (N : ℚ)
    (hc : ∀ e, (c' e : ℚ) = N * c e) (w : List E) :
    ((walkCost c' w : ℤ) : ℚ) = N * walkCost c w := by
  induction w with
  | nil => simp [walkCost]
  | cons e w ih =>
    rw [Graph.walkCost_cons, Graph.walkCost_cons]
    push_cast
    rw [ih, hc]
    ring

theorem scaling_holds : scaling := by
  intro E _ d c
  choose N hN c' hc' using fun h : Fin d => exists_int_scale (fun e => c e h)
  refine ⟨N, hN, fun e h => c' h e, fun e h => hc' h e, fun w => ?_⟩
  rw [← lexPos_cast_iff]
  simp only [walkCost_scale (fun e => c e _) (c' _) _ (hc' _) w]
  exact (lexPos_mul_iff (fun h => (N h : ℚ)) _ fun h => by exact_mod_cast hN h).symm

/-! The layered characterization -/

namespace Graph

variable {V E : Type} (G : Graph V E)

theorem layerCert_iff (hA : G.Absorbing) :
    ∀ (d : ℕ) (c : E → Fin d → ℤ) (H : Set E), G.trim H = H →
      ((∀ w, G.IsWalk H G.start w G.finish → LexPos fun h => walkCost (fun e => c e h) w) ↔
        G.LayerCert d c H) := by
  intro d
  induction d with
  | zero =>
    intro c H _
    simp only [LayerCert, HasComplete, not_exists]
    exact forall_congr' fun w => imp_congr_right fun _ => iff_false_intro (not_lexPos_zero _)
  | succ d ih =>
    intro c H hH
    simp only [LayerCert]
    set c0 : E → ℤ := fun f => c f 0
    constructor
    · intro h
      have hc0 : ∀ w, G.IsWalk H G.start w G.finish → 0 ≤ walkCost c0 w := by
        intro w hw
        rcases (lexPos_succ _).1 (h w hw) with h' | ⟨h', -⟩
        · exact h'.le
        · exact h'.ge
      obtain ⟨p, hS, hZ, hp⟩ := G.exists_potential_int hA hH c0 hc0
      refine ⟨p, hS, hZ, hp, ?_⟩
      apply (ih _ _ (G.trim_trim _)).1
      intro w hw
      have hwH : G.IsWalk H G.start w G.finish :=
        G.walk_mono hw fun e he => (G.trim_subset _ he).1
      have hz : walkCost c0 w = 0 := by
        rw [← G.walkCost_reduced_complete c0 p hS hZ hw]
        exact walkCost_eq_zero _ _ fun e he => (G.trim_subset _ (G.walk_mem hw e he)).2
      rcases (lexPos_succ _).1 (h w hwH) with h' | ⟨-, h'⟩
      · exact absurd hz (ne_of_gt h')
      · exact h'
    · rintro ⟨p, hS, hZ, hp, hcert⟩ w hw
      have hred : walkCost c0 w = walkCost (G.reduced c0 p) w :=
        (G.walkCost_reduced_complete c0 p hS hZ hw).symm
      have hnn : ∀ e ∈ w, 0 ≤ G.reduced c0 p e := fun e he => hp e (G.walk_mem hw e he)
      rw [lexPos_succ]
      rcases (walkCost_nonneg _ w hnn).lt_or_eq with hpos | hzero
      · left
        rw [← hred] at hpos
        exact hpos
      · right
        refine ⟨by rw [hred]; exact hzero.symm, ?_⟩
        have hz := eq_zero_of_walkCost_eq_zero _ w hnn hzero.symm
        have hw' : G.IsWalk (G.trim {e | e ∈ H ∧ G.reduced c0 p e = 0}) G.start w G.finish :=
          G.walk_trim (G.walk_of_mem hw fun e he => ⟨G.walk_mem hw e he, hz e he⟩)
        exact (ih _ _ (G.trim_trim _)).2 hcert w hw'

end Graph

theorem characterization_holds : characterization := by
  intro V E _ _ G _ hA hT d c
  have h := G.layerCert_iff hA d c Set.univ (by rw [G.trim_univ_of_trimmed hT])
  exact h

end Collatz.L7708
