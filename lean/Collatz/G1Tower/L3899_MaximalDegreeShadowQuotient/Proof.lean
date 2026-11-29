/-
Collatz/G1Tower/L3899_MaximalDegreeShadowQuotient/Proof.lean -- proof of
claim L3899.

Wiki claim: wiki/theory/g1_tower/L3899_maximal_degree_shadow_quotient (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Coordinates of the image: `iotaR_eq` and `iotaR_lin` rewrite the
  contact image as `(sum x_l, sum x_l F_(H-l))` in the weighted
  coordinates `x_l = 2^l a^(H-l) P_l`, with the integer vectors
  `(wgtN l, Gint l)` for the unit coefficients (`Gint_real`).
* The dual metric: `minnorm` / `Qmin_isLeast` give the minimum real lift
  `z^T D^(-1) z` (`Qmin_eq`, `Qmin_eq_inv`), with `det D = sum_(i<j)
  (F_i - F_j)^2 > 0` (`det_pos`, `dd_pos`).
* The exact lattice: the 2-adic tail bound `theta_add_partial` puts every
  unit image in the residue lattice (`Lat_sub`); the adjacent difference
  `2 I_l - a I_(l+1) = (0, 2^N f_r)` (`vert_mem`), the Bezout vector with
  first coordinate one (`bezout_mem`) and the exact valuation of the first
  nonzero deposit (`first_nonzero`) give the reverse inclusion
  (`Lres_sub_Lat`, `Lat_eq`).
* Transference: the lower bound uses the integer functionals of the
  minimizing shadow with Cauchy--Schwarz (`cs_ineq`, `lam2_lower`); the
  upper bound reduces a basis of the lattice by Gauss reduction
  (`reduced_basis`), compares its Gram determinant `2^(2E)/det D` with the
  dual numerator `(-u_2, u_1)` and the numerator bound `Dlow` (sign-sorted
  deposits, `abs_f_eq`, `eta_T`), giving `lam2_upper`, `log_interval`.
* Lower precisions: `shadow_scale`, `max_over_precision`.
* Integer banks: the height is `|Y| + S` by the cross-product bound
  (`hmin_int`); the root is strictly shortest (`bank_nonroot`,
  `bank_direction`) and `lam2` is the nonroot minimum (`bank_lam2`).
* Odd-denominator lifts: integer kernel vectors supported on three
  indices (`Kv`, `kernel_span`) with odd-denominator coefficients
  approximating the real minimizer (`kernel_approx`, `odd_lifts`).
* Cofinal rates: `rate_approx` compares `r_n` with `2 - log2 a - log2 h/n`;
  the rational case bounds `h` by the exact shadow (`hmin_rat`,
  `rate_rational`); the irrational case bounds `h` above by the
  pigeonhole shadow (`hmin_pigeon`) and below infinitely often by the
  consecutive-precision cross-product argument (`irr_frequent`),
  giving the liminf (`rate_irr_lower`, `rate_irr_upper`,
  `asymptotic_claims`).
-/
import Collatz.G1Tower.L3899_MaximalDegreeShadowQuotient.Statement

namespace Collatz.L3899

open Filter Topology Matrix

/-! ## Basic coordinates of the image -/

theorem sum_range_ext {N : ℕ} (P : Fin N → ℝ) (g : ℕ → ℝ) :
    ∑ l ∈ Finset.range N, ext P l * g l = ∑ l : Fin N, P l * g l := by
  rw [Finset.sum_range]
  refine Finset.sum_congr rfl fun l _ => ?_
  simp [ext, l.2]

theorem sum_tri (g : ℕ → ℕ → ℝ) (N : ℕ) :
    ∑ l ∈ Finset.range N, ∑ i ∈ Finset.range (l + 1), g i (l - i) =
      ∑ i ∈ Finset.range N, ∑ k ∈ Finset.range (N - i), g i k := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ, ih, Finset.sum_range_succ (fun i => ∑ k ∈ Finset.range (N + 1 - i), g i k)]
    have h1 : ∀ i ∈ Finset.range N, ∑ k ∈ Finset.range (N + 1 - i), g i k =
        ∑ k ∈ Finset.range (N - i), g i k + g i (N - i) := by
      intro i hi
      have : N + 1 - i = (N - i) + 1 := by have := Finset.mem_range.1 hi; omega
      rw [this, Finset.sum_range_succ]
    rw [Finset.sum_congr rfl h1, Finset.sum_add_distrib]
    simp only [Nat.sub_self, Finset.range_zero, Finset.sum_empty, add_zero, Nat.add_sub_cancel_left]
    rw [Finset.sum_range_succ (fun i => g i (N - i))]
    simp
    ring

/-- weight `2^l a^(H-l)` -/
noncomputable def wgt (s : Source) (N l : ℕ) : ℝ := 2 ^ l * (s.a : ℝ) ^ (N - 1 - l)

theorem normSq_eq (s : Source) (N : ℕ) (P : Fin N → ℝ) :
    normSq s N P = ∑ l : Fin N, (wgt s N l * P l) ^ 2 := rfl

theorem a_pow_mul_q_pow (s : Source) (ha : 0 < s.a) (N l : ℕ) (hl : l ≤ N - 1) :
    (s.a : ℝ) ^ (N - 1) * q s ^ l = wgt s N l := by
  have h0 : (s.a : ℝ) ≠ 0 := by exact_mod_cast ha.ne'
  unfold wgt q
  obtain ⟨k, hk⟩ : ∃ k, N - 1 = k + l := ⟨N - 1 - l, by omega⟩
  have hk2 : N - 1 - l = k := by omega
  rw [hk2, hk, div_pow, pow_add]
  field_simp

theorem iotaR_eq (s : Source) (ha : 0 < s.a) (N : ℕ) (P : Fin N → ℝ) :
    iotaR s N P = (∑ l : Fin N, wgt s N l * P l,
      ∑ l : Fin N, wgt s N l * P l * Fpart s (N - 1 - l)) := by
  unfold iotaR
  congr 1
  · rw [sum_range_ext P (fun l => q s ^ l), Finset.mul_sum]
    refine Finset.sum_congr rfl fun l _ => ?_
    have := a_pow_mul_q_pow s ha N l (by have := l.2; omega)
    rw [← this]; ring
  · have h1 : ∀ l ∈ Finset.range N, coefC s P l * q s ^ l =
        ∑ i ∈ Finset.range (l + 1), ext P i * (f s (l - i) : ℝ) * q s ^ (i + (l - i)) := by
      intro l _
      unfold coefC
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun i hi => ?_
      have : i + (l - i) = l := by have := Finset.mem_range.1 hi; omega
      rw [this]
    rw [Finset.sum_congr rfl h1]
    rw [sum_tri (fun i k => ext P i * (f s k : ℝ) * q s ^ (i + k)) N]
    rw [Finset.mul_sum, Finset.sum_range]
    refine Finset.sum_congr rfl fun i _ => ?_
    have hF : ∑ k ∈ Finset.range (N - i), ext P i * (f s k : ℝ) * q s ^ (i + k) =
        ext P i * q s ^ (i : ℕ) * Fpart s (N - 1 - i) := by
      unfold Fpart
      have : N - 1 - i + 1 = N - i := by have := i.2; omega
      rw [this, Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [pow_add]; ring
    rw [hF]
    have := a_pow_mul_q_pow s ha N i (by have := i.2; omega)
    simp only [ext, i.2, dite_true, Fin.eta]
    rw [← this]; ring

/-! ## The minimum-norm lift -/

theorem minnorm {n : ℕ} (G : Fin n → ℝ) (α β : ℝ) (hα : ∑ i, G i = α) (hβ : ∑ i, G i ^ 2 = β)
    (hd : 0 < n * β - α ^ 2) (z1 z2 : ℝ) :
    IsLeast {t : ℝ | ∃ x : Fin n → ℝ, ∑ i, x i = z1 ∧ ∑ i, x i * G i = z2 ∧ t = ∑ i, x i ^ 2}
      ((β * z1 ^ 2 - 2 * α * z1 * z2 + n * z2 ^ 2) / (n * β - α ^ 2)) := by
  set d := (n : ℝ) * β - α ^ 2 with hd'
  have hd0 : d ≠ 0 := hd.ne'
  set c1 := (β * z1 - α * z2) / d with hc1
  set c2 := (-α * z1 + n * z2) / d with hc2
  have hn : ∑ _i : Fin n, (1 : ℝ) = n := by simp
  have e1 : ∑ i, (c1 + c2 * G i) = z1 := by
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, hα]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [hc1, hc2]; field_simp; ring
  have e2 : ∑ i, (c1 + c2 * G i) * G i = z2 := by
    have : ∀ i, (c1 + c2 * G i) * G i = c1 * G i + c2 * G i ^ 2 := fun i => by ring
    simp only [this]
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hα, hβ]
    rw [hc1, hc2]; field_simp; ring
  have e3 : ∑ i, (c1 + c2 * G i) ^ 2 = c1 * z1 + c2 * z2 := by
    have : ∀ i, (c1 + c2 * G i) ^ 2 = c1 * (c1 + c2 * G i) + c2 * ((c1 + c2 * G i) * G i) :=
      fun i => by ring
    simp only [this]
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, e1, e2]
  have e4 : c1 * z1 + c2 * z2 = (β * z1 ^ 2 - 2 * α * z1 * z2 + n * z2 ^ 2) / d := by
    rw [hc1, hc2]; field_simp; ring
  refine ⟨⟨fun i => c1 + c2 * G i, e1, e2, by rw [e3, e4]⟩, ?_⟩
  rintro t ⟨x, hx1, hx2, rfl⟩
  rw [← e4]
  have h5 : ∑ i, x i * (c1 + c2 * G i) = c1 * z1 + c2 * z2 := by
    have : ∀ i, x i * (c1 + c2 * G i) = c1 * x i + c2 * (x i * G i) := fun i => by ring
    simp only [this]
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hx1, hx2]
  have h6 : ∑ i, (x i - (c1 + c2 * G i)) ^ 2 =
      ∑ i, x i ^ 2 - 2 * (c1 * z1 + c2 * z2) + (c1 * z1 + c2 * z2) := by
    have : ∀ i, (x i - (c1 + c2 * G i)) ^ 2 =
        x i ^ 2 - 2 * (x i * (c1 + c2 * G i)) + (c1 + c2 * G i) ^ 2 := fun i => by ring
    simp only [this]
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, h5, e3]
  have : 0 ≤ ∑ i, (x i - (c1 + c2 * G i)) ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  linarith

theorem wgt_pos (s : Source) (ha : 0 < s.a) (N l : ℕ) : 0 < wgt s N l := by
  unfold wgt; have : (0 : ℝ) < s.a := by exact_mod_cast ha
  positivity

theorem sum_fin_reflect (N : ℕ) (g : ℕ → ℝ) :
    ∑ l : Fin N, g (N - 1 - l) = ∑ j ∈ Finset.range N, g j := by
  rw [← Finset.sum_range (fun l => g (N - 1 - l)), Finset.sum_range_reflect (fun j => g j) N]

theorem Qmin_isLeast (s : Source) (ha : 0 < s.a) (N : ℕ)
    (hd : 0 < N * (∑ j ∈ Finset.range N, Fpart s j ^ 2) - (∑ j ∈ Finset.range N, Fpart s j) ^ 2)
    (z : ℝ × ℝ) :
    IsLeast {t : ℝ | ∃ P : Fin N → ℝ, iotaR s N P = z ∧ t = normSq s N P}
      (((∑ j ∈ Finset.range N, Fpart s j ^ 2) * z.1 ^ 2
        - 2 * (∑ j ∈ Finset.range N, Fpart s j) * z.1 * z.2 + N * z.2 ^ 2) /
        (N * (∑ j ∈ Finset.range N, Fpart s j ^ 2) - (∑ j ∈ Finset.range N, Fpart s j) ^ 2)) := by
  have hα : ∑ l : Fin N, Fpart s (N - 1 - l) = ∑ j ∈ Finset.range N, Fpart s j :=
    sum_fin_reflect N (fun j => Fpart s j)
  have hβ : ∑ l : Fin N, Fpart s (N - 1 - l) ^ 2 = ∑ j ∈ Finset.range N, Fpart s j ^ 2 :=
    sum_fin_reflect N (fun j => Fpart s j ^ 2)
  have key := minnorm (fun l : Fin N => Fpart s (N - 1 - l)) _ _ hα hβ hd z.1 z.2
  have hw := fun l : Fin N => wgt_pos s ha N l
  constructor
  · obtain ⟨⟨x, hx1, hx2, hx3⟩, -⟩ := key
    refine ⟨fun l => x l / wgt s N l, ?_, ?_⟩
    · rw [iotaR_eq s ha]
      have : ∀ l : Fin N, wgt s N l * (x l / wgt s N l) = x l := fun l => by
        field_simp [(hw l).ne']
      simp only [this]
      ext
      · exact hx1
      · simpa [mul_comm] using hx2
    · rw [hx3, normSq_eq]
      refine Finset.sum_congr rfl fun l _ => ?_
      congr 1
      field_simp [(hw l).ne']
  · rintro t ⟨P, hP, rfl⟩
    rw [iotaR_eq s ha] at hP
    obtain ⟨-, hlb⟩ := key
    have := hlb ⟨fun l => wgt s N l * P l, ?_, ?_, rfl⟩
    · rw [normSq_eq]; exact this
    · exact congrArg Prod.fst hP
    · have := congrArg Prod.snd hP
      simpa using this

theorem det_pos (s : Source) (N : ℕ) (i0 i1 : ℕ) (h0 : i0 < N) (h1 : i1 < N)
    (hne : Fpart s i0 ≠ Fpart s i1) :
    0 < N * (∑ j ∈ Finset.range N, Fpart s j ^ 2) - (∑ j ∈ Finset.range N, Fpart s j) ^ 2 := by
  have iden : (N : ℝ) * (∑ j ∈ Finset.range N, Fpart s j ^ 2) - (∑ j ∈ Finset.range N, Fpart s j) ^ 2
      = (1 / 2) * ∑ i ∈ Finset.range N, ∑ j ∈ Finset.range N, (Fpart s i - Fpart s j) ^ 2 := by
    have : ∀ i j : ℕ, (Fpart s i - Fpart s j) ^ 2 =
        Fpart s i ^ 2 + Fpart s j ^ 2 - 2 * (Fpart s i * Fpart s j) := fun i j => by ring
    simp only [this]
    simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range,
      nsmul_eq_mul, ← Finset.mul_sum, ← Finset.sum_mul]
    ring
  rw [iden]
  have hpos : 0 < ∑ i ∈ Finset.range N, ∑ j ∈ Finset.range N, (Fpart s i - Fpart s j) ^ 2 := by
    refine lt_of_lt_of_le ?_ (Finset.single_le_sum (f := fun i => ∑ j ∈ Finset.range N,
      (Fpart s i - Fpart s j) ^ 2) (fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _)
      (Finset.mem_range.2 h0))
    refine lt_of_lt_of_le ?_ (Finset.single_le_sum (f := fun j => (Fpart s i0 - Fpart s j) ^ 2)
      (fun j _ => sq_nonneg _) (Finset.mem_range.2 h1))
    exact sq_pos_of_ne_zero (sub_ne_zero.2 hne)
  linarith

/-- `D_12 = ∑ F_j`. -/
noncomputable def D1 (s : Source) (N : ℕ) : ℝ := ∑ j ∈ Finset.range N, Fpart s j

/-- `D_22 = ∑ F_j^2`. -/
noncomputable def D2 (s : Source) (N : ℕ) : ℝ := ∑ j ∈ Finset.range N, Fpart s j ^ 2

/-- `det D`. -/
noncomputable def dd (s : Source) (N : ℕ) : ℝ := N * D2 s N - D1 s N ^ 2

theorem Dmat_det (s : Source) (N : ℕ) : (Dmat s N).det = dd s N := by
  simp [Dmat, Matrix.det_fin_two, dd, D1, D2]; ring

theorem quad_inv (s : Source) (N : ℕ) (hd : dd s N ≠ 0) (z : ℝ × ℝ) :
    ![z.1, z.2] ⬝ᵥ ((Dmat s N)⁻¹ *ᵥ ![z.1, z.2]) =
      (D2 s N * z.1 ^ 2 - 2 * D1 s N * z.1 * z.2 + N * z.2 ^ 2) / dd s N := by
  rw [Matrix.inv_def, Dmat_det]
  simp [Matrix.adjugate_fin_two, Dmat, Matrix.mulVec, dotProduct, Fin.sum_univ_two, D1, D2]
  field_simp
  ring

theorem Qmin_eq (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (z : ℝ × ℝ) :
    Qmin s N z = (D2 s N * z.1 ^ 2 - 2 * D1 s N * z.1 * z.2 + N * z.2 ^ 2) / dd s N :=
  (Qmin_isLeast s ha N hd z).csInf_eq

theorem Qmin_eq_inv (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (z : ℝ × ℝ) :
    Qmin s N z = ![z.1, z.2] ⬝ᵥ ((Dmat s N)⁻¹ *ᵥ ![z.1, z.2]) := by
  rw [quad_inv s N hd.ne', Qmin_eq s ha N hd]

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

/-! ## 2-adic facts -/

theorem norm_int_le_iff (n : ℕ) (k : ℤ) : ‖(k : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ n ↔ (2 : ℤ) ^ n ∣ k := by
  have := Padic.norm_int_le_pow_iff_dvd (p := 2) k n
  simp only [Nat.cast_ofNat] at this
  rw [← this]
  simp [zpow_neg, inv_pow]

theorem norm_two : ‖(2 : ℚ_[2])‖ = 1 / 2 := by
  have := Padic.norm_p (p := 2)
  simpa using this

theorem norm_odd_nat (a : ℕ) (ha : Odd a) : ‖(a : ℚ_[2])‖ = 1 := by
  rw [Padic.norm_natCast_eq_one_iff]
  exact Nat.coprime_two_left.2 ha

theorem norm_q (s : Source) (ha : Odd s.a) : ‖(2 / (s.a : ℚ_[2]))‖ = 1 / 2 := by
  rw [norm_div, norm_two, norm_odd_nat s.a ha]; simp

theorem norm_f_le (s : Source) (j : ℕ) : ‖(f s j : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ Jprev s j := by
  rw [norm_int_le_iff]
  unfold f
  exact Dvd.dvd.mul_right (Dvd.intro_left _ rfl) _

/-- the terms `f_j q^j` in `ℚ_[2]` -/
noncomputable def gq (s : Source) (j : ℕ) : ℚ_[2] := (f s j : ℚ_[2]) * (2 / (s.a : ℚ_[2])) ^ j

theorem norm_gq_le (s : Source) (ha : Odd s.a) (j : ℕ) :
    ‖gq s j‖ ≤ (1 / 2 : ℝ) ^ (Jprev s j + j) := by
  unfold gq
  rw [norm_mul, norm_pow, norm_q s ha, pow_add]
  exact mul_le_mul_of_nonneg_right (norm_f_le s j) (by positivity)

theorem summable_gq (s : Source) (ha : Odd s.a) : Summable (gq s) := by
  apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
  rw [Nat.cofinite_eq_atTop]
  refine squeeze_zero_norm (fun j => (norm_gq_le s ha j).trans ?_) (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num : (1 / 2 : ℝ) < 1))
  exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)

theorem norm_tsum_le (g : ℕ → ℚ_[2]) (hs : Summable g) (B : ℝ) (h : ∀ j, ‖g j‖ ≤ B) :
    ‖∑' j, g j‖ ≤ B := by
  have hB : 0 ≤ B := (norm_nonneg _).trans (h 0)
  have hp : ∀ n, ‖∑ i ∈ Finset.range n, g i‖ ≤ B := by
    intro n
    induction n with
    | zero => simpa using hB
    | succ n ih =>
      rw [Finset.sum_range_succ]
      exact (IsUltrametricDist.norm_add_le_max _ _).trans (max_le ih (h n))
  exact le_of_tendsto' ((continuous_norm.tendsto _).comp hs.hasSum.tendsto_sum_nat) hp

theorem Jprev_ge (s : Source) (j : ℕ) (hj : 1 ≤ j) : s.e 0 ≤ Jprev s j := by
  unfold Jprev
  exact Finset.single_le_sum (f := s.e) (fun _ _ => Nat.zero_le _) (Finset.mem_range.2 hj)

theorem theta_add_partial (s : Source) (ha : Odd s.a) (m : ℕ) :
    ‖theta s + ∑ k ∈ Finset.range (m + 1), gq s k‖ ≤ (1 / 2 : ℝ) ^ (s.e 0 + m + 1) := by
  have hs := summable_gq s ha
  have h1 := hs.sum_add_tsum_nat_add (m + 1)
  have h2 : theta s + ∑ k ∈ Finset.range (m + 1), gq s k = -∑' i, gq s (i + (m + 1)) := by
    unfold theta
    change -∑' j, gq s j + _ = _
    rw [← h1]; ring
  rw [h2, norm_neg]
  refine norm_tsum_le _ ((summable_nat_add_iff (m + 1)).2 hs) _ fun i => ?_
  refine (norm_gq_le s ha _).trans ?_
  refine pow_le_pow_of_le_one (by norm_num) (by norm_num) ?_
  have := Jprev_ge s (i + (m + 1)) (by omega)
  omega

/-! ## The integer image -/

/-- the integer weight `2^l a^(H-l)` -/
def wgtN (s : Source) (N l : ℕ) : ℕ := 2 ^ l * s.a ^ (N - 1 - l)

/-- the integer second coordinate of the image of `q^l` -/
def Gint (s : Source) (N l : ℕ) : ℤ :=
  ∑ k ∈ Finset.range (N - l), f s k * 2 ^ (l + k) * (s.a : ℤ) ^ (N - 1 - l - k)

/-- `F_m` as a rational -/
def Frat (s : Source) (m : ℕ) : ℚ := ∑ k ∈ Finset.range (m + 1), (f s k : ℚ) * (2 / (s.a : ℚ)) ^ k

theorem wgtN_real (s : Source) (N l : ℕ) : ((wgtN s N l : ℕ) : ℝ) = wgt s N l := by
  simp [wgtN, wgt]

theorem Frat_real (s : Source) (m : ℕ) : ((Frat s m : ℚ) : ℝ) = Fpart s m := by
  simp [Frat, Fpart, q]

theorem Frat_padic (s : Source) (m : ℕ) :
    ((Frat s m : ℚ) : ℚ_[2]) = ∑ k ∈ Finset.range (m + 1), gq s k := by
  simp [Frat, gq]

theorem wgtN_mul_Frat (s : Source) (ha : 0 < s.a) (N l : ℕ) (hl : l < N) :
    (wgtN s N l : ℚ) * Frat s (N - 1 - l) = (Gint s N l : ℚ) := by
  have h0 : (s.a : ℚ) ≠ 0 := by exact_mod_cast ha.ne'
  unfold Frat Gint wgtN
  have hr : N - 1 - l + 1 = N - l := by omega
  rw [hr, Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl fun k hk => ?_
  have hk' := Finset.mem_range.1 hk
  obtain ⟨c, hc⟩ : ∃ c, N - 1 - l = c + k := ⟨N - 1 - l - k, by omega⟩
  have hc2 : N - 1 - l - k = c := by omega
  rw [hc2, hc, div_pow, pow_add, pow_add]
  field_simp

theorem Gint_real (s : Source) (ha : 0 < s.a) (N l : ℕ) (hl : l < N) :
    wgt s N l * Fpart s (N - 1 - l) = (Gint s N l : ℝ) := by
  rw [← wgtN_real, ← Frat_real]
  have := congrArg (fun x : ℚ => (x : ℝ)) (wgtN_mul_Frat s ha N l hl)
  simpa using this

theorem Gint_padic (s : Source) (ha : 0 < s.a) (N l : ℕ) (hl : l < N) :
    ((wgtN s N l : ℕ) : ℚ_[2]) * ∑ k ∈ Finset.range (N - 1 - l + 1), gq s k = (Gint s N l : ℚ_[2]) := by
  rw [← Frat_padic]
  have := congrArg (fun x : ℚ => (x : ℚ_[2])) (wgtN_mul_Frat s ha N l hl)
  simpa using this

theorem norm_wgtN (s : Source) (ha : Odd s.a) (N l : ℕ) :
    ‖((wgtN s N l : ℕ) : ℚ_[2])‖ = (1 / 2 : ℝ) ^ l := by
  unfold wgtN
  push_cast
  rw [norm_mul, norm_pow, norm_pow, norm_odd_nat s.a ha, norm_two]
  simp

theorem gen_norm (s : Source) (ha : Odd s.a) (N l : ℕ) (hl : l < N) :
    ‖((wgtN s N l : ℕ) : ℚ_[2]) * theta s + (Gint s N l : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ (N + s.e 0) := by
  have ha0 : 0 < s.a := ha.pos
  rw [← Gint_padic s ha0 N l hl, ← mul_add, norm_mul, norm_wgtN s ha]
  have := theta_add_partial s ha (N - 1 - l)
  calc (1 / 2 : ℝ) ^ l * ‖theta s + ∑ k ∈ Finset.range (N - 1 - l + 1), gq s k‖
      ≤ (1 / 2 : ℝ) ^ l * (1 / 2 : ℝ) ^ (s.e 0 + (N - 1 - l) + 1) :=
        mul_le_mul_of_nonneg_left this (by positivity)
    _ = (1 / 2 : ℝ) ^ (N + s.e 0) := by
        rw [← pow_add]; congr 1; omega

theorem iotaR_int (s : Source) (ha : 0 < s.a) (N : ℕ) (P : Fin N → ℤ) :
    iotaR s N (fun l => (P l : ℝ)) =
      (((∑ l : Fin N, (wgtN s N l : ℤ) * P l : ℤ) : ℝ),
       ((∑ l : Fin N, Gint s N l * P l : ℤ) : ℝ)) := by
  rw [iotaR_eq s ha]
  congr 1
  · push_cast
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [← wgtN_real]
  · push_cast
    refine Finset.sum_congr rfl fun l _ => ?_
    have := Gint_real s ha N l l.2
    rw [mul_assoc, mul_comm (P l : ℝ), ← mul_assoc, this]

/-- the integer image lattice -/
def ImgSpan (s : Source) (N : ℕ) : Submodule ℤ (ℤ × ℤ) :=
  Submodule.span ℤ (Set.range fun l : Fin N => ((wgtN s N l : ℤ), Gint s N l))

theorem real_pair_eq_iff (a b : ℤ) (m : ℕ) (z : ℤ × ℤ) :
    (((a : ℤ) : ℝ), ((b : ℤ) : ℝ)) = ((m : ℝ) * z.1, (m : ℝ) * z.2) ↔
      a = m * z.1 ∧ b = m * z.2 := by
  constructor
  · intro h
    have h1 := congrArg Prod.fst h
    have h2 := congrArg Prod.snd h
    simp only at h1 h2
    exact ⟨by exact_mod_cast h1, by exact_mod_cast h2⟩
  · rintro ⟨h1, h2⟩
    subst h1 h2
    push_cast; rfl

theorem sum_smul_pair {N : ℕ} (c : Fin N → ℤ) (w g : Fin N → ℤ) :
    ∑ i, c i • (w i, g i) = (∑ i, c i * w i, ∑ i, c i * g i) := by
  ext <;> simp [Prod.fst_sum, Prod.snd_sum]

theorem mem_Lat_iff (s : Source) (ha : 0 < s.a) (N : ℕ) (z : ℤ × ℤ) :
    z ∈ Lat s N ↔ ∃ m : ℕ, Odd m ∧ ((m : ℤ) • z) ∈ ImgSpan s N := by
  unfold Lat ImgSpan
  simp only [Set.mem_ofPred_eq]
  refine exists_congr fun m => and_congr_right fun _ => ?_
  rw [Submodule.mem_span_range_iff_exists_fun]
  constructor
  · rintro ⟨P, hP⟩
    rw [iotaR_int s ha, real_pair_eq_iff] at hP
    refine ⟨P, ?_⟩
    rw [sum_smul_pair (fun i => P i) (fun i => (wgtN s N i : ℤ)) (fun i => Gint s N i)]
    ext
    · simp only [Prod.smul_fst, smul_eq_mul]
      rw [← hP.1]; exact Finset.sum_congr rfl fun i _ => by ring
    · simp only [Prod.smul_snd, smul_eq_mul]
      rw [← hP.2]; exact Finset.sum_congr rfl fun i _ => by ring
  · rintro ⟨P, hP⟩
    refine ⟨P, ?_⟩
    rw [iotaR_int s ha, real_pair_eq_iff]
    rw [sum_smul_pair (fun i => P i) (fun i => (wgtN s N i : ℤ)) (fun i => Gint s N i)] at hP
    have h1 := congrArg Prod.fst hP
    have h2 := congrArg Prod.snd hP
    simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul] at h1 h2
    refine ⟨?_, ?_⟩
    · rw [← h1]; exact Finset.sum_congr rfl fun i _ => by ring
    · rw [← h2]; exact Finset.sum_congr rfl fun i _ => by ring

/-- the residue lattice `θ u + v ≡ 0 (mod 2^E)` as a submodule -/
noncomputable def Lres (s : Source) (E : ℕ) : Submodule ℤ (ℤ × ℤ) where
  carrier := {z | ‖(z.1 : ℚ_[2]) * theta s + (z.2 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ E}
  add_mem' := by
    intro x y hx hy
    simp only [Set.mem_ofPred_eq] at *
    have : ((x + y).1 : ℚ_[2]) * theta s + ((x + y).2 : ℚ_[2]) =
        ((x.1 : ℚ_[2]) * theta s + (x.2 : ℚ_[2])) + ((y.1 : ℚ_[2]) * theta s + (y.2 : ℚ_[2])) := by
      simp; ring
    rw [this]
    exact (IsUltrametricDist.norm_add_le_max _ _).trans (max_le hx hy)
  zero_mem' := by simp
  smul_mem' := by
    intro c x hx
    simp only [Set.mem_ofPred_eq] at *
    have : ((c • x).1 : ℚ_[2]) * theta s + ((c • x).2 : ℚ_[2]) =
        (c : ℚ_[2]) * ((x.1 : ℚ_[2]) * theta s + (x.2 : ℚ_[2])) := by
      simp; ring
    rw [this, norm_mul]
    calc ‖(c : ℚ_[2])‖ * _ ≤ 1 * _ := mul_le_mul_of_nonneg_right (Padic.norm_int_le_one c) (norm_nonneg _)
      _ ≤ _ := by rw [one_mul]; exact hx

theorem mem_Lres (s : Source) (E : ℕ) (z : ℤ × ℤ) :
    z ∈ Lres s E ↔ ‖(z.1 : ℚ_[2]) * theta s + (z.2 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ E := Iff.rfl

theorem ImgSpan_le (s : Source) (ha : Odd s.a) (N : ℕ) : ImgSpan s N ≤ Lres s (N + s.e 0) := by
  unfold ImgSpan
  rw [Submodule.span_le]
  rintro _ ⟨l, rfl⟩
  exact gen_norm s ha N l l.2

theorem Lat_sub (s : Source) (ha : Odd s.a) (N : ℕ) : Lat s N ⊆ (Lres s (N + s.e 0) : Set (ℤ × ℤ)) := by
  intro z hz
  obtain ⟨m, hm, hmz⟩ := (mem_Lat_iff s ha.pos N z).1 hz
  have h := ImgSpan_le s ha N hmz
  rw [SetLike.mem_coe, mem_Lres] at *
  have : (((m : ℤ) • z).1 : ℚ_[2]) * theta s + (((m : ℤ) • z).2 : ℚ_[2]) =
      (m : ℚ_[2]) * ((z.1 : ℚ_[2]) * theta s + (z.2 : ℚ_[2])) := by
    simp; ring
  rw [this, norm_mul, norm_odd_nat m hm, one_mul] at h
  exact h

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem unit_mem (s : Source) (N : ℕ) (l : Fin N) :
    ((wgtN s N l : ℤ), Gint s N l) ∈ ImgSpan s N :=
  Submodule.subset_span ⟨l, rfl⟩

theorem Fpart_succ (s : Source) (m : ℕ) :
    Fpart s (m + 1) = Fpart s m + (f s (m + 1) : ℝ) * q s ^ (m + 1) := by
  unfold Fpart
  rw [Finset.sum_range_succ _ (m + 1)]

theorem vert_mem (s : Source) (ha : 0 < s.a) (N r : ℕ) (hr1 : 1 ≤ r) (hrN : r ≤ N - 1) :
    ((0 : ℤ), (2 : ℤ) ^ N * f s r) ∈ ImgSpan s N := by
  obtain ⟨r', rfl⟩ : ∃ r', r = r' + 1 := ⟨r - 1, by omega⟩
  obtain ⟨l, hl⟩ : ∃ l, l = N - 1 - (r' + 1) := ⟨_, rfl⟩
  have hl1 : l + 1 < N := by omega
  have hl0 : l < N := by omega
  have hN : N = l + r' + 2 := by omega
  have hmem : (2 : ℤ) • ((wgtN s N l : ℤ), Gint s N l) -
      (s.a : ℤ) • ((wgtN s N (l + 1) : ℤ), Gint s N (l + 1)) ∈ ImgSpan s N :=
    Submodule.sub_mem _ (Submodule.smul_mem _ _ (unit_mem s N ⟨l, hl0⟩))
      (Submodule.smul_mem _ _ (unit_mem s N ⟨l + 1, hl1⟩))
  convert hmem using 1
  have e1 : N - 1 - l = r' + 1 := by omega
  have e2 : N - 1 - (l + 1) = r' := by omega
  have h0 : (s.a : ℝ) ≠ 0 := by exact_mod_cast ha.ne'
  ext
  · simp only [Prod.smul_fst, Prod.fst_sub, smul_eq_mul]
    unfold wgtN
    rw [e1, e2]
    push_cast
    ring
  · simp only [Prod.smul_snd, Prod.snd_sub, smul_eq_mul]
    have g1 := Gint_real s ha N l hl0
    have g2 := Gint_real s ha N (l + 1) hl1
    rw [e1] at g1
    rw [e2] at g2
    have : (((2 : ℤ) ^ N * f s (r' + 1) : ℤ) : ℝ) =
        (((2 : ℤ) * Gint s N l - s.a * Gint s N (l + 1) : ℤ) : ℝ) := by
      push_cast
      rw [← g1, ← g2, Fpart_succ]
      unfold wgt q
      rw [e1, e2, hN, div_pow]
      field_simp
      ring
    exact_mod_cast this

theorem f_eq_zero_iff (s : Source) (hη : s.η = 1 ∨ s.η = -1) (j : ℕ) : f s j = 0 ↔ s.e j = 0 := by
  unfold f
  have h1 : s.η ≠ 0 := by rcases hη with h | h <;> simp [h]
  have h2 : (2 : ℤ) ^ Jprev s j ≠ 0 := pow_ne_zero _ (by norm_num)
  constructor
  · intro h
    have h3 : (2 : ℤ) ^ s.e j - 1 = 0 := by
      rcases mul_eq_zero.1 h with h | h
      · exact absurd h (mul_ne_zero h1 h2)
      · exact h
    have : (2 : ℤ) ^ s.e j = 2 ^ 0 := by rw [pow_zero]; linarith
    exact Nat.pow_right_injective (le_refl 2) (by exact_mod_cast this)
  · intro h; simp [h]

theorem first_nonzero (s : Source) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) :
    ∃ (r : ℕ) (o : ℤ), 1 ≤ r ∧ r ≤ N - 1 ∧ Odd o ∧ f s r = 2 ^ s.e 0 * o := by
  classical
  have hP : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0 := by
    obtain ⟨j, h1, -, h3⟩ := hex; exact ⟨j, h1, h3⟩
  obtain ⟨j0, hj1, hj2, hj3⟩ := hex
  set r := Nat.find hP with hr
  have hrP : 1 ≤ r ∧ f s r ≠ 0 := Nat.find_spec hP
  have hrle : r ≤ j0 := Nat.find_min' hP ⟨hj1, hj3⟩
  have hzero : ∀ i, 1 ≤ i → i < r → s.e i = 0 := by
    intro i hi1 hir
    have := Nat.find_min hP hir
    have hf : f s i = 0 := by
      by_contra h; exact this ⟨hi1, h⟩
    exact (f_eq_zero_iff s hη i).1 hf
  have hJ : Jprev s r = s.e 0 := by
    unfold Jprev
    refine Finset.sum_eq_single_of_mem 0 (Finset.mem_range.2 (by omega)) fun i hi hi0 => ?_
    exact hzero i (by omega) (Finset.mem_range.1 hi)
  have her : s.e r ≠ 0 := fun h => hrP.2 ((f_eq_zero_iff s hη r).2 h)
  refine ⟨r, s.η * (2 ^ s.e r - 1), hrP.1, by omega, ?_, ?_⟩
  · have h2 : Odd ((2 : ℤ) ^ s.e r - 1) := by
      have : Even ((2 : ℤ) ^ s.e r) := Int.even_pow.2 ⟨even_two, by omega⟩
      exact this.sub_odd odd_one
    rcases hη with h | h
    · rw [h, one_mul]; exact h2
    · rw [h, neg_one_mul]; exact h2.neg
  · unfold f; rw [hJ]; ring

theorem bezout_mem (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N) :
    ∃ y : ℤ, ((1 : ℤ), y) ∈ ImgSpan s N := by
  have hc : IsCoprime ((s.a : ℤ) ^ (N - 1)) ((2 : ℤ) ^ (N - 1)) := by
    apply IsCoprime.pow
    have := Nat.isCoprime_iff_coprime.2 (Nat.coprime_two_right.2 ha)
    simpa using this
  obtain ⟨α, β, hab⟩ := hc
  have hm : α • ((wgtN s N (⟨0, by omega⟩ : Fin N) : ℤ), Gint s N (⟨0, by omega⟩ : Fin N)) +
      β • ((wgtN s N (⟨N - 1, by omega⟩ : Fin N) : ℤ), Gint s N (⟨N - 1, by omega⟩ : Fin N))
      ∈ ImgSpan s N :=
    Submodule.add_mem _ (Submodule.smul_mem _ _ (unit_mem s N _))
      (Submodule.smul_mem _ _ (unit_mem s N _))
  refine ⟨(α • ((wgtN s N (⟨0, by omega⟩ : Fin N) : ℤ), Gint s N (⟨0, by omega⟩ : Fin N)) +
      β • ((wgtN s N (⟨N - 1, by omega⟩ : Fin N) : ℤ), Gint s N (⟨N - 1, by omega⟩ : Fin N))).2, ?_⟩
  convert hm using 1
  ext
  · simp only [Prod.fst_add, Prod.smul_fst, smul_eq_mul]
    unfold wgtN
    simp
    linarith
  · rfl

theorem Lres_sub_Lat (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) :
    (Lres s (N + s.e 0) : Set (ℤ × ℤ)) ⊆ Lat s N := by
  intro z hz
  rw [SetLike.mem_coe, mem_Lres] at hz
  obtain ⟨r, o, hr1, hrN, ho, hfo⟩ := first_nonzero s hη N hex
  have hV := vert_mem s ha.pos N r hr1 hrN
  rw [hfo] at hV
  have hV' : ((0 : ℤ), (2 : ℤ) ^ (N + s.e 0) * o) ∈ ImgSpan s N := by
    convert hV using 2
    rw [pow_add]; ring
  obtain ⟨y, hy⟩ := bezout_mem s ha N hN
  have hyL := ImgSpan_le s ha N hy
  rw [mem_Lres] at hyL
  simp only [Int.cast_one, one_mul] at hyL
  -- divisibility of z.2 - z.1 * y
  have hd : (2 : ℤ) ^ (N + s.e 0) ∣ z.2 - z.1 * y := by
    rw [← norm_int_le_iff]
    have : ((z.2 - z.1 * y : ℤ) : ℚ_[2]) =
        ((z.1 : ℚ_[2]) * theta s + (z.2 : ℚ_[2])) - (z.1 : ℚ_[2]) * (theta s + (y : ℚ_[2])) := by
      push_cast; ring
    rw [this]
    rw [sub_eq_add_neg]
    refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le hz ?_)
    rw [norm_neg, norm_mul]
    calc ‖(z.1 : ℚ_[2])‖ * _ ≤ 1 * _ :=
          mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (norm_nonneg _)
      _ ≤ _ := by rw [one_mul]; exact hyL
  obtain ⟨t, ht⟩ := hd
  have hmem : (o • z) ∈ ImgSpan s N := by
    have : o • z = (o * z.1) • ((1 : ℤ), y) + t • ((0 : ℤ), (2 : ℤ) ^ (N + s.e 0) * o) := by
      ext
      · simp
      · simp only [Prod.fst_add, Prod.snd_add, Prod.smul_snd, smul_eq_mul]
        have : z.2 = z.1 * y + 2 ^ (N + s.e 0) * t := by linarith
        rw [this]; ring
    rw [this]
    exact Submodule.add_mem _ (Submodule.smul_mem _ _ hy) (Submodule.smul_mem _ _ hV')
  rw [mem_Lat_iff s ha.pos]
  refine ⟨o.natAbs, ?_, ?_⟩
  · rwa [Int.natAbs_odd]
  · rcases Int.natAbs_eq o with h | h
    · rw [← h]; exact hmem
    · have : ((o.natAbs : ℕ) : ℤ) = -o := by omega
      rw [this, neg_smul]
      exact Submodule.neg_mem _ hmem

theorem Lat_eq (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) :
    Lat s N = (Lres s (N + s.e 0) : Set (ℤ × ℤ)) :=
  Set.Subset.antisymm (Lat_sub s ha N) (Lres_sub_Lat s ha hη N hN hex)

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem q_pos (s : Source) (ha : 0 < s.a) : 0 < q s := by
  unfold q; have : (0 : ℝ) < s.a := by exact_mod_cast ha
  positivity

theorem Ssum_nonneg (s : Source) (ha : 0 < s.a) (N : ℕ) : 0 ≤ Ssum s N :=
  Finset.sum_nonneg fun k _ => mul_nonneg (abs_nonneg _) (pow_nonneg (q_pos s ha).le _)

theorem dd_pos (s : Source) (ha : 0 < s.a) (N : ℕ)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) : 0 < dd s N := by
  obtain ⟨j, h1, h2, h3⟩ := hex
  obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
  refine det_pos s N (i + 1) i (by omega) (by omega) ?_
  rw [Fpart_succ]
  have : (f s (i + 1) : ℝ) * q s ^ (i + 1) ≠ 0 :=
    mul_ne_zero (by exact_mod_cast h3) (pow_ne_zero _ (q_pos s ha).ne')
  intro h; apply this; linarith

theorem Qmin_nonneg (s : Source) (N : ℕ) (z : ℝ × ℝ) : 0 ≤ Qmin s N z := by
  apply Real.sInf_nonneg
  rintro _ ⟨P, -, rfl⟩
  exact Finset.sum_nonneg fun l _ => sq_nonneg _

/-- `d(A,b)^2 = ∑_(j<N) (A + b F_j)^2` -/
noncomputable def dsq (s : Source) (N : ℕ) (A b : ℝ) : ℝ :=
  ∑ j ∈ Finset.range N, (A + b * Fpart s j) ^ 2

theorem dsq_eq (s : Source) (N : ℕ) (A b : ℝ) :
    dsq s N A b = N * A ^ 2 + 2 * A * b * D1 s N + b ^ 2 * D2 s N := by
  unfold dsq D1 D2
  have : ∀ j, (A + b * Fpart s j) ^ 2 = A ^ 2 + 2 * A * b * Fpart s j + b ^ 2 * Fpart s j ^ 2 :=
    fun j => by ring
  simp only [this, Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
    ← Finset.mul_sum]

theorem cs_ineq (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (A b : ℝ) (z : ℝ × ℝ) :
    (A * z.1 + b * z.2) ^ 2 ≤ dsq s N A b * Qmin s N z := by
  rw [Qmin_eq s ha N hd, dsq_eq, mul_div_assoc', le_div_iff₀ hd]
  have hdd : dd s N = N * D2 s N - D1 s N ^ 2 := rfl
  rw [hdd]
  nlinarith [sq_nonneg (z.1 * (D1 s N * A + D2 s N * b) - z.2 * (N * A + D1 s N * b))]

theorem abs_cs (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (A b : ℝ) (z : ℤ × ℤ) :
    |A * z.1 + b * z.2| ≤ Real.sqrt (dsq s N A b) * qnorm s N z := by
  have h := cs_ineq s ha N hd A b ((z.1 : ℝ), (z.2 : ℝ))
  have hdsq : 0 ≤ dsq s N A b := Finset.sum_nonneg fun j _ => sq_nonneg _
  unfold qnorm
  rw [← Real.sqrt_mul hdsq]
  exact Real.abs_le_sqrt h

theorem abs_Fpart_le (s : Source) (ha : 0 < s.a) (N j : ℕ) (hj : j < N) :
    |Fpart s j| ≤ Ssum s N := by
  unfold Fpart Ssum
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  have : ∀ k ∈ Finset.range (j + 1), |(f s k : ℝ) * q s ^ k| = |(f s k : ℝ)| * q s ^ k := by
    intro k _
    rw [abs_mul, abs_of_nonneg (pow_nonneg (q_pos s ha).le _)]
  rw [Finset.sum_congr rfl this]
  exact Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.range_subset_range.2 (by omega))
    (fun k _ _ => mul_nonneg (abs_nonneg _) (pow_nonneg (q_pos s ha).le _))

theorem dsq_le (s : Source) (ha : 0 < s.a) (N : ℕ) (A b : ℝ) (hb : 0 ≤ b) :
    dsq s N A b ≤ N * (|A| + b * Ssum s N) ^ 2 := by
  unfold dsq
  calc ∑ j ∈ Finset.range N, (A + b * Fpart s j) ^ 2
      ≤ ∑ j ∈ Finset.range N, (|A| + b * Ssum s N) ^ 2 := by
        refine Finset.sum_le_sum fun j hj => ?_
        have h1 := abs_Fpart_le s ha N j (Finset.mem_range.1 hj)
        refine sq_le_sq' ?_ ?_
        · have := neg_abs_le A
          have := (abs_le.1 (show |b * Fpart s j| ≤ b * Ssum s N by
            rw [abs_mul, abs_of_nonneg hb]; exact mul_le_mul_of_nonneg_left h1 hb)).1
          linarith [abs_nonneg A, le_abs_self A]
        · have := le_abs_self A
          have := (abs_le.1 (show |b * Fpart s j| ≤ b * Ssum s N by
            rw [abs_mul, abs_of_nonneg hb]; exact mul_le_mul_of_nonneg_left h1 hb)).2
          linarith
    _ = N * (|A| + b * Ssum s N) ^ 2 := by simp

theorem Ssum_pos (s : Source) (ha : 0 < s.a) (N : ℕ)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) : 0 < Ssum s N := by
  obtain ⟨j, h1, h2, h3⟩ := hex
  unfold Ssum
  refine lt_of_lt_of_le ?_ (Finset.single_le_sum (f := fun k => |(f s k : ℝ)| * q s ^ k)
    (fun k _ => mul_nonneg (abs_nonneg _) (pow_nonneg (q_pos s ha).le _))
    (Finset.mem_range.2 (by omega : j < N)))
  exact mul_pos (abs_pos.2 (by exact_mod_cast h3)) (pow_pos (q_pos s ha) _)

theorem Tval_pos (s : Source) (ha : 0 < s.a) (N : ℕ)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) : 0 < Tval s N := by
  obtain ⟨j, h1, h2, h3⟩ := hex
  obtain ⟨N', rfl⟩ : ∃ N', N = N' + 1 := ⟨N - 1, by omega⟩
  unfold Tval Ssum
  rw [Finset.sum_range_succ' _ N']
  simp only [pow_zero, mul_one]
  have : 0 < ∑ k ∈ Finset.range N', |(f s (k + 1) : ℝ)| * q s ^ (k + 1) := by
    refine lt_of_lt_of_le ?_ (Finset.single_le_sum (f := fun k => |(f s (k + 1) : ℝ)| * q s ^ (k + 1))
      (fun k _ => mul_nonneg (abs_nonneg _) (pow_nonneg (q_pos s ha).le _))
      (Finset.mem_range.2 (by omega : j - 1 < N')))
    have : j - 1 + 1 = j := by omega
    simp only [this]
    exact mul_pos (abs_pos.2 (by exact_mod_cast h3)) (pow_pos (q_pos s ha) _)
  linarith

theorem min_height (S : ℝ) (hS : 0 < S) (P : ℤ → ℤ → Prop) (h0 : ∃ A b : ℤ, 1 ≤ b ∧ P A b) :
    ∃ A b : ℤ, 1 ≤ b ∧ P A b ∧
      ∀ A' b' : ℤ, 1 ≤ b' → P A' b' → |(A : ℝ)| + b * S ≤ |(A' : ℝ)| + b' * S := by
  obtain ⟨A0, b0, hb0, hP0⟩ := h0
  set g : ℤ × ℤ → ℝ := fun p => |(p.1 : ℝ)| + p.2 * S with hg
  set X0 : Set (ℤ × ℤ) := {p | 1 ≤ p.2 ∧ P p.1 p.2 ∧ g p ≤ g (A0, b0)} with hX0
  obtain ⟨K, hK⟩ : ∃ K : ℕ, g (A0, b0) ≤ K ∧ g (A0, b0) / S ≤ K := by
    refine ⟨⌈g (A0, b0)⌉₊ + ⌈g (A0, b0) / S⌉₊, ?_, ?_⟩
    · push_cast; linarith [Nat.le_ceil (g (A0, b0)), Nat.le_ceil (g (A0, b0) / S),
        Nat.cast_nonneg (α := ℝ) ⌈g (A0, b0) / S⌉₊]
    · push_cast; linarith [Nat.le_ceil (g (A0, b0)), Nat.le_ceil (g (A0, b0) / S),
        Nat.cast_nonneg (α := ℝ) ⌈g (A0, b0)⌉₊]
  have hfin : X0.Finite := by
    refine (Set.finite_Icc ((-(K : ℤ)), (1 : ℤ)) ((K : ℤ), (K : ℤ))).subset ?_
    rintro ⟨A, b⟩ ⟨hb, hP, hle⟩
    have hb' : (1 : ℝ) ≤ b := by exact_mod_cast hb
    have h1 : |(A : ℝ)| ≤ K := by
      have : |(A : ℝ)| ≤ g (A, b) := by
        simp only [hg]; have : 0 ≤ (b : ℝ) * S := by positivity
        linarith
      linarith [hK.1]
    have h2 : (b : ℝ) ≤ K := by
      have : (b : ℝ) * S ≤ g (A0, b0) := by
        have : g (A, b) = |(A : ℝ)| + b * S := rfl
        linarith [abs_nonneg (A : ℝ)]
      have : (b : ℝ) ≤ g (A0, b0) / S := by rw [le_div_iff₀ hS]; exact this
      linarith [hK.2]
    have h1' : |A| ≤ K := by exact_mod_cast (by simpa using h1 : |(A : ℝ)| ≤ (K : ℝ))
    have h2' : b ≤ K := by exact_mod_cast h2
    simp only [Set.mem_Icc, Prod.mk_le_mk]
    exact ⟨⟨by linarith [neg_abs_le A], hb⟩, ⟨by linarith [le_abs_self A], h2'⟩⟩
  obtain ⟨p, hpX, hpmin⟩ := Set.exists_min_image X0 g hfin ⟨(A0, b0), hb0, hP0, le_refl _⟩
  refine ⟨p.1, p.2, hpX.1, hpX.2.1, ?_⟩
  intro A' b' hb' hP'
  by_cases h : g (A', b') ≤ g (A0, b0)
  · exact hpmin (A', b') ⟨hb', hP', h⟩
  · exact hpX.2.2.trans (lt_of_not_ge h).le

theorem shadow_exists (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N) :
    ∃ A b : ℤ, 1 ≤ b ∧ Shadow s (N + s.e 0) A b := by
  obtain ⟨y, hy⟩ := bezout_mem s ha N hN
  have hyL := ImgSpan_le s ha N hy
  rw [mem_Lres] at hyL
  simp only [Int.cast_one, one_mul] at hyL
  refine ⟨-y, 1, le_refl _, ?_⟩
  unfold Shadow
  have : ((-y : ℤ) : ℚ_[2]) - ((1 : ℤ) : ℚ_[2]) * theta s = -(theta s + (y : ℚ_[2])) := by
    push_cast; ring
  rw [this, norm_neg]; exact hyL

theorem hmin_spec (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) :
    ∃ A b : ℤ, 1 ≤ b ∧ Shadow s (N + s.e 0) A b ∧ hmin s N = |(A : ℝ)| + b * Ssum s N ∧
      ∀ A' b' : ℤ, 1 ≤ b' → Shadow s (N + s.e 0) A' b' →
        |(A : ℝ)| + b * Ssum s N ≤ |(A' : ℝ)| + b' * Ssum s N := by
  obtain ⟨A, b, hb, hsh, hmn⟩ := min_height (Ssum s N) (Ssum_pos s ha.pos N hex)
    (fun A b => Shadow s (N + s.e 0) A b) (shadow_exists s ha N hN)
  refine ⟨A, b, hb, hsh, ?_, hmn⟩
  unfold hmin
  refine IsLeast.csInf_eq ⟨⟨A, b, hb, hsh, rfl⟩, ?_⟩
  rintro x ⟨A', b', hb', hsh', rfl⟩
  exact hmn A' b' hb' hsh'

theorem shadow_dvd (s : Source) (E : ℕ) (A b : ℤ) (z : ℤ × ℤ) (hsh : Shadow s E A b)
    (hz : z ∈ Lres s E) : (2 : ℤ) ^ E ∣ A * z.1 + b * z.2 := by
  rw [← norm_int_le_iff]
  rw [mem_Lres] at hz
  have : ((A * z.1 + b * z.2 : ℤ) : ℚ_[2]) =
      (z.1 : ℚ_[2]) * ((A : ℚ_[2]) - (b : ℚ_[2]) * theta s) +
        (b : ℚ_[2]) * ((z.1 : ℚ_[2]) * theta s + (z.2 : ℚ_[2])) := by
    push_cast; ring
  rw [this]
  refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le ?_ ?_)
  · rw [norm_mul]
    calc ‖(z.1 : ℚ_[2])‖ * _ ≤ 1 * _ :=
          mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (norm_nonneg _)
      _ ≤ _ := by rw [one_mul]; exact hsh
  · rw [norm_mul]
    calc ‖(b : ℚ_[2])‖ * _ ≤ 1 * _ :=
          mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (norm_nonneg _)
      _ ≤ _ := by rw [one_mul]; exact hz

theorem lam2_lower (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) :
    (2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * hmin s N) ≤ lam2 s N := by
  have hd := dd_pos s ha.pos N hex
  have hS := Ssum_pos s ha.pos N hex
  obtain ⟨A, b, hb, hsh, hmineq, -⟩ := hmin_spec s ha N hN hex
  have hbR : (1 : ℝ) ≤ b := by exact_mod_cast hb
  have hhpos : 0 < hmin s N := by
    rw [hmineq]; have : 0 < (b : ℝ) * Ssum s N := by positivity
    linarith [abs_nonneg (A : ℝ)]
  have hsq : 0 < Real.sqrt N := Real.sqrt_pos.2 (by exact_mod_cast (by omega : 0 < N))
  have key : ∀ z : ℤ × ℤ, z ∈ Lres s (N + s.e 0) → A * z.1 + b * z.2 ≠ 0 →
      (2 : ℝ) ^ (N + s.e 0) ≤ Real.sqrt N * hmin s N * qnorm s N z := by
    intro z hz hne
    have hdv := shadow_dvd s _ A b z hsh hz
    have h1 : (2 : ℤ) ^ (N + s.e 0) ≤ |A * z.1 + b * z.2| :=
      Int.le_of_dvd (abs_pos.2 hne) ((dvd_abs _ _).2 hdv)
    have h1' : (2 : ℝ) ^ (N + s.e 0) ≤ |(A : ℝ) * z.1 + b * z.2| := by exact_mod_cast h1
    have h2 := abs_cs s ha.pos N hd A b z
    have h3 : Real.sqrt (dsq s N A b) ≤ Real.sqrt N * hmin s N := by
      rw [hmineq]
      calc Real.sqrt (dsq s N A b) ≤ Real.sqrt (N * (|(A : ℝ)| + b * Ssum s N) ^ 2) :=
            Real.sqrt_le_sqrt (dsq_le s ha.pos N A b (by linarith))
        _ = _ := by
            rw [Real.sqrt_mul (by positivity), Real.sqrt_sq (by positivity)]
    calc (2 : ℝ) ^ (N + s.e 0) ≤ _ := h1'
      _ ≤ _ := h2
      _ ≤ _ := mul_le_mul_of_nonneg_right h3 (Real.sqrt_nonneg _)
  obtain ⟨y, hy⟩ := bezout_mem s ha N hN
  have hyL : ((1 : ℤ), y) ∈ Lres s (N + s.e 0) := ImgSpan_le s ha N hy
  have hE : ((0 : ℤ), (2 : ℤ) ^ (N + s.e 0)) ∈ Lres s (N + s.e 0) := by
    rw [mem_Lres]
    simp only [Int.cast_zero, zero_mul, zero_add]
    rw [norm_int_le_iff]
  have hne : (Set.Nonempty {r : ℝ | ∃ u ∈ Lat s N, ∃ v ∈ Lat s N, u.1 * v.2 ≠ u.2 * v.1 ∧
      qnorm s N u ≤ r ∧ qnorm s N v ≤ r}) := by
    refine ⟨max (qnorm s N (1, y)) (qnorm s N (0, 2 ^ (N + s.e 0))), (1, y), ?_,
      (0, 2 ^ (N + s.e 0)), ?_, ?_, le_max_left _ _, le_max_right _ _⟩
    · rw [Lat_eq s ha hη N hN hex]; exact hyL
    · rw [Lat_eq s ha hη N hN hex]; exact hE
    · simp
  unfold lam2
  refine le_csInf hne ?_
  rintro r ⟨u, hu, v, hv, hdet, hru, hrv⟩
  rw [Lat_eq s ha hη N hN hex] at hu hv
  rw [div_le_iff₀ (by positivity)]
  by_cases h0u : A * u.1 + b * u.2 = 0
  · by_cases h0v : A * v.1 + b * v.2 = 0
    · exfalso; apply hdet
      have : b * (u.1 * v.2 - u.2 * v.1) = 0 := by
        have : b * (u.1 * v.2 - u.2 * v.1) = u.1 * (A * v.1 + b * v.2) - v.1 * (A * u.1 + b * u.2) := by ring
        rw [this, h0u, h0v]; ring
      have hb0 : b ≠ 0 := by omega
      have := (mul_eq_zero.1 this).resolve_left hb0
      linarith
    · have := key v hv h0v
      have h4 : (2 : ℝ) ^ (N + s.e 0) ≤ Real.sqrt N * hmin s N * r :=
        this.trans (mul_le_mul_of_nonneg_left hrv (by positivity))
      linarith
  · have := key u hu h0u
    have h4 : (2 : ℝ) ^ (N + s.e 0) ≤ Real.sqrt N * hmin s N * r :=
      this.trans (mul_le_mul_of_nonneg_left hru (by positivity))
    linarith

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem abs_f_eq (s : Source) (hη : s.η = 1 ∨ s.η = -1) (k : ℕ) :
    |(f s k : ℝ)| = (s.η : ℝ) * f s k := by
  unfold f
  have h2 : (0 : ℝ) ≤ (2 : ℝ) ^ s.e k - 1 := by
    have : (1 : ℝ) ≤ 2 ^ s.e k := one_le_pow₀ (by norm_num)
    linarith
  rcases hη with h | h <;> rw [h]
  · push_cast
    rw [abs_of_nonneg (by positivity)]
    · ring
  · push_cast
    rw [abs_of_nonpos (by nlinarith [pow_pos (by norm_num : (0:ℝ) < 2) (Jprev s k)])]
    ring

theorem eta_T (s : Source) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 1 ≤ N) :
    (s.η : ℝ) * (Fpart s (N - 1) - Fpart s 0) = Tval s N := by
  obtain ⟨N', rfl⟩ : ∃ N', N = N' + 1 := ⟨N - 1, by omega⟩
  unfold Tval Ssum Fpart
  simp only [Nat.add_sub_cancel, Finset.sum_range_one, pow_zero, mul_one, zero_add]
  rw [mul_sub, Finset.mul_sum, abs_f_eq s hη 0]
  congr 1
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [abs_f_eq s hη k]; ring

theorem shadow_shift (s : Source) (E : ℕ) (A k : ℤ) (h : Shadow s E A 1) :
    Shadow s E (A - 2 ^ E * k) 1 := by
  unfold Shadow at *
  have : ((A - 2 ^ E * k : ℤ) : ℚ_[2]) - ((1 : ℤ) : ℚ_[2]) * theta s =
      ((A : ℚ_[2]) - ((1 : ℤ) : ℚ_[2]) * theta s) + (-(2 ^ E * k : ℤ) : ℤ) := by
    push_cast; ring
  rw [this]
  refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le h ?_)
  rw [norm_int_le_iff]
  exact ⟨-k, by ring⟩

theorem centered_shadow (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N) :
    ∃ A0 : ℤ, |(A0 : ℝ)| ≤ (2 : ℝ) ^ (N + s.e 0) / 2 ∧ Shadow s (N + s.e 0) A0 1 := by
  obtain ⟨y, hy⟩ := bezout_mem s ha N hN
  have hyL := ImgSpan_le s ha N hy
  rw [mem_Lres] at hyL
  simp only [Int.cast_one, one_mul] at hyL
  have h1 : Shadow s (N + s.e 0) (-y) 1 := by
    unfold Shadow
    have : ((-y : ℤ) : ℚ_[2]) - ((1 : ℤ) : ℚ_[2]) * theta s = -(theta s + (y : ℚ_[2])) := by
      push_cast; ring
    rw [this, norm_neg]; exact hyL
  set E := N + s.e 0 with hE
  have hE1 : 1 ≤ E := by omega
  obtain ⟨E', hE'⟩ : ∃ E', E = E' + 1 := ⟨E - 1, by omega⟩
  set M : ℤ := 2 ^ E with hM
  have hMpos : 0 < M := by positivity
  have hM2 : M = 2 * 2 ^ E' := by rw [hM, hE', pow_succ]; ring
  set A1 := -y
  set c : ℤ := A1 + 2 ^ E' with hc
  refine ⟨(c % M) - 2 ^ E', ?_, ?_⟩
  · have h0 : 0 ≤ c % M := Int.emod_nonneg _ hMpos.ne'
    have h1' : c % M < M := Int.emod_lt_of_pos _ hMpos
    have hpos : (0 : ℤ) < 2 ^ E' := by positivity
    rw [abs_le]
    have hR : (M : ℝ) = (2 : ℝ) ^ E := by rw [hM]; push_cast; rfl
    have a1 : (-(M : ℝ) / 2) ≤ (((c % M) - 2 ^ E' : ℤ) : ℝ) := by
      have : -(2 ^ E' : ℤ) ≤ (c % M) - 2 ^ E' := by linarith
      have h' : ((-(2 ^ E' : ℤ) : ℤ) : ℝ) ≤ (((c % M) - 2 ^ E' : ℤ) : ℝ) := by exact_mod_cast this
      have : ((2 ^ E' : ℤ) : ℝ) = (M : ℝ) / 2 := by
        rw [hM2]; push_cast; ring
      push_cast at h' this ⊢
      linarith
    have a2 : (((c % M) - 2 ^ E' : ℤ) : ℝ) ≤ (M : ℝ) / 2 := by
      have h1'' : c % M < 2 * 2 ^ E' := by rw [← hM2]; exact h1'
      have : (c % M) - 2 ^ E' ≤ 2 ^ E' := by linarith
      have h' : (((c % M) - 2 ^ E' : ℤ) : ℝ) ≤ ((2 ^ E' : ℤ) : ℝ) := by exact_mod_cast this
      have : ((2 ^ E' : ℤ) : ℝ) = (M : ℝ) / 2 := by
        rw [hM2]; push_cast; ring
      linarith
    rw [← hR]
    exact ⟨by linarith, a2⟩
  · have : (c % M) - 2 ^ E' = A1 - M * (c / M) := by
      rw [Int.emod_def]; rw [hc]; ring
    rw [this]
    exact shadow_shift s E A1 (c / M) h1

theorem hmin_le (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) :
    hmin s N ≤ (2 : ℝ) ^ (N + s.e 0) / 2 + Ssum s N := by
  obtain ⟨A, b, hb, hsh, hmineq, hmn⟩ := hmin_spec s ha N hN hex
  obtain ⟨A0, hA0, hsh0⟩ := centered_shadow s ha N hN
  have := hmn A0 1 (le_refl _) hsh0
  rw [hmineq]
  push_cast at this
  linarith

theorem Kval_ge_one (s : Source) (ha : 0 < s.a) (N : ℕ)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) : 1 ≤ Kval s N := by
  unfold Kval
  have := Tval_pos s ha N hex
  have : 0 ≤ 2 * |(f s 0 : ℝ)| / Tval s N := by positivity
  linarith

theorem shadow_neg (s : Source) (E : ℕ) (A b : ℤ) (h : Shadow s E A b) : Shadow s E (-A) (-b) := by
  unfold Shadow at *
  have : ((-A : ℤ) : ℚ_[2]) - ((-b : ℤ) : ℚ_[2]) * theta s = -((A : ℚ_[2]) - (b : ℚ_[2]) * theta s) := by
    push_cast; ring
  rw [this, norm_neg]; exact h

theorem dsq_neg (s : Source) (N : ℕ) (A b : ℝ) : dsq s N (-A) (-b) = dsq s N A b := by
  unfold dsq
  refine Finset.sum_congr rfl fun j _ => ?_
  ring

theorem Dlow_pos (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (A b : ℤ) (hb : 1 ≤ b)
    (hsh : Shadow s (N + s.e 0) A b) :
    hmin s N ≤ |(A : ℝ)| + b * Ssum s N ∧
      (|(A : ℝ)| + b * Ssum s N) ^ 2 ≤ 5 * Kval s N ^ 2 * dsq s N A b := by
  have hq := q_pos s ha.pos
  obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN hex
  have hle : hmin s N ≤ |(A : ℝ)| + b * Ssum s N := by rw [hmineq]; exact hmn A b hb hsh
  refine ⟨hle, ?_⟩
  have hbR : (1 : ℝ) ≤ b := by exact_mod_cast hb
  have hT := Tval_pos s ha.pos N hex
  have hSdef : Ssum s N = Tval s N + |(f s 0 : ℝ)| := by unfold Tval; ring
  set T := Tval s N with hTdef
  set f0 := |(f s 0 : ℝ)| with hf0
  set F := Fpart s (N - 1) with hF
  have hF0 : Fpart s 0 = (f s 0 : ℝ) := by simp [Fpart]
  set x : ℝ := A + b * (f s 0 : ℝ) with hx
  set y : ℝ := A + b * F with hy
  have h1 : x ^ 2 + y ^ 2 ≤ dsq s N A b := by
    unfold dsq
    have hsub : ({0, N - 1} : Finset ℕ) ⊆ Finset.range N := by
      intro i hi; simp at hi; rcases hi with rfl | rfl <;> simp <;> omega
    have := Finset.sum_le_sum_of_subset_of_nonneg (f := fun j => (A + b * Fpart s j) ^ 2) hsub
      (fun j _ _ => sq_nonneg _)
    rw [Finset.sum_pair (by omega : (0 : ℕ) ≠ N - 1), hF0] at this
    exact this
  have h2 : |y - x| = b * T := by
    have : y - x = b * (F - Fpart s 0) := by rw [hF0]; ring
    rw [this, abs_mul, abs_of_nonneg (by linarith : (0 : ℝ) ≤ b)]
    congr 1
    have := eta_T s hη N (by omega)
    rw [← hTdef] at this
    rcases hη with h | h <;> rw [h] at this <;> push_cast at this
    · rw [abs_of_nonneg (by linarith)]; linarith
    · rw [abs_of_nonpos (by linarith)]; linarith
  have h3 : (|x| + b * T) ^ 2 ≤ 5 * (x ^ 2 + y ^ 2) := by
    have h4 : b * T ≤ |x| + |y| := by
      rw [← h2]
      calc |y - x| ≤ |y| + |x| := abs_sub _ _
        _ = _ := by ring
    have h5 : 0 ≤ |x| + b * T := by positivity
    calc (|x| + b * T) ^ 2 ≤ (2 * |x| + |y|) ^ 2 := by
          apply pow_le_pow_left₀ h5; linarith
      _ ≤ 5 * (x ^ 2 + y ^ 2) := by
          nlinarith [sq_nonneg (|x| - 2 * |y|), sq_abs x, sq_abs y]
  have h6 : |(A : ℝ)| + b * Ssum s N ≤ Kval s N * (|x| + b * T) := by
    unfold Kval
    rw [← hTdef, ← hf0]
    have hA : |(A : ℝ)| ≤ |x| + b * f0 := by
      have : (A : ℝ) = x - b * (f s 0 : ℝ) := by rw [hx]; ring
      rw [this]
      calc |x - b * (f s 0 : ℝ)| ≤ |x| + |b * (f s 0 : ℝ)| := abs_sub _ _
        _ = |x| + b * f0 := by rw [abs_mul, abs_of_nonneg (by linarith : (0 : ℝ) ≤ b)]
    have hK : (2 * f0 / T) * (b * T) = 2 * b * f0 := by field_simp
    have hK2 : (2 * f0 / T) * (b * T) ≤ (2 * f0 / T) * (|x| + b * T) :=
      mul_le_mul_of_nonneg_left (by linarith [abs_nonneg x]) (by positivity)
    rw [hSdef]
    nlinarith
  have hK1 : 0 ≤ |(A : ℝ)| + b * Ssum s N := by
    have := Ssum_nonneg s ha.pos N
    positivity
  calc (|(A : ℝ)| + b * Ssum s N) ^ 2 ≤ (Kval s N * (|x| + b * T)) ^ 2 :=
        pow_le_pow_left₀ hK1 h6 2
    _ = Kval s N ^ 2 * (|x| + b * T) ^ 2 := by ring
    _ ≤ Kval s N ^ 2 * (5 * (x ^ 2 + y ^ 2)) :=
        mul_le_mul_of_nonneg_left h3 (sq_nonneg _)
    _ ≤ Kval s N ^ 2 * (5 * dsq s N A b) :=
        mul_le_mul_of_nonneg_left (by linarith) (sq_nonneg _)
    _ = 5 * Kval s N ^ 2 * dsq s N A b := by ring

theorem Dlow (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (hS : Ssum s N ≤ (2 : ℝ) ^ (N + s.e 0))
    (A b : ℤ) (hsh : Shadow s (N + s.e 0) A b) (hne : A ≠ 0 ∨ b ≠ 0) :
    hmin s N ^ 2 ≤ 5 * Kval s N ^ 2 * dsq s N A b := by
  have hK1 := Kval_ge_one s ha.pos N hex
  have hh0 : 0 ≤ hmin s N := by
    obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN hex
    rw [hmineq]
    have := Ssum_nonneg s ha.pos N
    have : (1 : ℝ) ≤ b1 := by exact_mod_cast hb1
    positivity
  rcases lt_trichotomy b 0 with hb | hb | hb
  · have := Dlow_pos s ha hη N hN hex (-A) (-b) (by omega) (shadow_neg s _ A b hsh)
    have h2 := this.1
    have h3 := this.2
    rw [Int.cast_neg, Int.cast_neg, dsq_neg] at h3
    calc hmin s N ^ 2 ≤ (|((-A : ℤ) : ℝ)| + ((-b : ℤ) : ℝ) * Ssum s N) ^ 2 :=
          pow_le_pow_left₀ hh0 h2 2
      _ ≤ _ := by simpa using h3
  · subst hb
    have hA : A ≠ 0 := by simpa using hne
    have hdv : (2 : ℤ) ^ (N + s.e 0) ∣ A := by
      rw [← norm_int_le_iff]
      unfold Shadow at hsh
      simpa using hsh
    have h1 : (2 : ℤ) ^ (N + s.e 0) ≤ |A| := Int.le_of_dvd (abs_pos.2 hA) ((dvd_abs _ _).2 hdv)
    have h1' : (2 : ℝ) ^ (N + s.e 0) ≤ |(A : ℝ)| := by exact_mod_cast h1
    have hM := hmin_le s ha N hN hex
    have hNR : (2 : ℝ) ≤ N := by exact_mod_cast hN
    have hd : dsq s N A 0 = N * (A : ℝ) ^ 2 := by
      rw [dsq_eq]; ring
    simp only [Int.cast_zero]
    rw [hd]
    have hM0 : (0 : ℝ) < 2 ^ (N + s.e 0) := by positivity
    have hsq : ((2 : ℝ) ^ (N + s.e 0)) ^ 2 ≤ (A : ℝ) ^ 2 := by
      rw [← sq_abs (A : ℝ)]; exact pow_le_pow_left₀ hM0.le h1' 2
    have hh : hmin s N ≤ 3 * 2 ^ (N + s.e 0) := by linarith
    have : hmin s N ^ 2 ≤ (3 * 2 ^ (N + s.e 0)) ^ 2 := pow_le_pow_left₀ hh0 hh 2
    have hK2 : 1 ≤ Kval s N ^ 2 := by nlinarith
    have hNA : 2 * ((2 : ℝ) ^ (N + s.e 0)) ^ 2 ≤ N * (A : ℝ) ^ 2 :=
      mul_le_mul hNR hsq (by positivity) (by positivity) |>.trans_eq' rfl
    have hfin : 5 * (N * (A : ℝ) ^ 2) ≤ 5 * Kval s N ^ 2 * (N * (A : ℝ) ^ 2) := by
      have : 0 ≤ (N : ℝ) * (A : ℝ) ^ 2 := by positivity
      nlinarith
    nlinarith [sq_nonneg ((2 : ℝ) ^ (N + s.e 0))]
  · exact (Dlow_pos s ha hη N hN hex A b (by omega) hsh).2.trans' (pow_le_pow_left₀ hh0 (Dlow_pos s ha hη N hN hex A b (by omega) hsh).1 2)

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

/-- the quadratic form `Q` on integer vectors -/
noncomputable def Qz (s : Source) (N : ℕ) (z : ℤ × ℤ) : ℝ := Qmin s N ((z.1 : ℝ), (z.2 : ℝ))

/-- the associated bilinear form -/
noncomputable def Bil (s : Source) (N : ℕ) (u v : ℤ × ℤ) : ℝ :=
  (D2 s N * u.1 * v.1 - D1 s N * (u.1 * v.2 + u.2 * v.1) + N * u.2 * v.2) / dd s N

theorem Qz_eq (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (z : ℤ × ℤ) :
    Qz s N z = Bil s N z z := by
  unfold Qz Bil
  rw [Qmin_eq s ha N hd]
  congr 1; ring

theorem qnorm_sq (s : Source) (N : ℕ) (z : ℤ × ℤ) (h : 0 ≤ Qmin s N ((z.1 : ℝ), (z.2 : ℝ))) :
    qnorm s N z ^ 2 = Qz s N z := by
  unfold qnorm Qz; rw [Real.sq_sqrt h]

theorem Qz_add_smul (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (u v : ℤ × ℤ) (k : ℤ) :
    Qz s N (v + k • u) = Qz s N v + 2 * k * Bil s N u v + k ^ 2 * Qz s N u := by
  rw [Qz_eq s ha N hd, Qz_eq s ha N hd, Qz_eq s ha N hd]
  unfold Bil
  simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  push_cast
  field_simp
  ring

theorem Qz_smul (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (u : ℤ × ℤ) (k : ℤ) :
    Qz s N (k • u) = k ^ 2 * Qz s N u := by
  rw [Qz_eq s ha N hd, Qz_eq s ha N hd]
  unfold Bil
  simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  push_cast
  field_simp

theorem gram_identity (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (u v : ℤ × ℤ) :
    Qz s N u * Qz s N v - Bil s N u v ^ 2 = ((u.1 * v.2 - u.2 * v.1 : ℤ) : ℝ) ^ 2 / dd s N := by
  rw [Qz_eq s ha N hd, Qz_eq s ha N hd]
  unfold Bil
  have e : dd s N = N * D2 s N - D1 s N ^ 2 := rfl
  have hdne := hd.ne'
  push_cast
  field_simp
  rw [e]
  ring

theorem Qz_lower (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (hN : 1 ≤ N) (z : ℤ × ℤ) :
    (z.1 : ℝ) ^ 2 ≤ N * Qz s N z ∧ (z.2 : ℝ) ^ 2 ≤ D2 s N * Qz s N z := by
  have h1 := cs_ineq s ha N hd 1 0 ((z.1 : ℝ), (z.2 : ℝ))
  have h2 := cs_ineq s ha N hd 0 1 ((z.1 : ℝ), (z.2 : ℝ))
  rw [dsq_eq] at h1 h2
  unfold Qz
  constructor
  · simpa using h1
  · simpa using h2

theorem D2_pos (s : Source) (N : ℕ) (hd : 0 < dd s N) : 0 < D2 s N := by
  have e : dd s N = N * D2 s N - D1 s N ^ 2 := rfl
  have hN0 : (0 : ℝ) ≤ N := Nat.cast_nonneg _
  by_contra h
  have := mul_nonpos_of_nonneg_of_nonpos hN0 (not_lt.1 h)
  nlinarith [sq_nonneg (D1 s N)]

theorem Qz_pos (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (hN : 1 ≤ N) (z : ℤ × ℤ)
    (hz : z ≠ 0) : 0 < Qz s N z := by
  have hNR : (0 : ℝ) < N := by exact_mod_cast hN
  have hD2 := D2_pos s N hd
  obtain ⟨h1, h2⟩ := Qz_lower s ha N hd hN z
  by_contra hneg
  have hq : Qz s N z ≤ 0 := not_lt.1 hneg
  have hq0 : 0 ≤ Qz s N z := Qmin_nonneg s N _
  have : Qz s N z = 0 := le_antisymm hq hq0
  rw [this] at h1 h2
  have e1 : (z.1 : ℝ) = 0 := by nlinarith [sq_nonneg (z.1 : ℝ)]
  have e2 : (z.2 : ℝ) = 0 := by nlinarith [sq_nonneg (z.2 : ℝ)]
  apply hz
  ext
  · exact_mod_cast e1
  · exact_mod_cast e2

theorem basis_data (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N) :
    ∃ y : ℤ, ((1 : ℤ), y) ∈ Lres s (N + s.e 0) ∧
      ∀ z ∈ Lres s (N + s.e 0), ∃ q : ℤ, z = (z.1, z.1 * y + q * 2 ^ (N + s.e 0)) := by
  obtain ⟨y, hy⟩ := bezout_mem s ha N hN
  have hyL : ((1 : ℤ), y) ∈ Lres s (N + s.e 0) := ImgSpan_le s ha N hy
  refine ⟨y, hyL, fun z hz => ?_⟩
  have hyL' := hyL
  rw [mem_Lres] at hyL'
  rw [mem_Lres] at hz
  simp only [Int.cast_one, one_mul] at hyL'
  have hd : (2 : ℤ) ^ (N + s.e 0) ∣ z.2 - z.1 * y := by
    rw [← norm_int_le_iff]
    have : ((z.2 - z.1 * y : ℤ) : ℚ_[2]) =
        ((z.1 : ℚ_[2]) * theta s + (z.2 : ℚ_[2])) - (z.1 : ℚ_[2]) * (theta s + (y : ℚ_[2])) := by
      push_cast; ring
    rw [this, sub_eq_add_neg]
    refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le hz ?_)
    rw [norm_neg, norm_mul]
    calc ‖(z.1 : ℚ_[2])‖ * _ ≤ 1 * _ :=
          mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (norm_nonneg _)
      _ ≤ _ := by rw [one_mul]; exact hyL'
  obtain ⟨q, hq⟩ := hd
  refine ⟨q, ?_⟩
  ext
  · rfl
  · simp only; linarith

theorem zz_mem (s : Source) (ha : Odd s.a) (N : ℕ) (y : ℤ) (hy : ((1 : ℤ), y) ∈ Lres s (N + s.e 0))
    (p q : ℤ) : (p, p * y + q * 2 ^ (N + s.e 0)) ∈ Lres s (N + s.e 0) := by
  have hE : ((0 : ℤ), (2 : ℤ) ^ (N + s.e 0)) ∈ Lres s (N + s.e 0) := by
    rw [mem_Lres]
    simp only [Int.cast_zero, zero_mul, zero_add]
    rw [norm_int_le_iff]
  have := Submodule.add_mem _ (Submodule.smul_mem _ p hy) (Submodule.smul_mem _ q hE)
  convert this using 1
  ext <;> simp

theorem exists_min_vec (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N)
    (hd : 0 < dd s N) (y : ℤ) (hy : ((1 : ℤ), y) ∈ Lres s (N + s.e 0)) :
    ∃ u ∈ Lres s (N + s.e 0), u ≠ 0 ∧ ∀ z ∈ Lres s (N + s.e 0), z ≠ 0 → Qz s N u ≤ Qz s N z := by
  have hg := zz_mem s ha N y hy 0 1
  set g2 : ℤ × ℤ := (0, 0 * y + 1 * 2 ^ (N + s.e 0)) with hg2
  have hg2ne : g2 ≠ 0 := by
    intro h
    have := congrArg Prod.snd h
    simp [hg2] at this
  set R := Qz s N g2 with hR
  set X0 : Set (ℤ × ℤ) := {z | z ∈ Lres s (N + s.e 0) ∧ z ≠ 0 ∧ Qz s N z ≤ R} with hX0
  have hD2 := D2_pos s N hd
  obtain ⟨K, hK1, hK2⟩ : ∃ K : ℕ, (N : ℝ) * R ≤ K ∧ D2 s N * R ≤ K := by
    refine ⟨⌈(N : ℝ) * R⌉₊ + ⌈D2 s N * R⌉₊, ?_, ?_⟩
    · push_cast; linarith [Nat.le_ceil ((N : ℝ) * R), Nat.cast_nonneg (α := ℝ) ⌈D2 s N * R⌉₊]
    · push_cast; linarith [Nat.le_ceil (D2 s N * R), Nat.cast_nonneg (α := ℝ) ⌈(N : ℝ) * R⌉₊]
  have hfin : X0.Finite := by
    refine (Set.finite_Icc ((-(K : ℤ)), (-(K : ℤ))) ((K : ℤ), (K : ℤ))).subset ?_
    rintro ⟨a, b⟩ ⟨-, -, hle⟩
    obtain ⟨l1, l2⟩ := Qz_lower s ha.pos N hd (by omega) (a, b)
    simp only at l1 l2
    have hN0 : (0 : ℝ) ≤ N := Nat.cast_nonneg _
    have e1 : (a : ℝ) ^ 2 ≤ K := by
      calc (a : ℝ) ^ 2 ≤ N * Qz s N (a, b) := l1
        _ ≤ N * R := mul_le_mul_of_nonneg_left hle hN0
        _ ≤ K := hK1
    have e2 : (b : ℝ) ^ 2 ≤ K := by
      calc (b : ℝ) ^ 2 ≤ D2 s N * Qz s N (a, b) := l2
        _ ≤ D2 s N * R := mul_le_mul_of_nonneg_left hle hD2.le
        _ ≤ K := hK2
    have f1 : a ^ 2 ≤ K := by exact_mod_cast e1
    have f2 : b ^ 2 ≤ K := by exact_mod_cast e2
    have g1 : |a| ≤ K := by nlinarith [sq_abs a, abs_nonneg a]
    have g2' : |b| ≤ K := by nlinarith [sq_abs b, abs_nonneg b]
    simp only [Set.mem_Icc, Prod.mk_le_mk]
    exact ⟨⟨by linarith [neg_abs_le a], by linarith [neg_abs_le b]⟩,
      ⟨by linarith [le_abs_self a], by linarith [le_abs_self b]⟩⟩
  obtain ⟨u, hu, hmin⟩ := Set.exists_min_image X0 (Qz s N) hfin ⟨g2, hg, hg2ne, le_refl _⟩
  refine ⟨u, hu.1, hu.2.1, fun z hz hz0 => ?_⟩
  by_cases h : Qz s N z ≤ R
  · exact hmin z ⟨hz, hz0, h⟩
  · exact hu.2.2.trans (lt_of_not_ge h).le

theorem Bil_add_smul (s : Source) (ha : 0 < s.a) (N : ℕ) (hd : 0 < dd s N) (u v : ℤ × ℤ) (k : ℤ) :
    Bil s N u (v + k • u) = Bil s N u v + k * Qz s N u := by
  rw [Qz_eq s ha N hd]
  unfold Bil
  simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  push_cast
  ring

theorem reduced_basis (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N) (hd : 0 < dd s N) :
    ∃ u ∈ Lres s (N + s.e 0), ∃ v ∈ Lres s (N + s.e 0),
      u.1 * v.2 - u.2 * v.1 = 2 ^ (N + s.e 0) ∧ Qz s N u ≤ Qz s N v ∧
        |2 * Bil s N u v| ≤ Qz s N u := by
  obtain ⟨y, hy, hcoord⟩ := basis_data s ha N hN
  obtain ⟨u, huL, hu0, humin⟩ := exists_min_vec s ha N hN hd y hy
  obtain ⟨q, hq⟩ := hcoord u huL
  set M : ℤ := 2 ^ (N + s.e 0) with hM
  have hMpos : 0 < M := by positivity
  have hQu : 0 < Qz s N u := Qz_pos s ha.pos N hd (by omega) u hu0
  -- the coordinates are coprime
  obtain ⟨p, hp⟩ : ∃ p, p = u.1 := ⟨_, rfl⟩
  have hu : u = (p, p * y + q * M) := by rw [hp]; exact hq
  have hgcd : Int.gcd p q = 1 := by
    by_contra hg
    have hg0 : Int.gcd p q ≠ 0 := by
      intro h0
      rw [Int.gcd_eq_zero_iff] at h0
      apply hu0; rw [hu, h0.1, h0.2]; simp
    obtain ⟨g, hgdef⟩ : ∃ g : ℤ, g = (Int.gcd p q : ℤ) := ⟨_, rfl⟩
    obtain ⟨p', hp'⟩ := Int.gcd_dvd_left (a := p) (b := q)
    obtain ⟨q', hq'⟩ := Int.gcd_dvd_right (a := p) (b := q)
    rw [← hgdef] at hp' hq'
    have hg2 : (2 : ℤ) ≤ g := by
      have : 2 ≤ Int.gcd p q := by omega
      rw [hgdef]; exact_mod_cast this
    have hu' : u = g • (p', p' * y + q' * M) := by
      rw [hu]; ext
      · simp only [Prod.smul_fst, smul_eq_mul]; exact hp'
      · simp only [Prod.smul_snd, smul_eq_mul]; rw [hp', hq']; ring
    have hmem : (p', p' * y + q' * M) ∈ Lres s (N + s.e 0) := zz_mem s ha N y hy p' q'
    have hne' : (p', p' * y + q' * M) ≠ 0 := by
      intro h; apply hu0; rw [hu', h]; simp
    have h1 := humin _ hmem hne'
    have h2 : Qz s N u = (g : ℝ) ^ 2 * Qz s N (p', p' * y + q' * M) := by
      conv_lhs => rw [hu']
      rw [Qz_smul s ha.pos N hd]
    have h3 := Qz_pos s ha.pos N hd (by omega) _ hne'
    have h4 : (2 : ℝ) ≤ g := by exact_mod_cast hg2
    have h5 : (4 : ℝ) ≤ (g : ℝ) ^ 2 := by nlinarith
    nlinarith [mul_pos (by linarith : (0 : ℝ) < (g : ℝ) ^ 2 - 1) h3]
  -- Bezout
  have hb := Int.gcd_eq_gcd_ab p q
  rw [hgcd] at hb
  set a := Int.gcdA p q
  set b := Int.gcdB p q
  have hbez : p * a + q * b = 1 := by simpa [eq_comm] using hb
  set v0 : ℤ × ℤ := (-b, -b * y + a * M) with hv0
  have hv0L : v0 ∈ Lres s (N + s.e 0) := zz_mem s ha N y hy (-b) a
  have hdet0 : u.1 * v0.2 - u.2 * v0.1 = M := by
    rw [hu]; simp only [hv0]
    linear_combination M * hbez
  set B := Bil s N u v0 with hB
  set k : ℤ := -⌊B / Qz s N u + 1 / 2⌋ with hk
  have hrnd : |B + k * Qz s N u| ≤ Qz s N u / 2 := by
    have h1 := Int.floor_le (B / Qz s N u + 1 / 2)
    have h2 := Int.lt_floor_add_one (B / Qz s N u + 1 / 2)
    have e : B + k * Qz s N u = Qz s N u * (B / Qz s N u - ⌊B / Qz s N u + 1 / 2⌋) := by
      rw [hk]; push_cast; field_simp; ring
    have hr : |B / Qz s N u - ⌊B / Qz s N u + 1 / 2⌋| ≤ 1 / 2 := abs_le.2 ⟨by linarith, by linarith⟩
    rw [e, abs_mul, abs_of_pos hQu]
    calc Qz s N u * _ ≤ Qz s N u * (1 / 2) := mul_le_mul_of_nonneg_left hr hQu.le
      _ = _ := by ring
  set v : ℤ × ℤ := v0 + k • u with hv
  have hvL : v ∈ Lres s (N + s.e 0) := Submodule.add_mem _ hv0L (Submodule.smul_mem _ k huL)
  have hdet : u.1 * v.2 - u.2 * v.1 = M := by
    rw [hv]; simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    linear_combination hdet0
  have hv0ne : v ≠ 0 := by
    intro h; rw [h] at hdet; simp at hdet; omega
  refine ⟨u, huL, v, hvL, hdet, humin v hvL hv0ne, ?_⟩
  have : Bil s N u v = B + k * Qz s N u := Bil_add_smul s ha.pos N hd u v0 k
  rw [this, abs_mul, abs_two]
  linarith

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem lam2_upper (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (hS : Ssum s N ≤ (2 : ℝ) ^ (N + s.e 0)) :
    lam2 s N ≤ Real.sqrt (20 / 3) * Kval s N * (2 : ℝ) ^ (N + s.e 0) / hmin s N := by
  have hd := dd_pos s ha.pos N hex
  have hS0 := Ssum_pos s ha.pos N hex
  obtain ⟨u, huL, v, hvL, hdet, hQ, hB⟩ := reduced_basis s ha N hN hd
  obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN hex
  have hh0 : 0 < hmin s N := by
    rw [hmineq]
    have : (1 : ℝ) ≤ b1 := by exact_mod_cast hb1
    have : 0 < (b1 : ℝ) * Ssum s N := by positivity
    linarith [abs_nonneg (A1 : ℝ)]
  have hK1 := Kval_ge_one s ha.pos N hex
  have hM0 : (0 : ℝ) < 2 ^ (N + s.e 0) := by positivity
  have hu0 : u ≠ 0 := by
    intro h; rw [h] at hdet; simp at hdet
    exact absurd hdet.symm (by positivity)
  -- the dual numerator c = (-u2, u1)
  have hsh : Shadow s (N + s.e 0) (-u.2) u.1 := by
    unfold Shadow
    rw [mem_Lres] at huL
    have : ((-u.2 : ℤ) : ℚ_[2]) - (u.1 : ℚ_[2]) * theta s = -((u.1 : ℚ_[2]) * theta s + (u.2 : ℚ_[2])) := by
      push_cast; ring
    rw [this, norm_neg]; exact huL
  have hne : (-u.2 ≠ 0) ∨ u.1 ≠ 0 := by
    by_contra h; rw [not_or, not_not, not_not] at h
    apply hu0; ext <;> simp_all
  have hlow := Dlow s ha hη N hN hex hS (-u.2) u.1 hsh hne
  have hdsq : dsq s N ((-u.2 : ℤ) : ℝ) (u.1 : ℝ) = dd s N * Qz s N u := by
    rw [dsq_eq, Qz_eq s ha.pos N hd]
    unfold Bil
    have : dd s N ≠ 0 := hd.ne'
    push_cast
    field_simp
    ring
  have hgram := gram_identity s ha.pos N hd u v
  rw [hdet] at hgram
  have hQu : 0 < Qz s N u := Qz_pos s ha.pos N hd (by omega) u hu0
  have hKpos : 0 < Kval s N := by linarith
  -- bound on Q v
  have hB2 : Bil s N u v ^ 2 ≤ Qz s N u ^ 2 / 4 := by
    have := sq_le_sq' (by linarith [abs_le.1 hB]) (by linarith [abs_le.1 hB] : 2 * Bil s N u v ≤ Qz s N u)
    nlinarith
  have hcast : (((2 : ℤ) ^ (N + s.e 0) : ℤ) : ℝ) = (2 : ℝ) ^ (N + s.e 0) := by push_cast; rfl
  rw [hcast] at hgram
  have hQQ : Qz s N u ^ 2 ≤ Qz s N u * Qz s N v := by nlinarith
  have h34 : 3 / 4 * (Qz s N u * Qz s N v) ≤ ((2 : ℝ) ^ (N + s.e 0)) ^ 2 / dd s N := by
    rw [← hgram]; nlinarith
  have hQv0 : 0 ≤ Qz s N v := hQu.le.trans hQ
  have h35 : 3 / 4 * (Qz s N v * hmin s N ^ 2) ≤ 5 * Kval s N ^ 2 * ((2 : ℝ) ^ (N + s.e 0)) ^ 2 := by
    have h1 : 3 / 4 * (Qz s N u * Qz s N v) * dd s N ≤ ((2 : ℝ) ^ (N + s.e 0)) ^ 2 := by
      have := mul_le_mul_of_nonneg_right h34 hd.le
      rwa [div_mul_cancel₀ _ hd.ne'] at this
    have h2 : hmin s N ^ 2 ≤ 5 * Kval s N ^ 2 * (dd s N * Qz s N u) := by
      rw [← hdsq]; exact hlow
    have h3 : 3 / 4 * (Qz s N v * hmin s N ^ 2) ≤ 3 / 4 * (Qz s N v * (5 * Kval s N ^ 2 * (dd s N * Qz s N u))) := by
      nlinarith
    have h4 : 3 / 4 * (Qz s N v * (5 * Kval s N ^ 2 * (dd s N * Qz s N u))) =
        5 * Kval s N ^ 2 * (3 / 4 * (Qz s N u * Qz s N v) * dd s N) := by ring
    have h5 : 5 * Kval s N ^ 2 * (3 / 4 * (Qz s N u * Qz s N v) * dd s N) ≤
        5 * Kval s N ^ 2 * ((2 : ℝ) ^ (N + s.e 0)) ^ 2 :=
      mul_le_mul_of_nonneg_left h1 (by positivity)
    linarith
  have hQvle : Qz s N v ≤ (Real.sqrt (20 / 3) * Kval s N * (2 : ℝ) ^ (N + s.e 0) / hmin s N) ^ 2 := by
    rw [div_pow, mul_pow, mul_pow, Real.sq_sqrt (by norm_num), le_div_iff₀ (by positivity)]
    nlinarith
  have hqv : qnorm s N v ≤ Real.sqrt (20 / 3) * Kval s N * (2 : ℝ) ^ (N + s.e 0) / hmin s N := by
    unfold qnorm
    calc Real.sqrt (Qmin s N ((v.1 : ℝ), (v.2 : ℝ))) = Real.sqrt (Qz s N v) := rfl
      _ ≤ Real.sqrt ((Real.sqrt (20 / 3) * Kval s N * (2 : ℝ) ^ (N + s.e 0) / hmin s N) ^ 2) :=
          Real.sqrt_le_sqrt hQvle
      _ = _ := Real.sqrt_sq (by positivity)
  have hqu : qnorm s N u ≤ qnorm s N v := Real.sqrt_le_sqrt hQ
  have hmemU : u ∈ Lat s N := by rw [Lat_eq s ha hη N hN hex]; exact huL
  have hmemV : v ∈ Lat s N := by rw [Lat_eq s ha hη N hN hex]; exact hvL
  have hdet' : u.1 * v.2 ≠ u.2 * v.1 := by
    intro h; have : u.1 * v.2 - u.2 * v.1 = 0 := by linarith
    rw [hdet] at this; exact absurd this (by positivity)
  unfold lam2
  refine le_trans (csInf_le ⟨0, ?_⟩ ⟨u, hmemU, v, hmemV, hdet', hqu, le_refl _⟩) hqv
  rintro r ⟨u', -, v', -, -, h1, -⟩
  exact (Real.sqrt_nonneg _).trans h1

theorem log_interval (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (hS : Ssum s N ≤ (2 : ℝ) ^ (N + s.e 0)) :
    0 ≤ Real.logb 2 (lam2 s N * Real.sqrt N * hmin s N / (2 : ℝ) ^ (N + s.e 0)) ∧
    Real.logb 2 (lam2 s N * Real.sqrt N * hmin s N / (2 : ℝ) ^ (N + s.e 0)) ≤
      Real.logb 2 (Kval s N) + Real.logb 2 (20 * N / 3) / 2 := by
  have hlow := lam2_lower s ha hη N hN hex
  have hup := lam2_upper s ha hη N hN hex hS
  have hS0 := Ssum_pos s ha.pos N hex
  obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN hex
  have hh0 : 0 < hmin s N := by
    rw [hmineq]
    have : (1 : ℝ) ≤ b1 := by exact_mod_cast hb1
    have : 0 < (b1 : ℝ) * Ssum s N := by positivity
    linarith [abs_nonneg (A1 : ℝ)]
  have hK1 := Kval_ge_one s ha.pos N hex
  have hM0 : (0 : ℝ) < 2 ^ (N + s.e 0) := by positivity
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have hsq : 0 < Real.sqrt N := Real.sqrt_pos.2 hNpos
  set X := lam2 s N * Real.sqrt N * hmin s N / (2 : ℝ) ^ (N + s.e 0) with hX
  have hX1 : 1 ≤ X := by
    rw [hX, le_div_iff₀ hM0]
    rw [div_le_iff₀ (by positivity)] at hlow
    nlinarith
  have hXpos : 0 < X := by linarith
  refine ⟨Real.logb_nonneg (by norm_num) hX1, ?_⟩
  have hX2 : X ^ 2 ≤ Kval s N ^ 2 * (20 * N / 3) := by
    have h1 : X ≤ Real.sqrt (20 / 3) * Kval s N * Real.sqrt N := by
      rw [hX, div_le_iff₀ hM0]
      rw [le_div_iff₀ hh0] at hup
      calc lam2 s N * Real.sqrt N * hmin s N = (lam2 s N * hmin s N) * Real.sqrt N := by ring
        _ ≤ (Real.sqrt (20 / 3) * Kval s N * (2 : ℝ) ^ (N + s.e 0)) * Real.sqrt N :=
            mul_le_mul_of_nonneg_right hup hsq.le
        _ = _ := by ring
    have h2 : X ^ 2 ≤ (Real.sqrt (20 / 3) * Kval s N * Real.sqrt N) ^ 2 :=
      pow_le_pow_left₀ hXpos.le h1 2
    calc X ^ 2 ≤ _ := h2
      _ = Kval s N ^ 2 * (20 * N / 3) := by
        rw [mul_pow, mul_pow, Real.sq_sqrt (by norm_num), Real.sq_sqrt hNpos.le]; ring
  have h3 : Real.logb 2 (X ^ 2) ≤ Real.logb 2 (Kval s N ^ 2 * (20 * N / 3)) :=
    Real.logb_le_logb_of_le (by norm_num) (by positivity) hX2
  rw [Real.logb_pow, Real.logb_mul (by positivity) (by positivity), Real.logb_pow] at h3
  push_cast at h3
  linarith

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem shadow_scale (s : Source) (e E : ℕ) (hle : e ≤ E) (A b : ℤ) (h : Shadow s e A b) :
    Shadow s E (2 ^ (E - e) * A) (2 ^ (E - e) * b) := by
  unfold Shadow at *
  have : (((2 ^ (E - e) * A : ℤ)) : ℚ_[2]) - ((2 ^ (E - e) * b : ℤ) : ℚ_[2]) * theta s =
      (2 : ℚ_[2]) ^ (E - e) * ((A : ℚ_[2]) - (b : ℚ_[2]) * theta s) := by
    push_cast; ring
  rw [this, norm_mul, norm_pow, norm_two]
  calc (1 / 2 : ℝ) ^ (E - e) * ‖(A : ℚ_[2]) - (b : ℚ_[2]) * theta s‖
      ≤ (1 / 2 : ℝ) ^ (E - e) * (1 / 2 : ℝ) ^ e :=
        mul_le_mul_of_nonneg_left h (by positivity)
    _ = (1 / 2 : ℝ) ^ E := by rw [← pow_add]; congr 1; omega

theorem max_over_precision (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) :
    IsGreatest {x : ℝ | ∃ (e : ℕ) (A b : ℤ), 1 ≤ e ∧ e ≤ N + s.e 0 ∧ 1 ≤ b ∧
      Shadow s e A b ∧ x = (2 : ℝ) ^ e / (Real.sqrt N * (|(A : ℝ)| + b * Ssum s N))}
    ((2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * hmin s N)) ∧
   ∃ A b : ℤ, 1 ≤ b ∧ Shadow s (N + s.e 0) A b ∧
    (2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * hmin s N) =
      (2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * (|(A : ℝ)| + b * Ssum s N)) := by
  have hS0 := Ssum_pos s ha.pos N hex
  obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN hex
  have hh0 : 0 < hmin s N := by
    rw [hmineq]
    have : (1 : ℝ) ≤ b1 := by exact_mod_cast hb1
    have : 0 < (b1 : ℝ) * Ssum s N := by positivity
    linarith [abs_nonneg (A1 : ℝ)]
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have hsq : 0 < Real.sqrt N := Real.sqrt_pos.2 hNpos
  have hmem : (2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * hmin s N) =
      (2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * (|(A1 : ℝ)| + b1 * Ssum s N)) := by rw [hmineq]
  refine ⟨⟨⟨N + s.e 0, A1, b1, by omega, le_refl _, hb1, hsh1, hmem⟩, ?_⟩,
    A1, b1, hb1, hsh1, hmem⟩
  rintro x ⟨e, A, b, he1, heE, hb, hsh, rfl⟩
  have hsc := shadow_scale s e (N + s.e 0) heE A b hsh
  have h1 := hmn (2 ^ (N + s.e 0 - e) * A) (2 ^ (N + s.e 0 - e) * b)
    (by have : (1 : ℤ) ≤ 2 ^ (N + s.e 0 - e) := one_le_pow₀ (by norm_num); nlinarith) hsc
  rw [← hmineq] at h1
  push_cast at h1
  have hbR : (1 : ℝ) ≤ b := by exact_mod_cast hb
  have hpos : 0 < |(A : ℝ)| + b * Ssum s N := by
    have : 0 < (b : ℝ) * Ssum s N := by positivity
    linarith [abs_nonneg (A : ℝ)]
  have h2 : hmin s N ≤ 2 ^ (N + s.e 0 - e) * (|(A : ℝ)| + b * Ssum s N) := by
    calc hmin s N ≤ |(2 : ℝ) ^ (N + s.e 0 - e) * A| + 2 ^ (N + s.e 0 - e) * b * Ssum s N := h1
      _ = _ := by rw [abs_mul, abs_of_pos (by positivity)]; ring
  have hE : (2 : ℝ) ^ (N + s.e 0) = 2 ^ e * 2 ^ (N + s.e 0 - e) := by
    rw [← pow_add]; congr 1; omega
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  rw [hE]
  have h3 : (2 : ℝ) ^ e * hmin s N ≤ 2 ^ e * (2 ^ (N + s.e 0 - e) * (|(A : ℝ)| + b * Ssum s N)) :=
    mul_le_mul_of_nonneg_left h2 (by positivity)
  nlinarith [mul_pos hsq hh0]

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem dd_ge_sq (s : Source) (N i j : ℕ) (hi : i < N) (hj : j < N) :
    (Fpart s i - Fpart s j) ^ 2 ≤ dd s N := by
  have iden : dd s N = (1 / 2) * ∑ i ∈ Finset.range N, ∑ j ∈ Finset.range N, (Fpart s i - Fpart s j) ^ 2 := by
    have : ∀ i j : ℕ, (Fpart s i - Fpart s j) ^ 2 =
        Fpart s i ^ 2 + Fpart s j ^ 2 - 2 * (Fpart s i * Fpart s j) := fun i j => by ring
    simp only [this]
    simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range,
      nsmul_eq_mul, ← Finset.mul_sum, ← Finset.sum_mul]
    unfold dd D1 D2
    ring
  rw [iden]
  have h1 : ∑ j' ∈ Finset.range N, (Fpart s i - Fpart s j') ^ 2 ≤
      ∑ i' ∈ Finset.range N, ∑ j' ∈ Finset.range N, (Fpart s i' - Fpart s j') ^ 2 :=
    Finset.single_le_sum (f := fun i' => ∑ j' ∈ Finset.range N, (Fpart s i' - Fpart s j') ^ 2)
      (fun i' _ => Finset.sum_nonneg fun j' _ => sq_nonneg _) (Finset.mem_range.2 hi)
  have h2 : (Fpart s i - Fpart s j) ^ 2 ≤ ∑ j' ∈ Finset.range N, (Fpart s i - Fpart s j') ^ 2 :=
    Finset.single_le_sum (f := fun j' => (Fpart s i - Fpart s j') ^ 2) (fun j' _ => sq_nonneg _)
      (Finset.mem_range.2 hj)
  have h3 : (Fpart s j - Fpart s i) ^ 2 ≤ ∑ j' ∈ Finset.range N, (Fpart s j - Fpart s j') ^ 2 :=
    Finset.single_le_sum (f := fun j' => (Fpart s j - Fpart s j') ^ 2) (fun j' _ => sq_nonneg _)
      (Finset.mem_range.2 hi)
  have h4 : ∑ j' ∈ Finset.range N, (Fpart s j - Fpart s j') ^ 2 ≤
      ∑ i' ∈ Finset.range N, ∑ j' ∈ Finset.range N, (Fpart s i' - Fpart s j') ^ 2 :=
    Finset.single_le_sum (f := fun i' => ∑ j' ∈ Finset.range N, (Fpart s i' - Fpart s j') ^ 2)
      (fun i' _ => Finset.sum_nonneg fun j' _ => sq_nonneg _) (Finset.mem_range.2 hj)
  have : (Fpart s j - Fpart s i) ^ 2 = (Fpart s i - Fpart s j) ^ 2 := by ring
  by_cases hij : i = j
  · subst hij
    have : 0 ≤ ∑ i' ∈ Finset.range N, ∑ j' ∈ Finset.range N, (Fpart s i' - Fpart s j') ^ 2 :=
      Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _
    simp; linarith
  · have hsub : ({i, j} : Finset ℕ) ⊆ Finset.range N := by
      intro x hx; simp at hx; rcases hx with rfl | rfl <;> simp <;> omega
    have := Finset.sum_le_sum_of_subset_of_nonneg
      (f := fun a => ∑ b ∈ Finset.range N, (Fpart s a - Fpart s b) ^ 2) hsub
      (fun a _ _ => Finset.sum_nonneg fun b _ => sq_nonneg _)
    rw [Finset.sum_pair hij] at this
    linarith

theorem Lres_int (s : Source) (Y : ℤ) (hθ : theta s = (Y : ℚ_[2])) (E : ℕ) (z : ℤ × ℤ) :
    z ∈ Lres s E ↔ (2 : ℤ) ^ E ∣ Y * z.1 + z.2 := by
  rw [mem_Lres, hθ, ← norm_int_le_iff]
  have : (z.1 : ℚ_[2]) * (Y : ℚ_[2]) + (z.2 : ℚ_[2]) = ((Y * z.1 + z.2 : ℤ) : ℚ_[2]) := by
    push_cast; ring
  rw [this]

theorem Shadow_int (s : Source) (Y : ℤ) (hθ : theta s = (Y : ℚ_[2])) (e : ℕ) (A b : ℤ) :
    Shadow s e A b ↔ (2 : ℤ) ^ e ∣ A - b * Y := by
  unfold Shadow
  rw [hθ, ← norm_int_le_iff]
  have : (A : ℚ_[2]) - (b : ℚ_[2]) * (Y : ℚ_[2]) = ((A - b * Y : ℤ) : ℚ_[2]) := by push_cast; ring
  rw [this]

theorem hmin_int (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (Y : ℤ) (hθ : theta s = (Y : ℚ_[2]))
    (hc : (2 : ℝ) ^ (N + s.e 0) * Tval s N > N * (|(Y : ℝ)| + Ssum s N) ^ 2) :
    hmin s N = |(Y : ℝ)| + Ssum s N := by
  have hS0 := Ssum_pos s ha.pos N hex
  have hT0 := Tval_pos s ha.pos N hex
  obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN hex
  have hY1 : hmin s N ≤ |(Y : ℝ)| + Ssum s N := by
    rw [hmineq]
    have := hmn Y 1 (le_refl _) ((Shadow_int s Y hθ _ _ _).2 (by simp))
    simpa using this
  refine le_antisymm hY1 ?_
  rw [hmineq]
  have hb1R : (1 : ℝ) ≤ b1 := by exact_mod_cast hb1
  have hMT : (0 : ℝ) < 2 ^ (N + s.e 0) := by positivity
  have hSpos : 0 < |(Y : ℝ)| + Ssum s N := by positivity
  by_cases hA : A1 = b1 * Y
  · subst hA
    push_cast
    rw [abs_mul, abs_of_pos (by linarith : (0 : ℝ) < b1)]
    nlinarith
  · have hdv := (Shadow_int s Y hθ _ _ _).1 hsh1
    have h1 : (2 : ℤ) ^ (N + s.e 0) ≤ |A1 - b1 * Y| :=
      Int.le_of_dvd (abs_pos.2 (sub_ne_zero.2 hA)) ((dvd_abs _ _).2 hdv)
    have h1' : (2 : ℝ) ^ (N + s.e 0) ≤ |(A1 : ℝ) - b1 * Y| := by exact_mod_cast h1
    have hTS : Tval s N ≤ Ssum s N := by
      unfold Tval; linarith [abs_nonneg (f s 0 : ℝ)]
    have h2 : Ssum s N * |(A1 : ℝ) - b1 * Y| ≤ (|(A1 : ℝ)| + b1 * Ssum s N) * (|(Y : ℝ)| + Ssum s N) := by
      have : |(A1 : ℝ) - b1 * Y| ≤ |(A1 : ℝ)| + b1 * |(Y : ℝ)| := by
        calc |(A1 : ℝ) - b1 * Y| ≤ |(A1 : ℝ)| + |(b1 : ℝ) * Y| := abs_sub _ _
          _ = _ := by rw [abs_mul, abs_of_pos (by linarith : (0 : ℝ) < b1)]
      nlinarith [mul_le_mul_of_nonneg_left this hS0.le, mul_nonneg (abs_nonneg (A1 : ℝ)) (abs_nonneg (Y : ℝ)),
        mul_nonneg (mul_nonneg (by linarith : (0 : ℝ) ≤ b1) hS0.le) hS0.le]
    have h3 : (|(Y : ℝ)| + Ssum s N) ^ 2 < Ssum s N * 2 ^ (N + s.e 0) := by
      have hN2 : (2 : ℝ) ≤ N := by exact_mod_cast hN
      nlinarith [sq_nonneg (|(Y : ℝ)| + Ssum s N)]
    by_contra hlt
    rw [not_le] at hlt
    have h4 : (|(A1 : ℝ)| + b1 * Ssum s N) * (|(Y : ℝ)| + Ssum s N) <
        (|(Y : ℝ)| + Ssum s N) * (|(Y : ℝ)| + Ssum s N) :=
      mul_lt_mul_of_pos_right hlt hSpos
    nlinarith [mul_le_mul_of_nonneg_left h1' hS0.le]

theorem dd_ge_T (s : Source) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N) :
    Tval s N ^ 2 ≤ dd s N := by
  have h1 := dd_ge_sq s N (N - 1) 0 (by omega) (by omega)
  have h2 := eta_T s hη N (by omega)
  have : (Tval s N) ^ 2 = (Fpart s (N - 1) - Fpart s 0) ^ 2 := by
    rw [← h2, mul_pow]
    rcases hη with h | h <;> rw [h] <;> simp
  rw [this]; exact h1

theorem bank_nonroot (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (Y : ℤ) (hθ : theta s = (Y : ℚ_[2]))
    (hc : (2 : ℝ) ^ (N + s.e 0) * Tval s N > N * (|(Y : ℝ)| + Ssum s N) ^ 2)
    (z : ℤ × ℤ) (hz : z ∈ Lres s (N + s.e 0)) (hne : Y * z.1 + z.2 ≠ 0) :
    Qz s N (1, -Y) < Qz s N z := by
  have hd := dd_pos s ha.pos N hex
  have hS0 := Ssum_pos s ha.pos N hex
  have hT0 := Tval_pos s ha.pos N hex
  have hr0 : ((1 : ℤ), -Y) ≠ 0 := by intro h; have := congrArg Prod.fst h; simp at this
  have hQr0 := Qz_pos s ha.pos N hd (by omega) _ hr0
  have hQr : Qz s N (1, -Y) = dsq s N (Y : ℝ) 1 / dd s N := by
    rw [Qz_eq s ha.pos N hd, dsq_eq]
    unfold Bil
    push_cast
    ring
  have hdsq0 : 0 < dsq s N (Y : ℝ) 1 := by
    rw [hQr] at hQr0
    exact (div_pos_iff_of_pos_right hd).1 hQr0
  have hdv := (Lres_int s Y hθ _ z).1 hz
  have h1 : (2 : ℤ) ^ (N + s.e 0) ≤ |Y * z.1 + z.2| :=
    Int.le_of_dvd (abs_pos.2 hne) ((dvd_abs _ _).2 hdv)
  have h1' : (2 : ℝ) ^ (N + s.e 0) ≤ |(Y : ℝ) * z.1 + z.2| := by exact_mod_cast h1
  have hcs := cs_ineq s ha.pos N hd (Y : ℝ) 1 ((z.1 : ℝ), (z.2 : ℝ))
  have hM0 : (0 : ℝ) < 2 ^ (N + s.e 0) := by positivity
  have hcs2 : ((2 : ℝ) ^ (N + s.e 0)) ^ 2 ≤ dsq s N (Y : ℝ) 1 * Qz s N z := by
    have : ((2 : ℝ) ^ (N + s.e 0)) ^ 2 ≤ ((Y : ℝ) * z.1 + 1 * z.2) ^ 2 := by
      rw [← sq_abs ((Y : ℝ) * z.1 + 1 * z.2)]
      simp only [one_mul]
      exact pow_le_pow_left₀ hM0.le h1' 2
    exact this.trans hcs
  have hdle : dsq s N (Y : ℝ) 1 ≤ N * (|(Y : ℝ)| + 1 * Ssum s N) ^ 2 :=
    dsq_le s ha.pos N (Y : ℝ) 1 zero_le_one
  have hTd := dd_ge_T s hη N hN
  have hlt : dsq s N (Y : ℝ) 1 < (2 : ℝ) ^ (N + s.e 0) * Tval s N := by
    rw [one_mul] at hdle; linarith
  have hkey : dsq s N (Y : ℝ) 1 ^ 2 < ((2 : ℝ) ^ (N + s.e 0)) ^ 2 * dd s N := by
    calc dsq s N (Y : ℝ) 1 ^ 2 < ((2 : ℝ) ^ (N + s.e 0) * Tval s N) ^ 2 :=
          pow_lt_pow_left₀ hlt hdsq0.le (by norm_num)
      _ = ((2 : ℝ) ^ (N + s.e 0)) ^ 2 * Tval s N ^ 2 := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left hTd (by positivity)
  rw [hQr, div_lt_iff₀ hd]
  have hQz0 : 0 ≤ Qz s N z := Qmin_nonneg s N _
  by_contra hcon
  rw [not_lt] at hcon
  -- Qz z * dd ≤ dsqY ; and M² ≤ dsqY * Qz z
  have : ((2 : ℝ) ^ (N + s.e 0)) ^ 2 * dd s N ≤ dsq s N (Y : ℝ) 1 * (Qz s N z * dd s N) := by
    nlinarith
  nlinarith

theorem qnorm_eq_sqrt (s : Source) (N : ℕ) (z : ℤ × ℤ) : qnorm s N z = Real.sqrt (Qz s N z) := rfl

theorem bank_direction (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (Y : ℤ) (hθ : theta s = (Y : ℚ_[2]))
    (hc : (2 : ℝ) ^ (N + s.e 0) * Tval s N > N * (|(Y : ℝ)| + Ssum s N) ^ 2) :
    ((1, -Y) ∈ Lat s N ∧ ∀ z ∈ Lat s N, z ≠ 0 →
      qnorm s N (1, -Y) ≤ qnorm s N z ∧
      (qnorm s N z = qnorm s N (1, -Y) → z = (1, -Y) ∨ z = -(1, -Y))) := by
  have hd := dd_pos s ha.pos N hex
  have hrL : ((1 : ℤ), -Y) ∈ Lres s (N + s.e 0) := by
    rw [Lres_int s Y hθ]; simp
  refine ⟨by rw [Lat_eq s ha hη N hN hex]; exact hrL, fun z hz hz0 => ?_⟩
  rw [Lat_eq s ha hη N hN hex] at hz
  have hr0 : ((1 : ℤ), -Y) ≠ 0 := by intro h; have := congrArg Prod.fst h; simp at this
  have hQr0 := Qz_pos s ha.pos N hd (by omega) _ hr0
  by_cases hne : Y * z.1 + z.2 = 0
  · have hzr : z = z.1 • ((1 : ℤ), -Y) := by
      ext
      · simp
      · simp only [Prod.smul_snd, smul_eq_mul]; linarith
    have hz1 : z.1 ≠ 0 := by
      intro h; apply hz0; rw [hzr, h]; simp
    have hsq : (1 : ℝ) ≤ (z.1 : ℝ) ^ 2 := by
      have : (1 : ℤ) ≤ z.1 ^ 2 := by nlinarith [sq_pos_of_ne_zero hz1]
      exact_mod_cast this
    have hQz : Qz s N z = (z.1 : ℝ) ^ 2 * Qz s N (1, -Y) := by
      conv_lhs => rw [hzr]
      rw [Qz_smul s ha.pos N hd]
    refine ⟨?_, fun heq => ?_⟩
    · rw [qnorm_eq_sqrt, qnorm_eq_sqrt]
      apply Real.sqrt_le_sqrt
      rw [hQz]; nlinarith
    · rw [qnorm_eq_sqrt, qnorm_eq_sqrt] at heq
      have := (Real.sqrt_inj (Qmin_nonneg s N _) (Qmin_nonneg s N _)).1 heq
      change Qz s N z = Qz s N (1, -Y) at this
      rw [hQz] at this
      have h1 : (z.1 : ℝ) ^ 2 = 1 := by nlinarith
      have h2 : z.1 ^ 2 = 1 := by exact_mod_cast h1
      have h3 : z.1 = 1 ∨ z.1 = -1 := by
        have h4 : (z.1 - 1) * (z.1 + 1) = 0 := by nlinarith
        rcases mul_eq_zero.1 h4 with h | h
        · left; linarith
        · right; linarith
      rcases h3 with h | h
      · left; rw [hzr, h]; simp
      · right; rw [hzr, h]; ext <;> simp
  · have := bank_nonroot s ha hη N hN hex Y hθ hc z hz hne
    refine ⟨?_, fun heq => ?_⟩
    · rw [qnorm_eq_sqrt, qnorm_eq_sqrt]
      exact Real.sqrt_le_sqrt this.le
    · exfalso
      rw [qnorm_eq_sqrt, qnorm_eq_sqrt] at heq
      have := (Real.sqrt_inj (Qmin_nonneg s N _) (Qmin_nonneg s N _)).1 heq
      change Qz s N z = Qz s N (1, -Y) at this
      linarith [bank_nonroot s ha hη N hN hex Y hθ hc z hz hne]

theorem bank_lam2 (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (Y : ℤ) (hθ : theta s = (Y : ℚ_[2]))
    (hc : (2 : ℝ) ^ (N + s.e 0) * Tval s N > N * (|(Y : ℝ)| + Ssum s N) ^ 2) :
    lam2 s N = sInf {x : ℝ | ∃ z ∈ Lat s N, Y * z.1 + z.2 ≠ 0 ∧ x = qnorm s N z} := by
  obtain ⟨hrL, hshort⟩ := bank_direction s ha hη N hN hex Y hθ hc
  have hd := dd_pos s ha.pos N hex
  have hMpos : (0 : ℤ) < 2 ^ (N + s.e 0) := by positivity
  have hE : ((0 : ℤ), (2 : ℤ) ^ (N + s.e 0)) ∈ Lat s N := by
    rw [Lat_eq s ha hη N hN hex, SetLike.mem_coe, Lres_int s Y hθ]
    simp
  have hAne : Set.Nonempty {x : ℝ | ∃ z ∈ Lat s N, Y * z.1 + z.2 ≠ 0 ∧ x = qnorm s N z} :=
    ⟨_, (0, 2 ^ (N + s.e 0)), hE, by simp, rfl⟩
  have hRne : Set.Nonempty {r : ℝ | ∃ u ∈ Lat s N, ∃ v ∈ Lat s N, u.1 * v.2 ≠ u.2 * v.1 ∧
      qnorm s N u ≤ r ∧ qnorm s N v ≤ r} := by
    refine ⟨max (qnorm s N (1, -Y)) (qnorm s N (0, 2 ^ (N + s.e 0))), (1, -Y), hrL,
      (0, 2 ^ (N + s.e 0)), hE, ?_, le_max_left _ _, le_max_right _ _⟩
    simp
  have hAb : BddBelow {x : ℝ | ∃ z ∈ Lat s N, Y * z.1 + z.2 ≠ 0 ∧ x = qnorm s N z} :=
    ⟨0, by rintro _ ⟨z, -, -, rfl⟩; exact Real.sqrt_nonneg _⟩
  have hRb : BddBelow {r : ℝ | ∃ u ∈ Lat s N, ∃ v ∈ Lat s N, u.1 * v.2 ≠ u.2 * v.1 ∧
      qnorm s N u ≤ r ∧ qnorm s N v ≤ r} :=
    ⟨0, by rintro r ⟨u, -, v, -, -, h, -⟩; exact (Real.sqrt_nonneg _).trans h⟩
  unfold lam2
  apply le_antisymm
  · refine le_csInf hAne ?_
    rintro _ ⟨z, hz, hne, rfl⟩
    have hz0 : z ≠ 0 := by intro h; apply hne; rw [h]; simp
    refine csInf_le hRb ⟨(1, -Y), hrL, z, hz, ?_, (hshort z hz hz0).1, le_refl _⟩
    simp only
    intro h; apply hne; linarith
  · refine le_csInf hRne ?_
    rintro r ⟨u, hu, v, hv, hdet, hru, hrv⟩
    by_cases h0u : Y * u.1 + u.2 = 0
    · by_cases h0v : Y * v.1 + v.2 = 0
      · exfalso; apply hdet
        have e1 : u.2 = -(Y * u.1) := by linarith
        have e2 : v.2 = -(Y * v.1) := by linarith
        rw [e1, e2]; ring
      · exact (csInf_le hAb ⟨v, hv, h0v, rfl⟩).trans hrv
    · exact (csInf_le hAb ⟨u, hu, h0u, rfl⟩).trans hru

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

/-- rationals with odd denominator -/
def OddDen (q : ℚ) : Prop := ∃ d : ℕ, Odd d ∧ ∃ k : ℤ, q * d = k

theorem OddDen.zero : OddDen 0 := ⟨1, odd_one, 0, by simp⟩

theorem OddDen.intCast (k : ℤ) : OddDen (k : ℚ) := ⟨1, odd_one, k, by simp⟩

theorem OddDen.add {a b : ℚ} (ha : OddDen a) (hb : OddDen b) : OddDen (a + b) := by
  obtain ⟨d, hd, k, hk⟩ := ha
  obtain ⟨e, he, l, hl⟩ := hb
  refine ⟨d * e, hd.mul he, k * e + l * d, ?_⟩
  push_cast
  have : (a + b) * ((d : ℚ) * e) = (a * d) * e + (b * e) * d := by ring
  rw [this, hk, hl]

theorem OddDen.mul {a b : ℚ} (ha : OddDen a) (hb : OddDen b) : OddDen (a * b) := by
  obtain ⟨d, hd, k, hk⟩ := ha
  obtain ⟨e, he, l, hl⟩ := hb
  refine ⟨d * e, hd.mul he, k * l, ?_⟩
  push_cast
  have : a * b * ((d : ℚ) * e) = (a * d) * (b * e) := by ring
  rw [this, hk, hl]

theorem OddDen.sum {ι : Type} (s : Finset ι) (f : ι → ℚ) (h : ∀ i ∈ s, OddDen (f i)) :
    OddDen (∑ i ∈ s, f i) :=
  Finset.sum_induction f OddDen (fun _ _ => OddDen.add) OddDen.zero h

theorem exists_oddden_near (τ δ : ℝ) (hδ : 0 < δ) : ∃ q : ℚ, OddDen q ∧ |τ - q| < δ := by
  obtain ⟨k, hk⟩ := exists_nat_gt (1 / δ)
  have h3 : (k : ℝ) < 3 ^ k := by exact_mod_cast Nat.lt_pow_self (by norm_num : 1 < 3)
  have hpos : (0 : ℝ) < 3 ^ k := by positivity
  refine ⟨(⌊τ * 3 ^ k⌋ : ℚ) / 3 ^ k, ⟨3 ^ k, Odd.pow (by decide), ⌊τ * 3 ^ k⌋, ?_⟩, ?_⟩
  · push_cast; field_simp
  · have h1 := Int.floor_le (τ * 3 ^ k)
    have h2 := Int.lt_floor_add_one (τ * 3 ^ k)
    push_cast
    have hk' : 1 < δ * k := by have := (div_lt_iff₀ hδ).1 hk; linarith
    have hk3 : 1 < δ * 3 ^ k := by nlinarith
    have e : τ - (⌊τ * 3 ^ k⌋ : ℝ) / 3 ^ k = (τ * 3 ^ k - ⌊τ * 3 ^ k⌋) / 3 ^ k := by
      field_simp
    rw [e, abs_of_nonneg (div_nonneg (by linarith) hpos.le), div_lt_iff₀ hpos]
    linarith

theorem common_den {n : ℕ} (x : Fin n → ℚ) (h : ∀ l, OddDen (x l)) :
    ∃ m : ℕ, Odd m ∧ ∀ l, ∃ k : ℤ, x l * m = k := by
  choose d hd k hk using h
  refine ⟨∏ l, d l, ?_, fun l => ?_⟩
  · exact Finset.prod_induction _ Odd (fun _ _ => Odd.mul) odd_one (fun l _ => hd l)
  · refine ⟨k l * ∏ l' ∈ Finset.univ.erase l, (d l' : ℤ), ?_⟩
    rw [← Finset.mul_prod_erase Finset.univ d (Finset.mem_univ l)]
    push_cast
    rw [← mul_assoc, hk l]

/-- the integer kernel vectors supported on `{i0, i1, i}` -/
def Kv {n : ℕ} (W G : Fin n → ℤ) (i0 i1 i : Fin n) : Fin n → ℤ := fun l =>
  if i = i0 ∨ i = i1 then 0 else
    (if l = i0 then W i1 * G i - W i * G i1 else 0) - (if l = i1 then W i0 * G i - W i * G i0 else 0) +
      (if l = i then W i0 * G i1 - W i1 * G i0 else 0)

theorem Kv_ker {n : ℕ} (W G : Fin n → ℤ) (i0 i1 i : Fin n) :
    ∑ l, W l * Kv W G i0 i1 i l = 0 ∧ ∑ l, G l * Kv W G i0 i1 i l = 0 := by
  by_cases h : i = i0 ∨ i = i1
  · simp [Kv, h]
  · constructor
    · simp only [Kv, h, ite_false, mul_add, mul_sub, mul_ite, mul_zero, Finset.sum_add_distrib,
        Finset.sum_sub_distrib, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
      ring
    · simp only [Kv, h, ite_false, mul_add, mul_sub, mul_ite, mul_zero, Finset.sum_add_distrib,
        Finset.sum_sub_distrib, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
      ring

theorem Kv_free {n : ℕ} (W G : Fin n → ℤ) (i0 i1 i l : Fin n) (hi : ¬ (i = i0 ∨ i = i1))
    (h0 : l ≠ i0) (h1 : l ≠ i1) :
    Kv W G i0 i1 i l = if l = i then W i0 * G i1 - W i1 * G i0 else 0 := by
  simp [Kv, hi, h0, h1]

theorem kernel_span {n : ℕ} (W G : Fin n → ℤ) (i0 i1 : Fin n) (h01 : i0 ≠ i1)
    (hΔ : W i0 * G i1 - W i1 * G i0 ≠ 0) (x : Fin n → ℝ)
    (hx1 : ∑ l, (W l : ℝ) * x l = 0) (hx2 : ∑ l, (G l : ℝ) * x l = 0) (l : Fin n) :
    x l = ∑ i, (if i = i0 ∨ i = i1 then 0 else x i / ((W i0 * G i1 - W i1 * G i0 : ℤ) : ℝ)) *
      (Kv W G i0 i1 i l : ℝ) := by
  set Δ : ℝ := ((W i0 * G i1 - W i1 * G i0 : ℤ) : ℝ) with hΔdef
  have hΔ' : Δ ≠ 0 := by rw [hΔdef]; exact_mod_cast hΔ
  set τ : Fin n → ℝ := fun i => if i = i0 ∨ i = i1 then 0 else x i / Δ with hτ
  set y : Fin n → ℝ := fun l => x l - ∑ i, τ i * (Kv W G i0 i1 i l : ℝ) with hy
  have hsum1 : ∑ l, (W l : ℝ) * ∑ i, τ i * (Kv W G i0 i1 i l : ℝ) = 0 := by
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun i _ => ?_
    have := (Kv_ker W G i0 i1 i).1
    have h2 : ∑ l, (W l : ℝ) * (τ i * (Kv W G i0 i1 i l : ℝ)) =
        τ i * ((∑ l, W l * Kv W G i0 i1 i l : ℤ) : ℝ) := by
      push_cast; rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun l _ => ?_; ring
    rw [h2, this]; simp
  have hsum2 : ∑ l, (G l : ℝ) * ∑ i, τ i * (Kv W G i0 i1 i l : ℝ) = 0 := by
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun i _ => ?_
    have := (Kv_ker W G i0 i1 i).2
    have h2 : ∑ l, (G l : ℝ) * (τ i * (Kv W G i0 i1 i l : ℝ)) =
        τ i * ((∑ l, G l * Kv W G i0 i1 i l : ℤ) : ℝ) := by
      push_cast; rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun l _ => ?_; ring
    rw [h2, this]; simp
  have hyk1 : ∑ l, (W l : ℝ) * y l = 0 := by
    simp only [hy, mul_sub, Finset.sum_sub_distrib]; rw [hx1, hsum1]; ring
  have hyk2 : ∑ l, (G l : ℝ) * y l = 0 := by
    simp only [hy, mul_sub, Finset.sum_sub_distrib]; rw [hx2, hsum2]; ring
  have hyfree : ∀ j, j ≠ i0 → j ≠ i1 → y j = 0 := by
    intro j hj0 hj1
    have hfree : ∀ i, Kv W G i0 i1 i j = if i = i0 ∨ i = i1 then 0 else if j = i then W i0 * G i1 - W i1 * G i0 else 0 := by
      intro i
      by_cases hi : i = i0 ∨ i = i1
      · simp [Kv, hi]
      · rw [Kv_free W G i0 i1 i j hi hj0 hj1]; simp [hi]
    have : ∑ i, τ i * (Kv W G i0 i1 i j : ℝ) = x j := by
      have h2 : ∀ i, τ i * (Kv W G i0 i1 i j : ℝ) = if j = i then x j else 0 := by
        intro i
        by_cases hi : i = i0 ∨ i = i1
        · have : j ≠ i := by rintro rfl; rcases hi with h | h <;> contradiction
          simp [hτ, hfree, hi, this]
        · by_cases hji : j = i
          · subst hji
            simp [hτ, hfree, hi]
            field_simp
            rw [hΔdef]; push_cast; ring
          · simp [hτ, hfree, hi, hji]
      simp only [h2, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
    simp [hy, this]
  have hsplit : ∀ (c : Fin n → ℝ), (∀ j, j ≠ i0 → j ≠ i1 → y j = 0) →
      ∑ l, c l * y l = c i0 * y i0 + c i1 * y i1 := by
    intro c hc
    exact Finset.sum_eq_add i0 i1 h01 (fun l _ hl => by rw [hc l hl.1 hl.2, mul_zero])
      (fun h => absurd (Finset.mem_univ _) h) (fun h => absurd (Finset.mem_univ _) h)
  have e1 := hsplit (fun l => (W l : ℝ)) hyfree
  have e2 := hsplit (fun l => (G l : ℝ)) hyfree
  rw [e1] at hyk1; rw [e2] at hyk2
  have hy0 : y i0 = 0 := by
    have : Δ * y i0 = 0 := by
      rw [hΔdef]; push_cast
      linear_combination (G i1 : ℝ) * hyk1 - (W i1 : ℝ) * hyk2
    rcases mul_eq_zero.1 this with h | h
    · exact absurd h hΔ'
    · exact h
  have hy1 : y i1 = 0 := by
    have : Δ * y i1 = 0 := by
      rw [hΔdef]; push_cast
      linear_combination (W i0 : ℝ) * hyk2 - (G i0 : ℝ) * hyk1
    rcases mul_eq_zero.1 this with h | h
    · exact absurd h hΔ'
    · exact h
  have hyl : y l = 0 := by
    by_cases h0 : l = i0
    · rw [h0]; exact hy0
    · by_cases h1 : l = i1
      · rw [h1]; exact hy1
      · exact hyfree l h0 h1
  simp only [hy] at hyl
  linarith

theorem kernel_approx {n : ℕ} (W G : Fin n → ℤ) (i0 i1 : Fin n) (h01 : i0 ≠ i1)
    (hΔ : W i0 * G i1 - W i1 * G i0 ≠ 0) (wt : Fin n → ℝ)
    (P0 : Fin n → ℚ) (hP0 : ∀ l, OddDen (P0 l)) (Pst : Fin n → ℝ)
    (hker1 : ∑ l, (W l : ℝ) * (Pst l - P0 l) = 0) (hker2 : ∑ l, (G l : ℝ) * (Pst l - P0 l) = 0)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ P' : Fin n → ℚ, (∀ l, OddDen (P' l)) ∧
      (∑ l, (W l : ℝ) * P' l = ∑ l, (W l : ℝ) * P0 l) ∧
      (∑ l, (G l : ℝ) * P' l = ∑ l, (G l : ℝ) * P0 l) ∧
      ∑ l, (wt l * P' l) ^ 2 < ∑ l, (wt l * Pst l) ^ 2 + ε := by
  set Δ : ℝ := ((W i0 * G i1 - W i1 * G i0 : ℤ) : ℝ) with hΔdef
  set τ : Fin n → ℝ := fun i => if i = i0 ∨ i = i1 then 0 else (Pst i - P0 i) / Δ with hτ
  have hspan := kernel_span W G i0 i1 h01 hΔ (fun l => Pst l - P0 l) hker1 hker2
  have hPst : ∀ l, (Pst l : ℝ) = P0 l + ∑ i, τ i * (Kv W G i0 i1 i l : ℝ) := by
    intro l
    have := hspan l
    rw [← hΔdef] at this
    have h2 : (∑ i, (if i = i0 ∨ i = i1 then 0 else (Pst i - P0 i) / Δ) * (Kv W G i0 i1 i l : ℝ)) =
        ∑ i, τ i * (Kv W G i0 i1 i l : ℝ) := rfl
    linarith
  set f : (Fin n → ℝ) → ℝ := fun t => ∑ l, (wt l * ((P0 l : ℝ) + ∑ i, t i * (Kv W G i0 i1 i l : ℝ))) ^ 2
    with hf
  have hfc : Continuous f := by
    simp only [hf]; fun_prop
  have hfτ : f τ = ∑ l, (wt l * Pst l) ^ 2 := by
    simp only [hf]
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [← hPst l]
  obtain ⟨δ, hδ, hδf⟩ := Metric.continuousAt_iff.1 (hfc.continuousAt (x := τ)) ε hε
  have hnear : ∀ i, ∃ q : ℚ, OddDen q ∧ |τ i - q| < δ := fun i => exists_oddden_near (τ i) δ hδ
  choose q hq1 hq2 using hnear
  refine ⟨fun l => P0 l + ∑ i, q i * (Kv W G i0 i1 i l : ℚ), ?_, ?_, ?_, ?_⟩
  · intro l
    refine (hP0 l).add (OddDen.sum _ _ fun i _ => (hq1 i).mul (OddDen.intCast _))
  · push_cast
    simp only [mul_add, Finset.sum_add_distrib, Finset.mul_sum]
    have : ∑ l, ∑ i, (W l : ℝ) * ((q i : ℝ) * (Kv W G i0 i1 i l : ℝ)) = 0 := by
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun i _ => ?_
      have := (Kv_ker W G i0 i1 i).1
      have h2 : ∑ l, (W l : ℝ) * ((q i : ℝ) * (Kv W G i0 i1 i l : ℝ)) =
          (q i : ℝ) * ((∑ l, W l * Kv W G i0 i1 i l : ℤ) : ℝ) := by
        push_cast; rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun l _ => ?_; ring
      rw [h2, this]; simp
    rw [this]; ring
  · push_cast
    simp only [mul_add, Finset.sum_add_distrib, Finset.mul_sum]
    have : ∑ l, ∑ i, (G l : ℝ) * ((q i : ℝ) * (Kv W G i0 i1 i l : ℝ)) = 0 := by
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun i _ => ?_
      have := (Kv_ker W G i0 i1 i).2
      have h2 : ∑ l, (G l : ℝ) * ((q i : ℝ) * (Kv W G i0 i1 i l : ℝ)) =
          (q i : ℝ) * ((∑ l, G l * Kv W G i0 i1 i l : ℤ) : ℝ) := by
        push_cast; rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun l _ => ?_; ring
      rw [h2, this]; simp
    rw [this]; ring
  · have hd : dist (fun i => (q i : ℝ)) τ < δ := by
      rw [dist_pi_lt_iff hδ]
      intro i
      rw [Real.dist_eq, abs_sub_comm]; exact hq2 i
    have := hδf hd
    rw [Real.dist_eq, hfτ] at this
    have h2 := (abs_lt.1 this).2
    have : f (fun i => (q i : ℝ)) = ∑ l, (wt l * ((P0 l + ∑ i, q i * (Kv W G i0 i1 i l : ℚ) : ℚ) : ℝ)) ^ 2 := by
      simp only [hf]; push_cast; rfl
    rw [← this]; linarith

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem iotaR_lin (s : Source) (ha : 0 < s.a) (N : ℕ) (P : Fin N → ℝ) :
    iotaR s N P = (∑ l : Fin N, (wgtN s N l : ℝ) * P l, ∑ l : Fin N, (Gint s N l : ℝ) * P l) := by
  rw [iotaR_eq s ha]
  congr 1
  · refine Finset.sum_congr rfl fun l _ => ?_
    rw [wgtN_real]
  · refine Finset.sum_congr rfl fun l _ => ?_
    rw [mul_assoc, mul_comm (P l), ← mul_assoc, Gint_real s ha N l l.2]

theorem odd_lifts (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (z : ℤ × ℤ) (hz : z ∈ Lat s N)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ P : Fin N → ℚ, (∃ m : ℕ, Odd m ∧ ∀ l, ∃ k : ℤ, P l * m = k) ∧
      iotaR s N (fun l => (P l : ℝ)) = ((z.1 : ℝ), (z.2 : ℝ)) ∧
      normSq s N (fun l => (P l : ℝ)) < Qmin s N ((z.1 : ℝ), (z.2 : ℝ)) + ε := by
  have ha0 := ha.pos
  have hd := dd_pos s ha0 N hex
  obtain ⟨m, hm, P, hP⟩ := hz
  rw [iotaR_lin s ha0] at hP
  have hP1 := congrArg Prod.fst hP
  have hP2 := congrArg Prod.snd hP
  simp only at hP1 hP2
  have hmR : (m : ℝ) ≠ 0 := by exact_mod_cast hm.pos.ne'
  -- the particular solution
  set P0 : Fin N → ℚ := fun l => (P l : ℚ) / m with hP0
  have hP0o : ∀ l, OddDen (P0 l) := fun l => ⟨m, hm, P l, by simp only [hP0]; exact div_mul_cancel₀ _ (by exact_mod_cast hm.pos.ne')⟩
  have hP0R : ∀ l, ((P0 l : ℚ) : ℝ) = (P l : ℝ) / m := fun l => by simp [hP0]
  have hz1 : ∑ l : Fin N, (wgtN s N l : ℝ) * (P0 l : ℝ) = z.1 := by
    simp only [hP0R]
    have : ∑ l : Fin N, (wgtN s N l : ℝ) * ((P l : ℝ) / m) = (∑ l : Fin N, (wgtN s N l : ℝ) * (P l : ℝ)) / m := by
      rw [Finset.sum_div]; exact Finset.sum_congr rfl fun l _ => by ring
    rw [this, hP1]; field_simp
  have hz2 : ∑ l : Fin N, (Gint s N l : ℝ) * (P0 l : ℝ) = z.2 := by
    simp only [hP0R]
    have : ∑ l : Fin N, (Gint s N l : ℝ) * ((P l : ℝ) / m) = (∑ l : Fin N, (Gint s N l : ℝ) * (P l : ℝ)) / m := by
      rw [Finset.sum_div]; exact Finset.sum_congr rfl fun l _ => by ring
    rw [this, hP2]; field_simp
  -- the real minimizer
  have hmem : Qmin s N ((z.1 : ℝ), (z.2 : ℝ)) ∈
      {t : ℝ | ∃ P : Fin N → ℝ, iotaR s N P = ((z.1 : ℝ), (z.2 : ℝ)) ∧ t = normSq s N P} := by
    rw [Qmin_eq s ha0 N hd]
    exact (Qmin_isLeast s ha0 N hd ((z.1 : ℝ), (z.2 : ℝ))).1
  obtain ⟨Pst, hPst, hPstn⟩ := hmem
  rw [iotaR_lin s ha0] at hPst
  have hs1 := congrArg Prod.fst hPst
  have hs2 := congrArg Prod.snd hPst
  simp only at hs1 hs2
  -- two indices with distinct coefficient ratio
  obtain ⟨j, hj1, hj2, hj3⟩ := hex
  obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
  have hl0 : N - 1 - (j' + 1) < N := by omega
  have hl1 : N - 1 - j' < N := by omega
  set i0 : Fin N := ⟨N - 1 - (j' + 1), hl0⟩ with hi0
  set i1 : Fin N := ⟨N - 1 - j', hl1⟩ with hi1
  have h01 : i0 ≠ i1 := by
    intro h; have := congrArg Fin.val h; simp [hi0, hi1] at this; omega
  have hΔ : (wgtN s N i0 : ℤ) * Gint s N i1 - (wgtN s N i1 : ℤ) * Gint s N i0 ≠ 0 := by
    intro h
    have hR : ((wgtN s N i0 : ℤ) : ℝ) * (Gint s N i1 : ℝ) - ((wgtN s N i1 : ℤ) : ℝ) * (Gint s N i0 : ℝ) = 0 := by
      exact_mod_cast h
    have g0 := Gint_real s ha0 N i0 i0.2
    have g1 := Gint_real s ha0 N i1 i1.2
    have e0 : N - 1 - (i0 : ℕ) = j' + 1 := by simp [hi0]; omega
    have e1 : N - 1 - (i1 : ℕ) = j' := by simp [hi1]; omega
    rw [e0] at g0; rw [e1] at g1
    have : (wgtN s N i0 : ℝ) * wgtN s N i1 * (Fpart s (j' + 1) - Fpart s j') = 0 := by
      push_cast at hR
      rw [← g0, ← g1, wgtN_real, wgtN_real] at hR
      rw [wgtN_real, wgtN_real]
      linarith
    have hw0 : 0 < (wgtN s N i0 : ℝ) := by rw [wgtN_real]; exact wgt_pos s ha0 N _
    have hw1 : 0 < (wgtN s N i1 : ℝ) := by rw [wgtN_real]; exact wgt_pos s ha0 N _
    have h2 : Fpart s (j' + 1) - Fpart s j' = 0 := by
      rcases mul_eq_zero.1 this with h | h
      · exact absurd h (mul_pos hw0 hw1).ne'
      · exact h
    rw [Fpart_succ] at h2
    have : (f s (j' + 1) : ℝ) * q s ^ (j' + 1) ≠ 0 :=
      mul_ne_zero (by exact_mod_cast hj3) (pow_ne_zero _ (q_pos s ha0).ne')
    apply this; linarith
  obtain ⟨P', hP'o, hP'1, hP'2, hP'n⟩ := kernel_approx (fun l : Fin N => (wgtN s N l : ℤ)) (fun l : Fin N => Gint s N l) i0 i1 h01 hΔ
    (fun l => wgt s N l) P0 hP0o Pst (by
      simp only [mul_sub, Finset.sum_sub_distrib, Int.cast_natCast]; rw [hs1, hz1]; ring)
    (by simp only [mul_sub, Finset.sum_sub_distrib]; rw [hs2, hz2]; ring) ε hε
  obtain ⟨m', hm', hm'k⟩ := common_den P' hP'o
  refine ⟨P', ⟨m', hm', hm'k⟩, ?_, ?_⟩
  · rw [iotaR_lin s ha0]
    ext
    · simp only; push_cast at hP'1; rw [hP'1]; exact hz1
    · simp only; push_cast at hP'2; rw [hP'2]; exact hz2
  · rw [normSq_eq]
    rw [hPstn, normSq_eq] at *
    linarith

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem Ssum_mono (s : Source) (ha : 0 < s.a) {N N' : ℕ} (h : N ≤ N') : Ssum s N ≤ Ssum s N' :=
  Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.2 h)
    (fun k _ _ => mul_nonneg (abs_nonneg _) (pow_nonneg (q_pos s ha).le _))

theorem Tval_mono (s : Source) (ha : 0 < s.a) {N N' : ℕ} (h : N ≤ N') : Tval s N ≤ Tval s N' := by
  unfold Tval; linarith [Ssum_mono s ha h]

theorem logb_two_sqrt (x : ℝ) (hx : 0 < x) : Real.logb 2 (Real.sqrt x) = Real.logb 2 x / 2 := by
  rw [Real.sqrt_eq_rpow, Real.logb_rpow_eq_mul_logb_of_pos hx]; ring

theorem tendsto_log_nat_div : Tendsto (fun n : ℕ => Real.log n / n) atTop (𝓝 0) := by
  have := (Real.tendsto_pow_log_div_mul_add_atTop 1 0 1 one_ne_zero).comp tendsto_natCast_atTop_atTop
  exact this.congr (fun n => by simp)

theorem tendsto_eps (C c : ℝ) (hc : 0 < c) :
    Tendsto (fun n : ℕ => (C + Real.logb 2 (c * n)) / n) atTop (𝓝 0) := by
  have h1 : Tendsto (fun n : ℕ => (C + Real.log c / Real.log 2) * ((n : ℝ))⁻¹) atTop (𝓝 0) := by
    simpa using tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop |>.const_mul (C + Real.log c / Real.log 2)
  have h2 : Tendsto (fun n : ℕ => (1 / Real.log 2) * (Real.log n / n)) atTop (𝓝 0) := by
    simpa using tendsto_log_nat_div.const_mul (1 / Real.log 2)
  have h3 := h1.add h2
  rw [add_zero] at h3
  refine h3.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  unfold Real.logb
  rw [Real.log_mul hc.ne' hn'.ne']
  field_simp
  ring

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem eventually_poly_le_exp (c C : ℝ) : ∀ᶠ N : ℕ in atTop, c * (N : ℝ) ^ C ≤ 2 ^ N := by
  obtain ⟨k, hk⟩ : ∃ k : ℕ, C ≤ k := ⟨⌈C⌉₊, Nat.le_ceil C⟩
  have hlim := tendsto_pow_const_div_const_pow_of_one_lt k (by norm_num : (1 : ℝ) < 2)
  have hev : ∀ᶠ N : ℕ in atTop, (N : ℝ) ^ k / 2 ^ N < 1 / (|c| + 1) :=
    hlim.eventually (gt_mem_nhds (by positivity))
  filter_upwards [hev, eventually_ge_atTop 1] with N hN hN1
  have hN1' : (1 : ℝ) ≤ N := by exact_mod_cast hN1
  have h2 : (0 : ℝ) < 2 ^ N := by positivity
  have h4 : (N : ℝ) ^ C ≤ (N : ℝ) ^ k := by
    have := Real.rpow_le_rpow_of_exponent_le hN1' hk
    simpa using this
  have h5 : c * (N : ℝ) ^ C ≤ |c| * (N : ℝ) ^ k := by
    calc c * (N : ℝ) ^ C ≤ |c| * (N : ℝ) ^ C := mul_le_mul_of_nonneg_right (le_abs_self c) (by positivity)
      _ ≤ |c| * (N : ℝ) ^ k := mul_le_mul_of_nonneg_left h4 (abs_nonneg c)
  have h6 : (|c| + 1) * (N : ℝ) ^ k < 2 ^ N := by
    rw [div_lt_iff₀ h2] at hN
    calc (|c| + 1) * (N : ℝ) ^ k < (|c| + 1) * (1 / (|c| + 1) * 2 ^ N) :=
          mul_lt_mul_of_pos_left (by simpa [div_mul_eq_mul_div] using hN) (by positivity)
      _ = 2 ^ N := by field_simp
  nlinarith [pow_nonneg (by linarith : (0 : ℝ) ≤ N) k]

theorem logb_two_lt_four : Real.logb 2 (20 / 3 : ℝ) ≤ 4 := by
  have : Real.logb 2 (16 : ℝ) = 4 := by
    rw [show (16 : ℝ) = 2 ^ (4 : ℕ) by norm_num, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
    norm_num
  rw [← this]
  exact Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by norm_num)

/-- the large-order constants -/
theorem large_data (s : Source) (ha : Odd s.a) (hdep : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0) :
    ∃ (N1 : ℕ) (σ0 τ0 : ℝ), 2 ≤ N1 ∧ 0 < σ0 ∧ 0 < τ0 ∧
      (∀ N : ℕ, N1 ≤ N → ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) ∧
      (∀ N : ℕ, N1 ≤ N → σ0 ≤ Ssum s N ∧ τ0 ≤ Tval s N) := by
  obtain ⟨j1, hj1, hf1⟩ := hdep
  have hex : ∀ N : ℕ, j1 + 2 ≤ N → ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0 :=
    fun N hN => ⟨j1, hj1, by omega, hf1⟩
  refine ⟨j1 + 2, Ssum s (j1 + 2), Tval s (j1 + 2), by omega, Ssum_pos s ha.pos _ (hex _ le_rfl),
    Tval_pos s ha.pos _ (hex _ le_rfl), hex, fun N hN => ⟨Ssum_mono s ha.pos hN, Tval_mono s ha.pos hN⟩⟩

theorem rate_approx (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1)
    (hdep : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0)
    (hgr : ∃ (C c : ℝ) (N0 : ℕ), ∀ N : ℕ, N0 ≤ N → Ssum s N ≤ c * (N : ℝ) ^ C) :
    ∃ C1 : ℝ, ∀ᶠ n : ℕ in atTop,
      |rate s n - ((2 - Real.logb 2 s.a) - Real.logb 2 (hmin s (2 * n)) / n)| ≤
        (C1 + Real.logb 2 (2 * n)) / n := by
  obtain ⟨N1, σ0, τ0, hN1, hσ, hτ, hex, hbd⟩ := large_data s ha hdep
  obtain ⟨C, c, N0, hgrow⟩ := hgr
  set K0 : ℝ := 1 + 2 * |(f s 0 : ℝ)| / τ0 with hK0
  refine ⟨|Real.logb 2 K0| + 2, ?_⟩
  have hev := eventually_poly_le_exp c C
  have hev2 : ∀ᶠ n : ℕ in atTop, c * ((2 * n : ℕ) : ℝ) ^ C ≤ 2 ^ (2 * n) :=
    (tendsto_id.const_mul_atTop' (by norm_num : 0 < 2)).eventually hev
  filter_upwards [hev2, eventually_ge_atTop (N1 + N0 + 1)] with n hn hnN
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  set N := 2 * n with hN
  have hNN1 : N1 ≤ N := by omega
  have hNN0 : N0 ≤ N := by omega
  have hN2 : 2 ≤ N := by omega
  have hex' := hex N hNN1
  have hS : Ssum s N ≤ (2 : ℝ) ^ (N + s.e 0) := by
    calc Ssum s N ≤ c * (N : ℝ) ^ C := hgrow N hNN0
      _ ≤ 2 ^ N := hn
      _ ≤ 2 ^ (N + s.e 0) := pow_le_pow_right₀ (by norm_num) (by omega)
  obtain ⟨hl0, hl1⟩ := log_interval s ha hη N hN2 hex' hS
  have hlow := lam2_lower s ha hη N hN2 hex'
  obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN2 hex'
  have hS0 := Ssum_pos s ha.pos N hex'
  have hh0 : 0 < hmin s N := by
    rw [hmineq]
    have : (1 : ℝ) ≤ b1 := by exact_mod_cast hb1
    have : 0 < (b1 : ℝ) * Ssum s N := by positivity
    linarith [abs_nonneg (A1 : ℝ)]
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have hM0 : (0 : ℝ) < 2 ^ (N + s.e 0) := by positivity
  have hsq : 0 < Real.sqrt N := Real.sqrt_pos.2 hNpos
  have hlam0 : 0 < lam2 s N := lt_of_lt_of_le (by positivity) hlow
  have hKN : Kval s N ≤ K0 := by
    unfold Kval
    rw [hK0]
    have := (hbd N hNN1).2
    have : 2 * |(f s 0 : ℝ)| / Tval s N ≤ 2 * |(f s 0 : ℝ)| / τ0 :=
      div_le_div_of_nonneg_left (by positivity) hτ this
    linarith
  have hK1 := Kval_ge_one s ha.pos N hex'
  -- logarithms
  have ha0 : (0 : ℝ) < s.a := by exact_mod_cast ha.pos
  have e1 : Real.logb 2 (lam2 s N * Real.sqrt N * hmin s N / (2 : ℝ) ^ (N + s.e 0)) =
      Real.logb 2 (lam2 s N) + Real.logb 2 N / 2 + Real.logb 2 (hmin s N) - (N + s.e 0 : ℕ) := by
    rw [Real.logb_div (by positivity) hM0.ne', Real.logb_mul (by positivity) hh0.ne',
      Real.logb_mul hlam0.ne' hsq.ne', logb_two_sqrt _ hNpos, Real.logb_pow,
      Real.logb_self_eq_one (by norm_num)]
    push_cast; ring
  have e2 : rate s n = (Real.logb 2 (lam2 s N) - n * Real.logb 2 s.a - s.e 0) / n := by
    unfold rate
    rw [← hN, Real.logb_div hlam0.ne' (by positivity), Real.logb_mul (by positivity) (by positivity),
      Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
    ring
  have hlogK : Real.logb 2 (Kval s N) ≤ Real.logb 2 K0 :=
    Real.logb_le_logb_of_le (by norm_num) (by linarith) hKN
  have h20 : Real.logb 2 (20 * N / 3) = Real.logb 2 (20 / 3) + Real.logb 2 N := by
    rw [show (20 * (N : ℝ) / 3) = (20 / 3) * N by ring, Real.logb_mul (by norm_num) hNpos.ne']
  have hlogN : 0 ≤ Real.logb 2 (N : ℝ) := Real.logb_nonneg (by norm_num) (by exact_mod_cast (by omega : 1 ≤ N))
  have hlogN' : Real.logb 2 (2 * n : ℝ) = Real.logb 2 N := by rw [hN]; push_cast; rfl
  have hq4 := logb_two_lt_four
  -- the key identity
  have key : rate s n - ((2 - Real.logb 2 s.a) - Real.logb 2 (hmin s N) / n) =
      (Real.logb 2 (lam2 s N * Real.sqrt N * hmin s N / (2 : ℝ) ^ (N + s.e 0)) - Real.logb 2 N / 2) / n := by
    rw [e2, e1]
    field_simp
    push_cast [hN]
    ring
  rw [key, hlogN']
  have hnpos : (0 : ℝ) < n := by linarith
  rw [abs_div, abs_of_pos hnpos]
  refine div_le_div_of_nonneg_right ?_ hnpos.le
  rw [abs_le]
  constructor
  · nlinarith [abs_nonneg (Real.logb 2 K0)]
  · nlinarith [le_abs_self (Real.logb 2 K0)]

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem shadow_comb (s : Source) (E : ℕ) (A0 : ℤ) (h : Shadow s E A0 1) (b k : ℤ) :
    Shadow s E (b * A0 - 2 ^ E * k) b := by
  unfold Shadow at *
  have : ((b * A0 - 2 ^ E * k : ℤ) : ℚ_[2]) - (b : ℚ_[2]) * theta s =
      (b : ℚ_[2]) * ((A0 : ℚ_[2]) - ((1 : ℤ) : ℚ_[2]) * theta s) + ((-(2 ^ E * k) : ℤ) : ℚ_[2]) := by
    push_cast; ring
  rw [this]
  refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le ?_ ?_)
  · rw [norm_mul]
    calc ‖(b : ℚ_[2])‖ * _ ≤ 1 * _ :=
          mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (norm_nonneg _)
      _ ≤ _ := by rw [one_mul]; exact h
  · rw [norm_int_le_iff]; exact ⟨-k, by ring⟩

theorem pigeon_pair (s : Source) (E : ℕ) (A0 : ℤ) (h : Shadow s E A0 1) (B : ℕ) (hB : 1 ≤ B) :
    ∃ A b : ℤ, 1 ≤ b ∧ b ≤ B ∧ Shadow s E A b ∧ |A| * B < 2 ^ E := by
  set M : ℤ := 2 ^ E with hM
  have hMpos : 0 < M := by positivity
  set r : ℕ → ℤ := fun k => ((k : ℤ) * A0) % M with hr
  set idx : ℕ → ℤ := fun k => (r k * B) / M with hidx
  have hmaps : ∀ k ∈ Finset.range (B + 1), idx k ∈ Finset.Ico (0 : ℤ) B := by
    intro k _
    have h0 : 0 ≤ r k := Int.emod_nonneg _ hMpos.ne'
    have h1 : r k < M := Int.emod_lt_of_pos _ hMpos
    simp only [Finset.mem_Ico, hidx]
    constructor
    · exact Int.ediv_nonneg (by positivity) hMpos.le
    · rw [Int.ediv_lt_iff_lt_mul hMpos]
      nlinarith [(by exact_mod_cast hB : (1 : ℤ) ≤ B)]
  obtain ⟨x, hx, y, hy, hxy, hf⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to
    (by simp : (Finset.Ico (0 : ℤ) B).card < (Finset.range (B + 1)).card) hmaps
  -- the same box
  have hbox : |(r y - r x) * B| < M := by
    have ex := Int.emod_add_mul_ediv (r x * B) M
    have ey := Int.emod_add_mul_ediv (r y * B) M
    have hx0 := Int.emod_nonneg (r x * B) hMpos.ne'
    have hx1 := Int.emod_lt_of_pos (r x * B) hMpos
    have hy0 := Int.emod_nonneg (r y * B) hMpos.ne'
    have hy1 := Int.emod_lt_of_pos (r y * B) hMpos
    simp only [hidx] at hf
    rw [abs_lt]
    constructor <;> nlinarith
  -- build the shadow
  have hshadow : ∀ k : ℕ, ∃ q : ℤ, r k = (k : ℤ) * A0 - M * q := fun k =>
    ⟨(k * A0) / M, by simp only [hr]; rw [Int.emod_def]⟩
  obtain ⟨qx, hqx⟩ := hshadow x
  obtain ⟨qy, hqy⟩ := hshadow y
  rcases lt_or_gt_of_ne hxy with hlt | hgt
  · -- x < y
    refine ⟨r y - r x, (y : ℤ) - x, by omega, by
      have : y ≤ B := Nat.lt_succ_iff.1 (Finset.mem_range.1 hy)
      omega, ?_, ?_⟩
    · have := shadow_comb s E A0 h ((y : ℤ) - x) (qy - qx)
      convert this using 1
      rw [hqx, hqy]; ring
    · rw [abs_mul] at hbox
      rw [abs_of_pos (by exact_mod_cast hB : (0 : ℤ) < B)] at hbox
      simpa [abs_mul] using hbox
  · refine ⟨r x - r y, (x : ℤ) - y, by omega, by
      have : x ≤ B := Nat.lt_succ_iff.1 (Finset.mem_range.1 hx)
      omega, ?_, ?_⟩
    · have := shadow_comb s E A0 h ((x : ℤ) - y) (qx - qy)
      convert this using 1
      rw [hqx, hqy]; ring
    · rw [show r x - r y = -(r y - r x) by ring, abs_neg]
      rw [abs_mul] at hbox
      rw [abs_of_pos (by exact_mod_cast hB : (0 : ℤ) < B)] at hbox
      exact hbox

theorem hmin_ge_S (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) : Ssum s N ≤ hmin s N := by
  obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN hex
  have hS0 := Ssum_pos s ha.pos N hex
  rw [hmineq]
  have : (1 : ℝ) ≤ b1 := by exact_mod_cast hb1
  nlinarith [abs_nonneg (A1 : ℝ)]

theorem hmin_pigeon (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (hS : Ssum s N ≤ (2 : ℝ) ^ (N + s.e 0)) :
    hmin s N ≤ 3 * Real.sqrt ((2 : ℝ) ^ (N + s.e 0) * Ssum s N) := by
  obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN hex
  have hS0 := Ssum_pos s ha.pos N hex
  obtain ⟨A0, -, hA0⟩ := centered_shadow s ha N hN
  set M : ℝ := (2 : ℝ) ^ (N + s.e 0) with hM
  set S : ℝ := Ssum s N with hSdef
  have hM0 : 0 < M := by positivity
  have hMS : 1 ≤ M / S := by rw [le_div_iff₀ hS0]; linarith
  set u : ℝ := Real.sqrt (M / S) with hu
  have hu1 : 1 ≤ u := by
    have := Real.sqrt_le_sqrt hMS
    rwa [Real.sqrt_one] at this
  have hu2 : u ^ 2 = M / S := Real.sq_sqrt (by linarith)
  have hMu : M = S * u ^ 2 := by rw [hu2]; field_simp
  have hB1 : 1 ≤ ⌈u⌉₊ := by
    have : (1 : ℝ) ≤ ⌈u⌉₊ := hu1.trans (Nat.le_ceil u)
    exact_mod_cast this
  obtain ⟨A, b, hb, hbB, hsh, hAB⟩ := pigeon_pair s (N + s.e 0) A0 hA0 ⌈u⌉₊ hB1
  have hle := hmn A b hb hsh
  have hAB' : |(A : ℝ)| * ⌈u⌉₊ < M := by
    have : ((|A| * ⌈u⌉₊ : ℤ) : ℝ) < ((2 ^ (N + s.e 0) : ℤ) : ℝ) := by exact_mod_cast hAB
    push_cast at this; exact this
  have hBu : u ≤ ⌈u⌉₊ := Nat.le_ceil u
  have hBu2 : (⌈u⌉₊ : ℝ) < u + 1 := Nat.ceil_lt_add_one (by linarith)
  have hA1 : |(A : ℝ)| ≤ S * u := by
    have h1 : |(A : ℝ)| * u ≤ M := by
      calc |(A : ℝ)| * u ≤ |(A : ℝ)| * ⌈u⌉₊ := mul_le_mul_of_nonneg_left hBu (abs_nonneg _)
        _ ≤ M := hAB'.le
    rw [hMu] at h1
    have hu0 : 0 < u := by linarith
    nlinarith
  have hb1' : (b : ℝ) * S ≤ (u + 1) * S := by
    have : (b : ℝ) ≤ ⌈u⌉₊ := by exact_mod_cast hbB
    nlinarith
  have hsq : Real.sqrt (M * S) = S * u := by
    rw [show M * S = (S * u) ^ 2 by rw [hMu]; ring]
    exact Real.sqrt_sq (by positivity)
  rw [hsq, hmineq]
  nlinarith

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem Shadow_mono (s : Source) {e e' : ℕ} (h : e ≤ e') (A b : ℤ) (hs : Shadow s e' A b) :
    Shadow s e A b := by
  unfold Shadow at *
  exact hs.trans (pow_le_pow_of_le_one (by norm_num) (by norm_num) h)

theorem cross_dvd (s : Source) (E : ℕ) (A B a b : ℤ) (h1 : Shadow s E A B) (h2 : Shadow s E a b) :
    (2 : ℤ) ^ E ∣ A * b - a * B := by
  rw [← norm_int_le_iff]
  have : ((A * b - a * B : ℤ) : ℚ_[2]) =
      (b : ℚ_[2]) * ((A : ℚ_[2]) - (B : ℚ_[2]) * theta s) -
        (B : ℚ_[2]) * ((a : ℚ_[2]) - (b : ℚ_[2]) * theta s) := by
    push_cast; ring
  rw [this, sub_eq_add_neg]
  refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le ?_ ?_)
  · rw [norm_mul]
    calc ‖(b : ℚ_[2])‖ * _ ≤ 1 * _ :=
          mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (norm_nonneg _)
      _ ≤ _ := by rw [one_mul]; exact h1
  · rw [norm_neg, norm_mul]
    calc ‖(B : ℚ_[2])‖ * _ ≤ 1 * _ :=
          mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (norm_nonneg _)
      _ ≤ _ := by rw [one_mul]; exact h2

theorem norm_int_ge (b : ℤ) (hb : 1 ≤ b) : ∃ k : ℕ, (2 : ℤ) ^ k ≤ b ∧ ‖(b : ℚ_[2])‖ = (1 / 2 : ℝ) ^ k := by
  obtain ⟨n, rfl⟩ : ∃ n : ℕ, b = n := ⟨b.toNat, by omega⟩
  obtain ⟨k, m, hm, hnm⟩ := Nat.exists_eq_two_pow_mul_odd (n := n) (by omega)
  refine ⟨k, ?_, ?_⟩
  · have : 2 ^ k ≤ n := by rw [hnm]; exact Nat.le_mul_of_pos_right _ hm.pos
    exact_mod_cast this
  · rw [hnm]; push_cast
    rw [norm_mul, norm_pow, norm_two, norm_odd_nat m hm, mul_one]

theorem tendsto_two_rpow_lin (a c : ℝ) (ha : a < 0) :
    Tendsto (fun n : ℕ => (2 : ℝ) ^ (a * n + c)) atTop (𝓝 0) := by
  have h1 : Tendsto (fun n : ℕ => a * (n : ℝ)) atTop atBot :=
    (tendsto_natCast_atTop_atTop).const_mul_atTop_of_neg ha
  have h2 : Tendsto (fun n : ℕ => a * (n : ℝ) + c) atTop atBot := tendsto_atBot_add_const_right _ _ h1
  exact (tendsto_rpow_atBot_of_base_gt_one 2 (by norm_num)).comp h2

theorem irr_frequent (s : Source) (ha : Odd s.a) (hdep : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0)
    (hirr : ¬ ∃ r : ℚ, theta s = (r : ℚ_[2])) (τ : ℝ) (hτ0 : 0 < τ) (hτ : τ < 1 / 2) :
    ∃ᶠ n : ℕ in atTop, (2 : ℝ) ^ (2 * τ * n) < hmin s (2 * n) := by
  by_contra hfreq
  rw [not_frequently] at hfreq
  obtain ⟨N1, σ0, τ0, hN1, hσ, hτ0', hex, hbd⟩ := large_data s ha hdep
  obtain ⟨n1, hn1⟩ := eventually_atTop.1 hfreq
  have H : ∀ n : ℕ, ∃ A b : ℤ, N1 ≤ 2 * n → (1 ≤ b ∧ Shadow s (2 * n + s.e 0) A b ∧
      hmin s (2 * n) = |(A : ℝ)| + b * Ssum s (2 * n)) := by
    intro n
    by_cases hn : N1 ≤ 2 * n
    · obtain ⟨A, b, hb, hsh, hmineq, -⟩ := hmin_spec s ha (2 * n) (by omega) (hex _ hn)
      exact ⟨A, b, fun _ => ⟨hb, hsh, hmineq⟩⟩
    · exact ⟨0, 0, fun h => absurd h hn⟩
  choose A b hAb using H
  have hlt : ∀ n, n1 ≤ n → N1 ≤ n → hmin s (2 * n) ≤ (2 : ℝ) ^ (2 * τ * n) := fun n h1 h2 =>
    not_lt.1 (hn1 n h1)
  -- the contradiction exponent
  have hexp : ∀ᶠ n : ℕ in atTop, (2 : ℝ) ^ ((4 * τ - 2) * n + (2 * τ - s.e 0)) < σ0 :=
    (tendsto_two_rpow_lin (4 * τ - 2) (2 * τ - s.e 0) (by linarith)).eventually (gt_mem_nhds hσ)
  obtain ⟨n2, hn2⟩ := eventually_atTop.1 hexp
  set n3 := max (max n1 N1) n2 with hn3
  have hn3a : n1 ≤ n3 := by omega
  have hn3b : N1 ≤ n3 := by omega
  have hn3c : n2 ≤ n3 := by omega
  -- cross products vanish
  have hcross : ∀ n, n3 ≤ n → A n * b (n + 1) = A (n + 1) * b n := by
    intro n hn
    by_contra hne
    have h1 := hAb n (by omega)
    have h2 := hAb (n + 1) (by omega)
    obtain ⟨hb1, hs1, hh1⟩ := h1
    obtain ⟨hb2, hs2, hh2⟩ := h2
    have hs2' : Shadow s (2 * n + s.e 0) (A (n + 1)) (b (n + 1)) :=
      Shadow_mono s (by omega) _ _ hs2
    have hdv := cross_dvd s (2 * n + s.e 0) _ _ _ _ hs1 hs2'
    have hne' : A n * b (n + 1) - A (n + 1) * b n ≠ 0 := sub_ne_zero.2 hne
    have hge : (2 : ℤ) ^ (2 * n + s.e 0) ≤ |A n * b (n + 1) - A (n + 1) * b n| :=
      Int.le_of_dvd (abs_pos.2 hne') ((dvd_abs _ _).2 hdv)
    have hgeR : (2 : ℝ) ^ (2 * n + s.e 0) ≤ |(A n : ℝ) * b (n + 1) - A (n + 1) * b n| := by
      exact_mod_cast hge
    have hex1 := hex (2 * n) (by omega)
    have hSn := Ssum_pos s ha.pos (2 * n) hex1
    have hSmono : Ssum s (2 * n) ≤ Ssum s (2 * (n + 1)) := Ssum_mono s ha.pos (by omega)
    have hb1R : (1 : ℝ) ≤ b n := by exact_mod_cast hb1
    have hb2R : (1 : ℝ) ≤ b (n + 1) := by exact_mod_cast hb2
    have hbound : Ssum s (2 * n) * |(A n : ℝ) * b (n + 1) - A (n + 1) * b n| ≤
        hmin s (2 * n) * hmin s (2 * (n + 1)) := by
      have e1 : |(A n : ℝ) * b (n + 1) - A (n + 1) * b n| ≤
          |(A n : ℝ)| * b (n + 1) + |(A (n + 1) : ℝ)| * b n := by
        calc _ ≤ |(A n : ℝ) * b (n + 1)| + |(A (n + 1) : ℝ) * b n| := abs_sub _ _
          _ = _ := by rw [abs_mul, abs_mul, abs_of_pos (by linarith : (0 : ℝ) < b (n + 1)),
                abs_of_pos (by linarith : (0 : ℝ) < b n)]
      rw [hh1, hh2]
      have hh2' : |(A (n + 1) : ℝ)| + b (n + 1) * Ssum s (2 * n) ≤
          |(A (n + 1) : ℝ)| + b (n + 1) * Ssum s (2 * (n + 1)) := by
        nlinarith
      nlinarith [mul_le_mul_of_nonneg_left e1 hSn.le, abs_nonneg (A n : ℝ), abs_nonneg (A (n + 1) : ℝ),
        mul_nonneg (abs_nonneg (A n : ℝ)) (abs_nonneg (A (n + 1) : ℝ)),
        mul_nonneg (mul_nonneg (by linarith : (0 : ℝ) ≤ b n) hSn.le) hSn.le,
        mul_nonneg (mul_nonneg (by linarith : (0 : ℝ) ≤ b (n + 1)) hSn.le) hSn.le,
        mul_nonneg (mul_nonneg (by linarith : (0 : ℝ) ≤ b (n + 1)) (by linarith : (0 : ℝ) ≤ b n)) (mul_nonneg hSn.le hSn.le),
        mul_nonneg (abs_nonneg (A n : ℝ)) (mul_nonneg (by linarith : (0 : ℝ) ≤ b (n + 1)) hSn.le),
        mul_nonneg (abs_nonneg (A (n + 1) : ℝ)) (mul_nonneg (by linarith : (0 : ℝ) ≤ b n) hSn.le),
        mul_le_mul_of_nonneg_left hh2' (by positivity : (0 : ℝ) ≤ |(A n : ℝ)| + b n * Ssum s (2 * n))]
    have hh1' := hlt n (by omega) (by omega)
    have hh2'' := hlt (n + 1) (by omega) (by omega)
    have hσn : σ0 ≤ Ssum s (2 * n) := (hbd _ (by omega)).1
    have hchain : σ0 * (2 : ℝ) ^ (2 * n + s.e 0) ≤
        (2 : ℝ) ^ (2 * τ * n) * (2 : ℝ) ^ (2 * τ * ((n + 1 : ℕ) : ℝ)) := by
      have hSn1 := Ssum_nonneg s ha.pos (2 * (n + 1))
      have hpos : (0 : ℝ) ≤ hmin s (2 * n) := by
        rw [hh1]
        have := mul_nonneg (by linarith : (0 : ℝ) ≤ b n) hSn.le
        linarith [abs_nonneg (A n : ℝ)]
      have hpos2 : (0 : ℝ) ≤ hmin s (2 * (n + 1)) := by
        rw [hh2]
        have := mul_nonneg (by linarith : (0 : ℝ) ≤ b (n + 1)) hSn1
        linarith [abs_nonneg (A (n + 1) : ℝ)]
      calc σ0 * (2 : ℝ) ^ (2 * n + s.e 0) ≤ Ssum s (2 * n) * (2 : ℝ) ^ (2 * n + s.e 0) :=
            mul_le_mul_of_nonneg_right hσn (by positivity)
        _ ≤ Ssum s (2 * n) * |(A n : ℝ) * b (n + 1) - A (n + 1) * b n| :=
            mul_le_mul_of_nonneg_left hgeR hSn.le
        _ ≤ hmin s (2 * n) * hmin s (2 * (n + 1)) := hbound
        _ ≤ _ := mul_le_mul hh1' hh2'' hpos2 (by positivity)
    have hkey := hn2 n (by omega)
    have heq : (2 : ℝ) ^ ((4 * τ - 2) * n + (2 * τ - s.e 0)) =
        (2 : ℝ) ^ (2 * τ * n) * (2 : ℝ) ^ (2 * τ * ((n + 1 : ℕ) : ℝ)) / (2 : ℝ) ^ (2 * n + s.e 0) := by
      rw [← Real.rpow_add (by norm_num), ← Real.rpow_natCast, ← Real.rpow_sub (by norm_num)]
      congr 1; push_cast; ring
    rw [heq, div_lt_iff₀ (by positivity)] at hkey
    linarith
  -- the constant ratio
  have hbpos : ∀ n, n3 ≤ n → (1 : ℤ) ≤ b n := fun n hn => (hAb n (by omega)).1
  set r : ℚ := (A n3 : ℚ) / b n3 with hr
  have hratio : ∀ n, n3 ≤ n → (A n : ℚ) = b n * r := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base =>
      have : (b n3 : ℚ) ≠ 0 := by exact_mod_cast (by linarith [hbpos n3 le_rfl] : b n3 ≠ 0)
      rw [hr]; field_simp
    | succ n hn ih =>
      have hc := hcross n hn
      have hbn : (b n : ℚ) ≠ 0 := by exact_mod_cast (by linarith [hbpos n hn] : b n ≠ 0)
      have hcQ : (A n : ℚ) * b (n + 1) = A (n + 1) * b n := by exact_mod_cast hc
      rw [ih] at hcQ
      have : (b n : ℚ) * (A (n + 1) - b (n + 1) * r) = 0 := by linear_combination -hcQ
      rcases mul_eq_zero.1 this with h | h
      · exact absurd h hbn
      · linarith
  -- precision bound
  have hnorm : ∀ n, n3 ≤ n → ‖(theta s) - (r : ℚ_[2])‖ ≤
      (1 / σ0) * (2 : ℝ) ^ ((2 * τ - 2) * n + (-(s.e 0 : ℝ))) := by
    intro n hn
    obtain ⟨hb1, hs1, hh1⟩ := hAb n (by omega)
    obtain ⟨k, hk1, hk2⟩ := norm_int_ge (b n) hb1
    have hAr : (A n : ℚ_[2]) = (b n : ℚ_[2]) * (r : ℚ_[2]) := by
      have := congrArg (fun x : ℚ => (x : ℚ_[2])) (hratio n hn)
      simpa using this
    have h1 : ‖(b n : ℚ_[2])‖ * ‖(r : ℚ_[2]) - theta s‖ ≤ (1 / 2 : ℝ) ^ (2 * n + s.e 0) := by
      have : (A n : ℚ_[2]) - (b n : ℚ_[2]) * theta s = (b n : ℚ_[2]) * ((r : ℚ_[2]) - theta s) := by
        rw [hAr]; ring
      unfold Shadow at hs1
      rw [this, norm_mul] at hs1
      exact hs1
    rw [hk2] at h1
    have hk1R : (2 : ℝ) ^ k ≤ b n := by exact_mod_cast hk1
    have hb_le : (b n : ℝ) * Ssum s (2 * n) ≤ (2 : ℝ) ^ (2 * τ * n) := by
      have := hlt n (by omega) (by omega)
      rw [hh1] at this
      nlinarith [abs_nonneg (A n : ℝ)]
    have hσn : σ0 ≤ Ssum s (2 * n) := (hbd _ (by omega)).1
    have hbσ : (b n : ℝ) * σ0 ≤ (2 : ℝ) ^ (2 * τ * n) := by
      have hb0 : (0 : ℝ) ≤ b n := by exact_mod_cast (by linarith [hb1] : (0 : ℤ) ≤ b n)
      nlinarith
    have hhalf : (0 : ℝ) < (1 / 2) ^ k := by positivity
    have h2 : ‖(r : ℚ_[2]) - theta s‖ ≤ 2 ^ k * (1 / 2 : ℝ) ^ (2 * n + s.e 0) := by
      have : ‖(r : ℚ_[2]) - theta s‖ * (1 / 2 : ℝ) ^ k ≤ (1 / 2 : ℝ) ^ (2 * n + s.e 0) := by
        linarith [mul_comm ‖(r : ℚ_[2]) - theta s‖ ((1 / 2 : ℝ) ^ k)]
      have h3 : ‖(r : ℚ_[2]) - theta s‖ ≤ (1 / 2 : ℝ) ^ (2 * n + s.e 0) / (1 / 2) ^ k := by
        rw [le_div_iff₀ hhalf]; exact this
      rw [div_eq_mul_inv] at h3
      calc _ ≤ _ := h3
        _ = _ := by simp only [one_div, inv_pow, inv_inv]; ring
    have h4 : (2 : ℝ) ^ k * (1 / 2 : ℝ) ^ (2 * n + s.e 0) ≤
        (1 / σ0) * (2 : ℝ) ^ ((2 * τ - 2) * n + (-(s.e 0 : ℝ))) := by
      have e1 : (1 / 2 : ℝ) ^ (2 * n + s.e 0) = (2 : ℝ) ^ (-((2 * n + s.e 0 : ℕ) : ℝ)) := by
        rw [Real.rpow_neg (by norm_num), Real.rpow_natCast, one_div, inv_pow]
      have e2 : (2 : ℝ) ^ ((2 * τ - 2) * n + (-(s.e 0 : ℝ))) =
          (2 : ℝ) ^ (2 * τ * n) * (2 : ℝ) ^ (-((2 * n + s.e 0 : ℕ) : ℝ)) := by
        rw [← Real.rpow_add (by norm_num)]; congr 1; push_cast; ring
      rw [e1, e2]
      have hpos : (0 : ℝ) < (2 : ℝ) ^ (-((2 * n + s.e 0 : ℕ) : ℝ)) := by positivity
      have : (2 : ℝ) ^ k ≤ (1 / σ0) * (2 : ℝ) ^ (2 * τ * n) := by
        rw [one_div, inv_mul_eq_div, le_div_iff₀ hσ]
        nlinarith
      calc (2 : ℝ) ^ k * (2 : ℝ) ^ (-((2 * n + s.e 0 : ℕ) : ℝ))
          ≤ (1 / σ0) * (2 : ℝ) ^ (2 * τ * n) * (2 : ℝ) ^ (-((2 * n + s.e 0 : ℕ) : ℝ)) :=
            mul_le_mul_of_nonneg_right this hpos.le
        _ = _ := by ring
    rw [norm_sub_rev] at h2
    exact h2.trans h4
  have hlim : Tendsto (fun n : ℕ => (1 / σ0) * (2 : ℝ) ^ ((2 * τ - 2) * n + (-(s.e 0 : ℝ)))) atTop (𝓝 0) := by
    simpa using (tendsto_two_rpow_lin (2 * τ - 2) (-(s.e 0 : ℝ)) (by linarith)).const_mul (1 / σ0)
  have hnz : ‖(theta s) - (r : ℚ_[2])‖ ≤ 0 :=
    ge_of_tendsto hlim (eventually_atTop.2 ⟨n3, fun n hn => hnorm n hn⟩)
  apply hirr
  refine ⟨r, ?_⟩
  have := norm_le_zero_iff.1 hnz
  exact sub_eq_zero.1 this

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

/-- `x_n = log2 h_(2n) / n` -/
noncomputable def xn (s : Source) (n : ℕ) : ℝ := Real.logb 2 (hmin s (2 * n)) / n

theorem tendsto_lin_log (C k : ℝ) :
    Tendsto (fun n : ℕ => (C + k * Real.logb 2 (2 * n)) / n) atTop (𝓝 0) := by
  have h0 := tendsto_eps 0 2 (by norm_num)
  have hC := tendsto_eps C 2 (by norm_num)
  have := (h0.const_mul k).add (hC.sub h0)
  simp only [mul_zero, sub_self, add_zero] at this
  refine this.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  field_simp
  ring

theorem S_bound (s : Source) (hgr : ∃ (C c : ℝ) (N0 : ℕ), ∀ N : ℕ, N0 ≤ N → Ssum s N ≤ c * (N : ℝ) ^ C) :
    ∃ (c' : ℝ) (k : ℕ), 0 < c' ∧ ∀ᶠ n : ℕ in atTop, Ssum s (2 * n) ≤ c' * ((2 * n : ℕ) : ℝ) ^ k := by
  obtain ⟨C, c, N0, hgrow⟩ := hgr
  obtain ⟨k, hk⟩ : ∃ k : ℕ, C ≤ k := ⟨⌈C⌉₊, Nat.le_ceil C⟩
  refine ⟨|c| + 1, k, by positivity, ?_⟩
  filter_upwards [eventually_ge_atTop (N0 + 1)] with n hn
  have hN1 : (1 : ℝ) ≤ ((2 * n : ℕ) : ℝ) := by exact_mod_cast (by omega : 1 ≤ 2 * n)
  have h1 := hgrow (2 * n) (by omega)
  have h2 : ((2 * n : ℕ) : ℝ) ^ C ≤ ((2 * n : ℕ) : ℝ) ^ k := by
    have := Real.rpow_le_rpow_of_exponent_le hN1 hk
    simpa using this
  calc Ssum s (2 * n) ≤ c * ((2 * n : ℕ) : ℝ) ^ C := h1
    _ ≤ |c| * ((2 * n : ℕ) : ℝ) ^ C := mul_le_mul_of_nonneg_right (le_abs_self c) (by positivity)
    _ ≤ |c| * ((2 * n : ℕ) : ℝ) ^ k := mul_le_mul_of_nonneg_left h2 (abs_nonneg c)
    _ ≤ (|c| + 1) * ((2 * n : ℕ) : ℝ) ^ k := by nlinarith [pow_nonneg (by linarith : (0 : ℝ) ≤ ((2 * n : ℕ) : ℝ)) k]

theorem hmin_rat (s : Source) (ha : Odd s.a) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) (r : ℚ) (hθ : theta s = (r : ℚ_[2])) :
    hmin s N ≤ |(r.num : ℝ)| + r.den * Ssum s N := by
  obtain ⟨A1, b1, hb1, hsh1, hmineq, hmn⟩ := hmin_spec s ha N hN hex
  have hsh : Shadow s (N + s.e 0) r.num r.den := by
    unfold Shadow
    rw [hθ]
    have : ((r.num : ℤ) : ℚ_[2]) - (((r.den : ℤ)) : ℚ_[2]) * (r : ℚ_[2]) = 0 := by
      have h := Rat.mul_den_eq_num r
      have h2 : ((r.num : ℚ) : ℚ_[2]) = ((r * r.den : ℚ) : ℚ_[2]) := by rw [h]
      push_cast at h2 ⊢
      rw [h2]; ring
    rw [this, norm_zero]; positivity
  have := hmn r.num r.den (by exact_mod_cast r.den_pos) hsh
  rw [hmineq]
  simpa using this

theorem x_lower (s : Source) (ha : Odd s.a) (hdep : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0) :
    ∃ σ0 : ℝ, 0 < σ0 ∧ ∀ᶠ n : ℕ in atTop, Real.logb 2 σ0 / n ≤ xn s n := by
  obtain ⟨N1, σ0, τ0, hN1, hσ, hτ, hex, hbd⟩ := large_data s ha hdep
  refine ⟨σ0, hσ, ?_⟩
  filter_upwards [eventually_ge_atTop (N1 + 1)] with n hn
  have hnR : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have h1 := hmin_ge_S s ha (2 * n) (by omega) (hex _ (by omega))
  have h2 := (hbd (2 * n) (by omega)).1
  unfold xn
  exact div_le_div_of_nonneg_right (Real.logb_le_logb_of_le (by norm_num) hσ (h2.trans h1)) hnR.le

theorem x_upper_rat (s : Source) (ha : Odd s.a) (hdep : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0)
    (hgr : ∃ (C c : ℝ) (N0 : ℕ), ∀ N : ℕ, N0 ≤ N → Ssum s N ≤ c * (N : ℝ) ^ C)
    (r : ℚ) (hθ : theta s = (r : ℚ_[2])) :
    ∃ (γ : ℝ) (k : ℕ), 0 < γ ∧ ∀ᶠ n : ℕ in atTop,
      xn s n ≤ (Real.logb 2 γ + k * Real.logb 2 (2 * n)) / n := by
  obtain ⟨N1, σ0, τ0, hN1, hσ, hτ, hex, hbd⟩ := large_data s ha hdep
  obtain ⟨c', k, hc', hS⟩ := S_bound s hgr
  have hden : (1 : ℝ) ≤ r.den := by exact_mod_cast r.den_pos
  refine ⟨|(r.num : ℝ)| + r.den * c', k, by positivity, ?_⟩
  filter_upwards [hS, eventually_ge_atTop (N1 + 1)] with n hSn hn
  have hnR : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have hN2 : 2 ≤ 2 * n := by omega
  have hex' := hex _ (by omega : N1 ≤ 2 * n)
  have h1 := hmin_rat s ha (2 * n) hN2 hex' r hθ
  have hNk : (1 : ℝ) ≤ ((2 * n : ℕ) : ℝ) ^ k := one_le_pow₀ (by exact_mod_cast (by omega : 1 ≤ 2 * n))
  have hh : hmin s (2 * n) ≤ (|(r.num : ℝ)| + r.den * c') * ((2 * n : ℕ) : ℝ) ^ k := by
    calc hmin s (2 * n) ≤ |(r.num : ℝ)| + r.den * Ssum s (2 * n) := h1
      _ ≤ |(r.num : ℝ)| * ((2 * n : ℕ) : ℝ) ^ k + r.den * (c' * ((2 * n : ℕ) : ℝ) ^ k) := by
          nlinarith [abs_nonneg (r.num : ℝ)]
      _ = _ := by ring
  have hh0 : 0 < hmin s (2 * n) :=
    lt_of_lt_of_le (lt_of_lt_of_le hσ (hbd (2 * n) (by omega)).1) (hmin_ge_S s ha (2 * n) hN2 hex')
  unfold xn
  refine div_le_div_of_nonneg_right ?_ hnR.le
  calc Real.logb 2 (hmin s (2 * n))
      ≤ Real.logb 2 ((|(r.num : ℝ)| + r.den * c') * ((2 * n : ℕ) : ℝ) ^ k) :=
        Real.logb_le_logb_of_le (by norm_num) hh0 hh
    _ = _ := by
        rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow]
        push_cast; ring

theorem x_upper_pig (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1)
    (hdep : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0)
    (hgr : ∃ (C c : ℝ) (N0 : ℕ), ∀ N : ℕ, N0 ≤ N → Ssum s N ≤ c * (N : ℝ) ^ C) :
    ∃ (C2 k2 : ℝ), ∀ᶠ n : ℕ in atTop, xn s n ≤ 1 + (C2 + k2 * Real.logb 2 (2 * n)) / n := by
  obtain ⟨N1, σ0, τ0, hN1, hσ, hτ, hex, hbd⟩ := large_data s ha hdep
  obtain ⟨c', k, hc', hS⟩ := S_bound s hgr
  obtain ⟨C, c, N0, hgrow⟩ := hgr
  refine ⟨Real.logb 2 3 + (s.e 0 + Real.logb 2 c') / 2, k / 2, ?_⟩
  have hev := eventually_poly_le_exp c C
  have hev2 : ∀ᶠ n : ℕ in atTop, c * ((2 * n : ℕ) : ℝ) ^ C ≤ 2 ^ (2 * n) :=
    (tendsto_id.const_mul_atTop' (by norm_num : 0 < 2)).eventually hev
  filter_upwards [hS, hev2, eventually_ge_atTop (N1 + N0 + 1)] with n hSn hn hnN
  have hnR : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have hN2 : 2 ≤ 2 * n := by omega
  have hex' := hex _ (by omega : N1 ≤ 2 * n)
  have hSle : Ssum s (2 * n) ≤ (2 : ℝ) ^ (2 * n + s.e 0) :=
    (hgrow (2 * n) (by omega)).trans (hn.trans (pow_le_pow_right₀ (by norm_num) (by omega)))
  have hpig := hmin_pigeon s ha (2 * n) hN2 hex' hSle
  have hS0 := Ssum_pos s ha.pos (2 * n) hex'
  have hh0 : 0 < hmin s (2 * n) := lt_of_lt_of_le hS0 (hmin_ge_S s ha (2 * n) hN2 hex')
  have hM0 : (0 : ℝ) < 2 ^ (2 * n + s.e 0) := by positivity
  unfold xn
  have hlog : Real.logb 2 (hmin s (2 * n)) ≤ Real.logb 2 3 + ((2 * n + s.e 0 : ℕ) +
      (Real.logb 2 c' + k * Real.logb 2 ((2 * n : ℕ) : ℝ))) / 2 := by
    calc Real.logb 2 (hmin s (2 * n))
        ≤ Real.logb 2 (3 * Real.sqrt ((2 : ℝ) ^ (2 * n + s.e 0) * Ssum s (2 * n))) :=
          Real.logb_le_logb_of_le (by norm_num) hh0 hpig
      _ = Real.logb 2 3 + (Real.logb 2 ((2 : ℝ) ^ (2 * n + s.e 0)) + Real.logb 2 (Ssum s (2 * n))) / 2 := by
          rw [Real.logb_mul (by norm_num) (by positivity), logb_two_sqrt _ (by positivity),
            Real.logb_mul hM0.ne' hS0.ne']
      _ ≤ _ := by
          rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
          have : Real.logb 2 (Ssum s (2 * n)) ≤ Real.logb 2 c' + k * Real.logb 2 ((2 * n : ℕ) : ℝ) := by
            calc Real.logb 2 (Ssum s (2 * n)) ≤ Real.logb 2 (c' * ((2 * n : ℕ) : ℝ) ^ k) :=
                  Real.logb_le_logb_of_le (by norm_num) hS0 hSn
              _ = _ := by
                  rw [Real.logb_mul hc'.ne' (by
                    have : (0 : ℝ) < ((2 * n : ℕ) : ℝ) := by exact_mod_cast (by omega : 0 < 2 * n)
                    positivity), Real.logb_pow]
          push_cast at this ⊢
          linarith
  rw [div_le_iff₀ hnR]
  have e : (1 + (Real.logb 2 3 + (s.e 0 + Real.logb 2 c') / 2 + k / 2 * Real.logb 2 (2 * n)) / n) * n =
      n + (Real.logb 2 3 + (s.e 0 + Real.logb 2 c') / 2 + k / 2 * Real.logb 2 (2 * n)) := by
    field_simp
  rw [e]
  push_cast at hlog
  linarith

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem rate_rational (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1)
    (hdep : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0)
    (hgr : ∃ (C c : ℝ) (N0 : ℕ), ∀ N : ℕ, N0 ≤ N → Ssum s N ≤ c * (N : ℝ) ^ C)
    (r : ℚ) (hθ : theta s = (r : ℚ_[2])) :
    Tendsto (rate s) atTop (𝓝 (2 - Real.logb 2 s.a)) := by
  obtain ⟨C1, hC1⟩ := rate_approx s ha hη hdep hgr
  obtain ⟨σ0, hσ, hxl⟩ := x_lower s ha hdep
  obtain ⟨γ, k, hγ, hxu⟩ := x_upper_rat s ha hdep hgr r hθ
  have hε := tendsto_eps C1 2 (by norm_num)
  have hx : Tendsto (xn s) atTop (𝓝 0) := by
    have hl : Tendsto (fun n : ℕ => Real.logb 2 σ0 / n) atTop (𝓝 0) :=
      tendsto_const_div_atTop_nhds_zero_nat _
    have hu := tendsto_lin_log (Real.logb 2 γ) k
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le' hl hu hxl hxu
  have hlow : Tendsto (fun n : ℕ => (2 - Real.logb 2 s.a) - xn s n - (C1 + Real.logb 2 (2 * n)) / n)
      atTop (𝓝 (2 - Real.logb 2 s.a)) := by
    simpa using (tendsto_const_nhds.sub hx).sub hε
  have hup : Tendsto (fun n : ℕ => (2 - Real.logb 2 s.a) - xn s n + (C1 + Real.logb 2 (2 * n)) / n)
      atTop (𝓝 (2 - Real.logb 2 s.a)) := by
    simpa using (tendsto_const_nhds.sub hx).add hε
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlow hup ?_ ?_
  · filter_upwards [hC1] with n hn
    have := (abs_le.1 hn).1
    unfold xn at *
    linarith
  · filter_upwards [hC1] with n hn
    have := (abs_le.1 hn).2
    unfold xn at *
    linarith

theorem rate_irr_lower (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1)
    (hdep : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0)
    (hgr : ∃ (C c : ℝ) (N0 : ℕ), ∀ N : ℕ, N0 ≤ N → Ssum s N ≤ c * (N : ℝ) ^ C)
    (ε : ℝ) (hε : 0 < ε) : ∀ᶠ n : ℕ in atTop, (2 - Real.logb 2 s.a) - 1 - ε ≤ rate s n := by
  obtain ⟨C1, hC1⟩ := rate_approx s ha hη hdep hgr
  obtain ⟨C2, k2, hxu⟩ := x_upper_pig s ha hη hdep hgr
  have h1 := (tendsto_eps C1 2 (by norm_num)).eventually (gt_mem_nhds (by linarith : (0 : ℝ) < ε / 2))
  have h2 := (tendsto_lin_log C2 k2).eventually (gt_mem_nhds (by linarith : (0 : ℝ) < ε / 2))
  filter_upwards [hC1, hxu, h1, h2] with n hn hx h1' h2'
  have := (abs_le.1 hn).1
  unfold xn at hx
  linarith

theorem rate_irr_upper (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1)
    (hdep : ∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0)
    (hgr : ∃ (C c : ℝ) (N0 : ℕ), ∀ N : ℕ, N0 ≤ N → Ssum s N ≤ c * (N : ℝ) ^ C)
    (hirr : ¬ ∃ r : ℚ, theta s = (r : ℚ_[2])) (ε : ℝ) (hε : 0 < ε) :
    ∃ᶠ n : ℕ in atTop, rate s n ≤ (2 - Real.logb 2 s.a) - 1 + ε := by
  obtain ⟨C1, hC1⟩ := rate_approx s ha hη hdep hgr
  set τ : ℝ := 1 / 2 - min ε 1 / 8 with hτ
  have hm0 : 0 < min ε 1 := lt_min hε one_pos
  have hm1 : min ε 1 ≤ 1 := min_le_right _ _
  have hm2 : min ε 1 ≤ ε := min_le_left _ _
  have hfr := irr_frequent s ha hdep hirr τ (by rw [hτ]; linarith) (by rw [hτ]; linarith)
  have h1 := (tendsto_eps C1 2 (by norm_num)).eventually (gt_mem_nhds (by linarith : (0 : ℝ) < ε / 2))
  refine (hfr.and_eventually (hC1.and (h1.and (eventually_gt_atTop 0)))).mono ?_
  rintro n ⟨hn, hC, h1', hn0⟩
  have hnpos : (0 : ℝ) < n := by exact_mod_cast hn0
  have hlog : 2 * τ * n < Real.logb 2 (hmin s (2 * n)) := by
    have := Real.logb_lt_logb (by norm_num : (1 : ℝ) < 2) (by positivity) hn
    rwa [Real.logb_rpow (by norm_num) (by norm_num)] at this
  have hx : 2 * τ < xn s n := by
    unfold xn; rw [lt_div_iff₀ hnpos]; linarith
  have := (abs_le.1 hC).2
  unfold xn at hx this
  have hτ2 : 2 * τ = 1 - min ε 1 / 4 := by rw [hτ]; ring
  linarith

theorem logb_three_bounds : 1 < Real.logb 2 3 ∧ Real.logb 2 3 < 8 / 5 := by
  constructor
  · have := Real.logb_lt_logb (by norm_num : (1 : ℝ) < 2) (by norm_num : (0 : ℝ) < 2) (by norm_num : (2 : ℝ) < 3)
    rwa [Real.logb_self_eq_one (by norm_num)] at this
  · have h : Real.logb 2 (3 ^ 5 : ℝ) < Real.logb 2 (2 ^ 8 : ℝ) :=
      Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
    rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at h
    push_cast at h
    linarith

theorem asymptotic_claims (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) :
    AsymptoticClaims s := by
  intro hgr hdep
  have hrat : (∃ r : ℚ, theta s = (r : ℚ_[2])) →
      Tendsto (rate s) atTop (𝓝 (2 - Real.logb 2 s.a)) := by
    rintro ⟨r, hr⟩; exact rate_rational s ha hη hdep hgr r hr
  have hirrl : (¬ ∃ r : ℚ, theta s = (r : ℚ_[2])) →
      liminf (rate s) atTop = 1 - Real.logb 2 s.a := by
    intro hirr
    obtain ⟨C1, hC1⟩ := rate_approx s ha hη hdep hgr
    obtain ⟨σ0, hσ, hxl⟩ := x_lower s ha hdep
    have hb : IsBoundedUnder (· ≥ ·) atTop (rate s) :=
      ⟨(2 - Real.logb 2 s.a) - 1 - 1, (rate_irr_lower s ha hη hdep hgr 1 one_pos).mono fun n hn => hn⟩
    have hbu : IsBoundedUnder (· ≤ ·) atTop (rate s) := by
      refine ⟨(2 - Real.logb 2 s.a) + |Real.logb 2 σ0| + 1, eventually_map.2 ?_⟩
      have h1 := (tendsto_eps C1 2 (by norm_num)).eventually (gt_mem_nhds (by norm_num : (0 : ℝ) < 1))
      filter_upwards [hC1, hxl, h1, eventually_ge_atTop 1] with n hn hx h1' hn1
      have := (abs_le.1 hn).2
      have hn1' : (1 : ℝ) ≤ n := by exact_mod_cast hn1
      have hl : -|Real.logb 2 σ0| ≤ Real.logb 2 σ0 / n := by
        rw [le_div_iff₀ (by linarith)]
        nlinarith [neg_abs_le (Real.logb 2 σ0), abs_nonneg (Real.logb 2 σ0)]
      unfold xn at this
      have : -|Real.logb 2 σ0| ≤ xn s n := hl.trans hx
      unfold xn at this
      show rate s n ≤ _
      linarith
    have hco : IsCoboundedUnder (· ≥ ·) atTop (rate s) := hbu.isCoboundedUnder_flip
    apply le_antisymm
    · apply le_of_forall_pos_le_add
      intro ε hε
      have := liminf_le_of_frequently_le (rate_irr_upper s ha hη hdep hgr hirr ε hε) hb
      linarith
    · apply le_of_forall_pos_le_add
      intro ε hε
      have := le_liminf_of_le hco (rate_irr_lower s ha hη hdep hgr ε hε)
      linarith
  refine ⟨hrat, hirrl, fun ha3 => ?_⟩
  have h3 : Real.logb 2 (s.a : ℝ) = Real.logb 2 3 := by rw [ha3]; norm_num
  obtain ⟨hb1, hb2⟩ := logb_three_bounds
  constructor
  · intro hfreq hr
    have hlim := hrat hr
    have hev := hlim.eventually (lt_mem_nhds (by rw [h3]; linarith : (2 / 5 : ℝ) < 2 - Real.logb 2 s.a))
    obtain ⟨n, hn1, hn2⟩ := (hfreq.and_eventually hev).exists
    linarith
  · intro hirr
    have := rate_irr_upper s ha hη hdep hgr hirr (Real.logb 2 3 - 3 / 5) (by linarith)
    refine this.mono fun n hn => ?_
    rw [h3] at hn
    linarith

end Collatz.L3899

namespace Collatz.L3899

open Filter Topology

theorem finite_claims (s : Source) (ha : Odd s.a) (hη : s.η = 1 ∨ s.η = -1) (N : ℕ) (hN : 2 ≤ N)
    (hex : ∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) : FiniteClaims s N := by
  have hd := dd_pos s ha.pos N hex
  refine ⟨?_, ⟨?_, ?_⟩, lam2_lower s ha hη N hN hex, ?_, max_over_precision s ha N hN hex, ?_,
    fun z hz ε hε => odd_lifts s ha N hN hex z hz ε hε⟩
  · exact Lat_eq s ha hη N hN hex
  · rw [Dmat_det]; exact hd.ne'
  · intro z; exact Qmin_eq_inv s ha.pos N hd z
  · intro hS
    exact ⟨lam2_upper s ha hη N hN hex hS, log_interval s ha hη N hN hex hS⟩
  · intro Y hθ hc
    exact ⟨hmin_int s ha N hN hex Y hθ hc, bank_direction s ha hη N hN hex Y hθ hc,
      bank_lam2 s ha hη N hN hex Y hθ hc⟩

theorem claim : statement := by
  intro s _ ha hη
  exact ⟨fun N hN hex => finite_claims s ha hη N hN hex, asymptotic_claims s ha hη⟩

end Collatz.L3899
