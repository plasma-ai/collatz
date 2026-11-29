/-
Collatz/SpinePotential/L9017_UniquePrimitiveAncestry/Proof.lean -- proof of
claim L9017.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Coefficients: `coeff` is multiplicative over concatenation
  (`coeff_append`) and a nonempty word never has coefficient exactly one
  (`coeff_ne_one`), so a proper nonempty suffix of a primitive word has
  coefficient below one (`Primitive.coeff_suffix_lt`).
* Unique factorization: the last primitive factor is the shortest suffix
  with coefficient above one (`exists_factorization`, built by strong
  induction on the length, and `factorization_unique`, by comparing last
  factors with `Primitive.append_inj`).
* Ancestry: a path of the primitive graph from `a` carries a list of
  primitive words whose concatenation is literal at `a` and ends at the
  path's end (`path_factorization`). A common ancestor of two distinct
  direct predecessors gives two such lists for the same endpoint `z`; the
  nonrepeating orbit of `z` equates their lengths (`length_eq`), so the
  words agree, and uniqueness identifies the predecessors
  (`disjoint_ancestors`).
* Count: the ancestors of `z` are `z` together with the disjoint union of
  the ancestors of its direct predecessors (`ancestors_eq`), all inside
  `[1, z]`, which gives the recurrence and `A(z) ≤ z`.
-/
import Collatz.SpinePotential.L9003_PrimitivePredecessorRank.Proof
import Collatz.SpinePotential.L9017_UniquePrimitiveAncestry.Statement

namespace Collatz.L9017

open Collatz.L9003

/-! ## Coefficients and primitive suffixes -/

theorem coeff_nil : coeff [] = 1 := by simp [coeff]

theorem coeff_append (A B : List Bool) : coeff (A ++ B) = coeff A * coeff B := by
  simp only [coeff, List.count_append, List.length_append, pow_add]
  field_simp

theorem coeff_pos (W : List Bool) : 0 < coeff W := by
  unfold coeff; positivity

theorem coeff_ne_one {W : List Bool} (h : W ≠ []) : coeff W ≠ 1 := by
  intro h1
  unfold coeff at h1
  rw [div_eq_one_iff_eq (by positivity)] at h1
  have h2 : 3 ^ W.count true = 2 ^ W.length := by exact_mod_cast h1
  have hl : W.length ≠ 0 := fun hl => h (List.length_eq_zero_iff.mp hl)
  have h3 : Odd (3 ^ W.count true) := Odd.pow (by decide)
  rw [h2] at h3
  exact (Nat.not_even_iff_odd.mpr h3) (Nat.even_pow.mpr ⟨even_two, hl⟩)

/-- A proper nonempty suffix of a primitive word has coefficient below one. -/
theorem coeff_suffix_lt {S V S' : List Bool} (h : Primitive S) (hS : V ++ S' = S)
    (hV : V ≠ []) (hS' : S' ≠ []) : coeff S' < 1 := by
  obtain ⟨-, -, hpre⟩ := h
  have hlt := hpre V ⟨S', hS⟩ hV (by
    intro hVS
    rw [← hVS] at hS
    have := congrArg List.length hS
    simp at this
    exact hS' this)
  rw [← hS, coeff_append] at hlt
  have := coeff_pos V
  nlinarith

/-- Two primitive last factors of the same word coincide. -/
theorem append_inj_primitive {A1 A2 S1 S2 : List Bool} (h1 : Primitive S1) (h2 : Primitive S2)
    (h : A1 ++ S1 = A2 ++ S2) : A1 = A2 ∧ S1 = S2 := by
  rcases List.append_eq_append_iff.mp h with ⟨a', rfl, hS⟩ | ⟨c', rfl, hS⟩
  · by_cases ha : a' = []
    · subst ha; simp at hS; simpa using hS
    · exfalso
      have := coeff_suffix_lt h1 hS.symm ha h2.1
      have := h2.2.1
      have := coeff_pos S2
      linarith
  · by_cases hc : c' = []
    · subst hc; simp at hS; simpa using hS.symm
    · exfalso
      have := coeff_suffix_lt h2 hS.symm hc h1.1
      have := h1.2.1
      linarith

/-! ## Unique factorization -/

theorem flatten_snoc_ne_nil (G : List (List Bool)) {S : List Bool} (hS : S ≠ []) :
    (G ++ [S]).flatten ≠ [] := by
  simp [hS]

theorem factorization_unique : ∀ (n : ℕ) (F G : List (List Bool)), F.length ≤ n →
    (∀ V ∈ F, Primitive V) → (∀ V ∈ G, Primitive V) → F.flatten = G.flatten → F = G := by
  intro n
  induction n with
  | zero =>
    intro F G hn hF hG h
    have hF0 : F = [] := List.length_eq_zero_iff.mp (by omega)
    subst hF0
    rcases List.eq_nil_or_concat' G with rfl | ⟨G', S, rfl⟩
    · rfl
    · exfalso
      exact flatten_snoc_ne_nil G' (hG S (by simp)).1 h.symm
  | succ n ih =>
    intro F G hn hF hG h
    rcases List.eq_nil_or_concat' F with rfl | ⟨F', S, rfl⟩
    · rcases List.eq_nil_or_concat' G with rfl | ⟨G', S', rfl⟩
      · rfl
      · exfalso
        exact flatten_snoc_ne_nil G' (hG S' (by simp)).1 h.symm
    · rcases List.eq_nil_or_concat' G with rfl | ⟨G', S', rfl⟩
      · exfalso
        exact flatten_snoc_ne_nil F' (hF S (by simp)).1 h
      · simp only [List.flatten_append, List.flatten_cons, List.flatten_nil, List.append_nil] at h
        obtain ⟨h1, h2⟩ := append_inj_primitive (hF S (by simp)) (hG S' (by simp)) h
        have := ih F' G' (by simp at hn; omega) (fun V hV => hF V (by simp [hV]))
          (fun V hV => hG V (by simp [hV])) h1
        rw [this, h2]

theorem exists_factorization : ∀ (n : ℕ) (W : List Bool), W.length ≤ n → Live W →
    ∃ F : List (List Bool), IsFactorization W F := by
  intro n
  induction n with
  | zero =>
    intro W hn _
    have : W = [] := List.length_eq_zero_iff.mp (by omega)
    subst this
    exact ⟨[], by simp, by simp⟩
  | succ n ih =>
    intro W hn hlive
    by_cases hW : W = []
    · subst hW; exact ⟨[], by simp, by simp⟩
    have hex : ∃ m : ℕ, 1 < coeff (W.drop (W.length - m)) :=
      ⟨W.length, by rw [Nat.sub_self, List.drop_zero]; exact hlive W List.prefix_rfl hW⟩
    classical
    set m := Nat.find hex with hm
    have hmP : 1 < coeff (W.drop (W.length - m)) := Nat.find_spec hex
    have hmin : ∀ j < m, ¬ 1 < coeff (W.drop (W.length - j)) := fun j hj => Nat.find_min hex hj
    have hmle : m ≤ W.length := by
      by_contra hlt
      rw [not_le] at hlt
      have := hmin W.length hlt
      rw [Nat.sub_self, List.drop_zero] at this
      exact this (hlive W List.prefix_rfl hW)
    have hm0 : m ≠ 0 := by
      intro h0
      rw [h0] at hmP
      simp [coeff_nil] at hmP
    set S := W.drop (W.length - m) with hSdef
    set P := W.take (W.length - m) with hPdef
    have hWSP : P ++ S = W := List.take_append_drop _ _
    have hSlen : S.length = m := by rw [hSdef, List.length_drop]; omega
    have hSprim : Primitive S := by
      refine ⟨?_, hmP, ?_⟩
      · intro h; rw [h] at hSlen; simp at hSlen; omega
      · intro V hV hV0 hVS
        obtain ⟨S', hS'⟩ := hV
        have hS'ne : S' ≠ [] := by
          intro h; rw [h] at hS'; simp at hS'; exact hVS hS'
        have hsuf : S' <:+ W := by
          refine ⟨P ++ V, ?_⟩
          rw [← hWSP, ← hS']; simp
        have hS'len : S'.length < m := by
          have := congrArg List.length hS'
          rw [List.length_append, hSlen] at this
          have : V.length ≠ 0 := fun h => hV0 (List.length_eq_zero_iff.mp h)
          omega
        have hS'eq : S' = W.drop (W.length - S'.length) := List.suffix_iff_eq_drop.mp hsuf
        have hle : ¬ 1 < coeff S' := by
          have := hmin S'.length hS'len
          rwa [← hS'eq] at this
        have hlt1 : coeff S' < 1 :=
          lt_of_le_of_ne (not_lt.mp hle) (coeff_ne_one hS'ne)
        rw [← hS', coeff_append]
        have := coeff_pos V
        nlinarith
    have hPlive : Live P := by
      intro V hV hV0
      exact hlive V (hV.trans ⟨S, hWSP⟩) hV0
    have hPlen : P.length ≤ n := by
      have := congrArg List.length hWSP
      rw [List.length_append] at this
      omega
    obtain ⟨F, hFprim, hF⟩ := ih P hPlen hPlive
    refine ⟨F ++ [S], ?_, ?_⟩
    · intro V hV
      rw [List.mem_append] at hV
      rcases hV with hV | hV
      · exact hFprim V hV
      · rw [List.mem_singleton] at hV; rw [hV]; exact hSprim
    · simp [hF, hWSP]

/-! ## Paths carry factorizations -/

theorem parityWord_add (n a b : ℕ) :
    parityWord n (a + b) = parityWord n a ++ parityWord (collatzT^[a] n) b := by
  simp only [parityWord, List.range_add, List.map_append, List.map_map]
  congr 1
  apply List.map_congr_left
  intro i _
  simp only [Function.comp_apply]
  rw [add_comm a i, Function.iterate_add_apply]

/-- Appending one more edge to a factorized chain from `a`. -/
theorem snoc_step {F : List (List Bool)} {a p z : ℕ} {W : List Bool}
    (hF : F.flatten = parityWord a F.flatten.length) (hp : p = collatzT^[F.flatten.length] a)
    (hW : Literal W p) (hz : z = collatzT^[W.length] p) :
    (F ++ [W]).flatten = parityWord a (F ++ [W]).flatten.length ∧
      z = collatzT^[(F ++ [W]).flatten.length] a := by
  simp only [List.flatten_append, List.flatten_cons, List.flatten_nil, List.append_nil,
    List.length_append]
  refine ⟨?_, ?_⟩
  · rw [parityWord_add, ← hF, ← hp, ← hW]
  · rw [hz, hp, ← Function.iterate_add_apply, add_comm]

theorem path_factorization : ∀ (k : ℕ) (p : ℕ → ℕ), IsPath p k →
    ∃ F : List (List Bool), F.length = k ∧ (∀ V ∈ F, Primitive V) ∧
      F.flatten = parityWord (p 0) F.flatten.length ∧
      p k = collatzT^[F.flatten.length] (p 0) := by
  intro k
  induction k with
  | zero =>
    intro p _
    exact ⟨[], by simp, by simp, by simp [parityWord], by simp⟩
  | succ k ih =>
    intro p hp
    obtain ⟨F, hlen, hprim, hlit, hend⟩ := ih p (hp.take (by omega))
    obtain ⟨-, W, hW, hl, hz⟩ := hp.2 k (by omega)
    obtain ⟨h1, h2⟩ := snoc_step hlit hend hl hz
    refine ⟨F ++ [W], by simp [hlen], ?_, h1, h2.symm ▸ rfl⟩
    intro V hV
    rw [List.mem_append] at hV
    rcases hV with hV | hV
    · exact hprim V hV
    · rw [List.mem_singleton] at hV; rw [hV]; exact hW

/-! ## Disjoint ancestry under a nonrepeating future -/

theorem length_lt_false {z a L1 L2 : ℕ}
    (hinj : Function.Injective (fun i : ℕ => collatzT^[i] z))
    (h1 : z = collatzT^[L1] a) (h2 : z = collatzT^[L2] a) (h : L1 < L2) : False := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt h
  have h3 : collatzT^[d + 1] z = z := by
    have : collatzT^[d + 1] (collatzT^[L1] a) = collatzT^[L1 + d + 1] a := by
      rw [← Function.iterate_add_apply]
      congr 1
      omega
    rw [← h1, ← h2] at this
    exact this
  have := hinj (a₁ := d + 1) (a₂ := 0) (by simpa using h3)
  omega

theorem length_eq {z a L1 L2 : ℕ}
    (hinj : Function.Injective (fun i : ℕ => collatzT^[i] z))
    (h1 : z = collatzT^[L1] a) (h2 : z = collatzT^[L2] a) : L1 = L2 := by
  rcases lt_trichotomy L1 L2 with h | h | h
  · exact (length_lt_false hinj h1 h2 h).elim
  · exact h
  · exact (length_lt_false hinj h2 h1 h).elim

/-- A chain from `a` through a direct predecessor `p` of `z`: a factorization
of the literal word from `a` to `z` whose last factor is the edge into `z`. -/
theorem ancestor_chain {z p a : ℕ} (hp : Edge p z) (ha : a ∈ ancestors p) :
    ∃ (FP : List (List Bool)) (W : List Bool),
      (∀ V ∈ FP, Primitive V) ∧ Primitive W ∧
      p = collatzT^[FP.flatten.length] a ∧
      (FP ++ [W]).flatten = parityWord a (FP ++ [W]).flatten.length ∧
      z = collatzT^[(FP ++ [W]).flatten.length] a := by
  obtain ⟨k, P, hP, h0, hk⟩ := ha
  obtain ⟨FP, -, hprim, hlit, hend⟩ := path_factorization k P hP
  rw [h0] at hlit hend
  rw [hk] at hend
  obtain ⟨-, W, hW, hl, hz⟩ := hp
  obtain ⟨h1, h2⟩ := snoc_step hlit hend hl hz
  exact ⟨FP, W, hprim, hW, hend, h1, h2⟩

theorem disjoint_ancestors {z : ℕ}
    (hinj : Function.Injective (fun i : ℕ => collatzT^[i] z)) {p q : ℕ}
    (hp : Edge p z) (hq : Edge q z) (hne : p ≠ q) :
    Disjoint (ancestors p) (ancestors q) := by
  rw [Set.disjoint_left]
  intro a ha1 ha2
  obtain ⟨FP, W, hFP, hW, hpend, hlit1, hz1⟩ := ancestor_chain hp ha1
  obtain ⟨GP, V, hGP, hV, hqend, hlit2, hz2⟩ := ancestor_chain hq ha2
  have hL := length_eq hinj hz1 hz2
  have hflat : (FP ++ [W]).flatten = (GP ++ [V]).flatten := by
    rw [hlit1, hlit2, hL]
  have hF : FP ++ [W] = GP ++ [V] := by
    refine factorization_unique _ _ _ le_rfl ?_ ?_ hflat
    · intro X hX
      rw [List.mem_append, List.mem_singleton] at hX
      rcases hX with hX | rfl
      · exact hFP X hX
      · exact hW
    · intro X hX
      rw [List.mem_append, List.mem_singleton] at hX
      rcases hX with hX | rfl
      · exact hGP X hX
      · exact hV
  have := (List.append_inj' hF rfl).1
  apply hne
  rw [hpend, hqend, this]

/-! ## The ancestor count -/

theorem ancestors_subset (z : ℕ) : ancestors z ⊆ Set.Icc 1 z := by
  rintro a ⟨k, p, hp, h0, hk⟩
  have h1 := hp.start_add_le
  have h2 := hp.1 0 (Nat.zero_le _)
  rw [h0] at h1 h2
  rw [hk] at h1
  exact ⟨h2, by omega⟩

theorem ancestors_finite (z : ℕ) : (ancestors z).Finite :=
  (Set.finite_Icc 1 z).subset (ancestors_subset z)

theorem preds_finite (z : ℕ) : {p : ℕ | Edge p z}.Finite :=
  (Set.finite_Iio z).subset fun _ hp => edge_lt' hp

theorem ancestors_eq {z : ℕ} (hz : 0 < z) :
    ancestors z = insert z (⋃ p ∈ {p : ℕ | Edge p z}, ancestors p) := by
  ext a
  simp only [Set.mem_insert_iff, Set.mem_iUnion, Set.mem_ofPred_eq, exists_prop]
  constructor
  · rintro ⟨k, P, hP, h0, hk⟩
    cases k with
    | zero => left; rw [← h0, ← hk]
    | succ k =>
      right
      have he : Edge (P k) z := hk ▸ hP.2 k (by omega)
      exact ⟨P k, he, k, P, hP.take (by omega), h0, rfl⟩
  · rintro (rfl | ⟨p, he, k, P, hP, h0, hk⟩)
    · exact ⟨0, fun _ => a, ⟨fun _ _ => hz, fun i hi => by omega⟩, rfl, rfl⟩
    · have he' : Edge (P k) z := hk ▸ he
      exact ⟨k + 1, _, hP.snoc hz he', by simpa using h0, by simp⟩

theorem notMem_ancestors_preds {z : ℕ} :
    z ∉ ⋃ p ∈ {p : ℕ | Edge p z}, ancestors p := by
  simp only [Set.mem_iUnion, Set.mem_ofPred_eq, exists_prop, not_exists, not_and]
  intro p hp hmem
  have h1 := (ancestors_subset p hmem).2
  have h2 := edge_lt' hp
  omega

theorem claim : statement := by
  refine ⟨?_, ?_⟩
  · intro W hW
    obtain ⟨F, hF⟩ := exists_factorization _ W le_rfl hW
    exact ⟨F, hF, fun G hG =>
      factorization_unique _ G F le_rfl hG.1 hF.1 (hG.2.trans hF.2.symm)⟩
  · intro z hz hinj
    refine ⟨fun p q hp hq hne => disjoint_ancestors hinj hp hq hne, ?_, ?_⟩
    · have hU : (⋃ p ∈ {p : ℕ | Edge p z}, ancestors p).encard =
          ∑ᶠ p ∈ {p : ℕ | Edge p z}, ancCount p :=
        Set.Finite.encard_biUnion (preds_finite z)
          (fun p hp q hq hne => disjoint_ancestors hinj hp hq hne)
      unfold ancCount at hU ⊢
      rw [ancestors_eq hz, Set.encard_insert_of_notMem notMem_ancestors_preds, hU, add_comm]
    · have h1 : (ancestors z).encard ≤ (Set.Icc 1 z).encard :=
        Set.encard_le_encard (ancestors_subset z)
      have h2 : (Set.Icc 1 z).encard = z := by
        rw [← Finset.coe_Icc, Set.encard_coe_eq_coe_finsetCard]
        simp
      unfold ancCount
      rw [h2] at h1
      exact h1

end Collatz.L9017
