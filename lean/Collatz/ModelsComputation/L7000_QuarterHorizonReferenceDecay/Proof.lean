/-
Collatz/ModelsComputation/L7000_QuarterHorizonReferenceDecay/Proof.lean --
proof of claim L7000.

Wiki claim: wiki/theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Reference calculus: `p` is nonnegative, at most 1, nondecreasing in the
  height (`p_mono_x`) and nonincreasing in the horizon (`p_anti`).
* Majorant (1): with `R q s = (1 + q^s) / 2^(s+1)`, the one-step average
  `avg_step` gives `p_l(y, m) <= (y/m)^s R^l` (`p_le_pow`), by induction
  on the horizon rather than by summing over words.
* High-height passage (3)-(4): induction on `r` gives
  `p_n(y, m) <= (y/K)^s R^r + p_(n-r)(K, m)` (`p_le_entry`), and (1) at
  height `K` bounds the second term (`p_le_split`).
* Parameters: the exact inequality `3^11 * 193^16 < 2^139` makes the
  logarithmic derivative of `eta` negative at zero, so a small `s`
  exists (`exists_s`); likewise `v` for the bounded-height tail
  (`exists_v`).
* Shortcut growth: `T(x) + 1 <= (3/2)(x + 1)` (`iter_succ_le`).
* `claim` combines these with `r = floor(8L/11)` per start (`term_bound`)
  and sums over `I_N`.
-/
import Collatz.ModelsComputation.L7000_QuarterHorizonReferenceDecay.Statement

namespace Collatz.L7000

/-! ## Reference calculus -/

theorem p_zero (m : ℕ) (x : ℚ) : p m 0 x = if (m : ℚ) ≤ x then 1 else 0 := rfl

theorem p_succ (m l : ℕ) (x : ℚ) :
    p m (l + 1) x =
      if (m : ℚ) ≤ x then (p m l (x / 2) + p m l ((3 * x + 1) / 2)) / 2 else 0 := rfl

theorem p_nonneg (m : ℕ) : ∀ (l : ℕ) (x : ℚ), 0 ≤ p m l x
  | 0, x => by
    rw [p_zero]
    split_ifs <;> norm_num
  | l + 1, x => by
    have h1 := p_nonneg m l (x / 2)
    have h2 := p_nonneg m l ((3 * x + 1) / 2)
    rw [p_succ]
    split_ifs <;> linarith

theorem p_le_one (m : ℕ) : ∀ (l : ℕ) (x : ℚ), p m l x ≤ 1
  | 0, x => by
    rw [p_zero]
    split_ifs <;> norm_num
  | l + 1, x => by
    have h1 := p_le_one m l (x / 2)
    have h2 := p_le_one m l ((3 * x + 1) / 2)
    rw [p_succ]
    split_ifs <;> linarith

theorem p_succ_le (m l : ℕ) (x : ℚ) :
    p m (l + 1) x ≤ (p m l (x / 2) + p m l ((3 * x + 1) / 2)) / 2 := by
  have h1 := p_nonneg m l (x / 2)
  have h2 := p_nonneg m l ((3 * x + 1) / 2)
  rw [p_succ]
  split_ifs <;> linarith

theorem p_mono_x (m : ℕ) : ∀ (l : ℕ) (x x' : ℚ), x ≤ x' → p m l x ≤ p m l x'
  | 0, x, x', h => by
    rw [p_zero, p_zero]
    split_ifs with h1 h2 <;> first | exact absurd (h1.trans h) h2 | norm_num
  | l + 1, x, x', h => by
    by_cases hx : (m : ℚ) ≤ x
    · have h1 := p_mono_x m l (x / 2) (x' / 2) (by linarith)
      have h2 := p_mono_x m l ((3 * x + 1) / 2) ((3 * x' + 1) / 2) (by linarith)
      rw [p_succ, p_succ]
      simp only [hx, hx.trans h, ↓reduceIte]
      linarith
    · have := p_nonneg m (l + 1) x'
      rw [p_succ m l x]
      simp only [hx, ↓reduceIte]
      exact this

theorem p_succ_le_self (m : ℕ) : ∀ (l : ℕ) (x : ℚ), p m (l + 1) x ≤ p m l x
  | 0, x => by
    rw [p_succ]
    simp only [p_zero]
    split_ifs <;> norm_num
  | l + 1, x => by
    have h1 := p_succ_le_self m l (x / 2)
    have h2 := p_succ_le_self m l ((3 * x + 1) / 2)
    rw [p_succ m (l + 1) x, p_succ m l x]
    split_ifs <;> linarith

theorem p_anti (m : ℕ) (x : ℚ) {a b : ℕ} (h : a ≤ b) : p m b x ≤ p m a x := by
  induction b, h using Nat.le_induction with
  | base => exact le_rfl
  | succ b _ ih => exact (p_succ_le_self m b x).trans ih

/-! ## The majorant `R` and the one-step average -/

/-- `R_q(s) = (1 + q^s) / 2^(s+1)`. -/
noncomputable def R (q s : ℝ) : ℝ := (1 + q ^ s) / 2 ^ (s + 1)

theorem R_nonneg {q : ℝ} (hq : 0 ≤ q) (s : ℝ) : 0 ≤ R q s := by
  unfold R
  have := Real.rpow_nonneg hq s
  positivity

theorem avg_step {A y q s : ℝ} (hA : 0 < A) (hy : 0 ≤ y) (hq : 0 ≤ q)
    (hc : (3 * y + 1) / 2 ≤ q * y / 2) (hs : 0 < s) :
    ((y / 2) / A) ^ s + (((3 * y + 1) / 2) / A) ^ s ≤ 2 * R q s * (y / A) ^ s := by
  have hyA : 0 ≤ y / A := div_nonneg hy hA.le
  have h2 : (((3 * y + 1) / 2) / A) ^ s ≤ (q * (y / A) * (1 / 2)) ^ s := by
    apply Real.rpow_le_rpow (by positivity) _ hs.le
    have : q * (y / A) * (1 / 2) = (q * y / 2) / A := by ring
    rw [this]
    exact div_le_div_of_nonneg_right hc hA.le
  have e1 : (y / 2) / A = (y / A) * (1 / 2) := by ring
  rw [e1] at *
  rw [Real.mul_rpow hyA (by norm_num)] 
  rw [Real.mul_rpow (by positivity) (by norm_num), Real.mul_rpow hq hyA] at h2
  have h3 : ((1 : ℝ) / 2) ^ s = 1 / 2 ^ s := by
    rw [Real.div_rpow (by norm_num) (by norm_num), Real.one_rpow]
  have h4 : (2 : ℝ) ^ (s + 1) = 2 ^ s * 2 := by
    rw [Real.rpow_add (by norm_num), Real.rpow_one]
  have h5 : (0 : ℝ) < 2 ^ s := by positivity
  rw [h3] at h2 ⊢
  unfold R
  rw [h4]
  have : (y / A) ^ s + q ^ s * (y / A) ^ s * (1 / 2 ^ s) ≥ 0 := by positivity
  calc (y / A) ^ s * (1 / 2 ^ s) + (((3 * y + 1) / 2) / A) ^ s
      ≤ (y / A) ^ s * (1 / 2 ^ s) + q ^ s * (y / A) ^ s * (1 / 2 ^ s) := by linarith
    _ = 2 * ((1 + q ^ s) / (2 ^ s * 2)) * (y / A) ^ s := by field_simp

/-! ## The majorant (1) -/

theorem p_le_pow (m : ℕ) (hm : 1 ≤ m) {q s : ℝ} (hs : 0 < s) (hq : 3 + 1 / (m : ℝ) ≤ q) :
    ∀ (l : ℕ) (y : ℚ), 0 ≤ y → p m l y ≤ ((y : ℝ) / m) ^ s * R q s ^ l := by
  have hm0 : (0 : ℝ) < m := by exact_mod_cast hm
  have hq0 : 0 ≤ q := by
    have : (0 : ℝ) ≤ 1 / (m : ℝ) := by positivity
    linarith
  have hR := R_nonneg hq0 s
  intro l
  induction l with
  | zero =>
    intro y hy
    rw [p_zero]
    split_ifs with h
    · have h' : (m : ℝ) ≤ y := by exact_mod_cast h
      have : 1 ≤ (y : ℝ) / m := by rw [le_div_iff₀ hm0]; linarith
      simpa using Real.one_le_rpow this hs.le
    · have := Real.rpow_nonneg (div_nonneg (by exact_mod_cast hy : (0 : ℝ) ≤ y) hm0.le) s
      simpa using this
  | succ l ih =>
    intro y hy
    by_cases h : (m : ℚ) ≤ y
    · have hyr : 0 ≤ (y : ℝ) := by exact_mod_cast hy
      have h' : (m : ℝ) ≤ y := by exact_mod_cast h
      have hy1 : 1 ≤ (y : ℝ) / m := by rw [le_div_iff₀ hm0]; linarith
      have hc : (3 * (y : ℝ) + 1) / 2 ≤ q * y / 2 := by
        have : 1 ≤ (1 / (m : ℝ)) * y := by
          rw [one_div_mul_eq_div]; exact hy1
        nlinarith
      have h1 := ih (y / 2) (by positivity)
      have h2 := ih ((3 * y + 1) / 2) (by positivity)
      push_cast at h1 h2
      have h3 := avg_step hm0 hyr hq0 hc hs
      have h4 := p_succ_le m l y
      have e : ((y : ℝ) / 2 / m) ^ s + ((3 * y + 1) / 2 / m) ^ s ≤
          2 * R q s * ((y : ℝ) / m) ^ s := h3
      calc p m (l + 1) y ≤ (p m l (y / 2) + p m l ((3 * y + 1) / 2)) / 2 := h4
        _ ≤ ((((y : ℝ) / 2 / m) ^ s + ((3 * y + 1) / 2 / m) ^ s) * R q s ^ l) / 2 := by
          have := pow_nonneg hR l
          nlinarith
        _ ≤ (2 * R q s * ((y : ℝ) / m) ^ s * R q s ^ l) / 2 := by
          have := pow_nonneg hR l
          have := mul_le_mul_of_nonneg_right e this
          linarith
        _ = ((y : ℝ) / m) ^ s * R q s ^ (l + 1) := by ring
    · rw [p_succ]
      simp only [h, ↓reduceIte]
      have := Real.rpow_nonneg (div_nonneg (by exact_mod_cast hy : (0 : ℝ) ≤ y) hm0.le) s
      positivity

/-! ## The high-height passage (3)-(4) -/

theorem p_le_entry (m : ℕ) {s : ℝ} (hs : 0 < s) (K : ℕ) (hK : 64 ≤ K) :
    ∀ (r n : ℕ), r ≤ n → ∀ y : ℚ, 0 ≤ y →
      p m n y ≤ ((y : ℝ) / K) ^ s * R (193 / 64) s ^ r + p m (n - r) K := by
  have hK0 : (0 : ℝ) < K := by
    have : (64 : ℝ) ≤ K := by exact_mod_cast hK
    linarith
  have hR := R_nonneg (by norm_num : (0 : ℝ) ≤ 193 / 64) s
  intro r
  induction r with
  | zero =>
    intro n _ y hy
    have hyr : 0 ≤ (y : ℝ) := by exact_mod_cast hy
    have hnn := p_nonneg m (n - 0) (K : ℚ)
    by_cases hyK : y ≤ K
    · have := p_mono_x m n y K hyK
      have h2 := Real.rpow_nonneg (div_nonneg hyr hK0.le) s
      simp only [pow_zero, mul_one, Nat.sub_zero] at *
      linarith
    · have hyK' : (K : ℝ) ≤ y := by exact_mod_cast (not_le.mp hyK).le
      have h1 : 1 ≤ (y : ℝ) / K := by rw [le_div_iff₀ hK0]; linarith
      have h2 := Real.one_le_rpow h1 hs.le
      have := p_le_one m n y
      simp only [pow_zero, mul_one, Nat.sub_zero] at *
      linarith
  | succ r ih =>
    intro n hn y hy
    have hyr : 0 ≤ (y : ℝ) := by exact_mod_cast hy
    have hpw := Real.rpow_nonneg (div_nonneg hyr hK0.le) s
    have hRr := pow_nonneg hR r
    by_cases hyK : y ≤ K
    · have h1 := p_mono_x m n y K hyK
      have h2 := p_anti m (K : ℚ) (Nat.sub_le n (r + 1))
      have : 0 ≤ ((y : ℝ) / K) ^ s * R (193 / 64) s ^ (r + 1) := by positivity
      linarith
    · have hyK' : (K : ℝ) ≤ y := by exact_mod_cast (not_le.mp hyK).le
      obtain ⟨n', rfl⟩ : ∃ n', n = n' + 1 := ⟨n - 1, by omega⟩
      have hrn : r ≤ n' := by omega
      have hsub : n' + 1 - (r + 1) = n' - r := by omega
      have hK64 : (64 : ℝ) ≤ K := by exact_mod_cast hK
      have hc : (3 * (y : ℝ) + 1) / 2 ≤ 193 / 64 * y / 2 := by linarith
      have h1 := ih n' hrn (y / 2) (by positivity)
      have h2 := ih n' hrn ((3 * y + 1) / 2) (by positivity)
      push_cast at h1 h2
      have h3 := avg_step hK0 hyr (by norm_num : (0 : ℝ) ≤ 193 / 64) hc hs
      have h4 := p_succ_le m n' y
      rw [hsub]
      have h5 := mul_le_mul_of_nonneg_right h3 hRr
      calc p m (n' + 1) y ≤ (p m n' (y / 2) + p m n' ((3 * y + 1) / 2)) / 2 := h4
        _ ≤ ((((y : ℝ) / 2 / K) ^ s + ((3 * y + 1) / 2 / K) ^ s) * R (193 / 64) s ^ r) / 2
            + p m (n' - r) K := by linarith
        _ ≤ (2 * R (193 / 64) s * ((y : ℝ) / K) ^ s * R (193 / 64) s ^ r) / 2
            + p m (n' - r) K := by linarith
        _ = ((y : ℝ) / K) ^ s * R (193 / 64) s ^ (r + 1) + p m (n' - r) K := by ring

theorem p_le_split (m : ℕ) (hm : 3 ≤ m) {s v : ℝ} (hs : 0 < s) (hv : 0 < v) (K : ℕ)
    (hK : 64 ≤ K) {r n : ℕ} (hrn : r ≤ n) (y : ℚ) (hy : 0 ≤ y) :
    p m n y ≤ ((y : ℝ) / K) ^ s * R (193 / 64) s ^ r
      + ((K : ℝ) / m) ^ v * R (10 / 3) v ^ (n - r) := by
  have h1 := p_le_entry m hs K hK r n hrn y hy
  have hm3 : (3 : ℝ) ≤ m := by exact_mod_cast hm
  have h2 := p_le_pow m (by omega) hv (q := 10 / 3) (by
    have : 1 / (m : ℝ) ≤ 1 / 3 := one_div_le_one_div_of_le (by norm_num) hm3
    linarith) (n - r) (K : ℚ) (by positivity)
  push_cast at h2
  linarith

/-! ## The parameters `s` and `v` -/

theorem R_pos {q : ℝ} (hq : 0 < q) (s : ℝ) : 0 < R q s := by
  unfold R
  have := Real.rpow_pos_of_pos hq s
  positivity

theorem log_R {q : ℝ} (hq : 0 < q) (s : ℝ) :
    Real.log (R q s) = Real.log (1 + q ^ s) - (s + 1) * Real.log 2 := by
  have h1 : (0 : ℝ) < 1 + q ^ s := by
    have := Real.rpow_pos_of_pos hq s
    linarith
  unfold R
  rw [Real.log_div h1.ne' (Real.rpow_pos_of_pos (by norm_num) _).ne',
    Real.log_rpow (by norm_num)]

theorem hasDerivAt_logR {q : ℝ} (hq : 0 < q) :
    HasDerivAt (fun s : ℝ => Real.log (1 + q ^ s) - (s + 1) * Real.log 2)
      (Real.log q / 2 - Real.log 2) 0 := by
  have h1 : HasDerivAt (fun s : ℝ => q ^ s) (Real.log q) 0 := by
    have := (hasDerivAt_id (0 : ℝ)).const_rpow hq
    simpa using this
  have h2 := ((h1.const_add 1).log (by norm_num : (1 + q ^ (0 : ℝ)) ≠ 0))
  have h3 : HasDerivAt (fun s : ℝ => (s + 1) * Real.log 2) (Real.log 2) 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).add_const 1).mul_const (Real.log 2)
  convert h2.sub h3 using 1
  simp
  ring

theorem eventually_neg {f : ℝ → ℝ} {d : ℝ} (hf : HasDerivAt f d 0) (hf0 : f 0 = 0)
    (hd : d < 0) : ∀ᶠ s in nhdsWithin (0 : ℝ) (Set.Ioi 0), f s < 0 := by
  have h := hf.tendsto_slope_zero_right
  have h2 := h.eventually (gt_mem_nhds hd)
  filter_upwards [h2, self_mem_nhdsWithin] with t ht ht0
  have ht0' : 0 < t := ht0
  simp only [zero_add, hf0, sub_zero, smul_eq_mul] at ht
  by_contra hcon
  have : 0 ≤ t⁻¹ * f t := mul_nonneg (inv_nonneg.mpr ht0'.le) (not_lt.mp hcon)
  linarith

theorem log_ineq : 11 * Real.log 3 + 16 * Real.log 193 - 139 * Real.log 2 < 0 := by
  have h : Real.log (3 ^ 11 * 193 ^ 16) < Real.log (2 ^ 139) :=
    Real.log_lt_log (by positivity) (by norm_num)
  rw [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow,
    Real.log_pow] at h
  push_cast at h
  linarith

theorem exists_s : ∃ s : ℝ, 0 < s ∧ R (193 / 64) s < 1 ∧
    (3 / 2 : ℝ) ^ (s / 4) * R (193 / 64) s ^ (8 / 11 : ℝ) < 1 := by
  have hq : (0 : ℝ) < 193 / 64 := by norm_num
  have hl2 : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  have hq4 : Real.log (193 / 64) < 2 * Real.log 2 := by
    have : Real.log (193 / 64) < Real.log 4 :=
      Real.log_lt_log hq (by norm_num)
    have h4 : Real.log 4 = 2 * Real.log 2 := by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
    linarith
  have hG : HasDerivAt (fun s : ℝ => Real.log (1 + (193 / 64 : ℝ) ^ s) - (s + 1) * Real.log 2)
      (Real.log (193 / 64) / 2 - Real.log 2) 0 := hasDerivAt_logR hq
  have hG0 : (Real.log (1 + (193 / 64 : ℝ) ^ (0 : ℝ)) - ((0 : ℝ) + 1) * Real.log 2) = 0 := by
    norm_num
  have hE1 := eventually_neg hG hG0 (by linarith)
  set F : ℝ → ℝ := fun s => s / 4 * Real.log (3 / 2) + 8 / 11 *
    (Real.log (1 + (193 / 64 : ℝ) ^ s) - (s + 1) * Real.log 2) with hF
  have hF' : HasDerivAt F (1 / 4 * Real.log (3 / 2) + 8 / 11 *
      (Real.log (193 / 64) / 2 - Real.log 2)) 0 := by
    have := ((hasDerivAt_id (0 : ℝ)).div_const 4).mul_const (Real.log (3 / 2))
    have h2 := this.add (hG.const_mul (8 / 11))
    convert h2 using 1
    funext s
    simp [hF]
  have hF0 : F 0 = 0 := by
    simp only [hF]; norm_num
  have hd : 1 / 4 * Real.log (3 / 2) + 8 / 11 *
      (Real.log (193 / 64) / 2 - Real.log 2) < 0 := by
    have e1 : Real.log (3 / 2) = Real.log 3 - Real.log 2 :=
      Real.log_div (by norm_num) (by norm_num)
    have e2 : Real.log (193 / 64) = Real.log 193 - 6 * Real.log 2 := by
      rw [Real.log_div (by norm_num) (by norm_num),
        show (64 : ℝ) = 2 ^ 6 by norm_num, Real.log_pow]
      norm_num
    have := log_ineq
    rw [e1, e2]
    linarith
  have hE2 := eventually_neg hF' hF0 hd
  obtain ⟨s, ⟨hs1, hs2⟩, hs3⟩ := ((hE1.and hE2).and self_mem_nhdsWithin).exists
  have hs0 : 0 < s := hs3
  have hRp := R_pos hq s
  have hlogR : Real.log (R (193 / 64) s) < 0 := by
    rw [log_R hq]; exact hs1
  have hR1 : R (193 / 64) s < 1 := (Real.log_neg_iff hRp).mp hlogR
  refine ⟨s, hs0, hR1, ?_⟩
  have hpos : 0 < (3 / 2 : ℝ) ^ (s / 4) * R (193 / 64) s ^ (8 / 11 : ℝ) :=
    mul_pos (Real.rpow_pos_of_pos (by norm_num) _) (Real.rpow_pos_of_pos hRp _)
  rw [← Real.log_neg_iff hpos, Real.log_mul (Real.rpow_pos_of_pos (by norm_num) _).ne'
    (Real.rpow_pos_of_pos hRp _).ne', Real.log_rpow (by norm_num), Real.log_rpow hRp,
    log_R hq]
  simpa [hF] using hs2

theorem exists_v : ∃ v : ℝ, 0 < v ∧ R (10 / 3) v < 1 := by
  have hq : (0 : ℝ) < 10 / 3 := by norm_num
  have hl2 : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  have hq4 : Real.log (10 / 3) < 2 * Real.log 2 := by
    have : Real.log (10 / 3) < Real.log 4 :=
      Real.log_lt_log hq (by norm_num)
    have h4 : Real.log 4 = 2 * Real.log 2 := by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
    linarith
  have hG := hasDerivAt_logR hq
  have hG0 : (Real.log (1 + (10 / 3 : ℝ) ^ (0 : ℝ)) - ((0 : ℝ) + 1) * Real.log 2) = 0 := by
    norm_num
  have hE1 := eventually_neg hG hG0 (by linarith)
  obtain ⟨v, hv1, hv2⟩ := (hE1.and self_mem_nhdsWithin).exists
  have hRp := R_pos hq v
  refine ⟨v, hv2, ?_⟩
  rw [← Real.log_neg_iff hRp, log_R hq]
  exact hv1

/-! ## Shortcut growth -/

theorem T_succ_le (x : ℕ) : ((collatzT x : ℕ) : ℚ) + 1 ≤ 3 / 2 * ((x : ℚ) + 1) := by
  have h : 2 * collatzT x = x ∨ 2 * collatzT x = 3 * x + 1 := by
    unfold collatzT
    split_ifs <;> omega
  rcases h with h | h
  · have : (2 : ℚ) * (collatzT x : ℚ) = x := by exact_mod_cast h
    linarith [(Nat.cast_nonneg x : (0 : ℚ) ≤ x)]
  · have : (2 : ℚ) * (collatzT x : ℚ) = 3 * x + 1 := by exact_mod_cast h
    linarith

theorem iter_succ_le (x : ℕ) :
    ∀ j : ℕ, ((collatzT^[j] x : ℕ) : ℚ) + 1 ≤ (3 / 2) ^ j * ((x : ℚ) + 1)
  | 0 => by simp
  | j + 1 => by
    rw [Function.iterate_succ_apply']
    have h1 := T_succ_le (collatzT^[j] x)
    have h2 := iter_succ_le x j
    calc _ ≤ 3 / 2 * (((collatzT^[j] x : ℕ) : ℚ) + 1) := h1
      _ ≤ 3 / 2 * ((3 / 2) ^ j * ((x : ℚ) + 1)) := by linarith
      _ = _ := by ring

/-! ## The per-start bound (5) -/

/-- `eta = (3/2)^(s/4) * R_q(s)^(8/11)`. -/
noncomputable def etaS (s : ℝ) : ℝ := (3 / 2 : ℝ) ^ (s / 4) * R (193 / 64) s ^ (8 / 11 : ℝ)

/-- `rho = max(eta, b^(1/44))`. -/
noncomputable def rho (s v : ℝ) : ℝ := max (etaS s) (R (10 / 3) v ^ (1 / 44 : ℝ))

theorem term_bound (m t j L : ℕ) (hm : 3 ≤ m) (hj : j ≤ L / 4) {s v : ℝ} (hs : 0 < s)
    (hv : 0 < v) (hR1 : R (193 / 64) s < 1) (hb1 : R (10 / 3) v < 1) :
    p m (L - j) ((collatzT^[t + j] m : ℕ) : ℚ) ≤
      ((R (193 / 64) s)⁻¹ * ((((collatzT^[t] m : ℕ) : ℝ) + 1) / 64) ^ s
        + ((64 : ℝ) / m) ^ v) * rho s v ^ L := by
  have hq : (0 : ℝ) < 193 / 64 := by norm_num
  have hRp := R_pos hq s
  have hbp := R_pos (by norm_num : (0 : ℝ) < 10 / 3) v
  set x : ℝ := ((collatzT^[t] m : ℕ) : ℝ) with hx
  have hx0 : 0 ≤ x := Nat.cast_nonneg _
  set y : ℚ := ((collatzT^[t + j] m : ℕ) : ℚ) with hy
  have hy0 : 0 ≤ y := Nat.cast_nonneg _
  have hrn : 8 * L / 11 ≤ L - j := by omega
  have h4 := p_le_split m hm hs hv 64 le_rfl hrn y hy0
  push_cast at h4
  -- the passage term
  have hyb : (y : ℝ) ≤ (3 / 2) ^ j * (x + 1) := by
    have h := iter_succ_le (collatzT^[t] m) j
    rw [← Function.iterate_add_apply] at h
    rw [add_comm j t] at h
    have hc : (((y + 1 : ℚ)) : ℝ) ≤
        ((((3 / 2 : ℚ) ^ j * (((collatzT^[t] m : ℕ) : ℚ) + 1) : ℚ)) : ℝ) :=
      Rat.cast_le.mpr h
    push_cast at hc
    linarith
  have hA1 : ((y : ℝ) / 64) ^ s ≤ ((x + 1) / 64) ^ s * (((3 / 2 : ℝ) ^ (s / 4)) ^ L) := by
    have h1 : ((y : ℝ) / 64) ^ s ≤ (((3 / 2) ^ j * ((x + 1) / 64))) ^ s := by
      apply Real.rpow_le_rpow (by positivity) _ hs.le
      have : ((3 / 2 : ℝ) ^ j * ((x + 1) / 64)) = (3 / 2) ^ j * (x + 1) / 64 := by ring
      rw [this]
      exact div_le_div_of_nonneg_right hyb (by norm_num)
    rw [Real.mul_rpow (by positivity) (by positivity)] at h1
    have h2 : (((3 / 2 : ℝ) ^ j) ^ s) ≤ (((3 / 2 : ℝ) ^ (s / 4)) ^ L) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← Real.rpow_natCast,
        ← Real.rpow_mul (by norm_num)]
      apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
      have : (4 * j : ℝ) ≤ L := by exact_mod_cast (by omega : 4 * j ≤ L)
      nlinarith
    refine h1.trans ?_
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_left h2 (Real.rpow_nonneg (by positivity) _)
  -- the decay of the passage factor
  have hA2 : R (193 / 64) s ^ (8 * L / 11) ≤
      (R (193 / 64) s)⁻¹ * ((R (193 / 64) s ^ (8 / 11 : ℝ)) ^ L) := by
    have e : (R (193 / 64) s ^ (8 / 11 : ℝ)) ^ L = R (193 / 64) s ^ ((8 / 11 : ℝ) * L) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul hRp.le]
    rw [e, ← Real.rpow_natCast]
    have hc : (8 / 11 : ℝ) * L - 1 ≤ ((8 * L / 11 : ℕ) : ℝ) := by
      have : (8 * L : ℝ) ≤ 11 * ((8 * L / 11 : ℕ) : ℝ) + 10 := by
        exact_mod_cast (by omega : 8 * L ≤ 11 * (8 * L / 11) + 10)
      linarith
    calc R (193 / 64) s ^ ((8 * L / 11 : ℕ) : ℝ)
        ≤ R (193 / 64) s ^ ((8 / 11 : ℝ) * L - 1) :=
          Real.rpow_le_rpow_of_exponent_ge hRp hR1.le hc
      _ = _ := by
        rw [Real.rpow_sub hRp, Real.rpow_one]
        ring
  -- the decay of the bounded-height tail
  have hB : R (10 / 3) v ^ (L - j - 8 * L / 11) ≤ (R (10 / 3) v ^ (1 / 44 : ℝ)) ^ L := by
    rw [← Real.rpow_natCast, ← Real.rpow_natCast, ← Real.rpow_mul hbp.le]
    apply Real.rpow_le_rpow_of_exponent_ge hbp hb1.le
    have : (L : ℝ) ≤ 44 * ((L - j - 8 * L / 11 : ℕ) : ℝ) := by
      exact_mod_cast (by omega : L ≤ 44 * (L - j - 8 * L / 11))
    linarith
  have hw0 : 0 ≤ (3 / 2 : ℝ) ^ (s / 4) := Real.rpow_nonneg (by norm_num) _
  have hu0 : 0 ≤ R (193 / 64) s ^ (8 / 11 : ℝ) := Real.rpow_nonneg hRp.le _
  have hrho1 : etaS s ^ L ≤ rho s v ^ L :=
    pow_le_pow_left₀ (mul_nonneg hw0 hu0) (le_max_left _ _) L
  have hrho2 : (R (10 / 3) v ^ (1 / 44 : ℝ)) ^ L ≤ rho s v ^ L :=
    pow_le_pow_left₀ (Real.rpow_nonneg hbp.le _) (le_max_right _ _) L
  have hP0 : 0 ≤ ((x + 1) / 64) ^ s := Real.rpow_nonneg (by positivity) _
  have hA : ((y : ℝ) / 64) ^ s * R (193 / 64) s ^ (8 * L / 11) ≤
      (R (193 / 64) s)⁻¹ * (((x + 1) / 64) ^ s) * rho s v ^ L := by
    have hRr : 0 ≤ R (193 / 64) s ^ (8 * L / 11) := pow_nonneg hRp.le _
    calc ((y : ℝ) / 64) ^ s * R (193 / 64) s ^ (8 * L / 11)
        ≤ (((x + 1) / 64) ^ s * (((3 / 2 : ℝ) ^ (s / 4)) ^ L)) *
            ((R (193 / 64) s)⁻¹ * ((R (193 / 64) s ^ (8 / 11 : ℝ)) ^ L)) :=
          mul_le_mul hA1 hA2 hRr (by positivity)
      _ = (R (193 / 64) s)⁻¹ * (((x + 1) / 64) ^ s) * etaS s ^ L := by
        unfold etaS
        rw [mul_pow]
        ring
      _ ≤ _ := by
        have := mul_le_mul_of_nonneg_left hrho1
          (mul_nonneg (inv_nonneg.mpr hRp.le) hP0)
        linarith
  have hQ0 : 0 ≤ ((64 : ℝ) / m) ^ v := Real.rpow_nonneg (by positivity) _
  have hB' := mul_le_mul_of_nonneg_left (hB.trans hrho2) hQ0
  have e : ((R (193 / 64) s)⁻¹ * ((((collatzT^[t] m : ℕ) : ℝ) + 1) / 64) ^ s
        + ((64 : ℝ) / m) ^ v) * rho s v ^ L =
      (R (193 / 64) s)⁻¹ * (((x + 1) / 64) ^ s) * rho s v ^ L +
        ((64 : ℝ) / m) ^ v * rho s v ^ L := by
    rw [← hx]; ring
  rw [e]
  linarith

/-! ## The claim -/

theorem claim : statement := by
  intro k hk
  obtain ⟨s, hs, hR1, hη⟩ := exists_s
  obtain ⟨v, hv, hb1⟩ := exists_v
  have hbp := R_pos (by norm_num : (0 : ℝ) < 10 / 3) v
  have hRp := R_pos (by norm_num : (0 : ℝ) < 193 / 64) s
  have hη0 : 0 < etaS s :=
    mul_pos (Real.rpow_pos_of_pos (by norm_num) _) (Real.rpow_pos_of_pos hRp _)
  have hβ0 : 0 < R (10 / 3) v ^ (1 / 44 : ℝ) := Real.rpow_pos_of_pos hbp _
  have hβ1 : R (10 / 3) v ^ (1 / 44 : ℝ) < 1 :=
    Real.rpow_lt_one hbp.le hb1 (by norm_num)
  have hρ0 : 0 < rho s v := lt_max_of_lt_left hη0
  have hρ1 : rho s v < 1 := max_lt hη hβ1
  refine ⟨rho s v, hρ0, hρ1, fun t => ?_⟩
  set f : ℕ → ℝ := fun m => (R (193 / 64) s)⁻¹ * ((((collatzT^[t] m : ℕ) : ℝ) + 1) / 64) ^ s
    + ((64 : ℝ) / m) ^ v with hf
  have hf0 : ∀ m, 0 ≤ f m := fun m => by
    have := inv_nonneg.mpr hRp.le
    have h1 : 0 ≤ ((((collatzT^[t] m : ℕ) : ℝ) + 1) / 64) ^ s :=
      Real.rpow_nonneg (by positivity) _
    have h2 : 0 ≤ ((64 : ℝ) / m) ^ v := Real.rpow_nonneg (by positivity) _
    simp only [hf]
    positivity
  refine ⟨1 + ∑ m ∈ Finset.Icc (2 ^ k + 1) (2 * 2 ^ k), f m, ?_, ?_⟩
  · have : 0 ≤ ∑ m ∈ Finset.Icc (2 ^ k + 1) (2 * 2 ^ k), f m :=
      Finset.sum_nonneg (fun m _ => hf0 m)
    linarith
  intro j hj L hL
  have hN : 2 ≤ 2 ^ k := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) hk
  have hρL : 0 ≤ rho s v ^ L := pow_nonneg hρ0.le L
  unfold M
  classical
  calc _ ≤ ∑ m ∈ (Finset.Icc (2 ^ k + 1) (2 * 2 ^ k)).filter (fun m => (t : ℕ∞) < tau m),
        f m * rho s v ^ L := by
        apply Finset.sum_le_sum
        intro m hmem
        rw [Finset.mem_filter] at hmem
        obtain ⟨hmI, htau⟩ := hmem
        have hm3 : 3 ≤ m := by
          have := (Finset.mem_Icc.mp hmI).1
          omega
        split_ifs
        · exact term_bound m t (j m L) L hm3 (hj m hmI htau L hL) hs hv hR1 hb1
        · exact mul_nonneg (hf0 m) hρL
    _ ≤ ∑ m ∈ Finset.Icc (2 ^ k + 1) (2 * 2 ^ k), f m * rho s v ^ L :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          (fun m _ _ => mul_nonneg (hf0 m) hρL)
    _ = (∑ m ∈ Finset.Icc (2 ^ k + 1) (2 * 2 ^ k), f m) * rho s v ^ L := by
        rw [Finset.sum_mul]
    _ ≤ _ := by
        apply mul_le_mul_of_nonneg_right _ hρL
        linarith

end Collatz.L7000
