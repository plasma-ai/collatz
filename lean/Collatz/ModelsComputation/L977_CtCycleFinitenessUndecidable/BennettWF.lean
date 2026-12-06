import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Bennett

/-!
# Bennett's simulation is a well-formed flowchart

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. For a register machine `U` with no edge into its start
state, `bennett U n` is well-formed (`bennett_wf`), reads only its `m U`
counters (`bennett_uses`), and keeps its states below
`nfix U + 6 * (n + 1)` (`bennett_closed`).
-/

namespace Collatz.CtCycleFiniteness

namespace Bennett

variable {U : RProg} {n : ℕ}

lemma exists_ins {q : ℕ} (hq : q < S U) : ∃ ι, U[q]? = some ι :=
  ⟨U[q], List.getElem?_eq_getElem hq⟩

lemma tgt_le (q b : ℕ) : tgt U q b ≤ S U := by
  unfold tgt
  split <;> omega

lemma tgt_pos (hU0 : ∀ ι ∈ U, ¬ ι.Into 0) {q : ℕ} (hq : q < S U) (b : ℕ) : 0 < tgt U q b := by
  have hS : 0 < S U := by omega
  unfold tgt
  split
  · rename_i r q' h
    have hm := List.mem_of_getElem? h
    have : q' ≠ 0 := fun h0 => hU0 _ hm (by simp [RInstr.Into, h0])
    omega
  · rename_i r q₁ q₀ h
    have hm := List.mem_of_getElem? h
    have h1 : q₁ ≠ 0 := fun h0 => hU0 _ hm (by simp [RInstr.Into, h0])
    have h0' : q₀ ≠ 0 := fun h0 => hU0 _ hm (by simp [RInstr.Into, h0])
    split_ifs <;> omega
  · exact hS

lemma reg_lt {q : ℕ} {ι : RInstr} (h : U[q]? = some ι) : ι.reg < k U := by
  have hm := List.mem_of_getElem? h
  have : ι.reg ∈ U.map RInstr.reg := List.mem_map_of_mem hm
  have hle : ∀ l : List ℕ, ∀ x ∈ l, x ≤ l.foldr max 0 := by
    intro l
    induction l with
    | nil => simp
    | cons a l ih =>
      intro x hx
      simp only [List.mem_cons] at hx
      simp only [List.foldr_cons]
      rcases hx with rfl | hx
      · exact le_max_left _ _
      · exact (ih x hx).trans (le_max_right _ _)
  have := hle _ _ this
  unfold k
  omega

lemma isDec_iff {q : ℕ} : isDec U q = true ↔ ∃ r q₁ q₀, U[q]? = some (.dec r q₁ q₀) := by
  unfold isDec
  split <;> simp_all

variable (U n)

lemma K_eq : K U = 2 * S U + 2 := rfl

lemma rC_lt_m : rC U < m U := by unfold rC m; omega
lemma hC_lt_m : hC U < m U := by unfold hC m; omega
lemma tC_lt_m : tC U < m U := by unfold tC m; omega
lemma wC_lt_m : wC U < m U := by unfold wC m; omega
lemma k_lt_m : k U < m U := by unfold m; omega

variable (hU0 : ∀ ι ∈ U, ¬ ι.Into 0)
include hU0

lemma valid_pE {q b : ℕ} (hq : q < S U) (hb : b ≤ 1) :
    Valid U (.pE (tgt U q b) (code q b)) := by
  simp only [Valid, code, K]
  have := tgt_pos hU0 hq b
  have := tgt_le (U := U) q b
  omega

omit hU0 in
lemma isEdge_code {q b : ℕ} (hq : q < S U) (hb : b ≤ 1) (hd : b = 1 → isDec U q = true) :
    IsEdge U (tgt U q b) (code q b) := by
  refine ⟨by simp only [code]; omega, fun h => ?_, ?_⟩
  · have : (2 * q + b) / 2 = q := by omega
    simp only [code, this]
    exact hd (by simp only [code] at h; omega)
  · have h1 : (2 * q + b) / 2 = q := by omega
    have h2 : (2 * q + b) % 2 = b := by omega
    simp only [code, h1, h2]

omit hU0 in
lemma src_code (q b : ℕ) (hb : b ≤ 1) : src (code q b) = if b = 1 then .fw q 4 else .fw q 3 := by
  have h1 : (2 * q + b) / 2 = q := by omega
  have h2 : (2 * q + b) % 2 = b := by omega
  simp only [src, code, h1, h2]

lemma bwd_pE {q b : ℕ} (hq : q < S U) (hb : b ≤ 1) (hd : b = 1 → isDec U q = true) :
    (bennett U n).bwd (fx U (.pE (tgt U q b) (code q b))) =
      .single (fx U (if b = 1 then .fw q 4 else .fw q 3)) := by
  rw [bwd_fx U n (valid_pE U hU0 hq hb)]
  simp only [lbwd, isEdge_code U hq hb hd, ↓reduceIte, src_code q b hb]

omit hU0 in
lemma valid_fw0 {q : ℕ} (hq : q ≤ S U) : Valid U (.fw q 0) :=
  (Nat.lt_or_ge q (S U)).elim (fun h => Or.inl ⟨h, Or.inl (by omega)⟩)
    (fun h => Or.inr ⟨by omega, rfl⟩)

omit hU0 in
lemma valid_fw {q i : ℕ} (hq : q < S U) (hi : i ≤ 3) : Valid U (.fw q i) := by
  simp only [Valid]
  exact Or.inl ⟨hq, Or.inl hi⟩

omit hU0 in
lemma valid_fw4 {q r q₁ q₀ : ℕ} (hq : q < S U) (hι : U[q]? = some (.dec r q₁ q₀)) :
    Valid U (.fw q 4) :=
  Or.inl ⟨hq, Or.inr ⟨rfl, isDec_iff.mpr ⟨_, _, _, hι⟩⟩⟩

omit hU0 in
lemma cvalid_lo {lane i : ℕ} (hl : lane ≤ 2) (hi : i ≤ n) : CValid U n lane i :=
  Or.inl ⟨hl, hi⟩

omit hU0 in
lemma cvalid_hi {lane i : ℕ} (hS : 0 < S U) (hl₁ : 3 ≤ lane) (hl₂ : lane ≤ 4) (hi : i ≤ n) :
    CValid U n lane i :=
  Or.inr ⟨hS, Or.inl ⟨hl₁, hl₂, hi⟩⟩

omit hU0 in
lemma cvalid_top {i : ℕ} (hS : 0 < S U) (hi : i ≤ 1) : CValid U n 5 i :=
  Or.inr ⟨hS, Or.inr ⟨rfl, hi⟩⟩

omit hU0 in
lemma fx_ne_ch {l : Lbl} (hl : Valid U l) (lane i : ℕ) : fx U l ≠ ch U lane i := by
  have := ix_lt_nfix U hl
  simp only [fx, ch, ix]
  omega

omit hU0 in
lemma valid_und {q c : ℕ} (he : IsEdge U q c) : Valid U (und U c) := by
  obtain ⟨h1, h2, -⟩ := he
  unfold und
  split_ifs with h
  · simp only [Valid]; exact ⟨h1, h.2⟩
  · simp only [Valid]; exact h1

omit hU0 in
lemma code_div_mod (c : ℕ) : code (c / 2) (c % 2) = c := by
  simp only [code]; omega

omit hU0 in
lemma bwd_und {q c : ℕ} (hq : 0 < q ∧ q < S U) (he : IsEdge U q c) :
    (bennett U n).bwd (fx U (und U c)) = .single (fx U (.oO q c)) := by
  rw [bwd_fx U n (valid_und U he)]
  obtain ⟨h1, h2, h3⟩ := he
  unfold und
  split_ifs with h
  · have h3' : tgt U (c / 2) 0 = q := by rwa [show c % 2 = 0 by omega] at h3
    have hc : code (c / 2) 0 = c := by simp only [code]; omega
    simp only [lbwd, h3', hq, and_self, ↓reduceIte, hc]
  · have hb : (if isDec U (c / 2) = true then 1 else 0) = c % 2 := by
      by_cases hd : isDec U (c / 2) = true
      · simp only [hd, ↓reduceIte]
        by_contra hne
        exact h ⟨by omega, hd⟩
      · simp only [hd, Bool.false_eq_true, ↓reduceIte]
        by_contra hne
        exact hd (h2 (by omega))
    simp only [lbwd, hb, h3, hq, and_self, ↓reduceIte, code_div_mod]

lemma wf_inc (q i t : ℕ) (h : (bennett U n).fwd q = .inc i t) :
    (bennett U n).bwd t = .single q ∨ ∃ s₀, (bennett U n).bwd t = .join i s₀ q := by
  have hm := five_le_m U
  have hK := two_le_K U
  rcases state_cases U n q with ⟨l, hl, rfl⟩ | ⟨lane, j, hlane, hc, rfl⟩ | ⟨hf, -⟩
  · rw [fwd_fx U n hl] at h
    cases l with
    | fw q i' =>
      rcases i' with _ | _ | _ | _ | _ | i'
      · simp only [lfwd] at h; split at h <;> cases h
      · simp only [lfwd] at h; cases h
      · simp only [lfwd, Fwd.inc.injEq] at h
        obtain ⟨rfl, rfl⟩ := h
        simp only [Valid] at hl
        left
        rw [bwd_fx U n (by simp only [Valid]; omega)]
        rfl
      · simp only [lfwd] at h
        simp only [Valid] at hl
        have hq : q < S U := by omega
        split at h
        · rename_i r q' hι
          simp only [Fwd.inc.injEq] at h
          obtain ⟨rfl, rfl⟩ := h
          left
          rw [bwd_pE U n hU0 hq (by omega) (by omega)]
          rfl
        · cases h
        · cases h
      · simp only [lfwd] at h; split at h <;> cases h
      · simp only [lfwd] at h; cases h
    | uA q =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split at h
      · cases h
      · rename_i r q₁ q₀ hι
        simp only [Fwd.inc.injEq] at h
        obtain ⟨rfl, rfl⟩ := h
        right
        refine ⟨fx U (.uB q), ?_⟩
        rw [bwd_fx U n (by simp only [Valid]; omega)]
        simp only [lbwd, hι]
      · cases h
    | uR q =>
      simp only [lfwd, Fwd.inc.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      simp only [Valid] at hl
      right
      exact ⟨_, by rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl⟩
    | pG2 q j =>
      simp only [lfwd, Fwd.inc.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      right
      exact ⟨_, by rw [bwd_fx U n (by simpa only [Valid] using hl)]; rfl⟩
    | pV q c =>
      simp only [lfwd] at h
      split_ifs at h with hc0
      simp only [Fwd.inc.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      simp only [Valid] at hl
      right
      refine ⟨fx U (.pG q (c - 1)), ?_⟩
      rw [bwd_fx U n (by simp only [Valid]; omega)]
      simp only [lbwd, Nat.sub_add_cancel (Nat.pos_of_ne_zero hc0), show c < K U by omega,
        ↓reduceIte]
    | pZ' q =>
      simp only [lfwd, Fwd.inc.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      simp only [Valid] at hl
      right
      refine ⟨fx U (.pG q (K U - 1)), ?_⟩
      rw [bwd_fx U n (by simp only [Valid]; omega)]
      simp only [lbwd, show ¬ K U - 1 + 1 < K U by omega, ↓reduceIte]
    | oQ2 q =>
      simp only [lfwd, Fwd.inc.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      simp only [Valid] at hl
      right
      refine ⟨fx U (.bk q), ?_⟩
      rw [bwd_fx U n (by simp only [Valid]; omega)]
      simp only [lbwd, ↓reduceIte]
    | oO2 q c =>
      simp only [lfwd, Fwd.inc.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      right
      exact ⟨_, by rw [bwd_fx U n (by simpa only [Valid] using hl)]; rfl⟩
    | rE =>
      simp only [lfwd, Fwd.inc.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      simp only [Valid] at hl
      right
      refine ⟨fx U .iE, ?_⟩
      rw [bwd_fx U n (by simp only [Valid]; omega)]
      simp only [lbwd, ↓reduceIte, hl]
    | _ =>
      simp only [lfwd] at h
      first
        | cases h
        | (split at h <;> cases h)
  · rw [fwd_ch U n hlane hc] at h
    simp only [CValid] at hc
    interval_cases lane
    · simp only [cfwd, Fwd.inc.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      left
      split_ifs with hj
      · rw [bwd_ch U n (lane := 0) (i := j + 1) (by omega) (cvalid_lo U n (by omega) (by omega))]
        simp only [cbwd, Nat.add_sub_cancel, show j + 1 ≠ 0 by omega, ↓reduceIte]
      · rw [bwd_ch U n (lane := 1) (i := n) (by omega) (cvalid_lo U n (by omega) le_rfl)]
        simp only [cbwd, ↓reduceIte, show j = n by omega]
    · simp only [cfwd] at h; cases h
    · simp only [cfwd] at h; cases h
    · simp only [cfwd] at h; cases h
    · simp only [cfwd, Fwd.inc.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      left
      split_ifs with hj
      · subst hj
        rw [bwd_fx U n (by simp only [Valid]; omega)]
        rfl
      · rw [bwd_ch U n (lane := 4) (i := j - 1) (by omega) (cvalid_hi U n (by rcases hc with h | h <;> omega) (by omega) le_rfl (by omega))]
        simp only [cbwd, show j - 1 ≠ n by omega, ↓reduceIte, Nat.sub_add_cancel
          (Nat.pos_of_ne_zero hj)]
    · rcases j with _ | j <;> simp only [cfwd] at h <;> cases h
  · rw [hf] at h; cases h

lemma wf_dec (q i t : ℕ) (h : (bennett U n).fwd q = .dec i t) :
    (bennett U n).bwd t = .single q := by
  have hm := five_le_m U
  have hK := two_le_K U
  rcases state_cases U n q with ⟨l, hl, rfl⟩ | ⟨lane, j, hlane, hc, rfl⟩ | ⟨hf, -⟩
  · rw [fwd_fx U n hl] at h
    cases l with
    | fw q i' =>
      rcases i' with _ | _ | _ | _ | _ | i'
      · simp only [lfwd] at h; split at h <;> cases h
      · simp only [lfwd, Fwd.dec.injEq] at h
        obtain ⟨rfl, rfl⟩ := h
        simp only [Valid] at hl
        rw [bwd_fx U n (by simp only [Valid]; omega)]
        rfl
      · simp only [lfwd] at h; cases h
      · simp only [lfwd] at h; split at h <;> cases h
      · simp only [lfwd] at h
        simp only [Valid] at hl
        have hq : q < S U := by omega
        split at h
        · rename_i r q₁ q₀ hι
          simp only [Fwd.dec.injEq] at h
          obtain ⟨rfl, rfl⟩ := h
          rw [bwd_pE U n hU0 hq (by omega) (fun _ => isDec_iff.mpr ⟨_, _, _, hι⟩)]
          rfl
        · cases h
      · simp only [lfwd] at h; cases h
    | uA q =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split at h
      · rename_i r q' hι
        simp only [Fwd.dec.injEq] at h
        obtain ⟨rfl, rfl⟩ := h
        rw [bwd_fx U n (by simp only [Valid]; omega)]
        simp only [lbwd, hι]
      · cases h
      · cases h
    | uJ q =>
      simp only [lfwd, Fwd.dec.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      rw [bwd_fx U n (by simpa only [Valid] using hl)]
      rfl
    | pG1 q j =>
      simp only [lfwd, Fwd.dec.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      rw [bwd_fx U n (by simpa only [Valid] using hl)]
      rfl
    | pZ q =>
      simp only [lfwd, Fwd.dec.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      rw [bwd_fx U n (by simpa only [Valid] using hl)]
      rfl
    | oQ1 q c =>
      simp only [lfwd, Fwd.dec.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      simp only [Valid] at hl
      split_ifs with hc
      · rw [bwd_fx U n (by simp only [Valid]; omega)]
        simp only [lbwd, show c + 1 ≠ 0 by omega, ↓reduceIte, Nat.add_sub_cancel]
      · rw [bwd_fx U n (by simp only [Valid]; omega)]
        simp only [lbwd, show K U - 1 = c by omega]
    | oO1 q c =>
      simp only [lfwd, Fwd.dec.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      rw [bwd_fx U n (by simpa only [Valid] using hl)]
      rfl
    | _ =>
      simp only [lfwd] at h
      first
        | cases h
        | (split at h <;> cases h)
  · rw [fwd_ch U n hlane hc] at h
    simp only [CValid] at hc
    interval_cases lane
    · simp only [cfwd] at h; cases h
    · simp only [cfwd] at h; cases h
    · simp only [cfwd] at h; cases h
    · simp only [cfwd, Fwd.dec.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      split_ifs with hj
      · rw [bwd_ch U n (lane := 3) (i := j + 1) (by omega) (cvalid_hi U n (by rcases hc with h | h <;> omega) le_rfl (by omega) (by omega))]
        simp only [cbwd, show j + 1 ≠ 0 by omega, ↓reduceIte, Nat.add_sub_cancel]
      · rw [bwd_ch U n (lane := 5) (i := 0) (by omega) (cvalid_top U n (by rcases hc with h | h <;> omega) (by omega))]
        simp only [cbwd, show n = j by omega]
    · simp only [cfwd] at h; cases h
    · rcases j with _ | j <;> simp only [cfwd] at h <;> cases h
  · rw [hf] at h; cases h

/-- The well-formedness conditions of a test edge, gathered. -/
lemma wf_test (q i t₀ t₁ : ℕ) (h : (bennett U n).fwd q = .test i t₀ t₁) :
    t₀ ≠ t₁ ∧ ((bennett U n).bwd t₀ = .single q ∨ ∃ s₁, (bennett U n).bwd t₀ = .join i q s₁) ∧
      ((bennett U n).bwd t₁ = .single q ∨ ∃ s₀, (bennett U n).bwd t₁ = .join i s₀ q) := by
  have hm := five_le_m U
  have hK := two_le_K U
  have hne : ∀ {a b : Lbl}, a ≠ b → fx U a ≠ fx U b := fun hab h =>
    hab (Lbl.ix_injective (by simpa [fx, ix] using h))
  rcases state_cases U n q with ⟨l, hl, rfl⟩ | ⟨lane, j, hlane, hc, rfl⟩ | ⟨hf, -⟩
  · rw [fwd_fx U n hl] at h
    cases l with
    | fw q i' =>
      rcases i' with _ | _ | _ | _ | _ | i'
      · simp only [lfwd] at h
        simp only [Valid] at hl
        split at h
        · simp only [Fwd.test.injEq] at h
          obtain ⟨rfl, rfl, rfl⟩ := h
          refine ⟨hne (by simp), Or.inr ⟨fx U (.uR q), ?_⟩, Or.inl ?_⟩
          · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
          · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
        · cases h
      · simp only [lfwd] at h; cases h
      · simp only [lfwd] at h; cases h
      · simp only [lfwd] at h
        simp only [Valid] at hl
        have hq : q < S U := by omega
        split at h
        · cases h
        · rename_i r q₁ q₀ hι
          simp only [Fwd.test.injEq] at h
          obtain ⟨rfl, rfl, rfl⟩ := h
          refine ⟨hne (by simp), Or.inl ?_, Or.inl ?_⟩
          · rw [bwd_pE U n hU0 hq (by omega) (by omega)]; rfl
          · rw [bwd_fx U n (valid_fw4 U hq hι)]
            rfl
        · cases h
      · simp only [lfwd] at h; split at h <;> cases h
      · simp only [lfwd] at h; cases h
    | bk q =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split_ifs at h with hq0
      · simp only [Fwd.test.injEq] at h
        obtain ⟨rfl, rfl, rfl⟩ := h
        subst hq0
        refine ⟨hne (by simp), Or.inl ?_, Or.inl ?_⟩
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
      · simp only [Fwd.test.injEq] at h
        obtain ⟨rfl, rfl, rfl⟩ := h
        refine ⟨hne (by simp), Or.inr ⟨fx U (.oQ2 q), ?_⟩, Or.inl ?_⟩
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
    | uB q =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split at h
      · rename_i r q₁ q₀ hι
        simp only [Fwd.test.injEq] at h
        obtain ⟨rfl, rfl, rfl⟩ := h
        refine ⟨hne (by simp), Or.inr ⟨fx U (.uA q), ?_⟩, Or.inl ?_⟩
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; simp only [lbwd, hι]
        · rw [bwd_fx U n (by simpa only [Valid] using hl)]; rfl
      · cases h
    | pE q j =>
      simp only [lfwd, Fwd.test.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      refine ⟨hne (by simp), Or.inr ⟨fx U (.pG2 q j), ?_⟩, Or.inl ?_⟩
      · rw [bwd_fx U n (by simpa only [Valid] using hl)]; rfl
      · rw [bwd_fx U n (by simpa only [Valid] using hl)]; rfl
    | pG q j =>
      simp only [lfwd, Fwd.test.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      simp only [Valid] at hl
      refine ⟨hne (by simp), Or.inr ⟨if j + 1 < K U then fx U (.pV q (j + 1)) else fx U (.pZ' q),
        ?_⟩, Or.inl ?_⟩
      · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
      · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
    | pV q c =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split_ifs at h with hc0
      · simp only [Fwd.test.injEq] at h
        obtain ⟨rfl, rfl, rfl⟩ := h
        subst hc0
        refine ⟨hne (by simp), Or.inl ?_, Or.inl ?_⟩
        · rw [bwd_fx U n (valid_fw0 U (by omega))]
          simp only [lbwd, show q ≠ 0 by omega, ↓reduceIte]
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
    | oQ q c =>
      simp only [lfwd, Fwd.test.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      refine ⟨hne (by simp), Or.inr ⟨fx U (.oO2 q c), ?_⟩, Or.inl ?_⟩
      · rw [bwd_fx U n (by simpa only [Valid] using hl)]; rfl
      · rw [bwd_fx U n (by simpa only [Valid] using hl)]; rfl
    | oO q c =>
      simp only [lfwd, Fwd.test.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      simp only [Valid] at hl
      split_ifs with he
      · refine ⟨?_, Or.inl (bwd_und U n ⟨hl.1, hl.2.1⟩ he), Or.inl ?_⟩
        · unfold und; split_ifs <;> exact hne (by simp)
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
      · refine ⟨hne (by simp), Or.inl ?_, Or.inl ?_⟩
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; simp only [lbwd, he, ↓reduceIte]
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
    | iT i =>
      simp only [lfwd, Fwd.test.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      simp only [Valid] at hl
      split_ifs with hi
      · refine ⟨hne (by simp), Or.inl ?_, Or.inl ?_⟩
        · rw [bwd_fx U n (by simp only [Valid]; omega)]
          simp only [lbwd, show i + 1 ≠ 0 by omega, ↓reduceIte, Nat.add_sub_cancel]
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
      · refine ⟨(fx_ne_ch U (by simp only [Valid]; omega) 0 0).symm, Or.inl ?_, Or.inl ?_⟩
        · rw [bwd_ch U n (lane := 0) (i := 0) (by omega) (cvalid_lo U n (by omega) (by omega))]
          simp only [cbwd, ↓reduceIte, show m U - 1 = i by omega]
        · rw [bwd_fx U n (by simp only [Valid]; omega)]; rfl
    | iE =>
      simp only [lfwd, Fwd.test.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      refine ⟨hne (by simp), ?_, Or.inl ?_⟩
      · rw [bwd_fx U n (valid_fw0 U (Nat.zero_le _))]
        simp only [lbwd, ↓reduceIte]
        split_ifs
        · exact Or.inr ⟨_, rfl⟩
        · exact Or.inl rfl
      · rw [bwd_fx U n (by simp only [Valid])]; rfl
    | rT i =>
      simp only [lfwd, Fwd.test.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      simp only [Valid] at hl
      split_ifs with hi
      · refine ⟨hne (by simp), Or.inl ?_, Or.inl ?_⟩
        · rw [bwd_fx U n (by simp only [Valid]; omega)]
          simp only [lbwd, show i + 1 ≠ 2 by omega, ↓reduceIte, Nat.add_sub_cancel]
        · rw [bwd_fx U n (by simp only [Valid]; omega)]
          simp only [lbwd, show i ≠ 1 by omega, ↓reduceIte]
      · refine ⟨(fx_ne_ch U (by simp only [Valid]; omega) 3 0).symm, Or.inl ?_, Or.inl ?_⟩
        · rw [bwd_ch U n (lane := 3) (i := 0) (by omega) (cvalid_hi U n hl.1 le_rfl (by omega) (by omega))]
          simp only [cbwd, ↓reduceIte, show m U - 2 = i by omega]
        · rw [bwd_fx U n (by simp only [Valid]; omega)]
          simp only [lbwd, show i ≠ 1 by omega, ↓reduceIte]
    | _ =>
      simp only [lfwd] at h
      first
        | cases h
        | (split at h <;> cases h)
  · rw [fwd_ch U n hlane hc] at h
    simp only [CValid] at hc
    interval_cases lane
    · simp only [cfwd] at h; cases h
    · simp only [cfwd, Fwd.test.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      refine ⟨?_, Or.inl ?_, Or.inl ?_⟩
      · split_ifs
        · exact (fx_ne_ch U (by simp only [Valid]) 2 j).symm
        · intro h; simp only [ch, ix] at h; omega
      · rw [bwd_ch U n (lane := 2) (i := j) (by omega) (cvalid_lo U n (by omega) (by omega))]; rfl
      · split_ifs with hj
        · rw [bwd_fx U n (by simp only [Valid])]; subst hj; rfl
        · rw [bwd_ch U n (lane := 1) (i := j - 1) (by omega) (cvalid_lo U n (by omega) (by omega))]
          simp only [cbwd, show j - 1 ≠ n by omega, ↓reduceIte, Nat.sub_add_cancel
            (Nat.pos_of_ne_zero hj)]
    · simp only [cfwd] at h; cases h
    · simp only [cfwd] at h; cases h
    · simp only [cfwd] at h; cases h
    · rcases j with _ | j
      · simp only [cfwd, Fwd.test.injEq] at h
        obtain ⟨rfl, rfl, rfl⟩ := h
        refine ⟨fun h => by simp only [ch, ix] at h; omega, Or.inl ?_, Or.inl ?_⟩
        · rw [bwd_ch U n (lane := 4) (i := n) (by omega) (cvalid_hi U n (by rcases hc with h | h <;> omega) (by omega) (by omega) le_rfl)]
          simp only [cbwd, ↓reduceIte]
        · rw [bwd_ch U n (lane := 5) (i := 1) (by omega) (cvalid_top U n (by rcases hc with h | h <;> omega) le_rfl)]; rfl
      · simp only [cfwd] at h; cases h
  · rw [hf] at h; cases h

omit hU0 in
lemma und_code {q b : ℕ} (hb : b ≤ 1) :
    und U (code q b) = if b = 0 ∧ isDec U q = true then .uB q else .uA q := by
  have h1 : (2 * q + b) / 2 = q := by omega
  have h2 : (2 * q + b) % 2 = b := by omega
  simp only [und, code, h1, h2]

omit hU0 in
lemma wf_single (t s : ℕ) (h : (bennett U n).bwd t = .single s) : ((bennett U n).fwd s).Into t := by
  have hm := five_le_m U
  have hK := two_le_K U
  rcases state_cases U n t with ⟨l, hl, rfl⟩ | ⟨lane, j, hlane, hc, rfl⟩ | ⟨-, hb⟩
  · rw [bwd_fx U n hl] at h
    cases l with
    | fw q i' =>
      rcases i' with _ | i'
      · by_cases hq0 : q = 0
        · subst hq0
          by_cases hS : 0 < S U
          · simp only [lbwd, hS, ↓reduceIte] at h; cases h
          · simp only [lbwd, hS, ↓reduceIte, Bwd.single.injEq] at h
            subst h
            rw [fwd_fx U n (by simp only [Valid])]
            simp [lfwd, Fwd.Into]
        · simp only [lbwd, hq0, ↓reduceIte, Bwd.single.injEq] at h
          subst h
          have hqS : q ≤ S U := by
            rcases hl with h | h
            · exact h.1.le
            · exact h.1.le
          rw [fwd_fx U n (l := .pV q 0) (by simp only [Valid]; omega)]
          simp [lfwd, Fwd.Into]
      · simp only [lbwd, Bwd.single.injEq] at h
        subst h
        obtain ⟨hq, hi⟩ : q < S U ∧ (i' + 1 ≤ 3 ∨ (i' + 1 = 4 ∧ isDec U q = true)) := by
          rcases hl with h | h
          · exact h
          · omega
        rcases i' with _ | _ | _ | _ | i'
        · rw [fwd_fx U n (valid_fw U hq (by omega))]; simp [lfwd, hq, Fwd.Into]
        · rw [fwd_fx U n (valid_fw U hq (by omega))]; simp [lfwd, Fwd.Into]
        · rw [fwd_fx U n (valid_fw U hq (by omega))]; simp [lfwd, Fwd.Into]
        · rw [fwd_fx U n (valid_fw U hq (by omega))]
          obtain ⟨r, q₁, q₀, hι⟩ := isDec_iff.mp (by rcases hi with h | h <;> [omega; exact h.2])
          simp [lfwd, hι, Fwd.Into]
        · omega
    | uA q =>
      simp only [Valid] at hl
      by_cases hd : isDec U q = true
      · simp only [lbwd, hd, ↓reduceIte] at h
        split_ifs at h with hc
        simp only [Bwd.single.injEq] at h
        subst h
        rw [fwd_fx U n (l := .oO (tgt U q 1) (code q 1))
          (by simp only [Valid]; refine ⟨hc.1, hc.2, ?_⟩; simp only [code, K]; omega)]
        simp only [lfwd, isEdge_code U hl (b := 1) le_rfl (fun _ => hd), ↓reduceIte, Fwd.Into,
          und_code U (q := q) (b := 1) le_rfl]
        simp
      · simp only [lbwd, hd, Bool.false_eq_true, ↓reduceIte] at h
        split_ifs at h with hc
        simp only [Bwd.single.injEq] at h
        subst h
        rw [fwd_fx U n (l := .oO (tgt U q 0) (code q 0))
          (by simp only [Valid]; refine ⟨hc.1, hc.2, ?_⟩; simp only [code, K]; omega)]
        simp only [lfwd, isEdge_code U hl (b := 0) (by omega) (by omega), ↓reduceIte, Fwd.Into,
          und_code U (q := q) (b := 0) (by omega)]
        simp [hd]
    | uB q =>
      simp only [lbwd] at h
      simp only [Valid] at hl
      split_ifs at h with hc
      simp only [Bwd.single.injEq] at h
      subst h
      rw [fwd_fx U n (by simp only [Valid]; refine ⟨hc.1, hc.2, ?_⟩; simp only [code, K]; omega)]
      simp only [lfwd, isEdge_code U hl.1 (b := 0) (by omega) (by omega), ↓reduceIte, Fwd.Into]
      left
      rw [und_code U (q := q) (b := 0) (by omega)]
      simp [hl.2]
    | uBX q =>
      simp only [lbwd, Bwd.single.injEq] at h
      subst h
      simp only [Valid] at hl
      obtain ⟨r, q₁, q₀, hι⟩ := isDec_iff.mp hl.2
      rw [fwd_fx U n (by simp only [Valid]; exact hl)]
      simp [lfwd, hι, Fwd.Into]
    | uJ q =>
      simp only [lbwd] at h
      simp only [Valid] at hl
      split at h
      · cases h
      · simp only [Bwd.single.injEq] at h
        subst h
        rw [fwd_fx U n (by simp only [Valid]; exact hl)]
        obtain ⟨ι, hι⟩ := exists_ins hl
        cases ι with
        | inc r q' => simp [lfwd, hι, Fwd.Into]
        | dec r q₁ q₀ => rename_i hne; exact absurd hι (hne r q₁ q₀)
    | uR q =>
      simp only [lbwd, Bwd.single.injEq] at h
      subst h
      rw [fwd_fx U n (by simpa only [Valid] using hl)]
      simp [lfwd, Fwd.Into]
    | pE q j =>
      simp only [lbwd] at h
      split_ifs at h with he
      simp only [Bwd.single.injEq] at h
      subst h
      obtain ⟨h1, h2, h3⟩ := he
      unfold src
      split_ifs with hj
      · obtain ⟨r, q₁, q₀, hι⟩ := isDec_iff.mp (h2 hj)
        rw [fwd_fx U n (valid_fw4 U h1 hι)]
        rw [hj] at h3
        simp only [lfwd, hι, Fwd.Into, h3, code, show 2 * (j / 2) + 1 = j by omega]
      · have hj0 : j % 2 = 0 := by omega
        rw [hj0] at h3
        rw [fwd_fx U n (valid_fw U h1 (by omega))]
        obtain ⟨ι, hι⟩ := exists_ins h1
        cases ι <;> simp [lfwd, hι, Fwd.Into, h3, code, show 2 * (j / 2) = j by omega]
    | pV q c => simp only [lbwd] at h; cases h
    | bk q => simp only [lbwd] at h; cases h
    | pG q j => simp only [lbwd] at h; cases h
    | oO q c => simp only [lbwd] at h; cases h
    | oQ q c =>
      simp only [lbwd] at h
      split_ifs at h with hc0
      simp only [Bwd.single.injEq] at h
      subst h
      simp only [Valid] at hl
      rw [fwd_fx U n (by simp only [Valid]; omega)]
      simp [lfwd, Fwd.Into, Nat.sub_add_cancel (Nat.pos_of_ne_zero hc0), hl.2.2]
    | oQ2 q =>
      simp only [lbwd, Bwd.single.injEq] at h
      subst h
      simp only [Valid] at hl
      rw [fwd_fx U n (l := .oQ1 q (K U - 1)) (by simp only [Valid]; omega)]
      simp [lfwd, Fwd.Into, show ¬ K U - 1 + 1 < K U by omega]
    | oX q =>
      simp only [lbwd, Bwd.single.injEq] at h
      subst h
      simp only [Valid] at hl
      rw [fwd_fx U n (l := .bk q) (by simp only [Valid]; omega)]
      simp [lfwd, Fwd.Into, show q ≠ 0 by omega]
    | oY q c =>
      simp only [lbwd] at h
      split_ifs at h with he
      simp only [Bwd.single.injEq] at h
      subst h
      rw [fwd_fx U n (by simpa only [Valid] using hl)]
      simp [lfwd, Fwd.Into, he]
    | iT i =>
      simp only [lbwd] at h
      split_ifs at h with hi
      simp only [Bwd.single.injEq] at h
      subst h
      simp only [Valid] at hl
      rw [fwd_fx U n (by simp only [Valid]; omega)]
      simp [lfwd, Fwd.Into, Nat.sub_add_cancel (Nat.pos_of_ne_zero hi), hl]
    | iE =>
      simp only [lbwd, Bwd.single.injEq] at h
      subst h
      rw [fwd_ch U n (by omega) (cvalid_lo U n (by omega) (Nat.zero_le _))]
      simp [cfwd, Fwd.Into]
    | rT i =>
      simp only [lbwd] at h
      simp only [Valid] at hl
      split_ifs at h with hi
      · simp only [Bwd.single.injEq] at h
        subst h hi
        rw [fwd_fx U n (by simp only [Valid]; exact hl.1)]
        simp [lfwd, Fwd.Into]
      · simp only [Bwd.single.injEq] at h
        subst h
        rw [fwd_fx U n (by simp only [Valid]; omega)]
        simp [lfwd, Fwd.Into, show i - 1 + 3 ≤ m U by omega, show i - 1 + 1 = i by omega]
    | rX i =>
      simp only [lbwd] at h
      simp only [Valid] at hl
      split_ifs at h with hi
      · simp only [Bwd.single.injEq] at h
        subst h hi
        rw [fwd_fx U n (by simp only [Valid]; exact hl.1)]
        simp [lfwd, Fwd.Into]
      · simp only [Bwd.single.injEq] at h
        subst h
        rw [fwd_fx U n (by simp only [Valid]; omega)]
        simp [lfwd, Fwd.Into]
    | rE =>
      simp only [lbwd, Bwd.single.injEq] at h
      subst h
      simp only [Valid] at hl
      rw [fwd_ch U n (by omega) (cvalid_hi U n hl (by omega) (by omega) (Nat.zero_le _))]
      simp [cfwd, Fwd.Into]
    | _ =>
      simp only [lbwd, Bwd.single.injEq] at h
      subst h
      simp only [Valid] at hl
      rw [fwd_fx U n ?_]
      · simp [lfwd, Fwd.Into]
      · simp only [Valid] <;> omega
  · rw [bwd_ch U n hlane hc] at h
    have hS : 3 ≤ lane → 0 < S U := fun h3 => by simp only [CValid] at hc; omega
    simp only [CValid] at hc
    interval_cases lane
    · simp only [cbwd] at h
      split_ifs at h with hj
      · simp only [Bwd.single.injEq] at h
        subst h hj
        rw [fwd_fx U n (by simp only [Valid]; omega)]
        simp [lfwd, Fwd.Into, show m U - 1 + 1 = m U by omega]
      · simp only [Bwd.single.injEq] at h
        subst h
        rw [fwd_ch U n (lane := 0) (i := j - 1) (by omega) (cvalid_lo U n (by omega) (by omega))]
        simp [cfwd, Fwd.Into, show j - 1 < n by omega, Nat.sub_add_cancel (Nat.pos_of_ne_zero hj)]
    · simp only [cbwd] at h
      split_ifs at h with hj
      · simp only [Bwd.single.injEq] at h
        subst h j
        rw [fwd_ch U n (lane := 0) (i := n) (by omega) (cvalid_lo U n (by omega) le_rfl)]
        simp [cfwd, Fwd.Into]
      · simp only [Bwd.single.injEq] at h
        subst h
        rw [fwd_ch U n (lane := 1) (i := j + 1) (by omega) (cvalid_lo U n (by omega) (by omega))]
        simp [cfwd, Fwd.Into]
    · simp only [cbwd, Bwd.single.injEq] at h
      subst h
      rw [fwd_ch U n (lane := 1) (i := j) (by omega) (cvalid_lo U n (by omega) (by omega))]
      simp [cfwd, Fwd.Into]
    · simp only [cbwd] at h
      split_ifs at h with hj
      · simp only [Bwd.single.injEq] at h
        subst h hj
        rw [fwd_fx U n (by simp only [Valid]; exact ⟨hS (by omega), by omega, by omega⟩)]
        simp [lfwd, Fwd.Into, show ¬ m U - 2 + 3 ≤ m U by omega]
      · simp only [Bwd.single.injEq] at h
        subst h
        rw [fwd_ch U n (lane := 3) (i := j - 1) (by omega)
          (cvalid_hi U n (hS (by omega)) le_rfl (by omega) (by omega))]
        simp [cfwd, Fwd.Into, show j - 1 < n by omega, Nat.sub_add_cancel (Nat.pos_of_ne_zero hj)]
    · simp only [cbwd] at h
      split_ifs at h with hj
      · simp only [Bwd.single.injEq] at h
        subst h j
        rw [fwd_ch U n (lane := 5) (i := 0) (by omega) (cvalid_top U n (hS (by omega)) (by omega))]
        simp [cfwd, Fwd.Into]
      · simp only [Bwd.single.injEq] at h
        subst h
        rw [fwd_ch U n (lane := 4) (i := j + 1) (by omega)
          (cvalid_hi U n (hS (by omega)) (by omega) le_rfl (by omega))]
        simp [cfwd, Fwd.Into]
    · rcases j with _ | j
      · simp only [cbwd, Bwd.single.injEq] at h
        subst h
        rw [fwd_ch U n (lane := 3) (i := n) (by omega)
          (cvalid_hi U n (hS (by omega)) le_rfl (by omega) le_rfl)]
        simp [cfwd, Fwd.Into]
      · simp only [cbwd, Bwd.single.injEq] at h
        subst h
        have hj : j = 0 := by omega
        subst hj
        rw [fwd_ch U n (lane := 5) (i := 0) (by omega) (cvalid_top U n (hS (by omega)) (by omega))]
        simp [cfwd, Fwd.Into]
  · rw [hb] at h; cases h

omit hU0 in
lemma wf_join (t i s₀ s₁ : ℕ) (h : (bennett U n).bwd t = .join i s₀ s₁) :
    (∃ t₁, (bennett U n).fwd s₀ = .test i t t₁) ∧
      ((bennett U n).fwd s₁ = .inc i t ∨ ∃ t₀, (bennett U n).fwd s₁ = .test i t₀ t) := by
  have hm := five_le_m U
  have hK := two_le_K U
  rcases state_cases U n t with ⟨l, hl, rfl⟩ | ⟨lane, j, hlane, hc, rfl⟩ | ⟨-, hb⟩
  · rw [bwd_fx U n hl] at h
    cases l with
    | fw q i' =>
      rcases i' with _ | i'
      · simp only [lbwd] at h
        split_ifs at h with hq0 hS
        · simp only [Bwd.join.injEq] at h
          obtain ⟨rfl, rfl, rfl⟩ := h
          subst hq0
          rw [fwd_fx U n (by simp only [Valid]), fwd_fx U n (by simp only [Valid]; exact hS)]
          exact ⟨⟨_, rfl⟩, Or.inl rfl⟩
      · simp only [lbwd] at h; cases h
    | bk q =>
      simp only [lbwd, Bwd.join.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      simp only [Valid] at hl
      rw [fwd_fx U n (valid_fw U hl (by omega)), fwd_fx U n (by simp only [Valid]; exact hl)]
      exact ⟨⟨fx U (.fw q 1), by simp [lfwd, hl]⟩, Or.inl rfl⟩
    | uJ q =>
      simp only [lbwd] at h
      simp only [Valid] at hl
      split at h
      · rename_i r q₁ q₀ hι
        simp only [Bwd.join.injEq] at h
        obtain ⟨rfl, rfl, rfl⟩ := h
        have hd : isDec U q = true := isDec_iff.mpr ⟨_, _, _, hι⟩
        rw [fwd_fx U n (by simp only [Valid]; exact ⟨hl, hd⟩),
          fwd_fx U n (by simp only [Valid]; exact hl)]
        exact ⟨⟨fx U (.uBX q), by simp [lfwd, hι]⟩, Or.inl (by simp [lfwd, hι])⟩
      · cases h
    | pG q j =>
      simp only [lbwd, Bwd.join.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      rw [fwd_fx U n (by simpa only [Valid] using hl), fwd_fx U n (by simpa only [Valid] using hl)]
      exact ⟨⟨_, rfl⟩, Or.inl rfl⟩
    | pV q c =>
      simp only [lbwd, Bwd.join.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      simp only [Valid] at hl
      rw [fwd_fx U n (by simp only [Valid]; exact hl)]
      refine ⟨⟨_, rfl⟩, Or.inl ?_⟩
      split_ifs with hc
      · rw [fwd_fx U n (l := .pV q (c + 1)) (by simp only [Valid]; omega)]
        simp [lfwd]
      · rw [fwd_fx U n (l := .pZ' q) (by simp only [Valid]; omega)]
        simp [lfwd, show K U - 1 = c by omega]
    | oQ q c =>
      simp only [lbwd] at h
      simp only [Valid] at hl
      split_ifs at h with hc0
      simp only [Bwd.join.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      subst hc0
      rw [fwd_fx U n (l := .bk q) (by simp only [Valid]; omega),
        fwd_fx U n (l := .oQ2 q) (by simp only [Valid]; omega)]
      exact ⟨⟨fx U (.oX q), by simp [lfwd, show q ≠ 0 by omega]⟩, Or.inl rfl⟩
    | oO q c =>
      simp only [lbwd, Bwd.join.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      rw [fwd_fx U n (by simpa only [Valid] using hl), fwd_fx U n (by simpa only [Valid] using hl)]
      exact ⟨⟨_, rfl⟩, Or.inl rfl⟩
    | _ =>
      simp only [lbwd] at h
      first
        | cases h
        | (split at h <;> cases h)
        | split_ifs at h
  · rw [bwd_ch U n hlane hc] at h
    interval_cases lane <;> rcases j with _ | j <;> simp only [cbwd] at h <;>
      first
        | cases h
        | split_ifs at h
  · rw [hb] at h; cases h

/-- `bennett U n` is a well-formed flowchart. -/
theorem bennett_wf : (bennett U n).WF where
  inc := wf_inc U n hU0
  dec := wf_dec U n hU0
  test_ne q i t₀ t₁ h := (wf_test U n hU0 q i t₀ t₁ h).1
  test₀ q i t₀ t₁ h := (wf_test U n hU0 q i t₀ t₁ h).2.1
  test₁ q i t₀ t₁ h := (wf_test U n hU0 q i t₀ t₁ h).2.2
  single := wf_single U n
  join₀ t i s₀ s₁ h := (wf_join U n t i s₀ s₁ h).1
  join₁ t i s₀ s₁ h := (wf_join U n t i s₀ s₁ h).2

omit hU0 in
lemma lfwd_ctr {l : Lbl} (hl : Valid U l) : (lfwd U l).ctr < m U := by
  have hm := five_le_m U
  have hr : ∀ {q : ℕ} {ι : RInstr}, U[q]? = some ι → ι.reg < m U := fun h =>
    (reg_lt h).trans (k_lt_m U)
  have h4 : rC U < m U ∧ tC U < m U ∧ hC U < m U ∧ wC U < m U :=
    ⟨rC_lt_m U, tC_lt_m U, hC_lt_m U, wC_lt_m U⟩
  cases l with
  | fw q i =>
    rcases i with _ | _ | _ | _ | _ | i
    · simp only [lfwd]; split_ifs <;> simp only [Fwd.ctr] <;> omega
    · simp only [lfwd, Fwd.ctr]; omega
    · simp only [lfwd, Fwd.ctr]; omega
    · simp only [lfwd]
      split
      · rename_i r q' hι; simpa [Fwd.ctr, RInstr.reg] using hr hι
      · rename_i r q₁ q₀ hι; simpa [Fwd.ctr, RInstr.reg] using hr hι
      · simp only [Fwd.ctr]; omega
    · simp only [lfwd]
      split
      · rename_i r q₁ q₀ hι; simpa [Fwd.ctr, RInstr.reg] using hr hι
      · simp only [Fwd.ctr]; omega
    · simp only [lfwd, Fwd.ctr]; omega
  | uA q =>
    simp only [lfwd]
    split
    · rename_i r q' hι; simpa [Fwd.ctr, RInstr.reg] using hr hι
    · rename_i r q₁ q₀ hι; simpa [Fwd.ctr, RInstr.reg] using hr hι
    · simp only [Fwd.ctr]; omega
  | uB q =>
    simp only [lfwd]
    split
    · rename_i r q₁ q₀ hι; simpa [Fwd.ctr, RInstr.reg] using hr hι
    · simp only [Fwd.ctr]; omega
  | bk q => simp only [lfwd]; split_ifs <;> simp only [Fwd.ctr] <;> omega
  | iT i => simp only [Valid] at hl; simp only [lfwd, Fwd.ctr]; omega
  | rT i => simp only [Valid] at hl; simp only [lfwd, Fwd.ctr]; omega
  | pV q c => simp only [lfwd]; split_ifs <;> simp only [Fwd.ctr] <;> omega
  | _ => simp only [lfwd, Fwd.ctr] ; omega

omit hU0 in
lemma lbwd_ctr (l : Lbl) : (lbwd U l).ctr < m U := by
  have hm := five_le_m U
  have h4 : rC U < m U ∧ tC U < m U ∧ hC U < m U ∧ wC U < m U :=
    ⟨rC_lt_m U, tC_lt_m U, hC_lt_m U, wC_lt_m U⟩
  cases l with
  | fw q i =>
    rcases i with _ | i
    · simp only [lbwd]; split_ifs <;> simp only [Bwd.ctr] <;> omega
    · simp only [lbwd, Bwd.ctr]; omega
  | uJ q =>
    simp only [lbwd]
    split
    · rename_i r q₁ q₀ hι
      simpa [Bwd.ctr, RInstr.reg] using (reg_lt hι).trans (k_lt_m U)
    · simp only [Bwd.ctr]; omega
  | uA q => simp only [lbwd]; split_ifs <;> simp only [Bwd.ctr] <;> omega
  | uB q => simp only [lbwd]; split_ifs <;> simp only [Bwd.ctr] <;> omega
  | pE q j => simp only [lbwd]; split_ifs <;> simp only [Bwd.ctr] <;> omega
  | oQ q c => simp only [lbwd]; split_ifs <;> simp only [Bwd.ctr] <;> omega
  | oY q c => simp only [lbwd]; split_ifs <;> simp only [Bwd.ctr] <;> omega
  | iT i => simp only [lbwd]; split_ifs <;> simp only [Bwd.ctr] <;> omega
  | rT i => simp only [lbwd]; split_ifs <;> simp only [Bwd.ctr] <;> omega
  | rX i => simp only [lbwd]; split_ifs <;> simp only [Bwd.ctr] <;> omega
  | _ => simp only [lbwd, Bwd.ctr] ; omega

omit hU0 in
/-- `bennett U n` reads only its `m U` counters. -/
theorem bennett_uses : (bennett U n).Uses (m U) := by
  have hm := five_le_m U
  intro q
  rcases state_cases U n q with ⟨l, hl, rfl⟩ | ⟨lane, j, hlane, hc, rfl⟩ | ⟨hf, hb⟩
  · rw [fwd_fx U n hl, bwd_fx U n hl]
    exact ⟨lfwd_ctr U hl, lbwd_ctr U l⟩
  · rw [fwd_ch U n hlane hc, bwd_ch U n hlane hc]
    interval_cases lane <;> rcases j with _ | j <;>
      simp only [cfwd, cbwd] <;> (try split_ifs) <;> simp only [Fwd.ctr, Bwd.ctr] <;> omega
  · rw [hf, hb]; simp only [Fwd.ctr, Bwd.ctr]; omega

omit hU0 in
lemma lt_of_active {q : ℕ} (h : (bennett U n).fwd q ≠ .stop ∨ (bennett U n).bwd q ≠ .none) :
    q < nfix U + 6 * (n + 2) := by
  rcases state_cases U n q with ⟨l, hl, rfl⟩ | ⟨lane, j, hlane, hc, rfl⟩ | ⟨hf, hb⟩
  · have := ix_lt_nfix U hl
    simp only [fx, ix]
    omega
  · simp only [CValid] at hc
    simp only [ch, ix]
    omega
  · rw [hf, hb] at h; simp at h

/-- The states of `bennett U n` stay below `nfix U + 6 * (n + 2)`. -/
theorem bennett_closed : (bennett U n).Closed (nfix U + 6 * (n + 2)) := by
  have hW := bennett_wf U n hU0
  intro q _
  refine ⟨fun t ht => lt_of_active U n (Or.inr ?_), fun s hs => lt_of_active U n (Or.inl ?_)⟩
  · cases hq : (bennett U n).fwd q with
    | inc i t' =>
      rw [hq] at ht; simp only [Fwd.Into] at ht; subst ht
      rcases hW.inc q i t' hq with h | ⟨s₀, h⟩ <;> rw [h] <;> simp
    | dec i t' =>
      rw [hq] at ht; simp only [Fwd.Into] at ht; subst ht
      rw [hW.dec q i t' hq]; simp
    | test i t₀ t₁ =>
      rw [hq] at ht; simp only [Fwd.Into] at ht
      rcases ht with rfl | rfl
      · rcases hW.test₀ q i _ t₁ hq with h | ⟨s₁, h⟩ <;> rw [h] <;> simp
      · rcases hW.test₁ q i t₀ _ hq with h | ⟨s₀, h⟩ <;> rw [h] <;> simp
    | stop => rw [hq] at ht; simp [Fwd.Into] at ht
  · cases hq : (bennett U n).bwd q with
    | none => rw [hq] at hs; simp [Bwd.From] at hs
    | single s' =>
      rw [hq] at hs; simp only [Bwd.From] at hs; subst hs
      intro h
      have := hW.single q s' hq
      rw [h] at this
      simp [Fwd.Into] at this
    | join i s₀ s₁ =>
      rw [hq] at hs; simp only [Bwd.From] at hs
      rcases hs with rfl | rfl
      · obtain ⟨t₁, h⟩ := hW.join₀ q i _ s₁ hq
        rw [h]; simp
      · rcases hW.join₁ q i s₀ _ hq with h | ⟨t₀, h⟩ <;> rw [h] <;> simp

omit hU0 in
lemma valid_init : Valid U (.iT 0) := by
  simp only [Valid]; have := five_le_m U; omega

omit hU0 in
lemma valid_succ : Valid U (.fw (S U) 0) := valid_fw0 U le_rfl

omit hU0 in
/-- `INIT` has no predecessor. -/
theorem bennett_bwd_init : (bennett U n).bwd (fx U (.iT 0)) = .none := by
  rw [bwd_fx U n (valid_init U)]; rfl

omit hU0 in
/-- `SUCCESS` has no forward step. -/
theorem bennett_fwd_succ : (bennett U n).fwd (fx U (.fw (S U) 0)) = .stop := by
  rw [fwd_fx U n (valid_succ U)]; simp [lfwd]

omit hU0 in
theorem init_lt : fx U (.iT 0) < nfix U + 6 * (n + 2) := by
  have := ix_lt_nfix U (valid_init U); simp only [fx, ix]; omega

omit hU0 in
theorem succ_lt : fx U (.fw (S U) 0) < nfix U + 6 * (n + 2) := by
  have := ix_lt_nfix U (valid_succ U); simp only [fx, ix]; omega

end Bennett

end Collatz.CtCycleFiniteness
