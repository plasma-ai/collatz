/-
Collatz/G0Cycles/L2507_OppositeAnchorConsumer/Proof.lean -- proof of claim
L2507.

Wiki claim: wiki/theory/g0_cycles/L2507_opposite_anchor_consumer (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Quotient identity: unrolling the cyclic equations of claim L2494 gives
  `D * (M^(-1) a)_0 = P_a(3)` (`D_qt`). The stabilized state `h_t` has a
  quotient differing from `2^t * M^(-1) f` by an integral vector
  (`quotient_greatest` of L2494), so `P_(h_t)(3) = 2^t P_f(3) + D k`
  and `g` divides it (`dvd_P_hh`).
* Divisibility: the Sylvester adjugate identity
  (`Polynomial.exists_mul_add_mul_eq_C_resultant`) writes each resultant
  as `F p + P q`; evaluation at 3, with `F_0(3) = -D`, `F_+(3) = -3D`,
  `F_-(3) = -D`, gives `g` dividing the whole resultant
  (`dvd_resultant`), and since `g` is prime to 6 it divides the core
  (`dvd_core`, `gg_coprime`, `dvd_cores`).
* Nonvanishing: `F_+` is Eisenstein at 3 (`irred_Fp_aux`) and the
  reciprocal of `F_-` is Eisenstein at 3, hence `F_-` is irreducible
  over the rationals (`irred_of_reverse`, `irred_Fm_aux`). A common
  factor of an irreducible anchor with `P_a` would make it divide `P_a`:
  impossible by degree for `F_+`, and for `F_-` because it has a
  positive real root where `P_a` is positive (`Aplus_ne`, `Aminus_ne`).
* The certificates are gcds containing the positive `A_+(f)`, hence
  positive multiples of `g`; if `M^(-1) f` is integral then `D`
  divides `P_f(3)`, so `g = D` and each certificate is at least `D`
  (`claim`).
-/
import Collatz.G0Cycles.L2507_OppositeAnchorConsumer.Statement
import Collatz.G0Cycles.L2494_BalancedClosureStabilization.Proof

namespace Collatz.L2507

open Collatz.L2494 hiding statement claim

/-! The quotient identity `D * (M^(-1) a)_0 = P_a(3)` -/

section Quotient

variable {K E : ℕ} [NeZero K]

theorem acc_eq_sum (c : ℕ → ℚ) (m : ℕ) :
    acc c m = ∑ k ∈ Finset.range m, 3 ^ (m - 1 - k) * c k := by
  induction m with
  | zero => simp [acc]
  | succ m ih =>
    rw [acc, ih, Finset.sum_range_succ, Finset.mul_sum]
    have : ∀ k ∈ Finset.range m, 3 * (3 ^ (m - 1 - k) * c k) = 3 ^ (m + 1 - 1 - k) * c k := by
      intro k hk
      rw [Finset.mem_range] at hk
      rw [show m + 1 - 1 - k = (m - 1 - k) + 1 by omega, pow_succ]
      ring
    rw [Finset.sum_congr rfl this]
    simp

theorem D_qt (hD : 3 ^ K < 2 ^ E) (a : Fin K → ℤ) :
    ((2 : ℚ) ^ E - 3 ^ K) * qt K E a ⟨0, NeZero.pos K⟩ = (((polyP K E a).eval 3 : ℤ) : ℚ) := by
  have h := D_mul_xs (E := E) (qt K E a) 0
  have hz : xs (qt K E a) 0 = qt K E a ⟨0, NeZero.pos K⟩ := xs_fin (qt K E a) ⟨0, NeZero.pos K⟩
  have hM : (Mq K E).mulVec (qt K E a) = fun i => (a i : ℚ) := mulVec_inv_mulVec hD _
  rw [hz, hM, acc_eq_sum] at h
  rw [h]
  simp only [polyP, Polynomial.eval_finsetSum, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_pow, Polynomial.eval_X]
  rw [← Fin.sum_univ_eq_sum_range (fun k => (3 : ℚ) ^ (K - 1 - k) *
    ((2 : ℚ) ^ (T K E (0 + k) - T K E 0) * (a (idx K (0 + k)) : ℚ))) K]
  push_cast
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [zero_add, T_zero, Nat.sub_zero, idx_fin]
  ring

end Quotient

/-! The core of an integer -/

theorem core_mul (n : ℤ) :
    core n * (2 ^ n.natAbs.factorization 2 * 3 ^ n.natAbs.factorization 3) = n.natAbs := by
  unfold core
  refine Nat.div_mul_cancel ?_
  refine Nat.Coprime.mul_dvd_of_dvd_of_dvd ?_ (Nat.ordProj_dvd _ 2) (Nat.ordProj_dvd _ 3)
  exact Nat.Coprime.pow _ _ (by norm_num)

theorem core_pos {n : ℤ} (hn : n ≠ 0) : 0 < core n := by
  have h := core_mul n
  rcases Nat.eq_zero_or_pos (core n) with h0 | h0
  · rw [h0, zero_mul] at h
    exact absurd (Int.natAbs_eq_zero.mp h.symm) hn
  · exact h0

theorem dvd_core {g : ℕ} {n : ℤ} (hg : (g : ℤ) ∣ n) (h2 : Nat.Coprime g 2)
    (h3 : Nat.Coprime g 3) : g ∣ core n := by
  have h := core_mul n
  have hg' : g ∣ n.natAbs := Int.natCast_dvd.mp hg
  rw [← h] at hg'
  refine (Nat.Coprime.mul_right (Nat.Coprime.pow_right _ h2) (Nat.Coprime.pow_right _ h3)).dvd_of_dvd_mul_right hg'

/-! Divisibility of resultants -/

theorem dvd_resultant (F P : Polynomial ℤ) (hF : F.natDegree ≠ 0) (g : ℤ)
    (hFg : g ∣ F.eval 3) (hPg : g ∣ P.eval 3) : g ∣ Polynomial.resultant F P := by
  obtain ⟨p, q, _, _, e⟩ :=
    Polynomial.exists_mul_add_mul_eq_C_resultant F P le_rfl le_rfl (Or.inl hF)
  have := congrArg (Polynomial.eval 3) e
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C] at this
  rw [← this]
  exact Dvd.dvd.add (hFg.mul_right _) (hPg.mul_right _)

section Divisibility

variable {K E : ℕ}

theorem natDegree_F0 (hK : 2 ≤ K) : (polyF0 K E).natDegree ≠ 0 := by
  unfold polyF0
  rw [Polynomial.natDegree_X_pow_sub_C]
  omega

theorem natDegree_Fp : (polyFp K E).natDegree ≠ 0 := by
  unfold polyFp
  rw [Polynomial.natDegree_X_pow_sub_C]
  omega

theorem natDegree_Fm (hK : 2 ≤ K) : (polyFm K E).natDegree ≠ 0 := by
  unfold polyFm
  rw [Polynomial.natDegree_sub_eq_left_of_natDegree_lt]
  · rw [Polynomial.natDegree_C_mul_X_pow _ _ (by norm_num)]
    omega
  · rw [Polynomial.natDegree_C_mul_X_pow _ _ (by norm_num), Polynomial.natDegree_C]
    omega

theorem eval_F0 : (polyF0 K E).eval 3 = -(2 ^ E - 3 ^ K) := by
  simp [polyF0]

theorem eval_Fp : (polyFp K E).eval 3 = -(3 * (2 ^ E - 3 ^ K)) := by
  simp [polyFp, pow_succ]
  ring

theorem eval_Fm (hK : 1 ≤ K) : (polyFm K E).eval 3 = -(2 ^ E - 3 ^ K) := by
  simp only [polyFm, Polynomial.eval_sub, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_pow, Polynomial.eval_X]
  rw [show K = (K - 1) + 1 by omega, pow_succ]
  simp
  ring

end Divisibility

/-! Divisibility of `P_(h_t)(3)` by `g` -/

section Anchor

variable {K E : ℕ}

theorem gg_dvd_D (f : Fin K → ℤ) : (gg K E f : ℤ) ∣ 2 ^ E - 3 ^ K :=
  Int.gcd_dvd_left _ _

theorem gg_dvd_P (f : Fin K → ℤ) : (gg K E f : ℤ) ∣ (polyP K E f).eval 3 :=
  Int.gcd_dvd_right _ _

theorem dvd_P_hh [NeZero K] (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K)
    {σ : (Fin K → ℤ) → (Fin K → ℤ)} (hσ : IsStabilization K E σ)
    {f : Fin K → ℤ} (hf : IsForcing f) (t : ℕ) :
    (gg K E f : ℤ) ∣ (polyP K E (hh σ f t)).eval 3 := by
  have hq := (quotient_greatest hD hK hσ (forcing_smul hf (2 ^ t) (by positivity))).1.1.1
    ⟨0, NeZero.pos K⟩
  obtain ⟨k, hk⟩ := hq
  rw [qt_smul] at hk
  have h1 := D_qt hD (hh σ f t)
  have h2 := D_qt hD f
  have hD' : (2 : ℚ) ^ E - 3 ^ K = (((2 ^ E - 3 ^ K : ℤ)) : ℚ) := by push_cast; ring
  have key : (polyP K E (hh σ f t)).eval 3 = 2 ^ t * (polyP K E f).eval 3 + (2 ^ E - 3 ^ K) * k := by
    have : (((polyP K E (hh σ f t)).eval 3 : ℤ) : ℚ) =
        2 ^ t * (((polyP K E f).eval 3 : ℤ) : ℚ) + (((2 ^ E - 3 ^ K : ℤ)) : ℚ) * k := by
      rw [← h1, ← h2, hD']
      simp only [hh]
      have hk' : qt K E (σ ((2 ^ t) • f)) ⟨0, NeZero.pos K⟩ =
          2 ^ t * qt K E f ⟨0, NeZero.pos K⟩ + k := by
        push_cast at hk
        linarith
      rw [hk']
      push_cast
      ring
    exact_mod_cast this
  rw [key]
  exact Dvd.dvd.add ((gg_dvd_P f).mul_left _) ((gg_dvd_D f).mul_right _)

end Anchor

/-! Irreducibility of the anchors over the rationals -/

theorem not3_pow2 (E : ℕ) : ¬ (3 : ℤ) ∣ 2 ^ E := by
  intro h
  have := Int.Prime.dvd_pow' (by norm_num : Nat.Prime 3) h
  omega

theorem irred_Fp_aux (K E : ℕ) : Irreducible
    ((Polynomial.X ^ (K + 1) - Polynomial.C (3 * 2 ^ E) : Polynomial ℤ).map
      (algebraMap ℤ ℚ)) := by
  have hmon : (Polynomial.X ^ (K + 1) - Polynomial.C (3 * 2 ^ E) : Polynomial ℤ).Monic := by
    apply Polynomial.monic_X_pow_sub_C
    omega
  have hnd : (Polynomial.X ^ (K + 1) - Polynomial.C (3 * 2 ^ E) : Polynomial ℤ).natDegree =
      K + 1 :=
    Polynomial.natDegree_X_pow_sub_C
  have hprime : (Ideal.span {(3 : ℤ)}).IsPrime :=
    (Ideal.span_singleton_prime (by norm_num)).mpr Int.prime_three
  have heis : (Polynomial.X ^ (K + 1) - Polynomial.C (3 * 2 ^ E) : Polynomial ℤ).IsEisensteinAt
      (Ideal.span {(3 : ℤ)}) := by
    refine ⟨hmon.leadingCoeff ▸ ?_, ?_, ?_⟩
    · rw [Ideal.mem_span_singleton]
      norm_num
    · intro n hn
      rw [hnd] at hn
      rw [Polynomial.coeff_sub, Polynomial.coeff_X_pow, Polynomial.coeff_C]
      split_ifs <;> simp_all [Ideal.mem_span_singleton]
    · simp only [Polynomial.coeff_sub, Polynomial.coeff_X_pow, Polynomial.coeff_C]
      simp
      rw [Ideal.span_singleton_pow, Ideal.mem_span_singleton]
      rintro ⟨c, hc⟩
      exact not3_pow2 E ⟨c, by omega⟩
  have hirr := heis.irreducible hprime hmon.isPrimitive (by omega)
  exact (Polynomial.IsPrimitive.Int.irreducible_iff_irreducible_map_cast hmon.isPrimitive).mp hirr

theorem irred_of_reverse {G : Polynomial ℚ} (h0 : G.coeff 0 ≠ 0) (h : Irreducible G.reverse) :
    Irreducible G := by
  have hG : G ≠ 0 := fun h' => h0 (by simp [h'])
  have hdeg : G.reverse.natDegree = G.natDegree := by
    rw [Polynomial.reverse_natDegree, Polynomial.natTrailingDegree_eq_zero.mpr (Or.inr h0)]
    rfl
  refine ⟨fun hu => h.not_isUnit ?_, fun a b hab => ?_⟩
  · rw [Polynomial.isUnit_iff_degree_eq_zero, Polynomial.degree_eq_natDegree
      (Polynomial.reverse_eq_zero.not.mpr hG), hdeg]
    have := Polynomial.natDegree_eq_zero_of_isUnit hu
    simp [this]
  · have ha : a.coeff 0 ≠ 0 := by
      intro h'
      apply h0
      rw [hab, Polynomial.mul_coeff_zero, h', zero_mul]
    have hb : b.coeff 0 ≠ 0 := by
      intro h'
      apply h0
      rw [hab, Polynomial.mul_coeff_zero, h', mul_zero]
    have hrev : G.reverse = a.reverse * b.reverse := by
      rw [hab]
      exact Polynomial.reverse_mul_of_domain a b
    have key : ∀ c : Polynomial ℚ, c.coeff 0 ≠ 0 → IsUnit c.reverse → IsUnit c := by
      intro c hc hu
      have h1 := Polynomial.natDegree_eq_zero_of_isUnit hu
      rw [Polynomial.reverse_natDegree,
        Polynomial.natTrailingDegree_eq_zero.mpr (Or.inr hc)] at h1
      have h2 : c.natDegree = 0 := by simpa using h1
      have hc0 : c ≠ 0 := fun h' => hc (by simp [h'])
      rw [Polynomial.isUnit_iff_degree_eq_zero, Polynomial.degree_eq_natDegree hc0, h2]
      rfl
    rcases h.isUnit_or_isUnit hrev with hu | hu
    · exact Or.inl (key a ha hu)
    · exact Or.inr (key b hb hu)

theorem irred_G_aux (K E : ℕ) (hK : 2 ≤ K) :
    Irreducible ((Polynomial.C 3 - Polynomial.C (2 ^ E) * Polynomial.X ^ (K - 1) :
      Polynomial ℤ).map (algebraMap ℤ ℚ)) := by
  have hQ : (2 : ℤ) ^ E ≠ 0 := by positivity
  have hnd : (Polynomial.C 3 - Polynomial.C (2 ^ E) * Polynomial.X ^ (K - 1) :
      Polynomial ℤ).natDegree = K - 1 := by
    rw [Polynomial.natDegree_sub_eq_right_of_natDegree_lt]
    · exact Polynomial.natDegree_C_mul_X_pow _ _ hQ
    · rw [Polynomial.natDegree_C, Polynomial.natDegree_C_mul_X_pow _ _ hQ]
      omega
  have hprime : (Ideal.span {(3 : ℤ)}).IsPrime :=
    (Ideal.span_singleton_prime (by norm_num)).mpr Int.prime_three
  have hc0 : (Polynomial.C 3 - Polynomial.C (2 ^ E) * Polynomial.X ^ (K - 1) :
      Polynomial ℤ).coeff 0 = 3 := by
    rw [Polynomial.coeff_sub, Polynomial.coeff_C_zero, Polynomial.coeff_C_mul,
      Polynomial.coeff_X_pow, if_neg (by omega)]
    simp
  have hcl : (Polynomial.C 3 - Polynomial.C (2 ^ E) * Polynomial.X ^ (K - 1) :
      Polynomial ℤ).coeff (K - 1) = -(2 ^ E) := by
    rw [Polynomial.coeff_sub, Polynomial.coeff_C, Polynomial.coeff_C_mul,
      Polynomial.coeff_X_pow, if_neg (by omega), if_pos rfl]
    simp
  have hprim : (Polynomial.C 3 - Polynomial.C (2 ^ E) * Polynomial.X ^ (K - 1) :
      Polynomial ℤ).IsPrimitive := by
    intro r hr
    have h1 := (Polynomial.C_dvd_iff_dvd_coeff _ _).mp hr 0
    have h2 := (Polynomial.C_dvd_iff_dvd_coeff _ _).mp hr (K - 1)
    rw [hc0] at h1
    rw [hcl, dvd_neg] at h2
    have hcop : IsCoprime (3 : ℤ) (2 ^ E) :=
      IsCoprime.pow_right (Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num))
    exact hcop.isUnit_of_dvd' h1 h2
  have heis : (Polynomial.C 3 - Polynomial.C (2 ^ E) * Polynomial.X ^ (K - 1) :
      Polynomial ℤ).IsEisensteinAt (Ideal.span {(3 : ℤ)}) := by
    refine ⟨?_, ?_, ?_⟩
    · rw [Polynomial.leadingCoeff, hnd, hcl, Ideal.neg_mem_iff, Ideal.mem_span_singleton]
      exact not3_pow2 E
    · intro n hn
      rw [hnd] at hn
      simp only [Polynomial.coeff_sub, Polynomial.coeff_C, Polynomial.coeff_C_mul,
        Polynomial.coeff_X_pow]
      split_ifs <;> simp_all [Ideal.mem_span_singleton]
    · rw [hc0, Ideal.span_singleton_pow, Ideal.mem_span_singleton]
      omega
  have hirr := heis.irreducible hprime hprim (by omega)
  exact (Polynomial.IsPrimitive.Int.irreducible_iff_irreducible_map_cast hprim).mp hirr

theorem irred_Fm_aux (K E : ℕ) (hK : 2 ≤ K) :
    Irreducible ((Polynomial.C 3 * Polynomial.X ^ (K - 1) - Polynomial.C (2 ^ E) :
      Polynomial ℤ).map (algebraMap ℤ ℚ)) := by
  have hmap : ((Polynomial.C 3 * Polynomial.X ^ (K - 1) - Polynomial.C (2 ^ E) :
      Polynomial ℤ).map (algebraMap ℤ ℚ)) =
      Polynomial.C 3 * Polynomial.X ^ (K - 1) - Polynomial.C (2 ^ E) := by
    rw [Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow,
      Polynomial.map_X, Polynomial.map_C]
    simp
  have hGmap : ((Polynomial.C 3 - Polynomial.C (2 ^ E) * Polynomial.X ^ (K - 1) :
      Polynomial ℤ).map (algebraMap ℤ ℚ)) =
      Polynomial.C 3 - Polynomial.C (2 ^ E) * Polynomial.X ^ (K - 1) := by
    rw [Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_C,
      Polynomial.map_pow, Polynomial.map_X]
    simp
  have hnd : (Polynomial.C 3 * Polynomial.X ^ (K - 1) - Polynomial.C (2 ^ E) :
      Polynomial ℚ).natDegree = K - 1 := by
    rw [Polynomial.natDegree_sub_eq_left_of_natDegree_lt]
    · exact Polynomial.natDegree_C_mul_X_pow _ _ (by norm_num)
    · rw [Polynomial.natDegree_C, Polynomial.natDegree_C_mul_X_pow _ _ (by norm_num)]
      omega
  rw [hmap]
  refine irred_of_reverse ?_ ?_
  · rw [Polynomial.coeff_sub, Polynomial.coeff_C, Polynomial.coeff_C_mul,
      Polynomial.coeff_X_pow, if_neg (by omega), if_pos rfl]
    simp
  · have hrev : (Polynomial.C 3 * Polynomial.X ^ (K - 1) - Polynomial.C (2 ^ E) :
        Polynomial ℚ).reverse =
        Polynomial.C 3 - Polynomial.C (2 ^ E) * Polynomial.X ^ (K - 1) := by
      rw [Polynomial.reverse, hnd, Polynomial.reflect_sub, Polynomial.reflect_C_mul_X_pow,
        Polynomial.reflect_C, Polynomial.revAt_le le_rfl]
      simp
    rw [hrev, ← hGmap]
    exact irred_G_aux K E hK

/-! Nonvanishing of the resultants -/

section Nonvanishing

variable {K E : ℕ}

theorem polyP_coeff (a : Fin K → ℤ) (i : Fin K) :
    (polyP K E a).coeff (K - 1 - (i : ℕ)) = a i * 2 ^ T K E i := by
  unfold polyP
  rw [Polynomial.finsetSum_coeff, Finset.sum_eq_single i]
  · rw [Polynomial.coeff_C_mul_X_pow, if_pos rfl]
  · intro j _ hji
    rw [Polynomial.coeff_C_mul_X_pow, if_neg]
    have hj := j.2
    have hi := i.2
    have : (j : ℕ) ≠ i := fun h => hji (Fin.ext h)
    omega
  · simp

theorem polyP_ne_zero {a : Fin K → ℤ} (ha : a ≠ 0) : polyP K E a ≠ 0 := by
  obtain ⟨i, hi⟩ := Function.ne_iff.mp ha
  intro h
  have := polyP_coeff (E := E) a i
  rw [h, Polynomial.coeff_zero] at this
  have h2 : (0 : ℤ) < 2 ^ T K E i := by positivity
  rcases mul_eq_zero.mp this.symm with h3 | h3
  · exact hi h3
  · omega

theorem natDegree_polyP_le (a : Fin K → ℤ) : (polyP K E a).natDegree ≤ K - 1 := by
  unfold polyP
  refine Polynomial.natDegree_sum_le_of_forall_le _ _ fun i _ => ?_
  exact (Polynomial.natDegree_C_mul_X_pow_le _ _).trans (Nat.sub_le _ _)

theorem aeval_polyP_pos {a : Fin K → ℤ} (ha : ∀ i, 0 ≤ a i) (hne : a ≠ 0) (α : ℝ)
    (hα : 0 < α) : 0 < Polynomial.aeval α (polyP K E a) := by
  obtain ⟨i0, hi0⟩ := Function.ne_iff.mp hne
  have hpos : 0 < a i0 := lt_of_le_of_ne (ha i0) (Ne.symm hi0)
  unfold polyP
  simp only [map_sum, map_mul, Polynomial.aeval_C, map_pow, Polynomial.aeval_X]
  refine Finset.sum_pos' (fun i _ => ?_) ⟨i0, Finset.mem_univ _, ?_⟩
  · have := ha i
    have : (0 : ℝ) ≤ a i := by exact_mod_cast this
    positivity
  · have : (0 : ℝ) < a i0 := by exact_mod_cast hpos
    positivity

theorem map_resultant (F P : Polynomial ℤ) :
    Polynomial.resultant (F.map (algebraMap ℤ ℚ)) (P.map (algebraMap ℤ ℚ)) =
      algebraMap ℤ ℚ (Polynomial.resultant F P) := by
  have hinj : Function.Injective (algebraMap ℤ ℚ) := RingHom.injective_int _
  have h := Polynomial.resultant_map_map F P F.natDegree P.natDegree (algebraMap ℤ ℚ)
  show Polynomial.resultant (F.map (algebraMap ℤ ℚ)) (P.map (algebraMap ℤ ℚ))
    (F.map (algebraMap ℤ ℚ)).natDegree (P.map (algebraMap ℤ ℚ)).natDegree = _
  rw [Polynomial.natDegree_map_eq_of_injective hinj, Polynomial.natDegree_map_eq_of_injective hinj]
  exact h

theorem resultant_ne_zero (F P : Polynomial ℤ) (hirr : Irreducible (F.map (algebraMap ℤ ℚ)))
    (hndvd : ¬ F.map (algebraMap ℤ ℚ) ∣ P.map (algebraMap ℤ ℚ)) :
    Polynomial.resultant F P ≠ 0 := by
  intro h0
  have h1 := map_resultant F P
  rw [h0, map_zero, Polynomial.resultant_eq_zero_iff] at h1
  exact h1.2 (hirr.coprime_iff_not_dvd.mpr hndvd)

theorem exists_root (hK : 2 ≤ K) :
    ∃ α : ℝ, 0 < α ∧ 3 * α ^ (K - 1) = 2 ^ E := by
  refine ⟨((2 : ℝ) ^ E / 3) ^ (((K - 1 : ℕ) : ℝ)⁻¹), by positivity, ?_⟩
  rw [Real.rpow_inv_natCast_pow (by positivity) (by omega)]
  field_simp

theorem Aplus_ne (hK : 2 ≤ K) {a : Fin K → ℤ} (hne : a ≠ 0) :
    Polynomial.resultant (polyFp K E) (polyP K E a) ≠ 0 := by
  refine resultant_ne_zero _ _ (irred_Fp_aux K E) fun hd => ?_
  have hP : (polyP K E a).map (algebraMap ℤ ℚ) ≠ 0 :=
    (Polynomial.map_ne_zero_iff (RingHom.injective_int _)).mpr (polyP_ne_zero hne)
  have h1 := Polynomial.natDegree_le_of_dvd hd hP
  have hinj : Function.Injective (algebraMap ℤ ℚ) := RingHom.injective_int _
  rw [Polynomial.natDegree_map_eq_of_injective hinj, Polynomial.natDegree_map_eq_of_injective hinj]
    at h1
  have h2 := natDegree_polyP_le (E := E) a
  have h3 : (polyFp K E).natDegree = K + 1 := Polynomial.natDegree_X_pow_sub_C
  omega

theorem Aminus_ne (hK : 2 ≤ K) {a : Fin K → ℤ} (ha : ∀ i, 0 ≤ a i) (hne : a ≠ 0) :
    Polynomial.resultant (polyFm K E) (polyP K E a) ≠ 0 := by
  refine resultant_ne_zero _ _ (irred_Fm_aux K E hK) fun hd => ?_
  obtain ⟨α, hα, hroot⟩ := exists_root (E := E) hK
  obtain ⟨r, hr⟩ := hd
  have h1 := congrArg (Polynomial.aeval α) hr
  rw [map_mul, Polynomial.aeval_map_algebraMap] at h1
  have h2 : Polynomial.aeval α (polyFm K E) = 0 := by
    unfold polyFm
    simp only [map_sub, map_mul, Polynomial.aeval_C, map_pow, Polynomial.aeval_X]
    simp
    linarith
  rw [Polynomial.aeval_map_algebraMap, h2, zero_mul] at h1
  exact (aeval_polyP_pos (E := E) ha hne α hα).ne' h1

end Nonvanishing

/-! The certificates -/

section Certificates

variable {K E : ℕ}

theorem gg_coprime (hK : 1 ≤ K) (hE : 1 ≤ E) (f : Fin K → ℤ) :
    Nat.Coprime (gg K E f) 2 ∧ Nat.Coprime (gg K E f) 3 := by
  have hg := gg_dvd_D (K := K) (E := E) f
  constructor
  · refine Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr fun h2 => ?_)
    have h2' : (2 : ℤ) ∣ 2 ^ E - 3 ^ K := dvd_trans (by exact_mod_cast h2) hg
    have h3 : (2 : ℤ) ∣ 2 ^ E := dvd_pow_self 2 (by omega)
    have h4 : (2 : ℤ) ∣ 3 ^ K := by
      have := dvd_sub h3 h2'
      simpa using this
    have := Int.Prime.dvd_pow' Nat.prime_two h4
    omega
  · refine Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr fun h2 => ?_)
    have h2' : (3 : ℤ) ∣ 2 ^ E - 3 ^ K := dvd_trans (by exact_mod_cast h2) hg
    have h3 : (3 : ℤ) ∣ 3 ^ K := dvd_pow_self 3 (by omega)
    have h4 : (3 : ℤ) ∣ 2 ^ E := by
      have := dvd_add h2' h3
      simpa using this
    exact not3_pow2 E h4

theorem dvd_cores (hK : 2 ≤ K) (hE : 1 ≤ E) {f : Fin K → ℤ} {a : Fin K → ℤ}
    (hP : (gg K E f : ℤ) ∣ (polyP K E a).eval 3) :
    gg K E f ∣ Bcore K E a ∧ gg K E f ∣ Aplus K E a ∧ gg K E f ∣ Aminus K E a := by
  obtain ⟨h2, h3⟩ := gg_coprime (E := E) (by omega) hE f
  have hD := gg_dvd_D (K := K) (E := E) f
  refine ⟨dvd_core (dvd_resultant _ _ (natDegree_F0 hK) _ ?_ hP) h2 h3,
    dvd_core (dvd_resultant _ _ natDegree_Fp _ ?_ hP) h2 h3,
    dvd_core (dvd_resultant _ _ (natDegree_Fm hK) _ ?_ hP) h2 h3⟩
  · rw [eval_F0, dvd_neg]
    exact hD
  · rw [eval_Fp, dvd_neg]
    exact hD.mul_left 3
  · rw [eval_Fm (by omega), dvd_neg]
    exact hD

end Certificates

theorem claim : statement := by
  intro K E hK hE hD
  have hD' : 3 ^ K < 2 ^ E := by
    have : (3 : ℤ) ^ K < 2 ^ E := by linarith
    exact_mod_cast this
  have : NeZero K := ⟨by omega⟩
  refine ⟨fun a ha hne => ?_, ?_, fun σ hσ f hf => ?_⟩
  · exact ⟨core_pos (Aplus_ne hK hne), core_pos (Aminus_ne hK ha hne)⟩
  · have h : ∀ f : Fin K → ℤ, ∃ s, IsForcing f → Stable K E s ∧ Reaches K E f s := by
      intro f
      by_cases hf : IsForcing f
      · obtain ⟨s, hs, _⟩ := exists_unique_stable hD' hK hf
        exact ⟨s, fun _ => hs⟩
      · exact ⟨0, fun h => absurd h hf⟩
    choose σ hσ using h
    exact ⟨σ, hσ⟩
  · have hdiv : ∀ a : Fin K → ℤ, (a = f ∨ ∃ t : ℕ, a = hh σ f t) →
        gg K E f ∣ Bcore K E a ∧ gg K E f ∣ Aplus K E a ∧ gg K E f ∣ Aminus K E a := by
      intro a ha
      refine dvd_cores hK hE ?_
      rcases ha with rfl | ⟨t, rfl⟩
      · exact gg_dvd_P _
      · exact dvd_P_hh hD' hK hσ hf t
    have hne : f ≠ 0 := hf.2
    have hApos : 0 < Aplus K E f := core_pos (Aplus_ne hK hne)
    have hAmpos : 0 < Aminus K E f := core_pos (Aminus_ne hK hf.1 hne)
    have hf0 := hdiv f (Or.inl rfl)
    have hh0 := hdiv (hh σ f 0) (Or.inr ⟨0, rfl⟩)
    have hh1 := hdiv (hh σ f 1) (Or.inr ⟨1, rfl⟩)
    have hC2 : gg K E f ∣ cert2 K E σ f :=
      Nat.dvd_gcd hf0.2.1 (Nat.dvd_gcd hh0.1 (Nat.dvd_gcd hh0.2.1
        (Nat.dvd_gcd hh1.1 hh1.2.1)))
    have hCp : gg K E f ∣ certPm K E f := Nat.dvd_gcd hf0.2.1 hf0.2.2
    have hCp0 : gg K E f ∣ certPm0 K E σ f :=
      Nat.dvd_gcd hCp (Nat.dvd_gcd hh0.1 (Nat.dvd_gcd hh0.2.1 hh0.2.2))
    have hC2pos : 0 < cert2 K E σ f := Nat.gcd_pos_of_pos_left _ hApos
    have hCppos : 0 < certPm K E f := Nat.gcd_pos_of_pos_left _ hApos
    have hCp0pos : 0 < certPm0 K E σ f := Nat.gcd_pos_of_pos_left _ hCppos
    refine ⟨hdiv, ⟨hC2pos, hC2⟩, ⟨hCppos, hCp⟩, ⟨hCp0pos, hCp0⟩, fun hint => ?_⟩
    obtain ⟨k, hk⟩ := hint ⟨0, NeZero.pos K⟩
    have hq := D_qt hD' f
    have hk' : qt K E f ⟨0, NeZero.pos K⟩ = k := hk
    rw [hk'] at hq
    have hPf : (polyP K E f).eval 3 = (2 ^ E - 3 ^ K) * k := by
      have : (((polyP K E f).eval 3 : ℤ) : ℚ) = (((2 ^ E - 3 ^ K) * k : ℤ) : ℚ) := by
        rw [← hq]
        push_cast
        ring
      exact_mod_cast this
    have hDg : (2 ^ E - 3 ^ K : ℤ) ∣ (gg K E f : ℤ) :=
      Int.dvd_coe_gcd (dvd_refl _) (hPf ▸ dvd_mul_right _ _)
    have hgpos : (0 : ℤ) < gg K E f := by
      have : 0 < gg K E f := Int.gcd_pos_of_ne_zero_left _ (by omega)
      exact_mod_cast this
    have hDle : (2 ^ E - 3 ^ K : ℤ) ≤ gg K E f := Int.le_of_dvd hgpos hDg
    refine ⟨hDle.trans ?_, hDle.trans ?_, hDle.trans ?_⟩
    · exact_mod_cast Nat.le_of_dvd hC2pos hC2
    · exact_mod_cast Nat.le_of_dvd hCppos hCp
    · exact_mod_cast Nat.le_of_dvd hCp0pos hCp0

end Collatz.L2507
