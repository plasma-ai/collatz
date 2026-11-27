/-
Collatz/ModelsComputation/L1200_GuardedMod8RewritingEquivalence/Proof.lean
-- proof of claim L1200.

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Generic rewriting facts: steps on unions of rule sets, embedding into
  contexts, termination as well-foundedness, and termination by strictly
  monotone interpretations.
* The two remainders: reversed strictly increasing interpretations
  (`terminates_noB`, `terminates_noD`); the labelled remainders and
  `Terminates t7` from `Terminates (labelRules t7)` follow by erasing
  labels, and the converse by lifting a rewrite to the prefix labelling
  (`step_label`, which uses that both sides of every rule leave the same
  semantic residue); the 163 rules and 97 symbols are computed.
* Localization: no rule straddles a cut after `R` or before `L`
  (`step_cut`), so termination from every word `L w R` gives termination
  from every word (`acc_append`, `acc_all`); an `L w R` word stays of that
  shape, and a step is value preserving (A, B) or applies T to a value
  that is even or 1, 3, 5 modulo 8 (`step_Sh`).
* The conjecture implies termination: an infinite derivation from
  `L w R` has infinitely many dynamic steps since A and B terminate, and
  the values at dynamic firings form a nonconvergent T-trajectory
  avoiding 7 modulo 8 (`exists_trajectory`, `acc_Sh`).
* Termination implies the conjecture: from a nonconvergent trajectory
  avoiding 7, each canonical numeral rewrites by one dynamic step and an
  A, B normalization to the next numeral (`numeral_step`, with the
  normal form binary and unique by value), giving an infinite chain.
-/
import Collatz.ModelsComputation.L1200_GuardedMod8RewritingEquivalence.Statement

namespace Collatz.L1200

/-! Generic rewriting facts -/

theorem step_mono {α : Type} {S S' : Finset (List α × List α)} (h : S ⊆ S') {u v : List α}
    (hs : Step S u v) : Step S' u v := by
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := hs
  exact ⟨l, r, p, s, h hm, hu, hv⟩

theorem step_union {α : Type} [DecidableEq α] {S S' : Finset (List α × List α)} {u v : List α} :
    Step (S ∪ S') u v ↔ Step S u v ∨ Step S' u v := by
  constructor
  · rintro ⟨l, r, p, s, hm, hu, hv⟩
    rcases Finset.mem_union.mp hm with h | h
    · exact Or.inl ⟨l, r, p, s, h, hu, hv⟩
    · exact Or.inr ⟨l, r, p, s, h, hu, hv⟩
  · rintro (h | h)
    · exact step_mono Finset.subset_union_left h
    · exact step_mono Finset.subset_union_right h

theorem step_context {α : Type} {S : Finset (List α × List α)} {u v : List α}
    (a b : List α) (hs : Step S u v) : Step S (a ++ u ++ b) (a ++ v ++ b) := by
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := hs
  exact ⟨l, r, a ++ p, s ++ b, hm, by simp [hu], by simp [hv]⟩

theorem terminates_iff_wf {α : Type} {S : Finset (List α × List α)} :
    Terminates S ↔ WellFounded (fun v u => Step S u v) := by
  rw [wellFounded_iff_isEmpty_descending_chain, Terminates]
  constructor
  · intro h
    exact ⟨fun ⟨f, hf⟩ => h ⟨f, hf⟩⟩
  · intro h ⟨f, hf⟩
    exact h.false ⟨f, hf⟩

/-- Interpretation of a word by composition of letter maps, the first
letter applied first. -/
def wt {α : Type} (I : α → ℕ → ℕ) (w : List α) (x : ℕ) : ℕ :=
  w.foldl (fun y a => I a y) x

theorem wt_append {α : Type} (I : α → ℕ → ℕ) (u v : List α) (x : ℕ) :
    wt I (u ++ v) x = wt I v (wt I u x) := by
  simp [wt, List.foldl_append]

theorem wt_strictMono {α : Type} {I : α → ℕ → ℕ} (hI : ∀ a, StrictMono (I a)) (w : List α) :
    StrictMono (wt I w) := by
  induction w with
  | nil => exact strictMono_id
  | cons a w ih =>
    intro x y hxy
    exact ih (hI a hxy)

/-- Termination by a strictly monotone interpretation that strictly
decreases along every rule. -/
theorem terminates_of_weight {α : Type} {S : Finset (List α × List α)} (I : α → ℕ → ℕ)
    (hI : ∀ a, StrictMono (I a)) (h : ∀ lr ∈ S, ∀ x, wt I lr.2 x < wt I lr.1 x) :
    Terminates S := by
  rw [terminates_iff_wf]
  refine Subrelation.wf (r := InvImage (· < ·) (fun u => wt I u 0)) ?_
    (InvImage.wf _ wellFounded_lt)
  intro v u hs
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := hs
  subst hu hv
  simp only [InvImage, wt_append]
  exact wt_strictMono hI s (h (l, r) hm _)

/-! The terminating remainders -/

/-- Interpretation proving termination without B. -/
def intNoB : Sym → ℕ → ℕ
  | .f, x => 2 * x + 1
  | .t, x => 2 * x + 1
  | .d0, x => 2 * x
  | .d1, x => 2 * x
  | .d2, x => 2 * x
  | .L, x => x + 1
  | .R, x => x

/-- Interpretation proving termination without D. -/
def intNoD : Sym → ℕ → ℕ
  | .f, x => x + 1
  | .t, x => x + 1
  | .d0, x => 4 * x
  | .d1, x => 4 * x
  | .d2, x => 4 * x
  | .L, x => x + 1
  | .R, x => x + 1

theorem terminates_noB : Terminates (ruleA ∪ ruleD) := by
  refine terminates_of_weight intNoB (fun a => ?_) ?_
  · intro x y h
    cases a <;> simp only [intNoB] <;> omega
  · rintro ⟨l, r⟩ h
    simp only [ruleA, ruleD, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton,
      Prod.mk.injEq] at h
    rcases h with (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) |
      (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;>
    intro x <;> simp only [wt, List.foldl_cons, List.foldl_nil, intNoB] <;> omega

theorem terminates_noD : Terminates (ruleA ∪ ruleB) := by
  refine terminates_of_weight intNoD (fun a => ?_) ?_
  · intro x y h
    cases a <;> simp only [intNoD] <;> omega
  · rintro ⟨l, r⟩ h
    simp only [ruleA, ruleB, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton,
      Prod.mk.injEq] at h
    rcases h with (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) |
      (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;>
    intro x <;> simp only [wt, List.foldl_cons, List.foldl_nil, intNoD] <;> omega

/-! Labelling: erasure and lifting -/

/-- Forget the label of a letter. -/
def LSym.erase : LSym → Sym
  | .f _ => .f
  | .t _ => .t
  | .d0 _ => .d0
  | .d1 _ => .d1
  | .d2 _ => .d2
  | .L => .L
  | .R _ => .R

theorem erase_labelWord (q : Fin 16) (w : List Sym) :
    (labelWord q w).map LSym.erase = w := by
  induction w generalizing q with
  | nil => rfl
  | cons a w ih =>
    simp only [labelWord, List.map_cons, ih]
    cases a <;> rfl

theorem mem_labelRules {S : Finset (List Sym × List Sym)} {l' r' : List LSym} :
    (l', r') ∈ labelRules S ↔ ∃ l r q, (l, r) ∈ S ∧ l' = labelWord q l ∧ r' = labelWord q r := by
  simp only [labelRules, Finset.mem_image, Finset.mem_product, Finset.mem_univ, and_true,
    Prod.exists, Prod.mk.injEq]
  constructor
  · rintro ⟨l, r, q, hm, h1, h2⟩
    exact ⟨l, r, q, hm, h1.symm, h2.symm⟩
  · rintro ⟨l, r, q, hm, h1, h2⟩
    exact ⟨l, r, q, hm, h1.symm, h2.symm⟩

/-- Erasing a labelled rewrite is an unlabelled rewrite. -/
theorem step_erase {S : Finset (List Sym × List Sym)} {u v : List LSym}
    (h : Step (labelRules S) u v) : Step S (u.map LSym.erase) (v.map LSym.erase) := by
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := h
  obtain ⟨l₀, r₀, q, hm₀, rfl, rfl⟩ := mem_labelRules.mp hm
  refine ⟨l₀, r₀, p.map LSym.erase, s.map LSym.erase, hm₀, ?_, ?_⟩
  · simp [hu, erase_labelWord]
  · simp [hv, erase_labelWord]

theorem terminates_labelRules {S : Finset (List Sym × List Sym)} (h : Terminates S) :
    Terminates (labelRules S) := by
  rintro ⟨w, hw⟩
  exact h ⟨fun n => (w n).map LSym.erase, fun n => step_erase (hw n)⟩

theorem labelledSize_proof : labelledSize := by
  unfold labelledSize labelRules symbols t7 ruleA ruleB ruleD
  constructor <;> decide +kernel

/-- The semantic residue after a word is a function of the incoming
residue: both sides of every rule leave the same state. -/
def endState (q : Fin 16) (w : List Sym) : Fin 16 :=
  w.foldl next q

theorem labelWord_append (q : Fin 16) (u v : List Sym) :
    labelWord q (u ++ v) = labelWord q u ++ labelWord (endState q u) v := by
  induction u generalizing q with
  | nil => rfl
  | cons a u ih => simp [labelWord, endState, ih]

theorem endState_append (q : Fin 16) (u v : List Sym) :
    endState q (u ++ v) = endState (endState q u) v := by
  simp [endState, List.foldl_append]

theorem endState_rule : ∀ lr ∈ t7, ∀ q : Fin 16, endState q lr.1 = endState q lr.2 := by
  unfold t7 ruleA ruleB ruleD
  decide +kernel

/-- A rewrite step of T7 lifts to the labelling from any incoming
residue. -/
theorem step_label {u v : List Sym} (q : Fin 16) (h : Step t7 u v) :
    Step (labelRules t7) (labelWord q u) (labelWord q v) := by
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := h
  refine ⟨labelWord (endState q p) l, labelWord (endState q p) r, labelWord q p,
    labelWord (endState (endState q p) l) s, ?_, ?_, ?_⟩
  · exact mem_labelRules.mpr ⟨l, r, endState q p, hm, rfl, rfl⟩
  · subst hu
    simp [labelWord_append]
  · subst hv
    have := endState_rule (l, r) hm (endState q p)
    simp only at this
    simp [labelWord_append, this]

theorem terminates_of_labelRules (h : Terminates (labelRules t7)) : Terminates t7 := by
  rintro ⟨w, hw⟩
  exact h ⟨fun n => labelWord 0 (w n), fun n => step_label 0 (hw n)⟩

/-! Digit words, values and the shape `L w R` -/

/-- Marker-free words. -/
def Digits (w : List Sym) : Prop := ∀ a ∈ w, a ≠ Sym.L ∧ a ≠ Sym.R

instance (w : List Sym) : Decidable (Digits w) := by
  unfold Digits
  infer_instance

theorem digits_append {u v : List Sym} : Digits (u ++ v) ↔ Digits u ∧ Digits v := by
  unfold Digits
  exact List.forall_mem_append

theorem digits_cons {a : Sym} {w : List Sym} :
    Digits (a :: w) ↔ (a ≠ Sym.L ∧ a ≠ Sym.R) ∧ Digits w := by
  unfold Digits
  exact List.forall_mem_cons

/-- The word `L w R`. -/
def Sh (w : List Sym) : List Sym :=
  Sym.L :: (w ++ [Sym.R])

/-- The value map of a letter; `L` resets to 1 and `R` is the identity. -/
def ev : Sym → ℕ → ℕ
  | .f, x => 2 * x
  | .t, x => 2 * x + 1
  | .d0, x => 3 * x
  | .d1, x => 3 * x + 1
  | .d2, x => 3 * x + 2
  | .L, _ => 1
  | .R, x => x

/-- The value of a digit word read from the leading constant `1`. -/
def num (w : List Sym) : ℕ :=
  wt ev w 1

theorem num_append (u v : List Sym) : num (u ++ v) = wt ev v (num u) := by
  simp [num, wt_append]

theorem le_wt {w : List Sym} (hw : Digits w) (x : ℕ) : x ≤ wt ev w x := by
  induction w generalizing x with
  | nil => exact le_rfl
  | cons a w ih =>
    obtain ⟨⟨h1, h2⟩, hw⟩ := digits_cons.mp hw
    refine le_trans ?_ (ih hw _)
    cases a <;> first | exact absurd rfl h1 | (simp [ev] <;> omega)

theorem one_le_num {w : List Sym} (hw : Digits w) : 1 ≤ num w :=
  le_wt hw 1

theorem ruleA_props : ∀ lr ∈ ruleA, Digits lr.1 ∧ lr.1 ≠ [] ∧ Digits lr.2 := by
  unfold ruleA
  decide

theorem ruleA_val : ∀ lr ∈ ruleA, ∀ x, wt ev lr.1 x = wt ev lr.2 x := by
  rintro ⟨l, r⟩ h x
  simp only [ruleA, Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq] at h
  rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;>
    simp [wt, ev] <;> omega

theorem ruleB_props : ∀ lr ∈ ruleB, ∃ l₁ r₁ : List Sym, lr.1 = Sym.L :: l₁ ∧
    lr.2 = Sym.L :: r₁ ∧ Digits l₁ ∧ l₁ ≠ [] ∧ Digits r₁ := by
  rintro ⟨l, r⟩ h
  simp only [ruleB, Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq] at h
  rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;>
    exact ⟨_, _, rfl, rfl, by decide, by decide, by decide⟩

theorem ruleB_val : ∀ lr ∈ ruleB, ∀ x, wt ev lr.1 x = wt ev lr.2 x := by
  rintro ⟨l, r⟩ h x
  simp only [ruleB, Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq] at h
  rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> simp [wt, ev]

theorem ruleD_props : ∀ lr ∈ ruleD, ∃ l₀ r₀ : List Sym, lr.1 = l₀ ++ [Sym.R] ∧
    lr.2 = r₀ ++ [Sym.R] ∧ Digits l₀ ∧ l₀ ≠ [] ∧ Digits r₀ := by
  rintro ⟨l, r⟩ h
  simp only [ruleD, Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq] at h
  rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact ⟨[.f], [], rfl, rfl, by decide, by decide, by decide⟩
  · exact ⟨[.f, .f, .t], [.d0, .t, .f], rfl, rfl, by decide, by decide, by decide⟩
  · exact ⟨[.f, .t, .t], [.d1, .f, .t], rfl, rfl, by decide, by decide, by decide⟩
  · exact ⟨[.t, .f, .t], [.d2, .f, .f], rfl, rfl, by decide, by decide, by decide⟩

/-! Locating a rewrite inside `L w R` -/

theorem suffix_R {x w s x₀ : List Sym} {z : Sym} (hx : x = x₀ ++ [z]) (hz : z ≠ Sym.R)
    (h : x ++ s = w ++ [Sym.R]) : ∃ s', s = s' ++ [Sym.R] ∧ w = x ++ s' := by
  rcases List.append_eq_append_iff.mp h.symm with ⟨a', ha1, ha2⟩ | ⟨c', hc1, hc2⟩
  · rcases a' with _ | ⟨b, a''⟩
    · simp at ha2
      exact ⟨[], by simp [← ha2], by simpa using ha1.symm⟩
    · simp at ha2
      obtain ⟨hb, ha'', -⟩ := ha2
      subst ha''
      subst hx
      have := List.append_inj' ha1 rfl
      have hzb : z = b := by simpa using this.2
      exact absurd (hzb.trans hb.symm) hz
  · exact ⟨c', hc2, hc1⟩

theorem first_R {x a s : List Sym} (ha : Sym.R ∉ a) (h : x ++ Sym.R :: s = a ++ [Sym.R]) :
    x = a ∧ s = [] := by
  induction x generalizing a with
  | nil =>
    cases a with
    | nil => simpa using h
    | cons c a' =>
      simp at h
      exact absurd (by simp [h.1]) ha
  | cons y x ih =>
    cases a with
    | nil => simp at h
    | cons c a' =>
      simp at h
      obtain ⟨rfl, h2⟩ := h
      have := ih (a := a') (fun hm => ha (List.mem_cons_of_mem _ hm)) (by simpa using h2)
      simpa using this

theorem sh_loc_digits {w p l s : List Sym} (hl : Digits l) (hl0 : l ≠ [])
    (h : p ++ l ++ s = Sh w) : ∃ p' s', p = Sym.L :: p' ∧ s = s' ++ [Sym.R] ∧ w = p' ++ l ++ s' := by
  unfold Sh at h
  cases p with
  | nil =>
    cases l with
    | nil => exact absurd rfl hl0
    | cons a l' =>
      simp at h
      exact absurd h.1 (hl a (by simp)).1
  | cons c p' =>
    simp at h
    obtain ⟨rfl, h⟩ := h
    obtain ⟨l₀, b, rfl⟩ := List.eq_nil_or_concat' l |>.resolve_left hl0
    have hb := (hl b (by simp)).2
    obtain ⟨s', hs, hw'⟩ := suffix_R (x := p' ++ (l₀ ++ [b])) (x₀ := p' ++ l₀) (z := b)
      (by simp) hb (by simpa using h)
    exact ⟨p', s', rfl, hs, by simpa using hw'⟩

theorem sh_loc_B {w p l₁ s : List Sym} (hw : Digits w) (hl : Digits l₁) (hl0 : l₁ ≠ [])
    (h : p ++ (Sym.L :: l₁) ++ s = Sh w) : p = [] ∧ ∃ s', s = s' ++ [Sym.R] ∧ w = l₁ ++ s' := by
  unfold Sh at h
  cases p with
  | nil =>
    simp at h
    obtain ⟨l₀, b, rfl⟩ := List.eq_nil_or_concat' l₁ |>.resolve_left hl0
    have hb := (hl b (by simp)).2
    obtain ⟨s', hs, hw'⟩ := suffix_R (x := l₀ ++ [b]) (x₀ := l₀) (z := b) rfl hb h
    exact ⟨rfl, s', hs, hw'⟩
  | cons c p' =>
    exfalso
    simp at h
    obtain ⟨rfl, h⟩ := h
    have hm : Sym.L ∈ w ++ [Sym.R] := by
      rw [← h]
      simp
    rcases List.mem_append.mp hm with hm | hm
    · exact (hw _ hm).1 rfl
    · simp at hm

theorem sh_loc_D {w p l₀ s : List Sym} (hw : Digits w) (hl : Digits l₀) (hl0 : l₀ ≠ [])
    (h : p ++ (l₀ ++ [Sym.R]) ++ s = Sh w) : s = [] ∧ ∃ p', p = Sym.L :: p' ∧ w = p' ++ l₀ := by
  unfold Sh at h
  have h' : (p ++ l₀) ++ Sym.R :: s = (Sym.L :: w) ++ [Sym.R] := by
    simpa using h
  have hR : Sym.R ∉ Sym.L :: w := by
    intro hm
    rcases List.mem_cons.mp hm with hm | hm
    · simp at hm
    · exact (hw _ hm).2 rfl
  obtain ⟨h1, h2⟩ := first_R hR h'
  refine ⟨h2, ?_⟩
  cases p with
  | nil =>
    cases l₀ with
    | nil => exact absurd rfl hl0
    | cons a l' =>
      simp at h1
      exact absurd h1.1 (hl a (by simp)).1
  | cons c p' =>
    simp at h1
    obtain ⟨rfl, h1⟩ := h1
    exact ⟨p', rfl, h1.symm⟩

theorem wt_cons {α : Type} (I : α → ℕ → ℕ) (a : α) (w : List α) (x : ℕ) :
    wt I (a :: w) x = wt I w (I a x) := rfl

theorem step_AB_Sh {w v : List Sym} (hw : Digits w) (h : Step (ruleA ∪ ruleB) (Sh w) v) :
    ∃ w', Digits w' ∧ v = Sh w' ∧ num w' = num w := by
  rcases step_union.mp h with h | h
  · obtain ⟨l, r, p, s, hm, hu, hv⟩ := h
    obtain ⟨hl, hl0, hr⟩ := ruleA_props (l, r) hm
    obtain ⟨p', s', rfl, rfl, rfl⟩ := sh_loc_digits hl hl0 hu.symm
    rw [digits_append, digits_append] at hw
    refine ⟨p' ++ r ++ s', ?_, ?_, ?_⟩
    · rw [digits_append, digits_append]
      exact ⟨⟨hw.1.1, hr⟩, hw.2⟩
    · unfold Sh
      simpa using hv
    · simp only [num_append]
      rw [ruleA_val (l, r) hm]
  · obtain ⟨l, r, p, s, hm, hu, hv⟩ := h
    obtain ⟨l₁, r₁, hl, hr, hl1, hl0, hr1⟩ := ruleB_props (l, r) hm
    have hval := ruleB_val (l, r) hm 0
    simp only at hl hr hval
    subst hl hr
    obtain ⟨rfl, s', rfl, rfl⟩ := sh_loc_B hw hl1 hl0 hu.symm
    rw [digits_append] at hw
    refine ⟨r₁ ++ s', digits_append.mpr ⟨hr1, hw.2⟩, ?_, ?_⟩
    · unfold Sh
      simpa using hv
    · simp only [num_append]
      simp only [num, wt_cons, ev] at hval ⊢
      rw [hval]

theorem step_D_Sh {w v : List Sym} (hw : Digits w) (h : Step ruleD (Sh w) v) :
    ∃ w', Digits w' ∧ v = Sh w' ∧
      (num w' = collatzT (num w) ∧ 2 ≤ num w ∧ num w % 8 ≠ 7) := by
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := h
  have aux : ∀ l₀ r₀ : List Sym, Digits l₀ → l₀ ≠ [] → Digits r₀ →
      l = l₀ ++ [Sym.R] → r = r₀ ++ [Sym.R] →
      ∃ p', Digits p' ∧ w = p' ++ l₀ ∧ v = Sh (p' ++ r₀) := by
    intro l₀ r₀ hl hl0 hr hl' hr'
    subst hl' hr'
    obtain ⟨rfl, p', rfl, hw'⟩ := sh_loc_D hw hl hl0 hu.symm
    subst hw'
    refine ⟨p', (digits_append.mp hw).1, rfl, ?_⟩
    unfold Sh
    simpa using hv
  simp only [ruleD, Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq] at hm
  rcases hm with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · obtain ⟨p', hp', rfl, rfl⟩ := aux [.f] [] (by decide) (by decide) (by decide) rfl rfl
    have h1 := one_le_num hp'
    have e1 : num (p' ++ [Sym.f]) = 2 * num p' := by simp [num_append, wt, ev]
    have e2 : num (p' ++ []) = num p' := by simp
    refine ⟨p' ++ [], digits_append.mpr ⟨hp', by decide⟩, rfl, ?_, ?_, ?_⟩
    · rw [e1, e2, collatzT_of_even (by omega)]
      omega
    · omega
    · omega
  · obtain ⟨p', hp', rfl, rfl⟩ := aux [.f, .f, .t] [.d0, .t, .f] (by decide) (by decide)
      (by decide) rfl rfl
    have h1 := one_le_num hp'
    have e1 : num (p' ++ [Sym.f, Sym.f, Sym.t]) = 8 * num p' + 1 := by
      simp [num_append, wt, ev]; omega
    have e2 : num (p' ++ [Sym.d0, Sym.t, Sym.f]) = 12 * num p' + 2 := by
      simp [num_append, wt, ev]; omega
    refine ⟨_, digits_append.mpr ⟨hp', by decide⟩, rfl, ?_, ?_, ?_⟩
    · rw [e1, e2, collatzT_of_odd (by omega)]
      omega
    · omega
    · omega
  · obtain ⟨p', hp', rfl, rfl⟩ := aux [.f, .t, .t] [.d1, .f, .t] (by decide) (by decide)
      (by decide) rfl rfl
    have h1 := one_le_num hp'
    have e1 : num (p' ++ [Sym.f, Sym.t, Sym.t]) = 8 * num p' + 3 := by
      simp [num_append, wt, ev]; omega
    have e2 : num (p' ++ [Sym.d1, Sym.f, Sym.t]) = 12 * num p' + 5 := by
      simp [num_append, wt, ev]; omega
    refine ⟨_, digits_append.mpr ⟨hp', by decide⟩, rfl, ?_, ?_, ?_⟩
    · rw [e1, e2, collatzT_of_odd (by omega)]
      omega
    · omega
    · omega
  · obtain ⟨p', hp', rfl, rfl⟩ := aux [.t, .f, .t] [.d2, .f, .f] (by decide) (by decide)
      (by decide) rfl rfl
    have h1 := one_le_num hp'
    have e1 : num (p' ++ [Sym.t, Sym.f, Sym.t]) = 8 * num p' + 5 := by
      simp [num_append, wt, ev]; omega
    have e2 : num (p' ++ [Sym.d2, Sym.f, Sym.f]) = 12 * num p' + 8 := by
      simp [num_append, wt, ev]; omega
    refine ⟨_, digits_append.mpr ⟨hp', by decide⟩, rfl, ?_, ?_, ?_⟩
    · rw [e1, e2, collatzT_of_odd (by omega)]
      omega
    · omega
    · omega

theorem step_Sh {w v : List Sym} (hw : Digits w) (h : Step t7 (Sh w) v) :
    ∃ w', Digits w' ∧ v = Sh w' ∧
      (Step (ruleA ∪ ruleB) (Sh w) v → num w' = num w) ∧
      (¬ Step (ruleA ∪ ruleB) (Sh w) v →
        num w' = collatzT (num w) ∧ 2 ≤ num w ∧ num w % 8 ≠ 7) := by
  by_cases hab : Step (ruleA ∪ ruleB) (Sh w) v
  · obtain ⟨w', hd, rfl, hn⟩ := step_AB_Sh hw hab
    exact ⟨w', hd, rfl, fun _ => hn, fun h' => absurd hab h'⟩
  · have h' : Step ((ruleA ∪ ruleB) ∪ ruleD) (Sh w) v := h
    have hD := (step_union.mp h').resolve_left hab
    obtain ⟨w', hd, rfl, hn⟩ := step_D_Sh hw hD
    exact ⟨w', hd, rfl, fun h'' => absurd h'' hab, fun _ => hn⟩

/-! The conjecture implies termination from every word `L w R` -/

theorem exists_trajectory (v : ℕ → ℕ) (P : ℕ → Prop)
    (hnP : ∀ n, ¬ P n → v (n + 1) = v n)
    (hP : ∀ n, P n → v (n + 1) = collatzT (v n) ∧ 2 ≤ v n ∧ v n % 8 ≠ 7)
    (hinf : ∀ n, ∃ m, n ≤ m ∧ P m) :
    ∃ x, 0 < x ∧ (∀ k, collatzT^[k] x ≠ 1) ∧ ∀ k, collatzT^[k] x % 8 ≠ 7 := by
  classical
  let nxt : ℕ → ℕ := fun n => Nat.find (hinf n)
  have hnxt1 : ∀ n, n ≤ nxt n ∧ P (nxt n) := fun n => Nat.find_spec (hinf n)
  have hnxt2 : ∀ n m, n ≤ m → m < nxt n → ¬ P m :=
    fun n m h1 h2 h3 => Nat.find_min (hinf n) h2 ⟨h1, h3⟩
  have hconst : ∀ n k, n + k ≤ nxt n → v (n + k) = v n := by
    intro n k
    induction k with
    | zero => intro _; rfl
    | succ k ih =>
      intro h
      rw [← ih (by omega), ← add_assoc]
      exact hnP _ (hnxt2 n (n + k) (by omega) (by omega))
  have hv : ∀ n, v (nxt n) = v n := by
    intro n
    have := hconst n (nxt n - n) (by have := (hnxt1 n).1; omega)
    rwa [show n + (nxt n - n) = nxt n by have := (hnxt1 n).1; omega] at this
  let s : ℕ → ℕ := fun j => Nat.rec (nxt 0) (fun _ sj => nxt (sj + 1)) j
  have hPs : ∀ j, P (s j) := by
    intro j
    cases j <;> exact (hnxt1 _).2
  have hs : ∀ j, v (s (j + 1)) = collatzT (v (s j)) := by
    intro j
    have h1 : v (s (j + 1)) = v (s j + 1) := hv (s j + 1)
    rw [h1]
    exact (hP (s j) (hPs j)).1
  have hit : ∀ j, collatzT^[j] (v (s 0)) = v (s j) := by
    intro j
    induction j with
    | zero => rfl
    | succ j ih => rw [Function.iterate_succ_apply', ih, hs]
  refine ⟨v (s 0), ?_, ?_, ?_⟩
  · have := (hP (s 0) (hPs 0)).2.1
    omega
  · intro k hk
    rw [hit] at hk
    have := (hP (s k) (hPs k)).2.1
    omega
  · intro k hk
    rw [hit] at hk
    exact (hP (s k) (hPs k)).2.2 hk

theorem sh_inj {w w' : List Sym} (h : Sh w = Sh w') : w = w' := by
  unfold Sh at h
  simpa using h

theorem acc_Sh (hc : conjecture) {w : List Sym} (hw : Digits w) :
    Acc (fun v u => Step t7 u v) (Sh w) := by
  by_contra hn
  obtain ⟨u, hu0, hu⟩ := not_acc_iff_exists_descending_chain.mp hn
  have hsh : ∀ n, ∃ w', Digits w' ∧ u n = Sh w' := by
    intro n
    induction n with
    | zero => exact ⟨w, hw, hu0⟩
    | succ n ih =>
      obtain ⟨w', hd, he⟩ := ih
      have h := hu n
      rw [he] at h
      obtain ⟨w'', hd'', he'', -⟩ := step_Sh hd h
      exact ⟨w'', hd'', he''⟩
  choose W hWd hWe using hsh
  have hstep : ∀ n, (Step (ruleA ∪ ruleB) (u n) (u (n + 1)) → num (W (n + 1)) = num (W n)) ∧
      (¬ Step (ruleA ∪ ruleB) (u n) (u (n + 1)) →
        num (W (n + 1)) = collatzT (num (W n)) ∧ 2 ≤ num (W n) ∧ num (W n) % 8 ≠ 7) := by
    intro n
    have h : Step t7 (Sh (W n)) (u (n + 1)) := by
      rw [← hWe n]
      exact hu n
    obtain ⟨w', hd, he, h1, h2⟩ := step_Sh (hWd n) h
    have hw' : w' = W (n + 1) := sh_inj (he.symm.trans (hWe (n + 1)))
    subst hw'
    rw [hWe n]
    exact ⟨h1, h2⟩
  obtain ⟨x, hx0, hx1, hx7⟩ := exists_trajectory (fun n => num (W n))
    (fun n => ¬ Step (ruleA ∪ ruleB) (u n) (u (n + 1)))
    (fun n h => (hstep n).1 (not_not.mp h)) (fun n h => (hstep n).2 h) (by
      intro n
      by_contra hne
      have hne' : ∀ m, n ≤ m → Step (ruleA ∪ ruleB) (u m) (u (m + 1)) :=
        fun m hm => not_not.mp fun hs => hne ⟨m, hm, hs⟩
      exact terminates_noD ⟨fun k => u (n + k), fun k => hne' (n + k) (by omega)⟩)
  obtain ⟨k, hk⟩ := hc x hx0 hx1
  exact hx7 k hk

/-! Cutting a word at a marker -/

theorem t7_props : ∀ lr ∈ t7, lr.1 ≠ [] ∧ lr.2 ≠ [] ∧ (∀ a ∈ lr.1.tail, a ≠ Sym.L) ∧
    (∀ a ∈ lr.1.dropLast, a ≠ Sym.R) ∧ (lr.1.head? = some Sym.L → lr.2.head? = some Sym.L) ∧
    (lr.1.getLast? = some Sym.R → lr.2.getLast? = some Sym.R) := by
  unfold t7 ruleA ruleB ruleD
  decide +kernel

/-- No rule of T7 straddles the position between `x` and `y`: `x` ends
with `R`, or `y` begins with `L`, or one of them is empty. -/
def CutOK (x y : List Sym) : Prop :=
  x = [] ∨ y = [] ∨ (∃ x₀, x = x₀ ++ [Sym.R]) ∨ ∃ y₀, y = Sym.L :: y₀

theorem step_nil {w : List Sym} (h : Step t7 [] w) : False := by
  obtain ⟨l, r, p, s, hm, hu, -⟩ := h
  have := (t7_props (l, r) hm).1
  simp_all

theorem step_cut {x y w : List Sym} (hc : CutOK x y) (h : Step t7 (x ++ y) w) :
    (∃ x', Step t7 x x' ∧ w = x' ++ y) ∨ (∃ y', Step t7 y y' ∧ w = x ++ y') := by
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := h
  obtain ⟨hl0, -, hL, hR, -, -⟩ := t7_props (l, r) hm
  simp only at hl0 hL hR
  have e : p ++ (l ++ s) = x ++ y := by rw [← List.append_assoc]; exact hu.symm
  rcases List.append_eq_append_iff.mp e with ⟨a', hx, hls⟩ | ⟨c', hp, hy⟩
  · rcases List.append_eq_append_iff.mp hls with ⟨a'', ha, hs⟩ | ⟨c'', hl, hy⟩
    · refine Or.inl ⟨p ++ r ++ a'', ⟨l, r, p, a'', hm, ?_, rfl⟩, ?_⟩
      · rw [hx, ha]; simp
      · rw [hv, hs]; simp
    · by_cases ha' : a' = []
      · subst ha'
        simp only [List.append_nil] at hx hl
        subst hx hl
        exact Or.inr ⟨r ++ s, ⟨l, r, [], s, hm, by simp [hy], rfl⟩, by simp [hv]⟩
      · by_cases hc'' : c'' = []
        · subst hc''
          simp only [List.append_nil] at hl hy
          subst hy hl
          exact Or.inl ⟨p ++ r, ⟨l, r, p, [], hm, by simp [hx], by simp⟩, by simp [hv]⟩
        · exfalso
          rcases hc with hc | hc | ⟨x₀, hc⟩ | ⟨y₀, hc⟩
          · rw [hc] at hx
            exact ha' (List.append_eq_nil_iff.mp hx.symm).2
          · rw [hc] at hy
            exact hc'' (List.append_eq_nil_iff.mp hy.symm).1
          · obtain ⟨a₀, z, rfl⟩ := List.eq_nil_or_concat' a' |>.resolve_left ha'
            have h1 : p ++ a₀ ++ [z] = x₀ ++ [Sym.R] := by
              rw [← hc, hx]; simp
            have hz : z = Sym.R := by
              have := (List.append_inj' h1 rfl).2
              simpa using this
            subst hz
            apply hR Sym.R _ rfl
            rw [hl, List.dropLast_append_of_ne_nil hc'']
            simp
          · obtain ⟨b, a₀, rfl⟩ := List.exists_cons_of_ne_nil ha'
            obtain ⟨d, c₀, rfl⟩ := List.exists_cons_of_ne_nil hc''
            rw [hc] at hy
            simp only [List.cons_append, List.cons.injEq] at hy
            obtain ⟨rfl, -⟩ := hy
            apply hL Sym.L _ rfl
            rw [hl]
            simp
  · exact Or.inr ⟨c' ++ r ++ s, ⟨l, r, c', s, hm, by rw [hy]; simp, rfl⟩, by
      rw [hv, hp]; simp⟩

theorem step_head {y y' : List Sym} {y₀ : List Sym} (hy : y = Sym.L :: y₀) (h : Step t7 y y') :
    ∃ y₁, y' = Sym.L :: y₁ := by
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := h
  obtain ⟨hl0, hr0, -, -, hh, -⟩ := t7_props (l, r) hm
  simp only at hl0 hr0 hh
  cases p with
  | nil =>
    obtain ⟨a, l', rfl⟩ := List.exists_cons_of_ne_nil hl0
    obtain ⟨b, r', rfl⟩ := List.exists_cons_of_ne_nil hr0
    simp [hy] at hu
    have := hh (by simp [hu.1])
    simp at this
    exact ⟨r' ++ s, by simp [hv, this]⟩
  | cons c p' =>
    simp [hy] at hu
    exact ⟨p' ++ r ++ s, by simp [hv, hu.1]⟩

theorem step_last {x x' : List Sym} {x₀ : List Sym} (hx : x = x₀ ++ [Sym.R]) (h : Step t7 x x') :
    ∃ x₁, x' = x₁ ++ [Sym.R] := by
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := h
  obtain ⟨hl0, hr0, -, -, -, hh⟩ := t7_props (l, r) hm
  simp only at hl0 hr0 hh
  rcases List.eq_nil_or_concat' s with hs | ⟨s₀, z, hs⟩
  · subst hs
    obtain ⟨l₀, z, rfl⟩ := List.eq_nil_or_concat' l |>.resolve_left hl0
    obtain ⟨r₀, z', rfl⟩ := List.eq_nil_or_concat' r |>.resolve_left hr0
    have h1 : (p ++ l₀) ++ [z] = x₀ ++ [Sym.R] := by rw [← hx, hu]; simp
    have hz : z = Sym.R := by simpa using (List.append_inj' h1 rfl).2
    subst hz
    have := hh (by simp)
    simp at this
    subst this
    exact ⟨p ++ r₀, by simp [hv]⟩
  · subst hs
    have h1 : (p ++ l ++ s₀) ++ [z] = x₀ ++ [Sym.R] := by rw [← hx, hu]; simp
    have hz : z = Sym.R := by simpa using (List.append_inj' h1 rfl).2
    subst hz
    exact ⟨p ++ r ++ s₀, by simp [hv]⟩

theorem cutOK_left {x x' y : List Sym} (hc : CutOK x y) (h : Step t7 x x') : CutOK x' y := by
  rcases hc with hc | hc | ⟨x₀, hc⟩ | hc
  · subst hc
    exact (step_nil h).elim
  · exact Or.inr (Or.inl hc)
  · exact Or.inr (Or.inr (Or.inl (step_last hc h)))
  · exact Or.inr (Or.inr (Or.inr hc))

theorem cutOK_right {x y y' : List Sym} (hc : CutOK x y) (h : Step t7 y y') : CutOK x y' := by
  rcases hc with hc | hc | hc | ⟨y₀, hc⟩
  · exact Or.inl hc
  · subst hc
    exact (step_nil h).elim
  · exact Or.inr (Or.inr (Or.inl hc))
  · exact Or.inr (Or.inr (Or.inr (step_head hc h)))

theorem acc_append {x y : List Sym} (hx : Acc (fun v u => Step t7 u v) x)
    (hy : Acc (fun v u => Step t7 u v) y) (hc : CutOK x y) :
    Acc (fun v u => Step t7 u v) (x ++ y) := by
  induction hx generalizing y with
  | intro x hx ihx =>
    induction hy with
    | intro y hy ihy =>
      refine Acc.intro _ fun w hw => ?_
      rcases step_cut hc hw with ⟨x', hx', rfl⟩ | ⟨y', hy', rfl⟩
      · exact ihx x' hx' (Acc.intro y hy) (cutOK_left hc hx')
      · exact ihy y' hy' (cutOK_right hc hy')

theorem acc_of_embed {α : Type} {S : Finset (List α × List α)} (a b u : List α)
    (h : Acc (fun v u => Step S u v) (a ++ u ++ b)) : Acc (fun v u => Step S u v) u := by
  have h1 := InvImage.accessible (fun u => a ++ u ++ b) h
  exact Subrelation.accessible (fun {v u} hs => step_context a b hs) h1

theorem split_marker (u : List Sym) :
    Digits u ∨ ∃ a b : List Sym, ∃ m : Sym, Digits a ∧ (m = Sym.L ∨ m = Sym.R) ∧ u = a ++ m :: b := by
  induction u with
  | nil => exact Or.inl (by simp [Digits])
  | cons c u ih =>
    by_cases hc : c = Sym.L ∨ c = Sym.R
    · exact Or.inr ⟨[], u, c, by simp [Digits], hc, rfl⟩
    · push Not at hc
      rcases ih with hd | ⟨a, b, m, ha, hm, rfl⟩
      · exact Or.inl (digits_cons.mpr ⟨hc, hd⟩)
      · exact Or.inr ⟨c :: a, b, m, digits_cons.mpr ⟨hc, ha⟩, hm, rfl⟩

/-- Termination from every word `L w R` gives termination from every word. -/
theorem acc_all (H : ∀ w, Digits w → Acc (fun v u => Step t7 u v) (Sh w)) (u : List Sym) :
    Acc (fun v u => Step t7 u v) u := by
  have key : ∀ n (u : List Sym), u.length = n → Acc (fun v u => Step t7 u v) u := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro u hn
      have embed : ∀ (a b x : List Sym) (w : List Sym), Digits w →
          a ++ x ++ b = Sh w → Acc (fun v u => Step t7 u v) x := by
        intro a b x w hw he
        exact acc_of_embed a b x (he ▸ H w hw)
      rcases split_marker u with hd | ⟨a, b, m, ha, hm, rfl⟩
      · exact embed [Sym.L] [Sym.R] u u hd (by simp [Sh])
      · rcases hm with rfl | rfl
        · by_cases ha0 : a = []
          · subst ha0
            rcases split_marker b with hd | ⟨a₂, b₂, m₂, ha₂, hm₂, rfl⟩
            · exact embed [] [Sym.R] _ b hd (by simp [Sh])
            · rcases hm₂ with rfl | rfl
              · have hx : Acc (fun v u => Step t7 u v) (Sym.L :: a₂) :=
                  embed [] [Sym.R] _ a₂ ha₂ (by simp [Sh])
                have hy : Acc (fun v u => Step t7 u v) (Sym.L :: b₂) :=
                  ih (b₂.length + 1) (by simp at hn; omega) _ rfl
                have := acc_append hx hy (Or.inr (Or.inr (Or.inr ⟨b₂, rfl⟩)))
                simpa using this
              · have hx : Acc (fun v u => Step t7 u v) (Sh a₂) := H a₂ ha₂
                have hy : Acc (fun v u => Step t7 u v) b₂ :=
                  ih b₂.length (by simp at hn; omega) _ rfl
                have := acc_append hx hy (Or.inr (Or.inr (Or.inl ⟨Sym.L :: a₂, by simp [Sh]⟩)))
                simpa [Sh] using this
          · have hx : Acc (fun v u => Step t7 u v) a := embed [Sym.L] [Sym.R] _ a ha (by simp [Sh])
            have hy : Acc (fun v u => Step t7 u v) (Sym.L :: b) :=
              ih (b.length + 1) (by
                have : 0 < a.length := List.length_pos_of_ne_nil ha0
                simp at hn; omega) _ rfl
            exact acc_append hx hy (Or.inr (Or.inr (Or.inr ⟨b, rfl⟩)))
        · have hx : Acc (fun v u => Step t7 u v) (a ++ [Sym.R]) :=
            embed [Sym.L] [] _ a ha (by simp [Sh])
          have hy : Acc (fun v u => Step t7 u v) b :=
            ih b.length (by simp at hn; omega) _ rfl
          have := acc_append hx hy (Or.inr (Or.inr (Or.inl ⟨a, rfl⟩)))
          simpa using this
  exact key _ u rfl

theorem terminates_of_conjecture (hc : conjecture) : Terminates t7 := by
  rw [terminates_iff_wf]
  exact ⟨acc_all (fun w hw => acc_Sh hc hw)⟩

/-! Termination of T7 implies the conjecture -/

/-- The canonical binary numeral: the binary digits below the leading 1. -/
def bits (n : ℕ) : List Sym :=
  if _h : n ≤ 1 then [] else bits (n / 2) ++ [if n % 2 = 0 then Sym.f else Sym.t]
termination_by n
decreasing_by omega

theorem bits_of_le {n : ℕ} (h : n ≤ 1) : bits n = [] := by
  rw [bits]
  simp [h]

theorem bits_of_ge {n : ℕ} (h : 2 ≤ n) :
    bits n = bits (n / 2) ++ [if n % 2 = 0 then Sym.f else Sym.t] := by
  rw [bits]
  simp [show ¬ n ≤ 1 by omega]

theorem bits_double {n : ℕ} (h : 1 ≤ n) : bits (2 * n) = bits n ++ [Sym.f] := by
  rw [bits_of_ge (by omega), show 2 * n / 2 = n by omega]
  simp

theorem bits_double_succ {n : ℕ} (h : 1 ≤ n) : bits (2 * n + 1) = bits n ++ [Sym.t] := by
  rw [bits_of_ge (by omega), show (2 * n + 1) / 2 = n by omega]
  simp [Nat.add_mod]

theorem digits_bits (n : ℕ) : Digits (bits n) := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases h : n ≤ 1
    · rw [bits_of_le h]
      simp [Digits]
    · rw [bits_of_ge (by omega)]
      refine digits_append.mpr ⟨ih _ (by omega), ?_⟩
      split_ifs <;> decide

theorem num_bits {n : ℕ} (h : 1 ≤ n) : num (bits n) = n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases h1 : n ≤ 1
    · rw [bits_of_le h1]
      simp only [num, wt, List.foldl_nil]
      omega
    · rw [bits_of_ge (by omega), num_append, ih (n / 2) (by omega) (by omega)]
      split_ifs <;> simp [wt, ev] <;> omega

/-- Words of binary digits only. -/
def BinOnly (w : List Sym) : Prop := ∀ a ∈ w, a = Sym.f ∨ a = Sym.t

theorem binOnly_eq_bits {w : List Sym} (hw : BinOnly w) {n : ℕ} (hn : num w = n) :
    w = bits n := by
  induction w using List.reverseRecOn generalizing n with
  | nil =>
    simp only [num, wt, List.foldl_nil] at hn
    subst hn
    rw [bits_of_le le_rfl]
  | append_singleton w' b ih =>
    have hb : b = Sym.f ∨ b = Sym.t := hw b (by simp)
    have hw' : BinOnly w' := fun a ha => hw a (by simp [ha])
    have hd' : Digits w' := fun a ha => by
      rcases hw' a ha with rfl | rfl <;> simp
    have h1 := one_le_num hd'
    rw [num_append] at hn
    rcases hb with rfl | rfl
    · simp only [wt, ev, List.foldl_cons, List.foldl_nil] at hn
      rw [← hn, bits_double h1, ← ih hw' rfl]
    · simp only [wt, ev, List.foldl_cons, List.foldl_nil] at hn
      rw [← hn, bits_double_succ h1, ← ih hw' rfl]

theorem binOnly_bits (n : ℕ) : BinOnly (bits n) := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases h : n ≤ 1
    · rw [bits_of_le h]
      simp [BinOnly]
    · rw [bits_of_ge (by omega)]
      intro a ha
      rcases List.mem_append.mp ha with ha | ha
      · exact ih _ (by omega) a ha
      · simp at ha
        split_ifs at ha <;> simp [ha]

theorem ternary_of_digit {a : Sym} (h : a ≠ Sym.L ∧ a ≠ Sym.R) (hb : ¬ (a = Sym.f ∨ a = Sym.t)) :
    a = Sym.d0 ∨ a = Sym.d1 ∨ a = Sym.d2 := by
  obtain ⟨h1, h2⟩ := h
  cases a <;> simp_all

theorem exists_ternary {w : List Sym} (hw : Digits w) (hb : ¬ BinOnly w) :
    ∃ pre post : List Sym, ∃ d : Sym, BinOnly pre ∧ (d = Sym.d0 ∨ d = Sym.d1 ∨ d = Sym.d2) ∧
      w = pre ++ d :: post := by
  induction w with
  | nil => exact absurd (by simp [BinOnly]) hb
  | cons c w ih =>
    obtain ⟨hc, hw⟩ := digits_cons.mp hw
    by_cases hcb : c = Sym.f ∨ c = Sym.t
    · have hb' : ¬ BinOnly w := fun h => hb (by
        intro a ha
        rcases List.mem_cons.mp ha with rfl | ha
        · exact hcb
        · exact h a ha)
      obtain ⟨pre, post, d, h1, h2, h3⟩ := ih hw hb'
      refine ⟨c :: pre, post, d, ?_, h2, by simp [h3]⟩
      intro a ha
      rcases List.mem_cons.mp ha with rfl | ha
      · exact hcb
      · exact h1 a ha
    · exact ⟨[], w, c, by simp [BinOnly], ternary_of_digit hc hcb, rfl⟩

theorem binOnly_of_normal {w : List Sym} (hw : Digits w)
    (hn : ∀ v, ¬ Step (ruleA ∪ ruleB) (Sh w) v) : BinOnly w := by
  by_contra hb
  obtain ⟨pre, post, d, hpre, hd, rfl⟩ := exists_ternary hw hb
  rcases List.eq_nil_or_concat' pre with rfl | ⟨pre', b, rfl⟩
  · -- a B rule applies at the left marker
    have : ∃ r, ([Sym.L, d], r) ∈ ruleB := by
      rcases hd with rfl | rfl | rfl
      · exact ⟨[.L, .t], by simp [ruleB]⟩
      · exact ⟨[.L, .f, .f], by simp [ruleB]⟩
      · exact ⟨[.L, .f, .t], by simp [ruleB]⟩
    obtain ⟨r, hr⟩ := this
    exact hn ([] ++ r ++ (post ++ [Sym.R])) ⟨[Sym.L, d], r, [], post ++ [Sym.R],
      Finset.mem_union_right _ hr, by simp [Sh], rfl⟩
  · -- an A rule applies at the last binary digit
    have hb' : b = Sym.f ∨ b = Sym.t := hpre b (by simp)
    have : ∃ r, ([b, d], r) ∈ ruleA := by
      rcases hb' with rfl | rfl <;> rcases hd with rfl | rfl | rfl
      · exact ⟨[.d0, .f], by simp [ruleA]⟩
      · exact ⟨[.d0, .t], by simp [ruleA]⟩
      · exact ⟨[.d1, .f], by simp [ruleA]⟩
      · exact ⟨[.d1, .t], by simp [ruleA]⟩
      · exact ⟨[.d2, .f], by simp [ruleA]⟩
      · exact ⟨[.d2, .t], by simp [ruleA]⟩
    obtain ⟨r, hr⟩ := this
    exact hn (Sym.L :: pre' ++ r ++ (post ++ [Sym.R])) ⟨[b, d], r, Sym.L :: pre',
      post ++ [Sym.R], Finset.mem_union_left _ hr, by simp [Sh], rfl⟩

theorem exists_normal {w : List Sym} (hw : Digits w) :
    ∃ w', BinOnly w' ∧ Relation.ReflTransGen (Step (ruleA ∪ ruleB)) (Sh w) (Sh w') ∧
      num w' = num w := by
  have hwf := terminates_iff_wf.mp terminates_noD
  have key : ∀ u, Acc (fun v u => Step (ruleA ∪ ruleB) u v) u → ∀ w, u = Sh w → Digits w →
      ∃ w', BinOnly w' ∧ Relation.ReflTransGen (Step (ruleA ∪ ruleB)) (Sh w) (Sh w') ∧
        num w' = num w := by
    intro u hu
    induction hu with
    | intro u _ ih =>
      intro w hw hd
      subst hw
      by_cases hs : ∃ v, Step (ruleA ∪ ruleB) (Sh w) v
      · obtain ⟨v, hv⟩ := hs
        obtain ⟨w₂, hd₂, rfl, hn⟩ := step_AB_Sh hd hv
        obtain ⟨w', hb, hr, hn'⟩ := ih (Sh w₂) hv w₂ rfl hd₂
        exact ⟨w', hb, Relation.ReflTransGen.head hv hr, hn'.trans hn⟩
      · push Not at hs
        exact ⟨w, binOnly_of_normal hd hs, Relation.ReflTransGen.refl, rfl⟩
  exact key _ (hwf.apply _) w rfl hw

/-- One dynamic step from a numeral followed by normalization is a
nonempty derivation to the numeral of the next value. -/
theorem dstep_numeral {x : ℕ} (p l₀ r₀ : List Sym)
    (hm : (l₀ ++ [Sym.R], r₀ ++ [Sym.R]) ∈ ruleD) (hb : bits x = p ++ l₀)
    (hd : Digits (p ++ r₀)) (hn : num (p ++ r₀) = collatzT x) :
    Relation.TransGen (Step t7) (Sh (bits x)) (Sh (bits (collatzT x))) := by
  have hstep : Step t7 (Sh (bits x)) (Sh (p ++ r₀)) :=
    ⟨l₀ ++ [Sym.R], r₀ ++ [Sym.R], Sym.L :: p, [], by
      unfold t7
      exact Finset.mem_union_right _ hm, by simp [Sh, hb], by simp [Sh]⟩
  obtain ⟨w', hbin, hr, hnum⟩ := exists_normal hd
  have hpos : 1 ≤ collatzT x := by
    have := one_le_num hd
    omega
  have hw' : w' = bits (collatzT x) := binOnly_eq_bits hbin (by rw [hnum, hn])
  subst hw'
  refine Relation.TransGen.head' hstep ?_
  refine Relation.ReflTransGen.mono (r := Step (ruleA ∪ ruleB)) (p := Step t7)
    (fun a b h => ?_) _ _ hr
  unfold t7
  exact step_mono Finset.subset_union_left h

theorem numeral_step {x : ℕ} (hx : 2 ≤ x) (h7 : x % 8 ≠ 7) (h3 : x ≠ 3) (h5 : x ≠ 5) :
    Relation.TransGen (Step t7) (Sh (bits x)) (Sh (bits (collatzT x))) := by
  by_cases he : x % 2 = 0
  · -- an even value: the rule `fR -> R`
    have hb : bits x = bits (x / 2) ++ [Sym.f] := by
      rw [bits_of_ge hx]
      simp [he]
    have hc : collatzT x = x / 2 := collatzT_of_even he
    refine dstep_numeral (bits (x / 2)) [.f] [] (by simp [ruleD]) hb (by simpa using digits_bits _) ?_
    rw [hc]
    simpa using num_bits (n := x / 2) (by omega)
  · obtain ⟨p, hp, hxe⟩ : ∃ p, 1 ≤ p ∧ (x = 8 * p + 1 ∨ x = 8 * p + 3 ∨ x = 8 * p + 5) :=
      ⟨x / 8, by omega, by omega⟩
    have hn := num_bits hp
    have hd := digits_bits p
    rcases hxe with rfl | rfl | rfl
    · have hb : bits (8 * p + 1) = bits p ++ [Sym.f, Sym.f, Sym.t] := by
        rw [show 8 * p + 1 = 2 * (2 * (2 * p)) + 1 by ring, bits_double_succ (by omega),
          bits_double (by omega), bits_double (by omega)]
        simp
      refine dstep_numeral (bits p) [.f, .f, .t] [.d0, .t, .f] (by simp [ruleD]) hb
        (digits_append.mpr ⟨hd, by decide⟩) ?_
      rw [num_append, hn, collatzT_of_odd (by omega)]
      simp [wt, ev]
      omega
    · have hb : bits (8 * p + 3) = bits p ++ [Sym.f, Sym.t, Sym.t] := by
        rw [show 8 * p + 3 = 2 * (2 * (2 * p) + 1) + 1 by ring, bits_double_succ (by omega),
          bits_double_succ (by omega), bits_double (by omega)]
        simp
      refine dstep_numeral (bits p) [.f, .t, .t] [.d1, .f, .t] (by simp [ruleD]) hb
        (digits_append.mpr ⟨hd, by decide⟩) ?_
      rw [num_append, hn, collatzT_of_odd (by omega)]
      simp [wt, ev]
      omega
    · have hb : bits (8 * p + 5) = bits p ++ [Sym.t, Sym.f, Sym.t] := by
        rw [show 8 * p + 5 = 2 * (2 * (2 * p + 1)) + 1 by ring, bits_double_succ (by omega),
          bits_double (by omega), bits_double_succ (by omega)]
        simp
      refine dstep_numeral (bits p) [.t, .f, .t] [.d2, .f, .f] (by simp [ruleD]) hb
        (digits_append.mpr ⟨hd, by decide⟩) ?_
      rw [num_append, hn, collatzT_of_odd (by omega)]
      simp [wt, ev]
      omega

theorem collatzT_pos {n : ℕ} (h : 0 < n) : 0 < collatzT n := by
  unfold collatzT
  split_ifs <;> omega

theorem iter_pos {n : ℕ} (h : 0 < n) : ∀ k : ℕ, 0 < collatzT^[k] n
  | 0 => h
  | k + 1 => by
    rw [Function.iterate_succ_apply']
    exact collatzT_pos (iter_pos h k)

theorem false_of_transGen {α : Type} {S : Finset (List α × List α)} (hS : Terminates S)
    (a : ℕ → List α) (h : ∀ k, Relation.TransGen (Step S) (a k) (a (k + 1))) : False := by
  have hwf := (terminates_iff_wf.mp hS).transGen
  exact (wellFounded_iff_isEmpty_descending_chain.mp hwf).false
    ⟨a, fun k => Relation.transGen_swap.mpr (h k)⟩

theorem conjecture_of_terminates (hT : Terminates t7) : conjecture := by
  intro n hn hnc
  by_contra hno
  have hno' : ∀ k, collatzT^[k] n % 8 ≠ 7 := fun k hk => hno ⟨k, hk⟩
  have hge : ∀ k, 2 ≤ collatzT^[k] n := fun k => by
    have := iter_pos hn k
    have := hnc k
    omega
  refine false_of_transGen hT (fun k => Sh (bits (collatzT^[k] n))) (fun k => ?_)
  have h3 : collatzT^[k] n ≠ 3 := by
    intro h
    apply hnc (5 + k)
    rw [Function.iterate_add_apply, h]
    decide
  have h5 : collatzT^[k] n ≠ 5 := by
    intro h
    apply hnc (4 + k)
    rw [Function.iterate_add_apply, h]
    decide
  have := numeral_step (hge k) (hno' k) h3 h5
  simpa [Function.iterate_succ_apply'] using this

end Collatz.L1200

namespace Collatz.L1200

theorem claim : statement := by
  unfold statement equivalence labelledEquivalence remainders
  exact ⟨⟨conjecture_of_terminates, terminates_of_conjecture⟩,
    ⟨fun h => conjecture_of_terminates (terminates_of_labelRules h),
      fun h => terminates_labelRules (terminates_of_conjecture h)⟩,
    labelledSize_proof, terminates_noB, terminates_noD,
    terminates_labelRules terminates_noB, terminates_labelRules terminates_noD⟩

end Collatz.L1200
