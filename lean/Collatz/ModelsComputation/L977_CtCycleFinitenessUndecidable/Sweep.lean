import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.SweepTables

/-!
# Periodicity of the sweeps

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. For a well-formed flowchart `M` over counters `0, 1` with
states below `N`:

* `sweep2_promise`, `sweep3_promise` — both sweeps are in the promise class.
* `sweep2_periodic` — when every run of `M` stops forwards and backwards, the
  two-counter sweep is periodic: a configuration sweeps its finite orbit
  segment back and forth.
* `sweep2_not_periodic` — a configuration with no predecessor and an endless
  forward run makes the two-counter sweep not periodic.
* `sweep3_hasPeriodic` — when `M` has no periodic configuration, the
  three-counter sweep has a periodic configuration exactly when some
  configuration of state `A` (no predecessors) runs forwards to state `Z` (no
  forward step): every other switch bumps counter `2`, so a periodic orbit
  switches only at `A` and `Z`.
-/

namespace Collatz.CtCycleFiniteness

open Sweep _root_.Collatz.CtCycleFiniteness.Flow

/-- A run that stops has a last configuration. -/
lemma exists_last_of_stops {α : Type*} {f : α → Option α} {a : α} (h : Stops f a) :
    ∃ m b, iter f m a = some b ∧ f b = none := by
  classical
  cases hn : Nat.find h with
  | zero =>
    have := Nat.find_spec h
    rw [hn] at this
    cases this
  | succ m =>
    have hspec := Nat.find_spec h
    rw [hn] at hspec
    cases hb : iter f m a with
    | none => exact absurd hb (Nat.find_min h (by omega))
    | some b => exact ⟨m, b, hb, by rw [iter_succ, hb] at hspec; exact hspec⟩

namespace Flow

variable {M : Flow} {bF bB : ℕ → Bool}

/-- A forward run of `M` is a run of the sweep in forward states. -/
lemma iterate_sweep_F {n q : ℕ} {v : ℕ → ℕ} {d : FConf} (h : iter M.F n (q, v) = some d) :
    (M.sweep bF bB)^[n] (2 * q, v) = (2 * d.1, d.2) := by
  induction n generalizing d with
  | zero =>
    rw [iter_zero, Option.some.injEq] at h
    subst h; rfl
  | succ n ih =>
    rw [iter_succ] at h
    cases he : iter M.F n (q, v) with
    | none => rw [he] at h; cases h
    | some e =>
      rw [he] at h
      rw [Function.iterate_succ_apply', ih he]
      exact sweep_even_some (q := e.1) (v := e.2) h

/-- A backward run of `M` is a run of the sweep in backward states. -/
lemma iterate_sweep_B {n q : ℕ} {v : ℕ → ℕ} {d : FConf} (h : iter M.B n (q, v) = some d) :
    (M.sweep bF bB)^[n] (2 * q + 1, v) = (2 * d.1 + 1, d.2) := by
  induction n generalizing d with
  | zero =>
    rw [iter_zero, Option.some.injEq] at h
    subst h; rfl
  | succ n ih =>
    rw [iter_succ] at h
    cases he : iter M.B n (q, v) with
    | none => rw [he] at h; cases h
    | some e =>
      rw [he] at h
      rw [Function.iterate_succ_apply', ih he]
      exact sweep_odd_some (q := e.1) (v := e.2) h

/-- A finite orbit segment of `M` whose two stops do not bump is swept back
and forth: both copies of each of its configurations return. -/
lemma sweep_cycle (hM : M.WF) {q q₁ q₀ a b : ℕ} {v v₁ v₀ : ℕ → ℕ}
    (ha : iter M.F a (q, v) = some (q₁, v₁)) (h₁ : M.F (q₁, v₁) = none) (hb₁ : bF q₁ = false)
    (hb : iter M.B b (q, v) = some (q₀, v₀)) (h₀ : M.B (q₀, v₀) = none) (hb₀ : bB q₀ = false) :
    (∃ t, 0 < t ∧ (M.sweep bF bB)^[t] (2 * q, v) = (2 * q, v)) ∧
      ∃ t, 0 < t ∧ (M.sweep bF bB)^[t] (2 * q + 1, v) = (2 * q + 1, v) := by
  have ha' : iter M.B a (q₁, v₁) = some (q, v) := (iter_F_eq_some_iff hM a _ _).mp ha
  have hb' : iter M.F b (q₀, v₀) = some (q, v) := (iter_F_eq_some_iff hM b _ _).mpr hb
  have hab : iter M.B (a + b) (q₁, v₁) = some (q₀, v₀) := by rw [iter_add, ha']; exact hb
  have hba : iter M.F (b + a) (q₀, v₀) = some (q₁, v₁) := by rw [iter_add, hb']; exact ha
  have s₁ : M.sweep bF bB (2 * q₁, v₁) = (2 * q₁ + 1, v₁) := by
    rw [sweep_even_none h₁, hb₁]; rfl
  have s₀ : M.sweep bF bB (2 * q₀ + 1, v₀) = (2 * q₀, v₀) := by
    rw [sweep_odd_none h₀, hb₀]; rfl
  have e₁ : (M.sweep bF bB)^[1 + a] (2 * q, v) = (2 * q₁ + 1, v₁) := by
    rw [Function.iterate_add_apply, iterate_sweep_F ha, Function.iterate_one, s₁]
  have e₂ : (M.sweep bF bB)^[1 + ((a + b) + (1 + a))] (2 * q, v) = (2 * q₀, v₀) := by
    rw [Function.iterate_add_apply, Function.iterate_add_apply, e₁, iterate_sweep_B hab,
      Function.iterate_one, s₀]
  have e₃ : (M.sweep bF bB)^[1 + b] (2 * q + 1, v) = (2 * q₀, v₀) := by
    rw [Function.iterate_add_apply, iterate_sweep_B hb, Function.iterate_one, s₀]
  have e₄ : (M.sweep bF bB)^[1 + ((b + a) + (1 + b))] (2 * q + 1, v) = (2 * q₁ + 1, v₁) := by
    rw [Function.iterate_add_apply, Function.iterate_add_apply, e₃, iterate_sweep_F hba,
      Function.iterate_one, s₁]
  refine ⟨⟨b + (1 + ((a + b) + (1 + a))), by omega, ?_⟩,
    ⟨a + (1 + ((b + a) + (1 + b))), by omega, ?_⟩⟩
  · rw [Function.iterate_add_apply, e₂, iterate_sweep_F hb']
  · rw [Function.iterate_add_apply, e₄, iterate_sweep_B ha']

end Flow

section sweep2

variable {N : ℕ} {M : Flow}

lemma sweepOK2 (hM : M.WF) (hU : M.Uses 2) (hC : M.Closed N) :
    SweepOK (allPats 2) N 2 M (fun _ => false) (fun _ => false) where
  wf := hM
  uses := hU
  closed := hC
  two_le := le_rfl
  bumpF := by simp
  bumpB := by simp
  length := fun _ => length_of_mem_allPats
  mem := pattern_mem_allPats

/-- The two-counter sweep is in the promise class. -/
theorem sweep2_promise (hM : M.WF) (hU : M.Uses 2) (hC : M.Closed N) :
    Promise 2 (sweep2 N M) :=
  (sweepOK2 hM hU hC).promise

/-- When every run of `M` stops forwards and backwards, the two-counter sweep
is periodic. -/
theorem sweep2_periodic (hM : M.WF) (hU : M.Uses 2) (hC : M.Closed N)
    (h : ∀ q < N, ∀ v, Low 2 v → Stops M.F (q, v) ∧ Stops M.B (q, v)) :
    Periodic 2 (sweep2 N M) := by
  have hok := sweepOK2 hM hU hC
  intro p hp c
  have hp' : p < 2 * N := hp
  refine (hok.periodicConfig_iff hp' c).mpr ?_
  obtain ⟨q, hq⟩ := Nat.even_or_odd' p
  obtain ⟨hF, hB⟩ := h q (by omega) (emb c) (emb_low c)
  obtain ⟨a, ⟨q₁, v₁⟩, ha, h₁⟩ := exists_last_of_stops hF
  obtain ⟨b, ⟨q₀, v₀⟩, hb, h₀⟩ := exists_last_of_stops hB
  have := Flow.sweep_cycle (bF := fun _ => false) (bB := fun _ => false) hM ha h₁ rfl hb h₀ rfl
  rcases hq with rfl | rfl
  · exact this.1
  · exact this.2

/-- A configuration of `M` with no predecessor and an endless forward run makes
the two-counter sweep not periodic. -/
theorem sweep2_not_periodic (hM : M.WF) (hU : M.Uses 2) (hC : M.Closed N)
    (h : ∃ q < N, ∃ v, Low 2 v ∧ M.B (q, v) = none ∧ ¬ Stops M.F (q, v)) :
    ¬ Periodic 2 (sweep2 N M) := by
  obtain ⟨q, hq, v, hv, hB, hS⟩ := h
  intro hper
  have hok := sweepOK2 hM hU hC
  have hp : 2 * q < 2 * N := by omega
  have := (hok.periodicConfig_iff hp fun j => v j).mp (hper (2 * q) hp _)
  rw [emb_of_low hv] at this
  obtain ⟨t, ht, he⟩ := this
  cases hd : iter M.F t (q, v) with
  | none => exact hS ⟨t, hd⟩
  | some d =>
    rw [Flow.iterate_sweep_F hd] at he
    obtain ⟨h₁, h₂⟩ := Prod.ext_iff.mp he
    have hdq : d = (q, v) := Prod.ext (by simp only at h₁; omega) h₂
    subst hdq
    exact not_isPeriodic_of_B_eq_none hM hB ⟨t, ht, hd⟩

end sweep2

section sweep3

variable {N A Z : ℕ} {M : Flow}

lemma sweepOK3 (hM : M.WF) (hU : M.Uses 2) (hC : M.Closed N) :
    SweepOK (allPats 3) N 3 M (fun q => decide (q ≠ Z)) (fun q => decide (q ≠ A)) where
  wf := hM
  uses := hU
  closed := hC
  two_le := by omega
  bumpF := fun _ _ => by omega
  bumpB := fun _ _ => by omega
  length := fun _ => length_of_mem_allPats
  mem := pattern_mem_allPats

/-- The three-counter sweep is in the promise class. -/
theorem sweep3_promise (hM : M.WF) (hU : M.Uses 2) (hC : M.Closed N) :
    Promise 3 (sweep3 N A Z M) :=
  (sweepOK3 hM hU hC).promise

/-- Counters `0, 1` of counters `ℕ → ℕ`, zero from `2` on. -/
def proj2 (v : ℕ → ℕ) : ℕ → ℕ := fun j => if j < 2 then v j else 0

lemma low_proj2 (v : ℕ → ℕ) : Low 2 (proj2 v) := by
  intro j hj
  simp [proj2, Nat.not_lt.mpr hj]

lemma posOf_proj2 (v : ℕ → ℕ) {i : ℕ} (hi : i < 2) : posOf (proj2 v) i = posOf v i := by
  simp [posOf, proj2, hi]

lemma applyOp_proj2 {i : ℕ} (hi : i < 2) (op : ℕ) (v : ℕ → ℕ) :
    applyOp i op (proj2 v) = proj2 (applyOp i op v) := by
  funext j
  by_cases hj : j = i
  · subst hj; simp [applyOp, proj2, hi]
  · simp only [applyOp, proj2, Function.update_apply, hj, ↓reduceIte]

/-- The forward step reads and writes only counters `0, 1`. -/
lemma F_proj2 (hU : M.Uses 2) {q t : ℕ} {v w : ℕ → ℕ} (h : M.F (q, v) = some (t, w)) :
    M.F (q, proj2 v) = some (t, proj2 w) := by
  rw [F_eq] at h ⊢
  rw [fwdAct_congr hU q (pos' := posOf v) fun i hi => posOf_proj2 v hi]
  cases ha : M.fwdAct q (posOf v) with
  | none => rw [ha] at h; cases h
  | some a =>
    obtain ⟨i, op, t'⟩ := a
    rw [ha] at h
    simp only [Option.map_some, Option.some.injEq, Prod.mk.injEq] at h ⊢
    obtain ⟨rfl, rfl⟩ := h
    obtain ⟨hi, -⟩ := fwdAct_spec ha
    have hc := (hU q).1
    exact ⟨rfl, applyOp_proj2 (by omega) op v⟩

lemma iter_F_proj2 (hU : M.Uses 2) {n q t : ℕ} {v w : ℕ → ℕ}
    (h : iter M.F n (q, v) = some (t, w)) : iter M.F n (q, proj2 v) = some (t, proj2 w) := by
  induction n generalizing t w with
  | zero =>
    rw [iter_zero, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    rfl
  | succ n ih =>
    rw [iter_succ] at h ⊢
    cases he : iter M.F n (q, v) with
    | none => rw [he] at h; cases h
    | some e =>
      rw [he] at h
      rw [ih (t := e.1) (w := e.2) he]
      exact F_proj2 hU h

/-- The forward step leaves counter `2` alone. -/
lemma F_two (hU : M.Uses 2) {q t : ℕ} {v w : ℕ → ℕ} (h : M.F (q, v) = some (t, w)) :
    w 2 = v 2 := by
  rw [F_eq] at h
  cases ha : M.fwdAct q (posOf v) with
  | none => rw [ha] at h; cases h
  | some a =>
    obtain ⟨i, op, t'⟩ := a
    rw [ha] at h
    simp only [Option.map_some, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    obtain ⟨hi, -⟩ := fwdAct_spec ha
    have hc := (hU q).1
    simp [applyOp, show (2 : ℕ) ≠ i by omega]

/-- The backward step leaves counter `2` alone. -/
lemma B_two (hU : M.Uses 2) {q t : ℕ} {v w : ℕ → ℕ} (h : M.B (q, v) = some (t, w)) :
    w 2 = v 2 := by
  rw [B_eq] at h
  cases ha : M.bwdAct q (posOf v) with
  | none => rw [ha] at h; cases h
  | some a =>
    obtain ⟨i, op, s⟩ := a
    rw [ha] at h
    simp only [Option.map_some, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    obtain ⟨-, hi, -⟩ := bwdAct_spec ha
    have hc := (hU s).1
    simp [applyOp, show (2 : ℕ) ≠ i by omega]

/-- Counter `2` never decreases along the sweep. -/
lemma sweep_two_le (hU : M.Uses 2) {bF bB : ℕ → Bool} (z : ℕ × (ℕ → ℕ)) :
    z.2 2 ≤ (M.sweep bF bB z).2 2 := by
  obtain ⟨p, v⟩ := z
  obtain ⟨q, rfl | rfl⟩ := Nat.even_or_odd' p
  · cases h : M.F (q, v) with
    | none => rw [sweep_even_none h]; dsimp only; rw [switch_apply_two]; omega
    | some d => rw [sweep_even_some h, F_two hU (t := d.1) h]
  · cases h : M.B (q, v) with
    | none => rw [sweep_odd_none h]; dsimp only; rw [switch_apply_two]; omega
    | some d => rw [sweep_odd_some h, B_two hU (t := d.1) h]

/-- When `M` has no periodic configuration, a periodic configuration of the
three-counter sweep switches only at `A` and `Z`, so some configuration of
`A` runs forwards to `Z`. -/
lemma reach_of_sweep_periodic (hM : M.WF) (hU : M.Uses 2)
    (hnp : ∀ q v, Low 2 v → ¬ IsPeriodic M.F (q, v)) {z₀ : ℕ × (ℕ → ℕ)} {t : ℕ}
    (ht : 0 < t)
    (hz : (M.sweep (fun q => decide (q ≠ Z)) (fun q => decide (q ≠ A)))^[t] z₀ = z₀) :
    ∃ v, Low 2 v ∧ ∃ n v', iter M.F n (A, v) = some (Z, v') := by
  set S := M.sweep (fun q => decide (q ≠ Z)) (fun q => decide (q ≠ A)) with hS
  -- every point of the orbit returns after `t` steps
  have hret : ∀ j, S^[t] (S^[j] z₀) = S^[j] z₀ := fun j => by
    rw [← Function.iterate_add_apply, Nat.add_comm, Function.iterate_add_apply, hz]
  have hmul : ∀ m, S^[t * m] z₀ = z₀ := fun m => by
    induction m with
    | zero => rfl
    | succ m ih => rw [Nat.mul_succ, Function.iterate_add_apply, hz, ih]
  -- counter `2` is constant along the orbit
  have hmono : ∀ i d, (S^[i] z₀).2 2 ≤ (S^[i + d] z₀).2 2 := fun i d => by
    induction d with
    | zero => rfl
    | succ d ih =>
      rw [← Nat.add_assoc, Function.iterate_succ_apply']
      exact ih.trans (sweep_two_le hU _)
  have hconst : ∀ j, (S^[j] z₀).2 2 = z₀.2 2 := fun j => by
    apply le_antisymm
    · have h₁ := hmono j (t * (j + 1) - j)
      rw [Nat.add_sub_cancel' (by nlinarith), hmul] at h₁
      exact h₁
    · simpa using hmono 0 j
  -- the orbit never bumps counter `2`
  have hnoF : ∀ j q v, S^[j] z₀ = (2 * q, v) → M.F (q, v) = none → q = Z := fun j q v hj hF => by
    have h₁ := hconst (j + 1)
    have h₂ := hconst j
    rw [Function.iterate_succ_apply', hj, hS, sweep_even_none hF] at h₁
    rw [hj] at h₂
    dsimp only at h₁ h₂
    rw [switch_apply_two] at h₁
    by_contra hq
    simp [hq] at h₁
    omega
  have hnoB : ∀ j q v, S^[j] z₀ = (2 * q + 1, v) → M.B (q, v) = none → q = A :=
    fun j q v hj hB => by
      have h₁ := hconst (j + 1)
      have h₂ := hconst j
      rw [Function.iterate_succ_apply', hj, hS, sweep_odd_none hB] at h₁
      rw [hj] at h₂
      dsimp only at h₁ h₂
      rw [switch_apply_two] at h₁
      by_contra hq
      simp [hq] at h₁
      omega
  -- runs from orbit points stop
  have hstopF : ∀ j q v, S^[j] z₀ = (2 * q, v) → Stops M.F (q, v) := fun j q v hj => by
    by_contra hs
    cases hd : iter M.F t (q, v) with
    | none => exact hs ⟨t, hd⟩
    | some d =>
      have h₁ := hret j
      rw [hj, hS, Flow.iterate_sweep_F hd] at h₁
      obtain ⟨h₂, h₃⟩ := Prod.ext_iff.mp h₁
      have hdq : d = (q, v) := Prod.ext (by simp only at h₂; omega) h₃
      subst hdq
      exact hnp q _ (low_proj2 v) ⟨t, ht, iter_F_proj2 hU hd⟩
  have hstopB : ∀ j q v, S^[j] z₀ = (2 * q + 1, v) → Stops M.B (q, v) := fun j q v hj => by
    by_contra hs
    cases hd : iter M.B t (q, v) with
    | none => exact hs ⟨t, hd⟩
    | some d =>
      have h₁ := hret j
      rw [hj, hS, Flow.iterate_sweep_B hd] at h₁
      obtain ⟨h₂, h₃⟩ := Prod.ext_iff.mp h₁
      have hdq : d = (q, v) := Prod.ext (by simp only at h₂; omega) h₃
      subst hdq
      have hF := (iter_F_eq_some_iff hM t _ _).mpr hd
      exact hnp q _ (low_proj2 v) ⟨t, ht, iter_F_proj2 hU hF⟩
  -- an even point of the orbit
  obtain ⟨j₁, q₁, v₁, hj₁⟩ : ∃ j q v, S^[j] z₀ = (2 * q, v) := by
    obtain ⟨p, v⟩ := z₀
    obtain ⟨q, rfl | rfl⟩ := Nat.even_or_odd' p
    · exact ⟨0, q, v, rfl⟩
    · obtain ⟨b, ⟨q₀, v₀⟩, hb, h₀⟩ := exists_last_of_stops (hstopB 0 q v rfl)
      refine ⟨b + 1, q₀, switch (decide (q₀ ≠ A)) v₀, ?_⟩
      rw [Function.iterate_succ_apply', hS, Flow.iterate_sweep_B hb, sweep_odd_none h₀]
  -- its forward run stops at `Z`
  obtain ⟨a, ⟨q₂, v₂⟩, ha, h₂⟩ := exists_last_of_stops (hstopF j₁ q₁ v₁ hj₁)
  have hj₂ : S^[j₁ + a] z₀ = (2 * q₂, v₂) := by
    rw [Nat.add_comm, Function.iterate_add_apply, hj₁, hS, Flow.iterate_sweep_F ha]
  obtain rfl := hnoF _ _ _ hj₂ h₂
  have hj₃ : S^[j₁ + a + 1] z₀ = (2 * q₂ + 1, v₂) := by
    rw [Function.iterate_succ_apply', hj₂, hS, sweep_even_none h₂]
    simp [switch]
  -- the backward run from `Z` stops at `A`
  obtain ⟨b, ⟨q₃, v₃⟩, hb, h₃⟩ := exists_last_of_stops (hstopB _ _ _ hj₃)
  have hj₄ : S^[j₁ + a + 1 + b] z₀ = (2 * q₃ + 1, v₃) := by
    rw [Nat.add_comm _ b, Function.iterate_add_apply, hj₃, hS, Flow.iterate_sweep_B hb]
  obtain rfl := hnoB _ _ _ hj₄ h₃
  have hF := (iter_F_eq_some_iff hM b _ _).mpr hb
  exact ⟨proj2 v₃, low_proj2 v₃, b, proj2 v₂, iter_F_proj2 hU hF⟩

/-- When `M` has no periodic configuration, the three-counter sweep has a
periodic configuration exactly when some configuration of `A` runs forwards
to `Z`. -/
theorem sweep3_hasPeriodic (hM : M.WF) (hU : M.Uses 2) (hC : M.Closed N) (hA : A < N)
    (hAb : M.bwd A = .none) (hZf : M.fwd Z = .stop)
    (hnp : ∀ q v, Low 2 v → ¬ IsPeriodic M.F (q, v)) :
    HasPeriodicConfig 3 (sweep3 N A Z M) ↔
      ∃ v, Low 2 v ∧ ∃ n v', iter M.F n (A, v) = some (Z, v') := by
  have hok := sweepOK3 (A := A) (Z := Z) hM hU hC
  constructor
  · rintro ⟨p, hp, c, hper⟩
    have hp' : p < 2 * N := hp
    obtain ⟨t, ht, hz⟩ := (hok.periodicConfig_iff hp' c).mp hper
    exact reach_of_sweep_periodic hM hU hnp ht hz
  · rintro ⟨v, hv, n, v', hn⟩
    have hv3 : Low 3 v := fun j hj => hv j (by omega)
    have hp : 2 * A < 2 * N := by omega
    refine ⟨2 * A, hp, fun j => v j, (hok.periodicConfig_iff hp _).mpr ?_⟩
    rw [emb_of_low hv3]
    have h₁ : M.F (Z, v') = none := by simp [F, hZf]
    have h₀ : M.B (A, v) = none := by simp [B, hAb]
    exact (Flow.sweep_cycle hM hn h₁ (by simp) (b := 0) rfl h₀ (by simp)).1

end sweep3

end Collatz.CtCycleFiniteness
