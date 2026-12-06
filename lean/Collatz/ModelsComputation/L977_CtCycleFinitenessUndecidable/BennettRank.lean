import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.BennettWF

/-!
# Two ranks on the configurations of Bennett's simulation

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. Every forward step of `bennett U n` raises `rank`, a
lexicographic six-tuple led by the round's budget `rC + tC`; and every forward
step except the one out of the backward hub of the start state lowers
`rank'` (`step_rank`). Hence `bennett U n` has no periodic configuration
(`bennett_not_periodic`), every backward run stops (`stops_B`), and every
forward run stops or reaches the restart check (`stops_or_reach_restart`).
-/

namespace Collatz.CtCycleFiniteness

/-- Six naturals, compared lexicographically. -/
abbrev L6 := ℕ ×ₗ ℕ ×ₗ ℕ ×ₗ ℕ ×ₗ ℕ ×ₗ ℕ

/-- Six naturals as a lexicographic tuple. -/
def l6 (a b c d e f : ℕ) : L6 := toLex (a, toLex (b, toLex (c, toLex (d, toLex (e, f)))))

lemma l6_lt {a b c d e f a' b' c' d' e' f' : ℕ} :
    l6 a b c d e f < l6 a' b' c' d' e' f' ↔ a < a' ∨ a = a' ∧ (b < b' ∨ b = b' ∧
      (c < c' ∨ c = c' ∧ (d < d' ∨ d = d' ∧ (e < e' ∨ e = e' ∧ f < f')))) := by
  simp only [l6, Prod.Lex.toLex_lt_toLex]

namespace Bennett

variable (U : RProg) (n : ℕ)

/-- The round's budget: budget left plus steps taken. -/
def ph (v : ℕ → ℕ) : ℕ := v (rC U) + v (tC U)

/-- The rising rank of a fixed state. -/
def rkL (v : ℕ → ℕ) : Lbl → L6
  | .iT i => l6 (ph U v) 0 i 0 0 0
  | .iX i => l6 (ph U v) 0 i 1 0 0
  | .iE => l6 (ph U v) 0 (m U + 2 * n + 2) 0 0 0
  | .iEX => l6 (ph U v) 0 (m U + 2 * n + 2) 1 0 0
  | .fw _ 0 => l6 (ph U v) 1 (v (tC U)) 5 0 0
  | .fw _ 1 => l6 (ph U v) 1 (v (tC U)) 6 0 0
  | .fw _ 2 => l6 (ph U v + 1) 1 (v (tC U)) 7 0 0
  | .fw _ 3 => l6 (ph U v) 1 (v (tC U)) 0 0 0
  | .fw _ _ => l6 (ph U v) 1 (v (tC U)) 1 0 0
  | .pE _ _ => l6 (ph U v) 1 (v (tC U)) 2 0 0
  | .pX _ _ => l6 (ph U v) 1 (v (tC U)) 2 1 0
  | .pG _ _ => l6 (ph U v) 1 (v (tC U)) 3 (v (wC U)) 0
  | .pG1 _ _ => l6 (ph U v) 1 (v (tC U)) 3 (v (wC U)) 1
  | .pG2 _ _ => l6 (ph U v) 1 (v (tC U)) 3 (v (wC U)) 2
  | .pV _ _ => l6 (ph U v) 1 (v (tC U)) 4 (v (hC U)) 0
  | .pZ _ => l6 (ph U v) 1 (v (tC U)) 4 (v (hC U)) 1
  | .pZ' _ => l6 (ph U v) 1 (v (tC U)) 4 (v (hC U)) 2
  | .bk _ => l6 (ph U v) 2 (v (rC U)) 0 0 0
  | .oX _ => l6 (ph U v) 2 (v (rC U)) 0 1 0
  | .oQ _ c => l6 (ph U v) 2 (v (rC U)) 1 (v (wC U) * K U + c) 0
  | .oQ1 _ c => l6 (ph U v) 2 (v (rC U)) 1 (v (wC U) * K U + c) 1
  | .oQ2 _ => l6 (ph U v) 2 (v (rC U)) 1 (v (wC U) * K U + (K U - 1)) 2
  | .oO _ _ => l6 (ph U v) 2 (v (rC U)) 2 (v (hC U)) 0
  | .oO1 _ _ => l6 (ph U v) 2 (v (rC U)) 2 (v (hC U)) 1
  | .oO2 _ _ => l6 (ph U v) 2 (v (rC U)) 2 (v (hC U)) 2
  | .uA _ => l6 (ph U v) 2 (v (rC U)) 3 0 0
  | .uB _ => l6 (ph U v) 2 (v (rC U)) 3 0 0
  | .oY _ _ => l6 (ph U v) 2 (v (rC U)) 3 0 0
  | .uBX _ => l6 (ph U v) 2 (v (rC U)) 3 1 0
  | .uJ _ => l6 (ph U v) 2 (v (rC U)) 4 0 0
  | .uR _ => l6 (ph U v + 1) 2 (v (rC U)) 5 0 0
  | .rT i => l6 (ph U v) 3 i 0 0 0
  | .rX i => l6 (ph U v) 3 i 1 0 0
  | .rE => l6 (ph U v) 3 (m U + 2 * n + 3) 0 0 0

/-- The rising rank of a chain state. -/
def rkC (v : ℕ → ℕ) : ℕ → ℕ → L6
  | 0, i => l6 (ph U v) 0 (m U + i) 0 0 0
  | 1, i => l6 (ph U v) 0 (m U + n + 1 + (n - i)) 0 0 0
  | 2, i => l6 (ph U v) 0 (m U + n + 1 + (n - i)) 1 0 0
  | 3, i => l6 (ph U v) 3 (m U + i) 0 0 0
  | 4, i => l6 (ph U v) 3 (m U + n + 2 + (n - i)) 0 0 0
  | 5, 0 => l6 (ph U v) 3 (m U + n + 1) 0 0 0
  | _, _ => l6 (ph U v) 3 (m U + n + 1) 1 0 0

/-- The bound of the positions along `INIT` and the restart check. -/
def big : ℕ := m U + 2 * n + 4

/-- The falling rank of a fixed state. -/
def rkL' (v : ℕ → ℕ) : Lbl → L6
  | .iT i => l6 5 (big U n - i) 0 0 0 0
  | .iE => l6 5 (big U n - (m U + 2 * n + 2)) 0 0 0 0
  | .fw _ 0 => l6 3 (v (rC U)) 3 0 0 0
  | .fw _ 1 => l6 3 (v (rC U)) 2 0 0 0
  | .fw _ 2 => l6 3 (v (rC U)) 9 0 0 0
  | .fw _ 3 => l6 3 (v (rC U)) 8 0 0 0
  | .fw _ _ => l6 3 (v (rC U)) 7 0 0 0
  | .pE _ _ => l6 3 (v (rC U)) 6 0 0 0
  | .pG _ _ => l6 3 (v (rC U)) 5 (v (hC U)) 1 0
  | .pG1 _ _ => l6 3 (v (rC U)) 5 (v (hC U)) 0 0
  | .pG2 _ _ => l6 3 (v (rC U)) 5 (v (hC U)) 2 0
  | .pV _ c => l6 3 (v (rC U)) 4 (v (wC U) * K U + c) 2 0
  | .pZ _ => l6 3 (v (rC U)) 4 (v (wC U) * K U) 1 0
  | .pZ' _ => l6 3 (v (rC U)) 4 (v (wC U) * K U + (K U - 1)) 3 0
  | .bk _ => l6 2 (v (tC U)) 8 0 0 0
  | .oQ _ _ => l6 2 (v (tC U)) 7 (v (hC U)) 1 0
  | .oQ1 _ _ => l6 2 (v (tC U)) 7 (v (hC U)) 0 0
  | .oQ2 _ => l6 2 (v (tC U)) 7 (v (hC U)) 2 0
  | .oO _ _ => l6 2 (v (tC U)) 6 (v (wC U)) 2 0
  | .oO1 _ _ => l6 2 (v (tC U)) 6 (v (wC U)) 1 0
  | .oO2 _ _ => l6 2 (v (tC U)) 6 (v (wC U)) 3 0
  | .uA _ => l6 2 (v (tC U)) 5 0 0 0
  | .uB _ => l6 2 (v (tC U)) 5 0 0 0
  | .uJ _ => l6 2 (v (tC U)) 4 0 0 0
  | .uR _ => l6 2 (v (tC U)) 9 0 0 0
  | .rT i => l6 4 (big U n - i) 0 0 0 0
  | .rE => l6 4 (big U n - (m U + 2 * n + 3)) 0 0 0 0
  | _ => l6 0 0 0 0 0 0

/-- The falling rank of a chain state. -/
def rkC' : ℕ → ℕ → L6
  | 0, i => l6 5 (big U n - (m U + i)) 0 0 0 0
  | 1, i => l6 5 (big U n - (m U + n + 1 + (n - i))) 0 0 0 0
  | 3, i => l6 4 (big U n - (m U + i)) 0 0 0 0
  | 4, i => l6 4 (big U n - (m U + n + 2 + (n - i))) 0 0 0 0
  | 5, 0 => l6 4 (big U n - (m U + n + 1)) 0 0 0 0
  | _, _ => l6 0 0 0 0 0 0

/-- The rising rank of a configuration. -/
def rank (c : FConf) : L6 :=
  match decode U c.1 with
  | some (.fix l) => rkL U n c.2 l
  | some (.chn lane i) => rkC U n c.2 lane i
  | none => l6 0 0 0 0 0 0

/-- The falling rank of a configuration. -/
def rank' (c : FConf) : L6 :=
  match decode U c.1 with
  | some (.fix l) => rkL' U n c.2 l
  | some (.chn lane i) => rkC' U n lane i
  | none => l6 0 0 0 0 0 0

variable {U n}

lemma rank_fx {l : Lbl} (hl : Valid U l) (v : ℕ → ℕ) :
    rank U n (fx U l, v) = rkL U n v l ∧ rank' U n (fx U l, v) = rkL' U n v l := by
  simp [rank, rank', decode_fx U hl]

lemma rank_ch {lane i : ℕ} (hl : lane < 6) (v : ℕ → ℕ) :
    rank U n (ch U lane i, v) = rkC U n v lane i ∧ rank' U n (ch U lane i, v) = rkC' U n lane i := by
  simp [rank, rank', decode_ch U hl]

variable (hU0 : ∀ ι ∈ U, ¬ ι.Into 0)
include hU0

/-- Every forward step raises `rank`; every forward step but the one out of
the backward hub of the start state lowers `rank'`. -/
theorem step_rank {q : ℕ} {v : ℕ → ℕ} {c' : FConf} (h : (bennett U n).F (q, v) = some c') :
    rank U n (q, v) < rank U n c' ∧ (q = fx U (.bk 0) ∨ rank' U n c' < rank' U n (q, v)) := by
  have hm := five_le_m U
  have hK := two_le_K U
  have hk : 1 ≤ k U := by unfold k; omega
  rcases state_cases U n q with ⟨l, hl, rfl⟩ | ⟨lane, j, hlane, hc, rfl⟩ | ⟨hf, -⟩
  · simp only [Flow.F, fwd_fx U n hl] at h
    rw [(rank_fx hl v).1, (rank_fx hl v).2]
    cases l with
    | fw q i =>
      rcases i with _ | _ | _ | _ | _ | i
      · simp only [lfwd] at h
        split_ifs at h with hq
        simp only [Option.some.injEq] at h
        subst h
        split_ifs with hz
        · rw [(rank_fx (show Valid U (.bk q) from (by simp only [Valid]; omega)) _).1,
              (rank_fx (show Valid U (.bk q) from (by simp only [Valid]; omega)) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
        · rw [(rank_fx (valid_fw U hq (i := 1) (by omega)) _).1,
              (rank_fx (valid_fw U hq (i := 1) (by omega)) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
      · simp only [lfwd] at h
        split_ifs at h with hv
        simp only [Option.some.injEq] at h
        subst h
        have hq : q < S U := by rcases hl with h | h <;> omega
        rw [(rank_fx (valid_fw U hq (i := 2) (by omega)) _).1,
            (rank_fx (valid_fw U hq (i := 2) (by omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · simp only [lfwd, Option.some.injEq] at h
        subst h
        have hq : q < S U := by rcases hl with h | h <;> omega
        rw [(rank_fx (valid_fw U hq (i := 3) (by omega)) _).1,
            (rank_fx (valid_fw U hq (i := 3) (by omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · have hq : q < S U := by rcases hl with h | h <;> omega
        obtain ⟨ι, hι⟩ := exists_ins hq
        have hr := reg_lt hι
        cases ι with
        | inc r q' =>
          simp only [RInstr.reg] at hr
          simp only [lfwd, hι, Option.some.injEq] at h
          subst h
          rw [(rank_fx (valid_pE U hU0 hq (b := 0) (by omega)) _).1,
              (rank_fx (valid_pE U hU0 hq (b := 0) (by omega)) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
        | dec r q₁ q₀ =>
          simp only [lfwd, hι, Option.some.injEq] at h
          subst h
          split_ifs with hz
          · rw [(rank_fx (valid_pE U hU0 hq (b := 0) (by omega)) _).1,
                (rank_fx (valid_pE U hU0 hq (b := 0) (by omega)) _).2]
            refine ⟨?_, Or.inr ?_⟩ <;>
              (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                  (try simp only [rC, tC, hC, wC] at *) <;>
                  (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                  (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
          · rw [(rank_fx (valid_fw4 U hq hι) _).1, (rank_fx (valid_fw4 U hq hι) _).2]
            refine ⟨?_, Or.inr ?_⟩ <;>
              (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                  (try simp only [rC, tC, hC, wC] at *) <;>
                  (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                  (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
      · have hq : q < S U := by rcases hl with h | h <;> omega
        obtain ⟨ι, hι⟩ := exists_ins hq
        have hr := reg_lt hι
        cases ι with
        | inc r q' => simp only [lfwd, hι] at h; cases h
        | dec r q₁ q₀ =>
          simp only [RInstr.reg] at hr
          simp only [lfwd, hι] at h
          split_ifs at h with hv
          simp only [Option.some.injEq] at h
          subst h
          rw [(rank_fx (valid_pE U hU0 hq (b := 1) le_rfl) _).1,
              (rank_fx (valid_pE U hU0 hq (b := 1) le_rfl) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
      · simp only [lfwd] at h; cases h
    | bk q =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split_ifs at h with hq0
      · subst hq0
        simp only [Option.some.injEq] at h
        subst h
        refine ⟨?_, Or.inl rfl⟩
        split_ifs with hz
        · rw [(rank_fx (show Valid U (.rT 2) from (by simp only [Valid]; omega)) _).1]
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
        · rw [(rank_fx (show Valid U (.rX 1) from (by simp only [Valid]; omega)) _).1]
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · simp only [Option.some.injEq] at h
        subst h
        split_ifs with hz
        · rw [(rank_fx (show Valid U (.oQ q 0) from (by simp only [Valid]; omega)) _).1,
              (rank_fx (show Valid U (.oQ q 0) from (by simp only [Valid]; omega)) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
        · rw [(rank_fx (show Valid U (.oX q) from (by simp only [Valid]; omega)) _).1,
              (rank_fx (show Valid U (.oX q) from (by simp only [Valid]; omega)) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
    | uA q =>
      simp only [Valid] at hl
      obtain ⟨ι, hι⟩ := exists_ins hl
      have hr := reg_lt hι
      cases ι with
      | inc r q' =>
        simp only [RInstr.reg] at hr
        simp only [lfwd, hι] at h
        split_ifs at h with hv
        simp only [Option.some.injEq] at h
        subst h
        rw [(rank_fx (show Valid U (.uJ q) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.uJ q) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      | dec r q₁ q₀ =>
        simp only [RInstr.reg] at hr
        simp only [lfwd, hι, Option.some.injEq] at h
        subst h
        rw [(rank_fx (show Valid U (.uJ q) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.uJ q) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | uB q =>
      simp only [Valid] at hl
      obtain ⟨r, q₁, q₀, hι⟩ := isDec_iff.mp hl.2
      simp only [lfwd, hι, Option.some.injEq] at h
      subst h
      split_ifs with hz
      · rw [(rank_fx (show Valid U (.uJ q) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.uJ q) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.uBX q) from (by simp only [Valid]; exact hl)) _).1,
            (rank_fx (show Valid U (.uBX q) from (by simp only [Valid]; exact hl)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | uJ q =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split_ifs at h with hv
      simp only [Option.some.injEq] at h
      subst h
      rw [(rank_fx (show Valid U (.uR q) from (by simp only [Valid]; omega)) _).1,
          (rank_fx (show Valid U (.uR q) from (by simp only [Valid]; omega)) _).2]
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | uR q =>
      simp only [lfwd, Option.some.injEq] at h
      simp only [Valid] at hl
      subst h
      rw [(rank_fx (show Valid U (.bk q) from (by simp only [Valid]; omega)) _).1,
          (rank_fx (show Valid U (.bk q) from (by simp only [Valid]; omega)) _).2]
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | pE q j =>
      simp only [lfwd, Option.some.injEq] at h
      subst h
      split_ifs with hz
      · rw [(rank_fx (show Valid U (.pG q j) from (by simpa only [Valid] using hl)) _).1,
            (rank_fx (show Valid U (.pG q j) from (by simpa only [Valid] using hl)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.pX q j) from (by simpa only [Valid] using hl)) _).1,
            (rank_fx (show Valid U (.pX q j) from (by simpa only [Valid] using hl)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | pG q j =>
      simp only [lfwd, Option.some.injEq] at h
      subst h
      split_ifs with hz
      · rw [(rank_fx (show Valid U (.pV q j) from (by simpa only [Valid] using hl)) _).1,
            (rank_fx (show Valid U (.pV q j) from (by simpa only [Valid] using hl)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.pG1 q j) from (by simpa only [Valid] using hl)) _).1,
            (rank_fx (show Valid U (.pG1 q j) from (by simpa only [Valid] using hl)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | pG1 q j =>
      simp only [lfwd] at h
      split_ifs at h with hv
      simp only [Option.some.injEq] at h
      subst h
      rw [(rank_fx (show Valid U (.pG2 q j) from (by simpa only [Valid] using hl)) _).1,
          (rank_fx (show Valid U (.pG2 q j) from (by simpa only [Valid] using hl)) _).2]
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | pG2 q j =>
      simp only [lfwd, Option.some.injEq] at h
      subst h
      rw [(rank_fx (show Valid U (.pG q j) from (by simpa only [Valid] using hl)) _).1,
          (rank_fx (show Valid U (.pG q j) from (by simpa only [Valid] using hl)) _).2]
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | pV q c =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split_ifs at h with hc0
      · subst hc0
        simp only [Option.some.injEq] at h
        subst h
        split_ifs with hz
        · rw [(rank_fx (valid_fw0 U (q := q) (by omega)) _).1,
              (rank_fx (valid_fw0 U (q := q) (by omega)) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
        · rw [(rank_fx (show Valid U (.pZ q) from (by simp only [Valid]; omega)) _).1,
              (rank_fx (show Valid U (.pZ q) from (by simp only [Valid]; omega)) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
      · simp only [Option.some.injEq] at h
        subst h
        rw [(rank_fx (show Valid U (.pV q (c - 1)) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.pV q (c - 1)) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | pZ q =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split_ifs at h with hv
      simp only [Option.some.injEq] at h
      subst h
      rw [(rank_fx (show Valid U (.pZ' q) from (by simp only [Valid]; omega)) _).1,
          (rank_fx (show Valid U (.pZ' q) from (by simp only [Valid]; omega)) _).2]
      have e : (v (wC U) - 1) * K U + K U = v (wC U) * K U := by
        rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel hv]
      simp only [wC] at e
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | pZ' q =>
      simp only [lfwd, Option.some.injEq] at h
      simp only [Valid] at hl
      subst h
      rw [(rank_fx (show Valid U (.pV q (K U - 1)) from (by simp only [Valid]; omega)) _).1,
          (rank_fx (show Valid U (.pV q (K U - 1)) from (by simp only [Valid]; omega)) _).2]
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | oQ q c =>
      simp only [lfwd, Option.some.injEq] at h
      subst h
      split_ifs with hz
      · rw [(rank_fx (show Valid U (.oO q c) from (by simpa only [Valid] using hl)) _).1,
            (rank_fx (show Valid U (.oO q c) from (by simpa only [Valid] using hl)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.oQ1 q c) from (by simpa only [Valid] using hl)) _).1,
            (rank_fx (show Valid U (.oQ1 q c) from (by simpa only [Valid] using hl)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | oQ1 q c =>
      simp only [lfwd] at h
      simp only [Valid] at hl
      split_ifs at h with hv hc1 <;> simp only [Option.some.injEq] at h <;> subst h
      · rw [(rank_fx (show Valid U (.oQ q (c + 1)) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.oQ q (c + 1)) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.oQ2 q) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.oQ2 q) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | oQ2 q =>
      simp only [lfwd, Option.some.injEq] at h
      simp only [Valid] at hl
      subst h
      rw [(rank_fx (show Valid U (.oQ q 0) from (by simp only [Valid]; omega)) _).1,
          (rank_fx (show Valid U (.oQ q 0) from (by simp only [Valid]; omega)) _).2]
      have e : (v (wC U) + 1) * K U = v (wC U) * K U + K U := Nat.succ_mul _ _
      simp only [wC] at e
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | oO q c =>
      simp only [lfwd, Option.some.injEq] at h
      simp only [Valid] at hl
      subst h
      split_ifs with hz he
      · rw [(rank_fx (valid_und U he) _).1, (rank_fx (valid_und U he) _).2]
        unfold und
        split_ifs <;> refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.oY q c) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.oY q c) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.oO1 q c) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.oO1 q c) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | oO1 q c =>
      simp only [lfwd] at h
      split_ifs at h with hv
      simp only [Option.some.injEq] at h
      subst h
      rw [(rank_fx (show Valid U (.oO2 q c) from (by simpa only [Valid] using hl)) _).1,
          (rank_fx (show Valid U (.oO2 q c) from (by simpa only [Valid] using hl)) _).2]
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | oO2 q c =>
      simp only [lfwd, Option.some.injEq] at h
      subst h
      rw [(rank_fx (show Valid U (.oO q c) from (by simpa only [Valid] using hl)) _).1,
          (rank_fx (show Valid U (.oO q c) from (by simpa only [Valid] using hl)) _).2]
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | iT i =>
      simp only [lfwd, Option.some.injEq] at h
      simp only [Valid] at hl
      subst h
      split_ifs with hz hi
      · rw [(rank_fx (show Valid U (.iT (i + 1)) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.iT (i + 1)) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_ch (lane := 0) (i := 0) (by omega) _).1,
            (rank_ch (lane := 0) (i := 0) (by omega) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.iX i) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.iX i) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | iE =>
      simp only [lfwd, Option.some.injEq] at h
      subst h
      split_ifs with hz
      · rw [(rank_fx (valid_fw0 U (q := 0) (Nat.zero_le _)) _).1,
            (rank_fx (valid_fw0 U (q := 0) (Nat.zero_le _)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.iEX) from (by simp only [Valid])) _).1,
            (rank_fx (show Valid U (.iEX) from (by simp only [Valid])) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | rT i =>
      simp only [lfwd, Option.some.injEq] at h
      simp only [Valid] at hl
      subst h
      split_ifs with hz hi
      · rw [(rank_fx (show Valid U (.rT (i + 1)) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.rT (i + 1)) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_ch (lane := 3) (i := 0) (by omega) _).1,
            (rank_ch (lane := 3) (i := 0) (by omega) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.rX i) from (by simp only [Valid]; omega)) _).1,
            (rank_fx (show Valid U (.rX i) from (by simp only [Valid]; omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    | rE =>
      simp only [lfwd, Option.some.injEq] at h
      subst h
      rw [(rank_fx (valid_fw0 U (q := 0) (Nat.zero_le _)) _).1,
          (rank_fx (valid_fw0 U (q := 0) (Nat.zero_le _)) _).2]
      refine ⟨?_, Or.inr ?_⟩ <;>
        (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
            (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
            (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
            omega)
    | _ => simp only [lfwd] at h; cases h
  · simp only [Flow.F, fwd_ch U n hlane hc] at h
    rw [(rank_ch hlane v).1, (rank_ch hlane v).2]
    simp only [CValid] at hc
    interval_cases lane
    · simp only [cfwd, Option.some.injEq] at h
      subst h
      split_ifs with hj
      · rw [(rank_ch (lane := 0) (i := j + 1) (by omega) _).1,
            (rank_ch (lane := 0) (i := j + 1) (by omega) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_ch (lane := 1) (i := n) (by omega) _).1,
            (rank_ch (lane := 1) (i := n) (by omega) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    · simp only [cfwd, Option.some.injEq] at h
      subst h
      split_ifs with hz hj
      · rw [(rank_ch (lane := 2) (i := j) (by omega) _).1,
            (rank_ch (lane := 2) (i := j) (by omega) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_fx (show Valid U (.iE) from (by simp only [Valid])) _).1,
            (rank_fx (show Valid U (.iE) from (by simp only [Valid])) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_ch (lane := 1) (i := j - 1) (by omega) _).1,
            (rank_ch (lane := 1) (i := j - 1) (by omega) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    · simp only [cfwd] at h; cases h
    · simp only [cfwd] at h
      split_ifs at h with hv hj <;> simp only [Option.some.injEq] at h <;> subst h
      · rw [(rank_ch (lane := 3) (i := j + 1) (by omega) _).1,
            (rank_ch (lane := 3) (i := j + 1) (by omega) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_ch (lane := 5) (i := 0) (by omega) _).1,
            (rank_ch (lane := 5) (i := 0) (by omega) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    · simp only [cfwd, Option.some.injEq] at h
      subst h
      split_ifs with hj
      · rw [(rank_fx (show Valid U (.rE) from (by simp only [Valid]; rcases hc with h | h <;> omega)) _).1,
            (rank_fx (show Valid U (.rE) from (by simp only [Valid]; rcases hc with h | h <;> omega)) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
      · rw [(rank_ch (lane := 4) (i := j - 1) (by omega) _).1,
            (rank_ch (lane := 4) (i := j - 1) (by omega) _).2]
        refine ⟨?_, Or.inr ?_⟩ <;>
          (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
              (try simp only [rC, tC, hC, wC] at *) <;> (try simp only [Function.update_apply]) <;>
              (try split_ifs) <;> (try simp only [true_and, and_true, true_or, or_true] at *) <;>
              omega)
    · rcases j with _ | j
      · simp only [cfwd, Option.some.injEq] at h
        subst h
        split_ifs with hz
        · rw [(rank_ch (lane := 4) (i := n) (by omega) _).1,
              (rank_ch (lane := 4) (i := n) (by omega) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
        · rw [(rank_ch (lane := 5) (i := 1) (by omega) _).1,
              (rank_ch (lane := 5) (i := 1) (by omega) _).2]
          refine ⟨?_, Or.inr ?_⟩ <;>
            (simp only [rkL, rkL', rkC, rkC', l6_lt, ph, big] <;>
                (try simp only [rC, tC, hC, wC] at *) <;>
                (try simp only [Function.update_apply]) <;> (try split_ifs) <;>
                (try simp only [true_and, and_true, true_or, or_true] at *) <;> omega)
      · simp only [cfwd] at h; cases h
  · simp only [Flow.F, hf] at h; cases h

lemma rank_lt_of_iter {p : ℕ} {c d : FConf} (hp : 0 < p) (h : iter (bennett U n).F p c = some d) :
    rank U n c < rank U n d := by
  induction p generalizing d with
  | zero => omega
  | succ p ih =>
    rw [iter_succ] at h
    cases hc : iter (bennett U n).F p c with
    | none => rw [hc] at h; cases h
    | some e =>
      rw [hc] at h
      have h1 := (step_rank hU0 (q := e.1) (v := e.2) h).1
      rcases Nat.eq_zero_or_pos p with rfl | hp'
      · simp only [iter_zero, Option.some.injEq] at hc
        subst hc
        exact h1
      · exact (ih hp' hc).trans h1

/-- `bennett U n` has no periodic configuration. -/
theorem bennett_not_periodic (c : FConf) : ¬ IsPeriodic (bennett U n).F c := by
  rintro ⟨p, hp, h⟩
  exact lt_irrefl _ (rank_lt_of_iter hU0 hp h)

/-- Every backward run of `bennett U n` stops. -/
theorem stops_B (c : FConf) : Stops (bennett U n).B c := by
  have hW := bennett_wf U n hU0
  induction h : rank U n c using WellFoundedLT.induction generalizing c with
  | ind x ih =>
    subst h
    cases hb : (bennett U n).B c with
    | none => exact ⟨1, by rw [iter_one]; exact hb⟩
    | some c' =>
      have hf := (Flow.F_eq_some_iff hW c' c).mpr hb
      have hlt := (step_rank hU0 (q := c'.1) (v := c'.2) hf).1
      obtain ⟨j, hj⟩ := ih (rank U n c') hlt c' rfl
      exact ⟨j + 1, by rw [iter_succ', hb]; exact hj⟩

/-- Every forward run of `bennett U n` stops or reaches the backward hub of
the start state. -/
theorem stops_or_reach_restart (c : FConf) :
    Stops (bennett U n).F c ∨ ∃ j v, iter (bennett U n).F j c = some (fx U (.bk 0), v) := by
  induction h : rank' U n c using WellFoundedLT.induction generalizing c with
  | ind x ih =>
    subst h
    by_cases hc : c.1 = fx U (.bk 0)
    · exact Or.inr ⟨0, c.2, by rw [iter_zero, ← hc]⟩
    cases hf : (bennett U n).F c with
    | none => exact Or.inl ⟨1, by rw [iter_one]; exact hf⟩
    | some c' =>
      have := (step_rank hU0 (q := c.1) (v := c.2) hf).2
      rcases this with h0 | hlt
      · exact absurd h0 hc
      rcases ih (rank' U n c') hlt c' rfl with ⟨j, hj⟩ | ⟨j, v, hj⟩
      · exact Or.inl ⟨j + 1, by rw [iter_succ', hf]; exact hj⟩
      · exact Or.inr ⟨j + 1, v, by rw [iter_succ', hf]; exact hj⟩

end Bennett

end Collatz.CtCycleFiniteness
