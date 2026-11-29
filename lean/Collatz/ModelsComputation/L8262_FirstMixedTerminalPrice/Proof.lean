/-
Collatz/ModelsComputation/L8262_FirstMixedTerminalPrice/Proof.lean -- proof of
claim L8262.

Wiki claim: wiki/theory/models_computation/relational_induction/L8262_first_mixed_terminal_price
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Complementary return: `4u + 1 = 3^(s-1) w` turns the odd run `O^s` and the
  two halvings of `3k-1` into the tails `EO` and `EE`, reaching `(9u+2, u)`
  (`return_runs`); `(EO)^j` and `E^(2j)` contract `(9 * 4^j v + 2, 4^j v)` to
  `(3^(j+2) v + 2, v)` (`EO_pow_run`, `E_pow_run`); `u = 2 mod 3` gives
  `v = 2 mod 3` (`v_mod_three`).
* Native prefix bounds: a run of `B^m` multiplies `M = delta Y + c` by
  `3^36 / 2^57` exactly (`B_chain`); `M` is an integer, so `2^(57 m)` divides
  it and the output keeps `M' >= 3^(36 m)` (`M_lower`). With `65536 k + 54220
  = 19683 Y` this gives `3^(7r) < 16 k`, `3^(252 t) < 32 3^36 k` and the
  carry-aware bound `2^L k < 3^K (n + 64)`, `L = 11r + 399t + 19`, `K = 7r +
  252t + 10` (`k_bounds`, `native_bounds`).
* The accumulated coefficient costs less than a small power of `k`:
  `(3^K)^100 < (2^L)^100 k^2` (`coeff_power`).
* Terminal head 2: `v = 2` makes `3^(s-1) w = 2^(2j+3) + 1`; `k = 2 mod 9`
  gives `3 | w`, and the lifting-the-exponent lemma gives `3^(s-1) <= 2j+3`
  (`lte_bound`), hence `32 * 4^j <= (k+1)(2j+3)` and `3(k+1) <= 32 * 4^j + 4`
  (`k_window`); with `3^(7r) < 16 k` this forces `j >= 64` (`j_large`), and
  `(2j+3)^8 <= 2^j` (`small_log`) gives `(2 * 3^(j+2) + 2)^10 < k^9`
  (`z_small`).
* `claim` composes these: `3^K (z + 64) <= 2^L k < 3^K (n + 64)` gives
  `z < n` (`price_paid`).
-/
import Collatz.ModelsComputation.L8262_FirstMixedTerminalPrice.Statement
import Collatz.ModelsComputation.L8261_UnpaidReturnDirectMerger.Proof
import Mathlib.NumberTheory.Multiplicity

set_option exponentiation.threshold 30000

namespace Collatz.L8262

open Collatz Collatz.L8242 Collatz.L8258 Collatz.L8261

/-! ### The block `B` as an exact affine contraction -/

/-- `delta = 3^36 - 2^57`. -/
def dl : ℕ := 5979447221143249

/-- `c = 19 * 3^34`. -/
def cc : ℕ := 316866452293664811

theorem dl_eq : dl + 2 ^ 57 = 3 ^ 36 := by
  unfold dl; norm_num

theorem cc_eq : cc = 19 * 3 ^ 34 := by
  unfold cc; norm_num

theorem M_step {Y f : ℕ} (h : Step Y f) :
    2 ^ 57 * (dl * f + cc) = 3 ^ 36 * (dl * Y + cc) := by
  unfold Step at h
  unfold dl cc
  norm_num at h ⊢
  nlinarith [h]

theorem B_chain (m : ℕ) : ∀ z Y0 z1 : ℕ, z + 17 = 3 * Y0 → run (pow B m) z = some z1 →
    ∃ Y1 : ℕ, z1 + 17 = 3 * Y1 ∧
      (2 ^ 57) ^ m * (dl * Y1 + cc) = (3 ^ 36) ^ m * (dl * Y0 + cc) := by
  induction m with
  | zero =>
    intro z Y0 z1 hz h
    rw [pow_zero_word, run_nil] at h
    cases h
    exact ⟨Y0, hz, by simp⟩
  | succ m ih =>
    intro z Y0 z1 hz h
    rw [pow_succ_word, run_append] at h
    cases hB : run B z with
    | none => rw [hB] at h; simp at h
    | some z' =>
      rw [hB, Option.bind_some] at h
      obtain ⟨f, hf, hz'⟩ := stepB_back hz hB
      obtain ⟨Y1, hY1, hM⟩ := ih z' f z1 hz' h
      refine ⟨Y1, hY1, ?_⟩
      have := M_step hf
      calc (2 ^ 57) ^ (m + 1) * (dl * Y1 + cc)
          = 2 ^ 57 * ((2 ^ 57) ^ m * (dl * Y1 + cc)) := by ring
        _ = 2 ^ 57 * ((3 ^ 36) ^ m * (dl * f + cc)) := by rw [hM]
        _ = (3 ^ 36) ^ m * (2 ^ 57 * (dl * f + cc)) := by ring
        _ = (3 ^ 36) ^ m * (3 ^ 36 * (dl * Y0 + cc)) := by rw [this]
        _ = (3 ^ 36) ^ (m + 1) * (dl * Y0 + cc) := by ring

theorem M_lower {m M M' : ℕ} (hM : 0 < M)
    (h : (2 ^ 57) ^ m * M' = (3 ^ 36) ^ m * M) : (3 ^ 36) ^ m ≤ M' := by
  have hc : Nat.Coprime ((2 ^ 57) ^ m) ((3 ^ 36) ^ m) :=
    Nat.Coprime.pow _ _ (by decide)
  have hd : (2 ^ 57) ^ m ∣ M := hc.dvd_of_dvd_mul_left ⟨M', by rw [← h]⟩
  obtain ⟨q, rfl⟩ := hd
  have hp : 0 < (2 ^ 57) ^ m := by positivity
  have hq : 0 < q := by
    rcases Nat.eq_zero_or_pos q with h0 | h0
    · subst h0; simp at hM
    · exact h0
  have : M' = (3 ^ 36) ^ m * q := by
    apply Nat.eq_of_mul_eq_mul_left hp
    rw [h]; ring
  rw [this]
  exact Nat.le_mul_of_pos_right _ hq

/-! ### Bounds on the endpoint `k` -/

theorem four_T_le (r : ℕ) (hr : 37 ≤ r) : 4 * 2 ^ (11 * r) ≤ 3 ^ (7 * r) := by
  induction r, hr using Nat.le_induction with
  | base => decide +kernel
  | succ r hr ih =>
    rw [show 11 * (r + 1) = 11 * r + 11 by ring, show 7 * (r + 1) = 7 * r + 7 by ring,
      pow_add, pow_add]
    calc 4 * (2 ^ (11 * r) * 2 ^ 11) = (4 * 2 ^ (11 * r)) * 2 ^ 11 := by ring
      _ ≤ 3 ^ (7 * r) * 2 ^ 11 := Nat.mul_le_mul_right _ ih
      _ ≤ 3 ^ (7 * r) * 3 ^ 7 := Nat.mul_le_mul_left _ (by norm_num)

theorem pow_X (t : ℕ) : (3 ^ 36) ^ (7 * t) = 3 ^ (252 * t) := by
  rw [← pow_mul]; ring_nf

theorem pow_Dt (t : ℕ) : (2 ^ 57) ^ (7 * t) = 2 ^ (399 * t) := by
  rw [← pow_mul]; ring_nf

theorem k_bounds {r t n Y k w : ℕ} (hr : 37 ≤ r) (hw : 1 ≤ w)
    (hn3 : 3 * n + 47 = 8 * (2 ^ (11 * r) * w))
    (hY : 19683 * Y = 65536 * k + 54220)
    (hM : (2 ^ 57) ^ (7 * t) * (dl * Y + cc) =
      (3 ^ 36) ^ (7 * t) * (dl * (3 ^ (7 * r) * w) + cc)) :
    3 ^ (7 * r) < 16 * k ∧ 3 ^ (252 * t) < 32 * 3 ^ 36 * k ∧
      2 ^ (11 * r + 399 * t + 19) * k < 3 ^ (7 * r + 252 * t + 10) * (n + 64) := by
  have hMpos : 0 < dl * (3 ^ (7 * r) * w) + cc := by unfold dl cc; positivity
  have hXle := M_lower hMpos hM
  rw [pow_X, pow_Dt] at hM
  rw [pow_X] at hXle
  have hG2 : 2 ^ (11 * r + 399 * t + 19) = 2 ^ 19 * 2 ^ (11 * r) * 2 ^ (399 * t) := by
    rw [pow_add, pow_add]; ring
  have hG3 : 3 ^ (7 * r + 252 * t + 10) = 3 ^ 10 * 3 ^ (7 * r) * 3 ^ (252 * t) := by
    rw [pow_add, pow_add]; ring
  rw [hG2, hG3]
  have hDX : 2 ^ (399 * t) ≤ 3 ^ (252 * t) := by
    have := dshift 0 t
    simpa using this
  have hP7 : 3 ^ 259 ≤ 3 ^ (7 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hP7' : 1000000 ≤ 3 ^ (7 * r) := le_trans (by norm_num) hP7
  have h4T := four_T_le r hr
  have hPw : 3 ^ (7 * r) ≤ 3 ^ (7 * r) * w := Nat.le_mul_of_pos_right _ hw
  have hTpos : 0 < 2 ^ (11 * r) := by positivity
  have hDpos : 0 < 2 ^ (399 * t) := by positivity
  generalize 3 ^ (7 * r) = P at *
  generalize 2 ^ (11 * r) = T at *
  generalize hXg : 3 ^ (252 * t) = X at *
  generalize hDg : 2 ^ (399 * t) = Dt at *
  have hdl : 0 < dl := by unfold dl; norm_num
  -- `P w <= Y`
  have hYY : P * w ≤ Y := by
    have h1 : Dt * (dl * (P * w) + cc) ≤ Dt * (dl * Y + cc) := by
      calc Dt * (dl * (P * w) + cc) ≤ X * (dl * (P * w) + cc) := Nat.mul_le_mul_right _ hDX
        _ = Dt * (dl * Y + cc) := hM.symm
    have h2 := Nat.le_of_mul_le_mul_left h1 hDpos
    have h3 : dl * (P * w) ≤ dl * Y := by omega
    exact Nat.le_of_mul_le_mul_left h3 hdl
  have hk1 : P < 16 * k := by omega
  have hkbig : 1000 ≤ k := by omega
  have hk2 : X < 32 * 3 ^ 36 * k := by
    unfold dl cc at hXle
    norm_num at hXle ⊢
    omega
  refine ⟨hk1, hk2, ?_⟩
  have h_a : 65536 * k < 19683 * Y := by omega
  have h_b : dl * Dt * Y ≤ X * (dl * (P * w) + cc) := by
    calc dl * Dt * Y = Dt * (dl * Y) := by ring
      _ ≤ Dt * (dl * Y + cc) := Nat.mul_le_mul_left _ (Nat.le_add_right _ _)
      _ = _ := hM
  have h8Tw : 8 * T * w = 3 * n + 47 := by rw [hn3]; ring
  have hc2 : 2 * cc ≤ 145 * dl := by unfold cc dl; norm_num
  have e4 : 8 * T * cc ≤ 2 * cc * P := by
    calc 8 * T * cc = 2 * cc * (4 * T) := by ring
      _ ≤ 2 * cc * P := Nat.mul_le_mul_left _ h4T
  have e5 : 2 * cc * P ≤ 145 * dl * P := Nat.mul_le_mul_right _ hc2
  refine Nat.lt_of_mul_lt_mul_left (a := dl) ?_
  calc dl * (2 ^ 19 * T * Dt * k) = (8 * T) * (dl * Dt) * (65536 * k) := by ring
    _ < (8 * T) * (dl * Dt) * (19683 * Y) :=
        Nat.mul_lt_mul_of_pos_left h_a
          (Nat.mul_pos (Nat.mul_pos (by norm_num) hTpos) (Nat.mul_pos hdl hDpos))
    _ = 8 * T * 19683 * (dl * Dt * Y) := by ring
    _ ≤ 8 * T * 19683 * (X * (dl * (P * w) + cc)) := Nat.mul_le_mul_left _ h_b
    _ = 19683 * X * (dl * P * (8 * T * w) + 8 * T * cc) := by ring
    _ = 19683 * X * (dl * P * (3 * n + 47) + 8 * T * cc) := by rw [h8Tw]
    _ ≤ 19683 * X * (dl * P * (3 * n + 47) + 145 * dl * P) := by
        apply Nat.mul_le_mul_left
        have := e4.trans e5
        omega
    _ = dl * (3 ^ 10 * P * X * (n + 64)) := by norm_num; ring

/-! ### The accumulated coefficient -/

theorem rpow_aux (a m n r : ℕ) : (a ^ (m * r)) ^ n = (a ^ (m * n)) ^ r := by
  rw [← pow_mul, ← pow_mul]; congr 1; ring

theorem coeff_power {r t k : ℕ} (h1 : 3 ^ (7 * r) < 16 * k)
    (h2 : 3 ^ (252 * t) < 32 * 3 ^ 36 * k) :
    (3 ^ (7 * r + 252 * t + 10)) ^ 100 < (2 ^ (11 * r + 399 * t + 19)) ^ 100 * k ^ 2 := by
  have ha : (3 ^ (7 * r)) ^ 100 ≤ 3 ^ (7 * r) * (2 ^ (11 * r)) ^ 100 := by
    have h : 3 ^ (7 * 100) ≤ 3 ^ 7 * 2 ^ (11 * 100) := by decide +kernel
    calc (3 ^ (7 * r)) ^ 100 = (3 ^ (7 * 100)) ^ r := rpow_aux 3 7 100 r
      _ ≤ (3 ^ 7 * 2 ^ (11 * 100)) ^ r := Nat.pow_le_pow_left h r
      _ = 3 ^ (7 * r) * (2 ^ (11 * r)) ^ 100 := by
        rw [mul_pow, ← pow_mul, rpow_aux 2 11 100 r]
  have hb : (3 ^ (252 * t)) ^ 100 ≤ 3 ^ (252 * t) * (2 ^ (399 * t)) ^ 100 := by
    have h : 3 ^ (252 * 100) ≤ 3 ^ 252 * 2 ^ (399 * 100) := by decide +kernel
    calc (3 ^ (252 * t)) ^ 100 = (3 ^ (252 * 100)) ^ t := rpow_aux 3 252 100 t
      _ ≤ (3 ^ 252 * 2 ^ (399 * 100)) ^ t := Nat.pow_le_pow_left h t
      _ = 3 ^ (252 * t) * (2 ^ (399 * t)) ^ 100 := by
        rw [mul_pow, ← pow_mul, rpow_aux 2 399 100 t]
  have hc : (3 ^ 10) ^ 100 * 512 * 3 ^ 36 ≤ (2 ^ 19) ^ 100 := by decide +kernel
  have hprod : 3 ^ (7 * r) * 3 ^ (252 * t) < (16 * k) * (32 * 3 ^ 36 * k) :=
    Nat.mul_lt_mul'' h1 h2
  have hE : (2 ^ (11 * r)) ^ 100 * (2 ^ (399 * t)) ^ 100 > 0 := by positivity
  calc (3 ^ (7 * r + 252 * t + 10)) ^ 100
      = (3 ^ 10) ^ 100 * (3 ^ (7 * r)) ^ 100 * (3 ^ (252 * t)) ^ 100 := by ring
    _ ≤ (3 ^ 10) ^ 100 * (3 ^ (7 * r) * (2 ^ (11 * r)) ^ 100) *
          (3 ^ (252 * t) * (2 ^ (399 * t)) ^ 100) := by
        apply Nat.mul_le_mul (Nat.mul_le_mul_left _ ha) hb
    _ = (3 ^ 10) ^ 100 * (3 ^ (7 * r) * 3 ^ (252 * t)) *
          ((2 ^ (11 * r)) ^ 100 * (2 ^ (399 * t)) ^ 100) := by ring
    _ < (3 ^ 10) ^ 100 * ((16 * k) * (32 * 3 ^ 36 * k)) *
          ((2 ^ (11 * r)) ^ 100 * (2 ^ (399 * t)) ^ 100) := by
        apply Nat.mul_lt_mul_of_pos_right _ hE
        exact Nat.mul_lt_mul_of_pos_left hprod (by positivity)
    _ = ((3 ^ 10) ^ 100 * 512 * 3 ^ 36) * k ^ 2 *
          ((2 ^ (11 * r)) ^ 100 * (2 ^ (399 * t)) ^ 100) := by ring
    _ ≤ (2 ^ 19) ^ 100 * k ^ 2 * ((2 ^ (11 * r)) ^ 100 * (2 ^ (399 * t)) ^ 100) := by
        apply Nat.mul_le_mul_right
        exact Nat.mul_le_mul_right _ hc
    _ = (2 ^ (11 * r + 399 * t + 19)) ^ 100 * k ^ 2 := by ring

/-! ### The terminal head `2` -/

theorem lte_bound {b s : ℕ} (hb : Odd b) (hs : 3 ^ s ∣ 2 ^ b + 1) : 3 ^ (s - 1) ≤ b := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hbpos : 0 < b := hb.pos
  have h1 : padicValNat 3 (2 ^ b + 1 ^ b) = padicValNat 3 (2 + 1) + padicValNat 3 b :=
    padicValNat.pow_add_pow (p := 3) (by decide) (by norm_num) (by norm_num) hb
  have h2 : s ≤ padicValNat 3 (2 ^ b + 1) := by
    rw [← padicValNat_dvd_iff_le (by positivity)]
    exact hs
  rw [one_pow] at h1
  have h3 : padicValNat 3 (2 + 1) = 1 := by norm_num
  have h4 : s - 1 ≤ padicValNat 3 b := by omega
  exact Nat.le_of_dvd hbpos ((pow_dvd_pow 3 h4).trans pow_padicValNat_dvd)

theorem small_log (j : ℕ) (hj : 64 ≤ j) : (2 * j + 3) ^ 8 ≤ 2 ^ j := by
  induction j, hj using Nat.le_induction with
  | base => decide +kernel
  | succ j hj ih =>
    have h1 : (2 * (j + 1) + 3) * 131 ≤ 133 * (2 * j + 3) := by omega
    have h2 : ((2 * (j + 1) + 3) * 131) ^ 8 ≤ (133 * (2 * j + 3)) ^ 8 :=
      Nat.pow_le_pow_left h1 8
    rw [mul_pow, mul_pow] at h2
    have h3 : 133 ^ 8 < 2 * 131 ^ 8 := by norm_num
    have h4 : (2 * (j + 1) + 3) ^ 8 * 131 ^ 8 ≤ 2 * 131 ^ 8 * (2 * j + 3) ^ 8 := by
      calc (2 * (j + 1) + 3) ^ 8 * 131 ^ 8 ≤ 133 ^ 8 * (2 * j + 3) ^ 8 := h2
        _ ≤ 2 * 131 ^ 8 * (2 * j + 3) ^ 8 :=
            Nat.mul_le_mul_right _ h3.le
    have h5 : (2 * (j + 1) + 3) ^ 8 ≤ 2 * (2 * j + 3) ^ 8 := by
      have : (2 * (j + 1) + 3) ^ 8 * 131 ^ 8 ≤ (2 * (2 * j + 3) ^ 8) * 131 ^ 8 := by
        calc _ ≤ 2 * 131 ^ 8 * (2 * j + 3) ^ 8 := h4
          _ = _ := by ring
      exact Nat.le_of_mul_le_mul_right this (by positivity)
    calc (2 * (j + 1) + 3) ^ 8 ≤ 2 * (2 * j + 3) ^ 8 := h5
      _ ≤ 2 * 2 ^ j := Nat.mul_le_mul_left _ ih
      _ = 2 ^ (j + 1) := by ring

theorem two_three_le (s : ℕ) (hs : 2 ≤ s) : 3 * 2 ^ s ≤ 4 * 3 ^ (s - 1) := by
  induction s, hs using Nat.le_induction with
  | base => norm_num
  | succ s hs ih =>
    obtain ⟨s', rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
    simp only [Nat.add_sub_cancel] at ih ⊢
    rw [pow_succ, pow_succ 3]
    omega

theorem k_window {k s w j : ℕ} (hk : k + 1 = 2 ^ s * w) (hs : 2 ≤ s) (hw3 : 3 ∣ w)
    (hu : 3 ^ (s - 1) * w = 2 ^ (2 * j + 3) + 1) :
    32 * 4 ^ j ≤ (k + 1) * (2 * j + 3) ∧ 3 * (k + 1) ≤ 32 * 4 ^ j + 4 := by
  have hb : Odd (2 * j + 3) := ⟨j + 1, by ring⟩
  have h3s : 3 ^ s ∣ 2 ^ (2 * j + 3) + 1 := by
    obtain ⟨s', rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
    simp only [Nat.add_sub_cancel] at hu
    rw [← hu, pow_succ]
    exact mul_dvd_mul_left _ hw3
  have hlte := lte_bound hb h3s
  have hkey : (k + 1) * 3 ^ (s - 1) = 2 ^ s * (2 ^ (2 * j + 3) + 1) := by
    rw [hk, ← hu]; ring
  have h2b : 2 ^ (2 * j + 3) = 8 * 4 ^ j := by
    rw [pow_add, pow_mul]; norm_num; ring
  have hp : 0 < 3 ^ (s - 1) := by positivity
  have h4s : 4 ≤ 2 ^ s := by
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num) hs
  constructor
  · calc 32 * 4 ^ j = 4 * (8 * 4 ^ j) := by ring
      _ ≤ 2 ^ s * (2 ^ (2 * j + 3) + 1) := by
          rw [h2b]; exact Nat.mul_le_mul h4s (Nat.le_add_right _ _)
      _ = (k + 1) * 3 ^ (s - 1) := hkey.symm
      _ ≤ (k + 1) * (2 * j + 3) := Nat.mul_le_mul_left _ hlte
  · have h1 := two_three_le s hs
    have h2 : 3 ^ (s - 1) * (3 * (k + 1)) ≤ 3 ^ (s - 1) * (32 * 4 ^ j + 4) := by
      calc 3 ^ (s - 1) * (3 * (k + 1)) = 3 * ((k + 1) * 3 ^ (s - 1)) := by ring
        _ = 3 * 2 ^ s * (2 ^ (2 * j + 3) + 1) := by rw [hkey]; ring
        _ ≤ 4 * 3 ^ (s - 1) * (2 ^ (2 * j + 3) + 1) := Nat.mul_le_mul_right _ h1
        _ = 3 ^ (s - 1) * (32 * 4 ^ j + 4) := by rw [h2b]; ring
    exact Nat.le_of_mul_le_mul_left h2 hp

theorem j_large {r j k : ℕ} (hr : 37 ≤ r) (h1 : 3 ^ (7 * r) < 16 * k)
    (h2 : 3 * (k + 1) ≤ 32 * 4 ^ j + 4) : 64 ≤ j := by
  by_contra hj
  have hj' : 4 ^ j ≤ 4 ^ 63 := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hP : 3 ^ 259 ≤ 3 ^ (7 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have h3 : 3 ^ 259 > 64 * (32 * 4 ^ 63 + 4) := by decide +kernel
  omega

theorem z_small {k j : ℕ} (hj : 64 ≤ j) (h1 : 32 * 4 ^ j ≤ (k + 1) * (2 * j + 3)) :
    (2 * 3 ^ (j + 2) + 2) ^ 10 < k ^ 9 := by
  have hsl := small_log j hj
  have hk1 : 1 ≤ k := by
    by_contra h0
    have : k = 0 := by omega
    subst this
    have : 2 * j + 3 ≤ 32 * 4 ^ j := by
      have := Nat.lt_pow_self (show 1 < 4 by norm_num) (n := j)
      omega
    have h4 : 4 ^ j ≥ 1 := Nat.one_le_pow _ _ (by norm_num)
    omega
  -- `(k+1)^8 >= 2^(40 + 15 j)`
  have e1 : (32 * 4 ^ j) ^ 8 ≤ ((k + 1) * (2 * j + 3)) ^ 8 := Nat.pow_le_pow_left h1 8
  have e2 : (32 * 4 ^ j) ^ 8 = 2 ^ 40 * 2 ^ (16 * j) := by
    have h4 : (4 : ℕ) ^ j = 2 ^ (2 * j) := by rw [pow_mul]; norm_num
    rw [h4, show (32 : ℕ) = 2 ^ 5 by norm_num]
    ring
  have e3 : (k + 1) ^ 8 * 2 ^ j ≥ 2 ^ 40 * 2 ^ (15 * j) * 2 ^ j := by
    calc 2 ^ 40 * 2 ^ (15 * j) * 2 ^ j = 2 ^ 40 * 2 ^ (16 * j) := by
          rw [mul_assoc, ← pow_add]; congr 2; ring
      _ = (32 * 4 ^ j) ^ 8 := e2.symm
      _ ≤ ((k + 1) * (2 * j + 3)) ^ 8 := e1
      _ = (k + 1) ^ 8 * (2 * j + 3) ^ 8 := by rw [mul_pow]
      _ ≤ (k + 1) ^ 8 * 2 ^ j := Nat.mul_le_mul_left _ hsl
  have e4 : 2 ^ 40 * 2 ^ (15 * j) ≤ (k + 1) ^ 8 :=
    Nat.le_of_mul_le_mul_right e3 (by positivity)
  have e5 : (k + 1) ^ 8 ≤ 2 ^ 8 * k ^ 8 := by
    rw [← mul_pow]
    exact Nat.pow_le_pow_left (by omega) 8
  have e6 : 2 ^ 32 * 2 ^ (15 * j) ≤ k ^ 8 := by
    have : 2 ^ 8 * (2 ^ 32 * 2 ^ (15 * j)) ≤ 2 ^ 8 * k ^ 8 := by
      calc 2 ^ 8 * (2 ^ 32 * 2 ^ (15 * j)) = 2 ^ 40 * 2 ^ (15 * j) := by ring
        _ ≤ (k + 1) ^ 8 := e4
        _ ≤ 2 ^ 8 * k ^ 8 := e5
    exact Nat.le_of_mul_le_mul_left this (by positivity)
  have e7 : 2 ^ (288 + 135 * j) ≤ k ^ 72 := by
    have : (2 ^ 32 * 2 ^ (15 * j)) ^ 9 ≤ (k ^ 8) ^ 9 := Nat.pow_le_pow_left e6 9
    rw [← pow_mul, ← pow_add, ← pow_mul] at this
    calc 2 ^ (288 + 135 * j) = 2 ^ ((32 + 15 * j) * 9) := by congr 1; ring
      _ ≤ k ^ (8 * 9) := this
      _ = k ^ 72 := by norm_num
  -- the endpoint is small
  have z1 : 2 * 3 ^ (j + 2) + 2 ≤ 20 * 3 ^ j := by
    have : 1 ≤ 3 ^ j := Nat.one_le_pow _ _ (by norm_num)
    rw [pow_add]; omega
  have z2 : (2 * 3 ^ (j + 2) + 2) ^ 80 ≤ 2 ^ (400 + 128 * j) := by
    calc (2 * 3 ^ (j + 2) + 2) ^ 80 ≤ (20 * 3 ^ j) ^ 80 := Nat.pow_le_pow_left z1 80
      _ = 20 ^ 80 * (3 ^ 5) ^ (16 * j) := by rw [mul_pow, ← pow_mul, ← pow_mul]; congr 2; ring
      _ ≤ 2 ^ 400 * (2 ^ 8) ^ (16 * j) := by
          apply Nat.mul_le_mul (by decide +kernel) (Nat.pow_le_pow_left (by norm_num) _)
      _ = 2 ^ (400 + 128 * j) := by rw [← pow_mul, ← pow_add]; congr 1; ring
  have z3 : 2 ^ (400 + 128 * j) < 2 ^ (288 + 135 * j) :=
    Nat.pow_lt_pow_right (by norm_num) (by omega)
  have z4 : ((2 * 3 ^ (j + 2) + 2) ^ 10) ^ 8 < (k ^ 9) ^ 8 := by
    rw [← pow_mul, ← pow_mul]
    calc (2 * 3 ^ (j + 2) + 2) ^ (10 * 8) < 2 ^ (288 + 135 * j) := by
          rw [show 10 * 8 = 80 by norm_num]; exact lt_of_le_of_lt z2 z3
      _ ≤ k ^ 72 := e7
      _ = k ^ (9 * 8) := by norm_num
  exact lt_of_pow_lt_pow_left₀ 8 (Nat.zero_le _) z4

theorem price_paid {r t n k j : ℕ} (h1 : 3 ^ (7 * r) < 16 * k) (hr : 37 ≤ r)
    (h2 : 3 ^ (252 * t) < 32 * 3 ^ 36 * k)
    (h3 : 2 ^ (11 * r + 399 * t + 19) * k < 3 ^ (7 * r + 252 * t + 10) * (n + 64))
    (hz : (2 * 3 ^ (j + 2) + 2) ^ 10 < k ^ 9) (hj : 64 ≤ j) : 2 * 3 ^ (j + 2) + 2 < n := by
  have hcp := coeff_power h1 h2
  have hP : 3 ^ 259 ≤ 3 ^ (7 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hkbig : 2 ^ 13 ≤ k := by
    have : 2 ^ 13 ≤ 3 ^ 259 := by decide +kernel
    omega
  have hz64 : 64 ≤ 2 * 3 ^ (j + 2) + 2 := by
    have : 3 ^ 66 ≤ 3 ^ (j + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h66 : 100 ≤ 3 ^ 66 := by decide +kernel
    omega
  set z := 2 * 3 ^ (j + 2) + 2 with hzdef
  have hk8 : 2 ^ 100 ≤ k ^ 8 := by
    calc 2 ^ 100 ≤ (2 ^ 13) ^ 8 := by decide +kernel
      _ ≤ k ^ 8 := Nat.pow_le_pow_left hkbig 8
  have hz98 : (z + 64) ^ 100 ≤ k ^ 98 := by
    calc (z + 64) ^ 100 ≤ (2 * z) ^ 100 := Nat.pow_le_pow_left (by omega) 100
      _ = 2 ^ 100 * (z ^ 10) ^ 10 := by rw [mul_pow, ← pow_mul]
      _ ≤ 2 ^ 100 * (k ^ 9) ^ 10 :=
          Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hz.le 10)
      _ = 2 ^ 100 * k ^ 90 := by rw [← pow_mul]
      _ ≤ k ^ 8 * k ^ 90 := Nat.mul_le_mul_right _ hk8
      _ = k ^ 98 := by rw [← pow_add]
  have hfin : (3 ^ (7 * r + 252 * t + 10) * (z + 64)) ^ 100 < (2 ^ (11 * r + 399 * t + 19) * k) ^ 100 := by
    calc (3 ^ (7 * r + 252 * t + 10) * (z + 64)) ^ 100
        = (3 ^ (7 * r + 252 * t + 10)) ^ 100 * (z + 64) ^ 100 := by rw [mul_pow]
      _ < (2 ^ (11 * r + 399 * t + 19)) ^ 100 * k ^ 2 * (z + 64) ^ 100 :=
          Nat.mul_lt_mul_of_pos_right hcp (by positivity)
      _ ≤ (2 ^ (11 * r + 399 * t + 19)) ^ 100 * k ^ 2 * k ^ 98 :=
          Nat.mul_le_mul_left _ hz98
      _ = (2 ^ (11 * r + 399 * t + 19) * k) ^ 100 := by ring
  have h4 := lt_of_pow_lt_pow_left₀ 100 (Nat.zero_le _) hfin
  have h5 : 3 ^ (7 * r + 252 * t + 10) * (z + 64) < 3 ^ (7 * r + 252 * t + 10) * (n + 64) :=
    lt_trans h4 h3
  have h6 := Nat.lt_of_mul_lt_mul_left h5
  omega

/-! ### The complementary return -/

theorem return_runs {r t n k u s w : ℕ}
    (hk : run (sourcePrefix r t ++ pTail) n = some k)
    (hh : run (headPrefix r t ++ qTail) (hOf n) = some (3 * k - 1))
    (hkw : k + 1 = 2 ^ s * w) (hs : 2 ≤ s) (hu : 4 * u + 1 = 3 ^ (s - 1) * w) :
    run (returnSource r t s) n = some (9 * u + 2) ∧
      run (returnHead r t s) (hOf n) = some u := by
  obtain ⟨s', rfl⟩ : ∃ s', s = s' + 2 := ⟨s - 2, by omega⟩
  obtain ⟨-, hEOl, hEE, hEEl⟩ := cert_tails
  have hu' : 4 * u + 1 = 3 ^ (s' + 1) * w := by
    rw [hu]; rfl
  have hwpos : 0 < w := by
    rcases Nat.eq_zero_or_pos w with h0 | h0
    · subst h0; simp at hkw
    · exact h0
  have hX : 0 < 2 ^ s' * w := by positivity
  have hkX : k + 1 = 4 * (2 ^ s' * w) := by rw [hkw]; ring
  constructor
  · have hz : run (pow [Letter.O] (s' + 2)) k = some (12 * u + 2) := by
      rw [Opow_iff]
      have : 3 ^ (s' + 2) * (k + 1) = 2 ^ (s' + 2) * (12 * u + 3) := by
        rw [hkw]
        have e : 12 * u + 3 = 3 * (4 * u + 1) := by ring
        rw [e, hu']; ring
      rw [show 12 * u + 2 + 1 = 12 * u + 3 by ring, this]
    have hEO : run (word "EO") (12 * u + 2) = some (9 * u + 2) := by
      apply run_of_eq
      rw [cert_tails.1, hEOl]
      norm_num
      omega
    unfold returnSource
    exact run_append_of (run_append_of hk hz) hEO
  · have hg : run (word "EE") (3 * k - 1) = some (3 * (2 ^ s' * w) - 1) := by
      apply run_of_eq
      rw [hEE, hEEl]
      norm_num
      omega
    have hp : run (pow [Letter.O] s') (3 * (2 ^ s' * w) - 1) = some (4 * u) := by
      rw [Opow_iff]
      have e1 : 3 * (2 ^ s' * w) - 1 + 1 = 3 * (2 ^ s' * w) := by omega
      have e2 : 4 * u + 1 = 3 ^ (s' + 1) * w := hu'
      rw [e1, e2]; ring
    have hEE2 : run (word "EE") (4 * u) = some u := by
      apply run_of_eq
      rw [hEE, hEEl]
      norm_num
    unfold returnHead
    rw [show s' + 2 - 2 = s' by omega]
    exact run_append_of (run_append_of (run_append_of hh hg) hp) hEE2

theorem EO_pow_run (j : ℕ) : ∀ v : ℕ,
    run (pow (word "EO") j) (9 * 4 ^ j * v + 2) = some (3 ^ (j + 2) * v + 2) := by
  induction j with
  | zero => intro v; simp [pow_zero_word, run_nil]
  | succ j ih =>
    intro v
    rw [pow_succ_word]
    have h1 : run (word "EO") (9 * 4 ^ (j + 1) * v + 2) = some (9 * 4 ^ j * (3 * v) + 2) := by
      apply run_of_eq
      rw [cert_tails.1, cert_tails.2.1]
      norm_num
      ring
    refine run_append_of h1 ?_
    rw [ih (3 * v)]
    congr 2
    ring

theorem E_pow_run (j : ℕ) : ∀ v : ℕ, run (pow (word "E") (2 * j)) (4 ^ j * v) = some v := by
  induction j with
  | zero => intro v; simp [pow_zero_word, run_nil]
  | succ j ih =>
    intro v
    rw [show 2 * (j + 1) = 2 + 2 * j by ring, pow_add_word]
    have h2 : pow (word "E") 2 = word "EE" := by decide +kernel
    have h1 : run (pow (word "E") 2) (4 ^ (j + 1) * v) = some (4 ^ j * v) := by
      rw [h2]
      apply run_of_eq
      rw [cert_tails.2.2.1, cert_tails.2.2.2]
      norm_num
      ring
    exact run_append_of h1 (ih v)

theorem v_mod_three {s u j v : ℕ} (hs : 2 ≤ s) (w : ℕ) (hu : 4 * u + 1 = 3 ^ (s - 1) * w)
    (huv : u = 4 ^ j * v) : v % 3 = 2 := by
  have h3 : 3 ∣ 3 ^ (s - 1) := dvd_pow_self 3 (by omega)
  have h4 : 3 ∣ 4 * u + 1 := by rw [hu]; exact Dvd.dvd.mul_right h3 w
  have hu3 : u % 3 = 2 := by omega
  have h41 : 4 ^ j % 3 = 1 := by
    rw [Nat.pow_mod]; norm_num
  have : u % 3 = (4 ^ j % 3) * (v % 3) % 3 := by rw [huv, Nat.mul_mod]
  rw [h41] at this
  omega

/-! ### The claim -/

theorem native_bounds {r t n Y k w : ℕ} (hr : 37 ≤ r) (hw : 0 < w)
    (hmod : 2 ^ (11 * r + 3) * w ≡ 47 [MOD 27]) (hnO : n = nOf r w)
    (hY : Y % 65536 = 4804) (hs : run (sourcePrefix r t) n = some (3 * Y - 17))
    (hYk : 65536 * k + 54220 = 19683 * Y) :
    3 ^ (7 * r) < 16 * k ∧ 3 ^ (252 * t) < 32 * 3 ^ 36 * k ∧
      2 ^ (11 * r + 399 * t + 19) * k < 3 ^ (7 * r + 252 * t + 10) * (n + 64) := by
  obtain ⟨za, z0, zb, z0', hn3, -, -, hza, hz0, hz0Y, -⟩ := prefix_runs hr hw hmod
  rw [← hnO] at hn3 hza
  unfold sourcePrefix at hs
  rw [run_append, run_append, hza, Option.bind_some, hz0, Option.bind_some] at hs
  obtain ⟨Y1, hY1, hM⟩ := B_chain (7 * t) z0 (3 ^ (7 * r) * w) (3 * Y - 17) hz0Y hs
  have hYe : Y1 = Y := by omega
  rw [hYe] at hM
  exact k_bounds hr hw hn3 (by omega) hM

theorem claim : statement := by
  intro r t n Y hr ht hfam hY
  obtain ⟨w, hw0, hwodd, hmod, hnO, -, -, -, hs, hh⟩ := hfam
  obtain ⟨k, hk, hhk, hYk⟩ := endpoints hY hs hh
  refine ⟨k, hk, hhk, fun hs2 u hu0 hu => ?_⟩
  obtain ⟨s, w', hw'odd, hkw⟩ := exists_two_adic (x := k)
  obtain ⟨hsk, hwk⟩ := sOf_wOf hw'odd hkw
  rw [hsk] at hs2 ⊢
  rw [hsk, hwk] at hu
  obtain ⟨hsrc, hhead⟩ := return_runs hk hhk hkw hs2 hu
  have hpaid : ∀ j v : ℕ, u = 4 ^ j * v → v = 2 → 3 ^ (j + 2) * v + 2 < n := by
    intro j v huv hv2
    subst hv2
    have hk9 : k % 9 = 2 := by omega
    have h3w : 3 ∣ w' := by
      have h3 : 3 ∣ 2 ^ s * w' := by
        rw [← hkw]; omega
      rcases (Nat.Prime.dvd_mul Nat.prime_three).1 h3 with h | h
      · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
        omega
      · exact h
    have h2b : 2 ^ (2 * j + 3) = 8 * 4 ^ j := by
      rw [pow_add, pow_mul]; norm_num; ring
    have hu2 : 3 ^ (s - 1) * w' = 2 ^ (2 * j + 3) + 1 := by
      rw [← hu, huv, h2b]; ring
    obtain ⟨hw1, hw2⟩ := k_window hkw hs2 h3w hu2
    obtain ⟨hA, hB, hC⟩ := native_bounds hr hw0 hmod hnO hY hs hYk
    have hj := j_large hr hA hw2
    have hz := z_small hj hw1
    have := price_paid hA hr hB hC hz hj
    omega
  refine ⟨hsrc, hhead, fun j v huv => ⟨?_, ?_, v_mod_three hs2 w' hu huv, hpaid j v huv, ?_⟩⟩
  · have e : 9 * u + 2 = 9 * 4 ^ j * v + 2 := by rw [huv]; ring
    exact run_append_of hsrc (by rw [e]; exact EO_pow_run j v)
  · exact run_append_of hhead (by rw [huv]; exact E_pow_run j v)
  · have hm := v_mod_three hs2 w' hu huv
    rintro (h | h)
    · omega
    · exact hpaid j v huv h

end Collatz.L8262
