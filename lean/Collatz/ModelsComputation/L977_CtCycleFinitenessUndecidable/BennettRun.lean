import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.BennettRank

/-!
# The rounds of Bennett's simulation

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. From a clean start with budget `b` (the forward hub of
`U`'s start state, register `0` holding `n + 1`, budget `b`, every other counter
below `m U` zero) a round of `bennett U n` reaches `SUCCESS` when `U` halts
within `b` steps, and otherwise the clean start with budget `b + 1`
(`round`). With the ranks of `BennettRank.lean` this gives Kari and Ollinger's
two properties: `bennett U n` is mortal both ways when `U` halts on `n + 1`
(`bennett_mortal`), `INIT`'s clean configuration runs forever when it does not
(`bennett_immortal`), and `INIT` reaches `SUCCESS` exactly when `U` halts
(`bennett_reach_of_halts`, `bennett_halts_of_reach`).
-/

namespace Collatz.CtCycleFiniteness

namespace Bennett

variable {U : RProg} {n : ℕ}

variable (U n) in
/-- `c` reaches `d` in some number of forward steps. -/
def Reach (c d : FConf) : Prop := ∃ j, iter (bennett U n).F j c = some d

lemma Reach.refl (c : FConf) : Reach U n c c := ⟨0, rfl⟩

lemma Reach.trans {c d e : FConf} (h₁ : Reach U n c d) (h₂ : Reach U n d e) : Reach U n c e := by
  obtain ⟨i, hi⟩ := h₁
  obtain ⟨j, hj⟩ := h₂
  exact ⟨i + j, by rw [iter_add, hi]; exact hj⟩

lemma Reach.step {c d e : FConf} (h : (bennett U n).F c = some d) (h₂ : Reach U n d e) :
    Reach U n c e := by
  obtain ⟨j, hj⟩ := h₂
  exact ⟨j + 1, by rw [iter_succ', h]; exact hj⟩

lemma Reach.of_eq {c d e : FConf} (h : Reach U n c d) (he : d = e) : Reach U n c e := he ▸ h

/-- Two counter updates commute when the counters differ. -/
lemma upd_comm {v : ℕ → ℕ} {i j : ℕ} (h : i ≠ j) (a b : ℕ) :
    Function.update (Function.update v i a) j b = Function.update (Function.update v j b) i a :=
  Function.update_comm h a b v

lemma Reach.of_fun {c : FConf} {q : ℕ} {f g : ℕ → ℕ} (h : Reach U n c (q, f))
    (he : ∀ i, f i = g i) : Reach U n c (q, g) :=
  h.of_eq (by rw [funext he])

/-- The loop moving `h` into `w` in a push. -/
lemma loop_G {q j : ℕ} (hq : 0 < q ∧ q ≤ S U) (hj : j < K U) (v : ℕ → ℕ) :
    Reach U n (fx U (.pG q j), v)
      (fx U (.pV q j), Function.update (Function.update v (hC U) 0) (wC U) (v (wC U) + v (hC U))) := by
  induction hh : v (hC U) generalizing v with
  | zero =>
    refine Reach.step (d := (fx U (.pV q j), v)) ?_ ((Reach.refl _).of_fun ?_)
    · simp only [Flow.F, fwd_fx _ _ (show Valid U (.pG q j) from ⟨hq.1, hq.2, hj⟩), lfwd]; simp [hh]
    · (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
          (try subst_vars) <;> omega)
  | succ h ih =>
    have h1 : (bennett U n).F (fx U (.pG q j), v) = some (fx U (.pG1 q j), v) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.pG q j) from ⟨hq.1, hq.2, hj⟩), lfwd]; simp [hh]
    have h2 : (bennett U n).F (fx U (.pG1 q j), v) =
        some (fx U (.pG2 q j), Function.update v (hC U) h) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.pG1 q j) from ⟨hq.1, hq.2, hj⟩),
          lfwd]; simp [hh]
    have h3 : (bennett U n).F (fx U (.pG2 q j), Function.update v (hC U) h) =
        some (fx U (.pG q j), Function.update (Function.update v (hC U) h) (wC U)
          (v (wC U) + 1)) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.pG2 q j) from ⟨hq.1, hq.2, hj⟩), lfwd]
      simp [hC, wC]
    refine Reach.step h1 (Reach.step h2 (Reach.step h3 ((ih _ ?_).of_fun ?_)))
    · simp [hC, wC]
    · (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
          (try subst_vars) <;> omega)

/-- The reversed division in a push: from position `c` with `h` and `w`, the
push ends at the forward hub with `h + c + K w` and `w = 0`. -/
lemma loop_V {q : ℕ} (hq : 0 < q ∧ q ≤ S U) (w : ℕ) : ∀ (c : ℕ) (v : ℕ → ℕ), c < K U →
    v (wC U) = w → Reach U n (fx U (.pV q c), v)
      (fx U (.fw q 0), Function.update (Function.update v (hC U) (v (hC U) + c + K U * w))
        (wC U) 0) := by
  have hK := two_le_K U
  induction w with
  | zero =>
    intro c
    induction c with
    | zero =>
      intro v hc hw
      refine Reach.step (d := (fx U (.fw q 0), v)) ?_ ((Reach.refl _).of_fun ?_)
      · simp only [Flow.F, fwd_fx _ _ (show Valid U (.pV q 0) from ⟨hq.1, hq.2, by omega⟩),
            lfwd]; simp [hw]
      · (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
            (try subst_vars) <;> omega)
    | succ c ih =>
      intro v hc hw
      have h1 : (bennett U n).F (fx U (.pV q (c + 1)), v) =
          some (fx U (.pV q c), Function.update v (hC U) (v (hC U) + 1)) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.pV q (c + 1)) from ⟨hq.1, hq.2, hc⟩),
            lfwd]; simp
      refine Reach.step h1 ((ih _ (by omega) ?_).of_fun ?_)
      · simp [hC, wC] at hw ⊢; exact hw
      · (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
            (try subst_vars) <;> omega)
  | succ w ihw =>
    intro c
    induction c with
    | zero =>
      intro v hc hw
      have h1 : (bennett U n).F (fx U (.pV q 0), v) = some (fx U (.pZ q), v) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.pV q 0) from ⟨hq.1, hq.2, by omega⟩),
            lfwd]; simp [hw]
      have h2 : (bennett U n).F (fx U (.pZ q), v) =
          some (fx U (.pZ' q), Function.update v (wC U) w) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.pZ q) from ⟨hq.1, hq.2⟩), lfwd]; simp [hw]
      have h3 : (bennett U n).F (fx U (.pZ' q), Function.update v (wC U) w) =
          some (fx U (.pV q (K U - 1)), Function.update (Function.update v (wC U) w) (hC U)
            (v (hC U) + 1)) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.pZ' q) from ⟨hq.1, hq.2⟩), lfwd]
        simp [hC, wC]
      refine Reach.step h1 (Reach.step h2 (Reach.step h3 ((ihw _ _ (by omega) ?_).of_fun ?_)))
      · simp [hC, wC]
      · intro i
        simp only [Function.update_apply, hC, wC] at *
        have : K U * (w + 1) = K U * w + K U := by ring
        split_ifs <;> (try subst_vars) <;> omega
    | succ c ih =>
      intro v hc hw
      have h1 : (bennett U n).F (fx U (.pV q (c + 1)), v) =
          some (fx U (.pV q c), Function.update v (hC U) (v (hC U) + 1)) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.pV q (c + 1)) from ⟨hq.1, hq.2, hc⟩),
            lfwd]; simp
      refine Reach.step h1 ((ih _ (by omega) ?_).of_fun ?_)
      · simp [hC, wC] at hw ⊢; exact hw
      · (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
            (try subst_vars) <;> omega)

/-- A push: from the entry for code `j` with `w = 0`, the forward hub of `q`
with `j + K h` in the history. -/
lemma push {q j : ℕ} (hq : 0 < q ∧ q ≤ S U) (hj : j < K U) (v : ℕ → ℕ) (hw : v (wC U) = 0) :
    Reach U n (fx U (.pE q j), v)
      (fx U (.fw q 0), Function.update v (hC U) (j + K U * v (hC U))) := by
  have h1 : (bennett U n).F (fx U (.pE q j), v) = some (fx U (.pG q j), v) := by
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.pE q j) from ⟨hq.1, hq.2, hj⟩), lfwd]; simp [hw]
  refine Reach.step h1 ((loop_G hq hj v).trans ((loop_V hq (v (hC U)) j _ hj ?_).of_fun ?_))
  · simp only [hC, wC] at hw ⊢; simp [hw]
  · (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
        (try subst_vars) <;> omega)

/-- The division of `h` by `K` in a pop. -/
lemma loop_Q {q : ℕ} (hq : 0 < q ∧ q < S U) (h : ℕ) : ∀ (c : ℕ) (v : ℕ → ℕ), c < K U →
    v (hC U) = h → Reach U n (fx U (.oQ q c), v)
      (fx U (.oO q ((c + h) % K U)), Function.update (Function.update v (hC U) 0) (wC U)
        (v (wC U) + (c + h) / K U)) := by
  have hK := two_le_K U
  induction h with
  | zero =>
    intro c v hc hh
    rw [Nat.add_zero, Nat.mod_eq_of_lt hc, Nat.div_eq_of_lt hc]
    refine Reach.step (d := (fx U (.oO q c), v)) ?_ ((Reach.refl _).of_fun ?_)
    · simp only [Flow.F, fwd_fx _ _ (show Valid U (.oQ q c) from ⟨hq.1, hq.2, hc⟩), lfwd]; simp [hh]
    · (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
          (try subst_vars) <;> omega)
  | succ h ih =>
    intro c v hc hh
    have h1 : (bennett U n).F (fx U (.oQ q c), v) = some (fx U (.oQ1 q c), v) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.oQ q c) from ⟨hq.1, hq.2, hc⟩), lfwd]; simp [hh]
    by_cases hc1 : c + 1 < K U
    · have h2 : (bennett U n).F (fx U (.oQ1 q c), v) =
          some (fx U (.oQ q (c + 1)), Function.update v (hC U) h) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.oQ1 q c) from ⟨hq.1, hq.2, hc⟩),
            lfwd]; simp [hh, hc1]
      rw [show c + (h + 1) = c + 1 + h by omega]
      refine Reach.step h1 (Reach.step h2 ((ih _ _ hc1 (by simp)).of_fun ?_))
      (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
          (try subst_vars) <;> omega)
    · have hcK : c + 1 = K U := by omega
      have h2 : (bennett U n).F (fx U (.oQ1 q c), v) =
          some (fx U (.oQ2 q), Function.update v (hC U) h) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.oQ1 q c) from ⟨hq.1, hq.2, hc⟩),
            lfwd]; simp [hh, hc1]
      have h3 : (bennett U n).F (fx U (.oQ2 q), Function.update v (hC U) h) =
          some (fx U (.oQ q 0), Function.update (Function.update v (hC U) h) (wC U)
            (v (wC U) + 1)) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.oQ2 q) from ⟨hq.1, hq.2⟩),
            lfwd]; simp [hC, wC]
      have e1 : (c + (h + 1)) % K U = (0 + h) % K U := by
        rw [show c + (h + 1) = h + K U * 1 by omega, Nat.add_mul_mod_self_left, Nat.zero_add]
      have e2 : (c + (h + 1)) / K U = (0 + h) / K U + 1 := by
        rw [show c + (h + 1) = h + K U * 1 by omega, Nat.add_mul_div_left _ _ (by omega),
          Nat.zero_add]
      rw [e1, e2]
      refine Reach.step h1 (Reach.step h2 (Reach.step h3
        ((ih _ _ (by omega) (by simp [hC, wC])).of_fun ?_)))
      (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
          (try subst_vars) <;> omega)

/-- The loop moving `w` back into `h` in a pop, ending at the dispatch on the
remainder `c`. -/
lemma loop_O {q c : ℕ} (hq : 0 < q ∧ q < S U) (hc : c < K U) (w : ℕ) : ∀ (v : ℕ → ℕ),
    v (wC U) = w → Reach U n (fx U (.oO q c), v)
      (if IsEdge U q c then fx U (und U c) else fx U (.oY q c),
        Function.update (Function.update v (hC U) (v (hC U) + w)) (wC U) 0) := by
  induction w with
  | zero =>
    intro v hw
    refine Reach.step (d := (if IsEdge U q c then fx U (und U c) else fx U (.oY q c), v)) ?_
      ((Reach.refl _).of_fun ?_)
    · simp only [Flow.F, fwd_fx _ _ (show Valid U (.oO q c) from ⟨hq.1, hq.2, hc⟩), lfwd]; simp [hw]
    · (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
          (try subst_vars) <;> omega)
  | succ w ih =>
    intro v hw
    have h1 : (bennett U n).F (fx U (.oO q c), v) = some (fx U (.oO1 q c), v) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.oO q c) from ⟨hq.1, hq.2, hc⟩), lfwd]; simp [hw]
    have h2 : (bennett U n).F (fx U (.oO1 q c), v) =
        some (fx U (.oO2 q c), Function.update v (wC U) w) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.oO1 q c) from ⟨hq.1, hq.2, hc⟩),
          lfwd]; simp [hw]
    have h3 : (bennett U n).F (fx U (.oO2 q c), Function.update v (wC U) w) =
        some (fx U (.oO q c), Function.update (Function.update v (wC U) w) (hC U)
          (v (hC U) + 1)) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.oO2 q c) from ⟨hq.1, hq.2, hc⟩),
          lfwd]; simp [hC, wC]
    refine Reach.step h1 (Reach.step h2 (Reach.step h3 ((ih _ (by simp [hC, wC])).of_fun ?_)))
    (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
        (try subst_vars) <;> omega)

/-- A pop: from the backward hub of `q` with `w = 0`, the dispatch on
`h mod K` with `h / K` left in the history. -/
lemma pop {q : ℕ} (hq : 0 < q ∧ q < S U) (v : ℕ → ℕ) (hw : v (wC U) = 0) :
    Reach U n (fx U (.bk q), v)
      (if IsEdge U q (v (hC U) % K U) then fx U (und U (v (hC U) % K U))
        else fx U (.oY q (v (hC U) % K U)),
        Function.update v (hC U) (v (hC U) / K U)) := by
  have hK := two_le_K U
  have h1 : (bennett U n).F (fx U (.bk q), v) = some (fx U (.oQ q 0), v) := by
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.bk q) from hq.2),
        lfwd]; simp [hw, show q ≠ 0 by omega]
  have hQ := loop_Q (n := n) hq (v (hC U)) 0 v (by omega) rfl
  rw [Nat.zero_add] at hQ
  refine Reach.step h1 (hQ.trans ((loop_O hq (Nat.mod_lt _ (by omega)) (v (hC U) / K U) _
    (by simp only [hC, wC] at hw ⊢; simp [hw])).of_fun ?_))
  (intro i <;> (simp only [Function.update_apply, hC, wC, tC, rC] at *) <;> split_ifs <;>
      (try subst_vars) <;> omega)

variable (U) in
/-- `U`'s instruction at `q` on registers `v`: the branch taken and the new
registers. -/
def uop (q : ℕ) (v : ℕ → ℕ) : ℕ × (ℕ → ℕ) :=
  match U[q]? with
  | some (.inc r _) => (0, Function.update v r (v r + 1))
  | some (.dec r _ _) => if 0 < v r then (1, Function.update v r (v r - 1)) else (0, v)
  | none => (0, v)

variable (U) in
/-- The counters after one forward round step out of `q`. -/
def dstep (q : ℕ) (v : ℕ → ℕ) : ℕ → ℕ :=
  Function.update (Function.update (Function.update (uop U q v).2 (rC U) (v (rC U) - 1)) (tC U)
    (v (tC U) + 1)) (hC U) (code q (uop U q v).1 + K U * v (hC U))

lemma uop_fst_le (q : ℕ) (v : ℕ → ℕ) : (uop U q v).1 ≤ 1 := by
  unfold uop; split <;> (try split_ifs) <;> simp

lemma uop_dec (q : ℕ) (v : ℕ → ℕ) (h : (uop U q v).1 = 1) : isDec U q = true := by
  unfold uop at h
  split at h
  · simp at h
  · rename_i r q₁ q₀ hι; exact isDec_iff.mpr ⟨_, _, _, hι⟩
  · simp at h

/-- `uop` changes at most one register, below `k U`. -/
lemma uop_snd (q : ℕ) (v : ℕ → ℕ) (j : ℕ) (hj : k U ≤ j) : (uop U q v).2 j = v j := by
  unfold uop
  split
  · rename_i r q' hι
    have := reg_lt hι; simp only [RInstr.reg] at this
    simp [show j ≠ r by omega]
  · rename_i r q₁ q₀ hι
    have := reg_lt hι; simp only [RInstr.reg] at this
    split_ifs <;> simp [show j ≠ r by omega]
  · rfl

variable (hU0 : ∀ ι ∈ U, ¬ ι.Into 0)
include hU0

/-- One forward step of a round: from the forward hub of `q` with budget left,
the forward hub of the target with the edge pushed. -/
lemma fwd_D {q : ℕ} (hq : q < S U) (v : ℕ → ℕ) (hr : 0 < v (rC U)) (hw : v (wC U) = 0) :
    Reach U n (fx U (.fw q 0), v) (fx U (.fw (tgt U q (uop U q v).1) 0), dstep U q v) := by
  have hm := five_le_m U
  have hK := two_le_K U
  have h1 : (bennett U n).F (fx U (.fw q 0), v) = some (fx U (.fw q 1), v) := by
    simp only [Flow.F, fwd_fx _ _ (valid_fw0 U hq.le), lfwd]; simp [hq, show v (rC U) ≠ 0 by omega]
  have h2 : (bennett U n).F (fx U (.fw q 1), v) =
      some (fx U (.fw q 2), Function.update v (rC U) (v (rC U) - 1)) := by
    simp only [Flow.F, fwd_fx _ _ (valid_fw U hq (i := 1) (by omega)), lfwd]; simp [hr]
  set v2 := Function.update v (rC U) (v (rC U) - 1) with hv2
  have h3 : (bennett U n).F (fx U (.fw q 2), v2) =
      some (fx U (.fw q 3), Function.update v2 (tC U) (v2 (tC U) + 1)) := by
    simp only [Flow.F, fwd_fx _ _ (valid_fw U hq (i := 2) (by omega)), lfwd]
  set v3 := Function.update v2 (tC U) (v2 (tC U) + 1) with hv3
  refine Reach.step h1 (Reach.step h2 (Reach.step h3 ?_))
  obtain ⟨ι, hι⟩ := exists_ins hq
  have hreg := reg_lt hι
  have hp := fun b (hb : b ≤ 1) => valid_pE U hU0 hq (b := b) hb
  cases ι with
  | inc r q' =>
    simp only [RInstr.reg] at hreg
    have h4 : (bennett U n).F (fx U (.fw q 3), v3) =
        some (fx U (.pE (tgt U q 0) (code q 0)), Function.update v3 r (v3 r + 1)) := by
      simp only [Flow.F, fwd_fx _ _ (valid_fw U hq (i := 3) le_rfl), lfwd]; simp [hι]
    have hu : (uop U q v).1 = 0 := by simp [uop, hι]
    rw [hu]
    refine Reach.step h4 ((push ⟨tgt_pos hU0 hq 0, tgt_le q 0⟩ (by simp only [code, K]; omega) _
      ?_).of_fun ?_)
    · simp only [hv3, hv2, wC, tC, rC] at hw ⊢; simp [Function.update_apply, hw]; omega
    · intro i
      simp only [dstep, uop, hι, hv3, hv2, Function.update_apply, hC, wC, tC, rC] at *
      split_ifs <;> (try subst_vars) <;> omega
  | dec r q₁ q₀ =>
    simp only [RInstr.reg] at hreg
    by_cases hz : v r = 0
    · have hv3r : v3 r = 0 := by
        simp only [hv3, hv2, Function.update_apply, tC, rC]; split_ifs <;> omega
      have h4 : (bennett U n).F (fx U (.fw q 3), v3) =
          some (fx U (.pE (tgt U q 0) (code q 0)), v3) := by
        simp only [Flow.F, fwd_fx _ _ (valid_fw U hq (i := 3) le_rfl), lfwd]; simp [hι, hv3r]
      have hu : (uop U q v).1 = 0 := by simp [uop, hι, hz]
      rw [hu]
      refine Reach.step h4 ((push ⟨tgt_pos hU0 hq 0, tgt_le q 0⟩ (by simp only [code, K]; omega) _
        ?_).of_fun ?_)
      · simp only [hv3, hv2, wC, tC, rC] at hw ⊢; simp [hw]
      · intro i
        simp only [dstep, uop, hι, hz, hv3, hv2, Function.update_apply, hC, wC, tC, rC,
          lt_irrefl, ↓reduceIte] at *
        split_ifs <;> (try subst_vars) <;> omega
    · have hv3r : v3 r = v r := by
        simp only [hv3, hv2, Function.update_apply, tC, rC]; split_ifs <;> omega
      have h4 : (bennett U n).F (fx U (.fw q 3), v3) = some (fx U (.fw q 4), v3) := by
        simp only [Flow.F, fwd_fx _ _ (valid_fw U hq (i := 3) le_rfl), lfwd]; simp [hι, hv3r, hz]
      have h5 : (bennett U n).F (fx U (.fw q 4), v3) =
          some (fx U (.pE (tgt U q 1) (code q 1)), Function.update v3 r (v3 r - 1)) := by
        simp only [Flow.F, fwd_fx _ _ (valid_fw4 U hq hι),
            lfwd]; simp [hι, hv3r, Nat.pos_of_ne_zero hz]
      have hu : (uop U q v).1 = 1 := by simp [uop, hι, Nat.pos_of_ne_zero hz]
      rw [hu]
      refine Reach.step h4 (Reach.step h5 ((push ⟨tgt_pos hU0 hq 1, tgt_le q 1⟩
        (by simp only [code, K]; omega) _ ?_).of_fun ?_))
      · simp only [hv3, hv2, wC, tC, rC] at hw ⊢; simp [Function.update_apply, hw]; omega
      · intro i
        simp only [dstep, uop, hι, Nat.pos_of_ne_zero hz, hv3, hv2, Function.update_apply,
          hC, wC, tC, rC, ↓reduceIte] at *
        split_ifs <;> (try subst_vars) <;> omega

omit hU0 in
/-- The end of an undo: return the step and the unit of budget. -/
lemma undo_tail {q : ℕ} (hq : q < S U) (X : ℕ → ℕ) (hX : 0 < X (tC U)) :
    Reach U n (fx U (.uJ q), X)
      (fx U (.bk q), Function.update (Function.update X (tC U) (X (tC U) - 1)) (rC U)
        (X (rC U) + 1)) := by
  have hJ : (bennett U n).F (fx U (.uJ q), X) =
      some (fx U (.uR q), Function.update X (tC U) (X (tC U) - 1)) := by
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.uJ q) from hq), lfwd]; simp [hX]
  have hR : (bennett U n).F (fx U (.uR q), Function.update X (tC U) (X (tC U) - 1)) =
      some (fx U (.bk q), Function.update (Function.update X (tC U) (X (tC U) - 1)) (rC U)
        (X (rC U) + 1)) := by
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.uR q) from hq), lfwd]
    simp [tC, rC]
  exact Reach.step hJ (Reach.step hR (Reach.refl _))

omit hU0 in
/-- The backward step undoing `fwd_D`: from the backward hub of the target,
the backward hub of `q` with the counters `fwd_D` started from. -/
lemma bwd_D {q : ℕ} (hq : q < S U) (v : ℕ → ℕ) (hr : 0 < v (rC U)) (hw : v (wC U) = 0)
    (ht : 0 < tgt U q (uop U q v).1 ∧ tgt U q (uop U q v).1 < S U) :
    Reach U n (fx U (.bk (tgt U q (uop U q v).1)), dstep U q v) (fx U (.bk q), v) := by
  have hm := five_le_m U
  have hK := two_le_K U
  have hb1 : (uop U q v).1 ≤ 1 := uop_fst_le q v
  have hcK : code q (uop U q v).1 < K U := by simp only [code, K]; omega
  have hsnd : ∀ j, k U ≤ j → (uop U q v).2 j = v j := uop_snd q v
  have hDw : dstep U q v (wC U) = 0 := by
    have := hsnd (wC U) (by unfold wC; omega)
    simp only [dstep, Function.update_apply, hC, wC, tC, rC] at this hw ⊢
    simp [this, hw]
  have hDh : dstep U q v (hC U) = code q (uop U q v).1 + K U * v (hC U) := by simp [dstep]
  have hmod : dstep U q v (hC U) % K U = code q (uop U q v).1 := by
    rw [hDh, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hcK]
  have hdiv : dstep U q v (hC U) / K U = v (hC U) := by
    rw [hDh, Nat.add_mul_div_left _ _ (by omega), Nat.div_eq_of_lt hcK, Nat.zero_add]
  have he : IsEdge U (tgt U q (uop U q v).1) (code q (uop U q v).1) :=
    isEdge_code U hq hb1 (uop_dec q v)
  have hP := pop (n := n) ht (dstep U q v) hDw
  rw [hmod, hdiv] at hP
  simp only [he, ↓reduceIte, und_code U hb1] at hP
  refine hP.trans ?_
  obtain ⟨ι, hι⟩ := exists_ins hq
  have hreg := reg_lt hι
  cases ι with
  | inc r q' =>
    simp only [RInstr.reg] at hreg
    have hu : uop U q v = (0, Function.update v r (v r + 1)) := by simp [uop, hι]
    have hd : isDec U q = false := by simp [isDec, hι]
    simp only [hu, hd, Bool.false_eq_true, and_false, ↓reduceIte]
    set W := Function.update (dstep U q v) (hC U) (v (hC U)) with hW
    have hWr : W r = v r + 1 := by
      simp [hW, dstep, hu, hC, tC, rC, show r ≠ k U by omega,
        show r ≠ k U + 1 by omega, show r ≠ k U + 3 by omega]
    have hA : (bennett U n).F (fx U (.uA q), W) =
        some (fx U (.uJ q), Function.update W r (v r)) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.uA q) from hq), lfwd]; simp [hι, hWr]
    refine Reach.step hA ((undo_tail hq _ ?_).of_fun ?_)
    · simp [hW, dstep, hC, tC, show k U + 1 ≠ r by omega]
    · intro i
      simp only [hW, dstep, hu, Function.update_apply, hC, wC, tC, rC] at *
      split_ifs <;> (try subst_vars) <;> omega
  | dec r q₁ q₀ =>
    simp only [RInstr.reg] at hreg
    have hd : isDec U q = true := by simp [isDec, hι]
    by_cases hz : v r = 0
    · have hu : uop U q v = (0, v) := by simp [uop, hι, hz]
      simp only [hu, hd, and_self, ↓reduceIte]
      set W := Function.update (dstep U q v) (hC U) (v (hC U)) with hW
      have hWr : W r = 0 := by
        simp [hW, dstep, hu, hC, tC, rC, show r ≠ k U by omega,
          show r ≠ k U + 1 by omega, show r ≠ k U + 3 by omega, hz]
      have hB : (bennett U n).F (fx U (.uB q), W) = some (fx U (.uJ q), W) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.uB q) from ⟨hq, hd⟩), lfwd]; simp [hι, hWr]
      refine Reach.step hB ((undo_tail hq _ ?_).of_fun ?_)
      · simp [hW, dstep, hC, tC]
      · intro i
        simp only [hW, dstep, hu, Function.update_apply, hC, wC, tC, rC] at *
        split_ifs <;> (try subst_vars) <;> omega
    · have hu : uop U q v = (1, Function.update v r (v r - 1)) := by
        simp [uop, hι, Nat.pos_of_ne_zero hz]
      simp only [hu, show (1 : ℕ) ≠ 0 by omega, false_and, ↓reduceIte]
      set W := Function.update (dstep U q v) (hC U) (v (hC U)) with hW
      have hWr : W r = v r - 1 := by
        simp [hW, dstep, hu, hC, tC, rC, show r ≠ k U by omega,
          show r ≠ k U + 1 by omega, show r ≠ k U + 3 by omega]
      have hA : (bennett U n).F (fx U (.uA q), W) =
          some (fx U (.uJ q), Function.update W r (v r)) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.uA q) from hq), lfwd]
        simp only [hι, hWr, Option.some.injEq, Prod.mk.injEq, true_and]
        congr 1; omega
      refine Reach.step hA ((undo_tail hq _ ?_).of_fun ?_)
      · simp [hW, dstep, hC, tC, show k U + 1 ≠ r by omega]
      · intro i
        simp only [hW, dstep, hu, Function.update_apply, hC, wC, tC, rC] at *
        split_ifs <;> (try subst_vars) <;> omega

omit hU0 in
lemma stops_of_F {c : FConf} (h : (bennett U n).F c = none) : Stops (bennett U n).F c :=
  ⟨1, by rw [iter_one]; exact h⟩

omit hU0 in
lemma Reach.stops {c d : FConf} (h : Reach U n c d) (hd : Stops (bennett U n).F d) :
    Stops (bennett U n).F c := by
  obtain ⟨j, hj⟩ := h
  exact stops_of_iter _ hj hd

omit hU0 in
/-- The restart tests from counter `i` on pass on zero counters. -/
lemma rT_pass {i : ℕ} (hS : 0 < S U) (hi : 2 ≤ i) (him : i + 2 ≤ m U) (v : ℕ → ℕ)
    (h0 : ∀ j, i ≤ j → j + 2 ≤ m U → v j = 0) : Reach U n (fx U (.rT i), v) (ch U 3 0, v) := by
  induction hd : m U - 2 - i generalizing i with
  | zero =>
    refine Reach.step ?_ (Reach.refl _)
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.rT i) from ⟨hS, hi, him⟩), lfwd]
    simp [h0 i le_rfl him, show ¬ i + 3 ≤ m U by omega]
  | succ d ih =>
    refine Reach.step ?_ (ih (i := i + 1) (by omega) (by omega)
      (fun j h1 h2 => h0 j (by omega) h2) (by omega))
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.rT i) from ⟨hS, hi, him⟩), lfwd]
    simp [h0 i le_rfl him, show i + 3 ≤ m U by omega]

omit hU0 in
/-- The restart tests from counter `i` on stop at a positive counter. -/
lemma rT_fail {i : ℕ} (hS : 0 < S U) (hi : 2 ≤ i) (him : i + 2 ≤ m U) (v : ℕ → ℕ)
    (h : ∃ j, i ≤ j ∧ j + 2 ≤ m U ∧ v j ≠ 0) : Stops (bennett U n).F (fx U (.rT i), v) := by
  induction hd : m U - 2 - i generalizing i with
  | zero =>
    obtain ⟨j, h1, h2, h3⟩ := h
    have hji : j = i := by omega
    subst hji
    have h1 : (bennett U n).F (fx U (.rT j), v) = some (fx U (.rX j), v) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.rT j) from ⟨hS, hi, him⟩), lfwd]; simp [h3]
    refine (Reach.step h1 (Reach.refl _)).stops (stops_of_F ?_)
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.rX j) from ⟨hS, by omega, him⟩), lfwd]
  | succ d ih =>
    by_cases hz : v i = 0
    · have h1 : (bennett U n).F (fx U (.rT i), v) = some (fx U (.rT (i + 1)), v) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.rT i) from ⟨hS, hi, him⟩),
            lfwd]; simp [hz, show i + 3 ≤ m U by omega]
      obtain ⟨j, h1', h2, h3⟩ := h
      have hj : i + 1 ≤ j := by
        rcases Nat.eq_or_lt_of_le h1' with rfl | h
        · exact absurd hz h3
        · exact h
      exact (Reach.step h1 (Reach.refl _)).stops
        (ih (i := i + 1) (by omega) (by omega) ⟨j, hj, h2, h3⟩ (by omega))
    · have h1 : (bennett U n).F (fx U (.rT i), v) = some (fx U (.rX i), v) := by
        simp only [Flow.F, fwd_fx _ _ (show Valid U (.rT i) from ⟨hS, hi, him⟩), lfwd]; simp [hz]
      refine (Reach.step h1 (Reach.refl _)).stops (stops_of_F ?_)
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.rX i) from ⟨hS, by omega, him⟩), lfwd]

omit hU0 in
/-- The decrements of the restart check pass when register `0` is large
enough. -/
lemma d_pass {i : ℕ} (hS : 0 < S U) (hi : i ≤ n) (v : ℕ → ℕ) (hle : n + 1 - i ≤ v 0) :
    Reach U n (ch U 3 i, v) (ch U 5 0, Function.update v 0 (v 0 - (n + 1 - i))) := by
  have hc : ∀ j, j ≤ n → CValid U n 3 j := fun j hj => cvalid_hi U n hS (by omega) (by omega) hj
  induction hd : n - i generalizing i v with
  | zero =>
    have hin : i = n := by omega
    subst i
    refine Reach.step (d := (ch U 5 0, Function.update v 0 (v 0 - 1))) ?_
      ((Reach.refl _).of_fun ?_)
    · simp only [Flow.F, fwd_ch U n (by omega) (hc n le_rfl), cfwd]; simp; omega
    · intro j; simp only [Function.update_apply]; split_ifs <;> omega
  | succ d ih =>
    refine Reach.step ?_ ((ih (i := i + 1) (by omega) (Function.update v 0 (v 0 - 1))
      (by simp; omega) (by omega)).of_fun ?_)
    · simp only [Flow.F, fwd_ch U n (by omega) (hc i hi), cfwd]
      simp [show i < n by omega]; omega
    · intro j; simp only [Function.update_apply]; split_ifs <;> omega

omit hU0 in
/-- The decrements of the restart check stop when register `0` is too small. -/
lemma d_fail {i : ℕ} (hS : 0 < S U) (hi : i ≤ n) (v : ℕ → ℕ) (hlt : v 0 < n + 1 - i) :
    Stops (bennett U n).F (ch U 3 i, v) := by
  have hc : ∀ j, j ≤ n → CValid U n 3 j := fun j hj => cvalid_hi U n hS (by omega) (by omega) hj
  induction hd : n - i generalizing i v with
  | zero =>
    apply stops_of_F
    simp only [Flow.F, fwd_ch U n (by omega) (hc i hi), cfwd]; simp; omega
  | succ d ih =>
    by_cases hz : v 0 = 0
    · apply stops_of_F
      simp only [Flow.F, fwd_ch U n (by omega) (hc i hi), cfwd]; simp [hz]
    · refine (Reach.step ?_ (Reach.refl _)).stops (ih (i := i + 1) (by omega)
        (Function.update v 0 (v 0 - 1)) (by simp; omega) (by omega))
      simp only [Flow.F, fwd_ch U n (by omega) (hc i hi), cfwd]
      simp [show i < n by omega]; omega

omit hU0 in
/-- The increments of the restart check, from chain state `i`. -/
lemma e_run {i : ℕ} (hS : 0 < S U) (hi : i ≤ n) (v : ℕ → ℕ) :
    Reach U n (ch U 4 i, v) (fx U .rE, Function.update v 0 (v 0 + i + 1)) := by
  have hc : ∀ j, j ≤ n → CValid U n 4 j := fun j hj => cvalid_hi U n hS (by omega) le_rfl hj
  induction i generalizing v with
  | zero =>
    refine Reach.step (d := (fx U .rE, Function.update v 0 (v 0 + 1))) ?_
      ((Reach.refl _).of_fun ?_)
    · simp only [Flow.F, fwd_ch U n (by omega) (hc 0 hi), cfwd]; simp
    · intro j; simp only [Function.update_apply, Nat.add_zero]
  | succ i ih =>
    refine Reach.step ?_ ((ih (by omega) (Function.update v 0 (v 0 + 1))).of_fun ?_)
    · simp only [Flow.F, fwd_ch U n (by omega) (hc _ hi), cfwd]; simp
    · intro j; simp only [Function.update_apply]; split_ifs <;> omega

variable (U n) in
/-- Counters that pass the restart check. -/
def CleanR (v : ℕ → ℕ) : Prop := v 0 = n + 1 ∧ ∀ j, 1 ≤ j → j + 2 ≤ m U → v j = 0

omit hU0 in
/-- The restart check passes clean counters, which get one more unit of
budget and a new round. -/
lemma restart_pass (hS : 0 < S U) (v : ℕ → ℕ) (hv : CleanR U n v) :
    Reach U n (fx U (.bk 0), v) (fx U (.fw 0 0), Function.update v (rC U) (v (rC U) + 1)) := by
  have hm := five_le_m U
  have h1 : (bennett U n).F (fx U (.bk 0), v) = some (fx U (.rT 2), v) := by
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.bk 0) from hS),
        lfwd]; simp [hv.2 1 le_rfl (by omega)]
  have hr := rT_pass (n := n) hS le_rfl (by omega) v (fun j h1 h2 => hv.2 j (by omega) h2)
  have hd := d_pass (n := n) hS (Nat.zero_le n) v (by rw [hv.1]; omega)
  simp only [Nat.sub_zero, hv.1, Nat.sub_self] at hd
  have htop : (bennett U n).F (ch U 5 0, Function.update v 0 0) =
      some (ch U 4 n, Function.update v 0 0) := by
    simp only [Flow.F, fwd_ch U n (lane := 5) (i := 0) (by omega) (cvalid_top U n hS (by omega)),
      cfwd]
    simp
  have hE := e_run (n := n) hS le_rfl (Function.update v 0 0)
  have hR : (bennett U n).F (fx U .rE, Function.update (Function.update v 0 0) 0
      (Function.update v 0 0 0 + n + 1)) =
      some (fx U (.fw 0 0), Function.update (Function.update (Function.update v 0 0) 0
        (Function.update v 0 0 0 + n + 1)) (rC U) (v (rC U) + 1)) := by
    simp only [Flow.F, fwd_fx _ _ (show Valid U .rE from hS), lfwd]
    simp [rC]
  refine Reach.step h1 (hr.trans (hd.trans (Reach.step htop (hE.trans
    (Reach.step hR ((Reach.refl _).of_fun ?_))))))
  have := hv.1
  intro j; simp only [Function.update_apply, rC] at *; split_ifs <;> (try subst_vars) <;> omega

omit hU0 in
/-- The restart check stops on other counters. -/
lemma restart_fail (hS : 0 < S U) (v : ℕ → ℕ) (hv : ¬ CleanR U n v) :
    Stops (bennett U n).F (fx U (.bk 0), v) := by
  have hm := five_le_m U
  by_cases h1z : v 1 = 0
  · have h1 : (bennett U n).F (fx U (.bk 0), v) = some (fx U (.rT 2), v) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.bk 0) from hS), lfwd]; simp [h1z]
    by_cases h0 : ∀ j, 2 ≤ j → j + 2 ≤ m U → v j = 0
    · have hr := rT_pass (n := n) hS le_rfl (by omega) v h0
      have hx : v 0 ≠ n + 1 := by
        intro hx
        apply hv
        refine ⟨hx, fun j hj1 hj2 => ?_⟩
        rcases Nat.eq_or_lt_of_le hj1 with rfl | h
        · exact h1z
        · exact h0 j h hj2
      by_cases hle : n + 1 ≤ v 0
      · have hd := d_pass (n := n) hS (Nat.zero_le n) v (by omega)
        simp only [Nat.sub_zero] at hd
        have htop : (bennett U n).F (ch U 5 0, Function.update v 0 (v 0 - (n + 1))) =
            some (ch U 5 1, Function.update v 0 (v 0 - (n + 1))) := by
          simp only [Flow.F, fwd_ch U n (lane := 5) (i := 0) (by omega)
            (cvalid_top U n hS (by omega)), cfwd]
          simp; omega
        refine (Reach.step h1 (hr.trans (hd.trans (Reach.step htop (Reach.refl _))))).stops
          (stops_of_F ?_)
        simp only [Flow.F, fwd_ch U n (lane := 5) (i := 1) (by omega) (cvalid_top U n hS le_rfl),
          cfwd]
      · exact (Reach.step h1 hr).stops (d_fail (n := n) hS (Nat.zero_le n) v (by omega))
    · push Not at h0
      obtain ⟨j, hj1, hj2, hj3⟩ := h0
      exact (Reach.step h1 (Reach.refl _)).stops
        (rT_fail (n := n) hS le_rfl (by omega) v ⟨j, hj1, hj2, hj3⟩)
  · have h1 : (bennett U n).F (fx U (.bk 0), v) = some (fx U (.rX 1), v) := by
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.bk 0) from hS), lfwd]; simp [h1z]
    refine (Reach.step h1 (Reach.refl _)).stops (stops_of_F ?_)
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.rX 1) from ⟨hS, le_rfl, by omega⟩), lfwd]

omit hU0 in
/-- The tests of `INIT` from counter `i` on pass on zero counters. -/
lemma iT_pass {i : ℕ} (hi : i < m U) (v : ℕ → ℕ) (h0 : ∀ j, i ≤ j → j < m U → v j = 0) :
    Reach U n (fx U (.iT i), v) (ch U 0 0, v) := by
  induction hd : m U - 1 - i generalizing i with
  | zero =>
    refine Reach.step ?_ (Reach.refl _)
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.iT i) from hi),
        lfwd]; simp [h0 i le_rfl hi, show ¬ i + 1 < m U by omega]
  | succ d ih =>
    refine Reach.step ?_ (ih (i := i + 1) (by omega) (fun j h1 h2 => h0 j (by omega) h2) (by omega))
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.iT i) from hi),
        lfwd]; simp [h0 i le_rfl hi, show i + 1 < m U by omega]

omit hU0 in
/-- The tests of `INIT` from counter `i` on stop at a dead end on a positive
counter. -/
lemma iT_fail {i : ℕ} (hi : i < m U) (v : ℕ → ℕ) (h : ∃ j, i ≤ j ∧ j < m U ∧ v j ≠ 0) :
    ∃ j, j < m U ∧ Reach U n (fx U (.iT i), v) (fx U (.iX j), v) := by
  induction hd : m U - 1 - i generalizing i with
  | zero =>
    obtain ⟨j, h1, h2, h3⟩ := h
    have hji : j = i := by omega
    subst hji
    refine ⟨j, hi, Reach.step ?_ (Reach.refl _)⟩
    simp only [Flow.F, fwd_fx _ _ (show Valid U (.iT j) from hi), lfwd]; simp [h3]
  | succ d ih =>
    by_cases hz : v i = 0
    · obtain ⟨j, h1, h2, h3⟩ := h
      have hj : i + 1 ≤ j := by
        rcases Nat.eq_or_lt_of_le h1 with rfl | h
        · exact absurd hz h3
        · exact h
      obtain ⟨j', hj', hr⟩ := ih (i := i + 1) (by omega) ⟨j, hj, h2, h3⟩ (by omega)
      refine ⟨j', hj', Reach.step ?_ hr⟩
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.iT i) from hi),
          lfwd]; simp [hz, show i + 1 < m U by omega]
    · refine ⟨i, hi, Reach.step ?_ (Reach.refl _)⟩
      simp only [Flow.F, fwd_fx _ _ (show Valid U (.iT i) from hi), lfwd]; simp [hz]

omit hU0 in
/-- The increments writing the input, from chain state `i`. -/
lemma a_run {i : ℕ} (hi : i ≤ n) (v : ℕ → ℕ) :
    Reach U n (ch U 0 i, v) (ch U 1 n, Function.update v 0 (v 0 + (n + 1 - i))) := by
  have hc : ∀ j, j ≤ n → CValid U n 0 j := fun j hj => cvalid_lo U n (by omega) hj
  induction hd : n - i generalizing i v with
  | zero =>
    have hin : i = n := by omega
    subst i
    refine Reach.step (d := (ch U 1 n, Function.update v 0 (v 0 + 1))) ?_
      ((Reach.refl _).of_fun ?_)
    · simp only [Flow.F, fwd_ch U n (by omega) (hc n le_rfl), cfwd]; simp
    · intro j; simp only [Function.update_apply]; split_ifs <;> omega
  | succ d ih =>
    refine Reach.step ?_ ((ih (i := i + 1) (by omega) (Function.update v 0 (v 0 + 1))
      (by omega)).of_fun ?_)
    · simp only [Flow.F, fwd_ch U n (by omega) (hc i hi), cfwd]; simp [show i < n by omega]
    · intro j; simp only [Function.update_apply]; split_ifs <;> omega

omit hU0 in
/-- The checks coming back down, from chain state `i`, with register `0`
positive. -/
lemma b_run {i : ℕ} (hi : i ≤ n) (v : ℕ → ℕ) (hv : 0 < v 0) :
    Reach U n (ch U 1 i, v) (fx U .iE, v) := by
  have hc : ∀ j, j ≤ n → CValid U n 1 j := fun j hj => cvalid_lo U n (by omega) hj
  induction i with
  | zero =>
    refine Reach.step ?_ (Reach.refl _)
    simp only [Flow.F, fwd_ch U n (by omega) (hc 0 hi), cfwd]; simp [show v 0 ≠ 0 by omega]
  | succ i ih =>
    refine Reach.step ?_ (ih (by omega))
    simp only [Flow.F, fwd_ch U n (by omega) (hc _ hi), cfwd]; simp [show v 0 ≠ 0 by omega]

omit hU0 in
/-- `INIT` takes zero counters below `m U` to the clean start with budget
zero. -/
lemma init_pass (v : ℕ → ℕ) (h0 : ∀ j, j < m U → v j = 0) :
    Reach U n (fx U (.iT 0), v) (fx U (.fw 0 0), Function.update v 0 (n + 1)) := by
  have hm := five_le_m U
  have hr := iT_pass (U := U) (n := n) (i := 0) (by omega) v (fun j _ hj => h0 j hj)
  have ha := a_run (U := U) (n := n) (Nat.zero_le n) v
  have hb := b_run (U := U) (n := n) le_rfl (Function.update v 0 (v 0 + (n + 1 - 0))) (by simp)
  have hE : (bennett U n).F (fx U .iE, Function.update v 0 (v 0 + (n + 1 - 0))) =
      some (fx U (.fw 0 0), Function.update v 0 (v 0 + (n + 1 - 0))) := by
    simp only [Flow.F, fwd_fx _ _ (show Valid U .iE from trivial), lfwd]
    have := h0 (rC U) (rC_lt_m U)
    simp [rC] at this ⊢; simp [this]
  refine hr.trans (ha.trans (hb.trans (Reach.step hE ((Reach.refl _).of_fun ?_))))
  intro j
  have := h0 0 (by omega)
  simp only [Function.update_apply]; split_ifs <;> omega

omit hU0 in
/-- The dead ends of `INIT`'s tests have no forward step. -/
lemma F_iX {j : ℕ} (hj : j < m U) (v : ℕ → ℕ) : (bennett U n).F (fx U (.iX j), v) = none := by
  simp only [Flow.F, fwd_fx _ _ (show Valid U (.iX j) from hj), lfwd]

variable (U n) in
/-- `U`'s run on input `n + 1`, after `t` steps. -/
def urun (t : ℕ) : Option FConf := iter U.step t (0, input (n + 1))

variable (U n) in
/-- `U` halts on input `n + 1` within `b` steps. -/
def UH (b : ℕ) : Prop := ∃ t ≤ b, ∃ q ρ, urun U n t = some (q, ρ) ∧ S U ≤ q

variable (U n) in
/-- Clean counters at the start of a round with budget `b`. -/
def Clean (b : ℕ) (w : ℕ → ℕ) : Prop := CleanR U n w ∧ w (rC U) = b

omit hU0 in
/-- `U`'s step agrees with `uop` on registers that agree below `k U`. -/
lemma ustep {q : ℕ} (hq : q < S U) {V ρ : ℕ → ℕ} (hV : ∀ j < k U, V j = ρ j) :
    ∃ q' ρ', U.step (q, ρ) = some (q', ρ') ∧ tgt U q (uop U q V).1 = min q' (S U) ∧
      ∀ j < k U, (uop U q V).2 j = ρ' j := by
  obtain ⟨ι, hι⟩ := exists_ins hq
  have hr := reg_lt hι
  cases ι with
  | inc r q' =>
    simp only [RInstr.reg] at hr
    refine ⟨q', Function.update ρ r (ρ r + 1), by simp [RProg.step, hι],
      by simp [tgt, hι], fun j hj => ?_⟩
    simp only [uop, hι, Function.update_apply]
    split_ifs with h
    · subst h; rw [hV j hj]
    · exact hV j hj
  | dec r q₁ q₀ =>
    simp only [RInstr.reg] at hr
    by_cases hz : 0 < V r
    · have hρ : 0 < ρ r := by rw [← hV r hr]; exact hz
      refine ⟨q₁, Function.update ρ r (ρ r - 1), by simp [RProg.step, hι, hρ],
        by simp [tgt, uop, hι, hz], fun j hj => ?_⟩
      simp only [uop, hι, hz, ↓reduceIte, Function.update_apply]
      split_ifs with h
      · subst h; rw [hV j hj]
      · exact hV j hj
    · have hρ : ¬ 0 < ρ r := by rw [← hV r hr]; exact hz
      exact ⟨q₀, ρ, by simp [RProg.step, hι, hρ], by simp [tgt, uop, hι, hz],
        fun j hj => by simp only [uop, hι, hz, ↓reduceIte]; exact hV j hj⟩

omit hU0 in
lemma step_none_iff (c : FConf) : U.step c = none ↔ S U ≤ c.1 := by
  unfold RProg.step
  constructor
  · intro h
    by_contra hc
    rw [List.getElem?_eq_getElem (show c.1 < U.length by unfold S at hc; omega)] at h
    split at h <;> (try split_ifs at h) <;> simp_all
  · intro h
    rw [List.getElem?_eq_none (by unfold S at h; exact h)]

/-- The forward phase of a round: after `t` steps of `U` within the budget,
the forward hub of `U`'s state, with the backward hub of that state leading
back to the start of the round. -/
lemma fphase {b : ℕ} {w : ℕ → ℕ} (hw : Clean U n b w) : ∀ t, t ≤ b →
    (∀ s < t, ∃ q ρ, urun U n s = some (q, ρ) ∧ q < S U) →
    ∃ q ρ V, urun U n t = some (q, ρ) ∧
      Reach U n (fx U (.fw 0 0), w) (fx U (.fw (min q (S U)) 0), V) ∧
      (∀ j < k U, V j = ρ j) ∧ V (rC U) + t = b ∧ V (tC U) = t ∧ V (wC U) = 0 ∧
      (∀ j, m U ≤ j → V j = w j) ∧
      (min q (S U) < S U → Reach U n (fx U (.bk (min q (S U))), V) (fx U (.bk 0), w)) := by
  have hm := five_le_m U
  obtain ⟨⟨h0, hz⟩, hb⟩ := hw
  intro t
  induction t with
  | zero =>
    intro _ _
    have hS0 : min 0 (S U) = 0 := Nat.zero_min _
    refine ⟨0, input (n + 1), w, rfl, ?_, fun j hj => ?_, by omega, ?_, ?_, fun _ _ => rfl, ?_⟩
    · rw [hS0]; exact Reach.refl _
    · rcases Nat.eq_zero_or_pos j with rfl | hj0
      · simp [input, h0]
      · rw [hz j hj0 (by unfold m; omega)]; simp [input, hj0.ne']
    · exact hz _ (by unfold tC; omega) (by unfold tC m; omega)
    · exact hz _ (by unfold wC; omega) (by unfold wC m; omega)
    · intro _; rw [hS0]; exact Reach.refl _
  | succ t ih =>
    intro htb hs
    obtain ⟨q, ρ, V, hu, hR, hV, hVr, hVt, hVw, hVm, hbk⟩ := ih (by omega)
      (fun s hst => hs s (by omega))
    obtain ⟨q₀, ρ₀, hu₀, hq₀⟩ := hs t (by omega)
    rw [hu] at hu₀
    simp only [Option.some.injEq, Prod.mk.injEq] at hu₀
    obtain ⟨rfl, rfl⟩ := hu₀
    have hmin : min q (S U) = q := min_eq_left hq₀.le
    rw [hmin] at hR hbk
    obtain ⟨q', ρ', hst, htg, hag⟩ := ustep hq₀ hV
    have hFw := fwd_D hU0 (n := n) hq₀ V (by omega) hVw
    rw [htg] at hFw
    refine ⟨q', ρ', dstep U q V, by rw [urun, iter_succ, ← urun, hu]; exact hst, hR.trans hFw,
      fun j hj => ?_, ?_, ?_, ?_, fun j hj => ?_, fun hlt => ?_⟩
    · simp only [dstep, Function.update_apply, hC, tC, rC, show j ≠ k U by omega,
        show j ≠ k U + 1 by omega, show j ≠ k U + 3 by omega, ↓reduceIte]
      exact hag j hj
    · simp only [dstep, Function.update_apply, hC, tC, rC]; simp only [rC] at hVr; simp; omega
    · simp only [dstep, Function.update_apply, hC, tC, rC]; simp only [tC] at hVt; simp; omega
    · have := uop_snd (U := U) q V (wC U) (by unfold wC; omega)
      simp only [dstep, Function.update_apply, hC, tC, rC, wC] at this hVw ⊢
      simp [this, hVw]
    · have := uop_snd (U := U) q V j (by unfold m at hj; omega)
      simp only [dstep, Function.update_apply, hC, tC, rC, m] at this hj ⊢
      simp only [show j ≠ k U by omega, show j ≠ k U + 1 by omega, show j ≠ k U + 3 by omega,
        ↓reduceIte, this]
      exact hVm j (by unfold m; omega)
    · have hpos := tgt_pos hU0 hq₀ (uop U q V).1
      rw [htg] at hpos
      have hB := bwd_D (n := n) hq₀ V (by omega) hVw (by rw [htg]; exact ⟨hpos, hlt⟩)
      rw [htg] at hB
      exact hB.trans (hbk hq₀)

/-- A round in which `U` halts within the budget reaches `SUCCESS`. -/
lemma round_halt {b : ℕ} {w : ℕ → ℕ} (hw : Clean U n b w) (h : UH U n b) :
    ∃ v', Reach U n (fx U (.fw 0 0), w) (fx U (.fw (S U) 0), v') := by
  classical
  have hex : ∃ t, t ≤ b ∧ ∃ q ρ, urun U n t = some (q, ρ) ∧ S U ≤ q := by
    obtain ⟨t, ht, q, ρ, hu, hq⟩ := h; exact ⟨t, ht, q, ρ, hu, hq⟩
  set t₀ := Nat.find hex with ht₀
  obtain ⟨ht₀b, q₀, ρ₀, hu₀, hq₀⟩ := Nat.find_spec hex
  have hlt : ∀ s < t₀, ∃ q ρ, urun U n s = some (q, ρ) ∧ q < S U := by
    intro s hs
    obtain ⟨c, hc⟩ := iter_some_of_le U.step hu₀ hs.le
    refine ⟨c.1, c.2, hc, ?_⟩
    by_contra hge
    exact Nat.find_min hex hs ⟨by omega, c.1, c.2, hc, by omega⟩
  obtain ⟨q, ρ, V, hu, hR, -⟩ := fphase hU0 hw t₀ ht₀b hlt
  rw [hu₀] at hu
  simp only [Option.some.injEq, Prod.mk.injEq] at hu
  obtain ⟨rfl, rfl⟩ := hu
  exact ⟨V, by rw [min_eq_right hq₀] at hR; exact hR⟩

/-- A round in which `U` does not halt within the budget returns to the clean
start with one more unit of budget, in at least one step. -/
lemma round_next {b : ℕ} {w : ℕ → ℕ} (hw : Clean U n b w) (h : ¬ UH U n b) :
    ∃ w', Clean U n (b + 1) w' ∧ (∀ j, m U ≤ j → w' j = w j) ∧
      ∃ j, 0 < j ∧ iter (bennett U n).F j (fx U (.fw 0 0), w) = some (fx U (.fw 0 0), w') := by
  have hm := five_le_m U
  have hall : ∀ t ≤ b, ∃ q ρ, urun U n t = some (q, ρ) ∧ q < S U := by
    intro t
    induction t with
    | zero =>
      intro _
      refine ⟨0, input (n + 1), rfl, ?_⟩
      by_contra hS
      exact h ⟨0, Nat.zero_le _, 0, input (n + 1), rfl, by omega⟩
    | succ t ih =>
      intro ht
      obtain ⟨q, ρ, hu, hq⟩ := ih (by omega)
      cases hst : U.step (q, ρ) with
      | none => exact absurd ((step_none_iff _).mp hst) (by simpa using hq.not_ge)
      | some c =>
        refine ⟨c.1, c.2, by rw [urun, iter_succ, ← urun, hu]; exact hst, ?_⟩
        by_contra hS
        exact h ⟨t + 1, ht, c.1, c.2, by rw [urun, iter_succ, ← urun, hu]; exact hst, by omega⟩
  obtain ⟨q, ρ, V, hu, hR, -, hVr, -, -, -, hbk⟩ :=
    fphase hU0 hw b le_rfl (fun s hs => hall s hs.le)
  obtain ⟨q', ρ', hu', hq'⟩ := hall b le_rfl
  rw [hu] at hu'
  simp only [Option.some.injEq, Prod.mk.injEq] at hu'
  obtain ⟨rfl, rfl⟩ := hu'
  rw [min_eq_left hq'.le] at hR hbk
  have hS : 0 < S U := by omega
  have hturn : (bennett U n).F (fx U (.fw q 0), V) = some (fx U (.bk q), V) := by
    simp only [Flow.F, fwd_fx _ _ (valid_fw0 U hq'.le),
        lfwd]; simp [hq', show V (rC U) = 0 by omega]
  have hP := restart_pass (n := n) hS w hw.1
  refine ⟨Function.update w (rC U) (w (rC U) + 1), ⟨⟨?_, fun j h1 h2 => ?_⟩, ?_⟩, fun j hj => ?_, ?_⟩
  · simp [rC, hw.1.1]
  · simp only [Function.update_apply, rC, show j ≠ k U + 3 by unfold m at h2; omega,
      ↓reduceIte]
    exact hw.1.2 j h1 h2
  · simp [hw.2]
  · simp only [Function.update_apply, rC, show j ≠ k U + 3 by unfold m at hj; omega,
      ↓reduceIte]
  · obtain ⟨i, hi⟩ := hR
    obtain ⟨i', hi'⟩ := (hbk hq').trans hP
    refine ⟨i + (i' + 1), by omega, ?_⟩
    rw [iter_add, hi]
    show iter (bennett U n).F (i' + 1) (fx U (.fw q 0), V) = _
    rw [iter_succ', hturn]
    exact hi'

omit hU0 in
lemma UH.mono {b b' : ℕ} (h : UH U n b) (hb : b ≤ b') : UH U n b' := by
  obtain ⟨t, ht, q, ρ, hu, hq⟩ := h
  exact ⟨t, by omega, q, ρ, hu, hq⟩

omit hU0 in
/-- `U` halts on `n + 1` exactly when it does so within some budget. -/
lemma halts_iff : Stops U.step (0, input (n + 1)) ↔ ∃ b, UH U n b := by
  classical
  constructor
  · intro h
    obtain ⟨N₀, hN₀⟩ := h
    have hex : ∃ N, iter U.step N (0, input (n + 1)) = none := ⟨N₀, hN₀⟩
    set N := Nat.find hex
    have hN : iter U.step N (0, input (n + 1)) = none := Nat.find_spec hex
    have hpos : 0 < N := by
      rcases Nat.eq_zero_or_pos N with h0 | h0
      · rw [h0] at hN; simp at hN
      · exact h0
    obtain ⟨M, hM⟩ : ∃ M, N = M + 1 := ⟨N - 1, by omega⟩
    have hsome : iter U.step M (0, input (n + 1)) ≠ none :=
      Nat.find_min hex (show M < N by omega)
    obtain ⟨c, hc⟩ := Option.ne_none_iff_exists'.mp hsome
    rw [hM, iter_succ, hc] at hN
    exact ⟨M, M, le_rfl, c.1, c.2, hc, (step_none_iff c).mp hN⟩
  · rintro ⟨b, t, -, q, ρ, hu, hq⟩
    exact ⟨t + 1, by rw [iter_succ]; unfold urun at hu; rw [hu]; exact (step_none_iff _).mpr hq⟩

omit hU0 in
lemma F_succ (v : ℕ → ℕ) : (bennett U n).F (fx U (.fw (S U) 0), v) = none := by
  simp only [Flow.F, bennett_fwd_succ]

/-- From a clean start, `bennett U n` reaches `SUCCESS` when `U` halts on
`n + 1`. -/
lemma reach_succ_clean (hH : Stops U.step (0, input (n + 1))) {b : ℕ} {w : ℕ → ℕ}
    (hw : Clean U n b w) : ∃ v', Reach U n (fx U (.fw 0 0), w) (fx U (.fw (S U) 0), v') := by
  obtain ⟨B, hB⟩ := halts_iff.mp hH
  induction hd : B - b generalizing b w with
  | zero => exact round_halt hU0 hw (hB.mono (by omega))
  | succ d ih =>
    by_cases hb : UH U n b
    · exact round_halt hU0 hw hb
    · obtain ⟨w', hw', -, j, -, hj⟩ := round_next hU0 hw hb
      obtain ⟨v', hv'⟩ := ih hw' (by omega)
      exact ⟨v', Reach.trans (U := U) (n := n) ⟨j, hj⟩ hv'⟩

/-- From a clean start, every forward run stops when `U` halts on `n + 1`. -/
lemma stops_clean (hH : Stops U.step (0, input (n + 1))) {b : ℕ} {w : ℕ → ℕ}
    (hw : Clean U n b w) : Stops (bennett U n).F (fx U (.fw 0 0), w) := by
  obtain ⟨v', hv'⟩ := reach_succ_clean hU0 hH hw
  exact hv'.stops (stops_of_F (F_succ v'))

/-- From a clean start, the forward run never stops when `U` does not halt on
`n + 1`. -/
lemma never_stops (hH : ¬ Stops U.step (0, input (n + 1))) (N : ℕ) : ∀ {b : ℕ} {w : ℕ → ℕ},
    Clean U n b w → iter (bennett U n).F N (fx U (.fw 0 0), w) ≠ none := by
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    intro b w hw
    have hb : ¬ UH U n b := fun h => hH (halts_iff.mpr ⟨b, h⟩)
    obtain ⟨w', hw', -, j, hj0, hj⟩ := round_next hU0 hw hb
    rcases Nat.lt_or_ge N j with hNj | hNj
    · obtain ⟨c, hc⟩ := iter_some_of_le _ hj hNj.le
      rw [hc]; simp
    · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hNj
      rw [iter_add, hj]
      exact ih d (by omega) hw'

omit hU0 in
lemma clean_init (v : ℕ → ℕ) (h0 : ∀ j, j < m U → v j = 0) :
    Clean U n 0 (Function.update v 0 (n + 1)) := by
  refine ⟨⟨by simp, fun j h1 h2 => ?_⟩, ?_⟩
  · simp only [Function.update_apply, show j ≠ 0 by omega, ↓reduceIte]
    exact h0 j (by omega)
  · simp only [Function.update_apply, rC, show k U + 3 ≠ 0 by omega, ↓reduceIte]
    exact h0 _ (rC_lt_m U)

omit hU0 in
lemma F_bk0 (hS : S U = 0) (v : ℕ → ℕ) : (bennett U n).F (fx U (.bk 0), v) = none := by
  have hv : ¬ Valid U (.bk 0) := by simp only [Valid]; omega
  have hlt : (Lbl.bk 0).ix < nfix U := Lbl.ix_lt _ (by simp [Lbl.bnd, Lbl.toTriple])
  simp [Flow.F, bennett, decode, ix, hlt, sfwd, hv]

end Bennett

open Bennett

variable {U : RProg} {n : ℕ} (hU0 : ∀ ι ∈ U, ¬ ι.Into 0)
include hU0

/-- When `U` halts on `n + 1`, every forward and every backward run of
`bennett U n` stops. -/
theorem bennett_mortal (hH : Stops U.step (0, input (n + 1))) (c : FConf) :
    Stops (bennett U n).F c ∧ Stops (bennett U n).B c := by
  refine ⟨?_, stops_B hU0 c⟩
  rcases stops_or_reach_restart hU0 c with h | ⟨j, v, hj⟩
  · exact h
  refine Reach.stops (U := U) (n := n) ⟨j, hj⟩ ?_
  rcases Nat.eq_zero_or_pos (S U) with hS | hS
  · exact stops_of_F (F_bk0 hS v)
  by_cases hv : CleanR U n v
  · exact (restart_pass hS v hv).stops (stops_clean hU0 hH ⟨⟨by
      simp [rC, hv.1], fun j h1 h2 => by
        simp only [Function.update_apply, rC, show j ≠ k U + 3 by unfold m at h2; omega,
          ↓reduceIte]
        exact hv.2 j h1 h2⟩, rfl⟩)
  · exact restart_fail hS v hv

/-- When `U` does not halt on `n + 1`, the run of `bennett U n` from `INIT`'s
clean configuration never stops. -/
theorem bennett_immortal (hH : ¬ Stops U.step (0, input (n + 1))) :
    ¬ Stops (bennett U n).F (fx U (.iT 0), 0) := by
  have hR := init_pass (U := U) (n := n) 0 (fun _ _ => rfl)
  obtain ⟨j, hj⟩ := hR
  rw [stops_iff_of_iter _ hj]
  rintro ⟨N, hN⟩
  exact never_stops hU0 hH N (clean_init 0 (fun _ _ => rfl)) hN

/-- When `U` halts on `n + 1`, `INIT`'s clean configuration reaches
`SUCCESS`. -/
theorem bennett_reach_of_halts (hH : Stops U.step (0, input (n + 1))) :
    ∃ k v', iter (bennett U n).F k (fx U (.iT 0), 0) = some (fx U (.fw (S U) 0), v') := by
  obtain ⟨v', hv'⟩ := reach_succ_clean hU0 hH (clean_init (U := U) (n := n) 0 (fun _ _ => rfl))
  obtain ⟨k, hk⟩ := (init_pass (U := U) (n := n) 0 (fun _ _ => rfl)).trans hv'
  exact ⟨k, v', hk⟩

/-- A run of `bennett U n` from `INIT` that reaches `SUCCESS` shows that `U`
halts on `n + 1`. -/
theorem bennett_halts_of_reach {k : ℕ} {v v' : ℕ → ℕ}
    (h : iter (bennett U n).F k (fx U (.iT 0), v) = some (fx U (.fw (S U) 0), v')) :
    Stops U.step (0, input (n + 1)) := by
  by_contra hH
  have hk1 : iter (bennett U n).F (k + 1) (fx U (.iT 0), v) = none := by
    rw [iter_succ, h]; exact F_succ v'
  by_cases h0 : ∀ j, j < m U → v j = 0
  · obtain ⟨i, hi⟩ := init_pass (U := U) (n := n) v h0
    have hs : Stops (bennett U n).F (fx U (.iT 0), v) := ⟨k + 1, hk1⟩
    rw [stops_iff_of_iter _ hi] at hs
    obtain ⟨N, hN⟩ := hs
    exact never_stops hU0 hH N (clean_init v h0) hN
  · push Not at h0
    obtain ⟨j₀, hj₀, hv₀⟩ := h0
    obtain ⟨j, hj, i, hi⟩ := iT_fail (U := U) (n := n) (i := 0) (by have := five_le_m U; omega) v
      ⟨j₀, Nat.zero_le _, hj₀, hv₀⟩
    have hi1 : iter (bennett U n).F (i + 1) (fx U (.iT 0), v) = none := by
      rw [iter_succ, hi]; exact F_iX hj v
    rcases Nat.lt_trichotomy i k with hik | rfl | hik
    · rw [iter_none_of_le _ hi1 hik] at h; cases h
    · rw [hi] at h
      simp only [Option.some.injEq, Prod.mk.injEq] at h
      have := Lbl.ix_injective (by simpa [fx, ix] using h.1)
      cases this
    · rw [iter_none_of_le _ hk1 hik] at hi; cases hi

end Collatz.CtCycleFiniteness
