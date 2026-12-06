import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounterReach

/-!
# Every backward run reaches a block entry or stops

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. The backward runs of the fragments of `toTwo P R`:
backwards a division rebuilds `x` and leaves at the fragment's entry test, a
mirror divides `x` back, and a multiplying transfer divides `y` by `p` or gets
stuck. So every configuration gets stuck or reaches a block entry backwards
(`bph`), first within the fragments of a state's own instruction and then
through the join fragments, whose backward runs leave by the exit state of a
predecessor's fragment.
-/

namespace Collatz.CtCycleFiniteness

variable {P : List ℕ} {R : Flow}

lemma st_eq_st_iff {q q' : ℕ} {l l' : Loc} (hl : l.idx ≤ pm P) (hl' : l'.idx ≤ pm P) :
    st P q l = st P q' l' ↔ q = q' ∧ l = l' :=
  ⟨st_inj hl hl', by rintro ⟨rfl, rfl⟩; rfl⟩

lemma st_eq_port_iff {t q q' : ℕ} {l : Loc} (hl : l.idx ≤ pm P) (he : l ≠ .e) (hz : l ≠ .jzr 0)
    (hp : l ≠ .jpr 0) : st P q' l = port P R t q ↔ False := by
  refine ⟨fun h => ?_, False.elim⟩
  rcases port_eq (P := P) (R := R) (t := t) (q := q) with h' | h' | h' <;> rw [h'] at h <;>
    · have := (st_inj hl (by simp [Loc.idx]) h).2
      subst this
      simp at he hz hp

section back

variable (hP : ∀ p ∈ P, p.Prime)
include hP

omit hP in
/-- Backwards the entry test of `x` passes only with `x > 0`. -/
lemma bph_a {q : ℕ} (x y : ℕ) : Ph (toTwo P R).B (bsz P) (st P q .a, two x y) := by
  by_cases hq : R.fwd q = .stop
  · exact Ph.none (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  rcases x with _ | x
  · exact Ph.none (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  · exact Ph.step (b := (st P q .e, two (x + 1) y)) (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
      (Ph.entry (by simp [st_entry_mod]))

/-- The backward run of the division of `q`'s fragment. -/
lemma back_div {q c : ℕ} (hq : isDM R q = true) (hc : c < fp P R q) (x y : ℕ) :
    Run (toTwo P R).B (bsz P) (st P q (.fr c), two x y)
      (st P q .a, two (x + c + fp P R q * y) 0) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  have ha : (toTwo P R).fwd (st P q .a) = .test 1 (st P q (.fr 0)) (st P q .dY) := by
    rw [fwd_st (by simp [Loc.idx])]
    simp only [isDM, Bool.or_eq_true] at hq
    rcases hq with hq | hq <;> cases hf : R.fwd q <;> simp_all [isDec, isTest, fwdA]
  exact run_div_back (f := (toTwo P R).B) (B := bsz P) (fp P R q) (fun c => st P q (.fr c))
    (fun c => st P q (.fd c)) (st P q .fg) (st P q .a) h0
    (fun x => by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
    (fun x y => by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
    (fun x y => by
      have e1 : fp P R q - 1 < fp P R q := by omega
      have e2 : ¬ fp P R q < fp P R q := by omega
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
    (fun c hc hc' x y => by
      have := Nat.pos_iff_ne_zero.mp hc
      have e1 : c - 1 < fp P R q := by omega
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
    (fun c hc x y => by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]
      split_ifs <;> simp_all [st, Loc.code, Loc.tag, Loc.idx])
    (fun c hc => ⟨st_mod_ne (by simp only [Loc.idx]; omega) (by simp),
      st_mod_ne (by simp only [Loc.idx]; omega) (by simp)⟩)
    (st_mod_ne (by simp [Loc.idx]) (by simp)) y c x hc

/-- The backward phase of the division of `q`'s fragment. -/
lemma bph_fr {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).B (bsz P) (st P q (.fr c), two x y) := by
  by_cases h : isDM R q = true ∧ c < fp P R q
  · exact Ph.run (back_div hP h.1 h.2 x y) (bph_a _ _)
  · exact Ph.none (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])

lemma bph_fd {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).B (bsz P) (st P q (.fd c), two x y) := by
  by_cases h : isDM R q = true ∧ c < fp P R q
  · rcases x with _ | x
    · refine Ph.none ?_
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]
      split_ifs <;> simp_all [st, Loc.code, Loc.tag, Loc.idx]
    · refine Ph.step (b := (st P q (.fr c), two (x + 1) y)) ?_ (bph_fr hP hc _ _)
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]
      split_ifs <;> simp_all [st, Loc.code, Loc.tag, Loc.idx]
  · exact Ph.none (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])

lemma bph_fg {q : ℕ} (x y : ℕ) : Ph (toTwo P R).B (bsz P) (st P q .fg, two x y) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  by_cases h : isDM R q = true
  · refine Ph.step (b := (st P q (.fd (fp P R q - 1)), two (x + 1) y)) ?_
      (bph_fd hP (by omega) _ _)
    have e1 : fp P R q - 1 < fp P R q := by omega
    have e2 : ¬ fp P R q < fp P R q := by omega
    simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
        Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
        update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
        add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
        Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
        st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
        Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
        iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
        Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]
  · exact Ph.none (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])

lemma bph_fz {q c : ℕ} (hc : c ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).B (bsz P) (st P q (.fz c), two x y) := by
  by_cases h : isDec R q = true ∧ 0 < c ∧ c < fp P R q
  · have hdm : isDM R q = true := by simp [isDM, h.1]
    have hc0 : c ≠ 0 := by omega
    rcases x with _ | x
    · exact Ph.step (b := (st P q (.fr c), two 0 y)) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
        (bph_fr hP hc _ _)
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  · exact Ph.none (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])

/-- The backward move of a decrement fragment ends at its division. -/
lemma bph_vh {q : ℕ} (x y : ℕ) :
    Ph (toTwo P R).B (bsz P) (st P q .vh, two x y) ∧
      Ph (toTwo P R).B (bsz P) (st P q .vm, two x y) ∧
      Ph (toTwo P R).B (bsz P) (st P q .vk, two x y) := by
  cases hq : R.fwd q with
  | dec i t =>
    have h : isDec R q = true := by simp [isDec, hq]
    have hdm : isDM R q = true := by simp [isDM, h]
    have h0 : 0 < fp P R q := by have := one_lt_fp (R := R) hP q; omega
    have hh : ∀ x y, Ph (toTwo P R).B (bsz P) (st P q .vh, two x y) := by
      intro x y
      have := run_mirror_back (f := (toTwo P R).B) (B := bsz P) 1 (fun _ => st P q .vh)
        (st P q .vm) (st P q .vk)
        (fun c hc x y => by
            obtain rfl : c = 0 := by omega
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun c hc => st_mod_ne (by simp [Loc.idx]) (by simp))
        (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
        x y 0 (by omega)
      simp only [Nat.zero_add, Nat.div_one] at this
      exact Ph.run this (Ph.step (b := (st P q (.fr 0), two 0 (y + x))) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
        (bph_fr hP (by simp) _ _))
    have hm : ∀ x y, Ph (toTwo P R).B (bsz P) (st P q .vm, two x y) := by
      intro x y
      rcases y with _ | y
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
      · exact Ph.step (b := (st P q .vh, two x (y + 1))) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
          (hh _ _)
    refine ⟨hh x y, hm x y, ?_⟩
    exact Ph.step (b := (st P q .vm, two x (y + 1))) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
      (hm _ _)
  | _ =>
    have h : isDec R q = false := by simp [isDec, hq]
    exact ⟨Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])⟩

/-- The backward phase of the first loop of an increment fragment. -/
lemma bph_mh1 {q : ℕ} (x y : ℕ) :
    Ph (toTwo P R).B (bsz P) (st P q .mh1, two x y) ∧
      Ph (toTwo P R).B (bsz P) (st P q .mm1, two x y) ∧
      ∀ j ≤ pm P, Ph (toTwo P R).B (bsz P) (st P q (.mi j), two x y) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  cases hq : R.fwd q with
  | inc i t =>
    have h : isInc R q = true := by simp [isInc, hq]
    have hh : ∀ x y, Ph (toTwo P R).B (bsz P) (st P q .mh1, two x y) := by
      intro x y
      have hr := run_mul_back (f := (toTwo P R).B) (B := bsz P) (fp P R q) (st P q .mh1)
        (st P q .mm1) (st P q .a) (fun j => st P q (.mi j)) h0
        (fun x => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
          have e1 : fp P R q - 1 < fp P R q := by omega
          have e2 : ¬ fp P R q < fp P R q := by omega
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
        (fun j hj hj' x y => by
          have := Nat.pos_iff_ne_zero.mp hj
          have e1 : j - 1 < fp P R q := by omega
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
        (fun j hj hj' x => by
          have := Nat.pos_iff_ne_zero.mp hj
          have e1 : j - 1 < fp P R q := by omega
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun j hj => st_mod_ne (by simp only [Loc.idx]; omega) (by simp))
        (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp)) y x
      by_cases hd : fp P R q ∣ y
      · exact Ph.run (hr.1 hd) (bph_a _ _)
      · exact Or.inl (hr.2 hd)
    have hm : ∀ x y, Ph (toTwo P R).B (bsz P) (st P q .mm1, two x y) := by
      intro x y
      rcases x with _ | x
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
      · exact Ph.step (b := (st P q .mh1, two (x + 1) y)) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
          (hh _ _)
    have hi : ∀ j < fp P R q, ∀ x y, Ph (toTwo P R).B (bsz P) (st P q (.mi j), two x y) := by
      intro j
      induction j with
      | zero =>
        intro _ x y
        exact Ph.step (b := (st P q .mm1, two (x + 1) y)) (by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
          (hm _ _)
      | succ j ih =>
        intro hj x y
        have e1 : j < fp P R q := by omega
        rcases y with _ | y
        · exact Ph.none (by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        · exact Ph.step (b := (st P q (.mi j), two x y)) (by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
            (ih (by omega) _ _)
    refine ⟨hh x y, hm x y, fun j hj => ?_⟩
    by_cases hj' : j < fp P R q
    · exact hi j hj' x y
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  | _ =>
    have h : isInc R q = false := by simp [isInc, hq]
    exact ⟨Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add,
            *]), fun j hj => Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])⟩

/-- The backward move of an increment fragment ends at its first loop. -/
lemma bph_mh2 {q : ℕ} (x y : ℕ) :
    Ph (toTwo P R).B (bsz P) (st P q .mh2, two x y) ∧
      Ph (toTwo P R).B (bsz P) (st P q .mm2, two x y) ∧
      Ph (toTwo P R).B (bsz P) (st P q .mk, two x y) := by
  cases hq : R.fwd q with
  | inc i t =>
    have h : isInc R q = true := by simp [isInc, hq]
    have hh : ∀ x y, Ph (toTwo P R).B (bsz P) (st P q .mh2, two x y) := by
      intro x y
      have := run_mirror_back (f := (toTwo P R).B) (B := bsz P) 1 (fun _ => st P q .mh2)
        (st P q .mm2) (st P q .mk)
        (fun c hc x y => by
            obtain rfl : c = 0 := by omega
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun c hc => st_mod_ne (by simp [Loc.idx]) (by simp))
        (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
        x y 0 (by omega)
      simp only [Nat.zero_add, Nat.div_one] at this
      exact Ph.run this (Ph.step (b := (st P q .mh1, two 0 (y + x))) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
        (bph_mh1 hP _ _).1)
    have hm : ∀ x y, Ph (toTwo P R).B (bsz P) (st P q .mm2, two x y) := by
      intro x y
      rcases y with _ | y
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
      · exact Ph.step (b := (st P q .mh2, two x (y + 1))) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
          (hh _ _)
    refine ⟨hh x y, hm x y, ?_⟩
    exact Ph.step (b := (st P q .mm2, two x (y + 1))) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
      (hm _ _)
  | _ =>
    have h : isInc R q = false := by simp [isInc, hq]
    exact ⟨Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])⟩

/-- The backward phase of the mirror of a test fragment toward the positive
branch. -/
lemma bph_pr {q : ℕ} (x y : ℕ) :
    (∀ c ≤ pm P, Ph (toTwo P R).B (bsz P) (st P q (.pr c), two x y)) ∧
      Ph (toTwo P R).B (bsz P) (st P q .pg, two x y) ∧
      Ph (toTwo P R).B (bsz P) (st P q .pd, two x y) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  cases hq : R.fwd q with
  | test i t₀ t₁ =>
    have h : isTest R q = true := by simp [isTest, hq]
    have hdm : isDM R q = true := by simp [isDM, h]
    have hd : isDec R q = false := by simp [isDec, hq]
    have hr : ∀ c < fp P R q, ∀ x y, Ph (toTwo P R).B (bsz P) (st P q (.pr c), two x y) := by
      intro c hc x y
      have hrun := run_mirror_back (f := (toTwo P R).B) (B := bsz P) (fp P R q)
        (fun c => st P q (.pr c)) (st P q .pg) (st P q .pd)
        (fun c hc x y => by
          by_cases hc1 : c + 1 < fp P R q <;> by_cases hc0 : c = 0 <;>
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun c hc => st_mod_ne (by simp only [Loc.idx]; omega) (by simp))
        (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
        x y c hc
      refine Ph.run hrun ?_
      by_cases hc0 : (c + x) % fp P R q = 0
      · rw [hc0]
        exact Ph.step (b := (st P q (.fr 0), two 0 (y + (c + x) / fp P R q))) (by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
          (bph_fr hP (by simp) _ _)
      · refine Ph.none ?_
        have hlt := Nat.mod_lt (c + x) h0
        by_cases hc1 : (c + x) % fp P R q + 1 < fp P R q <;>
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *]
    have hg : ∀ x y, Ph (toTwo P R).B (bsz P) (st P q .pg, two x y) := by
      intro x y
      rcases y with _ | y
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
      · exact Ph.step (b := (st P q (.pr 0), two x (y + 1))) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
          (hr 0 h0 _ _)
    refine ⟨fun c hc => ?_, hg x y, ?_⟩
    · by_cases hc' : c < fp P R q
      · exact hr c hc' x y
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
    · exact Ph.step (b := (st P q .pg, two x (y + 1))) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
        (hg _ _)
  | _ =>
    have h : isTest R q = false := by simp [isTest, hq]
    exact ⟨fun c hc => Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])⟩

/-- The backward phase of the mirror of a test fragment toward the zero
branch. -/
lemma bph_zr {q : ℕ} (x y : ℕ) :
    (∀ c ≤ pm P, Ph (toTwo P R).B (bsz P) (st P q (.zr c), two x y)) ∧
      Ph (toTwo P R).B (bsz P) (st P q .zg, two x y) ∧
      Ph (toTwo P R).B (bsz P) (st P q .zd, two x y) := by
  have hf := fp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h0 : 0 < fp P R q := by omega
  cases hq : R.fwd q with
  | test i t₀ t₁ =>
    have h : isTest R q = true := by simp [isTest, hq]
    have hdm : isDM R q = true := by simp [isDM, h]
    have hd : isDec R q = false := by simp [isDec, hq]
    have hr : ∀ c < fp P R q, ∀ x y, Ph (toTwo P R).B (bsz P) (st P q (.zr c), two x y) := by
      intro c hc x y
      have hrun := run_mirror_back (f := (toTwo P R).B) (B := bsz P) (fp P R q)
        (fun c => st P q (.zr c)) (st P q .zg) (st P q .zd)
        (fun c hc x y => by
          by_cases hc1 : c + 1 < fp P R q <;> by_cases hc0 : c = 0 <;>
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun c hc => st_mod_ne (by simp only [Loc.idx]; omega) (by simp))
        (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
        x y c hc
      refine Ph.run hrun ?_
      have hlt := Nat.mod_lt (c + x) h0
      by_cases hc0 : (c + x) % fp P R q = 0
      · rw [hc0]
        refine Ph.none ?_
        have h1' : 0 + 1 < fp P R q := by omega
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]
      · exact Ph.step (b := (st P q (.fr ((c + x) % fp P R q)), two 0 (y + (c + x) / fp P R q)))
          (by
              simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                  [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                  two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                  ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                  true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                  Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                  Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                  Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                  false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
                  Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
          (bph_fr hP (by omega) _ _)
    have hg : ∀ x y, Ph (toTwo P R).B (bsz P) (st P q .zg, two x y) := by
      intro x y
      rcases y with _ | y
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
      · exact Ph.step (b := (st P q (.zr 0), two x (y + 1))) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
          (hr 0 h0 _ _)
    refine ⟨fun c hc => ?_, hg x y, ?_⟩
    · by_cases hc' : c < fp P R q
      · exact hr c hc' x y
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
    · exact Ph.step (b := (st P q .zg, two x (y + 1))) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
        (hg _ _)
  | _ =>
    have h : isTest R q = false := by simp [isTest, hq]
    exact ⟨fun c hc => Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])⟩

/-- The backward phase at the exit state of a fragment. -/
lemma bph_exitSt (s t x y : ℕ) : Ph (toTwo P R).B (bsz P) (exitSt P R s t, two x y) := by
  unfold exitSt
  split
  · exact (bph_mh2 hP x y).1
  · exact (bph_vh hP x y).1
  · split_ifs
    · exact (bph_zr hP x y).1 0 (by simp)
    · exact (bph_pr hP x y).1 0 (by simp)
  · exact Ph.entry (by simp [st_entry_mod])

omit hP in
lemma join_ne (hR : R.WF) {q i s₀ s₁ : ℕ} (hb : R.bwd q = .join i s₀ s₁) : s₁ ≠ s₀ := by
  rintro rfl
  obtain ⟨t₁, hs₀⟩ := hR.join₀ q i s₁ s₁ hb
  rcases hR.join₁ q i s₁ s₁ hb with hs | ⟨t₀, hs⟩
  · rw [hs] at hs₀; cases hs₀
  · rw [hs] at hs₀
    simp only [Fwd.test.injEq] at hs₀
    exact hR.test_ne _ _ _ _ hs hs₀.2.1

variable (hR : R.WF)
include hR

/-- Backwards a join fragment's division leaves by the exit state of the
predecessor on its side. -/
lemma back_jz_exit {q i s₀ s₁ : ℕ} (hb : R.bwd q = .join i s₀ s₁) (x : ℕ) :
    (toTwo P R).B (st P q (.jzr 0), two x 0) = some (exitSt P R s₀ q, two x 0) := by
  have h2 := one_lt_bp (R := R) hP q
  obtain ⟨t₁', hs⟩ := hR.join₀ q i s₀ s₁ hb
  obtain ⟨t₁, ht⟩ := fwd_exitSt (P := P) hR (show (R.fwd s₀).Into q by simp [hs, Fwd.Into])
  have hport : port P R q s₀ = st P q (.jzr 0) := by simp [port, hb]
  simp only [Flow.B, bwd_st (show (Loc.jzr 0).idx ≤ pm P by simp [Loc.idx]), bwdA, hb,
    show 0 < bp P R q by omega, ↓reduceIte, two_one, Flow.undo, ht, hport]

lemma back_jp_exit {q i s₀ s₁ : ℕ} (hb : R.bwd q = .join i s₀ s₁) (x : ℕ) :
    (toTwo P R).B (st P q (.jpr 0), two x 0) = some (exitSt P R s₁ q, two x 0) := by
  have h2 := one_lt_bp (R := R) hP q
  have hi : (R.fwd s₁).Into q := by
    rcases hR.join₁ q i s₀ s₁ hb with hs | ⟨t₀, hs⟩ <;> simp [hs, Fwd.Into]
  obtain ⟨t₁, ht⟩ := fwd_exitSt (P := P) hR hi
  have hport : port P R q s₁ = st P q (.jpr 0) := by simp [port, hb, join_ne hR hb]
  simp only [Flow.B, bwd_st (show (Loc.jpr 0).idx ≤ pm P by simp [Loc.idx]), bwdA, hb,
    show 0 < bp P R q by omega, ↓reduceIte, two_one, Flow.undo, ht, hport]

/-- The backward phase of the divisions of a join fragment. -/
lemma bph_jd {q : ℕ} (x y : ℕ) :
    (∀ c ≤ pm P, Ph (toTwo P R).B (bsz P) (st P q (.jzr c), two x y)) ∧
      (∀ c ≤ pm P, Ph (toTwo P R).B (bsz P) (st P q (.jpr c), two x y)) := by
  have hbl := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  have h0 : 0 < bp P R q := by omega
  cases hb : R.bwd q with
  | join i s₀ s₁ =>
    have h : isJoin R q = true := by simp [isJoin, hb]
    have e1 : bp P R q - 1 < bp P R q := by omega
    have e2 : ¬ bp P R q < bp P R q := by omega
    constructor
    · intro c hc
      by_cases hc' : c < bp P R q
      · refine Ph.run (run_div_back (f := (toTwo P R).B) (B := bsz P) (bp P R q)
          (fun c => st P q (.jzr c)) (fun c => st P q (.jzd c)) (st P q .jzg)
          (exitSt P R s₀ q) h0 (back_jz_exit hP hR hb) (fun x y => by
              simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                  [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                  two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                  ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                  true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                  Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                  Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                  Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                  false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
                  Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
          (fun x y => by
              simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                  [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                  two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                  ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                  true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                  Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                  Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                  Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                  false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
                  Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
          (fun c hc hc' x y => by
            have := Nat.pos_iff_ne_zero.mp hc
            have e3 : c - 1 < bp P R q := by omega
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
          (fun c hc x y => by by_cases hc0 : c = 0 <;>
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
          (fun c hc => ⟨st_mod_ne (by simp only [Loc.idx]; omega) (by simp),
            st_mod_ne (by simp only [Loc.idx]; omega) (by simp)⟩)
          (st_mod_ne (by simp [Loc.idx]) (by simp)) y c x hc') (bph_exitSt hP _ _ _ _)
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
    · intro c hc
      by_cases hc' : c < bp P R q
      · refine Ph.run (run_div_back (f := (toTwo P R).B) (B := bsz P) (bp P R q)
          (fun c => st P q (.jpr c)) (fun c => st P q (.jpd c)) (st P q .jpg)
          (exitSt P R s₁ q) h0 (back_jp_exit hP hR hb) (fun x y => by
              simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                  [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                  two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                  ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                  true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                  Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                  Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                  Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                  false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
                  Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
          (fun x y => by
              simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                  [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                  two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                  ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                  true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                  Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                  Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                  Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                  false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
                  Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
          (fun c hc hc' x y => by
            have := Nat.pos_iff_ne_zero.mp hc
            have e3 : c - 1 < bp P R q := by omega
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
          (fun c hc x y => by by_cases hc0 : c = 0 <;>
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
          (fun c hc => ⟨st_mod_ne (by simp only [Loc.idx]; omega) (by simp),
            st_mod_ne (by simp only [Loc.idx]; omega) (by simp)⟩)
          (st_mod_ne (by simp [Loc.idx]) (by simp)) y c x hc') (bph_exitSt hP _ _ _ _)
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
  | _ =>
    have h : isJoin R q = false := by simp [isJoin, hb]
    exact ⟨fun c hc => Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add,
            *]), fun c hc => Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])⟩

/-- The backward phase of the mirror of a join fragment. -/
lemma bph_jr {q : ℕ} (x y : ℕ) :
    (∀ c ≤ pm P, Ph (toTwo P R).B (bsz P) (st P q (.jr c), two x y)) ∧
      Ph (toTwo P R).B (bsz P) (st P q .jg, two x y) ∧
      Ph (toTwo P R).B (bsz P) (st P q .jd, two x y) := by
  have hbl := bp_le (P := P) (R := R) q
  have h1 := one_lt_bp (R := R) hP q
  have h0 : 0 < bp P R q := by omega
  by_cases h : isJoin R q = true
  · have hr : ∀ c < bp P R q, ∀ x y, Ph (toTwo P R).B (bsz P) (st P q (.jr c), two x y) := by
      intro c hc x y
      have hrun := run_mirror_back (f := (toTwo P R).B) (B := bsz P) (bp P R q)
        (fun c => st P q (.jr c)) (st P q .jg) (st P q .jd)
        (fun c hc x y => by
          by_cases hc1 : c + 1 < bp P R q <;> by_cases hc0 : c = 0 <;>
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun x y => by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
        (fun c hc => st_mod_ne (by simp only [Loc.idx]; omega) (by simp))
        (st_mod_ne (by simp [Loc.idx]) (by simp)) (st_mod_ne (by simp [Loc.idx]) (by simp))
        x y c hc
      refine Ph.run hrun ?_
      have hlt := Nat.mod_lt (c + x) h0
      by_cases hc0 : (c + x) % bp P R q = 0
      · rw [hc0]
        exact Ph.step (b := (st P q (.jpr 0), two 0 (y + (c + x) / bp P R q))) (by
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
          ((bph_jd hP hR 0 _).2 0 (by simp))
      · exact Ph.step (b := (st P q (.jzr ((c + x) % bp P R q)), two 0 (y + (c + x) / bp P R q)))
          (by
              simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                  [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                  two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                  ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                  true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                  Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                  Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                  Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                  false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
                  Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
          ((bph_jd hP hR 0 _).1 _ (by omega))
    have hg : ∀ x y, Ph (toTwo P R).B (bsz P) (st P q .jg, two x y) := by
      intro x y
      rcases y with _ | y
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
      · exact Ph.step (b := (st P q (.jr 0), two x (y + 1))) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
          (hr 0 h0 _ _)
    refine ⟨fun c hc => ?_, hg x y, ?_⟩
    · by_cases hc' : c < bp P R q
      · exact hr c hc' x y
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
    · exact Ph.step (b := (st P q .jg, two x (y + 1))) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
        (hg _ _)
  · exact ⟨fun c hc => Ph.none (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]), Ph.none (by
      simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only [Flow.B,
          Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
          update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
          add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
          Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
          st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
          Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
          iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero,
          Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])⟩

/-- Every two-counter configuration at a local state gets stuck or reaches a
block entry, backwards. -/
lemma bph_st {q : ℕ} {l : Loc} (hl : l.idx ≤ pm P) (x y : ℕ) :
    Ph (toTwo P R).B (bsz P) (st P q l, two x y) := by
  have hf := fp_le (P := P) (R := R) q
  have hbl := bp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h2 := one_lt_bp (R := R) hP q
  have e1 : bp P R q - 1 < bp P R q := by omega
  have e2 : ¬ bp P R q < bp P R q := by omega
  have hb0 : 0 < bp P R q := by omega
  cases l <;> simp only [Loc.idx] at hl
  case e => exact Ph.entry (by simp [st_entry_mod])
  case a => exact bph_a x y
  case dX =>
    by_cases hq : R.fwd q = .stop
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
    rcases x with _ | x
    · exact Ph.step (b := (st P q .e, two 0 y)) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
        (Ph.entry (by simp [st_entry_mod]))
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  case dY =>
    cases hq : R.fwd q with
    | stop => exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
    | _ =>
      rcases y with _ | y
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
      · exact Ph.step (b := (st P q .a, two x (y + 1))) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
          (bph_a _ _)
  case fr c => exact bph_fr hP hl x y
  case fd c => exact bph_fd hP hl x y
  case fg => exact bph_fg hP x y
  case fz c => exact bph_fz hP hl x y
  case mh1 => exact (bph_mh1 hP x y).1
  case mm1 => exact (bph_mh1 hP x y).2.1
  case mi j => exact (bph_mh1 hP x y).2.2 j hl
  case mh2 => exact (bph_mh2 hP x y).1
  case mm2 => exact (bph_mh2 hP x y).2.1
  case mk => exact (bph_mh2 hP x y).2.2
  case vh => exact (bph_vh hP x y).1
  case vm => exact (bph_vh hP x y).2.1
  case vk => exact (bph_vh hP x y).2.2
  case pr c => exact (bph_pr hP x y).1 c hl
  case pg => exact (bph_pr hP x y).2.1
  case pd => exact (bph_pr hP x y).2.2
  case zr c => exact (bph_zr hP x y).1 c hl
  case zg => exact (bph_zr hP x y).2.1
  case zd => exact (bph_zr hP x y).2.2
  case jzr c => exact (bph_jd hP hR x y).1 c hl
  case jpr c => exact (bph_jd hP hR x y).2 c hl
  case jr c => exact (bph_jr hP hR x y).1 c hl
  case jg => exact (bph_jr hP hR x y).2.1
  case jd => exact (bph_jr hP hR x y).2.2
  case jzd c =>
    by_cases h : isJoin R q = true ∧ c < bp P R q
    · rcases x with _ | x
      · exact Ph.none (by by_cases hc0 : c = 0 <;>
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
      · exact Ph.step (b := (st P q (.jzr c), two (x + 1) y))
          (by by_cases hc0 : c = 0 <;>
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
          ((bph_jd hP hR _ _).1 c hl)
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  case jpd c =>
    by_cases h : isJoin R q = true ∧ c < bp P R q
    · rcases x with _ | x
      · exact Ph.none (by by_cases hc0 : c = 0 <;>
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
      · exact Ph.step (b := (st P q (.jpr c), two (x + 1) y))
          (by by_cases hc0 : c = 0 <;>
            simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
                [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero,
                two_one, update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero,
                ↓reduceIte, add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true,
                true_or, or_true, Bool.false_eq_true, false_and, and_false, reduceCtorEq,
                Option.some.injEq, st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq,
                Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq,
                Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true, iff_false, true_iff,
                false_iff, not_true_eq_false, not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq,
                Nat.sub_add_cancel, Nat.zero_add, *])
          ((bph_jd hP hR _ _).2 c hl)
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  case jzg =>
    by_cases h : isJoin R q = true
    · refine Ph.step (b := (st P q (.jzd (bp P R q - 1)), two (x + 1) y)) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]) ?_
      exact Ph.step (b := (st P q (.jzr (bp P R q - 1)), two (x + 1) y))
        (by by_cases hc0 : bp P R q - 1 = 0 <;>
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
        ((bph_jd hP hR _ _).1 _ (by omega))
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  case jpg =>
    by_cases h : isJoin R q = true
    · refine Ph.step (b := (st P q (.jpd (bp P R q - 1)), two (x + 1) y)) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *]) ?_
      exact Ph.step (b := (st P q (.jpr (bp P R q - 1)), two (x + 1) y))
        (by by_cases hc0 : bp P R q - 1 = 0 <;>
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
        ((bph_jd hP hR _ _).2 _ (by omega))
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  case jzx =>
    by_cases h : isJoin R q = true
    · rcases x with _ | x
      · exact Ph.step (b := (st P q (.jzr 0), two 0 y)) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
          ((bph_jd hP hR _ _).1 0 (by simp))
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  case jpx c =>
    by_cases h : isJoin R q = true ∧ 0 < c ∧ c < bp P R q
    · have hc0 : c ≠ 0 := by omega
      rcases x with _ | x
      · exact Ph.step (b := (st P q (.jpr c), two 0 y)) (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
          ((bph_jd hP hR _ _).2 c hl)
      · exact Ph.none (by
          simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
              [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
              update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
              add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
              Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq,
              st_eq_st_iff, st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq,
              Loc.jzr.injEq, Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq,
              Loc.jpd.injEq, iff_true, iff_false, true_iff, false_iff, not_true_eq_false,
              not_false_eq_true, Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel,
              Nat.zero_add, *])
    · exact Ph.none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])

/-- Every two-counter configuration gets stuck or reaches a block entry,
backwards. -/
lemma bph {c : FConf} (hc : Low 2 c.2) : Ph (toTwo P R).B (bsz P) c := by
  obtain ⟨s, w⟩ := c
  simp only at hc
  rw [eq_two_of_low hc]
  rcases toTwo_cases (P := P) (R := R) s with ⟨q, l, hl, rfl⟩ | ⟨-, h0⟩
  · exact bph_st hP hR hl _ _
  · exact Ph.none (by simp [Flow.B, h0])

end back

end Collatz.CtCycleFiniteness
