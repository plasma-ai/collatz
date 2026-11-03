/-
Collatz/G2Divergence/L786_LocalRowStorageRigidity/Proof.lean -- proof of claim L786.

Wiki claim: wiki/theory/g2_divergence/L786_local_row_storage_rigidity (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Locality: bits and carries of `x` and `T x` in a column window depend
  only on a bit window of `x` and its parity, so equal windows give equal
  column patterns (`cell_agree`, `colPattern_agree`, `full_agree`); a
  middle block of `x` can be spliced or pumped while keeping the
  patterns outside it (`splice_spec`, `pump_spec`, `emu_spec`).
* Cycle nonnegativity: a pumped closed walk between equal states run
  along a high orbit segment, compared through the almost-decrease law
  and the lower bound, has nonnegative weight (`CycNonneg`); the
  potential `pot` is the infimum of partial sums into a state, and the
  reduced weight `red` is nonnegative and telescopes back to the partial
  sum (`pot_le`, `red_nonneg`, `psum_eq_red`).
* Synchronizing windows: a run of six zero bits fixes the carries, so
  every window of length `Lwin Q R` with a zero-sync block reads a
  canonical pattern (`window_pattern`); bad windows have frequency
  `(63/64)^Q` (`bad_count`, `beta_eq`), and the window mean `mu`
  bounds every pattern frequency (`mu_ge_freq`).
* Vanishing: if every class mean of the reduced weight can be made
  small, the reduced weight is zero above the bottom columns
  (`vanish`).
* Quadratic round: long-odd families `fIn`/`fOut` of the four residue
  classes mod 4 compare a long all-one block with free blocks along
  exact orbit segments (`f7_gen`, `quad_fam`); the `i * b` part is
  then a coboundary (`quad_mu_small`, `b_red_zero`).
* Linear round: the energy splits into a shifted constant weight `aS`
  plus a finite top term (`ldec`, `lin_energy`); the top term is
  largest at a top configuration attained in each class (`kmax`,
  `kmax_attained`), and the true top markers force it on the families
  (`top_force`). `aS` again satisfies cycle nonnegativity (`lin_cyc`).
* Small class means: the repetend family uses that 2 is a primitive
  root mod `3^k` (`ord_two`, `period_sum`) to bound the all-one weight
  by the class-3 mean (`f6`, `lam_bound`); the long-odd families bound
  each class mean by the all-one weight (`lf7_inst`), so all class means
  are small (`lin_mu_small`).
* The claim: `red` of `aS` vanishes above the bottom columns, so the
  energy is bounded above by the two bottom columns, two potentials
  and the top term (`psum_upper`); the lower bound and the finitely many
  small `x` finish.
-/
import Collatz.G2Divergence.L786_LocalRowStorageRigidity.Statement
import Mathlib

namespace Collatz.L786

/-! Bits, carries and the shortcut map -/

theorem bit_nat (z n : ℕ) : bit z (n : ℤ) = decide (z / 2 ^ n % 2 = 1) := by
  simp [bit, Nat.testBit_eq_decide_div_mod_eq]

theorem bit_neg (z : ℕ) (j : ℤ) (hj : j < 0) : bit z j = false := by
  simp [bit, not_le.mpr hj]

theorem bit_toNat (z i : ℕ) : (bit z (i : ℤ)).toNat = z / 2 ^ i % 2 := by
  rw [bit_nat]
  rcases Nat.mod_two_eq_zero_or_one (z / 2 ^ i) with h | h <;> simp [h]

theorem bit_pred_toNat (z i : ℕ) :
    (bit z ((i : ℤ) - 1)).toNat = (2 * z) / 2 ^ i % 2 := by
  rcases i with _ | i
  · simp [bit]
  · have : ((i + 1 : ℕ) : ℤ) - 1 = (i : ℤ) := by push_cast; ring
    rw [this, bit_toNat]
    have : 2 * z / 2 ^ (i + 1) = z / 2 ^ i := by
      rw [pow_succ, mul_comm (2 ^ i) 2, Nat.mul_div_mul_left _ _ (by norm_num)]
    rw [this]

theorem carryNat_eq (z i : ℕ) :
    carryNat z i = (z % 2 ^ i + (2 * z) % 2 ^ i + 1) / 2 ^ i := by
  induction i with
  | zero => simp [carryNat, Nat.mod_one]
  | succ i ih =>
    rw [carryNat, ih, bit_toNat, bit_pred_toNat]
    have h1 : z % 2 ^ (i + 1) = z % 2 ^ i + 2 ^ i * (z / 2 ^ i % 2) := Nat.mod_pow_succ
    have h2 : (2 * z) % 2 ^ (i + 1) = (2 * z) % 2 ^ i + 2 ^ i * ((2 * z) / 2 ^ i % 2) :=
      Nat.mod_pow_succ
    set u := z / 2 ^ i % 2
    set v := 2 * z / 2 ^ i % 2
    set S := z % 2 ^ i + (2 * z) % 2 ^ i + 1
    have hlt : S % 2 ^ i < 2 ^ i := Nat.mod_lt _ (by positivity)
    have hS : S = 2 ^ i * (S / 2 ^ i) + S % 2 ^ i := (Nat.div_add_mod S (2 ^ i)).symm
    have : z % 2 ^ (i + 1) + 2 * z % 2 ^ (i + 1) + 1 =
        2 ^ i * (S / 2 ^ i + (u + v)) + S % 2 ^ i := by
      rw [h1, h2]
      have : z % 2 ^ i + 2 ^ i * u + (2 * z % 2 ^ i + 2 ^ i * v) + 1 = S + 2 ^ i * (u + v) := by
        simp only [S]; ring
      rw [this]
      nlinarith [hS]
    rw [this, pow_succ, ← Nat.div_div_eq_div_mul]
    have hd : (2 ^ i * (S / 2 ^ i + (u + v)) + S % 2 ^ i) / 2 ^ i = S / 2 ^ i + (u + v) := by
      rw [Nat.mul_add_div (by positivity), Nat.div_eq_of_lt hlt, Nat.add_zero]
    rw [hd]
    omega

theorem carryNat_le_one (z i : ℕ) : carryNat z i ≤ 1 := by
  rw [carryNat_eq]
  apply Nat.le_of_lt_succ
  rw [Nat.div_lt_iff_lt_mul (by positivity)]
  have := Nat.mod_lt z (show 0 < 2 ^ i by positivity)
  have := Nat.mod_lt (2 * z) (show 0 < 2 ^ i by positivity)
  nlinarith [Nat.one_le_two_pow (n := i)]

/-- The quotient of `x + 2 x + 1` by `2 ^ j`: carry plus the two shifted rows. -/
theorem sum_div (x j : ℕ) :
    (x + 2 * x + 1) / 2 ^ j = carryNat x j + x / 2 ^ j + (2 * x) / 2 ^ j := by
  rw [carryNat_eq]
  set S := x % 2 ^ j + (2 * x) % 2 ^ j + 1
  have hlt : S % 2 ^ j < 2 ^ j := Nat.mod_lt _ (by positivity)
  have hS : S = 2 ^ j * (S / 2 ^ j) + S % 2 ^ j := (Nat.div_add_mod S (2 ^ j)).symm
  have hx : x = x % 2 ^ j + 2 ^ j * (x / 2 ^ j) := (Nat.mod_add_div x (2 ^ j)).symm
  have hx2 : 2 * x = (2 * x) % 2 ^ j + 2 ^ j * ((2 * x) / 2 ^ j) := (Nat.mod_add_div _ _).symm
  have : x + 2 * x + 1 = 2 ^ j * (S / 2 ^ j + x / 2 ^ j + (2 * x) / 2 ^ j) + S % 2 ^ j := by
    have e : x + 2 * x + 1 = S + 2 ^ j * (x / 2 ^ j) + 2 ^ j * ((2 * x) / 2 ^ j) := by
      simp only [S]; omega
    rw [e]
    nlinarith [hS]
  rw [this, Nat.mul_add_div (by positivity), Nat.div_eq_of_lt hlt, Nat.add_zero]

theorem two_mul_div_pow (z s : ℕ) (hs : 1 ≤ s) : 2 * z / 2 ^ s = z / 2 ^ (s - 1) := by
  obtain ⟨t, rfl⟩ : ∃ t, s = t + 1 := ⟨s - 1, by omega⟩
  rw [pow_succ, mul_comm (2 ^ t) 2, Nat.mul_div_mul_left _ _ (by norm_num)]
  simp

theorem div_pow_succ (z t : ℕ) : z / 2 ^ (t + 1) = z / 2 ^ t / 2 := by
  rw [Nat.div_div_eq_div_mul, pow_succ]

/-- `(3z+1)/2^s = z/2^s + z/2^(s-1) + c_s(z)`. -/
theorem three_div (z s : ℕ) (hs : 1 ≤ s) :
    (3 * z + 1) / 2 ^ s = z / 2 ^ s + z / 2 ^ (s - 1) + carryNat z s := by
  have h := sum_div z s
  rw [two_mul_div_pow z s hs] at h
  have e : 3 * z + 1 = z + 2 * z + 1 := by ring
  rw [e, h]; ring

theorem carry_parity (z s : ℕ) (hs : 1 ≤ s) :
    carryNat z s = ((3 * z + 1) / 2 ^ s + z / 2 ^ s + z / 2 ^ (s - 1)) % 2 := by
  have h := three_div z s hs
  have h1 := carryNat_le_one z s
  omega

theorem mod_div_two (W W' K : ℕ) (h : W % 2 ^ K = W' % 2 ^ K) :
    (W / 2) % 2 ^ (K - 1) = (W' / 2) % 2 ^ (K - 1) := by
  rcases K with _ | K
  · simp only [Nat.zero_sub, pow_zero, Nat.mod_one]
  · have e1 := Nat.mod_mul_right_div_self W 2 (2 ^ K)
    have e2 := Nat.mod_mul_right_div_self W' 2 (2 ^ K)
    rw [← pow_succ'] at e1 e2
    simp only [Nat.add_sub_cancel]
    rw [← e1, ← e2, h]

theorem mod_mod_pow (W W' K L : ℕ) (hL : L ≤ K) (h : W % 2 ^ K = W' % 2 ^ K) :
    W % 2 ^ L = W' % 2 ^ L := by
  have hd : 2 ^ L ∣ 2 ^ K := pow_dvd_pow 2 hL
  rw [← Nat.mod_mod_of_dvd W hd, ← Nat.mod_mod_of_dvd W' hd, h]

theorem bitmod (a a' n j : ℕ) (h : a % 2 ^ n = a' % 2 ^ n) (hj : j < n) :
    a / 2 ^ j % 2 = a' / 2 ^ j % 2 := by
  have h1 := Nat.testBit_mod_two_pow a n j
  have h2 := Nat.testBit_mod_two_pow a' n j
  rw [h, h2] at h1
  simp only [hj, decide_true, Bool.true_and] at h1
  rw [Nat.testBit_eq_decide_div_mod_eq, Nat.testBit_eq_decide_div_mod_eq] at h1
  have := Nat.mod_two_eq_zero_or_one (a / 2 ^ j)
  have := Nat.mod_two_eq_zero_or_one (a' / 2 ^ j)
  by_cases ha : a / 2 ^ j % 2 = 1 <;> by_cases ha' : a' / 2 ^ j % 2 = 1 <;> simp_all

theorem three_window (z z' s s' K : ℕ) (hs : 1 ≤ s) (hs' : 1 ≤ s')
    (hW : z / 2 ^ (s - 1) % 2 ^ K = z' / 2 ^ (s' - 1) % 2 ^ K)
    (hc : carryNat z s = carryNat z' s') :
    (3 * z + 1) / 2 ^ s % 2 ^ (K - 1) = (3 * z' + 1) / 2 ^ s' % 2 ^ (K - 1) := by
  rw [three_div z s hs, three_div z' s' hs', hc]
  have e1 : z / 2 ^ s = z / 2 ^ (s - 1) / 2 := by
    rw [← div_pow_succ]; congr 2; omega
  have e2 : z' / 2 ^ s' = z' / 2 ^ (s' - 1) / 2 := by
    rw [← div_pow_succ]; congr 2; omega
  rw [e1, e2]
  exact Nat.ModEq.add (Nat.ModEq.add (mod_div_two _ _ K hW) (mod_mod_pow _ _ K (K - 1) (by omega) hW))
    (Nat.ModEq.refl _)

theorem carry_window (z z' s s' K : ℕ) (hs : 1 ≤ s) (hs' : 1 ≤ s')
    (hW : z / 2 ^ (s - 1) % 2 ^ K = z' / 2 ^ (s' - 1) % 2 ^ K)
    (hc : carryNat z s = carryNat z' s') (j : ℕ) (hj : j + 2 ≤ K) :
    carryNat z (s + j) = carryNat z' (s' + j) := by
  have h3 := three_window z z' s s' K hs hs' hW hc
  rw [carry_parity z (s + j) (by omega), carry_parity z' (s' + j) (by omega)]
  have a1 : (3 * z + 1) / 2 ^ (s + j) = (3 * z + 1) / 2 ^ s / 2 ^ j := by
    rw [Nat.div_div_eq_div_mul, pow_add]
  have a2 : (3 * z' + 1) / 2 ^ (s' + j) = (3 * z' + 1) / 2 ^ s' / 2 ^ j := by
    rw [Nat.div_div_eq_div_mul, pow_add]
  have b1 : z / 2 ^ (s + j) = z / 2 ^ (s - 1) / 2 ^ (j + 1) := by
    rw [Nat.div_div_eq_div_mul, ← pow_add]; congr 2; omega
  have b2 : z' / 2 ^ (s' + j) = z' / 2 ^ (s' - 1) / 2 ^ (j + 1) := by
    rw [Nat.div_div_eq_div_mul, ← pow_add]; congr 2; omega
  have c1 : z / 2 ^ (s + j - 1) = z / 2 ^ (s - 1) / 2 ^ j := by
    rw [Nat.div_div_eq_div_mul, ← pow_add]; congr 2; omega
  have c2 : z' / 2 ^ (s' + j - 1) = z' / 2 ^ (s' - 1) / 2 ^ j := by
    rw [Nat.div_div_eq_div_mul, ← pow_add]; congr 2; omega
  have p1 := bitmod _ _ (K - 1) j h3 (by omega)
  have p2 := bitmod _ _ K (j + 1) hW (by omega)
  have p3 := bitmod _ _ K j hW (by omega)
  rw [a1, a2, b1, b2, c1, c2]
  omega

theorem collatzT_div_pow (x s : ℕ) (hs : 1 ≤ s) :
    collatzT x / 2 ^ (s - 1) =
      if x % 2 = 1 then (3 * x + 1) / 2 ^ s else x / 2 ^ (s - 1) / 2 := by
  split_ifs with h
  · rw [collatzT_of_odd h, Nat.div_div_eq_div_mul, ← pow_succ']; congr 2; omega
  · rw [collatzT_of_even (by omega), Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul,
      mul_comm]

theorem T_window (x x' s s' K : ℕ) (hs : 1 ≤ s) (hs' : 1 ≤ s')
    (hp : x % 2 = x' % 2)
    (hW : x / 2 ^ (s - 1) % 2 ^ K = x' / 2 ^ (s' - 1) % 2 ^ K)
    (hc : x % 2 = 1 → carryNat x s = carryNat x' s') :
    collatzT x / 2 ^ (s - 1) % 2 ^ (K - 1) = collatzT x' / 2 ^ (s' - 1) % 2 ^ (K - 1) := by
  rw [collatzT_div_pow x s hs, collatzT_div_pow x' s' hs']
  by_cases h : x % 2 = 1
  · rw [if_pos h, if_pos (show x' % 2 = 1 by omega)]
    exact three_window x x' s s' K hs hs' hW (hc h)
  · rw [if_neg h, if_neg (by omega)]
    exact mod_div_two _ _ K hW

theorem bit_window (z z' s s' K i : ℕ) (hs : 1 ≤ s) (hs' : 1 ≤ s')
    (hW : z / 2 ^ (s - 1) % 2 ^ K = z' / 2 ^ (s' - 1) % 2 ^ K) (hi : i + 1 < K) :
    bit z ((s + i : ℕ) : ℤ) = bit z' ((s' + i : ℕ) : ℤ) := by
  rw [bit_nat, bit_nat]
  have b1 : z / 2 ^ (s + i) = z / 2 ^ (s - 1) / 2 ^ (i + 1) := by
    rw [Nat.div_div_eq_div_mul, ← pow_add]; congr 2; omega
  have b2 : z' / 2 ^ (s' + i) = z' / 2 ^ (s' - 1) / 2 ^ (i + 1) := by
    rw [Nat.div_div_eq_div_mul, ← pow_add]; congr 2; omega
  rw [b1, b2, bitmod _ _ K (i + 1) hW hi]

/-- Cell agreement on a window, from equal bit windows, equal entering carries,
and matching markers. -/
theorem cell_agree (x x' s s' K : ℕ) (hs : 1 ≤ s) (hs' : 1 ≤ s')
    (hp : x % 2 = x' % 2) (hpT : collatzT x % 2 = collatzT x' % 2)
    (hW : x / 2 ^ (s - 1) % 2 ^ K = x' / 2 ^ (s' - 1) % 2 ^ K)
    (hc : x % 2 = 1 → carryNat x s = carryNat x' s')
    (hcT : collatzT x % 2 = 1 → carryNat (collatzT x) s = carryNat (collatzT x') s')
    (i : ℕ) (hi : i + 3 ≤ K)
    (hm1 : s + i = h x ↔ s' + i = h x')
    (hm2 : s + i = h (collatzT x) ↔ s' + i = h (collatzT x')) :
    cell x ((s + i : ℕ) : ℤ) = cell x' ((s' + i : ℕ) : ℤ) := by
  have hWy := T_window x x' s s' K hs hs' hp hW hc
  have e1 : bit x ((s + i : ℕ) : ℤ) = bit x' ((s' + i : ℕ) : ℤ) :=
    bit_window x x' s s' K i hs hs' hW (by omega)
  have e2 : bit (collatzT x) ((s + i : ℕ) : ℤ) = bit (collatzT x') ((s' + i : ℕ) : ℤ) :=
    bit_window _ _ s s' (K - 1) i hs hs' hWy (by omega)
  have e3 : carry x ((s + i : ℕ) : ℤ) = carry x' ((s' + i : ℕ) : ℤ) := by
    simp only [carry, Int.toNat_natCast, Nat.cast_nonneg, and_true]
    by_cases ho : x % 2 = 1
    · have := carry_window x x' s s' K hs hs' hW (hc ho) i (by omega)
      simp [ho, show x' % 2 = 1 by omega, this]
    · simp [ho, show ¬ x' % 2 = 1 by omega]
  have e4 : carry (collatzT x) ((s + i : ℕ) : ℤ) = carry (collatzT x') ((s' + i : ℕ) : ℤ) := by
    simp only [carry, Int.toNat_natCast, Nat.cast_nonneg, and_true]
    by_cases ho : collatzT x % 2 = 1
    · have := carry_window _ _ s s' (K - 1) hs hs' hWy (hcT ho) i (by omega)
      simp [ho, show collatzT x' % 2 = 1 by omega, this]
    · simp [ho, show ¬ collatzT x' % 2 = 1 by omega]
  unfold cell
  rw [e1, e2, e3, e4]
  have m0 : decide (((s + i : ℕ) : ℤ) = 0) = decide (((s' + i : ℕ) : ℤ) = 0) := by
    have a1 : ¬ ((s + i : ℕ) : ℤ) = 0 := by omega
    have a2 : ¬ ((s' + i : ℕ) : ℤ) = 0 := by omega
    simp only [a1, a2]
  have m1 : decide (((s + i : ℕ) : ℤ) = (h x : ℤ)) = decide (((s' + i : ℕ) : ℤ) = (h x' : ℤ)) := by
    simp only [Nat.cast_inj]; exact decide_eq_decide.mpr hm1
  have m2 : decide (((s + i : ℕ) : ℤ) = (h (collatzT x) : ℤ)) =
      decide (((s' + i : ℕ) : ℤ) = (h (collatzT x') : ℤ)) := by
    simp only [Nat.cast_inj]; exact decide_eq_decide.mpr hm2
  rw [m0, m1, m2]

theorem colPattern_of_cells (ρ x x' c c' : ℕ) (hp : x % 2 = x' % 2)
    (hpT : collatzT x % 2 = collatzT x' % 2)
    (hcell : ∀ k : ℕ, k ≤ 2 * ρ → cell x ((c : ℤ) + k - ρ) = cell x' ((c' : ℤ) + k - ρ)) :
    colPattern ρ x c = colPattern ρ x' c' := by
  unfold colPattern
  have e1 : decide (x % 2 = 1) = decide (x' % 2 = 1) := by rw [hp]
  have e2 : decide (collatzT x % 2 = 1) = decide (collatzT x' % 2 = 1) := by rw [hpT]
  rw [e1, e2]
  congr 2
  funext k
  exact hcell k (by omega)

/-- Pattern agreement on a window. -/
theorem colPattern_agree (ρ x x' s s' K c : ℕ) (hs : 1 ≤ s) (hs' : 1 ≤ s')
    (hp : x % 2 = x' % 2) (hpT : collatzT x % 2 = collatzT x' % 2)
    (hW : x / 2 ^ (s - 1) % 2 ^ K = x' / 2 ^ (s' - 1) % 2 ^ K)
    (hc : x % 2 = 1 → carryNat x s = carryNat x' s')
    (hcT : collatzT x % 2 = 1 → carryNat (collatzT x) s = carryNat (collatzT x') s')
    (hcs : s + ρ ≤ c) (hK : c + ρ + 3 ≤ s + K)
    (hm : ∀ i, i + 3 ≤ K → (s + i = h x ↔ s' + i = h x') ∧
      (s + i = h (collatzT x) ↔ s' + i = h (collatzT x'))) :
    colPattern ρ x c = colPattern ρ x' (c + s' - s) := by
  apply colPattern_of_cells ρ x x' c (c + s' - s) hp hpT
  intro k hk
  have := cell_agree x x' s s' K hs hs' hp hpT hW hc hcT (c + k - ρ - s) (by omega)
    (hm _ (by omega)).1 (hm _ (by omega)).2
  have q1 : ((c : ℤ) + k - ρ) = ((s + (c + k - ρ - s) : ℕ) : ℤ) := by
    push_cast [show ρ ≤ c + k by omega, show s ≤ c + k - ρ by omega]; try ring_nf
    try omega
  have q2 : (((c + s' - s : ℕ) : ℤ) + k - ρ) = ((s' + (c + k - ρ - s) : ℕ) : ℤ) := by
    push_cast [show ρ ≤ c + k by omega, show s ≤ c + k - ρ by omega, show s ≤ c + s' by omega]
    try ring_nf
    try omega
  rw [q1, q2]; exact this

/-! Binary length -/

theorem h_pos (z : ℕ) : 1 ≤ h z := by unfold h; omega

theorem lt_two_pow_h (z : ℕ) : z < 2 ^ h z := Nat.lt_pow_succ_log_self (by norm_num) z

theorem two_pow_h_le (z : ℕ) (hz : z ≠ 0) : 2 ^ (h z - 1) ≤ z := by
  unfold h; simpa using Nat.pow_log_le_self 2 hz

theorem h_eq_of (z k : ℕ) (h1 : 2 ^ k ≤ z) (h2 : z < 2 ^ (k + 1)) : h z = k + 1 := by
  unfold h; rw [Nat.log_eq_of_pow_le_of_lt_pow h1 h2]

theorem lt_h_of_le (z n : ℕ) (hz : 2 ^ n ≤ z) : n < h z := by
  unfold h; have := Nat.le_log_of_pow_le (by norm_num) hz; omega

theorem h_le_of_lt (z n : ℕ) (hz : z < 2 ^ n) (hn : 1 ≤ n) : h z ≤ n := by
  by_cases h0 : z = 0
  · subst h0; simp [h]; omega
  · unfold h
    have := (Nat.log_lt_iff_lt_pow (by norm_num) h0).mpr hz
    omega

theorem h_mono (a b : ℕ) (hab : a ≤ b) : h a ≤ h b := by
  unfold h; have := Nat.log_mono_right (b := 2) hab; omega

theorem h_div_pow (z n : ℕ) (hz : 1 ≤ z / 2 ^ n) : h z = h (z / 2 ^ n) + n := by
  set w := z / 2 ^ n with hw
  have hw0 : w ≠ 0 := by omega
  have a1 := two_pow_h_le w hw0
  have a2 := lt_two_pow_h w
  have b1 : w * 2 ^ n ≤ z := Nat.div_mul_le_self z (2 ^ n)
  have b2 : z < (w + 1) * 2 ^ n := by
    have := Nat.div_add_mod z (2 ^ n)
    have := Nat.mod_lt z (show 0 < 2 ^ n by positivity)
    nlinarith
  rw [show h w + n = h w - 1 + n + 1 by have := h_pos w; omega]
  apply h_eq_of z (h w - 1 + n)
  · rw [pow_add]; exact le_trans (Nat.mul_le_mul_right _ a1) b1
  · have : (w + 1) * 2 ^ n ≤ 2 ^ (h w - 1 + n + 1) := by
      rw [show h w - 1 + n + 1 = h w + n by have := h_pos w; omega, pow_add]
      exact Nat.mul_le_mul_right _ a2
    omega

theorem collatzT_pos (x : ℕ) (hx : 1 ≤ x) : 1 ≤ collatzT x := by
  rcases Nat.mod_two_eq_zero_or_one x with h0 | h1
  · rw [collatzT_of_even h0]; omega
  · rw [collatzT_of_odd h1]; omega

theorem collatzT_le (x : ℕ) (hx : 1 ≤ x) : collatzT x ≤ 2 * x := by
  rcases Nat.mod_two_eq_zero_or_one x with h0 | h1
  · rw [collatzT_of_even h0]; omega
  · rw [collatzT_of_odd h1]; omega

theorem collatzT_ge (x : ℕ) : x / 2 ≤ collatzT x := by
  rcases Nat.mod_two_eq_zero_or_one x with h0 | h1
  · rw [collatzT_of_even h0]
  · rw [collatzT_of_odd h1]; omega

theorem h_T_le (x : ℕ) (hx : 1 ≤ x) : h (collatzT x) ≤ h x + 1 := by
  apply h_le_of_lt _ _ _ (by omega)
  have := lt_two_pow_h x
  have := collatzT_le x hx
  rw [pow_succ]; omega

theorem h_le_T (x : ℕ) (hx : 1 ≤ x) : h x ≤ h (collatzT x) + 1 := by
  have a1 := two_pow_h_le x (by omega)
  have a2 := collatzT_ge x
  by_cases hh : h x ≤ 1
  · have := h_pos (collatzT x); omega
  · have : 2 ^ (h x - 2) ≤ collatzT x := by
      have : 2 ^ (h x - 1) = 2 * 2 ^ (h x - 2) := by
        rw [← pow_succ']; congr 1; omega
      omega
    have := lt_h_of_le _ _ this
    omega

/-! Residues and parities -/

theorem T_mod2 (x x' : ℕ) (h4 : x % 4 = x' % 4) : collatzT x % 2 = collatzT x' % 2 := by
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · rw [collatzT_of_even h, collatzT_of_even (by omega)]; omega
  · rw [collatzT_of_odd h, collatzT_of_odd (by omega)]; omega

theorem carryNat_mod (z z' K j : ℕ) (hK : z % 2 ^ K = z' % 2 ^ K) (hj : j ≤ K) :
    carryNat z j = carryNat z' j := by
  rw [carryNat_eq, carryNat_eq]
  have h1 := mod_mod_pow z z' K j hj hK
  have h2 : (2 * z) % 2 ^ j = (2 * z') % 2 ^ j := by
    have : (2 * z) % (2 * 2 ^ K) = (2 * z') % (2 * 2 ^ K) := by
      rw [Nat.mul_mod_mul_left, Nat.mul_mod_mul_left, hK]
    rw [← pow_succ'] at this
    exact mod_mod_pow _ _ (K + 1) j (by omega) this
  rw [h1, h2]

theorem T_mod (x x' K : ℕ) (hK : x % 2 ^ K = x' % 2 ^ K) :
    collatzT x % 2 ^ (K - 1) = collatzT x' % 2 ^ (K - 1) := by
  rcases K with _ | K
  · simp only [Nat.zero_sub, pow_zero, Nat.mod_one]
  · have hp : x % 2 = x' % 2 := mod_mod_pow x x' (K + 1) 1 (by omega) hK
    rcases Nat.mod_two_eq_zero_or_one x with h | h
    · rw [collatzT_of_even h, collatzT_of_even (by omega)]
      exact mod_div_two _ _ _ hK
    · rw [collatzT_of_odd h, collatzT_of_odd (by omega)]
      apply mod_div_two
      exact Nat.ModEq.add_right 1 (Nat.ModEq.mul_left 3 hK)

theorem carryNat_one (z : ℕ) : carryNat z 1 = z % 2 := by
  have := carryNat_eq z 1
  simp at this; omega

theorem carry_rec (z j : ℕ) (hj : 1 ≤ j) :
    carryNat z (j + 1) = (z / 2 ^ j % 2 + z / 2 ^ (j - 1) % 2 + carryNat z j) / 2 := by
  show ((bit z j).toNat + (bit z ((j : ℤ) - 1)).toNat + carryNat z j) / 2 = _
  rw [bit_toNat, bit_pred_toNat, two_mul_div_pow z j hj]

theorem carry_rec' (z t : ℕ) :
    carryNat z (t + 2) = (z / 2 ^ (t + 1) % 2 + z / 2 ^ t % 2 + carryNat z (t + 1)) / 2 := by
  rw [carry_rec z (t + 1) (by omega)]; rfl

theorem carry_ones' (z t : ℕ) (h3 : z / 2 ^ t % 4 = 3) : carryNat z (t + 2) = 1 := by
  rw [carry_rec' z t, div_pow_succ]
  have := carryNat_le_one z (t + 1)
  omega

theorem div_of_eq (m n k r : ℕ) (hm : m = k * n + r) (hr : r < n) : m / n = k := by
  subst hm
  rw [Nat.add_comm, Nat.add_mul_div_right _ _ (by omega), Nat.div_eq_of_lt hr, zero_add]

theorem carry_ones (z j : ℕ) (hj : 2 ≤ j) (h3 : z / 2 ^ (j - 2) % 4 = 3) :
    carryNat z j = 1 := by
  obtain ⟨t, rfl⟩ : ∃ t, j = t + 2 := ⟨j - 2, by omega⟩
  rw [carry_rec z (t + 1) (by omega)]
  have e1 : z / 2 ^ (t + 1) = z / 2 ^ t / 2 := div_pow_succ z t
  simp only [Nat.add_sub_cancel] at h3 ⊢
  rw [e1]
  have := carryNat_le_one z (t + 1)
  omega

/-! Cells and patterns at the bottom -/

def blankCell : Cell := (false, false, false, false, false, false, false)

theorem cell_neg (x : ℕ) (j : ℤ) (hj : j < 0) : cell x j = blankCell := by
  have a1 : ¬ (0 ≤ j) := by omega
  have a2 : ¬ j = 0 := by omega
  have a3 : ¬ j = (h x : ℤ) := by omega
  have a4 : ¬ j = (h (collatzT x) : ℤ) := by omega
  simp [cell, carry, bit, a1, a2, a3, a4, blankCell]

theorem cell_zero (x x' : ℕ) (hp : x % 2 = x' % 2)
    (hpT : collatzT x % 2 = collatzT x' % 2) : cell x 0 = cell x' 0 := by
  have b1 : ((0 : ℤ) = (h x : ℤ)) = False := by have := h_pos x; simp; omega
  have b2 : ((0 : ℤ) = (h x' : ℤ)) = False := by have := h_pos x'; simp; omega
  have b3 : ((0 : ℤ) = (h (collatzT x) : ℤ)) = False := by
    have := h_pos (collatzT x); simp; omega
  have b4 : ((0 : ℤ) = (h (collatzT x') : ℤ)) = False := by
    have := h_pos (collatzT x'); simp; omega
  simp only [cell, carry, bit, b1, b2, b3, b4, le_refl, if_true, Int.toNat_zero,
    Nat.testBit_zero, carryNat, and_true, hp, hpT]

theorem lower_agree (ρ x x' K c : ℕ) (hK2 : 2 ≤ K) (hmod : x % 2 ^ K = x' % 2 ^ K)
    (hl : K ≤ h x) (hl' : K ≤ h x') (hlT : K ≤ h (collatzT x)) (hlT' : K ≤ h (collatzT x'))
    (hc : c + ρ + 2 ≤ K) : colPattern ρ x c = colPattern ρ x' c := by
  have hp : x % 2 = x' % 2 := by
    have := mod_mod_pow x x' K 1 (by omega) hmod; simpa using this
  have h4 : x % 4 = x' % 4 := by
    have := mod_mod_pow x x' K 2 (by omega) hmod; simpa using this
  have hpT := T_mod2 x x' h4
  have hT := T_mod x x' K hmod
  apply colPattern_of_cells ρ x x' c c hp hpT
  intro k hk
  rcases lt_trichotomy ((c : ℤ) + k - ρ) 0 with hneg | hz | hpos
  · rw [cell_neg x _ hneg, cell_neg x' _ hneg]
  · rw [hz]; exact cell_zero x x' hp hpT
  · have q : ((c : ℤ) + k - ρ) = ((1 + (c + k - ρ - 1) : ℕ) : ℤ) := by
      have : ρ < c + k := by omega
      push_cast [show ρ ≤ c + k by omega, show 1 ≤ c + k - ρ by omega]; ring_nf
      try omega
    rw [q]
    apply cell_agree x x' 1 1 K le_rfl le_rfl hp hpT (by simpa using hmod)
      (fun _ => carryNat_mod x x' K 1 hmod (by omega))
      (fun _ => carryNat_mod _ _ (K - 1) 1 hT (by omega)) _ (by omega)
    · constructor <;> intro hh <;> omega
    · constructor <;> intro hh <;> omega

/-! Full agreement above a column -/

theorem T_div_eq (x x' s s' : ℕ) (hs : 1 ≤ s) (hs' : 1 ≤ s')
    (hp : x % 2 = x' % 2) (hW : x / 2 ^ (s - 1) = x' / 2 ^ (s' - 1))
    (hc : x % 2 = 1 → carryNat x s = carryNat x' s') :
    collatzT x / 2 ^ (s - 1) = collatzT x' / 2 ^ (s' - 1) := by
  rw [collatzT_div_pow x s hs, collatzT_div_pow x' s' hs']
  by_cases ho : x % 2 = 1
  · rw [if_pos ho, if_pos (show x' % 2 = 1 by omega), three_div x s hs, three_div x' s' hs',
      hc ho]
    have e1 : x / 2 ^ s = x / 2 ^ (s - 1) / 2 := by
      rw [← div_pow_succ]; congr 2; omega
    have e2 : x' / 2 ^ s' = x' / 2 ^ (s' - 1) / 2 := by
      rw [← div_pow_succ]; congr 2; omega
    rw [e1, e2, hW]
  · rw [if_neg ho, if_neg (show ¬ x' % 2 = 1 by omega), hW]

theorem full_agree (x x' s s' : ℕ) (hs : 1 ≤ s) (hs' : 1 ≤ s')
    (hp : x % 2 = x' % 2) (hpT : collatzT x % 2 = collatzT x' % 2)
    (hW : x / 2 ^ (s - 1) = x' / 2 ^ (s' - 1))
    (hc : x % 2 = 1 → carryNat x s = carryNat x' s')
    (hcT : collatzT x % 2 = 1 → carryNat (collatzT x) s = carryNat (collatzT x') s')
    (hx : 1 ≤ x' / 2 ^ (s' - 1)) (hTx : 1 ≤ collatzT x' / 2 ^ (s' - 1)) :
    h x + s' = h x' + s ∧ h (collatzT x) + s' = h (collatzT x') + s ∧
    ∀ ρ c, s + ρ ≤ c → colPattern ρ x c = colPattern ρ x' (c + s' - s) := by
  have hWT := T_div_eq x x' s s' hs hs' hp hW hc
  have e1 := h_div_pow x (s - 1) (by rw [hW]; exact hx)
  have e2 := h_div_pow x' (s' - 1) hx
  have e3 := h_div_pow (collatzT x) (s - 1) (by rw [hWT]; exact hTx)
  have e4 := h_div_pow (collatzT x') (s' - 1) hTx
  rw [hW] at e1; rw [hWT] at e3
  have m1 : h x + s' = h x' + s := by omega
  have m2 : h (collatzT x) + s' = h (collatzT x') + s := by omega
  refine ⟨m1, m2, fun ρ c hc0 => ?_⟩
  apply colPattern_agree ρ x x' s s' (c + ρ + 3) c hs hs' hp hpT (by rw [hW]) hc hcT hc0
    (by omega)
  intro i _
  constructor <;> constructor <;> intro hh <;> omega

/-! Splicing two integers at a common state -/

def splice (x' K x m : ℕ) : ℕ := x' % 2 ^ K + 2 ^ K * (x / 2 ^ m)

theorem testBit_splice (x' K x m i : ℕ) :
    (splice x' K x m).testBit i = if i < K then x'.testBit i else x.testBit (i - K + m) := by
  unfold splice
  rw [add_comm, Nat.testBit_two_pow_mul_add _ (Nat.mod_lt _ (by positivity))]
  split_ifs with hi
  · simp [Nat.testBit_mod_two_pow, hi]
  · rw [Nat.testBit_div_two_pow]

theorem div_eq_of_testBit (x x' a a' : ℕ)
    (hb : ∀ i, x.testBit (a + i) = x'.testBit (a' + i)) : x / 2 ^ a = x' / 2 ^ a' := by
  apply Nat.eq_of_testBit_eq
  intro i
  rw [Nat.testBit_div_two_pow, Nat.testBit_div_two_pow, add_comm i a, add_comm i a', hb]

theorem cells_of_pat (R x x' c c' : ℕ) (hst : colPattern R x c = colPattern R x' c')
    (k : ℕ) (hk : k ≤ 2 * R) :
    cell x ((c : ℤ) + k - R) = cell x' ((c' : ℤ) + k - R) := by
  have := congrArg (fun g => g.2.2 ⟨k, by omega⟩) hst
  simpa [colPattern] using this

theorem carryNat_of_carry (z z' j j' : ℕ) (hz : z % 2 = 1) (hz' : z' % 2 = 1)
    (hcar : carry z (j : ℤ) = carry z' (j' : ℤ)) : carryNat z j = carryNat z' j' := by
  simp only [carry, hz, hz', Int.toNat_natCast, Nat.cast_nonneg, and_self, if_true] at hcar
  have := carryNat_le_one z j
  have := carryNat_le_one z' j'
  by_cases a : carryNat z j = 1 <;> by_cases b : carryNat z' j' = 1 <;> simp_all <;> omega

theorem splice_spec (R x' c' x c : ℕ) (hR : 1 ≤ R) (hc : R ≤ c) (hc' : R ≤ c')
    (hst : colPattern R x' c' = colPattern R x c)
    (hx : 2 ^ (c + R + 2) ≤ x) (hx' : 2 ^ (c' + R + 2) ≤ x') :
    (∀ ρ i, i + ρ + 2 ≤ c' + R + 1 →
        colPattern ρ (splice x' (c' + R + 1) x (c + R + 1)) i = colPattern ρ x' i) ∧
    (∀ ρ k, colPattern ρ (splice x' (c' + R + 1) x (c + R + 1)) (c' - R + 1 + ρ + k) =
        colPattern ρ x (c - R + 1 + ρ + k)) ∧
    h (splice x' (c' + R + 1) x (c + R + 1)) + c = h x + c' ∧
    h (collatzT (splice x' (c' + R + 1) x (c + R + 1))) + c = h (collatzT x) + c' ∧
    splice x' (c' + R + 1) x (c + R + 1) % 4 = x' % 4 := by
  set K := c' + R + 1 with hK
  set y := splice x' K x (c + R + 1) with hy
  have hq : 2 ≤ x / 2 ^ (c + R + 1) := by
    rw [Nat.le_div_iff_mul_le (by positivity), ← pow_succ']; exact hx
  have hymod : y % 2 ^ K = x' % 2 ^ K := by
    simp only [hy, splice, Nat.add_mul_mod_self_left, Nat.mod_mod]
  have hy4 : y % 4 = x' % 4 := by
    have := mod_mod_pow y x' K 2 (by omega) hymod; simpa using this
  have hyK : 2 ^ (K + 1) ≤ y := by
    have : 2 ^ K * 2 ≤ 2 ^ K * (x / 2 ^ (c + R + 1)) := Nat.mul_le_mul_left _ hq
    simp only [hy, splice]; rw [pow_succ]; omega
  have hhy := lt_h_of_le y (K + 1) hyK
  have hhx' := lt_h_of_le x' (K + 1) (by rw [hK]; exact hx')
  have hy1 : 1 ≤ y := le_trans Nat.one_le_two_pow hyK
  have hx'1 : 1 ≤ x' := le_trans Nat.one_le_two_pow hx'
  have hhyT := h_le_T y hy1
  have hhx'T := h_le_T x' hx'1
  -- lower part
  have low : ∀ ρ i, i + ρ + 2 ≤ K → colPattern ρ y i = colPattern ρ x' i := by
    intro ρ i hi
    exact lower_agree ρ y x' K i (by omega) hymod (by omega) (by omega) (by omega) (by omega)
      (by omega)
  -- parities
  have hpx : x' % 2 = x % 2 := by
    have := congrArg (fun g => g.1) hst
    simp [colPattern] at this
    rcases Nat.mod_two_eq_zero_or_one x' with a | a <;>
      rcases Nat.mod_two_eq_zero_or_one x with b | b <;> simp_all
  have hpxT : collatzT x' % 2 = collatzT x % 2 := by
    have := congrArg (fun g => g.2.1) hst
    simp [colPattern] at this
    rcases Nat.mod_two_eq_zero_or_one (collatzT x') with a | a <;>
      rcases Nat.mod_two_eq_zero_or_one (collatzT x) with b | b <;> simp_all
  have hpy : y % 2 = x' % 2 := by
    have := mod_mod_pow y x' 2 1 (by omega) (by simpa using hy4); simpa using this
  have hpyT : collatzT y % 2 = collatzT x' % 2 := T_mod2 y x' hy4
  -- cells of the common state
  have cellk : ∀ k, k ≤ 2 * R →
      cell x' ((c' - R + k : ℕ) : ℤ) = cell x ((c - R + k : ℕ) : ℤ) := by
    intro k hk
    have := cells_of_pat R x' x c' c hst k hk
    have q1 : ((c' : ℤ) + k - R) = ((c' - R + k : ℕ) : ℤ) := by
      push_cast [show R ≤ c' by omega]; ring
    have q2 : ((c : ℤ) + k - R) = ((c - R + k : ℕ) : ℤ) := by
      push_cast [show R ≤ c by omega]; ring
    rw [q1, q2] at this; exact this
  -- the windows
  have hW : y / 2 ^ (c' - R + 1 - 1) = x / 2 ^ (c - R + 1 - 1) := by
    simp only [Nat.add_sub_cancel]
    apply div_eq_of_testBit
    intro i
    rw [hy, testBit_splice]
    by_cases hi : c' - R + i < K
    · rw [if_pos hi]
      have := congrArg (fun g => g.1) (cellk i (by omega))
      simp only [cell, bit, Nat.cast_nonneg, if_true, Int.toNat_natCast] at this
      exact this
    · rw [if_neg hi]; congr 1; omega
  have hcar : y % 2 = 1 → carryNat y (c' - R + 1) = carryNat x (c - R + 1) := by
    intro ho
    rw [carryNat_mod y x' K _ hymod (by omega)]
    have := congrArg (fun g => g.2.2.1) (cellk 1 (by omega))
    simp only [cell] at this
    exact carryNat_of_carry x' x _ _ (by omega) (by omega) this
  have hcarT : collatzT y % 2 = 1 →
      carryNat (collatzT y) (c' - R + 1) = carryNat (collatzT x) (c - R + 1) := by
    intro ho
    rw [carryNat_mod _ _ (K - 1) _ (T_mod y x' K hymod) (by omega)]
    have := congrArg (fun g => g.2.2.2.1) (cellk 1 (by omega))
    simp only [cell] at this
    exact carryNat_of_carry _ _ _ _ (by omega) (by omega) this
  have hx1 : 1 ≤ x / 2 ^ (c - R + 1 - 1) := by
    simp only [Nat.add_sub_cancel]
    rw [Nat.le_div_iff_mul_le (by positivity), one_mul]
    exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx
  have hxT1 : 1 ≤ collatzT x / 2 ^ (c - R + 1 - 1) := by
    simp only [Nat.add_sub_cancel]
    rw [Nat.le_div_iff_mul_le (by positivity), one_mul]
    have := collatzT_ge x
    have h2 : 2 ^ (c - R) * 2 ≤ x := by
      rw [← pow_succ]; exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx
    omega
  obtain ⟨m1, m2, up⟩ := full_agree y x (c' - R + 1) (c - R + 1) (by omega) (by omega)
    (by omega) (by omega) hW hcar hcarT hx1 hxT1
  refine ⟨low, ?_, by omega, by omega, hy4⟩
  intro ρ k
  rw [up ρ (c' - R + 1 + ρ + k) (by omega)]
  congr 1; omega

/-! Emulating an integer above a block of ones -/

def emu (L x : ℕ) : ℕ := 2 ^ L * x + (2 ^ L - 4) + x % 4

theorem emu_spec (L x : ℕ) (hL : 5 ≤ L) (hx : 1 ≤ x) :
    emu L x % 4 = x % 4 ∧ h (emu L x) = h x + L ∧
    h (collatzT (emu L x)) = h (collatzT x) + L ∧
    ∀ ρ k, colPattern ρ (emu L x) (L + 1 + ρ + k) = colPattern ρ x (1 + ρ + k) := by
  obtain ⟨M, rfl⟩ : ∃ M, L = M + 5 := ⟨L - 5, by omega⟩
  set P := 2 ^ M with hP
  have hP1 : 1 ≤ P := Nat.one_le_two_pow
  have hp4 : x % 4 < 4 := Nat.mod_lt _ (by norm_num)
  have e32 : 2 ^ (M + 5) = 32 * P := by rw [pow_add]; norm_num; ring
  have e16 : 2 ^ (M + 4) = 16 * P := by rw [pow_add]; norm_num; ring
  have e4 : 2 ^ (M + 2) = 4 * P := by rw [pow_add]; norm_num; ring
  set y := emu (M + 5) x with hy
  have yv : y = x * (32 * P) + (32 * P - 4 + x % 4) := by
    rw [hy, emu, e32, Nat.add_assoc, mul_comm]
  have y4 : y % 4 = x % 4 := by
    rw [yv]
    have : x * (32 * P) + (32 * P - 4 + x % 4) = 4 * (x * (8 * P) + (8 * P - 1)) + x % 4 := by
      zify [show 4 ≤ 32 * P by omega, show 1 ≤ 8 * P by omega]; ring
    rw [this]; omega
  have yq : y / 2 ^ (M + 5) = x := by rw [e32]; exact div_of_eq _ _ _ _ yv (by omega)
  have y16 : y / 2 ^ (M + 4) = 2 * x + 1 := by
    rw [e16]; apply div_of_eq _ _ _ (16 * P - 4 + x % 4) _ (by omega)
    rw [yv]; zify [show 4 ≤ 32 * P by omega, show 4 ≤ 16 * P by omega]; ring
  have hpy : y % 2 = x % 2 := by omega
  have hpyT : collatzT y % 2 = collatzT x % 2 := T_mod2 y x y4
  have hc : y % 2 = 1 → carryNat y (M + 5 + 1) = carryNat x 1 := by
    intro ho
    rw [carryNat_one]
    show carryNat y (M + 4 + 2) = _
    rw [carry_ones' y (M + 4) (by rw [y16]; omega)]
    omega
  have hcT : collatzT y % 2 = 1 →
      carryNat (collatzT y) (M + 5 + 1) = carryNat (collatzT x) 1 := by
    intro ho
    have hTxo : collatzT x % 2 = 1 := by omega
    rw [carryNat_one, hTxo]
    rcases Nat.mod_two_eq_zero_or_one x with hx0 | hx1
    · -- x even: T y = y / 2
      have hTy : collatzT y = y / 2 := collatzT_of_even (by omega)
      have hTx : collatzT x = x / 2 := collatzT_of_even hx0
      have q3 : collatzT y / 2 ^ (M + 2) = 4 * x + 3 := by
        rw [hTy, Nat.div_div_eq_div_mul, e4]
        apply div_of_eq _ _ _ (8 * P - 4 + x % 4) _ (by omega)
        rw [yv]; zify [show 4 ≤ 32 * P by omega, show 4 ≤ 8 * P by omega]; ring
      have c1 : carryNat (collatzT y) (M + 2 + 2) = 1 :=
        carry_ones' _ _ (by rw [q3]; omega)
      have c2 := carry_rec' (collatzT y) (M + 3)
      have c3 := carry_rec' (collatzT y) (M + 4)
      have d1 : collatzT y / 2 ^ (M + 3) = (4 * x + 3) / 2 := by
        rw [div_pow_succ, q3]
      have d2 : collatzT y / 2 ^ (M + 4) = (4 * x + 3) / 4 := by
        rw [div_pow_succ, d1, Nat.div_div_eq_div_mul]
      have d3 : collatzT y / 2 ^ (M + 5) = (4 * x + 3) / 8 := by
        rw [div_pow_succ, d2, Nat.div_div_eq_div_mul]
      rw [show M + 3 + 1 = M + 4 from rfl, show M + 4 + 1 = M + 5 from rfl] at c2 c3
      rw [show M + 2 + 2 = M + 3 + 1 from rfl] at c1
      rw [d1, d2, c1] at c2
      rw [d2, d3, show M + 3 + 2 = M + 4 + 1 from rfl, c2] at c3
      show carryNat (collatzT y) (M + 4 + 2) = _
      rw [c3]
      rw [hTx] at hTxo
      omega
    · -- x odd: T y = (3 y + 1) / 2
      have hTy : collatzT y = (3 * y + 1) / 2 := collatzT_of_odd (by omega)
      have hTx : collatzT x = (3 * x + 1) / 2 := collatzT_of_odd hx1
      have q : collatzT y / 2 ^ (M + 4) = 3 * x + 2 := by
        rw [hTy, Nat.div_div_eq_div_mul, e16, show 2 * (16 * P) = 32 * P by ring]
        apply div_of_eq _ _ _ (32 * P - 11 + 3 * (x % 4)) _ (by omega)
        rw [yv]; zify [show 4 ≤ 32 * P by omega, show 11 ≤ 32 * P by omega]; ring
      show carryNat (collatzT y) (M + 4 + 2) = _
      rw [hTx] at hTxo
      exact carry_ones' _ _ (by rw [q]; omega)
  have hx1 : 1 ≤ x / 2 ^ (1 - 1) := by simpa using hx
  have hxT1 : 1 ≤ collatzT x / 2 ^ (1 - 1) := by simpa using collatzT_pos x hx
  obtain ⟨m1, m2, up⟩ := full_agree y x (M + 5 + 1) 1 (by omega) le_rfl hpy hpyT
    (by simpa using yq) hc hcT hx1 hxT1
  refine ⟨y4, by omega, by omega, fun ρ k => ?_⟩
  rw [up ρ _ (by omega)]
  congr 1; omega

/-! Sub-patterns -/

def subPat (ρ' ρ o : ℕ) (g : Pattern ρ') : Pattern ρ :=
  (g.1, g.2.1, fun k =>
    if hk : (k : ℕ) + o + ρ' - ρ < 2 * ρ' + 1 then g.2.2 ⟨(k : ℕ) + o + ρ' - ρ, hk⟩
    else blankCell)

theorem colPattern_sub (ρ' ρ o x c : ℕ) (hρ : o + ρ ≤ ρ') :
    colPattern ρ x (c + o) = subPat ρ' ρ o (colPattern ρ' x c) := by
  unfold colPattern subPat
  simp only
  congr 2
  funext k
  rw [dif_pos (by omega)]
  congr 1
  push_cast [show ρ ≤ (k : ℕ) + o + ρ' by omega]
  ring

/-! Path sums, cycles and potentials -/

/-- The path sum of a column weight over the columns `a <= i < c`. -/
def psum (ρ : ℕ) (w : Pattern ρ → ℝ) (x a c : ℕ) : ℝ :=
  ∑ i ∈ Finset.Ico a c, w (colPattern ρ x i)

/-- Closed walks between equal states of radius `ρ + 2` have nonnegative weight. -/
def CycNonneg (ρ : ℕ) (w : Pattern ρ → ℝ) : Prop :=
  ∀ x c c', ρ + 2 ≤ c → c < c' → 2 ^ (c' + ρ + 4) ≤ x →
    colPattern (ρ + 2) x c = colPattern (ρ + 2) x c' → 0 ≤ psum ρ w x c c'

def wnorm {α : Type} [Fintype α] (w : α → ℝ) : ℝ := ∑ P, |w P|

theorem abs_le_wnorm {α : Type} [Fintype α] (w : α → ℝ) (P : α) : |w P| ≤ wnorm w :=
  Finset.single_le_sum (f := fun P => |w P|) (fun _ _ => abs_nonneg _) (Finset.mem_univ P)

theorem wnorm_nonneg {α : Type} [Fintype α] (w : α → ℝ) : 0 ≤ wnorm w :=
  Finset.sum_nonneg (fun _ _ => abs_nonneg _)

theorem psum_split (ρ : ℕ) (w : Pattern ρ → ℝ) (x a b c : ℕ) (hab : a ≤ b) (hbc : b ≤ c) :
    psum ρ w x a c = psum ρ w x a b + psum ρ w x b c :=
  (Finset.sum_Ico_consecutive _ hab hbc).symm

theorem psum_abs_le (ρ : ℕ) (w : Pattern ρ → ℝ) (x a c : ℕ) :
    |psum ρ w x a c| ≤ ((c - a : ℕ) : ℝ) * wnorm w := by
  unfold psum
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
  refine le_trans (Finset.sum_le_sum (fun i _ => abs_le_wnorm w (colPattern ρ x i))) ?_
  simp

theorem psum_shift (ρ : ℕ) (w : Pattern ρ → ℝ) (x y a b n : ℕ)
    (hxy : ∀ m, m < n → colPattern ρ x (a + m) = colPattern ρ y (b + m)) :
    psum ρ w x a (a + n) = psum ρ w y b (b + n) := by
  unfold psum
  rw [Finset.sum_Ico_eq_sum_range, Finset.sum_Ico_eq_sum_range]
  simp only [Nat.add_sub_cancel_left]
  exact Finset.sum_congr rfl (fun m hm => by rw [hxy m (Finset.mem_range.mp hm)])

theorem psum_congr (ρ : ℕ) (w : Pattern ρ → ℝ) (x y a c : ℕ)
    (hxy : ∀ i, a ≤ i → i < c → colPattern ρ x i = colPattern ρ y i) :
    psum ρ w x a c = psum ρ w y a c := by
  unfold psum
  exact Finset.sum_congr rfl (fun i hi => by
    rw [hxy i (Finset.mem_Ico.mp hi).1 (Finset.mem_Ico.mp hi).2])

theorem two_pow_le_of_h (z n : ℕ) (hz : n < h z) (hn : 1 ≤ n) : 2 ^ n ≤ z := by
  have hz0 : z ≠ 0 := by
    intro h0; subst h0; simp [h] at hz; omega
  exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) (two_pow_h_le z hz0)

/-- Cutting a closed walk out of an integer. -/
theorem cut_spec (ρ : ℕ) (w : Pattern ρ → ℝ) (x i i' : ℕ) (hi : ρ + 2 ≤ i) (hii : i < i')
    (hst : colPattern (ρ + 2) x i = colPattern (ρ + 2) x i')
    (hx : 2 ^ (i' + ρ + 4) ≤ x) :
    h (splice x (i + (ρ + 2) + 1) x (i' + (ρ + 2) + 1)) + i' = h x + i ∧
    ∀ c, i' ≤ c →
      psum ρ w (splice x (i + (ρ + 2) + 1) x (i' + (ρ + 2) + 1)) (ρ + 2) (c - (i' - i)) =
        psum ρ w x (ρ + 2) c - psum ρ w x i i' := by
  obtain ⟨low, up, hh, -, -⟩ := splice_spec (ρ + 2) x i x i' (by omega) (by omega) (by omega)
    hst (by rw [show i' + (ρ + 2) + 2 = i' + ρ + 4 by omega]; exact hx)
    (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx)
  refine ⟨hh, fun c hc => ?_⟩
  set y := splice x (i + (ρ + 2) + 1) x (i' + (ρ + 2) + 1)
  rw [psum_split ρ w x (ρ + 2) i c (by omega) (by omega),
    psum_split ρ w x i i' c (by omega) hc,
    psum_split ρ w y (ρ + 2) i (c - (i' - i)) (by omega) (by omega)]
  have e1 : psum ρ w y (ρ + 2) i = psum ρ w x (ρ + 2) i :=
    psum_congr ρ w y x _ _ (fun j _ hj => low ρ j (by omega))
  have e2 : psum ρ w y i (c - (i' - i)) = psum ρ w x i' c := by
    have := psum_shift ρ w y x i i' (c - i') (fun m _ => by
      have := up ρ (m + 1)
      rw [show i - (ρ + 2) + 1 + ρ + (m + 1) = i + m by omega,
        show i' - (ρ + 2) + 1 + ρ + (m + 1) = i' + m by omega] at this
      exact this)
    rw [show i + (c - i') = c - (i' - i) by omega, show i' + (c - i') = c by omega] at this
    exact this
  rw [e1, e2]; ring

/-- Cycle removal: partial path sums are bounded below. -/
theorem psum_lower (ρ : ℕ) (w : Pattern ρ → ℝ) (hcyc : CycNonneg ρ w) :
    ∀ c x, ρ + 2 ≤ c → 2 ^ (c + ρ + 4) ≤ x →
      -((Fintype.card (Pattern (ρ + 2)) : ℝ) * wnorm w) ≤ psum ρ w x (ρ + 2) c := by
  set N := Fintype.card (Pattern (ρ + 2))
  intro c
  induction c using Nat.strong_induction_on with
  | _ c ih =>
    intro x hc hx
    by_cases hsmall : c ≤ ρ + 2 + N
    · have := psum_abs_le ρ w x (ρ + 2) c
      have h1 : ((c - (ρ + 2) : ℕ) : ℝ) ≤ N := by exact_mod_cast (by omega)
      have := wnorm_nonneg w
      have := mul_le_mul_of_nonneg_right h1 this
      have := neg_abs_le (psum ρ w x (ρ + 2) c)
      linarith
    · let f : Fin (N + 1) → Pattern (ρ + 2) := fun k => colPattern (ρ + 2) x (ρ + 2 + k)
      obtain ⟨k1, k2, hne, heq⟩ := Fintype.exists_ne_map_eq_of_card_lt f (by simp [N])
      have key : ∀ a b : Fin (N + 1), (a : ℕ) < b → f a = f b →
          -((N : ℝ) * wnorm w) ≤ psum ρ w x (ρ + 2) c := by
        intro a b hab hfab
        set i := ρ + 2 + (a : ℕ)
        set i' := ρ + 2 + (b : ℕ)
        have hb := b.isLt
        have hst : colPattern (ρ + 2) x i = colPattern (ρ + 2) x i' := hfab
        have hx' : 2 ^ (i' + ρ + 4) ≤ x :=
          le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx
        obtain ⟨hh, hcut⟩ := cut_spec ρ w x i i' (by omega) (by omega) hst hx'
        have hcyc' := hcyc x i i' (by omega) (by omega) hx' hst
        set y := splice x (i + (ρ + 2) + 1) x (i' + (ρ + 2) + 1)
        have hhx := lt_h_of_le x _ hx
        have hy : 2 ^ (c - (i' - i) + ρ + 4) ≤ y := two_pow_le_of_h y _ (by omega) (by omega)
        have := ih (c - (i' - i)) (by omega) y (by omega) hy
        rw [hcut c (by omega)] at this
        linarith
      rcases lt_or_gt_of_ne (Fin.val_ne_of_ne hne) with hlt | hlt
      · exact key k1 k2 hlt heq
      · exact key k2 k1 hlt heq.symm

/-- The set of partial sums realized at a state. -/
def realSet (ρ : ℕ) (w : Pattern ρ → ℝ) (σ : Pattern (ρ + 2)) : Set ℝ :=
  {t | ∃ x c, ρ + 2 ≤ c ∧ 2 ^ (c + ρ + 4) ≤ x ∧ colPattern (ρ + 2) x c = σ ∧
    psum ρ w x (ρ + 2) c = t}

/-- The potential: the infimum of partial sums reaching a state. -/
noncomputable def pot (ρ : ℕ) (w : Pattern ρ → ℝ) (σ : Pattern (ρ + 2)) : ℝ :=
  sInf (realSet ρ w σ)

theorem pot_le (ρ : ℕ) (w : Pattern ρ → ℝ) (hcyc : CycNonneg ρ w) (x c : ℕ)
    (hc : ρ + 2 ≤ c) (hx : 2 ^ (c + ρ + 4) ≤ x) :
    pot ρ w (colPattern (ρ + 2) x c) ≤ psum ρ w x (ρ + 2) c := by
  apply csInf_le
  · refine ⟨-((Fintype.card (Pattern (ρ + 2)) : ℝ) * wnorm w), ?_⟩
    rintro t ⟨x', c', hc', hx', -, rfl⟩
    exact psum_lower ρ w hcyc c' x' hc' hx'
  · exact ⟨x, c, hc, hx, rfl, rfl⟩

theorem pot_approx (ρ : ℕ) (w : Pattern ρ → ℝ) (x c : ℕ)
    (hc : ρ + 2 ≤ c) (hx : 2 ^ (c + ρ + 4) ≤ x) (ε : ℝ) (hε : 0 < ε) :
    ∃ x' c', ρ + 2 ≤ c' ∧ 2 ^ (c' + ρ + 4) ≤ x' ∧
      colPattern (ρ + 2) x' c' = colPattern (ρ + 2) x c ∧
      psum ρ w x' (ρ + 2) c' < pot ρ w (colPattern (ρ + 2) x c) + ε := by
  have hne : (realSet ρ w (colPattern (ρ + 2) x c)).Nonempty := ⟨_, x, c, hc, hx, rfl, rfl⟩
  obtain ⟨t, ht1, ht⟩ := Real.lt_sInf_add_pos hne hε
  obtain ⟨x', c', hc', hx', hst, rfl⟩ := ht1
  exact ⟨x', c', hc', hx', hst, ht⟩

/-- The reduced weight at a column. -/
noncomputable def red (ρ : ℕ) (w : Pattern ρ → ℝ) (x c : ℕ) : ℝ :=
  w (colPattern ρ x c) + pot ρ w (colPattern (ρ + 2) x c) - pot ρ w (colPattern (ρ + 2) x (c + 1))

theorem red_nonneg (ρ : ℕ) (w : Pattern ρ → ℝ) (hcyc : CycNonneg ρ w) (x c : ℕ)
    (hc : ρ + 2 ≤ c) (hx : 2 ^ (c + ρ + 5) ≤ x) : 0 ≤ red ρ w x c := by
  unfold red
  have hx4 : 2 ^ (c + ρ + 4) ≤ x := le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx
  suffices H : ∀ ε, 0 < ε → pot ρ w (colPattern (ρ + 2) x (c + 1)) ≤
      pot ρ w (colPattern (ρ + 2) x c) + ε + w (colPattern ρ x c) by
    have : pot ρ w (colPattern (ρ + 2) x (c + 1)) ≤
        pot ρ w (colPattern (ρ + 2) x c) + w (colPattern ρ x c) := by
      apply le_of_forall_pos_le_add
      intro ε hε; have := H ε hε; linarith
    linarith
  intro ε hε
  obtain ⟨x', c', hc', hx', hst, hlt⟩ := pot_approx ρ w x c hc hx4 ε hε
  obtain ⟨low, up, hh, -, -⟩ := splice_spec (ρ + 2) x' c' x c (by omega) (by omega) (by omega)
    hst (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx)
    (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx')
  set y := splice x' (c' + (ρ + 2) + 1) x (c + (ρ + 2) + 1)
  have hhx := lt_h_of_le x _ hx
  have hy : 2 ^ (c' + 1 + ρ + 4) ≤ y := two_pow_le_of_h y _ (by omega) (by omega)
  have hpot := pot_le ρ w hcyc y (c' + 1) (by omega) hy
  have e1 : colPattern (ρ + 2) y (c' + 1) = colPattern (ρ + 2) x (c + 1) := by
    have := up (ρ + 2) 0
    rw [show c' - (ρ + 2) + 1 + (ρ + 2) + 0 = c' + 1 by omega,
      show c - (ρ + 2) + 1 + (ρ + 2) + 0 = c + 1 by omega] at this
    exact this
  have e2 : psum ρ w y (ρ + 2) (c' + 1) = psum ρ w x' (ρ + 2) c' + w (colPattern ρ x c) := by
    unfold psum
    rw [Finset.sum_Ico_succ_top (by omega)]
    congr 1
    · exact Finset.sum_congr rfl (fun j hj => by
        rw [low ρ j (by have := (Finset.mem_Ico.mp hj).2; omega)])
    · have := up ρ 1
      rw [show c' - (ρ + 2) + 1 + ρ + 1 = c' by omega,
        show c - (ρ + 2) + 1 + ρ + 1 = c by omega] at this
      rw [this]
  rw [e1, e2] at hpot
  linarith

theorem psum_eq_red (ρ : ℕ) (w : Pattern ρ → ℝ) (x a c : ℕ) (hac : a ≤ c) :
    psum ρ w x a c = ∑ i ∈ Finset.Ico a c, red ρ w x i -
      pot ρ w (colPattern (ρ + 2) x a) + pot ρ w (colPattern (ρ + 2) x c) := by
  induction c, hac using Nat.le_induction with
  | base => simp [psum]
  | succ c hac ih =>
    unfold psum at ih ⊢
    rw [Finset.sum_Ico_succ_top hac, Finset.sum_Ico_succ_top hac, ih]
    unfold red; ring

/-- The reduced weight read from the pattern of radius `ρ + 3`. -/
noncomputable def redQ (ρ : ℕ) (w : Pattern ρ → ℝ) (q : Pattern (ρ + 3)) : ℝ :=
  w (subPat (ρ + 3) ρ 0 q) + pot ρ w (subPat (ρ + 3) (ρ + 2) 0 q) -
    pot ρ w (subPat (ρ + 3) (ρ + 2) 1 q)

theorem red_eq_redQ (ρ : ℕ) (w : Pattern ρ → ℝ) (x c : ℕ) :
    red ρ w x c = redQ ρ w (colPattern (ρ + 3) x c) := by
  unfold red redQ
  rw [← colPattern_sub (ρ + 3) ρ 0 x c (by omega), ← colPattern_sub (ρ + 3) (ρ + 2) 0 x c (by omega),
    ← colPattern_sub (ρ + 3) (ρ + 2) 1 x c (by omega)]
  rfl

/-! Pumping a closed walk -/

/-- `pump R x c c' k` repeats the segment `[c, c')` `k` extra times. -/
def pump (R x c c' : ℕ) : ℕ → ℕ
  | 0 => x
  | k + 1 => splice x (c' + R + 1) (pump R x c c' k) (c + R + 1)

theorem pump_spec (R x c c' : ℕ) (hR : 1 ≤ R) (hc : R ≤ c) (hcc : c < c')
    (hst : colPattern R x c = colPattern R x c') (hx : 2 ^ (c' + R + 2) ≤ x) (k : ℕ) :
    (∀ ρ0 j, j + ρ0 + 2 ≤ c' + R + 1 → colPattern ρ0 (pump R x c c' k) j = colPattern ρ0 x j) ∧
    h (pump R x c c' k) = h x + k * (c' - c) ∧
    h (collatzT (pump R x c c' k)) = h (collatzT x) + k * (c' - c) ∧
    pump R x c c' k % 4 = x % 4 ∧
    (∀ ρ0 m, colPattern ρ0 (pump R x c c' (k + 1)) (c' - R + 1 + ρ0 + m) =
      colPattern ρ0 (pump R x c c' k) (c - R + 1 + ρ0 + m)) := by
  induction k with
  | zero =>
    obtain ⟨low, up, hh, hhT, h4⟩ := splice_spec R x c' x c hR hc (by omega) hst.symm
      (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx) hx
    refine ⟨fun _ _ _ => rfl, by simp [pump], by simp [pump], rfl, ?_⟩
    intro ρ0 m; exact up ρ0 m
  | succ k ih =>
    obtain ⟨lowk, hhk, hhTk, h4k, -⟩ := ih
    have hstk : colPattern R x c' = colPattern R (pump R x c c' k) c := by
      rw [lowk R c (by omega)]; exact hst.symm
    have hhx := lt_h_of_le x _ hx
    have hxk : 2 ^ (c + R + 2) ≤ pump R x c c' k := two_pow_le_of_h _ _ (by
      rw [hhk]; omega) (by omega)
    obtain ⟨low, up, hh, hhT, h4⟩ := splice_spec R x c' (pump R x c c' k) c hR hc (by omega)
      hstk hxk hx
    have hxk1 : 2 ^ (c + R + 2) ≤ pump R x c c' (k + 1) := two_pow_le_of_h _ _ (by
      show c + R + 2 < h (splice x (c' + R + 1) (pump R x c c' k) (c + R + 1)); omega) (by omega)
    have hstk1 : colPattern R x c' = colPattern R (pump R x c c' (k + 1)) c := by
      rw [show pump R x c c' (k + 1) = splice x (c' + R + 1) (pump R x c c' k) (c + R + 1) from rfl,
        low R c (by omega)]; exact hst.symm
    obtain ⟨-, up1, -, -, -⟩ := splice_spec R x c' (pump R x c c' (k + 1)) c hR hc (by omega)
      hstk1 hxk1 hx
    refine ⟨low, ?_, ?_, ?_, up1⟩
    · show h (splice x (c' + R + 1) (pump R x c c' k) (c + R + 1)) = _
      have : h (splice x (c' + R + 1) (pump R x c c' k) (c + R + 1)) + c =
        h x + k * (c' - c) + c' := by rw [hh, hhk]
      rw [add_mul, one_mul]; omega
    · show h (collatzT (splice x (c' + R + 1) (pump R x c c' k) (c + R + 1))) = _
      have : h (collatzT (splice x (c' + R + 1) (pump R x c c' k) (c + R + 1))) + c =
        h (collatzT x) + k * (c' - c) + c' := by rw [hhT, hhTk]
      rw [add_mul, one_mul]; omega
    · exact h4

/-! Pumping the energy: closed walks of `b` are nonnegative -/

theorem energy_split (r : ℕ) (a b : Pattern r → ℝ) (x c : ℕ) (hc : c ≤ h x + r + 4) :
    energy r a b x = ∑ i ∈ Finset.range c, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) +
      ∑ i ∈ Finset.Ico c (h x + r + 4),
        (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) := by
  unfold energy; rw [Finset.sum_range_add_sum_Ico _ hc]

theorem energy_pump_step (r : ℕ) (a b : Pattern r → ℝ) (x c c' : ℕ) (hc : r + 2 ≤ c)
    (hcc : c < c') (hst : colPattern (r + 2) x c = colPattern (r + 2) x c')
    (hx : 2 ^ (c' + r + 4) ≤ x) (k : ℕ) :
    energy r a b (pump (r + 2) x c c' (k + 1)) = energy r a b (pump (r + 2) x c c' k) +
      ∑ i ∈ Finset.Ico c c', (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) +
      ((c' - c : ℕ) : ℝ) * ∑ i ∈ Finset.Ico c (h (pump (r + 2) x c c' k) + r + 4),
        b (colPattern r (pump (r + 2) x c c' k) i) ∧
    ∑ i ∈ Finset.Ico c (h (pump (r + 2) x c c' (k + 1)) + r + 4),
        b (colPattern r (pump (r + 2) x c c' (k + 1)) i) =
      ∑ i ∈ Finset.Ico c c', b (colPattern r x i) +
      ∑ i ∈ Finset.Ico c (h (pump (r + 2) x c c' k) + r + 4),
        b (colPattern r (pump (r + 2) x c c' k) i) := by
  have hx' : 2 ^ (c' + (r + 2) + 2) ≤ x := by rw [show c' + (r + 2) + 2 = c' + r + 4 by omega]; exact hx
  obtain ⟨lowk, hhk, -, -, upk⟩ := pump_spec (r + 2) x c c' (by omega) hc hcc hst hx' k
  obtain ⟨lowk1, hhk1, -, -, -⟩ := pump_spec (r + 2) x c c' (by omega) hc hcc hst hx' (k + 1)
  set y := pump (r + 2) x c c' (k + 1)
  set z := pump (r + 2) x c c' k
  have hhx := lt_h_of_le x _ hx
  have hHy : h y + r + 4 = h z + r + 4 + (c' - c) := by rw [hhk1, hhk]; ring
  have upr : ∀ m, colPattern r y (c' + m) = colPattern r z (c + m) := by
    intro m
    have := upk r (m + 1)
    rw [show c' - (r + 2) + 1 + r + (m + 1) = c' + m by omega,
      show c - (r + 2) + 1 + r + (m + 1) = c + m by omega] at this
    exact this
  have hzlen : c' ≤ h z + r + 4 := by rw [hhk]; omega
  have hylen : c' ≤ h y + r + 4 := by rw [hhk1]; omega
  -- the upper sums
  have shiftsum : ∀ (g : ℕ → Pattern r → ℝ),
      ∑ i ∈ Finset.Ico c' (h y + r + 4), g i (colPattern r y i) =
        ∑ i ∈ Finset.Ico c (h z + r + 4), g (i + (c' - c)) (colPattern r z i) := by
    intro g
    rw [Finset.sum_Ico_eq_sum_range, Finset.sum_Ico_eq_sum_range,
      show h y + r + 4 - c' = h z + r + 4 - c by omega]
    exact Finset.sum_congr rfl (fun m _ => by
      rw [upr m]; congr 1; omega)
  have lowsum : ∀ (g : ℕ → Pattern r → ℝ) (u : ℕ),
      (u = y ∨ u = z) → ∑ i ∈ Finset.range c', g i (colPattern r u i) =
        ∑ i ∈ Finset.range c', g i (colPattern r x i) := by
    intro g u hu
    refine Finset.sum_congr rfl (fun i hi => ?_)
    have hi' := Finset.mem_range.mp hi
    rcases hu with rfl | rfl
    · rw [lowk1 r i (by omega)]
    · rw [lowk r i (by omega)]
  constructor
  · rw [energy_split r a b y c' hylen, energy_split r a b z c (by omega)]
    rw [lowsum (fun i P => a P + (i : ℝ) * b P) y (Or.inl rfl)]
    rw [shiftsum (fun i P => a P + (i : ℝ) * b P)]
    have e1 : ∑ i ∈ Finset.range c, (a (colPattern r z i) + (i : ℝ) * b (colPattern r z i)) =
        ∑ i ∈ Finset.range c, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) := by
      refine Finset.sum_congr rfl (fun i hi => ?_)
      rw [lowk r i (by have := Finset.mem_range.mp hi; omega)]
    rw [e1, ← Finset.sum_range_add_sum_Ico _ (show c ≤ c' by omega)]
    have e2 : ∑ i ∈ Finset.Ico c (h z + r + 4),
        (a (colPattern r z i) + (((i + (c' - c) : ℕ)) : ℝ) * b (colPattern r z i)) =
      ∑ i ∈ Finset.Ico c (h z + r + 4), (a (colPattern r z i) + (i : ℝ) * b (colPattern r z i)) +
        ((c' - c : ℕ) : ℝ) * ∑ i ∈ Finset.Ico c (h z + r + 4), b (colPattern r z i) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      push_cast; ring
    rw [e2]; ring
  · rw [Finset.sum_Ico_consecutive _ (show c ≤ c' by omega) hylen |>.symm]
    have e3 : ∑ i ∈ Finset.Ico c c', b (colPattern r y i) = ∑ i ∈ Finset.Ico c c', b (colPattern r x i) := by
      refine Finset.sum_congr rfl (fun i hi => ?_)
      rw [lowk1 r i (by have := (Finset.mem_Ico.mp hi).2; omega)]
    rw [e3, shiftsum (fun _ P => b P)]

theorem cyc_b (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D : ℝ) (hLB : LowerBounded r a b X D) :
    CycNonneg r b := by
  intro x c c' hc hcc hx hst
  by_contra hneg
  push_neg at hneg
  set β := psum r b x c c' with hβ
  set α := ∑ i ∈ Finset.Ico c c', (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))
  set L := c' - c with hL
  set E : ℕ → ℝ := fun k => energy r a b (pump (r + 2) x c c' k)
  set G : ℕ → ℝ := fun k => ∑ i ∈ Finset.Ico c (h (pump (r + 2) x c c' k) + r + 4),
    b (colPattern r (pump (r + 2) x c c' k) i)
  have hstep := energy_pump_step r a b x c c' hc hcc hst hx
  have hG : ∀ k, G k = G 0 + k * β := by
    intro k; induction k with
    | zero => simp
    | succ k ih =>
      show G (k + 1) = _
      rw [show G (k + 1) = β + G k from (hstep k).2, ih]; push_cast; ring
  have hE : ∀ k, E (k + 1) = E k + α + (L : ℝ) * G k := fun k => (hstep k).1
  have hL1 : (1 : ℝ) ≤ L := by exact_mod_cast (by omega : 1 ≤ L)
  -- choose k1 where the increments are at most -1
  obtain ⟨k1, hk1⟩ := exists_nat_gt ((|G 0| + |α| + 1) / (-β))
  have hinc : ∀ k, k1 ≤ k → E (k + 1) ≤ E k - 1 := by
    intro k hk
    have hkr : ((k1 : ℝ)) ≤ k := by exact_mod_cast hk
    have h1 : (|G 0| + |α| + 1) < k * (-β) := by
      have := (div_lt_iff₀ (by linarith)).mp hk1
      nlinarith
    have hGk : G k ≤ -(|α| + 1) := by
      rw [hG k]; have := le_abs_self (G 0); nlinarith
    have : (L : ℝ) * G k ≤ G k := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hL1) (by linarith [abs_nonneg α] : (0:ℝ) ≤ -G k)]
    rw [hE k]; have := le_abs_self α; linarith
  have hdec : ∀ n, E (k1 + n) ≤ E k1 - n := by
    intro n; induction n with
    | zero => simp
    | succ n ih =>
      have := hinc (k1 + n) (by omega)
      rw [show k1 + (n + 1) = k1 + n + 1 by omega]; push_cast; linarith
  obtain ⟨n, hn⟩ := exists_nat_gt (|E k1| + D + X)
  have hxk : X ≤ pump (r + 2) x c c' (k1 + n) := by
    have hx' : 2 ^ (c' + (r + 2) + 2) ≤ x := by
      rw [show c' + (r + 2) + 2 = c' + r + 4 by omega]; exact hx
    obtain ⟨-, hh, -, -, -⟩ := pump_spec (r + 2) x c c' (by omega) hc hcc hst hx' (k1 + n)
    have hhx := lt_h_of_le x _ hx
    have : n < h (pump (r + 2) x c c' (k1 + n)) := by
      have : k1 + n ≤ (k1 + n) * (c' - c) := Nat.le_mul_of_pos_right _ (by omega)
      have := h_pos x
      rw [hh]; omega
    have h2 := two_pow_le_of_h _ n this
    have h3 : n < 2 ^ n := Nat.lt_two_pow_self
    have hXn : (X : ℝ) < n := by linarith [hLB.2.1, hn, abs_nonneg (E k1)]
    have hXn' : X < n := by exact_mod_cast hXn
    have := h2 (by omega)
    omega
  have hlow := hLB.2.2 _ hxk
  have := hdec n
  have hD := hLB.2.1
  have : E (k1 + n) = energy r a b (pump (r + 2) x c c' (k1 + n)) := rfl
  have := le_abs_self (E k1)
  linarith

/-! Synchronizing blocks and the window function -/

theorem sum_range_blocks (g : ℕ → ℝ) (M B : ℕ) :
    ∑ y ∈ Finset.range (M * B), g y = ∑ m ∈ Finset.range M, ∑ k ∈ Finset.range B, g (m * B + k) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [show (M + 1) * B = M * B + B by ring, Finset.sum_range_add, ih, Finset.sum_range_succ]

theorem carry_zeros' (z t : ℕ) (h0 : z / 2 ^ t % 4 = 0) : carryNat z (t + 2) = 0 := by
  rw [carry_rec' z t, div_pow_succ]
  have := carryNat_le_one z (t + 1)
  omega

theorem zeros6 (z u : ℕ) (h0 : z / 2 ^ u % 64 = 0) :
    carryNat z (u + 3) = 0 ∧ carryNat (collatzT z) (u + 3) = 0 := by
  have d1 : z / 2 ^ (u + 1) = z / 2 ^ u / 2 := div_pow_succ z u
  have d2 : z / 2 ^ (u + 2) = z / 2 ^ u / 4 := by
    rw [div_pow_succ, d1, Nat.div_div_eq_div_mul]
  refine ⟨carry_zeros' z (u + 1) (by rw [d1]; omega), ?_⟩
  apply carry_zeros'
  have hTd := collatzT_div_pow z (u + 2) (by omega)
  simp only [show u + 2 - 1 = u + 1 from rfl] at hTd
  rw [hTd]
  split_ifs with ho
  · rw [three_div z (u + 2) (by omega), carry_zeros' z u (by omega)]
    simp only [show u + 2 - 1 = u + 1 from rfl]
    rw [d1, d2]; omega
  · rw [d1]; omega

theorem ones6 (z u : ℕ) (h1 : z / 2 ^ u % 64 = 63) :
    carryNat z (u + 3) = 1 ∧ carryNat (collatzT z) (u + 3) = 1 := by
  have d1 : z / 2 ^ (u + 1) = z / 2 ^ u / 2 := div_pow_succ z u
  have d2 : z / 2 ^ (u + 2) = z / 2 ^ u / 4 := by
    rw [div_pow_succ, d1, Nat.div_div_eq_div_mul]
  refine ⟨carry_ones' z (u + 1) (by rw [d1]; omega), ?_⟩
  apply carry_ones'
  have hTd := collatzT_div_pow z (u + 2) (by omega)
  simp only [show u + 2 - 1 = u + 1 from rfl] at hTd
  rw [hTd]
  split_ifs with ho
  · rw [three_div z (u + 2) (by omega), carry_ones' z u (by omega)]
    simp only [show u + 2 - 1 = u + 1 from rfl]
    rw [d1, d2]; omega
  · rw [d1]; omega

theorem div_mod_eq_mod_div (a m K : ℕ) : a / 2 ^ m % 2 ^ K = a % 2 ^ (m + K) / 2 ^ m := by
  rw [pow_add, Nat.mod_mul_right_div_self]

theorem div_mod_sub (a m K n : ℕ) (h : m + K ≤ n) :
    a / 2 ^ m % 2 ^ K = a % 2 ^ n / 2 ^ m % 2 ^ K := by
  rw [div_mod_eq_mod_div, div_mod_eq_mod_div (a % 2 ^ n),
    Nat.mod_mod_of_dvd _ (pow_dvd_pow 2 h)]

/-- The synchronizing region length and the window length. -/
def Ssync (Q R : ℕ) : ℕ := 6 * Q + R + 2
def Lwin (Q R : ℕ) : ℕ := 6 * Q + 2 * R + 4

/-- The window of `x` at column `c`: its bits at `c - S .. c + R + 1`. -/
def win (Q R c x : ℕ) : ℕ := x / 2 ^ (c - Ssync Q R) % 2 ^ Lwin Q R

/-- A window is good when one of its first `Q` aligned 6-bit blocks is zero. -/
def good (Q : ℕ) (ω : ℕ) : Prop := ∃ q < Q, ω / 2 ^ (6 * q) % 64 = 0

instance instDecidableGoodL786 (Q ω : ℕ) : Decidable (good Q ω) := by
  unfold good; infer_instance

def canon (Q R p ω : ℕ) : ℕ := p + 4 * ω + 2 ^ (Lwin Q R + 4)

/-- The pattern determined by a good window in residue class `p`. -/
def Phi (Q R p ω : ℕ) : Pattern R := colPattern R (canon Q R p ω) (Ssync Q R + 2)

theorem canon_lt (Q R p ω : ℕ) (hp : p < 4) (hω : ω < 2 ^ Lwin Q R) :
    2 ^ (Lwin Q R + 4) ≤ canon Q R p ω ∧ canon Q R p ω < 2 ^ (Lwin Q R + 5) := by
  unfold canon
  have e1 : 2 ^ (Lwin Q R + 4) = 16 * 2 ^ Lwin Q R := by rw [pow_add]; ring
  have e2 : 2 ^ (Lwin Q R + 5) = 32 * 2 ^ Lwin Q R := by rw [pow_add]; ring
  rw [e1, e2]; omega

theorem canon_mod4 (Q R p ω : ℕ) (hp : p < 4) : canon Q R p ω % 4 = p := by
  unfold canon
  rw [show 2 ^ (Lwin Q R + 4) = 4 * (4 * 2 ^ Lwin Q R) by rw [pow_add]; ring]
  omega

theorem canon_div4 (Q R p ω : ℕ) (hp : p < 4) :
    canon Q R p ω / 4 = ω + 2 ^ (Lwin Q R + 2) := by
  unfold canon
  rw [show 2 ^ (Lwin Q R + 4) = 4 * 2 ^ (Lwin Q R + 2) by rw [pow_add, pow_add]; ring]
  omega

theorem par_of_mod4 (x x' : ℕ) (h4 : x % 4 = x' % 4) :
    x % 2 = x' % 2 ∧ collatzT x % 2 = collatzT x' % 2 := ⟨by omega, T_mod2 x x' h4⟩

/-- Window lemma: a good window determines the pattern. -/
theorem window_pattern (Q R p x c : ℕ) (hp : x % 4 = p) (hc : Ssync Q R + 2 ≤ c)
    (hx : 2 ^ (c + R + 3) ≤ x) (hg : good Q (win Q R c x)) :
    colPattern R x c = Phi Q R p (win Q R c x) := by
  obtain ⟨q, hq, hz⟩ := hg
  set t := c - Ssync Q R with ht
  set ω := win Q R c x with hω
  have hωlt : ω < 2 ^ Lwin Q R := Nat.mod_lt _ (by positivity)
  have hp4 : p < 4 := by omega
  set y := canon Q R p ω
  have hy := canon_lt Q R p ω hp4 hωlt
  have hy4 := canon_mod4 Q R p ω hp4
  have hyd := canon_div4 Q R p ω hp4
  have hSL : Ssync Q R + R + 2 = Lwin Q R := by unfold Ssync Lwin; ring
  -- the zero block of x
  have hxz : x / 2 ^ (t + 6 * q) % 64 = 0 := by
    have e := div_mod_sub (x / 2 ^ t) (6 * q) 6 (Lwin Q R) (by unfold Lwin; omega)
    rw [Nat.div_div_eq_div_mul, ← pow_add] at e
    rw [show (64 : ℕ) = 2 ^ 6 by norm_num, e, show (2 : ℕ) ^ 6 = 64 by norm_num]
    exact hz
  have hyz : y / 2 ^ (2 + 6 * q) % 64 = 0 := by
    have : y / 2 ^ (2 + 6 * q) = (ω + 2 ^ (Lwin Q R + 2)) / 2 ^ (6 * q) := by
      rw [pow_add, ← Nat.div_div_eq_div_mul, show (2 : ℕ) ^ 2 = 4 by norm_num, hyd]
    have e3 : 2 ^ (Lwin Q R + 2) = 2 ^ (6 * q) * (64 * 2 ^ (Lwin Q R + 2 - 6 * q - 6)) := by
      rw [show (64 : ℕ) = 2 ^ 6 by norm_num, ← pow_add, ← pow_add]; congr 1; unfold Lwin; omega
    rw [this, e3, Nat.add_mul_div_left _ _ (by positivity)]
    omega
  obtain ⟨cx, cxT⟩ := zeros6 x (t + 6 * q) hxz
  obtain ⟨cy, cyT⟩ := zeros6 y (2 + 6 * q) hyz
  obtain ⟨hpx, hpxT⟩ := par_of_mod4 x y (by rw [hp, hy4])
  have hLw : Lwin Q R = 6 * Q + 2 * R + 4 := rfl
  have hSs : Ssync Q R = 6 * Q + R + 2 := rfl
  set K := Lwin Q R - 6 * q - 2 with hK
  have hW : x / 2 ^ (t + 6 * q + 3 - 1) % 2 ^ K = y / 2 ^ (2 + 6 * q + 3 - 1) % 2 ^ K := by
    have e1 : x / 2 ^ (t + 6 * q + 3 - 1) % 2 ^ K = ω / 2 ^ (6 * q + 2) % 2 ^ K := by
      rw [hω, win, ← ht, show t + 6 * q + 3 - 1 = t + (6 * q + 2) by omega, pow_add,
        ← Nat.div_div_eq_div_mul]
      exact div_mod_sub _ _ _ _ (by omega)
    have e2 : y / 2 ^ (2 + 6 * q + 3 - 1) % 2 ^ K = ω / 2 ^ (6 * q + 2) % 2 ^ K := by
      rw [show 2 + 6 * q + 3 - 1 = 2 + (6 * q + 2) by omega, pow_add, ← Nat.div_div_eq_div_mul,
        show (2 : ℕ) ^ 2 = 4 by norm_num, hyd]
      rw [div_mod_eq_mod_div, div_mod_eq_mod_div ω]
      congr 1
      rw [show 2 ^ (Lwin Q R + 2) = 2 ^ (6 * q + 2 + K) * 4 by
        rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_add]; congr 1; omega]
      simp
    rw [e1, e2]
  have hhx := lt_h_of_le x _ hx
  have hhxT := h_le_T x (le_trans Nat.one_le_two_pow hx)
  have hhy := lt_h_of_le y _ hy.1
  have hhyT := h_le_T y (le_trans Nat.one_le_two_pow hy.1)
  have := colPattern_agree R x y (t + 6 * q + 3) (2 + 6 * q + 3) K c (by omega) (by omega)
    hpx hpxT hW (fun _ => by rw [cx, cy]) (fun _ => by rw [cxT, cyT]) (by omega)
    (by omega)
    (fun i hi => by
      constructor <;> constructor <;> intro hh <;> omega)
  rw [this]
  unfold Phi; congr 1; omega

/-! Bad windows and the frequency of realized patterns -/

def badc (Q ω : ℕ) : ℝ := if good Q ω then 0 else 1

theorem badc_nonneg (Q ω : ℕ) : 0 ≤ badc Q ω := by unfold badc; split_ifs <;> norm_num

theorem badc_le_one (Q ω : ℕ) : badc Q ω ≤ 1 := by unfold badc; split_ifs <;> norm_num

theorem good_succ (Q m k : ℕ) (hk : k < 64) :
    good (Q + 1) (m * 64 + k) ↔ k = 0 ∨ good Q m := by
  unfold good
  constructor
  · rintro ⟨q, hq, hz⟩
    rcases q with _ | q
    · left; simpa [Nat.add_mod, Nat.mul_mod_left, Nat.mod_eq_of_lt hk] using hz
    · right; refine ⟨q, by omega, ?_⟩
      rw [show 6 * (q + 1) = 6 + 6 * q by ring, pow_add, ← Nat.div_div_eq_div_mul,
        show (2 : ℕ) ^ 6 = 64 by norm_num,
        show (m * 64 + k) / 64 = m by omega] at hz
      exact hz
  · rintro (h0 | ⟨q, hq, hz⟩)
    · exact ⟨0, by omega, by simp [h0]⟩
    · refine ⟨q + 1, by omega, ?_⟩
      rw [show 6 * (q + 1) = 6 + 6 * q by ring, pow_add, ← Nat.div_div_eq_div_mul,
        show (2 : ℕ) ^ 6 = 64 by norm_num, show (m * 64 + k) / 64 = m by omega]
      exact hz

theorem bad_count (Q e : ℕ) :
    ∑ ω ∈ Finset.range (2 ^ (6 * Q + e)), badc Q ω = (63 : ℝ) ^ Q * 2 ^ e := by
  induction Q with
  | zero => simp [badc, good]
  | succ Q ih =>
    rw [show 2 ^ (6 * (Q + 1) + e) = 2 ^ (6 * Q + e) * 64 by
      rw [show 6 * (Q + 1) + e = 6 * Q + e + 6 by ring, pow_add]; norm_num,
      sum_range_blocks]
    have inner : ∀ m, ∑ k ∈ Finset.range 64, badc (Q + 1) (m * 64 + k) = 63 * badc Q m := by
      intro m
      have : ∀ k ∈ Finset.range 64, badc (Q + 1) (m * 64 + k) =
          (if k = 0 then 0 else 1) * badc Q m := by
        intro k hk
        have hk' := Finset.mem_range.mp hk
        unfold badc
        by_cases h0 : k = 0
        · have hg : good (Q + 1) (m * 64 + k) := (good_succ Q m k hk').mpr (Or.inl h0)
          rw [if_pos hg]; simp [h0]
        · by_cases hg : good Q m
          · simp [h0, hg, (good_succ Q m k hk').mpr (Or.inr hg)]
          · have : ¬ good (Q + 1) (m * 64 + k) := by
              rw [good_succ Q m k hk']; tauto
            simp [h0, hg, this]
      rw [Finset.sum_congr rfl this, ← Finset.sum_mul]
      congr 1
      rw [Finset.sum_range_succ']
      simp
    rw [Finset.sum_congr rfl (fun m _ => inner m), ← Finset.mul_sum, ih]
    ring

/-- The mean of a pattern weight over windows, and the bad-window fraction. -/
noncomputable def mu (Q R p : ℕ) (f : Pattern R → ℝ) : ℝ :=
  (∑ ω ∈ Finset.range (2 ^ Lwin Q R), f (Phi Q R p ω)) / 2 ^ Lwin Q R

noncomputable def beta (Q R : ℕ) : ℝ :=
  (∑ ω ∈ Finset.range (2 ^ Lwin Q R), badc Q ω) / 2 ^ Lwin Q R

theorem beta_eq (Q R : ℕ) : beta Q R = (63 / 64 : ℝ) ^ Q := by
  unfold beta
  rw [show Lwin Q R = 6 * Q + (2 * R + 4) by unfold Lwin; ring, bad_count]
  have : (2 : ℝ) ^ (6 * Q + (2 * R + 4)) = 64 ^ Q * 2 ^ (2 * R + 4) := by
    rw [pow_add, pow_mul]; norm_num
  push_cast
  rw [this, div_pow]; field_simp

theorem beta_nonneg (Q R : ℕ) : 0 ≤ beta Q R := by rw [beta_eq]; positivity

/-- A realized pattern is the window pattern of a positive fraction of windows. -/
theorem freq_pattern (Q R x c ω0 : ℕ) (hc : R + 1 ≤ c) (hx : 2 ^ (c + R + 3) ≤ x)
    (hS : c + 6 ≤ Ssync Q R) (hω0 : ω0 < 2 ^ (Ssync Q R + 2 - c - 8)) :
    Phi Q R (x % 4) (ω0 + 2 ^ (Ssync Q R + 2 - c - 8) * (63 + 64 * (x % 2 ^ (R + c + 2)))) =
      colPattern R x c := by
  set L := Ssync Q R + 2 - c with hL
  set X' := x % 2 ^ (R + c + 2) with hX'
  set W0 := 63 + 64 * X' with hW0
  set ω := ω0 + 2 ^ (L - 8) * W0 with hω
  have hLw : Lwin Q R = L + R + c := by unfold Lwin; unfold Ssync at hL; omega
  have hX'lt : X' < 2 ^ (R + c + 2) := Nat.mod_lt _ (by positivity)
  have hW0lt : W0 < 2 ^ (R + c + 8) := by
    rw [hW0, show 2 ^ (R + c + 8) = 64 * 2 ^ (R + c + 2) by rw [pow_add]; ring]; omega
  have hωlt : ω < 2 ^ Lwin Q R := by
    rw [hLw, show L + R + c = (L - 8) + (R + c + 8) by omega, pow_add]
    have : 2 ^ (L - 8) * W0 + 2 ^ (L - 8) ≤ 2 ^ (L - 8) * 2 ^ (R + c + 8) := by
      rw [← mul_add_one]; exact Nat.mul_le_mul_left _ hW0lt
    omega
  have hx1 : 1 ≤ x := le_trans Nat.one_le_two_pow hx
  have hp4 : x % 4 < 4 := Nat.mod_lt _ (by norm_num)
  set y := canon Q R (x % 4) ω with hy
  set e := emu L x with he
  have hyb := canon_lt Q R (x % 4) ω hp4 hωlt
  have hy4 := canon_mod4 Q R (x % 4) ω hp4
  have hyd := canon_div4 Q R (x % 4) ω hp4
  obtain ⟨he4, hhe, hheT, hemu⟩ := emu_spec L x (by omega) hx1
  -- quotients of y
  have yq : y / 2 ^ (L - 6) = W0 + 2 ^ (R + c + 10) := by
    rw [show L - 6 = 2 + (L - 8) by omega, pow_add, ← Nat.div_div_eq_div_mul,
      show (2 : ℕ) ^ 2 = 4 by norm_num, hyd, hω, hLw]
    rw [show 2 ^ (L + R + c + 2) = 2 ^ (L - 8) * 2 ^ (R + c + 10) by
      rw [← pow_add]; congr 1; omega]
    rw [show ω0 + 2 ^ (L - 8) * W0 + 2 ^ (L - 8) * 2 ^ (R + c + 10) =
      ω0 + 2 ^ (L - 8) * (W0 + 2 ^ (R + c + 10)) by ring]
    rw [Nat.add_mul_div_left _ _ (by positivity), Nat.div_eq_of_lt hω0, zero_add]
  -- quotients of e
  obtain ⟨M, hM⟩ : ∃ M, L = M + 8 := ⟨L - 8, by omega⟩
  have eq6 : e / 2 ^ (L - 6) = 64 * x + 63 := by
    rw [he, emu, hM, show M + 8 - 6 = M + 2 by omega]
    apply div_of_eq _ _ _ (2 ^ (M + 2) - 4 + x % 4)
    · have e1 : 2 ^ (M + 8) = 64 * 2 ^ (M + 2) := by rw [show M + 8 = 6 + (M + 2) by omega, pow_add]; norm_num
      rw [e1]
      have : 4 ≤ 2 ^ (M + 2) := by rw [pow_add]; have := Nat.one_le_two_pow (n := M); omega
      zify [this, show 4 ≤ 64 * 2 ^ (M + 2) by omega]; ring
    · have : 4 ≤ 2 ^ (M + 2) := by rw [pow_add]; have := Nat.one_le_two_pow (n := M); omega
      omega
  have y64 : y / 2 ^ (L - 6) % 64 = 63 := by
    rw [yq, hW0, show 2 ^ (R + c + 10) = 64 * 2 ^ (R + c + 4) by rw [show R + c + 10 = 6 + (R + c + 4) by ring, pow_add]; norm_num]
    omega
  have e64 : e / 2 ^ (L - 6) % 64 = 63 := by rw [eq6]; omega
  obtain ⟨cy, cyT⟩ := ones6 y (L - 6) y64
  obtain ⟨ce, ceT⟩ := ones6 e (L - 6) e64
  set K := R + c + 6 with hK
  have hW : y / 2 ^ (L - 6 + 3 - 1) % 2 ^ K = e / 2 ^ (L - 6 + 3 - 1) % 2 ^ K := by
    have q1 : y / 2 ^ (L - 6 + 3 - 1) = 15 + 16 * X' + 2 ^ (R + c + 8) := by
      rw [show L - 6 + 3 - 1 = (L - 6) + 2 by omega, pow_add, ← Nat.div_div_eq_div_mul, yq, hW0,
        show 2 ^ (R + c + 10) = 4 * 2 ^ (R + c + 8) by rw [show R + c + 10 = 2 + (R + c + 8) by ring, pow_add]; norm_num]
      omega
    have q2 : e / 2 ^ (L - 6 + 3 - 1) = 16 * x + 15 := by
      rw [show L - 6 + 3 - 1 = (L - 6) + 2 by omega, pow_add, ← Nat.div_div_eq_div_mul, eq6]
      omega
    rw [q1, q2]
    have hxm : x % 2 ^ (R + c + 2) = X' := rfl
    have h16 : (16 * x + 15) % 2 ^ K = (15 + 16 * X') % 2 ^ K := by
      have hK16 : 2 ^ K = 16 * 2 ^ (R + c + 2) := by
        rw [show K = 4 + (R + c + 2) by ring, pow_add]; norm_num
      have hmd := Nat.mod_add_div x (2 ^ (R + c + 2))
      have : 16 * x + 15 = (15 + 16 * X') + 2 ^ K * (x / 2 ^ (R + c + 2)) := by
        rw [hK16, mul_assoc, hX']; omega
      rw [this, Nat.add_mul_mod_self_left]
    rw [h16, show 2 ^ (R + c + 8) = 2 ^ K * 4 by
      rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_add]]
    simp
  obtain ⟨hpy, hpyT⟩ := par_of_mod4 y e (by rw [hy4, he4])
  have hhy := lt_h_of_le y _ hyb.1
  have hhyT := h_le_T y (le_trans Nat.one_le_two_pow hyb.1)
  have hhx := lt_h_of_le x _ hx
  have hhxT := h_le_T x hx1
  rw [← he] at hhe hheT
  have key := colPattern_agree R y e (L - 6 + 3) (L - 6 + 3) K (L + c) (by omega) (by omega)
    hpy hpyT hW (fun _ => by rw [cy, ce]) (fun _ => by rw [cyT, ceT]) (by omega) (by omega)
    (fun i hi => by constructor <;> constructor <;> intro hh <;> omega)
  have hsc : Ssync Q R + 2 = L + c := by omega
  unfold Phi
  rw [hsc, key, show L + c + (L - 6 + 3) - (L - 6 + 3) = L + 1 + R + (c - R - 1) by omega, hemu]
  congr 1; omega

theorem mu_ge_freq (Q R x c : ℕ) (f : Pattern R → ℝ) (hc : R + 1 ≤ c)
    (hx : 2 ^ (c + R + 3) ≤ x) (hS : c + 6 ≤ Ssync Q R)
    (hf : ∀ ω, 0 ≤ f (Phi Q R (x % 4) ω)) :
    f (colPattern R x c) ≤ 2 ^ (R + c + 8) * mu Q R (x % 4) f := by
  set L := Ssync Q R + 2 - c with hL
  have hLw : Lwin Q R = (L - 8) + (R + c + 8) := by unfold Lwin; unfold Ssync at hL; omega
  set W0 := 63 + 64 * (x % 2 ^ (R + c + 2))
  have hW0lt : W0 < 2 ^ (R + c + 8) := by
    have : x % 2 ^ (R + c + 2) < 2 ^ (R + c + 2) := Nat.mod_lt _ (by positivity)
    rw [show 2 ^ (R + c + 8) = 64 * 2 ^ (R + c + 2) by rw [pow_add]; ring]; omega
  have hpos : (0 : ℝ) < 2 ^ (L - 8) := by positivity
  have hsum : ∑ k ∈ Finset.range (2 ^ (L - 8)), f (Phi Q R (x % 4) (W0 * 2 ^ (L - 8) + k)) =
      2 ^ (L - 8) * f (colPattern R x c) := by
    rw [Finset.sum_congr rfl (fun k hk => by
      rw [show W0 * 2 ^ (L - 8) + k = k + 2 ^ (L - 8) * W0 by ring,
        freq_pattern Q R x c k hc hx hS (Finset.mem_range.mp hk)])]
    simp
  have hle : ∑ k ∈ Finset.range (2 ^ (L - 8)), f (Phi Q R (x % 4) (W0 * 2 ^ (L - 8) + k)) ≤
      ∑ m ∈ Finset.range (2 ^ (R + c + 8)), ∑ k ∈ Finset.range (2 ^ (L - 8)),
        f (Phi Q R (x % 4) (m * 2 ^ (L - 8) + k)) :=
    Finset.single_le_sum (f := fun m => ∑ k ∈ Finset.range (2 ^ (L - 8)),
        f (Phi Q R (x % 4) (m * 2 ^ (L - 8) + k)))
      (fun m _ => Finset.sum_nonneg (fun k _ => hf _)) (Finset.mem_range.mpr hW0lt)
  have hbig : (2 : ℝ) ^ (L - 8) * f (colPattern R x c) ≤
      ∑ ω ∈ Finset.range (2 ^ Lwin Q R), f (Phi Q R (x % 4) ω) := by
    rw [show 2 ^ Lwin Q R = 2 ^ (R + c + 8) * 2 ^ (L - 8) by rw [hLw, pow_add, mul_comm],
      sum_range_blocks]
    rw [← hsum]; exact hle
  unfold mu
  have h2 : (2 : ℝ) ^ Lwin Q R = 2 ^ (L - 8) * 2 ^ (R + c + 8) := by rw [hLw, pow_add]
  rw [h2, mul_div_assoc', le_div_iff₀ (by positivity)]
  have := mul_le_mul_of_nonneg_left hbig (by positivity : (0 : ℝ) ≤ 2 ^ (R + c + 8))
  linarith

/-! Window sums over arithmetic families -/

theorem sum_mod_bij (A' e n : ℕ) (hA : A' % 2 = 1) (G : ℕ → ℝ) :
    ∑ k ∈ Finset.range (2 ^ n), G ((A' * k + e) % 2 ^ n) = ∑ v ∈ Finset.range (2 ^ n), G v := by
  set φ : ℕ → ℕ := fun k => (A' * k + e) % 2 ^ n
  have hcop : Nat.gcd (2 ^ n) A' = 1 := by
    have : Nat.Coprime 2 A' := Nat.coprime_two_left.mpr (by rw [Nat.odd_iff]; exact hA)
    exact Nat.Coprime.pow_left n this
  have hinj : Set.InjOn φ (Finset.range (2 ^ n) : Set ℕ) := by
    intro k1 hk1 k2 hk2 h12
    have hk1' := Finset.mem_range.mp hk1
    have hk2' := Finset.mem_range.mp hk2
    have : A' * k1 + e ≡ A' * k2 + e [MOD 2 ^ n] := h12
    have := Nat.ModEq.cancel_left_of_coprime hcop (Nat.ModEq.add_right_cancel' e this)
    unfold Nat.ModEq at this
    rwa [Nat.mod_eq_of_lt hk1', Nat.mod_eq_of_lt hk2'] at this
  have himg : (Finset.range (2 ^ n)).image φ = Finset.range (2 ^ n) := by
    apply Finset.eq_of_subset_of_card_le
    · intro v hv
      obtain ⟨k, -, rfl⟩ := Finset.mem_image.mp hv
      exact Finset.mem_range.mpr (Nat.mod_lt _ (by positivity))
    · rw [Finset.card_image_of_injOn hinj]
  conv_rhs => rw [← himg]
  rw [Finset.sum_image hinj]

theorem exact_win_sum (Q R a A' e d0 N c : ℕ) (g : ℕ → ℝ) (hA : A' % 2 = 1)
    (hd0 : d0 < 2 ^ a) (hca : a + Ssync Q R ≤ c) (hN : c - Ssync Q R - a + Lwin Q R ≤ N) :
    ∑ z ∈ Finset.range (2 ^ N), g (win Q R c (2 ^ a * (A' * z + e) + d0)) =
      2 ^ (N - Lwin Q R) * ∑ ω ∈ Finset.range (2 ^ Lwin Q R), g ω := by
  set t' := c - Ssync Q R - a with ht'
  set n := t' + Lwin Q R with hn
  have step1 : ∀ z, win Q R c (2 ^ a * (A' * z + e) + d0) = (A' * z + e) % 2 ^ n / 2 ^ t' := by
    intro z
    unfold win
    rw [show c - Ssync Q R = a + t' by omega, pow_add, ← Nat.div_div_eq_div_mul,
      show (2 ^ a * (A' * z + e) + d0) / 2 ^ a = A' * z + e by
        rw [add_comm, Nat.add_mul_div_left _ _ (by positivity), Nat.div_eq_of_lt hd0, zero_add],
      div_mod_eq_mod_div]
  simp only [step1]
  rw [show 2 ^ N = 2 ^ (N - n) * 2 ^ n by rw [← pow_add]; congr 1; omega, sum_range_blocks]
  have step2 : ∀ m, ∑ k ∈ Finset.range (2 ^ n), g ((A' * (m * 2 ^ n + k) + e) % 2 ^ n / 2 ^ t') =
      ∑ k ∈ Finset.range (2 ^ n), g ((A' * k + e) % 2 ^ n / 2 ^ t') := by
    intro m
    refine Finset.sum_congr rfl (fun k _ => ?_)
    rw [show A' * (m * 2 ^ n + k) + e = (A' * k + e) + 2 ^ n * (A' * m) by ring,
      Nat.add_mul_mod_self_left]
  simp only [step2, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  rw [sum_mod_bij A' e n hA (fun v => g (v / 2 ^ t')),
    show 2 ^ n = 2 ^ Lwin Q R * 2 ^ t' by rw [← pow_add]; congr 1; omega, sum_range_blocks]
  have step3 : ∀ ω, ∑ k ∈ Finset.range (2 ^ t'), g ((ω * 2 ^ t' + k) / 2 ^ t') = 2 ^ t' * g ω := by
    intro ω
    rw [Finset.sum_congr rfl (fun k hk => by
      rw [show (ω * 2 ^ t' + k) / 2 ^ t' = ω by
        rw [add_comm, Nat.add_mul_div_right _ _ (by positivity),
          Nat.div_eq_of_lt (Finset.mem_range.mp hk), zero_add]])]
    simp
  simp only [step3, ← Finset.mul_sum]
  push_cast
  rw [← mul_assoc, ← pow_add, show N - n + t' = N - Lwin Q R by omega]

/-- AP sampling against interval sums, for a weight read from aligned blocks. -/
theorem ap_vs_interval (P A d Z : ℕ) (W : ℕ → ℝ) (G : ℝ) (hP : 1 ≤ P) (hA : 1 ≤ A)
    (hW : ∀ y, |W y| ≤ G) (hblk : ∀ y y', y / P = y' / P → W y = W y') :
    |(A : ℝ) * ∑ z ∈ Finset.range Z, W (A * z + d) -
        ∑ i ∈ Finset.range (Z * A), W (d + i)| ≤ 2 * G * A * ((A * Z : ℝ) / P + 1) := by
  have hG : 0 ≤ G := le_trans (abs_nonneg _) (hW 0)
  rw [sum_range_blocks, Finset.mul_sum, ← Finset.sum_sub_distrib]
  set f : ℕ → ℝ := fun z => (((A * z + d) / P : ℕ) : ℝ)
  have hz : ∀ z, |(A : ℝ) * W (A * z + d) - ∑ j ∈ Finset.range A, W (d + (z * A + j))| ≤
      2 * G * A * (f (z + 1) - f z) := by
    intro z
    have hmono : (A * z + d) / P ≤ (A * (z + 1) + d) / P := Nat.div_le_div_right (by nlinarith)
    by_cases hsame : (A * (z + 1) + d) / P = (A * z + d) / P
    · have : ∀ j ∈ Finset.range A, W (d + (z * A + j)) = W (A * z + d) := by
        intro j hj
        have hj' := Finset.mem_range.mp hj
        apply hblk
        have h1 : (A * z + d) / P ≤ (d + (z * A + j)) / P := Nat.div_le_div_right (by nlinarith)
        have h2 : (d + (z * A + j)) / P ≤ (A * (z + 1) + d) / P := Nat.div_le_div_right (by nlinarith)
        omega
      rw [Finset.sum_congr rfl this]
      simp only [f, hsame, sub_self, mul_zero, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
      simp
    · have h1 : f z + 1 ≤ f (z + 1) := by
        simp only [f]; exact_mod_cast (by omega : (A * z + d) / P + 1 ≤ (A * (z + 1) + d) / P)
      have hsum : |∑ j ∈ Finset.range A, W (d + (z * A + j))| ≤ A * G := by
        refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
        refine le_trans (Finset.sum_le_sum (fun j _ => hW _)) ?_
        simp
      have : |(A : ℝ) * W (A * z + d)| ≤ A * G := by
        rw [abs_mul, Nat.abs_cast]; exact mul_le_mul_of_nonneg_left (hW _) (by positivity)
      have hA0 : (0 : ℝ) ≤ A := by positivity
      calc _ ≤ |(A : ℝ) * W (A * z + d)| + |∑ j ∈ Finset.range A, W (d + (z * A + j))| :=
            abs_sub _ _
        _ ≤ 2 * G * A := by linarith
        _ ≤ 2 * G * A * (f (z + 1) - f z) := by
            have : 0 ≤ 2 * G * A := by positivity
            nlinarith
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
  refine le_trans (Finset.sum_le_sum (fun z _ => hz z)) ?_
  rw [← Finset.mul_sum, Finset.sum_range_sub]
  have hPr : (0 : ℝ) < P := by exact_mod_cast hP
  have e1 : f Z ≤ ((A * Z + d : ℕ) : ℝ) / P := by simp only [f]; exact Nat.cast_div_le
  have e2 : ((d : ℕ) : ℝ) / P - 1 ≤ f 0 := by
    simp only [f, mul_zero, zero_add]
    have := Nat.lt_div_mul_add (a := d) hP
    rw [div_sub_one (ne_of_gt hPr), div_le_iff₀ hPr]
    have : (d : ℝ) < ((d / P : ℕ) : ℝ) * P + P := by exact_mod_cast this
    linarith
  have : f Z - f 0 ≤ (A * Z : ℝ) / P + 1 := by
    have : ((A * Z + d : ℕ) : ℝ) / P = (A * Z : ℝ) / P + (d : ℝ) / P := by push_cast; ring
    linarith
  have : 0 ≤ 2 * G * A := by positivity
  nlinarith

/-- Sums of a weight read from aligned blocks and periodic over full periods. -/
theorem periodic_range_sum (P L n : ℕ) (g : ℕ → ℝ) (G : ℝ) (hP : 1 ≤ P)
    (hg : ∀ ω, |g ω| ≤ G) :
    |∑ y ∈ Finset.range n, g (y / P % 2 ^ L) -
        (n : ℝ) / (P * 2 ^ L) * (P * ∑ ω ∈ Finset.range (2 ^ L), g ω)| ≤ 2 * (P * 2 ^ L) * G := by
  have hG : 0 ≤ G := le_trans (abs_nonneg _) (hg 0)
  set M := P * 2 ^ L with hM
  have hMpos : 1 ≤ M := by rw [hM]; exact le_trans hP (Nat.le_mul_of_pos_right _ (by positivity))
  set q := n / M
  have hper : ∑ k ∈ Finset.range M, g (k / P % 2 ^ L) = P * ∑ ω ∈ Finset.range (2 ^ L), g ω := by
    rw [hM, mul_comm, sum_range_blocks, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun ω hω => ?_)
    rw [Finset.sum_congr rfl (fun j hj => by
      rw [show (ω * P + j) / P % 2 ^ L = ω by
        rw [add_comm, Nat.add_mul_div_right _ _ (by omega), Nat.div_eq_of_lt (Finset.mem_range.mp hj),
          zero_add, Nat.mod_eq_of_lt (Finset.mem_range.mp hω)]])]
    simp
  have hsplit := Finset.sum_range_add_sum_Ico (fun y => g (y / P % 2 ^ L))
    (show q * M ≤ n from Nat.div_mul_le_self n M)
  rw [← hsplit, sum_range_blocks]
  have hfull : ∀ m, ∑ k ∈ Finset.range M, g ((m * M + k) / P % 2 ^ L) =
      ∑ k ∈ Finset.range M, g (k / P % 2 ^ L) := by
    intro m
    refine Finset.sum_congr rfl (fun k _ => ?_)
    rw [hM, show m * (P * 2 ^ L) + k = k + P * (m * 2 ^ L) by ring,
      Nat.add_mul_div_left _ _ (by omega), mul_comm (m) (2 ^ L), Nat.add_mul_mod_self_left]
  simp only [hfull, Finset.sum_const, Finset.card_range, nsmul_eq_mul, hper]
  have hrest : |∑ y ∈ Finset.Ico (q * M) n, g (y / P % 2 ^ L)| ≤ M * G := by
    refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
    refine le_trans (Finset.sum_le_sum (fun y _ => hg _)) ?_
    simp only [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul]
    have : n - q * M ≤ M := by
      have := Nat.lt_div_mul_add (a := n) hMpos
      rw [← show q = n / M from rfl] at this; omega
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast this) hG
  have hSg : |∑ ω ∈ Finset.range (2 ^ L), g ω| ≤ 2 ^ L * G := by
    refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
    refine le_trans (Finset.sum_le_sum (fun y _ => hg _)) ?_
    simp
  have hMr : (0 : ℝ) < M := by exact_mod_cast hMpos
  have hq1 : (q : ℝ) ≤ n / M := by exact Nat.cast_div_le
  have hq2 : (n : ℝ) / M - 1 ≤ q := by
    have := Nat.lt_div_mul_add (a := n) hMpos
    rw [div_sub_one (ne_of_gt hMr), div_le_iff₀ hMr]
    have : (n : ℝ) < (q : ℝ) * M + M := by exact_mod_cast this
    linarith
  have hMcast : ((M : ℕ) : ℝ) = (P : ℝ) * 2 ^ L := by rw [hM]; push_cast; ring
  rw [← hMcast]
  set S := ∑ ω ∈ Finset.range (2 ^ L), g ω
  have hPS : |(P : ℝ) * S| ≤ M * G := by
    rw [abs_mul, Nat.abs_cast, hMcast, mul_assoc]
    exact mul_le_mul_of_nonneg_left hSg (by positivity)
  have hdiff : |((q : ℝ) - n / M) * (P * S)| ≤ M * G := by
    rw [abs_mul]
    have : |(q : ℝ) - n / M| ≤ 1 := by rw [abs_le]; constructor <;> linarith
    calc |(q : ℝ) - n / M| * |(P : ℝ) * S| ≤ 1 * (M * G) :=
          mul_le_mul this hPS (abs_nonneg _) (by norm_num)
      _ = M * G := one_mul _
  calc |(q : ℝ) * (P * S) + ∑ y ∈ Finset.Ico (q * M) n, g (y / P % 2 ^ L) - n / M * (P * S)|
      = |((q : ℝ) - n / M) * (P * S) + ∑ y ∈ Finset.Ico (q * M) n, g (y / P % 2 ^ L)| := by
        congr 1; ring
    _ ≤ |((q : ℝ) - n / M) * (P * S)| + |∑ y ∈ Finset.Ico (q * M) n, g (y / P % 2 ^ L)| :=
        abs_add_le _ _
    _ ≤ 2 * M * G := by linarith

theorem ap_win_sum (Q R c A d Z : ℕ) (g : ℕ → ℝ) (G : ℝ) (hg : ∀ ω, |g ω| ≤ G) (hA : 1 ≤ A) :
    |∑ z ∈ Finset.range Z, g (win Q R c (A * z + d)) -
        (Z : ℝ) / 2 ^ Lwin Q R * ∑ ω ∈ Finset.range (2 ^ Lwin Q R), g ω| ≤
      G * (4 * 2 ^ (c - Ssync Q R + Lwin Q R) / A + 2 * A * Z / 2 ^ (c - Ssync Q R) + 2) := by
  set P := 2 ^ (c - Ssync Q R) with hP
  set L := Lwin Q R
  have hP1 : 1 ≤ P := Nat.one_le_two_pow
  have hG : 0 ≤ G := le_trans (abs_nonneg _) (hg 0)
  set W : ℕ → ℝ := fun y => g (y / P % 2 ^ L)
  have h1 := ap_vs_interval P A d Z W G hP1 hA (fun y => hg _) (fun y y' h => by simp only [W, h])
  have hint : ∑ i ∈ Finset.range (Z * A), W (d + i) =
      ∑ y ∈ Finset.range (d + Z * A), W y - ∑ y ∈ Finset.range d, W y := by
    rw [Finset.sum_range_add]; ring
  have h2 := periodic_range_sum P L (d + Z * A) g G hP1 hg
  have h3 := periodic_range_sum P L d g G hP1 hg
  set S := ∑ ω ∈ Finset.range (2 ^ L), g ω
  have hAr : (0 : ℝ) < A := by exact_mod_cast hA
  have hPr : (0 : ℝ) < P := by exact_mod_cast hP1
  have hLr : (0 : ℝ) < 2 ^ L := by positivity
  have hkey : ((d + Z * A : ℕ) : ℝ) / (P * 2 ^ L) * (P * S) - (d : ℝ) / (P * 2 ^ L) * (P * S) =
      A * ((Z : ℝ) / 2 ^ L * S) := by
    push_cast; field_simp; ring
  have hint' : |∑ i ∈ Finset.range (Z * A), W (d + i) - A * ((Z : ℝ) / 2 ^ L * S)| ≤
      4 * (P * 2 ^ L) * G := by
    rw [hint, ← hkey]
    have := abs_add_le (∑ y ∈ Finset.range (d + Z * A), W y -
      ((d + Z * A : ℕ) : ℝ) / (P * 2 ^ L) * (P * S))
      (-(∑ y ∈ Finset.range d, W y - (d : ℝ) / (P * 2 ^ L) * (P * S)))
    rw [abs_neg] at this
    calc _ = |(∑ y ∈ Finset.range (d + Z * A), W y -
          ((d + Z * A : ℕ) : ℝ) / (P * 2 ^ L) * (P * S)) +
          -(∑ y ∈ Finset.range d, W y - (d : ℝ) / (P * 2 ^ L) * (P * S))| := by congr 1; ring
      _ ≤ _ := this
      _ ≤ _ := by simp only [W] at h2 h3 ⊢; linarith
  have htot : |(A : ℝ) * (∑ z ∈ Finset.range Z, W (A * z + d) - (Z : ℝ) / 2 ^ L * S)| ≤
      2 * G * A * ((A * Z : ℝ) / P + 1) + 4 * (P * 2 ^ L) * G := by
    calc _ = |((A : ℝ) * ∑ z ∈ Finset.range Z, W (A * z + d) -
            ∑ i ∈ Finset.range (Z * A), W (d + i)) +
          (∑ i ∈ Finset.range (Z * A), W (d + i) - A * ((Z : ℝ) / 2 ^ L * S))| := by
          congr 1; ring
      _ ≤ _ := abs_add_le _ _
      _ ≤ _ := by linarith
  rw [abs_mul, abs_of_pos hAr] at htot
  have : |∑ z ∈ Finset.range Z, W (A * z + d) - (Z : ℝ) / 2 ^ L * S| ≤
      (2 * G * A * ((A * Z : ℝ) / P + 1) + 4 * (P * 2 ^ L) * G) / A := by
    rw [le_div_iff₀ hAr]; linarith
  have e : (2 * G * A * ((A * Z : ℝ) / P + 1) + 4 * (P * 2 ^ L) * G) / A =
      G * (4 * ((P : ℝ) * 2 ^ L) / A + 2 * A * Z / P + 2) := by
    field_simp; ring
  rw [e] at this
  have hPL : ((2 : ℝ) ^ (c - Ssync Q R + L)) = (P : ℝ) * 2 ^ L := by rw [hP, pow_add]; push_cast; ring
  rw [hPL]
  have hP' : ((2 : ℝ) ^ (c - Ssync Q R)) = (P : ℝ) := by rw [hP]; push_cast; ring
  rw [hP']
  exact this

/-- The column average: actual patterns against window patterns. -/
theorem col_avg (Q R p c Z : ℕ) (y : ℕ → ℕ) (f : Pattern R → ℝ) (F : ℝ)
    (hy4 : ∀ z < Z, y z % 4 = p) (hc : Ssync Q R + 2 ≤ c)
    (hlong : ∀ z < Z, 2 ^ (c + R + 3) ≤ y z)
    (hfΦ : ∀ ω, 0 ≤ f (Phi Q R p ω) ∧ f (Phi Q R p ω) ≤ F)
    (hfy : ∀ z < Z, 0 ≤ f (colPattern R (y z) c) ∧ f (colPattern R (y z) c) ≤ F) :
    |∑ z ∈ Finset.range Z, f (colPattern R (y z) c) -
        ∑ z ∈ Finset.range Z, f (Phi Q R p (win Q R c (y z)))| ≤
      F * ∑ z ∈ Finset.range Z, badc Q (win Q R c (y z)) := by
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) (Finset.sum_le_sum (fun z hz => ?_))
  have hz' := Finset.mem_range.mp hz
  unfold badc
  by_cases hg : good Q (win Q R c (y z))
  · rw [window_pattern Q R p (y z) c (hy4 z hz') hc (hlong z hz') hg, if_pos hg]; simp
  · rw [if_neg hg, mul_one, abs_le]
    have := hfy z hz'; have := hfΦ (win Q R c (y z))
    constructor <;> linarith

/-! Vanishing of reduced weights from small window means -/

theorem redQ_Phi_nonneg (ρ : ℕ) (w : Pattern ρ → ℝ) (hcyc : CycNonneg ρ w) (Q p ω : ℕ) :
    0 ≤ redQ ρ w (Phi Q (ρ + 3) p ω) := by
  unfold Phi
  rw [← red_eq_redQ]
  apply red_nonneg ρ w hcyc _ _ (by unfold Ssync; omega)
  refine le_trans (pow_le_pow_right₀ (by norm_num) ?_) (show 2 ^ (Lwin Q (ρ + 3) + 4) ≤
    canon Q (ρ + 3) p ω by unfold canon; omega)
  unfold Ssync Lwin; omega

theorem mu_nonneg_redQ (ρ : ℕ) (w : Pattern ρ → ℝ) (hcyc : CycNonneg ρ w) (Q p : ℕ)
    (hp : p < 4) : 0 ≤ mu Q (ρ + 3) p (redQ ρ w) := by
  unfold mu
  apply div_nonneg _ (by positivity)
  exact Finset.sum_nonneg (fun ω _ => redQ_Phi_nonneg ρ w hcyc Q p ω)

theorem vanish (ρ : ℕ) (w : Pattern ρ → ℝ) (hcyc : CycNonneg ρ w)
    (hmu : ∀ p < 4, ∀ ε > 0, ∀ Q0, ∃ Q ≥ Q0, mu Q (ρ + 3) p (redQ ρ w) ≤ ε)
    (x c : ℕ) (hc : ρ + 4 ≤ c) (hx : 2 ^ (c + ρ + 6) ≤ x) : red ρ w x c = 0 := by
  apply le_antisymm _ (red_nonneg ρ w hcyc x c (by omega)
    (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx))
  apply le_of_forall_pos_le_add
  intro ε hε
  have hK : (0 : ℝ) < 2 ^ (ρ + 3 + c + 8) := by positivity
  obtain ⟨Q, hQ, hmuQ⟩ := hmu (x % 4) (Nat.mod_lt _ (by norm_num)) (ε / 2 ^ (ρ + 3 + c + 8))
    (div_pos hε hK) (c + 6)
  have := mu_ge_freq Q (ρ + 3) x c (redQ ρ w) (by omega)
    (by rw [show c + (ρ + 3) + 3 = c + ρ + 6 by ring]; exact hx) (by unfold Ssync; omega)
    (fun ω => redQ_Phi_nonneg ρ w hcyc Q (x % 4) ω)
  rw [red_eq_redQ]
  have h2 : 2 ^ (ρ + 3 + c + 8) * mu Q (ρ + 3) (x % 4) (redQ ρ w) ≤ ε := by
    rw [le_div_iff₀ hK] at hmuQ; linarith
  linarith

/-! The all-ones region -/

theorem ones_div (n u k : ℕ) (huk : u + k ≤ n) : (2 ^ n - 1) / 2 ^ u % 2 ^ k = 2 ^ k - 1 := by
  apply Nat.eq_of_testBit_eq
  intro j
  rw [Nat.testBit_mod_two_pow, Nat.testBit_div_two_pow, Nat.testBit_two_pow_sub_one,
    Nat.testBit_two_pow_sub_one]
  by_cases hj : j < k
  · simp [hj, show j + u < n by omega]
  · simp [hj]

def qOnes (R : ℕ) : Pattern R := colPattern R (2 ^ (2 * R + 10) - 1) (R + 3)

theorem ones_pattern (R x n i : ℕ) (hn : x % 2 ^ n = 2 ^ n - 1) (hi : R + 3 ≤ i)
    (hin : i + R + 3 ≤ n) (hx : 2 ^ (i + R + 4) ≤ x) :
    colPattern R x i = qOnes R := by
  set O := 2 ^ (2 * R + 10) - 1 with hO
  have hO1 : 1 ≤ 2 ^ (2 * R + 10) := Nat.one_le_two_pow
  have hxq : ∀ u k, u + k ≤ n → x / 2 ^ u % 2 ^ k = 2 ^ k - 1 := by
    intro u k huk
    rw [div_mod_sub x u k n huk, hn]; exact ones_div n u k huk
  have hOq : ∀ u k, u + k ≤ 2 * R + 10 → O / 2 ^ u % 2 ^ k = 2 ^ k - 1 := by
    intro u k huk; exact ones_div _ u k huk
  have x64 : x / 2 ^ (i - R - 3) % 64 = 63 := by
    have := hxq (i - R - 3) 6 (by omega); simpa using this
  have O64 : O / 2 ^ 0 % 64 = 63 := by
    have := hOq 0 6 (by omega); simpa using this
  obtain ⟨cx, cxT⟩ := ones6 x (i - R - 3) x64
  obtain ⟨cO, cOT⟩ := ones6 O 0 O64
  have hx4 : x % 4 = 3 := by
    have := hxq 0 2 (by omega); simpa using this
  have hO4 : O % 4 = 3 := by
    have := hOq 0 2 (by omega); simpa using this
  obtain ⟨hp, hpT⟩ := par_of_mod4 x O (by rw [hx4, hO4])
  have hW : x / 2 ^ (i - R - 3 + 3 - 1) % 2 ^ (2 * R + 3) = O / 2 ^ (0 + 3 - 1) % 2 ^ (2 * R + 3) := by
    rw [hxq _ _ (by omega), hOq _ _ (by omega)]
  have hhx := lt_h_of_le x _ hx
  have hhxT := h_le_T x (le_trans Nat.one_le_two_pow hx)
  have hOb : 2 ^ (2 * R + 9) ≤ O := by
    rw [hO, show 2 ^ (2 * R + 10) = 2 * 2 ^ (2 * R + 9) by rw [pow_succ]; ring]
    have := Nat.one_le_two_pow (n := 2 * R + 9); omega
  have hhO := lt_h_of_le O _ hOb
  have hhOT := h_le_T O (le_trans Nat.one_le_two_pow hOb)
  have := colPattern_agree R x O (i - R - 3 + 3) (0 + 3) (2 * R + 3) i (by omega) (by omega)
    hp hpT hW (fun _ => by rw [cx, cO]) (fun _ => by rw [cxT, cOT]) (by omega) (by omega)
    (fun j hj => by constructor <;> constructor <;> intro hh <;> omega)
  rw [this]; unfold qOnes; congr 1; omega

/-! Orbit segments and family sums -/

theorem law_apply (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (B C : ℝ)
    (hAD : AlmostDecrease r a b X B C) (M x K0 : ℕ) (hM : 1 ≤ M) (hK0 : X ≤ K0) (hK1 : 1 ≤ K0)
    (hx : ∀ j, j ≤ M → K0 ≤ collatzT^[j] x) :
    energy r a b (collatzT^[M] x) ≤ energy r a b x + B + C * M / K0 := by
  have hx0 : 0 < x := by have := hx 0 (by omega); simp at this; omega
  have h := hAD.2.2 M hM x hx0 (fun j hj => le_trans hK0 (hx j hj))
  have hK : (0 : ℝ) < K0 := by exact_mod_cast hK1
  have hs : ∑ j ∈ (Finset.range M).filter (fun j => collatzT^[j] x % 2 = 1),
      1 / (collatzT^[j] x : ℝ) ≤ M / K0 := by
    calc _ ≤ ∑ j ∈ Finset.range M, 1 / (collatzT^[j] x : ℝ) :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
            (fun j _ _ => by positivity)
      _ ≤ ∑ j ∈ Finset.range M, 1 / (K0 : ℝ) := Finset.sum_le_sum (fun j hj => by
          apply one_div_le_one_div_of_le hK
          exact_mod_cast hx j (by have := Finset.mem_range.mp hj; omega))
      _ = M / K0 := by simp [div_eq_mul_inv]
  have hC := hAD.2.1
  have : C * ∑ j ∈ (Finset.range M).filter (fun j => collatzT^[j] x % 2 = 1),
      1 / (collatzT^[j] x : ℝ) ≤ C * M / K0 := by
    rw [mul_div_assoc]; exact mul_le_mul_of_nonneg_left hs hC
  linarith

theorem T_iter_odd (m w : ℕ) (hw : 1 ≤ w) :
    collatzT^[m] (2 ^ m * w - 1) = 3 ^ m * w - 1 := by
  induction m generalizing w with
  | zero => simp
  | succ m ih =>
    have hpos : 1 ≤ 2 ^ (m + 1) * w := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have hodd : (2 ^ (m + 1) * w - 1) % 2 = 1 := by
      have : 2 ∣ 2 ^ (m + 1) * w := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) w
      omega
    rw [Function.iterate_succ_apply, collatzT_of_odd hodd]
    have h1 : (3 * (2 ^ (m + 1) * w - 1) + 1) / 2 = 2 ^ m * (3 * w) - 1 := by
      have e1 : 2 ^ (m + 1) * w = 2 * (2 ^ m * w) := by ring
      have e2 : 2 ^ m * (3 * w) = 3 * (2 ^ m * w) := by ring
      have h2 : 1 ≤ 2 ^ m * w := Nat.one_le_iff_ne_zero.mpr (by positivity)
      rw [e1, e2]
      omega
    rw [h1, ih (3 * w) (by omega)]
    ring_nf

theorem T_iter_odd_mid (m w j : ℕ) (hj : j ≤ m) (hw : 1 ≤ w) :
    collatzT^[j] (2 ^ m * w - 1) = 3 ^ j * (2 ^ (m - j) * w) - 1 := by
  rw [show 2 ^ m * w = 2 ^ j * (2 ^ (m - j) * w) by
    rw [← mul_assoc, ← pow_add]; congr 2; omega]
  exact T_iter_odd j _ (Nat.one_le_iff_ne_zero.mpr (by positivity))

theorem sum_swap (Z : ℕ) (α β : ℕ) (g : ℕ → ℕ → ℝ) :
    ∑ z ∈ Finset.range Z, ∑ i ∈ Finset.Ico α β, g z i =
      ∑ i ∈ Finset.Ico α β, ∑ z ∈ Finset.range Z, g z i := Finset.sum_comm

/-- Exactly uniform columns of an arithmetic family. -/
theorem fam_exact (Q R a A' e d0 N p : ℕ) (f : Pattern R → ℝ) (F : ℝ) (φ : ℕ → ℝ) (α β : ℕ)
    (hA : A' % 2 = 1) (hd0 : d0 < 2 ^ a) (ha : 2 ≤ a)
    (hcls : ∀ z < 2 ^ N, (2 ^ a * (A' * z + e) + d0) % 4 = p)
    (hα : a + Ssync Q R ≤ α) (hβ : β - Ssync Q R - a + Lwin Q R ≤ N + 1)
    (hlong : ∀ z < 2 ^ N, 2 ^ (β + R + 2) ≤ 2 ^ a * (A' * z + e) + d0)
    (hfΦ : ∀ ω, 0 ≤ f (Phi Q R p ω) ∧ f (Phi Q R p ω) ≤ F)
    (hfy : ∀ z < 2 ^ N, ∀ i, α ≤ i → i < β →
      0 ≤ f (colPattern R (2 ^ a * (A' * z + e) + d0) i) ∧
        f (colPattern R (2 ^ a * (A' * z + e) + d0) i) ≤ F)
    (hφ : ∀ i, 0 ≤ φ i) :
    |∑ z ∈ Finset.range (2 ^ N), ∑ i ∈ Finset.Ico α β,
        φ i * f (colPattern R (2 ^ a * (A' * z + e) + d0) i) -
      2 ^ N * mu Q R p f * ∑ i ∈ Finset.Ico α β, φ i| ≤
      F * 2 ^ N * beta Q R * ∑ i ∈ Finset.Ico α β, φ i := by
  rw [sum_swap, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) (Finset.sum_le_sum (fun i hi => ?_))
  obtain ⟨hi1, hi2⟩ := Finset.mem_Ico.mp hi
  have hca := col_avg Q R p i (2 ^ N) (fun z => 2 ^ a * (A' * z + e) + d0) f F hcls (by omega)
    (fun z hz => le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) (hlong z hz)) hfΦ
    (fun z hz => hfy z hz i hi1 hi2)
  have e1 := exact_win_sum Q R a A' e d0 N i (fun ω => f (Phi Q R p ω)) hA hd0 (by omega) (by omega)
  have e2 := exact_win_sum Q R a A' e d0 N i (fun ω => badc Q ω) hA hd0 (by omega) (by omega)
  have hLN : Lwin Q R ≤ N := by omega
  have hpow : (2 : ℝ) ^ (N - Lwin Q R) * 2 ^ Lwin Q R = 2 ^ N := by
    rw [← pow_add]; congr 1; omega
  have hm : ∑ z ∈ Finset.range (2 ^ N), f (Phi Q R p (win Q R i (2 ^ a * (A' * z + e) + d0))) =
      2 ^ N * mu Q R p f := by
    rw [e1]; unfold mu; rw [← hpow]; field_simp
  have hb : ∑ z ∈ Finset.range (2 ^ N), badc Q (win Q R i (2 ^ a * (A' * z + e) + d0)) =
      2 ^ N * beta Q R := by
    rw [e2]; unfold beta; rw [← hpow]; field_simp
  beta_reduce at hca
  rw [hm, hb] at hca
  have key : |∑ z ∈ Finset.range (2 ^ N), φ i * f (colPattern R (2 ^ a * (A' * z + e) + d0) i) -
      2 ^ N * mu Q R p f * φ i| = φ i * |∑ z ∈ Finset.range (2 ^ N),
        f (colPattern R (2 ^ a * (A' * z + e) + d0) i) - 2 ^ N * mu Q R p f| := by
    rw [← Finset.mul_sum, ← abs_of_nonneg (hφ i), ← abs_mul, abs_of_nonneg (hφ i)]
    congr 1; ring
  rw [key]
  have := mul_le_mul_of_nonneg_left hca (hφ i)
  calc _ ≤ _ := this
    _ = _ := by ring

/-- The window error of an arithmetic family at one column. -/
noncomputable def apErr (Q R i A Z : ℕ) : ℝ :=
  4 * 2 ^ (i - Ssync Q R + Lwin Q R) / A + 2 * A * Z / 2 ^ (i - Ssync Q R) + 2

theorem fam_ap (Q R A d Z p : ℕ) (f : Pattern R → ℝ) (F : ℝ) (φ : ℕ → ℝ) (α β : ℕ)
    (hA : 1 ≤ A) (hcls : ∀ z < Z, (A * z + d) % 4 = p) (hα : Ssync Q R + 2 ≤ α)
    (hlong : ∀ z < Z, 2 ^ (β + R + 2) ≤ A * z + d)
    (hfΦ : ∀ ω, 0 ≤ f (Phi Q R p ω) ∧ f (Phi Q R p ω) ≤ F)
    (hfy : ∀ z < Z, ∀ i, α ≤ i → i < β →
      0 ≤ f (colPattern R (A * z + d) i) ∧ f (colPattern R (A * z + d) i) ≤ F)
    (hφ : ∀ i, 0 ≤ φ i) :
    |∑ z ∈ Finset.range Z, ∑ i ∈ Finset.Ico α β, φ i * f (colPattern R (A * z + d) i) -
      Z * mu Q R p f * ∑ i ∈ Finset.Ico α β, φ i| ≤
      F * ∑ i ∈ Finset.Ico α β, φ i * (Z * beta Q R + 2 * apErr Q R i A Z) := by
  have hF : 0 ≤ F := le_trans (hfΦ 0).1 (hfΦ 0).2
  rw [sum_swap, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) (Finset.sum_le_sum (fun i hi => ?_))
  obtain ⟨hi1, hi2⟩ := Finset.mem_Ico.mp hi
  have hca := col_avg Q R p i Z (fun z => A * z + d) f F hcls (by omega)
    (fun z hz => le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) (hlong z hz)) hfΦ
    (fun z hz => hfy z hz i hi1 hi2)
  have e1 := ap_win_sum Q R i A d Z (fun ω => f (Phi Q R p ω)) F
    (fun ω => by rw [abs_of_nonneg (hfΦ ω).1]; exact (hfΦ ω).2) hA
  have e2 := ap_win_sum Q R i A d Z (fun ω => badc Q ω) 1
    (fun ω => by rw [abs_of_nonneg (badc_nonneg Q ω)]; exact badc_le_one Q ω) hA
  have hmu : (Z : ℝ) / 2 ^ Lwin Q R * ∑ ω ∈ Finset.range (2 ^ Lwin Q R), f (Phi Q R p ω) =
      Z * mu Q R p f := by unfold mu; ring
  have hbe : (Z : ℝ) / 2 ^ Lwin Q R * ∑ ω ∈ Finset.range (2 ^ Lwin Q R), badc Q ω =
      Z * beta Q R := by unfold beta; ring
  rw [hmu] at e1; rw [hbe] at e2
  beta_reduce at hca e1 e2
  have key : |∑ z ∈ Finset.range Z, φ i * f (colPattern R (A * z + d) i) -
      Z * mu Q R p f * φ i| = φ i * |∑ z ∈ Finset.range Z,
        f (colPattern R (A * z + d) i) - Z * mu Q R p f| := by
    rw [← Finset.mul_sum, ← abs_of_nonneg (hφ i), ← abs_mul, abs_of_nonneg (hφ i)]
    congr 1; ring
  rw [key]
  set E := apErr Q R i A Z
  have hE : (4 * 2 ^ (i - Ssync Q R + Lwin Q R) / A + 2 * A * Z / 2 ^ (i - Ssync Q R) + 2 : ℝ) = E := rfl
  rw [hE] at e1 e2
  have h1 := abs_sub_le (∑ z ∈ Finset.range Z, f (colPattern R (A * z + d) i))
    (∑ z ∈ Finset.range Z, f (Phi Q R p (win Q R i (A * z + d)))) (Z * mu Q R p f)
  have hbad : ∑ z ∈ Finset.range Z, badc Q (win Q R i (A * z + d)) ≤ Z * beta Q R + E := by
    have := (abs_le.mp e2).2; linarith
  have : |∑ z ∈ Finset.range Z, f (colPattern R (A * z + d) i) - Z * mu Q R p f| ≤
      F * (Z * beta Q R + 2 * E) := by
    have h2 := mul_le_mul_of_nonneg_left hbad hF
    linarith [h1, hca, e1, h2]
  calc φ i * |∑ z ∈ Finset.range Z, f (colPattern R (A * z + d) i) - Z * mu Q R p f| ≤
      φ i * (F * (Z * beta Q R + 2 * E)) := mul_le_mul_of_nonneg_left this (hφ i)
    _ = F * (φ i * (Z * beta Q R + 2 * E)) := by ring

/-! Real estimates for column sums -/

theorem abs_sum_le_card (s : Finset ℕ) (g : ℕ → ℝ) (M : ℝ) (hg : ∀ i ∈ s, |g i| ≤ M) :
    |∑ i ∈ s, g i| ≤ s.card * M := by
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
  refine le_trans (Finset.sum_le_sum hg) ?_
  simp

theorem sum_Ico_id_le (a b : ℕ) : ∑ i ∈ Finset.Ico a b, (i : ℝ) ≤ (b : ℝ) ^ 2 := by
  have : ∀ i ∈ Finset.Ico a b, |(i : ℝ)| ≤ b := by
    intro i hi; rw [abs_of_nonneg (by positivity)]
    exact_mod_cast le_of_lt (Finset.mem_Ico.mp hi).2
  have h1 := abs_sum_le_card _ _ _ this
  rw [Nat.card_Ico] at h1
  have h2 : ((b - a : ℕ) : ℝ) ≤ b := by exact_mod_cast Nat.sub_le b a
  have := le_abs_self (∑ i ∈ Finset.Ico a b, (i : ℝ))
  nlinarith [Nat.cast_nonneg (α := ℝ) b]

theorem sum_Ico_id_gap (α α' β' β : ℕ) (h1 : α ≤ α') (h2 : α' ≤ β') (h3 : β' ≤ β) :
    ((β : ℝ) - β') * β' ≤ ∑ i ∈ Finset.Ico α β, (i : ℝ) - ∑ i ∈ Finset.Ico α' β', (i : ℝ) := by
  rw [← Finset.sum_Ico_consecutive _ h1 (le_trans h2 h3),
    ← Finset.sum_Ico_consecutive _ h2 h3]
  have hA : 0 ≤ ∑ i ∈ Finset.Ico α α', (i : ℝ) := Finset.sum_nonneg (fun _ _ => by positivity)
  have hB : ∑ i ∈ Finset.Ico β' β, (β' : ℝ) ≤ ∑ i ∈ Finset.Ico β' β, (i : ℝ) :=
    Finset.sum_le_sum (fun i hi => by exact_mod_cast (Finset.mem_Ico.mp hi).1)
  simp only [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul] at hB
  have : ((β - β' : ℕ) : ℝ) = (β : ℝ) - β' := by push_cast [h3]; ring
  rw [this] at hB
  linarith

theorem geom_up (α β k : ℕ) : ∑ i ∈ Finset.Ico α β, (2 : ℝ) ^ (i + k) ≤ 2 ^ (β + k) := by
  have hsub : ∑ i ∈ Finset.Ico α β, (2 : ℝ) ^ (i + k) ≤ ∑ i ∈ Finset.range β, (2 : ℝ) ^ (i + k) :=
    Finset.sum_le_sum_of_subset_of_nonneg (fun i hi => Finset.mem_range.mpr
      (Finset.mem_Ico.mp hi).2) (fun _ _ _ => by positivity)
  have : ∀ n, ∑ i ∈ Finset.range n, (2 : ℝ) ^ (i + k) ≤ 2 ^ (n + k) - 2 ^ k := by
    intro n; induction n with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_range_succ, show n + 1 + k = (n + k) + 1 by ring, pow_succ]; linarith
  have := this β
  have : (0 : ℝ) ≤ 2 ^ k := by positivity
  linarith

theorem geom_down (α β s : ℕ) (hs : s ≤ α) :
    ∑ i ∈ Finset.Ico α β, 1 / (2 : ℝ) ^ (i - s) ≤ 2 / 2 ^ (α - s) := by
  rw [Finset.sum_Ico_eq_sum_range]
  have : ∀ t ∈ Finset.range (β - α), 1 / (2 : ℝ) ^ (α + t - s) = (1 / 2 ^ (α - s)) * (1 / 2) ^ t := by
    intro t _
    rw [show α + t - s = (α - s) + t by omega, pow_add, div_pow, one_pow, one_div_mul_one_div]
  rw [Finset.sum_congr rfl this, ← Finset.mul_sum]
  have := sum_geometric_two_le (β - α)
  have hp : (0 : ℝ) < 1 / 2 ^ (α - s) := by positivity
  calc 1 / (2 : ℝ) ^ (α - s) * ∑ i ∈ Finset.range (β - α), (1 / 2 : ℝ) ^ i ≤ 1 / 2 ^ (α - s) * 2 :=
        mul_le_mul_of_nonneg_left this hp.le
    _ = 2 / 2 ^ (α - s) := by ring

theorem apErr_nonneg (Q R i A Z : ℕ) : 0 ≤ apErr Q R i A Z := by unfold apErr; positivity

theorem apErr_sum (Q R A Z α β : ℕ) (hα : Ssync Q R ≤ α) (hαβ : α ≤ β) (hA : 1 ≤ A) :
    ∑ i ∈ Finset.Ico α β, apErr Q R i A Z ≤
      4 * 2 ^ (β + (Lwin Q R - Ssync Q R)) / A + 4 * A * Z / 2 ^ (α - Ssync Q R) +
        2 * ((β : ℝ) - α) := by
  have hLS : Ssync Q R ≤ Lwin Q R := by unfold Ssync Lwin; omega
  have hAr : (0 : ℝ) < A := by exact_mod_cast hA
  unfold apErr
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
  have e1 : ∑ i ∈ Finset.Ico α β, 4 * (2 : ℝ) ^ (i - Ssync Q R + Lwin Q R) / A =
      4 / A * ∑ i ∈ Finset.Ico α β, (2 : ℝ) ^ (i + (Lwin Q R - Ssync Q R)) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun i hi => ?_)
    rw [show i - Ssync Q R + Lwin Q R = i + (Lwin Q R - Ssync Q R) by
      have := (Finset.mem_Ico.mp hi).1; omega]
    ring
  have e2 : ∑ i ∈ Finset.Ico α β, 2 * (A : ℝ) * Z / 2 ^ (i - Ssync Q R) =
      2 * A * Z * ∑ i ∈ Finset.Ico α β, 1 / (2 : ℝ) ^ (i - Ssync Q R) := by
    rw [Finset.mul_sum]; refine Finset.sum_congr rfl (fun i _ => ?_); ring
  rw [e1, e2]
  have g1 := geom_up α β (Lwin Q R - Ssync Q R)
  have g2 := geom_down α β (Ssync Q R) hα
  have h3 : ∑ i ∈ Finset.Ico α β, (2 : ℝ) = 2 * ((β : ℝ) - α) := by
    simp only [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul]; push_cast [hαβ]; ring
  have hZ : (0 : ℝ) ≤ Z := by positivity
  have t1 : 4 / (A : ℝ) * ∑ i ∈ Finset.Ico α β, (2 : ℝ) ^ (i + (Lwin Q R - Ssync Q R)) ≤
      4 * 2 ^ (β + (Lwin Q R - Ssync Q R)) / A := by
    rw [div_mul_eq_mul_div, div_le_div_iff_of_pos_right hAr]; linarith
  have t2 : 2 * (A : ℝ) * Z * ∑ i ∈ Finset.Ico α β, 1 / (2 : ℝ) ^ (i - Ssync Q R) ≤
      4 * A * Z / 2 ^ (α - Ssync Q R) := by
    have : 0 ≤ 2 * (A : ℝ) * Z := by positivity
    calc _ ≤ 2 * (A : ℝ) * Z * (2 / 2 ^ (α - Ssync Q R)) := mul_le_mul_of_nonneg_left g2 this
      _ = _ := by ring
  linarith

/-! The quadratic decomposition of the energy -/

theorem redQ_abs_le (ρ : ℕ) (w : Pattern ρ → ℝ) (q : Pattern (ρ + 3)) :
    |redQ ρ w q| ≤ wnorm w + 2 * wnorm (pot ρ w) := by
  unfold redQ
  have h1 := abs_le_wnorm w (subPat (ρ + 3) ρ 0 q)
  have h2 := abs_le_wnorm (pot ρ w) (subPat (ρ + 3) (ρ + 2) 0 q)
  have h3 := abs_le_wnorm (pot ρ w) (subPat (ρ + 3) (ρ + 2) 1 q)
  have := abs_add_le (w (subPat (ρ + 3) ρ 0 q) + pot ρ w (subPat (ρ + 3) (ρ + 2) 0 q))
    (-pot ρ w (subPat (ρ + 3) (ρ + 2) 1 q))
  have := abs_add_le (w (subPat (ρ + 3) ρ 0 q)) (pot ρ w (subPat (ρ + 3) (ρ + 2) 0 q))
  rw [abs_neg] at *
  rw [sub_eq_add_neg]; linarith

theorem abel_sum (g : ℕ → ℝ) (c0 c2 : ℕ) (h : c0 ≤ c2) :
    ∑ i ∈ Finset.Ico c0 c2, (i : ℝ) * (g (i + 1) - g i) =
      ((c2 : ℝ) - 1) * g c2 - ((c0 : ℝ) - 1) * g c0 - ∑ i ∈ Finset.Ico c0 c2, g i := by
  induction c2, h using Nat.le_induction with
  | base => simp
  | succ c2 hc ih =>
    rw [Finset.sum_Ico_succ_top hc, Finset.sum_Ico_succ_top hc, ih]
    push_cast; ring

theorem qdec (r : ℕ) (a b : Pattern r → ℝ) : ∃ K1 : ℝ, 0 ≤ K1 ∧ ∀ x, 2 * r + 14 ≤ h x →
    |energy r a b x - ∑ i ∈ Finset.Ico (r + 4) (h x - r - 7),
        (i : ℝ) * redQ r b (colPattern (r + 3) x i)| ≤ K1 * (h x + 1) := by
  set Wa := wnorm a
  set Wb := wnorm b
  set Kp := wnorm (pot r b)
  have hWa : 0 ≤ Wa := wnorm_nonneg a
  have hWb : 0 ≤ Wb := wnorm_nonneg b
  have hKp : 0 ≤ Kp := wnorm_nonneg _
  refine ⟨((r : ℝ) + 4) * (Wa + ((r : ℝ) + 4) * Wb) + Wa + 3 * Kp +
    (2 * (r : ℝ) + 11) * (Wa + ((r : ℝ) + 5) * Wb), by positivity, fun x hx => ?_⟩
  set c0 := r + 4
  set c2 := h x - r - 7
  set H := h x + r + 4
  have hc02 : c0 ≤ c2 := by omega
  have hc2H : c2 ≤ H := by omega
  have hE : energy r a b x = ∑ i ∈ Finset.range c0,
        (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) +
      ∑ i ∈ Finset.Ico c0 c2, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) +
      ∑ i ∈ Finset.Ico c2 H, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) := by
    unfold energy
    rw [← Finset.sum_range_add_sum_Ico _ hc2H, ← Finset.sum_range_add_sum_Ico _ hc02]
  -- the middle: b = red - pot + pot
  have hmid : ∑ i ∈ Finset.Ico c0 c2, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) =
      ∑ i ∈ Finset.Ico c0 c2, (i : ℝ) * redQ r b (colPattern (r + 3) x i) +
      ∑ i ∈ Finset.Ico c0 c2, a (colPattern r x i) +
      ∑ i ∈ Finset.Ico c0 c2, (i : ℝ) * (pot r b (colPattern (r + 2) x (i + 1)) -
        pot r b (colPattern (r + 2) x i)) := by
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [← red_eq_redQ]; unfold red; ring
  have hab := abel_sum (fun i => pot r b (colPattern (r + 2) x i)) c0 c2 hc02
  try simp only at hab
  rw [hab] at hmid
  have hb1 : |∑ i ∈ Finset.range c0, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))| ≤
      ((r : ℝ) + 4) * (Wa + ((r : ℝ) + 4) * Wb) := by
    have := abs_sum_le_card (Finset.range c0) _ (Wa + ((r : ℝ) + 4) * Wb) (fun i hi => by
      have hi' : (i : ℝ) ≤ r + 4 := by
        have := Finset.mem_range.mp hi; exact_mod_cast (by omega : i ≤ r + 4)
      have := abs_le_wnorm a (colPattern r x i)
      have := abs_le_wnorm b (colPattern r x i)
      calc _ ≤ |a (colPattern r x i)| + |(i : ℝ) * b (colPattern r x i)| := abs_add_le _ _
        _ ≤ _ := by
          rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ i)]
          nlinarith [abs_nonneg (b (colPattern r x i)), Nat.cast_nonneg (α := ℝ) i])
    simpa [c0] using this
  have hb3 : |∑ i ∈ Finset.Ico c2 H, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))| ≤
      (2 * (r : ℝ) + 11) * (Wa + ((r : ℝ) + 5) * Wb) * (h x + 1) := by
    have := abs_sum_le_card (Finset.Ico c2 H) _ (Wa + ((h x : ℝ) + r + 4) * Wb) (fun i hi => by
      have hi' : (i : ℝ) ≤ h x + r + 4 := by
        have := Finset.mem_Ico.mp hi; exact_mod_cast (by omega : i ≤ h x + r + 4)
      have := abs_le_wnorm a (colPattern r x i)
      have := abs_le_wnorm b (colPattern r x i)
      calc _ ≤ |a (colPattern r x i)| + |(i : ℝ) * b (colPattern r x i)| := abs_add_le _ _
        _ ≤ _ := by
          rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ i)]
          nlinarith [abs_nonneg (b (colPattern r x i)), Nat.cast_nonneg (α := ℝ) i])
    rw [Nat.card_Ico, show H - c2 = 2 * r + 11 by omega] at this
    push_cast at this
    have hh : (0 : ℝ) ≤ h x := by positivity
    have : (2 * (r : ℝ) + 11) * (Wa + ((h x : ℝ) + r + 4) * Wb) ≤
        (2 * (r : ℝ) + 11) * (Wa + ((r : ℝ) + 5) * Wb) * (h x + 1) := by
      have : Wa + ((h x : ℝ) + r + 4) * Wb ≤ (Wa + ((r : ℝ) + 5) * Wb) * (h x + 1) := by
        nlinarith [mul_nonneg hh hWa, mul_nonneg hh hWb, mul_nonneg (mul_nonneg hh hWb)
          (Nat.cast_nonneg (α := ℝ) r)]
      have h' := mul_le_mul_of_nonneg_left this (by positivity : (0 : ℝ) ≤ 2 * (r : ℝ) + 11)
      linarith [h']
    linarith
  have ha2 : |∑ i ∈ Finset.Ico c0 c2, a (colPattern r x i)| ≤ Wa * (h x + 1) := by
    have := abs_sum_le_card (Finset.Ico c0 c2) (fun i => a (colPattern r x i)) Wa
      (fun i _ => abs_le_wnorm a (colPattern r x i))
    rw [Nat.card_Ico] at this
    have : ((c2 - c0 : ℕ) : ℝ) ≤ h x + 1 := by exact_mod_cast (by omega : c2 - c0 ≤ h x + 1)
    nlinarith
  have hpot : |((c2 : ℝ) - 1) * pot r b (colPattern (r + 2) x c2) -
      ((c0 : ℝ) - 1) * pot r b (colPattern (r + 2) x c0) -
      ∑ i ∈ Finset.Ico c0 c2, pot r b (colPattern (r + 2) x i)| ≤ 3 * Kp * (h x + 1) := by
    have p1 := abs_le_wnorm (pot r b) (colPattern (r + 2) x c2)
    have p2 := abs_le_wnorm (pot r b) (colPattern (r + 2) x c0)
    have p3 := abs_sum_le_card (Finset.Ico c0 c2) (fun i => pot r b (colPattern (r + 2) x i)) Kp
      (fun i _ => abs_le_wnorm (pot r b) (colPattern (r + 2) x i))
    rw [Nat.card_Ico] at p3
    have q1 : |(c2 : ℝ) - 1| ≤ h x + 1 := by
      rw [abs_le]; constructor
      · have : (1 : ℝ) ≤ c2 := by exact_mod_cast (by omega : 1 ≤ c2)
        linarith [Nat.cast_nonneg (α := ℝ) (h x)]
      · have : (c2 : ℝ) ≤ h x := by exact_mod_cast (by omega : c2 ≤ h x)
        linarith
    have q2 : |(c0 : ℝ) - 1| ≤ h x + 1 := by
      rw [abs_le]; constructor
      · have : (1 : ℝ) ≤ c0 := by exact_mod_cast (by omega : 1 ≤ c0)
        linarith [Nat.cast_nonneg (α := ℝ) (h x)]
      · have : (c0 : ℝ) ≤ h x := by exact_mod_cast (by omega : c0 ≤ h x)
        linarith
    have q3 : ((c2 - c0 : ℕ) : ℝ) ≤ h x + 1 := by exact_mod_cast (by omega : c2 - c0 ≤ h x + 1)
    have r1 : |((c2 : ℝ) - 1) * pot r b (colPattern (r + 2) x c2)| ≤ (h x + 1) * Kp := by
      rw [abs_mul]; exact mul_le_mul q1 p1 (abs_nonneg _) (by positivity)
    have r2 : |((c0 : ℝ) - 1) * pot r b (colPattern (r + 2) x c0)| ≤ (h x + 1) * Kp := by
      rw [abs_mul]; exact mul_le_mul q2 p2 (abs_nonneg _) (by positivity)
    have r3 : ((c2 - c0 : ℕ) : ℝ) * Kp ≤ (h x + 1) * Kp := mul_le_mul_of_nonneg_right q3 hKp
    have := abs_sub (((c2 : ℝ) - 1) * pot r b (colPattern (r + 2) x c2) -
      ((c0 : ℝ) - 1) * pot r b (colPattern (r + 2) x c0)) (∑ i ∈ Finset.Ico c0 c2,
        pot r b (colPattern (r + 2) x i))
    have := abs_sub (((c2 : ℝ) - 1) * pot r b (colPattern (r + 2) x c2))
      (((c0 : ℝ) - 1) * pot r b (colPattern (r + 2) x c0))
    linarith
  rw [hE, hmid]
  have hb1' : ((r : ℝ) + 4) * (Wa + ((r : ℝ) + 4) * Wb) ≤
      ((r : ℝ) + 4) * (Wa + ((r : ℝ) + 4) * Wb) * (h x + 1) := by
    have : (0 : ℝ) ≤ ((r : ℝ) + 4) * (Wa + ((r : ℝ) + 4) * Wb) := by positivity
    nlinarith [Nat.cast_nonneg (α := ℝ) (h x)]
  set P1 := ∑ i ∈ Finset.range c0, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))
  set P3 := ∑ i ∈ Finset.Ico c2 H, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))
  set PA := ∑ i ∈ Finset.Ico c0 c2, a (colPattern r x i)
  set PP := ((c2 : ℝ) - 1) * pot r b (colPattern (r + 2) x c2) -
      ((c0 : ℝ) - 1) * pot r b (colPattern (r + 2) x c0) -
      ∑ i ∈ Finset.Ico c0 c2, pot r b (colPattern (r + 2) x i)
  set SR := ∑ i ∈ Finset.Ico c0 c2, (i : ℝ) * redQ r b (colPattern (r + 3) x i)
  have : P1 + (SR + PA + PP) + P3 - SR = P1 + PA + PP + P3 := by ring
  rw [this]
  have := abs_add_le (P1 + PA + PP) P3
  have := abs_add_le (P1 + PA) PP
  have := abs_add_le P1 PA
  linarith

/-! Powers of eight, nine and sixteen -/

theorem nine_pow_ge (j : ℕ) : 8 ^ j ≤ 9 ^ j := Nat.pow_le_pow_left (by norm_num) j

theorem nine_pow_le (j : ℕ) : 9 ^ j ≤ 16 ^ j := Nat.pow_le_pow_left (by norm_num) j
set_option maxHeartbeats 4000000 in
theorem f7_gen (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (B C : ℝ)
    (hAD : AlmostDecrease r a b X B C) (hcyc : CycNonneg r b) (K1 : ℝ) (hK1 : 0 ≤ K1)
    (hdec : ∀ x, 2 * r + 14 ≤ h x →
      |energy r a b x - ∑ i ∈ Finset.Ico (r + 4) (h x - r - 7),
        (i : ℝ) * redQ r b (colPattern (r + 3) x i)| ≤ K1 * (h x + 1))
    (j Q N p aO A' eO dO A d aI eI dI M : ℕ) (inz outz : ℕ → ℕ)
    (hj : 4 ≤ j) (hN : 4 * j + 2 * Lwin Q (r + 3) + 2 * r + 30 ≤ N) (hX : X ≤ 2 ^ N)
    (hinE : ∀ z, inz z = 2 ^ aI * (1 * z + eI) + dI) (hdI : dI < 2 ^ aI) (haI : aI = 2 * j + 4)
    (hin3 : ∀ z, inz z % 4 = 3)
    (houtE : ∀ z, outz z = 2 ^ aO * (A' * z + eO) + dO) (hA' : A' % 2 = 1) (hdO : dO < 2 ^ aO)
    (haO : 2 ≤ aO ∧ aO ≤ 4) (houtp : ∀ z, outz z % 4 = p)
    (houtA : ∀ z, outz z = A * z + d) (hA1 : 4 * 2 ^ (3 * j) ≤ A) (hA2 : A ≤ 2 ^ (4 * j + 6))
    (hM : 1 ≤ M ∧ M ≤ 2 ^ N)
    (horb : ∀ z < 2 ^ N, collatzT^[M] (inz z) = outz z ∧ ∀ i, i ≤ M → 2 ^ N ≤ collatzT^[i] (inz z))
    (hinb : ∀ z < 2 ^ N, 2 ^ (N + aI) ≤ inz z ∧ inz z < 2 ^ (N + aI + 1))
    (houtb : ∀ z < 2 ^ N, 2 ^ (N + 3 * j + 1) ≤ outz z ∧ outz z < 2 ^ (N + 4 * j + 8)) :
    ∃ So Si : ℝ, ((j : ℝ) - 4) * ((N : ℝ) - (r + 3)) ≤ So - Si ∧ 0 ≤ Si ∧
      ((N : ℝ) - (r + 3) - 1) ^ 2 / 4 ≤ So ∧
      mu Q (r + 3) p (redQ r b) * So - mu Q (r + 3) 3 (redQ r b) * Si ≤
      K1 * (2 * N + 6 * j + 20) + B + C +
        (wnorm b + 2 * wnorm (pot r b)) * (2 * j + 4 + Ssync Q (r + 3) : ℝ) ^ 2 +
        2 * (wnorm b + 2 * wnorm (pot r b)) * beta Q (r + 3) * ((N : ℝ) + 3 * j) ^ 2 +
        6 * (wnorm b + 2 * wnorm (pot r b)) * ((N : ℝ) + 3 * j) := by
  set R := r + 3 with hR
  set f := redQ r b
  set Ff := wnorm b + 2 * wnorm (pot r b) with hFf
  set S := Ssync Q R with hS
  set Lw := Lwin Q R with hLw
  have hLS : Lw = S + R + 2 := by simp only [hLw, hS, Lwin, Ssync]; ring
  have hSdef : S = 6 * Q + R + 2 := by rw [hS]; rfl
  have hFf0 : 0 ≤ Ff := by have := wnorm_nonneg b; have := wnorm_nonneg (pot r b); linarith
  have hfb : ∀ q, |f q| ≤ Ff := fun q => redQ_abs_le r b q
  have hfΦ : ∀ p ω, 0 ≤ f (Phi Q R p ω) ∧ f (Phi Q R p ω) ≤ Ff := fun p ω =>
    ⟨redQ_Phi_nonneg r b hcyc Q p ω, le_trans (le_abs_self _) (hfb _)⟩
  have hfpos : ∀ x i, r + 2 ≤ i → 2 ^ (i + r + 5) ≤ x → 0 ≤ f (colPattern R x i) := by
    intro x i hi hx; show 0 ≤ redQ r b (colPattern (r + 3) x i)
    rw [← red_eq_redQ]; exact red_nonneg r b hcyc x i hi hx
  have hp : p < 4 := by have := houtp 0; omega
  have hmu0 : 0 ≤ mu Q R p f := mu_nonneg_redQ r b hcyc Q p hp
  -- column bounds
  set αo := S + 4 with hαo
  set γ := N + 1 - R with hγ
  set βo := N + 3 * j - R - 2 with hβo'
  set αi := aI + S with hαi
  set βi := N + aI - R - 2 with hβi'
  have hSN : S + R + 4 ≤ N := by omega
  have hA0 : 1 ≤ A := le_trans (Nat.one_le_iff_ne_zero.mpr (by positivity)) hA1
  -- per member inequality
  have perz : ∀ z < 2 ^ N,
      ∑ i ∈ Finset.Ico αo βo, (i : ℝ) * f (colPattern R (outz z) i) ≤
        ∑ i ∈ Finset.Ico αi βi, (i : ℝ) * f (colPattern R (inz z) i) +
          (K1 * (2 * N + 6 * j + 20) + B + C + Ff * (2 * j + 4 + S : ℝ) ^ 2) := by
    intro z hz
    obtain ⟨ob1, ob2⟩ := houtb z hz
    obtain ⟨ib1, ib2⟩ := hinb z hz
    have hho1 := lt_h_of_le _ _ ob1
    have hho2 := h_le_of_lt _ _ ob2 (by omega)
    have hhi1 := lt_h_of_le _ _ ib1
    have hhi2 := h_le_of_lt _ _ ib2 (by omega)
    obtain ⟨horb', hmid⟩ := horb z hz
    have hlaw := law_apply r a b X B C hAD M (inz z) (2 ^ N) hM.1 hX Nat.one_le_two_pow hmid
    rw [horb'] at hlaw
    have hCm : C * (M : ℝ) / ((2 ^ N : ℕ) : ℝ) ≤ C := by
      have hC := hAD.2.1
      have : (M : ℝ) ≤ ((2 ^ N : ℕ) : ℝ) := by exact_mod_cast hM.2
      have hZr : (0 : ℝ) < ((2 ^ N : ℕ) : ℝ) := by positivity
      rw [mul_div_assoc]
      calc C * ((M : ℝ) / ((2 ^ N : ℕ) : ℝ)) ≤ C * 1 := mul_le_mul_of_nonneg_left
            ((div_le_one hZr).mpr this) hC
        _ = C := mul_one C
    have dO := hdec (outz z) (by omega)
    have dI := hdec (inz z) (by omega)
    change |energy r a b (outz z) - ∑ i ∈ Finset.Ico (r + 4) (h (outz z) - r - 7),
      (i : ℝ) * f (colPattern R (outz z) i)| ≤ _ at dO
    change |energy r a b (inz z) - ∑ i ∈ Finset.Ico (r + 4) (h (inz z) - r - 7),
      (i : ℝ) * f (colPattern R (inz z) i)| ≤ _ at dI
    -- output: drop columns
    have sO : ∑ i ∈ Finset.Ico αo βo, (i : ℝ) * f (colPattern R (outz z) i) ≤
        ∑ i ∈ Finset.Ico (r + 4) (h (outz z) - r - 7),
          (i : ℝ) * f (colPattern R (outz z) i) := by
      apply Finset.sum_le_sum_of_subset_of_nonneg
      · intro i hi; have := Finset.mem_Ico.mp hi; exact Finset.mem_Ico.mpr ⟨by omega, by omega⟩
      · intro i hi _
        have := Finset.mem_Ico.mp hi
        exact mul_nonneg (by positivity) (hfpos _ i (by omega)
          (two_pow_le_of_h _ _ (by omega) (by omega)))
    -- input: extend and split
    have sI : ∑ i ∈ Finset.Ico (r + 4) (h (inz z) - r - 7),
          (i : ℝ) * f (colPattern R (inz z) i) ≤
        Ff * (2 * j + 4 + S : ℝ) ^ 2 +
          ∑ i ∈ Finset.Ico αi βi, (i : ℝ) * f (colPattern R (inz z) i) := by
      have ext : ∑ i ∈ Finset.Ico (r + 4) (h (inz z) - r - 7),
            (i : ℝ) * f (colPattern R (inz z) i) ≤
          ∑ i ∈ Finset.Ico (r + 4) βi, (i : ℝ) * f (colPattern R (inz z) i) := by
        apply Finset.sum_le_sum_of_subset_of_nonneg
        · intro i hi; have := Finset.mem_Ico.mp hi; exact Finset.mem_Ico.mpr ⟨by omega, by omega⟩
        · intro i hi _
          have := Finset.mem_Ico.mp hi
          exact mul_nonneg (by positivity) (hfpos _ i (by omega)
            (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) ib1))
      rw [← Finset.sum_Ico_consecutive _ (show r + 4 ≤ αi by omega)
        (show αi ≤ βi by omega)] at ext
      have low : ∑ i ∈ Finset.Ico (r + 4) αi, (i : ℝ) * f (colPattern R (inz z) i) ≤
          Ff * (2 * j + 4 + S : ℝ) ^ 2 := by
        have hab := abs_sum_le_card (Finset.Ico (r + 4) αi)
          (fun i => (i : ℝ) * f (colPattern R (inz z) i)) (αi * Ff) (fun i hi => by
            rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ i)]
            have := (Finset.mem_Ico.mp hi).2
            exact mul_le_mul (by exact_mod_cast this.le) (hfb _) (abs_nonneg _) (by positivity))
        rw [Nat.card_Ico] at hab
        have h1 := le_abs_self (∑ i ∈ Finset.Ico (r + 4) αi,
          (i : ℝ) * f (colPattern R (inz z) i))
        have h2 : ((αi - (r + 4) : ℕ) : ℝ) ≤ αi := by exact_mod_cast Nat.sub_le _ _
        have h3 : (αi : ℝ) = 2 * j + 4 + S := by simp only [αi, haI]; push_cast; ring
        have h4 : ((αi - (r + 4) : ℕ) : ℝ) * (αi * Ff) ≤ (αi : ℝ) * (αi * Ff) :=
          mul_le_mul_of_nonneg_right h2 (by positivity)
        have h5 : (αi : ℝ) * (αi * Ff) = Ff * (2 * j + 4 + S : ℝ) ^ 2 := by rw [h3]; ring
        linarith
      linarith
    have hho3 : (h (outz z) : ℝ) + 1 ≤ N + 4 * j + 9 := by exact_mod_cast (by omega)
    have hhi3 : (h (inz z) : ℝ) + 1 ≤ N + 2 * j + 6 := by exact_mod_cast (by omega)
    have e1 := (abs_le.mp dO).1
    have e2 := (abs_le.mp dI).2
    have m1 : K1 * (h (outz z) + 1) ≤ K1 * (N + 4 * j + 9) := mul_le_mul_of_nonneg_left hho3 hK1
    have m2 : K1 * (h (inz z) + 1) ≤ K1 * (N + 2 * j + 6) := mul_le_mul_of_nonneg_left hhi3 hK1
    have : K1 * (N + 4 * j + 9) + K1 * (N + 2 * j + 6) ≤ K1 * (2 * N + 6 * j + 20) := by nlinarith
    linarith
  -- sum over the family
  have hsum := Finset.sum_le_sum (s := Finset.range (2 ^ N)) (fun z hz => perz z (Finset.mem_range.mp hz))
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
  -- output windows
  have hO1 := fam_exact Q R aO A' eO dO N p f Ff (fun i => (i : ℝ)) αo γ
    hA' hdO haO.1 (fun z _ => by rw [← houtE z]; exact houtp z) (by omega) (by omega)
    (fun z hz => by
      rw [← houtE z]
      exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) (houtb z hz).1) (hfΦ p)
    (fun z hz i h1 h2 => by
      rw [← houtE z]
      exact ⟨hfpos _ i (by omega) (le_trans (pow_le_pow_right₀ (by norm_num) (by omega))
        (houtb z hz).1), le_trans (le_abs_self _) (hfb _)⟩) (fun i => by positivity)
  have hO2 := fam_ap Q R A d (2 ^ N) p f Ff (fun i => (i : ℝ)) γ βo
    hA0 (fun z _ => by rw [← houtA z]; exact houtp z) (by omega)
    (fun z hz => by
      rw [← houtA z]
      exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) (houtb z hz).1) (hfΦ p)
    (fun z hz i h1 h2 => by
      rw [← houtA z]
      exact ⟨hfpos _ i (by omega) (le_trans (pow_le_pow_right₀ (by norm_num) (by omega))
        (houtb z hz).1), le_trans (le_abs_self _) (hfb _)⟩) (fun i => by positivity)
  have hI := fam_exact Q R aI 1 eI dI N 3 f Ff (fun i => (i : ℝ)) αi βi
    (by norm_num) hdI (by omega) (fun z _ => by rw [← hinE z]; exact hin3 z)
    (by omega) (by omega)
    (fun z hz => by
      rw [← hinE z]
      exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) (hinb z hz).1) (hfΦ 3)
    (fun z hz i h1 h2 => by
      rw [← hinE z]
      exact ⟨hfpos _ i (by omega) (le_trans (pow_le_pow_right₀ (by norm_num) (by omega))
        (hinb z hz).1), le_trans (le_abs_self _) (hfb _)⟩) (fun i => by positivity)
  simp only [← houtE] at hO1
  simp only [← houtA] at hO2
  simp only [← hinE] at hI
  have split : ∑ z ∈ Finset.range (2 ^ N), ∑ i ∈ Finset.Ico αo βo,
      (i : ℝ) * f (colPattern R (outz z) i) =
    ∑ z ∈ Finset.range (2 ^ N), ∑ i ∈ Finset.Ico αo γ, (i : ℝ) * f (colPattern R (outz z) i) +
    ∑ z ∈ Finset.range (2 ^ N), ∑ i ∈ Finset.Ico γ βo, (i : ℝ) * f (colPattern R (outz z) i) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun z _ => (Finset.sum_Ico_consecutive _ (by omega) (by omega)).symm)
  rw [split] at hsum
  have lo1 := (abs_le.mp hO1).1
  have lo2 := (abs_le.mp hO2).1
  have up1 := (abs_le.mp hI).2
  -- bounds on the column sums
  set So1 := ∑ i ∈ Finset.Ico αo γ, (i : ℝ)
  set So2 := ∑ i ∈ Finset.Ico γ βo, (i : ℝ)
  set Si := ∑ i ∈ Finset.Ico αi βi, (i : ℝ)
  have hgap : ((j : ℝ) - 4) * ((N : ℝ) - R) ≤ So1 + So2 - Si := by
    have g := sum_Ico_id_gap αo αi βi βo (by omega) (by omega) (by omega)
    rw [← Finset.sum_Ico_consecutive _ (show αo ≤ γ by omega) (show γ ≤ βo by omega)] at g
    have e1 : ((βo : ℝ) - βi) = (j : ℝ) - 4 := by
      have hb : βo = βi + (j - 4) := by omega
      rw [hb]; push_cast [show 4 ≤ j by omega]; ring
    have e2 : (N : ℝ) - R ≤ βi := by
      have : (N : ℝ) ≤ βi + R := by exact_mod_cast (show N ≤ βi + R by omega)
      linarith
    have hj1 : (0 : ℝ) ≤ (j : ℝ) - 4 := by
      have : (4 : ℝ) ≤ j := by exact_mod_cast (by omega : 4 ≤ j)
      linarith
    rw [e1] at g
    nlinarith
  have hβo : (βo : ℝ) ≤ N + 3 * j := by simp only [βo]; exact_mod_cast (by omega)
  have hβi : (βi : ℝ) ≤ N + 3 * j := by simp only [βi]; exact_mod_cast (by omega)
  have hSo : So1 + So2 ≤ ((N : ℝ) + 3 * j) ^ 2 := by
    rw [Finset.sum_Ico_consecutive _ (show αo ≤ γ by omega) (show γ ≤ βo by omega)]
    have := sum_Ico_id_le αo βo
    have : (βo : ℝ) ^ 2 ≤ ((N : ℝ) + 3 * j) ^ 2 := by
      have : (0 : ℝ) ≤ βo := by positivity
      nlinarith
    linarith
  have hSi : Si ≤ ((N : ℝ) + 3 * j) ^ 2 := by
    have := sum_Ico_id_le αi βi
    have : (βi : ℝ) ^ 2 ≤ ((N : ℝ) + 3 * j) ^ 2 := by
      have : (0 : ℝ) ≤ βi := by positivity
      nlinarith
    linarith
  -- the window errors
  have hE := apErr_sum Q R A (2 ^ N) γ βo (by omega) (by omega) hA0
  have hZr : (0 : ℝ) < 2 ^ N := by positivity
  have hEsum : ∑ i ∈ Finset.Ico γ βo, apErr Q R i A (2 ^ N) ≤ 3 * 2 ^ N := by
    have t1 : 4 * (2 : ℝ) ^ (βo + (Lw - S)) / (A : ℝ) ≤ 2 ^ N := by
      rw [div_le_iff₀ (by positivity)]
      have : βo + (Lw - S) = N + 3 * j := by omega
      rw [this, pow_add]
      have : (4 : ℝ) * 2 ^ (3 * j) ≤ A := by exact_mod_cast hA1
      nlinarith [pow_pos (two_pos : (0 : ℝ) < 2) N]
    have t2 : 4 * (A : ℝ) * ((2 ^ N : ℕ) : ℝ) / 2 ^ (γ - S) ≤ 2 ^ N := by
      rw [div_le_iff₀ (by positivity)]
      have h1 : (A : ℝ) ≤ 2 ^ (4 * j + 6) := by exact_mod_cast hA2
      have h3 : (4 : ℝ) * 2 ^ (4 * j + 6) ≤ 2 ^ (γ - S) := by
        rw [show (4 : ℝ) = 2 ^ 2 by norm_num, ← pow_add]
        exact pow_le_pow_right₀ (by norm_num) (by omega)
      push_cast
      have k2 : (4 : ℝ) * A * 2 ^ N ≤ 4 * 2 ^ (4 * j + 6) * 2 ^ N := by gcongr
      have k3 : (4 : ℝ) * 2 ^ (4 * j + 6) * 2 ^ N ≤ 2 ^ (γ - S) * 2 ^ N := by gcongr
      nlinarith
    have t3 : 2 * ((βo : ℝ) - γ) ≤ 2 ^ N := by
      have h0 : N - 1 < 2 ^ (N - 1) := Nat.lt_two_pow_self
      have h00 : 2 ^ N = 2 * 2 ^ (N - 1) := by rw [← pow_succ']; congr 1; omega
      have : 2 * (βo - γ) ≤ 2 ^ N := by omega
      have h' : ((βo : ℝ) - γ) = ((βo - γ : ℕ) : ℝ) := by push_cast [show γ ≤ βo by omega]; ring
      rw [h']; exact_mod_cast this
    push_cast at hE t1 t2
    linarith
  have hAPi : ∑ i ∈ Finset.Ico γ βo, (i : ℝ) * (2 ^ N * beta Q R + 2 * apErr Q R i A (2 ^ N)) ≤
      2 ^ N * beta Q R * So2 + 2 * ((N : ℝ) + 3 * j) * (3 * 2 ^ N) := by
    rw [show ∑ i ∈ Finset.Ico γ βo, (i : ℝ) * (2 ^ N * beta Q R + 2 * apErr Q R i A (2 ^ N)) =
      2 ^ N * beta Q R * So2 + 2 * ∑ i ∈ Finset.Ico γ βo, (i : ℝ) * apErr Q R i A (2 ^ N) by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl (fun i _ => by ring)]
    have : ∑ i ∈ Finset.Ico γ βo, (i : ℝ) * apErr Q R i A (2 ^ N) ≤
        ((N : ℝ) + 3 * j) * ∑ i ∈ Finset.Ico γ βo, apErr Q R i A (2 ^ N) := by
      rw [Finset.mul_sum]
      exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_right
        (le_trans (by exact_mod_cast (Finset.mem_Ico.mp hi).2.le) hβo) (apErr_nonneg _ _ _ _ _))
    have h3 : ((N : ℝ) + 3 * j) * ∑ i ∈ Finset.Ico γ βo, apErr Q R i A (2 ^ N) ≤
        ((N : ℝ) + 3 * j) * (3 * 2 ^ N) := mul_le_mul_of_nonneg_left hEsum (by positivity)
    linarith
  have hb0 := beta_nonneg Q R
  push_cast at lo1 lo2 up1 hsum
  have hmu3 : 0 ≤ mu Q R 3 f := mu_nonneg_redQ r b hcyc Q 3 (by norm_num)
  have key : (2 : ℝ) ^ N * (mu Q R p f * (So1 + So2) - mu Q R 3 f * Si) ≤
      2 ^ N * (K1 * (2 * N + 6 * j + 20) + B + C + Ff * (2 * j + 4 + S : ℝ) ^ 2) +
        Ff * (2 ^ N * beta Q R * (So1 + So2 + Si)) + Ff * (2 * ((N : ℝ) + 3 * j) * (3 * 2 ^ N)) := by
    have := mul_le_mul_of_nonneg_left hAPi hFf0
    nlinarith
  have key2 : mu Q R p f * (So1 + So2) - mu Q R 3 f * Si ≤
      (K1 * (2 * N + 6 * j + 20) + B + C + Ff * (2 * j + 4 + S : ℝ) ^ 2) +
        Ff * (beta Q R * (So1 + So2 + Si)) + Ff * (2 * ((N : ℝ) + 3 * j) * 3) := by
    have : (2 : ℝ) ^ N * (mu Q R p f * (So1 + So2) - mu Q R 3 f * Si) ≤ 2 ^ N *
        ((K1 * (2 * N + 6 * j + 20) + B + C + Ff * (2 * j + 4 + S : ℝ) ^ 2) +
        Ff * (beta Q R * (So1 + So2 + Si)) + Ff * (2 * ((N : ℝ) + 3 * j) * 3)) := by
      linarith
    exact le_of_mul_le_mul_left this hZr
  have k4 : Ff * (beta Q R * (So1 + So2 + Si)) ≤ 2 * Ff * beta Q R * ((N : ℝ) + 3 * j) ^ 2 := by
    have := mul_le_mul_of_nonneg_left (add_le_add hSo hSi) (mul_nonneg hFf0 hb0)
    nlinarith
  have hRr : ((R : ℕ) : ℝ) = (r : ℝ) + 3 := by simp only [hR]; push_cast; ring
  have hSi0 : 0 ≤ Si := Finset.sum_nonneg (fun _ _ => by positivity)
  -- a quadratic lower bound on the output column sum
  have hquad : ((N : ℝ) - R - 1) ^ 2 / 4 ≤ So1 + So2 := by
    rw [Finset.sum_Ico_consecutive _ (show αo ≤ γ by omega) (show γ ≤ βo by omega)]
    set β' := (N - R) / 2 with hβ'
    have g := sum_Ico_id_gap αo αo β' βo le_rfl (by omega) (by omega)
    have g0 : 0 ≤ ∑ i ∈ Finset.Ico αo β', (i : ℝ) := Finset.sum_nonneg (fun _ _ => by positivity)
    have b1 : ((N : ℝ) - R - 1) / 2 ≤ β' := by
      have : N - R ≤ 2 * β' + 1 := by omega
      have : (N : ℝ) ≤ 2 * β' + 1 + R := by exact_mod_cast (by omega : N ≤ 2 * β' + 1 + R)
      linarith
    have b2 : ((N : ℝ) - R - 1) / 2 ≤ (βo : ℝ) - β' := by
      have : (2 * β' : ℝ) + R ≤ N := by exact_mod_cast (by omega : 2 * β' + R ≤ N)
      have : (N : ℝ) ≤ βo + R := by exact_mod_cast (show N ≤ βo + R by omega)
      linarith
    have hN1 : (0 : ℝ) ≤ ((N : ℝ) - R - 1) / 2 := by
      have : (R : ℝ) + 1 ≤ N := by exact_mod_cast (by omega : R + 1 ≤ N)
      linarith
    have := mul_le_mul b2 b1 hN1 (by linarith)
    nlinarith
  refine ⟨So1 + So2, Si, by rw [← hRr]; linarith, hSi0, by rw [← hRr]; exact hquad, ?_⟩
  linarith

/-! The four long-odd families ending in each residue class -/

def fIn (c m Z0 z : ℕ) : ℕ := 2 ^ (m + 4) * (Z0 + z) + (2 ^ (m + 2) * c - 1)

def fOut (A0 d1 m Z0 z : ℕ) : ℕ := A0 * 3 ^ m * (Z0 + z) + (d1 * 3 ^ m - 1)

def cOf (p : ℕ) : ℕ := if p = 2 then 3 else 1
def A0Of (p : ℕ) : ℕ := if p = 3 then 16 else if p = 1 then 24 else 36
def d1Of (p : ℕ) : ℕ := if p = 3 then 4 else if p = 1 then 6 else if p = 0 then 9 else 27
def MOf (p m : ℕ) : ℕ := if p = 3 then m else if p = 1 then m + 1 else m + 2
def aOOf (p : ℕ) : ℕ := if p = 3 then 4 else if p = 1 then 3 else 2
def AmOf (p m : ℕ) : ℕ := if p = 3 then 3 ^ m else if p = 1 then 3 ^ (m + 1) else 3 ^ (m + 2)

theorem T_fOut (A0 d1 m Z0 z : ℕ) (hd : 1 ≤ d1) (hA : A0 % 4 = 0) (hd2 : d1 % 2 = 0)
    (hW : 1 ≤ Z0 + z) :
    collatzT (fOut A0 d1 m Z0 z) = fOut (3 * A0 / 2) (3 * d1 / 2) m Z0 z := by
  unfold fOut
  have hP : 1 ≤ 3 ^ m := Nat.one_le_pow _ _ (by norm_num)
  set P := 3 ^ m
  set K := P * (Z0 + z)
  have e1 : A0 * P * (Z0 + z) = A0 * K := by ring
  have e2 : 3 * A0 / 2 * P * (Z0 + z) = 3 * A0 / 2 * K := by ring
  obtain ⟨a', rfl⟩ : ∃ a', A0 = 4 * a' := ⟨A0 / 4, by omega⟩
  obtain ⟨d', rfl⟩ : ∃ d', d1 = 2 * d' := ⟨d1 / 2, by omega⟩
  have e3 : 3 * (4 * a') / 2 = 6 * a' := by omega
  have e4 : 3 * (2 * d') / 2 = 3 * d' := by omega
  rw [e1, e2, e3, e4]
  have hdP : 1 ≤ d' * P := Nat.mul_pos (by omega) (by omega)
  have e5 : 2 * d' * P = 2 * (d' * P) := by ring
  have e6 : 3 * d' * P = 3 * (d' * P) := by ring
  have e7 : 4 * a' * K = 4 * (a' * K) := by ring
  have e8 : 6 * a' * K = 6 * (a' * K) := by ring
  rw [e5, e6, e7, e8, collatzT_of_odd (by omega)]
  omega

theorem fIn_eq (c m Z0 z : ℕ) (hc : 1 ≤ c) :
    fIn c m Z0 z = 2 ^ m * (16 * (Z0 + z) + 4 * c) - 1 := by
  unfold fIn
  have h1 : 2 ^ (m + 4) * (Z0 + z) = 2 ^ m * (16 * (Z0 + z)) := by rw [pow_add]; ring
  have h2 : 2 ^ (m + 2) * c = 2 ^ m * (4 * c) := by rw [pow_add]; ring
  have h3 : 2 ^ m * (16 * (Z0 + z) + 4 * c) = 2 ^ m * (16 * (Z0 + z)) + 2 ^ m * (4 * c) :=
    mul_add _ _ _
  have h4 : 1 ≤ 2 ^ m * (4 * c) := Nat.mul_pos (by positivity) (by omega)
  rw [h1, h2, h3]; omega

theorem fIn_orbit_m (c m Z0 z : ℕ) (hc : 1 ≤ c) (hW : 1 ≤ Z0 + z) :
    collatzT^[m] (fIn c m Z0 z) = fOut 16 (4 * c) m Z0 z ∧
      ∀ i, i ≤ m → Z0 + z ≤ collatzT^[i] (fIn c m Z0 z) := by
  have hw : 1 ≤ 16 * (Z0 + z) + 4 * c := by omega
  rw [fIn_eq c m Z0 z hc]
  constructor
  · rw [T_iter_odd m _ hw]; unfold fOut
    have : 1 ≤ 4 * c * 3 ^ m := Nat.mul_pos (Nat.mul_pos (by norm_num) (by omega)) (by positivity)
    have e : 3 ^ m * (16 * (Z0 + z) + 4 * c) = 16 * 3 ^ m * (Z0 + z) + 4 * c * 3 ^ m := by ring
    rw [e]; omega
  · intro i hi
    rw [T_iter_odd_mid m _ i hi hw]
    have : 16 * (Z0 + z) + 4 * c ≤ 3 ^ i * (2 ^ (m - i) * (16 * (Z0 + z) + 4 * c)) := by
      have a1 : 1 ≤ 3 ^ i := Nat.one_le_pow _ _ (by norm_num)
      have a2 : 1 ≤ 2 ^ (m - i) := Nat.one_le_two_pow
      calc 16 * (Z0 + z) + 4 * c = 1 * (1 * (16 * (Z0 + z) + 4 * c)) := by ring
        _ ≤ _ := Nat.mul_le_mul a1 (Nat.mul_le_mul a2 le_rfl)
    omega

theorem fOut_ge (A0 d1 m Z0 z : ℕ) (hA : 1 ≤ A0) : Z0 + z ≤ fOut A0 d1 m Z0 z := by
  unfold fOut
  have : Z0 + z ≤ A0 * 3 ^ m * (Z0 + z) := by
    have : 1 ≤ A0 * 3 ^ m := Nat.mul_pos (by omega) (by positivity)
    nlinarith
  omega

theorem fam_orbit (p m Z0 z : ℕ) (hp : p < 4) (hW : 1 ≤ Z0 + z) :
    collatzT^[MOf p m] (fIn (cOf p) m Z0 z) = fOut (A0Of p) (d1Of p) m Z0 z ∧
      ∀ i, i ≤ MOf p m → Z0 + z ≤ collatzT^[i] (fIn (cOf p) m Z0 z) := by
  have hc : 1 ≤ cOf p := by unfold cOf; split_ifs <;> norm_num
  obtain ⟨o1, o2⟩ := fIn_orbit_m (cOf p) m Z0 z hc hW
  have s1 := T_fOut 16 (4 * cOf p) m Z0 z (by omega) (by norm_num) (by omega) hW
  have s2 := T_fOut 24 (6 * cOf p) m Z0 z (by omega) (by norm_num) (by omega) hW
  rw [show 3 * 16 / 2 = 24 by norm_num, show 3 * (4 * cOf p) / 2 = 6 * cOf p by omega] at s1
  rw [show 3 * 24 / 2 = 36 by norm_num, show 3 * (6 * cOf p) / 2 = 9 * cOf p by omega] at s2
  have g16 := fOut_ge 16 (4 * cOf p) m Z0 z (by norm_num)
  have g24 := fOut_ge 24 (6 * cOf p) m Z0 z (by norm_num)
  have g36 := fOut_ge 36 (9 * cOf p) m Z0 z (by norm_num)
  have it1 : collatzT^[m + 1] (fIn (cOf p) m Z0 z) = fOut 24 (6 * cOf p) m Z0 z := by
    rw [Function.iterate_succ_apply', o1, s1]
  have it2 : collatzT^[m + 2] (fIn (cOf p) m Z0 z) = fOut 36 (9 * cOf p) m Z0 z := by
    rw [show m + 2 = (m + 1) + 1 from rfl, Function.iterate_succ_apply', it1, s2]
  have hall : ∀ i, i ≤ m + 2 → Z0 + z ≤ collatzT^[i] (fIn (cOf p) m Z0 z) := by
    intro i hi
    rcases (show i ≤ m ∨ i = m + 1 ∨ i = m + 2 by omega) with h | h | h
    · exact o2 i h
    · rw [h, it1]; exact g24
    · rw [h, it2]; exact g36
  rcases (show p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 by omega) with rfl | rfl | rfl | rfl
  · simp only [MOf, A0Of, d1Of, cOf] at *; norm_num at *
    exact ⟨it2, hall⟩
  · simp only [MOf, A0Of, d1Of, cOf] at *; norm_num at *
    exact ⟨it1, fun i hi => hall i (by omega)⟩
  · simp only [MOf, A0Of, d1Of, cOf] at *; norm_num at *
    exact ⟨it2, hall⟩
  · simp only [MOf, A0Of, d1Of, cOf] at *; norm_num at *
    exact ⟨o1, o2⟩

theorem three_pow_even_mod4 (j : ℕ) : 3 ^ (2 * j) % 4 = 1 := by
  rw [pow_mul, Nat.pow_mod]; norm_num

theorem fOut_mod4' (A0 d1 P W : ℕ) (hA : A0 % 4 = 0) (hP : P % 4 = 1) (hd : 1 ≤ d1) :
    (A0 * P * W + (d1 * P - 1)) % 4 = (d1 + 3) % 4 := by
  obtain ⟨a', rfl⟩ : ∃ a', A0 = 4 * a' := ⟨A0 / 4, by omega⟩
  obtain ⟨t, rfl⟩ : ∃ t, P = 4 * t + 1 := ⟨P / 4, by omega⟩
  rw [show 4 * a' * (4 * t + 1) * W = 4 * (a' * (4 * t + 1) * W) by ring,
    show d1 * (4 * t + 1) = 4 * (d1 * t) + d1 by ring]
  omega

theorem fOut_mod4 (p j Z0 z : ℕ) (hp : p < 4) :
    fOut (A0Of p) (d1Of p) (2 * j) Z0 z % 4 = p := by
  unfold fOut
  have hA : A0Of p % 4 = 0 := by unfold A0Of; split_ifs <;> norm_num
  have hd : 1 ≤ d1Of p := by unfold d1Of; split_ifs <;> norm_num
  rw [fOut_mod4' _ _ _ _ hA (three_pow_even_mod4 j) hd]
  rcases (show p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 by omega) with rfl | rfl | rfl | rfl <;>
    simp [d1Of]

theorem fIn_mod4 (p m Z0 z : ℕ) : fIn (cOf p) m Z0 z % 4 = 3 := by
  unfold fIn
  have hc : 1 ≤ cOf p := by unfold cOf; split_ifs <;> norm_num
  have hc3 : cOf p ≤ 3 := by unfold cOf; split_ifs <;> norm_num
  rw [show 2 ^ (m + 4) * (Z0 + z) = 4 * (2 ^ (m + 2) * (Z0 + z)) by rw [pow_add, pow_add]; ring,
    show 2 ^ (m + 2) * cOf p = 4 * (2 ^ m * cOf p) by rw [pow_add]; ring]
  have : 1 ≤ 2 ^ m * cOf p := Nat.mul_pos (by positivity) (by omega)
  omega

/-! Exponential decay of the bad-window fraction against polynomials -/

theorem exp_beats_quad (A B T : ℝ) (hA : 0 ≤ A) (hB : 0 ≤ B) (hT : 0 ≤ T) :
    ∃ Q1 : ℕ, ∀ Q, Q1 ≤ Q → (63 / 64 : ℝ) ^ Q * (A + B * ((Q : ℝ) + T) ^ 2) ≤ 1 := by
  have h1 : Filter.Tendsto (fun n : ℕ => (n : ℝ) ^ 2 / (64 / 63 : ℝ) ^ n) Filter.atTop (nhds 0) :=
    tendsto_pow_const_div_const_pow_of_one_lt 2 (by norm_num)
  have h2 : Filter.Tendsto (fun n : ℕ => (63 / 64 : ℝ) ^ n) Filter.atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  have e1 := (tendsto_order.1 h1).2 (1 / (4 * B + 1)) (by positivity)
  have e2 := (tendsto_order.1 h2).2 (1 / (2 * (A + 2 * B * T ^ 2) + 1)) (by positivity)
  obtain ⟨N1, hN1⟩ := Filter.eventually_atTop.mp e1
  obtain ⟨N2, hN2⟩ := Filter.eventually_atTop.mp e2
  refine ⟨max N1 N2, fun Q hQ => ?_⟩
  have a1 := hN1 Q (le_trans (le_max_left _ _) hQ)
  have a2 := hN2 Q (le_trans (le_max_right _ _) hQ)
  have hq : (63 / 64 : ℝ) ^ Q * (Q : ℝ) ^ 2 = (Q : ℝ) ^ 2 / (64 / 63 : ℝ) ^ Q := by
    have : (63 / 64 : ℝ) ^ Q = ((64 / 63 : ℝ) ^ Q)⁻¹ := by rw [← inv_pow, inv_div]
    rw [this, mul_comm]; exact (div_eq_mul_inv _ _).symm
  have hpos : (0 : ℝ) ≤ (63 / 64 : ℝ) ^ Q := by positivity
  have hsq : ((Q : ℝ) + T) ^ 2 ≤ 2 * (Q : ℝ) ^ 2 + 2 * T ^ 2 := by nlinarith [sq_nonneg ((Q : ℝ) - T)]
  have b1 : (63 / 64 : ℝ) ^ Q * (Q : ℝ) ^ 2 ≤ 1 / (4 * B + 1) := by rw [hq]; exact a1.le
  have b2 : (63 / 64 : ℝ) ^ Q ≤ 1 / (2 * (A + 2 * B * T ^ 2) + 1) := a2.le
  have c1 : (63 / 64 : ℝ) ^ Q * (A + B * ((Q : ℝ) + T) ^ 2) ≤
      (63 / 64 : ℝ) ^ Q * (A + 2 * B * T ^ 2) + 2 * B * ((63 / 64 : ℝ) ^ Q * (Q : ℝ) ^ 2) := by
    have := mul_le_mul_of_nonneg_left hsq (mul_nonneg hpos hB)
    nlinarith
  have c2 : 2 * B * ((63 / 64 : ℝ) ^ Q * (Q : ℝ) ^ 2) ≤ 1 / 2 := by
    have := mul_le_mul_of_nonneg_left b1 (by positivity : (0 : ℝ) ≤ 2 * B)
    have : 2 * B * (1 / (4 * B + 1)) ≤ 1 / 2 := by
      rw [mul_one_div, div_le_div_iff₀ (by positivity) (by norm_num)]; nlinarith
    linarith
  have c3 : (63 / 64 : ℝ) ^ Q * (A + 2 * B * T ^ 2) ≤ 1 / 2 := by
    have hAB : 0 ≤ A + 2 * B * T ^ 2 := by positivity
    have := mul_le_mul_of_nonneg_right b2 hAB
    have : 1 / (2 * (A + 2 * B * T ^ 2) + 1) * (A + 2 * B * T ^ 2) ≤ 1 / 2 := by
      rw [one_div_mul_eq_div, div_le_div_iff₀ (by positivity) (by norm_num)]; nlinarith
    linarith
  linarith

/-! The quadratic round: the column weights `b` form a coboundary -/

theorem quad_fam (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (B C : ℝ)
    (hAD : AlmostDecrease r a b X B C) (hcyc : CycNonneg r b) (K1 : ℝ) (hK1 : 0 ≤ K1)
    (hdec : ∀ x, 2 * r + 14 ≤ h x →
      |energy r a b x - ∑ i ∈ Finset.Ico (r + 4) (h x - r - 7),
        (i : ℝ) * redQ r b (colPattern (r + 3) x i)| ≤ K1 * (h x + 1))
    (p j Q N : ℕ) (hp : p < 4) (hj : 4 ≤ j) (hN : 4 * j + 2 * Lwin Q (r + 3) + 2 * r + 30 ≤ N)
    (hX : X ≤ 2 ^ N) :
    ∃ So Si : ℝ, ((j : ℝ) - 4) * ((N : ℝ) - (r + 3)) ≤ So - Si ∧ 0 ≤ Si ∧
      ((N : ℝ) - (r + 3) - 1) ^ 2 / 4 ≤ So ∧
      mu Q (r + 3) p (redQ r b) * So - mu Q (r + 3) 3 (redQ r b) * Si ≤
      K1 * (2 * N + 6 * j + 20) + B + C +
        (wnorm b + 2 * wnorm (pot r b)) * (2 * j + 4 + Ssync Q (r + 3) : ℝ) ^ 2 +
        2 * (wnorm b + 2 * wnorm (pot r b)) * beta Q (r + 3) * ((N : ℝ) + 3 * j) ^ 2 +
        6 * (wnorm b + 2 * wnorm (pot r b)) * ((N : ℝ) + 3 * j) := by
  set m := 2 * j with hm
  set Z0 := 2 ^ N with hZ0
  set D := A0Of p * 3 ^ m * Z0 + (d1Of p * 3 ^ m - 1) with hD
  have hP : 1 ≤ 3 ^ m := Nat.one_le_pow _ _ (by norm_num)
  have h9 : 2 ^ (3 * j) ≤ 3 ^ m := by
    rw [hm, pow_mul, pow_mul]; exact le_trans (by norm_num) (nine_pow_ge j)
  have h16 : 3 ^ m ≤ 2 ^ (4 * j) := by
    rw [hm, pow_mul, pow_mul]; exact le_trans (nine_pow_le j) (by norm_num)
  have hfac : A0Of p * 3 ^ m = 2 ^ aOOf p * AmOf p m := by
    rcases (show p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 by omega) with rfl | rfl | rfl | rfl <;>
      simp [A0Of, aOOf, AmOf, pow_succ] <;> ring
  have hAodd : AmOf p m % 2 = 1 := by
    rcases (show p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 by omega) with rfl | rfl | rfl | rfl <;>
      simp [AmOf, Nat.pow_mod]
  have hc1 : 1 ≤ cOf p := by unfold cOf; split_ifs <;> norm_num
  have hc3 : cOf p ≤ 3 := by unfold cOf; split_ifs <;> norm_num
  have hA0 : 16 ≤ A0Of p ∧ A0Of p ≤ 36 := by unfold A0Of; split_ifs <;> norm_num
  have hd1 : 4 ≤ d1Of p ∧ d1Of p ≤ 27 := by unfold d1Of; split_ifs <;> norm_num
  have haO : 2 ≤ aOOf p ∧ aOOf p ≤ 4 := by unfold aOOf; split_ifs <;> norm_num
  have hMm : m ≤ MOf p m ∧ MOf p m ≤ m + 2 := by unfold MOf; split_ifs <;> omega
  have hNm : m + 2 ≤ N := by unfold Lwin at hN; omega
  apply f7_gen r a b X B C hAD hcyc K1 hK1 hdec j Q N p (aOOf p) (AmOf p m)
    (D / 2 ^ aOOf p) (D % 2 ^ aOOf p) (A0Of p * 3 ^ m) D (m + 4) Z0 (2 ^ (m + 2) * cOf p - 1)
    (MOf p m) (fun z => fIn (cOf p) m Z0 z) (fun z => fOut (A0Of p) (d1Of p) m Z0 z)
    hj hN hX
  · intro z; simp only [fIn]; ring_nf
  · have : 2 ^ (m + 2) * cOf p < 2 ^ (m + 4) := by
      rw [show 2 ^ (m + 4) = 2 ^ (m + 2) * 4 by rw [pow_add, pow_add]; ring]
      exact Nat.mul_lt_mul_of_pos_left (by omega) (by positivity)
    omega
  · omega
  · intro z; exact fIn_mod4 p m Z0 z
  · intro z
    show fOut (A0Of p) (d1Of p) m Z0 z = _
    have e : fOut (A0Of p) (d1Of p) m Z0 z = A0Of p * 3 ^ m * z + D := by
      simp only [fOut, hD]; ring
    rw [e, hfac]
    conv_lhs => rw [← Nat.div_add_mod D (2 ^ aOOf p)]
    ring
  · exact hAodd
  · exact Nat.mod_lt _ (by positivity)
  · exact haO
  · intro z; exact fOut_mod4 p j Z0 z hp
  · intro z; simp only [fOut, hD]; ring
  · calc 4 * 2 ^ (3 * j) ≤ 16 * 3 ^ m := by have := h9; omega
      _ ≤ A0Of p * 3 ^ m := Nat.mul_le_mul_right _ hA0.1
  · calc A0Of p * 3 ^ m ≤ 64 * 2 ^ (4 * j) := Nat.mul_le_mul (by omega) h16
      _ = 2 ^ (4 * j + 6) := by rw [pow_add]; ring
  · exact ⟨by omega, le_trans (by omega : MOf p m ≤ N) (le_of_lt Nat.lt_two_pow_self)⟩
  · intro z hz
    obtain ⟨o1, o2⟩ := fam_orbit p m Z0 z hp (by have := Nat.one_le_two_pow (n := N); omega)
    exact ⟨o1, fun i hi => le_trans (by omega) (o2 i hi)⟩
  · intro z hz
    simp only [fIn]
    have w1 : 2 ^ N ≤ Z0 + z := by omega
    have w2 : Z0 + z < 2 ^ (N + 1) := by rw [pow_succ]; omega
    have l1 : 2 ^ (m + 4) * 2 ^ N ≤ 2 ^ (m + 4) * (Z0 + z) := Nat.mul_le_mul_left _ w1
    have l2 : 2 ^ (m + 4) * (Z0 + z + 1) ≤ 2 ^ (m + 4) * 2 ^ (N + 1) :=
      Nat.mul_le_mul_left _ (by omega)
    have l3 : 2 ^ (m + 2) * cOf p < 2 ^ (m + 4) := by
      rw [show 2 ^ (m + 4) = 2 ^ (m + 2) * 4 by rw [pow_add, pow_add]; ring]
      exact Nat.mul_lt_mul_of_pos_left (by omega) (by positivity)
    have e1 : 2 ^ (N + (m + 4)) = 2 ^ (m + 4) * 2 ^ N := by rw [← pow_add]; ring_nf
    have e2 : 2 ^ (N + (m + 4) + 1) = 2 ^ (m + 4) * 2 ^ (N + 1) := by rw [← pow_add]; ring_nf
    have e4 : 2 ^ (m + 4) * (Z0 + z + 1) = 2 ^ (m + 4) * (Z0 + z) + 2 ^ (m + 4) := by ring
    rw [e4] at l2
    rw [e1, e2]
    constructor <;> omega
  · intro z hz
    simp only [fOut]
    have w1 : 2 ^ N ≤ Z0 + z := by omega
    have w2 : Z0 + z < 2 ^ (N + 1) := by rw [pow_succ]; omega
    have l1 : 16 * 2 ^ (3 * j) * 2 ^ N ≤ A0Of p * 3 ^ m * (Z0 + z) :=
      Nat.mul_le_mul (Nat.mul_le_mul hA0.1 h9) w1
    have l2 : A0Of p * 3 ^ m * (Z0 + z + 1) ≤ 36 * 2 ^ (4 * j) * 2 ^ (N + 1) :=
      Nat.mul_le_mul (Nat.mul_le_mul hA0.2 h16) (Nat.succ_le_of_lt w2)
    have hdA : d1Of p ≤ A0Of p := by unfold d1Of A0Of; split_ifs <;> omega
    have l3 : d1Of p * 3 ^ m ≤ A0Of p * 3 ^ m := Nat.mul_le_mul_right _ hdA
    have l4 : 1 ≤ d1Of p * 3 ^ m := Nat.mul_pos (by omega) hP
    have e1 : 2 ^ (N + 3 * j + 1) * 8 = 16 * 2 ^ (3 * j) * 2 ^ N := by
      rw [pow_succ, pow_add]; ring
    have e2 : 2 ^ (N + 4 * j + 8) = 128 * (2 ^ (4 * j) * 2 ^ (N + 1)) := by
      rw [show N + 4 * j + 8 = (4 * j + (N + 1)) + 7 by ring, pow_add, pow_add]; ring
    have e3 : 36 * 2 ^ (4 * j) * 2 ^ (N + 1) = 36 * (2 ^ (4 * j) * 2 ^ (N + 1)) := by ring
    have e4 : A0Of p * 3 ^ m * (Z0 + z + 1) = A0Of p * 3 ^ m * (Z0 + z) + A0Of p * 3 ^ m := by ring
    have p1 : 1 ≤ 2 ^ (N + 3 * j + 1) := Nat.one_le_two_pow
    rw [e2]; rw [e3, e4] at l2
    constructor <;> omega

set_option maxHeartbeats 4000000 in
theorem quad_mu_small (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) :
    ∀ p < 4, ∀ ε > 0, ∀ Q0, ∃ Q ≥ Q0, mu Q (r + 3) p (redQ r b) ≤ ε := by
  intro p hp ε hε Q0
  have hcyc := cyc_b r a b X D hLB
  obtain ⟨K1, hK1, hdec⟩ := qdec r a b
  set Ff := wnorm b + 2 * wnorm (pot r b) with hFf
  have hFf0 : 0 ≤ Ff := by have := wnorm_nonneg b; have := wnorm_nonneg (pot r b); linarith
  have hB := hAD.1
  have hC := hAD.2.1
  set E1 := 3 * K1 + 3 + 12 * Ff with hE1
  have hE10 : 0 < E1 := by rw [hE1]; linarith
  obtain ⟨j0, hj0⟩ := exists_nat_gt (4 * E1 / ε)
  set j := j0 + 5 with hj
  have hjr : 4 * E1 / ε < (j : ℝ) - 4 := by
    have : (j0 : ℝ) + 1 = (j : ℝ) - 4 := by simp only [hj]; push_cast; ring
    linarith
  obtain ⟨T0, hT0⟩ : ∃ T0 : ℕ, T0 = j + (r + 3) + 10 := ⟨_, rfl⟩
  obtain ⟨N0, hN0a, hN0b, hN0c, hN0d, hN0e, hN0f⟩ : ∃ N0 : ℕ,
      4 * j + 2 * r + 30 + 4 * (r + 3) + 8 ≤ N0 ∧ X ≤ N0 ∧ 6 * j + 20 ≤ N0 ∧ 2 * ((r + 3) + 1) ≤ N0 ∧
      B + C ≤ (N0 : ℝ) ∧ 32 * E1 / ε ≤ (N0 : ℝ) := by
    refine ⟨4 * j + 2 * r + 30 + 4 * (r + 3) + 8 + X + 6 * j + 20 + 2 * (r + 3) + 2 + ⌈B + C⌉₊ +
      ⌈32 * E1 / ε⌉₊, by omega, by omega, by omega, by omega, ?_, ?_⟩
    · have := Nat.le_ceil (B + C); push_cast; linarith [Nat.cast_nonneg (α := ℝ) X,
        Nat.cast_nonneg (α := ℝ) j, Nat.cast_nonneg (α := ℝ) r, Nat.cast_nonneg (α := ℝ) (r + 3),
        Nat.cast_nonneg (α := ℝ) ⌈32 * E1 / ε⌉₊]
    · have := Nat.le_ceil (32 * E1 / ε); push_cast; linarith [Nat.cast_nonneg (α := ℝ) X,
        Nat.cast_nonneg (α := ℝ) j, Nat.cast_nonneg (α := ℝ) r, Nat.cast_nonneg (α := ℝ) (r + 3),
        Nat.cast_nonneg (α := ℝ) ⌈B + C⌉₊]
  obtain ⟨Nq, hNq1, hNq2⟩ : ∃ Nq : ℕ, 12 ≤ Nq ∧ 36 * Ff ≤ (Nq : ℝ) := by
    refine ⟨36 * ⌈Ff⌉₊ + 12, by omega, ?_⟩
    have := Nat.le_ceil Ff; push_cast; linarith
  obtain ⟨Q1, hQ1⟩ := exp_beats_quad (8 * Ff * N0) (8 * Ff * Nq) T0
    (mul_nonneg (mul_nonneg (by norm_num) hFf0) (Nat.cast_nonneg _))
    (mul_nonneg (mul_nonneg (by norm_num) hFf0) (Nat.cast_nonneg _)) (Nat.cast_nonneg _)
  obtain ⟨Q, hQ0, hQ1'⟩ : ∃ Q, Q0 ≤ Q ∧ Q1 ≤ Q := ⟨max Q0 Q1, le_max_left _ _, le_max_right _ _⟩
  refine ⟨Q, hQ0, ?_⟩
  obtain ⟨N, hN⟩ : ∃ N : ℕ, N = N0 + Nq * (Q + T0) ^ 2 := ⟨_, rfl⟩
  have hNr' : (N : ℝ) = N0 + Nq * ((Q : ℝ) + T0) ^ 2 := by rw [hN]; push_cast; ring
  have hsq : Q + T0 ≤ (Q + T0) ^ 2 := by nlinarith
  have hLw : Lwin Q (r + 3) = 6 * Q + 2 * (r + 3) + 4 := rfl
  have hSs : Ssync Q (r + 3) = 6 * Q + (r + 3) + 2 := rfl
  have hNN0 : N0 ≤ N := by rw [hN]; omega
  have cN : 4 * j + 2 * Lwin Q (r + 3) + 2 * r + 30 ≤ N := by
    rw [hLw]
    have : 12 * Q ≤ Nq * (Q + T0) ^ 2 :=
      le_trans (by nlinarith : 12 * Q ≤ 12 * (Q + T0) ^ 2) (Nat.mul_le_mul_right _ hNq1)
    rw [hN]; omega
  have cX : X ≤ 2 ^ N := le_trans (by omega : X ≤ N) (le_of_lt Nat.lt_two_pow_self)
  have hβ := beta_nonneg Q (r + 3)
  have hβN : 8 * Ff * beta Q (r + 3) * N ≤ 1 := by
    have := hQ1 Q hQ1'
    rw [beta_eq, hNr']
    calc 8 * Ff * (63 / 64 : ℝ) ^ Q * ((N0 : ℝ) + Nq * ((Q : ℝ) + T0) ^ 2) =
        (63 / 64 : ℝ) ^ Q * (8 * Ff * N0 + 8 * Ff * Nq * ((Q : ℝ) + T0) ^ 2) := by ring
      _ ≤ 1 := this
  have hN0N : (N0 : ℝ) ≤ N := by exact_mod_cast hNN0
  have hNr : (6 * j + 20 : ℝ) ≤ N := by
    have : (6 * j + 20 : ℝ) ≤ N0 := by exact_mod_cast hN0c
    linarith
  have hNR : 2 * (((r : ℝ) + 3) + 1) ≤ N := by
    have : (2 * (((r : ℝ) + 3) + 1)) ≤ N0 := by exact_mod_cast hN0d
    linarith
  have hNBC : B + C ≤ N := by linarith
  have hNE : 32 * E1 / ε ≤ N := by linarith
  have hNS : Ff * (2 * j + 4 + Ssync Q (r + 3) : ℝ) ^ 2 ≤ N := by
    have h1 : (2 * j + 4 + Ssync Q (r + 3) : ℝ) ≤ 6 * ((Q : ℝ) + T0) := by
      have : 2 * j + 4 + Ssync Q (r + 3) ≤ 6 * (Q + T0) := by rw [hSs, hT0]; omega
      exact_mod_cast this
    have h2 : (0 : ℝ) ≤ 2 * j + 4 + Ssync Q (r + 3) := by positivity
    have h3 : (2 * j + 4 + Ssync Q (r + 3) : ℝ) ^ 2 ≤ 36 * ((Q : ℝ) + T0) ^ 2 := by nlinarith
    have h7 : (0 : ℝ) ≤ ((Q : ℝ) + T0) ^ 2 := by positivity
    have h8 : (0 : ℝ) ≤ N0 := by positivity
    calc Ff * (2 * j + 4 + Ssync Q (r + 3) : ℝ) ^ 2 ≤ Ff * (36 * ((Q : ℝ) + T0) ^ 2) :=
          mul_le_mul_of_nonneg_left h3 hFf0
      _ = (36 * Ff) * ((Q : ℝ) + T0) ^ 2 := by ring
      _ ≤ (Nq : ℝ) * ((Q : ℝ) + T0) ^ 2 := mul_le_mul_of_nonneg_right hNq2 h7
      _ ≤ N := by rw [hNr']; linarith
  have hNpos : (0 : ℝ) < N := by linarith
  have hErr : K1 * (2 * N + 6 * j + 20) + B + C + Ff * (2 * j + 4 + Ssync Q (r + 3) : ℝ) ^ 2 +
      2 * Ff * beta Q (r + 3) * ((N : ℝ) + 3 * j) ^ 2 + 6 * Ff * ((N : ℝ) + 3 * j) ≤ N * E1 := by
    have a1 : K1 * (2 * N + 6 * j + 20) ≤ 3 * K1 * N := by nlinarith
    have a2 : ((N : ℝ) + 3 * j) ≤ 2 * N := by linarith
    have a3 : 2 * Ff * beta Q (r + 3) * ((N : ℝ) + 3 * j) ^ 2 ≤ N := by
      have : ((N : ℝ) + 3 * j) ^ 2 ≤ 4 * (N : ℝ) ^ 2 := by nlinarith
      have h0 : 0 ≤ 2 * Ff * beta Q (r + 3) := mul_nonneg (mul_nonneg (by norm_num) hFf0) hβ
      have := mul_le_mul_of_nonneg_left this h0
      nlinarith
    have a4 : 6 * Ff * ((N : ℝ) + 3 * j) ≤ 12 * Ff * N := by nlinarith
    rw [hE1]; nlinarith
  obtain ⟨So3, Si3, g3, si3, q3, k3⟩ := quad_fam r a b X B C hAD hcyc K1 hK1 hdec 3 j Q N
    (by norm_num) (by omega) cN cX
  obtain ⟨So, Si, g, si, q, k⟩ := quad_fam r a b X B C hAD hcyc K1 hK1 hdec p j Q N
    hp (by omega) cN cX
  have hmu3 : 0 ≤ mu Q (r + 3) 3 (redQ r b) := mu_nonneg_redQ r b hcyc Q 3 (by norm_num)
  have hj4 : (0 : ℝ) < (j : ℝ) - 4 := by
    have : (0 : ℝ) ≤ 4 * E1 / ε := div_nonneg (by linarith) hε.le
    linarith
  have hNR' : (N : ℝ) / 2 ≤ (N : ℝ) - (r + 3) := by linarith
  -- the class 3 mean
  have m3 : mu Q (r + 3) 3 (redQ r b) ≤ ε / 2 := by
    have h1 : mu Q (r + 3) 3 (redQ r b) * (((j : ℝ) - 4) * ((N : ℝ) - (r + 3))) ≤ N * E1 := by
      have := mul_le_mul_of_nonneg_left g3 hmu3
      linarith
    have h2 : mu Q (r + 3) 3 (redQ r b) * (((j : ℝ) - 4) * ((N : ℝ) / 2)) ≤ N * E1 := by
      have : ((j : ℝ) - 4) * ((N : ℝ) / 2) ≤ ((j : ℝ) - 4) * ((N : ℝ) - (r + 3)) :=
        mul_le_mul_of_nonneg_left hNR' hj4.le
      have := mul_le_mul_of_nonneg_left this hmu3
      linarith
    have h3 : mu Q (r + 3) 3 (redQ r b) * ((j : ℝ) - 4) ≤ 2 * E1 := by
      have : mu Q (r + 3) 3 (redQ r b) * ((j : ℝ) - 4) * N ≤ 2 * E1 * N := by nlinarith
      exact le_of_mul_le_mul_right this hNpos
    have h4 : 4 * E1 / ε * ε = 4 * E1 := by field_simp
    have h5 : mu Q (r + 3) 3 (redQ r b) * (4 * E1 / ε) ≤ 2 * E1 := by
      have := mul_le_mul_of_nonneg_left hjr.le hmu3
      linarith
    by_contra hcon
    push_neg at hcon
    have : ε / 2 * (4 * E1 / ε) < mu Q (r + 3) 3 (redQ r b) * (4 * E1 / ε) :=
      mul_lt_mul_of_pos_right hcon (div_pos (by linarith) hε)
    have : ε / 2 * (4 * E1 / ε) = 2 * E1 := by field_simp; ring
    linarith
  -- comparison of class `p` with class 3
  by_contra hcon
  push_neg at hcon
  have hSiSo : Si ≤ So := by
    have : (0 : ℝ) ≤ ((j : ℝ) - 4) * ((N : ℝ) - (r + 3)) := by
      have : (0 : ℝ) ≤ (N : ℝ) - (r + 3) := by linarith
      exact mul_nonneg hj4.le this
    linarith
  have hSo : (N : ℝ) ^ 2 / 16 ≤ So := by
    have : (N : ℝ) / 2 ≤ (N : ℝ) - (r + 3) - 1 := by linarith
    have h0 : (0 : ℝ) ≤ (N : ℝ) / 2 := by positivity
    have : ((N : ℝ) / 2) ^ 2 ≤ ((N : ℝ) - (r + 3) - 1) ^ 2 := by nlinarith
    nlinarith
  have hdiff : (mu Q (r + 3) p (redQ r b) - mu Q (r + 3) 3 (redQ r b)) * So ≤ N * E1 := by
    have := mul_le_mul_of_nonneg_left hSiSo hmu3
    nlinarith
  have hgap : ε / 2 < mu Q (r + 3) p (redQ r b) - mu Q (r + 3) 3 (redQ r b) := by linarith
  have hSo0 : 0 < So := lt_of_lt_of_le (by positivity) hSo
  have t1 : ε / 2 * So < N * E1 := lt_of_lt_of_le (mul_lt_mul_of_pos_right hgap hSo0) hdiff
  have t2 : ε / 2 * ((N : ℝ) ^ 2 / 16) ≤ ε / 2 * So := mul_le_mul_of_nonneg_left hSo (by linarith)
  have h32 : 32 * E1 ≤ ε * N := by
    have := hNE; rw [div_le_iff₀ hε] at this; linarith
  have t3 : (N : ℝ) * (ε * N) < N * (32 * E1) := by nlinarith
  have t4 := lt_of_mul_lt_mul_left t3 hNpos.le
  linarith

theorem b_red_zero (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C)
    (x c : ℕ) (hc : r + 4 ≤ c) (hx : 2 ^ (c + r + 6) ≤ x) : red r b x c = 0 :=
  vanish r b (cyc_b r a b X D hLB) (quad_mu_small r a b X D B C hLB hAD) x c hc hx

/-! The linear decomposition after summation by parts -/

/-- The top configuration: a wide pattern below the top of `x`. -/
def thetaOf (r x : ℕ) : Pattern (3 * r + 13) := colPattern (3 * r + 13) x (h x - (r + 9))

noncomputable def kap1 (r : ℕ) (b : Pattern r → ℝ) (θ : Pattern (3 * r + 13)) : ℝ :=
  pot r b (subPat (3 * r + 13) (r + 2) 0 θ) +
    ∑ k ∈ Finset.range (2 * r + 13), b (subPat (3 * r + 13) r k θ)

noncomputable def kap0 (r : ℕ) (a b : Pattern r → ℝ) (θ : Pattern (3 * r + 13)) : ℝ :=
  -pot r b (subPat (3 * r + 13) (r + 2) 0 θ) +
    ∑ k ∈ Finset.range (2 * r + 13),
      (a (subPat (3 * r + 13) r k θ) + (k : ℝ) * b (subPat (3 * r + 13) r k θ))

noncomputable def aT (r : ℕ) (a b : Pattern r → ℝ) (σ : Pattern (r + 2)) : ℝ :=
  a (subPat (r + 2) r 0 σ) - pot r b σ

set_option maxHeartbeats 4000000 in
theorem ldec (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) :
    ∃ KB : ℝ, 0 ≤ KB ∧ ∀ x, 2 ^ (2 * r + 20) ≤ x →
      |energy r a b x - ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)), aT r a b (colPattern (r + 2) x i) -
        ((h x - (r + 9) : ℕ) : ℝ) * kap1 r b (thetaOf r x)| ≤ KB := by
  set Wa := wnorm a
  set Wb := wnorm b
  set Kp := wnorm (pot r b)
  have hWa : 0 ≤ Wa := wnorm_nonneg a
  have hWb : 0 ≤ Wb := wnorm_nonneg b
  have hKp : 0 ≤ Kp := wnorm_nonneg _
  set K0 := ((r : ℝ) + 4) * (Wa + ((r : ℝ) + 4) * Wb) + ((r : ℝ) + 4) * Kp + Kp +
    (2 * (r : ℝ) + 13) * (Wa + (2 * (r : ℝ) + 13) * Wb) with hK0
  refine ⟨K0, by positivity, fun x hx => ?_⟩
  have hhx := lt_h_of_le x _ hx
  set c0 := r + 4
  set c2 := h x - (r + 9)
  set H := h x + r + 4
  have hc02 : c0 ≤ c2 := by omega
  have hc2H : c2 ≤ H := by omega
  have hE : energy r a b x = ∑ i ∈ Finset.range c0,
        (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) +
      ∑ i ∈ Finset.Ico c0 c2, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) +
      ∑ i ∈ Finset.Ico c2 H, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) := by
    unfold energy
    rw [← Finset.sum_range_add_sum_Ico _ hc2H, ← Finset.sum_range_add_sum_Ico _ hc02]
  -- the middle: `b` is a coboundary
  have hb : ∀ i ∈ Finset.Ico c0 c2, b (colPattern r x i) =
      pot r b (colPattern (r + 2) x (i + 1)) - pot r b (colPattern (r + 2) x i) := by
    intro i hi
    have hi' := Finset.mem_Ico.mp hi
    have := b_red_zero r a b X D B C hLB hAD x i (by omega)
      (two_pow_le_of_h x _ (by omega) (by omega))
    unfold red at this; linarith
  have hmid : ∑ i ∈ Finset.Ico c0 c2, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) =
      ∑ i ∈ Finset.Ico c0 c2, aT r a b (colPattern (r + 2) x i) +
        (((c2 : ℝ) - 1) * pot r b (colPattern (r + 2) x c2) -
          ((c0 : ℝ) - 1) * pot r b (colPattern (r + 2) x c0)) := by
    have hab := abel_sum (fun i => pot r b (colPattern (r + 2) x i)) c0 c2 hc02
    have e1 : ∑ i ∈ Finset.Ico c0 c2, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) =
        ∑ i ∈ Finset.Ico c0 c2, a (colPattern r x i) +
        ∑ i ∈ Finset.Ico c0 c2, (i : ℝ) * (pot r b (colPattern (r + 2) x (i + 1)) -
          pot r b (colPattern (r + 2) x i)) := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl (fun i hi => by rw [hb i hi])
    have e2 : ∑ i ∈ Finset.Ico c0 c2, aT r a b (colPattern (r + 2) x i) =
        ∑ i ∈ Finset.Ico c0 c2, a (colPattern r x i) -
          ∑ i ∈ Finset.Ico c0 c2, pot r b (colPattern (r + 2) x i) := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      unfold aT; rw [← colPattern_sub (r + 2) r 0 x i (by omega), Nat.add_zero]
    rw [e1, e2]; try simp only at hab
    rw [hab]; ring
  -- the top: read from the top configuration
  have htop : ∑ i ∈ Finset.Ico c2 H, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i)) =
      (c2 : ℝ) * (∑ k ∈ Finset.range (2 * r + 13), b (subPat (3 * r + 13) r k (thetaOf r x))) +
      ∑ k ∈ Finset.range (2 * r + 13), (a (subPat (3 * r + 13) r k (thetaOf r x)) +
        (k : ℝ) * b (subPat (3 * r + 13) r k (thetaOf r x))) := by
    rw [Finset.sum_Ico_eq_sum_range, show H - c2 = 2 * r + 13 by omega, Finset.mul_sum,
      ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun k hk => ?_)
    have hk' := Finset.mem_range.mp hk
    rw [colPattern_sub (3 * r + 13) r k x c2 (by omega)]
    unfold thetaOf
    push_cast; ring
  have hst : colPattern (r + 2) x c2 = subPat (3 * r + 13) (r + 2) 0 (thetaOf r x) := by
    unfold thetaOf; exact colPattern_sub (3 * r + 13) (r + 2) 0 x c2 (by omega)
  rw [hE, hmid, htop]
  unfold kap1
  rw [← hst]
  have hc2c : ((h x - (r + 9) : ℕ) : ℝ) = c2 := rfl
  rw [hc2c]
  -- the remaining terms are bounded
  set P1 := ∑ i ∈ Finset.range c0, (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))
  set PT := ∑ k ∈ Finset.range (2 * r + 13), (a (subPat (3 * r + 13) r k (thetaOf r x)) +
        (k : ℝ) * b (subPat (3 * r + 13) r k (thetaOf r x)))
  set p2 := pot r b (colPattern (r + 2) x c2)
  set p0 := pot r b (colPattern (r + 2) x c0)
  have hb1 : |P1| ≤ ((r : ℝ) + 4) * (Wa + ((r : ℝ) + 4) * Wb) := by
    have := abs_sum_le_card (Finset.range c0)
      (fun i => a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))
      (Wa + ((r : ℝ) + 4) * Wb) (fun i hi => by
        have hi' : (i : ℝ) ≤ r + 4 := by
          have := Finset.mem_range.mp hi; exact_mod_cast (by omega : i ≤ r + 4)
        have := abs_le_wnorm a (colPattern r x i)
        have := abs_le_wnorm b (colPattern r x i)
        calc _ ≤ |a (colPattern r x i)| + |(i : ℝ) * b (colPattern r x i)| := abs_add_le _ _
          _ ≤ _ := by
            rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ i)]
            nlinarith [abs_nonneg (b (colPattern r x i)), Nat.cast_nonneg (α := ℝ) i])
    simpa [c0] using this
  have hbT : |PT| ≤ (2 * (r : ℝ) + 13) * (Wa + (2 * (r : ℝ) + 13) * Wb) := by
    have := abs_sum_le_card (Finset.range (2 * r + 13))
      (fun k => a (subPat (3 * r + 13) r k (thetaOf r x)) +
        (k : ℝ) * b (subPat (3 * r + 13) r k (thetaOf r x)))
      (Wa + (2 * (r : ℝ) + 13) * Wb) (fun k hk => by
        have hk' : (k : ℝ) ≤ 2 * r + 13 := by
          have := Finset.mem_range.mp hk; exact_mod_cast (by omega : k ≤ 2 * r + 13)
        have := abs_le_wnorm a (subPat (3 * r + 13) r k (thetaOf r x))
        have := abs_le_wnorm b (subPat (3 * r + 13) r k (thetaOf r x))
        calc _ ≤ |a (subPat (3 * r + 13) r k (thetaOf r x))| +
              |(k : ℝ) * b (subPat (3 * r + 13) r k (thetaOf r x))| := abs_add_le _ _
          _ ≤ _ := by
            rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ k)]
            nlinarith [abs_nonneg (b (subPat (3 * r + 13) r k (thetaOf r x))),
              Nat.cast_nonneg (α := ℝ) k])
    simpa using this
  have hp2 := abs_le_wnorm (pot r b) (colPattern (r + 2) x c2)
  have hp0 := abs_le_wnorm (pot r b) (colPattern (r + 2) x c0)
  have hc0r : ((c0 : ℝ) - 1) = (r : ℝ) + 3 := by simp only [c0]; push_cast; ring
  rw [hc0r]
  have : P1 + (∑ i ∈ Finset.Ico c0 c2, aT r a b (colPattern (r + 2) x i) +
      (((c2 : ℝ) - 1) * p2 - ((r : ℝ) + 3) * p0)) +
      ((c2 : ℝ) * ∑ k ∈ Finset.range (2 * r + 13), b (subPat (3 * r + 13) r k (thetaOf r x)) + PT) -
      ∑ i ∈ Finset.Ico c0 c2, aT r a b (colPattern (r + 2) x i) -
      (c2 : ℝ) * (p2 + ∑ k ∈ Finset.range (2 * r + 13), b (subPat (3 * r + 13) r k (thetaOf r x))) =
      P1 - p2 - ((r : ℝ) + 3) * p0 + PT := by ring
  rw [this]
  have h3 : |((r : ℝ) + 3) * p0| ≤ ((r : ℝ) + 4) * Kp := by
    rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (r : ℝ) + 3)]
    nlinarith [abs_nonneg p0]
  have := abs_add_le (P1 - p2 - ((r : ℝ) + 3) * p0) PT
  have := abs_sub (P1 - p2) (((r : ℝ) + 3) * p0)
  have := abs_sub P1 p2
  linarith

/-! Residue classes, the maximal top coefficient and the shifted weight -/

def cls {ρ : ℕ} (σ : Pattern ρ) : ℕ := (if σ.1 then 1 else 0) + (if σ.2.1 then 2 else 0)

theorem cls_colPattern (ρ x i : ℕ) : cls (colPattern ρ x i) = x % 4 := by
  unfold cls colPattern
  simp only
  rcases (show x % 4 = 0 ∨ x % 4 = 1 ∨ x % 4 = 2 ∨ x % 4 = 3 by omega) with h | h | h | h
  · have : collatzT x = x / 2 := collatzT_of_even (by omega)
    simp [show ¬ x % 2 = 1 by omega, this, show ¬ x / 2 % 2 = 1 by omega, h]
  · have : collatzT x = (3 * x + 1) / 2 := collatzT_of_odd (by omega)
    simp [show x % 2 = 1 by omega, this, show ¬ (3 * x + 1) / 2 % 2 = 1 by omega, h]
  · have : collatzT x = x / 2 := collatzT_of_even (by omega)
    simp [show ¬ x % 2 = 1 by omega, this, show x / 2 % 2 = 1 by omega, h]
  · have : collatzT x = (3 * x + 1) / 2 := collatzT_of_odd (by omega)
    simp [show x % 2 = 1 by omega, this, show (3 * x + 1) / 2 % 2 = 1 by omega, h]

def topSet (r p : ℕ) : Set (Pattern (3 * r + 13)) :=
  {θ | ∃ x, x % 4 = p ∧ 2 ^ (4 * r + 23) ≤ x ∧ thetaOf r x = θ}

noncomputable def kmax (r : ℕ) (b : Pattern r → ℝ) (p : ℕ) : ℝ := sSup (kap1 r b '' topSet r p)

theorem topSet_nonempty (r p : ℕ) (hp : p < 4) : (topSet r p).Nonempty :=
  ⟨_, 4 * 2 ^ (4 * r + 23) + p, by omega, by omega, rfl⟩

theorem kap_le_kmax (r : ℕ) (b : Pattern r → ℝ) (x : ℕ) (hx : 2 ^ (4 * r + 23) ≤ x) :
    kap1 r b (thetaOf r x) ≤ kmax r b (x % 4) :=
  le_csSup ((Set.toFinite _).image _).bddAbove ⟨_, ⟨x, rfl, hx, rfl⟩, rfl⟩

theorem kmax_attained (r : ℕ) (b : Pattern r → ℝ) (p : ℕ) (hp : p < 4) :
    ∃ x, x % 4 = p ∧ 2 ^ (4 * r + 23) ≤ x ∧ kap1 r b (thetaOf r x) = kmax r b p := by
  have hne : (kap1 r b '' topSet r p).Nonempty := (topSet_nonempty r p hp).image _
  obtain ⟨θ, ⟨x, h1, h2, rfl⟩, hθ⟩ := hne.csSup_mem ((Set.toFinite _).image _)
  exact ⟨x, h1, h2, hθ⟩

/-- The shifted constant weight of the linear round. -/
noncomputable def aS (r : ℕ) (a b : Pattern r → ℝ) (σ : Pattern (r + 2)) : ℝ :=
  aT r a b σ + kmax r b (cls σ)

theorem lin_energy (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) :
    ∃ KE : ℝ, 0 ≤ KE ∧ ∀ x, 2 ^ (4 * r + 23) ≤ x →
      energy r a b x ≤ psum (r + 2) (aS r a b) x (r + 4) (h x - (r + 9)) + KE ∧
      (kap1 r b (thetaOf r x) = kmax r b (x % 4) →
        psum (r + 2) (aS r a b) x (r + 4) (h x - (r + 9)) - KE ≤ energy r a b x) := by
  obtain ⟨KB, hKB, hdec⟩ := ldec r a b X D B C hLB hAD
  set Km := |kmax r b 0| + |kmax r b 1| + |kmax r b 2| + |kmax r b 3|
  have hKm : ∀ p < 4, |kmax r b p| ≤ Km := by
    intro p hp
    rcases (show p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 by omega) with rfl | rfl | rfl | rfl <;>
      simp only [Km] <;> linarith [abs_nonneg (kmax r b 0), abs_nonneg (kmax r b 1),
        abs_nonneg (kmax r b 2), abs_nonneg (kmax r b 3)]
  refine ⟨KB + ((r : ℝ) + 4) * Km, by positivity, fun x hx => ?_⟩
  have hx2 : 2 ^ (2 * r + 20) ≤ x := le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hx
  have hd := hdec x hx2
  have hhx := lt_h_of_le x _ hx
  set c2 := h x - (r + 9)
  set p := x % 4
  have hp : p < 4 := Nat.mod_lt _ (by norm_num)
  have hps : psum (r + 2) (aS r a b) x (r + 4) c2 =
      ∑ i ∈ Finset.Ico (r + 4) c2, aT r a b (colPattern (r + 2) x i) +
        ((c2 : ℝ) - (r + 4)) * kmax r b p := by
    unfold psum aS
    rw [Finset.sum_add_distrib]
    congr 1
    rw [Finset.sum_congr rfl (fun i _ => by rw [cls_colPattern]), Finset.sum_const, Nat.card_Ico,
      nsmul_eq_mul]
    push_cast [show r + 4 ≤ c2 by omega]; ring
  have hk := kap_le_kmax r b x hx
  have hc2 : (0 : ℝ) ≤ c2 := by positivity
  have hm := hKm p hp
  have hm' : |((r : ℝ) + 4) * kmax r b p| ≤ ((r : ℝ) + 4) * Km := by
    rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (r : ℝ) + 4)]
    exact mul_le_mul_of_nonneg_left hm (by positivity)
  have e1 := (abs_le.mp hd).1
  have e2 := (abs_le.mp hd).2
  have e3 := (abs_le.mp hm').1
  have e4 := (abs_le.mp hm').2
  constructor
  · have : (c2 : ℝ) * kap1 r b (thetaOf r x) ≤ (c2 : ℝ) * kmax r b p :=
      mul_le_mul_of_nonneg_left hk hc2
    rw [hps]; nlinarith
  · intro heq
    rw [hps, ← heq]; nlinarith

/-! Forcing the top configuration -/

theorem emu_div (L x : ℕ) (hL : 8 ≤ L) : emu L x / 2 ^ (L - 6) = 64 * x + 63 := by
  obtain ⟨M, rfl⟩ : ∃ M, L = M + 8 := ⟨L - 8, by omega⟩
  unfold emu
  rw [show M + 8 - 6 = M + 2 by omega]
  apply div_of_eq _ _ _ (2 ^ (M + 2) - 4 + x % 4)
  · have e1 : 2 ^ (M + 8) = 64 * 2 ^ (M + 2) := by
      rw [show M + 8 = 6 + (M + 2) by omega, pow_add]; norm_num
    rw [e1]
    have : 4 ≤ 2 ^ (M + 2) := by rw [pow_add]; have := Nat.one_le_two_pow (n := M); omega
    zify [this, show 4 ≤ 64 * 2 ^ (M + 2) by omega]; ring
  · have : 4 ≤ 2 ^ (M + 2) := by rw [pow_add]; have := Nat.one_le_two_pow (n := M); omega
    have := Nat.mod_lt x (show 0 < 4 by norm_num)
    omega

theorem emu_local (L x y : ℕ) (hL : 8 ≤ L) (hx : 1 ≤ x) (hy4 : y % 4 = x % 4)
    (hyq : y / 2 ^ (L - 6) = 64 * x + 63) :
    h y = h x + L ∧ h (collatzT y) = h (collatzT x) + L ∧
      ∀ ρ0 k, colPattern ρ0 y (L + 1 + ρ0 + k) = colPattern ρ0 x (1 + ρ0 + k) := by
  obtain ⟨he4, hhe, hheT, hemu⟩ := emu_spec L x (by omega) hx
  set e := emu L x
  have heq := emu_div L x hL
  have y64 : y / 2 ^ (L - 6) % 64 = 63 := by rw [hyq]; omega
  have e64 : e / 2 ^ (L - 6) % 64 = 63 := by rw [heq]; omega
  obtain ⟨cy, cyT⟩ := ones6 y (L - 6) y64
  obtain ⟨ce, ceT⟩ := ones6 e (L - 6) e64
  have hW : y / 2 ^ (L - 6 + 3 - 1) = e / 2 ^ (L - 6 + 3 - 1) := by
    rw [show L - 6 + 3 - 1 = (L - 6) + 2 by omega, pow_add, ← Nat.div_div_eq_div_mul,
      ← Nat.div_div_eq_div_mul, hyq, heq]
  obtain ⟨hpy, hpyT⟩ := par_of_mod4 y e (by rw [hy4, he4])
  have hE4 : e / 2 ^ (L - 6 + 3 - 1) = 16 * x + 15 := by
    rw [show L - 6 + 3 - 1 = (L - 6) + 2 by omega, pow_add, ← Nat.div_div_eq_div_mul, heq]; omega
  have hq1 : 1 ≤ e / 2 ^ (L - 6 + 3 - 1) := by rw [hE4]; omega
  have hq2 : 1 ≤ collatzT e / 2 ^ (L - 6 + 3 - 1) := by
    have h16 : 16 ≤ e / 2 ^ (L - 6 + 3 - 1) := by rw [hE4]; omega
    rw [Nat.le_div_iff_mul_le (by positivity)] at h16 ⊢
    have := collatzT_ge e
    omega
  obtain ⟨m1, m2, up⟩ := full_agree y e (L - 6 + 3) (L - 6 + 3) (by omega) (by omega) hpy hpyT hW
    (fun _ => by rw [cy, ce]) (fun _ => by rw [cyT, ceT]) hq1 hq2
  refine ⟨by omega, by omega, fun ρ0 k => ?_⟩
  rw [up ρ0 _ (by omega), show L + 1 + ρ0 + k + (L - 6 + 3) - (L - 6 + 3) = L + 1 + ρ0 + k by omega,
    hemu]

theorem top_force (r xs y L : ℕ) (hL : 8 ≤ L) (hxs : 2 ^ (4 * r + 23) ≤ xs)
    (hy4 : y % 4 = xs % 4) (hyq : y / 2 ^ (L - 6) = 64 * xs + 63) :
    thetaOf r y = thetaOf r xs ∧ h y = h xs + L := by
  have hx1 : 1 ≤ xs := le_trans Nat.one_le_two_pow hxs
  obtain ⟨hh, -, hpat⟩ := emu_local L xs y hL hx1 hy4 hyq
  have hhx := lt_h_of_le xs _ hxs
  refine ⟨?_, hh⟩
  unfold thetaOf
  have := hpat (3 * r + 13) (h xs - (r + 9) - 1 - (3 * r + 13))
  rw [show L + 1 + (3 * r + 13) + (h xs - (r + 9) - 1 - (3 * r + 13)) = h y - (r + 9) by omega,
    show 1 + (3 * r + 13) + (h xs - (r + 9) - 1 - (3 * r + 13)) = h xs - (r + 9) by omega] at this
  exact this

/-! Pumping constant weights -/

theorem pump_psum (ρ : ℕ) (w : Pattern ρ → ℝ) (x c c' a Cc : ℕ) (hc : ρ + 2 ≤ c) (hcc : c < c')
    (hst : colPattern (ρ + 2) x c = colPattern (ρ + 2) x c') (hx : 2 ^ (c' + (ρ + 2) + 2) ≤ x)
    (ha : a ≤ c) (hC : c' + 1 ≤ h x - Cc) :
    ∀ k, psum ρ w (pump (ρ + 2) x c c' k) a (h (pump (ρ + 2) x c c' k) - Cc) =
      psum ρ w x a (h x - Cc) + k * psum ρ w x c c' := by
  intro k
  induction k with
  | zero => simp [pump]
  | succ k ih =>
    obtain ⟨lowk, hhk, -, -, upk⟩ := pump_spec (ρ + 2) x c c' (by omega) hc hcc hst hx k
    obtain ⟨lowk1, hhk1, -, -, -⟩ := pump_spec (ρ + 2) x c c' (by omega) hc hcc hst hx (k + 1)
    set y := pump (ρ + 2) x c c' (k + 1)
    set z := pump (ρ + 2) x c c' k
    have hzlen : c' + 1 ≤ h z - Cc := by rw [hhk]; omega
    have hylen : c' + 1 ≤ h y - Cc := by rw [hhk1]; omega
    rw [psum_split ρ w y a c' (h y - Cc) (by omega) (by omega)]
    have e1 : psum ρ w y a c' = psum ρ w x a c' :=
      psum_congr ρ w y x a c' (fun i _ hi => lowk1 ρ i (by omega))
    have e2 : psum ρ w z a c = psum ρ w x a c :=
      psum_congr ρ w z x a c (fun i _ hi => lowk ρ i (by omega))
    have e3 : psum ρ w y c' (h y - Cc) = psum ρ w z c (h z - Cc) := by
      have := psum_shift ρ w y z c' c (h z - Cc - c) (fun m _ => by
        have := upk ρ (m + 1)
        rw [show c' - (ρ + 2) + 1 + ρ + (m + 1) = c' + m by omega,
          show c - (ρ + 2) + 1 + ρ + (m + 1) = c + m by omega] at this
        exact this)
      rw [show c' + (h z - Cc - c) = h y - Cc by rw [hhk1, hhk]; push_cast; ring_nf; omega,
        show c + (h z - Cc - c) = h z - Cc by omega] at this
      exact this
    rw [e1, e3]
    rw [psum_split ρ w z a c (h z - Cc) ha (by omega)] at ih
    rw [e2] at ih
    have e4 : psum ρ w x a c' = psum ρ w x a c + psum ρ w x c c' :=
      psum_split ρ w x a c c' ha hcc.le
    push_cast
    linarith

/-! Closed walks of the shifted weight are nonnegative -/

set_option maxHeartbeats 4000000 in
theorem lin_cyc (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) :
    CycNonneg (r + 2) (aS r a b) := by
  intro x c c' hc hcc hx hst
  by_contra hneg
  push_neg at hneg
  obtain ⟨KE, hKE, hlin⟩ := lin_energy r a b X D B C hLB hAD
  obtain ⟨K, hK⟩ : ∃ K, K = c' + r + 6 := ⟨_, rfl⟩
  obtain ⟨y, hy⟩ : ∃ y, y = x % 2 ^ K + 2 ^ (K + 4 * r + 30) := ⟨_, rfl⟩
  have hxl : 2 ^ K ≤ x := by
    have e : K = c' + (r + 2) + 4 := by omega
    rw [e]; exact hx
  have hhx := lt_h_of_le x _ hxl
  have hhxT := h_le_T x (le_trans Nat.one_le_two_pow hxl)
  have hymod : y % 2 ^ K = x % 2 ^ K := by
    rw [hy, show 2 ^ (K + 4 * r + 30) = 2 ^ K * 2 ^ (4 * r + 30) by rw [← pow_add]; ring,
      Nat.add_mul_mod_self_left, Nat.mod_mod]
  have hylo : 2 ^ (K + 4 * r + 30) ≤ y := by omega
  have hyhi : y < 2 ^ (K + 4 * r + 31) := by
    have := Nat.mod_lt x (show 0 < 2 ^ K by positivity)
    have : 2 ^ K ≤ 2 ^ (K + 4 * r + 30) := pow_le_pow_right₀ (by norm_num) (by omega)
    rw [pow_succ]; omega
  have hhy : h y = K + 4 * r + 31 := by
    have := lt_h_of_le y _ hylo; have := h_le_of_lt y _ hyhi (by omega); omega
  have hhyT := h_le_T y (le_trans Nat.one_le_two_pow hylo)
  have hlow : ∀ ρ0 i, i + ρ0 + 2 ≤ K → colPattern ρ0 y i = colPattern ρ0 x i := by
    intro ρ0 i hi
    exact lower_agree ρ0 y x K i (by omega) hymod (by omega) (by omega) (by omega) (by omega) hi
  have hsty : colPattern (r + 2 + 2) y c = colPattern (r + 2 + 2) y c' := by
    rw [hlow _ c (by omega), hlow _ c' (by omega)]; exact hst
  have hcyc : psum (r + 2) (aS r a b) y c c' = psum (r + 2) (aS r a b) x c c' :=
    psum_congr _ _ y x c c' (fun i _ hi => hlow _ i (by omega))
  have hy' : 2 ^ (c' + (r + 2 + 2) + 2) ≤ y := le_trans (pow_le_pow_right₀ (by norm_num) (by omega))
    hylo
  have hpp := pump_psum (r + 2) (aS r a b) y c c' (r + 4) (r + 9) (by omega) hcc hsty hy' (by omega)
    (by rw [hhy]; omega)
  obtain ⟨cyc, hcy⟩ : ∃ cyc, cyc = psum (r + 2) (aS r a b) x c c' := ⟨_, rfl⟩
  obtain ⟨P0, hP0⟩ : ∃ P0, P0 = psum (r + 2) (aS r a b) y (r + 4) (h y - (r + 9)) := ⟨_, rfl⟩
  rw [← hcy] at hneg hcyc
  simp only [hcyc, ← hP0] at hpp
  obtain ⟨k, hk⟩ := exists_nat_gt ((P0 + KE + D) / (-cyc))
  obtain ⟨n, hn⟩ : ∃ n, n = k + X + 4 * r + 23 := ⟨_, rfl⟩
  obtain ⟨-, hhn, -, -, -⟩ := pump_spec (r + 2 + 2) y c c' (by omega) (by omega) hcc hsty hy' n
  obtain ⟨yn, hyn⟩ : ∃ yn, yn = pump (r + 2 + 2) y c c' n := ⟨_, rfl⟩
  rw [← hyn] at hhn
  have hhyn : n + 1 ≤ h yn := by
    rw [hhn]; have : n ≤ n * (c' - c) := Nat.le_mul_of_pos_right _ (by omega); omega
  have hyn1 : 2 ^ n ≤ yn := two_pow_le_of_h yn n (by omega) (by omega)
  have hyn2 : 2 ^ (4 * r + 23) ≤ yn :=
    le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hyn1
  have hyX : X ≤ yn := le_trans (le_trans (by omega) (le_of_lt Nat.lt_two_pow_self)) hyn1
  have hE1 := (hlin yn hyn2).1
  have hE2 := hLB.2.2 yn hyX
  rw [hyn, hpp n] at hE1
  have hcneg : 0 < -cyc := by linarith
  have hkk : (P0 + KE + D) < k * (-cyc) := by
    have := (div_lt_iff₀ hcneg).mp hk; linarith
  have hnk : (k : ℝ) ≤ n := by exact_mod_cast (by omega : k ≤ n)
  have : (k : ℝ) * (-cyc) ≤ n * (-cyc) := mul_le_mul_of_nonneg_right hnk hcneg.le
  rw [hyn] at hE2
  linarith

/-! The linear comparisons -/

theorem lin_dec (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) :
    ∃ KL : ℝ, 0 ≤ KL ∧ ∀ x, 2 ^ (4 * r + 23) ≤ x →
      energy r a b x ≤ ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)),
        redQ (r + 2) (aS r a b) (colPattern (r + 5) x i) + KL ∧
      (kap1 r b (thetaOf r x) = kmax r b (x % 4) →
        ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)),
          redQ (r + 2) (aS r a b) (colPattern (r + 5) x i) - KL ≤ energy r a b x) := by
  obtain ⟨KE, hKE, hlin⟩ := lin_energy r a b X D B C hLB hAD
  set Kp := wnorm (pot (r + 2) (aS r a b))
  have hKp : 0 ≤ Kp := wnorm_nonneg _
  refine ⟨KE + 2 * Kp, by positivity, fun x hx => ?_⟩
  have hhx := lt_h_of_le x _ hx
  have he := psum_eq_red (r + 2) (aS r a b) x (r + 4) (h x - (r + 9)) (by omega)
  have hsum : ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)), red (r + 2) (aS r a b) x i =
      ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)),
        redQ (r + 2) (aS r a b) (colPattern (r + 5) x i) :=
    Finset.sum_congr rfl (fun i _ => red_eq_redQ _ _ _ _)
  rw [hsum] at he
  have p1 := abs_le_wnorm (pot (r + 2) (aS r a b)) (colPattern (r + 2 + 2) x (r + 4))
  have p2 := abs_le_wnorm (pot (r + 2) (aS r a b)) (colPattern (r + 2 + 2) x (h x - (r + 9)))
  obtain ⟨l1, l2⟩ := hlin x hx
  have a1 := (abs_le.mp p1); have a2 := (abs_le.mp p2)
  refine ⟨by rw [he] at l1; linarith [a1.1, a1.2, a2.1, a2.2], fun hk => ?_⟩
  have := l2 hk; rw [he] at this; linarith [a1.1, a1.2, a2.1, a2.2]

set_option maxHeartbeats 4000000 in
/-- The linear comparison along a long-odd family with a forced top. -/
theorem lf7_gen (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) (KL : ℝ) (hKL : 0 ≤ KL)
    (hdec : ∀ x, 2 ^ (4 * r + 23) ≤ x →
      energy r a b x ≤ ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)),
        redQ (r + 2) (aS r a b) (colPattern (r + 5) x i) + KL ∧
      (kap1 r b (thetaOf r x) = kmax r b (x % 4) →
        ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)),
          redQ (r + 2) (aS r a b) (colPattern (r + 5) x i) - KL ≤ energy r a b x))
    (j Q N L Ht p aO A' eO dO A d aI eI dI M : ℕ) (inz outz : ℕ → ℕ)
    (hj : r + 8 ≤ j) (hN : 2 * j + 2 * Lwin Q (r + 5) + 8 * r + 60 ≤ N) (hX : X ≤ 2 ^ N)
    (hNL : N + 3 * j + 9 ≤ L) (hLN : L ≤ 2 * N)
    (hinE : ∀ z, inz z = 2 ^ aI * (1 * z + eI) + dI) (hdI : dI < 2 ^ aI) (haI : aI = 2 * j + 4)
    (hin3 : ∀ z, inz z % 4 = 3) (hones : ∀ z, inz z % 2 ^ (2 * j + 2) = 2 ^ (2 * j + 2) - 1)
    (houtE : ∀ z, outz z = 2 ^ aO * (A' * z + eO) + dO) (hA' : A' % 2 = 1) (hdO : dO < 2 ^ aO)
    (haO : 2 ≤ aO ∧ aO ≤ 4) (houtp : ∀ z, outz z % 4 = p)
    (houtA : ∀ z, outz z = A * z + d) (hA1 : 2 ^ L ≤ 2 ^ (N + 10) * A)
    (hA2 : 4 * A ≤ 2 ^ (N + 1 - (r + 5) - Ssync Q (r + 5))) (hA0 : 1 ≤ A)
    (hM : 1 ≤ M ∧ M ≤ 2 ^ N)
    (horb : ∀ z < 2 ^ N, collatzT^[M] (inz z) = outz z ∧ ∀ i, i ≤ M → 2 ^ N ≤ collatzT^[i] (inz z))
    (hinb : ∀ z < 2 ^ N, 2 ^ (N + aI) ≤ inz z ∧ inz z < 2 ^ (N + aI + Ht))
    (houtb : ∀ z < 2 ^ N, 2 ^ L ≤ outz z)
    (htop : ∀ z < 2 ^ N, kap1 r b (thetaOf r (outz z)) = kmax r b p) :
    mu Q (r + 5) p (redQ (r + 2) (aS r a b)) * ((L : ℝ) - (r + 5) - 8 - Ssync Q (r + 5)) -
      mu Q (r + 5) 3 (redQ (r + 2) (aS r a b)) * ((N : ℝ) - (r + 5) - 2 - Ssync Q (r + 5)) ≤
      redQ (r + 2) (aS r a b) (qOnes (r + 5)) * (2 * j + 2) +
      (wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b))) *
        (2 * (r + 5 : ℝ) + Ssync Q (r + 5) + 18 + Ht + 8200 +
          beta Q (r + 5) * ((L : ℝ) + N)) + 2 * KL + B + C := by
  set R := r + 5 with hR
  set f := redQ (r + 2) (aS r a b)
  set Ff := wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b)) with hFf
  set S := Ssync Q R with hS
  set Lw := Lwin Q R with hLw
  have hcyc := lin_cyc r a b X D B C hLB hAD
  have hLS : Lw = S + R + 2 := by simp only [hLw, hS, Lwin, Ssync]; ring
  have hSdef : S = 6 * Q + R + 2 := by rw [hS]; rfl
  have hFf0 : 0 ≤ Ff := by
    have := wnorm_nonneg (aS r a b); have := wnorm_nonneg (pot (r + 2) (aS r a b)); linarith
  have hfb : ∀ q, |f q| ≤ Ff := fun q => redQ_abs_le (r + 2) (aS r a b) q
  have hfΦ : ∀ p ω, 0 ≤ f (Phi Q R p ω) ∧ f (Phi Q R p ω) ≤ Ff := fun p ω =>
    ⟨redQ_Phi_nonneg (r + 2) (aS r a b) hcyc Q p ω, le_trans (le_abs_self _) (hfb _)⟩
  have hfpos : ∀ x i, r + 4 ≤ i → 2 ^ (i + r + 7) ≤ x → 0 ≤ f (colPattern R x i) := by
    intro x i hi hx; show 0 ≤ redQ (r + 2) (aS r a b) (colPattern (r + 2 + 3) x i)
    rw [← red_eq_redQ]; exact red_nonneg (r + 2) (aS r a b) hcyc x i (by omega)
      (by rw [show i + (r + 2) + 5 = i + r + 7 by ring]; exact hx)
  have hp : p < 4 := by have := houtp 0; omega
  have hmu0 : 0 ≤ mu Q R p f := mu_nonneg_redQ (r + 2) (aS r a b) hcyc Q p hp
  have hmu3 : 0 ≤ mu Q R 3 f := mu_nonneg_redQ (r + 2) (aS r a b) hcyc Q 3 (by norm_num)
  set αo := S + 4 with hαo
  set γ := N + 1 - R with hγ
  set βo := L - R - 4 with hβo'
  set αi := aI + S with hαi
  set βi := N + aI - R - 2 with hβi'
  set lam1 := f (qOnes R) with hlam
  have hlam0 : 0 ≤ lam1 := by
    have := ones_pattern R (2 ^ (2 * R + 10) - 1) (2 * R + 10) (R + 3) (by
      rw [Nat.mod_eq_of_lt (by have := Nat.one_le_two_pow (n := 2 * R + 10); omega)])
      le_rfl (by omega) (by
        have h1 : 2 ^ (R + 3 + R + 4) * 2 ≤ 2 ^ (2 * R + 10) := by
          rw [← pow_succ]; exact pow_le_pow_right₀ (by norm_num) (by omega)
        have := Nat.one_le_two_pow (n := R + 3 + R + 4); omega)
    rw [hlam, ← this]
    exact hfpos _ _ (by omega) (by
      have h1 : 2 ^ (R + 3 + r + 7) * 2 ≤ 2 ^ (2 * R + 10) := by
        rw [← pow_succ]; exact pow_le_pow_right₀ (by norm_num) (by omega)
      have := Nat.one_le_two_pow (n := R + 3 + r + 7); omega)
  -- per member inequality
  have perz : ∀ z < 2 ^ N,
      ∑ i ∈ Finset.Ico αo βo, f (colPattern R (outz z) i) ≤
        ∑ i ∈ Finset.Ico αi βi, f (colPattern R (inz z) i) +
          (lam1 * (2 * j + 2) + Ff * (2 * (R : ℝ) + S + 18 + Ht) + 2 * KL + B + C) := by
    intro z hz
    have ob := houtb z hz
    obtain ⟨ib1, ib2⟩ := hinb z hz
    have hho1 := lt_h_of_le _ _ ob
    have hhi1 := lt_h_of_le _ _ ib1
    have hhi2 := h_le_of_lt _ _ ib2 (by omega)
    obtain ⟨horb', hmid⟩ := horb z hz
    have hlaw := law_apply r a b X B C hAD M (inz z) (2 ^ N) hM.1 hX Nat.one_le_two_pow hmid
    rw [horb'] at hlaw
    have hCm : C * (M : ℝ) / ((2 ^ N : ℕ) : ℝ) ≤ C := by
      have hC := hAD.2.1
      have : (M : ℝ) ≤ ((2 ^ N : ℕ) : ℝ) := by exact_mod_cast hM.2
      have hZr : (0 : ℝ) < ((2 ^ N : ℕ) : ℝ) := by positivity
      rw [mul_div_assoc]
      calc C * ((M : ℝ) / ((2 ^ N : ℕ) : ℝ)) ≤ C * 1 := mul_le_mul_of_nonneg_left
            ((div_le_one hZr).mpr this) hC
        _ = C := mul_one C
    have hOl : 2 ^ (4 * r + 23) ≤ outz z := le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) ob
    have hIl : 2 ^ (4 * r + 23) ≤ inz z := le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) ib1
    have dO := (hdec (outz z) hOl).2 (by rw [houtp z]; exact htop z hz)
    have dI := (hdec (inz z) hIl).1
    change ∑ i ∈ Finset.Ico (r + 4) (h (outz z) - (r + 9)), f (colPattern R (outz z) i) - KL ≤ _
      at dO
    change _ ≤ ∑ i ∈ Finset.Ico (r + 4) (h (inz z) - (r + 9)), f (colPattern R (inz z) i) + KL
      at dI
    have sO : ∑ i ∈ Finset.Ico αo βo, f (colPattern R (outz z) i) ≤
        ∑ i ∈ Finset.Ico (r + 4) (h (outz z) - (r + 9)), f (colPattern R (outz z) i) := by
      apply Finset.sum_le_sum_of_subset_of_nonneg
      · intro i hi; have := Finset.mem_Ico.mp hi; exact Finset.mem_Ico.mpr ⟨by omega, by omega⟩
      · intro i hi _
        have := Finset.mem_Ico.mp hi
        exact hfpos _ i (by omega) (two_pow_le_of_h _ _ (by omega) (by omega))
    -- the input: ones, a bounded number of other columns, and the uniform block
    have sI : ∑ i ∈ Finset.Ico (r + 4) (h (inz z) - (r + 9)), f (colPattern R (inz z) i) ≤
        lam1 * (2 * j + 2) + Ff * (2 * (R : ℝ) + S + 18 + Ht) +
          ∑ i ∈ Finset.Ico αi βi, f (colPattern R (inz z) i) := by
      set U := h (inz z) - (r + 9)
      set V := max U βi
      have hUV : U ≤ V := le_max_left _ _
      have hβV : βi ≤ V := le_max_right _ _
      have hVU : V ≤ βi + (Ht - 2) := by
        have : U ≤ βi + (Ht - 2) := by omega
        exact max_le this (by omega)
      have hext : ∑ i ∈ Finset.Ico (r + 4) U, f (colPattern R (inz z) i) ≤
          ∑ i ∈ Finset.Ico (r + 4) V, f (colPattern R (inz z) i) := by
        apply Finset.sum_le_sum_of_subset_of_nonneg
        · intro i hi; have := Finset.mem_Ico.mp hi
          exact Finset.mem_Ico.mpr ⟨this.1, lt_of_lt_of_le this.2 hUV⟩
        · intro i hi hni
          have h1 := Finset.mem_Ico.mp hi
          have h2 : ¬ (r + 4 ≤ i ∧ i < U) := fun h => hni (Finset.mem_Ico.mpr h)
          have h3 : U ≤ i := by omega
          have h4 : i < βi := by
            rcases le_total U βi with h' | h'
            · have : V = βi := max_eq_right h'; omega
            · have : V = U := max_eq_left h'; omega
          exact hfpos _ i (by omega) (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) ib1)
      have c1 : r + 4 ≤ R + 3 := by omega
      have c2 : R + 3 ≤ 2 * j + 2 - R - 3 := by omega
      have c3 : 2 * j + 2 - R - 3 ≤ αi := by omega
      have c4 : αi ≤ βi := by omega
      rw [← Finset.sum_Ico_consecutive _ c1 (le_trans c2 (le_trans c3 (le_trans c4 hβV))),
        ← Finset.sum_Ico_consecutive _ c2 (le_trans c3 (le_trans c4 hβV)),
        ← Finset.sum_Ico_consecutive _ c3 (le_trans c4 hβV),
        ← Finset.sum_Ico_consecutive _ c4 hβV] at hext
      have hb : ∀ (s : Finset ℕ), ∑ i ∈ s, f (colPattern R (inz z) i) ≤ s.card * Ff := by
        intro s
        have := Finset.sum_le_card_nsmul s (fun i => f (colPattern R (inz z) i)) Ff
          (fun i _ => le_trans (le_abs_self _) (hfb _))
        simpa using this
      have hones' : ∑ i ∈ Finset.Ico (R + 3) (2 * j + 2 - R - 3), f (colPattern R (inz z) i) =
          ((2 * j + 2 - R - 3 - (R + 3) : ℕ) : ℝ) * lam1 := by
        rw [Finset.sum_congr rfl (fun i hi => by
          have := Finset.mem_Ico.mp hi
          rw [ones_pattern R (inz z) (2 * j + 2) i (hones z) this.1 (by omega)
            (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) ib1)])]
        rw [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul]
      have b1 := hb (Finset.Ico (r + 4) (R + 3))
      have b3 := hb (Finset.Ico (2 * j + 2 - R - 3) αi)
      have b5 := hb (Finset.Ico βi V)
      simp only [Nat.card_Ico] at b1 b3 b5
      have k1 : ((R + 3 - (r + 4) : ℕ) : ℝ) ≤ 4 := by exact_mod_cast (by omega)
      have k3 : ((αi - (2 * j + 2 - R - 3) : ℕ) : ℝ) ≤ (R : ℝ) + 5 + S := by
        have : αi - (2 * j + 2 - R - 3) ≤ R + 5 + S := by omega
        exact_mod_cast this
      have k5 : ((V - βi : ℕ) : ℝ) ≤ Ht := by exact_mod_cast (by omega)
      have k2 : ((2 * j + 2 - R - 3 - (R + 3) : ℕ) : ℝ) ≤ 2 * j + 2 := by exact_mod_cast (by omega)
      have m1 := mul_le_mul_of_nonneg_right k1 hFf0
      have m3 := mul_le_mul_of_nonneg_right k3 hFf0
      have m5 := mul_le_mul_of_nonneg_right k5 hFf0
      have m2 := mul_le_mul_of_nonneg_right k2 hlam0
      have hR5 : (5 : ℝ) ≤ R := by exact_mod_cast (by omega : 5 ≤ R)
      nlinarith
    linarith
  -- sum over the family
  have hsum := Finset.sum_le_sum (s := Finset.range (2 ^ N)) (fun z hz => perz z (Finset.mem_range.mp hz))
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
  have hO1 := fam_exact Q R aO A' eO dO N p f Ff (fun _ => (1 : ℝ)) αo γ
    hA' hdO haO.1 (fun z _ => by rw [← houtE z]; exact houtp z) (by omega) (by omega)
    (fun z hz => by
      rw [← houtE z]
      exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) (houtb z hz)) (hfΦ p)
    (fun z hz i h1 h2 => by
      rw [← houtE z]
      exact ⟨hfpos _ i (by omega) (le_trans (pow_le_pow_right₀ (by norm_num) (by omega))
        (houtb z hz)), le_trans (le_abs_self _) (hfb _)⟩) (fun i => by positivity)
  have hO2 := fam_ap Q R A d (2 ^ N) p f Ff (fun _ => (1 : ℝ)) γ βo
    hA0 (fun z _ => by rw [← houtA z]; exact houtp z) (by omega)
    (fun z hz => by
      rw [← houtA z]
      exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) (houtb z hz)) (hfΦ p)
    (fun z hz i h1 h2 => by
      rw [← houtA z]
      exact ⟨hfpos _ i (by omega) (le_trans (pow_le_pow_right₀ (by norm_num) (by omega))
        (houtb z hz)), le_trans (le_abs_self _) (hfb _)⟩) (fun i => by positivity)
  have hI := fam_exact Q R aI 1 eI dI N 3 f Ff (fun _ => (1 : ℝ)) αi βi
    (by norm_num) hdI (by omega) (fun z _ => by rw [← hinE z]; exact hin3 z)
    (by omega) (by omega)
    (fun z hz => by
      rw [← hinE z]
      exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) (hinb z hz).1) (hfΦ 3)
    (fun z hz i h1 h2 => by
      rw [← hinE z]
      exact ⟨hfpos _ i (by omega) (le_trans (pow_le_pow_right₀ (by norm_num) (by omega))
        (hinb z hz).1), le_trans (le_abs_self _) (hfb _)⟩) (fun i => by positivity)
  simp only [← houtE, one_mul] at hO1
  simp only [← houtA, one_mul] at hO2
  simp only [← hinE] at hI
  simp only [one_mul] at hI
  have split : ∑ z ∈ Finset.range (2 ^ N), ∑ i ∈ Finset.Ico αo βo, f (colPattern R (outz z) i) =
    ∑ z ∈ Finset.range (2 ^ N), ∑ i ∈ Finset.Ico αo γ, f (colPattern R (outz z) i) +
    ∑ z ∈ Finset.range (2 ^ N), ∑ i ∈ Finset.Ico γ βo, f (colPattern R (outz z) i) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun z _ => (Finset.sum_Ico_consecutive _ (by omega) (by omega)).symm)
  rw [split] at hsum
  have lo1 := (abs_le.mp hO1).1
  have lo2 := (abs_le.mp hO2).1
  have up1 := (abs_le.mp hI).2
  simp only [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul, mul_one] at lo1 lo2 up1
  -- window errors
  have hE := apErr_sum Q R A (2 ^ N) γ βo (by omega) (by omega) hA0
  have hZr : (0 : ℝ) < 2 ^ N := by positivity
  have hEsum : ∑ i ∈ Finset.Ico γ βo, apErr Q R i A (2 ^ N) ≤ 4100 * 2 ^ N := by
    have t1 : 4 * (2 : ℝ) ^ (βo + (Lw - S)) / (A : ℝ) ≤ 4096 * 2 ^ N := by
      rw [div_le_iff₀ (by exact_mod_cast hA0)]
      have hL2 : βo + (Lw - S) + 2 = L := by omega
      have h2 : (2 : ℝ) ^ L ≤ 2 ^ (N + 10) * A := by exact_mod_cast hA1
      have e : (2 : ℝ) ^ L = 2 ^ (βo + (Lw - S)) * 4 := by rw [← hL2, pow_add]; norm_num
      have e2 : (2 : ℝ) ^ (N + 10) = 2 ^ N * 1024 := by rw [pow_add]; norm_num
      rw [e, e2] at h2
      have : (0 : ℝ) ≤ 2 ^ N * A := by positivity
      linarith
    have t2 : 4 * (A : ℝ) * ((2 ^ N : ℕ) : ℝ) / 2 ^ (γ - S) ≤ 2 ^ N := by
      rw [div_le_iff₀ (by positivity)]
      have : (4 * A : ℝ) ≤ 2 ^ (γ - S) := by
        have h' : γ - S = N + 1 - (r + 5) - Ssync Q (r + 5) := by simp only [hγ, hS, hR]
        rw [h']; exact_mod_cast hA2
      push_cast; nlinarith
    have t3 : 2 * ((βo : ℝ) - γ) ≤ 3 * 2 ^ N := by
      have h0 : N - 1 < 2 ^ (N - 1) := Nat.lt_two_pow_self
      have h00 : 2 ^ N = 2 * 2 ^ (N - 1) := by rw [← pow_succ']; congr 1; omega
      have : 2 * (βo - γ) ≤ 3 * 2 ^ N := by omega
      have h' : ((βo : ℝ) - γ) = ((βo - γ : ℕ) : ℝ) := by push_cast [show γ ≤ βo by omega]; ring
      rw [h']; exact_mod_cast this
    push_cast at hE t2
    linarith
  have hb0 := beta_nonneg Q R
  have hAP : Ff * ∑ i ∈ Finset.Ico γ βo, 1 * (2 ^ N * beta Q R + 2 * apErr Q R i A (2 ^ N)) ≤
      Ff * (2 ^ N * beta Q R * ((βo : ℝ) - γ) + 2 * (4100 * 2 ^ N)) := by
    apply mul_le_mul_of_nonneg_left _ hFf0
    simp only [one_mul, Finset.sum_add_distrib, Finset.sum_const, Nat.card_Ico, nsmul_eq_mul,
      ← Finset.mul_sum]
    have : ((βo - γ : ℕ) : ℝ) = (βo : ℝ) - γ := by push_cast [show γ ≤ βo by omega]; ring
    rw [this]; nlinarith
  push_cast at lo1 lo2 up1 hsum
  have cO1 : ((γ - αo : ℕ) : ℝ) = (γ : ℝ) - αo := by push_cast [show αo ≤ γ by omega]; ring
  have cO2 : ((βo - γ : ℕ) : ℝ) = (βo : ℝ) - γ := by push_cast [show γ ≤ βo by omega]; ring
  have cI : ((βi - αi : ℕ) : ℝ) = (βi : ℝ) - αi := by push_cast [show αi ≤ βi by omega]; ring
  rw [cO1] at lo1; rw [cO2] at lo2; rw [cI] at up1
  have q1 : (βo : ℝ) + R + 4 = L := by exact_mod_cast (show βo + R + 4 = L by omega)
  have q2 : (αo : ℝ) = S + 4 := by simp only [hαo]; push_cast; ring
  have q3 : (R : ℝ) = r + 5 := by simp only [hR]; push_cast; ring
  have q4 : (βi : ℝ) + R + 2 = N + aI := by exact_mod_cast (show βi + R + 2 = N + aI by omega)
  have q5 : (αi : ℝ) = aI + S := by simp only [hαi]; push_cast; ring
  have eSo : ((L : ℝ) - (r + 5) - 8 - S) = ((γ : ℝ) - αo) + ((βo : ℝ) - γ) := by linarith
  have eSi : ((N : ℝ) - (r + 5) - 2 - S) = (βi : ℝ) - αi := by linarith
  have hSo : (γ : ℝ) - αo + ((βo : ℝ) - γ) ≤ L := by
    have : (βo : ℝ) ≤ L := by exact_mod_cast (by omega : βo ≤ L)
    linarith
  have hSi : (βi : ℝ) - αi ≤ N := by
    have : (βi : ℝ) ≤ N + αi := by exact_mod_cast (by omega : βi ≤ N + αi)
    linarith
  rw [eSo, eSi]
  have key : (2 : ℝ) ^ N * (mu Q R p f * (((γ : ℝ) - αo) + ((βo : ℝ) - γ)) -
      mu Q R 3 f * ((βi : ℝ) - αi)) ≤ 2 ^ N * ((lam1 * (2 * j + 2) +
        Ff * (2 * (R : ℝ) + S + 18 + Ht) + 2 * KL + B + C) +
        Ff * (beta Q R * (((γ : ℝ) - αo) + ((βo : ℝ) - γ) + ((βi : ℝ) - αi))) + Ff * 8200) := by
    simp only [one_mul] at lo2 hAP
    linarith
  have key2 := le_of_mul_le_mul_left key hZr
  have k4 : Ff * (beta Q R * (((γ : ℝ) - αo) + ((βo : ℝ) - γ) + ((βi : ℝ) - αi))) ≤
      Ff * (beta Q R * ((L : ℝ) + N)) := by
    apply mul_le_mul_of_nonneg_left _ hFf0
    apply mul_le_mul_of_nonneg_left _ hb0
    linarith
  have hRr : ((R : ℕ) : ℝ) = (r : ℝ) + 5 := by simp only [hR]; push_cast; ring
  rw [hRr] at key2
  nlinarith

/-! Two is a primitive root modulo powers of three -/

theorem four_pow (j : ℕ) : ∃ t, 4 ^ (3 ^ j) = 1 + 3 ^ (j + 1) * t ∧ t % 3 ≠ 0 := by
  induction j with
  | zero => exact ⟨1, by norm_num, by norm_num⟩
  | succ j ih =>
    obtain ⟨t, ht, ht3⟩ := ih
    refine ⟨t + 3 ^ (j + 1) * t ^ 2 + 3 ^ (2 * j + 1) * t ^ 3, ?_, ?_⟩
    · rw [pow_succ 3 j, pow_mul, ht]; ring
    · have a1 : 3 ^ (j + 1) * t ^ 2 % 3 = 0 := by
        rw [Nat.mul_mod, Nat.pow_mod]; simp
      have a2 : 3 ^ (2 * j + 1) * t ^ 3 % 3 = 0 := by
        rw [Nat.mul_mod, Nat.pow_mod]; simp
      omega

theorem two_pow_P (k : ℕ) (hk : 1 ≤ k) : 2 ^ (2 * 3 ^ (k - 1)) % 3 ^ k = 1 := by
  obtain ⟨t, ht, -⟩ := four_pow (k - 1)
  rw [pow_mul, show (2 : ℕ) ^ 2 = 4 by norm_num, ht, show k - 1 + 1 = k by omega]
  rw [Nat.add_mul_mod_self_left]
  exact Nat.mod_eq_of_lt (Nat.one_lt_pow (by omega) (by norm_num))

theorem ord_two (k : ℕ) (hk : 2 ≤ k) : orderOf (2 : ZMod (3 ^ k)) = 2 * 3 ^ (k - 1) := by
  have hM : 1 < 3 ^ k := Nat.one_lt_pow (by omega) (by norm_num)
  have cast_eq : ∀ n : ℕ, ((2 : ZMod (3 ^ k)) ^ n = 1 ↔ 2 ^ n % 3 ^ k = 1) := by
    intro n
    have : ((2 : ZMod (3 ^ k)) ^ n) = ((2 ^ n : ℕ) : ZMod (3 ^ k)) := by push_cast; ring
    rw [this, show (1 : ZMod (3 ^ k)) = ((1 : ℕ) : ZMod (3 ^ k)) by simp,
      ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt hM]
  apply orderOf_eq_of_pow_and_pow_div_prime (by positivity)
  · rw [cast_eq]; exact two_pow_P k (by omega)
  · intro p hp hpd
    rw [Ne, cast_eq]
    have hp23 : p = 2 ∨ p = 3 := by
      rcases (Nat.Prime.dvd_mul hp).mp hpd with h2 | h3
      · left; exact (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h2
      · right; exact (Nat.prime_dvd_prime_iff_eq hp Nat.prime_three).mp (hp.dvd_of_dvd_pow h3)
    rcases hp23 with rfl | rfl
    · rw [show 2 * 3 ^ (k - 1) / 2 = 3 ^ (k - 1) by omega]
      intro h
      have h3 : 2 ^ 3 ^ (k - 1) % 3 = 1 := by
        have := Nat.mod_mod_of_dvd (2 ^ 3 ^ (k - 1)) (pow_dvd_pow 3 (show 1 ≤ k by omega))
        rw [h, pow_one, Nat.mod_eq_of_lt (by norm_num : 1 < 3)] at this
        exact this.symm
      have hodd : 3 ^ (k - 1) % 2 = 1 := by rw [Nat.pow_mod]; norm_num
      obtain ⟨u, hu⟩ : ∃ u, 3 ^ (k - 1) = 2 * u + 1 := ⟨3 ^ (k - 1) / 2, by omega⟩
      rw [hu, pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod] at h3
      norm_num at h3
    · rw [show 2 * 3 ^ (k - 1) / 3 = 2 * 3 ^ (k - 2) by
        rw [show k - 1 = (k - 2) + 1 by omega, pow_succ]; omega]
      intro h
      obtain ⟨t, ht, ht3⟩ := four_pow (k - 2)
      rw [pow_mul, show (2 : ℕ) ^ 2 = 4 by norm_num, ht, show k - 2 + 1 = k - 1 by omega] at h
      have : 3 ^ k ∣ 3 ^ (k - 1) * t := by
        have e : (1 + 3 ^ (k - 1) * t) % 3 ^ k = 1 % 3 ^ k := by
          rw [h, Nat.mod_eq_of_lt hM]
        have := (Nat.ModEq.add_left_cancel' 1 (show 1 + 3 ^ (k - 1) * t ≡ 1 + 0 [MOD 3 ^ k] by
          unfold Nat.ModEq; simpa using e))
        exact (Nat.modEq_zero_iff_dvd).mp this
      rw [show 3 ^ k = 3 ^ (k - 1) * 3 by rw [← pow_succ]; congr 1; omega] at this
      have := Nat.dvd_of_mul_dvd_mul_left (by positivity) this
      omega

theorem two_pow_inj (k d1 d2 : ℕ) (hk : 2 ≤ k) (h1 : d1 < 2 * 3 ^ (k - 1))
    (h2 : d2 < 2 * 3 ^ (k - 1)) (h : 2 ^ d1 % 3 ^ k = 2 ^ d2 % 3 ^ k) : d1 = d2 := by
  have hx : ((2 : ZMod (3 ^ k)) ^ d1) = (2 : ZMod (3 ^ k)) ^ d2 := by
    have e1 : ((2 : ZMod (3 ^ k)) ^ d1) = ((2 ^ d1 : ℕ) : ZMod (3 ^ k)) := by push_cast; ring
    have e2 : ((2 : ZMod (3 ^ k)) ^ d2) = ((2 ^ d2 : ℕ) : ZMod (3 ^ k)) := by push_cast; ring
    rw [e1, e2, ZMod.natCast_eq_natCast_iff']; exact h
  have := pow_injOn_Iio_orderOf (x := (2 : ZMod (3 ^ k)))
  rw [ord_two k hk] at this
  exact this h1 h2 hx

/-! The repetend of `1 / 3^k` -/

/-- Windows of the repetend integer `(2^N - 1)/3^k`. -/
theorem rep_window (k N t Lw : ℕ) (hk : 1 ≤ k) (hdvd : 3 ^ k ∣ 2 ^ N - 1) (ht : 1 ≤ t)
    (htN : t + Lw ≤ N) :
    (2 ^ N - 1) / 3 ^ k / 2 ^ t % 2 ^ Lw = 2 ^ Lw * (2 ^ (N - t - Lw) % 3 ^ k) / 3 ^ k := by
  set M := 3 ^ k
  have hM : 3 ≤ M := by
    have := Nat.pow_le_pow_right (show 0 < 3 by norm_num) hk; simpa [M] using this
  set n := N - t - Lw
  set ρ := 2 ^ n % M
  set Q := 2 ^ n / M
  have hρM : ρ < M := Nat.mod_lt _ (by omega)
  have hρ3 : ρ % 3 ≠ 0 := by
    intro h0
    have : 3 ∣ 2 ^ n := by
      have h3 : 3 ∣ M := dvd_pow_self 3 (by omega)
      have := Nat.div_add_mod (2 ^ n) M
      have : 3 ∣ M * Q + ρ := Dvd.dvd.add (Dvd.dvd.mul_right h3 _) (Nat.dvd_of_mod_eq_zero h0)
      rwa [Nat.div_add_mod] at this
    have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three this)
    omega
  set w := 2 ^ Lw * ρ / M
  set s0 := 2 ^ Lw * ρ % M
  have hs0 : 1 ≤ s0 := by
    by_contra h0
    have : M ∣ 2 ^ Lw * ρ := Nat.dvd_of_mod_eq_zero (by omega)
    have h3 : 3 ∣ 2 ^ Lw * ρ := dvd_trans (dvd_pow_self 3 (by omega)) this
    have := (Nat.Prime.dvd_mul Nat.prime_three).mp h3
    rcases this with h | h
    · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h; omega
    · omega
  have hwlt : w < 2 ^ Lw := by
    rw [Nat.div_lt_iff_lt_mul (by omega)]; exact Nat.mul_lt_mul_of_pos_left hρM (by positivity)
  have hNdec : 2 ^ N = 2 ^ (t + Lw) * 2 ^ n := by rw [← pow_add]; congr 1; omega
  have h2n : 2 ^ n = M * Q + ρ := (Nat.div_add_mod _ _).symm
  have h2L : 2 ^ Lw * ρ = M * w + s0 := (Nat.div_add_mod _ _).symm
  -- 2^N - 1 = M * (2^t * (2^Lw * Q + w)) + (2^t * s0 - 1)
  have key : 2 ^ N - 1 = M * (2 ^ t * (2 ^ Lw * Q + w)) + (2 ^ t * s0 - 1) := by
    have h1 : 1 ≤ 2 ^ t * s0 := Nat.mul_pos (by positivity) hs0
    have : 2 ^ N = M * (2 ^ t * (2 ^ Lw * Q + w)) + 2 ^ t * s0 := by
      rw [hNdec, pow_add, h2n]
      have : 2 ^ t * 2 ^ Lw * (M * Q + ρ) = 2 ^ t * (2 ^ Lw * (M * Q)) + 2 ^ t * (2 ^ Lw * ρ) := by
        ring
      rw [this, h2L]; ring
    omega
  have hrem : 2 ^ t * s0 - 1 < M * 2 ^ t := by
    have : s0 < M := Nat.mod_lt _ (by omega)
    have : 2 ^ t * s0 < 2 ^ t * M := Nat.mul_lt_mul_of_pos_left this (by positivity)
    rw [mul_comm M]; omega
  have hdiv : (2 ^ N - 1) / M = 2 ^ t * (2 ^ Lw * Q + w) + (2 ^ t * s0 - 1) / M := by
    rw [key, Nat.mul_add_div (by omega)]
  have hdiv2 : (2 ^ t * s0 - 1) / M < 2 ^ t := by
    rw [Nat.div_lt_iff_lt_mul (by omega), mul_comm (2 ^ t) M]; exact hrem
  rw [hdiv]
  have e : (2 ^ t * (2 ^ Lw * Q + w) + (2 ^ t * s0 - 1) / M) / 2 ^ t = 2 ^ Lw * Q + w := by
    rw [Nat.mul_add_div (by positivity), Nat.div_eq_of_lt hdiv2, add_zero]
  rw [e, show 2 ^ Lw * Q + w = w + 2 ^ Lw * Q by ring, Nat.add_mul_mod_self_left,
    Nat.mod_eq_of_lt hwlt]

/-! Window frequencies of the repetend -/

theorem frac_sum (M Lw : ℕ) (hM : 1 ≤ M) (G : ℕ → ℝ) (Gm : ℝ) (hG : ∀ ω, |G ω| ≤ Gm) :
    |∑ u ∈ Finset.range M, G (2 ^ Lw * u / M) -
      (M : ℝ) / 2 ^ Lw * ∑ ω ∈ Finset.range (2 ^ Lw), G ω| ≤ 2 * Gm * (2 ^ Lw + 1) := by
  have hGm : 0 ≤ Gm := le_trans (abs_nonneg _) (hG 0)
  have h := ap_vs_interval M (2 ^ Lw) 0 M (fun y => G (y / M)) Gm hM Nat.one_le_two_pow
    (fun y => hG _) (fun y y' hyy => by simp only [hyy])
  simp only [add_zero, zero_add] at h
  have hblk : ∑ i ∈ Finset.range (M * 2 ^ Lw), G (i / M) =
      (M : ℝ) * ∑ ω ∈ Finset.range (2 ^ Lw), G ω := by
    rw [mul_comm M, sum_range_blocks, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun ω _ => ?_)
    rw [Finset.sum_congr rfl (fun j hj => by
      rw [show (ω * M + j) / M = ω by
        rw [add_comm, Nat.add_mul_div_right _ _ (by omega), Nat.div_eq_of_lt (Finset.mem_range.mp hj),
          zero_add]])]
    simp
  rw [hblk] at h
  have hA : (0 : ℝ) < 2 ^ Lw := by positivity
  have hMr : (0 : ℝ) < M := by exact_mod_cast hM
  have e : ((2 ^ Lw : ℕ) : ℝ) * ((2 ^ Lw : ℕ) * (M : ℕ) : ℝ) / (M : ℝ) = (2 : ℝ) ^ Lw * 2 ^ Lw := by
    push_cast; field_simp
  have h2 : |(2 : ℝ) ^ Lw * (∑ u ∈ Finset.range M, G (2 ^ Lw * u / M) -
      (M : ℝ) / 2 ^ Lw * ∑ ω ∈ Finset.range (2 ^ Lw), G ω)| ≤
      2 ^ Lw * (2 * Gm * (2 ^ Lw + 1)) := by
    have : (2 : ℝ) ^ Lw * (∑ u ∈ Finset.range M, G (2 ^ Lw * u / M) -
        (M : ℝ) / 2 ^ Lw * ∑ ω ∈ Finset.range (2 ^ Lw), G ω) =
        ((2 ^ Lw : ℕ) : ℝ) * ∑ z ∈ Finset.range M, G (2 ^ Lw * z / M) -
          (M : ℝ) * ∑ ω ∈ Finset.range (2 ^ Lw), G ω := by
      push_cast; field_simp
    rw [this]
    refine le_trans h (le_of_eq ?_)
    push_cast
    field_simp
    try ring
  rw [abs_mul, abs_of_pos hA] at h2
  exact le_of_mul_le_mul_left h2 hA

theorem units_card (k : ℕ) (hk : 1 ≤ k) :
    ((Finset.range (3 ^ k)).filter (fun u => u % 3 ≠ 0)).card = 2 * 3 ^ (k - 1) := by
  have e : 3 ^ k = 3 ^ (k - 1) * 3 := by rw [← pow_succ]; congr 1; omega
  rw [Finset.card_filter, e]
  have := sum_range_blocks (fun u => if u % 3 ≠ 0 then (1 : ℝ) else 0) (3 ^ (k - 1)) 3
  have h2 : ∀ m, ∑ j ∈ Finset.range 3, (if (m * 3 + j) % 3 ≠ 0 then (1 : ℝ) else 0) = 2 := by
    intro m
    simp [Finset.sum_range_succ, Nat.add_mod]
    norm_num
  simp only [h2, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
  have h3 : ((∑ u ∈ Finset.range (3 ^ (k - 1) * 3), if u % 3 ≠ 0 then 1 else 0 : ℕ) : ℝ) =
      ∑ u ∈ Finset.range (3 ^ (k - 1) * 3), if u % 3 ≠ 0 then (1 : ℝ) else 0 := by
    push_cast; rfl
  have : ((∑ u ∈ Finset.range (3 ^ (k - 1) * 3), if u % 3 ≠ 0 then 1 else 0 : ℕ) : ℝ) =
      ((2 * 3 ^ (k - 1) : ℕ) : ℝ) := by rw [h3, this]; push_cast; ring
  exact_mod_cast this

/-- The window sum over one period of the repetend. -/
theorem period_sum (k Lw : ℕ) (hk : 2 ≤ k) (G : ℕ → ℝ) (Gm : ℝ) (hG0 : ∀ ω, 0 ≤ G ω)
    (hG : ∀ ω, G ω ≤ Gm) :
    ∑ d ∈ Finset.range (2 * 3 ^ (k - 1)), G (2 ^ Lw * (2 ^ d % 3 ^ k) / 3 ^ k) ≤
      (2 * 3 ^ (k - 1) : ℝ) / 2 ^ Lw * ∑ ω ∈ Finset.range (2 ^ Lw), G ω +
        4 * Gm * (2 ^ Lw + 1) := by
  set M := 3 ^ k
  set P := 2 * 3 ^ (k - 1)
  set U := (Finset.range M).filter (fun u => u % 3 ≠ 0)
  have hM : 1 ≤ M := Nat.one_le_pow _ _ (by norm_num)
  have hGa : ∀ ω, |G ω| ≤ Gm := fun ω => by rw [abs_of_nonneg (hG0 ω)]; exact hG ω
  -- the powers of two run over the units
  have hinj : Set.InjOn (fun d => 2 ^ d % M) (Finset.range P : Set ℕ) := by
    intro d1 h1 d2 h2 h12
    exact two_pow_inj k d1 d2 hk (Finset.mem_range.mp h1) (Finset.mem_range.mp h2) h12
  have himg : (Finset.range P).image (fun d => 2 ^ d % M) = U := by
    apply Finset.eq_of_subset_of_card_le
    · intro u hu
      obtain ⟨d, -, rfl⟩ := Finset.mem_image.mp hu
      refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (Nat.mod_lt _ (by omega)), ?_⟩
      intro h0
      have h3 : 3 ∣ 2 ^ d := by
        have := Nat.div_add_mod (2 ^ d) M
        have hd3 : 3 ∣ M := dvd_pow_self 3 (by omega)
        have : 3 ∣ M * (2 ^ d / M) + 2 ^ d % M :=
          Dvd.dvd.add (Dvd.dvd.mul_right hd3 _) (Nat.dvd_of_mod_eq_zero h0)
        rwa [Nat.div_add_mod] at this
      have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h3
      omega
    · rw [Finset.card_image_of_injOn hinj, Finset.card_range, units_card k (by omega)]
  have hsum : ∑ d ∈ Finset.range P, G (2 ^ Lw * (2 ^ d % M) / M) =
      ∑ u ∈ U, G (2 ^ Lw * u / M) := by
    rw [← himg, Finset.sum_image hinj]
  rw [hsum]
  -- units = all residues minus the multiples of three
  have e : M = 3 ^ (k - 1) * 3 := by show 3 ^ k = _; rw [← pow_succ]; congr 1; omega
  have hsplit : ∑ u ∈ Finset.range M, G (2 ^ Lw * u / M) =
      ∑ u ∈ U, G (2 ^ Lw * u / M) +
        ∑ v ∈ Finset.range (3 ^ (k - 1)), G (2 ^ Lw * v / 3 ^ (k - 1)) := by
    rw [← Finset.sum_filter_add_sum_filter_not (Finset.range M) (fun u => u % 3 ≠ 0)]
    congr 1
    have : (Finset.range M).filter (fun u => ¬ (u % 3 ≠ 0)) =
        (Finset.range (3 ^ (k - 1))).image (fun v => 3 * v) := by
      ext u
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image, ne_eq, not_not]
      constructor
      · rintro ⟨h1, h2⟩; exact ⟨u / 3, by omega, by omega⟩
      · rintro ⟨v, hv, rfl⟩; exact ⟨by omega, by omega⟩
    rw [this, Finset.sum_image (fun a _ b _ hab => by simpa using hab)]
    refine Finset.sum_congr rfl (fun v _ => ?_)
    rw [e, show 2 ^ Lw * (3 * v) = 3 * (2 ^ Lw * v) by ring, mul_comm (3 ^ (k - 1)) 3,
      Nat.mul_div_mul_left _ _ (by norm_num)]
  have f1 := frac_sum M Lw hM G Gm hGa
  have f2 := frac_sum (3 ^ (k - 1)) Lw (Nat.one_le_pow _ _ (by norm_num)) G Gm hGa
  have hMP : (M : ℝ) - (3 ^ (k - 1) : ℕ) = (P : ℝ) := by
    simp only [M, P, e]; push_cast; ring
  have a1 := (abs_le.mp f1).2
  have a2 := (abs_le.mp f2).1
  have hPr : ((P : ℕ) : ℝ) = 2 * 3 ^ (k - 1) := by simp only [P]; push_cast; ring
  rw [← hPr]
  have : (M : ℝ) / 2 ^ Lw * ∑ ω ∈ Finset.range (2 ^ Lw), G ω -
      ((3 ^ (k - 1) : ℕ) : ℝ) / 2 ^ Lw * ∑ ω ∈ Finset.range (2 ^ Lw), G ω =
      (P : ℝ) / 2 ^ Lw * ∑ ω ∈ Finset.range (2 ^ Lw), G ω := by
    rw [← hMP]; ring
  push_cast at a2 this
  linarith

/-! Helpers for the repetend family -/

theorem rep_window2 (k N t Lw c0 : ℕ) (hk : 1 ≤ k) (hc0 : 1 ≤ c0) (hct : c0 ≤ 2 ^ t)
    (htN : t + Lw ≤ N) :
    (2 ^ N - c0) / 3 ^ k / 2 ^ t % 2 ^ Lw = 2 ^ Lw * (2 ^ (N - t - Lw) % 3 ^ k) / 3 ^ k := by
  set M := 3 ^ k
  have hM : 3 ≤ M := by
    have := Nat.pow_le_pow_right (show 0 < 3 by norm_num) hk; simpa [M] using this
  set n := N - t - Lw
  set ρ := 2 ^ n % M
  set Q := 2 ^ n / M
  have hρM : ρ < M := Nat.mod_lt _ (by omega)
  have hρ3 : ρ % 3 ≠ 0 := by
    intro h0
    have : 3 ∣ 2 ^ n := by
      have h3 : 3 ∣ M := dvd_pow_self 3 (by omega)
      have : 3 ∣ M * Q + ρ := Dvd.dvd.add (Dvd.dvd.mul_right h3 _) (Nat.dvd_of_mod_eq_zero h0)
      rwa [Nat.div_add_mod] at this
    have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three this)
    omega
  set w := 2 ^ Lw * ρ / M
  set s0 := 2 ^ Lw * ρ % M
  have hs0 : 1 ≤ s0 := by
    by_contra h0
    have : M ∣ 2 ^ Lw * ρ := Nat.dvd_of_mod_eq_zero (by omega)
    have h3 : 3 ∣ 2 ^ Lw * ρ := dvd_trans (dvd_pow_self 3 (by omega)) this
    have := (Nat.Prime.dvd_mul Nat.prime_three).mp h3
    rcases this with h | h
    · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h; omega
    · omega
  have hwlt : w < 2 ^ Lw := by
    rw [Nat.div_lt_iff_lt_mul (by omega)]; exact Nat.mul_lt_mul_of_pos_left hρM (by positivity)
  have hNdec : 2 ^ N = 2 ^ (t + Lw) * 2 ^ n := by rw [← pow_add]; congr 1; omega
  have h2n : 2 ^ n = M * Q + ρ := (Nat.div_add_mod _ _).symm
  have h2L : 2 ^ Lw * ρ = M * w + s0 := (Nat.div_add_mod _ _).symm
  have hts : c0 ≤ 2 ^ t * s0 := le_trans hct (Nat.le_mul_of_pos_right _ hs0)
  have key : 2 ^ N - c0 = M * (2 ^ t * (2 ^ Lw * Q + w)) + (2 ^ t * s0 - c0) := by
    have : 2 ^ N = M * (2 ^ t * (2 ^ Lw * Q + w)) + 2 ^ t * s0 := by
      rw [hNdec, pow_add, h2n]
      have : 2 ^ t * 2 ^ Lw * (M * Q + ρ) = 2 ^ t * (2 ^ Lw * (M * Q)) + 2 ^ t * (2 ^ Lw * ρ) := by
        ring
      rw [this, h2L]; ring
    omega
  have hrem : 2 ^ t * s0 - c0 < M * 2 ^ t := by
    have : s0 < M := Nat.mod_lt _ (by omega)
    have : 2 ^ t * s0 < 2 ^ t * M := Nat.mul_lt_mul_of_pos_left this (by positivity)
    rw [mul_comm M]; omega
  have hdiv : (2 ^ N - c0) / M = 2 ^ t * (2 ^ Lw * Q + w) + (2 ^ t * s0 - c0) / M := by
    rw [key, Nat.mul_add_div (by omega)]
  have hdiv2 : (2 ^ t * s0 - c0) / M < 2 ^ t := by
    rw [Nat.div_lt_iff_lt_mul (by omega), mul_comm (2 ^ t) M]; exact hrem
  rw [hdiv]
  have e : (2 ^ t * (2 ^ Lw * Q + w) + (2 ^ t * s0 - c0) / M) / 2 ^ t = 2 ^ Lw * Q + w := by
    rw [Nat.mul_add_div (by positivity), Nat.div_eq_of_lt hdiv2, add_zero]
  rw [e, show 2 ^ Lw * Q + w = w + 2 ^ Lw * Q by ring, Nat.add_mul_mod_self_left,
    Nat.mod_eq_of_lt hwlt]

theorem ones_of_mod (y n c v w : ℕ) (hy : y % 2 ^ n = 2 ^ n - c) (hc : 1 ≤ c) (hcv : c ≤ 2 ^ v)
    (hvw : v + w ≤ n) : y / 2 ^ v % 2 ^ w = 2 ^ w - 1 := by
  rw [div_mod_sub y v w n hvw, hy]
  have h1 : (2 ^ n - c) / 2 ^ v = 2 ^ (n - v) - 1 := by
    apply div_of_eq _ _ _ (2 ^ v - c)
    · have e : 2 ^ n = 2 ^ (n - v) * 2 ^ v := by rw [← pow_add]; congr 1; omega
      have : 1 ≤ 2 ^ (n - v) := Nat.one_le_two_pow
      rw [e]; zify [hcv, this, show c ≤ 2 ^ (n - v) * 2 ^ v by
        nlinarith [Nat.one_le_two_pow (n := n - v)]]; ring
    · omega
  rw [h1]
  have := ones_div (n - v) 0 w (by omega)
  simpa using this

theorem ones_block (R x i : ℕ) (hi : R + 3 ≤ i)
    (hb : ∀ v k, i - R - 3 ≤ v → v + k ≤ i + R + 3 → x / 2 ^ v % 2 ^ k = 2 ^ k - 1)
    (hx4 : x % 4 = 3) (hx : 2 ^ (i + R + 4) ≤ x) : colPattern R x i = qOnes R := by
  set O := 2 ^ (2 * R + 10) - 1 with hO
  have hO1 : 1 ≤ 2 ^ (2 * R + 10) := Nat.one_le_two_pow
  have hOq : ∀ u k, u + k ≤ 2 * R + 10 → O / 2 ^ u % 2 ^ k = 2 ^ k - 1 := by
    intro u k huk; exact ones_div _ u k huk
  have x64 : x / 2 ^ (i - R - 3) % 64 = 63 := by
    have := hb (i - R - 3) 6 le_rfl (by omega); simpa using this
  have O64 : O / 2 ^ 0 % 64 = 63 := by
    have := hOq 0 6 (by omega); simpa using this
  obtain ⟨cx, cxT⟩ := ones6 x (i - R - 3) x64
  obtain ⟨cO, cOT⟩ := ones6 O 0 O64
  have hO4 : O % 4 = 3 := by
    have := hOq 0 2 (by omega); simpa using this
  obtain ⟨hp, hpT⟩ := par_of_mod4 x O (by rw [hx4, hO4])
  have hW : x / 2 ^ (i - R - 3 + 3 - 1) % 2 ^ (2 * R + 3) =
      O / 2 ^ (0 + 3 - 1) % 2 ^ (2 * R + 3) := by
    rw [hb _ _ (by omega) (by omega), hOq _ _ (by omega)]
  have hhx := lt_h_of_le x _ hx
  have hhxT := h_le_T x (le_trans Nat.one_le_two_pow hx)
  have hOb : 2 ^ (2 * R + 9) ≤ O := by
    rw [hO, show 2 ^ (2 * R + 10) = 2 * 2 ^ (2 * R + 9) by rw [pow_succ]; ring]
    have := Nat.one_le_two_pow (n := 2 * R + 9); omega
  have hhO := lt_h_of_le O _ hOb
  have hhOT := h_le_T O (le_trans Nat.one_le_two_pow hOb)
  have := colPattern_agree R x O (i - R - 3 + 3) (0 + 3) (2 * R + 3) i (by omega) (by omega)
    hp hpT hW (fun _ => by rw [cx, cO]) (fun _ => by rw [cxT, cOT]) (by omega) (by omega)
    (fun j hj => by constructor <;> constructor <;> intro hh <;> omega)
  rw [this]; unfold qOnes; congr 1; omega

/-- Sums of a function of `2^e mod 3^k` over consecutive exponents. -/
theorem exp_range_sum (k n : ℕ) (hk : 2 ≤ k) (G : ℕ → ℝ) (hG0 : ∀ u, 0 ≤ G u) (n0 m : ℕ)
    (hnm : n0 + m ≤ n * (2 * 3 ^ (k - 1))) :
    ∑ e ∈ Finset.Ico n0 (n0 + m), G (2 ^ e % 3 ^ k) ≤
      n * ∑ d ∈ Finset.range (2 * 3 ^ (k - 1)), G (2 ^ d % 3 ^ k) := by
  set P := 2 * 3 ^ (k - 1)
  have hsub : ∑ e ∈ Finset.Ico n0 (n0 + m), G (2 ^ e % 3 ^ k) ≤
      ∑ e ∈ Finset.range (n * P), G (2 ^ e % 3 ^ k) :=
    Finset.sum_le_sum_of_subset_of_nonneg (fun e he => Finset.mem_range.mpr (by
      have := Finset.mem_Ico.mp he; omega)) (fun _ _ _ => hG0 _)
  refine le_trans hsub (le_of_eq ?_)
  rw [sum_range_blocks]
  have : ∀ j, ∑ d ∈ Finset.range P, G (2 ^ (j * P + d) % 3 ^ k) =
      ∑ d ∈ Finset.range P, G (2 ^ d % 3 ^ k) := by
    intro j
    refine Finset.sum_congr rfl (fun d _ => ?_)
    have hM1 : 1 % 3 ^ k = 1 := Nat.mod_eq_of_lt (Nat.one_lt_pow (by omega) (by norm_num))
    rw [pow_add, mul_comm j P, pow_mul, Nat.mul_mod, Nat.pow_mod, two_pow_P k (by omega), one_pow,
      hM1, one_mul, Nat.mod_mod]
  simp only [this, Finset.sum_const, Finset.card_range, nsmul_eq_mul]

/-! The repetend family: random-like input, all-ones output -/

theorem three_pow_odd_mod4 (k : ℕ) (hk : k % 2 = 1) : 3 ^ k % 4 = 3 := by
  obtain ⟨u, rfl⟩ : ∃ u, k = 2 * u + 1 := ⟨k / 2, by omega⟩
  rw [pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod]; norm_num

set_option maxHeartbeats 8000000 in
theorem f6 (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) (KL : ℝ) (hKL : 0 ≤ KL)
    (hdec : ∀ x, 2 ^ (4 * r + 23) ≤ x →
      energy r a b x ≤ ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)),
        redQ (r + 2) (aS r a b) (colPattern (r + 5) x i) + KL ∧
      (kap1 r b (thetaOf r x) = kmax r b (x % 4) →
        ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)),
          redQ (r + 2) (aS r a b) (colPattern (r + 5) x i) - KL ≤ energy r a b x))
    (Q k q xs : ℕ) (hk : 3 ≤ k) (hko : k % 2 = 1) (hxs4 : xs % 4 = 3)
    (hxsl : 2 ^ (4 * r + 23) ≤ xs) (hxsk : kap1 r b (thetaOf r xs) = kmax r b 3)
    (hNr : Lwin Q (r + 5) + 4 * k + 4 * r + X + 60 ≤ q * (2 * 3 ^ (k - 1))) :
    redQ (r + 2) (aS r a b) (qOnes (r + 5)) *
        ((q : ℝ) * (2 * 3 ^ (k - 1)) - 2 * k - 2 * (r + 5) - 6) ≤
      q * ((2 * 3 ^ (k - 1) : ℝ) * (mu Q (r + 5) 3 (redQ (r + 2) (aS r a b)) +
        (wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b))) * beta Q (r + 5)) +
        8 * (wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b))) * (2 ^ Lwin Q (r + 5) + 1)) +
      (wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b))) *
        (2 * Lwin Q (r + 5) + 6 * k + h xs + 60) + 2 * KL + B + C := by
  set R := r + 5 with hR
  set f := redQ (r + 2) (aS r a b)
  set Ff := wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b)) with hFf
  set S := Ssync Q R with hS
  set Lw := Lwin Q R with hLw
  have hcyc := lin_cyc r a b X D B C hLB hAD
  have hLS : Lw = S + R + 2 := by simp only [hLw, hS, Lwin, Ssync]; ring
  have hFf0 : 0 ≤ Ff := by
    have := wnorm_nonneg (aS r a b); have := wnorm_nonneg (pot (r + 2) (aS r a b)); linarith
  have hfb : ∀ q, |f q| ≤ Ff := fun q => redQ_abs_le (r + 2) (aS r a b) q
  have hfΦ : ∀ p ω, 0 ≤ f (Phi Q R p ω) := fun p ω => redQ_Phi_nonneg (r + 2) (aS r a b) hcyc Q p ω
  have hfpos : ∀ x i, r + 4 ≤ i → 2 ^ (i + r + 7) ≤ x → 0 ≤ f (colPattern R x i) := by
    intro x i hi hx; show 0 ≤ redQ (r + 2) (aS r a b) (colPattern (r + 2 + 3) x i)
    rw [← red_eq_redQ]; exact red_nonneg (r + 2) (aS r a b) hcyc x i (by omega)
      (by rw [show i + (r + 2) + 5 = i + r + 7 by ring]; exact hx)
  set P := 2 * 3 ^ (k - 1) with hP
  set Nr := q * P with hNrd
  set M := 3 ^ k with hM
  have hM3 : 3 ≤ M := by
    have := Nat.pow_le_pow_right (show 0 < 3 by norm_num) (show 1 ≤ k by omega); simpa [M] using this
  have hM2k : M + 2 ≤ 2 ^ (2 * k) := by
    have h27 : 27 ≤ 3 ^ k := le_trans (by norm_num) (Nat.pow_le_pow_right (by norm_num) hk)
    have h34 : 3 ^ k * 4 ≤ 4 ^ k * 3 := by
      have e : k = (k - 1) + 1 := by omega
      rw [e, pow_succ, pow_succ]
      have : 3 ^ (k - 1) ≤ 4 ^ (k - 1) := Nat.pow_le_pow_left (by norm_num) _
      nlinarith
    have h4 : 4 ^ k = 2 ^ (2 * k) := by rw [pow_mul]; norm_num
    have hMdef : M = 3 ^ k := rfl
    omega
  have hNrbig : 4 * k + Lw + X + 60 ≤ Nr := by omega
  -- the repetend
  have hmodP : 2 ^ Nr % M = 1 := by
    rw [hNrd, mul_comm, pow_mul, Nat.pow_mod, two_pow_P k (by omega), one_pow]
    exact Nat.mod_eq_of_lt (by omega)
  have h2Nr : 2 ^ (2 * k) ≤ 2 ^ Nr := pow_le_pow_right₀ (by norm_num) (by omega)
  have hdvd : M ∣ 2 ^ Nr - 1 := by
    apply Nat.dvd_of_mod_eq_zero
    exact Nat.sub_mod_eq_zero_of_mod_eq (by rw [hmodP, Nat.mod_eq_of_lt (by omega : 1 < M)])
  set Arep := (2 ^ Nr - 1) / M with hArep
  have hArepM : Arep * M = 2 ^ Nr - 1 := Nat.div_mul_cancel hdvd
  have hArep2 : 2 ≤ Arep := by
    by_contra hlt
    have : Arep * M ≤ 1 * M := Nat.mul_le_mul_right _ (by omega)
    omega
  -- the top word
  set s := 2 * k + 2 with hs
  set T0 := 2 ^ s * (64 * xs + 63) with hT0
  set τ := (T0 + M - 1) / M with hτ
  have hda := Nat.div_add_mod (T0 + M - 1) M
  rw [← hτ] at hda
  have hτ1 : T0 ≤ M * τ := by
    have := Nat.mod_lt (T0 + M - 1) (show 0 < M by omega)
    omega
  have hτ2 : M * τ < T0 + M := by omega
  set L' := Nr + 8 with hL'
  set W := τ * 2 ^ L' + Arep - 1 with hW
  have hT01 : 1 ≤ T0 := Nat.mul_pos (by positivity) (by omega)
  have hτpos : 1 ≤ τ := Nat.pos_of_ne_zero (fun h0 => by rw [h0, mul_zero] at hτ1; omega)
  have hWbig : 2 ^ L' ≤ W := by
    have : 2 ^ L' ≤ τ * 2 ^ L' := Nat.le_mul_of_pos_left _ hτpos
    omega
  set In := 2 ^ k * W - 1 with hIn
  set Out := 3 ^ k * W - 1 with hOut
  -- the output in closed form
  have hOutf : Out = M * τ * 2 ^ L' + (2 ^ Nr - M - 2) := by
    have e1 : 3 ^ k * W = M * τ * 2 ^ L' + M * (Arep - 1) := by
      rw [hW]; simp only [hM]
      rw [show τ * 2 ^ L' + Arep - 1 = τ * 2 ^ L' + (Arep - 1) by omega]; ring
    have e2 : M * (Arep - 1) = 2 ^ Nr - 1 - M := by
      rw [Nat.mul_sub, mul_one, mul_comm, hArepM]
    rw [hOut, e1, e2]
    have : M + 2 ≤ 2 ^ Nr := le_trans hM2k h2Nr
    omega
  -- the orbit
  have hW1 : 1 ≤ W := le_trans Nat.one_le_two_pow hWbig
  have horb : collatzT^[k] In = Out := by rw [hIn, hOut]; exact T_iter_odd k W hW1
  have hmid : ∀ i, i ≤ k → 2 ^ Nr ≤ collatzT^[i] In := by
    intro i hi
    rw [hIn, T_iter_odd_mid k W i hi hW1]
    have : W ≤ 3 ^ i * (2 ^ (k - i) * W) := by
      have a1 : 1 ≤ 3 ^ i := Nat.one_le_pow _ _ (by norm_num)
      have a2 : 1 ≤ 2 ^ (k - i) := Nat.one_le_two_pow
      calc W = 1 * (1 * W) := by ring
        _ ≤ _ := Nat.mul_le_mul a1 (Nat.mul_le_mul a2 le_rfl)
    have : 2 ^ Nr * 2 ≤ 2 ^ L' := by rw [← pow_succ]; exact pow_le_pow_right₀ (by norm_num) (by omega)
    omega
  have hXN : X ≤ 2 ^ Nr := le_trans (by omega) (le_of_lt Nat.lt_two_pow_self)
  have hlaw := law_apply r a b X B C hAD k In (2 ^ Nr) (by omega) hXN Nat.one_le_two_pow hmid
  rw [horb] at hlaw
  have hCm : C * (k : ℝ) / ((2 ^ Nr : ℕ) : ℝ) ≤ C := by
    have hC := hAD.2.1
    have : (k : ℝ) ≤ ((2 ^ Nr : ℕ) : ℝ) := by
      exact_mod_cast le_trans (by omega : k ≤ Nr) (le_of_lt Nat.lt_two_pow_self)
    have hZr : (0 : ℝ) < ((2 ^ Nr : ℕ) : ℝ) := by positivity
    rw [mul_div_assoc]
    calc C * ((k : ℝ) / ((2 ^ Nr : ℕ) : ℝ)) ≤ C * 1 := mul_le_mul_of_nonneg_left
          ((div_le_one hZr).mpr this) hC
      _ = C := mul_one C
  -- classes
  have hOut4 : Out % 4 = 3 := by
    have h3 := three_pow_odd_mod4 k hko
    have e1 : M * τ * 2 ^ L' = 4 * (M * τ * 2 ^ (L' - 2)) := by
      have hl : L' = (L' - 2) + 2 := by omega
      conv_lhs => rw [hl]
      rw [pow_add]; ring
    have e2 : 2 ^ Nr = 4 * 2 ^ (Nr - 2) := by
      have hl : Nr = (Nr - 2) + 2 := by omega
      conv_lhs => rw [hl]
      rw [pow_add]; ring
    have : M + 2 ≤ 2 ^ Nr := le_trans hM2k h2Nr
    rw [hOutf, e1, e2]; rw [e2] at this; omega
  have hIn4 : In % 4 = 3 := by
    have : 2 ^ k * W = 4 * (2 ^ (k - 2) * W) := by
      have hl : k = (k - 2) + 2 := by omega
      conv_lhs => rw [hl]
      rw [pow_add]; ring
    have : 1 ≤ 2 ^ (k - 2) * W := Nat.mul_pos (by positivity) hW1
    rw [hIn]; omega
  -- the forced top of the output
  have hOutq : Out / 2 ^ (L' + s) = 64 * xs + 63 := by
    apply div_of_eq _ _ _ ((M * τ - T0) * 2 ^ L' + (2 ^ Nr - M - 2))
    · rw [hOutf]
      have : M + 2 ≤ 2 ^ Nr := le_trans hM2k h2Nr
      rw [show (64 * xs + 63) * 2 ^ (L' + s) = T0 * 2 ^ L' by rw [hT0, pow_add]; ring]
      have : T0 * 2 ^ L' ≤ M * τ * 2 ^ L' := Nat.mul_le_mul_right _ hτ1
      rw [Nat.sub_mul]; omega
    · have h1 : (M * τ - T0) * 2 ^ L' < M * 2 ^ L' :=
        Nat.mul_lt_mul_of_pos_right (by omega) (by positivity)
      have h2 : 2 ^ Nr * 256 = 2 ^ L' := by rw [hL', pow_add]; norm_num
      have h3 : (M + 1) * 2 ^ L' ≤ 2 ^ (L' + s) := by
        have e : 2 ^ (2 * k + 2) = 2 ^ (2 * k) * 4 := by rw [pow_add]; norm_num
        calc (M + 1) * 2 ^ L' ≤ 2 ^ s * 2 ^ L' :=
              Nat.mul_le_mul_right _ (by show M + 1 ≤ 2 ^ (2 * k + 2); omega)
          _ = 2 ^ (L' + s) := by rw [← pow_add, add_comm]
      have h4 : (M + 1) * 2 ^ L' = M * 2 ^ L' + 2 ^ L' := by ring
      have : 1 ≤ 2 ^ Nr := Nat.one_le_two_pow
      omega
  have hOutl : 2 ^ (L' + s) ≤ Out := by
    have := Nat.div_mul_le_self Out (2 ^ (L' + s))
    rw [hOutq] at this; nlinarith
  obtain ⟨hth, -⟩ := top_force r xs Out (L' + s + 6) (by omega) hxsl (by rw [hOut4, hxs4])
    (by rw [show L' + s + 6 - 6 = L' + s by omega]; exact hOutq)
  have hkap : kap1 r b (thetaOf r Out) = kmax r b (Out % 4) := by rw [hth, hOut4, hxsk]
  have hOl : 2 ^ (4 * r + 23) ≤ Out := le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hOutl
  have dO := (hdec Out hOl).2 hkap
  change ∑ i ∈ Finset.Ico (r + 4) (h Out - (r + 9)), f (colPattern R Out i) - KL ≤ _ at dO
  -- ones of the output
  have hOutmod : Out % 2 ^ Nr = 2 ^ Nr - (M + 2) := by
    rw [hOutf, show M * τ * 2 ^ L' = 2 ^ Nr * (M * τ * 256) by rw [hL', pow_add]; norm_num; ring,
      Nat.mul_add_mod]
    exact Nat.mod_eq_of_lt (by omega)
  have hhO := lt_h_of_le Out _ hOutl
  -- the output's block of ones
  set lam := f (qOnes R) with hlam
  have ones_i : ∀ i, 2 * k + R + 3 ≤ i → i + R + 3 ≤ Nr → f (colPattern R Out i) = lam := by
    intro i hi1 hi2
    rw [ones_block R Out i (by omega) (fun v k' hv hvk => ones_of_mod Out Nr (M + 2) v k' hOutmod
      (by omega) (le_trans hM2k (pow_le_pow_right₀ (by norm_num) (by omega))) (by omega)) hOut4
      (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hOutl)]
  have sOut : lam * ((Nr : ℝ) - 2 * k - 2 * R - 6) ≤
      ∑ i ∈ Finset.Ico (r + 4) (h Out - (r + 9)), f (colPattern R Out i) := by
    have hsub : ∑ i ∈ Finset.Ico (2 * k + R + 3) (Nr - R - 3), f (colPattern R Out i) ≤
        ∑ i ∈ Finset.Ico (r + 4) (h Out - (r + 9)), f (colPattern R Out i) := by
      apply Finset.sum_le_sum_of_subset_of_nonneg
      · intro i hi; have := Finset.mem_Ico.mp hi; exact Finset.mem_Ico.mpr ⟨by omega, by omega⟩
      · intro i hi _
        have := Finset.mem_Ico.mp hi
        exact hfpos _ i (by omega) (two_pow_le_of_h _ _ (by omega) (by omega))
    have heq : ∑ i ∈ Finset.Ico (2 * k + R + 3) (Nr - R - 3), f (colPattern R Out i) =
        ((Nr - R - 3 - (2 * k + R + 3) : ℕ) : ℝ) * lam := by
      rw [Finset.sum_congr rfl (fun i hi => by
        have := Finset.mem_Ico.mp hi; exact ones_i i this.1 (by omega)),
        Finset.sum_const, Nat.card_Ico, nsmul_eq_mul]
    have hc : ((Nr - R - 3 - (2 * k + R + 3) : ℕ) : ℝ) = (Nr : ℝ) - 2 * k - 2 * R - 6 := by
      have : 2 * k + R + 3 + (R + 3) ≤ Nr := by omega
      rw [show Nr - R - 3 - (2 * k + R + 3) = Nr - (2 * k + 2 * R + 6) by omega]
      push_cast [show 2 * k + 2 * R + 6 ≤ Nr by omega]; ring
    rw [heq, hc] at hsub; linarith
  -- the input
  have hInl : 2 ^ (k + L') ≤ In + 1 := by
    have : 2 ^ k * 2 ^ L' ≤ 2 ^ k * W := Nat.mul_le_mul_left _ hWbig
    rw [hIn, pow_add]; have : 1 ≤ 2 ^ k * W := Nat.mul_pos (by positivity) hW1; omega
  have hInl' : 2 ^ (k + L' - 1) ≤ In := by
    have : 2 ^ (k + L' - 1) * 2 = 2 ^ (k + L') := by
      rw [← pow_succ, show k + L' - 1 + 1 = k + L' by omega]
    have : 1 ≤ 2 ^ (k + L' - 1) := Nat.one_le_two_pow
    omega
  have hτT : τ ≤ T0 := by
    have : M * τ ≤ M * T0 := by nlinarith
    exact Nat.le_of_mul_le_mul_left this (by omega)
  have hT0b : T0 < 2 ^ (s + 7 + h xs) := by
    have hx := lt_two_pow_h xs
    have h7 : 64 * xs + 63 < 2 ^ 7 * 2 ^ h xs := by norm_num; omega
    calc T0 = 2 ^ s * (64 * xs + 63) := rfl
      _ < 2 ^ s * (2 ^ 7 * 2 ^ h xs) := Nat.mul_lt_mul_of_pos_left h7 (by positivity)
      _ = 2 ^ (s + 7 + h xs) := by rw [pow_add, pow_add]; ring
  have hInu : In < 2 ^ (k + L' + (s + 7 + h xs) + 1) := by
    have hW2 : W < (τ + 1) * 2 ^ L' := by
      rw [hW, add_mul, one_mul]
      have : Arep < 2 ^ L' := by
        have : Arep ≤ 2 ^ Nr - 1 := Nat.div_le_self _ _
        have : 2 ^ Nr * 256 = 2 ^ L' := by rw [hL', pow_add]; norm_num
        omega
      omega
    have h1 : (τ + 1) * 2 ^ L' ≤ 2 ^ (s + 7 + h xs) * 2 ^ L' := Nat.mul_le_mul_right _ (by omega)
    have h2 : In < 2 ^ k * W := by rw [hIn]; have : 1 ≤ 2 ^ k * W := Nat.mul_pos (by positivity) hW1; omega
    calc In < 2 ^ k * W := h2
      _ ≤ 2 ^ k * ((τ + 1) * 2 ^ L') := Nat.mul_le_mul_left _ hW2.le
      _ ≤ 2 ^ k * (2 ^ (s + 7 + h xs) * 2 ^ L') := Nat.mul_le_mul_left _ h1
      _ = 2 ^ (k + L' + (s + 7 + h xs)) := by rw [← pow_add, ← pow_add]; ring_nf
      _ < 2 ^ (k + L' + (s + 7 + h xs) + 1) := Nat.pow_lt_pow_right (by norm_num) (by omega)
  have hhIn := h_le_of_lt In _ hInu (by omega)
  have hIl : 2 ^ (4 * r + 23) ≤ In := le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hInl'
  have dI := (hdec In hIl).1
  change _ ≤ ∑ i ∈ Finset.Ico (r + 4) (h In - (r + 9)), f (colPattern R In i) + KL at dI
  set α6 := S + 3 * k + 2 with hα6
  set Ntot := Nr + S + k - Lw with hNtot
  set β6 := Ntot + 1 with hβ6
  set V := max (h In - (r + 9)) β6 with hV
  have hSR : R + 2 ≤ S := by simp only [hS, Ssync]; omega
  have c1 : r + 4 ≤ α6 := by omega
  have c2 : α6 ≤ β6 := by omega
  have hext : ∑ i ∈ Finset.Ico (r + 4) (h In - (r + 9)), f (colPattern R In i) ≤
      ∑ i ∈ Finset.Ico (r + 4) V, f (colPattern R In i) := by
    apply Finset.sum_le_sum_of_subset_of_nonneg
    · intro i hi; have := Finset.mem_Ico.mp hi
      exact Finset.mem_Ico.mpr ⟨this.1, lt_of_lt_of_le this.2 (le_max_left _ _)⟩
    · intro i hi hni
      have h1 := Finset.mem_Ico.mp hi
      have h3 : h In - (r + 9) ≤ i := by
        by_contra hcon; exact hni (Finset.mem_Ico.mpr ⟨h1.1, by omega⟩)
      have h4 : i < β6 := by
        rcases le_total (h In - (r + 9)) β6 with h' | h'
        · have : V = β6 := max_eq_right h'; omega
        · have : V = h In - (r + 9) := max_eq_left h'; omega
      exact hfpos _ i (by omega) (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hInl')
  rw [← Finset.sum_Ico_consecutive _ c1 (le_trans c2 (le_max_right _ _)),
    ← Finset.sum_Ico_consecutive _ c2 (le_max_right _ _)] at hext
  have hb : ∀ (t : Finset ℕ), ∑ i ∈ t, f (colPattern R In i) ≤ t.card * Ff := by
    intro t
    have := Finset.sum_le_card_nsmul t (fun i => f (colPattern R In i)) Ff
      (fun i _ => le_trans (le_abs_self _) (hfb _))
    simpa using this
  have b1 := hb (Finset.Ico (r + 4) α6)
  have b3 := hb (Finset.Ico β6 V)
  simp only [Nat.card_Ico] at b1 b3
  have k1 : ((α6 - (r + 4) : ℕ) : ℝ) ≤ S + 3 * k + 2 := by
    have : α6 - (r + 4) ≤ S + 3 * k + 2 := by omega
    exact_mod_cast this
  have k3 : ((V - β6 : ℕ) : ℝ) ≤ s + 7 + h xs + Lw + 8 := by
    have : V - β6 ≤ s + 7 + h xs + Lw + 8 := by
      rcases le_total (h In - (r + 9)) β6 with h' | h'
      · have : V = β6 := max_eq_right h'; omega
      · have : V = h In - (r + 9) := max_eq_left h'; omega
    exact_mod_cast this
  -- the repetend block of the input
  set g : ℕ → ℝ := fun ω => f (Phi Q R 3 ω) + Ff * badc Q ω with hg
  have hg0 : ∀ ω, 0 ≤ g ω := fun ω => add_nonneg (hfΦ 3 ω) (mul_nonneg hFf0 (badc_nonneg Q ω))
  have hg2 : ∀ ω, g ω ≤ 2 * Ff := by
    intro ω
    have := le_trans (le_abs_self _) (hfb (Phi Q R 3 ω))
    have := mul_le_mul_of_nonneg_left (badc_le_one Q ω) hFf0
    simp only [hg]; linarith
  have hrep : ∀ i ∈ Finset.Ico α6 β6,
      f (colPattern R In i) ≤ g (2 ^ Lw * (2 ^ (Ntot - i) % M) / M) := by
    intro i hi
    have hi' := Finset.mem_Ico.mp hi
    set t := i - S - k with ht
    have hwin : win Q R i In = 2 ^ Lw * (2 ^ (Ntot - i) % M) / M := by
      unfold win
      rw [← hS, ← hLw, show i - S = k + t by omega, pow_add, ← Nat.div_div_eq_div_mul]
      have e1 : In / 2 ^ k = τ * 2 ^ L' + (Arep - 2) := by
        apply div_of_eq _ _ _ (2 ^ k - 1)
        · rw [hIn, hW]
          have : 1 ≤ 2 ^ k := Nat.one_le_two_pow
          have : 2 ^ k * (τ * 2 ^ L' + Arep - 1) = (τ * 2 ^ L' + (Arep - 2)) * 2 ^ k + 2 ^ k := by
            rw [show τ * 2 ^ L' + Arep - 1 = τ * 2 ^ L' + (Arep - 2) + 1 by omega]; ring
          omega
        · have : 1 ≤ 2 ^ k := Nat.one_le_two_pow; omega
      rw [e1]
      have e2 : τ * 2 ^ L' = 2 ^ t * (2 ^ Lw * (τ * 2 ^ (L' - t - Lw))) := by
        have hl : L' = t + Lw + (L' - t - Lw) := by omega
        conv_lhs => rw [hl]
        rw [pow_add, pow_add]; ring
      rw [e2, Nat.mul_add_div (by positivity), Nat.mul_add_mod]
      have e3 : Arep - 2 = (2 ^ Nr - (1 + 2 * M)) / M := by
        rw [hArep, show 2 ^ Nr - (1 + 2 * M) = (2 ^ Nr - 1) - M * 2 by omega,
          Nat.sub_mul_div]
      rw [e3, rep_window2 k Nr t Lw (1 + 2 * M) (by omega) (by omega)
        (le_trans (by have : 2 ^ (2 * k + 2) = 2 ^ (2 * k) * 4 := by rw [pow_add]; norm_num
                      omega) (pow_le_pow_right₀ (by norm_num) (show 2 * k + 2 ≤ t by omega)))
        (by omega)]
      rw [show Nr - t - Lw = Ntot - i by omega]
    by_cases hgood : good Q (win Q R i In)
    · rw [window_pattern Q R 3 In i hIn4 (by omega)
        (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hInl') hgood, hwin]
      simp only [hg]
      have := mul_nonneg hFf0 (badc_nonneg Q (2 ^ Lw * (2 ^ (Ntot - i) % M) / M)); linarith
    · have hbad : badc Q (win Q R i In) = 1 := by unfold badc; rw [if_neg hgood]
      rw [hwin] at hbad
      simp only [hg, hbad, mul_one]
      have := le_trans (le_abs_self _) (hfb (colPattern R In i))
      have := hfΦ 3 (2 ^ Lw * (2 ^ (Ntot - i) % M) / M)
      linarith
  have hrepsum : ∑ i ∈ Finset.Ico α6 β6, f (colPattern R In i) ≤
      q * ((P : ℝ) / 2 ^ Lw * ∑ ω ∈ Finset.range (2 ^ Lw), g ω + 4 * (2 * Ff) * (2 ^ Lw + 1)) := by
    refine le_trans (Finset.sum_le_sum hrep) ?_
    rw [Finset.sum_Ico_reflect (fun e => g (2 ^ Lw * (2 ^ e % M) / M)) α6 (by omega : β6 ≤ Ntot + 1)]
    rw [show Ntot + 1 - β6 = 0 by omega]
    have := exp_range_sum k q (by omega) (fun u => g (2 ^ Lw * u / M)) (fun u => hg0 _) 0
      (Ntot + 1 - α6) (by rw [show q * (2 * 3 ^ (k - 1)) = Nr from rfl]; omega)
    simp only [zero_add] at this
    refine le_trans this ?_
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    have := period_sum k Lw (by omega) g (2 * Ff) hg0 hg2
    have hPr' : ((P : ℕ) : ℝ) = 2 * 3 ^ (k - 1) := by simp only [hP]; push_cast; ring
    rw [hPr']
    exact this
  have hgsum : ∑ ω ∈ Finset.range (2 ^ Lw), g ω =
      2 ^ Lw * (mu Q R 3 f + Ff * beta Q R) := by
    have hne : (2 : ℝ) ^ Lw ≠ 0 := by positivity
    have e1 : ∑ ω ∈ Finset.range (2 ^ Lw), f (Phi Q R 3 ω) = 2 ^ Lw * mu Q R 3 f := by
      unfold mu; rw [← hLw]; field_simp
    have e2 : ∑ ω ∈ Finset.range (2 ^ Lw), badc Q ω = 2 ^ Lw * beta Q R := by
      unfold beta; rw [← hLw]; field_simp
    simp only [hg, Finset.sum_add_distrib, ← Finset.mul_sum, e1, e2]
    ring
  rw [hgsum] at hrepsum
  have hP2 : (P : ℝ) / 2 ^ Lw * (2 ^ Lw * (mu Q R 3 f + Ff * beta Q R)) =
      (P : ℝ) * (mu Q R 3 f + Ff * beta Q R) := by field_simp
  rw [hP2] at hrepsum
  -- assemble
  have hfin : lam * ((Nr : ℝ) - 2 * k - 2 * R - 6) ≤
      q * ((P : ℝ) * (mu Q R 3 f + Ff * beta Q R) + 4 * (2 * Ff) * (2 ^ Lw + 1)) +
        Ff * (S + 3 * k + 2) + Ff * (s + 7 + h xs + Lw + 8) + 2 * KL + B + C := by
    have m1 := mul_le_mul_of_nonneg_right k1 hFf0
    have m3 := mul_le_mul_of_nonneg_right k3 hFf0
    nlinarith
  have hNrr : (Nr : ℝ) = (q : ℝ) * (2 * 3 ^ (k - 1)) := by simp only [hNrd, hP]; push_cast; ring
  have hPr : (P : ℝ) = 2 * 3 ^ (k - 1) := by simp only [hP]; push_cast; ring
  have hRr : (R : ℝ) = r + 5 := by simp only [hR]; push_cast; ring
  have hsr : (s : ℝ) = 2 * k + 2 := by simp only [hs]; push_cast; ring
  have hSL : (S : ℝ) ≤ Lw := by exact_mod_cast (show S ≤ Lw by omega)
  rw [hNrr, hPr, hRr, hsr] at hfin
  have : Ff * (S + 3 * k + 2) + Ff * (2 * k + 2 + 7 + h xs + Lw + 8) ≤
      Ff * (2 * Lw + 6 * k + h xs + 60) := by
    rw [← mul_add]; apply mul_le_mul_of_nonneg_left _ hFf0; linarith
  linarith

/-! The forced-top long-odd families -/

set_option maxHeartbeats 8000000 in
theorem lf7_inst (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) (KL : ℝ) (hKL : 0 ≤ KL)
    (hdec : ∀ x, 2 ^ (4 * r + 23) ≤ x →
      energy r a b x ≤ ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)),
        redQ (r + 2) (aS r a b) (colPattern (r + 5) x i) + KL ∧
      (kap1 r b (thetaOf r x) = kmax r b (x % 4) →
        ∑ i ∈ Finset.Ico (r + 4) (h x - (r + 9)),
          redQ (r + 2) (aS r a b) (colPattern (r + 5) x i) - KL ≤ energy r a b x))
    (p : ℕ) (hp : p < 4) (xs : ℕ) (hxs4 : xs % 4 = p) (hxsl : 2 ^ (4 * r + 23) ≤ xs)
    (hxsk : kap1 r b (thetaOf r xs) = kmax r b p)
    (j Q N : ℕ) (hj : r + 8 ≤ j) (hN : 4 * j + 2 * Lwin Q (r + 5) + 8 * r + 60 ≤ N)
    (hX : X ≤ 2 ^ N) :
    mu Q (r + 5) p (redQ (r + 2) (aS r a b)) *
        (((N + h (A0Of p * 3 ^ (2 * j)) + 8 : ℕ) : ℝ) - (r + 5) - 8 - Ssync Q (r + 5)) -
      mu Q (r + 5) 3 (redQ (r + 2) (aS r a b)) * ((N : ℝ) - (r + 5) - 2 - Ssync Q (r + 5)) ≤
      redQ (r + 2) (aS r a b) (qOnes (r + 5)) * (2 * j + 2) +
      (wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b))) *
        (2 * (r + 5 : ℝ) + Ssync Q (r + 5) + 18 + (h xs + 12 : ℕ) + 8200 +
          beta Q (r + 5) * (((N + h (A0Of p * 3 ^ (2 * j)) + 8 : ℕ) : ℝ) + N)) +
        2 * KL + B + C := by
  set m := 2 * j with hm
  set A := A0Of p * 3 ^ m with hAdef
  set hA := h A with hhA
  set L := N + hA + 8 with hL
  set T := 2 ^ (L - 6) * (64 * xs + 63) with hT
  set Z0 := T / A + 1 with hZ0
  set Dd := A * Z0 + (d1Of p * 3 ^ m - 1) with hDd
  have hP : 1 ≤ 3 ^ m := Nat.one_le_pow _ _ (by norm_num)
  have h9 : 2 ^ (3 * j) ≤ 3 ^ m := by
    rw [hm, pow_mul, pow_mul]; exact le_trans (by norm_num) (nine_pow_ge j)
  have h16 : 3 ^ m ≤ 2 ^ (4 * j) := by
    rw [hm, pow_mul, pow_mul]; exact le_trans (nine_pow_le j) (by norm_num)
  have hA0 : 16 ≤ A0Of p ∧ A0Of p ≤ 36 := by unfold A0Of; split_ifs <;> norm_num
  have hd1 : 4 ≤ d1Of p ∧ d1Of p ≤ 27 := by unfold d1Of; split_ifs <;> norm_num
  have hdA : d1Of p ≤ A0Of p := by unfold d1Of A0Of; split_ifs <;> omega
  have hAlo : 2 ^ (3 * j + 4) ≤ A := by
    calc 2 ^ (3 * j + 4) = 2 ^ (3 * j) * 16 := by rw [pow_add]; norm_num
      _ ≤ 3 ^ m * A0Of p := Nat.mul_le_mul h9 (by omega)
      _ = A := by rw [hAdef]; ring
  have hAhi : A < 2 ^ (4 * j + 6) := by
    rw [hAdef, pow_add]
    calc A0Of p * 3 ^ m ≤ 36 * 2 ^ (4 * j) := Nat.mul_le_mul hA0.2 h16
      _ < 2 ^ (4 * j) * 2 ^ 6 := by have := Nat.one_le_two_pow (n := 4 * j); norm_num; omega
  have hA1 : 1 ≤ A := le_trans Nat.one_le_two_pow hAlo
  have hAh1 := two_pow_h_le A (by omega)
  have hAh2 := lt_two_pow_h A
  have hhAlo : 3 * j + 5 ≤ hA := by have := lt_h_of_le A _ hAlo; omega
  have hhAhi : hA ≤ 4 * j + 6 := h_le_of_lt A _ hAhi (by omega)
  have hLS : Lwin Q (r + 5) = Ssync Q (r + 5) + (r + 5) + 2 := by simp only [Lwin, Ssync]; ring
  have hdA' : d1Of p * 3 ^ m - 1 < A := by
    have : d1Of p * 3 ^ m ≤ A := Nat.mul_le_mul_right _ hdA
    have : 1 ≤ d1Of p * 3 ^ m := Nat.mul_pos (by omega) hP
    omega
  -- the target window for the output
  have hxs1 : 1 ≤ xs := le_trans Nat.one_le_two_pow hxsl
  have hTlo : T ≤ A * (T / A) + A := by
    have := Nat.div_add_mod T A; have := Nat.mod_lt T (show 0 < A by omega); nlinarith
  have hThi : A * (T / A) ≤ T := Nat.mul_div_le T A
  have hAN : A * (2 ^ N + 2) ≤ 2 ^ (L - 6) := by
    have : A * (2 ^ N + 2) ≤ 2 ^ hA * (2 * 2 ^ N) := by
      have : 2 ^ N + 2 ≤ 2 * 2 ^ N := by
        have : 2 ≤ 2 ^ N := le_trans (by norm_num) (pow_le_pow_right₀ (by norm_num) (show 1 ≤ N by omega))
        omega
      exact Nat.mul_le_mul hAh2.le this
    calc A * (2 ^ N + 2) ≤ 2 ^ hA * (2 * 2 ^ N) := this
      _ = 2 ^ (hA + N + 1) := by rw [pow_add, pow_add]; ring
      _ ≤ 2 ^ (L - 6) := pow_le_pow_right₀ (by norm_num) (by omega)
  have outv : ∀ z < 2 ^ N, fOut (A0Of p) (d1Of p) m Z0 z = A * z + Dd := by
    intro z _; simp only [fOut, hDd, hAdef]; ring
  have outq : ∀ z < 2 ^ N, fOut (A0Of p) (d1Of p) m Z0 z / 2 ^ (L - 6) = 64 * xs + 63 := by
    intro z hz
    rw [outv z hz]
    apply div_of_eq _ _ _ (A * z + Dd - T)
    · have : T ≤ A * z + Dd := by
        have : A * Z0 = A * (T / A) + A := by rw [hZ0]; ring
        simp only [hDd]; nlinarith
      rw [show (64 * xs + 63) * 2 ^ (L - 6) = T by rw [hT]; ring]; omega
    · have h1 : A * z ≤ A * (2 ^ N) := Nat.mul_le_mul_left _ hz.le
      have : A * Z0 = A * (T / A) + A := by rw [hZ0]; ring
      have : A * (2 ^ N + 2) = A * 2 ^ N + 2 * A := by ring
      simp only [hDd]; omega
  have outl : ∀ z < 2 ^ N, 2 ^ L ≤ fOut (A0Of p) (d1Of p) m Z0 z := by
    intro z hz
    have := Nat.div_mul_le_self (fOut (A0Of p) (d1Of p) m Z0 z) (2 ^ (L - 6))
    rw [outq z hz] at this
    have e : 2 ^ L = 64 * 2 ^ (L - 6) := by
      have hl : L = (L - 6) + 6 := by omega
      conv_lhs => rw [hl]
      rw [pow_add]; ring
    nlinarith
  have outtop : ∀ z < 2 ^ N, kap1 r b (thetaOf r (fOut (A0Of p) (d1Of p) m Z0 z)) = kmax r b p := by
    intro z hz
    obtain ⟨hth, -⟩ := top_force r xs _ L (by omega) hxsl
      (by rw [fOut_mod4 p j Z0 z hp, hxs4]) (outq z hz)
    rw [hth, hxsk]
  -- bounds on the input
  have hZlo : 2 ^ N ≤ Z0 := by
    have : 2 ^ (L - 6) * 64 ≤ T := by rw [hT]; exact Nat.mul_le_mul_left _ (by omega)
    have : 2 ^ (L - 6) * 64 = 2 ^ hA * 2 ^ (N + 8) := by
      rw [← pow_add, show 2 ^ (L - 6) * 64 = 2 ^ (L - 6 + 6) by rw [pow_add]; norm_num]
      congr 1; omega
    have hdivlo : 2 ^ (N + 8) ≤ T / A := by
      rw [Nat.le_div_iff_mul_le (by omega)]
      calc 2 ^ (N + 8) * A ≤ 2 ^ (N + 8) * 2 ^ hA := Nat.mul_le_mul_left _ hAh2.le
        _ = 2 ^ (L - 6) * 64 := by rw [this]; ring
        _ ≤ T := by assumption
    have : 2 ^ N ≤ 2 ^ (N + 8) := pow_le_pow_right₀ (by norm_num) (by omega)
    omega
  have hZhi : Z0 + 2 ^ N + 1 ≤ 2 ^ (N + h xs + 11) := by
    have hx := lt_two_pow_h xs
    have hT2 : T < 2 ^ (L - 6) * (128 * 2 ^ h xs) := by
      rw [hT]; exact Nat.mul_lt_mul_of_pos_left (by omega) (by positivity)
    have hdiv : T / A < 2 ^ (N + h xs + 10) := by
      rw [Nat.div_lt_iff_lt_mul (by omega)]
      calc T < 2 ^ (L - 6) * (128 * 2 ^ h xs) := hT2
        _ = 2 ^ (N + h xs + 10) * 2 ^ (hA - 1) := by
          rw [show (128 : ℕ) = 2 ^ 7 by norm_num, ← pow_add, ← pow_add, ← pow_add]
          congr 1; omega
        _ ≤ 2 ^ (N + h xs + 10) * A := Nat.mul_le_mul_left _ hAh1
    have h2N : 2 ^ N * 2 ≤ 2 ^ (N + h xs + 10) := by
      rw [← pow_succ]; exact pow_le_pow_right₀ (by norm_num) (by omega)
    have h1N : 1 ≤ 2 ^ N := Nat.one_le_two_pow
    calc Z0 + 2 ^ N + 1 = T / A + 2 ^ N + 2 := by rw [hZ0]; ring
      _ ≤ 2 ^ (N + h xs + 10) + 2 ^ (N + h xs + 10) := by omega
      _ = 2 ^ (N + h xs + 11) := by rw [pow_succ]; ring
  have hc1 : 1 ≤ cOf p := by unfold cOf; split_ifs <;> norm_num
  have hc3 : cOf p ≤ 3 := by unfold cOf; split_ifs <;> norm_num
  have hdI : 2 ^ (m + 2) * cOf p - 1 < 2 ^ (m + 4) := by
    have : 2 ^ (m + 2) * cOf p < 2 ^ (m + 4) := by
      rw [show 2 ^ (m + 4) = 2 ^ (m + 2) * 4 by rw [pow_add, pow_add]; ring]
      exact Nat.mul_lt_mul_of_pos_left (by omega) (by positivity)
    omega
  have hfac : A = 2 ^ aOOf p * AmOf p m := by
    rw [hAdef]
    rcases (show p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 by omega) with rfl | rfl | rfl | rfl <;>
      simp [A0Of, aOOf, AmOf, pow_succ] <;> ring
  have hAodd : AmOf p m % 2 = 1 := by
    rcases (show p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 by omega) with rfl | rfl | rfl | rfl <;>
      simp [AmOf, Nat.pow_mod]
  have haO : 2 ≤ aOOf p ∧ aOOf p ≤ 4 := by unfold aOOf; split_ifs <;> norm_num
  have hMm : m ≤ MOf p m ∧ MOf p m ≤ m + 2 := by unfold MOf; split_ifs <;> omega
  have hRS : Ssync Q (r + 5) + (r + 5) ≤ Lwin Q (r + 5) := by omega
  have := lf7_gen r a b X D B C hLB hAD KL hKL hdec j Q N L (h xs + 12) p (aOOf p) (AmOf p m)
    (Dd / 2 ^ aOOf p) (Dd % 2 ^ aOOf p) A Dd (m + 4) Z0 (2 ^ (m + 2) * cOf p - 1) (MOf p m)
    (fun z => fIn (cOf p) m Z0 z) (fun z => fOut (A0Of p) (d1Of p) m Z0 z)
    hj (by omega) hX (by omega) (by omega)
    (fun z => by simp only [fIn]; ring_nf) hdI (by omega) (fun z => fIn_mod4 p m Z0 z)
    (fun z => by
      show fIn (cOf p) m Z0 z % 2 ^ (2 * j + 2) = 2 ^ (2 * j + 2) - 1
      unfold fIn
      have e : 2 ^ (m + 4) * (Z0 + z) + (2 ^ (m + 2) * cOf p - 1) =
          (2 ^ (m + 2) - 1) + 2 ^ (2 * j + 2) * (4 * (Z0 + z) + (cOf p - 1)) := by
        have : 1 ≤ 2 ^ (m + 2) := Nat.one_le_two_pow
        zify [this, hc1, show 1 ≤ 2 ^ (m + 2) * cOf p from Nat.mul_pos (by positivity) (by omega)]
        rw [hm]; ring
      rw [e, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by
        show 2 ^ (2 * j + 2) - 1 < 2 ^ (2 * j + 2)
        have := Nat.one_le_two_pow (n := 2 * j + 2); omega)])
    (fun z => by
      show fOut (A0Of p) (d1Of p) m Z0 z = _
      have e : fOut (A0Of p) (d1Of p) m Z0 z = A * z + Dd := by simp only [fOut, hDd, hAdef]; ring
      rw [e, hfac]
      conv_lhs => rw [← Nat.div_add_mod Dd (2 ^ aOOf p)]
      ring)
    hAodd (Nat.mod_lt _ (by positivity)) haO (fun z => fOut_mod4 p j Z0 z hp)
    (fun z => by simp only [fOut, hDd, hAdef]; ring)
    (by
      calc 2 ^ L = 2 ^ (N + 10) * 2 ^ (hA - 2) := by rw [← pow_add]; congr 1; omega
        _ ≤ 2 ^ (N + 10) * A := Nat.mul_le_mul_left _
            (le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) hAh1))
    (by
      calc 4 * A ≤ 4 * 2 ^ (4 * j + 6) := Nat.mul_le_mul_left _ hAhi.le
        _ = 2 ^ (4 * j + 8) := by rw [pow_add, pow_add]; ring
        _ ≤ 2 ^ (N + 1 - (r + 5) - Ssync Q (r + 5)) := pow_le_pow_right₀ (by norm_num) (by omega))
    hA1 ⟨by omega, le_trans (by omega : MOf p m ≤ N) (le_of_lt Nat.lt_two_pow_self)⟩
    (fun z hz => by
      obtain ⟨o1, o2⟩ := fam_orbit p m Z0 z hp (by omega)
      exact ⟨o1, fun i hi => le_trans (by omega) (o2 i hi)⟩)
    (fun z hz => by
      show 2 ^ (N + (m + 4)) ≤ fIn (cOf p) m Z0 z ∧ fIn (cOf p) m Z0 z < 2 ^ (N + (m + 4) + (h xs + 12))
      unfold fIn
      have l1 : 2 ^ (m + 4) * 2 ^ N ≤ 2 ^ (m + 4) * (Z0 + z) := Nat.mul_le_mul_left _ (by omega)
      have l2 : 2 ^ (m + 4) * (Z0 + z + 1) ≤ 2 ^ (m + 4) * 2 ^ (N + h xs + 11) :=
        Nat.mul_le_mul_left _ (by omega)
      have e1 : 2 ^ (N + (m + 4)) = 2 ^ (m + 4) * 2 ^ N := by rw [← pow_add]; ring_nf
      have e2 : 2 ^ (N + (m + 4) + (h xs + 12)) = 2 * (2 ^ (m + 4) * 2 ^ (N + h xs + 11)) := by
        rw [← pow_add, ← pow_succ']; ring_nf
      have e4 : 2 ^ (m + 4) * (Z0 + z + 1) = 2 ^ (m + 4) * (Z0 + z) + 2 ^ (m + 4) := by ring
      rw [e4] at l2
      rw [e1, e2]; constructor <;> omega)
    (fun z hz => outl z hz) (fun z hz => outtop z hz)
  push_cast at this ⊢
  exact this

/-! The linear round: the shifted weight is a coboundary -/

theorem lam_nonneg (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) :
    0 ≤ redQ (r + 2) (aS r a b) (qOnes (r + 5)) := by
  have hcyc := lin_cyc r a b X D B C hLB hAD
  unfold qOnes
  rw [← red_eq_redQ]
  apply red_nonneg (r + 2) (aS r a b) hcyc _ _ (by omega)
  have h1 : 2 ^ (r + 5 + 3 + (r + 2) + 5) * 2 ≤ 2 ^ (2 * (r + 5) + 10) := by
    rw [← pow_succ]; exact pow_le_pow_right₀ (by norm_num) (by omega)
  have := Nat.one_le_two_pow (n := r + 5 + 3 + (r + 2) + 5); omega

theorem alg1 (lam μ Fb E K c P q δ : ℝ) (hlam : 0 ≤ lam) (hP : 0 < P) (hq : 0 < q)
    (h : lam * (q * P - c) ≤ q * (P * (μ + Fb) + E) + K) (hE : E / P ≤ δ / 2)
    (hK : (K + lam * c) / (q * P) ≤ δ / 2) : lam ≤ μ + Fb + δ := by
  have hqP : 0 < q * P := mul_pos hq hP
  have e1 : E / P = q * E / (q * P) := by field_simp
  have h2 : lam ≤ μ + Fb + q * E / (q * P) + (K + lam * c) / (q * P) := by
    rw [← sub_nonneg]
    have e : μ + Fb + q * E / (q * P) + (K + lam * c) / (q * P) - lam =
        (q * (P * (μ + Fb) + E) + K - lam * (q * P - c)) / (q * P) := by field_simp; ring
    rw [e]; exact div_nonneg (by linarith) hqP.le
  rw [← e1] at h2; linarith

theorem alg2 (μ lam Fb δ K7 Z G j : ℝ) (hμ : 0 ≤ μ) (hj : 0 ≤ j) (hlam : lam ≤ μ + Fb + δ)
    (h1 : μ * (3 * j + 7) ≤ lam * (2 * j + 2) + K7 + G) (hG : G ≤ Fb * (12 * j + Z))
    (hjbig : K7 + Fb * Z ≤ δ * (j + 5)) (hFb : 0 ≤ Fb) (hδ : 0 ≤ δ) : μ ≤ 14 * Fb + 3 * δ := by
  have hj5 : 0 < j + 5 := by linarith
  have h2 : lam * (2 * j + 2) ≤ (μ + Fb + δ) * (2 * j + 2) :=
    mul_le_mul_of_nonneg_right hlam (by linarith)
  have h3 : μ * (j + 5) ≤ (14 * Fb + 3 * δ) * (j + 5) := by nlinarith
  exact le_of_mul_le_mul_right h3 hj5

theorem alg3 (μp μ3 Fb Lc N c1 c2 Kp η : ℝ) (hμp : 0 ≤ μp) (hμ3 : 0 ≤ μ3) (hFb : 0 ≤ Fb)
    (hη : 0 < η) (hLc : N ≤ Lc) (hLc2 : Lc ≤ N + c2) (hc1 : 0 ≤ c1) (hc2 : 0 ≤ c2)
    (h : μp * (Lc - c1) - μ3 * (N - c1 + 6) ≤ Kp + Fb * (Lc + N))
    (hN : 6 * μ3 + Kp + Fb * (c2 + 2 * c1) < η * (N - c1)) (hNc : c1 < N) :
    μp ≤ μ3 + 2 * Fb + η := by
  by_contra hcon
  push_neg at hcon
  have hpos : 0 < N - c1 := by linarith
  have k1 : μp * (N - c1) ≤ μp * (Lc - c1) := mul_le_mul_of_nonneg_left (by linarith) hμp
  have k2 : Fb * (Lc + N) ≤ Fb * (2 * N + c2) := mul_le_mul_of_nonneg_left (by linarith) hFb
  have k3 : (μ3 + 2 * Fb + η) * (N - c1) < μp * (N - c1) := mul_lt_mul_of_pos_right hcon hpos
  nlinarith


set_option maxHeartbeats 8000000 in
theorem lam_bound (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) (Q : ℕ) (δ : ℝ)
    (hδ : 0 < δ) :
    redQ (r + 2) (aS r a b) (qOnes (r + 5)) ≤ mu Q (r + 5) 3 (redQ (r + 2) (aS r a b)) +
      (wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b))) * beta Q (r + 5) + δ := by
  obtain ⟨KL, hKL, hdec⟩ := lin_dec r a b X D B C hLB hAD
  obtain ⟨xs, hxs4, hxsl, hxsk⟩ := kmax_attained r b 3 (by norm_num)
  have hlam0 := lam_nonneg r a b X D B C hLB hAD
  obtain ⟨Ff, hFf⟩ : ∃ Ff, Ff = wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b)) :=
    ⟨_, rfl⟩
  obtain ⟨lam, hlamd⟩ : ∃ lam, lam = redQ (r + 2) (aS r a b) (qOnes (r + 5)) := ⟨_, rfl⟩
  obtain ⟨Lw, hLw⟩ : ∃ Lw, Lw = Lwin Q (r + 5) := ⟨_, rfl⟩
  rw [← hlamd] at hlam0
  have hFf0 : 0 ≤ Ff := by
    rw [hFf]; have := wnorm_nonneg (aS r a b); have := wnorm_nonneg (pot (r + 2) (aS r a b))
    linarith
  have hB := hAD.1
  have hC := hAD.2.1
  obtain ⟨t0, ht0⟩ := exists_nat_gt (16 * Ff * (2 ^ Lw + 1) / δ)
  obtain ⟨k, hk⟩ : ∃ k, k = 2 * t0 + 3 := ⟨_, rfl⟩
  have hko : k % 2 = 1 := by omega
  have hk3 : 3 ≤ k := by omega
  obtain ⟨P, hPd⟩ : ∃ P : ℕ, P = 2 * 3 ^ (k - 1) := ⟨_, rfl⟩
  have hkP : k ≤ P := by
    have h1 : k - 1 < 2 ^ (k - 1) := Nat.lt_two_pow_self
    have h2 : 2 ^ (k - 1) ≤ 3 ^ (k - 1) := Nat.pow_le_pow_left (by norm_num) _
    omega
  have hP1 : 1 ≤ P := by omega
  have hPr : (0 : ℝ) < P := by exact_mod_cast hP1
  have hkPr : (k : ℝ) ≤ P := by exact_mod_cast hkP
  obtain ⟨K, hKd⟩ : ∃ K : ℝ, K = Ff * (2 * Lw + 6 * k + h xs + 60) + 2 * KL + B + C :=
    ⟨_, rfl⟩
  obtain ⟨c, hcd⟩ : ∃ c : ℝ, c = 2 * k + 2 * (r + 5) + 6 := ⟨_, rfl⟩
  have hK0 : 0 ≤ K := by
    have := mul_nonneg hFf0 (show (0 : ℝ) ≤ 2 * Lw + 6 * k + h xs + 60 by positivity)
    rw [hKd]; linarith
  have hc0 : 0 ≤ c := by rw [hcd]; positivity
  have hKc : 0 ≤ K + lam * c := add_nonneg hK0 (mul_nonneg hlam0 hc0)
  obtain ⟨q0, hq0⟩ :=
    exists_nat_gt (2 * (K + lam * c) / (δ * P) + ((Lw + 4 * k + 4 * r + X + 60 : ℕ) : ℝ))
  have hdivnn : 0 ≤ 2 * (K + lam * c) / (δ * P) :=
    div_nonneg (by linarith) (mul_pos hδ hPr).le
  have hcast : (0 : ℝ) ≤ ((Lw + 4 * k + 4 * r + X + 60 : ℕ) : ℝ) := Nat.cast_nonneg _
  have hqn : Lw + 4 * k + 4 * r + X + 60 < q0 := by
    have : ((Lw + 4 * k + 4 * r + X + 60 : ℕ) : ℝ) < q0 := by linarith
    exact_mod_cast this
  have hqP : Lwin Q (r + 5) + 4 * k + 4 * r + X + 60 ≤ q0 * (2 * 3 ^ (k - 1)) := by
    rw [← hLw, ← hPd]; exact le_trans hqn.le (Nat.le_mul_of_pos_right _ hP1)
  have hf6 := f6 r a b X D B C hLB hAD KL hKL hdec Q k q0 xs hk3 hko hxs4 hxsl hxsk hqP
  have hPr' : (2 * 3 ^ (k - 1) : ℝ) = P := by rw [hPd]; push_cast; ring
  rw [← hFf, ← hlamd, ← hLw, hPr'] at hf6
  rw [← hFf, ← hlamd]
  have hqpos : (0 : ℝ) < q0 := by linarith
  refine alg1 lam _ _ (8 * Ff * (2 ^ Lw + 1)) K c P q0 δ hlam0 hPr hqpos ?_ ?_ ?_
  · rw [hKd, hcd]; linarith
  · rw [div_le_iff₀ hPr]
    have h1 : 16 * Ff * (2 ^ Lw + 1) / δ < k := by
      have : (t0 : ℝ) < k := by rw [hk]; push_cast; linarith
      linarith
    rw [div_lt_iff₀ hδ] at h1
    have := mul_le_mul_of_nonneg_left hkPr hδ.le
    linarith
  · rw [div_le_iff₀ (mul_pos hqpos hPr)]
    have h1 : 2 * (K + lam * c) / (δ * P) < q0 := by linarith
    rw [div_lt_iff₀ (mul_pos hδ hPr)] at h1
    linarith

set_option maxHeartbeats 8000000 in
theorem lin_mu_small (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) :
    ∀ p < 4, ∀ ε > 0, ∀ Q0, ∃ Q ≥ Q0, mu Q (r + 2 + 3) p (redQ (r + 2) (aS r a b)) ≤ ε := by
  intro p hp ε hε Q0
  have hcyc := lin_cyc r a b X D B C hLB hAD
  obtain ⟨KL, hKL, hdec⟩ := lin_dec r a b X D B C hLB hAD
  have hlam0 := lam_nonneg r a b X D B C hLB hAD
  have hB := hAD.1
  have hC := hAD.2.1
  obtain ⟨Ff, hFf⟩ : ∃ Ff, Ff = wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b)) :=
    ⟨_, rfl⟩
  have hFf0 : 0 ≤ Ff := by
    rw [hFf]; have := wnorm_nonneg (aS r a b); have := wnorm_nonneg (pot (r + 2) (aS r a b))
    linarith
  have hF1 : (0 : ℝ) < 80 * Ff + 1 := by linarith
  obtain ⟨Q1, hQ1⟩ :=
    exists_pow_lt_of_lt_one (div_pos hε hF1) (show (63 / 64 : ℝ) < 1 by norm_num)
  refine ⟨max Q0 Q1, le_max_left _ _, ?_⟩
  obtain ⟨Q, hQd⟩ : ∃ Q, Q = max Q0 Q1 := ⟨_, rfl⟩
  rw [← hQd]
  have hQ1' : Q1 ≤ Q := hQd ▸ le_max_right _ _
  show mu Q (r + 5) p (redQ (r + 2) (aS r a b)) ≤ ε
  have hμ30 : 0 ≤ mu Q (r + 5) 3 (redQ (r + 2) (aS r a b)) :=
    mu_nonneg_redQ (r + 2) (aS r a b) hcyc Q 3 (by norm_num)
  have hμp0 : 0 ≤ mu Q (r + 5) p (redQ (r + 2) (aS r a b)) :=
    mu_nonneg_redQ (r + 2) (aS r a b) hcyc Q p hp
  obtain ⟨β, hβd⟩ : ∃ β, β = beta Q (r + 5) := ⟨_, rfl⟩
  obtain ⟨μ3, hμ3d⟩ : ∃ μ3, μ3 = mu Q (r + 5) 3 (redQ (r + 2) (aS r a b)) := ⟨_, rfl⟩
  obtain ⟨lam, hlamd⟩ : ∃ lam, lam = redQ (r + 2) (aS r a b) (qOnes (r + 5)) := ⟨_, rfl⟩
  obtain ⟨S, hSd⟩ : ∃ S : ℕ, S = Ssync Q (r + 5) := ⟨_, rfl⟩
  obtain ⟨Lw, hLw⟩ : ∃ Lw, Lw = Lwin Q (r + 5) := ⟨_, rfl⟩
  rw [← hlamd] at hlam0
  rw [← hμ3d] at hμ30
  have hβ0 : 0 ≤ β := hβd ▸ beta_nonneg Q (r + 5)
  have hβs : 80 * Ff * β ≤ ε := by
    have h1 : β ≤ (63 / 64 : ℝ) ^ Q1 := by
      rw [hβd, beta_eq]; exact pow_le_pow_of_le_one (by norm_num) (by norm_num) hQ1'
    have h2 := lt_of_le_of_lt h1 hQ1
    rw [lt_div_iff₀ hF1] at h2
    have := mul_nonneg hFf0 hβ0
    linarith
  have hFb0 : 0 ≤ Ff * β := mul_nonneg hFf0 hβ0
  -- Step 2: the class 3 mean
  have hμ3le : μ3 ≤ 14 * (Ff * β) + 3 * (ε / 16) := by
    obtain ⟨xs3, hxs34, hxs3l, hxs3k⟩ := kmax_attained r b 3 (by norm_num)
    have hδ : (0 : ℝ) < ε / 16 := by linarith
    have hlam := lam_bound r a b X D B C hLB hAD Q (ε / 16) hδ
    rw [← hFf, ← hlamd, ← hμ3d, ← hβd] at hlam
    obtain ⟨K7, hK7d⟩ : ∃ K7 : ℝ, K7 = Ff * (2 * (r + 5 : ℝ) + S + 18 + (h xs3 + 12 : ℕ) + 8200) +
        2 * KL + B + C := ⟨_, rfl⟩
    have hK70 : 0 ≤ K7 := by
      have := mul_nonneg hFf0 (show (0 : ℝ) ≤ 2 * (r + 5 : ℝ) + S + 18 + (h xs3 + 12 : ℕ) + 8200
        by positivity)
      rw [hK7d]; linarith
    obtain ⟨cN, hcNd⟩ : ∃ cN : ℕ, cN = 2 * Lw + 8 * r + 60 + X := ⟨_, rfl⟩
    obtain ⟨Z, hZd⟩ : ∃ Z : ℝ, Z = 2 * (cN : ℝ) + 14 := ⟨_, rfl⟩
    obtain ⟨j0, hj0⟩ := exists_nat_gt ((K7 + Ff * β * Z) / (ε / 16))
    obtain ⟨j, hj⟩ : ∃ j, j = j0 + r + 8 := ⟨_, rfl⟩
    obtain ⟨N, hN⟩ : ∃ N, N = 4 * j + cN := ⟨_, rfl⟩
    have hX : X ≤ 2 ^ N := le_trans (by omega : X ≤ N) (le_of_lt Nat.lt_two_pow_self)
    have hl := lf7_inst r a b X D B C hLB hAD KL hKL hdec 3 (by norm_num) xs3 hxs34 hxs3l hxs3k
      j Q N (by omega) (by omega) hX
    rw [← hFf, ← hlamd, ← hμ3d, ← hβd, ← hSd] at hl
    have hA03 : A0Of 3 = 16 := by simp [A0Of]
    obtain ⟨hA, hhAd⟩ : ∃ hA, hA = h (A0Of 3 * 3 ^ (2 * j)) := ⟨_, rfl⟩
    rw [← hhAd] at hl
    have h9 : 2 ^ (3 * j) ≤ 3 ^ (2 * j) := by
      rw [pow_mul, pow_mul]; exact Nat.pow_le_pow_left (by norm_num) j
    have h16 : 3 ^ (2 * j) ≤ 2 ^ (4 * j) := by
      rw [pow_mul, pow_mul]; exact Nat.pow_le_pow_left (by norm_num) j
    have hAlo : 2 ^ (3 * j + 4) ≤ A0Of 3 * 3 ^ (2 * j) := by
      rw [hA03, pow_add]; norm_num; omega
    have hAhi : A0Of 3 * 3 ^ (2 * j) < 2 ^ (4 * j + 6) := by
      rw [hA03, pow_add]; have := Nat.one_le_two_pow (n := 4 * j); norm_num; omega
    have hhA1 : 3 * j + 5 ≤ hA := by
      have := lt_h_of_le _ _ hAlo; omega
    have hhA2 : hA ≤ 4 * j + 6 := hhAd ▸ h_le_of_lt _ _ hAhi (by omega)
    have hhA1r : (3 * j + 5 : ℝ) ≤ hA := by exact_mod_cast hhA1
    have hhA2r : (hA : ℝ) ≤ 4 * j + 6 := by exact_mod_cast hhA2
    have eL : ((N + hA + 8 : ℕ) : ℝ) = N + hA + 8 := by push_cast; ring
    rw [eL] at hl
    have hNr : (N : ℝ) = 4 * j + cN := by rw [hN]; push_cast; ring
    refine alg2 μ3 lam (Ff * β) (ε / 16) K7 Z (Ff * β * ((N : ℝ) + hA + 8 + N)) j hμ30
      (Nat.cast_nonneg j) hlam ?_ ?_ ?_ hFb0 hδ.le
    · have hμL := mul_le_mul_of_nonneg_left hhA1r hμ30
      rw [hK7d]; linarith
    · refine mul_le_mul_of_nonneg_left ?_ hFb0
      rw [hZd]; linarith
    · rw [div_lt_iff₀ hδ] at hj0
      have hjj : (j0 : ℝ) ≤ j := by exact_mod_cast (show j0 ≤ j by omega)
      have := mul_le_mul_of_nonneg_left hjj hδ.le
      linarith
  -- Step 3: the other classes
  by_cases hp3 : p = 3
  · subst hp3; rw [← hμ3d]; linarith
  · obtain ⟨xsp, hxsp4, hxspl, hxspk⟩ := kmax_attained r b p hp
    obtain ⟨μp, hμpd⟩ : ∃ μp, μp = mu Q (r + 5) p (redQ (r + 2) (aS r a b)) := ⟨_, rfl⟩
    rw [← hμpd]
    rw [← hμpd] at hμp0
    obtain ⟨Kp, hKpd⟩ : ∃ Kp : ℝ, Kp = lam * (2 * ((r + 8 : ℕ) : ℝ) + 2) +
        Ff * (2 * (r + 5 : ℝ) + S + 18 + (h xsp + 12 : ℕ) + 8200) + 2 * KL + B + C := ⟨_, rfl⟩
    have hKp0 : 0 ≤ Kp := by
      have h1 := mul_nonneg hFf0 (show (0 : ℝ) ≤ 2 * (r + 5 : ℝ) + S + 18 + (h xsp + 12 : ℕ) +
        8200 by positivity)
      have h2 := mul_nonneg hlam0 (show (0 : ℝ) ≤ 2 * ((r + 8 : ℕ) : ℝ) + 2 by positivity)
      rw [hKpd]; linarith
    obtain ⟨c1, hc1d⟩ : ∃ c1 : ℝ, c1 = (r : ℝ) + 5 + 8 + S := ⟨_, rfl⟩
    obtain ⟨c2, hc2d⟩ : ∃ c2 : ℝ, c2 = 4 * ((r : ℝ) + 8) + 14 := ⟨_, rfl⟩
    have hc1 : 0 ≤ c1 := by rw [hc1d]; positivity
    have hc2 : 0 ≤ c2 := by rw [hc2d]; positivity
    obtain ⟨Kq, hKqd⟩ : ∃ Kq : ℝ, Kq = 6 * μ3 + Kp + Ff * β * (c2 + 2 * c1) := ⟨_, rfl⟩
    have hKq : 0 ≤ Kq := by
      have := mul_nonneg hFb0 (add_nonneg hc2 (mul_nonneg (by norm_num : (0 : ℝ) ≤ 2) hc1))
      rw [hKqd]; linarith
    obtain ⟨cN, hcNd⟩ : ∃ cN : ℕ, cN = 4 * (r + 8) + 2 * Lw + 8 * r + 60 + X := ⟨_, rfl⟩
    obtain ⟨N, hN⟩ := exists_nat_gt (Kq / (ε / 8) + c1 + cN)
    have hε8 : (0 : ℝ) < ε / 8 := by linarith
    have hdn : 0 ≤ Kq / (ε / 8) := div_nonneg hKq hε8.le
    have hcN0 : (0 : ℝ) ≤ cN := Nat.cast_nonneg _
    have hNn : cN < N := by
      have : (cN : ℝ) < N := by linarith
      exact_mod_cast this
    have hX : X ≤ 2 ^ N := le_trans (by omega : X ≤ N) (le_of_lt Nat.lt_two_pow_self)
    have hl := lf7_inst r a b X D B C hLB hAD KL hKL hdec p hp xsp hxsp4 hxspl hxspk (r + 8) Q N
      le_rfl (by omega) hX
    rw [← hFf, ← hlamd, ← hμ3d, ← hμpd, ← hβd, ← hSd] at hl
    have h16 : 3 ^ (2 * (r + 8)) ≤ 2 ^ (4 * (r + 8)) := by
      rw [pow_mul, pow_mul]; exact Nat.pow_le_pow_left (by norm_num) _
    have hA0 : A0Of p ≤ 36 := by unfold A0Of; split_ifs <;> norm_num
    obtain ⟨hA, hhAd⟩ : ∃ hA, hA = h (A0Of p * 3 ^ (2 * (r + 8))) := ⟨_, rfl⟩
    rw [← hhAd] at hl
    have hAhi : A0Of p * 3 ^ (2 * (r + 8)) < 2 ^ (4 * (r + 8) + 6) := by
      have h1 : A0Of p * 3 ^ (2 * (r + 8)) ≤ 36 * 2 ^ (4 * (r + 8)) := Nat.mul_le_mul hA0 h16
      rw [pow_add]; have := Nat.one_le_two_pow (n := 4 * (r + 8)); norm_num; omega
    have hhA2 : hA ≤ 4 * (r + 8) + 6 := hhAd ▸ h_le_of_lt _ _ hAhi (by omega)
    have hhA2r : (hA : ℝ) ≤ 4 * ((r : ℝ) + 8) + 6 := by exact_mod_cast hhA2
    have eL : ((N + hA + 8 : ℕ) : ℝ) = N + hA + 8 := by push_cast; ring
    rw [eL] at hl
    have hhA0 : (0 : ℝ) ≤ hA := Nat.cast_nonneg _
    have hfin := alg3 μp μ3 (Ff * β) ((N : ℝ) + hA + 8) N c1 c2 Kp (ε / 8) hμp0 hμ30 hFb0 hε8
      (by linarith) (by rw [hc2d]; linarith) hc1 hc2 (by rw [hc1d, hKpd]; push_cast at hl ⊢; linarith)
      (by
        have h1 : Kq / (ε / 8) < N - c1 := by linarith
        rw [div_lt_iff₀ hε8, hKqd] at h1
        linarith)
      (by linarith)
    linarith

/-! The bound -/

theorem psum_upper (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D B C : ℝ)
    (hLB : LowerBounded r a b X D) (hAD : AlmostDecrease r a b X B C) (x : ℕ) :
    psum (r + 2) (aS r a b) x (r + 4) (h x - (r + 9)) ≤
      2 * wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b)) := by
  have hcyc := lin_cyc r a b X D B C hLB hAD
  have hvan := vanish (r + 2) (aS r a b) hcyc (lin_mu_small r a b X D B C hLB hAD)
  have hKw := wnorm_nonneg (aS r a b)
  have hKp := wnorm_nonneg (pot (r + 2) (aS r a b))
  by_cases hc : h x - (r + 9) ≤ r + 6
  · have h1 := psum_abs_le (r + 2) (aS r a b) x (r + 4) (h x - (r + 9))
    have h2 : ((h x - (r + 9) - (r + 4) : ℕ) : ℝ) ≤ 2 := by
      exact_mod_cast (show h x - (r + 9) - (r + 4) ≤ 2 by omega)
    have h3 := mul_le_mul_of_nonneg_right h2 hKw
    have := (abs_le.mp h1).2
    linarith
  · push_neg at hc
    rw [psum_split (r + 2) (aS r a b) x (r + 4) (r + 6) _ (by omega) hc.le,
      psum_eq_red (r + 2) (aS r a b) x (r + 6) _ hc.le]
    have hz : ∑ i ∈ Finset.Ico (r + 6) (h x - (r + 9)), red (r + 2) (aS r a b) x i = 0 := by
      apply Finset.sum_eq_zero
      intro i hi
      have hi' := Finset.mem_Ico.mp hi
      exact hvan x i (by omega) (two_pow_le_of_h x _ (by omega) (by omega))
    rw [hz]
    have h1 := psum_abs_le (r + 2) (aS r a b) x (r + 4) (r + 6)
    have h2 : ((r + 6 - (r + 4) : ℕ) : ℝ) = 2 := by
      rw [show r + 6 - (r + 4) = 2 by omega]; norm_num
    rw [h2] at h1
    have p1 := abs_le_wnorm (pot (r + 2) (aS r a b)) (colPattern (r + 2 + 2) x (r + 6))
    have p2 := abs_le_wnorm (pot (r + 2) (aS r a b)) (colPattern (r + 2 + 2) x (h x - (r + 9)))
    have := (abs_le.mp h1).2
    have := (abs_le.mp p1).1
    have := (abs_le.mp p2).2
    linarith

theorem claim : statement := by
  rintro r a b ⟨X, D, B, C, hLB, hAD⟩
  obtain ⟨KE, hKE, hE⟩ := lin_energy r a b X D B C hLB hAD
  obtain ⟨Y, hY⟩ : ∃ Y, Y = X + 2 ^ (4 * r + 23) := ⟨_, rfl⟩
  have hKw := wnorm_nonneg (aS r a b)
  have hKp := wnorm_nonneg (pot (r + 2) (aS r a b))
  have hD := hLB.2.1
  refine ⟨D + 2 * wnorm (aS r a b) + 2 * wnorm (pot (r + 2) (aS r a b)) + KE +
    ∑ y ∈ Finset.range Y, |energy r a b y|, fun x _ => ?_⟩
  have hS : 0 ≤ ∑ y ∈ Finset.range Y, |energy r a b y| :=
    Finset.sum_nonneg (fun _ _ => abs_nonneg _)
  by_cases hxY : x < Y
  · have : |energy r a b x| ≤ ∑ y ∈ Finset.range Y, |energy r a b y| :=
      Finset.single_le_sum (f := fun y => |energy r a b y|) (fun _ _ => abs_nonneg _)
        (Finset.mem_range.mpr hxY)
    linarith
  · push_neg at hxY
    have hx1 : 2 ^ (4 * r + 23) ≤ x := by omega
    have hx2 : X ≤ x := by have := Nat.one_le_two_pow (n := 4 * r + 23); omega
    have hup := (hE x hx1).1
    have hps := psum_upper r a b X D B C hLB hAD x
    have hlo := hLB.2.2 x hx2
    rw [abs_le]; constructor <;> linarith

end Collatz.L786
