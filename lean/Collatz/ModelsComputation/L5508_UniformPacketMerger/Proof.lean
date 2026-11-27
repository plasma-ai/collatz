/-
Collatz/ModelsComputation/L5508_UniformPacketMerger/Proof.lean -- proof of
claim L5508.

Wiki claim: wiki/theory/models_computation/source_elimination/L5508_uniform_packet_merger
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Rank calculus: `rank (2 x) = rank x` and the valuation reading
  `rank_eq`, `rank_odd_val` for an odd point whose shifted value is
  `3^s` times a `3`-free factor up to a power of two; the base
  inequalities of the rank at `ell = 12` persist for larger `ell`
  (`growth`, `ineq_core`).
* The literal words: the odd run `O^(2 ell + 4)` (`iter_odd_run`) and the
  packet blocks `OOE` (`three_steps`, `iter_packet`, `phase`, with the
  prefix ranks `rank_phase_zero`, `rank_phase_one`).
* The `23`-letter tails as one universal cylinder calculation: a start in
  the cylinder `2^23 t + c` follows the orbit of `c` with the explicit
  affine coefficient (`tail_iter`), the finite data of both tails are
  checked by kernel evaluation (`tailS_data`, `tailU_data`), giving the
  common meeting value (`meet_packet`, `meet_companion`, `meet_value`).
* Tail ranks: at each odd checkpoint the `3`-adic valuation of the
  shifted value is below the valuation of the `Q` term, so the rank is the
  exact rational coefficient form (`tail_core`, `tail_case`, `tail_odd`);
  even checkpoints inherit the rank of the next point (`tail_rank`).
* Assembly: rank formulas and `rho(m) < R` (`rank_packet_eq`,
  `rank_companion`, `companion_lt`, `merger_thm`), the prefix and tail rank
  bound (`source_ranks`), and the infinitude of guarded `K` from an
  explicit Chinese-remainder progression (`exists_K0`, `guards_family`,
  `infinite_K`).
-/
import Collatz.ModelsComputation.L5508_UniformPacketMerger.Statement
import Mathlib

namespace Collatz.L5508

/-! ## Rank calculus -/

theorem oddPart_of_odd {x : ℕ} (hx : x % 2 = 1) : oddPart x = x := by
  have h : padicValNat 2 x = 0 := padicValNat.eq_zero_of_not_dvd (by omega)
  simp [oddPart, h]

theorem oddPart_two_mul {x : ℕ} (hx : x ≠ 0) : oddPart (2 * x) = oddPart x := by
  have h : padicValNat 2 (2 * x) = padicValNat 2 x + 1 := by
    rw [padicValNat.mul (by norm_num) hx]
    simp [add_comm]
  unfold oddPart
  rw [h, pow_succ, mul_comm (2 ^ padicValNat 2 x) 2]
  exact Nat.mul_div_mul_left x _ (by norm_num)

theorem rank_two_mul (x : ℕ) : rank (2 * x) = rank x := by
  rcases Nat.eq_zero_or_pos x with rfl | hx
  · rfl
  · unfold rank
    rw [oddPart_two_mul hx.ne']

theorem rank_eq {x y s w : ℕ} (hy : oddPart x = y) (hyw : y + 1 = 3 ^ s * w)
    (hw : ¬ 3 ∣ w) : rank x = (w : ℚ) * 2 ^ s := by
  have hw0 : w ≠ 0 := by
    rintro rfl
    exact hw (dvd_zero 3)
  have hv : padicValNat 3 (y + 1) = s := by
    rw [hyw, padicValNat.mul (by positivity) hw0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd hw]
    simp
  unfold rank
  rw [hy, hv, hyw]
  push_cast
  rw [div_pow]
  field_simp

/-- Valuation reading for an odd point whose shifted value is `3^s` times a
`3`-free factor, up to a power of two. -/
theorem rank_odd_val {x i s W : ℕ} (hx : x % 2 = 1) (h : 2 ^ i * (x + 1) = 3 ^ s * W)
    (hW : ¬ 3 ∣ W) : rank x * 2 ^ i = 2 ^ s * W := by
  have hdvd : 3 ^ s ∣ x + 1 := by
    have h1 : 3 ^ s ∣ 2 ^ i * (x + 1) := ⟨W, h⟩
    have hc : Nat.Coprime (3 ^ s) (2 ^ i) := Nat.Coprime.pow _ _ (by norm_num)
    exact hc.dvd_of_dvd_mul_left h1
  obtain ⟨Y, hY⟩ := hdvd
  have hYW : 2 ^ i * Y = W := by
    have : 3 ^ s * (2 ^ i * Y) = 3 ^ s * W := by
      rw [← h, hY]; ring
    exact Nat.eq_of_mul_eq_mul_left (by positivity) this
  have hY3 : ¬ 3 ∣ Y := by
    intro hd
    exact hW (hYW ▸ Dvd.dvd.mul_left hd _)
  rw [rank_eq (oddPart_of_odd hx) hY hY3, ← hYW]
  push_cast
  ring

/-- The growth step of the base inequality: if `A * 9^ℓ ≥ B * 8^ℓ` at `ℓ = 12`
then it persists, with the difference non-decreasing. -/
theorem growth {A B : ℤ} (hA : 0 ≤ A) (h0 : 0 ≤ A * 9 ^ 12 - B * 8 ^ 12) :
    ∀ k : ℕ, A * 9 ^ 12 - B * 8 ^ 12 ≤ A * 9 ^ (12 + k) - B * 8 ^ (12 + k) := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    have h9 : (0 : ℤ) ≤ A * 9 ^ (12 + k) := by positivity
    have e9 : (9 : ℤ) ^ (12 + (k + 1)) = 9 * 9 ^ (12 + k) := by ring
    have e8 : (8 : ℤ) ^ (12 + (k + 1)) = 8 * 8 ^ (12 + k) := by ring
    rw [e9, e8]
    nlinarith

theorem ineq_core {ℓ K o i s : ℕ} {w : ℤ} (hℓ : 12 ≤ ℓ) (hK : 0 < K)
    (hb0 : (0 : ℤ) ≤ 3 ^ o * 2 ^ s * 9 ^ 12 - 2 ^ i * 3 ^ s * 8 ^ 12)
    (hb1 : (3 : ℤ) ^ o * 2 ^ s * 9 ^ 12 - 2 ^ i * 3 ^ s * 8 ^ 12 + 2 ^ s * 3 ^ s * w
      + 4 * (2 ^ i * 3 ^ s) ≥ 0) :
    (2 : ℤ) ^ i * 3 ^ s * (8 ^ ℓ * K - 4) ≤ 2 ^ s * (3 ^ o * (9 ^ ℓ * K) + 3 ^ s * w) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hℓ
  have hg := growth (A := 3 ^ o * 2 ^ s) (B := 2 ^ i * 3 ^ s) (by positivity) hb0 k
  have hK1 : (1 : ℤ) ≤ K := by exact_mod_cast hK
  have key : (0 : ℤ) ≤ (K - 1) * (3 ^ o * 2 ^ s * 9 ^ (12 + k) - 2 ^ i * 3 ^ s * 8 ^ (12 + k)) := by
    apply mul_nonneg (by linarith) (by linarith)
  nlinarith

/-! ## The literal tails -/

/-- The number of odd points among the first `i` points of the `T`-orbit
of `c`. -/
def oddCount (c : ℕ) : ℕ → ℕ
  | 0 => 0
  | i + 1 => oddCount c i + collatzT^[i] c % 2

/-- A start differing from `c` by a multiple of `2^23` follows the orbit of
`c` through the first `23` letters, with the affine coefficient
`3^(oddCount c i) * 2^(23 - i)`. -/
theorem tail_iter (c t : ℕ) : ∀ i, i ≤ 23 →
    collatzT^[i] (2 ^ 23 * t + c) =
      3 ^ oddCount c i * 2 ^ (23 - i) * t + collatzT^[i] c := by
  intro i
  induction i with
  | zero => intro _; simp [oddCount]
  | succ i ih =>
    intro hi
    have h := ih (by omega)
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', h]
    obtain ⟨j, hj⟩ : ∃ j, 23 - i = j + 1 := ⟨22 - i, by omega⟩
    have hj' : 23 - (i + 1) = j := by omega
    rw [hj, hj']
    have hA : 3 ^ oddCount c i * 2 ^ (j + 1) * t = 2 * (3 ^ oddCount c i * 2 ^ j * t) := by ring
    rw [hA]
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] c) with hd | hd
    · have hc : oddCount c (i + 1) = oddCount c i := by simp [oddCount, hd]
      rw [hc]
      generalize 3 ^ oddCount c i * 2 ^ j * t = A
      rw [collatzT_of_even (by omega), collatzT_of_even hd]
      omega
    · have hc : oddCount c (i + 1) = oddCount c i + 1 := by simp [oddCount, hd]
      rw [hc, pow_succ]
      have e : 3 ^ oddCount c i * 3 * 2 ^ j * t = 3 * (3 ^ oddCount c i * 2 ^ j * t) := by ring
      rw [e]
      generalize 3 ^ oddCount c i * 2 ^ j * t = A
      rw [collatzT_of_odd (by omega), collatzT_of_odd hd]
      omega

theorem tailS_data : oddCount 3662162 23 = 14 ∧ collatzT^[23] 3662162 = 2088074 := by
  decide +kernel

theorem tailU_data :
    oddCount (81 * 3662167 - 1) 23 = 10 ∧ collatzT^[23] (81 * 3662167 - 1) = 2088074 := by
  decide +kernel

theorem meet_packet {Q t : ℕ} (hQ : Q = 2 ^ 23 * t + 3662167) :
    collatzT^[23] (Q - 5) = 3 ^ 14 * t + 2088074 := by
  have h : Q - 5 = 2 ^ 23 * t + 3662162 := by omega
  rw [h, tail_iter _ _ 23 le_rfl, tailS_data.1, tailS_data.2]
  simp

theorem meet_companion {Q t : ℕ} (hQ : Q = 2 ^ 23 * t + 3662167) :
    collatzT^[23] (81 * Q - 1) = 3 ^ 14 * t + 2088074 := by
  have h : 81 * Q - 1 = 2 ^ 23 * (81 * t) + (81 * 3662167 - 1) := by omega
  rw [h, tail_iter _ _ 23 le_rfl, tailU_data.1, tailU_data.2]
  simp
  ring

/-! ## The literal words `(OOE)^ell` and `O^(2 ell + 4)` -/

theorem iter_odd_run : ∀ i a : ℕ, 0 < a →
    collatzT^[i] (2 ^ i * a - 1) = 3 ^ i * a - 1 := by
  intro i
  induction i with
  | zero => intro a _; simp
  | succ i ih =>
    intro a ha
    rw [Function.iterate_succ_apply]
    have h1 : 2 ^ (i + 1) * a - 1 = 2 * (2 ^ i * a) - 1 := by ring_nf
    have hpos : 0 < 2 ^ i * a := by positivity
    have h2 : collatzT (2 ^ (i + 1) * a - 1) = 2 ^ i * (3 * a) - 1 := by
      rw [collatzT_of_odd (by rw [h1]; omega), h1]
      have : 2 ^ i * (3 * a) = 3 * (2 ^ i * a) := by ring
      rw [this]
      omega
    rw [h2, ih (3 * a) (by omega)]
    ring_nf

theorem three_steps {z : ℕ} (hz : 0 < z) :
    collatzT (8 * z - 5) = 12 * z - 7 ∧ collatzT (12 * z - 7) = 18 * z - 10 ∧
      collatzT (18 * z - 10) = 9 * z - 5 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [collatzT_of_odd (by omega)]; omega
  · rw [collatzT_of_odd (by omega)]; omega
  · rw [collatzT_of_even (by omega)]; omega

theorem iter_packet : ∀ j z : ℕ, 0 < z →
    collatzT^[3 * j] (8 ^ j * z - 5) = 9 ^ j * z - 5 := by
  intro j
  induction j with
  | zero => intro z _; simp
  | succ j ih =>
    intro z hz
    have e : 3 * (j + 1) = 3 * j + 3 := by ring
    rw [e, Function.iterate_add_apply]
    have h3 : collatzT^[3] (8 ^ (j + 1) * z - 5) = 8 ^ j * (9 * z) - 5 := by
      have hp : 0 < 8 ^ j * z := by positivity
      have e1 : 8 ^ (j + 1) * z - 5 = 8 * (8 ^ j * z) - 5 := by ring_nf
      rw [e1]
      have := three_steps hp
      simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
      rw [this.1, this.2.1, this.2.2]
      have : 8 ^ j * (9 * z) = 9 * (8 ^ j * z) := by ring
      rw [this]
    rw [h3, ih (9 * z) (by omega)]
    ring_nf

theorem rank_phase_zero {z : ℕ} (hz : 0 < z) (h3 : z % 3 = 0 ∨ z % 3 = 1) :
    rank (8 * z - 5) = ((8 * z - 4 : ℕ) : ℚ) := by
  have := rank_eq (x := 8 * z - 5) (y := 8 * z - 5) (s := 0) (w := 8 * z - 4)
    (oddPart_of_odd (by omega)) (by omega) (by omega)
  rw [this]
  simp

theorem rank_phase_one {z : ℕ} (hz : 0 < z) (h3 : z % 3 = 0 ∨ z % 3 = 1) :
    rank (12 * z - 7) = ((8 * z - 4 : ℕ) : ℚ) := by
  have := rank_eq (x := 12 * z - 7) (y := 12 * z - 7) (s := 1) (w := 4 * z - 2)
    (oddPart_of_odd (by omega)) (by omega) (by omega)
  rw [this]
  have e : (8 * z - 4 : ℕ) = (4 * z - 2) * 2 := by omega
  rw [e]
  push_cast
  ring

/-- The `j`-th phase of the packet word, `j < ell`: with
`z = 9^j 8^(ell-j-1) K`, the orbit passes `8z-5, 12z-7, 18z-10, 9z-5`. -/
theorem phase {ℓ K j : ℕ} (hK : 0 < K) (hn : 3 ∣ 8 ^ ℓ * K - 5) (hj : j < ℓ) :
    ∃ z : ℕ, 8 ^ ℓ * K ≤ 8 * z ∧ 0 < z ∧ (z % 3 = 0 ∨ z % 3 = 1) ∧
      collatzT^[3 * j] (8 ^ ℓ * K - 5) = 8 * z - 5 ∧
      collatzT^[3 * j + 1] (8 ^ ℓ * K - 5) = 12 * z - 7 ∧
      collatzT^[3 * j + 2] (8 ^ ℓ * K - 5) = 18 * z - 10 ∧
      collatzT^[3 * j + 3] (8 ^ ℓ * K - 5) = 9 * z - 5 := by
  obtain ⟨r, hr⟩ : ∃ r, ℓ - j = r + 1 := ⟨ℓ - j - 1, by omega⟩
  have hℓ : ℓ = j + (r + 1) := by omega
  set z := 9 ^ j * (8 ^ r * K) with hz
  have hz0 : 0 < z := by positivity
  have h8 : 8 ^ ℓ * K = 8 ^ j * (8 * (8 ^ r * K)) := by
    rw [hℓ]; ring
  have hstart : collatzT^[3 * j] (8 ^ ℓ * K - 5) = 8 * z - 5 := by
    rw [h8, iter_packet j _ (by positivity)]
    congr 1
    rw [hz]; ring
  have hmod : z % 3 = 0 ∨ z % 3 = 1 := by
    rcases Nat.eq_zero_or_pos j with h0 | h0
    · right
      have h8z : 8 ^ ℓ * K = 8 * z := by
        rw [h8, hz, h0]; ring
      rw [h8z] at hn
      omega
    · left
      obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
      have h3 : 3 ∣ z := by
        rw [hz, pow_succ]
        exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (by norm_num) _) _
      omega
  have hge : 8 ^ ℓ * K ≤ 8 * z := by
    rw [h8, hz]
    have : 8 ^ j ≤ 9 ^ j := Nat.pow_le_pow_left (by norm_num) j
    calc 8 ^ j * (8 * (8 ^ r * K)) = 8 * (8 ^ j * (8 ^ r * K)) := by ring
      _ ≤ 8 * (9 ^ j * (8 ^ r * K)) := by gcongr
  have hs := three_steps hz0
  refine ⟨z, hge, hz0, hmod, hstart, ?_, ?_, ?_⟩
  · rw [Function.iterate_succ_apply', hstart, hs.1]
  · rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hstart, hs.1, hs.2.1]
  · rw [Function.iterate_succ_apply', Function.iterate_succ_apply', Function.iterate_succ_apply',
      hstart, hs.1, hs.2.1, hs.2.2]

/-! ## Ranks along the tail -/

/-- The rank of an odd tail point whose affine form is
`x = 3^o 2^(23-i) t + d`, with shifted value `3^s w` in the `Q` cylinder
(`2^i (d+1) = 3^o 3662167 + 3^s w`, `3 ∤ w`, `s < o + 24`) and the finite
base inequalities at `ell = 12`. -/
theorem tail_core {ℓ K t o i s d x : ℕ} {w : ℤ} (hℓ : 12 ≤ ℓ) (hK : 0 < K)
    (hQ : 9 ^ ℓ * K = 2 ^ 23 * t + 3662167) (hi : i ≤ 23)
    (hx : x = 3 ^ o * 2 ^ (23 - i) * t + d) (hodd : x % 2 = 1)
    (hg : (2 : ℤ) ^ i * (d + 1) = 3 ^ o * 3662167 + 3 ^ s * w) (hw : ¬ (3 : ℤ) ∣ w)
    (hs : s < o + 24)
    (hb0 : (0 : ℤ) ≤ 3 ^ o * 2 ^ s * 9 ^ 12 - 2 ^ i * 3 ^ s * 8 ^ 12)
    (hb1 : (3 : ℤ) ^ o * 2 ^ s * 9 ^ 12 - 2 ^ i * 3 ^ s * 8 ^ 12 + 2 ^ s * 3 ^ s * w
      + 4 * (2 ^ i * 3 ^ s) ≥ 0) :
    (8 : ℚ) ^ ℓ * K - 4 ≤ rank x := by
  have hQz : (2 : ℤ) ^ 23 * t = 9 ^ ℓ * K - 3662167 := by
    have : ((9 ^ ℓ * K : ℕ) : ℤ) = ((2 ^ 23 * t + 3662167 : ℕ) : ℤ) := by rw [hQ]
    push_cast at this
    linarith
  have h2i : (2 : ℤ) ^ i * 2 ^ (23 - i) = 2 ^ 23 := by
    rw [← pow_add]; congr 1; omega
  have e9 : (3 : ℤ) ^ o * 9 ^ ℓ = 3 ^ s * 3 ^ (o + 2 * ℓ - s) := by
    rw [← pow_add]
    have : (9 : ℤ) ^ ℓ = 3 ^ (2 * ℓ) := by rw [pow_mul]; norm_num
    rw [this, ← pow_add]
    congr 1; omega
  set W : ℤ := 3 ^ (o + 2 * ℓ - s) * K + w with hW
  have hX : (2 : ℤ) ^ i * (x + 1) = 3 ^ s * W := by
    have hxz : (x : ℤ) = 3 ^ o * 2 ^ (23 - i) * t + d := by rw [hx]; push_cast; ring
    calc (2 : ℤ) ^ i * (x + 1)
        = 3 ^ o * (2 ^ i * 2 ^ (23 - i)) * t + 2 ^ i * (d + 1) := by rw [hxz]; ring
      _ = 3 ^ o * (2 ^ 23 * t) + (3 ^ o * 3662167 + 3 ^ s * w) := by rw [h2i, hg]; ring
      _ = 3 ^ o * (9 ^ ℓ * K) + 3 ^ s * w := by rw [hQz]; ring
      _ = 3 ^ s * W := by rw [hW, ← mul_assoc, e9]; ring
  have hWpos : 0 < W := by
    have h1 : (0 : ℤ) < 2 ^ i * (x + 1) := by positivity
    rw [hX] at h1
    exact pos_of_mul_pos_right h1 (by positivity)
  have hW3 : ¬ (3 : ℤ) ∣ W := by
    intro h
    apply hw
    have h1 : (3 : ℤ) ∣ 3 ^ (o + 2 * ℓ - s) * K :=
      Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
    have h2 : (3 : ℤ) ∣ W - 3 ^ (o + 2 * ℓ - s) * K := dvd_sub h h1
    simpa [hW] using h2
  obtain ⟨Wn, hWn⟩ : ∃ Wn : ℕ, (Wn : ℤ) = W := ⟨W.toNat, Int.toNat_of_nonneg hWpos.le⟩
  have hXn : 2 ^ i * (x + 1) = 3 ^ s * Wn := by
    have : ((2 ^ i * (x + 1) : ℕ) : ℤ) = ((3 ^ s * Wn : ℕ) : ℤ) := by
      push_cast; rw [hWn]; exact hX
    exact_mod_cast this
  have hWn3 : ¬ 3 ∣ Wn := by
    intro h
    apply hW3
    rw [← hWn]
    exact_mod_cast h
  have hrank := rank_odd_val hodd hXn hWn3
  have hI := ineq_core (ℓ := ℓ) (K := K) (o := o) (i := i) (s := s) (w := w) hℓ hK hb0 hb1
  have hI' : (2 : ℤ) ^ i * (8 ^ ℓ * K - 4) ≤ 2 ^ s * W := by
    have h3 : (0 : ℤ) < 3 ^ s := by positivity
    have : (3 : ℤ) ^ s * (2 ^ i * (8 ^ ℓ * K - 4)) ≤ 3 ^ s * (2 ^ s * W) := by
      have e : (3 : ℤ) ^ s * (2 ^ s * W) = 2 ^ s * (3 ^ o * (9 ^ ℓ * K) + 3 ^ s * w) := by
        rw [hW]
        have := e9
        calc (3 : ℤ) ^ s * (2 ^ s * (3 ^ (o + 2 * ℓ - s) * K + w))
            = 2 ^ s * (3 ^ s * 3 ^ (o + 2 * ℓ - s) * K + 3 ^ s * w) := by ring
          _ = _ := by rw [← e9]; ring
      rw [e]; linarith
    exact le_of_mul_le_mul_left this h3
  have hIq : (2 : ℚ) ^ i * (8 ^ ℓ * K - 4) ≤ 2 ^ s * (Wn : ℚ) := by
    have : ((2 ^ i * (8 ^ ℓ * K - 4) : ℤ) : ℚ) ≤ ((2 ^ s * W : ℤ) : ℚ) := by exact_mod_cast hI'
    rw [← hWn] at this
    push_cast at this
    exact this
  rw [← hrank] at hIq
  have h2q : (0 : ℚ) < 2 ^ i := by positivity
  exact le_of_mul_le_mul_left (by linarith : (2 : ℚ) ^ i * (8 ^ ℓ * K - 4) ≤ 2 ^ i * rank x) h2q

theorem tail_case {ℓ K t : ℕ} (hℓ : 12 ≤ ℓ) (hK : 0 < K) (hQ : 9 ^ ℓ * K = 2 ^ 23 * t + 3662167)
    (i o s d : ℕ) {w : ℤ} (hi : i ≤ 22) (ho : oddCount 3662162 i = o)
    (hd : collatzT^[i] 3662162 = d) (hodd : d % 2 = 1)
    (hg : (2 : ℤ) ^ i * (d + 1) = 3 ^ o * 3662167 + 3 ^ s * w) (hw : ¬ (3 : ℤ) ∣ w)
    (hs : s < o + 24)
    (hb0 : (0 : ℤ) ≤ 3 ^ o * 2 ^ s * 9 ^ 12 - 2 ^ i * 3 ^ s * 8 ^ 12)
    (hb1 : (3 : ℤ) ^ o * 2 ^ s * 9 ^ 12 - 2 ^ i * 3 ^ s * 8 ^ 12 + 2 ^ s * 3 ^ s * w
      + 4 * (2 ^ i * 3 ^ s) ≥ 0) :
    (8 : ℚ) ^ ℓ * K - 4 ≤ rank (collatzT^[i] (2 ^ 23 * t + 3662162)) := by
  have hx := tail_iter 3662162 t i (by omega)
  rw [ho, hd] at hx
  obtain ⟨j, hj⟩ : ∃ j, 23 - i = j + 1 := ⟨22 - i, by omega⟩
  have hpar : collatzT^[i] (2 ^ 23 * t + 3662162) % 2 = 1 := by
    rw [hx, hj, pow_succ]
    have : 3 ^ o * (2 ^ j * 2) * t = 2 * (3 ^ o * 2 ^ j * t) := by ring
    rw [this]
    omega
  exact tail_core hℓ hK hQ (by omega) hx hpar hg hw hs hb0 hb1

theorem tail_odd {ℓ K t : ℕ} (hℓ : 12 ≤ ℓ) (hK : 0 < K) (hQ : 9 ^ ℓ * K = 2 ^ 23 * t + 3662167)
    (i : ℕ) (hi : i ≤ 22) (hd : collatzT^[i] 3662162 % 2 = 1) :
    (8 : ℚ) ^ ℓ * K - 4 ≤ rank (collatzT^[i] (2 ^ 23 * t + 3662162)) := by
  interval_cases i
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hK hQ 1 0 1 1831081 (w := (-1)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hK hQ 3 1 0 1373311 (w := (-5)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact tail_case hℓ hK hQ 4 2 1 2059967 (w := (-5)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact tail_case hℓ hK hQ 5 3 2 3089951 (w := (-5)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact tail_case hℓ hK hQ 6 4 3 4634927 (w := (-5)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact tail_case hℓ hK hQ 7 5 4 6952391 (w := (-5)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact tail_case hℓ hK hQ 8 6 5 10428587 (w := (-5)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact tail_case hℓ hK hQ 9 7 6 15642881 (w := (-5)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hK hQ 11 8 0 11732161 (w := (-9911)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hK hQ 13 9 0 8799121 (w := (-25637)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hK hQ 15 10 0 6599341 (w := (-60527)) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hK hQ 18 11 1 2474753 (w := 5009) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hK hQ 20 12 0 1856065 (w := 569369) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hK hQ 22 13 0 1392049 (w := 3805259) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)

theorem tail_par (c t i : ℕ) (hi : i ≤ 22) :
    collatzT^[i] (2 ^ 23 * t + c) % 2 = collatzT^[i] c % 2 := by
  rw [tail_iter c t i (by omega)]
  obtain ⟨j, hj⟩ : ∃ j, 23 - i = j + 1 := ⟨22 - i, by omega⟩
  rw [hj, pow_succ]
  have : 3 ^ oddCount c i * (2 ^ j * 2) * t = 2 * (3 ^ oddCount c i * 2 ^ j * t) := by ring
  rw [this]
  omega

/-- Every point of the tail before the meeting has rank at least `R`:
odd points by `tail_odd`, even points through the next point. -/
theorem tail_rank {ℓ K t : ℕ} (hℓ : 12 ≤ ℓ) (hK : 0 < K) (hQ : 9 ^ ℓ * K = 2 ^ 23 * t + 3662167) :
    ∀ k i : ℕ, i + k = 22 →
      (8 : ℚ) ^ ℓ * K - 4 ≤ rank (collatzT^[i] (2 ^ 23 * t + 3662162)) := by
  intro k
  induction k with
  | zero =>
    intro i hi
    obtain rfl : i = 22 := by omega
    exact tail_odd hℓ hK hQ 22 le_rfl (by decide +kernel)
  | succ k ih =>
    intro i hi
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] 3662162) with hd | hd
    · have hnext := ih (i + 1) (by omega)
      have hpar := tail_par 3662162 t i (by omega)
      rw [Function.iterate_succ_apply'] at hnext
      generalize collatzT^[i] (2 ^ 23 * t + 3662162) = x at hnext hpar ⊢
      rw [collatzT_of_even (by omega)] at hnext
      have hx : x = 2 * (x / 2) := by omega
      rw [hx, rank_two_mul]
      exact hnext
    · exact tail_odd hℓ hK hQ i (by omega) hd

/-! ## Assembly -/

theorem guard_t {ℓ K : ℕ} (h : 9 ^ ℓ * K ≡ 3662167 [MOD 2 ^ 23]) :
    ∃ t, 9 ^ ℓ * K = 2 ^ 23 * t + 3662167 := by
  refine ⟨9 ^ ℓ * K / 2 ^ 23, ?_⟩
  have h1 := Nat.div_add_mod (9 ^ ℓ * K) (2 ^ 23)
  have h2 : 9 ^ ℓ * K % 2 ^ 23 = 3662167 := by
    have := h
    unfold Nat.ModEq at this
    rw [this]
    norm_num
  omega

theorem packet_tail {ℓ K t : ℕ} (hK : 0 < K) (hQ : 9 ^ ℓ * K = 2 ^ 23 * t + 3662167) :
    collatzT^[3 * ℓ] (8 ^ ℓ * K - 5) = 2 ^ 23 * t + 3662162 := by
  rw [iter_packet ℓ K hK]
  omega

theorem not_three_dvd_K {ℓ K : ℕ} (hK : 0 < K) (hℓ : 1 ≤ ℓ) (hn : 3 ∣ 8 ^ ℓ * K - 5) :
    ¬ 3 ∣ K := by
  intro h
  have h8 : 3 ∣ 8 ^ ℓ * K := Dvd.dvd.mul_left h _
  have h5 : 5 ≤ 8 ^ ℓ * K := by
    have : 8 ≤ 8 ^ ℓ := Nat.le_self_pow (by omega) 8
    nlinarith
  omega

theorem rank_packet {ℓ K : ℕ} (hK : 0 < K) (hℓ : 1 ≤ ℓ) (hn : 3 ∣ 8 ^ ℓ * K - 5) :
    rank (packetN ℓ K) = (packetN ℓ K : ℚ) + 1 := by
  have h5 : 5 ≤ 8 ^ ℓ * K := by
    have : 8 ≤ 8 ^ ℓ := Nat.le_self_pow (by omega) 8
    nlinarith
  have h2 : 2 ∣ 8 ^ ℓ * K := by
    have : 2 ∣ 8 ^ ℓ := dvd_pow (by norm_num) (by omega)
    exact Dvd.dvd.mul_right this _
  unfold packetN
  have := rank_eq (x := 8 ^ ℓ * K - 5) (y := 8 ^ ℓ * K - 5) (s := 0) (w := 8 ^ ℓ * K - 5 + 1)
    (oddPart_of_odd (by omega)) (by omega) (by omega)
  rw [this]
  simp

theorem rank_companion {ℓ K : ℕ} (hK : 0 < K) (hK3 : ¬ 3 ∣ K) :
    rank (companionM ℓ K) = (companionM ℓ K : ℚ) + 1 := by
  have hp : 0 < 2 ^ (2 * ℓ + 4) * K := by positivity
  have h2 : 2 ∣ 2 ^ (2 * ℓ + 4) * K :=
    Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _
  have h3 : ¬ 3 ∣ 2 ^ (2 * ℓ + 4) * K := by
    intro h
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h with h | h
    · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
      omega
    · exact hK3 h
  unfold companionM
  have := rank_eq (x := 2 ^ (2 * ℓ + 4) * K - 1) (y := 2 ^ (2 * ℓ + 4) * K - 1) (s := 0)
    (w := 2 ^ (2 * ℓ + 4) * K) (oddPart_of_odd (by omega)) (by omega) h3
  rw [this]
  have e : ((2 ^ (2 * ℓ + 4) * K - 1 : ℕ) : ℚ) + 1 = ((2 ^ (2 * ℓ + 4) * K : ℕ) : ℚ) := by
    rw [Nat.cast_sub (by omega)]
    simp
  rw [e]
  simp

theorem companion_lt {ℓ K : ℕ} (hK : 0 < K) (hℓ : 5 ≤ ℓ) (hn : 3 ∣ 8 ^ ℓ * K - 5) :
    companionM ℓ K < packetN ℓ K := by
  unfold companionM packetN
  have hb : 2 * 2 ^ (2 * ℓ + 4) ≤ 8 ^ ℓ := by
    have : 2 * 2 ^ (2 * ℓ + 4) = 2 ^ (2 * ℓ + 5) := by ring
    rw [this]
    have h8 : (8 : ℕ) ^ ℓ = 2 ^ (3 * ℓ) := by rw [pow_mul]; norm_num
    rw [h8]
    exact Nat.pow_le_pow_right (by norm_num) (by omega)
  have ha : 2 ^ 14 ≤ 2 ^ (2 * ℓ + 4) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have h1 : 2 * (2 ^ (2 * ℓ + 4) * K) ≤ 8 ^ ℓ * K := by
    rw [← mul_assoc]; exact Nat.mul_le_mul_right K hb
  have h2 : 2 ^ (2 * ℓ + 4) ≤ 2 ^ (2 * ℓ + 4) * K := Nat.le_mul_of_pos_right _ hK
  omega

theorem meet_value {ℓ K t : ℕ} (hK : 0 < K) (hQ : 9 ^ ℓ * K = 2 ^ 23 * t + 3662167) :
    ((collatzT^[3 * ℓ + 23] (packetN ℓ K) : ℕ) : ℚ) =
      (3 ^ 14 * (9 ^ ℓ * K : ℚ) + 3027169) / 2 ^ 23 ∧
    ((collatzT^[2 * ℓ + 27] (companionM ℓ K) : ℕ) : ℚ) =
      (3 ^ 14 * (9 ^ ℓ * K : ℚ) + 3027169) / 2 ^ 23 := by
  have hQq : (9 ^ ℓ * K : ℚ) = 2 ^ 23 * t + 3662167 := by exact_mod_cast hQ
  have hfin : (3 ^ 14 * (9 ^ ℓ * K : ℚ) + 3027169) / 2 ^ 23 = ((3 ^ 14 * t + 2088074 : ℕ) : ℚ) := by
    rw [hQq]; push_cast; ring
  rw [hfin]
  constructor
  · unfold packetN
    rw [show 3 * ℓ + 23 = 23 + 3 * ℓ by ring, Function.iterate_add_apply, packet_tail hK hQ]
    have h : 2 ^ 23 * t + 3662162 = (9 ^ ℓ * K) - 5 := by omega
    rw [h, meet_packet hQ]
  · unfold companionM
    rw [show 2 * ℓ + 27 = 23 + (2 * ℓ + 4) by ring, Function.iterate_add_apply,
      iter_odd_run (2 * ℓ + 4) K hK]
    have h : 3 ^ (2 * ℓ + 4) * K - 1 = 81 * (9 ^ ℓ * K) - 1 := by
      have : 3 ^ (2 * ℓ + 4) * K = 81 * (9 ^ ℓ * K) := by
        rw [pow_add, pow_mul]; ring
      rw [this]
    rw [h, meet_companion hQ]

theorem phase_ge {ℓ K z : ℕ} (hz0 : 0 < z) (hge : 8 ^ ℓ * K ≤ 8 * z) :
    (8 : ℚ) ^ ℓ * K - 4 ≤ ((8 * z - 4 : ℕ) : ℚ) := by
  have h : ((8 ^ ℓ * K : ℕ) : ℚ) ≤ ((8 * z : ℕ) : ℚ) := by exact_mod_cast hge
  rw [Nat.cast_sub (by omega)]
  push_cast at h ⊢
  linarith

theorem rank_packet_eq {ℓ K : ℕ} (hK : 0 < K) (hℓ : 1 ≤ ℓ) (hn : 3 ∣ 8 ^ ℓ * K - 5) :
    rank (packetN ℓ K) = (8 : ℚ) ^ ℓ * K - 4 := by
  have h5 : 5 ≤ 8 ^ ℓ * K := by
    have : 8 ≤ 8 ^ ℓ := Nat.le_self_pow (by omega) 8
    nlinarith
  rw [rank_packet hK hℓ hn]
  unfold packetN
  rw [Nat.cast_sub h5]
  push_cast
  ring

theorem source_ranks : sourceRanks := by
  intro ℓ K hG hℓ i hi
  obtain ⟨h5, hK, hn, hmod⟩ := hG
  obtain ⟨t, hQ⟩ := guard_t hmod
  rw [rank_packet_eq hK (by omega) hn]
  unfold packetN
  have hP : ∀ j, j ≤ ℓ → (8 : ℚ) ^ ℓ * K - 4 ≤ rank (collatzT^[3 * j] (8 ^ ℓ * K - 5)) := by
    intro j hj
    rcases Nat.lt_or_ge j ℓ with hjl | hjl
    · obtain ⟨z, hge, hz0, hz3, h0, -, -, -⟩ := phase hK hn hjl
      rw [h0, rank_phase_zero hz0 hz3]
      exact phase_ge hz0 hge
    · obtain rfl : j = ℓ := by omega
      rw [packet_tail hK hQ]
      exact tail_rank hℓ hK hQ 22 0 (by omega)
  by_cases hi3 : i < 3 * ℓ
  · obtain ⟨j, r, hr, rfl⟩ : ∃ j r, r < 3 ∧ i = 3 * j + r := ⟨i / 3, i % 3, by omega, by omega⟩
    have hj : j < ℓ := by omega
    obtain ⟨z, hge, hz0, hz3, h0, h1, h2, h3⟩ := phase hK hn hj
    interval_cases r
    · exact hP j hj.le
    · rw [h1, rank_phase_one hz0 hz3]
      exact phase_ge hz0 hge
    · rw [h2]
      have e : 18 * z - 10 = 2 * (9 * z - 5) := by omega
      rw [e, rank_two_mul]
      have := hP (j + 1) (by omega)
      rw [show 3 * (j + 1) = 3 * j + 3 by ring, h3] at this
      exact this
  · obtain ⟨i', rfl⟩ : ∃ i', i = i' + 3 * ℓ := ⟨i - 3 * ℓ, by omega⟩
    rw [Function.iterate_add_apply, packet_tail hK hQ]
    exact tail_rank hℓ hK hQ (22 - i') i' (by omega)

theorem merger_thm : merger := by
  intro ℓ K hG
  obtain ⟨h5, hK, hn, hmod⟩ := hG
  obtain ⟨t, hQ⟩ := guard_t hmod
  have hpr := rank_packet hK (by omega) hn
  refine ⟨hpr, rank_companion hK (not_three_dvd_K hK (by omega) hn), ?_,
    (meet_value hK hQ).1, (meet_value hK hQ).2⟩
  rw [hpr]
  have := companion_lt hK h5 hn
  have : (companionM ℓ K : ℚ) < packetN ℓ K := by exact_mod_cast this
  linarith

theorem guards_family {ℓ K0 : ℕ} (hℓ : 5 ≤ ℓ) (h2 : 9 ^ ℓ * K0 ≡ 3662167 [MOD 2 ^ 23])
    (h3 : 8 ^ ℓ * K0 % 3 = 2) (t : ℕ) : Guards ℓ (K0 + 3 * 2 ^ 23 * (t + 1)) := by
  refine ⟨hℓ, by positivity, ?_, ?_⟩
  · have e : 8 ^ ℓ * (K0 + 3 * 2 ^ 23 * (t + 1)) =
        8 ^ ℓ * K0 + 3 * (8 ^ ℓ * 2 ^ 23 * (t + 1)) := by ring
    have hB : 0 < 8 ^ ℓ * 2 ^ 23 * (t + 1) := by positivity
    rw [e]
    omega
  · have e : 9 ^ ℓ * (K0 + 3 * 2 ^ 23 * (t + 1)) =
        9 ^ ℓ * K0 + 2 ^ 23 * (3 * 9 ^ ℓ * (t + 1)) := by ring
    rw [e]
    unfold Nat.ModEq at h2 ⊢
    rw [Nat.add_mul_mod_self_left]
    exact h2

theorem exists_K0 {ℓ : ℕ} :
    ∃ K0 : ℕ, 9 ^ ℓ * K0 ≡ 3662167 [MOD 2 ^ 23] ∧ 8 ^ ℓ * K0 % 3 = 2 := by
  have hc : Nat.Coprime (9 ^ ℓ) (2 ^ 23) := Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨m, -, hm⟩ := Nat.exists_mul_mod_eq_one_of_coprime hc (by norm_num)
  have hr : 9 ^ ℓ * (m * 3662167) ≡ 3662167 [MOD 2 ^ 23] := by
    unfold Nat.ModEq
    rw [← mul_assoc, Nat.mul_mod, hm]
    norm_num
  have h8 : 8 ^ ℓ % 3 = if ℓ % 2 = 0 then 1 else 2 := by
    rw [Nat.pow_mod]
    norm_num
    obtain ⟨a, rfl | rfl⟩ := Nat.even_or_odd' ℓ
    · rw [pow_mul, Nat.pow_mod]; norm_num
    · rw [pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod]; norm_num
  let b : ℕ := if ℓ % 2 = 0 then 2 else 1
  obtain ⟨K0, hK1, hK2⟩ := Nat.chineseRemainder (n := 2 ^ 23) (m := 3) (by norm_num)
    (m * 3662167) b
  refine ⟨K0, ?_, ?_⟩
  · exact (Nat.ModEq.mul_left _ hK1).trans hr
  · unfold Nat.ModEq at hK2
    rw [Nat.mul_mod, h8, hK2]
    by_cases hp : ℓ % 2 = 0 <;> simp [b, hp]

theorem infinite_K : infinitelyManyK := by
  intro ℓ hℓ
  obtain ⟨K0, h2, h3⟩ := exists_K0 (ℓ := ℓ)
  refine Set.infinite_of_injective_forall_mem
    (f := fun t : ℕ => K0 + 3 * 2 ^ 23 * (t + 1)) ?_ (fun t => guards_family hℓ h2 h3 t)
  intro a b hab
  simp only at hab
  omega

theorem claim : statement :=
  ⟨merger_thm, source_ranks, infinite_K⟩

end Collatz.L5508
