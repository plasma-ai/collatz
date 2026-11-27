/-
Collatz/ModelsComputation/L5169_ClosedPairReturn/Proof.lean -- proof of
claim L5169.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5169_closed_pair_return
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Every word is an affine map: `run w x = some y` iff
  `2^|w| y = 3^(odd count) x + cval w` (`run_eq_some_iff`), with `cval`
  composing under concatenation (`cval_append`) and the odd run
  `O^r` having `cval = 3^r - 2^r` (`cval_replicate_O`).
* The constants of `WX`, `WY` come out in closed form
  (`cval_wordY`, `cval_wordX`): `3^k Y + 8*3^k + 295*2^k` over `2^(k+11)`,
  and the `X`-form related by `X = 3Y+2`.
* Legality is divisibility by `2^(k+11)` (`legal_wordY_iff`), and
  divisibility is the binary guard (`guard_iff_dvd`), by the valuation
  argument of the card's converse.
* Output formulas: `Y' = Fk(Y)`, `X' = 3Y'+2`, `Y' = 5 mod 9`,
  the ternary valuation from `2^11 (Y'+8) - 16679 = 3^k w`, and growth
  from `3^k >= 2^(k+11)` for `k >= 19`.
-/
import Collatz.ModelsComputation.L5169_ClosedPairReturn.Statement

namespace Collatz.L5169

/-! Affine data of a word -/

def wlen : List Letter → ℕ := List.length

def wodd (w : List Letter) : ℕ := w.count Letter.O

/-- The additive constant of the affine map of a word. -/
def cval : List Letter → ℤ
  | [] => 0
  | a :: w => (if a = Letter.O then 3 ^ wodd w else 0) + 2 * cval w

theorem cval_append (u v : List Letter) :
    cval (u ++ v) = 3 ^ wodd v * cval u + 2 ^ u.length * cval v := by
  induction u with
  | nil => simp [cval]
  | cons a u ih =>
    simp only [List.cons_append, cval, ih, wodd, List.count_append, List.length_cons]
    by_cases h : a = Letter.O <;> simp [h] <;> ring

theorem cval_replicate_O (r : ℕ) :
    cval (List.replicate r Letter.O) = 3 ^ r - 2 ^ r := by
  induction r with
  | zero => simp [cval]
  | succ r ih =>
    simp only [List.replicate_succ, cval, ih, wodd, List.count_replicate_self]
    simp
    ring

theorem step_E_iff (x y m j : ℕ) (c : ℤ) :
    (x % 2 = 0 ∧ (2 : ℤ) ^ m * y = 3 ^ j * ((x / 2 : ℕ) : ℤ) + c) ↔
      (2 : ℤ) ^ (m + 1) * y = 3 ^ j * x + 2 * c := by
  have hodd : Odd ((3 : ℤ) ^ j) := Odd.pow (by decide)
  obtain ⟨s, hs⟩ := hodd
  constructor
  · rintro ⟨hx, h⟩
    obtain ⟨t, rfl⟩ : ∃ t, x = 2 * t := ⟨x / 2, by omega⟩
    have : 2 * t / 2 = t := by omega
    rw [this] at h
    push_cast
    rw [pow_succ]
    linarith
  · intro h
    rw [pow_succ] at h
    have hx : x % 2 = 0 := by
      by_contra hne
      obtain ⟨t, ht⟩ : ∃ t, x = 2 * t + 1 := ⟨x / 2, by omega⟩
      subst ht
      push_cast at h
      rw [hs] at h
      have : (2 : ℤ) ^ m * y * 2 = (2 * s + 1) * (2 * t + 1) + 2 * c := by linarith
      have h2 : ((2 : ℤ) ^ m * y) * 2 = 2 * ((2 * s + 1) * t + s) + 1 + 2 * c := by
        rw [this]; ring
      omega
    refine ⟨hx, ?_⟩
    obtain ⟨t, rfl⟩ : ∃ t, x = 2 * t := ⟨x / 2, by omega⟩
    have : 2 * t / 2 = t := by omega
    rw [this]
    push_cast at h
    linarith

theorem step_O_iff (x y m j : ℕ) (c : ℤ) :
    (x % 2 = 1 ∧ (2 : ℤ) ^ m * y = 3 ^ j * (((3 * x + 1) / 2 : ℕ) : ℤ) + c) ↔
      (2 : ℤ) ^ (m + 1) * y = 3 ^ (j + 1) * x + (3 ^ j + 2 * c) := by
  have hodd : Odd ((3 : ℤ) ^ j) := Odd.pow (by decide)
  obtain ⟨s, hs⟩ := hodd
  constructor
  · rintro ⟨hx, h⟩
    obtain ⟨t, rfl⟩ : ∃ t, x = 2 * t + 1 := ⟨x / 2, by omega⟩
    have : (3 * (2 * t + 1) + 1) / 2 = 3 * t + 2 := by omega
    rw [this] at h
    push_cast at h ⊢
    rw [pow_succ, pow_succ]
    linarith
  · intro h
    rw [pow_succ] at h
    have hx : x % 2 = 1 := by
      by_contra hne
      obtain ⟨t, ht⟩ : ∃ t, x = 2 * t := ⟨x / 2, by omega⟩
      subst ht
      push_cast at h
      rw [pow_succ] at h
      rw [hs] at h
      have h2 : ((2 : ℤ) ^ m * y) * 2 = 2 * ((2 * s + 1) * (3 * t)) + (2 * s + 1) + 2 * c := by
        linarith
      omega
    refine ⟨hx, ?_⟩
    obtain ⟨t, rfl⟩ : ∃ t, x = 2 * t + 1 := ⟨x / 2, by omega⟩
    have : (3 * (2 * t + 1) + 1) / 2 = 3 * t + 2 := by omega
    rw [this]
    push_cast at h ⊢
    rw [pow_succ] at h
    linarith

theorem run_eq_some_iff (w : List Letter) (x y : ℕ) :
    run w x = some y ↔
      (2 : ℤ) ^ w.length * y = 3 ^ wodd w * x + cval w := by
  induction w generalizing x with
  | nil => simp [run, cval, wodd, eq_comm]
  | cons a w ih =>
    cases a with
    | E =>
      have := step_E_iff x y w.length (wodd w) (cval w)
      simp only [run, letter]
      by_cases hx : x % 2 = 0
      · simp only [hx, ite_true, Option.bind_some, ih]
        simp only [List.length_cons, cval, wodd, List.count_cons] at this ⊢
        simpa [hx] using this
      · simp only [hx, ite_false, Option.bind_none]
        simp only [List.length_cons, cval, wodd, List.count_cons] at this ⊢
        simpa [hx] using this
    | O =>
      have := step_O_iff x y w.length (wodd w) (cval w)
      simp only [run, letter]
      by_cases hx : x % 2 = 1
      · simp only [hx, ite_true, Option.bind_some, ih]
        simp only [List.length_cons, cval, wodd, List.count_cons] at this ⊢
        simpa [hx] using this
      · simp only [hx, ite_false, Option.bind_none]
        simp only [List.length_cons, cval, wodd, List.count_cons] at this ⊢
        simpa [hx] using this

/-! The two words -/

theorem wordX_len (r : ℕ) : (wordX (r + 6)).length = (r + 6) + 11 := by
  simp [wordX]

theorem wordY_len (r : ℕ) : (wordY (r + 6)).length = (r + 6) + 11 := by
  simp [wordY]

theorem wordX_odd (r : ℕ) : (wordX (r + 6)).count Letter.O = r + 6 := by
  simp [wordX]

theorem wordY_odd (r : ℕ) : (wordY (r + 6)).count Letter.O = r + 6 := by
  simp [wordY]

theorem cval_wordY (r : ℕ) :
    cval (wordY (r + 6)) = 8 * 3 ^ (r + 6) + 295 * 2 ^ (r + 6) := by
  have h : r + 6 - 6 = r := by omega
  simp [wordY, h, cval_append, cval_replicate_O, wodd, cval]
  ring

theorem cval_wordX (r : ℕ) :
    cval (wordX (r + 6)) = 22 * 3 ^ (r + 6) + 885 * 2 ^ (r + 6) + 2 ^ (r + 6 + 12) := by
  have h : r + 6 - 6 = r := by omega
  simp [wordX, h, cval_append, cval_replicate_O, wodd, cval]
  ring

/-! Runs of the words as exact identities -/

theorem run_wordY_iff (r Y y : ℕ) :
    run (wordY (r + 6)) Y = some y ↔
      2 ^ (r + 6 + 11) * y = 3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6) := by
  rw [run_eq_some_iff, wordY_len]
  unfold wodd
  rw [wordY_odd, cval_wordY]
  constructor
  · intro h
    zify
    linear_combination h
  · intro h
    have h' : ((2 ^ (r + 6 + 11) * y : ℕ) : ℤ) =
        ((3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6) : ℕ) : ℤ) := by rw [h]
    push_cast at h'
    linear_combination h'

theorem run_wordX_iff (r Y y : ℕ) :
    run (wordX (r + 6)) (3 * Y + 2) = some y ↔
      2 ^ (r + 6 + 11) * y =
        3 * (3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6)) + 2 * 2 ^ (r + 6 + 11) := by
  rw [run_eq_some_iff, wordX_len]
  unfold wodd
  rw [wordX_odd, cval_wordX]
  constructor
  · intro h
    zify
    push_cast at h
    linear_combination h
  · intro h
    have h' : ((2 ^ (r + 6 + 11) * y : ℕ) : ℤ) =
        ((3 * (3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6)) + 2 * 2 ^ (r + 6 + 11) : ℕ) : ℤ) := by
      rw [h]
    push_cast at h'
    push_cast
    linear_combination h'

/-! The guard is divisibility -/

theorem guard_iff_dvd (r Y : ℕ) :
    guard (r + 6) Y ↔
      2 ^ (r + 6 + 11) ∣ 3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6) := by
  have h6 : r + 6 - 6 = r := by omega
  constructor
  · rintro ⟨hv, hmod⟩
    rw [h6] at hmod
    have hd : 2 ^ (r + 6) ∣ Y + 8 := by
      have := pow_padicValNat_dvd (p := 2) (n := Y + 8)
      rwa [hv] at this
    obtain ⟨w, hw⟩ := hd
    have hw' : (Y + 8) / 2 ^ (r + 6) = w := by
      rw [hw]; exact Nat.mul_div_cancel_left _ (by positivity)
    rw [hw'] at hmod
    rw [hw]
    have h3 : 3 ^ (r + 6) = 729 * 3 ^ r := by ring
    have hN : 3 ^ (r + 6) * (2 ^ (r + 6) * w) + 295 * 2 ^ (r + 6) =
        2 ^ (r + 6) * (729 * (3 ^ r * w) + 295) := by rw [h3]; ring
    rw [hN]
    have h2 : (2 : ℕ) ^ (r + 6 + 11) = 2 ^ (r + 6) * 2048 := by ring
    rw [h2]
    apply Nat.mul_dvd_mul_left
    omega
  · intro hdvd
    set N := 3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6) with hN
    have h2 : (2 : ℕ) ^ (r + 6 + 11) = 2 ^ (r + 6) * 2048 := by ring
    have h1 : 2 ^ (r + 6) ∣ N := (Dvd.intro _ h2.symm).trans hdvd
    have h3 : 2 ^ (r + 6) ∣ 3 ^ (r + 6) * (Y + 8) := by
      have h4 : 2 ^ (r + 6) ∣ 295 * 2 ^ (r + 6) := Dvd.intro_left _ rfl
      exact (Nat.dvd_add_left h4).mp h1
    have hcop : Nat.Coprime (2 ^ (r + 6)) (3 ^ (r + 6)) :=
      Nat.Coprime.pow _ _ (by norm_num)
    obtain ⟨w, hw⟩ := hcop.dvd_of_dvd_mul_left h3
    have hN2 : N = 2 ^ (r + 6) * (3 ^ (r + 6) * w + 295) := by
      rw [hN, hw]; ring
    have h11 : 2048 ∣ 3 ^ (r + 6) * w + 295 := by
      rw [hN2, h2] at hdvd
      exact Nat.dvd_of_mul_dvd_mul_left (by positivity) hdvd
    have hwodd : w % 2 = 1 := by
      by_contra hne
      obtain ⟨t, ht⟩ : ∃ t, w = 2 * t := ⟨w / 2, by omega⟩
      have : 3 ^ (r + 6) * w = 2 * (3 ^ (r + 6) * t) := by rw [ht]; ring
      omega
    have hv : padicValNat 2 (Y + 8) = r + 6 := by
      rw [hw, padicValNat.mul (by positivity) (by omega), padicValNat.prime_pow,
        padicValNat.eq_zero_of_not_dvd (by omega)]
    refine ⟨hv, ?_⟩
    rw [h6, hw, Nat.mul_div_cancel_left _ (by positivity)]
    have h3' : 3 ^ (r + 6) = 729 * 3 ^ r := by ring
    rw [h3'] at h11
    have : 729 * 3 ^ r * w = 729 * (3 ^ r * w) := by ring
    rw [this] at h11
    omega

/-! Legality and the outputs -/

theorem legal_wordY_iff (r Y : ℕ) :
    legal (wordY (r + 6)) Y ↔
      2 ^ (r + 6 + 11) ∣ 3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6) := by
  unfold legal
  rw [Option.isSome_iff_exists]
  constructor
  · rintro ⟨y, hy⟩
    exact ⟨y, ((run_wordY_iff r Y y).mp hy).symm⟩
  · rintro ⟨y, hy⟩
    exact ⟨y, (run_wordY_iff r Y y).mpr hy.symm⟩

theorem legal_wordX_iff (r Y : ℕ) :
    legal (wordX (r + 6)) (3 * Y + 2) ↔
      2 ^ (r + 6 + 11) ∣ 3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6) := by
  unfold legal
  rw [Option.isSome_iff_exists]
  constructor
  · rintro ⟨y, hy⟩
    have h := (run_wordX_iff r Y y).mp hy
    have h1 : 2 ^ (r + 6 + 11) ∣
        3 * (3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6)) + 2 * 2 ^ (r + 6 + 11) :=
      ⟨y, h.symm⟩
    have h2 : 2 ^ (r + 6 + 11) ∣ 3 * (3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6)) :=
      (Nat.dvd_add_left (Dvd.intro_left _ rfl)).mp h1
    exact (Nat.Coprime.pow_left _ (by norm_num : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h2
  · rintro ⟨c, hc⟩
    refine ⟨3 * c + 2, (run_wordX_iff r Y (3 * c + 2)).mpr ?_⟩
    rw [hc]; ring

theorem fk_eq (r Y c : ℕ)
    (hc : 3 ^ (r + 6) * (Y + 8) + 295 * 2 ^ (r + 6) = 2 ^ (r + 6 + 11) * c) :
    Fk (r + 6) Y = c := by
  unfold Fk
  rw [hc]
  exact Nat.mul_div_cancel_left _ (by positivity)

theorem guard_decomp (r Y : ℕ) (hg : guard (r + 6) Y) :
    ∃ w, Y + 8 = 2 ^ (r + 6) * w ∧ 2048 * Fk (r + 6) Y = 3 ^ (r + 6) * w + 295 := by
  obtain ⟨c, hc⟩ := (guard_iff_dvd r Y).mp hg
  have hF := fk_eq r Y c hc
  have hd : 2 ^ (r + 6) ∣ Y + 8 := by
    have := pow_padicValNat_dvd (p := 2) (n := Y + 8)
    rwa [hg.1] at this
  obtain ⟨w, hw⟩ := hd
  refine ⟨w, hw, ?_⟩
  rw [hF]
  have h2 : (2 : ℕ) ^ (r + 6 + 11) = 2 ^ (r + 6) * 2048 := by ring
  rw [hw, h2] at hc
  have : 2 ^ (r + 6) * (3 ^ (r + 6) * w + 295) = 2 ^ (r + 6) * (2048 * c) := by
    rw [← mul_assoc, ← hc]; ring
  have := Nat.eq_of_mul_eq_mul_left (by positivity) this
  omega

theorem pow_ge (k : ℕ) (hk : 19 ≤ k) : 2 ^ (k + 11) ≤ 3 ^ k := by
  induction k, hk using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    have h : 2 ^ (k + 1 + 11) = 2 ^ (k + 11) * 2 := by ring
    rw [h, pow_succ 3]
    omega

theorem pairOutput_proof : pairOutput := by
  intro k hk Y _ hg
  obtain ⟨r, rfl⟩ : ∃ r, k = r + 6 := ⟨k - 6, by omega⟩
  obtain ⟨c, hc⟩ := (guard_iff_dvd r Y).mp hg
  have hF := fk_eq r Y c hc
  obtain ⟨w, hw, hw2⟩ := guard_decomp r Y hg
  refine ⟨3 * c + 2, c, ?_, ?_, rfl, hF.symm, ?_⟩
  · refine (run_wordX_iff r Y (3 * c + 2)).mpr ?_
    rw [hc]; ring
  · exact (run_wordY_iff r Y c).mpr hc.symm
  · rw [hF] at hw2
    have h9 : 3 ^ (r + 6) * w = 9 * (3 ^ (r + 4) * w) := by ring
    omega

theorem ternaryValuation_proof : ternaryValuation := by
  intro k hk Y _ hg h3
  obtain ⟨r, rfl⟩ : ∃ r, k = r + 6 := ⟨k - 6, by omega⟩
  obtain ⟨w, hw, hw2⟩ := guard_decomp r Y hg
  have hw3 : ¬ 3 ∣ w := fun h => h3 (hw ▸ Dvd.dvd.mul_left h _)
  have hw0 : w ≠ 0 := by
    rintro rfl
    omega
  have : (2 : ℤ) ^ 11 * ((Fk (r + 6) Y : ℤ) + 8) - 16679 = ((3 ^ (r + 6) * w : ℕ) : ℤ) := by
    have h' : ((2048 * Fk (r + 6) Y : ℕ) : ℤ) = ((3 ^ (r + 6) * w + 295 : ℕ) : ℤ) := by
      rw [hw2]
    push_cast at h' ⊢
    linear_combination h'
  rw [this, padicValInt.of_nat, padicValNat.mul (by positivity) hw0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hw3]

theorem growth_proof : growth := by
  intro k hk Y _ hg
  obtain ⟨r, rfl⟩ : ∃ r, k = r + 6 := ⟨k - 6, by omega⟩
  obtain ⟨w, hw, hw2⟩ := guard_decomp r Y hg
  have hp := pow_ge (r + 6) hk
  have hw0 : 1 ≤ w := by
    rcases Nat.eq_zero_or_pos w with h | h
    · subst h; omega
    · exact h
  have h1 : 2 ^ (r + 6 + 11) * w ≤ 3 ^ (r + 6) * w := Nat.mul_le_mul_right _ hp
  have h2 : (2 : ℕ) ^ (r + 6 + 11) * w = 2048 * (Y + 8) := by
    rw [hw]; ring
  omega

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, pairOutput_proof, ternaryValuation_proof, growth_proof⟩
  · intro k hk Y _
    obtain ⟨r, rfl⟩ : ∃ r, k = r + 6 := ⟨k - 6, by omega⟩
    rw [legal_wordX_iff, legal_wordY_iff, guard_iff_dvd]
    exact ⟨Iff.rfl, Iff.rfl⟩
  · intro k hk Y _
    obtain ⟨r, rfl⟩ : ∃ r, k = r + 6 := ⟨k - 6, by omega⟩
    exact guard_iff_dvd r Y
  · intro k hk
    obtain ⟨r, rfl⟩ : ∃ r, k = r + 6 := ⟨k - 6, by omega⟩
    exact ⟨wordX_len r, wordY_len r, wordX_odd r, wordY_odd r⟩

end Collatz.L5169
