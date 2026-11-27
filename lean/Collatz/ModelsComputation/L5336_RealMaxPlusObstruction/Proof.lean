/-
Collatz/ModelsComputation/L5336_RealMaxPlusObstruction/Proof.lean -- proof of claim L5336.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Walks: a weighted digit graph is handled through walks (`IsWalk`,
  `walkWeight`, `walkEnd`, `labels`) with their append laws; a walk of
  at least `|V|` steps has a closed subwalk (`exists_split`).
* The tensor graph: vertices `Fin d × ZMod 3` carry the actual residue
  of the numeral read so far (`rawEdge`, `walkEnd_snd`,
  `wordValue_zmod`); trimming to accessible and coaccessible vertices
  gives `relEdge`. `W` is bounded below by every accepting walk
  (`value_ge`) and is attained on units by an accepting walk of the
  trimmed graph (`value_attain`).
* Spectral data: `Λ` is the maximum mean of the closed walks of length
  at most `|V|`, attained by a cycle `γ` (`exists_cycle_mean`); cycle
  removal bounds every closed walk and every walk (`closed_le`,
  `walk_le`), and the supremum of normalized walk weights is a
  potential `φ` (`exists_potential`). Properness along `2^N` forces
  `Λ > 0`.
* Integral comparison (`tight_cover`): if a word `u` had no walk of
  tight edges, every walk reading it would lose a fixed `δ > 0`. The
  pumps `value(1 p v^k s)` through `γ` (affine in `2^(lk)`,
  `numeratorWord_affine`) feed the integral inverse-period lemma L5334:
  the inverse sources have bounded end pieces around a periodic
  expansion whose period measure is close to fair Bernoulli, so their
  period contains `u` (`exists_block`, through the cylinder indicator
  `cyl`) and the middle loses `δ` linearly often
  (`normWeight_periodic`). Weakness along the inverse segment and the
  digit-length comparison (`len_upper`, `len_lower`) then contradict
  the pump's weight `Λ` per digit.
* Zero-path cover: every word read somewhere gives a vertex and prefix
  reading every continuation (`exists_universal`); a recurrent state of
  the subset automaton (`exists_recurrent`) gives two equal-length
  return words `u ≠ v`.
* Arithmetic: a residue class of the all-`u` baselines fixes `j`, and
  replacing groups `u^h` by `u^(h-1) v` (`h` the totient of the
  modulus) moves the value by `g 2^|s|` modulo `3^(K+1)`
  (`cast_swap`), so some accepted word satisfies
  `3^(K+1) | 2^j m + 1` at every depth `K` (`exists_family`).
* `claim`: the inverse source `x` of depth `K` (L5334's
  `inverse_segment`) is at least `K log2(3/2) - j - 2` digits shorter
  than `m` (`len_gain`), while `W(m) ≥ Λ |b(m)| - C₁`,
  `W(x) ≤ Λ |b(x)| + C₂` and weakness give `W(m) ≤ W(x)`; with `Λ > 0`
  this fails for large `K`.
-/
import Collatz.ModelsComputation.L5336_RealMaxPlusObstruction.Statement
import Collatz.ModelsComputation.L5334_IntegralInverseNormalPeriods.Proof

namespace Collatz.L5336

open MeasureTheory
open L5334 (wordValue numeratorWord periodDigit periodLength leadCoeff inverseSource)

/-! ## Walks in a finite labelled graph -/

section Walks

variable {V : Type}

/-- The endpoint of the walk from `x` whose steps are `s`; each step is
a digit and the vertex it reaches. -/
def walkEnd (x : V) : List (Bool × V) → V
  | [] => x
  | (_, y) :: s => walkEnd y s

/-- `s` is a walk from `x` along edges of `E`. -/
def IsWalk (E : V → Bool → V → Prop) (x : V) : List (Bool × V) → Prop
  | [] => True
  | (c, y) :: s => E x c y ∧ IsWalk E y s

/-- The total weight of the walk `s` from `x`. -/
def walkWeight (ω : V → Bool → V → ℝ) (x : V) : List (Bool × V) → ℝ
  | [] => 0
  | (c, y) :: s => ω x c y + walkWeight ω y s

/-- The digit word read along a walk. -/
def labels (s : List (Bool × V)) : List Bool :=
  s.map Prod.fst

theorem walkEnd_append (x : V) (s t : List (Bool × V)) :
    walkEnd x (s ++ t) = walkEnd (walkEnd x s) t := by
  induction s generalizing x with
  | nil => rfl
  | cons a s ih => obtain ⟨c, y⟩ := a; exact ih y

theorem isWalk_append (E : V → Bool → V → Prop) (x : V) (s t : List (Bool × V)) :
    IsWalk E x (s ++ t) ↔ IsWalk E x s ∧ IsWalk E (walkEnd x s) t := by
  induction s generalizing x with
  | nil => simp [IsWalk, walkEnd]
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    simp only [List.cons_append, IsWalk, walkEnd, ih y, and_assoc]

theorem walkWeight_append (ω : V → Bool → V → ℝ) (x : V) (s t : List (Bool × V)) :
    walkWeight ω x (s ++ t) = walkWeight ω x s + walkWeight ω (walkEnd x s) t := by
  induction s generalizing x with
  | nil => simp [walkWeight, walkEnd]
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    simp only [List.cons_append, walkWeight, walkEnd, ih y]
    ring

theorem labels_append (s t : List (Bool × V)) : labels (s ++ t) = labels s ++ labels t := by
  simp [labels]

theorem length_labels (s : List (Bool × V)) : (labels s).length = s.length := by
  simp [labels]

theorem IsWalk.mono {E E' : V → Bool → V → Prop} (hE : ∀ x c y, E x c y → E' x c y) :
    ∀ {x : V} {s : List (Bool × V)}, IsWalk E x s → IsWalk E' x s
  | _, [], _ => trivial
  | _, (_, _) :: _, ⟨h1, h2⟩ => ⟨hE _ _ _ h1, IsWalk.mono hE h2⟩

/-- Cutting a walk where its digit word is cut. -/
theorem exists_split_labels (s : List (Bool × V)) (a b : List Bool) (h : labels s = a ++ b) :
    ∃ s₁ s₂, s = s₁ ++ s₂ ∧ labels s₁ = a ∧ labels s₂ = b :=
  List.map_eq_append_iff.mp h

/-- The `k`-fold repetition of a closed walk. -/
theorem replicate_closed (E : V → Bool → V → Prop) (ω : V → Bool → V → ℝ) {x : V}
    {γ : List (Bool × V)} (hγ : IsWalk E x γ) (hc : walkEnd x γ = x) (k : ℕ) :
    IsWalk E x (List.replicate k γ).flatten ∧ walkEnd x (List.replicate k γ).flatten = x ∧
      walkWeight ω x (List.replicate k γ).flatten = k * walkWeight ω x γ ∧
      labels (List.replicate k γ).flatten = (List.replicate k (labels γ)).flatten := by
  induction k with
  | zero => simp [IsWalk, walkEnd, walkWeight, labels]
  | succ k ih =>
    obtain ⟨h1, h2, h3, h4⟩ := ih
    rw [List.replicate_succ, List.flatten_cons, isWalk_append, walkEnd_append, walkWeight_append,
      labels_append, hc, h4]
    refine ⟨⟨hγ, h1⟩, h2, ?_, by simp [List.replicate_succ]⟩
    rw [h3]; push_cast; ring

/-- A repeated vertex: the vertices `x, y_1, …, y_n` of a walk are
distinct, or the walk contains a closed subwalk of positive length. -/
theorem nodup_or_split [DecidableEq V] (x : V) (s : List (Bool × V)) :
    (x :: s.map Prod.snd).Nodup ∨ ∃ s₁ s₂ s₃, s = s₁ ++ s₂ ++ s₃ ∧ s₂ ≠ [] ∧
      walkEnd (walkEnd x s₁) s₂ = walkEnd x s₁ := by
  have hmem : ∀ (z : V) (t : List (Bool × V)) (y : V), y ∈ t.map Prod.snd →
      ∃ t₁ t₂, t = t₁ ++ t₂ ∧ t₁ ≠ [] ∧ walkEnd z t₁ = y := by
    intro z t
    induction t generalizing z with
    | nil => simp
    | cons a t ih =>
      obtain ⟨c, w⟩ := a
      intro y hy
      by_cases hyw : y = w
      · exact ⟨[(c, w)], t, rfl, by simp, by simp [walkEnd, hyw]⟩
      · have : y ∈ t.map Prod.snd := by
          simp only [List.map_cons, List.mem_cons] at hy
          rcases hy with h | h
          · exact absurd h hyw
          · exact h
        obtain ⟨t₁, t₂, h1, -, h3⟩ := ih w y this
        exact ⟨(c, w) :: t₁, t₂, by simp [h1], by simp, by simpa [walkEnd] using h3⟩
  induction s generalizing x with
  | nil => left; simp
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    rcases ih y with h | ⟨s₁, s₂, s₃, h1, h2, h3⟩
    · by_cases hx : x ∈ y :: s.map Prod.snd
      · obtain ⟨t₁, t₂, h1, h2, h3⟩ := hmem x ((c, y) :: s) x (by simpa using hx)
        exact Or.inr ⟨[], t₁, t₂, by simp [h1], h2, by simpa [walkEnd] using h3⟩
      · left
        simp only [List.map_cons]
        exact List.nodup_cons.mpr ⟨by simpa using hx, by simpa using h⟩
    · right
      exact ⟨(c, y) :: s₁, s₂, s₃, by simp [h1], h2, by simpa [walkEnd] using h3⟩

/-- A walk with at least `|V|` steps contains a closed subwalk of
positive length. -/
theorem exists_split [Fintype V] [DecidableEq V] (x : V) (s : List (Bool × V))
    (hs : Fintype.card V ≤ s.length) :
    ∃ s₁ s₂ s₃, s = s₁ ++ s₂ ++ s₃ ∧ s₂ ≠ [] ∧ walkEnd (walkEnd x s₁) s₂ = walkEnd x s₁ := by
  rcases nodup_or_split x s with h | h
  · have := h.length_le_card
    simp at this
    omega
  · exact h

end Walks

/-! ## The maximum cycle mean and a potential -/

section CycleMean

variable {V : Type} [Fintype V] [DecidableEq V] (E : V → Bool → V → Prop) (ω : V → Bool → V → ℝ)

/-- Closed walks: if every closed walk of length at most `|V|` has mean
at most `Λ`, so does every closed walk of positive length. -/
theorem closed_le {Λ : ℝ}
    (hΛ : ∀ x s, IsWalk E x s → walkEnd x s = x → 1 ≤ s.length → s.length ≤ Fintype.card V →
      walkWeight ω x s ≤ Λ * s.length) :
    ∀ x s, IsWalk E x s → walkEnd x s = x → 1 ≤ s.length → walkWeight ω x s ≤ Λ * s.length := by
  have key : ∀ L, ∀ x s, s.length = L → IsWalk E x s → walkEnd x s = x → 1 ≤ L →
      walkWeight ω x s ≤ Λ * s.length := by
    intro L
    induction L using Nat.strong_induction_on with
    | _ L ih =>
      intro x s hL hw hc h1
      by_cases hshort : L ≤ Fintype.card V
      · exact hΛ x s hw hc (by omega) (by omega)
      obtain ⟨c, y, t, rfl⟩ : ∃ c y t, s = (c, y) :: t := by
        cases s with
        | nil => simp at hL; omega
        | cons a t => exact ⟨a.1, a.2, t, rfl⟩
      simp only [List.length_cons] at hL
      obtain ⟨s₁, s₂, s₃, rfl, h2, h3⟩ := exists_split y t (by omega)
      rw [List.length_append, List.length_append] at hL
      set z := walkEnd y s₁ with hz
      obtain ⟨hxy, hw'⟩ := hw
      rw [isWalk_append, isWalk_append] at hw'
      obtain ⟨⟨hw1, hw2⟩, hw3⟩ := hw'
      rw [walkEnd_append, ← hz, h3] at hw3
      have hc' : walkEnd z s₃ = x := by
        simpa [walkEnd, walkEnd_append, ← hz, h3] using hc
      have hl2 : 1 ≤ s₂.length := List.length_pos_iff.mpr h2
      have hA := ih s₂.length (by omega) z s₂ rfl hw2 h3 hl2
      have hB := ih ((c, y) :: (s₁ ++ s₃)).length (by simp; omega) x ((c, y) :: (s₁ ++ s₃)) rfl
        ⟨hxy, (isWalk_append E y s₁ s₃).mpr ⟨hw1, hw3⟩⟩
        (by simpa [walkEnd, walkEnd_append, ← hz] using hc') (by simp)
      simp only [walkWeight, walkWeight_append, walkEnd_append, ← hz, h3, List.length_cons,
        List.length_append] at hA hB ⊢
      push_cast at hA hB ⊢
      nlinarith
  intro x s hw hc h1
  exact key _ x s rfl hw hc h1

omit [Fintype V] [DecidableEq V] in
/-- A walk on at most `M`-weight edges weighs at most `M` per step. -/
theorem walk_le_mul {M : ℝ} (hM : ∀ x c y, E x c y → ω x c y ≤ M) :
    ∀ x s, IsWalk E x s → walkWeight ω x s ≤ M * s.length := by
  intro x s
  induction s generalizing x with
  | nil => simp [walkWeight]
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    intro hw
    have h1 := hM x c y hw.1
    have h2 := ih y hw.2
    simp only [walkWeight, List.length_cons]
    push_cast
    linarith

/-- Every walk weighs at most `Λ` per step plus a constant. -/
theorem walk_le {Λ M : ℝ} (hM : ∀ x c y, E x c y → ω x c y ≤ M) (hΛM : Λ ≤ M)
    (hclosed : ∀ x s, IsWalk E x s → walkEnd x s = x → 1 ≤ s.length →
      walkWeight ω x s ≤ Λ * s.length) :
    ∀ x s, IsWalk E x s → walkWeight ω x s ≤ Λ * s.length + Fintype.card V * (M - Λ) := by
  have key : ∀ L, ∀ x s, s.length = L → IsWalk E x s →
      walkWeight ω x s ≤ Λ * s.length + Fintype.card V * (M - Λ) := by
    intro L
    induction L using Nat.strong_induction_on with
    | _ L ih =>
      intro x s hL hw
      by_cases hshort : L < Fintype.card V
      · have h1 := walk_le_mul E ω hM x s hw
        have h2 : (s.length : ℝ) ≤ Fintype.card V := by exact_mod_cast (by omega : s.length ≤ _)
        nlinarith
      obtain ⟨s₁, s₂, s₃, rfl, h2, h3⟩ := exists_split x s (by omega)
      set z := walkEnd x s₁ with hz
      rw [isWalk_append, isWalk_append] at hw
      obtain ⟨⟨hw1, hw2⟩, hw3⟩ := hw
      rw [walkEnd_append, ← hz, h3] at hw3
      have hl2 : 1 ≤ s₂.length := List.length_pos_iff.mpr h2
      have hA := hclosed z s₂ hw2 h3 hl2
      have hB := ih (s₁ ++ s₃).length (by simp at hL ⊢; omega) x (s₁ ++ s₃) rfl
        ((isWalk_append E x s₁ s₃).mpr ⟨hw1, hw3⟩)
      simp only [walkWeight_append, walkEnd_append, ← hz, h3, List.length_append] at hA hB ⊢
      push_cast at hA hB ⊢
      nlinarith
  intro x s hw
  exact key _ x s rfl hw

/-- The maximum cycle mean: given a walk with at least `|V|` steps, some
closed walk `γ` at `x₀` attains a mean `Λ` that bounds the mean of every
closed walk. -/
theorem exists_cycle_mean (hlong : ∃ x s, IsWalk E x s ∧ Fintype.card V ≤ s.length) :
    ∃ (Λ : ℝ) (x₀ : V) (γ : List (Bool × V)), IsWalk E x₀ γ ∧ walkEnd x₀ γ = x₀ ∧
      1 ≤ γ.length ∧ walkWeight ω x₀ γ = Λ * γ.length ∧
      ∀ x s, IsWalk E x s → walkEnd x s = x → 1 ≤ s.length → walkWeight ω x s ≤ Λ * s.length := by
  set S : Set (V × List (Bool × V)) := {p | IsWalk E p.1 p.2 ∧ walkEnd p.1 p.2 = p.1 ∧
    1 ≤ p.2.length ∧ p.2.length ≤ Fintype.card V} with hS
  have hfin : S.Finite := by
    refine (Set.finite_univ.prod (List.finite_length_le (Bool × V) (Fintype.card V))).subset ?_
    rintro ⟨x, s⟩ hp
    exact ⟨Set.mem_univ _, hp.2.2.2⟩
  have hne : S.Nonempty := by
    obtain ⟨x, s, hw, hl⟩ := hlong
    have hw' : IsWalk E x (s.take (Fintype.card V)) := by
      have := List.take_append_drop (Fintype.card V) s
      rw [← this, isWalk_append] at hw
      exact hw.1
    have hlt : (s.take (Fintype.card V)).length = Fintype.card V := by simp; omega
    obtain ⟨s₁, s₂, s₃, h1, h2, h3⟩ := exists_split x (s.take (Fintype.card V)) hlt.ge
    rw [h1, isWalk_append, isWalk_append] at hw'
    refine ⟨(walkEnd x s₁, s₂), hw'.1.2, h3, List.length_pos_iff.mpr h2, ?_⟩
    have := congrArg List.length h1
    simp only [List.length_append] at this
    simp only
    omega
  obtain ⟨⟨x₀, γ⟩, hγ, hmax⟩ := Set.exists_max_image S
    (fun p => walkWeight ω p.1 p.2 / p.2.length) hfin hne
  obtain ⟨hγw, hγc, hγ1, -⟩ := hγ
  have hγpos : (0 : ℝ) < γ.length := by exact_mod_cast hγ1
  refine ⟨walkWeight ω x₀ γ / γ.length, x₀, γ, hγw, hγc, hγ1, by field_simp, ?_⟩
  apply closed_le E ω
  intro x s hw hc h1 hle
  have hspos : (0 : ℝ) < s.length := by exact_mod_cast h1
  have := hmax (x, s) ⟨hw, hc, h1, hle⟩
  simp only at this
  rw [div_le_iff₀ hspos] at this
  linarith

omit [Fintype V] [DecidableEq V] in
/-- A potential: with every walk at most `Λ` per step plus `C`, a vertex
function `φ` with values in `[0, C]` makes every edge weight at most
`Λ + φ x - φ y`. -/
theorem exists_potential {Λ C : ℝ}
    (hC : ∀ x s, IsWalk E x s → walkWeight ω x s ≤ Λ * s.length + C) :
    ∃ φ : V → ℝ, (∀ v, 0 ≤ φ v ∧ φ v ≤ C) ∧ ∀ x c y, E x c y → ω x c y - Λ + φ y ≤ φ x := by
  set G : V → Set ℝ := fun v => (fun s => walkWeight ω v s - Λ * s.length) '' {s | IsWalk E v s}
  have hne : ∀ v, (G v).Nonempty := fun v => ⟨_, [], trivial, rfl⟩
  have hbdd : ∀ v, BddAbove (G v) := by
    intro v
    refine ⟨C, ?_⟩
    rintro _ ⟨s, hs, rfl⟩
    have := hC v s hs
    simp only
    linarith
  refine ⟨fun v => sSup (G v), fun v => ⟨?_, ?_⟩, ?_⟩
  · exact le_csSup (hbdd v) ⟨[], trivial, by simp [walkWeight]⟩
  · refine csSup_le (hne v) ?_
    rintro _ ⟨s, hs, rfl⟩
    have := hC v s hs
    simp only
    linarith
  · intro x c y hxy
    have : sSup (G y) ≤ sSup (G x) - ω x c y + Λ := by
      refine csSup_le (hne y) ?_
      rintro _ ⟨s, hs, rfl⟩
      have := le_csSup (hbdd x) ⟨(c, y) :: s, ⟨hxy, hs⟩, rfl⟩
      simp only [walkWeight, List.length_cons] at this ⊢
      push_cast at this
      linarith
    simp only
    linarith

end CycleMean

/-! ## Normalized weights and tight edges -/

section Tight

variable {V : Type} (E : V → Bool → V → Prop) (ω : V → Bool → V → ℝ) (Λ : ℝ) (φ : V → ℝ)

/-- The normalized weight of a walk: its weight less `Λ` per step,
corrected by the potential at its ends. -/
def normWeight (x : V) (s : List (Bool × V)) : ℝ :=
  walkWeight ω x s - Λ * s.length + φ (walkEnd x s) - φ x

/-- The tight edges: those of normalized weight zero. -/
def Tight (x : V) (c : Bool) (y : V) : Prop :=
  E x c y ∧ ω x c y - Λ + φ y - φ x = 0

theorem normWeight_append (x : V) (s t : List (Bool × V)) :
    normWeight ω Λ φ x (s ++ t) = normWeight ω Λ φ x s + normWeight ω Λ φ (walkEnd x s) t := by
  simp only [normWeight, walkWeight_append, walkEnd_append, List.length_append]
  push_cast
  ring

theorem normWeight_cons (x : V) (c : Bool) (y : V) (t : List (Bool × V)) :
    normWeight ω Λ φ x ((c, y) :: t) = (ω x c y - Λ + φ y - φ x) + normWeight ω Λ φ y t := by
  simp only [normWeight, walkWeight, walkEnd, List.length_cons]
  push_cast
  ring

variable {E ω Λ φ}

theorem normWeight_le (hφ : ∀ x c y, E x c y → ω x c y - Λ + φ y ≤ φ x) :
    ∀ x s, IsWalk E x s → normWeight ω Λ φ x s ≤ 0 := by
  intro x s
  induction s generalizing x with
  | nil => simp [normWeight, walkWeight, walkEnd]
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    intro hw
    rw [normWeight_cons]
    have := hφ x c y hw.1
    have := ih y hw.2
    linarith

theorem tight_weight : ∀ x s, IsWalk (Tight E ω Λ φ) x s →
    walkWeight ω x s = Λ * s.length + φ x - φ (walkEnd x s) := by
  intro x s
  induction s generalizing x with
  | nil => simp [walkWeight, walkEnd]
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    intro hw
    have h1 := hw.1.2
    have h2 := ih y hw.2
    simp only [walkWeight, walkEnd, List.length_cons]
    push_cast
    linarith

theorem tight_of_normWeight (hφ : ∀ x c y, E x c y → ω x c y - Λ + φ y ≤ φ x) :
    ∀ x s, IsWalk E x s → normWeight ω Λ φ x s = 0 → IsWalk (Tight E ω Λ φ) x s := by
  intro x s
  induction s generalizing x with
  | nil => intros; trivial
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    intro hw h0
    rw [normWeight_cons] at h0
    have h1 := hφ x c y hw.1
    have h2 := normWeight_le hφ y s hw.2
    refine ⟨⟨hw.1, by linarith⟩, ih y hw.2 (by linarith)⟩

end Tight

/-! ## A universal prefix and the subset automaton -/

section Cover

variable {V : Type} (G : V → Bool → V → Prop)

/-- Vertex `i` reads the word `u` along `G`. -/
def Reads (i : V) (u : List Bool) : Prop :=
  ∃ s, IsWalk G i s ∧ labels s = u

theorem reads_prefix {i : V} {u v : List Bool} (h : Reads G i (u ++ v)) : Reads G i u := by
  obtain ⟨s, hs, hl⟩ := h
  obtain ⟨s₁, s₂, rfl, h1, -⟩ := exists_split_labels s u v hl
  exact ⟨s₁, ((isWalk_append G i s₁ s₂).mp hs).1, h1⟩

/-- The zero-path cover (ZC): if every word labels a walk somewhere,
some vertex `i` and word `p` have every continuation `p w` read from
`i`. -/
theorem exists_universal [Fintype V] (h : ∀ w, ∃ i, Reads G i w) :
    ∃ i p, ∀ w, Reads G i (p ++ w) := by
  by_contra hcon
  push Not at hcon
  have key : ∀ S : Finset V, ∃ u, ∀ i ∈ S, ¬ Reads G i u := by
    intro S
    classical
    induction S using Finset.induction_on with
    | empty => exact ⟨[], by simp⟩
    | insert a S ha ih =>
      obtain ⟨u, hu⟩ := ih
      by_cases hr : Reads G a u
      · obtain ⟨w, hw⟩ := hcon a u
        refine ⟨u ++ w, fun i hi => ?_⟩
        rcases Finset.mem_insert.mp hi with rfl | hi
        · exact hw
        · exact fun h' => hu i hi (reads_prefix G h')
      · refine ⟨u, fun i hi => ?_⟩
        rcases Finset.mem_insert.mp hi with rfl | hi
        · exact hr
        · exact hu i hi
  obtain ⟨u, hu⟩ := key Finset.univ
  obtain ⟨i, hi⟩ := h u
  exact hu i (Finset.mem_univ _) hi

/-- The endpoints of the walks from `i` reading `w`. -/
def reach (i : V) (w : List Bool) : Set V :=
  {y | ∃ s, IsWalk G i s ∧ labels s = w ∧ walkEnd i s = y}

/-- The subset automaton's transition. -/
def stepSet (S : Set V) (c : Bool) : Set V :=
  {y | ∃ x ∈ S, G x c y}

/-- The subset automaton's run. -/
def runSet (S : Set V) (w : List Bool) : Set V :=
  w.foldl (stepSet G) S

theorem runSet_append (S : Set V) (u w : List Bool) :
    runSet G S (u ++ w) = runSet G (runSet G S u) w := by
  simp [runSet, List.foldl_append]

theorem reach_snoc (i : V) (u : List Bool) (c : Bool) :
    reach G i (u ++ [c]) = stepSet G (reach G i u) c := by
  ext y
  constructor
  · rintro ⟨s, hs, hl, rfl⟩
    obtain ⟨s₁, s₂, rfl, h1, h2⟩ := exists_split_labels s u [c] hl
    rcases s₂ with _ | ⟨⟨c', y'⟩, t⟩
    · simp [labels] at h2
    obtain ⟨hc, ht⟩ : c' = c ∧ t = [] := by simpa [labels] using h2
    subst hc ht
    rw [isWalk_append] at hs
    exact ⟨walkEnd i s₁, ⟨s₁, hs.1, h1, rfl⟩, by simpa [walkEnd_append, walkEnd] using hs.2.1⟩
  · rintro ⟨x, ⟨s, hs, hl, rfl⟩, hxy⟩
    refine ⟨s ++ [(c, y)], (isWalk_append G i s _).mpr ⟨hs, hxy, trivial⟩, ?_, ?_⟩
    · rw [labels_append, hl]; rfl
    · simp [walkEnd_append, walkEnd]

theorem reach_append (i : V) (u w : List Bool) :
    reach G i (u ++ w) = runSet G (reach G i u) w := by
  induction w generalizing u with
  | nil => simp [runSet]
  | cons c w ih =>
    rw [show u ++ c :: w = (u ++ [c]) ++ w by simp, ih, reach_snoc]
    rfl

/-- A recurrent subset state: some `Q = run(P, z)` is reachable again
from every state that it reaches. -/
theorem exists_recurrent [Finite V] (P : Set V) :
    ∃ z, ∀ w, ∃ w', runSet G (runSet G (runSet G P z) w) w' = runSet G P z := by
  classical
  set Orb : Set V → Set (Set V) := fun S => Set.range (runSet G S) with hOrb
  have hex : ∃ n, ∃ z, (Orb (runSet G P z)).ncard = n := ⟨_, [], rfl⟩
  obtain ⟨z₀, hz₀⟩ := Nat.find_spec hex
  refine ⟨z₀, fun w => ?_⟩
  set Q := runSet G P z₀
  have hsub : Orb (runSet G Q w) ⊆ Orb Q := by
    rintro _ ⟨w', rfl⟩
    exact ⟨w ++ w', runSet_append G Q w w'⟩
  have hle : (Orb Q).ncard ≤ (Orb (runSet G Q w)).ncard := by
    rw [hz₀]
    exact Nat.find_min' hex ⟨z₀ ++ w, by rw [runSet_append]⟩
  have heq := Set.eq_of_subset_of_ncard_le hsub hle (Set.toFinite _)
  have hQ : Q ∈ Orb (runSet G Q w) := by
    rw [heq]
    exact ⟨[], rfl⟩
  exact hQ

end Cover

/-! ## Binary words and their values -/

/-- Reading `w` from the accumulator `a` gives `a 2^|w| + value(w)`. -/
theorem foldl_value (w : List Bool) (a : ℕ) :
    w.foldl (fun acc d => 2 * acc + d.toNat) a = a * 2 ^ w.length + wordValue w := by
  induction w generalizing a with
  | nil => simp [wordValue]
  | cons d w ih =>
    have h : wordValue (d :: w) = w.foldl (fun acc d => 2 * acc + d.toNat) (2 * 0 + d.toNat) := rfl
    rw [h, List.foldl_cons, ih, ih, List.length_cons, pow_succ]
    ring

theorem wordValue_append (u w : List Bool) :
    wordValue (u ++ w) = wordValue u * 2 ^ w.length + wordValue w := by
  rw [wordValue, List.foldl_append, foldl_value]
  rfl

theorem wordValue_cons_true (w : List Bool) : wordValue (true :: w) = 2 ^ w.length + wordValue w := by
  rw [show true :: w = [true] ++ w from rfl, wordValue_append]
  simp [wordValue]

theorem wordValue_lt (w : List Bool) : wordValue w < 2 ^ w.length := by
  induction w with
  | nil => simp [wordValue]
  | cons d w ih =>
    rw [show d :: w = [d] ++ w from rfl, wordValue_append, List.length_append, pow_add]
    have : wordValue [d] ≤ 1 := by cases d <;> simp [wordValue]
    simp only [List.length_singleton, pow_one]
    nlinarith

theorem binTail_double_add (m : ℕ) (hm : 1 ≤ m) (c : Bool) :
    binTail (2 * m + c.toNat) = binTail m ++ [c] := by
  have hbits : (2 * m + c.toNat).bits = c :: m.bits := by
    cases c
    · simpa using Nat.bit0_bits m (by omega)
    · simp
  have hne : m.bits ≠ [] := by
    obtain ⟨k, hk | hk⟩ := Nat.even_or_odd' m
    · subst hk; rw [Nat.bit0_bits k (by omega)]; simp
    · subst hk; rw [Nat.bit1_bits k]; simp
  unfold binTail
  rw [hbits, List.reverse_cons]
  obtain ⟨x, l, hl⟩ : ∃ x l, m.bits.reverse = x :: l := by
    cases h : m.bits.reverse with
    | nil => exact absurd (List.reverse_eq_nil_iff.mp h) hne
    | cons x l => exact ⟨x, l, rfl⟩
  rw [hl]
  rfl

theorem wordValue_snoc (w : List Bool) (c : Bool) :
    wordValue (w ++ [c]) = 2 * wordValue w + c.toNat := by
  rw [wordValue_append]
  cases c <;> simp [wordValue] <;> ring

/-- `b(value(1 w)) = w`. -/
theorem binTail_wordValue (w : List Bool) : binTail (wordValue (true :: w)) = w := by
  induction w using List.reverseRecOn with
  | nil => rfl
  | append_singleton w c ih =>
    rw [← List.cons_append, wordValue_snoc, binTail_double_add _ (by
      rw [wordValue_cons_true]; have := Nat.one_le_two_pow (n := w.length); omega), ih]

/-- `value(1 b(n)) = n` for `n ≥ 1`. -/
theorem wordValue_binTail {n : ℕ} (hn : 1 ≤ n) : wordValue (true :: binTail n) = n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.even_or_odd' n with ⟨m, hm | hm⟩
    · have hm1 : 1 ≤ m := by omega
      have : n = 2 * m + false.toNat := by simp [hm]
      rw [this, binTail_double_add m hm1, ← List.cons_append, wordValue_snoc, ih m (by omega) hm1]
    · rcases Nat.eq_zero_or_pos m with h0 | hpos
      · subst h0; simp at hm; subst hm; rfl
      · have : n = 2 * m + true.toNat := by simp [hm]
        rw [this, binTail_double_add m hpos, ← List.cons_append, wordValue_snoc,
          ih m (by omega) hpos]

/-- `2^|b(n)| ≤ n < 2^(|b(n)|+1)` for `n ≥ 1`. -/
theorem pow_binTail_le {n : ℕ} (hn : 1 ≤ n) :
    2 ^ (binTail n).length ≤ n ∧ n < 2 ^ ((binTail n).length + 1) := by
  have h := wordValue_binTail hn
  rw [wordValue_cons_true] at h
  have := wordValue_lt (binTail n)
  constructor
  · omega
  · rw [pow_succ]; omega

/-- The residue modulo 3 of `value(1 w)`, read digit by digit. -/
theorem wordValue_zmod (w : List Bool) :
    ((wordValue (true :: w) : ℕ) : ZMod 3) = w.foldl (fun r c => 2 * r + (c.toNat : ZMod 3)) 1 := by
  have key : ∀ (w : List Bool) (a : ℕ), ((w.foldl (fun acc d => 2 * acc + d.toNat) a : ℕ) : ZMod 3) =
      w.foldl (fun r c => 2 * r + (c.toNat : ZMod 3)) (a : ZMod 3) := by
    intro w
    induction w with
    | nil => simp
    | cons c w ih => intro a; simp only [List.foldl_cons]; rw [ih]; push_cast; rfl
  have h : wordValue (true :: w) = w.foldl (fun acc d => 2 * acc + d.toNat) 1 := rfl
  rw [h, key]
  simp

/-! ## The weighted graph tensored with the residue modulo 3 -/

section Graph

variable {d : ℕ} (F T : Fin d → Fin d → WithBot ℝ) (α β : Fin d → WithBot ℝ)

/-- A digit edge of the tensor graph: a finite matrix entry, with the
residue modulo 3 updated by the digit. -/
def rawEdge (x : Fin d × ZMod 3) (c : Bool) (y : Fin d × ZMod 3) : Prop :=
  (if c then T else F) x.1 y.1 ≠ ⊥ ∧ y.2 = 2 * x.2 + (c.toNat : ZMod 3)

/-- The real weight of a tensor edge (`0` on a missing edge). -/
def edgeWt (x : Fin d × ZMod 3) (c : Bool) (y : Fin d × ZMod 3) : ℝ :=
  ((if c then T else F) x.1 y.1).unbotD 0

/-- An initial vertex: finite initial weight, residue 1 (the leading 1). -/
def IsInit (x : Fin d × ZMod 3) : Prop :=
  α x.1 ≠ ⊥ ∧ x.2 = 1

/-- A terminal vertex: finite terminal weight, residue 1 or 2 (a unit). -/
def IsTerm (y : Fin d × ZMod 3) : Prop :=
  β y.1 ≠ ⊥ ∧ y.2 ≠ 0

/-- An accessible and coaccessible vertex of the tensor graph. -/
def Relevant (v : Fin d × ZMod 3) : Prop :=
  (∃ x s, IsInit α x ∧ IsWalk (rawEdge F T) x s ∧ walkEnd x s = v) ∧
    ∃ s, IsWalk (rawEdge F T) v s ∧ IsTerm β (walkEnd v s)

/-- The trimmed tensor graph. -/
def relEdge (x : Fin d × ZMod 3) (c : Bool) (y : Fin d × ZMod 3) : Prop :=
  rawEdge F T x c y ∧ Relevant F T α β x ∧ Relevant F T α β y

theorem coe_unbotD {a : WithBot ℝ} (h : a ≠ ⊥) : ((a.unbotD 0 : ℝ) : WithBot ℝ) = a := by
  obtain ⟨b, rfl⟩ := WithBot.ne_bot_iff_exists.mp h
  simp

/-- The residue along a walk. -/
theorem walkEnd_snd : ∀ (x : Fin d × ZMod 3) (s : List (Bool × (Fin d × ZMod 3))),
    IsWalk (rawEdge F T) x s →
      (walkEnd x s).2 = (labels s).foldl (fun r c => 2 * r + (c.toNat : ZMod 3)) x.2 := by
  intro x s
  induction s generalizing x with
  | nil => intro; rfl
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    intro hw
    simp only [walkEnd, labels, List.map_cons, List.foldl_cons]
    rw [← hw.1.2]
    exact ih y hw.2

/-- A walk gives a lower bound for the max-plus fold. -/
theorem foldl_ge (ρ : Fin d → WithBot ℝ) : ∀ (x : Fin d × ZMod 3) (s : List (Bool × (Fin d × ZMod 3))),
    IsWalk (rawEdge F T) x s →
      ρ x.1 + ((walkWeight (edgeWt F T) x s : ℝ) : WithBot ℝ) ≤
        (labels s).foldl (fun v c => rowMul v (if c then T else F)) ρ (walkEnd x s).1 := by
  intro x s
  induction s generalizing ρ x with
  | nil => intro; simp [walkWeight, walkEnd, labels]
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    intro hw
    simp only [walkWeight, walkEnd, labels, List.map_cons, List.foldl_cons]
    have hle : ρ x.1 + ((edgeWt F T x c y : ℝ) : WithBot ℝ) ≤ rowMul ρ (if c then T else F) y.1 := by
      rw [edgeWt, coe_unbotD hw.1.1]
      exact Finset.le_sup (f := fun i => ρ i + (if c then T else F) i y.1) (Finset.mem_univ x.1)
    calc ρ x.1 + ((edgeWt F T x c y + walkWeight (edgeWt F T) y s : ℝ) : WithBot ℝ)
        = (ρ x.1 + ((edgeWt F T x c y : ℝ) : WithBot ℝ)) +
            ((walkWeight (edgeWt F T) y s : ℝ) : WithBot ℝ) := by rw [WithBot.coe_add, add_assoc]
      _ ≤ rowMul ρ (if c then T else F) y.1 + ((walkWeight (edgeWt F T) y s : ℝ) : WithBot ℝ) :=
          add_le_add_left hle _
      _ ≤ _ := ih _ y hw.2

/-- An accepting walk gives a lower bound for `W`. -/
theorem value_ge {x : Fin d × ZMod 3} {s : List (Bool × (Fin d × ZMod 3))} (hx : IsInit α x)
    (hw : IsWalk (rawEdge F T) x s) (hβ : β (walkEnd x s).1 ≠ ⊥) :
    (((α x.1).unbotD 0 + walkWeight (edgeWt F T) x s + (β (walkEnd x s).1).unbotD 0 : ℝ) :
      WithBot ℝ) ≤ value F T α β (wordValue (true :: labels s)) := by
  rw [value, binTail_wordValue, wordWeight, pairing]
  refine le_trans ?_ (Finset.le_sup (f := fun j => rowWord F T α (labels s) j + β j)
    (Finset.mem_univ (walkEnd x s).1))
  show _ ≤ rowWord F T α (labels s) (walkEnd x s).1 + β (walkEnd x s).1
  rw [WithBot.coe_add, WithBot.coe_add, coe_unbotD hx.1, coe_unbotD hβ]
  exact add_le_add_left (foldl_ge F T α x s hw) _

/-- The max-plus fold is attained by a walk. -/
theorem foldl_attain : ∀ (w : List Bool) (ρ : Fin d → WithBot ℝ) (r : ZMod 3) (y : Fin d) (a : ℝ),
    w.foldl (fun v c => rowMul v (if c then T else F)) ρ y = a →
      ∃ x s, x.2 = r ∧ IsWalk (rawEdge F T) x s ∧ labels s = w ∧ (walkEnd x s).1 = y ∧
        ρ x.1 ≠ ⊥ ∧ (ρ x.1).unbotD 0 + walkWeight (edgeWt F T) x s = a := by
  intro w
  induction w with
  | nil =>
    intro ρ r y a h
    simp only [List.foldl_nil] at h
    refine ⟨(y, r), [], rfl, trivial, rfl, rfl, by rw [h]; simp, ?_⟩
    rw [h]; simp [walkWeight]
  | cons c w ih =>
    intro ρ r y a h
    simp only [List.foldl_cons] at h
    obtain ⟨x', s', hx'2, hw', hl', he', hρ', hwt'⟩ :=
      ih (rowMul ρ (if c then T else F)) (2 * r + (c.toNat : ZMod 3)) y a h
    obtain ⟨i, -, hi⟩ := Finset.exists_mem_eq_sup (Finset.univ : Finset (Fin d)) ⟨x'.1, Finset.mem_univ _⟩
      (fun i => ρ i + (if c then T else F) i x'.1)
    have hne : ρ i + (if c then T else F) i x'.1 ≠ ⊥ := by
      rw [← hi]; exact hρ'
    obtain ⟨hρi, hMi⟩ : ρ i ≠ ⊥ ∧ (if c then T else F) i x'.1 ≠ ⊥ := by
      rw [Ne, WithBot.add_eq_bot, not_or] at hne; exact hne
    refine ⟨(i, r), (c, x') :: s', rfl, ⟨⟨hMi, hx'2⟩, hw'⟩, by simp [labels, ← hl'], he', hρi, ?_⟩
    simp only [walkWeight]
    rw [← hwt']
    have hsup : rowMul ρ (if c then T else F) x'.1 = ρ i + (if c then T else F) i x'.1 := hi
    obtain ⟨p, hp⟩ := WithBot.ne_bot_iff_exists.mp hρi
    obtain ⟨q, hq⟩ := WithBot.ne_bot_iff_exists.mp hMi
    rw [hsup, edgeWt, ← hp, ← hq, ← WithBot.coe_add]
    simp only [WithBot.unbotD_coe]
    ring

/-- A raw walk from an accessible vertex to a terminal vertex stays in
the trimmed graph. -/
theorem relevant_walk : ∀ (s : List (Bool × (Fin d × ZMod 3))) (x : Fin d × ZMod 3),
    (∃ x₀ s₀, IsInit α x₀ ∧ IsWalk (rawEdge F T) x₀ s₀ ∧ walkEnd x₀ s₀ = x) →
      IsWalk (rawEdge F T) x s → IsTerm β (walkEnd x s) → IsWalk (relEdge F T α β) x s := by
  intro s
  induction s with
  | nil => intros; trivial
  | cons a s ih =>
    obtain ⟨c, y⟩ := a
    intro x hacc hw hterm
    obtain ⟨x₀, s₀, h0, hw0, he0⟩ := hacc
    have haccy : ∃ x₀ s₀, IsInit α x₀ ∧ IsWalk (rawEdge F T) x₀ s₀ ∧ walkEnd x₀ s₀ = y :=
      ⟨x₀, s₀ ++ [(c, y)], h0, (isWalk_append _ _ _ _).mpr ⟨hw0, by rw [he0]; exact ⟨hw.1, trivial⟩⟩,
        by simp [walkEnd_append, walkEnd]⟩
    refine ⟨⟨hw.1, ⟨⟨x₀, s₀, h0, hw0, he0⟩, (c, y) :: s, hw, hterm⟩, ⟨haccy, s, hw.2, hterm⟩⟩, ?_⟩
    exact ih y haccy hw.2 hterm

theorem relevant_start {x : Fin d × ZMod 3} {s : List (Bool × (Fin d × ZMod 3))}
    (hw : IsWalk (relEdge F T α β) x s) (hs : s ≠ []) : Relevant F T α β x := by
  obtain ⟨⟨c, y⟩, t, rfl⟩ := List.exists_cons_of_ne_nil hs
  exact hw.1.2.1

theorem relevant_end {x : Fin d × ZMod 3} {s : List (Bool × (Fin d × ZMod 3))}
    (hw : IsWalk (relEdge F T α β) x s) (hs : s ≠ []) : Relevant F T α β (walkEnd x s) := by
  obtain ⟨t, ⟨c, y⟩, rfl⟩ := (List.eq_nil_or_concat s).resolve_left hs
  rw [List.concat_eq_append, isWalk_append] at hw
  rw [List.concat_eq_append, walkEnd_append]
  exact hw.2.1.2.2

/-- A finite value of a unit `n` is attained by an accepting walk in
the trimmed graph. -/
theorem value_attain {n : ℕ} (hn : 1 ≤ n) (h3 : ¬ 3 ∣ n) {a : ℝ} (ha : value F T α β n = a) :
    ∃ x s, IsInit α x ∧ IsWalk (relEdge F T α β) x s ∧ labels s = binTail n ∧
      (α x.1).unbotD 0 + walkWeight (edgeWt F T) x s + (β (walkEnd x s).1).unbotD 0 = a := by
  rw [value, wordWeight, pairing] at ha
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty] at h
    rw [h, Finset.sup_empty] at ha
    exact WithBot.bot_ne_coe ha
  obtain ⟨j, -, hj⟩ := Finset.exists_mem_eq_sup _ hne (fun j => rowWord F T α (binTail n) j + β j)
  rw [hj] at ha
  have hne' : rowWord F T α (binTail n) j + β j ≠ ⊥ := by rw [ha]; exact WithBot.coe_ne_bot
  obtain ⟨hr, hb⟩ : rowWord F T α (binTail n) j ≠ ⊥ ∧ β j ≠ ⊥ := by
    rw [Ne, WithBot.add_eq_bot, not_or] at hne'; exact hne'
  obtain ⟨a₁, ha₁⟩ := WithBot.ne_bot_iff_exists.mp hr
  obtain ⟨b₁, hb₁⟩ := WithBot.ne_bot_iff_exists.mp hb
  obtain ⟨x, s, hx2, hw, hl, he, hαx, hwt⟩ := foldl_attain F T (binTail n) α 1 j a₁ ha₁.symm
  have hterm : IsTerm β (walkEnd x s) := by
    refine ⟨by rw [he]; exact hb, ?_⟩
    rw [walkEnd_snd F T x s hw, hl, hx2, ← wordValue_zmod, wordValue_binTail hn]
    intro h0
    exact h3 (Fin.natCast_eq_zero.mp h0)
  refine ⟨x, s, ⟨hαx, hx2⟩, relevant_walk F T α β s x ⟨x, [], ⟨hαx, hx2⟩, trivial, rfl⟩ hw hterm, hl, ?_⟩
  rw [he, ← hb₁, WithBot.unbotD_coe, hwt]
  rw [← ha₁, ← hb₁, ← WithBot.coe_add] at ha
  exact_mod_cast ha

theorem exists_edgeWt_le : ∃ M, ∀ x c y, edgeWt F T x c y ≤ M := by
  obtain ⟨M, hM⟩ := (Set.finite_range (fun p : (Fin d × ZMod 3) × Bool × (Fin d × ZMod 3) =>
    edgeWt F T p.1 p.2.1 p.2.2)).bddAbove
  exact ⟨M, fun x c y => hM ⟨(x, c, y), rfl⟩⟩

theorem exists_weight_le (γ : Fin d → WithBot ℝ) : ∃ A, ∀ i, (γ i).unbotD 0 ≤ A := by
  obtain ⟨A, hA⟩ := (Set.finite_range (fun i => (γ i).unbotD 0)).bddAbove
  exact ⟨A, fun i => hA ⟨i, rfl⟩⟩

end Graph

/-! ## Weakness along shortcut orbits -/

theorem collatzT_le_two {n : ℕ} (h : n ≤ 2) : collatzT n ≤ 2 := by
  interval_cases n <;> decide

theorem iterate_le_two {n : ℕ} (h : n ≤ 2) : ∀ i, collatzT^[i] n ≤ 2 := by
  intro i
  induction i with
  | zero => exact h
  | succ i ih => rw [Function.iterate_succ_apply']; exact collatzT_le_two ih

/-- Weakness along an orbit segment ending at `m ≥ 3`. -/
theorem weak_iterate {W : ℕ → WithBot ℝ} (hW : Weak W) :
    ∀ i x, 3 ≤ collatzT^[i] x → W (collatzT^[i] x) ≤ W x := by
  intro i
  induction i with
  | zero => intros; exact le_rfl
  | succ i ih =>
    intro x hx
    rw [Function.iterate_succ_apply] at hx ⊢
    have hx2 : 2 ≤ x := by
      by_contra h
      have := iterate_le_two (n := collatzT x) (collatzT_le_two (by omega)) i
      omega
    exact le_trans (ih _ hx) (hW x hx2)

/-! ## Blocks in the periodic expansions -/

/-- The indicator of the cylinder of sequences beginning with `u`. -/
noncomputable def cyl (u : List Bool) : BoundedContinuousFunction (ℕ → Bool) ℝ :=
  BoundedContinuousFunction.mkOfCompact
    ⟨fun ω => if ∀ i : Fin u.length, ω i = u.get i then 1 else 0, by
      have h : Continuous (fun ω : ℕ → Bool => fun i : Fin u.length => ω i) :=
        continuous_pi fun i => continuous_apply _
      exact (continuous_of_discreteTopology
        (f := fun y : Fin u.length → Bool => if ∀ i, y i = u.get i then (1 : ℝ) else 0)).comp h⟩

theorem cyl_apply (u : List Bool) (ω : ℕ → Bool) :
    cyl u ω = if ∀ i : Fin u.length, ω i = u.get i then 1 else 0 := rfl

/-- Fair Bernoulli gives the cylinder of `u` mass at least `2^(-|u|)`. -/
theorem integral_cyl_fairBernoulli (u : List Bool) :
    (2⁻¹ : ℝ) ^ u.length ≤ ∫ ω, cyl u ω ∂L5334.fairBernoulli := by
  set r := u.length
  have htr : ∀ ω, cyl u (L5334.truncate r ω) = cyl u ω := by
    intro ω
    simp only [cyl_apply]
    congr 1
    apply propext
    refine forall_congr' fun i => ?_
    rw [L5334.truncate_apply_of_lt _ i.isLt]
  have h1 : ∫ ω, cyl u ω ∂L5334.fairBernoulli =
      ∫ ω, (fun ω => cyl u ω) (L5334.truncate r ω) ∂L5334.fairBernoulli := by
    congr 1
    funext ω
    exact (htr ω).symm
  rw [h1, L5334.integral_truncate_fairBernoulli]
  set x₀ : Finset.range r → Bool := fun i => u.getD i.1 false
  have hx₀ : cyl u (L5334.extendBlock r x₀) = 1 := by
    rw [cyl_apply]
    split_ifs with hc
    · rfl
    · refine absurd (fun i => ?_) hc
      have hi : (i : ℕ) < r := i.isLt
      simp [L5334.extendBlock, x₀, hi]
  calc (2⁻¹ : ℝ) ^ r = (2⁻¹ : ℝ) ^ r * cyl u (L5334.extendBlock r x₀) := by rw [hx₀, mul_one]
    _ ≤ ∑ x : Finset.range r → Bool, (2⁻¹ : ℝ) ^ r * cyl u (L5334.extendBlock r x) := by
      refine Finset.single_le_sum (f := fun x => (2⁻¹ : ℝ) ^ r * cyl u (L5334.extendBlock r x))
        (fun x _ => ?_) (Finset.mem_univ x₀)
      rw [cyl_apply]
      split_ifs <;> positivity

/-- For every word `u`, the periodic expansions of all deep enough
leading coefficients contain `u` within one period. -/
theorem exists_block {A : ℚ} {j : ℕ → ℕ} (hnorm : L5334.NormalPeriods A j) (u : List Bool) :
    ∃ t₁, ∀ t, t₁ ≤ t → ∃ i₀ < periodLength (leadCoeff A t (j t)),
      ∀ i : Fin u.length, periodDigit (leadCoeff A t (j t)) (i₀ + i) = u.get i := by
  have hε : (0 : ℝ) < (2⁻¹ : ℝ) ^ u.length / 2 := by positivity
  obtain ⟨t₁, ht₁⟩ := hnorm (cyl u) _ hε
  refine ⟨t₁, fun t ht => ?_⟩
  set q := leadCoeff A t (j t)
  have hclose := ht₁ t ht q rfl
  have hB := integral_cyl_fairBernoulli u
  rw [L5334.integral_periodMeasure] at hclose
  by_contra hno
  push Not at hno
  have hzero : ∀ i ∈ Finset.range (periodLength q),
      cyl u (fun n => periodDigit q (i + n)) = 0 := by
    intro i hi
    obtain ⟨k, hk⟩ := hno i (Finset.mem_range.mp hi)
    rw [cyl_apply]
    split_ifs with hc
    · exact absurd (hc k) hk
    · rfl
  rw [Finset.sum_eq_zero hzero, mul_zero, zero_sub, abs_neg] at hclose
  rw [abs_of_nonneg (by linarith)] at hclose
  linarith

/-- The periodic expansion has period `periodLength q`. -/
theorem periodDigit_add_period (q : ℚ) (i : ℕ) :
    periodDigit q (i + periodLength q) = periodDigit q i := by
  set Q := oddPart q.den
  set N₀ := (q.num % (Q : ℤ)).toNat
  have hpow : (2 : ZMod Q) ^ periodLength q = 1 := pow_orderOf_eq_one _
  have hmod : N₀ * 2 ^ i % Q = N₀ * 2 ^ (i + periodLength q) % Q := by
    rw [← ZMod.natCast_eq_natCast_iff']
    push_cast
    rw [pow_add, hpow, mul_one]
  have := congrFun (L5334.shift_eq_of_mod_eq q hmod) 0
  simpa using this.symm

/-! ## Counting a forbidden block along a periodic word -/

section Count

variable {V : Type} {E : V → Bool → V → Prop} {ω : V → Bool → V → ℝ} {Λ : ℝ} {φ : V → ℝ}

/-- A walk reading `m` digits of an `h`-periodic sequence containing the
block `u` loses `δ` at least `⌊m / (h + |u|)⌋` times. -/
theorem normWeight_periodic (hφ : ∀ x c y, E x c y → ω x c y - Λ + φ y ≤ φ x)
    {σ : ℕ → Bool} {h : ℕ} (hh : 1 ≤ h) (hper : ∀ n, σ (n + h) = σ n)
    {u : List Bool} (hu1 : 1 ≤ u.length) {i₀ : ℕ} (hi₀ : i₀ < h)
    (hblock : ∀ i : Fin u.length, σ (i₀ + i) = u.get i) {δ : ℝ} (hδ : 0 ≤ δ)
    (hu : ∀ x s, IsWalk E x s → labels s = u → normWeight ω Λ φ x s ≤ -δ) :
    ∀ m s₀ x s, IsWalk E x s → labels s = (List.range m).map (fun n => σ (s₀ + n)) →
      normWeight ω Λ φ x s ≤ -δ * ((m / (h + u.length) : ℕ) : ℝ) := by
  set r := u.length
  have hper' : ∀ e n, σ (n + h * e) = σ n := by
    intro e
    induction e with
    | zero => simp
    | succ e ih => intro n; rw [mul_add, mul_one, ← add_assoc, hper, ih]
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro s₀ x s hw hl
    by_cases hm : m < h + r
    · rw [Nat.div_eq_of_lt hm]
      simpa using normWeight_le hφ x s hw
    set g := (i₀ + h * s₀ - s₀) % h with hg
    have hgh : g < h := Nat.mod_lt _ (by omega)
    have hhs : s₀ ≤ h * s₀ := Nat.le_mul_of_pos_left _ (by omega)
    have hgmod : (s₀ + g) % h = i₀ := by
      rw [hg, Nat.add_mod_mod, show s₀ + (i₀ + h * s₀ - s₀) = i₀ + h * s₀ by omega,
        Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hi₀]
    have hσ : ∀ n, σ (s₀ + g + n) = σ (i₀ + n) := by
      intro n
      have := Nat.div_add_mod (s₀ + g) h
      rw [hgmod] at this
      rw [← this, show h * ((s₀ + g) / h) + i₀ + n = i₀ + n + h * ((s₀ + g) / h) by ring, hper']
    set rest := m - g - r with hrest
    have hmsplit : m = g + (r + rest) := by omega
    rw [hmsplit, List.range_add, List.map_append, List.range_add, List.map_map, List.map_append,
      List.map_map] at hl
    rw [← List.append_assoc] at hl
    obtain ⟨s₁₂, s₃, rfl, h12, h3⟩ := exists_split_labels s _ _ hl
    obtain ⟨s₁, s₂, rfl, -, h2⟩ := exists_split_labels s₁₂ _ _ h12
    rw [isWalk_append, isWalk_append] at hw
    obtain ⟨⟨hw1, hw2⟩, hw3⟩ := hw
    have hu2 : labels s₂ = u := by
      rw [h2]
      apply List.ext_getElem (by simp [r])
      intro n hn1 hn2
      simp only [List.getElem_map, List.getElem_range, Function.comp_apply]
      rw [show s₀ + (g + n) = s₀ + g + n by ring, hσ]
      exact hblock ⟨n, hn2⟩
    have hA := normWeight_le hφ x s₁ hw1
    have hB := hu _ s₂ hw2 hu2
    have hC := ih rest (by omega) (s₀ + g + r) _ s₃ hw3 (by
      rw [h3]; congr 1; funext n; simp only [Function.comp_apply]; congr 1; ring)
    have hdiv : m / (h + r) ≤ rest / (h + r) + 1 := by
      rw [← Nat.add_div_right _ (by omega : 0 < h + r)]
      exact Nat.div_le_div_right (by omega)
    rw [normWeight_append, normWeight_append]
    have hcast : ((m / (h + r) : ℕ) : ℝ) ≤ ((rest / (h + r) : ℕ) : ℝ) + 1 := by exact_mod_cast hdiv
    nlinarith

end Count

/-! ## Pumped numerators and inverse sources -/

/-- `n_k = value(1 p v^k s)` is affine in `2^(lk)`. -/
theorem numeratorWord_affine (p v s : List Bool) (hl : 0 < v.length) :
    ∃ A B : ℚ, ∀ k : ℕ, (numeratorWord p v s k : ℚ) = A * 2 ^ (v.length * k) + B := by
  set a : ℚ := ((wordValue (true :: p) : ℕ) : ℚ)
  set b : ℚ := ((wordValue v : ℕ) : ℚ)
  set c : ℚ := ((wordValue s : ℕ) : ℚ)
  set l := v.length
  set e := s.length
  have hD : (2 : ℚ) ^ l - 1 ≠ 0 := by
    have : (2 : ℚ) ≤ 2 ^ l := by
      calc (2 : ℚ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ l := pow_le_pow_right₀ (by norm_num) hl
    linarith
  have hy : ∀ k : ℕ, (wordValue (true :: (p ++ (List.replicate k v).flatten)) : ℚ) =
      (a + b / (2 ^ l - 1)) * 2 ^ (l * k) - b / (2 ^ l - 1) := by
    intro k
    induction k with
    | zero => simp [a]
    | succ k ih =>
      rw [List.replicate_succ', List.flatten_append, List.flatten_cons, List.flatten_nil,
        List.append_nil, ← List.append_assoc, ← List.cons_append, wordValue_append]
      push_cast
      rw [ih, mul_add, mul_one, pow_add]
      field_simp
      ring
  refine ⟨(a + b / (2 ^ l - 1)) * 2 ^ e, c - b / (2 ^ l - 1) * 2 ^ e, fun k => ?_⟩
  rw [numeratorWord, ← List.cons_append, wordValue_append]
  push_cast
  rw [hy]
  ring

/-- The inverse source in integers: `3^t (x+1) = 2^t (2^j n + 1)`. -/
theorem inverse_eq {t j n x : ℕ} (hx : (x : ℚ) = inverseSource t j n) :
    3 ^ t * (x + 1) = 2 ^ t * (2 ^ j * n + 1) := by
  rw [inverseSource] at hx
  have h3 : (3 : ℚ) ^ t ≠ 0 := by positivity
  have : (3 : ℚ) ^ t * ((x : ℚ) + 1) = 2 ^ t * (2 ^ j * n + 1) := by
    rw [hx]; field_simp; ring
  exact_mod_cast this

/-- The inverse source is at most `t + j + 1` digits longer. -/
theorem len_upper {t j n x : ℕ} (h : 3 ^ t * (x + 1) = 2 ^ t * (2 ^ j * n + 1)) (hn : 1 ≤ n)
    (hx : 1 ≤ x) : (binTail x).length ≤ (binTail n).length + t + j + 1 := by
  obtain ⟨hx1, -⟩ := pow_binTail_le hx
  obtain ⟨-, hn2⟩ := pow_binTail_le hn
  have h3 : 1 ≤ 3 ^ t := Nat.one_le_pow _ _ (by norm_num)
  have hjn : 1 ≤ 2 ^ j * n := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have : 2 ^ (binTail x).length < 2 ^ ((binTail n).length + t + j + 2) := by
    calc 2 ^ (binTail x).length ≤ x := hx1
      _ < 3 ^ t * (x + 1) := by nlinarith
      _ = 2 ^ t * (2 ^ j * n + 1) := h
      _ ≤ 2 ^ t * (2 * (2 ^ j * n)) := by gcongr; omega
      _ < 2 ^ t * (2 * (2 ^ j * 2 ^ ((binTail n).length + 1))) := by gcongr
      _ = 2 ^ ((binTail n).length + t + j + 2) := by ring
  have := (Nat.pow_lt_pow_iff_right (by norm_num)).mp this
  omega

/-- The inverse source is at most `2t` digits shorter. -/
theorem len_lower {t j n x : ℕ} (h : 3 ^ t * (x + 1) = 2 ^ t * (2 ^ j * n + 1)) (hn : 1 ≤ n)
    (hx : 1 ≤ x) : (binTail n).length ≤ (binTail x).length + 2 * t := by
  obtain ⟨-, hx2⟩ := pow_binTail_le hx
  obtain ⟨hn1, -⟩ := pow_binTail_le hn
  have h2t : 1 ≤ 2 ^ t := Nat.one_le_two_pow
  have h2j : 1 ≤ 2 ^ j := Nat.one_le_two_pow
  have : 2 ^ (binTail n).length < 2 ^ (2 * t + (binTail x).length + 1) := by
    calc 2 ^ (binTail n).length ≤ n := hn1
      _ ≤ 2 ^ j * n := Nat.le_mul_of_pos_left _ (by positivity)
      _ < 2 ^ j * n + 1 := Nat.lt_succ_self _
      _ ≤ 2 ^ t * (2 ^ j * n + 1) := Nat.le_mul_of_pos_left _ (by positivity)
      _ = 3 ^ t * (x + 1) := h.symm
      _ ≤ 4 ^ t * 2 ^ ((binTail x).length + 1) := by
        gcongr
        · norm_num
        · omega
      _ = 2 ^ (2 * t + (binTail x).length + 1) := by
        rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, ← pow_add]; ring_nf
  have := (Nat.pow_lt_pow_iff_right (by norm_num)).mp this
  omega

theorem length_binTail_numeratorWord (p v s : List Bool) (k : ℕ) :
    (binTail (numeratorWord p v s k)).length = p.length + v.length * k + s.length := by
  rw [numeratorWord, binTail_wordValue]
  simp only [List.length_append, List.length_flatten, List.map_replicate, List.sum_replicate,
    smul_eq_mul]
  ring

/-! ## Every word has a tight walk -/

/-- The integral spectral comparison: with `Λ` the maximum cycle mean
and `φ` its potential, every digit word labels a walk of tight edges
somewhere in the trimmed graph. -/
theorem tight_cover {d : ℕ} {F T : Fin d → Fin d → WithBot ℝ} {α β : Fin d → WithBot ℝ}
    (hfin : ∀ n : ℕ, 1 ≤ n → value F T α β n ≠ ⊥) (hweak : Weak (value F T α β))
    {Λ C : ℝ} (hΛ : 0 < Λ) {φ : Fin d × ZMod 3 → ℝ} (hφC : ∀ v, 0 ≤ φ v ∧ φ v ≤ C)
    (hφ : ∀ x c y, relEdge F T α β x c y → edgeWt F T x c y - Λ + φ y ≤ φ x)
    {x₀ : Fin d × ZMod 3} {γ : List (Bool × (Fin d × ZMod 3))}
    (hγw : IsWalk (relEdge F T α β) x₀ γ) (hγc : walkEnd x₀ γ = x₀) (hγ1 : 1 ≤ γ.length)
    (hγΛ : walkWeight (edgeWt F T) x₀ γ = Λ * γ.length) (u : List Bool) :
    ∃ x s, IsWalk (Tight (relEdge F T α β) (edgeWt F T) Λ φ) x s ∧ labels s = u := by
  set E := relEdge F T α β
  set ω := edgeWt F T
  by_contra hno
  push Not at hno
  -- the empty word is read everywhere
  have hu1 : 1 ≤ u.length := by
    rcases Nat.eq_zero_or_pos u.length with h | h
    · exfalso
      apply hno x₀ [] trivial
      rw [List.length_eq_zero_iff.mp h]
      rfl
    · exact h
  -- a uniform loss `δ` on every walk reading `u`
  obtain ⟨δ, hδ, hδu⟩ : ∃ δ : ℝ, 0 < δ ∧
      ∀ x s, IsWalk E x s → labels s = u → normWeight ω Λ φ x s ≤ -δ := by
    set S : Set ((Fin d × ZMod 3) × List (Bool × (Fin d × ZMod 3))) :=
      {p | IsWalk E p.1 p.2 ∧ labels p.2 = u}
    have hfinS : S.Finite := by
      refine (Set.finite_univ.prod
        (List.finite_length_eq (Bool × (Fin d × ZMod 3)) u.length)).subset ?_
      rintro ⟨x, s⟩ ⟨-, hl⟩
      exact ⟨Set.mem_univ _, show s.length = u.length by rw [← hl, length_labels]⟩
    by_cases hS : S.Nonempty
    · obtain ⟨⟨x, s⟩, hp, hmax⟩ :=
        Set.exists_max_image S (fun p => normWeight ω Λ φ p.1 p.2) hfinS hS
      have hle := normWeight_le hφ x s hp.1
      have hne : normWeight ω Λ φ x s ≠ 0 :=
        fun h0 => hno x s (tight_of_normWeight hφ x s hp.1 h0) hp.2
      refine ⟨-normWeight ω Λ φ x s, ?_, fun x' s' hw' hl' => ?_⟩
      · rcases lt_or_eq_of_le hle with h | h
        · linarith
        · exact absurd h hne
      · have := hmax (x', s') ⟨hw', hl'⟩
        simp only at this
        linarith
    · exact ⟨1, one_pos, fun x s hw hl => absurd ⟨(x, s), hw, hl⟩ hS⟩
  -- the pumps `n_k = value(1 p v^k s)` through the maximal cycle
  obtain ⟨⟨xI, sI, hI, hwI, heI⟩, sT, hwT, hT⟩ :=
    relevant_start F T α β hγw (List.ne_nil_of_length_pos hγ1)
  have hγraw : IsWalk (rawEdge F T) x₀ γ := hγw.mono (fun _ _ _ h => h.1)
  set p := labels sI
  set v := labels γ
  set s := labels sT
  have hl : 0 < v.length := by rw [length_labels]; omega
  have hpump : ∀ k : ℕ,
      IsWalk (rawEdge F T) xI (sI ++ (List.replicate k γ).flatten ++ sT) ∧
      walkEnd xI (sI ++ (List.replicate k γ).flatten ++ sT) = walkEnd x₀ sT ∧
      walkWeight ω xI (sI ++ (List.replicate k γ).flatten ++ sT) =
        walkWeight ω xI sI + k * (Λ * γ.length) + walkWeight ω x₀ sT ∧
      labels (sI ++ (List.replicate k γ).flatten ++ sT) = p ++ (List.replicate k v).flatten ++ s := by
    intro k
    obtain ⟨h1, h2, h3, h4⟩ := replicate_closed (rawEdge F T) ω hγraw hγc k
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp only [isWalk_append, walkEnd_append, heI, h2]
      exact ⟨⟨hwI, h1⟩, hwT⟩
    · simp only [walkEnd_append, heI, h2]
    · simp only [walkWeight_append, walkEnd_append, heI, h2, h3, hγΛ]
    · simp only [labels_append, h4, p, s, v]
  obtain ⟨Aα, hAα⟩ := exists_weight_le α
  obtain ⟨Aβ, hAβ⟩ := exists_weight_le β
  set c₀ := (α xI.1).unbotD 0 + walkWeight ω xI sI + walkWeight ω x₀ sT +
    (β (walkEnd x₀ sT).1).unbotD 0 with hc₀
  have hlow : ∀ k : ℕ, ((c₀ + Λ * γ.length * k : ℝ) : WithBot ℝ) ≤
      value F T α β (numeratorWord p v s k) := by
    intro k
    obtain ⟨h1, h2, h3, h4⟩ := hpump k
    have := value_ge F T α β hI h1 (by rw [h2]; exact hT.1)
    rw [h2, h3, h4] at this
    calc ((c₀ + Λ * γ.length * k : ℝ) : WithBot ℝ) =
        (((α xI.1).unbotD 0 + (walkWeight ω xI sI + k * (Λ * γ.length) + walkWeight ω x₀ sT) +
          (β (walkEnd x₀ sT).1).unbotD 0 : ℝ) : WithBot ℝ) := by
          congr 1; rw [hc₀]; ring
      _ ≤ _ := this
  have hunit : ∀ k : ℕ, ¬ 3 ∣ numeratorWord p v s k := by
    intro k h3
    obtain ⟨h1, h2, -, h4⟩ := hpump k
    have hres := walkEnd_snd F T xI _ h1
    rw [h4, hI.2, ← wordValue_zmod, h2] at hres
    apply hT.2
    rw [hres]
    exact Fin.natCast_eq_zero.mpr h3
  -- the integral inverse-period lemma (L5334)
  obtain ⟨A, B, hAB⟩ := numeratorWord_affine p v s hl
  obtain ⟨jf, E', hseg, ⟨t₀, hpieces⟩, hnorm⟩ :=
    L5334.claim p v s hl A B hAB Set.univ Set.infinite_univ (fun k _ => hunit k)
  obtain ⟨t₁, ht₁⟩ := exists_block hnorm u
  set t := max t₀ t₁
  obtain ⟨i₀, hi₀, hblock⟩ := ht₁ t (le_max_right _ _)
  set q := leadCoeff A t (jf t)
  set h := periodLength q
  have hh : 1 ≤ h := by omega
  obtain ⟨-, hE'inf, K₁, hK₁⟩ := hseg t
  obtain ⟨L, K₂, hK₂⟩ := hpieces t (le_max_left _ _)
  -- a long enough pump in `E' t`
  set H := h + u.length
  set Cst : ℝ := Λ * (p.length + s.length + t + jf t + 1) + Aα + Aβ + C - c₀
  set N : ℕ := ⌈Cst / δ⌉₊ + 1
  obtain ⟨k, hkE, hk⟩ := hE'inf.exists_gt (K₁ + K₂ + 2 * t + 2 * L + H * N + 3)
  obtain ⟨x, hxq, hx0, hx3, -, -, hxT⟩ := hK₁ k hkE (by omega)
  obtain ⟨P, S, s₀, m, hP, hS, hbx⟩ := hK₂ k hkE (by omega) x hxq
  change binTail x = _ at hbx
  set n := numeratorWord p v s k with hndef
  have hn4 : 4 ≤ n := by
    have h1 := L5334.numeratorWord_ge p v s k
    have h2 : 2 ^ 2 ≤ 2 ^ (v.length * k) := Nat.pow_le_pow_right (by norm_num) (by nlinarith)
    omega
  -- weakness along the inverse segment
  have hwk : value F T α β n ≤ value F T α β x := by
    have := weak_iterate hweak (t + jf t) x (by rw [hxT]; omega)
    rwa [hxT] at this
  -- an accepting walk for `x`, cut at its periodic middle
  obtain ⟨a, ha⟩ := WithBot.ne_bot_iff_exists.mp (hfin x hx0)
  obtain ⟨xI', xs, hI', hxs, hxl, hxa⟩ := value_attain F T α β hx0 hx3 ha.symm
  have hxlen : xs.length = (binTail x).length := by rw [← length_labels, hxl]
  rw [hbx] at hxl
  obtain ⟨xs₁₂, xs₃, rfl, h12, -⟩ := exists_split_labels xs _ _ hxl
  obtain ⟨xs₁, xs₂, rfl, -, h2⟩ := exists_split_labels xs₁₂ _ _ h12
  have hw' := hxs
  rw [isWalk_append, isWalk_append] at hw'
  obtain ⟨⟨hw1, hw2⟩, hw3⟩ := hw'
  have hnu2 := normWeight_periodic hφ hh (periodDigit_add_period q) hu1 hi₀ hblock hδ.le hδu
    m s₀ _ xs₂ hw2 h2
  have hnu1 := normWeight_le hφ xI' xs₁ hw1
  have hnu3 := normWeight_le hφ _ xs₃ hw3
  have hnu : normWeight ω Λ φ xI' (xs₁ ++ xs₂ ++ xs₃) ≤ -δ * ((m / H : ℕ) : ℝ) := by
    rw [normWeight_append, normWeight_append]
    linarith
  have hwx : walkWeight ω xI' (xs₁ ++ xs₂ ++ xs₃) = normWeight ω Λ φ xI' (xs₁ ++ xs₂ ++ xs₃) +
      Λ * (xs₁ ++ xs₂ ++ xs₃).length + φ xI' - φ (walkEnd xI' (xs₁ ++ xs₂ ++ xs₃)) := by
    unfold normWeight; ring
  -- the comparison
  have hca : c₀ + Λ * γ.length * k ≤ a := by
    have := le_trans (hlow k) hwk
    rw [← ha] at this
    exact_mod_cast this
  have hxeq := inverse_eq hxq
  have hbn := length_binTail_numeratorWord p v s k
  rw [← hndef] at hbn
  have hup := len_upper hxeq (by omega) hx0
  have hlo := len_lower hxeq (by omega) hx0
  have hbxlen : (binTail x).length = P.length + m + S.length := by rw [hbx]; simp; omega
  have hvγ : v.length = γ.length := length_labels γ
  have hmN : N ≤ m / H := by
    rw [Nat.le_div_iff_mul_le (by omega)]
    have : k ≤ v.length * k := Nat.le_mul_of_pos_left _ hl
    nlinarith
  have hceil : Cst < δ * N := by
    have h1 := Nat.le_ceil (Cst / δ)
    have h2 : Cst / δ < N := by simp only [N]; push_cast; linarith
    rwa [div_lt_iff₀ hδ, mul_comm] at h2
  have hmNr : (N : ℝ) ≤ ((m / H : ℕ) : ℝ) := by exact_mod_cast hmN
  have hupr : ((binTail x).length : ℝ) ≤ p.length + γ.length * k + s.length + t + jf t + 1 := by
    rw [← hvγ]
    have : (binTail x).length ≤ p.length + v.length * k + s.length + t + jf t + 1 := by omega
    exact_mod_cast this
  have hΛx : Λ * (binTail x).length ≤
      Λ * (p.length + s.length + t + jf t + 1) + Λ * γ.length * k := by
    calc Λ * (binTail x).length ≤ Λ * (p.length + γ.length * k + s.length + t + jf t + 1) :=
          mul_le_mul_of_nonneg_left hupr hΛ.le
      _ = Λ * (p.length + s.length + t + jf t + 1) + Λ * γ.length * k := by ring
  have hαI' := hAα xI'.1
  have hβI' := hAβ (walkEnd xI' (xs₁ ++ xs₂ ++ xs₃)).1
  have hφ1 := (hφC xI').2
  have hφ2 := (hφC (walkEnd xI' (xs₁ ++ xs₂ ++ xs₃))).1
  rw [hxlen] at hwx
  have hδN : δ * N ≤ δ * ((m / H : ℕ) : ℝ) := mul_le_mul_of_nonneg_left hmNr hδ.le
  have hnu' : normWeight ω Λ φ xI' (xs₁ ++ xs₂ ++ xs₃) ≤ -(δ * ((m / H : ℕ) : ℝ)) := by
    rw [neg_mul_eq_neg_mul]; exact hnu
  simp only [Cst] at hceil
  linarith

/-! ## Return words and arithmetic congruences -/

theorem length_flatten_replicate (w : List Bool) (n : ℕ) :
    ((List.replicate n w).flatten).length = n * w.length := by
  simp [List.length_flatten, List.map_replicate, List.sum_replicate]

theorem flatten_replicate_succ (w : List Bool) (n : ℕ) :
    (List.replicate (n + 1) w).flatten = (List.replicate n w).flatten ++ w := by
  rw [List.replicate_succ', List.flatten_append, List.flatten_cons, List.flatten_nil, List.append_nil]

theorem flatten_replicate_add (w : List Bool) (a b : ℕ) :
    (List.replicate (a + b) w).flatten = (List.replicate a w).flatten ++ (List.replicate b w).flatten := by
  rw [List.replicate_add, List.flatten_append]

theorem flatten_replicate_flatten (w : List Bool) (h n : ℕ) :
    (List.replicate n (List.replicate h w).flatten).flatten = (List.replicate (h * n) w).flatten := by
  induction n with
  | zero => simp
  | succ n ih => rw [flatten_replicate_succ, ih, mul_add, mul_one, flatten_replicate_add]

theorem cast_wordValue_append (N : ℕ) (a b : List Bool) :
    ((wordValue (a ++ b) : ℕ) : ZMod N) = (wordValue a : ZMod N) * 2 ^ b.length + wordValue b := by
  rw [wordValue_append]; push_cast; ring

/-- Replacing a block by one of the same length and value larger by
`g` raises the value by `g 2^|Z|`. -/
theorem cast_swap (N : ℕ) (X G G' Z : List Bool) (hlen : G'.length = G.length) {g : ℕ}
    (hg : wordValue G' = wordValue G + g) :
    ((wordValue (X ++ G' ++ Z) : ℕ) : ZMod N) = wordValue (X ++ G ++ Z) + g * 2 ^ Z.length := by
  rw [cast_wordValue_append, cast_wordValue_append, cast_wordValue_append, cast_wordValue_append,
    hlen, hg]
  push_cast
  ring

/-- The arithmetic of two equal-length return words: for a fixed `j`,
words of the family reach every depth of the congruence
`2^j m ≡ -1 (mod 3^(K+1))`. -/
theorem exists_family (Good : List Bool → Prop) (hnil : Good [])
    (happ : ∀ σ τ, Good σ → Good τ → Good (σ ++ τ)) {u v : List Bool} (hu : Good u) (hv : Good v)
    (hlen : u.length = v.length) (hl : 1 ≤ u.length) (hlt : wordValue u < wordValue v)
    (Y S : List Bool) (hunit : ∀ σ, Good σ → ¬ 3 ∣ wordValue (true :: (Y ++ σ ++ S))) :
    ∃ j : ℕ, ∀ K : ℕ, ∃ σ, Good σ ∧ u.length ≤ σ.length ∧
      3 ^ (K + 1) ∣ 2 ^ j * wordValue (true :: (Y ++ σ ++ S)) + 1 := by
  set mval : List Bool → ℕ := fun σ => wordValue (true :: (Y ++ σ ++ S)) with hmval
  have hrep : ∀ w, Good w → ∀ n, Good (List.replicate n w).flatten := by
    intro w hw n
    induction n with
    | zero => simpa using hnil
    | succ n ih => rw [flatten_replicate_succ]; exact happ _ _ ih hw
  -- `g = value(v) - value(u) = 3^a g''`
  obtain ⟨g, hg⟩ : ∃ g, wordValue v = wordValue u + g := ⟨wordValue v - wordValue u, by omega⟩
  have hg0 : g ≠ 0 := by omega
  obtain ⟨a, g'', hg3, hga⟩ := Nat.exists_eq_pow_mul_and_not_dvd hg0 3 (by norm_num)
  -- a residue class of the baselines `value(1 Y u^k S)` modulo `3^(a+1)`
  obtain ⟨ρ, hρN, hρinf⟩ := L5334.exists_infinite_residue Set.infinite_univ
    (fun k => mval (List.replicate k u).flatten) (N := 3 ^ (a + 1)) (by positivity)
  obtain ⟨k₀, -, hk₀ρ⟩ := hρinf.nonempty
  have hρ3 : ¬ 3 ∣ ρ := by
    intro h
    apply hunit _ (hrep u hu k₀)
    rw [← hk₀ρ] at h
    exact (Nat.dvd_mod_iff (dvd_pow_self 3 (by omega))).mp h
  obtain ⟨j, hj⟩ := L5334.exists_two_pow_mul_eq_neg_one hρ3 a
  refine ⟨j, fun K => ?_⟩
  set N := 3 ^ (K + a + 1) with hN
  set q' := 3 ^ (K + 1) with hq'
  have hNq : N = 3 ^ a * q' := by rw [hN, hq', ← pow_add]; ring_nf
  have hNpos : 0 < N := by positivity
  have : NeZero q' := ⟨by positivity⟩
  set h := Nat.totient N with hhdef
  have hh : 0 < h := Nat.totient_pos.mpr hNpos
  have h2 : (2 : ZMod N) ^ h = 1 := by
    have hcop : Nat.Coprime 2 N := Nat.Coprime.pow_right _ (by norm_num)
    have := Nat.ModEq.pow_totient hcop
    have := (ZMod.natCast_eq_natCast_iff _ _ _).mpr this
    push_cast at this
    exact this
  -- the two groups
  set W := (List.replicate (h - 1) u).flatten
  set GU := (List.replicate h u).flatten
  set GV := W ++ v
  have hGU : GU = W ++ u := by
    obtain ⟨h', hh'⟩ : ∃ h', h = h' + 1 := ⟨h - 1, by omega⟩
    simp only [GU, W, hh', Nat.add_sub_cancel, flatten_replicate_succ]
  have hGlen : GV.length = GU.length := by rw [hGU]; simp [GV, hlen]
  have hGval : wordValue GV = wordValue GU + g := by
    rw [hGU, wordValue_append, wordValue_append, hg, hlen]; ring
  have hGUlen : GU.length = h * u.length := length_flatten_replicate u h
  have hGU' : Good GU := hrep u hu h
  have hGV' : Good GV := happ _ _ (hrep u hu (h - 1)) hv
  -- a baseline index `k' > h q'` in the residue class
  obtain ⟨k', hk'ρ, hk'⟩ := hρinf.exists_gt (h * q')
  set k := k' - h * q'
  set σ : ℕ → List Bool := fun c => (List.replicate k u).flatten ++
    (List.replicate c GV).flatten ++ (List.replicate (q' - c) GU).flatten with hσ
  have hσgood : ∀ c, Good (σ c) := fun c =>
    happ _ _ (happ _ _ (hrep u hu k) (hrep _ hGV' c)) (hrep _ hGU' _)
  have hσ0 : σ 0 = (List.replicate k' u).flatten := by
    simp only [hσ, List.replicate_zero, List.flatten_nil, List.append_nil, Nat.sub_zero]
    rw [flatten_replicate_flatten, ← flatten_replicate_add]
    congr 2
    omega
  -- each extra `GV` group adds `g 2^|S|` modulo `N`
  have hstep : ∀ c, c + 1 ≤ q' →
      ((mval (σ (c + 1)) : ℕ) : ZMod N) = mval (σ c) + g * 2 ^ S.length := by
    intro c hc
    set r := q' - (c + 1)
    have hr : q' - c = r + 1 := by omega
    have e1 : true :: (Y ++ σ (c + 1) ++ S) = ((true :: Y) ++ (List.replicate k u).flatten ++
        (List.replicate c GV).flatten) ++ GV ++ ((List.replicate r GU).flatten ++ S) := by
      simp only [hσ, r, flatten_replicate_succ, List.cons_append, List.append_assoc]
    have e2 : true :: (Y ++ σ c ++ S) = ((true :: Y) ++ (List.replicate k u).flatten ++
        (List.replicate c GV).flatten) ++ GU ++ ((List.replicate r GU).flatten ++ S) := by
      simp only [hσ, hr, List.replicate_succ, List.flatten_cons, List.cons_append, List.append_assoc]
    simp only [hmval]
    rw [e1, e2, cast_swap N _ GU GV _ hGlen hGval, List.length_append, length_flatten_replicate,
      hGUlen, pow_add]
    have : (2 : ZMod N) ^ (r * (h * u.length)) = 1 := by
      rw [show r * (h * u.length) = h * (u.length * r) by ring, pow_mul, h2, one_pow]
    rw [this, one_mul]
  have hcong : ∀ c, c ≤ q' → ((mval (σ c) : ℕ) : ZMod N) = mval (σ 0) + c * g * 2 ^ S.length := by
    intro c
    induction c with
    | zero => intro; simp
    | succ c ih =>
      intro hc
      rw [hstep c hc, ih (by omega)]
      push_cast
      ring
  -- `2^j value(σ 0) + 1 = 3^a y`
  obtain ⟨y, hy⟩ : 3 ^ a ∣ 2 ^ j * mval (σ 0) + 1 := by
    have hmod : mval (σ 0) ≡ ρ [MOD 3 ^ (a + 1)] := by
      rw [hσ0, Nat.ModEq, hk'ρ.2, Nat.mod_eq_of_lt hρN]
    have h2' : 2 ^ j * mval (σ 0) + 1 ≡ 2 ^ j * ρ + 1 [MOD 3 ^ (a + 1)] :=
      Nat.ModEq.add_right 1 (Nat.ModEq.mul_left _ hmod)
    exact (pow_dvd_pow 3 (Nat.le_succ a)).trans
      (Nat.modEq_zero_iff_dvd.mp (h2'.trans (Nat.modEq_zero_iff_dvd.mpr hj)))
  -- solve `q' ∣ y + c e` with `e = 2^(j+|S|) g''`
  set e := 2 ^ (j + S.length) * g''
  have hecop : Nat.Coprime e q' := by
    refine Nat.Coprime.pow_right _ (Nat.coprime_mul_iff_left.mpr ⟨Nat.Coprime.pow_left _ (by norm_num), ?_⟩)
    exact ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hg3).symm
  set c := ((-(y : ZMod q')) * (e : ZMod q')⁻¹).val
  have hcq : c < q' := ZMod.val_lt _
  have hce : q' ∣ y + c * e := by
    rw [← ZMod.natCast_eq_zero_iff]
    push_cast
    rw [ZMod.natCast_val, ZMod.cast_id', id, mul_assoc, mul_comm ((e : ZMod q')⁻¹),
      ZMod.coe_mul_inv_eq_one e hecop, mul_one]
    ring
  obtain ⟨z, hz⟩ := hce
  refine ⟨σ c, hσgood c, ?_, ?_⟩
  · have h1 : 1 ≤ h * u.length := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have h2 : 1 ≤ q' := Nat.one_le_pow _ _ (by norm_num)
    have hl1 : (σ c).length = k * u.length + c * (h * u.length) + (q' - c) * (h * u.length) := by
      simp only [hσ, List.length_append, length_flatten_replicate, hGlen, hGUlen]
    have hl2 : c * (h * u.length) + (q' - c) * (h * u.length) = q' * (h * u.length) := by
      rw [← add_mul, Nat.add_sub_cancel' hcq.le]
    rw [hl1]
    have hl3 : u.length ≤ q' * (h * u.length) := by
      calc u.length = 1 * (1 * u.length) := by ring
        _ ≤ q' * (h * u.length) := by gcongr; omega
    omega
  · have hdiv : N ∣ 2 ^ j * mval (σ c) + 1 := by
      rw [← ZMod.natCast_eq_zero_iff]
      push_cast
      rw [hcong c hcq.le]
      have hy' : (2 : ZMod N) ^ j * (mval (σ 0) : ZMod N) + 1 = (3 ^ a * y : ℕ) := by
        rw [← hy]; push_cast; ring
      have hz' : ((y + c * e : ℕ) : ZMod N) = ((q' * z : ℕ) : ZMod N) := by rw [hz]
      have hNz : ((3 ^ a * (q' * z) : ℕ) : ZMod N) = 0 := by
        rw [ZMod.natCast_eq_zero_iff, hNq, ← mul_assoc]
        exact Dvd.intro z rfl
      calc (2 : ZMod N) ^ j * ((mval (σ 0) : ZMod N) + c * g * 2 ^ S.length) + 1
          = ((2 : ZMod N) ^ j * (mval (σ 0) : ZMod N) + 1) + 3 ^ a * (c * e) := by
            simp only [e]; push_cast; rw [hga]; push_cast; ring
        _ = ((3 ^ a * (y + c * e) : ℕ) : ZMod N) := by rw [hy']; push_cast; ring
        _ = 0 := by rw [Nat.cast_mul, hz', ← Nat.cast_mul, hNz]
    exact (pow_dvd_pow 3 (by omega)).trans hdiv

/-! ## Level minima, powers of two and the length gain -/

theorem proper_two_pow {W : ℕ → WithBot ℝ}
    (h : Filter.Tendsto (minLevel W) Filter.atTop Filter.atTop) (B : ℝ) :
    ∃ N₀, ∀ N, N₀ ≤ N → (B : WithBot ℝ) ≤ W (2 ^ N) := by
  obtain ⟨N₀, hN₀⟩ := Filter.eventually_atTop.mp (Filter.tendsto_atTop.mp h (B : WithBot ℝ))
  refine ⟨N₀, fun N hN => le_trans (hN₀ N hN) ?_⟩
  exact Finset.inf'_le _ (Finset.mem_Ico.mpr ⟨le_rfl, Nat.pow_lt_pow_right (by norm_num) (by omega)⟩)

theorem length_binTail_two_pow (N : ℕ) : (binTail (2 ^ N)).length = N := by
  obtain ⟨h1, h2⟩ := pow_binTail_le (Nat.one_le_two_pow (n := N))
  have a := (Nat.pow_le_pow_iff_right (by norm_num)).mp h1
  have b := (Nat.pow_lt_pow_iff_right (by norm_num)).mp h2
  omega

theorem not_three_dvd_two_pow (N : ℕ) : ¬ 3 ∣ 2 ^ N := by
  intro h
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
  omega

/-- `2^(3c) ≤ 3^(2c)`. -/
theorem two_pow_le_three_pow (c : ℕ) : 2 ^ (2 * c + c) ≤ 3 ^ (2 * c) := by
  rw [show 2 * c + c = 3 * c by ring, pow_mul, pow_mul]
  exact Nat.pow_le_pow_left (by norm_num) c

/-- The length gain of an inverse source of depth `K`: once
`2^(K+j+1+D) ≤ 3^K`, the image `m` is at least `D` digits longer than
its source `x`. -/
theorem len_gain {K j m x D : ℕ} (h : 3 ^ K * (x + 1) = 2 ^ K * (2 ^ j * m + 1)) (hm : 1 ≤ m)
    (hx : 1 ≤ x) (hK : 2 ^ (K + j + 1 + D) ≤ 3 ^ K) :
    (binTail x).length + D ≤ (binTail m).length := by
  by_contra hlt
  push Not at hlt
  obtain ⟨hx1, -⟩ := pow_binTail_le hx
  obtain ⟨-, hm2⟩ := pow_binTail_le hm
  have hjm : 1 ≤ 2 ^ j * m := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have h3 : 1 ≤ 3 ^ K := Nat.one_le_pow _ _ (by norm_num)
  have : 3 ^ K * 2 ^ (binTail x).length < 2 ^ (K + j + 1 + D) * 2 ^ (binTail x).length := by
    calc 3 ^ K * 2 ^ (binTail x).length ≤ 3 ^ K * x := Nat.mul_le_mul_left _ hx1
      _ < 3 ^ K * (x + 1) := by nlinarith
      _ = 2 ^ K * (2 ^ j * m + 1) := h
      _ ≤ 2 ^ K * (2 * (2 ^ j * m)) := by gcongr; omega
      _ < 2 ^ K * (2 * (2 ^ j * 2 ^ ((binTail m).length + 1))) := by gcongr
      _ = 2 ^ (K + j + 2 + (binTail m).length) := by ring
      _ ≤ 2 ^ (K + j + 1 + D + (binTail x).length) := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 2 ^ (K + j + 1 + D) * 2 ^ (binTail x).length := by rw [pow_add]
  have := lt_of_mul_lt_mul_right this (Nat.zero_le _)
  omega

/-! ## The claim -/

theorem claim : statement := by
  intro d F T α β hfin hweak htend
  set E := relEdge F T α β
  set ω := edgeWt F T
  -- accepting walks of the powers of two
  have hpow : ∀ N : ℕ, ∃ (a : ℝ) (x : Fin d × ZMod 3) (s : List (Bool × (Fin d × ZMod 3))),
      value F T α β (2 ^ N) = a ∧ IsInit α x ∧ IsWalk E x s ∧ s.length = N ∧
      (α x.1).unbotD 0 + walkWeight ω x s + (β (walkEnd x s).1).unbotD 0 = a := by
    intro N
    obtain ⟨a, ha⟩ := WithBot.ne_bot_iff_exists.mp (hfin _ Nat.one_le_two_pow)
    obtain ⟨x, s, hx, hw, hl, hwt⟩ :=
      value_attain F T α β Nat.one_le_two_pow (not_three_dvd_two_pow N) ha.symm
    exact ⟨a, x, s, ha.symm, hx, hw, by rw [← length_labels, hl, length_binTail_two_pow], hwt⟩
  -- the maximum cycle mean `Λ`, the walk bound and the potential
  obtain ⟨Λ, x₀, γ, hγw, hγc, hγ1, hγΛ, hclosed⟩ := exists_cycle_mean E ω (by
    obtain ⟨-, x, s, -, -, hw, hl, -⟩ := hpow (Fintype.card (Fin d × ZMod 3))
    exact ⟨x, s, hw, hl.ge⟩)
  obtain ⟨M, hM⟩ := exists_edgeWt_le F T
  set C : ℝ := (Fintype.card (Fin d × ZMod 3) : ℝ) * (max M Λ - Λ)
  have hC : ∀ x s, IsWalk E x s → walkWeight ω x s ≤ Λ * s.length + C :=
    walk_le E ω (fun x c y _ => le_trans (hM x c y) (le_max_left _ _)) (le_max_right _ _) hclosed
  obtain ⟨φ, hφC, hφ⟩ := exists_potential E ω hC
  obtain ⟨Aα, hAα⟩ := exists_weight_le α
  obtain ⟨Aβ, hAβ⟩ := exists_weight_le β
  -- the cycle bound `W(x) ≤ Λ |b(x)| + C₂` on units
  have hupper : ∀ x : ℕ, 1 ≤ x → ¬ 3 ∣ x → ∀ a : ℝ, value F T α β x = a →
      a ≤ Λ * (binTail x).length + (Aα + C + Aβ) := by
    intro x hx hx3 a ha
    obtain ⟨xI, s, hI, hw, hl, hwt⟩ := value_attain F T α β hx hx3 ha
    have h1 := hC xI s hw
    have h2 := hAα xI.1
    have h3 := hAβ (walkEnd xI s).1
    rw [← length_labels, hl] at h1
    linarith
  -- properness forces `Λ > 0`
  have hΛ : 0 < Λ := by
    by_contra hΛ
    push Not at hΛ
    obtain ⟨N₀, hN₀⟩ := proper_two_pow htend (Aα + C + Aβ + 1)
    obtain ⟨a, -, -, ha, -⟩ := hpow N₀
    have h1 := hupper (2 ^ N₀) Nat.one_le_two_pow (not_three_dvd_two_pow N₀) a ha
    have h2 := hN₀ N₀ le_rfl
    rw [ha, WithBot.coe_le_coe] at h2
    rw [length_binTail_two_pow] at h1
    have : Λ * N₀ ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hΛ (Nat.cast_nonneg _)
    linarith
  -- every word has a tight walk, so the zero-path cover applies
  set TE := Tight E ω Λ φ with hTE
  have hcover : ∀ w, ∃ i, Reads TE i w := by
    intro w
    obtain ⟨x, s, hs, hl⟩ := tight_cover hfin hweak hΛ hφC hφ hγw hγc hγ1 hγΛ w
    exact ⟨x, s, hs, hl⟩
  obtain ⟨i₀, pz, hpz⟩ := exists_universal TE hcover
  -- a recurrent subset state `Q` and two return words
  obtain ⟨z₀, hz₀⟩ := exists_recurrent TE (reach TE i₀ pz)
  set Q := runSet TE (reach TE i₀ pz) z₀ with hQ
  have hret : ∀ c : Bool, ∃ r, runSet TE Q (c :: r) = Q := by
    intro c
    obtain ⟨r, hr⟩ := hz₀ [c]
    exact ⟨r, by rw [show c :: r = [c] ++ r from rfl, runSet_append]; exact hr⟩
  obtain ⟨r₀, hr₀⟩ := hret false
  obtain ⟨r₁, hr₁⟩ := hret true
  set u₁ := (false :: r₀) ++ (true :: r₁)
  set v₁ := (true :: r₁) ++ (false :: r₀)
  have hu₁ : runSet TE Q u₁ = Q := by rw [runSet_append, hr₀, hr₁]
  have hv₁ : runSet TE Q v₁ = Q := by rw [runSet_append, hr₁, hr₀]
  have hlen₁ : u₁.length = v₁.length := by simp only [u₁, v₁, List.length_append]; ring
  have hval₁ : wordValue u₁ ≠ wordValue v₁ := by
    intro h
    have : wordValue (true :: u₁) = wordValue (true :: v₁) := by
      rw [wordValue_cons_true, wordValue_cons_true, h, hlen₁]
    have h2 := congrArg binTail this
    rw [binTail_wordValue, binTail_wordValue] at h2
    simp [u₁, v₁] at h2
  have hreachQ : ∀ σ, runSet TE Q σ = Q → reach TE i₀ (pz ++ z₀ ++ σ) = Q := by
    intro σ hσ
    rw [reach_append TE i₀ (pz ++ z₀) σ, reach_append TE i₀ pz z₀, ← hQ, hσ]
  -- the endpoint `q ∈ Q` of a tight walk from `i₀`, both relevant
  obtain ⟨sq, hsq, hsql⟩ := hpz (z₀ ++ u₁)
  set q := walkEnd i₀ sq with hqdef
  have hqQ : q ∈ Q := by
    rw [← hreachQ u₁ hu₁]
    exact ⟨sq, hsq, by rw [hsql, List.append_assoc], rfl⟩
  have hsqne : sq ≠ [] := by
    intro h
    rw [h] at hsql
    simp [labels, u₁] at hsql
  have hsqE : IsWalk E i₀ sq := hsq.mono (fun _ _ _ h => h.1)
  obtain ⟨⟨xI, sI, hI, hwI, heI⟩, -⟩ := relevant_start F T α β hsqE hsqne
  obtain ⟨-, sT, hwT, hT⟩ := relevant_end F T α β hsqE hsqne
  -- the accepted family `value(1 Y σ S)`, `σ` a return word at `Q`
  set Y := labels sI ++ pz ++ z₀ with hY
  set S := labels sT with hS
  set C₁ : ℝ := Λ * (sI.length + sT.length) - ((α xI.1).unbotD 0 + walkWeight ω xI sI + φ i₀ -
    φ q + walkWeight ω q sT + (β (walkEnd q sT).1).unbotD 0) with hC₁
  have hfam : ∀ σ, runSet TE Q σ = Q →
      ((Λ * (binTail (wordValue (true :: (Y ++ σ ++ S)))).length - C₁ : ℝ) : WithBot ℝ) ≤
        value F T α β (wordValue (true :: (Y ++ σ ++ S))) ∧
      ¬ 3 ∣ wordValue (true :: (Y ++ σ ++ S)) := by
    intro σ hσ
    have hq : q ∈ reach TE i₀ (pz ++ z₀ ++ σ) := by rw [hreachQ σ hσ]; exact hqQ
    obtain ⟨tw, htw, htwl, htwe⟩ := hq
    have htwraw : IsWalk (rawEdge F T) i₀ tw := htw.mono (fun _ _ _ h => h.1.1)
    have hwt := tight_weight i₀ tw htw
    rw [htwe] at hwt
    have hacc : IsWalk (rawEdge F T) xI (sI ++ tw ++ sT) := by
      simp only [isWalk_append, walkEnd_append, heI, htwe]
      exact ⟨⟨hwI, htwraw⟩, hwT⟩
    have hend : walkEnd xI (sI ++ tw ++ sT) = walkEnd q sT := by
      simp only [walkEnd_append, heI, htwe]
    have hlab : labels (sI ++ tw ++ sT) = Y ++ σ ++ S := by
      simp only [labels_append, htwl, hY, hS, List.append_assoc]
    have hwacc : walkWeight ω xI (sI ++ tw ++ sT) =
        walkWeight ω xI sI + walkWeight ω i₀ tw + walkWeight ω q sT := by
      simp only [walkWeight_append, walkEnd_append, heI, htwe]
    have htwlen : tw.length = pz.length + z₀.length + σ.length := by
      rw [← length_labels, htwl]; simp; omega
    have hblen : (binTail (wordValue (true :: (Y ++ σ ++ S)))).length =
        sI.length + pz.length + z₀.length + σ.length + sT.length := by
      rw [binTail_wordValue]; simp [hY, hS, length_labels]; ring
    constructor
    · have := value_ge F T α β hI hacc (by rw [hend]; exact hT.1)
      rw [hend, hlab, hwacc] at this
      refine le_trans (WithBot.coe_le_coe.mpr (le_of_eq ?_)) this
      rw [hblen, hwt, htwlen, hC₁]
      push_cast
      ring
    · have hres := walkEnd_snd F T xI _ hacc
      rw [hlab, hI.2, ← wordValue_zmod, hend] at hres
      intro h3
      apply hT.2
      rw [hres]
      exact Fin.natCast_eq_zero.mpr h3
  -- order the two return words by value
  obtain ⟨u, v, hu, hv, hlen, hl, hlt⟩ : ∃ u v : List Bool, runSet TE Q u = Q ∧
      runSet TE Q v = Q ∧ u.length = v.length ∧ 2 ≤ u.length ∧ wordValue u < wordValue v := by
    rcases lt_or_gt_of_ne hval₁ with h | h
    · exact ⟨u₁, v₁, hu₁, hv₁, hlen₁, by simp [u₁]; omega, h⟩
    · exact ⟨v₁, u₁, hv₁, hu₁, hlen₁.symm, by simp [v₁]; omega, h⟩
  obtain ⟨j, hj⟩ := exists_family (fun σ => runSet TE Q σ = Q) rfl
    (fun σ τ hσ hτ => by rw [runSet_append, hσ, hτ]) hu hv hlen (by omega) hlt Y S
    (fun σ hσ => (hfam σ hσ).2)
  -- a deep enough inverse source contradicts weakness
  set C₂ := Aα + C + Aβ
  obtain ⟨D, hDdef⟩ : ∃ D : ℕ, D = ⌈(C₁ + C₂) / Λ⌉₊ + 1 := ⟨_, rfl⟩
  obtain ⟨c, hcdef⟩ : ∃ c : ℕ, c = j + 1 + D := ⟨_, rfl⟩
  obtain ⟨σ, hσ, hσl, hdiv⟩ := hj (2 * c)
  set m := wordValue (true :: (Y ++ σ ++ S)) with hm
  obtain ⟨x, hxq, hx0, hx3, -, -, hxT⟩ := L5334.inverse_segment hdiv
  have hm4 : 4 ≤ m := by
    rw [hm, wordValue_cons_true]
    have : 2 ^ 2 ≤ 2 ^ (Y ++ σ ++ S).length :=
      Nat.pow_le_pow_right (by norm_num) (by simp only [List.length_append]; omega)
    omega
  have hwk : value F T α β m ≤ value F T α β x := by
    have := weak_iterate hweak (2 * c + j) x (by rw [hxT]; omega)
    rwa [hxT] at this
  obtain ⟨ax, hax⟩ := WithBot.ne_bot_iff_exists.mp (hfin x hx0)
  have hup := hupper x hx0 hx3 ax hax.symm
  have hlow := le_trans (hfam σ hσ).1 hwk
  rw [← hax, WithBot.coe_le_coe] at hlow
  have hgain := len_gain (D := D) (inverse_eq hxq) (by omega) hx0
    (by have := two_pow_le_three_pow c; rwa [show 2 * c + j + 1 + D = 2 * c + c by omega])
  have hgainr : ((binTail x).length : ℝ) + D ≤ (binTail m).length := by exact_mod_cast hgain
  have hD : (C₁ + C₂) / Λ < D := by
    have := Nat.le_ceil ((C₁ + C₂) / Λ)
    rw [hDdef]; push_cast; linarith
  rw [div_lt_iff₀ hΛ] at hD
  have : Λ * ((binTail x).length + D) ≤ Λ * (binTail m).length :=
    mul_le_mul_of_nonneg_left hgainr hΛ.le
  nlinarith

end Collatz.L5336
