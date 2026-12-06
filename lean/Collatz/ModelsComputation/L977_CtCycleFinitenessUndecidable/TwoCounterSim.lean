import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounterBack

/-!
# Backward runs between boundary configurations

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. Backwards, a configuration at a block entry that is not a
boundary configuration gets stuck (`toTwo_entryB`), so every configuration
reaches a boundary configuration or gets stuck (`toTwo_reachB`). From a
boundary configuration whose configuration `R` cannot step back, the
two-counter flowchart gets stuck through states off the block entries
(`toTwo_stopB`): a backward run to another block entry would be a forward run
of `R`'s simulation into this boundary configuration.
-/

namespace Collatz.CtCycleFiniteness

section first

variable {f : FConf → Option FConf} {B : ℕ}

/-- Two runs from one configuration to block entries, each through states off
the block entries, are the same run. -/
lemma first_entry {a b b' : FConf} {n m : ℕ} (hn : 0 < n) (hm : 0 < m)
    (h₁ : iter f n a = some b) (hb : b.1 % B = 0)
    (i₁ : ∀ k, 0 < k → k < n → ∃ c, iter f k a = some c ∧ c.1 % B ≠ 0)
    (h₂ : iter f m a = some b') (hb' : b'.1 % B = 0)
    (i₂ : ∀ k, 0 < k → k < m → ∃ c, iter f k a = some c ∧ c.1 % B ≠ 0) : n = m ∧ b = b' := by
  rcases lt_trichotomy n m with h | rfl | h
  · obtain ⟨c, hc, hi⟩ := i₂ n hn h
    rw [h₁, Option.some.injEq] at hc
    subst hc
    exact absurd hb hi
  · rw [h₁, Option.some.injEq] at h₂
    exact ⟨rfl, h₂⟩
  · obtain ⟨c, hc, hi⟩ := i₁ m hm h
    rw [h₂, Option.some.injEq] at hc
    subst hc
    exact absurd hb' hi

/-- A run that reaches a block entry through states off the block entries
does not get stuck before it through such states. -/
lemma first_entry_stop {a b : FConf} {n m : ℕ} (hn : 0 < n)
    (h₁ : iter f n a = some b) (hb : b.1 % B = 0)
    (h₂ : iter f m a = none)
    (i₂ : ∀ k, 0 < k → k < m → ∃ c, iter f k a = some c ∧ c.1 % B ≠ 0) : False := by
  rcases Nat.lt_or_ge n m with h | h
  · obtain ⟨c, hc, hi⟩ := i₂ n hn h
    rw [h₁, Option.some.injEq] at hc
    subst hc
    exact hi hb
  · rw [iter_none_of_le f h₂ h] at h₁
    cases h₁

end first

variable {P : List ℕ} {R : Flow}

/-- A step of the two-counter flowchart leaves counters past `1` alone. -/
lemma F_agree {c c' : FConf} (h : (toTwo P R).F c = some c') : ∀ j, 2 ≤ j → c'.2 j = c.2 j := by
  have hu := (toTwo_uses (P := P) (R := R) c.1).1
  obtain ⟨s, w⟩ := c
  simp only at hu
  intro j hj
  cases hf : (toTwo P R).fwd s with
  | inc i t =>
    simp only [Flow.F, hf, Option.some.injEq] at h
    subst h
    have : i < 2 := by simpa [hf, Fwd.ctr] using hu
    exact Function.update_of_ne (by omega) _ _
  | dec i t =>
    simp only [Flow.F, hf] at h
    split_ifs at h
    simp only [Option.some.injEq] at h
    subst h
    have : i < 2 := by simpa [hf, Fwd.ctr] using hu
    exact Function.update_of_ne (by omega) _ _
  | test i t₀ t₁ =>
    simp only [Flow.F, hf, Option.some.injEq] at h
    subst h
    rfl
  | stop => simp [Flow.F, hf] at h

/-- `R`'s backward step being stuck depends on the counters it reads only. -/
lemma B_none_congr (hU : R.Uses P.length) {q : ℕ} {v w : ℕ → ℕ}
    (hvw : ∀ j < P.length, v j = w j) (h : R.B (q, v) = none) : R.B (q, w) = none := by
  have hundo : ∀ s, R.undo s q v = none → R.undo s q w = none := by
    intro s hs
    have hv := hvw _ (hU s).1
    unfold Flow.undo at hs ⊢
    cases hf : R.fwd s with
    | inc i t =>
      simp only [hf, Fwd.ctr] at hv hs ⊢
      have h0 : ¬ 0 < v i := fun h0 => by simp [h0] at hs
      simp only [show ¬ 0 < w i by rw [← hv]; exact h0, ↓reduceIte]
    | dec i t => simp [hf] at hs
    | test i t₀ t₁ =>
      simp only [hf, Fwd.ctr] at hv hs ⊢
      have h0 : ¬ (v i = 0 ↔ q = t₀) := fun h0 => by simp [h0] at hs
      simp only [show ¬ (w i = 0 ↔ q = t₀) by rw [← hv]; exact h0, ↓reduceIte]
    | stop => rfl
  cases hb : R.bwd q with
  | none => simp [Flow.B, hb]
  | single s => simp only [Flow.B, hb] at h ⊢; exact hundo s h
  | join i s₀ s₁ =>
    have hv := hvw i (by simpa [hb, Bwd.ctr] using (hU q).2)
    simp only [Flow.B, hb] at h ⊢
    rw [← hv]
    split_ifs at h ⊢ <;> exact hundo _ h

/-- An undone edge leads back to its source. -/
lemma Flow.undo_fst {M : Flow} {s t : ℕ} {v : ℕ → ℕ} {c : FConf} (h : M.undo s t v = some c) :
    c.1 = s := by
  unfold Flow.undo at h
  split at h <;> (try split_ifs at h) <;> simp only [Option.some.injEq, reduceCtorEq] at h <;>
    rw [← h]

/-- The exit state of a fragment of an edge is off the block entries. -/
lemma exitSt_inner {s t : ℕ} (hi : (R.fwd s).Into t) : exitSt P R s t % bsz P ≠ 0 := by
  unfold exitSt
  cases hs : R.fwd s with
  | stop => simp [hs, Fwd.Into] at hi
  | test i t₀ t₁ =>
    simp only
    split_ifs <;> exact st_mod_ne (by simp [Loc.idx]) (by simp)
  | _ => exact st_mod_ne (by simp [Loc.idx]) (by simp)

section back

variable (hP : ∀ p ∈ P, p.Prime) (hR : R.WF)
include hP hR

/-- A step of the backward flowchart leaves counters past `1` alone. -/
lemma B_low {c c' : FConf} (hc : Low 2 c.2) (h : (toTwo P R).B c = some c') : Low 2 c'.2 := by
  have hF := (Flow.F_eq_some_iff (toTwo_wf hP hR) c' c).mpr h
  intro j hj
  rw [← F_agree hF j hj]
  exact hc j hj

lemma iterB_low {c : FConf} (hc : Low 2 c.2) (n : ℕ) :
    ∀ c', iter (toTwo P R).B n c = some c' → Low 2 c'.2 := by
  induction n with
  | zero => intro c' h; simp only [iter_zero, Option.some.injEq] at h; subst h; exact hc
  | succ n ih =>
    intro c' h
    rw [iter_succ] at h
    cases h' : iter (toTwo P R).B n c with
    | none => rw [h'] at h; cases h
    | some d => rw [h'] at h; exact B_low hP hR (ih d h') h

/-- Backwards from the exit state of a fragment with `x = y = 0` the flowchart
gets stuck. -/
lemma stopB_zero {s t : ℕ} (hi : (R.fwd s).Into t) :
    RunStop (toTwo P R).B (bsz P) (exitSt P R s t, two 0 0) := by
  have h1 := one_lt_fp (R := R) hP s
  have hf := fp_le (P := P) (R := R) s
  have h0 : 0 < fp P R s := by omega
  have hin : ∀ {l : Loc}, l.idx = 0 → l ≠ .e → st P s l % bsz P ≠ 0 :=
    fun h0 he => st_mod_ne (by rw [h0]; exact Nat.zero_le _) he
  cases hs : R.fwd s with
  | inc i t' =>
    have h : isInc R s = true := by simp [isInc, hs]
    rw [show exitSt P R s t = st P s .mh2 by simp [exitSt, hs]]
    refine RunStop.head (b := (st P s .mh1, two 0 0)) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
      (hin rfl (by simp)) ?_
    refine RunStop.head (b := (st P s .a, two 0 0)) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
      (hin rfl (by simp)) ?_
    exact RunStop.of_none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  | dec i t' =>
    have h : isDec R s = true := by simp [isDec, hs]
    have hdm : isDM R s = true := by simp [isDM, h]
    rw [show exitSt P R s t = st P s .vh by simp [exitSt, hs]]
    refine RunStop.head (b := (st P s (.fr 0), two 0 0)) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
      (hin rfl (by simp)) ?_
    refine RunStop.head (b := (st P s .a, two 0 0)) (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
      (hin rfl (by simp)) ?_
    exact RunStop.of_none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])
  | test i t₀ t₁ =>
    have h : isTest R s = true := by simp [isTest, hs]
    have hdm : isDM R s = true := by simp [isDM, h]
    have hd : isDec R s = false := by simp [isDec, hs]
    have hne := hR.test_ne s i t₀ t₁ hs
    simp only [hs, Fwd.Into] at hi
    rcases hi with rfl | rfl
    · rw [show exitSt P R s t₀ = st P s (.zr 0) by simp [exitSt, hs]]
      have h1' : 0 + 1 < fp P R s := by omega
      exact RunStop.of_none (by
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
    · rw [show exitSt P R s t₁ = st P s (.pr 0) by simp [exitSt, hs, Ne.symm hne]]
      refine RunStop.head (b := (st P s (.fr 0), two 0 0)) (by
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
        (hin rfl (by simp)) ?_
      refine RunStop.head (b := (st P s .a, two 0 0)) (by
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
        (hin rfl (by simp)) ?_
      exact RunStop.of_none (by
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
  | stop => simp [hs, Fwd.Into] at hi

/-- Backwards a configuration at a block entry that is not a boundary
configuration gets stuck through states off the block entries. -/
theorem toTwo_entryB {c : FConf} (hc : c.1 % bsz P = 0) (hl : Low 2 c.2)
    (hxy : c.2 1 ≠ 0 ∨ c.2 0 = 0) : RunStop (toTwo P R).B (bsz P) c := by
  obtain ⟨s, w⟩ := c
  simp only at hc hl hxy
  set q := s / bsz P
  have hs : s = st P q .e := by
    rw [st_entry_mod]; exact (Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero hc)).symm
  rw [hs, eq_two_of_low hl]
  set x := w 0
  set y := w 1
  have he : Loc.e.idx ≤ pm P := by simp [Loc.idx]
  have h2 := one_lt_bp (R := R) hP q
  cases hb : R.bwd q with
  | none => exact RunStop.of_none (by simp [Flow.B, bwd_st he, bwdA, hb])
  | single s' =>
    have hi := hR.single q s' hb
    obtain ⟨t₁, ht⟩ := fwd_exitSt (P := P) hR hi
    have hport : port P R q s' = st P q .e := by simp [port, hb]
    have hstep : (toTwo P R).B (st P q .e, two x y) =
        if y = 0 then some (exitSt P R s' q, two x y) else none := by
      simp only [Flow.B, bwd_st he, bwdA, hb, Flow.undo, ht, hport, two_one, iff_true]
    by_cases hy : y = 0
    · have hx : x = 0 := by tauto
      rw [hy, hx] at hstep ⊢
      exact RunStop.head (by rw [hstep]; rfl) (exitSt_inner hi) (stopB_zero hP hR hi)
    · exact RunStop.of_none (by simp [hstep, hy])
  | join i s₀ s₁ =>
    have hj : isJoin R q = true := by simp [isJoin, hb]
    have h0 : 0 < bp P R q := by omega
    by_cases hy : y = 0
    · have hx : x = 0 := by tauto
      rw [hy, hx]
      refine RunStop.head (b := (st P q (.jr 0), two 0 0)) (by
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
        (st_mod_ne (by simp [Loc.idx]) (by simp)) ?_
      refine RunStop.head (b := (st P q (.jpr 0), two 0 0)) (by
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
        (st_mod_ne (by simp [Loc.idx]) (by simp)) ?_
      have hi : (R.fwd s₁).Into q := by
        rcases hR.join₁ q i s₀ s₁ hb with hs | ⟨t₀, hs⟩ <;> simp [hs, Fwd.Into]
      exact RunStop.head (back_jp_exit hP hR hb 0) (exitSt_inner hi) (stopB_zero hP hR hi)
    · exact RunStop.of_none (by
        simp (disch := first | omega | (simp only [Loc.idx]; omega) | assumption | simp) only
            [Flow.B, Flow.undo, fwd_st, bwd_st, fwdA, bwdA, fPos, bPos, frOut, two_zero, two_one,
            update_two_zero, update_two_one, Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte,
            add_pos_iff, Nat.lt_irrefl, Nat.zero_lt_succ, true_and, and_true, true_or, or_true,
            Bool.false_eq_true, false_and, and_false, reduceCtorEq, Option.some.injEq, st_eq_st_iff,
            st_eq_port_iff, Loc.fr.injEq, Loc.zr.injEq, Loc.pr.injEq, Loc.jr.injEq, Loc.jzr.injEq,
            Loc.jpr.injEq, Loc.mi.injEq, Loc.fd.injEq, Loc.jzd.injEq, Loc.jpd.injEq, iff_true,
            iff_false, true_iff, false_iff, not_true_eq_false, not_false_eq_true,
            Nat.add_one_ne_zero, Prod.mk.injEq, Nat.sub_add_cancel, Nat.zero_add, *])

/-- Every two-counter configuration reaches a boundary configuration or gets
stuck, backwards. -/
theorem toTwo_reachB {c : FConf} (hc : Low 2 c.2) :
    ∃ n, iter (toTwo P R).B n c = none ∨
      ∃ q v u, NLabel P u ∧ iter (toTwo P R).B n c = some (bd P q v u) := by
  rcases bph hP hR hc with ⟨n, hn, -⟩ | ⟨c', hc', n, hn, -⟩
  · exact ⟨n, Or.inl hn⟩
  · have hl' : Low 2 c'.2 := iterB_low hP hR hc n c' hn
    by_cases hb : c'.2 1 = 0 ∧ c'.2 0 ≠ 0
    · obtain ⟨v, u, hu, he⟩ := bd_of hP hc' hl' hb.1 hb.2
      exact ⟨n, Or.inr ⟨_, v, u, hu, by rw [hn, ← he]⟩⟩
    · obtain ⟨m, hm, -⟩ := toTwo_entryB hP hR hc' hl' (by tauto)
      exact ⟨n + m, Or.inl (by rw [iter_add, hn]; exact hm)⟩

/-- Backward runs of length `n` are forward runs read backwards. -/
lemma iterB_rev {a b : FConf} {n : ℕ} (h : iter (toTwo P R).B n a = some b) {k : ℕ}
    (hk : k ≤ n) : ∃ c, iter (toTwo P R).B (n - k) a = some c ∧
      iter (toTwo P R).F k b = some c := by
  obtain ⟨c, hc⟩ := iter_some_of_le _ h (Nat.sub_le n k)
  refine ⟨c, hc, ?_⟩
  have : iter (toTwo P R).B k c = some b := by
    rw [show n = (n - k) + k by omega, iter_add, hc] at h
    exact h
  exact ((Flow.iter_F_eq_some_iff (toTwo_wf hP hR) k b c).mpr this)

variable (hnd : P.Nodup) (hU : R.Uses P.length)
include hnd hU

/-- From a boundary configuration whose configuration `R` cannot step back,
the two-counter flowchart gets stuck backwards through states off the block
entries. -/
theorem toTwo_stopB {q u : ℕ} {v : ℕ → ℕ} (hu : NLabel P u) (h : R.B (q, v) = none) :
    ∃ n, iter (toTwo P R).B n (bd P q v u) = none ∧
      ∀ k, 0 < k → k < n → ∃ c, iter (toTwo P R).B k (bd P q v u) = some c ∧
        c.1 % bsz P ≠ 0 := by
  set c₀ := bd P q v u with hc₀
  have hl₀ : Low 2 c₀.2 := low_two _ _
  have he₀ : c₀.1 % bsz P = 0 := bd_mod q v u
  cases hB : (toTwo P R).B c₀ with
  | none => exact RunStop.of_none hB
  | some c₁ =>
    -- the first backward step leaves the block entry
    have hc₁ : c₁.1 % bsz P ≠ 0 := by
      have he : c₀ = (st P q .e, c₀.2) := by simp [hc₀, bd, st_entry_mod]
      rw [he] at hB
      simp only [Flow.B, bwd_st (show Loc.e.idx ≤ pm P by simp [Loc.idx]), bwdA] at hB
      cases hbq : R.bwd q with
      | none => simp [hbq] at hB
      | single s' =>
        simp only [hbq] at hB
        rw [Flow.undo_fst hB]
        exact exitSt_inner (hR.single q s' hbq)
      | join i s₀ s₁ =>
        simp only [hbq] at hB
        rw [Flow.undo_fst hB]
        exact st_mod_ne (by simp [Loc.idx]) (by simp)
    rcases bph hP hR (B_low hP hR hl₀ hB) with hs | ⟨c', hc', hr⟩
    · exact RunStop.head hB hc₁ hs
    · exfalso
      obtain ⟨n, hn, hrun, hin⟩ := Run.pos hB hc₁ hr
      have hl' : Low 2 c'.2 := iterB_low hP hR hl₀ n c' hrun
      -- the forward run from `c'` back to `c₀`
      have hF : iter (toTwo P R).F n c' = some c₀ := by
        obtain ⟨c, hc, hF⟩ := iterB_rev hP hR hrun (le_refl n)
        simp only [Nat.sub_self, iter_zero, Option.some.injEq] at hc
        rw [← hc] at hF
        exact hF
      have hFin : ∀ k, 0 < k → k < n → ∃ c, iter (toTwo P R).F k c' = some c ∧
          c.1 % bsz P ≠ 0 := by
        intro k hk hkn
        obtain ⟨c, hc, hF⟩ := iterB_rev hP hR hrun hkn.le
        obtain ⟨c'', hc'', hi⟩ := hin (n - k) (by omega) (by omega)
        rw [hc] at hc''
        cases hc''
        exact ⟨c, hF, hi⟩
      by_cases hb : c'.2 1 = 0 ∧ c'.2 0 ≠ 0
      · obtain ⟨v', u', hu', he'⟩ := bd_of hP hc' hl' hb.1 hb.2
        set s := c'.1 / bsz P
        rw [he'] at hF hFin
        cases hRF : R.F (s, v') with
        | none =>
          obtain ⟨m, hm, hmi⟩ := toTwo_stopF hP hnd hU hu' hRF
          exact first_entry_stop hn hF he₀ hm hmi
        | some tw =>
          obtain ⟨t, w⟩ := tw
          obtain ⟨m, hm, hmF, hmi⟩ := toTwo_sim hP hnd hR hU hu' hRF
          obtain ⟨-, heq⟩ := first_entry hn hm hF he₀ hFin hmF (bd_mod t w u') hmi
          obtain ⟨rfl, hvw, rfl⟩ := bd_inj hP hnd hu hu' heq
          have hRB := (Flow.F_eq_some_iff hR _ _).mp hRF
          have := B_none_congr hU (fun j hj => (hvw j hj)) h
          rw [this] at hRB
          cases hRB
      · obtain ⟨m, hm, hmi⟩ := toTwo_entryF (R := R) hc' hl' (by tauto)
        exact first_entry_stop hn hF he₀ hm hmi

end back

end Collatz.CtCycleFiniteness
