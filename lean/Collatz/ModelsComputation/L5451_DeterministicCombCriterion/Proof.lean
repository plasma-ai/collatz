/-
Collatz/ModelsComputation/L5451_DeterministicCombCriterion/Proof.lean --
proof of claim L5451.

Wiki claim: wiki/theory/models_computation/L5451_deterministic_comb_criterion
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Run and padding calculus: a run splits across `++`, and the paired
  words `cols n x y` split along a common cut (`run_append`,
  `cols_append`, `cols_append_left`); `edge_iff` unfolds the block edges.
* Soundness (`soundness`): an infinite boundary path with chosen blocks
  gives words `w_i = B_i ++ α_i` (`B_i` the concatenation of the earlier
  `β`'s), and the invariant that the first state is the run on
  `(B_i, B_i)` and the second the common run on every earlier source
  against `B_i` (`state_first`, `state_second`); the `t'` test is
  acceptance of the pair, and the lengths grow strictly.
* Completeness (`completeness`): the comb subsequence of an injective
  sequence along an infinite branch of the prefix tree (`comb`, with
  `child_infinite`, `deep_node`, `step_node`), the colouring of pairs by
  the run state against the later cut, the infinite Ramsey theorem for
  finitely many colours (`ramsey`), and the interleaved words and cuts
  whose blocks form an infinite boundary path (`interleaved_path`).
* Cycles and paths of the finite graph coincide (`path_of_cycle`,
  `cycle_of_path`); for an irreflexive transitive relation an infinite
  path is an infinite clique (`wellFoundedTest`).
* The two guards are separated by two explicit two-state automata
  (`D1`: the relation `{([a],[b]) | a ≠ b}`; `D2`: the singleton
  `{([1],[1])}`).
-/
import Collatz.ModelsComputation.L5451_DeterministicCombCriterion.Statement

namespace Collatz.L5451

/-! Runs and padded paired words -/

theorem run_append {Q : Type} (D : PDFA Q) (p : Q) (z z' : List Sym) :
    D.run p (z ++ z') = (D.run p z).bind fun r => D.run r z' := by
  induction z generalizing p with
  | nil => simp [PDFA.run]
  | cons a z ih =>
    simp only [List.cons_append, PDFA.run]
    cases D.step p a with
    | none => simp
    | some p' => simp [ih]

theorem run_append_some {Q : Type} {D : PDFA Q} {p r : Q} {z z' : List Sym}
    (h : D.run p (z ++ z') = some r) :
    ∃ s, D.run p z = some s ∧ D.run s z' = some r := by
  rw [run_append] at h
  cases hz : D.run p z with
  | none => simp [hz] at h
  | some s => exact ⟨s, rfl, by simpa [hz] using h⟩

theorem pad_length_le {n : ℕ} {x : List Bool} (h : x.length ≤ n) :
    (pad n x).length = n := by
  simp [pad]; omega

theorem pad_append_left {n m : ℕ} {x : List Bool} (h : x.length ≤ n) :
    pad (n + m) x = pad n x ++ List.replicate m none := by
  simp only [pad, List.append_assoc]
  congr 1
  rw [← List.replicate_add]
  congr 1
  omega

theorem pad_append {n m : ℕ} {x : List Bool} (x' : List Bool) (h : x.length = n) :
    pad (n + m) (x ++ x') = x.map some ++ pad m x' := by
  simp only [pad, List.map_append, List.length_append, List.append_assoc]
  rw [show n + m - (x.length + x'.length) = m - x'.length by omega]

theorem pad_nil (m : ℕ) : pad m [] = List.replicate m none := by
  simp [pad]

/-- Paired words split along a common cut. -/
theorem cols_append {n m : ℕ} {x y : List Bool} (x' y' : List Bool)
    (hx : x.length = n) (hy : y.length = n) :
    cols (n + m) (x ++ x') (y ++ y') = cols n x y ++ cols m x' y' := by
  unfold cols
  rw [pad_append x' hx, pad_append y' hy]
  have hxp : pad n x = x.map some := by simp [pad, hx]
  have hyp : pad n y = y.map some := by simp [pad, hy]
  rw [hxp, hyp, List.zip_append (by simp [hx, hy])]

/-- Paired words of a short source against a long target split along a cut
of the target. -/
theorem cols_append_left {n m : ℕ} {x y : List Bool} (y' : List Bool)
    (hx : x.length ≤ n) (hy : y.length = n) :
    cols (n + m) x (y ++ y') = cols n x y ++ cols m [] y' := by
  unfold cols
  rw [pad_append_left hx, pad_append y' hy, pad_nil]
  have hyp : pad n y = y.map some := by simp [pad, hy]
  rw [hyp, List.zip_append (by simp [pad_length_le hx, hy])]

theorem cols_zero (x y : List Bool) (hx : x = []) (hy : y = []) :
    cols 0 x y = [] := by
  subst hx hy; simp [cols, pad]

/-! Edges of the boundary graph -/

theorem edge_iff {Q : Type} (D : PDFA Q) (v v' : Q × Option Q) :
    Edge D v v' ↔ ∃ α β : List Bool, ∃ s : Q, v'.2 = some s ∧ α ≠ [] ∧ β ≠ [] ∧
      α.length ≤ β.length ∧
      D.run v.1 (cols β.length β β) = some v'.1 ∧
      D.run v.1 (cols β.length α β) = some s ∧
      (v.2 = none → v.1 = D.init) ∧
      (∀ q, v.2 = some q → D.run q (cols β.length [] β) = some s ∧
        ∃ t ∈ D.final, D.run q (cols α.length [] α) = some t) := by
  rcases v with ⟨p, o⟩
  rcases v' with ⟨p', o'⟩
  constructor
  · rintro ⟨s, rfl, α, β, hα, hβ, hle, h1, h2, h3⟩
    refine ⟨α, β, s, rfl, hα, hβ, hle, h1, h2, ?_, ?_⟩
    · intro h
      cases o with
      | none => exact h3
      | some q => simp at h
    · intro q h
      cases o with
      | none => simp at h
      | some q' =>
        obtain rfl : q' = q := by simpa using h
        exact h3
  · rintro ⟨α, β, s, rfl, hα, hβ, hle, h1, h2, h3, h4⟩
    refine ⟨s, rfl, α, β, hα, hβ, hle, h1, h2, ?_⟩
    cases o with
    | none => exact h3 rfl
    | some q => exact h4 q rfl

/-! Infinite paths and cycles of a finite graph -/

theorem path_of_cycle {V : Type} {E : V → V → Prop} {x v : V}
    (h : Relation.ReflTransGen E x v) (hc : Relation.TransGen E v v) :
    ∃ f : ℕ → V, f 0 = x ∧ ∀ n, E (f n) (f (n + 1)) := by
  have hsucc : ∀ y : {y : V // Relation.TransGen E y y},
      ∃ z : {y : V // Relation.TransGen E y y}, E y.1 z.1 := by
    rintro ⟨y, hy⟩
    obtain ⟨z, hyz, hzy⟩ := Relation.TransGen.head'_iff.1 hy
    exact ⟨⟨z, Relation.TransGen.tail' hzy hyz⟩, hyz⟩
  choose nxt hnxt using hsucc
  let g : ℕ → {y : V // Relation.TransGen E y y} := fun n => Nat.rec ⟨v, hc⟩ (fun _ y => nxt y) n
  have hg : ∀ n, E (g n).1 (g (n + 1)).1 := fun n => hnxt (g n)
  induction h using Relation.ReflTransGen.head_induction_on with
  | refl => exact ⟨fun n => (g n).1, rfl, hg⟩
  | @head a b hab _ ih =>
    obtain ⟨f, hf0, hf⟩ := ih
    refine ⟨fun n => match n with | 0 => a | m + 1 => f m, rfl, fun n => ?_⟩
    cases n with
    | zero => simpa [hf0] using hab
    | succ m => exact hf m

theorem cycle_of_path {V : Type} [Finite V] {E : V → V → Prop} (f : ℕ → V)
    (hf : ∀ n, E (f n) (f (n + 1))) :
    ∃ v, Relation.ReflTransGen E (f 0) v ∧ Relation.TransGen E v v := by
  have hlt : ∀ i k, Relation.TransGen E (f i) (f (i + k + 1)) := by
    intro i k
    induction k with
    | zero => exact Relation.TransGen.single (hf i)
    | succ k ih => exact Relation.TransGen.tail ih (hf _)
  have hle : ∀ i, Relation.ReflTransGen E (f 0) (f i) := by
    intro i
    induction i with
    | zero => exact Relation.ReflTransGen.refl
    | succ i ih => exact Relation.ReflTransGen.tail ih (hf i)
  obtain ⟨i, j, hij, hfij⟩ := Finite.exists_ne_map_eq_of_infinite f
  rcases lt_or_gt_of_ne hij with h | h
  · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_lt h
    refine ⟨f i, hle i, ?_⟩
    have := hlt i k
    rwa [← hfij] at this
  · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_lt h
    refine ⟨f j, hle j, ?_⟩
    have := hlt j k
    rwa [hfij] at this

/-! Soundness: a boundary path gives an infinite clique -/

/-- `B_n = β_0 ⋯ β_{n-1}`, the cut words of a path of blocks. -/
def concatB (β : ℕ → List Bool) : ℕ → List Bool
  | 0 => []
  | n + 1 => concatB β n ++ β n

theorem soundness {Q : Type} (D : PDFA Q) (f : ℕ → Q × Option Q)
    (h0 : f 0 = (D.init, none)) (hf : ∀ n, Edge D (f n) (f (n + 1))) :
    InfClique D.rel := by
  have H := fun n => (edge_iff D (f n) (f (n + 1))).1 (hf n)
  choose α β s hs hα hβ hle h1 h2 hnone hsome using H
  let B : ℕ → List Bool := concatB β
  have hBsucc : ∀ n, B (n + 1) = B n ++ β n := fun n => rfl
  have hlenB : ∀ n, (B (n + 1)).length = (B n).length + (β n).length := by
    intro n; rw [hBsucc, List.length_append]
  have hmono : Monotone fun n => (B n).length :=
    monotone_nat_of_le_succ fun n => by rw [hlenB]; omega
  have hwB : ∀ n, (B n).length < (B n ++ α n).length ∧
      (B n ++ α n).length ≤ (B (n + 1)).length := by
    intro n
    have := List.length_pos_of_ne_nil (hα n)
    have := hle n
    rw [hlenB]; simp only [List.length_append]; omega
  have hwle : ∀ h n, h < n → (B h ++ α h).length ≤ (B n).length := fun h n hh =>
    le_trans (hwB h).2 (hmono (Nat.succ_le_of_lt hh))
  -- the first state is the run on `(B_n, B_n)`
  have I1 : ∀ n, D.run D.init (cols (B n).length (B n) (B n)) = some (f n).1 := by
    intro n
    induction n with
    | zero =>
      rw [show B 0 = [] from rfl, List.length_nil, cols_zero _ _ rfl rfl, h0]; rfl
    | succ n ih =>
      rw [hBsucc, List.length_append, cols_append _ _ rfl rfl, run_append, ih]
      exact h1 n
  -- the new source against `B_{m+1}`
  have Ddirect : ∀ m, D.run D.init (cols (B (m + 1)).length (B m ++ α m) (B (m + 1))) =
      some (s m) := by
    intro m
    rw [hlenB, hBsucc, cols_append _ _ rfl rfl, run_append, I1 m]
    exact h2 m
  -- the second state is the common run of all sources
  have I2 : ∀ m h, h ≤ m →
      D.run D.init (cols (B (m + 1)).length (B h ++ α h) (B (m + 1))) = some (s m) := by
    intro m
    induction m with
    | zero =>
      intro h hh
      obtain rfl : h = 0 := by omega
      exact Ddirect 0
    | succ m ih =>
      intro h hh
      by_cases hhm : h = m + 1
      · subst hhm; exact Ddirect (m + 1)
      · have hlt : h < m + 1 := by omega
        rw [hlenB (m + 1), hBsucc (m + 1), cols_append_left _ (hwle h (m + 1) hlt) rfl,
          run_append, ih h (by omega)]
        exact (hsome (m + 1) (s m) (hs m)).1
  have hlenw : ∀ n, (B n ++ α n).length < (B (n + 1) ++ α (n + 1)).length := by
    intro n
    have := (hwB n).2
    have := (hwB (n + 1)).1
    omega
  refine ⟨fun n => B n ++ α n, ?_, ?_⟩
  · have : StrictMono fun n => (B n ++ α n).length := strictMono_nat_of_lt_succ hlenw
    intro i j hij
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · have := this h
      simp only [hij] at this
      exact lt_irrefl _ this
    · have := this h
      simp only [hij] at this
      exact lt_irrefl _ this
  · intro i j hij
    obtain ⟨m, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
    have hi : i ≤ m := by omega
    have hmax : max (B i ++ α i).length (B (m + 1) ++ α (m + 1)).length =
        (B (m + 1)).length + (α (m + 1)).length := by
      have := hwle i (m + 1) (by omega)
      have := (hwB (m + 1)).1
      simp only [List.length_append] at *
      omega
    obtain ⟨t, ht, hrun⟩ := (hsome (m + 1) (s m) (hs m)).2
    refine ⟨t, ht, ?_⟩
    unfold conv
    rw [hmax, cols_append_left _ (hwle i (m + 1) (by omega)) rfl, run_append,
      I2 m i hi]
    exact hrun

/-! The infinite Ramsey theorem for pairs and finitely many colours -/

theorem ramsey_step {κ : Type} [Finite κ] (c : ℕ → ℕ → κ) (S : Set ℕ) (hS : S.Infinite) :
    ∃ a ∈ S, ∃ S' : Set ℕ, S' ⊆ S ∧ S'.Infinite ∧ (∀ j ∈ S', a < j) ∧
      ∃ k : κ, ∀ j ∈ S', c a j = k := by
  obtain ⟨a, ha⟩ := hS.nonempty
  have hT : (S ∩ {j | a < j}).Infinite := by
    have : S ∩ {j | a < j} = S \ Set.Iic a := by ext; simp
    rw [this]; exact hS.sdiff (Set.finite_Iic a)
  have hk : ∃ k : κ, ¬ {j | j ∈ S ∩ {j | a < j} ∧ c a j = k}.Finite := by
    by_contra hcon
    push Not at hcon
    apply hT
    have hsub : S ∩ {j | a < j} ⊆ ⋃ k : κ, {j | j ∈ S ∩ {j | a < j} ∧ c a j = k} :=
      fun j hj => Set.mem_iUnion.2 ⟨c a j, hj, rfl⟩
    exact (Set.finite_iUnion hcon).subset hsub
  obtain ⟨k, hk⟩ := hk
  exact ⟨a, ha, {j | j ∈ S ∩ {j | a < j} ∧ c a j = k}, fun j hj => hj.1.1, hk,
    fun j hj => hj.1.2, k, fun j hj => hj.2⟩

theorem ramsey {κ : Type} [Finite κ] (c : ℕ → ℕ → κ) :
    ∃ (h : ℕ → ℕ) (k0 : κ), StrictMono h ∧ ∀ r s, r < s → c (h r) (h s) = k0 := by
  have hstep : ∀ x : {S : Set ℕ // S.Infinite}, ∃ y : {S : Set ℕ // S.Infinite},
      ∃ a : ℕ, ∃ k : κ, a ∈ x.1 ∧ y.1 ⊆ x.1 ∧ (∀ j ∈ y.1, a < j) ∧ ∀ j ∈ y.1, c a j = k := by
    rintro ⟨S, hS⟩
    obtain ⟨a, ha, S', hsub, hinf, hlt, k, hk⟩ := ramsey_step c S hS
    exact ⟨⟨S', hinf⟩, a, k, ha, hsub, hlt, hk⟩
  choose nxt A K hA hsub hlt hK using hstep
  let X : ℕ → {S : Set ℕ // S.Infinite} := fun n =>
    Nat.rec ⟨Set.univ, Set.infinite_univ⟩ (fun _ x => nxt x) n
  let a : ℕ → ℕ := fun n => A (X n)
  let k : ℕ → κ := fun n => K (X n)
  have hdec : ∀ n m, n ≤ m → (X m).1 ⊆ (X n).1 := by
    intro n m hnm
    induction hnm with
    | refl => exact subset_rfl
    | step _ ih => exact (hsub (X _)).trans ih
  have hmem : ∀ n, a n ∈ (X n).1 := fun n => hA (X n)
  have hnext : ∀ n, a n < a (n + 1) := fun n => hlt (X n) (a (n + 1)) (hmem (n + 1))
  have hcol : ∀ n m, n < m → a n < a m ∧ c (a n) (a m) = k n := by
    intro n m hnm
    have hm : a m ∈ (nxt (X n)).1 := hdec (n + 1) m hnm (hmem m)
    exact ⟨hlt (X n) (a m) hm, hK (X n) (a m) hm⟩
  have hamono : StrictMono a := strictMono_nat_of_lt_succ hnext
  obtain ⟨k0, hk0⟩ := Finite.exists_infinite_fiber k
  have hinf : (Set.ofPred fun n => k n = k0).Infinite := Set.infinite_coe_iff.1 hk0
  refine ⟨fun r => a (Nat.nth (fun n => k n = k0) r), k0,
    hamono.comp (Nat.nth_strictMono hinf), fun r s hrs => ?_⟩
  rw [(hcol _ _ (Nat.nth_strictMono hinf hrs)).2]
  exact Nat.nth_mem_of_infinite hinf r

/-! The comb subsequence along an infinite branch of the prefix tree -/

/-- A node of the prefix tree: a prefix `u` and an infinite index set of
words extending it. -/
structure Node (w : ℕ → List Bool) where
  u : List Bool
  S : Set ℕ
  inf : S.Infinite
  pre : ∀ i ∈ S, u <+: w i

theorem child_infinite (w : ℕ → List Bool) (hw : Function.Injective w) (u : List Bool)
    (S : Set ℕ) (hS : S.Infinite) (hpre : ∀ i ∈ S, u <+: w i) :
    ∃ c : Bool, {i | i ∈ S ∧ (u ++ [c]) <+: w i}.Infinite := by
  by_contra hcon
  push Not at hcon
  apply hS
  have hnil : (w ⁻¹' {u}).Finite := (Set.finite_singleton u).preimage hw.injOn
  have hsub : S ⊆ w ⁻¹' {u} ∪ {i | i ∈ S ∧ (u ++ [true]) <+: w i} ∪
      {i | i ∈ S ∧ (u ++ [false]) <+: w i} := by
    intro i hi
    obtain ⟨t, ht⟩ := hpre i hi
    cases t with
    | nil => left; left; simpa using ht.symm
    | cons c t' =>
      have hc : (u ++ [c]) <+: w i := ⟨t', by rw [← ht]; simp⟩
      cases c
      · right; exact ⟨hi, hc⟩
      · left; right; exact ⟨hi, hc⟩
  exact (((hnil.union (hcon true)).union (hcon false))).subset hsub

theorem deep_node (w : ℕ → List Bool) (hw : Function.Injective w) :
    ∀ (n : ℕ) (x : Node w), ∃ y : Node w,
      y.u.length = x.u.length + n ∧ x.u <+: y.u ∧ y.S ⊆ x.S := by
  intro n
  induction n with
  | zero => intro x; exact ⟨x, rfl, List.prefix_refl _, subset_rfl⟩
  | succ n ih =>
    intro x
    obtain ⟨y, h1, h2, h3⟩ := ih x
    obtain ⟨c, hc⟩ := child_infinite w hw y.u y.S y.inf y.pre
    refine ⟨⟨y.u ++ [c], {i | i ∈ y.S ∧ (y.u ++ [c]) <+: w i}, hc, fun i hi => hi.2⟩,
      ?_, h2.trans (List.prefix_append _ _), fun i hi => h3 hi.1⟩
    simp only [List.length_append, List.length_singleton, h1]
    omega

theorem step_node (w : ℕ → List Bool) (hw : Function.Injective w) (x : Node w) :
    ∃ (y : Node w) (i : ℕ), i ∈ x.S ∧ x.u.length < (w i).length ∧
      (w i).length ≤ y.u.length ∧ x.u <+: y.u ∧ y.S ⊆ x.S ∧ ∀ j ∈ y.S, i < j := by
  have hshort : (w ⁻¹' {l : List Bool | l.length ≤ x.u.length}).Finite :=
    (List.finite_length_le Bool x.u.length).preimage hw.injOn
  obtain ⟨i, hiS, hi⟩ := (x.inf.sdiff hshort).nonempty
  have hlen : x.u.length < (w i).length := by
    by_contra hcon
    exact hi (by simpa using hcon)
  have hT : (x.S ∩ {j | i < j}).Infinite := by
    have : x.S ∩ {j | i < j} = x.S \ Set.Iic i := by ext; simp
    rw [this]; exact x.inf.sdiff (Set.finite_Iic i)
  obtain ⟨y, h1, h2, h3⟩ := deep_node w hw (w i).length
    ⟨x.u, x.S ∩ {j | i < j}, hT, fun j hj => x.pre j hj.1⟩
  refine ⟨y, i, hiS, hlen, ?_, h2, fun j hj => (h3 hj).1, fun j hj => (h3 hj).2⟩
  rw [h1]; omega

/-- The comb subsequence: cuts `B k` along an infinite branch and indices
`φ k`, with `B k` a proper prefix of the word `w (φ k)`, which is no longer
than the next cut, and every later word extending the earlier cuts. -/
theorem comb (w : ℕ → List Bool) (hw : Function.Injective w) :
    ∃ (φ : ℕ → ℕ) (B : ℕ → List Bool), StrictMono φ ∧ B 0 = [] ∧
      (∀ k, B k <+: B (k + 1)) ∧
      (∀ k, (B k).length < (w (φ k)).length ∧ (w (φ k)).length ≤ (B (k + 1)).length) ∧
      (∀ j k, j ≤ k → B j <+: w (φ k)) := by
  choose Y I hI hlt hle hpre hsub hgt using step_node w hw
  let X : ℕ → Node w := fun n =>
    Nat.rec ⟨[], Set.univ, Set.infinite_univ, fun _ _ => List.nil_prefix⟩ (fun _ x => Y x) n
  have hchain : ∀ j k, j ≤ k → (X j).u <+: (X k).u := by
    intro j k hjk
    induction hjk with
    | refl => exact List.prefix_refl _
    | step _ ih => exact ih.trans (hpre (X _))
  refine ⟨fun n => I (X n), fun n => (X n).u, ?_, rfl, fun k => hpre (X k),
    fun k => ⟨hlt (X k), hle (X k)⟩, fun j k hjk => (hchain j k hjk).trans ((X k).pre _ (hI (X k)))⟩
  exact strictMono_nat_of_lt_succ fun n => hgt (X n) _ (hI (X (n + 1)))

/-! Completeness: an infinite clique gives a boundary path -/

/-- The cuts of the interleaved blocks: `C 0 = ε` and `C (i + 1)` the cut
`B (h (2 i + 1))` after the `i`-th selected word. -/
def cutSeq (B : ℕ → List Bool) (h : ℕ → ℕ) : ℕ → List Bool
  | 0 => []
  | i + 1 => B (h (2 * i + 1))

theorem completeness_core {Q : Type} [Finite Q] (D : PDFA Q) (u B : ℕ → List Bool)
    (hclique : ∀ i j, i < j → D.rel (u i) (u j))
    (hBpre : ∀ k, B k <+: B (k + 1))
    (hBlen : ∀ k, (B k).length < (u k).length ∧ (u k).length ≤ (B (k + 1)).length)
    (hBu : ∀ j k, j ≤ k → B j <+: u k) : HasCycle D := by
  have hBchain : ∀ j k, j ≤ k → B j <+: B k := by
    intro j k hjk
    induction hjk with
    | refl => exact List.prefix_refl _
    | step _ ih => exact ih.trans (hBpre _)
  have hBle : ∀ j k, j ≤ k → (B j).length ≤ (B k).length := fun j k hjk =>
    (hBchain j k hjk).length_le
  have huB : ∀ i j, i < j → (u i).length ≤ (B j).length := fun i j hij =>
    le_trans (hBlen i).2 (hBle _ _ (by omega))
  -- the colour of a pair: the run state of the earlier word against the later cut
  have col_some : ∀ i j, i < j →
      ∃ q, D.run D.init (cols (B j).length (u i) (B j)) = some q := by
    intro i j hij
    obtain ⟨t, ht⟩ := hBu j (j + 1) (by omega)
    obtain ⟨t0, _, hrun⟩ := hclique i (j + 1) (by omega)
    have hlen : (u (j + 1)).length = (B j).length + t.length := by
      rw [← ht, List.length_append]
    have hi := huB i j hij
    have hmax : max (u i).length (u (j + 1)).length = (B j).length + t.length := by
      rw [← hlen]; apply max_eq_right
      have := hBlen j
      have := hBlen (j + 1)
      have := hBle j (j + 1) (by omega)
      omega
    unfold conv at hrun
    rw [hmax, ← ht, cols_append_left t hi rfl] at hrun
    obtain ⟨q, hq, _⟩ := run_append_some hrun
    exact ⟨q, hq⟩
  obtain ⟨h, k0, hh, hhom⟩ := ramsey fun i j => D.run D.init (cols (B j).length (u i) (B j))
  obtain ⟨q, hq⟩ := col_some (h 0) (h 1) (hh (by omega))
  have hhom' : ∀ r s, r < s →
      D.run D.init (cols (B (h s)).length (u (h r)) (B (h s))) = some q := by
    intro r s hrs
    have e1 := hhom r s hrs
    have e2 := hhom 0 1 (by omega)
    rw [e1, ← e2, hq]
  -- the interleaved words and cuts
  obtain ⟨C, hC0, hCs⟩ : ∃ C : ℕ → List Bool, C 0 = [] ∧ ∀ i, C (i + 1) = B (h (2 * i + 1)) :=
    ⟨cutSeq B h, rfl, fun _ => rfl⟩
  obtain ⟨v, hv⟩ : ∃ v : ℕ → List Bool, ∀ i, v i = u (h (2 * i)) := ⟨_, fun _ => rfl⟩
  have hhmono : ∀ a b, a ≤ b → h a ≤ h b := fun a b hab => hh.monotone hab
  have V1 : ∀ i, C i <+: v i := by
    intro i
    cases i with
    | zero => rw [hC0]; exact List.nil_prefix
    | succ i => rw [hCs, hv]; exact hBu _ _ (hhmono _ _ (by omega))
  have VC : ∀ i, (C i).length ≤ (B (h (2 * i))).length := by
    intro i
    cases i with
    | zero => rw [hC0]; exact Nat.zero_le _
    | succ i => rw [hCs]; exact hBle _ _ (hhmono _ _ (by omega))
  have V2 : ∀ i, (C i).length < (v i).length := by
    intro i
    rw [hv]
    have := VC i
    have := (hBlen (h (2 * i))).1
    omega
  have V3 : ∀ i, (v i).length ≤ (C (i + 1)).length := by
    intro i
    rw [hv, hCs]
    have h1 := (hBlen (h (2 * i))).2
    have h2 : h (2 * i) + 1 ≤ h (2 * i + 1) := hh (by omega)
    exact le_trans h1 (hBle _ _ h2)
  have V4 : ∀ i, C i <+: C (i + 1) := by
    intro i
    cases i with
    | zero => rw [hC0]; exact List.nil_prefix
    | succ i => rw [hCs, hCs]; exact hBchain _ _ (hhmono _ _ (by omega))
  have V4' : ∀ i j, i ≤ j → (C i).length ≤ (C j).length := by
    intro i j hij
    induction hij with
    | refl => exact le_rfl
    | step _ ih => exact le_trans ih (V4 _).length_le
  have V6 : ∀ r i, r < i → D.run D.init (cols (C i).length (v r) (C i)) = some q := by
    intro r i hri
    obtain ⟨m, rfl⟩ : ∃ m, i = m + 1 := ⟨i - 1, by omega⟩
    rw [hCs, hv]
    exact hhom' _ _ (by omega)
  have V7 : ∀ r i, r < i → (v r).length ≤ (C i).length := fun r i hri =>
    le_trans (V3 r) (V4' _ _ (by omega))
  have V5 : ∀ i j, i < j → D.rel (v i) (v j) := by
    intro i j hij
    rw [hv, hv]
    exact hclique _ _ (hh (by omega))
  -- the run on `(C_i, C_i)` is defined: it is a prefix of an accepting run
  have pdef : ∀ i, ∃ p, D.run D.init (cols (C i).length (C i) (C i)) = some p := by
    intro i
    obtain ⟨α, hα⟩ := V1 i
    obtain ⟨β0, hβ0⟩ := (V4 i).trans (V1 (i + 1))
    obtain ⟨t0, _, hrun⟩ := V5 i (i + 1) (by omega)
    have hlen : (v (i + 1)).length = (C i).length + β0.length := by
      rw [← hβ0, List.length_append]
    have hmax : max (v i).length (v (i + 1)).length = (C i).length + β0.length := by
      rw [← hlen]; apply max_eq_right
      have := V3 i
      have := V2 (i + 1)
      omega
    unfold conv at hrun
    rw [hmax, ← hα, ← hβ0, cols_append _ _ rfl rfl] at hrun
    obtain ⟨p, hp, _⟩ := run_append_some hrun
    exact ⟨p, hp⟩
  choose P hP using pdef
  have hP0 : P 0 = D.init := by
    have := hP 0
    rw [hC0, List.length_nil, cols_zero _ _ rfl rfl] at this
    simpa [PDFA.run] using this.symm
  obtain ⟨f, hf1, hf2, hf3⟩ : ∃ f : ℕ → Q × Option Q,
      (∀ i, (f i).1 = P i) ∧ (f 0).2 = none ∧ ∀ i, (f (i + 1)).2 = some q :=
    ⟨fun i => (P i, if i = 0 then none else some q), fun _ => rfl, rfl, fun i => by simp⟩
  have hedge : ∀ i, Edge D (f i) (f (i + 1)) := by
    intro i
    obtain ⟨A, hA⟩ := V1 i
    obtain ⟨Bt, hBt⟩ := V4 i
    have hlenA : (v i).length = (C i).length + A.length := by rw [← hA, List.length_append]
    have hlenBt : (C (i + 1)).length = (C i).length + Bt.length := by
      rw [← hBt, List.length_append]
    have hApos : 0 < A.length := by have := V2 i; omega
    have hAB : A.length ≤ Bt.length := by have := V3 i; omega
    have hE1 : D.run (P i) (cols Bt.length Bt Bt) = some (P (i + 1)) := by
      have := hP (i + 1)
      rw [hlenBt] at this
      nth_rewrite 1 [← hBt] at this
      nth_rewrite 1 [← hBt] at this
      rw [cols_append _ _ rfl rfl, run_append, hP i] at this
      exact this
    have hE2 : D.run (P i) (cols Bt.length A Bt) = some q := by
      have := V6 i (i + 1) (by omega)
      rw [hlenBt] at this
      nth_rewrite 1 [← hBt] at this
      rw [← hA, cols_append _ _ rfl rfl, run_append, hP i] at this
      exact this
    rw [edge_iff]
    refine ⟨A, Bt, q, hf3 i, List.ne_nil_of_length_pos hApos,
      List.ne_nil_of_length_pos (by omega), hAB, ?_, ?_, ?_, ?_⟩
    · rw [hf1, hf1]; exact hE1
    · rw [hf1]; exact hE2
    · intro h
      cases i with
      | zero => rw [hf1, hP0]
      | succ m => rw [hf3 m] at h; simp at h
    · intro q' h
      cases i with
      | zero => rw [hf2] at h; simp at h
      | succ m =>
        rw [hf3 m] at h
        obtain rfl : q = q' := by simpa using h
        have hv0 := V7 0 (m + 1) (by omega)
        have hq1 := V6 0 (m + 1) (by omega)
        have hq2 := V6 0 (m + 2) (by omega)
        rw [hlenBt] at hq2
        nth_rewrite 1 [← hBt] at hq2
        rw [cols_append_left _ hv0 rfl, run_append, hq1] at hq2
        refine ⟨by simpa using hq2, ?_⟩
        obtain ⟨t0, ht0, hrun⟩ := V5 0 (m + 1) (by omega)
        have hmax : max (v 0).length (v (m + 1)).length = (C (m + 1)).length + A.length := by
          rw [← hlenA]; apply max_eq_right
          have := V2 (m + 1)
          omega
        unfold conv at hrun
        rw [hmax] at hrun
        nth_rewrite 1 [← hA] at hrun
        rw [cols_append_left _ hv0 rfl, run_append, hq1] at hrun
        exact ⟨t0, ht0, by simpa using hrun⟩
  have hf0 : f 0 = (D.init, none) := Prod.ext (by rw [hf1, hP0]) hf2
  obtain ⟨vv, h1, h2⟩ := cycle_of_path f hedge
  rw [hf0] at h1
  exact ⟨vv, h1, h2⟩

theorem completeness {Q : Type} [Finite Q] (D : PDFA Q) (hc : InfClique D.rel) :
    HasCycle D := by
  obtain ⟨w, hw, hcl⟩ := hc
  obtain ⟨φ, B, hφ, _, hBpre, hBlen, hBw⟩ := comb w hw
  exact completeness_core D (fun i => w (φ i)) B (fun i j hij => hcl _ _ (hφ hij))
    hBpre hBlen hBw

theorem combCriterion_proof : combCriterion := by
  intro Q _ D
  refine ⟨completeness D, ?_⟩
  rintro ⟨v, h1, h2⟩
  obtain ⟨f, hf0, hf⟩ := path_of_cycle h1 h2
  exact soundness D f hf0 hf

/-! The well-foundedness test for irreflexive transitive relations -/

theorem pathWellFounded_iff (R : List Bool → List Bool → Prop) :
    PathWellFounded R ↔ ∀ g : ℕ → List Bool, ¬ ∀ n, R (g n) (g (n + 1)) := by
  unfold PathWellFounded
  rw [wellFounded_iff_isEmpty_descending_chain, isEmpty_subtype]

theorem infClique_iff_path (R : List Bool → List Bool → Prop) (hirr : RIrreflexive R)
    (htr : RTransitive R) :
    InfClique R ↔ ∃ g : ℕ → List Bool, ∀ n, R (g n) (g (n + 1)) := by
  constructor
  · rintro ⟨w, _, h⟩
    exact ⟨w, fun n => h _ _ (Nat.lt_succ_self n)⟩
  · rintro ⟨g, hg⟩
    have hlt : ∀ i k, R (g i) (g (i + k + 1)) := by
      intro i k
      induction k with
      | zero => exact hg i
      | succ k ih => exact htr _ _ _ ih (hg _)
    have hall : ∀ i j, i < j → R (g i) (g j) := by
      intro i j hij
      obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_lt hij
      exact hlt i k
    refine ⟨g, ?_, hall⟩
    intro i j hij
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · have := hall i j h
      rw [← hij] at this
      exact hirr _ this
    · have := hall j i h
      rw [hij] at this
      exact hirr _ this

theorem wellFoundedTest_proof : wellFoundedTest := by
  intro Q _ D hirr htr
  rw [pathWellFounded_iff, ← combCriterion_proof Q D, infClique_iff_path _ hirr htr]
  constructor
  · rintro h ⟨g, hg⟩
    exact h g hg
  · intro h g hg
    exact h ⟨g, hg⟩

/-! The two guards are separated by explicit automata -/

theorem conv_length (x y : List Bool) : (conv x y).length = max x.length y.length := by
  unfold conv cols
  rw [List.length_zip, pad_length_le (le_max_left _ _), pad_length_le (le_max_right _ _)]
  simp

theorem conv_eq_nil {x y : List Bool} (h : conv x y = []) : x = [] ∧ y = [] := by
  have := conv_length x y
  rw [h] at this
  simp at this
  exact ⟨List.length_eq_zero_iff.1 (by omega), List.length_eq_zero_iff.1 (by omega)⟩

theorem conv_cons_cons (a b : Bool) (x y : List Bool) :
    conv (a :: x) (b :: y) = (some a, some b) :: conv x y := by
  unfold conv cols
  simp only [List.length_cons, pad]
  rw [show max (x.length + 1) (y.length + 1) = max x.length y.length + 1 by omega]
  simp [List.zip_cons_cons, Nat.add_sub_add_right]

theorem conv_nil_cons (b : Bool) (y : List Bool) :
    conv [] (b :: y) = (none, some b) :: conv [] y := by
  unfold conv cols
  simp only [List.length_cons, List.length_nil, pad]
  rw [show max 0 (y.length + 1) = max 0 y.length + 1 by omega]
  simp [List.replicate_succ]

theorem conv_cons_nil (a : Bool) (x : List Bool) :
    conv (a :: x) [] = (some a, none) :: conv x [] := by
  unfold conv cols
  simp only [List.length_cons, List.length_nil, pad]
  rw [show max (x.length + 1) 0 = max x.length 0 + 1 by omega]
  simp [List.replicate_succ]

/-- The relation `{([a], [b]) | a ≠ b}`: one column of two different bits. -/
def step1 : Bool → Sym → Option Bool
  | false, (some a, some b) => if a = b then none else some true
  | _, _ => none

def D1 : PDFA Bool := ⟨false, {true}, step1⟩

theorem rel1_iff (x y : List Bool) :
    D1.rel x y ↔ ∃ a b : Bool, a ≠ b ∧ x = [a] ∧ y = [b] := by
  constructor
  · rintro ⟨t, ht, hrun⟩
    have hrun' : D1.run false (conv x y) = some t := hrun
    rcases x with _ | ⟨a, x⟩ <;> rcases y with _ | ⟨b, y⟩
    · simp [conv, cols, pad, PDFA.run, D1] at hrun'
      simp [D1] at ht
      simp_all
    · rw [conv_nil_cons] at hrun'
      simp [PDFA.run, D1, step1] at hrun'
    · rw [conv_cons_nil] at hrun'
      simp [PDFA.run, D1, step1] at hrun'
    · rw [conv_cons_cons] at hrun'
      cases hab : decide (a = b) with
      | true => simp [PDFA.run, D1, step1] at hrun'; simp_all
      | false =>
        have hne : a ≠ b := by simpa using hab
        refine ⟨a, b, hne, ?_, ?_⟩
        all_goals
          have h0 : D1.run true (conv x y) = some t := by
            simpa [PDFA.run, D1, step1, hne] using hrun'
          cases hc : conv x y with
          | nil =>
            obtain ⟨hx, hy⟩ := conv_eq_nil hc
            simp [hx, hy]
          | cons c z => rw [hc] at h0; simp [PDFA.run, D1, step1] at h0
  · rintro ⟨a, b, hab, rfl, rfl⟩
    refine ⟨true, by simp [D1], ?_⟩
    show D1.run false (conv [a] [b]) = some true
    rw [conv_cons_cons]
    cases a <;> cases b <;> simp_all [conv, cols, pad, PDFA.run, D1, step1]

/-- The singleton relation `{([1], [1])}`. -/
def step2 : Bool → Sym → Option Bool
  | false, (some true, some true) => some true
  | _, _ => none

def D2 : PDFA Bool := ⟨false, {true}, step2⟩

theorem rel2_iff (x y : List Bool) : D2.rel x y ↔ x = [true] ∧ y = [true] := by
  constructor
  · rintro ⟨t, ht, hrun⟩
    have hrun' : D2.run false (conv x y) = some t := hrun
    rcases x with _ | ⟨a, x⟩ <;> rcases y with _ | ⟨b, y⟩
    · simp [conv, cols, pad, PDFA.run, D2] at hrun'
      simp [D2] at ht
      simp_all
    · rw [conv_nil_cons] at hrun'
      simp [PDFA.run, D2, step2] at hrun'
    · rw [conv_cons_nil] at hrun'
      simp [PDFA.run, D2, step2] at hrun'
    · rw [conv_cons_cons] at hrun'
      cases a <;> cases b <;> simp [PDFA.run, D2, step2] at hrun'
      cases hc : conv x y with
      | nil =>
        obtain ⟨hx, hy⟩ := conv_eq_nil hc
        simp [hx, hy]
      | cons c z => rw [hc] at hrun'; simp [PDFA.run, step2] at hrun'
  · rintro ⟨rfl, rfl⟩
    exact ⟨true, by simp [D2], by simp [conv, cols, pad, PDFA.run, D2, step2]⟩

theorem guardsRequired_proof : guardsRequired := by
  constructor
  · refine ⟨Bool, inferInstance, D1, ?_, ?_, ?_, ?_⟩
    · intro x hx
      obtain ⟨a, b, hab, h1, h2⟩ := (rel1_iff x x).1 hx
      rw [h1] at h2
      exact hab (List.singleton_inj.1 h2)
    · intro htr
      have := htr [false] [true] [false] ((rel1_iff _ _).2 ⟨false, true, by simp, rfl, rfl⟩)
        ((rel1_iff _ _).2 ⟨true, false, by simp, rfl, rfl⟩)
      obtain ⟨a, b, hab, h1, h2⟩ := (rel1_iff _ _).1 this
      simp_all
    · rw [pathWellFounded_iff]
      intro h
      refine h (fun n => [decide (n % 2 = 0)]) fun n => (rel1_iff _ _).2
        ⟨_, _, ?_, rfl, rfl⟩
      rcases Nat.mod_two_eq_zero_or_one n with h | h <;> simp [h, Nat.add_mod]
    · intro hcyc
      obtain ⟨w, _, hcl⟩ := (combCriterion_proof Bool D1).2 hcyc
      obtain ⟨a, b, hab, h1, h2⟩ := (rel1_iff _ _).1 (hcl 0 1 (by omega))
      obtain ⟨a', c, hac, h3, h4⟩ := (rel1_iff _ _).1 (hcl 0 2 (by omega))
      obtain ⟨b', c', hbc, h5, h6⟩ := (rel1_iff _ _).1 (hcl 1 2 (by omega))
      rw [h1] at h3
      rw [h2] at h5
      rw [h4] at h6
      simp only [List.singleton_inj] at h3 h5 h6
      subst h3 h5 h6
      cases a <;> cases b <;> cases c <;> simp_all
  · refine ⟨Bool, inferInstance, D2, ?_, ?_, ?_, ?_⟩
    · intro x y z hxy hyz
      exact (rel2_iff _ _).2 ⟨((rel2_iff _ _).1 hxy).1, ((rel2_iff _ _).1 hyz).2⟩
    · intro hirr
      exact hirr [true] ((rel2_iff _ _).2 ⟨rfl, rfl⟩)
    · rw [pathWellFounded_iff]
      intro h
      exact h (fun _ => [true]) fun _ => (rel2_iff _ _).2 ⟨rfl, rfl⟩
    · intro hcyc
      obtain ⟨w, hw, hcl⟩ := (combCriterion_proof Bool D2).2 hcyc
      have h1 := ((rel2_iff _ _).1 (hcl 0 1 (by omega)))
      exact absurd (hw (h1.1.trans h1.2.symm)) (by omega)

/-- The claim: the infinite-clique criterion, its well-foundedness form, and
the necessity of both guards. -/
theorem claim : statement :=
  ⟨combCriterion_proof, wellFoundedTest_proof, guardsRequired_proof⟩

end Collatz.L5451
