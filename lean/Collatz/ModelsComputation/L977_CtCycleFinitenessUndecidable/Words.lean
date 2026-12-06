import Mathlib

/-!
# Class transpositions and words in them

Vocabulary of the L977 fragment landing (card
`wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable`), in
`namespace Collatz.CtCycleFiniteness`, not a claim surface.

A letter `(r₁, m₁, r₂, m₂)` stands for the class transposition
`τ_{r₁(m₁), r₂(m₂)}`, which sends `r₁ + k m₁` to `r₂ + k m₂` and back for every
`k : ℤ` and fixes every other integer (Kourovka Notebook 17.57); a word is a
list of letters, acting letter by letter, its left letter first. The main
result here, `eval_of_mem_supp`, is the action of a word whose letters have
pairwise disjoint supports: each integer is moved by the one letter whose
support holds it.
-/

namespace Collatz.CtCycleFiniteness

/-- A letter `(r₁, m₁, r₂, m₂)`: the class transposition `τ_{r₁(m₁), r₂(m₂)}`. -/
abbrev Letter := ℕ × ℕ × ℕ × ℕ

/-- A word in class transpositions. -/
abbrev Word := List Letter

/-- The residue class `r(m)` as a predicate on `ℤ`. -/
def InClass (r m : ℕ) (x : ℤ) : Prop := x % (m : ℤ) = r

instance (r m : ℕ) (x : ℤ) : Decidable (InClass r m x) :=
  inferInstanceAs (Decidable (x % (m : ℤ) = r))

/-- A letter is a class transposition: positive moduli, canonical
representatives and disjoint classes. -/
def Letter.Valid (l : Letter) : Prop :=
  0 < l.2.1 ∧ l.1 < l.2.1 ∧ 0 < l.2.2.2 ∧ l.2.2.1 < l.2.2.2 ∧
    ∀ x : ℤ, ¬ (InClass l.1 l.2.1 x ∧ InClass l.2.2.1 l.2.2.2 x)

/-- The support of a letter: the union of its two classes. -/
def Letter.Supp (l : Letter) (x : ℤ) : Prop :=
  InClass l.1 l.2.1 x ∨ InClass l.2.2.1 l.2.2.2 x

/-- The action of one letter on `ℤ`. -/
def apply1 (l : Letter) (x : ℤ) : ℤ :=
  if InClass l.1 l.2.1 x then l.2.2.1 + l.2.2.2 * ((x - l.1) / l.2.1)
  else if InClass l.2.2.1 l.2.2.2 x then l.1 + l.2.1 * ((x - l.2.2.1) / l.2.2.2)
  else x

/-- The permutation of `ℤ` a word denotes, its left letter acting first. -/
def eval (w : Word) (x : ℤ) : ℤ := w.foldl (fun y l => apply1 l y) x

/-- Every modulus of every letter has no prime factor outside `P`. -/
def Smooth (P : List ℕ) (w : Word) : Prop :=
  ∀ l ∈ w, ∀ p : ℕ, p.Prime → (p ∣ l.2.1 ∨ p ∣ l.2.2.2) → p ∈ P

/-- Every letter of the word is a class transposition. -/
def ValidWord (w : Word) : Prop := ∀ l ∈ w, l.Valid

/-- A map of `ℤ` has only finite cycles: every integer returns to itself. -/
def OnlyFiniteCycles (g : ℤ → ℤ) : Prop := ∀ n : ℤ, ∃ t : ℕ, 0 < t ∧ g^[t] n = n

/-- A map of `ℤ` has a finite cycle: some integer returns to itself. -/
def HasFiniteCycle (g : ℤ → ℤ) : Prop := ∃ n : ℤ, ∃ t : ℕ, 0 < t ∧ g^[t] n = n

/-- A map of `ℤ` has no finite cycle. -/
def NoFiniteCycle (g : ℤ → ℤ) : Prop := ¬ HasFiniteCycle g

/-- An algorithm decides `P` on the inputs satisfying `S`: a computable
Boolean function agrees with `P` on every such input. -/
def DecidableOn {α : Type} [Primcodable α] (S P : α → Prop) : Prop :=
  ∃ f : α → Bool, Computable f ∧ ∀ a, S a → (f a = true ↔ P a)

section letter

variable {l : Letter} {x : ℤ}

lemma inClass_add_mul {r m : ℕ} (hrm : r < m) (k : ℤ) : InClass r m (r + m * k) := by
  unfold InClass
  have hm : (0 : ℤ) < m := by omega
  rw [Int.add_mul_emod_self_left]
  exact Int.emod_eq_of_lt (by omega) (by omega)

lemma eq_add_mul_div {r m : ℕ} {x : ℤ} (h : InClass r m x) :
    x = r + m * ((x - r) / m) := by
  unfold InClass at h
  have h1 := Int.emod_add_ediv_mul x m
  rcases Nat.eq_zero_or_pos m with hm | hm
  · subst hm; simp at h ⊢; omega
  · have h2 : x - r = m * (x / m) := by rw [← h]; linarith
    rw [h2, Int.mul_ediv_cancel_left _ (by omega)]
    linarith

lemma apply1_of_inClass₁ (hx : InClass l.1 l.2.1 x) :
    apply1 l x = l.2.2.1 + l.2.2.2 * ((x - l.1) / l.2.1) := by
  simp [apply1, hx]

lemma apply1_of_inClass₂ (hl : l.Valid) (hx : InClass l.2.2.1 l.2.2.2 x) :
    apply1 l x = l.1 + l.2.1 * ((x - l.2.2.1) / l.2.2.2) := by
  have h1 : ¬ InClass l.1 l.2.1 x := fun h => hl.2.2.2.2 x ⟨h, hx⟩
  simp [apply1, h1, hx]

lemma apply1_of_not_supp (hx : ¬ l.Supp x) : apply1 l x = x := by
  unfold Letter.Supp at hx
  push Not at hx
  simp [apply1, hx.1, hx.2]

lemma supp_apply1 (hl : l.Valid) (hx : l.Supp x) : l.Supp (apply1 l x) := by
  rcases hx with hx | hx
  · rw [apply1_of_inClass₁ hx]
    exact Or.inr (inClass_add_mul hl.2.2.2.1 _)
  · rw [apply1_of_inClass₂ hl hx]
    exact Or.inl (inClass_add_mul hl.2.1 _)

/-- The class transposition sends `r₁ + k m₁` to `r₂ + k m₂`. -/
lemma apply1_add_mul₁ (hl : l.Valid) (k : ℤ) :
    apply1 l (l.1 + l.2.1 * k) = l.2.2.1 + l.2.2.2 * k := by
  rw [apply1_of_inClass₁ (inClass_add_mul hl.2.1 k)]
  have hm : (l.2.1 : ℤ) ≠ 0 := by have := hl.1; omega
  congr 2
  rw [show (l.1 : ℤ) + l.2.1 * k - l.1 = l.2.1 * k by ring, Int.mul_ediv_cancel_left _ hm]

/-- The class transposition sends `r₂ + k m₂` to `r₁ + k m₁`. -/
lemma apply1_add_mul₂ (hl : l.Valid) (k : ℤ) :
    apply1 l (l.2.2.1 + l.2.2.2 * k) = l.1 + l.2.1 * k := by
  rw [apply1_of_inClass₂ hl (inClass_add_mul hl.2.2.2.1 k)]
  have hm : (l.2.2.2 : ℤ) ≠ 0 := by have := hl.2.2.1; omega
  congr 2
  rw [show (l.2.2.1 : ℤ) + l.2.2.2 * k - l.2.2.1 = l.2.2.2 * k by ring,
    Int.mul_ediv_cancel_left _ hm]

end letter

section word

/-- Letters with disjoint supports. -/
def SuppDisjoint (l l' : Letter) : Prop := ∀ x : ℤ, ¬ (l.Supp x ∧ l'.Supp x)

@[simp] lemma eval_nil (x : ℤ) : eval [] x = x := rfl

@[simp] lemma eval_cons (l : Letter) (w : Word) (x : ℤ) :
    eval (l :: w) x = eval w (apply1 l x) := rfl

lemma eval_append (w w' : Word) (x : ℤ) : eval (w ++ w') x = eval w' (eval w x) := by
  simp [eval, List.foldl_append]

/-- A word fixes every integer outside the supports of its letters. -/
lemma eval_of_not_supp {w : Word} {x : ℤ} (hx : ∀ l ∈ w, ¬ l.Supp x) : eval w x = x := by
  induction w generalizing x with
  | nil => rfl
  | cons l w ih =>
    rw [eval_cons, apply1_of_not_supp (hx l (by simp))]
    exact ih fun l' hl' => hx l' (by simp [hl'])

/-- A word whose letters are class transpositions with pairwise disjoint
supports moves an integer in the support of one of its letters by that letter
alone. -/
lemma eval_of_mem_supp {w : Word} (hv : ValidWord w) (hd : w.Pairwise SuppDisjoint)
    {l : Letter} (hl : l ∈ w) {x : ℤ} (hx : l.Supp x) : eval w x = apply1 l x := by
  induction w generalizing x with
  | nil => simp at hl
  | cons l₀ w ih =>
    rw [List.pairwise_cons] at hd
    rw [eval_cons]
    rcases List.mem_cons.mp hl with rfl | hlw
    · -- the first letter moves `x` into its own support, which no later letter meets
      have hv₀ : l.Valid := hv l (by simp)
      have hs := supp_apply1 hv₀ hx
      exact eval_of_not_supp fun l' hl' hs' => hd.1 l' hl' _ ⟨hs, hs'⟩
    · -- the first letter fixes `x`, which lies in the support of a later letter
      have hx₀ : ¬ l₀.Supp x := fun h => hd.1 l hlw x ⟨h, hx⟩
      rw [apply1_of_not_supp hx₀]
      exact ih (fun l' hl' => hv l' (by simp [hl'])) hd.2 hlw hx

end word

end Collatz.CtCycleFiniteness
