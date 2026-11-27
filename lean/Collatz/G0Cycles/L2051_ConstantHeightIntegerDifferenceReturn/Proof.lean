/-
Collatz/G0Cycles/L2051_ConstantHeightIntegerDifferenceReturn/Proof.lean --
proof of claim L2051.

Wiki claim: wiki/theory/g0_cycles/L2051_constant_height_integer_difference_return
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Word and block coordinates: the source `x_i = rho(rot_i w)/(2^(2a)-3^(2t))`
  satisfies `2^(e_i) x_(i+1) = 3 x_i + 1` (`source_step`); the height obeys
  `h_(i+t) = -h_i` (`height_add_t`), so the reversals are `t`-periodic and
  their number per half is odd (`numReversals_odd`); the normalized letters
  are positive, `t`-periodic and total `a` (`alphaN_pos`, `alphaN_add_t`,
  `sum_alphaN_window`). Along the antipodal pair `P`, `Q` a normal letter
  acts alike on both members and a reversal swaps them (`step_normal`,
  `step_rev`); composing over a block gives the two block equations
  (`block_eqs_r`), and the reversal enumeration is `k`-periodic with
  `r (m + k) = r m + t` (`r_add_k`).
* Positive difference recurrence: `T_m = 2^(A_m - H)`, `d_m = (X_m - Y_m)/T_m`
  satisfy `B^2 Y_(m+1) - X_(m+1) = 3^(n_m) d_m` (`D1`), the formulas (3) and
  (4) of the card (`D3`, `D4`), and `d_m > 0` by unrolling the advance-by-two
  recurrence once around the odd cycle (`unroll`, `dd_pos`).
* Both conductor factors: `S = P + B Q` and `U = P - B Q` obey the
  normalized rules `2^alpha S' = 3 S + B + 1` and
  `2^alpha U' = +-(3 U - (B - 1))` (`stepS`, `stepU`), so over one period
  `D S = (B + 1) I` and `M U = (B - 1) I'` with integers (`SU1`, `SU2`); for an
  integral (forced) source this gives `L = (B+1)/g * (B-1)/p` dividing
  `X - Y` (`Ldvd`), hence an integral `zeta` (`claimA`).
* Automatic inverse congruence: one integral `zeta` propagates to all by the
  odd-denominator recurrence around the odd cycle (`claimB_all`); the pair
  `(tau, kappa)` is swapped, modulo `G`, by every block and returns to itself
  multiplied by `-1` after the odd period (`G_dvd_sum`), so `G` divides
  `tau + kappa` and `Y_i` is integral, then every source phase (`claimB`).
* Denominators: integrality at every forcing `d` is equivalent for the source
  and for `zeta` (`int_equiv`), which equates the reduced denominators
  (`den_eq_of_iff`); the positive odd integer source, and the positive odd
  `zeta` prime to 3 (`zeta_int_props`), follow from the recurrence modulo 2
  and 3. `claim` composes these.
-/
import Collatz.G0Cycles.L2051_ConstantHeightIntegerDifferenceReturn.Statement

namespace Collatz.L2051

/-! ### Hypotheses, letters, windows and heights -/

structure Hyp (w : List ℕ) (t a H : ℕ) : Prop where
  len : w.length = 2 * t
  sum : w.sum = 2 * a
  pos : ∀ e ∈ w, 1 ≤ e
  lt : (3 : ℤ) ^ t < 2 ^ a
  H1 : 1 ≤ H
  hH : ∀ i, |height w t a i| = H

theorem list_sum_getD (v : List ℕ) : ∑ l ∈ Finset.range v.length, v.getD l 0 = v.sum := by
  induction v with
  | nil => simp
  | cons x v ih =>
    rw [List.length_cons, Finset.sum_range_succ', List.sum_cons]
    simp only [List.getD_cons_succ, List.getD_cons_zero, ih]
    omega

section
variable {w : List ℕ} {t a H : ℕ}

theorem Hyp.t_pos (hp : Hyp w t a H) : 1 ≤ t := by
  by_contra h
  have ht : t = 0 := by omega
  subst ht
  have hw : w = [] := List.length_eq_zero_iff.mp (by simpa using hp.len)
  have ha : a = 0 := by simpa [hw] using hp.sum.symm
  have := hp.lt
  simp [ha] at this

theorem Hyp.len_pos (hp : Hyp w t a H) : 0 < w.length := by
  rw [hp.len]; have := hp.t_pos; omega

theorem letter_add_len (hp : Hyp w t a H) (i : ℕ) : letter w (i + 2 * t) = letter w i := by
  unfold letter; rw [hp.len, Nat.add_mod_right]

theorem letter_pos (hp : Hyp w t a H) (i : ℕ) : 1 ≤ letter w i := by
  unfold letter
  have hlt : i % w.length < w.length := Nat.mod_lt _ hp.len_pos
  rw [List.getD_eq_getElem _ _ hlt]
  exact hp.pos _ (List.getElem_mem hlt)

/-- Window sums of a periodic function are independent of the start. -/
theorem window_sum (f : ℕ → ℕ) (N : ℕ) (hf : ∀ i, f (i + N) = f i) (i : ℕ) :
    ∑ l ∈ Finset.range N, f (i + l) = ∑ l ∈ Finset.range N, f l := by
  induction i with
  | zero => simp
  | succ i ih =>
    have h1 : ∑ l ∈ Finset.range (N + 1), f (i + l) =
        ∑ l ∈ Finset.range N, f (i + l) + f (i + N) := Finset.sum_range_succ _ _
    have h2 : ∑ l ∈ Finset.range (N + 1), f (i + l) =
        ∑ l ∈ Finset.range N, f (i + (l + 1)) + f (i + 0) := Finset.sum_range_succ' _ _
    have h3 : ∑ l ∈ Finset.range N, f (i + 1 + l) =
        ∑ l ∈ Finset.range N, f (i + (l + 1)) := by
      refine Finset.sum_congr rfl fun l _ => ?_
      rw [show i + 1 + l = i + (l + 1) by ring]
    simp only [Nat.add_zero] at h2
    rw [← ih, h3]
    have := hf i
    omega

theorem sum_window_letter (hp : Hyp w t a H) (i : ℕ) :
    ∑ l ∈ Finset.range (2 * t), letter w (i + l) = 2 * a := by
  rw [window_sum (letter w) (2 * t) (letter_add_len hp) i, ← hp.sum, ← hp.len,
    ← list_sum_getD w]
  refine Finset.sum_congr rfl fun l hl => ?_
  have hl' := Finset.mem_range.mp hl
  unfold letter
  rw [Nat.mod_eq_of_lt hl']

theorem height_add_t (hp : Hyp w t a H) (i : ℕ) : height w t a (i + t) = - height w t a i := by
  have h := sum_window_letter hp i
  rw [two_mul, Finset.sum_range_add] at h
  unfold height
  have h' : (∑ l ∈ Finset.range t, (letter w (i + l) : ℤ)) +
      ∑ l ∈ Finset.range t, (letter w (i + t + l) : ℤ) = 2 * a := by
    have := congrArg (fun n : ℕ => (n : ℤ)) h
    simp only [Nat.cast_add, Nat.cast_sum, Nat.cast_mul, Nat.cast_ofNat] at this
    simpa [add_assoc] using this
  linarith

theorem height_add_len (hp : Hyp w t a H) (i : ℕ) : height w t a (i + 2 * t) = height w t a i := by
  have := height_add_t hp (i + t)
  rw [height_add_t hp i] at this
  rw [show i + 2 * t = i + t + t by ring, this]; ring

theorem height_succ (i : ℕ) :
    height w t a (i + 1) - height w t a i = (letter w (i + t) : ℤ) - letter w i := by
  unfold height
  have h1 : ∑ l ∈ Finset.range (t + 1), (letter w (i + l) : ℤ) =
      ∑ l ∈ Finset.range t, (letter w (i + l) : ℤ) + letter w (i + t) := Finset.sum_range_succ _ _
  have h2 : ∑ l ∈ Finset.range (t + 1), (letter w (i + l) : ℤ) =
      ∑ l ∈ Finset.range t, (letter w (i + (l + 1)) : ℤ) + letter w (i + 0) := Finset.sum_range_succ' _ _
  have h3 : ∑ l ∈ Finset.range t, (letter w (i + 1 + l) : ℤ) =
      ∑ l ∈ Finset.range t, (letter w (i + (l + 1)) : ℤ) := by
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [show i + 1 + l = i + (l + 1) by ring]
  rw [h3]
  simp only [add_zero] at h2
  linarith

theorem height_eq (hp : Hyp w t a H) (i : ℕ) : height w t a i = H ∨ height w t a i = -(H : ℤ) := by
  have := hp.hH i
  rcases abs_choice (height w t a i) with h | h <;> rw [h] at this <;> [left; right] <;> linarith

theorem rev_iff (hp : Hyp w t a H) (i : ℕ) :
    IsReversal w t a i ↔ height w t a (i + 1) ≠ height w t a i := by
  have := hp.H1
  rcases height_eq hp i with h | h <;> rcases height_eq hp (i + 1) with h' | h' <;>
    simp only [IsReversal, h, h'] <;> constructor <;> intro hh <;> first | omega | nlinarith

end



/-! ### The numerator `rho` and the source cycle -/

/-- `rho` of the word of the letters `e (s), …, e (s + n - 1)`. -/
def rhoF (e : ℕ → ℕ) (s n : ℕ) : ℕ :=
  ∑ j ∈ Finset.range n, 3 ^ (n - 1 - j) * 2 ^ (∑ l ∈ Finset.range j, e (s + l))

theorem rhoF_succ (e : ℕ → ℕ) (s n : ℕ) :
    rhoF e s (n + 1) = 3 * rhoF e s n + 2 ^ (∑ l ∈ Finset.range n, e (s + l)) := by
  unfold rhoF
  rw [Finset.sum_range_succ, Finset.mul_sum]
  have h0 : n + 1 - 1 - n = 0 := by omega
  rw [h0, pow_zero, one_mul]
  congr 1
  refine Finset.sum_congr rfl fun j hj => ?_
  have := Finset.mem_range.mp hj
  rw [show n + 1 - 1 - j = (n - 1 - j) + 1 by omega, pow_succ]; ring

theorem rhoF_front (e : ℕ → ℕ) (s n : ℕ) :
    rhoF e s (n + 1) = 3 ^ n + 2 ^ (e s) * rhoF e (s + 1) n := by
  unfold rhoF
  rw [Finset.sum_range_succ', Finset.mul_sum]
  have h0 : n + 1 - 1 - 0 = n := by omega
  simp only [Finset.sum_range_zero, pow_zero, mul_one, h0]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun j hj => ?_
  have := Finset.mem_range.mp hj
  have h1 : ∑ l ∈ Finset.range (j + 1), e (s + l) = e s + ∑ l ∈ Finset.range j, e (s + 1 + l) := by
    rw [Finset.sum_range_succ', add_comm]
    simp only [Nat.add_zero]
    congr 1
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [show s + (l + 1) = s + 1 + l by ring]
  rw [h1, show n + 1 - 1 - (j + 1) = n - 1 - j by omega, pow_add]; ring

theorem rhoF_odd (e : ℕ → ℕ) (s n : ℕ) (he : ∀ i, 1 ≤ e i) : Odd (rhoF e s (n + 1)) := by
  rw [rhoF_front]
  have h2 : Even (2 ^ (e s) * rhoF e (s + 1) n) :=
    (Nat.even_pow.mpr ⟨even_two, by have := he s; omega⟩).mul_right _
  exact (Odd.pow (by decide : Odd 3)).add_even h2

theorem rhoF_pos (e : ℕ → ℕ) (s n : ℕ) : 0 < rhoF e s (n + 1) := by
  rw [rhoF_front]; positivity

theorem rhoF_not_dvd_three (e : ℕ → ℕ) (s n : ℕ) : ¬ 3 ∣ rhoF e s (n + 1) := by
  rw [rhoF_succ]
  intro h
  have h1 : 3 ∣ 2 ^ (∑ l ∈ Finset.range n, e (s + l)) := (Nat.dvd_add_right (dvd_mul_right 3 _)).mp h
  have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h1)
  omega

theorem rhoF_congr (e e' : ℕ → ℕ) (s n : ℕ) (h : ∀ l < n, e (s + l) = e' (s + l)) :
    rhoF e s n = rhoF e' s n := by
  unfold rhoF
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj' := Finset.mem_range.mp hj
  congr 2
  refine Finset.sum_congr rfl fun l hl => ?_
  exact h l (by have := Finset.mem_range.mp hl; omega)

/-- `rho` of an explicit list is `rhoF` of the corresponding letter function. -/
theorem rho_eq (v : List ℕ) (e : ℕ → ℕ) (s : ℕ) (hv : ∀ l < v.length, v.getD l 0 = e (s + l)) :
    rho v = rhoF e s v.length := by
  unfold rho rhoF
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj' := Finset.mem_range.mp hj
  congr 2
  refine Finset.sum_congr rfl fun l hl => ?_
  exact hv l (by have := Finset.mem_range.mp hl; omega)

section
variable {w : List ℕ} {t a H : ℕ}

theorem rotate_getD (hp : Hyp w t a H) (i l : ℕ) (hl : l < 2 * t) :
    (w.rotate i).getD l 0 = letter w (i + l) := by
  have hlen : l < (w.rotate i).length := by rw [List.length_rotate, hp.len]; exact hl
  rw [List.getD_eq_getElem _ _ hlen, List.getElem_rotate]
  unfold letter
  rw [List.getD_eq_getElem _ _ (Nat.mod_lt _ hp.len_pos), add_comm l i]

theorem rho_rotate (hp : Hyp w t a H) (i : ℕ) : rho (w.rotate i) = rhoF (letter w) i (2 * t) := by
  have := rho_eq (w.rotate i) (letter w) i (fun l hl => by
    rw [List.length_rotate, hp.len] at hl
    exact rotate_getD hp i l hl)
  rwa [List.length_rotate, hp.len] at this

end



section
variable {w : List ℕ} {t a H : ℕ}

theorem delta_pos (hp : Hyp w t a H) : (0 : ℚ) < 2 ^ (2 * a) - 3 ^ (2 * t) := by
  have h : (3 : ℚ) ^ t < 2 ^ a := by exact_mod_cast hp.lt
  have : ((3 : ℚ) ^ t) ^ 2 < ((2 : ℚ) ^ a) ^ 2 := by
    exact pow_lt_pow_left₀ h (by positivity) (by norm_num)
  rw [← pow_mul, ← pow_mul, mul_comm t 2, mul_comm a 2] at this
  linarith

theorem source_eq (hp : Hyp w t a H) (i : ℕ) :
    source w t a i = (rhoF (letter w) i (2 * t) : ℚ) / (2 ^ (2 * a) - 3 ^ (2 * t)) := by
  unfold source; rw [rho_rotate hp]

theorem source_periodic (hp : Hyp w t a H) (i : ℕ) : source w t a (i + 2 * t) = source w t a i := by
  unfold source
  rw [← List.rotate_mod w (i + 2 * t), ← List.rotate_mod w i, hp.len, Nat.add_mod_right]

theorem source_pos (hp : Hyp w t a H) (i : ℕ) : 0 < source w t a i := by
  rw [source_eq hp]
  have h := hp.t_pos
  obtain ⟨n, hn⟩ : ∃ n, 2 * t = n + 1 := ⟨2 * t - 1, by omega⟩
  have h3 : 0 < rhoF (letter w) i (2 * t) := by rw [hn]; exact rhoF_pos _ _ _
  exact div_pos (by exact_mod_cast h3) (delta_pos hp)

theorem rhoF_step (hp : Hyp w t a H) (i : ℕ) :
    2 ^ (letter w i) * rhoF (letter w) (i + 1) (2 * t) + 3 ^ (2 * t) =
      3 * rhoF (letter w) i (2 * t) + 2 ^ (2 * a) := by
  have h := hp.t_pos
  obtain ⟨n, hn⟩ : ∃ n, 2 * t = n + 1 := ⟨2 * t - 1, by omega⟩
  rw [hn, rhoF_front (letter w) i n, rhoF_succ (letter w) (i + 1) n]
  have hs := sum_window_letter hp (i + 1)
  rw [hn, Finset.sum_range_succ] at hs
  have hl : letter w (i + 1 + n) = letter w i := by
    have := letter_add_len hp i
    rwa [hn, show i + (n + 1) = i + 1 + n by ring] at this
  rw [hl] at hs
  have h2 : 2 ^ (∑ l ∈ Finset.range n, letter w (i + 1 + l)) * 2 ^ (letter w i) = 2 ^ (2 * a) := by
    rw [← pow_add, hs]
  have h3 : (2 : ℕ) ^ (2 * a) = 2 ^ (∑ l ∈ Finset.range n, letter w (i + 1 + l)) * 2 ^ (letter w i) := h2.symm
  rw [h3]
  ring

theorem source_step (hp : Hyp w t a H) (i : ℕ) :
    2 ^ (letter w i) * source w t a (i + 1) = 3 * source w t a i + 1 := by
  have h := rhoF_step hp i
  have hq : (2 : ℚ) ^ (letter w i) * (rhoF (letter w) (i + 1) (2 * t) : ℚ) + 3 ^ (2 * t) =
      3 * (rhoF (letter w) i (2 * t) : ℚ) + 2 ^ (2 * a) := by exact_mod_cast h
  have hd := delta_pos hp
  rw [source_eq hp, source_eq hp]
  field_simp
  linarith

/-- The odd source denominator. -/
def delta (t a : ℕ) : ℕ := 2 ^ (2 * a) - 3 ^ (2 * t)

theorem delta_cast (hp : Hyp w t a H) : ((delta t a : ℕ) : ℚ) = 2 ^ (2 * a) - 3 ^ (2 * t) := by
  have h : 3 ^ (2 * t) ≤ 2 ^ (2 * a) := by
    have h0 : (3 : ℤ) ^ (2 * t) < 2 ^ (2 * a) := by
      have h1 := hp.lt
      have : ((3 : ℤ) ^ t) ^ 2 < ((2 : ℤ) ^ a) ^ 2 :=
        pow_lt_pow_left₀ h1 (by positivity) (by norm_num)
      rw [← pow_mul, ← pow_mul, mul_comm t 2, mul_comm a 2] at this
      exact this
    exact_mod_cast h0.le
  unfold delta; rw [Nat.cast_sub h]; push_cast; ring

theorem delta_odd (hp : Hyp w t a H) : Odd (delta t a) := by
  have h : 3 ^ (2 * t) ≤ 2 ^ (2 * a) := by
    have h0 : (3 : ℤ) ^ (2 * t) < 2 ^ (2 * a) := by
      have h1 := hp.lt
      have : ((3 : ℤ) ^ t) ^ 2 < ((2 : ℤ) ^ a) ^ 2 :=
        pow_lt_pow_left₀ h1 (by positivity) (by norm_num)
      rw [← pow_mul, ← pow_mul, mul_comm t 2, mul_comm a 2] at this
      exact this
    exact_mod_cast h0.le
  have ha : 1 ≤ a := by
    by_contra hh
    have : a = 0 := by omega
    have := hp.lt
    have h1 := hp.t_pos
    simp_all
    have : (3 : ℤ) ^ t ≥ 3 := by
      calc (3 : ℤ) ^ t ≥ 3 ^ 1 := pow_le_pow_right₀ (by norm_num) h1
        _ = 3 := by norm_num
    omega
  unfold delta
  rw [Nat.odd_sub h]
  constructor
  · intro h2
    exfalso
    have : Even (2 ^ (2 * a)) := (Nat.even_pow.mpr ⟨even_two, by omega⟩)
    exact (Nat.not_even_iff_odd.mpr h2) this
  · intro h2
    exfalso
    have : Odd (3 ^ (2 * t)) := Odd.pow (by decide)
    exact (Nat.not_even_iff_odd.mpr this) h2

/-- `q` has denominator dividing `c`. -/
def DD (q : ℚ) (c : ℤ) : Prop := ∃ z : ℤ, q * c = z

theorem source_dd (hp : Hyp w t a H) (i : ℕ) : DD (source w t a i) (delta t a) := by
  refine ⟨rhoF (letter w) i (2 * t), ?_⟩
  rw [source_eq hp, ← delta_cast hp]
  have : ((delta t a : ℕ) : ℚ) ≠ 0 := by rw [delta_cast hp]; exact (delta_pos hp).ne'
  push_cast
  field_simp

end



/-! ### The antipodal pair and the normalized letters -/

/-- The member of the antipodal pair of phases `i`, `i + t` with height `H`. -/
def P (w : List ℕ) (t a H i : ℕ) : ℚ :=
  if height w t a i = H then source w t a i else source w t a (i + t)

/-- The other member of the antipodal pair. -/
def Q (w : List ℕ) (t a H i : ℕ) : ℚ :=
  if height w t a i = H then source w t a (i + t) else source w t a i

/-- The normalized letter as a natural number. -/
def alphaN (w : List ℕ) (t a i : ℕ) : ℕ := (normLetter w t a i).toNat

section
variable {w : List ℕ} {t a H : ℕ}

theorem P_pos (_hp : Hyp w t a H) {i : ℕ} (h : height w t a i = H) : P w t a H i = source w t a i := by
  simp [P, h]

theorem P_neg (hp : Hyp w t a H) {i : ℕ} (h : height w t a i = -(H : ℤ)) :
    P w t a H i = source w t a (i + t) := by
  have := hp.H1
  have : height w t a i ≠ H := by omega
  simp [P, this]

theorem Q_pos (_hp : Hyp w t a H) {i : ℕ} (h : height w t a i = H) :
    Q w t a H i = source w t a (i + t) := by
  simp [Q, h]

theorem Q_neg (hp : Hyp w t a H) {i : ℕ} (h : height w t a i = -(H : ℤ)) :
    Q w t a H i = source w t a i := by
  have := hp.H1
  have : height w t a i ≠ H := by omega
  simp [Q, this]

theorem P_add_t (hp : Hyp w t a H) (i : ℕ) : P w t a H (i + t) = P w t a H i := by
  have hs := source_periodic hp i
  have ht := height_add_t hp i
  rcases height_eq hp i with h | h
  · rw [P_pos hp h, P_neg hp (by rw [ht, h]), show i + t + t = i + 2 * t by ring, hs]
  · rw [P_neg hp h, P_pos hp (by rw [ht, h]; ring)]

theorem Q_add_t (hp : Hyp w t a H) (i : ℕ) : Q w t a H (i + t) = Q w t a H i := by
  have hs := source_periodic hp i
  have ht := height_add_t hp i
  rcases height_eq hp i with h | h
  · rw [Q_pos hp h, Q_neg hp (by rw [ht, h])]
  · rw [Q_neg hp h, Q_pos hp (by rw [ht, h]; ring), show i + t + t = i + 2 * t by ring, hs]

theorem height_add_t_succ (hp : Hyp w t a H) (i : ℕ) :
    height w t a (i + t + 1) = - height w t a (i + 1) := by
  rw [show i + t + 1 = i + 1 + t by ring, height_add_t hp]

/-- Letters of a non-reversal agree across the half period. -/
theorem letter_add_t_of_not_rev (hp : Hyp w t a H) {i : ℕ} (h : ¬ IsReversal w t a i) :
    letter w (i + t) = letter w i := by
  rw [rev_iff hp] at h
  push Not at h
  have := height_succ (w := w) (t := t) (a := a) i
  omega

theorem normLetter_of_not_rev (hp : Hyp w t a H) {i : ℕ} (h : ¬ IsReversal w t a i) :
    normLetter w t a i = letter w i := by
  rw [rev_iff hp] at h
  push Not at h
  unfold normLetter
  rw [h]; ring

/-- At a reversal from height `H` down to `-H`. -/
theorem rev_down (hp : Hyp w t a H) {i : ℕ} (hr : IsReversal w t a i) (h : height w t a i = H) :
    height w t a (i + 1) = -(H : ℤ) ∧ normLetter w t a i = (letter w i : ℤ) - H ∧
      (letter w i : ℤ) = letter w (i + t) + 2 * H := by
  have hr' := (rev_iff hp i).mp hr
  have h1 : height w t a (i + 1) = -(H : ℤ) := by
    rcases height_eq hp (i + 1) with h' | h'
    · exact absurd (by rw [h', h]) hr'
    · exact h'
  have hs := height_succ (w := w) (t := t) (a := a) i
  refine ⟨h1, ?_, by omega⟩
  have := hp.H1
  unfold normLetter
  rw [h1, h]
  simp only [min_def]
  split_ifs <;> omega

/-- At a reversal from height `-H` up to `H`. -/
theorem rev_up (hp : Hyp w t a H) {i : ℕ} (hr : IsReversal w t a i) (h : height w t a i = -(H : ℤ)) :
    height w t a (i + 1) = H ∧ normLetter w t a i = (letter w i : ℤ) + H ∧
      (letter w (i + t) : ℤ) = letter w i + 2 * H := by
  have hr' := (rev_iff hp i).mp hr
  have h1 : height w t a (i + 1) = H := by
    rcases height_eq hp (i + 1) with h' | h'
    · exact h'
    · exact absurd (by rw [h', h]) hr'
  have hs := height_succ (w := w) (t := t) (a := a) i
  refine ⟨h1, ?_, by omega⟩
  have := hp.H1
  unfold normLetter
  rw [h1, h]
  simp only [min_def]
  split_ifs <;> omega

theorem normLetter_pos (hp : Hyp w t a H) (i : ℕ) : 1 ≤ normLetter w t a i := by
  by_cases hr : IsReversal w t a i
  · have h1 := letter_pos hp (i + t)
    rcases height_eq hp i with h | h
    · have := rev_down hp hr h
      have := hp.H1
      omega
    · have := rev_up hp hr h
      have := letter_pos hp i
      have := hp.H1
      omega
  · rw [normLetter_of_not_rev hp hr]
    exact_mod_cast letter_pos hp i

theorem alphaN_cast (hp : Hyp w t a H) (i : ℕ) : (alphaN w t a i : ℤ) = normLetter w t a i := by
  have := normLetter_pos hp i
  unfold alphaN; omega

theorem alphaN_pos (hp : Hyp w t a H) (i : ℕ) : 1 ≤ alphaN w t a i := by
  have := normLetter_pos hp i
  have := alphaN_cast hp i
  omega

theorem alphaN_rev (hp : Hyp w t a H) {i : ℕ} (hr : IsReversal w t a i) : H + 1 ≤ alphaN w t a i := by
  have h1 := letter_pos hp (i + t)
  have h3 := alphaN_cast hp i
  have := hp.H1
  rcases height_eq hp i with h | h
  · have := rev_down hp hr h
    omega
  · have := rev_up hp hr h
    have := letter_pos hp i
    omega

theorem alphaN_not_rev (hp : Hyp w t a H) {i : ℕ} (hr : ¬ IsReversal w t a i) :
    alphaN w t a i = letter w i := by
  have h3 := alphaN_cast hp i
  have := normLetter_of_not_rev hp hr
  omega

theorem normLetter_add_t (hp : Hyp w t a H) (i : ℕ) : normLetter w t a (i + t) = normLetter w t a i := by
  by_cases hr : IsReversal w t a i
  · have hr2 : IsReversal w t a (i + t) := by
      rw [rev_iff hp] at hr ⊢
      rw [height_add_t_succ hp i, height_add_t hp i]
      intro h; apply hr; omega
    have h1 := letter_pos hp (i + t)
    rcases height_eq hp i with h | h
    · have e1 := rev_down hp hr h
      have h' : height w t a (i + t) = -(H : ℤ) := by rw [height_add_t hp, h]
      have e2 := rev_up hp hr2 h'
      rw [show i + t + t = i + 2 * t by ring, letter_add_len hp] at e2
      omega
    · have e1 := rev_up hp hr h
      have h' : height w t a (i + t) = H := by rw [height_add_t hp, h]; ring
      have e2 := rev_down hp hr2 h'
      rw [show i + t + t = i + 2 * t by ring, letter_add_len hp] at e2
      omega
  · have hr2 : ¬ IsReversal w t a (i + t) := by
      rw [rev_iff hp] at hr ⊢
      push Not at hr ⊢
      rw [height_add_t_succ hp i, height_add_t hp i, hr]
    rw [normLetter_of_not_rev hp hr, normLetter_of_not_rev hp hr2, letter_add_t_of_not_rev hp hr]

theorem alphaN_add_t (hp : Hyp w t a H) (i : ℕ) : alphaN w t a (i + t) = alphaN w t a i := by
  unfold alphaN; rw [normLetter_add_t hp]

theorem rev_add_t (hp : Hyp w t a H) (i : ℕ) : IsReversal w t a (i + t) ↔ IsReversal w t a i := by
  rw [rev_iff hp, rev_iff hp, height_add_t_succ hp i, height_add_t hp i]
  constructor <;> intro h hh <;> apply h <;> omega

theorem rev_add_len (hp : Hyp w t a H) (i : ℕ) : IsReversal w t a (i + 2 * t) ↔ IsReversal w t a i := by
  rw [show i + 2 * t = i + t + t by ring, rev_add_t hp, rev_add_t hp]

end



section
variable {w : List ℕ} {t a H : ℕ}

theorem source_step_t (hp : Hyp w t a H) (i : ℕ) :
    2 ^ (letter w (i + t)) * source w t a (i + t + 1) = 3 * source w t a (i + t) + 1 :=
  source_step hp (i + t)

theorem step_normal (hp : Hyp w t a H) {i : ℕ} (hr : ¬ IsReversal w t a i) :
    2 ^ (alphaN w t a i) * P w t a H (i + 1) = 3 * P w t a H i + 1 ∧
    2 ^ (alphaN w t a i) * Q w t a H (i + 1) = 3 * Q w t a H i + 1 := by
  have hh : height w t a (i + 1) = height w t a i := by
    rw [rev_iff hp] at hr; push Not at hr; exact hr
  have hl := letter_add_t_of_not_rev hp hr
  have ha := alphaN_not_rev hp hr
  have s1 := source_step hp i
  have s2 := source_step_t hp i
  rw [hl] at s2
  rw [ha]
  rcases height_eq hp i with h | h
  · have h' : height w t a (i + 1) = H := by rw [hh, h]
    rw [P_pos hp h, P_pos hp h', Q_pos hp h, Q_pos hp h', show i + 1 + t = i + t + 1 by ring]
    exact ⟨s1, s2⟩
  · have h' : height w t a (i + 1) = -(H : ℤ) := by rw [hh, h]
    rw [P_neg hp h, P_neg hp h', Q_neg hp h, Q_neg hp h', show i + 1 + t = i + t + 1 by ring]
    exact ⟨s2, s1⟩

theorem step_rev (hp : Hyp w t a H) {i : ℕ} (hr : IsReversal w t a i) :
    2 ^ (alphaN w t a i) * P w t a H (i + 1) = 2 ^ H * (3 * Q w t a H i + 1) ∧
    2 ^ (alphaN w t a i) * (2 ^ H * Q w t a H (i + 1)) = 3 * P w t a H i + 1 := by
  have s1 := source_step hp i
  have s2 := source_step_t hp i
  have h3 := alphaN_cast hp i
  rcases height_eq hp i with h | h
  · obtain ⟨h1, h2, h4⟩ := rev_down hp hr h
    have e1 : alphaN w t a i + H = letter w i := by omega
    have e2 : alphaN w t a i = letter w (i + t) + H := by omega
    rw [P_pos hp h, P_neg hp h1, Q_pos hp h, Q_neg hp h1,
      show i + 1 + t = i + t + 1 by ring]
    constructor
    · rw [e2, pow_add, mul_assoc, mul_comm (2 ^ H : ℚ), ← mul_assoc, s2]
      ring
    · rw [← mul_assoc, ← pow_add, e1, s1]
  · obtain ⟨h1, h2, h4⟩ := rev_up hp hr h
    have e1 : alphaN w t a i = letter w i + H := by omega
    have e2 : alphaN w t a i + H = letter w (i + t) := by omega
    rw [P_neg hp h, P_pos hp h1, Q_neg hp h, Q_pos hp h1,
      show i + 1 + t = i + t + 1 by ring]
    constructor
    · rw [e1, pow_add, mul_assoc, mul_comm (2 ^ H : ℚ), ← mul_assoc, s1]
      ring
    · rw [← mul_assoc, ← pow_add, e2, s2]

end



/-! ### Blocks between reversals -/

theorem chain (x : ℕ → ℚ) (e : ℕ → ℕ) (s n : ℕ)
    (hx : ∀ l < n, 2 ^ (e (s + l)) * x (s + l + 1) = 3 * x (s + l) + 1) :
    2 ^ (∑ l ∈ Finset.range n, e (s + l)) * x (s + n) = 3 ^ n * x s + (rhoF e s n : ℚ) := by
  induction n with
  | zero => simp [rhoF]
  | succ n ih =>
    have ih' := ih (fun l hl => hx l (by omega))
    have h1 := hx n (by omega)
    rw [Finset.sum_range_succ, pow_add, rhoF_succ]
    push_cast
    have e2 : (2 : ℚ) ^ (∑ l ∈ Finset.range n, e (s + l)) * 2 ^ e (s + n) * x (s + (n + 1)) =
        2 ^ (∑ l ∈ Finset.range n, e (s + l)) * (2 ^ e (s + n) * x (s + n + 1)) := by
      rw [show s + (n + 1) = s + n + 1 from rfl]; ring
    rw [e2, h1]
    linear_combination 3 * ih'

section
variable {w : List ℕ} {t a H : ℕ}

theorem enum_rev {r : ℕ → ℕ} (hr : IsReversalEnumeration w t a r) (i : ℕ) : IsReversal w t a (r i) :=
  ((hr.2 (r i)).mp ⟨i, rfl⟩).2

theorem enum_gap {r : ℕ → ℕ} (hr : IsReversalEnumeration w t a r) {i m : ℕ}
    (h1 : r i < m) (h2 : m < r (i + 1)) : ¬ IsReversal w t a m := by
  intro hm
  have h0 : r 0 ≤ r i := hr.1.monotone (Nat.zero_le i)
  obtain ⟨j, hj⟩ := (hr.2 m).mpr ⟨by omega, hm⟩
  subst hj
  have a1 := hr.1.lt_iff_lt.mp h1
  have a2 := hr.1.lt_iff_lt.mp h2
  omega

theorem enum_exists {r : ℕ → ℕ} (hr : IsReversalEnumeration w t a r) {m : ℕ}
    (h0 : r 0 ≤ m) (hm : IsReversal w t a m) : ∃ i, r i = m :=
  (hr.2 m).mpr ⟨h0, hm⟩

/-- Block length, total of normalized letters, and actual numerator, as naturals. -/
def bn (r : ℕ → ℕ) (m : ℕ) : ℕ := r (m + 1) - r m

def bA (w : List ℕ) (t a : ℕ) (r : ℕ → ℕ) (m : ℕ) : ℕ :=
  ∑ l ∈ Finset.range (bn r m), alphaN w t a (r m + 1 + l)

def bR (w : List ℕ) (r : ℕ → ℕ) (m : ℕ) : ℕ := rhoF (letter w) (r m + 1) (bn r m)

theorem bn_pos {r : ℕ → ℕ} (hr : IsReversalEnumeration w t a r) (m : ℕ) : 1 ≤ bn r m := by
  have := hr.1 (show m < m + 1 by omega)
  unfold bn; omega

theorem block_eqs (hp : Hyp w t a H) {s0 n' : ℕ} (hnorm : ∀ l < n', ¬ IsReversal w t a (s0 + l))
    (hrev : IsReversal w t a (s0 + n')) :
    2 ^ (∑ l ∈ Finset.range (n' + 1), alphaN w t a (s0 + l)) * P w t a H (s0 + n' + 1) =
      2 ^ H * (3 ^ (n' + 1) * Q w t a H s0 + (rhoF (letter w) s0 (n' + 1) : ℚ)) ∧
    2 ^ (∑ l ∈ Finset.range (n' + 1), alphaN w t a (s0 + l)) * (2 ^ H * Q w t a H (s0 + n' + 1)) =
      3 ^ (n' + 1) * P w t a H s0 + (rhoF (letter w) s0 (n' + 1) : ℚ) := by
  have cP := chain (P w t a H) (alphaN w t a) s0 n'
    (fun l hl => (step_normal hp (hnorm l hl)).1)
  have cQ := chain (Q w t a H) (alphaN w t a) s0 n'
    (fun l hl => (step_normal hp (hnorm l hl)).2)
  have hcong : rhoF (alphaN w t a) s0 n' = rhoF (letter w) s0 n' :=
    rhoF_congr _ _ _ _ (fun l hl => alphaN_not_rev hp (hnorm l hl))
  have hsum : ∑ l ∈ Finset.range n', alphaN w t a (s0 + l) = ∑ l ∈ Finset.range n', letter w (s0 + l) :=
    Finset.sum_congr rfl fun l hl => alphaN_not_rev hp (hnorm l (Finset.mem_range.mp hl))
  rw [hcong] at cP cQ
  obtain ⟨sP, sQ⟩ := step_rev hp hrev
  rw [Finset.sum_range_succ, pow_add, rhoF_succ, ← hsum]
  push_cast
  constructor
  · calc (2:ℚ) ^ (∑ l ∈ Finset.range n', alphaN w t a (s0 + l)) * 2 ^ alphaN w t a (s0 + n') *
          P w t a H (s0 + n' + 1)
        = 2 ^ (∑ l ∈ Finset.range n', alphaN w t a (s0 + l)) *
          (2 ^ alphaN w t a (s0 + n') * P w t a H (s0 + n' + 1)) := by ring
      _ = 2 ^ H * (3 * (2 ^ (∑ l ∈ Finset.range n', alphaN w t a (s0 + l)) * Q w t a H (s0 + n')) +
          2 ^ (∑ l ∈ Finset.range n', alphaN w t a (s0 + l))) := by rw [sP]; ring
      _ = _ := by rw [cQ]; ring
  · calc (2:ℚ) ^ (∑ l ∈ Finset.range n', alphaN w t a (s0 + l)) * 2 ^ alphaN w t a (s0 + n') *
          (2 ^ H * Q w t a H (s0 + n' + 1))
        = 2 ^ (∑ l ∈ Finset.range n', alphaN w t a (s0 + l)) *
          (2 ^ alphaN w t a (s0 + n') * (2 ^ H * Q w t a H (s0 + n' + 1))) := by ring
      _ = 3 * (2 ^ (∑ l ∈ Finset.range n', alphaN w t a (s0 + l)) * P w t a H (s0 + n')) +
          2 ^ (∑ l ∈ Finset.range n', alphaN w t a (s0 + l)) := by rw [sQ]; ring
      _ = _ := by rw [cP]; ring

theorem block_eqs_r (hp : Hyp w t a H) {r : ℕ → ℕ} (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    2 ^ (bA w t a r m) * P w t a H (r (m + 1) + 1) =
      2 ^ H * (3 ^ (bn r m) * Q w t a H (r m + 1) + (bR w r m : ℚ)) ∧
    2 ^ (bA w t a r m) * (2 ^ H * Q w t a H (r (m + 1) + 1)) =
      3 ^ (bn r m) * P w t a H (r m + 1) + (bR w r m : ℚ) := by
  obtain ⟨n', hn'⟩ : ∃ n', bn r m = n' + 1 := ⟨bn r m - 1, by have := bn_pos hr m; omega⟩
  have hrm : r (m + 1) = r m + n' + 1 := by unfold bn at hn'; have := hr.1 (show m < m + 1 by omega); omega
  have key := block_eqs hp (s0 := r m + 1) (n' := n')
    (fun l hl => enum_gap hr (i := m) (by omega) (by omega))
    (by have := enum_rev hr (m + 1); rwa [hrm, show r m + n' + 1 = r m + 1 + n' by ring] at this)
  unfold bA bR
  rw [hn', show r (m + 1) + 1 = r m + 1 + n' + 1 by omega]
  exact key

end



/-! ### Counting reversals: the period of the block sequence -/

/-- Number of reversals among the positions `i, …, i + n - 1`. -/
def cnt (w : List ℕ) (t a i n : ℕ) : ℕ :=
  ∑ l ∈ Finset.range n, if IsReversal w t a (i + l) then 1 else 0

section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

theorem cnt_add (i n m : ℕ) : cnt w t a i (n + m) = cnt w t a i n + cnt w t a (i + n) m := by
  unfold cnt
  rw [Finset.sum_range_add]
  congr 1
  refine Finset.sum_congr rfl fun l _ => ?_
  simp only [add_assoc]

theorem cnt_succ (i n : ℕ) :
    cnt w t a i (n + 1) = cnt w t a i n + if IsReversal w t a (i + n) then 1 else 0 := by
  unfold cnt; rw [Finset.sum_range_succ]

theorem cnt_t (hp : Hyp w t a H) (i : ℕ) : cnt w t a i t = numReversals w t a := by
  induction i with
  | zero =>
    unfold cnt numReversals
    rw [Finset.card_filter]
    simp
  | succ i ih =>
    rw [← ih]
    unfold cnt
    have h1 : ∑ l ∈ Finset.range (t + 1), (if IsReversal w t a (i + l) then 1 else 0) =
        ∑ l ∈ Finset.range t, (if IsReversal w t a (i + l) then 1 else 0) +
          (if IsReversal w t a (i + t) then 1 else 0) := Finset.sum_range_succ _ _
    have h2 : ∑ l ∈ Finset.range (t + 1), (if IsReversal w t a (i + l) then 1 else 0) =
        ∑ l ∈ Finset.range t, (if IsReversal w t a (i + (l + 1)) then 1 else 0) +
          (if IsReversal w t a (i + 0) then 1 else 0) := Finset.sum_range_succ' _ _
    have h3 : ∑ l ∈ Finset.range t, (if IsReversal w t a (i + 1 + l) then 1 else 0) =
        ∑ l ∈ Finset.range t, (if IsReversal w t a (i + (l + 1)) then 1 else 0) := by
      refine Finset.sum_congr rfl fun l _ => ?_
      rw [show i + 1 + l = i + (l + 1) by ring]
    rw [h3]
    simp only [Nat.add_zero] at h2
    have h4 : (if IsReversal w t a (i + t) then 1 else 0) = (if IsReversal w t a i then 1 else 0) := by
      simp only [rev_add_t hp]
    omega

theorem height_cnt (hp : Hyp w t a H) (i n : ℕ) :
    (Even (cnt w t a i n) ∧ height w t a (i + n) = height w t a i) ∨
    (Odd (cnt w t a i n) ∧ height w t a (i + n) = - height w t a i) := by
  induction n with
  | zero => left; simp [cnt]
  | succ n ih =>
    rw [cnt_succ]
    by_cases hr : IsReversal w t a (i + n)
    · have hh : height w t a (i + n + 1) = - height w t a (i + n) := by
        have := (rev_iff hp (i + n)).mp hr
        have h1 := height_eq hp (i + n)
        have h2 := height_eq hp (i + n + 1)
        have := hp.H1
        omega
      simp only [hr, ite_true]
      rw [← add_assoc, hh]
      rcases ih with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · right; refine ⟨?_, by rw [h2]⟩; exact h1.add_one
      · left; refine ⟨?_, by rw [h2]; ring⟩; exact h1.add_one
    · have hh : height w t a (i + n + 1) = height w t a (i + n) := by
        rw [rev_iff hp] at hr; push Not at hr; exact hr
      simp only [hr, ite_false]
      rw [← add_assoc, hh]
      simpa using ih

theorem numReversals_odd (hp : Hyp w t a H) : Odd (numReversals w t a) := by
  rw [← cnt_t hp 0]
  have := height_cnt hp 0 t
  have h0 := height_eq hp 0
  have h1 := hp.H1
  have ht := height_add_t hp 0
  simp only [zero_add] at this ht
  rcases this with ⟨h1', h2⟩ | ⟨h1', h2⟩
  · exfalso; omega
  · exact h1'

theorem cnt_enum {r : ℕ → ℕ} (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    ∀ b, m ≤ b → cnt w t a (r m) (r b - r m) = b - m := by
  intro b hb
  induction b, hb using Nat.le_induction with
  | base => simp [cnt]
  | succ b hb ih =>
    have hm : r m ≤ r b := hr.1.monotone hb
    have hlt : r b < r (b + 1) := hr.1 (by omega)
    have e1 : r (b + 1) - r m = (r b - r m) + (r (b + 1) - r b) := by omega
    rw [e1, cnt_add, ih, show r m + (r b - r m) = r b by omega]
    obtain ⟨n', hn'⟩ : ∃ n', r (b + 1) - r b = n' + 1 := ⟨r (b + 1) - r b - 1, by omega⟩
    rw [hn']
    have : cnt w t a (r b) (n' + 1) = 1 := by
      unfold cnt
      rw [Finset.sum_range_succ']
      have hz : ∑ l ∈ Finset.range n', (if IsReversal w t a (r b + (l + 1)) then 1 else 0) = 0 := by
        refine Finset.sum_eq_zero fun l hl => ?_
        have := Finset.mem_range.mp hl
        simp [enum_gap hr (i := b) (m := r b + (l + 1)) (by omega) (by omega)]
      rw [hz, Nat.add_zero]
      simp [enum_rev hr b]
    rw [this]
    omega

theorem r_add_k (hp : Hyp w t a H) {r : ℕ → ℕ} (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    r (m + numReversals w t a) = r m + t := by
  have hrev : IsReversal w t a (r m + t) := (rev_add_t hp (r m)).mpr (enum_rev hr m)
  obtain ⟨b, hb⟩ := enum_exists hr (by have := hr.1.monotone (Nat.zero_le m); omega) hrev
  have ht := hp.t_pos
  have hmb : m ≤ b := by
    by_contra h
    have := hr.1.monotone (show b ≤ m by omega)
    omega
  have h1 := cnt_enum hr m b hmb
  rw [hb, show r m + t - r m = t by omega, cnt_t hp] at h1
  rw [show m + numReversals w t a = b by omega, hb]

theorem bn_add_k (hp : Hyp w t a H) {r : ℕ → ℕ} (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    bn r (m + numReversals w t a) = bn r m := by
  unfold bn
  rw [show m + numReversals w t a + 1 = (m + 1) + numReversals w t a by ring, r_add_k hp hr,
    r_add_k hp hr]
  omega

theorem sum_normLetter (i n : ℕ) :
    ∑ l ∈ Finset.range n, normLetter w t a (i + l) =
      (∑ l ∈ Finset.range n, (letter w (i + l) : ℤ)) + min (height w t a (i + n)) 0 -
        min (height w t a i) 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, ih]
    unfold normLetter
    rw [← add_assoc]
    ring

theorem sum_alphaN_window (hp : Hyp w t a H) (i : ℕ) :
    ∑ l ∈ Finset.range t, alphaN w t a (i + l) = a := by
  have h := sum_normLetter (w := w) (t := t) (a := a) i t
  rw [height_add_t hp] at h
  have hs : (∑ l ∈ Finset.range t, (letter w (i + l) : ℤ)) = height w t a i + a := by
    unfold height; ring
  rw [hs] at h
  have : (∑ l ∈ Finset.range t, (alphaN w t a (i + l) : ℤ)) = a := by
    rw [Finset.sum_congr rfl fun l _ => alphaN_cast hp (i + l), h]
    simp only [min_def]
    split_ifs <;> omega
  exact_mod_cast this

theorem bA_add_k (hp : Hyp w t a H) {r : ℕ → ℕ} (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    bA w t a r (m + numReversals w t a) = bA w t a r m := by
  unfold bA
  rw [bn_add_k hp hr, r_add_k hp hr]
  refine Finset.sum_congr rfl fun l _ => ?_
  rw [show r m + t + 1 + l = (r m + 1 + l) + t by ring, alphaN_add_t hp]

theorem sum_bn (hr : IsReversalEnumeration w t a r) (m c : ℕ) :
    ∑ u ∈ Finset.range c, bn r (m + u) = r (m + c) - r m := by
  induction c with
  | zero => simp
  | succ c ih =>
    rw [Finset.sum_range_succ, ih]
    have h1 : r m ≤ r (m + c) := hr.1.monotone (by omega)
    have h2 := hr.1 (show m + c < m + c + 1 by omega)
    unfold bn
    rw [← add_assoc]
    omega

theorem sum_bA (hr : IsReversalEnumeration w t a r) (m c : ℕ) :
    ∑ u ∈ Finset.range c, bA w t a r (m + u) =
      ∑ l ∈ Finset.range (r (m + c) - r m), alphaN w t a (r m + 1 + l) := by
  induction c with
  | zero => simp
  | succ c ih =>
    rw [Finset.sum_range_succ, ih]
    have h1 : r m ≤ r (m + c) := hr.1.monotone (by omega)
    have h2 := hr.1 (show m + c < m + c + 1 by omega)
    have e : r (m + (c + 1)) - r m = (r (m + c) - r m) + bn r (m + c) := by
      unfold bn; rw [← add_assoc]; omega
    rw [e, Finset.sum_range_add]
    unfold bA
    congr 1
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [show r m + 1 + (r (m + c) - r m + l) = r (m + c) + 1 + l by omega]

theorem sum_bn_k (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    ∑ u ∈ Finset.range (numReversals w t a), bn r (m + u) = t := by
  rw [sum_bn hr, r_add_k hp hr]; omega

theorem sum_bA_k (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    ∑ u ∈ Finset.range (numReversals w t a), bA w t a r (m + u) = a := by
  rw [sum_bA hr, r_add_k hp hr, show r m + t - r m = t by omega, sum_alphaN_window hp]

end



section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

/-! ### Links to the statement's block data -/

theorem blockLen_eq (r : ℕ → ℕ) (m : ℕ) : blockLen r m = bn r m := rfl

theorem blockTotal_eq (hp : Hyp w t a H) (r : ℕ → ℕ) (m : ℕ) :
    blockTotal w t a r m = (bA w t a r m : ℤ) := by
  unfold blockTotal bA bn
  rw [← Finset.Ico_add_one_add_one_eq_Ioc, Finset.sum_Ico_eq_sum_range]
  simp only [Nat.add_sub_add_right]
  push_cast
  refine Finset.sum_congr rfl fun l _ => ?_
  rw [alphaN_cast hp]

theorem blockNum_eq (r : ℕ → ℕ) (m : ℕ) : blockNum w r m = bR w r m := by
  unfold blockNum bR
  have := rho_eq ((List.range (blockLen r m)).map fun l => letter w (r m + 1 + l)) (letter w)
    (r m + 1) (fun l hl => by
      simp only [List.length_map, List.length_range] at hl
      simp [hl])
  simpa [blockLen_eq, bn] using this

theorem labelX_eq (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (m : ℕ) :
    labelX w t a H r m = P w t a H (r m + 1) := rfl

theorem labelY_eq (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (m : ℕ) :
    labelY w t a H r m = Q w t a H (r m + 1) := rfl

end



/-! ### The block difference recurrence -/

/-- `X_m`, `Y_m`: the labelled pair at the start of block `m`. -/
def Xs (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (m : ℕ) : ℚ := P w t a H (r m + 1)

def Ys (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (m : ℕ) : ℚ := Q w t a H (r m + 1)

/-- `T_m = 2^(A_m - H)`. -/
def Tn (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (m : ℕ) : ℕ := 2 ^ (bA w t a r m - H)

/-- `d_m = (X_m - Y_m) / T_m`. -/
noncomputable def dd (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (m : ℕ) : ℚ :=
  (Xs w t a H r m - Ys w t a H r m) / (Tn w t a H r m : ℚ)

section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

theorem bA_ge (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    H + 1 ≤ bA w t a r m := by
  obtain ⟨n', hn'⟩ : ∃ n', bn r m = n' + 1 := ⟨bn r m - 1, by have := bn_pos hr m; omega⟩
  have hrm : r (m + 1) = r m + 1 + n' := by
    unfold bn at hn'; have := hr.1 (show m < m + 1 by omega); omega
  have h1 : H + 1 ≤ alphaN w t a (r m + 1 + n') := by
    rw [← hrm]; exact alphaN_rev hp (enum_rev hr (m + 1))
  unfold bA
  rw [hn']
  calc H + 1 ≤ alphaN w t a (r m + 1 + n') := h1
    _ ≤ _ := Finset.single_le_sum (f := fun l => alphaN w t a (r m + 1 + l)) (fun _ _ => Nat.zero_le _)
        (Finset.mem_range.mpr (Nat.lt_succ_self n'))

theorem Tn_pos (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (m : ℕ) : (0 : ℚ) < Tn w t a H r m := by
  unfold Tn; positivity

theorem pow_bA (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    (2 : ℚ) ^ (bA w t a r m) = 2 ^ H * (Tn w t a H r m : ℚ) := by
  have := bA_ge hp hr m
  unfold Tn
  push_cast
  rw [← pow_add]; congr 1; omega

theorem B1 (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    (Tn w t a H r m : ℚ) * Xs w t a H r (m + 1) =
      3 ^ (bn r m) * Ys w t a H r m + (bR w r m : ℚ) := by
  have h := (block_eqs_r hp hr m).1
  rw [pow_bA hp hr] at h
  have h2 : (2 : ℚ) ^ H ≠ 0 := by positivity
  unfold Xs Ys
  apply mul_left_cancel₀ h2
  linear_combination h

theorem B2 (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    ((2 : ℚ) ^ H) ^ 2 * (Tn w t a H r m : ℚ) * Ys w t a H r (m + 1) =
      3 ^ (bn r m) * Xs w t a H r m + (bR w r m : ℚ) := by
  have h := (block_eqs_r hp hr m).2
  rw [pow_bA hp hr] at h
  unfold Xs Ys
  linear_combination h

theorem dd_mul (m : ℕ) :
    (Tn w t a H r m : ℚ) * dd w t a H r m = Xs w t a H r m - Ys w t a H r m := by
  unfold dd
  have := (Tn_pos w t a H r m).ne'
  field_simp

theorem D1 (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    ((2 : ℚ) ^ H) ^ 2 * Ys w t a H r (m + 1) - Xs w t a H r (m + 1) =
      3 ^ (bn r m) * dd w t a H r m := by
  have h1 := B1 hp hr m
  have h2 := B2 hp hr m
  have h3 := dd_mul (w := w) (t := t) (a := a) (H := H) (r := r) m
  have := (Tn_pos w t a H r m).ne'
  apply mul_left_cancel₀ this
  linear_combination h2 - h1 - 3 ^ (bn r m) * h3

theorem D3 (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    (((2 : ℚ) ^ H) ^ 2 - 1) * Ys w t a H r (m + 1) =
      3 ^ (bn r m) * dd w t a H r m + (Tn w t a H r (m + 1) : ℚ) * dd w t a H r (m + 1) := by
  have h1 := D1 hp hr m
  have h3 := dd_mul (w := w) (t := t) (a := a) (H := H) (r := r) (m + 1)
  linear_combination h1 - h3

theorem D4 (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    (2 : ℚ) ^ (bA w t a r (m + 1) + bA w t a r (m + 2)) * dd w t a H r (m + 2) =
      3 ^ (bn r m + bn r (m + 1)) * dd w t a H r m +
        (((2 : ℚ) ^ H) ^ 2 - 1) * (bR w r (m + 1) : ℚ) := by
  have e1 := D3 hp hr m
  have e2 := D3 hp hr (m + 1)
  have e3 := B1 hp hr (m + 1)
  have e4 := dd_mul (w := w) (t := t) (a := a) (H := H) (r := r) (m + 2)
  rw [pow_add, pow_bA hp hr, pow_bA hp hr]
  have : ((2 : ℚ) ^ H) ^ 2 * ((Tn w t a H r (m + 1) : ℚ) * (Tn w t a H r (m + 2) : ℚ)) =
      2 ^ H * (Tn w t a H r (m + 1) : ℚ) * (2 ^ H * (Tn w t a H r (m + 2) : ℚ)) := by ring
  rw [show (2 : ℚ) ^ H * (Tn w t a H r (m + 1) : ℚ) * (2 ^ H * (Tn w t a H r (m + 2) : ℚ)) =
    ((2 : ℚ) ^ H) ^ 2 * ((Tn w t a H r (m + 1) : ℚ) * (Tn w t a H r (m + 2) : ℚ)) by ring, pow_add]
  linear_combination (((2 : ℚ) ^ H) ^ 2 - 1) * e3
    + (((2 : ℚ) ^ H) ^ 2 - 1) * (Tn w t a H r (m + 1) : ℚ) * e4
    - (Tn w t a H r (m + 1) : ℚ) * e2 + 3 ^ (bn r (m + 1)) * e1

end



/-! ### Positivity of the differences -/

theorem unroll (c rr f : ℕ → ℚ) (k : ℕ) (hk : 1 ≤ k) (hc : ∀ j, 0 < c j) (hrr : ∀ j, 0 < rr j)
    (hf : ∀ j, f (j + 1) = c j * f j + rr j) (hper : f k = f 0)
    (hprod : ∏ j ∈ Finset.range k, c j < 1) : ∀ j, 0 < f j := by
  have claim : ∀ n, 1 ≤ n → ∃ y : ℚ, 0 < y ∧ f n = (∏ j ∈ Finset.range n, c j) * f 0 + y := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => exact ⟨rr 0, hrr 0, by rw [hf 0]; simp⟩
    | succ n hn ih =>
      obtain ⟨y, hy, hfn⟩ := ih
      refine ⟨c n * y + rr n, by have := hc n; have := hrr n; positivity, ?_⟩
      rw [hf n, hfn, Finset.prod_range_succ]
      ring
  obtain ⟨y, hy, hfk⟩ := claim k hk
  have h0 : 0 < f 0 := by
    rw [hper] at hfk
    have h1 : f 0 * (1 - ∏ j ∈ Finset.range k, c j) = y := by linarith
    have h2 : 0 < 1 - ∏ j ∈ Finset.range k, c j := by linarith
    by_contra hneg
    have : f 0 * (1 - ∏ j ∈ Finset.range k, c j) ≤ 0 :=
      mul_nonpos_of_nonpos_of_nonneg (not_lt.mp hneg) h2.le
    linarith
  intro j
  induction j with
  | zero => exact h0
  | succ j ih => rw [hf j]; have := hc j; have := hrr j; positivity

theorem sum_two_mul (g : ℕ → ℕ) (c : ℕ) :
    ∑ j ∈ Finset.range c, (g (2 * j) + g (2 * j + 1)) = ∑ u ∈ Finset.range (2 * c), g u := by
  induction c with
  | zero => simp
  | succ c ih =>
    rw [Finset.sum_range_succ, ih, show 2 * (c + 1) = 2 * c + 1 + 1 by ring,
      Finset.sum_range_succ, Finset.sum_range_succ]
    ring

section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

theorem dd_add_k (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    dd w t a H r (m + numReversals w t a) = dd w t a H r m := by
  unfold dd Xs Ys Tn
  rw [bA_add_k hp hr, r_add_k hp hr, show r m + t + 1 = r m + 1 + t by ring, P_add_t hp, Q_add_t hp]

theorem dd_add_two_k (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    dd w t a H r (m + 2 * numReversals w t a) = dd w t a H r m := by
  rw [two_mul, ← add_assoc, dd_add_k hp hr, dd_add_k hp hr]

theorem sum_bn_two_k (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) :
    ∑ u ∈ Finset.range (2 * numReversals w t a), bn r u = 2 * t := by
  have := sum_bn hr 0 (2 * numReversals w t a)
  simp only [zero_add] at this
  have h0 : r (numReversals w t a) = r 0 + t := by simpa using r_add_k hp hr 0
  rw [this, two_mul, r_add_k hp hr, h0]
  omega

theorem sum_bA_two_k (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) :
    ∑ u ∈ Finset.range (2 * numReversals w t a), bA w t a r (1 + u) = 2 * a := by
  rw [sum_bA hr, show 1 + 2 * numReversals w t a = (1 + numReversals w t a) + numReversals w t a by ring,
    r_add_k hp hr, r_add_k hp hr]
  rw [show r 1 + t + t - r 1 = t + t by omega, Finset.sum_range_add, sum_alphaN_window hp]
  have := sum_alphaN_window hp (r 1 + 1 + t)
  rw [show ∑ x ∈ Finset.range t, alphaN w t a (r 1 + 1 + (t + x)) =
    ∑ x ∈ Finset.range t, alphaN w t a (r 1 + 1 + t + x) from
      Finset.sum_congr rfl fun x _ => by rw [show r 1 + 1 + (t + x) = r 1 + 1 + t + x by ring], this]; ring

theorem dd_pos (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    0 < dd w t a H r m := by
  set k := numReversals w t a with hk
  have hkodd : Odd k := numReversals_odd hp
  have hk1 : 1 ≤ k := hkodd.pos
  have hB : (1 : ℚ) < ((2 : ℚ) ^ H) ^ 2 := by
    have := hp.H1
    have h2 : (1 : ℚ) < 2 ^ H := one_lt_pow₀ (by norm_num) (by omega)
    nlinarith
  have hbR : ∀ m, 0 < (bR w r m : ℚ) := by
    intro m
    obtain ⟨n', hn'⟩ : ∃ n', bn r m = n' + 1 := ⟨bn r m - 1, by have := bn_pos hr m; omega⟩
    unfold bR; rw [hn']
    exact_mod_cast rhoF_pos _ _ _
  let c : ℕ → ℚ := fun m =>
    (3 : ℚ) ^ (bn r m + bn r (m + 1)) / 2 ^ (bA w t a r (m + 1) + bA w t a r (m + 2))
  let rr : ℕ → ℚ := fun m =>
    (((2 : ℚ) ^ H) ^ 2 - 1) * (bR w r (m + 1) : ℚ) /
      2 ^ (bA w t a r (m + 1) + bA w t a r (m + 2))
  have hrec : ∀ m, dd w t a H r (m + 2) = c m * dd w t a H r m + rr m := by
    intro m
    have h := D4 hp hr m
    have hne : (2 : ℚ) ^ (bA w t a r (m + 1) + bA w t a r (m + 2)) ≠ 0 := by positivity
    simp only [c, rr]
    field_simp
    linarith
  have hc : ∀ m, 0 < c m := fun m => by simp only [c]; positivity
  have hrr : ∀ m, 0 < rr m := fun m => by
    simp only [rr]
    have := hbR (m + 1)
    have : 0 < ((2 : ℚ) ^ H) ^ 2 - 1 := by linarith
    positivity
  have hprod : ∏ j ∈ Finset.range k, c (2 * j) < 1 := by
    simp only [c]
    rw [Finset.prod_div_distrib, Finset.prod_pow_eq_pow_sum, Finset.prod_pow_eq_pow_sum]
    have e1 : ∑ j ∈ Finset.range k, (bn r (2 * j) + bn r (2 * j + 1)) = 2 * t := by
      rw [sum_two_mul (fun u => bn r u) k, sum_bn_two_k hp hr]
    have e2 : ∑ j ∈ Finset.range k, (bA w t a r (2 * j + 1) + bA w t a r (2 * j + 2)) = 2 * a := by
      have := sum_two_mul (fun u => bA w t a r (1 + u)) k
      rw [sum_bA_two_k hp hr] at this
      rw [← this]
      refine Finset.sum_congr rfl fun j _ => ?_
      simp only [add_comm 1]
    rw [e1, e2, div_lt_one (by positivity)]
    have := delta_pos hp
    linarith
  have hfpos := unroll (fun j => c (2 * j)) (fun j => rr (2 * j)) (fun j => dd w t a H r (2 * j)) k hk1
    (fun j => hc _) (fun j => hrr _) (fun j => by
      show dd w t a H r (2 * (j + 1)) = _
      rw [show 2 * (j + 1) = 2 * j + 2 by ring]; exact hrec _)
    (by show dd w t a H r (2 * k) = dd w t a H r (2 * 0)
        have := dd_add_two_k hp hr 0
        rwa [zero_add, mul_zero] at *)
    hprod
  rcases Nat.even_or_odd m with ⟨j, hj⟩ | ⟨j, hj⟩
  · have := hfpos j
    rw [show m = 2 * j by omega]; exact this
  · have hk' : Odd k := hkodd
    obtain ⟨q, hq⟩ := hk'
    have := hfpos (j + q + 1)
    have h2 : dd w t a H r (m + k) = dd w t a H r m := dd_add_k hp hr m
    rw [← h2]
    rw [show m + k = 2 * (j + q + 1) by omega]
    exact this

end



/-! ### The conductor arithmetic -/

/-- `g = gcd(D, B + 1)` and `p = gcd(M, B - 1)` as integers. -/
def gz (t a H : ℕ) : ℤ := (Int.gcd ((2 : ℤ) ^ a - 3 ^ t) (2 ^ H + 1) : ℤ)

def pz (t a H : ℕ) : ℤ := (Int.gcd ((2 : ℤ) ^ a + 3 ^ t) (2 ^ H - 1) : ℤ)

/-- `(B + 1) / g` and `(B - 1) / p`. -/
def L1 (t a H : ℕ) : ℤ := (2 ^ H + 1) / gz t a H

def L2 (t a H : ℕ) : ℤ := (2 ^ H - 1) / pz t a H

section
variable {t a H : ℕ}

theorem convG_cast (t a H : ℕ) : ((convG t a H : ℕ) : ℤ) = gz t a H * pz t a H := by
  unfold convG gz pz; push_cast; rfl

theorem two_pow_pos_sub (hH : 1 ≤ H) : (0 : ℤ) < 2 ^ H - 1 := by
  have : (2 : ℤ) ^ 1 ≤ 2 ^ H := pow_le_pow_right₀ (by norm_num) hH
  linarith

theorem gz_dvd_B (t a H : ℕ) : gz t a H ∣ 2 ^ H + 1 := Int.gcd_dvd_right _ _

theorem gz_dvd_D (t a H : ℕ) : gz t a H ∣ 2 ^ a - 3 ^ t := Int.gcd_dvd_left _ _

theorem pz_dvd_B (t a H : ℕ) : pz t a H ∣ 2 ^ H - 1 := Int.gcd_dvd_right _ _

theorem pz_dvd_M (t a H : ℕ) : pz t a H ∣ 2 ^ a + 3 ^ t := Int.gcd_dvd_left _ _

theorem gz_pos (t a H : ℕ) : 0 < gz t a H := by
  unfold gz
  have : ((2 : ℤ) ^ H + 1) ≠ 0 := by positivity
  exact_mod_cast Int.gcd_pos_of_ne_zero_right _ this

theorem pz_pos (hH : 1 ≤ H) (t a : ℕ) : 0 < pz t a H := by
  unfold pz
  have : ((2 : ℤ) ^ H - 1) ≠ 0 := (two_pow_pos_sub hH).ne'
  exact_mod_cast Int.gcd_pos_of_ne_zero_right _ this

theorem coprime_B (hH : 1 ≤ H) : IsCoprime ((2 : ℤ) ^ H + 1) (2 ^ H - 1) := by
  refine ⟨1 - 2 ^ (H - 1), 2 ^ (H - 1), ?_⟩
  have : (2 : ℤ) ^ H = 2 * 2 ^ (H - 1) := by
    rw [← pow_succ']; congr 1; omega
  rw [this]; ring

theorem coprime_gp (hH : 1 ≤ H) (t a : ℕ) : IsCoprime (gz t a H) (pz t a H) :=
  ((coprime_B hH).of_isCoprime_of_dvd_left (gz_dvd_B t a H)).of_isCoprime_of_dvd_right
    (pz_dvd_B t a H)

theorem G_dvd_B2 (t a H : ℕ) : gz t a H * pz t a H ∣ ((2 : ℤ) ^ H) ^ 2 - 1 := by
  have : ((2 : ℤ) ^ H) ^ 2 - 1 = (2 ^ H + 1) * (2 ^ H - 1) := by ring
  rw [this]
  exact mul_dvd_mul (gz_dvd_B t a H) (pz_dvd_B t a H)

theorem eq_L1 (t a H : ℕ) : (2 : ℤ) ^ H + 1 = gz t a H * L1 t a H :=
  (Int.mul_ediv_cancel' (gz_dvd_B t a H)).symm

theorem eq_L2 (t a H : ℕ) : (2 : ℤ) ^ H - 1 = pz t a H * L2 t a H :=
  (Int.mul_ediv_cancel' (pz_dvd_B t a H)).symm

theorem L1_pos (t a H : ℕ) : 0 < L1 t a H := by
  have h := eq_L1 t a H
  have hg := gz_pos t a H
  have : (0 : ℤ) < 2 ^ H + 1 := by positivity
  rw [h] at this
  exact pos_of_mul_pos_right this hg.le

theorem L2_pos (hH : 1 ≤ H) (t a : ℕ) : 0 < L2 t a H := by
  have h := eq_L2 t a H
  have hg := pz_pos hH t a
  have := two_pow_pos_sub hH
  rw [h] at this
  exact pos_of_mul_pos_right this hg.le

theorem coprime_L (hH : 1 ≤ H) (t a : ℕ) : IsCoprime (L1 t a H) (L2 t a H) := by
  have h := coprime_B hH
  rw [eq_L1 t a H, eq_L2 t a H] at h
  exact (h.of_mul_left_right).of_mul_right_right

theorem L1_odd (t a H : ℕ) (hH : 1 ≤ H) : Odd (L1 t a H) := by
  have h := eq_L1 t a H
  have : Odd ((2 : ℤ) ^ H + 1) := by
    have : Even ((2 : ℤ) ^ H) := (Int.even_pow.mpr ⟨even_two, by omega⟩)
    exact this.add_one
  rw [h] at this
  exact (Int.odd_mul.mp this).2

theorem L2_odd (t a H : ℕ) (hH : 1 ≤ H) : Odd (L2 t a H) := by
  have h := eq_L2 t a H
  have : Odd ((2 : ℤ) ^ H - 1) := by
    have : Even ((2 : ℤ) ^ H) := (Int.even_pow.mpr ⟨even_two, by omega⟩)
    exact this.sub_odd odd_one
  rw [h] at this
  exact (Int.odd_mul.mp this).2

theorem convL_eq (hH : 1 ≤ H) (t a : ℕ) :
    convL t a H = ((L1 t a H * L2 t a H : ℤ) : ℚ) := by
  unfold convL
  have hG : ((convG t a H : ℕ) : ℚ) = ((gz t a H * pz t a H : ℤ) : ℚ) := by
    have := convG_cast t a H
    exact_mod_cast this
  have hg : (gz t a H : ℚ) ≠ 0 := by exact_mod_cast (gz_pos t a H).ne'
  have hpp : (pz t a H : ℚ) ≠ 0 := by exact_mod_cast (pz_pos hH t a).ne'
  have h1 : ((2 : ℚ) ^ H + 1) = (gz t a H : ℚ) * (L1 t a H : ℚ) := by exact_mod_cast eq_L1 t a H
  have h2 : ((2 : ℚ) ^ H - 1) = (pz t a H : ℚ) * (L2 t a H : ℚ) := by exact_mod_cast eq_L2 t a H
  rw [hG]
  push_cast
  rw [div_eq_iff (mul_ne_zero hg hpp)]
  have : ((2 : ℚ) ^ H) ^ 2 - 1 = ((2 : ℚ) ^ H + 1) * (2 ^ H - 1) := by ring
  rw [this, h1, h2]; ring

theorem three_not_dvd_two_pow (a : ℕ) : ¬ (3 : ℤ) ∣ 2 ^ a := by
  intro h
  have := Prime.dvd_of_dvd_pow Int.prime_three h
  omega

theorem three_not_dvd_gz (ht : 1 ≤ t) (a H : ℕ) : ¬ (3 : ℤ) ∣ gz t a H := by
  intro h
  have h1 := h.trans (gz_dvd_D t a H)
  have h3 : (3 : ℤ) ∣ 3 ^ t := dvd_pow_self 3 (by omega)
  apply three_not_dvd_two_pow a
  have : (2 : ℤ) ^ a = (2 ^ a - 3 ^ t) + 3 ^ t := by ring
  rw [this]; exact dvd_add h1 h3

theorem three_not_dvd_pz (ht : 1 ≤ t) (a H : ℕ) : ¬ (3 : ℤ) ∣ pz t a H := by
  intro h
  have h1 := h.trans (pz_dvd_M t a H)
  have h3 : (3 : ℤ) ∣ 3 ^ t := dvd_pow_self 3 (by omega)
  apply three_not_dvd_two_pow a
  have : (2 : ℤ) ^ a = (2 ^ a + 3 ^ t) - 3 ^ t := by ring
  rw [this]; exact dvd_sub h1 h3

theorem G_odd (hH : 1 ≤ H) (t a : ℕ) : Odd (gz t a H * pz t a H) := by
  have h := Int.odd_mul.mpr ⟨(L1_odd t a H hH), (L2_odd t a H hH)⟩
  have e1 : Odd (gz t a H) := by
    have := eq_L1 t a H
    have : Odd ((2 : ℤ) ^ H + 1) := by
      have : Even ((2 : ℤ) ^ H) := (Int.even_pow.mpr ⟨even_two, by omega⟩)
      exact this.add_one
    rw [eq_L1 t a H] at this
    exact (Int.odd_mul.mp this).1
  have e2 : Odd (pz t a H) := by
    have : Odd ((2 : ℤ) ^ H - 1) := by
      have : Even ((2 : ℤ) ^ H) := (Int.even_pow.mpr ⟨even_two, by omega⟩)
      exact this.sub_odd odd_one
    rw [eq_L2 t a H] at this
    exact (Int.odd_mul.mp this).1
  exact e1.mul e2

theorem coprime_G_two (hH : 1 ≤ H) (t a : ℕ) : IsCoprime (gz t a H * pz t a H) 2 := by
  obtain ⟨c, hc⟩ := G_odd hH t a
  exact ⟨1, -c, by rw [hc]; ring⟩

theorem coprime_G_three (ht : 1 ≤ t) (a : ℕ) :
    IsCoprime (gz t a H * pz t a H) 3 := by
  have h3 : IsCoprime (3 : ℤ) (gz t a H * pz t a H) := by
    rw [Irreducible.coprime_iff_not_dvd (Prime.irreducible Int.prime_three)]
    intro h
    rcases Int.prime_three.dvd_or_dvd h with h | h
    · exact three_not_dvd_gz ht a H h
    · exact three_not_dvd_pz ht a H h
  exact h3.symm

theorem coprime_G_pow (ht : 1 ≤ t) (hH : 1 ≤ H) (a k : ℕ) :
    IsCoprime (gz t a H * pz t a H) (((2 : ℤ) ^ H) ^ k * 3 ^ t) :=
  IsCoprime.mul_right (IsCoprime.pow_right (IsCoprime.pow_right (coprime_G_two hH t a)))
    (IsCoprime.pow_right (coprime_G_three ht a))

theorem G_dvd_k {k : ℕ} (hk : Odd k) (hH : 1 ≤ H) (t a : ℕ) :
    gz t a H * pz t a H ∣ 2 ^ a + 3 ^ t * ((2 : ℤ) ^ H) ^ k := by
  refine (coprime_gp hH t a).mul_dvd ?_ ?_
  · have h1 : (2 : ℤ) ^ H + 1 ∣ ((2 : ℤ) ^ H) ^ k + 1 := by
      simpa using Odd.add_dvd_pow_add_pow ((2 : ℤ) ^ H) 1 hk
    have h2 := (gz_dvd_B t a H).trans h1
    have : (2 : ℤ) ^ a + 3 ^ t * ((2 : ℤ) ^ H) ^ k = (2 ^ a - 3 ^ t) + 3 ^ t * (((2 : ℤ) ^ H) ^ k + 1) := by
      ring
    rw [this]
    exact dvd_add (gz_dvd_D t a H) (dvd_mul_of_dvd_right h2 _)
  · have h1 : (2 : ℤ) ^ H - 1 ∣ ((2 : ℤ) ^ H) ^ k - 1 := by
      simpa using sub_dvd_pow_sub_pow ((2 : ℤ) ^ H) 1 k
    have h2 := (pz_dvd_B t a H).trans h1
    have : (2 : ℤ) ^ a + 3 ^ t * ((2 : ℤ) ^ H) ^ k = (2 ^ a + 3 ^ t) + 3 ^ t * (((2 : ℤ) ^ H) ^ k - 1) := by
      ring
    rw [this]
    exact dvd_add (pz_dvd_M t a H) (dvd_mul_of_dvd_right h2 _)

end



/-! ### Integrality tools and propagation along the source -/

/-- `q` is an integer. -/
def IsInt (q : ℚ) : Prop := ∃ z : ℤ, q = z

theorem dd_coprime {q : ℚ} {c1 c2 : ℤ} (h1 : DD q c1) (h2 : DD q c2) (hc : IsCoprime c1 c2) :
    IsInt q := by
  obtain ⟨z1, hz1⟩ := h1
  obtain ⟨z2, hz2⟩ := h2
  obtain ⟨x, y, hxy⟩ := hc
  refine ⟨x * z1 + y * z2, ?_⟩
  have : (x : ℚ) * c1 + y * c2 = 1 := by exact_mod_cast hxy
  push_cast
  rw [← hz1, ← hz2]
  linear_combination (-q) * this

theorem isCoprime_two_pow_odd {c : ℤ} (h : Odd c) (u : ℕ) : IsCoprime ((2 : ℤ) ^ u) c := by
  obtain ⟨b, hb⟩ := h
  have : IsCoprime (2 : ℤ) c := ⟨-b, 1, by rw [hb]; ring⟩
  exact this.pow_left

theorem isCoprime_two_pow_three_pow (u v : ℕ) : IsCoprime ((2 : ℤ) ^ u) (3 ^ v) := by
  have : IsCoprime (2 : ℤ) 3 := ⟨-1, 1, by norm_num⟩
  exact this.pow

theorem isInt_of_dd_two_odd {q : ℚ} {c : ℤ} (hc : Odd c) (u : ℕ) (h1 : DD q ((2 : ℤ) ^ u))
    (h2 : DD q c) : IsInt q :=
  dd_coprime h1 h2 (isCoprime_two_pow_odd hc u)

theorem dd_int (z : ℤ) (c : ℤ) : DD (z : ℚ) c := ⟨z * c, by push_cast; ring⟩

theorem dd_add {q q' : ℚ} {c : ℤ} (h : DD q c) (h' : DD q' c) : DD (q + q') c := by
  obtain ⟨z, hz⟩ := h; obtain ⟨z', hz'⟩ := h'
  exact ⟨z + z', by push_cast; rw [add_mul, hz, hz']⟩

theorem dd_sub {q q' : ℚ} {c : ℤ} (h : DD q c) (h' : DD q' c) : DD (q - q') c := by
  obtain ⟨z, hz⟩ := h; obtain ⟨z', hz'⟩ := h'
  exact ⟨z - z', by push_cast; rw [sub_mul, hz, hz']⟩

theorem dd_mul_int {q : ℚ} {c : ℤ} (h : DD q c) (z : ℤ) : DD ((z : ℚ) * q) c := by
  obtain ⟨z', hz'⟩ := h
  exact ⟨z * z', by push_cast; rw [mul_assoc, hz']⟩

theorem dd_widen {q : ℚ} {c : ℤ} (h : DD q c) (e : ℤ) : DD q (c * e) := by
  obtain ⟨z', hz'⟩ := h
  exact ⟨z' * e, by push_cast; rw [← hz']; ring⟩

theorem dd_of_int {q : ℚ} (h : IsInt q) (c : ℤ) : DD q c := by
  obtain ⟨z, rfl⟩ := h; exact dd_int z c

theorem isInt_of_dd_one {q : ℚ} (h : DD q 1) : IsInt q := by
  obtain ⟨z, hz⟩ := h; exact ⟨z, by simpa using hz⟩

section
variable {w : List ℕ} {t a H : ℕ}

theorem source_mul_period (hp : Hyp w t a H) (i c : ℕ) :
    source w t a (i + 2 * t * c) = source w t a i := by
  induction c with
  | zero => simp
  | succ c ih =>
    rw [show i + 2 * t * (c + 1) = (i + 2 * t * c) + 2 * t by ring, source_periodic hp, ih]

theorem prop_step (hp : Hyp w t a H) (d : ℤ) (i : ℕ) (h : IsInt ((d : ℚ) * source w t a i)) :
    IsInt ((d : ℚ) * source w t a (i + 1)) := by
  have hs := source_step hp i
  have h1 : DD ((d : ℚ) * source w t a (i + 1)) ((2 : ℤ) ^ (letter w i)) := by
    obtain ⟨z, hz⟩ := h
    refine ⟨3 * z + d, ?_⟩
    push_cast
    rw [← hz]
    linear_combination (d : ℚ) * hs
  have h2 : DD ((d : ℚ) * source w t a (i + 1)) (delta t a : ℤ) := by
    obtain ⟨z, hz⟩ := source_dd hp (i + 1)
    push_cast at hz
    exact ⟨d * z, by push_cast; rw [mul_assoc, hz]⟩
  exact isInt_of_dd_two_odd (by exact_mod_cast delta_odd hp) _ h1 h2

theorem prop_all (hp : Hyp w t a H) (d : ℤ) (i0 : ℕ) (h : IsInt ((d : ℚ) * source w t a i0)) (i : ℕ) :
    IsInt ((d : ℚ) * source w t a i) := by
  have key : ∀ n, IsInt ((d : ℚ) * source w t a (i0 + n)) := by
    intro n
    induction n with
    | zero => simpa using h
    | succ n ih => rw [← add_assoc]; exact prop_step hp d _ ih
  have := key (i + 2 * t * i0 - i0 + 0)
  have ht := hp.t_pos
  have e : i0 + (i + 2 * t * i0 - i0 + 0) = i + 2 * t * i0 := by
    have : i0 ≤ 2 * t * i0 := by nlinarith
    omega
  rw [e, source_mul_period hp] at this
  exact this

end



/-! ### The two conductor divisibilities and the forward direction -/

theorem iter_lemma (f : ℕ → ℚ) (E : ℕ → ℕ) (ε : ℕ → ℤ) (κ : ℤ) (i : ℕ)
    (hf : ∀ j, 2 ^ (E j) * f (j + 1) = ε j * (3 * f j + κ)) :
    ∀ n, ∃ I : ℤ, 2 ^ (∑ l ∈ Finset.range n, E (i + l)) * f (i + n) =
      ((∏ l ∈ Finset.range n, ε (i + l) : ℤ) : ℚ) * 3 ^ n * f i + κ * I := by
  intro n
  induction n with
  | zero => exact ⟨0, by simp⟩
  | succ n ih =>
    obtain ⟨I, hI⟩ := ih
    refine ⟨ε (i + n) * (3 * I + 2 ^ (∑ l ∈ Finset.range n, E (i + l))), ?_⟩
    rw [Finset.sum_range_succ, Finset.prod_range_succ, pow_add]
    have h1 := hf (i + n)
    have e1 : (2 : ℚ) ^ (∑ l ∈ Finset.range n, E (i + l)) * 2 ^ E (i + n) * f (i + (n + 1)) =
        2 ^ (∑ l ∈ Finset.range n, E (i + l)) * (2 ^ E (i + n) * f (i + n + 1)) := by
      rw [← add_assoc]; ring
    rw [e1, h1]
    push_cast at hI ⊢
    linear_combination (ε (i + n) : ℚ) * 3 * hI

theorem prod_eps (w : List ℕ) (t a : ℕ) (i n : ℕ) :
    (∏ l ∈ Finset.range n, (if IsReversal w t a (i + l) then (-1 : ℤ) else 1)) =
      (-1) ^ cnt w t a i n := by
  induction n with
  | zero => simp [cnt]
  | succ n ih =>
    rw [Finset.prod_range_succ, ih, cnt_succ, pow_add]
    by_cases h : IsReversal w t a (i + n) <;> simp [h]

section
variable {w : List ℕ} {t a H : ℕ}

theorem stepS (hp : Hyp w t a H) (i : ℕ) :
    (2 : ℚ) ^ (alphaN w t a i) * (P w t a H (i + 1) + 2 ^ H * Q w t a H (i + 1)) =
      3 * (P w t a H i + 2 ^ H * Q w t a H i) + (2 ^ H + 1) := by
  by_cases hr : IsReversal w t a i
  · obtain ⟨h1, h2⟩ := step_rev hp hr
    linear_combination h1 + h2
  · obtain ⟨h1, h2⟩ := step_normal hp hr
    linear_combination h1 + (2 : ℚ) ^ H * h2

theorem stepU (hp : Hyp w t a H) (i : ℕ) :
    (2 : ℚ) ^ (alphaN w t a i) * (P w t a H (i + 1) - 2 ^ H * Q w t a H (i + 1)) =
      ((if IsReversal w t a i then (-1 : ℤ) else 1 : ℤ) : ℚ) *
        (3 * (P w t a H i - 2 ^ H * Q w t a H i) + (-(2 ^ H - 1 : ℤ) : ℤ)) := by
  by_cases hr : IsReversal w t a i
  · obtain ⟨h1, h2⟩ := step_rev hp hr
    simp only [hr, ite_true]
    push_cast
    linear_combination h1 - h2
  · obtain ⟨h1, h2⟩ := step_normal hp hr
    simp only [hr, ite_false]
    push_cast
    linear_combination h1 - (2 : ℚ) ^ H * h2

theorem SU1 (hp : Hyp w t a H) (i : ℕ) :
    ∃ I : ℤ, ((2 : ℚ) ^ a - 3 ^ t) * (P w t a H i + 2 ^ H * Q w t a H i) = (2 ^ H + 1) * I := by
  obtain ⟨I, hI⟩ := iter_lemma (fun j => P w t a H j + 2 ^ H * Q w t a H j) (alphaN w t a)
    (fun _ => 1) ((2 : ℤ) ^ H + 1) i (fun j => by
      have := stepS hp j
      push_cast
      linear_combination this) t
  refine ⟨I, ?_⟩
  rw [sum_alphaN_window hp, P_add_t hp, Q_add_t hp] at hI
  simp only [Finset.prod_const_one] at hI
  push_cast at hI
  linear_combination hI

theorem SU2 (hp : Hyp w t a H) (i : ℕ) :
    ∃ I : ℤ, ((2 : ℚ) ^ a + 3 ^ t) * (P w t a H i - 2 ^ H * Q w t a H i) =
      -(2 ^ H - 1) * I := by
  obtain ⟨I, hI⟩ := iter_lemma (fun j => P w t a H j - 2 ^ H * Q w t a H j) (alphaN w t a)
    (fun j => if IsReversal w t a j then (-1 : ℤ) else 1) (-(2 ^ H - 1 : ℤ)) i
    (fun j => stepU hp j) t
  refine ⟨I, ?_⟩
  rw [sum_alphaN_window hp, P_add_t hp, Q_add_t hp, prod_eps, cnt_t hp,
    (numReversals_odd hp).neg_one_pow] at hI
  push_cast at hI
  linear_combination hI

end

theorem dvd_of_mul_eq {D E S I : ℤ} (hE : E ≠ 0) (h : D * S = E * I) :
    E / (Int.gcd D E : ℤ) ∣ S := by
  have hg : 0 < Int.gcd D E := Int.gcd_pos_of_ne_zero_right _ hE
  have hc := Int.isCoprime_iff_gcd_eq_one.mpr (Int.gcd_div_gcd_div_gcd hg)
  have h1 : (Int.gcd D E : ℤ) ∣ D := Int.gcd_dvd_left D E
  have h2 : (Int.gcd D E : ℤ) ∣ E := Int.gcd_dvd_right D E
  have hgz : (Int.gcd D E : ℤ) ≠ 0 := by exact_mod_cast hg.ne'
  generalize (Int.gcd D E : ℤ) = g at hc h1 h2 hgz ⊢
  obtain ⟨D', rfl⟩ := h1
  obtain ⟨E', rfl⟩ := h2
  rw [Int.mul_ediv_cancel_left D' hgz, Int.mul_ediv_cancel_left E' hgz] at hc
  rw [Int.mul_ediv_cancel_left E' hgz]
  have h3 : D' * S = E' * I := by
    apply mul_left_cancel₀ hgz
    linear_combination h
  exact hc.symm.dvd_of_dvd_mul_left ⟨I, by linear_combination h3⟩




section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

theorem Lz_pos (hp : Hyp w t a H) : (0 : ℤ) < L1 t a H * L2 t a H :=
  mul_pos (L1_pos t a H) (L2_pos hp.H1 t a)

theorem Lz_odd (hp : Hyp w t a H) : Odd (L1 t a H * L2 t a H) :=
  (L1_odd t a H hp.H1).mul (L2_odd t a H hp.H1)

theorem zeta_eq (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    zeta w t a H r m = dd w t a H r m / ((L1 t a H * L2 t a H : ℤ) : ℚ) := by
  have h := bA_ge hp hr m
  have hz : (2 : ℚ) ^ ((bA w t a r m : ℤ) - (H : ℤ)) = (Tn w t a H r m : ℚ) := by
    rw [← Nat.cast_sub (by omega : H ≤ bA w t a r m), zpow_natCast]
    unfold Tn; push_cast; rfl
  unfold zeta dd
  rw [labelX_eq, labelY_eq, convL_eq hp.H1, blockTotal_eq hp, hz, div_div, mul_comm]
  rfl

theorem PQ_int (d : ℤ) (hsrc : ∀ i, IsInt ((d : ℚ) * source w t a i)) (i : ℕ) :
    IsInt ((d : ℚ) * P w t a H i) ∧ IsInt ((d : ℚ) * Q w t a H i) := by
  unfold P Q
  split_ifs
  · exact ⟨hsrc _, hsrc _⟩
  · exact ⟨hsrc _, hsrc _⟩

theorem Ldvd (hp : Hyp w t a H) (d : ℤ) (hsrc : ∀ i, IsInt ((d : ℚ) * source w t a i)) (i : ℕ) :
    ∃ u : ℤ, (d : ℚ) * (P w t a H i - Q w t a H i) = ((L1 t a H * L2 t a H : ℤ) : ℚ) * u := by
  obtain ⟨⟨p', hp'⟩, ⟨q', hq'⟩⟩ := PQ_int (H := H) d hsrc i
  obtain ⟨I1, hI1⟩ := SU1 hp i
  obtain ⟨I2, hI2⟩ := SU2 hp i
  have e1 : ((2 : ℚ) ^ a - 3 ^ t) * ((p' : ℚ) + 2 ^ H * q') = (2 ^ H + 1) * ((d : ℚ) * I1) := by
    rw [← hp', ← hq']; linear_combination (d : ℚ) * hI1
  have e1' : ((2 : ℤ) ^ a - 3 ^ t) * (p' + 2 ^ H * q') = (2 ^ H + 1) * (d * I1) := by
    exact_mod_cast e1
  have e2 : ((2 : ℚ) ^ a + 3 ^ t) * ((p' : ℚ) - 2 ^ H * q') = (2 ^ H - 1) * ((d : ℚ) * (-I2)) := by
    rw [← hp', ← hq']; linear_combination (d : ℚ) * hI2
  have e2' : ((2 : ℤ) ^ a + 3 ^ t) * (p' - 2 ^ H * q') = (2 ^ H - 1) * (d * (-I2)) := by
    exact_mod_cast e2
  have d1 : L1 t a H ∣ p' + 2 ^ H * q' :=
    dvd_of_mul_eq (by positivity) e1'
  have d2 : L2 t a H ∣ p' - 2 ^ H * q' :=
    dvd_of_mul_eq (two_pow_pos_sub hp.H1).ne' e2'
  have l1 : L1 t a H ∣ 2 ^ H + 1 := ⟨gz t a H, by rw [eq_L1 t a H]; ring⟩
  have l2 : L2 t a H ∣ 2 ^ H - 1 := ⟨pz t a H, by rw [eq_L2 t a H]; ring⟩
  have f1 : L1 t a H ∣ p' - q' := by
    have : p' - q' = (p' + 2 ^ H * q') - (2 ^ H + 1) * q' := by ring
    rw [this]; exact dvd_sub d1 (dvd_mul_of_dvd_left l1 _)
  have f2 : L2 t a H ∣ p' - q' := by
    have : p' - q' = (p' - 2 ^ H * q') + (2 ^ H - 1) * q' := by ring
    rw [this]; exact dvd_add d2 (dvd_mul_of_dvd_left l2 _)
  obtain ⟨u, hu⟩ := (coprime_L hp.H1 t a).mul_dvd f1 f2
  refine ⟨u, ?_⟩
  have : (d : ℚ) * (P w t a H i - Q w t a H i) = (p' : ℚ) - q' := by rw [← hp', ← hq']; ring
  rw [this]
  exact_mod_cast hu

theorem claimA (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (d : ℤ)
    (hsrc : ∀ i, IsInt ((d : ℚ) * source w t a i)) (m : ℕ) :
    IsInt ((d : ℚ) * zeta w t a H r m) := by
  obtain ⟨u, hu⟩ := Ldvd hp d hsrc (r m + 1)
  have hX := PQ_int (H := H) d hsrc (r (m + 1) + 1)
  obtain ⟨⟨x', hx'⟩, ⟨y', hy'⟩⟩ := hX
  have hD1 := D1 hp hr m
  have hdm := dd_mul (w := w) (t := t) (a := a) (H := H) (r := r) m
  unfold Xs Ys at hD1 hdm
  have c2 : DD ((d : ℚ) * dd w t a H r m) ((2 : ℤ) ^ (bA w t a r m - H)) := by
    refine ⟨((L1 t a H * L2 t a H : ℤ)) * u, ?_⟩
    have : ((2 : ℤ) ^ (bA w t a r m - H) : ℤ) = (Tn w t a H r m : ℤ) := by unfold Tn; push_cast; rfl
    rw [this]
    push_cast at hu ⊢
    have : (d : ℚ) * dd w t a H r m * (Tn w t a H r m : ℚ) =
        (d : ℚ) * ((Tn w t a H r m : ℚ) * dd w t a H r m) := by ring
    rw [this, hdm]
    exact hu
  have c3 : DD ((d : ℚ) * dd w t a H r m) ((3 : ℤ) ^ (bn r m)) := by
    refine ⟨(2 ^ H) ^ 2 * y' - x', ?_⟩
    push_cast
    rw [← hx', ← hy']
    linear_combination (-(d : ℚ)) * hD1
  have hz := dd_coprime c2 c3 (isCoprime_two_pow_three_pow _ _)
  obtain ⟨z', hz'⟩ := hz
  have hT : (Tn w t a H r m : ℚ) * (d * dd w t a H r m) = ((L1 t a H * L2 t a H : ℤ) : ℚ) * u := by
    have : (Tn w t a H r m : ℚ) * (d * dd w t a H r m) =
        (d : ℚ) * ((Tn w t a H r m : ℚ) * dd w t a H r m) := by ring
    rw [this, hdm]; exact hu
  rw [hz'] at hT
  have hT' : ((2 : ℤ) ^ (bA w t a r m - H)) * z' = (L1 t a H * L2 t a H) * u := by
    have : (((2 : ℤ) ^ (bA w t a r m - H) : ℤ) : ℚ) = (Tn w t a H r m : ℚ) := by
      unfold Tn; push_cast; rfl
    rw [← this] at hT
    exact_mod_cast hT
  have hdvd : (L1 t a H * L2 t a H) ∣ z' := by
    have h1 : (L1 t a H * L2 t a H) ∣ (2 : ℤ) ^ (bA w t a r m - H) * z' := ⟨u, hT'⟩
    exact ((isCoprime_two_pow_odd (Lz_odd hp) _).symm).dvd_of_dvd_mul_left h1
  obtain ⟨v, hv⟩ := hdvd
  refine ⟨v, ?_⟩
  rw [zeta_eq hp hr, ← mul_div_assoc, hz', hv]
  have : ((L1 t a H * L2 t a H : ℤ) : ℚ) ≠ 0 := by exact_mod_cast (Lz_pos hp).ne'
  push_cast at this ⊢
  exact mul_div_cancel_left₀ _ this

end



section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

/-! ### The recurrence for zeta and the backward direction -/

theorem convG_ne_zero (hp : Hyp w t a H) : ((convG t a H : ℕ) : ℚ) ≠ 0 := by
  have h := convG_cast t a H
  have : (0 : ℤ) < gz t a H * pz t a H := mul_pos (gz_pos t a H) (pz_pos hp.H1 t a)
  rw [← h] at this
  exact_mod_cast this.ne'

theorem B2m1 (hp : Hyp w t a H) :
    ((2 : ℚ) ^ H) ^ 2 - 1 = (convG t a H : ℚ) * ((L1 t a H * L2 t a H : ℤ) : ℚ) := by
  rw [← convL_eq hp.H1]
  unfold convL
  have := convG_ne_zero hp
  field_simp

theorem zeta_add_k (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    zeta w t a H r (m + numReversals w t a) = zeta w t a H r m := by
  rw [zeta_eq hp hr, zeta_eq hp hr, dd_add_k hp hr]

theorem zeta_rec (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    (2 : ℚ) ^ (bA w t a r (m + 1) + bA w t a r (m + 2)) * zeta w t a H r (m + 2) =
      3 ^ (bn r m + bn r (m + 1)) * zeta w t a H r m +
        (convG t a H : ℚ) * (bR w r (m + 1) : ℚ) := by
  have h := D4 hp hr m
  rw [B2m1 hp] at h
  have hL : ((L1 t a H * L2 t a H : ℤ) : ℚ) ≠ 0 := by exact_mod_cast (Lz_pos hp).ne'
  have e1 := zeta_eq hp hr (m + 2)
  have e2 := zeta_eq hp hr m
  rw [eq_div_iff hL] at e1 e2
  apply mul_right_cancel₀ hL
  rw [← e1] at h
  rw [← e2] at h
  linear_combination h

theorem zeta_dd (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    ∃ c : ℤ, Odd c ∧ DD (zeta w t a H r m) c := by
  refine ⟨(delta t a : ℤ) * 3 ^ (bn r m) * (L1 t a H * L2 t a H), ?_, ?_⟩
  · exact (((by exact_mod_cast delta_odd hp : Odd (delta t a : ℤ))).mul (Odd.pow (by decide))).mul
      (Lz_odd hp)
  · have hPd : ∀ i, DD (P w t a H i) (delta t a) := by
      intro i; unfold P; split_ifs
      · exact source_dd hp i
      · exact source_dd hp _
    have hQd : ∀ i, DD (Q w t a H i) (delta t a) := by
      intro i; unfold Q; split_ifs
      · exact source_dd hp _
      · exact source_dd hp i
    have hD1 := D1 hp hr m
    unfold Xs Ys at hD1
    obtain ⟨x', hx'⟩ := hPd (r (m + 1) + 1)
    obtain ⟨y', hy'⟩ := hQd (r (m + 1) + 1)
    refine ⟨(2 ^ H) ^ 2 * y' - x', ?_⟩
    have hL1 : (L1 t a H : ℚ) ≠ 0 := by exact_mod_cast (L1_pos t a H).ne'
    have hL2 : (L2 t a H : ℚ) ≠ 0 := by exact_mod_cast (L2_pos hp.H1 t a).ne'
    rw [zeta_eq hp hr]
    push_cast at hx' hy' ⊢
    field_simp
    linear_combination (-(delta t a : ℚ)) * hD1 + ((2 : ℚ) ^ H) ^ 2 * hy' - hx'

theorem step_two (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (d : ℤ) (m : ℕ)
    (h : IsInt ((d : ℚ) * zeta w t a H r m)) : IsInt ((d : ℚ) * zeta w t a H r (m + 2)) := by
  obtain ⟨c, hc, hdd⟩ := zeta_dd hp hr (m + 2)
  have h1 : DD ((d : ℚ) * zeta w t a H r (m + 2)) c := dd_mul_int hdd d
  have h2 : DD ((d : ℚ) * zeta w t a H r (m + 2)) ((2 : ℤ) ^ (bA w t a r (m + 1) + bA w t a r (m + 2))) := by
    obtain ⟨z, hz⟩ := h
    refine ⟨3 ^ (bn r m + bn r (m + 1)) * z + (convG t a H : ℤ) * (d * bR w r (m + 1)), ?_⟩
    have := zeta_rec hp hr m
    push_cast
    rw [← hz]
    linear_combination (d : ℚ) * this
  exact isInt_of_dd_two_odd hc _ h2 h1

theorem claimB_all (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (d : ℤ) (m0 : ℕ)
    (h : IsInt ((d : ℚ) * zeta w t a H r m0)) (m : ℕ) : IsInt ((d : ℚ) * zeta w t a H r m) := by
  have key : ∀ j, IsInt ((d : ℚ) * zeta w t a H r (m0 + 2 * j)) := by
    intro j
    induction j with
    | zero => simpa using h
    | succ j ih => rw [show m0 + 2 * (j + 1) = (m0 + 2 * j) + 2 by ring]; exact step_two hp hr d _ ih
  have hper : ∀ s, zeta w t a H r (m + numReversals w t a * s) = zeta w t a H r m := by
    intro s
    induction s with
    | zero => simp
    | succ s ih => rw [Nat.mul_succ, ← add_assoc, zeta_add_k hp hr, ih]
  obtain ⟨q, hq⟩ := numReversals_odd hp
  have := key (m + q * (m0 + m))
  rw [show m0 + 2 * (m + q * (m0 + m)) = m + numReversals w t a * (m0 + m) by rw [hq]; ring, hper] at this
  exact this

end



/-! ### The automatic inverse congruence -/

theorem G_dvd_sum (G B : ℤ) (k t a : ℕ) (hk : Odd k) (θ nn : ℕ → ℕ) (τ κ : ℕ → ℤ)
    (R1 : ∀ j, (θ j : ℤ) * τ (j + 1) ≡ 3 ^ nn j * κ j [ZMOD G])
    (R2 : ∀ j, (θ j : ℤ) * κ (j + 1) = 3 ^ nn j * τ j)
    (pτ : τ k = τ 0)
    (hΘ : (∏ l ∈ Finset.range k, (θ l : ℤ)) * B ^ k = 2 ^ a)
    (hN : ∑ l ∈ Finset.range k, nn l = t)
    (hG : G ∣ 2 ^ a + 3 ^ t * B ^ k) (hc : IsCoprime G (B ^ k * 3 ^ t)) :
    G ∣ τ 0 + κ 0 := by
  have inv : ∀ s, (∏ l ∈ Finset.range s, (θ l : ℤ)) * τ s ≡
        3 ^ (∑ l ∈ Finset.range s, nn l) * (if Even s then τ 0 else κ 0) [ZMOD G] ∧
      (∏ l ∈ Finset.range s, (θ l : ℤ)) * κ s ≡
        3 ^ (∑ l ∈ Finset.range s, nn l) * (if Even s then κ 0 else τ 0) [ZMOD G] := by
    intro s
    induction s with
    | zero => simp [Int.ModEq.refl]
    | succ s ih =>
      obtain ⟨i1, i2⟩ := ih
      rw [Finset.prod_range_succ, Finset.sum_range_succ, pow_add]
      have e1 : (∏ l ∈ Finset.range s, (θ l : ℤ)) * θ s * τ (s + 1) =
          (∏ l ∈ Finset.range s, (θ l : ℤ)) * (θ s * τ (s + 1)) := by ring
      have e2 : (∏ l ∈ Finset.range s, (θ l : ℤ)) * θ s * κ (s + 1) =
          (∏ l ∈ Finset.range s, (θ l : ℤ)) * (θ s * κ (s + 1)) := by ring
      have a1 : (∏ l ∈ Finset.range s, (θ l : ℤ)) * (θ s * τ (s + 1)) ≡
          (∏ l ∈ Finset.range s, (θ l : ℤ)) * (3 ^ nn s * κ s) [ZMOD G] := (R1 s).mul_left _
      have a2 : (∏ l ∈ Finset.range s, (θ l : ℤ)) * (3 ^ nn s * κ s) =
          3 ^ nn s * ((∏ l ∈ Finset.range s, (θ l : ℤ)) * κ s) := by ring
      have b1 : (∏ l ∈ Finset.range s, (θ l : ℤ)) * (θ s * κ (s + 1)) =
          3 ^ nn s * ((∏ l ∈ Finset.range s, (θ l : ℤ)) * τ s) := by rw [R2 s]; ring
      have c1 : 3 ^ nn s * ((∏ l ∈ Finset.range s, (θ l : ℤ)) * κ s) ≡
          3 ^ nn s * (3 ^ (∑ l ∈ Finset.range s, nn l) * (if Even s then κ 0 else τ 0)) [ZMOD G] :=
        i2.mul_left _
      have c2 : 3 ^ nn s * ((∏ l ∈ Finset.range s, (θ l : ℤ)) * τ s) ≡
          3 ^ nn s * (3 ^ (∑ l ∈ Finset.range s, nn l) * (if Even s then τ 0 else κ 0)) [ZMOD G] :=
        i1.mul_left _
      by_cases he : Even s
      · have hn : ¬ Even (s + 1) := by simpa [Nat.even_add_one] using he
        simp only [he, hn, ite_true, ite_false] at c1 c2 ⊢
        constructor
        · calc (∏ l ∈ Finset.range s, (θ l : ℤ)) * θ s * τ (s + 1)
              = (∏ l ∈ Finset.range s, (θ l : ℤ)) * (θ s * τ (s + 1)) := e1
            _ ≡ (∏ l ∈ Finset.range s, (θ l : ℤ)) * (3 ^ nn s * κ s) [ZMOD G] := a1
            _ = 3 ^ nn s * ((∏ l ∈ Finset.range s, (θ l : ℤ)) * κ s) := a2
            _ ≡ _ [ZMOD G] := c1
            _ = _ := by ring
        · calc (∏ l ∈ Finset.range s, (θ l : ℤ)) * θ s * κ (s + 1)
              = (∏ l ∈ Finset.range s, (θ l : ℤ)) * (θ s * κ (s + 1)) := e2
            _ = 3 ^ nn s * ((∏ l ∈ Finset.range s, (θ l : ℤ)) * τ s) := b1
            _ ≡ _ [ZMOD G] := c2
            _ = _ := by ring
      · have hn : Even (s + 1) := by simpa [Nat.even_add_one] using he
        simp only [he, hn, ite_true, ite_false] at c1 c2 ⊢
        constructor
        · calc (∏ l ∈ Finset.range s, (θ l : ℤ)) * θ s * τ (s + 1)
              = (∏ l ∈ Finset.range s, (θ l : ℤ)) * (θ s * τ (s + 1)) := e1
            _ ≡ (∏ l ∈ Finset.range s, (θ l : ℤ)) * (3 ^ nn s * κ s) [ZMOD G] := a1
            _ = 3 ^ nn s * ((∏ l ∈ Finset.range s, (θ l : ℤ)) * κ s) := a2
            _ ≡ _ [ZMOD G] := c1
            _ = _ := by ring
        · calc (∏ l ∈ Finset.range s, (θ l : ℤ)) * θ s * κ (s + 1)
              = (∏ l ∈ Finset.range s, (θ l : ℤ)) * (θ s * κ (s + 1)) := e2
            _ = 3 ^ nn s * ((∏ l ∈ Finset.range s, (θ l : ℤ)) * τ s) := b1
            _ ≡ _ [ZMOD G] := c2
            _ = _ := by ring
  have hke : ¬ Even k := Nat.not_even_iff_odd.mpr hk
  have h1 := (inv k).1
  simp only [hke, ite_false, hN, pτ] at h1
  have h2 : G ∣ 3 ^ t * κ 0 - (∏ l ∈ Finset.range k, (θ l : ℤ)) * τ 0 := Int.modEq_iff_dvd.mp h1
  have h3 : G ∣ B ^ k * (3 ^ t * κ 0 - (∏ l ∈ Finset.range k, (θ l : ℤ)) * τ 0) :=
    dvd_mul_of_dvd_right h2 _
  have h4 : G ∣ (2 ^ a + 3 ^ t * B ^ k) * τ 0 := dvd_mul_of_dvd_left hG _
  have h5 : G ∣ (B ^ k * 3 ^ t) * (τ 0 + κ 0) := by
    have : (B ^ k * 3 ^ t) * (τ 0 + κ 0) = B ^ k * (3 ^ t * κ 0 -
        (∏ l ∈ Finset.range k, (θ l : ℤ)) * τ 0) + (2 ^ a + 3 ^ t * B ^ k) * τ 0 := by
      rw [← hΘ]; ring
    rw [this]; exact dvd_add h3 h4
  exact hc.dvd_of_dvd_mul_left h5




section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

theorem pow_bA_int (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    (2 : ℤ) ^ (bA w t a r m) = 2 ^ H * (Tn w t a H r m : ℤ) := by
  have := bA_ge hp hr m
  unfold Tn
  push_cast
  rw [← pow_add]; congr 1; omega

theorem sum_bA_shift (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) :
    ∑ l ∈ Finset.range (numReversals w t a), bA w t a r (l + 1) = a := by
  have := sum_bA_k hp hr 1
  exact (Finset.sum_congr rfl fun l _ => by rw [add_comm]).trans this

theorem sum_bn_shift (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) :
    ∑ l ∈ Finset.range (numReversals w t a), bn r (l + 1) = t := by
  have := sum_bn_k hp hr 1
  exact (Finset.sum_congr rfl fun l _ => by rw [add_comm]).trans this

theorem prod_Tn (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) :
    (∏ l ∈ Finset.range (numReversals w t a), (Tn w t a H r (l + 1) : ℤ)) *
      ((2 : ℤ) ^ H) ^ numReversals w t a = 2 ^ a := by
  have hs := sum_bA_shift hp hr
  have h2 : ∑ l ∈ Finset.range (numReversals w t a), (bA w t a r (l + 1) - H) +
      numReversals w t a * H = a := by
    refine Eq.trans ?_ hs
    have : ∑ l ∈ Finset.range (numReversals w t a), bA w t a r (l + 1) =
        ∑ l ∈ Finset.range (numReversals w t a), ((bA w t a r (l + 1) - H) + H) :=
      Finset.sum_congr rfl fun l _ => by have := bA_ge hp hr (l + 1); omega
    rw [this, Finset.sum_add_distrib]
    simp
  unfold Tn
  push_cast
  rw [Finset.prod_pow_eq_pow_sum, ← pow_mul, ← pow_add, mul_comm H, h2]

theorem claimB (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (d : ℤ) (m0 : ℕ)
    (h : IsInt ((d : ℚ) * zeta w t a H r m0)) (i : ℕ) : IsInt ((d : ℚ) * source w t a i) := by
  choose z hz using fun m => claimB_all hp hr d m0 h m
  set k := numReversals w t a with hk
  have hkodd : Odd k := numReversals_odd hp
  have zper : ∀ m, z (m + k) = z m := by
    intro m
    have h1 := hz (m + k)
    rw [zeta_add_k hp hr, hz m] at h1
    exact_mod_cast h1.symm
  have zrec : ∀ j, (2 : ℤ) ^ (bA w t a r (j + 1) + bA w t a r (j + 2)) * z (j + 2) =
      3 ^ (bn r j + bn r (j + 1)) * z j + (convG t a H : ℤ) * (d * bR w r (j + 1)) := by
    intro j
    have h1 := zeta_rec hp hr j
    have h2 : (2 : ℚ) ^ (bA w t a r (j + 1) + bA w t a r (j + 2)) * (z (j + 2) : ℚ) =
        3 ^ (bn r j + bn r (j + 1)) * (z j : ℚ) + (convG t a H : ℚ) * ((d : ℚ) * bR w r (j + 1)) := by
      rw [← hz, ← hz]; linear_combination (d : ℚ) * h1
    exact_mod_cast h2
  have hB1 : (1 : ℤ) ≡ ((2 : ℤ) ^ H) ^ 2 [ZMOD (gz t a H * pz t a H)] :=
    Int.modEq_iff_dvd.mpr (G_dvd_B2 t a H)
  have hG := G_dvd_sum (gz t a H * pz t a H) ((2 : ℤ) ^ H) k t a hkodd
    (fun j => Tn w t a H r (j + 1)) (fun j => bn r (j + 1))
    (fun j => (Tn w t a H r (j + 1) : ℤ) * z (j + 1)) (fun j => 3 ^ (bn r j) * z j)
    (by
      intro j
      have hzr := zrec j
      have e : (2 : ℤ) ^ (bA w t a r (j + 1) + bA w t a r (j + 2)) =
          ((2 : ℤ) ^ H) ^ 2 * ((Tn w t a H r (j + 1) : ℤ) * (Tn w t a H r (j + 2) : ℤ)) := by
        rw [pow_add, pow_bA_int hp hr, pow_bA_int hp hr]; ring
      rw [e, convG_cast] at hzr
      show (Tn w t a H r (j + 1) : ℤ) * ((Tn w t a H r (j + 1 + 1) : ℤ) * z (j + 1 + 1)) ≡
        3 ^ (bn r (j + 1)) * (3 ^ (bn r j) * z j) [ZMOD (gz t a H * pz t a H)]
      calc (Tn w t a H r (j + 1) : ℤ) * ((Tn w t a H r (j + 1 + 1) : ℤ) * z (j + 1 + 1))
          = 1 * ((Tn w t a H r (j + 1) : ℤ) * ((Tn w t a H r (j + 1 + 1) : ℤ) * z (j + 1 + 1))) := by ring
        _ ≡ ((2 : ℤ) ^ H) ^ 2 * ((Tn w t a H r (j + 1) : ℤ) *
            ((Tn w t a H r (j + 1 + 1) : ℤ) * z (j + 1 + 1))) [ZMOD (gz t a H * pz t a H)] :=
          hB1.mul_right _
        _ = 3 ^ (bn r (j + 1)) * (3 ^ (bn r j) * z j) +
            (gz t a H * pz t a H) * (d * bR w r (j + 1)) := by
          linear_combination hzr
        _ ≡ 3 ^ (bn r (j + 1)) * (3 ^ (bn r j) * z j) [ZMOD (gz t a H * pz t a H)] :=
          Int.modEq_iff_dvd.mpr ⟨-(d * bR w r (j + 1)), by ring⟩)
    (by intro j; show _ * (3 ^ bn r (j + 1) * z (j + 1)) = _; ring)
    (by
      show (Tn w t a H r (k + 1) : ℤ) * z (k + 1) = (Tn w t a H r (0 + 1) : ℤ) * z (0 + 1)
      have h1 : Tn w t a H r (1 + k) = Tn w t a H r 1 := by
        unfold Tn; rw [bA_add_k hp hr]
      rw [add_comm k 1, h1, zper 1])
    (prod_Tn hp hr)
    (sum_bn_shift hp hr)
    (G_dvd_k hkodd hp.H1 t a)
    (coprime_G_pow hp.t_pos hp.H1 a k)
  obtain ⟨c, hc⟩ := hG
  have hdd : ∀ m, (d : ℚ) * dd w t a H r m = (z m : ℚ) * ((L1 t a H * L2 t a H : ℤ) : ℚ) := by
    intro m
    have h1 := hz m
    have hL : ((L1 t a H * L2 t a H : ℤ) : ℚ) ≠ 0 := by exact_mod_cast (Lz_pos hp).ne'
    rw [zeta_eq hp hr, mul_div_assoc', div_eq_iff hL] at h1
    exact h1
  have hD3 := D3 hp hr 0
  have hL : ((L1 t a H * L2 t a H : ℤ) : ℚ) ≠ 0 := by exact_mod_cast (Lz_pos hp).ne'
  have hY : IsInt ((d : ℚ) * Q w t a H (r 1 + 1)) := by
    refine ⟨c, ?_⟩
    have hc' : (Tn w t a H r 1 : ℚ) * (z 1 : ℚ) + 3 ^ (bn r 0) * (z 0 : ℚ) =
        (convG t a H : ℚ) * c := by
      have h1 := congrArg (fun x : ℤ => (x : ℚ)) hc
      have h2 : ((convG t a H : ℕ) : ℚ) = ((gz t a H * pz t a H : ℤ) : ℚ) := by
        exact_mod_cast convG_cast t a H
      simp only [zero_add] at h1
      rw [h2]
      push_cast at h1 ⊢
      exact h1
    rw [B2m1 hp] at hD3
    unfold Ys at hD3
    simp only [zero_add] at hD3
    apply mul_left_cancel₀ (mul_ne_zero (convG_ne_zero hp) hL)
    have e1 := hdd 0
    have e2 := hdd 1
    linear_combination (d : ℚ) * hD3 + (3 : ℚ) ^ (bn r 0) * e1 + (Tn w t a H r 1 : ℚ) * e2 +
      ((L1 t a H * L2 t a H : ℤ) : ℚ) * hc'
  unfold Q at hY
  split_ifs at hY
  · exact prop_all hp d _ hY i
  · exact prop_all hp d _ hY i

end



/-! ### Denominators and the assembly -/

theorem den_dvd_iff (q : ℚ) (c : ℤ) : (q.den : ℤ) ∣ c ↔ IsInt (c * q) := by
  constructor
  · rintro ⟨u, rfl⟩
    refine ⟨q.num * u, ?_⟩
    have := Rat.mul_den_eq_num q
    push_cast
    linear_combination (u : ℚ) * this
  · rintro ⟨z, hz⟩
    have h1 : (q.num : ℚ) * c = z * q.den := by
      have e := Rat.mul_den_eq_num q
      have : (c : ℚ) * q = z := hz
      rw [← e]
      linear_combination (q.den : ℚ) * this
    have h2 : q.num * c = z * q.den := by exact_mod_cast h1
    have h3 : IsCoprime (q.den : ℤ) q.num := by
      rw [Int.isCoprime_iff_gcd_eq_one]
      have := q.reduced
      rw [Int.gcd_comm]
      simpa [Int.gcd] using this
    exact h3.dvd_of_dvd_mul_left ⟨z, by linarith⟩

theorem den_eq_of_iff {q q' : ℚ} (h : ∀ c : ℤ, IsInt (c * q) ↔ IsInt (c * q')) : q.den = q'.den := by
  have key : ∀ c : ℤ, (q.den : ℤ) ∣ c ↔ (q'.den : ℤ) ∣ c := fun c =>
    (den_dvd_iff q c).trans ((h c).trans (den_dvd_iff q' c).symm)
  apply Nat.dvd_antisymm
  · exact Int.natCast_dvd_natCast.mp ((key _).mpr dvd_rfl)
  · exact Int.natCast_dvd_natCast.mp ((key _).mp dvd_rfl)

section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

theorem int_equiv (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (c : ℤ) (i m : ℕ) :
    IsInt ((c : ℚ) * source w t a i) ↔ IsInt ((c : ℚ) * zeta w t a H r m) := by
  constructor
  · intro h
    exact claimA hp hr c (prop_all hp c i h) m
  · intro h
    exact claimB hp hr c m h i

theorem zpow_Tn (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    (2 : ℚ) ^ (blockTotal w t a r m - (H : ℤ)) = (Tn w t a H r m : ℚ) := by
  have h := bA_ge hp hr m
  rw [blockTotal_eq hp, ← Nat.cast_sub (by omega : H ≤ bA w t a r m), zpow_natCast]
  unfold Tn; push_cast; rfl

end



section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

theorem bR_odd (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) : Odd (bR w r m) := by
  obtain ⟨n', hn'⟩ : ∃ n', bn r m = n' + 1 := ⟨bn r m - 1, by have := bn_pos hr m; omega⟩
  unfold bR; rw [hn']
  exact rhoF_odd (letter w) _ n' (fun i => letter_pos hp i)

theorem bR_not_three (hr : IsReversalEnumeration w t a r) (m : ℕ) : ¬ 3 ∣ bR w r m := by
  obtain ⟨n', hn'⟩ : ∃ n', bn r m = n' + 1 := ⟨bn r m - 1, by have := bn_pos hr m; omega⟩
  unfold bR; rw [hn']
  exact rhoF_not_dvd_three _ _ _

theorem zeta_int_props (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (z : ℕ → ℤ)
    (hz : ∀ m, zeta w t a H r m = z m) (j : ℕ) :
    Odd (z j) ∧ ¬ (3 : ℤ) ∣ z (j + 2) := by
  have h1 := zeta_rec hp hr j
  rw [hz, hz] at h1
  have h2 : (2 : ℤ) ^ (bA w t a r (j + 1) + bA w t a r (j + 2)) * z (j + 2) =
      3 ^ (bn r j + bn r (j + 1)) * z j + (convG t a H : ℤ) * (bR w r (j + 1) : ℤ) := by
    exact_mod_cast h1
  have hGodd : Odd (convG t a H : ℤ) := by rw [convG_cast]; exact G_odd hp.H1 t a
  have hRodd : Odd (bR w r (j + 1) : ℤ) := by exact_mod_cast bR_odd hp hr (j + 1)
  have hbA : 1 ≤ bA w t a r (j + 1) + bA w t a r (j + 2) := by
    have := bA_ge hp hr (j + 1); have := hp.H1; omega
  have hbn : 1 ≤ bn r j + bn r (j + 1) := by have := bn_pos hr j; omega
  constructor
  · by_contra hodd
    have hev : Even (z j) := by simpa using hodd
    have e1 : Even ((2 : ℤ) ^ (bA w t a r (j + 1) + bA w t a r (j + 2)) * z (j + 2)) :=
      ((Int.even_pow.mpr ⟨even_two, by omega⟩).mul_right _)
    rw [h2] at e1
    have e2 : Even (3 ^ (bn r j + bn r (j + 1)) * z j) := hev.mul_left _
    have e3 : Even ((convG t a H : ℤ) * (bR w r (j + 1) : ℤ)) := by
      rcases Int.even_add.mp e1 with h
      exact h.mp e2
    exact (Int.not_even_iff_odd.mpr (hGodd.mul hRodd)) e3
  · intro h3
    have e1 : (3 : ℤ) ∣ (2 : ℤ) ^ (bA w t a r (j + 1) + bA w t a r (j + 2)) * z (j + 2) :=
      dvd_mul_of_dvd_right h3 _
    rw [h2] at e1
    have e2 : (3 : ℤ) ∣ 3 ^ (bn r j + bn r (j + 1)) * z j :=
      dvd_mul_of_dvd_left (dvd_pow_self 3 (by omega)) _
    have e3 : (3 : ℤ) ∣ (convG t a H : ℤ) * (bR w r (j + 1) : ℤ) := (dvd_add_right e2).mp e1
    rcases Int.prime_three.dvd_or_dvd e3 with h | h
    · rw [convG_cast] at h
      rcases Int.prime_three.dvd_or_dvd h with h | h
      · exact three_not_dvd_gz hp.t_pos a H h
      · exact three_not_dvd_pz hp.t_pos a H h
    · exact bR_not_three hr (j + 1) (by exact_mod_cast h)

theorem source_mul_delta (hp : Hyp w t a H) (i : ℕ) :
    source w t a i * (delta t a : ℚ) = (rhoF (letter w) i (2 * t) : ℚ) := by
  rw [source_eq hp, delta_cast hp]
  have := (delta_pos hp).ne'
  field_simp

end

theorem claim : statement := by
  intro w t a H hlen hsum hpos hlt hH1 habs
  have hp : Hyp w t a H := ⟨hlen, hsum, hpos, hlt, hH1, habs⟩
  refine ⟨numReversals_odd hp, ?_⟩
  intro r hr
  have hLq : ((L1 t a H * L2 t a H : ℤ) : ℚ) ≠ 0 := by exact_mod_cast (Lz_pos hp).ne'
  have hg : ∀ (d : ℤ) (i m : ℕ),
      ((d : ℚ) * source w t a i).den = ((d : ℚ) * zeta w t a H r m).den := by
    intro d i m
    apply den_eq_of_iff
    intro c
    have e1 : (c : ℚ) * ((d : ℚ) * source w t a i) = ((c * d : ℤ) : ℚ) * source w t a i := by
      push_cast; ring
    have e2 : (c : ℚ) * ((d : ℚ) * zeta w t a H r m) = ((c * d : ℤ) : ℚ) * zeta w t a H r m := by
      push_cast; ring
    rw [e1, e2]
    exact int_equiv hp hr (c * d) i m
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, hg⟩
  · intro i
    rw [zeta_eq hp hr]
    exact div_pos (dd_pos hp hr i) (by exact_mod_cast Lz_pos hp)
  · intro i hi
    obtain ⟨j, rfl⟩ : ∃ j, i = j + 1 := ⟨i - 1, by omega⟩
    have h := zeta_rec hp hr j
    simp only [Nat.add_sub_cancel, blockTotal_eq hp, blockLen_eq, blockNum_eq]
    rw [← Int.natCast_add, zpow_natCast]
    exact h
  · intro i hi
    obtain ⟨j, rfl⟩ : ∃ j, i = j + 1 := ⟨i - 1, by omega⟩
    have hD3 := D3 hp hr j
    rw [B2m1 hp] at hD3
    have e1 := zeta_eq hp hr j
    have e2 := zeta_eq hp hr (j + 1)
    rw [eq_div_iff hLq] at e1 e2
    simp only [Nat.add_sub_cancel, blockLen_eq, labelY_eq]
    rw [zpow_Tn hp hr, eq_div_iff (convG_ne_zero hp)]
    apply mul_left_cancel₀ hLq
    unfold Ys at hD3
    linear_combination hD3 - (3 : ℚ) ^ (bn r j) * e1 - (Tn w t a H r (j + 1) : ℚ) * e2
  · intro i m
    have := hg 1 i m
    simpa using this
  · constructor
    · rintro ⟨m, z, hz⟩
      have h1 : IsInt (((1 : ℤ) : ℚ) * zeta w t a H r m) := ⟨z, by simpa using hz⟩
      intro i
      obtain ⟨n, hn⟩ := (int_equiv hp hr 1 i m).mpr h1
      simp only [Int.cast_one, one_mul] at hn
      refine ⟨n, ?_, ?_, hn⟩
      · have := source_pos hp i
        rw [hn] at this
        exact_mod_cast this
      · have h2 := source_mul_delta hp i
        rw [hn] at h2
        have h3 : n * (delta t a : ℤ) = (rhoF (letter w) i (2 * t) : ℤ) := by exact_mod_cast h2
        have h4 : Odd (rhoF (letter w) i (2 * t)) := by
          obtain ⟨n', hn'⟩ : ∃ n', 2 * t = n' + 1 := ⟨2 * t - 1, by have := hp.t_pos; omega⟩
          rw [hn']; exact rhoF_odd (letter w) i n' (fun i => letter_pos hp i)
        have h5 : Odd (n * (delta t a : ℤ)) := by rw [h3]; exact_mod_cast h4
        exact (Int.odd_mul.mp h5).1
    · intro h
      obtain ⟨n, -, -, hn⟩ := h 0
      have h1 : IsInt (((1 : ℤ) : ℚ) * source w t a 0) := ⟨n, by simpa using hn⟩
      obtain ⟨z, hz⟩ := (int_equiv hp hr 1 0 0).mp h1
      exact ⟨0, z, by simpa using hz⟩
  · rintro ⟨m0, z0, h0⟩
    have hall : ∀ m, ∃ z : ℤ, zeta w t a H r m = z := by
      intro m
      have h1 : IsInt (((1 : ℤ) : ℚ) * zeta w t a H r m0) := ⟨z0, by simpa using h0⟩
      have h2 := claimB_all hp hr 1 m0 h1 m
      obtain ⟨z, hz⟩ := h2
      exact ⟨z, by simpa using hz⟩
    choose z hz using hall
    intro m
    refine ⟨z m, hz m, ?_, ?_, ?_⟩
    · have := dd_pos hp hr m
      have h2 : 0 < zeta w t a H r m := by
        rw [zeta_eq hp hr]; exact div_pos this (by exact_mod_cast Lz_pos hp)
      rw [hz] at h2
      exact_mod_cast h2
    · exact (zeta_int_props hp hr z hz m).1
    · have hk := (numReversals_odd hp).pos
      have hper : zeta w t a H r (m + 2 * numReversals w t a) = zeta w t a H r m := by
        rw [two_mul, ← add_assoc, zeta_add_k hp hr, zeta_add_k hp hr]
      have hzz : z (m + 2 * numReversals w t a) = z m := by
        have := hper
        rw [hz, hz] at this
        exact_mod_cast this
      obtain ⟨j, hj⟩ : ∃ j, m + 2 * numReversals w t a = j + 2 := ⟨m + 2 * numReversals w t a - 2, by omega⟩
      rw [← hzz, hj]
      exact (zeta_int_props hp hr z hz j).2


end Collatz.L2051
