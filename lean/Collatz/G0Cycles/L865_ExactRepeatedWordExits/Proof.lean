/-
Collatz/G0Cycles/L865_ExactRepeatedWordExits/Proof.lean -- proof of claim L865.

Wiki claim: wiki/theory/g0_cycles/L865_exact_repeated_word_exits (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Endpoint integrality (`formalMap_follows`, `follows_of_int`): a formal
  endpoint that is an integer forces every branch to be the actual one,
  since a wrong branch produces a rational with odd numerator over a
  positive power of two (`formalMap_not_int`).
* The affine form (`exists_const`, `wordConst_odd`): the constant `c`
  is nonnegative, at most `3^a - 2^a`, and odd for words beginning
  with 1; `N_w(F_w t) = (p/q) N_w(t)` (`wordN_formalMap`).
* The exact repetition criterion (`actualCopies_iff_dvd`):
  `r` actual copies with odd endpoint iff `2^(a r + 1) ∣ N_w(x)`,
  with the exit relation `N_w(y) q^r = p^r N_w(x)`.
* Part one is read off from the criterion: the maximal count by
  floor arithmetic, the zero coordinate by `d ≠ 0`, positivity and the
  size bound `|N_w(x)| < 3^a (x+1)` for the strict inequality.
* Run types: `runWord k e` has constant `3^k - 2^k`; the valuation of
  `D` is read off its explicit factorization, and the switch valuation
  from the identity `d_σ N_τ(y) = d_τ N_σ(y) + D` together with
  `2^(l+f+1) ∣ N_τ(y)`.
-/
import Collatz.G0Cycles.L865_ExactRepeatedWordExits.Statement

namespace Collatz.L865

/-! Shortcut map and parity words -/

theorem shortcut_even {x : ℤ} (h : x % 2 = 0) : 2 * shortcut x = x := by
  simp only [shortcut, h, ite_true]; omega

theorem shortcut_odd {x : ℤ} (h : x % 2 ≠ 0) : 2 * shortcut x = 3 * x + 1 := by
  simp only [shortcut, h, ite_false]; omega

theorem cast_shortcut (x : ℤ) :
    ((shortcut x : ℤ) : ℚ) = stepMap (decide (x % 2 = 1)) (x : ℚ) := by
  by_cases h : x % 2 = 0
  · have h1 : ¬ (x % 2 = 1) := by omega
    have := shortcut_even h
    simp only [stepMap, h1, decide_false, Bool.false_eq_true, ite_false]
    have h2 : ((2 * shortcut x : ℤ) : ℚ) = (x : ℚ) := by rw [this]
    push_cast at h2
    linarith
  · have h1 : x % 2 = 1 := by omega
    have := shortcut_odd h
    simp only [stepMap, h1, decide_true, ite_true]
    have h2 : ((2 * shortcut x : ℤ) : ℚ) = ((3 * x + 1 : ℤ) : ℚ) := by rw [this]
    push_cast at h2
    linarith

theorem parityWord_succ (x : ℤ) (n : ℕ) :
    parityWord x (n + 1) = decide (x % 2 = 1) :: parityWord (shortcut x) n := by
  unfold parityWord
  rw [List.range_succ_eq_map, List.map_cons, List.map_map]
  simp only [Function.comp_def, Function.iterate_succ_apply]
  congr

theorem parityWord_zero (x : ℤ) : parityWord x 0 = [] := by
  simp [parityWord]

/-- `x` actually follows the word `u`. -/
def Follows (x : ℤ) (u : List Bool) : Prop :=
  parityWord x u.length = u

theorem follows_cons {x : ℤ} {b : Bool} {u : List Bool} :
    Follows x (b :: u) ↔ decide (x % 2 = 1) = b ∧ Follows (shortcut x) u := by
  unfold Follows
  rw [List.length_cons, parityWord_succ]
  simp

/-! Endpoint integrality -/

theorem formalMap_append (u v : List Bool) (t : ℚ) :
    formalMap (u ++ v) t = formalMap v (formalMap u t) := by
  induction u generalizing t with
  | nil => rfl
  | cons b u ih => simp [formalMap, ih]

theorem formalMap_not_int (u : List Bool) :
    ∀ (m : ℤ) (j : ℕ), m % 2 = 1 → 1 ≤ j →
      ¬ ∃ z : ℤ, formalMap u ((m : ℚ) / 2 ^ j) = z := by
  induction u with
  | nil =>
    intro m j hm hj ⟨z, hz⟩
    simp only [formalMap] at hz
    have h2 : (m : ℚ) = (z : ℚ) * 2 ^ j := by
      rw [← hz]; field_simp
    have h3 : m = z * 2 ^ j := by exact_mod_cast h2
    obtain ⟨j', rfl⟩ := Nat.exists_eq_add_of_le' hj
    have h4 : m = (z * 2 ^ j') * 2 := by rw [h3]; ring
    have h5 : m % 2 = 0 := by rw [h4]; exact Int.mul_emod_left _ 2
    omega
  | cons b u ih =>
    intro m j hm hj
    cases b
    · have := ih m (j + 1) hm (by omega)
      simp only [formalMap, stepMap] at this ⊢
      simpa [pow_succ, div_div] using this
    · have h3 : (3 * m + 2 ^ j) % 2 = 1 := by
        obtain ⟨j', rfl⟩ := Nat.exists_eq_add_of_le' hj
        rw [pow_succ]; omega
      have := ih (3 * m + 2 ^ j) (j + 1) h3 (by omega)
      simp only [formalMap, stepMap] at this ⊢
      convert this using 3
      push_cast
      rw [pow_succ]
      field_simp

theorem formalMap_follows {u : List Bool} {x : ℤ} (h : Follows x u) :
    formalMap u (x : ℚ) = ((shortcut^[u.length] x : ℤ) : ℚ) := by
  induction u generalizing x with
  | nil => simp [formalMap]
  | cons b u ih =>
    rw [follows_cons] at h
    obtain ⟨hb, hu⟩ := h
    simp only [formalMap, List.length_cons, Function.iterate_succ_apply]
    rw [← hb, ← cast_shortcut]
    exact ih hu

theorem follows_of_int {u : List Bool} :
    ∀ {x : ℤ}, (∃ z : ℤ, formalMap u (x : ℚ) = z) → Follows x u := by
  induction u with
  | nil => intro x _; simp [Follows, parityWord_zero]
  | cons b u ih =>
    intro x ⟨z, hz⟩
    rw [follows_cons]
    simp only [formalMap] at hz
    by_cases hb : decide (x % 2 = 1) = b
    · refine ⟨hb, ih ⟨z, ?_⟩⟩
      rw [cast_shortcut, hb]; exact hz
    · exfalso
      by_cases h : x % 2 = 1
      · have hb' : b = false := by
          simp only [h, decide_true] at hb
          cases b <;> simp_all
        subst hb'
        have := formalMap_not_int u x 1 h le_rfl
        apply this
        exact ⟨z, by simpa [stepMap] using hz⟩
      · have h0 : x % 2 = 0 := by omega
        have hb' : b = true := by
          have : ¬ (x % 2 = 1) := h
          simp only [this, decide_false] at hb
          cases b <;> simp_all
        subst hb'
        have h3 : (3 * x + 1) % 2 = 1 := by omega
        have := formalMap_not_int u (3 * x + 1) 1 h3 le_rfl
        apply this
        refine ⟨z, ?_⟩
        convert hz using 2
        simp [stepMap]

/-! The affine form -/

theorem isWordConst_unique {w : List Bool} {c c' : ℤ} (h : IsWordConst w c)
    (h' : IsWordConst w c') : c = c' := by
  have h1 := h 0
  have h2 := h' 0
  rw [h1] at h2
  have h3 : (c : ℚ) = c' := by
    have hq : (2 : ℚ) ^ w.length ≠ 0 := by positivity
    field_simp at h2
    simpa using h2
  exact_mod_cast h3

theorem isWordConst_cons_true {w : List Bool} {c : ℤ} (h : IsWordConst w c) :
    IsWordConst (true :: w) (3 ^ w.count true + 2 * c) := by
  intro t
  simp only [formalMap, stepMap, ite_true]
  rw [h]
  simp only [List.length_cons, List.count_cons]
  simp only [beq_self_eq_true, ite_true]
  push_cast
  field_simp
  ring

theorem isWordConst_cons_false {w : List Bool} {c : ℤ} (h : IsWordConst w c) :
    IsWordConst (false :: w) (2 * c) := by
  intro t
  simp only [formalMap, stepMap, Bool.false_eq_true, ite_false]
  rw [h]
  simp only [List.length_cons, List.count_cons]
  simp
  field_simp
  ring

theorem exists_const (w : List Bool) :
    ∃ c : ℤ, IsWordConst w c ∧ 0 ≤ c ∧ c ≤ 3 ^ w.length - 2 ^ w.length := by
  induction w with
  | nil => exact ⟨0, fun t => by simp [formalMap], le_rfl, by simp⟩
  | cons b w ih =>
    obtain ⟨c, hc, h0, h1⟩ := ih
    have hk : (3 : ℤ) ^ w.count true ≤ 3 ^ w.length :=
      pow_le_pow_right₀ (by norm_num) (List.count_le_length)
    cases b
    · refine ⟨2 * c, isWordConst_cons_false hc, by omega, ?_⟩
      simp only [List.length_cons, pow_succ]
      nlinarith [pow_pos (show (0:ℤ) < 3 by norm_num) w.length]
    · refine ⟨3 ^ w.count true + 2 * c, isWordConst_cons_true hc, by positivity, ?_⟩
      simp only [List.length_cons, pow_succ]
      nlinarith

theorem wordConst_odd {w : List Bool} {c : ℤ} (h : IsWordConst (true :: w) c) : Odd c := by
  obtain ⟨c0, hc0, -, -⟩ := exists_const w
  have := isWordConst_unique h (isWordConst_cons_true hc0)
  subst this
  exact Odd.add_even (Odd.pow (⟨1, by norm_num⟩ : Odd (3 : ℤ))) (even_two_mul _)

/-! The exact repetition criterion -/

theorem length_copies (w : List Bool) (r : ℕ) : (copies w r).length = w.length * r := by
  simp [copies, List.length_flatten, List.map_replicate, List.sum_replicate, mul_comm]

theorem copies_succ (w : List Bool) (r : ℕ) : copies w (r + 1) = copies w r ++ w := by
  simp [copies, List.replicate_succ']

theorem follows_copies_iff {w : List Bool} {x : ℤ} {r : ℕ} :
    Follows x (copies w r) ↔ parityWord x (w.length * r) = copies w r := by
  unfold Follows; rw [length_copies]

theorem actualCopies_iff {w : List Bool} {x : ℤ} {r : ℕ} :
    actualCopies w x r ↔ Follows x (copies w r) ∧ shortcut^[w.length * r] x % 2 = 1 := by
  unfold actualCopies; rw [follows_copies_iff]

theorem odd_d {w : List Bool} (ha : 1 ≤ w.length) : Odd ((3 : ℤ) ^ w.count true - 2 ^ w.length) := by
  have h3 : Odd ((3 : ℤ) ^ w.count true) := Odd.pow ⟨1, by norm_num⟩
  have h2 : Even ((2 : ℤ) ^ w.length) := by
    exact even_two.pow_of_ne_zero (by omega)
  exact Odd.sub_even h3 h2

theorem wordN_formalMap {w : List Bool} {c : ℤ} (hc : IsWordConst w c) (t : ℚ) :
    ((3 ^ w.count true - 2 ^ w.length : ℤ) : ℚ) * formalMap w t + c =
      (3 ^ w.count true / 2 ^ w.length : ℚ) *
        (((3 ^ w.count true - 2 ^ w.length : ℤ) : ℚ) * t + c) := by
  rw [hc]
  push_cast
  field_simp
  ring

theorem copies_formal {w : List Bool} {c : ℤ} (hc : IsWordConst w c) (x : ℤ) (r : ℕ) :
    ∃ P : ℤ, formalMap (copies w r) (x : ℚ) = P / 2 ^ (w.length * r) := by
  induction r with
  | zero => exact ⟨x, by simp [copies, formalMap]⟩
  | succ r ih =>
    obtain ⟨P, hP⟩ := ih
    refine ⟨3 ^ w.count true * P + c * 2 ^ (w.length * r), ?_⟩
    rw [copies_succ, formalMap_append, hP, hc]
    push_cast
    rw [Nat.mul_succ, pow_add]
    field_simp

theorem copies_wordN {w : List Bool} {c : ℤ} (hc : IsWordConst w c) (t : ℚ) (r : ℕ) :
    ((3 ^ w.count true - 2 ^ w.length : ℤ) : ℚ) * formalMap (copies w r) t + c =
      (3 ^ w.count true / 2 ^ w.length : ℚ) ^ r *
        (((3 ^ w.count true - 2 ^ w.length : ℤ) : ℚ) * t + c) := by
  induction r with
  | zero => simp [copies, formalMap]
  | succ r ih =>
    rw [copies_succ, formalMap_append, wordN_formalMap hc, ih, pow_succ]
    ring

theorem exit_rel {w : List Bool} {c : ℤ} (hc : IsWordConst w c) {x : ℤ} {r : ℕ}
    (h : Follows x (copies w r)) :
    wordN w c (shortcut^[w.length * r] x) * (2 ^ w.length) ^ r =
      (3 ^ w.count true) ^ r * wordN w c x := by
  have h1 := copies_wordN hc (x : ℚ) r
  rw [formalMap_follows h, length_copies] at h1
  unfold wordN
  have h2 : (((3 ^ w.count true - 2 ^ w.length : ℤ) * shortcut^[w.length * r] x + c) *
      (2 ^ w.length) ^ r : ℚ) = (3 ^ w.count true) ^ r *
        ((3 ^ w.count true - 2 ^ w.length : ℤ) * x + c) := by
    rw [div_pow] at h1
    push_cast at h1 ⊢
    field_simp at h1
    linarith
  exact_mod_cast h2

theorem coprime_two_pow_three_pow (m n : ℕ) : IsCoprime ((2 : ℤ) ^ m) (3 ^ n) :=
  IsCoprime.pow (by norm_num [Int.isCoprime_iff_gcd_eq_one]) 

theorem actualCopies_iff_dvd {w : List Bool} {c : ℤ} (hc : IsWordConst w c) (hodd : Odd c)
    (ha : 1 ≤ w.length) (x : ℤ) (r : ℕ) :
    actualCopies w x r ↔ (2 : ℤ) ^ (w.length * r + 1) ∣ wordN w c x := by
  have hd := odd_d ha
  rw [actualCopies_iff]
  constructor
  · rintro ⟨hf, hy⟩
    have hrel := exit_rel hc hf
    set y := shortcut^[w.length * r] x
    have hy' : Odd y := Int.odd_iff.mpr hy
    have hev : Even (wordN w c y) := by
      unfold wordN
      exact (hd.mul hy').add_odd hodd
    obtain ⟨m, hm⟩ := hev
    have h2 : (2 : ℤ) ^ (w.length * r + 1) ∣ (3 ^ w.count true) ^ r * wordN w c x := by
      rw [← hrel, hm, pow_succ, ← pow_mul]
      exact ⟨m, by ring⟩
    have hcop : IsCoprime ((2 : ℤ) ^ (w.length * r + 1)) ((3 ^ w.count true) ^ r) := by
      rw [← pow_mul]; exact coprime_two_pow_three_pow _ _
    exact hcop.dvd_of_dvd_mul_left h2
  · intro hdvd
    obtain ⟨n, hn⟩ := hdvd
    obtain ⟨P, hP⟩ := copies_formal hc x r
    have hrat := copies_wordN hc (x : ℚ) r
    rw [hP] at hrat
    have hI1 : ((3 ^ w.count true - 2 ^ w.length : ℤ) * P + c * 2 ^ (w.length * r) : ℤ) =
        (3 ^ w.count true) ^ r * wordN w c x := by
      have hq : (2 : ℚ) ^ (w.length * r) ≠ 0 := by positivity
      have h1 : (((3 ^ w.count true - 2 ^ w.length : ℤ) * P + c * 2 ^ (w.length * r) : ℤ) : ℚ) =
          (3 ^ w.count true) ^ r * ((wordN w c x : ℤ) : ℚ) := by
        unfold wordN
        rw [div_pow, ← pow_mul] at hrat
        push_cast at hrat ⊢
        field_simp at hrat
        apply mul_left_cancel₀ hq
        linear_combination hrat
      exact_mod_cast h1
    have h2 : (2 : ℤ) ^ (w.length * r) ∣ (3 ^ w.count true - 2 ^ w.length) * P := by
      have : (3 ^ w.count true - 2 ^ w.length : ℤ) * P =
          (3 ^ w.count true) ^ r * wordN w c x - c * 2 ^ (w.length * r) := by
        rw [← hI1]; ring
      rw [this, hn]
      refine Dvd.dvd.sub ?_ (Dvd.intro_left _ rfl)
      exact ⟨(3 ^ w.count true) ^ r * 2 * n, by rw [pow_succ]; ring⟩
    have hcop : IsCoprime ((2 : ℤ) ^ (w.length * r)) (3 ^ w.count true - 2 ^ w.length) :=
      (Int.isCoprime_two_left.mpr hd).pow_left
    obtain ⟨z, hz⟩ := hcop.dvd_of_dvd_mul_left h2
    have hG : formalMap (copies w r) (x : ℚ) = ((z : ℤ) : ℚ) := by
      rw [hP, hz]; push_cast; field_simp
    have hf : Follows x (copies w r) := follows_of_int ⟨z, hG⟩
    refine ⟨hf, ?_⟩
    have hrel := exit_rel hc hf
    set y := shortcut^[w.length * r] x
    have hN : wordN w c y = (3 ^ w.count true) ^ r * 2 * n := by
      have h3 : wordN w c y * (2 ^ w.length) ^ r =
          ((3 ^ w.count true) ^ r * 2 * n) * (2 ^ w.length) ^ r := by
        rw [hrel, hn, pow_succ, pow_mul]; ring
      exact mul_right_cancel₀ (by positivity) h3
    have hev : Even (wordN w c y) := ⟨(3 ^ w.count true) ^ r * n, by rw [hN]; ring⟩
    by_contra hy
    have hy' : y % 2 = 0 := by omega
    have hye : Even y := Int.even_iff.mpr hy'
    have : Odd (wordN w c y) := by
      unfold wordN
      exact (hye.mul_left _).add_odd hodd
    exact (Int.not_even_iff_odd.mpr this) hev

/-! Part one -/

theorem padicValInt_two_pow (m : ℕ) : padicValInt 2 ((2 : ℤ) ^ m) = m := by
  simp [padicValInt]

theorem padicValInt_odd_mul {a n : ℤ} (h : Odd a) : padicValInt 2 (a * n) = padicValInt 2 n := by
  by_cases hn : n = 0
  · simp [hn]
  have : a ≠ 0 := by rintro rfl; simp at h
  rw [padicValInt.mul this hn, padicValInt.eq_zero_of_not_dvd]
  · simp
  · intro hd; exact (Int.not_even_iff_odd.mpr h) (even_iff_two_dvd.mpr (by exact_mod_cast hd))

theorem two_pow_dvd_iff {m : ℕ} {n : ℤ} (hn : n ≠ 0) :
    (2 : ℤ) ^ m ∣ n ↔ m ≤ padicValInt 2 n := by
  have := padicValInt_dvd_iff (p := 2) m n
  simpa [hn] using this

theorem const_bounds {w : List Bool} {c : ℤ} (hc : IsWordConst w c) :
    0 ≤ c ∧ c ≤ 3 ^ w.length - 2 ^ w.length := by
  obtain ⟨c', hc', h0, h1⟩ := exists_const w
  rw [← isWordConst_unique hc hc'] at h0 h1
  exact ⟨h0, h1⟩

theorem wordN_lt {w : List Bool} {c : ℤ} (hc0 : 0 ≤ c) (hc1 : c ≤ 3 ^ w.length - 2 ^ w.length)
    {x : ℤ} (hx : 0 < x) : |wordN w c x| < 3 ^ w.length * (x + 1) := by
  have hk : (3 : ℤ) ^ w.count true ≤ 3 ^ w.length :=
    pow_le_pow_right₀ (by norm_num) (List.count_le_length)
  have h2 : (2 : ℤ) ^ w.length ≤ 3 ^ w.length := pow_le_pow_left₀ (by norm_num) (by norm_num) _
  have h3 : (0 : ℤ) < 2 ^ w.length := by positivity
  have h4 : (0 : ℤ) < 3 ^ w.count true := by positivity
  unfold wordN
  rw [abs_lt]
  constructor
  · nlinarith [mul_pos h3 hx, mul_pos h4 hx]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hk) hx.le, mul_pos h3 hx]

theorem part_nonzero {w : List Bool} {c : ℤ} (hc : IsWordConst w c) (hodd : Odd c)
    (ha : 1 ≤ w.length) {x : ℤ} (hx : x % 2 = 1) (hN : wordN w c x ≠ 0) :
    (∀ r : ℕ, actualCopies w x r ↔ w.length * r + 1 ≤ padicValInt 2 (wordN w c x)) ∧
    IsGreatest {r : ℕ | actualCopies w x r} ((padicValInt 2 (wordN w c x) - 1) / w.length) ∧
    (1 ≤ padicValInt 2
        (wordN w c
          (shortcut^[w.length * ((padicValInt 2 (wordN w c x) - 1) / w.length)] x)) ∧
      padicValInt 2
        (wordN w c
          (shortcut^[w.length * ((padicValInt 2 (wordN w c x) - 1) / w.length)] x)) ≤
        w.length ∧
      wordN w c
          (shortcut^[w.length * ((padicValInt 2 (wordN w c x) - 1) / w.length)] x) *
        (2 ^ w.length) ^ ((padicValInt 2 (wordN w c x) - 1) / w.length) =
        (3 ^ w.count true) ^ ((padicValInt 2 (wordN w c x) - 1) / w.length) *
          wordN w c x) := by
  have hiff : ∀ r, actualCopies w x r ↔ w.length * r + 1 ≤ padicValInt 2 (wordN w c x) := by
    intro r
    rw [actualCopies_iff_dvd hc hodd ha x r, two_pow_dvd_iff hN]
  have act0 : actualCopies w x 0 := by
    unfold actualCopies
    simp [parityWord_zero, copies, hx]
  have hv1 : 1 ≤ padicValInt 2 (wordN w c x) := by
    have := (hiff 0).mp act0
    simpa using this
  set v := padicValInt 2 (wordN w c x) with hv
  set r0 := (v - 1) / w.length with hr0
  have hmem : actualCopies w x r0 := by
    rw [hiff]
    have : w.length * r0 ≤ v - 1 := Nat.mul_div_le _ _
    omega
  have hmax : ∀ r, actualCopies w x r → r ≤ r0 := by
    intro r hr
    rw [hiff] at hr
    rw [hr0, Nat.le_div_iff_mul_le (by omega), Nat.mul_comm]
    omega
  refine ⟨hiff, ⟨hmem, hmax⟩, ?_⟩
  obtain ⟨hf, hyodd⟩ := actualCopies_iff.mp hmem
  have hrel := exit_rel hc hf
  set y := shortcut^[w.length * r0] x with hy
  have hyN : wordN w c y ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hrel
    exact hN ((mul_eq_zero.mp hrel.symm).resolve_left (by positivity))
  have hval : padicValInt 2 (wordN w c y) + w.length * r0 = v := by
    have h1 := congrArg (padicValInt 2) hrel
    rw [padicValInt.mul hyN (by positivity), ← pow_mul, padicValInt_two_pow,
      padicValInt_odd_mul (Odd.pow (Odd.pow (⟨1, by norm_num⟩ : Odd (3 : ℤ))))] at h1
    exact h1
  have hyodd' : Odd y := Int.odd_iff.mpr hyodd
  have hev : (2 : ℤ) ∣ wordN w c y := by
    have : Even (wordN w c y) := by
      unfold wordN
      exact ((odd_d ha).mul hyodd').add_odd hodd
    exact even_iff_two_dvd.mp this
  have h1y : 1 ≤ padicValInt 2 (wordN w c y) := by
    have := (two_pow_dvd_iff (m := 1) hyN).mp (by simpa using hev)
    exact this
  refine ⟨h1y, ?_, hrel⟩
  have : v - 1 < w.length * (r0 + 1) := by
    have := Nat.lt_mul_div_succ (v - 1) (show 0 < w.length by omega)
    rw [hr0]; exact this
  rw [mul_add, mul_one] at this
  omega

theorem part_zero {w : List Bool} {c : ℤ} (hc : IsWordConst w c) (hodd : Odd c)
    (ha : 1 ≤ w.length) {x : ℤ} (hN : wordN w c x = 0) (r : ℕ) :
    actualCopies w x r ∧ shortcut^[w.length * r] x = x := by
  have hact : actualCopies w x r := by
    rw [actualCopies_iff_dvd hc hodd ha x r, hN]; exact dvd_zero _
  refine ⟨hact, ?_⟩
  obtain ⟨hf, -⟩ := actualCopies_iff.mp hact
  have hrel := exit_rel hc hf
  rw [hN, mul_zero] at hrel
  have hy : wordN w c (shortcut^[w.length * r] x) = 0 :=
    (mul_eq_zero.mp hrel).resolve_right (by positivity)
  have hd : (3 : ℤ) ^ w.count true - 2 ^ w.length ≠ 0 := by
    intro h; have := odd_d ha; rw [h] at this; simp at this
  unfold wordN at hy hN
  exact mul_left_cancel₀ hd (by linarith)

theorem part_pos {w : List Bool} {c : ℤ} (hc : IsWordConst w c) (hodd : Odd c)
    {x : ℤ} (hx : 0 < x) (hpq : 2 ^ w.length < 3 ^ w.count true) : wordN w c x ≠ 0 := by
  have hc0 := (const_bounds hc).1
  have hc1 : 0 < c := by rcases hodd with ⟨m, hm⟩; omega
  have hd : 0 < (3 : ℤ) ^ w.count true - 2 ^ w.length := by linarith
  have := mul_pos hd hx
  unfold wordN
  omega

theorem part_size {w : List Bool} {c : ℤ} (hc : IsWordConst w c) (hodd : Odd c)
    (ha : 1 ≤ w.length) {x : ℤ} (hx : 0 < x) (hN : wordN w c x ≠ 0) (r : ℕ)
    (hr : actualCopies w x r) : 2 ^ (w.length * r + 1) < 3 ^ w.length * (x + 1) := by
  have hdvd := (actualCopies_iff_dvd hc hodd ha x r).mp hr
  have h1 : (2 : ℤ) ^ (w.length * r + 1) ≤ |wordN w c x| :=
    Int.le_of_dvd (abs_pos.mpr hN) ((dvd_abs _ _).mpr hdvd)
  have h2 := wordN_lt (w := w) (const_bounds hc).1 (const_bounds hc).2 hx
  linarith

theorem wordExits_holds : wordExits := by
  intro w hw
  obtain ⟨w', rfl⟩ : ∃ w', w = true :: w' := by
    cases w with
    | nil => simp [IsShapedWord] at hw
    | cons b w' =>
      simp [IsShapedWord] at hw
      exact ⟨w', by rw [hw.1]⟩
  have ha : 1 ≤ (true :: w').length := by simp
  refine ⟨?_, fun c hc x hx => ?_⟩
  · obtain ⟨c, hc, -, -⟩ := exists_const (true :: w')
    exact ⟨c, hc⟩
  have hodd := wordConst_odd hc
  refine ⟨fun hN => part_nonzero hc hodd ha hx hN, fun hN => part_zero hc hodd ha hN,
    fun hx0 hpq => part_pos hc hodd hx0 hpq,
    fun hx0 hN r hr => part_size hc hodd ha hx0 hN r hr, ?_⟩
  intro hx0 h2 hle
  by_contra hN
  have := part_size hc hodd ha hx0 hN 2 h2
  rw [Nat.mul_comm] at this
  linarith

/-! Part two: run types -/

theorem formalMap_replicate_true (k : ℕ) (t : ℚ) :
    formalMap (List.replicate k true) t = (3 ^ k * t + (3 ^ k - 2 ^ k)) / 2 ^ k := by
  induction k generalizing t with
  | zero => simp [formalMap]
  | succ k ih =>
    rw [List.replicate_succ]
    simp only [formalMap, stepMap, ite_true]
    rw [ih]
    field_simp
    ring

theorem formalMap_replicate_false (e : ℕ) (t : ℚ) :
    formalMap (List.replicate e false) t = t / 2 ^ e := by
  induction e generalizing t with
  | zero => simp [formalMap]
  | succ e ih =>
    rw [List.replicate_succ]
    simp only [formalMap, stepMap, Bool.false_eq_true, ite_false]
    rw [ih]
    field_simp
    ring

theorem runWord_length (k e : ℕ) : (runWord k e).length = k + e := by
  simp [runWord]

theorem runWord_count (k e : ℕ) : (runWord k e).count true = k := by
  simp [runWord, List.count_replicate]

theorem runWord_const (k e : ℕ) : IsWordConst (runWord k e) (runC k e) := by
  intro t
  rw [runWord_count, runWord_length]
  unfold runWord runC
  rw [formalMap_append, formalMap_replicate_true, formalMap_replicate_false]
  push_cast
  rw [pow_add]
  field_simp


theorem runN_eq (k e : ℕ) (x : ℤ) : wordN (runWord k e) (runC k e) x = runN k e x := by
  rw [wordN, runWord_count, runWord_length]
  rfl

theorem runType_dvd {l f : ℕ} (hl : 0 < l) {y : ℤ} (h : IsRunType y l f) :
    (2 : ℤ) ^ (l + f + 1) ∣ runN l f y := by
  have hodd : Odd (runC l f) := by
    obtain ⟨l', rfl⟩ : ∃ l', l = l' + 1 := ⟨l - 1, by omega⟩
    have : runWord (l' + 1) f = true :: (List.replicate l' true ++ List.replicate f false) := by
      simp [runWord, List.replicate_succ]
    have hc := runWord_const (l' + 1) f
    rw [this] at hc
    exact wordConst_odd hc
  have hact : actualCopies (runWord l f) y 1 := by
    have h1 : copies (runWord l f) 1 = runWord l f := by simp [copies]
    unfold actualCopies
    rw [runWord_length, mul_one, h1]
    exact h
  have := (actualCopies_iff_dvd (runWord_const l f) hodd
    (by rw [runWord_length]; omega) y 1).mp hact
  rwa [runN_eq, runWord_length, mul_one] at this

theorem v2_mul_odd {V : ℕ} {m : ℤ} (hm : Odd m) :
    (2 : ℤ) ^ V * m ≠ 0 ∧ padicValInt 2 ((2 : ℤ) ^ V * m) = V := by
  have hm0 : m ≠ 0 := by rintro rfl; simp at hm
  refine ⟨mul_ne_zero (by positivity) hm0, ?_⟩
  rw [mul_comm, padicValInt_odd_mul hm, padicValInt_two_pow]

theorem switchD_lt {k e l f : ℕ} (he : 0 < e) (hkl : k < l) :
    ∃ m : ℤ, Odd m ∧ switchD k e l f = 2 ^ k * m := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_lt hkl
  refine ⟨3 ^ (k + j + 1) * (1 - 2 ^ e) +
    2 ^ (j + 1) * (3 ^ k * (2 ^ f - 1) + 2 ^ k * (2 ^ e - 2 ^ f)), ?_, ?_⟩
  · refine Odd.add_even ?_ ?_
    · have h1 : Odd ((3 : ℤ) ^ (k + j + 1)) := Odd.pow ⟨1, by norm_num⟩
      have h2 : Odd (1 - (2 : ℤ) ^ e) :=
        Odd.sub_even odd_one (even_two.pow_of_ne_zero (by omega))
      exact h1.mul h2
    · exact (even_two.pow_of_ne_zero (by omega)).mul_right _
  · unfold switchD runD runC
    ring

theorem switchD_eq {k e f : ℕ} (hk : 0 < k) (hef : e < f) :
    ∃ m : ℤ, Odd m ∧ switchD k e k f = 2 ^ (k + e) * m := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_lt hef
  refine ⟨(3 ^ k - 2 ^ k) * (2 ^ (j + 1) - 1), ?_, ?_⟩
  · have h1 : Odd ((3 : ℤ) ^ k - 2 ^ k) :=
      Odd.sub_even (Odd.pow ⟨1, by norm_num⟩) (even_two.pow_of_ne_zero (by omega))
    have h2 : Odd ((2 : ℤ) ^ (j + 1) - 1) :=
      Even.sub_odd (even_two.pow_of_ne_zero (by omega)) odd_one
    exact h1.mul h2
  · unfold switchD runD runC
    ring

theorem switchD_form {k e l f : ℕ} (hk : 0 < k) (he : 0 < e) (hl : 0 < l) (hf : 0 < f)
    (hne : k ≠ l ∨ e ≠ f) :
    ∃ m : ℤ, Odd m ∧ switchD k e l f =
      2 ^ (if k ≠ l then min k l else k + min e f) * m := by
  rcases lt_trichotomy k l with h | h | h
  · obtain ⟨m, hm, hD⟩ := switchD_lt he h
    refine ⟨m, hm, ?_⟩
    simp only [h.ne, ne_eq, not_false_eq_true, ite_true, min_eq_left h.le]
    exact hD
  · subst h
    have hef : e ≠ f := hne.resolve_left (by simp)
    simp only [ne_eq, not_true_eq_false, ite_false]
    rcases lt_or_gt_of_ne hef with h2 | h2
    · obtain ⟨m, hm, hD⟩ := switchD_eq hk h2
      exact ⟨m, hm, by rw [min_eq_left h2.le]; exact hD⟩
    · obtain ⟨m, hm, hD⟩ := switchD_eq hk h2
      refine ⟨-m, hm.neg, ?_⟩
      have : switchD k e k f = - switchD k f k e := by unfold switchD; ring
      rw [this, hD, min_eq_right h2.le]
      ring
  · obtain ⟨m, hm, hD⟩ := switchD_lt hf h
    refine ⟨-m, hm.neg, ?_⟩
    have : switchD k e l f = - switchD l f k e := by unfold switchD; ring
    have hne' : k ≠ l := h.ne'
    simp only [hne', ne_eq, not_false_eq_true, ite_true, min_eq_right h.le]
    rw [this, hD]
    ring

theorem switch_val {dσ dτ Nσ Nτ D m : ℤ} {V : ℕ} (hid : dσ * Nτ = dτ * Nσ + D)
    (hD : D = 2 ^ V * m) (hm : Odd m) (hdiv : (2 : ℤ) ^ (V + 1) ∣ Nτ) (hdτ : Odd dτ) :
    Nσ ≠ 0 ∧ padicValInt 2 Nσ = V := by
  have hcop : IsCoprime ((2 : ℤ) ^ V) dτ := (Int.isCoprime_two_left.mpr hdτ).pow_left
  have hdvdV : (2 : ℤ) ^ V ∣ Nσ := by
    have h1 : (2 : ℤ) ^ V ∣ dτ * Nσ := by
      have : dτ * Nσ = dσ * Nτ - D := by linarith
      rw [this, hD]
      refine Dvd.dvd.sub ?_ (Dvd.intro _ rfl)
      exact Dvd.dvd.mul_left ((pow_dvd_pow 2 (by omega)).trans hdiv) _
    exact hcop.dvd_of_dvd_mul_left h1
  have hnd : ¬ (2 : ℤ) ^ (V + 1) ∣ Nσ := by
    intro h
    have h1 : (2 : ℤ) ^ (V + 1) ∣ D := by
      have : D = dσ * Nτ - dτ * Nσ := by linarith
      rw [this]
      exact Dvd.dvd.sub (Dvd.dvd.mul_left hdiv _) (Dvd.dvd.mul_left h _)
    obtain ⟨t, ht⟩ := h1
    rw [hD, pow_succ] at ht
    have : m = 2 * t := mul_left_cancel₀ (by positivity : (2 : ℤ) ^ V ≠ 0) (by linarith)
    exact (Int.not_even_iff_odd.mpr hm) ⟨t, by omega⟩
  have hN0 : Nσ ≠ 0 := by
    rintro rfl; exact hnd (dvd_zero _)
  have h1 := (two_pow_dvd_iff hN0).mp hdvdV
  have h2 : ¬ V + 1 ≤ padicValInt 2 Nσ := fun h => hnd ((two_pow_dvd_iff hN0).mpr h)
  exact ⟨hN0, by omega⟩

theorem runSwitch_holds : runSwitch := by
  intro k e l f hk he hl hf hne x hx r hr hmax hτ
  obtain ⟨m, hm, hD⟩ := switchD_form hk he hl hf hne
  set V := (if k ≠ l then min k l else k + min e f) with hV
  have hid : runD k e * runN l f (shortcut^[(k + e) * r] x) =
      runD l f * runN k e (shortcut^[(k + e) * r] x) + switchD k e l f := by
    unfold runN switchD; ring
  have hdiv : (2 : ℤ) ^ (V + 1) ∣ runN l f (shortcut^[(k + e) * r] x) := by
    refine (pow_dvd_pow 2 ?_).trans (runType_dvd hl hτ)
    rw [hV]
    split_ifs <;> omega
  have hdτ : Odd (runD l f) := by
    unfold runD
    exact Odd.sub_even (Odd.pow ⟨1, by norm_num⟩) (even_two.pow_of_ne_zero (by omega))
  obtain ⟨hN0, hv⟩ := switch_val hid hD hm hdiv hdτ
  obtain ⟨hD0, hvD⟩ := v2_mul_odd (V := V) hm
  rw [← hD] at hD0 hvD
  exact ⟨hid, hD0, hN0, by rw [hv, hvD], hvD⟩

theorem claim : statement := ⟨wordExits_holds, runSwitch_holds⟩

end Collatz.L865
