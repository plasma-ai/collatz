/-
Collatz/ModelsComputation/L5513_OddCompanionWindow/Proof.lean -- proof of
claim L5513.

Wiki claim: wiki/theory/models_computation/source_elimination/L5513_odd_companion_window
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Affine forms: every `t`-letter word satisfies `2^t T^t x = 3^o x + c`
  with `o = oddSteps x t` and `c = wordConst x t`, `c + 2^t <= 3^t`
  (`affine`, `oddSteps_le`, `wordConst_le`, `oddSteps_add`).
* Exact integer inequalities replace the logarithms: `3^53 > 2^84` gives
  `2^X <= 3^Y` when `53 X <= 84 Y` (`pow23`), and with `6^100 < 2^259`
  bounds the valuation of the error (`w_bound`, `key_ineq`, `err_small`).
* The endpoint equation `2^t 3^p (m+1) = 2^q 3^o 3^A + E` with
  `|E| <= 11 * 6^(t+q)` (`err_bound`); if `E` is nonzero its ternary
  valuation `w` is below `A`, forces `v3(m+1) = w - p`, and the rank of
  `m` is at least `2^N`, above `R` (`core_eq`, with `rank_odd`,
  `rankR_lt` and the labels of claim L5511); hence `E = 0`.
* Unique factorization gives `m + 1 = 2^g 3^k`, the `g` odd letters of
  the head (`iter_head`), the exponent window and the matching affine
  coefficient and constant (`odd_le`, `odd_thm`).
* Checkpoints are the case `q = 0`; even runs keep the rank of the next
  odd point (`rank_T_even`, `rank_run`, `evenRun_thm`); a general
  companion `2^h m_odd` is normalized by `iter_two_pow`
  (`general_thm`).
-/
import Collatz.ModelsComputation.L5513_OddCompanionWindow.Statement
import Collatz.ModelsComputation.L5511_TerminalCompanionSwitch.Proof
import Mathlib

namespace Collatz.L5513

open Collatz.L5511 (Nj Aj rankR)

/-! ## The affine form of a word -/

theorem affine (x : ℕ) : ∀ t : ℕ,
    2 ^ t * collatzT^[t] x = 3 ^ oddSteps x t * x + wordConst x t := by
  intro t
  induction t with
  | zero => simp [oddSteps, wordConst]
  | succ t ih =>
    have hs : oddSteps x (t + 1) = oddSteps x t + collatzT^[t] x % 2 := by
      simp [oddSteps, Finset.sum_range_succ, parityVec]
    rw [Function.iterate_succ_apply', hs]
    generalize hz : collatzT^[t] x = z at ih ⊢
    simp only [wordConst, hz]
    rcases Nat.mod_two_eq_zero_or_one z with h | h
    · have h' : ¬ z % 2 = 1 := by omega
      rw [collatzT_of_even h]
      simp only [h, add_zero]
      have : 2 * (z / 2) = z := by omega
      calc 2 ^ (t + 1) * (z / 2) = 2 ^ t * (2 * (z / 2)) := by ring
        _ = 2 ^ t * z := by rw [this]
        _ = _ := ih
    · rw [collatzT_of_odd h]
      simp only [h, ↓reduceIte]
      have : 2 * ((3 * z + 1) / 2) = 3 * z + 1 := by omega
      calc 2 ^ (t + 1) * ((3 * z + 1) / 2) = 2 ^ t * (2 * ((3 * z + 1) / 2)) := by ring
        _ = 2 ^ t * (3 * z + 1) := by rw [this]
        _ = 3 * (2 ^ t * z) + 2 ^ t := by ring
        _ = 3 * (3 ^ oddSteps x t * x + wordConst x t) + 2 ^ t := by rw [ih]
        _ = _ := by ring

theorem oddSteps_le (x : ℕ) : ∀ t : ℕ, oddSteps x t ≤ t := by
  intro t
  induction t with
  | zero => simp [oddSteps]
  | succ t ih =>
    have hs : oddSteps x (t + 1) = oddSteps x t + collatzT^[t] x % 2 := by
      simp [oddSteps, Finset.sum_range_succ, parityVec]
    have := Nat.mod_lt (collatzT^[t] x) (show 0 < 2 by norm_num)
    omega

theorem wordConst_le (x : ℕ) : ∀ t : ℕ, wordConst x t + 2 ^ t ≤ 3 ^ t := by
  intro t
  induction t with
  | zero => simp [wordConst]
  | succ t ih =>
    have h23 : 2 ^ t ≤ 3 ^ t := Nat.pow_le_pow_left (by norm_num) t
    simp only [wordConst]
    split_ifs
    · rw [pow_succ, pow_succ]; omega
    · rw [pow_succ, pow_succ]; omega

theorem oddSteps_add (x a : ℕ) : ∀ b : ℕ,
    oddSteps x (a + b) = oddSteps x a + oddSteps (collatzT^[a] x) b := by
  intro b
  induction b with
  | zero => simp [oddSteps]
  | succ b ih =>
    have h1 : ∀ y n : ℕ, oddSteps y (n + 1) = oddSteps y n + collatzT^[n] y % 2 := by
      intro y n
      simp [oddSteps, Finset.sum_range_succ, parityVec]
    rw [← add_assoc, h1, h1, ih, ← Function.iterate_add_apply]
    ring_nf

theorem oddSteps_of_odd (x g : ℕ) (h : ∀ i : ℕ, i < g → collatzT^[i] x % 2 = 1) :
    oddSteps x g = g := by
  induction g with
  | zero => simp [oddSteps]
  | succ g ih =>
    have h1 : oddSteps x (g + 1) = oddSteps x g + collatzT^[g] x % 2 := by
      simp [oddSteps, Finset.sum_range_succ, parityVec]
    rw [h1, ih (fun i hi => h i (by omega)), h g (by omega)]

/-! ## Numerical inequalities -/

theorem pow23 {X Y : ℕ} (h : 53 * X ≤ 84 * Y) : 2 ^ X ≤ 3 ^ Y := by
  have h1 : 2 ^ 84 ≤ 3 ^ 53 := by norm_num
  have h2 : (2 ^ X) ^ 53 ≤ (3 ^ Y) ^ 53 := by
    calc (2 ^ X) ^ 53 = 2 ^ (53 * X) := by rw [← pow_mul]; congr 1; ring
      _ ≤ 2 ^ (84 * Y) := Nat.pow_le_pow_right (by norm_num) h
      _ = (2 ^ 84) ^ Y := pow_mul 2 84 Y
      _ ≤ (3 ^ 53) ^ Y := Nat.pow_le_pow_left h1 Y
      _ = (3 ^ Y) ^ 53 := by rw [← pow_mul, ← pow_mul]; congr 1; ring
  exact (Nat.pow_le_pow_iff_left (by norm_num)).mp h2

set_option exponentiation.threshold 6000 in
theorem w_bound {w u : ℕ} (h : 3 ^ w ≤ 11 * 6 ^ u) : 8400 * w < 21200 + 13727 * u := by
  have h6 : 6 ^ 100 ≤ 2 ^ 259 := by decide +kernel
  have h3 : 2 ^ 84 ≤ 3 ^ 53 := by norm_num
  have h11 : 11 ^ 5300 ≤ 2 ^ 21200 := by
    calc 11 ^ 5300 ≤ 16 ^ 5300 := Nat.pow_le_pow_left (by norm_num) _
      _ = 2 ^ 21200 := by rw [show (16 : ℕ) = 2 ^ 4 by norm_num, ← pow_mul]
  have hlow : 2 ^ (8400 * w) ≤ (3 ^ w) ^ 5300 := by
    calc 2 ^ (8400 * w) = (2 ^ 84) ^ (100 * w) := by rw [← pow_mul]; congr 1; ring
      _ ≤ (3 ^ 53) ^ (100 * w) := Nat.pow_le_pow_left h3 _
      _ = (3 ^ w) ^ 5300 := by rw [← pow_mul, ← pow_mul]; congr 1; ring
  have hup : (3 ^ w) ^ 5300 ≤ 2 ^ (21200 + 13727 * u) := by
    calc (3 ^ w) ^ 5300 ≤ (11 * 6 ^ u) ^ 5300 := Nat.pow_le_pow_left h _
      _ = 11 ^ 5300 * (6 ^ 100) ^ (53 * u) := by
        rw [mul_pow, ← pow_mul, ← pow_mul]; congr 2; ring
      _ ≤ 2 ^ 21200 * (2 ^ 259) ^ (53 * u) :=
        Nat.mul_le_mul h11 (Nat.pow_le_pow_left h6 _)
      _ = 2 ^ (21200 + 13727 * u) := by
        rw [← pow_mul, ← pow_add]; congr 1; ring
  have h2 : 2 ^ (8400 * w) < 2 ^ (21200 + 13727 * u + 1) := by
    calc 2 ^ (8400 * w) ≤ 2 ^ (21200 + 13727 * u) := hlow.trans hup
      _ < 2 ^ (21200 + 13727 * u + 1) := Nat.pow_lt_pow_right (by norm_num) (by omega)
  have := (Nat.pow_lt_pow_iff_right (by norm_num)).mp h2
  omega

theorem key_ineq {N A t u w : ℕ} (hA : 3 * A = 2 * N + 6) (hw : 3 ^ w ≤ 11 * 6 ^ u)
    (htu : t ≤ u) (hu : 35 * u ≤ N) (hN : 100 ≤ N) :
    2 ^ (N + t + 1) * 3 ^ w ≤ 2 ^ w * 3 ^ A := by
  have hb := w_bound hw
  have h1 : w ≤ N + t + 1 := by omega
  have h2 : w ≤ A := by omega
  have h3 : 2 ^ (N + t + 1 - w) ≤ 3 ^ (A - w) := pow23 (by omega)
  calc 2 ^ (N + t + 1) * 3 ^ w = 2 ^ w * 2 ^ (N + t + 1 - w) * 3 ^ w := by
        rw [← pow_add]; congr 2; omega
    _ ≤ 2 ^ w * 3 ^ (A - w) * 3 ^ w :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ h3)
    _ = 2 ^ w * 3 ^ A := by
        rw [mul_assoc, ← pow_add]; congr 2; omega

theorem err_small {N A u : ℕ} (hA : 3 * A = 2 * N + 6) (hu : 35 * u ≤ N) (hN : 100 ≤ N) :
    22 * 6 ^ u < 3 ^ A := by
  have h6 : 6 ^ u ≤ 8 ^ u := Nat.pow_le_pow_left (by norm_num) u
  have h8 : (8 : ℕ) ^ u = 2 ^ (3 * u) := by
    rw [show (8 : ℕ) = 2 ^ 3 by norm_num, ← pow_mul]
  have hA' : 3 * u + 5 ≤ A := by omega
  calc 22 * 6 ^ u ≤ 22 * 2 ^ (3 * u) := by rw [← h8]; exact Nat.mul_le_mul_left _ h6
    _ < 2 ^ 5 * 2 ^ (3 * u) := Nat.mul_lt_mul_of_pos_right (by norm_num) (by positivity)
    _ = 2 ^ (3 * u + 5) := by rw [← pow_add]; congr 1; omega
    _ ≤ 2 ^ A := Nat.pow_le_pow_right (by norm_num) hA'
    _ ≤ 3 ^ A := Nat.pow_le_pow_left (by norm_num) A

theorem rank_odd {m : ℕ} (hm : m % 2 = 1) :
    Collatz.L5508.rank m * 3 ^ padicValNat 3 (m + 1) =
      ((m : ℚ) + 1) * 2 ^ padicValNat 3 (m + 1) := by
  have h : oddPart m = m := by
    simpa using oddPart_two_pow_mul (k := 0) (Nat.odd_iff.mpr hm)
  unfold Collatz.L5508.rank
  rw [h]
  push_cast
  rw [mul_assoc, ← mul_pow]
  norm_num

theorem rankR_lt (j : ℕ) : rankR j < (2 : ℚ) ^ Nj j := by
  obtain ⟨q, hq⟩ := Collatz.L5511.exists_core j
  have h := (Collatz.L5511.core_of hq).R_lt
  have h2 : ((2 ^ 30 * Collatz.L5511.Kj j - 5 + 1 : ℕ) : ℚ) < ((2 ^ Nj j : ℕ) : ℚ) :=
    by exact_mod_cast h
  unfold rankR Collatz.L5511.origN
  push_cast at h2 ⊢
  exact h2

/-! ## Parameters -/

theorem param_facts (j : ℕ) :
    3 * Aj j = 2 * Nj j + 6 ∧ 181549864782 ≤ Nj j := by
  have h1 := Collatz.L5511.Nj_eq j
  have h2 := Collatz.L5511.Aj_eq j
  have h3 : 181549864782 ≤ Nj j := by unfold Nj; omega
  omega

theorem three_pow_ge (j : ℕ) : 10 ≤ 3 ^ Aj j := by
  have h : 3 ≤ Aj j := by
    have h1 := Collatz.L5511.Aj_eq j
    have h2 : 1 ≤ Collatz.L5511.Mj j := by unfold Collatz.L5511.Mj; omega
    omega
  calc 10 ≤ 3 ^ 3 := by norm_num
    _ ≤ 3 ^ Aj j := Nat.pow_le_pow_right (by norm_num) h

/-! ## The nonzero error calculation -/

theorem err_bound {t q o p cs cm : ℕ} (ho : o ≤ t) (hp : p ≤ q) (hcs : cs + 2 ^ t ≤ 3 ^ t)
    (hcm : cm + 2 ^ q ≤ 3 ^ q) :
    |(2 : ℤ) ^ q * ((cs : ℤ) - 10 * 3 ^ o) + 2 ^ t * (3 ^ p - cm)| ≤ 11 * 6 ^ (t + q) := by
  have h3o : (3 : ℤ) ^ o ≤ 3 ^ t := pow_le_pow_right₀ (by norm_num) ho
  have h3p : (3 : ℤ) ^ p ≤ 3 ^ q := pow_le_pow_right₀ (by norm_num) hp
  have hcs' : (cs : ℤ) ≤ 3 ^ t := by
    have : ((cs + 2 ^ t : ℕ) : ℤ) ≤ ((3 ^ t : ℕ) : ℤ) := by exact_mod_cast hcs
    push_cast at this
    have : (0 : ℤ) < 2 ^ t := by positivity
    linarith
  have hcm' : (cm : ℤ) ≤ 3 ^ q := by
    have : ((cm + 2 ^ q : ℕ) : ℤ) ≤ ((3 ^ q : ℕ) : ℤ) := by exact_mod_cast hcm
    push_cast at this
    have : (0 : ℤ) < 2 ^ q := by positivity
    linarith
  have ha1 : (1 : ℤ) ≤ 2 ^ q * 3 ^ t := by
    have : (1 : ℤ) ≤ 2 ^ q := one_le_pow₀ (by norm_num)
    have : (1 : ℤ) ≤ 3 ^ t := one_le_pow₀ (by norm_num)
    nlinarith
  have hb1 : (1 : ℤ) ≤ 2 ^ t * 3 ^ q := by
    have : (1 : ℤ) ≤ 2 ^ t := one_le_pow₀ (by norm_num)
    have : (1 : ℤ) ≤ 3 ^ q := one_le_pow₀ (by norm_num)
    nlinarith
  have hab : (6 : ℤ) ^ (t + q) = (2 ^ q * 3 ^ t) * (2 ^ t * 3 ^ q) := by
    rw [show (6 : ℤ) = 2 * 3 by norm_num, mul_pow]
    ring
  have hq : (0 : ℤ) < 2 ^ q := by positivity
  have ht : (0 : ℤ) < 2 ^ t := by positivity
  have f1 : (2 : ℤ) ^ q * cs ≤ 2 ^ q * 3 ^ t := mul_le_mul_of_nonneg_left hcs' hq.le
  have f2 : (2 : ℤ) ^ q * (10 * 3 ^ o) ≤ 2 ^ q * (10 * 3 ^ t) :=
    mul_le_mul_of_nonneg_left (by linarith) hq.le
  have f2' : (0 : ℤ) ≤ 2 ^ q * (10 * 3 ^ o) := by positivity
  have f3 : (2 : ℤ) ^ t * 3 ^ p ≤ 2 ^ t * 3 ^ q := mul_le_mul_of_nonneg_left h3p ht.le
  have f3' : (0 : ℤ) ≤ 2 ^ t * 3 ^ p := by positivity
  have f4 : (2 : ℤ) ^ t * cm ≤ 2 ^ t * 3 ^ q := mul_le_mul_of_nonneg_left hcm' ht.le
  have f4' : (0 : ℤ) ≤ 2 ^ t * cm := by positivity
  have f0 : (0 : ℤ) ≤ 2 ^ q * cs := by positivity
  rw [abs_le]
  have e : (2 : ℤ) ^ q * ((cs : ℤ) - 10 * 3 ^ o) + 2 ^ t * (3 ^ p - cm) =
      2 ^ q * cs - 2 ^ q * (10 * 3 ^ o) + (2 ^ t * 3 ^ p - 2 ^ t * cm) := by ring
  rw [e]
  have g1 : (2 : ℤ) ^ q * 3 ^ t ≤ 6 ^ (t + q) := by rw [hab]; nlinarith
  have g2 : (2 : ℤ) ^ t * 3 ^ q ≤ 6 ^ (t + q) := by rw [hab]; nlinarith
  have g3 : (2 : ℤ) ^ q * (10 * 3 ^ t) = 10 * (2 ^ q * 3 ^ t) := by ring
  constructor <;> nlinarith

theorem core_eq {j m q t : ℕ} (hm : m % 2 = 1)
    (hr : Collatz.L5508.rank m ≤ rankR j) (hT : collatzT^[q] m = src j t)
    (hW : t + q ≤ Wj j) :
    2 ^ t * 3 ^ oddSteps m q * (m + 1) =
      2 ^ q * 3 ^ (oddSteps (3 ^ Aj j - 10) t + Aj j) := by
  obtain ⟨hA, hN⟩ := param_facts j
  have hu : 35 * (t + q) ≤ Nj j := by unfold Wj at hW; omega
  have hY10 := three_pow_ge j
  -- the two affine forms
  set Y := 3 ^ Aj j with hY
  set o := oddSteps (Y - 10) t with ho
  set cs := wordConst (Y - 10) t with hcs
  set p := oddSteps m q with hp
  set cm := wordConst m q with hcm
  have e1 : 2 ^ t * src j t = 3 ^ o * (Y - 10) + cs := affine (Y - 10) t
  have e2 : 2 ^ q * src j t = 3 ^ p * m + cm := by rw [← hT]; exact affine m q
  have ho_le : o ≤ t := oddSteps_le _ _
  have hp_le : p ≤ q := oddSteps_le _ _
  have hcs_le := wordConst_le (Y - 10) t
  have hcm_le := wordConst_le m q
  -- the error term
  set E : ℤ := 2 ^ q * ((cs : ℤ) - 10 * 3 ^ o) + 2 ^ t * (3 ^ p - cm) with hE
  have hEb : |E| ≤ 11 * 6 ^ (t + q) := err_bound ho_le hp_le hcs_le hcm_le
  have hid : (2 : ℤ) ^ t * 3 ^ p * (m + 1) = 2 ^ q * 3 ^ o * Y + E := by
    have e1' : (2 : ℤ) ^ t * src j t = 3 ^ o * (Y - 10) + cs := by
      have := congrArg (fun x : ℕ => (x : ℤ)) e1
      simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_pow, Nat.cast_ofNat,
        Nat.cast_sub hY10] at this
      exact_mod_cast this
    have e2' : (2 : ℤ) ^ q * src j t = 3 ^ p * m + cm := by exact_mod_cast e2
    rw [hE]
    linear_combination (2 : ℤ) ^ q * e1' - (2 : ℤ) ^ t * e2'
  have hsmall : 22 * 6 ^ (t + q) < Y := err_small hA hu (by omega)
  by_cases hE0 : E = 0
  · rw [hE0, add_zero] at hid
    have : ((2 ^ t * 3 ^ p * (m + 1) : ℕ) : ℤ) = ((2 ^ q * 3 ^ o * Y : ℕ) : ℤ) := by
      push_cast; exact hid
    have := Nat.cast_injective this
    rw [this, hY, add_comm o, pow_add]
    ring
  · exfalso
    have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
    have hEa : 0 < E.natAbs := Int.natAbs_pos.mpr hE0
    have hEn : E.natAbs ≤ 11 * 6 ^ (t + q) := by
      have : (E.natAbs : ℤ) ≤ 11 * 6 ^ (t + q) := by
        rw [Int.natCast_natAbs]; exact hEb
      exact_mod_cast this
    have hwd : 3 ^ padicValNat 3 E.natAbs ∣ E.natAbs := pow_padicValNat_dvd
    have hwnd : ¬ 3 ^ (padicValNat 3 E.natAbs + 1) ∣ E.natAbs :=
      pow_succ_padicValNat_not_dvd (by omega)
    set w := padicValNat 3 E.natAbs with hw
    have h3w : 3 ^ w ≤ 11 * 6 ^ (t + q) := (Nat.le_of_dvd hEa hwd).trans hEn
    have hwA : w < Aj j := by
      by_contra hc
      have h1 : 3 ^ Aj j ≤ 3 ^ w := Nat.pow_le_pow_right (by norm_num) (not_lt.mp hc)
      have h2 := Nat.le_of_dvd hEa hwd
      omega
    -- the divisibility of the two sides
    have hZ : (3 : ℤ) ^ (w + 1) ∣ 2 ^ q * 3 ^ o * Y := by
      rw [hY]
      exact Dvd.dvd.mul_left (pow_dvd_pow 3 hwA) _
    have hSw : (3 : ℤ) ^ w ∣ 2 ^ t * 3 ^ p * (m + 1) := by
      rw [hid]
      have h3 : (3 : ℤ) ^ w ∣ 2 ^ q * 3 ^ o * Y := (pow_dvd_pow 3 (Nat.le_succ w)).trans hZ
      exact dvd_add h3 (Int.natCast_dvd.mpr (by exact_mod_cast hwd))
    have hSnd : ¬ (3 : ℤ) ^ (w + 1) ∣ 2 ^ t * 3 ^ p * (m + 1) := by
      intro h
      rw [hid] at h
      have h2 : (3 : ℤ) ^ (w + 1) ∣ E := by
        have := dvd_sub h hZ
        rwa [add_sub_cancel_left] at this
      exact hwnd (Int.natCast_dvd.mp (by exact_mod_cast h2))
    have hSw' : 3 ^ w ∣ 2 ^ t * 3 ^ p * (m + 1) := by exact_mod_cast hSw
    have hSnd' : ¬ 3 ^ (w + 1) ∣ 2 ^ t * 3 ^ p * (m + 1) := by exact_mod_cast hSnd
    have hS0 : 2 ^ t * 3 ^ p * (m + 1) ≠ 0 := by positivity
    -- the valuation
    have hvS : padicValNat 3 (2 ^ t * 3 ^ p * (m + 1)) = p + padicValNat 3 (m + 1) := by
      rw [padicValNat.mul (by positivity) (by positivity),
        padicValNat.mul (by positivity) (by positivity), padicValNat.prime_pow,
        padicValNat.eq_zero_of_not_dvd (by
          intro h
          have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
          omega), zero_add]
    have hpv : p + padicValNat 3 (m + 1) = w := by
      have ha := (padicValNat_dvd_iff_le hS0).mp hSw'
      have hb : ¬ (w + 1 ≤ padicValNat 3 (2 ^ t * 3 ^ p * (m + 1))) :=
        fun h => hSnd' ((padicValNat_dvd_iff_le hS0).mpr h)
      omega
    -- the size of `S`
    set S := 2 ^ t * 3 ^ p * (m + 1) with hSdef
    set v := padicValNat 3 (m + 1) with hv
    have hEhalf : 2 * E.natAbs < Y := by omega
    have ha : 2 ^ q * Y < 2 * S := by
      have hid' : (S : ℤ) = ((2 ^ q * 3 ^ o * Y : ℕ) : ℤ) + E := by push_cast; exact hid
      have hge : 2 ^ q * Y ≤ 2 ^ q * 3 ^ o * Y := by
        have : 1 ≤ 3 ^ o := Nat.one_le_pow _ _ (by norm_num)
        calc 2 ^ q * Y = 2 ^ q * 1 * Y := by ring
          _ ≤ 2 ^ q * 3 ^ o * Y := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ this)
      have hgeY : Y ≤ 2 ^ q * Y := Nat.le_mul_of_pos_left _ (by positivity)
      omega
    have hkey := key_ineq (N := Nj j) (A := Aj j) (t := t) (u := t + q) (w := w) hA h3w
      (by omega) hu (by omega)
    rw [← hY] at hkey
    have hpow : 2 ^ p ≤ 2 ^ q := Nat.pow_le_pow_right (by norm_num) hp_le
    have hK : 0 < 2 ^ (t + 1) * 3 ^ p := by positivity
    have hmain : 2 ^ Nj j * 3 ^ v * (2 ^ (t + 1) * 3 ^ p) ≤
        ((m + 1) * 2 ^ v) * (2 ^ (t + 1) * 3 ^ p) := by
      calc 2 ^ Nj j * 3 ^ v * (2 ^ (t + 1) * 3 ^ p) = 2 ^ (Nj j + t + 1) * 3 ^ w := by
            rw [← hpv]; ring
        _ ≤ 2 ^ w * Y := hkey
        _ = 2 ^ p * Y * 2 ^ v := by rw [← hpv]; ring
        _ ≤ 2 ^ q * Y * 2 ^ v := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hpow)
        _ ≤ 2 * S * 2 ^ v := Nat.mul_le_mul_right _ ha.le
        _ = ((m + 1) * 2 ^ v) * (2 ^ (t + 1) * 3 ^ p) := by rw [hSdef]; ring
    have hmain' := Nat.le_of_mul_le_mul_right hmain hK
    have hq : ((2 : ℚ) ^ Nj j) * 3 ^ v ≤ ((m : ℚ) + 1) * 2 ^ v := by exact_mod_cast hmain'
    have hrk := rank_odd hm
    have hRlt := rankR_lt j
    have h3v : (0 : ℚ) < 3 ^ v := by positivity
    have : (2 : ℚ) ^ Nj j ≤ Collatz.L5508.rank m := by
      by_contra hc
      have := mul_lt_mul_of_pos_right (not_le.mp hc) h3v
      rw [hrk] at this
      linarith
    linarith

/-! ## The pure-exponent head -/

theorem step_head (a b : ℕ) :
    (2 ^ (a + 1) * 3 ^ b - 1) % 2 = 1 ∧
      collatzT (2 ^ (a + 1) * 3 ^ b - 1) = 2 ^ a * 3 ^ (b + 1) - 1 := by
  have hX : 1 ≤ 2 ^ a * 3 ^ b := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have e1 : 2 ^ (a + 1) * 3 ^ b = 2 * (2 ^ a * 3 ^ b) := by ring
  have e2 : 2 ^ a * 3 ^ (b + 1) = 3 * (2 ^ a * 3 ^ b) := by ring
  rw [e1, e2]
  generalize 2 ^ a * 3 ^ b = X at hX ⊢
  have ho : (2 * X - 1) % 2 = 1 := by omega
  refine ⟨ho, ?_⟩
  rw [collatzT_of_odd ho]
  omega

theorem iter_head (g k : ℕ) : ∀ i : ℕ, i ≤ g →
    collatzT^[i] (2 ^ g * 3 ^ k - 1) = 2 ^ (g - i) * 3 ^ (k + i) - 1 := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    rw [Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨a, ha⟩ : ∃ a, g - i = a + 1 := ⟨g - i - 1, by omega⟩
    rw [ha, (step_head a (k + i)).2, show g - (i + 1) = a by omega]
    rfl

theorem iter_head_odd (g k : ℕ) {i : ℕ} (hi : i < g) :
    collatzT^[i] (2 ^ g * 3 ^ k - 1) % 2 = 1 := by
  rw [iter_head g k i hi.le]
  obtain ⟨a, ha⟩ : ∃ a, g - i = a + 1 := ⟨g - i - 1, by omega⟩
  rw [ha]
  exact (step_head a (k + i)).1

theorem padicValNat_two_three (g k : ℕ) : padicValNat 3 (2 ^ g * 3 ^ k) = k := by
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  rw [padicValNat.mul (by positivity) (by positivity), padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by
      intro h
      have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
      omega), zero_add]

theorem odd_le {j m q t : ℕ} (hm : m % 2 = 1)
    (hr : Collatz.L5508.rank m ≤ rankR j) (hT : collatzT^[q] m = src j t)
    (hW : t + q ≤ Wj j) : oddConclusion j m q t := by
  obtain ⟨hA, hN⟩ := param_facts j
  have hY10 := three_pow_ge j
  have heq := core_eq hm hr hT hW
  set o := oddSteps (3 ^ Aj j - 10) t with ho
  set p := oddSteps m q with hp
  have ho_le : o ≤ t := oddSteps_le _ _
  have hp_le : p ≤ q := oddSteps_le _ _
  -- the exponent of two
  have hqt : t < q := by
    by_contra hc
    obtain ⟨s, hs⟩ : ∃ s, t = q + s := ⟨t - q, by omega⟩
    rw [hs, pow_add, mul_assoc, mul_assoc] at heq
    have h1 := Nat.eq_of_mul_eq_mul_left (by positivity) heq
    have h2 : (2 : ℕ) ∣ 2 ^ s * (3 ^ p * (m + 1)) := by
      have : 2 ∣ m + 1 := by omega
      exact Dvd.dvd.mul_left (Dvd.dvd.mul_left this _) _
    have h3 : Odd (3 ^ (o + Aj j)) := Odd.pow (by decide)
    rw [h1] at h2
    have := Nat.odd_iff.mp h3
    omega
  obtain ⟨g, hg⟩ : ∃ g, q = t + g := ⟨q - t, by omega⟩
  have hg1 : 1 ≤ g := by omega
  have heq2 : 3 ^ p * (m + 1) = 2 ^ g * 3 ^ (o + Aj j) := by
    refine Nat.eq_of_mul_eq_mul_left (show 0 < 2 ^ t by positivity) ?_
    calc 2 ^ t * (3 ^ p * (m + 1)) = 2 ^ t * 3 ^ p * (m + 1) := by ring
      _ = 2 ^ q * 3 ^ (o + Aj j) := heq
      _ = 2 ^ t * (2 ^ g * 3 ^ (o + Aj j)) := by rw [hg]; ring
  -- the exponent of three
  have hpo : p ≤ o + Aj j := by
    have h1 : 3 ^ p ∣ 2 ^ g * 3 ^ (o + Aj j) := ⟨m + 1, by rw [← heq2]⟩
    have h2 : Nat.Coprime (3 ^ p) (2 ^ g) := Nat.Coprime.pow _ _ (by norm_num)
    have h3 := h2.dvd_of_dvd_mul_left h1
    exact (Nat.pow_dvd_pow_iff_le_right (by norm_num)).mp h3
  obtain ⟨k, hk⟩ : ∃ k, o + Aj j = p + k := ⟨o + Aj j - p, by omega⟩
  have hmk : m + 1 = 2 ^ g * 3 ^ k := by
    refine Nat.eq_of_mul_eq_mul_left (show 0 < 3 ^ p by positivity) ?_
    rw [heq2, hk, pow_add]
    ring
  have hm_eq : m = 2 ^ g * 3 ^ k - 1 := by omega
  have hiter : ∀ i : ℕ, i < g → collatzT^[i] m % 2 = 1 := by
    intro i hi
    rw [hm_eq]
    exact iter_head_odd g k hi
  have hTg : collatzT^[g] m = 3 ^ (k + g) - 1 := by
    rw [hm_eq, iter_head g k g le_rfl]
    simp
  have hTt : collatzT^[t] (3 ^ (k + g) - 1) = src j t := by
    rw [← hTg, ← Function.iterate_add_apply, ← hg]
    exact hT
  have hps : p = g + oddSteps (3 ^ (k + g) - 1) t := by
    rw [hp, hg, add_comm t g, oddSteps_add, oddSteps_of_odd m g hiter, hTg]
  set p' := oddSteps (3 ^ (k + g) - 1) t with hp'
  have hp'_le : p' ≤ t := oddSteps_le _ _
  have hd : ((p' : ℕ) : ℤ) + ((k : ℤ) + g - Aj j) = (o : ℕ) := by omega
  refine ⟨g, k, (k : ℤ) + g - Aj j, hg, hg1, hm_eq, rfl, by omega, by omega, ?_, hiter, hTg, hd, ?_⟩
  · have hz : (Aj j : ℤ) + ((k : ℤ) + g - Aj j) = ((k + g : ℕ) : ℤ) := by omega
    rw [hz, zpow_natCast]
    have h1 := rank_odd hm
    rw [hmk, padicValNat_two_three] at h1
    have h3 : (0 : ℚ) < 3 ^ k := by positivity
    have h4 : ((2 ^ g * 3 ^ k : ℕ) : ℚ) = (m : ℚ) + 1 := by exact_mod_cast hmk.symm
    rw [← h4] at h1
    push_cast at h1
    have : Collatz.L5508.rank m * 3 ^ k = (2 : ℚ) ^ (k + g) * 3 ^ k := by
      rw [h1]; ring
    exact mul_right_cancel₀ h3.ne' this
  · have a1 := affine (3 ^ (k + g) - 1) t
    have a2 := affine (3 ^ Aj j - 10) t
    rw [hTt] at a1
    change 2 ^ t * src j t = _ at a1
    have a2' : 2 ^ t * src j t = 3 ^ o * (3 ^ Aj j - 10) + wordConst (3 ^ Aj j - 10) t := a2
    have hb : (2 : ℤ) ^ t * (src j t : ℕ) = 3 ^ o * ((3 : ℤ) ^ Aj j - 10) +
        (wordConst (3 ^ Aj j - 10) t : ℕ) := by
      have := congrArg (fun x : ℕ => (x : ℤ)) a2'
      simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_pow, Nat.cast_ofNat,
        Nat.cast_sub hY10] at this
      exact_mod_cast this
    have ha : (2 : ℤ) ^ t * (src j t : ℕ) = 3 ^ p' * ((3 : ℤ) ^ (k + g) - 1) +
        (wordConst (3 ^ (k + g) - 1) t : ℕ) := by
      have := congrArg (fun x : ℕ => (x : ℤ)) a1
      have h1 : 1 ≤ 3 ^ (k + g) := Nat.one_le_pow _ _ (by norm_num)
      simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_pow, Nat.cast_ofNat,
        Nat.cast_sub h1] at this
      exact_mod_cast this
    have hpow : (3 : ℤ) ^ p' * 3 ^ (k + g) = 3 ^ o * 3 ^ Aj j := by
      rw [← pow_add, ← pow_add]
      congr 1
      omega
    linear_combination hb - ha - hpow

theorem odd_thm : oddWindow := by
  intro j m q t hm _ hr hT hW
  exact odd_le hm hr.le hT hW

theorem checkpoints_thm : oddCheckpoints := by
  intro j t ht hodd
  by_contra hc
  obtain ⟨g, k, d, hg, hg1, -⟩ := odd_le (j := j) (m := src j t) (q := 0) (t := t) hodd
    (not_lt.mp hc) rfl (by omega)
  omega

/-! ## Even runs -/

theorem oddPart_two_mul (z : ℕ) : oddPart (2 * z) = oddPart z := by
  rcases Nat.eq_zero_or_pos z with h | h
  · subst h; simp [oddPart]
  · have : Fact (Nat.Prime 2) := ⟨by norm_num⟩
    unfold oddPart
    rw [padicValNat.mul (by norm_num) h.ne', padicValNat.self (by norm_num), pow_add, pow_one,
      Nat.mul_div_mul_left _ _ (by norm_num)]

theorem rank_eq_of_oddPart {a b : ℕ} (h : oddPart a = oddPart b) :
    Collatz.L5508.rank a = Collatz.L5508.rank b := by
  unfold Collatz.L5508.rank
  rw [h]

theorem rank_T_even {x : ℕ} (hx : x % 2 = 0) :
    Collatz.L5508.rank (collatzT x) = Collatz.L5508.rank x := by
  obtain ⟨z, hz⟩ : ∃ z, x = 2 * z := ⟨x / 2, by omega⟩
  apply rank_eq_of_oddPart
  rw [collatzT_of_even hx, hz, oddPart_two_mul]
  congr 1
  omega

theorem rank_run (j t : ℕ) : ∀ d : ℕ, (∀ i : ℕ, i < d → src j (t + i) % 2 = 0) →
    Collatz.L5508.rank (src j (t + d)) = Collatz.L5508.rank (src j t) := by
  intro d
  induction d with
  | zero => intro _; rfl
  | succ d ih =>
    intro h
    have e : src j (t + (d + 1)) = collatzT (src j (t + d)) := by
      unfold src
      rw [← add_assoc, Function.iterate_succ_apply']
    rw [e, rank_T_even (h d (by omega))]
    exact ih (fun i hi => h i (by omega))

theorem evenRun_thm : evenRun := by
  intro j t ht hr s hts hsW
  by_contra hc
  have hex : ∃ d : ℕ, src j (t + d) % 2 = 1 := ⟨s - t, by
    have : t + (s - t) = s := by omega
    rw [this]; omega⟩
  have hd0 := Nat.find_spec hex
  have hmin : ∀ i : ℕ, i < Nat.find hex → src j (t + i) % 2 = 0 := by
    intro i hi
    have := Nat.find_min hex hi
    omega
  have hle : Nat.find hex ≤ s - t := Nat.find_min' hex (by
    have : t + (s - t) = s := by omega
    rw [this]; omega)
  have h1 := rank_run j t (Nat.find hex) hmin
  have h2 := checkpoints_thm j (t + Nat.find hex) (by omega) hd0
  rw [h1] at h2
  linarith

/-! ## Powers of two -/

theorem iter_two_pow (h w : ℕ) : ∀ i : ℕ, i ≤ h →
    collatzT^[i] (2 ^ h * w) = 2 ^ (h - i) * w := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    rw [Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨a, ha⟩ : ∃ a, h - i = a + 1 := ⟨h - i - 1, by omega⟩
    have e : 2 ^ (a + 1) * w = 2 * (2 ^ a * w) := by ring
    have hev : (2 * (2 ^ a * w)) % 2 = 0 := by omega
    rw [ha, e, collatzT_of_even hev, show h - (i + 1) = a by omega]
    omega

theorem general_thm : generalCompanion := by
  intro j h modd q t hm hpos hr hT hW
  have hodd : oddPart (2 ^ h * modd) = modd := oddPart_two_pow_mul (Nat.odd_iff.mpr hm)
  have hodd' : oddPart modd = modd := by
    simpa using oddPart_two_pow_mul (k := 0) (Nat.odd_iff.mpr hm)
  rcases le_or_gt h q with hhq | hhq
  · left
    refine ⟨hhq, odd_thm j modd (q - h) t hm hpos ?_ ?_ (by omega)⟩
    · rw [← rank_eq_of_oddPart (hodd.trans hodd'.symm)]
      exact hr
    · have h1 := iter_two_pow h modd h le_rfl
      rw [Nat.sub_self, pow_zero, one_mul] at h1
      rw [← h1, ← Function.iterate_add_apply, Nat.sub_add_cancel hhq]
      exact hT
  · right
    refine ⟨hhq, ?_, hr⟩
    rw [← hT, iter_two_pow h modd q hhq.le]
    apply rank_eq_of_oddPart
    rw [oddPart_two_pow_mul (Nat.odd_iff.mpr hm), hodd]

theorem claim : statement :=
  ⟨odd_thm, checkpoints_thm, evenRun_thm, general_thm⟩

end Collatz.L5513
