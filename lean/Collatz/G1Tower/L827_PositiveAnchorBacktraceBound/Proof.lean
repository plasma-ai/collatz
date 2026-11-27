/-
Collatz/G1Tower/L827_PositiveAnchorBacktraceBound/Proof.lean -- proof of
claim L827.

Wiki claim: wiki/theory/g1_tower/L827_positive_anchor_backtrace_bound (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Carry calculus: the literal carry recursion has the front form
  `C_(b::q) = 3^(a(q)) b + 2 C_q` (`carrySeq_cons`, `carry_cons`, with
  `count_take_succ`), and every carry is nonnegative (`carry_nonneg`).
* Integral endpoints: `(z : ℚ) = B_p(y)` is the integer identity
  `3^a z + C_p = 2^h y` (`eq_backtrace_iff`).
* Integer endpoints force actual branch guards: reducing the identity
  modulo two forces the first letter to be the parity of `z`, and the
  identity descends to the remaining word at `T(z)`
  (`step_identity`); induction gives the actual parity prefix and
  `T^h(z) = y` (`forced_prefix`).
* Positivity: `T` preserves the nonpositive integers
  (`shortcutT_nonpos`, `iterate_nonpos`), so a positive endpoint forces
  a positive start (`pos_of_identity`).
* Transfer to the positive anchor: with `n = 3^a m`, the integer
  `r = z - 2^h alpha m` satisfies the identity at `beta`, so `r ≥ 1`,
  `2^h beta ≥ 3^a` by the nonnegative carry, and
  `beta (z-1) ≥ alpha n` (`anchor_main`).
* `claim` composes the main part with the `alpha ≥ beta` consequence
  (`high_partner`), the bounded-one-count corollary through
  `3^a ∣ 3^A ∣ n`, and the partner `2n+1`.
-/
import Collatz.G1Tower.L827_PositiveAnchorBacktraceBound.Statement
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace Collatz.L827

/-! Carry calculus -/

theorem count_cons_true (b : Bool) (q : List Bool) :
    (b :: q).count true = b.toNat + q.count true := by
  cases b <;> simp [Nat.add_comm]

theorem count_take_succ (q : List Bool) (i : ℕ) :
    (q.take (i + 1)).count true = (q.take i).count true + (q.getD i false).toNat := by
  induction q generalizing i with
  | nil => simp
  | cons c q ih =>
    cases i with
    | zero => cases c <;> simp
    | succ j =>
      rw [List.take_succ_cons, List.take_succ_cons, count_cons_true, count_cons_true,
        List.getD_cons_succ, ih j]
      omega

theorem carrySeq_cons (b : Bool) (q : List Bool) (i : ℕ) :
    carrySeq (b :: q) (i + 1) =
      3 ^ (q.take i).count true * b.toNat + 2 * carrySeq q i := by
  induction i with
  | zero => simp [carrySeq]
  | succ i ih =>
    rw [carrySeq, ih, List.getD_cons_succ, count_take_succ, carrySeq, pow_add]
    ring

theorem carry_cons (b : Bool) (q : List Bool) :
    carry (b :: q) = 3 ^ q.count true * b.toNat + 2 * carry q := by
  rw [carry, List.length_cons, carrySeq_cons, List.take_length, carry]

theorem carry_nil : carry [] = 0 := rfl

theorem carrySeq_nonneg (p : List Bool) (i : ℕ) : 0 ≤ carrySeq p i := by
  induction i with
  | zero => simp [carrySeq]
  | succ i ih => rw [carrySeq]; positivity

theorem carry_nonneg (p : List Bool) : 0 ≤ carry p :=
  carrySeq_nonneg p p.length

/-! Integral endpoints -/

theorem eq_backtrace_iff (p : List Bool) (z y : ℤ) :
    (z : ℚ) = backtrace p y ↔
      3 ^ p.count true * z + carry p = 2 ^ p.length * y := by
  unfold backtrace
  rw [eq_div_iff (pow_ne_zero _ (by norm_num))]
  constructor
  · intro h
    have h' : ((3 ^ p.count true * z + carry p : ℤ) : ℚ) = ((2 ^ p.length * y : ℤ) : ℚ) := by
      push_cast
      linarith
    exact_mod_cast h'
  · intro h
    have h' := congrArg (Int.cast (R := ℚ)) h
    push_cast at h'
    linarith

/-! Integer endpoints force actual branch guards -/

theorem odd_three_pow (k : ℕ) : ∃ m : ℤ, (3 : ℤ) ^ k = 2 * m + 1 := by
  obtain ⟨m, hm⟩ := (Odd.pow (n := k) (by decide : Odd (3 : ℤ)))
  exact ⟨m, hm⟩

/-- One step of the forcing: the identity for `b :: q` at `z` forces
`b` to be the parity of `z` and descends to `q` at `T(z)`. -/
theorem step_identity (b : Bool) (q : List Bool) (z y : ℤ)
    (h : 3 ^ (b :: q).count true * z + carry (b :: q) = 2 ^ (b :: q).length * y) :
    (z % 2 = 1 ↔ b = true) ∧
      3 ^ q.count true * shortcutT z + carry q = 2 ^ q.length * y := by
  rw [count_cons_true, carry_cons, List.length_cons, pow_add, pow_succ] at h
  obtain ⟨m, hm⟩ := odd_three_pow (q.count true)
  rcases Int.emod_two_eq_zero_or_one z with hz | hz
  · obtain ⟨k, rfl⟩ : ∃ k, z = 2 * k := ⟨z / 2, by omega⟩
    have hT : shortcutT (2 * k) = k := by unfold shortcutT; split_ifs; omega
    cases b with
    | true =>
      exfalso
      simp only [Bool.toNat_true, pow_one, Nat.cast_one] at h
      rw [hm] at h
      have h2 : 2 * (6 * m * k + m + 3 * k + carry q) + 1 = 2 * (2 ^ q.length * y) := by
        linear_combination h
      generalize 6 * m * k + m + 3 * k + carry q = t at h2
      generalize (2 : ℤ) ^ q.length * y = s at h2
      omega
    | false =>
      simp only [Bool.toNat_false, pow_zero, one_mul, Nat.cast_zero, mul_zero, zero_add] at h
      refine ⟨by simp, ?_⟩
      rw [hT]
      have h2 : 2 * (3 ^ q.count true * k + carry q) = 2 * (2 ^ q.length * y) := by
        linear_combination h
      exact mul_left_cancel₀ two_ne_zero h2
  · obtain ⟨k, rfl⟩ : ∃ k, z = 2 * k + 1 := ⟨z / 2, by omega⟩
    have hT : shortcutT (2 * k + 1) = 3 * k + 2 := by unfold shortcutT; split_ifs <;> omega
    cases b with
    | true =>
      simp only [Bool.toNat_true, pow_one, Nat.cast_one] at h
      refine ⟨by simp, ?_⟩
      rw [hT]
      have h2 : 2 * (3 ^ q.count true * (3 * k + 2) + carry q) = 2 * (2 ^ q.length * y) := by
        linear_combination h
      exact mul_left_cancel₀ two_ne_zero h2
    | false =>
      exfalso
      simp only [Bool.toNat_false, pow_zero, one_mul, Nat.cast_zero, mul_zero,
        zero_add] at h
      rw [hm] at h
      have h2 : 2 * (2 * m * k + m + k + carry q) + 1 = 2 * (2 ^ q.length * y) := by
        linear_combination h
      generalize 2 * m * k + m + k + carry q = t at h2
      generalize (2 : ℤ) ^ q.length * y = s at h2
      omega

/-- Integer endpoints force actual branch guards: the identity
`3^a z + C_p = 2^h y` makes `p` the actual parity prefix of `z` and
`T^h(z) = y`. -/
theorem forced_prefix (q : List Bool) (z y : ℤ)
    (h : 3 ^ q.count true * z + carry q = 2 ^ q.length * y) :
    (∀ i (hi : i < q.length), (shortcutT^[i] z % 2 = 1 ↔ q[i] = true)) ∧
      shortcutT^[q.length] z = y := by
  induction q generalizing z with
  | nil =>
    simp only [List.count_nil, pow_zero, one_mul, carry_nil, add_zero, List.length_nil] at h
    exact ⟨fun i hi => absurd hi (Nat.not_lt_zero i), h⟩
  | cons b q ih =>
    obtain ⟨hb, hq⟩ := step_identity b q z y h
    obtain ⟨hpre, hend⟩ := ih (shortcutT z) hq
    refine ⟨fun i hi => ?_, ?_⟩
    · cases i with
      | zero => simpa using hb
      | succ j =>
        rw [Function.iterate_succ_apply, List.getElem_cons_succ]
        exact hpre j (by simpa using hi)
    · rw [List.length_cons, Function.iterate_succ_apply]
      exact hend

/-! Positivity -/

theorem shortcutT_nonpos {x : ℤ} (hx : x ≤ 0) : shortcutT x ≤ 0 := by
  unfold shortcutT
  split_ifs <;> omega

theorem iterate_nonpos (k : ℕ) {x : ℤ} (hx : x ≤ 0) : shortcutT^[k] x ≤ 0 := by
  induction k with
  | zero => exact hx
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    exact shortcutT_nonpos ih

theorem pos_of_identity (q : List Bool) (z y : ℤ)
    (h : 3 ^ q.count true * z + carry q = 2 ^ q.length * y) (hy : 0 < y) : 0 < z := by
  by_contra hz
  have hend := (forced_prefix q z y h).2
  have := iterate_nonpos q.length (not_lt.mp hz)
  omega

/-! Transfer to the positive anchor -/

theorem anchor_main : anchorBound := by
  intro p n α β hn hα hβ hdvd z hz
  obtain ⟨m, rfl⟩ := hdvd
  have hz' := (eq_backtrace_iff p z _).mp hz
  set Q : ℤ := 3 ^ p.count true
  set H : ℤ := 2 ^ p.length
  have hQpos : 0 < Q := by positivity
  have hHpos : 0 < H := by positivity
  have hm : 0 < m := pos_of_mul_pos_right hn hQpos.le
  have hr : Q * (z - H * α * m) + carry p = H * β := by linear_combination hz'
  have hrpos : 0 < z - H * α * m := pos_of_identity p _ β hr hβ
  have hC := carry_nonneg p
  have h2 : Q ≤ H * β := by nlinarith
  have hαm : 0 < α * m := mul_pos hα hm
  refine ⟨⟨z - H * α * m, (eq_backtrace_iff p _ β).mpr hr, hrpos⟩,
    pos_of_identity p z _ hz' (by positivity), (forced_prefix p z _ hz').1,
    (forced_prefix p z _ hz').2, ?_⟩
  nlinarith [mul_le_mul_of_nonneg_right h2 hαm.le, mul_nonneg hβ.le (by omega : (0 : ℤ) ≤ z - H * α * m - 1)]

theorem high_partner : highPartner := by
  intro p n α β hn hα hβ hdvd z hz hβα
  have h := (anchor_main p n α β hn hα hβ hdvd z hz).2.2.2.2
  have h1 : β * n ≤ β * (z - 1) := le_trans (mul_le_mul_of_nonneg_right hβα hn.le) h
  have h2 := le_of_mul_le_mul_left h1 hβ
  omega

theorem claim : statement := by
  refine ⟨anchor_main, high_partner, ?_, ?_⟩
  · intro A n hn hA p hp α β hβ hβα z hz
    have hdvd : (3 : ℤ) ^ p.count true ∣ n := dvd_trans (pow_dvd_pow 3 hp) hA
    have := high_partner p n α β hn (by omega) (by omega) hdvd z hz hβα
    omega
  · intro p n hn hdvd z hz
    have h := (anchor_main p n 2 1 hn (by norm_num) (by norm_num) hdvd z hz).2.2.2.2
    omega

end Collatz.L827
