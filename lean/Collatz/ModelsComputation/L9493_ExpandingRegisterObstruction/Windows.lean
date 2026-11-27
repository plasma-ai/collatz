/-
Collatz/ModelsComputation/L9493_ExpandingRegisterObstruction/Windows.lean -- the
averaged window contradiction for claim L9493.

Wiki claim: wiki/theory/models_computation/L9493_expanding_register_obstruction.

The common endgame of the three readout classes (sections 2, 4 and 5 of the
card's proof): a logarithmic readout `F` that is bracketed by base-six windows
of length `ℓ` with a positive mean per window and a small averaged
deviation, and that loses at most a constant along the literal odd chain
`3·2^R u - 1 → 3^(R+1) u - 1`, is impossible. The two endpoint progressions
are averaged with the window counts of the Lean proof of claim L9491; the
target numerals are longer by about `R log_6(3/2)` digits, which the fixed
loss cannot absorb.
-/
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Statement
import Collatz.ModelsComputation.L9491_MixedRadixAdditiveObstruction.Proof

namespace Collatz.L9493

open L9491

/-! ## Shared facts -/

/-- A paying natural readout pays in the sense of claim L9492. -/
theorem paysUnitEdges_of_pays {h : ℕ → ℕ} (hp : Pays fun n => (h n : ℝ)) :
    L9492.PaysUnitEdges h := by
  intro n hn h3
  have hs := hp n hn h3
  rw [haltedT_eq (by omega)] at hs
  have h0 : (0 : ℝ) ≤ ((n % 2 : ℕ) : ℝ) := Nat.cast_nonneg _
  constructor
  · have : (h (collatzT n) : ℝ) ≤ h n := by linarith
    exact_mod_cast this
  · intro hodd
    rw [hodd] at hs
    have : (h (collatzT n) : ℝ) + 1 ≤ h n := by push_cast at hs; linarith
    exact_mod_cast this

theorem six_ne_two_pow : ∀ m : ℕ, 6 ≠ 2 ^ m := by
  intro m hm
  have : 3 ∣ 2 ^ m := hm ▸ (by norm_num : 3 ∣ 6)
  exact absurd (Nat.Prime.dvd_of_dvd_pow Nat.prime_three this) (by norm_num)

/-- A window below the top of a numeral is part of it. -/
theorem mem_numeral_of_window {x i ℓ : ℕ} (hx : 6 ^ (i + ℓ) ≤ x) {a : Fin 6}
    (ha : a ∈ pad 6 ℓ (x / 6 ^ i)) : a ∈ numeral 6 x := by
  rw [numeral_eq_pad_append (by norm_num) (i + ℓ) hx, pad_add]
  simp [ha]

/-- The odd chain in logarithms, for a paying readout positive on the
targets. -/
theorem log_chain {h : ℕ → ℝ} (hp : Pays h) (R u : ℕ) (hu : 1 ≤ u)
    (hpos : 0 < h (3 ^ (R + 1) * u - 1)) :
    Real.log (h (3 ^ (R + 1) * u - 1)) ≤ Real.log (h (3 * 2 ^ R * u - 1)) := by
  have hc := odd_chain hp hu R
  exact Real.log_le_log hpos (by have : (0 : ℝ) ≤ R := Nat.cast_nonneg _; linarith)

/-! ## Window conditions for the two endpoint progressions in base six -/

theorem gcd_src_le6 (R e : ℕ) : Nat.gcd (6 ^ e) (3 * 2 ^ R) ≤ 3 * 2 ^ e := by
  have := gcd_src_le (α := 1) (β := 1) R e
  norm_num at this
  exact this

theorem gcd_src_ge6 (R e : ℕ) : 2 ^ min R e ≤ Nat.gcd (6 ^ e) (3 * 2 ^ R) := by
  have := gcd_src_ge (α := 1) (β := 1) R e le_rfl
  norm_num at this
  exact this

theorem gcd_tgt_le6 (R e : ℕ) : Nat.gcd (6 ^ e) (3 ^ (R + 1)) ≤ 3 ^ e := by
  have := gcd_tgt_le (α := 1) (β := 1) R e
  norm_num at this
  exact this

theorem gcd_tgt_ge6 (R e : ℕ) : 3 ^ min (R + 1) e ≤ Nat.gcd (6 ^ e) (3 ^ (R + 1)) := by
  have := gcd_tgt_ge (α := 1) (β := 1) R e
  norm_num at this
  exact this

theorem six_pow_eq (e : ℕ) : (6 : ℕ) ^ e = 2 ^ e * 3 ^ e := by
  rw [show (6 : ℕ) = 2 * 3 by norm_num, mul_pow]

/-- Window conditions for the sources `3·2^R u - 1`. -/
theorem win_src {R K L i₀ J ℓ : ℕ} (hi₀ : ℓ + 1 ≤ i₀) (hK : R ≤ K)
    (hL : 6 ^ L ≤ 2 ^ R * 6 ^ K) (hJ : i₀ + J * ℓ ≤ L) :
    ∀ j < J, Nat.gcd (6 ^ (i₀ + j * ℓ + ℓ)) (3 * 2 ^ R) ≤ 6 ^ (i₀ + j * ℓ) ∧
      6 ^ (i₀ + j * ℓ + ℓ) ≤ 6 ^ K * Nat.gcd (6 ^ (i₀ + j * ℓ + ℓ)) (3 * 2 ^ R) := by
  intro j hj
  set i := i₀ + j * ℓ
  have he : i + ℓ ≤ L := by
    have : (j + 1) * ℓ ≤ J * ℓ := Nat.mul_le_mul_right _ hj
    have : i + ℓ = i₀ + (j + 1) * ℓ := by simp only [i]; ring
    omega
  constructor
  · refine (gcd_src_le6 R (i + ℓ)).trans ?_
    rw [six_pow_eq, pow_add]
    have h1 : 3 * 2 ^ ℓ ≤ 3 ^ i := by
      calc 3 * 2 ^ ℓ ≤ 3 * 3 ^ ℓ := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by norm_num) _)
        _ = 3 ^ (ℓ + 1) := by ring
        _ ≤ 3 ^ i := Nat.pow_le_pow_right (by norm_num) (by omega)
    calc 3 * (2 ^ i * 2 ^ ℓ) = 2 ^ i * (3 * 2 ^ ℓ) := by ring
      _ ≤ 2 ^ i * 3 ^ i := Nat.mul_le_mul_left _ h1
  · by_cases hR : R ≤ i + ℓ
    · have hg := gcd_src_ge6 R (i + ℓ)
      rw [min_eq_left hR] at hg
      calc 6 ^ (i + ℓ) ≤ 6 ^ L := Nat.pow_le_pow_right (by norm_num) he
        _ ≤ 2 ^ R * 6 ^ K := hL
        _ ≤ _ := by rw [mul_comm]; exact Nat.mul_le_mul_left _ hg
    · push Not at hR
      have hg := gcd_src_ge6 R (i + ℓ)
      rw [min_eq_right hR.le] at hg
      have h3 : 3 ^ (i + ℓ) ≤ 6 ^ K :=
        (Nat.pow_le_pow_right (by norm_num) (by omega : i + ℓ ≤ K)).trans
          (Nat.pow_le_pow_left (by norm_num) K)
      conv_lhs => rw [six_pow_eq]
      calc 2 ^ (i + ℓ) * 3 ^ (i + ℓ) ≤ 2 ^ (i + ℓ) * 6 ^ K := Nat.mul_le_mul_left _ h3
        _ ≤ _ := by rw [mul_comm]; exact Nat.mul_le_mul_left _ hg

/-- Window conditions for the targets `3^(R+1) u - 1`, up to their own
length. -/
theorem win_tgt {R K L i₀ J ℓ : ℕ} (hi₀ : 2 * ℓ ≤ i₀) (hK : R + 1 ≤ K)
    (hL : 6 ^ L ≤ 3 ^ (R + 1) * 6 ^ K) (hJ : i₀ + J * ℓ ≤ L) :
    ∀ j < J, Nat.gcd (6 ^ (i₀ + j * ℓ + ℓ)) (3 ^ (R + 1)) ≤ 6 ^ (i₀ + j * ℓ) ∧
      6 ^ (i₀ + j * ℓ + ℓ) ≤ 6 ^ K * Nat.gcd (6 ^ (i₀ + j * ℓ + ℓ)) (3 ^ (R + 1)) := by
  intro j hj
  set i := i₀ + j * ℓ
  have he : i + ℓ ≤ L := by
    have : (j + 1) * ℓ ≤ J * ℓ := Nat.mul_le_mul_right _ hj
    have : i + ℓ = i₀ + (j + 1) * ℓ := by simp only [i]; ring
    omega
  constructor
  · refine (gcd_tgt_le6 R (i + ℓ)).trans ?_
    rw [six_pow_eq, pow_add]
    have h1 : 3 ^ ℓ ≤ 2 ^ i := by
      calc 3 ^ ℓ ≤ 4 ^ ℓ := Nat.pow_le_pow_left (by norm_num) _
        _ = 2 ^ (2 * ℓ) := by rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]
        _ ≤ 2 ^ i := Nat.pow_le_pow_right (by norm_num) (by omega)
    calc 3 ^ i * 3 ^ ℓ ≤ 3 ^ i * 2 ^ i := Nat.mul_le_mul_left _ h1
      _ = 2 ^ i * 3 ^ i := by ring
  · by_cases hR : R + 1 ≤ i + ℓ
    · have hg := gcd_tgt_ge6 R (i + ℓ)
      rw [min_eq_left hR] at hg
      calc 6 ^ (i + ℓ) ≤ 6 ^ L := Nat.pow_le_pow_right (by norm_num) he
        _ ≤ 3 ^ (R + 1) * 6 ^ K := hL
        _ ≤ _ := by rw [mul_comm]; exact Nat.mul_le_mul_left _ hg
    · push Not at hR
      have hg := gcd_tgt_ge6 R (i + ℓ)
      rw [min_eq_right hR.le] at hg
      have h3 : 2 ^ (i + ℓ) ≤ 6 ^ K :=
        (Nat.pow_le_pow_right (by norm_num) (by omega : i + ℓ ≤ K)).trans
          (Nat.pow_le_pow_left (by norm_num) K)
      conv_lhs => rw [six_pow_eq]
      calc 2 ^ (i + ℓ) * 3 ^ (i + ℓ) ≤ 6 ^ K * 3 ^ (i + ℓ) := Nat.mul_le_mul_right _ h3
        _ ≤ _ := Nat.mul_le_mul_left _ hg

/-- The window deviations of an arithmetic progression, summed over the
progression and over `J` windows, are at most four times uniform. -/
theorem fam_windows (φ : List (Fin 6) → ℝ) (hφ : ∀ w, 0 ≤ φ w) (c g s₀ N₀ i₀ J ℓ : ℕ)
    (hwin : ∀ j < J, Nat.gcd (6 ^ (i₀ + j * ℓ + ℓ)) g ≤ 6 ^ (i₀ + j * ℓ) ∧
      6 ^ (i₀ + j * ℓ + ℓ) ≤ N₀ * Nat.gcd (6 ^ (i₀ + j * ℓ + ℓ)) g) :
    ∑ t ∈ Finset.range N₀, ∑ j ∈ Finset.range J,
        φ (pad 6 ℓ ((c + g * (s₀ + t)) / 6 ^ (i₀ + j * ℓ))) ≤
      J * (4 * N₀ * avgW 6 ℓ φ) := by
  rw [Finset.sum_comm]
  have : ∀ j ∈ Finset.range J, ∑ t ∈ Finset.range N₀,
      φ (pad 6 ℓ ((c + g * (s₀ + t)) / 6 ^ (i₀ + j * ℓ))) ≤ 4 * N₀ * avgW 6 ℓ φ := by
    intro j hj
    obtain ⟨h1, h2⟩ := hwin j (Finset.mem_range.mp hj)
    exact window_sum φ hφ c g s₀ N₀ (i₀ + j * ℓ) ℓ h1 h2
  refine (Finset.sum_le_sum this).trans (le_of_eq ?_)
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]

/-! ## The averaged contradiction -/

/-- The source and target progressions are units. -/
theorem ap_unit (g N t : ℕ) (h3 : 3 ∣ g) (hg : 1 ≤ g) (hN : 1 ≤ N) :
    ¬ 3 ∣ (g - 1) + g * (N - 1 + t) := by
  rw [ap_eq g N t hg hN]
  have h1 : 3 ∣ g * (N + t) := Dvd.dvd.mul_right h3 _
  have h2 : 1 ≤ g * (N + t) := Nat.mul_pos (by omega) (by omega)
  generalize g * (N + t) = X at h1 h2
  omega

/-- Four times uniform window deviations, against the per-window gain. -/
theorem core_arith {a b ℓ r c₀ ν κ A D i₀ τ : ℝ} (hc₀ : 0 < c₀) (hℓ : 1 ≤ ℓ) (hab : b ≤ a)
    (hb0 : 0 ≤ b) (hν : c₀ * ℓ ≤ ν) (hκ : κ ≤ c₀ / 240 * ℓ) (hA : A ≤ c₀ / 240 * ℓ)
    (hA0 : 0 ≤ A) (hD : 0 ≤ D) (hτ : τ ≤ ℓ + 2)
    (hgain : b * ℓ + r + 1 ≤ a * ℓ + ℓ) (hsum : (a + b) * ℓ ≤ 20 * r + 4)
    (hr : 2 * (c₀ * (ℓ + 1) + D * (2 * i₀ + ℓ + 5)) ≤ c₀ * r)
    (hmain : a * (ν - κ) - D * (i₀ + 1) - a * (4 * A) ≤
      D * (i₀ + τ + 1) + b * (ν + κ) + b * (4 * A) + D) : False := by
  have h1 : (a - b) * (c₀ * ℓ) ≤ (a - b) * ν := mul_le_mul_of_nonneg_left hν (by linarith)
  have h2 : (a + b) * (κ + 4 * A) ≤ (a + b) * (5 * (c₀ / 240 * ℓ)) :=
    mul_le_mul_of_nonneg_left (by linarith) (by linarith)
  have h3 : (a + b) * (5 * (c₀ / 240 * ℓ)) ≤ c₀ / 48 * (20 * r + 4) := by
    have : (a + b) * (5 * (c₀ / 240 * ℓ)) = c₀ / 48 * ((a + b) * ℓ) := by ring
    rw [this]
    exact mul_le_mul_of_nonneg_left hsum (by positivity)
  have h4 : c₀ * (r + 1 - ℓ) ≤ (a - b) * (c₀ * ℓ) := by
    have : (a - b) * (c₀ * ℓ) = c₀ * (a * ℓ - b * ℓ) := by ring
    rw [this]
    exact mul_le_mul_of_nonneg_left (by linarith) hc₀.le
  have h5 : D * (i₀ + τ + 1) ≤ D * (i₀ + ℓ + 3) := mul_le_mul_of_nonneg_left (by linarith) hD
  have h6 : D * (i₀ + 1) + D * (i₀ + ℓ + 3) + D ≤ D * (2 * i₀ + ℓ + 5) := by nlinarith
  nlinarith

set_option maxHeartbeats 1000000 in
/-- The averaged window contradiction. A function `F` (a logarithmic
readout) bracketed by base-six windows of length `ℓ` with mean `ν ≥ c₀ ℓ`
per window, window deviations `φ` of small uniform average and a window
defect `κ`, which loses at most `D` along the odd chain
`3·2^R u - 1 → 3^(R+1) u - 1`, cannot exist. -/
theorem core_contra (F : ℕ → ℝ) {c₀ κ D : ℝ} (hc₀ : 0 < c₀) (hD : 0 ≤ D)
    (k₀ U₀ : ℕ)
    (hwin : ∀ ε : ℝ, 0 < ε → ∃ ℓ : ℕ, 1 ≤ ℓ ∧ ∃ (ν : ℝ) (φ : List (Fin 6) → ℝ),
      c₀ * ℓ ≤ ν ∧ (∀ w, 0 ≤ φ w) ∧ avgW 6 ℓ φ ≤ ε * ℓ ∧ κ ≤ ε * ℓ ∧
      (∀ x i₀ J τ : ℕ, k₀ ≤ i₀ → ¬ 3 ∣ x → 6 ^ (i₀ + J * ℓ) ≤ x → x < 6 ^ (i₀ + J * ℓ + τ) →
        F x ≤ D * (i₀ + τ + 1) + J * (ν + κ) +
          ∑ j ∈ Finset.range J, φ (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ)))) ∧
      (∀ x i₀ J : ℕ, k₀ ≤ i₀ → ¬ 3 ∣ x → 6 ^ (i₀ + J * ℓ) ≤ x →
        J * (ν - κ) - D * (i₀ + 1) -
          ∑ j ∈ Finset.range J, φ (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) ≤ F x))
    (hchain : ∀ R u : ℕ, U₀ ≤ u → F (3 ^ (R + 1) * u - 1) ≤ F (3 * 2 ^ R * u - 1) + D) :
    False := by
  obtain ⟨ℓ, hℓ, ν, φ, hν, hφ, hA, hκℓ, hup, hlow⟩ := hwin (c₀ / 240) (by positivity)
  obtain ⟨i₀, hi₀⟩ : ∃ i₀ : ℕ, i₀ = k₀ + 2 * ℓ + 1 := ⟨_, rfl⟩
  obtain ⟨r, hr⟩ : ∃ r : ℕ,
      r = ⌈2 * (c₀ * (ℓ + 1) + D * (2 * i₀ + ℓ + 5)) / c₀⌉₊ + i₀ + U₀ + 1 := ⟨_, rfl⟩
  have hrbig : 2 * (c₀ * (ℓ + 1) + D * (2 * i₀ + ℓ + 5)) ≤ c₀ * r := by
    have h1 := Nat.le_ceil (2 * (c₀ * (ℓ + 1) + D * (2 * i₀ + ℓ + 5)) / c₀)
    have h2 : (⌈2 * (c₀ * (ℓ + 1) + D * (2 * i₀ + ℓ + 5)) / c₀⌉₊ : ℝ) ≤ r := by
      rw [hr]; push_cast; linarith
    rw [div_le_iff₀ hc₀] at h1
    nlinarith
  obtain ⟨R, hR⟩ : ∃ R : ℕ, R = 5 * r := ⟨_, rfl⟩
  obtain ⟨K, hK⟩ : ∃ K : ℕ, K = R + 1 := ⟨_, rfl⟩
  obtain ⟨N₀, hN₀⟩ : ∃ N₀ : ℕ, N₀ = 6 ^ K := ⟨_, rfl⟩
  have hN₀1 : 1 ≤ N₀ := by rw [hN₀]; exact Nat.one_le_pow _ _ (by norm_num)
  have hKN : K ≤ N₀ := by rw [hN₀]; exact (Nat.lt_pow_self (by norm_num)).le
  obtain ⟨LS, hLS⟩ : ∃ L : ℕ, L = Nat.log 6 (2 ^ R * N₀) := ⟨_, rfl⟩
  obtain ⟨LT, hLT⟩ : ∃ L : ℕ, L = Nat.log 6 (3 ^ (R + 1) * N₀ - 1) := ⟨_, rfl⟩
  have hLS1 : 6 ^ LS ≤ 2 ^ R * N₀ := by
    rw [hLS]; exact Nat.pow_log_le_self _ (by positivity)
  have hLS2 : 2 ^ R * N₀ < 6 ^ (LS + 1) := by
    rw [hLS]; exact Nat.lt_pow_succ_log_self (by norm_num) _
  have hbig : 2 ≤ 3 ^ (R + 1) * N₀ := by
    have : 3 ≤ 3 ^ (R + 1) := Nat.le_self_pow (by omega) 3
    nlinarith
  have hLT1 : 6 ^ LT ≤ 3 ^ (R + 1) * N₀ - 1 := by
    rw [hLT]; exact Nat.pow_log_le_self _ (by omega)
  have hLT2 : 3 ^ (R + 1) * N₀ ≤ 6 ^ (LT + 1) := by
    have := Nat.lt_pow_succ_log_self (b := 6) (by norm_num) (3 ^ (R + 1) * N₀ - 1)
    rw [← hLT] at this
    omega
  have hKLS : K ≤ LS := by
    rw [hLS]
    refine Nat.le_log_of_pow_le (by norm_num) ?_
    rw [← hN₀]; exact Nat.le_mul_of_pos_left _ (by positivity)
  -- the gain: the targets have at least `r` more digits
  have hgain : LS + r ≤ LT := by
    have h1 : 2 ^ R * 6 ^ r ≤ 3 ^ R := by
      rw [hR, pow_mul, pow_mul, ← mul_pow]
      exact Nat.pow_le_pow_left (by norm_num) r
    have h2 : 6 ^ (LS + r) < 6 ^ (LT + 1) := by
      calc 6 ^ (LS + r) = 6 ^ LS * 6 ^ r := pow_add _ _ _
        _ ≤ 2 ^ R * N₀ * 6 ^ r := Nat.mul_le_mul_right _ hLS1
        _ = 2 ^ R * 6 ^ r * N₀ := by ring
        _ ≤ 3 ^ R * N₀ := Nat.mul_le_mul_right _ h1
        _ < 3 ^ (R + 1) * N₀ := by
            apply Nat.mul_lt_mul_of_pos_right _ (by omega)
            exact Nat.pow_lt_pow_right (by norm_num) (by omega)
        _ ≤ 6 ^ (LT + 1) := hLT2
    have := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 6)).mp h2
    omega
  have hLTup : LT ≤ R + 1 + K := by
    have h : 6 ^ LT ≤ 6 ^ (R + 1 + K) := by
      calc 6 ^ LT ≤ 3 ^ (R + 1) * N₀ - 1 := hLT1
        _ ≤ 3 ^ (R + 1) * N₀ := Nat.sub_le _ _
        _ ≤ 6 ^ (R + 1) * 6 ^ K := by
            rw [hN₀]; exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) _)
        _ = 6 ^ (R + 1 + K) := (pow_add _ _ _).symm
    exact (Nat.pow_le_pow_iff_right (by norm_num : 1 < 6)).mp h
  have hi₀r : i₀ ≤ r := by omega
  have hi₀LS : i₀ ≤ LS := by omega
  obtain ⟨JS, hJS⟩ : ∃ J : ℕ, J = (LS - i₀) / ℓ := ⟨_, rfl⟩
  obtain ⟨JT, hJT⟩ : ∃ J : ℕ, J = (LT - i₀) / ℓ := ⟨_, rfl⟩
  have hJS1 : i₀ + JS * ℓ ≤ LS := by
    have := Nat.div_mul_le_self (LS - i₀) ℓ
    rw [← hJS] at this
    omega
  have hJS2 : LS < i₀ + JS * ℓ + ℓ := by
    have := Nat.lt_div_mul_add (a := LS - i₀) (b := ℓ) (by omega)
    rw [← hJS] at this
    omega
  have hJT1 : i₀ + JT * ℓ ≤ LT := by
    have := Nat.div_mul_le_self (LT - i₀) ℓ
    rw [← hJT] at this
    omega
  have hJT2 : LT < i₀ + JT * ℓ + ℓ := by
    have := Nat.lt_div_mul_add (a := LT - i₀) (b := ℓ) (by omega)
    rw [← hJT] at this
    omega
  have hJST : JS ≤ JT := by
    rw [hJS, hJT]; exact Nat.div_le_div_right (by omega)
  obtain ⟨τ, hτ⟩ : ∃ τ : ℕ, τ = LS + 2 - (i₀ + JS * ℓ) := ⟨_, rfl⟩
  have hτ1 : τ ≤ ℓ + 2 := by omega
  have hτ2 : i₀ + JS * ℓ + τ = LS + 2 := by omega
  -- the window conditions
  have hwS := win_src (R := R) (K := K) (J := JS) (by omega) (by omega)
    (by rw [← hN₀]; exact hLS1) hJS1
  have hwT := win_tgt (R := R) (K := K) (J := JT) (by omega) (by omega)
    (hLT1.trans (by rw [hN₀]; exact Nat.sub_le _ _)) hJT1
  rw [← hN₀] at hwS hwT
  -- the two families
  have hg1 : 1 ≤ 3 * 2 ^ R := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hg2 : 1 ≤ 3 ^ (R + 1) := Nat.one_le_pow _ _ (by norm_num)
  have hupS : ∀ t ∈ Finset.range N₀, F ((3 * 2 ^ R - 1) + 3 * 2 ^ R * (N₀ - 1 + t)) ≤
      D * (i₀ + τ + 1) + JS * (ν + κ) + ∑ j ∈ Finset.range JS,
        φ (pad 6 ℓ (((3 * 2 ^ R - 1) + 3 * 2 ^ R * (N₀ - 1 + t)) / 6 ^ (i₀ + j * ℓ))) := by
    intro t ht
    have ht' := Finset.mem_range.mp ht
    refine hup _ i₀ JS τ (by omega) (ap_unit _ _ _ (dvd_mul_right 3 _) hg1 hN₀1) ?_ ?_
    · rw [ap_eq _ _ _ hg1 hN₀1]
      have h2 : 2 ^ R * N₀ < 3 * 2 ^ R * (N₀ + t) := by
        have : 0 < 2 ^ R * N₀ := Nat.mul_pos (by positivity) hN₀1
        calc 2 ^ R * N₀ < 3 * (2 ^ R * N₀) := by omega
          _ = 3 * 2 ^ R * N₀ := by ring
          _ ≤ 3 * 2 ^ R * (N₀ + t) := Nat.mul_le_mul_left _ (by omega)
      calc 6 ^ (i₀ + JS * ℓ) ≤ 6 ^ LS := Nat.pow_le_pow_right (by norm_num) hJS1
        _ ≤ 2 ^ R * N₀ := hLS1
        _ ≤ 3 * 2 ^ R * (N₀ + t) - 1 := Nat.le_sub_one_of_lt h2
    rw [ap_eq _ _ _ hg1 hN₀1, hτ2]
    have h1 : 3 * 2 ^ R * (N₀ + t) < 6 * (2 ^ R * N₀) := by
      have : N₀ + t < 2 * N₀ := by omega
      calc 3 * 2 ^ R * (N₀ + t) < 3 * 2 ^ R * (2 * N₀) :=
            Nat.mul_lt_mul_of_pos_left this (by positivity)
        _ = 6 * (2 ^ R * N₀) := by ring
    have h2 : 6 * 6 ^ (LS + 1) = 6 ^ (LS + 2) := by ring
    omega
  have hlowT : ∀ t ∈ Finset.range N₀, JT * (ν - κ) - D * (i₀ + 1) - ∑ j ∈ Finset.range JT,
      φ (pad 6 ℓ (((3 ^ (R + 1) - 1) + 3 ^ (R + 1) * (N₀ - 1 + t)) / 6 ^ (i₀ + j * ℓ))) ≤
        F ((3 ^ (R + 1) - 1) + 3 ^ (R + 1) * (N₀ - 1 + t)) := by
    intro t _
    refine hlow _ i₀ JT (by omega) (ap_unit _ _ _ (dvd_pow_self 3 (by omega)) hg2 hN₀1) ?_
    rw [ap_eq _ _ _ hg2 hN₀1]
    have : 3 ^ (R + 1) * N₀ ≤ 3 ^ (R + 1) * (N₀ + t) := Nat.mul_le_mul_left _ (by omega)
    have h6 : 6 ^ (i₀ + JT * ℓ) ≤ 6 ^ LT := Nat.pow_le_pow_right (by norm_num) hJT1
    omega
  have hch : ∀ t ∈ Finset.range N₀, F ((3 ^ (R + 1) - 1) + 3 ^ (R + 1) * (N₀ - 1 + t)) ≤
      F ((3 * 2 ^ R - 1) + 3 * 2 ^ R * (N₀ - 1 + t)) + D := by
    intro t _
    rw [ap_eq _ _ _ hg1 hN₀1, ap_eq _ _ _ hg2 hN₀1]
    exact hchain R (N₀ + t) (by omega)
  have hsS := fam_windows φ hφ (3 * 2 ^ R - 1) (3 * 2 ^ R) (N₀ - 1) N₀ i₀ JS ℓ hwS
  have hsT := fam_windows φ hφ (3 ^ (R + 1) - 1) (3 ^ (R + 1)) (N₀ - 1) N₀ i₀ JT ℓ hwT
  have hsum := (Finset.sum_le_sum hlowT).trans ((Finset.sum_le_sum hch).trans
    (Finset.sum_le_sum fun t ht => add_le_add (hupS t ht) le_rfl))
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_const,
    Finset.card_range, nsmul_eq_mul] at hsum
  have hA0 : 0 ≤ avgW 6 ℓ φ := by
    unfold avgW
    exact div_nonneg (Finset.sum_nonneg fun r _ => hφ _) (by positivity)
  generalize avgW 6 ℓ φ = A at hA hsS hsT hA0
  have hN₀r : (0 : ℝ) < N₀ := by exact_mod_cast hN₀1
  have hmain : (JT : ℝ) * (ν - κ) - D * (i₀ + 1) - JT * (4 * A) ≤
      D * (i₀ + τ + 1) + JS * (ν + κ) + JS * (4 * A) + D := by
    have h : (N₀ : ℝ) * ((JT : ℝ) * (ν - κ) - D * (i₀ + 1) - JT * (4 * A)) ≤
        N₀ * (D * (i₀ + τ + 1) + JS * (ν + κ) + JS * (4 * A) + D) := by
      generalize ∑ t ∈ Finset.range N₀, ∑ j ∈ Finset.range JT,
        φ (pad 6 ℓ (((3 ^ (R + 1) - 1) + 3 ^ (R + 1) * (N₀ - 1 + t)) / 6 ^ (i₀ + j * ℓ))) = ST
        at hsum hsT
      generalize ∑ t ∈ Finset.range N₀, ∑ j ∈ Finset.range JS,
        φ (pad 6 ℓ (((3 * 2 ^ R - 1) + 3 * 2 ^ R * (N₀ - 1 + t)) / 6 ^ (i₀ + j * ℓ))) = SS
        at hsum hsS
      nlinarith
    exact le_of_mul_le_mul_left h hN₀r
  have hgainN : JS * ℓ + r + 1 ≤ JT * ℓ + ℓ := by omega
  have hsumN : JT * ℓ + JS * ℓ ≤ 20 * r + 4 := by omega
  refine core_arith (a := JT) (b := JS) (ℓ := ℓ) (r := r) hc₀
    (by exact_mod_cast hℓ) (by exact_mod_cast hJST) (Nat.cast_nonneg _) hν hκℓ hA hA0 hD
    (by exact_mod_cast hτ1) (by exact_mod_cast hgainN)
    (by have := (Nat.cast_le (α := ℝ)).mpr hsumN; push_cast at this; linarith) hrbig hmain

end Collatz.L9493
