import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Flowcharts
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Machines

/-!
# Sweep tables: flowcharts as complete counter machines

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. A well-formed flowchart `M` over counters `0, 1` with
states below `N` becomes a table in Kari and Ollinger's format with states
`2q` (state `q` running forwards) and `2q + 1` (running backwards): forwards
takes `M.F`, backwards takes `M.B`, and a stuck step switches direction,
incrementing counter `2` when the switch bumps (`sweepTable`). The table lists
one instruction per state and zero pattern (`Flow.cell`), and each cell reads
only its state's instruction, annotation and the instructions of the
predecessors the annotation names (`Flow.cell_congr`).

The table's step is the semantic sweep `Flow.sweep` on counters `ℕ → ℕ`
(`step_sweepTable`), which is injective (`Flow.sweep_inj`); so the table is
well-formed, complete, deterministic and injective (`promise_sweepTable`).
-/

namespace Collatz.CtCycleFiniteness

namespace Sweep

/-- Whether each counter is positive. -/
def posOf (v : ℕ → ℕ) (i : ℕ) : Bool := decide (0 < v i)

/-- The positive counters a zero pattern records. -/
def posL (u : List Bool) (i : ℕ) : Bool := u.getD i false

/-- Change counter `i` by `op - 1`. -/
def applyOp (i op : ℕ) (v : ℕ → ℕ) : ℕ → ℕ := Function.update v i (v i + op - 1)

/-- Increment counter `2`. -/
def bump (v : ℕ → ℕ) : ℕ → ℕ := Function.update v 2 (v 2 + 1)

/-- The counters after a switch, bumped or not. -/
def switch (b : Bool) (v : ℕ → ℕ) : ℕ → ℕ := if b then bump v else v

/-- A counter vector as counters `ℕ → ℕ`, zero from `k` on. -/
def emb {k : ℕ} (c : Fin k → ℕ) : ℕ → ℕ := fun j => if h : j < k then c ⟨j, h⟩ else 0

/-- Every zero pattern of `k` counters. -/
def allPats : ℕ → List (List Bool)
  | 0 => [[]]
  | k + 1 => (allPats k).flatMap fun u => [false :: u, true :: u]

lemma length_of_mem_allPats {k : ℕ} {u : List Bool} (h : u ∈ allPats k) : u.length = k := by
  induction k generalizing u with
  | zero => simp [allPats] at h; simp [h]
  | succ k ih =>
    simp only [allPats, List.mem_flatMap, List.mem_cons, List.not_mem_nil, or_false] at h
    obtain ⟨u', hu', rfl | rfl⟩ := h <;> simp [ih hu']

lemma pattern_mem_allPats {k : ℕ} (c : Fin k → ℕ) : pattern c ∈ allPats k := by
  induction k with
  | zero => simp [pattern, allPats]
  | succ k ih =>
    simp only [allPats, List.mem_flatMap, List.mem_cons, List.not_mem_nil, or_false]
    refine ⟨pattern fun j : Fin k => c j.succ, ih _, ?_⟩
    simp only [pattern, List.ofFn_succ]
    cases decide (0 < c 0) <;> simp

lemma posL_pattern {k : ℕ} (c : Fin k → ℕ) : posL (pattern c) = posOf (emb c) := by
  funext i
  simp only [posL, pattern, posOf, emb]
  split_ifs with h
  · rw [List.getD_eq_getElem _ _ (by simpa using h)]
    simp
  · rw [List.getD_eq_default _ _ (by simpa using h)]
    simp

lemma emb_inj {k : ℕ} {c₁ c₂ : Fin k → ℕ} (h : emb c₁ = emb c₂) : c₁ = c₂ := by
  funext j
  have := congrFun h j
  simpa [emb, j.isLt] using this

lemma emb_low {k : ℕ} (c : Fin k → ℕ) : Low k (emb c) := by
  intro j hj
  simp [emb, Nat.not_lt.mpr hj]

lemma emb_of_low {k : ℕ} {v : ℕ → ℕ} (hv : Low k v) : emb (fun j : Fin k => v j) = v := by
  funext j
  simp only [emb]
  split_ifs with h
  · rfl
  · exact (hv j (Nat.not_lt.mp h)).symm

lemma emb_act {k : ℕ} (ι : Instr) (h : ι.ctr < k) (c : Fin k → ℕ) :
    emb (ι.act c) = applyOp ι.ctr ι.op (emb c) := by
  funext j
  simp only [emb, Instr.act, applyOp, Function.update_apply]
  split_ifs with h₁ h₂ h₂ <;> simp_all

lemma applyOp_switch (b : Bool) (v : ℕ → ℕ) :
    applyOp (if b then 2 else 0) (if b then 2 else 1) v = switch b v := by
  cases b
  · simp [applyOp, switch]
  · simp [applyOp, switch, bump]

lemma switch_inj {b : Bool} {v₁ v₂ : ℕ → ℕ} (h : switch b v₁ = switch b v₂) : v₁ = v₂ := by
  cases b
  · exact h
  · funext j
    have := congrFun h j
    by_cases hj : j = 2
    · subst hj; simpa [switch, bump] using this
    · simpa [switch, bump, hj] using this

lemma switch_apply_two (b : Bool) (v : ℕ → ℕ) :
    switch b v 2 = v 2 + if b then 1 else 0 := by
  cases b <;> simp [switch, bump]

lemma posOf_switch (b : Bool) (v : ℕ → ℕ) {i : ℕ} (hi : i < 2) :
    posOf (switch b v) i = posOf v i := by
  cases b
  · rfl
  · simp [posOf, switch, bump, show i ≠ 2 by omega]

end Sweep

open Sweep

namespace Flow

variable (M : Flow)

/-- The counter, change and target of the forward step at a zero pattern. -/
def fwdAct (q : ℕ) (pos : ℕ → Bool) : Option (ℕ × ℕ × ℕ) :=
  match M.fwd q with
  | .inc i t => some (i, 2, t)
  | .dec i t => if pos i then some (i, 0, t) else none
  | .test i t₀ t₁ => some (i, 1, if pos i then t₁ else t₀)
  | .stop => none

/-- The counter, change and target of undoing the edge from `s` into `t`. -/
def undoAct (s t : ℕ) (pos : ℕ → Bool) : Option (ℕ × ℕ × ℕ) :=
  match M.fwd s with
  | .inc i _ => if pos i then some (i, 0, s) else none
  | .dec i _ => some (i, 2, s)
  | .test i t₀ _ => if (!pos i) = decide (t = t₀) then some (i, 1, s) else none
  | .stop => none

/-- The counter, change and target of the backward step at a zero pattern. -/
def bwdAct (q : ℕ) (pos : ℕ → Bool) : Option (ℕ × ℕ × ℕ) :=
  match M.bwd q with
  | .none => none
  | .single s => M.undoAct s q pos
  | .join i s₀ s₁ => if pos i then M.undoAct s₁ q pos else M.undoAct s₀ q pos

variable {M}

lemma F_eq (q : ℕ) (v : ℕ → ℕ) :
    M.F (q, v) = (M.fwdAct q (posOf v)).map fun a => (a.2.2, applyOp a.1 a.2.1 v) := by
  simp only [F, fwdAct, posOf]
  cases M.fwd q with
  | inc i t => simp [applyOp]
  | dec i t => by_cases h : 0 < v i <;> simp [h, applyOp]
  | test i t₀ t₁ =>
    by_cases h : v i = 0
    · simp [h, applyOp]
    · simp [h, Nat.pos_of_ne_zero h, applyOp]
  | stop => rfl

lemma undo_eq (s t : ℕ) (v : ℕ → ℕ) :
    M.undo s t v = (M.undoAct s t (posOf v)).map fun a => (a.2.2, applyOp a.1 a.2.1 v) := by
  simp only [undo, undoAct, posOf]
  cases M.fwd s with
  | inc i _ => by_cases h : 0 < v i <;> simp [h, applyOp]
  | dec i _ => simp [applyOp]
  | test i t₀ _ =>
    by_cases h : v i = 0 <;> by_cases ht : t = t₀ <;>
      simp [h, ht, Nat.pos_iff_ne_zero, applyOp]
  | stop => rfl

lemma B_eq (q : ℕ) (v : ℕ → ℕ) :
    M.B (q, v) = (M.bwdAct q (posOf v)).map fun a => (a.2.2, applyOp a.1 a.2.1 v) := by
  simp only [B, bwdAct]
  cases M.bwd q with
  | none => rfl
  | single s => exact undo_eq s q v
  | join i s₀ s₁ =>
    by_cases h : v i = 0
    · simp [h, posOf, undo_eq]
    · simp [h, posOf, Nat.pos_of_ne_zero h, undo_eq]

lemma fwdAct_spec {q : ℕ} {pos : ℕ → Bool} {i op t : ℕ}
    (h : M.fwdAct q pos = some (i, op, t)) :
    i = (M.fwd q).ctr ∧ (M.fwd q).Into t ∧ op ≤ 2 ∧ (op = 0 → pos i = true) := by
  simp only [fwdAct] at h
  cases hf : M.fwd q with
  | inc i' t' =>
    simp only [hf, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl, rfl⟩ := h
    simp [Fwd.ctr, Fwd.Into]
  | dec i' t' =>
    simp only [hf] at h
    split_ifs at h with hp
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl, rfl⟩ := h
    simp [Fwd.ctr, Fwd.Into, hp]
  | test i' t₀ t₁ =>
    simp only [hf, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl, rfl⟩ := h
    simp only [Fwd.ctr, Fwd.Into, true_and]
    refine ⟨?_, by omega, by omega⟩
    split_ifs <;> simp
  | stop => simp [hf] at h

lemma undoAct_spec {s t : ℕ} {pos : ℕ → Bool} {i op s' : ℕ}
    (h : M.undoAct s t pos = some (i, op, s')) :
    s' = s ∧ i = (M.fwd s).ctr ∧ op ≤ 2 ∧ (op = 0 → pos i = true) := by
  simp only [undoAct] at h
  cases hf : M.fwd s with
  | inc i' _ =>
    simp only [hf] at h
    split_ifs at h with hp
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl, rfl⟩ := h
    simp [Fwd.ctr, hp]
  | dec i' _ =>
    simp only [hf, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl, rfl⟩ := h
    simp [Fwd.ctr]
  | test i' t₀ _ =>
    simp only [hf] at h
    split_ifs at h
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl, rfl⟩ := h
    simp [Fwd.ctr]
  | stop => simp [hf] at h

lemma bwdAct_spec {q : ℕ} {pos : ℕ → Bool} {i op s : ℕ}
    (h : M.bwdAct q pos = some (i, op, s)) :
    (M.bwd q).From s ∧ i = (M.fwd s).ctr ∧ op ≤ 2 ∧ (op = 0 → pos i = true) := by
  simp only [bwdAct] at h
  cases hb : M.bwd q with
  | none => simp [hb] at h
  | single s₀ =>
    simp only [hb] at h
    obtain ⟨rfl, h⟩ := undoAct_spec h
    exact ⟨rfl, h⟩
  | join j s₀ s₁ =>
    simp only [hb] at h
    split_ifs at h
    · obtain ⟨rfl, h⟩ := undoAct_spec h
      exact ⟨Or.inr rfl, h⟩
    · obtain ⟨rfl, h⟩ := undoAct_spec h
      exact ⟨Or.inl rfl, h⟩

lemma fwdAct_congr (hU : M.Uses 2) (q : ℕ) {pos pos' : ℕ → Bool}
    (h : ∀ i < 2, pos i = pos' i) : M.fwdAct q pos = M.fwdAct q pos' := by
  have hc := (hU q).1
  simp only [fwdAct]
  cases hf : M.fwd q <;> simp only [hf, Fwd.ctr] at hc <;> simp [h _ hc]

lemma undoAct_congr (hU : M.Uses 2) (s t : ℕ) {pos pos' : ℕ → Bool}
    (h : ∀ i < 2, pos i = pos' i) : M.undoAct s t pos = M.undoAct s t pos' := by
  have hc := (hU s).1
  simp only [undoAct]
  cases hf : M.fwd s <;> simp only [hf, Fwd.ctr] at hc <;> simp [h _ hc]

lemma bwdAct_congr (hU : M.Uses 2) (q : ℕ) {pos pos' : ℕ → Bool}
    (h : ∀ i < 2, pos i = pos' i) : M.bwdAct q pos = M.bwdAct q pos' := by
  have hc := (hU q).2
  simp only [bwdAct]
  cases hb : M.bwd q with
  | none => rfl
  | single s => exact undoAct_congr hU s q h
  | join j s₀ s₁ =>
    simp only [hb, Bwd.ctr] at hc
    simp only [h j hc, undoAct_congr hU s₀ q h, undoAct_congr hU s₁ q h]

lemma F_switch_eq_none (hU : M.Uses 2) {q : ℕ} {v : ℕ → ℕ} (b : Bool) (h : M.F (q, v) = none) :
    M.F (q, switch b v) = none := by
  rw [F_eq, Option.map_eq_none_iff] at h ⊢
  rwa [fwdAct_congr hU q (pos' := posOf v) fun i hi => posOf_switch b v hi]

lemma B_switch_eq_none (hU : M.Uses 2) {q : ℕ} {v : ℕ → ℕ} (b : Bool) (h : M.B (q, v) = none) :
    M.B (q, switch b v) = none := by
  rw [B_eq, Option.map_eq_none_iff] at h ⊢
  rwa [bwdAct_congr hU q (pos' := posOf v) fun i hi => posOf_switch b v hi]

/-- The instruction of state `q` running forwards at zero pattern `u`; a stuck
step switches direction, bumping counter `2` when `b` holds. -/
def cellF (q : ℕ) (b : Bool) (u : List Bool) : Instr :=
  match M.fwdAct q (posL u) with
  | some (i, op, t) => (2 * q, u, i, op, 2 * t)
  | none => (2 * q, u, if b then 2 else 0, if b then 2 else 1, 2 * q + 1)

/-- The instruction of state `q` running backwards at zero pattern `u`. -/
def cellB (q : ℕ) (b : Bool) (u : List Bool) : Instr :=
  match M.bwdAct q (posL u) with
  | some (i, op, s) => (2 * q + 1, u, i, op, 2 * s + 1)
  | none => (2 * q + 1, u, if b then 2 else 0, if b then 2 else 1, 2 * q)

variable (M) in
/-- The instructions of state `q`, both directions, one per zero pattern in
`pats`. -/
def cell (pats : List (List Bool)) (bF bB : Bool) (q : ℕ) : List Instr :=
  pats.flatMap fun u => [M.cellF q bF u, M.cellB q bB u]

/-- A cell reads only its state's instruction and annotation and the
instructions of the predecessors the annotation names. -/
lemma cell_congr {M' : Flow} {q : ℕ} (hf : M.fwd q = M'.fwd q) (hb : M.bwd q = M'.bwd q)
    (hs : ∀ s, (M.bwd q).From s → M.fwd s = M'.fwd s) (pats : List (List Bool))
    (bF bB : Bool) : M.cell pats bF bB q = M'.cell pats bF bB q := by
  have hF : M.fwdAct q = M'.fwdAct q := by
    funext pos; simp only [fwdAct, hf]
  have hB : M.bwdAct q = M'.bwdAct q := by
    funext pos
    simp only [bwdAct, ← hb]
    cases hq : M.bwd q with
    | none => rfl
    | single s =>
      have := hs s (by simp [hq, Bwd.From])
      simp only [undoAct, this]
    | join j s₀ s₁ =>
      have h₀ := hs s₀ (by simp [hq, Bwd.From])
      have h₁ := hs s₁ (by simp [hq, Bwd.From])
      simp only [undoAct, h₀, h₁]
  simp only [cell, cellF, cellB, hF, hB]

lemma cellF_src (q : ℕ) (b : Bool) (u : List Bool) : (M.cellF q b u).src = 2 * q := by
  unfold cellF; split <;> rfl

lemma cellF_pat (q : ℕ) (b : Bool) (u : List Bool) : (M.cellF q b u).pat = u := by
  unfold cellF; split <;> rfl

lemma cellB_src (q : ℕ) (b : Bool) (u : List Bool) : (M.cellB q b u).src = 2 * q + 1 := by
  unfold cellB; split <;> rfl

lemma cellB_pat (q : ℕ) (b : Bool) (u : List Bool) : (M.cellB q b u).pat = u := by
  unfold cellB; split <;> rfl

end Flow

open _root_.Collatz.CtCycleFiniteness.Flow

/-- The sweep table of a flowchart with states below `N`, switches bumping
counter `2` where `bF` (forwards) and `bB` (backwards) say. -/
def sweepTable (pats : List (List Bool)) (N : ℕ) (M : Flow) (bF bB : ℕ → Bool) :
    List Instr :=
  (List.range N).flatMap fun q => M.cell pats (bF q) (bB q) q

/-- The two-counter sweep: no switch bumps. -/
def sweep2 (N : ℕ) (M : Flow) : Machine :=
  (2 * N, sweepTable (allPats 2) N M (fun _ => false) (fun _ => false))

/-- The three-counter sweep: every switch bumps counter `2`, except a forward
stop at `Z` and a backward stop at `A`. -/
def sweep3 (N A Z : ℕ) (M : Flow) : Machine :=
  (2 * N, sweepTable (allPats 3) N M (fun q => decide (q ≠ Z)) (fun q => decide (q ≠ A)))

namespace Flow

variable (M : Flow)

/-- The semantic sweep on counters `ℕ → ℕ`: state `2q` steps forwards and
`2q + 1` backwards, and a stuck step switches direction. -/
def sweep (bF bB : ℕ → Bool) (z : ℕ × (ℕ → ℕ)) : ℕ × (ℕ → ℕ) :=
  if z.1 % 2 = 0 then
    match M.F (z.1 / 2, z.2) with
    | some d => (2 * d.1, d.2)
    | none => (z.1 + 1, switch (bF (z.1 / 2)) z.2)
  else
    match M.B (z.1 / 2, z.2) with
    | some d => (2 * d.1 + 1, d.2)
    | none => (z.1 - 1, switch (bB (z.1 / 2)) z.2)

variable {M} {bF bB : ℕ → Bool}

lemma sweep_even_some {q : ℕ} {v : ℕ → ℕ} {d : FConf} (h : M.F (q, v) = some d) :
    M.sweep bF bB (2 * q, v) = (2 * d.1, d.2) := by
  simp [sweep, Nat.mul_div_cancel_left q two_pos, h]

lemma sweep_even_none {q : ℕ} {v : ℕ → ℕ} (h : M.F (q, v) = none) :
    M.sweep bF bB (2 * q, v) = (2 * q + 1, switch (bF q) v) := by
  simp [sweep, Nat.mul_div_cancel_left q two_pos, h]

lemma sweep_odd_some {q : ℕ} {v : ℕ → ℕ} {d : FConf} (h : M.B (q, v) = some d) :
    M.sweep bF bB (2 * q + 1, v) = (2 * d.1 + 1, d.2) := by
  have h2 : (2 * q + 1) / 2 = q := by omega
  simp [sweep, h2, h]

lemma sweep_odd_none {q : ℕ} {v : ℕ → ℕ} (h : M.B (q, v) = none) :
    M.sweep bF bB (2 * q + 1, v) = (2 * q, switch (bB q) v) := by
  have h2 : (2 * q + 1) / 2 = q := by omega
  simp [sweep, h2, h]

/-- A forward step and a backward stop cannot meet. -/
lemma sweep_ne_even_odd (hM : M.WF) (hU : M.Uses 2) (q₁ q₂ : ℕ) (v₁ v₂ : ℕ → ℕ) :
    M.sweep bF bB (2 * q₁, v₁) ≠ M.sweep bF bB (2 * q₂ + 1, v₂) := by
  intro h
  cases h₁ : M.F (q₁, v₁) with
  | none =>
    cases h₂ : M.B (q₂, v₂) with
    | none =>
      rw [sweep_even_none h₁, sweep_odd_none h₂] at h
      have := congrArg Prod.fst h; simp at this; omega
    | some d =>
      rw [sweep_even_none h₁, sweep_odd_some h₂] at h
      obtain ⟨h₃, h₄⟩ := Prod.ext_iff.mp h
      simp only at h₃ h₄
      have hd : d = (q₁, switch (bF q₁) v₁) := Prod.ext (by omega) h₄.symm
      have := (F_eq_some_iff hM _ _).mpr h₂
      rw [hd, F_switch_eq_none hU _ h₁] at this
      cases this
  | some d =>
    cases h₂ : M.B (q₂, v₂) with
    | none =>
      rw [sweep_even_some h₁, sweep_odd_none h₂] at h
      obtain ⟨h₃, h₄⟩ := Prod.ext_iff.mp h
      simp only at h₃ h₄
      have hd : d = (q₂, switch (bB q₂) v₂) := Prod.ext (by omega) h₄
      have := (F_eq_some_iff hM _ _).mp h₁
      rw [hd, B_switch_eq_none hU _ h₂] at this
      cases this
    | some d' =>
      rw [sweep_even_some h₁, sweep_odd_some h₂] at h
      have := congrArg Prod.fst h; simp at this; omega

/-- The semantic sweep of a well-formed flowchart is injective. -/
theorem sweep_inj (hM : M.WF) (hU : M.Uses 2) {z₁ z₂ : ℕ × (ℕ → ℕ)}
    (h : M.sweep bF bB z₁ = M.sweep bF bB z₂) : z₁ = z₂ := by
  obtain ⟨p₁, v₁⟩ := z₁
  obtain ⟨p₂, v₂⟩ := z₂
  obtain ⟨q₁, rfl | rfl⟩ := Nat.even_or_odd' p₁ <;>
    obtain ⟨q₂, rfl | rfl⟩ := Nat.even_or_odd' p₂
  · cases h₁ : M.F (q₁, v₁) with
    | none =>
      cases h₂ : M.F (q₂, v₂) with
      | none =>
        rw [sweep_even_none h₁, sweep_even_none h₂] at h
        obtain ⟨h₃, h₄⟩ := Prod.ext_iff.mp h
        simp only at h₃ h₄
        have hq : q₁ = q₂ := by omega
        subst hq
        rw [switch_inj h₄]
      | some d =>
        rw [sweep_even_none h₁, sweep_even_some h₂] at h
        have := congrArg Prod.fst h; simp at this; omega
    | some d₁ =>
      cases h₂ : M.F (q₂, v₂) with
      | none =>
        rw [sweep_even_some h₁, sweep_even_none h₂] at h
        have := congrArg Prod.fst h; simp at this; omega
      | some d₂ =>
        rw [sweep_even_some h₁, sweep_even_some h₂] at h
        obtain ⟨h₃, h₄⟩ := Prod.ext_iff.mp h
        simp only at h₃ h₄
        have hd : d₁ = d₂ := Prod.ext (by omega) h₄
        subst hd
        have := F_inj hM h₁ h₂
        simp only [Prod.mk.injEq] at this
        rw [this.1, this.2]
  · exact absurd h (sweep_ne_even_odd hM hU q₁ q₂ v₁ v₂)
  · exact absurd h.symm (sweep_ne_even_odd hM hU q₂ q₁ v₂ v₁)
  · cases h₁ : M.B (q₁, v₁) with
    | none =>
      cases h₂ : M.B (q₂, v₂) with
      | none =>
        rw [sweep_odd_none h₁, sweep_odd_none h₂] at h
        obtain ⟨h₃, h₄⟩ := Prod.ext_iff.mp h
        simp only at h₃ h₄
        have hq : q₁ = q₂ := by omega
        subst hq
        rw [switch_inj h₄]
      | some d =>
        rw [sweep_odd_none h₁, sweep_odd_some h₂] at h
        have := congrArg Prod.fst h; simp at this; omega
    | some d₁ =>
      cases h₂ : M.B (q₂, v₂) with
      | none =>
        rw [sweep_odd_some h₁, sweep_odd_none h₂] at h
        have := congrArg Prod.fst h; simp at this; omega
      | some d₂ =>
        rw [sweep_odd_some h₁, sweep_odd_some h₂] at h
        obtain ⟨h₃, h₄⟩ := Prod.ext_iff.mp h
        simp only at h₃ h₄
        have hd : d₁ = d₂ := Prod.ext (by omega) h₄
        subst hd
        have := ((F_eq_some_iff hM _ _).mpr h₁).symm.trans ((F_eq_some_iff hM _ _).mpr h₂)
        simp only [Option.some.injEq, Prod.mk.injEq] at this
        rw [this.1, this.2]

end Flow

section table

variable {pats : List (List Bool)} {N k : ℕ} {M : Flow} {bF bB : ℕ → Bool}

lemma mem_sweepTable {ι : Instr} : ι ∈ sweepTable pats N M bF bB ↔
    ∃ q < N, ∃ u ∈ pats, ι = M.cellF q (bF q) u ∨ ι = M.cellB q (bB q) u := by
  simp only [sweepTable, cell, List.mem_flatMap, List.mem_range, List.mem_cons,
    List.not_mem_nil, or_false]

/-- The hypotheses the table lemmas share: counters `0, 1`, `k ≥ 2` counters
(`3` where a switch bumps), and every zero pattern of length `k` listed. -/
structure SweepOK (pats : List (List Bool)) (N k : ℕ) (M : Flow) (bF bB : ℕ → Bool) :
    Prop where
  wf : M.WF
  uses : M.Uses 2
  closed : M.Closed N
  two_le : 2 ≤ k
  bumpF : ∀ q, bF q = true → 2 < k
  bumpB : ∀ q, bB q = true → 2 < k
  length : ∀ u ∈ pats, u.length = k
  mem : ∀ c : Fin k → ℕ, pattern c ∈ pats

variable (h : SweepOK pats N k M bF bB)
include h

lemma SweepOK.wellFormed : WellFormed k (2 * N, sweepTable pats N M bF bB) := by
  intro ι hι
  obtain ⟨q, hq, u, hu, rfl | rfl⟩ := mem_sweepTable.mp hι
  · simp only [Flow.cellF]
    cases ha : M.fwdAct q (posL u) with
    | some a =>
      obtain ⟨i, op, t⟩ := a
      obtain ⟨hi, ht, hop, h0⟩ := fwdAct_spec ha
      have hc := (h.uses q).1
      have ht' := (h.closed q hq).1 t ht
      refine ⟨by simp [Instr.src]; omega, by simp [Instr.tgt]; omega,
        by simp [Instr.ctr]; have := h.two_le; omega, hop, h.length u hu, fun h₀ => h0 h₀⟩
    | none =>
      refine ⟨by simp [Instr.src]; omega, by simp [Instr.tgt]; omega, ?_, ?_,
        h.length u hu, ?_⟩
      · cases hb : bF q
        · simp [Instr.ctr]; have := h.two_le; omega
        · simp [Instr.ctr]; exact h.bumpF q hb
      · cases bF q <;> simp [Instr.op]
      · cases bF q <;> simp [Instr.op]
  · simp only [Flow.cellB]
    cases ha : M.bwdAct q (posL u) with
    | some a =>
      obtain ⟨i, op, s⟩ := a
      obtain ⟨hs, hi, hop, h0⟩ := bwdAct_spec ha
      have hc := (h.uses s).1
      have hs' := (h.closed q hq).2 s hs
      refine ⟨by simp [Instr.src]; omega, by simp [Instr.tgt]; omega,
        by simp [Instr.ctr]; have := h.two_le; omega, hop, h.length u hu, fun h₀ => h0 h₀⟩
    | none =>
      refine ⟨by simp [Instr.src]; omega, by simp [Instr.tgt]; omega, ?_, ?_,
        h.length u hu, ?_⟩
      · cases hb : bB q
        · simp [Instr.ctr]; have := h.two_le; omega
        · simp [Instr.ctr]; exact h.bumpB q hb
      · cases bB q <;> simp [Instr.op]
      · cases bB q <;> simp [Instr.op]

lemma SweepOK.completeDet : CompleteDet k (2 * N, sweepTable pats N M bF bB) := by
  intro p hp c
  obtain ⟨q, rfl | rfl⟩ := Nat.even_or_odd' p
  · refine ⟨M.cellF q (bF q) (pattern c),
      ⟨mem_sweepTable.mpr ⟨q, by omega, _, h.mem c, Or.inl rfl⟩, cellF_src .., cellF_pat ..⟩, ?_⟩
    rintro ι ⟨hι, hs, hpat⟩
    obtain ⟨q', -, u, -, rfl | rfl⟩ := mem_sweepTable.mp hι
    · rw [cellF_src] at hs; rw [cellF_pat] at hpat
      obtain rfl : q' = q := by omega
      rw [hpat]
    · rw [cellB_src] at hs; omega
  · refine ⟨M.cellB q (bB q) (pattern c),
      ⟨mem_sweepTable.mpr ⟨q, by omega, _, h.mem c, Or.inr rfl⟩, cellB_src .., cellB_pat ..⟩, ?_⟩
    rintro ι ⟨hι, hs, hpat⟩
    obtain ⟨q', -, u, -, rfl | rfl⟩ := mem_sweepTable.mp hι
    · rw [cellF_src] at hs; omega
    · rw [cellB_src] at hs; rw [cellB_pat] at hpat
      obtain rfl : q' = q := by omega
      rw [hpat]

/-- One step of the table is the semantic sweep. -/
lemma SweepOK.step_eq {p : ℕ} (hp : p < 2 * N) (c : Fin k → ℕ) :
    ((step (2 * N, sweepTable pats N M bF bB) (p, c)).1,
      emb (step (2 * N, sweepTable pats N M bF bB) (p, c)).2) = M.sweep bF bB (p, emb c) := by
  have hcd := h.completeDet
  obtain ⟨q, rfl | rfl⟩ := Nat.even_or_odd' p
  · have hpick := pick_eq hcd hp c
      (mem_sweepTable.mpr ⟨q, by omega, _, h.mem c, Or.inl rfl⟩) (cellF_src ..) (cellF_pat ..)
    simp only [step, hpick, Flow.cellF, posL_pattern]
    cases ha : M.fwdAct q (posOf (emb c)) with
    | some a =>
      obtain ⟨i, op, t⟩ := a
      obtain ⟨hi, -, -, -⟩ := fwdAct_spec ha
      have hc := (h.uses q).1
      have hF : M.F (q, emb c) = some (t, applyOp i op (emb c)) := by rw [F_eq, ha]; rfl
      rw [sweep_even_some hF, emb_act _ (by simp [Instr.ctr]; have := h.two_le; omega)]
      rfl
    | none =>
      have hF : M.F (q, emb c) = none := by rw [F_eq, ha]; rfl
      rw [sweep_even_none hF, emb_act]
      · simp only [Instr.ctr, Instr.op, Instr.tgt, applyOp_switch]
      · cases hb : bF q
        · simp [Instr.ctr]; have := h.two_le; omega
        · simp [Instr.ctr]; exact h.bumpF q hb
  · have hpick := pick_eq hcd hp c
      (mem_sweepTable.mpr ⟨q, by omega, _, h.mem c, Or.inr rfl⟩) (cellB_src ..) (cellB_pat ..)
    simp only [step, hpick, Flow.cellB, posL_pattern]
    cases ha : M.bwdAct q (posOf (emb c)) with
    | some a =>
      obtain ⟨i, op, s⟩ := a
      obtain ⟨-, hi, -, -⟩ := bwdAct_spec ha
      have hc := (h.uses s).1
      have hB : M.B (q, emb c) = some (s, applyOp i op (emb c)) := by rw [B_eq, ha]; rfl
      rw [sweep_odd_some hB, emb_act _ (by simp [Instr.ctr]; have := h.two_le; omega)]
      rfl
    | none =>
      have hB : M.B (q, emb c) = none := by rw [B_eq, ha]; rfl
      rw [sweep_odd_none hB, emb_act]
      · simp only [Instr.ctr, Instr.op, Instr.tgt, applyOp_switch]
      · cases hb : bB q
        · simp [Instr.ctr]; have := h.two_le; omega
        · simp [Instr.ctr]; exact h.bumpB q hb

/-- The semantic sweep keeps the states below `2N`. -/
lemma SweepOK.sweep_lt {p : ℕ} (hp : p < 2 * N) (v : ℕ → ℕ) :
    (M.sweep bF bB (p, v)).1 < 2 * N := by
  obtain ⟨q, rfl | rfl⟩ := Nat.even_or_odd' p
  · cases ha : M.fwdAct q (posOf v) with
    | some a =>
      obtain ⟨i, op, t⟩ := a
      obtain ⟨-, ht, -, -⟩ := fwdAct_spec ha
      have := (h.closed q (by omega)).1 t ht
      have hF : M.F (q, v) = some (t, applyOp i op v) := by rw [F_eq, ha]; rfl
      rw [sweep_even_some hF]; simp only; omega
    | none =>
      have hF : M.F (q, v) = none := by rw [F_eq, ha]; rfl
      rw [sweep_even_none hF]; simp only; omega
  · cases ha : M.bwdAct q (posOf v) with
    | some a =>
      obtain ⟨i, op, s⟩ := a
      obtain ⟨hs, -, -, -⟩ := bwdAct_spec ha
      have := (h.closed q (by omega)).2 s hs
      have hB : M.B (q, v) = some (s, applyOp i op v) := by rw [B_eq, ha]; rfl
      rw [sweep_odd_some hB]; simp only; omega
    | none =>
      have hB : M.B (q, v) = none := by rw [B_eq, ha]; rfl
      rw [sweep_odd_none hB]; simp only; omega

/-- Runs of the table are runs of the semantic sweep. -/
lemma SweepOK.iterate_step_eq {p : ℕ} (hp : p < 2 * N) (c : Fin k → ℕ) (n : ℕ) :
    ((step (2 * N, sweepTable pats N M bF bB))^[n] (p, c)).1 < 2 * N ∧
      (((step (2 * N, sweepTable pats N M bF bB))^[n] (p, c)).1,
        emb ((step (2 * N, sweepTable pats N M bF bB))^[n] (p, c)).2) =
        (M.sweep bF bB)^[n] (p, emb c) := by
  induction n with
  | zero => exact ⟨hp, rfl⟩
  | succ n ih =>
    obtain ⟨hlt, heq⟩ := ih
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ← heq]
    have hs := h.step_eq hlt (((step (2 * N, sweepTable pats N M bF bB))^[n] (p, c)).2)
    refine ⟨?_, hs⟩
    have := h.sweep_lt hlt (emb ((step (2 * N, sweepTable pats N M bF bB))^[n] (p, c)).2)
    rw [← hs] at this
    exact this

/-- A configuration of the table returns to itself exactly when its image
under the semantic sweep does. -/
lemma SweepOK.periodicConfig_iff {p : ℕ} (hp : p < 2 * N) (c : Fin k → ℕ) :
    PeriodicConfig (2 * N, sweepTable pats N M bF bB) (p, c) ↔
      ∃ t, 0 < t ∧ (M.sweep bF bB)^[t] (p, emb c) = (p, emb c) := by
  refine exists_congr fun t => and_congr_right fun _ => ?_
  rw [← (h.iterate_step_eq hp c t).2]
  constructor
  · intro he; rw [he]
  · intro he
    obtain ⟨h₁, h₂⟩ := Prod.ext_iff.mp he
    exact Prod.ext h₁ (emb_inj h₂)

/-- The sweep table is in the promise class. -/
theorem SweepOK.promise : Promise k (2 * N, sweepTable pats N M bF bB) := by
  refine ⟨h.wellFormed, h.completeDet, ?_⟩
  intro q₁ hq₁ q₂ hq₂ c₁ c₂ heq
  have h₁ := h.step_eq hq₁ c₁
  have h₂ := h.step_eq hq₂ c₂
  rw [heq, h₂] at h₁
  have := Flow.sweep_inj h.wf h.uses h₁.symm
  obtain ⟨hq, hc⟩ := Prod.ext_iff.mp this
  exact ⟨hq, emb_inj hc⟩

end table

end Collatz.CtCycleFiniteness
