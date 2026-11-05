import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompLib
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Statement

/-!
# The finite-orbit problem is Π⁰₂

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface.
`finiteOrbitsProblem_isPi02`: for every `k`, a list `L` of letters lies in
`FiniteOrbitsProblem k` exactly when for every integer `x` there is a finite
list `S` of integers (`OrbitCert`) that contains `x`, is closed under every letter
of `L`, and separates every two letters of `L` by a point where their actions
differ, while `L` has length `k` and its letters are class transpositions. The
orbit of `x` is the least set containing `x` closed under the letters, so a
closed finite `S` bounds it; conversely the union of the finitely many finite
orbits of `x` and the separating points is such an `S`. The disjointness
clause of `Letter.Valid` quantifies over `ℤ`; it is equivalent to its
restriction to one period `[0, m n)` (`valid_iff_validN`), so the whole
certificate check is primitive recursive (`primrecPred_cert`).
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness
open Encodable Denumerable Primrec

/-! ### Validity over one period -/

/-- `Letter.Valid` with the disjointness clause checked over one period. -/
def ValidN (l : Letter) : Prop :=
  0 < l.2.1 ∧ l.1 < l.2.1 ∧ 0 < l.2.2.2 ∧ l.2.2.1 < l.2.2.2 ∧
    ∀ t < l.2.1 * l.2.2.2, ¬ (t % l.2.1 = l.1 ∧ t % l.2.2.2 = l.2.2.1)

/-- Two classes meet when they meet in `[0, m n)`, since reduction modulo `m n`
keeps both residues. -/
lemma valid_iff_validN (l : Letter) : l.Valid ↔ ValidN l := by
  obtain ⟨a, m, b, n⟩ := l
  unfold Letter.Valid ValidN InClass
  dsimp only
  refine and_congr_right fun hm => and_congr_right fun _ => and_congr_right fun hn =>
    and_congr_right fun _ => ⟨fun h t _ ht => h t ⟨by exact_mod_cast ht.1, by exact_mod_cast ht.2⟩,
      fun h x hx => ?_⟩
  -- reduce `x` modulo `m n`
  have hN : (0 : ℤ) < (m : ℤ) * n := by positivity
  have h0 := Int.emod_nonneg x hN.ne'
  have h1 := Int.emod_lt_of_pos x hN
  have ht : (((x % (m * n)).toNat : ℕ) : ℤ) = x % (m * n) := Int.toNat_of_nonneg h0
  refine h (x % (m * n)).toNat ?_ ⟨?_, ?_⟩
  · have : (((x % (m * n)).toNat : ℕ) : ℤ) < ((m * n : ℕ) : ℤ) := by push_cast; omega
    exact_mod_cast this
  · have : (((x % (m * n)).toNat : ℕ) : ℤ) % m = a := by
      rw [ht, Int.emod_emod_of_dvd _ (dvd_mul_right _ _), hx.1]
    exact_mod_cast this
  · have : (((x % (m * n)).toNat : ℕ) : ℤ) % n = b := by
      rw [ht, Int.emod_emod_of_dvd _ (dvd_mul_left _ _), hx.2]
    exact_mod_cast this

theorem primrecPred_validN : PrimrecPred ValidN := by
  have ha : Primrec fun l : Letter => l.1 := fst
  have hm : Primrec fun l : Letter => l.2.1 := fst.comp snd
  have hb : Primrec fun l : Letter => l.2.2.1 := fst.comp (snd.comp snd)
  have hn : Primrec fun l : Letter => l.2.2.2 := snd.comp (snd.comp snd)
  -- the check at one point `t` of the period
  have hr : PrimrecRel fun (t : ℕ) (l : Letter) => ¬ (t % l.2.1 = l.1 ∧ t % l.2.2.2 = l.2.2.1) :=
    (PrimrecPred.and (Primrec.eq.comp (nat_mod.comp fst (hm.comp snd)) (ha.comp snd))
      (Primrec.eq.comp (nat_mod.comp fst (hn.comp snd)) (hb.comp snd))).not
  have hall : PrimrecPred fun l : Letter =>
      ∀ t < l.2.1 * l.2.2.2, ¬ (t % l.2.1 = l.1 ∧ t % l.2.2.2 = l.2.2.1) :=
    ((PrimrecRel.forall_mem_list (R := fun (t : ℕ) (l : Letter) =>
      ¬ (t % l.2.1 = l.1 ∧ t % l.2.2.2 = l.2.2.1)) hr).comp
        (list_range.comp (nat_mul.comp hm hn)) Primrec.id).of_eq fun l => by simp
  exact (nat_lt.comp (const 0) hm).and ((nat_lt.comp ha hm).and
    ((nat_lt.comp (const 0) hn).and ((nat_lt.comp hb hn).and hall)))

/-! ### The action of a letter -/

theorem primrecPred_inClass : PrimrecPred fun p : (ℕ × ℕ) × ℤ => InClass p.1.1 p.1.2 p.2 :=
  Primrec.eq.comp (primrec_int_emod.comp snd (primrec_int_natCast.comp (snd.comp fst)))
    (primrec_int_natCast.comp (fst.comp fst))

theorem primrec_apply1 : Primrec₂ apply1 := by
  have ha : Primrec fun p : Letter × ℤ => (p.1.1 : ℤ) := primrec_int_natCast.comp (fst.comp fst)
  have hm : Primrec fun p : Letter × ℤ => (p.1.2.1 : ℤ) :=
    primrec_int_natCast.comp (fst.comp (snd.comp fst))
  have hb : Primrec fun p : Letter × ℤ => (p.1.2.2.1 : ℤ) :=
    primrec_int_natCast.comp (fst.comp (snd.comp (snd.comp fst)))
  have hn : Primrec fun p : Letter × ℤ => (p.1.2.2.2 : ℤ) :=
    primrec_int_natCast.comp (snd.comp (snd.comp (snd.comp fst)))
  have hc₁ : PrimrecPred fun p : Letter × ℤ => InClass p.1.1 p.1.2.1 p.2 :=
    primrecPred_inClass.comp (pair (pair (fst.comp fst) (fst.comp (snd.comp fst))) snd)
  have hc₂ : PrimrecPred fun p : Letter × ℤ => InClass p.1.2.2.1 p.1.2.2.2 p.2 :=
    primrecPred_inClass.comp
      (pair (pair (fst.comp (snd.comp (snd.comp fst))) (snd.comp (snd.comp (snd.comp fst)))) snd)
  have he₁ : Primrec fun p : Letter × ℤ =>
      (p.1.2.2.1 : ℤ) + p.1.2.2.2 * ((p.2 - p.1.1) / p.1.2.1) :=
    primrec_int_add.comp hb (primrec_int_mul.comp hn
      (primrec_int_ediv.comp (primrec_int_sub.comp snd ha) hm))
  have he₂ : Primrec fun p : Letter × ℤ =>
      (p.1.1 : ℤ) + p.1.2.1 * ((p.2 - p.1.2.2.1) / p.1.2.2.2) :=
    primrec_int_add.comp ha (primrec_int_mul.comp hm
      (primrec_int_ediv.comp (primrec_int_sub.comp snd hb) hn))
  exact (Primrec.ite hc₁ he₁ (Primrec.ite hc₂ he₂ snd)).of_eq fun _ => rfl

/-! ### List combinators -/

theorem primrecRel_mem : PrimrecRel fun (x : ℤ) (S : List ℤ) => x ∈ S :=
  (PrimrecRel.exists_mem_list (R := fun y x : ℤ => y = x) Primrec.eq).swap.of_eq fun x S => by
    simp [Function.swap]

/-- A pairwise check with a parameter is primitive recursive. -/
theorem primrecPred_pairwise {α β : Type} [Primcodable α] [Primcodable β]
    {R : α → β → β → Prop} (hR : PrimrecPred fun p : α × β × β => R p.1 p.2.1 p.2.2) :
    PrimrecPred fun p : α × List β => p.2.Pairwise (R p.1) := by
  classical
  -- the head is related to every later element
  have hrel : PrimrecRel fun (c : β) (q : α × β) => R q.1 q.2 c :=
    hR.comp (pair (fst.comp snd) (pair (snd.comp snd) fst))
  have hhead : PrimrecPred fun x : (α × List β) × β × List β × Bool =>
      ∀ c ∈ x.2.2.1, R x.1.1 x.2.1 c :=
    hrel.forall_mem_list.comp (fst.comp (snd.comp snd)) (pair (fst.comp fst) (fst.comp snd))
  have hrec : Primrec fun p : α × List β =>
      List.recOn (motive := fun _ => Bool) p.2 true fun b l IH =>
        decide (∀ c ∈ l, R p.1 b c) && IH :=
    list_rec snd (const true)
      (Primrec.and.comp hhead.decide (snd.comp (snd.comp snd))).to₂
  refine Primrec.primrecPred (hrec.of_eq fun p => ?_)
  obtain ⟨a, L⟩ := p
  induction L with
  | nil => simp
  | cons b L ih =>
    simp only [List.pairwise_cons] at ih ⊢
    rw [ih, Bool.decide_and]

/-! ### Certificates -/

/-- Some point of `S` separates every two letters of `L`. -/
def SepBy (L : List Letter) (S : List ℤ) : Prop :=
  L.Pairwise fun l l' => ∃ y ∈ S, apply1 l y ≠ apply1 l' y

/-- `S` is closed under every letter of `L`. -/
def OrbitClosed (L : List Letter) (S : List ℤ) : Prop := ∀ y ∈ S, ∀ l ∈ L, apply1 l y ∈ S

/-- The certificate for `x`: the promise checks and a finite closed `S` that
contains `x` and separates the letters. -/
def OrbitCert (k : ℕ) (L : List Letter) (x : ℤ) (S : List ℤ) : Prop :=
  L.length = k ∧ (∀ l ∈ L, ValidN l) ∧ SepBy L S ∧ x ∈ S ∧ OrbitClosed L S

theorem primrecPred_cert (k : ℕ) :
    PrimrecPred fun p : List Letter × ℤ × List ℤ => OrbitCert k p.1 p.2.1 p.2.2 := by
  have hlen : PrimrecPred fun p : List Letter × ℤ × List ℤ => p.1.length = k :=
    Primrec.eq.comp (list_length.comp fst) (const k)
  have hval : PrimrecPred fun p : List Letter × ℤ × List ℤ => ∀ l ∈ p.1, ValidN l :=
    primrecPred_validN.forall_mem_list.comp fst
  -- separation
  have hne : PrimrecRel fun (y : ℤ) (q : Letter × Letter) => apply1 q.1 y ≠ apply1 q.2 y :=
    (Primrec.eq.comp (primrec_apply1.comp (fst.comp snd) fst)
      (primrec_apply1.comp (snd.comp snd) fst)).not
  have hsep₀ : PrimrecPred fun p : List ℤ × Letter × Letter =>
      ∃ y ∈ p.1, apply1 p.2.1 y ≠ apply1 p.2.2 y :=
    hne.exists_mem_list.comp fst snd
  have hsep : PrimrecPred fun p : List Letter × ℤ × List ℤ => SepBy p.1 p.2.2 :=
    (primrecPred_pairwise (R := fun (S : List ℤ) (l l' : Letter) =>
      ∃ y ∈ S, apply1 l y ≠ apply1 l' y) hsep₀).comp (pair (snd.comp snd) fst)
  have hmem : PrimrecPred fun p : List Letter × ℤ × List ℤ => p.2.1 ∈ p.2.2 :=
    primrecRel_mem.comp (fst.comp snd) (snd.comp snd)
  -- closure
  have hcl₀ : PrimrecRel fun (l : Letter) (q : ℤ × List ℤ) => apply1 l q.1 ∈ q.2 :=
    primrecRel_mem.comp (primrec_apply1.comp fst (fst.comp snd)) (snd.comp snd)
  have hcl₁ : PrimrecRel fun (y : ℤ) (r : List Letter × List ℤ) => ∀ l ∈ r.1, apply1 l y ∈ r.2 :=
    hcl₀.forall_mem_list.comp (fst.comp snd) (pair fst (snd.comp snd))
  have hcl : PrimrecPred fun p : List Letter × ℤ × List ℤ => OrbitClosed p.1 p.2.2 :=
    hcl₁.forall_mem_list.comp (snd.comp snd) (pair fst (snd.comp snd))
  exact hlen.and (hval.and (hsep.and (hmem.and hcl)))

/-! ### Orbits and certificates -/

lemma SepBy.mono {L : List Letter} {S S' : List ℤ} (h : SepBy L S) (hS : ∀ y ∈ S, y ∈ S') :
    SepBy L S' :=
  List.Pairwise.imp (fun ⟨y, hy, hne⟩ => ⟨y, hS y hy, hne⟩) h

lemma distinctMaps_of_sepBy {L : List Letter} {S : List ℤ} (h : SepBy L S) : DistinctMaps L :=
  List.Pairwise.imp (fun ⟨y, _, hne⟩ heq => hne (congrFun heq y)) h

/-- Finitely many points separate pairwise distinct maps. -/
lemma exists_sepBy {L : List Letter} (h : DistinctMaps L) : ∃ W : List ℤ, SepBy L W := by
  induction L with
  | nil => exact ⟨[], List.Pairwise.nil⟩
  | cons l L ih =>
    rw [DistinctMaps, List.pairwise_cons] at h
    obtain ⟨W, hW⟩ := ih h.2
    have hpt : ∀ l' ∈ L, ∃ y, apply1 l y ≠ apply1 l' y := fun l' hl' => by
      by_contra hc
      push Not at hc
      exact h.1 l' hl' (funext hc)
    choose f hf using hpt
    refine ⟨W ++ L.attach.map fun p => f p.1 p.2, List.pairwise_cons.2 ⟨fun l' hl' =>
      ⟨f l' hl', List.mem_append_right _ (List.mem_map.2 ⟨⟨l', hl'⟩, List.mem_attach _ _, rfl⟩),
        hf l' hl'⟩, hW.mono fun y hy => List.mem_append_left _ hy⟩⟩

/-- A closed set containing `x` contains its orbit. -/
lemma orbit_subset_of_closed {L : List Letter} {S : List ℤ} {x : ℤ} (hx : x ∈ S)
    (hS : OrbitClosed L S) : orbit L x ⊆ {y | y ∈ S} := by
  intro y hy
  induction hy with
  | refl => exact hx
  | tail _ hst ih =>
    obtain ⟨l, hl, rfl⟩ := hst
    exact hS _ ih l hl

lemma mem_finiteOrbitsProblem_iff (k : ℕ) (L : List Letter) :
    L ∈ FiniteOrbitsProblem k ↔ ∀ a, ∃ b, OrbitCert k L (ofNat ℤ a) ((decode b).getD []) := by
  constructor
  · rintro ⟨⟨hlen, hval, hdist⟩, hfin⟩ a
    obtain ⟨W, hW⟩ := exists_sepBy hdist
    -- the union of the orbits of `x` and of the separating points
    have hU : (⋃ z ∈ {z | z ∈ ofNat ℤ a :: W}, orbit L z).Finite :=
      (List.finite_toSet _).biUnion fun z _ => hfin z
    have hmem : ∀ y, y ∈ hU.toFinset.toList ↔ ∃ z ∈ ofNat ℤ a :: W, y ∈ orbit L z := by
      intro y
      simp only [Finset.mem_toList, Set.Finite.mem_toFinset, Set.mem_iUnion, Set.mem_ofPred_eq,
        exists_prop]
    refine ⟨encode hU.toFinset.toList, ?_⟩
    rw [encodek, Option.getD_some]
    refine ⟨hlen, fun l hl => (valid_iff_validN l).1 (hval l hl), hW.mono fun y hy => ?_, ?_, ?_⟩
    · exact (hmem y).2 ⟨y, List.mem_cons_of_mem _ hy, Relation.ReflTransGen.refl⟩
    · exact (hmem _).2 ⟨_, List.mem_cons_self, Relation.ReflTransGen.refl⟩
    · intro y hy l hl
      obtain ⟨z, hz, hyz⟩ := (hmem y).1 hy
      exact (hmem _).2 ⟨z, hz, Relation.ReflTransGen.tail hyz ⟨l, hl, rfl⟩⟩
  · intro h
    obtain ⟨_, hlen, hval, hsep, -, -⟩ := h 0
    refine ⟨⟨hlen, fun l hl => (valid_iff_validN l).2 (hval l hl), distinctMaps_of_sepBy hsep⟩,
      fun x => ?_⟩
    obtain ⟨_, -, -, -, hx, hS⟩ := h (encode x)
    rw [ofNat_encode] at hx
    exact (List.finite_toSet _).subset (orbit_subset_of_closed hx hS)

/-- The finite-orbit problem is `Π⁰₂`. -/
theorem finiteOrbitsProblem_isPi02 (k : ℕ) : IsPi02 (FiniteOrbitsProblem k) := by
  refine ⟨fun p => OrbitCert k p.1 (ofNat ℤ p.2.1) ((decode p.2.2).getD []), ?_,
    mem_finiteOrbitsProblem_iff k⟩
  exact ((primrecPred_cert k).comp (pair fst (pair ((Primrec.ofNat ℤ).comp (fst.comp snd))
    (option_getD.comp (Primrec.decode.comp (snd.comp snd)) (const []))))).computablePred

end Collatz.CtFiniteOrbits
