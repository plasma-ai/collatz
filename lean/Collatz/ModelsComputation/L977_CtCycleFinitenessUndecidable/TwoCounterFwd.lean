import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounterRuns

/-!
# Forward runs of the two-counter flowchart

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. The loop lemmas instantiated on the fragments of
`toTwo P R` (`frag_div`, `frag_mirror`, `frag_mul`, `frag_move`), and what
they give: from a boundary configuration the compiled flowchart reaches the
boundary configuration of `R`'s next configuration (`toTwo_sim`) or stops
when `R` does (`toTwo_stopF`), always through states off the block entries.
-/

namespace Collatz.CtCycleFiniteness

variable {P : List ℕ} {R : Flow}

/-- The exit of the division of `q`'s fragment at remainder `c`. -/
def frOut (P : List ℕ) (R : Flow) (q c : ℕ) : ℕ :=
  if c = 0 then (if isDec R q then st P q .vh else st P q (.pr 0))
  else (if isDec R q then st P q (.fz c) else st P q (.zr c))

lemma st_mod_ne {q : ℕ} {l : Loc} (hl : l.idx ≤ pm P) (he : l ≠ .e) : st P q l % bsz P ≠ 0 := by
  rw [st_mod hl]
  intro h
  exact he (Loc.code_inj (by rw [h]; rfl))

section frag

variable (hP : ∀ p ∈ P, p.Prime)
include hP

/-- The division of `q`'s fragment. -/
lemma frag_div {q : ℕ} (hq : isDM R q = true) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q (.fr 0), two x y)
      (frOut P R q (x % fp P R q), two 0 (y + x / fp P R q)) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  have := run_div (f := (toTwo P R).F) (B := bsz P) (fp P R q) (fun c => st P q (.fr c))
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
    (st_mod_ne (by simp [Loc.idx]) (by simp)) x y 0 (by omega)
  simpa using this

/-- The division of a join fragment, entered from the zero-exponent side. -/
lemma frag_jz {q : ℕ} (hq : isJoin R q = true) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q (.jzr 0), two x y)
      (if x % bp P R q = 0 then st P q .jzx else st P q (.jr (x % bp P R q)),
        two 0 (y + x / bp P R q)) := by
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  have h0 : 0 < bp P R q := by omega
  have := run_div (f := (toTwo P R).F) (B := bsz P) (bp P R q) (fun c => st P q (.jzr c))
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
    (st_mod_ne (by simp [Loc.idx]) (by simp)) x y 0 (by omega)
  simpa using this

/-- The division of a join fragment, entered from the positive-exponent side. -/
lemma frag_jp {q : ℕ} (hq : isJoin R q = true) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q (.jpr 0), two x y)
      (if x % bp P R q = 0 then st P q (.jr 0) else st P q (.jpx (x % bp P R q)),
        two 0 (y + x / bp P R q)) := by
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  have h0 : 0 < bp P R q := by omega
  have := run_div (f := (toTwo P R).F) (B := bsz P) (bp P R q) (fun c => st P q (.jpr c))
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
    (st_mod_ne (by simp [Loc.idx]) (by simp)) x y 0 (by omega)
  simpa using this

/-- The mirror of a join fragment. -/
lemma frag_jr {q : ℕ} (hq : isJoin R q = true) {c : ℕ} (hc : c < bp P R q) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q (.jr c), two x y)
      (st P q .e, two (x + c + bp P R q * y) 0) := by
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  have h0 : 0 < bp P R q := by omega
  exact run_mirror (f := (toTwo P R).F) (B := bsz P) (bp P R q) (fun c => st P q (.jr c))
    (st P q .jg) (st P q .jd) (st P q .e) (by omega)
    (fun x => by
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
    (fun c hc hc' x y => by
        have := Nat.pos_iff_ne_zero.mp hc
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
    (fun x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc => st_mod_ne (by simp only [Loc.idx]; omega) (by simp))
    (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
    y c x hc

/-- The mirror of a test fragment that leaves toward the positive branch. -/
lemma frag_pr {q i t₀ t₁ : ℕ} (hq : R.fwd q = .test i t₀ t₁) {c : ℕ} (hc : c < fp P R q)
    (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q (.pr c), two x y)
      (port P R t₁ q, two (x + c + fp P R q * y) 0) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  have ht : isTest R q = true := by simp [isTest, hq]
  exact run_mirror (f := (toTwo P R).F) (B := bsz P) (fp P R q) (fun c => st P q (.pr c))
    (st P q .pg) (st P q .pd) (port P R t₁ q) (by omega)
    (fun x => by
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
    (fun c hc hc' x y => by
        have := Nat.pos_iff_ne_zero.mp hc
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
    (fun x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc => st_mod_ne (by simp only [Loc.idx]; omega) (by simp))
    (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
    y c x hc

/-- The mirror of a test fragment that leaves toward the zero branch. -/
lemma frag_zr {q i t₀ t₁ : ℕ} (hq : R.fwd q = .test i t₀ t₁) {c : ℕ} (hc : c < fp P R q)
    (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q (.zr c), two x y)
      (port P R t₀ q, two (x + c + fp P R q * y) 0) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  have ht : isTest R q = true := by simp [isTest, hq]
  exact run_mirror (f := (toTwo P R).F) (B := bsz P) (fp P R q) (fun c => st P q (.zr c))
    (st P q .zg) (st P q .zd) (port P R t₀ q) (by omega)
    (fun x => by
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
    (fun c hc hc' x y => by
        have := Nat.pos_iff_ne_zero.mp hc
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
    (fun x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun c hc => st_mod_ne (by simp only [Loc.idx]; omega) (by simp))
    (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
    y c x hc

omit hP in
/-- The transfer back of an increment fragment, from its second loop. -/
lemma frag_mh2 {q i t : ℕ} (hq : R.fwd q = .inc i t) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q .mh2, two x y) (port P R t q, two (x + y) 0) := by
  have ht : isInc R q = true := by simp [isInc, hq]
  have := run_mirror (f := (toTwo P R).F) (B := bsz P) 1 (fun _ => st P q .mh2)
    (st P q .mm2) (st P q .mk) (port P R t q) (by omega)
    (fun x => by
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
    (fun c hc hc' x y => by omega)
    (fun x y => by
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
    (fun c hc => st_mod_ne (by simp [Loc.idx]) (by simp))
    (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
    y 0 x (by omega)
  simpa using this

/-- An increment fragment, from its first loop. -/
lemma frag_mh1 {q i t : ℕ} (hq : R.fwd q = .inc i t) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q .mh1, two x y)
      (port P R t q, two (y + fp P R q * x) 0) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  have ht : isInc R q = true := by simp [isInc, hq]
  have := run_mul (f := (toTwo P R).F) (B := bsz P) (fp P R q) (st P q .mh1) (st P q .mm1)
    (st P q .mh2) (fun j => st P q (.mi j))
    (fun y => by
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
    (fun x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (fun j hj x y => by
        simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
            Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *])
    (by omega) (fun j hj => st_mod_ne (by simp only [Loc.idx]; omega) (by simp))
    (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp)) x y
  refine this.trans (st_mod_ne (by simp [Loc.idx]) (by simp)) ?_
  simpa using frag_mh2 (P := P) hq 0 (y + fp P R q * x)

omit hP in
/-- The move back of a decrement fragment. -/
lemma frag_vh {q i t : ℕ} (hq : R.fwd q = .dec i t) (x y : ℕ) :
    Run (toTwo P R).F (bsz P) (st P q .vh, two x y) (port P R t q, two (x + y) 0) := by
  have ht : isDec R q = true := by simp [isDec, hq]
  have := run_mirror (f := (toTwo P R).F) (B := bsz P) 1 (fun _ => st P q .vh)
    (st P q .vm) (st P q .vk) (port P R t q) (by omega)
    (fun x => by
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
    (fun c hc hc' x y => by omega)
    (fun x y => by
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
    (fun c hc => st_mod_ne (by simp [Loc.idx]) (by simp))
    (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
    y 0 x (by omega)
  simpa using this

omit hP in
lemma step_e {q x y : ℕ} (hq : R.fwd q ≠ .stop) (hx : 0 < x) :
    (toTwo P R).F (st P q .e, two x y) = some (st P q .a, two x y) := by
  have : x ≠ 0 := by omega
  simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B, Flow.undo,
      fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one, update_two_zero,
      update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte, add_pos_iff, Nat.lt_irrefl,
      Nat.zero_lt_succ, true_and, and_true, true_or, or_true, Bool.false_eq_true, false_and,
      and_false, reduceCtorEq, Option.some.injEq, *]

omit hP in
lemma step_a_inc {q i t x : ℕ} (hq : R.fwd q = .inc i t) :
    (toTwo P R).F (st P q .a, two x 0) = some (st P q .mh1, two x 0) := by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *]

omit hP in
lemma step_a_dec {q i t x : ℕ} (hq : R.fwd q = .dec i t) :
    (toTwo P R).F (st P q .a, two x 0) = some (st P q (.fr 0), two x 0) := by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *]

omit hP in
lemma step_a_test {q i t₀ t₁ x : ℕ} (hq : R.fwd q = .test i t₀ t₁) :
    (toTwo P R).F (st P q .a, two x 0) = some (st P q (.fr 0), two x 0) := by
      simp (disch := first | (simp only [Loc.idx]; omega) | assumption) only [Flow.F, Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, *]

/-- A run that ends at a port continues to the entry of the port's block, when
the payload carries the exponent the join expects. -/
lemma run_arrive {a : FConf} {t q x : ℕ} (h : Run (toTwo P R).F (bsz P) a (port P R t q, two x 0))
    (hc : R.bwd t = .single q ∨ ∃ i s₀ s₁, R.bwd t = .join i s₀ s₁ ∧
      ((q = s₀ ∧ ¬ pp P i ∣ x) ∨ (q ≠ s₀ ∧ pp P i ∣ x))) :
    Run (toTwo P R).F (bsz P) a (st P t .e, two x 0) := by
  rcases hc with hc | ⟨i, s₀, s₁, hc, hx⟩
  · rwa [show port P R t q = st P t .e by simp [port, hc]] at h
  · have hj : isJoin R t = true := by simp [isJoin, hc]
    have hbp : bp P R t = pp P i := by simp [bp, hc, Bwd.ctr]
    have hb := one_lt_bp (R := R) hP t
    rcases hx with ⟨rfl, hx⟩ | ⟨hne, hx⟩
    · rw [show port P R t q = st P t (.jzr 0) by simp [port, hc]] at h
      refine h.trans (st_mod_ne (by simp [Loc.idx]) (by simp)) ?_
      have hm : x % bp P R t ≠ 0 := by
        rw [hbp]; exact fun h0 => hx (Nat.dvd_of_mod_eq_zero h0)
      have h₁ := frag_jz (P := P) hP hj x 0
      simp only [hm, ↓reduceIte, Nat.zero_add] at h₁
      have hlt := Nat.mod_lt x (show 0 < bp P R t by omega)
      have hle := bp_le (P := P) (R := R) t
      refine h₁.trans (st_mod_ne (l := .jr (x % bp P R t)) (by simp only [Loc.idx]; omega)
        (by simp)) ?_
      convert frag_jr (P := P) hP hj hlt 0 (x / bp P R t) using 3
      rw [Nat.zero_add, Nat.mod_add_div]
    · rw [show port P R t q = st P t (.jpr 0) by simp [port, hc, hne]] at h
      refine h.trans (st_mod_ne (by simp [Loc.idx]) (by simp)) ?_
      have hm : x % bp P R t = 0 := by rw [hbp]; exact Nat.mod_eq_zero_of_dvd hx
      have h₁ := frag_jp (P := P) hP hj x 0
      simp only [hm, ↓reduceIte, Nat.zero_add] at h₁
      refine h₁.trans (st_mod_ne (by simp [Loc.idx]) (by simp)) ?_
      convert frag_jr (P := P) hP hj (show 0 < bp P R t by omega) 0 (x / bp P R t) using 3
      rw [Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero hm)]; ring

end frag

section sim

variable (hP : ∀ p ∈ P, p.Prime) (hnd : P.Nodup) (hR : R.WF) (hU : R.Uses P.length)
include hP

omit hP in
lemma bd_eq (q : ℕ) (v : ℕ → ℕ) (u : ℕ) : bd P q v u = (st P q .e, two (enc P v u) 0) := by
  rw [bd, st_entry_mod]

include hnd hR hU in
/-- From a boundary configuration the two-counter flowchart reaches the
boundary configuration of `R`'s next configuration, through states off the
block entries. -/
theorem toTwo_sim {q t u : ℕ} {v v' : ℕ → ℕ} (hu : NLabel P u) (h : R.F (q, v) = some (t, v')) :
    ∃ n, 0 < n ∧ iter (toTwo P R).F n (bd P q v u) = some (bd P t v' u) ∧
      ∀ k, 0 < k → k < n → ∃ c, iter (toTwo P R).F k (bd P q v u) = some c ∧
        c.1 % bsz P ≠ 0 := by
  have hX := enc_pos hP hu v
  have hin : ∀ {l : Loc}, l.idx = 0 → l ≠ .e → ∀ {q}, st P q l % bsz P ≠ 0 :=
    fun h0 he => st_mod_ne (by rw [h0]; exact Nat.zero_le _) he
  rw [bd_eq, bd_eq]
  have hp1 := one_lt_fp (R := R) hP q
  have hfi : (R.fwd q).ctr < P.length := (hU q).1
  cases hq : R.fwd q with
  | inc i t' =>
    simp only [Flow.F, hq, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    simp only [hq, Fwd.ctr] at hfi
    have hfp : fp P R q = pp P i := by simp [fp, hq, Fwd.ctr]
    refine Run.pos (step_e (by simp [hq]) hX) (hin rfl (by simp)) ?_
    refine Run.head (step_a_inc hq) (hin rfl (by simp)) ?_
    rw [enc_inc hfi]
    refine run_arrive (q := q) hP ?_ ?_
    · simpa [hfp] using frag_mh1 (P := P) hP hq (enc P v u) 0
    · rcases hR.inc q i t' hq with hb | ⟨s₀, hb⟩
      · exact Or.inl hb
      · refine Or.inr ⟨i, s₀, q, hb, Or.inr ⟨?_, dvd_mul_right _ _⟩⟩
        rintro rfl
        obtain ⟨t₁, hs⟩ := hR.join₀ t' i q q hb
        rw [hq] at hs; cases hs
  | dec i t' =>
    simp only [Flow.F, hq] at h
    split_ifs at h with hv
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    simp only [hq, Fwd.ctr] at hfi
    have hfp : fp P R q = pp P i := by simp [fp, hq, Fwd.ctr]
    have hdm : isDM R q = true := by simp [isDM, isDec, hq]
    have he := enc_dec hfi hv u
    have hm : enc P v u % fp P R q = 0 := by rw [hfp, he]; exact Nat.mul_mod_right _ _
    refine Run.pos (step_e (by simp [hq]) hX) (hin rfl (by simp)) ?_
    refine Run.head (step_a_dec hq) (hin (l := .fr 0) rfl (by simp)) ?_
    have h₁ := frag_div (P := P) hP hdm (enc P v u) 0
    simp only [frOut, hm, ↓reduceIte, isDec, hq, Nat.zero_add] at h₁
    refine h₁.trans (hin rfl (by simp)) (run_arrive (q := q) hP ?_ (Or.inl (hR.dec q i t' hq)))
    convert frag_vh (P := P) hq 0 (enc P v u / fp P R q) using 3
    rw [Nat.zero_add, hfp, he, Nat.mul_div_cancel_left _ (by omega)]
  | test i t₀ t₁ =>
    simp only [Flow.F, hq, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    simp only [hq, Fwd.ctr] at hfi
    have hfp : fp P R q = pp P i := by simp [fp, hq, Fwd.ctr]
    have hdm : isDM R q = true := by simp [isDM, isTest, hq]
    have hnd' : isDec R q = false := by simp [isDec, hq]
    have hne := hR.test_ne q i t₀ t₁ hq
    have hdvd := dvd_enc_iff hP hnd hfi hu v
    refine Run.pos (step_e (by simp [hq]) hX) (hin rfl (by simp)) ?_
    refine Run.head (step_a_test hq) (hin (l := .fr 0) rfl (by simp)) ?_
    have h₁ := frag_div (P := P) hP hdm (enc P v u) 0
    have hlt := Nat.mod_lt (enc P v u) (show 0 < fp P R q by omega)
    have hle := fp_le (P := P) (R := R) q
    by_cases hv : v i = 0
    · have hm : enc P v u % fp P R q ≠ 0 := by
        rw [hfp]; intro h0; have := hdvd.mp (Nat.dvd_of_mod_eq_zero h0); omega
      simp only [frOut, hm, hnd', ↓reduceIte, Nat.zero_add, Bool.false_eq_true] at h₁
      simp only [hv, ↓reduceIte]
      refine h₁.trans (st_mod_ne (l := .zr _) (by simp only [Loc.idx]; omega) (by simp))
        (run_arrive (q := q) hP ?_ ?_)
      · convert frag_zr (P := P) hP hq hlt 0 (enc P v u / fp P R q) using 3
        rw [Nat.zero_add, Nat.mod_add_div]
      · rcases hR.test₀ q i t₀ t₁ hq with hb | ⟨s₁, hb⟩
        · exact Or.inl hb
        · refine Or.inr ⟨i, q, s₁, hb, Or.inl ⟨rfl, fun hd => by have := hdvd.mp hd; omega⟩⟩
    · have hm : enc P v u % fp P R q = 0 := by
        rw [hfp]; exact Nat.mod_eq_zero_of_dvd (hdvd.mpr (by omega))
      simp only [frOut, hm, hnd', ↓reduceIte, Nat.zero_add, Bool.false_eq_true] at h₁
      simp only [hv, ↓reduceIte]
      refine h₁.trans (hin rfl (by simp)) (run_arrive (q := q) hP ?_ ?_)
      · convert frag_pr (P := P) hP hq (show 0 < fp P R q by omega) 0 (enc P v u / fp P R q)
          using 3
        rw [Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero hm)]; ring
      · rcases hR.test₁ q i t₀ t₁ hq with hb | ⟨s₀, hb⟩
        · exact Or.inl hb
        · refine Or.inr ⟨i, s₀, q, hb, Or.inr ⟨?_, hdvd.mpr (by omega)⟩⟩
          rintro rfl
          obtain ⟨t', hs⟩ := hR.join₀ t₁ i q q hb
          rw [hq] at hs
          simp only [Fwd.test.injEq] at hs
          exact hne hs.2.1
  | stop => simp [Flow.F, hq] at h

include hnd hU in
/-- From a boundary configuration whose configuration `R` cannot step, the
two-counter flowchart gets stuck through states off the block entries. -/
theorem toTwo_stopF {q u : ℕ} {v : ℕ → ℕ} (hu : NLabel P u) (h : R.F (q, v) = none) :
    ∃ n, iter (toTwo P R).F n (bd P q v u) = none ∧
      ∀ k, 0 < k → k < n → ∃ c, iter (toTwo P R).F k (bd P q v u) = some c ∧
        c.1 % bsz P ≠ 0 := by
  have hX := enc_pos hP hu v
  rw [bd_eq]
  have hfi : (R.fwd q).ctr < P.length := (hU q).1
  cases hq : R.fwd q with
  | inc i t => simp [Flow.F, hq] at h
  | test i t₀ t₁ => simp [Flow.F, hq] at h
  | stop =>
    refine RunStop.of_none ?_
    simp [Flow.F, fwd_st (show Loc.e.idx ≤ pm P by simp [Loc.idx]), fwdA, hq]
  | dec i t =>
    simp only [Flow.F, hq] at h
    split_ifs at h with hv
    simp only [hq, Fwd.ctr] at hfi
    have hfp : fp P R q = pp P i := by simp [fp, hq, Fwd.ctr]
    have hdm : isDM R q = true := by simp [isDM, isDec, hq]
    have hdec : isDec R q = true := by simp [isDec, hq]
    have hle := fp_le (P := P) (R := R) q
    have hp1 := one_lt_fp (R := R) hP q
    have hlt := Nat.mod_lt (enc P v u) (show 0 < fp P R q by omega)
    have hm : enc P v u % fp P R q ≠ 0 := by
      rw [hfp]; intro h0
      have := (dvd_enc_iff hP hnd hfi hu v).mp (Nat.dvd_of_mod_eq_zero h0)
      omega
    refine RunStop.head (step_e (by simp [hq]) hX) (st_mod_ne (by simp [Loc.idx]) (by simp)) ?_
    refine RunStop.head (step_a_dec hq) (st_mod_ne (l := .fr 0) (by simp [Loc.idx]) (by simp)) ?_
    have h₁ := frag_div (P := P) hP hdm (enc P v u) 0
    simp only [frOut, hm, hdec, ↓reduceIte, Nat.zero_add] at h₁
    refine h₁.stop (st_mod_ne (l := .fz _) (by simp only [Loc.idx]; omega) (by simp))
      (RunStop.of_none ?_)
    simp [Flow.F, fwd_st (show (Loc.fz (enc P v u % fp P R q)).idx ≤ pm P by
      simp only [Loc.idx]; omega), fwdA]

omit hP in
/-- A configuration at a block entry that is not a boundary configuration gets
stuck through states off the block entries. -/
theorem toTwo_entryF {c : FConf} (hc : c.1 % bsz P = 0) (hl : Low 2 c.2)
    (hxy : c.2 1 ≠ 0 ∨ c.2 0 = 0) :
    ∃ n, iter (toTwo P R).F n c = none ∧
      ∀ k, 0 < k → k < n → ∃ c', iter (toTwo P R).F k c = some c' ∧ c'.1 % bsz P ≠ 0 := by
  obtain ⟨s, w⟩ := c
  simp only at hc hl hxy
  set q := s / bsz P
  have hs : s = st P q .e := by
    rw [st_entry_mod]; exact (Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero hc)).symm
  rw [hs, eq_two_of_low hl]
  set x := w 0
  set y := w 1
  have he : Loc.e.idx ≤ pm P := by simp [Loc.idx]
  by_cases hq : R.fwd q = .stop
  · exact RunStop.of_none (by simp [Flow.F, fwd_st he, fwdA, hq])
  by_cases hx : x = 0
  · refine RunStop.head (b := (st P q .dX, two x y)) ?_ (st_mod_ne (by simp [Loc.idx]) (by simp))
      (RunStop.of_none ?_)
    · simp [Flow.F, fwd_st he, fwdA, hq, hx]
    · simp [Flow.F, fwd_st (show Loc.dX.idx ≤ pm P by simp [Loc.idx]), fwdA]
  · have hy : y ≠ 0 := hxy.resolve_right hx
    refine RunStop.head (step_e hq (Nat.pos_of_ne_zero hx))
      (st_mod_ne (by simp [Loc.idx]) (by simp)) ?_
    refine RunStop.head (b := (st P q .dY, two x y)) ?_ (st_mod_ne (by simp [Loc.idx]) (by simp))
      (RunStop.of_none ?_)
    · cases hf : R.fwd q <;>
        simp_all [Flow.F, fwd_st (show Loc.a.idx ≤ pm P by simp [Loc.idx]), fwdA]
    · simp [Flow.F, fwd_st (show Loc.dY.idx ≤ pm P by simp [Loc.idx]), fwdA]

end sim

end Collatz.CtCycleFiniteness
