/-
Collatz/G1Tower/L12290_NativeImageJetCokernel/Proof.lean -- proof of claim L12290.

Wiki claim: wiki/theory/g1_tower/L12290_native_image_jet_cokernel (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Exactness at the same contact order: `E_n` maps `U_n` onto `B`
  (`map_U_evalMap`), its kernel on `U_n` is `(3z-2) U_(n-1)` by the
  Gauss-lemma division of a polynomial with the root `2/3`
  (`exists_mul_of_root`, `U_inf_ker_evalMap`), hence the zero-image
  kernel is `(3z-2) K_(n-1,N)` (`K_inf_ker_evalMap`), using that
  multiplication of jets by `3z-2` is injective (`mulJet_injective`).
* The isomorphism `B/E_n(K) ≅ T_N(U_n)/((3z-2) T_N(U_(n-1)))` is the
  two-sided quotient of `U_n` by `ker E_n ⊔ ker T_N`
  (`exists_quotEquiv`, `nativeIso_proof`).
* Rank-nullity over `ℤ` gives the rank formula (`nativeRank_eq`);
  rank five forces equal nested jet ranks, hence a multiple of every
  `z^a` lies in `T_N(U_(n-1))` by the shift `U_(n-1) → U_n`
  (`finrank_TU_eq_card`).
* The determinant: indices multiply (`relIndex_mul_index`), the
  injective jet multiplication has determinant `(-2)^N`
  (`det_mulJet`, `index_range_mulJet`), and `[ℤ^5 : B] = 3^4`
  (`index_bTarget`) (`nativeDet_proof`).
* The literal example: the orbit coefficients below `z^14` are computed
  stepwise (`orbitState_*`, `orbitCoeff_*`), the powers of the series
  by the convolution table `pw`, and the five generators of the image
  are explicit kernel vectors (`qData`, checked by `decide +kernel`).
  The image is contained in the lattice `Lat` by two integer
  certificates (`cert_c1`, `cert_c2`: an integer combination of the jet
  coordinates plus a multiple of the modulus equals the congruence
  form), so `EK = Lat` (`EK_eq_Lat`). The two indices `[ℤ^5 : Lat]` and
  `[ℤ^5 : M]` are read off from surjections onto finite products of
  `ZMod`s (`index_Lat`, `index_valueLattice`), giving relative index
  `75` (`relIndex_EK`) and the exact value gcd (`map_valueForm_EK`).
-/
import Collatz.G1Tower.L12290_NativeImageJetCokernel.Statement

open Polynomial

namespace Collatz.L12290

noncomputable section

/-! ### Basic formulas -/

lemma mem_U {m : ℕ} {Q : Fin 5 → ℤ[X]} :
    Q ∈ U m ↔ ∀ j : Fin 5, Q j ∈ Polynomial.degreeLT ℤ (if j = 0 then m else m - 1) := by
  simp [U, Submodule.mem_pi]

lemma jet_apply (F : PowerSeries ℤ) (N : ℕ) (Q : Fin 5 → ℤ[X]) (a : Fin N) :
    jet F N Q a =
      PowerSeries.coeff (a : ℕ) (∑ j : Fin 5, (Q j : PowerSeries ℤ) * F ^ (j : ℕ)) := by
  simp [jet, map_sum]

lemma mulJet_apply (N : ℕ) (v : Fin N → ℤ) (a : Fin N) :
    mulJet N v a =
      (if h : 1 ≤ (a : ℕ) then 3 * v ⟨(a : ℕ) - 1, by omega⟩ else 0) - 2 * v a := by
  unfold mulJet
  by_cases h : 1 ≤ (a : ℕ) <;> simp [h]

lemma mulC_apply (Q : Fin 5 → ℤ[X]) (j : Fin 5) : mulC Q j = ((3 : ℤ[X]) * X - 2) * Q j := by
  simp [mulC]

lemma evalMap_apply (n : ℕ) (Q : Fin 5 → ℤ[X]) (j : Fin 5) :
    evalMap n Q j = ∑ k ∈ Finset.range n, ((2 : ℤ) ^ k * 3 ^ (n - 1 - k)) * (Q j).coeff k := by
  simp [evalMap]

lemma coe_ofNat_ps (k : ℕ) [k.AtLeastTwo] :
    (((OfNat.ofNat k : ℤ[X])) : PowerSeries ℤ) = OfNat.ofNat k := by
  have := map_ofNat (Polynomial.coeToPowerSeries.ringHom (R := ℤ)) k
  simpa using this

lemma jet_mulC (F : PowerSeries ℤ) (N : ℕ) (Q : Fin 5 → ℤ[X]) :
    jet F N (mulC Q) = mulJet N (jet F N Q) := by
  ext a
  rw [jet_apply, mulJet_apply]
  set S : PowerSeries ℤ := ∑ j : Fin 5, (Q j : PowerSeries ℤ) * F ^ (j : ℕ) with hS
  have h1 : (∑ j : Fin 5, ((mulC Q j : ℤ[X]) : PowerSeries ℤ) * F ^ (j : ℕ)) =
      (3 * PowerSeries.X - 2) * S := by
    rw [hS, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [mulC_apply]
    push_cast
    rw [coe_ofNat_ps 3, coe_ofNat_ps 2]
    ring
  rw [h1, sub_mul, map_sub]
  have h2 : ∀ b : ℕ, PowerSeries.coeff b (3 * PowerSeries.X * S) =
      if 1 ≤ b then 3 * PowerSeries.coeff (b - 1) S else 0 := by
    intro b
    rcases b with _ | b
    · simp
    · rw [mul_assoc, show (3 : PowerSeries ℤ) = PowerSeries.C 3 by simp, PowerSeries.coeff_C_mul]
      simp [PowerSeries.coeff_succ_X_mul]
  have h3 : PowerSeries.coeff (a : ℕ) (2 * S) = 2 * PowerSeries.coeff (a : ℕ) S := by
    rw [show (2 : PowerSeries ℤ) = PowerSeries.C 2 by simp, PowerSeries.coeff_C_mul]
  have e : ∀ b : Fin N, jet F N Q b = PowerSeries.coeff (b : ℕ) S := fun b => jet_apply F N Q b
  rw [h3, h2, e a]
  by_cases h : 1 ≤ (a : ℕ)
  · simp [h, e]
  · simp [h]

/-! ### Multiplication by `3z - 2` -/

lemma mulJet_injective (N : ℕ) : Function.Injective (mulJet N) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro v hv
  have key : ∀ a : ℕ, ∀ h : a < N, v ⟨a, h⟩ = 0 := by
    intro a
    induction a with
    | zero =>
      intro h
      have := congrFun hv ⟨0, h⟩
      rw [mulJet_apply] at this
      simp at this
      simpa using this
    | succ a ih =>
      intro h
      have := congrFun hv ⟨a + 1, h⟩
      rw [mulJet_apply] at this
      have h0 := ih (by omega)
      simp [h0] at this
      simpa using this
  ext a
  exact key a.1 a.2

lemma degree_three_X_sub_two : ((3 : ℤ[X]) * X - 2).degree = 1 := by
  have : ((3 : ℤ[X]) * X - 2) = C 3 * X + C (-2) := by simp [sub_eq_add_neg]
  rw [this]
  exact Polynomial.degree_linear (by norm_num)

lemma three_X_sub_two_ne : ((3 : ℤ[X]) * X - 2) ≠ 0 := by
  intro h
  have := degree_three_X_sub_two
  rw [h] at this
  simp at this

lemma mulC_injective : Function.Injective mulC := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro Q hQ
  ext j k
  have := congrFun hQ j
  rw [mulC_apply] at this
  have h2 := (mul_eq_zero.mp this).resolve_left three_X_sub_two_ne
  simp [h2]

lemma mulC_mem_degreeLT {p : ℤ[X]} {k : ℕ} (hp : p ∈ Polynomial.degreeLT ℤ k) :
    ((3 : ℤ[X]) * X - 2) * p ∈ Polynomial.degreeLT ℤ (k + 1) := by
  rw [Polynomial.mem_degreeLT] at *
  by_cases h0 : p = 0
  · simp [h0]
  rw [Polynomial.degree_mul, degree_three_X_sub_two]
  rw [Polynomial.degree_eq_natDegree h0] at hp ⊢
  have : p.natDegree < k := by exact_mod_cast hp
  have : 1 + p.natDegree < k + 1 := by omega
  exact_mod_cast (by omega : 1 + p.natDegree < k + 1)

lemma mulC_mem_U {m : ℕ} (hm : 1 ≤ m) {Q : Fin 5 → ℤ[X]} (hQ : Q ∈ U m) : mulC Q ∈ U (m + 1) := by
  rw [mem_U] at hQ ⊢
  intro j
  rw [mulC_apply]
  have h := hQ j
  by_cases hj : j = 0
  · simp only [hj, ite_true] at h ⊢
    exact mulC_mem_degreeLT h
  · simp only [hj, ite_false] at h ⊢
    have := mulC_mem_degreeLT h
    rwa [show m - 1 + 1 = m + 1 - 1 by omega] at this

lemma mem_degreeLT_of_mul {r : ℤ[X]} {k : ℕ} (hk : 1 ≤ k)
    (h : ((3 : ℤ[X]) * X - 2) * r ∈ Polynomial.degreeLT ℤ k) : r ∈ Polynomial.degreeLT ℤ (k - 1) := by
  rw [Polynomial.mem_degreeLT] at *
  by_cases h0 : r = 0
  · simp [h0]
  rw [Polynomial.degree_mul, degree_three_X_sub_two, Polynomial.degree_eq_natDegree h0] at h
  rw [Polynomial.degree_eq_natDegree h0]
  have : 1 + r.natDegree < k := by exact_mod_cast h
  exact_mod_cast (by omega : r.natDegree < k - 1)

/-! ### The evaluation map `E_n` -/

lemma evalMap_cast {n : ℕ} (hn : 0 < n) {p : ℤ[X]} (hp : p ∈ Polynomial.degreeLT ℤ n) :
    (((∑ k ∈ Finset.range n, ((2 : ℤ) ^ k * 3 ^ (n - 1 - k)) * p.coeff k : ℤ)) : ℚ) =
      3 ^ (n - 1) * (p.map (Int.castRingHom ℚ)).eval (2 / 3) := by
  have hdeg : (p.map (Int.castRingHom ℚ)).natDegree < n := by
    rw [Polynomial.mem_degreeLT] at hp
    refine lt_of_le_of_lt (Polynomial.natDegree_map_le) ?_
    by_cases h0 : p = 0
    · simp [h0, hn]
    rw [Polynomial.degree_eq_natDegree h0] at hp
    exact_mod_cast hp
  rw [Polynomial.eval_eq_sum_range' hdeg, Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl fun k hk => ?_
  have hk' : k ≤ n - 1 := by have := Finset.mem_range.mp hk; omega
  rw [Polynomial.coeff_map, div_pow]
  have : (3 : ℚ) ^ (n - 1) = 3 ^ (n - 1 - k) * 3 ^ k := by rw [← pow_add]; congr 1; omega
  rw [this]
  simp only [eq_intCast]
  field_simp

lemma exists_mul_of_root (p : ℤ[X]) (h : (p.map (Int.castRingHom ℚ)).eval (2 / 3) = 0) :
    ∃ r : ℤ[X], p = ((3 : ℤ[X]) * X - 2) * r := by
  have hprim : ((3 : ℤ[X]) * X - 2).IsPrimitive := by
    intro r hr
    have e : ((3 : ℤ[X]) * X - 2) = C 3 * X + C (-2) := by simp [sub_eq_add_neg]
    rw [e, Polynomial.C_dvd_iff_dvd_coeff] at hr
    have h1 := hr 1
    have h0 := hr 0
    simp at h1 h0
    have : r ∣ (1 : ℤ) := by
      have h3 : r ∣ 3 := by simpa using h1
      have h2 : r ∣ 2 := by simpa using h0
      have := dvd_sub h3 h2
      norm_num at this
      exact this
    exact isUnit_of_dvd_one this
  have hdvd : ((3 : ℤ[X]) * X - 2).map (algebraMap ℤ ℚ) ∣ p.map (algebraMap ℤ ℚ) := by
    have h1 : (X - C (2 / 3 : ℚ)) ∣ p.map (Int.castRingHom ℚ) := Polynomial.dvd_iff_isRoot.mpr h
    have h2 : ((3 : ℤ[X]) * X - 2).map (algebraMap ℤ ℚ) = C 3 * (X - C (2 / 3 : ℚ)) := by
      simp only [Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_ofNat,
        Polynomial.map_X, mul_sub, ← C_mul]
      congr 1
      have : (3 : ℚ) * (2 / 3) = 2 := by norm_num
      rw [this]
      exact (map_ofNat C 2).symm
    rw [h2]
    simpa using dvd_mul_of_dvd_right h1 (C (3 : ℚ))
  exact hprim.dvd_of_fraction_map_dvd_fraction_map (K := ℚ) hdvd

lemma mem_degreeLT_of_mem_U {n : ℕ} {Q : Fin 5 → ℤ[X]} (hQ : Q ∈ U n) (j : Fin 5) :
    Q j ∈ Polynomial.degreeLT ℤ n := by
  rw [mem_U] at hQ
  have h := hQ j
  by_cases hj : j = 0
  · simpa [hj] using h
  · simp only [hj, ite_false] at h
    exact Polynomial.degreeLT_mono (by omega) h

lemma evalMap_cast_U {n : ℕ} (hn : 0 < n) {Q : Fin 5 → ℤ[X]} (hQ : Q ∈ U n) (j : Fin 5) :
    ((evalMap n Q j : ℤ) : ℚ) = 3 ^ (n - 1) * ((Q j).map (Int.castRingHom ℚ)).eval (2 / 3) := by
  rw [evalMap_apply]
  exact evalMap_cast hn (mem_degreeLT_of_mem_U hQ j)

lemma evalMap_mulC {n : ℕ} (hn : 2 ≤ n) {Q : Fin 5 → ℤ[X]} (hQ : Q ∈ U (n - 1)) :
    evalMap n (mulC Q) = 0 := by
  have hU : mulC Q ∈ U n := by
    have := mulC_mem_U (by omega) hQ
    rwa [show n - 1 + 1 = n by omega] at this
  ext j
  have h := evalMap_cast_U (by omega) hU j
  rw [mulC_apply] at h
  have h' : ((evalMap n (mulC Q) j : ℤ) : ℚ) = 0 := by
    rw [h]
    simp
    norm_num
  exact_mod_cast h'

lemma U_inf_ker_evalMap {n : ℕ} (hn : 3 ≤ n) :
    U n ⊓ LinearMap.ker (evalMap n) = Submodule.map mulC (U (n - 1)) := by
  ext Q
  constructor
  · rintro ⟨hU, hker⟩
    have hker' : evalMap n Q = 0 := hker
    have hroot : ∀ j : Fin 5, ((Q j).map (Int.castRingHom ℚ)).eval (2 / 3) = 0 := by
      intro j
      have h := evalMap_cast_U (by omega) hU j
      rw [hker'] at h
      simp at h
      exact h
    choose r hr using fun j => exists_mul_of_root (Q j) (hroot j)
    refine ⟨r, ?_, ?_⟩
    · show r ∈ U (n - 1)
      rw [mem_U]
      intro j
      have h := (mem_U.mp hU) j
      rw [hr j] at h
      by_cases hj : j = 0
      · simp only [hj, ite_true] at h ⊢
        exact mem_degreeLT_of_mul (by omega) h
      · simp only [hj, ite_false] at h ⊢
        exact mem_degreeLT_of_mul (by omega) h
    · ext j : 1
      rw [mulC_apply]
      exact (hr j).symm
  · rintro ⟨R, hR, rfl⟩
    refine ⟨?_, evalMap_mulC (by omega) hR⟩
    have := mulC_mem_U (by omega) hR
    rwa [show n - 1 + 1 = n by omega] at this

lemma K_inf_ker_evalMap (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n) :
    K F N n ⊓ LinearMap.ker (evalMap n) = Submodule.map mulC (K F N (n - 1)) := by
  ext Q
  constructor
  · rintro ⟨⟨hU, hT⟩, hE⟩
    have : Q ∈ U n ⊓ LinearMap.ker (evalMap n) := ⟨hU, hE⟩
    rw [U_inf_ker_evalMap hn] at this
    obtain ⟨R, hR, rfl⟩ := this
    refine ⟨R, ⟨hR, ?_⟩, rfl⟩
    have h0 : jet F N (mulC R) = 0 := hT
    rw [jet_mulC] at h0
    exact mulJet_injective N (by rw [h0, map_zero])
  · rintro ⟨R, ⟨hR, hT⟩, rfl⟩
    have hT' : jet F N R = 0 := hT
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · have := mulC_mem_U (by omega) hR
      rwa [show n - 1 + 1 = n by omega] at this
    · show jet F N (mulC R) = 0
      rw [jet_mulC, hT', map_zero]
    · exact evalMap_mulC (by omega) hR

/-! ### The image of `E_n` is `B` -/

lemma mem_bTarget {v : Fin 5 → ℤ} : v ∈ bTarget ↔ ∀ j : Fin 5, j ≠ 0 → (3 : ℤ) ∣ v j := by
  simp only [bTarget, Submodule.mem_pi, Set.mem_univ, true_implies]
  refine forall_congr' fun j => ?_
  by_cases hj : j = 0
  · simp [hj]
  · simp only [hj, ite_false, ne_eq, not_false_eq_true, true_implies]
    rw [Submodule.mem_span_singleton]
    constructor
    · rintro ⟨c, hc⟩
      exact ⟨c, by rw [← hc]; ring⟩
    · rintro ⟨c, hc⟩
      exact ⟨c, by rw [hc]; ring⟩

lemma evalMap_mem_bTarget {n : ℕ} (hn : 2 ≤ n) {Q : Fin 5 → ℤ[X]} (hQ : Q ∈ U n) :
    evalMap n Q ∈ bTarget := by
  rw [mem_bTarget]
  intro j hj
  rw [evalMap_apply]
  refine Finset.dvd_sum fun k hk => ?_
  have hk' := Finset.mem_range.mp hk
  have hQj := (mem_U.mp hQ) j
  simp only [hj, ite_false] at hQj
  by_cases hkn : k = n - 1
  · have : (Q j).coeff k = 0 := by
      refine Polynomial.coeff_eq_zero_of_degree_lt ?_
      rw [Polynomial.mem_degreeLT] at hQj
      refine lt_of_lt_of_le hQj ?_
      exact_mod_cast (by omega : n - 1 ≤ k)
    rw [this, mul_zero]
    exact dvd_zero _
  · have h3 : (3 : ℤ) ∣ 3 ^ (n - 1 - k) := dvd_pow_self 3 (by omega)
    exact Dvd.dvd.mul_right (Dvd.dvd.mul_left h3 _) _

lemma exists_poly_value (a : ℕ) :
    ∃ P : ℤ[X], P ∈ Polynomial.degreeLT ℤ (a + 1) ∧
      ∑ k ∈ Finset.range (a + 1), ((2 : ℤ) ^ k * 3 ^ (a - k)) * P.coeff k = 1 := by
  have hc : IsCoprime ((3 : ℤ) ^ a) ((2 : ℤ) ^ a) :=
    IsCoprime.pow (by norm_num [Int.isCoprime_iff_gcd_eq_one])
  obtain ⟨u, v, huv⟩ := hc
  refine ⟨C u + C v * X ^ a, ?_, ?_⟩
  · rw [Polynomial.mem_degreeLT]
    refine lt_of_le_of_lt (Polynomial.degree_add_le _ _) (max_lt ?_ ?_)
    · exact lt_of_le_of_lt Polynomial.degree_C_le (by exact_mod_cast Nat.succ_pos a)
    · refine lt_of_le_of_lt (Polynomial.degree_C_mul_X_pow_le a v) ?_
      exact_mod_cast Nat.lt_succ_self a
  · have h0 : ∀ k : ℕ, (C u + C v * X ^ a).coeff k =
        (if k = 0 then u else 0) + (if k = a then v else 0) := by
      intro k
      simp only [Polynomial.coeff_add, Polynomial.coeff_C, Polynomial.coeff_C_mul,
        Polynomial.coeff_X_pow]
      simp
    simp only [h0, mul_add, Finset.sum_add_distrib, mul_ite, mul_zero, Finset.sum_ite_eq',
      Finset.mem_range]
    simp
    rw [← huv]
    ring

lemma bTarget_le_map {n : ℕ} (hn : 3 ≤ n) : bTarget ≤ Submodule.map (evalMap n) (U n) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hn
  intro v hv
  rw [mem_bTarget] at hv
  obtain ⟨P0, hP0, hP0v⟩ := exists_poly_value (3 + k - 1)
  obtain ⟨P1, hP1, hP1v⟩ := exists_poly_value (k + 1)
  rw [show 3 + k - 1 + 1 = 3 + k by omega] at hP0 hP0v
  rw [show k + 1 + 1 = 3 + k - 1 by omega] at hP1
  refine ⟨fun j => if j = 0 then v 0 • P0 else (v j / 3) • P1, ?_, ?_⟩
  · show _ ∈ U (3 + k)
    rw [mem_U]
    intro j
    by_cases hj : j = 0
    · simp only [hj, ite_true]
      exact Submodule.smul_mem _ _ hP0
    · simp only [hj, ite_false]
      exact Submodule.smul_mem _ _ hP1
  · ext j
    rw [evalMap_apply]
    by_cases hj : j = 0
    · simp only [hj, ite_true]
      have e : ∑ x ∈ Finset.range (3 + k), ((2 : ℤ) ^ x * 3 ^ (3 + k - 1 - x)) *
            (v 0 • P0).coeff x =
          v 0 * ∑ x ∈ Finset.range (3 + k), ((2 : ℤ) ^ x * 3 ^ (3 + k - 1 - x)) * P0.coeff x := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun x _ => ?_
        simp
        ring
      rw [e, hP0v, mul_one]
    · simp only [hj, ite_false]
      have hdiv := hv j hj
      rw [show 3 + k = (k + 2) + 1 by omega, Finset.sum_range_succ]
      have htop : (((v j / 3) • P1).coeff (k + 2)) = 0 := by
        rw [Polynomial.coeff_smul]
        have : P1.coeff (k + 2) = 0 := by
          refine Polynomial.coeff_eq_zero_of_degree_lt ?_
          rw [Polynomial.mem_degreeLT] at hP1
          refine lt_of_lt_of_le hP1 ?_
          exact_mod_cast (by omega : 3 + k - 1 ≤ k + 2)
        rw [this, smul_zero]
      rw [htop, mul_zero, add_zero]
      have e : ∑ x ∈ Finset.range (k + 2), ((2 : ℤ) ^ x * 3 ^ (k + 2 + 1 - 1 - x)) *
            ((v j / 3) • P1).coeff x =
          3 * (v j / 3) * ∑ x ∈ Finset.range (k + 1 + 1),
            ((2 : ℤ) ^ x * 3 ^ (k + 1 - x)) * P1.coeff x := by
        rw [mul_assoc, Finset.mul_sum, Finset.mul_sum]
        refine Finset.sum_congr rfl fun x hx => ?_
        have hx' := Finset.mem_range.mp hx
        rw [show k + 2 + 1 - 1 - x = (k + 1 - x) + 1 by omega]
        simp [pow_succ]
        ring
      rw [e, hP1v, mul_one]
      exact Int.mul_ediv_cancel' hdiv

lemma map_U_evalMap {n : ℕ} (hn : 3 ≤ n) : Submodule.map (evalMap n) (U n) = bTarget := by
  refine le_antisymm ?_ (bTarget_le_map hn)
  rintro _ ⟨Q, hQ, rfl⟩
  exact evalMap_mem_bTarget (by omega) hQ

/-! ### The isomorphism of quotients -/

lemma exists_quotEquiv {R A X Y : Type*} [CommRing R] [AddCommGroup A] [AddCommGroup X]
    [AddCommGroup Y] [Module R A] [Module R X] [Module R Y] (f : A →ₗ[R] X) (g : A →ₗ[R] Y)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Nonempty ((X ⧸ Submodule.map f (LinearMap.ker g)) ≃ₗ[R]
      (Y ⧸ Submodule.map g (LinearMap.ker f))) := by
  let Φf : A →ₗ[R] X ⧸ Submodule.map f (LinearMap.ker g) :=
    (Submodule.mkQ (Submodule.map f (LinearMap.ker g))) ∘ₗ f
  let Φg : A →ₗ[R] Y ⧸ Submodule.map g (LinearMap.ker f) :=
    (Submodule.mkQ (Submodule.map g (LinearMap.ker f))) ∘ₗ g
  have hΦf : Function.Surjective Φf := (Submodule.mkQ_surjective _).comp hf
  have hΦg : Function.Surjective Φg := (Submodule.mkQ_surjective _).comp hg
  have kf : LinearMap.ker Φf = LinearMap.ker g ⊔ LinearMap.ker f := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ, Submodule.comap_map_eq]
  have kg : LinearMap.ker Φg = LinearMap.ker f ⊔ LinearMap.ker g := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ, Submodule.comap_map_eq]
  exact ⟨(Φf.quotKerEquivOfSurjective hΦf).symm.trans
    ((Submodule.quotEquivOfEq _ _ (kf.trans (sup_comm _ _) |>.trans kg.symm)).trans
      (Φg.quotKerEquivOfSurjective hΦg))⟩

lemma nativeIso_proof (F : PowerSeries ℤ) (N n : ℕ) (hn : 3 ≤ n) : nativeIso F N n := by
  let f : ↥(U n) →ₗ[ℤ] ↥bTarget :=
    ((evalMap n) ∘ₗ (U n).subtype).codRestrict bTarget
      fun u => evalMap_mem_bTarget (by omega) u.2
  let g : ↥(U n) →ₗ[ℤ] ↥(TU F N n) :=
    ((jet F N) ∘ₗ (U n).subtype).codRestrict (TU F N n)
      fun u => ⟨u.1, u.2, rfl⟩
  have hf : Function.Surjective f := by
    intro b
    have hb : (b : Fin 5 → ℤ) ∈ Submodule.map (evalMap n) (U n) := by
      rw [map_U_evalMap hn]; exact b.2
    obtain ⟨Q, hQ, hQb⟩ := hb
    exact ⟨⟨Q, hQ⟩, Subtype.ext hQb⟩
  have hg : Function.Surjective g := by
    intro y
    obtain ⟨Q, hQ, hQy⟩ := y.2
    exact ⟨⟨Q, hQ⟩, Subtype.ext hQy⟩
  obtain ⟨e⟩ := exists_quotEquiv (R := ℤ) f g hf hg
  have h1 : Submodule.map f (LinearMap.ker g) = (EK F N n).submoduleOf bTarget := by
    ext b
    constructor
    · rintro ⟨u, hu, rfl⟩
      refine ⟨u.1, ⟨u.2, ?_⟩, rfl⟩
      have : g u = 0 := hu
      have h := congrArg Subtype.val this
      exact h
    · rintro ⟨Q, ⟨hU, hT⟩, hQ⟩
      refine ⟨⟨Q, hU⟩, ?_, Subtype.ext hQ⟩
      exact Subtype.ext hT
  have h2 : Submodule.map g (LinearMap.ker f) =
      (Submodule.map (mulJet N) (TU F N (n - 1))).submoduleOf (TU F N n) := by
    ext y
    constructor
    · rintro ⟨u, hu, rfl⟩
      have hE : evalMap n u.1 = 0 := congrArg Subtype.val (show f u = 0 from hu)
      have : u.1 ∈ U n ⊓ LinearMap.ker (evalMap n) := ⟨u.2, hE⟩
      rw [U_inf_ker_evalMap hn] at this
      obtain ⟨R, hR, hRu⟩ := this
      refine ⟨jet F N R, ⟨R, hR, rfl⟩, ?_⟩
      show mulJet N (jet F N R) = jet F N u.1
      rw [← jet_mulC]
      exact congrArg _ hRu
    · rintro ⟨_, ⟨R, hR, rfl⟩, hy⟩
      have hU : mulC R ∈ U n := by
        have := mulC_mem_U (by omega) hR
        rwa [show n - 1 + 1 = n by omega] at this
      refine ⟨⟨mulC R, hU⟩, ?_, ?_⟩
      · exact Subtype.ext (evalMap_mulC (by omega) hR)
      · exact Subtype.ext (by
          have : (y : Fin N → ℤ) = mulJet N (jet F N R) := hy.symm
          rw [this, ← jet_mulC]
          rfl)
  rw [h1] at e
  rw [h2] at e
  exact ⟨e.toAddEquiv⟩

/-! ### Ranks -/

lemma U_mono {m m' : ℕ} (h : m ≤ m') : U m ≤ U m' := by
  intro Q hQ
  rw [mem_U] at hQ ⊢
  intro j
  refine Polynomial.degreeLT_mono ?_ (hQ j)
  split_ifs <;> omega

lemma fg_degreeLT (k : ℕ) : (Polynomial.degreeLT ℤ k).FG := by
  classical
  rw [Polynomial.degreeLT_eq_span_X_pow]
  exact Submodule.fg_span (Finset.finite_toSet _)

lemma fg_U (m : ℕ) : (U m).FG := Submodule.fg_pi fun _ => fg_degreeLT _

instance finite_U (m : ℕ) : Module.Finite ℤ (U m) := Module.Finite.iff_fg.mpr (fg_U m)

lemma finite_of_le {M : Type*} [AddCommGroup M] [Module ℤ M] {S S' : Submodule ℤ M}
    [Module.Finite ℤ S'] (h : S ≤ S') : Module.Finite ℤ S := by
  have : IsNoetherian ℤ S' := inferInstance
  exact Module.Finite.of_injective (Submodule.inclusion h : S →ₗ[ℤ] S')
    (Submodule.inclusion_injective h)

lemma finrank_map_add {R M M' : Type*} [CommRing R] [IsDomain R] [StrongRankCondition R]
    [AddCommGroup M] [Module R M] [AddCommGroup M'] [Module R M'] (f : M →ₗ[R] M')
    (S : Submodule R M) [Module.Finite R S] :
    Module.finrank R (S.map f) + Module.finrank R ↥(S ⊓ LinearMap.ker f) =
      Module.finrank R S := by
  let g := f.domRestrict S
  have h1 := (LinearMap.ker g).finrank_quotient_add_finrank
  rw [LinearEquiv.finrank_eq g.quotKerEquivRange, LinearMap.range_domRestrict] at h1
  have h2 : Module.finrank R (LinearMap.ker g) = Module.finrank R ↥(S ⊓ LinearMap.ker f) := by
    have e := Submodule.equivMapOfInjective S.subtype S.injective_subtype (LinearMap.ker g)
    rw [e.finrank_eq]
    have e2 : Submodule.map S.subtype (LinearMap.ker g) = S ⊓ LinearMap.ker f := by
      ext x
      constructor
      · rintro ⟨y, hy, rfl⟩
        exact ⟨y.2, hy⟩
      · rintro ⟨hx, hx'⟩
        exact ⟨⟨x, hx⟩, hx', rfl⟩
    rw [e2]
  rw [h2] at h1
  exact h1

lemma finrank_bTarget : Module.finrank ℤ bTarget = 5 := by
  apply le_antisymm
  · have := Submodule.finrank_le bTarget
    simpa using this
  · let c : (Fin 5 → ℤ) →ₗ[ℤ] (Fin 5 → ℤ) := (3 : ℤ) • LinearMap.id
    have hc : Function.Injective c := by
      intro v w h
      ext j
      have := congrFun h j
      simp [c] at this
      exact this
    have h1 := LinearMap.finrank_range_of_inj hc
    have h2 : LinearMap.range c ≤ bTarget := by
      rintro _ ⟨w, rfl⟩
      rw [mem_bTarget]
      intro j _
      simp [c]
    have := Submodule.finrank_mono h2
    rw [h1] at this
    simpa using this

lemma finrank_map_mulC (S : Submodule ℤ (Fin 5 → ℤ[X])) :
    Module.finrank ℤ (Submodule.map mulC S) = Module.finrank ℤ S :=
  (Submodule.equivMapOfInjective mulC mulC_injective S).finrank_eq.symm

lemma finrank_U_succ {n : ℕ} (hn : 3 ≤ n) :
    Module.finrank ℤ (U n) = Module.finrank ℤ (U (n - 1)) + 5 := by
  have h := finrank_map_add (evalMap n) (U n)
  rw [map_U_evalMap hn, U_inf_ker_evalMap hn, finrank_map_mulC, finrank_bTarget] at h
  omega

lemma finrank_TU_add_K (F : PowerSeries ℤ) (N m : ℕ) :
    Module.finrank ℤ (TU F N m) + Module.finrank ℤ (K F N m) = Module.finrank ℤ (U m) :=
  finrank_map_add (jet F N) (U m)

lemma finrank_EK_add (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n) :
    Module.finrank ℤ (EK F N n) + Module.finrank ℤ (K F N (n - 1)) =
      Module.finrank ℤ (K F N n) := by
  have : Module.Finite ℤ (K F N n) := finite_of_le (S' := U n) inf_le_left
  have h := finrank_map_add (evalMap n) (K F N n)
  rw [K_inf_ker_evalMap F N hn, finrank_map_mulC] at h
  exact h

lemma nativeRank_eq (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n) :
    (Module.finrank ℤ (EK F N n) : ℤ) =
      5 + Module.finrank ℤ (TU F N (n - 1)) - Module.finrank ℤ (TU F N n) := by
  have h1 := finrank_EK_add F N hn
  have h2 := finrank_TU_add_K F N n
  have h3 := finrank_TU_add_K F N (n - 1)
  have h4 := finrank_U_succ hn
  omega

lemma TU_mono (F : PowerSeries ℤ) (N n : ℕ) : TU F N (n - 1) ≤ TU F N n :=
  Submodule.map_mono (U_mono (Nat.sub_le n 1))

lemma finrank_le_card {N : ℕ} (S : Submodule ℤ (Fin N → ℤ)) : Module.finrank ℤ S ≤ N := by
  simpa using Submodule.finrank_le S

lemma torsion_of_finrank_eq {N : ℕ} {S S' : Submodule ℤ (Fin N → ℤ)} (h : S ≤ S')
    (hf : Module.finrank ℤ S = Module.finrank ℤ S') :
    ∀ x ∈ S', ∃ r : ℤ, r ≠ 0 ∧ r • x ∈ S := by
  intro x hx
  let N' : Submodule ℤ S' := S.comap S'.subtype
  have hN' : Module.finrank ℤ N' = Module.finrank ℤ S' := by
    rw [(Submodule.comapSubtypeEquivOfLe h).finrank_eq, hf]
  have hfin := Submodule.finiteQuotientOfFreeOfRankEq N' hN'
  have hfin' : Finite (S' ⧸ N'.toAddSubgroup) := hfin
  have hne : N'.toAddSubgroup.index ≠ 0 := AddSubgroup.index_ne_zero_of_finite
  refine ⟨(N'.toAddSubgroup.index : ℤ), by exact_mod_cast hne, ?_⟩
  have := AddSubgroup.nsmul_index_mem N'.toAddSubgroup (⟨x, hx⟩ : S')
  simpa [N'] using this

lemma jet_e0 (F : PowerSeries ℤ) (N : ℕ) (hN : 1 ≤ N) :
    jet F N (fun j => if j = 0 then 1 else 0) = Pi.single ⟨0, by omega⟩ 1 := by
  ext a
  rw [jet_apply]
  have : (∑ j : Fin 5, (((if j = 0 then 1 else 0 : ℤ[X]) : PowerSeries ℤ)) * F ^ (j : ℕ)) = 1 := by
    rw [Fin.sum_univ_succ]
    simp
  rw [this]
  by_cases ha : a = ⟨0, by omega⟩
  · subst ha
    simp
  · have : (a : ℕ) ≠ 0 := fun h => ha (Fin.ext h)
    simp [PowerSeries.coeff_one, this, ha]

lemma jet_Xmul (F : PowerSeries ℤ) (N : ℕ) (Q : Fin 5 → ℤ[X]) (b : Fin N) :
    jet F N (fun j => X * Q j) b =
      if h : 1 ≤ (b : ℕ) then jet F N Q ⟨(b : ℕ) - 1, by omega⟩ else 0 := by
  rw [jet_apply]
  have : (∑ j : Fin 5, (((X * Q j : ℤ[X]) : PowerSeries ℤ)) * F ^ (j : ℕ)) =
      PowerSeries.X * ∑ j : Fin 5, (Q j : PowerSeries ℤ) * F ^ (j : ℕ) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    push_cast
    ring
  rw [this]
  rcases b with ⟨_ | b, hb⟩
  · simp
  · simp [PowerSeries.coeff_succ_X_mul, jet_apply]

lemma jet_Xmul_single (F : PowerSeries ℤ) (N : ℕ) (Q : Fin 5 → ℤ[X]) (a : ℕ) (ha : a + 1 < N)
    (r : ℤ) (hQ : jet F N Q = r • Pi.single (⟨a, by omega⟩ : Fin N) (1 : ℤ)) :
    jet F N (fun j => X * Q j) = r • Pi.single (⟨a + 1, ha⟩ : Fin N) (1 : ℤ) := by
  funext b
  rw [jet_Xmul]
  by_cases h1 : 1 ≤ (b : ℕ)
  · simp only [h1, dite_true, hQ]
    simp only [Pi.smul_apply, Pi.single_apply, smul_eq_mul, Fin.ext_iff]
    have : ((b : ℕ) - 1 = a) ↔ ((b : ℕ) = a + 1) := by omega
    simp only [this]
  · simp only [h1, dite_false]
    simp only [Pi.smul_apply, Pi.single_apply, smul_eq_mul, Fin.ext_iff]
    have : ¬ ((b : ℕ) = a + 1) := by omega
    simp only [this, ite_false, mul_zero]

lemma X_mul_mem_U {m : ℕ} (hm : 1 ≤ m) {Q : Fin 5 → ℤ[X]} (hQ : Q ∈ U m) :
    (fun j => X * Q j) ∈ U (m + 1) := by
  rw [mem_U] at hQ ⊢
  intro j
  have h := hQ j
  rw [Polynomial.mem_degreeLT] at h ⊢
  by_cases h0 : Q j = 0
  · rw [h0, mul_zero, Polynomial.degree_zero]
    exact WithBot.bot_lt_coe _
  rw [Polynomial.degree_mul, Polynomial.degree_X]
  rw [Polynomial.degree_eq_natDegree h0] at h
  rw [Polynomial.degree_eq_natDegree h0]
  split_ifs at h ⊢ with hj
  · have : (Q j).natDegree < m := by exact_mod_cast h
    exact_mod_cast (by omega : 1 + (Q j).natDegree < m + 1)
  · have : (Q j).natDegree < m - 1 := by exact_mod_cast h
    exact_mod_cast (by omega : 1 + (Q j).natDegree < m + 1 - 1)

lemma finrank_TU_eq_card (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n) (hnN : n ≤ N)
    (h : Module.finrank ℤ (TU F N (n - 1)) = Module.finrank ℤ (TU F N n)) :
    Module.finrank ℤ (TU F N (n - 1)) = N := by
  have hN : 1 ≤ N := by omega
  have htors := torsion_of_finrank_eq (TU_mono F N n) h
  -- every basis vector has a multiple in `TU (n-1)`
  have hbasis : ∀ a : ℕ, ∀ ha : a < N, ∃ r : ℤ, r ≠ 0 ∧
      r • (Pi.single (⟨a, ha⟩ : Fin N) (1 : ℤ)) ∈ TU F N (n - 1) := by
    intro a
    induction a with
    | zero =>
      intro ha
      refine ⟨1, one_ne_zero, ?_⟩
      rw [one_smul]
      refine ⟨fun j => if j = 0 then 1 else 0, ?_, jet_e0 F N hN⟩
      show _ ∈ U (n - 1)
      rw [mem_U]
      intro j
      by_cases hj : j = 0
      · simp only [hj, ite_true]
        rw [Polynomial.mem_degreeLT]
        simp
        exact_mod_cast (by omega : 1 < n)
      · simp only [hj, ite_false]
        simp
    | succ a ih =>
      intro ha
      obtain ⟨r, hr, Q, hQ, hQr⟩ := ih (by omega)
      have hXU : (fun j => X * Q j) ∈ U n := by
        have := X_mul_mem_U (m := n - 1) (by omega) hQ
        rwa [show n - 1 + 1 = n by omega] at this
      have hmem : r • (Pi.single (⟨a + 1, ha⟩ : Fin N) (1 : ℤ)) ∈ TU F N n :=
        ⟨fun j => X * Q j, hXU, jet_Xmul_single F N Q a ha r hQr⟩
      obtain ⟨s, hs, hsm⟩ := htors _ hmem
      refine ⟨s * r, mul_ne_zero hs hr, ?_⟩
      rw [mul_smul]
      exact hsm
  -- hence every vector has a multiple in `TU (n-1)`
  let S := TU F N (n - 1)
  let T : Submodule ℤ (Fin N → ℤ) :=
    { carrier := {x | ∃ r : ℤ, r ≠ 0 ∧ r • x ∈ S}
      add_mem' := by
        rintro x y ⟨r, hr, hx⟩ ⟨s, hs, hy⟩
        refine ⟨r * s, mul_ne_zero hr hs, ?_⟩
        have : (r * s) • (x + y) = s • (r • x) + r • (s • y) := by
          module
        rw [this]
        exact S.add_mem (S.smul_mem _ hx) (S.smul_mem _ hy)
      zero_mem' := ⟨1, one_ne_zero, by simp⟩
      smul_mem' := by
        rintro c x ⟨r, hr, hx⟩
        refine ⟨r, hr, ?_⟩
        rw [smul_comm]
        exact S.smul_mem _ hx }
  have hT : T = ⊤ := by
    rw [eq_top_iff]
    intro x _
    rw [pi_eq_sum_univ x]
    refine T.sum_mem fun a _ => ?_
    have : (fun j => if a = j then (1 : ℤ) else 0) = Pi.single a 1 := by
      ext j
      simp [Pi.single_apply, eq_comm]
    simp only [this]
    refine T.smul_mem _ ?_
    exact hbasis a.1 a.2
  apply le_antisymm (finrank_le_card S)
  by_contra hlt
  push Not at hlt
  have hlt' : Module.finrank ℤ S < Module.finrank ℤ (Fin N → ℤ) := by simpa using hlt
  obtain ⟨m, hm⟩ := Submodule.exists_of_finrank_lt S hlt'
  have : m ∈ T := by rw [hT]; trivial
  obtain ⟨r, hr, hrm⟩ := this
  exact hm r hr hrm

lemma nativeRank_proof (F : PowerSeries ℤ) (N n : ℕ) (hn : 3 ≤ n) (hnN : n ≤ N) :
    nativeRank F N n := by
  refine ⟨nativeRank_eq F N hn, ?_⟩
  have heq := nativeRank_eq F N hn
  have hmono := Submodule.finrank_mono (TU_mono F N n)
  have hle := finrank_le_card (TU F N n)
  constructor
  · intro h5
    exact finrank_TU_eq_card F N hn hnN (by omega)
  · intro hN
    omega

/-! ### The determinant -/

lemma index_bTarget : bTarget.toAddSubgroup.index = 3 ^ 4 := by
  have : bTarget.toAddSubgroup = AddSubgroup.pi Set.univ
      (fun j : Fin 5 => if j = 0 then (⊤ : AddSubgroup ℤ) else (Submodule.span ℤ {(3 : ℤ)}).toAddSubgroup) := by
    ext v
    simp only [bTarget, Submodule.mem_toAddSubgroup, Submodule.mem_pi, AddSubgroup.mem_pi]
    refine forall_congr' fun j => ?_
    by_cases hj : j = 0 <;> simp [hj, Submodule.mem_span_singleton, AddSubgroup.mem_zmultiples_iff]
  rw [this, AddSubgroup.index_pi]
  simp [Fin.prod_univ_succ]

lemma mulJet_eq_toLin' (N : ℕ) :
    mulJet N = Matrix.toLin' (Matrix.of fun a b : Fin N =>
      if a = b then (-2 : ℤ) else if (a : ℕ) = b + 1 then 3 else 0) := by
  apply LinearMap.ext
  intro v
  ext a
  rw [mulJet_apply, Matrix.toLin'_apply, Matrix.mulVec, dotProduct]
  simp only [Matrix.of_apply]
  have h1 : ∀ b : Fin N, (if a = b then (-2 : ℤ) else if (a : ℕ) = b + 1 then 3 else 0) =
      (if a = b then -2 else 0) + (if (a : ℕ) = b + 1 then 3 else 0) := by
    intro b
    by_cases h : a = b
    · subst h
      simp
    · have : (a : ℕ) ≠ b := fun h' => h (Fin.ext h')
      simp [h]
  simp_rw [h1, add_mul, Finset.sum_add_distrib]
  simp only [ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
  by_cases h : 1 ≤ (a : ℕ)
  · simp only [h, ↓reduceDIte]
    rw [Finset.sum_eq_single (⟨(a : ℕ) - 1, by omega⟩ : Fin N)]
    · simp [h]
      omega
    · intro b _ hb
      have : ¬ ((a : ℕ) = b + 1) := by
        intro e
        apply hb
        ext
        simp
        omega
      simp [this]
    · simp
  · simp only [h, ↓reduceDIte]
    rw [Finset.sum_eq_zero]
    · ring
    · intro b _
      have : ¬ ((a : ℕ) = b + 1) := by omega
      simp [this]

lemma det_mulJet (N : ℕ) : LinearMap.det (mulJet N) = (-2) ^ N := by
  rw [mulJet_eq_toLin', LinearMap.det_toLin']
  rw [Matrix.det_of_isLowerTriangular]
  · simp
  · intro i j hij
    simp at hij
    have : i ≠ j := by intro h; subst h; omega
    have h2 : ¬ ((i : ℕ) = j + 1) := by omega
    simp [this, h2]

lemma index_range_mulJet (N : ℕ) : (LinearMap.range (mulJet N)).toAddSubgroup.index = 2 ^ N := by
  let e : (Fin N → ℤ) ≃+ LinearMap.range (mulJet N) :=
    (LinearEquiv.ofInjective (mulJet N) (mulJet_injective N)).toAddEquiv
  have h := Submodule.natAbs_det_equiv (LinearMap.range (mulJet N)) e
  have hcomp : (LinearMap.range (mulJet N)).subtype ∘ₗ AddMonoidHom.toIntLinearMap (e : (Fin N → ℤ) →+ LinearMap.range (mulJet N)) = mulJet N := by
    apply LinearMap.ext
    intro v
    rfl
  rw [hcomp, det_mulJet] at h
  rw [AddSubgroup.index_eq_card]
  have h2 : Nat.card ((Fin N → ℤ) ⧸ LinearMap.range (mulJet N)) =
      Nat.card ((Fin N → ℤ) ⧸ (LinearMap.range (mulJet N)).toAddSubgroup) := rfl
  rw [← h2, ← h]
  simp [Int.natAbs_pow]

lemma map_mulJet_le (F : PowerSeries ℤ) (N n : ℕ) (hn : 3 ≤ n) :
    Submodule.map (mulJet N) (TU F N (n - 1)) ≤ TU F N n := by
  rintro _ ⟨_, ⟨R, hR, rfl⟩, rfl⟩
  have hU : mulC R ∈ U n := by
    have := mulC_mem_U (by omega) hR
    rwa [show n - 1 + 1 = n by omega] at this
  exact ⟨mulC R, hU, jet_mulC F N R⟩

lemma card_quot_eq_relIndex {M : Type*} [AddCommGroup M] (A B : Submodule ℤ M) :
    Nat.card (↥B ⧸ A.submoduleOf B) = A.toAddSubgroup.relIndex B.toAddSubgroup := rfl

lemma nativeDet_proof (F : PowerSeries ℤ) (N n : ℕ) (hn : 3 ≤ n) :
    nativeDet F N n := by
  intro hfull
  set S := TU F N (n - 1) with hS
  set L := TU F N n with hL
  have hSL : S ≤ L := TU_mono F N n
  have hLfull : Module.finrank ℤ L = N := by
    have h1 := Submodule.finrank_mono hSL
    have h2 := finrank_le_card L
    omega
  have hfinS : Finite ((Fin N → ℤ) ⧸ S) :=
    Submodule.finiteQuotientOfFreeOfRankEq S (by simpa using hfull)
  have hfinL : Finite ((Fin N → ℤ) ⧸ L) :=
    Submodule.finiteQuotientOfFreeOfRankEq L (by simpa using hLfull)
  have hbL : bIdx F N n ≠ 0 := by
    have : Finite ((Fin N → ℤ) ⧸ L.toAddSubgroup) := hfinL
    exact AddSubgroup.index_ne_zero_of_finite
  -- the iso of quotients
  obtain ⟨e⟩ := nativeIso_proof F N n hn
  have hcard := Nat.card_congr e.toEquiv
  have hr1 : (EK F N n).toAddSubgroup.relIndex bTarget.toAddSubgroup =
      (Submodule.map (mulJet N) S).toAddSubgroup.relIndex L.toAddSubgroup := by
    rw [← card_quot_eq_relIndex (EK F N n) bTarget,
      ← card_quot_eq_relIndex _ L]
    exact hcard
  have hEKB : EK F N n ≤ bTarget := by
    rw [← map_U_evalMap hn]
    exact Submodule.map_mono inf_le_left
  have h1 := AddSubgroup.relIndex_mul_index
    (show (EK F N n).toAddSubgroup ≤ bTarget.toAddSubgroup from hEKB)
  have h2 := AddSubgroup.relIndex_mul_index
    (show (Submodule.map (mulJet N) S).toAddSubgroup ≤ L.toAddSubgroup from map_mulJet_le F N n hn)
  have h3 : (Submodule.map (mulJet N) S).toAddSubgroup.index =
      S.toAddSubgroup.index * 2 ^ N := by
    have := AddSubgroup.index_map_of_injective (H := S.toAddSubgroup)
      (f := (mulJet N).toAddMonoidHom) (mulJet_injective N)
    have e1 : (Submodule.map (mulJet N) S).toAddSubgroup =
        AddSubgroup.map (mulJet N).toAddMonoidHom S.toAddSubgroup := by
      ext x
      simp [Submodule.mem_map, AddSubgroup.mem_map]
    have e2 : (mulJet N).toAddMonoidHom.range = (LinearMap.range (mulJet N)).toAddSubgroup := by
      ext x
      simp [AddMonoidHom.mem_range, LinearMap.mem_range]
    rw [e1, this, e2, index_range_mulJet N]
  rw [index_bTarget] at h1
  rw [hr1] at h1
  rw [h3] at h2
  have hbS : bIdx F N (n - 1) = S.toAddSubgroup.index := rfl
  have hbL' : bIdx F N n = L.toAddSubgroup.index := rfl
  rw [hbS, hbL']
  rw [hbL'] at hbL
  rw [eq_div_iff (by exact_mod_cast hbL)]
  have key : (EK F N n).toAddSubgroup.index * L.toAddSubgroup.index =
      3 ^ 4 * 2 ^ N * S.toAddSubgroup.index := by
    rw [← h1]
    calc (Submodule.map (mulJet N) S).toAddSubgroup.relIndex L.toAddSubgroup * 3 ^ 4 *
          L.toAddSubgroup.index
        = 3 ^ 4 * ((Submodule.map (mulJet N) S).toAddSubgroup.relIndex L.toAddSubgroup *
          L.toAddSubgroup.index) := by ring
      _ = 3 ^ 4 * 2 ^ N * S.toAddSubgroup.index := by rw [h2]; ring
  exact_mod_cast key

/-! ### The literal example: the orbit series -/

lemma padicValNat_two_mul {a m : ℕ} (hm : m % 2 = 1) : padicValNat 2 (2 ^ a * m) = a := by
  have hm0 : m ≠ 0 := by omega
  rw [padicValNat.mul (by positivity) hm0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by omega), add_zero]

lemma orbitState_step (x l a m e X0 : ℕ) (h : orbitState x l = (X0, e)) (hX : X0 = 2 ^ a * m)
    (hm : m % 2 = 1) : orbitState x (l + 1) = ((3 * m + 1) / 2, e + a) := by
  have hv : padicValNat 2 X0 = a := by rw [hX]; exact padicValNat_two_mul hm
  have hd : X0 / 2 ^ a = m := by rw [hX]; exact Nat.mul_div_cancel_left _ (by positivity)
  simp only [orbitState, h, hv, hd]

lemma orbitSeries_coeff (x l X0 e a m : ℕ) (h : orbitState x l = (X0, e)) (hX : X0 = 2 ^ a * m)
    (hm : m % 2 = 1) :
    PowerSeries.coeff l (orbitSeries x) = (2 : ℤ) ^ e * (2 ^ a - 1) := by
  have hv : padicValNat 2 X0 = a := by rw [hX]; exact padicValNat_two_mul hm
  simp [orbitSeries, h, hv]

lemma orbitState_0 : orbitState 109630790 0 = (109630790, 0) := rfl

lemma orbitState_1 : orbitState 109630790 1 = (82223093, 1) :=
  orbitState_step _ 0 1 54815395 0 109630790 orbitState_0 (by norm_num) (by norm_num)

lemma orbitState_2 : orbitState 109630790 2 = (123334640, 1) :=
  orbitState_step _ 1 0 82223093 1 82223093 orbitState_1 (by norm_num) (by norm_num)

lemma orbitState_3 : orbitState 109630790 3 = (11562623, 5) :=
  orbitState_step _ 2 4 7708415 1 123334640 orbitState_2 (by norm_num) (by norm_num)

lemma orbitState_4 : orbitState 109630790 4 = (17343935, 5) :=
  orbitState_step _ 3 0 11562623 5 11562623 orbitState_3 (by norm_num) (by norm_num)

lemma orbitState_5 : orbitState 109630790 5 = (26015903, 5) :=
  orbitState_step _ 4 0 17343935 5 17343935 orbitState_4 (by norm_num) (by norm_num)

lemma orbitState_6 : orbitState 109630790 6 = (39023855, 5) :=
  orbitState_step _ 5 0 26015903 5 26015903 orbitState_5 (by norm_num) (by norm_num)

lemma orbitState_7 : orbitState 109630790 7 = (58535783, 5) :=
  orbitState_step _ 6 0 39023855 5 39023855 orbitState_6 (by norm_num) (by norm_num)

lemma orbitState_8 : orbitState 109630790 8 = (87803675, 5) :=
  orbitState_step _ 7 0 58535783 5 58535783 orbitState_7 (by norm_num) (by norm_num)

lemma orbitState_9 : orbitState 109630790 9 = (131705513, 5) :=
  orbitState_step _ 8 0 87803675 5 87803675 orbitState_8 (by norm_num) (by norm_num)

lemma orbitState_10 : orbitState 109630790 10 = (197558270, 5) :=
  orbitState_step _ 9 0 131705513 5 131705513 orbitState_9 (by norm_num) (by norm_num)

lemma orbitState_11 : orbitState 109630790 11 = (148168703, 6) :=
  orbitState_step _ 10 1 98779135 5 197558270 orbitState_10 (by norm_num) (by norm_num)

lemma orbitState_12 : orbitState 109630790 12 = (222253055, 6) :=
  orbitState_step _ 11 0 148168703 6 148168703 orbitState_11 (by norm_num) (by norm_num)

lemma orbitState_13 : orbitState 109630790 13 = (333379583, 6) :=
  orbitState_step _ 12 0 222253055 6 222253055 orbitState_12 (by norm_num) (by norm_num)

lemma orbitState_14 : orbitState 109630790 14 = (500069375, 6) :=
  orbitState_step _ 13 0 333379583 6 333379583 orbitState_13 (by norm_num) (by norm_num)

lemma orbitCoeff_0 : PowerSeries.coeff 0 (orbitSeries 109630790) = 1 := by
  rw [orbitSeries_coeff _ 0 109630790 0 1 54815395 orbitState_0 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_1 : PowerSeries.coeff 1 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 1 82223093 1 0 82223093 orbitState_1 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_2 : PowerSeries.coeff 2 (orbitSeries 109630790) = 30 := by
  rw [orbitSeries_coeff _ 2 123334640 1 4 7708415 orbitState_2 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_3 : PowerSeries.coeff 3 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 3 11562623 5 0 11562623 orbitState_3 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_4 : PowerSeries.coeff 4 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 4 17343935 5 0 17343935 orbitState_4 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_5 : PowerSeries.coeff 5 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 5 26015903 5 0 26015903 orbitState_5 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_6 : PowerSeries.coeff 6 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 6 39023855 5 0 39023855 orbitState_6 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_7 : PowerSeries.coeff 7 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 7 58535783 5 0 58535783 orbitState_7 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_8 : PowerSeries.coeff 8 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 8 87803675 5 0 87803675 orbitState_8 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_9 : PowerSeries.coeff 9 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 9 131705513 5 0 131705513 orbitState_9 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_10 : PowerSeries.coeff 10 (orbitSeries 109630790) = 32 := by
  rw [orbitSeries_coeff _ 10 197558270 5 1 98779135 orbitState_10 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_11 : PowerSeries.coeff 11 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 11 148168703 6 0 148168703 orbitState_11 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_12 : PowerSeries.coeff 12 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 12 222253055 6 0 222253055 orbitState_12 (by norm_num) (by norm_num)]
  norm_num

lemma orbitCoeff_13 : PowerSeries.coeff 13 (orbitSeries 109630790) = 0 := by
  rw [orbitSeries_coeff _ 13 333379583 6 0 333379583 orbitState_13 (by norm_num) (by norm_num)]
  norm_num

/-- The coefficients of the literal orbit series below `z^14`. -/
def Fc (l : ℕ) : ℤ := if l = 0 then 1 else if l = 2 then 30 else if l = 10 then 32 else 0

lemma orbitCoeff_Fc (l : ℕ) (hl : l < 14) :
    PowerSeries.coeff l (orbitSeries 109630790) = Fc l := by
  interval_cases l
  · rw [orbitCoeff_0]; decide
  · rw [orbitCoeff_1]; decide
  · rw [orbitCoeff_2]; decide
  · rw [orbitCoeff_3]; decide
  · rw [orbitCoeff_4]; decide
  · rw [orbitCoeff_5]; decide
  · rw [orbitCoeff_6]; decide
  · rw [orbitCoeff_7]; decide
  · rw [orbitCoeff_8]; decide
  · rw [orbitCoeff_9]; decide
  · rw [orbitCoeff_10]; decide
  · rw [orbitCoeff_11]; decide
  · rw [orbitCoeff_12]; decide
  · rw [orbitCoeff_13]; decide

/-- The coefficient of `z^b` in the `j`-th power of the series with coefficients `Fc`. -/
def pw : ℕ → ℕ → ℤ
  | 0, b => if b = 0 then 1 else 0
  | j + 1, b => ∑ i ∈ Finset.range (b + 1), pw j i * Fc (b - i)

lemma coeff_pow_pw (F : PowerSeries ℤ) (hF : ∀ l < 14, PowerSeries.coeff l F = Fc l) :
    ∀ (j b : ℕ), b < 14 → PowerSeries.coeff b (F ^ j) = pw j b := by
  intro j
  induction j with
  | zero =>
    intro b _
    simp [pw, PowerSeries.coeff_one]
  | succ j ih =>
    intro b hb
    rw [pow_succ, PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
    simp only [pw]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hi' := Finset.mem_range.mp hi
    rw [ih i (by omega), hF (b - i) (by omega)]

lemma jet_explicit (F : PowerSeries ℤ) (hF : ∀ l < 14, PowerSeries.coeff l F = Fc l)
    (u : Fin 5 → ℤ[X]) (a : Fin 14) :
    jet F 14 u a = ∑ j : Fin 5, ∑ k ∈ Finset.range 14,
      (u j).coeff k * (if k ≤ (a : ℕ) then pw j (a - k) else 0) := by
  rw [jet_apply, map_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  have h1 : ∑ k ∈ Finset.range 14, (u j).coeff k * (if k ≤ (a : ℕ) then pw j (a - k) else 0) =
      ∑ k ∈ Finset.range ((a : ℕ) + 1), (u j).coeff k * pw j (a - k) := by
    simp_rw [mul_ite, mul_zero]
    rw [← Finset.sum_filter]
    congr 1
    ext k
    have := a.2
    simp
    omega
  rw [h1]
  refine Finset.sum_congr rfl fun k hk => ?_
  have hk' := Finset.mem_range.mp hk
  have := a.2
  rw [Polynomial.coeff_coe, coeff_pow_pw F hF j (a - k) (by omega)]

/-! ### The literal example: explicit kernel vectors and certificates -/

/-- The cap on the number of coefficients of the `j`-th component of a tuple of `U 8`. -/
def cap (j : Fin 5) : ℕ := if j = 0 then 8 else 7

/-- The polynomial `∑_{k<m} c_k z^k`. -/
def polyOfFn (c : ℕ → ℤ) (m : ℕ) : ℤ[X] := ∑ k ∈ Finset.range m, C (c k) * X ^ k

lemma coeff_polyOfFn (c : ℕ → ℤ) (m k : ℕ) :
    (polyOfFn c m).coeff k = if k < m then c k else 0 := by
  simp only [polyOfFn, Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_pow, mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_eq]
  simp

lemma polyOfFn_mem (c : ℕ → ℤ) (m : ℕ) : polyOfFn c m ∈ Polynomial.degreeLT ℤ m := by
  rw [Polynomial.mem_degreeLT, Polynomial.degree_lt_iff_coeff_zero]
  intro k hk
  rw [coeff_polyOfFn]
  simp [not_lt.mpr hk]

/-- The tuple of polynomials with the coefficient table `L`. -/
def tupOf (L : List (List ℤ)) : Fin 5 → ℤ[X] :=
  fun j => polyOfFn (fun k => (L.getD j []).getD k 0) (cap j)

lemma tupOf_mem (L : List (List ℤ)) : tupOf L ∈ U 8 := by
  rw [mem_U]
  intro j
  have := polyOfFn_mem (fun k => (L.getD j []).getD k 0) (cap j)
  simpa [cap, tupOf] using this

lemma coeff_tupOf (L : List (List ℤ)) (j : Fin 5) (k : ℕ) :
    (tupOf L j).coeff k = if k < cap j then (L.getD j []).getD k 0 else 0 := by
  simp only [tupOf]
  rw [coeff_polyOfFn]

def qData : List (List (List ℤ)) :=
  [[[10242061924120831, -17335020682136573, 304587103125408750, -511622754592252922, -80289664760056080, 252948884190397025, 957333301538238, -30], [-11009332967689740, 16191564366454558, -23172883195674186, -33273868515195440, -84650060536839480, 283245814636881381, -2345566903221420], [-11271809931332886, 17261260321193553, -361017677358446934, 482447845192546637, -80712906082192200, 251919277948070214, 430900300144944], [-9634770813901432, 14219961963902762, -649568463676825899, 909638541564262699, -60359670192651270, 235758123835665228, 2345566903221420], [21673851788803227, -30337765969414300, 2027664610945269, -7876974336143474, -188107254282720, 146066071190002, 22570805437218]],
   [[12493637897670078, -21145885755777851, 371546374445080505, -624095956794157582, -97940239560222630, 308556205683785374, 1167789816674463, 0], [-13429582891756939, 19751056348706982, -28267121778348348, -40588669331379992, -103259208175092698, 345513498191152412, -2861207418048824], [-13749761793674390, 21055910197286211, -440382431677095009, 588507346171490715, -98456524646330741, 307300254717657930, 525627784699776], [-11752842217422440, 17346024366076286, -792367126364391173, 1109610021905461309, -73628910721392467, 287586293897878868, 2861207418048828], [26438549005183691, -37007105156291628, 2473418693902275, -9608618441666950, -229460038270314, 178176681227566, 27532685653067]],
   [[6069398874762548, -10272653670863344, 180496918947811637, -303185295502733651, -47579286725767532, 149896347478218724, 567311319354931, -60], [-6524080172581884, 9595046707760288, -13732144193301227, -19717941722928437, -50163237244461292, 167850169367046930, -1389972178300716], [-6679622816200729, 10228943619544955, -213937418161880802, 285896378131484399, -47830097590178475, 149286207545959590, 255349539590824], [-5709520950886932, 8426684175670602, -384931289391560468, 539047623560086417, -35768863444226385, 139709181815259792, 1389972178300716], [12843825064906997, -17978020832112501, 1201584739415360, -4667858828268728, -111471495293766, 86558083194464, 13375355757475]],
   [[829882818936532, -1404603480846274, 24679757418574704, -41455220340275925, -6505624923904169, 20495671144648485, 77569776935939, -30], [-892052434763568, 1311952727573278, -1877627545023547, -2696079369314839, -6858934400679249, 22950538360681769, -190054081655868], [-913320136922006, 1398626905178253, -29252153512258792, 39091267032642851, -6539918868302531, 20412245313311430, 34914527783928], [-780675885456687, 1152199840738006, -52632537432078421, 73705217025897845, -4890758680169297, 19102756635595112, 190054081655872], [1756165638205729, -2458175992643263, 164295435427806, -638247036072432, -15241753065954, 11835285099404, 1828843274769]],
   [[11122389529508180, -18825003593695806, 330767030283891392, -555597848449146590, -87190736911597183, 274690393579258176, 1039618190949381, 0], [-11955609195918404, 17583264708589038, -25164643143937804, -36133830236268734, -91925918234668051, 307591411408347144, -2547173504515428], [-12240646628203624, 18744903368344666, -392047935686784353, 523915291816487396, -87650356750389565, 273572290430316912, 467937122616576], [-10462900421052660, 15442198770810028, -705400292684189185, 987823962118060660, -65547715756669085, 256022049803971560, 2547173504515428], [23536766715666508, -32945363254047926, 2201946815547950, -8554017494635232, -204275483907766, 158620769218308, 24510815742243]]]

def c1Lam : List ℤ := [0, 0, 0, 0, 0, 57600, 0, 1920, 0, 64, 0, 7200, 0, 3600]

def c1Rho : List (List ℤ) :=
  [[729, 486, 324, 216, 144, -1184, 64, 0],
   [0, -5120, 0, -40960, 0, -2560, 0],
   [0, -1315840, 0, -120320, 0, -5120, 0],
   [0, -5084160, 0, -276480, 0, -4328960, 0],
   [0, -13614080, 0, -130147840, 0, -82094080, 0]]

def c2Lam : List ℤ := [-1315207834649936552853, 31720003764518458098, 32866114457909901132, -905964179627323512, -806838393895395408, 27240658808509728, 6927193526876352, -894709632, -695526326367488, 30267405218304, -4780345639449600, 2377987972761600, -1958863473561600, 175520889446400]

def c2Rho : List (List ℤ) :=
  [[22298309913375, -537787607400, -557219008801, 15359906940, 13679307571, -461843886, -117445117, 0],
   [5584333156028, -78280538118, -145777028803, 1409365128, 10155954691, -461843466, 236317843],
   [1245498346186, -40146505806, 159964366595, -12541162884, 17245491411, -923686932, 73532366605],
   [6110787938316, -423385101486, 678391862045, -40346995908, 2223216490303, -1090403880486, 1116467237451],
   [26560784940053, -1643655471468, 67375949325407, -32752558634784, 35717233615087, -6767871535398, 4025737466826]]

/-- The explicit jet of the tuple with coefficient table `L` (below `z^14`). -/
def jetNum (L : List (List ℤ)) (a : ℕ) : ℤ :=
  ∑ j : Fin 5, ∑ k ∈ Finset.range 14,
    (if k < cap j then (L.getD j []).getD k 0 else 0) * (if k ≤ a then pw j (a - k) else 0)

/-- The explicit original image of the tuple with coefficient table `L`. -/
def evalNum (L : List (List ℤ)) (j : Fin 5) : ℤ :=
  ∑ k ∈ Finset.range 8, ((2 : ℤ) ^ k * 3 ^ (8 - 1 - k)) *
    (if k < cap j then (L.getD j []).getD k 0 else 0)

lemma jet_tupOf (F : PowerSeries ℤ) (hF : ∀ l < 14, PowerSeries.coeff l F = Fc l)
    (L : List (List ℤ)) (a : Fin 14) : jet F 14 (tupOf L) a = jetNum L a := by
  rw [jet_explicit F hF]
  unfold jetNum
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => ?_
  rw [coeff_tupOf]

lemma evalMap_tupOf (L : List (List ℤ)) (j : Fin 5) : evalMap 8 (tupOf L) j = evalNum L j := by
  rw [evalMap_apply]
  unfold evalNum
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [coeff_tupOf]

/-- The five rows of the lattice generated by the original image. -/
def rowData : List (List ℤ) :=
  [[3, 0, 0, 0, 20969757], [0, 3, 0, 0, 42518517], [0, 0, 3, 0, 23704077],
   [0, 0, 0, 3, 35835237], [0, 0, 0, 0, 58982400]]

lemma qData_jet : ∀ i : Fin 5, ∀ a : Fin 14, jetNum (qData.getD i []) a = 0 := by
  decide +kernel

lemma qData_eval : ∀ i : Fin 5, ∀ j : Fin 5,
    evalNum (qData.getD i []) j = (rowData.getD i []).getD j 0 := by
  decide +kernel

lemma lin_cert (d m : ℤ) (lam : ℕ → ℤ) (W rho : Fin 5 → ℕ → ℤ) (G : Fin 5 → ℕ → ℕ → ℤ)
    (cf : Fin 5 → ℕ → ℤ) (hcf : ∀ j : Fin 5, ∀ k, cap j ≤ k → cf j k = 0)
    (hw : ∀ j : Fin 5, ∀ k, k < cap j →
      d * W j k = ∑ a ∈ Finset.range 14, lam a * G j k a + m * d * rho j k) :
    d * ∑ j : Fin 5, ∑ k ∈ Finset.range 14, cf j k * W j k =
      ∑ a ∈ Finset.range 14, lam a * ∑ j : Fin 5, ∑ k ∈ Finset.range 14, cf j k * G j k a +
        m * d * ∑ j : Fin 5, ∑ k ∈ Finset.range 14, cf j k * rho j k := by
  have key : ∀ j : Fin 5, ∀ k, cf j k * (d * W j k) =
      ∑ a ∈ Finset.range 14, lam a * (cf j k * G j k a) + m * d * (cf j k * rho j k) := by
    intro j k
    by_cases hk : k < cap j
    · rw [hw j k hk, mul_add, Finset.mul_sum]
      congr 1
      · refine Finset.sum_congr rfl fun a _ => ?_
        ring
      · ring
    · rw [hcf j k (by omega)]
      simp
  have h1 : d * ∑ j : Fin 5, ∑ k ∈ Finset.range 14, cf j k * W j k =
      ∑ j : Fin 5, ∑ k ∈ Finset.range 14, cf j k * (d * W j k) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun k _ => by ring
  rw [h1]
  simp_rw [key, Finset.sum_add_distrib]
  congr 1
  · calc ∑ j : Fin 5, ∑ k ∈ Finset.range 14, ∑ a ∈ Finset.range 14,
          lam a * (cf j k * G j k a)
        = ∑ j : Fin 5, ∑ a ∈ Finset.range 14, ∑ k ∈ Finset.range 14,
          lam a * (cf j k * G j k a) := Finset.sum_congr rfl fun j _ => Finset.sum_comm
      _ = ∑ a ∈ Finset.range 14, ∑ j : Fin 5, ∑ k ∈ Finset.range 14,
          lam a * (cf j k * G j k a) := Finset.sum_comm
      _ = _ := Finset.sum_congr rfl fun a _ => by
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl fun j _ => by rw [Finset.mul_sum]
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.mul_sum]

/-- The weights `2^k 3^(7-k)` of `E_8`, extended by zero. -/
def Ew (k : ℕ) : ℤ := if k < 8 then (2 : ℤ) ^ k * 3 ^ (8 - 1 - k) else 0

/-- The coefficients `h_i / 3` of the lattice of the original image. -/
def hVec : Fin 4 → ℤ := ![6989919, 14172839, 7901359, 11945079]

/-- The coefficients of the second congruence form. -/
def wf (j : Fin 5) : ℤ := if h : (j : ℕ) < 4 then -hVec ⟨j, h⟩ else 1

lemma cap_vanish {u : Fin 5 → ℤ[X]} (hu : u ∈ U 8) (j : Fin 5) (k : ℕ) (hk : cap j ≤ k) :
    (u j).coeff k = 0 := by
  have h := (mem_U.mp hu) j
  rw [Polynomial.mem_degreeLT] at h
  refine Polynomial.coeff_eq_zero_of_degree_lt (lt_of_lt_of_le h ?_)
  simp only [cap] at hk
  exact_mod_cast hk

lemma evalMap_sum (u : Fin 5 → ℤ[X]) (j : Fin 5) :
    evalMap 8 u j = ∑ k ∈ Finset.range 14, Ew k * (u j).coeff k := by
  rw [evalMap_apply]
  simp only [Ew, ite_mul, zero_mul]
  rw [← Finset.sum_filter]
  congr 1

lemma f2_eq (u : Fin 5 → ℤ[X]) :
    evalMap 8 u 4 - ∑ i : Fin 4, evalMap 8 u i.castSucc * hVec i =
      ∑ j : Fin 5, ∑ k ∈ Finset.range 14, (u j).coeff k * (Ew k * wf j) := by
  have e : ∀ j : Fin 5, ∑ k ∈ Finset.range 14, (u j).coeff k * (Ew k * wf j) =
      wf j * evalMap 8 u j := by
    intro j
    rw [evalMap_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl fun k _ => by ring
  simp only [e, Fin.sum_univ_five, Fin.sum_univ_four]
  simp [wf, hVec]
  ring

lemma f1_eq (u : Fin 5 → ℤ[X]) :
    evalMap 8 u 0 = ∑ j : Fin 5, ∑ k ∈ Finset.range 14,
      (u j).coeff k * (Ew k * (if j = 0 then 1 else 0)) := by
  have e : ∀ j : Fin 5, ∑ k ∈ Finset.range 14, (u j).coeff k * (Ew k * (if j = 0 then 1 else 0)) =
      (if j = 0 then 1 else 0) * evalMap 8 u j := by
    intro j
    rw [evalMap_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl fun k _ => by ring
  simp only [e, Fin.sum_univ_five]
  simp

lemma c2_numeric : ∀ j : Fin 5, ∀ k, k < cap j →
    (1 : ℤ) * (Ew k * wf j) = ∑ a ∈ Finset.range 14,
      (c2Lam.getD a 0) * (if k ≤ a then pw j (a - k) else 0) +
        58982400 * 1 * ((c2Rho.getD j []).getD k 0) := by
  decide +kernel

lemma c1_numeric : ∀ j : Fin 5, ∀ k, k < cap j →
    (15 : ℤ) * (Ew k * (if j = 0 then 1 else 0)) = ∑ a ∈ Finset.range 14,
      (c1Lam.getD a 0) * (if k ≤ a then pw j (a - k) else 0) +
        3 * 15 * ((c1Rho.getD j []).getD k 0) := by
  decide +kernel

lemma cert_jet_zero (F : PowerSeries ℤ) (hF : ∀ l < 14, PowerSeries.coeff l F = Fc l)
    (u : Fin 5 → ℤ[X]) (hT : jet F 14 u = 0) (lam : ℕ → ℤ) :
    ∑ a ∈ Finset.range 14, lam a * ∑ j : Fin 5, ∑ k ∈ Finset.range 14,
      (u j).coeff k * (if k ≤ a then pw j (a - k) else 0) = 0 := by
  refine Finset.sum_eq_zero fun a ha => ?_
  have := congrFun hT ⟨a, by simpa using ha⟩
  rw [jet_explicit F hF] at this
  simp only [Pi.zero_apply] at this
  rw [this, mul_zero]

lemma cert_c2 (F : PowerSeries ℤ) (hF : ∀ l < 14, PowerSeries.coeff l F = Fc l)
    (u : Fin 5 → ℤ[X]) (hu : u ∈ U 8) (hT : jet F 14 u = 0) :
    (58982400 : ℤ) ∣ evalMap 8 u 4 - ∑ i : Fin 4, evalMap 8 u i.castSucc * hVec i := by
  have h := lin_cert 1 58982400 (fun a => c2Lam.getD a 0) (fun j k => Ew k * wf j)
    (fun j k => (c2Rho.getD j []).getD k 0) (fun j k a => if k ≤ a then pw j (a - k) else 0)
    (fun j k => (u j).coeff k) (cap_vanish hu) c2_numeric
  rw [cert_jet_zero F hF u hT] at h
  rw [f2_eq]
  exact ⟨∑ j : Fin 5, ∑ k ∈ Finset.range 14, (u j).coeff k * ((c2Rho.getD j []).getD k 0),
    by linarith⟩

lemma cert_c1 (F : PowerSeries ℤ) (hF : ∀ l < 14, PowerSeries.coeff l F = Fc l)
    (u : Fin 5 → ℤ[X]) (hu : u ∈ U 8) (hT : jet F 14 u = 0) :
    (3 : ℤ) ∣ evalMap 8 u 0 := by
  have h := lin_cert 15 3 (fun a => c1Lam.getD a 0) (fun j k => Ew k * (if j = 0 then 1 else 0))
    (fun j k => (c1Rho.getD j []).getD k 0) (fun j k a => if k ≤ a then pw j (a - k) else 0)
    (fun j k => (u j).coeff k) (cap_vanish hu) c1_numeric
  rw [cert_jet_zero F hF u hT] at h
  rw [f1_eq]
  exact ⟨∑ j : Fin 5, ∑ k ∈ Finset.range 14, (u j).coeff k * ((c1Rho.getD j []).getD k 0),
    by linarith⟩

/-! ### The literal example: the lattice of the original image -/

/-- The lattice of integer vectors with `3 ∣ v_0, …, 3 ∣ v_3` and
`58982400 ∣ v_4 - ∑_{i<4} v_i h_i / 3`. -/
def Lat : Submodule ℤ (Fin 5 → ℤ) where
  carrier := {v | (∀ i : Fin 4, (3 : ℤ) ∣ v i.castSucc) ∧
    (58982400 : ℤ) ∣ v 4 - ∑ i : Fin 4, v i.castSucc * hVec i}
  add_mem' := by
    rintro v w ⟨hv1, hv2⟩ ⟨hw1, hw2⟩
    refine ⟨fun i => dvd_add (hv1 i) (hw1 i), ?_⟩
    have : (v + w) 4 - ∑ i : Fin 4, (v + w) i.castSucc * hVec i =
        (v 4 - ∑ i : Fin 4, v i.castSucc * hVec i) +
          (w 4 - ∑ i : Fin 4, w i.castSucc * hVec i) := by
      simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib]
      ring
    rw [this]
    exact dvd_add hv2 hw2
  zero_mem' := ⟨fun i => dvd_zero _, by simp⟩
  smul_mem' := by
    rintro c v ⟨hv1, hv2⟩
    refine ⟨fun i => ?_, ?_⟩
    · simpa using Dvd.dvd.mul_left (hv1 i) c
    · have : (c • v) 4 - ∑ i : Fin 4, (c • v) i.castSucc * hVec i =
          c * (v 4 - ∑ i : Fin 4, v i.castSucc * hVec i) := by
        simp only [Pi.smul_apply, smul_eq_mul, mul_sub, Finset.mul_sum, mul_assoc]
      rw [this]
      exact Dvd.dvd.mul_left hv2 c

/-- The `i`-th row of the lattice. -/
def rowFn (i : Fin 5) : Fin 5 → ℤ := fun j => (rowData.getD i []).getD j 0

lemma rowFn_mem_EK (i : Fin 5) : rowFn i ∈ EK (orbitSeries 109630790) 14 8 := by
  have hF : ∀ l < 14, PowerSeries.coeff l (orbitSeries 109630790) = Fc l := orbitCoeff_Fc
  refine ⟨tupOf (qData.getD i []), ⟨tupOf_mem _, ?_⟩, ?_⟩
  · show jet _ 14 _ = 0
    ext a
    rw [jet_tupOf _ hF]
    exact qData_jet i a
  · ext j
    rw [evalMap_tupOf]
    exact qData_eval i j

lemma Lat_decomp {v : Fin 5 → ℤ} (hv : v ∈ Lat) : ∃ y : Fin 5 → ℤ, v = ∑ i : Fin 5, y i • rowFn i := by
  obtain ⟨h1, h2⟩ := hv
  obtain ⟨y0, hy0⟩ := h1 0
  obtain ⟨y1, hy1⟩ := h1 1
  obtain ⟨y2, hy2⟩ := h1 2
  obtain ⟨y3, hy3⟩ := h1 3
  obtain ⟨z, hz⟩ := h2
  refine ⟨![y0, y1, y2, y3, z], ?_⟩
  simp only [Fin.sum_univ_five]
  ext j
  fin_cases j
  · simp [rowFn, rowData]
    simp at hy0
    omega
  · simp [rowFn, rowData]
    simp at hy1
    omega
  · simp [rowFn, rowData]
    simp at hy2
    omega
  · simp [rowFn, rowData]
    simp at hy3
    omega
  · simp [rowFn, rowData]
    simp [Fin.sum_univ_four, hVec] at hz hy0 hy1 hy2 hy3
    omega

lemma Lat_le_EK : Lat ≤ EK (orbitSeries 109630790) 14 8 := by
  intro v hv
  obtain ⟨y, rfl⟩ := Lat_decomp hv
  exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (rowFn_mem_EK i)

lemma EK_le_Lat : EK (orbitSeries 109630790) 14 8 ≤ Lat := by
  have hF : ∀ l < 14, PowerSeries.coeff l (orbitSeries 109630790) = Fc l := orbitCoeff_Fc
  rintro _ ⟨u, ⟨hU, hT⟩, rfl⟩
  have hT' : jet (orbitSeries 109630790) 14 u = 0 := hT
  have hB := mem_bTarget.mp (evalMap_mem_bTarget (n := 8) (by norm_num) hU)
  refine ⟨fun i => ?_, cert_c2 _ hF u hU hT'⟩
  fin_cases i
  · exact cert_c1 _ hF u hU hT'
  · exact hB 1 (by decide)
  · exact hB 2 (by decide)
  · exact hB 3 (by decide)

lemma EK_eq_Lat : EK (orbitSeries 109630790) 14 8 = Lat := le_antisymm EK_le_Lat Lat_le_EK

lemma valueForm_apply (C : ℤ) (v : Fin 5 → ℤ) :
    valueForm C v = ∑ j : Fin 5, (-C) ^ (j : ℕ) * v j := by
  simp [valueForm]

lemma valueForm_rows : ∀ i : Fin 5, (786432 : ℤ) ∣ valueForm 109630791 (rowFn i) := by
  intro i
  rw [valueForm_apply]
  fin_cases i <;> decide +kernel

lemma EK_le_bTarget : EK (orbitSeries 109630790) 14 8 ≤ bTarget := by
  rw [← map_U_evalMap (n := 8) (by norm_num)]
  exact Submodule.map_mono inf_le_left

lemma EK_le_valueLattice : EK (orbitSeries 109630790) 14 8 ≤ valueLattice 109630791 786432 := by
  intro v hv
  refine ⟨EK_le_bTarget hv, ?_⟩
  rw [EK_eq_Lat] at hv
  obtain ⟨y, rfl⟩ := Lat_decomp hv
  show valueForm 109630791 _ ∈ Submodule.span ℤ {(786432 : ℤ)}
  rw [Submodule.mem_span_singleton]
  have : (786432 : ℤ) ∣ valueForm 109630791 (∑ i : Fin 5, y i • rowFn i) := by
    rw [map_sum]
    refine Finset.dvd_sum fun i _ => ?_
    rw [map_smul]
    exact Dvd.dvd.mul_left (valueForm_rows i) _
  obtain ⟨c, hc⟩ := this
  exact ⟨c, by rw [smul_eq_mul, hc]; ring⟩

lemma map_valueForm_EK :
    Submodule.map (valueForm 109630791) (EK (orbitSeries 109630790) 14 8) =
      Submodule.span ℤ {(786432 : ℤ)} := by
  apply le_antisymm
  · rintro _ ⟨v, hv, rfl⟩
    exact (EK_le_valueLattice hv).2
  · rw [Submodule.span_singleton_le_iff_mem]
    refine ⟨(-357481240528606357816197152297432) • rowFn 0 + (176306590042720137018436107443953) • rowFn 1,
      Submodule.add_mem _ (Submodule.smul_mem _ _ (rowFn_mem_EK 0))
        (Submodule.smul_mem _ _ (rowFn_mem_EK 1)), ?_⟩
    rw [map_add, map_smul, map_smul, valueForm_apply, valueForm_apply]
    simp only [smul_eq_mul]
    decide +kernel

/-! ### The relative index -/

/-- The reduction map whose kernel is `Lat`. -/
def xiLat : (Fin 5 → ℤ) →+ (Fin 4 → ZMod 3) × ZMod 58982400 where
  toFun v := (fun i => ((v i.castSucc : ℤ) : ZMod 3),
    ((v 4 - ∑ i : Fin 4, v i.castSucc * hVec i : ℤ) : ZMod 58982400))
  map_zero' := Prod.ext (funext fun i => by simp) (by simp)
  map_add' := by
    intro v w
    refine Prod.ext ?_ ?_
    · funext i
      simp
    · simp only [Prod.snd_add, Pi.add_apply, add_mul, Finset.sum_add_distrib]
      push_cast
      ring

lemma ker_xiLat : xiLat.ker = Lat.toAddSubgroup := by
  ext v
  simp only [AddMonoidHom.mem_ker, Submodule.mem_toAddSubgroup]
  constructor
  · intro h
    have h1 := congrArg Prod.fst h
    have h2 : ((v 4 - ∑ i : Fin 4, v i.castSucc * hVec i : ℤ) : ZMod 58982400) = 0 :=
      congrArg Prod.snd h
    refine ⟨fun i => ?_, ?_⟩
    · have : ((v i.castSucc : ℤ) : ZMod 3) = 0 := congrFun h1 i
      exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp this
    · exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h2
  · rintro ⟨h1, h2⟩
    refine Prod.ext ?_ ?_
    · funext i
      exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr (by exact_mod_cast h1 i)
    · exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr (by exact_mod_cast h2)

lemma surj_xiLat : Function.Surjective xiLat := by
  rintro ⟨a, t⟩
  let w : Fin 5 → ℤ := fun j =>
    if h : (j : ℕ) < 4 then ((a ⟨j, h⟩).val : ℤ)
    else (t.val : ℤ) + ∑ i : Fin 4, ((a i).val : ℤ) * hVec i
  have hw : ∀ i : Fin 4, w i.castSucc = ((a i).val : ℤ) := by
    intro i
    simp [w, i.2]
  have hw4 : w 4 = (t.val : ℤ) + ∑ i : Fin 4, ((a i).val : ℤ) * hVec i := by
    simp [w]
  refine ⟨w, Prod.ext ?_ ?_⟩
  · funext i
    simp [xiLat, hw]
  · simp [xiLat, hw, hw4]

lemma index_Lat : Lat.toAddSubgroup.index = 3 ^ 4 * 58982400 := by
  rw [← ker_xiLat, AddSubgroup.index_ker, AddMonoidHom.range_eq_top_of_surjective _ surj_xiLat,
    AddSubgroup.card_top]
  simp

/-- The reduction map whose kernel is the lattice cut out by the value congruence. -/
def xiVal : (Fin 5 → ℤ) →+ (Fin 4 → ZMod 3) × ZMod 786432 where
  toFun v := (fun i => ((v i.succ : ℤ) : ZMod 3), ((valueForm 109630791 v : ℤ) : ZMod 786432))
  map_zero' := Prod.ext (funext fun i => by simp) (by simp)
  map_add' := by
    intro v w
    refine Prod.ext ?_ ?_
    · funext i
      simp
    · simp only [Prod.snd_add, map_add]
      push_cast
      ring

lemma ker_xiVal : xiVal.ker = (valueLattice 109630791 786432).toAddSubgroup := by
  ext v
  simp only [AddMonoidHom.mem_ker, Submodule.mem_toAddSubgroup]
  constructor
  · intro h
    have h1 := congrArg Prod.fst h
    have h2 : ((valueForm 109630791 v : ℤ) : ZMod 786432) = 0 := congrArg Prod.snd h
    refine ⟨mem_bTarget.mpr fun j hj => ?_, ?_⟩
    · obtain ⟨i, rfl⟩ := Fin.exists_succ_eq.mpr hj
      have : ((v i.succ : ℤ) : ZMod 3) = 0 := congrFun h1 i
      exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp this
    · show valueForm 109630791 v ∈ Submodule.span ℤ {(786432 : ℤ)}
      rw [Submodule.mem_span_singleton]
      obtain ⟨c, hc⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h2
      exact ⟨c, by rw [smul_eq_mul, mul_comm]; exact_mod_cast hc.symm⟩
  · rintro ⟨h1, h2⟩
    have hB := mem_bTarget.mp h1
    have h2' : valueForm 109630791 v ∈ Submodule.span ℤ {(786432 : ℤ)} := h2
    rw [Submodule.mem_span_singleton] at h2'
    obtain ⟨c, hc⟩ := h2'
    refine Prod.ext ?_ ?_
    · funext i
      exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr (by exact_mod_cast hB i.succ (Fin.succ_ne_zero i))
    · exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr
        ⟨c, by rw [← hc, smul_eq_mul, mul_comm]; push_cast; ring⟩

lemma surj_xiVal : Function.Surjective xiVal := by
  rintro ⟨a, t⟩
  let w : Fin 5 → ℤ := fun j =>
    if h : (j : ℕ) = 0 then (t.val : ℤ) - ∑ i : Fin 4, (-109630791 : ℤ) ^ ((i : ℕ) + 1) * (a i).val
    else ((a ⟨(j : ℕ) - 1, by omega⟩).val : ℤ)
  have hw : ∀ i : Fin 4, w i.succ = ((a i).val : ℤ) := by
    intro i
    simp [w]
  have hw0 : w 0 = (t.val : ℤ) - ∑ i : Fin 4, (-109630791 : ℤ) ^ ((i : ℕ) + 1) * (a i).val := by
    simp [w]
  refine ⟨w, Prod.ext ?_ ?_⟩
  · funext i
    simp [xiVal, hw]
  · simp only [xiVal, AddMonoidHom.coe_mk, ZeroHom.coe_mk]
    have : valueForm 109630791 w = t.val := by
      rw [valueForm_apply, Fin.sum_univ_succ, hw0]
      simp only [Fin.val_zero, pow_zero, one_mul, Fin.val_succ, hw]
      ring
    rw [this]
    simp

lemma index_valueLattice : (valueLattice 109630791 786432).toAddSubgroup.index = 3 ^ 4 * 786432 := by
  rw [← ker_xiVal, AddSubgroup.index_ker, AddMonoidHom.range_eq_top_of_surjective _ surj_xiVal,
    AddSubgroup.card_top]
  simp

lemma relIndex_EK : (EK (orbitSeries 109630790) 14 8).toAddSubgroup.relIndex
    (valueLattice 109630791 786432).toAddSubgroup = 75 := by
  have h := AddSubgroup.relIndex_mul_index
    (show (EK (orbitSeries 109630790) 14 8).toAddSubgroup ≤
      (valueLattice 109630791 786432).toAddSubgroup from EK_le_valueLattice)
  rw [index_valueLattice, EK_eq_Lat, index_Lat] at h
  rw [EK_eq_Lat]
  generalize Lat.toAddSubgroup.relIndex (valueLattice 109630791 786432).toAddSubgroup = r at h ⊢
  omega

lemma literalExample_proof : literalExample := by
  refine ⟨EK_le_valueLattice, relIndex_EK, map_valueForm_EK, ?_⟩
  intro h
  have := relIndex_EK
  rw [h] at this
  simp at this

theorem claim : statement :=
  ⟨fun F n N hn hnN => ⟨nativeIso_proof F N n hn, nativeRank_proof F N n hn hnN,
    nativeDet_proof F N n hn, K_inf_ker_evalMap F N hn⟩, literalExample_proof⟩

end

end Collatz.L12290
