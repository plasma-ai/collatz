/-
Collatz/ModelsComputation/L5511_TerminalCompanionSwitch/Proof.lean -- proof of
claim L5511.

Wiki claim: wiki/theory/models_computation/source_elimination/L5511_terminal_companion_switch
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Number theory: modular exponentiation by kernel-evaluated square and
  multiply (`modPowF_spec`) gives `2^N = 3^24 q + 122091935041`, hence
  `K = 192 q + 83` and `u = 3 u'` with `3 ∤ u'` (`exists_core`, `core_of`);
  the abstract relations among `M = N/3`, `K`, `u'` and `X = 2^N` are the
  structure `Core`, with the sizes of `R` against `X` (`Core.R_lt`,
  `Core.R_gt`).
* The head: the prefixes of claim L5510 with `ell = 10`, `h = 5` give
  `T^36 n = 9 X - 10` and `T^33 m = 9 u' - 1` (`Core.T36`, `Core.T33`); the
  ranks of the first `36` clocks come from the packet phases of claim L5508
  and the odd run of rank `64 u'` (`Core.rank_pre`).
* The negative-ten cycle: `T^3 (8 z - 10) = 9 z - 10` iterated `M` times
  (`W_iter`), every point of a block of rank `4 z - 4 >= 8^M` (`rank_blk`,
  `rank_last`, `Core.cycle_rank`), reaching `3^A - 10` at `N + 36`
  (`Core.src_end`); the companion halves down to `1` (`Core.comp_one`,
  `Core.comp_first`).
* The terminal tail: the two `22`-letter words as one cylinder calculation
  (`T22_src`, `T23_new`); every checkpoint shifted value is `3^o 3^A + e`
  with `0 < |e| < 3^15`, so its `3`-adic valuation is at most `14` and its
  rank at least `(2/3)^14 (x + 1) > R` (`tail_data`, `val_le`, `rank_lower`,
  `Core.tail_pt`, `Core.tail_all`); even checkpoints take the rank of the
  next point.
* The guards: `3^A` modulo `2^22` and `2^23` along the progression
  (`pow3_mod22`, `pow3_mod23`), the rank of `b` (`rank_newB`, `newB_lt`), the
  telescoping boundary `delta_n - delta_b` of the prefix difference, its
  norm and weighted cost (`orbitMass_boundary`, `norm1_orbitMass`,
  `switch_cost`).
-/
import Collatz.ModelsComputation.L5511_TerminalCompanionSwitch.Statement
import Collatz.ModelsComputation.L5510_DoublePacketCompanion.Proof
import Mathlib

namespace Collatz.L5511

/-! ## Modular exponentiation -/

/-- Square-and-multiply with fuel `k`, for kernel evaluation of `b^e % m`. -/
def modPowF (b m : ℕ) : ℕ → ℕ → ℕ
  | 0, _ => 1 % m
  | k + 1, e =>
    if e = 0 then 1 % m else (if e % 2 = 0 then 1 else b) * modPowF b m k (e / 2) ^ 2 % m

theorem modPowF_spec (b m : ℕ) : ∀ k e : ℕ, e < 2 ^ k → modPowF b m k e = b ^ e % m := by
  intro k
  induction k with
  | zero =>
    intro e he
    have : e = 0 := by simpa using he
    subst this
    simp [modPowF]
  | succ k ih =>
    intro e he
    by_cases h0 : e = 0
    · subst h0
      simp [modPowF]
    · have he2 : e / 2 < 2 ^ k := by
        have : 2 ^ (k + 1) = 2 * 2 ^ k := by ring
        omega
      simp only [modPowF, h0, ite_false, ih (e / 2) he2]
      have hb : b ^ e = (if e % 2 = 0 then 1 else b) * (b ^ (e / 2)) ^ 2 := by
        rw [← pow_mul]
        rcases Nat.mod_two_eq_zero_or_one e with h | h
        · simp only [h, ite_true, one_mul]
          congr 1
          omega
        · have : e = 1 + e / 2 * 2 := by omega
          simp only [h, one_ne_zero, ite_false]
          conv_lhs => rw [this]
          rw [pow_add, pow_one]
      rw [hb]
      generalize (if e % 2 = 0 then 1 else b) = c
      rw [Nat.mul_mod, Nat.pow_mod, Nat.mod_mod]
      conv_rhs => rw [Nat.mul_mod, Nat.pow_mod]

theorem two_pow_N0 : 2 ^ 181549864782 % 3 ^ 24 = 122091935041 := by
  have h := modPowF_spec 2 (3 ^ 24) 64 181549864782 (by norm_num)
  rw [← h]
  decide +kernel

theorem two_pow_D : 2 ^ 188286357654 % 3 ^ 24 = 1 := by
  have h := modPowF_spec 2 (3 ^ 24) 64 188286357654 (by norm_num)
  rw [← h]
  decide +kernel


/-! ## The abstract parameters -/

/-- The exact relations among `M = N/3`, `K`, `u' = u/3` and `X = 2^N` that the
proof uses: `X = 8^M`, `3^23 K = 64 X + 17`, `u = 3 u' = (X - 1)/27` with
`3 ∤ u'`, and `K ≡ 2 mod 3`. -/
structure Core (M K u' X : ℕ) : Prop where
  hM : 300 ≤ M
  hX : X = 8 ^ M
  hK : 3 ^ 23 * K = 64 * X + 17
  hu : 81 * u' + 1 = X
  hu3 : ¬ 3 ∣ u'
  hK3 : K % 3 = 2

theorem Core.X_even {M K u' X : ℕ} (h : Core M K u' X) : X % 2 = 0 := by
  rw [h.hX]
  obtain ⟨e, he⟩ : ∃ e, M = e + 1 := ⟨M - 1, by have := h.hM; omega⟩
  rw [he, pow_succ]
  omega

theorem Core.u'_odd {M K u' X : ℕ} (h : Core M K u' X) : u' % 2 = 1 := by
  have := h.X_even
  have := h.hu
  omega

theorem Core.u'_pos {M K u' X : ℕ} (h : Core M K u' X) : 0 < u' := by
  have := h.u'_odd
  omega

theorem Core.K_pos {M K u' X : ℕ} (h : Core M K u' X) : 0 < K := by
  have := h.hK
  have := h.hu
  have := h.u'_pos
  omega

theorem Core.guards {M K u' X : ℕ} (h : Core M K u' X) :
    Collatz.L5510.Guards 10 5 K (3 * u') := by
  have hodd := h.u'_odd
  have hpos := h.u'_pos
  refine ⟨by norm_num, by norm_num, h.K_pos, by omega, by omega, ?_, ?_⟩
  · have hK := h.hK
    have hu := h.hu
    norm_num at hK ⊢
    omega
  · have hK3 := h.hK3
    norm_num
    omega


/-! ## The two prefixes of claim L5510 -/

theorem Core.T36 {M K u' X : ℕ} (h : Core M K u' X) :
    collatzT^[36] (2 ^ 30 * K - 5) = 9 * X - 10 := by
  have h1 := Collatz.L5510.source_prefix h.guards
  have e1 : Collatz.L5510.packetN 10 K = 2 ^ 30 * K - 5 := by
    unfold Collatz.L5510.packetN
    norm_num
  have e3 : Collatz.L5510.Vval 5 (3 * u') = 9 * u' := by
    unfold Collatz.L5510.Vval
    norm_num
    ring
  rw [e1, e3] at h1
  have hu := h.hu
  rw [show 3 * 10 + 5 + 1 = 36 by norm_num] at h1
  rw [h1]
  omega

theorem Core.T33 {M K u' X : ℕ} (h : Core M K u' X) :
    collatzT^[33] (2 ^ 27 * K - 5) = 9 * u' - 1 := by
  have h1 := Collatz.L5510.companion_prefix h.guards
  have hK := h.K_pos
  have e2 : Collatz.L5510.companionM 10 K = 2 ^ 27 * K - 5 := by
    unfold Collatz.L5510.companionM Collatz.L5510.packetN
    norm_num
    omega
  have e3 : Collatz.L5510.Vval 5 (3 * u') = 9 * u' := by
    unfold Collatz.L5510.Vval
    norm_num
    ring
  rw [e2, e3] at h1
  rw [show 3 * 10 + 5 - 2 = 33 by norm_num] at h1
  exact h1

theorem Core.rank_n {M K u' X : ℕ} (h : Core M K u' X) :
    Collatz.L5508.rank (2 ^ 30 * K - 5) = ((2 ^ 30 * K - 5 : ℕ) : ℚ) + 1 := by
  have h1 := Collatz.L5510.rank_n_eq h.guards
  have e1 : Collatz.L5510.packetN 10 K = 2 ^ 30 * K - 5 := by
    unfold Collatz.L5510.packetN
    norm_num
  rw [e1] at h1
  exact h1

theorem Core.rank_m {M K u' X : ℕ} (h : Core M K u' X) :
    Collatz.L5508.rank (2 ^ 27 * K - 5) < ((2 ^ 30 * K - 5 : ℕ) : ℚ) + 1 := by
  have h1 := Collatz.L5510.rank_m_lt (ell := 10) (K := K) (by norm_num) h.K_pos h.guards.2.2.2.2.2.2
  have hK := h.K_pos
  have e1 : Collatz.L5510.packetN 10 K = 2 ^ 30 * K - 5 := by
    unfold Collatz.L5510.packetN
    norm_num
  have e2 : Collatz.L5510.companionM 10 K = 2 ^ 27 * K - 5 := by
    unfold Collatz.L5510.companionM Collatz.L5510.packetN
    norm_num
    omega
  rw [e1, e2] at h1
  exact h1


/-! ## Size of `R` against `X = 2^N` -/

theorem Core.R_lt {M K u' X : ℕ} (h : Core M K u' X) : 2 ^ 30 * K - 5 + 1 < X := by
  have hK := h.hK
  have hKp := h.K_pos
  norm_num at hK ⊢
  omega

theorem Core.R_gt {M K u' X : ℕ} (h : Core M K u' X) : X < 4 * (2 ^ 30 * K - 5 + 1) := by
  have hK := h.hK
  have hKp := h.K_pos
  norm_num at hK ⊢
  omega

theorem Core.X_big {M K u' X : ℕ} (h : Core M K u' X) : 2 ^ 200 ≤ X := by
  rw [h.hX]
  calc 2 ^ 200 ≤ 8 ^ 300 := by decide +kernel
    _ ≤ 8 ^ M := Nat.pow_le_pow_right (by norm_num) h.hM

theorem Core.K_big {M K u' X : ℕ} (h : Core M K u' X) : 2 ^ 20 ≤ K := by
  have hK := h.hK
  have hX := h.X_big
  by_contra hc
  have hc' : K < 2 ^ 20 := by omega
  norm_num at hK hX hc'
  omega

/-! ## The negative-ten cycle -/

theorem block_step {z : ℕ} (hz : 2 ≤ z) : collatzT^[3] (8 * z - 10) = 9 * z - 10 := by
  have e1 : collatzT (8 * z - 10) = 4 * z - 5 := by
    rw [collatzT_of_even (by omega)]; omega
  have e2 : collatzT (4 * z - 5) = 6 * z - 7 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e3 : collatzT (6 * z - 7) = 9 * z - 10 := by
    rw [collatzT_of_odd (by omega)]; omega
  simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
  rw [e1, e2, e3]

/-- The cycle point after `M - k` blocks: `3^(2 + 2 (M-k)) * 2^(3 k) - 10`. -/
def W (M k : ℕ) : ℕ :=
  9 ^ (M - k + 1) * 8 ^ k - 10

theorem W_eq {M a : ℕ} (ha : a + 1 ≤ M) :
    W M (M - a) = 8 * (9 ^ (a + 1) * 8 ^ (M - a - 1)) - 10 := by
  unfold W
  have e1 : M - (M - a) + 1 = a + 1 := by omega
  have e2 : 8 ^ (M - a) = 8 * 8 ^ (M - a - 1) := by
    rw [← pow_succ']; congr 1; omega
  rw [e1, e2]
  congr 1
  ring

theorem W_step {M k : ℕ} (hk : k + 1 ≤ M) : collatzT^[3] (W M (k + 1)) = W M k := by
  have hz : 2 ≤ 9 ^ (M - k) * 8 ^ k := by
    have h9 : 9 ≤ 9 ^ (M - k) := by
      calc 9 = 9 ^ 1 := by norm_num
        _ ≤ 9 ^ (M - k) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h8 : 1 ≤ 8 ^ k := Nat.one_le_pow _ _ (by norm_num)
    nlinarith
  have h1 : W M (k + 1) = 8 * (9 ^ (M - k) * 8 ^ k) - 10 := by
    unfold W
    have e1 : M - (k + 1) + 1 = M - k := by omega
    rw [e1, pow_succ]
    congr 1
    ring
  have h2 : W M k = 9 * (9 ^ (M - k) * 8 ^ k) - 10 := by
    unfold W
    rw [pow_succ]
    congr 1
    ring
  rw [h1, h2]
  exact block_step hz

theorem W_iter (M : ℕ) : ∀ a : ℕ, a ≤ M → collatzT^[3 * a] (W M M) = W M (M - a) := by
  intro a
  induction a with
  | zero => intro _; simp
  | succ a ih =>
    intro ha
    have e : 3 * (a + 1) = 3 + 3 * a := by ring
    rw [e, Function.iterate_add_apply, ih (by omega)]
    have : M - a = (M - (a + 1)) + 1 := by omega
    rw [this]
    exact W_step (by omega)

theorem W_top (M : ℕ) : W M M = 9 * 8 ^ M - 10 := by
  unfold W
  simp

theorem W_bot (M : ℕ) : W M 0 = 3 ^ (2 * M + 2) - 10 := by
  unfold W
  simp only [Nat.sub_zero, pow_zero, mul_one]
  rw [show 2 * M + 2 = 2 * (M + 1) by ring, pow_mul]
  norm_num

/-! ## Ranks along the cycle -/

theorem rank_blk {z : ℕ} (h3 : 3 ∣ z) (hz : 2 ≤ z) :
    Collatz.L5508.rank (8 * z - 10) = ((4 * z - 4 : ℕ) : ℚ) ∧
    Collatz.L5508.rank (4 * z - 5) = ((4 * z - 4 : ℕ) : ℚ) ∧
    Collatz.L5508.rank (6 * z - 7) = ((4 * z - 4 : ℕ) : ℚ) := by
  have h4 : Collatz.L5508.rank (4 * z - 5) = ((4 * z - 4 : ℕ) : ℚ) := by
    have := Collatz.L5508.rank_eq (x := 4 * z - 5) (y := 4 * z - 5) (s := 0) (w := 4 * z - 4)
      (Collatz.L5508.oddPart_of_odd (by omega)) (by omega) (by omega)
    rw [this]
    simp
  refine ⟨?_, h4, ?_⟩
  · have e : 8 * z - 10 = 2 * (4 * z - 5) := by omega
    rw [e, Collatz.L5508.rank_two_mul]
    exact h4
  · have := Collatz.L5508.rank_eq (x := 6 * z - 7) (y := 6 * z - 7) (s := 1) (w := 2 * z - 2)
      (Collatz.L5508.oddPart_of_odd (by omega)) (by omega) (by omega)
    rw [this]
    have e : (4 * z - 4 : ℕ) = (2 * z - 2) * 2 := by omega
    rw [e]
    push_cast
    ring

theorem rank_last {M : ℕ} (hM : 1 ≤ M) :
    Collatz.L5508.rank (9 ^ (M + 1) - 10) = ((4 * 9 ^ M - 4 : ℕ) : ℚ) := by
  have h3 : 3 ∣ 9 ^ M := dvd_pow (by norm_num) (by omega)
  have hodd : 9 ^ M % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
  have h9 : 9 ≤ 9 ^ M := by
    calc 9 = 9 ^ 1 := by norm_num
      _ ≤ 9 ^ M := Nat.pow_le_pow_right (by norm_num) hM
  rw [pow_succ]
  have := Collatz.L5508.rank_eq (x := 9 ^ M * 9 - 10) (y := 9 ^ M * 9 - 10) (s := 2)
    (w := 9 ^ M - 1) (Collatz.L5508.oddPart_of_odd (by omega)) (by omega) (by omega)
  rw [this]
  have e : (4 * 9 ^ M - 4 : ℕ) = (9 ^ M - 1) * 2 ^ 2 := by omega
  rw [e]
  push_cast
  ring


/-! ## Ranks of the first `36` clocks -/

theorem Core.Rq {M K u' X : ℕ} (h : Core M K u' X) :
    ((2 ^ 30 * K - 5 : ℕ) : ℚ) + 1 = (8 : ℚ) ^ 10 * K - 4 := by
  have hK := h.K_big
  have h5 : 5 ≤ 2 ^ 30 * K := by
    norm_num at hK ⊢
    omega
  rw [Nat.cast_sub h5]
  push_cast
  ring

theorem Core.h9 {M K u' X : ℕ} (h : Core M K u' X) : 9 ^ 10 * K = 192 * u' + 3 := by
  have h1 := h.guards.2.2.2.2.2.1
  norm_num at h1 ⊢
  omega

theorem Core.R_le_run {M K u' X : ℕ} (h : Core M K u' X) : 2 ^ 30 * K - 5 + 1 ≤ 64 * u' := by
  have hK := h.hK
  have hu := h.hu
  have hKp := h.K_pos
  norm_num at hK ⊢
  omega

theorem Core.T30 {M K u' X : ℕ} (h : Core M K u' X) :
    collatzT^[30] (2 ^ 30 * K - 5) = 192 * u' - 2 := by
  have e8 : (8 : ℕ) ^ 10 * K = 2 ^ 30 * K := by norm_num
  have h1 : collatzT^[30] (2 ^ 30 * K - 5) = 9 ^ 10 * K - 5 := by
    have := Collatz.L5508.iter_packet 10 K h.K_pos
    rw [e8] at this
    exact this
  rw [h1]
  have h9 := h.h9
  omega


/-- The bound `R = n + 1`, read in ℚ, for `n = 2^30 K - 5`. -/
def Rv (K : ℕ) : ℚ :=
  ((2 ^ 30 * K - 5 : ℕ) : ℚ) + 1

theorem Rv_le {K v : ℕ} (h : 2 ^ 30 * K - 5 + 1 ≤ v) : Rv K ≤ (v : ℚ) := by
  unfold Rv
  have : ((2 ^ 30 * K - 5 + 1 : ℕ) : ℚ) ≤ (v : ℚ) := by exact_mod_cast h
  push_cast at this
  exact this

theorem Core.T31 {M K u' X : ℕ} (h : Core M K u' X) :
    collatzT^[31] (2 ^ 30 * K - 5) = 96 * u' - 1 ∧
    collatzT^[32] (2 ^ 30 * K - 5) = 144 * u' - 1 ∧
    collatzT^[33] (2 ^ 30 * K - 5) = 216 * u' - 1 ∧
    collatzT^[34] (2 ^ 30 * K - 5) = 324 * u' - 1 ∧
    collatzT^[35] (2 ^ 30 * K - 5) = 486 * u' - 1 := by
  have hp := h.u'_pos
  have a1 : collatzT^[31] (2 ^ 30 * K - 5) = 96 * u' - 1 := by
    rw [Function.iterate_succ_apply', h.T30, collatzT_of_even (by omega)]
    omega
  have a2 : collatzT^[32] (2 ^ 30 * K - 5) = 144 * u' - 1 := by
    rw [Function.iterate_succ_apply', a1, collatzT_of_odd (by omega)]
    omega
  have a3 : collatzT^[33] (2 ^ 30 * K - 5) = 216 * u' - 1 := by
    rw [Function.iterate_succ_apply', a2, collatzT_of_odd (by omega)]
    omega
  have a4 : collatzT^[34] (2 ^ 30 * K - 5) = 324 * u' - 1 := by
    rw [Function.iterate_succ_apply', a3, collatzT_of_odd (by omega)]
    omega
  have a5 : collatzT^[35] (2 ^ 30 * K - 5) = 486 * u' - 1 := by
    rw [Function.iterate_succ_apply', a4, collatzT_of_odd (by omega)]
    omega
  exact ⟨a1, a2, a3, a4, a5⟩

/-- The rank of the odd run point `x = c u' - 1` with `x + 1 = 3^s w`. -/
theorem rank_run {u' c s w : ℕ} (hc : c * u' = 3 ^ s * w)
    (hw : ¬ 3 ∣ w) (hodd : (c * u' - 1) % 2 = 1) (hw64 : w * 2 ^ s = 64 * u') :
    Collatz.L5508.rank (c * u' - 1) = ((64 * u' : ℕ) : ℚ) := by
  have hcp : 0 < c * u' := by
    rcases Nat.eq_zero_or_pos (c * u') with h0 | h0
    · rw [h0] at hodd; simp at hodd
    · exact h0
  have := Collatz.L5508.rank_eq (x := c * u' - 1) (y := c * u' - 1) (s := s) (w := w)
    (Collatz.L5508.oddPart_of_odd hodd) (by omega) hw
  rw [this]
  exact_mod_cast hw64

theorem Core.rank_pts {M K u' X : ℕ} (h : Core M K u' X) :
    Collatz.L5508.rank (96 * u' - 1) = ((64 * u' : ℕ) : ℚ) ∧
    Collatz.L5508.rank (144 * u' - 1) = ((64 * u' : ℕ) : ℚ) ∧
    Collatz.L5508.rank (216 * u' - 1) = ((64 * u' : ℕ) : ℚ) ∧
    Collatz.L5508.rank (324 * u' - 1) = ((64 * u' : ℕ) : ℚ) ∧
    Collatz.L5508.rank (486 * u' - 1) = ((64 * u' : ℕ) : ℚ) := by
  have hp := h.u'_pos
  have h3 := h.hu3
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · exact rank_run (s := 1) (w := 32 * u') (by ring) (by omega) (by omega) (by ring)
  · exact rank_run (s := 2) (w := 16 * u') (by ring) (by omega) (by omega) (by ring)
  · exact rank_run (s := 3) (w := 8 * u') (by ring) (by omega) (by omega) (by ring)
  · exact rank_run (s := 4) (w := 4 * u') (by ring) (by omega) (by omega) (by ring)
  · exact rank_run (s := 5) (w := 2 * u') (by ring) (by omega) (by omega) (by ring)

theorem Core.rank_pre {M K u' X : ℕ} (h : Core M K u' X) :
    ∀ i : ℕ, i < 36 → Rv K ≤ Collatz.L5508.rank (collatzT^[i] (2 ^ 30 * K - 5)) := by
  intro i hi
  have hn : 3 ∣ 8 ^ 10 * K - 5 := h.guards.2.2.2.2.2.2
  have e8 : (8 : ℕ) ^ 10 * K = 2 ^ 30 * K := by norm_num
  have hRun := Rv_le h.R_le_run
  have hP : ∀ j : ℕ, j ≤ 10 →
      Rv K ≤ Collatz.L5508.rank (collatzT^[3 * j] (2 ^ 30 * K - 5)) := by
    intro j hj
    rcases Nat.lt_or_ge j 10 with hjl | hjl
    · obtain ⟨z, hge, hz0, hz3, h0, -, -, -⟩ := Collatz.L5508.phase h.K_pos hn hjl
      rw [e8] at h0
      rw [h0, Collatz.L5508.rank_phase_zero hz0 hz3]
      unfold Rv
      rw [h.Rq]
      exact Collatz.L5508.phase_ge hz0 hge
    · obtain rfl : j = 10 := by omega
      rw [show 3 * 10 = 30 by norm_num, h.T30]
      have e : 192 * u' - 2 = 2 * (96 * u' - 1) := by have := h.u'_pos; omega
      rw [e, Collatz.L5508.rank_two_mul, h.rank_pts.1]
      exact hRun
  by_cases hi30 : i < 30
  · obtain ⟨j, r, hr, rfl⟩ : ∃ j r, r < 3 ∧ i = 3 * j + r := ⟨i / 3, i % 3, by omega, by omega⟩
    have hj : j < 10 := by omega
    obtain ⟨z, hge, hz0, hz3, h0, h1, h2, h3⟩ := Collatz.L5508.phase h.K_pos hn hj
    rw [e8] at h0 h1 h2 h3
    interval_cases r
    · exact hP j hj.le
    · rw [h1, Collatz.L5508.rank_phase_one hz0 hz3]
      unfold Rv
      rw [h.Rq]
      exact Collatz.L5508.phase_ge hz0 hge
    · rw [h2]
      have e : 18 * z - 10 = 2 * (9 * z - 5) := by omega
      rw [e, Collatz.L5508.rank_two_mul]
      have := hP (j + 1) (by omega)
      rw [show 3 * (j + 1) = 3 * j + 3 by ring, h3] at this
      exact this
  · obtain ⟨k, rfl⟩ : ∃ k, i = 30 + k := ⟨i - 30, by omega⟩
    obtain ⟨t1, t2, t3, t4, t5⟩ := h.T31
    obtain ⟨r1, r2, r3, r4, r5⟩ := h.rank_pts
    have hk : k < 6 := by omega
    interval_cases k
    · exact hP 10 le_rfl
    · rw [t1, r1]; exact hRun
    · rw [t2, r2]; exact hRun
    · rw [t3, r3]; exact hRun
    · rw [t4, r4]; exact hRun
    · rw [t5, r5]; exact hRun


/-! ## The source along the negative-ten cycle -/

theorem Core.W_start {M K u' X : ℕ} (h : Core M K u' X) : W M M = 9 * X - 10 := by
  rw [W_top, h.hX]

theorem Core.T_end {M K u' X : ℕ} (h : Core M K u' X) :
    collatzT^[3 * M] (9 * X - 10) = 3 ^ (2 * M + 2) - 10 := by
  rw [← h.W_start, W_iter M M le_rfl, Nat.sub_self, W_bot]

theorem Core.cycle_rank {M K u' X : ℕ} (h : Core M K u' X) :
    ∀ i : ℕ, i ≤ 3 * M → Rv K ≤ Collatz.L5508.rank (collatzT^[i] (9 * X - 10)) := by
  intro i hi
  have hR := h.R_lt
  have hXb := h.X_big
  obtain ⟨a, r, hr, rfl⟩ : ∃ a r, r < 3 ∧ i = r + 3 * a := ⟨i / 3, i % 3, by omega, by omega⟩
  rw [Function.iterate_add_apply]
  rcases Nat.lt_or_ge a M with ha | ha
  · have hW := W_iter M a ha.le
    rw [← h.W_start, hW, W_eq ha]
    set z := 9 ^ (a + 1) * 8 ^ (M - a - 1) with hz
    have hz3 : 3 ∣ z := Dvd.dvd.mul_right (dvd_pow (by norm_num) (by omega)) _
    have hXz : X ≤ z := by
      have e : 8 ^ M = 8 ^ (a + 1) * 8 ^ (M - a - 1) := by
        rw [← pow_add]; congr 1; omega
      rw [h.hX, e, hz]
      exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) _)
    have hz2 : 2 ≤ z := by omega
    have hb := rank_blk hz3 hz2
    have hle : 2 ^ 30 * K - 5 + 1 ≤ 4 * z - 4 := by omega
    have e1 : collatzT (8 * z - 10) = 4 * z - 5 := by
      rw [collatzT_of_even (by omega)]; omega
    have e2 : collatzT (4 * z - 5) = 6 * z - 7 := by
      rw [collatzT_of_odd (by omega)]; omega
    interval_cases r
    · simp only [Function.iterate_zero, id]
      rw [hb.1]
      exact Rv_le hle
    · simp only [Function.iterate_one]
      rw [e1, hb.2.1]
      exact Rv_le hle
    · simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
      rw [e1, e2, hb.2.2]
      exact Rv_le hle
  · have haM : a = M := by omega
    rw [haM]
    obtain rfl : r = 0 := by omega
    simp only [Function.iterate_zero, id]
    rw [h.T_end, show 2 * M + 2 = 2 * (M + 1) by ring, pow_mul]
    norm_num
    rw [rank_last (by have := h.hM; omega)]
    apply Rv_le
    have h89 : 8 ^ M ≤ 9 ^ M := Nat.pow_le_pow_left (by norm_num) M
    rw [h.hX] at hR hXb
    omega


theorem Core.src_rank {M K u' X : ℕ} (h : Core M K u' X) :
    ∀ i : ℕ, i ≤ 3 * M + 36 → Rv K ≤ Collatz.L5508.rank (collatzT^[i] (2 ^ 30 * K - 5)) := by
  intro i hi
  rcases Nat.lt_or_ge i 36 with h36 | h36
  · exact h.rank_pre i h36
  · obtain ⟨k, rfl⟩ : ∃ k, i = k + 36 := ⟨i - 36, by omega⟩
    rw [Function.iterate_add_apply, h.T36]
    exact h.cycle_rank k (by omega)

theorem Core.src_end {M K u' X : ℕ} (h : Core M K u' X) :
    collatzT^[3 * M + 36] (2 ^ 30 * K - 5) = 3 ^ (2 * M + 2) - 10 := by
  rw [Function.iterate_add_apply, h.T36]
  exact h.T_end

/-! ## The companion -/

theorem iter_pow2 : ∀ k e : ℕ, k ≤ e → collatzT^[k] (2 ^ e) = 2 ^ (e - k) := by
  intro k
  induction k with
  | zero => intro e _; simp
  | succ k ih =>
    intro e he
    obtain ⟨e', rfl⟩ : ∃ e', e = e' + 1 := ⟨e - 1, by omega⟩
    rw [Function.iterate_succ_apply, collatzT_of_even (by rw [pow_succ]; omega),
      show 2 ^ (e' + 1) / 2 = 2 ^ e' by rw [pow_succ]; omega, ih e' (by omega)]
    congr 1
    omega

theorem T_le (x : ℕ) : x ≤ 2 * collatzT x := by
  by_cases hx : x % 2 = 0
  · rw [collatzT_of_even hx]; omega
  · rw [collatzT_of_odd (by omega)]; omega

theorem iter_ge (x : ℕ) : ∀ i : ℕ, x ≤ 2 ^ i * collatzT^[i] x := by
  intro i
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply', pow_succ]
    have := T_le (collatzT^[i] x)
    calc x ≤ 2 ^ i * collatzT^[i] x := ih
      _ ≤ 2 ^ i * (2 * collatzT (collatzT^[i] x)) := Nat.mul_le_mul_left _ this
      _ = 2 ^ i * 2 * collatzT (collatzT^[i] x) := by ring

theorem Core.T36m {M K u' X : ℕ} (h : Core M K u' X) :
    collatzT^[36] (2 ^ 27 * K - 5) = 8 ^ (M - 1) := by
  have hM := h.hM
  have hZ : 8 * 8 ^ (M - 1) = X := by
    rw [h.hX, ← pow_succ']; congr 1; omega
  have hu := h.hu
  obtain ⟨s, hs⟩ : ∃ s, u' = 8 * s + 7 := ⟨u' / 8, by omega⟩
  have e1 : collatzT (9 * u' - 1) = 36 * s + 31 := by
    rw [collatzT_of_even (by omega)]; omega
  have e2 : collatzT (36 * s + 31) = 54 * s + 47 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e3 : collatzT (54 * s + 47) = 81 * s + 71 := by
    rw [collatzT_of_odd (by omega)]; omega
  rw [show 36 = 3 + 33 by norm_num, Function.iterate_add_apply, h.T33]
  simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
  rw [e1, e2, e3]
  omega

theorem Core.comp_one {M K u' X : ℕ} (h : Core M K u' X) :
    collatzT^[3 * M + 33] (2 ^ 27 * K - 5) = 1 := by
  have hM := h.hM
  rw [show 3 * M + 33 = (3 * (M - 1)) + 36 by omega, Function.iterate_add_apply, h.T36m,
    show (8 : ℕ) ^ (M - 1) = 2 ^ (3 * (M - 1)) by rw [pow_mul]; norm_num,
    iter_pow2 _ _ le_rfl]
  simp

theorem Core.comp_first {M K u' X : ℕ} (h : Core M K u' X) :
    ∀ i : ℕ, i < 3 * M + 33 → collatzT^[i] (2 ^ 27 * K - 5) ≠ 1 := by
  intro i hi
  have hM := h.hM
  rcases Nat.lt_or_ge i 36 with h36 | h36
  · intro h1
    have hg := iter_ge (2 ^ 27 * K - 5) i
    rw [h1] at hg
    have hK := h.K_big
    have h2i : 2 ^ i ≤ 2 ^ 36 := Nat.pow_le_pow_right (by norm_num) h36.le
    norm_num at hK h2i hg
    omega
  · obtain ⟨k, rfl⟩ : ∃ k, i = k + 36 := ⟨i - 36, by omega⟩
    rw [Function.iterate_add_apply, h.T36m,
      show (8 : ℕ) ^ (M - 1) = 2 ^ (3 * (M - 1)) by rw [pow_mul]; norm_num,
      iter_pow2 _ _ (by omega)]
    intro h1
    have := Nat.pow_eq_one.mp h1
    omega


/-! ## The terminal tail: rank bounds -/

theorem big_pow : ∀ M : ℕ, 300 ≤ M → 2 ^ 12 * 3 ^ 16 * 8 ^ M < 9 ^ M := by
  intro M hM
  induction M, hM using Nat.le_induction with
  | base => decide +kernel
  | succ M hM ih =>
    rw [pow_succ, pow_succ]
    omega

theorem tail_data : ∀ i : ℕ, i ≤ 22 →
    2 ^ i * (collatzT^[i] 2488111 + 1) ≠ 3 ^ Collatz.L5510.oddCount 2488111 i * 2488121 ∧
    2 ^ i * (collatzT^[i] 2488111 + 1) <
      3 ^ Collatz.L5510.oddCount 2488111 i * 2488121 + 3 ^ 15 ∧
    3 ^ Collatz.L5510.oddCount 2488111 i * 2488121 <
      2 ^ i * (collatzT^[i] 2488111 + 1) + 3 ^ 15 := by
  decide +kernel

theorem val_le {x i o Y E F : ℕ} (hx : 2 ^ i * (x + 1) + F = 3 ^ o * Y + E) (hY : 3 ^ 15 ∣ Y)
    (hne : E ≠ F) (h1 : E < F + 3 ^ 15) (h2 : F < E + 3 ^ 15) :
    padicValNat 3 (x + 1) ≤ 14 := by
  by_contra hv
  have hv := not_le.mp hv
  have hd : 3 ^ 15 ∣ x + 1 := (padicValNat_dvd_iff_le (by omega)).mpr (by omega)
  obtain ⟨c, hc⟩ := hd
  obtain ⟨d, hd'⟩ := hY
  have hz : ((E : ℤ) - F) = 3 ^ 15 * (2 ^ i * c - 3 ^ o * d) := by
    have h0 : (2 : ℤ) ^ i * (x + 1) + F = 3 ^ o * Y + E := by exact_mod_cast hx
    have hc' : ((x : ℤ) + 1) = 3 ^ 15 * c := by exact_mod_cast hc
    have hd'' : (Y : ℤ) = 3 ^ 15 * d := by exact_mod_cast hd'
    rw [hc', hd''] at h0
    linear_combination (-1 : ℤ) * h0
  have hz0 : (E : ℤ) - F = 0 :=
    Int.eq_zero_of_abs_lt_dvd ⟨_, hz⟩ (abs_lt.mpr ⟨by omega, by omega⟩)
  omega

theorem rank_lower {x : ℕ} (hodd : x % 2 = 1) (hv : padicValNat 3 (x + 1) ≤ 14) :
    (2 : ℚ) ^ 14 * (x + 1) ≤ 3 ^ 14 * Collatz.L5508.rank x := by
  unfold Collatz.L5508.rank
  rw [Collatz.L5508.oddPart_of_odd hodd]
  have h : (2 / 3 : ℚ) ^ 14 ≤ (2 / 3) ^ padicValNat 3 (x + 1) :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) hv
  have hx : (0 : ℚ) ≤ x + 1 := by positivity
  have := mul_le_mul_of_nonneg_left h hx
  push_cast
  calc (2 : ℚ) ^ 14 * ((x : ℚ) + 1) = 3 ^ 14 * (((x : ℚ) + 1) * (2 / 3) ^ 14) := by ring
    _ ≤ 3 ^ 14 * (((x : ℚ) + 1) * (2 / 3) ^ padicValNat 3 (x + 1)) := by linarith


theorem tail_arith {Rn Y x P Q E F B8 B9 : ℕ} (key : P + F = Q + E) (h2 : F < E + 3 ^ 15)
    (hY3 : Y ≤ Q) (h22 : P ≤ 2 ^ 22 * (x + 1)) (hbig : 2 ^ 12 * 3 ^ 16 * B8 < B9)
    (hY9 : Y = 9 * B9) (hR : Rn < B8) : 3 ^ 14 * Rn < 2 ^ 14 * (x + 1) := by
  norm_num at *
  omega

theorem Core.tail_pt {M K u' X Y t : ℕ} (h : Core M K u' X) (hY : Y = 3 ^ (2 * M + 2))
    (hYt : Y = 2 ^ 22 * t + 2488121) (i : ℕ) (hi : i ≤ 22)
    (hodd : collatzT^[i] (Y - 10) % 2 = 1) :
    Rv K < Collatz.L5508.rank (collatzT^[i] (Y - 10)) := by
  have hc : Y - 10 = 2 ^ 22 * t + 2488111 := by omega
  rw [hc] at hodd ⊢
  have hx := Collatz.L5510.tail_iter 22 2488111 t i hi
  obtain ⟨hne, h1, h2⟩ := tail_data i hi
  set x := collatzT^[i] (2 ^ 22 * t + 2488111) with hxdef
  set o := Collatz.L5510.oddCount 2488111 i with ho
  set d := collatzT^[i] 2488111 with hd
  have h315 : 3 ^ 15 ∣ Y := by
    rw [hY]; exact pow_dvd_pow 3 (by have := h.hM; omega)
  have key : 2 ^ i * (x + 1) + 3 ^ o * 2488121 = 3 ^ o * Y + 2 ^ i * (d + 1) := by
    rw [hx, hYt]
    rw [show (2 : ℕ) ^ 22 = 2 ^ i * 2 ^ (22 - i) by rw [← pow_add]; congr 1; omega]
    ring
  have hv := val_le key h315 hne h1 h2
  have hl := rank_lower hodd hv
  have hY3 : Y ≤ 3 ^ o * Y := Nat.le_mul_of_pos_left _ (by positivity)
  have h22 : 2 ^ i * (x + 1) ≤ 2 ^ 22 * (x + 1) :=
    Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) hi)
  have hbig := big_pow M h.hM
  have hY9 : Y = 9 * 9 ^ M := by
    rw [hY, show 2 * M + 2 = 2 * M + 1 + 1 by ring, pow_succ, pow_succ, pow_mul]
    norm_num
    ring
  have hR := h.R_lt
  rw [h.hX] at hR
  have hN : 3 ^ 14 * (2 ^ 30 * K - 5 + 1) < 2 ^ 14 * (x + 1) :=
    tail_arith key h2 hY3 h22 hbig hY9 hR
  have hq : (3 : ℚ) ^ 14 * Rv K < 2 ^ 14 * ((x : ℚ) + 1) := by
    unfold Rv
    have : ((3 ^ 14 * (2 ^ 30 * K - 5 + 1) : ℕ) : ℚ) < ((2 ^ 14 * (x + 1) : ℕ) : ℚ) := by
      exact_mod_cast hN
    push_cast at this ⊢
    exact this
  have : (3 : ℚ) ^ 14 * Rv K < 3 ^ 14 * Collatz.L5508.rank x := by linarith
  exact lt_of_mul_lt_mul_left this (by positivity)


theorem Core.tail_all {M K u' X Y t : ℕ} (h : Core M K u' X) (hY : Y = 3 ^ (2 * M + 2))
    (hYt : Y = 2 ^ 22 * t + 2488121) :
    ∀ i : ℕ, i ≤ 21 → Rv K < Collatz.L5508.rank (collatzT^[i] (Y - 10)) := by
  have hc : Y - 10 = 2 ^ 22 * t + 2488111 := by omega
  have hpar : ∀ i : ℕ, i < 22 →
      collatzT^[i] (Y - 10) % 2 = collatzT^[i] 2488111 % 2 := by
    intro i hi
    rw [hc]
    exact Collatz.L5510.tail_par 22 2488111 t i hi
  have h21 : collatzT^[21] 2488111 % 2 = 1 := by decide +kernel
  have key : ∀ k i : ℕ, i + k = 21 →
      Rv K < Collatz.L5508.rank (collatzT^[i] (Y - 10)) := by
    intro k
    induction k with
    | zero =>
      intro i hi
      obtain rfl : i = 21 := by omega
      exact h.tail_pt hY hYt 21 (by norm_num) (by rw [hpar 21 (by norm_num)]; exact h21)
    | succ k ih =>
      intro i hi
      by_cases hodd : collatzT^[i] 2488111 % 2 = 1
      · exact h.tail_pt hY hYt i (by omega) (by rw [hpar i (by omega)]; exact hodd)
      · have hev : collatzT^[i] (Y - 10) % 2 = 0 := by
          rw [hpar i (by omega)]; omega
        have e : collatzT^[i] (Y - 10) = 2 * collatzT^[i + 1] (Y - 10) := by
          rw [Function.iterate_succ_apply', collatzT_of_even hev]; omega
        rw [e, Collatz.L5508.rank_two_mul]
        exact ih (i + 1) (by omega)
  intro i hi
  exact key (21 - i) i (by omega)

theorem T22_src {Y t : ℕ} (hYt : Y = 2 ^ 22 * t + 2488121) :
    collatzT^[22] (Y - 10) = 3 ^ 13 * t + 945776 := by
  have hc : Y - 10 = 2 ^ 22 * t + 2488111 := by omega
  rw [hc, Collatz.L5510.tail_iter 22 2488111 t 22 le_rfl]
  have hd : Collatz.L5510.oddCount 2488111 22 = 13 ∧ collatzT^[22] 2488111 = 945776 := by
    decide +kernel
  rw [hd.1, hd.2]
  simp

theorem T23_new {Y t : ℕ} (hYt : Y = 2 ^ 22 * t + 2488121) :
    collatzT^[23] (18 * Y - 1) = 3 ^ 13 * t + 945776 := by
  have h1 : collatzT (18 * Y - 1) = 27 * Y - 1 := by
    rw [collatzT_of_odd (by omega)]; omega
  have hc : 27 * Y - 1 = 2 ^ 22 * (27 * t) + 67179266 := by omega
  rw [show 23 = 22 + 1 from rfl, Function.iterate_succ_apply, h1, hc,
    Collatz.L5510.tail_iter 22 67179266 (27 * t) 22 le_rfl]
  have hd : Collatz.L5510.oddCount 67179266 22 = 10 ∧ collatzT^[22] 67179266 = 945776 := by
    decide +kernel
  rw [hd.1, hd.2]
  simp
  ring


/-! ## The parameter progression -/

/-- `M = N/3` along the progression. -/
def Mj (j : ℕ) : ℕ :=
  60516621594 + 62762119218 * j

theorem Nj_eq (j : ℕ) : Nj j = 3 * Mj j := by
  unfold Nj Mj
  omega

theorem Aj_eq (j : ℕ) : Aj j = 2 * Mj j + 2 := by
  unfold Aj
  rw [Nj_eq]
  omega

theorem two_pow_Nj (j : ℕ) : 2 ^ Nj j % 3 ^ 24 = 122091935041 := by
  have h1 : (2 ^ 188286357654) ^ j % 3 ^ 24 = 1 := by
    rw [Nat.pow_mod, two_pow_D]
    simp
  have e : Nj j = 181549864782 + 188286357654 * j := rfl
  rw [e, pow_add, pow_mul, Nat.mul_mod, h1, two_pow_N0]
  norm_num

theorem exists_core (j : ℕ) :
    ∃ q : ℕ, 2 ^ Nj j = 3 ^ 24 * q + 122091935041 := by
  refine ⟨2 ^ Nj j / 3 ^ 24, ?_⟩
  have h := Nat.div_add_mod (2 ^ Nj j) (3 ^ 24)
  rw [two_pow_Nj] at h
  omega

theorem Kj_eq {j q : ℕ} (hq : 2 ^ Nj j = 3 ^ 24 * q + 122091935041) :
    Kj j = 192 * q + 83 := by
  have h : 2 ^ (Nj j + 6) + 17 = 3 ^ 23 * (192 * q + 83) := by
    rw [pow_add, hq]
    omega
  unfold Kj
  rw [h, Nat.mul_div_cancel_left _ (by positivity)]

theorem core_of {j q : ℕ} (hq : 2 ^ Nj j = 3 ^ 24 * q + 122091935041) :
    Core (Mj j) (Kj j) (3 ^ 20 * q + 1507307840) (2 ^ Nj j) := by
  have hK := Kj_eq hq
  refine ⟨by unfold Mj; omega, ?_, ?_, ?_, ?_, ?_⟩
  · rw [Nj_eq, pow_mul]; norm_num
  · rw [hK, hq]; omega
  · rw [hq]; omega
  · omega
  · omega


/-! ## The labels and the deadline -/

theorem labels_thm : labels := by
  intro j
  obtain ⟨q, hq⟩ := exists_core j
  have hc := core_of hq
  refine ⟨?_, ⟨192 * q + 83, ?_⟩, ?_⟩
  · rw [Nj_eq]
    exact ⟨2 * Mj j, by ring⟩
  · rw [pow_add, hq]
    omega
  · have := hc.K_big
    norm_num at this ⊢
    omega

theorem deadline_thm : deadline := by
  intro j
  obtain ⟨q, hq⟩ := exists_core j
  have hc := core_of hq
  refine ⟨hc.rank_m, ?_, ?_, ?_, ?_⟩
  · unfold compM
    rw [Nj_eq]
    exact hc.comp_one
  · intro i hi
    unfold compM
    rw [Nj_eq] at hi
    exact hc.comp_first i hi
  · unfold origN
    rw [Nj_eq, Aj_eq]
    exact hc.src_end
  · intro i hi
    rw [Nj_eq] at hi
    exact hc.src_rank i hi


/-! ## The signed boundary and its norm -/

/-- The point masses of the first `a` points of the `T`-orbit of `x`. -/
noncomputable def orbitMass (x a : ℕ) : ℕ →₀ ℤ :=
  ∑ i ∈ Finset.range a, Finsupp.single (collatzT^[i] x) (1 : ℤ)

theorem orbitMass_boundary (x a : ℕ) :
    orbitMass x a - Finsupp.mapDomain collatzT (orbitMass x a) =
      Finsupp.single x 1 - Finsupp.single (collatzT^[a] x) 1 := by
  unfold orbitMass
  rw [Finsupp.mapDomain_finsetSum]
  simp only [Finsupp.mapDomain_single]
  rw [← Finset.sum_sub_distrib]
  have := Finset.sum_range_sub' (fun i => Finsupp.single (collatzT^[i] x) (1 : ℤ)) a
  simp only [Function.iterate_succ_apply', Function.iterate_zero, id] at this ⊢
  exact this

theorem norm1_add_le (F G : ℕ →₀ ℤ) : norm1 (F + G) ≤ norm1 F + norm1 G := by
  unfold norm1
  have hsub : (F + G).support ⊆ F.support ∪ G.support := Finsupp.support_add
  calc ∑ x ∈ (F + G).support, ((F + G) x).natAbs
      ≤ ∑ x ∈ (F + G).support, ((F x).natAbs + (G x).natAbs) :=
        Finset.sum_le_sum (fun x _ => by simpa using Int.natAbs_add_le (F x) (G x))
    _ ≤ ∑ x ∈ F.support ∪ G.support, ((F x).natAbs + (G x).natAbs) :=
        Finset.sum_le_sum_of_subset hsub
    _ = ∑ x ∈ F.support ∪ G.support, (F x).natAbs + ∑ x ∈ F.support ∪ G.support, (G x).natAbs :=
        Finset.sum_add_distrib
    _ = ∑ x ∈ F.support, (F x).natAbs + ∑ x ∈ G.support, (G x).natAbs := by
        congr 1
        · symm
          exact Finset.sum_subset Finset.subset_union_left
            (fun x _ hx => by simp [Finsupp.notMem_support_iff.mp hx])
        · symm
          exact Finset.sum_subset Finset.subset_union_right
            (fun x _ hx => by simp [Finsupp.notMem_support_iff.mp hx])

theorem norm1_neg (F : ℕ →₀ ℤ) : norm1 (-F) = norm1 F := by
  unfold norm1
  simp [Finsupp.support_neg]

theorem norm1_single (x : ℕ) : norm1 (Finsupp.single x (1 : ℤ)) = 1 := by
  unfold norm1
  simp

theorem norm1_orbitMass (x : ℕ) : ∀ a : ℕ, norm1 (orbitMass x a) ≤ a := by
  intro a
  induction a with
  | zero => simp [orbitMass, norm1]
  | succ a ih =>
    have : orbitMass x (a + 1) = orbitMass x a + Finsupp.single (collatzT^[a] x) 1 := by
      unfold orbitMass
      rw [Finset.sum_range_succ]
    rw [this]
    calc norm1 (orbitMass x a + Finsupp.single (collatzT^[a] x) 1)
        ≤ norm1 (orbitMass x a) + norm1 (Finsupp.single (collatzT^[a] x) 1) := norm1_add_le _ _
      _ ≤ a + 1 := by rw [norm1_single]; omega

theorem norm1_sub_le (F G : ℕ →₀ ℤ) : norm1 (F - G) ≤ norm1 F + norm1 G := by
  rw [sub_eq_add_neg]
  calc norm1 (F + -G) ≤ norm1 F + norm1 (-G) := norm1_add_le _ _
    _ = norm1 F + norm1 G := by rw [norm1_neg]


/-! ## The residues of `3^A` -/

theorem pow3_22 : 3 ^ (2 ^ 20) % 2 ^ 22 = 1 := by
  rw [← modPowF_spec 3 (2 ^ 22) 21 (2 ^ 20) (by norm_num)]
  decide +kernel

theorem pow3_A1 : 3 ^ 2380469535038 % 2 ^ 22 = 2488121 := by
  rw [← modPowF_spec 3 (2 ^ 22) 42 2380469535038 (by norm_num)]
  decide +kernel

theorem pow3_23 : 3 ^ (2 ^ 21) % 2 ^ 23 = 1 := by
  rw [← modPowF_spec 3 (2 ^ 23) 22 (2 ^ 21) (by norm_num)]
  decide +kernel

theorem pow3_A2 : 3 ^ 32907806430101822 % 2 ^ 23 = 6682425 := by
  rw [← modPowF_spec 3 (2 ^ 23) 56 32907806430101822 (by norm_num)]
  decide +kernel

theorem pow3_mod22 (w : ℕ) : 3 ^ (2380469535038 + 2 ^ 20 * w) % 2 ^ 22 = 2488121 := by
  have e : (3 ^ (2 ^ 20)) ^ w % 2 ^ 22 = 1 := by
    rw [Nat.pow_mod, pow3_22]
    simp
  rw [pow_add, pow_mul, Nat.mul_mod, e, pow3_A1]
  norm_num

theorem pow3_mod23 (w : ℕ) : 3 ^ (32907806430101822 + 2 ^ 21 * w) % 2 ^ 23 = 6682425 := by
  have e : (3 ^ (2 ^ 21)) ^ w % 2 ^ 23 = 1 := by
    rw [Nat.pow_mod, pow3_23]
    simp
  rw [pow_add, pow_mul, Nat.mul_mod, e, pow3_A2]
  norm_num


/-! ## The terminal switch -/

theorem src58 (j : ℕ) :
    collatzT^[Nj j + 58] (origN j) = collatzT^[22] (3 ^ Aj j - 10) := by
  obtain ⟨q, hq⟩ := exists_core j
  have hc := core_of hq
  have e := hc.src_end
  rw [Nj_eq, Aj_eq, show 3 * Mj j + 58 = 22 + (3 * Mj j + 36) by ring,
    Function.iterate_add_apply]
  unfold origN
  rw [e]

theorem exists_t (j : ℕ) (hj : j % 2 ^ 18 = 18) :
    ∃ t : ℕ, 3 ^ Aj j = 2 ^ 22 * t + 2488121 := by
  obtain ⟨s, hs⟩ : ∃ s, j = 18 + 2 ^ 18 * s := ⟨j / 2 ^ 18, by omega⟩
  have hA : Aj j = 2380469535038 + 2 ^ 20 * (31381059609 * s) := by
    rw [Aj_eq]
    unfold Mj
    omega
  have h22 : 3 ^ Aj j % 2 ^ 22 = 2488121 := by
    rw [hA]
    exact pow3_mod22 _
  exact ⟨3 ^ Aj j / 2 ^ 22, by have := Nat.div_add_mod (3 ^ Aj j) (2 ^ 22); omega⟩

theorem exists_mod23 (j : ℕ) (hj : j % 2 ^ 19 = 262162) :
    3 ^ Aj j % 2 ^ 23 = 6682425 := by
  obtain ⟨s, hs⟩ : ∃ s, j = 262162 + 2 ^ 19 * s := ⟨j / 2 ^ 19, by omega⟩
  have hA : Aj j = 32907806430101822 + 2 ^ 21 * (31381059609 * s) := by
    rw [Aj_eq]
    unfold Mj
    omega
  rw [hA]
  exact pow3_mod23 _

theorem newB_eq (j : ℕ) : newB j = 18 * 3 ^ Aj j - 1 := by
  unfold newB
  rw [pow_add]
  omega

theorem rank_newB (j : ℕ) :
    Collatz.L5508.rank (newB j) = (2 : ℚ) ^ (Aj j + 3) := by
  have hpos : 0 < 3 ^ (Aj j + 2) := by positivity
  have hodd : newB j % 2 = 1 := by
    unfold newB
    omega
  have := Collatz.L5508.rank_eq (x := newB j) (y := newB j) (s := Aj j + 2) (w := 2)
    (Collatz.L5508.oddPart_of_odd hodd) (by unfold newB; omega) (by omega)
  rw [this]
  push_cast
  ring

theorem newB_lt (j : ℕ) : (2 : ℚ) ^ (Aj j + 3) < rankR j := by
  obtain ⟨q, hq⟩ := exists_core j
  have hc := core_of hq
  have hR := hc.R_gt
  have hM := hc.hM
  have e1 : 2 ^ (Aj j + 3) = 32 * 4 ^ Mj j := by
    rw [Aj_eq, show 2 * Mj j + 2 + 3 = 2 * Mj j + 5 by ring, pow_add, pow_mul]
    norm_num
    ring
  have e2 : 2 ^ Nj j = 2 ^ Mj j * 4 ^ Mj j := by
    rw [Nj_eq, pow_mul, show (2 : ℕ) ^ 3 = 2 * 4 by norm_num, mul_pow]
  have h256 : 256 ≤ 2 ^ Mj j := by
    calc 256 = 2 ^ 8 := by norm_num
      _ ≤ 2 ^ Mj j := Nat.pow_le_pow_right (by norm_num) (by omega)
  have h4 : 0 < 4 ^ Mj j := by positivity
  have hlt : 2 ^ (Aj j + 3) < 2 ^ 30 * Kj j - 5 + 1 := by
    have : 256 * 4 ^ Mj j ≤ 2 ^ Mj j * 4 ^ Mj j := Nat.mul_le_mul_right _ h256
    rw [e2] at hR
    omega
  show (2 : ℚ) ^ (Aj j + 3) < ((2 ^ 30 * Kj j - 5 : ℕ) : ℚ) + 1
  exact_mod_cast hlt


theorem switch_cost (j : ℕ) (hn : norm1 (prefixDiff j) ≤ Nj j + 81) :
    transportCost j ≤ 256 * ((Nj j : ℚ) + 81) * (4 : ℚ)⁻¹ ^ Nj j := by
  obtain ⟨q, hq⟩ := exists_core j
  have hc := core_of hq
  have hR4 : ((2 : ℚ) ^ Nj j) < 4 * rankR j := by
    have h := hc.R_gt
    have : ((2 ^ Nj j : ℕ) : ℚ) < ((4 * (2 ^ 30 * Kj j - 5 + 1) : ℕ) : ℚ) := by
      exact_mod_cast h
    push_cast at this ⊢
    unfold rankR origN
    exact this
  have hRpos : 0 < rankR j := by
    unfold rankR
    positivity
  have hX0 : (0 : ℚ) < 2 ^ Nj j := by positivity
  have hn' : (norm1 (prefixDiff j) : ℚ) ≤ (Nj j : ℚ) + 81 := by exact_mod_cast hn
  have hinv : (4 : ℚ)⁻¹ ^ Nj j = 1 / ((2 : ℚ) ^ Nj j) ^ 2 := by
    rw [inv_pow, one_div, ← pow_mul, mul_comm, pow_mul]
    norm_num
  have hatom : atom j ≤ 256 * (4 : ℚ)⁻¹ ^ Nj j := by
    unfold atom
    rw [hinv, mul_one_div, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  unfold transportCost
  calc atom j * (norm1 (prefixDiff j) : ℚ)
      ≤ atom j * ((Nj j : ℚ) + 81) := by
        apply mul_le_mul_of_nonneg_left hn'
        unfold atom
        positivity
    _ ≤ 256 * (4 : ℚ)⁻¹ ^ Nj j * ((Nj j : ℚ) + 81) := by
        apply mul_le_mul_of_nonneg_right hatom
        positivity
    _ = 256 * ((Nj j : ℚ) + 81) * (4 : ℚ)⁻¹ ^ Nj j := by ring

theorem switch_thm : switch := by
  intro j hj
  obtain ⟨q, hq⟩ := exists_core j
  have hc := core_of hq
  obtain ⟨t, hYt⟩ := exists_t j hj
  have hYM : 3 ^ Aj j = 3 ^ (2 * Mj j + 2) := by rw [Aj_eq]
  have hmeet : collatzT^[Nj j + 58] (origN j) = 3 ^ 13 * t + 945776 := by
    rw [src58, T22_src hYt]
  have hnew : collatzT^[23] (newB j) = 3 ^ 13 * t + 945776 := by
    rw [newB_eq]
    exact T23_new hYt
  have hbd : prefixDiff j - Finsupp.mapDomain collatzT (prefixDiff j) =
      Finsupp.single (origN j) 1 - Finsupp.single (newB j) 1 := by
    have e : prefixDiff j = orbitMass (origN j) (Nj j + 58) - orbitMass (newB j) 23 := rfl
    rw [e]
    have hmap : Finsupp.mapDomain collatzT
        (orbitMass (origN j) (Nj j + 58) - orbitMass (newB j) 23) =
        Finsupp.mapDomain collatzT (orbitMass (origN j) (Nj j + 58)) -
          Finsupp.mapDomain collatzT (orbitMass (newB j) 23) :=
      (Finsupp.mapDomain.addMonoidHom (α := ℕ) (M := ℤ) collatzT).map_sub _ _
    rw [hmap]
    have h1 := orbitMass_boundary (origN j) (Nj j + 58)
    have h2 := orbitMass_boundary (newB j) 23
    rw [hmeet, ← hnew] at h1
    calc _ = (orbitMass (origN j) (Nj j + 58) -
            Finsupp.mapDomain collatzT (orbitMass (origN j) (Nj j + 58))) -
          (orbitMass (newB j) 23 - Finsupp.mapDomain collatzT (orbitMass (newB j) 23)) := by
          abel
      _ = _ := by rw [h1, h2]; abel
  have hnorm : norm1 (prefixDiff j) ≤ Nj j + 81 := by
    have e : prefixDiff j = orbitMass (origN j) (Nj j + 58) - orbitMass (newB j) 23 := rfl
    rw [e]
    have := norm1_sub_le (orbitMass (origN j) (Nj j + 58)) (orbitMass (newB j) 23)
    have h1 := norm1_orbitMass (origN j) (Nj j + 58)
    have h2 := norm1_orbitMass (newB j) 23
    omega
  refine ⟨rank_newB j, newB_lt j, ?_, ?_, ?_, hbd, hnorm, switch_cost j hnorm⟩
  · rw [hmeet, hnew]
  · rw [hmeet]
    have hq' : ((3 : ℚ) ^ Aj j) = 2 ^ 22 * t + 2488121 := by exact_mod_cast hYt
    rw [pow_add, hq']
    push_cast
    ring
  · intro i hi
    rcases Nat.lt_or_ge (Nj j + 36) i with hlt | hge
    · obtain ⟨k, rfl⟩ : ∃ k, i = k + (3 * Mj j + 36) := ⟨i - (3 * Mj j + 36), by rw [Nj_eq] at hlt hi; omega⟩
      rw [Function.iterate_add_apply]
      have e := hc.src_end
      unfold origN
      rw [e, ← hYM]
      have := hc.tail_all (Y := 3 ^ Aj j) hYM hYt k (by rw [Nj_eq] at hi; omega)
      exact this.le
    · exact (deadline_thm j).2.2.2.2 i hge

theorem oddEndpoint_thm : oddEndpoint := by
  intro j hj
  have hj18 : j % 2 ^ 18 = 18 := by omega
  obtain ⟨q, hq⟩ := exists_core j
  have hc := core_of hq
  obtain ⟨t, hYt⟩ := exists_t j hj18
  have hYM : 3 ^ Aj j = 3 ^ (2 * Mj j + 2) := by rw [Aj_eq]
  have h23 := exists_mod23 j hj
  have ht : t % 2 = 1 := by omega
  have hmeet : collatzT^[Nj j + 58] (origN j) = 3 ^ 13 * t + 945776 := by
    rw [src58, T22_src hYt]
  have hodd : collatzT^[22] (3 ^ Aj j - 10) % 2 = 1 := by
    rw [T22_src hYt]
    omega
  refine ⟨by rw [hmeet]; omega, ?_⟩
  rw [src58]
  exact hc.tail_pt (Y := 3 ^ Aj j) hYM hYt 22 le_rfl hodd

theorem claim : statement :=
  ⟨labels_thm, deadline_thm, switch_thm, oddEndpoint_thm⟩

end Collatz.L5511
