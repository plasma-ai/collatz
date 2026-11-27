/-
Collatz/ModelsComputation/L1209_BoundedAutomaticZeroRunObstruction/Proof.lean -- proof of
claim L1209.

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof).

Proof route:

* The argument uses only that the upper value has finite range: an
  automaton's outputs are bounded by `Finset.univ.sup M.out`. It
  replaces the card's single forced segment, its probabilistic source
  control and its appeal to L1201 Section D by a chain of exact
  backward blocks, along which a weak upper value would have to rise
  without bound.
* Zero-run scan: `zState_append_replicate` and
  `zState_append_false_true` track the scan through appended zeros and
  through `01`; `bin_two_pow_mul` and `bin_four_mul_add_one` give
  `bin (2^R y) = bin y 0^R` and `bin (4a+1) = bin a 01`.
* Guard: `iterate_two_pow_mul` (`T^m (2^j y) = 2^(j-m) y`) gives
  `inOmega_two_pow_mul` (every `2^i y` lies in `Omega_H` with `y`) and
  the base point `inOmega_four_pow`.
* Block: for `y = 3q + 1` the source `n = srcChain q (k+1)`, with
  `srcChain q (k+1) = 4 srcChain q k + 1`, satisfies
  `3n + 1 = 4^(k+1) y`, so `T n = 2^(2k+1) y`, followed by `2k+1` even
  steps down to `y` (`srcChain_eq`). Its numeral is `bin q (01)^(k+1)`,
  so `Z(bin n) <= 2 Z(bin q) + 2k + 1`, while `Z(bin (T n)) >= 2^(2k+1)`
  (`zState_srcChain`, `four_mul_add_one_lt`). Choosing `k >= Z(bin q)`,
  `k >= 2` and `n = 1 mod 3` (`block_step`) puts the whole block in
  `Omega_H` with `Z` strictly rising on the odd step.
* Weak descent: on a lexicographically weak pair the upper value
  never rises along a guarded step (`upper_le`) and strictly drops on
  a guarded step where `Z` rises (`upper_lt`); along the even steps of
  a block it is monotone (`upper_le_two_pow_mul`). So each block
  strictly raises the upper value from `y` back to the source `n`.
* `claim`: iterating `block_step` from `4^(H+3)` produces sources with
  upper value above every bound, contradicting the finite range.
-/
import Collatz.ModelsComputation.L1209_BoundedAutomaticZeroRunObstruction.Statement

namespace Collatz.L1209

/-! ## The zero-run scan -/

/-- The scan state `(s, r)` of a word, read from `(0, 0)`. -/
def zState (w : List Bool) : ℕ × ℕ :=
  w.foldl zStep (0, 0)

theorem zeroRunWeight_eq (w : List Bool) :
    zeroRunWeight w = (zState w).1 + 2 ^ (zState w).2 :=
  rfl

theorem zState_append_replicate (w : List Bool) (R : ℕ) :
    zState (w ++ List.replicate R false) = ((zState w).1, (zState w).2 + R) := by
  induction R with
  | zero => simp
  | succ R ih =>
    rw [List.replicate_succ', ← List.append_assoc, zState, List.foldl_append, ← zState, ih]
    rfl

theorem zState_append_false_true (w : List Bool) :
    zState (w ++ [false, true]) = ((zState w).1 + 2 ^ ((zState w).2 + 1), 0) := by
  rw [zState, List.foldl_append, ← zState]
  generalize zState w = p
  obtain ⟨s, r⟩ := p
  rfl

/-! ## Binary numerals -/

theorem bin_two_mul {y : ℕ} (hy : y ≠ 0) : bin (2 * y) = bin y ++ [false] := by
  simp [bin, Nat.bit0_bits y hy]

theorem bin_two_pow_mul {y : ℕ} (hy : y ≠ 0) (R : ℕ) :
    bin (2 ^ R * y) = bin y ++ List.replicate R false := by
  induction R with
  | zero => simp
  | succ R ih =>
    rw [pow_succ, mul_comm (2 ^ R) 2, mul_assoc, bin_two_mul (by positivity), ih,
      List.replicate_succ', List.append_assoc]

theorem bin_four_mul_add_one {a : ℕ} (ha : a ≠ 0) :
    bin (4 * a + 1) = bin a ++ [false, true] := by
  have h : 4 * a + 1 = 2 * (2 * a) + 1 := by ring
  rw [h, bin, Nat.bit1_bits, Nat.bit0_bits a ha]
  simp [bin]

/-! ## Even steps and the guard -/

theorem collatzT_two_mul (x : ℕ) : collatzT (2 * x) = x := by
  rw [collatzT_of_even (by omega)]
  omega

theorem iterate_two_pow_mul (y : ℕ) {m j : ℕ} (h : m ≤ j) :
    collatzT^[m] (2 ^ j * y) = 2 ^ (j - m) * y := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Function.iterate_succ_apply', ih (by omega)]
    have hj : j - m = (j - (m + 1)) + 1 := by omega
    rw [hj, pow_succ, mul_comm (2 ^ (j - (m + 1))) 2, mul_assoc, collatzT_two_mul]

theorem two_pow_mul_mod_eight {e y : ℕ} (he : 1 ≤ e) : 2 ^ e * y % 8 ≠ 7 := by
  have h : 2 ^ e * y = 2 * (2 ^ (e - 1) * y) := by
    rw [← mul_assoc, ← pow_succ']
    congr 2
    omega
  rw [h]
  omega

theorem inOmega_two_pow_mul {H y : ℕ} (hy : InOmega H y) (i : ℕ) :
    InOmega H (2 ^ i * y) := by
  obtain ⟨hH, h3, hg⟩ := hy
  refine ⟨le_trans hH (Nat.le_mul_of_pos_left y (by positivity)), ?_, ?_⟩
  · intro h
    rcases (Nat.Prime.dvd_mul Nat.prime_three).1 h with h' | h'
    · have h2 := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h'
      omega
    · exact h3 h'
  · intro m hm
    by_cases hmi : m < i
    · rw [iterate_two_pow_mul y hmi.le]
      exact two_pow_mul_mod_eight (by omega)
    · have hm' : m = (m - i) + i := by omega
      rw [hm', Function.iterate_add_apply, iterate_two_pow_mul y le_rfl, Nat.sub_self,
        pow_zero, one_mul]
      exact hg _ (by omega)

theorem inOmega_four_pow (H : ℕ) : InOmega H (4 ^ (H + 3)) := by
  have h4 : (4 : ℕ) ^ (H + 3) = 2 ^ (2 * (H + 3)) * 1 := by
    rw [pow_mul]
    norm_num
  refine ⟨?_, ?_, ?_⟩
  · have h1 : H < 4 ^ H := Nat.lt_pow_self (by norm_num)
    have h2 : 4 ^ H ≤ 4 ^ (H + 3) := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  · intro h
    have h1 : (4 : ℕ) ^ (H + 3) % 3 = 1 := by
      rw [Nat.pow_mod]
      norm_num
    omega
  · intro m hm
    rw [h4, iterate_two_pow_mul 1 (by omega)]
    exact two_pow_mul_mod_eight (by omega)

/-! ## The source chain of a block -/

/-- The block sources over `y = 3q + 1`: `srcChain q 0 = q` and
`srcChain q (k+1) = 4 srcChain q k + 1`, whose numeral appends `01`. -/
def srcChain (q : ℕ) : ℕ → ℕ
  | 0 => q
  | k + 1 => 4 * srcChain q k + 1

theorem srcChain_eq (q k : ℕ) : 3 * srcChain q k + 1 = 4 ^ k * (3 * q + 1) := by
  induction k with
  | zero => simp [srcChain]
  | succ k ih =>
    rw [srcChain, pow_succ]
    linarith

theorem srcChain_mod (q k : ℕ) : srcChain q k % 3 = (q + k) % 3 := by
  induction k with
  | zero => simp [srcChain]
  | succ k ih =>
    rw [srcChain]
    omega

theorem srcChain_ne_zero {q : ℕ} (hq : q ≠ 0) (k : ℕ) : srcChain q k ≠ 0 := by
  cases k with
  | zero => exact hq
  | succ k =>
    rw [srcChain]
    omega

theorem zState_srcChain {q : ℕ} (hq : q ≠ 0) (k : ℕ) :
    zState (bin (srcChain q (k + 1))) =
      ((zState (bin q)).1 + 2 ^ ((zState (bin q)).2 + 1) + 2 * k, 0) := by
  induction k with
  | zero =>
    rw [srcChain, srcChain, bin_four_mul_add_one hq, zState_append_false_true]
    simp
  | succ k ih =>
    rw [srcChain, bin_four_mul_add_one (srcChain_ne_zero hq _), zState_append_false_true, ih]
    simp only [zero_add, pow_one, Prod.mk.injEq, and_true]
    ring

theorem four_mul_add_one_lt (k : ℕ) : 4 * k + 1 < 2 ^ (2 * k + 1) := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    rw [show 2 * (k + 1) + 1 = (2 * k + 1) + 2 by ring, pow_add]
    norm_num
    omega

/-! ## Weak lexicographic descent -/

/-- `(U, Z ∘ bin)` is lexicographically weak on every guarded step:
the negation of the claim's conclusion for the upper value `U`. -/
def LexWeak (H : ℕ) (U : ℕ → ℕ) : Prop :=
  ∀ x, InOmega H x → InOmega H (collatzT x) →
    toLex (U (collatzT x), zeroRunWeight (bin (collatzT x))) ≤
      toLex (U x, zeroRunWeight (bin x))

theorem upper_le {H : ℕ} {U : ℕ → ℕ} (hw : LexWeak H U) {x : ℕ} (hx : InOmega H x)
    (hTx : InOmega H (collatzT x)) : U (collatzT x) ≤ U x :=
  (Prod.Lex.toLex_le_toLex'.1 (hw x hx hTx)).1

theorem upper_lt {H : ℕ} {U : ℕ → ℕ} (hw : LexWeak H U) {x : ℕ} (hx : InOmega H x)
    (hTx : InOmega H (collatzT x))
    (hZ : zeroRunWeight (bin x) < zeroRunWeight (bin (collatzT x))) :
    U (collatzT x) < U x := by
  obtain ⟨h1, h2⟩ := Prod.Lex.toLex_le_toLex'.1 (hw x hx hTx)
  rcases Nat.lt_or_eq_of_le h1 with h | h
  · exact h
  · have := h2 h
    simp only at this
    omega

theorem upper_le_two_pow_mul {H : ℕ} {U : ℕ → ℕ} (hw : LexWeak H U) {y : ℕ}
    (hy : InOmega H y) (i : ℕ) : U y ≤ U (2 ^ i * y) := by
  induction i with
  | zero => simp
  | succ i ih =>
    have hT : collatzT (2 ^ (i + 1) * y) = 2 ^ i * y := by
      rw [pow_succ, mul_comm (2 ^ i) 2, mul_assoc, collatzT_two_mul]
    have h := upper_le hw (inOmega_two_pow_mul hy (i + 1))
      (by rw [hT]; exact inOmega_two_pow_mul hy i)
    rw [hT] at h
    omega

/-! ## One block -/

/-- From a point `y = 1 mod 3`, `y ≥ 4`, of `Omega_H`, a guarded block
`n -> T n = 2^(2k+1) y -> ... -> y` whose odd step raises `Z`; under
weak descent the upper value strictly rises from `y` to `n`. -/
theorem block_step {H : ℕ} {U : ℕ → ℕ} (hw : LexWeak H U) {y : ℕ} (hy : InOmega H y)
    (hy3 : y % 3 = 1) (hy4 : 4 ≤ y) :
    ∃ n, InOmega H n ∧ n % 3 = 1 ∧ 4 ≤ n ∧ U y < U n := by
  obtain ⟨q, hq⟩ : ∃ q, y = 3 * q + 1 := ⟨y / 3, by omega⟩
  have hq0 : q ≠ 0 := by omega
  set k := 3 * (zeroRunWeight (bin q) + 1) + (4 - (q + 1) % 3) % 3 with hk
  have hk2 : 2 ≤ k := by omega
  have hkZ : zeroRunWeight (bin q) ≤ k := by omega
  have hk3 : (q + (k + 1)) % 3 = 1 := by omega
  set n := srcChain q (k + 1) with hn
  have hn3 : 3 * n + 1 = 4 ^ (k + 1) * y := by rw [hn, srcChain_eq, hq]
  have h4 : (4 : ℕ) ^ (k + 1) = 2 * 2 ^ (2 * k + 1) := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul,
      show 2 * (k + 1) = (2 * k + 1) + 1 by ring, pow_succ]
    ring
  have hnodd : n % 2 = 1 := by
    rw [hn, srcChain]
    omega
  have hn4 : n % 4 = 1 := by
    rw [hn, srcChain]
    omega
  have hTn : collatzT n = 2 ^ (2 * k + 1) * y := by
    rw [collatzT_of_odd hnodd, hn3, h4, mul_assoc]
    omega
  have hnmod : n % 3 = 1 := by rw [hn, srcChain_mod]; exact hk3
  have hyn : y ≤ n := by
    have h1 : 4 ≤ 4 ^ (k + 1) := Nat.le_self_pow (by omega) 4
    have h2 : 4 * y ≤ 4 ^ (k + 1) * y := Nat.mul_le_mul_right y h1
    omega
  have hnΩ : InOmega H n := by
    refine ⟨le_trans hy.1 hyn, by omega, ?_⟩
    intro i hi
    rcases Nat.eq_zero_or_pos i with h0 | hpos
    · subst h0
      simp only [Function.iterate_zero, id]
      omega
    · have hi' : i = (i - 1) + 1 := by omega
      rw [hi', Function.iterate_succ_apply, hTn, iterate_two_pow_mul y (by omega)]
      exact two_pow_mul_mod_eight (by omega)
  have hTnΩ : InOmega H (collatzT n) := by
    rw [hTn]
    exact inOmega_two_pow_mul hy _
  have hZ : zeroRunWeight (bin n) < zeroRunWeight (bin (collatzT n)) := by
    rw [hTn, zeroRunWeight_eq, zeroRunWeight_eq, hn, zState_srcChain hq0,
      bin_two_pow_mul (by omega), zState_append_replicate]
    have hZq := hkZ
    rw [zeroRunWeight_eq] at hZq
    have hp : 2 ^ (2 * k + 1) ≤ 2 ^ ((zState (bin y)).2 + (2 * k + 1)) :=
      Nat.pow_le_pow_right (by norm_num) (by omega)
    have hlt := four_mul_add_one_lt k
    simp only [pow_zero, pow_succ] at hZq ⊢
    simp only [pow_succ] at hp hlt
    omega
  refine ⟨n, hnΩ, hnmod, by omega, ?_⟩
  have h1 := upper_lt hw hnΩ hTnΩ hZ
  have h2 := upper_le_two_pow_mul hw hy (2 * k + 1)
  rw [hTn] at h1
  omega

/-! ## The claim -/

theorem claim : statement := by
  intro N M H _
  by_contra hcon
  have hw : LexWeak H (fun n => M.eval (bin n)) := fun x hx hTx =>
    not_lt.1 fun h => hcon ⟨x, hx, hTx, h⟩
  have hB : ∀ n, M.eval (bin n) ≤ Finset.univ.sup M.out := fun n =>
    Finset.le_sup (f := M.out) (Finset.mem_univ _)
  have chain : ∀ j : ℕ, ∃ y, InOmega H y ∧ y % 3 = 1 ∧ 4 ≤ y ∧ j ≤ M.eval (bin y) := by
    intro j
    induction j with
    | zero =>
      refine ⟨4 ^ (H + 3), inOmega_four_pow H, ?_, ?_, Nat.zero_le _⟩
      · rw [Nat.pow_mod]
        norm_num
      · calc 4 = 4 ^ 1 := by norm_num
          _ ≤ 4 ^ (H + 3) := Nat.pow_le_pow_right (by norm_num) (by omega)
    | succ j ih =>
      obtain ⟨y, hy, hy3, hy4, hj⟩ := ih
      obtain ⟨n, hn, hn3, hn4, hlt⟩ := block_step hw hy hy3 hy4
      exact ⟨n, hn, hn3, hn4, by omega⟩
  obtain ⟨y, -, -, -, hj⟩ := chain (Finset.univ.sup M.out + 1)
  have := hB y
  omega

end Collatz.L1209
