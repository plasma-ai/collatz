/-
Collatz/G2Divergence/L4762_MovingCentreEnvelope/Proof.lean -- proof of
claim L4762.

Wiki claim: wiki/theory/g2_divergence/L4762_moving_centre_envelope (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Affine calculus of words: `fWord` of a word is affine with slope
  `3^O / 2^T` (`fWord_sub`), lies above its linear part (`fWord_ge`),
  and keeps `-4` below `-4` (`centre_le`); every centre has the shape
  `a / 2^k` with `a = 2 * 2^k` modulo three (`ThreeAdic`).
* Last-letter decomposition: for an integral inverse `G` of `z`,
  appending the letter shifts a word value by `d - tau (d + 1)` and
  moves the evaluation point to `G` (`wordValue_snoc`); when the
  inverse is not integral the value is at most `r` (`wordValue_snoc_le`);
  at an integer divisible by three every centre is at distance of
  valuation zero (`wordValue_le_zero`).
* The relations between `A = v_3(z+4)` and `r = v_3(2z-1)`, and the
  integral inverses (`exists_u2`, `exists_u3`), which are positive,
  at least four and strictly smaller than `z`.
* Strong induction on `z` (`good`): the set of word values has a
  greatest element, the three recurrence cases hold, and an attaining
  word can be chosen along the greedy past.
* The block inequality appends the block's letter to an attaining
  word; the greedy-suffix identities come from the affine identity
  `2^T (z - c_w) = 3^O (u + 4)` and `z >= 3^O u / 2^T`; the
  complete-past identity telescopes the `tau = 0` recurrence along the
  greedy chain.
-/
import Collatz.G2Divergence.L4762_MovingCentreEnvelope.Statement

namespace Collatz.L4762

/-! Affine calculus of words -/

theorem depth_cases (b : Bool) : depth b = 2 ∨ depth b = 3 := by
  cases b <;> simp [depth]

theorem fWord_cons (b : Bool) (w : List Bool) (x : ℚ) :
    fWord (b :: w) x = fWord w (f (depth b) x) := rfl

theorem fWord_snoc (w : List Bool) (b : Bool) (x : ℚ) :
    fWord (w ++ [b]) x = f (depth b) (fWord w x) := by
  simp [fWord, List.foldl_append]

theorem timeCost_cons (b : Bool) (w : List Bool) :
    timeCost (b :: w) = depth b + 1 + timeCost w := by
  simp [timeCost]

theorem oddCount_cons (b : Bool) (w : List Bool) :
    oddCount (b :: w) = depth b + oddCount w := by
  simp [oddCount]

theorem timeCost_snoc (w : List Bool) (b : Bool) :
    timeCost (w ++ [b]) = timeCost w + depth b + 1 := by
  simp [timeCost]
  omega

theorem f_sub (d : ℕ) (x y : ℚ) : f d x - f d y = 3 ^ d / 2 ^ (d + 1) * (x - y) := by
  unfold f
  field_simp
  ring

theorem fWord_sub (w : List Bool) (x y : ℚ) :
    fWord w x - fWord w y = 3 ^ oddCount w / 2 ^ timeCost w * (x - y) := by
  induction w generalizing x y with
  | nil => simp [fWord, oddCount, timeCost]
  | cons b w ih =>
    rw [fWord_cons, fWord_cons, ih, f_sub, oddCount_cons, timeCost_cons]
    field_simp
    ring

theorem fWord_ge (w : List Bool) (x : ℚ) :
    3 ^ oddCount w / 2 ^ timeCost w * x ≤ fWord w x := by
  induction w generalizing x with
  | nil => simp [fWord, oddCount, timeCost]
  | cons b w ih =>
    rw [fWord_cons, oddCount_cons, timeCost_cons]
    refine le_trans ?_ (ih _)
    have h1 : 3 ^ depth b / 2 ^ (depth b + 1) * x ≤ f (depth b) x := by
      unfold f
      have : (0 : ℚ) < 2 ^ (depth b + 1) := by positivity
      rw [div_mul_eq_mul_div, div_le_div_iff_of_pos_right this]
      have : (0 : ℚ) < 2 ^ depth b := by positivity
      linarith
    have h2 : (0 : ℚ) ≤ 3 ^ oddCount w / 2 ^ timeCost w := by positivity
    have h3 := mul_le_mul_of_nonneg_left h1 h2
    calc 3 ^ (depth b + oddCount w) / 2 ^ (depth b + 1 + timeCost w) * x
        = 3 ^ oddCount w / 2 ^ timeCost w * (3 ^ depth b / 2 ^ (depth b + 1) * x) := by
          rw [pow_add, pow_add, pow_add]
          field_simp
      _ ≤ _ := h3

theorem fWord_le_neg_four (w : List Bool) (x : ℚ) (hx : x ≤ -4) : fWord w x ≤ -4 := by
  induction w generalizing x with
  | nil => simpa [fWord] using hx
  | cons b w ih =>
    rw [fWord_cons]
    apply ih
    rcases depth_cases b with h | h <;> rw [h] <;> unfold f <;> norm_num <;> linarith

theorem centre_le (w : List Bool) : centre w ≤ -4 :=
  fWord_le_neg_four w (-4) le_rfl

/-- The shape of a centre: `a / 2^k` with `a = 2 * 2^k` modulo three. -/
def ThreeAdic (c : ℚ) : Prop :=
  ∃ (a : ℤ) (k : ℕ), c = a / 2 ^ k ∧ a ≡ 2 * 2 ^ k [ZMOD 3]

theorem threeAdic_f (b : Bool) (c : ℚ) (hc : ThreeAdic c) : ThreeAdic (f (depth b) c) := by
  obtain ⟨a, k, rfl, -⟩ := hc
  cases b
  · refine ⟨9 * a + 4 * 2 ^ k, k + 3, ?_, ?_⟩
    · simp only [f, depth]
      push_cast
      field_simp
      ring
    · rw [Int.modEq_iff_dvd]
      exact ⟨4 * 2 ^ k - 3 * a, by ring⟩
  · refine ⟨27 * a + 8 * 2 ^ k, k + 4, ?_, ?_⟩
    · simp only [f, depth]
      push_cast
      field_simp
      ring
    · rw [Int.modEq_iff_dvd]
      exact ⟨8 * 2 ^ k - 9 * a, by ring⟩

theorem threeAdic_fWord (w : List Bool) (x : ℚ) (hx : ThreeAdic x) : ThreeAdic (fWord w x) := by
  induction w generalizing x with
  | nil => simpa [fWord] using hx
  | cons b w ih => rw [fWord_cons]; exact ih _ (threeAdic_f b _ hx)

theorem threeAdic_centre (w : List Bool) : ThreeAdic (centre w) :=
  threeAdic_fWord w (-4) ⟨-4, 0, by norm_num, by decide⟩

/-! Valuations -/

theorem padicValRat_two_pow (k : ℕ) : padicValRat 3 ((2 : ℚ) ^ k) = 0 := by
  rw [padicValRat.pow]
  have : padicValRat 3 (2 : ℚ) = 0 := by
    have := padicValRat.of_nat (p := 3) (n := 2)
    simp only [Nat.cast_ofNat] at this
    rw [this]
    simp [padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 3 ∣ 2)]
  simp [this]

theorem padicValRat_three_pow (k : ℕ) : padicValRat 3 ((3 : ℚ) ^ k) = k := by
  rw [padicValRat.pow]
  have : padicValRat 3 (3 : ℚ) = 1 := by
    have := padicValRat.self (p := 3) (by norm_num)
    simpa using this
  simp [this]

theorem padicValRat_slope (O T : ℕ) : padicValRat 3 ((3 : ℚ) ^ O / 2 ^ T) = O := by
  rw [padicValRat.div (by positivity) (by positivity), padicValRat_three_pow,
    padicValRat_two_pow]
  simp

theorem padicValRat_int_div (N : ℤ) (hN : N ≠ 0) (k : ℕ) :
    padicValRat 3 ((N : ℚ) / 2 ^ k) = padicValInt 3 N := by
  rw [padicValRat.div (by exact_mod_cast hN) (by positivity), padicValRat_two_pow,
    padicValRat.of_int]
  simp

theorem padicValInt_ge_iff (x : ℤ) (hx : x ≠ 0) (n : ℕ) :
    n ≤ padicValInt 3 x ↔ (3 : ℤ) ^ n ∣ x := by
  have := padicValInt_dvd_iff (p := 3) n x
  simp [hx] at this
  simpa using this.symm

/-! Word values -/

theorem wordValue_nil (τ : ℝ) (z : ℤ) :
    wordValue τ (z : ℚ) [] = (padicValInt 3 (z + 4) : ℝ) := by
  have : (z : ℚ) - centre [] = ((z + 4 : ℤ) : ℚ) := by
    simp [centre, fWord]
  unfold wordValue
  rw [this, padicValRat.of_int]
  simp [timeCost]

theorem wordValue_snoc (τ : ℝ) (b : Bool) (w : List Bool) (G z : ℚ)
    (hG : f (depth b) G = z) (hne : G - centre w ≠ 0) :
    wordValue τ z (w ++ [b]) =
      (depth b : ℝ) - τ * ((depth b : ℝ) + 1) + wordValue τ G w := by
  have h1 : z - centre (w ++ [b]) = 3 ^ depth b / 2 ^ (depth b + 1) * (G - centre w) := by
    rw [← hG, centre, fWord_snoc, ← f_sub]
    rfl
  have h2 : padicValRat 3 (z - centre (w ++ [b])) = depth b + padicValRat 3 (G - centre w) := by
    rw [h1, padicValRat.mul (by positivity) hne]
    have := padicValRat_slope (depth b) (depth b + 1)
    rw [this]
  unfold wordValue
  rw [h2, timeCost_snoc]
  push_cast
  ring

theorem isCoprime_three_two_pow (m n : ℕ) : IsCoprime ((3 : ℤ) ^ m) (2 ^ n) :=
  IsCoprime.pow ⟨1, -1, by norm_num⟩

theorem padicValInt_le_of_not_integral (a z : ℤ) (hz : 2 * z - 1 ≠ 0) (d k : ℕ)
    (hr : padicValInt 3 (2 * z - 1) < d) (N : ℤ) (hN : N = 2 ^ (d + k) * (2 * z - 1) - 3 ^ d * a)
    (hN0 : N ≠ 0) : padicValInt 3 N ≤ padicValInt 3 (2 * z - 1) := by
  by_contra h
  rw [not_le] at h
  have h1 : (3 : ℤ) ^ (padicValInt 3 (2 * z - 1) + 1) ∣ N :=
    (padicValInt_ge_iff N hN0 _).1 h
  have h2 : (3 : ℤ) ^ (padicValInt 3 (2 * z - 1) + 1) ∣ 3 ^ d * a :=
    Dvd.dvd.mul_right (pow_dvd_pow 3 (by omega)) a
  have h3 : (3 : ℤ) ^ (padicValInt 3 (2 * z - 1) + 1) ∣ 2 ^ (d + k) * (2 * z - 1) := by
    have := dvd_add h1 h2
    convert this using 1
    rw [hN]
    ring
  have h5 := (isCoprime_three_two_pow (padicValInt 3 (2 * z - 1) + 1) (d + k)).dvd_of_dvd_mul_left h3
  have := (padicValInt_ge_iff _ hz _).2 h5
  omega

theorem wordValue_snoc_le (τ : ℝ) (hτ : 0 ≤ τ) (z : ℤ) (hz : 4 ≤ z) (b : Bool) (w : List Bool)
    (hr : padicValInt 3 (2 * z - 1) < depth b) :
    wordValue τ (z : ℚ) (w ++ [b]) ≤ (padicValInt 3 (2 * z - 1) : ℝ) := by
  obtain ⟨a, k, hc, -⟩ := threeAdic_centre w
  set d := depth b with hd
  set N : ℤ := 2 ^ (d + k) * (2 * z - 1) - 3 ^ d * a with hN
  have h1 : (z : ℚ) - centre (w ++ [b]) = (N : ℚ) / 2 ^ (d + k + 1) := by
    rw [centre, fWord_snoc, ← centre, hc]
    simp only [f, hN]
    push_cast
    field_simp
    ring
  have hval : (padicValRat 3 ((z : ℚ) - centre (w ++ [b])) : ℝ) ≤
      (padicValInt 3 (2 * z - 1) : ℝ) := by
    rw [h1]
    by_cases hN0 : N = 0
    · rw [hN0]
      simp
    · rw [padicValRat_int_div N hN0]
      exact_mod_cast padicValInt_le_of_not_integral a z (by omega) d k hr N hN hN0
  unfold wordValue
  have : 0 ≤ τ * (timeCost (w ++ [b]) : ℝ) := by positivity
  linarith

theorem wordValue_le_zero (τ : ℝ) (hτ : 0 ≤ τ) (G : ℤ) (h3 : (3 : ℤ) ∣ G) (w : List Bool) :
    wordValue τ (G : ℚ) w ≤ 0 := by
  obtain ⟨a, k, hc, ha⟩ := threeAdic_centre w
  set N : ℤ := G * 2 ^ k - a with hN
  have hnd : ¬ (3 : ℤ) ∣ N := by
    intro h
    have h1 : (3 : ℤ) ∣ G * 2 ^ k := Dvd.dvd.mul_right h3 _
    have h2 : (3 : ℤ) ∣ a := by
      have := dvd_sub h1 h
      convert this using 1
      rw [hN]; ring
    have h4 : (3 : ℤ) ∣ 2 * 2 ^ k := by
      have := (Int.modEq_iff_dvd.1 ha)
      have := dvd_add this h2
      convert this using 1
      ring
    have h5 : (3 : ℤ) ∣ 2 ^ (k + 1) := by rw [pow_succ']; exact h4
    have := Prime.dvd_of_dvd_pow Int.prime_three h5
    omega
  have hN0 : N ≠ 0 := fun h => hnd (by rw [h]; exact dvd_zero _)
  have h1 : (G : ℚ) - centre w = (N : ℚ) / 2 ^ k := by
    rw [hc, hN]
    push_cast
    field_simp
  have hv : padicValRat 3 ((G : ℚ) - centre w) = 0 := by
    rw [h1, padicValRat_int_div N hN0]
    simp [padicValInt.eq_zero_of_not_dvd hnd]
  unfold wordValue
  rw [hv]
  have : 0 ≤ τ * (timeCost w : ℝ) := by positivity
  simp
  linarith

/-! Relations between `A = v_3(z+4)` and `r = v_3(2z-1)` -/

theorem padicValInt_three_ge (x : ℤ) (hx : 0 < x) :
    (1 ≤ padicValInt 3 x ↔ 3 ∣ x) ∧ (2 ≤ padicValInt 3 x ↔ 9 ∣ x) ∧
      (3 ≤ padicValInt 3 x ↔ 27 ∣ x) := by
  have h := fun n => padicValInt_ge_iff x hx.ne' n
  refine ⟨?_, ?_, ?_⟩
  · simpa using h 1
  · simpa using h 2
  · simpa using h 3

theorem valuation_relations (z : ℤ) (hz : 4 ≤ z) :
    (padicValInt 3 (2 * z - 1) < 2 → padicValInt 3 (z + 4) = padicValInt 3 (2 * z - 1)) ∧
    (2 ≤ padicValInt 3 (2 * z - 1) → 2 ≤ padicValInt 3 (z + 4)) ∧
    (3 ≤ padicValInt 3 (2 * z - 1) → padicValInt 3 (z + 4) = 2) := by
  obtain ⟨a1, a2, a3⟩ := padicValInt_three_ge (z + 4) (by omega)
  obtain ⟨r1, r2, r3⟩ := padicValInt_three_ge (2 * z - 1) (by omega)
  refine ⟨?_, ?_, ?_⟩ <;> intro h <;> omega

/-! The integral inverses -/

theorem exists_u2 (z : ℤ) (h : (9 : ℤ) ∣ 2 * z - 1) :
    ∃ u : ℤ, 9 * u = 4 * (2 * z - 1) ∧ (u : ℚ) = 4 * (2 * (z : ℚ) - 1) / 9 := by
  obtain ⟨t, ht⟩ := h
  refine ⟨4 * t, by omega, ?_⟩
  have h' : (2 * (z : ℚ) - 1) = 9 * t := by exact_mod_cast ht
  rw [h']
  push_cast
  ring

theorem exists_u3 (z : ℤ) (h : (27 : ℤ) ∣ 2 * z - 1) :
    ∃ u : ℤ, 27 * u = 8 * (2 * z - 1) ∧ (u : ℚ) = 8 * (2 * (z : ℚ) - 1) / 27 := by
  obtain ⟨t, ht⟩ := h
  refine ⟨8 * t, by omega, ?_⟩
  have h' : (2 * (z : ℚ) - 1) = 27 * t := by exact_mod_cast ht
  rw [h']
  push_cast
  ring

/-! Greedy steps and chains -/

theorem gstep_int (b : Bool) (v u : ℤ) (hv : 4 ≤ v) (h : GStep b v u) :
    (b = false ∧ 9 * u = 4 * (2 * v - 1) ∧ (9 : ℤ) ∣ 2 * v - 1) ∨
      (b = true ∧ 27 * u = 8 * (2 * v - 1) ∧ (27 : ℤ) ∣ 2 * v - 1) := by
  obtain ⟨-, -, h27⟩ := padicValInt_three_ge (2 * v - 1) (by omega)
  obtain ⟨-, h9, -⟩ := padicValInt_three_ge (2 * v - 1) (by omega)
  rcases h with ⟨rfl, hr, hu⟩ | ⟨rfl, hr, hu⟩
  · refine Or.inl ⟨rfl, ?_, h9.1 (by omega)⟩
    have : ((9 * u : ℤ) : ℚ) = ((4 * (2 * v - 1) : ℤ) : ℚ) := by
      push_cast; rw [hu]; ring
    exact_mod_cast this
  · refine Or.inr ⟨rfl, ?_, h27.1 (by omega)⟩
    have : ((27 * u : ℤ) : ℚ) = ((8 * (2 * v - 1) : ℤ) : ℚ) := by
      push_cast; rw [hu]; ring
    exact_mod_cast this

theorem gstep_bounds (b : Bool) (v u : ℤ) (hv : 4 ≤ v) (h : GStep b v u) : 4 ≤ u ∧ u < v := by
  rcases gstep_int b v u hv h with ⟨-, h1, h2⟩ | ⟨-, h1, h2⟩ <;> omega

theorem gstep_f (b : Bool) (v u : ℤ) (hv : 4 ≤ v) (h : GStep b v u) :
    f (depth b) (u : ℚ) = v := by
  rcases gstep_int b v u hv h with ⟨rfl, h1, -⟩ | ⟨rfl, h1, -⟩
  · have : (9 * (u : ℚ)) = 4 * (2 * v - 1) := by exact_mod_cast h1
    simp only [f, depth]
    push_cast
    linarith
  · have : (27 * (u : ℚ)) = 8 * (2 * v - 1) := by exact_mod_cast h1
    simp only [f, depth]
    push_cast
    linarith

theorem isGreedy_ge (w : List Bool) (u z : ℤ) (h : IsGreedy w u z) (hz : 4 ≤ z) : 4 ≤ u := by
  induction w generalizing u with
  | nil => simp only [IsGreedy] at h; omega
  | cons b w ih =>
    obtain ⟨v, hs, hv⟩ := h
    exact (gstep_bounds b v u (ih v hv) hs).1

theorem isGreedy_fWord (w : List Bool) (u z : ℤ) (h : IsGreedy w u z) (hz : 4 ≤ z) :
    fWord w (u : ℚ) = z := by
  induction w generalizing u with
  | nil => simp only [IsGreedy] at h; subst h; rfl
  | cons b w ih =>
    obtain ⟨v, hs, hv⟩ := h
    rw [fWord_cons, gstep_f b v u (isGreedy_ge w v z hv hz) hs]
    exact ih v hv

theorem isGreedy_snoc (w : List Bool) (b : Bool) (u y z : ℤ) (h : IsGreedy w u y)
    (hs : GStep b z y) : IsGreedy (w ++ [b]) u z := by
  induction w generalizing u with
  | nil => simp only [IsGreedy] at h; subst h; exact ⟨z, hs, rfl⟩
  | cons b' w ih =>
    obtain ⟨v, hs', hv⟩ := h
    exact ⟨v, hs', ih v hv⟩

theorem eq_nil_or_snoc (w : List Bool) : w = [] ∨ ∃ (w' : List Bool) (b : Bool), w = w' ++ [b] := by
  rcases List.eq_nil_or_concat w with h | ⟨w', b, h⟩
  · exact Or.inl h
  · exact Or.inr ⟨w', b, by simpa using h⟩

/-! The envelope by induction -/

/-- Everything the induction proves at an integer `z`: the word values
have a greatest element, the three recurrence cases, and an attaining
greedy suffix. -/
def Good (τ : ℝ) (z : ℤ) : Prop :=
  IsGreatest (Set.range (wordValue τ (z : ℚ))) (H τ (z : ℚ)) ∧
  (padicValInt 3 (2 * z - 1) < 2 →
    H τ (z : ℚ) = (padicValInt 3 (z + 4) : ℝ) ∧
      padicValInt 3 (z + 4) = padicValInt 3 (2 * z - 1)) ∧
  (padicValInt 3 (2 * z - 1) = 2 →
    H τ (z : ℚ) = max (padicValInt 3 (z + 4) : ℝ)
      (2 - 3 * τ + H τ (4 * (2 * (z : ℚ) - 1) / 9))) ∧
  (3 ≤ padicValInt 3 (2 * z - 1) →
    H τ (z : ℚ) = max 2 (3 - 4 * τ + H τ (8 * (2 * (z : ℚ) - 1) / 27))) ∧
  ∃ (u : ℤ) (w : List Bool), IsGreedy w u z ∧ wordValue τ (z : ℚ) w = H τ (z : ℚ)

theorem branch (τ : ℝ) (b : Bool) (z G : ℤ) (hz : 4 ≤ z) (hG4 : 4 ≤ G) (hgs : GStep b z G)
    (hgood : Good τ G) :
    (∀ w' : List Bool, wordValue τ (z : ℚ) (w' ++ [b]) ≤
      (depth b : ℝ) - τ * ((depth b : ℝ) + 1) + H τ (G : ℚ)) ∧
    ∃ (u' : ℤ) (w : List Bool), IsGreedy w u' z ∧
      wordValue τ (z : ℚ) w = (depth b : ℝ) - τ * ((depth b : ℝ) + 1) + H τ (G : ℚ) := by
  have hf := gstep_f b z G hz hgs
  have hne : ∀ w : List Bool, (G : ℚ) - centre w ≠ 0 := by
    intro w
    have := centre_le w
    have : (4 : ℚ) ≤ G := by exact_mod_cast hG4
    intro h
    linarith
  refine ⟨fun w' => ?_, ?_⟩
  · rw [wordValue_snoc τ b w' G z hf (hne w')]
    have := hgood.1.2 ⟨w', rfl⟩
    linarith
  · obtain ⟨u', w', hg, hw'⟩ := hgood.2.2.2.2
    refine ⟨u', w' ++ [b], isGreedy_snoc w' b u' G z hg hgs, ?_⟩
    rw [wordValue_snoc τ b w' G z hf (hne w'), hw']

theorem good (τ : ℝ) (hτ : 0 ≤ τ) (n : ℕ) : ∀ z : ℤ, z.toNat = n → 4 ≤ z → Good τ z := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro z hn hz
  obtain ⟨hA1, hA2, hA3⟩ := valuation_relations z hz
  obtain ⟨r1, r2, r3⟩ := padicValInt_three_ge (2 * z - 1) (by omega)
  have hbranch : ∀ (b : Bool) (G : ℤ), GStep b z G → 4 ≤ G → G < z → _ :=
    fun b G hgs h4 hlt => branch τ b z G hz h4 hgs (ih G.toNat (by omega) G rfl h4)
  by_cases h1 : padicValInt 3 (2 * z - 1) < 2
  · -- r < 2: only the empty word matters
    have hAr := hA1 h1
    have hG : IsGreatest (Set.range (wordValue τ (z : ℚ))) (padicValInt 3 (z + 4) : ℝ) := by
      refine ⟨⟨[], wordValue_nil τ z⟩, ?_⟩
      rintro _ ⟨w, rfl⟩
      rcases eq_nil_or_snoc w with rfl | ⟨w', b, rfl⟩
      · rw [wordValue_nil]
      · have := wordValue_snoc_le τ hτ z hz b w' (by rcases depth_cases b with h | h <;> omega)
        rw [hAr]
        exact this
    have hH : H τ (z : ℚ) = (padicValInt 3 (z + 4) : ℝ) := hG.csSup_eq
    refine ⟨hH ▸ hG, fun _ => ⟨hH, hAr⟩, fun h => by omega, fun h => by omega,
      z, [], rfl, ?_⟩
    rw [wordValue_nil, hH]
  by_cases h2 : padicValInt 3 (2 * z - 1) = 2
  · -- r = 2: the depth-two inverse
    obtain ⟨u, hu9, huq⟩ := exists_u2 z (r2.1 (by omega))
    have hu4 : 4 ≤ u := by have := r2.1 (by omega); omega
    have hlt : u < z := by omega
    have hgs : GStep false z u := Or.inl ⟨rfl, h2, huq⟩
    obtain ⟨hb1, hb2⟩ := hbranch false u hgs hu4 hlt
    have e2 : (depth false : ℝ) = 2 := by norm_num [depth]
    rw [e2] at hb1 hb2
    have hA2' : 2 ≤ padicValInt 3 (z + 4) := hA2 (by omega)
    have hA2r : (2 : ℝ) ≤ (padicValInt 3 (z + 4) : ℝ) := by exact_mod_cast hA2'
    have hG : IsGreatest (Set.range (wordValue τ (z : ℚ)))
        (max (padicValInt 3 (z + 4) : ℝ) (2 - τ * (2 + 1) + H τ (u : ℚ))) := by
      constructor
      · rcases le_total (2 - τ * (2 + 1) + H τ (u : ℚ)) (padicValInt 3 (z + 4) : ℝ) with hle | hle
        · rw [max_eq_left hle]
          exact ⟨[], wordValue_nil τ z⟩
        · rw [max_eq_right hle]
          obtain ⟨u', w, -, hw⟩ := hb2
          exact ⟨w, hw⟩
      · rintro _ ⟨w, rfl⟩
        rcases eq_nil_or_snoc w with rfl | ⟨w', b, rfl⟩
        · rw [wordValue_nil]; exact le_max_left _ _
        · cases b
          · exact le_trans (hb1 w') (le_max_right _ _)
          · have := wordValue_snoc_le τ hτ z hz true w' (by simp [depth]; omega)
            rw [h2] at this
            refine le_trans this (le_trans ?_ (le_max_left _ _))
            exact_mod_cast hA2r
    have hH : H τ (z : ℚ) = max (padicValInt 3 (z + 4) : ℝ)
        (2 - τ * (2 + 1) + H τ (u : ℚ)) := hG.csSup_eq
    have hHu : H τ (4 * (2 * (z : ℚ) - 1) / 9) = H τ (u : ℚ) := by rw [huq]
    refine ⟨hH ▸ hG, fun h => by omega, fun _ => ?_, fun h => by omega, ?_⟩
    · rw [hHu, hH]; congr 2; ring
    · rcases le_total (2 - τ * (2 + 1) + H τ (u : ℚ)) (padicValInt 3 (z + 4) : ℝ) with hle | hle
      · refine ⟨z, [], rfl, ?_⟩
        rw [wordValue_nil, hH, max_eq_left hle]
      · obtain ⟨u', w, hg, hw⟩ := hb2
        refine ⟨u', w, hg, ?_⟩
        rw [hw, hH, max_eq_right hle]
  · -- r ≥ 3: both inverses are integral
    have h3 : 3 ≤ padicValInt 3 (2 * z - 1) := by omega
    have hA3' := hA3 h3
    have h27 := r3.1 h3
    obtain ⟨u3, hu39, hu3q⟩ := exists_u3 z h27
    obtain ⟨u2, hu29, hu2q⟩ := exists_u2 z (by omega)
    have hu34 : 4 ≤ u3 := by omega
    have hlt : u3 < z := by omega
    have hgs : GStep true z u3 := Or.inr ⟨rfl, h3, hu3q⟩
    obtain ⟨hb1, hb2⟩ := hbranch true u3 hgs hu34 hlt
    have e3 : (depth true : ℝ) = 3 := by norm_num [depth]
    rw [e3] at hb1 hb2
    have hG : IsGreatest (Set.range (wordValue τ (z : ℚ)))
        (max 2 (3 - τ * (3 + 1) + H τ (u3 : ℚ))) := by
      constructor
      · rcases le_total (3 - τ * (3 + 1) + H τ (u3 : ℚ)) 2 with hle | hle
        · rw [max_eq_left hle]
          refine ⟨[], ?_⟩
          rw [wordValue_nil, hA3']
          norm_num
        · rw [max_eq_right hle]
          obtain ⟨u', w, -, hw⟩ := hb2
          exact ⟨w, hw⟩
      · rintro _ ⟨w, rfl⟩
        rcases eq_nil_or_snoc w with rfl | ⟨w', b, rfl⟩
        · rw [wordValue_nil, hA3']; norm_num
        · cases b
          · have hz2 : wordValue τ (z : ℚ) (w' ++ [false]) =
                (depth false : ℝ) - τ * ((depth false : ℝ) + 1) + wordValue τ (u2 : ℚ) w' := by
              refine wordValue_snoc τ false w' (u2 : ℚ) (z : ℚ) ?_ ?_
              · have : (9 * (u2 : ℚ)) = 4 * (2 * z - 1) := by exact_mod_cast hu29
                simp only [f, depth]
                push_cast
                linarith
              · have := centre_le w'
                have : (4 : ℚ) ≤ u2 := by exact_mod_cast (show 4 ≤ u2 by omega)
                intro h; linarith
            have h0 := wordValue_le_zero τ hτ u2 (by omega) w'
            have e2 : (depth false : ℝ) = 2 := by norm_num [depth]
            rw [hz2, e2]
            refine le_trans ?_ (le_max_left _ _)
            nlinarith
          · exact le_trans (hb1 w') (le_max_right _ _)
    have hH : H τ (z : ℚ) = max 2 (3 - τ * (3 + 1) + H τ (u3 : ℚ)) := hG.csSup_eq
    have hHu : H τ (8 * (2 * (z : ℚ) - 1) / 27) = H τ (u3 : ℚ) := by rw [hu3q]
    refine ⟨hH ▸ hG, fun h => by omega, fun h => by omega, fun _ => ?_, ?_⟩
    · rw [hHu, hH]; congr 2; ring
    · rcases le_total (3 - τ * (3 + 1) + H τ (u3 : ℚ)) 2 with hle | hle
      · refine ⟨z, [], rfl, ?_⟩
        rw [wordValue_nil, hH, max_eq_left hle, hA3']
        norm_num
      · obtain ⟨u', w, hg, hw⟩ := hb2
        refine ⟨u', w, hg, ?_⟩
        rw [hw, hH, max_eq_right hle]

theorem good' (τ : ℝ) (hτ : 0 ≤ τ) (z : ℤ) (hz : 4 ≤ z) : Good τ z :=
  good τ hτ z.toNat z rfl hz

theorem padicValInt_nine : padicValInt 3 9 = 2 := by
  obtain ⟨-, h2, h3⟩ := padicValInt_three_ge 9 (by norm_num)
  have a : (9 : ℤ) ∣ 9 := dvd_rfl
  have b : ¬ (27 : ℤ) ∣ 9 := by norm_num
  have := h2.2 a
  have := mt h3.1 b
  omega

theorem finiteAttained_proof (τ : ℝ) (hτ : 0 ≤ τ) : finiteAttained τ := by
  intro z hz
  have g := good' τ hτ z hz
  obtain ⟨u, w, -, hw⟩ := g.2.2.2.2
  exact ⟨⟨_, g.1.2⟩, w, hw⟩

theorem recurrence_proof (τ : ℝ) (hτ : 0 ≤ τ) : recurrence τ := by
  intro z hz
  have g := good' τ hτ z hz
  exact ⟨g.2.1, g.2.2.1, g.2.2.2.1⟩

theorem blockInequality_proof (τ : ℝ) (hτ : 0 ≤ τ) : blockInequality τ := by
  rintro z d ⟨y, hy, hy4, hy2⟩ hd ⟨y', hy', hy'4, -⟩
  have hyz : y = z := by exact_mod_cast hy
  subst hyz
  obtain ⟨b, hb⟩ : ∃ b : Bool, depth b = d := by
    rcases hy2 with h | h
    · exact ⟨false, by simp [depth]; omega⟩
    · exact ⟨true, by simp [depth]; omega⟩
  subst hb
  have g := good' τ hτ y hy4
  obtain ⟨u, w, -, hw⟩ := g.2.2.2.2
  have hne : (y : ℚ) - centre w ≠ 0 := by
    have := centre_le w
    have : (4 : ℚ) ≤ y := by exact_mod_cast hy4
    intro h; linarith
  have h1 := wordValue_snoc τ b w (y : ℚ) (f (depth b) (y : ℚ)) rfl hne
  have h2 : wordValue τ (f (depth b) (y : ℚ)) (w ++ [b]) ≤ H τ (f (depth b) (y : ℚ)) := by
    rw [← hy']
    exact (good' τ hτ y' hy'4).1.2 ⟨w ++ [b], by rw [hy']⟩
  rw [h1, hw] at h2
  linarith

/-! Greedy suffixes -/

theorem wordValue_greedy (τ : ℝ) (w : List Bool) (u z : ℤ) (hz : 4 ≤ z) (hg : IsGreedy w u z) :
    wordValue τ (z : ℚ) w =
      (oddCount w : ℝ) + (padicValInt 3 (u + 4) : ℝ) - τ * (timeCost w : ℝ) := by
  have hu4 := isGreedy_ge w u z hg hz
  have hfw := isGreedy_fWord w u z hg hz
  have h1 : (z : ℚ) - centre w = 3 ^ oddCount w / 2 ^ timeCost w * ((u + 4 : ℤ) : ℚ) := by
    rw [← hfw, centre, fWord_sub]
    push_cast
    ring
  have h2 : padicValRat 3 ((z : ℚ) - centre w) = oddCount w + padicValInt 3 (u + 4) := by
    rw [h1, padicValRat.mul (by positivity) (by exact_mod_cast (show u + 4 ≠ 0 by omega)),
      padicValRat_slope, padicValRat.of_int]
  unfold wordValue
  rw [h2]
  push_cast
  ring

theorem height_bound (τ : ℝ) (w : List Bool) (u z : ℤ) (hz : 4 ≤ z) (hg : IsGreedy w u z) :
    (oddCount w : ℝ) + (padicValInt 3 (u + 4) : ℝ) - τ * (timeCost w : ℝ) ≤
      Real.logb 3 (2 * (z : ℝ)) + (Real.logb 3 2 - τ) * (timeCost w : ℝ) := by
  have hu4 := isGreedy_ge w u z hg hz
  have hfw := isGreedy_fWord w u z hg hz
  have hv : (3 : ℝ) ^ padicValInt 3 (u + 4) ≤ (u : ℝ) + 4 := by
    have := Int.le_of_dvd (by omega) ((padicValInt_ge_iff (u + 4) (by omega) _).1 le_rfl)
    exact_mod_cast this
  have hz' : (3 : ℝ) ^ oddCount w * u ≤ 2 ^ timeCost w * z := by
    have h := fWord_ge w (u : ℚ)
    rw [hfw, div_mul_eq_mul_div, div_le_iff₀ (by positivity)] at h
    exact_mod_cast (by linarith : (3 : ℚ) ^ oddCount w * u ≤ 2 ^ timeCost w * z)
  have hu4' : (4 : ℝ) ≤ u := by exact_mod_cast hu4
  have hz4' : (4 : ℝ) ≤ z := by exact_mod_cast hz
  have h3 : (3 : ℝ) ^ (oddCount w + padicValInt 3 (u + 4)) ≤ 2 * (z : ℝ) * 2 ^ timeCost w := by
    have hO : (0 : ℝ) ≤ 3 ^ oddCount w := by positivity
    rw [pow_add]
    calc (3 : ℝ) ^ oddCount w * 3 ^ padicValInt 3 (u + 4)
        ≤ 3 ^ oddCount w * ((u : ℝ) + 4) := mul_le_mul_of_nonneg_left hv hO
      _ ≤ 3 ^ oddCount w * (2 * u) := mul_le_mul_of_nonneg_left (by linarith) hO
      _ ≤ 2 * (z : ℝ) * 2 ^ timeCost w := by nlinarith
  have h4 := Real.logb_le_logb_of_le (b := 3) (by norm_num) (by positivity) h3
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)] at h4
  push_cast at h4
  nlinarith

theorem greedySuffix_proof (τ : ℝ) (hτ : 0 ≤ τ) : greedySuffix τ := by
  refine ⟨fun z hz => ?_, fun z u w hz hg hatt => ?_⟩
  · obtain ⟨u, w, hg, hw⟩ := (good' τ hτ z hz).2.2.2.2
    exact ⟨u, w, hg, hw⟩
  · have h1 := wordValue_greedy τ w u z hz hg
    refine ⟨by rw [← hatt, h1], ?_⟩
    rw [← hatt, h1]
    exact height_bound τ w u z hz hg

/-! The complete greedy past at `tau = 0` -/

theorem A_le_H (τ : ℝ) (hτ : 0 ≤ τ) (z : ℤ) (hz : 4 ≤ z) :
    (padicValInt 3 (z + 4) : ℝ) ≤ H τ (z : ℚ) := by
  have := (good' τ hτ z hz).1.2 ⟨[], rfl⟩
  rwa [wordValue_nil] at this

theorem H0_step (b : Bool) (v u : ℤ) (hv : 4 ≤ v) (hs : GStep b v u) :
    H 0 (v : ℚ) = (depth b : ℝ) + H 0 (u : ℚ) := by
  have hu4 := (gstep_bounds b v u hv hs).1
  have gv := good' 0 le_rfl v hv
  have hAu := A_le_H 0 le_rfl u hu4
  have hu0 : (0 : ℝ) ≤ H 0 (u : ℚ) := le_trans (by positivity) hAu
  have hint := gstep_int b v u hv hs
  rcases hs with ⟨rfl, hr, hq⟩ | ⟨rfl, hr, hq⟩
  · obtain ⟨-, h9, -⟩ := hint.resolve_right (by simp)
    have hrec := gv.2.2.1 hr
    have hHu : H 0 (4 * (2 * (v : ℚ) - 1) / 9) = H 0 (u : ℚ) := by rw [hq]
    have hA : padicValInt 3 (v + 4) = 2 + padicValInt 3 (u + 4) := by
      have e : 9 * (u + 4) = 8 * (v + 4) := by omega
      have h8 : padicValInt 3 8 = 0 := padicValInt.eq_zero_of_not_dvd (by norm_num)
      have := congrArg (padicValInt 3) e
      rw [padicValInt.mul (by norm_num) (by omega), padicValInt.mul (by norm_num) (by omega),
        padicValInt_nine, h8] at this
      omega
    rw [hrec, hHu]
    have h2 : (padicValInt 3 (v + 4) : ℝ) ≤ 2 + H 0 (u : ℚ) := by
      rw [hA]; push_cast; linarith
    have e2 : (depth false : ℝ) = 2 := by norm_num [depth]
    rw [max_eq_right (by linarith), e2]
    ring
  · have hrec := gv.2.2.2.1 hr
    have hHu : H 0 (8 * (2 * (v : ℚ) - 1) / 27) = H 0 (u : ℚ) := by rw [hq]
    have hA := (valuation_relations v hv).2.2 hr
    rw [hrec, hHu]
    have e3 : (depth true : ℝ) = 3 := by norm_num [depth]
    rw [max_eq_right (by linarith), e3]
    ring

theorem H0_chain (w : List Bool) (R z : ℤ) (hg : IsGreedy w R z) (hz : 4 ≤ z) :
    H 0 (z : ℚ) = (oddCount w : ℝ) + H 0 (R : ℚ) := by
  induction w generalizing R with
  | nil => simp only [IsGreedy] at hg; subst hg; simp [oddCount]
  | cons b w ih =>
    obtain ⟨v, hs, hv⟩ := hg
    rw [ih v hv, H0_step b v R (isGreedy_ge w v z hv hz) hs, oddCount_cons]
    push_cast
    ring

theorem exists_past (n : ℕ) : ∀ z : ℤ, z.toNat = n → 4 ≤ z →
    ∃ (R : ℤ) (w : List Bool), IsGreedy w R z ∧ padicValInt 3 (2 * R - 1) < 2 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro z hn hz
  obtain ⟨-, r2, r3⟩ := padicValInt_three_ge (2 * z - 1) (by omega)
  by_cases h1 : padicValInt 3 (2 * z - 1) < 2
  · exact ⟨z, [], rfl, h1⟩
  by_cases h2 : padicValInt 3 (2 * z - 1) = 2
  · obtain ⟨u, hu9, huq⟩ := exists_u2 z (r2.1 (by omega))
    have hs : GStep false z u := Or.inl ⟨rfl, h2, huq⟩
    obtain ⟨hu4, hlt⟩ := gstep_bounds false z u hz hs
    obtain ⟨R, w, hg, hR⟩ := ih u.toNat (by omega) u rfl hu4
    exact ⟨R, w ++ [false], isGreedy_snoc w false R u z hg hs, hR⟩
  · have h3 : 3 ≤ padicValInt 3 (2 * z - 1) := by omega
    obtain ⟨u, hu9, huq⟩ := exists_u3 z (r3.1 h3)
    have hs : GStep true z u := Or.inr ⟨rfl, h3, huq⟩
    obtain ⟨hu4, hlt⟩ := gstep_bounds true z u hz hs
    obtain ⟨R, w, hg, hR⟩ := ih u.toNat (by omega) u rfl hu4
    exact ⟨R, w ++ [true], isGreedy_snoc w true R u z hg hs, hR⟩

theorem completePast_proof : completePast := by
  intro z hz
  refine ⟨exists_past z.toNat z rfl hz, fun R w hg hr => ⟨by omega, ?_⟩⟩
  have hR4 := isGreedy_ge w R z hg hz
  rw [H0_chain w R z hg hz, ((good' 0 le_rfl R hR4).2.1 hr).1, ((good' 0 le_rfl R hR4).2.1 hr).2]

theorem claim : statement :=
  ⟨fun τ hτ => ⟨finiteAttained_proof τ hτ, recurrence_proof τ hτ, blockInequality_proof τ hτ,
    greedySuffix_proof τ hτ⟩, completePast_proof⟩

end Collatz.L4762
