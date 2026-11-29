/-
Collatz/G1Tower/L10773_EqualClockSmallInverse/Proof.lean -- proof of claim
L10773.

Wiki claim: wiki/theory/g1_tower/L10773_equal_clock_small_inverse (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Source congruences: the edge relations along the seed `U` give
  `Q^(u-1) w_i = A^(u-1-i) w_(u-1)` for `w_i = (Q-A) m_i + s`, hence the
  cofactor `z` with `Y z = (Q-A) H n + s` (`cofactor`).
* Numerator extrema: `B S_U = Y - A^u` for the seed and the bound
  `B S_V <= Y - X + A (H-1) Q^(u-1)` for every floor-`h` word of clock
  `h u + E` (`wordS_replicate`, `wordS_le`); block composition of the two
  halves of the cycle (`block_relation`) and the integer bound
  `z <= Z`, `z < (Q/A)^(2u-1)` (`z_core`).
* Clock windows `Q^u < 2^N <= (Q+1)^u` and `(Q-1)^u <= 2^N < Q^u` from
  the product of the edges (`window_pos`, `window_neg`).
* Depth tail: the Rhin-type measure of claim L328 and the logarithmic
  comparison with the windows give `Q - 1 < 540 (du)^14 u` and
  `Y < 1080 (du)^14 |g|` (`log_gap_lower`, `log_gap_upper`,
  `gap_ratio`), and the integer tails `3^d - 1 > 540 d^44` and
  `1080^2 u^42 < 2^(u-1)` (`three_pow_tail`, `two_pow_tail`).
* `claim` assembles the cofactor, its congruences and bounds, the depth
  bound `u > d^2`, the smallness of `z / H` and the least residue.
-/
import Collatz.G1Tower.L10773_EqualClockSmallInverse.Statement
import Collatz.G1Tower.L10762_UnitTollExactClosure.Proof
import Collatz.G1Tower.L328_Rhin87EffectiveMeasure.Proof

namespace Collatz.L10773

theorem block_relation {Q σ : ℤ} {K : List ℕ} {m : ℕ → ℤ}
    (heq : ∀ (i : ℕ) (h : i < K.length), 2 ^ K[i] * m (i + 1) = Q * m i + σ) :
    2 ^ K.sum * m K.length = Q ^ K.length * m 0 + σ * Collatz.L10762.wordS Q K := by
  have := Collatz.L10762.iterate_cycle heq K.length le_rfl
  rwa [List.take_length, Collatz.L10762.partS_length] at this

theorem wordS_replicate (Q : ℤ) (h n : ℕ) :
    (Q - 2 ^ h) * Collatz.L10762.wordS Q (List.replicate n h) = Q ^ n - (2 ^ h) ^ n := by
  induction n with
  | zero => simp [Collatz.L10762.wordS]
  | succ n ih =>
    rw [List.replicate_succ', Collatz.L10762.wordS_append, Collatz.L10762.wordS_singleton,
      List.length_singleton, List.sum_replicate, smul_eq_mul, pow_mul', pow_succ, pow_succ]
    linear_combination Q * ih

theorem sum_ge_of_le {h : ℕ} : ∀ K : List ℕ, (∀ k ∈ K, h ≤ k) → h * K.length ≤ K.sum
  | [], _ => by simp
  | a :: K, hK => by
    have h1 := hK a (by simp)
    have h2 := sum_ge_of_le K (fun k hk => hK k (by simp [hk]))
    simp only [List.length_cons, List.sum_cons]
    nlinarith

theorem wordS_le {Q : ℤ} {h : ℕ} (hQ : (2 : ℤ) ^ h < Q) (K : List ℕ) :
    ∀ (a e : ℕ), (∀ k ∈ a :: K, h ≤ k) → (a :: K).sum = h * (K.length + 1) + e →
      (Q - 2 ^ h) * Collatz.L10762.wordS Q (a :: K) ≤
        Q ^ (K.length + 1) - 2 ^ e * ((2 : ℤ) ^ h) ^ (K.length + 1) +
          2 ^ h * (2 ^ e - 1) * Q ^ K.length := by
  induction K with
  | nil =>
    intro a e hK hsum
    have ha : a = h + e := by simpa using hsum
    have hw : Collatz.L10762.wordS Q [a] = 1 := Collatz.L10762.wordS_singleton Q a
    rw [hw]
    simp only [List.length_nil, zero_add, pow_one, pow_zero]
    nlinarith
  | cons b K' ih =>
    intro a e hK hsum
    have hbK : ∀ k ∈ b :: K', h ≤ k := fun k hk => hK k (by simp [hk])
    have hge := sum_ge_of_le (b :: K') hbK
    have hah : h ≤ a := hK a (by simp)
    set eK := (b :: K').sum - h * (b :: K').length with heK
    have hsumK : (b :: K').sum = h * (b :: K').length + eK := by omega
    have hcE : a - h + eK = e := by
      simp only [List.length_cons, List.sum_cons] at hsum hsumK hge
      have h2 : h * (K'.length + 1 + 1) = h * K'.length + h + h := by ring
      have h3 : h * (K'.length + 1) = h * K'.length + h := by ring
      rw [h2] at hsum
      rw [h3] at hsumK
      omega
    have IH := ih b eK hbK (by simpa using hsumK)
    have hQ0 : 0 < Q := lt_trans (by positivity) hQ
    have hA : (0 : ℤ) < 2 ^ h := by positivity
    have hB : 0 < Q - 2 ^ h := by linarith
    set c := a - h with hc
    have hcexp : (2 : ℤ) ^ a = 2 ^ h * 2 ^ c := by rw [← pow_add]; congr 1; omega
    have hee : (2 : ℤ) ^ e = 2 ^ c * 2 ^ eK := by rw [← pow_add]; congr 1; omega
    have hxy : (2 : ℤ) ^ c ≤ 2 ^ e := by
      apply pow_le_pow_right₀ (by norm_num); omega
    have hword : Collatz.L10762.wordS Q (a :: b :: K') =
        Q ^ (b :: K').length + 2 ^ a * Collatz.L10762.wordS Q (b :: K') := by
      have := Collatz.L10762.wordS_append Q [a] (b :: K')
      simpa [Collatz.L10762.wordS_singleton] using this
    rw [hword]
    have h1 := mul_le_mul_of_nonneg_left IH (show (0 : ℤ) ≤ 2 ^ a by positivity)
    simp only [List.length_cons] at *
    have hnn : 0 ≤ 2 ^ h * (2 ^ e - 2 ^ c) * Q ^ K'.length * (Q - 2 ^ h) := by
      have : (0 : ℤ) ≤ 2 ^ e - 2 ^ c := by linarith
      positivity
    rw [hcexp, hee] at *
    simp only [pow_succ] at *
    nlinarith [h1, hnn]

theorem z_core (Q A H p q s SU SV m0 n z : ℤ) (hs : s = 1 ∨ s = -1) (hA : 2 ≤ A)
    (hAQ : A < Q) (hH : 2 ≤ H) (hp : 0 < p) (hpq : p ≤ q)
    (hsg : 0 < s * (A * p * H - Q * q)) (hSU : (Q - A) * SU = Q * q - A * p)
    (hSV : (Q - A) * SV ≤ Q * q - H * (A * p) + A * (H - 1) * q)
    (R1 : A * p * H * n = Q * q * m0 + s * SU) (R2 : A * p * H * m0 = Q * q * n + s * SV)
    (hz : A * p * z = (Q - A) * m0 + s) (hzpos : 0 < z) :
    s * ((A * p * H) ^ 2 - (Q * q) ^ 2) * z ≤ (H - 1) * q * (Q + A * H) ∧
      s * (A * p * H - Q * q) * p * z ≤ (H - 1) * q ∧ A * p * p * z < Q * q * q ∧
      A * p * p * ((H - 1) * q * (Q + A * H)) <
        Q * q * q * (s * ((A * p * H) ^ 2 - (Q * q) ^ 2)) := by
  have hs2 : s * s = 1 := Collatz.L10762.sq_eq_one_of_toll hs
  have hQ0 : 0 < Q := by linarith
  have hq : 0 < q := by linarith
  have hAp : 0 < A * p := by positivity
  have hX : 0 < A * p * H := by positivity
  have hD : s * ((A * p * H) ^ 2 - (Q * q) ^ 2) * m0 = Q * q * SU + A * p * H * SV := by
    linear_combination s * (A * p * H) * R2 + s * (Q * q) * R1 +
      (Q * q * SU + A * p * H * SV) * hs2
  have e1 : s * ((A * p * H) ^ 2 - (Q * q) ^ 2) * (A * p * z) =
      (Q - A) * (Q * q * SU) + A * p * H * ((Q - A) * SV) + ((A * p * H) ^ 2 - (Q * q) ^ 2) := by
    linear_combination s * ((A * p * H) ^ 2 - (Q * q) ^ 2) * hz + (Q - A) * hD +
      ((A * p * H) ^ 2 - (Q * q) ^ 2) * hs2
  have e2 : (Q - A) * (Q * q * SU) = Q * q * (Q * q - A * p) := by
    linear_combination Q * q * hSU
  have e3 := mul_le_mul_of_nonneg_left hSV hX.le
  have eF : Q * q * (Q * q - A * p) + A * p * H * (Q * q - H * (A * p) + A * (H - 1) * q) +
      ((A * p * H) ^ 2 - (Q * q) ^ 2) = A * p * ((H - 1) * q * (Q + A * H)) := by ring
  have key : s * ((A * p * H) ^ 2 - (Q * q) ^ 2) * (A * p * z) ≤
      A * p * ((H - 1) * q * (Q + A * H)) := by
    linarith [e1, e2, e3, eF]
  have ha : s * ((A * p * H) ^ 2 - (Q * q) ^ 2) * z ≤ (H - 1) * q * (Q + A * H) := by
    refine le_of_mul_le_mul_left ?_ hAp
    linarith
  -- the sign-corrected gap and sum
  have hG : 0 < s * (A * p * H - Q * q) := hsg
  have hfac : s * ((A * p * H) ^ 2 - (Q * q) ^ 2) =
      s * (A * p * H - Q * q) * (A * p * H + Q * q) := by ring
  have hM : p * (Q + A * H) ≤ A * p * H + Q * q := by
    nlinarith [mul_nonneg (sub_nonneg.2 hpq) hQ0.le]
  have hb : s * (A * p * H - Q * q) * p * z ≤ (H - 1) * q := by
    have h0 := mul_nonneg (mul_nonneg hG.le hzpos.le) (sub_nonneg.2 hM)
    have h1 : s * (A * p * H - Q * q) * (p * (Q + A * H)) * z ≤
        s * ((A * p * H) ^ 2 - (Q * q) ^ 2) * z := by
      rw [hfac]
      linarith [h0]
    have hQAH : 0 < Q + A * H := by positivity
    refine le_of_mul_le_mul_right ?_ hQAH
    linarith [h1, ha]
  have hAp2 : 2 ≤ A * p := by nlinarith
  have hY1 : 1 ≤ Q * q := by nlinarith
  have hgap : A * p * (H - 1) < Q * q * (s * (A * p * H - Q * q)) := by
    have hG1 : 1 ≤ s * (A * p * H - Q * q) := hG
    rcases hs with rfl | rfl
    · have g1 : 0 ≤ A * p * H - Q * q - 1 := by linarith
      have := mul_nonneg (sub_nonneg.2 hY1) g1
      linarith
    · have := mul_le_mul_of_nonneg_left hG1 (show (0 : ℤ) ≤ Q * q by linarith)
      linarith
  have hc : A * p * p * z < Q * q * q := by
    have h1 : A * p * (s * (A * p * H - Q * q) * p * z) ≤ A * p * ((H - 1) * q) :=
      mul_le_mul_of_nonneg_left hb hAp.le
    have h2 := mul_lt_mul_of_pos_left hgap hq
    refine lt_of_mul_lt_mul_left ?_ hG.le
    linarith
  have hd : A * p * p * ((H - 1) * q * (Q + A * H)) <
      Q * q * q * (s * ((A * p * H) ^ 2 - (Q * q) ^ 2)) := by
    have hpos : 0 < q * (Q + A * H) * p := by positivity
    have s1 := mul_lt_mul_of_pos_left hgap hpos
    have h3 := mul_le_mul_of_nonneg_left hM
      (mul_nonneg (show (0 : ℤ) ≤ Q * q * q by positivity) hG.le)
    rw [hfac]
    calc A * p * p * ((H - 1) * q * (Q + A * H))
        = q * (Q + A * H) * p * (A * p * (H - 1)) := by ring
      _ < q * (Q + A * H) * p * (Q * q * (s * (A * p * H - Q * q))) := s1
      _ = Q * q * q * (s * (A * p * H - Q * q)) * (p * (Q + A * H)) := by ring
      _ ≤ Q * q * q * (s * (A * p * H - Q * q)) * (A * p * H + Q * q) := h3
      _ = Q * q * q * (s * (A * p * H - Q * q) * (A * p * H + Q * q)) := by ring
  exact ⟨ha, hb, hc, hd⟩

theorem cofactor {Q s : ℤ} {h t E : ℕ} {m : ℕ → ℤ} (hQ : Odd Q) (hE : 1 ≤ E)
    (hodd : ∀ i ≤ t + 1, Odd (m i)) (heq : ∀ i < t, 2 ^ h * m (i + 1) = Q * m i + s)
    (hlast : 2 ^ (h + E) * m (t + 1) = Q * m t + s) :
    ∃ z : ℤ, Q ^ t * z = 2 ^ E * m (t + 1) - m t ∧ Odd z ∧
      ((2 : ℤ) ^ h) ^ (t + 1) * z = (Q - 2 ^ h) * m 0 + s := by
  have hw : ∀ k i, i + k = t →
      Q ^ k * ((Q - 2 ^ h) * m i + s) = ((2 : ℤ) ^ h) ^ k * ((Q - 2 ^ h) * m t + s) := by
    intro k
    induction k with
    | zero => intro i hi; simp at hi; subst hi; simp
    | succ k ih =>
      intro i hi
      have hi' : i < t := by omega
      have h1 := ih (i + 1) (by omega)
      have h2 := heq i hi'
      rw [pow_succ, pow_succ]
      calc Q ^ k * Q * ((Q - 2 ^ h) * m i + s)
          = Q ^ k * (2 ^ h * ((Q - 2 ^ h) * m (i + 1) + s)) := by
            linear_combination (-(Q ^ k) * (Q - 2 ^ h)) * h2
        _ = _ := by linear_combination (2 ^ h) * h1
  have h0 := hw t 0 (by omega)
  set tt := 2 ^ E * m (t + 1) - m t with htt
  have hwt : (Q - 2 ^ h) * m t + s = 2 ^ h * tt := by
    rw [pow_add] at hlast
    rw [htt]
    linear_combination -hlast
  have hmt : Odd (m t) := hodd t (by omega)
  have htto : Odd tt := by
    rw [htt]
    have : Even ((2 : ℤ) ^ E * m (t + 1)) := by
      refine (Even.mul_right ?_ _)
      exact even_two.pow_of_ne_zero (by omega)
    exact this.sub_odd hmt
  have hcop : IsCoprime (Q ^ t) (((2 : ℤ) ^ h) ^ (t + 1)) :=
    IsCoprime.pow (Collatz.L10762.isCoprime_two_of_odd hQ |>.pow_right)
  have hdvd : Q ^ t ∣ tt := by
    refine hcop.dvd_of_dvd_mul_left ?_
    refine ⟨((Q - 2 ^ h) * m 0 + s), ?_⟩
    rw [hwt] at h0
    rw [pow_succ]
    linear_combination -h0
  obtain ⟨z, hz⟩ := hdvd
  have hQt : Q ^ t ≠ 0 := pow_ne_zero _ (by rintro rfl; exact (by decide : ¬ Odd (0 : ℤ)) hQ)
  refine ⟨z, hz.symm, ?_, ?_⟩
  · rw [hz] at htto
    exact (Int.odd_mul.1 htto).2
  · refine mul_left_cancel₀ hQt ?_
    rw [hwt] at h0
    rw [hz] at h0
    linear_combination -h0

theorem window_pos {Q : ℤ} {K : List ℕ} {m : ℕ → ℤ} (hQ : 0 ≤ Q)
    (hpos : ∀ i < K.length, 0 < m i)
    (heq : ∀ (i : ℕ) (h : i < K.length), 2 ^ K[i] * m (i + 1) = Q * m i + 1)
    (hc : m K.length = m 0) (hne : K ≠ []) : 2 ^ K.sum ≤ (Q + 1) ^ K.length := by
  have hlen : 0 < K.length := List.length_pos_iff.2 hne
  have step : ∀ j ≤ K.length, 2 ^ (K.take j).sum * m j ≤ (Q + 1) ^ j * m 0 := by
    intro j
    induction j with
    | zero => intro _; simp
    | succ j ih =>
      intro hj
      have hj' : j < K.length := hj
      have ih' := ih hj'.le
      have hm : 1 ≤ m j := hpos j hj'
      rw [List.sum_take_succ _ _ hj', pow_add, mul_assoc, heq j hj', pow_succ]
      have h2 : (0 : ℤ) < 2 ^ (K.take j).sum := by positivity
      have h3 : 2 ^ (K.take j).sum * (Q * m j + 1) ≤ (Q + 1) * (2 ^ (K.take j).sum * m j) := by
        nlinarith
      calc 2 ^ (K.take j).sum * (Q * m j + 1) ≤ (Q + 1) * (2 ^ (K.take j).sum * m j) := h3
        _ ≤ (Q + 1) * ((Q + 1) ^ j * m 0) := by gcongr
        _ = _ := by ring
  have := step K.length le_rfl
  rw [List.take_length, hc] at this
  exact le_of_mul_le_mul_right this (hpos 0 hlen)

theorem window_neg {Q : ℤ} {K : List ℕ} {m : ℕ → ℤ} (hQ : 1 ≤ Q)
    (hpos : ∀ i < K.length, 0 < m i)
    (heq : ∀ (i : ℕ) (h : i < K.length), 2 ^ K[i] * m (i + 1) = Q * m i + -1)
    (hc : m K.length = m 0) (hne : K ≠ []) : (Q - 1) ^ K.length ≤ 2 ^ K.sum := by
  have hlen : 0 < K.length := List.length_pos_iff.2 hne
  have step : ∀ j ≤ K.length, (Q - 1) ^ j * m 0 ≤ 2 ^ (K.take j).sum * m j := by
    intro j
    induction j with
    | zero => intro _; simp
    | succ j ih =>
      intro hj
      have hj' : j < K.length := hj
      have ih' := ih hj'.le
      have hm : 1 ≤ m j := hpos j hj'
      rw [List.sum_take_succ _ _ hj', pow_add (2 : ℤ), mul_assoc, heq j hj', pow_succ]
      have h2 : (0 : ℤ) < 2 ^ (K.take j).sum := by positivity
      have h3 : (Q - 1) * (2 ^ (K.take j).sum * m j) ≤ 2 ^ (K.take j).sum * (Q * m j + -1) := by
        nlinarith
      calc (Q - 1) ^ j * (Q - 1) * m 0 = (Q - 1) * ((Q - 1) ^ j * m 0) := by ring
        _ ≤ (Q - 1) * (2 ^ (K.take j).sum * m j) := by
          apply mul_le_mul_of_nonneg_left ih'; linarith
        _ ≤ _ := h3
  have := step K.length le_rfl
  rw [List.take_length, hc] at this
  exact le_of_mul_le_mul_right this (hpos 0 hlen)

theorem three_pow_tail (d : ℕ) (hd : 256 ≤ d) : 540 * d ^ 44 + 1 < 3 ^ d := by
  induction d, hd using Nat.le_induction with
  | base => norm_num
  | succ d hd ih =>
    have h1 : 256 * (d + 1) ≤ 257 * d := by omega
    have h2 : (256 * (d + 1)) ^ 44 ≤ (257 * d) ^ 44 := Nat.pow_le_pow_left h1 44
    have h3 : (257 : ℕ) ^ 44 ≤ 3 * 256 ^ 44 := by norm_num
    have h4 : 256 ^ 44 * (d + 1) ^ 44 ≤ 256 ^ 44 * (3 * d ^ 44) := by
      calc 256 ^ 44 * (d + 1) ^ 44 = (256 * (d + 1)) ^ 44 := by ring
        _ ≤ (257 * d) ^ 44 := h2
        _ = 257 ^ 44 * d ^ 44 := by ring
        _ ≤ (3 * 256 ^ 44) * d ^ 44 := Nat.mul_le_mul_right _ h3
        _ = 256 ^ 44 * (3 * d ^ 44) := by ring
    have h5 : (d + 1) ^ 44 ≤ 3 * d ^ 44 := Nat.le_of_mul_le_mul_left h4 (by positivity)
    rw [pow_succ 3 d]
    omega

theorem two_pow_tail (n : ℕ) (hn : 600 ≤ n) : 1080 ^ 2 * n ^ 42 < 2 ^ (n - 1) := by
  induction n, hn using Nat.le_induction with
  | base => decide +kernel
  | succ n hn ih =>
    have h1 : 600 * (n + 1) ≤ 601 * n := by omega
    have h2 : (600 * (n + 1)) ^ 42 ≤ (601 * n) ^ 42 := Nat.pow_le_pow_left h1 42
    have h3 : (601 : ℕ) ^ 42 ≤ 2 * 600 ^ 42 := by norm_num
    have h4 : 600 ^ 42 * (n + 1) ^ 42 ≤ 600 ^ 42 * (2 * n ^ 42) := by
      calc 600 ^ 42 * (n + 1) ^ 42 = (600 * (n + 1)) ^ 42 := by ring
        _ ≤ (601 * n) ^ 42 := h2
        _ = 601 ^ 42 * n ^ 42 := by ring
        _ ≤ (2 * 600 ^ 42) * n ^ 42 := Nat.mul_le_mul_right _ h3
        _ = 600 ^ 42 * (2 * n ^ 42) := by ring
    have h5 : (n + 1) ^ 42 ≤ 2 * n ^ 42 := Nat.le_of_mul_le_mul_left h4 (by positivity)
    have h6 : 2 ^ (n + 1 - 1) = 2 * 2 ^ (n - 1) := by
      have : n + 1 - 1 = (n - 1) + 1 := by omega
      rw [this, pow_succ]; ring
    rw [h6]
    nlinarith

theorem log_gap_lower (q N : ℕ) (hq : 1 ≤ q) :
    Real.log 2 / (360 * (q : ℝ) ^ 14) < |(q : ℝ) * Real.log 3 - N * Real.log 2| := by
  have hm := Collatz.L328.claim.1 (N : ℤ) (q : ℤ) (by exact_mod_cast hq)
  have hq1 : (1 : ℝ) ≤ q := by exact_mod_cast hq
  have hq0 : (0 : ℝ) < q := by linarith
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  simp only [Int.cast_natCast] at hm
  have hL : |Collatz.L328.L3 - (N : ℝ) / q| =
      |(q : ℝ) * Real.log 3 - N * Real.log 2| / (q * Real.log 2) := by
    rw [Collatz.L328.L3, Real.logb, ← abs_of_pos (mul_pos hq0 hl2), ← abs_div]
    congr 1
    field_simp
  rw [hL] at hm
  have hR : (q : ℝ) ^ (143 / 10 : ℝ) ≤ (q : ℝ) ^ (15 : ℕ) := by
    rw [← Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_le hq1 (by norm_num)
  have hRpos : 0 < (q : ℝ) ^ (143 / 10 : ℝ) := Real.rpow_pos_of_pos hq0 _
  have h1 : 1 / (360 * (q : ℝ) ^ 15) ≤ 1 / (360 * (q : ℝ) ^ (143 / 10 : ℝ)) := by
    apply one_div_le_one_div_of_le (by positivity)
    nlinarith
  have h2 := h1.trans_lt hm
  rw [lt_div_iff₀ (mul_pos hq0 hl2)] at h2
  calc Real.log 2 / (360 * (q : ℝ) ^ 14)
      = 1 / (360 * (q : ℝ) ^ 15) * (q * Real.log 2) := by field_simp
    _ < _ := h2

theorem gap_bounds (d u N : ℕ) (hd : 1 ≤ d) (hu : 1 ≤ u) (Q X Y : ℤ) (hQ : Q = 3 ^ d)
    (hX : X = 2 ^ N) (hY : Y = Q ^ u)
    (hw : (Y < X ∧ X ≤ (Q + 1) ^ u) ∨ ((Q - 1) ^ u ≤ X ∧ X < Y)) :
    (Q : ℝ) - 1 < 540 * ((d * u : ℕ) : ℝ) ^ 14 * u ∧
      (Y : ℝ) < 1080 * ((d * u : ℕ) : ℝ) ^ 14 * |(X : ℝ) - Y| := by
  have hq1 : 1 ≤ d * u := Nat.mul_pos hd hu
  have hlow := log_gap_lower (d * u) N hq1
  have hqge : (1 : ℝ) ≤ ((d * u : ℕ) : ℝ) := by exact_mod_cast hq1
  set q : ℝ := ((d * u : ℕ) : ℝ) with hqdef
  have hq14 : (1 : ℝ) ≤ q ^ 14 := one_le_pow₀ hqge
  have hl2 : 2 / 3 < Real.log 2 := by have := Real.log_two_gt_d9; linarith
  have hQ3 : (Q : ℝ) = 3 ^ d := by rw [hQ]; push_cast; rfl
  have hQge : (3 : ℝ) ≤ Q := by
    rw [hQ3]; exact le_self_pow₀ (by norm_num) (by omega)
  have hlogQ : Real.log Q = d * Real.log 3 := by rw [hQ3, Real.log_pow]
  have hx : (X : ℝ) = 2 ^ N := by rw [hX]; push_cast; rfl
  have hy : (Y : ℝ) = (Q : ℝ) ^ u := by rw [hY]; push_cast; rfl
  have hxpos : (0 : ℝ) < X := by rw [hx]; positivity
  have hypos : (0 : ℝ) < Y := by rw [hy]; positivity
  have hlogx : Real.log X = N * Real.log 2 := by rw [hx, Real.log_pow]
  have hlogy : Real.log Y = u * Real.log Q := by rw [hy, Real.log_pow]
  have hT : q * Real.log 3 - N * Real.log 2 = Real.log Y - Real.log X := by
    rw [hlogx, hlogy, hlogQ, hqdef]; push_cast; ring
  rw [hT] at hlow
  have hc : (0 : ℝ) < 360 * q ^ 14 := by positivity
  have hQ1 : (0 : ℝ) < (Q : ℝ) - 1 := by linarith
  have hQ0 : (0 : ℝ) < Q := by linarith
  have hu0 : (0 : ℝ) ≤ u := Nat.cast_nonneg u
  -- the two logarithmic comparisons of consecutive integers
  have hlogup : Real.log ((Q : ℝ) + 1) - Real.log Q ≤ 1 / Q := by
    have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < ((Q : ℝ) + 1) / Q by positivity)
    rw [Real.log_div (by positivity) hQ0.ne'] at this
    have e : ((Q : ℝ) + 1) / Q - 1 = 1 / Q := by field_simp; ring
    linarith
  have hlogdown : Real.log Q - Real.log ((Q : ℝ) - 1) ≤ 1 / ((Q : ℝ) - 1) := by
    have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < (Q : ℝ) / ((Q : ℝ) - 1) by positivity)
    rw [Real.log_div hQ0.ne' hQ1.ne'] at this
    have e : (Q : ℝ) / ((Q : ℝ) - 1) - 1 = 1 / ((Q : ℝ) - 1) := by field_simp; ring
    linarith
  have hQinv : 1 / (Q : ℝ) ≤ 1 / ((Q : ℝ) - 1) :=
    one_div_le_one_div_of_le hQ1 (by linarith)
  -- the bound `|log Y - log X| <= u / (Q - 1)` and the gap bound, by sign
  have hmain : |Real.log Y - Real.log X| ≤ u / ((Q : ℝ) - 1) ∧
      (Y : ℝ) < 1080 * q ^ 14 * |(X : ℝ) - Y| := by
    rcases hw with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · have hxy : (Y : ℝ) < X := by exact_mod_cast h1
      have hxu : (X : ℝ) ≤ ((Q : ℝ) + 1) ^ u := by exact_mod_cast h2
      have hlt : Real.log Y < Real.log X := Real.log_lt_log hypos hxy
      rw [abs_of_neg (by linarith)]
      rw [abs_of_neg (by linarith)] at hlow
      have hlx : Real.log X ≤ u * Real.log ((Q : ℝ) + 1) := by
        rw [← Real.log_pow]; exact Real.log_le_log hxpos hxu
      have h3 : Real.log X - Real.log Y ≤ u / ((Q : ℝ) - 1) := by
        rw [hlogy]
        calc Real.log X - u * Real.log Q ≤ u * Real.log ((Q : ℝ) + 1) - u * Real.log Q := by
              linarith
          _ = u * (Real.log ((Q : ℝ) + 1) - Real.log Q) := by ring
          _ ≤ u * (1 / ((Q : ℝ) - 1)) := by
              apply mul_le_mul_of_nonneg_left (hlogup.trans hQinv) hu0
          _ = _ := by ring
      refine ⟨by linarith, ?_⟩
      have h4 : Real.log X - Real.log Y ≤ (X : ℝ) / Y - 1 := by
        rw [← Real.log_div hxpos.ne' hypos.ne']
        exact Real.log_le_sub_one_of_pos (by positivity)
      have h5 : Real.log 2 / (360 * q ^ 14) < (X : ℝ) / Y - 1 := by linarith
      rw [div_lt_iff₀ hc] at h5
      have h6 : ((X : ℝ) / Y - 1) = ((X : ℝ) - Y) / Y := by field_simp
      rw [h6, div_mul_eq_mul_div, lt_div_iff₀ hypos] at h5
      rw [abs_of_pos (by linarith)]
      nlinarith
    · have hxy : (X : ℝ) < Y := by exact_mod_cast h2
      have hxu : ((Q : ℝ) - 1) ^ u ≤ X := by exact_mod_cast h1
      have hlt : Real.log X < Real.log Y := Real.log_lt_log hxpos hxy
      rw [abs_of_pos (by linarith)]
      rw [abs_of_pos (by linarith)] at hlow
      have hlx : u * Real.log ((Q : ℝ) - 1) ≤ Real.log X := by
        rw [← Real.log_pow]; exact Real.log_le_log (by positivity) hxu
      have h3 : Real.log Y - Real.log X ≤ u / ((Q : ℝ) - 1) := by
        rw [hlogy]
        calc u * Real.log Q - Real.log X ≤ u * Real.log Q - u * Real.log ((Q : ℝ) - 1) := by
              linarith
          _ = u * (Real.log Q - Real.log ((Q : ℝ) - 1)) := by ring
          _ ≤ u * (1 / ((Q : ℝ) - 1)) := by
              apply mul_le_mul_of_nonneg_left hlogdown hu0
          _ = _ := by ring
      refine ⟨h3, ?_⟩
      have h4 : Real.log Y - Real.log X ≤ (Y : ℝ) / X - 1 := by
        rw [← Real.log_div hypos.ne' hxpos.ne']
        exact Real.log_le_sub_one_of_pos (by positivity)
      have h5 : Real.log 2 / (360 * q ^ 14) < (Y : ℝ) / X - 1 := by linarith
      rw [div_lt_iff₀ hc] at h5
      have h6 : ((Y : ℝ) / X - 1) = ((Y : ℝ) - X) / X := by field_simp
      rw [h6, div_mul_eq_mul_div, lt_div_iff₀ hxpos] at h5
      rw [abs_of_neg (by linarith)]
      nlinarith
  obtain ⟨hm1, hm2⟩ := hmain
  refine ⟨?_, hm2⟩
  have h7 : Real.log 2 / (360 * q ^ 14) < u / ((Q : ℝ) - 1) := hlow.trans_le (by
    exact_mod_cast hm1)
  rw [div_lt_div_iff₀ hc hQ1] at h7
  nlinarith

theorem windows {Q s : ℤ} {K : List ℕ} {m : ℕ → ℤ} (hs : s = 1 ∨ s = -1) (hQ : 1 ≤ Q)
    (hpos : ∀ i < K.length, 0 < m i)
    (heq : ∀ (i : ℕ) (h : i < K.length), 2 ^ K[i] * m (i + 1) = Q * m i + s)
    (hc : m K.length = m 0) (hne : K ≠ []) :
    (s = 1 → 2 ^ K.sum ≤ (Q + 1) ^ K.length) ∧ (s = -1 → (Q - 1) ^ K.length ≤ 2 ^ K.sum) := by
  refine ⟨fun h1 => ?_, fun h1 => ?_⟩
  · subst h1; exact window_pos (by linarith) hpos heq hc hne
  · subst h1; exact window_neg hQ hpos heq hc hne

theorem inv_unique {Y s : ℤ} {E : ℕ} (hY : Odd Y) {a b : ℤ} (ha : Y * a ≡ s [ZMOD 2 ^ E])
    (hb : Y * b ≡ s [ZMOD 2 ^ E]) : a ≡ b [ZMOD 2 ^ E] := by
  have hcop : IsCoprime ((2 : ℤ) ^ E) Y :=
    ((Collatz.L10762.isCoprime_two_of_odd hY).symm.pow_left)
  have h1 : Y * a ≡ Y * b [ZMOD 2 ^ E] := ha.trans hb.symm
  have h2 := (Int.modEq_iff_dvd.1 h1)
  rw [← mul_sub] at h2
  exact Int.modEq_iff_dvd.2 (hcop.dvd_of_dvd_mul_left h2)

theorem abs_eq_of_toll {s w : ℝ} (hs : s = 1 ∨ s = -1) (h : 0 < s * w) : |w| = s * w := by
  rcases hs with rfl | rfl
  · rw [abs_of_pos (by simpa using h)]; ring
  · rw [abs_of_neg (by linarith)]; ring

set_option maxHeartbeats 1600000 in
theorem claim : statement := by
  intro Q s h u E V m hQ hh hAQ hs hu hE hsg hcycle hBpos
  obtain ⟨hVlen, hVsum, hVge, hcyc, hodd⟩ := hcycle
  obtain ⟨t, rfl⟩ : ∃ t, u = t + 1 := ⟨u - 1, by omega⟩
  have hXdef : clockX h (t + 1) E = 2 ^ h * (2 ^ h) ^ t * 2 ^ E := by
    simp only [clockX, pow_succ']
  have hYdef : clockY Q (t + 1) = Q * Q ^ t := by
    simp only [clockY, pow_succ']
  have hUdef : seedWord h (t + 1) E = List.replicate t h ++ [h + E] := by
    simp [seedWord]
  set U := seedWord h (t + 1) E with hU
  have hUlen : U.length = t + 1 := by simp [hUdef]
  have hUsum : U.sum = h * (t + 1) + E := by
    simp [hUdef, List.sum_replicate]; ring
  have hWlen : (U ++ V).length = 2 * (t + 1) := by simp [hUlen, hVlen]; ring
  obtain ⟨hpos, hedge, hcl⟩ := hcyc
  have hAge : (2 : ℤ) ≤ 2 ^ h := by
    calc (2 : ℤ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ h := pow_le_pow_right₀ (by norm_num) hh
  have hHge : (2 : ℤ) ≤ 2 ^ E := by
    calc (2 : ℤ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ E := pow_le_pow_right₀ (by norm_num) hE
  have hQ0 : 0 < Q := by linarith
  -- edge relations along `U` and `V`
  have hU_edge : ∀ (i : ℕ) (hi : i < U.length), 2 ^ U[i] * m (i + 1) = Q * m i + s := by
    intro i hi
    have := hedge i (by omega)
    rwa [List.getElem_append_left hi] at this
  have hV_edge : ∀ (i : ℕ) (hi : i < V.length),
      2 ^ V[i] * m (t + 1 + i + 1) = Q * m (t + 1 + i) + s := by
    intro i hi
    have := hedge (U.length + i) (by omega)
    rw [List.getElem_append_right (by omega)] at this
    simpa [hUlen] using this
  have hBU := block_relation hU_edge
  have hBV := block_relation (K := V) (m := fun i => m (t + 1 + i)) (by
    intro i hi
    simpa [Nat.add_assoc] using hV_edge i hi)
  have hXe : (2 : ℤ) ^ (h * (t + 1) + E) = 2 ^ h * (2 ^ h) ^ t * 2 ^ E := by
    rw [pow_add, pow_mul, pow_succ]; ring
  have hmend : m (t + 1 + (t + 1)) = m 0 := by
    have := hcl
    rwa [hWlen, show 2 * (t + 1) = t + 1 + (t + 1) by ring] at this
  have R1 : 2 ^ h * (2 ^ h) ^ t * 2 ^ E * m (t + 1) =
      Q * Q ^ t * m 0 + s * Collatz.L10762.wordS Q U := by
    have := hBU
    rw [hUsum, hUlen, hXe, pow_succ'] at this
    exact this
  have R2 : 2 ^ h * (2 ^ h) ^ t * 2 ^ E * m 0 =
      Q * Q ^ t * m (t + 1) + s * Collatz.L10762.wordS Q V := by
    have := hBV
    simp only [hVsum, hVlen, add_zero] at this
    rw [hmend, hXe, pow_succ'] at this
    exact this
  have hSU : (Q - 2 ^ h) * Collatz.L10762.wordS Q U = Q * Q ^ t - 2 ^ h * (2 ^ h) ^ t := by
    have h1 := wordS_replicate Q h t
    have h2 : Collatz.L10762.wordS Q U = Q * Collatz.L10762.wordS Q (List.replicate t h) +
        (2 ^ h) ^ t := by
      rw [hUdef, Collatz.L10762.wordS_append, Collatz.L10762.wordS_singleton,
        List.length_singleton, List.sum_replicate, smul_eq_mul, pow_mul']
      ring
    rw [h2]
    linear_combination Q * h1
  obtain ⟨a, K', hVa⟩ : ∃ a K', V = a :: K' :=
    List.exists_cons_of_ne_nil (by rintro rfl; simp at hVlen)
  have hK'len : K'.length = t := by
    have := hVlen; rw [hVa] at this; simpa using this
  have hSV : (Q - 2 ^ h) * Collatz.L10762.wordS Q V ≤
      Q * Q ^ t - 2 ^ E * (2 ^ h * (2 ^ h) ^ t) + 2 ^ h * (2 ^ E - 1) * Q ^ t := by
    have := wordS_le hAQ K' a E (by rw [← hVa]; exact hVge) (by
      rw [← hVa, hVsum, hK'len])
    rw [← hVa, hK'len] at this
    simp only [pow_succ'] at this
    linarith
  have hUi : ∀ (i : ℕ) (hi : i < t), U[i]'(by omega) = h := by
    intro i hi
    simp [hUdef, List.getElem_append_left, hi]
  have hUt : U[t]'(by omega) = h + E := by
    simp [hUdef]
  obtain ⟨z, hz1, hz2, hz3⟩ := cofactor (h := h) (t := t) (E := E) (m := m) hQ hE
    (fun i hi => hodd i (by omega))
    (fun i hi => by
      have := hU_edge i (by omega)
      rwa [hUi i hi] at this)
    (by
      have := hU_edge t (by omega)
      rwa [hUt] at this)
  have hzpos : 0 < z := by
    have h0 := hBpos 0 (by omega)
    have hApos : (0 : ℤ) < ((2 : ℤ) ^ h) ^ (t + 1) := by positivity
    rw [← hz3] at h0
    exact pos_of_mul_pos_right h0 hApos.le
  have hsg' : 0 < s * (2 ^ h * (2 ^ h) ^ t * 2 ^ E - Q * Q ^ t) := by
    rw [hXdef, hYdef] at hsg; exact hsg
  have hpq : ((2 : ℤ) ^ h) ^ t ≤ Q ^ t := pow_le_pow_left₀ (by positivity) hAQ.le t
  obtain ⟨hza, hzb, hzc, hzd⟩ := z_core Q (2 ^ h) (2 ^ E) ((2 ^ h) ^ t) (Q ^ t) s
    (Collatz.L10762.wordS Q U) (Collatz.L10762.wordS Q V) (m 0) (m (t + 1)) z hs hAge hAQ hHge
    (by positivity) hpq hsg' hSU hSV R1 R2 (by rw [← hz3, pow_succ']) hzpos
  have hlast : 2 ^ h * 2 ^ E * m (t + 1) = Q * m t + s := by
    have := hU_edge t (by omega)
    rwa [hUt, pow_add] at this
  have hodd1 : Odd ((Q - 2 ^ h) * m (t + 1)) := by
    refine Odd.mul (Odd.sub_even hQ ?_) (hodd (t + 1) (by omega))
    exact even_two.pow_of_ne_zero (by omega)
  obtain ⟨k, hk⟩ := hodd1
  have hXpos : (0 : ℤ) < 2 ^ h * (2 ^ h) ^ t * 2 ^ E := by positivity
  have hYpos : (0 : ℤ) < Q * Q ^ t := by positivity
  have hDpos : 0 < s * ((2 ^ h * (2 ^ h) ^ t * 2 ^ E) ^ 2 - (Q * Q ^ t) ^ 2) := by
    have : s * ((2 ^ h * (2 ^ h) ^ t * 2 ^ E) ^ 2 - (Q * Q ^ t) ^ 2) =
        s * (2 ^ h * (2 ^ h) ^ t * 2 ^ E - Q * Q ^ t) *
          (2 ^ h * (2 ^ h) ^ t * 2 ^ E + Q * Q ^ t) := by ring
    rw [this]
    exact mul_pos hsg' (by linarith)
  have hmod2 : clockY Q (t + 1) * z ≡ s + 2 ^ E [ZMOD 2 * 2 ^ E] := by
    rw [hYdef]
    refine Int.modEq_iff_dvd.2 ⟨-k, ?_⟩
    have e : Q * Q ^ t * z = 2 ^ E * ((Q - 2 ^ h) * m (t + 1)) + s := by
      linear_combination Q * hz1 + hlast
    rw [e, hk]
    ring
  refine ⟨z, ⟨hz3, hzpos, hz2⟩, hmod2, ?_, ?_, ?_, ?_, ?_⟩
  · exact Int.modEq_iff_dvd.2 ⟨-m 0, by rw [hz3]; ring⟩
  · rw [hXdef, hYdef]
    simp only [Nat.add_sub_cancel]
    have hDR : 0 < (s : ℝ) * (((2 : ℝ) ^ h * ((2 : ℝ) ^ h) ^ t * 2 ^ E) ^ 2 -
        ((Q : ℝ) * (Q : ℝ) ^ t) ^ 2) := by exact_mod_cast hDpos
    have hsR : (s : ℝ) = 1 ∨ (s : ℝ) = -1 := by
      rcases hs with rfl | rfl <;> simp
    push_cast
    rw [abs_eq_of_toll hsR hDR, le_div_iff₀ hDR]
    have h' := (Int.cast_le (R := ℝ)).2 hza
    push_cast at h'
    linarith
  · rw [hXdef, hYdef]
    simp only [Nat.add_sub_cancel]
    have e : 2 * (t + 1) - 1 = 2 * t + 1 := by omega
    rw [e]
    have hDR : 0 < (s : ℝ) * (((2 : ℝ) ^ h * ((2 : ℝ) ^ h) ^ t * 2 ^ E) ^ 2 -
        ((Q : ℝ) * (Q : ℝ) ^ t) ^ 2) := by exact_mod_cast hDpos
    have hsR : (s : ℝ) = 1 ∨ (s : ℝ) = -1 := by
      rcases hs with rfl | rfl <;> simp
    push_cast
    rw [abs_eq_of_toll hsR hDR, div_pow, div_lt_div_iff₀ hDR (by positivity)]
    have h' := (Int.cast_lt (R := ℝ)).2 hzd
    push_cast at h'
    have e1 : ((2 : ℝ) ^ h) ^ (2 * t + 1) = 2 ^ h * (2 ^ h) ^ t * (2 ^ h) ^ t := by ring
    have e2 : (Q : ℝ) ^ (2 * t + 1) = Q * (Q : ℝ) ^ t * (Q : ℝ) ^ t := by ring
    rw [e1, e2]
    nlinarith [h']
  · have e : 2 * (t + 1) - 1 = 2 * t + 1 := by omega
    rw [e, div_pow, lt_div_iff₀ (by positivity)]
    have h' := (Int.cast_lt (R := ℝ)).2 hzc
    push_cast at h'
    have e1 : ((2 : ℝ) ^ h) ^ (2 * t + 1) = 2 ^ h * (2 ^ h) ^ t * (2 ^ h) ^ t := by ring
    have e2 : (Q : ℝ) ^ (2 * t + 1) = Q * (Q : ℝ) ^ t * (Q : ℝ) ^ t := by ring
    rw [e1, e2]
    linarith
  · intro d hd hQd
    have hd1 : 1 ≤ d := by omega
    have hQ1 : 1 ≤ Q := by linarith
    have hne : U ++ V ≠ [] := by
      intro h0; have := hWlen; rw [h0] at this; simp at this
    obtain ⟨hw1, hw2⟩ := windows hs hQ1 hpos hedge hcl hne
    have hWsum : (U ++ V).sum = 2 * (h * (t + 1) + E) := by
      rw [List.sum_append, hUsum, hVsum]; ring
    rw [hWsum, hWlen] at hw1 hw2
    have hXN : clockX h (t + 1) E = 2 ^ (h * (t + 1) + E) := by
      rw [hXdef]; exact hXe.symm
    have hYQ : clockY Q (t + 1) = Q ^ (t + 1) := rfl
    have hsq1 : ∀ a b : ℤ, 0 ≤ a → 0 ≤ b → a ^ 2 ≤ b ^ 2 → a ≤ b := by
      intro a b ha hb hab
      by_contra hlt
      have := pow_lt_pow_left₀ (not_le.1 hlt) hb two_ne_zero
      linarith
    have hwin' : (clockY Q (t + 1) < clockX h (t + 1) E ∧
          clockX h (t + 1) E ≤ (Q + 1) ^ (t + 1)) ∨
        ((Q - 1) ^ (t + 1) ≤ clockX h (t + 1) E ∧ clockX h (t + 1) E < clockY Q (t + 1)) := by
      rcases hs with hs1 | hs1
      · left
        refine ⟨by rw [hs1] at hsg; linarith, ?_⟩
        have h1 := hw1 hs1
        rw [hXN]
        refine hsq1 _ _ (by positivity) (by positivity) ?_
        rw [← pow_mul', ← pow_mul']
        simpa [mul_comm] using h1
      · right
        refine ⟨?_, by rw [hs1] at hsg; linarith⟩
        have h1 := hw2 hs1
        rw [hXN]
        refine hsq1 _ _ (by linarith [pow_nonneg (show (0 : ℤ) ≤ Q - 1 by linarith) (t + 1)])
          (by positivity) ?_
        rw [← pow_mul', ← pow_mul']
        simpa [mul_comm] using h1
    obtain ⟨hQb, hYb⟩ := gap_bounds d (t + 1) (h * (t + 1) + E) hd1 (by omega) Q
      (clockX h (t + 1) E) (clockY Q (t + 1)) hQd hXN hYQ hwin'
    have hQ3 : (Q : ℝ) = 3 ^ d := by rw [hQd]; push_cast; rfl
    have hdu : d ^ 2 < t + 1 := by
      by_contra hle
      rw [not_lt] at hle
      have h1 : d * (t + 1) ≤ d ^ 3 := by
        calc d * (t + 1) ≤ d * d ^ 2 := Nat.mul_le_mul_left _ hle
          _ = d ^ 3 := by ring
      have h2 : (((d * (t + 1) : ℕ) : ℝ)) ≤ (d : ℝ) ^ 3 := by exact_mod_cast h1
      have h3 : (((d * (t + 1) : ℕ) : ℝ)) ^ 14 ≤ ((d : ℝ) ^ 3) ^ 14 :=
        pow_le_pow_left₀ (Nat.cast_nonneg _) h2 14
      have h4 : ((t : ℝ) + 1) ≤ (d : ℝ) ^ 2 := by exact_mod_cast hle
      have h6 : (540 : ℝ) * (d : ℝ) ^ 44 + 1 < 3 ^ d := by
        exact_mod_cast three_pow_tail d hd
      have h7 : 540 * (((d * (t + 1) : ℕ) : ℝ)) ^ 14 * ((t : ℝ) + 1) ≤
          540 * ((d : ℝ) ^ 3) ^ 14 * (d : ℝ) ^ 2 := by gcongr
      push_cast at hQb
      have h8 : 540 * ((d : ℝ) ^ 3) ^ 14 * (d : ℝ) ^ 2 = 540 * (d : ℝ) ^ 44 := by ring
      rw [hQ3] at hQb
      push_cast at h7
      linarith
    -- the integer tail for the square of the gap constant
    have hc2 : (1080 : ℝ) ^ 2 * (((d * (t + 1) : ℕ) : ℝ)) ^ 28 < 2 ^ t := by
      have h1 : d ^ 28 ≤ (t + 1) ^ 14 := by
        calc d ^ 28 = (d ^ 2) ^ 14 := by ring
          _ ≤ (t + 1) ^ 14 := Nat.pow_le_pow_left hdu.le 14
      have h2 : (d * (t + 1)) ^ 28 ≤ (t + 1) ^ 42 := by
        calc (d * (t + 1)) ^ 28 = d ^ 28 * (t + 1) ^ 28 := by ring
          _ ≤ (t + 1) ^ 14 * (t + 1) ^ 28 := Nat.mul_le_mul_right _ h1
          _ = (t + 1) ^ 42 := by ring
      have h3 : 600 ≤ t + 1 := by
        have : 256 ^ 2 ≤ d ^ 2 := Nat.pow_le_pow_left hd 2
        omega
      have h4 := two_pow_tail (t + 1) h3
      rw [Nat.add_sub_cancel] at h4
      have h5 : 1080 ^ 2 * (d * (t + 1)) ^ 28 < 2 ^ t :=
        lt_of_le_of_lt (Nat.mul_le_mul_left _ h2) h4
      exact_mod_cast h5
    set c : ℝ := 1080 * (((d * (t + 1) : ℕ) : ℝ)) ^ 14 with hcdef
    set w : ℝ := (2 : ℝ) ^ ((t : ℝ) / 2) with hwdef
    have hw0 : 0 < w := Real.rpow_pos_of_pos (by norm_num) _
    have hw2 : w ^ 2 = 2 ^ t := by
      rw [hwdef, ← Real.rpow_natCast ((2 : ℝ) ^ ((t : ℝ) / 2)) 2,
        ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2)]
      rw [show ((t : ℝ) / 2 * ((2 : ℕ) : ℝ)) = (t : ℝ) by push_cast; ring, Real.rpow_natCast]
    have hcw : c < w := by
      refine lt_of_pow_lt_pow_left₀ 2 hw0.le ?_
      rw [hw2]
      calc c ^ 2 = 1080 ^ 2 * (((d * (t + 1) : ℕ) : ℝ)) ^ 28 := by rw [hcdef]; ring
        _ < _ := hc2
    set R : ℝ := (2 : ℝ) ^ (((h : ℝ) - 1 / 2) * (((t + 1 : ℕ) : ℝ) - 1)) with hRdef
    have hRw : R * w = ((2 : ℝ) ^ h) ^ t := by
      rw [hRdef, hwdef, ← Real.rpow_add (by norm_num : (0 : ℝ) < 2)]
      rw [show ((h : ℝ) - 1 / 2) * (((t + 1 : ℕ) : ℝ) - 1) + (t : ℝ) / 2 = ((h * t : ℕ) : ℝ) by
        push_cast; ring, Real.rpow_natCast, pow_mul]
    have hR1 : 1 ≤ R := by
      rw [hRdef]
      refine Real.one_le_rpow (by norm_num) ?_
      have : (1 : ℝ) ≤ h := by exact_mod_cast hh
      have : (0 : ℝ) ≤ ((t + 1 : ℕ) : ℝ) - 1 := by push_cast; linarith [(Nat.cast_nonneg t : (0 : ℝ) ≤ t)]
      nlinarith
    -- the real forms of the bounds
    have hxc : ((clockX h (t + 1) E : ℤ) : ℝ) = 2 ^ h * (2 ^ h) ^ t * 2 ^ E := by
      rw [hXdef]; push_cast; rfl
    have hyc : ((clockY Q (t + 1) : ℤ) : ℝ) = Q * (Q : ℝ) ^ t := by
      rw [hYdef]; push_cast; rfl
    have hsR : (s : ℝ) = 1 ∨ (s : ℝ) = -1 := by
      rcases hs with rfl | rfl <;> simp
    have hsgR : (0 : ℝ) < (s : ℝ) * (((clockX h (t + 1) E : ℤ) : ℝ) -
        ((clockY Q (t + 1) : ℤ) : ℝ)) := by exact_mod_cast hsg
    have habs := abs_eq_of_toll hsR hsgR
    have hzbR : (s : ℝ) * (2 ^ h * (2 ^ h) ^ t * 2 ^ E - Q * (Q : ℝ) ^ t) *
        ((2 : ℝ) ^ h) ^ t * z ≤ (2 ^ E - 1) * (Q : ℝ) ^ t := by
      have h' := (Int.cast_le (R := ℝ)).2 hzb
      push_cast at h'
      exact h'
    rw [hxc, hyc] at habs hYb
    have hqpos : (0 : ℝ) < (Q : ℝ) ^ t := by positivity
    have hppos : (0 : ℝ) < ((2 : ℝ) ^ h) ^ t := by positivity
    have hzR : (0 : ℝ) < z := by exact_mod_cast hzpos
    have hHR : (0 : ℝ) < 2 ^ E := by positivity
    have hQR : (0 : ℝ) < Q := by exact_mod_cast hQ0
    have hk1 : |((2 : ℝ) ^ h * (2 ^ h) ^ t * 2 ^ E - Q * (Q : ℝ) ^ t)| * ((2 : ℝ) ^ h) ^ t * z <
        2 ^ E * (Q : ℝ) ^ t := by
      rw [habs]
      nlinarith
    have hk2 : ((Q : ℝ) * (Q : ℝ) ^ t) * (((2 : ℝ) ^ h) ^ t * z) <
        c * (2 ^ E * (Q : ℝ) ^ t) := by
      have hc0 : 0 < c := by
        rw [hcdef]
        have : (0 : ℝ) < ((d * (t + 1) : ℕ) : ℝ) := by
          exact_mod_cast Nat.mul_pos hd1 (Nat.succ_pos t)
        positivity
      have hpz : 0 < ((2 : ℝ) ^ h) ^ t * z := by positivity
      have e1 : ((Q : ℝ) * (Q : ℝ) ^ t) * (((2 : ℝ) ^ h) ^ t * z) <
          (c * |((2 : ℝ) ^ h * (2 ^ h) ^ t * 2 ^ E - Q * (Q : ℝ) ^ t)|) *
            (((2 : ℝ) ^ h) ^ t * z) := mul_lt_mul_of_pos_right hYb hpz
      have e2 := mul_lt_mul_of_pos_left hk1 hc0
      linarith
    have hkey : z * ((2 : ℝ) ^ h) ^ t * Q < c * 2 ^ E := by
      have : ((Q : ℝ) ^ t) * (z * ((2 : ℝ) ^ h) ^ t * Q) < (Q : ℝ) ^ t * (c * 2 ^ E) := by
        linarith
      exact lt_of_mul_lt_mul_left this hqpos.le
    have hfin : z * (Q * R) < 2 ^ E := by
      have h1 : z * (Q * R) * w < 2 ^ E * w := by
        calc z * (Q * R) * w = z * Q * (R * w) := by ring
          _ = z * ((2 : ℝ) ^ h) ^ t * Q := by rw [hRw]; ring
          _ < c * 2 ^ E := hkey
          _ < w * 2 ^ E := mul_lt_mul_of_pos_right hcw hHR
          _ = 2 ^ E * w := by ring
      exact lt_of_mul_lt_mul_right h1 hw0.le
    have hQR1 : 1 < (Q : ℝ) * R := by
      have : (3 : ℝ) ≤ Q := by rw [hQ3]; exact le_self_pow₀ (by norm_num) (by omega)
      nlinarith
    have hlt : (z : ℝ) / 2 ^ E < 1 / ((Q : ℝ) * R) := by
      rw [div_lt_div_iff₀ hHR (by positivity)]
      linarith
    have hlt1 : 1 / ((Q : ℝ) * R) < 1 := by
      rw [div_lt_one (by positivity)]; exact hQR1
    have hzH : z < 2 ^ E := by
      have : (z : ℝ) < 2 ^ E := by
        have := hlt.trans hlt1
        rw [div_lt_one hHR] at this
        exact this
      exact_mod_cast this
    have hmodH : clockY Q (t + 1) * z ≡ s [ZMOD 2 ^ E] := by
      have h1 : clockY Q (t + 1) * z ≡ s + 2 ^ E [ZMOD 2 ^ E] :=
        Int.ModEq.of_mul_left 2 hmod2
      refine h1.trans ?_
      simp [Int.ModEq]
    have hYodd : Odd (clockY Q (t + 1)) := by rw [hYdef]; exact hQ.mul (hQ.pow)
    refine ⟨hdu, by positivity, hlt, hlt1, hzpos, hzH, hmodH, ?_, ?_⟩
    · intro w' hw' hYw
      have hm := inv_unique hYodd hYw hmodH
      obtain ⟨k, hk⟩ := Int.modEq_iff_dvd.1 hm
      by_contra hlt'
      rw [not_le] at hlt'
      have hk0 : 0 < k := by
        by_contra hk0
        rw [not_lt] at hk0
        have : (2 : ℤ) ^ E * k ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by positivity) hk0
        linarith
      have : (2 : ℤ) ^ E * 1 ≤ 2 ^ E * k := mul_le_mul_of_nonneg_left hk0 (by positivity)
      linarith
    · intro w' hw' hw'H hYw
      have hm := inv_unique hYodd hYw hmodH
      have hd := Int.modEq_iff_dvd.1 hm
      have h0 : z - w' = 0 := Int.eq_zero_of_abs_lt_dvd hd (by rw [abs_lt]; constructor <;> linarith)
      linarith
