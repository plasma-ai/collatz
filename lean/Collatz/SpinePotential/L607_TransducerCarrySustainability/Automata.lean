/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Automata.lean --
claim L607, D6: the k = 3..8 automata table, the language chain with
its separating words and minimal forbidden factors, and the k = 8 cycle
band.

The finite automata of the derivation's evidence driver are made into
kernel-checked certificates:

* the windows `W_k` are the digit words of the class `[n_k, n_{k+1})`
  (`autWindows`, through N1), and `WindowEdge` is the Boolean test
  `autEdgeB` on them (the refill is the target's first `delta` letters);
* paths are an inductive run, and the subset construction from all
  windows is a computable run `autRunS`; `L_k` is the set of words whose
  subset run stays nonempty;
* each determinized automaton is given as data (`autSubIdx`, `autTr`)
  with a closure certificate `autCert`, so on offset words the subset
  run is a table lookup; reachable subsets are counted by witness words
  and pairwise differences, residuals by a bisimulation on the Moore
  classes and separating words;
* language inclusions are product-automaton invariants, shortest
  separating words are exhaustive checks below the bound, and minimal
  forbidden factors come from a depth-first search through `L_k`;
* the `k = 8` cycle band comes from integer edge potentials (scaled by 3
  and 4), which telescope along every path.

Every finite check is `decide +kernel`.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Basic

namespace Collatz.L607

open Filter

/-! ### Windows and edges as finite data -/

/-- The canonical windows of length `k` as a list: the digit words of the
class `[n_k, n_{k+1})`, in increasing order of value. -/
def autWindows (k : ℕ) : List (List ℕ) :=
  (List.range' (afsClassStart k) (afsClassStart (k + 1) - afsClassStart k)).map afsDigits

/-- `autWindows k` lists exactly the canonical windows `W_k`. -/
theorem mem_canonWindows_iff_autWindows (k : ℕ) (w : List ℕ) :
    w ∈ canonWindows k ↔ w ∈ autWindows k := by
  have hle : afsClassStart k ≤ afsClassStart (k + 1) :=
    afsClassStart_strictMono.monotone (Nat.le_succ k)
  simp only [canonWindows, autWindows, Set.mem_ofPred_eq, List.mem_map, List.mem_range'_1]
  constructor
  · rintro ⟨u, rfl, hu⟩
    have := (afsLen_eq_iff u k).1 hu
    exact ⟨u, ⟨this.1, by omega⟩, rfl⟩
  · rintro ⟨u, hu, rfl⟩
    exact ⟨u, rfl, (afsLen_eq_iff u k).2 ⟨hu.1, by omega⟩⟩

/-- The edge test of `WindowEdge` without its two membership clauses. -/
def autEdgeB (k : ℕ) (W : List ℕ) (δ : ℕ) (W' : List ℕ) : Bool :=
  (δ == 1 || δ == 2) && [0, 1, 2].any fun c =>
    (afsHalfRun c W).2 == 0 && trailingZeros (afsHalfRun c W).1 == δ &&
      (W'.take δ).length == δ && (W'.take δ).all (fun a => decide (a ≤ 2)) &&
      W'.drop δ == (afsHalfRun c W).1.take (k - δ)

private theorem exists_refill_iff (δ : ℕ) (W' X : List ℕ) :
    (∃ R : List ℕ, R.length = δ ∧ (∀ a ∈ R, a ≤ 2) ∧ W' = R ++ X) ↔
      (W'.take δ).length = δ ∧ (∀ a ∈ W'.take δ, a ≤ 2) ∧ W'.drop δ = X := by
  constructor
  · rintro ⟨R, hR, ha, rfl⟩
    subst hR
    refine ⟨by simp, by simpa using ha, by simp⟩
  · rintro ⟨hl, ha, hd⟩
    exact ⟨W'.take δ, hl, ha, by rw [← hd, List.take_append_drop]⟩

/-- `WindowEdge` is the Boolean edge test on `W_k`. -/
theorem windowEdge_iff_autEdgeB (k : ℕ) (W : List ℕ) (δ : ℕ) (W' : List ℕ) :
    WindowEdge k W δ W' ↔ W ∈ autWindows k ∧ W' ∈ autWindows k ∧ autEdgeB k W δ W' = true := by
  unfold WindowEdge
  rw [mem_canonWindows_iff_autWindows, mem_canonWindows_iff_autWindows]
  apply and_congr_right; intro _; apply and_congr_right; intro _
  simp only [autEdgeB, exists_refill_iff, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq,
    List.any_cons, List.any_nil, Bool.or_false, List.all_eq_true, decide_eq_true_eq]
  constructor
  · rintro ⟨hδ, c, hc, h⟩
    refine ⟨hδ, ?_⟩
    interval_cases c
    · exact Or.inl ⟨⟨⟨⟨h.1, h.2.1⟩, h.2.2.1⟩, h.2.2.2.1⟩, h.2.2.2.2⟩
    · exact Or.inr (Or.inl ⟨⟨⟨⟨h.1, h.2.1⟩, h.2.2.1⟩, h.2.2.2.1⟩, h.2.2.2.2⟩)
    · exact Or.inr (Or.inr ⟨⟨⟨⟨h.1, h.2.1⟩, h.2.2.1⟩, h.2.2.2.1⟩, h.2.2.2.2⟩)
  · rintro ⟨hδ, h⟩
    refine ⟨hδ, ?_⟩
    rcases h with h | h | h
    · exact ⟨0, by omega, h.1.1.1.1, h.1.1.1.2, h.1.1.2, h.1.2, h.2⟩
    · exact ⟨1, by omega, h.1.1.1.1, h.1.1.1.2, h.1.1.2, h.1.2, h.2⟩
    · exact ⟨2, by omega, h.1.1.1.1, h.1.1.1.2, h.1.1.2, h.1.2, h.2⟩

/-- An edge of the Boolean test carries an offset label. -/
theorem autEdgeB_label {k : ℕ} {W : List ℕ} {δ : ℕ} {W' : List ℕ}
    (h : autEdgeB k W δ W' = true) : δ = 1 ∨ δ = 2 := by
  simp only [autEdgeB, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at h
  exact h.1

/-! ### Paths as an inductive run -/

/-- A path from `q` to `q'` labeled `w`, built letter by letter. -/
inductive AutRun (k : ℕ) : List ℕ → List ℕ → List ℕ → Prop
  | nil (q : List ℕ) : AutRun k q [] q
  | cons {q : List ℕ} {a : ℕ} {w q' q'' : List ℕ} :
      WindowEdge k q a q' → AutRun k q' w q'' → AutRun k q (a :: w) q''

/-- The empty run stays put. -/
theorem autRun_nil_iff {k : ℕ} {q q' : List ℕ} : AutRun k q [] q' ↔ q = q' := by
  constructor
  · rintro ⟨⟩; rfl
  · rintro rfl; exact .nil q

/-- A run on `a :: w` is an `a`-edge followed by a run on `w`. -/
theorem autRun_cons_iff {k : ℕ} {q : List ℕ} {a : ℕ} {w q'' : List ℕ} :
    AutRun k q (a :: w) q'' ↔ ∃ q', WindowEdge k q a q' ∧ AutRun k q' w q'' := by
  constructor
  · rintro (_ | ⟨h1, h2⟩); exact ⟨_, h1, h2⟩
  · rintro ⟨q', h1, h2⟩; exact .cons h1 h2

/-- `WindowPath` is the inductive run. -/
theorem windowPath_iff_autRun (k : ℕ) (w : List ℕ) :
    ∀ q q', WindowPath k q w q' ↔ AutRun k q w q' := by
  induction w with
  | nil =>
    intro q q'
    rw [autRun_nil_iff]
    constructor
    · rintro ⟨σ, h0, h1, -⟩
      simp only [List.length_nil] at h1
      rw [← h0, ← h1]
    · rintro rfl
      exact ⟨fun _ => q, rfl, rfl, fun i h => absurd h (Nat.not_lt_zero _)⟩
  | cons a w ih =>
    intro q q''
    rw [autRun_cons_iff]
    constructor
    · rintro ⟨σ, h0, h1, h⟩
      refine ⟨σ 1, ?_, (ih _ _).1 ⟨fun i => σ (i + 1), rfl, ?_, fun i hi => ?_⟩⟩
      · have := h 0 (by simp)
        rw [h0] at this
        simpa using this
      · simpa using h1
      · have := h (i + 1) (by simp; omega)
        simpa using this
    · rintro ⟨q', he, hr⟩
      obtain ⟨σ, h0, h1, h⟩ := (ih _ _).2 hr
      refine ⟨fun i => match i with | 0 => q | j + 1 => σ j, rfl, by simpa using h1,
        fun i hi => ?_⟩
      cases i with
      | zero => simpa [h0] using he
      | succ j => simpa using h j (by simpa using hi)

/-- Every run is labeled by an offset word. -/
theorem AutRun.offset {k : ℕ} {q w q' : List ℕ} (h : AutRun k q w q') : IsAfsOffsetWord w := by
  induction h with
  | nil => intro a ha; simp at ha
  | cons he _ ih =>
    intro b hb
    rcases List.mem_cons.1 hb with rfl | hb
    · exact he.2.2.1
    · exact ih b hb

/-! ### The subset run -/

/-- The windows reached from `S` by one `a`-edge, in `autWindows k` order. -/
def autPost (k : ℕ) (S : List (List ℕ)) (a : ℕ) : List (List ℕ) :=
  (autWindows k).filter fun p => S.any fun q => autEdgeB k q a p

/-- The subset run from `S` along `w`. -/
def autRunS (k : ℕ) (S : List (List ℕ)) (w : List ℕ) : List (List ℕ) :=
  w.foldl (autPost k) S

/-- The subset run from windows `S` reaches exactly the run targets from `S`. -/
theorem mem_autRunS (k : ℕ) (w : List ℕ) : ∀ S : List (List ℕ), (∀ q ∈ S, q ∈ autWindows k) →
    ∀ q'', (q'' ∈ autRunS k S w ↔ ∃ q ∈ S, AutRun k q w q'') := by
  induction w with
  | nil => intro S _ q''; simp [autRunS, autRun_nil_iff]
  | cons a w ih =>
    intro S hS q''
    have hS' : ∀ q ∈ autPost k S a, q ∈ autWindows k := fun q hq => (List.mem_filter.1 hq).1
    rw [show autRunS k S (a :: w) = autRunS k (autPost k S a) w from rfl, ih _ hS']
    simp only [autRun_cons_iff, autPost, List.mem_filter, List.any_eq_true, windowEdge_iff_autEdgeB]
    constructor
    · rintro ⟨p, ⟨hp, q, hq, he⟩, hr⟩
      exact ⟨q, hq, p, ⟨hS q hq, hp, he⟩, hr⟩
    · rintro ⟨q, hq, p, ⟨-, hp, he⟩, hr⟩
      exact ⟨p, ⟨hp, q, hq, he⟩, hr⟩

/-- `w ∈ L_k` iff the subset run from all windows stays nonempty. -/
theorem mem_windowLang_iff_autRunS (k : ℕ) (w : List ℕ) :
    w ∈ windowLang k ↔ autRunS k (autWindows k) w ≠ [] := by
  rw [List.ne_nil_iff_length_pos, List.length_pos_iff_exists_mem]
  simp only [windowLang, Set.mem_ofPred_eq, mem_canonWindows_iff_autWindows, windowPath_iff_autRun,
    mem_autRunS k w _ (fun q hq => hq)]
  constructor
  · rintro ⟨q, q', hq, hr⟩; exact ⟨q', q, hq, hr⟩
  · rintro ⟨q', q, hq, hr⟩; exact ⟨q, q', hq, hr⟩

/-- `subsetAfter k w` is the subset run from all windows. -/
theorem subsetAfter_eq_autRunS (k : ℕ) (w : List ℕ) :
    subsetAfter k w = {q | q ∈ autRunS k (autWindows k) w} := by
  ext q'
  simp only [subsetAfter, Set.mem_ofPred_eq, mem_canonWindows_iff_autWindows, windowPath_iff_autRun,
    mem_autRunS k w _ (fun q hq => hq)]

/-! ### Offset words by length -/

/-- The offset words of length `n`. -/
def autWords : ℕ → List (List ℕ)
  | 0 => [[]]
  | n + 1 => (autWords n).flatMap fun w => [1 :: w, 2 :: w]

/-- The offset-word test on a cons. -/
theorem autOffset_cons {a : ℕ} {w : List ℕ} :
    IsAfsOffsetWord (a :: w) ↔ (a = 1 ∨ a = 2) ∧ IsAfsOffsetWord w := by
  simp [IsAfsOffsetWord]

/-- The offset-word test on an append. -/
theorem autOffset_append {w v : List ℕ} :
    IsAfsOffsetWord (w ++ v) ↔ IsAfsOffsetWord w ∧ IsAfsOffsetWord v := by
  simp only [IsAfsOffsetWord, List.mem_append, or_imp, forall_and]

/-- `autWords n` lists exactly the offset words of length `n`. -/
theorem mem_autWords (n : ℕ) : ∀ w : List ℕ, w ∈ autWords n ↔ IsAfsOffsetWord w ∧ w.length = n := by
  induction n with
  | zero => intro w; cases w <;> simp [autWords, IsAfsOffsetWord]
  | succ n ih =>
    intro w
    cases w with
    | nil => simp [autWords]
    | cons a w =>
      simp only [autWords, List.mem_flatMap, List.mem_cons, List.cons.injEq, List.not_mem_nil,
        or_false, autOffset_cons, List.length_cons, Nat.add_right_cancel_iff]
      constructor
      · rintro ⟨u, hu, (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)⟩ <;> simp_all
      · rintro ⟨⟨rfl | rfl, hw⟩, hl⟩
        · exact ⟨w, (ih w).2 ⟨hw, hl⟩, Or.inl ⟨rfl, rfl⟩⟩
        · exact ⟨w, (ih w).2 ⟨hw, hl⟩, Or.inr ⟨rfl, rfl⟩⟩

/-- Every word of `L_k` is an offset word. -/
theorem autOffset_of_mem_windowLang {k : ℕ} {w : List ℕ} (h : w ∈ windowLang k) :
    IsAfsOffsetWord w := by
  obtain ⟨q, q', -, hp⟩ := h
  exact ((windowPath_iff_autRun k w q q').1 hp).offset

/-! ### The determinized automata -/

/-- The reachable subsets of the scale-`k` automaton, as index lists into `autWindows k`
(every one is a contiguous run of windows). -/
def autSubIdx : ℕ → List (List ℕ)
  | 3 => [[0, 1]]
  | 4 => [[0, 1, 2], [0], []]
  | 5 => [[0, 1, 2, 3], [0], []]
  | 6 => [[0, 1, 2, 3, 4, 5], [0, 1], [], [0, 1, 2, 3, 4]]
  | 7 => [List.range 9, [0, 1, 2], [], List.range 8, [0, 1], [0, 1, 2, 3, 4]]
  | 8 => [List.range 14, List.range 5, List.range' 3 11, [], List.range' 3 6, List.range' 5 9,
      List.range' 8 6, [12, 13], [2, 3, 4], [5, 6, 7, 8]]
  | _ => []

/-- The determinized transitions: row `i` holds the targets of subset `i` on `1` and `2`. -/
def autTr : ℕ → List (ℕ × ℕ)
  | 3 => [(0, 0)]
  | 4 => [(1, 0), (2, 0), (2, 2)]
  | 5 => [(1, 0), (2, 0), (2, 2)]
  | 6 => [(1, 0), (2, 3), (2, 2), (1, 0)]
  | 7 => [(1, 0), (2, 3), (2, 2), (4, 0), (2, 5), (2, 0)]
  | 8 => [(1, 2), (3, 4), (1, 5), (3, 3), (3, 5), (1, 6), (1, 7), (8, 3), (3, 9), (3, 6)]
  | _ => []

/-- The Moore classes of the reachable subsets (equal residual languages). -/
def autClsL : ℕ → List ℕ
  | 3 => [0]
  | 4 => [0, 1, 2]
  | 5 => [0, 1, 2]
  | 6 => [0, 1, 2, 0]
  | 7 => [0, 1, 2, 3, 4, 5]
  | 8 => [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
  | _ => []

/-- The number of Moore classes. -/
def autR : ℕ → ℕ
  | 3 => 1
  | 4 => 3
  | 5 => 3
  | 6 => 3
  | 7 => 6
  | 8 => 10
  | _ => 0

/-- The number of reachable subsets. -/
def autM (k : ℕ) : ℕ := (autSubIdx k).length

/-- Reachable subset `i`, as a list of windows. -/
def autSub (k i : ℕ) : List (List ℕ) :=
  ((autSubIdx k).getD i []).map fun j => (autWindows k).getD j []

/-- One step of the determinized automaton. -/
def autStep (k i a : ℕ) : ℕ :=
  if a = 1 then ((autTr k).getD i (0, 0)).1 else ((autTr k).getD i (0, 0)).2

/-- The determinized run from subset `i`. -/
def autDRun (k i : ℕ) (w : List ℕ) : ℕ := w.foldl (autStep k) i

/-- Subset `i` is nonempty (accepting). -/
def autAcc (k i : ℕ) : Bool := (autSubIdx k).getD i [] != []

/-- The closure certificate: subset `0` is all of `W_k`, and the subset run maps each listed
subset on each letter to the listed target. -/
def autCert (k : ℕ) : Bool :=
  decide (0 < autM k) && autSub k 0 == autWindows k &&
    (List.range (autM k)).all fun i => [1, 2].all fun a =>
      decide (autStep k i a < autM k) && autPost k (autSub k i) a == autSub k (autStep k i a)

/-- The determinized run on a cons. -/
theorem autDRun_cons (k i a : ℕ) (w : List ℕ) :
    autDRun k i (a :: w) = autDRun k (autStep k i a) w := rfl

/-- The determinized run on an append. -/
theorem autDRun_append (k i : ℕ) (w v : List ℕ) :
    autDRun k i (w ++ v) = autDRun k (autDRun k i w) v := by
  simp [autDRun, List.foldl_append]

/-- Under the certificate, a listed subset steps to a listed subset on either letter. -/
theorem autCert_step {k : ℕ} (hc : autCert k = true) {i a : ℕ} (hi : i < autM k)
    (ha : a = 1 ∨ a = 2) :
    autStep k i a < autM k ∧ autPost k (autSub k i) a = autSub k (autStep k i a) := by
  simp only [autCert, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq, List.all_eq_true,
    List.mem_range, List.mem_cons, List.not_mem_nil, or_false] at hc
  exact hc.2 i hi a ha

/-- Under the certificate, the subset run on an offset word is the determinized run. -/
theorem autRunS_autSub {k : ℕ} (hc : autCert k = true) (w : List ℕ) (hw : IsAfsOffsetWord w) :
    ∀ i < autM k, autRunS k (autSub k i) w = autSub k (autDRun k i w) ∧ autDRun k i w < autM k := by
  induction w with
  | nil => intro i hi; exact ⟨rfl, hi⟩
  | cons a w ih =>
    intro i hi
    rw [autOffset_cons] at hw
    obtain ⟨h1, h2⟩ := autCert_step hc hi hw.1
    rw [autDRun_cons, ← (ih hw.2 _ h1).1, ← h2]
    exact ⟨rfl, (ih hw.2 _ h1).2⟩

/-- Under the certificate, subset `0` is all of `W_k`. -/
theorem autCert_start {k : ℕ} (hc : autCert k = true) : 0 < autM k ∧ autSub k 0 = autWindows k := by
  simp only [autCert, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hc
  exact hc.1

/-- Under the certificate, the subset run from all windows is the determinized run from `0`. -/
theorem autRunS_full {k : ℕ} (hc : autCert k = true) {w : List ℕ} (hw : IsAfsOffsetWord w) :
    autRunS k (autWindows k) w = autSub k (autDRun k 0 w) ∧ autDRun k 0 w < autM k := by
  rw [← (autCert_start hc).2]
  exact autRunS_autSub hc w hw 0 (autCert_start hc).1

/-- Under the certificate, an offset word lies in `L_k` iff its determinized run accepts. -/
theorem mem_windowLang_iff_autAcc {k : ℕ} (hc : autCert k = true) {w : List ℕ}
    (hw : IsAfsOffsetWord w) : w ∈ windowLang k ↔ autAcc k (autDRun k 0 w) = true := by
  rw [mem_windowLang_iff_autRunS, (autRunS_full hc hw).1, autAcc, bne_iff_ne, autSub, ne_eq, ne_eq,
    List.map_eq_nil_iff]

/-! ### Counting reachable subsets and residuals -/

/-- The offset words of length at most `n`. -/
def autPool (n : ℕ) : List (List ℕ) :=
  (List.range (n + 1)).flatMap autWords

/-- `autPool n` holds only offset words. -/
theorem autPool_offset {n : ℕ} {v : List ℕ} (h : v ∈ autPool n) : IsAfsOffsetWord v := by
  obtain ⟨m, -, hm⟩ := List.mem_flatMap.1 h
  exact ((mem_autWords m v).1 hm).1

/-- Every reachable subset is reached by an offset word of length at most six. -/
def autWitB (k : ℕ) : Bool :=
  (List.range (autM k)).all fun i => (autPool 6).any fun v => autDRun k 0 v == i

/-- Under the witness check, every listed subset is reached by an offset word. -/
theorem autWit {k : ℕ} (h : autWitB k = true) {i : ℕ} (hi : i < autM k) :
    ∃ v, IsAfsOffsetWord v ∧ autDRun k 0 v = i := by
  simp only [autWitB, List.all_eq_true, List.mem_range, List.any_eq_true, beq_iff_eq] at h
  obtain ⟨v, hv, h⟩ := h i hi
  exact ⟨v, autPool_offset hv, h⟩

/-- The listed subsets are pairwise distinct as sets. -/
def autSubDistinctB (k : ℕ) : Bool :=
  (List.range (autM k)).all fun i => (List.range (autM k)).all fun j =>
    i == j || (autSub k i).any (fun q => !decide (q ∈ autSub k j)) ||
      (autSub k j).any (fun q => !decide (q ∈ autSub k i))

/-- Under the certificate and the witness check, the reachable subsets are the listed ones. -/
theorem reachableSubsets_eq_autSub {k : ℕ} (hc : autCert k = true) (hw : autWitB k = true) :
    reachableSubsets k = (fun i => {q | q ∈ autSub k i}) '' ↑(Finset.range (autM k)) := by
  ext S
  simp only [reachableSubsets, Set.mem_ofPred_eq, Set.mem_image, Finset.coe_range, Set.mem_Iio]
  constructor
  · rintro ⟨w, hw', rfl⟩
    exact ⟨autDRun k 0 w, (autRunS_full hc hw').2,
      by rw [subsetAfter_eq_autRunS, (autRunS_full hc hw').1]⟩
  · rintro ⟨i, hi, rfl⟩
    obtain ⟨v, hv, rfl⟩ := autWit hw hi
    exact ⟨v, hv, by rw [subsetAfter_eq_autRunS, (autRunS_full hc hv).1]⟩

/-- With the listed subsets pairwise distinct, there are `autM k` reachable subsets. -/
theorem reachableSubsets_encard_autM {k : ℕ} (hc : autCert k = true) (hw : autWitB k = true)
    (hd : autSubDistinctB k = true) : (reachableSubsets k).encard = autM k := by
  rw [reachableSubsets_eq_autSub hc hw, Set.InjOn.encard_image, Set.encard_coe_eq_coe_finsetCard,
    Finset.card_range]
  intro i hi j hj hij
  simp only [Finset.coe_range, Set.mem_Iio] at hi hj
  by_contra hne
  simp only [autSubDistinctB, List.all_eq_true, List.mem_range, Bool.or_eq_true, beq_iff_eq,
    List.any_eq_true, Bool.not_eq_true', decide_eq_false_iff_not] at hd
  rcases hd i hi j hj with (h | ⟨q, hq, hq'⟩) | ⟨q, hq, hq'⟩
  · exact hne h
  · exact hq' ((Set.ext_iff.1 hij q).1 hq)
  · exact hq' ((Set.ext_iff.1 hij q).2 hq)

/-- The residual of subset `i`: the offset words it accepts. -/
def autRes (k i : ℕ) : Set (List ℕ) :=
  {v | IsAfsOffsetWord v ∧ autAcc k (autDRun k i v) = true}

/-- Under the certificate and the witness check, the residuals of `L_k` are those of the listed
subsets. -/
theorem residuals_eq_autRes {k : ℕ} (hc : autCert k = true) (hw : autWitB k = true) :
    residuals (windowLang k) = autRes k '' ↑(Finset.range (autM k)) := by
  have key : ∀ w, IsAfsOffsetWord w →
      {v | IsAfsOffsetWord v ∧ w ++ v ∈ windowLang k} = autRes k (autDRun k 0 w) := by
    intro w hw'
    ext v
    simp only [autRes, Set.mem_ofPred_eq]
    refine and_congr_right fun hv => ?_
    rw [mem_windowLang_iff_autAcc hc (autOffset_append.2 ⟨hw', hv⟩), autDRun_append]
  ext R
  simp only [residuals, Set.mem_ofPred_eq, Set.mem_image, Finset.coe_range, Set.mem_Iio]
  constructor
  · rintro ⟨w, hw', rfl⟩
    exact ⟨_, (autRunS_full hc hw').2, (key w hw').symm⟩
  · rintro ⟨i, hi, rfl⟩
    obtain ⟨v, hv, rfl⟩ := autWit hw hi
    exact ⟨v, hv, (key v hv).symm⟩

/-- The Moore class of subset `i`. -/
def autCls (k i : ℕ) : ℕ := (autClsL k).getD i 0

/-- The first subset of class `c`. -/
def autRep (k c : ℕ) : ℕ := (autClsL k).idxOf c

/-- The class relation is a bisimulation: it respects acceptance and both letters. -/
def autBisimB (k : ℕ) : Bool :=
  (List.range (autM k)).all fun i => (List.range (autM k)).all fun j =>
    autCls k i != autCls k j || (autAcc k i == autAcc k j &&
      [1, 2].all fun a => autCls k (autStep k i a) == autCls k (autStep k j a))

/-- Subsets of one Moore class accept the same offset words. -/
theorem autBisim {k : ℕ} (hc : autCert k = true) (hb : autBisimB k = true) (v : List ℕ)
    (hv : IsAfsOffsetWord v) : ∀ i < autM k, ∀ j < autM k, autCls k i = autCls k j →
      autAcc k (autDRun k i v) = autAcc k (autDRun k j v) := by
  simp only [autBisimB, List.all_eq_true, List.mem_range, Bool.or_eq_true, bne_iff_ne, ne_eq,
    Bool.and_eq_true, beq_iff_eq, List.mem_cons, List.not_mem_nil, or_false] at hb
  induction v with
  | nil =>
    intro i hi j hj hij
    rcases hb i hi j hj with h | h
    · exact absurd hij h
    · exact h.1
  | cons a v ih =>
    intro i hi j hj hij
    rw [autOffset_cons] at hv
    rcases hb i hi j hj with h | h
    · exact absurd hij h
    · exact ih hv.2 _ (autCert_step hc hi hv.1).1 _ (autCert_step hc hj hv.1).1 (h.2 a hv.1)

/-- The classes are numbered `0..r-1`, each has its representative, and representatives of
distinct classes are separated by an offset word of length at most four. -/
def autClassB (k : ℕ) : Bool :=
  (List.range (autM k)).all (fun i => decide (autCls k i < autR k)) &&
  (List.range (autR k)).all (fun c => decide (autRep k c < autM k) && autCls k (autRep k c) == c) &&
  (List.range (autR k)).all fun c => (List.range (autR k)).all fun c' =>
    c == c' || (autPool 4).any fun v =>
      autAcc k (autDRun k (autRep k c) v) != autAcc k (autDRun k (autRep k c') v)

/-- Under the class check, `L_k` has `autR k` residual languages. -/
theorem residuals_encard_autR {k : ℕ} (hc : autCert k = true) (hw : autWitB k = true)
    (hb : autBisimB k = true) (hcl : autClassB k = true) :
    (residuals (windowLang k)).encard = autR k := by
  simp only [autClassB, Bool.and_eq_true, List.all_eq_true, List.mem_range, decide_eq_true_eq,
    beq_iff_eq, Bool.or_eq_true, List.any_eq_true, bne_iff_ne, ne_eq] at hcl
  obtain ⟨⟨hcls, hrep⟩, hsep⟩ := hcl
  have hres : ∀ i < autM k, ∀ j < autM k, autCls k i = autCls k j → autRes k i = autRes k j := by
    intro i hi j hj hij
    ext v
    simp only [autRes, Set.mem_ofPred_eq]
    exact and_congr_right fun hv => by rw [autBisim hc hb v hv i hi j hj hij]
  have himg : autRes k '' ↑(Finset.range (autM k)) =
      (fun c => autRes k (autRep k c)) '' ↑(Finset.range (autR k)) := by
    ext R
    simp only [Set.mem_image, Finset.coe_range, Set.mem_Iio]
    constructor
    · rintro ⟨i, hi, rfl⟩
      exact ⟨autCls k i, hcls i hi,
        hres _ (hrep _ (hcls i hi)).1 _ hi (hrep _ (hcls i hi)).2⟩
    · rintro ⟨c, hc', rfl⟩
      exact ⟨autRep k c, (hrep c hc').1, rfl⟩
  rw [residuals_eq_autRes hc hw, himg, Set.InjOn.encard_image, Set.encard_coe_eq_coe_finsetCard,
    Finset.card_range]
  intro c hc' c' hc'' h
  simp only [Finset.coe_range, Set.mem_Iio] at hc' hc''
  by_contra hne
  rcases hsep c hc' c' hc'' with h' | ⟨v, hv, hacc⟩
  · exact hne h'
  · have := Set.ext_iff.1 h v
    simp only [autRes, Set.mem_ofPred_eq, autPool_offset hv, true_and] at this
    cases h1 : autAcc k (autDRun k (autRep k c) v) <;>
      cases h2 : autAcc k (autDRun k (autRep k c') v) <;> simp_all

/-! ### The automata table -/

/-- The scale-`k` edge list. -/
def autEdges (k : ℕ) : List (List ℕ × ℕ × List ℕ) :=
  (autWindows k).flatMap fun u => [1, 2].flatMap fun a =>
    ((autWindows k).filter fun v => autEdgeB k u a v).map fun v => (u, a, v)

/-- `autEdges k` lists exactly the edges of `WindowEdge k`. -/
theorem mem_autEdges (k : ℕ) (e : List ℕ × ℕ × List ℕ) :
    e ∈ autEdges k ↔ WindowEdge k e.1 e.2.1 e.2.2 := by
  obtain ⟨u, a, v⟩ := e
  rw [windowEdge_iff_autEdgeB]
  simp only [autEdges, List.mem_flatMap, List.mem_map, List.mem_filter, List.mem_cons,
    List.not_mem_nil, or_false, Prod.mk.injEq]
  constructor
  · rintro ⟨u', hu, a', -, v', ⟨hv, he⟩, rfl, rfl, rfl⟩
    exact ⟨hu, hv, he⟩
  · rintro ⟨hu, hv, he⟩
    exact ⟨u, hu, a, autEdgeB_label he, v, ⟨hv, he⟩, rfl, rfl, rfl⟩

/-- A duplicate-free list has as many members as its length. -/
theorem autEncard_list {α : Type*} [DecidableEq α] (l : List α) (hl : l.Nodup) :
    {x | x ∈ l}.encard = l.length := by
  have : {x | x ∈ l} = ↑l.toFinset := by ext; simp
  rw [this, Set.encard_coe_eq_coe_finsetCard, List.toFinset_card_of_nodup hl]

/-- One row of the table: `n` windows, `e` edges, `m` reachable subsets, `r` residuals. -/
def autRowB (k n e m r : ℕ) : Bool :=
  autCert k && autWitB k && autSubDistinctB k && autBisimB k && autClassB k &&
    decide (autWindows k).Nodup && decide (autEdges k).Nodup && (autWindows k).length == n &&
    (autEdges k).length == e && autM k == m && autR k == r

/-- A row check gives the table's four counts. -/
theorem autRow {k n e m r : ℕ} (h : autRowB k n e m r = true) :
    (canonWindows k).encard = n ∧ (windowEdgeSet k).encard = e ∧
      (reachableSubsets k).encard = m ∧ (residuals (windowLang k)).encard = r := by
  simp only [autRowB, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨hc, hw⟩, hd⟩, hb⟩, hcl⟩, hn₁⟩, hn₂⟩, rfl⟩, rfl⟩, rfl⟩, rfl⟩ := h
  refine ⟨?_, ?_, reachableSubsets_encard_autM hc hw hd, residuals_encard_autR hc hw hb hcl⟩
  · have : canonWindows k = {x | x ∈ autWindows k} := by
      ext w
      exact mem_canonWindows_iff_autWindows k w
    rw [this, autEncard_list _ hn₁]
  · have : windowEdgeSet k = {x | x ∈ autEdges k} := by
      ext e
      exact (mem_autEdges k e).symm
    rw [this, autEncard_list _ hn₂]

/-- The `k = 3` row. -/
theorem autRow_three : autRowB 3 2 6 1 1 = true := by decide +kernel

/-- The `k = 4` row. -/
theorem autRow_four : autRowB 4 3 8 3 3 = true := by decide +kernel

/-- The `k = 5` row. -/
theorem autRow_five : autRowB 5 4 12 3 3 = true := by decide +kernel

/-- The `k = 6` row. -/
theorem autRow_six : autRowB 6 6 18 4 3 = true := by decide +kernel

/-- The `k = 7` row. -/
theorem autRow_seven : autRowB 7 9 28 6 6 = true := by decide +kernel

/-- The `k = 8` row. -/
theorem autRow_eight : autRowB 8 14 42 10 10 = true := by decide +kernel

/-- **D6, the table.** States, edges, reachable subsets and residual languages at
`k = 3..8`. -/
theorem automataTable_holds : automataTable := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact_mod_cast autRow autRow_three
  · exact_mod_cast autRow autRow_four
  · exact_mod_cast autRow autRow_five
  · exact_mod_cast autRow autRow_six
  · exact_mod_cast autRow autRow_seven
  · exact_mod_cast autRow autRow_eight

/-- The `k = 3` closure certificate. -/
theorem autCert_three : autCert 3 = true := by decide +kernel

/-- The `k = 4` closure certificate. -/
theorem autCert_four : autCert 4 = true := by decide +kernel

/-- The `k = 5` closure certificate. -/
theorem autCert_five : autCert 5 = true := by decide +kernel

/-- The `k = 6` closure certificate. -/
theorem autCert_six : autCert 6 = true := by decide +kernel

/-- The `k = 7` closure certificate. -/
theorem autCert_seven : autCert 7 = true := by decide +kernel

/-- The `k = 8` closure certificate. -/
theorem autCert_eight : autCert 8 = true := by decide +kernel

/-! ### Membership as a Boolean -/

/-- The offset-word test. -/
def autOffB (w : List ℕ) : Bool :=
  w.all fun a => a == 1 || a == 2

/-- `autOffB` decides the offset-word test. -/
theorem autOffB_iff (w : List ℕ) : autOffB w = true ↔ IsAfsOffsetWord w := by
  simp [autOffB, IsAfsOffsetWord]

/-- Membership in `L_k` through the determinized automaton. -/
def autMemB (k : ℕ) (w : List ℕ) : Bool :=
  autOffB w && autAcc k (autDRun k 0 w)

/-- Under the certificate, `autMemB k` decides membership in `L_k`. -/
theorem mem_windowLang_iff_autMemB {k : ℕ} (hc : autCert k = true) (w : List ℕ) :
    w ∈ windowLang k ↔ autMemB k w = true := by
  simp only [autMemB, Bool.and_eq_true, autOffB_iff]
  constructor
  · intro h
    have hw := autOffset_of_mem_windowLang h
    exact ⟨hw, (mem_windowLang_iff_autAcc hc hw).1 h⟩
  · rintro ⟨hw, h⟩
    exact (mem_windowLang_iff_autAcc hc hw).2 h

/-! ### Language comparisons -/

/-- A pair set closed under both letters in the product of two determinized automata, whose
pairs all carry acceptance at `k₁` to acceptance at `k₂`. -/
def autInclB (k₁ k₂ : ℕ) (P : List (ℕ × ℕ)) : Bool :=
  decide ((0, 0) ∈ P) && P.all fun p =>
    (!autAcc k₁ p.1 || autAcc k₂ p.2) &&
      [1, 2].all fun a => decide ((autStep k₁ p.1 a, autStep k₂ p.2 a) ∈ P)

/-- A product invariant gives the inclusion `L_{k₁} ⊆ L_{k₂}`. -/
theorem windowLang_subset_of_autInclB {k₁ k₂ : ℕ} (hc₁ : autCert k₁ = true)
    (hc₂ : autCert k₂ = true) {P : List (ℕ × ℕ)} (h : autInclB k₁ k₂ P = true) :
    windowLang k₁ ⊆ windowLang k₂ := by
  simp only [autInclB, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, Bool.or_eq_true,
    Bool.not_eq_true', List.mem_cons, List.not_mem_nil, or_false] at h
  obtain ⟨h0, hP⟩ := h
  have run : ∀ w, IsAfsOffsetWord w → ∀ p ∈ P, (autDRun k₁ p.1 w, autDRun k₂ p.2 w) ∈ P := by
    intro w hw
    induction w with
    | nil => intro p hp; exact hp
    | cons a w ih =>
      intro p hp
      rw [autOffset_cons] at hw
      exact ih hw.2 _ ((hP p hp).2 a hw.1)
  intro w hw
  have ho := autOffset_of_mem_windowLang hw
  rw [mem_windowLang_iff_autAcc hc₁ ho] at hw
  rw [mem_windowLang_iff_autAcc hc₂ ho]
  rcases (hP _ (run w ho _ h0)).1 with h | h
  · simp [hw] at h
  · exact h

/-- A word accepted by `autMemB k` lies in `L_k`. -/
theorem mem_windowLang_of_autMemB {k : ℕ} (hc : autCert k = true) {w : List ℕ}
    (h : autMemB k w = true) : w ∈ windowLang k :=
  (mem_windowLang_iff_autMemB hc w).2 h

/-- A word rejected by `autMemB k` lies outside `L_k`. -/
theorem not_mem_windowLang_of_autMemB {k : ℕ} (hc : autCert k = true) {w : List ℕ}
    (h : autMemB k w = false) : w ∉ windowLang k := by
  rw [mem_windowLang_iff_autMemB hc]
  simp [h]

/-! ### Exhaustive checks over offset words -/

/-- `p` holds on every offset word of length `n` (the words are generated, not stored). -/
def autAllWords : ℕ → (List ℕ → Bool) → Bool
  | 0, p => p []
  | n + 1, p => autAllWords n (fun w => p (1 :: w)) && autAllWords n (fun w => p (2 :: w))

/-- `autAllWords n p` gives `p` on every offset word of length `n`. -/
theorem autAllWords_spec (n : ℕ) : ∀ p : List ℕ → Bool, autAllWords n p = true →
    ∀ w, IsAfsOffsetWord w → w.length = n → p w = true := by
  induction n with
  | zero =>
    intro p h w _ hl
    rw [List.length_eq_zero_iff.1 hl]
    exact h
  | succ n ih =>
    intro p h w hw hl
    simp only [autAllWords, Bool.and_eq_true] at h
    cases w with
    | nil => simp at hl
    | cons a w =>
      rw [autOffset_cons] at hw
      simp only [List.length_cons, Nat.add_right_cancel_iff] at hl
      rcases hw.1 with rfl | rfl
      · exact ih _ h.1 w hw.2 hl
      · exact ih _ h.2 w hw.2 hl

/-- No word shorter than `B` lies in `L_{k₁} \ L_{k₂}`. -/
def autShortB (k₁ k₂ B : ℕ) : Bool :=
  (List.range B).all fun n => autAllWords n fun w => !autMemB k₁ w || autMemB k₂ w

/-- Under the short-word check, every word of `L_{k₁} \ L_{k₂}` has length at least `B`. -/
theorem le_length_of_autShortB {k₁ k₂ B : ℕ} (hc₁ : autCert k₁ = true) (hc₂ : autCert k₂ = true)
    (h : autShortB k₁ k₂ B = true) : ∀ w ∈ windowLang k₁ \ windowLang k₂, B ≤ w.length := by
  rintro w ⟨h₁, h₂⟩
  by_contra hB
  simp only [autShortB, List.all_eq_true, List.mem_range] at h
  have := autAllWords_spec _ _ (h w.length (by omega)) w (autOffset_of_mem_windowLang h₁) rfl
  simp only [Bool.or_eq_true, Bool.not_eq_true'] at this
  rcases this with h | h
  · rw [mem_windowLang_iff_autMemB hc₁] at h₁
    simp [h₁] at h
  · exact h₂ ((mem_windowLang_iff_autMemB hc₂ w).2 h)

/-- The subset run from no windows stays empty. -/
theorem autRunS_nil (k : ℕ) (v : List ℕ) : autRunS k [] v = [] := by
  induction v with
  | nil => rfl
  | cons a v ih =>
    have : autPost k [] a = [] := by simp [autPost]
    rw [show autRunS k [] (a :: v) = autRunS k (autPost k [] a) v from rfl, this, ih]

/-- `L_k` is prefix-closed. -/
theorem autWindowLang_prefix {k : ℕ} {w v : List ℕ} (h : w ++ v ∈ windowLang k) :
    w ∈ windowLang k := by
  rw [mem_windowLang_iff_autRunS] at h ⊢
  intro hw
  apply h
  have : autRunS k (autWindows k) (w ++ v) = autRunS k (autRunS k (autWindows k) w) v := by
    simp [autRunS, List.foldl_append]
  rw [this, hw, autRunS_nil]

/-- Depth-first search through `L_k` to depth `n`: each one-letter extension `u ++ [b]` either
lies in `L_k` (and is searched further), or has its tail outside `L_k`, or lies in `F`. -/
def autMFDfs (k : ℕ) (F : List (List ℕ)) : ℕ → List ℕ → Bool
  | 0, _ => true
  | n + 1, u => [1, 2].all fun b =>
      bif autMemB k (u ++ [b]) then autMFDfs k F n (u ++ [b])
      else !autMemB k (u ++ [b]).tail || decide (u ++ [b] ∈ F)

/-- Under the search check, every extension `u ++ v` by a nonempty offset word of length at most `n`
that lies outside `L_k` while both its one-letter truncations lie in `L_k` is listed in `F`. -/
theorem autMFDfs_spec {k : ℕ} (hc : autCert k = true) {F : List (List ℕ)} (n : ℕ) :
    ∀ u, autMFDfs k F n u = true → ∀ v : List ℕ, v ≠ [] → IsAfsOffsetWord v → v.length ≤ n →
      u ++ v ∉ windowLang k → (u ++ v).dropLast ∈ windowLang k →
      (u ++ v).tail ∈ windowLang k → u ++ v ∈ F := by
  induction n with
  | zero =>
    intro u _ v hv _ hl
    exact absurd (List.length_eq_zero_iff.1 (by omega)) hv
  | succ n ih =>
    intro u hu v hv ho hl hn hd ht
    obtain ⟨b, v', rfl⟩ := List.exists_cons_of_ne_nil hv
    rw [autOffset_cons] at ho
    simp only [autMFDfs, List.all_eq_true, List.mem_cons, List.not_mem_nil, or_false] at hu
    have hb := hu b ho.1
    have e : u ++ b :: v' = (u ++ [b]) ++ v' := by simp
    by_cases hm : autMemB k (u ++ [b]) = true
    · rw [hm, Bool.cond_true] at hb
      by_cases hv' : v' = []
      · subst hv'
        exact absurd ((mem_windowLang_iff_autMemB hc _).2 hm) hn
      · rw [e] at hn hd ht ⊢
        exact ih _ hb v' hv' ho.2 (by simp only [List.length_cons] at hl; omega) hn hd ht
    · rw [Bool.not_eq_true] at hm
      rw [hm, Bool.cond_false] at hb
      rcases v' with _ | ⟨c, v''⟩
      · simp only [Bool.or_eq_true, Bool.not_eq_true', decide_eq_true_eq] at hb
        rcases hb with h | h
        · rw [mem_windowLang_iff_autMemB hc] at ht
          simp [h] at ht
        · exact h
      · exfalso
        have e2 : (u ++ b :: c :: v'').dropLast = (u ++ [b]) ++ (c :: v'').dropLast := by
          rw [show u ++ b :: c :: v'' = (u ++ [b]) ++ (c :: v'') by simp,
            List.dropLast_append_of_ne_nil (by simp)]
        rw [e2] at hd
        have hp := autWindowLang_prefix hd
        rw [mem_windowLang_iff_autMemB hc] at hp
        simp [hm] at hp

/-- The minimal forbidden factors of `L_k` through length 12 are exactly the list `F`: the
search finds no others, and each listed word is one. -/
def autMinForbB (k : ℕ) (F : List (List ℕ)) : Bool :=
  autMemB k [] && autMFDfs k F 12 [] &&
    F.all fun w => autOffB w && decide (1 ≤ w.length ∧ w.length ≤ 12) && !autMemB k w &&
      autMemB k w.dropLast && autMemB k w.tail

/-- Under the search check, the minimal forbidden factors of `L_k` through length 12 are the listed
words. -/
theorem minForbidden_eq_of_autMinForbB {k : ℕ} (hc : autCert k = true) {F : List (List ℕ)}
    (h : autMinForbB k F = true) : minForbidden (windowLang k) 12 = {w | w ∈ F} := by
  simp only [autMinForbB, Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq, autOffB_iff,
    Bool.not_eq_true'] at h
  obtain ⟨⟨hnil, hdfs⟩, hF⟩ := h
  have hnil' := mem_windowLang_of_autMemB hc hnil
  ext w
  simp only [minForbidden, Set.mem_ofPred_eq]
  constructor
  · rintro ⟨ho, h1, h12, hn, hor⟩
    have hd : w.dropLast ∈ windowLang k ∧ w.tail ∈ windowLang k := by
      rcases hor with hl | h
      · obtain ⟨b, rfl⟩ := List.length_eq_one_iff.1 hl
        exact ⟨hnil', hnil'⟩
      · exact h
    have := autMFDfs_spec hc 12 [] hdfs w (by rintro rfl; simp at h1) ho h12
      (by simpa using hn) (by simpa using hd.1) (by simpa using hd.2)
    simpa using this
  · intro hm
    obtain ⟨⟨⟨⟨ho, h1, h12⟩, hn⟩, hd⟩, ht⟩ := hF w hm
    exact ⟨ho, h1, h12, not_mem_windowLang_of_autMemB hc hn,
      Or.inr ⟨mem_windowLang_of_autMemB hc hd, mem_windowLang_of_autMemB hc ht⟩⟩

/-! ### The language chain -/

/-- `L_3` has no minimal forbidden factor through length 12. -/
theorem autMinForb_three : autMinForbB 3 [] = true := by decide +kernel

/-- The minimal forbidden factors of `L_4` through length 12. -/
theorem autMinForb_four : autMinForbB 4 [[1, 1]] = true := by decide +kernel

/-- The minimal forbidden factors of `L_5` through length 12. -/
theorem autMinForb_five : autMinForbB 5 [[1, 1]] = true := by decide +kernel

/-- The minimal forbidden factors of `L_6` through length 12. -/
theorem autMinForb_six : autMinForbB 6 [[1, 1]] = true := by decide +kernel

/-- The minimal forbidden factors of `L_7` through length 12. -/
theorem autMinForb_seven : autMinForbB 7 [[1, 1], [1, 2, 1, 2, 1]] = true := by decide +kernel

/-- The minimal forbidden factors of `L_8` through length 12. -/
theorem autMinForb_eight :
    autMinForbB 8 [[1, 1], [1, 2, 1], [2, 2, 2, 2, 2], [2, 2, 2, 2, 1, 2, 2, 2, 2]] = true := by
  decide +kernel

/-- **D6, the language chain.** `L_8 ⊂ L_7 ⊂ L_6 = L_5 = L_4 ⊂ L_3 = {1,2}*` with shortest
separating words `11`, `12121`, `121`, and the minimal forbidden factors through length 12. -/
theorem languageChain_holds : languageChain := by
  have c3 := autCert_three
  have c4 := autCert_four
  have c5 := autCert_five
  have c6 := autCert_six
  have c7 := autCert_seven
  have c8 := autCert_eight
  have L3 : windowLang 3 = {w | IsAfsOffsetWord w} := by
    ext w
    refine ⟨autOffset_of_mem_windowLang, fun hw => (mem_windowLang_iff_autAcc c3 hw).2 ?_⟩
    have := (autRunS_full c3 hw).2
    have h0 : autDRun 3 0 w = 0 := by
      have : autM 3 = 1 := rfl
      omega
    rw [h0]
    decide
  have s43 : windowLang 4 ⊆ windowLang 3 := by
    rw [L3]
    exact fun w hw => autOffset_of_mem_windowLang hw
  have s54 : windowLang 5 ⊆ windowLang 4 :=
    windowLang_subset_of_autInclB c5 c4 (P := [(0, 0), (1, 1), (2, 2)]) (by decide +kernel)
  have s45 : windowLang 4 ⊆ windowLang 5 :=
    windowLang_subset_of_autInclB c4 c5 (P := [(0, 0), (1, 1), (2, 2)]) (by decide +kernel)
  have s64 : windowLang 6 ⊆ windowLang 4 :=
    windowLang_subset_of_autInclB c6 c4 (P := [(0, 0), (1, 1), (2, 2), (3, 0)]) (by decide +kernel)
  have s46 : windowLang 4 ⊆ windowLang 6 :=
    windowLang_subset_of_autInclB c4 c6 (P := [(0, 0), (1, 1), (2, 2), (0, 3)]) (by decide +kernel)
  have s76 : windowLang 7 ⊆ windowLang 6 :=
    windowLang_subset_of_autInclB c7 c6
      (P := [(0, 0), (1, 1), (2, 2), (3, 3), (4, 1), (5, 3), (2, 1), (2, 3), (2, 0)])
      (by decide +kernel)
  have s87 : windowLang 8 ⊆ windowLang 7 :=
    windowLang_subset_of_autInclB c8 c7
      (P := [(0, 0), (1, 1), (2, 0), (3, 2), (4, 3), (5, 0), (3, 4), (6, 0), (3, 5), (7, 0),
        (3, 0), (8, 1), (3, 1), (9, 3), (3, 3)])
      (by decide +kernel)
  have w11 : [1, 1] ∈ windowLang 3 \ windowLang 4 :=
    ⟨mem_windowLang_of_autMemB c3 (by decide +kernel),
      not_mem_windowLang_of_autMemB c4 (by decide +kernel)⟩
  have w12121 : [1, 2, 1, 2, 1] ∈ windowLang 6 \ windowLang 7 :=
    ⟨mem_windowLang_of_autMemB c6 (by decide +kernel),
      not_mem_windowLang_of_autMemB c7 (by decide +kernel)⟩
  have w121 : [1, 2, 1] ∈ windowLang 7 \ windowLang 8 :=
    ⟨mem_windowLang_of_autMemB c7 (by decide +kernel),
      not_mem_windowLang_of_autMemB c8 (by decide +kernel)⟩
  refine ⟨L3, Set.Subset.antisymm s54 s45, Set.Subset.antisymm s64 s46,
    (Set.ssubset_iff_of_subset s43).2 ⟨_, w11.1, w11.2⟩,
    (Set.ssubset_iff_of_subset s76).2 ⟨_, w12121.1, w12121.2⟩,
    (Set.ssubset_iff_of_subset s87).2 ⟨_, w121.1, w121.2⟩,
    ⟨w11, le_length_of_autShortB c3 c4 (by decide +kernel)⟩,
    ⟨w12121, le_length_of_autShortB c6 c7 (by decide +kernel)⟩,
    ⟨w121, le_length_of_autShortB c7 c8 (by decide +kernel)⟩, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [minForbidden_eq_of_autMinForbB c3 autMinForb_three]
    ext w
    simp
  · rw [minForbidden_eq_of_autMinForbB c4 autMinForb_four]
    ext w
    simp
  · rw [minForbidden_eq_of_autMinForbB c5 autMinForb_five]
    ext w
    simp
  · rw [minForbidden_eq_of_autMinForbB c6 autMinForb_six]
    ext w
    simp
  · rw [minForbidden_eq_of_autMinForbB c7 autMinForb_seven]
    ext w
    simp
  · rw [minForbidden_eq_of_autMinForbB c8 autMinForb_eight]
    ext w
    simp

/-! ### The k = 8 cycle band -/

/-- The lower potential (scaled by 3) on the `k = 8` windows, in `autWindows 8` order:
`3a - 5 + P(u) - P(v) ≥ 0` on every edge `u -a-> v`. -/
def autPotLoL : List ℤ := [-2, -2, -2, -2, -2, -1, -1, -1, -1, 0, 0, 0, 0, 0]

/-- The upper potential (scaled by 4): `7 - 4a + Q(u) - Q(v) ≥ 0` on every edge. -/
def autPotHiL : List ℤ := [0, 0, -1, -1, -1, -2, -2, -2, -3, -3, -3, -3, -4, -4]

/-- The lower potential of a window (`0` off `W_8`). -/
def autPotLo (q : List ℕ) : ℤ := autPotLoL.getD ((autWindows 8).idxOf q) 0

/-- The upper potential of a window (`0` off `W_8`). -/
def autPotHi (q : List ℕ) : ℤ := autPotHiL.getD ((autWindows 8).idxOf q) 0

/-- Entries of a list in `[lo, 0]`, read with default `0`, stay in `[lo, 0]`. -/
theorem autPot_getD_bounds {l : List ℤ} {lo : ℤ} (h : ∀ x ∈ l, lo ≤ x ∧ x ≤ 0) (hlo : lo ≤ 0)
    (i : ℕ) : lo ≤ l.getD i 0 ∧ l.getD i 0 ≤ 0 := by
  rw [List.getD_eq_getElem?_getD]
  cases hx : l[i]? with
  | none => simpa using hlo
  | some x => simpa using h x (List.mem_of_getElem? hx)

/-- The lower potential lies in `[-2, 0]`. -/
theorem autPotLo_bounds (q : List ℕ) : -2 ≤ autPotLo q ∧ autPotLo q ≤ 0 :=
  autPot_getD_bounds (by decide) (by decide) _

/-- The upper potential lies in `[-4, 0]`. -/
theorem autPotHi_bounds (q : List ℕ) : -4 ≤ autPotHi q ∧ autPotHi q ≤ 0 :=
  autPot_getD_bounds (by decide) (by decide) _

/-- Both potential inequalities on every `k = 8` edge. -/
def autPotB : Bool :=
  (autWindows 8).all fun u => [1, 2].all fun a => (autWindows 8).all fun v =>
    !autEdgeB 8 u a v || (decide (5 + autPotLo v ≤ 3 * (a : ℤ) + autPotLo u) &&
      decide (4 * (a : ℤ) + autPotHi v ≤ 7 + autPotHi u))

/-- Both potential inequalities hold on every `k = 8` edge. -/
theorem autPotB_eq : autPotB = true := by
  decide +kernel

/-- The two potential inequalities on one `k = 8` edge. -/
theorem autPot_edge {u : List ℕ} {a : ℕ} {v : List ℕ} (he : WindowEdge 8 u a v) :
    5 + autPotLo v ≤ 3 * (a : ℤ) + autPotLo u ∧ 4 * (a : ℤ) + autPotHi v ≤ 7 + autPotHi u := by
  rw [windowEdge_iff_autEdgeB] at he
  obtain ⟨hu, hv, he⟩ := he
  have h := autPotB_eq
  simp only [autPotB, List.all_eq_true, Bool.or_eq_true, Bool.not_eq_true', Bool.and_eq_true,
    decide_eq_true_eq, List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h u hu a (autEdgeB_label he) v hv with h | h
  · simp [he] at h
  · exact h

/-- The potentials telescope along a finite path. -/
theorem autPot_run {q w q' : List ℕ} (hr : AutRun 8 q w q') :
    5 * (w.length : ℤ) + autPotLo q' ≤ 3 * (w.sum : ℤ) + autPotLo q ∧
      4 * (w.sum : ℤ) + autPotHi q' ≤ 7 * (w.length : ℤ) + autPotHi q := by
  induction hr with
  | nil => simp
  | cons he _ ih =>
    have := autPot_edge he
    simp only [List.length_cons, List.sum_cons, Nat.cast_add, Nat.cast_one]
    constructor <;> linarith [ih.1, ih.2, this.1, this.2]

/-- The potentials telescope along the first `N` edges of an infinite path. -/
theorem autPot_path {δ : ℕ → ℕ} {σ : ℕ → List ℕ}
    (hσ : ∀ i, WindowEdge 8 (σ i) (δ i) (σ (i + 1))) (N : ℕ) :
    5 * (N : ℤ) + autPotLo (σ N) ≤ 3 * ∑ i ∈ Finset.range N, (δ i : ℤ) + autPotLo (σ 0) ∧
      4 * ∑ i ∈ Finset.range N, (δ i : ℤ) + autPotHi (σ N) ≤ 7 * (N : ℤ) + autPotHi (σ 0) := by
  induction N with
  | zero => simp
  | succ N ih =>
    have := autPot_edge (hσ N)
    rw [Finset.sum_range_succ]
    push_cast
    constructor <;> linarith [ih.1, ih.2, this.1, this.2]

/-- An edge from the Boolean test. -/
theorem autEdge_of {k : ℕ} {u : List ℕ} {a : ℕ} {v : List ℕ}
    (h : u ∈ autWindows k ∧ v ∈ autWindows k ∧ autEdgeB k u a v = true) : WindowEdge k u a v :=
  (windowEdge_iff_autEdgeB k u a v).2 h

/-- **D6, the cycle band.** At `k = 8` every cycle mean lies in `[5/3, 7/4]`, both ends are
attained (`221`, `2221`), and every infinite path's mean offset is eventually within any `ε` of
the band. -/
theorem cycleBand_holds : cycleBand := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rintro w ⟨hne, q, -, hp⟩
    obtain ⟨h1, h2⟩ := autPot_run ((windowPath_iff_autRun 8 w q q).1 hp)
    have hl : (0 : ℝ) < w.length := by exact_mod_cast List.length_pos_iff.2 hne
    have h1' : (5 : ℝ) * w.length ≤ 3 * w.sum := by
      exact_mod_cast (by linarith : 5 * (w.length : ℤ) ≤ 3 * w.sum)
    have h2' : (4 : ℝ) * w.sum ≤ 7 * w.length := by
      exact_mod_cast (by linarith : 4 * (w.sum : ℤ) ≤ 7 * w.length)
    unfold meanLabel
    constructor
    · rw [le_div_iff₀ hl]; linarith
    · rw [div_le_iff₀ hl]; linarith
  -- `221` around `20011012 → 02100212 → 00220212`
  · refine ⟨by simp, [2, 0, 0, 1, 1, 0, 1, 2],
      (mem_canonWindows_iff_autWindows _ _).2 (by decide +kernel),
      (windowPath_iff_autRun _ _ _ _).2 ?_⟩
    exact .cons (autEdge_of (v := [0, 2, 1, 0, 0, 2, 1, 2]) (by decide +kernel))
      (.cons (autEdge_of (v := [0, 0, 2, 2, 0, 2, 1, 2]) (by decide +kernel))
      (.cons (autEdge_of (v := [2, 0, 0, 1, 1, 0, 1, 2]) (by decide +kernel)) (.nil _)))
  -- `2221` around `00011012 → 01211012 → 02100212 → 00220212`
  · refine ⟨by simp, [0, 0, 0, 1, 1, 0, 1, 2],
      (mem_canonWindows_iff_autWindows _ _).2 (by decide +kernel),
      (windowPath_iff_autRun _ _ _ _).2 ?_⟩
    exact .cons (autEdge_of (v := [0, 1, 2, 1, 1, 0, 1, 2]) (by decide +kernel))
      (.cons (autEdge_of (v := [0, 2, 1, 0, 0, 2, 1, 2]) (by decide +kernel))
      (.cons (autEdge_of (v := [0, 0, 2, 2, 0, 2, 1, 2]) (by decide +kernel))
      (.cons (autEdge_of (v := [0, 0, 0, 1, 1, 0, 1, 2]) (by decide +kernel)) (.nil _))))
  · rintro δ ⟨σ, hσ⟩ ε hε
    rw [Filter.eventually_atTop]
    obtain ⟨N₀, hN₀⟩ := exists_nat_gt (1 / ε)
    refine ⟨N₀ + 1, fun N hN => ?_⟩
    obtain ⟨h1, h2⟩ := autPot_path hσ N
    have l1 : 5 * (N : ℤ) - 2 ≤ 3 * ∑ i ∈ Finset.range N, (δ i : ℤ) := by
      linarith [(autPotLo_bounds (σ N)).1, (autPotLo_bounds (σ 0)).2]
    have l2 : 4 * ∑ i ∈ Finset.range N, (δ i : ℤ) ≤ 7 * (N : ℤ) + 4 := by
      linarith [(autPotHi_bounds (σ N)).1, (autPotHi_bounds (σ 0)).2]
    have r1 : (5 : ℝ) * N - 2 ≤ 3 * ∑ i ∈ Finset.range N, (δ i : ℝ) := by exact_mod_cast l1
    have r2 : 4 * ∑ i ∈ Finset.range N, (δ i : ℝ) ≤ 7 * N + 4 := by exact_mod_cast l2
    have hNpos : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
    have hεN : 1 ≤ ε * N := by
      have h' : (1 : ℝ) / ε < N := lt_of_lt_of_le hN₀ (by exact_mod_cast (by omega : N₀ ≤ N))
      rw [div_lt_iff₀ hε] at h'
      linarith
    constructor
    · rw [le_div_iff₀ hNpos]; linarith
    · rw [div_le_iff₀ hNpos]; linarith

end Collatz.L607
