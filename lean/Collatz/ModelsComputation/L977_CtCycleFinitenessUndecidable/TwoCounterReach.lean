import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounterFwd

/-!
# Every forward run reaches a block entry or stops

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. `Ph f B c` says that `f` from `c` gets stuck, or reaches
a block entry, through states off the block entries. Every two-counter
configuration has this property forwards (`fph`): each loop of a fragment
counts a counter down, and the fragments lead from block to block only through
ports. With `toTwo_entryF` and `bd_of` this gives `toTwo_reachF`.
-/

namespace Collatz.CtCycleFiniteness

variable {f : FConf → Option FConf} {B : ℕ}

/-- `f` from `c` gets stuck or reaches a block entry, through states off the
block entries. -/
def Ph (f : FConf → Option FConf) (B : ℕ) (c : FConf) : Prop :=
  RunStop f B c ∨ ∃ c', c'.1 % B = 0 ∧ Run f B c c'

lemma Ph.entry {c : FConf} (h : c.1 % B = 0) : Ph f B c := Or.inr ⟨c, h, Run.refl c⟩

lemma Ph.none {c : FConf} (h : f c = none) : Ph f B c := Or.inl (RunStop.of_none h)

lemma Ph.run {a b : FConf} (h : Run f B a b) (hb : Ph f B b) : Ph f B a := by
  by_cases hb0 : b.1 % B = 0
  · exact Or.inr ⟨b, hb0, h⟩
  · rcases hb with hb | ⟨c, hc, hr⟩
    · exact Or.inl (h.stop hb0 hb)
    · exact Or.inr ⟨c, hc, h.trans hb0 hr⟩

lemma Ph.step {a b : FConf} (h : f a = some b) (hb : Ph f B b) : Ph f B a :=
  Ph.run (Run.single h) hb

variable {P : List ℕ} {R : Flow}

/-- A step of the two-counter flowchart keeps counters past `1` at zero. -/
lemma F_low {c c' : FConf} (hc : Low 2 c.2) (h : (toTwo P R).F c = some c') : Low 2 c'.2 := by
  have hu := (toTwo_uses (P := P) (R := R) c.1).1
  obtain ⟨s, w⟩ := c
  simp only at hc hu
  have hupd : ∀ i a, i < 2 → Low 2 (Function.update w i a) := fun i a hi j hj => by
    rw [Function.update_of_ne (by omega)]; exact hc j hj
  cases hf : (toTwo P R).fwd s with
  | inc i t =>
    simp only [Flow.F, hf, Option.some.injEq] at h
    subst h
    exact hupd i _ (by simpa [hf, Fwd.ctr] using hu)
  | dec i t =>
    simp only [Flow.F, hf] at h
    split_ifs at h
    simp only [Option.some.injEq] at h
    subst h
    exact hupd i _ (by simpa [hf, Fwd.ctr] using hu)
  | test i t₀ t₁ =>
    simp only [Flow.F, hf, Option.some.injEq] at h
    subst h
    exact hc
  | stop => simp [Flow.F, hf] at h

/-- Runs of the two-counter flowchart keep counters past `1` at zero. -/
lemma iter_low {c : FConf} (hc : Low 2 c.2) (n : ℕ) :
    ∀ c', iter (toTwo P R).F n c = some c' → Low 2 c'.2 := by
  induction n with
  | zero => intro c' h; simp only [iter_zero, Option.some.injEq] at h; subst h; exact hc
  | succ n ih =>
    intro c' h
    rw [iter_succ] at h
    cases h' : iter (toTwo P R).F n c with
    | none => rw [h'] at h; cases h
    | some d => rw [h'] at h; exact F_low (ih d h') h

section fwd

variable (hP : ∀ p ∈ P, p.Prime)
include hP

/-- The division of `q`'s fragment, from any remainder state. -/
lemma frag_div_at {q c : ℕ} (hq : isDM R q = true) (hc : c < fp P R q) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q (.fr c), two x y)
      (frOut P R q ((c + x) % fp P R q), two 0 (y + (c + x) / fp P R q)) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  exact run_div (f := (toTwo P R).F) (B := bsz P) (fp P R q) (fun c => st P q (.fr c))
    (fun c => st P q (.fd c)) (st P q .fg) (frOut P R q)
    (fun c hc y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc => ⟨st_mod_ne (by simp only [Loc.idx]; omega) (by simp),
      st_mod_ne (by simp only [Loc.idx]; omega) (by simp)⟩)
    (st_mod_ne (by simp [Loc.idx]) (by simp)) x y c hc

/-- The zero-side division of a join fragment, from any remainder state. -/
lemma frag_jz_at {q c : ℕ} (hq : isJoin R q = true) (hc : c < bp P R q) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q (.jzr c), two x y)
      ((fun c => if c = 0 then st P q .jzx else st P q (.jr c)) ((c + x) % bp P R q),
        two 0 (y + (c + x) / bp P R q)) := by
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  have h0 : 0 < bp P R q := by omega
  exact run_div (f := (toTwo P R).F) (B := bsz P) (bp P R q) (fun c => st P q (.jzr c))
    (fun c => st P q (.jzd c)) (st P q .jzg)
    (fun c => if c = 0 then st P q .jzx else st P q (.jr c))
    (fun c hc y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc => ⟨st_mod_ne (by simp only [Loc.idx]; omega) (by simp),
      st_mod_ne (by simp only [Loc.idx]; omega) (by simp)⟩)
    (st_mod_ne (by simp [Loc.idx]) (by simp)) x y c hc

/-- The positive-side division of a join fragment, from any remainder state. -/
lemma frag_jp_at {q c : ℕ} (hq : isJoin R q = true) (hc : c < bp P R q) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q (.jpr c), two x y)
      ((fun c => if c = 0 then st P q (.jr 0) else st P q (.jpx c)) ((c + x) % bp P R q),
        two 0 (y + (c + x) / bp P R q)) := by
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  have h0 : 0 < bp P R q := by omega
  exact run_div (f := (toTwo P R).F) (B := bsz P) (bp P R q) (fun c => st P q (.jpr c))
    (fun c => st P q (.jpd c)) (st P q .jpg)
    (fun c => if c = 0 then st P q (.jr 0) else st P q (.jpx c))
    (fun c hc y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc => ⟨st_mod_ne (by simp only [Loc.idx]; omega) (by simp),
      st_mod_ne (by simp only [Loc.idx]; omega) (by simp)⟩)
    (st_mod_ne (by simp [Loc.idx]) (by simp)) x y c hc

/-- The forward phase of the mirror states of a join fragment. -/
lemma fph_jr {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q (.jr c), two x y) := by
  by_cases h : isJoin R q = true ∧ c < bp P R q
  · exact Ph.run (frag_jr hP h.1 h.2 x y) (Ph.entry (by simp [st_entry_mod]))
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

lemma fph_jg {q : ℕ} (x y : ℕ) : Ph (toTwo P R).F (bsz P) (st P q .jg, two x y) := by
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  by_cases h : isJoin R q = true
  · rcases y with _ | y
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    · refine Ph.step (b := (st P q .jd, two x y)) (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *]) ?_
      exact Ph.step (b := (st P q (.jr (bp P R q - 1)), two (x + 1) y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (fph_jr hP (by omega) _ _)
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

lemma fph_jd {q : ℕ} (x y : ℕ) : Ph (toTwo P R).F (bsz P) (st P q .jd, two x y) := by
  have hb := bp_le (P := P) (R := R) q
  by_cases h : isJoin R q = true
  · exact Ph.step (b := (st P q (.jr (bp P R q - 1)), two (x + 1) y)) (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
      (fph_jr hP (by omega) _ _)
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

/-- The forward phase of the zero-side division of a join fragment. -/
lemma fph_jzr {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q (.jzr c), two x y) := by
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  by_cases h : isJoin R q = true ∧ c < bp P R q
  · refine Ph.run (frag_jz_at hP h.1 h.2 x y) ?_
    have hlt := Nat.mod_lt (c + x) (show 0 < bp P R q by omega)
    by_cases h0 : (c + x) % bp P R q = 0
    · simp only [h0, ↓reduceIte]
      exact Ph.none (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    · simp only [h0, ↓reduceIte]
      exact fph_jr hP (by omega) _ _
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

/-- The forward phase of the positive-side division of a join fragment. -/
lemma fph_jpr {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q (.jpr c), two x y) := by
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  by_cases h : isJoin R q = true ∧ c < bp P R q
  · refine Ph.run (frag_jp_at hP h.1 h.2 x y) ?_
    have hlt := Nat.mod_lt (c + x) (show 0 < bp P R q by omega)
    by_cases h0 : (c + x) % bp P R q = 0
    · simp only [h0, ↓reduceIte]
      exact fph_jr hP (by omega) _ _
    · simp only [h0, ↓reduceIte]
      exact Ph.none (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

lemma fph_jzd {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q (.jzd c), two x y) := by
  have hb := bp_le (P := P) (R := R) q
  by_cases h : isJoin R q = true ∧ c < bp P R q
  · rcases x with _ | x
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    · by_cases hc' : c + 1 < bp P R q
      · exact Ph.step (b := (st P q (.jzr (c + 1)), two x y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
          (fph_jzr hP (by omega) _ _)
      · refine Ph.step (b := (st P q .jzg, two x y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *]) ?_
        exact Ph.step (b := (st P q (.jzr 0), two x (y + 1))) (by
            simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
                Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
                update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
                add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
                Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
          (fph_jzr hP (by omega) _ _)
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

lemma fph_jpd {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q (.jpd c), two x y) := by
  have hb := bp_le (P := P) (R := R) q
  by_cases h : isJoin R q = true ∧ c < bp P R q
  · rcases x with _ | x
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    · by_cases hc' : c + 1 < bp P R q
      · exact Ph.step (b := (st P q (.jpr (c + 1)), two x y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
          (fph_jpr hP (by omega) _ _)
      · refine Ph.step (b := (st P q .jpg, two x y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *]) ?_
        exact Ph.step (b := (st P q (.jpr 0), two x (y + 1))) (by
            simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
                Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
                update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
                add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
                Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
          (fph_jpr hP (by omega) _ _)
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

/-- The forward phase at a port. -/
lemma fph_port (t q x y : ℕ) : Ph (toTwo P R).F (bsz P) (port P R t q, two x y) := by
  unfold port
  split
  · split_ifs
    · exact fph_jzr hP (by omega) x y
    · exact fph_jpr hP (by omega) x y
  · exact Ph.entry (by simp [st_entry_mod])

lemma fph_pr {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q (.pr c), two x y) := by
  have h1 := one_lt_fp (R := R) hP q
  cases hq : R.fwd q with
  | test i t₀ t₁ =>
    by_cases h : c < fp P R q
    · exact Ph.run (frag_pr hP hq h x y) (fph_port hP _ _ _ _)
    · have : c ≠ 0 := by omega
      exact Ph.none (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
  | _ => exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

lemma fph_zr {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q (.zr c), two x y) := by
  have h1 := one_lt_fp (R := R) hP q
  cases hq : R.fwd q with
  | test i t₀ t₁ =>
    by_cases h : c < fp P R q
    · exact Ph.run (frag_zr hP hq h x y) (fph_port hP _ _ _ _)
    · have : c ≠ 0 := by omega
      exact Ph.none (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
  | _ => exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

lemma fph_pg_pd {q : ℕ} (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q .pg, two x y) ∧
      Ph (toTwo P R).F (bsz P) (st P q .pd, two x y) := by
  have hf := fp_le (P := P) (R := R) q
  by_cases h : isTest R q = true
  · have hd : ∀ x y, Ph (toTwo P R).F (bsz P) (st P q .pd, two x y) := fun x y =>
      Ph.step (b := (st P q (.pr (fp P R q - 1)), two (x + 1) y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (fph_pr hP (by omega) _ _)
    refine ⟨?_, hd x y⟩
    rcases y with _ | y
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    · exact Ph.step (b := (st P q .pd, two x y)) (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (hd _ _)
  · exact ⟨Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
          *]), Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])⟩

lemma fph_zg_zd {q : ℕ} (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q .zg, two x y) ∧
      Ph (toTwo P R).F (bsz P) (st P q .zd, two x y) := by
  have hf := fp_le (P := P) (R := R) q
  by_cases h : isTest R q = true
  · have hd : ∀ x y, Ph (toTwo P R).F (bsz P) (st P q .zd, two x y) := fun x y =>
      Ph.step (b := (st P q (.zr (fp P R q - 1)), two (x + 1) y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (fph_zr hP (by omega) _ _)
    refine ⟨?_, hd x y⟩
    rcases y with _ | y
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    · exact Ph.step (b := (st P q .zd, two x y)) (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (hd _ _)
  · exact ⟨Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
          *]), Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])⟩

/-- The forward phase of the move loop of an increment fragment. -/
lemma fph_mh2 {q : ℕ} (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q .mh2, two x y) ∧
      Ph (toTwo P R).F (bsz P) (st P q .mm2, two x y) ∧
      Ph (toTwo P R).F (bsz P) (st P q .mk, two x y) := by
  cases hq : R.fwd q with
  | inc i t =>
    have h : isInc R q = true := by simp [isInc, hq]
    have hh : ∀ x y, Ph (toTwo P R).F (bsz P) (st P q .mh2, two x y) := fun x y =>
      Ph.run (frag_mh2 hq x y) (fph_port hP _ _ _ _)
    have hk : ∀ x y, Ph (toTwo P R).F (bsz P) (st P q .mk, two x y) := fun x y =>
      Ph.step (b := (st P q .mh2, two (x + 1) y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (hh _ _)
    refine ⟨hh x y, ?_, hk x y⟩
    rcases y with _ | y
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    · exact Ph.step (b := (st P q .mk, two x y)) (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (hk _ _)
  | _ =>
    have h : isInc R q = false := by simp [isInc, hq]
    exact ⟨Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
            *]), Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
            *]), Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])⟩

/-- The forward phase of the move loop of a decrement fragment. -/
lemma fph_vh {q : ℕ} (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q .vh, two x y) ∧
      Ph (toTwo P R).F (bsz P) (st P q .vm, two x y) ∧
      Ph (toTwo P R).F (bsz P) (st P q .vk, two x y) := by
  cases hq : R.fwd q with
  | dec i t =>
    have h : isDec R q = true := by simp [isDec, hq]
    have hh : ∀ x y, Ph (toTwo P R).F (bsz P) (st P q .vh, two x y) := fun x y =>
      Ph.run (frag_vh hq x y) (fph_port hP _ _ _ _)
    have hk : ∀ x y, Ph (toTwo P R).F (bsz P) (st P q .vk, two x y) := fun x y =>
      Ph.step (b := (st P q .vh, two (x + 1) y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (hh _ _)
    refine ⟨hh x y, ?_, hk x y⟩
    rcases y with _ | y
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    · exact Ph.step (b := (st P q .vk, two x y)) (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (hk _ _)
  | _ =>
    have h : isDec R q = false := by simp [isDec, hq]
    exact ⟨Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
            *]), Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
            *]), Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])⟩

/-- The forward phase of the first loop of an increment fragment. -/
lemma fph_mh1 {q : ℕ} (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q .mh1, two x y) ∧
      Ph (toTwo P R).F (bsz P) (st P q .mm1, two x y) ∧
      ∀ j ≤ pm P, Ph (toTwo P R).F (bsz P) (st P q (.mi j), two x y) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  cases hq : R.fwd q with
  | inc i t =>
    have h : isInc R q = true := by simp [isInc, hq]
    have hh : ∀ x y, Ph (toTwo P R).F (bsz P) (st P q .mh1, two x y) := fun x y =>
      Ph.run (frag_mh1 hP hq x y) (fph_port hP _ _ _ _)
    have hi : ∀ j < fp P R q, ∀ x y, Ph (toTwo P R).F (bsz P) (st P q (.mi j), two x y) :=
      fun j hj x y => Ph.run (run_mul_chain (f := (toTwo P R).F) (B := bsz P) (fp P R q)
        (st P q .mh1) (fun j => st P q (.mi j)) (fun j hj x y => by
            simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
                Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
                update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
                add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
                Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (fun j hj => st_mod_ne (by simp only [Loc.idx]; omega) (by simp))
        (fp P R q - j - 1) j (by omega) x y) (hh _ _)
    refine ⟨hh x y, ?_, fun j hj => ?_⟩
    · rcases x with _ | x
      · exact Ph.none (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
      · exact Ph.step (b := (st P q (.mi 0), two x y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
          (hi 0 h0 _ _)
    · by_cases hj' : j < fp P R q
      · exact hi j hj' x y
      · exact Ph.none (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
  | _ =>
    have h : isInc R q = false := by simp [isInc, hq]
    exact ⟨Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
            *]), Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
            *]), fun j hj => Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])⟩

/-- The forward phase of the exits of the division of `q`'s fragment. -/
lemma fph_frOut {q c : ℕ} (hc : c < fp P R q) (y : ℕ) :
    Ph (toTwo P R).F (bsz P) (frOut P R q c, two 0 y) := by
  have hf := fp_le (P := P) (R := R) q
  unfold frOut
  split_ifs with h0 hd hd
  · exact (fph_vh hP 0 y).1
  · exact fph_pr hP (by simp) 0 y
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
  · exact fph_zr hP (by omega) 0 y

/-- The forward phase of the division of `q`'s fragment. -/
lemma fph_fr {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q (.fr c), two x y) := by
  have h1 := one_lt_fp (R := R) hP q
  by_cases h : isDM R q = true ∧ c < fp P R q
  · exact Ph.run (frag_div_at hP h.1 h.2 x y)
      (fph_frOut hP (Nat.mod_lt _ (by omega)) _)
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

lemma fph_fd {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q (.fd c), two x y) := by
  have hf := fp_le (P := P) (R := R) q
  by_cases h : isDM R q = true ∧ c < fp P R q
  · rcases x with _ | x
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    · by_cases hc' : c + 1 < fp P R q
      · exact Ph.step (b := (st P q (.fr (c + 1)), two x y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
          (fph_fr hP (by omega) _ _)
      · refine Ph.step (b := (st P q .fg, two x y)) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *]) ?_
        exact Ph.step (b := (st P q (.fr 0), two x (y + 1))) (by
            simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
                Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
                update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
                add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
                Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
          (fph_fr hP (by omega) _ _)
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

lemma fph_fg {q : ℕ} (x y : ℕ) : Ph (toTwo P R).F (bsz P) (st P q .fg, two x y) := by
  by_cases h : isDM R q = true
  · exact Ph.step (b := (st P q (.fr 0), two x (y + 1))) (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
      (fph_fr hP (by omega) _ _)
  · exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

lemma fph_a {q : ℕ} (x y : ℕ) : Ph (toTwo P R).F (bsz P) (st P q .a, two x y) := by
  rcases y with _ | y
  · cases hq : R.fwd q with
    | inc i t => exact Ph.step (step_a_inc hq) (fph_mh1 hP _ _).1
    | dec i t => exact Ph.step (step_a_dec hq) (fph_fr hP (by simp) _ _)
    | test i t₀ t₁ => exact Ph.step (step_a_test hq) (fph_fr hP (by simp) _ _)
    | stop => exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
  · cases hq : R.fwd q with
    | stop => exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    | _ =>
      refine Ph.step (b := (st P q .dY, two x (y + 1))) (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (Ph.none (by
          simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
              Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *]))

/-- Every two-counter configuration at a local state gets stuck or reaches a
block entry, forwards. -/
lemma fph_st {q : ℕ} {l : Loc} (hl : l.idx ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).F (bsz P) (st P q l, two x y) := by
  have hf := fp_le (P := P) (R := R) q
  have hb := bp_le (P := P) (R := R) q
  cases l <;> simp only [Loc.idx] at hl
  case e => exact Ph.entry (by simp [st_entry_mod])
  case a => exact fph_a hP x y
  case fr c => exact fph_fr hP hl x y
  case fd c => exact fph_fd hP hl x y
  case fg => exact fph_fg hP x y
  case mh1 => exact (fph_mh1 hP x y).1
  case mm1 => exact (fph_mh1 hP x y).2.1
  case mi j => exact (fph_mh1 hP x y).2.2 j hl
  case mh2 => exact (fph_mh2 hP x y).1
  case mm2 => exact (fph_mh2 hP x y).2.1
  case mk => exact (fph_mh2 hP x y).2.2
  case vh => exact (fph_vh hP x y).1
  case vm => exact (fph_vh hP x y).2.1
  case vk => exact (fph_vh hP x y).2.2
  case pr c => exact fph_pr hP hl x y
  case pg => exact (fph_pg_pd hP x y).1
  case pd => exact (fph_pg_pd hP x y).2
  case zr c => exact fph_zr hP hl x y
  case zg => exact (fph_zg_zd hP x y).1
  case zd => exact (fph_zg_zd hP x y).2
  case jzr c => exact fph_jzr hP hl x y
  case jzd c => exact fph_jzd hP hl x y
  case jpr c => exact fph_jpr hP hl x y
  case jpd c => exact fph_jpd hP hl x y
  case jr c => exact fph_jr hP hl x y
  case jg => exact fph_jg hP x y
  case jd => exact fph_jd hP x y
  case jzg =>
    by_cases h : isJoin R q = true
    · exact Ph.step (b := (st P q (.jzr 0), two x (y + 1))) (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (fph_jzr hP (by omega) _ _)
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
  case jpg =>
    by_cases h : isJoin R q = true
    · exact Ph.step (b := (st P q (.jpr 0), two x (y + 1))) (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
        (fph_jpr hP (by omega) _ _)
    · exact Ph.none (by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
  all_goals exact Ph.none (by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])

/-- Every two-counter configuration gets stuck or reaches a block entry,
forwards. -/
lemma fph {c : FConf} (hc : Low 2 c.2) : Ph (toTwo P R).F (bsz P) c := by
  obtain ⟨s, w⟩ := c
  simp only at hc
  rw [eq_two_of_low hc]
  rcases toTwo_cases (P := P) (R := R) s with ⟨q, l, hl, rfl⟩ | ⟨h0, -⟩
  · exact fph_st hP hl _ _
  · exact Ph.none (by simp [Flow.F, h0])

/-- Every two-counter configuration reaches a boundary configuration or gets
stuck, forwards. -/
theorem toTwo_reachF {c : FConf} (hc : Low 2 c.2) :
    ∃ n, iter (toTwo P R).F n c = none ∨
      ∃ q v u, NLabel P u ∧ iter (toTwo P R).F n c = some (bd P q v u) := by
  rcases fph hP hc with ⟨n, hn, -⟩ | ⟨c', hc', n, hn, -⟩
  · exact ⟨n, Or.inl hn⟩
  · have hl' : Low 2 c'.2 := by
      -- the flowchart reads and writes counters `0` and `1` only
      exact iter_low hc n c' hn
    by_cases hb : c'.2 1 = 0 ∧ c'.2 0 ≠ 0
    · obtain ⟨v, u, hu, he⟩ := bd_of hP hc' hl' hb.1 hb.2
      exact ⟨n, Or.inr ⟨_, v, u, hu, by rw [hn, ← he]⟩⟩
    · obtain ⟨m, hm, -⟩ := toTwo_entryF (R := R) hc' hl' (by tauto)
      exact ⟨n + m, Or.inl (by rw [iter_add, hn]; exact hm)⟩

end fwd

end Collatz.CtCycleFiniteness
