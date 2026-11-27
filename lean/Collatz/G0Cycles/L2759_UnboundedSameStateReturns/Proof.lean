/-
Collatz/G0Cycles/L2759_UnboundedSameStateReturns/Proof.lean -- proof of
claim L2759.

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Crossing exclusion: a pair `(p, q)` with `q + A = 4^L p`, `A` small
  against `p` and `A` outside the open interval `((4^L-1)/9, (4^L-1)/6)`,
  is a strict crossing at no level in either order (`cross_free`).
* The explicit paths: the low path is `x j = 3^j 2^(t+5-j) z`, with rows
  of exponent one; the high path follows the affine signatures
  `(4,32),(4,48),...,(0,7)` of the first ten rows (exponents
  `1,1,1,1,1,3,3,1,3,3`), then the row of exponent 7 (or 9 at `t = 11`),
  the zero-offset pairs `(w, 64 w)`, and the last row of exponent 3. All
  rows are exact identities; the first return is `main_return`.
* The valuation repair: `2^22 Z(R_14 u) = 3^14 Z(u)` gives a strictly
  decreasing 2-adic valuation along any chain of `R_14` returns
  (`no_infinite_chain`).
* Finite chains: a 2-adic lift builds positive inputs with `2^(22 N)
  dividing Z(u)`, which stay in the return cylinder for `N` returns
  (`chain_exists`).
* The fixed points of the maps `R_t` are `2^(t+5)/(2^(t+8) - 3^t)`,
  pairwise distinct.
-/
import Collatz.G0Cycles.L2759_UnboundedSameStateReturns.Statement

namespace Collatz.L2759

theorem hasCrossing_comm {x y : ℕ} (h : HasCrossing x y) : HasCrossing y x := by
  obtain ⟨l, a, h⟩ := h
  exact ⟨l, a, h.symm⟩

theorem cross_free (p q A L : ℕ) (hp : 4 * A ≤ p) (hp1 : 1 ≤ p)
    (hq : q + A = 4 ^ L * p)
    (hA : ¬ (4 ^ L < 9 * A + 1 ∧ 6 * A + 1 < 4 ^ L)) : ¬ HasCrossing p q := by
  rintro ⟨l, a, h | h⟩
  · obtain ⟨hl, hhi, h9, h6⟩ := h
    rcases lt_trichotomy l L with hlL | rfl | hlL
    · have h4 : 4 * 4 ^ l ≤ 4 ^ L := by
        calc 4 * 4 ^ l = 4 ^ (l + 1) := by ring
          _ ≤ 4 ^ L := Nat.pow_le_pow_right (by norm_num) hlL
      have h5 : 4 * 4 ^ l * p ≤ 4 ^ L * p := Nat.mul_le_mul_right p h4
      have h6' : 4 ^ l * p ≥ p := by
        calc 4 ^ l * p ≥ 1 * p := Nat.mul_le_mul_right p (Nat.one_le_pow _ _ (by norm_num))
          _ = p := one_mul p
      have h7 : 4 * (4 ^ l * p) = 4 * 4 ^ l * p := by ring
      omega
    · have : a = A := by omega
      subst this
      exact hA ⟨h9, h6⟩
    · have h4 : 4 * 4 ^ L ≤ 4 ^ l := by
        calc 4 * 4 ^ L = 4 ^ (L + 1) := by ring
          _ ≤ 4 ^ l := Nat.pow_le_pow_right (by norm_num) hlL
      have h5 : 4 * 4 ^ L * p ≤ 4 ^ l * p := Nat.mul_le_mul_right p h4
      have h6' : 4 ^ l * p ≥ 4 ^ l := by
        calc 4 ^ l * p ≥ 4 ^ l * 1 := Nat.mul_le_mul_left _ hp1
          _ = 4 ^ l := mul_one _
      have h7 : 4 * (4 ^ L * p) = 4 * 4 ^ L * p := by ring
      omega
  · obtain ⟨hl, hhi, h9, h6⟩ := h
    have h4 : 4 ≤ 4 ^ l := by
      calc 4 = 4 ^ 1 := by norm_num
        _ ≤ 4 ^ l := Nat.pow_le_pow_right (by norm_num) hl
    have hL : 1 ≤ 4 ^ L := Nat.one_le_pow _ _ (by norm_num)
    have h5 : 1 * p ≤ 4 ^ L * p := Nat.mul_le_mul_right p hL
    have hq3 : 4 * q ≥ 3 * p := by omega
    have h6' : 4 ^ l * (4 * q) ≥ 4 ^ l * (3 * p) := Nat.mul_le_mul_left _ hq3
    have h7 : 4 ^ l * p ≥ 4 * p := Nat.mul_le_mul_right p h4
    have h8 : 4 ^ l * (4 * q) = 4 * (4 ^ l * q) := by ring
    have h9' : 4 ^ l * (3 * p) = 3 * (4 ^ l * p) := by ring
    have h10 : 4 ^ l * p ≥ 4 ^ l := by
      calc 4 ^ l * p ≥ 4 ^ l * 1 := Nat.mul_le_mul_left _ hp1
        _ = 4 ^ l := mul_one _
    omega


/-! The explicit paths -/

/-- Level of the affine signature after `j` rows, `j <= 10`. -/
def sigL : ℕ → ℕ
  | 0 => 4 | 1 => 4 | 2 => 4 | 3 => 4 | 4 => 4 | 5 => 4
  | 6 => 3 | 7 => 2 | 8 => 2 | 9 => 1 | _ => 0

/-- Offset of the affine signature after `j` rows, `j <= 10`. -/
def sigA : ℕ → ℕ
  | 0 => 32 | 1 => 48 | 2 => 72 | 3 => 108 | 4 => 162 | 5 => 243
  | 6 => 91 | 7 => 34 | 8 => 51 | 9 => 19 | _ => 7

/-- The low path: every row has exponent one. -/
def lowP (t z j : ℕ) : ℕ := 3 ^ j * 2 ^ (t + 5 - j) * z

/-- The high path. -/
def highP (t z j : ℕ) : ℕ :=
  if j ≤ 10 then 4 ^ sigL j * lowP t z j - sigA j
  else if j < t then 3 ^ j * 2 ^ (t - 1 - j) * z
  else (3 ^ t * z + 1) / 8

theorem lowP_succ (t z j : ℕ) (hj : j + 1 ≤ t + 5) :
    2 * lowP t z (j + 1) = 3 * lowP t z j := by
  unfold lowP
  have : 2 ^ (t + 5 - j) = 2 * 2 ^ (t + 5 - (j + 1)) := by
    rw [← pow_succ']; congr 1; omega
  rw [this]; ring

theorem lowP_ge (t z j : ℕ) (ht : 11 ≤ t) (hz : 1 ≤ z) (hj : j ≤ 10) :
    65536 ≤ lowP t z j := by
  unfold lowP
  have h1 : 2 ^ j ≤ 3 ^ j := Nat.pow_le_pow_left (by norm_num) j
  have h2 : 2 ^ 16 ≤ 2 ^ (j + (t + 5 - j)) :=
    Nat.pow_le_pow_right (by norm_num) (by omega)
  rw [pow_add] at h2
  have h3 : 2 ^ j * 2 ^ (t + 5 - j) ≤ 3 ^ j * 2 ^ (t + 5 - j) :=
    Nat.mul_le_mul_right _ h1
  have h4 : 3 ^ j * 2 ^ (t + 5 - j) * 1 ≤ 3 ^ j * 2 ^ (t + 5 - j) * z :=
    Nat.mul_le_mul_left _ hz
  norm_num at h2
  omega


/-! Rows -/

theorem lowP_pos (t z j : ℕ) (hz : 1 ≤ z) : 0 < lowP t z j := by
  unfold lowP; positivity

theorem row_low (t z i : ℕ) (hz : 1 ≤ z) (hi : i < t) :
    Row (lowP t z i) (lowP t z (i + 1)) := by
  have h := lowP_succ t z i (by omega)
  refine ⟨lowP_pos t z _ hz, 0, ?_⟩
  norm_num
  omega

theorem row_high_early (t z i : ℕ) (ht : 11 ≤ t) (hz : 1 ≤ z) (hi : i ≤ 9) :
    Row (highP t z i) (highP t z (i + 1)) := by
  have hs := lowP_succ t z i (by omega)
  have hge := lowP_ge t z i ht hz (by omega)
  unfold highP
  have h1 : i ≤ 10 := by omega
  have h2 : i + 1 ≤ 10 := by omega
  simp only [h1, h2, ↓reduceIte]
  generalize lowP t z i = X at *
  generalize lowP t z (i + 1) = X' at *
  interval_cases i <;> simp only [sigL, sigA] <;> norm_num <;>
    first
    | exact ⟨by omega, 0, by norm_num; omega⟩
    | exact ⟨by omega, 1, by norm_num; omega⟩


theorem row_high_ten_eleven (z : ℕ) (hz : 1 ≤ z) (hmod : 3 ^ 11 * z % 8 = 7) :
    Row (highP 11 z 10) (highP 11 z 11) := by
  unfold highP lowP
  simp only [sigL, sigA]
  norm_num
  refine ⟨by omega, 4, ?_⟩
  norm_num
  omega

theorem row_high_ten (t z : ℕ) (ht : 12 ≤ t) (hz : 1 ≤ z) :
    Row (highP t z 10) (highP t z 11) := by
  obtain ⟨s, rfl⟩ : ∃ s, t = s + 12 := ⟨t - 12, by omega⟩
  have h1 : (11 : ℕ) < s + 12 := by omega
  have h2 : ¬ (11 : ℕ) ≤ 10 := by omega
  unfold highP lowP
  simp only [h2, h1, ↓reduceIte, show (10 : ℕ) ≤ 10 from le_refl _]
  have e1 : 2 ^ (s + 12 + 5 - 10) = 2 ^ 7 * 2 ^ s := by
    rw [← pow_add]; congr 1; omega
  have e2 : 2 ^ (s + 12 - 1 - 11) = 2 ^ s := by congr 1
  rw [e1, e2]
  have hpos : 0 < 2 ^ s * z := by positivity
  refine ⟨by positivity, 3, ?_⟩
  simp only [sigL, sigA]
  norm_num
  have h4 : 59049 * (128 * 2 ^ s) * z = 7558272 * (2 ^ s * z) := by ring
  have h5 : 177147 * 2 ^ s * z = 177147 * (2 ^ s * z) := by ring
  rw [h4, h5]
  generalize 2 ^ s * z = m at *
  omega


theorem row_high_mid (t z i : ℕ) (hz : 1 ≤ z) (hi : 11 ≤ i) (hit : i + 1 < t) :
    Row (highP t z i) (highP t z (i + 1)) := by
  have h1 : ¬ i ≤ 10 := by omega
  have h2 : ¬ i + 1 ≤ 10 := by omega
  have h3 : i < t := by omega
  unfold highP
  simp only [h1, h2, h3, hit, ↓reduceIte]
  have e1 : 2 ^ (t - 1 - i) = 2 * 2 ^ (t - 1 - (i + 1)) := by
    rw [← pow_succ']; congr 1; omega
  have hpos : 0 < 3 ^ (i + 1) * 2 ^ (t - 1 - (i + 1)) * z := by positivity
  refine ⟨hpos, 0, ?_⟩
  rw [e1]
  norm_num
  ring

theorem row_high_last (t z : ℕ) (ht : 12 ≤ t) (hmod : 3 ^ t * z % 8 = 7) :
    Row (highP t z (t - 1)) (highP t z t) := by
  have h2 : ¬ t ≤ 10 := by omega
  have h3 : t - 1 < t := by omega
  have h4 : ¬ t < t := lt_irrefl t
  have h5 : ¬ t - 1 ≤ 10 := by omega
  have h6 : 3 ^ (t - 1) * 2 ^ (t - 1 - (t - 1)) * z = 3 ^ (t - 1) * z := by simp
  have h7 : 3 ^ t * z = 3 * (3 ^ (t - 1) * z) := by
    obtain ⟨s, rfl⟩ : ∃ s, t = s + 1 := ⟨t - 1, by omega⟩
    simp only [Nat.add_sub_cancel]; ring
  unfold highP
  simp only [h2, h3, h4, h5, ↓reduceIte, h6]
  rw [h7] at hmod ⊢
  generalize 3 ^ (t - 1) * z = N at *
  refine ⟨by omega, 1, ?_⟩
  norm_num
  omega


/-! No crossing before the return -/

theorem nocross_early (t z j : ℕ) (ht : 11 ≤ t) (hz : 1 ≤ z) (hj1 : 1 ≤ j) (hj : j ≤ 10) :
    ¬ HasCrossing (lowP t z j) (highP t z j) := by
  have hge := lowP_ge t z j ht hz hj
  have h1 : highP t z j = 4 ^ sigL j * lowP t z j - sigA j := by
    unfold highP; simp only [hj, ↓reduceIte]
  generalize lowP t z j = X at *
  refine cross_free X (highP t z j) (sigA j) (sigL j) ?_ (by omega) ?_ ?_
  · interval_cases j <;> simp only [sigA] <;> omega
  · rw [h1]
    interval_cases j <;> simp only [sigA, sigL] <;> omega
  · interval_cases j <;> simp only [sigA, sigL] <;> norm_num

theorem nocross_late (t z j : ℕ) (hz : 1 ≤ z) (hj : 11 ≤ j) (hjt : j < t) :
    ¬ HasCrossing (lowP t z j) (highP t z j) := by
  intro h
  have h1 : ¬ j ≤ 10 := by omega
  have h2 : highP t z j = 3 ^ j * 2 ^ (t - 1 - j) * z := by
    unfold highP; simp only [h1, hjt, ↓reduceIte]
  have h3 : lowP t z j = 64 * highP t z j := by
    rw [h2]; unfold lowP
    have : 2 ^ (t + 5 - j) = 64 * 2 ^ (t - 1 - j) := by
      rw [show (64 : ℕ) = 2 ^ 6 by norm_num, ← pow_add]; congr 1; omega
    rw [this]; ring
  have hpos : 1 ≤ highP t z j := by
    have : 0 < 3 ^ j * 2 ^ (t - 1 - j) * z := by positivity
    omega
  refine cross_free (highP t z j) (lowP t z j) 0 3 (by omega) hpos ?_ ?_
    (hasCrossing_comm h)
  · omega
  · norm_num


/-! The first return -/

theorem highP_zero (t z : ℕ) (ht : 11 ≤ t) (hz : 1 ≤ z) :
    highP t z 0 + 32 = 256 * (2 ^ (t + 5) * z) := by
  have hge := lowP_ge t z 0 ht hz (by omega)
  have h0 : lowP t z 0 = 2 ^ (t + 5) * z := by simp [lowP]
  unfold highP
  simp only [sigL, sigA, Nat.zero_le, ↓reduceIte]
  rw [h0] at hge ⊢
  norm_num
  omega

theorem highP_end (t z : ℕ) (ht : 11 ≤ t) : highP t z t = (3 ^ t * z + 1) / 8 := by
  have h1 : ¬ t ≤ 10 := by omega
  unfold highP
  simp only [h1, lt_irrefl, ↓reduceIte]

theorem return_of_cyl (t u : ℕ) (ht : 11 ≤ t) (h : Cyl t u) : ∃ v : ℕ, Return t u v := by
  obtain ⟨z, hzo, hmod, rfl⟩ := h
  have hz : 1 ≤ z := hzo.pos
  refine ⟨(3 ^ t * z + 1) / 8, ⟨z, hzo, hmod, rfl⟩, ?_, ?_⟩
  · refine ⟨lowP t z, highP t z, by simp [lowP], highP_zero t z ht hz, ?_, ?_, highP_end t z ht, ?_⟩
    · intro i hi
      refine ⟨row_low t z i hz hi, ?_⟩
      by_cases h9 : i ≤ 9
      · exact row_high_early t z i ht hz h9
      · by_cases h10 : i = 10
        · subst h10
          by_cases h11 : t = 11
          · subst h11
            exact row_high_ten_eleven z hz hmod
          · exact row_high_ten t z (by omega) hz
        · by_cases hit : i + 1 < t
          · exact row_high_mid t z i hz (by omega) hit
          · have : i = t - 1 := by omega
            subst this
            have e : t - 1 + 1 = t := by omega
            rw [e]
            exact row_high_last t z (by omega) hmod
    · intro j hj1 hjt
      by_cases hj : j ≤ 10
      · exact nocross_early t z j ht hz hj1 hj
      · exact nocross_late t z j hz (by omega) hjt
    · have hv : lowP t z t = 3 ^ t * 2 ^ 5 * z := by simp [lowP]
      have hN : 3 ^ t * 2 ^ 5 * z = 32 * (3 ^ t * z) := by ring
      rw [highP_end t z ht, hv, hN]
      refine ⟨by norm_num, ?_, by norm_num, by norm_num⟩
      generalize 3 ^ t * z = N at *
      norm_num
      omega
  · have h8 : 8 * ((3 ^ t * z + 1) / 8) = 3 ^ t * z + 1 := by omega
    have h8' : (8 : ℚ) * (((3 ^ t * z + 1) / 8 : ℕ) : ℚ) = 3 ^ t * z + 1 := by
      exact_mod_cast h8
    unfold R
    push_cast
    have e : (3 : ℚ) ^ t * (2 ^ (t + 5) * z) / 2 ^ (t + 8) = 3 ^ t * z / 8 := by
      rw [pow_add 2 t 5, pow_add 2 t 8]
      field_simp
      ring
    rw [e]
    linarith


/-! The valuation repair at t = 14 -/

theorem ret14_data {u v : ℕ} (h : Return 14 u v) :
    ∃ z : ℕ, Odd z ∧ 3 ^ 14 * z % 8 = 7 ∧ u = 2 ^ 19 * z ∧ 8 * v = 3 ^ 14 * z + 1 := by
  obtain ⟨⟨z, hzo, hmod, hu⟩, -, hv⟩ := h
  refine ⟨z, hzo, hmod, by simpa using hu, ?_⟩
  have hu' : (u : ℚ) = 2 ^ 19 * z := by exact_mod_cast (by simpa using hu : u = 2 ^ 19 * z)
  unfold R at hv
  rw [hu'] at hv
  have e : (3 : ℚ) ^ 14 * (2 ^ 19 * z) / 2 ^ (14 + 8) = 3 ^ 14 * z / 8 := by
    norm_num
    ring
  rw [e] at hv
  have : (8 * v : ℚ) = 3 ^ 14 * z + 1 := by rw [hv]; ring
  exact_mod_cast this

theorem Z_return {u v : ℕ} (h : Return 14 u v) : 2 ^ 22 * Z v = 3 ^ 14 * Z u := by
  obtain ⟨z, -, -, hu, hv⟩ := ret14_data h
  subst hu
  unfold Z
  omega

theorem valuation_drop {u v : ℕ} (h : Return 14 u v) :
    (Z v : ℚ) = 3 ^ 14 / 2 ^ 22 * (Z u : ℚ) ∧
      padicValNat 2 (Z v) + 22 = padicValNat 2 (Z u) := by
  have hZ := Z_return h
  have hv0 : Z v ≠ 0 := by unfold Z; omega
  have hu0 : Z u ≠ 0 := by unfold Z; omega
  refine ⟨?_, ?_⟩
  · have : (2 : ℚ) ^ 22 * (Z v : ℚ) = 3 ^ 14 * (Z u : ℚ) := by exact_mod_cast hZ
    field_simp
    linarith
  · have h1 : padicValNat 2 (2 ^ 22 * Z v) = 22 + padicValNat 2 (Z v) := by
      rw [padicValNat.mul (by norm_num) hv0, padicValNat.prime_pow]
    have h2 : padicValNat 2 (3 ^ 14 * Z u) = padicValNat 2 (Z u) := by
      rw [padicValNat.mul (by norm_num) hu0, padicValNat.eq_zero_of_not_dvd (by norm_num)]
      simp
    rw [hZ] at h1
    omega

theorem no_infinite_chain : ¬ ∃ w : ℕ → ℕ, 0 < w 0 ∧ ∀ i : ℕ, Return 14 (w i) (w (i + 1)) := by
  rintro ⟨w, -, hw⟩
  have key : ∀ i : ℕ, padicValNat 2 (Z (w i)) + 22 * i = padicValNat 2 (Z (w 0)) := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      have := (valuation_drop (hw i)).2
      omega
  have := key (padicValNat 2 (Z (w 0)) + 1)
  omega


/-! Finite chains of returns -/

theorem exists_input (N : ℕ) : ∃ u : ℕ, 0 < u ∧ 2 ^ (22 * N) ∣ Z u := by
  induction N with
  | zero => exact ⟨1, one_pos, by simp⟩
  | succ N ih =>
    obtain ⟨u, hu, s, hs⟩ := ih
    have hd : 2 ^ 22 ∣ s + 588665 * ((s * 2785591) % 2 ^ 22) := by omega
    obtain ⟨r, hr⟩ := hd
    refine ⟨u + 2 ^ (22 * N) * ((s * 2785591) % 2 ^ 22), by omega, r, ?_⟩
    have e : Z (u + 2 ^ (22 * N) * ((s * 2785591) % 2 ^ 22)) =
        2 ^ (22 * N) * (s + 588665 * ((s * 2785591) % 2 ^ 22)) := by
      unfold Z at hs ⊢
      calc 588665 * (u + 2 ^ (22 * N) * ((s * 2785591) % 2 ^ 22)) + 524288
          = (588665 * u + 524288) + 588665 * 2 ^ (22 * N) * ((s * 2785591) % 2 ^ 22) := by ring
        _ = _ := by rw [hs]; ring
    rw [e, hr]
    have : 22 * (N + 1) = 22 * N + 22 := by ring
    rw [this, pow_add]
    ring

theorem cyl14_of_dvd (w : ℕ) (h22' : 4194304 ∣ 588665 * w + 524288) : Cyl 14 w := by
  have h1 : 4194304 ∣ 1408713 * (588665 * w + 524288) := Dvd.dvd.mul_left h22' _
  have h1' : 1408713 * (588665 * w + 524288) =
      (w + 524288) + 4194304 * (197711 * w + 176089) := by ring
  rw [h1'] at h1
  have h1'' : 4194304 ∣ w + 524288 := (Nat.dvd_add_left (Dvd.intro _ rfl)).mp h1
  clear h1 h1' h22'
  obtain ⟨k, hk⟩ := h1''
  have h3 : w = 524288 * (w / 524288) := by omega
  have h4 : w / 524288 % 8 = 7 := by omega
  generalize w / 524288 = z at h3 h4
  refine ⟨z, ?_, ?_, ?_⟩
  · rw [Nat.odd_iff]
    omega
  · norm_num
    omega
  · rw [h3]
    norm_num

theorem chain_step (N w : ℕ) (hw : 0 < w) (h : 2 ^ (22 * (N + 1)) ∣ Z w) :
    ∃ v : ℕ, Return 14 w v ∧ w < v ∧ 256 * (w : ℤ) - 32 < 256 * (v : ℤ) - 32 ∧
      0 < v ∧ 2 ^ (22 * N) ∣ Z v := by
  have h22 : 2 ^ 22 ∣ Z w := by
    have hle : 22 ≤ 22 * (N + 1) := by omega
    exact (Nat.pow_dvd_pow 2 hle).trans h
  have hcyl : Cyl 14 w := by
    have h22' : 4194304 ∣ 588665 * w + 524288 := by
      unfold Z at h22; norm_num at h22; exact h22
    exact cyl14_of_dvd w h22'
  obtain ⟨v, hv⟩ := return_of_cyl 14 w (by norm_num) hcyl
  obtain ⟨z, -, -, hu, hv8⟩ := ret14_data hv
  have hZ := Z_return hv
  refine ⟨v, hv, ?_, ?_, ?_, ?_⟩
  · subst hu; omega
  · subst hu; omega
  · subst hu; omega
  · obtain ⟨c, hc⟩ := h
    have e : 22 * (N + 1) = 22 * N + 22 := by ring
    rw [e, pow_add] at hc
    rw [hc] at hZ
    refine ⟨3 ^ 14 * c, ?_⟩
    have h2 : 0 < 2 ^ 22 := by positivity
    apply Nat.eq_of_mul_eq_mul_left h2
    rw [hZ]
    ring

theorem chain_exists (N : ℕ) : ∀ w : ℕ, 0 < w → 2 ^ (22 * N) ∣ Z w →
    ∃ s : ℕ → ℕ, s 0 = w ∧ ∀ i < N, Return 14 (s i) (s (i + 1)) ∧ s i < s (i + 1) ∧
      256 * (s i : ℤ) - 32 < 256 * (s (i + 1) : ℤ) - 32 := by
  induction N with
  | zero => intro w _ _; exact ⟨fun _ => w, rfl, fun i hi => absurd hi (Nat.not_lt_zero _)⟩
  | succ N ih =>
    intro w hw h
    obtain ⟨v, hret, hlt, hlt', hv, hdvd⟩ := chain_step N w hw h
    obtain ⟨s, hs0, hs⟩ := ih v hv hdvd
    refine ⟨fun i => Nat.casesOn i w (fun j => s j), rfl, ?_⟩
    intro i hi
    cases i with
    | zero => simp only; rw [hs0] at *; exact ⟨hret, hlt, hlt'⟩
    | succ j => exact hs j (by omega)

/-! Fixed points -/

theorem denom_ne (t : ℕ) : (2 : ℚ) ^ (t + 8) - 3 ^ t ≠ 0 := by
  intro h
  have h' : (2 : ℕ) ^ (t + 8) = 3 ^ t := by
    have : (2 : ℚ) ^ (t + 8) = 3 ^ t := by linarith
    exact_mod_cast this
  have h2 : 2 ∣ 3 ^ t := by rw [← h']; exact dvd_pow_self 2 (by omega)
  have h3 : 2 ∣ 3 := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h2
  omega

theorem R_fixed_iff (t : ℕ) (p : ℚ) :
    R t p = p ↔ p * (2 ^ (t + 8) - 3 ^ t) = 2 ^ (t + 5) := by
  have h8 : (2 : ℚ) ^ (t + 8) = 2 ^ (t + 5) * 8 := by rw [pow_add, pow_add]; norm_num; ring
  have hne : (2 : ℚ) ^ (t + 8) ≠ 0 := by positivity
  unfold R
  constructor
  · intro h
    field_simp at h
    rw [h8] at h ⊢
    linarith
  · intro h
    field_simp
    rw [h8] at h ⊢
    linarith

theorem fixed_point_unique (t : ℕ) : ∃! p : ℚ, R t p = p := by
  refine ⟨2 ^ (t + 5) / (2 ^ (t + 8) - 3 ^ t), ?_, ?_⟩
  · show R t _ = _
    rw [R_fixed_iff]
    field_simp [denom_ne t]
  · intro q hq
    rw [R_fixed_iff] at hq
    field_simp [denom_ne t]
    linarith

theorem fixed_point_injective (t s : ℕ) (p : ℚ) (ht : R t p = p) (hs : R s p = p) : t = s := by
  rw [R_fixed_iff] at ht hs
  have h : (2 : ℚ) ^ (t + 5) * 3 ^ s = 2 ^ (s + 5) * 3 ^ t := by
    have e1 : (2 : ℚ) ^ (t + 5) * (2 ^ (s + 8) - 3 ^ s) =
        2 ^ (s + 5) * (2 ^ (t + 8) - 3 ^ t) := by
      rw [← hs, ← ht]; ring
    have h8t : (2 : ℚ) ^ (t + 8) = 2 ^ (t + 5) * 8 := by rw [pow_add, pow_add]; norm_num; ring
    have h8s : (2 : ℚ) ^ (s + 8) = 2 ^ (s + 5) * 8 := by rw [pow_add, pow_add]; norm_num; ring
    rw [h8t, h8s] at e1
    linarith
  have h' : 2 ^ (t + 5) * 3 ^ s = 2 ^ (s + 5) * 3 ^ t := by exact_mod_cast h
  have key : ∀ a b : ℕ, a < b → 2 ^ a * 3 ^ b = 2 ^ b * 3 ^ a → False := by
    intro a b hab hh
    obtain ⟨d, rfl⟩ : ∃ d, b = a + (d + 1) := ⟨b - a - 1, by omega⟩
    have hpos : 0 < 2 ^ a * 3 ^ a := by positivity
    have : 3 ^ (d + 1) = 2 ^ (d + 1) := by
      apply Nat.eq_of_mul_eq_mul_left hpos
      calc 2 ^ a * 3 ^ a * 3 ^ (d + 1) = 2 ^ a * 3 ^ (a + (d + 1)) := by ring
        _ = 2 ^ (a + (d + 1)) * 3 ^ a := hh
        _ = 2 ^ a * 3 ^ a * 2 ^ (d + 1) := by ring
    have := Nat.pow_left_injective (Nat.succ_ne_zero d) this
    omega
  rcases lt_trichotomy t s with hts | hts | hts
  · exfalso
    exact key t s hts (by
      have : 2 ^ t * 32 * 3 ^ s = 2 ^ s * 32 * 3 ^ t := by
        calc 2 ^ t * 32 * 3 ^ s = 2 ^ (t + 5) * 3 ^ s := by ring
          _ = 2 ^ (s + 5) * 3 ^ t := h'
          _ = 2 ^ s * 32 * 3 ^ t := by ring
      nlinarith)
  · exact hts
  · exfalso
    exact key s t hts (by
      have : 2 ^ t * 32 * 3 ^ s = 2 ^ s * 32 * 3 ^ t := by
        calc 2 ^ t * 32 * 3 ^ s = 2 ^ (t + 5) * 3 ^ s := by ring
          _ = 2 ^ (s + 5) * 3 ^ t := h'
          _ = 2 ^ s * 32 * 3 ^ t := by ring
      nlinarith)

/-! The claim -/

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, no_infinite_chain, ?_, ?_⟩
  · intro t ht u hu
    exact return_of_cyl t u ht hu
  · intro N
    obtain ⟨u, hu, hd⟩ := exists_input N
    obtain ⟨w, hw0, hw⟩ := chain_exists N u hu hd
    exact ⟨u, hu, w, hw0, hw⟩
  · intro u v h
    exact valuation_drop h
  · intro t _
    exact fixed_point_unique t
  · intro t s _ _ p ht hs
    exact fixed_point_injective t s p ht hs

end Collatz.L2759
