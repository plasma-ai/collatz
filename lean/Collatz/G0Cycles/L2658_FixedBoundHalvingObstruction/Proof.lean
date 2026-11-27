/-
Collatz/G0Cycles/L2658_FixedBoundHalvingObstruction/Proof.lean -- proof of
claim L2658.

Wiki claim: wiki/theory/g0_cycles/L2658_fixed_bound_halving_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The card's route ("Every fixed bound"): an ordinary integer segment
  shadows a rational periodic control of the cofactor map to a finite
  precision; the correction transition is determined exactly by the
  source residue modulo 16, the schedule letter and the correction
  (the finite-shadow construction), and on the control every bounded
  correction path dies. This module takes the period-two control
  `Z = (11/7, 10/7)` of the ordinary cofactor map with schedule
  `(2, 2)` (`4 * 10 = 3 * 11 + 7`, `4 * 11 = 3 * 10 + 14`), in place of
  the card's period-23 control with forcing 272927.
* Shadowing (`zs`, `zs_inv`): from `7 Z_0 = 11 + 16 * 4^L * w` the lifts
  `Z_(i+1) = (3 Z_i + 2^(nu_2 Z_i)) / 4` keep
  `7 Z_i = p_i + 16 * 3^i * 4^(L-i) * w` (`p_i = 11, 10` by phase
  parity) for `i ≤ L`, so `Z_i ≡ 13, 6 (mod 16)`, every lift is
  positive, of height at most one, and satisfies its exact row with
  `v_i = 2`. The start `Z_0` is explicit and exceeds `N`
  (`64^(L+1) ≡ 1 (mod 7)`).
* Odd parts (`syracuse_oddPart_even`, `syracuse_oddPart_odd`): the
  residues give the odd parts directly and the Syracuse step between
  them.
* Corrections (`mu`, `mu_step`): with `2 Y_i = Z_i + δ_i` and the rows,
  `4 δ_(i+1) = 3 δ_i + 2 f(Y_i) - f(Z_i)`, where `f(Y_i)` is read from
  `Y_i` modulo 8 (`nu2_cases`). The potential `mu` (`δ - 3` above 7,
  `4 - δ` below 0, and the exact remaining life of the finite
  correction graph on `[0, 7]`) drops strictly along every valid edge:
  outside `[0, 7]` by the contraction `3/4`, inside by the finite
  table of the control's correction graph. Since `0 ≤ mu ≤ |δ| + 4`,
  a path of `L = C + 5` edges from `|δ_0| ≤ C` is impossible.
-/
import Collatz.G0Cycles.L2658_FixedBoundHalvingObstruction.Statement

namespace Collatz.L2658

/-! Valuations -/

/-- `nu_2(Y) = k` when `2^k` divides `Y` and `2^(k+1)` does not. -/
theorem nu2_eq_of_dvd {Y : ℤ} {k : ℕ} (h1 : (2 : ℤ) ^ k ∣ Y)
    (h2 : ¬ (2 : ℤ) ^ (k + 1) ∣ Y) : nu2 Y = k := by
  have hY : Y ≠ 0 := by
    rintro rfl
    exact h2 (dvd_zero _)
  have hle : k ≤ nu2 Y := by
    rcases (padicValInt_dvd_iff (p := 2) k Y).mp (by exact_mod_cast h1) with h | h
    · exact absurd h hY
    · exact h
  have hlt : ¬ k + 1 ≤ nu2 Y := by
    intro h
    exact h2 (by exact_mod_cast (padicValInt_dvd_iff (p := 2) (k + 1) Y).mpr (Or.inr h))
  omega

/-- A nonzero integer of valuation at most two is odd, twice odd, or four
times odd, and `2^(nu_2)` is read from its residue modulo 8. -/
theorem nu2_cases {Y : ℤ} (hY : Y ≠ 0) (h : nu2 Y ≤ 2) :
    (Y % 2 = 1 ∧ (2 : ℤ) ^ nu2 Y = 1) ∨ (Y % 4 = 2 ∧ (2 : ℤ) ^ nu2 Y = 2) ∨
      (Y % 8 = 4 ∧ (2 : ℤ) ^ nu2 Y = 4) := by
  have h1 : (2 : ℤ) ^ nu2 Y ∣ Y := by exact_mod_cast padicValInt_dvd (p := 2) Y
  have h2 : ¬ (2 : ℤ) ^ (nu2 Y + 1) ∣ Y := by
    intro hd
    rcases (padicValInt_dvd_iff (p := 2) (nu2 Y + 1) Y).mp (by exact_mod_cast hd)
      with h' | h'
    · exact hY h'
    · exact absurd h' (by unfold nu2; omega)
  obtain ⟨k, hk⟩ : ∃ k, nu2 Y = k := ⟨_, rfl⟩
  rw [hk] at h h1 h2 ⊢
  interval_cases k <;> norm_num at h1 h2 ⊢ <;> omega

/-- A lift `≡ 13 (mod 16)` is odd: `2^(nu_2) = 1`. -/
theorem nu2_of_mod_13 {z : ℤ} (h : z % 16 = 13) : nu2 z = 0 :=
  nu2_eq_of_dvd (by norm_num) (by norm_num; omega)

/-- A lift `≡ 6 (mod 16)` is twice odd: `2^(nu_2) = 2`. -/
theorem nu2_of_mod_6 {z : ℤ} (h : z % 16 = 6) : nu2 z = 1 :=
  nu2_eq_of_dvd (by norm_num; omega) (by norm_num; omega)

/-! The shadowing source segment -/

/-- The source lifts from `z0`: `Z_(i+1) = (3 Z_i + 2^(nu_2 Z_i)) / 4`. -/
def zs (z0 : ℤ) : ℕ → ℤ
  | 0 => z0
  | i + 1 => (3 * zs z0 i + 2 ^ nu2 (zs z0 i)) / 4

/-- The control numerators `p_i = 7 * (11/7, 10/7)_i`: 11 at even phases,
10 at odd phases. -/
def ctl (i : ℕ) : ℤ :=
  if i % 2 = 0 then 11 else 10

/-- The shadowing invariant `7 Z_i = p_i + 16 * 3^i * 4^(L-i) * w`. -/
theorem zs_inv {z0 w : ℤ} {L : ℕ} (h0 : 7 * z0 = 11 + 16 * 4 ^ L * w) :
    ∀ i ≤ L, 7 * zs z0 i = ctl i + 16 * (3 ^ i * 4 ^ (L - i) * w)
  | 0, _ => by simp [zs, ctl, h0, mul_assoc]
  | i + 1, hi => by
    have ih := zs_inv h0 i (by omega)
    have hL : L - i = (L - (i + 1)) + 1 := by omega
    obtain ⟨Q, hQ⟩ : ∃ Q : ℤ, Q = 3 ^ i * 4 ^ (L - (i + 1)) * w := ⟨_, rfl⟩
    have e1 : (3 : ℤ) ^ i * 4 ^ (L - i) * w = 4 * Q := by rw [hQ, hL, pow_succ]; ring
    have e2 : (3 : ℤ) ^ (i + 1) * 4 ^ (L - (i + 1)) * w = 3 * Q := by
      rw [hQ, pow_succ]; ring
    rw [e1] at ih
    rw [e2, zs]
    rcases Nat.mod_two_eq_zero_or_one i with h | h
    · have h' : (i + 1) % 2 = 1 := by omega
      simp only [ctl, h, h', ↓reduceIte, one_ne_zero] at ih ⊢
      rw [nu2_of_mod_13 (by omega)]
      norm_num
      omega
    · have h' : (i + 1) % 2 = 0 := by omega
      simp only [ctl, h, h', ↓reduceIte, one_ne_zero] at ih ⊢
      rw [nu2_of_mod_6 (by omega)]
      norm_num
      omega

/-- The source residues `Z_i ≡ 13, 6 (mod 16)` by phase parity. -/
theorem zs_mod {z0 w : ℤ} {L : ℕ} (h0 : 7 * z0 = 11 + 16 * 4 ^ L * w) {i : ℕ}
    (hi : i ≤ L) : zs z0 i % 16 = if i % 2 = 0 then 13 else 6 := by
  have h := zs_inv h0 i hi
  rcases Nat.mod_two_eq_zero_or_one i with hp | hp <;>
    simp only [ctl, hp, ↓reduceIte, one_ne_zero] at h ⊢ <;> omega

/-- `2^(nu_2 Z_i)` is 1 at even phases and 2 at odd phases. -/
theorem zs_pow {z0 w : ℤ} {L : ℕ} (h0 : 7 * z0 = 11 + 16 * 4 ^ L * w) {i : ℕ}
    (hi : i ≤ L) : (2 : ℤ) ^ nu2 (zs z0 i) = if i % 2 = 0 then 1 else 2 := by
  have h := zs_mod h0 hi
  rcases Nat.mod_two_eq_zero_or_one i with hp | hp <;>
    simp only [hp, ↓reduceIte, one_ne_zero] at h ⊢
  · rw [nu2_of_mod_13 h, pow_zero]
  · rw [nu2_of_mod_6 h, pow_one]

/-- The exact source row with `v_i = 2`. -/
theorem zs_row {z0 w : ℤ} {L : ℕ} (h0 : 7 * z0 = 11 + 16 * 4 ^ L * w) {i : ℕ}
    (hi : i ≤ L) : 4 * zs z0 (i + 1) = 3 * zs z0 i + 2 ^ nu2 (zs z0 i) := by
  have hm := zs_mod h0 hi
  have hp := zs_pow h0 hi
  rw [zs, hp]
  rcases Nat.mod_two_eq_zero_or_one i with h | h <;>
    simp only [h, ↓reduceIte, one_ne_zero] at hm ⊢ <;> omega

/-! Odd parts -/

/-- An odd natural number is its own odd part. -/
theorem oddPart_of_odd {n : ℕ} (h : n % 2 = 1) : oddPart n = n := by
  simpa using oddPart_two_pow_mul (k := 0) (Nat.odd_iff.mpr h)

/-- The odd part of a twice-odd natural number is its half. -/
theorem oddPart_of_twice_odd {n : ℕ} (h : n % 4 = 2) : oddPart n = n / 2 := by
  have hodd : Odd (n / 2) := Nat.odd_iff.mpr (by omega)
  have h2 := oddPart_two_pow_mul (k := 1) hodd
  rwa [pow_one, Nat.mul_div_cancel' (by omega)] at h2

/-- The Syracuse step at an even phase: `n ≡ 13`, `4 n' = 3 n + 1`. -/
theorem syracuse_oddPart_even {n n' : ℕ} (h : n % 16 = 13) (hr : 4 * n' = 3 * n + 1) :
    syracuse (oddPart n) = oddPart n' := by
  have hodd : Odd (n' / 2) := Nat.odd_iff.mpr (by omega)
  rw [oddPart_of_odd (by omega), oddPart_of_twice_odd (by omega), syracuse,
    show 3 * n + 1 = 2 ^ 3 * (n' / 2) by omega, oddPart_two_pow_mul hodd]

/-- The Syracuse step at an odd phase: `n ≡ 6`, `4 n' = 3 n + 2`. -/
theorem syracuse_oddPart_odd {n n' : ℕ} (h : n % 16 = 6) (hr : 4 * n' = 3 * n + 2) :
    syracuse (oddPart n) = oddPart n' := by
  have hodd : Odd n' := Nat.odd_iff.mpr (by omega)
  rw [oddPart_of_twice_odd (by omega), oddPart_of_odd (by omega), syracuse,
    show 3 * (n / 2) + 1 = 2 ^ 1 * n' by omega, oddPart_two_pow_mul hodd]

/-! The correction potential -/

/-- The remaining life of a correction `d ∈ [0, 7]` in the control's
finite correction graph, by phase parity. -/
def tbl (i : ℕ) (d : ℤ) : ℤ :=
  (if i % 2 = 0 then ([0, 1, 0, 0, 0, 2, 0, 4] : List ℤ)
    else [1, 0, 1, 0, 1, 0, 3, 0]).getD d.toNat 0

/-- The correction potential: `d - 3` above 7, `4 - d` below 0, and the
table on `[0, 7]`. -/
def mu (i : ℕ) (d : ℤ) : ℤ :=
  if 7 < d then d - 3 else if d < 0 then 4 - d else tbl i d

theorem tbl_bounds (i : ℕ) {d : ℤ} (h0 : 0 ≤ d) (h7 : d ≤ 7) :
    0 ≤ tbl i d ∧ tbl i d ≤ 4 := by
  rcases Nat.mod_two_eq_zero_or_one i with h | h <;>
    interval_cases d <;> simp [tbl, h]

theorem mu_nonneg (i : ℕ) (d : ℤ) : 0 ≤ mu i d := by
  unfold mu
  split_ifs with h1 h2
  · omega
  · omega
  · exact (tbl_bounds i (by omega) (by omega)).1

theorem mu_le (i : ℕ) (d : ℤ) : mu i d ≤ |d| + 4 := by
  unfold mu
  split_ifs with h1 h2
  · rw [abs_of_pos (by omega)]; omega
  · rw [abs_of_neg h2]; omega
  · have := (tbl_bounds i (d := d) (by omega) (by omega)).2
    have := abs_nonneg d
    omega

/-- The potential drops strictly along every valid correction edge of the
control. -/
theorem mu_step {i : ℕ} {z z' d d' Y Y' F : ℤ}
    (hz : z % 16 = if i % 2 = 0 then 13 else 6)
    (hzr : 4 * z' = 3 * z + if i % 2 = 0 then 1 else 2)
    (hY : 2 * Y = z + d) (hY' : 2 * Y' = z' + d')
    (hF : (Y % 2 = 1 ∧ F = 1) ∨ (Y % 4 = 2 ∧ F = 2) ∨ (Y % 8 = 4 ∧ F = 4))
    (hr : 4 * Y' = 3 * Y + F) : mu (i + 1) d' < mu i d := by
  rcases Nat.mod_two_eq_zero_or_one i with h | h
  · have h' : (i + 1) % 2 = 1 := by omega
    simp only [h, ↓reduceIte] at hz hzr
    unfold mu
    split_ifs <;> first
      | omega
      | (have := (tbl_bounds (i + 1) (d := d') (by omega) (by omega)).2; omega)
      | (obtain ⟨hd0, hd7, hd0', hd7'⟩ : 0 ≤ d ∧ d ≤ 7 ∧ 0 ≤ d' ∧ d' ≤ 7 := by omega
         interval_cases d <;> interval_cases d' <;> first | omega | simp [tbl, h, h'])
  · have h' : (i + 1) % 2 = 0 := by omega
    simp only [h, one_ne_zero, ↓reduceIte] at hz hzr
    unfold mu
    split_ifs <;> first
      | omega
      | (have := (tbl_bounds (i + 1) (d := d') (by omega) (by omega)).2; omega)
      | (obtain ⟨hd0, hd7, hd0', hd7'⟩ : 0 ≤ d ∧ d ≤ 7 ∧ 0 ≤ d' ∧ d' ≤ 7 := by omega
         interval_cases d <;> interval_cases d' <;> first | omega | simp [tbl, h, h'])

/-! The claim -/

/-- The explicit start: `7 * startZ L N = 11 + 16 * 4^L * (3 * 4^(2L+1) + 7N)`. -/
theorem start_eq (L : ℕ) (N : ℤ) :
    7 * ((11 + 3 * 64 ^ (L + 1)) / 7 + 16 * 4 ^ L * N) =
      11 + 16 * 4 ^ L * (3 * 4 ^ (2 * L + 1) + 7 * N) := by
  have hdiv : (7 : ℤ) ∣ 11 + 3 * 64 ^ (L + 1) := by
    have h := Int.ModEq.pow (L + 1) (show (64 : ℤ) ≡ 1 [ZMOD 7] by decide)
    rw [one_pow, Int.ModEq] at h
    omega
  have h64 : (64 : ℤ) ^ (L + 1) = 16 * 4 ^ L * 4 ^ (2 * L + 1) := by
    rw [show (64 : ℤ) = 4 ^ 3 by norm_num, ← pow_mul]; ring
  rw [mul_add, Int.mul_ediv_cancel' hdiv, h64]
  ring

theorem claim : statement := by
  intro C N hC hN
  obtain ⟨L, hL⟩ : ∃ L : ℕ, L = C.toNat + 5 := ⟨_, rfl⟩
  have hCL : (L : ℤ) = C + 5 := by rw [hL]; push_cast; rw [Int.toNat_of_nonneg hC]
  obtain ⟨w, hw⟩ : ∃ w : ℤ, w = 3 * 4 ^ (2 * L + 1) + 7 * N := ⟨_, rfl⟩
  have hw0 : 0 < w := by rw [hw]; positivity
  set z0 : ℤ := (11 + 3 * 64 ^ (L + 1)) / 7 + 16 * 4 ^ L * N with hz0
  have h0 : 7 * z0 = 11 + 16 * 4 ^ L * w := by rw [hz0, hw]; exact start_eq L N
  -- positivity of every lift
  have hpos : ∀ i ≤ L, 0 < zs z0 i := by
    intro i hi
    have h := zs_inv h0 i hi
    have : (0 : ℤ) < 3 ^ i * 4 ^ (L - i) * w := by positivity
    have : ctl i = 11 ∨ ctl i = 10 := by unfold ctl; split_ifs <;> simp
    omega
  -- the natural-number lifts and their rows
  have hnat : ∀ i ≤ L, ((zs z0 i).toNat : ℤ) = zs z0 i := fun i hi =>
    Int.toNat_of_nonneg (hpos i hi).le
  refine ⟨L, by omega, zs z0, fun _ => 2, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- `Z_0 > N`
    have h4 : (1 : ℤ) ≤ 4 ^ L := one_le_pow₀ (by norm_num)
    have hq : 0 < (11 + 3 * 64 ^ (L + 1) : ℤ) / 7 := by
      have : (14 : ℤ) ≤ 11 + 3 * 64 ^ (L + 1) := by
        have : (1 : ℤ) ≤ 64 ^ (L + 1) := one_le_pow₀ (by norm_num)
        omega
      omega
    show N < z0
    rw [hz0]
    nlinarith
  · intro i hi
    refine ⟨hpos i hi, ?_⟩
    have hm := zs_mod h0 hi
    rcases Nat.mod_two_eq_zero_or_one i with hp | hp <;>
      simp only [hp, ↓reduceIte, one_ne_zero] at hm
    · rw [nu2_of_mod_13 hm]; omega
    · rw [nu2_of_mod_6 hm]; omega
  · intro i hi
    refine ⟨Or.inr rfl, ?_⟩
    unfold cofactorRow
    rw [← zs_row h0 hi.le]
    norm_num
  · intro i hi
    have hm := zs_mod h0 hi
    have hn := hnat i hi
    rcases Nat.mod_two_eq_zero_or_one i with hp | hp <;>
      simp only [hp, ↓reduceIte, one_ne_zero] at hm
    · rw [oddPart_of_odd (by omega)]
      exact Nat.odd_iff.mpr (by omega)
    · rw [oddPart_of_twice_odd (by omega)]
      exact Nat.odd_iff.mpr (by omega)
  · intro i hi
    have hm := zs_mod h0 hi.le
    have hr := zs_row h0 hi.le
    have hp' := zs_pow h0 hi.le
    have hn := hnat i hi.le
    have hn' := hnat (i + 1) hi
    rcases Nat.mod_two_eq_zero_or_one i with hp | hp <;>
      simp only [hp, ↓reduceIte, one_ne_zero] at hm hp'
    · exact syracuse_oddPart_even (by omega) (by omega)
    · exact syracuse_oddPart_odd (by omega) (by omega)
  · rintro ⟨δ, Y, hδ, hrow⟩
    have hstep : ∀ i < L, mu (i + 1) (δ (i + 1)) < mu i (δ i) := by
      intro i hi
      obtain ⟨-, hY, hYpos, hYv⟩ := hδ i hi.le
      obtain ⟨-, hY', -, -⟩ := hδ (i + 1) hi
      have hr := hrow i hi
      unfold cofactorRow at hr
      have hzr := zs_row h0 hi.le
      rw [zs_pow h0 hi.le] at hzr
      exact mu_step (zs_mod h0 hi.le) hzr hY hY' (nu2_cases hYpos.ne' hYv)
        (by norm_num at hr; exact hr)
    have hacc : ∀ i ≤ L, mu i (δ i) + i ≤ mu 0 (δ 0) := by
      intro i
      induction i with
      | zero => intro _; simp
      | succ i ih =>
        intro hi
        have := ih (by omega)
        have := hstep i (by omega)
        push_cast
        omega
    have h1 := hacc L le_rfl
    have h2 := mu_nonneg L (δ L)
    have h3 := mu_le 0 (δ 0)
    have h4 := (hδ 0 (by omega)).1
    omega

end Collatz.L2658
