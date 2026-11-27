/-
Collatz/G2Divergence/L789_ReciprocalCarryStrip/Proof.lean -- proof of
claim L789.

Wiki claim: wiki/theory/g2_divergence/L789_reciprocal_carry_strip (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Partial sums and telescoping: `ps d N = ∑_{n<N} d_n 2^n`, and a
  carry relation `f_n + C_n = g_n + 2 C_(n+1)` with `C_0 = 0` sums to
  `ps f N = ps g N + 2^N C_N` (`telescope`), the prose's (3).
* 2-adic bookkeeping: an element divisible by every `2^N` is zero
  (`eq_zero_of_dvd`, through `toZModPow`), odd integers are units
  (`isUnit_of_odd`), digit streams determine their 2-adic integer
  (`IsDigits.unique`), and every 2-adic integer has one, peeled off one
  bit at a time (`digits_exist`).
* The strip: the cell relations (1) and (2) hold exactly for every
  solution (`IsStrip.add_rel`, `IsStrip.div_rel`); summing them and the
  delayed feedback (`ps_stripH`, `dvd_delay`) gives
  `(3^k - 2^a) X_(<N) ≡ U_(<N) (mod 2^N)` (`IsStrip.cong`), the prose's
  (4), and since `3^k - 2^a` is odd the output digits are exactly those
  of `U/(3^k - 2^a)` (`IsStrip.digits_iff`). The carry alphabets
  follow by induction on the column (`IsStrip.carry_bounds`); causality
  gives uniqueness column by column (`IsStrip.col_eq`,
  `IsStrip.unique`).
* The cell machine: the two cell rules compute the strip's `%` and `/`
  (`addCell_fst`, `divCell_snd`, ...), the shift register holds the
  last `a` outputs (`delay_inv`), so the machine's run is a strip
  solution (`machine_isStrip`), which gives existence (`strip_exists`)
  and, by uniqueness, the machine's output for every solution
  (`machine_out`); the cell and state counts are direct.
* Anchors: `g Q ≡ -sigma (mod P)` from `Q Q^(-1) = 1` in `ZMod P`,
  `g ≠ 0` since `P > 1`, the bounds `0 < g Q + sigma < P Q` place `b`
  in `[0, Q)`, and `b P ≡ sigma (mod Q)` identifies it
  (`anchor_facts`). The adder adds digit streams (`addOut_digits`), the
  integer input has its two's-complement digits (`intBits_digits`), and
  `E_0 E_1 = eta P Q` turns the cascade into `-gs/P - eta v/(P Q)`,
  which is `-bt/Q` whenever `eta v = gs Q - bt P` (`cascade_of`); the
  two instances `v = -sigma eta` and `v = -eta h` use `eta^2 = 1`.
* The wall code: the decoder's matrix is the Toeplitz matrix of the
  corrected bits cast into `ZMod (2^p)` (`decoder_eq`, through
  `RingHom.map_det`); the Leibniz bound `|S| ≤ (m+1)! ≤ (H+1)!`
  (`toeplitz_abs_le`, `Matrix.det_le`) and `(H+1)! < 2^(p-1)` make the
  signed representative exact (`signedRep_cast`); the radius-H code is
  the decoder at `p = q + (H+1)!`.
-/
import Collatz.G2Divergence.L789_ReciprocalCarryStrip.Statement
import Mathlib.NumberTheory.Padics.RingHoms
import Mathlib.LinearAlgebra.Matrix.AbsoluteValue
import Mathlib.Tactic.LinearCombination

namespace Collatz.L789

open Finset

/-! Partial digit sums -/

/-- The integer partial sum `∑_{n<N} d_n 2^n`. -/
def ps (d : ℕ → ℤ) (N : ℕ) : ℤ :=
  ∑ n ∈ range N, d n * 2 ^ n

theorem ps_zero (d : ℕ → ℤ) : ps d 0 = 0 := by
  simp [ps]

theorem ps_succ (d : ℕ → ℤ) (N : ℕ) : ps d (N + 1) = ps d N + d N * 2 ^ N := by
  simp [ps, sum_range_succ]

theorem ps_cast (d : ℕ → ℤ) (N : ℕ) :
    ((ps d N : ℤ) : ℤ_[2]) = ∑ n ∈ range N, (d n : ℤ_[2]) * 2 ^ n := by
  simp [ps]

theorem ps_append (d : ℕ → ℤ) (M L : ℕ) :
    ps d (M + L) = ps d M + 2 ^ M * ps (fun n => d (M + n)) L := by
  induction L with
  | zero => simp [ps_zero]
  | succ L ih => rw [← add_assoc, ps_succ, ps_succ, ih, pow_add]; ring

theorem ps_add_fun (d d' : ℕ → ℤ) (N : ℕ) :
    ps (fun n => d n + d' n) N = ps d N + ps d' N := by
  simp [ps, add_mul, sum_add_distrib]

theorem ps_mul_fun (r : ℤ) (d : ℕ → ℤ) (N : ℕ) :
    ps (fun n => r * d n) N = r * ps d N := by
  simp [ps, mul_sum, mul_assoc]

/-- Summing a carry relation `f_n + C_n = g_n + 2 C_(n+1)` with `C_0 = 0`
against `2^n` telescopes. -/
theorem telescope (f g C : ℕ → ℤ) (h0 : C 0 = 0)
    (h : ∀ n, f n + C n = g n + 2 * C (n + 1)) (N : ℕ) :
    ps f N = ps g N + 2 ^ N * C N := by
  induction N with
  | zero => simp [ps_zero, h0]
  | succ N ih =>
    rw [ps_succ, ps_succ, ih, pow_succ]
    linear_combination (2 : ℤ) ^ N * h N

/-! 2-adic bookkeeping -/

theorem dvd_cast {N : ℕ} {m : ℤ} (h : (2 : ℤ) ^ N ∣ m) : (2 : ℤ_[2]) ^ N ∣ (m : ℤ_[2]) := by
  obtain ⟨w, rfl⟩ := h
  exact ⟨w, by push_cast; ring⟩

theorem eq_zero_of_dvd {y : ℤ_[2]} (h : ∀ N : ℕ, (2 : ℤ_[2]) ^ N ∣ y) : y = 0 := by
  refine PadicInt.ext_of_toZModPow.mp fun N => ?_
  obtain ⟨w, hw⟩ := h N
  have h2 : ((2 : ZMod (2 ^ N))) ^ N = 0 := by
    have := ZMod.natCast_self (2 ^ N)
    push_cast at this
    exact this
  rw [hw, map_mul, map_pow, map_ofNat, h2, zero_mul, map_zero]

theorem isUnit_of_odd {m : ℤ} (hm : Odd m) : IsUnit (m : ℤ_[2]) := by
  rw [PadicInt.isUnit_iff]
  refine le_antisymm (PadicInt.norm_le_one _) (not_lt.mp fun hlt => ?_)
  rw [PadicInt.norm_int_lt_one_iff_dvd] at hlt
  exact (Int.not_even_iff_odd.mpr hm) (even_iff_two_dvd.mpr (by exact_mod_cast hlt))

theorem expE_odd {a k : ℕ} (ha : 1 ≤ a) : Odd (expE a k) := by
  unfold expE
  exact Odd.sub_even (Odd.pow (by decide)) ((even_two).pow_of_ne_zero (by omega))

theorem coeff_cast (a k : ℕ) : ((3 : ℤ_[2]) ^ k - 2 ^ a) = ((expE a k : ℤ) : ℤ_[2]) := by
  simp [expE]

theorem IsDigits.unique {d : ℕ → ℤ} {X X' : ℤ_[2]} (h : IsDigits d X) (h' : IsDigits d X') :
    X = X' := by
  refine sub_eq_zero.mp (eq_zero_of_dvd fun N => ?_)
  have := dvd_sub (h.2 N) (h'.2 N)
  rwa [sub_sub_sub_cancel_right] at this

theorem isDigits_of {d : ℕ → ℤ} {X : ℤ_[2]} (hb : ∀ n, d n = 0 ∨ d n = 1)
    (h : ∀ N : ℕ, (2 : ℤ_[2]) ^ N ∣ X - (ps d N : ℤ_[2])) : IsDigits d X :=
  ⟨hb, fun N => by rw [← ps_cast]; exact h N⟩

theorem exists_bit (Y : ℤ_[2]) : ∃ b : ℤ, (b = 0 ∨ b = 1) ∧ (2 : ℤ_[2]) ∣ Y - b := by
  refine ⟨((PadicInt.toZModPow 1 Y).val : ℤ), ?_, ?_⟩
  · have := ZMod.val_lt (PadicInt.toZModPow 1 Y)
    simp only [pow_one] at this
    omega
  · have hk : Y - (((PadicInt.toZModPow 1 Y).val : ℤ) : ℤ_[2]) ∈
        RingHom.ker (PadicInt.toZModPow (p := 2) 1) := by
      rw [RingHom.mem_ker, map_sub, map_intCast, Int.cast_natCast, ZMod.natCast_zmod_val,
        sub_self]
    rw [PadicInt.ker_toZModPow, Ideal.mem_span_singleton] at hk
    simpa using hk

/-- Every 2-adic integer has a binary digit expansion. -/
theorem digits_exist (X : ℤ_[2]) : ∃ d : ℕ → ℤ, IsDigits d X := by
  choose bit hbit hdvd using exists_bit
  choose quo hquo using hdvd
  refine ⟨fun n => bit (quo^[n] X), isDigits_of (fun n => hbit _) fun N => ?_⟩
  have key : ∀ N, X = (ps (fun n => bit (quo^[n] X)) N : ℤ_[2]) + 2 ^ N * quo^[N] X := by
    intro N
    induction N with
    | zero => simp [ps_zero]
    | succ N ih =>
      rw [ps_succ, Function.iterate_succ_apply']
      have h1 := hquo (quo^[N] X)
      push_cast
      rw [pow_succ]
      linear_combination ih + (2 : ℤ_[2]) ^ N * h1
  exact ⟨quo^[N] X, by linear_combination key N⟩

/-! The strip: carry relations, telescoping and digits -/

section Strip

variable {a k : ℕ} {u e x : ℕ → ℤ} {c z : ℕ → ℕ → ℤ}

theorem IsStrip.z_zero (hs : IsStrip a k u e c z x) (n : ℕ) :
    z 0 n = (u n + stripH a x n + e n) % 2 :=
  (hs.2.2 n).1

theorem IsStrip.e_succ (hs : IsStrip a k u e c z x) (n : ℕ) :
    e (n + 1) = (u n + stripH a x n + e n) / 2 :=
  (hs.2.2 n).2.1

theorem IsStrip.z_row (hs : IsStrip a k u e c z x) {j : ℕ} (hj : 1 ≤ j) (hjk : j ≤ k) (n : ℕ) :
    z j n = (z (j - 1) n - c j n) % 2 :=
  ((hs.2.2 n).2.2.1 j hj hjk).1

theorem IsStrip.c_succ (hs : IsStrip a k u e c z x) {j : ℕ} (hj : 1 ≤ j) (hjk : j ≤ k) (n : ℕ) :
    c j (n + 1) = (3 * z j n + c j n - z (j - 1) n) / 2 :=
  ((hs.2.2 n).2.2.1 j hj hjk).2

theorem IsStrip.x_eq (hs : IsStrip a k u e c z x) (n : ℕ) : x n = z k n :=
  (hs.2.2 n).2.2.2

/-- The addition cell relation (1): `u + h + e = z + 2 e'`. -/
theorem IsStrip.add_rel (hs : IsStrip a k u e c z x) (n : ℕ) :
    (u n + stripH a x n) + e n = z 0 n + 2 * e (n + 1) := by
  rw [hs.z_zero, hs.e_succ]; omega

/-- The division cell relation (2): `3 w + c = z + 2 c'`. -/
theorem IsStrip.div_rel (hs : IsStrip a k u e c z x) {j : ℕ} (hj : 1 ≤ j) (hjk : j ≤ k)
    (n : ℕ) : 3 * z j n + c j n = z (j - 1) n + 2 * c j (n + 1) := by
  rw [hs.c_succ hj hjk, hs.z_row hj hjk]; omega

theorem IsStrip.z_bit (hs : IsStrip a k u e c z x) {j : ℕ} (hjk : j ≤ k) (n : ℕ) :
    z j n = 0 ∨ z j n = 1 := by
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · rw [hs.z_zero]; omega
  · rw [hs.z_row hj hjk]; omega

theorem IsStrip.x_bit (hs : IsStrip a k u e c z x) (n : ℕ) : x n = 0 ∨ x n = 1 := by
  rw [hs.x_eq]; exact hs.z_bit le_rfl n

theorem stripH_bit {x : ℕ → ℤ} (hx : ∀ n, x n = 0 ∨ x n = 1) (n : ℕ) :
    stripH a x n = 0 ∨ stripH a x n = 1 := by
  unfold stripH; split_ifs
  · exact hx _
  · exact Or.inl rfl

/-- The carry alphabets: `e_n ∈ {0,1}` and `c_(j,n) ∈ {0,1,2}`. -/
theorem IsStrip.carry_bounds (hs : IsStrip a k u e c z x) (hu : ∀ n, u n = 0 ∨ u n = 1)
    (n : ℕ) :
    (e n = 0 ∨ e n = 1) ∧ (∀ j, 1 ≤ j → j ≤ k → c j n = 0 ∨ c j n = 1 ∨ c j n = 2) := by
  induction n with
  | zero => exact ⟨Or.inl hs.1, fun j hj hjk => Or.inl (hs.2.1 j hj hjk)⟩
  | succ n ih =>
    refine ⟨?_, fun j hj hjk => ?_⟩
    · have h1 := hu n
      have h2 := stripH_bit (a := a) hs.x_bit n
      have h3 := ih.1
      rw [hs.e_succ]; omega
    · have h1 := hs.z_bit (j := j - 1) (by omega) n
      have h2 := ih.2 j hj hjk
      rw [hs.c_succ hj hjk, hs.z_row hj hjk]; omega

theorem ps_stripH (x : ℕ → ℤ) (N : ℕ) : ps (stripH a x) N = 2 ^ a * ps x (N - a) := by
  induction N with
  | zero => simp [ps_zero]
  | succ N ih =>
    rw [ps_succ, ih]
    unfold stripH
    split_ifs with h
    · rw [show N + 1 - a = (N - a) + 1 by omega, ps_succ,
        show (2 : ℤ) ^ N = 2 ^ a * 2 ^ (N - a) by rw [← pow_add]; congr 1; omega]
      ring
    · rw [show N + 1 - a = N - a by omega]; ring

theorem dvd_delay (x : ℕ → ℤ) (N : ℕ) : (2 : ℤ) ^ N ∣ 2 ^ a * (ps x N - ps x (N - a)) := by
  by_cases h : a ≤ N
  · have := ps_append x (N - a) a
    rw [show N - a + a = N by omega] at this
    rw [this, add_sub_cancel_left, ← mul_assoc, ← pow_add, show a + (N - a) = N by omega]
    exact dvd_mul_right _ _
  · rw [show N - a = 0 by omega, ps_zero, sub_zero]
    exact Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) _

/-- The strip's digit congruence `(3^k - 2^a) X_(<N) ≡ U_(<N) (mod 2^N)`. -/
theorem IsStrip.cong (hs : IsStrip a k u e c z x) (N : ℕ) :
    (2 : ℤ) ^ N ∣ expE a k * ps x N - ps u N := by
  -- the addition cell, summed
  have hadd := telescope (fun n => u n + stripH a x n) (z 0) e hs.1 hs.add_rel N
  rw [ps_add_fun, ps_stripH] at hadd
  -- the division chain, summed
  have hdiv : ∀ j, j ≤ k → (2 : ℤ) ^ N ∣ 3 ^ j * ps (z j) N - ps (z 0) N := by
    intro j hjk
    induction j with
    | zero => simp
    | succ j ih =>
      have ht := telescope (fun n => 3 * z (j + 1) n) (z j) (c (j + 1)) (hs.2.1 _ (by omega) hjk)
        (fun n => by simpa using hs.div_rel (j := j + 1) (by omega) hjk n) N
      rw [ps_mul_fun] at ht
      have e1 : 3 ^ (j + 1) * ps (z (j + 1)) N - ps (z 0) N =
          (3 ^ j * ps (z j) N - ps (z 0) N) + 2 ^ N * (3 ^ j * c (j + 1) N) := by
        rw [pow_succ]; linear_combination (3 : ℤ) ^ j * ht
      rw [e1]
      exact dvd_add (ih (by omega)) (dvd_mul_right _ _)
  have hx : ps x N = ps (z k) N := by simp [ps, hs.x_eq]
  have e2 : expE a k * ps x N - ps u N =
      (3 ^ k * ps (z k) N - ps (z 0) N) - 2 ^ a * (ps x N - ps x (N - a)) - 2 ^ N * e N := by
    unfold expE; rw [← hx]; linear_combination -hadd
  rw [e2]
  exact dvd_sub (dvd_sub (hdiv k le_rfl) (dvd_delay x N)) (dvd_mul_right _ _)

/-- The strip output is the digit stream of `U / (3^k - 2^a)`. -/
theorem IsStrip.digits_iff (ha : 1 ≤ a) (hs : IsStrip a k u e c z x) {U : ℤ_[2]}
    (hu : IsDigits u U) (X : ℤ_[2]) :
    ((3 : ℤ_[2]) ^ k - 2 ^ a) * X = U ↔ IsDigits x X := by
  rw [coeff_cast]
  have hD := isUnit_of_odd (expE_odd (k := k) ha)
  have fwd : ∀ X : ℤ_[2], ((expE a k : ℤ) : ℤ_[2]) * X = U → IsDigits x X := by
    intro X hX
    refine isDigits_of hs.x_bit fun N => ?_
    have h1 := dvd_cast (hs.cong N)
    have h2 := hu.2 N
    rw [← ps_cast] at h2
    have h3 : (2 : ℤ_[2]) ^ N ∣ ((expE a k : ℤ) : ℤ_[2]) * ((ps x N : ℤ_[2]) - X) := by
      have e3 : ((expE a k : ℤ) : ℤ_[2]) * ((ps x N : ℤ_[2]) - X) =
          ((expE a k * ps x N - ps u N : ℤ) : ℤ_[2]) - (U - (ps u N : ℤ_[2])) := by
        push_cast; rw [← hX]; ring
      rw [e3]; exact dvd_sub h1 h2
    rw [hD.dvd_mul_left] at h3
    rw [← neg_sub]; exact (dvd_neg).mpr h3
  refine ⟨fwd X, fun hX => ?_⟩
  obtain ⟨v, hv⟩ := hD
  have h0 : ((expE a k : ℤ) : ℤ_[2]) * (↑v⁻¹ * U) = U := by
    rw [← hv, Units.mul_inv_cancel_left]
  rw [hX.unique (fwd _ h0), h0]

/-- Agreement of two solutions column by column. -/
theorem IsStrip.col_eq {e' x' : ℕ → ℤ} {c' z' : ℕ → ℕ → ℤ}
    (hs : IsStrip a k u e c z x) (hs' : IsStrip a k u e' c' z' x') (n : ℕ)
    (hh : stripH a x n = stripH a x' n) (he : e n = e' n)
    (hc : ∀ j, 1 ≤ j → j ≤ k → c j n = c' j n) : ∀ j, j ≤ k → z j n = z' j n := by
  intro j hjk
  induction j with
  | zero => rw [hs.z_zero, hs'.z_zero, hh, he]
  | succ j ih =>
    rw [hs.z_row (by omega) hjk, hs'.z_row (by omega) hjk, Nat.add_sub_cancel,
      ih (by omega), hc _ (by omega) hjk]

theorem IsStrip.unique (ha : 1 ≤ a) {e' x' : ℕ → ℤ} {c' z' : ℕ → ℕ → ℤ}
    (hs : IsStrip a k u e c z x) (hs' : IsStrip a k u e' c' z' x') :
    e = e' ∧ x = x' ∧ (∀ j, 1 ≤ j → j ≤ k → c j = c' j) ∧ (∀ j, j ≤ k → z j = z' j) := by
  have key : ∀ n, e n = e' n ∧ (∀ j, 1 ≤ j → j ≤ k → c j n = c' j n) ∧
      ∀ m, m < n → x m = x' m := by
    intro n
    induction n with
    | zero => exact ⟨by rw [hs.1, hs'.1], fun j hj hjk => by rw [hs.2.1 j hj hjk,
        hs'.2.1 j hj hjk], fun m hm => absurd hm (Nat.not_lt_zero _)⟩
    | succ n ih =>
      have hh : stripH a x n = stripH a x' n := by
        unfold stripH; split_ifs
        · exact ih.2.2 _ (by omega)
        · rfl
      have hz := hs.col_eq hs' n hh ih.1 ih.2.1
      refine ⟨?_, fun j hj hjk => ?_, fun m hm => ?_⟩
      · rw [hs.e_succ, hs'.e_succ, hh, ih.1]
      · rw [hs.c_succ hj hjk, hs'.c_succ hj hjk, hz j hjk, hz (j - 1) (by omega),
          ih.2.1 j hj hjk]
      · rcases Nat.lt_succ_iff_lt_or_eq.mp hm with hm | rfl
        · exact ih.2.2 m hm
        · rw [hs.x_eq, hs'.x_eq, hz k le_rfl]
  refine ⟨funext fun n => (key n).1, funext fun n => (key (n + 1)).2.2 n (Nat.lt_succ_self n),
    fun j hj hjk => funext fun n => (key n).2.1 j hj hjk, fun j hjk => funext fun n => ?_⟩
  have hh : stripH a x n = stripH a x' n := by
    unfold stripH; split_ifs
    · exact (key n).2.2 _ (by omega)
    · rfl
  exact hs.col_eq hs' n hh (key n).1 (key n).2.1 j hjk

end Strip

/-! The cell machine -/

section Machine

theorem addCell_fst (u h e : Fin 2) :
    ((addCell u h e).1.val : ℤ) = ((u.val : ℤ) + h.val + e.val) % 2 := by
  show (((u.val + h.val + e.val) % 2 : ℕ) : ℤ) = _
  omega

theorem addCell_snd (u h e : Fin 2) :
    ((addCell u h e).2.val : ℤ) = ((u.val : ℤ) + h.val + e.val) / 2 := by
  show (((u.val + h.val + e.val) / 2 : ℕ) : ℤ) = _
  omega

theorem divCell_fst (z : Fin 2) (c : Fin 3) :
    ((divCell z c).1.val : ℤ) = ((z.val : ℤ) - c.val) % 2 := by
  show (((((z.val : ℤ) - c.val) % 2).toNat : ℕ) : ℤ) = _
  omega

theorem divCell_snd (z : Fin 2) (c : Fin 3) :
    ((divCell z c).2.val : ℤ) = (3 * (((z.val : ℤ) - c.val) % 2) + c.val - z.val) / 2 := by
  have := z.isLt
  have := c.isLt
  show ((((3 * (((z.val : ℤ) - c.val) % 2) + c.val - z.val) / 2).toNat : ℕ) : ℤ) = _
  omega

theorem divChain_succ {k : ℕ} (z0 : Fin 2) (cs : Fin k → Fin 3) {j : ℕ} (h : j < k) :
    divChain z0 cs (j + 1) = (divCell (divChain z0 cs j) (cs ⟨j, h⟩)).1 := by
  rw [divChain, dite_eq_left h]

variable {a k : ℕ} (b : ℕ → Fin 2)

/-- The delay bit read as `h`. -/
def mH (st : MState a k) : Fin 2 :=
  if ha : 0 < a then st.1 ⟨0, ha⟩ else 0

/-- The division-chain bits at column `n`. -/
def mz (j n : ℕ) : Fin 2 :=
  divChain (addCell (b n) (mH (machineRun a k b n)) (machineRun a k b n).2.1).1
    (machineRun a k b n).2.2 j

theorem run_succ_delay (n : ℕ) (i : Fin a) :
    (machineRun a k b (n + 1)).1 i =
      if hi : i.val + 1 < a then (machineRun a k b n).1 ⟨i.val + 1, hi⟩ else machineOut a k b n :=
  rfl

theorem run_succ_div (n : ℕ) (j : Fin k) :
    (machineRun a k b (n + 1)).2.2 j =
      (divCell (mz (a := a) (k := k) b j.val n) ((machineRun a k b n).2.2 j)).2 :=
  rfl

/-- The delay register holds the last `a` outputs (zero before column 0). -/
theorem delay_inv (n : ℕ) (i : Fin a) :
    (((machineRun a k b n).1 i).val : ℤ) =
      if a ≤ n + i.val then ((machineOut a k b (n + i.val - a)).val : ℤ) else 0 := by
  induction n generalizing i with
  | zero =>
    have := i.isLt
    rw [ite_eq_right (by omega)]
    rfl
  | succ n ih =>
    rw [run_succ_delay]
    split_ifs with hi h2 h2
    · rw [ih]; simp only [show n + (i.val + 1) = n + 1 + i.val by omega, ite_eq_left h2]
    · rw [ih]; simp only [show n + (i.val + 1) = n + 1 + i.val by omega, ite_eq_right h2]
    · rw [show n + 1 + i.val - a = n by omega]
    · omega

/-- The machine's adder carry as `e_n`: with `mC`, `mZ`, `mX` the strip
solution read off the machine. -/
def mE (n : ℕ) : ℤ :=
  ((machineRun a k b n).2.1.val : ℤ)

/-- The machine's division carries as the rows `c_(j,n)`, `1 ≤ j ≤ k`. -/
def mC (j n : ℕ) : ℤ :=
  if h : 1 ≤ j ∧ j ≤ k then (((machineRun a k b n).2.2 ⟨j - 1, by omega⟩).val : ℤ) else 0

/-- The machine's chain bits as the rows `z_(j,n)`. -/
def mZ (j n : ℕ) : ℤ :=
  ((mz (a := a) (k := k) b j n).val : ℤ)

/-- The machine's output bits as `x_n`. -/
def mX (n : ℕ) : ℤ :=
  ((machineOut a k b n).val : ℤ)

theorem machine_isStrip (ha : 1 ≤ a) :
    IsStrip a k (fun n => ((b n).val : ℤ)) (mE (a := a) (k := k) b) (mC (a := a) (k := k) b)
      (mZ (a := a) (k := k) b) (mX (a := a) (k := k) b) := by
  have hH : ∀ n, ((mH (machineRun a k b n)).val : ℤ) = stripH a (mX (a := a) (k := k) b) n := by
    intro n
    unfold mH
    rw [dite_eq_left (by omega : 0 < a), delay_inv]
    simp [stripH, mX]
  refine ⟨rfl, fun j hj hjk => ?_, fun n => ⟨?_, ?_, fun j hj hjk => ?_, rfl⟩⟩
  · unfold mC
    split_ifs <;> rfl
  · show ((addCell (b n) (mH (machineRun a k b n)) (machineRun a k b n).2.1).1.val : ℤ) = _
    rw [addCell_fst, hH]
    rfl
  · show ((addCell (b n) (mH (machineRun a k b n)) (machineRun a k b n).2.1).2.val : ℤ) = _
    rw [addCell_snd, hH]
    rfl
  · obtain ⟨j, rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
    have hjk' : j < k := by omega
    have hc : ∀ m, mC (a := a) (k := k) b (j + 1) m =
        (((machineRun a k b m).2.2 ⟨j, hjk'⟩).val : ℤ) := by
      intro m
      simp [mC, hjk]
    have hz : mZ (a := a) (k := k) b (j + 1) n =
        (((mz (a := a) (k := k) b j n).val : ℤ) -
          ((machineRun a k b n).2.2 ⟨j, hjk'⟩).val) % 2 := by
      unfold mZ mz
      rw [divChain_succ _ _ hjk', divCell_fst]
    simp only [Nat.add_sub_cancel]
    refine ⟨by rw [hz, hc]; rfl, ?_⟩
    rw [hc, hc, run_succ_div, divCell_snd, hz]
    rfl

theorem machine_out (ha : 1 ≤ a) {e x : ℕ → ℤ} {c z : ℕ → ℕ → ℤ}
    (hs : IsStrip a k (fun n => ((b n).val : ℤ)) e c z x) (n : ℕ) :
    ((machineOut a k b n).val : ℤ) = x n := by
  have := ((machine_isStrip b ha).unique ha hs).2.1
  rw [← this]
  rfl

end Machine

theorem strip_exists {a k : ℕ} (ha : 1 ≤ a) {u : ℕ → ℤ} (hu : ∀ n, u n = 0 ∨ u n = 1) :
    ∃ e : ℕ → ℤ, ∃ c z : ℕ → ℕ → ℤ, ∃ x : ℕ → ℤ, IsStrip a k u e c z x := by
  let b : ℕ → Fin 2 := fun n => if u n = 1 then 1 else 0
  have hb : (fun n => ((b n).val : ℤ)) = u := by
    funext n
    rcases hu n with h | h <;> simp [b, h]
  exact ⟨_, _, _, _, hb ▸ machine_isStrip (k := k) b ha⟩

/-! Compatible anchor correction -/

section Anchor

theorem anchor_facts {P Q : ℕ} (hP : 1 < P) (hQ : 1 < Q) (hPQ : Nat.gcd P Q = 1) {σ : ℤ}
    (hσ : σ = 1 ∨ σ = -1) :
    (0 < anchorG P Q σ ∧ anchorG P Q σ < P) ∧ (P : ℤ) ∣ (anchorG P Q σ : ℤ) * Q + σ ∧
      anchorB P Q σ * P = (anchorG P Q σ : ℤ) * Q + σ ∧
      anchorB P Q σ = ((σ : ZMod Q) * (P : ZMod Q)⁻¹).val := by
  have : NeZero P := ⟨by omega⟩
  have : NeZero Q := ⟨by omega⟩
  have hgz : ((anchorG P Q σ : ℕ) : ZMod P) = -σ * (Q : ZMod P)⁻¹ := ZMod.natCast_zmod_val _
  have hQinv : (Q : ZMod P) * (Q : ZMod P)⁻¹ = 1 :=
    ZMod.coe_mul_inv_eq_one Q (Nat.Coprime.symm hPQ)
  have hdvd : (P : ℤ) ∣ (anchorG P Q σ : ℤ) * Q + σ := by
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
    push_cast
    rw [hgz, mul_assoc, mul_comm _ (Q : ZMod P), hQinv]
    ring
  have hglt : anchorG P Q σ < P := ZMod.val_lt _
  have hgpos : 0 < anchorG P Q σ := by
    rcases Nat.eq_zero_or_pos (anchorG P Q σ) with h | h
    · exfalso
      rw [h] at hdvd
      have h1 : (P : ℤ) ∣ 1 := by
        rcases hσ with rfl | rfl
        · simpa using hdvd
        · simpa using hdvd
      have := Int.le_of_dvd one_pos h1
      omega
    · exact h
  have hb : anchorB P Q σ * P = (anchorG P Q σ : ℤ) * Q + σ := Int.ediv_mul_cancel hdvd
  refine ⟨⟨hgpos, hglt⟩, hdvd, hb, ?_⟩
  -- the range `0 < b < Q`
  have hg1 : (1 : ℤ) ≤ anchorG P Q σ := by exact_mod_cast hgpos
  have hg2 : (anchorG P Q σ : ℤ) + 1 ≤ P := by exact_mod_cast hglt
  have hP' : (2 : ℤ) ≤ P := by exact_mod_cast hP
  have hQ' : (2 : ℤ) ≤ Q := by exact_mod_cast hQ
  have hσ' : -1 ≤ σ ∧ σ ≤ 1 := by rcases hσ with rfl | rfl <;> norm_num
  have hb0 : 0 ≤ anchorB P Q σ := by
    by_contra hneg
    have := not_le.mp hneg
    nlinarith
  have hbQ : anchorB P Q σ < Q := by
    by_contra hge
    have := not_lt.mp hge
    nlinarith
  -- `b P = σ` modulo `Q`
  have hPinv : (P : ZMod Q) * (P : ZMod Q)⁻¹ = 1 := ZMod.coe_mul_inv_eq_one P hPQ
  have hbz : ((anchorB P Q σ : ℤ) : ZMod Q) = (σ : ZMod Q) * (P : ZMod Q)⁻¹ := by
    have h1 : ((anchorB P Q σ : ℤ) : ZMod Q) * (P : ZMod Q) = (σ : ZMod Q) := by
      have := congrArg (fun t : ℤ => (t : ZMod Q)) hb
      simp only [Int.cast_mul, Int.cast_add, Int.cast_natCast, ZMod.natCast_self, mul_zero,
        zero_add] at this
      exact this
    rw [← h1, mul_assoc, hPinv, mul_one]
  rw [← hbz, ZMod.val_intCast]
  exact (Int.emod_eq_of_lt hb0 (by exact_mod_cast hbQ)).symm

theorem intBits_rem (v : ℤ) (N : ℕ) : v - ps (intBits v) N = 2 ^ N * (v / 2 ^ N) := by
  induction N with
  | zero => simp [ps_zero]
  | succ N ih =>
    rw [ps_succ, sub_add_eq_sub_sub, ih, pow_succ,
      ← Int.ediv_ediv_of_nonneg (by positivity : (0 : ℤ) ≤ 2 ^ N)]
    unfold intBits
    have h2 : v / 2 ^ N % 2 + 2 * (v / 2 ^ N / 2) = v / 2 ^ N := by omega
    linear_combination (-(2 : ℤ) ^ N) * h2

theorem intBits_digits (v : ℤ) : IsDigits (intBits v) (v : ℤ_[2]) := by
  refine isDigits_of (fun n => by unfold intBits; omega) fun N => ?_
  have := dvd_cast (⟨_, intBits_rem v N⟩ : (2 : ℤ) ^ N ∣ v - ps (intBits v) N)
  push_cast at this
  exact this

theorem addOut_bit (s d : ℕ → ℤ) (n : ℕ) : addOut s d n = 0 ∨ addOut s d n = 1 := by
  unfold addOut; omega

/-- The one-carry adder adds digit streams 2-adically. -/
theorem addOut_digits {s d : ℕ → ℤ} {Y Z : ℤ_[2]} (hs : IsDigits s Y) (hd : IsDigits d Z) :
    IsDigits (addOut s d) (Y + Z) := by
  refine isDigits_of (addOut_bit s d) fun N => ?_
  have ht := telescope (fun n => s n + d n) (addOut s d) (addCarry s d) rfl
    (fun n => by
      show s n + d n + addCarry s d n =
        (s n + d n + addCarry s d n) % 2 + 2 * ((s n + d n + addCarry s d n) / 2)
      omega) N
  rw [ps_add_fun] at ht
  have h1 := hs.2 N
  have h2 := hd.2 N
  rw [← ps_cast] at h1 h2
  have e1 : Y + Z - (ps (addOut s d) N : ℤ_[2]) =
      (Y - (ps s N : ℤ_[2])) + (Z - (ps d N : ℤ_[2])) + 2 ^ N * (addCarry s d N : ℤ_[2]) := by
    have := congrArg (fun t : ℤ => (t : ℤ_[2])) ht
    push_cast at this
    linear_combination this
  rw [e1]
  exact dvd_add (dvd_add h1 h2) (dvd_mul_right _ _)

theorem sign_mul_sign_self {t : ℤ} (ht : t ≠ 0) : Int.sign t * Int.sign t = 1 := by
  rcases lt_or_gt_of_ne ht with h | h
  · rw [Int.sign_eq_neg_one_of_neg h]; norm_num
  · rw [Int.sign_eq_one_of_pos h]; norm_num

/-- The cascade identity whenever `eta v = g Q - b P`. -/
theorem cascade_of {a₀ k₀ a₁ k₁ : ℕ} (ha₀ : 1 ≤ a₀) (ha₁ : 1 ≤ a₁) {v gs bt : ℤ}
    (hrel : Int.sign (expE a₀ k₀ * expE a₁ k₁) * v =
      gs * (expE a₁ k₁).natAbs - bt * (expE a₀ k₀).natAbs) :
    cascadeIdentity a₀ k₀ a₁ k₁ v gs bt := by
  intro e₁ c₁ z₁ x₁ h₁ e₀ c₀ z₀ x₀ h₀ s Y hY hs B hB
  -- the first strip: `E_1 X_1 = v`
  obtain ⟨w₁, hw₁⟩ := isUnit_of_odd (expE_odd (k := k₁) ha₁)
  have hX₁ : ((expE a₁ k₁ : ℤ) : ℤ_[2]) * (↑w₁⁻¹ * (v : ℤ_[2])) = v := by
    rw [← hw₁, Units.mul_inv_cancel_left]
  have hd₁ := (h₁.digits_iff ha₁ (intBits_digits v) _).mp (by rw [coeff_cast]; exact hX₁)
  -- the second strip: `E_0 X_0 = X_1`
  obtain ⟨w₀, hw₀⟩ := isUnit_of_odd (expE_odd (k := k₀) ha₀)
  have hX₀ : ((expE a₀ k₀ : ℤ) : ℤ_[2]) * (↑w₀⁻¹ * (↑w₁⁻¹ * (v : ℤ_[2]))) =
      ↑w₁⁻¹ * (v : ℤ_[2]) := by
    rw [← hw₀, Units.mul_inv_cancel_left]
  have hd₀ := (h₀.digits_iff ha₀ hd₁ _).mp (by rw [coeff_cast]; exact hX₀)
  set X₀ := ↑w₀⁻¹ * (↑w₁⁻¹ * (v : ℤ_[2])) with hX₀def
  suffices hBY : B = Y + X₀ by
    rw [hBY]; exact addOut_digits hs hd₀
  -- `P Q X_0 = eta v`
  have hne : expE a₀ k₀ * expE a₁ k₁ ≠ 0 := by
    refine mul_ne_zero (fun h => ?_) (fun h => ?_)
    · have := expE_odd (k := k₀) ha₀
      rw [h] at this
      norm_num at this
    · have := expE_odd (k := k₁) ha₁
      rw [h] at this
      norm_num at this
  have hη := sign_mul_sign_self hne
  have hsplit : ((expE a₀ k₀).natAbs : ℤ) * (expE a₁ k₁).natAbs =
      Int.sign (expE a₀ k₀ * expE a₁ k₁) * (expE a₀ k₀ * expE a₁ k₁) := by
    have := Int.sign_mul_natAbs (expE a₀ k₀ * expE a₁ k₁)
    rw [Int.natAbs_mul, Nat.cast_mul] at this
    linear_combination (Int.sign (expE a₀ k₀ * expE a₁ k₁)) * this -
      (expE a₀ k₀).natAbs * (expE a₁ k₁).natAbs * hη
  have hPQX : (((expE a₀ k₀).natAbs : ℤ_[2]) * (expE a₁ k₁).natAbs) * X₀ =
      ((Int.sign (expE a₀ k₀ * expE a₁ k₁) * v : ℤ) : ℤ_[2]) := by
    have e1 : ((expE a₁ k₁ : ℤ) : ℤ_[2]) * ((expE a₀ k₀ : ℤ) * X₀) = v := by rw [hX₀, hX₁]
    have e2 := congrArg (fun t : ℤ => (t : ℤ_[2])) hsplit
    simp only [Int.cast_mul, Int.cast_natCast] at e2
    rw [e2, Int.cast_mul]
    linear_combination (Int.sign (expE a₀ k₀ * expE a₁ k₁) : ℤ_[2]) * e1
  -- cancel the odd `P` and `Q`
  have hPu := isUnit_of_odd ((Int.odd_coe_nat _).mpr (Int.natAbs_odd.mpr (expE_odd (k := k₀) ha₀)))
  have hQu := isUnit_of_odd ((Int.odd_coe_nat _).mpr (Int.natAbs_odd.mpr (expE_odd (k := k₁) ha₁)))
  rw [Int.cast_natCast] at hPu hQu
  refine hQu.mul_left_cancel (hPu.mul_left_cancel ?_)
  rw [hB]
  have e3 := congrArg (fun t : ℤ => (t : ℤ_[2])) hrel
  simp only [Int.cast_mul, Int.cast_sub, Int.cast_natCast] at e3
  rw [Int.cast_mul] at hPQX
  linear_combination (-(expE a₁ k₁).natAbs : ℤ_[2]) * hY - hPQX - e3

end Anchor

/-! Bounded-height wall coding -/

section Wall

/-- The corrected bit the decoder reads at window index `t`. -/
def winθ (H : ℕ) (w : Fin (2 * H + 1) → ℤ × ℤ × ℤ) (t : ℕ) : ℤ :=
  if ht : t < 2 * H + 1 then ((w ⟨t, ht⟩).1 + (w ⟨t, ht⟩).2.1 + (w ⟨t, ht⟩).2.2) % 2 else 0

/-- The signed representative of a residue modulo `2^p`. -/
def signedRep (p : ℕ) (D : ZMod (2 ^ p)) : ℤ :=
  if (D.val : ℤ) < 2 ^ (p - 1) then D.val else D.val - 2 ^ p

theorem decoder_def (H q p : ℕ) (m : Fin (H + 1)) (w : Fin (2 * H + 1) → ℤ × ℤ × ℤ) :
    decoder H q p m w = wallSymbol q (signedRep p
      (Matrix.det (fun i j : Fin (m.val + 1) => ((winθ H w (H + j - i) : ℤ) : ZMod (2 ^ p))))) :=
  rfl

theorem toeplitz_abs_le {θ : ℕ → ℤ} (hθ : ∀ t, θ t = 0 ∨ θ t = 1) (m n : ℕ) :
    |toeplitzDet θ m n| ≤ (m + 1).factorial := by
  have := Matrix.det_le (A := fun i j : Fin (m + 1) => θ (n + j - i))
    (abv := AbsoluteValue.abs) (x := 1)
    (fun i j => by rcases hθ (n + j - i) with h | h <;> simp [h])
  simpa [toeplitzDet] using this

theorem signedRep_cast {p : ℕ} (hp : 1 ≤ p) {S : ℤ} (hS : |S| < 2 ^ (p - 1)) :
    signedRep p (S : ZMod (2 ^ p)) = S := by
  have : NeZero (2 ^ p) := ⟨by positivity⟩
  unfold signedRep
  rw [ZMod.val_intCast]
  push_cast
  have h2p : (2 : ℤ) ^ p = 2 * 2 ^ (p - 1) := by
    rw [← pow_succ']; congr 1; omega
  rw [h2p]
  have hM : (0 : ℤ) < 2 ^ (p - 1) := by positivity
  rw [abs_lt] at hS
  rcases le_or_gt 0 S with h | h
  · rw [Int.emod_eq_of_lt h (by linarith), ite_eq_left hS.2]
  · have e1 : S % (2 * 2 ^ (p - 1)) = S + 2 * 2 ^ (p - 1) := by
      rw [← Int.add_emod_right]
      exact Int.emod_eq_of_lt (by linarith) (by linarith)
    rw [e1, ite_eq_right (by linarith)]
    ring

theorem decoder_eq (H q p : ℕ) (hp : (H + 1).factorial < 2 ^ (p - 1)) (s d : ℕ → ℤ) (n : ℕ)
    (hn : H ≤ n) (m : Fin (H + 1)) :
    decoder H q p m (augWindow s d H n) = wallSymbol q (toeplitzDet (addOut s d) m n) := by
  have hp1 : 1 ≤ p := by
    rcases Nat.eq_zero_or_pos p with rfl | h
    · have := Nat.factorial_pos (H + 1); simp at hp; omega
    · exact h
  have hm := m.isLt
  have hθ : ∀ i j : Fin (m.val + 1),
      winθ H (augWindow s d H n) (H + j - i) = addOut s d (n + j - i) := by
    intro i j
    have := i.isLt
    have := j.isLt
    unfold winθ
    rw [dite_eq_left (by omega)]
    show (s (n - H + (H + j - i)) + d (n - H + (H + j - i)) +
      addCarry s d (n - H + (H + j - i))) % 2 = _
    rw [show n - H + (H + ↑j - ↑i) = n + ↑j - ↑i by omega]
    rfl
  have hdet : Matrix.det (fun i j : Fin (m.val + 1) =>
      ((winθ H (augWindow s d H n) (H + j - i) : ℤ) : ZMod (2 ^ p))) =
      ((toeplitzDet (addOut s d) m n : ℤ) : ZMod (2 ^ p)) := by
    have hM : (fun i j : Fin (m.val + 1) =>
        ((winθ H (augWindow s d H n) (H + j - i) : ℤ) : ZMod (2 ^ p))) =
        (Int.castRingHom (ZMod (2 ^ p))).mapMatrix
          (Matrix.of fun i j : Fin (m.val + 1) => addOut s d (n + j - i)) := by
      ext i j
      simp [hθ]
    rw [hM, ← RingHom.map_det]
    rfl
  rw [decoder_def, hdet, signedRep_cast hp1]
  calc |toeplitzDet (addOut s d) m n| ≤ (m.val + 1).factorial :=
        toeplitz_abs_le (addOut_bit s d) _ _
    _ ≤ (H + 1).factorial := by exact_mod_cast Nat.factorial_le (by omega)
    _ < 2 ^ (p - 1) := by exact_mod_cast hp

end Wall

/-! The claim -/

theorem stripDigits_holds : stripDigits := by
  intro a k ha u U hu
  refine ⟨strip_exists ha hu.1, fun e c z x e' c' z' x' h h' => h.unique ha h', ?_,
    fun e c z x hs => ⟨fun n => (hs.carry_bounds hu.1 n).1,
      fun j hj hjk n => (hs.carry_bounds hu.1 n).2 j hj hjk, hs.digits_iff ha hu⟩⟩
  rw [coeff_cast]
  exact isUnit_of_odd (expE_odd ha)

theorem cellMachine_holds : cellMachine := by
  refine ⟨fun a k ha b e c z x hs n => machine_out b ha hs n, fun a k => ?_, fun a k => ?_,
    fun k a a' h => ?_, fun a k k' h => ?_, fun k a a' h => ?_, fun a k k' h => ?_⟩
  · simp [stripCells]; omega
  · simp [MState, Fintype.card_prod]; ring
  · simp [stripCells]; omega
  · simp [stripCells]; omega
  · exact (Nat.mul_lt_mul_right (by positivity)).mpr (Nat.pow_lt_pow_right (by norm_num) (by omega))
  · exact Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_right (by norm_num) h) (by positivity)

theorem anchorCorrection_holds : anchorCorrection := by
  intro a₀ k₀ a₁ k₁ ha₀ ha₁ hP hQ hPQ σ hσ
  obtain ⟨hg, hdvd, hb, hcan⟩ := anchor_facts hP hQ hPQ hσ
  have hne : expE a₀ k₀ * expE a₁ k₁ ≠ 0 := by
    refine mul_ne_zero (fun h => ?_) (fun h => ?_)
    · rw [h] at hP; simp at hP
    · rw [h] at hQ; simp at hQ
  have hη := sign_mul_sign_self hne
  refine ⟨hg, hdvd, hcan, cascade_of ha₀ ha₁ ?_, fun g b h hgbh => cascade_of ha₀ ha₁ ?_⟩
  · linear_combination (-σ) * hη + hb
  · linear_combination (-h) * hη + hgbh

theorem wallCode_holds : wallCode := by
  refine ⟨fun H q hq => ⟨decoder H q (q + (H + 1).factorial), fun s d n hn m =>
    decoder_eq H q _ ?_ s d n hn m⟩, fun H q p _hq _hqp hp s d n hn m =>
      decoder_eq H q p hp s d n hn m⟩
  calc (H + 1).factorial < 2 ^ (H + 1).factorial := Nat.lt_two_pow_self
    _ ≤ 2 ^ (q + (H + 1).factorial - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)

theorem claim : statement :=
  ⟨digits_exist, stripDigits_holds, cellMachine_holds, anchorCorrection_holds, wallCode_holds⟩

end Collatz.L789
