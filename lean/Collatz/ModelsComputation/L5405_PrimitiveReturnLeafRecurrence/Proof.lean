/-
Collatz/ModelsComputation/L5405_PrimitiveReturnLeafRecurrence/Proof.lean
-- proof of claim L5405.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* First-exit calculus: `fe_step` unfolds one step of `FirstExit`,
  `fe_unique` makes the label functional, `fe_two` composes the exit
  from `A` with the exit from `2A`, and `transport_count` turns that
  composition into the fiberwise count behind `K_A`.
* Birth identity: `oddCount_two` splits the odd starts below `2A` into
  those below `A` (transported by `K_A`) and the new ones in `[A, 2A)`.
* Direct source and selected returns: a new odd start either exits `2A`
  directly (at most two per label, `direct_le_two`) or returns to
  `m` in `Z_A` (`return_bij`), giving `newSource_eq`.
* Selected-leaf bounds: a selected odd leaf has no predecessor below `A`
  and makes the component a singleton (`odd_selected_unique`); otherwise
  every selected `m` is even, and `m`, the paired odd `(m-1)/3` and the
  last predecessor of the label give `2 eta + 1` distinct odd members
  (`leaf_bound`).
* The one-third bound fails at `A = 2048`, `b = 2294`: `two_selected`
  exhibits two selected leaves and `odd_le_five` closes the component.
-/
import Collatz.ModelsComputation.L5405_PrimitiveReturnLeafRecurrence.Statement

namespace Collatz.L5405

open Collatz Classical

/-! ## First-exit calculus -/

theorem collatzT_lt_two_mul {x A : ℕ} (hx : x < A) : collatzT x < 2 * A := by
  unfold collatzT; split_ifs <;> omega

theorem fe_step {A n b : ℕ} (hn : n < A) :
    FirstExit A n b ↔
      (A ≤ collatzT n ∧ collatzT n = b) ∨ (collatzT n < A ∧ FirstExit A (collatzT n) b) := by
  constructor
  · rintro ⟨k, hk, hb, hj⟩
    cases k with
    | zero => simp at hk; omega
    | succ k =>
      rw [Function.iterate_succ_apply] at hk
      cases k with
      | zero => left; simp at hk; exact ⟨by omega, hk⟩
      | succ k =>
        right
        have h1 : collatzT n < A := by simpa using hj 1 (by omega)
        refine ⟨h1, k + 1, hk, hb, fun j hjk => ?_⟩
        have := hj (j + 1) (by omega)
        rwa [Function.iterate_succ_apply] at this
  · rintro (⟨h1, h2⟩ | ⟨h1, k, hk, hb, hj⟩)
    · exact ⟨1, by simpa using h2, by omega, fun j hj => by
        have : j = 0 := by omega
        subst this; simpa using hn⟩
    · refine ⟨k + 1, by rw [Function.iterate_succ_apply]; exact hk, hb, fun j hjk => ?_⟩
      cases j with
      | zero => simpa using hn
      | succ j => rw [Function.iterate_succ_apply]; exact hj j (by omega)

theorem fe_self {A n b : ℕ} (h : A ≤ n) : FirstExit A n b ↔ b = n := by
  constructor
  · rintro ⟨k, hk, hb, hj⟩
    cases k with
    | zero => simpa using hk.symm
    | succ k => have := hj 0 (by omega); simp at this; omega
  · rintro rfl; exact ⟨0, rfl, h, by simp⟩

theorem fe_unique {A n b b' : ℕ} (h : FirstExit A n b) (h' : FirstExit A n b') : b = b' := by
  obtain ⟨k, hk, hb, hj⟩ := h
  obtain ⟨k', hk', hb', hj'⟩ := h'
  rcases lt_trichotomy k k' with hlt | rfl | hgt
  · have := hj' k hlt; omega
  · rw [← hk, ← hk']
  · have := hj k' hgt; omega

theorem fe_two {A n b' : ℕ} :
    FirstExit (2 * A) n b' ↔ ∃ b, FirstExit A n b ∧ FirstExit (2 * A) b b' := by
  constructor
  · rintro ⟨k, hk, hb, hj⟩
    have hex : ∃ k0, A ≤ collatzT^[k0] n := ⟨k, by omega⟩
    let k0 := Nat.find hex
    have hk0 : A ≤ collatzT^[k0] n := Nat.find_spec hex
    have hk0le : k0 ≤ k := Nat.find_min' hex (by omega)
    refine ⟨collatzT^[k0] n, ⟨k0, rfl, hk0, fun j hjk => ?_⟩, k - k0, ?_, hb, fun j hjk => ?_⟩
    · by_contra hc
      exact Nat.find_min hex hjk (by omega)
    · rw [← Function.iterate_add_apply, Nat.sub_add_cancel hk0le]; exact hk
    · rw [← Function.iterate_add_apply]; exact hj _ (by omega)
  · rintro ⟨b, ⟨k1, hk1, hb1, hj1⟩, k2, hk2, hb2, hj2⟩
    refine ⟨k2 + k1, ?_, hb2, fun j hjk => ?_⟩
    · rw [Function.iterate_add_apply, hk1]; exact hk2
    · by_cases hjl : j < k1
      · have := hj1 j hjl; omega
      · have h := hj2 (j - k1) (by omega)
        rw [← hk1, ← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)] at h
        exact h

theorem fe_last {A n b : ℕ} (h : FirstExit A n b) (hn : n < A) :
    ∃ p, p < A ∧ collatzT p = b := by
  obtain ⟨k, hk, hb, hj⟩ := h
  induction k generalizing n with
  | zero => simp at hk; omega
  | succ k ih =>
    rw [Function.iterate_succ_apply] at hk
    cases k with
    | zero => exact ⟨n, hn, by simpa using hk⟩
    | succ k =>
      have h1 : collatzT n < A := by simpa using hj 1 (by omega)
      refine ih h1 hk fun j hjk => ?_
      have := hj (j + 1) (by omega)
      rwa [Function.iterate_succ_apply] at this

theorem fe_mem {A n b : ℕ} (h : FirstExit A n b) (hn : n < A) : A ≤ b ∧ b < 2 * A := by
  obtain ⟨p, hp, hpb⟩ := fe_last h hn
  obtain ⟨k, hk, hb, hj⟩ := h
  have := collatzT_lt_two_mul hp
  omega

theorem transport_count (A b' : ℕ) (N : Finset ℕ) (hN : ∀ n ∈ N, n < A) :
    (N.filter (fun n => FirstExit (2 * A) n b')).card =
      ∑ b ∈ Finset.Ico A (2 * A),
        if FirstExit (2 * A) b b' then (N.filter (fun n => FirstExit A n b)).card else 0 := by
  rw [← Finset.sum_filter, ← Finset.card_biUnion]
  · congr 1
    ext n
    simp only [Finset.mem_filter, Finset.mem_biUnion, Finset.mem_Ico]
    constructor
    · rintro ⟨hnN, h⟩
      obtain ⟨b, hb1, hb2⟩ := fe_two.mp h
      exact ⟨b, ⟨fe_mem hb1 (hN n hnN), hb2⟩, hnN, hb1⟩
    · rintro ⟨b, ⟨_, hb2⟩, hnN, hb1⟩
      exact ⟨hnN, fe_two.mpr ⟨b, hb1, hb2⟩⟩
  · intro b _ c _ hbc
    rw [Function.onFun, Finset.disjoint_left]
    intro n hn hn'
    simp only [Finset.mem_filter] at hn hn'
    exact hbc (fe_unique hn.2 hn'.2)

theorem oddCount_two (A b' : ℕ) :
    oddCount (2 * A) b' = transport A (oddCount A) b' + newSource A b' := by
  unfold oddCount newSource transport
  have hsplit : (Finset.Ico 1 (2 * A)).filter (fun n => n % 2 = 1 ∧ FirstExit (2 * A) n b') =
      ((Finset.Ico 1 A).filter (fun n => n % 2 = 1 ∧ FirstExit (2 * A) n b')) ∪
      ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧ FirstExit (2 * A) n b')) := by
    ext n
    simp only [Finset.mem_filter, Finset.mem_union, Finset.mem_Ico]
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩
      by_cases h : n < A
      · exact Or.inl ⟨⟨h1, h⟩, h3⟩
      · exact Or.inr ⟨⟨by omega, h2⟩, h3⟩
    · rintro (⟨⟨h1, h2⟩, h3⟩ | ⟨⟨h1, h2⟩, h3⟩)
      · exact ⟨⟨h1, by omega⟩, h3⟩
      · exact ⟨⟨by omega, h2⟩, h3⟩
  have hdisj : Disjoint ((Finset.Ico 1 A).filter (fun n => n % 2 = 1 ∧ FirstExit (2 * A) n b'))
      ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧ FirstExit (2 * A) n b')) := by
    rw [Finset.disjoint_left]
    intro n h1 h2
    simp only [Finset.mem_filter, Finset.mem_Ico] at h1 h2
    omega
  have h1 := transport_count A b' ((Finset.Ico 1 A).filter (fun n => n % 2 = 1))
    (fun n hn => by simp only [Finset.mem_filter, Finset.mem_Ico] at hn; exact hn.1.2)
  simp only [Finset.filter_filter] at h1
  rw [hsplit, Finset.card_union_of_disjoint hdisj, h1]

/-! ## Direct sources and selected returns -/

theorem fe_return {A n b' : ℕ} (h2 : n < 2 * A) (h3 : n % 2 = 1)
    (h4 : (3 * n + 1) / 2 < 2 * A) (h5 : (3 * n + 1) / 2 % 2 = 0) :
    FirstExit (2 * A) n b' ↔ FirstExit (2 * A) ((3 * n + 1) / 4) b' := by
  have hT : collatzT n = (3 * n + 1) / 2 := collatzT_of_odd h3
  have hy : collatzT ((3 * n + 1) / 2) = (3 * n + 1) / 4 := by
    rw [collatzT_of_even h5]; omega
  rw [fe_step h2, hT, fe_step h4, hy]
  constructor
  · rintro (⟨h, _⟩ | ⟨_, (⟨h, _⟩ | ⟨_, h⟩)⟩)
    · omega
    · omega
    · exact h
  · intro h
    exact Or.inr ⟨h4, Or.inr ⟨by omega, h⟩⟩

theorem direct_le_two (A b' : ℕ) :
    ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧
      ¬ (collatzT n < 2 * A ∧ collatzT n % 2 = 0) ∧ FirstExit (2 * A) n b')).card ≤ 2 := by
  have hsub : (Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧
      ¬ (collatzT n < 2 * A ∧ collatzT n % 2 = 0) ∧ FirstExit (2 * A) n b') ⊆
      (Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧ (3 * n + 1) / 2 = b') ∪
      (Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧ (3 * n + 1) / 2 < 2 * A ∧
        (3 * n + 1) / 2 % 2 = 1 ∧ (3 * ((3 * n + 1) / 2) + 1) / 2 = b') := by
    intro n hn
    simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_union] at hn ⊢
    obtain ⟨⟨hA, hB⟩, h3, hP, hfe⟩ := hn
    have hT : collatzT n = (3 * n + 1) / 2 := collatzT_of_odd h3
    rw [hT] at hP
    rw [fe_step hB, hT] at hfe
    rcases hfe with ⟨_, hb⟩ | ⟨hy, hfe⟩
    · exact Or.inl ⟨⟨hA, hB⟩, h3, hb⟩
    · have hodd : (3 * n + 1) / 2 % 2 = 1 := by omega
      have hT2 : collatzT ((3 * n + 1) / 2) = (3 * ((3 * n + 1) / 2) + 1) / 2 :=
        collatzT_of_odd hodd
      rw [fe_step hy, hT2] at hfe
      rcases hfe with ⟨_, hb⟩ | ⟨h, _⟩
      · exact Or.inr ⟨⟨hA, hB⟩, h3, hy, hodd, hb⟩
      · omega
  refine (Finset.card_le_card hsub).trans ((Finset.card_union_le _ _).trans ?_)
  have h1 : ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧ (3 * n + 1) / 2 = b')).card
      ≤ 1 := by
    refine Finset.card_le_one.mpr fun x hx y hy => ?_
    simp only [Finset.mem_filter] at hx hy
    omega
  have h2 : ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧ (3 * n + 1) / 2 < 2 * A ∧
        (3 * n + 1) / 2 % 2 = 1 ∧ (3 * ((3 * n + 1) / 2) + 1) / 2 = b')).card ≤ 1 := by
    refine Finset.card_le_one.mpr fun x hx y hy => ?_
    simp only [Finset.mem_filter] at hx hy
    omega
  omega

theorem return_card (A b' : ℕ) :
    ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧
      (collatzT n < 2 * A ∧ collatzT n % 2 = 0) ∧ FirstExit (2 * A) n b')).card =
    ((selectedSet A).filter (fun m => FirstExit (2 * A) m b')).card := by
  refine Finset.card_nbij' (fun n => (3 * n + 1) / 4) (fun m => (4 * m - 1) / 3) ?_ ?_ ?_ ?_
  · intro n hn
    simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_Ico, selectedSet, Finset.mem_range] at hn ⊢
    obtain ⟨⟨hA, hB⟩, h3, ⟨hP1, hP2⟩, hfe⟩ := hn
    have hT : collatzT n = (3 * n + 1) / 2 := collatzT_of_odd h3
    rw [hT] at hP1 hP2
    exact ⟨⟨by omega, by omega, by omega⟩, (fe_return hB h3 hP1 hP2).mp hfe⟩
  · intro m hm
    simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_Ico, selectedSet, Finset.mem_range] at hm ⊢
    obtain ⟨⟨hm1, hm2, hm3⟩, hfe⟩ := hm
    have h3 : (4 * m - 1) / 3 % 2 = 1 := by omega
    have hT : collatzT ((4 * m - 1) / 3) = (3 * ((4 * m - 1) / 3) + 1) / 2 :=
      collatzT_of_odd h3
    rw [hT]
    have e : (3 * ((4 * m - 1) / 3) + 1) / 4 = m := by omega
    refine ⟨⟨by omega, by omega⟩, h3, ⟨by omega, by omega⟩, ?_⟩
    rw [fe_return (by omega) h3 (by omega) (by omega), e]
    exact hfe
  · intro n hn
    simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_Ico] at hn
    obtain ⟨⟨hA, hB⟩, h3, ⟨hP1, hP2⟩, hfe⟩ := hn
    rw [collatzT_of_odd h3] at hP1 hP2
    show (4 * ((3 * n + 1) / 4) - 1) / 3 = n
    omega
  · intro m hm
    simp only [Finset.mem_coe, Finset.mem_filter, selectedSet, Finset.mem_range] at hm
    show (3 * ((4 * m - 1) / 3) + 1) / 4 = m
    omega

theorem newSource_eq (A b' : ℕ) :
    newSource A b' =
      ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧
        ¬ (collatzT n < 2 * A ∧ collatzT n % 2 = 0) ∧ FirstExit (2 * A) n b')).card +
      transport A (selected A) b' := by
  unfold newSource transport selected
  have hsplit : (Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧ FirstExit (2 * A) n b') =
      ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧
        ¬ (collatzT n < 2 * A ∧ collatzT n % 2 = 0) ∧ FirstExit (2 * A) n b')) ∪
      ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧
        (collatzT n < 2 * A ∧ collatzT n % 2 = 0) ∧ FirstExit (2 * A) n b')) := by
    ext n
    simp only [Finset.mem_filter, Finset.mem_union]
    tauto
  have hdisj : Disjoint ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧
        ¬ (collatzT n < 2 * A ∧ collatzT n % 2 = 0) ∧ FirstExit (2 * A) n b'))
      ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧
        (collatzT n < 2 * A ∧ collatzT n % 2 = 0) ∧ FirstExit (2 * A) n b')) := by
    rw [Finset.disjoint_left]
    intro n h1 h2
    simp only [Finset.mem_filter] at h1 h2
    exact h1.2.2.1 h2.2.2.1
  have h1 := transport_count A b' (selectedSet A)
    (fun n hn => by simp only [selectedSet, Finset.mem_filter, Finset.mem_range] at hn; exact hn.1)
  rw [hsplit, Finset.card_union_of_disjoint hdisj, return_card, h1]

/-! ## Selected leaves -/

theorem pow_decomp (j x : ℕ) :
    (j = 0 ∧ 2 ^ j * x = x) ∨ (j = 1 ∧ 2 ^ j * x = 2 * x) ∨ (2 ≤ j ∧ 4 * x ≤ 2 ^ j * x) := by
  rcases j with _ | _ | j
  · left; simp
  · right; left; simp
  · right; right
    refine ⟨by omega, Nat.mul_le_mul_right x ?_⟩
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ (j + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)

theorem fe_pow {A b : ℕ} (j o : ℕ) (h : 2 ^ j * o < A) :
    FirstExit A (2 ^ j * o) b ↔ FirstExit A o b := by
  induction j with
  | zero => simp
  | succ j ih =>
    have e : 2 ^ (j + 1) * o = 2 * (2 ^ j * o) := by ring
    rw [e] at h ⊢
    have hx : 2 ^ j * o < A := by omega
    have hT : collatzT (2 * (2 ^ j * o)) = 2 ^ j * o := by
      rw [collatzT_of_even (by omega)]; omega
    rw [fe_step h, hT, ← ih hx]
    constructor
    · rintro (⟨h1, _⟩ | ⟨_, h2⟩)
      · omega
      · exact h2
    · intro h2
      exact Or.inr ⟨hx, h2⟩

theorem no_pred {A m p : ℕ} (h1 : 3 * A + 1 ≤ 4 * m) (h2 : m % 3 = 1) (hp : p < A) :
    collatzT p ≠ m := by
  intro h
  by_cases hp2 : p % 2 = 0
  · rw [collatzT_of_even hp2] at h; omega
  · rw [collatzT_of_odd (by omega)] at h; omega

theorem odd_unique {A b m : ℕ} (h1 : 3 * A + 1 ≤ 4 * m) (hm : m < A) (h3 : m % 3 = 1)
    (hmo : m % 2 = 1) (hfe : FirstExit A m b) : ∀ n < A, FirstExit A n b → n = m := by
  have hTm : collatzT m = b := by
    rcases (fe_step hm).mp hfe with ⟨_, h⟩ | ⟨h, _⟩
    · exact h
    · rw [collatzT_of_odd hmo] at h; omega
  rw [collatzT_of_odd hmo] at hTm
  rintro n hn ⟨k, hk, hb, hj⟩
  induction k generalizing n with
  | zero => simp at hk; omega
  | succ k ih =>
    rw [Function.iterate_succ_apply] at hk
    cases k with
    | zero =>
      simp only [Function.iterate_zero, id_eq] at hk
      have hno : n % 2 = 1 := by
        by_contra hc
        rw [collatzT_of_even (by omega)] at hk
        omega
      rw [collatzT_of_odd hno] at hk
      omega
    | succ k =>
      have h1' : collatzT n < A := by simpa using hj 1 (by omega)
      have := ih (collatzT n) h1' hk (fun j hjk => by
        have := hj (j + 1) (by omega)
        rwa [Function.iterate_succ_apply] at this)
      exact absurd this (no_pred h1 h3 hn)

theorem odd_le_one {A b m : ℕ} (h1 : 3 * A + 1 ≤ 4 * m) (hm : m < A) (h3 : m % 3 = 1)
    (hmo : m % 2 = 1) (hfe : FirstExit A m b) :
    oddCount A b ≤ 1 ∧ selected A b ≤ 1 := by
  have hu := odd_unique h1 hm h3 hmo hfe
  unfold oddCount selected
  constructor
  · refine Finset.card_le_one.mpr fun x hx y hy => ?_
    simp only [Finset.mem_filter, Finset.mem_Ico] at hx hy
    rw [hu x hx.1.2 hx.2.2, hu y hy.1.2 hy.2.2]
  · refine Finset.card_le_one.mpr fun x hx y hy => ?_
    simp only [Finset.mem_filter, selectedSet, Finset.mem_range] at hx hy
    rw [hu x hx.1.1 hx.2, hu y hy.1.1 hy.2]

theorem oddPart_spec {m : ℕ} (hm : m ≠ 0) :
    oddPart m % 2 = 1 ∧ ∃ j, m = 2 ^ j * oddPart m := by
  refine ⟨?_, padicValNat 2 m, (two_pow_padicValNat_mul_oddPart m).symm⟩
  obtain ⟨k, w, hw, hk⟩ := Nat.exists_eq_two_pow_mul_odd hm
  rw [hk, oddPart_two_pow_mul hw]
  exact Nat.odd_iff.mp hw

theorem leaf_bound {A b : ℕ} (hA : A % 4 = 0) (hpos : 0 < oddCount A b)
    (heven : ∀ m ∈ (selectedSet A).filter (fun m => FirstExit A m b), m % 2 = 0) :
    2 * selected A b + 1 ≤ oddCount A b := by
  unfold oddCount selected
  obtain ⟨n0, hn0⟩ := Finset.card_pos.mp hpos
  simp only [Finset.mem_filter, Finset.mem_Ico] at hn0
  obtain ⟨⟨hn01, hn02⟩, hn03, hn04⟩ := hn0
  obtain ⟨ℓ, hℓA, hℓb⟩ := fe_last hn04 hn02
  have hbA : A ≤ b := (fe_mem hn04 hn02).1
  have hℓodd : ℓ % 2 = 1 := by
    by_contra hc
    rw [collatzT_of_even (by omega)] at hℓb
    omega
  have hℓ3 : 3 * ℓ + 1 = 2 * b := by
    rw [collatzT_of_odd hℓodd] at hℓb; omega
  have hℓfe : FirstExit A ℓ b := (fe_step hℓA).mpr (Or.inl ⟨by omega, hℓb⟩)
  set S := (selectedSet A).filter (fun m => FirstExit A m b) with hS
  have hSm : ∀ m ∈ S, m < A ∧ 3 * A + 1 ≤ 4 * m ∧ m % 3 = 1 ∧ m % 2 = 0 ∧ FirstExit A m b := by
    intro m hm
    have h2 := heven m hm
    simp only [hS, Finset.mem_filter, selectedSet, Finset.mem_range] at hm
    exact ⟨hm.1.1, hm.1.2.1, hm.1.2.2, h2, hm.2⟩
  have hu : ∀ m ∈ S, ((m - 1) / 3) % 2 = 1 ∧ (m - 1) / 3 < A ∧ A ≤ 4 * ((m - 1) / 3) ∧
      3 * ((m - 1) / 3) < A ∧ FirstExit A ((m - 1) / 3) b := by
    intro m hm
    obtain ⟨h1, h2, h3, h4, h5⟩ := hSm m hm
    have hodd : ((m - 1) / 3) % 2 = 1 := by omega
    refine ⟨hodd, by omega, by omega, by omega, ?_⟩
    have hTu : collatzT ((m - 1) / 3) = m / 2 := by
      rw [collatzT_of_odd hodd]; omega
    have hTm : FirstExit A (m / 2) b := by
      rcases (fe_step h1).mp h5 with ⟨h, _⟩ | ⟨_, h⟩
      · rw [collatzT_of_even h4] at h; omega
      · rwa [collatzT_of_even h4] at h
    exact (fe_step (by omega)).mpr (Or.inr ⟨by rw [hTu]; omega, by rw [hTu]; exact hTm⟩)
  have ho : ∀ m ∈ S, oddPart m % 2 = 1 ∧ oddPart m < A ∧ FirstExit A (oddPart m) b ∧
      ∃ j, m = 2 ^ j * oddPart m := by
    intro m hm
    obtain ⟨h1, h2, h3, h4, h5⟩ := hSm m hm
    obtain ⟨hodd, j, hj⟩ := oddPart_spec (m := m) (by omega)
    have hle : oddPart m ≤ m := by
      calc oddPart m ≤ 2 ^ j * oddPart m := Nat.le_mul_of_pos_left _ (by positivity)
        _ = m := hj.symm
    refine ⟨hodd, by omega, ?_, j, hj⟩
    have e : FirstExit A (2 ^ j * oddPart m) b := by rw [← hj]; exact h5
    exact (fe_pow j (oddPart m) (by rw [← hj]; exact h1)).mp e
  have hinj1 : Set.InjOn oddPart (S : Set ℕ) := by
    intro m hm m' hm' he
    have hm := Finset.mem_coe.mp hm
    have hm' := Finset.mem_coe.mp hm'
    obtain ⟨_, _, _, j, hj⟩ := ho m hm
    obtain ⟨_, _, _, j', hj'⟩ := ho m' hm'
    obtain ⟨a1, a2, a3, a4, a5⟩ := hSm m hm
    obtain ⟨b1, b2, b3, b4, b5⟩ := hSm m' hm'
    rw [← he] at hj'
    rcases lt_trichotomy j j' with hlt | rfl | hgt
    · have : 2 * m ≤ m' := by
        calc 2 * m = 2 * (2 ^ j * oddPart m) := by rw [← hj]
          _ = 2 ^ (j + 1) * oddPart m := by ring
          _ ≤ 2 ^ j' * oddPart m := Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) hlt)
          _ = m' := hj'.symm
      omega
    · rw [hj, hj']
    · have : 2 * m' ≤ m := by
        calc 2 * m' = 2 * (2 ^ j' * oddPart m) := by rw [← hj']
          _ = 2 ^ (j' + 1) * oddPart m := by ring
          _ ≤ 2 ^ j * oddPart m := Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) hgt)
          _ = m := hj.symm
      omega
  have hinj2 : Set.InjOn (fun m => (m - 1) / 3) (S : Set ℕ) := by
    intro m hm m' hm' he
    obtain ⟨a1, a2, a3, a4, a5⟩ := hSm m (Finset.mem_coe.mp hm)
    obtain ⟨b1, b2, b3, b4, b5⟩ := hSm m' (Finset.mem_coe.mp hm')
    simp only at he
    omega
  have hd12 : Disjoint (S.image oddPart) (S.image (fun m => (m - 1) / 3)) := by
    rw [Finset.disjoint_left]
    intro x hx hx'
    simp only [Finset.mem_image] at hx hx'
    obtain ⟨m, hm, rfl⟩ := hx
    obtain ⟨m', hm', he⟩ := hx'
    obtain ⟨_, _, _, j, hj⟩ := ho m hm
    obtain ⟨a1, a2, a3, a4, a5⟩ := hSm m hm
    obtain ⟨b1, b2, b3, b4, b5⟩ := hSm m' hm'
    obtain ⟨c1, c2, c3, c4, c5⟩ := hu m' hm'
    rw [← he] at hj
    rcases pow_decomp j ((m' - 1) / 3) with ⟨_, h⟩ | ⟨_, h⟩ | ⟨_, h⟩ <;> omega
  have hd3 : Disjoint (S.image oddPart ∪ S.image (fun m => (m - 1) / 3)) {ℓ} := by
    rw [Finset.disjoint_singleton_right]
    intro hx
    simp only [Finset.mem_union, Finset.mem_image] at hx
    rcases hx with ⟨m, hm, he⟩ | ⟨m, hm, he⟩
    · obtain ⟨_, _, _, j, hj⟩ := ho m hm
      obtain ⟨a1, a2, a3, a4, a5⟩ := hSm m hm
      rw [he] at hj
      rcases pow_decomp j ℓ with ⟨_, h⟩ | ⟨_, h⟩ | ⟨_, h⟩ <;> omega
    · obtain ⟨a1, a2, a3, a4, a5⟩ := hSm m hm
      omega
  have hsub : S.image oddPart ∪ S.image (fun m => (m - 1) / 3) ∪ {ℓ} ⊆
      (Finset.Ico 1 A).filter (fun n => n % 2 = 1 ∧ FirstExit A n b) := by
    intro x hx
    simp only [Finset.mem_union, Finset.mem_image, Finset.mem_singleton] at hx
    simp only [Finset.mem_filter, Finset.mem_Ico]
    rcases hx with (⟨m, hm, rfl⟩ | ⟨m, hm, rfl⟩) | rfl
    · obtain ⟨h1, h2, h3, _⟩ := ho m hm
      exact ⟨⟨by omega, h2⟩, h1, h3⟩
    · obtain ⟨h1, h2, h3, h4, h5⟩ := hu m hm
      exact ⟨⟨by omega, h2⟩, h1, h5⟩
    · exact ⟨⟨by omega, hℓA⟩, hℓodd, hℓfe⟩
  have hcard := Finset.card_le_card hsub
  rw [Finset.card_union_of_disjoint hd3, Finset.card_union_of_disjoint hd12,
    Finset.card_image_of_injOn hinj1, Finset.card_image_of_injOn hinj2] at hcard
  simp only [Finset.card_singleton] at hcard
  omega

/-! ## The one-third bound fails -/

theorem two_selected : 2 ≤ selected 2048 2294 := by
  unfold selected
  have hsub : ({1810, 2038} : Finset ℕ) ⊆
      (selectedSet 2048).filter (fun m => FirstExit 2048 m 2294) := by
    intro m hm
    simp only [Finset.mem_insert, Finset.mem_singleton] at hm
    rcases hm with rfl | rfl
    · exact Finset.mem_filter.mpr ⟨by simp [selectedSet], 6, by decide +kernel⟩
    · exact Finset.mem_filter.mpr ⟨by simp [selectedSet], 3, by decide +kernel⟩
  have := Finset.card_le_card hsub
  simpa using this

theorem odd_le_five : oddCount 2048 2294 ≤ 5 := by
  have hcl : ∀ n < 2048, collatzT n ∈ ({603, 679, 905, 1019, 1206, 1358, 1529, 1810, 2038} :
      Finset ℕ) → n ∈ ({603, 679, 905, 1019, 1206, 1358, 1529, 1810, 2038} : Finset ℕ) := by
    decide +kernel
  have hlast : ∀ n < 2048, collatzT n = 2294 →
      n ∈ ({603, 679, 905, 1019, 1206, 1358, 1529, 1810, 2038} : Finset ℕ) := by
    decide +kernel
  have hC : ∀ n < 2048, FirstExit 2048 n 2294 →
      n ∈ ({603, 679, 905, 1019, 1206, 1358, 1529, 1810, 2038} : Finset ℕ) := by
    intro n hn ⟨k, hk, hb, hj⟩
    induction k generalizing n with
    | zero => simp at hk; omega
    | succ k ih =>
      rw [Function.iterate_succ_apply] at hk
      cases k with
      | zero => exact hlast n hn (by simpa using hk)
      | succ k =>
        have h1 : collatzT n < 2048 := by simpa using hj 1 (by omega)
        refine hcl n hn (ih _ h1 hk fun j hjk => ?_)
        have := hj (j + 1) (by omega)
        rwa [Function.iterate_succ_apply] at this
  unfold oddCount
  have hsub : (Finset.Ico 1 2048).filter (fun n => n % 2 = 1 ∧ FirstExit 2048 n 2294) ⊆
      ({603, 679, 905, 1019, 1206, 1358, 1529, 1810, 2038} : Finset ℕ).filter
        (fun n => n % 2 = 1) := by
    intro n hn
    simp only [Finset.mem_filter, Finset.mem_Ico] at hn ⊢
    exact ⟨hC n hn.1.2 hn.2.2, hn.2.1⟩
  refine (Finset.card_le_card hsub).trans ?_
  decide +kernel

theorem claim : statement := by
  refine ⟨?_, ?_⟩
  · intro A hdy
    obtain ⟨k, hk, hAk⟩ := hdy
    have hA : A % 4 = 0 := by
      rw [hAk]
      obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le hk
      rw [pow_add]
      exact Nat.mul_mod_right _ _
    refine ⟨oddCount_two A, ⟨fun b' => ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧
      ¬ (collatzT n < 2 * A ∧ collatzT n % 2 = 0) ∧ FirstExit (2 * A) n b')).card,
      direct_le_two A, newSource_eq A⟩, ?_, ?_⟩
    · intro b hb
      by_cases hodd : ∃ m ∈ (selectedSet A).filter (fun m => FirstExit A m b), m % 2 = 1
      · obtain ⟨m, hm, hmo⟩ := hodd
        simp only [Finset.mem_filter, selectedSet, Finset.mem_range] at hm
        have := (odd_le_one hm.1.2.1 hm.1.1 hm.1.2.2 hmo hm.2).1
        omega
      · push Not at hodd
        exact leaf_bound hA (by omega) fun m hm => by have := hodd m hm; omega
    · intro b hb
      by_cases hodd : ∃ m ∈ (selectedSet A).filter (fun m => FirstExit A m b), m % 2 = 1
      · obtain ⟨m, hm, hmo⟩ := hodd
        simp only [Finset.mem_filter, selectedSet, Finset.mem_range] at hm
        exact (odd_le_one hm.1.2.1 hm.1.1 hm.1.2.2 hmo hm.2).2
      · push Not at hodd
        have := leaf_bound (b := b) hA (by omega) fun m hm => by have := hodd m hm; omega
        omega
  · intro h
    have h1 := h 2048 ⟨11, by norm_num, by norm_num⟩ 2294
    have h2 := two_selected
    have h3 := odd_le_five
    omega

end Collatz.L5405
