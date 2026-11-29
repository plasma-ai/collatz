/-
Collatz/SpinePotential/L9020_GeCarryAndComplexityDictionary/Proof.lean --
proof of claim L9020.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Block lemma: the seven parity bits of `M0` / `M1` hold exactly when the
  entry value is `91` / `39` modulo `128`, and then `128 T^7 y = 243 y + B`
  (`block_fwd`, `block_bwd`); an itinerary is a chain of blocks
  (`itin_block`, `itin_of_block`).
* Normalization: every block output is `4 mod 9` and every admission
  forces `3 mod 4`, so `x = 36 v - 5` after the first block
  (`bnd_mod36`, `vOf_eq`); substitution gives the carry recurrence and
  the residues `88`, `19` (`vOf_rec`), packaged as `GE`.
* Ceiling dictionary: `v >= 19` gives `w = v - 1 > 0` and carries
  `115 - r` in `{106, 107}` (`GE.ceil`); the converse rebuilds the blocks
  from the carries (`converse`).
* Geometric tail: `S_n` is a convergent `tsum` in `[8/115, 9/115]` with
  `S_(n+1) = rho S_n - r_n/128` (`Sx_bounds`, `Sx_rec`), whence
  `v_n = theta rho^n + S_n` (`GE.theta`).
* Equal factors: `k`-step affine compositions (`Rs`, `GE.comp`) and
  coprimality give `128^L | v_j - v_i`, hence `128^(L+j) < 243^j v_0`
  (`GE.equal_factors`); pigeonhole on the factors gives the complexity
  inequality and the liminf (`GE.exists_pair`, `GE.complexityBound`).
* Periodic words: a repeated period forces `Q^s | D` for all `s`, so
  `D = 0` and `v` is constant on the period, contradicting strict
  growth (`GE.not_eventuallyPeriodic`).
* Thue-Morse: blocks `1` and `2` of every dyadic scale agree
  (`thueMorse_add`), giving equal factors of length `2^a` at positions
  at most `2 * 2^a` apart, which `final_contra` rules out for large `a`
  (`GE.not_thueMorse`).
-/
import Collatz.SpinePotential.L9020_GeCarryAndComplexityDictionary.Statement

namespace Collatz.L9020

/-! ## Block lemma -/

theorem step_odd {z z' : ℕ} (h : z' = collatzT z) (hz : z % 2 = 1) : 2 * z' = 3 * z + 1 := by
  rw [collatzT_of_odd hz] at h; omega

theorem step_even {z z' : ℕ} (h : z' = collatzT z) (hz : z % 2 = 0) : 2 * z' = z := by
  rw [collatzT_of_even hz] at h; omega

theorem iter_succ (y i : ℕ) : collatzT^[i + 1] y = collatzT (collatzT^[i] y) :=
  Function.iterate_succ_apply' _ _ _

theorem mod_of_false {a y : ℕ} (h : 128 * a = 243 * y + 287) : y % 128 = 91 := by omega

theorem block_false_aux (z : ℕ → ℕ) (hz : ∀ i, z (i + 1) = collatzT (z i))
    (H : ∀ m < 7, z m % 2 = (block false).getD m 0) :
    z 0 % 128 = 91 ∧ 128 * z 7 = 243 * z 0 + 287 := by
  have h0 : z 0 % 2 = 1 := by simpa [block] using H 0 (by norm_num)
  have h1 : z 1 % 2 = 1 := by simpa [block] using H 1 (by norm_num)
  have h2 : z 2 % 2 = 0 := by simpa [block] using H 2 (by norm_num)
  have h3 : z 3 % 2 = 1 := by simpa [block] using H 3 (by norm_num)
  have h4 : z 4 % 2 = 1 := by simpa [block] using H 4 (by norm_num)
  have h5 : z 5 % 2 = 1 := by simpa [block] using H 5 (by norm_num)
  have h6 : z 6 % 2 = 0 := by simpa [block] using H 6 (by norm_num)
  have e1 : 2 * z 1 = 3 * z 0 + 1 := step_odd (hz 0) h0
  have e2 : 2 * z 2 = 3 * z 1 + 1 := step_odd (hz 1) h1
  have e3 : 2 * z 3 = z 2 := step_even (hz 2) h2
  have e4 : 2 * z 4 = 3 * z 3 + 1 := step_odd (hz 3) h3
  have e5 : 2 * z 5 = 3 * z 4 + 1 := step_odd (hz 4) h4
  have e6 : 2 * z 6 = 3 * z 5 + 1 := step_odd (hz 5) h5
  have e7 : 2 * z 7 = z 6 := step_even (hz 6) h6
  have key : 128 * z 7 = 243 * z 0 + 287 := by linarith
  exact ⟨mod_of_false key, key⟩

theorem mod_of_true {a y : ℕ} (h : 128 * a = 243 * y + 251) : y % 128 = 39 := by omega

theorem block_true_aux (z : ℕ → ℕ) (hz : ∀ i, z (i + 1) = collatzT (z i))
    (H : ∀ m < 7, z m % 2 = (block true).getD m 0) :
    z 0 % 128 = 39 ∧ 128 * z 7 = 243 * z 0 + 251 := by
  have h0 : z 0 % 2 = 1 := by simpa [block] using H 0 (by norm_num)
  have h1 : z 1 % 2 = 1 := by simpa [block] using H 1 (by norm_num)
  have h2 : z 2 % 2 = 1 := by simpa [block] using H 2 (by norm_num)
  have h3 : z 3 % 2 = 0 := by simpa [block] using H 3 (by norm_num)
  have h4 : z 4 % 2 = 1 := by simpa [block] using H 4 (by norm_num)
  have h5 : z 5 % 2 = 1 := by simpa [block] using H 5 (by norm_num)
  have h6 : z 6 % 2 = 0 := by simpa [block] using H 6 (by norm_num)
  have e1 : 2 * z 1 = 3 * z 0 + 1 := step_odd (hz 0) h0
  have e2 : 2 * z 2 = 3 * z 1 + 1 := step_odd (hz 1) h1
  have e3 : 2 * z 3 = 3 * z 2 + 1 := step_odd (hz 2) h2
  have e4 : 2 * z 4 = z 3 := step_even (hz 3) h3
  have e5 : 2 * z 5 = 3 * z 4 + 1 := step_odd (hz 4) h4
  have e6 : 2 * z 6 = 3 * z 5 + 1 := step_odd (hz 5) h5
  have e7 : 2 * z 7 = z 6 := step_even (hz 6) h6
  have key : 128 * z 7 = 243 * z 0 + 251 := by linarith
  exact ⟨mod_of_true key, key⟩

/-- Residue of the entry point of a block. -/
def res (β : Bool) : ℕ := if β then 39 else 91

/-- Offset of a block's affine map. -/
def off (β : Bool) : ℕ := if β then 251 else 287

theorem block_fwd (β : Bool) (z : ℕ → ℕ) (hz : ∀ i, z (i + 1) = collatzT (z i))
    (H : ∀ m < 7, z m % 2 = (block β).getD m 0) :
    z 0 % 128 = res β ∧ 128 * z 7 = 243 * z 0 + off β := by
  cases β
  · exact block_false_aux z hz H
  · exact block_true_aux z hz H

theorem block_bwd_false (z : ℕ → ℕ) (hz : ∀ i, z (i + 1) = collatzT (z i))
    (hy : z 0 % 128 = 91) : ∀ m < 7, z m % 2 = (block false).getD m 0 := by
  have h0 : z 0 % 2 = 1 := by omega
  have e1 : 2 * z 1 = 3 * z 0 + 1 := step_odd (hz 0) h0
  have h1 : z 1 % 2 = 1 := by omega
  have e2 : 2 * z 2 = 3 * z 1 + 1 := step_odd (hz 1) h1
  have h2 : z 2 % 2 = 0 := by omega
  have e3 : 2 * z 3 = z 2 := step_even (hz 2) h2
  have h3 : z 3 % 2 = 1 := by omega
  have e4 : 2 * z 4 = 3 * z 3 + 1 := step_odd (hz 3) h3
  have h4 : z 4 % 2 = 1 := by omega
  have e5 : 2 * z 5 = 3 * z 4 + 1 := step_odd (hz 4) h4
  have h5 : z 5 % 2 = 1 := by omega
  have e6 : 2 * z 6 = 3 * z 5 + 1 := step_odd (hz 5) h5
  have h6 : z 6 % 2 = 0 := by omega
  intro m hm
  interval_cases m <;> simpa [block] using ‹_›

theorem block_bwd_true (z : ℕ → ℕ) (hz : ∀ i, z (i + 1) = collatzT (z i))
    (hy : z 0 % 128 = 39) : ∀ m < 7, z m % 2 = (block true).getD m 0 := by
  have h0 : z 0 % 2 = 1 := by omega
  have e1 : 2 * z 1 = 3 * z 0 + 1 := step_odd (hz 0) h0
  have h1 : z 1 % 2 = 1 := by omega
  have e2 : 2 * z 2 = 3 * z 1 + 1 := step_odd (hz 1) h1
  have h2 : z 2 % 2 = 1 := by omega
  have e3 : 2 * z 3 = 3 * z 2 + 1 := step_odd (hz 2) h2
  have h3 : z 3 % 2 = 0 := by omega
  have e4 : 2 * z 4 = z 3 := step_even (hz 3) h3
  have h4 : z 4 % 2 = 1 := by omega
  have e5 : 2 * z 5 = 3 * z 4 + 1 := step_odd (hz 4) h4
  have h5 : z 5 % 2 = 1 := by omega
  have e6 : 2 * z 6 = 3 * z 5 + 1 := step_odd (hz 5) h5
  have h6 : z 6 % 2 = 0 := by omega
  intro m hm
  interval_cases m <;> simpa [block] using ‹_›

theorem block_bwd (β : Bool) (z : ℕ → ℕ) (hz : ∀ i, z (i + 1) = collatzT (z i))
    (hy : z 0 % 128 = res β) : ∀ m < 7, z m % 2 = (block β).getD m 0 := by
  cases β
  · exact block_bwd_false z hz hy
  · exact block_bwd_true z hz hy

/-! ## Itineraries and block boundaries -/

/-- The orbit value at block boundary `n`. -/
def bnd (x n : ℕ) : ℕ := collatzT^[7 * n] x

theorem bnd_succ (x n : ℕ) : bnd x (n + 1) = collatzT^[7] (bnd x n) := by
  simp only [bnd]
  rw [show 7 * (n + 1) = 7 + 7 * n by ring, Function.iterate_add_apply]

theorem iter_bnd (x n m : ℕ) : collatzT^[m] (bnd x n) = collatzT^[7 * n + m] x := by
  simp only [bnd]
  rw [← Function.iterate_add_apply, add_comm]

theorem bit_block (b : ℕ → Bool) (n m : ℕ) (hm : m < 7) :
    bit b (7 * n + m) = (block (b n)).getD m 0 := by
  have h1 : (7 * n + m) / 7 = n := by omega
  have h2 : (7 * n + m) % 7 = m := by omega
  simp only [bit, h1, h2]

theorem itin_block {b : ℕ → Bool} {x : ℕ} (hI : ∀ i, parityVec x i = bit b i) (n : ℕ) :
    bnd x n % 128 = res (b n) ∧ 128 * bnd x (n + 1) = 243 * bnd x n + off (b n) := by
  rw [bnd_succ]
  refine block_fwd (b n) (fun i => collatzT^[i] (bnd x n)) (fun i => iter_succ _ i) ?_
  intro m hm
  simp only [iter_bnd]
  have := hI (7 * n + m)
  rw [bit_block b n m hm] at this
  exact this

theorem itin_of_block {c : ℕ → Bool} {x : ℕ}
    (h : ∀ n, bnd x n % 128 = res (c n) ∧ bnd x (n + 1) = collatzT^[7] (bnd x n)) :
    ∀ i, parityVec x i = bit c i := by
  intro i
  have hi : i = 7 * (i / 7) + i % 7 := by omega
  have hm : i % 7 < 7 := Nat.mod_lt _ (by norm_num)
  have := block_bwd (c (i / 7)) (fun j => collatzT^[j] (bnd x (i / 7))) (fun j => iter_succ _ j)
    (h (i / 7)).1 (i % 7) hm
  simp only [iter_bnd] at this
  rw [← hi] at this
  have hb := bit_block c (i / 7) (i % 7) hm
  rw [← hi] at hb
  rw [hb]
  exact this

/-! ## The GE normalization -/

theorem bnd_mod36 {b : ℕ → Bool} {x : ℕ} (hI : ∀ i, parityVec x i = bit b i) (n : ℕ) :
    bnd x (n + 1) % 36 = 31 := by
  have h1 := itin_block hI n
  have h2 := itin_block hI (n + 1)
  cases hb : b n <;> cases hb' : b (n + 1) <;> simp only [hb, hb', res, off] at h1 h2 <;>
    simp at h1 h2 <;> omega

/-- The normalized variable `v_n`. -/
def vOf (x n : ℕ) : ℤ := (((bnd x (n + 1) + 5) / 36 : ℕ) : ℤ)

theorem vOf_eq {b : ℕ → Bool} {x : ℕ} (hI : ∀ i, parityVec x i = bit b i) (n : ℕ) :
    ((bnd x (n + 1) : ℕ) : ℤ) = 36 * vOf x n - 5 := by
  have := bnd_mod36 hI n
  simp only [vOf]
  omega

theorem vOf_rec {b : ℕ → Bool} {x : ℕ} (hI : ∀ i, parityVec x i = bit b i) (n : ℕ) :
    128 * vOf x (n + 1) = 243 * vOf x n - carry (carryWord b n) ∧
      vOf x n % 128 = (if carryWord b n then 19 else 88) := by
  have h1 := vOf_eq hI n
  have h2 := vOf_eq hI (n + 1)
  have h3 := itin_block hI (n + 1)
  have h4 : ((128 * bnd x (n + 2) : ℕ) : ℤ) = ((243 * bnd x (n + 1) + off (b (n + 1)) : ℕ) : ℤ) :=
    by rw [h3.2]
  push_cast at h4
  rw [h1, h2] at h4
  cases hb : b (n + 1) <;> simp [carryWord, carry, off, hb] at h4 ⊢ <;> omega

theorem vOf_pos {b : ℕ → Bool} {x : ℕ} (hI : ∀ i, parityVec x i = bit b i) (n : ℕ) :
    0 < vOf x n := by
  have h1 := vOf_eq hI n
  have := bnd_mod36 hI n
  simp only [vOf]
  omega

/-! ## GE paths -/

/-- A positive integer GE path: `v_n >= 1`, `128 v_(n+1) = 243 v_n - r_n`. -/
def GE (v : ℕ → ℤ) (c : ℕ → Bool) : Prop :=
  ∀ n, 1 ≤ v n ∧ 128 * v (n + 1) = 243 * v n - carry (c n)

theorem carry_cases (β : Bool) : carry β = 8 ∨ carry β = 9 := by
  cases β <;> simp [carry]

theorem GE.lt_succ {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) (n : ℕ) : v n < v (n + 1) := by
  have h1 := (h n).1
  have h2 := (h n).2
  rcases carry_cases (c n) with h3 | h3 <;> omega

theorem GE.strictMono {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) : StrictMono v :=
  strictMono_nat_of_lt_succ h.lt_succ

theorem GE.res {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) (n : ℕ) :
    v n % 128 = (if c n then 19 else 88) := by
  have h2 := (h n).2
  cases hb : c n <;> simp [hb, carry] at h2 ⊢ <;> omega

theorem GE.ge19 {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) (n : ℕ) : 19 ≤ v n := by
  have h1 := (h n).1
  have h2 := h.res n
  cases hb : c n <;> simp only [hb] at h2 <;> simp at h2 <;> omega

theorem GE.ceil {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) (n : ℕ) :
    0 < v n - 1 ∧ v (n + 1) - 1 = ⌈((243 * (v n - 1) : ℤ) : ℚ) / 128⌉ ∧
      128 * (v (n + 1) - 1) - 243 * (v n - 1) ∈ ({106, 107} : Set ℤ) := by
  have h1 := h.ge19 n
  have h2 := (h n).2
  have h3 : 128 * (v (n + 1) - 1) - 243 * (v n - 1) = 115 - carry (c n) := by omega
  refine ⟨by omega, ?_, ?_⟩
  · symm
    rw [Int.ceil_eq_iff]
    have h4 : ((128 * (v (n + 1) - 1) : ℤ) : ℚ) = ((243 * (v n - 1) + (115 - carry (c n)) : ℤ) : ℚ) := by
      congr 1; omega
    push_cast at h4
    have h5 : (carry (c n) : ℚ) = 8 ∨ (carry (c n) : ℚ) = 9 := by
      rcases carry_cases (c n) with h | h <;> simp [h]
    constructor
    · rw [lt_div_iff₀ (by norm_num)]
      rcases h5 with h5 | h5 <;> rw [h5] at h4 <;> push_cast <;> linarith
    · rw [div_le_iff₀ (by norm_num)]
      rcases h5 with h5 | h5 <;> rw [h5] at h4 <;> push_cast <;> linarith
  · rw [h3]
    rcases carry_cases (c n) with h | h <;> rw [h] <;> simp

/-! ## The geometric tail `S_n` -/

theorem carry_real (β : Bool) : (8 : ℝ) ≤ carry β ∧ (carry β : ℝ) ≤ 9 := by
  cases β <;> simp [carry] <;> norm_num

theorem rho_pos : 0 < rho := by unfold rho; norm_num

theorem rho_gt_one : 1 < rho := by unfold rho; norm_num

theorem rho_inv : rho⁻¹ = 128 / 243 := by unfold rho; norm_num

theorem inv_pow_rho (j : ℕ) : (rho ^ j)⁻¹ = (128 / 243 : ℝ) ^ j := by
  rw [← inv_pow, rho_inv]

theorem geom_sum : ∑' j : ℕ, ((128 / 243 : ℝ)) ^ j = 243 / 115 := by
  rw [tsum_geometric_of_lt_one (by norm_num) (by norm_num)]; norm_num

theorem geom_summable : Summable (fun j : ℕ => ((128 / 243 : ℝ)) ^ j) :=
  summable_geometric_of_lt_one (by norm_num) (by norm_num)

/-- `S_n` for a word `c`. -/
noncomputable def Sx (c : ℕ → Bool) (n : ℕ) : ℝ :=
  (1 / 243) * ∑' j : ℕ, (carry (c (n + j)) : ℝ) * (rho ^ j)⁻¹

theorem term_summable (c : ℕ → Bool) (n : ℕ) :
    Summable (fun j : ℕ => (carry (c (n + j)) : ℝ) * (rho ^ j)⁻¹) := by
  refine Summable.of_nonneg_of_le (fun j => ?_) (fun j => ?_)
    (geom_summable.mul_left 9)
  · have := (carry_real (c (n + j))).1
    rw [inv_pow_rho]; positivity
  · have := (carry_real (c (n + j))).2
    rw [inv_pow_rho]
    exact mul_le_mul_of_nonneg_right this (by positivity)

theorem Sx_bounds (c : ℕ → Bool) (n : ℕ) : 8 / 115 ≤ Sx c n ∧ Sx c n ≤ 9 / 115 := by
  unfold Sx
  have hs := term_summable c n
  constructor
  · have : ∑' j : ℕ, (8 : ℝ) * (128 / 243) ^ j ≤
        ∑' j : ℕ, (carry (c (n + j)) : ℝ) * (rho ^ j)⁻¹ := by
      refine Summable.tsum_le_tsum (fun j => ?_) (geom_summable.mul_left 8) hs
      rw [inv_pow_rho]
      exact mul_le_mul_of_nonneg_right (carry_real _).1 (by positivity)
    rw [tsum_mul_left, geom_sum] at this
    linarith
  · have : ∑' j : ℕ, (carry (c (n + j)) : ℝ) * (rho ^ j)⁻¹ ≤
        ∑' j : ℕ, (9 : ℝ) * (128 / 243) ^ j := by
      refine Summable.tsum_le_tsum (fun j => ?_) hs (geom_summable.mul_left 9)
      rw [inv_pow_rho]
      exact mul_le_mul_of_nonneg_right (carry_real _).2 (by positivity)
    rw [tsum_mul_left, geom_sum] at this
    linarith

theorem Sx_rec (c : ℕ → Bool) (n : ℕ) :
    Sx c (n + 1) = rho * Sx c n - (carry (c n) : ℝ) / 128 := by
  unfold Sx
  have hs := term_summable c n
  rw [hs.tsum_eq_zero_add]
  have : ∀ j : ℕ, (carry (c (n + (j + 1))) : ℝ) * (rho ^ (j + 1))⁻¹ =
      rho⁻¹ * ((carry (c (n + 1 + j)) : ℝ) * (rho ^ j)⁻¹) := by
    intro j
    rw [pow_succ, mul_inv, show n + (j + 1) = n + 1 + j by ring]; ring
  simp only [this, tsum_mul_left]
  have hr : rho * rho⁻¹ = 1 := mul_inv_cancel₀ rho_pos.ne'
  have hr2 : rho = 243 / 128 := rfl
  simp only [pow_zero, inv_one, mul_one, add_zero]
  rw [rho_inv, hr2]
  ring

theorem GE.theta {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) :
    ∃ θ : ℝ, 0 < θ ∧ ∀ n, (v n : ℝ) = θ * rho ^ n + Sx c n := by
  refine ⟨(v 0 : ℝ) - Sx c 0, ?_, ?_⟩
  · have h1 : (1 : ℝ) ≤ v 0 := by exact_mod_cast (h 0).1
    have := (Sx_bounds c 0).2
    linarith
  · intro n
    induction n with
    | zero => simp
    | succ k ih =>
      have h2 : (128 : ℝ) * v (k + 1) = 243 * v k - carry (c k) := by
        exact_mod_cast (h k).2
      rw [Sx_rec, pow_succ]
      have hr : rho = 243 / 128 := rfl
      rw [hr] at ih ⊢
      linarith

/-! ## Affine compositions and the equal-factor lemma -/

/-- The accumulated carry of `L` steps from `n`. -/
def Rs (c : ℕ → Bool) (n : ℕ) : ℕ → ℤ
  | 0 => 0
  | L + 1 => 243 * Rs c n L + 128 ^ L * carry (c (n + L))

theorem Rs_nonneg (c : ℕ → Bool) (n L : ℕ) : 0 ≤ Rs c n L := by
  induction L with
  | zero => simp [Rs]
  | succ L ih =>
    have : 0 ≤ carry (c (n + L)) := by rcases carry_cases (c (n + L)) with h | h <;> rw [h] <;> norm_num
    simp only [Rs]
    positivity

theorem Rs_congr (c : ℕ → Bool) {i j : ℕ} (L : ℕ) (h : ∀ m < L, c (i + m) = c (j + m)) :
    Rs c i L = Rs c j L := by
  induction L with
  | zero => rfl
  | succ L ih =>
    simp only [Rs]
    rw [ih (fun m hm => h m (by omega)), h L (by omega)]

theorem GE.comp {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) (n L : ℕ) :
    128 ^ L * v (n + L) = 243 ^ L * v n - Rs c n L := by
  induction L with
  | zero => simp [Rs]
  | succ L ih =>
    have h2 := (h (n + L)).2
    simp only [Rs, pow_succ]
    rw [show n + (L + 1) = n + L + 1 by ring]
    linear_combination 128 ^ L * h2 + 243 * ih

theorem GE.pow_le {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) (n : ℕ) :
    128 ^ n * v n ≤ 243 ^ n * v 0 := by
  have := h.comp 0 n
  have h2 := Rs_nonneg c 0 n
  simp only [zero_add] at this
  linarith

theorem coprime_pow (L : ℕ) : IsCoprime ((128 : ℤ) ^ L) (243 ^ L) :=
  IsCoprime.pow (Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num))

theorem GE.equal_factors {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) {i j L : ℕ} (hij : i < j)
    (hf : ∀ m < L, c (i + m) = c (j + m)) : (128 : ℤ) ^ (L + j) < 243 ^ j * v 0 := by
  have ci := h.comp i L
  have cj := h.comp j L
  rw [Rs_congr c L hf] at ci
  have hd : (128 : ℤ) ^ L ∣ 243 ^ L * (v j - v i) := by
    refine ⟨v (j + L) - v (i + L), ?_⟩
    linear_combination ci - cj
  have hd2 : (128 : ℤ) ^ L ∣ v j - v i := (coprime_pow L).dvd_of_dvd_mul_left hd
  have hlt := h.strictMono hij
  have hle := Int.le_of_dvd (by omega) hd2
  have hi := (h i).1
  have h3 := h.pow_le j
  have h4 : (128 : ℤ) ^ L < v j := by omega
  have h5 : (0 : ℤ) < 128 ^ j := by positivity
  calc (128 : ℤ) ^ (L + j) = 128 ^ L * 128 ^ j := pow_add _ _ _
    _ < v j * 128 ^ j := mul_lt_mul_of_pos_right h4 h5
    _ = 128 ^ j * v j := mul_comm _ _
    _ ≤ 243 ^ j * v 0 := h3

/-! ## The complexity bound -/

theorem GE.exists_pair {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) (k : ℕ) :
    ∃ j ≤ factorComplexity c k, (128 : ℤ) ^ (k + j) < 243 ^ j * v 0 := by
  have hfin : {w : Fin k → Bool | ∃ i : ℕ, ∀ j : Fin k, c (i + j) = w j}.Finite :=
    Set.toFinite _
  have hcard : hfin.toFinset.card = factorComplexity c k := by
    rw [factorComplexity, Set.ncard_eq_toFinset_card _ hfin]
  obtain ⟨x, hx, y, hy, hxy, hfxy⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to
    (s := Finset.range (factorComplexity c k + 1)) (t := hfin.toFinset)
    (f := fun i : ℕ => (fun j : Fin k => c (i + j)))
    (by rw [hcard, Finset.card_range]; omega)
    (fun i _ => (Set.Finite.mem_toFinset hfin).2 ⟨i, fun j => rfl⟩)
  have hfac : ∀ m < k, c (x + m) = c (y + m) := by
    intro m hm
    exact congrFun hfxy ⟨m, hm⟩
  rw [Finset.mem_range] at hx hy
  rcases lt_or_gt_of_ne hxy with hlt | hlt
  · exact ⟨y, by omega, h.equal_factors hlt hfac⟩
  · exact ⟨x, by omega, h.equal_factors hlt (fun m hm => (hfac m hm).symm)⟩

theorem log_rho_pos : 0 < Real.log rho := Real.log_pos rho_gt_one

theorem log_rho_eq : Real.log rho = Real.log 243 - Real.log 128 := by
  unfold rho; rw [Real.log_div (by norm_num) (by norm_num)]

theorem GE.complexity_real {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) (k : ℕ) :
    (k : ℝ) * Real.log 128 < (factorComplexity c k : ℝ) * Real.log rho + Real.log (v 0) := by
  obtain ⟨j, hj, hlt⟩ := h.exists_pair k
  have hv0 : (0 : ℝ) < v 0 := by exact_mod_cast (h 0).1
  have hlt' : (128 : ℝ) ^ (k + j) < 243 ^ j * v 0 := by exact_mod_cast hlt
  have := Real.log_lt_log (by positivity) hlt'
  rw [Real.log_pow, Real.log_mul (by positivity) hv0.ne', Real.log_pow] at this
  push_cast at this
  have hjr : (j : ℝ) ≤ factorComplexity c k := by exact_mod_cast hj
  have := mul_le_mul_of_nonneg_right hjr log_rho_pos.le
  rw [log_rho_eq] at this ⊢
  nlinarith

theorem GE.complexityBound {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) : ComplexityBound c := by
  unfold ComplexityBound
  set L : ℝ := Real.log 128 / Real.log rho with hL
  set C : ℝ := Real.log (v 0) / Real.log rho with hC
  have hlim : Filter.Tendsto (fun k : ℕ => ENNReal.ofReal (L - C / k)) Filter.atTop
      (nhds (ENNReal.ofReal L)) := by
    refine ENNReal.tendsto_ofReal ?_
    have := (tendsto_const_nhds (x := L)).sub (tendsto_const_div_atTop_nhds_zero_nat C)
    simpa using this
  rw [← hlim.liminf_eq]
  refine Filter.liminf_le_liminf ?_
  filter_upwards [Filter.eventually_ge_atTop 1] with k hk
  have hk0 : (0 : ℝ) < k := by exact_mod_cast hk
  have h1 := h.complexity_real k
  have hlr := log_rho_pos
  have h2 : L - C / k ≤ (factorComplexity c k : ℝ) / k := by
    have key : (factorComplexity c k : ℝ) / k - (L - C / k) =
        ((factorComplexity c k : ℝ) * Real.log rho + Real.log (v 0) - k * Real.log 128) /
          (k * Real.log rho) := by
      rw [hL, hC]; field_simp; ring
    have : 0 < ((factorComplexity c k : ℝ) * Real.log rho + Real.log (v 0) - k * Real.log 128) /
          (k * Real.log rho) := div_pos (by linarith) (by positivity)
    linarith
  have : (factorComplexity c k : ENNReal) / (k : ENNReal) =
      ENNReal.ofReal ((factorComplexity c k : ℝ) / k) := by
    rw [ENNReal.ofReal_div_of_pos hk0, ENNReal.ofReal_natCast, ENNReal.ofReal_natCast]
  rw [this]
  exact ENNReal.ofReal_le_ofReal h2

theorem ComplexityBound.of_le {c d : ℕ → Bool} (h : ComplexityBound c)
    (hle : ∀ k, factorComplexity c k ≤ factorComplexity d k) : ComplexityBound d := by
  unfold ComplexityBound at *
  refine h.trans (Filter.liminf_le_liminf (Filter.Eventually.of_forall fun k => ?_))
  gcongr
  exact_mod_cast hle k

theorem factorComplexity_carryWord_le (b : ℕ → Bool) (k : ℕ) :
    factorComplexity (carryWord b) k ≤ factorComplexity b k := by
  unfold factorComplexity
  refine Set.ncard_le_ncard ?_ (Set.toFinite _)
  rintro w ⟨i, hi⟩
  exact ⟨i + 1, fun j => by rw [← hi j]; simp only [carryWord]; ring_nf⟩

/-! ## Eventually periodic carry words -/

theorem GE.not_eventuallyPeriodic {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) :
    ¬ EventuallyPeriodic c := by
  rintro ⟨N, P, hP, hper⟩
  have hc : ∀ s m, c (N + s * P + m) = c (N + m) := by
    intro s
    induction s with
    | zero => intro m; simp
    | succ s ih =>
      intro m
      have := hper (N + s * P + m) (by omega)
      rw [show N + (s + 1) * P + m = N + s * P + m + P by ring, this, ih]
  set R := Rs c N P with hR
  set Q : ℤ := 128 ^ P with hQ
  set A : ℤ := 243 ^ P with hA
  have hstep : ∀ s, Q * v (N + (s + 1) * P) = A * v (N + s * P) - R := by
    intro s
    have := h.comp (N + s * P) P
    rw [Rs_congr c P (fun m _ => hc s m)] at this
    rw [show N + (s + 1) * P = N + s * P + P by ring]
    exact this
  set D := (A - Q) * v N - R with hD
  have hclaim : ∀ s, Q ^ s * ((A - Q) * v (N + s * P) - R) = A ^ s * D := by
    intro s
    induction s with
    | zero => simp [hD]
    | succ s ih =>
      have := hstep s
      calc Q ^ (s + 1) * ((A - Q) * v (N + (s + 1) * P) - R)
          = Q ^ s * ((A - Q) * (Q * v (N + (s + 1) * P)) - Q * R) := by ring
        _ = Q ^ s * ((A - Q) * (A * v (N + s * P) - R) - Q * R) := by rw [this]
        _ = A * (Q ^ s * ((A - Q) * v (N + s * P) - R)) := by ring
        _ = A ^ (s + 1) * D := by rw [ih]; ring
  have hcop : ∀ s, IsCoprime (Q ^ s) (A ^ s) := by
    intro s
    rw [hQ, hA, ← pow_mul, ← pow_mul]
    exact coprime_pow _
  have hdvd : ∀ s, Q ^ s ∣ D := by
    intro s
    exact (hcop s).dvd_of_dvd_mul_left ⟨(A - Q) * v (N + s * P) - R, by
      rw [← hclaim s]⟩
  have hD0 : D = 0 := by
    refine Int.eq_zero_of_dvd_of_natAbs_lt_natAbs (hdvd D.natAbs) ?_
    rw [hQ, ← pow_mul, Int.natAbs_pow]
    have h1 : D.natAbs < 2 ^ D.natAbs := Nat.lt_two_pow_self
    have h2 : 2 ^ D.natAbs ≤ (Int.natAbs 128) ^ (P * D.natAbs) := by
      calc 2 ^ D.natAbs ≤ 2 ^ (7 * (P * D.natAbs)) :=
            Nat.pow_le_pow_right (by norm_num)
              (by have := Nat.le_mul_of_pos_left D.natAbs hP; omega)
        _ = (Int.natAbs 128) ^ (P * D.natAbs) := by
            rw [pow_mul]; norm_num
    omega
  have hAQ : Q < A := by
    rw [hQ, hA]; exact pow_lt_pow_left₀ (by norm_num) (by norm_num) hP.ne'
  have hs : ∀ s, (A - Q) * v (N + s * P) - R = 0 := by
    intro s
    refine (mul_eq_zero.1 ?_).resolve_left (pow_ne_zero s (show Q ≠ 0 by rw [hQ]; positivity))
    rw [hclaim s, hD0, mul_zero]
  have e0 := hs 0
  have e1 := hs 1
  have hlt : v N < v (N + 1 * P) := h.strictMono (by omega)
  have : (A - Q) * (v (N + 1 * P) - v N) = 0 := by
    simp only [zero_mul, add_zero] at e0
    linear_combination e1 - e0
  rcases mul_eq_zero.1 this with h3 | h3 <;> omega

theorem EventuallyPeriodic.carryWord {b : ℕ → Bool} (h : EventuallyPeriodic b) :
    EventuallyPeriodic (Collatz.L9020.carryWord b) := by
  obtain ⟨N, P, hP, hper⟩ := h
  refine ⟨N, P, hP, fun n hn => ?_⟩
  have := hper (n + 1) (by omega)
  simp only [Collatz.L9020.carryWord]
  rw [show n + P + 1 = n + 1 + P by ring]
  exact this

/-! ## The Thue-Morse carry word -/

theorem dsum (n : ℕ) : (Nat.digits 2 n).sum = n % 2 + (Nat.digits 2 (n / 2)).sum := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp
  · rw [Nat.digits_def' (by norm_num) hn]
    simp

theorem dsum_add (a : ℕ) : ∀ m, m < 2 ^ a →
    (Nat.digits 2 (2 ^ a + m)).sum = 1 + (Nat.digits 2 m).sum := by
  induction a with
  | zero =>
    intro m hm
    have : m = 0 := by simpa using hm
    subst this
    simp
  | succ a ih =>
    intro m hm
    have hm' : m / 2 < 2 ^ a := by rw [pow_succ] at hm; omega
    rw [dsum (2 ^ (a + 1) + m), dsum m, show (2 ^ (a + 1) + m) / 2 = 2 ^ a + m / 2 by
      rw [pow_succ]; omega, ih _ hm']
    have : (2 ^ (a + 1) + m) % 2 = m % 2 := by rw [pow_succ]; omega
    omega

theorem thueMorse_add (a m : ℕ) (hm : m < 2 ^ a) : thueMorse (2 ^ a + m) = !thueMorse m := by
  unfold thueMorse
  rw [dsum_add a m hm]
  by_cases h : (Nat.digits 2 m).sum % 2 = 1
  · simp [h]; omega
  · simp [h]; omega

theorem final_contra {v0 : ℤ} {L j : ℕ} (hj : j ≤ 2 * L) (h : (128 : ℤ) ^ (L + j) < 243 ^ j * v0)
    (hv : v0 < 2 ^ L) : False := by
  have e : (243 : ℤ) ^ (2 * L) = 243 ^ j * 243 ^ (2 * L - j) := by
    rw [← pow_add]; congr 1; omega
  have h1 : (128 : ℤ) ^ (L + j) * 243 ^ (2 * L - j) < 243 ^ (2 * L) * v0 := by
    rw [e]
    calc (128 : ℤ) ^ (L + j) * 243 ^ (2 * L - j) < 243 ^ j * v0 * 243 ^ (2 * L - j) :=
          mul_lt_mul_of_pos_right h (by positivity)
      _ = 243 ^ j * 243 ^ (2 * L - j) * v0 := by ring
  have h2 : (128 : ℤ) ^ (3 * L) ≤ 128 ^ (L + j) * 243 ^ (2 * L - j) := by
    calc (128 : ℤ) ^ (3 * L) = 128 ^ (L + j) * 128 ^ (2 * L - j) := by
          rw [← pow_add]; congr 1; omega
      _ ≤ 128 ^ (L + j) * 243 ^ (2 * L - j) :=
          mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by norm_num) (by norm_num) _) (by positivity)
  have h3 : (243 : ℤ) ^ (2 * L) * v0 < 243 ^ (2 * L) * 2 ^ L :=
    mul_lt_mul_of_pos_left hv (by positivity)
  have h4 : (243 : ℤ) ^ (2 * L) * 2 ^ L ≤ 128 ^ (3 * L) := by
    calc (243 : ℤ) ^ (2 * L) * 2 ^ L = (243 ^ 2 * 2) ^ L := by
          rw [mul_pow, ← pow_mul, mul_comm 2 L]
      _ ≤ (128 ^ 3) ^ L := pow_le_pow_left₀ (by norm_num) (by norm_num) _
      _ = 128 ^ (3 * L) := by rw [← pow_mul, mul_comm]
  linarith

theorem GE.not_thueMorse {v : ℕ → ℤ} {c : ℕ → Bool} (h : GE v c) (s : ℕ) :
    c ≠ (fun n => thueMorse (n + s)) ∧ c ≠ (fun n => !thueMorse (n + s)) := by
  set a := (v 0).toNat + s with ha
  have hs : s ≤ 2 ^ a := by
    have := @Nat.lt_two_pow_self a
    omega
  have hv : v 0 < 2 ^ (2 ^ a) := by
    have h1 : a < 2 ^ a := Nat.lt_two_pow_self
    have h2 : 2 ^ a < 2 ^ (2 ^ a) := Nat.lt_two_pow_self
    have h3 : v 0 ≤ ((v 0).toNat : ℤ) := Int.self_le_toNat _
    have h5 : (v 0).toNat < 2 ^ (2 ^ a) := by omega
    have h6 : (((v 0).toNat : ℕ) : ℤ) < ((2 ^ (2 ^ a) : ℕ) : ℤ) := by exact_mod_cast h5
    push_cast at h6
    omega
  have key : ∀ f : Bool → Bool, c = (fun n => f (thueMorse (n + s))) →
      (∀ b, f (!b) = !f b) → False := by
    intro f hf hfn
    have hpow : 2 ^ (a + 1) = 2 * 2 ^ a := by ring
    have hp : 0 < 2 ^ a := by positivity
    have hlt : 2 ^ a - s < 2 ^ (a + 1) - s := by omega
    have heq := h.equal_factors (L := 2 ^ a) hlt (fun m hm => by
      rw [hf]
      simp only
      have e1 : 2 ^ a - s + m + s = 2 ^ a + m := by omega
      have e2 : 2 ^ (a + 1) - s + m + s = 2 ^ a * 2 + m := by omega
      rw [e1, e2, thueMorse_add a m hm]
      rw [show 2 ^ a * 2 = 2 ^ (a + 1) by ring, thueMorse_add (a + 1) m (by
        rw [pow_succ]; omega)])
    exact final_contra (by omega) heq hv
  constructor
  · intro hc
    exact key (fun b => b) hc (fun b => rfl)
  · intro hc
    exact key (fun b => !b) hc (fun b => by simp)

/-! ## The forward direction and the converse -/

theorem forward (b : ℕ → Bool) (x : ℕ) (hx : IsItinerary b x) :
    (∃ v : ℕ → ℤ,
      (∀ n, 0 < v n ∧ ((collatzT^[7 * (n + 1)] x : ℕ) : ℤ) = 36 * v n - 5 ∧
        128 * v (n + 1) = 243 * v n - carry (carryWord b n) ∧
        v n % 128 = (if carryWord b n then 19 else 88)) ∧
      (∃ θ : ℝ, 0 < θ ∧ ∀ n, (v n : ℝ) = θ * rho ^ n + carryTail b n ∧
        carryTail b n ∈ Set.Icc (8 / 115 : ℝ) (9 / 115)) ∧
      (∀ n, 0 < v n - 1 ∧
        v (n + 1) - 1 = ⌈((243 * (v n - 1) : ℤ) : ℚ) / 128⌉ ∧
        128 * (v (n + 1) - 1) - 243 * (v n - 1) ∈ ({106, 107} : Set ℤ))) ∧
    ComplexityBound (carryWord b) ∧ ComplexityBound b ∧
    ¬ EventuallyPeriodic (carryWord b) ∧ ¬ EventuallyPeriodic b ∧
    (∀ s : ℕ, carryWord b ≠ (fun n => thueMorse (n + s)) ∧
      carryWord b ≠ (fun n => !thueMorse (n + s))) := by
  have hI := hx.2
  have hGE : GE (vOf x) (carryWord b) := fun n =>
    ⟨vOf_pos hI n, (vOf_rec hI n).1⟩
  refine ⟨⟨vOf x, fun n => ⟨vOf_pos hI n, vOf_eq hI n, (vOf_rec hI n).1, (vOf_rec hI n).2⟩, ?_,
    hGE.ceil⟩, hGE.complexityBound,
    hGE.complexityBound.of_le (factorComplexity_carryWord_le b), hGE.not_eventuallyPeriodic,
    fun h => hGE.not_eventuallyPeriodic h.carryWord, fun s => hGE.not_thueMorse s⟩
  obtain ⟨θ, hθ, hv⟩ := hGE.theta
  exact ⟨θ, hθ, fun n => ⟨hv n, Sx_bounds (carryWord b) n⟩⟩

theorem converse (w : ℕ → ℤ)
    (hw : ∀ n, 0 < w n ∧ w (n + 1) = ⌈((243 * w n : ℤ) : ℚ) / 128⌉ ∧
      128 * w (n + 1) - 243 * w n ∈ ({106, 107} : Set ℤ)) :
    ∃ c : ℕ → Bool, IsItinerary c (36 * (w 0 + 1) - 5).toNat ∧
      ∀ n, ((collatzT^[7 * n] (36 * (w 0 + 1) - 5).toNat : ℕ) : ℤ) =
          36 * (w n + 1) - 5 ∧
        carry (c n) = 115 - (128 * w (n + 1) - 243 * w n) := by
  set x0 := (36 * (w 0 + 1) - 5).toNat with hx0
  have hk : ∀ n, 128 * w (n + 1) - 243 * w n = 106 ∨ 128 * w (n + 1) - 243 * w n = 107 := by
    intro n
    have := (hw n).2.2
    simpa using this
  let c : ℕ → Bool := fun n => decide (128 * w (n + 1) - 243 * w n = 106)
  have hc : ∀ n, carry (c n) = 115 - (128 * w (n + 1) - 243 * w n) := by
    intro n
    rcases hk n with h | h <;> simp [c, carry, h]
  have hP : ∀ n, ((bnd x0 n : ℕ) : ℤ) = 36 * (w n + 1) - 5 := by
    intro n
    induction n with
    | zero =>
      have := (hw 0).1
      have h0 : bnd x0 0 = x0 := rfl
      rw [h0]
      omega
    | succ n ih =>
      have hres : bnd x0 n % 128 = res (c n) := by
        have := hk n
        have := (hw n).1
        cases hcn : c n <;> simp [res] <;> simp [c] at hcn <;> omega
      have hz : ∀ i, collatzT^[i + 1] (bnd x0 n) = collatzT (collatzT^[i] (bnd x0 n)) :=
        fun i => iter_succ _ i
      have hpar := block_bwd (c n) (fun i => collatzT^[i] (bnd x0 n)) hz hres
      have hval := (block_fwd (c n) (fun i => collatzT^[i] (bnd x0 n)) hz hpar).2
      simp only [Function.iterate_zero, id] at hval
      rw [bnd_succ]
      generalize collatzT^[7] (bnd x0 n) = y' at hval ⊢
      have := hk n
      have hcn := hc n
      cases hb : c n <;> simp [off, hb, carry] at hval hcn <;> omega
  refine ⟨c, ⟨?_, ?_⟩, fun n => ⟨hP n, hc n⟩⟩
  · have := (hw 0).1
    omega
  · refine itin_of_block (fun n => ⟨?_, bnd_succ x0 n⟩)
    have := hk n
    have := (hw n).1
    have := hP n
    cases hcn : c n <;> simp [res] <;> simp [c] at hcn <;> omega

theorem claim : statement :=
  ⟨fun b x hx => forward b x hx, converse⟩

end Collatz.L9020
