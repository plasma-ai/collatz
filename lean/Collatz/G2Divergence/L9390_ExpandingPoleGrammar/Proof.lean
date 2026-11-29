/-
Collatz/G2Divergence/L9390_ExpandingPoleGrammar/Proof.lean -- proof of
claim L9390.

Wiki claim: wiki/theory/g2_divergence/L9390_expanding_pole_grammar (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Cylinders: the shifted affine formula `2^h (T^h x + 1) = 3^a (x + 1) + C(w)`
  on a literal word (`lit_affine`), the one-residue cylinder (`lit_inj`,
  `lit_shift`), and the two block cylinders and returns by finite
  computation (`part_one`).
* Infinite concatenations: block-boundary growth `2^19 Z' >= 3^12 Z`, the
  prefix bound within a block, hence both orbits tend to infinity
  (`tendsto_of_lit`, `growth_step`); the junction windows of two consecutive blocks give
  the odd-run bound five and the insertion bound four (`window_aux`, `junction`, `part_two`).
* The fixed payment: the least compatible parameter is a single residue
  class (`lit_inj`), so the displayed `s_0` is the least; the parity
  matches, the source floor, the failure of both next blocks and the
  convergence of both orbits are replayed by kernel computation.
-/
import Collatz.G2Divergence.L9390_ExpandingPoleGrammar.Statement

namespace Collatz.L9390

/-! ## The map and the cylinder lemmas -/

theorem tz_odd {z : ℤ} (h : z % 2 = 1) : 2 * tz z = 3 * z + 1 := by
  unfold tz; split_ifs <;> omega

theorem tz_even {z : ℤ} (h : z % 2 = 0) : 2 * tz z = z := by
  unfold tz; split_ifs; omega

theorem par_true {z : ℤ} : par z = true ↔ z % 2 = 1 := by
  simp [par]

theorem par_false {z : ℤ} : par z = false ↔ z % 2 = 0 := by
  unfold par
  constructor
  · intro h
    have : ¬ z % 2 = 1 := by simpa using h
    omega
  · intro h; simp [h]

theorem Lit_nil (z : ℤ) : Lit z [] := by
  intro i hi; simp at hi

theorem Lit_cons {z : ℤ} {b : Bool} {w : List Bool} :
    Lit z (b :: w) ↔ par z = b ∧ Lit (tz z) w := by
  constructor
  · intro h
    refine ⟨by simpa using h 0 (by simp), fun i hi => ?_⟩
    have := h (i + 1) (by simpa using hi)
    simpa [Function.iterate_succ_apply] using this
  · rintro ⟨h0, h1⟩ i hi
    cases i with
    | zero => simpa using h0
    | succ i =>
      have := h1 i (by simpa using hi)
      simpa [Function.iterate_succ_apply] using this

/-- The number of odd letters of a word. -/
def cnt (w : List Bool) : ℕ := w.count true

/-- The shifted carry of a word, by the front recursion. -/
def cC : List Bool → ℤ
  | [] => 0
  | b :: w => (if b then 0 else 3 ^ cnt w) + 2 * cC w

theorem cC_nonneg : ∀ w : List Bool, 0 ≤ cC w
  | [] => by simp [cC]
  | b :: w => by
    have := cC_nonneg w
    unfold cC; split_ifs <;> positivity

theorem lit_affine : ∀ (w : List Bool) (z : ℤ), Lit z w →
    2 ^ w.length * (tz^[w.length] z + 1) = 3 ^ cnt w * (z + 1) + cC w
  | [], z, _ => by simp [cnt, cC]
  | b :: w, z, h => by
    obtain ⟨h0, h1⟩ := Lit_cons.mp h
    have ih := lit_affine w (tz z) h1
    rw [List.length_cons, Function.iterate_succ_apply]
    cases b
    · have hz : z % 2 = 0 := par_false.mp h0
      have := tz_even hz
      have e : cnt (false :: w) = cnt w := by simp [cnt]
      rw [e]; unfold cC; simp only [Bool.false_eq_true, ite_false]
      rw [pow_succ]
      linear_combination 2 * ih + 3 ^ cnt w * this
    · have hz : z % 2 = 1 := par_true.mp h0
      have := tz_odd hz
      have e : cnt (true :: w) = cnt w + 1 := by simp [cnt]
      rw [e]; unfold cC; simp only [ite_true]
      rw [pow_succ, pow_succ]
      linear_combination 2 * ih + 3 ^ cnt w * this

theorem lit_inj : ∀ (w : List Bool) (z z' : ℤ), Lit z w → Lit z' w →
    (2 : ℤ) ^ w.length ∣ z - z'
  | [], z, z', _, _ => by simp
  | b :: w, z, z', h, h' => by
    obtain ⟨h0, h1⟩ := Lit_cons.mp h
    obtain ⟨h0', h1'⟩ := Lit_cons.mp h'
    obtain ⟨e, he⟩ := lit_inj w (tz z) (tz z') h1 h1'
    rw [List.length_cons, pow_succ]
    cases b
    · have a1 := tz_even (par_false.mp h0)
      have a2 := tz_even (par_false.mp h0')
      exact ⟨e, by linear_combination (-1 : ℤ) * a1 + a2 + 2 * he⟩
    · have a1 := tz_odd (par_true.mp h0)
      have a2 := tz_odd (par_true.mp h0')
      have hd : (2 : ℤ) ^ w.length * 2 ∣ 3 * (z - z') :=
        ⟨e, by linear_combination (-1 : ℤ) * a1 + a2 + 2 * he⟩
      have hc : IsCoprime ((2 : ℤ) ^ w.length * 2) 3 := by
        rw [← pow_succ]
        exact IsCoprime.pow_left (by norm_num)
      exact hc.dvd_of_dvd_mul_left hd

theorem lit_shift : ∀ (w : List Bool) (z z' : ℤ), (2 : ℤ) ^ w.length ∣ z - z' →
    Lit z w → Lit z' w
  | [], z, z', _, _ => Lit_nil _
  | b :: w, z, z', hd, h => by
    obtain ⟨h0, h1⟩ := Lit_cons.mp h
    rw [List.length_cons, pow_succ] at hd
    obtain ⟨e, he⟩ := hd
    have hp : z % 2 = z' % 2 := by
      have : z - z' = 2 * (2 ^ w.length * e) := by rw [he]; ring
      omega
    refine Lit_cons.mpr ⟨?_, lit_shift w (tz z) (tz z') ?_ h1⟩
    · rw [← h0]; unfold par; rw [hp]
    · cases b
      · have hz := par_false.mp h0
        have a1 := tz_even hz
        have a2 := tz_even (show z' % 2 = 0 by omega)
        exact ⟨e, mul_left_cancel₀ (two_ne_zero (α := ℤ)) (by linear_combination a1 - a2 + he)⟩
      · have hz := par_true.mp h0
        have a1 := tz_odd hz
        have a2 := tz_odd (show z' % 2 = 1 by omega)
        exact ⟨3 * e, mul_left_cancel₀ (two_ne_zero (α := ℤ)) (by linear_combination a1 - a2 + 3 * he)⟩

/-! ## Part one: the two cylinders and returns -/

theorem len_blockX_false : (blockX false).length = 19 := by decide +kernel
theorem len_blockX_true : (blockX true).length = 20 := by decide +kernel
theorem len_blockY_false : (blockY false).length = 19 := by decide +kernel
theorem len_blockY_true : (blockY true).length = 20 := by decide +kernel

theorem cnt_X_false : cnt (blockX false) = 12 := by decide +kernel
theorem cnt_X_true : cnt (blockX true) = 13 := by decide +kernel
theorem cnt_Y_false : cnt (blockY false) = 12 := by decide +kernel
theorem cnt_Y_true : cnt (blockY true) = 13 := by decide +kernel

theorem cC_X_false : cC (blockX false) = 5249853 := by decide +kernel
theorem cC_X_true : cC (blockX true) = 10499706 := by decide +kernel
theorem cC_Y_false : cC (blockY false) = 1361073 := by decide +kernel
theorem cC_Y_true : cC (blockY true) = 2722146 := by decide +kernel

theorem lit_res_false : LitPair 384265 (blockX false) (blockY false) := by
  unfold LitPair Lit; decide +kernel

theorem lit_res_true : LitPair 605702 (blockX true) (blockY true) := by
  unfold LitPair Lit; decide +kernel

theorem ret_aux {K c N X : ℤ} (hK : K ≠ 0) (hc : IsCoprime K c) (h : K * X = c * N) :
    K ∣ N ∧ X = c * (N / K) := by
  have h1 : K ∣ c * N := ⟨X, by rw [← h]⟩
  have h2 : K ∣ N := hc.dvd_of_dvd_mul_left h1
  obtain ⟨q, hq⟩ := h2
  refine ⟨⟨q, hq⟩, ?_⟩
  rw [hq, Int.mul_ediv_cancel_left _ hK]
  apply mul_left_cancel₀ hK
  rw [h, hq]; ring

theorem part_one_false (s : ℤ) :
    (LitPair s (blockX false) (blockY false) ↔ s % modulus false = residue false) ∧
    (LitPair s (blockX false) (blockY false) →
      modulus false ∣ retNum false s ∧
      tz^[(blockX false).length] (27 * s - 1) = 27 * ret false s - 1 ∧
      tz^[(blockY false).length] (7 * s - 1) = 7 * ret false s - 1) := by
  have hmod : (2 : ℤ) ^ (blockX false).length = modulus false := by
    rw [len_blockX_false]; simp [modulus]
  have key : LitPair s (blockX false) (blockY false) ↔ s % 524288 = 384265 := by
    constructor
    · rintro ⟨hx, _⟩
      have := lit_inj _ _ _ hx lit_res_false.1
      rw [len_blockX_false] at this
      obtain ⟨q, hq⟩ := this
      omega
    · intro h
      obtain ⟨hx0, hy0⟩ := lit_res_false
      refine ⟨lit_shift _ _ _ ?_ hx0, lit_shift _ _ _ ?_ hy0⟩
      · rw [len_blockX_false]; exact ⟨-(27 * (s / 524288)), by omega⟩
      · rw [len_blockY_false]; exact ⟨-(7 * (s / 524288)), by omega⟩
  refine ⟨by simp only [modulus, residue, Bool.false_eq_true, ite_false]; exact key, fun hl => ?_⟩
  obtain ⟨hx, hy⟩ := hl
  have ax := lit_affine _ _ hx
  have ay := lit_affine _ _ hy
  rw [len_blockX_false, cnt_X_false, cC_X_false] at ax
  rw [len_blockY_false, cnt_Y_false, cC_Y_false] at ay
  rw [len_blockX_false, len_blockY_false]
  generalize tz^[19] (27 * s - 1) = X at ax ⊢
  generalize tz^[19] (7 * s - 1) = Y at ay ⊢
  simp only [modulus, retNum, ret, Bool.false_eq_true, ite_false]
  have hK : (2 : ℤ) ^ 19 ≠ 0 := by norm_num
  have hcx : IsCoprime ((2 : ℤ) ^ 19) 27 := IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])
  have hcy : IsCoprime ((2 : ℤ) ^ 19) 7 := IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])
  have rx := ret_aux (N := 3 ^ 12 * s + 194439) hK hcx (X := X + 1) (by linear_combination ax)
  have ry := ret_aux (N := 3 ^ 12 * s + 194439) hK hcy (X := Y + 1) (by linear_combination ay)
  refine ⟨rx.1, by linarith [rx.2], by linarith [ry.2]⟩

theorem part_one_true (s : ℤ) :
    (LitPair s (blockX true) (blockY true) ↔ s % modulus true = residue true) ∧
    (LitPair s (blockX true) (blockY true) →
      modulus true ∣ retNum true s ∧
      tz^[(blockX true).length] (27 * s - 1) = 27 * ret true s - 1 ∧
      tz^[(blockY true).length] (7 * s - 1) = 7 * ret true s - 1) := by
  have hmod : (2 : ℤ) ^ (blockX true).length = modulus true := by
    rw [len_blockX_true]; simp [modulus]
  have key : LitPair s (blockX true) (blockY true) ↔ s % 1048576 = 605702 := by
    constructor
    · rintro ⟨hx, _⟩
      have := lit_inj _ _ _ hx lit_res_true.1
      rw [len_blockX_true] at this
      obtain ⟨q, hq⟩ := this
      omega
    · intro h
      obtain ⟨hx0, hy0⟩ := lit_res_true
      refine ⟨lit_shift _ _ _ ?_ hx0, lit_shift _ _ _ ?_ hy0⟩
      · rw [len_blockX_true]; exact ⟨-(27 * (s / 1048576)), by omega⟩
      · rw [len_blockY_true]; exact ⟨-(7 * (s / 1048576)), by omega⟩
  refine ⟨by simp only [modulus, residue, ite_true]; exact key, fun hl => ?_⟩
  obtain ⟨hx, hy⟩ := hl
  have ax := lit_affine _ _ hx
  have ay := lit_affine _ _ hy
  rw [len_blockX_true, cnt_X_true, cC_X_true] at ax
  rw [len_blockY_true, cnt_Y_true, cC_Y_true] at ay
  rw [len_blockX_true, len_blockY_true]
  generalize tz^[20] (27 * s - 1) = X at ax ⊢
  generalize tz^[20] (7 * s - 1) = Y at ay ⊢
  simp only [modulus, retNum, ret, ite_true]
  have hK : (2 : ℤ) ^ 20 ≠ 0 := by norm_num
  have hcx : IsCoprime ((2 : ℤ) ^ 20) 27 := IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])
  have hcy : IsCoprime ((2 : ℤ) ^ 20) 7 := IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])
  have rx := ret_aux (N := 3 ^ 13 * s + 388878) hK hcx (X := X + 1) (by linear_combination ax)
  have ry := ret_aux (N := 3 ^ 13 * s + 388878) hK hcy (X := Y + 1) (by linear_combination ay)
  refine ⟨rx.1, by linarith [rx.2], by linarith [ry.2]⟩

theorem part_one : ∀ (r : Bool) (s : ℤ),
    (LitPair s (blockX r) (blockY r) ↔ s % modulus r = residue r) ∧
    (LitPair s (blockX r) (blockY r) →
      modulus r ∣ retNum r s ∧
      tz^[(blockX r).length] (27 * s - 1) = 27 * ret r s - 1 ∧
      tz^[(blockY r).length] (7 * s - 1) = 7 * ret r s - 1)
  | false, s => part_one_false s
  | true, s => part_one_true s

/-! ## Part two: infinite concatenations -/

theorem lenX_bounds (r : Bool) : 19 ≤ (blockX r).length ∧ (blockX r).length ≤ 20 := by
  cases r
  · rw [len_blockX_false]; omega
  · rw [len_blockX_true]; omega

theorem lenY_eq (r : Bool) : (blockY r).length = (blockX r).length := by
  cases r
  · rw [len_blockX_false, len_blockY_false]
  · rw [len_blockX_true, len_blockY_true]

theorem startPos_succ (c : ℕ → Bool) (k : ℕ) :
    startPos c (k + 1) = startPos c k + (blockX (c k)).length := by
  simp [startPos, Finset.sum_range_succ]

theorem startPos_bounds (c : ℕ → Bool) : ∀ k, 19 * k ≤ startPos c k ∧ startPos c k ≤ 20 * k
  | 0 => by simp [startPos]
  | k + 1 => by
    have := startPos_bounds c k
    have := lenX_bounds (c k)
    rw [startPos_succ]; omega

theorem exists_block (c : ℕ → Bool) (t : ℕ) :
    ∃ k, startPos c k ≤ t ∧ t < startPos c (k + 1) := by
  have hex : ∃ k, t < startPos c (k + 1) := ⟨t, by have := (startPos_bounds c (t + 1)).1; omega⟩
  refine ⟨Nat.find hex, ?_, Nat.find_spec hex⟩
  cases hk : Nat.find hex with
  | zero => simp [startPos]
  | succ k =>
    have := Nat.find_min hex (show k < Nat.find hex by omega)
    omega

theorem lit_take {z : ℤ} {w : List Bool} (i : ℕ) (h : Lit z w) : Lit z (w.take i) := by
  intro j hj
  rw [List.length_take] at hj
  have h1 := h j (by omega)
  rw [h1]
  simp [List.getD_eq_getElem?_getD, show j < i by omega]

theorem prefix_bound_X : ∀ r : Bool, ∀ i, i ≤ (blockX r).length →
    2 ^ i ≤ 5 * 3 ^ cnt ((blockX r).take i) := by
  decide +kernel

theorem prefix_bound_Y : ∀ r : Bool, ∀ i, i ≤ (blockY r).length →
    2 ^ i ≤ 5 * 3 ^ cnt ((blockY r).take i) := by
  decide +kernel

/-- The data of a block selector: block lengths and odd counts. -/
structure BlkOK (blk : Bool → List Bool) : Prop where
  lenEq : ∀ r, (blk r).length = (blockX r).length
  cntEq : ∀ r, cnt (blk r) = if r then 13 else 12
  preB : ∀ r i, i ≤ (blk r).length → 2 ^ i ≤ 5 * 3 ^ cnt ((blk r).take i)

theorem blkOK_X : BlkOK blockX where
  lenEq _ := rfl
  cntEq r := by cases r; exacts [cnt_X_false, cnt_X_true]
  preB := prefix_bound_X

theorem blkOK_Y : BlkOK blockY where
  lenEq := lenY_eq
  cntEq r := by cases r; exacts [cnt_Y_false, cnt_Y_true]
  preB := prefix_bound_Y

theorem len_eq_of (blk : Bool → List Bool) (hb : BlkOK blk) (r : Bool) :
    (blk r).length = if r then 20 else 19 := by
  rw [hb.lenEq]; cases r
  · simpa using len_blockX_false
  · simpa using len_blockX_true

theorem growth_step {blk : Bool → List Bool} (hb : BlkOK blk) {z : ℤ} {r : Bool}
    (hz : 0 < z + 1) (h : Lit z (blk r)) :
    531441 * (z + 1) ≤ 524288 * (tz^[(blk r).length] z + 1) := by
  have a := lit_affine _ _ h
  have c := cC_nonneg (blk r)
  rw [hb.cntEq r] at a
  have hl := len_eq_of blk hb r
  cases r
  · simp only [Bool.false_eq_true, ite_false] at hl a
    rw [hl] at a ⊢
    simp only [show (2 : ℤ) ^ 19 = 524288 by norm_num, show (3 : ℤ) ^ 12 = 531441 by norm_num] at a
    omega
  · simp only [ite_true] at hl a
    rw [hl] at a ⊢
    simp only [show (2 : ℤ) ^ 20 = 1048576 by norm_num, show (3 : ℤ) ^ 13 = 1594323 by norm_num] at a
    omega

theorem tendsto_of_lit {blk : Bool → List Bool} (hb : BlkOK blk) (c : ℕ → Bool) {z : ℤ}
    (hz : 0 < z + 1) (h : ∀ k, Lit (tz^[startPos c k] z) (blk (c k))) :
    Filter.Tendsto (fun t => tz^[t] z) Filter.atTop Filter.atTop := by
  -- boundary values
  have hstep : ∀ k, tz^[startPos c (k + 1)] z = tz^[(blk (c k)).length] (tz^[startPos c k] z) := by
    intro k
    rw [startPos_succ, ← hb.lenEq, add_comm, Function.iterate_add_apply]
  have hZ : ∀ k : ℕ, (k : ℤ) + 1 ≤ tz^[startPos c k] z + 1 := by
    intro k
    induction k with
    | zero => simpa [startPos] using hz
    | succ k ih =>
      have g := growth_step hb (r := c k) (by omega) (h k)
      rw [← hstep k] at g
      push_cast
      omega
  rw [Filter.tendsto_atTop_atTop]
  intro B
  refine ⟨100 * (B.toNat + 2), fun t ht => ?_⟩
  obtain ⟨k, hk1, hk2⟩ := exists_block c t
  have hb20 := (startPos_bounds c (k + 1)).2
  have hlen : t - startPos c k ≤ (blk (c k)).length := by
    have := lenX_bounds (c k)
    rw [hb.lenEq]; rw [startPos_succ] at hk2; omega
  have lt := lit_take (t - startPos c k) (h k)
  have aff := lit_affine _ _ lt
  have cc := cC_nonneg ((blk (c k)).take (t - startPos c k))
  have pre := hb.preB (c k) (t - startPos c k) hlen
  have hz2 := hZ k
  have e : tz^[t] z = tz^[t - startPos c k] (tz^[startPos c k] z) := by
    rw [← Function.iterate_add_apply, Nat.sub_add_cancel hk1]
  rw [e]
  rw [List.length_take, min_eq_left hlen] at aff
  generalize tz^[t - startPos c k] (tz^[startPos c k] z) = y at aff ⊢
  generalize tz^[startPos c k] z = x at aff hz2
  have pre' : (2 : ℤ) ^ (t - startPos c k) ≤ 5 * 3 ^ cnt ((blk (c k)).take (t - startPos c k)) := by
    exact_mod_cast pre
  generalize cnt ((blk (c k)).take (t - startPos c k)) = a at aff pre'
  have hxpos : 0 < x + 1 := by omega
  have h3 : 0 < (3 : ℤ) ^ a := by positivity
  have h2 : 0 < (2 : ℤ) ^ (t - startPos c k) := by positivity
  have hy : 0 < y + 1 := by
    by_contra hcon
    have h4 : y + 1 ≤ 0 := not_lt.mp hcon
    have : (2 : ℤ) ^ (t - startPos c k) * (y + 1) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos h2.le h4
    have : 0 < 3 ^ a * (x + 1) := mul_pos h3 hxpos
    linarith
  have hmul : (2 : ℤ) ^ (t - startPos c k) * (y + 1) ≤ 5 * 3 ^ a * (y + 1) :=
    mul_le_mul_of_nonneg_right pre' hy.le
  have key : x + 1 ≤ 5 * (y + 1) := by
    have : (3 : ℤ) ^ a * (x + 1) ≤ 3 ^ a * (5 * (y + 1)) := by linarith
    exact le_of_mul_le_mul_left this h3
  have hk : 5 * (B.toNat + 2) ≤ k := by
    have := startPos_bounds c (k + 1)
    omega
  have hB : B ≤ (B.toNat : ℤ) := Int.self_le_toNat B
  have : ((5 * (B.toNat + 2) : ℕ) : ℤ) ≤ (k : ℤ) := by exact_mod_cast hk
  push_cast at this
  omega

theorem par_in_block {blk : Bool → List Bool} (hb : BlkOK blk) (c : ℕ → Bool) {z : ℤ}
    (h : ∀ k, Lit (tz^[startPos c k] z) (blk (c k))) (k q : ℕ) (hq : q < (blockX (c k)).length) :
    par (tz^[startPos c k + q] z) = (blk (c k)).getD q false := by
  rw [add_comm, Function.iterate_add_apply]
  exact h k q (by rw [hb.lenEq]; exact hq)

theorem window_aux {blk : Bool → List Bool} (hb : BlkOK blk) (c : ℕ → Bool) {z : ℤ}
    (h : ∀ k, Lit (tz^[startPos c k] z) (blk (c k))) (k j i : ℕ)
    (hj : j < (blockX (c k)).length) (hi : i < 6) :
    par (tz^[startPos c k + j + i] z) = ((blk (c k)) ++ (blk (c (k + 1)))).getD (j + i) false := by
  have l1 := hb.lenEq (c k)
  have l2 := lenX_bounds (c (k + 1))
  have l3 := hb.lenEq (c (k + 1))
  have l4 := lenX_bounds (c k)
  by_cases hji : j + i < (blockX (c k)).length
  · rw [add_assoc, par_in_block hb c h k (j + i) hji, List.getD_append _ _ _ _ (by omega)]
  · have : startPos c k + j + i = startPos c (k + 1) + (j + i - (blockX (c k)).length) := by
      rw [startPos_succ]; omega
    rw [this, par_in_block hb c h (k + 1) _ (by omega), List.getD_append_right _ _ _ _ (by omega), l1]

theorem junction : ∀ r r' : Bool, ∀ j, j < (blockX r).length →
    (¬ ∀ i, i < 6 → (blockX r ++ blockX r').getD (j + i) false = true) ∧
    (¬ ∀ i, i < 6 → (blockY r ++ blockY r').getD (j + i) false = true) ∧
    ((blockX r ++ blockX r').getD j false = false →
      (blockY r ++ blockY r').getD j false = true →
      ¬ ∀ i, i < 5 → (blockY r ++ blockY r').getD (j + i) false = true) := by
  decide +kernel

theorem part_two : ∀ (c : ℕ → Bool) (s : ℤ), 0 < s → InfLit c s →
    Filter.Tendsto (fun t => tz^[t] (27 * s - 1)) Filter.atTop Filter.atTop ∧
    Filter.Tendsto (fun t => tz^[t] (7 * s - 1)) Filter.atTop Filter.atTop ∧
    (∀ t, ¬ ∀ i, i < 6 → par (tz^[t + i] (27 * s - 1)) = true) ∧
    (∀ t, ¬ ∀ i, i < 6 → par (tz^[t + i] (7 * s - 1)) = true) ∧
    (∀ t, par (tz^[t] (27 * s - 1)) = false → par (tz^[t] (7 * s - 1)) = true →
      ¬ ∀ i, i < 5 → par (tz^[t + i] (7 * s - 1)) = true) := by
  intro c s hs h
  have hx : ∀ k, Lit (tz^[startPos c k] (27 * s - 1)) (blockX (c k)) := fun k => (h k).1
  have hy : ∀ k, Lit (tz^[startPos c k] (7 * s - 1)) (blockY (c k)) := fun k => (h k).2
  -- the window of block `k` and its successor around the clock `t`
  have win : ∀ t, ∃ k j, j < (blockX (c k)).length ∧ t = startPos c k + j := by
    intro t
    obtain ⟨k, hk1, hk2⟩ := exists_block c t
    exact ⟨k, t - startPos c k, by rw [startPos_succ] at hk2; omega, by omega⟩
  refine ⟨tendsto_of_lit blkOK_X c (by omega) hx, tendsto_of_lit blkOK_Y c (by omega) hy,
    ?_, ?_, ?_⟩
  · intro t ht
    obtain ⟨k, j, hj, rfl⟩ := win t
    apply (junction (c k) (c (k + 1)) j hj).1
    intro i hi
    rw [← window_aux blkOK_X c hx k j i hj hi]
    exact ht i hi
  · intro t ht
    obtain ⟨k, j, hj, rfl⟩ := win t
    apply (junction (c k) (c (k + 1)) j hj).2.1
    intro i hi
    rw [← window_aux blkOK_Y c hy k j i hj hi]
    exact ht i hi
  · intro t h0 h1 ht
    obtain ⟨k, j, hj, rfl⟩ := win t
    have e0 := window_aux blkOK_X c hx k j 0 hj (by omega)
    have e1 := window_aux blkOK_Y c hy k j 0 hj (by omega)
    simp only [add_zero] at e0 e1
    apply (junction (c k) (c (k + 1)) j hj).2.2
    · rw [← e0]; exact h0
    · rw [← e1]; exact h1
    · intro i hi
      rw [← window_aux blkOK_Y c hy k j i hj (by omega)]
      exact ht i hi

/-! ## Part three: the fixed positive payment -/

/-- The displayed least initial parameter `s_0`. -/
def s0 : ℤ :=
  733196304020426254468345594240645858250229212726893422792934768992564723862542123773269444425240555372038

theorem len18 : (wordX (wordW.take 18)).length = 350 := by decide +kernel
theorem len19 : (wordX wordW).length = 369 := by decide +kernel

theorem compat18 : Compat (wordW.take 18) s0 := by
  unfold Compat LitPair Lit; decide +kernel

theorem compat19 : Compat wordW s0 := by
  unfold Compat LitPair Lit; decide +kernel

theorem compat_dvd (cs : List Bool) {s t : ℤ} (hs : Compat cs s) (ht : Compat cs t) :
    (2 : ℤ) ^ (wordX cs).length ∣ s - t := by
  have h := lit_inj _ _ _ hs.1 ht.1
  have hc : IsCoprime ((2 : ℤ) ^ (wordX cs).length) 27 :=
    IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])
  have h' : (2 : ℤ) ^ (wordX cs).length ∣ 27 * (s - t) := by
    have e : 27 * s - 1 - (27 * t - 1) = 27 * (s - t) := by ring
    rwa [e] at h
  exact hc.dvd_of_dvd_mul_left h'

theorem s0_lt : s0 < 2 ^ 349 := by unfold s0; decide +kernel

theorem isLeast_of (cs : List Bool) (hlen : (wordX cs).length ≥ 349) (h : Compat cs s0) :
    IsLeast {s : ℤ | 0 ≤ s ∧ Compat cs s} s0 := by
  refine ⟨⟨by unfold s0; decide +kernel, h⟩, ?_⟩
  rintro s ⟨hs0, hs⟩
  by_contra hlt
  have hlt' : s < s0 := not_le.mp hlt
  obtain ⟨q, hq⟩ := compat_dvd cs h hs
  have h2 : (2 : ℤ) ^ 349 ≤ 2 ^ (wordX cs).length := pow_le_pow_right₀ (by norm_num) hlen
  have hpos : 0 < (2 : ℤ) ^ (wordX cs).length := by positivity
  have hq0 : 0 < q := by
    by_contra hq1
    have : (2 : ℤ) ^ (wordX cs).length * q ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hpos.le (not_lt.mp hq1)
    omega
  have : (2 : ℤ) ^ (wordX cs).length ≤ (2 : ℤ) ^ (wordX cs).length * q :=
    le_mul_of_one_le_right hpos.le (by omega)
  have := s0_lt
  omega

theorem size_s0 : Nat.size s0.toNat = 349 := by
  apply le_antisymm
  · rw [Nat.size_le]; unfold s0; decide +kernel
  · have : 348 < Nat.size s0.toNat := Nat.lt_size.2 (by unfold s0; decide +kernel)
    omega

theorem compare_read : ∀ t, t < 369 →
    par (tz^[t + 3] (8 * s0 - 1)) = (wordX wordW).getD t false ∧
    par (tz^[t] (7 * s0 - 1)) = (wordY wordW).getD t false := by
  unfold s0; decide +kernel

theorem source_above : ∀ j, 1 ≤ j → j ≤ 372 → 8 * s0 - 1 < tz^[j] (8 * s0 - 1) := by
  intro j h1 h2
  have : ∀ j, j < 373 → 1 ≤ j → 8 * s0 - 1 < tz^[j] (8 * s0 - 1) := by
    unfold s0; decide +kernel
  exact this j (by omega) h1

theorem guard_fails : ∀ r : Bool, ¬ Compat (wordW ++ [r]) s0 := by
  intro r; unfold Compat LitPair Lit; revert r; unfold s0; decide +kernel

theorem iter_trans {a b : ℕ} {x u y : ℤ} (h1 : tz^[a] x = u) (h2 : tz^[b] u = y) :
    tz^[b + a] x = y := by
  rw [Function.iterate_add_apply, h1, h2]

theorem converge_n : ∃ t, tz^[t] (8 * s0 - 1) = 1 := by
  have h0 : tz^[300] (8 * s0 - 1) = (349714561340500875901514096800181917818304540231539978177002161276069993992410565124751215861196927927898998 : ℤ) := by unfold s0; decide +kernel
  have h1 : tz^[300] (349714561340500875901514096800181917818304540231539978177002161276069993992410565124751215861196927927898998 : ℤ) = (3750729736931558745979604817361917375532236236971715419102724848519159071656086755778357695986 : ℤ) := by decide +kernel
  have h2 : tz^[300] (3750729736931558745979604817361917375532236236971715419102724848519159071656086755778357695986 : ℤ) = (8410469913606460652440444553054002870497776329380727277502096987112803707 : ℤ) := by decide +kernel
  have h3 : tz^[300] (8410469913606460652440444553054002870497776329380727277502096987112803707 : ℤ) = (6286421499188760613085371873739390440516581461396137 : ℤ) := by decide +kernel
  have h4 : tz^[300] (6286421499188760613085371873739390440516581461396137 : ℤ) = (1566265843700705348732020611325 : ℤ) := by decide +kernel
  have h5 : tz^[300] (1566265843700705348732020611325 : ℤ) = (3512125030 : ℤ) := by decide +kernel
  have h6 : tz^[181] (3512125030 : ℤ) = (1 : ℤ) := by decide +kernel
  have c0 := h0
  have c1 := iter_trans c0 h1
  have c2 := iter_trans c1 h2
  have c3 := iter_trans c2 h3
  have c4 := iter_trans c3 h4
  have c5 := iter_trans c4 h5
  have c6 := iter_trans c5 h6
  exact ⟨_, c6⟩

theorem converge_m : ∃ t, tz^[t] (7 * s0 - 1) = 1 := by
  have h0 : tz^[300] (7 * s0 - 1) = (306000241172938266413824834700159178091016472702597480904876891116561244743359244484157313878547311936911625 : ℤ) := by unfold s0; decide +kernel
  have h1 : tz^[300] (306000241172938266413824834700159178091016472702597480904876891116561244743359244484157313878547311936911625 : ℤ) = (29536996678336025124589387936725099332316360366152258925433958182088377689291683201754566855873 : ℤ) := by decide +kernel
  have h2 : tz^[300] (29536996678336025124589387936725099332316360366152258925433958182088377689291683201754566855873 : ℤ) = (22077483523216959212656166951766757535056662864624409103443004591171109731 : ℤ) := by decide +kernel
  have h3 : tz^[300] (22077483523216959212656166951766757535056662864624409103443004591171109731 : ℤ) = (26309289257609196265707287022371491236401258976353331250585 : ℤ) := by decide +kernel
  have h4 : tz^[300] (26309289257609196265707287022371491236401258976353331250585 : ℤ) = (387064769212111029668249287045257655398629 : ℤ) := by decide +kernel
  have h5 : tz^[300] (387064769212111029668249287045257655398629 : ℤ) = (2603810584394732760187 : ℤ) := by decide +kernel
  have h6 : tz^[300] (2603810584394732760187 : ℤ) = (83778523 : ℤ) := by decide +kernel
  have h7 : tz^[139] (83778523 : ℤ) = (1 : ℤ) := by decide +kernel
  have c0 := h0
  have c1 := iter_trans c0 h1
  have c2 := iter_trans c1 h2
  have c3 := iter_trans c2 h3
  have c4 := iter_trans c3 h4
  have c5 := iter_trans c4 h5
  have c6 := iter_trans c5 h6
  have c7 := iter_trans c6 h7
  exact ⟨_, c7⟩

theorem claim : statement :=
  ⟨part_one, part_two,
    s0, isLeast_of _ (by rw [len18]; omega) compat18, isLeast_of _ (by rw [len19]; omega) compat19,
    len18, len19, by unfold s0; decide +kernel, size_s0, compare_read, source_above, guard_fails,
    converge_n, converge_m⟩

end Collatz.L9390
