/-
Collatz/ModelsComputation/L5984_LowBooleanRankCounterObstruction/Proof.lean -- proof of claim L5984.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof, whose sections this module follows, with
the expected-rate step over random fair words replaced by averages over
all words and the counting bound that most words are fair).

Proof route:

* Generic sparse steps (`Spec`, `hstep`, `gstep`, `run`, `grun`): rows
  are monotone and topical, weights move a run by `B` per letter
  (`run_zero_dist`), zero-weight runs have superlevel sets given by the
  Boolean maps (`lev_run_zero`), and the section 1 floor comparison is
  `sec1`.
* Digit systems (`Sys`): Boolean products `Fw`, decoupled runs `drun`
  whose upper rows keep upper arguments and lower rows lower ones,
  locality (`drun_le_of`), the one-step comparisons of full and
  decoupled steps (`dstep_le_full`, `full_le_dstep`, `full_le_max`,
  `min_le_full`) and the superlevel sets of decoupled runs
  (`brun_dspecs`).
* Scalar rates (sections 1 and 4): sliding blocks (`slide`,
  `sum_win_eq`, `upper_fair`, `lower_fair`) bound a subadditive and a
  superadditive envelope on fair words by averages over all words of
  one length; if their gap is small on long fair words, then, since
  most words are fair (L5348's `random_fair`), the averages close up and
  give one rate (`srl`), uniformly on substrings (`use_of_rate`).
* Occurrences: fair words contain `u` near both ends (`ends_short`)
  and before every long prefix end (`occ_ev`); relative fairness gives
  additive fairness (`af_of_fair`).
* The one-rate case (`one_rate`): a small unfloored spread on fair
  words gives one rate `γ`, and section 1 gives the floored rate
  `max(γ, 0)`. Rank two (section 2, `rank_two`) is such a case by the
  two-level lemma `two_level` with `A = ∅`.
* Rank three without a rank-two word (section 3): the phases `Cs`
  reachable from `A` are proper and synchronized by `u` (`phase_proper`,
  `phase_sync`); each group of the decoupled run is constant after `u`
  up to the weights (`dgroup_const`), so the envelopes over all phases
  (`envP`, `envM`) have small gap (`dgap`) and each group has a rate
  (`group_rate`, section 4).
* Ordered rates (section 5, `ordered_bound`, `ordered_rate`): the
  readout has rate `max(λ_hi, 0)` or `max(λ_lo, 0)` according to the
  final phase, read by the phase automaton. Reversed rates (section 6,
  `reversed_bound`, `reversed_rate`): after the last time the groups
  are not separated by `2B` the run is decoupled, so the spread stays
  small and `one_rate` applies. `main_rate` makes the case split.
* Transport (`clSys`, `counter_eq`, `card_image_eq`): the counter on
  the closure is the floored run along the binary tail, and the
  Boolean products on the closure have the same image size.
* `weak_fail` is the general exclusion: for every counter of the
  format (no rank hypothesis), monotonicity, nonnegativity and the
  upper translation inequality on L5347's expanding segment (`chain3`,
  `Collatz.L5347.segment`) give `W(n) < W(C(n))` at some `n ≥ 3`.
* `claim`: `main_rate` on the closure gives the rate, transported to
  `IsFair` tails; `weak_fail` gives the failing edge.
-/
import Collatz.ModelsComputation.L5984_LowBooleanRankCounterObstruction.Statement
import Collatz.ModelsComputation.L5347_CompleteFlooredCounterObstruction.Proof
import Collatz.ModelsComputation.L5348_ClosedEndpointSupport.Proof

namespace Collatz.L5984

open Collatz.L5347 (RowOp)

/-! ## Generic sparse steps -/

section Generic

variable {ι : Type}

/-- One sparse step on coordinates `ι`: row operations, nonempty
supports and weights. -/
structure Spec (ι : Type) where
  op : ι → RowOp
  S : ι → Finset ι
  hS : ∀ i, (S i).Nonempty
  w : ι → ι → ℝ

/-- The minimum or maximum of `v` over a nonempty support. -/
noncomputable def rowV (o : RowOp) (S : Finset ι) (hS : S.Nonempty) (v : ι → ℝ) : ℝ :=
  match o with
  | .min => S.inf' hS v
  | .max => S.sup' hS v

/-- The unfloored step `H`. -/
noncomputable def hstep (s : Spec ι) (x : ι → ℝ) : ι → ℝ :=
  fun i => rowV (s.op i) (s.S i) (s.hS i) fun j => x j + s.w i j

/-- The floored step `G = max(0, H)`. -/
noncomputable def gstep (s : Spec ι) (x : ι → ℝ) : ι → ℝ :=
  fun i => max 0 (hstep s x i)

/-- The unfloored run along a list of steps. -/
noncomputable def run (l : List (Spec ι)) (x : ι → ℝ) : ι → ℝ :=
  l.foldl (fun x s => hstep s x) x

/-- The floored run along a list of steps. -/
noncomputable def grun (l : List (Spec ι)) (x : ι → ℝ) : ι → ℝ :=
  l.foldl (fun x s => gstep s x) x

/-- The same step with zero weights. -/
def Spec.zero (s : Spec ι) : Spec ι :=
  ⟨s.op, s.S, s.hS, fun _ _ => 0⟩

/-- All weights of a step are bounded by `B`. -/
def Spec.Bdd (B : ℝ) (s : Spec ι) : Prop :=
  ∀ i j, |s.w i j| ≤ B

lemma rowV_mono (o : RowOp) (S : Finset ι) (hS : S.Nonempty) {u v : ι → ℝ}
    (h : ∀ j ∈ S, u j ≤ v j) : rowV o S hS u ≤ rowV o S hS v := by
  cases o with
  | min => exact Finset.le_inf' hS _ fun j hj => (Finset.inf'_le _ hj).trans (h j hj)
  | max => exact Finset.sup'_le hS _ fun j hj => (h j hj).trans (Finset.le_sup' _ hj)

lemma rowV_mem (o : RowOp) (S : Finset ι) (hS : S.Nonempty) (v : ι → ℝ) :
    ∃ j ∈ S, rowV o S hS v = v j := by
  cases o with
  | min => exact Finset.exists_mem_eq_inf' hS v
  | max => exact Finset.exists_mem_eq_sup' hS v

lemma rowV_le (o : RowOp) (S : Finset ι) (hS : S.Nonempty) (v : ι → ℝ) {M : ℝ}
    (h : ∀ j ∈ S, v j ≤ M) : rowV o S hS v ≤ M := by
  obtain ⟨j, hj, e⟩ := rowV_mem o S hS v
  rw [e]; exact h j hj

lemma le_rowV (o : RowOp) (S : Finset ι) (hS : S.Nonempty) (v : ι → ℝ) {m : ℝ}
    (h : ∀ j ∈ S, m ≤ v j) : m ≤ rowV o S hS v := by
  obtain ⟨j, hj, e⟩ := rowV_mem o S hS v
  rw [e]; exact h j hj

lemma rowV_add (o : RowOp) (S : Finset ι) (hS : S.Nonempty) (v : ι → ℝ) (c : ℝ) :
    rowV o S hS (fun j => v j + c) = rowV o S hS v + c := by
  cases o with
  | min =>
    show S.inf' hS (fun j => v j + c) = S.inf' hS v + c
    apply le_antisymm
    · obtain ⟨j, hj, e⟩ := Finset.exists_mem_eq_inf' hS v
      rw [e]; exact Finset.inf'_le _ hj
    · exact Finset.le_inf' hS _ fun j hj => by linarith [Finset.inf'_le v hj]
  | max =>
    show S.sup' hS (fun j => v j + c) = S.sup' hS v + c
    apply le_antisymm
    · exact Finset.sup'_le hS _ fun j hj => by linarith [Finset.le_sup' v hj]
    · obtain ⟨j, hj, e⟩ := Finset.exists_mem_eq_sup' hS v
      rw [e]; exact Finset.le_sup' (fun j => v j + c) hj

/-- Row-wise monotonicity of a step. -/
lemma hstep_le_of (s : Spec ι) {x y : ι → ℝ} (i : ι) (h : ∀ j ∈ s.S i, x j ≤ y j) :
    hstep s x i ≤ hstep s y i :=
  rowV_mono _ _ _ fun j hj => by linarith [h j hj]

lemma hstep_mono (s : Spec ι) {x y : ι → ℝ} (h : ∀ j, x j ≤ y j) (i : ι) :
    hstep s x i ≤ hstep s y i :=
  hstep_le_of s i fun j _ => h j

lemma hstep_add (s : Spec ι) (x : ι → ℝ) (c : ℝ) (i : ι) :
    hstep s (fun j => x j + c) i = hstep s x i + c := by
  unfold hstep
  rw [← rowV_add]
  congr 1; funext j; ring

lemma hstep_le_add (s : Spec ι) {x y : ι → ℝ} {c : ℝ} (h : ∀ j, x j ≤ y j + c) (i : ι) :
    hstep s x i ≤ hstep s y i + c := by
  rw [← hstep_add]; exact hstep_mono s h i

lemma gstep_mono (s : Spec ι) {x y : ι → ℝ} (h : ∀ j, x j ≤ y j) (i : ι) :
    gstep s x i ≤ gstep s y i :=
  max_le_max le_rfl (hstep_mono s h i)

lemma gstep_le_add (s : Spec ι) {x y : ι → ℝ} {c : ℝ} (hc : 0 ≤ c) (h : ∀ j, x j ≤ y j + c)
    (i : ι) : gstep s x i ≤ gstep s y i + c := by
  have := hstep_le_add s h i
  unfold gstep
  exact max_le (by linarith [le_max_left 0 (hstep s y i)])
    (by linarith [le_max_right 0 (hstep s y i)])

/-- A step moves values by at most the weight bound. -/
lemma hstep_le_of_le (s : Spec ι) {B : ℝ} (hB : s.Bdd B) {x : ι → ℝ} (i : ι) {M : ℝ}
    (h : ∀ j ∈ s.S i, x j ≤ M) : hstep s x i ≤ M + B :=
  rowV_le _ _ _ _ fun j hj => by linarith [h j hj, (abs_le.mp (hB i j)).2]

lemma le_hstep_of_le (s : Spec ι) {B : ℝ} (hB : s.Bdd B) {x : ι → ℝ} (i : ι) {m : ℝ}
    (h : ∀ j ∈ s.S i, m ≤ x j) : m - B ≤ hstep s x i :=
  le_rowV _ _ _ _ fun j hj => by linarith [h j hj, (abs_le.mp (hB i j)).1]

lemma hstep_zero_dist (s : Spec ι) {B : ℝ} (hB : s.Bdd B) (x : ι → ℝ) (i : ι) :
    |hstep s x i - hstep s.zero x i| ≤ B := by
  have h1 : hstep s x i ≤ hstep s.zero x i + B := by
    unfold hstep Spec.zero
    rw [← rowV_add]
    exact rowV_mono _ _ _ fun j _ => by simp only [add_zero]; linarith [(abs_le.mp (hB i j)).2]
  have h2 : hstep s.zero x i - B ≤ hstep s x i := by
    have : hstep s.zero x i + -B ≤ hstep s x i := by
      unfold hstep Spec.zero
      rw [← rowV_add]
      exact rowV_mono _ _ _ fun j _ => by simp only [add_zero]; linarith [(abs_le.mp (hB i j)).1]
    linarith
  rw [abs_le]; constructor <;> linarith

/-! ### Runs -/

lemma run_nil (x : ι → ℝ) : run ([] : List (Spec ι)) x = x := rfl

lemma run_cons (s : Spec ι) (l : List (Spec ι)) (x : ι → ℝ) :
    run (s :: l) x = run l (hstep s x) := rfl

lemma run_append (l1 l2 : List (Spec ι)) (x : ι → ℝ) :
    run (l1 ++ l2) x = run l2 (run l1 x) := by
  unfold run; rw [List.foldl_append]

lemma grun_cons (s : Spec ι) (l : List (Spec ι)) (x : ι → ℝ) :
    grun (s :: l) x = grun l (gstep s x) := rfl

lemma grun_append (l1 l2 : List (Spec ι)) (x : ι → ℝ) :
    grun (l1 ++ l2) x = grun l2 (grun l1 x) := by
  unfold grun; rw [List.foldl_append]

lemma run_mono (l : List (Spec ι)) {x y : ι → ℝ} (h : ∀ j, x j ≤ y j) (i : ι) :
    run l x i ≤ run l y i := by
  induction l generalizing x y with
  | nil => exact h i
  | cons s l ih => exact ih (hstep_mono s h)

lemma run_add (l : List (Spec ι)) (x : ι → ℝ) (c : ℝ) (i : ι) :
    run l (fun j => x j + c) i = run l x i + c := by
  induction l generalizing x with
  | nil => rfl
  | cons s l ih =>
    rw [run_cons, run_cons, ← ih]
    congr 1; funext j; exact hstep_add s x c j

lemma run_le_add (l : List (Spec ι)) {x y : ι → ℝ} {c : ℝ} (h : ∀ j, x j ≤ y j + c) (i : ι) :
    run l x i ≤ run l y i + c := by
  rw [← run_add]; exact run_mono l h i

lemma run_dist (l : List (Spec ι)) {x y : ι → ℝ} {c : ℝ} (h : ∀ j, |x j - y j| ≤ c) (i : ι) :
    |run l x i - run l y i| ≤ c := by
  have h1 := run_le_add l (x := x) (y := y) (c := c) (fun j => by linarith [(abs_le.mp (h j)).2]) i
  have h2 := run_le_add l (x := y) (y := x) (c := c) (fun j => by linarith [(abs_le.mp (h j)).1]) i
  rw [abs_le]; constructor <;> linarith

lemma grun_mono (l : List (Spec ι)) {x y : ι → ℝ} (h : ∀ j, x j ≤ y j) (i : ι) :
    grun l x i ≤ grun l y i := by
  induction l generalizing x y with
  | nil => exact h i
  | cons s l ih => exact ih (gstep_mono s h)

lemma grun_nonneg (l : List (Spec ι)) {x : ι → ℝ} (h : ∀ j, 0 ≤ x j) (i : ι) :
    0 ≤ grun l x i := by
  induction l generalizing x with
  | nil => exact h i
  | cons s l ih => exact ih fun j => le_max_left _ _

lemma run_le_grun (l : List (Spec ι)) (x : ι → ℝ) (i : ι) : run l x i ≤ grun l x i := by
  induction l generalizing x with
  | nil => exact le_rfl
  | cons s l ih =>
    rw [run_cons, grun_cons]
    exact (run_mono l (fun j => le_max_right 0 (hstep s x j)) i).trans (ih _)

lemma grun_le_add (l : List (Spec ι)) {x y : ι → ℝ} {c : ℝ} (hc : 0 ≤ c)
    (h : ∀ j, x j ≤ y j + c) (i : ι) : grun l x i ≤ grun l y i + c := by
  induction l generalizing x y with
  | nil => exact h i
  | cons s l ih => exact ih (gstep_le_add s hc h)

/-- All steps of a list have weights bounded by `B`. -/
def LBdd (B : ℝ) (l : List (Spec ι)) : Prop :=
  ∀ s ∈ l, s.Bdd B

lemma run_le_of_le (l : List (Spec ι)) {B : ℝ} (hB : LBdd B l) {x : ι → ℝ} {M : ℝ}
    (h : ∀ j, x j ≤ M) (i : ι) : run l x i ≤ M + B * l.length := by
  induction l generalizing x M with
  | nil =>
    simp only [List.length_nil, Nat.cast_zero, mul_zero, add_zero]; exact h i
  | cons s l ih =>
    rw [run_cons]
    have := ih (fun t ht => hB t (List.mem_cons_of_mem _ ht))
      (fun j => hstep_le_of_le s (hB s List.mem_cons_self) j fun k _ => h k) (M := M + B)
    simp only [List.length_cons, Nat.cast_add, Nat.cast_one] at this ⊢
    linarith

lemma le_run_of_le (l : List (Spec ι)) {B : ℝ} (hB : LBdd B l) {x : ι → ℝ} {m : ℝ}
    (h : ∀ j, m ≤ x j) (i : ι) : m - B * l.length ≤ run l x i := by
  induction l generalizing x m with
  | nil =>
    simp only [List.length_nil, Nat.cast_zero, mul_zero, sub_zero]; exact h i
  | cons s l ih =>
    rw [run_cons]
    have := ih (fun t ht => hB t (List.mem_cons_of_mem _ ht))
      (fun j => le_hstep_of_le s (hB s List.mem_cons_self) j fun k _ => h k) (m := m - B)
    simp only [List.length_cons, Nat.cast_add, Nat.cast_one] at this ⊢
    linarith

lemma abs_run_zero (l : List (Spec ι)) {B : ℝ} (hB : LBdd B l) (i : ι) :
    |run l (fun _ => 0) i| ≤ B * l.length := by
  have h1 := run_le_of_le l hB (x := fun _ => (0 : ℝ)) (M := 0) (fun _ => le_rfl) i
  have h2 := le_run_of_le l hB (x := fun _ => (0 : ℝ)) (m := 0) (fun _ => le_rfl) i
  rw [abs_le]; constructor <;> linarith

/-- A weighted run stays within `B` per step of the zero-weight run. -/
lemma run_zero_dist (l : List (Spec ι)) {B : ℝ} (hB : LBdd B l) (x : ι → ℝ) (i : ι) :
    |run l x i - run (l.map Spec.zero) x i| ≤ B * l.length := by
  induction l generalizing x with
  | nil => simp [run_nil]
  | cons s l ih =>
    rw [List.map_cons, run_cons, run_cons]
    have h1 := ih (fun t ht => hB t (List.mem_cons_of_mem _ ht)) (hstep s x)
    have h2 := run_dist (l.map Spec.zero) (x := hstep s x) (y := hstep s.zero x)
      (hstep_zero_dist s (hB s List.mem_cons_self) x) i
    have := abs_sub_le (run l (hstep s x) i) (run (l.map Spec.zero) (hstep s x) i)
      (run (l.map Spec.zero) (hstep s.zero x) i)
    simp only [List.length_cons, Nat.cast_add, Nat.cast_one]
    linarith

/-! ### Superlevel sets of zero-weight runs -/

variable [Fintype ι] [DecidableEq ι]

/-- The Boolean row test. -/
def btest (o : RowOp) (S X : Finset ι) : Prop :=
  match o with
  | .min => S ⊆ X
  | .max => (S ∩ X).Nonempty

open Classical in
/-- The Boolean map of a step. -/
noncomputable def bstep (s : Spec ι) (X : Finset ι) : Finset ι :=
  Finset.univ.filter fun i => btest (s.op i) (s.S i) X

/-- The Boolean map of a list of steps. -/
noncomputable def brun (l : List (Spec ι)) (X : Finset ι) : Finset ι :=
  l.foldl (fun X s => bstep s X) X

open Classical in
/-- The strict superlevel set `{j : t < x j}`. -/
noncomputable def lev (x : ι → ℝ) (t : ℝ) : Finset ι :=
  Finset.univ.filter fun j => t < x j

omit [DecidableEq ι] in
lemma mem_lev {x : ι → ℝ} {t : ℝ} {j : ι} : j ∈ lev x t ↔ t < x j := by
  classical
  simp [lev]

lemma mem_bstep {s : Spec ι} {X : Finset ι} {i : ι} :
    i ∈ bstep s X ↔ btest (s.op i) (s.S i) X := by
  classical
  simp [bstep]

lemma lev_hstep_zero (s : Spec ι) (x : ι → ℝ) (t : ℝ) :
    lev (hstep s.zero x) t = bstep s (lev x t) := by
  ext i
  rw [mem_lev, mem_bstep]
  unfold hstep Spec.zero rowV btest
  dsimp only
  cases s.op i with
  | min =>
    simp only [add_zero]
    rw [Finset.lt_inf'_iff]
    constructor
    · intro h j hj; exact mem_lev.mpr (h j hj)
    · intro h j hj; exact mem_lev.mp (h hj)
  | max =>
    simp only [add_zero]
    rw [Finset.lt_sup'_iff]
    constructor
    · rintro ⟨j, hj, h⟩; exact ⟨j, Finset.mem_inter.mpr ⟨hj, mem_lev.mpr h⟩⟩
    · rintro ⟨j, hj⟩
      rw [Finset.mem_inter] at hj
      exact ⟨j, hj.1, mem_lev.mp hj.2⟩

lemma lev_run_zero (l : List (Spec ι)) (x : ι → ℝ) (t : ℝ) :
    lev (run (l.map Spec.zero) x) t = brun l (lev x t) := by
  induction l generalizing x with
  | nil => rfl
  | cons s l ih =>
    rw [List.map_cons, run_cons, ih]
    unfold brun
    rw [List.foldl_cons, lev_hstep_zero]

lemma brun_append (l1 l2 : List (Spec ι)) (X : Finset ι) :
    brun (l1 ++ l2) X = brun l2 (brun l1 X) := by
  unfold brun; rw [List.foldl_append]

lemma bstep_mono (s : Spec ι) {X Y : Finset ι} (h : X ⊆ Y) : bstep s X ⊆ bstep s Y := by
  intro i hi
  rw [mem_bstep] at hi ⊢
  unfold btest at hi ⊢
  generalize s.op i = o at hi ⊢
  cases o with
  | min => exact hi.trans h
  | max => exact hi.mono (Finset.inter_subset_inter_left h)

lemma brun_mono (l : List (Spec ι)) {X Y : Finset ι} (h : X ⊆ Y) : brun l X ⊆ brun l Y := by
  induction l generalizing X Y with
  | nil => exact h
  | cons s l ih => exact ih (bstep_mono s h)

lemma bstep_empty (s : Spec ι) : bstep s ∅ = ∅ := by
  ext i
  rw [mem_bstep]
  unfold btest
  simp only [Finset.notMem_empty, iff_false]
  cases s.op i with
  | min =>
    intro h
    obtain ⟨j, hj⟩ := s.hS i
    exact Finset.notMem_empty j (h hj)
  | max => simp

lemma bstep_univ (s : Spec ι) : bstep s Finset.univ = Finset.univ := by
  ext i
  rw [mem_bstep]
  unfold btest
  simp only [Finset.mem_univ, iff_true]
  cases s.op i with
  | min => exact Finset.subset_univ _
  | max => simpa using s.hS i

lemma brun_empty (l : List (Spec ι)) : brun l ∅ = ∅ := by
  induction l with
  | nil => rfl
  | cons s l ih => unfold brun; rw [List.foldl_cons, bstep_empty]; exact ih

lemma brun_univ (l : List (Spec ι)) : brun l Finset.univ = Finset.univ := by
  induction l with
  | nil => rfl
  | cons s l ih => unfold brun; rw [List.foldl_cons, bstep_univ]; exact ih

/-- A vector whose superlevel sets meet a group `G` in `∅` or `G` is
constant on `G`. -/
lemma const_of_lev {x : ι → ℝ} {G : Finset ι}
    (h : ∀ t, lev x t ∩ G = ∅ ∨ lev x t ∩ G = G) {i j : ι} (hi : i ∈ G) (hj : j ∈ G) :
    x i = x j := by
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · rcases h (x i) with h1 | h1
    · have : j ∈ lev x (x i) ∩ G := Finset.mem_inter.mpr ⟨mem_lev.mpr hlt, hj⟩
      rw [h1] at this; exact Finset.notMem_empty j this
    · have : i ∈ lev x (x i) ∩ G := by rw [h1]; exact hi
      exact lt_irrefl _ (mem_lev.mp (Finset.mem_inter.mp this).1)
  · rcases h (x j) with h1 | h1
    · have : i ∈ lev x (x j) ∩ G := Finset.mem_inter.mpr ⟨mem_lev.mpr hlt, hi⟩
      rw [h1] at this; exact Finset.notMem_empty i this
    · have : j ∈ lev x (x j) ∩ G := by rw [h1]; exact hj
      exact lt_irrefl _ (mem_lev.mp (Finset.mem_inter.mp this).1)

omit [DecidableEq ι] in
/-- A vector whose superlevel sets are `∅`, `T` or everything is at
least as large on `T` as off it. -/
lemma order_of_lev {x : ι → ℝ} {T : Finset ι}
    (h : ∀ t, lev x t = ∅ ∨ lev x t = T ∨ lev x t = Finset.univ) {i j : ι} (_hi : i ∈ T)
    (hj : j ∉ T) : x j ≤ x i := by
  by_contra hlt
  push Not at hlt
  rcases h (x i) with h1 | h1 | h1
  · have : j ∈ lev x (x i) := mem_lev.mpr hlt
    rw [h1] at this; exact Finset.notMem_empty j this
  · have : j ∈ lev x (x i) := mem_lev.mpr hlt
    rw [h1] at this; exact hj this
  · have : i ∈ lev x (x i) := by rw [h1]; exact Finset.mem_univ i
    exact lt_irrefl _ (mem_lev.mp this)

/-! ### The floor comparison (section 1) -/

omit [Fintype ι] [DecidableEq ι] in
/-- Section 1: an unfloored run whose prefixes stay above `-(a k + c)`
dominates the floored run up to `a |l| + c`. -/
lemma sec1 (l : List (Spec ι)) {a : ℝ} (ha : 0 ≤ a) :
    ∀ (x y : ι → ℝ) (c : ℝ), (∀ j, x j ≤ y j + c) →
      (∀ k ≤ l.length, ∀ i, 0 ≤ run (l.take k) y i + a * k + c) →
        ∀ i, grun l x i ≤ run l y i + a * l.length + c := by
  induction l with
  | nil =>
    intro x y c hxy _ i
    simp only [List.length_nil, Nat.cast_zero, mul_zero, add_zero]; exact hxy i
  | cons s l ih =>
    intro x y c hxy hpos i
    rw [grun_cons, run_cons]
    have h1 : ∀ j, gstep s x j ≤ hstep s y j + (c + a) := by
      intro j
      have hp := hpos 1 (by simp) j
      simp only [List.take_succ_cons, List.take_zero, Nat.cast_one, mul_one] at hp
      rw [run_cons, run_nil] at hp
      have := hstep_le_add s hxy j
      unfold gstep
      exact max_le (by linarith) (by linarith)
    have h2 : ∀ k ≤ l.length, ∀ j, 0 ≤ run (l.take k) (hstep s y) j + a * k + (c + a) := by
      intro k hk j
      have hp := hpos (k + 1) (by simp; omega) j
      rw [List.take_succ_cons, run_cons] at hp
      push_cast at hp
      linarith
    have := ih (gstep s x) (hstep s y) (c + a) h1 h2 i
    simp only [List.length_cons, Nat.cast_add, Nat.cast_one]
    linarith

end Generic

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5347 (RowOp)

/-! ## Digit systems, Boolean products and decoupled runs -/

section Sys

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- A pair of digit maps on coordinates `ι`. -/
structure Sys (ι : Type) where
  op : Bool → ι → RowOp
  S : Bool → ι → Finset ι
  hS : ∀ b i, (S b i).Nonempty
  w : Bool → ι → ι → ℝ

/-- The step of digit `b`. -/
def Sys.spec (Y : Sys ι) (b : Bool) : Spec ι :=
  ⟨Y.op b, Y.S b, Y.hS b, Y.w b⟩

/-- The steps read along a word. -/
def Sys.specs (Y : Sys ι) (v : List Bool) : List (Spec ι) :=
  v.map Y.spec

/-- The Boolean map `F_b`. -/
noncomputable def Sys.F (Y : Sys ι) (b : Bool) (X : Finset ι) : Finset ι :=
  bstep (Y.spec b) X

/-- The Boolean product `F_v`, letters applied from left to right. -/
noncomputable def Sys.Fw (Y : Sys ι) (v : List Bool) (X : Finset ι) : Finset ι :=
  v.foldl (fun X b => Y.F b X) X

/-- All weights are bounded by `B`. -/
def Sys.Bdd (Y : Sys ι) (B : ℝ) : Prop :=
  ∀ b i j, |Y.w b i j| ≤ B

variable (Y : Sys ι)

omit [Fintype ι] [DecidableEq ι] in
lemma Sys.specs_append (v1 v2 : List Bool) : Y.specs (v1 ++ v2) = Y.specs v1 ++ Y.specs v2 :=
  List.map_append

omit [Fintype ι] [DecidableEq ι] in
@[simp] lemma Sys.length_specs (v : List Bool) : (Y.specs v).length = v.length :=
  List.length_map _

lemma Sys.Fw_nil (X : Finset ι) : Y.Fw [] X = X := rfl

lemma Sys.Fw_cons (b : Bool) (v : List Bool) (X : Finset ι) :
    Y.Fw (b :: v) X = Y.Fw v (Y.F b X) := rfl

lemma Sys.Fw_append (v1 v2 : List Bool) (X : Finset ι) :
    Y.Fw (v1 ++ v2) X = Y.Fw v2 (Y.Fw v1 X) := by
  unfold Sys.Fw; rw [List.foldl_append]

lemma Sys.Fw_eq_brun (v : List Bool) (X : Finset ι) : Y.Fw v X = brun (Y.specs v) X := by
  unfold Sys.Fw brun Sys.specs Sys.F
  rw [List.foldl_map]

lemma Sys.Fw_mono (v : List Bool) {X X' : Finset ι} (h : X ⊆ X') : Y.Fw v X ⊆ Y.Fw v X' := by
  rw [Y.Fw_eq_brun, Y.Fw_eq_brun]; exact brun_mono _ h

lemma Sys.Fw_empty (v : List Bool) : Y.Fw v ∅ = ∅ := by
  rw [Y.Fw_eq_brun]; exact brun_empty _

lemma Sys.Fw_univ (v : List Bool) : Y.Fw v Finset.univ = Finset.univ := by
  rw [Y.Fw_eq_brun]; exact brun_univ _

omit [Fintype ι] [DecidableEq ι] in
lemma Sys.lbdd_specs {B : ℝ} (hB : Y.Bdd B) (v : List Bool) : LBdd B (Y.specs v) := by
  intro s hs
  obtain ⟨b, _, rfl⟩ := List.mem_map.mp hs
  exact fun i j => hB b i j

omit [Fintype ι] [DecidableEq ι] in
lemma Sys.run_specs_append (v1 v2 : List Bool) (x : ι → ℝ) :
    run (Y.specs (v1 ++ v2)) x = run (Y.specs v2) (run (Y.specs v1) x) := by
  rw [Y.specs_append, run_append]

omit [Fintype ι] [DecidableEq ι] in
lemma Sys.grun_specs_append (v1 v2 : List Bool) (x : ι → ℝ) :
    grun (Y.specs (v1 ++ v2)) x = grun (Y.specs v2) (grun (Y.specs v1) x) := by
  rw [Y.specs_append, grun_append]

/-! ### Groups and decoupled steps -/

/-- The upper group `T` (`g = true`) or the lower group `Tᶜ`
(`g = false`). -/
def gs (g : Bool) (T : Finset ι) : Finset ι :=
  if g then T else Finset.univ \ T

lemma mem_gs {g : Bool} {T : Finset ι} {i : ι} : i ∈ gs g T ↔ (i ∈ T ↔ g = true) := by
  cases g <;> simp [gs]

lemma mem_gs_true {T : Finset ι} {i : ι} : i ∈ gs true T ↔ i ∈ T := by simp [gs]

lemma mem_gs_false {T : Finset ι} {i : ι} : i ∈ gs false T ↔ i ∉ T := by simp [gs]

/-- The decoupled support: an upper output row keeps its upper
arguments, a lower output row its lower arguments. -/
noncomputable def Sys.dS (T : Finset ι) (b : Bool) (i : ι) : Finset ι :=
  if i ∈ Y.F b T then (Y.S b i).filter (· ∈ T) else (Y.S b i).filter (· ∉ T)

lemma Sys.mem_F {b : Bool} {T : Finset ι} {i : ι} :
    i ∈ Y.F b T ↔ btest (Y.op b i) (Y.S b i) T := by
  unfold Sys.F; rw [mem_bstep]; rfl

lemma Sys.sub_of_min {b : Bool} {T : Finset ι} {i : ι} (h : i ∈ Y.F b T)
    (ho : Y.op b i = .min) : Y.S b i ⊆ T := by
  rw [Y.mem_F] at h; unfold btest at h; rw [ho] at h; exact h

lemma Sys.disj_of_max {b : Bool} {T : Finset ι} {i : ι} (h : i ∉ Y.F b T)
    (ho : Y.op b i = .max) : ∀ j ∈ Y.S b i, j ∉ T := by
  intro j hj hjT
  apply h
  rw [Y.mem_F]; unfold btest; rw [ho]
  exact ⟨j, Finset.mem_inter.mpr ⟨hj, hjT⟩⟩

lemma Sys.dS_nonempty (T : Finset ι) (b : Bool) (i : ι) : (Y.dS T b i).Nonempty := by
  unfold Sys.dS
  split_ifs with h
  · rcases ho : Y.op b i with _ | _
    · rw [Finset.filter_true_of_mem fun j hj => Y.sub_of_min h ho hj]; exact Y.hS b i
    · rw [Y.mem_F] at h; unfold btest at h; rw [ho] at h
      obtain ⟨j, hj⟩ := h
      rw [Finset.mem_inter] at hj
      exact ⟨j, Finset.mem_filter.mpr hj⟩
  · rcases ho : Y.op b i with _ | _
    · rw [Y.mem_F] at h; unfold btest at h; rw [ho] at h
      obtain ⟨j, hj, hjT⟩ := Finset.not_subset.mp h
      exact ⟨j, Finset.mem_filter.mpr ⟨hj, hjT⟩⟩
    · rw [Finset.filter_true_of_mem fun j hj => Y.disj_of_max h ho j hj]; exact Y.hS b i

/-- The decoupled step of digit `b` in phase `T`. -/
noncomputable def Sys.dspec (T : Finset ι) (b : Bool) : Spec ι :=
  ⟨Y.op b, Y.dS T b, Y.dS_nonempty T b, Y.w b⟩

/-- The decoupled steps along a word from phase `T`. -/
noncomputable def Sys.dspecs : Finset ι → List Bool → List (Spec ι)
  | _, [] => []
  | T, b :: v => Y.dspec T b :: Sys.dspecs (Y.F b T) v

/-- The decoupled run. -/
noncomputable def Sys.drun (T : Finset ι) (v : List Bool) (x : ι → ℝ) : ι → ℝ :=
  run (Y.dspecs T v) x

lemma Sys.dspecs_append (v1 v2 : List Bool) (T : Finset ι) :
    Y.dspecs T (v1 ++ v2) = Y.dspecs T v1 ++ Y.dspecs (Y.Fw v1 T) v2 := by
  induction v1 generalizing T with
  | nil => rfl
  | cons b v ih => simp only [List.cons_append, Sys.dspecs, ih, Sys.Fw_cons]

lemma Sys.drun_append (v1 v2 : List Bool) (T : Finset ι) (x : ι → ℝ) :
    Y.drun T (v1 ++ v2) x = Y.drun (Y.Fw v1 T) v2 (Y.drun T v1 x) := by
  unfold Sys.drun; rw [Y.dspecs_append, run_append]

@[simp] lemma Sys.length_dspecs (T : Finset ι) (v : List Bool) :
    (Y.dspecs T v).length = v.length := by
  induction v generalizing T with
  | nil => rfl
  | cons b v ih => simp [Sys.dspecs, ih]

lemma Sys.lbdd_dspecs {B : ℝ} (hB : Y.Bdd B) (T : Finset ι) (v : List Bool) :
    LBdd B (Y.dspecs T v) := by
  induction v generalizing T with
  | nil => intro s hs; simp [Sys.dspecs] at hs
  | cons b v ih =>
    intro s hs
    rcases List.mem_cons.mp hs with rfl | hs
    · exact fun i j => hB b i j
    · exact ih _ s hs

lemma Sys.dS_sub (g : Bool) {T : Finset ι} {b : Bool} {i : ι} (hi : i ∈ gs g (Y.F b T)) :
    ∀ j ∈ Y.dS T b i, j ∈ gs g T := by
  intro j hj
  unfold Sys.dS at hj
  rw [mem_gs] at hi ⊢
  split_ifs at hj with h
  · have := (Finset.mem_filter.mp hj).2
    exact ⟨fun _ => hi.mp h, fun _ => this⟩
  · have := (Finset.mem_filter.mp hj).2
    exact ⟨fun h' => absurd h' this, fun hg => absurd (hi.mpr hg) h⟩

/-- Decoupled runs read each group only from the same group. -/
lemma Sys.drun_le_of (g : Bool) (v : List Bool) :
    ∀ (T : Finset ι) (x y : ι → ℝ), (∀ j ∈ gs g T, x j ≤ y j) →
      ∀ i ∈ gs g (Y.Fw v T), Y.drun T v x i ≤ Y.drun T v y i := by
  induction v with
  | nil => intro T x y h i hi; exact h i hi
  | cons b v ih =>
    intro T x y h i hi
    unfold Sys.drun
    simp only [Sys.dspecs, run_cons]
    exact ih (Y.F b T) _ _ (fun k hk => hstep_le_of _ k fun j hj => h j (Y.dS_sub g hk j hj)) i hi

lemma Sys.drun_add (T : Finset ι) (v : List Bool) (x : ι → ℝ) (c : ℝ) (i : ι) :
    Y.drun T v (fun j => x j + c) i = Y.drun T v x i + c :=
  run_add _ x c i

lemma Sys.drun_le_add (g : Bool) (v : List Bool) (T : Finset ι) {x y : ι → ℝ} {c : ℝ}
    (h : ∀ j ∈ gs g T, x j ≤ y j + c) (i : ι) (hi : i ∈ gs g (Y.Fw v T)) :
    Y.drun T v x i ≤ Y.drun T v y i + c := by
  rw [← Y.drun_add]; exact Y.drun_le_of g v T x _ h i hi

/-! ### One-step comparisons of full and decoupled steps -/

lemma Sys.dS_of_mem {T : Finset ι} {b : Bool} {i : ι} (h : i ∈ Y.F b T) :
    Y.dS T b i = (Y.S b i).filter (· ∈ T) := by
  unfold Sys.dS; simp [h]

lemma Sys.dS_of_not_mem {T : Finset ι} {b : Bool} {i : ι} (h : i ∉ Y.F b T) :
    Y.dS T b i = (Y.S b i).filter (· ∉ T) := by
  unfold Sys.dS; simp [h]

omit [Fintype ι] [DecidableEq ι] in
lemma rowV_congr_sup (o : RowOp) {S S' : Finset ι} (e : S = S') (h : S.Nonempty)
    (h' : S'.Nonempty) (v : ι → ℝ) : rowV o S h v = rowV o S' h' v := by
  subst e; rfl

/-- (S1) Upper rows of the full step dominate the decoupled step. -/
lemma Sys.dstep_le_full {T : Finset ι} {b : Bool} {i : ι} (hi : i ∈ Y.F b T) (x : ι → ℝ) :
    hstep (Y.dspec T b) x i ≤ hstep (Y.spec b) x i := by
  unfold hstep Sys.dspec Sys.spec
  dsimp only
  have e := Y.dS_of_mem hi
  rcases ho : Y.op b i with _ | _
  · have hsub := Y.sub_of_min hi ho
    rw [rowV_congr_sup _ (e.trans (Finset.filter_true_of_mem fun j hj => hsub hj)) _ (Y.hS b i)]
  · exact Finset.sup'_mono _ (by rw [e]; exact Finset.filter_subset _ _) (Y.dS_nonempty T b i)

/-- (S2) Lower rows of the full step lie below the decoupled step. -/
lemma Sys.full_le_dstep {T : Finset ι} {b : Bool} {i : ι} (hi : i ∉ Y.F b T) (x : ι → ℝ) :
    hstep (Y.spec b) x i ≤ hstep (Y.dspec T b) x i := by
  unfold hstep Sys.dspec Sys.spec
  dsimp only
  have e := Y.dS_of_not_mem hi
  rcases ho : Y.op b i with _ | _
  · exact Finset.inf'_mono _ (by rw [e]; exact Finset.filter_subset _ _) (Y.dS_nonempty T b i)
  · have hd := Y.disj_of_max hi ho
    rw [rowV_congr_sup _ (e.trans (Finset.filter_true_of_mem fun j hj => hd j hj)) _ (Y.hS b i)]

/-- (S3) An upper row of the full step exceeds the decoupled step only
through lower arguments. -/
lemma Sys.full_le_max {B : ℝ} (hB : Y.Bdd B) {T : Finset ι} {b : Bool} {i : ι}
    (hi : i ∈ Y.F b T) {x : ι → ℝ} {M : ℝ} (hM : ∀ j, j ∉ T → x j ≤ M) :
    hstep (Y.spec b) x i ≤ max (hstep (Y.dspec T b) x i) (M + B) := by
  rcases ho : Y.op b i with _ | _
  · have := Y.dstep_le_full hi x
    have e : hstep (Y.spec b) x i = hstep (Y.dspec T b) x i := by
      unfold hstep Sys.dspec Sys.spec
      dsimp only
      have hsub := Y.sub_of_min hi ho
      rw [rowV_congr_sup _ ((Y.dS_of_mem hi).trans
        (Finset.filter_true_of_mem fun j hj => hsub hj)) _ (Y.hS b i)]
    rw [e]; exact le_max_left _ _
  · unfold hstep Sys.dspec Sys.spec
    dsimp only
    rw [ho]
    unfold rowV
    apply Finset.sup'_le
    intro j hj
    by_cases hjT : j ∈ T
    · have hj' : j ∈ Y.dS T b i := by
        rw [Y.dS_of_mem hi]; exact Finset.mem_filter.mpr ⟨hj, hjT⟩
      exact (Finset.le_sup' (fun j => x j + Y.w b i j) hj').trans (le_max_left _ _)
    · exact (by linarith [hM j hjT, (abs_le.mp (hB b i j)).2] :
        x j + Y.w b i j ≤ M + B).trans (le_max_right _ _)

/-- (S4) A lower row of the full step falls below the decoupled step
only through upper arguments. -/
lemma Sys.min_le_full {B : ℝ} (hB : Y.Bdd B) {T : Finset ι} {b : Bool} {i : ι}
    (hi : i ∉ Y.F b T) {x : ι → ℝ} {m : ℝ} (hm : ∀ j ∈ T, m ≤ x j) :
    min (hstep (Y.dspec T b) x i) (m - B) ≤ hstep (Y.spec b) x i := by
  rcases ho : Y.op b i with _ | _
  · unfold hstep Sys.dspec Sys.spec
    dsimp only
    rw [ho]
    unfold rowV
    apply Finset.le_inf'
    intro j hj
    by_cases hjT : j ∈ T
    · exact (min_le_right _ _).trans (by linarith [hm j hjT, (abs_le.mp (hB b i j)).1])
    · have hj' : j ∈ Y.dS T b i := by
        rw [Y.dS_of_not_mem hi]; exact Finset.mem_filter.mpr ⟨hj, hjT⟩
      exact (min_le_left _ _).trans (Finset.inf'_le (fun j => x j + Y.w b i j) hj')
  · have e : hstep (Y.spec b) x i = hstep (Y.dspec T b) x i := by
      unfold hstep Sys.dspec Sys.spec
      dsimp only
      have hd := Y.disj_of_max hi ho
      rw [rowV_congr_sup _ ((Y.dS_of_not_mem hi).trans
        (Finset.filter_true_of_mem fun j hj => hd j hj)) _ (Y.hS b i)]
    rw [e]; exact min_le_left _ _

/-! ### Superlevel sets of decoupled zero-weight runs -/

lemma Sys.F_mono (b : Bool) {X X' : Finset ι} (h : X ⊆ X') : Y.F b X ⊆ Y.F b X' :=
  bstep_mono _ h

lemma Sys.bstep_dspec_inter (T : Finset ι) (b : Bool) (X : Finset ι) :
    bstep (Y.dspec T b) X ∩ Y.F b T = Y.F b (X ∩ T) := by
  ext i
  rw [Finset.mem_inter, mem_bstep]
  constructor
  · rintro ⟨h1, h2⟩
    unfold Sys.dspec at h1
    dsimp only at h1
    rw [Y.dS_of_mem h2] at h1
    rw [Y.mem_F]
    unfold btest at h1 ⊢
    rcases ho : Y.op b i with _ | _
    · rw [ho] at h1
      intro j hj
      have hjT := Y.sub_of_min h2 ho hj
      exact Finset.mem_inter.mpr ⟨h1 (Finset.mem_filter.mpr ⟨hj, hjT⟩), hjT⟩
    · rw [ho] at h1
      obtain ⟨j, hj⟩ := h1
      rw [Finset.mem_inter, Finset.mem_filter] at hj
      exact ⟨j, Finset.mem_inter.mpr ⟨hj.1.1, Finset.mem_inter.mpr ⟨hj.2, hj.1.2⟩⟩⟩
  · intro h
    have h2 : i ∈ Y.F b T := Y.F_mono b Finset.inter_subset_right h
    refine ⟨?_, h2⟩
    unfold Sys.dspec
    dsimp only
    rw [Y.dS_of_mem h2]
    rw [Y.mem_F] at h
    unfold btest at h ⊢
    rcases ho : Y.op b i with _ | _
    · rw [ho] at h
      intro j hj
      exact (Finset.mem_inter.mp (h (Finset.mem_filter.mp hj).1)).1
    · rw [ho] at h
      obtain ⟨j, hj⟩ := h
      rw [Finset.mem_inter, Finset.mem_inter] at hj
      exact ⟨j, Finset.mem_inter.mpr ⟨Finset.mem_filter.mpr ⟨hj.1, hj.2.2⟩, hj.2.1⟩⟩

lemma Sys.bstep_dspec_union (T : Finset ι) (b : Bool) (X : Finset ι) :
    bstep (Y.dspec T b) X ∪ Y.F b T = Y.F b (X ∪ T) := by
  ext i
  rw [Finset.mem_union, mem_bstep]
  by_cases h2 : i ∈ Y.F b T
  · simp only [h2, or_true, true_iff]
    exact Y.F_mono b Finset.subset_union_right h2
  · simp only [h2, or_false]
    unfold Sys.dspec
    dsimp only
    rw [Y.dS_of_not_mem h2, Y.mem_F]
    unfold btest
    rcases ho : Y.op b i with _ | _
    · constructor
      · intro h j hj
        by_cases hjT : j ∈ T
        · exact Finset.mem_union.mpr (Or.inr hjT)
        · exact Finset.mem_union.mpr (Or.inl (h (Finset.mem_filter.mpr ⟨hj, hjT⟩)))
      · intro h j hj
        rw [Finset.mem_filter] at hj
        rcases Finset.mem_union.mp (h hj.1) with h' | h'
        · exact h'
        · exact absurd h' hj.2
    · have hd := Y.disj_of_max h2 ho
      constructor
      · rintro ⟨j, hj⟩
        rw [Finset.mem_inter, Finset.mem_filter] at hj
        exact ⟨j, Finset.mem_inter.mpr ⟨hj.1.1, Finset.mem_union.mpr (Or.inl hj.2)⟩⟩
      · rintro ⟨j, hj⟩
        rw [Finset.mem_inter, Finset.mem_union] at hj
        rcases hj.2 with h' | h'
        · exact ⟨j, Finset.mem_inter.mpr ⟨Finset.mem_filter.mpr ⟨hj.1, hd j hj.1⟩, h'⟩⟩
        · exact absurd h' (hd j hj.1)

lemma Sys.brun_dspecs (v : List Bool) :
    ∀ (T X : Finset ι), brun (Y.dspecs T v) X ∩ Y.Fw v T = Y.Fw v (X ∩ T) ∧
      brun (Y.dspecs T v) X ∪ Y.Fw v T = Y.Fw v (X ∪ T) := by
  induction v with
  | nil => intro T X; exact ⟨rfl, rfl⟩
  | cons b v ih =>
    intro T X
    unfold brun
    simp only [Sys.dspecs, List.foldl_cons]
    have := ih (Y.F b T) (bstep (Y.dspec T b) X)
    unfold brun at this
    rw [Y.Fw_cons, Y.Fw_cons, Y.Fw_cons, this.1, this.2, Y.bstep_dspec_inter,
      Y.bstep_dspec_union]
    exact ⟨rfl, rfl⟩

end Sys

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5348 (AF blockCount bw bval ph)

/-! ## Fair words and scalar rates (sections 1 and 4) -/

section Rates

/-- The window of length `J` at position `k`. -/
def win (a : List Bool) (k J : ℕ) : List Bool :=
  (a.drop k).take J

lemma length_win {a : List Bool} {k J : ℕ} (h : k + J ≤ a.length) : (win a k J).length = J := by
  unfold win; simp; omega

lemma take_add_win (a : List Bool) (k J : ℕ) : a.take (k + J) = a.take k ++ win a k J :=
  List.take_add

lemma bval_bw {J v : ℕ} (hv : v < 2 ^ J) : bval (bw J v) = v := by
  have h1 := Collatz.L5348.bval_lt (bw J v)
  rw [Collatz.L5348.length_bw] at h1
  have h2 := Collatz.L5348.bw_bval (bw J v)
  rw [Collatz.L5348.length_bw] at h2
  exact Collatz.L5348.bw_inj h1 hv h2

/-- A word splits at an occurrence of `u`. -/
lemma split_of_win {a u : List Bool} {k : ℕ} (_hk : k + u.length ≤ a.length)
    (h : win a k u.length = u) : a = a.take k ++ u ++ a.drop (k + u.length) := by
  conv_lhs => rw [← List.take_append_drop k a]
  rw [List.append_assoc]
  congr 1
  conv_lhs => rw [← List.take_append_drop u.length (a.drop k)]
  rw [List.drop_drop]
  unfold win at h
  rw [h, Nat.add_comm]

/-- Subadditive sliding-block bound. -/
lemma slide {f : List Bool → ℝ} {B : ℝ} (hsub : ∀ a b, f (a ++ b) ≤ f a + f b)
    (hb : ∀ a, |f a| ≤ B * a.length) (a : List Bool) {J : ℕ} (hJ : J ≤ a.length) :
    (J : ℝ) * f a ≤ 2 * B * J ^ 2 +
      ∑ k ∈ Finset.range (a.length + 1 - J), f (win a k J) := by
  set n := a.length with hn
  set K := n + 1 - J with hK
  set A : ℕ → ℝ := fun k => f (a.take k) with hA
  have hB : 0 ≤ B := by
    have := hb [true]; simp at this; linarith [abs_nonneg (f [true])]
  -- one step
  have hstep : ∀ k ∈ Finset.range K, A (J + k) ≤ A k + f (win a k J) := by
    intro k _
    simp only [hA]
    rw [Nat.add_comm J k, take_add_win]
    exact hsub _ _
  have hs1 := Finset.sum_le_sum hstep
  rw [Finset.sum_add_distrib] at hs1
  have e1 := Finset.sum_range_add A J K
  have e2 := Finset.sum_range_add A K J
  rw [Nat.add_comm J K] at e1
  -- the tail terms
  have htail : ∀ k ∈ Finset.range J, f a ≤ A (K + k) + B * J := by
    intro k hk
    rw [Finset.mem_range] at hk
    have hle : K + k ≤ n := by omega
    have h1 := hsub (a.take (K + k)) (a.drop (K + k))
    rw [List.take_append_drop] at h1
    have h2 := hb (a.drop (K + k))
    rw [List.length_drop] at h2
    have h3 : ((n - (K + k) : ℕ) : ℝ) ≤ J := by exact_mod_cast (by omega : n - (K + k) ≤ J)
    have h4 : B * ((n - (K + k) : ℕ) : ℝ) ≤ B * J := mul_le_mul_of_nonneg_left h3 hB
    simp only [hA]
    linarith [(abs_le.mp h2).2]
  have hhead : ∀ k ∈ Finset.range J, A k ≤ B * J := by
    intro k hk
    rw [Finset.mem_range] at hk
    have h2 := hb (a.take k)
    have h3 : ((a.take k).length : ℝ) ≤ J := by
      rw [List.length_take]; exact_mod_cast (by omega : min k a.length ≤ J)
    have h4 : B * ((a.take k).length : ℝ) ≤ B * J := mul_le_mul_of_nonneg_left h3 hB
    simp only [hA]
    linarith [(abs_le.mp h2).2]
  have ht := Finset.sum_le_sum htail
  have hh := Finset.sum_le_sum hhead
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at ht hh
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at ht
  nlinarith

/-- Window sums are block-count sums. -/
lemma sum_win_eq (f : List Bool → ℝ) (a : List Bool) {J : ℕ} (hJ1 : 1 ≤ J) (hJ : J ≤ a.length) :
    ∑ k ∈ Finset.range (a.length + 1 - J), f (win a k J) =
      ∑ v ∈ Finset.range (2 ^ J), (blockCount a 0 a.length (bw J v) : ℝ) * f (bw J v) := by
  classical
  rw [← Finset.sum_fiberwise_of_maps_to (s := Finset.range (a.length + 1 - J))
    (t := Finset.range (2 ^ J)) (g := fun k => bval (win a k J))]
  · apply Finset.sum_congr rfl
    intro v hv
    rw [Finset.mem_range] at hv
    have e : ∀ k ∈ (Finset.range (a.length + 1 - J)).filter (fun k => bval (win a k J) = v),
        f (win a k J) = f (bw J v) := by
      intro k hk
      rw [Finset.mem_filter, Finset.mem_range] at hk
      have hk1 : k + J ≤ a.length := by omega
      rw [← hk.2]
      have hl := length_win (a := a) (k := k) (J := J) hk1
      conv_lhs => rw [← Collatz.L5348.bw_bval (win a k J), hl]
    rw [Finset.sum_congr rfl e, Finset.sum_const, nsmul_eq_mul]
    congr 2
    unfold blockCount
    apply Finset.card_bij (fun k _ => k)
    · intro k hk
      rw [Finset.mem_filter, Finset.mem_range] at hk
      rw [Finset.mem_filter, Finset.mem_Ico, Collatz.L5348.length_bw]
      refine ⟨⟨Nat.zero_le _, by omega⟩, by omega, ?_⟩
      have hl := length_win (a := a) (k := k) (J := J) (by omega)
      rw [← hk.2]
      have := Collatz.L5348.bw_bval (win a k J)
      rw [hl] at this
      exact this.symm
    · intro k1 _ k2 _ h; exact h
    · intro k hk
      rw [Finset.mem_filter, Finset.mem_Ico, Collatz.L5348.length_bw] at hk
      refine ⟨k, ?_, rfl⟩
      rw [Finset.mem_filter, Finset.mem_range]
      refine ⟨by omega, ?_⟩
      show bval (win a k J) = v
      unfold win
      rw [hk.2.2]
      exact bval_bw hv
  · intro k hk
    rw [Finset.mem_range] at hk ⊢
    have := Collatz.L5348.bval_lt (win a k J)
    rwa [length_win (by omega)] at this

/-- The average of `f` over all words of length `J`. -/
noncomputable def avg (f : List Bool → ℝ) (J : ℕ) : ℝ :=
  ph J * ∑ v ∈ Finset.range (2 ^ J), f (bw J v)

lemma ph_mul_two_pow (J : ℕ) : ph J * 2 ^ J = 1 := by
  unfold ph; field_simp

/-- Block-count sums of a fair word are near `n` times the average. -/
lemma sum_count_le (f : List Bool → ℝ) {B : ℝ} (hb : ∀ a, |f a| ≤ B * a.length)
    {J : ℕ} {a : List Bool} {τ : ℝ} (hJ : 1 ≤ J) (hAF : AF J a τ) :
    ∑ v ∈ Finset.range (2 ^ J), (blockCount a 0 a.length (bw J v) : ℝ) * f (bw J v) ≤
      a.length * avg f J + 2 ^ J * τ * B * J := by
  unfold avg
  rw [Finset.mul_sum, Finset.mul_sum]
  have : ∀ v ∈ Finset.range (2 ^ J), (blockCount a 0 a.length (bw J v) : ℝ) * f (bw J v) ≤
      a.length * (ph J * f (bw J v)) + τ * B * J := by
    intro v _
    have h := hAF 0 a.length (Nat.zero_le _) le_rfl (bw J v) (by simpa using hJ) (by simp)
    rw [Collatz.L5348.length_bw, Nat.sub_zero] at h
    have hf := hb (bw J v)
    rw [Collatz.L5348.length_bw] at hf
    have := abs_mul ((blockCount a 0 a.length (bw J v) : ℝ) - a.length * ph J) (f (bw J v))
    have h2 : |((blockCount a 0 a.length (bw J v) : ℝ) - a.length * ph J)| * |f (bw J v)| ≤
        τ * (B * J) := mul_le_mul h hf (abs_nonneg _) ((abs_nonneg _).trans h)
    have h3 := le_abs_self (((blockCount a 0 a.length (bw J v) : ℝ) - a.length * ph J) *
      f (bw J v))
    nlinarith
  refine (Finset.sum_le_sum this).trans ?_
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  push_cast
  linarith

lemma sum_count_ge (f : List Bool → ℝ) {B : ℝ} (hb : ∀ a, |f a| ≤ B * a.length)
    {J : ℕ} {a : List Bool} {τ : ℝ} (hJ : 1 ≤ J) (hAF : AF J a τ) :
    a.length * avg f J - 2 ^ J * τ * B * J ≤
      ∑ v ∈ Finset.range (2 ^ J), (blockCount a 0 a.length (bw J v) : ℝ) * f (bw J v) := by
  have hb' : ∀ a, |(fun a => -f a) a| ≤ B * a.length := fun a => by
    simp only [abs_neg]; exact hb a
  have := sum_count_le (fun a => -f a) hb' hJ hAF
  unfold avg at this ⊢
  simp only [mul_neg, Finset.sum_neg_distrib] at this
  linarith

/-- The sliding-block upper bound for a subadditive function on a fair word. -/
lemma upper_fair {f : List Bool → ℝ} {B : ℝ} (hsub : ∀ a b, f (a ++ b) ≤ f a + f b)
    (hb : ∀ a, |f a| ≤ B * a.length) {J : ℕ} (hJ : 1 ≤ J) {a : List Bool} {τ : ℝ}
    (hJa : J ≤ a.length) (hAF : AF J a τ) :
    (J : ℝ) * f a ≤ 2 * B * J ^ 2 + a.length * avg f J + 2 ^ J * τ * B * J := by
  have h1 := slide hsub hb a hJa
  rw [sum_win_eq f a hJ hJa] at h1
  have h2 := sum_count_le f hb hJ hAF
  linarith

lemma lower_fair {f : List Bool → ℝ} {B : ℝ} (hsup : ∀ a b, f a + f b ≤ f (a ++ b))
    (hb : ∀ a, |f a| ≤ B * a.length) {J : ℕ} (hJ : 1 ≤ J) {a : List Bool} {τ : ℝ}
    (hJa : J ≤ a.length) (hAF : AF J a τ) :
    a.length * avg f J - 2 ^ J * τ * B * J - 2 * B * J ^ 2 ≤ (J : ℝ) * f a := by
  have hsub' : ∀ a b, (fun a => -f a) (a ++ b) ≤ (fun a => -f a) a + (fun a => -f a) b :=
    fun a b => by simp only; linarith [hsup a b]
  have hb' : ∀ a, |(fun a => -f a) a| ≤ B * a.length := fun a => by
    simp only [abs_neg]; exact hb a
  have h1 := slide hsub' hb' a hJa
  rw [Finset.sum_neg_distrib, sum_win_eq f a hJ hJa] at h1
  have h2 := sum_count_ge f hb hJ hAF
  linarith

lemma AF.of_le {H H' : ℕ} {a : List Bool} {τ : ℝ} (h : AF H a τ) (hH : H' ≤ H) : AF H' a τ :=
  fun i j hij hj β h1 h2 => h i j hij hj β h1 (h2.trans hH)

/-- Fair words of every large length exist. -/
lemma exists_fair {H : ℕ} (hH : 1 ≤ H) {e : ℝ} (he : 0 < e) :
    ∃ m0 : ℕ, ∀ m ≥ m0, ∃ v < 2 ^ m, AF H (bw m v) (e * m) := by
  classical
  obtain ⟨m0, hm0⟩ := Collatz.L5348.random_fair hH he (by norm_num : (0 : ℝ) < 1 / 2)
  refine ⟨m0, fun m hm => ?_⟩
  by_contra hall
  push Not at hall
  have h := hm0 m hm
  rw [Finset.filter_true_of_mem (fun v hv => hall v (Finset.mem_range.mp hv)),
    Finset.card_range] at h
  push_cast at h
  have : (0 : ℝ) < 2 ^ m := by positivity
  linarith

end Rates

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5348 (AF blockCount bw bval ph)

section SRL

variable {B : ℝ} {fp fm : List Bool → ℝ}

lemma nonneg_of_bd (hb : ∀ a, |fp a| ≤ B * a.length) : 0 ≤ B := by
  have := hb [true]
  simp only [List.length_singleton, Nat.cast_one, mul_one] at this
  exact (abs_nonneg _).trans this

/-- The averages are ordered: `avg fm J / J ≤ avg fp K / K`. -/
lemma avg_order (hsub : ∀ a b, fp (a ++ b) ≤ fp a + fp b)
    (hsup : ∀ a b, fm a + fm b ≤ fm (a ++ b)) (hle : ∀ a, fm a ≤ fp a)
    (hbp : ∀ a, |fp a| ≤ B * a.length) (hbm : ∀ a, |fm a| ≤ B * a.length)
    {J K : ℕ} (hJ : 1 ≤ J) (hK : 1 ≤ K) :
    avg fm J * K ≤ avg fp K * J := by
  have hB := nonneg_of_bd hbp
  by_contra hcon
  push Not at hcon
  set Δ := avg fm J * K - avg fp K * J with hΔ
  have hΔ0 : 0 < Δ := by linarith
  have hJr : (1 : ℝ) ≤ J := by exact_mod_cast hJ
  have hKr : (1 : ℝ) ≤ K := by exact_mod_cast hK
  have h2J : (0 : ℝ) < 2 ^ J := by positivity
  have h2K : (0 : ℝ) < 2 ^ K := by positivity
  set C := 2 * (B + 1) * J * K * (2 ^ J + 2 ^ K) with hC
  have hC0 : 0 < C := by positivity
  set e := Δ / C with he
  have he0 : 0 < e := by positivity
  obtain ⟨m0, hm0⟩ := exists_fair (H := max J K) (le_max_of_le_left hJ) he0
  obtain ⟨m1, hm1⟩ := exists_nat_gt (4 * (B + 1) * J * K * (J + K) / Δ)
  set m := max m0 (max m1 (J + K)) with hm
  obtain ⟨v, -, hv⟩ := hm0 m (le_max_left _ _)
  set a := bw m v with ha
  have hla : a.length = m := Collatz.L5348.length_bw m v
  have hJa : J ≤ a.length := by rw [hla]; omega
  have hKa : K ≤ a.length := by rw [hla]; omega
  rw [← hla] at hv
  have h1 := lower_fair hsup hbm hJ hJa (AF.of_le hv (le_max_left _ _))
  have h2 := upper_fair hsub hbp hK hKa (AF.of_le hv (le_max_right _ _))
  have h3 := hle a
  rw [hla] at h1 h2
  have hmr : (m1 : ℝ) ≤ m := by exact_mod_cast (le_max_left m1 (J + K)).trans (le_max_right _ _)
  have hm1' : 4 * (B + 1) * J * K * (J + K) < m * Δ := by
    have := (div_lt_iff₀ hΔ0).mp hm1
    nlinarith
  -- combine
  have hk1 : (K : ℝ) * (m * avg fm J - 2 ^ J * (e * m) * B * J - 2 * B * J ^ 2) ≤
      (K : ℝ) * (J * fm a) := mul_le_mul_of_nonneg_left h1 (by positivity)
  have hk2 : (J : ℝ) * (K * fp a) ≤
      (J : ℝ) * (2 * B * K ^ 2 + m * avg fp K + 2 ^ K * (e * m) * B * K) :=
    mul_le_mul_of_nonneg_left h2 (by positivity)
  have hk3 : (J : ℝ) * K * fm a ≤ J * K * fp a :=
    mul_le_mul_of_nonneg_left h3 (by positivity)
  have heC : e * C = Δ := by rw [he]; field_simp
  have hm0r : (0 : ℝ) ≤ m := by positivity
  have hkey : e * m * B * J * K * (2 ^ J + 2 ^ K) ≤ m * Δ / 2 := by
    have : e * m * B * J * K * (2 ^ J + 2 ^ K) * 2 ≤ e * m * C := by
      rw [hC]
      have : 0 ≤ e * m * J * K * (2 ^ J + 2 ^ K) := by positivity
      nlinarith
    rw [← heC] at *
    nlinarith
  nlinarith

/-- The scalar rate lemma: a subadditive and a superadditive envelope
whose gap is small on long fair words share one rate on long fair words. -/
theorem srl (hsub : ∀ a b, fp (a ++ b) ≤ fp a + fp b)
    (hsup : ∀ a b, fm a + fm b ≤ fm (a ++ b)) (hle : ∀ a, fm a ≤ fp a)
    (hbp : ∀ a, |fp a| ≤ B * a.length) (hbm : ∀ a, |fm a| ≤ B * a.length)
    (hgap : ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ, ∀ a : List Bool,
      N0 ≤ a.length → AF H a (e * a.length) → fp a - fm a ≤ ε * a.length) :
    ∃ lam : ℝ, ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, 1 ≤ H ∧ ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ,
      ∀ a : List Bool, N0 ≤ a.length → AF H a (e * a.length) →
        lam * a.length - ε * a.length ≤ fm a ∧ fp a ≤ lam * a.length + ε * a.length := by
  classical
  have hB := nonneg_of_bd hbp
  have hord := fun J K (hJ : 1 ≤ J) (hK : 1 ≤ K) => avg_order hsub hsup hle hbp hbm hJ hK
  set lam := ⨆ J : ℕ, avg fm (J + 1) / ((J + 1 : ℕ) : ℝ) with hlam
  have hbdd : BddAbove (Set.range fun J : ℕ => avg fm (J + 1) / ((J + 1 : ℕ) : ℝ)) := by
    refine ⟨avg fp 1, ?_⟩
    rintro _ ⟨J, rfl⟩
    have := hord (J + 1) 1 (by omega) le_rfl
    have hJ : (0 : ℝ) < ((J + 1 : ℕ) : ℝ) := by positivity
    rw [div_le_iff₀ hJ]
    simpa using this
  have hl1 : ∀ J, 1 ≤ J → avg fm J ≤ lam * J := by
    intro J hJ
    have := le_ciSup hbdd (J - 1)
    have e : J - 1 + 1 = J := by omega
    simp only [e] at this
    have hJ0 : (0 : ℝ) < J := by exact_mod_cast hJ
    rw [div_le_iff₀ hJ0] at this
    exact this
  have hl2 : ∀ K, 1 ≤ K → lam * K ≤ avg fp K := by
    intro K hK
    have hK0 : (0 : ℝ) < K := by exact_mod_cast hK
    have : lam ≤ avg fp K / K := by
      apply ciSup_le
      intro J
      have := hord (J + 1) K (by omega) hK
      have hJ : (0 : ℝ) < ((J + 1 : ℕ) : ℝ) := by positivity
      rw [div_le_div_iff₀ hJ hK0]
      linarith
    rwa [le_div_iff₀ hK0] at this
  -- the averages close up
  have hclose : ∀ ε : ℝ, 0 < ε → ∃ J : ℕ, 1 ≤ J ∧ avg fp J - avg fm J ≤ ε * J := by
    intro ε hε
    obtain ⟨H0, e0, he0, N0, hN0⟩ := hgap (ε / 2) (by positivity)
    obtain ⟨m0, hm0⟩ := Collatz.L5348.random_fair (H := max H0 1) (le_max_right _ _) he0
      (c := ε / (4 * (B + 1))) (by positivity)
    set J := max (max N0 m0) 1 with hJdef
    have hJ1 : 1 ≤ J := le_max_right _ _
    refine ⟨J, hJ1, ?_⟩
    have hJr : (0 : ℝ) ≤ J := by positivity
    have hbound : ∀ v ∈ Finset.range (2 ^ J), fp (bw J v) - fm (bw J v) ≤
        ε / 2 * J + 2 * B * J * (if ¬ AF (max H0 1) (bw J v) (e0 * J) then 1 else 0) := by
      intro v _
      have hl : (bw J v).length = J := Collatz.L5348.length_bw J v
      by_cases h : AF (max H0 1) (bw J v) (e0 * J)
      · simp only [h, not_true_eq_false, ↓reduceIte, mul_zero, add_zero]
        have := hN0 (bw J v) (by rw [hl]; omega) (by rw [hl]; exact AF.of_le h (le_max_left _ _))
        rw [hl] at this
        linarith
      · simp only [h, not_false_eq_true, ↓reduceIte, mul_one]
        have h1 := hbp (bw J v); have h2 := hbm (bw J v)
        rw [hl] at h1 h2
        have := (abs_le.mp h1).2
        have := (abs_le.mp h2).1
        have : 0 ≤ ε / 2 * J := by positivity
        linarith
    have hs := Finset.sum_le_sum hbound
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
      ← Finset.mul_sum, Finset.sum_boole, Finset.sum_sub_distrib] at hs
    have hc := hm0 J (le_trans (le_max_right _ _) (le_max_left _ _))
    have hph := ph_mul_two_pow J
    have hph0 := Collatz.L5348.ph_pos J
    unfold avg
    have : ph J * (∑ v ∈ Finset.range (2 ^ J), fp (bw J v) - ∑ v ∈ Finset.range (2 ^ J),
        fm (bw J v)) ≤ ph J * (((2 ^ J : ℕ) : ℝ) * (ε / 2 * J) + 2 * B * J *
          ((Finset.range (2 ^ J)).filter fun v => ¬ AF (max H0 1) (bw J v) (e0 * J)).card) :=
      mul_le_mul_of_nonneg_left hs hph0.le
    push_cast at this
    have h4 : ph J * (2 * B * J * ((Finset.range (2 ^ J)).filter
        fun v => ¬ AF (max H0 1) (bw J v) (e0 * J)).card) ≤ ph J * (2 * B * J *
          (ε / (4 * (B + 1)) * 2 ^ J)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hc (by positivity)) hph0.le
    have h5 : ph J * (2 * B * J * (ε / (4 * (B + 1)) * 2 ^ J)) ≤ ε / 2 * J := by
      have : ph J * (2 * B * J * (ε / (4 * (B + 1)) * 2 ^ J)) =
          (ph J * 2 ^ J) * (2 * B * J * (ε / (4 * (B + 1)))) := by ring
      rw [this, hph, one_mul]
      have : 2 * B * (ε / (4 * (B + 1))) ≤ ε / 2 := by
        rw [div_eq_mul_inv]
        have hB1 : (0 : ℝ) < B + 1 := by linarith
        have : 2 * B * (ε * (4 * (B + 1))⁻¹) = ε / 2 * (B / (B + 1)) := by field_simp; ring
        rw [this]
        have : B / (B + 1) ≤ 1 := by rw [div_le_one hB1]; linarith
        nlinarith
      nlinarith
    have h6 : ph J * (2 ^ J * (ε / 2 * J)) = ε / 2 * J := by
      rw [← mul_assoc, hph, one_mul]
    rw [mul_sub] at this
    nlinarith
  refine ⟨lam, fun ε hε => ?_⟩
  obtain ⟨J, hJ1, hJ⟩ := hclose (ε / 2) (by positivity)
  have hJr : (1 : ℝ) ≤ J := by exact_mod_cast hJ1
  have hup : avg fp J ≤ lam * J + ε / 2 * J := by linarith [hl1 J hJ1]
  have hlo : lam * J - ε / 2 * J ≤ avg fm J := by linarith [hl2 J hJ1]
  set e := ε / (8 * (B + 1) * 2 ^ J) with he
  have he0 : 0 < e := by positivity
  obtain ⟨N1, hN1⟩ := exists_nat_gt (16 * (B + 1) * J / ε)
  refine ⟨J, hJ1, e, he0, N1 + J, fun a ha hAF => ?_⟩
  have hJa : J ≤ a.length := by omega
  set n : ℝ := (a.length : ℝ) with hn
  have hnN : (N1 : ℝ) ≤ n := by rw [hn]; exact_mod_cast (by omega : N1 ≤ a.length)
  have hn16 : 16 * (B + 1) * J ≤ ε * n := by
    have := (div_lt_iff₀ hε).mp hN1
    nlinarith
  have hAF' : AF J a (e * n) := hAF
  have h1 := upper_fair hsub hbp hJ1 hJa hAF'
  have h2 := lower_fair hsup hbm hJ1 hJa hAF'
  have hen : 2 ^ J * (e * n) * B * J ≤ ε / 8 * n * J := by
    have : 2 ^ J * (e * n) * B * J = (ε / 8 * n * J) * (B / (B + 1)) := by
      rw [he]; field_simp
    rw [this]
    have hB1 : (0 : ℝ) < B + 1 := by linarith
    have : B / (B + 1) ≤ 1 := by rw [div_le_one hB1]; linarith
    have : 0 ≤ ε / 8 * n * J := by positivity
    nlinarith
  have hBJ : 2 * B * J ^ 2 ≤ ε / 8 * n * J := by nlinarith
  have hn0 : 0 ≤ n := by positivity
  have hnu : n * avg fp J ≤ n * (lam * J + ε / 2 * J) := mul_le_mul_of_nonneg_left hup hn0
  have hnl : n * (lam * J - ε / 2 * J) ≤ n * avg fm J := mul_le_mul_of_nonneg_left hlo hn0
  have hJ0 : (0 : ℝ) < J := by linarith
  constructor
  · have : (J : ℝ) * (lam * n - ε * n) ≤ J * fm a := by nlinarith
    exact le_of_mul_le_mul_left this hJ0
  · have : (J : ℝ) * fp a ≤ J * (lam * n + ε * n) := by nlinarith
    exact le_of_mul_le_mul_left this hJ0

end SRL

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5348 (AF blockCount bw bval ph IsFair windowCount)

section Fair

/-- A substring of a fair word is fair at the same tolerance. -/
lemma AF.sub {H : ℕ} {p s q : List Bool} {τ : ℝ} (h : AF H (p ++ s ++ q) τ) : AF H s τ := by
  intro i j hij hj β h1 h2
  have := h (p.length + i) (p.length + j) (by omega) (by simp; omega) β h1 h2
  rw [List.append_assoc, Collatz.L5348.blockCount_append_right _ _ _ (by omega),
    Collatz.L5348.blockCount_append_left _ _ _ (by simp; omega)] at this
  simp only [Nat.add_sub_cancel_left, Nat.add_sub_add_left] at this
  exact this

/-- Rates hold on every substring, up to an error proportional to the
whole word. -/
theorem use_of_rate {B lam : ℝ} {fp fm : List Bool → ℝ}
    (hbp : ∀ a, |fp a| ≤ B * a.length) (hbm : ∀ a, |fm a| ≤ B * a.length)
    (hrate : ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, 1 ≤ H ∧ ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ,
      ∀ a : List Bool, N0 ≤ a.length → AF H a (e * a.length) →
        lam * a.length - ε * a.length ≤ fm a ∧ fp a ≤ lam * a.length + ε * a.length) :
    ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, 1 ≤ H ∧ ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ,
      ∀ a : List Bool, N0 ≤ a.length → AF H a (e * a.length) →
        ∀ p s q : List Bool, a = p ++ s ++ q →
          lam * s.length - ε * a.length ≤ fm s ∧ fp s ≤ lam * s.length + ε * a.length := by
  intro ε hε
  have hB := nonneg_of_bd hbp
  obtain ⟨H, hH, e1, he1, N1, hN1⟩ := hrate (ε / 2) (by positivity)
  set C := B + |lam| + 1 with hC
  have hC0 : 0 < C := by positivity
  set θ := ε / (2 * C) with hθ
  have hθ0 : 0 < θ := by positivity
  obtain ⟨N2, hN2⟩ := exists_nat_gt (2 * C * N1 / ε)
  refine ⟨H, hH, e1 * θ, by positivity, N2, fun a ha hAF p s q hpsq => ?_⟩
  have har : (N2 : ℝ) ≤ a.length := by exact_mod_cast ha
  have hsa : (s.length : ℝ) ≤ a.length := by
    rw [hpsq]; simp only [List.length_append, Nat.cast_add]
    linarith [(Nat.cast_nonneg p.length : (0 : ℝ) ≤ _), (Nat.cast_nonneg q.length : (0 : ℝ) ≤ _)]
  have hs0 : (0 : ℝ) ≤ s.length := Nat.cast_nonneg _
  have hfb : |fm s - lam * s.length| ≤ C * s.length ∧ |fp s - lam * s.length| ≤ C * s.length := by
    have h1 := hbm s; have h2 := hbp s
    have h3 : |lam * s.length| = |lam| * s.length := by rw [abs_mul, abs_of_nonneg hs0]
    constructor
    · calc |fm s - lam * s.length| ≤ |fm s| + |lam * s.length| := abs_sub _ _
        _ ≤ C * s.length := by rw [h3, hC]; nlinarith
    · calc |fp s - lam * s.length| ≤ |fp s| + |lam * s.length| := abs_sub _ _
        _ ≤ C * s.length := by rw [h3, hC]; nlinarith
  by_cases hlong : N1 ≤ s.length ∧ θ * a.length ≤ s.length
  · have hAFs : AF H s (e1 * θ * a.length) := by
      have h' : AF H (p ++ s ++ q) (e1 * θ * a.length) := by rw [← hpsq]; exact hAF
      exact AF.sub h'
    have hAFs' : AF H s (e1 * s.length) :=
      Collatz.L5348.AF.mono hAFs (by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left hlong.2 he1.le)
    have := hN1 s hlong.1 hAFs'
    have h4 : ε / 2 * s.length ≤ ε * a.length := by nlinarith
    constructor <;> linarith [this.1, this.2]
  · have hsmall : C * s.length ≤ ε * a.length := by
      rcases not_and_or.mp hlong with h | h
      · push Not at h
        have : (s.length : ℝ) ≤ N1 := by exact_mod_cast h.le
        have h5 := (div_lt_iff₀ hε).mp hN2
        nlinarith
      · push Not at h
        have : C * s.length ≤ C * (θ * a.length) := mul_le_mul_of_nonneg_left h.le hC0.le
        have e : C * (θ * a.length) = ε / 2 * a.length := by rw [hθ]; field_simp
        have : (0 : ℝ) ≤ a.length := Nat.cast_nonneg _
        nlinarith
    have h1 := abs_le.mp hfb.1
    have h2 := abs_le.mp hfb.2
    constructor <;> linarith

/-- A fair word contains `u` in every long enough interval. -/
lemma occ {H : ℕ} {a u : List Bool} {τ : ℝ} (hAF : AF H a τ) (hu1 : 1 ≤ u.length)
    (huH : u.length ≤ H) {i j : ℕ} (hij : i ≤ j) (hj : j ≤ a.length)
    (hτ : τ < ((j - i : ℕ) : ℝ) * ph u.length) :
    ∃ k, i ≤ k ∧ k + u.length ≤ j ∧ win a k u.length = u := by
  have h := hAF i j hij hj u hu1 huH
  have hc : 0 < blockCount a i j u := by
    by_contra h0
    push Not at h0
    have : blockCount a i j u = 0 := by omega
    rw [this, Nat.cast_zero, zero_sub, abs_neg] at h
    have := le_abs_self (((j - i : ℕ) : ℝ) * ph u.length)
    linarith
  unfold blockCount at hc
  obtain ⟨k, hk⟩ := Finset.card_pos.mp hc
  rw [Finset.mem_filter, Finset.mem_Ico] at hk
  exact ⟨k, hk.1.1, hk.2.1, hk.2.2⟩

/-- Every long prefix of a fair word ends with `u` followed by a short
suffix. -/
lemma occ_take {H : ℕ} {a u : List Bool} {τ : ℝ} (hAF : AF H a τ) (hu1 : 1 ≤ u.length)
    (huH : u.length ≤ H) {K k : ℕ} (hKk : K ≤ k) (hk : k ≤ a.length)
    (hτ : τ < (K : ℝ) * ph u.length) :
    ∃ p s : List Bool, a.take k = p ++ u ++ s ∧ s.length ≤ K := by
  obtain ⟨k', h1, h2, h3⟩ := occ hAF hu1 huH (i := k - K) (j := k) (by omega) hk
    (by rw [show k - (k - K) = K by omega]; exact hτ)
  have hl : (a.take k).length = k := by simp; omega
  have hw : win (a.take k) k' u.length = u := by
    unfold win at h3 ⊢
    rw [List.drop_take, List.take_take, show min u.length (k - k') = u.length by omega]
    exact h3
  have := split_of_win (a := a.take k) (by rw [hl]; exact h2) hw
  refine ⟨_, _, this, ?_⟩
  simp; omega

/-- Relative fairness gives additive fairness. -/
lemma af_of_fair {H : ℕ} {δ η : ℝ} (hδ : 0 ≤ δ) (hη : 0 ≤ η) {a : List Bool}
    (h : IsFair H δ η a) : AF H a ((δ + η) * a.length + H) := by
  intro i j hij hj β h1 h2
  set c := blockCount a i j β with hc
  set p := ph β.length with hp
  have hp0 : 0 < p := Collatz.L5348.ph_pos _
  have hp1 : p ≤ 1 := Collatz.L5348.ph_le_one _
  have hcL : (c : ℝ) ≤ ((j - i : ℕ) : ℝ) := by exact_mod_cast Collatz.L5348.blockCount_le a β i j
  have hc0 : (0 : ℝ) ≤ c := Nat.cast_nonneg _
  have hL0 : (0 : ℝ) ≤ ((j - i : ℕ) : ℝ) := Nat.cast_nonneg _
  have hLa : ((j - i : ℕ) : ℝ) ≤ a.length := by exact_mod_cast (by omega : j - i ≤ a.length)
  have ha0 : (0 : ℝ) ≤ a.length := Nat.cast_nonneg _
  have hHr : (β.length : ℝ) ≤ H := by exact_mod_cast h2
  by_cases hlen : η * a.length ≤ ((j - i : ℕ) : ℝ)
  · have key := h i j hij hj hlen β h1 h2
    have hpe : ((2 : ℝ) ^ β.length)⁻¹ = p := rfl
    rw [hpe] at key
    by_cases hW : j - i < β.length
    · have : c = 0 := by
        rw [hc]; unfold blockCount
        rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
        intro k hk h'
        rw [Finset.mem_Ico] at hk
        omega
      rw [this, Nat.cast_zero, zero_sub, abs_neg, abs_of_nonneg (by positivity)]
      have : ((j - i : ℕ) : ℝ) < β.length := by exact_mod_cast hW
      nlinarith
    · push Not at hW
      have hwin : windowCount i j β.length = (j - i) + 1 - β.length := by
        unfold windowCount; omega
      have hwinR : (windowCount i j β.length : ℝ) = ((j - i : ℕ) : ℝ) + 1 - β.length := by
        rw [hwin, Nat.cast_sub (by omega)]; push_cast; ring
      have hb1 : (1 : ℝ) ≤ β.length := by exact_mod_cast h1
      have hwpos : (0 : ℝ) < windowCount i j β.length := by
        rw [hwinR]; have : (β.length : ℝ) ≤ ((j - i : ℕ) : ℝ) := by exact_mod_cast hW
        linarith
      rw [div_sub' hwpos.ne', abs_div, abs_of_pos hwpos, div_le_iff₀ hwpos] at key
      have e : (c : ℝ) - ((j - i : ℕ) : ℝ) * p =
          ((c : ℝ) - windowCount i j β.length * p) - (β.length - 1) * p := by
        rw [hwinR]; ring
      rw [e]
      refine (abs_sub _ _).trans ?_
      have k1 : |(c : ℝ) - windowCount i j β.length * p| ≤ δ * a.length := by
        refine key.trans ?_
        have : (windowCount i j β.length : ℝ) ≤ a.length := by rw [hwinR]; linarith
        have : δ * p ≤ δ := by nlinarith
        nlinarith
      have k2 : |((β.length : ℝ) - 1) * p| ≤ H := by
        rw [abs_of_nonneg (by nlinarith)]; nlinarith
      have : 0 ≤ η * a.length := by positivity
      linarith
  · push Not at hlen
    have : |(c : ℝ) - ((j - i : ℕ) : ℝ) * p| ≤ ((j - i : ℕ) : ℝ) := by
      rw [abs_le]; constructor <;> nlinarith
    have : 0 ≤ δ * a.length := by positivity
    have : (0 : ℝ) ≤ H := Nat.cast_nonneg _
    linarith

end Fair

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5348 (AF blockCount bw bval ph)

section Groups

variable {ι : Type} [Fintype ι] [DecidableEq ι] (Y : Sys ι)

/-- Three admissible images: `∅`, `A` or everything. -/
def Img3 (u : List Bool) (A : Finset ι) : Prop :=
  ∀ X, Y.Fw u X = ∅ ∨ Y.Fw u X = A ∨ Y.Fw u X = Finset.univ

lemma gs_true (T : Finset ι) : gs true T = T := rfl

lemma gs_false (T : Finset ι) : gs false T = Finset.univ \ T := rfl

/-! ### Two-level structure (sections 2 and 3) -/

lemma Sys.lev_full (u s : List Bool) {A : Finset ι} (hA : Img3 Y u A) (y : ι → ℝ) (t : ℝ) :
    let z := run ((Y.specs (u ++ s)).map Spec.zero) y
    lev z t = ∅ ∨ lev z t = Y.Fw s A ∨ lev z t = Finset.univ := by
  intro z
  show lev (run ((Y.specs (u ++ s)).map Spec.zero) y) t = ∅ ∨ _
  rw [lev_run_zero, ← Y.Fw_eq_brun, Y.Fw_append]
  rcases hA (lev y t) with h | h | h <;> rw [h]
  · left; exact Y.Fw_empty s
  · right; left; rfl
  · right; right; exact Y.Fw_univ s

/-- The full run after a word `u` of image `{∅, A, univ}`: two levels up
to the weights. -/
lemma Sys.two_level {B : ℝ} (hB : Y.Bdd B) (u s : List Bool) {A : Finset ι}
    (hA : Img3 Y u A) (y : ι → ℝ) :
    let z := run (Y.specs (u ++ s)) y
    let T := Y.Fw s A
    let e := 2 * B * ((u.length : ℝ) + s.length)
    (∀ i ∈ T, ∀ j ∈ T, z i ≤ z j + e) ∧ (∀ i ∉ T, ∀ j ∉ T, z i ≤ z j + e) ∧
      (∀ i ∈ T, ∀ j ∉ T, z j ≤ z i + e) := by
  intro z T e
  set z0 := run ((Y.specs (u ++ s)).map Spec.zero) y with hz0
  have hd : ∀ i, |z i - z0 i| ≤ B * ((u.length : ℝ) + s.length) := by
    intro i
    have := run_zero_dist (Y.specs (u ++ s)) (Y.lbdd_specs hB _) y i
    simpa using this
  have hl := Y.lev_full u s hA y
  have hconstT : ∀ i ∈ T, ∀ j ∈ T, z0 i = z0 j := by
    intro i hi j hj
    apply const_of_lev (G := T) _ hi hj
    intro t
    rcases hl t with h | h | h <;> rw [h]
    · left; simp
    · right; show Y.Fw s A ∩ Y.Fw s A = Y.Fw s A; exact Finset.inter_self _
    · right; simp
  have hconstC : ∀ i ∉ T, ∀ j ∉ T, z0 i = z0 j := by
    intro i hi j hj
    apply const_of_lev (G := Finset.univ \ T) _ (by simpa using hi) (by simpa using hj)
    intro t
    rcases hl t with h | h | h <;> rw [h]
    · left; simp
    · left; show Y.Fw s A ∩ (Finset.univ \ Y.Fw s A) = ∅; simp
    · right; simp
  have hord : ∀ i ∈ T, ∀ j ∉ T, z0 j ≤ z0 i := fun i hi j hj => order_of_lev (hl ·) hi hj
  refine ⟨fun i hi j hj => ?_, fun i hi j hj => ?_, fun i hi j hj => ?_⟩
  · have := hconstT i hi j hj
    linarith [(abs_le.mp (hd i)).2, (abs_le.mp (hd j)).1]
  · have := hconstC i hi j hj
    linarith [(abs_le.mp (hd i)).2, (abs_le.mp (hd j)).1]
  · have := hord i hi j hj
    linarith [(abs_le.mp (hd i)).1, (abs_le.mp (hd j)).2]

/-- The decoupled run after `u`: each group is constant up to the
weights. -/
lemma Sys.dgroup_const {B : ℝ} (hB : Y.Bdd B) (u s : List Bool) {A T0 : Finset ι}
    (hA : Img3 Y u A) (hT0 : Y.Fw u T0 = A) (y : ι → ℝ) (g : Bool) :
    ∀ i ∈ gs g (Y.Fw s A), ∀ j ∈ gs g (Y.Fw s A),
      Y.drun T0 (u ++ s) y i ≤ Y.drun T0 (u ++ s) y j + 2 * B * ((u.length : ℝ) + s.length) := by
  intro i hi j hj
  set z0 := run ((Y.dspecs T0 (u ++ s)).map Spec.zero) y with hz0
  have hd : ∀ i, |Y.drun T0 (u ++ s) y i - z0 i| ≤ B * ((u.length : ℝ) + s.length) := by
    intro i
    have := run_zero_dist (Y.dspecs T0 (u ++ s)) (Y.lbdd_dspecs hB _ _) y i
    simpa [Sys.drun] using this
  have hTf : Y.Fw (u ++ s) T0 = Y.Fw s A := by rw [Y.Fw_append, hT0]
  have hc : z0 i = z0 j := by
    apply const_of_lev (G := gs g (Y.Fw s A)) _ hi hj
    intro t
    have hb := Y.brun_dspecs (u ++ s) T0 (lev y t)
    rw [hTf] at hb
    rw [hz0, lev_run_zero]
    set L := brun (Y.dspecs T0 (u ++ s)) (lev y t)
    cases g with
    | true =>
      rw [gs_true]
      rw [hb.1, Y.Fw_append]
      have hsub : Y.Fw u (lev y t ∩ T0) ⊆ A := hT0 ▸ Y.Fw_mono u Finset.inter_subset_right
      rcases hA (lev y t ∩ T0) with h | h | h
      · left; rw [h, Y.Fw_empty]
      · right; rw [h]
      · right; rw [h] at hsub ⊢
        rw [Finset.univ_subset_iff.mp hsub]
    | false =>
      rw [gs_false]
      have hsup : A ⊆ Y.Fw u (lev y t ∪ T0) := hT0 ▸ Y.Fw_mono u Finset.subset_union_right
      have hu : L ∪ Y.Fw s A = Y.Fw s A ∨ L ∪ Y.Fw s A = Finset.univ := by
        rw [hb.2, Y.Fw_append]
        rcases hA (lev y t ∪ T0) with h | h | h
        · rw [h] at hsup ⊢
          rw [Finset.subset_empty.mp hsup]; left; rfl
        · left; rw [h]
        · right; rw [h, Y.Fw_univ]
      rcases hu with h | h
      · left
        ext k
        simp only [Finset.mem_inter, Finset.mem_sdiff, Finset.mem_univ, true_and,
          Finset.notMem_empty, iff_false, not_and, not_not]
        intro hk
        rw [← h]; exact Finset.mem_union_left _ hk
      · right
        ext k
        simp only [Finset.mem_inter, Finset.mem_sdiff, Finset.mem_univ, true_and,
          and_iff_right_iff_imp]
        intro hk
        have : k ∈ L ∪ Y.Fw s A := by rw [h]; exact Finset.mem_univ k
        rcases Finset.mem_union.mp this with h' | h'
        · exact h'
        · exact absurd h' hk
  linarith [(abs_le.mp (hd i)).2, (abs_le.mp (hd j)).1]

/-! ### The phase set (section 3) -/

/-- No word has an image inside `{∅, univ}`. -/
def NoRank2 : Prop :=
  ∀ v : List Bool, ∃ X, Y.Fw v X ≠ ∅ ∧ Y.Fw v X ≠ Finset.univ

lemma Sys.phase_proper {u : List Bool} {A : Finset ι} (hA : Img3 Y u A) (h2 : NoRank2 Y)
    (s : List Bool) : Y.Fw s A ≠ ∅ ∧ Y.Fw s A ≠ Finset.univ := by
  obtain ⟨X, hX1, hX2⟩ := h2 (u ++ s)
  rw [Y.Fw_append] at hX1 hX2
  rcases hA X with h | h | h <;> rw [h] at hX1 hX2
  · exact absurd (Y.Fw_empty s) hX1
  · exact ⟨hX1, hX2⟩
  · exact absurd (Y.Fw_univ s) hX2

lemma Sys.phase_sync {u : List Bool} {A : Finset ι} (hA : Img3 Y u A) (h2 : NoRank2 Y)
    (s : List Bool) : Y.Fw u (Y.Fw s A) = A := by
  rcases hA (Y.Fw s A) with h | h | h
  · exfalso
    obtain ⟨X, hX1, hX2⟩ := h2 (u ++ s ++ u)
    rw [Y.Fw_append, Y.Fw_append] at hX1 hX2
    rcases hA X with h' | h' | h' <;> rw [h'] at hX1 hX2
    · rw [Y.Fw_empty, Y.Fw_empty] at hX1; exact hX1 rfl
    · exact hX1 h
    · rw [Y.Fw_univ, Y.Fw_univ] at hX2; exact hX2 rfl
  · exact h
  · exfalso
    obtain ⟨X, hX1, hX2⟩ := h2 (u ++ s ++ u)
    rw [Y.Fw_append, Y.Fw_append] at hX1 hX2
    rcases hA X with h' | h' | h' <;> rw [h'] at hX1 hX2
    · rw [Y.Fw_empty, Y.Fw_empty] at hX1; exact hX1 rfl
    · exact hX2 h
    · rw [Y.Fw_univ, Y.Fw_univ] at hX2; exact hX2 rfl

open Classical in
/-- The phases reachable from `A`. -/
noncomputable def Sys.Cs (A : Finset ι) : Finset (Finset ι) :=
  Finset.univ.filter fun T => ∃ s : List Bool, Y.Fw s A = T

lemma Sys.mem_Cs {A T : Finset ι} : T ∈ Y.Cs A ↔ ∃ s : List Bool, Y.Fw s A = T := by
  classical
  unfold Sys.Cs
  simp

lemma Sys.self_mem_Cs (A : Finset ι) : A ∈ Y.Cs A := Y.mem_Cs.mpr ⟨[], rfl⟩

lemma Sys.Fw_mem_Cs {A T : Finset ι} (hT : T ∈ Y.Cs A) (v : List Bool) : Y.Fw v T ∈ Y.Cs A := by
  obtain ⟨s, rfl⟩ := Y.mem_Cs.mp hT
  exact Y.mem_Cs.mpr ⟨s ++ v, Y.Fw_append s v A⟩

lemma Sys.gs_nonempty {u : List Bool} {A : Finset ι} (hA : Img3 Y u A) (h2 : NoRank2 Y)
    {T : Finset ι} (hT : T ∈ Y.Cs A) (g : Bool) : (gs g T).Nonempty := by
  obtain ⟨s, rfl⟩ := Y.mem_Cs.mp hT
  have := Y.phase_proper hA h2 s
  cases g
  · rw [gs_false]
    have : ∃ i, i ∉ Y.Fw s A := by
      by_contra hc; push Not at hc; exact this.2 (Finset.eq_univ_iff_forall.mpr hc)
    obtain ⟨i, hi⟩ := this
    exact ⟨i, by simpa using hi⟩
  · rw [gs_true]; exact Finset.nonempty_iff_ne_empty.mpr this.1

/-! ### Envelopes of the restricted runs (section 4) -/

variable {Cs : Finset (Finset ι)} (hne : (Cs ×ˢ (Finset.univ : Finset ι)).Nonempty) (B : ℝ)

/-- The upper envelope of a group over all phases of `Cs`. -/
noncomputable def Sys.envP (g : Bool) (v : List Bool) : ℝ :=
  (Cs ×ˢ (Finset.univ : Finset ι)).sup' hne fun p =>
    if p.2 ∈ gs g (Y.Fw v p.1) then Y.drun p.1 v (fun _ => 0) p.2 else -(B * v.length)

/-- The lower envelope of a group over all phases of `Cs`. -/
noncomputable def Sys.envM (g : Bool) (v : List Bool) : ℝ :=
  (Cs ×ˢ (Finset.univ : Finset ι)).inf' hne fun p =>
    if p.2 ∈ gs g (Y.Fw v p.1) then Y.drun p.1 v (fun _ => 0) p.2 else B * v.length

variable {Y} {B}

lemma Sys.abs_drun_zero (hB : Y.Bdd B) (T : Finset ι) (v : List Bool) (i : ι) :
    |Y.drun T v (fun _ => 0) i| ≤ B * v.length := by
  have := abs_run_zero (Y.dspecs T v) (Y.lbdd_dspecs hB T v) i
  simpa [Sys.drun] using this

lemma Sys.le_envP {g : Bool} {v : List Bool} {T : Finset ι} (hT : T ∈ Cs) {i : ι}
    (hi : i ∈ gs g (Y.Fw v T)) : Y.drun T v (fun _ => 0) i ≤ Y.envP hne B g v := by
  have := Finset.le_sup' (s := Cs ×ˢ (Finset.univ : Finset ι)) (fun p =>
    if p.2 ∈ gs g (Y.Fw v p.1) then Y.drun p.1 v (fun _ => 0) p.2 else -(B * v.length))
    (b := (T, i)) (Finset.mem_product.mpr ⟨hT, Finset.mem_univ i⟩)
  simp only [hi, ↓reduceIte] at this
  exact this

lemma Sys.envM_le {g : Bool} {v : List Bool} {T : Finset ι} (hT : T ∈ Cs) {i : ι}
    (hi : i ∈ gs g (Y.Fw v T)) : Y.envM hne B g v ≤ Y.drun T v (fun _ => 0) i := by
  have := Finset.inf'_le (s := Cs ×ˢ (Finset.univ : Finset ι)) (fun p =>
    if p.2 ∈ gs g (Y.Fw v p.1) then Y.drun p.1 v (fun _ => 0) p.2 else B * v.length)
    (b := (T, i)) (Finset.mem_product.mpr ⟨hT, Finset.mem_univ i⟩)
  simp only [hi, ↓reduceIte] at this
  exact this

lemma Sys.envP_le (hB : Y.Bdd B) (g : Bool) (v : List Bool) :
    Y.envP hne B g v ≤ B * v.length := by
  apply Finset.sup'_le
  intro p _
  split_ifs
  · exact (le_abs_self _).trans (Y.abs_drun_zero hB _ _ _)
  · have : 0 ≤ B * v.length := by
      have := Y.abs_drun_zero hB p.1 v p.2
      linarith [abs_nonneg (Y.drun p.1 v (fun _ => 0) p.2)]
    linarith

lemma Sys.le_envM (hB : Y.Bdd B) (g : Bool) (v : List Bool) :
    -(B * v.length) ≤ Y.envM hne B g v := by
  apply Finset.le_inf'
  intro p _
  split_ifs
  · exact neg_le_of_abs_le (Y.abs_drun_zero hB _ _ _)
  · have : 0 ≤ B * v.length := by
      have := Y.abs_drun_zero hB p.1 v p.2
      linarith [abs_nonneg (Y.drun p.1 v (fun _ => 0) p.2)]
    linarith

lemma Sys.neg_le_envP (hB : Y.Bdd B) (g : Bool) (v : List Bool) :
    -(B * v.length) ≤ Y.envP hne B g v := by
  obtain ⟨p, hp⟩ := id hne
  refine le_trans ?_ (Finset.le_sup' _ hp)
  split_ifs
  · exact neg_le_of_abs_le (Y.abs_drun_zero hB _ _ _)
  · exact le_rfl

lemma Sys.envM_le_B (hB : Y.Bdd B) (g : Bool) (v : List Bool) :
    Y.envM hne B g v ≤ B * v.length := by
  obtain ⟨p, hp⟩ := id hne
  refine le_trans (Finset.inf'_le _ hp) ?_
  split_ifs
  · exact (le_abs_self _).trans (Y.abs_drun_zero hB _ _ _)
  · exact le_rfl

lemma Sys.abs_envP (hB : Y.Bdd B) (g : Bool) (v : List Bool) :
    |Y.envP hne B g v| ≤ B * v.length :=
  abs_le.mpr ⟨Y.neg_le_envP hne hB g v, Y.envP_le hne hB g v⟩

lemma Sys.abs_envM (hB : Y.Bdd B) (g : Bool) (v : List Bool) :
    |Y.envM hne B g v| ≤ B * v.length :=
  abs_le.mpr ⟨Y.le_envM hne hB g v, Y.envM_le_B hne hB g v⟩

lemma Sys.envP_sub (hCs : ∀ T ∈ Cs, ∀ v, Y.Fw v T ∈ Cs) (hB : Y.Bdd B) (g : Bool) (v1 v2 : List Bool) :
    Y.envP hne B g (v1 ++ v2) ≤ Y.envP hne B g v1 + Y.envP hne B g v2 := by
  apply Finset.sup'_le
  intro p hp
  obtain ⟨hT, -⟩ := Finset.mem_product.mp hp
  split_ifs with hi
  · rw [Y.drun_append]
    rw [Y.Fw_append] at hi
    have h1 := Y.drun_le_add g v2 (Y.Fw v1 p.1) (x := Y.drun p.1 v1 (fun _ => 0))
      (y := fun _ => 0) (c := Y.envP hne B g v1)
      (fun j hj => by simpa using Y.le_envP hne hT hj) p.2 hi
    have h2 := Y.le_envP hne (B := B) (hCs p.1 hT v1) hi
    linarith
  · rw [List.length_append, Nat.cast_add]
    linarith [Y.neg_le_envP hne hB g v1, Y.neg_le_envP hne hB g v2]

lemma Sys.envM_sup (hCs : ∀ T ∈ Cs, ∀ v, Y.Fw v T ∈ Cs) (hB : Y.Bdd B) (g : Bool) (v1 v2 : List Bool) :
    Y.envM hne B g v1 + Y.envM hne B g v2 ≤ Y.envM hne B g (v1 ++ v2) := by
  apply Finset.le_inf'
  intro p hp
  obtain ⟨hT, -⟩ := Finset.mem_product.mp hp
  split_ifs with hi
  · rw [Y.drun_append]
    rw [Y.Fw_append] at hi
    have h1 := Y.drun_le_add g v2 (Y.Fw v1 p.1) (x := fun _ => Y.envM hne B g v1)
      (y := Y.drun p.1 v1 (fun _ => 0)) (c := 0)
      (fun j hj => by simpa using Y.envM_le hne hT hj) p.2 hi
    have e := Y.drun_add (Y.Fw v1 p.1) v2 (fun _ => 0) (Y.envM hne B g v1) p.2
    simp only [zero_add] at e
    rw [e] at h1
    have h2 := Y.envM_le hne (B := B) (hCs p.1 hT v1) hi
    linarith
  · rw [List.length_append, Nat.cast_add]
    linarith [Y.envM_le_B hne hB g v1, Y.envM_le_B hne hB g v2]

lemma Sys.envM_le_envP (g : Bool) (hg : ∀ T ∈ Cs, ∀ v, (gs g (Y.Fw v T)).Nonempty)
    (v : List Bool) : Y.envM hne B g v ≤ Y.envP hne B g v := by
  obtain ⟨p, hp⟩ := id hne
  obtain ⟨hT, -⟩ := Finset.mem_product.mp hp
  obtain ⟨i, hi⟩ := hg p.1 hT v
  exact (Y.envM_le hne hT hi).trans (Y.le_envP hne hT hi)

end Groups

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5348 (AF blockCount bw bval ph)

/-! ## Occurrences in fair words, the one-rate case and rank two -/

lemma win_take {a : List Bool} {k k' L : ℕ} (h : k' + L ≤ k) : win (a.take k) k' L = win a k' L := by
  unfold win
  rw [List.drop_take, List.take_take, show min L (k - k') = L by omega]

/-- A long fair word has an occurrence of `u` near each end. -/
lemma ends_short {u : List Bool} (hu : 1 ≤ u.length) :
    ∀ θ : ℝ, 0 < θ → ∃ H : ℕ, 1 ≤ H ∧ ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ, ∀ a : List Bool,
      N0 ≤ a.length → AF H a (e * a.length) →
        ∃ p m s : List Bool, a = p ++ u ++ m ++ u ++ s ∧
          (p.length : ℝ) ≤ θ * a.length ∧ (s.length : ℝ) ≤ θ * a.length := by
  intro θ hθ
  set θ' := min (θ / 2) (1 / 4) with hθ'
  have hθ'0 : 0 < θ' := lt_min (by positivity) (by norm_num)
  have hθ'1 : θ' ≤ θ / 2 := min_le_left _ _
  have hθ'2 : θ' ≤ 1 / 4 := min_le_right _ _
  have hph := Collatz.L5348.ph_pos u.length
  obtain ⟨N1, hN1⟩ := exists_nat_gt (2 / θ)
  refine ⟨u.length, hu, θ' * ph u.length / 2, by positivity, N1 + 4, fun a ha hAF => ?_⟩
  set n := a.length with hn
  have hnr : (N1 : ℝ) + 4 ≤ n := by exact_mod_cast ha
  have hn0 : (0 : ℝ) < n := by
    have : (0 : ℝ) ≤ N1 := Nat.cast_nonneg _
    linarith
  set K := ⌈θ' * n⌉₊ with hK
  have hK1 : θ' * n ≤ K := Nat.le_ceil _
  have hK2 : (K : ℝ) < θ' * n + 1 := Nat.ceil_lt_add_one (by positivity)
  have hKθ : (K : ℝ) ≤ θ * n := by
    have : 2 < θ * N1 := by have := (div_lt_iff₀ hθ).mp hN1; linarith
    have : θ * N1 ≤ θ * n := mul_le_mul_of_nonneg_left (by linarith) hθ.le
    nlinarith
  have h2K : 2 * K ≤ n := by
    have : (2 * K : ℝ) ≤ n := by nlinarith
    exact_mod_cast this
  have hτ : θ' * ph u.length / 2 * n < (K : ℝ) * ph u.length := by
    have : θ' * n * ph u.length ≤ K * ph u.length := mul_le_mul_of_nonneg_right hK1 hph.le
    have : 0 < θ' * n * ph u.length := by positivity
    nlinarith
  have hτ' : θ' * ph u.length / 2 * n < ((K - 0 : ℕ) : ℝ) * ph u.length := by simpa using hτ
  obtain ⟨k1, -, hk1, hw1⟩ := occ hAF hu le_rfl (i := 0) (j := K) (Nat.zero_le _) (by omega) hτ'
  have hτ'' : θ' * ph u.length / 2 * n < ((n - (n - K) : ℕ) : ℝ) * ph u.length := by
    rw [show n - (n - K) = K by omega]; exact hτ
  obtain ⟨k2, hk2a, hk2b, hw2⟩ := occ hAF hu le_rfl (i := n - K) (j := n) (by omega) le_rfl hτ''
  have e2 := split_of_win (a := a) (by omega) hw2
  have hl : (a.take k2).length = k2 := by simp; omega
  have hw1' : win (a.take k2) k1 u.length = u := by rw [win_take (by omega)]; exact hw1
  have e1 := split_of_win (a := a.take k2) (by rw [hl]; omega) hw1'
  refine ⟨(a.take k2).take k1, (a.take k2).drop (k1 + u.length), a.drop (k2 + u.length), ?_, ?_, ?_⟩
  · conv_lhs => rw [e2, e1]
  · have : ((a.take k2).take k1).length ≤ K := by simp; omega
    have : (((a.take k2).take k1).length : ℝ) ≤ K := by exact_mod_cast this
    linarith
  · have : (a.drop (k2 + u.length)).length ≤ K := by simp; omega
    have : ((a.drop (k2 + u.length)).length : ℝ) ≤ K := by exact_mod_cast this
    linarith

section OneRate

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- The conclusion of the rate theorem for a digit system: an automaton
and rates such that every long fair word has readout near its rate. -/
def RateConcl (Y : Sys ι) (p1 : ι → ℝ) (i0 : ι) : Prop :=
  ∃ (σ : Type) (_ : Fintype σ) (A : Collatz.L5348.DFA σ) (ρ : σ → ℝ),
    ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, 1 ≤ H ∧ ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ, ∀ a : List Bool,
      N0 ≤ a.length → AF H a (e * a.length) →
        |grun (Y.specs a) p1 i0 - ρ (A.run a) * a.length| ≤ ε * a.length

omit [DecidableEq ι] in
/-- The one-rate case (sections 1, 2 and 6): if the unfloored spread is
small on long fair words, the floored readout has one rate. -/
theorem one_rate (Y : Sys ι) {B : ℝ} (hB : Y.Bdd B) {p1 : ι → ℝ} (hp1 : ∀ j, 0 ≤ p1 j)
    (i0 : ι)
    (hspread : ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ, ∀ a : List Bool,
      N0 ≤ a.length → AF H a (e * a.length) →
        ∀ i j, run (Y.specs a) (fun _ => 0) i ≤ run (Y.specs a) (fun _ => 0) j + ε * a.length) :
    RateConcl Y p1 i0 := by
  have hne : (Finset.univ : Finset ι).Nonempty := ⟨i0, Finset.mem_univ _⟩
  set FP : List Bool → ℝ := fun a => Finset.univ.sup' hne (run (Y.specs a) (fun _ => 0))
  set FM : List Bool → ℝ := fun a => Finset.univ.inf' hne (run (Y.specs a) (fun _ => 0))
  have hP : ∀ a i, run (Y.specs a) (fun _ => 0) i ≤ FP a :=
    fun a i => Finset.le_sup' (run (Y.specs a) (fun _ => 0)) (Finset.mem_univ i)
  have hM : ∀ a i, FM a ≤ run (Y.specs a) (fun _ => 0) i :=
    fun a i => Finset.inf'_le (run (Y.specs a) (fun _ => 0)) (Finset.mem_univ i)
  have habs : ∀ a i, |run (Y.specs a) (fun _ => 0) i| ≤ B * a.length := by
    intro a i
    have := abs_run_zero (Y.specs a) (Y.lbdd_specs hB a) i
    simpa using this
  have hsub : ∀ a b, FP (a ++ b) ≤ FP a + FP b := by
    intro a b
    apply Finset.sup'_le
    intro i _
    rw [Y.run_specs_append]
    have := run_le_add (Y.specs b) (x := run (Y.specs a) (fun _ => 0)) (y := fun _ => 0)
      (c := FP a) (fun j => by simpa using hP a j) i
    linarith [hP b i]
  have hsup : ∀ a b, FM a + FM b ≤ FM (a ++ b) := by
    intro a b
    apply Finset.le_inf'
    intro i _
    rw [Y.run_specs_append]
    have h1 := run_le_add (Y.specs b) (x := fun _ => FM a) (y := run (Y.specs a) (fun _ => 0))
      (c := 0) (fun j => by simpa using hM a j) i
    have h2 := run_add (Y.specs b) (fun _ => 0) (FM a) i
    simp only [zero_add] at h2
    linarith [hM b i]
  have hle : ∀ a, FM a ≤ FP a := fun a => (hM a i0).trans (hP a i0)
  have hbp : ∀ a, |FP a| ≤ B * a.length := by
    intro a
    obtain ⟨i, -, hi⟩ := Finset.exists_mem_eq_sup' hne (run (Y.specs a) (fun _ => 0))
    show |Finset.univ.sup' hne _| ≤ _
    rw [hi]; exact habs a i
  have hbm : ∀ a, |FM a| ≤ B * a.length := by
    intro a
    obtain ⟨i, -, hi⟩ := Finset.exists_mem_eq_inf' hne (run (Y.specs a) (fun _ => 0))
    show |Finset.univ.inf' hne _| ≤ _
    rw [hi]; exact habs a i
  have hgap : ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ, ∀ a : List Bool,
      N0 ≤ a.length → AF H a (e * a.length) → FP a - FM a ≤ ε * a.length := by
    intro ε hε
    obtain ⟨H, e, he, N0, hN0⟩ := hspread ε hε
    refine ⟨H, e, he, N0, fun a ha hAF => ?_⟩
    obtain ⟨i, -, hi⟩ := Finset.exists_mem_eq_sup' hne (run (Y.specs a) (fun _ => 0))
    obtain ⟨j, -, hj⟩ := Finset.exists_mem_eq_inf' hne (run (Y.specs a) (fun _ => 0))
    have := hN0 a ha hAF i j
    show Finset.univ.sup' hne _ - Finset.univ.inf' hne _ ≤ _
    rw [hi, hj]; linarith
  obtain ⟨γ, hγ⟩ := srl hsub hsup hle hbp hbm hgap
  have huse := use_of_rate hbp hbm hγ
  refine ⟨Unit, inferInstance, ⟨(), fun _ _ => ()⟩, fun _ => max γ 0, fun ε hε => ?_⟩
  obtain ⟨H, hH, e, he, N0, hN0⟩ := huse (ε / 3) (by positivity)
  set P := ∑ j, p1 j with hPdef
  have hP0 : 0 ≤ P := Finset.sum_nonneg fun j _ => hp1 j
  have hPj : ∀ j, p1 j ≤ P := fun j =>
    Finset.single_le_sum (fun k _ => hp1 k) (Finset.mem_univ j)
  obtain ⟨N2, hN2⟩ := exists_nat_gt (3 * P / ε)
  refine ⟨H, hH, e, he, max N0 N2, fun a ha hAF => ?_⟩
  set n : ℝ := (a.length : ℝ) with hn
  have hnN : (N2 : ℝ) ≤ n := by
    show (N2 : ℝ) ≤ (a.length : ℝ); exact_mod_cast (le_max_right N0 N2).trans ha
  have hPn : P ≤ ε / 3 * n := by
    have := (div_lt_iff₀ hε).mp hN2; nlinarith
  have hpre : ∀ k ≤ a.length, ∀ i, γ * k - ε / 3 * n ≤ run (Y.specs (a.take k)) (fun _ => 0) i ∧
      run (Y.specs (a.take k)) (fun _ => 0) i ≤ γ * k + ε / 3 * n := by
    intro k hk i
    have := hN0 a ((le_max_left N0 N2).trans ha) hAF [] (a.take k) (a.drop k)
      (by simp)
    have hlk : ((a.take k).length : ℝ) = k := by simp; omega
    rw [hlk] at this
    exact ⟨this.1.trans (hM _ i), (hP _ i).trans this.2⟩
  have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg _
  have hup := sec1 (Y.specs a) (le_max_right (-γ) 0) p1 (fun _ => 0) (ε / 3 * n + P)
    (fun j => by have := hPj j; linarith)
    (fun k hk i => by
      rw [Y.length_specs] at hk
      have e1 : (Y.specs a).take k = Y.specs (a.take k) := by
        unfold Sys.specs; rw [List.map_take]
      rw [e1]
      have := (hpre k hk i).1
      have : γ * k + max (-γ) 0 * k ≥ 0 := by
        have : (0 : ℝ) ≤ k := Nat.cast_nonneg _
        have : γ + max (-γ) 0 ≥ 0 := by linarith [le_max_left (-γ) 0]
        nlinarith
      linarith) i0
  rw [Y.length_specs] at hup
  have hfull := hpre a.length le_rfl i0
  rw [List.take_length] at hfull
  have hlow1 : run (Y.specs a) (fun _ => 0) i0 ≤ grun (Y.specs a) p1 i0 :=
    (run_mono _ (fun j => hp1 j) i0).trans (run_le_grun _ _ _)
  have hlow2 : 0 ≤ grun (Y.specs a) p1 i0 := grun_nonneg _ hp1 i0
  have hmax : max γ 0 = γ + max (-γ) 0 := by
    rcases le_total γ 0 with h | h
    · rw [max_eq_right h, max_eq_left (by linarith)]; ring
    · rw [max_eq_left h, max_eq_right (by linarith)]; ring
  show |grun (Y.specs a) p1 i0 - max γ 0 * n| ≤ ε * n
  rw [abs_le]
  constructor
  · rcases le_total γ 0 with h | h
    · rw [max_eq_right h]; nlinarith
    · rw [max_eq_left h]; linarith [hfull.1]
  · rw [hmax]; nlinarith

/-- Rank two (section 2): a word of image `{∅, univ}` gives one rate. -/
theorem rank_two (Y : Sys ι) {B : ℝ} (hB : Y.Bdd B) {p1 : ι → ℝ} (hp1 : ∀ j, 0 ≤ p1 j)
    (i0 : ι) {u : List Bool} (hu : 1 ≤ u.length)
    (h2 : ∀ X, Y.Fw u X = ∅ ∨ Y.Fw u X = Finset.univ) : RateConcl Y p1 i0 := by
  have hB0 : 0 ≤ B := (abs_nonneg _).trans (hB true i0 i0)
  apply one_rate Y hB hp1 i0
  intro ε hε
  obtain ⟨H, -, e, he, N0, hN0⟩ := ends_short hu (ε / (4 * (B + 1))) (by positivity)
  obtain ⟨N1, hN1⟩ := exists_nat_gt (4 * (B + 1) * u.length / ε)
  refine ⟨H, e, he, max N0 N1, fun a ha hAF i j => ?_⟩
  obtain ⟨p, m, s, rfl, -, hs⟩ := hN0 a ((le_max_left _ _).trans ha) hAF
  have hA : Img3 Y u ∅ := fun X => by
    rcases h2 X with h | h
    · exact Or.inl h
    · exact Or.inr (Or.inr h)
  have e1 : p ++ u ++ m ++ u ++ s = (p ++ u ++ m) ++ (u ++ s) := by simp
  have key : run (Y.specs (p ++ u ++ m ++ u ++ s)) (fun _ => 0) =
      run (Y.specs (u ++ s)) (run (Y.specs (p ++ u ++ m)) (fun _ => 0)) := by
    rw [e1, Y.run_specs_append]
  rw [key]
  have := (Y.two_level hB u s hA (run (Y.specs (p ++ u ++ m)) (fun _ => 0))).2.1 i
    (by rw [Y.Fw_empty]; exact Finset.notMem_empty i) j
    (by rw [Y.Fw_empty]; exact Finset.notMem_empty j)
  set n : ℝ := ((p ++ u ++ m ++ u ++ s).length : ℝ)
  have hnN : (N1 : ℝ) ≤ n := by
    show (N1 : ℝ) ≤ ((p ++ u ++ m ++ u ++ s).length : ℝ); exact_mod_cast (le_max_right _ _).trans ha
  have h3 : 4 * (B + 1) * u.length ≤ ε * n := by
    have := (div_lt_iff₀ hε).mp hN1; nlinarith
  have h4 : B * s.length ≤ ε / 4 * n := by
    have : B * s.length ≤ (B + 1) * (ε / (4 * (B + 1)) * n) :=
      mul_le_mul (by linarith) hs (Nat.cast_nonneg _) (by linarith)
    have e : (B + 1) * (ε / (4 * (B + 1)) * n) = ε / 4 * n := by field_simp
    linarith
  have h5 : B * u.length ≤ (B + 1) * u.length :=
    mul_le_mul_of_nonneg_right (by linarith) (Nat.cast_nonneg _)
  nlinarith

end OneRate

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5348 (AF blockCount bw bval ph)

/-- A property of all long fair words, for some fairness parameters. -/
def FairEv (P : List Bool → Prop) : Prop :=
  ∃ H : ℕ, 1 ≤ H ∧ ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ, ∀ a : List Bool,
    N0 ≤ a.length → AF H a (e * a.length) → P a

lemma FairEv.and {P Q : List Bool → Prop} (hP : FairEv P) (hQ : FairEv Q) :
    FairEv fun a => P a ∧ Q a := by
  obtain ⟨H1, hH1, e1, he1, N1, h1⟩ := hP
  obtain ⟨H2, hH2, e2, he2, N2, h2⟩ := hQ
  refine ⟨max H1 H2, le_max_of_le_left hH1, min e1 e2, lt_min he1 he2, max N1 N2,
    fun a ha hAF => ⟨h1 a ((le_max_left _ _).trans ha) ?_, h2 a ((le_max_right _ _).trans ha) ?_⟩⟩
  · exact Collatz.L5348.AF.mono (AF.of_le hAF (le_max_left _ _))
      (mul_le_mul_of_nonneg_right (min_le_left _ _) (Nat.cast_nonneg _))
  · exact Collatz.L5348.AF.mono (AF.of_le hAF (le_max_right _ _))
      (mul_le_mul_of_nonneg_right (min_le_right _ _) (Nat.cast_nonneg _))

lemma FairEv.mono {P Q : List Bool → Prop} (hP : FairEv P) (h : ∀ a, P a → Q a) : FairEv Q := by
  obtain ⟨H, hH, e, he, N, h1⟩ := hP
  exact ⟨H, hH, e, he, N, fun a ha hAF => h a (h1 a ha hAF)⟩

/-- `FairEv` with a length bound added. -/
lemma FairEv.long {P : List Bool → Prop} (hP : FairEv P) (N : ℕ) :
    FairEv fun a => N ≤ a.length ∧ P a := by
  obtain ⟨H, hH, e, he, N0, h1⟩ := hP
  exact ⟨H, hH, e, he, max N0 N, fun a ha hAF =>
    ⟨(le_max_right _ _).trans ha, h1 a ((le_max_left _ _).trans ha) hAF⟩⟩

section Rank3

variable {ι : Type} [Fintype ι] [DecidableEq ι] (Y : Sys ι)

lemma Sys.sync {u : List Bool} {A : Finset ι} (hA : Img3 Y u A) (h2 : NoRank2 Y)
    {T : Finset ι} (hT : T ∈ Y.Cs A) : Y.Fw u T = A := by
  obtain ⟨s, rfl⟩ := Y.mem_Cs.mp hT
  exact Y.phase_sync hA h2 s

/-- The weighted restricted runs from two phases, read in one group,
differ by the length of the first `u`, its prefix, the last `u` and its
suffix (section 4). -/
lemma Sys.dgap {B : ℝ} (hB : Y.Bdd B) {u : List Bool} {A : Finset ι} (hA : Img3 Y u A)
    (h2 : NoRank2 Y) (g : Bool) (p m s : List Bool) {T T' : Finset ι} (hT : T ∈ Y.Cs A)
    (hT' : T' ∈ Y.Cs A) {i i' : ι} (hi : i ∈ gs g (Y.Fw s A)) (hi' : i' ∈ gs g (Y.Fw s A)) :
    Y.drun T (p ++ u ++ m ++ u ++ s) (fun _ => 0) i ≤
      Y.drun T' (p ++ u ++ m ++ u ++ s) (fun _ => 0) i' +
        2 * B * ((p.length : ℝ) + u.length) + 2 * B * ((u.length : ℝ) + s.length) := by
  have e1 : p ++ u ++ m ++ u ++ s = (p ++ u) ++ (m ++ u ++ s) := by simp
  have e2 : p ++ u ++ m ++ u ++ s = (p ++ u ++ m) ++ (u ++ s) := by simp
  have hs1 : ∀ T ∈ Y.Cs A, Y.Fw (p ++ u) T = A := fun T hT => by
    rw [Y.Fw_append]; exact Y.sync hA h2 (Y.Fw_mem_Cs hT p)
  have hd1 : ∀ T ∈ Y.Cs A, Y.drun T (p ++ u ++ m ++ u ++ s) (fun _ => 0) =
      Y.drun A (m ++ u ++ s) (Y.drun T (p ++ u) (fun _ => 0)) := fun T hT => by
    rw [e1, Y.drun_append, hs1 T hT]
  have hy : ∀ j, |Y.drun T (p ++ u) (fun _ => 0) j - Y.drun T' (p ++ u) (fun _ => 0) j| ≤
      2 * B * ((p.length : ℝ) + u.length) := by
    intro j
    have h1 := Y.abs_drun_zero hB T (p ++ u) j
    have h2 := Y.abs_drun_zero hB T' (p ++ u) j
    rw [List.length_append, Nat.cast_add] at h1 h2
    calc _ ≤ |Y.drun T (p ++ u) (fun _ => 0) j| + |Y.drun T' (p ++ u) (fun _ => 0) j| :=
          abs_sub _ _
      _ ≤ _ := by linarith
  have hstep1 := run_dist (Y.dspecs A (m ++ u ++ s)) hy i
  have hc1 : Y.drun T (p ++ u ++ m ++ u ++ s) (fun _ => 0) i ≤
      Y.drun T' (p ++ u ++ m ++ u ++ s) (fun _ => 0) i + 2 * B * ((p.length : ℝ) + u.length) := by
    rw [hd1 T hT, hd1 T' hT']
    show run (Y.dspecs A (m ++ u ++ s)) (Y.drun T (p ++ u) fun _ => 0) i ≤
      run (Y.dspecs A (m ++ u ++ s)) (Y.drun T' (p ++ u) fun _ => 0) i + _
    linarith [(abs_le.mp hstep1).2]
  set T0 := Y.Fw (p ++ u ++ m) T' with hT0
  have hT0C : T0 ∈ Y.Cs A := Y.Fw_mem_Cs hT' _
  have hc2 := Y.dgroup_const hB u s hA (Y.sync hA h2 hT0C)
    (Y.drun T' (p ++ u ++ m) (fun _ => 0)) g i hi i' hi'
  have hd2 : Y.drun T' (p ++ u ++ m ++ u ++ s) (fun _ => 0) =
      Y.drun T0 (u ++ s) (Y.drun T' (p ++ u ++ m) (fun _ => 0)) := by
    rw [e2, Y.drun_append]
  rw [hd2] at hc1 ⊢
  linarith

/-- The rate of one group of the restricted runs, uniform over phases
and substrings (sections 1 and 4). -/
theorem Sys.group_rate {B : ℝ} (hB : Y.Bdd B) {u : List Bool} {A : Finset ι}
    (hA : Img3 Y u A) (h2 : NoRank2 Y) (hu : 1 ≤ u.length) (i0 : ι) (g : Bool) :
    ∃ lam : ℝ, ∀ ε : ℝ, 0 < ε → FairEv fun a => ∀ p s q : List Bool, a = p ++ s ++ q →
      ∀ T ∈ Y.Cs A, ∀ i ∈ gs g (Y.Fw s T),
        |Y.drun T s (fun _ => 0) i - lam * s.length| ≤ ε * a.length := by
  have hB0 : 0 ≤ B := (abs_nonneg _).trans (hB true i0 i0)
  have hne : (Y.Cs A ×ˢ (Finset.univ : Finset ι)).Nonempty :=
    ⟨(A, i0), Finset.mem_product.mpr ⟨Y.self_mem_Cs A, Finset.mem_univ _⟩⟩
  have hCs : ∀ T ∈ Y.Cs A, ∀ v, Y.Fw v T ∈ Y.Cs A := fun T hT v => Y.Fw_mem_Cs hT v
  have hg : ∀ T ∈ Y.Cs A, ∀ v, (gs g (Y.Fw v T)).Nonempty :=
    fun T hT v => Y.gs_nonempty hA h2 (hCs T hT v) g
  set fp := Y.envP hne B g
  set fm := Y.envM hne B g
  have hgap1 : ∀ p m s : List Bool, fp (p ++ u ++ m ++ u ++ s) - fm (p ++ u ++ m ++ u ++ s) ≤
      2 * B * ((p.length : ℝ) + u.length) + 2 * B * ((u.length : ℝ) + s.length) := by
    intro p m s
    set a := p ++ u ++ m ++ u ++ s with ha
    have hFa : ∀ T ∈ Y.Cs A, Y.Fw a T = Y.Fw s A := by
      intro T hT
      have e2 : a = (p ++ u ++ m) ++ (u ++ s) := by simp [ha]
      rw [e2, Y.Fw_append, Y.Fw_append, Y.sync hA h2 (hCs T hT _)]
    have h0 : 0 ≤ 2 * B * ((p.length : ℝ) + u.length) + 2 * B * ((u.length : ℝ) + s.length) := by
      positivity
    obtain ⟨⟨T, i⟩, hp, hv⟩ := Finset.exists_mem_eq_sup' hne (fun p =>
      if p.2 ∈ gs g (Y.Fw a p.1) then Y.drun p.1 a (fun _ => 0) p.2 else -(B * a.length))
    obtain ⟨⟨T', i'⟩, hp', hv'⟩ := Finset.exists_mem_eq_inf' hne (fun p =>
      if p.2 ∈ gs g (Y.Fw a p.1) then Y.drun p.1 a (fun _ => 0) p.2 else B * a.length)
    have hT := (Finset.mem_product.mp hp).1
    have hT' := (Finset.mem_product.mp hp').1
    show Y.envP hne B g a - Y.envM hne B g a ≤ _
    by_cases hi : i ∈ gs g (Y.Fw a T)
    · by_cases hi' : i' ∈ gs g (Y.Fw a T')
      · unfold Sys.envP Sys.envM
        rw [hv, hv']
        simp only [hi, hi', ↓reduceIte]
        rw [hFa T hT] at hi
        rw [hFa T' hT'] at hi'
        have := Y.dgap hB hA h2 g p m s hT hT' hi hi'
        linarith
      · have : Y.envM hne B g a = B * a.length := by
          unfold Sys.envM; rw [hv']; simp only [hi', ↓reduceIte]
        rw [this]
        linarith [Y.envP_le hne hB g a]
    · have : Y.envP hne B g a = -(B * a.length) := by
        unfold Sys.envP; rw [hv]; simp only [hi, ↓reduceIte]
      rw [this]
      linarith [Y.le_envM hne hB g a]
  have hgap : ∀ ε : ℝ, 0 < ε → ∃ H : ℕ, ∃ e : ℝ, 0 < e ∧ ∃ N0 : ℕ, ∀ a : List Bool,
      N0 ≤ a.length → AF H a (e * a.length) → fp a - fm a ≤ ε * a.length := by
    intro ε hε
    obtain ⟨H, -, e, he, N0, hN0⟩ := ends_short hu (ε / (8 * (B + 1))) (by positivity)
    obtain ⟨N1, hN1⟩ := exists_nat_gt (8 * (B + 1) * u.length / ε)
    refine ⟨H, e, he, max N0 N1, fun a ha hAF => ?_⟩
    obtain ⟨p, m, s, rfl, hp, hs⟩ := hN0 a ((le_max_left _ _).trans ha) hAF
    have := hgap1 p m s
    set n : ℝ := ((p ++ u ++ m ++ u ++ s).length : ℝ)
    have hnN : (N1 : ℝ) ≤ n := by
      show (N1 : ℝ) ≤ ((p ++ u ++ m ++ u ++ s).length : ℝ)
      exact_mod_cast (le_max_right _ _).trans ha
    have h3 : 8 * (B + 1) * u.length ≤ ε * n := by
      have := (div_lt_iff₀ hε).mp hN1; nlinarith
    have hθ : (B + 1) * (ε / (8 * (B + 1)) * n) = ε / 8 * n := by field_simp
    have h4 : B * p.length ≤ ε / 8 * n := by
      have : B * p.length ≤ (B + 1) * (ε / (8 * (B + 1)) * n) :=
        mul_le_mul (by linarith) hp (Nat.cast_nonneg _) (by linarith)
      linarith
    have h5 : B * s.length ≤ ε / 8 * n := by
      have : B * s.length ≤ (B + 1) * (ε / (8 * (B + 1)) * n) :=
        mul_le_mul (by linarith) hs (Nat.cast_nonneg _) (by linarith)
      linarith
    have h6 : B * u.length ≤ (B + 1) * u.length :=
      mul_le_mul_of_nonneg_right (by linarith) (Nat.cast_nonneg _)
    nlinarith
  have hbp := Y.abs_envP hne hB g
  have hbm := Y.abs_envM hne hB g
  obtain ⟨lam, hlam⟩ := srl (Y.envP_sub hne hCs hB g) (Y.envM_sup hne hCs hB g)
    (Y.envM_le_envP hne g hg) hbp hbm hgap
  refine ⟨lam, fun ε hε => ?_⟩
  obtain ⟨H, hH, e, he, N0, hN0⟩ := use_of_rate hbp hbm hlam ε hε
  refine ⟨H, hH, e, he, N0, fun a ha hAF p s q hpsq T hT i hi => ?_⟩
  have := hN0 a ha hAF p s q hpsq
  have h1 := Y.le_envP hne (B := B) hT hi
  have h2 := Y.envM_le hne (B := B) hT hi
  rw [abs_le]; constructor <;> linarith [this.1, this.2]

end Rank3

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5348 (AF blockCount bw bval ph)

section Ordered

variable {ι : Type} [Fintype ι] [DecidableEq ι] (Y : Sys ι)

lemma take_succ' {a : List Bool} {k : ℕ} (hk : k < a.length) :
    a.take (k + 1) = a.take k ++ [a[k]] := by
  rw [List.take_add_one, List.getElem?_eq_getElem hk]; rfl

lemma Sys.dspecs_take (v : List Bool) :
    ∀ (T : Finset ι) (j : ℕ), (Y.dspecs T v).take j = Y.dspecs T (v.take j) := by
  induction v with
  | nil => intro T j; simp [Sys.dspecs]
  | cons b v ih =>
    intro T j
    cases j with
    | zero => simp [Sys.dspecs]
    | succ j => simp only [Sys.dspecs, List.take_succ_cons, ih]

/-- One letter more along a prefix, for every run in play. -/
lemma Sys.step_facts {a : List Bool} {k : ℕ} (hk : k < a.length) (A : Finset ι)
    (p1 : ι → ℝ) :
    Y.Fw (a.take (k + 1)) A = Y.F a[k] (Y.Fw (a.take k) A) ∧
    Y.drun A (a.take (k + 1)) (fun _ => 0) =
      hstep (Y.dspec (Y.Fw (a.take k) A) a[k]) (Y.drun A (a.take k) (fun _ => 0)) ∧
    run (Y.specs (a.take (k + 1))) (fun _ => 0) =
      hstep (Y.spec a[k]) (run (Y.specs (a.take k)) (fun _ => 0)) ∧
    grun (Y.specs (a.take (k + 1))) p1 = gstep (Y.spec a[k]) (grun (Y.specs (a.take k)) p1) ∧
    grun (Y.dspecs A (a.take (k + 1))) p1 =
      gstep (Y.dspec (Y.Fw (a.take k) A) a[k]) (grun (Y.dspecs A (a.take k)) p1) := by
  rw [take_succ' hk]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [Y.Fw_append]; rfl
  · rw [Y.drun_append]; rfl
  · rw [Y.run_specs_append]; rfl
  · rw [Y.grun_specs_append]; rfl
  · rw [Y.dspecs_append, grun_append]; rfl

/-- The ordered case (section 5), deterministically on one word whose
restricted runs follow their rates within `E` on every prefix. -/
lemma Sys.ordered_bound {B : ℝ} (hB : Y.Bdd B) (A : Finset ι) (a : List Bool)
    {lh ll E P : ℝ} (hord : ll ≤ lh) (hE : 0 ≤ E) {p1 : ι → ℝ} (hp1 : ∀ j, 0 ≤ p1 j)
    (hP : ∀ j, p1 j ≤ P)
    (hhi : ∀ k ≤ a.length, ∀ i ∈ Y.Fw (a.take k) A,
      |Y.drun A (a.take k) (fun _ => 0) i - lh * k| ≤ E)
    (hlo : ∀ k ≤ a.length, ∀ i ∉ Y.Fw (a.take k) A,
      |Y.drun A (a.take k) (fun _ => 0) i - ll * k| ≤ E) (i : ι) :
    |grun (Y.specs a) p1 i -
        (if i ∈ Y.Fw a A then max lh 0 else max ll 0) * a.length| ≤
      6 * E + 2 * B + P + |lh| := by
  have hB0 : 0 ≤ B := (abs_nonneg _).trans (hB true i i)
  have hP0 : 0 ≤ P := (hp1 i).trans (hP i)
  set n := a.length with hn
  set T : ℕ → Finset ι := fun k => Y.Fw (a.take k) A with hTdef
  set d : ℕ → ι → ℝ := fun k => Y.drun A (a.take k) (fun _ => 0) with hddef
  set hr : ℕ → ι → ℝ := fun k => run (Y.specs (a.take k)) (fun _ => 0) with hhdef
  set x : ℕ → ι → ℝ := fun k => grun (Y.specs (a.take k)) p1 with hxdef
  set ee : ℕ → ι → ℝ := fun k => grun (Y.dspecs A (a.take k)) p1 with heedef
  set aL := max (-ll) 0 with haL
  set aH := max (-lh) 0 with haH
  have haL0 : 0 ≤ aL := le_max_right _ _
  have haH0 : 0 ≤ aH := le_max_right _ _
  have hrL : ll + aL = max ll 0 := by
    rw [haL]
    rcases le_total ll 0 with h | h
    · rw [max_eq_left (by linarith : (0 : ℝ) ≤ -ll), max_eq_right h]; ring
    · rw [max_eq_right (by linarith : -ll ≤ 0), max_eq_left h]; ring
  have hrH : lh + aH = max lh 0 := by
    rw [haH]
    rcases le_total lh 0 with h | h
    · rw [max_eq_left (by linarith : (0 : ℝ) ≤ -lh), max_eq_right h]; ring
    · rw [max_eq_right (by linarith : -lh ≤ 0), max_eq_left h]; ring
  have hrr : max ll 0 ≤ max lh 0 := max_le_max hord le_rfl
  have hT0 : T 0 = A := by simp [hTdef, Sys.Fw_nil]
  -- lower bounds on all coordinates of the restricted run
  have hdlow : ∀ k ≤ n, ∀ j, ll * k - E ≤ d k j := by
    intro k hk j
    by_cases hj : j ∈ T k
    · have := abs_le.mp (hhi k hk j hj)
      have : ll * (k : ℝ) ≤ lh * k := mul_le_mul_of_nonneg_right hord (Nat.cast_nonneg _)
      show ll * k - E ≤ Y.drun A (a.take k) (fun _ => 0) j
      linarith
    · have := abs_le.mp (hlo k hk j hj)
      show ll * k - E ≤ Y.drun A (a.take k) (fun _ => 0) j
      linarith
  -- (C1) lower coordinates of the readout lie below the restricted floored run
  have C1 : ∀ k ≤ n, ∀ i ∉ T k, x k i ≤ ee k i := by
    intro k
    induction k with
    | zero => intro _ i _; exact le_rfl
    | succ k ih =>
      intro hk i hi
      have hk' : k < a.length := by omega
      obtain ⟨sT, -, -, sx, se⟩ := Y.step_facts hk' A p1
      have hi' : i ∉ Y.F a[k] (T k) := by rw [← sT]; exact hi
      show grun (Y.specs (a.take (k + 1))) p1 i ≤ grun (Y.dspecs A (a.take (k + 1))) p1 i
      rw [sx, se]
      unfold gstep
      apply max_le_max le_rfl
      refine (Y.full_le_dstep hi' _).trans (hstep_le_of _ i fun j hj => ?_)
      have := Y.dS_sub false (mem_gs_false.mpr hi') j hj
      exact ih (by omega) j (mem_gs_false.mp this)
  -- (C2) upper coordinates of the unfloored run lie above the restricted run
  have C2 : ∀ k ≤ n, ∀ i ∈ T k, d k i ≤ hr k i := by
    intro k
    induction k with
    | zero => intro _ i _; exact le_rfl
    | succ k ih =>
      intro hk i hi
      have hk' : k < a.length := by omega
      obtain ⟨sT, sd, sh, -, -⟩ := Y.step_facts hk' A p1
      have hi' : i ∈ Y.F a[k] (T k) := by rw [← sT]; exact hi
      show Y.drun A (a.take (k + 1)) (fun _ => 0) i ≤ run (Y.specs (a.take (k + 1))) (fun _ => 0) i
      rw [sd, sh]
      refine (hstep_le_of _ i fun j hj => ?_).trans (Y.dstep_le_full hi' _)
      have := Y.dS_sub true (mem_gs_true.mpr hi') j hj
      exact ih (by omega) j (mem_gs_true.mp this)
  -- (C5) the restricted floored run, by section 1
  have C5 : ∀ k ≤ n, ∀ i, ee k i ≤ d k i + aL * k + (E + P) := by
    intro k hk i
    have := sec1 (Y.dspecs A (a.take k)) haL0 p1 (fun _ => 0) (E + P)
      (fun j => by have := hP j; linarith)
      (fun j hj i => by
        rw [Y.length_dspecs, List.length_take] at hj
        rw [Y.dspecs_take, List.take_take]
        have hjk : min j k = j := by omega
        rw [hjk]
        have h1 := hdlow j (by omega) i
        have : ll * j + aL * j ≥ 0 := by
          have : (0 : ℝ) ≤ j := Nat.cast_nonneg _
          nlinarith [le_max_left (-ll) 0]
        show 0 ≤ Y.drun A (a.take j) (fun _ => 0) i + aL * j + (E + P)
        linarith) i
    rw [Y.length_dspecs, List.length_take, show min k a.length = k by omega] at this
    exact this
  have hxlo : ∀ k ≤ n, ∀ j ∉ T k, x k j ≤ max ll 0 * k + 2 * E + P := by
    intro k hk j hj
    have h1 := C1 k hk j hj
    have h2 := C5 k hk j
    have h3 := abs_le.mp (hlo k hk j hj)
    have : d k j ≤ ll * k + E := by show Y.drun A (a.take k) (fun _ => 0) j ≤ _; linarith
    rw [← hrL]
    linarith
  -- (C3) upper coordinates of the readout
  set c := 3 * E + B + P with hc
  have C3 : ∀ k ≤ n, ∀ i ∈ T k, x k i ≤ d k i + aH * k + c := by
    intro k
    induction k with
    | zero =>
      intro _ i _
      show p1 i ≤ Y.drun A (a.take 0) (fun _ => 0) i + aH * ((0 : ℕ) : ℝ) + c
      simp only [List.take_zero, Nat.cast_zero, mul_zero, add_zero]
      show p1 i ≤ 0 + c
      have := hP i; linarith
    | succ k ih =>
      intro hk i hi
      have hk' : k < a.length := by omega
      obtain ⟨sT, sd, -, sx, -⟩ := Y.step_facts hk' A p1
      have hi' : i ∈ Y.F a[k] (T k) := by rw [← sT]; exact hi
      have hdk1 := abs_le.mp (hhi (k + 1) hk i hi)
      have hM := Y.full_le_max hB hi' (x := x k) (M := max ll 0 * k + 2 * E + P)
        (fun j hj => hxlo k (by omega) j hj)
      have hD : hstep (Y.dspec (T k) a[k]) (x k) i ≤
          hstep (Y.dspec (T k) a[k]) (fun j => d k j + (aH * k + c)) i :=
        hstep_le_of _ i fun j hj => by
          have := Y.dS_sub true (mem_gs_true.mpr hi') j hj
          have := ih (by omega) j (mem_gs_true.mp this)
          linarith
      rw [hstep_add] at hD
      have hdd : hstep (Y.dspec (T k) a[k]) (d k) i = d (k + 1) i := by
        show _ = Y.drun A (a.take (k + 1)) (fun _ => 0) i
        rw [sd]
      rw [hdd] at hD
      show grun (Y.specs (a.take (k + 1))) p1 i ≤
        Y.drun A (a.take (k + 1)) (fun _ => 0) i + aH * ((k + 1 : ℕ) : ℝ) + c
      rw [sx]
      push_cast
      have hk0 : (0 : ℝ) ≤ k := Nat.cast_nonneg _
      have hz : max ll 0 * k + 2 * E + P + B ≤
          Y.drun A (a.take (k + 1)) (fun _ => 0) i + aH * (k + 1) + c := by
        have : max ll 0 * (k : ℝ) ≤ max lh 0 * (k + 1) := by
          have : max ll 0 * (k : ℝ) ≤ max lh 0 * k := mul_le_mul_of_nonneg_right hrr hk0
          have : (0 : ℝ) ≤ max lh 0 := le_max_right _ _
          nlinarith
        push_cast at hdk1
        rw [← hrH] at this
        nlinarith
      have hz0 : 0 ≤ Y.drun A (a.take (k + 1)) (fun _ => 0) i + aH * (k + 1) + c := by
        push_cast at hdk1
        have : lh * ((k : ℝ) + 1) + aH * (k + 1) ≥ 0 := by
          nlinarith [le_max_left (-lh) 0]
        linarith
      unfold gstep
      apply max_le hz0
      refine hM.trans (max_le ?_ hz)
      have : aH * (k : ℝ) ≤ aH * (k + 1) := by nlinarith
      show hstep (Y.dspec (Y.Fw (a.take k) A) a[k]) (x k) i ≤ _
      have : d (k + 1) i = Y.drun A (a.take (k + 1)) (fun _ => 0) i := rfl
      linarith
  -- (C4) lower coordinates of the unfloored run
  set c2 := 2 * E + B + |lh| with hc2
  have C4 : ∀ k ≤ n, ∀ i ∉ T k, d k i - c2 ≤ hr k i := by
    intro k
    induction k with
    | zero =>
      intro _ i _
      show Y.drun A (a.take 0) (fun _ => 0) i - c2 ≤ run (Y.specs (a.take 0)) (fun _ => 0) i
      simp only [List.take_zero]
      show (0 : ℝ) - c2 ≤ 0
      have : 0 ≤ c2 := by positivity
      linarith
    | succ k ih =>
      intro hk i hi
      have hk' : k < a.length := by omega
      obtain ⟨sT, sd, sh, -, -⟩ := Y.step_facts hk' A p1
      have hi' : i ∉ Y.F a[k] (T k) := by rw [← sT]; exact hi
      have hm := Y.min_le_full hB hi' (x := hr k) (m := lh * k - E)
        (fun j hj => by
          have h1 := C2 k (by omega) j hj
          have h2 := abs_le.mp (hhi k (by omega) j hj)
          have : lh * k - E ≤ d k j := by show _ ≤ Y.drun A (a.take k) (fun _ => 0) j; linarith
          linarith)
      have hD : hstep (Y.dspec (T k) a[k]) (fun j => d k j + -c2) i ≤
          hstep (Y.dspec (T k) a[k]) (hr k) i :=
        hstep_le_of _ i fun j hj => by
          have := Y.dS_sub false (mem_gs_false.mpr hi') j hj
          have := ih (by omega) j (mem_gs_false.mp this)
          linarith
      rw [hstep_add] at hD
      have hdd : hstep (Y.dspec (T k) a[k]) (d k) i = d (k + 1) i := by
        show _ = Y.drun A (a.take (k + 1)) (fun _ => 0) i
        rw [sd]
      rw [hdd] at hD
      have hdk1 := abs_le.mp (hlo (k + 1) hk i hi)
      show Y.drun A (a.take (k + 1)) (fun _ => 0) i - c2 ≤ run (Y.specs (a.take (k + 1))) (fun _ => 0) i
      rw [sh]
      refine le_trans ?_ hm
      apply le_min
      · have : d (k + 1) i = Y.drun A (a.take (k + 1)) (fun _ => 0) i := rfl
        linarith
      · push_cast at hdk1
        have : ll * ((k : ℝ) + 1) ≤ lh * (k + 1) :=
          mul_le_mul_of_nonneg_right hord (by positivity)
        have : lh * ((k : ℝ) + 1) ≤ lh * k + |lh| := by
          have := le_abs_self lh; nlinarith
        rw [hc2]
        linarith
  -- the readout
  have hx0 : 0 ≤ x n i := grun_nonneg _ hp1 i
  have hxh : hr n i ≤ x n i :=
    (run_mono _ (fun j => hp1 j) i).trans (run_le_grun _ _ _)
  have han : a.take n = a := List.take_length
  have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg _
  have hxn : x n i = grun (Y.specs a) p1 i := by show grun (Y.specs (a.take n)) p1 i = _; rw [han]
  have hTn : T n = Y.Fw a A := by show Y.Fw (a.take n) A = _; rw [han]
  rw [← hxn, ← hTn]
  have hlhab := le_abs_self lh
  have hlhab' := neg_abs_le lh
  split_ifs with hiT
  · have h1 := C3 n le_rfl i hiT
    have h2 := C2 n le_rfl i hiT
    have h3 := abs_le.mp (hhi n le_rfl i hiT)
    have h3' : lh * n - E ≤ d n i ∧ d n i ≤ lh * n + E := by
      constructor <;> (show _ ≤ _ ; simp only [hddef]; linarith)
    rw [abs_le]
    constructor
    · rcases le_total lh 0 with hl | hl
      · rw [max_eq_right hl]; nlinarith
      · rw [max_eq_left hl]; linarith
    · rw [← hrH]; linarith
  · have h1 := hxlo n le_rfl i hiT
    have h2 := C4 n le_rfl i hiT
    have h3 := abs_le.mp (hlo n le_rfl i hiT)
    have h3' : ll * n - E ≤ d n i := by simp only [hddef]; linarith
    rw [abs_le]
    constructor
    · rcases le_total ll 0 with hl | hl
      · rw [max_eq_right hl]; nlinarith
      · rw [max_eq_left hl]; rw [hc2] at h2; linarith
    · linarith

end Ordered

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5348 (AF blockCount bw bval ph)

section Reversed

variable {ι : Type} [Fintype ι] [DecidableEq ι] (Y : Sys ι)

/-- The estimate of one group of the restricted runs on all substrings. -/
def Sys.GE (A : Finset ι) (g : Bool) (lam ε : ℝ) (a : List Bool) : Prop :=
  ∀ p s q : List Bool, a = p ++ s ++ q → ∀ T ∈ Y.Cs A, ∀ i ∈ gs g (Y.Fw s T),
    |Y.drun T s (fun _ => 0) i - lam * s.length| ≤ ε * a.length

/-- The ordered case (section 5): two rates read by the phase automaton. -/
theorem Sys.ordered_rate {B : ℝ} (hB : Y.Bdd B) (A : Finset ι) {p1 : ι → ℝ}
    (hp1 : ∀ j, 0 ≤ p1 j) (i0 : ι) {lh ll : ℝ} (hlh : ∀ ε : ℝ, 0 < ε → FairEv (Y.GE A true lh ε))
    (hll : ∀ ε : ℝ, 0 < ε → FairEv (Y.GE A false ll ε)) (hord : ll ≤ lh) :
    RateConcl Y p1 i0 := by
  have hB0 : 0 ≤ B := (abs_nonneg _).trans (hB true i0 i0)
  refine ⟨Finset ι, inferInstance, ⟨A, fun T b => Y.F b T⟩,
    fun T => if i0 ∈ T then max lh 0 else max ll 0, fun ε hε => ?_⟩
  set P := ∑ j, p1 j with hPdef
  have hP0 : 0 ≤ P := Finset.sum_nonneg fun j _ => hp1 j
  have hPj : ∀ j, p1 j ≤ P := fun j =>
    Finset.single_le_sum (fun k _ => hp1 k) (Finset.mem_univ j)
  obtain ⟨N, hN⟩ := exists_nat_gt (2 * (2 * B + P + |lh|) / ε)
  obtain ⟨H, hH, e, he, N0, hN0⟩ :=
    ((hlh (ε / 12) (by positivity)).and (hll (ε / 12) (by positivity))).long N
  refine ⟨H, hH, e, he, N0, fun a ha hAF => ?_⟩
  obtain ⟨hNa, hhi, hlo⟩ := hN0 a ha hAF
  have hpre : ∀ g lam, Y.GE A g lam (ε / 12) a → ∀ k ≤ a.length, ∀ i ∈ gs g (Y.Fw (a.take k) A),
      |Y.drun A (a.take k) (fun _ => 0) i - lam * k| ≤ ε / 12 * a.length := by
    intro g lam hg k hk i hi
    have := hg [] (a.take k) (a.drop k) (by simp) A (Y.self_mem_Cs A) i hi
    rwa [List.length_take, show min k a.length = k by omega] at this
  have hb := Y.ordered_bound hB A a hord (E := ε / 12 * a.length) (by positivity) hp1 hPj
    (fun k hk i hi => hpre true lh hhi k hk i (mem_gs_true.mpr hi))
    (fun k hk i hi => hpre false ll hlo k hk i (mem_gs_false.mpr hi)) i0
  have hrun : (⟨A, fun T b => Y.F b T⟩ : Collatz.L5348.DFA (Finset ι)).run a = Y.Fw a A := rfl
  rw [hrun]
  have hn : (N : ℝ) ≤ a.length := by exact_mod_cast hNa
  have : 2 * (2 * B + P + |lh|) ≤ ε * a.length := by
    have := (div_lt_iff₀ hε).mp hN; nlinarith
  linarith

/-- (S5) Separated groups evolve by the decoupled step. -/
lemma Sys.sep_step {B : ℝ} (hB : Y.Bdd B) {T : Finset ι} {x : ι → ℝ} {M m : ℝ}
    (hM : ∀ j, j ∉ T → x j ≤ M) (hm : ∀ j ∈ T, m ≤ x j) (hMm : M + 2 * B < m) (b : Bool)
    (i : ι) : hstep (Y.spec b) x i = hstep (Y.dspec T b) x i := by
  have hBd : (Y.dspec T b).Bdd B := fun i j => hB b i j
  by_cases hi : i ∈ Y.F b T
  · have h1 := Y.full_le_max hB hi hM
    have h2 := Y.dstep_le_full hi x
    have h3 : m - B ≤ hstep (Y.dspec T b) x i :=
      le_hstep_of_le _ hBd i fun j hj => hm j (mem_gs_true.mp (Y.dS_sub true (mem_gs_true.mpr hi) j hj))
    rw [max_eq_left (by linarith)] at h1
    exact le_antisymm h1 h2
  · have h1 := Y.min_le_full hB hi hm
    have h2 := Y.full_le_dstep hi x
    have h3 : hstep (Y.dspec T b) x i ≤ M + B :=
      hstep_le_of_le _ hBd i fun j hj =>
        hM j (mem_gs_false.mp (Y.dS_sub false (mem_gs_false.mpr hi) j hj))
    rw [min_eq_left (by linarith)] at h1
    exact le_antisymm h2 h1

omit [Fintype ι] [DecidableEq ι] in
/-- One step widens the spread by at most `2B`. -/
lemma hstep_spread (s : Spec ι) {B : ℝ} (hB : s.Bdd B) {x : ι → ℝ} {Δ : ℝ}
    (h : ∀ i j, x i ≤ x j + Δ) (i j : ι) : hstep s x i ≤ hstep s x j + Δ + 2 * B := by
  obtain ⟨k, hk, e⟩ := rowV_mem (s.op j) (s.S j) (s.hS j) fun l => x l + s.w j l
  have h1 : hstep s x j = x k + s.w j k := e
  have h2 := hstep_le_of_le s hB i (M := x k + Δ) fun l _ => h l k
  have := (abs_le.mp (hB j k)).1
  linarith

/-- The reversed case (section 6), deterministically on one word: the
unfloored spread is small. -/
lemma Sys.reversed_bound {B : ℝ} (hB : Y.Bdd B) {u : List Bool} {A : Finset ι}
    (hA : Img3 Y u A) (h2 : NoRank2 Y) (a : List Bool) {lh ll E : ℝ} (hrev : lh ≤ ll)
    (hE : 0 ≤ E) {K : ℕ} (hKn : K ≤ a.length)
    (hocc : ∀ k, K ≤ k → k ≤ a.length → ∃ p s, a.take k = p ++ u ++ s ∧ s.length ≤ K)
    (hhi : ∀ s0 ≤ a.length, ∀ T ∈ Y.Cs A, ∀ i ∈ Y.Fw (a.drop s0) T,
      |Y.drun T (a.drop s0) (fun _ => 0) i - lh * (a.drop s0).length| ≤ E)
    (hlo : ∀ s0 ≤ a.length, ∀ T ∈ Y.Cs A, ∀ i ∉ Y.Fw (a.drop s0) T,
      |Y.drun T (a.drop s0) (fun _ => 0) i - ll * (a.drop s0).length| ≤ E) (i j : ι) :
    run (Y.specs a) (fun _ => 0) i ≤ run (Y.specs a) (fun _ => 0) j +
      (2 * E + 2 * (2 * B * K + 2 * (2 * B * (u.length + K)) + 4 * B)) := by
  classical
  have hB0 : 0 ≤ B := (abs_nonneg _).trans (hB true i i)
  set n := a.length with hn
  set T : ℕ → Finset ι := fun k => Y.Fw (a.take k) A with hTdef
  set hr : ℕ → ι → ℝ := fun k => run (Y.specs (a.take k)) (fun _ => 0) with hhdef
  set e2 : ℝ := 2 * B * (u.length + K) with he2
  set Q : ℝ := 2 * B * K + 2 * e2 + 4 * B with hQ
  have he20 : 0 ≤ e2 := by positivity
  have hTC : ∀ k, T k ∈ Y.Cs A := fun k => Y.Fw_mem_Cs (Y.self_mem_Cs A) _
  -- (R1) two levels at every time after `K`
  have R1 : ∀ k, K ≤ k → k ≤ n →
      (∀ i ∈ T k, ∀ j ∈ T k, hr k i ≤ hr k j + e2) ∧ (∀ i ∉ T k, ∀ j ∉ T k, hr k i ≤ hr k j + e2) ∧
        (∀ i ∈ T k, ∀ j ∉ T k, hr k j ≤ hr k i + e2) := by
    intro k hk1 hk2
    obtain ⟨p, s, hps, hs⟩ := hocc k hk1 hk2
    have hTk : T k = Y.Fw s A := by
      show Y.Fw (a.take k) A = _
      rw [hps, Y.Fw_append, Y.Fw_append, Y.sync hA h2 (Y.Fw_mem_Cs (Y.self_mem_Cs A) p)]
    have hhk : hr k = run (Y.specs (u ++ s)) (run (Y.specs p) (fun _ => 0)) := by
      show run (Y.specs (a.take k)) (fun _ => 0) = _
      rw [hps, List.append_assoc, Y.run_specs_append]
    have hes : 2 * B * ((u.length : ℝ) + s.length) ≤ e2 := by
      have : (s.length : ℝ) ≤ K := by exact_mod_cast hs
      rw [he2]; nlinarith
    obtain ⟨t1, t2, t3⟩ := Y.two_level hB u s hA (run (Y.specs p) (fun _ => 0))
    rw [hTk, hhk]
    exact ⟨fun i hi j hj => (t1 i hi j hj).trans (by linarith),
      fun i hi j hj => (t2 i hi j hj).trans (by linarith),
      fun i hi j hj => (t3 i hi j hj).trans (by linarith)⟩
  have hTne : ∀ k, (T k).Nonempty := fun k => by
    have := Y.gs_nonempty hA h2 (hTC k) true; rwa [gs_true] at this
  have hTcne : ∀ k, ∃ j, j ∉ T k := fun k => by
    obtain ⟨j, hj⟩ := Y.gs_nonempty hA h2 (hTC k) false
    exact ⟨j, mem_gs_false.mp hj⟩
  -- separation
  let Sep : ℕ → Prop := fun k => ∃ M m : ℝ, M + 2 * B < m ∧ (∀ j, j ∉ T k → hr k j ≤ M) ∧
    (∀ j ∈ T k, m ≤ hr k j)
  -- (R2) without separation the spread is small
  have R2 : ∀ k, K ≤ k → k ≤ n → ¬ Sep k → ∀ i j, hr k i ≤ hr k j + (2 * e2 + 2 * B) := by
    intro k hk1 hk2 hns i j
    obtain ⟨t1, t2, t3⟩ := R1 k hk1 hk2
    obtain ⟨iT, hiT, hmin⟩ := Finset.exists_min_image (T k) (hr k) (hTne k)
    obtain ⟨j0, hj0⟩ := hTcne k
    have hCne : (Finset.univ.filter fun j => j ∉ T k).Nonempty := ⟨j0, by simpa using hj0⟩
    obtain ⟨jC, hjC, hmax⟩ := Finset.exists_max_image _ (hr k) hCne
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hjC hmax
    have hle : hr k iT ≤ hr k jC + 2 * B := by
      by_contra hc
      push Not at hc
      exact hns ⟨hr k jC, hr k iT, hc, fun j hj => hmax j hj, fun j hj => hmin j hj⟩
    have hup : hr k i ≤ hr k iT + e2 := by
      by_cases hi : i ∈ T k
      · exact t1 i hi iT hiT
      · exact t3 iT hiT i hi
    have hlo' : hr k iT - 2 * B - e2 ≤ hr k j := by
      by_cases hj : j ∈ T k
      · have := hmin j hj; linarith
      · have := t2 jC hjC j hj; linarith
    linarith
  -- (R3) separated steps are decoupled
  have R3 : ∀ k, (hk : k < n) → Sep k → hr (k + 1) = hstep (Y.dspec (T k) a[k]) (hr k) := by
    intro k hk hsep
    obtain ⟨M, m, hMm, hM, hm⟩ := hsep
    obtain ⟨-, -, sh, -, -⟩ := Y.step_facts hk A (fun _ => 0)
    funext i
    show run (Y.specs (a.take (k + 1))) (fun _ => 0) i = _
    rw [sh]
    exact Y.sep_step hB hM hm hMm a[k] i
  -- (R4) evolution after the last unseparated time
  have R4 : ∀ s0, s0 ≤ n → ∀ k, s0 ≤ k → k ≤ n → (∀ j, s0 ≤ j → j < k → Sep j) →
      hr k = Y.drun (T s0) ((a.drop s0).take (k - s0)) (hr s0) := by
    intro s0 hs0 k
    induction k with
    | zero =>
      intro h0 _ _
      have : s0 = 0 := by omega
      subst this
      rw [Nat.sub_self, List.take_zero]; rfl
    | succ k ih =>
      intro hk1 hk2 hsep
      rcases Nat.eq_or_lt_of_le hk1 with h | h
      · rw [← h, Nat.sub_self, List.take_zero]; rfl
      have hk' : k < n := by omega
      have ihk := ih (by omega) (by omega) fun j h1 h2 => hsep j h1 (by omega)
      rw [R3 k hk' (hsep k (by omega) (by omega)), ihk]
      have hlen : k - s0 < (a.drop s0).length := by simp; omega
      have ht := take_succ' hlen
      rw [show k + 1 - s0 = k - s0 + 1 by omega, ht, Y.drun_append]
      have hget : (a.drop s0)[k - s0] = a[k] := by
        rw [List.getElem_drop]; congr 1; omega
      have hTk : Y.Fw ((a.drop s0).take (k - s0)) (T s0) = T k := by
        show Y.Fw _ (Y.Fw (a.take s0) A) = Y.Fw (a.take k) A
        rw [← Y.Fw_append, ← List.take_add, show s0 + (k - s0) = k by omega]
      rw [hget, hTk]
      rfl
  -- (R5) a separated stretch to the end starting from small spread
  have R5 : ∃ s0, K ≤ s0 ∧ s0 ≤ n ∧ (∀ j, s0 ≤ j → j < n → Sep j) ∧
      ∀ i j, hr s0 i ≤ hr s0 j + Q := by
    by_cases hbad : ((Finset.Ico K n).filter fun j => ¬ Sep j).Nonempty
    · set ks := ((Finset.Ico K n).filter fun j => ¬ Sep j).max' hbad
      have hks := Finset.max'_mem _ hbad
      simp only [Finset.mem_filter, Finset.mem_Ico] at hks
      refine ⟨ks + 1, by omega, by omega, fun j h1 h2 => ?_, fun i j => ?_⟩
      · by_contra hj
        have : j ≤ ks := Finset.le_max' _ j (by simp only [Finset.mem_filter, Finset.mem_Ico]; exact ⟨⟨by omega, h2⟩, hj⟩)
        omega
      · have hsp := R2 ks hks.1.1 hks.1.2.le hks.2
        obtain ⟨-, -, sh, -, -⟩ := Y.step_facts hks.1.2 A (fun _ => 0)
        have := hstep_spread (Y.spec a[ks]) (fun i j => hB a[ks] i j) hsp i j
        show run (Y.specs (a.take (ks + 1))) (fun _ => 0) i ≤
          run (Y.specs (a.take (ks + 1))) (fun _ => 0) j + Q
        rw [sh]
        have : 0 ≤ 2 * B * (K : ℝ) := by positivity
        rw [hQ]; linarith
    · refine ⟨K, le_rfl, hKn, fun j h1 h2 => ?_, fun i j => ?_⟩
      · by_contra hj
        exact hbad ⟨j, by simp only [Finset.mem_filter, Finset.mem_Ico]; exact ⟨⟨h1, h2⟩, hj⟩⟩
      · have hl : (Y.specs (a.take K)).length = K := by simp; omega
        have h1 := abs_run_zero (Y.specs (a.take K)) (Y.lbdd_specs hB _) i
        have h2 := abs_run_zero (Y.specs (a.take K)) (Y.lbdd_specs hB _) j
        rw [hl] at h1 h2
        show run (Y.specs (a.take K)) (fun _ => 0) i ≤ run (Y.specs (a.take K)) (fun _ => 0) j + Q
        have : 0 ≤ 2 * e2 + 4 * B := by positivity
        rw [hQ]
        linarith [(abs_le.mp h1).2, (abs_le.mp h2).1]
  -- (R6) the end
  have han : a.take n = a := List.take_length
  have hhn : run (Y.specs a) (fun _ => 0) = hr n := by
    show _ = run (Y.specs (a.take n)) (fun _ => 0); rw [han]
  rw [hhn]
  have hQ0 : 0 ≤ Q := by positivity
  by_cases hsn : Sep n
  · obtain ⟨s0, hs1, hs2, hsep, hsp⟩ := R5
    obtain ⟨M, m, hMm, hM, hm⟩ := hsn
    have hev := R4 s0 hs2 n hs2 le_rfl hsep
    rw [show n - s0 = (a.drop s0).length by simp; omega, List.take_length] at hev
    set w := a.drop s0
    have hTn : Y.Fw w (T s0) = T n := by
      show Y.Fw (a.drop s0) (Y.Fw (a.take s0) A) = Y.Fw (a.take n) A
      rw [← Y.Fw_append, List.take_append_drop, han]
    set X := hr s0 i
    have hup : ∀ i' ∈ T n, hr n i' ≤ lh * w.length + E + (X + Q) := by
      intro i' hi'
      rw [hev]
      have h1 := run_le_add (Y.dspecs (T s0) w) (x := hr s0) (y := fun _ => 0) (c := X + Q)
        (fun j => by have := hsp j i; simp only [zero_add]; linarith) i'
      have h2 : |run (Y.dspecs (T s0) w) (fun _ => 0) i' - lh * w.length| ≤ E :=
        hhi s0 hs2 (T s0) (hTC s0) i' (by rw [hTn]; exact hi')
      have h2 := abs_le.mp h2
      unfold Sys.drun
      linarith
    have hdn : ∀ j' ∉ T n, ll * w.length - E + (X - Q) ≤ hr n j' := by
      intro j' hj'
      rw [hev]
      have h1 := run_le_add (Y.dspecs (T s0) w) (x := fun _ => X - Q) (y := hr s0) (c := 0)
        (fun j => by have := hsp i j; linarith) j'
      have h1' := run_add (Y.dspecs (T s0) w) (fun _ => 0) (X - Q) j'
      simp only [zero_add] at h1'
      have h2 : |run (Y.dspecs (T s0) w) (fun _ => 0) j' - ll * w.length| ≤ E :=
        hlo s0 hs2 (T s0) (hTC s0) j' (by rw [hTn]; exact hj')
      have h2 := abs_le.mp h2
      unfold Sys.drun
      linarith
    obtain ⟨i1, hi1⟩ := hTne n
    obtain ⟨j1, hj1⟩ := hTcne n
    have hi : hr n i ≤ lh * w.length + E + (X + Q) := by
      by_cases h : i ∈ T n
      · exact hup i h
      · have := hM i h; have := hm i1 hi1; have := hup i1 hi1; linarith
    have hj : ll * w.length - E + (X - Q) ≤ hr n j := by
      by_cases h : j ∈ T n
      · have := hm j h; have := hM j1 hj1; have := hdn j1 hj1; linarith
      · exact hdn j h
    have : lh * (w.length : ℝ) ≤ ll * w.length :=
      mul_le_mul_of_nonneg_right hrev (Nat.cast_nonneg _)
    linarith
  · have := R2 n hKn le_rfl hsn i j
    have : 0 ≤ 2 * B * (K : ℝ) := by positivity
    rw [hQ]
    linarith

end Reversed

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5348 (AF blockCount bw bval ph)

/-- In a long fair word every prefix of length at least `θ |a|` ends with
`u` followed by at most `⌈θ |a|⌉` letters. -/
lemma occ_ev {u : List Bool} (hu : 1 ≤ u.length) {θ : ℝ} (hθ : 0 < θ) (hθ1 : θ ≤ 1 / 2) :
    FairEv fun a => ⌈θ * a.length⌉₊ ≤ a.length ∧ ∀ k, ⌈θ * a.length⌉₊ ≤ k → k ≤ a.length →
      ∃ p s : List Bool, a.take k = p ++ u ++ s ∧ s.length ≤ ⌈θ * a.length⌉₊ := by
  have hph := Collatz.L5348.ph_pos u.length
  refine ⟨u.length, hu, θ * ph u.length / 2, by positivity, 2, fun a ha hAF => ?_⟩
  set n : ℝ := (a.length : ℝ) with hn
  have hn2 : (2 : ℝ) ≤ n := by show (2 : ℝ) ≤ (a.length : ℝ); exact_mod_cast ha
  set K := ⌈θ * n⌉₊ with hK
  have hK1 : θ * n ≤ K := Nat.le_ceil _
  have hK2 : (K : ℝ) < θ * n + 1 := Nat.ceil_lt_add_one (by positivity)
  have hKn : K ≤ a.length := by
    have : (K : ℝ) ≤ (a.length : ℝ) := by rw [← hn]; nlinarith
    exact_mod_cast this
  refine ⟨hKn, fun k hk1 hk2 => occ_take hAF hu le_rfl hk1 hk2 ?_⟩
  have : θ * n * ph u.length ≤ K * ph u.length := mul_le_mul_of_nonneg_right hK1 hph.le
  have : 0 < θ * n * ph u.length := by positivity
  show θ * ph u.length / 2 * n < K * ph u.length
  nlinarith

section Assembly

variable {ι : Type} [Fintype ι] [DecidableEq ι] (Y : Sys ι)

/-- The reversed case (section 6): one common rate. -/
theorem Sys.reversed_rate {B : ℝ} (hB : Y.Bdd B) {u : List Bool} {A : Finset ι}
    (hA : Img3 Y u A) (h2 : NoRank2 Y) (hu : 1 ≤ u.length) {p1 : ι → ℝ} (hp1 : ∀ j, 0 ≤ p1 j)
    (i0 : ι) {lh ll : ℝ} (hlh : ∀ ε : ℝ, 0 < ε → FairEv (Y.GE A true lh ε))
    (hll : ∀ ε : ℝ, 0 < ε → FairEv (Y.GE A false ll ε)) (hrev : lh ≤ ll) :
    RateConcl Y p1 i0 := by
  have hB0 : 0 ≤ B := (abs_nonneg _).trans (hB true i0 i0)
  apply one_rate Y hB hp1 i0
  intro ε hε
  set θ := min (ε / (48 * (B + 1))) (1 / 2) with hθ
  have hθ0 : 0 < θ := lt_min (by positivity) (by norm_num)
  have hθ1 : θ ≤ ε / (48 * (B + 1)) := min_le_left _ _
  have hθ2 : θ ≤ 1 / 2 := min_le_right _ _
  obtain ⟨N, hN⟩ := exists_nat_gt (2 * (8 * B * u.length + 20 * B) / ε)
  obtain ⟨H, -, e, he, N0, hN0⟩ := (((hlh (ε / 8) (by positivity)).and
    (hll (ε / 8) (by positivity))).and (occ_ev hu hθ0 hθ2)).long N
  refine ⟨H, e, he, N0, fun a ha hAF i j => ?_⟩
  obtain ⟨hNa, ⟨hhi, hlo⟩, hKn, hocc⟩ := hN0 a ha hAF
  set K := ⌈θ * a.length⌉₊ with hK
  have hb := Y.reversed_bound hB hA h2 a hrev (E := ε / 8 * a.length) (by positivity) hKn hocc
    (fun s0 hs0 T hT i hi => hhi (a.take s0) (a.drop s0) [] (by simp) T hT i (mem_gs_true.mpr hi))
    (fun s0 hs0 T hT i hi => hlo (a.take s0) (a.drop s0) [] (by simp) T hT i
      (mem_gs_false.mpr hi)) i j
  set n : ℝ := (a.length : ℝ) with hn
  have hnN : (N : ℝ) ≤ n := by show (N : ℝ) ≤ (a.length : ℝ); exact_mod_cast hNa
  have hK2 : (K : ℝ) < θ * n + 1 := Nat.ceil_lt_add_one (by positivity)
  have h1 : 12 * B * (K : ℝ) ≤ ε / 4 * n + 12 * B := by
    have : 12 * B * θ ≤ ε / 4 := by
      have : 12 * B * θ ≤ 12 * (B + 1) * (ε / (48 * (B + 1))) := by
        apply mul_le_mul (by linarith) hθ1 hθ0.le (by positivity)
      have e : 12 * (B + 1) * (ε / (48 * (B + 1))) = ε / 4 := by field_simp; ring
      linarith
    have : 12 * B * (K : ℝ) ≤ 12 * B * (θ * n + 1) :=
      mul_le_mul_of_nonneg_left hK2.le (by positivity)
    have : 0 ≤ n := by positivity
    nlinarith
  have h3 : 2 * (8 * B * u.length + 20 * B) ≤ ε * n := by
    have := (div_lt_iff₀ hε).mp hN; nlinarith
  linarith

/-- Rank three without a rank-two word (sections 3 to 6). -/
theorem Sys.rank3_rate {B : ℝ} (hB : Y.Bdd B) {u : List Bool} {A : Finset ι}
    (hA : Img3 Y u A) (h2 : NoRank2 Y) (hu : 1 ≤ u.length) {p1 : ι → ℝ} (hp1 : ∀ j, 0 ≤ p1 j)
    (i0 : ι) : RateConcl Y p1 i0 := by
  obtain ⟨lh, hlh⟩ := Y.group_rate hB hA h2 hu i0 true
  obtain ⟨ll, hll⟩ := Y.group_rate hB hA h2 hu i0 false
  by_cases hord : ll ≤ lh
  · exact Y.ordered_rate hB A hp1 i0 hlh hll hord
  · exact Y.reversed_rate hB hA h2 hu hp1 i0 hlh hll (le_of_lt (not_le.mp hord))

/-- The rate theorem for a digit system with a product of image at most
three. -/
theorem Sys.main_rate {B : ℝ} (hB : Y.Bdd B) {p1 : ι → ℝ} (hp1 : ∀ j, 0 ≤ p1 j) (i0 : ι)
    (u : List Bool) (hu3 : (Finset.univ.image (Y.Fw u)).card ≤ 3) : RateConcl Y p1 i0 := by
  have hF : ∀ (b : Bool) (X : Finset ι), Y.Fw [b] X = Y.F b X := fun _ _ => rfl
  by_cases hr2 : ∃ v : List Bool, ∀ X, Y.Fw v X = ∅ ∨ Y.Fw v X = Finset.univ
  · obtain ⟨v, hv⟩ := hr2
    apply rank_two Y hB hp1 i0 (u := v ++ [false]) (by simp)
    intro X
    rw [Y.Fw_append, hF]
    rcases hv X with h | h <;> rw [h]
    · left; exact bstep_empty _
    · right; exact bstep_univ _
  · have h2 : NoRank2 Y := fun v => by
      by_contra hc
      apply hr2
      refine ⟨v, fun X => ?_⟩
      by_cases h : Y.Fw v X = ∅
      · exact Or.inl h
      · right
        by_contra h'
        exact hc ⟨X, h, h'⟩
    obtain ⟨X0, hX1, hX2⟩ := h2 u
    set A0 := Y.Fw u X0 with hA0
    have hne : (∅ : Finset ι) ≠ Finset.univ := by
      intro h
      have : i0 ∈ (∅ : Finset ι) := by rw [h]; exact Finset.mem_univ _
      exact Finset.notMem_empty _ this
    have hA : Img3 Y u A0 := by
      intro X
      by_contra hc
      simp only [not_or] at hc
      obtain ⟨c1, c2, c3⟩ := hc
      have hsub : ({∅, A0, Finset.univ, Y.Fw u X} : Finset (Finset ι)) ⊆
          Finset.univ.image (Y.Fw u) := by
        intro Z hZ
        simp only [Finset.mem_insert, Finset.mem_singleton] at hZ
        rw [Finset.mem_image]
        rcases hZ with rfl | rfl | rfl | rfl
        · exact ⟨∅, Finset.mem_univ _, Y.Fw_empty u⟩
        · exact ⟨X0, Finset.mem_univ _, rfl⟩
        · exact ⟨Finset.univ, Finset.mem_univ _, Y.Fw_univ u⟩
        · exact ⟨X, Finset.mem_univ _, rfl⟩
      have hcard := Finset.card_le_card hsub
      rw [Finset.card_insert_of_notMem, Finset.card_insert_of_notMem, Finset.card_pair] at hcard
      · omega
      · exact fun h => c3 h.symm
      · simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        exact ⟨fun h => hX2 h, fun h => c2 h.symm⟩
      · simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        exact ⟨fun h => hX1 h.symm, hne, fun h => c1 h.symm⟩
    have hA' : Img3 Y (u ++ [false]) (Y.F false A0) := by
      intro X
      rw [Y.Fw_append, hF]
      rcases hA X with h | h | h <;> rw [h]
      · left; exact bstep_empty _
      · right; left; rfl
      · right; right; exact bstep_univ _
    exact Y.rank3_rate hB hA' h2 (by simp) hp1 i0

end Assembly

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5347 (RowOp)
open Collatz.L5348 (AF blockCount bw bval ph IsFair binTail)

/-! ## The counter on the dependency closure -/

section Transport

variable {d : ℕ} (hd : 1 ≤ d) (op : Fin 2 → Fin d → RowOp) (S : Fin 2 → Fin d → Finset (Fin d))
  (w : Fin 2 → Fin d → Fin d → ℝ)

/-- A Boolean digit as a digit of `Fin 2`. -/
def b2f (b : Bool) : Fin 2 :=
  if b then 1 else 0

/-- A digit of `Fin 2` as a Boolean digit. -/
def f2b (b : Fin 2) : Bool :=
  decide (b = 1)

lemma b2f_f2b (b : Fin 2) : b2f (f2b b) = b := by
  fin_cases b <;> rfl

lemma mem_closure_zero : (⟨0, hd⟩ : Fin d) ∈ closure S hd := by
  classical
  unfold closure
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  exact Relation.ReflTransGen.refl

lemma closure_closed {i : Fin d} (hi : i ∈ closure S hd) (b : Fin 2) : S b i ⊆ closure S hd := by
  classical
  intro j hj
  unfold closure at hi ⊢
  simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
  exact hi.tail ⟨b, hj⟩

/-- The coordinates of the closure. -/
abbrev Cl := {j // j ∈ closure S hd}

lemma sub_nonempty (hS : ∀ b i, (S b i).Nonempty) (b : Fin 2) (i : Cl hd S) :
    ((S b i.1).subtype (· ∈ closure S hd)).Nonempty := by
  obtain ⟨j, hj⟩ := hS b i.1
  exact ⟨⟨j, closure_closed hd S i.2 b hj⟩, Finset.mem_subtype.mpr hj⟩

variable (hS : ∀ b i, (S b i).Nonempty)

/-- The digit system restricted to the closure. -/
noncomputable def clSys : Sys (Cl hd S) where
  op b i := op (b2f b) i.1
  S b i := (S (b2f b) i.1).subtype (· ∈ closure S hd)
  hS b i := sub_nonempty hd S hS (b2f b) i
  w b i j := w (b2f b) i.1 j.1

lemma clSys_bdd : (clSys hd op S w hS).Bdd (∑ b, ∑ i, ∑ j, |w b i j|) := by
  intro b i j
  show |w (b2f b) i.1 j.1| ≤ _
  calc |w (b2f b) i.1 j.1| ≤ ∑ j', |w (b2f b) i.1 j'| :=
        Finset.single_le_sum (f := fun j' => |w (b2f b) i.1 j'|) (fun _ _ => abs_nonneg _)
          (Finset.mem_univ _)
    _ ≤ ∑ i', ∑ j', |w (b2f b) i' j'| :=
        Finset.single_le_sum (f := fun i' => ∑ j', |w (b2f b) i' j'|)
          (fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _) (Finset.mem_univ _)
    _ ≤ _ :=
        Finset.single_le_sum (f := fun b' => ∑ i', ∑ j', |w b' i' j'|)
          (fun _ _ => Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _)
          (Finset.mem_univ _)

lemma rowValue_eq (o : RowOp) {T : Finset (Fin d)} (hT : T ⊆ closure S hd)
    (h : T.Nonempty) (h' : (T.subtype (· ∈ closure S hd)).Nonempty) (v : Fin d → ℝ) :
    rowValue o T v = rowV o (T.subtype (· ∈ closure S hd)) h' (fun k => v k.1) := by
  cases o with
  | min =>
    show (⨅ j : T, v j) = (T.subtype (· ∈ closure S hd)).inf' h' (fun k => v k.1)
    have e1 : (⨅ j : T, v j) = T.inf' h v := by
      rw [Finset.inf'_eq_csInf_image, sInf_image']; rfl
    rw [e1]
    apply le_antisymm
    · exact Finset.le_inf' h' _ fun k hk => Finset.inf'_le _ (Finset.mem_subtype.mp hk)
    · exact Finset.le_inf' h _ fun k hk =>
        Finset.inf'_le (f := fun k => v k.1) (b := ⟨k, hT hk⟩) (Finset.mem_subtype.mpr hk)
  | max =>
    show (⨆ j : T, v j) = (T.subtype (· ∈ closure S hd)).sup' h' (fun k => v k.1)
    have e1 : (⨆ j : T, v j) = T.sup' h v := by
      rw [Finset.sup'_eq_csSup_image, sSup_image']; rfl
    rw [e1]
    apply le_antisymm
    · exact Finset.sup'_le h _ fun k hk =>
        Finset.le_sup' (f := fun k => v k.1) (b := ⟨k, hT hk⟩) (Finset.mem_subtype.mpr hk)
    · exact Finset.sup'_le h' _ fun k hk => Finset.le_sup' _ (Finset.mem_subtype.mp hk)

lemma stepG_eq (b : Bool) (x : Fin d → ℝ) (i : Cl hd S) :
    stepG op S w (b2f b) x i.1 = gstep ((clSys hd op S w hS).spec b) (fun k => x k.1) i := by
  unfold stepG gstep hstep
  congr 1
  exact rowValue_eq hd S _ (closure_closed hd S i.2 _) (hS _ _) _ _

lemma binTail_two_mul_add (m : ℕ) (hm : 1 ≤ m) (r : ℕ) (hr : r < 2) :
    binTail (2 * m + r) = binTail m ++ [decide (r = 1)] := by
  have h := Collatz.L5348.binTail_two_pow_mul_add (b := 1) (x := m) (y := r) hm (by simpa using hr)
  rw [pow_one] at h
  rw [h]
  congr 1
  interval_cases r <;> decide

/-- The counter on the closure is the floored run along the binary tail. -/
lemma counter_eq (p1 : Fin d → ℝ) :
    ∀ n, 1 ≤ n → ∀ i : Cl hd S, counter op S w p1 n i.1 =
      grun ((clSys hd op S w hS).specs (binTail n)) (fun k => p1 k.1) i := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn i
    rcases Nat.lt_or_ge n 2 with h | h
    · have : n = 1 := by omega
      subst this
      rw [counter]
      simp only [le_refl, ↓reduceDIte]
      rfl
    · have hm : 1 ≤ n / 2 := by omega
      have hr : n % 2 < 2 := Nat.mod_lt _ (by norm_num)
      have hn2 : n = 2 * (n / 2) + n % 2 := (Nat.div_add_mod n 2).symm
      rw [counter]
      simp only [show ¬ n ≤ 1 by omega, ↓reduceDIte]
      conv_rhs => rw [hn2, binTail_two_mul_add (n / 2) hm (n % 2) hr]
      rw [Sys.grun_specs_append]
      have hb : (⟨n % 2, Nat.mod_lt n (by norm_num)⟩ : Fin 2) = b2f (decide (n % 2 = 1)) := by
        unfold b2f
        rcases Nat.mod_two_eq_zero_or_one n with h0 | h1
        · simp [h0]
        · simp [h1]
      rw [hb, stepG_eq hd op S w hS]
      have ih' : (fun k : Cl hd S => counter op S w p1 (n / 2) k.1) =
          grun ((clSys hd op S w hS).specs (binTail (n / 2))) (fun k => p1 k.1) := by
        funext k; exact ih (n / 2) (by omega) hm k
      rw [ih']
      rfl

/-! ### The Boolean maps on the closure -/

/-- A subset of the closure as a subset of `Fin d`. -/
def emb (T : Finset (Cl hd S)) : Finset (Fin d) :=
  T.map (Function.Embedding.subtype _)

lemma mem_emb {T : Finset (Cl hd S)} {i : Fin d} :
    i ∈ emb hd S T ↔ ∃ h : i ∈ closure S hd, (⟨i, h⟩ : Cl hd S) ∈ T := by
  unfold emb
  simp only [Finset.mem_map, Function.Embedding.coe_subtype]
  constructor
  · rintro ⟨⟨j, hj⟩, h1, rfl⟩; exact ⟨hj, h1⟩
  · rintro ⟨h, h1⟩; exact ⟨⟨i, h⟩, h1, rfl⟩

lemma boolStep_emb (b : Fin 2) (T : Finset (Cl hd S)) :
    boolStep op S (closure S hd) b (emb hd S T) =
      emb hd S ((clSys hd op S w hS).F (f2b b) T) := by
  classical
  ext i
  rw [mem_emb]
  unfold boolStep
  rw [Finset.mem_filter]
  constructor
  · rintro ⟨hi, ht⟩
    refine ⟨hi, ?_⟩
    rw [Sys.mem_F]
    show btest (op (b2f (f2b b)) i) ((S (b2f (f2b b)) i).subtype (· ∈ closure S hd)) T
    rw [b2f_f2b]
    unfold rowTest at ht
    unfold btest
    generalize op b i = o at ht ⊢
    cases o with
    | min =>
      intro k hk
      have := ht (Finset.mem_subtype.mp hk)
      obtain ⟨h, h1⟩ := (mem_emb hd S).mp this
      exact h1
    | max =>
      obtain ⟨k, hk⟩ := ht
      rw [Finset.mem_inter] at hk
      obtain ⟨h, h1⟩ := (mem_emb hd S).mp hk.2
      exact ⟨⟨k, h⟩, Finset.mem_inter.mpr ⟨Finset.mem_subtype.mpr hk.1, h1⟩⟩
  · rintro ⟨hi, ht⟩
    refine ⟨hi, ?_⟩
    rw [Sys.mem_F] at ht
    change btest (op (b2f (f2b b)) i) ((S (b2f (f2b b)) i).subtype (· ∈ closure S hd)) T at ht
    rw [b2f_f2b] at ht
    unfold rowTest
    unfold btest at ht
    generalize op b i = o at ht ⊢
    cases o with
    | min =>
      intro k hk
      exact (mem_emb hd S).mpr ⟨closure_closed hd S hi b hk,
        ht (Finset.mem_subtype.mpr hk)⟩
    | max =>
      obtain ⟨k, hk⟩ := ht
      rw [Finset.mem_inter] at hk
      exact ⟨k.1, Finset.mem_inter.mpr ⟨Finset.mem_subtype.mp hk.1,
        (mem_emb hd S).mpr ⟨k.2, hk.2⟩⟩⟩

lemma boolWord_emb (u : List (Fin 2)) :
    ∀ T : Finset (Cl hd S), boolWord op S (closure S hd) u (emb hd S T) =
      emb hd S ((clSys hd op S w hS).Fw (u.map f2b) T) := by
  induction u with
  | nil => intro T; rfl
  | cons b u ih =>
    intro T
    unfold boolWord at ih ⊢
    rw [List.foldl_cons, boolStep_emb hd op S w hS, ih]
    rfl

lemma card_image_eq (u : List (Fin 2)) :
    ((closure S hd).powerset.image (boolWord op S (closure S hd) u)).card =
      (Finset.univ.image ((clSys hd op S w hS).Fw (u.map f2b))).card := by
  classical
  have hinj : Function.Injective (emb hd S) := fun T T' h => Finset.map_injective _ h
  have e : (closure S hd).powerset.image (boolWord op S (closure S hd) u) =
      (Finset.univ.image ((clSys hd op S w hS).Fw (u.map f2b))).image (emb hd S) := by
    ext Z
    simp only [Finset.mem_image, Finset.mem_powerset, Finset.mem_univ, true_and]
    constructor
    · rintro ⟨T, hT, rfl⟩
      refine ⟨_, ⟨T.subtype (· ∈ closure S hd), rfl⟩, ?_⟩
      rw [← boolWord_emb hd op S w hS]
      congr 1
      exact Finset.subtype_map_of_mem fun x hx => hT hx
    · rintro ⟨_, ⟨T, rfl⟩, rfl⟩
      refine ⟨emb hd S T, fun x hx => ?_, boolWord_emb hd op S w hS u T⟩
      obtain ⟨h, -⟩ := (mem_emb hd S).mp hx
      exact h
  rw [e, Finset.card_image_of_injective _ hinj]

end Transport

end Collatz.L5984

namespace Collatz.L5984

open Collatz.L5347 (RowOp)
open Collatz.L5348 (AF blockCount bw bval ph IsFair binTail)

/-! ## Weakness fails on an expanding segment -/

/-- The segment `x = 2^(J+1) w - 2 → x / 2 → … → 3^J w - 1` of the
shortcut map passes only through numbers `≥ 3`: if `V(C n) ≤ V n` for
every `n ≥ 3`, then `V(3^J w - 1) ≤ V(2^(J+1) w - 2)`. -/
lemma chain3 (V : ℕ → ℝ) (hweak : ∀ n, 3 ≤ n → V (collatzT n) ≤ V n) {J w : ℕ}
    (hJ : 2 ≤ J) (hw : 1 ≤ w) : V (3 ^ J * w - 1) ≤ V (2 ^ (J + 1) * w - 2) := by
  have hP : 4 ≤ 2 ^ J * w := by
    have : 4 ≤ 2 ^ J := by
      calc 4 = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ J := Nat.pow_le_pow_right (by norm_num) hJ
    nlinarith
  have hx : collatzT (2 ^ (J + 1) * w - 2) = 2 ^ J * w - 1 := by
    have e : 2 ^ (J + 1) * w = 2 * (2 ^ J * w) := by ring
    rw [e, collatzT_of_even (by omega)]
    omega
  have step : ∀ j, j < J →
      V (3 ^ (j + 1) * 2 ^ (J - (j + 1)) * w - 1) ≤ V (3 ^ j * 2 ^ (J - j) * w - 1) := by
    intro j hj
    set A := 3 ^ j * 2 ^ (J - (j + 1)) * w with hA
    have e1 : 3 ^ j * 2 ^ (J - j) * w = 2 * A := by
      rw [hA, show J - j = J - (j + 1) + 1 by omega, pow_succ]; ring
    have e2 : 3 ^ (j + 1) * 2 ^ (J - (j + 1)) * w = 3 * A := by
      rw [hA, pow_succ]; ring
    have hA2 : 2 ≤ A := by
      have h1 : 2 ^ (J - 1) = 2 ^ j * 2 ^ (J - (j + 1)) := by
        rw [← pow_add]; congr 1; omega
      have h2 : 2 ≤ 2 ^ (J - 1) := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (J - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      have h3 : 2 ^ j ≤ 3 ^ j := Nat.pow_le_pow_left (by norm_num) j
      have h4 : 2 ^ (J - 1) ≤ 3 ^ j * 2 ^ (J - (j + 1)) := by
        rw [h1]; exact Nat.mul_le_mul_right _ h3
      rw [hA]; nlinarith
    rw [e1, e2]
    have hT : collatzT (2 * A - 1) = 3 * A - 1 := by
      rw [collatzT_of_odd (by omega)]; omega
    rw [← hT]
    exact hweak _ (by omega)
  have all : ∀ j, j ≤ J → V (3 ^ j * 2 ^ (J - j) * w - 1) ≤ V (2 ^ J * w - 1) := by
    intro j
    induction j with
    | zero => intro _; simp
    | succ j ih => intro hj; exact (step j (by omega)).trans (ih (by omega))
  have hJJ := all J le_rfl
  simp only [Nat.sub_self, pow_zero, mul_one] at hJJ
  refine hJJ.trans ?_
  rw [← hx]
  apply hweak
  have e : 2 ^ (J + 1) * w = 2 * (2 ^ J * w) := by ring
  omega

lemma binTail_one : binTail 1 = [] := rfl

/-- `W` fails weakness at some `n ≥ 3`. -/
theorem weak_fail {d : ℕ} (hd : 1 ≤ d) (p1 : Fin d → ℝ) (hp1 : ∀ i, 0 ≤ p1 i)
    (op : Fin 2 → Fin d → RowOp) (S : Fin 2 → Fin d → Finset (Fin d))
    (hS : ∀ b i, (S b i).Nonempty) (w : Fin 2 → Fin d → Fin d → ℝ) :
    ∃ n : ℕ, 3 ≤ n ∧ valueW hd op S w p1 n < valueW hd op S w p1 (collatzT n) := by
  set Y := clSys hd op S w hS
  set i0 : Cl hd S := ⟨⟨0, hd⟩, mem_closure_zero hd S⟩
  set q : Cl hd S → ℝ := fun k => p1 k.1
  have hq : ∀ k, 0 ≤ q k := fun k => hp1 k.1
  by_contra hcon
  push Not at hcon
  set c := ∑ k, q k with hc
  have hqc : ∀ k, q k ≤ c := fun k => Finset.single_le_sum (fun j _ => hq j) (Finset.mem_univ k)
  have hc0 : 0 ≤ c := Finset.sum_nonneg fun j _ => hq j
  obtain ⟨g, hg⟩ := exists_nat_gt c
  obtain ⟨J, u, N, hJ, hu, hy, hx2, hxN⟩ := Collatz.L5347.segment g
  set x := 2 ^ (J + 1) * u - 2 with hxdef
  have hle := chain3 (valueW hd op S w p1) hcon hJ hu
  rw [hy] at hle
  set m := Nat.log 2 x with hm
  have hx0 : x ≠ 0 := by omega
  have hpm : 2 ^ m ≤ x := Nat.pow_log_le_self 2 hx0
  have hxm : x < 2 ^ (m + 1) := Nat.lt_pow_succ_log_self (by norm_num) x
  have hmgN : m + g < N := by
    have : 2 ^ (m + g) < 2 ^ N := by
      rw [pow_add]
      exact lt_of_le_of_lt (Nat.mul_le_mul_right _ hpm) hxN
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp this
  have hxltN : x < 2 ^ N := by
    have : x ≤ x * 2 ^ g := Nat.le_mul_of_pos_right x (by positivity)
    omega
  set r := x - 2 ^ m with hr
  have hr_lt : r < 2 ^ m := by rw [pow_succ] at hxm; omega
  have hxr : x = 2 ^ m * 1 + r := by omega
  have hyr : x + 2 ^ N = 2 ^ m * (2 ^ (N - m) + 1) + r := by
    have : 2 ^ N = 2 ^ m * 2 ^ (N - m) := by rw [← pow_add]; congr 1; omega
    rw [mul_add, ← this]; omega
  have hlogy : Nat.log 2 (x + 2 ^ N) = N := by
    apply Nat.log_eq_of_pow_le_of_lt_pow
    · omega
    · rw [pow_succ]; omega
  have hbx : binTail x = bw m r := by
    rw [hxr, Collatz.L5348.binTail_two_pow_mul_add le_rfl hr_lt, binTail_one, List.nil_append]
  have hby : binTail (x + 2 ^ N) = binTail (2 ^ (N - m) + 1) ++ bw m r := by
    rw [hyr, Collatz.L5348.binTail_two_pow_mul_add (Nat.le_add_left 1 _) hr_lt]
  have hcx := counter_eq hd op S w hS p1 x (by omega) i0
  have hcy := counter_eq hd op S w hS p1 (x + 2 ^ N) (by omega) i0
  rw [hbx] at hcx
  rw [hby, Sys.grun_specs_append] at hcy
  have h1 : grun (Y.specs (bw m r)) q i0 ≤ grun (Y.specs (bw m r)) (fun _ => 0) i0 + c :=
    grun_le_add _ hc0 (fun k => by simp only [zero_add]; exact hqc k) i0
  have h2 : grun (Y.specs (bw m r)) (fun _ => 0) i0 ≤
      grun (Y.specs (bw m r)) (grun (Y.specs (binTail (2 ^ (N - m) + 1))) q) i0 :=
    grun_mono _ (fun k => grun_nonneg _ hq k) i0
  unfold valueW at hle
  rw [hlogy, ← hm] at hle
  have hmN : (m : ℝ) + g + 1 ≤ N := by exact_mod_cast hmgN
  have e1 : counter op S w p1 x ⟨0, hd⟩ = grun (Y.specs (bw m r)) q i0 := hcx
  have e2 : counter op S w p1 (x + 2 ^ N) ⟨0, hd⟩ =
      grun (Y.specs (bw m r)) (grun (Y.specs (binTail (2 ^ (N - m) + 1))) q) i0 := hcy
  rw [e1, e2] at hle
  linarith

/-! ## The claim -/

/-- The claim. -/
theorem claim : statement := by
  intro d hd p1 hp1 op S hS w u hcard
  refine ⟨?_, weak_fail hd p1 hp1 op S hS w⟩
  set Y := clSys hd op S w hS
  set i0 : Cl hd S := ⟨⟨0, hd⟩, mem_closure_zero hd S⟩
  have hc3 : (Finset.univ.image (Y.Fw (u.map f2b))).card ≤ 3 := by
    rw [← card_image_eq]; exact hcard
  obtain ⟨σ, hσ, A, ρ, hrate⟩ :=
    Y.main_rate (clSys_bdd hd op S w hS) (fun k => hp1 k.1) i0 (u.map f2b) hc3
  refine ⟨σ, hσ, A, ρ, fun ε hε => ?_⟩
  obtain ⟨H, hH, e, he, N0, hN0⟩ := hrate ε hε
  set δ := min (e / 4) (1 / 2) with hδ
  have hδ0 : 0 < δ := lt_min (by positivity) (by norm_num)
  have hδ1 : δ ≤ e / 4 := min_le_left _ _
  have hδ2 : δ ≤ 1 / 2 := min_le_right _ _
  obtain ⟨N1, hN1⟩ := exists_nat_gt (2 * H / e)
  refine ⟨H, δ, δ, hH, hδ0, hδ0, by linarith, max N0 (max N1 1), fun n hn hfair => ?_⟩
  have hn1 : 1 ≤ n := by
    by_contra h0
    have : n = 0 := by omega
    subst this
    simp at hn
  have hlen : (binTail n).length = Nat.log 2 n := Collatz.L5348.length_binTail n
  have hAF := af_of_fair hδ0.le hδ0.le hfair
  have hNl : (N1 : ℝ) ≤ (binTail n).length := by
    rw [hlen]; exact_mod_cast (le_max_left _ _).trans ((le_max_right _ _).trans hn)
  have hH2 : (H : ℝ) ≤ e / 2 * (binTail n).length := by
    have := (div_lt_iff₀ he).mp hN1; nlinarith
  have hAF' : AF H (binTail n) (e * (binTail n).length) := by
    refine Collatz.L5348.AF.mono hAF ?_
    have : (0 : ℝ) ≤ (binTail n).length := Nat.cast_nonneg _
    nlinarith
  have := hN0 (binTail n) (by rw [hlen]; exact (le_max_left _ _).trans hn) hAF'
  have hce := counter_eq hd op S w hS p1 n hn1 i0
  rw [hlen] at this
  rw [show counter op S w p1 n ⟨0, hd⟩ = _ from hce]
  exact this

end Collatz.L5984
