/-
Collatz/ModelsComputation/L5843_AffineCountDecoder/Proof.lean -- proof of
claim L5843.

Wiki claim: wiki/theory/models_computation/L5843_affine_count_decoder (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Offsets: every word has the form `(3^a v - D)/2^b` with the integer
  offset `offset w ≥ 0` (`form_offset`), computed from the end by
  `offset (o :: t) = 2 offset t`, `offset (u :: t) = offset (p :: t) =
  4 offset t + 3^a(t)`; a form determines the counts and the offset
  (`form_data`).
* The decoder: `decode` accepts exactly the words of a given form
  (`decode_eq_some_iff`), by first-letter peeling and induction on the
  rank `b`; uniqueness and existence follow.
* Odd tails: from a state `N/2^e` with `N` odd and `e ≥ 1` every forward
  word stays of this shape with the exponent raised by its binary count
  (`evalF_odd`); so forward words never return to an integer.
* Zero heads: the inverse chain of a head is the forward chain of its
  reverse; a first-zero head reverses to a word starting with `u` or `p`,
  whose image of `0` has odd numerator and denominator exponent `b`.
* Cycle heads: the forward word from `2` is analysed by its first
  letters (`2 -> 3` by `o`, `3 -> 2` by `u`, every other first letter
  leaves the integers for good), giving `d ≤ b ≤ d + 2`.
-/
import Collatz.ModelsComputation.L5843_AffineCountDecoder.Statement

namespace Collatz.L5843

/-! ### Offsets and forms -/

/-- The offset of a word, computed from its last letter. -/
def offset : List Letter → ℤ
  | [] => 0
  | .o :: t => 2 * offset t
  | .u :: t => 4 * offset t + 3 ^ countA t
  | .p :: t => 4 * offset t + 3 ^ countA t

theorem countA_nil : countA [] = 0 := rfl
theorem countB_nil : countB [] = 0 := rfl

theorem countA_cons (l : Letter) (t : List Letter) :
    countA (l :: t) = ternary l + countA t := by
  simp [countA]

theorem countB_cons (l : Letter) (t : List Letter) :
    countB (l :: t) = binary l + countB t := by
  simp [countB]

theorem countA_le (w : List Letter) : countA w ≤ countB w := by
  induction w with
  | nil => simp [countA_nil, countB_nil]
  | cons l t ih =>
    rw [countA_cons, countB_cons]
    cases l <;> simp [ternary, binary] <;> omega

theorem form_offset (w : List Letter) :
    Form w (countA w) (countB w) (offset w) ∧ 0 ≤ offset w := by
  induction w with
  | nil =>
    refine ⟨⟨rfl, rfl, ?_⟩, le_rfl⟩
    intro v
    simp [evalF, offset, countA_nil, countB_nil]
  | cons l t ih =>
    obtain ⟨⟨-, -, hf⟩, hnn⟩ := ih
    have h3 : (0 : ℤ) < 3 ^ countA t := by positivity
    cases l with
    | o =>
      refine ⟨⟨rfl, rfl, ?_⟩, by simp [offset]; omega⟩
      intro v
      simp only [evalF, fwd, hf, countA_cons, countB_cons, ternary, binary, offset]
      push_cast
      field_simp
      ring
    | u =>
      refine ⟨⟨rfl, rfl, ?_⟩, by simp [offset]; omega⟩
      intro v
      simp only [evalF, fwd, hf, countA_cons, countB_cons, ternary, binary, offset]
      push_cast
      field_simp
      ring
    | p =>
      refine ⟨⟨rfl, rfl, ?_⟩, by simp [offset]; omega⟩
      intro v
      simp only [evalF, fwd, hf, countA_cons, countB_cons, ternary, binary, offset]
      push_cast
      field_simp
      ring

theorem form_data {w : List Letter} {a b : ℕ} {D : ℤ} (h : Form w a b D) :
    a = countA w ∧ b = countB w ∧ D = offset w := by
  obtain ⟨ha, hb, hf⟩ := h
  subst ha hb
  have h0 := hf 0
  have h1 := (form_offset w).1.2.2 0
  rw [h0] at h1
  refine ⟨rfl, rfl, ?_⟩
  have : (D : ℚ) = offset w := by
    have hp : (0 : ℚ) < 2 ^ countB w := by positivity
    field_simp at h1
    linarith
  exact_mod_cast this


/-! ### The decoder -/

theorem decode_zero (D : ℤ) (a : ℕ) :
    decode D 0 a = if D = 0 ∧ a = 0 then some [] else none := by
  rw [decode]

theorem decode_neg {D : ℤ} (hD : D < 0) (b a : ℕ) : decode D (b + 1) a = none := by
  rw [decode.eq_def]
  simp [hD]

theorem decode_even {D : ℤ} (hD : 0 ≤ D) (he : D % 2 = 0) (b a : ℕ) :
    decode D (b + 1) (a + 1) = (decode (D / 2) b a).map (Letter.o :: ·) := by
  rw [decode.eq_def]
  simp [not_lt.mpr hD, he]

theorem decode_even_zero {D : ℤ} (hD : 0 ≤ D) (he : D % 2 = 0) (b : ℕ) :
    decode D (b + 1) 0 = none := by
  rw [decode.eq_def]
  simp [not_lt.mpr hD, he]

theorem decode_p {D : ℤ} (hD : 0 ≤ D) (ho : D % 2 ≠ 0) (b a : ℕ)
    (h4 : (D - 3 ^ a) % 4 = 0) :
    decode D (b + 2) a = (decode ((D - 3 ^ a) / 4) b a).map (Letter.p :: ·) := by
  show decode D (b + 1 + 1) a = _
  rw [decode.eq_def]
  simp [not_lt.mpr hD, ho, h4]

theorem decode_u {D : ℤ} (hD : 0 ≤ D) (ho : D % 2 ≠ 0) (b a : ℕ)
    (h4 : (D - 3 ^ (a + 1)) % 4 ≠ 0) (h4' : (D - 3 ^ a) % 4 = 0) :
    decode D (b + 2) (a + 1) =
      (decode ((D - 3 ^ a) / 4) b a).map (Letter.u :: ·) := by
  show decode D (b + 1 + 1) (a + 1) = _
  rw [decode.eq_def]
  simp [not_lt.mpr hD, ho, h4, h4']

theorem decode_of_form (w : List Letter) :
    decode (offset w) (countB w) (countA w) = some w := by
  induction w with
  | nil => simp [offset, countA_nil, countB_nil, decode_zero]
  | cons l t ih =>
    have hnn := (form_offset t).2
    have h3 : (0 : ℤ) < 3 ^ countA t := by positivity
    have hodd : (3 : ℤ) ^ countA t % 2 = 1 := by
      have : Odd ((3 : ℤ) ^ countA t) := Odd.pow (by decide)
      exact Int.odd_iff.mp this
    cases l with
    | o =>
      rw [countA_cons, countB_cons]
      simp only [offset, ternary, binary]
      rw [add_comm 1 (countB t), add_comm 1 (countA t),
        decode_even (by omega) (by omega)]
      have : 2 * offset t / 2 = offset t := by omega
      rw [this, ih]
      rfl
    | u =>
      rw [countA_cons, countB_cons]
      simp only [offset, ternary, binary]
      have h4 : (4 * offset t + 3 ^ countA t - 3 ^ (countA t + 1)) % 4 ≠ 0 := by
        rw [pow_succ]; omega
      have h4' : (4 * offset t + 3 ^ countA t - 3 ^ countA t) % 4 = 0 := by omega
      rw [add_comm 2 (countB t), add_comm 1 (countA t),
        decode_u (by omega) (by omega) _ _ h4 h4']
      have : (4 * offset t + 3 ^ countA t - 3 ^ countA t) / 4 = offset t := by omega
      rw [this, ih]
      rfl
    | p =>
      rw [countA_cons, countB_cons]
      simp only [offset, ternary, binary]
      have h4 : (4 * offset t + 3 ^ countA t - 3 ^ (0 + countA t)) % 4 = 0 := by
        rw [zero_add]; omega
      rw [add_comm 2 (countB t), zero_add,
        decode_p (by omega) (by omega) _ _ (by rw [zero_add] at h4; exact h4)]
      have : (4 * offset t + 3 ^ countA t - 3 ^ countA t) / 4 = offset t := by omega
      rw [this, ih]
      rfl


theorem form_cons_o {t : List Letter} {a b : ℕ} {D : ℤ} (h : Form t a b D) :
    Form (Letter.o :: t) (a + 1) (b + 1) (2 * D) := by
  obtain ⟨rfl, rfl, rfl⟩ := form_data h
  have := (form_offset (Letter.o :: t)).1
  rwa [countA_cons, countB_cons, add_comm (ternary _), add_comm (binary _)] at this

theorem form_cons_u {t : List Letter} {a b : ℕ} {D : ℤ} (h : Form t a b D) :
    Form (Letter.u :: t) (a + 1) (b + 2) (4 * D + 3 ^ a) := by
  obtain ⟨rfl, rfl, rfl⟩ := form_data h
  have := (form_offset (Letter.u :: t)).1
  rwa [countA_cons, countB_cons, add_comm (ternary _), add_comm (binary _)] at this

theorem form_cons_p {t : List Letter} {a b : ℕ} {D : ℤ} (h : Form t a b D) :
    Form (Letter.p :: t) a (b + 2) (4 * D + 3 ^ a) := by
  obtain ⟨rfl, rfl, rfl⟩ := form_data h
  have := (form_offset (Letter.p :: t)).1
  rw [countA_cons, countB_cons] at this
  simp only [ternary, binary, zero_add] at this
  rwa [add_comm 2] at this

theorem decode_odd_one {D : ℤ} (hD : 0 ≤ D) (ho : D % 2 ≠ 0) (a : ℕ) :
    decode D 1 a = none := by
  rw [decode.eq_def]
  simp [not_lt.mpr hD, ho]

theorem form_of_decode (b : ℕ) :
    ∀ (D : ℤ) (a : ℕ) (w : List Letter), decode D b a = some w → Form w a b D := by
  induction b using Nat.strong_induction_on with
  | _ b ih =>
    intro D a w hw
    match b with
    | 0 =>
      rw [decode_zero] at hw
      split_ifs at hw with h
      obtain ⟨rfl, rfl⟩ := h
      cases hw
      exact (form_offset []).1
    | b + 1 =>
      by_cases hD : D < 0
      · rw [decode_neg hD] at hw; cases hw
      rw [not_lt] at hD
      by_cases he : D % 2 = 0
      · cases a with
        | zero => rw [decode_even_zero hD he] at hw; cases hw
        | succ a =>
          rw [decode_even hD he] at hw
          cases hd : decode (D / 2) b a with
          | none => rw [hd] at hw; cases hw
          | some t =>
            rw [hd] at hw
            cases hw
            have := form_cons_o (ih b (by omega) _ _ _ hd)
            have e : 2 * (D / 2) = D := by omega
            rwa [e] at this
      · match b with
        | 0 => rw [decode_odd_one hD he] at hw; cases hw
        | b' + 1 =>
          by_cases h4 : (D - 3 ^ a) % 4 = 0
          · rw [decode_p hD he _ _ h4] at hw
            cases hd : decode ((D - 3 ^ a) / 4) b' a with
            | none => rw [hd] at hw; cases hw
            | some t =>
              rw [hd] at hw
              cases hw
              have := form_cons_p (ih b' (by omega) _ _ _ hd)
              have e : 4 * ((D - 3 ^ a) / 4) + 3 ^ a = D := by omega
              rwa [e] at this
          · cases a with
            | zero =>
              rw [pow_zero] at h4
              rw [decode.eq_def] at hw
              simp [not_lt.mpr hD, he, h4] at hw
            | succ a =>
              by_cases h4' : (D - 3 ^ a) % 4 = 0
              · rw [decode_u hD he _ _ h4 h4'] at hw
                cases hd : decode ((D - 3 ^ a) / 4) b' a with
                | none => rw [hd] at hw; cases hw
                | some t =>
                  rw [hd] at hw
                  cases hw
                  have := form_cons_u (ih b' (by omega) _ _ _ hd)
                  have e : 4 * ((D - 3 ^ a) / 4) + 3 ^ a = D := by omega
                  rwa [e] at this
              · rw [decode.eq_def] at hw
                simp [not_lt.mpr hD, he, h4, h4'] at hw

theorem decode_eq_some_iff (D : ℤ) (b a : ℕ) (w : List Letter) :
    decode D b a = some w ↔ Form w a b D := by
  refine ⟨form_of_decode b D a w, fun h => ?_⟩
  obtain ⟨rfl, rfl, rfl⟩ := form_data h
  exact decode_of_form w


/-! ### Reversal: inverse chains are forward chains -/

theorem evalF_append (u w : List Letter) (x : ℚ) :
    evalF (u ++ w) x = evalF w (evalF u x) := by
  induction u generalizing x with
  | nil => rfl
  | cons l t ih => exact ih _

theorem evalI_append (u w : List Letter) (x : ℚ) :
    evalI (u ++ w) x = evalI w (evalI u x) := by
  induction u generalizing x with
  | nil => rfl
  | cons l t ih => exact ih _

theorem inv_fwd (l : Letter) (x : ℚ) : inv l (fwd l x) = x := by
  cases l <;> simp only [inv, fwd] <;> ring

theorem fwd_inv (l : Letter) (x : ℚ) : fwd l (inv l x) = x := by
  cases l <;> simp only [inv, fwd] <;> ring

theorem evalI_reverse_evalF (w : List Letter) (x : ℚ) :
    evalI w.reverse (evalF w x) = x := by
  induction w generalizing x with
  | nil => rfl
  | cons l t ih =>
    rw [List.reverse_cons, evalI_append, evalF, ih]
    exact inv_fwd l x

theorem evalF_reverse_evalI (w : List Letter) (x : ℚ) :
    evalF w.reverse (evalI w x) = x := by
  induction w generalizing x with
  | nil => rfl
  | cons l t ih =>
    rw [List.reverse_cons, evalF_append, evalI, ih]
    exact fwd_inv l x

/-- The `i`-th state of the inverse chain of `g.reverse` from `evalF g s` is
the forward state of `g` after `length - i` letters. -/
theorem evalI_take_reverse (g : List Letter) (s : ℚ) (i : ℕ) :
    evalI (g.reverse.take i) (evalF g s) = evalF (g.take (g.length - i)) s := by
  rw [List.take_reverse]
  have h : evalF g s =
      evalF (g.drop (g.length - i)) (evalF (g.take (g.length - i)) s) := by
    rw [← evalF_append, List.take_append_drop]
  rw [h, evalI_reverse_evalF]

theorem countA_reverse (w : List Letter) : countA w.reverse = countA w := by
  simp [countA, List.map_reverse]

theorem countB_reverse (w : List Letter) : countB w.reverse = countB w := by
  simp [countB, List.map_reverse]

theorem charge_reverse (w : List Letter) : charge w.reverse = charge w := by
  simp [charge, countA_reverse, countB_reverse]

/-! ### Dyadic and odd-numerator states -/

theorem dyadic_fwd (l : Letter) {x : ℚ} (hx : Dyadic x) : Dyadic (fwd l x) := by
  obtain ⟨n, k, rfl⟩ := hx
  cases l with
  | o => exact ⟨3 * n, k + 1, by simp only [fwd]; push_cast; field_simp; ring⟩
  | u => exact ⟨3 * n - 2 ^ k, k + 2, by simp only [fwd]; push_cast; field_simp; ring⟩
  | p => exact ⟨n - 2 ^ k, k + 2, by simp only [fwd]; push_cast; field_simp; ring⟩

theorem dyadic_evalF (w : List Letter) {x : ℚ} (hx : Dyadic x) : Dyadic (evalF w x) := by
  induction w generalizing x with
  | nil => exact hx
  | cons l t ih => exact ih (dyadic_fwd l hx)

theorem evalF_odd (w : List Letter) (N : ℤ) (e : ℕ) (hN : Odd N) (he : 1 ≤ e) :
    ∃ N' : ℤ, Odd N' ∧ evalF w ((N : ℚ) / 2 ^ e) = (N' : ℚ) / 2 ^ (e + countB w) := by
  induction w generalizing N e with
  | nil => exact ⟨N, hN, by simp [evalF, countB_nil]⟩
  | cons l t ih =>
    have h2 : Even ((2 : ℤ) ^ e) := (Int.even_pow.mpr ⟨even_two, by omega⟩)
    cases l with
    | o =>
      obtain ⟨N', hN', h⟩ := ih (3 * N) (e + 1) (Odd.mul (by decide) hN) (by omega)
      refine ⟨N', hN', ?_⟩
      have : fwd Letter.o ((N : ℚ) / 2 ^ e) = ((3 * N : ℤ) : ℚ) / 2 ^ (e + 1) := by
        simp only [fwd]; push_cast; field_simp; ring
      rw [evalF, this, h, countB_cons]
      simp only [binary]
      congr 2; omega
    | u =>
      obtain ⟨N', hN', h⟩ := ih (3 * N - 2 ^ e) (e + 2)
        (by
          have : Odd (3 * N) := Odd.mul (by decide) hN
          exact Odd.sub_even this h2) (by omega)
      refine ⟨N', hN', ?_⟩
      have : fwd Letter.u ((N : ℚ) / 2 ^ e) = ((3 * N - 2 ^ e : ℤ) : ℚ) / 2 ^ (e + 2) := by
        simp only [fwd]; push_cast; field_simp; ring
      rw [evalF, this, h, countB_cons]
      simp only [binary]
      congr 2; omega
    | p =>
      obtain ⟨N', hN', h⟩ := ih (N - 2 ^ e) (e + 2)
        (Odd.sub_even hN h2) (by omega)
      refine ⟨N', hN', ?_⟩
      have : fwd Letter.p ((N : ℚ) / 2 ^ e) = ((N - 2 ^ e : ℤ) : ℚ) / 2 ^ (e + 2) := by
        simp only [fwd]; push_cast; field_simp; ring
      rw [evalF, this, h, countB_cons]
      simp only [binary]
      congr 2; omega

/-- An odd numerator over a positive power of two is not an integer. -/
theorem not_isInt_odd {N : ℤ} {e : ℕ} (hN : Odd N) (he : 1 ≤ e) :
    ¬ IsInt ((N : ℚ) / 2 ^ e) := by
  rintro ⟨m, hm⟩
  have hp : (0 : ℚ) < 2 ^ e := by positivity
  have h : (N : ℚ) = m * 2 ^ e := by
    field_simp at hm; linarith
  have h' : N = m * 2 ^ e := by exact_mod_cast h
  have : Even N := by
    rw [h']
    exact Even.mul_left (Int.even_pow.mpr ⟨even_two, by omega⟩) m
  exact (Int.not_even_iff_odd.mpr hN) this

/-- Two odd numerators over powers of two agree when the rationals do. -/
theorem odd_eq_unique {N N' : ℤ} {e e' : ℕ} (hN : Odd N) (hN' : Odd N')
    (h : (N : ℚ) / 2 ^ e = (N' : ℚ) / 2 ^ e') : e = e' ∧ N = N' := by
  have hz : N * 2 ^ e' = N' * 2 ^ e := by
    have hp : (0 : ℚ) < 2 ^ e := by positivity
    have hp' : (0 : ℚ) < 2 ^ e' := by positivity
    have h' : (N : ℚ) * 2 ^ e' = N' * 2 ^ e := by
      field_simp at h; linarith
    exact_mod_cast h'
  have key : ∀ {M M' : ℤ} {f f' : ℕ}, Odd M → Odd M' → f < f' →
      M * 2 ^ f' = M' * 2 ^ f → False := by
    intro M M' f f' hM hM' hf hz
    have : M * 2 ^ (f' - f) = M' := by
      have h2 : (2 : ℤ) ^ f' = 2 ^ f * 2 ^ (f' - f) := by
        rw [← pow_add]; congr 1; omega
      rw [h2] at hz
      have hp : (2 : ℤ) ^ f ≠ 0 := by positivity
      apply mul_right_cancel₀ hp
      linarith
    have hev : Even M' := by
      rw [← this]
      exact Even.mul_left (Int.even_pow.mpr ⟨even_two, by omega⟩) M
    exact (Int.not_even_iff_odd.mpr hM') hev
  have hee : e = e' := by
    rcases lt_trichotomy e e' with hlt | heq | hgt
    · exact (key hN hN' hlt hz).elim
    · exact heq
    · exact (key hN' hN hgt hz.symm).elim
  subst hee
  refine ⟨rfl, ?_⟩
  have hp : (2 : ℤ) ^ e ≠ 0 := by positivity
  exact mul_right_cancel₀ hp hz


/-! ### Zero heads -/

theorem fwd_zero {l : Letter} (hl : l ≠ Letter.o) : fwd l 0 = ((-1 : ℤ) : ℚ) / 2 ^ 2 := by
  cases l with
  | o => exact absurd rfl hl
  | u => simp only [fwd]; norm_num
  | p => simp only [fwd]; norm_num

theorem odd_neg_one : Odd (-1 : ℤ) := ⟨-1, by norm_num⟩

/-- The states of a forward word starting with `u` or `p` from `0` have odd
numerators over positive powers of two. -/
theorem zero_state_odd {l : Letter} (hl : l ≠ Letter.o) (rest : List Letter) (j : ℕ)
    (hj : 1 ≤ j) :
    ∃ (N : ℤ) (e : ℕ), Odd N ∧ 1 ≤ e ∧ evalF ((l :: rest).take j) 0 = (N : ℚ) / 2 ^ e := by
  obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
  obtain ⟨N', hN', h⟩ := evalF_odd (rest.take j') (-1) 2 odd_neg_one (by norm_num)
  refine ⟨N', 2 + countB (rest.take j'), hN', by omega, ?_⟩
  rw [List.take_succ_cons, evalF, fwd_zero hl, h]

theorem zero_word_odd {l : Letter} (hl : l ≠ Letter.o) (rest : List Letter) :
    ∃ N : ℤ, Odd N ∧
      evalF (l :: rest) 0 = (N : ℚ) / 2 ^ countB (l :: rest) := by
  obtain ⟨N', hN', h⟩ := evalF_odd rest (-1) 2 odd_neg_one (by norm_num)
  refine ⟨N', hN', ?_⟩
  rw [evalF, fwd_zero hl, h, countB_cons]
  cases l with
  | o => exact absurd rfl hl
  | u => simp only [binary]
  | p => simp only [binary]

theorem odd_ne_zero_rat {N : ℤ} (hN : Odd N) (e : ℕ) : (N : ℚ) / 2 ^ e ≠ 0 := by
  have : (N : ℚ) ≠ 0 := by
    have : N ≠ 0 := by
      rintro rfl; exact absurd hN (by decide)
    exact_mod_cast this
  positivity

theorem dyadic_odd (N : ℤ) (e : ℕ) : Dyadic ((N : ℚ) / 2 ^ e) := ⟨N, e, rfl⟩

theorem zero_head_forward {D : ℤ} {b : ℕ} (hD : Odd D) (hpos : 0 < D)
    (g : List Letter) (hz : IsZeroHead (-(D : ℚ) / 2 ^ b) g.reverse) :
    countB g = b ∧ countA g < b ∧ Form g (countA g) b D := by
  obtain ⟨-, h0, hne⟩ := hz
  set v : ℚ := -(D : ℚ) / 2 ^ b with hv
  have hg : evalF g 0 = v := by
    have := evalF_reverse_evalI g.reverse v
    rw [List.reverse_reverse, h0] at this
    exact this
  have hvneg : v ≠ 0 := by
    have : (D : ℚ) ≠ 0 := by exact_mod_cast hpos.ne'
    simp [hv, this]
  cases g with
  | nil =>
    exact absurd hg.symm (by simpa [evalF] using hvneg)
  | cons l rest =>
    have hl : l ≠ Letter.o := by
      rintro rfl
      have hlen : (rest.length + 1) - 1 < (Letter.o :: rest).reverse.length := by
        simp
      have := hne _ hlen
      rw [← hg, evalI_take_reverse] at this
      have e1 : (Letter.o :: rest).length - ((rest.length + 1) - 1) = 1 := by
        simp
      rw [e1] at this
      simp [evalF, fwd] at this
    obtain ⟨N', hN', hN'e⟩ := zero_word_odd hl rest
    rw [hN'e] at hg
    have hD' : Odd (-D) := by simpa using hD.neg
    obtain ⟨hbe, hDe⟩ := odd_eq_unique (N := -D) (N' := N') hD' hN'
      (by rw [hv] at hg; push_cast; rw [← hg])
    refine ⟨hbe.symm, ?_, ?_⟩
    · have h1 := countA_le rest
      rw [countA_cons, countB_cons] at *
      cases l with
      | o => exact absurd rfl hl
      | u => simp only [ternary, binary] at *; omega
      | p => simp only [ternary, binary] at *; omega
    · rw [hbe]
      have hf := (form_offset (l :: rest)).1
      have hoff : offset (l :: rest) = D := by
        have h1 := hf.2.2 0
        rw [hN'e] at h1
        have hp : (0 : ℚ) < 2 ^ countB (l :: rest) := by positivity
        have h2 : (N' : ℚ) = -(offset (l :: rest) : ℚ) := by
          field_simp at h1; linarith
        have h3 : N' = -offset (l :: rest) := by exact_mod_cast h2
        omega
      rw [← hoff]
      exact hf


theorem zero_head_backward {D : ℤ} {a b : ℕ} (hD : Odd D) (hb : 1 ≤ b) {w : List Letter}
    (hw : Form w a b D) : IsZeroHead (-(D : ℚ) / 2 ^ b) w.reverse := by
  obtain ⟨hA, hB, hf⟩ := hw
  have hv : evalF w 0 = -(D : ℚ) / 2 ^ b := by
    rw [hf 0]; ring
  have hoff : D = offset w := (form_data ⟨hA, hB, hf⟩).2.2
  cases w with
  | nil => simp [countB_nil] at hB; omega
  | cons l rest =>
    have hl : l ≠ Letter.o := by
      rintro rfl
      obtain ⟨k, hk⟩ := hD
      simp only [offset] at hoff
      omega
    have hlen : (l :: rest).reverse.length = (l :: rest).length := List.length_reverse
    refine ⟨?_, ?_, ?_⟩
    · intro i hi
      rw [← hv, evalI_take_reverse]
      by_cases h0 : (l :: rest).length - i = 0
      · rw [h0]; exact ⟨0, 0, by simp [evalF]⟩
      · obtain ⟨N, e, -, -, h⟩ := zero_state_odd hl rest ((l :: rest).length - i) (by omega)
        rw [h]; exact dyadic_odd N e
    · rw [← hv]; exact evalI_reverse_evalF _ _
    · intro i hi
      rw [← hv, evalI_take_reverse]
      obtain ⟨N, e, hN, -, h⟩ := zero_state_odd hl rest ((l :: rest).length - i)
        (by rw [hlen] at hi; omega)
      rw [h]; exact odd_ne_zero_rat hN e

theorem zero_spectrum (D : ℤ) (b : ℕ) (hD : Odd D) (hpos : 0 < D) (hb : 1 ≤ b) :
    (∀ H, IsZeroHead (-(D : ℚ) / 2 ^ b) H → countB H = b) ∧
      ∀ (a : ℕ) (H : List Letter),
        (IsZeroHead (-(D : ℚ) / 2 ^ b) H ∧ countA H = a) ↔
          (a < b ∧ ∃ w, decode D b a = some w ∧ H = w.reverse) := by
  refine ⟨?_, ?_⟩
  · intro H hH
    obtain ⟨g, rfl⟩ : ∃ g, H = g.reverse := ⟨H.reverse, by simp⟩
    rw [countB_reverse]
    exact (zero_head_forward hD hpos g hH).1
  · intro a H
    constructor
    · rintro ⟨hH, rfl⟩
      obtain ⟨g, rfl⟩ : ∃ g, H = g.reverse := ⟨H.reverse, by simp⟩
      obtain ⟨hB, hlt, hF⟩ := zero_head_forward hD hpos g hH
      rw [countA_reverse] at *
      exact ⟨hlt, g, (decode_eq_some_iff _ _ _ _).mpr hF, rfl⟩
    · rintro ⟨-, w, hdec, rfl⟩
      have hF := (decode_eq_some_iff _ _ _ _).mp hdec
      exact ⟨zero_head_backward hD hb hF, by rw [countA_reverse]; exact hF.1⟩


/-! ### Cycle heads -/

theorem reduced_int {A : ℤ} {d : ℕ} (hA : d = 0 ∨ Odd A) {m : ℤ}
    (h : (A : ℚ) / 2 ^ d = m) : d = 0 ∧ A = m := by
  have hp : (0 : ℚ) < 2 ^ d := by positivity
  have h1 : (A : ℚ) = m * 2 ^ d := by field_simp at h; linarith
  have h2 : A = m * 2 ^ d := by exact_mod_cast h1
  rcases hA with rfl | hodd
  · simp at h2; exact ⟨rfl, h2⟩
  · by_cases hd : d = 0
    · subst hd; simp at h2; exact ⟨rfl, h2⟩
    · exfalso
      have : Even A := by
        rw [h2]; exact Even.mul_left (Int.even_pow.mpr ⟨even_two, hd⟩) m
      exact (Int.not_even_iff_odd.mpr hodd) this

theorem reduced_eq {A N : ℤ} {d e : ℕ} (hA : d = 0 ∨ Odd A) (hN : Odd N) (he : 1 ≤ e)
    (h : (A : ℚ) / 2 ^ d = N / 2 ^ e) : d = e ∧ A = N := by
  rcases hA with rfl | hodd
  · exfalso
    apply not_isInt_odd hN he
    exact ⟨A, by rw [← h]; simp⟩
  · exact odd_eq_unique hodd hN h

theorem reduced_le {A : ℤ} {d : ℕ} (hA : d = 0 ∨ Odd A) {M : ℤ} {b : ℕ}
    (h : (A : ℚ) / 2 ^ d = M / 2 ^ b) : d ≤ b := by
  by_contra hlt
  rw [not_le] at hlt
  have hp : (0 : ℚ) < 2 ^ d := by positivity
  have hp' : (0 : ℚ) < 2 ^ b := by positivity
  have h1 : (A : ℚ) * 2 ^ b = M * 2 ^ d := by field_simp at h; linarith
  have h2 : A * 2 ^ b = M * 2 ^ d := by exact_mod_cast h1
  have h3 : A = M * 2 ^ (d - b) := by
    have h4 : (2 : ℤ) ^ d = 2 ^ b * 2 ^ (d - b) := by
      rw [← pow_add]; congr 1; omega
    rw [h4] at h2
    have hp2 : (2 : ℤ) ^ b ≠ 0 := by positivity
    apply mul_right_cancel₀ hp2
    linarith
  rcases hA with rfl | hodd
  · omega
  · have : Even A := by
      rw [h3]; exact Even.mul_left (Int.even_pow.mpr ⟨even_two, by omega⟩) M
    exact (Int.not_even_iff_odd.mpr hodd) this

theorem evalF_two (g : List Letter) :
    evalF g 2 = ((2 * 3 ^ countA g - offset g : ℤ) : ℚ) / 2 ^ countB g := by
  have hf := (form_offset g).1.2.2 2
  rw [hf]; push_cast; ring

theorem reduced_head_le {A : ℤ} {d : ℕ} (hA : d = 0 ∨ Odd A) {g : List Letter}
    (h : evalF g 2 = (A : ℚ) / 2 ^ d) : d ≤ countB g := by
  rw [evalF_two] at h
  exact reduced_le hA h.symm

theorem offset_two {A : ℤ} {d : ℕ} (hA : d = 0 ∨ Odd A) {g : List Letter}
    (h : evalF g 2 = (A : ℚ) / 2 ^ d) :
    offset g = 2 * 3 ^ countA g - A * 2 ^ (countB g - d) := by
  have hle := reduced_head_le hA h
  rw [evalF_two] at h
  have hp : (0 : ℚ) < 2 ^ d := by positivity
  have hp' : (0 : ℚ) < 2 ^ countB g := by positivity
  have h4 : (2 : ℚ) ^ countB g = 2 ^ (countB g - d) * 2 ^ d := by
    rw [← pow_add]; congr 1; omega
  have h1 : ((2 * 3 ^ countA g - offset g : ℤ) : ℚ) * 2 ^ d = A * 2 ^ countB g := by
    field_simp at h; linarith
  rw [h4] at h1
  have h5 : ((2 * 3 ^ countA g - offset g : ℤ) : ℚ) = A * 2 ^ (countB g - d) := by
    apply mul_right_cancel₀ hp.ne'
    linarith
  have h6 : (2 * 3 ^ countA g - offset g : ℤ) = A * 2 ^ (countB g - d) := by
    exact_mod_cast h5
  omega

/-- A forward word never returns to an integer from an odd numerator over a
positive power of two. -/
theorem not_isInt_evalF {N : ℤ} {e : ℕ} (hN : Odd N) (he : 1 ≤ e) (w : List Letter) :
    ¬ IsInt (evalF w ((N : ℚ) / 2 ^ e)) := by
  obtain ⟨N', hN', h⟩ := evalF_odd w N e hN he
  rw [h]
  exact not_isInt_odd hN' (by omega)

theorem cycle_classify (g : List Letter)
    (hnon : ∀ j, 2 ≤ j → j ≤ g.length → ¬ IsInt (evalF (g.take j) 2)) :
    g = [] ∨ g = [Letter.o] ∨
      ∃ (N : ℤ) (e : ℕ), Odd N ∧ 1 ≤ e ∧ evalF g 2 = (N : ℚ) / 2 ^ e ∧
        (countB g = e ∨ countB g = e + 1 ∨ countB g = e + 2) := by
  cases g with
  | nil => exact Or.inl rfl
  | cons l rest =>
    right
    cases l with
    | u =>
      right
      obtain ⟨N', hN', h⟩ := evalF_odd rest 5 2 (by decide) (by norm_num)
      refine ⟨N', 2 + countB rest, hN', by omega, ?_, Or.inl ?_⟩
      · rw [evalF, ← h]; simp only [fwd]; norm_num
      · rw [countB_cons]; simp [binary]
    | p =>
      right
      obtain ⟨N', hN', h⟩ := evalF_odd rest 1 2 (by decide) (by norm_num)
      refine ⟨N', 2 + countB rest, hN', by omega, ?_, Or.inl ?_⟩
      · rw [evalF, ← h]; simp only [fwd]; norm_num
      · rw [countB_cons]; simp [binary]
    | o =>
      cases rest with
      | nil => exact Or.inl rfl
      | cons l2 rest2 =>
        right
        cases l2 with
        | u =>
          exfalso
          apply hnon 2 le_rfl (by simp)
          exact ⟨2, by simp [evalF, fwd]; norm_num⟩
        | o =>
          obtain ⟨N', hN', h⟩ := evalF_odd rest2 9 1 (by decide) le_rfl
          refine ⟨N', 1 + countB rest2, hN', by omega, ?_, Or.inr (Or.inl ?_)⟩
          · rw [evalF, evalF, ← h]; simp only [fwd]; norm_num
          · rw [countB_cons, countB_cons]; simp [binary]; omega
        | p =>
          obtain ⟨N', hN', h⟩ := evalF_odd rest2 1 1 (by decide) le_rfl
          refine ⟨N', 1 + countB rest2, hN', by omega, ?_, Or.inr (Or.inr ?_)⟩
          · rw [evalF, evalF, ← h]; simp only [fwd]; norm_num
          · rw [countB_cons, countB_cons]; simp [binary]; omega


/-- The integer-avoidance of an `IsCycleHead` read on the forward word. -/
theorem cycle_nonint_of_head {v : ℚ} {g : List Letter} (hg : evalF g 2 = v)
    (hc : IsCycleHead v g.reverse) :
    ∀ j, 2 ≤ j → j ≤ g.length → ¬ IsInt (evalF (g.take j) 2) := by
  intro j hj2 hjl
  have h := hc.2.2 (g.length - j) (by rw [List.length_reverse]; omega)
  rw [← hg, evalI_take_reverse] at h
  have e : g.length - (g.length - j) = j := by omega
  rwa [e] at h

theorem cycle_head_forward {A : ℤ} {d : ℕ} (hA : d = 0 ∨ Odd A) {g : List Letter}
    (hc : IsCycleHead ((A : ℚ) / 2 ^ d) g.reverse) :
    d ≤ countB g ∧ countB g ≤ d + 2 ∧
      Form g (countA g) (countB g) (2 * 3 ^ countA g - A * 2 ^ (countB g - d)) := by
  have hg : evalF g 2 = (A : ℚ) / 2 ^ d := by
    have := evalF_reverse_evalI g.reverse ((A : ℚ) / 2 ^ d)
    rw [List.reverse_reverse, hc.2.1] at this
    exact this
  have hle := reduced_head_le hA hg
  have hform : Form g (countA g) (countB g) (2 * 3 ^ countA g - A * 2 ^ (countB g - d)) := by
    rw [← offset_two hA hg]; exact (form_offset g).1
  refine ⟨hle, ?_, hform⟩
  rcases cycle_classify g (cycle_nonint_of_head hg hc) with rfl | rfl | ⟨N, e, hN, he, hv, hb⟩
  · have := reduced_int hA (m := 2) (by rw [← hg]; simp [evalF])
    simp [countB_nil]
  · have := reduced_int hA (m := 3) (by
      rw [← hg]; simp [evalF, fwd])
    simp [countB_cons, binary, countB_nil]
  · have := reduced_eq hA hN he (by rw [← hg, hv])
    omega

theorem cycle_nonint_backward {A : ℤ} {d : ℕ} (hA : d = 0 ∨ Odd A) {w : List Letter}
    (hv : evalF w 2 = (A : ℚ) / 2 ^ d) (hb : countB w ≤ d + 2) :
    ∀ j, 2 ≤ j → j ≤ w.length → ¬ IsInt (evalF (w.take j) 2) := by
  intro j hj2 hjl
  cases w with
  | nil => simp at hjl; omega
  | cons l rest =>
    obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
    rw [List.take_succ_cons, evalF]
    cases l with
    | u =>
      have : fwd Letter.u 2 = ((5 : ℤ) : ℚ) / 2 ^ 2 := by simp only [fwd]; norm_num
      rw [this]; exact not_isInt_evalF (N := 5) (by decide) (by norm_num) _
    | p =>
      have : fwd Letter.p 2 = ((1 : ℤ) : ℚ) / 2 ^ 2 := by simp only [fwd]; norm_num
      rw [this]; exact not_isInt_evalF (N := 1) (by decide) (by norm_num) _
    | o =>
      cases rest with
      | nil => simp at hjl; omega
      | cons l2 rest2 =>
        obtain ⟨j'', rfl⟩ : ∃ j'', j' = j'' + 1 := ⟨j' - 1, by omega⟩
        rw [List.take_succ_cons, evalF]
        cases l2 with
        | o =>
          have : fwd Letter.o (fwd Letter.o 2) = ((9 : ℤ) : ℚ) / 2 ^ 1 := by
            simp only [fwd]; norm_num
          rw [this]; exact not_isInt_evalF (N := 9) (by decide) le_rfl _
        | p =>
          have : fwd Letter.p (fwd Letter.o 2) = ((1 : ℤ) : ℚ) / 2 ^ 1 := by
            simp only [fwd]; norm_num
          rw [this]; exact not_isInt_evalF (N := 1) (by decide) le_rfl _
        | u =>
          exfalso
          have h2 : fwd Letter.u (fwd Letter.o 2) = 2 := by simp only [fwd]; norm_num
          rw [evalF, evalF, h2] at hv
          have := reduced_head_le hA hv
          rw [countB_cons, countB_cons] at hb
          simp only [binary] at hb
          omega

theorem cycle_head_backward {A : ℤ} {d : ℕ} (hA : d = 0 ∨ Odd A) {b a : ℕ}
    (hd : d ≤ b) (hb : b ≤ d + 2) {w : List Letter}
    (hw : Form w a b (2 * 3 ^ a - A * 2 ^ (b - d))) :
    IsCycleHead ((A : ℚ) / 2 ^ d) w.reverse := by
  obtain ⟨hA', hB', hf⟩ := hw
  have hv : evalF w 2 = (A : ℚ) / 2 ^ d := by
    rw [hf 2]
    have hp : (0 : ℚ) < 2 ^ d := by positivity
    have hp' : (0 : ℚ) < 2 ^ b := by positivity
    have h4 : (2 : ℚ) ^ b = 2 ^ (b - d) * 2 ^ d := by
      rw [← pow_add]; congr 1; omega
    push_cast
    rw [h4]
    field_simp
    ring
  refine ⟨?_, ?_, ?_⟩
  · intro i hi
    rw [← hv, evalI_take_reverse]
    exact dyadic_evalF _ ⟨2, 0, by norm_num⟩
  · rw [← hv]; exact evalI_reverse_evalF _ _
  · intro i hi
    rw [← hv, evalI_take_reverse]
    exact cycle_nonint_backward hA hv (by omega) _ (by rw [List.length_reverse] at hi; omega)
      (by omega)


theorem cycle_head_iff {A : ℤ} {d : ℕ} (hA : d = 0 ∨ Odd A) (H : List Letter) :
    IsCycleHead ((A : ℚ) / 2 ^ d) H ↔
      ∃ b, d ≤ b ∧ b ≤ d + 2 ∧ ∃ a, a ≤ b ∧
        ∃ w, decode (2 * 3 ^ a - A * 2 ^ (b - d)) b a = some w ∧ H = w.reverse := by
  constructor
  · intro hc
    obtain ⟨g, rfl⟩ : ∃ g, H = g.reverse := ⟨H.reverse, by simp⟩
    obtain ⟨hd, hb, hf⟩ := cycle_head_forward hA hc
    exact ⟨countB g, hd, hb, countA g, countA_le g, g,
      (decode_eq_some_iff _ _ _ _).mpr hf, rfl⟩
  · rintro ⟨b, hd, hb, a, -, w, hdec, rfl⟩
    exact cycle_head_backward hA hd hb ((decode_eq_some_iff _ _ _ _).mp hdec)

theorem cycle_head_cap {A : ℤ} {d : ℕ} (hA : d = 0 ∨ Odd A) (cap : ℤ) :
    (∃ H, IsCycleHead ((A : ℚ) / 2 ^ d) H ∧ charge H ≤ cap) ↔
      ∃ b, d ≤ b ∧ b ≤ d + 2 ∧ ∃ a, a ≤ b ∧
        2 * (b : ℤ) - 3 * (a : ℤ) ≤ cap ∧
        (decode (2 * 3 ^ a - A * 2 ^ (b - d)) b a).isSome := by
  constructor
  · rintro ⟨H, hH, hcap⟩
    obtain ⟨b, hd, hb, a, hab, w, hdec, rfl⟩ := (cycle_head_iff hA H).mp hH
    have hF := (decode_eq_some_iff _ _ _ _).mp hdec
    rw [charge_reverse, charge, hF.1, hF.2.1] at hcap
    exact ⟨b, hd, hb, a, hab, hcap, by rw [hdec]; rfl⟩
  · rintro ⟨b, hd, hb, a, hab, hcap, hsome⟩
    obtain ⟨w, hdec⟩ := Option.isSome_iff_exists.mp hsome
    have hF := (decode_eq_some_iff _ _ _ _).mp hdec
    refine ⟨w.reverse, (cycle_head_iff hA _).mpr ⟨b, hd, hb, a, hab, w, hdec, rfl⟩, ?_⟩
    rw [charge_reverse, charge, hF.1, hF.2.1]
    exact hcap

theorem cycle_head_integer (n : ℤ) (H : List Letter) :
    IsCycleHead (n : ℚ) H ↔ (n = 2 ∧ H = []) ∨ (n = 3 ∧ H = [Letter.o]) := by
  constructor
  · intro hc
    obtain ⟨g, rfl⟩ : ∃ g, H = g.reverse := ⟨H.reverse, by simp⟩
    have hg : evalF g 2 = n := by
      have := evalF_reverse_evalI g.reverse (n : ℚ)
      rw [List.reverse_reverse, hc.2.1] at this
      exact this
    rcases cycle_classify g (cycle_nonint_of_head hg hc) with rfl | rfl | ⟨N, e, hN, he, hv, -⟩
    · left
      refine ⟨?_, rfl⟩
      have : (n : ℚ) = 2 := by rw [← hg]; rfl
      exact_mod_cast this
    · right
      refine ⟨?_, rfl⟩
      have : (n : ℚ) = 3 := by rw [← hg]; simp [evalF, fwd]
      exact_mod_cast this
    · exfalso
      exact not_isInt_odd hN he ⟨n, by rw [← hv, hg]⟩
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · have := cycle_head_backward (A := 2) (d := 0) (Or.inl rfl) (b := 0) (a := 0)
        le_rfl (by omega) (w := [])
        ⟨rfl, rfl, by intro v; simp [evalF]⟩
      simpa using this
    · have := cycle_head_backward (A := 3) (d := 0) (Or.inl rfl) (b := 1) (a := 1)
        (by omega) (by omega) (w := [Letter.o])
        ⟨by simp [countA, ternary], by simp [countB, binary], by
          intro v; simp [evalF, fwd]⟩
      simpa using this

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro a b D w w' h h'
    have e := (decode_eq_some_iff D b a w).mpr h
    have e' := (decode_eq_some_iff D b a w').mpr h'
    rw [e] at e'
    exact Option.some.inj e'
  · intro a b D w
    exact decode_eq_some_iff D b a w
  · intro a b D
    constructor
    · rintro ⟨w, hw⟩
      rw [(decode_eq_some_iff D b a w).mpr hw]; rfl
    · intro h
      obtain ⟨w, hw⟩ := Option.isSome_iff_exists.mp h
      exact ⟨w, (decode_eq_some_iff D b a w).mp hw⟩
  · intro D b hD hpos hb
    exact zero_spectrum D b hD hpos hb
  · intro A d hA
    exact ⟨cycle_head_iff hA, cycle_head_cap hA⟩
  · exact cycle_head_integer

end Collatz.L5843
