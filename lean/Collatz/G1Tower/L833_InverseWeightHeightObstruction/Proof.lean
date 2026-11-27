/-
Collatz/G1Tower/L833_InverseWeightHeightObstruction/Proof.lean -- proof of
claim L833.

Wiki claim: wiki/theory/g1_tower/L833_inverse_weight_height_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Guard arithmetic: under `z % 3 = 2` the odd inverse `w = (2z-1)/3`
  is a positive integer with `w + 1 = (2/3)(z + 1)` (`odd_inverse_cast`),
  so the second term of `opL` is nonnegative (`opL_ge_even`).
* Even chain: if `t > s`, iterating the even branch gives
  `φ z ≥ c (2^(t-s))^k z^t` (`even_chain`), unbounded in `k` at `z = 1`
  (`exponent_le`); hence `t ≤ s`.
* Odd chain with both terms retained: at `t ≤ s` the odd coefficient
  `(3/2)^s (2/3)^t` is at least one and the even term contributes at
  least `b (z+1)^t` with `b = 2^(-s) c min(1, 2^t) > 0` (`odd_step`).
  Along the integer chain `z_j = M 3^i - 1` (`odd_chain`) this gives
  `φ(2·3^k - 1) ≥ (k b + c)(2·3^k)^t`, so `k b + c ≤ C` for every `k`.
  This merges the card's `t ≥ s` step into the retained-contribution
  step: the accumulation needs only an odd coefficient of at least one.
* `claim` composes these and picks `k > C / b`.
-/
import Collatz.G1Tower.L833_InverseWeightHeightObstruction.Statement

namespace Collatz.L833

/-- Under the guard, the odd inverse `w = (2z-1)/3` satisfies `3 w + 1 = 2 z`,
and `w ≥ 1`. -/
theorem odd_inverse_nat {z : ℕ} (hz : z % 3 = 2) :
    3 * ((2 * z - 1) / 3) + 1 = 2 * z ∧ 1 ≤ (2 * z - 1) / 3 := by
  omega

/-- The odd inverse in ℝ: `w + 1 = (2/3)(z + 1)`. -/
theorem odd_inverse_cast {z : ℕ} (hz : z % 3 = 2) :
    (((2 * z - 1) / 3 : ℕ) : ℝ) + 1 = 2 / 3 * ((z : ℝ) + 1) := by
  have h := (odd_inverse_nat hz).1
  have h' : (3 : ℝ) * (((2 * z - 1) / 3 : ℕ) : ℝ) + 1 = 2 * (z : ℝ) := by
    exact_mod_cast h
  linarith

/-- The second term of the operator is nonnegative, so the even branch
alone bounds `opL` from below. -/
theorem opL_ge_even (s : ℝ) (φ : ℕ → ℝ) (hφ : ∀ z : ℕ, 1 ≤ z → 0 < φ z) (z : ℕ) :
    (2 : ℝ) ^ (-s) * φ (2 * z) ≤ opL s φ z := by
  unfold opL
  split_ifs with hz
  · have hw := (odd_inverse_nat hz).2
    have := hφ _ hw
    have : (0 : ℝ) < (3 / 2 : ℝ) ^ s := Real.rpow_pos_of_pos (by norm_num) s
    nlinarith
  · simp

/-- The even chain: `φ z ≥ c (2^(t-s))^k z^t` for every `z ≥ 1`, when
`t ≥ 0`. -/
theorem even_chain (s t c : ℝ) (φ : ℕ → ℝ) (hφ : ∀ z : ℕ, 1 ≤ z → 0 < φ z)
    (ht : 0 ≤ t) (hc : 0 < c)
    (hlow : ∀ z : ℕ, 1 ≤ z → c * ((z : ℝ) + 1) ^ t ≤ φ z)
    (hop : ∀ z : ℕ, 1 ≤ z → opL s φ z ≤ φ z) (k : ℕ) :
    ∀ z : ℕ, 1 ≤ z → c * ((2 : ℝ) ^ (t - s)) ^ k * (z : ℝ) ^ t ≤ φ z := by
  induction k with
  | zero =>
    intro z hz
    have h1 : (z : ℝ) ^ t ≤ ((z : ℝ) + 1) ^ t :=
      Real.rpow_le_rpow (Nat.cast_nonneg z) (by linarith) ht
    have := hlow z hz
    simp only [pow_zero, mul_one]
    nlinarith
  | succ k ih =>
    intro z hz
    have h2 := ih (2 * z) (by omega)
    have h3 := opL_ge_even s φ hφ z
    have h4 := hop z hz
    have hcast : ((2 * z : ℕ) : ℝ) ^ t = (2 : ℝ) ^ t * (z : ℝ) ^ t := by
      push_cast
      exact Real.mul_rpow (by norm_num) (Nat.cast_nonneg z)
    have hpow : (2 : ℝ) ^ (t - s) = (2 : ℝ) ^ (-s) * (2 : ℝ) ^ t := by
      rw [← Real.rpow_add (by norm_num)]
      ring_nf
    rw [hcast] at h2
    have hs : (0 : ℝ) < (2 : ℝ) ^ (-s) := Real.rpow_pos_of_pos (by norm_num) _
    calc c * ((2 : ℝ) ^ (t - s)) ^ (k + 1) * (z : ℝ) ^ t
        = (2 : ℝ) ^ (-s) * (c * ((2 : ℝ) ^ (t - s)) ^ k * ((2 : ℝ) ^ t * (z : ℝ) ^ t)) := by
          rw [pow_succ, hpow]; ring
      _ ≤ (2 : ℝ) ^ (-s) * φ (2 * z) := mul_le_mul_of_nonneg_left h2 hs.le
      _ ≤ φ z := h3.trans h4

/-- The exponent is forced below the operator parameter: `t ≤ s`. -/
theorem exponent_le (s t c : ℝ) (φ : ℕ → ℝ) (hs : 0 < s)
    (hφ : ∀ z : ℕ, 1 ≤ z → 0 < φ z) (hc : 0 < c)
    (hlow : ∀ z : ℕ, 1 ≤ z → c * ((z : ℝ) + 1) ^ t ≤ φ z)
    (hop : ∀ z : ℕ, 1 ≤ z → opL s φ z ≤ φ z) : t ≤ s := by
  by_contra hts
  rw [not_le] at hts
  have hq : 1 < (2 : ℝ) ^ (t - s) := Real.one_lt_rpow (by norm_num) (sub_pos.2 hts)
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (φ 1 / c) hq
  have h := even_chain s t c φ hφ (by linarith) hc hlow hop n 1 le_rfl
  rw [Nat.cast_one, Real.one_rpow, mul_one] at h
  rw [div_lt_iff₀ hc] at hn
  linarith

/-- One retained odd step at `t ≤ s`: if the odd inverse `w` of a guarded
`z` carries `φ w ≥ A (w+1)^t`, then `φ z ≥ (A + b)(z+1)^t` with
`b = 2^(-s) c min(1, 2^t)`. -/
theorem odd_step (s t c A : ℝ) (φ : ℕ → ℝ) (hts : t ≤ s) (hc : 0 < c) (hA : 0 ≤ A)
    (hlow : ∀ z : ℕ, 1 ≤ z → c * ((z : ℝ) + 1) ^ t ≤ φ z)
    (hop : ∀ z : ℕ, 1 ≤ z → opL s φ z ≤ φ z) {z : ℕ} (hz1 : 1 ≤ z) (hz : z % 3 = 2)
    (hw : A * ((((2 * z - 1) / 3 : ℕ) : ℝ) + 1) ^ t ≤ φ ((2 * z - 1) / 3)) :
    (A + (2 : ℝ) ^ (-s) * c * min 1 ((2 : ℝ) ^ t)) * ((z : ℝ) + 1) ^ t ≤ φ z := by
  have hop' := hop z hz1
  unfold opL at hop'
  simp only [hz, ↓reduceIte] at hop'
  have he := hlow (2 * z) (by omega)
  have hcast : ((2 * z : ℕ) : ℝ) + 1 = 2 * (z : ℝ) + 1 := by push_cast; ring
  rw [hcast] at he
  have hX : 0 ≤ ((z : ℝ) + 1) ^ t := Real.rpow_nonneg (by positivity) t
  -- the even term: `(2z+1)^t ≥ min(1, 2^t) (z+1)^t`
  have h3 : min 1 ((2 : ℝ) ^ t) * ((z : ℝ) + 1) ^ t ≤ (2 * (z : ℝ) + 1) ^ t := by
    rcases le_total 0 t with ht | ht
    · have h1 : ((z : ℝ) + 1) ^ t ≤ (2 * (z : ℝ) + 1) ^ t :=
        Real.rpow_le_rpow (by positivity) (by linarith [(Nat.cast_nonneg z : (0 : ℝ) ≤ z)]) ht
      have h2 : min 1 ((2 : ℝ) ^ t) ≤ 1 := min_le_left _ _
      nlinarith
    · have h1 : (2 * ((z : ℝ) + 1)) ^ t ≤ (2 * (z : ℝ) + 1) ^ t :=
        Real.rpow_le_rpow_of_nonpos (by positivity) (by linarith) ht
      rw [Real.mul_rpow (by norm_num) (by positivity)] at h1
      have h2 : min 1 ((2 : ℝ) ^ t) ≤ (2 : ℝ) ^ t := min_le_right _ _
      nlinarith
  -- the odd term: coefficient `(3/2)^s (2/3)^t ≥ 1`
  have h4 : ((((2 * z - 1) / 3 : ℕ) : ℝ) + 1) ^ t = (2 / 3 : ℝ) ^ t * ((z : ℝ) + 1) ^ t := by
    rw [odd_inverse_cast hz, Real.mul_rpow (by norm_num) (by positivity)]
  have h5 : 1 ≤ (3 / 2 : ℝ) ^ s * (2 / 3 : ℝ) ^ t := by
    have h6 : (3 / 2 : ℝ) ^ t * (2 / 3 : ℝ) ^ t = 1 := by
      rw [← Real.mul_rpow (by norm_num) (by norm_num)]
      norm_num
    have h7 : (3 / 2 : ℝ) ^ t ≤ (3 / 2 : ℝ) ^ s :=
      Real.rpow_le_rpow_of_exponent_le (by norm_num) hts
    have h8 : (0 : ℝ) ≤ (2 / 3 : ℝ) ^ t := Real.rpow_nonneg (by norm_num) t
    nlinarith
  rw [h4] at hw
  have hs2 : (0 : ℝ) < (2 : ℝ) ^ (-s) := Real.rpow_pos_of_pos (by norm_num) _
  have hs3 : (0 : ℝ) < (3 / 2 : ℝ) ^ s := Real.rpow_pos_of_pos (by norm_num) _
  have heven : (2 : ℝ) ^ (-s) * c * min 1 ((2 : ℝ) ^ t) * ((z : ℝ) + 1) ^ t ≤
      (2 : ℝ) ^ (-s) * φ (2 * z) := by
    have : c * (min 1 ((2 : ℝ) ^ t) * ((z : ℝ) + 1) ^ t) ≤ φ (2 * z) :=
      (mul_le_mul_of_nonneg_left h3 hc.le).trans he
    calc (2 : ℝ) ^ (-s) * c * min 1 ((2 : ℝ) ^ t) * ((z : ℝ) + 1) ^ t
        = (2 : ℝ) ^ (-s) * (c * (min 1 ((2 : ℝ) ^ t) * ((z : ℝ) + 1) ^ t)) := by ring
      _ ≤ (2 : ℝ) ^ (-s) * φ (2 * z) := mul_le_mul_of_nonneg_left this hs2.le
  have hodd : A * ((z : ℝ) + 1) ^ t ≤ (3 / 2 : ℝ) ^ s * φ ((2 * z - 1) / 3) := by
    have hAX : 0 ≤ A * ((z : ℝ) + 1) ^ t := mul_nonneg hA hX
    calc A * ((z : ℝ) + 1) ^ t
        ≤ ((3 / 2 : ℝ) ^ s * (2 / 3 : ℝ) ^ t) * (A * ((z : ℝ) + 1) ^ t) :=
          le_mul_of_one_le_left hAX h5
      _ = (3 / 2 : ℝ) ^ s * (A * ((2 / 3 : ℝ) ^ t * ((z : ℝ) + 1) ^ t)) := by ring
      _ ≤ (3 / 2 : ℝ) ^ s * φ ((2 * z - 1) / 3) := mul_le_mul_of_nonneg_left hw hs3.le
  nlinarith

/-- The odd chain `z_j = M 3^i - 1`: each guarded step retains its even
term, so `φ(M 3^i - 1) ≥ (i b + c)(M 3^i)^t` for every `M ≥ 2`. -/
theorem odd_chain (s t c : ℝ) (φ : ℕ → ℝ) (hts : t ≤ s) (hc : 0 < c)
    (hlow : ∀ z : ℕ, 1 ≤ z → c * ((z : ℝ) + 1) ^ t ≤ φ z)
    (hop : ∀ z : ℕ, 1 ≤ z → opL s φ z ≤ φ z) (i : ℕ) :
    ∀ M : ℕ, 2 ≤ M →
      ((i : ℝ) * ((2 : ℝ) ^ (-s) * c * min 1 ((2 : ℝ) ^ t)) + c) *
          (((M * 3 ^ i - 1 : ℕ) : ℝ) + 1) ^ t ≤ φ (M * 3 ^ i - 1) := by
  induction i with
  | zero =>
    intro M hM
    simpa using hlow (M - 1) (by omega)
  | succ i ih =>
    intro M hM
    have hN : M * 3 ^ (i + 1) = 3 * (M * 3 ^ i) := by ring
    have hN1 : 2 ≤ M * 3 ^ i := le_mul_of_le_of_one_le hM (Nat.one_le_pow _ _ (by norm_num))
    have hz : (M * 3 ^ (i + 1) - 1) % 3 = 2 := by rw [hN]; omega
    have hw : (2 * (M * 3 ^ (i + 1) - 1) - 1) / 3 = 2 * M * 3 ^ i - 1 := by
      rw [hN, show 2 * M * 3 ^ i = 2 * (M * 3 ^ i) by ring]
      omega
    have h := ih (2 * M) (by omega)
    rw [← hw] at h
    have hb : (0 : ℝ) ≤ (2 : ℝ) ^ (-s) * c * min 1 ((2 : ℝ) ^ t) := by
      have : (0 : ℝ) < min 1 ((2 : ℝ) ^ t) :=
        lt_min one_pos (Real.rpow_pos_of_pos (by norm_num) t)
      have : (0 : ℝ) < (2 : ℝ) ^ (-s) := Real.rpow_pos_of_pos (by norm_num) _
      positivity
    have hA : (0 : ℝ) ≤ (i : ℝ) * ((2 : ℝ) ^ (-s) * c * min 1 ((2 : ℝ) ^ t)) + c := by
      positivity
    have := odd_step s t c _ φ hts hc hA hlow hop (by rw [hN]; omega) hz h
    push_cast
    convert this using 2
    ring

/-- The claim: no such `t, c, C, φ` exist. -/
theorem claim : statement := by
  intro s hs φ hφ ⟨t, c, C, hc, _hcC, h⟩
  have hlow : ∀ z : ℕ, 1 ≤ z → c * ((z : ℝ) + 1) ^ t ≤ φ z := fun z hz => (h z hz).1
  have hup : ∀ z : ℕ, 1 ≤ z → φ z ≤ C * ((z : ℝ) + 1) ^ t := fun z hz => (h z hz).2.1
  have hop : ∀ z : ℕ, 1 ≤ z → opL s φ z ≤ φ z := fun z hz => (h z hz).2.2
  have hts := exponent_le s t c φ hs hφ hc hlow hop
  set b := (2 : ℝ) ^ (-s) * c * min 1 ((2 : ℝ) ^ t) with hb_def
  have hb : 0 < b := by
    have : (0 : ℝ) < min 1 ((2 : ℝ) ^ t) :=
      lt_min one_pos (Real.rpow_pos_of_pos (by norm_num) t)
    have : (0 : ℝ) < (2 : ℝ) ^ (-s) := Real.rpow_pos_of_pos (by norm_num) _
    positivity
  obtain ⟨k, hk⟩ := exists_nat_gt (C / b)
  rw [div_lt_iff₀ hb] at hk
  have hz1 : 1 ≤ 2 * 3 ^ k - 1 := by
    have := Nat.one_le_pow k 3 (by norm_num)
    omega
  have h1 := odd_chain s t c φ hts hc hlow hop k 2 le_rfl
  have h2 := hup _ hz1
  have hX : (0 : ℝ) < (((2 * 3 ^ k - 1 : ℕ) : ℝ) + 1) ^ t :=
    Real.rpow_pos_of_pos (by positivity) t
  have h3 : (k : ℝ) * b + c ≤ C := le_of_mul_le_mul_right (h1.trans h2) hX
  linarith

end Collatz.L833
