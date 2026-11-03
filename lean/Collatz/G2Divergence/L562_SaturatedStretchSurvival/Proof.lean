/-
Collatz/G2Divergence/L562_SaturatedStretchSurvival/Proof.lean -- proof of
claim L562.

Wiki claim: wiki/theory/g2_divergence/L562_saturated_stretch_survival (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The odd part and the Syracuse map: `3x+1 = 2^k * w` with `w` odd gives
  `S x = w` and `v_2(3x+1) = k` (`syracuse_eq`,
  `padicValNat_syracuse_eq`).
* Block coordinates replace the digit-by-digit seam of the prose proof:
  `val R a` is the odd number whose blocks of ones, from the least
  significant end, are `R` below the top block `a`, so that
  `val (b :: R) a = (2^b - 1) + 2^(b+1) * val R a`; `digits_val` computes
  its digit word `lsb R a`, and the statement's word shapes `blockWord`
  and `satWord` (`blockWord_reverse`, `word_eq_blockWord_iff`,
  `word_eq_satWord_iff`) are these words reversed. `blockWord_inj` is the
  uniqueness half of the decomposition; `exists_lsb_of_odd` is its
  existence half (a 00-free odd word peels block by block).
* The two image branches: `3x+1 = 4^m (3 * 2^a - 2)` on `1^a (01)^m`
  (`val_replicate_one`) gives `2^(2m+1) (3 * 2^(a-1) - 1)` for `a >= 2`
  (`branch_ge_two`, with the word `10 1^(a-1)` of the image by
  `word_three_two_pow`) and `2^(2m+2)` for `a = 1` (`branch_one`).
* The survival dichotomy (`survival_val`) by induction on the lower blocks:
  a lowest block of length one divides `3x+1` by `4` and leaves `S`
  unchanged (`syracuse_val_one_cons`); a lowest block of length at least
  two above a further block makes `v_2(3x+1) = 1` and leaves the zeros
  `0^(v+1)`, `v >= 1`, in the digits of `S x`, a `00`.
* Re-entry (`claim_reentry`) reads the image words through the
  uniqueness `blockWord_inj`; the consecutive bound (`claim_consecutiveBound`)
  follows from it and `S 5 = 1`.
* The tightness, boundary and fence facts are kernel evaluations; the
  decidable `satBool` (`saturated_iff_satBool`, for `x < 2^n`) decides
  saturation along the `1819`-stretch (`claim_stretchFence1819`).
-/
import Collatz.G2Divergence.L562_SaturatedStretchSurvival.Statement

namespace Collatz.L562

/-! The odd part and the Syracuse map -/

theorem odd_oddPart {n : ℕ} (hn : n ≠ 0) : Odd (oddPart n) := by
  rw [Nat.odd_iff]
  by_contra h
  have h2 : 2 ∣ oddPart n := by omega
  obtain ⟨c, hc⟩ := h2
  have hmul := two_pow_padicValNat_mul_oddPart n
  have hdvd : 2 ^ (padicValNat 2 n + 1) ∣ n := by
    refine ⟨c, ?_⟩
    generalize padicValNat 2 n = v at hmul ⊢
    rw [hc] at hmul
    rw [← hmul, pow_succ]; ring
  exact pow_succ_padicValNat_not_dvd hn hdvd

theorem odd_syracuse (x : ℕ) : Odd (syracuse x) := odd_oddPart (by omega)

theorem syracuse_eq {x k w : ℕ} (hw : Odd w) (h : 3 * x + 1 = 2 ^ k * w) :
    syracuse x = w := by
  rw [syracuse, h, oddPart_two_pow_mul hw]

theorem padicValNat_syracuse_eq {x k w : ℕ} (hw : Odd w) (h : 3 * x + 1 = 2 ^ k * w) :
    padicValNat 2 (3 * x + 1) = k := by
  have hw0 : w ≠ 0 := by rcases hw with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ w := by have := Nat.odd_iff.mp hw; omega
  rw [h, padicValNat.mul (pow_ne_zero _ (by norm_num)) hw0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, add_zero]

/-! Block values and their digit words -/

/-- The value of the odd number whose blocks of ones, from the least
significant end, are `R` followed by the top block `a`; consecutive blocks
are separated by a single zero. -/
def val : List ℕ → ℕ → ℕ
  | [], a => 2 ^ a - 1
  | b :: R, a => (2 ^ b - 1) + 2 ^ (b + 1) * val R a

/-- The digits, least significant first, of the number with blocks `R` and
top block `a`. -/
def lsb : List ℕ → ℕ → List ℕ
  | [], a => List.replicate a 1
  | b :: R, a => List.replicate b 1 ++ 0 :: lsb R a

theorem digits_two_pow_sub_one (n : ℕ) :
    Nat.digits 2 (2 ^ n - 1) = List.replicate n 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h1 : 1 ≤ 2 ^ n := Nat.one_le_two_pow
    have h2 : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
    rw [Nat.digits_def' (by norm_num) (by omega), List.replicate_succ]
    have h3 : (2 ^ (n + 1) - 1) % 2 = 1 := by omega
    have h4 : (2 ^ (n + 1) - 1) / 2 = 2 ^ n - 1 := by omega
    rw [h3, h4, ih]

theorem val_pos {R : List ℕ} {a : ℕ} (ha : 1 ≤ a) : 0 < val R a := by
  induction R with
  | nil =>
    have : 2 ≤ 2 ^ a := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ a := Nat.pow_le_pow_right (by norm_num) ha
    simp only [val]; omega
  | cons b R ih =>
    simp only [val]
    exact Nat.add_pos_right _ (Nat.mul_pos (by positivity) ih)

theorem digits_val {R : List ℕ} {a : ℕ} (ha : 1 ≤ a) (hR : ∀ b ∈ R, 1 ≤ b) :
    Nat.digits 2 (val R a) = lsb R a := by
  induction R with
  | nil => simp [val, lsb, digits_two_pow_sub_one]
  | cons b R ih =>
    have ih' := ih (fun c hc => hR c (List.mem_cons_of_mem _ hc))
    have hv := val_pos (R := R) ha
    have key := Nat.digits_append_zeroes_append_digits (b := 2) (k := 1)
      (n := 2 ^ b - 1) (by norm_num) hv
    rw [digits_two_pow_sub_one, List.length_replicate] at key
    simp only [val, lsb]
    rw [← ih', ← key]; simp

theorem odd_val {R : List ℕ} {a : ℕ} (ha : 1 ≤ a) (hR : ∀ b ∈ R, 1 ≤ b) :
    Odd (val R a) := by
  induction R with
  | nil =>
    have h2 : 2 ^ a = 2 * 2 ^ (a - 1) := by
      rw [← pow_succ']; congr 1; omega
    have : 1 ≤ 2 ^ (a - 1) := Nat.one_le_two_pow
    simp only [val]; rw [Nat.odd_iff]; omega
  | cons b R ih =>
    have hb := hR b (by simp)
    have h2 : 2 ^ b = 2 * 2 ^ (b - 1) := by
      rw [← pow_succ']; congr 1; omega
    have h3 : 2 ^ (b + 1) * val R a = 2 * (2 ^ b * val R a) := by ring
    have : 1 ≤ 2 ^ (b - 1) := Nat.one_le_two_pow
    simp only [val]; rw [Nat.odd_iff]; omega

/-! The statement's word shapes in block coordinates -/

theorem lsb_append_singleton (R : List ℕ) (k a : ℕ) :
    lsb (R ++ [k]) a = lsb R k ++ 0 :: List.replicate a 1 := by
  induction R with
  | nil => simp [lsb]
  | cons b R ih => simp [lsb, ih]

theorem blockWord_cons (a₀ k : ℕ) (lower : List ℕ) :
    blockWord a₀ (k :: lower) = List.replicate a₀ 1 ++ 0 :: blockWord k lower := by
  simp [blockWord]

theorem blockWord_reverse (lower : List ℕ) (a₀ : ℕ) :
    (blockWord a₀ lower).reverse = lsb lower.reverse a₀ := by
  induction lower generalizing a₀ with
  | nil => simp [blockWord, lsb]
  | cons k l ih =>
    rw [blockWord_cons, List.reverse_append, List.reverse_cons, ih, List.reverse_cons,
      lsb_append_singleton]
    simp

theorem satWord_eq_blockWord (a m : ℕ) :
    satWord a m = blockWord a (List.replicate m 1) := by
  simp [satWord, blockWord, List.map_replicate]

theorem word_val {R : List ℕ} {a : ℕ} (ha : 1 ≤ a) (hR : ∀ b ∈ R, 1 ≤ b) :
    word (val R a) = (lsb R a).reverse := by
  simp [word, digits_val ha hR]

theorem word_eq_blockWord_iff {x a : ℕ} {lower : List ℕ} (ha : 1 ≤ a)
    (hl : ∀ k ∈ lower, 1 ≤ k) :
    word x = blockWord a lower ↔ x = val lower.reverse a := by
  have hl' : ∀ b ∈ lower.reverse, 1 ≤ b := fun b hb => hl b (List.mem_reverse.mp hb)
  have hbw : blockWord a lower = (lsb lower.reverse a).reverse := by
    rw [← blockWord_reverse, List.reverse_reverse]
  rw [hbw, ← word_val ha hl']
  constructor
  · intro h
    have := List.reverse_inj.mp h
    exact Nat.digits_inj_iff.mp this
  · intro h; rw [h]

theorem word_eq_satWord_iff {x a m : ℕ} (ha : 1 ≤ a) :
    word x = satWord a m ↔ x = val (List.replicate m 1) a := by
  rw [satWord_eq_blockWord, word_eq_blockWord_iff ha]
  · simp
  · intro k hk; rw [List.eq_of_mem_replicate hk]

/-! Uniqueness of the block decomposition -/

theorem replicate_append_zero_inj {b b' : ℕ} {A A' : List ℕ}
    (h : List.replicate b 1 ++ 0 :: A = List.replicate b' 1 ++ 0 :: A') :
    b = b' ∧ A = A' := by
  induction b generalizing b' with
  | zero =>
    cases b' with
    | zero => simpa using h
    | succ b' => simp [List.replicate_succ] at h
  | succ b ih =>
    cases b' with
    | zero => simp [List.replicate_succ] at h
    | succ b' =>
      simp only [List.replicate_succ, List.cons_append, List.cons.injEq, true_and] at h
      have := ih h
      exact ⟨by omega, this.2⟩

theorem lsb_inj {R R' : List ℕ} {a a' : ℕ} (h : lsb R a = lsb R' a') :
    R = R' ∧ a = a' := by
  induction R generalizing R' with
  | nil =>
    cases R' with
    | nil => simpa [lsb, List.replicate_inj] using h
    | cons b' R' =>
      exfalso
      have h0 : (0 : ℕ) ∈ lsb [] a := by rw [h]; simp [lsb]
      simp [lsb] at h0
  | cons b R ih =>
    cases R' with
    | nil =>
      exfalso
      have h0 : (0 : ℕ) ∈ lsb [] a' := by rw [← h]; simp [lsb]
      simp [lsb] at h0
    | cons b' R' =>
      simp only [lsb] at h
      obtain ⟨hb, hl⟩ := replicate_append_zero_inj h
      obtain ⟨h1, h2⟩ := ih hl
      exact ⟨by rw [hb, h1], h2⟩

theorem blockWord_inj {a a' : ℕ} {lower lower' : List ℕ}
    (h : blockWord a lower = blockWord a' lower') : a = a' ∧ lower = lower' := by
  have := congrArg List.reverse h
  rw [blockWord_reverse, blockWord_reverse] at this
  obtain ⟨h1, h2⟩ := lsb_inj this
  exact ⟨h2, List.reverse_inj.mp h1⟩

/-! The two image branches on the saturated words `1^a (01)^m` -/

theorem val_replicate_one (m a : ℕ) :
    3 * val (List.replicate m 1) a + 1 + 2 * 4 ^ m = 3 * 4 ^ m * 2 ^ a := by
  induction m with
  | zero =>
    have : 1 ≤ 2 ^ a := Nat.one_le_two_pow
    simp [val]; omega
  | succ m ih =>
    simp only [val, List.replicate_succ, pow_succ]
    norm_num
    nlinarith [ih]

theorem word_three_two_pow {a : ℕ} (ha : 1 ≤ a) :
    word (3 * 2 ^ (a - 1) - 1) = [1, 0] ++ List.replicate (a - 1) 1 := by
  have key := Nat.digits_append_zeroes_append_digits (b := 2) (k := 1)
    (n := 2 ^ (a - 1) - 1) (m := 1) (by norm_num) (by norm_num)
  rw [digits_two_pow_sub_one, List.length_replicate] at key
  have h1 : a - 1 + 1 = a := by omega
  rw [h1] at key
  have h2 : 3 * 2 ^ (a - 1) - 1 = 2 ^ (a - 1) - 1 + 2 ^ a * 1 := by
    have : 2 ^ a = 2 * 2 ^ (a - 1) := by rw [← pow_succ']; congr 1; omega
    have : 1 ≤ 2 ^ (a - 1) := Nat.one_le_two_pow
    omega
  rw [word, h2, ← key]
  simp

theorem branch_ge_two {a m : ℕ} (ha : 2 ≤ a) :
    3 * val (List.replicate m 1) a + 1 = 2 ^ (2 * m + 1) * (3 * 2 ^ (a - 1) - 1) ∧
    padicValNat 2 (3 * val (List.replicate m 1) a + 1) = 2 * m + 1 ∧
    syracuse (val (List.replicate m 1) a) = 3 * 2 ^ (a - 1) - 1 ∧
    word (syracuse (val (List.replicate m 1) a)) = [1, 0] ++ List.replicate (a - 1) 1 := by
  have hc := val_replicate_one m a
  have hP : 2 ^ a = 2 * 2 ^ (a - 1) := by rw [← pow_succ']; congr 1; omega
  have hP1 : 1 ≤ 2 ^ (a - 1) := Nat.one_le_two_pow
  have hP2 : 2 ≤ 2 ^ (a - 1) := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (a - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have h4 : 2 ^ (2 * m + 1) = 2 * 4 ^ m := by
    rw [pow_succ, pow_mul]; norm_num; ring
  have hw : 3 * 2 ^ (a - 1) - 1 + 1 = 3 * 2 ^ (a - 1) := by omega
  have hmain : 3 * val (List.replicate m 1) a + 1 = 2 ^ (2 * m + 1) * (3 * 2 ^ (a - 1) - 1) := by
    rw [h4]
    have : 2 * 4 ^ m * (3 * 2 ^ (a - 1) - 1 + 1) = 2 * 4 ^ m * (3 * 2 ^ (a - 1)) := by rw [hw]
    nlinarith [this, hc, hP]
  have hP3 : 2 ^ (a - 1) = 2 * 2 ^ (a - 2) := by rw [← pow_succ']; congr 1; omega
  have hodd : Odd (3 * 2 ^ (a - 1) - 1) := by rw [Nat.odd_iff]; omega
  refine ⟨hmain, padicValNat_syracuse_eq hodd hmain, syracuse_eq hodd hmain, ?_⟩
  rw [syracuse_eq hodd hmain]
  exact word_three_two_pow (by omega)

theorem branch_one {m : ℕ} :
    3 * val (List.replicate m 1) 1 + 1 = 2 ^ (2 * m + 2) ∧
    padicValNat 2 (3 * val (List.replicate m 1) 1 + 1) = 2 * m + 2 ∧
    syracuse (val (List.replicate m 1) 1) = 1 := by
  have hc := val_replicate_one m 1
  have h4 : 2 ^ (2 * m + 2) = 4 * 4 ^ m := by
    rw [pow_add, pow_mul]; norm_num; ring
  have hmain : 3 * val (List.replicate m 1) 1 + 1 = 2 ^ (2 * m + 2) * 1 := by
    rw [h4]; norm_num at hc ⊢; omega
  refine ⟨by simpa using hmain, padicValNat_syracuse_eq odd_one hmain,
    syracuse_eq odd_one hmain⟩

/-! The survival dichotomy -/

theorem zeroFree_iff (y : ℕ) : ZeroFree y ↔ ¬ [0, 0] <:+: Nat.digits 2 y := by
  unfold ZeroFree word
  have := List.reverse_infix (l₁ := [0, 0]) (l₂ := Nat.digits 2 y)
  simp only [List.reverse_cons, List.reverse_nil, List.nil_append, List.cons_append] at this
  rw [this]

theorem zz_infix_count {l : List ℕ} (h : [0, 0] <:+: l) : 2 ≤ l.count 0 := by
  have := h.sublist.count_le 0
  simpa using this

theorem zeroFree_one : ZeroFree 1 := by
  unfold ZeroFree word
  decide +kernel

theorem zeroFree_of_word_eq {y n : ℕ} (h : word y = [1, 0] ++ List.replicate n 1) :
    ZeroFree y := by
  intro hz
  have := zz_infix_count hz
  rw [h] at this
  simp [List.count_replicate] at this

theorem exists_syracuse_factor (x : ℕ) :
    3 * x + 1 = 2 ^ padicValNat 2 (3 * x + 1) * syracuse x :=
  (two_pow_padicValNat_mul_oddPart (3 * x + 1)).symm

theorem one_le_padicValNat_of_odd {x : ℕ} (hx : Odd x) : 1 ≤ padicValNat 2 (3 * x + 1) := by
  apply one_le_padicValNat_of_dvd (by omega)
  have := Nat.odd_iff.mp hx
  omega

theorem syracuse_val_one_cons (R : List ℕ) (a : ℕ) :
    syracuse (val (1 :: R) a) = syracuse (val R a) := by
  have h := exists_syracuse_factor (val R a)
  apply syracuse_eq (k := padicValNat 2 (3 * val R a + 1) + 2) (odd_syracuse _)
  have hv : val (1 :: R) a = 1 + 4 * val R a := by simp [val]
  rw [hv]
  calc 3 * (1 + 4 * val R a) + 1 = 4 * (3 * val R a + 1) := by ring
    _ = 4 * (2 ^ padicValNat 2 (3 * val R a + 1) * syracuse (val R a)) := by rw [← h]
    _ = _ := by ring

theorem survival_val {R : List ℕ} {a : ℕ} (ha : 1 ≤ a) (hR : ∀ b ∈ R, 1 ≤ b) :
    ZeroFree (syracuse (val R a)) ↔ ∀ b ∈ R, b = 1 := by
  induction R with
  | nil =>
    refine iff_of_true ?_ (by simp)
    rcases Nat.lt_or_ge a 2 with h | h
    · obtain rfl : a = 1 := by omega
      have := (branch_one (m := 0)).2.2
      simp only [List.replicate_zero] at this
      rw [this]; exact zeroFree_one
    · have := (branch_ge_two (m := 0) h).2.2.2
      simp only [List.replicate_zero] at this
      exact zeroFree_of_word_eq this
  | cons b R ih =>
    have hb := hR b (by simp)
    have hR' : ∀ c ∈ R, 1 ≤ c := fun c hc => hR c (List.mem_cons_of_mem _ hc)
    have hx₁ := odd_val ha hR'
    rcases Nat.lt_or_ge b 2 with h | h
    · obtain rfl : b = 1 := by omega
      rw [syracuse_val_one_cons, ih hR']
      simp
    · obtain ⟨c, rfl⟩ : ∃ c, b = c + 2 := ⟨b - 2, by omega⟩
      obtain ⟨v, w, hw, h3, hv1⟩ : ∃ v w, Odd w ∧ 3 * val R a + 1 = 2 ^ v * w ∧ 1 ≤ v :=
        ⟨padicValNat 2 (3 * val R a + 1), syracuse (val R a), odd_syracuse _,
          exists_syracuse_factor _, one_le_padicValNat_of_odd hx₁⟩
      obtain ⟨v', rfl⟩ : ∃ v', v = v' + 1 := ⟨v - 1, by omega⟩
      have hA1 : 1 ≤ 2 ^ c := Nat.one_le_two_pow
      have e1 : 2 ^ (c + 2) = 4 * 2 ^ c := by ring
      have e2 : 2 ^ (c + 2 + 1) = 8 * 2 ^ c := by ring
      have e3 : 2 ^ (c + 2 + (v' + 1)) = 4 * 2 ^ c * 2 ^ (v' + 1) := by ring
      have e4 : 2 ^ (c + 1) = 2 * 2 ^ c := by ring
      have hxe : val ((c + 2) :: R) a + 1 = 4 * 2 ^ c + 8 * 2 ^ c * val R a := by
        simp only [val]; rw [e1, e2]; omega
      have hwpos : 0 < w := by rcases hw with ⟨j, hj⟩; omega
      have hN : 2 ^ (c + 1) - 1 + 2 ^ (c + 2 + (v' + 1)) * w + 1
          = 2 * (2 ^ c + 2 * 2 ^ c * 2 ^ (v' + 1) * w) := by
        have h5 : 4 * 2 ^ c * 2 ^ (v' + 1) * w = 2 * (2 * 2 ^ c * 2 ^ (v' + 1) * w) := by ring
        rw [e3, e4]
        omega
      have hrel : 3 * val ((c + 2) :: R) a + 1
          = 2 * (2 ^ (c + 1) - 1 + 2 ^ (c + 2 + (v' + 1)) * w) := by
        have E4 : 2 ^ c * (3 * val R a + 1) = 2 ^ c * (2 ^ (v' + 1) * w) := by rw [h3]
        nlinarith [hxe, hN, E4]
      have hNodd : Odd (2 ^ (c + 1) - 1 + 2 ^ (c + 2 + (v' + 1)) * w) := by
        rw [Nat.odd_iff]; omega
      have hsyr := syracuse_eq (k := 1) hNodd (by rw [pow_one]; exact hrel)
      have key := Nat.digits_append_zeroes_append_digits (b := 2) (k := v' + 2)
        (n := 2 ^ (c + 1) - 1) (m := w) (by norm_num) hwpos
      rw [digits_two_pow_sub_one, List.length_replicate] at key
      have hexp : c + 1 + (v' + 2) = c + 2 + (v' + 1) := by omega
      rw [hexp] at key
      refine iff_of_false ?_ ?_
      · rw [hsyr, zeroFree_iff, not_not, ← key]
        exact ⟨List.replicate (c + 1) 1, List.replicate v' 0 ++ Nat.digits 2 w,
          by simp [List.replicate_succ]⟩
      · intro hall
        have := hall (c + 2) (by simp)
        omega

/-! Existence of the block decomposition -/

theorem exists_lsb : ∀ (n : ℕ) (l : List ℕ), l.length = n → (∀ d ∈ l, d ≤ 1) →
    l.head? = some 1 → l.getLast? = some 1 → ¬ [0, 0] <:+: l →
    ∃ (R : List ℕ) (a : ℕ), 1 ≤ a ∧ (∀ b ∈ R, 1 ≤ b) ∧ l = lsb R a := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro l hlen hle hhead hlast hnz
    obtain ⟨t, rfl⟩ : ∃ t, l = 1 :: t := by
      cases l with
      | nil => simp at hhead
      | cons d t => simp at hhead; exact ⟨t, by rw [hhead]⟩
    cases t with
    | nil => exact ⟨[], 1, le_rfl, by simp, by simp [lsb]⟩
    | cons d t' =>
      have hd : d ≤ 1 := hle d (by simp)
      have hsub : ∀ e ∈ d :: t', e ≤ 1 := fun e he => hle e (List.mem_cons_of_mem _ he)
      have hlast' : (d :: t').getLast? = some 1 := by
        simpa [List.getLast?_cons_cons] using hlast
      have hnz' : ¬ [0, 0] <:+: d :: t' := fun h => hnz (h.trans (List.suffix_cons _ _).isInfix)
      have hlen' : (d :: t').length < n := by rw [← hlen]; simp
      rcases Nat.eq_zero_or_pos d with hd0 | hd1
      · subst hd0
        cases t' with
        | nil => simp at hlast'
        | cons e t'' =>
          have he : e = 1 := by
            have := hle e (by simp)
            rcases Nat.eq_zero_or_pos e with he0 | he1
            · exfalso; subst he0; exact hnz ⟨[1], t'', by simp⟩
            · omega
          subst he
          have hlast'' : (1 :: t'').getLast? = some 1 := by
            simpa [List.getLast?_cons_cons] using hlast'
          have hnz'' : ¬ [0, 0] <:+: (1 :: t'') :=
            fun h => hnz' (h.trans (List.suffix_cons _ _).isInfix)
          have hlen'' : (1 :: t'').length < n := by
            rw [← hlen]; simp
          obtain ⟨R, a, ha, hR, hl⟩ := ih _ hlen'' (1 :: t'') rfl
            (fun e he => hsub e (List.mem_cons_of_mem _ he)) rfl hlast'' hnz''
          refine ⟨1 :: R, a, ha, ?_, ?_⟩
          · intro b hb
            rcases List.mem_cons.mp hb with rfl | hb
            · exact le_rfl
            · exact hR b hb
          · rw [hl]; simp [lsb]
      · obtain rfl : d = 1 := by omega
        obtain ⟨R, a, ha, hR, hl⟩ := ih _ hlen' (1 :: t') rfl hsub rfl hlast' hnz'
        cases R with
        | nil =>
          refine ⟨[], a + 1, by omega, by simp, ?_⟩
          simp only [lsb] at hl ⊢
          rw [List.replicate_succ, ← hl]
        | cons b R' =>
          refine ⟨(b + 1) :: R', a, ha, ?_, ?_⟩
          · intro e he
            rcases List.mem_cons.mp he with rfl | he
            · omega
            · exact hR e (List.mem_cons_of_mem _ he)
          · simp only [lsb] at hl ⊢
            rw [List.replicate_succ, List.cons_append, ← hl]

theorem exists_lsb_of_odd {x : ℕ} (hx : Odd x) (hz : ZeroFree x) :
    ∃ (R : List ℕ) (a : ℕ), 1 ≤ a ∧ (∀ b ∈ R, 1 ≤ b) ∧ Nat.digits 2 x = lsb R a := by
  have hx0 : x ≠ 0 := by rcases hx with ⟨j, hj⟩; omega
  have hlt : ∀ d ∈ Nat.digits 2 x, d ≤ 1 := fun d hd => by
    have := Nat.digits_lt_base (by norm_num) hd; omega
  refine exists_lsb _ _ rfl hlt ?_ ?_ ((zeroFree_iff x).mp hz)
  · rw [Nat.digits_def' (by norm_num) (by omega)]
    have := Nat.odd_iff.mp hx
    simp [this]
  · have hne : Nat.digits 2 x ≠ [] := Nat.digits_ne_nil_iff_ne_zero.mpr hx0
    have h1 := Nat.getLast_digit_ne_zero 2 hx0
    have h2 := hlt _ (List.getLast_mem hne)
    rw [List.getLast?_eq_getLast_of_ne_nil hne]
    simp only [Option.some.injEq]
    omega

/-! The clauses -/

theorem claim_blockDecomposition : blockDecomposition := by
  intro x hx _ hz
  obtain ⟨R, a, ha, hR, hd⟩ := exists_lsb_of_odd hx hz
  have hbw : blockWord a R.reverse = (lsb R a).reverse := by
    have := blockWord_reverse R.reverse a
    rw [List.reverse_reverse] at this
    rw [← this, List.reverse_reverse]
  have hw : word x = blockWord a R.reverse := by
    rw [hbw, word, hd]
  refine ⟨(a, R.reverse), ⟨ha, fun k hk => hR k (List.mem_reverse.mp hk), hw⟩, ?_⟩
  rintro ⟨a', L'⟩ ⟨_, _, hw'⟩
  obtain ⟨rfl, rfl⟩ := blockWord_inj (hw.symm.trans hw')
  rfl

theorem claim_survivalDichotomy : survivalDichotomy := by
  intro x _ _ _ a₀ ha₀ lower hl hw
  have hxv : x = val lower.reverse a₀ := (word_eq_blockWord_iff ha₀ hl).mp hw
  have hl' : ∀ b ∈ lower.reverse, 1 ≤ b := fun b hb => hl b (List.mem_reverse.mp hb)
  have hsurv : ZeroFree (syracuse x) ↔ ∀ k ∈ lower, k = 1 := by
    rw [hxv, survival_val ha₀ hl']
    simp
  have hones : (∀ k ∈ lower, k = 1) → blockWord a₀ lower = satWord a₀ lower.length := by
    intro h
    rw [satWord_eq_blockWord]
    congr 1
    exact List.eq_replicate_iff.mpr ⟨rfl, h⟩
  have hsat : Saturated x ↔ ∀ k ∈ lower, k = 1 := by
    constructor
    · rintro ⟨a, m, _, hs⟩
      rw [satWord_eq_blockWord] at hs
      obtain ⟨_, hlow⟩ := blockWord_inj (hw.symm.trans hs)
      intro k hk
      rw [hlow] at hk
      exact List.eq_of_mem_replicate hk
    · intro h
      exact ⟨a₀, lower.length, ha₀, hw.trans (hones h)⟩
  refine ⟨hsurv, hsurv.trans hsat.symm, ?_⟩
  constructor
  · intro hs
    exact hw.trans (hones (hsat.mp hs))
  · intro h
    exact ⟨a₀, _, ha₀, h⟩

theorem claim_aGeTwoBranch : aGeTwoBranch := by
  intro x a m ha hw
  have hx := (word_eq_satWord_iff (by omega)).mp hw
  obtain ⟨h1, h2, h3, h4⟩ := branch_ge_two (m := m) ha
  subst hx
  refine ⟨h1, h2, h3, h4, ?_⟩
  intro x' m' hw'
  rw [(word_eq_satWord_iff (by omega)).mp hw', (branch_ge_two (m := m') ha).2.2.1, h3]

theorem claim_aEqOneBranch : aEqOneBranch := by
  refine ⟨?_, ?_, ?_⟩
  · intro x m hw h3x
    have hx := (word_eq_satWord_iff le_rfl).mp hw
    obtain ⟨b1, b2, b3⟩ := branch_one (m := m)
    subst hx
    have hm : 1 ≤ m := by
      rcases Nat.eq_zero_or_pos m with rfl | h
      · simp [val] at h3x
      · exact h
    have hq : 2 ^ (2 * m + 2) = 2 ^ (2 * m + 1) * 2 := by ring
    refine ⟨hm, by omega, b1, b2, b3, by omega, ?_⟩
    rw [b1, hq]
    exact Nat.mul_div_cancel_left 2 (by positivity)
  · refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩ <;> decide +kernel
  · intro x h3x h341 ⟨m, hw⟩
    have hx := (word_eq_satWord_iff le_rfl).mp hw
    obtain ⟨b1, -, -⟩ := branch_one (m := m)
    rw [← hx] at b1
    have hm : m ≤ 4 := by
      by_contra hcon
      have : 2 ^ 12 ≤ 2 ^ (2 * m + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    interval_cases m <;> norm_num at b1 <;> omega

theorem claim_reentry : reentry := by
  intro x a m h3x ha hw
  have hx := (word_eq_satWord_iff ha).mp hw
  rcases Nat.lt_or_ge a 2 with h | h
  · obtain rfl : a = 1 := by omega
    have hS : syracuse x = 1 := by rw [hx]; exact (branch_one (m := m)).2.2
    refine ⟨iff_of_false ?_ (by omega), by omega, fun _ => hS⟩
    rw [hS]; omega
  · obtain ⟨-, -, h3, h4⟩ := branch_ge_two (m := m) h
    rw [← hx] at h3 h4
    refine ⟨?_, fun h2 => ?_, fun h1 => by omega⟩
    · constructor
      · rintro ⟨⟨a', m', ha', hs⟩, -⟩
        rw [h4, satWord_eq_blockWord] at hs
        have hb : blockWord 1 [a - 1] = [1, 0] ++ List.replicate (a - 1) 1 := by
          simp [blockWord]
        obtain ⟨-, hlow⟩ := blockWord_inj (hb.trans hs)
        cases m' with
        | zero => simp at hlow
        | succ m' =>
          simp only [List.replicate_succ, List.cons.injEq] at hlow
          omega
      · intro h2
        subst h2
        have h5 : syracuse x = 5 := by rw [h3]; norm_num
        rw [h5]
        exact ⟨⟨1, 1, le_rfl, by decide +kernel⟩, by norm_num⟩
    · subst h2
      exact ⟨by rw [h3]; norm_num, by decide +kernel⟩

theorem claim_consecutiveBound : consecutiveBound := by
  intro r x _ hstep hgt i hi ⟨⟨a, m, ha, hw⟩, hs1, hs2⟩
  have hodd : Odd (x i) := by
    rw [(word_eq_satWord_iff ha).mp hw]
    exact odd_val ha (by intro b hb; rw [List.eq_of_mem_replicate hb])
  have h1 := hgt i (by omega)
  have h3x : 3 ≤ x i := by
    have := Nat.odd_iff.mp hodd
    omega
  have hs1' : Saturated (syracuse (x i)) := by rw [← hstep i (by omega)]; exact hs1
  have hgt1 : 1 < syracuse (x i) := by rw [← hstep i (by omega)]; exact hgt (i + 1) (by omega)
  have ha2 := ((claim_reentry (x i) a m h3x ha hw).1.mp ⟨hs1', hgt1⟩)
  have h5 := (claim_reentry (x i) a m h3x ha hw).2.1 ha2
  have hx1 : x (i + 1) = 5 := by rw [hstep i (by omega), h5.1]
  have hx2 : x (i + 2) = 1 := by
    rw [hstep (i + 1) (by omega), hx1]; decide +kernel
  have := hgt (i + 2) hi
  omega

/-! The tightness and boundary witnesses and the two fences -/

/-- A decidable form of `Saturated` for numbers below `2 ^ n`. -/
def satBool (n x : ℕ) : Bool :=
  (List.range (n + 1)).any fun a => (List.range (n + 1)).any fun m =>
    decide (1 ≤ a ∧ word x = satWord a m)

theorem length_satWord (a m : ℕ) : (satWord a m).length = a + 2 * m := by
  simp [satWord, List.length_flatten, List.map_replicate]
  omega

theorem saturated_iff_satBool {n x : ℕ} (hx : x < 2 ^ n) :
    Saturated x ↔ satBool n x = true := by
  have hlen : (word x).length ≤ n := by
    simpa [word] using (Nat.digits_length_le_iff (by norm_num) x).mpr hx
  simp only [satBool, List.any_eq_true, List.mem_range, decide_eq_true_eq]
  constructor
  · rintro ⟨a, m, ha, hw⟩
    have := length_satWord a m
    rw [← hw] at this
    exact ⟨a, by omega, m, by omega, ha, hw⟩
  · rintro ⟨a, -, m, -, ha, hw⟩
    exact ⟨a, m, ha, hw⟩

theorem claim_tightness : tightness := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, ?_, ?_, ?_,
    by norm_num, by norm_num, by norm_num⟩
  · exact (saturated_iff_satBool (n := 4) (by norm_num)).mpr (by decide +kernel)
  · exact (saturated_iff_satBool (n := 6) (by norm_num)).mpr (by decide +kernel)
  · exact (saturated_iff_satBool (n := 3) (by norm_num)).mpr (by decide +kernel)

theorem claim_boundaryFence : boundaryFence := by
  have h5 : Saturated 5 := (saturated_iff_satBool (n := 3) (by norm_num)).mpr (by decide +kernel)
  have h1 : Saturated 1 := (saturated_iff_satBool (n := 1) (by norm_num)).mpr (by decide +kernel)
  have s5 : syracuse 5 = 1 := by decide +kernel
  have s1 : syracuse 1 = 1 := by decide +kernel
  refine ⟨h5, h1, s5, s1, fun r => ⟨fun i => if i = 0 then 5 else 1, ?_, ?_, ?_, ?_⟩⟩
  · simpa using (by decide : Odd 5)
  · simp
  · intro i _
    rcases Nat.eq_zero_or_pos i with rfl | hi
    · simpa using s5.symm
    · simp [Nat.pos_iff_ne_zero.mp hi, s1]
  · intro i _
    by_cases hi : i = 0
    · simp [hi, h5]
    · simp [hi, h1]

theorem claim_stretchFence7 : stretchFence7 := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel,
    ?_, ?_, ?_, ?_, ?_, by decide +kernel, ?_⟩
  · exact (saturated_iff_satBool (n := 3) (by norm_num)).mpr (by decide +kernel)
  · exact (saturated_iff_satBool (n := 4) (by norm_num)).mpr (by decide +kernel)
  · exact (saturated_iff_satBool (n := 3) (by norm_num)).mpr (by decide +kernel)
  · intro h
    have := (saturated_iff_satBool (n := 4) (by norm_num)).mp h
    revert this; decide +kernel
  · intro h
    have := (saturated_iff_satBool (n := 5) (by norm_num)).mp h
    revert this; decide +kernel
  · unfold ZeroFree word
    decide +kernel

theorem claim_stretchFence1819 : stretchFence1819 := by
  have hbound : ∀ i, i ≤ 57 → syracuse^[i] 1819 < 2 ^ 20 := by decide +kernel
  have hpat : ∀ i, i ≤ 57 →
      (satBool 20 (syracuse^[i] 1819) = true ↔ i ∈ [2, 43, 53, 56, 57]) := by
    decide +kernel
  have hset : {i : ℕ | i ≤ 57 ∧ Saturated (syracuse^[i] 1819)} =
      (({2, 43, 53, 56, 57} : Finset ℕ) : Set ℕ) := by
    ext i
    simp only [Set.mem_ofPred_eq, Finset.coe_insert, Finset.coe_singleton, Set.mem_insert_iff,
      Set.mem_singleton_iff]
    constructor
    · rintro ⟨hi, hs⟩
      have := (hpat i hi).mp ((saturated_iff_satBool (hbound i hi)).mp hs)
      simpa using this
    · intro hi
      have hi' : i ≤ 57 := by omega
      refine ⟨hi', (saturated_iff_satBool (hbound i hi')).mpr ((hpat i hi').mpr ?_)⟩
      simpa using hi
  have v2 : syracuse^[2] 1819 = 2047 := by decide +kernel
  have v43 : syracuse^[43] 1819 = 127 := by decide +kernel
  have v53 : syracuse^[53] 1819 = 29 := by decide +kernel
  have v56 : syracuse^[56] 1819 = 13 := by decide +kernel
  have v57 : syracuse^[57] 1819 = 5 := by decide +kernel
  refine ⟨57, v57, by decide +kernel, ?_, ?_⟩
  · rw [hset, Set.ncard_coe_finset]; rfl
  · rw [hset]
    simp [Set.image_insert_eq, v2, v43, v53, v56, v57]

theorem claim : statement :=
  ⟨claim_blockDecomposition, claim_survivalDichotomy, claim_aGeTwoBranch,
    claim_aEqOneBranch, claim_reentry, claim_consecutiveBound, claim_tightness,
    claim_boundaryFence, claim_stretchFence7, claim_stretchFence1819⟩

end Collatz.L562
