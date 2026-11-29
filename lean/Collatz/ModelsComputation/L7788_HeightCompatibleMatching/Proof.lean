/-
Collatz/ModelsComputation/L7788_HeightCompatibleMatching/Proof.lean -- proof
of claim L7788.

Wiki claim: wiki/theory/models_computation/pair_trace/L7788_height_compatible_matching
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Threshold deficit equals neighbor deficit: `deficit_spec` shows that
  `D(A)` is attained and equals `max_{C ⊆ A} (|C| - |N(C)|)`, comparing a
  threshold vector with the completed subset `C_τ` (`sum_jobCount`,
  `sum_slotCount`, `nbr_subset_T`) and a subset with its maximal-threshold
  vector (`exists_tau`).
* Rank formula: every assignable set has size at most `|Y| - D(Y)`
  (`Matchable.card_le`); Hall's theorem on the slots with `D(Y)` dummy
  slots, adjacent only to the jobs outside the given assignable set,
  extends any assignable `B ⊆ Y` to one of size at least `|Y| - D(Y)`
  (`extend`), so the rank is `|Y| - D(Y)` (`part_one`).
* Weights: the greedy induction `exists_chain` (removing a minimum-weight
  job and extending) yields one assignable set whose level sets have
  rank-many jobs for every `u`; the weight of any set is the integral of
  its level counts (`sum_eq_integral`), which gives the exact weighted
  maximum (`part_two`).
-/
import Collatz.ModelsComputation.L7788_HeightCompatibleMatching.Statement

namespace Collatz.L7788

section
variable {n : ℕ} {ι κ : Type} [Fintype κ]
  {h : ι → Fin (n + 1)} {thr : ι → ℝ} {g : κ → Fin n} {s : κ → ℝ}
  {δ : Fin n → ℝ}

open Classical in
/-- The slots adjacent to some job of `C`. -/
noncomputable def nbr (h : ι → Fin (n + 1)) (thr : ι → ℝ) (g : κ → Fin n)
    (s : κ → ℝ) (δ : Fin n → ℝ) (C : Finset ι) : Finset κ :=
  Finset.univ.filter fun m => ∃ v ∈ C, Compat h thr g s δ v m

theorem mem_nbr {C : Finset ι} {m : κ} :
    m ∈ nbr h thr g s δ C ↔ ∃ v ∈ C, Compat h thr g s δ v m := by
  classical
  simp [nbr]

omit [Fintype κ] in
theorem Matchable.mono {B B' : Finset ι} (hB : Matchable h thr g s δ B)
    (hs : B' ⊆ B) : Matchable h thr g s δ B' := by
  obtain ⟨f, hf, hc⟩ := hB
  refine ⟨fun v => f ⟨v.1, hs v.2⟩, fun v w hvw => ?_, fun v => hc ⟨v.1, hs v.2⟩⟩
  exact Subtype.ext (Subtype.mk.inj (hf hvw))

omit [Fintype κ] in
theorem Matchable.empty : Matchable h thr g s δ (∅ : Finset ι) :=
  ⟨fun v => (Finset.notMem_empty _ v.2).elim, fun v => (Finset.notMem_empty _ v.2).elim,
    fun v => (Finset.notMem_empty _ v.2).elim⟩

theorem Matchable.card_inter_le [DecidableEq ι] {B : Finset ι}
    (hB : Matchable h thr g s δ B) (C : Finset ι) :
    (B ∩ C).card ≤ (nbr h thr g s δ C).card := by
  obtain ⟨f, hf, hc⟩ := hB
  have := Fintype.card_le_of_injective
    (fun v : {v // v ∈ B ∩ C} =>
      (⟨f ⟨v.1, (Finset.mem_inter.mp v.2).1⟩,
        mem_nbr.mpr ⟨v.1, (Finset.mem_inter.mp v.2).2,
          hc ⟨v.1, (Finset.mem_inter.mp v.2).1⟩⟩⟩ : {m // m ∈ nbr h thr g s δ C}))
    (fun v w hvw => by
      have := hf (Subtype.ext_iff.mp hvw)
      exact Subtype.ext (Subtype.mk.inj this))
  simpa using this

theorem sum_jobCount (A : Finset ι) (τ : Fin (n + 1) → ℝ) :
    ∑ o, jobCount h thr A o (τ o) = ((A.filter fun v => thr v ≤ τ (h v)).card : ℤ) := by
  rw [Finset.card_eq_sum_card_fiberwise (f := h) (t := Finset.univ) (fun _ _ => Finset.mem_univ _)]
  push_cast
  refine Finset.sum_congr rfl fun o _ => ?_
  unfold jobCount
  congr 2
  ext v
  simp only [Finset.mem_filter]
  constructor
  · rintro ⟨hv, hho, ht⟩
    exact ⟨⟨hv, hho ▸ ht⟩, hho⟩
  · rintro ⟨⟨hv, ht⟩, hho⟩
    exact ⟨hv, hho, hho ▸ ht⟩

theorem sum_slotCount (τ : Fin (n + 1) → ℝ) :
    ∑ j : Fin n, slotCount g s j (max (τ j.castSucc) (τ j.succ - δ j)) =
      ((Finset.univ.filter fun m =>
        s m ≤ max (τ (g m).castSucc) (τ (g m).succ - δ (g m))).card : ℤ) := by
  rw [Finset.card_eq_sum_card_fiberwise (f := g) (t := Finset.univ) (fun _ _ => Finset.mem_univ _)]
  push_cast
  refine Finset.sum_congr rfl fun j _ => ?_
  unfold slotCount
  congr 2
  ext m
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨hg, hs⟩
    exact ⟨hg ▸ hs, hg⟩
  · rintro ⟨hs, hg⟩
    exact ⟨hg, hg ▸ hs⟩

theorem exists_lt_all (s : κ → ℝ) : ∃ L : ℝ, ∀ m, L < s m :=
  ⟨-(∑ m, |s m|) - 1, fun m => by
    have h1 : |s m| ≤ ∑ m, |s m| :=
      Finset.single_le_sum (f := fun m => |s m|) (fun _ _ => abs_nonneg _) (Finset.mem_univ m)
    have := neg_abs_le (s m)
    linarith⟩

theorem nbr_subset_T (A : Finset ι) (τ : Fin (n + 1) → ℝ) :
    nbr h thr g s δ (A.filter fun v => thr v ≤ τ (h v)) ⊆
      Finset.univ.filter fun m => s m ≤ max (τ (g m).castSucc) (τ (g m).succ - δ (g m)) := by
  intro m hm
  obtain ⟨v, hv, hc⟩ := mem_nbr.mp hm
  have hv' := (Finset.mem_filter.mp hv).2
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  rcases hc with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · rw [h1] at hv'
    exact le_max_of_le_left (h2.trans hv')
  · rw [h1] at hv'
    exact le_max_of_le_right (by linarith)

theorem eval_le (A : Finset ι) (τ : Fin (n + 1) → ℝ) :
    ∑ o, jobCount h thr A o (τ o) -
        ∑ j : Fin n, slotCount g s j (max (τ j.castSucc) (τ j.succ - δ j)) ≤
      ((A.filter fun v => thr v ≤ τ (h v)).card : ℤ) -
        (nbr h thr g s δ (A.filter fun v => thr v ≤ τ (h v))).card := by
  rw [sum_jobCount, sum_slotCount]
  have := Finset.card_le_card (nbr_subset_T (h := h) (thr := thr) (g := g) (s := s) (δ := δ) A τ)
  have : ((nbr h thr g s δ (A.filter fun v => thr v ≤ τ (h v))).card : ℤ) ≤
      ((Finset.univ.filter fun m =>
        s m ≤ max (τ (g m).castSucc) (τ (g m).succ - δ (g m))).card : ℤ) := by exact_mod_cast this
  linarith

theorem exists_tau (hδ : ∀ j, 0 ≤ δ j) {A C : Finset ι} (hC : C ⊆ A) :
    ∃ τ : Fin (n + 1) → ℝ, (C.card : ℤ) - (nbr h thr g s δ C).card ≤
      ∑ o, jobCount h thr A o (τ o) -
        ∑ j : Fin n, slotCount g s j (max (τ j.castSucc) (τ j.succ - δ j)) := by
  classical
  obtain ⟨L, hL⟩ := exists_lt_all s
  let τ : Fin (n + 1) → ℝ := fun o =>
    if hne : (C.filter fun v => h v = o).Nonempty then
      (C.filter fun v => h v = o).sup' hne thr else L
  have hτ1 : ∀ v ∈ C, thr v ≤ τ (h v) := by
    intro v hv
    have hne : (C.filter fun w => h w = h v).Nonempty := ⟨v, by simp [hv]⟩
    simp only [τ, hne, dite_true]
    exact Finset.le_sup' thr (by simp [hv])
  have hτ2 : ∀ o, τ o = L ∨ ∃ v ∈ C, h v = o ∧ thr v = τ o := by
    intro o
    by_cases hne : (C.filter fun v => h v = o).Nonempty
    · right
      obtain ⟨v, hv, hve⟩ := Finset.exists_mem_eq_sup' hne thr
      refine ⟨v, (Finset.mem_filter.mp hv).1, (Finset.mem_filter.mp hv).2, ?_⟩
      simp only [τ, hne, dite_true]
      exact hve.symm
    · left
      simp only [τ, hne, dite_false]
  refine ⟨τ, ?_⟩
  rw [sum_jobCount, sum_slotCount]
  have h1 : C.card ≤ (A.filter fun v => thr v ≤ τ (h v)).card :=
    Finset.card_le_card fun v hv => Finset.mem_filter.mpr ⟨hC hv, hτ1 v hv⟩
  have h2 : (Finset.univ.filter fun m =>
      s m ≤ max (τ (g m).castSucc) (τ (g m).succ - δ (g m))).card ≤
        (nbr h thr g s δ C).card := by
    refine Finset.card_le_card fun m hm => ?_
    have hm' : s m ≤ max (τ (g m).castSucc) (τ (g m).succ - δ (g m)) := by simpa using hm
    rw [mem_nbr]
    rcases le_max_iff.mp hm' with hle | hle
    · rcases hτ2 (g m).castSucc with hE | ⟨v, hv, hh, ht⟩
      · exact absurd (hE ▸ hle) (not_le.mpr (hL m))
      · exact ⟨v, hv, Or.inl ⟨hh, ht ▸ hle⟩⟩
    · rcases hτ2 (g m).succ with hE | ⟨v, hv, hh, ht⟩
      · have := hδ (g m)
        rw [hE] at hle
        exact absurd (by linarith) (not_le.mpr (hL m))
      · refine ⟨v, hv, Or.inr ⟨hh, ?_⟩⟩
        rw [ht]; linarith
  have h1' : (C.card : ℤ) ≤ ((A.filter fun v => thr v ≤ τ (h v)).card : ℤ) := by exact_mod_cast h1
  have h2' : ((Finset.univ.filter fun m =>
      s m ≤ max (τ (g m).castSucc) (τ (g m).succ - δ (g m))).card : ℤ) ≤
        ((nbr h thr g s δ C).card : ℤ) := by exact_mod_cast h2
  linarith

theorem deficit_spec (hδ : ∀ j, 0 ≤ δ j) (A : Finset ι) :
    (∀ C ⊆ A, (C.card : ℤ) - (nbr h thr g s δ C).card ≤ deficit h thr g s δ A) ∧
      ∃ C ⊆ A, (C.card : ℤ) - (nbr h thr g s δ C).card = deficit h thr g s δ A := by
  classical
  obtain ⟨C0, hC0, hmax⟩ := Finset.exists_max_image A.powerset
    (fun C => (C.card : ℤ) - (nbr h thr g s δ C).card) ⟨∅, by simp⟩
  have hC0A : C0 ⊆ A := Finset.mem_powerset.mp hC0
  have hup : ∀ τ : Fin (n + 1) → ℝ,
      ∑ o, jobCount h thr A o (τ o) -
        ∑ j : Fin n, slotCount g s j (max (τ j.castSucc) (τ j.succ - δ j)) ≤
          (C0.card : ℤ) - (nbr h thr g s δ C0).card := fun τ =>
    (eval_le A τ).trans (hmax _ (Finset.mem_powerset.mpr (Finset.filter_subset _ _)))
  have hgr : IsGreatest (Set.range fun τ : Fin (n + 1) → ℝ =>
      ∑ o, jobCount h thr A o (τ o) -
        ∑ j : Fin n, slotCount g s j (max (τ j.castSucc) (τ j.succ - δ j)))
      ((C0.card : ℤ) - (nbr h thr g s δ C0).card) := by
    refine ⟨?_, ?_⟩
    · obtain ⟨τ, hτ⟩ := exists_tau (h := h) (thr := thr) (g := g) (s := s) hδ hC0A
      exact ⟨τ, le_antisymm (hup τ) hτ⟩
    · rintro _ ⟨τ, rfl⟩
      exact hup τ
  have hD : deficit h thr g s δ A = (C0.card : ℤ) - (nbr h thr g s δ C0).card :=
    hgr.csSup_eq
  rw [hD]
  exact ⟨fun C hC => hmax C (Finset.mem_powerset.mpr hC), C0, hC0A, rfl⟩

theorem deficit_nonneg (hδ : ∀ j, 0 ≤ δ j) (A : Finset ι) :
    0 ≤ deficit h thr g s δ A := by
  have := (deficit_spec (h := h) (thr := thr) (g := g) (s := s) hδ A).1 ∅ (Finset.empty_subset _)
  have h0 : nbr h thr g s δ (∅ : Finset ι) = ∅ := by
    ext m; simp [mem_nbr]
  simpa [h0] using this

theorem Matchable.card_le (hδ : ∀ j, 0 ≤ δ j) {B Y : Finset ι}
    (hM : Matchable h thr g s δ B) (hB : B ⊆ Y) :
    (B.card : ℤ) ≤ Y.card - deficit h thr g s δ Y := by
  classical
  obtain ⟨C, hC, hCd⟩ := (deficit_spec (h := h) (thr := thr) (g := g) (s := s) hδ Y).2
  have h1 := hM.card_inter_le C
  have h2 : (B \ C).card ≤ (Y \ C).card := Finset.card_le_card (Finset.sdiff_subset_sdiff hB le_rfl)
  have h3 := Finset.card_sdiff_add_card_eq_card hC
  have h4 := Finset.card_sdiff_add_card_inter B C
  have : B.card ≤ (nbr h thr g s δ C).card + (Y \ C).card := by omega
  have : (B.card : ℤ) ≤ (nbr h thr g s δ C).card + (Y \ C).card := by exact_mod_cast this
  have : ((Y \ C).card : ℤ) + C.card = Y.card := by exact_mod_cast h3
  linarith

theorem extend (hδ : ∀ j, 0 ≤ δ j) {B Y : Finset ι} (hB : B ⊆ Y)
    (hM : Matchable h thr g s δ B) :
    ∃ B', B ⊆ B' ∧ B' ⊆ Y ∧ Matchable h thr g s δ B' ∧
      (Y.card : ℤ) - deficit h thr g s δ Y ≤ B'.card := by
  classical
  obtain ⟨d, hd⟩ : ∃ d : ℕ, (d : ℤ) = deficit h thr g s δ Y :=
    ⟨(deficit h thr g s δ Y).toNat, Int.toNat_of_nonneg (deficit_nonneg hδ Y)⟩
  have hspec := (deficit_spec (h := h) (thr := thr) (g := g) (s := s) hδ Y).1
  let t : {v // v ∈ Y} → Finset (κ ⊕ Fin d) := fun v =>
    (Finset.univ.filter fun m => Compat h thr g s δ v.1 m).disjSum
      (if v.1 ∈ B then ∅ else Finset.univ)
  have hall : ∀ S : Finset {v // v ∈ Y}, S.card ≤ (S.biUnion t).card := by
    intro S
    set C : Finset ι := S.image Subtype.val with hCdef
    have hCS : C.card = S.card := Finset.card_image_of_injective _ Subtype.val_injective
    have hCY : C ⊆ Y := by
      intro v hv
      obtain ⟨w, _, rfl⟩ := Finset.mem_image.mp hv
      exact w.2
    set X : Finset (Fin d) := if ∃ v ∈ C, v ∉ B then Finset.univ else ∅ with hX
    have hsub : (nbr h thr g s δ C).disjSum X ⊆ S.biUnion t := by
      intro x hx
      rcases x with m | i
      · obtain ⟨v, hv, hc⟩ := mem_nbr.mp (Finset.inl_mem_disjSum.mp hx)
        obtain ⟨w, hw, rfl⟩ := Finset.mem_image.mp hv
        exact Finset.mem_biUnion.mpr ⟨w, hw, Finset.inl_mem_disjSum.mpr (by simpa using hc)⟩
      · have hi := Finset.inr_mem_disjSum.mp hx
        by_cases hex : ∃ v ∈ C, v ∉ B
        · obtain ⟨v, hv, hvB⟩ := hex
          obtain ⟨w, hw, rfl⟩ := Finset.mem_image.mp hv
          exact Finset.mem_biUnion.mpr ⟨w, hw, Finset.inr_mem_disjSum.mpr (by simp [hvB])⟩
        · simp [hX, hex] at hi
    have hcard := Finset.card_le_card hsub
    rw [Finset.card_disjSum] at hcard
    by_cases hex : ∃ v ∈ C, v ∉ B
    · have hXc : X.card = d := by simp [hX, hex]
      have h1 := hspec C hCY
      have : C.card ≤ (nbr h thr g s δ C).card + d := by omega
      omega
    · have hXc : X.card = 0 := by simp [hX, hex]
      have hCB : C ⊆ B := fun v hv => by
        by_contra hvB
        exact hex ⟨v, hv, hvB⟩
      have h1 := Matchable.card_inter_le hM C
      rw [Finset.inter_eq_right.mpr hCB] at h1
      omega
  obtain ⟨g', hginj, hgmem⟩ := (Finset.all_card_le_biUnion_card_iff_exists_injective t).mp hall
  let G : ι → Option (κ ⊕ Fin d) := fun v => if hv : v ∈ Y then some (g' ⟨v, hv⟩) else none
  have hG : ∀ v (hv : v ∈ Y), G v = some (g' ⟨v, hv⟩) := fun v hv => by simp [G, hv]
  let B' : Finset ι := Y.filter fun v => ∃ m, G v = some (Sum.inl m)
  have hB'Y : B' ⊆ Y := Finset.filter_subset _ _
  have hGinj : Set.InjOn G (Y : Set ι) := by
    intro v hv w hw hvw
    have := hginj (show g' ⟨v, hv⟩ = g' ⟨w, hw⟩ by
      have h2 := hvw
      rw [hG v hv, hG w hw] at h2
      exact Option.some.inj h2)
    simpa using congrArg Subtype.val this
  have hB'spec : ∀ v : {v // v ∈ B'}, G v.1 = some (Sum.inl (Classical.choose (Finset.mem_filter.mp v.2).2)) :=
    fun v => Classical.choose_spec (Finset.mem_filter.mp v.2).2
  refine ⟨B', ?_, hB'Y, ⟨fun v => Classical.choose (Finset.mem_filter.mp v.2).2, ?_, ?_⟩, ?_⟩
  · intro v hv
    refine Finset.mem_filter.mpr ⟨hB hv, ?_⟩
    have hmem := hgmem ⟨v, hB hv⟩
    cases hgv : g' ⟨v, hB hv⟩ with
    | inl m => exact ⟨m, by rw [hG v (hB hv), hgv]⟩
    | inr i => simp [t, hgv, hv] at hmem
  · intro v w hvw
    have h1 := hB'spec v
    have h2 := hB'spec w
    have hvw' : G v.1 = G w.1 := by
      rw [h1, h2]
      exact congrArg (fun m => some (Sum.inl m)) hvw
    exact Subtype.ext (hGinj (hB'Y v.2) (hB'Y w.2) hvw')
  · intro v
    have hvY := hB'Y v.2
    have h1 := hB'spec v
    have hmem := hgmem ⟨v.1, hvY⟩
    rw [show g' ⟨v.1, hvY⟩ = Sum.inl (Classical.choose (Finset.mem_filter.mp v.2).2)
      from Option.some.inj ((hG v.1 hvY).symm.trans h1)] at hmem
    simpa [t] using Finset.inl_mem_disjSum.mp hmem
  · have h1 : (Y \ B').card ≤ d := by
      have := Finset.card_le_card_of_injOn G (s := Y \ B')
        (t := (Finset.univ : Finset (Fin d)).map ⟨fun i => some (Sum.inr i),
          fun a b hab => Sum.inr_injective (Option.some.inj hab)⟩) ?_
        (hGinj.mono (by intro v hv; exact (Finset.mem_sdiff.mp hv).1))
      · simpa using this
      · intro v hv
        have hv' := Finset.mem_sdiff.mp hv
        rw [Finset.mem_coe, Finset.mem_map]
        rw [hG v hv'.1]
        cases hgv : g' ⟨v, hv'.1⟩ with
        | inl m => exact absurd (Finset.mem_filter.mpr ⟨hv'.1, m, by rw [hG v hv'.1, hgv]⟩) hv'.2
        | inr i => exact ⟨i, Finset.mem_univ _, rfl⟩
    have h2 := Finset.card_sdiff_add_card_eq_card hB'Y
    have : (Y.card : ℤ) = (Y \ B').card + B'.card := by exact_mod_cast h2.symm
    have : ((Y \ B').card : ℤ) ≤ d := by exact_mod_cast h1
    linarith

theorem part_one (hδ : ∀ j, 0 ≤ δ j) (A : Finset ι) :
    IsGreatest {k : ℤ | ∃ B ⊆ A, Matchable h thr g s δ B ∧ (B.card : ℤ) = k}
      ((A.card : ℤ) - deficit h thr g s δ A) := by
  refine ⟨?_, ?_⟩
  · obtain ⟨B', -, hB'A, hM, hle⟩ := extend hδ (Finset.empty_subset A)
      (Matchable.empty (h := h) (thr := thr) (g := g) (s := s) (δ := δ))
    exact ⟨B', hB'A, hM, le_antisymm (hM.card_le hδ hB'A) hle⟩
  · rintro k ⟨B, hBA, hM, rfl⟩
    exact hM.card_le hδ hBA

theorem level_of_all {a : ι → ℝ} {X : Finset ι} {u : ℝ} (hu : ∀ x ∈ X, u ≤ a x) :
    level a X u = X :=
  Finset.filter_true_of_mem hu

theorem deficit_empty (hδ : ∀ j, 0 ≤ δ j) :
    deficit h thr g s δ (∅ : Finset ι) = 0 := by
  obtain ⟨C, hC, hCd⟩ := (deficit_spec (h := h) (thr := thr) (g := g) (s := s) hδ
    (∅ : Finset ι)).2
  rw [Finset.subset_empty.mp hC] at hCd
  have h0 : nbr h thr g s δ (∅ : Finset ι) = ∅ := by
    ext m; simp [mem_nbr]
  simp [h0] at hCd
  exact hCd.symm

theorem exists_chain [DecidableEq ι] (hδ : ∀ j, 0 ≤ δ j) (a : ι → ℝ) (X : Finset ι) :
    ∃ B ⊆ X, Matchable h thr g s δ B ∧ ∀ u : ℝ,
      ((level a B u).card : ℤ) =
        (level a X u).card - deficit h thr g s δ (level a X u) := by
  induction X using Finset.induction_on_min_value a with
  | empty =>
    refine ⟨∅, le_rfl, Matchable.empty, fun u => ?_⟩
    simp [level, deficit_empty hδ]
  | insert v s' hv hmin ih =>
    obtain ⟨B', hB's, hM', hB'u⟩ := ih
    have hs'lev : level a s' (a v) = s' := level_of_all hmin
    have hB'card : (B'.card : ℤ) = s'.card - deficit h thr g s δ s' := by
      have := hB'u (a v)
      rwa [level_of_all (fun x hx => hmin x (hB's hx)), hs'lev] at this
    have hXlev : level a (insert v s') (a v) = insert v s' :=
      level_of_all fun x hx => by
        rcases Finset.mem_insert.mp hx with rfl | hx
        · exact le_rfl
        · exact hmin x hx
    obtain ⟨B'', hB'B'', hB''X, hM'', hle⟩ := extend hδ
      (hB's.trans (Finset.subset_insert v s')) hM'
    have hge := hM''.card_le hδ hB''X
    have herase : B''.erase v = B' := by
      have hsub : B''.erase v ⊆ s' := by
        intro w hw
        rcases Finset.mem_insert.mp (hB''X (Finset.mem_of_mem_erase hw)) with rfl | h2
        · exact absurd rfl (Finset.ne_of_mem_erase hw)
        · exact h2
      have hc := (hM''.mono (Finset.erase_subset v B'')).card_le hδ hsub
      symm
      refine Finset.eq_of_subset_of_card_le ?_ ?_
      · intro w hw
        exact Finset.mem_erase.mpr ⟨fun hwv => hv (hwv ▸ hB's hw), hB'B'' hw⟩
      · have : ((B''.erase v).card : ℤ) ≤ B'.card := by rw [hB'card]; exact hc
        exact_mod_cast this
    refine ⟨B'', hB''X, hM'', fun u => ?_⟩
    by_cases hu : u ≤ a v
    · have hall : ∀ x ∈ insert v s', u ≤ a x := fun x hx => by
        rcases Finset.mem_insert.mp hx with rfl | hx
        · exact hu
        · exact hu.trans (hmin x hx)
      rw [level_of_all hall, level_of_all (fun x hx => hall x (hB''X hx))]
      have := hM''.card_le hδ hB''X
      omega
    · have hlt : a v < u := not_le.mp hu
      have hX : level a (insert v s') u = level a s' u := by
        ext w
        simp only [level, Finset.mem_filter, Finset.mem_insert]
        constructor
        · rintro ⟨rfl | hw, hwu⟩
          · exact absurd hwu hu
          · exact ⟨hw, hwu⟩
        · rintro ⟨hw, hwu⟩
          exact ⟨Or.inr hw, hwu⟩
      have hB : level a B'' u = level a B' u := by
        ext w
        simp only [level, Finset.mem_filter]
        constructor
        · rintro ⟨hw, hwu⟩
          have hwv : w ≠ v := fun h => hu (h ▸ hwu)
          exact ⟨herase ▸ Finset.mem_erase.mpr ⟨hwv, hw⟩, hwu⟩
        · rintro ⟨hw, hwu⟩
          exact ⟨hB'B'' hw, hwu⟩
      rw [hX, hB]
      exact hB'u u

end

section
open MeasureTheory

theorem indicator_eq {c : ℝ} :
    (fun u : ℝ => if u ≤ c then (1 : ℝ) else 0) = Set.indicator (Set.Iic c) 1 := by
  ext u
  by_cases hu : u ≤ c <;> simp [Set.indicator, hu]

theorem integrableOn_indicator (c : ℝ) :
    IntegrableOn (fun u : ℝ => if u ≤ c then (1 : ℝ) else 0) (Set.Ioi 0) := by
  rw [indicator_eq, IntegrableOn, integrable_indicator_iff measurableSet_Iic, IntegrableOn,
    Measure.restrict_restrict measurableSet_Iic]
  have : Set.Iic c ∩ Set.Ioi 0 = Set.Ioc 0 c := by
    ext u; simp [and_comm]
  rw [this]
  exact integrable_const (1 : ℝ)

theorem integral_indicator_eq {c : ℝ} (hc : 0 ≤ c) :
    ∫ u in Set.Ioi (0 : ℝ), (if u ≤ c then (1 : ℝ) else 0) = c := by
  rw [indicator_eq, integral_indicator measurableSet_Iic, Measure.restrict_restrict measurableSet_Iic]
  have : Set.Iic c ∩ Set.Ioi 0 = Set.Ioc 0 c := by
    ext u; simp [and_comm]
  rw [this]
  simp [hc]

theorem level_card_eq {ι : Type} (a : ι → ℝ) (B : Finset ι) (u : ℝ) :
    (((level a B u).card : ℕ) : ℝ) = ∑ v ∈ B, if u ≤ a v then (1 : ℝ) else 0 := by
  rw [level, Finset.card_filter]
  push_cast
  rfl

theorem integrableOn_level_card {ι : Type} (a : ι → ℝ) (B : Finset ι) :
    IntegrableOn (fun u : ℝ => (((level a B u).card : ℕ) : ℝ)) (Set.Ioi 0) := by
  simp only [level_card_eq]
  exact integrable_finsetSum _ fun v _ => integrableOn_indicator (a v)

theorem sum_eq_integral {ι : Type} {a : ι → ℝ} (ha : ∀ v, 0 ≤ a v) (B : Finset ι) :
    ∑ v ∈ B, a v = ∫ u in Set.Ioi (0 : ℝ), (((level a B u).card : ℕ) : ℝ) := by
  simp only [level_card_eq]
  rw [integral_finsetSum _ fun v _ => integrableOn_indicator (a v)]
  exact Finset.sum_congr rfl fun v _ => (integral_indicator_eq (ha v)).symm

end

section
open MeasureTheory

variable {n : ℕ} {ι κ : Type} [Fintype κ]
  {h : ι → Fin (n + 1)} {thr : ι → ℝ} {g : κ → Fin n} {s : κ → ℝ}
  {δ : Fin n → ℝ}

theorem part_two (hδ : ∀ j, 0 ≤ δ j) {a : ι → ℝ} (ha : ∀ v, 0 ≤ a v) (A : Finset ι) :
    IsGreatest {w : ℝ | ∃ B ⊆ A, Matchable h thr g s δ B ∧ w = ∑ v ∈ B, a v}
      (∫ u in Set.Ioi (0 : ℝ),
        (((level a A u).card : ℝ) - (deficit h thr g s δ (level a A u) : ℝ))) := by
  classical
  obtain ⟨B0, hB0A, hM0, hchain⟩ := exists_chain (h := h) (thr := thr) (g := g) (s := s)
    hδ a A
  have hF : (fun u : ℝ => (((level a A u).card : ℝ) -
      (deficit h thr g s δ (level a A u) : ℝ))) = fun u => (((level a B0 u).card : ℕ) : ℝ) := by
    funext u
    have := congrArg (Int.cast : ℤ → ℝ) (hchain u)
    push_cast at this
    linarith
  rw [hF]
  refine ⟨⟨B0, hB0A, hM0, (sum_eq_integral ha B0).symm⟩, ?_⟩
  rintro w ⟨B, hBA, hM, rfl⟩
  rw [sum_eq_integral ha B]
  refine integral_mono (integrableOn_level_card a B) (integrableOn_level_card a B0) fun u => ?_
  have h1 : Matchable h thr g s δ (level a B u) := hM.mono (Finset.filter_subset _ _)
  have hsub : level a B u ⊆ level a A u := Finset.filter_subset_filter _ hBA
  have h2 := h1.card_le hδ hsub
  have h3 := hchain u
  have hnat : (level a B u).card ≤ (level a B0 u).card := by omega
  exact Nat.cast_le.mpr hnat

end

/-- The claim: the rank formula and the exact weighted maximum. -/
theorem claim : statement := by
  intro n _ ι κ _ _ h thr a g s δ ha hδ A
  classical
  exact ⟨part_one hδ A, part_two hδ ha A⟩

end Collatz.L7788
