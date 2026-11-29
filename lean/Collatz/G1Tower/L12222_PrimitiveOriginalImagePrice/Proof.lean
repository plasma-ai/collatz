/-
Collatz/G1Tower/L12222_PrimitiveOriginalImagePrice/Proof.lean -- proof of
claim L12222.

Wiki claim: wiki/theory/g1_tower/L12222_primitive_original_image_price (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Scaling laws: evaluation, norm and coefficient gcd of `m • P` scale by `m`
  (`evalC_smul`, `normC_smul`, `coeffGcd_smul`), the odd part of `m * g` is
  `m * odd(g)` for odd `m` (`oddPart_mul_odd`), and a common divisor of the
  coefficients splits off (`exists_smul_of_dvd`).
* The norm bounds the evaluation (`natAbs_evalC_le_normC`), so `mu` is a
  positive minimum (`mu_mem`, `mu_pos`).
* Upper bound: the odd part `d` of the complete gcd of `J v` splits off to
  give an element of the odd saturation of norm `‖J v‖ / d`
  (`margin_le`).
* Attainment: a minimizing `P` has no odd coefficient divisor above one;
  an odd multiple `m • P = J v` has margin exactly `N - log2 mu`
  (`oddPart_gcd_minimizer`, `margin_attained`).
* Full rank: finite index from `finrank = 5` (`index_ne_zero`); the
  saturation equals `Lambda + 2^e Z^5` by Bezout against the odd cofactor of
  the index (`oddSat_eq`).
* Positive margin: `‖J v‖ < 2^N d`, but `2^N d` divides the nonzero
  evaluation `J(v)(C)`, which is at most the norm (`not_margin_pos`).
-/
import Collatz.G1Tower.L12222_PrimitiveOriginalImagePrice.Statement

namespace Collatz.L12222

lemma evalC_smul (C m : ℕ) (P : Fin 5 → ℤ) : evalC C (m • P) = m * evalC C P := by
  simp [evalC, Finset.mul_sum, mul_assoc, mul_left_comm]

lemma normC_smul (C m : ℕ) (P : Fin 5 → ℤ) : normC C (m • P) = m * normC C P := by
  simp [normC, Finset.mul_sum, Int.natAbs_mul, mul_assoc]

lemma coeffGcd_smul (m : ℕ) (P : Fin 5 → ℤ) :
    coeffGcd (m • P) = m * coeffGcd P := by
  unfold coeffGcd
  simp [Int.natAbs_mul, Finset.gcd_mul_left]

lemma oddPart_mul_odd {m : ℕ} (hm : Odd m) (g : ℕ) : oddPart (m * g) = m * oddPart g := by
  rcases Nat.eq_zero_or_pos g with rfl | hg
  · simp [oddPart]
  have hm0 : m ≠ 0 := hm.pos.ne'
  have hv : padicValNat 2 (m * g) = padicValNat 2 g := by
    have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
    rw [padicValNat.mul hm0 hg.ne', padicValNat.eq_zero_of_not_dvd]
    · simp
    · exact fun h => (Nat.not_even_iff_odd.2 hm) (even_iff_two_dvd.2 h)
  unfold oddPart
  rw [hv]
  exact Nat.mul_div_assoc m pow_padicValNat_dvd

lemma exists_smul_of_dvd {q : ℕ} {P : Fin 5 → ℤ} (h : ∀ j, (q : ℤ) ∣ P j) :
    ∃ P' : Fin 5 → ℤ, P = q • P' := by
  choose f hf using h
  exact ⟨f, by ext j; simp [hf j]⟩

lemma natAbs_evalC_le_normC (C : ℕ) (P : Fin 5 → ℤ) : (evalC C P).natAbs ≤ normC C P := by
  unfold evalC normC
  refine (Int.natAbs_sum_le _ _).trans ?_
  refine Finset.sum_le_sum fun j _ => ?_
  simp [Int.natAbs_mul, Int.natAbs_pow]

lemma coeffGcd_pos {C : ℕ} {P : Fin 5 → ℤ} (h : evalC C P ≠ 0) : 0 < coeffGcd P := by
  rw [Nat.pos_iff_ne_zero]
  intro h0
  apply h
  have : ∀ j, (P j).natAbs = 0 := fun j => by
    have := Finset.gcd_eq_zero_iff.1 h0 j (Finset.mem_univ j)
    exact this
  simp [evalC, Int.natAbs_eq_zero.1 (this _)]

lemma oddPart_pos {g : ℕ} (hg : 0 < g) : 0 < oddPart g :=
  Nat.div_pos (Nat.le_of_dvd hg pow_padicValNat_dvd) (by positivity)

lemma oddPart_dvd (g : ℕ) : oddPart g ∣ g := Nat.div_dvd_of_dvd pow_padicValNat_dvd

lemma oddPart_odd {g : ℕ} (hg : 0 < g) : Odd (oddPart g) := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  rw [← Nat.not_even_iff_odd, even_iff_two_dvd]
  intro h
  obtain ⟨c, hc⟩ := h
  apply pow_succ_padicValNat_not_dvd (p := 2) hg.ne'
  have : g = 2 ^ padicValNat 2 g * oddPart g := (Nat.mul_div_cancel' pow_padicValNat_dvd).symm
  exact ⟨c, by rw [pow_succ, mul_assoc, ← hc]; exact this⟩

lemma exists_split (P : Fin 5 → ℤ) :
    ∃ P' : Fin 5 → ℤ, P = oddPart (coeffGcd P) • P' := by
  apply exists_smul_of_dvd
  intro j
  rw [Int.natCast_dvd]
  exact (oddPart_dvd _).trans (Finset.gcd_dvd (Finset.mem_univ j))

lemma normSet_pos {C : ℕ} {Lam : Submodule ℤ (Fin 5 → ℤ)} {n : ℕ} (hn : n ∈ normSet C Lam) :
    0 < n := by
  obtain ⟨P, -, hP, rfl⟩ := hn
  refine lt_of_lt_of_le ?_ (natAbs_evalC_le_normC C P)
  exact Int.natAbs_pos.2 hP

lemma mu_mem {C : ℕ} {Lam : Submodule ℤ (Fin 5 → ℤ)} (h : (normSet C Lam).Nonempty) :
    mu C Lam ∈ normSet C Lam := Nat.sInf_mem h

lemma margin_le {Lam : Submodule ℤ (Fin 5 → ℤ)} (N C : ℕ) {P : Fin 5 → ℤ} (hP : P ∈ Lam)
    (h : evalC C P ≠ 0) : margin N C P ≤ N - Real.logb 2 (mu C Lam) := by
  obtain ⟨P', hP'⟩ := exists_split P
  have hg := coeffGcd_pos h
  set d := oddPart (coeffGcd P) with hd
  have hdpos : 0 < d := oddPart_pos hg
  have hdodd : Odd d := oddPart_odd hg
  have hmem : P' ∈ oddSat Lam := ⟨d, hdpos, hdodd, by rw [← hP']; exact hP⟩
  have hev : evalC C P' ≠ 0 := by
    intro h0
    apply h
    rw [hP', evalC_smul, h0, mul_zero]
  have hn : normC C P' ∈ normSet C Lam := ⟨P', hmem, hev, rfl⟩
  have hmu : mu C Lam ≤ normC C P' := Nat.sInf_le hn
  have hpos := normSet_pos hn
  have hmupos : 0 < mu C Lam := normSet_pos (mu_mem ⟨_, hn⟩)
  have hnorm : (normC C P : ℝ) = d * normC C P' := by
    rw [hP', normC_smul]; push_cast; rfl
  unfold margin
  rw [hnorm, Real.logb_mul (by positivity) (by positivity)]
  have : Real.logb 2 (mu C Lam) ≤ Real.logb 2 (normC C P') :=
    Real.logb_le_logb_of_le (by norm_num) (by exact_mod_cast hmupos) (by exact_mod_cast hmu)
  linarith

lemma oddPart_gcd_minimizer {Lam : Submodule ℤ (Fin 5 → ℤ)} {C : ℕ} {P : Fin 5 → ℤ}
    (hP : P ∈ oddSat Lam) (hev : evalC C P ≠ 0) (hn : normC C P = mu C Lam) :
    oddPart (coeffGcd P) = 1 := by
  obtain ⟨P', hP'⟩ := exists_split P
  obtain ⟨m, hm0, hmo, hm⟩ := hP
  have hg := coeffGcd_pos hev
  set q := oddPart (coeffGcd P) with hq
  have hqpos : 0 < q := oddPart_pos hg
  have hqodd : Odd q := oddPart_odd hg
  have hmem : P' ∈ oddSat Lam :=
    ⟨m * q, Nat.mul_pos hm0 hqpos, hmo.mul hqodd, by
      rw [mul_smul, ← hP']; exact hm⟩
  have hev' : evalC C P' ≠ 0 := by
    intro h0
    apply hev
    rw [hP', evalC_smul, h0, mul_zero]
  have hn' : normC C P' ∈ normSet C Lam := ⟨P', hmem, hev', rfl⟩
  have hmu : mu C Lam ≤ normC C P' := Nat.sInf_le hn'
  have hpos := normSet_pos hn'
  have hnorm : normC C P = q * normC C P' := by rw [hP', normC_smul]
  by_contra hne
  have : 2 ≤ q := by omega
  have : 2 * normC C P' ≤ q * normC C P' := Nat.mul_le_mul_right _ this
  omega

lemma part_one {K : Type} [AddCommGroup K] (J : K →ₗ[ℤ] (Fin 5 → ℤ)) (N C : ℕ)
    (hex : ∃ v, evalC C (J v) ≠ 0) :
    IsLeast (normSet C (LinearMap.range J)) (mu C (LinearMap.range J)) ∧
      IsGreatest (marginSet J N C) (N - Real.logb 2 (mu C (LinearMap.range J))) := by
  obtain ⟨v0, hv0⟩ := hex
  have hne : (normSet C (LinearMap.range J)).Nonempty :=
    ⟨normC C (J v0), J v0, ⟨1, one_pos, odd_one, by rw [one_smul]; exact ⟨v0, rfl⟩⟩, hv0, rfl⟩
  refine ⟨⟨mu_mem hne, fun n hn => Nat.sInf_le hn⟩, ?_, ?_⟩
  · obtain ⟨P, hPodd, hPev, hPn⟩ := mu_mem hne
    obtain ⟨m, hm0, hmo, ⟨v, hv⟩⟩ := hPodd
    have hmu := normSet_pos (mu_mem hne)
    have h1 := oddPart_gcd_minimizer ⟨m, hm0, hmo, LinearMap.mem_range.2 ⟨v, hv⟩⟩ hPev hPn
    refine ⟨v, ?_, ?_⟩
    · rw [hv, evalC_smul]
      exact mul_ne_zero (by exact_mod_cast hm0.ne') hPev
    · unfold margin
      rw [hv, coeffGcd_smul, oddPart_mul_odd hmo, h1, normC_smul, hPn]
      have hm' : (m : ℝ) ≠ 0 := by exact_mod_cast hm0.ne'
      have hmu' : (mu C (LinearMap.range J) : ℝ) ≠ 0 := by exact_mod_cast hmu.ne'
      push_cast
      rw [Real.logb_mul hm' hmu']
      ring_nf
  · rintro t ⟨v, hv, rfl⟩
    exact margin_le N C ⟨v, rfl⟩ hv

lemma not_margin_pos (N C : ℕ) {P : Fin 5 → ℤ} (hev : evalC C P ≠ 0)
    (hdiv : (2 : ℤ) ^ N ∣ evalC C P) : ¬ 0 < margin N C P := by
  obtain ⟨P', hP'⟩ := exists_split P
  have hg := coeffGcd_pos hev
  set d := oddPart (coeffGcd P) with hd
  have hdpos : 0 < d := oddPart_pos hg
  have hdodd : Odd d := oddPart_odd hg
  have hdd : (d : ℤ) ∣ evalC C P := ⟨evalC C P', by rw [hP', evalC_smul]⟩
  have hcop : IsCoprime ((2 : ℤ) ^ N) (d : ℤ) := by
    have : Nat.Coprime (2 ^ N) d := Nat.Coprime.pow_left N (Nat.coprime_two_left.2 hdodd)
    exact_mod_cast Nat.isCoprime_iff_coprime.2 this
  have hmul : (2 : ℤ) ^ N * d ∣ evalC C P := hcop.mul_dvd hdiv hdd
  have hle : 2 ^ N * d ≤ normC C P := by
    refine le_trans (Nat.le_of_dvd (Int.natAbs_pos.2 hev) ?_) (natAbs_evalC_le_normC C P)
    have := Int.natAbs_dvd_natAbs.2 hmul
    simpa [Int.natAbs_mul, Int.natAbs_pow] using this
  intro hpos
  have hnpos : 0 < normC C P := lt_of_lt_of_le (by positivity) hle
  have hlog : Real.logb 2 (normC C P) < Real.logb 2 ((2 : ℝ) ^ N * d) := by
    rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
    unfold margin at hpos
    linarith
  rw [Real.logb_lt_logb_iff (by norm_num) (by exact_mod_cast hnpos) (by positivity)] at hlog
  have : normC C P < 2 ^ N * d := by exact_mod_cast hlog
  omega

lemma index_ne_zero {K : Type} [AddCommGroup K] [Module.Free ℤ K] [Module.Finite ℤ K]
    (J : K →ₗ[ℤ] (Fin 5 → ℤ)) (h : Module.finrank ℤ (LinearMap.range J) = 5) :
    (LinearMap.range J).toAddSubgroup.index ≠ 0 := by
  have hfin : Finite ((Fin 5 → ℤ) ⧸ LinearMap.range J) :=
    Submodule.finiteQuotientOfFreeOfRankEq _ (by simpa using h)
  exact @AddSubgroup.index_ne_zero_of_finite _ _ (LinearMap.range J).toAddSubgroup hfin

lemma oddSat_eq {Lam : Submodule ℤ (Fin 5 → ℤ)} (hidx : Lam.toAddSubgroup.index ≠ 0) :
    oddSat Lam = {P | ∃ Q ∈ Lam, ∃ R : Fin 5 → ℤ,
      P = Q + 2 ^ padicValNat 2 Lam.toAddSubgroup.index • R} := by
  set n := Lam.toAddSubgroup.index with hn
  ext P
  constructor
  · rintro ⟨m, hm0, hmo, hm⟩
    have hcop : IsCoprime (m : ℤ) ((2 : ℤ) ^ padicValNat 2 n) := by
      have : Nat.Coprime m (2 ^ padicValNat 2 n) :=
        Nat.Coprime.pow_right _ (Nat.coprime_two_right.2 hmo)
      exact_mod_cast Nat.isCoprime_iff_coprime.2 this
    obtain ⟨a, b, hab⟩ := hcop
    refine ⟨a • (m • P), Lam.smul_mem a hm, b • P, ?_⟩
    ext j
    simp
    linear_combination (-(P j)) * hab
  · rintro ⟨Q, hQ, R, rfl⟩
    have hu : n = 2 ^ padicValNat 2 n * oddPart n := (Nat.mul_div_cancel' pow_padicValNat_dvd).symm
    refine ⟨oddPart n, oddPart_pos (Nat.pos_of_ne_zero hidx), oddPart_odd (Nat.pos_of_ne_zero hidx), ?_⟩
    have h1 : oddPart n • Q ∈ Lam := Lam.smul_mem _ hQ
    have h2 : n • R ∈ Lam := Lam.toAddSubgroup.nsmul_index_mem R
    have : oddPart n • (Q + 2 ^ padicValNat 2 n • R) = oddPart n • Q + n • R := by
      rw [smul_add, smul_smul, mul_comm, ← hu]
    rw [this]
    exact Lam.add_mem h1 h2

theorem claim : statement := by
  intro K _ _ _ J C _ N hex
  refine ⟨part_one J N C hex, fun h => oddSat_eq (index_ne_zero J h), ?_⟩
  intro hdiv v hv
  exact not_margin_pos N C hv (hdiv v)

end Collatz.L12222
