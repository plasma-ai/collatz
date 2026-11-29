/-
Collatz/G0Cycles/L2626_ExactRowZones/Proof.lean -- proof of claim L2626.

Wiki claim: wiki/theory/g0_cycles/L2626_exact_row_zones (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Size bounds: `H <= 2^(t-1)` from the ceiling (`H_le_pow`), hence
  `M_i >= 12 H^(1 + log2 3)` for every row (`modulus_ge`) and
  `M_{K-1} > 2^{e_{K-1}} (H - 1)` (`modulus_closing`); an integer
  multiple of a modulus inside the strict bound of L2623's overlap lemma
  vanishes (`rowDefect_zero`), which gives the forced rows, the
  sufficient test `u_i <= 4 H^(log2 3)` and the lower bound on the first
  unforced `u_a`.
* Fully forced words: all rows literal give a periodic solution of the
  homogeneous system, which vanishes (`forced_eq_y`); conversely an
  integral cycle is an ordered assignment (`integral_feasible`).
* Literal trajectories: the outgoing congruence of a cylinder element
  unrolls into `t` exact steps (`fwd_traj`, by the front carry
  recursion `outCarry_front`) and the incoming congruence into `t`
  inverse rows (`bwd_traj`, by `Ninc_front`); with the literal forced
  rows they give the forward and backward trajectories.
-/
import Collatz.G0Cycles.L2626_ExactRowZones.Statement
import Collatz.G0Cycles.L2623_OrderedTransportCapacity.Proof
import Mathlib

namespace Collatz.L2626

open Collatz.L2623

/-! Carry and incoming-sum recursions from the other end -/

theorem outCarry_front (e : ℤ → ℕ) (i : ℤ) (f : ℕ) :
    outCarry e i (f + 1) = 3 ^ f + 2 ^ e i * outCarry e (i + 1) f := by
  induction f with
  | zero => simp [outCarry, outSum]
  | succ f ih =>
    have h1 : outSum e i (f + 1) = e i + outSum e (i + 1) f := by
      have := outSum_add e i 1 f
      rw [add_comm 1 f] at this
      rw [this]
      simp [outSum]
    have e1 : outCarry e i (f + 1 + 1) = 3 * outCarry e i (f + 1) + 2 ^ outSum e i (f + 1) := rfl
    have e2 : outCarry e (i + 1) (f + 1) =
        3 * outCarry e (i + 1) f + 2 ^ outSum e (i + 1) f := rfl
    rw [e1, ih, e2, h1, pow_add]
    ring

theorem inSum_front (e : ℤ → ℕ) (i : ℤ) (h : ℕ) :
    inSum e i (h + 1) = e (i - 1) + inSum e (i - 1) h := by
  induction h with
  | zero => simp [inSum]
  | succ h ih =>
    rw [inSum_succ e i (h + 1), ih, inSum_succ e (i - 1) h]
    have : i - 1 - ((h + 1 : ℕ) : ℤ) = i - 1 - 1 - (h : ℤ) := by push_cast; ring
    rw [this]
    omega

theorem Ninc_front (e : ℤ → ℕ) (i : ℤ) (h : ℕ) :
    Ninc e i (h + 1) = 2 ^ inSum e (i - 1) h + 3 * Ninc e (i - 1) h := by
  induction h with
  | zero => simp [Ninc, inSum]
  | succ h ih =>
    have e1 : Ninc e i (h + 1 + 1) = 2 ^ e (i - 1 - ((h + 1 : ℕ) : ℤ)) * Ninc e i (h + 1) + 3 ^ (h + 1) := rfl
    have e2 : Ninc e (i - 1) (h + 1) = 2 ^ e (i - 1 - 1 - (h : ℤ)) * Ninc e (i - 1) h + 3 ^ h := rfl
    rw [e1, ih, e2, inSum_succ e (i - 1) h]
    have : i - 1 - ((h + 1 : ℕ) : ℤ) = i - 1 - 1 - (h : ℤ) := by push_cast; ring
    rw [this, pow_add]
    ring

/-! Literal trajectories from the cylinder congruences -/

theorem class_out {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h : ℕ) (i p : ℤ) (hp : InClass e f h i p) :
    (2 : ℤ) ^ (outSum e i f + 1) ∣ 3 ^ f * p - (2 ^ outSum e i f - outCarry e i f) := by
  have := (isResidue_iff hw hy f h i p).2 ((inClass_iff hw hy f h i p).1 hp)
  exact (res1_iff e f i p).1 this.1

theorem class_in {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h : ℕ) (i p : ℤ) (hp : InClass e f h i p) :
    (3 : ℤ) ^ h ∣ 2 ^ inSum e i h * p - Ninc e i h := by
  have := (isResidue_iff hw hy f h i p).2 ((inClass_iff hw hy f h i p).1 hp)
  exact (res2_iff e h i p).1 this.2

theorem fwd_traj {e : ℤ → ℕ} (hpos : ∀ i, 1 ≤ e i) (f : ℕ) :
    ∀ (i p : ℤ), (2 : ℤ) ^ (outSum e i f + 1) ∣
        3 ^ f * p - (2 ^ outSum e i f - outCarry e i f) →
      ∃ x : ℕ → ℤ, x 0 = p ∧ (∀ j ≤ f, Odd (x j)) ∧
        ∀ j < f, 2 ^ e (i + j) * x (j + 1) = 3 * x j + 1 := by
  induction f with
  | zero =>
    intro i p hd
    refine ⟨fun _ => p, rfl, ?_, fun j hj => absurd hj (by omega)⟩
    intro j hj
    show Odd p
    simp only [outSum, outCarry, Finset.range_zero, Finset.sum_empty] at hd
    obtain ⟨k, hk⟩ := hd
    exact Int.odd_iff.2 (by simp at hk; omega)
  | succ f ih =>
    intro i p hd
    have h1 : outSum e i (f + 1) = e i + outSum e (i + 1) f := by
      have := outSum_add e i 1 f
      rw [add_comm 1 f] at this
      rw [this]
      simp [outSum]
    have hc := outCarry_front e i f
    have hid : (3 : ℤ) ^ (f + 1) * p - (2 ^ outSum e i (f + 1) - outCarry e i (f + 1)) =
        3 ^ f * (3 * p + 1) + 2 ^ e i * (outCarry e (i + 1) f - 2 ^ outSum e (i + 1) f) := by
      rw [h1, hc]
      push_cast
      ring
    have hdvd1 : (2 : ℤ) ^ e i ∣ 3 ^ f * (3 * p + 1) := by
      have h2 : (2 : ℤ) ^ e i ∣ (2 : ℤ) ^ (outSum e i (f + 1) + 1) :=
        pow_dvd_pow 2 (by omega)
      have := dvd_trans h2 hd
      rw [hid] at this
      have h3 := dvd_sub this (dvd_mul_right ((2 : ℤ) ^ e i)
        (outCarry e (i + 1) f - 2 ^ outSum e (i + 1) f))
      simpa using h3
    have hcop : IsCoprime ((2 : ℤ) ^ e i) (3 ^ f) :=
      (isCoprime_three_pow_two_pow f (e i)).symm
    obtain ⟨p', hp'⟩ := hcop.dvd_of_dvd_mul_left hdvd1
    have hd2 : (2 : ℤ) ^ (outSum e (i + 1) f + 1) ∣
        3 ^ f * p' - (2 ^ outSum e (i + 1) f - outCarry e (i + 1) f) := by
      have h4 : (2 : ℤ) ^ (outSum e i (f + 1) + 1) =
          2 ^ e i * 2 ^ (outSum e (i + 1) f + 1) := by
        rw [h1, ← pow_add]; congr 1
      rw [h4, hid, hp'] at hd
      have h5 : (3 : ℤ) ^ f * (2 ^ e i * p') + 2 ^ e i * (outCarry e (i + 1) f - 2 ^ outSum e (i + 1) f) =
          2 ^ e i * (3 ^ f * p' - (2 ^ outSum e (i + 1) f - outCarry e (i + 1) f)) := by ring
      rw [h5] at hd
      exact (mul_dvd_mul_iff_left (by positivity)).1 hd
    obtain ⟨x', hx0, hxo, hxr⟩ := ih (i + 1) p' hd2
    have hodd : Odd p := by
      have h6 : (2 : ℤ) ∣ 2 ^ e i := dvd_pow_self 2 (by have := hpos i; omega)
      have h7 : (2 : ℤ) ∣ 3 * p + 1 := by rw [hp']; exact dvd_mul_of_dvd_left h6 _
      obtain ⟨k, hk⟩ := h7
      exact Int.odd_iff.2 (by omega)
    refine ⟨fun j => match j with | 0 => p | j + 1 => x' j, rfl, ?_, ?_⟩
    · intro j hj
      match j, hj with
      | 0, _ => exact hodd
      | j + 1, hj => exact hxo j (by omega)
    · intro j hj
      match j, hj with
      | 0, _ =>
        simp only [add_zero, Int.natCast_zero]
        rw [hx0, ← hp']
      | j + 1, hj =>
        have := hxr j (by omega)
        have e3 : i + ((j + 1 : ℕ) : ℤ) = i + 1 + (j : ℤ) := by push_cast; ring
        simp only [e3]
        exact this

theorem bwd_traj {e : ℤ → ℕ} (hpos : ∀ i, 1 ≤ e i) (h : ℕ) :
    ∀ (i p : ℤ), 0 < p → Odd p → (3 : ℤ) ^ h ∣ 2 ^ inSum e i h * p - Ninc e i h →
      ∃ b : ℕ → ℤ, b 0 = p ∧ (∀ m ≤ h, Odd (b m) ∧ 0 < b m) ∧
        ∀ m < h, 3 * b (m + 1) + 1 = 2 ^ e (i - 1 - m) * b m := by
  induction h with
  | zero =>
    intro i p hp ho _
    exact ⟨fun _ => p, rfl, fun m _ => ⟨ho, hp⟩, fun m hm => absurd hm (by omega)⟩
  | succ h ih =>
    intro i p hp ho hd
    have hI := inSum_front e i h
    have hN := Ninc_front e i h
    have hid : (2 : ℤ) ^ inSum e i (h + 1) * p - Ninc e i (h + 1) =
        2 ^ inSum e (i - 1) h * (2 ^ e (i - 1) * p - 1) - 3 * Ninc e (i - 1) h := by
      rw [hI, hN, pow_add]
      push_cast
      ring
    have hdvd1 : (3 : ℤ) ∣ 2 ^ inSum e (i - 1) h * (2 ^ e (i - 1) * p - 1) := by
      have h2 : (3 : ℤ) ∣ (3 : ℤ) ^ (h + 1) := dvd_pow_self 3 (by omega)
      have := dvd_trans h2 hd
      rw [hid] at this
      have h3 := dvd_add this (dvd_mul_right (3 : ℤ) (Ninc e (i - 1) h))
      simpa using h3
    have hcop : IsCoprime (3 : ℤ) (2 ^ inSum e (i - 1) h) := by
      simpa using isCoprime_three_pow_two_pow 1 (inSum e (i - 1) h)
    obtain ⟨p', hp'⟩ := hcop.dvd_of_dvd_mul_left hdvd1
    have hd2 : (3 : ℤ) ^ h ∣ 2 ^ inSum e (i - 1) h * p' - Ninc e (i - 1) h := by
      rw [hid, hp'] at hd
      have h5 : (2 : ℤ) ^ inSum e (i - 1) h * (3 * p') - 3 * Ninc e (i - 1) h =
          3 * (2 ^ inSum e (i - 1) h * p' - Ninc e (i - 1) h) := by ring
      rw [h5, pow_succ'] at hd
      exact (mul_dvd_mul_iff_left (by norm_num)).1 hd
    have h2e : (2 : ℤ) ≤ 2 ^ e (i - 1) := by
      have := pow_le_pow_right₀ (show (1 : ℤ) ≤ 2 by norm_num) (hpos (i - 1))
      simpa using this
    have hp'pos : 0 < p' := by nlinarith
    have hp'odd : Odd p' := by
      have h6 : (2 : ℤ) ∣ 2 ^ e (i - 1) := dvd_pow_self 2 (by have := hpos (i - 1); omega)
      obtain ⟨k, hk⟩ := dvd_mul_of_dvd_left h6 p
      exact Int.odd_iff.2 (by omega)
    obtain ⟨b', hb0, hbo, hbr⟩ := ih (i - 1) p' hp'pos hp'odd hd2
    refine ⟨fun m => match m with | 0 => p | m + 1 => b' m, rfl, ?_, ?_⟩
    · intro m hm
      match m, hm with
      | 0, _ => exact ⟨ho, hp⟩
      | m + 1, hm => exact hbo m (by omega)
    · intro m hm
      match m, hm with
      | 0, _ =>
        simp only [Int.natCast_zero, sub_zero]
        rw [hb0]
        omega
      | m + 1, hm =>
        have := hbr m (by omega)
        have e3 : i - 1 - ((m + 1 : ℕ) : ℤ) = i - 1 - 1 - (m : ℤ) := by push_cast; ring
        simp only [e3]
        exact this

/-! Size bounds -/

theorem three_pow_eq (n : ℕ) : (3 : ℝ) ^ n = ((2 : ℝ) ^ n) ^ Real.logb 2 3 := by
  rw [← Real.rpow_natCast, ← Real.rpow_natCast (2 : ℝ) n, ← Real.rpow_mul (by norm_num),
    mul_comm, Real.rpow_mul (by norm_num), Real.rpow_logb (by norm_num) (by norm_num)
      (by norm_num)]

theorem rpow_le_three_pow {Hr : ℝ} {n : ℕ} (h0 : 0 < Hr) (h : Hr ≤ 2 ^ n) :
    Hr ^ Real.logb 2 3 ≤ 3 ^ n := by
  rw [three_pow_eq]
  exact Real.rpow_le_rpow h0.le h (Real.logb_nonneg (by norm_num) (by norm_num))

theorem depthT_eq (e : ℤ → ℕ) (K : ℕ) :
    depthT e K = (⌈Real.logb 2 (H e K : ℝ)⌉).toNat + 1 := by
  unfold depthT depthB
  omega

theorem H_le_pow (e : ℤ → ℕ) (K : ℕ) (h0 : (0 : ℚ) < H e K) :
    (H e K : ℝ) ≤ 2 ^ (⌈Real.logb 2 (H e K : ℝ)⌉).toNat := by
  have h1 : Real.logb 2 (H e K : ℝ) ≤ ((⌈Real.logb 2 (H e K : ℝ)⌉.toNat : ℕ) : ℝ) := by
    have h2 := Int.le_ceil (Real.logb 2 (H e K : ℝ))
    have h3 : (⌈Real.logb 2 (H e K : ℝ)⌉ : ℤ) ≤ ((⌈Real.logb 2 (H e K : ℝ)⌉.toNat : ℕ) : ℤ) :=
      Int.self_le_toNat _
    have h4 : ((⌈Real.logb 2 (H e K : ℝ)⌉ : ℤ) : ℝ) ≤ (((⌈Real.logb 2 (H e K : ℝ)⌉.toNat : ℕ) : ℤ) : ℝ) :=
      by exact_mod_cast h3
    have h6 := h2.trans h4
    rwa [Int.cast_natCast] at h6
  have h5 := Real.rpow_le_rpow_of_exponent_le (show (1 : ℝ) ≤ 2 by norm_num) h1
  rw [Real.rpow_logb (by norm_num) (by norm_num) (by exact_mod_cast h0),
    Real.rpow_natCast] at h5
  exact h5

theorem modulus_ge {K : ℕ} {e : ℤ → ℕ} (hpos : ∀ i, 1 ≤ e i) (i : ℤ)
    (h0 : (0 : ℚ) < H e K) :
    12 * (H e K : ℝ) * (H e K : ℝ) ^ Real.logb 2 3 ≤
      ((modulus e (depthT e K) (depthT e K) i : ℕ) : ℝ) := by
  have hH0 : (0 : ℝ) < (H e K : ℝ) := by exact_mod_cast h0
  have hHn := H_le_pow e K h0
  set n := (⌈Real.logb 2 (H e K : ℝ)⌉).toNat with hn
  rw [depthT_eq, ← hn]
  have hF : n + 1 ≤ outSum e i (n + 1) := outSum_pos hpos i (n + 1)
  have h2 : (4 : ℝ) * (H e K : ℝ) ≤ 2 ^ (outSum e i (n + 1) + 1) := by
    calc (4 : ℝ) * (H e K : ℝ) ≤ 4 * 2 ^ n := by linarith
      _ = 2 ^ (n + 2) := by ring
      _ ≤ 2 ^ (outSum e i (n + 1) + 1) :=
        pow_le_pow_right₀ (by norm_num) (by omega)
  have h3 : (3 : ℝ) * (H e K : ℝ) ^ Real.logb 2 3 ≤ 3 ^ (n + 1) := by
    have := rpow_le_three_pow hH0 hHn
    calc (3 : ℝ) * (H e K : ℝ) ^ Real.logb 2 3 ≤ 3 * 3 ^ n := by linarith
      _ = 3 ^ (n + 1) := by ring
  unfold modulus
  push_cast
  calc 12 * (H e K : ℝ) * (H e K : ℝ) ^ Real.logb 2 3
      = (4 * (H e K : ℝ)) * (3 * (H e K : ℝ) ^ Real.logb 2 3) := by ring
    _ ≤ _ := mul_le_mul h2 h3 (by positivity) (by positivity)

theorem modulus_closing {K : ℕ} {e : ℤ → ℕ} (hpos : ∀ i, 1 ≤ e i) (i : ℕ)
    (h0 : (0 : ℚ) < H e K) :
    (2 : ℚ) ^ e i * (H e K - 1) <
      (modulus e (depthT e K) (depthT e K) i : ℚ) := by
  have hHn := H_le_pow e K h0
  have hH0 : (0 : ℝ) < (H e K : ℝ) := by exact_mod_cast h0
  set n := (⌈Real.logb 2 (H e K : ℝ)⌉).toNat with hn
  rw [depthT_eq, ← hn]
  have hF : e i + n ≤ outSum e i (n + 1) := by
    have h1 := outSum_add e i 1 n
    have h2 := outSum_pos hpos ((i : ℤ) + 1) n
    have h3 : outSum e i 1 = e i := by simp [outSum]
    rw [add_comm 1 n] at h1
    have h4 : outSum e (i : ℤ) (n + 1) = outSum e i 1 + outSum e (i + (1 : ℕ)) n := h1
    simp only [Nat.cast_one] at h4
    omega
  have h2 : (2 : ℝ) ^ e i * (2 * (H e K : ℝ)) ≤ 2 ^ (outSum e i (n + 1) + 1) := by
    calc (2 : ℝ) ^ e i * (2 * (H e K : ℝ)) ≤ 2 ^ e i * (2 * 2 ^ n) := by gcongr
      _ = 2 ^ (e i + n + 1) := by ring
      _ ≤ 2 ^ (outSum e i (n + 1) + 1) :=
        pow_le_pow_right₀ (by norm_num) (by omega)
  have h3 : (1 : ℝ) ≤ 3 ^ (n + 1) := one_le_pow₀ (by norm_num)
  have h4 : (2 : ℝ) ^ e i * ((H e K : ℝ) - 1) < ((modulus e (n + 1) (n + 1) i : ℕ) : ℝ) := by
    unfold modulus
    push_cast
    have h5 : (0 : ℝ) < 2 ^ e i := by positivity
    calc (2 : ℝ) ^ e i * ((H e K : ℝ) - 1) < 2 ^ e i * (2 * (H e K : ℝ)) := by
          apply mul_lt_mul_of_pos_left _ h5
          linarith
      _ ≤ 2 ^ (outSum e i (n + 1) + 1) := h2
      _ = 2 ^ (outSum e i (n + 1) + 1) * 1 := by ring
      _ ≤ _ := by gcongr
  exact_mod_cast h4

/-! Forced rows are literal -/

theorem y_zero_gt {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hw : IsWord e K)
    (hY : ∀ i < K, 1 < y i) : 1 < y 0 := by
  simpa using hY 0 (by have := hw.1; omega)

theorem H_pos {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hw : IsWord e K) (hy : UnitCycle e K y)
    (hrec : RecordPhase e K 0) (hY : ∀ i < K, 1 < y i) : (0 : ℚ) < H e K := by
  have := H_gt_one hw hy hrec (y_zero_gt hw hY)
  linarith

theorem rowDefect_zero {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hw : IsWord e K)
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (hY : ∀ i < K, 1 < y i)
    {q : ℕ → ℤ} (hq : Feasible K e y q) {i : ℕ} (hi : i < K) (hf : SizeForced e K i) :
    rowDefect e K q i = 0 := by
  have hdvd := rowDefect_dvd hw hy (depthT e K) (depthT e K) q
    (fun i hi => (hq.1 i hi).2.2.2) i hi
  have hb := rowDefect_bounds hw hy hrec (y_zero_gt hw hY) q
    (fun i hi => ⟨(hq.1 i hi).2.1, (hq.1 i hi).2.2.1⟩) i hi
  have hH0 := H_pos hw hy hrec hY
  refine Int.eq_zero_of_abs_lt_dvd hdvd ?_
  have key : |(rowDefect e K q i : ℚ)| < (modulus e (depthT e K) (depthT e K) i : ℚ) := by
    by_cases h1 : i + 1 < K
    · exact lt_of_lt_of_le (hb.1 h1) (hf h1)
    · have h2 : i + 1 = K := by omega
      exact lt_trans (hb.2 h2) (modulus_closing hw.2.1 i hH0)
  have : |(rowDefect e K q i : ℚ)| = ((|rowDefect e K q i| : ℤ) : ℚ) := by push_cast; rfl
  rw [this] at key
  exact_mod_cast key

theorem forced_of_le {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hw : IsWord e K)
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (hY : ∀ i < K, 1 < y i)
    {i : ℕ} (hu : (u e i : ℝ) ≤ 4 * (H e K : ℝ) ^ Real.logb 2 3) : SizeForced e K i := by
  intro _
  have hH1 := H_gt_one hw hy hrec (y_zero_gt hw hY)
  have hH1' : (1 : ℝ) < (H e K : ℝ) := by exact_mod_cast hH1
  have hM := modulus_ge (K := K) hw.2.1 i (H_pos hw hy hrec hY)
  have hc : (0 : ℝ) < (H e K : ℝ) ^ Real.logb 2 3 := Real.rpow_pos_of_pos (by linarith) _
  have h1 : (3 : ℝ) * (u e i : ℝ) * ((H e K : ℝ) - 1) ≤
      ((modulus e (depthT e K) (depthT e K) i : ℕ) : ℝ) := by
    calc (3 : ℝ) * (u e i : ℝ) * ((H e K : ℝ) - 1)
        ≤ 3 * (4 * (H e K : ℝ) ^ Real.logb 2 3) * ((H e K : ℝ) - 1) := by
          gcongr
      _ ≤ 12 * (H e K : ℝ) * (H e K : ℝ) ^ Real.logb 2 3 := by nlinarith
      _ ≤ _ := hM
  exact_mod_cast h1

theorem u_gt_of_unforced {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hw : IsWord e K)
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (hY : ∀ i < K, 1 < y i)
    {a : ℕ} (hf : ¬ SizeForced e K a) :
    4 * (H e K : ℝ) ^ Real.logb 2 3 < (u e a : ℝ) := by
  have hH1 := H_gt_one hw hy hrec (y_zero_gt hw hY)
  have hH1' : (1 : ℝ) < (H e K : ℝ) := by exact_mod_cast hH1
  have hM := modulus_ge (K := K) hw.2.1 a (H_pos hw hy hrec hY)
  have hc : (0 : ℝ) < (H e K : ℝ) ^ Real.logb 2 3 := Real.rpow_pos_of_pos (by linarith) _
  have h1 : ((modulus e (depthT e K) (depthT e K) a : ℕ) : ℝ) <
      3 * (u e a : ℝ) * ((H e K : ℝ) - 1) := by
    have : (modulus e (depthT e K) (depthT e K) a : ℚ) < 3 * u e a * (H e K - 1) := by
      by_contra hcon
      exact hf (fun _ => not_lt.1 hcon)
    exact_mod_cast this
  by_contra hcon
  have hcon' : (u e a : ℝ) ≤ 4 * (H e K : ℝ) ^ Real.logb 2 3 := not_lt.1 hcon
  have : 3 * (u e a : ℝ) * ((H e K : ℝ) - 1) ≤
      3 * (4 * (H e K : ℝ) ^ Real.logb 2 3) * ((H e K : ℝ) - 1) := by
    gcongr
  nlinarith

/-! Fully forced words -/

theorem rowDefect_eq {K : ℕ} {e : ℤ → ℕ} {q : ℕ → ℤ} {i : ℕ}
    (h : rowDefect e K q i = 0) :
    (2 : ℤ) ^ e i * q ((i + 1) % K) = 3 * q i + 1 := by
  unfold rowDefect at h
  linarith

theorem forced_eq_y {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hw : IsWord e K)
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (hY : ∀ i < K, 1 < y i)
    (hall : ∀ i < K, SizeForced e K i) {q : ℕ → ℤ} (hq : Feasible K e y q) :
    ∀ i < K, (q i : ℚ) = y i := by
  have hlit : ∀ i < K, (2 : ℚ) ^ e i * (q ((i + 1) % K) : ℚ) = 3 * q i + 1 := by
    intro i hi
    have := rowDefect_eq (rowDefect_zero hw hy hrec hY hq hi (hall i hi))
    exact_mod_cast this
  have hK : 0 < K := by have := hw.1; omega
  have hδ : ∀ i < K, (q i : ℚ) - y i = u e i * ((q 0 : ℚ) - y 0) := by
    intro i
    induction i with
    | zero => intro _; simp [u_zero]
    | succ i ih =>
      intro hi
      have h1 := hlit i (by omega)
      rw [Nat.mod_eq_of_lt hi] at h1
      have h2 := hy.2 (i : ℤ)
      have h3 := ih (by omega)
      have h4 := u_succ e i
      have h5 : (2 : ℚ) ^ e i * (((q (i + 1) : ℚ) - y ((i : ℤ) + 1)) -
          u e (i + 1) * ((q 0 : ℚ) - y 0)) = 0 := by
        linear_combination h1 - h2 + 3 * h3 - ((q 0 : ℚ) - y 0) * h4
      rcases mul_eq_zero.1 h5 with h6 | h6
      · exact absurd h6 (by positivity)
      · push_cast
        linarith
  have h0 : (q 0 : ℚ) = y 0 := by
    have h1 := hlit (K - 1) (by omega)
    rw [show K - 1 + 1 = K by omega, Nat.mod_self] at h1
    have h2 := hy.2 ((K - 1 : ℕ) : ℤ)
    have h3 := hy.1 0
    have h4 : (((K - 1 : ℕ) : ℤ) + 1) = 0 + K := by omega
    rw [h4, h3] at h2
    have h5 := hδ (K - 1) (by omega)
    have h6 := u_succ e (K - 1)
    rw [show K - 1 + 1 = K by omega] at h6
    have h7 : u e K = rho e K := rfl
    rw [h7] at h6
    have hρ := rho_lt_one hw
    have h8 : (2 : ℚ) ^ e ((K - 1 : ℕ) : ℤ) * ((1 - rho e K) * ((q 0 : ℚ) - y 0)) = 0 := by
      linear_combination h1 - h2 + 3 * h5 - ((q 0 : ℚ) - y 0) * h6
    rcases mul_eq_zero.1 h8 with h9 | h9
    · exact absurd h9 (by positivity)
    · rcases mul_eq_zero.1 h9 with h10 | h10
      · linarith
      · linarith
  intro i hi
  have := hδ i hi
  rw [h0] at this
  linarith

theorem integral_feasible {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hw : IsWord e K)
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (hY : ∀ i < K, 1 < y i)
    (hint : ∀ i < K, ∃ n : ℤ, y i = n) : ∃ q : ℕ → ℤ, Feasible K e y q := by
  have hfl : ∀ i < K, ((⌊y i⌋ : ℤ) : ℚ) = y i := by
    intro i hi
    obtain ⟨n, hn⟩ := hint i hi
    rw [hn, Int.floor_intCast]
  have hy0 := y_zero_gt hw hY
  have hH := y_zero_lt_H hw hy hrec
  refine ⟨fun i => ⌊y i⌋, ?_, ?_⟩
  · intro i hi
    have h1 := hfl i hi
    have hyi := y_eq_u hy i
    have hu := u_pos e i
    refine ⟨?_, ?_, ?_, ?_⟩
    · have : (1 : ℚ) < ((⌊y i⌋ : ℤ) : ℚ) := by rw [h1]; exact hY i hi
      have : (1 : ℤ) < ⌊y i⌋ := by exact_mod_cast this
      exact this.le
    · unfold lower
      rw [h1, hyi]
      nlinarith
    · unfold upper
      rw [h1, hyi]
      nlinarith
    · rw [inClass_iff hw hy]
      have h2 := y_mul_D hw hy i
      rw [← h1] at h2
      have : ⌊y i⌋ * Dz e K = Nz e K i := by exact_mod_cast h2
      rw [this, sub_self]
      exact dvd_zero _
  · intro i hi k hk hik
    have := hfl i hi
    have := hfl k hk
    have : ((⌊y i⌋ : ℤ) : ℚ) < ((⌊y k⌋ : ℤ) : ℚ) := by simp only [*]
    exact_mod_cast this

/-! The forward trajectory from the first unforced row -/

theorem forward_part {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hw : IsWord e K)
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (hY : ∀ i < K, 1 < y i)
    {a : ℕ} (ha : a + 1 < K) (hbef : ∀ i < a, SizeForced e K i)
    {q : ℕ → ℤ} (hq : Feasible K e y q) :
    ∃ x : ℕ → ℤ, x 0 = q 0 ∧ FwdTraj e (a + depthT e K) x := by
  have hodd : ∀ i < K, Odd (q i) := fun i hi =>
    inClass_odd hw hy _ _ _ _ (hq.1 i hi).2.2.2
  have hrow : ∀ i < a, 2 ^ e (i : ℤ) * q (i + 1) = 3 * q i + 1 := by
    intro i hi
    have := rowDefect_eq (rowDefect_zero hw hy hrec hY hq (by omega : i < K) (hbef i hi))
    rwa [Nat.mod_eq_of_lt (by omega : i + 1 < K)] at this
  obtain ⟨z, hz0, hzo, hzr⟩ := fwd_traj hw.2.1 (depthT e K) (a : ℤ) (q a)
    (class_out hw hy (depthT e K) (depthT e K) a (q a) (hq.1 a (by omega)).2.2.2)
  have hx : ∀ j, a ≤ j → (if j ≤ a then q j else z (j - a)) = z (j - a) := by
    intro j hj
    by_cases h : j ≤ a
    · have : j = a := by omega
      subst this
      simp [hz0]
    · simp [h]
  refine ⟨fun j => if j ≤ a then q j else z (j - a), by simp, ?_, ?_⟩
  · intro j hj
    by_cases h : j ≤ a
    · simpa [h] using hodd j (by omega)
    · simpa [h] using hzo (j - a) (by omega)
  · intro j hj
    by_cases h : j < a
    · simp only [show j ≤ a by omega, show j + 1 ≤ a by omega, ↓reduceIte]
      exact hrow j h
    · have h1 := hzr (j - a) (by omega)
      have h2 : (a : ℤ) + ((j - a : ℕ) : ℤ) = j := by omega
      rw [h2] at h1
      have h3 : (if j + 1 ≤ a then q (j + 1) else z (j + 1 - a)) = z (j - a + 1) := by
        simp only [show ¬ (j + 1 ≤ a) by omega, ↓reduceIte, show j + 1 - a = j - a + 1 by omega]
      simp only [h3, hx j (by omega)]
      exact h1

/-! The backward trajectory from a forced closing suffix -/

theorem backward_part {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hw : IsWord e K)
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (hY : ∀ i < K, 1 < y i)
    {c : ℕ} (hc : c < K) (hsuf : ∀ i, c ≤ i → i < K → SizeForced e K i)
    {q : ℕ → ℤ} (hq : Feasible K e y q) :
    ∃ b : ℕ → ℤ, b 0 = q 0 ∧ BwdTraj e K (K - c + depthT e K) b := by
  have hK : 0 < K := by omega
  have hodd : ∀ i < K, Odd (q i) := fun i hi =>
    inClass_odd hw hy _ _ _ _ (hq.1 i hi).2.2.2
  have hposq : ∀ i < K, 0 < q i := fun i hi => (hq.1 i hi).1
  have hrow : ∀ i, c ≤ i → i < K →
      2 ^ e (i : ℤ) * q ((i + 1) % K) = 3 * q i + 1 := fun i h1 h2 =>
    rowDefect_eq (rowDefect_zero hw hy hrec hY hq h2 (hsuf i h1 h2))
  obtain ⟨z, hz0, hzp, hzr⟩ := bwd_traj hw.2.1 (depthT e K) (c : ℤ) (q c)
    (hposq c hc) (hodd c hc)
    (class_in hw hy (depthT e K) (depthT e K) c (q c) (hq.1 c hc).2.2.2)
  have hb : ∀ m, K - c ≤ m →
      (if m ≤ K - c then q ((K - m) % K) else z (m - (K - c))) = z (m - (K - c)) := by
    intro m hm
    by_cases h : m ≤ K - c
    · have : m = K - c := by omega
      subst this
      simp only [le_refl, ↓reduceIte, Nat.sub_self, hz0, show K - (K - c) = c by omega,
        Nat.mod_eq_of_lt hc]
    · simp only [h, ↓reduceIte]
  refine ⟨fun m => if m ≤ K - c then q ((K - m) % K) else z (m - (K - c)), ?_, ?_, ?_⟩
  · simp [Nat.mod_self]
  · intro m hm
    by_cases h : m ≤ K - c
    · simp only [h, ↓reduceIte]
      exact ⟨hodd _ (Nat.mod_lt _ hK), hposq _ (Nat.mod_lt _ hK)⟩
    · simp only [h, ↓reduceIte]
      exact hzp (m - (K - c)) (by omega)
  · intro m hm
    by_cases h : m < K - c
    · simp only [show m ≤ K - c by omega, show m + 1 ≤ K - c by omega, ↓reduceIte]
      have h1 := hrow (K - 1 - m) (by omega) (by omega)
      rw [show K - 1 - m + 1 = K - m by omega] at h1
      rw [show K - (m + 1) = K - 1 - m by omega, Nat.mod_eq_of_lt (by omega : K - 1 - m < K)]
      have h2 : ((K - 1 - m : ℕ) : ℤ) = (K : ℤ) - 1 - m := by omega
      rw [h2] at h1
      linarith
    · have h1 := hzr (m - (K - c)) (by omega)
      have h2 : (c : ℤ) - 1 - ((m - (K - c) : ℕ) : ℤ) = (K : ℤ) - 1 - m := by omega
      rw [h2] at h1
      have h3 : (if m + 1 ≤ K - c then q ((K - (m + 1)) % K)
          else z (m + 1 - (K - c))) = z (m - (K - c) + 1) := by
        simp only [show ¬ (m + 1 ≤ K - c) by omega, ↓reduceIte,
          show m + 1 - (K - c) = m - (K - c) + 1 by omega]
      simp only [h3, hb m (by omega)]
      exact h1

/-! The claim -/

theorem claim : statement := by
  intro K e y hw _ hy hY _ hrec
  have hH0 := H_pos hw hy hrec hY
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro q hq i hi hf
    exact rowDefect_zero hw hy hrec hY hq hi hf
  · intro i _ hu
    exact forced_of_le hw hy hrec hY hu
  · intro hall
    refine ⟨⟨?_, integral_feasible hw hy hrec hY⟩, ?_⟩
    · rintro ⟨q, hq⟩ i hi
      exact ⟨q i, (forced_eq_y hw hy hrec hY hall hq i hi).symm⟩
    · intro q hq
      exact forced_eq_y hw hy hrec hY hall hq
  · intro a ha hunf hbef q hq
    have hK : 0 < K := by omega
    have hH1 := H_gt_one hw hy hrec (y_zero_gt hw hY)
    have hq0 := hq.1 0 hK
    have hlt : (q 0 : ℚ) < H e K := by
      have := hq0.2.2.1
      unfold upper at this
      rwa [u_zero, beta_zero, one_mul, add_zero] at this
    refine ⟨⟨hq0.1, inClass_odd hw hy _ _ _ _ hq0.2.2.2, hlt⟩,
      forward_part hw hy hrec hY ha hbef hq, u_gt_of_unforced hw hy hrec hY hunf, ?_⟩
    have hlt' : ((q 0 : ℤ) : ℝ) < (H e K : ℝ) := by exact_mod_cast hlt
    have hq1 : (0 : ℝ) ≤ ((q 0 : ℤ) : ℝ) := by exact_mod_cast (by omega : (0 : ℤ) ≤ q 0)
    have := Real.rpow_lt_rpow hq1 hlt' (Real.logb_pos (by norm_num) (by norm_num) : 0 < Real.logb 2 3)
    linarith
  · intro c hc hsuf q hq
    exact backward_part hw hy hrec hY hc hsuf hq

end Collatz.L2626
