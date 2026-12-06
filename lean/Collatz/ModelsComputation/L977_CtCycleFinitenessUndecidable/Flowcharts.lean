import Mathlib

/-!
# Partial step functions and reversible flowcharts

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. Two pieces of shared vocabulary for the proofs of Kari
and Ollinger's theorems.

`iter f n a` runs a partial step function `f` for `n` steps; `Stops f a` says
the run gets stuck, and `IsPeriodic f a` that it returns to `a`.

A flowchart `Flow` is a machine over counters `ℕ → ℕ` whose states carry a
forward instruction (`inc i t`, `dec i t`, `test i t₀ t₁`, `stop`) and a
backward annotation (`none`, `single s`, or `join i s₀ s₁`: predecessor `s₀`
when counter `i` is zero, `s₁` when it is positive). `F` is the forward step
and `B` the backward step; both read one counter and change at most one. A
syntactic well-formedness condition (`Flow.WF`: every edge into a join carries
the join's guarantee locally) makes them mutually inverse
(`Flow.F_eq_some_iff`), so `F` is injective.
-/

namespace Collatz.CtCycleFiniteness

section iter

variable {α : Type*}

/-- `n` steps of a partial step function. -/
def iter (f : α → Option α) (n : ℕ) (a : α) : Option α :=
  (fun o : Option α => o.bind f)^[n] (some a)

/-- The run of `f` from `a` gets stuck. -/
def Stops (f : α → Option α) (a : α) : Prop := ∃ n, iter f n a = none

/-- The run of `f` from `a` returns to `a`. -/
def IsPeriodic (f : α → Option α) (a : α) : Prop := ∃ n, 0 < n ∧ iter f n a = some a

variable (f : α → Option α)

@[simp] lemma iter_zero (a : α) : iter f 0 a = some a := rfl

lemma iter_succ (n : ℕ) (a : α) : iter f (n + 1) a = (iter f n a).bind f :=
  Function.iterate_succ_apply' _ _ _

lemma iterate_bind (n : ℕ) (o : Option α) :
    (fun o : Option α => o.bind f)^[n] o = o.bind (iter f n) := by
  cases o with
  | none =>
    induction n with
    | zero => rfl
    | succ n ih => rw [Function.iterate_succ_apply', ih]; rfl
  | some a => rfl

lemma iter_succ' (n : ℕ) (a : α) : iter f (n + 1) a = (f a).bind (iter f n) := by
  rw [iter, Function.iterate_succ_apply, iterate_bind]
  rfl

lemma iter_one (a : α) : iter f 1 a = f a := by simp [iter_succ]

lemma iter_add (m n : ℕ) (a : α) : iter f (m + n) a = (iter f m a).bind (iter f n) := by
  rw [iter, Nat.add_comm, Function.iterate_add_apply, iterate_bind]
  rfl

lemma iter_none_of_le {m n : ℕ} {a : α} (h : iter f m a = none) (hmn : m ≤ n) :
    iter f n a = none := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hmn
  rw [iter_add, h]
  rfl

lemma iter_some_of_le {m n : ℕ} {a b : α} (h : iter f n a = some b) (hmn : m ≤ n) :
    ∃ c, iter f m a = some c := by
  cases hm : iter f m a with
  | none => rw [iter_none_of_le f hm hmn] at h; cases h
  | some c => exact ⟨c, rfl⟩

lemma stops_of_iter {n : ℕ} {a b : α} (h : iter f n a = some b) (hb : Stops f b) :
    Stops f a := by
  obtain ⟨m, hm⟩ := hb
  exact ⟨n + m, by rw [iter_add, h]; exact hm⟩

lemma stops_iff_of_iter {n : ℕ} {a b : α} (h : iter f n a = some b) :
    Stops f a ↔ Stops f b := by
  refine ⟨fun ⟨m, hm⟩ => ?_, stops_of_iter f h⟩
  rcases Nat.lt_or_ge m n with hlt | hge
  · rw [iter_none_of_le f hm hlt.le] at h; cases h
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hge
    rw [iter_add, h] at hm
    exact ⟨d, hm⟩

end iter

/-- A forward instruction of a flowchart. -/
inductive Fwd
  /-- Increment counter `i` and go to `t`. -/
  | inc (i t : ℕ)
  /-- Decrement counter `i` and go to `t`; stuck when the counter is zero. -/
  | dec (i t : ℕ)
  /-- Go to `t₀` when counter `i` is zero, to `t₁` when it is positive. -/
  | test (i t₀ t₁ : ℕ)
  /-- No forward step. -/
  | stop
  deriving DecidableEq

/-- A backward annotation of a flowchart. -/
inductive Bwd
  /-- No predecessor. -/
  | none
  /-- The one predecessor `s`. -/
  | single (s : ℕ)
  /-- Predecessor `s₀` when counter `i` is zero, `s₁` when it is positive. -/
  | join (i s₀ s₁ : ℕ)
  deriving DecidableEq

/-- A flowchart over counters `ℕ → ℕ`. -/
structure Flow where
  /-- The forward instruction of each state. -/
  fwd : ℕ → Fwd
  /-- The backward annotation of each state. -/
  bwd : ℕ → Bwd

/-- A flowchart configuration: a state and the counters. -/
abbrev FConf := ℕ × (ℕ → ℕ)

/-- Counters vanish from index `m` on. -/
def Low (m : ℕ) (v : ℕ → ℕ) : Prop := ∀ j, m ≤ j → v j = 0

namespace Fwd

/-- The counter the instruction reads, `0` for `stop`. -/
def ctr : Fwd → ℕ
  | inc i _ => i
  | dec i _ => i
  | test i _ _ => i
  | stop => 0

/-- The instruction has an edge into `t`. -/
def Into : Fwd → ℕ → Prop
  | inc _ t', t => t' = t
  | dec _ t', t => t' = t
  | test _ t₀ t₁, t => t₀ = t ∨ t₁ = t
  | stop, _ => False

end Fwd

namespace Bwd

/-- The counter the annotation reads, `0` unless it is a join. -/
def ctr : Bwd → ℕ
  | join i _ _ => i
  | _ => 0

/-- The annotation names `s` as a predecessor. -/
def From : Bwd → ℕ → Prop
  | none, _ => False
  | single s', s => s' = s
  | join _ s₀ s₁, s => s₀ = s ∨ s₁ = s

end Bwd

namespace Flow

variable (M : Flow)

/-- Every instruction and annotation reads a counter below `m`. -/
def Uses (m : ℕ) : Prop := ∀ q, (M.fwd q).ctr < m ∧ (M.bwd q).ctr < m

/-- The states below `N` have their edges and predecessors below `N`. -/
def Closed (N : ℕ) : Prop :=
  ∀ q < N, (∀ t, (M.fwd q).Into t → t < N) ∧ (∀ s, (M.bwd q).From s → s < N)

/-- The forward step. -/
def F (c : FConf) : Option FConf :=
  match M.fwd c.1 with
  | .inc i t => some (t, Function.update c.2 i (c.2 i + 1))
  | .dec i t => if 0 < c.2 i then some (t, Function.update c.2 i (c.2 i - 1)) else none
  | .test i t₀ t₁ => some (if c.2 i = 0 then t₀ else t₁, c.2)
  | .stop => none

/-- Undo the edge from `s` that arrived at `t` with counters `v`. -/
def undo (s t : ℕ) (v : ℕ → ℕ) : Option FConf :=
  match M.fwd s with
  | .inc i _ => if 0 < v i then some (s, Function.update v i (v i - 1)) else none
  | .dec i _ => some (s, Function.update v i (v i + 1))
  | .test i t₀ _ => if (v i = 0 ↔ t = t₀) then some (s, v) else none
  | .stop => none

/-- The backward step. -/
def B (c : FConf) : Option FConf :=
  match M.bwd c.1 with
  | .none => none
  | .single s => M.undo s c.1 c.2
  | .join i s₀ s₁ => if c.2 i = 0 then M.undo s₀ c.1 c.2 else M.undo s₁ c.1 c.2

/-- Well-formedness: every forward edge is recorded at its target with a
guarantee the edge carries, and every backward pointer names a forward edge. -/
structure WF : Prop where
  /-- An increment arrives positive. -/
  inc : ∀ q i t, M.fwd q = .inc i t → M.bwd t = .single q ∨ ∃ s₀, M.bwd t = .join i s₀ q
  /-- A decrement carries no guarantee. -/
  dec : ∀ q i t, M.fwd q = .dec i t → M.bwd t = .single q
  /-- A test has two distinct targets. -/
  test_ne : ∀ q i t₀ t₁, M.fwd q = .test i t₀ t₁ → t₀ ≠ t₁
  /-- A test's zero branch arrives zero. -/
  test₀ : ∀ q i t₀ t₁, M.fwd q = .test i t₀ t₁ →
    M.bwd t₀ = .single q ∨ ∃ s₁, M.bwd t₀ = .join i q s₁
  /-- A test's positive branch arrives positive. -/
  test₁ : ∀ q i t₀ t₁, M.fwd q = .test i t₀ t₁ →
    M.bwd t₁ = .single q ∨ ∃ s₀, M.bwd t₁ = .join i s₀ q
  /-- A single predecessor has an edge into the state. -/
  single : ∀ t s, M.bwd t = .single s → (M.fwd s).Into t
  /-- A join's zero predecessor is a test whose zero branch is the state. -/
  join₀ : ∀ t i s₀ s₁, M.bwd t = .join i s₀ s₁ → ∃ t₁, M.fwd s₀ = .test i t t₁
  /-- A join's positive predecessor increments the counter or tests it
  positive into the state. -/
  join₁ : ∀ t i s₀ s₁, M.bwd t = .join i s₀ s₁ →
    M.fwd s₁ = .inc i t ∨ ∃ t₀, M.fwd s₁ = .test i t₀ t

variable {M}

lemma update_update_sub {v : ℕ → ℕ} {i : ℕ} (h : 0 < v i) :
    Function.update (Function.update v i (v i - 1)) i
      (Function.update v i (v i - 1) i + 1) = v := by
  funext j
  by_cases hj : j = i
  · subst hj; simp; omega
  · simp [hj]

lemma update_update_add {v : ℕ → ℕ} {i : ℕ} :
    Function.update (Function.update v i (v i + 1)) i
      (Function.update v i (v i + 1) i - 1) = v := by
  funext j
  by_cases hj : j = i
  · subst hj; simp
  · simp [hj]

/-- Undoing the edge that `F` took recovers the configuration. -/
lemma B_of_F (hM : M.WF) {q t : ℕ} {v w : ℕ → ℕ} (h : M.F (q, v) = some (t, w)) :
    M.B (t, w) = some (q, v) := by
  cases hq : M.fwd q with
  | inc i t' =>
    simp only [F, hq, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    have hpos : 0 < Function.update v i (v i + 1) i := by simp
    have hu : M.undo q t' (Function.update v i (v i + 1)) = some (q, v) := by
      simp only [undo, hq, hpos, ↓reduceIte, update_update_add]
    rcases hM.inc q i t' hq with hb | ⟨s₀, hb⟩
    · simp only [B, hb, hu]
    · simp only [B, hb, hpos.ne', ↓reduceIte, hu]
  | dec i t' =>
    simp only [F, hq] at h
    split_ifs at h with hv
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    simp only [B, hM.dec q i t' hq, undo, hq, update_update_sub hv]
  | test i t₀ t₁ =>
    simp only [F, hq, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨ht, rfl⟩ := h
    have hne := hM.test_ne q i t₀ t₁ hq
    by_cases hv : v i = 0
    · simp only [hv, ↓reduceIte] at ht
      subst ht
      have hu : M.undo q t₀ v = some (q, v) := by
        simp only [undo, hq, hv, ↓reduceIte]
      rcases hM.test₀ q i t₀ t₁ hq with hb | ⟨s₁, hb⟩
      · simp only [B, hb, hu]
      · simp only [B, hb, hv, ↓reduceIte, hu]
    · simp only [hv, ↓reduceIte] at ht
      subst ht
      have hu : M.undo q t₁ v = some (q, v) := by
        simp only [undo, hq, hv, ↓reduceIte, Ne.symm hne]
      rcases hM.test₁ q i t₀ t₁ hq with hb | ⟨s₀, hb⟩
      · simp only [B, hb, hu]
      · simp only [B, hb, hv, ↓reduceIte, hu]
  | stop => simp [F, hq] at h

/-- Undoing an edge into `t` and stepping forward returns to `t`. -/
lemma F_of_undo {s t q : ℕ} {v w : ℕ → ℕ} (hs : (M.fwd s).Into t)
    (h : M.undo s t w = some (q, v)) : M.F (q, v) = some (t, w) := by
  cases hf : M.fwd s with
  | inc i t' =>
    simp only [hf, Fwd.Into] at hs
    subst hs
    simp only [undo, hf] at h
    split_ifs at h with hw
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    simp only [F, hf, update_update_sub hw]
  | dec i t' =>
    simp only [hf, Fwd.Into] at hs
    subst hs
    simp only [undo, hf, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    have hpos : 0 < Function.update w i (w i + 1) i := by simp
    simp only [F, hf, hpos, ↓reduceIte, update_update_add]
  | test i t₀ t₁ =>
    simp only [hf, Fwd.Into] at hs
    simp only [undo, hf] at h
    split_ifs at h with hw
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    simp only [F, hf, Option.some.injEq, Prod.mk.injEq, and_true]
    by_cases hz : w i = 0
    · simp only [hz, ↓reduceIte]; exact (hw.mp hz).symm
    · simp only [hz, ↓reduceIte]
      rcases hs with rfl | rfl
      · exact absurd (hw.mpr rfl) hz
      · rfl
  | stop => simp [undo, hf] at h

/-- A backward step is undone by a forward step. -/
lemma F_of_B (hM : M.WF) {q t : ℕ} {v w : ℕ → ℕ} (h : M.B (t, w) = some (q, v)) :
    M.F (q, v) = some (t, w) := by
  simp only [B] at h
  split at h
  · cases h
  · rename_i s hb
    exact F_of_undo (hM.single t s hb) h
  · rename_i i s₀ s₁ hb
    split_ifs at h
    · obtain ⟨t₁, hf⟩ := hM.join₀ t i s₀ s₁ hb
      exact F_of_undo (by simp [hf, Fwd.Into]) h
    · refine F_of_undo ?_ h
      rcases hM.join₁ t i s₀ s₁ hb with hf | ⟨t₀, hf⟩ <;> simp [hf, Fwd.Into]

/-- The forward and backward steps of a well-formed flowchart are inverse. -/
theorem F_eq_some_iff (hM : M.WF) (c c' : FConf) : M.F c = some c' ↔ M.B c' = some c :=
  ⟨fun h => B_of_F hM h, fun h => F_of_B hM h⟩

/-- The forward step of a well-formed flowchart is injective. -/
theorem F_inj (hM : M.WF) {c₁ c₂ c : FConf} (h₁ : M.F c₁ = some c) (h₂ : M.F c₂ = some c) :
    c₁ = c₂ := by
  rw [F_eq_some_iff hM] at h₁ h₂
  rw [h₁] at h₂
  exact Option.some.inj h₂

/-- Runs of the forward and backward steps are inverse. -/
theorem iter_F_eq_some_iff (hM : M.WF) (n : ℕ) (c c' : FConf) :
    iter M.F n c = some c' ↔ iter M.B n c' = some c := by
  induction n generalizing c c' with
  | zero => simp [eq_comm]
  | succ n ih =>
    rw [iter_succ', iter_succ]
    constructor
    · intro h
      cases hc : M.F c with
      | none => rw [hc] at h; cases h
      | some d =>
        rw [hc] at h
        rw [(ih d c').mp h]
        exact (F_eq_some_iff hM c d).mp hc
    · intro h
      cases hc : iter M.B n c' with
      | none => rw [hc] at h; cases h
      | some d =>
        rw [hc] at h
        rw [(F_eq_some_iff hM c d).mpr h]
        exact (ih d c').mpr hc

/-- A configuration with no predecessor lies on no cycle. -/
lemma not_isPeriodic_of_B_eq_none (hM : M.WF) {c : FConf} (h : M.B c = none) :
    ¬ IsPeriodic M.F c := by
  rintro ⟨n, hn, hc⟩
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_lt hn
  rw [iter_F_eq_some_iff hM, Nat.zero_add, iter_succ', h] at hc
  cases hc

end Flow

end Collatz.CtCycleFiniteness
