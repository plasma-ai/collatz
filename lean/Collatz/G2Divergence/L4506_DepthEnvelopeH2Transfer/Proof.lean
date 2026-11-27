/-
Collatz/G2Divergence/L4506_DepthEnvelopeH2Transfer/Proof.lean -- proof of
claim L4506.

Wiki claim: wiki/theory/g2_divergence/L4506_depth_envelope_h2_transfer (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Growth: `2 (T(n) + 1) ≤ 3 (n + 1)` (`two_mul_succ_le`) iterates to
  `2^s (x_{k+s} + 1) ≤ 3^s (x_k + 1)` (`orbit_growth`); with
  `2^{d_j} ≤ x_j + 1` and `27 < 32` every score `3 d_{k+s} - 2 s` is
  below `3 (x_k + 1)` (`score_lt`), so the integer score set is bounded
  above and its `sSup` is an attained maximum (`isGreatest_envelope`).
* Envelope recursion: splitting off `s = 0` gives
  `D_k = max(3 d_k, D_{k+1} - 2)` (`envelope_eq`); `k` is pd iff
  `D_k ≤ 3 d_k` (`isPd_iff`); at a non-pd time `D_{k+1} = D_k + 2`
  (`envelope_succ_of_not_isPd`); at positive depth the depth drops by
  one (`depth_succ`); a maximizing time is pd (`isPd_of_score_eq`).
* Equivalence: H2 gives `D_k = 3 d_k ≤ 3 B` at its shallow pd times
  (`frequently_envelope_le_of_isH2`); if H2 fails, from a pd time after
  which every pd depth exceeds the bound the envelope stays above it
  (`isH2_of_frequently_envelope_le`). The frequent bound is translated
  to the `EReal` liminf (`isH2_iff_liminf`).
* Transfer: eventual depth domination by `C` gives envelope domination
  by `3 C` (`envelope_le_of_depth_le`), so a frequent envelope bound
  passes from `x` to `y`.
-/
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Statement

namespace Collatz.L4506

open Filter

/-! Growth of the shortcut orbit -/

theorem orbit_succ (x₀ k : ℕ) : collatzT^[k + 1] x₀ = collatzT (collatzT^[k] x₀) :=
  Function.iterate_succ_apply' _ _ _

theorem two_mul_succ_le (n : ℕ) : 2 * (collatzT n + 1) ≤ 3 * (n + 1) := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · rw [collatzT_of_even h]; omega
  · rw [collatzT_of_odd h]; omega

theorem orbit_growth (x₀ k s : ℕ) :
    2 ^ s * (collatzT^[k + s] x₀ + 1) ≤ 3 ^ s * (collatzT^[k] x₀ + 1) := by
  induction s with
  | zero => simp
  | succ s ih =>
    rw [← Nat.add_assoc, orbit_succ, pow_succ, pow_succ]
    have h := two_mul_succ_le (collatzT^[k + s] x₀)
    calc 2 ^ s * 2 * (collatzT (collatzT^[k + s] x₀) + 1)
        = 2 ^ s * (2 * (collatzT (collatzT^[k + s] x₀) + 1)) := by ring
      _ ≤ 2 ^ s * (3 * (collatzT^[k + s] x₀ + 1)) := Nat.mul_le_mul_left _ h
      _ = 3 * (2 ^ s * (collatzT^[k + s] x₀ + 1)) := by ring
      _ ≤ 3 * (3 ^ s * (collatzT^[k] x₀ + 1)) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ s * 3 * (collatzT^[k] x₀ + 1) := by ring

theorem two_pow_depth_le (x₀ k : ℕ) : 2 ^ depth x₀ k ≤ collatzT^[k] x₀ + 1 :=
  Nat.le_of_dvd (Nat.succ_pos _) pow_padicValNat_dvd

/-- Every score is below `3 (x_k + 1)`: `2^{d+s} ≤ 3^s m` cubed, with
`27 < 32` and `m^3 < 8^m`. -/
theorem score_lt (x₀ k s : ℕ) :
    score x₀ k s < 3 * ((collatzT^[k] x₀ + 1 : ℕ) : ℤ) := by
  set m := collatzT^[k] x₀ + 1 with hm
  set d := depth x₀ (k + s) with hd
  have h1 : 2 ^ (d + s) ≤ 3 ^ s * m := by
    rw [pow_add]
    calc 2 ^ d * 2 ^ s ≤ (collatzT^[k + s] x₀ + 1) * 2 ^ s :=
          Nat.mul_le_mul_right _ (two_pow_depth_le _ _)
      _ = 2 ^ s * (collatzT^[k + s] x₀ + 1) := mul_comm _ _
      _ ≤ 3 ^ s * m := orbit_growth _ _ _
  have h2 : 2 ^ (3 * d + 3 * s) ≤ 2 ^ (5 * s) * m ^ 3 := by
    calc 2 ^ (3 * d + 3 * s) = (2 ^ (d + s)) ^ 3 := by rw [← pow_mul]; ring_nf
      _ ≤ (3 ^ s * m) ^ 3 := Nat.pow_le_pow_left h1 3
      _ = 27 ^ s * m ^ 3 := by
          rw [mul_pow, ← pow_mul, mul_comm s 3, pow_mul]; norm_num
      _ ≤ 32 ^ s * m ^ 3 := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) s)
      _ = 2 ^ (5 * s) * m ^ 3 := by rw [pow_mul]; norm_num
  have h3 : m ^ 3 < 2 ^ (3 * m) := by
    rw [mul_comm 3 m, pow_mul]
    exact Nat.pow_lt_pow_left Nat.lt_two_pow_self (by norm_num)
  by_contra hcon
  have hle : 5 * s + 3 * m ≤ 3 * d + 3 * s := by
    simp only [score, not_lt] at hcon
    rw [← hd] at hcon
    omega
  have h4 : 2 ^ (5 * s + 3 * m) ≤ 2 ^ (3 * d + 3 * s) :=
    Nat.pow_le_pow_right (by norm_num) hle
  rw [pow_add] at h4
  have h5 : 2 ^ (5 * s) * m ^ 3 < 2 ^ (5 * s) * 2 ^ (3 * m) :=
    Nat.mul_lt_mul_of_pos_left h3 (by positivity)
  omega

theorem bddAbove_score (x₀ k : ℕ) : BddAbove (Set.range (score x₀ k)) :=
  ⟨_, by rintro _ ⟨s, rfl⟩; exact (score_lt x₀ k s).le⟩

theorem isGreatest_envelope (x₀ k : ℕ) :
    IsGreatest (Set.range (score x₀ k)) (envelope x₀ k) :=
  ⟨Int.csSup_mem (Set.range_nonempty _) (bddAbove_score x₀ k),
    fun _ h => le_csSup (bddAbove_score x₀ k) h⟩

theorem score_le_envelope (x₀ k s : ℕ) : score x₀ k s ≤ envelope x₀ k :=
  (isGreatest_envelope x₀ k).2 ⟨s, rfl⟩

theorem exists_score_eq (x₀ k : ℕ) : ∃ s, score x₀ k s = envelope x₀ k :=
  (isGreatest_envelope x₀ k).1

/-! The envelope recursion -/

theorem score_add (x₀ k s t : ℕ) : score x₀ k (s + t) = score x₀ (k + s) t - 2 * s := by
  simp only [score, Nat.add_assoc]
  push_cast
  ring

theorem three_depth_le_envelope (x₀ k : ℕ) : 3 * (depth x₀ k : ℤ) ≤ envelope x₀ k := by
  simpa [score] using score_le_envelope x₀ k 0

theorem envelope_eq (x₀ k : ℕ) :
    envelope x₀ k = max (3 * (depth x₀ k : ℤ)) (envelope x₀ (k + 1) - 2) := by
  apply le_antisymm
  · obtain ⟨s, hs⟩ := exists_score_eq x₀ k
    rw [← hs]
    cases s with
    | zero => exact le_max_of_le_left (by simp [score])
    | succ s =>
      rw [Nat.add_comm s 1, score_add, Nat.cast_one]
      exact le_max_of_le_right (by linarith [score_le_envelope x₀ (k + 1) s])
  · apply max_le (three_depth_le_envelope x₀ k)
    obtain ⟨s, hs⟩ := exists_score_eq x₀ (k + 1)
    have h := score_le_envelope x₀ k (1 + s)
    rw [score_add, hs, Nat.cast_one] at h
    linarith

theorem isPd_iff (x₀ k : ℕ) : IsPd x₀ k ↔ envelope x₀ k ≤ 3 * (depth x₀ k : ℤ) := by
  refine ⟨fun h => ?_, fun h s => (score_le_envelope x₀ k s).trans h⟩
  obtain ⟨s, hs⟩ := exists_score_eq x₀ k
  rw [← hs]
  exact h s

theorem envelope_succ_of_not_isPd {x₀ k : ℕ} (h : ¬ IsPd x₀ k) :
    envelope x₀ (k + 1) = envelope x₀ k + 2 := by
  rw [isPd_iff, not_le] at h
  have he := envelope_eq x₀ k
  rcases le_total (3 * (depth x₀ k : ℤ)) (envelope x₀ (k + 1) - 2) with h' | h'
  · rw [max_eq_right h'] at he
    linarith
  · rw [max_eq_left h'] at he
    linarith

/-- A maximizing time `k + s` is itself pd. -/
theorem isPd_of_score_eq {x₀ k s : ℕ} (hs : score x₀ k s = envelope x₀ k) :
    IsPd x₀ (k + s) := by
  intro t
  have h := score_le_envelope x₀ k (s + t)
  have h0 := score_add x₀ k s 0
  rw [score_add, ← hs] at h
  simp only [score, Nat.add_zero, Nat.cast_zero, mul_zero, sub_zero] at h0 h ⊢
  linarith

/-- At positive depth `x_k` is odd and `x_{k+1} + 1 = 3 (x_k + 1) / 2`, so
the depth drops by one. -/
theorem depth_succ {x₀ k : ℕ} (hd : 1 ≤ depth x₀ k) : depth x₀ (k + 1) + 1 = depth x₀ k := by
  have h2 : 2 ∣ collatzT^[k] x₀ + 1 := dvd_of_one_le_padicValNat hd
  obtain ⟨m, hm⟩ := h2
  have hm0 : m ≠ 0 := by omega
  have hodd : collatzT^[k] x₀ % 2 = 1 := by omega
  have hT : collatzT^[k + 1] x₀ + 1 = 3 * m := by
    rw [orbit_succ, collatzT_of_odd hodd]
    omega
  simp only [depth]
  rw [hT, hm, padicValNat.mul (by norm_num) hm0, padicValNat.mul (by norm_num) hm0,
    padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 2 ∣ 3), padicValNat.self (by norm_num)]
  omega

/-! The equivalence -/

theorem frequently_envelope_le_of_isH2 {x₀ : ℕ} (h : IsH2 x₀) :
    ∃ B : ℤ, ∀ N : ℕ, ∃ k : ℕ, N ≤ k ∧ envelope x₀ k ≤ B := by
  obtain ⟨B, hB⟩ := h
  refine ⟨3 * B, fun N => ?_⟩
  obtain ⟨k, hk, hpd, hdk⟩ := hB N
  refine ⟨k, hk, ((isPd_iff x₀ k).1 hpd).trans ?_⟩
  have : (depth x₀ k : ℤ) ≤ B := by exact_mod_cast hdk
  linarith

theorem isH2_of_frequently_envelope_le {x₀ : ℕ}
    (h : ∃ B : ℤ, ∀ N : ℕ, ∃ k : ℕ, N ≤ k ∧ envelope x₀ k ≤ B) : IsH2 x₀ := by
  obtain ⟨M, hM⟩ := h
  by_contra hH
  simp only [IsH2, not_exists, not_forall, not_and, not_le] at hH
  obtain ⟨N₀, hN₀⟩ := hH (M.toNat + 1)
  obtain ⟨s₀, hs₀⟩ := exists_score_eq x₀ N₀
  have hpd₀ := isPd_of_score_eq hs₀
  have hinv : ∀ j : ℕ, M < envelope x₀ (N₀ + s₀ + j) := by
    intro j
    induction j with
    | zero =>
      have h1 := hN₀ (N₀ + s₀) (by omega) hpd₀
      have h2 := three_depth_le_envelope x₀ (N₀ + s₀)
      simp only [Nat.add_zero]
      omega
    | succ j ih =>
      rw [← Nat.add_assoc]
      by_cases hpd : IsPd x₀ (N₀ + s₀ + j)
      · have h1 := hN₀ (N₀ + s₀ + j) (by omega) hpd
        have h2 := depth_succ (x₀ := x₀) (k := N₀ + s₀ + j) (by omega)
        have h3 := three_depth_le_envelope x₀ (N₀ + s₀ + j + 1)
        omega
      · rw [envelope_succ_of_not_isPd hpd]
        omega
  obtain ⟨k, hk, hkM⟩ := hM (N₀ + s₀)
  have := hinv (k - (N₀ + s₀))
  rw [Nat.add_sub_cancel' hk] at this
  omega

theorem isH2_iff_frequently (x₀ : ℕ) :
    IsH2 x₀ ↔ ∃ B : ℤ, ∀ N : ℕ, ∃ k : ℕ, N ≤ k ∧ envelope x₀ k ≤ B :=
  ⟨frequently_envelope_le_of_isH2, isH2_of_frequently_envelope_le⟩

theorem frequently_iff_liminf (x₀ : ℕ) :
    (∃ B : ℤ, ∀ N : ℕ, ∃ k : ℕ, N ≤ k ∧ envelope x₀ k ≤ B) ↔
      Filter.liminf (fun k => ((envelope x₀ k : ℝ) : EReal)) atTop < ⊤ := by
  constructor
  · rintro ⟨B, hB⟩
    have hfreq : ∃ᶠ k in atTop, ((envelope x₀ k : ℝ) : EReal) ≤ ((B : ℝ) : EReal) := by
      rw [Filter.frequently_atTop]
      intro N
      obtain ⟨k, hk, hkB⟩ := hB N
      exact ⟨k, hk, EReal.coe_le_coe_iff.2 (Int.cast_le.2 hkB)⟩
    exact (Filter.liminf_le_of_frequently_le' hfreq).trans_lt (EReal.coe_lt_top _)
  · intro h
    obtain ⟨r, hr, -⟩ := EReal.lt_iff_exists_real_btwn.1 h
    have hfreq : ∃ᶠ k in atTop, ((envelope x₀ k : ℝ) : EReal) < (r : EReal) :=
      Filter.frequently_lt_of_liminf_lt (by isBoundedDefault) hr
    refine ⟨⌈r⌉, fun N => ?_⟩
    obtain ⟨k, hk, hkr⟩ := Filter.frequently_atTop.1 hfreq N
    refine ⟨k, hk, ?_⟩
    have h1 : (envelope x₀ k : ℝ) < r := EReal.coe_lt_coe_iff.1 hkr
    have h2 : (envelope x₀ k : ℝ) < (⌈r⌉ : ℝ) := h1.trans_le (Int.le_ceil r)
    exact (Int.cast_lt.1 h2).le

theorem isH2_iff_liminf (x₀ : ℕ) :
    IsH2 x₀ ↔ Filter.liminf (fun k => ((envelope x₀ k : ℝ) : EReal)) atTop < ⊤ :=
  (isH2_iff_frequently x₀).trans (frequently_iff_liminf x₀)

/-! The transfer -/

/-- Depth domination by `C` from time `K` on gives envelope domination by
`3 C` from time `K` on. -/
theorem envelope_le_of_depth_le {x₀ y₀ K : ℕ} {C : ℤ}
    (h : ∀ j : ℕ, K ≤ j → (depth y₀ j : ℤ) ≤ depth x₀ j + C) {k : ℕ} (hk : K ≤ k) :
    envelope y₀ k ≤ envelope x₀ k + 3 * C := by
  obtain ⟨s, hs⟩ := exists_score_eq y₀ k
  rw [← hs]
  have h1 := h (k + s) (by omega)
  have h2 := score_le_envelope x₀ k s
  simp only [score] at h2 ⊢
  linarith

theorem isH2_transfer {x₀ y₀ : ℕ} (hx : IsH2 x₀)
    (hC : ∃ C : ℤ, ∀ᶠ k in atTop, (depth y₀ k : ℤ) ≤ depth x₀ k + C) : IsH2 y₀ := by
  obtain ⟨C, hC⟩ := hC
  obtain ⟨K, hK⟩ := Filter.eventually_atTop.1 hC
  obtain ⟨B, hB⟩ := frequently_envelope_le_of_isH2 hx
  refine isH2_of_frequently_envelope_le ⟨B + 3 * C, fun N => ?_⟩
  obtain ⟨k, hk, hkB⟩ := hB (max N K)
  have h := envelope_le_of_depth_le hK (le_of_max_le_right hk)
  exact ⟨k, le_of_max_le_left hk, by linarith⟩

theorem claim : statement :=
  ⟨fun x₀ _ k => isGreatest_envelope x₀ k,
    fun x₀ _ => isH2_iff_liminf x₀,
    fun _ _ _ _ hx hC => isH2_transfer hx hC⟩

end Collatz.L4506
