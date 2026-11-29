/-
Collatz/G1Tower/L3684_ProportionalGapFullContentCertificate/Proof.lean -- proof
of claim L3684.

Wiki claim: wiki/theory/g1_tower/L3684_proportional_gap_full_content_certificate
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Ternary leg: `3^n ∣ a` is `n ≤ vp 3 a` (`pow_dvd_iff_vp`); if `v3(c0) < e ≤ v3(c1)`
  then `c1 M = c0` is impossible (`no_root_of_vp`).
* Real leg: L3682's sign and size of the real bank (`η ρ_∞ < 0`, `|ρ_∞| < 1/2`) and
  the slope bound put a root `M` within `1` (`η = 1`) or `1/2` (`η = -1`) of `ρ_∞`,
  which a positive integer cannot be (`no_root_of_guard`).
* Height leg: a tape-realizing `M` equals `ρ` dyadically (L3650), so the nonzero
  integer `c1 M - c0` has `2^K` and the odd content `C` dividing it, hence
  `2^K C ≤ |c1 M - c0| ≤ M (|c1| + |c0|)` (`tape_bound`).
* Content legs: `3^min(v3(c0), e)` divides both coefficients and is prime to `2`, so it
  divides `C` (`three_pow_le_oddContent`); dividing by a common `2^j` shifts the dyadic
  value and the height by `j` (`two_content`).
-/
import Collatz.G1Tower.L3684_ProportionalGapFullContentCertificate.Statement
import Collatz.G1Tower.L3650_ProportionalGapNormalization.Proof
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Proof

namespace Collatz.L3684

open Collatz.L3667 Collatz.L3682

/-! Ternary leg -/

theorem pow_dvd_iff_vp (n : ℕ) (a : ℤ) : (3 : ℤ) ^ n ∣ a ↔ (n : ℕ∞) ≤ vp 3 a := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  by_cases ha : a = 0
  · simp [vp, ha]
  · have h := padicValInt_dvd_iff (p := 3) n a
    push_cast at h
    rw [h]
    simp [vp, ha]

theorem no_root_of_vp {c1 c0 : ℤ} {e : ℕ} (hv0 : vp 3 c0 < e) (hv1 : (e : ℕ∞) ≤ vp 3 c1)
    (M : ℤ) : c1 * M - c0 ≠ 0 := by
  intro h
  have hc : c1 * M = c0 := by linarith
  have h1 : (3 : ℤ) ^ e ∣ c0 := hc ▸ Dvd.dvd.mul_right ((pow_dvd_iff_vp e c1).2 hv1) M
  exact absurd ((pow_dvd_iff_vp e c0).1 h1) (not_le.2 hv0)

/-! Real leg -/

theorem no_root_of_guard {η : ℤ} (hη : η = 1 ∨ η = -1) {ρ κ n : ℝ} {c1 c0 : ℤ}
    (hs : (η : ℝ) * ρ < 0) (hρ : |ρ| < 1 / 2) (hslope : |(c0 : ℝ) - (c1 : ℝ) * ρ| ≤ κ * n)
    (hg : guard η κ n c1) (M : ℤ) (hM : 0 < M) : c1 * M - c0 ≠ 0 := by
  intro h
  have hc : (c0 : ℝ) = (c1 : ℝ) * M := by
    have : ((c1 * M - c0 : ℤ) : ℝ) = 0 := by exact_mod_cast h
    push_cast at this
    linarith
  have hM1 : (1 : ℝ) ≤ M := by exact_mod_cast hM
  have habs : |(c0 : ℝ) - (c1 : ℝ) * ρ| = |(c1 : ℝ)| * ((M : ℝ) - ρ) := by
    have : (c0 : ℝ) - (c1 : ℝ) * ρ = (c1 : ℝ) * ((M : ℝ) - ρ) := by rw [hc]; ring
    rw [this, abs_mul]
    congr 1
    apply abs_of_pos
    rcases hη with rfl | rfl
    · simp at hs; linarith
    · simp at hs; linarith [(abs_lt.1 hρ).2]
  rw [habs] at hslope
  have h0 := abs_nonneg (c1 : ℝ)
  rcases hη with rfl | rfl
  · have := hg.1 rfl
    simp at hs
    nlinarith
  · have := hg.2 rfl
    simp at hs
    nlinarith [(abs_lt.1 hρ).2]

/-! Content legs -/

theorem gcd_ne_zero {c1 c0 : ℤ} (h : c1 ≠ 0 ∨ c0 ≠ 0) : Int.gcd c1 c0 ≠ 0 := by
  rwa [Ne, Int.gcd_eq_zero_iff, not_and_or]

theorem oddContent_spec {c1 c0 : ℤ} (h : c1 ≠ 0 ∨ c0 ≠ 0) :
    2 ^ padicValNat 2 (Int.gcd c1 c0) * oddContent c1 c0 = Int.gcd c1 c0 ∧
      Nat.Coprime 2 (oddContent c1 c0) := by
  have hg := gcd_ne_zero h
  have h1 := Nat.ordProj_mul_ordCompl_eq_self (Int.gcd c1 c0) 2
  have h2 := Nat.coprime_ordCompl Nat.prime_two hg
  unfold oddContent
  simp only [← Nat.factorization_def _ Nat.prime_two]
  exact ⟨h1, h2⟩

theorem oddContent_pos {c1 c0 : ℤ} (h : c1 ≠ 0 ∨ c0 ≠ 0) : 0 < oddContent c1 c0 := by
  have hg := gcd_ne_zero h
  rcases Nat.eq_zero_or_pos (oddContent c1 c0) with h0 | h0
  · have := (oddContent_spec h).1
    rw [h0] at this
    simp at this
    exact absurd this.symm hg
  · exact h0

theorem oddContent_dvd {c1 c0 : ℤ} (h : c1 ≠ 0 ∨ c0 ≠ 0) :
    (oddContent c1 c0 : ℤ) ∣ c1 ∧ (oddContent c1 c0 : ℤ) ∣ c0 := by
  have hd : oddContent c1 c0 ∣ Int.gcd c1 c0 := ⟨2 ^ padicValNat 2 (Int.gcd c1 c0), by
    have := (oddContent_spec h).1
    rw [mul_comm]
    exact this.symm⟩
  have := Int.natCast_dvd_natCast.2 hd
  exact ⟨this.trans (Int.gcd_dvd_left c1 c0), this.trans (Int.gcd_dvd_right c1 c0)⟩

theorem three_pow_le_oddContent {c1 c0 : ℤ} (h : c1 ≠ 0 ∨ c0 ≠ 0) {e : ℕ}
    (hv1 : (e : ℕ∞) ≤ vp 3 c1) :
    3 ^ (min (vp 3 c0) (e : ℕ∞)).toNat ≤ oddContent c1 c0 := by
  set k := (min (vp 3 c0) (e : ℕ∞)).toNat with hk
  have hfin : min (vp 3 c0) (e : ℕ∞) ≠ ⊤ := ne_top_of_le_ne_top (ENat.natCast_ne_top e) (min_le_right _ _)
  have hkm : (k : ℕ∞) = min (vp 3 c0) (e : ℕ∞) := ENat.natCast_toNat hfin
  have hd0 : (3 : ℤ) ^ k ∣ c0 := (pow_dvd_iff_vp k c0).2 (hkm ▸ min_le_left _ _)
  have hd1 : (3 : ℤ) ^ k ∣ c1 :=
    (pow_dvd_iff_vp k c1).2 ((hkm ▸ min_le_right _ _ : (k : ℕ∞) ≤ e).trans hv1)
  have hg : ((3 ^ k : ℕ) : ℤ) ∣ (Int.gcd c1 c0 : ℤ) := by
    push_cast
    exact Int.dvd_coe_gcd hd1 hd0
  have hg' : 3 ^ k ∣ Int.gcd c1 c0 := Int.natCast_dvd_natCast.1 hg
  have hcop : Nat.Coprime (3 ^ k) (2 ^ padicValNat 2 (Int.gcd c1 c0)) :=
    Nat.Coprime.pow _ _ (by norm_num)
  rw [← (oddContent_spec h).1] at hg'
  exact Nat.le_of_dvd (oddContent_pos h) (hcop.dvd_of_dvd_mul_left hg')

/-! Height leg -/

theorem tape_bound {c1 c0 : ℤ} (h : c1 ≠ 0 ∨ c0 ≠ 0) {N : ℤ} (hN : N ≠ 0)
    (hC : (oddContent c1 c0 : ℤ) ∣ N) (K : ℤ) (hK : ‖(N : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-K)) :
    (2 : ℝ) ^ K * (oddContent c1 c0 : ℝ) ≤ |(N : ℝ)| := by
  have hCpos : (0 : ℝ) < oddContent c1 c0 := by exact_mod_cast oddContent_pos h
  have hCle : (oddContent c1 c0 : ℝ) ≤ |(N : ℝ)| := by
    have := Int.le_of_dvd (abs_pos.2 hN) ((dvd_abs _ _).2 hC)
    exact_mod_cast this
  rcases lt_or_ge K 0 with hneg | hnn
  · have : (2 : ℝ) ^ K ≤ 1 := zpow_le_one_of_nonpos₀ (by norm_num) hneg.le
    nlinarith
  · obtain ⟨n, rfl⟩ := Int.eq_ofNat_of_zero_le hnn
    have h2 : ((2 : ℕ) ^ n : ℤ) ∣ N := by
      have := (Padic.norm_int_le_pow_iff_dvd (p := 2) N n).1 (by simpa using hK)
      exact_mod_cast this
    have hcop : IsCoprime ((2 : ℤ) ^ n) (oddContent c1 c0 : ℤ) := by
      have := (oddContent_spec h).2
      exact (Nat.isCoprime_iff_coprime.2 (Nat.Coprime.pow_left n this)).intCast
    have hdvd : (2 : ℤ) ^ n * (oddContent c1 c0 : ℤ) ∣ N := hcop.mul_dvd (by exact_mod_cast h2) hC
    have := Int.le_of_dvd (abs_pos.2 hN) ((dvd_abs _ _).2 hdvd)
    have h3 : ((2 : ℤ) ^ n * (oddContent c1 c0 : ℤ) : ℝ) ≤ |(N : ℝ)| := by exact_mod_cast this
    simpa using h3

theorem tape_log {c1 c0 : ℤ} (h : c1 ≠ 0 ∨ c0 ≠ 0) {M N : ℤ} (hM : 0 < M) (hN : N ≠ 0)
    (hNM : |(N : ℝ)| ≤ M * (|(c1 : ℝ)| + |(c0 : ℝ)|)) (hC : (oddContent c1 c0 : ℤ) ∣ N)
    (K : ℤ) (hK : ‖(N : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-K)) :
    (K : ℝ) - Real.logb 2 ((|(c1 : ℝ)| + |(c0 : ℝ)|) / (oddContent c1 c0 : ℝ)) ≤
      Real.logb 2 (M : ℝ) := by
  have hCpos : (0 : ℝ) < oddContent c1 c0 := by exact_mod_cast oddContent_pos h
  have hS : 0 < |(c1 : ℝ)| + |(c0 : ℝ)| := by
    rcases h with h | h
    · have : 0 < |(c1 : ℝ)| := abs_pos.2 (by exact_mod_cast h)
      linarith [abs_nonneg (c0 : ℝ)]
    · have : 0 < |(c0 : ℝ)| := abs_pos.2 (by exact_mod_cast h)
      linarith [abs_nonneg (c1 : ℝ)]
  have hMpos : (0 : ℝ) < M := by exact_mod_cast hM
  have h1 := tape_bound h hN hC K hK
  have h2 : (2 : ℝ) ^ K ≤ M * ((|(c1 : ℝ)| + |(c0 : ℝ)|) / (oddContent c1 c0 : ℝ)) := by
    rw [mul_div_assoc', le_div_iff₀ hCpos]
    linarith
  have h3 := Real.logb_le_logb_of_le (b := 2) (by norm_num) (zpow_pos (by norm_num) K) h2
  rw [Real.logb_mul hMpos.ne' (div_pos hS hCpos).ne'] at h3
  have h4 : Real.logb 2 ((2 : ℝ) ^ K) = K := by
    rw [← Real.rpow_intCast, Real.logb_rpow (by norm_num) (by norm_num)]
  linarith

/-! Two-content leg -/

theorem two_content {c1 c0 : ℤ} (h : c1 ≠ 0 ∨ c0 ≠ 0) (ρ : ℚ_[2]) (K : ℤ)
    (hK : ‖(c1 : ℚ_[2]) * ρ - (c0 : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-K)) (j : ℕ)
    (h1 : (2 : ℤ) ^ j ∣ c1) (h0 : (2 : ℤ) ^ j ∣ c0) :
    ‖((c1 / 2 ^ j : ℤ) : ℚ_[2]) * ρ - ((c0 / 2 ^ j : ℤ) : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-(K - j)) ∧
      Real.logb 2 (|((c1 / 2 ^ j : ℤ) : ℝ)| + |((c0 / 2 ^ j : ℤ) : ℝ)|) =
        Real.logb 2 (|(c1 : ℝ)| + |(c0 : ℝ)|) - j := by
  obtain ⟨a1, rfl⟩ := h1
  obtain ⟨a0, rfl⟩ := h0
  have h2 : (2 : ℤ) ^ j ≠ 0 := pow_ne_zero _ (by norm_num)
  rw [Int.mul_ediv_cancel_left _ h2, Int.mul_ediv_cancel_left _ h2]
  have hn : ‖(2 : ℚ_[2]) ^ j‖ = ((2 : ℝ) ^ j)⁻¹ := by
    have h2n : ‖(2 : ℚ_[2])‖ = 2⁻¹ := by simpa using (Padic.norm_p (p := 2))
    rw [norm_pow, h2n, inv_pow]
  constructor
  · have e1 : ((2 ^ j * a1 : ℤ) : ℚ_[2]) * ρ - ((2 ^ j * a0 : ℤ) : ℚ_[2]) =
        (2 : ℚ_[2]) ^ j * ((a1 : ℚ_[2]) * ρ - (a0 : ℚ_[2])) := by push_cast; ring
    rw [e1, norm_mul, hn] at hK
    have h3 : (0 : ℝ) < 2 ^ j := by positivity
    have h4 : ‖(a1 : ℚ_[2]) * ρ - (a0 : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-K) * 2 ^ j := by
      rw [inv_mul_le_iff₀ h3] at hK
      linarith
    calc ‖(a1 : ℚ_[2]) * ρ - (a0 : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-K) * 2 ^ j := h4
      _ = (2 : ℝ) ^ (-(K - j)) := by
        rw [show -(K - (j : ℤ)) = -K + j by ring, zpow_add₀ (by norm_num), zpow_natCast]
  · have e2 : |((2 ^ j * a1 : ℤ) : ℝ)| + |((2 ^ j * a0 : ℤ) : ℝ)| =
        2 ^ j * (|(a1 : ℝ)| + |(a0 : ℝ)|) := by
      push_cast
      rw [abs_mul, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ j)]
      ring
    have hpos : 0 < |(a1 : ℝ)| + |(a0 : ℝ)| := by
      rcases h with h | h
      · have : a1 ≠ 0 := fun h' => h (by simp [h'])
        have : 0 < |(a1 : ℝ)| := abs_pos.2 (by exact_mod_cast this)
        linarith [abs_nonneg (a0 : ℝ)]
      · have : a0 ≠ 0 := fun h' => h (by simp [h'])
        have : 0 < |(a0 : ℝ)| := abs_pos.2 (by exact_mod_cast this)
        linarith [abs_nonneg (a1 : ℝ)]
    rw [e2, Real.logb_mul (by positivity) hpos.ne', Real.logb_pow]
    simp

/-! The claim -/

theorem claim : statement := by
  intro η hη h hh x hx c1 c0 hform hne K e κ hK hv1 hslope
  obtain ⟨-, hs, -, hlt, hlt2⟩ := (Collatz.L3682.claim.2.1) 3 le_rfl (by decide) η hη
  have hρ : |rhoInf 3 η| < 1 / 2 := by linarith
  have hno1 : vp 3 c0 < e → ∀ M : ℤ, 0 < M → c1 * M - c0 ≠ 0 :=
    fun hv M _ => no_root_of_vp hv hv1 M
  have hno2 : guard η κ (oneNorm x) c1 → ∀ M : ℤ, 0 < M → c1 * M - c0 ≠ 0 :=
    fun hg M hM => no_root_of_guard hη hs hρ hslope hg M hM
  refine ⟨⟨hno1, hno2⟩, ?_, three_pow_le_oddContent hne hv1,
    fun j h1 h0 => two_content hne _ K hK j h1 h0⟩
  intro hH M hM hreal
  have hMρ : (M : ℚ_[2]) = Collatz.L3650.rho 3 η :=
    (Collatz.L3650.claim 3 (by norm_num) (by decide) η hη).2.2.1 M hM hreal
  have hN : c1 * M - c0 ≠ 0 := by
    rcases hH with hH | hH
    · exact hno1 hH M hM
    · exact hno2 hH M hM
  have hNK : ‖((c1 * M - c0 : ℤ) : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-K) := by
    push_cast
    rw [hMρ]
    exact hK
  have hC : (oddContent c1 c0 : ℤ) ∣ c1 * M - c0 :=
    dvd_sub ((oddContent_dvd hne).1.mul_right M) (oddContent_dvd hne).2
  have hM1 : (1 : ℝ) ≤ M := by exact_mod_cast hM
  have hNM : |((c1 * M - c0 : ℤ) : ℝ)| ≤ M * (|(c1 : ℝ)| + |(c0 : ℝ)|) := by
    push_cast
    calc |(c1 : ℝ) * M - c0| ≤ |(c1 : ℝ) * M| + |(c0 : ℝ)| := abs_sub _ _
      _ = |(c1 : ℝ)| * M + |(c0 : ℝ)| := by rw [abs_mul, abs_of_pos (by linarith : (0 : ℝ) < M)]
      _ ≤ M * (|(c1 : ℝ)| + |(c0 : ℝ)|) := by
        nlinarith [abs_nonneg (c1 : ℝ), abs_nonneg (c0 : ℝ)]
  exact tape_log hne hM hN hNM hC K hNK

end Collatz.L3684
