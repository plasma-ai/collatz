/-
Collatz/G1Tower/L3483_EvaluationFiberQuotient/Proof.lean -- proof of claim
L3483.

Wiki claim: wiki/theory/g1_tower/L3483_evaluation_fiber_quotient (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Simultaneous equations: every lift of `∑ aᵢ γᵢ` is `∑ aᵢ kᵢ + z` with
  `z ∈ F`, so `∑ aᵢ γᵢ ∈ E(ker ℓ)` exactly when the residual lies in
  `ℓ(F)`; `m` transports the direction exactly when `m` kills the residual
  class, so the least positive transporter is its additive order
  (`fiberQuotient_proof`).
* Odd saturation: multiplying a cone vector by an odd `m` preserves the
  statistic (`primStat_scale`), so the value sets over `Γ` and `Γ^odd`
  coincide (`boundValues_oddSat`, `oddSat_primitive_Qbound`).
* `Γ^odd = Γ + 2^d ℤ²`: Bezout against the odd cofactor in one direction,
  the index annihilating `ℤ² / Γ` in the other (`oddSat_eq_plusLattice`).
* The exact cone optimum: a cone vector of the saturation splits as its
  odd gcd times a cone vector of the saturation (`cone_decomp`), so `Q_T`
  is `2^T` over the least cone norm, attained (`coneNorms_least`,
  `Qbound_oddSat_eq`).
* The residue ceiling: `2^T` and the odd gcd both divide `a N₀ + b`, which is
  at most `N₀ (a + b)` (`residue_ceiling`, `residue_ceiling_Qbound`).
* The fixed direction: a scalar `k` carrying a direction of exact 2-adic
  value `w` into `Λ_T` has `v2 k ≥ T - w`, and the statistic scales by
  `2^(-v2 k)` (`fixedDirection_proof`).
-/
import Collatz.G1Tower.L3483_EvaluationFiberQuotient.Statement

namespace Collatz.L3483

/-! The evaluation-fiber quotient -/

theorem fiberQuotient_proof : fiberQuotient := by
  intro K _ _ _ Γ _ n r E hE ℓ γ k hk a
  have hEs : E (∑ i, a i • k i) = ∑ i, a i • γ i := by
    simp [map_sum, hk]
  have key : ∀ a : Fin n → ℤ, ((∑ i, a i • γ i) ∈ (AddMonoidHom.ker ℓ).map E ↔
      liftResidual ℓ k a ∈ (AddMonoidHom.ker E).map ℓ) := by
    intro a
    have hEs : E (∑ i, a i • k i) = ∑ i, a i • γ i := by
      simp [map_sum, hk]
    have hℓs : ℓ (∑ i, a i • k i) = liftResidual ℓ k a := by
      simp [liftResidual, map_sum]
    constructor
    · rintro ⟨x, hx, hxE⟩
      refine ⟨∑ i, a i • k i - x, ?_, ?_⟩
      · simp [map_sub, hEs, hxE]
      · have : ℓ x = 0 := hx
        simp [map_sub, hℓs, this]
    · rintro ⟨z, hz, hzℓ⟩
      refine ⟨∑ i, a i • k i - z, ?_, ?_⟩
      · have : E z = 0 := hz
        have h2 : ℓ z = liftResidual ℓ k a := hzℓ
        show ℓ _ = 0
        simp [map_sub, hℓs, h2]
      · have : E z = 0 := hz
        show E _ = _
        simp [map_sub, hEs, this]
  refine ⟨key a, fun htor => ?_⟩
  have hm : ∀ m : ℕ, m • (∑ i, a i • γ i) ∈ (AddMonoidHom.ker ℓ).map E ↔
      m • (QuotientAddGroup.mk (s := (AddMonoidHom.ker E).map ℓ)
            (liftResidual ℓ k a)) = 0 := by
    intro m
    have := key (m • a)
    have e1 : (∑ i, (m • a) i • γ i) = m • ∑ i, a i • γ i := by
      rw [Finset.smul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      exact smul_assoc m (a i) _
    have e2 : liftResidual ℓ k (m • a) = m • liftResidual ℓ k a := by
      rw [liftResidual, liftResidual, Finset.smul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      exact smul_assoc m (a i) _
    rw [e1, e2] at this
    rw [this, ← QuotientAddGroup.mk_nsmul, QuotientAddGroup.eq_zero_iff]
  refine ⟨⟨addOrderOf_pos_iff.mpr htor, ?_⟩, fun m ⟨hm0, hmm⟩ => ?_⟩
  · rw [hm]; exact addOrderOf_nsmul_eq_zero _
  · rw [hm] at hmm
    exact addOrderOf_le_of_nsmul_eq_zero hm0 hmm

/-! The odd part and the primitive statistic -/

theorem oddPart_two_pow_mul {s m : ℕ} (hm : Odd m) : oddPart (2 ^ s * m) = m := by
  have hm0 : m ≠ 0 := hm.pos.ne'
  have hv : padicValNat 2 (2 ^ s * m) = s := by
    rw [padicValNat.mul (by positivity) hm0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by simpa [even_iff_two_dvd] using hm.not_two_dvd_nat)]
    rfl
  rw [oddPart, hv]
  exact Nat.mul_div_cancel_left m (by positivity)

theorem oddPart_mul_odd {m n : ℕ} (hm : Odd m) (hn : n ≠ 0) :
    oddPart (m * n) = m * oddPart n := by
  obtain ⟨s, c, hc, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hn
  rw [oddPart_two_pow_mul hc, show m * (2 ^ s * c) = 2 ^ s * (m * c) by ring,
    oddPart_two_pow_mul (hm.mul hc)]

theorem oddPart_two_pow_mul_nat {s n : ℕ} (hn : n ≠ 0) : oddPart (2 ^ s * n) = oddPart n := by
  obtain ⟨t, c, hc, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hn
  rw [← mul_assoc, ← pow_add, oddPart_two_pow_mul hc, oddPart_two_pow_mul hc]

theorem oddPart_odd {n : ℕ} (hn : n ≠ 0) : Odd (oddPart n) := by
  obtain ⟨s, c, hc, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hn
  rw [oddPart_two_pow_mul hc]; exact hc

theorem oddPart_dvd {n : ℕ} (hn : n ≠ 0) : oddPart n ∣ n := by
  obtain ⟨s, c, hc, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hn
  rw [oddPart_two_pow_mul hc]; exact Dvd.intro_left _ rfl

theorem primStat_scale (T : ℕ) {a b : ℤ} (hab : a ≠ 0 ∨ b ≠ 0) {k : ℤ} {s m : ℕ}
    (hk : k.natAbs = 2 ^ s * m) (hm : Odd m) :
    primStat T (k * a) (k * b) =
      (2 : ℝ) ^ T * (oddPart (Int.gcd a b) : ℝ) / (2 ^ s * (|(a : ℝ)| + |(b : ℝ)|)) := by
  have hg : Int.gcd a b ≠ 0 := by
    rw [Ne, Int.gcd_eq_zero_iff]; tauto
  have hm0 : (m : ℝ) ≠ 0 := by exact_mod_cast hm.pos.ne'
  have hD : 0 < |(a : ℝ)| + |(b : ℝ)| := by
    rcases hab with h | h
    · have : (a : ℝ) ≠ 0 := by exact_mod_cast h
      have := abs_pos.mpr this
      positivity
    · have : (b : ℝ) ≠ 0 := by exact_mod_cast h
      have := abs_pos.mpr this
      positivity
  have hkabs : |(k : ℝ)| = 2 ^ s * m := by
    have : |(k : ℝ)| = (k.natAbs : ℝ) := by
      rw [← Int.cast_abs, Int.abs_eq_natAbs]; simp
    rw [this, hk]; push_cast; ring
  unfold primStat
  rw [Int.gcd_mul_left, hk, mul_assoc, oddPart_two_pow_mul_nat (Nat.mul_ne_zero hm.pos.ne' hg),
    oddPart_mul_odd hm hg]
  simp only [Int.cast_mul, abs_mul, hkabs, Nat.cast_mul]
  have hpos : (0 : ℝ) < 2 ^ s * (|(a : ℝ)| + |(b : ℝ)|) := by positivity
  field_simp

/-! 2-adic integer facts -/

theorem int_dvd_of_padic_dvd {T : ℕ} {n : ℤ}
    (h : (2 : PadicInt 2) ^ T ∣ (n : PadicInt 2)) : (2 : ℤ) ^ T ∣ n := by
  have h1 : (n : PadicInt 2) ∈ RingHom.ker (PadicInt.toZModPow (p := 2) T) := by
    rw [PadicInt.ker_toZModPow, Ideal.mem_span_singleton]
    simpa using h
  rw [RingHom.mem_ker, map_intCast] at h1
  have := (ZMod.intCast_zmod_eq_zero_iff_dvd n (2 ^ T)).mp h1
  simpa using this

theorem isUnit_padic_of_odd {m : ℕ} (hm : Odd m) : IsUnit ((m : ℤ) : PadicInt 2) := by
  rw [PadicInt.isUnit_iff, PadicInt.norm_intCast_eq_one_iff]
  have : ¬ (2 : ℤ) ∣ m := by
    rw [show (2 : ℤ) = ((2 : ℕ) : ℤ) by rfl, Int.natCast_dvd_natCast]
    exact hm.not_two_dvd_nat
  rw [Nat.cast_ofNat]
  refine Int.isCoprime_iff_gcd_eq_one.mpr ?_
  rw [Int.gcd_comm]
  show Int.gcd ((2 : ℕ) : ℤ) (m : ℤ) = 1
  rw [Int.gcd_natCast_natCast]
  exact (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr hm.not_two_dvd_nat

/-! The fixed-direction ceiling -/

theorem fixedDirection_proof : fixedDirection := by
  intro α T a b hab w hw hnw k hk0 hk
  obtain ⟨s, m, hm, hkm⟩ := Nat.exists_eq_two_pow_mul_odd (Int.natAbs_ne_zero.mpr hk0)
  have hTw : T ≤ s + w := by
    by_contra hlt
    push Not at hlt
    set x : PadicInt 2 := (a : PadicInt 2) * α + (b : PadicInt 2) with hx
    have h1 : (2 : PadicInt 2) ^ T ∣ (k : PadicInt 2) * x := by
      have : ((k * a : ℤ) : PadicInt 2) * α + ((k * b : ℤ) : PadicInt 2) = (k : PadicInt 2) * x := by
        rw [hx]; push_cast; ring
      have h := hk
      simp only [lambdaT, Set.mem_ofPred_eq] at h
      rwa [this] at h
    have h2 : (2 : PadicInt 2) ^ T ∣ ((2 ^ s * m : ℕ) : PadicInt 2) * x := by
      rcases Int.natAbs_eq k with h | h
      · rw [h] at h1; rw [hkm] at h1; simpa using h1
      · rw [h] at h1; rw [hkm] at h1
        simpa [neg_mul, dvd_neg] using h1
    have h3 : (2 : PadicInt 2) ^ (s + (w + 1)) ∣ (2 : PadicInt 2) ^ s * ((m : PadicInt 2) * x) := by
      refine (pow_dvd_pow (2 : PadicInt 2) (by omega : s + (w + 1) ≤ T)).trans ?_
      have e : (2 : PadicInt 2) ^ s * ((m : PadicInt 2) * x) = ((2 ^ s * m : ℕ) : PadicInt 2) * x := by
        push_cast; ring
      rw [e]; exact h2
    rw [pow_add] at h3
    have h4 := (mul_dvd_mul_iff_left (pow_ne_zero s (two_ne_zero))).mp h3
    have hu := isUnit_padic_of_odd hm
    rw [Int.cast_natCast] at hu
    exact hnw ((hu.dvd_mul_left).mp h4)
  rw [primStat_scale T hab hkm hm]
  have hD : 0 < |(a : ℝ)| + |(b : ℝ)| := by
    rcases hab with h | h
    · have : (a : ℝ) ≠ 0 := by exact_mod_cast h
      have := abs_pos.mpr this
      positivity
    · have : (b : ℝ) ≠ 0 := by exact_mod_cast h
      have := abs_pos.mpr this
      positivity
  have h2 : (2 : ℝ) ^ T ≤ 2 ^ s * 2 ^ w := by
    rw [← pow_add]; exact pow_le_pow_right₀ (by norm_num) hTw
  rw [div_le_div_iff₀ (by positivity) hD]
  have hop : (0 : ℝ) ≤ (oddPart (Int.gcd a b) : ℝ) := by positivity
  nlinarith [mul_le_mul_of_nonneg_right h2 (mul_nonneg hop hD.le)]

/-! Odd saturation -/

theorem boundValues_oddSat (T : ℕ) (Γ : AddSubgroup (ℤ × ℤ)) :
    boundValues T (oddSat Γ) = boundValues T Γ := by
  ext v
  constructor
  · rintro ⟨a, b, hab, ⟨m, hm, hmy⟩, rfl⟩
    have hab' : (a : ℤ) ≠ 0 ∨ (b : ℤ) ≠ 0 := by
      rcases hab with h | h
      · exact Or.inl (by exact_mod_cast h)
      · exact Or.inr (by exact_mod_cast h)
    refine ⟨m * a, m * b, ?_, ?_, ?_⟩
    · rcases hab with h | h
      · exact Or.inl (Nat.mul_ne_zero hm.pos.ne' h)
      · exact Or.inr (Nat.mul_ne_zero hm.pos.ne' h)
    · simpa using hmy
    · have := primStat_scale T hab' (k := (m : ℤ)) (s := 0) (m := m) (by simp) hm
      push_cast
      rw [this]
      simp [primStat]
  · rintro ⟨a, b, hab, hy, rfl⟩
    exact ⟨a, b, hab, ⟨1, odd_one, by simpa using hy⟩, rfl⟩

theorem oddSat_primitive_Qbound (T : ℕ) (Γ : AddSubgroup (ℤ × ℤ)) :
    Qbound T (oddSat Γ) = Qbound T Γ := by
  rw [Qbound, Qbound, boundValues_oddSat]

/-! The residue ceiling -/

theorem residue_ceiling (α : PadicInt 2) (T : ℕ) (Γ : AddSubgroup (ℤ × ℤ))
    (hΓ : ∀ y ∈ Γ, y ∈ lambdaT α T) (N₀ : ℕ) (h1 : 1 ≤ N₀)
    (hN : (2 : PadicInt 2) ^ T ∣ (N₀ : PadicInt 2) - α) :
    ∀ v ∈ boundValues T Γ, v ≤ N₀ := by
  rintro v ⟨a, b, hab, hy, rfl⟩
  have h2 : (2 : PadicInt 2) ^ T ∣ (a : PadicInt 2) * α + (b : PadicInt 2) := by
    simpa [lambdaT] using hΓ _ hy
  have h3 : (2 : PadicInt 2) ^ T ∣ (((a * N₀ + b : ℕ) : ℤ) : PadicInt 2) := by
    have : (((a * N₀ + b : ℕ) : ℤ) : PadicInt 2) =
        (a : PadicInt 2) * ((N₀ : PadicInt 2) - α) + ((a : PadicInt 2) * α + (b : PadicInt 2)) := by
      push_cast; ring
    rw [this]
    exact dvd_add (dvd_mul_of_dvd_right hN _) h2
  have h4 : (2 : ℤ) ^ T ∣ ((a * N₀ + b : ℕ) : ℤ) := int_dvd_of_padic_dvd h3
  have h5 : 2 ^ T ∣ a * N₀ + b := by exact_mod_cast h4
  have hab0 : Nat.gcd a b ≠ 0 := by
    rw [Ne, Nat.gcd_eq_zero_iff]; tauto
  have hcop : Nat.Coprime (2 ^ T) (oddPart (Int.gcd a b)) := by
    apply Nat.Coprime.pow_left
    rw [Int.gcd_natCast_natCast]
    exact (Nat.coprime_two_left).mpr (oddPart_odd hab0)
  have hdvd : oddPart (Int.gcd a b) ∣ a * N₀ + b := by
    rw [Int.gcd_natCast_natCast]
    have hg := (oddPart_dvd hab0).trans (Nat.gcd_dvd_left a b)
    have hg' := (oddPart_dvd hab0).trans (Nat.gcd_dvd_right a b)
    exact dvd_add (Dvd.dvd.mul_right hg _) hg'
  have h6 := hcop.mul_dvd_of_dvd_of_dvd h5 hdvd
  have hpos : 0 < a * N₀ + b := by
    rcases hab with h | h
    · have : 0 < a := Nat.pos_of_ne_zero h
      have : 0 < a * N₀ := Nat.mul_pos this h1
      omega
    · omega
  have h7 : 2 ^ T * oddPart (Int.gcd a b) ≤ N₀ * (a + b) := by
    calc 2 ^ T * oddPart (Int.gcd a b) ≤ a * N₀ + b := Nat.le_of_dvd hpos h6
      _ ≤ N₀ * (a + b) := by nlinarith
  have hD : (0 : ℝ) < a + b := by
    rcases hab with h | h
    · have : (0 : ℝ) < a := by exact_mod_cast Nat.pos_of_ne_zero h
      positivity
    · have : (0 : ℝ) < b := by exact_mod_cast Nat.pos_of_ne_zero h
      positivity
  unfold primStat
  simp only [Int.cast_natCast, Nat.abs_cast]
  rw [div_le_iff₀ hD]
  have : ((2 ^ T * oddPart (Int.gcd a b) : ℕ) : ℝ) ≤ ((N₀ * (a + b) : ℕ) : ℝ) := by
    exact_mod_cast h7
  push_cast at this
  linarith

theorem residue_ceiling_Qbound (α : PadicInt 2) (T : ℕ) (Γ : AddSubgroup (ℤ × ℤ))
    (hΓ : ∀ y ∈ Γ, y ∈ lambdaT α T) (N₀ : ℕ) (h1 : 1 ≤ N₀)
    (hN : (2 : PadicInt 2) ^ T ∣ (N₀ : PadicInt 2) - α) :
    BddAbove (boundValues T Γ) ∧ Qbound T Γ ≤ N₀ := by
  have h := residue_ceiling α T Γ hΓ N₀ h1 hN
  exact ⟨⟨N₀, h⟩, Real.sSup_le h (by positivity)⟩

/-! The odd saturation is `Γ + 2^d ℤ²` -/

theorem oddSat_eq_plusLattice (Γ : AddSubgroup (ℤ × ℤ)) {d o : ℕ} (ho : Odd o)
    (hidx : Γ.index = 2 ^ d * o) : oddSat Γ = plusLattice Γ d := by
  ext y
  constructor
  · rintro ⟨m, hm, hmy⟩
    have hcop : IsCoprime (m : ℤ) ((2 : ℤ) ^ d) := by
      refine IsCoprime.pow_right ?_
      have : Nat.Coprime m 2 := (Nat.coprime_two_right).mpr hm
      simpa using Nat.isCoprime_iff_coprime.mpr this
    obtain ⟨u, v, huv⟩ := hcop
    refine ⟨u • (m • y), Γ.zsmul_mem hmy u, v • y, ?_⟩
    have : y = (u * m + v * 2 ^ d) • y := by rw [huv]; simp
    conv_lhs => rw [this]
    simp only [add_smul, mul_smul, smul_comm (2 ^ d : ℤ) v, natCast_zsmul]
  · rintro ⟨g, hg, z, rfl⟩
    refine ⟨o, ho, ?_⟩
    have h1 : o • g ∈ Γ := Γ.nsmul_mem hg o
    have h2 : Γ.index • z ∈ Γ := Γ.nsmul_index_mem z
    rw [hidx] at h2
    have h3 : o • ((2 ^ d : ℤ) • z) ∈ Γ := by
      have : o • ((2 ^ d : ℤ) • z) = (2 ^ d * o) • z := by
        rw [smul_comm, ← natCast_zsmul, ← natCast_zsmul, ← mul_smul]
        push_cast; ring_nf
      rw [this]; exact h2
    rw [smul_add]
    exact Γ.add_mem h1 h3

/-! The exact cone optimum -/

theorem cone_decomp (T : ℕ) (Γ : AddSubgroup (ℤ × ℤ)) {a b : ℕ} (hab : a ≠ 0 ∨ b ≠ 0)
    (hy : ((a : ℤ), (b : ℤ)) ∈ oddSat Γ) :
    ∃ a' b' : ℕ, (a' ≠ 0 ∨ b' ≠ 0) ∧ ((a' : ℤ), (b' : ℤ)) ∈ oddSat Γ ∧
      a' + b' ≤ a + b ∧ primStat T a b = (2 : ℝ) ^ T / (a' + b' : ℕ) := by
  have hab0 : Nat.gcd a b ≠ 0 := by
    rw [Ne, Nat.gcd_eq_zero_iff]; tauto
  obtain ⟨c, hc⟩ : ∃ c, c = oddPart (Nat.gcd a b) := ⟨_, rfl⟩
  have hcodd : Odd c := hc ▸ oddPart_odd hab0
  have hc0 : 0 < c := hcodd.pos
  have hca : c ∣ a := hc ▸ (oddPart_dvd hab0).trans (Nat.gcd_dvd_left a b)
  have hcb : c ∣ b := hc ▸ (oddPart_dvd hab0).trans (Nat.gcd_dvd_right a b)
  obtain ⟨a', rfl⟩ := hca
  obtain ⟨b', rfl⟩ := hcb
  have ha'b' : a' ≠ 0 ∨ b' ≠ 0 := by
    rcases hab with h | h
    · exact Or.inl (fun h0 => h (by simp [h0]))
    · exact Or.inr (fun h0 => h (by simp [h0]))
  refine ⟨a', b', ha'b', ?_, ?_, ?_⟩
  · obtain ⟨m, hm, hmy⟩ := hy
    refine ⟨m * c, hm.mul hcodd, ?_⟩
    have : ((m * c : ℕ)) • ((a' : ℤ), (b' : ℤ)) = m • (((c * a' : ℕ) : ℤ), ((c * b' : ℕ) : ℤ)) := by
      rw [mul_smul]
      simp only [Prod.smul_mk, nsmul_eq_mul, Nat.cast_mul]
    rw [this]; exact hmy
  · have : a' + b' ≤ c * a' + c * b' := by nlinarith
    omega
  · unfold primStat
    simp only [Int.cast_natCast, Nat.abs_cast]
    rw [Int.gcd_natCast_natCast]
    have hcr : (c : ℝ) ≠ 0 := by exact_mod_cast hc0.ne'
    have hsum : (0 : ℝ) < a' + b' := by
      rcases ha'b' with h | h
      · have : (0 : ℝ) < a' := by exact_mod_cast Nat.pos_of_ne_zero h
        positivity
      · have : (0 : ℝ) < b' := by exact_mod_cast Nat.pos_of_ne_zero h
        positivity
    rw [← hc]
    push_cast
    field_simp

theorem coneNorms_least (Γ : AddSubgroup (ℤ × ℤ)) [Γ.FiniteIndex] :
    ∃ μ : ℕ, IsLeast (coneNorms (oddSat Γ)) μ := by
  have hne : (coneNorms (oddSat Γ)).Nonempty := by
    refine ⟨Γ.index + 0, Γ.index, 0, Or.inl AddSubgroup.FiniteIndex.index_ne_zero, ?_, rfl⟩
    refine ⟨1, odd_one, ?_⟩
    have := Γ.nsmul_index_mem ((1 : ℤ), (0 : ℤ))
    simpa using this
  classical
  exact ⟨Nat.find hne, Nat.find_spec hne, fun n hn => Nat.find_min' hne hn⟩

theorem Qbound_oddSat_eq (T : ℕ) (Γ : AddSubgroup (ℤ × ℤ)) [Γ.FiniteIndex] {μ : ℕ}
    (hμ : IsLeast (coneNorms (oddSat Γ)) μ) :
    Qbound T (oddSat Γ) = (2 : ℝ) ^ T / μ := by
  obtain ⟨⟨a0, b0, hab0, hy0, hμ0⟩, hlow⟩ := hμ
  have hμpos : 0 < μ := by
    rcases hab0 with h | h <;> omega
  have hgreat : IsGreatest (boundValues T (oddSat Γ)) ((2 : ℝ) ^ T / μ) := by
    constructor
    · obtain ⟨a', b', hne', hy', hle, hps⟩ := cone_decomp T Γ hab0 hy0
      have hge : μ ≤ a' + b' := hlow ⟨a', b', hne', hy', rfl⟩
      have heq : a' + b' = μ := by omega
      exact ⟨a0, b0, hab0, hy0, by rw [hps, heq]⟩
    · rintro v ⟨a, b, hab, hy, rfl⟩
      obtain ⟨a', b', hne', hy', hle, hps⟩ := cone_decomp T Γ hab hy
      have hge : μ ≤ a' + b' := hlow ⟨a', b', hne', hy', rfl⟩
      rw [hps]
      apply div_le_div_of_nonneg_left (by positivity)
      · exact_mod_cast hμpos
      · exact_mod_cast hge
  exact hgreat.csSup_eq

theorem primitiveCone_proof : primitiveCone := by
  intro α T Γ hfin hΓ
  have := hfin
  refine ⟨oddSat_primitive_Qbound T Γ, fun d o ho hidx => ?_, fun N₀ h1 _ hN => ?_⟩
  · have hsat := oddSat_eq_plusLattice Γ ho hidx
    refine ⟨hsat, ?_⟩
    obtain ⟨μ, hμ⟩ := coneNorms_least Γ
    refine ⟨μ, hsat ▸ hμ, ?_⟩
    rw [← oddSat_primitive_Qbound T Γ]
    exact Qbound_oddSat_eq T Γ hμ
  · exact residue_ceiling_Qbound α T Γ hΓ N₀ h1 hN

theorem claim : statement :=
  ⟨fiberQuotient_proof, primitiveCone_proof, fixedDirection_proof⟩

end Collatz.L3483
