/-
Collatz/ModelsComputation/L5355_SignedArcticUniformDropObstruction/Machinery.lean -- min-plus
automaton machinery for claim L5355.

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction.

The structural part of the proof for finite min-plus word automata with
real weights: entries and paths, the Boolean support monoid and its
minimal-ideal marker word, transport of principal rows, lineage
bounds, the spread theorem `spread_zero` (the least and the greatest
finite entry of a non-killed component have one rate), the bound (N)
on fair words, the configuration rates `muX` with the piece bounds
`chain_lower` and `word_upper`, aligning words and support matching.
`Proof.lean` applies it to the negated max-plus automaton. The module
follows the min-plus machinery of the Lean proof of claim L5342.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5355_SignedArcticUniformDropObstruction.Statement

namespace Collatz.L5355

/-- The min-plus product of a row with a matrix:
`(v ⊗ A) j = min_i (v i + A i j)` in `WithTop ℝ`. -/
def rowMul {d : ℕ} (v : Fin d → WithTop ℝ) (A : Fin d → Fin d → WithTop ℝ) :
    Fin d → WithTop ℝ :=
  fun j => Finset.univ.inf fun i => v i + A i j

/-- The row `alpha A_(w_1) ... A_(w_k)` for a binary word `w` read left
to right, the digit `false` selecting `A0` and `true` selecting `A1`. -/
def rowWord {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (α : Fin d → WithTop ℝ)
    (w : List Bool) : Fin d → WithTop ℝ :=
  w.foldl (fun v c => rowMul v (if c then A1 else A0)) α

/-- The min-plus pairing of a row with a column: `min_j (v j + beta j)`. -/
def pairing {d : ℕ} (v β : Fin d → WithTop ℝ) : WithTop ℝ :=
  Finset.univ.inf fun j => v j + β j

/-- The scalar `alpha A_w beta` of a binary word `w`. -/
def wordValue {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ)
    (w : List Bool) : WithTop ℝ :=
  pairing (rowWord A0 A1 α w) β

variable {d : ℕ}

/-! ## Min-plus calculus -/

/-- The digit matrix: `A0` for the digit `false`, `A1` for `true`. -/
def digitMat (A0 A1 : Fin d → Fin d → WithTop ℝ) (c : Bool) : Fin d → Fin d → WithTop ℝ :=
  if c then A1 else A0

/-- The unit row at the state `i`: `0` at `i`, `⊤` elsewhere. -/
def unitRow (i : Fin d) : Fin d → WithTop ℝ :=
  fun j => if j = i then 0 else ⊤

lemma add_finset_inf {ι : Type} (s : Finset ι) (f : ι → WithTop ℝ) (t : WithTop ℝ) :
    t + s.inf f = s.inf (fun i => t + f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.inf_insert, Finset.inf_insert, ← ih]
    exact (min_add_add_left t (f a) (s.inf f)).symm

lemma rowWord_nil (A0 A1 : Fin d → Fin d → WithTop ℝ) (α : Fin d → WithTop ℝ) :
    rowWord A0 A1 α [] = α := rfl

lemma rowWord_append (A0 A1 : Fin d → Fin d → WithTop ℝ) (α : Fin d → WithTop ℝ)
    (u v : List Bool) :
    rowWord A0 A1 α (u ++ v) = rowWord A0 A1 (rowWord A0 A1 α u) v := by
  simp [rowWord, List.foldl_append]

lemma rowWord_cons (A0 A1 : Fin d → Fin d → WithTop ℝ) (α : Fin d → WithTop ℝ)
    (c : Bool) (w : List Bool) :
    rowWord A0 A1 α (c :: w) = rowWord A0 A1 (rowMul α (digitMat A0 A1 c)) w := rfl

lemma rowWord_concat (A0 A1 : Fin d → Fin d → WithTop ℝ) (α : Fin d → WithTop ℝ)
    (w : List Bool) (c : Bool) :
    rowWord A0 A1 α (w ++ [c]) = rowMul (rowWord A0 A1 α w) (digitMat A0 A1 c) := by
  rw [rowWord_append]; rfl

lemma rowMul_mono {v v' : Fin d → WithTop ℝ} (h : v ≤ v') (A : Fin d → Fin d → WithTop ℝ) :
    rowMul v A ≤ rowMul v' A := by
  intro j
  unfold rowMul
  exact Finset.inf_mono_fun fun i _ => add_le_add (h i) le_rfl

lemma rowMul_add_const (t : WithTop ℝ) (v : Fin d → WithTop ℝ) (A : Fin d → Fin d → WithTop ℝ) :
    rowMul (fun i => t + v i) A = fun j => t + rowMul v A j := by
  funext j
  unfold rowMul
  rw [add_finset_inf]
  simp only [add_assoc]

lemma rowWord_mono (A0 A1 : Fin d → Fin d → WithTop ℝ) (w : List Bool) :
    ∀ {v v' : Fin d → WithTop ℝ}, v ≤ v' → rowWord A0 A1 v w ≤ rowWord A0 A1 v' w := by
  induction w with
  | nil => intro v v' h; exact h
  | cons c w ih =>
    intro v v' h
    rw [rowWord_cons, rowWord_cons]
    exact ih (rowMul_mono h _)

lemma rowWord_add_const (A0 A1 : Fin d → Fin d → WithTop ℝ) (w : List Bool) :
    ∀ (t : WithTop ℝ) (v : Fin d → WithTop ℝ),
      rowWord A0 A1 (fun i => t + v i) w = fun j => t + rowWord A0 A1 v w j := by
  induction w with
  | nil => intro t v; rfl
  | cons c w ih =>
    intro t v
    rw [rowWord_cons, rowWord_cons, rowMul_add_const, ih]

lemma le_add_unitRow (v : Fin d → WithTop ℝ) (i : Fin d) :
    v ≤ fun j => v i + unitRow i j := by
  intro j
  by_cases hj : j = i
  · subst hj; simp [unitRow]
  · simp [unitRow, hj]

/-- A row factors through any single state `i`. -/
lemma rowWord_le_through (A0 A1 : Fin d → Fin d → WithTop ℝ) (v : Fin d → WithTop ℝ)
    (i : Fin d) (w : List Bool) (j : Fin d) :
    rowWord A0 A1 v w j ≤ v i + rowWord A0 A1 (unitRow i) w j := by
  have h := rowWord_mono A0 A1 w (le_add_unitRow v i)
  rw [rowWord_add_const] at h
  exact h j

lemma pairing_mono {v v' : Fin d → WithTop ℝ} (h : v ≤ v') (β : Fin d → WithTop ℝ) :
    pairing v β ≤ pairing v' β :=
  Finset.inf_mono_fun fun j _ => add_le_add (h j) le_rfl

lemma pairing_add_const (t : WithTop ℝ) (v β : Fin d → WithTop ℝ) :
    pairing (fun i => t + v i) β = t + pairing v β := by
  unfold pairing
  rw [add_finset_inf]
  simp only [add_assoc]

/-- The pairing factors through any single state `i`. -/
lemma pairing_le_through (v β : Fin d → WithTop ℝ) (i : Fin d) :
    pairing v β ≤ v i + pairing (unitRow i) β := by
  have h := pairing_mono (le_add_unitRow v i) β
  rwa [pairing_add_const] at h

/-- The `k`-fold concatenation power of a word. -/
def wordPow (c : List Bool) (k : ℕ) : List Bool :=
  (List.replicate k c).flatten

/-! ## Numerals -/

/-- The numeral whose binary word is `1 w`. -/
def numOf (w : List Bool) : ℕ :=
  w.foldl (fun n c => 2 * n + c.toNat) 1

lemma numOf_concat (w : List Bool) (c : Bool) :
    numOf (w ++ [c]) = 2 * numOf w + c.toNat := by
  simp [numOf, List.foldl_append]

lemma one_le_numOf (w : List Bool) : 1 ≤ numOf w := by
  induction w using List.reverseRecOn with
  | nil => simp [numOf]
  | append_singleton w c ih => rw [numOf_concat]; omega

lemma binTail_double_add (m : ℕ) (hm : 1 ≤ m) (c : Bool) :
    binTail (2 * m + c.toNat) = binTail m ++ [c] := by
  have hbits : (2 * m + c.toNat).bits = c :: m.bits := by
    cases c
    · simpa using Nat.bit0_bits m (by omega)
    · simpa using Nat.bit1_bits m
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

lemma binTail_numOf (w : List Bool) : binTail (numOf w) = w := by
  induction w using List.reverseRecOn with
  | nil => rfl
  | append_singleton w c ih =>
    rw [numOf_concat, binTail_double_add _ (one_le_numOf w), ih]

/-! ## Entries and paths -/

/-- The entry `(A_w)_{ij}` of the min-plus product of a word. -/
def ent (A0 A1 : Fin d → Fin d → WithTop ℝ) (i : Fin d) (w : List Bool) (j : Fin d) :
    WithTop ℝ :=
  rowWord A0 A1 (unitRow i) w j

lemma finset_inf_add {ι : Type} (s : Finset ι) (f : ι → WithTop ℝ) (t : WithTop ℝ) :
    s.inf f + t = s.inf (fun i => f i + t) := by
  rw [add_comm, add_finset_inf]; simp only [add_comm]

lemma inf_add_unitRow (r : Fin d → WithTop ℝ) (j : Fin d) :
    Finset.univ.inf (fun k => r k + unitRow k j) = r j := by
  apply le_antisymm
  · calc _ ≤ r j + unitRow j j := Finset.inf_le (f := fun k => r k + unitRow k j) (Finset.mem_univ j)
      _ = r j := by simp [unitRow]
  · apply Finset.le_inf; intro k _
    by_cases hk : j = k
    · subst hk; simp [unitRow]
    · simp [unitRow, hk]

lemma inf_unitRow_add (i : Fin d) (f : Fin d → WithTop ℝ) :
    Finset.univ.inf (fun l => unitRow i l + f l) = f i := by
  apply le_antisymm
  · calc _ ≤ unitRow i i + f i := Finset.inf_le (f := fun l => unitRow i l + f l) (Finset.mem_univ i)
      _ = f i := by simp [unitRow]
  · apply Finset.le_inf; intro l _
    by_cases hl : l = i
    · subst hl; simp [unitRow]
    · simp [unitRow, hl]

lemma rowMul_unitRow (i : Fin d) (A : Fin d → Fin d → WithTop ℝ) :
    rowMul (unitRow i) A = A i := by
  funext k; exact inf_unitRow_add i (fun l => A l k)

/-- A row times a word factors through the entries of the word. -/
lemma rowWord_eq_inf (A0 A1 : Fin d → Fin d → WithTop ℝ) (w : List Bool) :
    ∀ (r : Fin d → WithTop ℝ) (j : Fin d),
      rowWord A0 A1 r w j = Finset.univ.inf (fun k => r k + ent A0 A1 k w j) := by
  induction w with
  | nil => intro r j; exact (inf_add_unitRow r j).symm
  | cons c w ih =>
    intro r j
    simp only [ent, rowWord_cons]
    rw [ih]
    simp_rw [ih (rowMul (unitRow _) _), rowMul_unitRow]
    simp only [ent, rowMul]
    simp_rw [finset_inf_add, add_finset_inf]
    rw [Finset.inf_comm]
    simp only [add_assoc]

lemma ent_append (A0 A1 : Fin d → Fin d → WithTop ℝ) (i : Fin d) (u w : List Bool)
    (j : Fin d) :
    ent A0 A1 i (u ++ w) j = Finset.univ.inf (fun k => ent A0 A1 i u k + ent A0 A1 k w j) := by
  unfold ent
  rw [rowWord_append, rowWord_eq_inf]
  rfl

lemma ent_nil (A0 A1 : Fin d → Fin d → WithTop ℝ) (i j : Fin d) :
    ent A0 A1 i [] j = unitRow i j := rfl

lemma ent_single (A0 A1 : Fin d → Fin d → WithTop ℝ) (i : Fin d) (c : Bool) (k : Fin d) :
    ent A0 A1 i [c] k = digitMat A0 A1 c i k := by
  unfold ent
  rw [show ([c] : List Bool) = [] ++ [c] from rfl, rowWord_concat, rowWord_nil, rowMul_unitRow]

lemma ent_cons (A0 A1 : Fin d → Fin d → WithTop ℝ) (i : Fin d) (c : Bool) (w : List Bool)
    (j : Fin d) :
    ent A0 A1 i (c :: w) j =
      Finset.univ.inf (fun k => digitMat A0 A1 c i k + ent A0 A1 k w j) := by
  rw [show c :: w = [c] ++ w from rfl, ent_append]
  simp_rw [ent_single]

/-- The weight of the path from `i` reading `w` through the states `ks`
(the state after each digit); `⊤` when the lengths disagree. -/
def pathW (A0 A1 : Fin d → Fin d → WithTop ℝ) : Fin d → List Bool → List (Fin d) → WithTop ℝ
  | _, [], [] => 0
  | i, c :: w, k :: ks => digitMat A0 A1 c i k + pathW A0 A1 k w ks
  | _, _, _ => ⊤

/-- The final state of a path from `i` through `ks`. -/
def pathEnd (i : Fin d) (ks : List (Fin d)) : Fin d :=
  (i :: ks).getLast (List.cons_ne_nil _ _)

lemma pathEnd_cons (i k : Fin d) (ks : List (Fin d)) : pathEnd i (k :: ks) = pathEnd k ks := by
  simp [pathEnd, List.getLast_cons]

lemma exists_path (A0 A1 : Fin d → Fin d → WithTop ℝ) (w : List Bool) :
    ∀ (i j : Fin d) (x : ℝ), ent A0 A1 i w j = x →
      ∃ ks : List (Fin d), ks.length = w.length ∧ pathEnd i ks = j ∧ pathW A0 A1 i w ks = x := by
  induction w with
  | nil =>
    intro i j x h
    rw [ent_nil, unitRow] at h
    by_cases hj : j = i
    · subst hj
      refine ⟨[], rfl, rfl, ?_⟩
      simp at h; simp [pathW, h]
    · simp [hj] at h
  | cons c w ih =>
    intro i j x h
    rw [ent_cons] at h
    obtain ⟨k, -, hk⟩ := Finset.exists_mem_eq_inf Finset.univ ⟨i, Finset.mem_univ i⟩
      (fun k => digitMat A0 A1 c i k + ent A0 A1 k w j)
    rw [hk] at h
    obtain ⟨a, ha⟩ : ∃ a : ℝ, digitMat A0 A1 c i k = a := by
      cases h' : digitMat A0 A1 c i k with
      | top => rw [h'] at h; simp at h
      | coe a => exact ⟨a, rfl⟩
    obtain ⟨y, hy⟩ : ∃ y : ℝ, ent A0 A1 k w j = y := by
      cases h' : ent A0 A1 k w j with
      | top => rw [h'] at h; simp at h
      | coe y => exact ⟨y, rfl⟩
    obtain ⟨ks, hlen, hend, hw⟩ := ih k j y hy
    refine ⟨k :: ks, by simp [hlen], by rw [pathEnd_cons, hend], ?_⟩
    rw [pathW, hw, ha, ← h, ha, hy]

/-! ## Accessible and coaccessible states -/

section Accessibility

variable (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ)

/-- `i` is reachable from the initial support. -/
def Accessible (i : Fin d) : Prop :=
  ∃ u : List Bool, rowWord A0 A1 α u i ≠ ⊤

/-- `i` reaches the terminal support. -/
def Coaccessible (i : Fin d) : Prop :=
  ∃ v : List Bool, pairing (rowWord A0 A1 (unitRow i) v) β ≠ ⊤

lemma accessible_of_ent {i k : Fin d} (hi : Accessible A0 A1 α i) {w : List Bool}
    (hw : ent A0 A1 i w k ≠ ⊤) : Accessible A0 A1 α k := by
  obtain ⟨u, hu⟩ := hi
  refine ⟨u ++ w, ?_⟩
  rw [rowWord_append]
  exact ne_top_of_le_ne_top (WithTop.add_ne_top.mpr ⟨hu, hw⟩)
    (rowWord_le_through A0 A1 _ i w k)

lemma coaccessible_of_ent {k j : Fin d} (hj : Coaccessible A0 A1 β j) {w : List Bool}
    (hw : ent A0 A1 k w j ≠ ⊤) : Coaccessible A0 A1 β k := by
  obtain ⟨v, hv⟩ := hj
  refine ⟨w ++ v, ?_⟩
  rw [rowWord_append]
  have h := rowWord_mono A0 A1 v (le_add_unitRow (rowWord A0 A1 (unitRow k) w) j)
  rw [rowWord_add_const] at h
  refine ne_top_of_le_ne_top ?_ (le_trans (pairing_mono h β) (le_of_eq (pairing_add_const _ _ _)))
  exact WithTop.add_ne_top.mpr ⟨hw, hv⟩

end Accessibility

/-! ## Uniform path bounds -/

lemma coe_add_split {a b : WithTop ℝ} {x : ℝ} (h : a + b = x) :
    ∃ a' b' : ℝ, a = a' ∧ b = b' ∧ a' + b' = x := by
  cases a with
  | top => simp at h
  | coe a' =>
    cases b with
    | top => simp at h
    | coe b' => exact ⟨a', b', rfl, rfl, by exact_mod_cast h⟩

/-- A bound on the absolute value of every finite digit entry. -/
def entBound (A0 A1 : Fin d → Fin d → WithTop ℝ) : ℝ :=
  ∑ c : Bool, ∑ i : Fin d, ∑ k : Fin d, |WithTop.untopD 0 (digitMat A0 A1 c i k)|

lemma entBound_nonneg (A0 A1 : Fin d → Fin d → WithTop ℝ) : 0 ≤ entBound A0 A1 :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ =>
    Finset.sum_nonneg fun _ _ => abs_nonneg _

lemma abs_le_entBound (A0 A1 : Fin d → Fin d → WithTop ℝ) {c : Bool} {i k : Fin d} {a : ℝ}
    (h : digitMat A0 A1 c i k = a) : |a| ≤ entBound A0 A1 := by
  have e : |a| = |WithTop.untopD 0 (digitMat A0 A1 c i k)| := by rw [h]; rfl
  rw [e, entBound]
  calc |WithTop.untopD 0 (digitMat A0 A1 c i k)|
      ≤ ∑ k' : Fin d, |WithTop.untopD 0 (digitMat A0 A1 c i k')| :=
        Finset.single_le_sum (f := fun k' => |WithTop.untopD 0 (digitMat A0 A1 c i k')|)
          (fun _ _ => abs_nonneg _) (Finset.mem_univ k)
    _ ≤ ∑ i' : Fin d, ∑ k' : Fin d, |WithTop.untopD 0 (digitMat A0 A1 c i' k')| :=
        Finset.single_le_sum (f := fun i' => ∑ k' : Fin d, |WithTop.untopD 0 (digitMat A0 A1 c i' k')|)
          (fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _) (Finset.mem_univ i)
    _ ≤ _ :=
        Finset.single_le_sum
          (f := fun c' => ∑ i' : Fin d, ∑ k' : Fin d, |WithTop.untopD 0 (digitMat A0 A1 c' i' k')|)
          (fun _ _ => Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _)
          (Finset.mem_univ c)

/-- A finite path weight is within `|w| * entBound` of zero. -/
lemma pathW_bounds (A0 A1 : Fin d → Fin d → WithTop ℝ) (w : List Bool) :
    ∀ (i : Fin d) (ks : List (Fin d)) (x : ℝ), pathW A0 A1 i w ks = x →
      -(w.length * entBound A0 A1) ≤ x ∧ x ≤ w.length * entBound A0 A1 := by
  induction w with
  | nil =>
    intro i ks x h
    cases ks with
    | nil =>
      simp only [pathW] at h
      have : x = 0 := by exact_mod_cast h.symm
      simp [this]
    | cons k ks => simp [pathW] at h
  | cons c w ih =>
    intro i ks x h
    cases ks with
    | nil => simp [pathW] at h
    | cons k ks =>
      simp only [pathW] at h
      obtain ⟨a, y, ha, hy, hxy⟩ := coe_add_split h
      have h1 := abs_le_entBound A0 A1 ha
      have h2 := ih k ks y hy
      rw [abs_le] at h1
      simp only [List.length_cons, Nat.cast_add, Nat.cast_one]
      constructor <;> nlinarith [h1.1, h1.2, h2.1, h2.2]

section PathBounds

variable (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ)

lemma wordValue_eq_inf (w : List Bool) :
    wordValue A0 A1 α β w =
      Finset.univ.inf fun i => Finset.univ.inf fun j => α i + ent A0 A1 i w j + β j := by
  unfold wordValue pairing
  simp_rw [rowWord_eq_inf, finset_inf_add]
  rw [Finset.inf_comm]

lemma pairing_unitRow (j : Fin d) : pairing (unitRow j) β = β j :=
  inf_unitRow_add j β

/-- A finite value is attained along a path from an accessible state
with finite initial weight to a coaccessible state with finite terminal
weight. -/
lemma exists_value_path {w : List Bool} {x : ℝ} (hx : wordValue A0 A1 α β w = x) :
    ∃ (i j : Fin d) (a e b : ℝ), α i = a ∧ ent A0 A1 i w j = e ∧ β j = b ∧ a + e + b = x ∧
      Accessible A0 A1 α i ∧ Coaccessible A0 A1 β j := by
  rw [wordValue_eq_inf] at hx
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := by
    rcases d with _ | d
    · simp [Finset.univ_eq_empty] at hx
    · exact ⟨0, Finset.mem_univ _⟩
  obtain ⟨i, -, hi⟩ := Finset.exists_mem_eq_inf _ hne
    (fun i => Finset.univ.inf fun j => α i + ent A0 A1 i w j + β j)
  rw [hi] at hx
  obtain ⟨j, -, hj⟩ := Finset.exists_mem_eq_inf _ hne (fun j => α i + ent A0 A1 i w j + β j)
  rw [hj] at hx
  obtain ⟨ae, b, hae, hb, hsum⟩ := coe_add_split hx
  obtain ⟨a, e, ha, he, hae'⟩ := coe_add_split hae
  refine ⟨i, j, a, e, b, ha, he, hb, by rw [hae', hsum], ⟨[], ?_⟩, ⟨[], ?_⟩⟩
  · rw [rowWord_nil, ha]; exact WithTop.coe_ne_top
  · rw [rowWord_nil, pairing_unitRow, hb]; exact WithTop.coe_ne_top

end PathBounds

/-! ## The affine parity identity -/

/-- (T): every parity word `σ` of length `m` with `a` odd steps has a
residue `r < 2^m` and an offset `c < 3^a` with
`T^m(r + 2^m t) = c + 3^a t` for every `t`; the orbit has parity `σ`,
and its `i`-th value is at least `2^(m-i) t`. -/
theorem affine_parity (σ : List Bool) :
    ∃ r c : ℕ, r < 2 ^ σ.length ∧ c < 3 ^ σ.count true ∧ ∀ t : ℕ,
      collatzT^[σ.length] (r + 2 ^ σ.length * t) = c + 3 ^ σ.count true * t ∧
      (∀ i < σ.length, collatzT^[i] (r + 2 ^ σ.length * t) % 2 = (σ.getD i false).toNat) ∧
      (∀ i ≤ σ.length, 2 ^ (σ.length - i) * t ≤ collatzT^[i] (r + 2 ^ σ.length * t)) := by
  induction σ using List.reverseRecOn with
  | nil =>
    refine ⟨0, 0, by simp, by simp, fun t => ⟨by simp, by simp, ?_⟩⟩
    intro i hi
    simp at hi; subst hi; simp
  | append_singleton σ b ih =>
    obtain ⟨r, c, hr, hc, hrc⟩ := ih
    have hQodd : 3 ^ σ.count true % 2 = 1 := by rw [Nat.pow_mod]; simp
    generalize hQ : 3 ^ σ.count true = Q at hc hrc hQodd
    have hQpos : 1 ≤ Q := by omega
    -- the parity-fixing digit
    obtain ⟨t0, ht0, ht0b⟩ : ∃ t0 : ℕ, t0 ≤ 1 ∧ (c + Q * t0) % 2 = b.toNat := by
      rcases Nat.mod_two_eq_zero_or_one c with h | h <;> cases b
      · exact ⟨0, by omega, by simp [h]⟩
      · exact ⟨1, le_rfl, by simp; omega⟩
      · exact ⟨1, le_rfl, by simp; omega⟩
      · exact ⟨0, by omega, by simp [h]⟩
    have hlen : (σ ++ [b]).length = σ.length + 1 := by simp
    have hcount : (σ ++ [b]).count true = σ.count true + b.toNat := by
      cases b <;> simp
    have hX : c + Q * t0 < 2 * Q := by
      rcases Nat.le_one_iff_eq_zero_or_eq_one.mp ht0 with h | h <;> subst h <;> omega
    have hgetL : ∀ i < σ.length, (σ ++ [b]).getD i false = σ.getD i false := by
      intro i hi
      simp [List.getD_eq_getElem?_getD, List.getElem?_append_left hi]
    have hgetR : (σ ++ [b]).getD σ.length false = b := by
      simp [List.getD_eq_getElem?_getD]
    have hr' : r + 2 ^ σ.length * t0 < 2 ^ (σ.length + 1) := by
      rw [pow_succ]
      have : 2 ^ σ.length * t0 ≤ 2 ^ σ.length * 1 := Nat.mul_le_mul_left _ ht0
      omega
    have key : ∀ t : ℕ, r + 2 ^ σ.length * t0 + 2 ^ (σ.length + 1) * t =
        r + 2 ^ σ.length * (t0 + 2 * t) := by intro t; ring
    have e : ∀ t : ℕ, c + Q * (t0 + 2 * t) = (c + Q * t0) + 2 * (Q * t) := by intro t; ring
    have hlow : ∀ t : ℕ, ∀ i < σ.length + 1, i ≤ σ.length →
        2 ^ (σ.length + 1 - i) * t ≤
          collatzT^[i] (r + 2 ^ σ.length * (t0 + 2 * t)) := by
      intro t i _ hi
      have h := (hrc (t0 + 2 * t)).2.2 i hi
      have e2 : 2 ^ (σ.length + 1 - i) * t = 2 ^ (σ.length - i) * (2 * t) := by
        rw [show σ.length + 1 - i = (σ.length - i) + 1 by omega, pow_succ]; ring
      rw [e2]
      exact le_trans (Nat.mul_le_mul_left _ (by omega)) h
    cases b
    · -- an even step
      refine ⟨r + 2 ^ σ.length * t0, (c + Q * t0) / 2, by rw [hlen]; exact hr', ?_,
        fun t => ?_⟩
      · rw [hcount]; simp only [Bool.toNat_false, add_zero]; rw [hQ]; omega
      · obtain ⟨h1, h2, _⟩ := hrc (t0 + 2 * t)
        have hev : (c + Q * t0) % 2 = 0 := by simpa using ht0b
        rw [hlen, key, hcount]
        simp only [Bool.toNat_false, add_zero]
        rw [hQ]
        refine ⟨?_, ?_, ?_⟩
        · rw [Function.iterate_succ_apply', h1]
          unfold collatzT
          rw [e, if_pos (by omega)]
          omega
        · intro i hi
          rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hi | hi
          · rw [h2 i hi, hgetL i hi]
          · subst hi
            rw [h1, e, hgetR]; simp; omega
        · intro i hi
          rcases Nat.lt_succ_iff_lt_or_eq.mp (Nat.lt_succ_of_le hi) with hi' | hi'
          · exact hlow t i hi' (by omega)
          · subst hi'
            rw [Nat.sub_self, pow_zero, one_mul, Function.iterate_succ_apply', h1]
            unfold collatzT
            rw [e, if_pos (by omega)]
            have : t ≤ Q * t := Nat.le_mul_of_pos_left t hQpos
            omega
    · -- an odd step
      refine ⟨r + 2 ^ σ.length * t0, (3 * (c + Q * t0) + 1) / 2, by rw [hlen]; exact hr', ?_,
        fun t => ?_⟩
      · rw [hcount]; simp only [Bool.toNat_true]; rw [pow_succ, hQ]; omega
      · obtain ⟨h1, h2, _⟩ := hrc (t0 + 2 * t)
        have hodd : (c + Q * t0) % 2 = 1 := by simpa using ht0b
        rw [hlen, key, hcount]
        simp only [Bool.toNat_true]
        rw [pow_succ, hQ]
        refine ⟨?_, ?_, ?_⟩
        · rw [Function.iterate_succ_apply', h1]
          unfold collatzT
          rw [e, if_neg (by omega)]
          have : Q * 3 * t = 3 * (Q * t) := by ring
          rw [this]; omega
        · intro i hi
          rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hi | hi
          · rw [h2 i hi, hgetL i hi]
          · subst hi
            rw [h1, e, hgetR]; simp; omega
        · intro i hi
          rcases Nat.lt_succ_iff_lt_or_eq.mp (Nat.lt_succ_of_le hi) with hi' | hi'
          · exact hlow t i hi' (by omega)
          · subst hi'
            rw [Nat.sub_self, pow_zero, one_mul, Function.iterate_succ_apply', h1]
            unfold collatzT
            rw [e, if_neg (by omega)]
            have : t ≤ Q * t := Nat.le_mul_of_pos_left t hQpos
            have : Q * 3 * t = 3 * (Q * t) := by ring
            omega

/-! ## Terras residues -/

/-- Residues with the same first `k` parities agree modulo `2^k`. -/
lemma modEq_of_parity (k : ℕ) : ∀ x y : ℕ,
    (∀ i < k, collatzT^[i] x % 2 = collatzT^[i] y % 2) → x ≡ y [MOD 2 ^ k] := by
  induction k with
  | zero => intro x y _; simp [Nat.ModEq, Nat.mod_one]
  | succ k ih =>
    intro x y h
    have h0 : x % 2 = y % 2 := h 0 (by omega)
    have hT : collatzT x ≡ collatzT y [MOD 2 ^ k] := by
      apply ih
      intro i hi
      have := h (i + 1) (by omega)
      rwa [Function.iterate_succ_apply, Function.iterate_succ_apply] at this
    unfold collatzT at hT
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · rw [if_pos hx, if_pos (by omega)] at hT
      have hx' : x = 2 * (x / 2) := by omega
      have hy' : y = 2 * (y / 2) := by omega
      rw [hx', hy', pow_succ']
      exact Nat.ModEq.mul_left' 2 hT
    · rw [if_neg (by omega), if_neg (by omega)] at hT
      have e1 : 3 * x + 1 = 2 * ((3 * x + 1) / 2) := by omega
      have e2 : 3 * y + 1 = 2 * ((3 * y + 1) / 2) := by omega
      have h3 : 3 * x + 1 ≡ 3 * y + 1 [MOD 2 ^ (k + 1)] := by
        rw [e1, e2, pow_succ']
        exact Nat.ModEq.mul_left' 2 hT
      have h4 : 3 * x ≡ 3 * y [MOD 2 ^ (k + 1)] := Nat.ModEq.add_right_cancel' 1 h3
      exact Nat.ModEq.cancel_left_of_coprime
        (Nat.Coprime.pow_left (k + 1) (by norm_num : Nat.Coprime 2 3)) h4

/-- The first `k` parities of the shortcut orbit of `x` (`true` = odd). -/
def parityWord (x k : ℕ) : List Bool :=
  (List.range k).map fun i => decide (collatzT^[i] x % 2 = 1)

lemma parityWord_length (x k : ℕ) : (parityWord x k).length = k := by
  simp [parityWord]

lemma parityWord_spec (x k : ℕ) :
    ∀ i < (parityWord x k).length,
      collatzT^[i] x % 2 = ((parityWord x k).getD i false).toNat := by
  intro i hi
  rw [parityWord_length] at hi
  simp only [parityWord, List.getD_eq_getElem?_getD, List.getElem?_map,
    List.getElem?_range hi, Option.map_some, Option.getD_some]
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] x) with h | h <;> simp [h]

/-! ## Boolean supports -/

/-- The Boolean support of a word: the finite entries of its product. -/
def supp (A0 A1 : Fin d → Fin d → WithTop ℝ) (w : List Bool) (i j : Fin d) : Prop :=
  ent A0 A1 i w j ≠ ⊤

lemma supp_append (A0 A1 : Fin d → Fin d → WithTop ℝ) (u w : List Bool) (i j : Fin d) :
    supp A0 A1 (u ++ w) i j ↔ ∃ k, supp A0 A1 u i k ∧ supp A0 A1 w k j := by
  unfold supp
  rw [ent_append, Ne, Finset.inf_eq_top_iff]
  simp only [Finset.mem_univ, true_implies, not_forall, WithTop.add_eq_top, not_or]

lemma wordPow_add (c : List Bool) (a b : ℕ) : wordPow c (a + b) = wordPow c a ++ wordPow c b := by
  unfold wordPow; rw [List.replicate_add, List.flatten_append]

/-! ## The minimal ideal of a relation monoid -/

/-- Relational composition of Boolean relations on the states. -/
def relComp (R S : Fin d → Fin d → Prop) : Fin d → Fin d → Prop :=
  fun i j => ∃ k, R i k ∧ S k j

lemma relComp_assoc (R S T : Fin d → Fin d → Prop) :
    relComp (relComp R S) T = relComp R (relComp S T) := by
  funext i j; apply propext; unfold relComp
  constructor
  · rintro ⟨k, ⟨l, h1, h2⟩, h3⟩; exact ⟨l, h1, k, h2, h3⟩
  · rintro ⟨l, h1, k, h2, h3⟩; exact ⟨k, ⟨l, h1, h2⟩, h3⟩

section RelMonoid

variable (R : List Bool → Fin d → Fin d → Prop)
  (hR : ∀ u v : List Bool, R (u ++ v) = relComp (R u) (R v))

include hR

omit hR in
/-- The two-sided ideal generated by a word: the relations of `a z b`. -/
def idealOf (z : List Bool) : Set (Fin d → Fin d → Prop) :=
  Set.range fun p : List Bool × List Bool => R (p.1 ++ z ++ p.2)

omit hR in
lemma idealOf_mono (z a b : List Bool) : idealOf R (a ++ z ++ b) ⊆ idealOf R z := by
  rintro Y ⟨⟨p, q⟩, rfl⟩
  exact ⟨(p ++ a, b ++ q), by simp [List.append_assoc]⟩

omit hR in
omit hR in
lemma mem_idealOf_self (z : List Bool) : R z ∈ idealOf R z :=
  ⟨([], []), by simp⟩

omit hR in
/-- A nonempty word generating a minimal two-sided ideal. -/
lemma exists_minimal_word : ∃ z : List Bool, z ≠ [] ∧ ∀ a b : List Bool,
    idealOf R (a ++ z ++ b) = idealOf R z := by
  classical
  have hex : ∃ n, ∃ z : List Bool, z ≠ [] ∧ (idealOf R z).ncard = n :=
    ⟨_, [true], by simp, rfl⟩
  obtain ⟨z, hz, hn⟩ := Nat.find_spec hex
  refine ⟨z, hz, fun a b => ?_⟩
  apply Set.eq_of_subset_of_ncard_le (idealOf_mono R z a b) _ (Set.toFinite _)
  rw [hn]
  exact Nat.find_min' hex ⟨a ++ z ++ b, by simp [hz], rfl⟩

lemma rel_wordPow_congr (c : List Bool) {a a' b : ℕ}
    (h : R (wordPow c a) = R (wordPow c a')) :
    R (wordPow c (a + b)) = R (wordPow c (a' + b)) := by
  rw [wordPow_add, wordPow_add, hR, hR, h]

/-- Every word has a positive power whose relation is idempotent. -/
lemma exists_idempotent_pow (c : List Bool) :
    ∃ k : ℕ, 1 ≤ k ∧ R (wordPow c (k + k)) = R (wordPow c k) := by
  obtain ⟨k1, k2, hne, heq⟩ := Finite.exists_ne_map_eq_of_infinite
    (fun n : ℕ => R (wordPow c n))
  wlog hlt : k1 < k2 generalizing k1 k2
  · exact this k2 k1 hne.symm heq.symm (lt_of_le_of_ne (not_lt.mp hlt) hne.symm)
  set p := k2 - k1 with hp
  have hp1 : 1 ≤ p := by omega
  have hper : ∀ n m : ℕ, R (wordPow c (k1 + n + m * p)) = R (wordPow c (k1 + n)) := by
    intro n m
    induction m with
    | zero => simp
    | succ m ih =>
      have h1 : R (wordPow c (k1 + p)) = R (wordPow c k1) := by
        rw [show k1 + p = k2 by omega]; exact heq.symm
      have h2 := rel_wordPow_congr R hR c (b := n + m * p) h1
      rw [show k1 + p + (n + m * p) = k1 + n + (m + 1) * p by ring,
        show k1 + (n + m * p) = k1 + n + m * p by ring, ih] at h2
      exact h2
  refine ⟨p * (k1 + 1), by nlinarith, ?_⟩
  have hk : k1 ≤ p * (k1 + 1) := by nlinarith
  have e1 : p * (k1 + 1) + p * (k1 + 1) = k1 + (p * (k1 + 1) - k1) + (k1 + 1) * p := by
    rw [Nat.add_sub_cancel' hk]; ring
  have e2 : p * (k1 + 1) = k1 + (p * (k1 + 1) - k1) := by omega
  rw [e1, hper]
  conv_rhs => rw [e2]

/-- A nonempty word `e` whose relation `E` is idempotent and
lies in the minimal ideal: `E = A (E X E) B` for every word `x`. -/
theorem exists_minimal_idempotent : ∃ e : List Bool, e ≠ [] ∧ R (e ++ e) = R e ∧
    ∀ x : List Bool, ∃ a b : List Bool, R (a ++ (e ++ x ++ e) ++ b) = R e := by
  obtain ⟨z, hz, hmin⟩ := exists_minimal_word R
  obtain ⟨k, hk, hidem⟩ := exists_idempotent_pow R hR z
  have hsplit : wordPow z k = z ++ wordPow z (k - 1) := by
    conv_lhs => rw [show k = 1 + (k - 1) by omega]
    rw [wordPow_add]; simp [wordPow]
  refine ⟨wordPow z k, ?_, ?_, ?_⟩
  · rw [hsplit]; simp [hz]
  · rw [← wordPow_add]; exact hidem
  · intro x
    have h1 : idealOf R (wordPow z k ++ x ++ wordPow z k) = idealOf R z := by
      rw [hsplit, show z ++ wordPow z (k - 1) ++ x ++ (z ++ wordPow z (k - 1)) =
        [] ++ z ++ (wordPow z (k - 1) ++ x ++ (z ++ wordPow z (k - 1))) by simp]
      exact hmin _ _
    have h2 : idealOf R (wordPow z k) = idealOf R z := by
      rw [hsplit, show z ++ wordPow z (k - 1) = [] ++ z ++ wordPow z (k - 1) by simp]
      exact hmin _ _
    have hm := mem_idealOf_self R (wordPow z k)
    rw [h2, ← h1] at hm
    obtain ⟨⟨a, b⟩, hab⟩ := hm
    exact ⟨a, b, hab⟩

end RelMonoid

/-! ## The local group at an idempotent -/

section LocalGroup

variable (E : Fin d → Fin d → Prop) (hE : relComp E E = E)

/-- `Y` lies in the local monoid `E M E`. -/
def InLocal (Y : Fin d → Fin d → Prop) : Prop := relComp E (relComp Y E) = Y

include hE

lemma inLocal_E : InLocal E E := by
  unfold InLocal; rw [hE, hE]

lemma inLocal_comp {Y Z : Fin d → Fin d → Prop} (hY : InLocal E Y) (hZ : InLocal E Z) :
    InLocal E (relComp Y Z) := by
  unfold InLocal at *
  rw [← hY, ← hZ]
  simp only [relComp_assoc, hE]
  rw [← relComp_assoc E E, hE]

lemma inLocal_left {Y : Fin d → Fin d → Prop} (hY : InLocal E Y) : relComp E Y = Y := by
  unfold InLocal at hY
  rw [← hY, ← relComp_assoc, hE]

lemma inLocal_right {Y : Fin d → Fin d → Prop} (hY : InLocal E Y) : relComp Y E = Y := by
  unfold InLocal at hY
  rw [← hY, relComp_assoc, relComp_assoc, hE]

/-- In the finite local monoid a one-sided inverse is two-sided. -/
lemma local_inverse {U V : Fin d → Fin d → Prop} (hU : InLocal E U) (hV : InLocal E V)
    (hUV : relComp U V = E) : relComp V U = E := by
  -- left multiplication by `U` is onto the local monoid, hence one-to-one
  let S := {Y : Fin d → Fin d → Prop // InLocal E Y}
  let f : S → S := fun Y => ⟨relComp U Y.1, inLocal_comp E hE hU Y.2⟩
  have hsurj : Function.Surjective f := by
    intro Y
    refine ⟨⟨relComp V Y.1, inLocal_comp E hE hV Y.2⟩, ?_⟩
    apply Subtype.ext
    change relComp U (relComp V Y.1) = Y.1
    rw [← relComp_assoc, hUV, inLocal_left E hE Y.2]
  have hinj : Function.Injective f := Finite.injective_iff_surjective.mpr hsurj
  have := @hinj ⟨relComp V U, inLocal_comp E hE hV hU⟩ ⟨E, inLocal_E E hE⟩ (by
    apply Subtype.ext
    change relComp U (relComp V U) = relComp U E
    rw [← relComp_assoc, hUV, inLocal_left E hE hU, inLocal_right E hE hU])
  exact congrArg Subtype.val this

/-- In the local monoid an element with `A g B = E` has a two-sided
inverse. -/
lemma exists_group_inverse {g : Fin d → Fin d → Prop} (hg : InLocal E g)
    (A B : Fin d → Fin d → Prop) (hAB : relComp A (relComp g B) = E) :
    ∃ h, InLocal E h ∧ relComp g h = E ∧ relComp h g = E := by
  set U := relComp E (relComp A E) with hUdef
  set B' := relComp E (relComp B E) with hB'def
  have hU : InLocal E U := by
    unfold InLocal; rw [hUdef]; simp only [relComp_assoc, hE]
    rw [← relComp_assoc E E, hE]
  have hB' : InLocal E B' := by
    unfold InLocal; rw [hB'def]; simp only [relComp_assoc, hE]
    rw [← relComp_assoc E E, hE]
  have hV : InLocal E (relComp g B') := inLocal_comp E hE hg hB'
  have hUV : relComp U (relComp g B') = E := by
    rw [hUdef, hB'def]
    have hg1 := inLocal_left E hE hg
    have hg2 := inLocal_right E hE hg
    have k1 : ∀ X, relComp E (relComp g X) = relComp g X := fun X => by
      rw [← relComp_assoc, hg1]
    have k2 : ∀ X, relComp g (relComp E X) = relComp g X := fun X => by
      rw [← relComp_assoc, hg2]
    simp only [relComp_assoc]
    rw [k2, k1, show relComp A (relComp g (relComp B E)) = relComp (relComp A (relComp g B)) E by
      simp only [relComp_assoc], hAB, hE, hE]
  have hVU := local_inverse E hE hU hV hUV
  refine ⟨relComp B' U, inLocal_comp E hE hB' hU, by rw [← relComp_assoc]; exact hVU, ?_⟩
  exact local_inverse E hE hg (inLocal_comp E hE hB' hU) (by rw [← relComp_assoc]; exact hVU)

/-- An idempotent relation is transitive. -/
lemma idem_trans {i j k : Fin d} (h1 : E i j) (h2 : E j k) : E i k := by
  have : relComp E E i k := ⟨j, h1, h2⟩
  rwa [hE] at this

/-- Transitivity along a chain of `E` steps. -/
lemma idem_chain (s : ℕ → Fin d) (a : ℕ) :
    ∀ n, (∀ t, a ≤ t → t < a + n + 1 → E (s t) (s (t + 1))) → E (s a) (s (a + n + 1)) := by
  intro n
  induction n with
  | zero => intro hs; exact hs a le_rfl (by omega)
  | succ n ih =>
    intro hs
    exact idem_trans E hE (ih fun t h1 h2 => hs t h1 (by omega))
      (hs (a + n + 1) (by omega) (by omega))

/-- Every `E` edge factors through an `E`-reflexive point. -/
lemma idem_factor {i j : Fin d} (hij : E i j) : ∃ p, E i p ∧ E p p ∧ E p j := by
  have hchain : ∀ n : ℕ, ∀ a b, E a b →
      ∃ s : ℕ → Fin d, s 0 = a ∧ s (n + 1) = b ∧ ∀ t ≤ n, E (s t) (s (t + 1)) := by
    intro n
    induction n with
    | zero =>
      intro a b h
      exact ⟨fun t => if t = 0 then a else b, rfl, rfl, fun t ht => by
        have : t = 0 := by omega
        subst this; simpa using h⟩
    | succ n ih =>
      intro a b h
      have h' : relComp E E a b := by rw [hE]; exact h
      obtain ⟨k, hak, hkb⟩ := h'
      obtain ⟨s, hs0, hs1, hs⟩ := ih k b hkb
      refine ⟨fun t => if t = 0 then a else s (t - 1), by simp, by simp [hs1], ?_⟩
      intro t ht
      rcases Nat.eq_zero_or_pos t with h0 | h0
      · subst h0; simpa [hs0] using hak
      · simp only [show t ≠ 0 by omega, show t + 1 ≠ 0 by omega, ite_false,
          show t + 1 - 1 = t - 1 + 1 by omega]
        exact hs (t - 1) (by omega)
  obtain ⟨s, hs0, hs1, hs⟩ := hchain d i j hij
  obtain ⟨t1, t2, hne, heq⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun t : Fin (d + 1) => s t) (by simp)
  have hne' : (t1 : ℕ) ≠ t2 := fun h => hne (Fin.ext h)
  have key : ∀ a b : ℕ, a < b → b ≤ d → s a = s b → ∃ p, E i p ∧ E p p ∧ E p j := by
    intro a b hab hbd hsab
    have hloop : E (s a) (s a) := by
      have := idem_chain E hE s a (b - a - 1) (fun t _ h2 => hs t (by omega))
      rwa [show a + (b - a - 1) + 1 = b by omega, ← hsab] at this
    refine ⟨s a, ?_, hloop, ?_⟩
    · rcases Nat.eq_zero_or_pos a with ha | ha
      · subst ha; rw [hs0] at hloop ⊢; exact hloop
      · have := idem_chain E hE s 0 (a - 1) (fun t _ h2 => hs t (by omega))
        rwa [hs0, show 0 + (a - 1) + 1 = a by omega] at this
    · have := idem_chain E hE s a (d - a) (fun t _ h2 => hs t (by omega))
      rwa [show a + (d - a) + 1 = d + 1 by omega, hs1] at this
  rcases lt_or_gt_of_ne hne' with h | h
  · exact key t1 t2 h (by omega) heq
  · exact key t2 t1 h (by omega) heq.symm

/-- A local group element transports each principal row onto a principal
row, and its inverse transports it back. -/
lemma transport_row {g h : Fin d → Fin d → Prop} (hg : InLocal E g) (hh : InLocal E h)
    (hgh : relComp g h = E) (hhg : relComp h g = E) {p : Fin d} (hp : E p p) :
    ∃ q, E q q ∧ g p = E q ∧ h q = E p := by
  have h1 : relComp g h p p := by rw [hgh]; exact hp
  obtain ⟨k, hpk, hkp⟩ := h1
  have h2 : relComp g E p k := by rw [inLocal_right E hE hg]; exact hpk
  obtain ⟨k', hpk', hk'k⟩ := h2
  obtain ⟨q, hk'q, hqq, hqk⟩ := idem_factor E hE hk'k
  have hgpq : g p q := by
    have : relComp g E p q := ⟨k', hpk', hk'q⟩
    rwa [inLocal_right E hE hg] at this
  have hhqp : h q p := by
    have : relComp E h q p := ⟨k, hqk, hkp⟩
    rwa [inLocal_left E hE hh] at this
  refine ⟨q, hqq, ?_, ?_⟩
  · funext j; apply propext; constructor
    · intro hj
      have : relComp h g q j := ⟨p, hhqp, hj⟩
      rwa [hhg] at this
    · intro hj
      have : relComp g E p j := ⟨q, hgpq, hj⟩
      rwa [inLocal_right E hE hg] at this
  · funext j; apply propext; constructor
    · intro hj
      have : relComp g h p j := ⟨q, hgpq, hj⟩
      rwa [hgh] at this
    · intro hj
      have : relComp h E q j := ⟨p, hhqp, hj⟩
      rwa [inLocal_right E hE hh] at this

/-- Powers in the local monoid, starting from the identity `E`. -/
def lpow (g : Fin d → Fin d → Prop) : ℕ → Fin d → Fin d → Prop
  | 0 => E
  | n + 1 => relComp (lpow g n) g

omit hE in
lemma lpow_succ (g : Fin d → Fin d → Prop) (n : ℕ) : lpow E g (n + 1) = relComp (lpow E g n) g :=
  rfl

lemma lpow_inLocal {g : Fin d → Fin d → Prop} (hg : InLocal E g) (n : ℕ) :
    InLocal E (lpow E g n) := by
  induction n with
  | zero => exact inLocal_E E hE
  | succ n ih => exact inLocal_comp E hE ih hg

/-- A local group element has a positive power equal to `E`. -/
lemma lpow_eq_E {g h : Fin d → Fin d → Prop} (hg : InLocal E g) (hgh : relComp g h = E) :
    ∃ n, 1 ≤ n ∧ lpow E g n = E := by
  obtain ⟨a, b, hne, heq⟩ := Finite.exists_ne_map_eq_of_infinite (fun n : ℕ => lpow E g n)
  wlog hlt : a < b generalizing a b
  · exact this b a hne.symm heq.symm (lt_of_le_of_ne (not_lt.mp hlt) hne.symm)
  have cancel : ∀ m n, lpow E g (m + 1) = lpow E g (n + 1) → lpow E g m = lpow E g n := by
    intro m n hmn
    have : relComp (lpow E g (m + 1)) h = relComp (lpow E g (n + 1)) h := by rw [hmn]
    rwa [lpow_succ, lpow_succ, relComp_assoc, relComp_assoc, hgh,
      inLocal_right E hE (lpow_inLocal E hE hg m),
      inLocal_right E hE (lpow_inLocal E hE hg n)] at this
  have : ∀ c, c ≤ a → lpow E g (a - c) = lpow E g (b - c) := by
    intro c
    induction c with
    | zero => intro _; simpa using heq
    | succ c ih =>
      intro hc
      apply cancel
      rw [show a - (c + 1) + 1 = a - c by omega, show b - (c + 1) + 1 = b - c by omega]
      exact ih (by omega)
  refine ⟨b - a, by omega, ?_⟩
  have := this a le_rfl
  rw [Nat.sub_self] at this
  exact this.symm

lemma lpow_comm {g : Fin d → Fin d → Prop} (hg : InLocal E g) (n : ℕ) :
    relComp g (lpow E g n) = relComp (lpow E g n) g := by
  induction n with
  | zero => change relComp g E = relComp E g; rw [inLocal_right E hE hg, inLocal_left E hE hg]
  | succ n ih => rw [lpow_succ, ← relComp_assoc, ih]

end LocalGroup

/-! ## Transport of principal rows along words -/

section Transport

variable (R : List Bool → Fin d → Fin d → Prop)
  (hR : ∀ u v : List Bool, R (u ++ v) = relComp (R u) (R v))
  (e : List Bool) (hidem : R (e ++ e) = R e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool, R (a ++ (e ++ x ++ e) ++ b) = R e)

include hR hidem

lemma marker_idem : relComp (R e) (R e) = R e := by rw [← hR, hidem]

lemma marker_inLocal (x : List Bool) : InLocal (R e) (R (e ++ x ++ e)) := by
  unfold InLocal
  rw [← hR, ← hR, show e ++ (e ++ x ++ e ++ e) = (e ++ e) ++ (x ++ (e ++ e)) by simp,
    hR (e ++ e), hR x, hidem, ← hR x, ← hR e]
  simp

include hmin

/-- The marker element `R(e x e)` of every word `x` has a group inverse. -/
lemma marker_inverse (x : List Bool) :
    ∃ h, InLocal (R e) h ∧ relComp (R (e ++ x ++ e)) h = R e ∧
      relComp h (R (e ++ x ++ e)) = R e := by
  obtain ⟨a, b, hab⟩ := hmin x
  refine exists_group_inverse (R e) (marker_idem R hR e hidem) (marker_inLocal R hR e hidem x)
    (R a) (R b) ?_
  rw [← hR, ← hR, ← List.append_assoc]; exact hab

/-- Between two markers, every principal row is carried onto
a principal row, by a path that can be reversed. -/
theorem transport_word (x : List Bool) {p : Fin d} (hp : R e p p) :
    ∃ q, R e q q ∧ R (e ++ x ++ e) p = R e q ∧ ∃ w : List Bool, R w q p := by
  set E := R e
  have hE := marker_idem R hR e hidem
  have hg := marker_inLocal R hR e hidem x
  obtain ⟨h, hh, hgh, hhg⟩ := marker_inverse R hR e hidem hmin x
  obtain ⟨q, hqq, hgq, -⟩ := transport_row E hE hg hh hgh hhg hp
  refine ⟨q, hqq, hgq, ?_⟩
  obtain ⟨n, hn, hpow⟩ := lpow_eq_E E hE hg hgh
  -- every power of the marker element is the relation of a word
  have hword : ∀ k, ∃ w, lpow E (R (e ++ x ++ e)) k = R w := by
    intro k
    induction k with
    | zero => exact ⟨e, rfl⟩
    | succ k ih =>
      obtain ⟨w, hw⟩ := ih
      exact ⟨w ++ (e ++ x ++ e), by rw [lpow_succ, hw]; exact (hR _ _).symm⟩
  obtain ⟨w, hw⟩ := hword (n - 1)
  refine ⟨e ++ w, ?_⟩
  have h1 : lpow E (R (e ++ x ++ e)) n p p := by rw [hpow]; exact hp
  rw [show n = (n - 1) + 1 by omega, lpow_succ, ← lpow_comm E hE hg] at h1
  obtain ⟨k, hpk, hkp⟩ := h1
  rw [hgq] at hpk
  rw [hw] at hkp
  rw [hR]
  exact ⟨k, hpk, hkp⟩

omit hmin in
/-- A marker row contains the principal row of every point it reaches. -/
lemma marker_row_closed (x : List Bool) {p q j : Fin d} (hpq : R (e ++ x ++ e) p q)
    (hqj : R e q j) : R (e ++ x ++ e) p j := by
  have h : relComp (R (e ++ x ++ e)) (R e) p j := ⟨q, hpq, hqj⟩
  rwa [inLocal_right (R e) (marker_idem R hR e hidem) (marker_inLocal R hR e hidem x)] at h

omit hidem hmin in
/-- A path between reflexive points gives a marker edge. -/
lemma marker_of_path {p q : Fin d} (hp : R e p p) (hq : R e q q) {u : List Bool}
    (hu : R u p q) : R (e ++ u ++ e) p q := by
  rw [hR, hR]
  exact ⟨q, ⟨p, hp, hu⟩, hq⟩

/-- When the reflexive points are mutually reachable, the
principal rows form an antichain. -/
theorem principal_antichain (hconn : ∀ p q, R e p p → R e q q → ∃ u, R u p q)
    {p q : Fin d} (hp : R e p p) (hq : R e q q) (hpq : R e p q) : R e q p := by
  set E := R e
  have hE := marker_idem R hR e hidem
  obtain ⟨u, hu⟩ := hconn q p hq hp
  set g := R (e ++ u ++ e)
  have hg := marker_inLocal R hR e hidem u
  obtain ⟨h, hh, hgh, hhg⟩ := marker_inverse R hR e hidem hmin u
  obtain ⟨n, hn, hpow⟩ := lpow_eq_E E hE hg hgh
  -- `row q ⊆ g q`
  have hsub : ∀ j, E q j → g q j := by
    intro j hj
    have hgqp : g q p := marker_of_path R hR e hq hp hu
    exact marker_row_closed R hR e hidem u hgqp (idem_trans E hE hpq hj)
  -- the rows `lpow k q` increase
  have hmono : ∀ k j, lpow E g k q j → lpow E g (k + 1) q j := by
    intro k j hj
    rw [lpow_succ, ← lpow_comm E hE hg]
    have h1 : relComp E (lpow E g k) q j := by
      rw [inLocal_left E hE (lpow_inLocal E hE hg k)]; exact hj
    obtain ⟨m, hm1, hm2⟩ := h1
    exact ⟨m, hsub m hm1, hm2⟩
  have hchain : ∀ k j, g q j → lpow E g (k + 1) q j := by
    intro k
    induction k with
    | zero =>
      intro j hj
      change relComp E g q j
      rw [inLocal_left E hE hg]; exact hj
    | succ k ih => intro j hj; exact hmono _ j (ih j hj)
  have hgqp : g q p := marker_of_path R hR e hq hp hu
  have := hchain (n - 1) p hgqp
  rwa [show n - 1 + 1 = n by omega, hpow] at this

/-- When the reflexive points are mutually reachable, the
transport group acts transitively on principal rows. -/
theorem principal_transitive (hconn : ∀ p q, R e p p → R e q q → ∃ u, R u p q)
    {p q : Fin d} (hp : R e p p) (hq : R e q q) : ∃ x, R (e ++ x ++ e) p = R e q := by
  obtain ⟨u, hu⟩ := hconn p q hp hq
  obtain ⟨q', hq'q', hgq', -⟩ := transport_word R hR e hidem hmin u hp
  refine ⟨u, ?_⟩
  rw [hgq']
  have hq'q : R e q' q := by
    rw [← hgq']; exact marker_of_path R hR e hp hq hu
  have hqq' := principal_antichain R hR e hidem hmin hconn hq'q' hq hq'q
  funext j; apply propext; constructor
  · intro hj; exact idem_trans (R e) (marker_idem R hR e hidem) hqq' hj
  · intro hj; exact idem_trans (R e) (marker_idem R hR e hidem) hq'q hj

end Transport

/-- The binary words of length `n`. -/
def wordsLen : ℕ → Finset (List Bool)
  | 0 => {[]}
  | n + 1 => (wordsLen n).image (List.cons false) ∪ (wordsLen n).image (List.cons true)

lemma mem_wordsLen : ∀ (n : ℕ) (w : List Bool), w ∈ wordsLen n ↔ w.length = n
  | 0, w => by simp [wordsLen, List.length_eq_zero_iff]
  | n + 1, [] => by simp [wordsLen]
  | n + 1, c :: w => by
    cases c <;> simp [wordsLen, mem_wordsLen n w]

lemma card_wordsLen : ∀ n : ℕ, (wordsLen n).card = 2 ^ n
  | 0 => rfl
  | n + 1 => by
    rw [wordsLen, Finset.card_union_of_disjoint, Finset.card_image_of_injective _ (List.cons_injective),
      Finset.card_image_of_injective _ (List.cons_injective), card_wordsLen n, pow_succ]
    · ring
    · rw [Finset.disjoint_left]
      intro w h1 h2
      simp only [Finset.mem_image] at h1 h2
      obtain ⟨u, -, rfl⟩ := h1
      obtain ⟨v, -, hv⟩ := h2
      simp at hv

/-! ## Lineage values and the concatenation inequality (R) -/

/-- The support relation of a pair of digit matrices is multiplicative. -/
lemma supp_mul (A0 A1 : Fin d → Fin d → WithTop ℝ) (u v : List Bool) :
    supp A0 A1 (u ++ v) = relComp (supp A0 A1 u) (supp A0 A1 v) := by
  funext i j; apply propext; rw [supp_append]; rfl

section Lineage

variable (A0 A1 : Fin d → Fin d → WithTop ℝ) (e : List Bool)

/-- The indicator row (weight `0`) of the principal row of `p`. -/
noncomputable def indRow (p : Fin d) : Fin d → WithTop ℝ :=
  fun s => by classical exact if supp A0 A1 e p s then 0 else ⊤

/-- The lineage value `l_p(x)`: the least weight of a path starting in the
principal row of `p` and reading `x e`. -/
noncomputable def lin (p : Fin d) (x : List Bool) : WithTop ℝ :=
  Finset.univ.inf (rowWord A0 A1 (indRow A0 A1 e p) (x ++ e))

lemma rowWord_ne_top_iff (r : Fin d → WithTop ℝ) (w : List Bool) (t : Fin d) :
    rowWord A0 A1 r w t ≠ ⊤ ↔ ∃ k, r k ≠ ⊤ ∧ supp A0 A1 w k t := by
  rw [rowWord_eq_inf, Ne, Finset.inf_eq_top_iff]
  simp only [Finset.mem_univ, true_implies, not_forall, WithTop.add_eq_top, not_or, supp, ent]

lemma indRow_ne_top {p s : Fin d} : indRow A0 A1 e p s ≠ ⊤ ↔ supp A0 A1 e p s := by
  classical
  unfold indRow
  split_ifs with h <;> simp [h]

variable (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)

include hidem

/-- (R), lower half: `l_p(x) + l_(π p)(y) ≤ l_p(x e y)`. -/
theorem lin_lower {p q : Fin d} (x y : List Bool)
    (hq : supp A0 A1 (e ++ x ++ e) p = supp A0 A1 e q) :
    lin A0 A1 e p x + lin A0 A1 e q y ≤ lin A0 A1 e p (x ++ e ++ y) := by
  classical
  set v := rowWord A0 A1 (indRow A0 A1 e p) (x ++ e)
  set c := lin A0 A1 e p x
  have hv : (fun t => c + indRow A0 A1 e q t) ≤ v := by
    intro t
    change c + indRow A0 A1 e q t ≤ v t
    by_cases ht : supp A0 A1 e q t
    · have : indRow A0 A1 e q t = 0 := by unfold indRow; simp [ht]
      rw [this, add_zero]
      exact Finset.inf_le (Finset.mem_univ t)
    · have : indRow A0 A1 e q t = ⊤ := by unfold indRow; simp [ht]
      rw [this, add_top, top_le_iff]
      by_contra hvt
      apply ht
      obtain ⟨k, hk, hkt⟩ := (rowWord_ne_top_iff A0 A1 _ _ t).mp hvt
      rw [indRow_ne_top] at hk
      rw [← hq, supp_mul, supp_mul]
      rw [supp_mul] at hkt
      obtain ⟨l, hl1, hl2⟩ := hkt
      exact ⟨l, ⟨k, hk, hl1⟩, hl2⟩
  have h1 : rowWord A0 A1 (indRow A0 A1 e p) (x ++ e ++ y ++ e) = rowWord A0 A1 v (y ++ e) := by
    rw [show x ++ e ++ y ++ e = (x ++ e) ++ (y ++ e) by simp, rowWord_append]
  have h2 := rowWord_mono A0 A1 (y ++ e) hv
  rw [rowWord_add_const] at h2
  unfold lin
  rw [h1, add_finset_inf]
  exact Finset.inf_mono_fun fun t _ => h2 t

variable (hmin : ∀ x : List Bool, ∃ a b : List Bool,
  supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)
  (hconn : ∀ p q, supp A0 A1 e p p → supp A0 A1 e q q → ∃ u, supp A0 A1 u p q)

include hmin hconn

/-- (R), upper half: rerouting the last marker of a minimizing first piece
to the start of a minimizing second piece costs at most `emax - emin`. -/
theorem lin_upper {p q : Fin d} (x y : List Bool) (emin emax : ℝ)
    (he : ∀ s t (z : ℝ), ent A0 A1 s e t = z → emin ≤ z ∧ z ≤ emax)
    (hqr : supp A0 A1 e q q) (hq : supp A0 A1 (e ++ x ++ e) p = supp A0 A1 e q) :
    lin A0 A1 e p (x ++ e ++ y) ≤
      lin A0 A1 e p x + lin A0 A1 e q y + ((emax - emin : ℝ) : WithTop ℝ) := by
  classical
  have hR := supp_mul A0 A1
  set E := supp A0 A1 e
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨p, Finset.mem_univ _⟩
  -- a minimizing first piece
  cases ha : lin A0 A1 e p x with
  | top => simp
  | coe a =>
  cases hb : lin A0 A1 e q y with
  | top => simp
  | coe b =>
  obtain ⟨t1, -, ht1⟩ := Finset.exists_mem_eq_inf _ hne (rowWord A0 A1 (indRow A0 A1 e p) (x ++ e))
  have ha' : rowWord A0 A1 (indRow A0 A1 e p) (x ++ e) t1 = a := by
    rw [← ht1]; exact ha
  rw [rowWord_append, rowWord_eq_inf] at ha'
  obtain ⟨k, -, hk⟩ := Finset.exists_mem_eq_inf _ hne
    (fun k => rowWord A0 A1 (indRow A0 A1 e p) x k + ent A0 A1 k e t1)
  rw [hk] at ha'
  obtain ⟨a1, z1, hua, hz1, ha1⟩ := coe_add_split ha'
  -- a minimizing second piece
  obtain ⟨t2, -, ht2⟩ := Finset.exists_mem_eq_inf _ hne (rowWord A0 A1 (indRow A0 A1 e q) (y ++ e))
  have hb' : rowWord A0 A1 (indRow A0 A1 e q) (y ++ e) t2 = b := by
    rw [← ht2]; exact hb
  rw [rowWord_eq_inf] at hb'
  obtain ⟨s, -, hs⟩ := Finset.exists_mem_eq_inf _ hne
    (fun s => indRow A0 A1 e q s + ent A0 A1 s (y ++ e) t2)
  rw [hs] at hb'
  obtain ⟨i0, b1, hi0, hb1, hib⟩ := coe_add_split hb'
  have hqs : E q s := (indRow_ne_top A0 A1 e).mp (by rw [hi0]; exact WithTop.coe_ne_top)
  have hi00 : i0 = 0 := by
    have : indRow A0 A1 e q s = 0 := by unfold indRow; rw [if_pos hqs]
    rw [this] at hi0; exact_mod_cast hi0.symm
  -- the row of `k` is the principal row of `q`
  have hkrow : ∀ j, E k j → E q j := by
    intro j hj
    have hu : rowWord A0 A1 (indRow A0 A1 e p) x k ≠ ⊤ := by rw [hua]; exact WithTop.coe_ne_top
    obtain ⟨s0, hs0, hs0k⟩ := (rowWord_ne_top_iff A0 A1 _ _ k).mp hu
    rw [indRow_ne_top] at hs0
    rw [← hq, hR, hR]
    exact ⟨k, ⟨s0, hs0, hs0k⟩, hj⟩
  have hkt1 : E k t1 := by
    change ent A0 A1 k e t1 ≠ ⊤; rw [hz1]; exact WithTop.coe_ne_top
  have hEidem : relComp E E = E := by rw [← hR, hidem]
  obtain ⟨q', hkq', hq'q', hq't1⟩ := idem_factor E hEidem hkt1
  have hqq' : E q q' := hkrow q' hkq'
  have hq'q : E q' q := principal_antichain (supp A0 A1) hR e hidem hmin hconn hqr hq'q' hqq'
  have hks : E k s := idem_trans E hEidem (idem_trans E hEidem hkq' hq'q) hqs
  obtain ⟨z2, hz2⟩ := WithTop.ne_top_iff_exists.mp hks
  have hb1' : ent A0 A1 s (y ++ e) t2 = b := by rw [hb1, ← hib, hi00, zero_add]
  have hz1b := (he k t1 z1 hz1).1
  have hz2b := (he k s z2 hz2.symm).2
  calc lin A0 A1 e p (x ++ e ++ y)
      ≤ rowWord A0 A1 (indRow A0 A1 e p) (x ++ e ++ y ++ e) t2 := Finset.inf_le (Finset.mem_univ _)
    _ = rowWord A0 A1 (rowWord A0 A1 (indRow A0 A1 e p) x) (e ++ (y ++ e)) t2 := by
        rw [← rowWord_append]; simp
    _ ≤ rowWord A0 A1 (indRow A0 A1 e p) x k + ent A0 A1 k (e ++ (y ++ e)) t2 :=
        rowWord_le_through A0 A1 _ k _ t2
    _ ≤ rowWord A0 A1 (indRow A0 A1 e p) x k + (ent A0 A1 k e s + ent A0 A1 s (y ++ e) t2) := by
        refine add_le_add le_rfl ?_
        rw [ent_append]
        exact Finset.inf_le (f := fun l => ent A0 A1 k e l + ent A0 A1 l (y ++ e) t2)
          (Finset.mem_univ s)
    _ = ((a1 + (z2 + b) : ℝ) : WithTop ℝ) := by rw [hua, ← hz2, hb1']; norm_cast
    _ ≤ ((a + b + (emax - emin) : ℝ) : WithTop ℝ) := by
        rw [WithTop.coe_le_coe, ← ha1]; linarith
    _ = _ := by norm_cast

/-- The transported principal row `π_x(p)`: a reflexive point whose row
is the marker row of `p` after `x` (chosen; `p` itself if none). -/
noncomputable def piRow (x : List Bool) (p : Fin d) : Fin d := by
  classical exact
    if h : ∃ q, supp A0 A1 e q q ∧ supp A0 A1 (e ++ x ++ e) p = supp A0 A1 e q then
      Classical.choose h else p

lemma piRow_spec (x : List Bool) {p : Fin d} (hp : supp A0 A1 e p p) :
    supp A0 A1 e (piRow A0 A1 e x p) (piRow A0 A1 e x p) ∧
      supp A0 A1 (e ++ x ++ e) p = supp A0 A1 e (piRow A0 A1 e x p) := by
  classical
  have hex : ∃ q, supp A0 A1 e q q ∧ supp A0 A1 (e ++ x ++ e) p = supp A0 A1 e q := by
    obtain ⟨q, hq, hpq, -⟩ := transport_word (supp A0 A1) (supp_mul A0 A1) e hidem hmin x hp
    exact ⟨q, hq, hpq⟩
  unfold piRow
  rw [dif_pos hex]
  exact Classical.choose_spec hex

/-- The word `c_0 e c_1 e ... e c_n`. -/
def joinW : List Bool → List (List Bool) → List Bool
  | c, [] => c
  | c, c' :: cs => c ++ e ++ joinW c' cs

/-- The sum of the lineage values of the pieces along the transported
principal rows. -/
noncomputable def linSum : Fin d → List Bool → List (List Bool) → WithTop ℝ
  | p, c, [] => lin A0 A1 e p c
  | p, c, c' :: cs => lin A0 A1 e p c + linSum (piRow A0 A1 e c p) c' cs

/-- Iterated (R): the lineage value of a joined word lies between the sum
of the piece lineages and that sum plus one rerouting cost per marker. -/
theorem lin_join (emin emax : ℝ)
    (he : ∀ s t (z : ℝ), ent A0 A1 s e t = z → emin ≤ z ∧ z ≤ emax) :
    ∀ (cs : List (List Bool)) (p : Fin d) (c : List Bool), supp A0 A1 e p p →
      linSum A0 A1 e p c cs ≤ lin A0 A1 e p (joinW e c cs) ∧
        lin A0 A1 e p (joinW e c cs) ≤
          linSum A0 A1 e p c cs + ((cs.length * (emax - emin) : ℝ) : WithTop ℝ) := by
  intro cs
  induction cs with
  | nil => intro p c _; simp [linSum, joinW]
  | cons c' cs ih =>
    intro p c hp
    obtain ⟨hq, hpq⟩ := piRow_spec A0 A1 e hidem hmin hconn c hp
    obtain ⟨ih1, ih2⟩ := ih (piRow A0 A1 e c p) c' hq
    simp only [linSum, joinW]
    constructor
    · calc lin A0 A1 e p c + linSum A0 A1 e (piRow A0 A1 e c p) c' cs
          ≤ lin A0 A1 e p c + lin A0 A1 e (piRow A0 A1 e c p) (joinW e c' cs) :=
            add_le_add le_rfl ih1
        _ ≤ _ := lin_lower A0 A1 e hidem c _ hpq
    · calc lin A0 A1 e p (c ++ e ++ joinW e c' cs)
          ≤ lin A0 A1 e p c + lin A0 A1 e (piRow A0 A1 e c p) (joinW e c' cs) +
              ((emax - emin : ℝ) : WithTop ℝ) :=
            lin_upper A0 A1 e hidem hmin hconn c _ emin emax he hq hpq
        _ ≤ lin A0 A1 e p c + (linSum A0 A1 e (piRow A0 A1 e c p) c' cs +
              ((cs.length * (emax - emin) : ℝ) : WithTop ℝ)) + ((emax - emin : ℝ) : WithTop ℝ) :=
            add_le_add (add_le_add le_rfl ih2) le_rfl
        _ = _ := by
            rw [List.length_cons]
            simp only [add_assoc]
            congr 2
            rw [← WithTop.coe_add]
            congr 1
            push_cast
            ring

/-- Rerouting the last marker: from the principal row of `p`, reading
`x e` can end at any point of the transported row at cost at most
`l_p(x) + emax - emin`. -/
theorem reroute {p q j : Fin d} (x : List Bool) (emin emax : ℝ)
    (he : ∀ s t (z : ℝ), ent A0 A1 s e t = z → emin ≤ z ∧ z ≤ emax)
    (hqr : supp A0 A1 e q q) (hq : supp A0 A1 (e ++ x ++ e) p = supp A0 A1 e q)
    (hj : supp A0 A1 e q j) :
    rowWord A0 A1 (indRow A0 A1 e p) (x ++ e) j ≤
      lin A0 A1 e p x + ((emax - emin : ℝ) : WithTop ℝ) := by
  classical
  have hR := supp_mul A0 A1
  set E := supp A0 A1 e
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨p, Finset.mem_univ _⟩
  cases ha : lin A0 A1 e p x with
  | top => simp
  | coe a =>
  obtain ⟨t1, -, ht1⟩ := Finset.exists_mem_eq_inf _ hne (rowWord A0 A1 (indRow A0 A1 e p) (x ++ e))
  have ha' : rowWord A0 A1 (indRow A0 A1 e p) (x ++ e) t1 = a := by
    rw [← ht1]; exact ha
  rw [rowWord_append, rowWord_eq_inf] at ha'
  obtain ⟨k, -, hk⟩ := Finset.exists_mem_eq_inf _ hne
    (fun k => rowWord A0 A1 (indRow A0 A1 e p) x k + ent A0 A1 k e t1)
  rw [hk] at ha'
  obtain ⟨a1, z1, hua, hz1, ha1⟩ := coe_add_split ha'
  have hkrow : ∀ j, E k j → E q j := by
    intro j hj
    have hu : rowWord A0 A1 (indRow A0 A1 e p) x k ≠ ⊤ := by rw [hua]; exact WithTop.coe_ne_top
    obtain ⟨s0, hs0, hs0k⟩ := (rowWord_ne_top_iff A0 A1 _ _ k).mp hu
    rw [indRow_ne_top] at hs0
    rw [← hq, hR, hR]
    exact ⟨k, ⟨s0, hs0, hs0k⟩, hj⟩
  have hkt1 : E k t1 := by
    change ent A0 A1 k e t1 ≠ ⊤; rw [hz1]; exact WithTop.coe_ne_top
  have hEidem : relComp E E = E := by rw [← hR, hidem]
  obtain ⟨q', hkq', hq'q', -⟩ := idem_factor E hEidem hkt1
  have hqq' : E q q' := hkrow q' hkq'
  have hq'q : E q' q := principal_antichain (supp A0 A1) hR e hidem hmin hconn hqr hq'q' hqq'
  have hkj : E k j := idem_trans E hEidem (idem_trans E hEidem hkq' hq'q) hj
  obtain ⟨z2, hz2⟩ := WithTop.ne_top_iff_exists.mp hkj
  have hz1b := (he k t1 z1 hz1).1
  have hz2b := (he k j z2 hz2.symm).2
  calc rowWord A0 A1 (indRow A0 A1 e p) (x ++ e) j
      = rowWord A0 A1 (rowWord A0 A1 (indRow A0 A1 e p) x) e j := by rw [rowWord_append]
    _ ≤ rowWord A0 A1 (indRow A0 A1 e p) x k + ent A0 A1 k e j := rowWord_le_through A0 A1 _ k _ j
    _ = ((a1 + z2 : ℝ) : WithTop ℝ) := by rw [hua, ← hz2]; norm_cast
    _ ≤ ((a + (emax - emin) : ℝ) : WithTop ℝ) := by
        rw [WithTop.coe_le_coe, ← ha1]; linarith
    _ = _ := by norm_cast

/-- Every finite entry of `e y e` lies within the range of the lineage
values of `y`, up to the marker costs. -/
theorem ent_marker_bounds {i j : Fin d} (y : List Bool) (emin emax : ℝ)
    (he : ∀ s t (z : ℝ), ent A0 A1 s e t = z → emin ≤ z ∧ z ≤ emax)
    (hij : ent A0 A1 i (e ++ y ++ e) j ≠ ⊤) :
    (∃ p, supp A0 A1 e p p ∧
      lin A0 A1 e p y + ((emin : ℝ) : WithTop ℝ) ≤ ent A0 A1 i (e ++ y ++ e) j) ∧
    (∃ p, supp A0 A1 e p p ∧ ent A0 A1 i (e ++ y ++ e) j ≤
      lin A0 A1 e p y + ((2 * emax - emin : ℝ) : WithTop ℝ)) := by
  classical
  have hR := supp_mul A0 A1
  set E := supp A0 A1 e
  have hEidem : relComp E E = E := by rw [← hR, hidem]
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨i, Finset.mem_univ _⟩
  have hsplit : ent A0 A1 i (e ++ y ++ e) j =
      Finset.univ.inf fun s => ent A0 A1 i e s + ent A0 A1 s (y ++ e) j := by
    rw [List.append_assoc, ent_append]
  constructor
  · -- the lower bound through a minimizing first marker
    obtain ⟨s, -, hs⟩ := Finset.exists_mem_eq_inf _ hne
      fun s => ent A0 A1 i e s + ent A0 A1 s (y ++ e) j
    rw [hsplit, hs] at hij ⊢
    obtain ⟨h1, -⟩ := WithTop.add_ne_top.mp hij
    obtain ⟨z, hz⟩ := WithTop.ne_top_iff_exists.mp h1
    obtain ⟨p, hip, hpp, hps⟩ := idem_factor E hEidem (show E i s from h1)
    refine ⟨p, hpp, ?_⟩
    have hind : indRow A0 A1 e p s = 0 := by unfold indRow; rw [if_pos hps]
    have hlin : lin A0 A1 e p y ≤ ent A0 A1 s (y ++ e) j := by
      calc lin A0 A1 e p y ≤ rowWord A0 A1 (indRow A0 A1 e p) (y ++ e) j :=
            Finset.inf_le (Finset.mem_univ _)
        _ ≤ indRow A0 A1 e p s + ent A0 A1 s (y ++ e) j := rowWord_le_through A0 A1 _ s _ j
        _ = _ := by rw [hind, zero_add]
    have hzb := (he i s z hz.symm).1
    rw [add_comm]
    refine add_le_add ?_ hlin
    rw [← hz]; exact_mod_cast hzb
  · -- the upper bound through a reflexive point and a rerouted last marker
    have hsupp : supp A0 A1 (e ++ y ++ e) i j := hij
    rw [hR, hR] at hsupp
    obtain ⟨t, ⟨s, his, hst⟩, htj⟩ := hsupp
    obtain ⟨p, hip, hpp, hps⟩ := idem_factor E hEidem his
    obtain ⟨hq, hpq⟩ := piRow_spec A0 A1 e hidem hmin hconn y hpp
    have hjq : supp A0 A1 e (piRow A0 A1 e y p) j := by
      rw [← hpq, hR, hR]; exact ⟨t, ⟨s, hps, hst⟩, htj⟩
    have hrr := reroute A0 A1 e hidem hmin hconn y emin emax he hq hpq hjq
    refine ⟨p, hpp, ?_⟩
    -- the minimizing start of `p`'s row reading `y e` to `j`
    obtain ⟨s', -, hs'⟩ := Finset.exists_mem_eq_inf _ hne
      fun s => indRow A0 A1 e p s + ent A0 A1 s (y ++ e) j
    have hrw : rowWord A0 A1 (indRow A0 A1 e p) (y ++ e) j =
        indRow A0 A1 e p s' + ent A0 A1 s' (y ++ e) j := by rw [rowWord_eq_inf, hs']
    by_cases hfin : rowWord A0 A1 (indRow A0 A1 e p) (y ++ e) j = ⊤
    · rw [hfin, top_le_iff, WithTop.add_eq_top] at hrr
      rcases hrr with h | h
      · rw [h]; simp
      · exact absurd h WithTop.coe_ne_top
    · rw [hrw] at hfin
      obtain ⟨h1, -⟩ := WithTop.add_ne_top.mp hfin
      have hps' : E p s' := (indRow_ne_top A0 A1 e).mp h1
      have hind0 : indRow A0 A1 e p s' = 0 := by unfold indRow; rw [if_pos hps']
      have his' : E i s' := idem_trans E hEidem hip hps'
      obtain ⟨z, hz⟩ := WithTop.ne_top_iff_exists.mp his'
      have hzb := (he i s' z hz.symm).2
      calc ent A0 A1 i (e ++ y ++ e) j ≤ ent A0 A1 i e s' + ent A0 A1 s' (y ++ e) j := by
            rw [hsplit]
            exact Finset.inf_le (f := fun s => ent A0 A1 i e s + ent A0 A1 s (y ++ e) j)
              (Finset.mem_univ s')
        _ = (z : WithTop ℝ) + rowWord A0 A1 (indRow A0 A1 e p) (y ++ e) j := by
            rw [hrw, hind0, zero_add, ← hz]
        _ ≤ (emax : WithTop ℝ) + (lin A0 A1 e p y + ((emax - emin : ℝ) : WithTop ℝ)) :=
            add_le_add (WithTop.coe_le_coe.mpr hzb) hrr
        _ = _ := by
            cases lin A0 A1 e p y with
            | top => simp
            | coe l => norm_cast; ring

/-- The principal rows `β_p` of the marker. -/
noncomputable def prows : Finset (Fin d → Prop) := by
  classical exact (Finset.univ.filter fun p => supp A0 A1 e p p).image fun p => supp A0 A1 e p

omit hidem hmin hconn in
lemma mem_prows {ρ : Fin d → Prop} : ρ ∈ prows A0 A1 e ↔ ∃ p, supp A0 A1 e p p ∧ supp A0 A1 e p = ρ := by
  classical
  unfold prows; simp

/-- The image of a state set under a relation. -/
def imgRel (S : Fin d → Prop) (g : Fin d → Fin d → Prop) : Fin d → Prop :=
  fun j => ∃ i, S i ∧ g i j

omit hidem hmin hconn in
lemma imgRel_row (Y g : Fin d → Fin d → Prop) (p : Fin d) : imgRel (Y p) g = relComp Y g p := rfl

/-- The marker element of `x` carries principal rows to principal rows. -/
lemma imgRel_marker_mem (x : List Bool) {ρ : Fin d → Prop} (hρ : ρ ∈ prows A0 A1 e) :
    imgRel ρ (supp A0 A1 (e ++ x ++ e)) ∈ prows A0 A1 e := by
  obtain ⟨p, hp, rfl⟩ := (mem_prows A0 A1 e).mp hρ
  obtain ⟨hq, hpq⟩ := piRow_spec A0 A1 e hidem hmin hconn x hp
  rw [imgRel_row, inLocal_left (supp A0 A1 e) (marker_idem _ (supp_mul A0 A1) e hidem)
    (marker_inLocal _ (supp_mul A0 A1) e hidem x), hpq]
  exact (mem_prows A0 A1 e).mpr ⟨_, hq, rfl⟩

omit hidem hmin hconn in
lemma imgRel_comp (S : Fin d → Prop) (g h : Fin d → Fin d → Prop) :
    imgRel (imgRel S g) h = imgRel S (relComp g h) := by
  funext j; apply propext; unfold imgRel relComp
  constructor
  · rintro ⟨k, ⟨i, hi, hik⟩, hkj⟩; exact ⟨i, hi, k, hik, hkj⟩
  · rintro ⟨i, hi, k, hik, hkj⟩; exact ⟨k, ⟨i, hi, hik⟩, hkj⟩

/-- The transport of principal rows along a word, as a permutation. -/
noncomputable def rowPerm (x : List Bool) : Equiv.Perm {ρ // ρ ∈ prows A0 A1 e} := by
  classical
  have hinv := marker_inverse (supp A0 A1) (supp_mul A0 A1) e hidem hmin x
  have hh := Classical.choose_spec hinv
  have hE := marker_idem (supp A0 A1) (supp_mul A0 A1) e hidem
  have hg := marker_inLocal (supp A0 A1) (supp_mul A0 A1) e hidem x
  have fix : ∀ ρ ∈ prows A0 A1 e, imgRel ρ (supp A0 A1 e) = ρ := by
    intro ρ hρ
    obtain ⟨p, -, rfl⟩ := (mem_prows A0 A1 e).mp hρ
    rw [imgRel_row, hE]
  have back : ∀ ρ ∈ prows A0 A1 e, imgRel ρ (Classical.choose hinv) ∈ prows A0 A1 e := by
    intro ρ hρ
    obtain ⟨p, hp, rfl⟩ := (mem_prows A0 A1 e).mp hρ
    obtain ⟨q, hq, hpq, -⟩ := transport_row (supp A0 A1 e) hE hh.1 hg hh.2.2 hh.2.1 hp
    rw [imgRel_row, inLocal_left (supp A0 A1 e) hE hh.1, hpq]
    exact (mem_prows A0 A1 e).mpr ⟨q, hq, rfl⟩
  exact
    { toFun := fun ρ => ⟨imgRel ρ.1 (supp A0 A1 (e ++ x ++ e)),
        imgRel_marker_mem A0 A1 e hidem hmin hconn x ρ.2⟩
      invFun := fun ρ => ⟨imgRel ρ.1 (Classical.choose hinv), back ρ.1 ρ.2⟩
      left_inv := fun ρ => Subtype.ext (by
        change imgRel (imgRel ρ.1 _) _ = ρ.1
        rw [imgRel_comp, hh.2.1, fix ρ.1 ρ.2])
      right_inv := fun ρ => Subtype.ext (by
        change imgRel (imgRel ρ.1 _) _ = ρ.1
        rw [imgRel_comp, hh.2.2, fix ρ.1 ρ.2]) }

lemma rowPerm_apply (x : List Bool) (ρ : {ρ // ρ ∈ prows A0 A1 e}) :
    (rowPerm A0 A1 e hidem hmin hconn x ρ).1 = imgRel ρ.1 (supp A0 A1 (e ++ x ++ e)) := rfl

/-- The transport permutations act transitively on the principal rows. -/
theorem rowPerm_transitive (ρ σ : {ρ // ρ ∈ prows A0 A1 e}) :
    ∃ x, rowPerm A0 A1 e hidem hmin hconn x ρ = σ := by
  obtain ⟨p, hp, hpρ⟩ := (mem_prows A0 A1 e).mp ρ.2
  obtain ⟨q, hq, hqσ⟩ := (mem_prows A0 A1 e).mp σ.2
  obtain ⟨x, hx⟩ := principal_transitive (supp A0 A1) (supp_mul A0 A1) e hidem hmin hconn hp hq
  refine ⟨x, Subtype.ext ?_⟩
  rw [rowPerm_apply, ← hpρ, imgRel_row, inLocal_left (supp A0 A1 e)
    (marker_idem _ (supp_mul A0 A1) e hidem) (marker_inLocal _ (supp_mul A0 A1) e hidem x), hx, hqσ]

/-- Transport along `x e y` is transport along `x`, then along `y`. -/
lemma rowPerm_join (x y : List Bool) (ρ : {ρ // ρ ∈ prows A0 A1 e}) :
    rowPerm A0 A1 e hidem hmin hconn (x ++ e ++ y) ρ =
      rowPerm A0 A1 e hidem hmin hconn y (rowPerm A0 A1 e hidem hmin hconn x ρ) := by
  have hR := supp_mul A0 A1
  have key : supp A0 A1 (e ++ (x ++ e ++ y) ++ e) = supp A0 A1 ((e ++ x ++ e) ++ (e ++ y ++ e)) := by
    have hee : ∀ u v, supp A0 A1 (u ++ (e ++ e) ++ v) = supp A0 A1 (u ++ e ++ v) := fun u v => by
      rw [hR (u ++ (e ++ e)), hR u, hidem, ← hR u, ← hR (u ++ e)]
    rw [show e ++ (x ++ e ++ y) ++ e = (e ++ x) ++ e ++ (y ++ e) by simp,
      show (e ++ x ++ e) ++ (e ++ y ++ e) = (e ++ x) ++ (e ++ e) ++ (y ++ e) by simp, hee]
  apply Subtype.ext
  rw [rowPerm_apply, rowPerm_apply, rowPerm_apply, imgRel_comp, ← supp_mul, key]

/-- The transport permutations as permutations of `Fin r`. -/
noncomputable def permF (x : List Bool) : Equiv.Perm (Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e})) :=
  (Fintype.equivFin {ρ // ρ ∈ prows A0 A1 e}).permCongr (rowPerm A0 A1 e hidem hmin hconn x)

lemma permF_join (x y : List Bool) :
    permF A0 A1 e hidem hmin hconn (x ++ e ++ y) =
      permF A0 A1 e hidem hmin hconn y * permF A0 A1 e hidem hmin hconn x := by
  ext i
  simp only [permF, Equiv.permCongr_apply, Equiv.Perm.coe_mul, Function.comp_apply,
    Equiv.symm_apply_apply, rowPerm_join]

/-- Powers of a transport permutation are transports along joined powers. -/
lemma permF_pow (x : List Bool) : ∀ n : ℕ, ∃ y : List Bool,
    permF A0 A1 e hidem hmin hconn y = permF A0 A1 e hidem hmin hconn x ^ (n + 1) := by
  intro n
  induction n with
  | zero => exact ⟨x, by simp⟩
  | succ n ih =>
    obtain ⟨y, hy⟩ := ih
    refine ⟨y ++ e ++ x, ?_⟩
    rw [permF_join, hy, pow_succ' _ (n + 1)]

/-- Every element of the group generated by the transports is itself the
transport along some word. -/
theorem mem_closure_permF {g : Equiv.Perm (Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e}))}
    (hg : g ∈ Subgroup.closure (Set.range (permF A0 A1 e hidem hmin hconn))) :
    ∃ x, permF A0 A1 e hidem hmin hconn x = g := by
  -- the realized permutations contain `1` and are closed under products and inverses
  have hinv : ∀ x, ∃ y, permF A0 A1 e hidem hmin hconn y = (permF A0 A1 e hidem hmin hconn x)⁻¹ := by
    intro x
    set g := permF A0 A1 e hidem hmin hconn x
    have hn := orderOf_pos g
    obtain ⟨y, hy⟩ := permF_pow A0 A1 e hidem hmin hconn x (orderOf g + orderOf g - 2)
    refine ⟨y, ?_⟩
    rw [hy, show orderOf g + orderOf g - 2 + 1 = orderOf g + (orderOf g - 1) by omega, pow_add,
      pow_orderOf_eq_one, one_mul, eq_inv_iff_mul_eq_one, ← pow_succ,
      show orderOf g - 1 + 1 = orderOf g by omega, pow_orderOf_eq_one]
  induction hg using Subgroup.closure_induction with
  | mem g hg => obtain ⟨x, rfl⟩ := hg; exact ⟨x, rfl⟩
  | one =>
    obtain ⟨y, hy⟩ := hinv []
    refine ⟨[] ++ e ++ y, ?_⟩
    rw [permF_join, hy, inv_mul_cancel]
  | mul g h _ _ ihg ihh =>
    obtain ⟨x, rfl⟩ := ihg
    obtain ⟨y, rfl⟩ := ihh
    exact ⟨y ++ e ++ x, by rw [permF_join]⟩
  | inv g _ ih =>
    obtain ⟨x, rfl⟩ := ih
    exact hinv x

/-- The group generated by the transports is transitive. -/
theorem closure_permF_transitive (i j : Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e})) :
    ∃ g ∈ Subgroup.closure (Set.range (permF A0 A1 e hidem hmin hconn)), g i = j := by
  obtain ⟨x, hx⟩ := rowPerm_transitive A0 A1 e hidem hmin hconn
    ((Fintype.equivFin _).symm i) ((Fintype.equivFin _).symm j)
  refine ⟨permF A0 A1 e hidem hmin hconn x, Subgroup.subset_closure ⟨x, rfl⟩, ?_⟩
  simp [permF, Equiv.permCongr_apply, hx]

omit hidem hmin hconn in
/-- A lineage value depends only on the principal row. -/
lemma lin_congr {p p' : Fin d} (h : supp A0 A1 e p = supp A0 A1 e p') (c : List Bool) :
    lin A0 A1 e p c = lin A0 A1 e p' c := by
  unfold lin indRow; rw [h]

/-- Lineage values of reflexive points are finite. -/
lemma lin_ne_top {p : Fin d} (hp : supp A0 A1 e p p) (c : List Bool) : lin A0 A1 e p c ≠ ⊤ := by
  obtain ⟨hq, hpq⟩ := piRow_spec A0 A1 e hidem hmin hconn c hp
  have h1 : supp A0 A1 (e ++ c ++ e) p (piRow A0 A1 e c p) := by rw [hpq]; exact hq
  rw [List.append_assoc, supp_mul] at h1
  obtain ⟨s, hps, hsq⟩ := h1
  have h2 : rowWord A0 A1 (indRow A0 A1 e p) (c ++ e) (piRow A0 A1 e c p) ≠ ⊤ :=
    (rowWord_ne_top_iff A0 A1 _ _ _).mpr ⟨s, (indRow_ne_top A0 A1 e).mpr hps, hsq⟩
  exact ne_top_of_le_ne_top h2 (Finset.inf_le (Finset.mem_univ _))

/-- A reflexive representative of a principal row. -/
noncomputable def repPt (ρ : {ρ // ρ ∈ prows A0 A1 e}) : Fin d :=
  Classical.choose ((mem_prows A0 A1 e).mp ρ.2)

omit hidem hmin hconn in
lemma repPt_spec (ρ : {ρ // ρ ∈ prows A0 A1 e}) :
    supp A0 A1 e (repPt A0 A1 e ρ) (repPt A0 A1 e ρ) ∧ supp A0 A1 e (repPt A0 A1 e ρ) = ρ.1 :=
  Classical.choose_spec ((mem_prows A0 A1 e).mp ρ.2)

/-- The real lineage vector of a word, indexed by `Fin r`. -/
noncomputable def lvec (c : List Bool) (i : Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e})) : ℝ :=
  WithTop.untopD 0 (lin A0 A1 e (repPt A0 A1 e ((Fintype.equivFin _).symm i)) c)

/-- The transported lineage: the row of `π_c(p)` is the transported row. -/
lemma piRow_row {p : Fin d} (hp : supp A0 A1 e p p) (c : List Bool) :
    supp A0 A1 e (piRow A0 A1 e c p) =
      (rowPerm A0 A1 e hidem hmin hconn c ⟨supp A0 A1 e p, (mem_prows A0 A1 e).mpr ⟨p, hp, rfl⟩⟩).1 := by
  rw [rowPerm_apply, imgRel_row, inLocal_left (supp A0 A1 e)
    (marker_idem _ (supp_mul A0 A1) e hidem) (marker_inLocal _ (supp_mul A0 A1) e hidem c)]
  exact ((piRow_spec A0 A1 e hidem hmin hconn c hp).2).symm

/-- Lineage sums depend only on the principal row. -/
lemma linSum_congr : ∀ (cs : List (List Bool)) {p p' : Fin d} (c : List Bool),
    supp A0 A1 e p p → supp A0 A1 e p' p' → supp A0 A1 e p = supp A0 A1 e p' →
      linSum A0 A1 e p c cs = linSum A0 A1 e p' c cs := by
  intro cs
  induction cs with
  | nil => intro p p' c _ _ h; exact lin_congr A0 A1 e h c
  | cons c' cs ih =>
    intro p p' c hp hp' h
    simp only [linSum]
    rw [lin_congr A0 A1 e h c]
    congr 1
    apply ih c' (piRow_spec A0 A1 e hidem hmin hconn c hp).1 (piRow_spec A0 A1 e hidem hmin hconn c hp').1
    rw [piRow_row A0 A1 e hidem hmin hconn hp, piRow_row A0 A1 e hidem hmin hconn hp']
    congr 3

/-- The real lineage sum along the transport permutations. -/
noncomputable def lvecSum : Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e}) → List Bool →
    List (List Bool) → ℝ
  | i, c, [] => lvec A0 A1 e c i
  | i, c, c' :: cs => lvec A0 A1 e c i + lvecSum (permF A0 A1 e hidem hmin hconn c i) c' cs

/-- The lineage sum of a joined word is the real lineage sum along the
transport permutations. -/
theorem linSum_eq_lvecSum : ∀ (cs : List (List Bool)) (i : Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e}))
    (c : List Bool),
    linSum A0 A1 e (repPt A0 A1 e ((Fintype.equivFin _).symm i)) c cs =
      (lvecSum A0 A1 e hidem hmin hconn i c cs : WithTop ℝ) := by
  intro cs
  induction cs with
  | nil =>
    intro i c
    simp only [linSum, lvecSum, lvec]
    obtain ⟨z, hz⟩ := WithTop.ne_top_iff_exists.mp
      (lin_ne_top A0 A1 e hidem hmin hconn (repPt_spec A0 A1 e _).1 c)
    rw [← hz]; rfl
  | cons c' cs ih =>
    intro i c
    set ρ := (Fintype.equivFin {ρ // ρ ∈ prows A0 A1 e}).symm i
    have hp := (repPt_spec A0 A1 e ρ).1
    simp only [linSum, lvecSum]
    have h1 : linSum A0 A1 e (piRow A0 A1 e c (repPt A0 A1 e ρ)) c' cs =
        linSum A0 A1 e (repPt A0 A1 e ((Fintype.equivFin _).symm
          (permF A0 A1 e hidem hmin hconn c i))) c' cs := by
      apply linSum_congr A0 A1 e hidem hmin hconn cs c' (piRow_spec A0 A1 e hidem hmin hconn c hp).1
        (repPt_spec A0 A1 e _).1
      rw [piRow_row A0 A1 e hidem hmin hconn hp]
      refine Eq.trans ?_ (repPt_spec A0 A1 e _).2.symm
      simp only [permF, Equiv.permCongr_apply, Equiv.symm_apply_apply]
      congr 2
      exact Subtype.ext (repPt_spec A0 A1 e ρ).2
    rw [h1, ih]
    obtain ⟨z, hz⟩ := WithTop.ne_top_iff_exists.mp (lin_ne_top A0 A1 e hidem hmin hconn hp c)
    simp only [lvec]
    rw [← hz]
    norm_cast

end Lineage

/-! ## Support matching in a finite deterministic automaton -/

section SupportMatching

variable {S : Type} (δ : S → Bool → S)

/-- The state reached from `X` by reading `w`. -/
def run (X : S) (w : List Bool) : S := w.foldl δ X

lemma run_append (X : S) (u v : List Bool) : run δ X (u ++ v) = run δ (run δ X u) v := by
  simp [run, List.foldl_append]

/-- The states reached from `X` by words of length exactly `n`. -/
def orb (X : S) (n : ℕ) : Set S := {Y | ∃ w : List Bool, w.length = n ∧ run δ X w = Y}

/-- The image of a state set under a word. -/
def imgW (T : Set S) (a : List Bool) : Set S := (fun Y => run δ Y a) '' T

lemma imgW_append (T : Set S) (u v : List Bool) : imgW δ T (u ++ v) = imgW δ (imgW δ T u) v := by
  ext Z; simp [imgW, run_append]

lemma imgW_mono {T T' : Set S} (h : T ⊆ T') (a : List Bool) : imgW δ T a ⊆ imgW δ T' a :=
  Set.image_mono h

lemma imgW_orb (X : S) (n : ℕ) (v : List Bool) : imgW δ (orb δ X n) v ⊆ orb δ X (n + v.length) := by
  rintro Z ⟨Y, ⟨w, hw, rfl⟩, rfl⟩
  exact ⟨w ++ v, by simp [hw], by rw [run_append]⟩

/-- The one-letter step of the reachable sets. -/
lemma orb_succ (X : S) (n : ℕ) :
    orb δ X (n + 1) = {Z | ∃ Y ∈ orb δ X n, ∃ c, δ Y c = Z} := by
  ext Z; constructor
  · rintro ⟨w, hw, rfl⟩
    obtain ⟨u, c, rfl⟩ : ∃ u c, w = u ++ [c] := by
      rcases List.eq_nil_or_concat w with h | ⟨u, c, h⟩
      · subst h; simp at hw
      · exact ⟨u, c, by simpa using h⟩
    refine ⟨run δ X u, ⟨u, by simpa using hw, rfl⟩, c, ?_⟩
    rw [run_append]; rfl
  · rintro ⟨Y, ⟨w, hw, rfl⟩, c, rfl⟩
    exact ⟨w ++ [c], by simp [hw], by rw [run_append]; rfl⟩

/-- The reachable sets are eventually periodic. -/
lemma orb_eventually_periodic [Finite S] (X : S) :
    ∃ N p : ℕ, 1 ≤ p ∧ ∀ n, N ≤ n → orb δ X (n + p) = orb δ X n := by
  obtain ⟨a, b, hne, heq⟩ := Finite.exists_ne_map_eq_of_infinite (fun n : ℕ => orb δ X n)
  wlog hlt : a < b generalizing a b
  · exact this b a hne.symm heq.symm (lt_of_le_of_ne (not_lt.mp hlt) hne.symm)
  have hstep : ∀ k, orb δ X (a + k) = orb δ X (b + k) := by
    intro k
    induction k with
    | zero => simpa using heq
    | succ k ih =>
      rw [show a + (k + 1) = a + k + 1 by ring, show b + (k + 1) = b + k + 1 by ring,
        orb_succ, orb_succ, ih]
  refine ⟨a, b - a, by omega, fun n hn => ?_⟩
  have := hstep (n - a)
  rw [show a + (n - a) = n by omega, show b + (n - a) = n + (b - a) by omega] at this
  exact this.symm

lemma orb_periodic_mul (X : S) {N p : ℕ} (hper : ∀ n, N ≤ n → orb δ X (n + p) = orb δ X n) :
    ∀ k n, N ≤ n → orb δ X (n + k * p) = orb δ X n := by
  intro k
  induction k with
  | zero => intro n _; simp
  | succ k ih =>
    intro n hn
    rw [show n + (k + 1) * p = (n + k * p) + p by ring, hper _ (by omega), ih n hn]

/-- A sum of a function periodic beyond `N` over `p` consecutive points
does not depend on the starting point. -/
lemma sum_periodic_window (g : ℕ → ℕ) {N p : ℕ} (hper : ∀ n, N ≤ n → g (n + p) = g n) :
    ∀ k, ∑ i ∈ Finset.range p, g (N + k + i) = ∑ i ∈ Finset.range p, g (N + i) := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← ih]
    have e1 := Finset.sum_range_succ' (fun i => g (N + k + i)) p
    have e2 := Finset.sum_range_succ (fun i => g (N + k + i)) p
    have e3 : ∑ i ∈ Finset.range p, g (N + (k + 1) + i) =
        ∑ i ∈ Finset.range p, g (N + k + (i + 1)) :=
      Finset.sum_congr rfl fun i _ => by rw [show N + (k + 1) + i = N + k + (i + 1) by ring]
    have h2 : g (N + k + p) = g (N + k) := hper _ (by omega)
    simp only [add_zero] at e1 e2
    omega

/-- A word `a` minimizing the total image size of the
periodic reachable sets satisfies `O_n (v a) = O_(n+|v|) a` for every
word `v` and every `n ≥ N`. -/
theorem aligning_word [Finite S] (X : S) :
    ∃ N : ℕ, ∃ a : List Bool, ∀ (v : List Bool) (n : ℕ), N ≤ n →
      imgW δ (orb δ X n) (v ++ a) = imgW δ (orb δ X (n + v.length)) a := by
  classical
  obtain ⟨N, p, hp, hper⟩ := orb_eventually_periodic δ X
  let tot : List Bool → ℕ := fun a => ∑ i ∈ Finset.range p, (imgW δ (orb δ X (N + i)) a).ncard
  have hex : ∃ t, ∃ a, tot a = t := ⟨_, [], rfl⟩
  obtain ⟨a, ha⟩ := Nat.find_spec hex
  have hmin : ∀ a', tot a ≤ tot a' := fun a' => by rw [ha]; exact Nat.find_min' hex ⟨a', rfl⟩
  refine ⟨N, a, fun v n hn => ?_⟩
  -- the inclusion for every index
  have hsub : ∀ m, imgW δ (orb δ X m) (v ++ a) ⊆ imgW δ (orb δ X (m + v.length)) a := by
    intro m
    rw [imgW_append]
    exact imgW_mono δ (imgW_orb δ X m v) a
  -- equality on one period by counting
  have hper_g : ∀ m, N ≤ m → (imgW δ (orb δ X (m + v.length + p)) a).ncard =
      (imgW δ (orb δ X (m + v.length)) a).ncard := by
    intro m hm
    rw [show m + v.length + p = (m + v.length) + p by ring, hper _ (by omega)]
  have hshift := sum_periodic_window (fun m => (imgW δ (orb δ X m) a).ncard)
    (N := N) (p := p) (fun m hm => congrArg (fun T => (imgW δ T a).ncard) (hper m hm)) v.length
  have hle : ∀ i ∈ Finset.range p, (imgW δ (orb δ X (N + i)) (v ++ a)).ncard ≤
      (imgW δ (orb δ X (N + i + v.length)) a).ncard :=
    fun i _ => Set.ncard_le_ncard (hsub _) (Set.toFinite _)
  have hsum : ∑ i ∈ Finset.range p, (imgW δ (orb δ X (N + i)) (v ++ a)).ncard =
      ∑ i ∈ Finset.range p, (imgW δ (orb δ X (N + i + v.length)) a).ncard := by
    apply le_antisymm (Finset.sum_le_sum hle)
    have h1 : ∑ i ∈ Finset.range p, (imgW δ (orb δ X (N + i + v.length)) a).ncard = tot a := by
      simp only [tot]
      rw [← hshift]
      apply Finset.sum_congr rfl; intro i _; congr 3; ring
    rw [h1]; exact hmin (v ++ a)
  have heach := (Finset.sum_eq_sum_iff_of_le hle).mp hsum
  have hone : ∀ i, i < p → imgW δ (orb δ X (N + i)) (v ++ a) =
      imgW δ (orb δ X (N + i + v.length)) a := fun i hi =>
    Set.eq_of_subset_of_ncard_le (hsub _) (le_of_eq (heach i (Finset.mem_range.mpr hi)).symm)
      (Set.toFinite _)
  -- every `n ≥ N` reduces to one period
  have hn' : n = N + (n - N) % p + (n - N) / p * p := by
    have := Nat.mod_add_div (n - N) p; rw [mul_comm] at this; omega
  have hmodlt : (n - N) % p < p := Nat.mod_lt _ (by omega)
  rw [hn', orb_periodic_mul δ X hper _ _ (by omega),
    show N + (n - N) % p + (n - N) / p * p + v.length =
      (N + (n - N) % p + v.length) + (n - N) / p * p by ring,
    orb_periodic_mul δ X hper _ _ (by omega)]
  exact hone _ hmodlt

/-- A recurrent state returns from everywhere it reaches. -/
def Recurrent (X : S) : Prop := ∀ w : List Bool, ∃ w' : List Bool, run δ (run δ X w) w' = X

lemma run_flatten_replicate {X : S} {ℓw : List Bool} (h : run δ X ℓw = X) :
    ∀ k, run δ X (List.replicate k ℓw).flatten = X := by
  intro k
  induction k with
  | zero => rfl
  | succ k ih => rw [List.replicate_succ', List.flatten_append, run_append, ih]; simpa using h

/-- A recurrent state has a loop of positive length, hence lies in its
own reachable sets at every multiple of that length. -/
lemma recurrent_loop {X : S} (hX : Recurrent δ X) :
    ∃ lam : ℕ, 1 ≤ lam ∧ ∀ k, X ∈ orb δ X (k * lam) := by
  obtain ⟨w', hw'⟩ := hX [false]
  refine ⟨([false] ++ w').length, by simp, fun k => ?_⟩
  refine ⟨(List.replicate k ([false] ++ w')).flatten, by simp [List.length_flatten], ?_⟩
  exact run_flatten_replicate δ (by rw [run_append]; exact hw') k

/-- Uniform bits started at a recurrent state hit every state
of their reachable set with probability at least `2^(-D)`. -/
theorem uniform_hit [Finite S] [DecidableEq S] {X0 : S} (hX : Recurrent δ X0) :
    ∃ D : ℕ, ∀ F, D ≤ F → ∀ Y ∈ orb δ X0 F,
      2 ^ (F - D) ≤ ((wordsLen F).filter fun v => run δ X0 v = Y).card := by
  classical
  have := Fintype.ofFinite S
  obtain ⟨N, p, hp, hper⟩ := orb_eventually_periodic δ X0
  choose ret hret using fun Z : S => hX (Classical.epsilon fun w : List Bool => run δ X0 w = Z)
  -- the return word of a reachable state
  have hret' : ∀ Z, (∃ w, run δ X0 w = Z) → run δ Z (ret Z) = X0 := by
    intro Z hZ
    have := Classical.epsilon_spec hZ
    have h := hret Z
    rwa [this] at h
  set Lmax := Finset.univ.sup fun Z : S => (ret Z).length
  have hL : ∀ Z, (ret Z).length ≤ Lmax := fun Z =>
    Finset.le_sup (f := fun Z : S => (ret Z).length) (Finset.mem_univ Z)
  set D := N + Lmax with hD
  -- from every reachable `Z`, every state of the matching reachable set is
  -- reachable in exactly `D` steps
  have hreach : ∀ n, ∀ Z ∈ orb δ X0 n, ∀ Y ∈ orb δ X0 (n + D),
      ∃ u : List Bool, u.length = D ∧ run δ Z u = Y := by
    intro n Z hZ Y hY
    obtain ⟨w, hw, hwZ⟩ := hZ
    have hZX : run δ Z (ret Z) = X0 := hret' Z ⟨w, hwZ⟩
    set ℓ := (ret Z).length with hℓ
    set lam := n + ℓ with hlam
    have hloop : run δ X0 (w ++ ret Z) = X0 := by rw [run_append, hwZ, hZX]
    have hlen : (w ++ ret Z).length = lam := by simp [hw, lam, ℓ]
    -- `orb k ⊆ orb (k + j lam)`
    have hup : ∀ j k, orb δ X0 k ⊆ orb δ X0 (k + j * lam) := by
      intro j
      induction j with
      | zero => intro k; simp
      | succ j ih =>
        intro k Y' hY'
        obtain ⟨v, hv, hvY⟩ := ih k hY'
        refine ⟨(w ++ ret Z) ++ v, ?_, ?_⟩
        · rw [List.length_append, hlen, hv]; ring
        · rw [run_append, hloop, hvY]
    set k' := D - ℓ with hk'
    have hk'N : N ≤ k' := by have := hL Z; omega
    have hback : orb δ X0 (k' + lam) ⊆ orb δ X0 k' := by
      have h1 := hup (p - 1) (k' + lam)
      obtain ⟨q, rfl⟩ : ∃ q, p = q + 1 := ⟨p - 1, by omega⟩
      rw [show k' + lam + (q + 1 - 1) * lam = k' + lam * (q + 1) by
        rw [Nat.add_sub_cancel]; ring] at h1
      rwa [orb_periodic_mul δ X0 hper lam k' hk'N] at h1
    have hY' : Y ∈ orb δ X0 (k' + lam) := by
      rw [show k' + lam = n + D by have := hL Z; omega]; exact hY
    obtain ⟨u', hu', hu'Y⟩ := hback hY'
    refine ⟨ret Z ++ u', by rw [List.length_append, hu']; have := hL Z; omega, ?_⟩
    rw [run_append, hZX, hu'Y]
  refine ⟨D, fun F hF Y hY => ?_⟩
  have hpick : ∀ v' : List Bool, ∃ u : List Bool,
      v'.length = F - D → u.length = D ∧ run δ (run δ X0 v') u = Y := by
    intro v'
    by_cases hv : v'.length = F - D
    · obtain ⟨u, hu1, hu2⟩ := hreach (F - D) (run δ X0 v') ⟨v', hv, rfl⟩ Y
        (by rw [show F - D + D = F by omega]; exact hY)
      exact ⟨u, fun _ => ⟨hu1, hu2⟩⟩
    · exact ⟨[], fun h => absurd h hv⟩
  choose g hg using hpick
  rw [← card_wordsLen (F - D)]
  refine Finset.card_le_card_of_injOn (fun v' => v' ++ g v') ?_ ?_
  · intro v' hv'
    have hv'l := (mem_wordsLen _ _).mp hv'
    obtain ⟨h1, h2⟩ := hg v' hv'l
    exact Finset.mem_coe.mpr (Finset.mem_filter.mpr ⟨(mem_wordsLen _ _).mpr
      (by rw [List.length_append, h1, hv'l]; omega), by rw [run_append, h2]⟩)
  · intro v1 hv1 v2 hv2 h
    have l1 := (mem_wordsLen _ _).mp hv1
    have l2 := (mem_wordsLen _ _).mp hv2
    exact (List.append_inj h (by rw [l1, l2])).1

/-- The states reachable from `X`. -/
def reachSet (X : S) : Set S := {Z | ∃ w : List Bool, run δ X w = Z}

lemma reachSet_run_subset (X : S) (u : List Bool) : reachSet δ (run δ X u) ⊆ reachSet δ X := by
  rintro Z ⟨w, rfl⟩
  exact ⟨u ++ w, by rw [run_append]⟩

/-- Every state drives into a recurrent state (a bottom
strongly connected component of the deterministic automaton). -/
theorem exists_recurrent_run [Finite S] (X : S) : ∃ w : List Bool, Recurrent δ (run δ X w) := by
  classical
  have hex : ∃ n, ∃ w : List Bool, (reachSet δ (run δ X w)).ncard = n := ⟨_, [], rfl⟩
  obtain ⟨w, hw⟩ := Nat.find_spec hex
  refine ⟨w, fun u => ?_⟩
  have hsub := reachSet_run_subset δ (run δ X w) u
  have heq : reachSet δ (run δ (run δ X w) u) = reachSet δ (run δ X w) := by
    apply Set.eq_of_subset_of_ncard_le hsub _ (Set.toFinite _)
    rw [hw, ← run_append]
    exact Nat.find_min' hex ⟨w ++ u, rfl⟩
  have hmem : run δ X w ∈ reachSet δ (run δ (run δ X w) u) := by rw [heq]; exact ⟨[], rfl⟩
  obtain ⟨w', hw'⟩ := hmem
  exact ⟨w', hw'⟩

/-- A state reachable from a recurrent state is recurrent. -/
lemma recurrent_run {X : S} (hX : Recurrent δ X) (u : List Bool) : Recurrent δ (run δ X u) := by
  intro w
  obtain ⟨w', hw'⟩ := hX (u ++ w)
  refine ⟨w' ++ u, ?_⟩
  rw [run_append, ← run_append δ X u w, hw']

end SupportMatching

/-! ## Uniform words: sums over the words of a fixed length -/

lemma length_of_mem_wordsLen {n : ℕ} {w : List Bool} (h : w ∈ wordsLen n) : w.length = n :=
  (mem_wordsLen n w).mp h

/-- The words of length `a + b` split as the products of words of lengths
`a` and `b`. -/
lemma sum_wordsLen_add {M : Type} [AddCommMonoid M] (a b : ℕ) (F : List Bool → M) :
    ∑ w ∈ wordsLen (a + b), F w = ∑ u ∈ wordsLen a, ∑ v ∈ wordsLen b, F (u ++ v) := by
  rw [← Finset.sum_product']
  symm
  refine Finset.sum_nbij' (fun p => p.1 ++ p.2) (fun w => (w.take a, w.drop a)) ?_ ?_ ?_ ?_ ?_
  · rintro ⟨u, v⟩ h
    rw [Finset.mem_product] at h
    rw [mem_wordsLen, List.length_append, length_of_mem_wordsLen h.1, length_of_mem_wordsLen h.2]
  · intro w h
    have hw := length_of_mem_wordsLen h
    rw [Finset.mem_product, mem_wordsLen, mem_wordsLen, List.length_take, List.length_drop, hw]
    exact ⟨by simp, by omega⟩
  · rintro ⟨u, v⟩ h
    rw [Finset.mem_product] at h
    have hu := length_of_mem_wordsLen h.1
    simp [← hu]
  · intro w _; simp
  · intro _ _; rfl

/-- The sum of `Y` over consecutive length-`H` blocks: the last block is
`w.drop (n H)` and the earlier ones come from `w.take (n H)`. -/
def blockSum (Y : List Bool → ℝ) (H : ℕ) : ℕ → List Bool → ℝ
  | 0, _ => 0
  | n + 1, w => blockSum Y H n (w.take (n * H)) + Y (w.drop (n * H))

lemma blockSum_append (Y : List Bool → ℝ) (H n : ℕ) (u v : List Bool) (hu : u.length = n * H) :
    blockSum Y H (n + 1) (u ++ v) = blockSum Y H n u + Y v := by
  simp [blockSum, ← hu]

/-- Independent blocks add their second moments: if `Y` has mean zero over
the words of length `H`, then
`2^H ∑_w (blockSum)^2 = n 2^(n H) ∑_v Y(v)^2`. -/
theorem blockSum_sq (Y : List Bool → ℝ) (H : ℕ) (hY : ∑ v ∈ wordsLen H, Y v = 0) :
    ∀ n : ℕ, (2 : ℝ) ^ H * ∑ w ∈ wordsLen (n * H), blockSum Y H n w ^ 2 =
      n * 2 ^ (n * H) * ∑ v ∈ wordsLen H, Y v ^ 2 := by
  intro n
  induction n with
  | zero => simp [blockSum]
  | succ n ih =>
    rw [show (n + 1) * H = n * H + H by ring, sum_wordsLen_add]
    have hsplit : ∀ u ∈ wordsLen (n * H), ∑ v ∈ wordsLen H, blockSum Y H (n + 1) (u ++ v) ^ 2 =
        2 ^ H * blockSum Y H n u ^ 2 + 2 * blockSum Y H n u * ∑ v ∈ wordsLen H, Y v +
          ∑ v ∈ wordsLen H, Y v ^ 2 := by
      intro u hu
      have hcard : ((wordsLen H).card : ℝ) = 2 ^ H := by rw [card_wordsLen]; push_cast; ring
      simp_rw [blockSum_append Y H n u _ (length_of_mem_wordsLen hu), add_sq,
        Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, hcard, Finset.mul_sum]
    rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib, Finset.sum_add_distrib, hY]
    simp only [mul_zero, zero_mul, Finset.sum_const_zero, add_zero, Finset.sum_const,
      card_wordsLen, nsmul_eq_mul, ← Finset.mul_sum]
    rw [mul_add, ← mul_assoc, mul_comm ((2 : ℝ) ^ H) (2 ^ H), mul_assoc, ih]
    push_cast
    ring

lemma blockSum_sub_const (Y : List Bool → ℝ) (H c : ℝ) (H' : ℕ) :
    ∀ n w, blockSum (fun v => Y v - c) H' n w = blockSum Y H' n w - n * c := by
  intro n
  induction n with
  | zero => intro w; simp [blockSum]
  | succ n ih => intro w; simp only [blockSum, ih]; push_cast; ring

/-- A subadditive word function is bounded by its sum over consecutive
length-`H` blocks. -/
lemma le_blockSum (f : List Bool → ℝ) (hsub : ∀ x y, f (x ++ y) ≤ f x + f y) (H : ℕ)
    (h0 : f [] = 0) : ∀ n w, w.length = n * H → f w ≤ blockSum f H n w := by
  intro n
  induction n with
  | zero => intro w hw; simp at hw; subst hw; simp [blockSum, h0]
  | succ n ih =>
    intro w hw
    have h1 := hsub (w.take (n * H)) (w.drop (n * H))
    rw [List.take_append_drop] at h1
    have h2 := ih (w.take (n * H)) (by rw [List.length_take, hw]; apply min_eq_left; nlinarith)
    simp only [blockSum]
    linarith

/-- Chebyshev for independent blocks: the number of words whose centred
block sum reaches `n t` is at most `n 2^(n H) V / (2^H (n t)^2)`. -/
theorem blockSum_chebyshev (Y : List Bool → ℝ) (H : ℕ) (hY : ∑ v ∈ wordsLen H, Y v = 0)
    (n : ℕ) (t : ℝ) (ht : 0 < t) (hn : 1 ≤ n) :
    (((wordsLen (n * H)).filter fun w => (n : ℝ) * t ≤ blockSum Y H n w).card : ℝ) *
      ((n : ℝ) * t) ^ 2 * 2 ^ H ≤ n * 2 ^ (n * H) * ∑ v ∈ wordsLen H, Y v ^ 2 := by
  classical
  rw [← blockSum_sq Y H hY n, mul_comm _ ((2 : ℝ) ^ H)]
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  have hnt : 0 ≤ (n : ℝ) * t := by positivity
  calc (((wordsLen (n * H)).filter fun w => (n : ℝ) * t ≤ blockSum Y H n w).card : ℝ) *
        ((n : ℝ) * t) ^ 2
      = ∑ w ∈ (wordsLen (n * H)).filter (fun w => (n : ℝ) * t ≤ blockSum Y H n w),
          ((n : ℝ) * t) ^ 2 := by rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ w ∈ (wordsLen (n * H)).filter (fun w => (n : ℝ) * t ≤ blockSum Y H n w),
          blockSum Y H n w ^ 2 := by
        apply Finset.sum_le_sum
        intro w hw
        rw [Finset.mem_filter] at hw
        exact pow_le_pow_left₀ hnt hw.2 2
    _ ≤ ∑ w ∈ wordsLen (n * H), blockSum Y H n w ^ 2 :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          (fun _ _ _ => sq_nonneg _)

/-- The average of a word function over the words of length `N`. -/
noncomputable def wavg (f : List Bool → ℝ) (N : ℕ) : ℝ :=
  (∑ w ∈ wordsLen N, f w) / 2 ^ N

/-- Averages of a subadditive word function are subadditive in the length. -/
lemma wavg_subadditive (f : List Bool → ℝ) (hsub : ∀ x y, f (x ++ y) ≤ f x + f y) (a b : ℕ) :
    wavg f (a + b) ≤ wavg f a + wavg f b := by
  unfold wavg
  rw [sum_wordsLen_add]
  have h2a : (0 : ℝ) < 2 ^ a := by positivity
  have h2b : (0 : ℝ) < 2 ^ b := by positivity
  have hca : ((wordsLen a).card : ℝ) = 2 ^ a := by rw [card_wordsLen]; push_cast; ring
  have hcb : ((wordsLen b).card : ℝ) = 2 ^ b := by rw [card_wordsLen]; push_cast; ring
  have key : ∑ u ∈ wordsLen a, ∑ v ∈ wordsLen b, f (u ++ v) ≤
      2 ^ b * ∑ u ∈ wordsLen a, f u + 2 ^ a * ∑ v ∈ wordsLen b, f v := by
    calc ∑ u ∈ wordsLen a, ∑ v ∈ wordsLen b, f (u ++ v)
        ≤ ∑ u ∈ wordsLen a, ∑ v ∈ wordsLen b, (f u + f v) :=
          Finset.sum_le_sum fun u _ => Finset.sum_le_sum fun v _ => hsub u v
      _ = _ := by
          rw [Finset.sum_comm' (t' := wordsLen b) (s' := fun _ => wordsLen a)
            (h := fun _ _ => by simp)]
          simp only [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, hca, hcb,
            Finset.mul_sum]
  rw [pow_add, div_add_div _ _ h2a.ne' h2b.ne', div_le_div_iff₀ (by positivity) (by positivity)]
  exact mul_le_mul_of_nonneg_right (by linarith [key]) (by positivity)

/-- For a subadditive word function with
`|f w| ≤ M |w|`, the fraction of words of length `n H` with
`f ≥ n (avg_H f + t)` is at most `(2 M H)^2 / (n t^2)`. -/
theorem subadd_upper_conc (f : List Bool → ℝ) (hsub : ∀ x y, f (x ++ y) ≤ f x + f y)
    (h0 : f [] = 0) (Mf : ℝ) (hbd : ∀ w, |f w| ≤ Mf * w.length) (H n : ℕ) (hn : 1 ≤ n)
    (t : ℝ) (ht : 0 < t) :
    (((wordsLen (n * H)).filter fun w => (n : ℝ) * (wavg f H + t) ≤ f w).card : ℝ) ≤
      2 ^ (n * H) * ((2 * Mf * H) ^ 2 / (n * t ^ 2)) := by
  classical
  set m := wavg f H
  set Y : List Bool → ℝ := fun v => f v - m
  have hcard : ((wordsLen H).card : ℝ) = 2 ^ H := by rw [card_wordsLen]; push_cast; ring
  have hY : ∑ v ∈ wordsLen H, Y v = 0 := by
    simp only [Y, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, hcard, m, wavg]
    field_simp
    ring
  have hMf : 0 ≤ Mf := by
    have := hbd [true]; simp at this; linarith [abs_nonneg (f [true])]
  have hm : |m| ≤ Mf * H := by
    simp only [m, wavg]
    rw [abs_div, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ H), div_le_iff₀ (by positivity)]
    calc |∑ w ∈ wordsLen H, f w| ≤ ∑ w ∈ wordsLen H, |f w| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ w ∈ wordsLen H, Mf * H := Finset.sum_le_sum fun w hw => by
          have := hbd w; rwa [length_of_mem_wordsLen hw] at this
      _ = Mf * H * 2 ^ H := by rw [Finset.sum_const, nsmul_eq_mul, hcard]; ring
  have hYb : ∀ v ∈ wordsLen H, Y v ^ 2 ≤ (2 * Mf * H) ^ 2 := by
    intro v hv
    have h1 := hbd v
    rw [length_of_mem_wordsLen hv] at h1
    have : |Y v| ≤ 2 * Mf * H := by
      simp only [Y]
      calc |f v - m| ≤ |f v| + |m| := abs_sub _ _
        _ ≤ _ := by linarith
    calc Y v ^ 2 = |Y v| ^ 2 := (sq_abs _).symm
      _ ≤ _ := pow_le_pow_left₀ (abs_nonneg _) this 2
  have hV : ∑ v ∈ wordsLen H, Y v ^ 2 ≤ 2 ^ H * (2 * Mf * H) ^ 2 := by
    calc ∑ v ∈ wordsLen H, Y v ^ 2 ≤ ∑ v ∈ wordsLen H, (2 * Mf * H) ^ 2 := Finset.sum_le_sum hYb
      _ = _ := by rw [Finset.sum_const, nsmul_eq_mul, hcard]
  have hcheb := blockSum_chebyshev Y H hY n t ht hn
  have hsubset : ((wordsLen (n * H)).filter fun w => (n : ℝ) * (m + t) ≤ f w) ⊆
      (wordsLen (n * H)).filter fun w => (n : ℝ) * t ≤ blockSum Y H n w := by
    intro w hw
    rw [Finset.mem_filter] at hw ⊢
    refine ⟨hw.1, ?_⟩
    have h1 := le_blockSum f hsub H h0 n w (length_of_mem_wordsLen hw.1)
    have h2 := blockSum_sub_const f (H : ℝ) m H n w
    simp only [Y]
    rw [h2]
    linarith [hw.2]
  have hc := Finset.card_le_card hsubset
  have hc' : (((wordsLen (n * H)).filter fun w => (n : ℝ) * (m + t) ≤ f w).card : ℝ) ≤
      (((wordsLen (n * H)).filter fun w => (n : ℝ) * t ≤ blockSum Y H n w).card : ℝ) := by
    exact_mod_cast hc
  have hpos : 0 < ((n : ℝ) * t) ^ 2 * 2 ^ H := by
    have : (0 : ℝ) < n := by exact_mod_cast hn
    positivity
  have hn0 : (0 : ℝ) < n := by exact_mod_cast hn
  have h3 : (((wordsLen (n * H)).filter fun w => (n : ℝ) * t ≤ blockSum Y H n w).card : ℝ) *
      (((n : ℝ) * t) ^ 2 * 2 ^ H) ≤ n * 2 ^ (n * H) * (2 ^ H * (2 * Mf * H) ^ 2) := by
    rw [← mul_assoc]
    refine le_trans hcheb ?_
    exact mul_le_mul_of_nonneg_left hV (by positivity)
  have h4 : 2 ^ (n * H) * ((2 * Mf * H) ^ 2 / (n * t ^ 2)) * (((n : ℝ) * t) ^ 2 * 2 ^ H) =
      n * 2 ^ (n * H) * (2 ^ H * (2 * Mf * H) ^ 2) := by
    field_simp
  refine le_trans hc' (le_of_mul_le_mul_right ?_ hpos)
  rw [h4]; exact h3

lemma abs_wavg_le (f : List Bool → ℝ) (Mf : ℝ) (hbd : ∀ w, |f w| ≤ Mf * w.length) (N : ℕ) :
    |wavg f N| ≤ Mf * N := by
  have hcard : ((wordsLen N).card : ℝ) = 2 ^ N := by rw [card_wordsLen]; push_cast; ring
  unfold wavg
  rw [abs_div, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ N), div_le_iff₀ (by positivity)]
  calc |∑ w ∈ wordsLen N, f w| ≤ ∑ w ∈ wordsLen N, |f w| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ w ∈ wordsLen N, Mf * N := Finset.sum_le_sum fun w hw => by
        have := hbd w; rwa [length_of_mem_wordsLen hw] at this
    _ = Mf * N * 2 ^ N := by rw [Finset.sum_const, nsmul_eq_mul, hcard]; ring

/-- Fekete: the mean rate `E f(U_N) / N` of a subadditive word
function converges to its infimum. -/
theorem wavg_rate (f : List Bool → ℝ) (hsub : ∀ x y, f (x ++ y) ≤ f x + f y) (Mf : ℝ)
    (hbd : ∀ w, |f w| ≤ Mf * w.length) :
    ∃ s : ℝ, (∀ N, 1 ≤ N → s ≤ wavg f N / N) ∧
      Filter.Tendsto (fun N : ℕ => wavg f N / N) Filter.atTop (nhds s) := by
  have hS : Subadditive (fun N => wavg f N) := fun a b => wavg_subadditive f hsub a b
  have hMf : 0 ≤ Mf := by
    have := hbd [true]; simp at this; linarith [abs_nonneg (f [true])]
  have hbdd : BddBelow (Set.range fun N : ℕ => wavg f N / N) := by
    refine ⟨-Mf, ?_⟩
    rintro _ ⟨N, rfl⟩
    rcases Nat.eq_zero_or_pos N with h | h
    · subst h; simp [hMf]
    · have h1 := abs_wavg_le f Mf hbd N
      have hN : (0 : ℝ) < N := by exact_mod_cast h
      rw [le_div_iff₀ hN]
      linarith [neg_abs_le (wavg f N)]
  exact ⟨hS.lim, fun N hN => hS.lim_le_div hbdd (by omega), hS.tendsto_lim hbdd⟩

/-- Counting words of length `a + b` by a property of their first `a`
letters. -/
lemma card_filter_take (a b : ℕ) (P : List Bool → Prop) [DecidablePred P] :
    (((wordsLen (a + b)).filter fun w => P (w.take a)).card : ℝ) =
      2 ^ b * ((wordsLen a).filter P).card := by
  classical
  have h := sum_wordsLen_add a b (fun w => if P (w.take a) then (1 : ℝ) else 0)
  simp only [Finset.sum_boole] at h
  have hin : ∀ u ∈ wordsLen a,
      (((wordsLen b).filter fun v => P ((u ++ v).take a)).card : ℝ) = if P u then 2 ^ b else 0 := by
    intro u hu
    have hu' := length_of_mem_wordsLen hu
    simp only [← hu', List.take_left']
    by_cases hP : P u
    · simp [hP, card_wordsLen]
    · simp [hP]
  rw [h, Finset.sum_congr rfl hin, ← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
  ring

/-- For a nonnegative subadditive
word function with `f ≤ M |w|` and mean rate `s` (its Fekete limit), the
fraction of words of length `N` with `f > (s + ε) N` tends to zero. -/
theorem subadd_upper_tail (f : List Bool → ℝ) (hsub : ∀ x y, f (x ++ y) ≤ f x + f y)
    (h0 : f [] = 0) (hnn : ∀ w, 0 ≤ f w) (Mf : ℝ) (hbd : ∀ w, |f w| ≤ Mf * w.length) (s : ℝ)
    (hs : Filter.Tendsto (fun N : ℕ => wavg f N / N) Filter.atTop (nhds s)) (ε : ℝ) (hε : 0 < ε) :
    ∀ θ : ℝ, 0 < θ → ∃ N0 : ℕ, ∀ N, N0 ≤ N →
      (((wordsLen N).filter fun w => (s + ε) * N < f w).card : ℝ) ≤ θ * 2 ^ N := by
  classical
  intro θ hθ
  have hMf : 0 ≤ Mf := by
    have := hbd [true]; simp at this; linarith [abs_nonneg (f [true])]
  have hs0 : 0 ≤ s := by
    refine ge_of_tendsto hs (Filter.Eventually.of_forall fun N => ?_)
    unfold wavg
    apply div_nonneg (div_nonneg (Finset.sum_nonneg fun w _ => hnn w) (by positivity))
    positivity
  -- a block length with mean rate below `s + ε/4`
  obtain ⟨H0, hH0⟩ := Filter.eventually_atTop.mp
    ((hs.eventually (gt_mem_nhds (show s < s + ε / 4 by linarith))))
  set H := H0 + 1
  have hH : wavg f H / H < s + ε / 4 := hH0 H (by omega)
  have hHpos : (0 : ℝ) < H := by positivity
  have hwH : wavg f H < (s + ε / 4) * H := by rwa [div_lt_iff₀ hHpos] at hH
  set t : ℝ := ε * H / 2
  have ht : 0 < t := by positivity
  set B : ℝ := (2 * Mf * H) ^ 2
  -- number of blocks needed
  obtain ⟨n0, hn0⟩ := exists_nat_gt (4 * Mf / ε + B / (θ * t ^ 2) + 1)
  refine ⟨n0 * H, fun N hN => ?_⟩
  set n := N / H
  set r := N % H
  have hNnr : N = n * H + r := by rw [mul_comm]; exact (Nat.div_add_mod N H).symm
  have hn : n0 ≤ n := by
    rw [Nat.le_div_iff_mul_le (by omega)]; exact hN
  have hn1 : 1 ≤ n := by
    have : (1 : ℝ) < n0 := by
      have := div_nonneg (div_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 4) hMf) hε.le) le_rfl
      have hBn : 0 ≤ B / (θ * t ^ 2) := by positivity
      have h4 : 0 ≤ 4 * Mf / ε := by positivity
      linarith
    have : 1 < n0 := by exact_mod_cast this
    omega
  have hnR : (n0 : ℝ) ≤ n := by exact_mod_cast hn
  have hrH : (r : ℝ) < H := by exact_mod_cast Nat.mod_lt N (by omega)
  -- words with a large value have a large prefix value
  have hsub' : ((wordsLen N).filter fun w => (s + ε) * N < f w) ⊆
      (wordsLen (n * H + r)).filter fun w => (n : ℝ) * (wavg f H + t) ≤ f (w.take (n * H)) := by
    intro w hw
    rw [Finset.mem_filter] at hw ⊢
    rw [← hNnr]
    refine ⟨hw.1, ?_⟩
    have hwl := length_of_mem_wordsLen hw.1
    have h1 := hsub (w.take (n * H)) (w.drop (n * H))
    rw [List.take_append_drop] at h1
    have h2 := hbd (w.drop (n * H))
    have hdl : ((w.drop (n * H)).length : ℝ) = r := by
      rw [List.length_drop, hwl]; push_cast [hNnr]; rw [Nat.cast_sub (by omega)]; push_cast; ring
    rw [hdl] at h2
    have h3 : f (w.drop (n * H)) ≤ Mf * H := by
      have := le_abs_self (f (w.drop (n * H)))
      nlinarith
    have hNR : (N : ℝ) = n * H + r := by exact_mod_cast hNnr
    have hnMf : 4 * Mf / ε < n := by
      linarith [hn0, hnR, show 0 ≤ B / (θ * t ^ 2) by positivity]
    have hnMf' : 4 * Mf < n * ε := by rwa [div_lt_iff₀ hε] at hnMf
    have key : (n : ℝ) * (wavg f H + t) ≤ (s + ε) * N - Mf * H := by
      rw [hNR]
      have : (n : ℝ) * wavg f H ≤ n * ((s + ε / 4) * H) :=
        mul_le_mul_of_nonneg_left hwH.le (by positivity)
      have hr0 : (0 : ℝ) ≤ r := by positivity
      have e1 : (n : ℝ) * (wavg f H + t) = n * wavg f H + n * ε * H / 2 := by simp only [t]; ring
      have e2 : 4 * Mf * H ≤ n * ε * H := mul_le_mul_of_nonneg_right hnMf'.le hHpos.le
      have e3 : 0 ≤ (s + ε) * r := mul_nonneg (by linarith) hr0
      have e4 : (n : ℝ) * ((s + ε / 4) * H) = n * H * s + n * ε * H / 4 := by ring
      have e5 : (s + ε) * (n * H + r) = n * H * s + n * ε * H + (s + ε) * r := by ring
      rw [e1, e5]
      linarith
    linarith [hw.2]
  have hc := Finset.card_le_card hsub'
  have hc' : (((wordsLen N).filter fun w => (s + ε) * N < f w).card : ℝ) ≤
      (((wordsLen (n * H + r)).filter fun w =>
        (n : ℝ) * (wavg f H + t) ≤ f (w.take (n * H))).card : ℝ) := by exact_mod_cast hc
  rw [card_filter_take (n * H) r (fun u => (n : ℝ) * (wavg f H + t) ≤ f u)] at hc'
  have hconc := subadd_upper_conc f hsub h0 Mf hbd H n hn1 t ht
  have hfin : (2 : ℝ) ^ r * (2 ^ (n * H) * (B / (n * t ^ 2))) ≤ θ * 2 ^ N := by
    rw [hNnr, pow_add, show (2 : ℝ) ^ r * (2 ^ (n * H) * (B / (n * t ^ 2))) =
      2 ^ (n * H) * 2 ^ r * (B / (n * t ^ 2)) by ring, mul_comm θ]
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    rw [div_le_iff₀ (by positivity)]
    have : B / (θ * t ^ 2) < n := by linarith [hn0, show (0 : ℝ) ≤ 4 * Mf / ε by positivity]
    rw [div_lt_iff₀ (by positivity)] at this
    nlinarith
  calc _ ≤ _ := hc'
    _ ≤ (2 : ℝ) ^ r * (2 ^ (n * H) * (B / (n * t ^ 2))) :=
        mul_le_mul_of_nonneg_left hconc (by positivity)
    _ ≤ _ := hfin

/-! ## The least and greatest finite entries of a product -/

section Spread

variable (A0 A1 : Fin d → Fin d → WithTop ℝ)

/-- The pairs of states with a finite entry in the product of `w`. -/
noncomputable def finPairs (w : List Bool) : Finset (Fin d × Fin d) := by
  classical exact Finset.univ.filter fun ij => ent A0 A1 ij.1 w ij.2 ≠ ⊤

/-- A finite entry as a real number. -/
noncomputable def entR (i : Fin d) (w : List Bool) (j : Fin d) : ℝ :=
  WithTop.untopD 0 (ent A0 A1 i w j)

/-- `a(w)`: the least finite entry (`0` when there is none). -/
noncomputable def minEnt (w : List Bool) : ℝ :=
  if h : (finPairs A0 A1 w).Nonempty then (finPairs A0 A1 w).inf' h fun ij => entR A0 A1 ij.1 w ij.2
  else 0

/-- `b(w)`: the greatest finite entry (`0` when there is none). -/
noncomputable def maxEnt (w : List Bool) : ℝ :=
  if h : (finPairs A0 A1 w).Nonempty then (finPairs A0 A1 w).sup' h fun ij => entR A0 A1 ij.1 w ij.2
  else 0

lemma mem_finPairs {w : List Bool} {i j : Fin d} : (i, j) ∈ finPairs A0 A1 w ↔ ent A0 A1 i w j ≠ ⊤ := by
  classical
  unfold finPairs; simp

lemma ent_eq_entR {i : Fin d} {w : List Bool} {j : Fin d} (h : ent A0 A1 i w j ≠ ⊤) :
    ent A0 A1 i w j = (entR A0 A1 i w j : WithTop ℝ) := by
  unfold entR
  obtain ⟨z, hz⟩ := WithTop.ne_top_iff_exists.mp h
  rw [← hz]; rfl

lemma minEnt_le {w : List Bool} {i j : Fin d} (h : ent A0 A1 i w j ≠ ⊤) :
    minEnt A0 A1 w ≤ entR A0 A1 i w j := by
  have hm : (i, j) ∈ finPairs A0 A1 w := (mem_finPairs A0 A1).mpr h
  unfold minEnt
  rw [dif_pos ⟨_, hm⟩]
  exact Finset.inf'_le (f := fun ij : Fin d × Fin d => entR A0 A1 ij.1 w ij.2) hm

lemma le_maxEnt {w : List Bool} {i j : Fin d} (h : ent A0 A1 i w j ≠ ⊤) :
    entR A0 A1 i w j ≤ maxEnt A0 A1 w := by
  have hm : (i, j) ∈ finPairs A0 A1 w := (mem_finPairs A0 A1).mpr h
  unfold maxEnt
  rw [dif_pos ⟨_, hm⟩]
  exact Finset.le_sup' (f := fun ij : Fin d × Fin d => entR A0 A1 ij.1 w ij.2) hm

/-- A finite entry of a product splits through a state with finite
entries on both sides. -/
lemma ent_append_split {x y : List Bool} {i j : Fin d} (h : ent A0 A1 i (x ++ y) j ≠ ⊤) :
    ∃ k, ent A0 A1 i x k ≠ ⊤ ∧ ent A0 A1 k y j ≠ ⊤ ∧
      entR A0 A1 i (x ++ y) j = entR A0 A1 i x k + entR A0 A1 k y j := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨i, Finset.mem_univ _⟩
  obtain ⟨k, -, hk⟩ := Finset.exists_mem_eq_inf _ hne fun k => ent A0 A1 i x k + ent A0 A1 k y j
  have he := ent_append A0 A1 i x y j
  rw [hk] at he
  have hsum : ent A0 A1 i x k + ent A0 A1 k y j ≠ ⊤ := by rw [← he]; exact h
  obtain ⟨h1, h2⟩ := WithTop.add_ne_top.mp hsum
  refine ⟨k, h1, h2, ?_⟩
  have := he
  rw [ent_eq_entR A0 A1 h, ent_eq_entR A0 A1 h1, ent_eq_entR A0 A1 h2] at this
  exact_mod_cast this

/-- `a` is superadditive on words with a finite entry. -/
lemma minEnt_append {x y : List Bool} (hxy : (finPairs A0 A1 (x ++ y)).Nonempty) :
    minEnt A0 A1 x + minEnt A0 A1 y ≤ minEnt A0 A1 (x ++ y) := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := by
    obtain ⟨⟨i, _⟩, _⟩ := hxy; exact ⟨i, Finset.mem_univ _⟩
  unfold minEnt
  rw [dif_pos hxy]
  apply Finset.le_inf'
  rintro ⟨i, j⟩ hij
  obtain ⟨k, h1, h2, heq⟩ := ent_append_split A0 A1 ((mem_finPairs A0 A1).mp hij)
  have := minEnt_le A0 A1 h1
  have := minEnt_le A0 A1 h2
  unfold minEnt at *
  rw [dif_pos ⟨_, (mem_finPairs A0 A1).mpr h1⟩] at *
  rw [dif_pos ⟨_, (mem_finPairs A0 A1).mpr h2⟩] at *
  simp only at heq ⊢
  linarith

/-- `b` is subadditive on words with a finite entry. -/
lemma maxEnt_append {x y : List Bool} (hxy : (finPairs A0 A1 (x ++ y)).Nonempty) :
    maxEnt A0 A1 (x ++ y) ≤ maxEnt A0 A1 x + maxEnt A0 A1 y := by
  unfold maxEnt
  rw [dif_pos hxy]
  apply Finset.sup'_le
  rintro ⟨i, j⟩ hij
  obtain ⟨k, h1, h2, heq⟩ := ent_append_split A0 A1 ((mem_finPairs A0 A1).mp hij)
  have b1 := le_maxEnt A0 A1 h1
  have b2 := le_maxEnt A0 A1 h2
  unfold maxEnt at b1 b2
  rw [dif_pos ⟨_, (mem_finPairs A0 A1).mpr h1⟩] at b1 ⊢
  rw [dif_pos ⟨_, (mem_finPairs A0 A1).mpr h2⟩] at b2 ⊢
  simp only at heq ⊢
  linarith

end Spread

/-! ## Window averaging -/

/-- The length-`H` window of `x` starting at position `t`. -/
def window (x : List Bool) (t H : ℕ) : List Bool :=
  (x.drop t).take H

/-- A subadditive word function is bounded by its consecutive length-`H`
blocks and the short tail. -/
lemma sub_blocks (f : List Bool → ℝ) (hsub : ∀ x y, f (x ++ y) ≤ f x + f y) (H : ℕ)
    (hH : 1 ≤ H) : ∀ (n : ℕ) (y : List Bool), y.length = n →
      f y ≤ ∑ j ∈ Finset.range (y.length / H), f (window y (j * H) H) +
        f (y.drop (y.length / H * H)) := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro y hy
    by_cases hlt : y.length < H
    · rw [Nat.div_eq_of_lt hlt]; simp
    · have hl : (y.drop H).length = y.length - H := List.length_drop
      have hq : y.length / H = (y.drop H).length / H + 1 := by
        rw [hl]; exact Nat.div_eq_sub_div (by omega) (by omega)
      have h := ih (y.length - H) (by omega) (y.drop H) hl
      have hs := hsub (y.take H) (y.drop H)
      rw [List.take_append_drop] at hs
      rw [hq, Finset.sum_range_succ']
      have hwin : ∀ j : ℕ, window y ((j + 1) * H) H = window (y.drop H) (j * H) H := by
        intro j
        simp only [window, List.drop_drop]
        congr 2; ring
      have htail : y.drop (((y.drop H).length / H + 1) * H) =
          (y.drop H).drop ((y.drop H).length / H * H) := by
        rw [List.drop_drop]; congr 1; ring
      simp only [hwin, htail]
      have h0 : window y (0 * H) H = y.take H := by simp [window]
      rw [h0]
      linarith

/-- Reindexing the windows by offset class modulo `H`. -/
lemma sum_windows_by_offset (F : ℕ → ℝ) (H L : ℕ) (hH : 1 ≤ H) :
    ∑ o ∈ Finset.range H, ∑ j ∈ Finset.range ((L - o) / H), F (o + j * H) =
      ∑ t ∈ Finset.range (L + 1 - H), F t := by
  rw [Finset.sum_sigma']
  refine Finset.sum_bij' (fun p _ => p.1 + p.2 * H) (fun t _ => ⟨t % H, t / H⟩) ?_ ?_ ?_ ?_ ?_
  · intro p hp
    simp only [Finset.mem_sigma, Finset.mem_range] at hp ⊢
    obtain ⟨h1, h2⟩ := hp
    have h3 : (p.2 + 1) * H ≤ L - p.1 := (Nat.le_div_iff_mul_le (by omega)).mp h2
    have : (p.2 + 1) * H = p.2 * H + H := by ring
    omega
  · intro t ht
    simp only [Finset.mem_sigma, Finset.mem_range] at ht ⊢
    refine ⟨Nat.mod_lt _ (by omega), ?_⟩
    apply (Nat.le_div_iff_mul_le (by omega)).mpr
    show (t / H + 1) * H ≤ L - t % H
    have := Nat.div_add_mod t H
    have : (t / H + 1) * H = H * (t / H) + H := by ring
    omega
  · intro p hp
    simp only [Finset.mem_sigma, Finset.mem_range] at hp
    have h1 : (p.1 + p.2 * H) % H = p.1 := by
      rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hp.1]
    have h2 : (p.1 + p.2 * H) / H = p.2 := by
      rw [Nat.add_mul_div_right _ _ (by omega), Nat.div_eq_of_lt hp.1, zero_add]
    ext <;> simp [h1, h2]
  · intro t _
    simp only
    exact Nat.mod_add_div' t H
  · intro p _
    rfl

/-- Deterministic half: a subadditive word function,
bounded by `M |x| + c`, is at most the average of its length-`H` window
values up to `2 (M H + c)`. -/
theorem window_average (f : List Bool → ℝ) (hsub : ∀ x y, f (x ++ y) ≤ f x + f y)
    (M c : ℝ) (hM : 0 ≤ M) (hb : ∀ x, f x ≤ M * x.length + c) (H : ℕ) (hH : 1 ≤ H)
    (x : List Bool) :
    H * f x ≤ ∑ t ∈ Finset.range (x.length + 1 - H), f (window x t H) +
      H * (2 * M * H + 2 * c) := by
  have hoff : ∀ o < H, f x ≤ ∑ j ∈ Finset.range ((x.length - o) / H),
      f (window x (o + j * H) H) + (2 * M * H + 2 * c) := by
    intro o ho
    have hs := hsub (x.take o) (x.drop o)
    rw [List.take_append_drop] at hs
    have hb1 := hb (x.take o)
    have hlo : ((x.take o).length : ℝ) ≤ H := by
      have : (x.take o).length ≤ o := by simp [List.length_take]
      exact_mod_cast (by omega : (x.take o).length ≤ H)
    have hblk := sub_blocks f hsub H hH _ (x.drop o) rfl
    have hld : (x.drop o).length = x.length - o := List.length_drop
    rw [hld] at hblk
    have hwin : ∀ j : ℕ, window (x.drop o) (j * H) H = window x (o + j * H) H := by
      intro j; simp [window, List.drop_drop]
    simp only [hwin] at hblk
    have hb2 := hb ((x.drop o).drop ((x.length - o) / H * H))
    have htl : (((x.drop o).drop ((x.length - o) / H * H)).length : ℝ) ≤ H := by
      have h1 : ((x.drop o).drop ((x.length - o) / H * H)).length =
          (x.length - o) - (x.length - o) / H * H := by
        simp [List.length_drop]; omega
      have h2 := Nat.div_add_mod' (x.length - o) H
      have h3 := Nat.mod_lt (x.length - o) (show 0 < H by omega)
      have : ((x.drop o).drop ((x.length - o) / H * H)).length ≤ H := by
        rw [h1]; omega
      exact_mod_cast this
    have hMH1 : M * ((x.take o).length : ℝ) ≤ M * H := mul_le_mul_of_nonneg_left hlo hM
    have hMH2 : M * (((x.drop o).drop ((x.length - o) / H * H)).length : ℝ) ≤ M * H :=
      mul_le_mul_of_nonneg_left htl hM
    linarith
  have hsum : ∑ o ∈ Finset.range H, f x ≤ ∑ o ∈ Finset.range H,
      (∑ j ∈ Finset.range ((x.length - o) / H), f (window x (o + j * H) H) +
        (2 * M * H + 2 * c)) :=
    Finset.sum_le_sum fun o ho => hoff o (Finset.mem_range.mp ho)
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Finset.sum_add_distrib,
    Finset.sum_const, Finset.card_range, nsmul_eq_mul,
    sum_windows_by_offset (fun t => f (window x t H)) H x.length hH] at hsum
  linarith

/-! ## Affine permutations of residues -/

/-- `v ↦ (Q v + k) mod 2^F` permutes the residues below `2^F` when `Q`
is odd, so the target's `F` low bits above `R0` are exactly uniform. -/
lemma affine_perm_card (Q k F : ℕ) (hQ : Q % 2 = 1) (P : ℕ → Prop) [DecidablePred P] :
    ((Finset.range (2 ^ F)).filter fun v => P ((Q * v + k) % 2 ^ F)).card =
      ((Finset.range (2 ^ F)).filter P).card := by
  set g : ℕ → ℕ := fun v => (Q * v + k) % 2 ^ F with hg
  have h2Q : Nat.Coprime 2 Q := (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr (by omega)
  have hcop : Nat.gcd (2 ^ F) Q = 1 := Nat.Coprime.pow_left F h2Q
  have hinj : Set.InjOn g (Finset.range (2 ^ F) : Set ℕ) := by
    intro v hv v' hv' h
    simp only [Finset.coe_range, Set.mem_Iio] at hv hv'
    have h1 : Q * v + k ≡ Q * v' + k [MOD 2 ^ F] := h
    have h2 : Q * v ≡ Q * v' [MOD 2 ^ F] := Nat.ModEq.add_right_cancel' k h1
    have h3 : v ≡ v' [MOD 2 ^ F] := Nat.ModEq.cancel_left_of_coprime hcop h2
    unfold Nat.ModEq at h3
    rwa [Nat.mod_eq_of_lt hv, Nat.mod_eq_of_lt hv'] at h3
  have himage : (Finset.range (2 ^ F)).image g = Finset.range (2 ^ F) := by
    apply Finset.eq_of_subset_of_card_le
    · intro y hy
      obtain ⟨v, -, rfl⟩ := Finset.mem_image.mp hy
      exact Finset.mem_range.mpr (Nat.mod_lt _ (by positivity))
    · rw [Finset.card_image_of_injOn hinj]
  have hinj' : Set.InjOn g (((Finset.range (2 ^ F)).filter fun v => P (g v)) : Set ℕ) :=
    fun v hv v' hv' h => hinj (Finset.mem_filter.mp hv).1 (Finset.mem_filter.mp hv').1 h
  rw [← Finset.card_image_of_injOn hinj', ← Finset.filter_image, himage]

/-! ## Concentration and the variance identity -/

/-- For a variable in `[0, M]` with mean at least `s ≥ 0`,
the probability `p` of values below `s - ε` and the probability `q` of
values above `s + η` satisfy `p (ε + η) ≤ η + M q`. -/
lemma low_tail_bound {ι : Type} (S : Finset ι) (w x : ι → ℝ) (M s ε η : ℝ)
    (hw : ∀ k ∈ S, 0 ≤ w k) (hsum : ∑ k ∈ S, w k = 1) (hxM : ∀ k ∈ S, x k ≤ M)
    (hs : 0 ≤ s) (hε : 0 ≤ ε) (hη : 0 ≤ η) (hmean : s ≤ ∑ k ∈ S, w k * x k) :
    (∑ k ∈ S.filter (fun k => x k < s - ε), w k) * (ε + η) ≤
      η + M * ∑ k ∈ S.filter (fun k => s + η < x k), w k := by
  classical
  have hpt : ∀ k ∈ S, w k * x k ≤ w k * (s + η) -
      (if x k < s - ε then w k else 0) * (ε + η) + M * (if s + η < x k then w k else 0) := by
    intro k hk
    have hwk := hw k hk
    have hxk := hxM k hk
    by_cases h1 : x k < s - ε
    · have h2 : ¬ s + η < x k := by intro h; linarith
      simp only [h1, h2, if_true, if_false, mul_zero, add_zero]
      nlinarith
    · simp only [h1, if_false, zero_mul, sub_zero]
      by_cases h2 : s + η < x k
      · simp only [h2, if_true]
        nlinarith
      · simp only [h2, if_false, mul_zero, add_zero]
        have : x k ≤ s + η := not_lt.mp h2
        nlinarith
  have htot := Finset.sum_le_sum hpt
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.mul_sum,
    ← Finset.sum_mul, hsum, ← Finset.sum_filter, ← Finset.sum_filter] at htot
  linarith

/-- The sum of a vector's squared deviations from its mean. -/
noncomputable def sqDev {r : ℕ} (z : Fin r → ℝ) : ℝ :=
  ∑ i, (z i - (∑ j, z j) / r) ^ 2

/-- In a transitive permutation group, every point is carried to each
point by the same number of elements, so `∑_g f(g i) = c ∑_j f j`. -/
lemma sum_transitive {r : ℕ} (G : Subgroup (Equiv.Perm (Fin r))) [Fintype G]
    (htr : ∀ i j : Fin r, ∃ g ∈ G, g i = j) (i : Fin r) (f : Fin r → ℝ) :
    ∃ c : ℕ, ∑ g : G, f ((g : Equiv.Perm (Fin r)) i) = c * ∑ j, f j := by
  classical
  have hfib : ∀ j : Fin r, (Finset.univ.filter fun g : G => (g : Equiv.Perm (Fin r)) i = j).card =
      (Finset.univ.filter fun g : G => (g : Equiv.Perm (Fin r)) i = i).card := by
    intro j
    obtain ⟨g0, hg0, hg0i⟩ := htr i j
    refine Finset.card_bij (fun g _ => ⟨g0⁻¹ * g, G.mul_mem (G.inv_mem hg0) g.2⟩) ?_ ?_ ?_
    · intro g hg
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hg ⊢
      simp [Equiv.Perm.mul_apply, hg, ← hg0i]
    · intro g1 _ g2 _ h
      simp only [Subtype.mk.injEq, mul_right_inj] at h
      exact Subtype.ext h
    · intro h hh
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hh
      refine ⟨⟨g0 * h, G.mul_mem hg0 h.2⟩, ?_, ?_⟩
      · simp [Equiv.Perm.mul_apply, hh, hg0i]
      · apply Subtype.ext; simp
  refine ⟨(Finset.univ.filter fun g : G => (g : Equiv.Perm (Fin r)) i = i).card, ?_⟩
  rw [← Finset.sum_fiberwise_of_maps_to (g := fun g : G => (g : Equiv.Perm (Fin r)) i)
    (t := Finset.univ) (fun _ _ => Finset.mem_univ _), Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Finset.sum_congr rfl (g := fun _ => f j) (fun g hg => by rw [(Finset.mem_filter.mp hg).2]),
    Finset.sum_const, hfib j, nsmul_eq_mul]

/-- The variance identity behind (U): composing with a
uniformly chosen element of a transitive group adds the squared
deviations, `∑_g Var(a + b ∘ g) = |G| (Var a + Var b)`. -/
theorem sqDev_transitive {r : ℕ} (G : Subgroup (Equiv.Perm (Fin r))) [Fintype G]
    (htr : ∀ i j : Fin r, ∃ g ∈ G, g i = j) (a b : Fin r → ℝ) :
    ∑ g : G, sqDev (fun i => a i + b ((g : Equiv.Perm (Fin r)) i)) =
      Fintype.card G * (sqDev a + sqDev b) := by
  classical
  set ma := (∑ j, a j) / r
  set mb := (∑ j, b j) / r
  have hperm : ∀ g : Equiv.Perm (Fin r), ∑ j, b (g j) = ∑ j, b j :=
    fun g => Equiv.sum_comp g b
  have hpt : ∀ g : G, sqDev (fun i => a i + b ((g : Equiv.Perm (Fin r)) i)) =
      sqDev a + sqDev b + 2 * ∑ i, (a i - ma) * (b ((g : Equiv.Perm (Fin r)) i) - mb) := by
    intro g
    unfold sqDev
    rw [Finset.sum_add_distrib, hperm]
    have hb : ∑ i, (b ((g : Equiv.Perm (Fin r)) i) - (∑ j, b j) / r) ^ 2 =
        ∑ i, (b i - (∑ j, b j) / r) ^ 2 :=
      Equiv.sum_comp (g : Equiv.Perm (Fin r)) (fun i => (b i - (∑ j, b j) / r) ^ 2)
    have e : ∀ i, (a i + b ((g : Equiv.Perm (Fin r)) i) - (∑ j, a j + ∑ j, b j) / r) ^ 2 =
        (a i - ma) ^ 2 + (b ((g : Equiv.Perm (Fin r)) i) - mb) ^ 2 +
          2 * ((a i - ma) * (b ((g : Equiv.Perm (Fin r)) i) - mb)) := by
      intro i; simp only [ma, mb]; rw [add_div]; ring
    rw [Finset.sum_congr rfl (fun i _ => e i), Finset.sum_add_distrib, Finset.sum_add_distrib,
      hb, Finset.mul_sum]
  rw [Finset.sum_congr rfl fun g _ => hpt g, Finset.sum_add_distrib, Finset.sum_const,
    Finset.card_univ, nsmul_eq_mul, ← Finset.mul_sum, Finset.sum_comm]
  have hcross : ∀ i : Fin r, ∑ g : G, (a i - ma) * (b ((g : Equiv.Perm (Fin r)) i) - mb) = 0 := by
    intro i
    rw [← Finset.mul_sum]
    obtain ⟨c, hc⟩ := sum_transitive G htr i (fun j => b j - mb)
    rw [hc, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul]
    rcases Nat.eq_zero_or_pos r with hr | hr
    · subst hr; simp
    · have : (r : ℝ) * mb = ∑ j, b j := by
        simp only [mb]; field_simp
      rw [this]; ring
  rw [Finset.sum_congr rfl fun i _ => hcross i]
  simp

/-! ## Top windows of an affine progression are nearly uniform -/

/-- A set of naturals whose elements pairwise differ by less than `w`
(in the sense below) has at most `w` elements. -/
lemma card_le_of_spread (S : Finset ℕ) (w : ℕ) (hS : ∀ a ∈ S, ∀ b ∈ S, a ≤ b → b - a < w) :
    S.card ≤ w := by
  rcases S.eq_empty_or_nonempty with h | h
  · simp [h]
  · set m := S.min' h
    have hsub : S ⊆ Finset.Ico m (m + w) := by
      intro b hb
      have hmb : m ≤ b := S.min'_le b hb
      have := hS m (S.min'_mem h) b hb hmb
      simp only [Finset.mem_Ico]; omega
    calc S.card ≤ (Finset.Ico m (m + w)).card := Finset.card_le_card hsub
      _ = w := by simp

/-- For `v` uniform below `V`, the residue modulo `N` of
`floor((A + Q v)/D)` is within `2 V Q/D + 2 (N+2)(D/Q + 1)` of uniform in
total (`ℓ¹`) deviation of the counts. -/
theorem top_window_tv (A Q D V N : ℕ) (hQ : 0 < Q) (hD : 0 < D) (hN : 0 < N) :
    ∑ j ∈ Finset.range N,
      |(((Finset.range V).filter fun v => (A + Q * v) / D % N = j).card : ℝ) - V / N| ≤
        2 * V * Q / D + 2 * (N + 2) * ((D : ℝ) / Q + 1) := by
  classical
  set hv : ℕ → ℕ := fun v => (A + Q * v) / D with hhv
  set c : ℕ → ℕ := fun j => ((Finset.range V).filter fun v => hv v % N = j).card with hc
  have hQr : (0 : ℝ) < Q := by exact_mod_cast hQ
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  -- fibers of `hv` have at most `(D - 1)/Q + 1` points
  have hfib : ∀ y, ((Finset.range V).filter fun v => hv v = y).card ≤ (D - 1) / Q + 1 := by
    intro y
    apply card_le_of_spread
    intro a ha b hb hab
    simp only [Finset.mem_filter, hhv] at ha hb
    have h1 := Nat.div_mul_le_self (A + Q * a) D
    have h2 := Nat.lt_div_mul_add (a := A + Q * b) hD
    rw [ha.2] at h1; rw [hb.2] at h2
    have h3 : Q * (b - a) < D := by
      have : Q * b = Q * a + Q * (b - a) := by rw [← Nat.mul_add]; congr 1; omega
      omega
    have h4 : b - a ≤ (D - 1) / Q := by
      rw [Nat.le_div_iff_mul_le hQ]
      have : (b - a) * Q = Q * (b - a) := by ring
      omega
    omega
  -- the values of `hv` lie in an interval of length `Q V / D + 1`
  set h0 := A / D
  set h1 := (A + Q * V) / D
  have hrange : ∀ v < V, h0 ≤ hv v ∧ hv v ≤ h1 := by
    intro v hv'
    exact ⟨Nat.div_le_div_right (by nlinarith), Nat.div_le_div_right (by nlinarith)⟩
  have hspan : ((h1 - h0 : ℕ) : ℝ) ≤ Q * V / D + 1 := by
    have e1 : (h1 : ℝ) ≤ (A + Q * V : ℝ) / D := by
      have := Nat.cast_div_le (α := ℝ) (m := A + Q * V) (n := D)
      push_cast at this; exact this
    have e2 : (A : ℝ) / D - 1 < h0 := by
      have := Nat.lt_div_mul_add (a := A) hD
      have h' : (A : ℝ) < (h0 : ℝ) * D + D := by exact_mod_cast this
      rw [div_sub_one hDr.ne', div_lt_iff₀ hDr]; linarith
    have hle : h0 ≤ h1 := Nat.div_le_div_right (by nlinarith)
    rw [Nat.cast_sub hle]
    have : (A + Q * V : ℝ) / D = A / D + Q * V / D := by ring
    linarith
  -- each residue class meets the interval in at most `(h1 - h0)/N + 1` points
  have hres : ∀ j, ((Finset.Icc h0 h1).filter fun y => y % N = j).card ≤ (h1 - h0) / N + 1 := by
    intro j
    have hmaps : ∀ y ∈ (Finset.Icc h0 h1).filter (fun y => y % N = j),
        (y - h0) / N ∈ Finset.range ((h1 - h0) / N + 1) := by
      intro y hy
      simp only [Finset.mem_filter, Finset.mem_Icc] at hy
      exact Finset.mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (by omega)))
    have hinj : Set.InjOn (fun y => (y - h0) / N)
        (((Finset.Icc h0 h1).filter fun y => y % N = j) : Set ℕ) := by
      intro y hy y' hy' heq
      simp only [Finset.coe_filter, Finset.mem_Icc, Set.mem_setOf_eq] at hy hy'
      simp only at heq
      have hm : (y - h0) % N = (y' - h0) % N := by
        have h1' : (y - h0 + h0) % N = (y' - h0 + h0) % N := by
          rw [Nat.sub_add_cancel hy.1.1, Nat.sub_add_cancel hy'.1.1, hy.2, hy'.2]
        exact Nat.ModEq.add_right_cancel' h0 h1'
      have := Nat.div_add_mod (y - h0) N
      have := Nat.div_add_mod (y' - h0) N
      rw [heq, hm] at *
      omega
    have := Finset.card_le_card_of_injOn _ hmaps hinj
    simpa using this
  -- each residue count is at most `V/N + δ`
  have hcj : ∀ j, (c j : ℝ) ≤ V / N + (Q * V / (D * N) + (1 / N + 1) * ((D : ℝ) / Q + 1)) := by
    intro j
    have hmapsj : ∀ v ∈ (Finset.range V).filter (fun v => hv v % N = j),
        hv v ∈ (Finset.Icc h0 h1).filter (fun y => y % N = j) := by
      intro v hv'
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Icc] at hv' ⊢
      exact ⟨hrange v hv'.1, hv'.2⟩
    have hsum := Finset.card_eq_sum_card_fiberwise hmapsj
    have hle : c j ≤ ((h1 - h0) / N + 1) * ((D - 1) / Q + 1) := by
      simp only [hc]
      rw [hsum]
      calc ∑ y ∈ (Finset.Icc h0 h1).filter (fun y => y % N = j),
            (((Finset.range V).filter fun v => hv v % N = j).filter fun v => hv v = y).card
          ≤ ∑ y ∈ (Finset.Icc h0 h1).filter (fun y => y % N = j), ((D - 1) / Q + 1) := by
            refine Finset.sum_le_sum fun y _ => le_trans (Finset.card_le_card ?_) (hfib y)
            intro v hv'
            simp only [Finset.mem_filter] at hv' ⊢
            exact ⟨hv'.1.1, hv'.2⟩
        _ = ((Finset.Icc h0 h1).filter (fun y => y % N = j)).card * ((D - 1) / Q + 1) := by
            rw [Finset.sum_const, smul_eq_mul]
        _ ≤ ((h1 - h0) / N + 1) * ((D - 1) / Q + 1) := Nat.mul_le_mul_right _ (hres j)
    have hq1 : (((h1 - h0) / N : ℕ) : ℝ) ≤ (Q * V / D + 1) / N := by
      calc (((h1 - h0) / N : ℕ) : ℝ) ≤ ((h1 - h0 : ℕ) : ℝ) / N := Nat.cast_div_le
        _ ≤ (Q * V / D + 1) / N := div_le_div_of_nonneg_right hspan hNr.le
    have hq2 : (((D - 1) / Q : ℕ) : ℝ) ≤ D / Q := by
      calc (((D - 1) / Q : ℕ) : ℝ) ≤ ((D - 1 : ℕ) : ℝ) / Q := Nat.cast_div_le
        _ ≤ D / Q := div_le_div_of_nonneg_right (by exact_mod_cast Nat.sub_le D 1) hQr.le
    have hle' : (c j : ℝ) ≤ ((Q * V / D + 1) / N + 1) * (D / Q + 1) := by
      have : (c j : ℝ) ≤ ((((h1 - h0) / N : ℕ) : ℝ) + 1) * ((((D - 1) / Q : ℕ) : ℝ) + 1) := by
        exact_mod_cast hle
      refine le_trans this (mul_le_mul (by linarith) (by linarith) (by positivity)
        (by positivity))
    have e : ((Q * V / D + 1) / N + 1) * ((D : ℝ) / Q + 1) =
        V / N + (Q * V / (D * N) + (1 / N + 1) * ((D : ℝ) / Q + 1)) := by
      field_simp; ring
    linarith
  -- the counts sum to `V`
  have htot : ∑ j ∈ Finset.range N, (c j : ℝ) = V := by
    have hmaps : ∀ v ∈ Finset.range V, hv v % N ∈ Finset.range N :=
      fun v _ => Finset.mem_range.mpr (Nat.mod_lt _ hN)
    have := Finset.card_eq_sum_card_fiberwise hmaps
    simp only [Finset.card_range] at this
    simp only [hc]
    exact_mod_cast this.symm
  have habs2 : ∀ j, |(c j : ℝ) - V / N| = 2 * max ((c j : ℝ) - V / N) 0 - ((c j : ℝ) - V / N) := by
    intro j
    rcases le_total 0 ((c j : ℝ) - V / N) with h0' | h0'
    · rw [abs_of_nonneg h0', max_eq_left h0']; ring
    · rw [abs_of_nonpos h0', max_eq_right h0']; ring
  have hzero : ∑ j ∈ Finset.range N, ((c j : ℝ) - V / N) = 0 := by
    rw [Finset.sum_sub_distrib, htot, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    field_simp; ring
  show ∑ j ∈ Finset.range N, |(c j : ℝ) - V / N| ≤ _
  rw [Finset.sum_congr rfl fun j _ => habs2 j, Finset.sum_sub_distrib, hzero, sub_zero,
    ← Finset.mul_sum]
  have hmax : ∑ j ∈ Finset.range N, max ((c j : ℝ) - V / N) 0 ≤
      N * (Q * V / (D * N) + (1 / N + 1) * ((D : ℝ) / Q + 1)) := by
    have := Finset.sum_le_sum fun j (_ : j ∈ Finset.range N) =>
      max_le (show (c j : ℝ) - V / N ≤ Q * V / (D * N) + (1 / N + 1) * ((D : ℝ) / Q + 1) by
        linarith [hcj j]) (by positivity)
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
    exact this
  have e : 2 * (N * (Q * V / (D * N) + (1 / N + 1) * ((D : ℝ) / Q + 1))) =
      2 * V * Q / D + 2 * (N + 1) * ((D : ℝ) / Q + 1) := by
    field_simp; ring
  have hDQ : 0 ≤ (D : ℝ) / Q + 1 := by positivity
  nlinarith

/-! ## The lower tail of a subadditive word function -/

/-- With the Fekete limit `s` as a lower bound for
every mean rate, the fraction of words of length `N` with
`f < (s - ε) N` tends to zero; together with `subadd_upper_tail`, `f/N`
converges to `s` in probability. -/
theorem subadd_lower_tail (f : List Bool → ℝ) (hsub : ∀ x y, f (x ++ y) ≤ f x + f y)
    (h0 : f [] = 0) (hnn : ∀ w, 0 ≤ f w) (Mf : ℝ) (hbd : ∀ w, |f w| ≤ Mf * w.length) (s : ℝ)
    (hlow : ∀ N, 1 ≤ N → s ≤ wavg f N / N)
    (hs : Filter.Tendsto (fun N : ℕ => wavg f N / N) Filter.atTop (nhds s)) (ε : ℝ) (hε : 0 < ε) :
    ∀ θ : ℝ, 0 < θ → ∃ N0 : ℕ, ∀ N, N0 ≤ N →
      (((wordsLen N).filter fun w => f w < (s - ε) * N).card : ℝ) ≤ θ * 2 ^ N := by
  classical
  intro θ hθ
  have hMf : 0 ≤ Mf := by
    have := hbd [true]; simp at this; linarith [abs_nonneg (f [true])]
  have hs0 : 0 ≤ s := by
    refine ge_of_tendsto hs (Filter.Eventually.of_forall fun N => ?_)
    unfold wavg
    apply div_nonneg (div_nonneg (Finset.sum_nonneg fun w _ => hnn w) (by positivity))
    positivity
  set η := θ * ε / 2
  have hη : 0 < η := by positivity
  obtain ⟨N1, hN1⟩ := subadd_upper_tail f hsub h0 hnn Mf hbd s hs η hη
    (θ * ε / (2 * (Mf + 1))) (by positivity)
  refine ⟨N1 + 1, fun N hN => ?_⟩
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have h2N : (0 : ℝ) < 2 ^ N := by positivity
  have hcard : ((wordsLen N).card : ℝ) = 2 ^ N := by rw [card_wordsLen]; push_cast; ring
  have hfilt1 : (wordsLen N).filter (fun w => f w / N < s - ε) =
      (wordsLen N).filter (fun w => f w < (s - ε) * N) :=
    Finset.filter_congr fun w _ => by rw [div_lt_iff₀ hNpos]
  have hfilt2 : (wordsLen N).filter (fun w => s + η < f w / N) =
      (wordsLen N).filter (fun w => (s + η) * N < f w) :=
    Finset.filter_congr fun w _ => by rw [lt_div_iff₀ hNpos]
  have e : ∑ w ∈ wordsLen N, 1 / 2 ^ N * (f w / N) = wavg f N / N := by
    unfold wavg; rw [Finset.sum_div, Finset.sum_div]
    exact Finset.sum_congr rfl fun w _ => by ring
  have hlt := low_tail_bound (wordsLen N) (fun _ => 1 / 2 ^ N) (fun w => f w / N) Mf s ε η
    (fun _ _ => by positivity) (by rw [Finset.sum_const, nsmul_eq_mul, hcard]; field_simp)
    (fun w hw => by
      have hl := length_of_mem_wordsLen hw
      have := hbd w
      rw [hl] at this
      rw [div_le_iff₀ hNpos]
      linarith [le_abs_self (f w)])
    hs0 hε.le hη.le (by rw [e]; exact hlow N (by omega))
  simp only [Finset.sum_const, nsmul_eq_mul, hfilt1, hfilt2] at hlt
  have hup := hN1 N (by omega)
  set cl := (((wordsLen N).filter fun w => f w < (s - ε) * N).card : ℝ)
  set cu := (((wordsLen N).filter fun w => (s + η) * N < f w).card : ℝ)
  have hMfθ : Mf * (θ * ε / (2 * (Mf + 1))) ≤ θ * ε / 2 := by
    rw [mul_div_assoc', div_le_div_iff₀ (by positivity) (by norm_num)]
    nlinarith [mul_pos hθ hε]
  have h1 : cl / 2 ^ N * (ε + η) ≤ θ * ε := by
    have hcu : Mf * (cu * (1 / 2 ^ N)) ≤ Mf * (θ * ε / (2 * (Mf + 1))) := by
      apply mul_le_mul_of_nonneg_left _ hMf
      rw [mul_one_div, div_le_iff₀ h2N]; exact hup
    have : cl * (1 / 2 ^ N) = cl / 2 ^ N := by ring
    rw [← this]
    simp only [η] at hlt hcu hMfθ ⊢
    linarith
  have h2 : cl / 2 ^ N ≤ θ := by
    by_contra hc
    push_neg at hc
    have : θ * (ε + η) < cl / 2 ^ N * (ε + η) := mul_lt_mul_of_pos_right hc (by positivity)
    nlinarith
  rwa [div_le_iff₀ h2N] at h2

/-- The squared deviation is invariant under relabelling the coordinates. -/
lemma sqDev_perm {r : ℕ} (v : Fin r → ℝ) (σ : Equiv.Perm (Fin r)) :
    sqDev (fun i => v (σ i)) = sqDev v := by
  unfold sqDev
  rw [Equiv.sum_comp σ (fun j => v j)]
  exact Equiv.sum_comp σ (fun i => (v i - (∑ j, v j) / r) ^ 2)

/-- One random junction ((U)): after any fixed relabelling `τ`,
a uniformly chosen element of a transitive group adds the squared
deviations. -/
theorem sqDev_junction {r : ℕ} (G : Subgroup (Equiv.Perm (Fin r))) [Fintype G]
    (htr : ∀ i j : Fin r, ∃ g ∈ G, g i = j) (a b : Fin r → ℝ) (τ : Equiv.Perm (Fin r)) :
    ∑ g : G, sqDev (fun i => a i + b (((g : Equiv.Perm (Fin r)) * τ) i)) =
      Fintype.card G * (sqDev a + sqDev b) := by
  have h1 : ∀ g : G, sqDev (fun i => a i + b (((g : Equiv.Perm (Fin r)) * τ) i)) =
      sqDev (fun i => a (τ⁻¹ i) + b ((g : Equiv.Perm (Fin r)) i)) := by
    intro g
    rw [← sqDev_perm (fun i => a (τ⁻¹ i) + b ((g : Equiv.Perm (Fin r)) i)) τ]
    congr 1
    funext i
    simp
  simp_rw [h1]
  rw [sqDev_transitive G htr (fun i => a (τ⁻¹ i)) b, sqDev_perm a τ⁻¹]

/-- The range of a vector is controlled by its squared deviation:
`(v_i - v_j)^2 ≤ 2 Var(v)`. -/
lemma sq_sub_le_sqDev {r : ℕ} (v : Fin r → ℝ) (i j : Fin r) : (v i - v j) ^ 2 ≤ 2 * sqDev v := by
  classical
  unfold sqDev
  set m := (∑ k, v k) / r
  by_cases hij : i = j
  · subst hij; simp only [sub_self, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow]
    positivity
  · have h2 : (v i - m) ^ 2 + (v j - m) ^ 2 ≤ ∑ k, (v k - m) ^ 2 := by
      rw [← Finset.sum_pair (f := fun k => (v k - m) ^ 2) hij]
      exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun _ _ _ => sq_nonneg _)
    nlinarith [sq_nonneg (v i + v j - 2 * m)]

/-- The composed lineage vector `Z` of pieces `b_0, ..., b_n` with piece
permutations `π_k` and junctions `g_1, ..., g_n`:
`Z = b_0 + Z_tail ∘ (g_1 π_0)`. -/
noncomputable def junctionSum {r : ℕ} (G : Subgroup (Equiv.Perm (Fin r))) :
    (n : ℕ) → (Fin (n + 1) → Fin r → ℝ) → (Fin (n + 1) → Equiv.Perm (Fin r)) → (Fin n → G) →
      Fin r → ℝ
  | 0, b, _, _ => b 0
  | n + 1, b, π, g => fun i =>
      b 0 i + junctionSum G n (fun k => b k.succ) (fun k => π k.succ) (fun k => g k.succ)
        (((g 0 : Equiv.Perm (Fin r)) * π 0) i)

/-- Averaged over independent uniform junctions in a
transitive group, the squared deviations of the pieces add. -/
theorem junctionSum_sqDev {r : ℕ} (G : Subgroup (Equiv.Perm (Fin r))) [Fintype G]
    (htr : ∀ i j : Fin r, ∃ g ∈ G, g i = j) :
    ∀ (n : ℕ) (b : Fin (n + 1) → Fin r → ℝ) (π : Fin (n + 1) → Equiv.Perm (Fin r)),
      ∑ g : Fin n → G, sqDev (junctionSum G n b π g) =
        (Fintype.card G : ℝ) ^ n * ∑ k, sqDev (b k) := by
  intro n
  induction n with
  | zero => intro b π; simp [junctionSum]
  | succ n ih =>
    intro b π
    rw [← (Fin.consEquiv fun _ : Fin (n + 1) => G).sum_comp, Fintype.sum_prod_type]
    simp only [Fin.consEquiv_apply, junctionSum, Fin.cons_zero, Fin.cons_succ]
    rw [Finset.sum_comm]
    have hstep : ∀ g' : Fin n → G,
        ∑ g0 : G, sqDev (fun i => b 0 i + junctionSum G n (fun k => b k.succ) (fun k => π k.succ) g'
          (((g0 : Equiv.Perm (Fin r)) * π 0) i)) =
          Fintype.card G * (sqDev (b 0) +
            sqDev (junctionSum G n (fun k => b k.succ) (fun k => π k.succ) g')) :=
      fun g' => sqDev_junction G htr (b 0) _ (π 0)
    rw [Finset.sum_congr rfl fun g' _ => hstep g', ← Finset.mul_sum, Finset.sum_add_distrib,
      ih, Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_fin, nsmul_eq_mul]
    conv_rhs => rw [Fin.sum_univ_succ]
    push_cast
    ring

/-- A vector with coordinates in `[-B, B]` has squared deviation at most
`r (2B)^2`. -/
lemma sqDev_le_of_abs_le {r : ℕ} (v : Fin r → ℝ) (B : ℝ) (hv : ∀ i, |v i| ≤ B) :
    sqDev v ≤ r * (2 * B) ^ 2 := by
  unfold sqDev
  rcases Nat.eq_zero_or_pos r with hr | hr
  · subst hr; simp
  have hm : |(∑ j, v j) / r| ≤ B := by
    have hrpos : (0 : ℝ) < r := by exact_mod_cast hr
    rw [abs_div, abs_of_pos hrpos, div_le_iff₀ hrpos]
    calc |∑ j, v j| ≤ ∑ j, |v j| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ _j : Fin r, B := Finset.sum_le_sum fun j _ => hv j
      _ = B * r := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
  calc ∑ i, (v i - (∑ j, v j) / r) ^ 2 ≤ ∑ _i : Fin r, (2 * B) ^ 2 := by
        apply Finset.sum_le_sum
        intro i _
        have h1 : |v i - (∑ j, v j) / r| ≤ 2 * B := by
          calc |v i - (∑ j, v j) / r| ≤ |v i| + |(∑ j, v j) / r| := abs_sub _ _
            _ ≤ 2 * B := by linarith [hv i]
        calc (v i - (∑ j, v j) / r) ^ 2 = |v i - (∑ j, v j) / r| ^ 2 := (sq_abs _).symm
          _ ≤ (2 * B) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) h1 2
    _ = r * (2 * B) ^ 2 := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]

/-! ## The spread rate vanishes -/

section SpreadZero

variable (A0 A1 : Fin d → Fin d → WithTop ℝ)

/-- A finite entry of the product of `w` is within `|w| entBound` of zero. -/
lemma ent_abs_le {i j : Fin d} {w : List Bool} {z : ℝ} (h : ent A0 A1 i w j = z) :
    |z| ≤ w.length * entBound A0 A1 := by
  obtain ⟨ks, -, -, hks⟩ := exists_path A0 A1 w i j z h
  exact abs_le.mpr (pathW_bounds A0 A1 w i ks z hks)

lemma entR_abs_le {i j : Fin d} {w : List Bool} (h : ent A0 A1 i w j ≠ ⊤) :
    |entR A0 A1 i w j| ≤ w.length * entBound A0 A1 :=
  ent_abs_le A0 A1 (ent_eq_entR A0 A1 h)

lemma maxEnt_abs_le (w : List Bool) : |maxEnt A0 A1 w| ≤ w.length * entBound A0 A1 := by
  have hB : 0 ≤ (w.length : ℝ) * entBound A0 A1 :=
    mul_nonneg (Nat.cast_nonneg _) (entBound_nonneg A0 A1)
  unfold maxEnt
  split_ifs with h
  · obtain ⟨ij, hij, heq⟩ := Finset.exists_mem_eq_sup' h fun ij => entR A0 A1 ij.1 w ij.2
    rw [heq]; exact entR_abs_le A0 A1 ((mem_finPairs A0 A1).mp hij)
  · simpa using hB

lemma minEnt_abs_le (w : List Bool) : |minEnt A0 A1 w| ≤ w.length * entBound A0 A1 := by
  have hB : 0 ≤ (w.length : ℝ) * entBound A0 A1 :=
    mul_nonneg (Nat.cast_nonneg _) (entBound_nonneg A0 A1)
  unfold minEnt
  split_ifs with h
  · obtain ⟨ij, hij, heq⟩ := Finset.exists_mem_eq_inf' h fun ij => entR A0 A1 ij.1 w ij.2
    rw [heq]; exact entR_abs_le A0 A1 ((mem_finPairs A0 A1).mp hij)
  · simpa using hB

lemma minEnt_le_maxEnt (w : List Bool) : minEnt A0 A1 w ≤ maxEnt A0 A1 w := by
  unfold minEnt maxEnt
  split_ifs with h
  · obtain ⟨ij, hij⟩ := h
    exact le_trans (Finset.inf'_le _ hij) (Finset.le_sup' (f := fun ij => entR A0 A1 ij.1 w ij.2) hij)
  · exact le_rfl

/-- `S(w) = b(w) - a(w)`: the spread of the finite entries. -/
noncomputable def spr (w : List Bool) : ℝ := maxEnt A0 A1 w - minEnt A0 A1 w

lemma spr_nonneg (w : List Bool) : 0 ≤ spr A0 A1 w := by
  unfold spr; linarith [minEnt_le_maxEnt A0 A1 w]

lemma spr_nil : spr A0 A1 [] = 0 := by
  have h1 := maxEnt_abs_le A0 A1 []
  have h2 := minEnt_abs_le A0 A1 []
  simp only [List.length_nil, Nat.cast_zero, zero_mul, abs_nonpos_iff] at h1 h2
  simp [spr, h1, h2]

lemma spr_abs_le (w : List Bool) : |spr A0 A1 w| ≤ (2 * entBound A0 A1) * w.length := by
  have h1 := maxEnt_abs_le A0 A1 w
  have h2 := minEnt_abs_le A0 A1 w
  rw [abs_le] at h1 h2 ⊢
  unfold spr
  constructor <;> nlinarith

lemma spr_sub (x y : List Bool) : spr A0 A1 (x ++ y) ≤ spr A0 A1 x + spr A0 A1 y := by
  by_cases h : (finPairs A0 A1 (x ++ y)).Nonempty
  · have h1 := maxEnt_append A0 A1 h
    have h2 := minEnt_append A0 A1 h
    unfold spr; linarith
  · have : spr A0 A1 (x ++ y) = 0 := by
      unfold spr maxEnt minEnt; rw [dif_neg h, dif_neg h]; ring
    rw [this]; linarith [spr_nonneg A0 A1 x, spr_nonneg A0 A1 y]

end SpreadZero

section LineageBounds

variable (A0 A1 : Fin d → Fin d → WithTop ℝ) (e : List Bool)

/-- A finite lineage value is the weight of a finite entry of `c e`. -/
lemma lin_eq_ent {p : Fin d} {c : List Bool} {z : ℝ} (h : lin A0 A1 e p c = z) :
    ∃ s t, ent A0 A1 s (c ++ e) t = z := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨p, Finset.mem_univ _⟩
  obtain ⟨t, -, ht⟩ := Finset.exists_mem_eq_inf _ hne (rowWord A0 A1 (indRow A0 A1 e p) (c ++ e))
  unfold lin at h
  rw [ht, rowWord_eq_inf] at h
  obtain ⟨s, -, hs⟩ := Finset.exists_mem_eq_inf _ hne
    fun s => indRow A0 A1 e p s + ent A0 A1 s (c ++ e) t
  rw [hs] at h
  obtain ⟨a, b, ha, hb, hab⟩ := coe_add_split h
  have ha0 : a = 0 := by
    have hfin : indRow A0 A1 e p s ≠ ⊤ := by rw [ha]; exact WithTop.coe_ne_top
    have : indRow A0 A1 e p s = 0 := by
      unfold indRow; rw [if_pos ((indRow_ne_top A0 A1 e).mp hfin)]
    rw [this] at ha; exact_mod_cast ha.symm
  exact ⟨s, t, by rw [hb, ← hab, ha0, zero_add]⟩

variable (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)
  (hconn : ∀ p q, supp A0 A1 e p p → supp A0 A1 e q q → ∃ u, supp A0 A1 u p q)

include hidem hmin hconn

/-- The lineage value of a representative point, as a real number. -/
lemma lin_repPt (c : List Bool) (i : Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e})) :
    lin A0 A1 e (repPt A0 A1 e ((Fintype.equivFin _).symm i)) c = (lvec A0 A1 e c i : WithTop ℝ) := by
  obtain ⟨z, hz⟩ := WithTop.ne_top_iff_exists.mp
    (lin_ne_top A0 A1 e hidem hmin hconn (repPt_spec A0 A1 e _).1 c)
  unfold lvec; rw [← hz]; rfl

/-- Lineage values are bounded by the length of `c e`. -/
lemma lvec_abs_le (c : List Bool) (i : Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e})) :
    |lvec A0 A1 e c i| ≤ (c.length + e.length) * entBound A0 A1 := by
  obtain ⟨s, t, hst⟩ := lin_eq_ent A0 A1 e (lin_repPt A0 A1 e hidem hmin hconn c i)
  have := ent_abs_le A0 A1 hst
  simpa using this

/-- Real (R): `l_i(x) + l_(π i)(y) ≤ l_i(x e y) ≤ l_i(x) + l_(π i)(y) + (emax - emin)`. -/
lemma lvec_join (emin emax : ℝ)
    (he : ∀ s t (z : ℝ), ent A0 A1 s e t = z → emin ≤ z ∧ z ≤ emax) (x y : List Bool)
    (i : Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e})) :
    lvec A0 A1 e x i + lvec A0 A1 e y (permF A0 A1 e hidem hmin hconn x i) ≤
        lvec A0 A1 e (x ++ e ++ y) i ∧
      lvec A0 A1 e (x ++ e ++ y) i ≤
        lvec A0 A1 e x i + lvec A0 A1 e y (permF A0 A1 e hidem hmin hconn x i) + (emax - emin) := by
  obtain ⟨h1, h2⟩ := lin_join A0 A1 e hidem hmin hconn emin emax he [y] _ x (repPt_spec A0 A1 e _).1
  rw [linSum_eq_lvecSum A0 A1 e hidem hmin hconn [y] i x] at h1 h2
  simp only [joinW, lvecSum, List.length_singleton, Nat.cast_one, one_mul] at h1 h2
  rw [lin_repPt A0 A1 e hidem hmin hconn] at h1 h2
  exact ⟨by exact_mod_cast h1, by exact_mod_cast h2⟩

/-- The group generated by the transport permutations. -/
noncomputable abbrev tgroup : Subgroup (Equiv.Perm (Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e}))) :=
  Subgroup.closure (Set.range (permF A0 A1 e hidem hmin hconn))

/-- A junction word realizing an element of the transport group. -/
noncomputable def jw (g : tgroup A0 A1 e hidem hmin hconn) : List Bool :=
  Classical.choose (mem_closure_permF A0 A1 e hidem hmin hconn g.2)

lemma permF_jw (g : tgroup A0 A1 e hidem hmin hconn) :
    permF A0 A1 e hidem hmin hconn (jw A0 A1 e hidem hmin hconn g) = g :=
  Classical.choose_spec (mem_closure_permF A0 A1 e hidem hmin hconn g.2)

/-- The joined word `x_0 e j_1 e x_1 e ... e j_n e x_n` with junction words `j_k`. -/
noncomputable def jword : (n : ℕ) → (Fin (n + 1) → List Bool) →
    (Fin n → tgroup A0 A1 e hidem hmin hconn) → List Bool
  | 0, x, _ => x 0
  | n + 1, x, g => x 0 ++ e ++ (jw A0 A1 e hidem hmin hconn (g 0) ++ e ++
      jword n (fun k => x k.succ) (fun k => g k.succ))

/-- The lineage vector of a joined word is the junction sum of the piece
lineage vectors, up to a fixed error per junction. -/
theorem jword_close (emin emax : ℝ)
    (he : ∀ s t (z : ℝ), ent A0 A1 s e t = z → emin ≤ z ∧ z ≤ emax) (Bj : ℝ)
    (hBj : ∀ g j, |lvec A0 A1 e (jw A0 A1 e hidem hmin hconn g) j| ≤ Bj) :
    ∀ (n : ℕ) (x : Fin (n + 1) → List Bool) (g : Fin n → tgroup A0 A1 e hidem hmin hconn)
      (i : Fin (Fintype.card {ρ // ρ ∈ prows A0 A1 e})),
      |lvec A0 A1 e (jword A0 A1 e hidem hmin hconn n x g) i -
        junctionSum (tgroup A0 A1 e hidem hmin hconn) n (fun k => lvec A0 A1 e (x k))
          (fun k => permF A0 A1 e hidem hmin hconn (x k)) g i| ≤ n * (2 * (emax - emin) + Bj) := by
  intro n
  induction n with
  | zero => intro x g i; simp [jword, junctionSum]
  | succ n ih =>
    intro x g i
    have h1 := lvec_join A0 A1 e hidem hmin hconn emin emax he (x 0)
      (jw A0 A1 e hidem hmin hconn (g 0) ++ e ++
        jword A0 A1 e hidem hmin hconn n (fun k => x k.succ) (fun k => g k.succ)) i
    have h2 := lvec_join A0 A1 e hidem hmin hconn emin emax he (jw A0 A1 e hidem hmin hconn (g 0))
      (jword A0 A1 e hidem hmin hconn n (fun k => x k.succ) (fun k => g k.succ))
      (permF A0 A1 e hidem hmin hconn (x 0) i)
    rw [permF_jw] at h2
    have h3 := ih (fun k => x k.succ) (fun k => g k.succ)
      ((g 0).1 (permF A0 A1 e hidem hmin hconn (x 0) i))
    have h4 := hBj (g 0) (permF A0 A1 e hidem hmin hconn (x 0) i)
    simp only [jword, junctionSum, Equiv.Perm.coe_mul, Function.comp_apply]
    rw [abs_le] at h3 h4 ⊢
    push_cast
    constructor <;> nlinarith [h1.1, h1.2, h2.1, h2.2, h3.1, h3.2, h4.1, h4.2]

/-- The lineage value of any reflexive point is a coordinate of the
lineage vector. -/
lemma lin_refl_eq {p : Fin d} (hp : supp A0 A1 e p p) (y : List Bool) :
    ∃ i, lin A0 A1 e p y = (lvec A0 A1 e y i : WithTop ℝ) := by
  set ρ : {ρ // ρ ∈ prows A0 A1 e} := ⟨supp A0 A1 e p, (mem_prows A0 A1 e).mpr ⟨p, hp, rfl⟩⟩
  refine ⟨Fintype.equivFin _ ρ, ?_⟩
  rw [← lin_repPt A0 A1 e hidem hmin hconn, Equiv.symm_apply_apply]
  exact lin_congr A0 A1 e (repPt_spec A0 A1 e ρ).2.symm y

/-- The spread of `e y e` is at most the range of the lineage vector of `y`
plus twice the marker cost range. -/
theorem spr_marker_le (emin emax : ℝ)
    (he : ∀ s t (z : ℝ), ent A0 A1 s e t = z → emin ≤ z ∧ z ≤ emax) (y : List Bool)
    (hne : (finPairs A0 A1 (e ++ y ++ e)).Nonempty) :
    ∃ i i', spr A0 A1 (e ++ y ++ e) ≤ lvec A0 A1 e y i - lvec A0 A1 e y i' + 2 * (emax - emin) := by
  obtain ⟨ab, hab, hmax⟩ := Finset.exists_mem_eq_sup' hne
    fun ij => entR A0 A1 ij.1 (e ++ y ++ e) ij.2
  obtain ⟨ab', hab', hmin'⟩ := Finset.exists_mem_eq_inf' hne
    fun ij => entR A0 A1 ij.1 (e ++ y ++ e) ij.2
  have hf := (mem_finPairs A0 A1).mp hab
  have hf' := (mem_finPairs A0 A1).mp hab'
  obtain ⟨-, ⟨p, hp, hup⟩⟩ := ent_marker_bounds A0 A1 e hidem hmin hconn y emin emax he hf
  obtain ⟨⟨p', hp', hlo⟩, -⟩ := ent_marker_bounds A0 A1 e hidem hmin hconn y emin emax he hf'
  obtain ⟨i, hi⟩ := lin_refl_eq A0 A1 e hidem hmin hconn hp y
  obtain ⟨i', hi'⟩ := lin_refl_eq A0 A1 e hidem hmin hconn hp' y
  rw [hi, ent_eq_entR A0 A1 hf] at hup
  rw [hi', ent_eq_entR A0 A1 hf'] at hlo
  have hup' : entR A0 A1 ab.1 (e ++ y ++ e) ab.2 ≤ lvec A0 A1 e y i + (2 * emax - emin) := by
    exact_mod_cast hup
  have hlo' : lvec A0 A1 e y i' + emin ≤ entR A0 A1 ab'.1 (e ++ y ++ e) ab'.2 := by
    exact_mod_cast hlo
  refine ⟨i, i', ?_⟩
  unfold spr maxEnt minEnt
  rw [dif_pos hne, dif_pos hne, hmax, hmin']
  linarith

lemma jword_length (L : ℕ) : ∀ (n : ℕ) (x : Fin (n + 1) → List Bool)
    (g : Fin n → tgroup A0 A1 e hidem hmin hconn), (∀ k, (x k).length = L) →
    (jword A0 A1 e hidem hmin hconn n x g).length =
      (n + 1) * L + ∑ k, ((jw A0 A1 e hidem hmin hconn (g k)).length + 2 * e.length) := by
  intro n
  induction n with
  | zero => intro x g hx; simp [jword, hx]
  | succ n ih =>
    intro x g hx
    simp only [jword, List.length_append, ih (fun k => x k.succ) (fun k => g k.succ) (fun k => hx _),
      hx 0, Fin.sum_univ_succ]
    ring

lemma jword_inj (L : ℕ) : ∀ (n : ℕ) (x x' : Fin (n + 1) → List Bool)
    (g : Fin n → tgroup A0 A1 e hidem hmin hconn), (∀ k, (x k).length = L) →
    (∀ k, (x' k).length = L) →
    jword A0 A1 e hidem hmin hconn n x g = jword A0 A1 e hidem hmin hconn n x' g → x = x' := by
  intro n
  induction n with
  | zero =>
    intro x x' g _ _ h
    funext k; rw [Fin.fin_one_eq_zero k]; exact h
  | succ n ih =>
    intro x x' g hx hx' h
    simp only [jword, List.append_assoc] at h
    obtain ⟨h0, hrest⟩ := List.append_inj h (by rw [hx 0, hx' 0])
    have hrest' := List.append_cancel_left (List.append_cancel_left (List.append_cancel_left hrest))
    have ht := ih (fun k => x k.succ) (fun k => x' k.succ) (fun k => g k.succ) (fun k => hx _)
      (fun k => hx' _) hrest'
    funext k
    refine Fin.cases h0 (fun k => ?_) k
    exact congrFun ht k

/-- For joined words whose spread reaches `T` beyond the
junction errors, the junction sum has range at least `T`, hence squared
deviation at least `T^2 / 2`. -/
lemma sqDev_of_spread (emin emax : ℝ)
    (he : ∀ s t (z : ℝ), ent A0 A1 s e t = z → emin ≤ z ∧ z ≤ emax) (Bj : ℝ)
    (hBj : ∀ g j, |lvec A0 A1 e (jw A0 A1 e hidem hmin hconn g) j| ≤ Bj) (n : ℕ)
    (x : Fin (n + 1) → List Bool) (g : Fin n → tgroup A0 A1 e hidem hmin hconn) (T : ℝ)
    (hT : 0 ≤ T) (hpos : 0 < spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e))
    (hspr : T + (2 * n * (2 * (emax - emin) + Bj) + 2 * (emax - emin)) ≤
      spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e)) :
    T ^ 2 / 2 ≤ sqDev (junctionSum (tgroup A0 A1 e hidem hmin hconn) n (fun k => lvec A0 A1 e (x k))
      (fun k => permF A0 A1 e hidem hmin hconn (x k)) g) := by
  have hne : (finPairs A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e)).Nonempty := by
    by_contra h
    have : spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) = 0 := by
      unfold spr maxEnt minEnt; rw [dif_neg h, dif_neg h]; ring
    linarith
  obtain ⟨i, i', hii⟩ := spr_marker_le A0 A1 e hidem hmin hconn emin emax he _ hne
  have h1 := jword_close A0 A1 e hidem hmin hconn emin emax he Bj hBj n x g i
  have h2 := jword_close A0 A1 e hidem hmin hconn emin emax he Bj hBj n x g i'
  rw [abs_le] at h1 h2
  set Z := junctionSum (tgroup A0 A1 e hidem hmin hconn) n (fun k => lvec A0 A1 e (x k))
      (fun k => permF A0 A1 e hidem hmin hconn (x k)) g
  have hTZ : T ≤ Z i - Z i' := by linarith
  have := sq_sub_le_sqDev Z i i'
  nlinarith

/-- The spread rate `s = lim E S(U_N) / N` vanishes. Joined
words with uniform junctions have, on one hand, spread close to `s` times
their length for most piece choices (the joining map is injective, with a
bounded number of fixed letters), and on the other hand a junction-sum
lineage vector whose squared deviation grows only linearly in the number
of pieces (U). -/
theorem spread_zero :
    Filter.Tendsto (fun N : ℕ => wavg (spr A0 A1) N / N) Filter.atTop (nhds 0) := by
  classical
  set B := entBound A0 A1 with hBdef
  have hB : 0 ≤ B := entBound_nonneg A0 A1
  obtain ⟨s, hlow, hs⟩ := wavg_rate (spr A0 A1) (spr_sub A0 A1) (2 * B) (spr_abs_le A0 A1)
  have hs0 : 0 ≤ s := by
    refine ge_of_tendsto hs (Filter.Eventually.of_forall fun N => ?_)
    unfold wavg
    exact div_nonneg (div_nonneg (Finset.sum_nonneg fun w _ => spr_nonneg A0 A1 w)
      (by positivity)) (Nat.cast_nonneg _)
  suffices hz : s = 0 by rw [← hz]; exact hs
  by_contra hne
  have hspos : 0 < s := lt_of_le_of_ne hs0 (Ne.symm hne)
  -- marker costs
  set emin : ℝ := -(e.length * B)
  set emax : ℝ := e.length * B
  have he : ∀ s t (z : ℝ), ent A0 A1 s e t = z → emin ≤ z ∧ z ≤ emax := fun s t z h =>
    abs_le.mp (ent_abs_le A0 A1 h)
  set r := Fintype.card {ρ // ρ ∈ prows A0 A1 e}
  set G := tgroup A0 A1 e hidem hmin hconn
  haveI : Fintype G := Fintype.ofFinite _
  have htr : ∀ i j : Fin r, ∃ g ∈ G, g i = j := closure_permF_transitive A0 A1 e hidem hmin hconn
  set Jmax := Finset.univ.sup fun g : G => (jw A0 A1 e hidem hmin hconn g).length
  have hJ : ∀ g : G, (jw A0 A1 e hidem hmin hconn g).length ≤ Jmax := fun g =>
    Finset.le_sup (f := fun g : G => (jw A0 A1 e hidem hmin hconn g).length) (Finset.mem_univ g)
  set Bj : ℝ := (Jmax + e.length) * B
  have hBj : ∀ g j, |lvec A0 A1 e (jw A0 A1 e hidem hmin hconn g) j| ≤ Bj := by
    intro g j
    refine le_trans (lvec_abs_le A0 A1 e hidem hmin hconn _ j) ?_
    apply mul_le_mul_of_nonneg_right _ hB
    have := hJ g
    exact_mod_cast (by omega : (jw A0 A1 e hidem hmin hconn g).length + e.length ≤ Jmax + e.length)
  -- the number of joined pieces
  obtain ⟨n, hn⟩ : ∃ n : ℕ, 1024 * r * B ^ 2 < (n + 1) * s ^ 2 := by
    refine ⟨Nat.ceil (1024 * r * B ^ 2 / s ^ 2), ?_⟩
    have h1 := Nat.le_ceil (1024 * r * B ^ 2 / s ^ 2)
    have h2 : 1024 * r * B ^ 2 / s ^ 2 < Nat.ceil (1024 * r * B ^ 2 / s ^ 2) + 1 := by linarith
    rwa [div_lt_iff₀ (by positivity)] at h2
  set Fmax : ℕ := n * (Jmax + 2 * e.length) + 2 * e.length
  set θ : ℝ := 1 / (2 * 2 ^ Fmax)
  obtain ⟨N0, hN0⟩ := subadd_lower_tail (spr A0 A1) (spr_sub A0 A1) (spr_nil A0 A1)
    (spr_nonneg A0 A1) (2 * B) (spr_abs_le A0 A1) s hlow hs (s / 2) (by positivity) θ (by positivity)
  set K0 : ℝ := 2 * n * (2 * (emax - emin) + Bj) + 2 * (emax - emin)
  -- the piece length
  obtain ⟨L, hL1, hLe, hLN, hLK⟩ : ∃ L : ℕ, 1 ≤ L ∧ e.length ≤ L ∧ N0 ≤ L ∧ K0 ≤ s / 4 * L := by
    refine ⟨N0 + e.length + 1 + Nat.ceil (4 * K0 / s), by omega, by omega, by omega, ?_⟩
    have h1 := Nat.le_ceil (4 * K0 / s)
    have h2 : (Nat.ceil (4 * K0 / s) : ℝ) ≤ ((N0 + e.length + 1 + Nat.ceil (4 * K0 / s) : ℕ) : ℝ) := by
      push_cast; linarith [Nat.cast_nonneg (α := ℝ) N0, Nat.cast_nonneg (α := ℝ) e.length]
    have h3 := le_trans h1 h2
    rw [div_le_iff₀ hspos] at h3; linarith
  set X := Fintype.piFinset fun _ : Fin (n + 1) => wordsLen L
  have hXlen : ∀ x ∈ X, ∀ k, (x k).length = L := by
    intro x hx k
    exact (mem_wordsLen L (x k)).mp (Fintype.mem_piFinset.mp hx k)
  have hXcard : (X.card : ℝ) = 2 ^ ((n + 1) * L) := by
    rw [Fintype.card_piFinset]
    simp only [card_wordsLen, Finset.prod_const, Finset.card_univ, Fintype.card_fin]
    push_cast; rw [← pow_mul, mul_comm]
  set T : ℝ := s / 4 * (n + 1) * L
  have hT : 0 ≤ T := by positivity
  set Z := fun (x : Fin (n + 1) → List Bool) (g : Fin n → G) =>
    junctionSum G n (fun k => lvec A0 A1 e (x k)) (fun k => permF A0 A1 e hidem hmin hconn (x k)) g
  -- for each junction choice, half of the piece choices have large junction-sum deviation
  have hlow_g : ∀ g : Fin n → G, (X.card : ℝ) / 2 * (T ^ 2 / 2) ≤ ∑ x ∈ X, sqDev (Z x g) := by
    intro g
    set NJ : ℕ := e.length + ((n + 1) * L +
      ∑ k, ((jw A0 A1 e hidem hmin hconn (g k)).length + 2 * e.length)) + e.length
    have hlenJ : ∀ x ∈ X, (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e).length = NJ := by
      intro x hx
      simp only [List.length_append, jword_length A0 A1 e hidem hmin hconn L n x g (hXlen x hx), NJ]
    have hjl : ∑ k, ((jw A0 A1 e hidem hmin hconn (g k)).length + 2 * e.length) ≤
        n * (Jmax + 2 * e.length) := by
      calc ∑ k, ((jw A0 A1 e hidem hmin hconn (g k)).length + 2 * e.length)
          ≤ ∑ _k : Fin n, (Jmax + 2 * e.length) :=
            Finset.sum_le_sum fun k _ => by have := hJ (g k); omega
        _ = _ := by simp
    have hNJ1 : (n + 1) * L ≤ NJ := by omega
    have hNJ2 : NJ ≤ (n + 1) * L + Fmax := by omega
    have hNJN0 : N0 ≤ NJ := by nlinarith
    set bad := X.filter fun x =>
      spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) < (s - s / 2) * NJ
    have hbad : (bad.card : ℝ) ≤ X.card / 2 := by
      have hc : bad.card ≤
          ((wordsLen NJ).filter fun w => spr A0 A1 w < (s - s / 2) * NJ).card := by
        refine Finset.card_le_card_of_injOn (fun x => e ++ jword A0 A1 e hidem hmin hconn n x g ++ e)
          ?_ ?_
        · intro x hx
          have hx' := Finset.mem_filter.mp hx
          simp only [Finset.coe_filter, Set.mem_setOf_eq]
          exact ⟨(mem_wordsLen _ _).mpr (hlenJ x hx'.1), hx'.2⟩
        · intro x hx x' hx' h
          have hx1 := (Finset.mem_filter.mp hx).1
          have hx1' := (Finset.mem_filter.mp hx').1
          simp only at h
          have h' := List.append_cancel_left (List.append_cancel_right h)
          exact jword_inj A0 A1 e hidem hmin hconn L n x x' g (hXlen x hx1) (hXlen x' hx1') h'
      have hθ := hN0 NJ hNJN0
      have h2 : θ * 2 ^ NJ ≤ (X.card : ℝ) / 2 := by
        rw [hXcard]
        have : (2 : ℝ) ^ NJ ≤ 2 ^ ((n + 1) * L) * 2 ^ Fmax := by
          rw [← pow_add]; exact pow_le_pow_right₀ (by norm_num) hNJ2
        simp only [θ]
        rw [div_mul_eq_mul_div, one_mul, div_le_div_iff₀ (by positivity) (by norm_num)]
        nlinarith
      calc (bad.card : ℝ) ≤ _ := by exact_mod_cast hc
        _ ≤ θ * 2 ^ NJ := hθ
        _ ≤ _ := h2
    have hgood : ∀ x ∈ X.filter (fun x => ¬ (spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) <
        (s - s / 2) * NJ)), T ^ 2 / 2 ≤ sqDev (Z x g) := by
      intro x hx
      have hx' := Finset.mem_filter.mp hx
      have hge : (s - s / 2) * NJ ≤ spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) :=
        not_lt.mp hx'.2
      have hNJr : ((n + 1) * L : ℝ) ≤ NJ := by exact_mod_cast hNJ1
      have hLr : (L : ℝ) ≤ (n + 1) * L := by
        have : (1 : ℝ) ≤ n + 1 := by linarith [Nat.cast_nonneg (α := ℝ) n]
        nlinarith [Nat.cast_nonneg (α := ℝ) L]
      have hLpos : (0 : ℝ) < L := by exact_mod_cast hL1
      apply sqDev_of_spread A0 A1 e hidem hmin hconn emin emax he Bj hBj n x g T hT
      · have : 0 < (s - s / 2) * NJ := by
          apply mul_pos (by linarith); linarith
        linarith
      · simp only [T]
        have : (s - s / 2) * ((n + 1) * L) ≤ (s - s / 2) * NJ :=
          mul_le_mul_of_nonneg_left hNJr (by linarith)
        nlinarith
    have hsplit := Finset.card_filter_add_card_filter_not (s := X)
      (fun x => spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) < (s - s / 2) * NJ)
    have hsq0 : ∀ x, 0 ≤ sqDev (Z x g) := fun x => Finset.sum_nonneg fun _ _ => sq_nonneg _
    calc (X.card : ℝ) / 2 * (T ^ 2 / 2)
        ≤ ((X.filter (fun x => ¬ (spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) <
            (s - s / 2) * NJ))).card : ℝ) * (T ^ 2 / 2) := by
          apply mul_le_mul_of_nonneg_right _ (by positivity)
          have : ((X.filter (fun x => spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) <
              (s - s / 2) * NJ)).card : ℝ) + ((X.filter (fun x => ¬ (spr A0 A1
              (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) < (s - s / 2) * NJ))).card : ℝ) =
              X.card := by exact_mod_cast hsplit
          linarith
      _ = ∑ _x ∈ X.filter (fun x => ¬ (spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) <
            (s - s / 2) * NJ)), T ^ 2 / 2 := by rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ ∑ x ∈ X.filter (fun x => ¬ (spr A0 A1 (e ++ jword A0 A1 e hidem hmin hconn n x g ++ e) <
            (s - s / 2) * NJ)), sqDev (Z x g) := Finset.sum_le_sum hgood
      _ ≤ ∑ x ∈ X, sqDev (Z x g) :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) fun x _ _ => hsq0 x
  -- (U): the total squared deviation
  have hup : ∑ g : Fin n → G, ∑ x ∈ X, sqDev (Z x g) ≤
      ∑ _g : Fin n → G, (X.card : ℝ) * ((n + 1) * (r * (2 * ((L + e.length) * B)) ^ 2)) := by
    rw [Finset.sum_comm]
    have hx : ∀ x ∈ X, ∑ g : Fin n → G, sqDev (Z x g) ≤
        (Fintype.card G : ℝ) ^ n * ((n + 1) * (r * (2 * ((L + e.length) * B)) ^ 2)) := by
      intro x hx
      simp only [Z]
      rw [junctionSum_sqDev G htr n]
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      calc ∑ k, sqDev (lvec A0 A1 e (x k))
          ≤ ∑ _k : Fin (n + 1), (r * (2 * ((L + e.length) * B)) ^ 2) :=
            Finset.sum_le_sum fun k _ => sqDev_le_of_abs_le _ _ (fun i => by
              have := lvec_abs_le A0 A1 e hidem hmin hconn (x k) i
              rwa [hXlen x hx k] at this)
        _ = _ := by simp
    calc ∑ x ∈ X, ∑ g : Fin n → G, sqDev (Z x g)
        ≤ ∑ _x ∈ X, (Fintype.card G : ℝ) ^ n * ((n + 1) * (r * (2 * ((L + e.length) * B)) ^ 2)) :=
          Finset.sum_le_sum hx
      _ = _ := by
          rw [Finset.sum_const, Finset.sum_const, Finset.card_univ, Fintype.card_fun,
            Fintype.card_fin]
          simp only [nsmul_eq_mul]; push_cast; ring
  have htot := le_trans (Finset.sum_le_sum fun g _ => hlow_g g) hup
  rw [Finset.sum_const, Finset.sum_const] at htot
  have hcardG : 0 < (Finset.univ : Finset (Fin n → G)).card := Finset.card_pos.mpr Finset.univ_nonempty
  have hXpos : (0 : ℝ) < X.card := by rw [hXcard]; positivity
  simp only [nsmul_eq_mul] at htot
  have h1 : T ^ 2 / 4 ≤ (n + 1) * (r * (2 * ((L + e.length) * B)) ^ 2) := by
    have hc : (0 : ℝ) < (Finset.univ : Finset (Fin n → G)).card := by exact_mod_cast hcardG
    have := le_of_mul_le_mul_left htot hc
    nlinarith
  have hLe' : ((L : ℝ) + e.length) ≤ 2 * L := by
    have : (e.length : ℝ) ≤ L := by exact_mod_cast hLe
    linarith
  have h2 : (2 * ((L + e.length) * B)) ^ 2 ≤ (4 * L * B) ^ 2 := by
    apply pow_le_pow_left₀ (by positivity)
    nlinarith
  have hr0 : (0 : ℝ) ≤ r := Nat.cast_nonneg _
  have h3 : T ^ 2 / 4 ≤ (n + 1) * (r * (4 * L * B) ^ 2) := by
    refine le_trans h1 ?_
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    exact mul_le_mul_of_nonneg_left h2 hr0
  have hLpos : (0 : ℝ) < L := by exact_mod_cast hL1
  have hn1 : (0 : ℝ) < n + 1 := Nat.cast_add_one_pos n
  have h4 : (n + 1) * s ^ 2 ≤ 1024 * r * B ^ 2 := by
    have e1 : T ^ 2 / 4 = (n + 1) * L ^ 2 * ((n + 1) * s ^ 2 / 64) := by simp only [T]; ring
    have e2 : (n + 1) * (r * (4 * L * B) ^ 2) = (n + 1) * L ^ 2 * (16 * r * B ^ 2) := by ring
    rw [e1, e2] at h3
    have hpos : (0 : ℝ) < (n + 1) * L ^ 2 := by positivity
    have h5 : (n + 1) * s ^ 2 / 64 ≤ 16 * r * B ^ 2 := le_of_mul_le_mul_left h3 hpos
    linarith
  exact absurd h4 (not_le.mpr hn)

end LineageBounds

/-! ## Fair window frequencies -/

/-- The number of occurrences of a length-`H` pattern `p` among the
length-`H` windows of `x`. -/
noncomputable def occ (H : ℕ) (x p : List Bool) : ℕ :=
  ((Finset.range (x.length + 1 - H)).filter fun t => window x t H = p).card

/-- `x` is `(H, η)`-fair: every length-`H` pattern occurs among its windows
within `η |x|` of the uniform expectation. -/
def Fair (H : ℕ) (η : ℝ) (x : List Bool) : Prop :=
  ∀ p ∈ wordsLen H, |(occ H x p : ℝ) - ((x.length + 1 - H : ℕ) : ℝ) / 2 ^ H| ≤ η * x.length

lemma window_length {x : List Bool} {t H : ℕ} (h : t + H ≤ x.length) : (window x t H).length = H := by
  simp [window, List.length_take, List.length_drop]; omega

/-- The windows of `x` grouped by pattern. -/
lemma sum_windows_occ (f : List Bool → ℝ) (H : ℕ) (x : List Bool) :
    ∑ t ∈ Finset.range (x.length + 1 - H), f (window x t H) =
      ∑ p ∈ wordsLen H, (occ H x p : ℝ) * f p := by
  classical
  rw [← Finset.sum_fiberwise_of_maps_to (g := fun t => window x t H) (t := wordsLen H)]
  · refine Finset.sum_congr rfl fun p _ => ?_
    rw [Finset.sum_congr rfl (g := fun _ => f p) (fun t ht => by rw [(Finset.mem_filter.mp ht).2]),
      Finset.sum_const, nsmul_eq_mul]
    rfl
  · intro t ht
    rw [mem_wordsLen]
    apply window_length
    have := Finset.mem_range.mp ht
    by_cases hH : H ≤ x.length
    · omega
    · omega

/-- The window sum of a fair word is close to the uniform average. -/
lemma fair_window_sum (f : List Bool → ℝ) (H : ℕ) (Mf : ℝ) (hf : ∀ p ∈ wordsLen H, |f p| ≤ Mf) (η : ℝ)
    (x : List Bool) (hx : Fair H η x) :
    |∑ t ∈ Finset.range (x.length + 1 - H), f (window x t H) -
      ((x.length + 1 - H : ℕ) : ℝ) * wavg f H| ≤ 2 ^ H * (η * x.length) * Mf := by
  rw [sum_windows_occ]
  have hcard : ((wordsLen H).card : ℝ) = 2 ^ H := by rw [card_wordsLen]; push_cast; ring
  have e : ((x.length + 1 - H : ℕ) : ℝ) * wavg f H =
      ∑ p ∈ wordsLen H, ((x.length + 1 - H : ℕ) : ℝ) / 2 ^ H * f p := by
    unfold wavg; rw [Finset.sum_div, Finset.mul_sum]
    refine Finset.sum_congr rfl fun p _ => by ring
  rw [e, ← Finset.sum_sub_distrib]
  calc |∑ p ∈ wordsLen H, ((occ H x p : ℝ) * f p - ((x.length + 1 - H : ℕ) : ℝ) / 2 ^ H * f p)|
      ≤ ∑ p ∈ wordsLen H, |(occ H x p : ℝ) * f p - ((x.length + 1 - H : ℕ) : ℝ) / 2 ^ H * f p| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _p ∈ wordsLen H, (η * x.length) * Mf := by
        refine Finset.sum_le_sum fun p hp => ?_
        rw [← sub_mul, abs_mul]
        exact mul_le_mul (hx p hp) (hf p hp) (abs_nonneg _)
          (le_trans (abs_nonneg _) (hx p hp))
    _ = _ := by rw [Finset.sum_const, nsmul_eq_mul, hcard]; ring

lemma wavg_sub (f g : List Bool → ℝ) (N : ℕ) : wavg (fun w => f w - g w) N = wavg f N - wavg g N := by
  unfold wavg; rw [Finset.sum_sub_distrib, sub_div]

lemma wavg_neg (f : List Bool → ℝ) (N : ℕ) : wavg (fun w => -f w) N = -wavg f N := by
  unfold wavg; rw [Finset.sum_neg_distrib, neg_div]

/-- The cast of `|x| + 1 - H` is within `H` of `|x|`. -/
lemma cast_len_sub (n H : ℕ) (hH : 1 ≤ H) : |((n + 1 - H : ℕ) : ℝ) - n| ≤ H := by
  rcases le_or_gt H (n + 1) with h | h
  · rw [Nat.cast_sub h]; push_cast
    rw [abs_le]; constructor <;> linarith [(Nat.one_le_cast (α := ℝ)).mpr hH]
  · rw [Nat.sub_eq_zero_of_le h.le]; push_cast
    have : (n : ℝ) + 1 < H := by exact_mod_cast h
    rw [abs_le]; constructor <;> linarith [Nat.cast_nonneg (α := ℝ) n]

/-- (N) for a subadditive word function: on `(H, η)`-fair words it is at most
`|x| (E f(U_H) / H) + 2^H η |x| M + 3 M H`. -/
lemma fair_upper (f : List Bool → ℝ) (hsub : ∀ x y, f (x ++ y) ≤ f x + f y) (M : ℝ)
    (hM : 0 ≤ M) (hbd : ∀ w, |f w| ≤ M * w.length) (H : ℕ) (hH : 1 ≤ H) (η : ℝ) (hη : 0 ≤ η)
    (x : List Bool) (hx : Fair H η x) :
    f x ≤ x.length * (wavg f H / H) + 2 ^ H * η * x.length * M + 3 * M * H := by
  have hw := window_average f hsub M 0 hM (fun w => by linarith [le_abs_self (f w), hbd w]) H hH x
  have hfs := fair_window_sum f H (M * H) (fun p hp => by
    have := hbd p; rwa [(mem_wordsLen H p).mp hp] at this) η x hx
  have hav := abs_wavg_le f M hbd H
  have hc := cast_len_sub x.length H hH
  rw [abs_le] at hfs hav hc
  have hHpos : (0 : ℝ) < H := by exact_mod_cast hH
  have hprod : ((x.length + 1 - H : ℕ) : ℝ) * wavg f H ≤ x.length * wavg f H + H * (M * H) := by
    have : (((x.length + 1 - H : ℕ) : ℝ) - x.length) * wavg f H ≤ H * (M * H) := by
      calc (((x.length + 1 - H : ℕ) : ℝ) - x.length) * wavg f H
          ≤ |(((x.length + 1 - H : ℕ) : ℝ) - x.length) * wavg f H| := le_abs_self _
        _ = |((x.length + 1 - H : ℕ) : ℝ) - x.length| * |wavg f H| := abs_mul _ _
        _ ≤ H * (M * H) := mul_le_mul (by rw [abs_le]; exact hc) (by rw [abs_le]; exact hav)
            (abs_nonneg _) hHpos.le
    linarith
  have key : H * f x ≤ H * (x.length * (wavg f H / H) + 2 ^ H * η * x.length * M + 3 * M * H) := by
    have e : H * (x.length * (wavg f H / H)) = x.length * wavg f H := by field_simp
    rw [mul_add, mul_add, e]
    nlinarith
  exact le_of_mul_le_mul_left key hHpos

section RateN

variable (A0 A1 : Fin d → Fin d → WithTop ℝ) (hnk : ∀ w, (finPairs A0 A1 w).Nonempty)

include hnk in
lemma maxEnt_sub (x y : List Bool) : maxEnt A0 A1 (x ++ y) ≤ maxEnt A0 A1 x + maxEnt A0 A1 y :=
  maxEnt_append A0 A1 (hnk _)

include hnk in
lemma negMinEnt_sub (x y : List Bool) :
    -minEnt A0 A1 (x ++ y) ≤ -minEnt A0 A1 x + -minEnt A0 A1 y := by
  linarith [minEnt_append A0 A1 (hnk (x ++ y)) (x := x) (y := y)]

lemma maxEnt_abs_le' (w : List Bool) : |maxEnt A0 A1 w| ≤ entBound A0 A1 * w.length := by
  rw [mul_comm]; exact maxEnt_abs_le A0 A1 w

lemma negMinEnt_abs_le (w : List Bool) : |-minEnt A0 A1 w| ≤ entBound A0 A1 * w.length := by
  rw [abs_neg, mul_comm]; exact minEnt_abs_le A0 A1 w

variable (e : List Bool) (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)
  (hconn : ∀ p q, supp A0 A1 e p p → supp A0 A1 e q q → ∃ u, supp A0 A1 u p q)

include hnk hidem hmin hconn in
/-- The common rate and (N): the least and greatest finite
entries have one mean rate `λ`, and on fair words every finite entry lies
within `ε |x| + C` of `λ |x|`. -/
theorem rate_N : ∃ lam : ℝ,
    Filter.Tendsto (fun N : ℕ => wavg (maxEnt A0 A1) N / N) Filter.atTop (nhds lam) ∧
    Filter.Tendsto (fun N : ℕ => wavg (minEnt A0 A1) N / N) Filter.atTop (nhds lam) ∧
    ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, 1 ≤ H ∧ ∃ η : ℝ, 0 < η ∧ ∃ C : ℝ, ∀ x : List Bool, Fair H η x →
      (lam - ε) * x.length - C ≤ minEnt A0 A1 x ∧ maxEnt A0 A1 x ≤ (lam + ε) * x.length + C := by
  set B := entBound A0 A1
  have hB : 0 ≤ B := entBound_nonneg A0 A1
  obtain ⟨lp, -, hlp⟩ := wavg_rate (maxEnt A0 A1) (maxEnt_sub A0 A1 hnk) B (maxEnt_abs_le' A0 A1)
  obtain ⟨lm, -, hlm⟩ := wavg_rate (fun w => -minEnt A0 A1 w) (negMinEnt_sub A0 A1 hnk) B
    (negMinEnt_abs_le A0 A1)
  have hsp := spread_zero A0 A1 e hidem hmin hconn
  have hmin' : Filter.Tendsto (fun N : ℕ => wavg (minEnt A0 A1) N / N) Filter.atTop (nhds (-lm)) := by
    have := hlm.neg
    refine this.congr fun N => ?_
    simp only [wavg_neg, neg_div, neg_neg]
  have hsp' : Filter.Tendsto (fun N : ℕ => wavg (spr A0 A1) N / N) Filter.atTop (nhds (lp - -lm)) := by
    refine (hlp.sub hmin').congr fun N => ?_
    rw [show spr A0 A1 = fun w => maxEnt A0 A1 w - minEnt A0 A1 w from rfl, wavg_sub, sub_div]
  have hlpm : lp = -lm := by
    have := tendsto_nhds_unique hsp' hsp; linarith
  refine ⟨lp, hlp, hlpm ▸ hmin', fun ε hε => ?_⟩
  obtain ⟨H1, hH1⟩ := Filter.eventually_atTop.mp (hlp.eventually (Metric.ball_mem_nhds lp (half_pos hε)))
  obtain ⟨H2, hH2⟩ := Filter.eventually_atTop.mp
    ((hlpm ▸ hmin').eventually (Metric.ball_mem_nhds lp (half_pos hε)))
  set H := H1 + H2 + 1
  have hH : 1 ≤ H := by omega
  have h1 := hH1 H (by omega)
  have h2 := hH2 H (by omega)
  rw [Real.dist_eq, abs_lt] at h1 h2
  set η : ℝ := ε / (2 * (2 ^ H * B + 1))
  have hη : 0 < η := by positivity
  have hηB : 2 ^ H * η * B ≤ ε / 2 := by
    have : 2 ^ H * η * B = ε / 2 * (2 ^ H * B / (2 ^ H * B + 1)) := by simp only [η]; field_simp
    rw [this]
    apply mul_le_of_le_one_right (by positivity)
    rw [div_le_one (by positivity)]; linarith
  refine ⟨H, hH, η, hη, 3 * B * H, fun x hx => ⟨?_, ?_⟩⟩
  · have hf := fair_upper (fun w => -minEnt A0 A1 w) (negMinEnt_sub A0 A1 hnk) B hB
      (negMinEnt_abs_le A0 A1) H hH η hη.le x hx
    rw [wavg_neg, neg_div] at hf
    have hl : (0 : ℝ) ≤ x.length := Nat.cast_nonneg _
    have : 2 ^ H * η * x.length * B ≤ ε / 2 * x.length := by nlinarith
    nlinarith
  · have hf := fair_upper (maxEnt A0 A1) (maxEnt_sub A0 A1 hnk) B hB (maxEnt_abs_le' A0 A1) H hH η
      hη.le x hx
    have hl : (0 : ℝ) ≤ x.length := Nat.cast_nonneg _
    have : 2 ^ H * η * x.length * B ≤ ε / 2 * x.length := by nlinarith
    nlinarith

end RateN

/-! ## Strongly connected components and restricted products -/

section Components

variable (A0 A1 : Fin d → Fin d → WithTop ℝ)

/-- `j` is reachable from `i` by some word. -/
def Reach (i j : Fin d) : Prop := ∃ w, supp A0 A1 w i j

lemma reach_refl (i : Fin d) : Reach A0 A1 i i := ⟨[], by simp [supp, ent_nil, unitRow]⟩

lemma reach_trans {i j k : Fin d} (h1 : Reach A0 A1 i j) (h2 : Reach A0 A1 j k) :
    Reach A0 A1 i k := by
  obtain ⟨u, hu⟩ := h1
  obtain ⟨v, hv⟩ := h2
  exact ⟨u ++ v, (supp_append A0 A1 u v i k).mpr ⟨j, hu, hv⟩⟩

/-- The strongly connected component of `q`. -/
def scc (q i : Fin d) : Prop := Reach A0 A1 q i ∧ Reach A0 A1 i q

/-- A digit matrix restricted to a state set. -/
noncomputable def restr (C : Fin d → Prop) (A : Fin d → Fin d → WithTop ℝ) :
    Fin d → Fin d → WithTop ℝ :=
  fun i j => by classical exact if C i ∧ C j then A i j else ⊤

open Classical in
lemma digitMat_restr (C : Fin d → Prop) (c : Bool) (i j : Fin d) :
    digitMat (restr C A0) (restr C A1) c i j =
      if C i ∧ C j then digitMat A0 A1 c i j else ⊤ := by
  cases c <;> simp [digitMat, restr]

lemma supp_single {c : Bool} {i k : Fin d} (h : digitMat A0 A1 c i k ≠ ⊤) :
    supp A0 A1 [c] i k := by
  unfold supp; rw [ent_single]; exact h

/-- Within one component, restricting the digit matrices to it does not
change the entries of a product. -/
theorem ent_restr (q : Fin d) : ∀ (w : List Bool) (i j : Fin d), scc A0 A1 q i → scc A0 A1 q j →
    ent (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) i w j = ent A0 A1 i w j := by
  intro w
  induction w with
  | nil => intro i j _ _; rfl
  | cons c w ih =>
    intro i j hi hj
    rw [ent_cons, ent_cons]
    refine Finset.inf_congr rfl fun k _ => ?_
    rw [digitMat_restr]
    by_cases hk : scc A0 A1 q k
    · rw [if_pos ⟨hi, hk⟩, ih k j hk hj]
    · rw [if_neg (fun h => hk h.2), top_add]
      symm
      by_contra hne
      obtain ⟨h1, h2⟩ := WithTop.add_ne_top.mp hne
      apply hk
      exact ⟨reach_trans A0 A1 hi.1 ⟨[c], supp_single A0 A1 h1⟩,
        reach_trans A0 A1 ⟨w, h2⟩ hj.2⟩

/-- Nonempty restricted products are supported inside the state set. -/
lemma restr_supp_mem {C : Fin d → Prop} {w : List Bool} (hw : w ≠ []) {p p' : Fin d}
    (h : supp (restr C A0) (restr C A1) w p p') : C p ∧ C p' := by
  classical
  constructor
  · obtain ⟨c, w', rfl⟩ := List.exists_cons_of_ne_nil hw
    unfold supp at h
    rw [ent_cons, Ne, Finset.inf_eq_top_iff] at h
    push_neg at h
    obtain ⟨k, -, hk⟩ := h
    obtain ⟨h1, -⟩ := WithTop.add_ne_top.mp hk
    rw [digitMat_restr] at h1
    by_contra hp
    exact h1 (if_neg (fun h => hp h.1))
  · obtain ⟨w', c, rfl⟩ := (List.eq_nil_or_concat w).resolve_left hw
    unfold supp at h
    rw [List.concat_eq_append, ent_append, Ne, Finset.inf_eq_top_iff] at h
    push_neg at h
    obtain ⟨k, -, hk⟩ := h
    obtain ⟨-, h1⟩ := WithTop.add_ne_top.mp hk
    rw [ent_single, digitMat_restr] at h1
    by_contra hp
    exact h1 (if_neg (fun h => hp h.2))

variable (e : List Bool) (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)

include hidem hmin

/-- The component of a reflexive point of the global marker is
nonkilling: every word has a finite entry inside it. -/
theorem scc_nonkilling {q : Fin d} (hq : supp A0 A1 e q q) (x : List Bool) :
    (finPairs (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) x).Nonempty := by
  obtain ⟨q', hq', hqq', w, hw⟩ := transport_word (supp A0 A1) (supp_mul A0 A1) e hidem hmin x hq
  have h1 : supp A0 A1 ((e ++ x) ++ e) q q' := by rw [hqq']; exact hq'
  obtain ⟨b, hb, hbq'⟩ := (supp_append A0 A1 _ _ q q').mp h1
  obtain ⟨a, ha, hab⟩ := (supp_append A0 A1 _ _ q b).mp hb
  have hrq : Reach A0 A1 q' q := ⟨w, hw⟩
  have hsa : scc A0 A1 q a := ⟨⟨e, ha⟩, reach_trans A0 A1 ⟨x, hab⟩
    (reach_trans A0 A1 ⟨e, hbq'⟩ hrq)⟩
  have hsb : scc A0 A1 q b := ⟨reach_trans A0 A1 ⟨e, ha⟩ ⟨x, hab⟩,
    reach_trans A0 A1 ⟨e, hbq'⟩ hrq⟩
  refine ⟨(a, b), (mem_finPairs _ _).mpr ?_⟩
  rw [ent_restr A0 A1 q x a b hsa hsb]
  exact hab

/-- For a component: the component of a reflexive point of the
global marker has a rate `λ` with (N) for all of its entries, and `λ` is
at least any uniform linear lower rate of its entries. -/
theorem comp_rate {q : Fin d} (hq : supp A0 A1 e q q) : ∃ lam : ℝ,
    (∀ δ C0 : ℝ, (∀ i j, scc A0 A1 q i → scc A0 A1 q j → ∀ (x : List Bool) (z : ℝ),
      ent A0 A1 i x j = z → δ * x.length - C0 ≤ z) → δ ≤ lam) ∧
    ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, 1 ≤ H ∧ ∃ η : ℝ, 0 < η ∧ ∃ C' : ℝ, ∀ x : List Bool, Fair H η x →
      ∀ i j, scc A0 A1 q i → scc A0 A1 q j → ∀ z : ℝ, ent A0 A1 i x j = z →
        (lam - ε) * x.length - C' ≤ z ∧ z ≤ (lam + ε) * x.length + C' := by
  set C := scc A0 A1 q
  set B0 := restr C A0
  set B1 := restr C A1
  have hnk : ∀ x, (finPairs B0 B1 x).Nonempty := scc_nonkilling A0 A1 e hidem hmin hq
  obtain ⟨eC, heC, hidemC, hminC⟩ := exists_minimal_idempotent (supp B0 B1) (supp_mul B0 B1)
  have hconnC : ∀ p p', supp B0 B1 eC p p → supp B0 B1 eC p' p' → ∃ u, supp B0 B1 u p p' := by
    intro p p' hp hp'
    have hpC := (restr_supp_mem A0 A1 heC hp).1
    have hp'C := (restr_supp_mem A0 A1 heC hp').1
    obtain ⟨u, hu⟩ := reach_trans A0 A1 hpC.2 hp'C.1
    refine ⟨u, ?_⟩
    unfold supp; rw [ent_restr A0 A1 q u p p' hpC hp'C]; exact hu
  obtain ⟨lam, -, hminT, hN⟩ := rate_N B0 B1 hnk eC hidemC hminC hconnC
  refine ⟨lam, fun δ C0 hlow => ?_, fun ε hε => ?_⟩
  · have hf : Filter.Tendsto (fun N : ℕ => δ - C0 / N) Filter.atTop (nhds δ) := by
      simpa using tendsto_const_nhds.sub (tendsto_const_div_atTop_nhds_zero_nat C0)
    refine le_of_tendsto_of_tendsto hf hminT (Filter.eventually_atTop.mpr ⟨1, fun N hN => ?_⟩)
    have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
    have hw : ∀ w ∈ wordsLen N, δ * N - C0 ≤ minEnt B0 B1 w := by
      intro w hw
      have hl := (mem_wordsLen N w).mp hw
      have hne : w ≠ [] := by intro h; rw [h] at hl; simp at hl; omega
      obtain ⟨ij, hij, heq⟩ := Finset.exists_mem_eq_inf' (hnk w) fun ij => entR B0 B1 ij.1 w ij.2
      have hfin := (mem_finPairs B0 B1).mp hij
      have hmem := restr_supp_mem A0 A1 hne hfin
      unfold minEnt; rw [dif_pos (hnk w), heq]
      have h2 := ent_eq_entR B0 B1 hfin
      rw [ent_restr A0 A1 q w ij.1 ij.2 hmem.1 hmem.2] at h2
      have := hlow ij.1 ij.2 hmem.1 hmem.2 w _ h2
      rwa [hl] at this
    have hcard : ((wordsLen N).card : ℝ) = 2 ^ N := by rw [card_wordsLen]; push_cast; ring
    have hsum : (δ * N - C0) * 2 ^ N ≤ ∑ w ∈ wordsLen N, minEnt B0 B1 w := by
      calc (δ * N - C0) * 2 ^ N = ∑ _w ∈ wordsLen N, (δ * N - C0) := by
            rw [Finset.sum_const, nsmul_eq_mul, hcard]; ring
        _ ≤ _ := Finset.sum_le_sum hw
    unfold wavg
    rw [le_div_iff₀ hNpos, le_div_iff₀ (by positivity)]
    have e1 : (δ - C0 / N) * N = δ * N - C0 := by field_simp
    rw [e1]; linarith
  · obtain ⟨H, hH, η, hη, C', hC'⟩ := hN ε hε
    refine ⟨H, hH, η, hη, C', fun x hx i j hi hj z hz => ?_⟩
    obtain ⟨h1, h2⟩ := hC' x hx
    have hz' : ent B0 B1 i x j = z := by rw [ent_restr A0 A1 q x i j hi hj]; exact hz
    have hfin : ent B0 B1 i x j ≠ ⊤ := by rw [hz']; exact WithTop.coe_ne_top
    have hR : entR B0 B1 i x j = z := by
      have := ent_eq_entR B0 B1 hfin; rw [hz'] at this; exact_mod_cast this.symm
    have hlo := minEnt_le B0 B1 hfin
    have hhi := le_maxEnt B0 B1 hfin
    rw [hR] at hlo hhi
    exact ⟨by linarith, by linarith⟩

end Components

/-! ## The rate of a terminal support configuration -/

section Configuration

variable (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ) (e z : List Bool)

/-- The support after reading `u`: the states with a finite initial path. -/
def sup (u : List Bool) (s : Fin d) : Prop := rowWord A0 A1 α u s ≠ ⊤

/-- `q` is a reflexive point of the marker occupied from the support `X`. -/
def Occ (X : Fin d → Prop) (q : Fin d) : Prop :=
  supp A0 A1 e q q ∧ ∃ s, X s ∧ supp A0 A1 e s q

/-- The principal row of `q` has a point that reaches the terminal support
reading `z`. -/
def Elig (q : Fin d) : Prop :=
  ∃ t, supp A0 A1 e q t ∧ pairing (rowWord A0 A1 (unitRow t) z) β ≠ ⊤

/-- `j` reaches the terminal support reading `e e z`. -/
def Cont (j : Fin d) : Prop := pairing (rowWord A0 A1 (unitRow j) (e ++ e ++ z)) β ≠ ⊤

/-- The number of states reachable from `i`. -/
noncomputable def nreach (i : Fin d) : ℕ := by
  classical exact (Finset.univ.filter fun k => Reach A0 A1 i k).card

lemma sup_append {u v : List Bool} {s s' : Fin d} (hs : sup A0 A1 α u s) (h : supp A0 A1 v s s') :
    sup A0 A1 α (u ++ v) s' := by
  unfold sup; rw [rowWord_append]
  exact (rowWord_ne_top_iff A0 A1 _ v s').mpr ⟨s, hs, h⟩

lemma sup_append_iff {u v : List Bool} {s' : Fin d} :
    sup A0 A1 α (u ++ v) s' ↔ ∃ s, sup A0 A1 α u s ∧ supp A0 A1 v s s' := by
  unfold sup; rw [rowWord_append, rowWord_ne_top_iff]

lemma pairing_split {j : Fin d} {u v : List Bool}
    (h : pairing (rowWord A0 A1 (unitRow j) (u ++ v)) β ≠ ⊤) :
    ∃ t, supp A0 A1 u j t ∧ pairing (rowWord A0 A1 (unitRow t) v) β ≠ ⊤ := by
  classical
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨j, Finset.mem_univ _⟩
  rw [rowWord_append] at h
  -- the pairing is a minimum over end points
  unfold pairing at h
  obtain ⟨t2, -, ht2⟩ := Finset.exists_mem_eq_inf _ hne
    fun t2 => rowWord A0 A1 (rowWord A0 A1 (unitRow j) u) v t2 + β t2
  rw [ht2] at h
  obtain ⟨h1, h2⟩ := WithTop.add_ne_top.mp h
  obtain ⟨t, ht, htt2⟩ := (rowWord_ne_top_iff A0 A1 _ v t2).mp h1
  refine ⟨t, ?_, ?_⟩
  · exact ht
  · have hle : pairing (rowWord A0 A1 (unitRow t) v) β ≤ rowWord A0 A1 (unitRow t) v t2 + β t2 :=
      Finset.inf_le (f := fun t2 => rowWord A0 A1 (unitRow t) v t2 + β t2) (Finset.mem_univ t2)
    refine ne_top_of_le_ne_top ?_ hle
    exact WithTop.add_ne_top.mpr ⟨htt2, h2⟩

lemma pairing_join {j t : Fin d} {u v : List Bool} (hu : supp A0 A1 u j t)
    (hv : pairing (rowWord A0 A1 (unitRow t) v) β ≠ ⊤) :
    pairing (rowWord A0 A1 (unitRow j) (u ++ v)) β ≠ ⊤ := by
  rw [rowWord_append]
  have h1 : rowWord A0 A1 (rowWord A0 A1 (unitRow j) u) v ≤
      fun j' => rowWord A0 A1 (unitRow j) u t + rowWord A0 A1 (unitRow t) v j' :=
    fun j' => rowWord_le_through A0 A1 _ t v j'
  have h2 := pairing_mono h1 β
  rw [pairing_add_const] at h2
  exact ne_top_of_le_ne_top (WithTop.add_ne_top.mpr ⟨hu, hv⟩) h2

lemma nreach_le {i k : Fin d} (h : Reach A0 A1 i k) : nreach A0 A1 k ≤ nreach A0 A1 i := by
  classical
  unfold nreach
  apply Finset.card_le_card
  intro m hm
  simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hm ⊢
  exact reach_trans A0 A1 h hm

lemma nreach_lt {i k : Fin d} (h : Reach A0 A1 i k) (hk : ¬ Reach A0 A1 k i) :
    nreach A0 A1 k < nreach A0 A1 i := by
  classical
  unfold nreach
  apply Finset.card_lt_card
  refine ⟨fun m hm => ?_, fun hsub => hk ?_⟩
  · simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hm ⊢
    exact reach_trans A0 A1 h hm
  · have := hsub (Finset.mem_filter.mpr ⟨Finset.mem_univ i, reach_refl A0 A1 i⟩)
    exact (Finset.mem_filter.mp this).2

lemma nreach_eq {i k : Fin d} (h : Reach A0 A1 i k) (hk : Reach A0 A1 k i) :
    nreach A0 A1 k = nreach A0 A1 i :=
  le_antisymm (nreach_le A0 A1 h) (nreach_le A0 A1 hk)

/-- The eligible occupied reflexive points of a support. -/
noncomputable def eoSet (X : Fin d → Prop) : Finset (Fin d) := by
  classical exact Finset.univ.filter fun q => Occ A0 A1 e X q ∧ Elig A0 A1 β e z q

lemma mem_eoSet {X : Fin d → Prop} {q : Fin d} :
    q ∈ eoSet A0 A1 β e z X ↔ Occ A0 A1 e X q ∧ Elig A0 A1 β e z q := by
  classical
  unfold eoSet; simp

/-- The least internal entry of `P` over the components of the eligible
occupied points of `X`. -/
noncomputable def lbX (X : Fin d → Prop) (P : List Bool) : ℝ :=
  if h : (eoSet A0 A1 β e z X).Nonempty then
    (eoSet A0 A1 β e z X).inf' h fun q => minEnt (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) P
  else 0

variable (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)

include hidem hmin in
/-- Lower half for one piece: a finite entry over a piece
containing the marker, between two points of one component, is at least
the least internal entry over the eligible occupied components of the
final support. -/
theorem piece_lower {pre P1 P2 rest : List Bool} {k k' j' : Fin d} (hk : sup A0 A1 α pre k)
    (hsame : Reach A0 A1 k' k) {z1 : ℝ} (hz1 : ent A0 A1 k (P1 ++ e ++ P2) k' = z1)
    (hrest : supp A0 A1 rest k' j') (hj' : Cont A0 A1 β e z j') :
    lbX A0 A1 β e z (sup A0 A1 α (pre ++ (P1 ++ e ++ P2) ++ rest)) (P1 ++ e ++ P2) ≤ z1 := by
  have hR := supp_mul A0 A1
  set E := supp A0 A1 e
  have hEidem : relComp E E = E := by rw [← hR, hidem]
  have hfin : supp A0 A1 (P1 ++ e ++ P2) k k' := by
    change ent A0 A1 k _ k' ≠ ⊤; rw [hz1]; exact WithTop.coe_ne_top
  obtain ⟨b, hb, hbk'⟩ := (supp_append A0 A1 _ _ k k').mp hfin
  obtain ⟨a, hka, hab⟩ := (supp_append A0 A1 _ _ k b).mp hb
  obtain ⟨p, hap, hpp, hpb⟩ := idem_factor E hEidem hab
  set y := P2 ++ rest
  obtain ⟨q, hqq, hpq, w, hwq⟩ := transport_word (supp A0 A1) hR e hidem hmin y hpp
  have hpq' : supp A0 A1 (e ++ y ++ e) p q := by rw [hpq]; exact hqq
  -- `q` lies in the component of `k` and `k'`
  have hRkq : Reach A0 A1 k q :=
    reach_trans A0 A1 ⟨P1, hka⟩ (reach_trans A0 A1 ⟨e, hap⟩ ⟨_, hpq'⟩)
  have hRqk' : Reach A0 A1 q k' :=
    reach_trans A0 A1 ⟨w, hwq⟩ (reach_trans A0 A1 ⟨e, hpb⟩ ⟨P2, hbk'⟩)
  have hsk : scc A0 A1 q k := ⟨reach_trans A0 A1 hRqk' hsame, hRkq⟩
  have hsk' : scc A0 A1 q k' := ⟨hRqk', reach_trans A0 A1 hsame hRkq⟩
  -- `q` is occupied at the final marker
  have hocc : Occ A0 A1 e (sup A0 A1 α (pre ++ (P1 ++ e ++ P2) ++ rest)) q := by
    refine ⟨hqq, ?_⟩
    obtain ⟨s1, hps1, hs1q⟩ := (supp_append A0 A1 (e ++ y) e p q).mp hpq'
    refine ⟨s1, ?_, hs1q⟩
    have ha : sup A0 A1 α (pre ++ P1) a := sup_append A0 A1 α hk hka
    have has1 : supp A0 A1 (e ++ y) a s1 := by
      obtain ⟨m, hpm, hms1⟩ := (supp_append A0 A1 e y p s1).mp hps1
      exact (supp_append A0 A1 e y a s1).mpr ⟨m, idem_trans E hEidem hap hpm, hms1⟩
    have := sup_append A0 A1 α ha has1
    simpa [y, List.append_assoc] using this
  -- `q` is eligible
  have helig : Elig A0 A1 β e z q := by
    have hj'' : pairing (rowWord A0 A1 (unitRow j') (e ++ (e ++ z))) β ≠ ⊤ := by
      simpa [Cont, List.append_assoc] using hj'
    obtain ⟨t0, hj't0, ht0⟩ := pairing_split A0 A1 β hj''
    obtain ⟨t1, ht0t1, ht1⟩ := pairing_split A0 A1 β ht0
    have hpt0 : supp A0 A1 (e ++ y ++ e) p t0 := by
      rw [hR, hR]
      refine ⟨j', ⟨b, hpb, ?_⟩, hj't0⟩
      rw [hR]; exact ⟨k', hbk', hrest⟩
    have hqt0 : E q t0 := by rw [hpq] at hpt0; exact hpt0
    exact ⟨t1, idem_trans E hEidem hqt0 ht0t1, ht1⟩
  have hmem : q ∈ eoSet A0 A1 β e z (sup A0 A1 α (pre ++ (P1 ++ e ++ P2) ++ rest)) :=
    (mem_eoSet A0 A1 β e z).mpr ⟨hocc, helig⟩
  unfold lbX
  rw [dif_pos ⟨q, hmem⟩]
  refine le_trans (Finset.inf'_le _ hmem) ?_
  have hzC : ent (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) k (P1 ++ e ++ P2) k' = z1 := by
    rw [ent_restr A0 A1 q _ k k' hsk hsk']; exact hz1
  have hfinC : ent (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) k (P1 ++ e ++ P2) k' ≠ ⊤ := by
    rw [hzC]; exact WithTop.coe_ne_top
  have h1 := minEnt_le _ _ hfinC
  have h2 := ent_eq_entR _ _ hfinC
  rw [hzC] at h2
  have h3 : entR (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) k (P1 ++ e ++ P2) k' = z1 := by
    exact_mod_cast h2.symm
  rw [h3] at h1
  exact h1

/-- The value credited to a piece: `lbX` when it contains the marker. -/
noncomputable def pieceVal (X : Fin d → Prop) (P : List Bool) : ℝ := by
  classical exact if e <:+: P then lbX A0 A1 β e z X P else 0

/-- A finite entry splits through a state. -/
lemma ent_split_real {k j : Fin d} {u v : List Bool} {zv : ℝ} (h : ent A0 A1 k (u ++ v) j = zv) :
    ∃ (k' : Fin d) (z1 z2 : ℝ), ent A0 A1 k u k' = z1 ∧ ent A0 A1 k' v j = z2 ∧ z1 + z2 = zv := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨k, Finset.mem_univ _⟩
  rw [ent_append] at h
  obtain ⟨k', -, hk'⟩ := Finset.exists_mem_eq_inf _ hne fun k' => ent A0 A1 k u k' + ent A0 A1 k' v j
  rw [hk'] at h
  obtain ⟨z1, z2, h1, h2, h3⟩ := coe_add_split h
  exact ⟨k', z1, z2, h1, h2, h3⟩

include hidem hmin in
/-- Lower half: along any finite entry over a list of
pieces, ending at a point that continues to the terminal support, the
pieces inside one component and containing the marker are credited
`lbX`, every other piece at least `-C0`, and each of the at most `d`
component changes costs at most `Dmax + C0`. -/
theorem chain_lower (C0 Dmax : ℝ) (hC0 : 0 ≤ C0) (hD : 0 ≤ Dmax)
    (hpath : ∀ i j, Accessible A0 A1 α i → Coaccessible A0 A1 β j →
      ∀ (w : List Bool) (x : ℝ), ent A0 A1 i w j = x → -C0 ≤ x) :
    ∀ (Ps : List (List Bool)) (pre : List Bool) (k j' : Fin d) (zv : ℝ),
      sup A0 A1 α pre k → ent A0 A1 k Ps.flatten j' = zv → Cont A0 A1 β e z j' →
      (∀ P ∈ Ps, pieceVal A0 A1 β e z (sup A0 A1 α (pre ++ Ps.flatten)) P ≤ Dmax) →
      (Ps.map (pieceVal A0 A1 β e z (sup A0 A1 α (pre ++ Ps.flatten)))).sum -
        ((nreach A0 A1 k : ℝ) - nreach A0 A1 j') * (Dmax + C0) - Ps.length * C0 ≤ zv := by
  intro Ps
  induction Ps with
  | nil =>
    intro pre k j' zv _ hz _ _
    simp only [List.flatten_nil, ent_nil, unitRow] at hz
    by_cases hj : j' = k
    · subst hj
      simp only [if_true] at hz
      have : zv = 0 := by exact_mod_cast hz.symm
      simp [this]
    · simp [hj] at hz
  | cons P Ps ih =>
    intro pre k j' zv hk hz hj' hD'
    rw [List.flatten_cons] at hz
    obtain ⟨k', z1, z2, h1, h2, h3⟩ := ent_split_real A0 A1 hz
    have hk' : sup A0 A1 α (pre ++ P) k' := sup_append A0 A1 α hk (by
      change ent A0 A1 k P k' ≠ ⊤; rw [h1]; exact WithTop.coe_ne_top)
    have hX : sup A0 A1 α (pre ++ (P :: Ps).flatten) = sup A0 A1 α (pre ++ P ++ Ps.flatten) := by
      rw [List.flatten_cons, List.append_assoc]
    rw [hX] at hD' ⊢
    have ih' := ih (pre ++ P) k' j' z2 hk' h2 hj' (fun P' hP' => hD' P' (List.mem_cons_of_mem _ hP'))
    have hrest : supp A0 A1 Ps.flatten k' j' := by
      change ent A0 A1 k' _ j' ≠ ⊤; rw [h2]; exact WithTop.coe_ne_top
    -- accessibility facts for the crude bound
    have hacc : Accessible A0 A1 α k := ⟨pre, hk⟩
    have hcoacc : Coaccessible A0 A1 β k' :=
      ⟨Ps.flatten ++ (e ++ e ++ z), pairing_join A0 A1 β hrest hj'⟩
    have hcrude : -C0 ≤ z1 := hpath k k' hacc hcoacc P z1 h1
    have hPD := hD' P (List.mem_cons_self)
    have hRkk' : Reach A0 A1 k k' := ⟨P, by change ent A0 A1 k P k' ≠ ⊤; rw [h1]; exact WithTop.coe_ne_top⟩
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    push_cast
    by_cases hsame : Reach A0 A1 k' k
    · have hn : nreach A0 A1 k' = nreach A0 A1 k := nreach_eq A0 A1 hRkk' hsame
      have hpiece : pieceVal A0 A1 β e z (sup A0 A1 α (pre ++ P ++ Ps.flatten)) P - C0 ≤ z1 := by
        classical
        unfold pieceVal
        split_ifs with hinf
        · obtain ⟨P1, P2, rfl⟩ := hinf
          have := piece_lower A0 A1 α β e z hidem hmin hk hsame h1 hrest hj'
          linarith
        · linarith
      rw [hn] at ih'
      linarith
    · have hn : nreach A0 A1 k' < nreach A0 A1 k := nreach_lt A0 A1 hRkk' hsame
      have hn' : (nreach A0 A1 k' : ℝ) + 1 ≤ nreach A0 A1 k := by exact_mod_cast hn
      nlinarith

lemma pairing_through (r : Fin d → WithTop ℝ) (v : List Bool) (t : Fin d) :
    pairing (rowWord A0 A1 r v) β ≤ r t + pairing (rowWord A0 A1 (unitRow t) v) β := by
  have h1 : rowWord A0 A1 r v ≤ fun j' => r t + rowWord A0 A1 (unitRow t) v j' :=
    fun j' => rowWord_le_through A0 A1 _ t v j'
  have h2 := pairing_mono h1 β
  rwa [pairing_add_const] at h2

include hidem hmin in
/-- Upper half: an eligible point occupied at the final
marker of `pre e e y e e z` is reached, through the marker block `e y e`
inside its own component, from a point occupied at the first marker. -/
theorem config_upper {pre y : List Bool} {q : Fin d}
    (hocc : Occ A0 A1 e (sup A0 A1 α (pre ++ e ++ e ++ y)) q) (helig : Elig A0 A1 β e z q) :
    ∃ s0 p' t, scc A0 A1 q p' ∧ sup A0 A1 α pre s0 ∧ supp A0 A1 e s0 p' ∧
      supp A0 A1 (e ++ y ++ e) p' q ∧ supp A0 A1 e q t ∧
      pairing (rowWord A0 A1 (unitRow t) z) β ≠ ⊤ ∧
      wordValue A0 A1 α β (pre ++ e ++ e ++ y ++ e ++ e ++ z) ≤
        rowWord A0 A1 α pre s0 + ent A0 A1 s0 e p' + ent A0 A1 p' (e ++ y ++ e) q +
          ent A0 A1 q e t + pairing (rowWord A0 A1 (unitRow t) z) β := by
  have hR := supp_mul A0 A1
  have hEidem : relComp (supp A0 A1 e) (supp A0 A1 e) = (supp A0 A1 e) := by rw [← hR, hidem]
  obtain ⟨hqq, s, hs, hsq⟩ := hocc
  obtain ⟨t, hqt, ht⟩ := helig
  -- back to the first marker
  have hs' : sup A0 A1 α (pre ++ (e ++ e ++ y)) s := by simpa [List.append_assoc] using hs
  obtain ⟨s0, hs0, hs0s⟩ := (sup_append_iff A0 A1 α).mp hs'
  have hs0s' : supp A0 A1 (e ++ y) s0 s := by
    have h1 := hs0s
    rw [hR (e ++ e) y, hidem, ← hR] at h1; exact h1
  obtain ⟨m, hs0m, hms⟩ := (supp_append A0 A1 e y s0 s).mp hs0s'
  obtain ⟨p, hs0p, hpp, hpm⟩ := idem_factor (supp A0 A1 e) hEidem hs0m
  have hg : InLocal (supp A0 A1 e) (supp A0 A1 (e ++ y ++ e)) := marker_inLocal (supp A0 A1) hR e hidem y
  have hgpq : (supp A0 A1 (e ++ y ++ e)) p q := by
    rw [hR, hR]; exact ⟨s, ⟨m, hpm, hms⟩, hsq⟩
  -- an inverse of the marker element realized by a word
  obtain ⟨h0, -, hgh0, -⟩ := marker_inverse (supp A0 A1) hR e hidem hmin y
  obtain ⟨n, hn, hpow⟩ := lpow_eq_E (supp A0 A1 e) hEidem hg hgh0
  have hword : ∀ k, ∃ w, lpow (supp A0 A1 e) (supp A0 A1 (e ++ y ++ e)) k = supp A0 A1 w := by
    intro k
    induction k with
    | zero => exact ⟨e, rfl⟩
    | succ k ih =>
      obtain ⟨w, hw⟩ := ih
      exact ⟨w ++ (e ++ y ++ e), by rw [lpow_succ, hw]; exact (hR _ _).symm⟩
  obtain ⟨wh, hwh⟩ := hword (n - 1)
  have hhH : InLocal (supp A0 A1 e) (lpow (supp A0 A1 e) (supp A0 A1 (e ++ y ++ e)) (n - 1)) :=
    lpow_inLocal (supp A0 A1 e) hEidem hg (n - 1)
  have hHg : relComp (lpow (supp A0 A1 e) (supp A0 A1 (e ++ y ++ e)) (n - 1))
      (supp A0 A1 (e ++ y ++ e)) = supp A0 A1 e := by
    rw [← lpow_succ, show n - 1 + 1 = n by omega, hpow]
  have hghH : relComp (supp A0 A1 (e ++ y ++ e))
      (lpow (supp A0 A1 e) (supp A0 A1 (e ++ y ++ e)) (n - 1)) = supp A0 A1 e := by
    rw [lpow_comm (supp A0 A1 e) hEidem hg, hHg]
  obtain ⟨p', hp'p', hhHq, hgp'⟩ := transport_row (supp A0 A1 e) hEidem hhH hg hHg hghH hqq
  have hp'q : (supp A0 A1 (e ++ y ++ e)) p' q := by rw [hgp']; exact hqq
  have hqp' : supp A0 A1 wh q p' := by rw [← hwh, hhHq]; exact hp'p'
  have hsc : scc A0 A1 q p' := ⟨⟨wh, hqp'⟩, ⟨_, hp'q⟩⟩
  -- `p'` is occupied at the first marker
  have hpp' : (supp A0 A1 e) p p' := by
    rw [← hghH]; exact ⟨q, hgpq, by rw [hhHq]; exact hp'p'⟩
  have hs0p' : (supp A0 A1 e) s0 p' := idem_trans (supp A0 A1 e) hEidem hs0p hpp'
  refine ⟨s0, p', t, hsc, hs0, hs0p', hp'q, hqt, ht, ?_⟩
  -- the cost of the path
  have hw : pre ++ e ++ e ++ y ++ e ++ e ++ z = pre ++ (e ++ ((e ++ y ++ e) ++ (e ++ z))) := by
    simp [List.append_assoc]
  rw [hw]
  unfold wordValue
  calc pairing (rowWord A0 A1 α (pre ++ (e ++ ((e ++ y ++ e) ++ (e ++ z))))) β
      ≤ rowWord A0 A1 α pre s0 +
          pairing (rowWord A0 A1 (unitRow s0) (e ++ ((e ++ y ++ e) ++ (e ++ z)))) β := by
        rw [rowWord_append]; exact pairing_through A0 A1 β _ _ s0
    _ ≤ rowWord A0 A1 α pre s0 + (ent A0 A1 s0 e p' +
          pairing (rowWord A0 A1 (unitRow p') ((e ++ y ++ e) ++ (e ++ z))) β) := by
        refine add_le_add le_rfl ?_
        rw [rowWord_append]; exact pairing_through A0 A1 β _ _ p'
    _ ≤ rowWord A0 A1 α pre s0 + (ent A0 A1 s0 e p' + (ent A0 A1 p' (e ++ y ++ e) q +
          pairing (rowWord A0 A1 (unitRow q) (e ++ z)) β)) := by
        refine add_le_add le_rfl (add_le_add le_rfl ?_)
        rw [rowWord_append]; exact pairing_through A0 A1 β _ _ q
    _ ≤ rowWord A0 A1 α pre s0 + (ent A0 A1 s0 e p' + (ent A0 A1 p' (e ++ y ++ e) q +
          (ent A0 A1 q e t + pairing (rowWord A0 A1 (unitRow t) z) β))) := by
        refine add_le_add le_rfl (add_le_add le_rfl (add_le_add le_rfl ?_))
        rw [rowWord_append]; exact pairing_through A0 A1 β _ _ t
    _ = _ := by simp only [add_assoc]

end Configuration

/-! ## Component rates and the configuration rate `μ` -/

section ConfigRate

variable (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ) (e z : List Bool)
  (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)

/-- `x` is fair for every window length up to `H`. -/
def FairU (H : ℕ) (η : ℝ) (x : List Bool) : Prop := ∀ H', 1 ≤ H' → H' ≤ H → Fair H' η x

include hidem hmin in
/-- The rate `λ_q` of the component of a reflexive point `q` (`0` otherwise). -/
noncomputable def compRate (q : Fin d) : ℝ := by
  classical exact
    if h : supp A0 A1 e q q then Classical.choose (comp_rate A0 A1 e hidem hmin h) else 0

include hidem hmin in
lemma compRate_spec {q : Fin d} (hq : supp A0 A1 e q q) :
    (∀ δ C0 : ℝ, (∀ i j, scc A0 A1 q i → scc A0 A1 q j → ∀ (x : List Bool) (z : ℝ),
      ent A0 A1 i x j = z → δ * x.length - C0 ≤ z) → δ ≤ compRate A0 A1 e hidem hmin q) ∧
    ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, 1 ≤ H ∧ ∃ η : ℝ, 0 < η ∧ ∃ C' : ℝ, ∀ x : List Bool, Fair H η x →
      ∀ i j, scc A0 A1 q i → scc A0 A1 q j → ∀ z : ℝ, ent A0 A1 i x j = z →
        (compRate A0 A1 e hidem hmin q - ε) * x.length - C' ≤ z ∧
          z ≤ (compRate A0 A1 e hidem hmin q + ε) * x.length + C' := by
  classical
  unfold compRate; rw [dif_pos hq]
  exact Classical.choose_spec (comp_rate A0 A1 e hidem hmin hq)

include hidem hmin in
/-- (N) uniformly over all components of reflexive points. -/
theorem uniform_N (ε : ℝ) (hε : 0 < ε) : ∃ H : ℕ, 1 ≤ H ∧ ∃ η : ℝ, 0 < η ∧ ∃ C' : ℝ,
    ∀ q, supp A0 A1 e q q → ∀ x : List Bool, FairU H η x →
      ∀ i j, scc A0 A1 q i → scc A0 A1 q j → ∀ z : ℝ, ent A0 A1 i x j = z →
        (compRate A0 A1 e hidem hmin q - ε) * x.length - C' ≤ z ∧
          z ≤ (compRate A0 A1 e hidem hmin q + ε) * x.length + C' := by
  classical
  have hq : ∀ q : Fin d, ∃ H : ℕ, 1 ≤ H ∧ ∃ η : ℝ, 0 < η ∧ ∃ C' : ℝ,
      supp A0 A1 e q q → ∀ x : List Bool, Fair H η x →
      ∀ i j, scc A0 A1 q i → scc A0 A1 q j → ∀ z : ℝ, ent A0 A1 i x j = z →
        (compRate A0 A1 e hidem hmin q - ε) * x.length - C' ≤ z ∧
          z ≤ (compRate A0 A1 e hidem hmin q + ε) * x.length + C' := by
    intro q
    by_cases hqq : supp A0 A1 e q q
    · obtain ⟨H, hH, η, hη, C', h⟩ := (compRate_spec A0 A1 e hidem hmin hqq).2 ε hε
      exact ⟨H, hH, η, hη, C', fun _ => h⟩
    · exact ⟨1, le_rfl, 1, one_pos, 0, fun h => absurd h hqq⟩
  choose Hf hHf ηf hηf Cf hf using hq
  refine ⟨Finset.univ.sup Hf + 1, by omega, ?_⟩
  by_cases hd : (Finset.univ : Finset (Fin d)).Nonempty
  · refine ⟨Finset.univ.inf' hd ηf, (Finset.lt_inf'_iff hd).mpr fun q _ => hηf q,
      Finset.univ.sup' hd Cf, fun q hqq x hx i j hi hj z hz => ?_⟩
    have hH1 : Hf q ≤ Finset.univ.sup Hf + 1 :=
      le_trans (Finset.le_sup (f := Hf) (Finset.mem_univ q)) (Nat.le_succ _)
    have hfair : Fair (Hf q) (ηf q) x := by
      intro p hp
      refine le_trans (hx (Hf q) (hHf q) hH1 p hp) ?_
      exact mul_le_mul_of_nonneg_right (Finset.inf'_le _ (Finset.mem_univ q)) (Nat.cast_nonneg _)
    obtain ⟨h1, h2⟩ := hf q hqq x hfair i j hi hj z hz
    have hC : Cf q ≤ Finset.univ.sup' hd Cf := Finset.le_sup' _ (Finset.mem_univ q)
    exact ⟨by linarith, by linarith⟩
  · refine ⟨1, one_pos, 0, fun q => absurd ⟨q, Finset.mem_univ q⟩ hd⟩

/-- The configuration rate `μ(X)`: the least component rate over the
eligible occupied points of `X` (`0` when there is none). -/
noncomputable def muX (X : Fin d → Prop) : ℝ :=
  if h : (eoSet A0 A1 β e z X).Nonempty then
    (eoSet A0 A1 β e z X).inf' h (compRate A0 A1 e hidem hmin)
  else 0

include hidem hmin in
/-- A piece containing the marker and fair up to window `H` is credited at
least `(μ(X) - ε) |P| - C'`; every piece at least `-B |P|`. -/
lemma pieceVal_bounds (he : e ≠ []) (ε : ℝ) (hε : 0 ≤ ε) (H : ℕ) (η C' : ℝ) (hC' : 0 ≤ C')
    (hN : ∀ q, supp A0 A1 e q q → ∀ x : List Bool, FairU H η x →
      ∀ i j, scc A0 A1 q i → scc A0 A1 q j → ∀ z : ℝ, ent A0 A1 i x j = z →
        (compRate A0 A1 e hidem hmin q - ε) * x.length - C' ≤ z ∧
          z ≤ (compRate A0 A1 e hidem hmin q + ε) * x.length + C')
    (X : Fin d → Prop) (P : List Bool) :
    -(entBound A0 A1 * P.length) ≤ pieceVal A0 A1 β e z X P ∧
      pieceVal A0 A1 β e z X P ≤ entBound A0 A1 * P.length ∧
      (FairU H η P → e <:+: P →
        (muX A0 A1 β e z hidem hmin X - ε) * P.length - C' ≤ pieceVal A0 A1 β e z X P) := by
  classical
  have hB := entBound_nonneg A0 A1
  have hl : (0 : ℝ) ≤ P.length := Nat.cast_nonneg _
  -- every component minimum of `P` is within `B |P|` of zero
  have hq_abs : ∀ q, |minEnt (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) P| ≤
      entBound A0 A1 * P.length := by
    intro q
    rw [mul_comm]
    refine le_trans (minEnt_abs_le _ _ P) (mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _))
    unfold entBound
    refine Finset.sum_le_sum fun c _ => Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun k _ => ?_
    rw [digitMat_restr]
    split_ifs
    · exact le_rfl
    · simp
  have hlb_abs : |lbX A0 A1 β e z X P| ≤ entBound A0 A1 * P.length := by
    unfold lbX
    split_ifs with h
    · obtain ⟨q, -, hq⟩ := Finset.exists_mem_eq_inf' h
        fun q => minEnt (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) P
      rw [hq]; exact hq_abs q
    · simpa using mul_nonneg hB hl
  have hpv_abs : |pieceVal A0 A1 β e z X P| ≤ entBound A0 A1 * P.length := by
    unfold pieceVal
    split_ifs
    · exact hlb_abs
    · simpa using mul_nonneg hB hl
  rw [abs_le] at hpv_abs
  refine ⟨hpv_abs.1, hpv_abs.2, fun hfair hinf => ?_⟩
  have hPne : P ≠ [] := by
    intro h; rw [h] at hinf; exact he (List.eq_nil_of_infix_nil hinf)
  unfold pieceVal; rw [if_pos hinf]
  unfold lbX muX
  split_ifs with h
  · refine Finset.le_inf' h _ fun q hq => ?_
    have hqq := ((mem_eoSet A0 A1 β e z).mp hq).1.1
    have hnk := scc_nonkilling A0 A1 e hidem hmin hqq P
    obtain ⟨ij, hij, heq⟩ := Finset.exists_mem_eq_inf' hnk
      fun ij => entR (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) ij.1 P ij.2
    have hfin := (mem_finPairs _ _).mp hij
    have hmem := restr_supp_mem A0 A1 hPne hfin
    have h2 := ent_eq_entR _ _ hfin
    rw [ent_restr A0 A1 q P ij.1 ij.2 hmem.1 hmem.2] at h2
    have hb := (hN q hqq P hfair ij.1 ij.2 hmem.1 hmem.2 _ h2).1
    have hmu : (eoSet A0 A1 β e z X).inf' h (compRate A0 A1 e hidem hmin) ≤
        compRate A0 A1 e hidem hmin q := Finset.inf'_le _ hq
    have hmin_eq : minEnt (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) P =
        entR (restr (scc A0 A1 q) A0) (restr (scc A0 A1 q) A1) ij.1 P ij.2 := by
      unfold minEnt; rw [dif_pos hnk, heq]
    rw [hmin_eq]
    have : ((eoSet A0 A1 β e z X).inf' h (compRate A0 A1 e hidem hmin) - ε) * P.length ≤
        (compRate A0 A1 e hidem hmin q - ε) * P.length :=
      mul_le_mul_of_nonneg_right (by linarith) hl
    linarith
  · nlinarith

lemma nreach_le_d (i : Fin d) : nreach A0 A1 i ≤ d := by
  classical
  unfold nreach
  exact le_trans (Finset.card_filter_le _ _) (by simp)

/-- The credit of a piece in the final lower bound. -/
noncomputable def pieceBound (H : ℕ) (η mu ε K : ℝ) (P : List Bool) : ℝ := by
  classical exact
    if FairU H η P ∧ e <:+: P then (mu - ε) * P.length - K else -(entBound A0 A1 * P.length)

lemma restr_entBound_le (C : Fin d → Prop) :
    entBound (restr C A0) (restr C A1) ≤ entBound A0 A1 := by
  classical
  unfold entBound
  refine Finset.sum_le_sum fun c _ => Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun k _ => ?_
  rw [digitMat_restr]
  split_ifs
  · exact le_rfl
  · simp

lemma maxEnt_flatten (B0 B1 : Fin d → Fin d → WithTop ℝ) (hnk : ∀ w, (finPairs B0 B1 w).Nonempty) :
    ∀ Ys : List (List Bool), maxEnt B0 B1 Ys.flatten ≤ (Ys.map (maxEnt B0 B1)).sum := by
  intro Ys
  induction Ys with
  | nil =>
    have := maxEnt_abs_le B0 B1 []
    simp only [List.length_nil, Nat.cast_zero, zero_mul, abs_nonpos_iff] at this
    simp [this]
  | cons Y Ys ih =>
    rw [List.flatten_cons, List.map_cons, List.sum_cons]
    exact le_trans (maxEnt_sub B0 B1 hnk Y Ys.flatten) (add_le_add le_rfl ih)

/-- A finite initial row value is at most `Sα + B |u|`. -/
lemma rowWord_val_le {u : List Bool} {s : Fin d} {x : ℝ} (h : rowWord A0 A1 α u s = x) :
    x ≤ (∑ i : Fin d, |WithTop.untopD 0 (α i)|) + entBound A0 A1 * u.length := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨s, Finset.mem_univ _⟩
  rw [rowWord_eq_inf] at h
  obtain ⟨i, -, hi⟩ := Finset.exists_mem_eq_inf _ hne fun i => α i + ent A0 A1 i u s
  rw [hi] at h
  obtain ⟨a, b, ha, hb, hab⟩ := coe_add_split h
  have h1 : |WithTop.untopD 0 (α i)| ≤ ∑ i : Fin d, |WithTop.untopD 0 (α i)| :=
    Finset.single_le_sum (f := fun i => |WithTop.untopD 0 (α i)|) (fun _ _ => abs_nonneg _)
      (Finset.mem_univ i)
  rw [ha] at h1
  have h2 := ent_abs_le A0 A1 hb
  rw [← hab]
  have : a ≤ |a| := le_abs_self a
  have : b ≤ |b| := le_abs_self b
  change |a| ≤ _ at h1
  nlinarith

/-- A finite terminal pairing value is at most `B |z| + Sβ`. -/
lemma pairing_val_le {t : Fin d} {x : ℝ} (h : pairing (rowWord A0 A1 (unitRow t) z) β = x) :
    x ≤ entBound A0 A1 * z.length + ∑ i : Fin d, |WithTop.untopD 0 (β i)| := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨t, Finset.mem_univ _⟩
  unfold pairing at h
  obtain ⟨j, -, hj⟩ := Finset.exists_mem_eq_inf _ hne fun j => rowWord A0 A1 (unitRow t) z j + β j
  rw [hj] at h
  obtain ⟨a, b, ha, hb, hab⟩ := coe_add_split h
  have h1 : |WithTop.untopD 0 (β j)| ≤ ∑ i : Fin d, |WithTop.untopD 0 (β i)| :=
    Finset.single_le_sum (f := fun i => |WithTop.untopD 0 (β i)|) (fun _ _ => abs_nonneg _)
      (Finset.mem_univ j)
  rw [hb] at h1
  have h2 := ent_abs_le A0 A1 (show ent A0 A1 t z j = a from ha)
  rw [← hab]
  have : a ≤ |a| := le_abs_self a
  have : b ≤ |b| := le_abs_self b
  change |b| ≤ _ at h1
  nlinarith

/-- The debit of a piece in the final upper bound. -/
noncomputable def pieceUB (H : ℕ) (η r ε K : ℝ) (P : List Bool) : ℝ := by
  classical exact if FairU H η P then (r + ε) * P.length + K else entBound A0 A1 * P.length

include hidem hmin in
/-- Upper half in final form: for an eligible point `q`
occupied at the final marker of `pre e e Y_1 ... Y_n e e z`, the value is at
most the rate of `q`'s component times the total length of the fair
pieces, up to `ε` per letter, a constant per piece, and `B` per letter of
the other pieces and of `pre`. -/
theorem word_upper (ε : ℝ) (hε : 0 < ε) :
    ∃ H : ℕ, 1 ≤ H ∧ ∃ η : ℝ, 0 < η ∧ ∃ K : ℝ, 0 ≤ K ∧
      ∀ (pre : List Bool) (Ys : List (List Bool)) (q : Fin d),
        Occ A0 A1 e (sup A0 A1 α (pre ++ e ++ e ++ Ys.flatten)) q → Elig A0 A1 β e z q →
        wordValue A0 A1 α β (pre ++ e ++ e ++ Ys.flatten ++ e ++ e ++ z) ≤
          ((K + entBound A0 A1 * pre.length +
            (Ys.map (pieceUB A0 A1 H η (compRate A0 A1 e hidem hmin q) ε K)).sum : ℝ) : WithTop ℝ) := by
  classical
  obtain ⟨H, hH, η, hη, C', hN⟩ := uniform_N A0 A1 e hidem hmin ε hε
  set B := entBound A0 A1
  have hB : 0 ≤ B := entBound_nonneg A0 A1
  set Sα : ℝ := ∑ i : Fin d, |WithTop.untopD 0 (α i)|
  set Sβ : ℝ := ∑ i : Fin d, |WithTop.untopD 0 (β i)|
  have hSα0 : 0 ≤ Sα := Finset.sum_nonneg fun _ _ => abs_nonneg _
  have hSβ0 : 0 ≤ Sβ := Finset.sum_nonneg fun _ _ => abs_nonneg _
  set K : ℝ := max C' 0 + Sα + Sβ + B * (4 * e.length + z.length)
  have hK : 0 ≤ K := by positivity
  have hKC : C' ≤ K := by
    have : 0 ≤ B * (4 * e.length + z.length) := by positivity
    simp only [K]; linarith [le_max_left C' 0]
  refine ⟨H, hH, η, hη, K, hK, fun pre Ys q hocc helig => ?_⟩
  obtain ⟨s0, p', t, hsc, hs0, hs0p', hp'q, hqt, ht, hle⟩ :=
    config_upper A0 A1 α β e z hidem hmin hocc helig
  refine le_trans hle ?_
  have hqC : scc A0 A1 q q := ⟨reach_refl A0 A1 q, reach_refl A0 A1 q⟩
  have hqq : supp A0 A1 e q q := hocc.1
  set B0 := restr (scc A0 A1 q) A0
  set B1 := restr (scc A0 A1 q) A1
  have hnk := scc_nonkilling A0 A1 e hidem hmin hqq
  have hBC : entBound B0 B1 ≤ B := restr_entBound_le A0 A1 _
  obtain ⟨x1, hx1⟩ := WithTop.ne_top_iff_exists.mp hs0
  obtain ⟨x2, hx2⟩ := WithTop.ne_top_iff_exists.mp hs0p'
  obtain ⟨x3, hx3⟩ := WithTop.ne_top_iff_exists.mp hp'q
  obtain ⟨x4, hx4⟩ := WithTop.ne_top_iff_exists.mp hqt
  obtain ⟨x5, hx5⟩ := WithTop.ne_top_iff_exists.mp ht
  have b1 := rowWord_val_le A0 A1 α hx1.symm
  have b2 := (abs_le.mp (ent_abs_le A0 A1 hx2.symm)).2
  have b4 := (abs_le.mp (ent_abs_le A0 A1 hx4.symm)).2
  have b5 := pairing_val_le A0 A1 β z hx5.symm
  -- the marker block inside the component
  have b3 : x3 ≤ 2 * (B * e.length) + (Ys.map (pieceUB A0 A1 H η (compRate A0 A1 e hidem hmin q) ε K)).sum := by
    have hC3 : ent B0 B1 p' (e ++ Ys.flatten ++ e) q = x3 := by
      rw [ent_restr A0 A1 q _ p' q hsc hqC]; exact hx3.symm
    have hfin : ent B0 B1 p' (e ++ Ys.flatten ++ e) q ≠ ⊤ := by rw [hC3]; exact WithTop.coe_ne_top
    have h1 := le_maxEnt B0 B1 hfin
    have hR : entR B0 B1 p' (e ++ Ys.flatten ++ e) q = x3 := by
      have := ent_eq_entR B0 B1 hfin; rw [hC3] at this; exact_mod_cast this.symm
    rw [hR] at h1
    have h2 := maxEnt_flatten B0 B1 hnk ([e] ++ Ys ++ [e])
    simp only [List.flatten_append, List.flatten_singleton, List.map_append, List.sum_append,
      List.map_singleton, List.sum_singleton] at h2
    have he1 : maxEnt B0 B1 e ≤ B * e.length := by
      have := (abs_le.mp (maxEnt_abs_le B0 B1 e)).2
      nlinarith [Nat.cast_nonneg (α := ℝ) e.length]
    have hYs : (Ys.map (maxEnt B0 B1)).sum ≤
        (Ys.map (pieceUB A0 A1 H η (compRate A0 A1 e hidem hmin q) ε K)).sum := by
      apply List.sum_le_sum
      intro Y _
      unfold pieceUB
      split_ifs with hY
      · by_cases hYe : Y = []
        · subst hYe
          have := maxEnt_abs_le B0 B1 []
          simp only [List.length_nil, Nat.cast_zero, zero_mul, abs_nonpos_iff] at this
          rw [this]; simp; exact hK
        · obtain ⟨ij, hij, heq⟩ := Finset.exists_mem_eq_sup' (hnk Y)
            fun ij => entR B0 B1 ij.1 Y ij.2
          have hfinY := (mem_finPairs B0 B1).mp hij
          have hmem := restr_supp_mem A0 A1 hYe hfinY
          have h2 := ent_eq_entR B0 B1 hfinY
          rw [ent_restr A0 A1 q Y ij.1 ij.2 hmem.1 hmem.2] at h2
          have hb := (hN q hqq Y hY ij.1 ij.2 hmem.1 hmem.2 _ h2).2
          have hmx : maxEnt B0 B1 Y = entR B0 B1 ij.1 Y ij.2 := by
            unfold maxEnt; rw [dif_pos (hnk Y), heq]
          rw [hmx]
          linarith
      · have h1 := (abs_le.mp (maxEnt_abs_le B0 B1 Y)).2
        have h2 := mul_le_mul_of_nonneg_left hBC (Nat.cast_nonneg (α := ℝ) Y.length)
        have h3 : (Y.length : ℝ) * B = entBound A0 A1 * Y.length := by rw [mul_comm]
        linarith
    linarith
  rw [← hx1, ← hx2, ← hx3, ← hx4, ← hx5]
  norm_cast
  have hl : (0 : ℝ) ≤ e.length := Nat.cast_nonneg _
  have : B * (4 * e.length + z.length) = 4 * (B * e.length) + B * z.length := by ring
  simp only [K] at b3 ⊢
  nlinarith [le_max_right C' 0]

end ConfigRate

/-! ## One aligning word for every state -/

section UniversalAlign

variable {S : Type} (δ : S → Bool → S)

/-- `a` is aligning for the orbit of `X` from length `N` on: (A). -/
def Aligning (X : S) (N : ℕ) (a : List Bool) : Prop :=
  ∀ (v : List Bool) (n : ℕ), N ≤ n → imgW δ (orb δ X n) (v ++ a) = imgW δ (orb δ X (n + v.length)) a

lemma aligning_mono {X : S} {N N' : ℕ} {a : List Bool} (h : Aligning δ X N a) (hN : N ≤ N') :
    Aligning δ X N' a := fun v n hn => h v n (le_trans hN hn)

lemma aligning_prefix {X : S} {N : ℕ} {a : List Bool} (h : Aligning δ X N a) (b : List Bool) :
    Aligning δ X N (b ++ a) := by
  intro v n hn
  rw [← List.append_assoc, h (v ++ b) n hn, h b (n + v.length) (by omega)]
  simp [add_assoc]

lemma aligning_suffix {X : S} {N : ℕ} {a : List Bool} (h : Aligning δ X N a) (c : List Bool) :
    Aligning δ X N (a ++ c) := by
  intro v n hn
  rw [← List.append_assoc, imgW_append, h v n hn, ← imgW_append]

/-- A single word aligns the orbits of all states. -/
theorem universal_aligning [Fintype S] : ∃ N : ℕ, ∃ a : List Bool, ∀ X : S, Aligning δ X N a := by
  have key : ∀ L : List S, ∃ N : ℕ, ∃ a : List Bool, ∀ X ∈ L, Aligning δ X N a := by
    intro L
    induction L with
    | nil => exact ⟨0, [], fun X hX => absurd hX (List.not_mem_nil)⟩
    | cons X L ih =>
      obtain ⟨N1, a1, h1⟩ := ih
      obtain ⟨N2, a2, h2⟩ := aligning_word δ X
      refine ⟨max N1 N2, a1 ++ a2, fun Y hY => ?_⟩
      rcases List.mem_cons.mp hY with rfl | hY
      · exact aligning_mono δ (aligning_prefix δ h2 a1) (le_max_right _ _)
      · exact aligning_mono δ (aligning_suffix δ (h1 Y hY) a2) (le_max_left _ _)
  obtain ⟨N, a, h⟩ := key Finset.univ.toList
  exact ⟨N, a, fun X => h X (Finset.mem_toList.mpr (Finset.mem_univ X))⟩

/-- Support matching with a given aligning word. -/
theorem support_matching' [Finite S] [DecidableEq S] {X0 : S} (hX : Recurrent δ X0) {N : ℕ}
    {a : List Bool} (hA : Aligning δ X0 N a) :
    ∃ lam D : ℕ, 1 ≤ lam ∧ ∀ (u w : List Bool) (F : ℕ), D ≤ F →
      lam ∣ F + w.length →
      2 ^ (F - D) ≤ ((wordsLen F).filter fun v =>
        run δ X0 (v ++ w ++ u ++ a) = run δ X0 (u ++ a)).card := by
  classical
  obtain ⟨lam, hlam, hloop⟩ := recurrent_loop δ hX
  obtain ⟨D0, hD0⟩ := uniform_hit δ hX
  refine ⟨lam, N + D0, hlam, fun u w F hF hdvd => ?_⟩
  obtain ⟨k, hk⟩ := hdvd
  have hX0 : X0 ∈ orb δ X0 (F + w.length) := by rw [hk, mul_comm]; exact hloop k
  have hXu : run δ X0 u ∈ orb δ X0 (F + w.length + u.length) := by
    obtain ⟨v, hv, hvX⟩ := hX0
    exact ⟨v ++ u, by simp [hv], by rw [run_append, hvX]⟩
  have hmem : run δ X0 (u ++ a) ∈ imgW δ (orb δ X0 F) ((w ++ u) ++ a) := by
    rw [hA (w ++ u) F (by omega), List.length_append, ← add_assoc, run_append]
    exact ⟨_, hXu, rfl⟩
  obtain ⟨Y, hY, hYeq⟩ := hmem
  have hcount := hD0 F (by omega) Y hY
  calc 2 ^ (F - (N + D0)) ≤ 2 ^ (F - D0) := Nat.pow_le_pow_right (by norm_num) (by omega)
    _ ≤ _ := hcount
    _ ≤ _ := by
      apply Finset.card_le_card
      intro v hv
      simp only [Finset.mem_filter] at hv ⊢
      refine ⟨hv.1, ?_⟩
      rw [List.append_assoc, List.append_assoc, run_append, hv.2, ← hYeq, List.append_assoc]

end UniversalAlign

/-! ## The support automaton of the digit matrices -/

section SupportAutomaton

variable (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ)

/-- The support automaton: the states reached from a state set by one digit. -/
def sstep (X : Fin d → Prop) (c : Bool) : Fin d → Prop := fun j => ∃ i, X i ∧ supp A0 A1 [c] i j

lemma run_sstep : ∀ (w : List Bool) (X : Fin d → Prop),
    run (sstep A0 A1) X w = fun j => ∃ i, X i ∧ supp A0 A1 w i j := by
  intro w
  induction w with
  | nil =>
    intro X; funext j; apply propext
    simp only [run, List.foldl_nil, supp, ent_nil, unitRow]
    constructor
    · intro h; exact ⟨j, h, by simp⟩
    · rintro ⟨i, hi, hij⟩
      by_cases h : j = i
      · subst h; exact hi
      · simp [h] at hij
  | cons c w ih =>
    intro X
    have h1 : run (sstep A0 A1) X (c :: w) = run (sstep A0 A1) (sstep A0 A1 X c) w := rfl
    rw [h1, ih]
    funext j; apply propext
    constructor
    · rintro ⟨i, ⟨i0, hi0, hi0i⟩, hij⟩
      exact ⟨i0, hi0, (supp_append A0 A1 [c] w i0 j).mpr ⟨i, hi0i, hij⟩⟩
    · rintro ⟨i0, hi0, h⟩
      obtain ⟨i, hi0i, hij⟩ := (supp_append A0 A1 [c] w i0 j).mp h
      exact ⟨i, ⟨i0, hi0, hi0i⟩, hij⟩

lemma sup_eq_run (u : List Bool) :
    sup A0 A1 α u = run (sstep A0 A1) (sup A0 A1 α []) u := by
  rw [run_sstep]
  funext j; apply propext
  unfold sup
  rw [rowWord_ne_top_iff]
  rfl

variable (e z : List Bool) (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)

end SupportAutomaton

/-! ## Binary layout of integers -/

/-- The value of a binary word read most significant digit first. -/
def bval (w : List Bool) : ℕ := w.foldl (fun n c => 2 * n + c.toNat) 0

/-- The `k`-digit binary word of `L mod 2^k`, most significant digit first. -/
def toBits : ℕ → ℕ → List Bool
  | 0, _ => []
  | k + 1, L => toBits k (L / 2) ++ [L % 2 == 1]

lemma toBits_length : ∀ k L, (toBits k L).length = k
  | 0, _ => rfl
  | k + 1, L => by simp [toBits, toBits_length k]

lemma bval_concat (w : List Bool) (c : Bool) : bval (w ++ [c]) = 2 * bval w + c.toNat := by
  simp [bval, List.foldl_append]

lemma bval_append (u : List Bool) : ∀ v : List Bool, bval (u ++ v) = bval u * 2 ^ v.length + bval v := by
  intro v
  induction v using List.reverseRecOn with
  | nil => simp [bval]
  | append_singleton v c ih =>
    rw [← List.append_assoc, bval_concat, ih, bval_concat, List.length_append,
      List.length_singleton, pow_succ]
    ring

lemma bval_toBits : ∀ k L, bval (toBits k L) = L % 2 ^ k
  | 0, L => by simp [toBits, bval, Nat.mod_one]
  | k + 1, L => by
    rw [toBits, bval_concat, bval_toBits k (L / 2), pow_succ', Nat.mod_mul]
    have h2 : (L % 2 == 1).toNat = L % 2 := by
      rcases Nat.mod_two_eq_zero_or_one L with h | h <;> simp [h]
    rw [h2]; ring

lemma bval_lt (w : List Bool) : bval w < 2 ^ w.length := by
  induction w using List.reverseRecOn with
  | nil => simp [bval]
  | append_singleton w c ih =>
    rw [bval_concat, List.length_append, List.length_singleton, pow_succ]
    cases c <;> simp <;> omega

lemma toBits_bval (w : List Bool) : toBits w.length (bval w) = w := by
  induction w using List.reverseRecOn with
  | nil => rfl
  | append_singleton w c ih =>
    rw [List.length_append, List.length_singleton, toBits, bval_concat]
    have h1 : (2 * bval w + c.toNat) / 2 = bval w := by cases c <;> simp <;> omega
    have h2 : ((2 * bval w + c.toNat) % 2 == 1) = c := by cases c <;> simp
    rw [h1, h2, ih]

lemma numOf_eq (w : List Bool) : numOf w = 2 ^ w.length + bval w := by
  induction w using List.reverseRecOn with
  | nil => rfl
  | append_singleton w c ih =>
    rw [numOf_concat, bval_concat, ih, List.length_append, List.length_singleton, pow_succ]; ring

lemma numOf_append (u v : List Bool) : numOf (u ++ v) = numOf u * 2 ^ v.length + bval v := by
  rw [numOf_eq, numOf_eq, bval_append, List.length_append, pow_add]; ring

lemma numOf_binTail {n : ℕ} (hn : 1 ≤ n) : numOf (binTail n) = n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.even_or_odd' n with ⟨m, hm | hm⟩
    · have hm1 : 1 ≤ m := by omega
      have : n = 2 * m + false.toNat := by simp [hm]
      rw [this, binTail_double_add m hm1, numOf_concat, ih m (by omega) hm1]
    · rcases Nat.eq_zero_or_pos m with h0 | hpos
      · subst h0; simp at hm; subst hm; rfl
      · have : n = 2 * m + true.toNat := by simp [hm]
        rw [this, binTail_double_add m hpos, numOf_concat, ih m (by omega) hpos]

/-- The binary tail of `H 2^k + L` with `L < 2^k` is the tail of `H`
followed by the `k` digits of `L`. -/
lemma binTail_shift_add {H k L : ℕ} (hH : 1 ≤ H) (hL : L < 2 ^ k) :
    binTail (H * 2 ^ k + L) = binTail H ++ toBits k L := by
  have : H * 2 ^ k + L = numOf (binTail H ++ toBits k L) := by
    rw [numOf_append, numOf_binTail hH, toBits_length, bval_toBits, Nat.mod_eq_of_lt hL]
  rw [this, binTail_numOf]

end Collatz.L5355
