/-
Collatz/G1Tower/L3668_ProportionalGapWeightedEscape/Lattice.lean -- lattice lemmas in a Euclidean space: the Gram--Schmidt lower bound, the Gram determinant of an
integral change of basis, and the shortest vector of a lattice by Minkowski's convex body theorem.
-/
import Mathlib

section
open InnerProductSpace

namespace Collatz.L3668

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- A nonzero integer combination of a family has length at least the Gram--Schmidt length of its
last nonzero coefficient. -/
theorem gs_lower {n : ℕ} (v : Fin n → V) (z : Fin n → ℤ) (hz : z ≠ 0) (w : V)
    (hw : w = ∑ i, (z i : ℝ) • v i) : ∃ j, ‖gramSchmidt ℝ v j‖ ≤ ‖w‖ := by
  subst hw
  have hne : (Finset.univ.filter fun i => z i ≠ 0).Nonempty := by
    by_contra hcon
    apply hz
    ext i
    by_contra hi
    exact hcon ⟨i, by simpa using hi⟩
  set j := (Finset.univ.filter fun i => z i ≠ 0).max' hne with hj
  have hzj : z j ≠ 0 := by
    have := Finset.max'_mem _ hne
    simpa [← hj] using this
  have hzk : ∀ k, j < k → z k = 0 := by
    intro k hk
    by_contra hk0
    have : k ≤ j := Finset.le_max' _ k (by simpa using hk0)
    exact absurd hk (not_lt.2 this)
  refine ⟨j, ?_⟩
  by_cases hg : gramSchmidt ℝ v j = 0
  · rw [hg, norm_zero]; exact norm_nonneg _
  have hself : inner ℝ (gramSchmidt ℝ v j) (v j) = ‖gramSchmidt ℝ v j‖ ^ 2 := by
    conv_lhs => rw [gramSchmidt_def'' ℝ v j]
    rw [inner_add_right, inner_sum, real_inner_self_eq_norm_sq, Finset.sum_eq_zero, add_zero]
    intro i hi
    rw [inner_smul_right, gramSchmidt_orthogonal ℝ v (Finset.mem_Iio.1 hi).ne', mul_zero]
  have hsum : inner ℝ (gramSchmidt ℝ v j) (∑ i, (z i : ℝ) • v i) =
      (z j : ℝ) * ‖gramSchmidt ℝ v j‖ ^ 2 := by
    rw [inner_sum]
    rw [Finset.sum_eq_single j]
    · rw [inner_smul_right, hself]
    · intro k _ hkj
      rw [inner_smul_right]
      rcases lt_or_gt_of_ne hkj with hlt | hgt
      · rw [gramSchmidt_inv_triangular ℝ v hlt, mul_zero]
      · rw [hzk k hgt]; simp
    · simp
  have hgn : 0 < ‖gramSchmidt ℝ v j‖ := norm_pos_iff.2 hg
  have h1 : |(z j : ℝ)| * ‖gramSchmidt ℝ v j‖ ^ 2 ≤ ‖gramSchmidt ℝ v j‖ * ‖∑ i, (z i : ℝ) • v i‖ := by
    have := abs_real_inner_le_norm (gramSchmidt ℝ v j) (∑ i, (z i : ℝ) • v i)
    rw [hsum, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ ‖gramSchmidt ℝ v j‖ ^ 2)] at this
    exact this
  have hz1 : (1 : ℝ) ≤ |(z j : ℝ)| := by
    have : (1 : ℤ) ≤ |z j| := Int.one_le_abs hzj
    exact_mod_cast this
  have h2 : ‖gramSchmidt ℝ v j‖ * ‖gramSchmidt ℝ v j‖ ≤
      ‖gramSchmidt ℝ v j‖ * ‖∑ i, (z i : ℝ) • v i‖ := by
    calc ‖gramSchmidt ℝ v j‖ * ‖gramSchmidt ℝ v j‖ = 1 * ‖gramSchmidt ℝ v j‖ ^ 2 := by ring
      _ ≤ |(z j : ℝ)| * ‖gramSchmidt ℝ v j‖ ^ 2 := by gcongr
      _ ≤ _ := h1
  exact le_of_mul_le_mul_left h2 hgn

end Collatz.L3668
end

section
open InnerProductSpace

namespace Collatz.L3668

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The Gram matrix. -/
noncomputable def gramM {n : ℕ} (w : Fin n → V) : Matrix (Fin n) (Fin n) ℝ :=
  Matrix.of fun i j => inner ℝ (w i) (w j)

theorem gram_change {n : ℕ} (u v : Fin n → V) (M : Matrix (Fin n) (Fin n) ℤ)
    (h : ∀ i, u i = ∑ j, (M i j : ℝ) • v j) :
    (gramM u).det = ((M.det : ℝ)) ^ 2 * (gramM v).det := by
  have hG : gramM u = M.map (Int.cast : ℤ → ℝ) * gramM v * (M.map (Int.cast : ℤ → ℝ)).transpose := by
    ext i k
    simp only [gramM, Matrix.of_apply, Matrix.mul_apply, Matrix.map_apply, Matrix.transpose_apply]
    rw [h i, h k, sum_inner]
    simp only [inner_smul_left, inner_sum, inner_smul_right, RCLike.conj_to_real,
      Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => by ring
  have hd : (M.map (Int.cast : ℤ → ℝ)).det = (M.det : ℝ) := by
    simpa using ((Int.castRingHom ℝ).map_det M).symm
  rw [hG, Matrix.det_mul, Matrix.det_mul, Matrix.det_transpose, hd]
  ring

end Collatz.L3668
end

section
open InnerProductSpace MeasureTheory

namespace Collatz.L3668

theorem mink_aux {n : ℕ} (hn : 0 < n) (u : Fin n → (Fin n → ℝ)) (hu : LinearIndependent ℝ u) :
    ∃ z : Fin n → ℤ, z ≠ 0 ∧
      ∀ k, |∑ i, (z i : ℝ) * u i k| ≤ |(Matrix.of u).det| ^ ((1 : ℝ) / n) := by
  classical
  have : Nonempty (Fin n) := ⟨⟨0, hn⟩⟩
  have hcard : Fintype.card (Fin n) = Module.finrank ℝ (Fin n → ℝ) := by simp
  let bU : Module.Basis (Fin n) ℝ (Fin n → ℝ) := basisOfLinearIndependentOfCardEqFinrank hu hcard
  have hbU : ∀ i, bU i = u i := fun i => by simp [bU]
  set r : ℝ := |(Matrix.of u).det| ^ ((1 : ℝ) / n) with hr
  have hr0 : 0 ≤ r := by positivity
  let s : Set (Fin n → ℝ) := Set.pi Set.univ fun _ => Set.Icc (-r) r
  have hs_symm : ∀ x ∈ s, -x ∈ s := by
    intro x hx k _
    have := hx k (Set.mem_univ _)
    simp only [Set.mem_Icc, Pi.neg_apply] at this ⊢
    constructor <;> linarith [this.1, this.2]
  have hs_conv : Convex ℝ s := convex_pi fun _ _ => convex_Icc _ _
  have hs_cpt : IsCompact s := isCompact_univ_pi fun _ => isCompact_Icc
  have hvol : volume (ZSpan.fundamentalDomain bU) = ENNReal.ofReal |(Matrix.of u).det| := by
    rw [ZSpan.volume_fundamentalDomain]
    congr 3
    ext i j; simp [hbU]
  have hvs : volume s = ENNReal.ofReal ((2 * r) ^ n) := by
    simp only [s, volume_pi, Measure.pi_pi, Real.volume_Icc]
    rw [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
    rw [ENNReal.ofReal_pow (by linarith)]
    congr 2; ring
  have hrn : r ^ n = |(Matrix.of u).det| := by
    rw [hr, ← Real.rpow_natCast, ← Real.rpow_mul (abs_nonneg _)]
    have : (1 : ℝ) / n * n = 1 := by field_simp
    rw [this, Real.rpow_one]
  have hle : volume (ZSpan.fundamentalDomain bU) * 2 ^ Module.finrank ℝ (Fin n → ℝ) ≤ volume s := by
    rw [hvol, hvs]
    simp only [Module.finrank_fin_fun]
    refine le_of_eq ?_
    calc ENNReal.ofReal |(Matrix.of u).det| * 2 ^ n
        = ENNReal.ofReal |(Matrix.of u).det| * ENNReal.ofReal (2 ^ n) := by
          rw [ENNReal.ofReal_pow (by norm_num), ENNReal.ofReal_ofNat]
      _ = ENNReal.ofReal (|(Matrix.of u).det| * 2 ^ n) := (ENNReal.ofReal_mul (abs_nonneg _)).symm
      _ = ENNReal.ofReal ((2 * r) ^ n) := by rw [mul_pow, hrn]; ring_nf
  have hcnt : Countable ↥(Submodule.span ℤ (Set.range bU)).toAddSubgroup :=
    (inferInstance : Countable ↥(Submodule.span ℤ (Set.range bU)))
  have hdisc : DiscreteTopology ↥(Submodule.span ℤ (Set.range bU)).toAddSubgroup :=
    (inferInstance : DiscreteTopology ↥(Submodule.span ℤ (Set.range bU)))
  obtain ⟨x, hx0, hxs⟩ := exists_ne_zero_mem_lattice_of_measure_mul_two_pow_le_measure
    (μ := volume) (L := (Submodule.span ℤ (Set.range bU)).toAddSubgroup)
    (ZSpan.isAddFundamentalDomain' bU volume) hs_symm hs_conv hs_cpt hle
  obtain ⟨z, hz⟩ := (Submodule.mem_span_range_iff_exists_fun ℤ).1 x.2
  refine ⟨z, ?_, fun k => ?_⟩
  · rintro rfl
    apply hx0
    ext1
    rw [← hz]
    simp
  · have := hxs k (Set.mem_univ _)
    rw [Set.mem_Icc, ← abs_le] at this
    have e : (x : Fin n → ℝ) k = ∑ i, (z i : ℝ) * u i k := by
      rw [← hz]
      simp [hbU, Finset.sum_apply]
    rw [← e]
    exact this

end Collatz.L3668
end

section
open InnerProductSpace MeasureTheory

namespace Collatz.L3668

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

theorem exists_coords {n : ℕ} (w : Fin n → V) (hw : LinearIndependent ℝ w) :
    ∃ u : Fin n → (Fin n → ℝ), LinearIndependent ℝ u ∧
      (∀ c : Fin n → ℝ, ‖∑ i, c i • w i‖ ^ 2 = ∑ k, (∑ i, c i * u i k) ^ 2) ∧
      gramM w = Matrix.of (fun i j => ∑ k, u i k * u j k) := by
  classical
  set W : Submodule ℝ V := Submodule.span ℝ (Set.range w) with hW
  have : FiniteDimensional ℝ W := FiniteDimensional.span_of_finite ℝ (Set.finite_range w)
  have hdim : Module.finrank ℝ W = n := by
    rw [hW, finrank_span_eq_card hw]; simp
  let o : OrthonormalBasis (Fin n) ℝ W := (stdOrthonormalBasis ℝ W).reindex (finCongr hdim)
  let wW : Fin n → W := fun i => ⟨w i, Submodule.subset_span ⟨i, rfl⟩⟩
  have hwW : LinearIndependent ℝ wW := by
    refine LinearIndependent.of_comp W.subtype ?_
    exact hw
  let φ : W →ₗ[ℝ] (Fin n → ℝ) :=
    { toFun := fun x k => o.repr x k
      map_add' := fun x y => by ext k; simp
      map_smul' := fun c x => by ext k; simp }
  have hφinj : Function.Injective φ := by
    intro x y hxy
    apply o.repr.injective
    ext k
    exact congrFun hxy k
  have hnorm : ∀ x : W, ‖(x : V)‖ ^ 2 = ∑ k, (φ x k) ^ 2 := by
    intro x
    have h1 : ‖(x : V)‖ = ‖x‖ := rfl
    rw [h1, ← o.repr.norm_map, EuclideanSpace.norm_sq_eq]
    refine Finset.sum_congr rfl fun k _ => ?_
    simp [φ]
  refine ⟨fun i => φ (wW i), ?_, ?_, ?_⟩
  · have := hwW.map' φ (LinearMap.ker_eq_bot.2 hφinj)
    exact this
  · intro c
    have hx : ∑ i, c i • w i = ((∑ i, c i • wW i : W) : V) := by simp [wW]
    rw [hx, hnorm]
    refine Finset.sum_congr rfl fun k _ => ?_
    simp [map_sum, Finset.sum_apply]
  · ext i j
    simp only [gramM, Matrix.of_apply]
    have : inner ℝ (w i) (w j) = inner ℝ (wW i) (wW j) := rfl
    rw [this, ← o.repr.inner_map_map, EuclideanSpace.inner_eq_star_dotProduct]
    simp [φ, dotProduct, mul_comm]


theorem exists_shortest {n : ℕ} (hn : 0 < n) (w : Fin n → V) (hw : LinearIndependent ℝ w) :
    ∃ z : Fin n → ℤ, z ≠ 0 ∧
      (∀ y' : V, (∃ z' : Fin n → ℤ, z' ≠ 0 ∧ y' = ∑ i, (z' i : ℝ) • w i) →
        ‖∑ i, (z i : ℝ) • w i‖ ≤ ‖y'‖) ∧
      (‖∑ i, (z i : ℝ) • w i‖ ^ 2 / n) ^ n ≤ (gramM w).det := by
  classical
  obtain ⟨u, hu, hnorm, hG⟩ := exists_coords w hw
  have : Nonempty (Fin n) := ⟨⟨0, hn⟩⟩
  have hdet : (gramM w).det = (Matrix.of u).det ^ 2 := by
    have : gramM w = Matrix.of u * (Matrix.of u).transpose := by
      rw [hG]; ext i j; simp [Matrix.mul_apply]
    rw [this, Matrix.det_mul, Matrix.det_transpose]; ring
  obtain ⟨z1, hz1, hz1b⟩ := mink_aux hn u hu
  set r : ℝ := |(Matrix.of u).det| ^ ((1 : ℝ) / n) with hr
  have hr0 : 0 ≤ r := by positivity
  have hrn : r ^ n = |(Matrix.of u).det| := by
    rw [hr, ← Real.rpow_natCast, ← Real.rpow_mul (abs_nonneg _)]
    have : (1 : ℝ) / n * n = 1 := by field_simp
    rw [this, Real.rpow_one]
  set N : (Fin n → ℤ) → ℝ := fun z => ‖∑ i, (z i : ℝ) • w i‖ with hN
  have hNsq : ∀ z : Fin n → ℤ, N z ^ 2 = ∑ k, (∑ i, (z i : ℝ) * u i k) ^ 2 := fun z =>
    hnorm (fun i => (z i : ℝ))
  have hN1 : N z1 ^ 2 ≤ n * r ^ 2 := by
    rw [hNsq]
    calc ∑ k, (∑ i, (z1 i : ℝ) * u i k) ^ 2 ≤ ∑ _k : Fin n, r ^ 2 := by
          refine Finset.sum_le_sum fun k _ => ?_
          have := hz1b k
          rw [← sq_abs]
          exact pow_le_pow_left₀ (abs_nonneg _) this 2
      _ = n * r ^ 2 := by simp
  -- the finiteness
  have hcard : Fintype.card (Fin n) = Module.finrank ℝ (Fin n → ℝ) := by simp
  let bU : Module.Basis (Fin n) ℝ (Fin n → ℝ) := basisOfLinearIndependentOfCardEqFinrank hu hcard
  have hbU : ∀ i, bU i = u i := fun i => by simp [bU]
  let g : (Fin n → ℤ) → (Fin n → ℝ) := fun z k => ∑ i, (z i : ℝ) * u i k
  have hginj : Function.Injective g := by
    intro z z' hzz
    have : ∑ i, ((z i : ℝ) - z' i) • u i = 0 := by
      ext k
      have := congrFun hzz k
      simp only [g] at this
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, sub_mul,
        Finset.sum_sub_distrib]
      linarith
    have h0 := Fintype.linearIndependent_iff.1 hu _ this
    ext i
    have := h0 i
    have : (z i : ℝ) = z' i := by linarith
    exact_mod_cast this
  let F : Set (Fin n → ℤ) := {z | z ≠ 0 ∧ N z ≤ N z1}
  have hFfin : F.Finite := by
    have hS : (({y : Fin n → ℝ | ∀ k, |y k| ≤ N z1} : Set (Fin n → ℝ)) ∩
        (Submodule.span ℤ (Set.range bU) : Set (Fin n → ℝ))).Finite := by
      refine ZSpan.setFinite_inter bU ?_
      have : IsCompact (Set.pi Set.univ fun _ : Fin n => Set.Icc (-N z1) (N z1)) :=
        isCompact_univ_pi fun _ => isCompact_Icc
      refine this.isBounded.subset ?_
      intro y hy k _
      rw [Set.mem_Icc, ← abs_le]
      exact hy k
    refine (hS.preimage (hginj.injOn)).subset ?_
    intro z hz
    refine ⟨fun k => ?_, ?_⟩
    · have hsq : (g z k) ^ 2 ≤ N z ^ 2 := by
        rw [hNsq]
        exact Finset.single_le_sum (f := fun k => (∑ i, (z i : ℝ) * u i k) ^ 2)
          (fun _ _ => sq_nonneg _) (Finset.mem_univ k)
      have h1 : |g z k| ≤ N z := by
        exact abs_le_of_sq_le_sq hsq (norm_nonneg _)
      exact h1.trans hz.2
    · have : g z = ∑ i, (z i) • bU i := by
        ext k; simp [g, hbU, Finset.sum_apply]
      rw [SetLike.mem_coe, this]
      exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩)
  obtain ⟨zs, hzsF, hzsmin⟩ := Set.exists_min_image F N hFfin ⟨z1, hz1, le_rfl⟩
  refine ⟨zs, hzsF.1, fun y' ⟨z', hz', hy'⟩ => ?_, ?_⟩
  · subst hy'
    by_cases hc : N z' ≤ N z1
    · exact hzsmin z' ⟨hz', hc⟩
    · exact hzsF.2.trans (le_of_not_ge hc)
  · have h1 : N zs ^ 2 ≤ n * r ^ 2 :=
      (pow_le_pow_left₀ (norm_nonneg _) hzsF.2 2).trans hN1
    have hnpos : (0 : ℝ) < n := by exact_mod_cast hn
    have h2 : N zs ^ 2 / n ≤ r ^ 2 := by rw [div_le_iff₀ hnpos]; linarith
    rw [hdet]
    calc (N zs ^ 2 / n) ^ n ≤ (r ^ 2) ^ n := pow_le_pow_left₀ (by positivity) h2 n
      _ = ((r ^ n) ^ 2) := by ring
      _ = (Matrix.of u).det ^ 2 := by rw [hrn, sq_abs]

end Collatz.L3668
end

section
open InnerProductSpace

namespace Collatz.L3668

theorem gram_pos {n : ℕ} {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (w : Fin n → V) (hw : LinearIndependent ℝ w) : 0 < (gramM w).det := by
  obtain ⟨u, hu, -, hG⟩ := exists_coords w hw
  have hdet : (gramM w).det = (Matrix.of u).det ^ 2 := by
    have : gramM w = Matrix.of u * (Matrix.of u).transpose := by
      rw [hG]; ext i j; simp [Matrix.mul_apply]
    rw [this, Matrix.det_mul, Matrix.det_transpose]; ring
  have hU : IsUnit (Matrix.of u) := Matrix.linearIndependent_rows_iff_isUnit.1 hu
  have hne : (Matrix.of u).det ≠ 0 := ((Matrix.isUnit_iff_isUnit_det _).1 hU).ne_zero
  rw [hdet]; positivity

/-- Minkowski for a sublattice: the shortest vector of the lattice of `w`, and the Gram determinant
of an integral change of basis. -/
theorem lattice_abstract {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (v w : Fin 55 → V) (hw : LinearIndependent ℝ w) (M : Matrix (Fin 55) (Fin 55) ℤ) (c : ℝ)
    (hMdet : (M.det : ℝ) ^ 2 = c ^ 2) (hc : 0 < c)
    (hb : ∀ i, v i = ∑ j, (M i j : ℝ) • w j) :
    LinearIndependent ℝ v ∧ 0 < (gramM v).det ∧
    ∃ y : V, (∃ z : Fin 55 → ℤ, z ≠ 0 ∧ y = ∑ i, (z i : ℝ) • w i) ∧
      (∀ y' : V, (∃ z' : Fin 55 → ℤ, z' ≠ 0 ∧ y' = ∑ i, (z' i : ℝ) • w i) → ‖y‖ ≤ ‖y'‖) ∧
      (‖y‖ ^ 2 / 55) ^ 55 * c ^ 2 ≤ (gramM v).det := by
  classical
  have hGram : (gramM v).det = (M.det : ℝ) ^ 2 * (gramM w).det := gram_change v w M hb
  have hMne : (M.det : ℝ) ≠ 0 := by
    intro h0
    rw [h0] at hMdet
    have : c ^ 2 = 0 := by rw [← hMdet]; ring
    have := pow_ne_zero 2 hc.ne'
    simp_all
  have hvind : LinearIndependent ℝ v := by
    rw [Fintype.linearIndependent_iff]
    intro c' hc'
    have hdetM : (M.map (Int.cast : ℤ → ℝ)).det ≠ 0 := by
      have : (M.map (Int.cast : ℤ → ℝ)).det = (M.det : ℝ) := by
        simpa using ((Int.castRingHom ℝ).map_det M).symm
      rw [this]; exact hMne
    have h1 : ∑ j, (∑ i, c' i * (M i j : ℝ)) • w j = 0 := by
      have : ∑ i, c' i • v i = ∑ j, (∑ i, c' i * (M i j : ℝ)) • w j := by
        simp only [hb, Finset.smul_sum, smul_smul, Finset.sum_smul]
        rw [Finset.sum_comm]
      rw [← this]; exact hc'
    have h2 := Fintype.linearIndependent_iff.1 hw _ h1
    have h3 : Matrix.vecMul c' (M.map (Int.cast : ℤ → ℝ)) = 0 := by
      ext j
      simp only [Matrix.vecMul, dotProduct, Matrix.map_apply, Pi.zero_apply]
      exact h2 j
    exact fun i => congrFun (Matrix.eq_zero_of_vecMul_eq_zero hdetM h3) i
  refine ⟨hvind, ?_, ?_⟩
  · rw [hGram]
    have := gram_pos w hw
    have hM2 : 0 < (M.det : ℝ) ^ 2 := by positivity
    positivity
  obtain ⟨z, hz0, hzmin, hzG⟩ := exists_shortest (by norm_num : 0 < 55) w hw
  refine ⟨∑ i, (z i : ℝ) • w i, ⟨z, hz0, rfl⟩, hzmin, ?_⟩
  have hzG' : (‖∑ i, (z i : ℝ) • w i‖ ^ 2 / 55) ^ 55 ≤ (gramM w).det := by
    simpa only [Nat.cast_ofNat] using hzG
  calc (‖∑ i, (z i : ℝ) • w i‖ ^ 2 / 55) ^ 55 * c ^ 2
      ≤ (gramM w).det * c ^ 2 := mul_le_mul_of_nonneg_right hzG' (sq_nonneg _)
    _ = (gramM v).det := by rw [hGram, hMdet]; ring

end Collatz.L3668
end
