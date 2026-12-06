import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounter

/-!
# The two-counter flowchart is well-formed

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. Inside a block every edge is recorded at its target with
the guarantee it carries; between blocks, the edge that leaves `q`'s fragment
toward `t` is a zero test of `y`, and `t`'s block records it at its entry or
at the entry of the matching division of its join fragment (`bwd_port`). So
`toTwo P R` is well-formed when `R` is (`toTwo_wf`).
-/

namespace Collatz.CtCycleFiniteness

variable {P : List ℕ} {R : Flow}

section cross

variable (hP : ∀ p ∈ P, p.Prime) (hR : R.WF)
include hP

lemma one_lt_fp (q : ℕ) : 1 < fp P R q := two_le_pp hP _
lemma one_lt_bp (q : ℕ) : 1 < bp P R q := two_le_pp hP _

omit hP in
lemma idx_zero_le {l : Loc} (h : l.idx = 0) : l.idx ≤ pm P := by rw [h]; exact Nat.zero_le _

omit hP in
lemma port_eq {t q : ℕ} : port P R t q = st P t .e ∨ port P R t q = st P t (.jzr 0) ∨
    port P R t q = st P t (.jpr 0) := by
  unfold port
  split
  · split_ifs <;> simp
  · simp

/-- The edge from `q` into `t` is recorded at `port t q`. -/
lemma bwd_port {t q : ℕ}
    (h : R.bwd t = .single q ∨ ∃ i s₀ s₁, R.bwd t = .join i s₀ s₁ ∧ (q = s₀ ∨ q = s₁)) :
    (toTwo P R).bwd (port P R t q) = .single (exitSt P R q t) ∨
      ∃ s₁, (toTwo P R).bwd (port P R t q) = .join 1 (exitSt P R q t) s₁ := by
  have hb := one_lt_bp (R := R) hP t
  rcases h with h | ⟨i, s₀, s₁, h, hq⟩
  · left
    rw [show port P R t q = st P t .e by simp [port, h], bwd_st (idx_zero_le rfl)]
    simp [bwdA, h]
  · right
    by_cases h0 : q = s₀
    · subst h0
      rw [show port P R t q = st P t (.jzr 0) by simp [port, h], bwd_st (idx_zero_le rfl)]
      simp only [bwdA, h]
      simp only [show 0 < bp P R t by omega, ↓reduceIte, Bwd.join.injEq, true_and, exists_eq']
    · have h1 : q = s₁ := hq.resolve_left h0
      subst h1
      rw [show port P R t q = st P t (.jpr 0) by simp [port, h, h0],
        bwd_st (idx_zero_le rfl)]
      simp only [bwdA, h]
      simp only [show 0 < bp P R t by omega, ↓reduceIte, Bwd.join.injEq, true_and, exists_eq']

include hR

omit hP in
/-- An edge of `R` gives `bwd_port`'s hypothesis. -/
lemma edge_recorded {q t : ℕ} (hi : (R.fwd q).Into t) :
    R.bwd t = .single q ∨ ∃ i s₀ s₁, R.bwd t = .join i s₀ s₁ ∧ (q = s₀ ∨ q = s₁) := by
  cases hq : R.fwd q with
  | inc i t' =>
    simp only [hq, Fwd.Into] at hi
    subst hi
    rcases hR.inc q i t' hq with h | ⟨s₀, h⟩
    · exact Or.inl h
    · exact Or.inr ⟨i, s₀, q, h, Or.inr rfl⟩
  | dec i t' =>
    simp only [hq, Fwd.Into] at hi
    subst hi
    exact Or.inl (hR.dec q i t' hq)
  | test i t₀ t₁ =>
    simp only [hq, Fwd.Into] at hi
    rcases hi with rfl | rfl
    · rcases hR.test₀ q i _ t₁ hq with h | ⟨s₁, h⟩
      · exact Or.inl h
      · exact Or.inr ⟨i, q, s₁, h, Or.inl rfl⟩
    · rcases hR.test₁ q i t₀ _ hq with h | ⟨s₀, h⟩
      · exact Or.inl h
      · exact Or.inr ⟨i, s₀, q, h, Or.inr rfl⟩
  | stop => simp [hq, Fwd.Into] at hi

omit hP in
/-- The exit state of a fragment tests `y` with zero branch into the port. -/
lemma fwd_exitSt {s t : ℕ} (hi : (R.fwd s).Into t) :
    ∃ t₁, (toTwo P R).fwd (exitSt P R s t) = .test 1 (port P R t s) t₁ := by
  cases hs : R.fwd s with
  | inc i t' =>
    simp only [hs, Fwd.Into] at hi
    subst hi
    rw [show exitSt P R s t' = st P s .mh2 by simp [exitSt, hs], fwd_st (idx_zero_le rfl)]
    simp [fwdA, hs]
  | dec i t' =>
    simp only [hs, Fwd.Into] at hi
    subst hi
    rw [show exitSt P R s t' = st P s .vh by simp [exitSt, hs], fwd_st (idx_zero_le rfl)]
    simp [fwdA, hs]
  | test i t₀ t₁ =>
    simp only [hs, Fwd.Into] at hi
    have hne := hR.test_ne s i t₀ t₁ hs
    rcases hi with rfl | rfl
    · rw [show exitSt P R s t₀ = st P s (.zr 0) by simp [exitSt, hs],
        fwd_st (idx_zero_le rfl)]
      simp [fwdA, hs]
    · rw [show exitSt P R s t₁ = st P s (.pr 0) by simp [exitSt, hs, Ne.symm hne],
        fwd_st (idx_zero_le rfl)]
      simp [fwdA, hs]
  | stop => simp [hs, Fwd.Into] at hi

end cross

section wf

variable (hP : ∀ p ∈ P, p.Prime) (hR : R.WF)
include hP

omit hP in
lemma st_ne_port {q t : ℕ} {l : Loc} (hl : l.idx ≤ pm P) (he : l ≠ .e) (hz : l ≠ .jzr 0)
    (hp : l ≠ .jpr 0) : port P R t q ≠ st P q l := by
  intro h
  rcases port_eq (P := P) (R := R) (t := t) (q := q) with h' | h' | h' <;> rw [h'] at h <;>
    · have := (st_inj (by simp [Loc.idx]) hl h).2
      subst this
      simp at he hz hp

include hR in
/-- The edge from `q` into `t` leaves by `n` and is recorded at the port. -/
lemma port_rec {q t n : ℕ} (hq : (R.fwd q).Into t) (hx : exitSt P R q t = n) :
    (toTwo P R).bwd (port P R t q) = .single n ∨
      ∃ s₁, (toTwo P R).bwd (port P R t q) = .join 1 n s₁ := by
  rw [← hx]
  exact bwd_port hP (edge_recorded hR hq)

lemma wf_inc (n i t : ℕ) (h : (toTwo P R).fwd n = .inc i t) :
    (toTwo P R).bwd t = .single n ∨ ∃ s₀, (toTwo P R).bwd t = .join i s₀ n := by
  rcases toTwo_cases (P := P) (R := R) n with ⟨q, l, hl, rfl⟩ | ⟨h0, -⟩
  swap; · rw [h0] at h; cases h
  rw [fwd_st hl] at h
  have hf := fp_le (P := P) (R := R) q
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h2 := one_lt_bp (R := R) hP q
  cases l <;> simp only [fwdA] at h <;> (repeat' split at h) <;>
    simp only [reduceCtorEq, Fwd.inc.injEq] at h <;> obtain ⟨rfl, rfl⟩ := h <;>
    rw [bwd_st (by simp only [Loc.idx]; omega)] <;> simp only [bwdA, fPos, bPos] <;>
    ((repeat' split) <;> simp_all [isInc, isDec, isTest, isDM, isJoin, st, Loc.code, Loc.tag,
        Loc.idx, Fwd.Into] <;> omega)

lemma wf_dec (n i t : ℕ) (h : (toTwo P R).fwd n = .dec i t) : (toTwo P R).bwd t = .single n := by
  rcases toTwo_cases (P := P) (R := R) n with ⟨q, l, hl, rfl⟩ | ⟨h0, -⟩
  swap; · rw [h0] at h; cases h
  rw [fwd_st hl] at h
  have hf := fp_le (P := P) (R := R) q
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h2 := one_lt_bp (R := R) hP q
  cases l <;> simp only [fwdA] at h <;> (repeat' split at h) <;>
    simp only [reduceCtorEq, Fwd.dec.injEq] at h <;> obtain ⟨rfl, rfl⟩ := h <;>
    rw [bwd_st (by simp only [Loc.idx]; omega)] <;> simp only [bwdA] <;>
    ((repeat' split) <;> simp_all [isInc, isDec, isTest, isDM, isJoin, st, Loc.code, Loc.tag,
        Loc.idx, Fwd.Into] <;> omega)

set_option maxHeartbeats 2000000 in
include hR in
lemma wf_test (n i t₀ t₁ : ℕ) (h : (toTwo P R).fwd n = .test i t₀ t₁) :
    t₀ ≠ t₁ ∧ ((toTwo P R).bwd t₀ = .single n ∨ ∃ s₁, (toTwo P R).bwd t₀ = .join i n s₁) ∧
      ((toTwo P R).bwd t₁ = .single n ∨ ∃ s₀, (toTwo P R).bwd t₁ = .join i s₀ n) := by
  rcases toTwo_cases (P := P) (R := R) n with ⟨q, l, hl, rfl⟩ | ⟨h0, -⟩
  swap; · rw [h0] at h; cases h
  rw [fwd_st hl] at h
  have hf := fp_le (P := P) (R := R) q
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h2 := one_lt_bp (R := R) hP q
  -- the four fragment exits, whose zero branch leaves the block
  have hexit : ∀ {l l' : Loc} {t : ℕ}, l.idx = 0 → l'.idx = 0 → l' ≠ .e → l' ≠ .jzr 0 →
      l' ≠ .jpr 0 → (R.fwd q).Into t → exitSt P R q t = st P q l →
      (toTwo P R).bwd (st P q l') = .single (st P q l) →
      Fwd.test 1 (port P R t q) (st P q l') = .test i t₀ t₁ →
      t₀ ≠ t₁ ∧ ((toTwo P R).bwd t₀ = .single (st P q l) ∨
        ∃ s₁, (toTwo P R).bwd t₀ = .join i (st P q l) s₁) ∧
      ((toTwo P R).bwd t₁ = .single (st P q l) ∨
        ∃ s₀, (toTwo P R).bwd t₁ = .join i s₀ (st P q l)) := by
    intro l l' t hl0 hl0' he hz hp hi hx hb' h
    simp only [Fwd.test.injEq] at h
    obtain ⟨rfl, rfl, rfl⟩ := h
    exact ⟨st_ne_port (by rw [hl0']; exact Nat.zero_le _) he hz hp, port_rec hP hR hi hx,
      Or.inl hb'⟩
  cases l
  case mh2 =>
    simp only [fwdA] at h
    split at h
    · rename_i i' t' hq
      exact hexit rfl rfl (by simp) (by simp) (by simp) (by simp [hq, Fwd.Into])
        (by simp [exitSt, hq]) (by rw [bwd_st (by simp [Loc.idx])]; simp [bwdA, isInc, hq]) h
    · cases h
  case vh =>
    simp only [fwdA] at h
    split at h
    · rename_i i' t' hq
      exact hexit rfl rfl (by simp) (by simp) (by simp) (by simp [hq, Fwd.Into])
        (by simp [exitSt, hq]) (by rw [bwd_st (by simp [Loc.idx])]; simp [bwdA, isDec, hq]) h
    · cases h
  case pr c =>
    simp only [fwdA] at h
    split at h
    · rename_i i' t₀' t₁' hq
      have hne := hR.test_ne q i' t₀' t₁' hq
      split_ifs at h with hc
      · subst hc
        exact hexit rfl rfl (by simp) (by simp) (by simp) (by simp [hq, Fwd.Into])
          (by simp [exitSt, hq, Ne.symm hne])
          (by rw [bwd_st (by simp [Loc.idx])]; simp [bwdA, isTest, hq]) h
    · cases h
  case zr c =>
    simp only [fwdA] at h
    split at h
    · rename_i i' t₀' t₁' hq
      split_ifs at h with hc
      · subst hc
        exact hexit rfl rfl (by simp) (by simp) (by simp) (by simp [hq, Fwd.Into])
          (by simp [exitSt, hq])
          (by rw [bwd_st (by simp [Loc.idx])]; simp [bwdA, isTest, hq]) h
    · cases h
  all_goals
    simp only [fwdA] at h
    (repeat' split at h) <;> simp only [reduceCtorEq, Fwd.test.injEq] at h <;>
      obtain ⟨rfl, rfl, rfl⟩ := h <;> refine ⟨?_, ?_, ?_⟩ <;>
      first
      | (simp only [ne_eq, st, Loc.code, Loc.tag, Loc.idx]; omega)
      | (rw [bwd_st (by simp only [Loc.idx]; omega)]; simp only [bwdA]; ((repeat' split) <;>
          simp_all [isInc, isDec, isTest, isDM, isJoin, st, Loc.code, Loc.tag, Loc.idx, Fwd.Into]
          <;> omega))

set_option maxHeartbeats 2000000 in
include hR in
lemma wf_single (t s : ℕ) (h : (toTwo P R).bwd t = .single s) : ((toTwo P R).fwd s).Into t := by
  rcases toTwo_cases (P := P) (R := R) t with ⟨q, l, hl, rfl⟩ | ⟨-, h0⟩
  swap; · rw [h0] at h; cases h
  rw [bwd_st hl] at h
  have hf := fp_le (P := P) (R := R) q
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h2 := one_lt_bp (R := R) hP q
  cases l
  case e =>
    simp only [bwdA] at h
    split at h
    · cases h
    · rename_i s' hq
      simp only [Bwd.single.injEq] at h
      subst h
      obtain ⟨t₁, ht⟩ := fwd_exitSt (P := P) hR (hR.single q s' hq)
      rw [ht]
      left
      simp [port, hq]
    · rename_i i' s₀ s₁ hq
      simp only [Bwd.single.injEq] at h
      subst h
      rw [fwd_st (by simp [Loc.idx])]
      simp [fwdA, isJoin, hq, Fwd.Into, show 0 < bp P R q by omega]
  all_goals
    simp only [bwdA, fPos, bPos] at h
    (repeat' split at h) <;> simp only [reduceCtorEq, Bwd.single.injEq] at h <;>
      subst h <;> rw [fwd_st (by simp only [Loc.idx]; omega)] <;> simp only [fwdA] <;>
      ((repeat' split) <;> simp_all [isInc, isDec, isTest, isDM, isJoin, st, Loc.code, Loc.tag,
          Loc.idx, Fwd.Into] <;> omega)

set_option maxHeartbeats 2000000 in
include hR in
lemma wf_join₀ (t i s₀ s₁ : ℕ) (h : (toTwo P R).bwd t = .join i s₀ s₁) :
    ∃ t₁, (toTwo P R).fwd s₀ = .test i t t₁ := by
  rcases toTwo_cases (P := P) (R := R) t with ⟨q, l, hl, rfl⟩ | ⟨-, h0⟩
  swap; · rw [h0] at h; cases h
  rw [bwd_st hl] at h
  have hf := fp_le (P := P) (R := R) q
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h2 := one_lt_bp (R := R) hP q
  cases l
  case jzr c =>
    simp only [bwdA] at h
    split at h
    · rename_i i' s₀' s₁' hq
      split_ifs at h with hc hc0
      · subst hc0
        simp only [Bwd.join.injEq] at h
        obtain ⟨rfl, rfl, rfl⟩ := h
        obtain ⟨t₁', hs⟩ := hR.join₀ q i' s₀' s₁' hq
        obtain ⟨t₁, ht⟩ := fwd_exitSt (P := P) hR (show (R.fwd s₀').Into q by simp [hs, Fwd.Into])
        exact ⟨t₁, by rw [ht]; simp [port, hq]⟩
    · cases h
  case jpr c =>
    simp only [bwdA] at h
    split at h
    · rename_i i' s₀' s₁' hq
      split_ifs at h with hc hc0
      · subst hc0
        simp only [Bwd.join.injEq] at h
        obtain ⟨rfl, rfl, rfl⟩ := h
        obtain ⟨t₁', hs₀⟩ := hR.join₀ q i' s₀' s₁' hq
        have hi : (R.fwd s₁').Into q := by
          rcases hR.join₁ q i' s₀' s₁' hq with hs | ⟨t₀, hs⟩ <;> simp [hs, Fwd.Into]
        have hne : s₁' ≠ s₀' := by
          rintro rfl
          rcases hR.join₁ q i' s₁' s₁' hq with hs | ⟨t₀, hs⟩
          · rw [hs] at hs₀; cases hs₀
          · rw [hs] at hs₀
            simp only [Fwd.test.injEq] at hs₀
            exact hR.test_ne _ _ _ _ hs hs₀.2.1
        obtain ⟨t₁, ht⟩ := fwd_exitSt (P := P) hR hi
        exact ⟨t₁, by rw [ht]; simp [port, hq, hne]⟩
    · cases h
  all_goals
    simp only [bwdA] at h
    (repeat' split at h) <;> simp only [reduceCtorEq, Bwd.join.injEq] at h <;>
      obtain ⟨rfl, rfl, rfl⟩ := h <;> rw [fwd_st (by simp only [Loc.idx]; omega)] <;>
      simp only [fwdA] <;> (repeat' split) <;> cases hq : R.fwd q <;>
      simp_all [isInc, isDec, isTest, isDM, isJoin, st, Loc.code, Loc.tag, Loc.idx]

set_option maxHeartbeats 2000000 in
lemma wf_join₁ (t i s₀ s₁ : ℕ) (h : (toTwo P R).bwd t = .join i s₀ s₁) :
    (toTwo P R).fwd s₁ = .inc i t ∨ ∃ t₀, (toTwo P R).fwd s₁ = .test i t₀ t := by
  rcases toTwo_cases (P := P) (R := R) t with ⟨q, l, hl, rfl⟩ | ⟨-, h0⟩
  swap; · rw [h0] at h; cases h
  rw [bwd_st hl] at h
  have hf := fp_le (P := P) (R := R) q
  have hb := bp_le (P := P) (R := R) q
  have h1 := one_lt_fp (R := R) hP q
  have h2 := one_lt_bp (R := R) hP q
  cases l <;> simp only [bwdA, fPos, bPos] at h <;> (repeat' split at h) <;>
    simp only [reduceCtorEq, Bwd.join.injEq] at h <;> obtain ⟨rfl, rfl, rfl⟩ := h <;>
    rw [fwd_st (by simp only [Loc.idx]; omega)] <;> simp only [fwdA] <;>
    ((repeat' split) <;> simp_all [isInc, isDec, isTest, isDM, isJoin, st, Loc.code, Loc.tag,
        Loc.idx, Fwd.Into] <;> omega)

include hR in
/-- The two-counter flowchart of a well-formed flowchart is well-formed. -/
theorem toTwo_wf : (toTwo P R).WF where
  inc := wf_inc hP
  dec := wf_dec hP
  test_ne n i t₀ t₁ h := (wf_test hP hR n i t₀ t₁ h).1
  test₀ n i t₀ t₁ h := (wf_test hP hR n i t₀ t₁ h).2.1
  test₁ n i t₀ t₁ h := (wf_test hP hR n i t₀ t₁ h).2.2
  single := wf_single hP hR
  join₀ := wf_join₀ hP hR
  join₁ := wf_join₁ hP

end wf

section shape

/-- A block's entry runs no step when its state of `R` has none. -/
lemma toTwo_fwd_stop {q : ℕ} (h : R.fwd q = .stop) : (toTwo P R).fwd (q * bsz P) = .stop := by
  rw [← st_entry_mod, fwd_st (by simp [Loc.idx])]
  simp [fwdA, h]

/-- A block's entry has no predecessor when its state of `R` has none. -/
lemma toTwo_bwd_none {q : ℕ} (h : R.bwd q = .none) : (toTwo P R).bwd (q * bsz P) = .none := by
  rw [← st_entry_mod, bwd_st (by simp [Loc.idx])]
  simp [bwdA, h]

/-- The two-counter flowchart reads counters `0` and `1` only. -/
theorem toTwo_uses : (toTwo P R).Uses 2 := by
  intro n
  rcases toTwo_cases (P := P) (R := R) n with ⟨q, l, hl, rfl⟩ | ⟨h0, h1⟩
  · rw [fwd_st hl, bwd_st hl]
    cases l <;> simp only [fwdA, bwdA, fPos, bPos] <;> constructor <;> (repeat' split) <;>
      simp [Fwd.ctr, Bwd.ctr]
  · rw [h0, h1]
    simp [Fwd.ctr, Bwd.ctr]

lemma st_lt {N q : ℕ} {l : Loc} (hq : q < N) (hl : l.idx ≤ pm P) : st P q l < N * bsz P := by
  have := code_lt (P := P) hl
  unfold st
  calc q * bsz P + l.code < q * bsz P + bsz P := by omega
    _ = (q + 1) * bsz P := by ring
    _ ≤ N * bsz P := Nat.mul_le_mul_right _ hq

lemma port_lt {N t q : ℕ} (ht : t < N) : port P R t q < N * bsz P := by
  rcases port_eq (P := P) (R := R) (t := t) (q := q) with h | h | h <;> rw [h] <;>
    exact st_lt ht (by simp [Loc.idx])

lemma exitSt_lt {N s t : ℕ} (hs : s < N) : exitSt P R s t < N * bsz P := by
  unfold exitSt
  split
  · exact st_lt hs (by simp [Loc.idx])
  · exact st_lt hs (by simp [Loc.idx])
  · split_ifs <;> exact st_lt hs (by simp [Loc.idx])
  · exact st_lt hs (by simp [Loc.idx])

set_option maxHeartbeats 2000000 in
/-- Blocks of states below `N` stay below `N * bsz P`. -/
theorem toTwo_closed {N : ℕ} (hN : R.Closed N) : (toTwo P R).Closed (N * bsz P) := by
  intro n hn
  rcases toTwo_cases (P := P) (R := R) n with ⟨q, l, hl, rfl⟩ | ⟨h0, h1⟩
  swap
  · rw [h0, h1]; simp [Fwd.Into, Bwd.From]
  have hq : q < N := by
    by_contra hq
    have : N * bsz P ≤ st P q l := le_trans (Nat.mul_le_mul_right _ (not_lt.mp hq))
      (Nat.le_add_right _ _)
    omega
  have hf := fp_le (P := P) (R := R) q
  have hb := bp_le (P := P) (R := R) q
  obtain ⟨hNf, hNb⟩ := hN q hq
  rw [fwd_st hl, bwd_st hl]
  constructor
  · intro t h
    cases l <;> simp only [fwdA] at h <;> (repeat' split at h) <;>
      simp only [Fwd.Into] at h <;> rcases h with rfl | rfl <;>
      first
      | exact st_lt hq (by simp only [Loc.idx]; omega)
      | (apply port_lt; apply hNf; simp_all [Fwd.Into])
  · intro s h
    cases l <;> simp only [bwdA, fPos, bPos] at h <;> (repeat' split at h) <;>
      simp only [Bwd.From] at h <;> rcases h with rfl | rfl <;>
      first
      | exact st_lt hq (by simp only [Loc.idx]; omega)
      | (apply exitSt_lt; apply hNb; simp_all [Bwd.From])

end shape

end Collatz.CtCycleFiniteness