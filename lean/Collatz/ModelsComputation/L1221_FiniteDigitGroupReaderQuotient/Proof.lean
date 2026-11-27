/-
Collatz/ModelsComputation/L1221_FiniteDigitGroupReaderQuotient/Proof.lean
-- proof of claim L1221.

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient.

Proof route:

* Reader quotient: `u⁻¹ t u = t²` in `G/N`, odd order of `t̄`, `⟨t̄⟩` normal
  with complement `⟨ū⟩`, and the word identity by induction on the last digit
  (`tQ_conj`, `orderOf_tQ_odd`, `isComplement_zpowers`, `word_identity`,
  `quotientPart`).
* Spectral dichotomy for unitary representations on `ι → ℂ`: a norm-one
  chain forces `U x_j = e_j V x_j` by the parallelogram law, its span is
  `G`-invariant and fixed by the relator, hence fixed by `N`
  (`exists_fixed_of_chain`); conversely an eigenvector of `T` generates a chain
  (`exists_chain_of_ker`). Without chains the compactness argument over nested
  compact sets of finite chains gives a uniform contraction at one length
  (`uniform_contraction`), hence an exponential bound (`exp_of_contraction`);
  `dichotomyPart` assembles this for irreducibles.
* Fourier sum over padded words: `Σ_y e(θ y) A(y) = 2^n G_n(θ)`
  (`fourier_sum`), the progression sum bound `‖Σ_{y ≡ a (q)} A(y) x‖ ≤
  2^n sup_θ ‖G_n(θ) x‖` (`prog_sum_norm`), and the three dyadic interval
  inductions (`pT_prefix`, `pT_suffix`, `pT_interval`).
* Regular representation `regρ` on `G → ℂ`: `δ_g = ψ_g + ξ_g` with `ψ_g` the
  uniform function on the coset `g N` and `ξ_g` in the invariant subspace
  `Wsp` of functions with vanishing coset sums, on which `N` has no fixed
  vector (`Wsp_invariant`, `Wsp_fixed`, `xi_mem`); the contraction on `Wsp`
  (`reg_contraction`) gives `reg_estimate`.
* Counting: progressions in intervals (`count_AP`, `crt_int`,
  `sample_as_AP`), the word identity on `N`-cosets
  (`cond_iff`, `cond_iff_mod`), the support size `r' |N|` (`support_ncard`),
  the per-configuration bound `config_bound` and the quantifier bookkeeping
  (`numeric`, `err_bound`, `lawPart_fintype`).
-/
import Collatz.ModelsComputation.L1221_FiniteDigitGroupReaderQuotient.Statement

namespace Collatz.L1221

section Quotient

variable {G : Type} [Group G]

theorem tQ_conj (u v : G) : (uQ u v)⁻¹ * tQ u v * uQ u v = tQ u v ^ 2 := by
  have h : (QuotientGroup.mk (relator u v) : G ⧸ kerN u v) = 1 :=
    (QuotientGroup.eq_one_iff _).2 (Subgroup.subset_normalClosure rfl)
  have h2 : (uQ u v)⁻¹ * tQ u v * uQ u v * (tQ u v ^ 2)⁻¹ = 1 := by
    simpa [relator, uQ, tQ, pow_two] using h
  exact mul_inv_eq_one.1 h2

theorem tQ_conj_pow (u v : G) (k : ℕ) :
    (uQ u v)⁻¹ * tQ u v ^ k * uQ u v = tQ u v ^ (2 * k) := by
  have h := conj_pow (a := (uQ u v)⁻¹) (b := tQ u v) (i := k)
  rw [inv_inv] at h
  rw [← h, tQ_conj, ← pow_mul, mul_comm]

theorem tQ_conj_pow_inv (u v : G) (k : ℕ) :
    (uQ u v)⁻¹ * (tQ u v ^ k)⁻¹ * uQ u v = (tQ u v ^ (2 * k))⁻¹ := by
  rw [← tQ_conj_pow]; group

theorem digit_mk (u v : G) (b : Bool) :
    (QuotientGroup.mk (digit u v b) : G ⧸ kerN u v) =
      uQ u v * (tQ u v ^ b.toNat)⁻¹ := by
  cases b
  · simp [digit, uQ]
  · simp [digit, uQ, tQ, tOf]

theorem wordVal_append_singleton (w : List Bool) (b : Bool) :
    wordVal (w ++ [b]) = 2 * wordVal w + b.toNat := by
  simp [wordVal]

theorem word_identity (u v : G) (w : List Bool) :
    (QuotientGroup.mk (wordProd u v w) : G ⧸ kerN u v) =
      uQ u v ^ w.length * (tQ u v ^ wordVal w)⁻¹ := by
  induction w using List.reverseRecOn with
  | nil => simp [wordProd, wordVal]
  | append_singleton w b ih =>
    have e : wordProd u v (w ++ [b]) = wordProd u v w * digit u v b := by
      simp [wordProd]
    rw [e, QuotientGroup.mk_mul, ih, digit_mk, wordVal_append_singleton]
    have h' : (tQ u v ^ wordVal w)⁻¹ * uQ u v =
        uQ u v * (tQ u v ^ (2 * wordVal w))⁻¹ := by
      rw [← tQ_conj_pow_inv]; group
    simp only [List.length_append, List.length_singleton]
    calc uQ u v ^ w.length * (tQ u v ^ wordVal w)⁻¹ * (uQ u v * (tQ u v ^ b.toNat)⁻¹)
        = uQ u v ^ w.length * ((tQ u v ^ wordVal w)⁻¹ * uQ u v) * (tQ u v ^ b.toNat)⁻¹ := by group
      _ = uQ u v ^ (w.length + 1) * (tQ u v ^ (2 * wordVal w + b.toNat))⁻¹ := by
        rw [h', pow_succ, pow_add, mul_inv_rev, (((Commute.refl (tQ u v)).pow_pow b.toNat (2 * wordVal w)).inv_inv).eq]
        group

theorem orderOf_tQ_odd [Finite G] (u v : G) : Odd (orderOf (tQ u v)) := by
  have hpos : 0 < orderOf (tQ u v) := orderOf_pos _
  have h1 : orderOf (tQ u v ^ 2) = orderOf (tQ u v) := by
    rw [← tQ_conj]
    have := orderOf_injective (MulAut.conj (uQ u v)⁻¹ : G ⧸ kerN u v ≃* G ⧸ kerN u v).toMonoidHom
      (MulAut.conj (uQ u v)⁻¹).injective (tQ u v)
    simpa using this
  by_contra hodd
  have heven : 2 ∣ orderOf (tQ u v) := even_iff_two_dvd.1 (Nat.not_odd_iff_even.1 hodd)
  rw [orderOf_pow' _ (by norm_num : (2 : ℕ) ≠ 0), Nat.gcd_eq_right heven] at h1
  omega

theorem closure_tQ (u v : G) (h : Subgroup.closure {u, v} = ⊤) :
    Subgroup.closure {uQ u v, tQ u v} = ⊤ := by
  rw [eq_top_iff]
  rintro q -
  obtain ⟨g, rfl⟩ := QuotientGroup.mk_surjective q
  have hg : g ∈ Subgroup.closure {u, v} := h ▸ Subgroup.mem_top g
  induction hg using Subgroup.closure_induction with
  | mem x hx =>
    rcases hx with rfl | rfl
    · exact Subgroup.subset_closure (by simp [uQ])
    · have : (QuotientGroup.mk x : G ⧸ kerN u x) = uQ u x * (tQ u x)⁻¹ := by
        simpa [digit] using digit_mk u x true
      rw [this]
      exact Subgroup.mul_mem _ (Subgroup.subset_closure (by simp)) (Subgroup.inv_mem _
        (Subgroup.subset_closure (by simp)))
  | one => simpa using Subgroup.one_mem _
  | mul x y _ _ hx hy => simpa using Subgroup.mul_mem _ hx hy
  | inv x _ hx => simpa using Subgroup.inv_mem _ hx

theorem tQ_conj_zpow (u v : G) (k : ℤ) :
    (uQ u v)⁻¹ * tQ u v ^ k * uQ u v = (tQ u v ^ 2) ^ k := by
  have h := conj_zpow (a := (uQ u v)⁻¹) (b := tQ u v) (i := k)
  rw [inv_inv] at h
  rw [← h, tQ_conj]

theorem conj_inv_mem (u v : G) {x : G ⧸ kerN u v} (hx : x ∈ Subgroup.zpowers (tQ u v)) :
    (uQ u v)⁻¹ * x * uQ u v ∈ Subgroup.zpowers (tQ u v) := by
  obtain ⟨k, rfl⟩ := Subgroup.mem_zpowers_iff.1 hx
  rw [tQ_conj_zpow]
  exact Subgroup.zpow_mem _ (Subgroup.pow_mem _ (Subgroup.mem_zpowers _) 2) _

theorem conj_mem [Finite G] (u v : G) {x : G ⧸ kerN u v}
    (hx : x ∈ Subgroup.zpowers (tQ u v)) :
    uQ u v * x * (uQ u v)⁻¹ ∈ Subgroup.zpowers (tQ u v) := by
  obtain ⟨m, hm⟩ : ∃ m : ℕ, 2 * m = orderOf (tQ u v) * 1 + 1 := by
    obtain ⟨j, hj⟩ := orderOf_tQ_odd u v
    exact ⟨j + 1, by omega⟩
  have h1 : tQ u v ^ (2 * m) = tQ u v := by
    rw [hm, pow_add, pow_mul, pow_orderOf_eq_one, one_pow, one_mul, pow_one]
  have h2 : uQ u v * tQ u v * (uQ u v)⁻¹ = tQ u v ^ m := by
    have := tQ_conj_pow u v m
    rw [h1] at this
    calc uQ u v * tQ u v * (uQ u v)⁻¹
        = uQ u v * ((uQ u v)⁻¹ * tQ u v ^ m * uQ u v) * (uQ u v)⁻¹ := by rw [this]
      _ = tQ u v ^ m := by group
  obtain ⟨k, rfl⟩ := Subgroup.mem_zpowers_iff.1 hx
  have h3 : uQ u v * tQ u v ^ k * (uQ u v)⁻¹ = (tQ u v ^ m) ^ k := by
    rw [← h2, conj_zpow]
  rw [h3]
  exact Subgroup.zpow_mem _ (Subgroup.pow_mem _ (Subgroup.mem_zpowers _) m) _

theorem normal_zpowers_tQ [Finite G] (u v : G) (h : Subgroup.closure {u, v} = ⊤) :
    (Subgroup.zpowers (tQ u v)).Normal := by
  have hle : Subgroup.closure {uQ u v, tQ u v} ≤
      Subgroup.normalizer (Subgroup.zpowers (tQ u v) : Set (G ⧸ kerN u v)) := by
    rw [Subgroup.closure_le]
    rintro x (rfl | rfl)
    · rw [SetLike.mem_coe, Subgroup.mem_normalizer_iff]
      intro y
      constructor
      · exact conj_mem u v
      · intro hy
        have := conj_inv_mem u v hy
        simpa [mul_assoc] using this
    · exact Subgroup.le_normalizer (Subgroup.mem_zpowers _)
  rw [closure_tQ u v h] at hle
  exact Subgroup.normalizer_eq_top_iff.1 (top_le_iff.1 hle)

theorem disjoint_zpowers (u v : G) :
    Disjoint (Subgroup.zpowers (tQ u v)) (Subgroup.zpowers (uQ u v)) := by
  rw [Subgroup.disjoint_def]
  intro x hxt hxu
  obtain ⟨a, rfl⟩ := Subgroup.mem_zpowers_iff.1 hxt
  obtain ⟨b, hb⟩ := Subgroup.mem_zpowers_iff.1 hxu
  have hc : (uQ u v)⁻¹ * tQ u v ^ a * uQ u v = tQ u v ^ a := by
    rw [← hb]; group
  rw [tQ_conj_zpow, ← zpow_natCast, ← zpow_mul] at hc
  have h2 : tQ u v ^ ((((2 : ℕ) : ℤ)) * a) = tQ u v ^ a * tQ u v ^ a := by
    rw [← zpow_add]; congr 1; push_cast; ring
  rw [h2] at hc
  exact (mul_eq_right.1 hc)

theorem isComplement_zpowers [Finite G] (u v : G) (h : Subgroup.closure {u, v} = ⊤) :
    Subgroup.IsComplement' (Subgroup.zpowers (tQ u v)) (Subgroup.zpowers (uQ u v)) := by
  have := normal_zpowers_tQ u v h
  refine Subgroup.isComplement'_of_disjoint_and_mul_eq_univ (disjoint_zpowers u v) ?_
  rw [← Subgroup.normal_mul]
  have : Subgroup.zpowers (tQ u v) ⊔ Subgroup.zpowers (uQ u v) = ⊤ := by
    rw [eq_top_iff, ← closure_tQ u v h, Subgroup.closure_le]
    rintro x (rfl | rfl)
    · exact Subgroup.mem_sup_right (Subgroup.mem_zpowers _)
    · exact Subgroup.mem_sup_left (Subgroup.mem_zpowers _)
  rw [this]; simp

theorem quotientPart [Finite G] (u v : G) (h : Subgroup.closure {u, v} = ⊤) :
    QuotientPart u v :=
  ⟨_, _, orderOf_tQ_odd u v, rfl, rfl, tQ_conj u v, normal_zpowers_tQ u v h,
    isComplement_zpowers u v h, word_identity u v⟩

end Quotient

section Rep

variable {ι : Type} [Fintype ι]

/-- The Euclidean norm on `ι → ℂ`. -/
noncomputable def vn (x : ι → ℂ) : ℝ := Real.sqrt (∑ i, ‖x i‖ ^ 2)

theorem vnorm_eq_vn {d : ℕ} (x : Fin d → ℂ) : vnorm x = vn x := rfl

theorem vn_eq_norm (x : ι → ℂ) : vn x = ‖(WithLp.toLp 2 x : EuclideanSpace ℂ ι)‖ := by
  rw [EuclideanSpace.norm_eq]; rfl

theorem vn_nonneg (x : ι → ℂ) : 0 ≤ vn x := Real.sqrt_nonneg _

theorem vn_add_le (x y : ι → ℂ) : vn (x + y) ≤ vn x + vn y := by
  simp only [vn_eq_norm]
  exact norm_add_le (WithLp.toLp 2 x) (WithLp.toLp 2 y)

theorem vn_smul (c : ℂ) (x : ι → ℂ) : vn (c • x) = ‖c‖ * vn x := by
  simp only [vn_eq_norm]
  exact norm_smul c (WithLp.toLp 2 x)

theorem vn_eq_zero_iff (x : ι → ℂ) : vn x = 0 ↔ x = 0 := by
  rw [vn_eq_norm, norm_eq_zero]
  constructor
  · intro h; exact congrArg WithLp.ofLp h
  · intro h; subst h; rfl

theorem vn_sq (x : ι → ℂ) : vn x ^ 2 = ∑ i, ‖x i‖ ^ 2 :=
  Real.sq_sqrt (Finset.sum_nonneg fun i _ => sq_nonneg _)

theorem vn_unitary [DecidableEq ι] (U : Matrix.unitaryGroup ι ℂ) (x : ι → ℂ) :
    vn ((U : Matrix ι ι ℂ).mulVec x) = vn x := by
  have h : ∀ z : ι → ℂ, ((∑ i, ‖z i‖ ^ 2 : ℝ) : ℂ) = star z ⬝ᵥ z := by
    intro z
    simp only [dotProduct, Complex.ofReal_sum, Pi.star_apply, RCLike.star_def]
    refine Finset.sum_congr rfl fun _ _ => ?_
    rw [mul_comm, Complex.mul_conj', Complex.ofReal_pow]
  have hU : star (U : Matrix ι ι ℂ) * (U : Matrix ι ι ℂ) = 1 :=
    Matrix.mem_unitaryGroup_iff'.1 U.2
  have h2 : star ((U : Matrix ι ι ℂ).mulVec x) ⬝ᵥ (U : Matrix ι ι ℂ).mulVec x =
      star x ⬝ᵥ x := by
    rw [Matrix.star_mulVec, Matrix.dotProduct_mulVec, Matrix.vecMul_vecMul]
    rw [show (U : Matrix ι ι ℂ).conjTranspose * (U : Matrix ι ι ℂ) = 1 from hU,
      Matrix.vecMul_one]
  have h3 : (∑ i, ‖((U : Matrix ι ι ℂ).mulVec x) i‖ ^ 2 : ℝ) = ∑ i, ‖x i‖ ^ 2 := by
    apply Complex.ofReal_injective
    rw [h, h, h2]
  unfold vn
  rw [h3]

theorem norm_phase (θ : ℝ) : ‖phase θ‖ = 1 := by
  unfold phase
  rw [show (2 * Real.pi * Complex.I * θ : ℂ) = ((2 * Real.pi * θ : ℝ) : ℂ) * Complex.I by
    push_cast; ring]
  exact Complex.norm_exp_ofReal_mul_I _

theorem phase_add (a b : ℝ) : phase (a + b) = phase a * phase b := by
  unfold phase
  rw [← Complex.exp_add]; congr 1; push_cast; ring

theorem phase_add_natCast (θ : ℝ) (n : ℕ) : phase (θ + n) = phase θ := by
  rw [phase_add]
  have : phase (n : ℝ) = 1 := by
    unfold phase
    rw [show (2 * Real.pi * Complex.I * ((n : ℝ) : ℂ) : ℂ) = (n : ℂ) * (2 * Real.pi * Complex.I) by
      push_cast; ring]
    exact Complex.exp_nat_mul_two_pi_mul_I n
  rw [this, mul_one]

theorem phase_zero : phase 0 = 1 := by simp [phase]

section Core

variable {G : Type} [Group G] {ι : Type} [Fintype ι] [DecidableEq ι]
  (ρ : G →* Matrix.unitaryGroup ι ℂ) (u v : G)

/-- Generic form of `avgOp`. -/
noncomputable def avg (θ : ℝ) : Matrix ι ι ℂ :=
  (1 / 2 : ℂ) • ((ρ u : Matrix ι ι ℂ) + phase θ • (ρ v : Matrix ι ι ℂ))

/-- Generic form of `fourierProd`. -/
noncomputable def fprod (θ : ℝ) : ℕ → Matrix ι ι ℂ
  | 0 => 1
  | n + 1 => avg ρ u v (2 ^ n * θ) * fprod θ n

theorem avg_mulVec (θ : ℝ) (y : ι → ℂ) :
    (avg ρ u v θ).mulVec y =
      (1 / 2 : ℂ) • ((ρ u : Matrix ι ι ℂ).mulVec y +
        phase θ • (ρ v : Matrix ι ι ℂ).mulVec y) := by
  simp [avg, Matrix.add_mulVec, Matrix.smul_mulVec]

theorem vn_avg_le (θ : ℝ) (y : ι → ℂ) : vn ((avg ρ u v θ).mulVec y) ≤ vn y := by
  rw [avg_mulVec, vn_smul]
  have h1 := vn_add_le ((ρ u : Matrix ι ι ℂ).mulVec y) (phase θ • (ρ v : Matrix ι ι ℂ).mulVec y)
  rw [vn_smul, vn_unitary, norm_phase, one_mul, vn_unitary] at h1
  have : ‖(1 / 2 : ℂ)‖ = 1 / 2 := by simp
  rw [this]
  linarith

theorem avg_eq_of_norm (θ : ℝ) (y : ι → ℂ) (h1 : vn y = 1)
    (h2 : vn ((avg ρ u v θ).mulVec y) = 1) :
    (ρ u : Matrix ι ι ℂ).mulVec y = phase θ • (ρ v : Matrix ι ι ℂ).mulVec y := by
  set a := (ρ u : Matrix ι ι ℂ).mulVec y with ha
  set b := phase θ • (ρ v : Matrix ι ι ℂ).mulVec y with hb
  have hna : vn a = 1 := by rw [ha, vn_unitary, h1]
  have hnb : vn b = 1 := by rw [hb, vn_smul, vn_unitary, norm_phase, one_mul, h1]
  rw [avg_mulVec, vn_smul] at h2
  have h3 : vn (a + b) = 2 := by
    have : ‖(1 / 2 : ℂ)‖ = 1 / 2 := by simp
    rw [this] at h2
    linarith
  have hpar := parallelogram_law_with_norm ℂ (WithLp.toLp 2 a : EuclideanSpace ℂ ι)
    (WithLp.toLp 2 b)
  have e1 : ‖(WithLp.toLp 2 a : EuclideanSpace ℂ ι) + WithLp.toLp 2 b‖ = 2 := by
    rw [← h3, vn_eq_norm]; rfl
  have e2 : ‖(WithLp.toLp 2 a : EuclideanSpace ℂ ι)‖ = 1 := by rw [← vn_eq_norm, hna]
  have e3 : ‖(WithLp.toLp 2 b : EuclideanSpace ℂ ι)‖ = 1 := by rw [← vn_eq_norm, hnb]
  rw [e1, e2, e3] at hpar
  have e4 : ‖(WithLp.toLp 2 a : EuclideanSpace ℂ ι) - WithLp.toLp 2 b‖ = 0 := by
    nlinarith [norm_nonneg ((WithLp.toLp 2 a : EuclideanSpace ℂ ι) - WithLp.toLp 2 b)]
  rw [norm_eq_zero, sub_eq_zero] at e4
  exact congrArg WithLp.ofLp e4

/-- The action of a group element as a linear map. -/
noncomputable def act (g : G) : (ι → ℂ) →ₗ[ℂ] (ι → ℂ) :=
  Matrix.mulVecLin (ρ g : Matrix ι ι ℂ)

theorem act_apply (g : G) (y : ι → ℂ) :
    act ρ g y = (ρ g : Matrix ι ι ℂ).mulVec y := rfl

theorem act_mul (g h : G) (y : ι → ℂ) : act ρ (g * h) y = act ρ g (act ρ h y) := by
  simp [act_apply, Matrix.mulVec_mulVec]

theorem act_one (y : ι → ℂ) : act ρ 1 y = y := by
  simp [act_apply]

theorem act_inv_act (g : G) (y : ι → ℂ) : act ρ g⁻¹ (act ρ g y) = y := by
  rw [← act_mul, inv_mul_cancel, act_one]

theorem act_act_inv (g : G) (y : ι → ℂ) : act ρ g (act ρ g⁻¹ y) = y := by
  rw [← act_mul, mul_inv_cancel, act_one]

theorem inv_eq_pow_sub_one [Finite G] (g : G) : g⁻¹ = g ^ (orderOf g - 1) := by
  have h := orderOf_pos g
  apply inv_eq_of_mul_eq_one_right
  rw [← pow_succ', Nat.sub_add_cancel h, pow_orderOf_eq_one]

/-- A submodule invariant under the generators is invariant under the group. -/
theorem invariant_of_generators [Finite G] (hgen : Subgroup.closure {u, v} = ⊤)
    (W : Submodule ℂ (ι → ℂ)) (hu : ∀ y ∈ W, act ρ u y ∈ W)
    (hv : ∀ y ∈ W, act ρ v y ∈ W) (g : G) : ∀ y ∈ W, act ρ g y ∈ W := by
  have hg : g ∈ Subgroup.closure {u, v} := hgen ▸ Subgroup.mem_top g
  induction hg using Subgroup.closure_induction with
  | mem x hx =>
    rcases hx with rfl | rfl
    · exact hu
    · exact hv
  | one => intro y hy; rwa [act_one]
  | mul x y _ _ hx hy => intro z hz; rw [act_mul]; exact hx _ (hy z hz)
  | inv x _ hx =>
    intro z hz
    have key : ∀ k : ℕ, ∀ y ∈ W, act ρ (x ^ k) y ∈ W := by
      intro k
      induction k with
      | zero => intro y hy; rwa [pow_zero, act_one]
      | succ k ihk => intro y hy; rw [pow_succ, act_mul]; exact ihk _ (hx y hy)
    rw [inv_eq_pow_sub_one]
    exact key _ z hz

/-- If a `G`-invariant subspace is fixed pointwise by the relator, it is fixed by
`N`. -/
theorem fixed_of_relator [Finite G] (W : Submodule ℂ (ι → ℂ))
    (hinv : ∀ g : G, ∀ y ∈ W, act ρ g y ∈ W)
    (hrel : ∀ y ∈ W, act ρ (relator u v) y = y) :
    ∀ n ∈ kerN u v, ∀ y ∈ W, act ρ n y = y := by
  let K : Subgroup G :=
    { carrier := {g | ∀ y ∈ W, act ρ g y = y}
      mul_mem' := by
        intro a b ha hb y hy
        rw [act_mul, hb y hy, ha y hy]
      one_mem' := by intro y _; exact act_one ρ y
      inv_mem' := by
        intro a ha y hy
        have := ha (act ρ a⁻¹ y) (hinv _ y hy)
        rw [act_act_inv] at this
        exact this.symm }
  have hK : K.Normal := by
    refine ⟨fun n hn g y hy => ?_⟩
    rw [act_mul, act_mul]
    have h1 : act ρ g⁻¹ y ∈ W := hinv _ y hy
    rw [hn _ h1, act_act_inv]
  have := Subgroup.normalClosure_le_normal (N := K) (s := {relator u v})
    (by rintro _ rfl; exact hrel)
  intro n hn y hy
  exact this hn y hy

/-- The chain equations: `A(2^j θ) x_j = x_(j+1)` with unit vectors force
`U x_j = e_j V x_j` and `x_(j+1) = U x_j`. -/
theorem chain_eqs (θ : ℝ) (x : ℕ → ι → ℂ) (hx1 : ∀ j, vn (x j) = 1)
    (hx : ∀ j, (avg ρ u v (2 ^ j * θ)).mulVec (x j) = x (j + 1)) (j : ℕ) :
    act ρ u (x j) = phase (2 ^ j * θ) • act ρ v (x j) ∧ x (j + 1) = act ρ u (x j) := by
  have h2 : vn ((avg ρ u v (2 ^ j * θ)).mulVec (x j)) = 1 := by rw [hx j, hx1]
  have h := avg_eq_of_norm ρ u v (2 ^ j * θ) (x j) (hx1 j) h2
  have h' : act ρ u (x j) = phase (2 ^ j * θ) • act ρ v (x j) := h
  refine ⟨h', ?_⟩
  rw [← hx j, avg_mulVec, ← act_apply, ← act_apply, ← h', ← two_smul ℂ, smul_smul]
  norm_num

theorem exists_fixed_of_chain [Finite G] (hgen : Subgroup.closure {u, v} = ⊤)
    (θ : ℝ) (x : ℕ → ι → ℂ) (hx1 : ∀ j, vn (x j) = 1)
    (hx : ∀ j, (avg ρ u v (2 ^ j * θ)).mulVec (x j) = x (j + 1)) :
    ∃ y : ι → ℂ, y ≠ 0 ∧ y ∈ Submodule.span ℂ (Set.range x) ∧
      ∀ n ∈ kerN u v, act ρ n y = y := by
  have hU : ∀ j, act ρ u (x j) = x (j + 1) := fun j => ((chain_eqs ρ u v θ x hx1 hx j).2).symm
  have hne : ∀ j, phase (2 ^ j * θ) ≠ 0 := fun j h => by
    have := norm_phase (2 ^ j * θ); rw [h] at this; simp at this
  have hV : ∀ j, act ρ v (x j) = (phase (2 ^ j * θ))⁻¹ • x (j + 1) := by
    intro j
    obtain ⟨h1, h2⟩ := chain_eqs ρ u v θ x hx1 hx j
    rw [h2, h1, smul_smul, inv_mul_cancel₀ (hne j), one_smul]
  set W : Submodule ℂ (ι → ℂ) := Submodule.span ℂ (Set.range x) with hW
  have hxW : ∀ j, x j ∈ W := fun j => Submodule.subset_span ⟨j, rfl⟩
  have hu : ∀ y ∈ W, act ρ u y ∈ W := by
    intro y hy
    induction hy using Submodule.span_induction with
    | mem z hz => obtain ⟨j, rfl⟩ := hz; rw [hU]; exact hxW _
    | zero => simp
    | add a b _ _ ha hb => rw [map_add]; exact W.add_mem ha hb
    | smul c a _ ha => rw [map_smul]; exact W.smul_mem c ha
  have hv : ∀ y ∈ W, act ρ v y ∈ W := by
    intro y hy
    induction hy using Submodule.span_induction with
    | mem z hz => obtain ⟨j, rfl⟩ := hz; rw [hV]; exact W.smul_mem _ (hxW _)
    | zero => simp
    | add a b _ _ ha hb => rw [map_add]; exact W.add_mem ha hb
    | smul c a _ ha => rw [map_smul]; exact W.smul_mem c ha
  have hinv := invariant_of_generators ρ u v hgen W hu hv
  -- the relator fixes each `x_j`
  have hrel_x : ∀ j, act ρ (relator u v) (x j) = x j := by
    intro j
    have e1 : phase (2 ^ (j + 1) * θ) = (phase (2 ^ j * θ)) ^ 2 := by
      rw [show (2 : ℝ) ^ (j + 1) * θ = 2 ^ j * θ + 2 ^ j * θ by ring, phase_add, sq]
    -- relator = u⁻¹ v⁻¹ u v u⁻¹ v
    have hr : relator u v = u⁻¹ * (v⁻¹ * (u * (v * (u⁻¹ * v)))) := by
      simp [relator, tOf, pow_two, mul_assoc]
    have hv1 : act ρ v⁻¹ (x (j + 2)) = phase (2 ^ (j + 1) * θ) • x (j + 1) := by
      have h := congrArg (act ρ v⁻¹) (hV (j + 1))
      rw [act_inv_act, map_smul] at h
      rw [h, smul_smul, mul_inv_cancel₀ (hne _), one_smul]
    have h1 : act ρ u⁻¹ (x (j + 1)) = x j := by rw [← hU j, act_inv_act]
    rw [hr, act_mul, act_mul, act_mul, act_mul, act_mul, hV j, map_smul, h1, map_smul,
      hV j, smul_smul, map_smul, hU (j + 1), map_smul, hv1, map_smul, map_smul, h1]
    simp only [smul_smul, e1]
    have := hne j
    rw [show (phase (2 ^ j * θ))⁻¹ * (phase (2 ^ j * θ))⁻¹ * (phase (2 ^ j * θ) ^ 2) = 1 by
      field_simp, one_smul]
  have hrel : ∀ y ∈ W, act ρ (relator u v) y = y := by
    intro y hy
    induction hy using Submodule.span_induction with
    | mem z hz => obtain ⟨j, rfl⟩ := hz; exact hrel_x j
    | zero => simp
    | add a b _ _ ha hb => rw [map_add, ha, hb]
    | smul c a _ ha => rw [map_smul, ha]
  refine ⟨x 0, ?_, hxW 0, fun n hn => fixed_of_relator ρ u v W hinv hrel n hn _ (hxW 0)⟩
  intro h0
  have := hx1 0
  rw [h0] at this
  simp [vn] at this

theorem avg_eq_act (θ : ℝ) (y : ι → ℂ) (h : act ρ u y = phase θ • act ρ v y) :
    (avg ρ u v θ).mulVec y = act ρ u y := by
  rw [avg_mulVec, ← act_apply, ← act_apply, ← h, ← two_smul ℂ, smul_smul]
  norm_num

theorem fprod_succ (θ : ℝ) (n : ℕ) :
    fprod ρ u v θ (n + 1) = avg ρ u v (2 ^ n * θ) * fprod ρ u v θ n := rfl

theorem vn_fprod_le (θ : ℝ) (n : ℕ) (x : ι → ℂ) :
    vn ((fprod ρ u v θ n).mulVec x) ≤ vn x := by
  induction n with
  | zero => simp [fprod]
  | succ n ih =>
    rw [fprod_succ, ← Matrix.mulVec_mulVec]
    exact (vn_avg_le ρ u v _ _).trans ih

theorem fprod_add (θ : ℝ) (n m : ℕ) :
    fprod ρ u v θ (n + m) = fprod ρ u v (2 ^ n * θ) m * fprod ρ u v θ n := by
  induction m with
  | zero => simp [fprod]
  | succ m ih =>
    rw [← add_assoc, fprod_succ, ih, fprod_succ, Matrix.mul_assoc,
      show (2 : ℝ) ^ (n + m) * θ = 2 ^ m * (2 ^ n * θ) by rw [pow_add]; ring]

theorem phase_add_intCast (θ : ℝ) (k : ℤ) : phase (θ + k) = phase θ := by
  rw [phase_add]
  have : phase (k : ℝ) = 1 := by
    unfold phase
    rw [show (2 * Real.pi * Complex.I * ((k : ℝ) : ℂ) : ℂ) = (k : ℂ) * (2 * Real.pi * Complex.I) by
      push_cast; ring]
    exact Complex.exp_int_mul_two_pi_mul_I k
  rw [this, mul_one]

theorem fprod_add_intCast (θ : ℝ) (k : ℤ) (n : ℕ) :
    fprod ρ u v (θ + k) n = fprod ρ u v θ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have h : avg ρ u v (2 ^ n * (θ + k)) = avg ρ u v (2 ^ n * θ) := by
      unfold avg
      rw [show (2 : ℝ) ^ n * (θ + k) = 2 ^ n * θ + ((2 ^ n * k : ℤ) : ℝ) by push_cast; ring,
        phase_add_intCast]
    rw [fprod_succ, fprod_succ, ih, h]

theorem exp_of_contraction (W : Submodule ℂ (ι → ℂ))
    (hinv : ∀ (θ : ℝ) (n : ℕ), ∀ x ∈ W, (fprod ρ u v θ n).mulVec x ∈ W)
    (m : ℕ) (hm : 0 < m) (s : ℝ) (hs : s < 1)
    (h : ∀ (θ : ℝ), ∀ x ∈ W, vn ((fprod ρ u v θ m).mulVec x) ≤ s * vn x) :
    ∃ C s' : ℝ, 0 ≤ s' ∧ s' < 1 ∧ ∀ (n : ℕ) (θ : ℝ), ∀ x ∈ W,
      vn ((fprod ρ u v θ n).mulVec x) ≤ C * s' ^ n * vn x := by
  set s₀ : ℝ := max s (1 / 2) with hs₀
  have hs₀pos : 0 < s₀ := lt_of_lt_of_le (by norm_num) (le_max_right _ _)
  have hs₀lt : s₀ < 1 := max_lt hs (by norm_num)
  have h₀ : ∀ (θ : ℝ), ∀ x ∈ W, vn ((fprod ρ u v θ m).mulVec x) ≤ s₀ * vn x :=
    fun θ x hx => (h θ x hx).trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (vn_nonneg _))
  have hk : ∀ (k : ℕ) (θ : ℝ), ∀ x ∈ W,
      vn ((fprod ρ u v θ (k * m)).mulVec x) ≤ s₀ ^ k * vn x := by
    intro k
    induction k with
    | zero => intro θ x _; simp [fprod]
    | succ k ih =>
      intro θ x hx
      rw [Nat.succ_mul, fprod_add, ← Matrix.mulVec_mulVec]
      calc _ ≤ s₀ * vn ((fprod ρ u v θ (k * m)).mulVec x) := h₀ _ _ (hinv _ _ _ hx)
        _ ≤ s₀ * (s₀ ^ k * vn x) := mul_le_mul_of_nonneg_left (ih θ x hx) hs₀pos.le
        _ = s₀ ^ (k + 1) * vn x := by ring
  set s' : ℝ := s₀ ^ ((1 : ℝ) / m) with hs'
  have hs'pos : 0 < s' := Real.rpow_pos_of_pos hs₀pos _
  have hs'lt : s' < 1 := Real.rpow_lt_one hs₀pos.le hs₀lt (by positivity)
  have hs'm : s' ^ m = s₀ := by
    rw [hs', ← Real.rpow_natCast, ← Real.rpow_mul hs₀pos.le]
    have : (1 : ℝ) / m * m = 1 := by field_simp
    rw [this, Real.rpow_one]
  refine ⟨1 / s₀, s', hs'pos.le, hs'lt, ?_⟩
  intro n θ x hx
  have hn : n = (n / m) * m + n % m := by
    rw [mul_comm]; exact (Nat.div_add_mod n m).symm
  have h1 : vn ((fprod ρ u v θ n).mulVec x) ≤ s₀ ^ (n / m) * vn x := by
    conv_lhs => rw [hn]
    rw [fprod_add, ← Matrix.mulVec_mulVec]
    exact (vn_fprod_le ρ u v _ _ _).trans (hk _ θ x hx)
  refine h1.trans ?_
  have h2 : s₀ ^ (n / m + 1) ≤ s' ^ n := by
    rw [← hs'm, ← pow_mul]
    apply pow_le_pow_of_le_one hs'pos.le hs'lt.le
    have h3 := Nat.div_add_mod n m
    have h4 := Nat.mod_lt n hm
    nlinarith
  have h5 : s₀ ^ (n / m) ≤ 1 / s₀ * s' ^ n := by
    rw [div_mul_eq_mul_div, one_mul, le_div_iff₀ hs₀pos]
    calc s₀ ^ (n / m) * s₀ = s₀ ^ (n / m + 1) := (pow_succ _ _).symm
      _ ≤ s' ^ n := h2
  exact mul_le_mul_of_nonneg_right h5 (vn_nonneg _)

theorem continuous_vn : Continuous (vn : (ι → ℂ) → ℝ) := by
  unfold vn; fun_prop

theorem isCompact_vn_one : IsCompact {x : ι → ℂ | vn x = 1} := by
  apply Metric.isCompact_of_isClosed_isBounded
  · exact isClosed_eq continuous_vn continuous_const
  · refine (Metric.isBounded_closedBall (x := (0 : ι → ℂ)) (r := 1)).subset ?_
    intro x hx
    rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg zero_le_one]
    intro i
    have h1 : ‖x i‖ ^ 2 ≤ ∑ j, ‖x j‖ ^ 2 :=
      Finset.single_le_sum (f := fun j => ‖x j‖ ^ 2) (fun j _ => sq_nonneg _) (Finset.mem_univ i)
    have h2 := vn_sq x
    have h3 : vn x = 1 := hx
    rw [h3] at h2
    nlinarith [norm_nonneg (x i)]

theorem continuous_phase : Continuous phase := by
  unfold phase; fun_prop

theorem continuous_avg : Continuous (avg ρ u v) := by
  unfold avg
  have := continuous_phase
  fun_prop

theorem continuous_fprod (n : ℕ) : Continuous (fun θ => fprod ρ u v θ n) := by
  induction n with
  | zero => exact continuous_const
  | succ n ih =>
    have : Continuous (fun θ : ℝ => avg ρ u v (2 ^ n * θ)) :=
      (continuous_avg ρ u v).comp (continuous_const.mul continuous_id)
    exact this.matrix_mul ih

theorem continuous_fprod_apply (n : ℕ) :
    Continuous (fun p : ℝ × (ι → ℂ) => (fprod ρ u v p.1 n).mulVec p.2) :=
  ((continuous_fprod ρ u v n).comp continuous_fst).matrix_mulVec continuous_snd

theorem continuous_act (g : G) : Continuous (act ρ g) :=
  LinearMap.continuous_of_finiteDimensional _

/-- The finite chain condition at `(θ, x)` of length `m`. -/
def Cond (θ : ℝ) (x : ι → ℂ) (m : ℕ) : Prop :=
  ∀ j < m, act ρ u ((act ρ u)^[j] x) = phase (2 ^ j * θ) • act ρ v ((act ρ u)^[j] x)

theorem cond_of_norm_one (m : ℕ) (θ : ℝ) (x : ι → ℂ) (hx : vn x = 1)
    (h : vn ((fprod ρ u v θ m).mulVec x) = 1) : Cond ρ u v θ x m := by
  have hy : ∀ j ≤ m, vn ((fprod ρ u v θ j).mulVec x) = 1 := by
    intro j hj
    apply le_antisymm
    · exact (vn_fprod_le ρ u v θ j x).trans hx.le
    · have e : fprod ρ u v θ (j + (m - j)) = fprod ρ u v (2 ^ j * θ) (m - j) * fprod ρ u v θ j :=
        fprod_add ρ u v θ j (m - j)
      have := vn_fprod_le ρ u v (2 ^ j * θ) (m - j) ((fprod ρ u v θ j).mulVec x)
      rw [Matrix.mulVec_mulVec, ← e, Nat.add_sub_cancel' hj, h] at this
      exact this
  have key : ∀ j ≤ m, (fprod ρ u v θ j).mulVec x = (act ρ u)^[j] x := by
    intro j
    induction j with
    | zero => intro _; simp [fprod]
    | succ j ih =>
      intro hj
      have ih' := ih (Nat.le_of_succ_le hj)
      have e1 : (fprod ρ u v θ (j + 1)).mulVec x =
          (avg ρ u v (2 ^ j * θ)).mulVec ((fprod ρ u v θ j).mulVec x) := by
        rw [fprod_succ, Matrix.mulVec_mulVec]
      have h2 := hy (j + 1) hj
      rw [e1] at h2
      have h3 := avg_eq_of_norm ρ u v (2 ^ j * θ) _ (hy j (Nat.le_of_succ_le hj)) h2
      rw [e1, avg_eq_act ρ u v _ _ (by rw [act_apply, act_apply]; exact h3),
        Function.iterate_succ_apply', ih']
  intro j hj
  have h4 := avg_eq_of_norm ρ u v (2 ^ j * θ) _ (hy j hj.le) (by
    have := hy (j + 1) hj
    rwa [fprod_succ, ← Matrix.mulVec_mulVec] at this)
  rw [key j hj.le] at h4
  rw [act_apply, act_apply]
  exact h4

theorem isClosed_cond (m : ℕ) :
    IsClosed {p : ℝ × (ι → ℂ) | Cond ρ u v p.1 p.2 m} := by
  have : {p : ℝ × (ι → ℂ) | Cond ρ u v p.1 p.2 m} =
      ⋂ j ∈ Finset.range m, {p : ℝ × (ι → ℂ) |
        act ρ u ((act ρ u)^[j] p.2) = phase (2 ^ j * p.1) • act ρ v ((act ρ u)^[j] p.2)} := by
    ext p
    simp [Cond]
  rw [this]
  refine isClosed_biInter fun j _ => isClosed_eq ?_ ?_
  · exact (continuous_act ρ u).comp (((continuous_act ρ u).iterate j).comp continuous_snd)
  · exact ((continuous_phase.comp (continuous_const.mul continuous_fst)).smul
      ((continuous_act ρ v).comp (((continuous_act ρ u).iterate j).comp continuous_snd)))

theorem cond_mono {θ : ℝ} {x : ι → ℂ} {m n : ℕ} (h : m ≤ n) (hc : Cond ρ u v θ x n) :
    Cond ρ u v θ x m := fun j hj => hc j (lt_of_lt_of_le hj h)

theorem uniform_contraction (W : Submodule ℂ (ι → ℂ)) (hWu : ∀ y ∈ W, act ρ u y ∈ W)
    (hno : ¬ ∃ (θ : ℝ) (x : ℕ → ι → ℂ), (∀ j, x j ∈ W) ∧ (∀ j, vn (x j) = 1) ∧
      ∀ j, (avg ρ u v (2 ^ j * θ)).mulVec (x j) = x (j + 1)) :
    ∃ m : ℕ, 0 < m ∧ ∃ s : ℝ, s < 1 ∧ ∀ (θ : ℝ), ∀ x ∈ W,
      vn ((fprod ρ u v θ m).mulVec x) ≤ s * vn x := by
  by_contra hcon
  push Not at hcon
  set K : Set (ℝ × (ι → ℂ)) :=
    Set.Icc (0 : ℝ) 1 ×ˢ ((W : Set (ι → ℂ)) ∩ {x : ι → ℂ | vn x = 1}) with hK
  have hKc : IsCompact K :=
    isCompact_Icc.prod (isCompact_vn_one.inter_left (Submodule.closed_of_finiteDimensional W))
  -- a unit vector in `W`
  obtain ⟨x₁, hx₁W, hx₁⟩ : ∃ x ∈ W, vn x = 1 := by
    obtain ⟨θ, x, hxW, hx⟩ := hcon 1 one_pos 0 zero_lt_one
    have hvx : 0 < vn x := by
      refine lt_of_le_of_ne (vn_nonneg _) (fun h0 => ?_)
      have := (vn_eq_zero_iff x).1 h0.symm
      subst this
      simp [vn] at hx
    refine ⟨((vn x : ℂ)⁻¹) • x, W.smul_mem _ hxW, ?_⟩
    rw [vn_smul]; simp [abs_of_pos hvx, hvx.ne']
  -- every length admits a norm-one chain
  have hex : ∀ m : ℕ, 0 < m → ∃ p ∈ K, vn ((fprod ρ u v p.1 m).mulVec p.2) = 1 := by
    intro m hm
    have hne : K.Nonempty := ⟨(0, x₁), ⟨⟨le_refl _, zero_le_one⟩, hx₁W, hx₁⟩⟩
    obtain ⟨p, hpK, hmax⟩ := hKc.exists_isMaxOn hne
      (continuous_vn.comp (continuous_fprod_apply ρ u v m)).continuousOn
    refine ⟨p, hpK, le_antisymm ?_ ?_⟩
    · exact (vn_fprod_le ρ u v _ _ _).trans (le_of_eq hpK.2.2)
    · by_contra hlt
      push Not at hlt
      obtain ⟨θ, x, hxW, hx⟩ := hcon m hm _ hlt
      have hvx : 0 < vn x := by
        refine lt_of_le_of_ne (vn_nonneg _) (fun h0 => ?_)
        have := (vn_eq_zero_iff x).1 h0.symm
        subst this
        simp [vn] at hx
      have hmem : (θ - ⌊θ⌋, ((vn x : ℂ)⁻¹) • x) ∈ K := by
        refine ⟨⟨?_, ?_⟩, W.smul_mem _ hxW, ?_⟩
        · have := Int.floor_le θ; show 0 ≤ θ - ⌊θ⌋; linarith
        · have := Int.lt_floor_add_one θ; show θ - ⌊θ⌋ ≤ 1; linarith
        · show vn (((vn x : ℂ)⁻¹) • x) = 1
          rw [vn_smul]; simp [abs_of_pos hvx, hvx.ne']
      have h1 := hmax hmem
      have e : fprod ρ u v (θ - ⌊θ⌋) m = fprod ρ u v θ m := by
        have := fprod_add_intCast ρ u v θ (-⌊θ⌋) m
        simpa [sub_eq_add_neg] using this
      change vn ((fprod ρ u v (θ - ⌊θ⌋) m).mulVec (((vn x : ℂ)⁻¹) • x)) ≤
        vn ((fprod ρ u v p.1 m).mulVec p.2) at h1
      rw [e, Matrix.mulVec_smul, vn_smul] at h1
      have : (‖((vn x : ℂ)⁻¹)‖ : ℝ) = (vn x)⁻¹ := by simp [abs_of_pos hvx]
      rw [this] at h1
      rw [inv_mul_le_iff₀ hvx] at h1
      linarith
  -- the nested compact sets of chain conditions
  set t : ℕ → Set (ℝ × (ι → ℂ)) := fun i =>
    K ∩ {p | Cond ρ u v p.1 p.2 (i + 1)} with ht
  have htd : ∀ i, t (i + 1) ⊆ t i := fun i p hp =>
    ⟨hp.1, cond_mono ρ u v (Nat.le_succ _) hp.2⟩
  have htn : ∀ i, (t i).Nonempty := by
    intro i
    obtain ⟨p, hpK, hp⟩ := hex (i + 1) (Nat.succ_pos _)
    exact ⟨p, hpK, cond_of_norm_one ρ u v _ _ _ hpK.2.2 hp⟩
  have htcl : ∀ i, IsClosed (t i) := fun i =>
    hKc.isClosed.inter (isClosed_cond ρ u v (i + 1))
  have ht0 : IsCompact (t 0) := hKc.inter_right (isClosed_cond ρ u v 1)
  obtain ⟨p, hp⟩ := IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed t htd htn
    ht0 htcl
  rw [Set.mem_iInter] at hp
  apply hno
  have h0 : vn p.2 = 1 := (hp 0).1.2.2
  have h0W : p.2 ∈ W := (hp 0).1.2.1
  refine ⟨p.1, fun j => (act ρ u)^[j] p.2, ?_, ?_, ?_⟩
  · intro j
    induction j with
    | zero => exact h0W
    | succ j ih =>
      show (act ρ u)^[j + 1] p.2 ∈ W
      rw [Function.iterate_succ_apply']
      exact hWu _ ih
  · intro j
    induction j with
    | zero => exact h0
    | succ j ih =>
      show vn ((act ρ u)^[j + 1] p.2) = 1
      rw [Function.iterate_succ_apply', act_apply, vn_unitary]
      exact ih
  · intro j
    have hc := (hp j).2 j (Nat.lt_succ_self j)
    show (avg ρ u v (2 ^ j * p.1)).mulVec ((act ρ u)^[j] p.2) = (act ρ u)^[j + 1] p.2
    rw [Function.iterate_succ_apply']
    exact avg_eq_act ρ u v _ _ hc

theorem exists_chain_of_ker [Nonempty ι] (hN : kerN u v ≤ ρ.ker) :
    ∃ (θ : ℝ) (x : ℕ → ι → ℂ), (∀ j, vn (x j) = 1) ∧
      ∀ j, (avg ρ u v (2 ^ j * θ)).mulVec (x j) = x (j + 1) := by
  set t : G := tOf u v with ht
  -- the relation `t u = u t²` in the representation
  have hrel : ρ (relator u v) = 1 :=
    MonoidHom.mem_ker.1 (hN (Subgroup.subset_normalClosure rfl))
  have hrel2 : ∀ y, act ρ t (act ρ u y) = act ρ u (act ρ t (act ρ t y)) := by
    intro y
    have h1 : ρ (u⁻¹ * t * u) = ρ (t ^ 2) := by
      have : ρ (u⁻¹ * t * u * (t ^ 2)⁻¹) = 1 := hrel
      rw [map_mul, map_inv, mul_inv_eq_one] at this
      exact this
    have h2 : ρ (t * u) = ρ (u * t ^ 2) := by
      rw [show t * u = u * (u⁻¹ * t * u) by group, map_mul, h1, ← map_mul]
    have h3 : act ρ (t * u) y = act ρ (u * t ^ 2) y := by rw [act_apply, act_apply, h2]
    rw [act_mul, act_mul, pow_two, act_mul] at h3
    exact h3
  -- an eigenvector of `T`
  obtain ⟨c, hc⟩ := Module.End.exists_eigenvalue (act ρ t)
  obtain ⟨x0, hx0⟩ := hc.exists_hasEigenvector
  have hx0ne : x0 ≠ 0 := hx0.2
  have hTx0 : act ρ t x0 = c • x0 := Module.End.mem_eigenspace_iff.1 hx0.1
  have hvn0 : 0 < vn x0 := lt_of_le_of_ne (vn_nonneg _) (fun h => hx0ne ((vn_eq_zero_iff _).1 h.symm))
  have hcn : ‖c‖ = 1 := by
    have := vn_unitary (ρ t) x0
    rw [← act_apply, hTx0, vn_smul] at this
    have h : (‖c‖ - 1) * vn x0 = 0 := by linarith
    rcases mul_eq_zero.1 h with h | h
    · linarith
    · linarith
  obtain ⟨θ, hθ⟩ : ∃ θ : ℝ, c = phase θ := by
    refine ⟨Complex.arg c / (2 * Real.pi), ?_⟩
    have := Complex.norm_mul_exp_arg_mul_I c
    rw [hcn, Complex.ofReal_one, one_mul] at this
    refine this.symm.trans ?_
    unfold phase
    congr 1
    have : Real.pi ≠ 0 := Real.pi_ne_zero
    push_cast
    field_simp
  -- the chain `x_j = u^j x0 / |x0|`
  set z : ℕ → ι → ℂ := fun j => (act ρ u)^[j] x0 with hz
  have hz0 : z 0 = x0 := rfl
  have hzs : ∀ j, z (j + 1) = act ρ u (z j) := fun j => Function.iterate_succ_apply' _ _ _
  have hP : ∀ j, act ρ t (z j) = phase (2 ^ j * θ) • z j := by
    intro j
    induction j with
    | zero => rw [hz0, hTx0, hθ]; simp
    | succ j ih =>
      rw [hzs, hrel2, ih, map_smul, map_smul, ih, map_smul, smul_smul, ← phase_add]
      congr 2
      ring
  have hV : ∀ j, act ρ v (z j) = (phase (2 ^ j * θ))⁻¹ • z (j + 1) := by
    intro j
    have hvt : v = u * t⁻¹ := by simp [ht, tOf]
    rw [hvt, act_mul]
    have : act ρ t⁻¹ (z j) = (phase (2 ^ j * θ))⁻¹ • z j := by
      have h := congrArg (act ρ t⁻¹) (hP j)
      rw [act_inv_act, map_smul] at h
      have hne : phase (2 ^ j * θ) ≠ 0 := fun h => by
        have := norm_phase (2 ^ j * θ); rw [h] at this; simp at this
      rw [eq_inv_smul_iff₀ hne]
      exact h.symm
    rw [this, map_smul, hzs]
  have hvn : ∀ j, vn (z j) = vn x0 := by
    intro j
    induction j with
    | zero => rfl
    | succ j ih => rw [hzs, act_apply, vn_unitary, ih]
  refine ⟨θ, fun j => ((vn x0 : ℂ)⁻¹) • z j, ?_, ?_⟩
  · intro j
    rw [vn_smul, hvn]
    simp [abs_of_pos hvn0, hvn0.ne']
  · intro j
    rw [avg_mulVec, ← act_apply, ← act_apply, map_smul, map_smul, hV j, hzs, smul_comm, smul_smul]
    have hne : phase (2 ^ j * θ) ≠ 0 := fun h => by
      have := norm_phase (2 ^ j * θ); rw [h] at this; simp at this
    show _ = ((vn x0 : ℂ)⁻¹) • z (j + 1)
    rw [hzs, smul_add, smul_smul, smul_smul, smul_smul, ← add_smul]
    congr 1
    field_simp
    ring

/-- The pointwise `N`-fixed vectors. -/
def fixN : Submodule ℂ (ι → ℂ) where
  carrier := {y | ∀ n ∈ kerN u v, act ρ n y = y}
  add_mem' := by
    intro a b ha hb n hn
    rw [map_add, ha n hn, hb n hn]
  zero_mem' := by intro n _; simp
  smul_mem' := by
    intro c a ha n hn
    rw [map_smul, ha n hn]

theorem fixN_invariant (g : G) : ∀ y ∈ fixN ρ u v, act ρ g y ∈ fixN ρ u v := by
  intro y hy n hn
  have h1 : g⁻¹ * n * g ∈ kerN u v := by
    have := (inferInstance : (kerN u v).Normal).conj_mem n hn g⁻¹
    simpa using this
  have h := hy _ h1
  rw [act_mul, act_mul] at h
  have h2 := congrArg (act ρ g) h
  rwa [act_act_inv] at h2

theorem ker_of_fixN_top (hW : fixN ρ u v = ⊤) : kerN u v ≤ ρ.ker := by
  intro n hn
  rw [MonoidHom.mem_ker]
  have h : ∀ y, act ρ n y = y := fun y => by
    have : y ∈ fixN ρ u v := by rw [hW]; trivial
    exact this n hn
  have h2 : Matrix.toLin' (ρ n : Matrix ι ι ℂ) = Matrix.toLin' (1 : Matrix ι ι ℂ) := by
    refine LinearMap.ext fun y => ?_
    simpa [Matrix.toLin'_apply', act_apply] using h y
  exact Subtype.ext (Matrix.toLin'.injective h2)

end Core

theorem fourierProd_eq {G : Type} [Group G] {d : ℕ} (ρ : G →* Matrix.unitaryGroup (Fin d) ℂ)
    (u v : G) (θ : ℝ) (n : ℕ) : fourierProd ρ u v θ n = fprod ρ u v θ n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [fourierProd, fprod, ih]; rfl

theorem dichotomyPart {G : Type} [Group G] [Finite G] (u v : G)
    (hgen : Subgroup.closure {u, v} = ⊤) : DichotomyPart u v := by
  intro d ρ hirr
  obtain ⟨hd, hirr⟩ := hirr
  haveI : Nonempty (Fin d) := ⟨⟨0, hd⟩⟩
  have hchain : HasChain ρ u v ↔ kerN u v ≤ ρ.ker := by
    constructor
    · rintro ⟨θ, x, hx1, hx⟩
      obtain ⟨y, hy0, _, hy⟩ := exists_fixed_of_chain ρ u v hgen θ x hx1 hx
      have hyW : y ∈ fixN ρ u v := hy
      rcases hirr (fixN ρ u v) (fun g => fixN_invariant ρ u v g) with h | h
      · rw [h] at hyW
        exact absurd ((Submodule.mem_bot ℂ).1 hyW) hy0
      · exact ker_of_fixN_top ρ u v h
    · intro hN
      exact exists_chain_of_ker ρ u v hN
  refine ⟨hchain, fun hN => ?_⟩
  have hno : ¬ ∃ (θ : ℝ) (x : ℕ → Fin d → ℂ), (∀ j, x j ∈ (⊤ : Submodule ℂ (Fin d → ℂ))) ∧
      (∀ j, vn (x j) = 1) ∧ ∀ j, (avg ρ u v (2 ^ j * θ)).mulVec (x j) = x (j + 1) :=
    fun ⟨θ, x, _, h1, h2⟩ => hN (hchain.1 ⟨θ, x, h1, h2⟩)
  obtain ⟨m, hm, s, hs, h⟩ := uniform_contraction ρ u v ⊤ (fun _ _ => trivial) hno
  obtain ⟨C, s', h0, h1, h2⟩ := exp_of_contraction ρ u v ⊤ (fun _ _ _ _ => trivial) m hm s hs (fun θ x hx => h θ x hx)
  exact ⟨C, s', h0, h1, fun n θ x => by rw [vnorm_eq_vn, vnorm_eq_vn, fourierProd_eq]; exact h2 n θ x trivial⟩

section Words

/-- The `n`-digit padded word of `y`, most significant digit first. -/
def bw : ℕ → ℕ → List Bool
  | 0, _ => []
  | n + 1, y => decide (2 ^ n ≤ y) :: bw n (y % 2 ^ n)

theorem length_bw (n y : ℕ) : (bw n y).length = n := by
  induction n generalizing y with
  | zero => rfl
  | succ n ih => simp [bw, ih]

theorem wordVal_foldl (w : List Bool) (a : ℕ) :
    w.foldl (fun x b => 2 * x + b.toNat) a = a * 2 ^ w.length + wordVal w := by
  induction w generalizing a with
  | nil => simp [wordVal]
  | cons b w ih =>
    show List.foldl _ (2 * a + b.toNat) w =
      a * 2 ^ (w.length + 1) + List.foldl _ (2 * 0 + b.toNat) w
    rw [ih (2 * a + b.toNat), ih (2 * 0 + b.toNat)]
    ring

theorem wordVal_cons (b : Bool) (w : List Bool) :
    wordVal (b :: w) = b.toNat * 2 ^ w.length + wordVal w := by
  show List.foldl _ (2 * 0 + b.toNat) w = _
  rw [wordVal_foldl]; ring

theorem wordVal_lt (w : List Bool) : wordVal w < 2 ^ w.length := by
  induction w with
  | nil => simp [wordVal]
  | cons b w ih =>
    rw [wordVal_cons, List.length_cons, pow_succ]
    cases b <;> simp <;> omega

theorem wordVal_bw (n y : ℕ) (hy : y < 2 ^ n) : wordVal (bw n y) = y := by
  induction n generalizing y with
  | zero => simp at hy; simp [bw, wordVal, hy]
  | succ n ih =>
    rw [bw, wordVal_cons, length_bw]
    by_cases h : 2 ^ n ≤ y
    · have hlt : y % 2 ^ n < 2 ^ n := Nat.mod_lt _ (by positivity)
      rw [ih _ hlt]
      have h2 : y - 2 ^ n < 2 ^ n := by rw [pow_succ] at hy; omega
      have h3 : y % 2 ^ n = y - 2 ^ n := by
        rw [Nat.mod_eq_sub_mod h, Nat.mod_eq_of_lt h2]
      simp [h, h3]
    · push Not at h
      rw [Nat.mod_eq_of_lt h, ih _ h]
      simp [not_le.2 h]

theorem bw_eq_of_wordVal (n : ℕ) (w : List Bool) (hw : w.length = n) :
    w = bw n (wordVal w) := by
  induction n generalizing w with
  | zero => simp at hw; simp [hw, bw]
  | succ n ih =>
    obtain ⟨b, w', rfl⟩ := List.exists_cons_of_length_eq_add_one hw
    have hw' : w'.length = n := by simpa using hw
    have hlt : wordVal w' < 2 ^ n := hw' ▸ wordVal_lt w'
    rw [bw, wordVal_cons, hw']
    cases b
    · simp [Nat.mod_eq_of_lt hlt, not_le.2 hlt]
      simpa [wordVal_cons] using ih w' hw'
    · have : 2 ^ n ≤ 2 ^ n + wordVal w' := Nat.le_add_right _ _
      simp [this]
      rw [Nat.mod_eq_of_lt hlt]
      exact ih w' hw'

theorem bw_succ_left (n y : ℕ) (hy : y < 2 ^ n) : bw (n + 1) y = false :: bw n y := by
  rw [bw, Nat.mod_eq_of_lt hy]; simp [not_le.2 hy]

theorem bw_succ_right (n y : ℕ) (hy : y < 2 ^ n) : bw (n + 1) (2 ^ n + y) = true :: bw n y := by
  rw [bw]
  have : 2 ^ n ≤ 2 ^ n + y := Nat.le_add_right _ _
  simp [this, Nat.add_mod_left, Nat.mod_eq_of_lt hy]

theorem wordVal_map_reverse (L : List ℕ) (hL : ∀ d ∈ L, d < 2) :
    wordVal ((L.reverse).map (fun b => decide (b = 1))) = Nat.ofDigits 2 L := by
  induction L with
  | nil => simp [wordVal]
  | cons d L ih =>
    have hd : d < 2 := hL d (by simp)
    have hL' : ∀ e ∈ L, e < 2 := fun e he => hL e (by simp [he])
    rw [List.reverse_cons, List.map_append, List.map_singleton, wordVal_append_singleton,
      ih hL', Nat.ofDigits_cons]
    have : (decide (d = 1)).toNat = d := by
      interval_cases d <;> simp
    rw [this]; ring

theorem wordVal_binWord (X : ℕ) : wordVal (binWord X) = X := by
  unfold binWord
  rw [wordVal_map_reverse _ (fun d hd => Nat.digits_lt_base (by norm_num) hd),
    Nat.ofDigits_digits]

theorem length_binWord (ℓ X : ℕ) (h1 : 2 ^ (ℓ - 1) ≤ X) (h2 : X < 2 ^ ℓ) :
    (binWord X).length = ℓ := by
  have hℓ : 1 ≤ ℓ := by
    by_contra h
    have : ℓ = 0 := by omega
    subst this
    simp at h2
    have : 1 ≤ X := by simpa using h1
    omega
  have hX : X ≠ 0 := by
    have : 0 < 2 ^ (ℓ - 1) := by positivity
    omega
  unfold binWord
  rw [List.length_map, List.length_reverse, Nat.digits_len 2 X (by norm_num) hX,
    Nat.log_eq_of_pow_le_of_lt_pow h1 (by rw [Nat.sub_add_cancel hℓ]; exact h2)]
  omega

theorem binWord_eq_bw (ℓ X : ℕ) (h1 : 2 ^ (ℓ - 1) ≤ X) (h2 : X < 2 ^ ℓ) :
    binWord X = bw ℓ X := by
  have := bw_eq_of_wordVal ℓ (binWord X) (length_binWord ℓ X h1 h2)
  rwa [wordVal_binWord] at this

end Words

section Fourier

variable {G : Type} [Group G] {ι : Type} [Fintype ι] [DecidableEq ι]
  (ρ : G →* Matrix.unitaryGroup ι ℂ) (u v : G)

theorem wordProd_cons (b : Bool) (w : List Bool) :
    wordProd u v (b :: w) = digit u v b * wordProd u v w := by
  simp [wordProd]

theorem fourier_sum (θ : ℝ) (n : ℕ) (x : ι → ℂ) :
    ∑ y ∈ Finset.range (2 ^ n), phase (θ * y) • act ρ (wordProd u v (bw n y)) x =
      (2 ^ n : ℂ) • (fprod ρ u v θ n).mulVec x := by
  induction n with
  | zero => simp [bw, wordProd, fprod, phase_zero, act_one]
  | succ n ih =>
    rw [pow_succ, mul_two, Finset.sum_range_add]
    have h1 : ∑ y ∈ Finset.range (2 ^ n), phase (θ * y) • act ρ (wordProd u v (bw (n + 1) y)) x =
        act ρ u (∑ y ∈ Finset.range (2 ^ n), phase (θ * y) • act ρ (wordProd u v (bw n y)) x) := by
      rw [map_sum]
      refine Finset.sum_congr rfl fun y hy => ?_
      rw [bw_succ_left n y (Finset.mem_range.1 hy), wordProd_cons, act_mul, map_smul]
      rfl
    have h2 : ∑ y ∈ Finset.range (2 ^ n),
        phase (θ * ((2 ^ n + y : ℕ) : ℝ)) • act ρ (wordProd u v (bw (n + 1) (2 ^ n + y))) x =
        phase (2 ^ n * θ) • act ρ v
          (∑ y ∈ Finset.range (2 ^ n), phase (θ * y) • act ρ (wordProd u v (bw n y)) x) := by
      rw [map_sum, Finset.smul_sum]
      refine Finset.sum_congr rfl fun y hy => ?_
      rw [bw_succ_right n y (Finset.mem_range.1 hy), wordProd_cons, act_mul, map_smul,
        smul_comm (phase (2 ^ n * θ)), smul_smul, ← phase_add]
      congr 2
      push_cast; ring
    rw [h1, h2, ih, map_smul, map_smul, fprod_succ, ← Matrix.mulVec_mulVec, avg_mulVec,
      ← act_apply, ← act_apply]
    simp only [smul_add, smul_smul]
    congr 1 <;> (congr 1; ring)

theorem phase_natCast_mul (θ : ℝ) (k : ℕ) : phase (k * θ) = phase θ ^ k := by
  unfold phase
  rw [← Complex.exp_nat_mul]
  congr 1; push_cast; ring

theorem phase_eq_one_iff (θ : ℝ) : phase θ = 1 ↔ ∃ m : ℤ, θ = m := by
  unfold phase
  rw [Complex.exp_eq_one_iff]
  constructor
  · rintro ⟨m, hm⟩
    refine ⟨m, ?_⟩
    have h2 : (θ : ℂ) = m := by
      have hpi : (2 * Real.pi * Complex.I : ℂ) ≠ 0 := by
        simp [Real.pi_ne_zero, Complex.I_ne_zero]
      apply mul_left_cancel₀ hpi
      linear_combination hm
    exact_mod_cast h2
  · rintro ⟨m, rfl⟩
    refine ⟨m, ?_⟩
    push_cast; ring

theorem sum_phase (q : ℕ) (hq : 0 < q) (j : ℤ) :
    ∑ k ∈ Finset.range q, phase ((k : ℝ) * ((j : ℝ) / q)) = if (q : ℤ) ∣ j then (q : ℂ) else 0 := by
  have hz : ∀ k : ℕ, phase ((k : ℝ) * ((j : ℝ) / q)) = phase ((j : ℝ) / q) ^ k :=
    fun k => phase_natCast_mul _ k
  simp_rw [hz]
  by_cases hd : (q : ℤ) ∣ j
  · obtain ⟨m, hm⟩ := hd
    have : phase ((j : ℝ) / q) = 1 := by
      rw [phase_eq_one_iff]
      refine ⟨m, ?_⟩
      have hq' : (q : ℝ) ≠ 0 := by positivity
      rw [hm]; push_cast
      field_simp
    rw [if_pos ⟨m, hm⟩, this]
    simp
  · have h1 : phase ((j : ℝ) / q) ≠ 1 := by
      intro h
      obtain ⟨m, hm⟩ := (phase_eq_one_iff _).1 h
      apply hd
      refine ⟨m, ?_⟩
      have hq' : (q : ℝ) ≠ 0 := by positivity
      have : (j : ℝ) = q * m := by field_simp at hm; linarith
      exact_mod_cast this
    have h2 : phase ((j : ℝ) / q) ^ q = 1 := by
      rw [← phase_natCast_mul, phase_eq_one_iff]
      refine ⟨j, ?_⟩
      have hq' : (q : ℝ) ≠ 0 := by positivity
      field_simp
    rw [if_neg hd, geom_sum_eq h1, h2]
    simp

theorem vn_sum_le {κ : Type} (t : Finset κ) (f : κ → ι → ℂ) :
    vn (∑ k ∈ t, f k) ≤ ∑ k ∈ t, vn (f k) := by
  induction t using Finset.cons_induction with
  | empty => simp [vn]
  | cons a t ha ih =>
    rw [Finset.sum_cons, Finset.sum_cons]
    exact (vn_add_le _ _).trans (by linarith)

theorem prog_sum_eq (q : ℕ) (hq : 0 < q) (a : ℤ) (n : ℕ) (x : ι → ℂ) :
    ∑ y ∈ Finset.range (2 ^ n), (if (y : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) •
        act ρ (wordProd u v (bw n y)) x =
      ((1 : ℂ) / q) • ∑ k ∈ Finset.range q, phase (-((k : ℝ) * a / q)) •
        ((2 ^ n : ℂ) • (fprod ρ u v ((k : ℝ) / q) n).mulVec x) := by
  have hind : ∀ y : ℕ, (if (y : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) =
      (1 / q : ℂ) * ∑ k ∈ Finset.range q, phase (-((k : ℝ) * a / q)) * phase (((k : ℝ) / q) * y) := by
    intro y
    have h := sum_phase q hq ((y : ℤ) - a)
    have h2 : ∀ k : ℕ, phase ((k : ℝ) * (((y - a : ℤ) : ℝ) / q)) =
        phase (-((k : ℝ) * a / q)) * phase (((k : ℝ) / q) * y) := by
      intro k
      rw [← phase_add]; congr 1; push_cast; ring
    simp_rw [h2] at h
    rw [h]
    have hq' : (q : ℂ) ≠ 0 := by exact_mod_cast hq.ne'
    have hdvd : (q : ℤ) ∣ (y : ℤ) - a ↔ (y : ℤ) ≡ a [ZMOD q] := by
      rw [Int.modEq_iff_dvd, ← dvd_neg, neg_sub]
    by_cases hc : (y : ℤ) ≡ a [ZMOD q]
    · rw [if_pos hc, if_pos (hdvd.2 hc)]; field_simp
    · rw [if_neg hc, if_neg (fun h => hc (hdvd.1 h))]; simp
  simp_rw [hind, mul_smul]
  rw [← Finset.smul_sum]
  congr 1
  simp_rw [Finset.sum_smul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [← fourier_sum ρ u v ((k : ℝ) / q) n x, Finset.smul_sum]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [smul_comm, smul_smul, mul_comm]

theorem prog_sum_norm (q : ℕ) (hq : 0 < q) (a : ℤ) (n : ℕ) (x : ι → ℂ) (D : ℝ)
    (hD : ∀ θ : ℝ, vn ((fprod ρ u v θ n).mulVec x) ≤ D) :
    vn (∑ y ∈ Finset.range (2 ^ n), (if (y : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) •
        act ρ (wordProd u v (bw n y)) x) ≤ 2 ^ n * D := by
  rw [prog_sum_eq ρ u v q hq a n x, vn_smul]
  have hD0 : 0 ≤ D := (vn_nonneg _).trans (hD 0)
  have h1 : ∀ k ∈ Finset.range q, vn (phase (-((k : ℝ) * a / q)) •
      ((2 ^ n : ℂ) • (fprod ρ u v ((k : ℝ) / q) n).mulVec x)) ≤ 2 ^ n * D := by
    intro k _
    rw [vn_smul, vn_smul, norm_phase, one_mul]
    have : ‖(2 ^ n : ℂ)‖ = 2 ^ n := by simp
    rw [this]
    exact mul_le_mul_of_nonneg_left (hD _) (by positivity)
  have h2 := (vn_sum_le (Finset.range q) _).trans (Finset.sum_le_sum h1)
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have : ‖((1 : ℂ) / q)‖ = 1 / q := by simp [abs_of_pos hq']
  rw [this]
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at h2
  calc 1 / (q : ℝ) * _ ≤ 1 / (q : ℝ) * (q * (2 ^ n * D)) :=
        mul_le_mul_of_nonneg_left h2 (by positivity)
    _ = 2 ^ n * D := by field_simp

/-- The progression sum over `y ∈ [lo, hi)` of the padded word products. -/
noncomputable def pT (q n : ℕ) (a : ℤ) (lo hi : ℕ) (x : ι → ℂ) : ι → ℂ :=
  ∑ y ∈ Finset.Ico lo hi, (if (y : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) •
    act ρ (wordProd u v (bw n y)) x

theorem vn_act (g : G) (x : ι → ℂ) : vn (act ρ g x) = vn x := by
  rw [act_apply, vn_unitary]

theorem vn_pT_le (q n : ℕ) (a : ℤ) (lo hi : ℕ) (hlh : lo ≤ hi) (x : ι → ℂ) :
    vn (pT ρ u v q n a lo hi x) ≤ ((hi : ℝ) - lo) * vn x := by
  unfold pT
  refine (vn_sum_le _ _).trans ?_
  have : ∀ y ∈ Finset.Ico lo hi, vn ((if (y : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) •
      act ρ (wordProd u v (bw n y)) x) ≤ vn x := by
    intro y _
    rw [vn_smul, vn_act]
    split_ifs <;> simp [vn_nonneg]
  refine (Finset.sum_le_sum this).trans ?_
  rw [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul]
  rw [Nat.cast_sub hlh]

theorem pT_shiftL (q m : ℕ) (a : ℤ) (lo hi : ℕ) (hhi : hi ≤ 2 ^ m) (x : ι → ℂ) :
    pT ρ u v q (m + 1) a lo hi x = act ρ u (pT ρ u v q m a lo hi x) := by
  unfold pT
  rw [map_sum]
  refine Finset.sum_congr rfl fun y hy => ?_
  have hy' : y < 2 ^ m := lt_of_lt_of_le (Finset.mem_Ico.1 hy).2 hhi
  rw [bw_succ_left m y hy', wordProd_cons, act_mul, map_smul]
  rfl

theorem pT_shiftR (q m : ℕ) (a : ℤ) (lo hi : ℕ) (hlo : 2 ^ m ≤ lo) (hlh : lo ≤ hi)
    (hhi : hi ≤ 2 ^ (m + 1)) (x : ι → ℂ) :
    pT ρ u v q (m + 1) a lo hi x =
      act ρ v (pT ρ u v q m (a - 2 ^ m) (lo - 2 ^ m) (hi - 2 ^ m) x) := by
  unfold pT
  rw [map_sum]
  have key := Finset.sum_Ico_add' (fun y : ℕ => (if (y : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) •
      act ρ (wordProd u v (bw (m + 1) y)) x) (lo - 2 ^ m) (hi - 2 ^ m) (2 ^ m)
  rw [Nat.sub_add_cancel hlo, Nat.sub_add_cancel (hlo.trans hlh)] at key
  rw [← key]
  refine Finset.sum_congr rfl fun y hy => ?_
  have hy' : y < 2 ^ m := by
    have := (Finset.mem_Ico.1 hy).2
    rw [pow_succ] at hhi
    omega
  rw [add_comm y, bw_succ_right m y hy', wordProd_cons, act_mul, map_smul]
  have hiff : ((2 ^ m + y : ℕ) : ℤ) ≡ a [ZMOD q] ↔ (y : ℤ) ≡ a - 2 ^ m [ZMOD q] := by
    rw [Int.modEq_iff_dvd, Int.modEq_iff_dvd]
    have : a - ((2 ^ m + y : ℕ) : ℤ) = (a - 2 ^ m) - y := by push_cast; ring
    rw [this]
  by_cases hc : (y : ℤ) ≡ a - 2 ^ m [ZMOD q]
  · rw [if_pos (hiff.2 hc), if_pos hc]; rfl
  · rw [if_neg (fun h => hc (hiff.1 h)), if_neg hc]; simp

theorem pT_split (q n : ℕ) (a : ℤ) (lo mid hi : ℕ) (h1 : lo ≤ mid) (h2 : mid ≤ hi)
    (x : ι → ℂ) :
    pT ρ u v q n a lo hi x = pT ρ u v q n a lo mid x + pT ρ u v q n a mid hi x := by
  unfold pT
  rw [Finset.sum_Ico_consecutive _ h1 h2]

theorem pT_triv (q n n0 : ℕ) (a : ℤ) (lo hi : ℕ) (hn : n ≤ n0) (hhi : hi ≤ 2 ^ n)
    (hlh : lo ≤ hi) (x : ι → ℂ) : vn (pT ρ u v q n a lo hi x) ≤ 2 ^ n0 * vn x := by
  refine (vn_pT_le ρ u v q n a lo hi hlh x).trans ?_
  apply mul_le_mul_of_nonneg_right _ (vn_nonneg x)
  have h1 : (hi : ℝ) ≤ 2 ^ n := by exact_mod_cast hhi
  have h2 : (2 : ℝ) ^ n ≤ 2 ^ n0 := pow_le_pow_right₀ (by norm_num) hn
  have : (0 : ℝ) ≤ lo := Nat.cast_nonneg _
  linarith

section Intervals

variable (q : ℕ) (x : ι → ℂ) (ε : ℝ) (hε : 0 ≤ ε) (n0 : ℕ)
  (hblk : ∀ n, n0 ≤ n → ∀ a : ℤ, vn (pT ρ u v q n a 0 (2 ^ n) x) ≤ ε * 2 ^ n)

include hε hblk

theorem pT_prefix (n : ℕ) : ∀ (a : ℤ) (hi : ℕ), hi ≤ 2 ^ n →
    vn (pT ρ u v q n a 0 hi x) ≤ ε * hi + 2 ^ n0 * vn x := by
  induction n with
  | zero =>
    intro a hi hhi
    have := pT_triv ρ u v q 0 n0 a 0 hi (Nat.zero_le _) hhi (Nat.zero_le _) x
    have : (0 : ℝ) ≤ ε * hi := mul_nonneg hε (Nat.cast_nonneg _)
    linarith
  | succ m ih =>
    intro a hi hhi
    by_cases hm : m + 1 ≤ n0
    · have := pT_triv ρ u v q (m + 1) n0 a 0 hi hm hhi (Nat.zero_le _) x
      have : (0 : ℝ) ≤ ε * hi := mul_nonneg hε (Nat.cast_nonneg _)
      linarith
    · have hm' : n0 ≤ m := by omega
      by_cases hh : hi ≤ 2 ^ m
      · rw [pT_shiftL ρ u v q m a 0 hi hh, vn_act]
        exact ih a hi hh
      · push Not at hh
        rw [pT_split ρ u v q (m + 1) a 0 (2 ^ m) hi (Nat.zero_le _) hh.le,
          pT_shiftL ρ u v q m a 0 (2 ^ m) le_rfl,
          pT_shiftR ρ u v q m a (2 ^ m) hi le_rfl hh.le hhi]
        refine (vn_add_le _ _).trans ?_
        rw [vn_act, vn_act, Nat.sub_self]
        have h1 := hblk m hm' a
        have h2 := ih (a - 2 ^ m) (hi - 2 ^ m) (by rw [pow_succ] at hhi; omega)
        rw [Nat.cast_sub hh.le] at h2
        push_cast at h2
        push_cast
        linarith

theorem pT_suffix (n : ℕ) : ∀ (a : ℤ) (lo : ℕ), lo ≤ 2 ^ n →
    vn (pT ρ u v q n a lo (2 ^ n) x) ≤ ε * (2 ^ n - lo : ℝ) + 2 ^ n0 * vn x := by
  induction n with
  | zero =>
    intro a lo hlo
    have := pT_triv ρ u v q 0 n0 a lo 1 (Nat.zero_le _) (by simp) (by simpa using hlo) x
    have : (0 : ℝ) ≤ ε * (2 ^ 0 - lo : ℝ) := by
      apply mul_nonneg hε
      have : lo ≤ 1 := by simpa using hlo
      have : (lo : ℝ) ≤ 1 := by exact_mod_cast this
      simp; linarith
    simp at *
    linarith
  | succ m ih =>
    intro a lo hlo
    by_cases hm : m + 1 ≤ n0
    · have := pT_triv ρ u v q (m + 1) n0 a lo (2 ^ (m + 1)) hm le_rfl hlo x
      have : (0 : ℝ) ≤ ε * (2 ^ (m + 1) - lo : ℝ) := by
        apply mul_nonneg hε
        have : (lo : ℝ) ≤ 2 ^ (m + 1) := by exact_mod_cast hlo
        linarith
      linarith
    · have hm' : n0 ≤ m := by omega
      by_cases hh : 2 ^ m ≤ lo
      · rw [pT_shiftR ρ u v q m a lo (2 ^ (m + 1)) hh hlo le_rfl, vn_act]
        have h2 := ih (a - 2 ^ m) (lo - 2 ^ m) (by rw [pow_succ] at hlo; omega)
        have e : 2 ^ (m + 1) - 2 ^ m = 2 ^ m := by rw [pow_succ]; omega
        rw [e]
        refine h2.trans ?_
        rw [Nat.cast_sub hh]
        push_cast
        have : (2 : ℝ) ^ (m + 1) = 2 * 2 ^ m := by ring
        rw [this]
        apply le_of_eq
        ring_nf
      · push Not at hh
        rw [pT_split ρ u v q (m + 1) a lo (2 ^ m) (2 ^ (m + 1)) hh.le
          (by rw [pow_succ]; omega),
          pT_shiftL ρ u v q m a lo (2 ^ m) le_rfl,
          pT_shiftR ρ u v q m a (2 ^ m) (2 ^ (m + 1)) le_rfl (by rw [pow_succ]; omega) le_rfl]
        refine (vn_add_le _ _).trans ?_
        rw [vn_act, vn_act]
        have h1 := ih a lo hh.le
        have e : 2 ^ (m + 1) - 2 ^ m = 2 ^ m := by rw [pow_succ]; omega
        rw [e, Nat.sub_self]
        have h2 := hblk m hm' (a - 2 ^ m)
        have h3 : (2 : ℝ) ^ (m + 1) = 2 * 2 ^ m := by ring
        rw [h3]
        push_cast
        linarith

theorem pT_interval (n : ℕ) : ∀ (a : ℤ) (lo hi : ℕ), lo ≤ hi → hi ≤ 2 ^ n →
    vn (pT ρ u v q n a lo hi x) ≤ ε * ((hi : ℝ) - lo) + 2 ^ (n0 + 1) * vn x := by
  have hx0 := vn_nonneg x
  have hpow : (2 : ℝ) ^ n0 * vn x ≤ 2 ^ (n0 + 1) * vn x := by
    apply mul_le_mul_of_nonneg_right _ hx0
    exact pow_le_pow_right₀ (by norm_num) (Nat.le_succ _)
  induction n with
  | zero =>
    intro a lo hi hlh hhi
    have := pT_triv ρ u v q 0 n0 a lo hi (Nat.zero_le _) hhi hlh x
    have : (0 : ℝ) ≤ ε * ((hi : ℝ) - lo) :=
      mul_nonneg hε (by have : (lo : ℝ) ≤ hi := by exact_mod_cast hlh
                        linarith)
    linarith
  | succ m ih =>
    intro a lo hi hlh hhi
    by_cases hm : m + 1 ≤ n0
    · have := pT_triv ρ u v q (m + 1) n0 a lo hi hm hhi hlh x
      have : (0 : ℝ) ≤ ε * ((hi : ℝ) - lo) :=
        mul_nonneg hε (by have : (lo : ℝ) ≤ hi := by exact_mod_cast hlh
                          linarith)
      linarith
    · have hm' : n0 ≤ m := by omega
      have hm2 : 2 ^ (m + 1) = 2 ^ m + 2 ^ m := by rw [pow_succ]; omega
      by_cases hh : hi ≤ 2 ^ m
      · rw [pT_shiftL ρ u v q m a lo hi hh, vn_act]
        exact ih a lo hi hlh hh
      · push Not at hh
        by_cases hl : 2 ^ m ≤ lo
        · rw [pT_shiftR ρ u v q m a lo hi hl hlh hhi, vn_act]
          refine (ih _ _ _ (by omega) (by omega)).trans ?_
          rw [Nat.cast_sub hl, Nat.cast_sub (hl.trans hlh)]
          apply le_of_eq; push_cast; ring
        · push Not at hl
          rw [pT_split ρ u v q (m + 1) a lo (2 ^ m) hi hl.le hh.le,
            pT_shiftL ρ u v q m a lo (2 ^ m) le_rfl,
            pT_shiftR ρ u v q m a (2 ^ m) hi le_rfl hh.le hhi]
          refine (vn_add_le _ _).trans ?_
          rw [vn_act, vn_act, Nat.sub_self]
          have h1 := pT_suffix ρ u v q x ε hε n0 hblk m a lo hl.le
          have h2 := pT_prefix ρ u v q x ε hε n0 hblk m (a - 2 ^ m) (hi - 2 ^ m)
            (by omega)
          rw [Nat.cast_sub hh.le] at h2
          push_cast at h2
          push_cast
          have h3 : (2 : ℝ) ^ (n0 + 1) = 2 * 2 ^ n0 := by ring
          rw [h3]
          nlinarith

end Intervals

theorem fprod_mem {G : Type} [Group G] {ι : Type} [Fintype ι] [DecidableEq ι]
    (ρ : G →* Matrix.unitaryGroup ι ℂ) (u v : G) (W : Submodule ℂ (ι → ℂ))
    (hu : ∀ y ∈ W, act ρ u y ∈ W) (hv : ∀ y ∈ W, act ρ v y ∈ W) (θ : ℝ) (n : ℕ) :
    ∀ x ∈ W, (fprod ρ u v θ n).mulVec x ∈ W := by
  induction n with
  | zero => intro x hx; simpa [fprod] using hx
  | succ n ih =>
    intro x hx
    rw [fprod_succ, ← Matrix.mulVec_mulVec, avg_mulVec, ← act_apply, ← act_apply]
    exact W.smul_mem _ (W.add_mem (hu _ (ih x hx)) (W.smul_mem _ (hv _ (ih x hx))))

theorem vn_apply_le (x : ι → ℂ) (i : ι) : ‖x i‖ ≤ vn x := by
  have h1 : ‖x i‖ ^ 2 ≤ ∑ j, ‖x j‖ ^ 2 :=
    Finset.single_le_sum (f := fun j => ‖x j‖ ^ 2) (fun j _ => sq_nonneg _) (Finset.mem_univ i)
  have := vn_sq x
  nlinarith [vn_nonneg x, norm_nonneg (x i)]

theorem vn_single [DecidableEq ι] (i : ι) (c : ℂ) : vn (Pi.single i c : ι → ℂ) = ‖c‖ := by
  have h : ∀ j, ‖(Pi.single i c : ι → ℂ) j‖ ^ 2 = if j = i then ‖c‖ ^ 2 else 0 := by
    intro j; by_cases hj : j = i
    · subst hj; simp
    · simp [hj, Pi.single_apply]
  unfold vn
  simp only [h, Finset.sum_ite_eq', Finset.mem_univ, if_true]
  exact Real.sqrt_sq (norm_nonneg _)

theorem vn_le_sum [DecidableEq ι] (x : ι → ℂ) : vn x ≤ ∑ i, ‖x i‖ := by
  conv_lhs => rw [← Finset.univ_sum_single x]
  refine (vn_sum_le _ _).trans (le_of_eq ?_)
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [vn_single]

end Fourier

end Rep

section Regular

variable {G : Type} [Group G] [Fintype G] [DecidableEq G]

/-- The matrix of right translation by `a` on functions `G → ℂ`. -/
def regMat (a : G) : Matrix G G ℂ := Matrix.of fun h k => if k = h * a then 1 else 0

theorem regMat_mulVec (a : G) (φ : G → ℂ) (h : G) : (regMat a).mulVec φ h = φ (h * a) := by
  simp [Matrix.mulVec, dotProduct, regMat]

theorem regMat_mul (a b : G) : regMat (a * b) = regMat a * regMat b := by
  ext h k
  simp only [regMat, Matrix.mul_apply, Matrix.of_apply]
  rw [Finset.sum_eq_single (h * a)]
  · simp [mul_assoc]
  · intro j _ hj; simp [hj]
  · simp

theorem regMat_one : regMat (1 : G) = 1 := by
  ext h k
  simp [regMat, Matrix.one_apply, eq_comm]

theorem regMat_unitary (a : G) : regMat a ∈ Matrix.unitaryGroup G ℂ := by
  rw [Matrix.mem_unitaryGroup_iff']
  ext i j
  simp only [Matrix.mul_apply, Matrix.star_apply, regMat, Matrix.of_apply, Matrix.one_apply]
  rw [Finset.sum_eq_single (i * a⁻¹)]
  · have : i * a⁻¹ * a = i := by group
    by_cases h : i = j <;> simp [this, h, eq_comm]
  · intro k _ hk
    have : i ≠ k * a := fun h => hk (by rw [h]; group)
    simp [this]
  · simp

/-- The right regular representation on `G → ℂ`. -/
def regρ : G →* Matrix.unitaryGroup G ℂ where
  toFun a := ⟨regMat a, regMat_unitary a⟩
  map_one' := Subtype.ext regMat_one
  map_mul' a b := Subtype.ext (regMat_mul a b)

theorem act_regρ (g : G) (φ : G → ℂ) (h : G) : act regρ g φ h = φ (h * g) := by
  rw [act_apply]
  exact regMat_mulVec g φ h

open Classical in
/-- The elements of a subgroup, as a finset. -/
noncomputable def Nset (N : Subgroup G) : Finset G := Finset.univ.filter (· ∈ N)

theorem mem_Nset (N : Subgroup G) (g : G) : g ∈ Nset N ↔ g ∈ N := by
  unfold Nset; simp

theorem card_Nset (N : Subgroup G) : (Nset N).card = Nat.card N := by
  classical
  unfold Nset
  rw [Nat.card_eq_fintype_card, Fintype.card_subtype]

theorem sum_Nset_mul_left (N : Subgroup G) {M : Type} [AddCommMonoid M] (m : G) (hm : m ∈ N)
    (f : G → M) : ∑ n ∈ Nset N, f (m * n) = ∑ n ∈ Nset N, f n := by
  refine Finset.sum_nbij (fun n => m * n) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro n hn; rw [mem_Nset] at *; exact N.mul_mem hm hn
  · intro a _ b _ h; exact mul_left_cancel h
  · intro b hb
    refine ⟨m⁻¹ * b, ?_, by group⟩
    rw [Finset.mem_coe, mem_Nset] at hb ⊢; exact N.mul_mem (N.inv_mem hm) hb

theorem sum_Nset_conj (N : Subgroup G) [N.Normal] {M : Type} [AddCommMonoid M] (a : G)
    (f : G → M) : ∑ n ∈ Nset N, f (a * n * a⁻¹) = ∑ n ∈ Nset N, f n := by
  refine Finset.sum_nbij (fun n => a * n * a⁻¹) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro n hn; rw [mem_Nset] at *; exact Subgroup.Normal.conj_mem inferInstance n hn a
  · intro x _ y _ h; simpa using h
  · intro b hb
    refine ⟨a⁻¹ * b * a, ?_, by group⟩
    rw [Finset.mem_coe, mem_Nset] at hb ⊢
    simpa using Subgroup.Normal.conj_mem inferInstance b hb a⁻¹

/-- Functions whose sum over every left coset of `N` vanishes. -/
def Wsp (N : Subgroup G) : Submodule ℂ (G → ℂ) where
  carrier := {φ | ∀ h : G, ∑ n ∈ Nset N, φ (h * n) = 0}
  add_mem' := by
    intro a b ha hb h
    simp [Finset.sum_add_distrib, ha h, hb h]
  zero_mem' := by intro h; simp
  smul_mem' := by
    intro c a ha h
    simp [← Finset.mul_sum, ha h]

theorem Wsp_invariant (N : Subgroup G) [N.Normal] (g : G) :
    ∀ φ ∈ Wsp N, act regρ g φ ∈ Wsp N := by
  intro φ hφ h
  have := hφ (h * g)
  rw [← this, ← sum_Nset_conj N g⁻¹ (fun n => φ (h * g * n))]
  refine Finset.sum_congr rfl fun n _ => ?_
  rw [act_regρ]
  congr 1; group

theorem Wsp_fixed (N : Subgroup G) (φ : G → ℂ) (hφ : φ ∈ Wsp N)
    (hfix : ∀ n ∈ N, act regρ n φ = φ) : φ = 0 := by
  funext h
  have h1 := hφ h
  have h2 : ∀ n ∈ Nset N, φ (h * n) = φ h := by
    intro n hn
    have := congrFun (hfix n ((mem_Nset N n).1 hn)) h
    rw [act_regρ] at this
    exact this
  rw [Finset.sum_congr rfl h2, Finset.sum_const, card_Nset, nsmul_eq_mul] at h1
  have : (Nat.card N : ℂ) ≠ 0 := by
    exact_mod_cast Nat.card_pos.ne'
  simpa [this] using h1

open Classical in
/-- The point mass at `g`. -/
noncomputable def delta (g : G) : G → ℂ := fun h => if h = g then 1 else 0

open Classical in
/-- The uniform function on the coset `g N`, of total mass one. -/
noncomputable def psi (N : Subgroup G) (g : G) : G → ℂ :=
  fun h => (Nat.card N : ℂ)⁻¹ * (if g⁻¹ * h ∈ N then 1 else 0)

/-- The part of `δ_g` with zero coset sums. -/
noncomputable def xi (N : Subgroup G) (g : G) : G → ℂ := delta g - psi N g

theorem xi_mem (N : Subgroup G) (g : G) : xi N g ∈ Wsp N := by
  classical
  intro h
  have hN : (Nat.card N : ℂ) ≠ 0 := by exact_mod_cast Nat.card_pos.ne'
  simp only [xi, Pi.sub_apply, Finset.sum_sub_distrib]
  have h1 : ∑ n ∈ Nset N, psi N g (h * n) = if g⁻¹ * h ∈ N then 1 else 0 := by
    have : ∀ n ∈ Nset N, psi N g (h * n) = (Nat.card N : ℂ)⁻¹ * (if g⁻¹ * h ∈ N then 1 else 0) := by
      intro n hn
      have hn' := (mem_Nset N n).1 hn
      have : g⁻¹ * (h * n) ∈ N ↔ g⁻¹ * h ∈ N := by
        rw [← mul_assoc]
        exact ⟨fun hh => by simpa using N.mul_mem hh (N.inv_mem hn'), fun hh => N.mul_mem hh hn'⟩
      simp only [psi, this]
    rw [Finset.sum_congr rfl this, Finset.sum_const, card_Nset, nsmul_eq_mul]
    field_simp
  have h2 : ∑ n ∈ Nset N, delta g (h * n) = if g⁻¹ * h ∈ N then 1 else 0 := by
    by_cases hc : g⁻¹ * h ∈ N
    · rw [if_pos hc]
      have hmem : h⁻¹ * g ∈ Nset N := by
        rw [mem_Nset]; simpa using N.inv_mem hc
      rw [Finset.sum_eq_single (h⁻¹ * g)]
      · simp [delta]
      · intro n _ hn
        simp only [delta]
        rw [if_neg]
        intro h'; apply hn; rw [← h']; group
      · intro hh; exact absurd hmem hh
    · rw [if_neg hc]
      refine Finset.sum_eq_zero fun n hn => ?_
      simp only [delta]
      rw [if_neg]
      intro h'
      apply hc
      have : g⁻¹ * h = n⁻¹ := by rw [← h']; group
      rw [this]; exact N.inv_mem ((mem_Nset N n).1 hn)
  rw [h1, h2]; simp

theorem reg_contraction [Fintype G] (u v : G) (hgen : Subgroup.closure {u, v} = ⊤) :
    ∃ C s : ℝ, 0 ≤ s ∧ s < 1 ∧ ∀ (n : ℕ) (θ : ℝ), ∀ x ∈ Wsp (kerN u v),
      vn ((fprod regρ u v θ n).mulVec x) ≤ C * s ^ n * vn x := by
  have hWu := Wsp_invariant (kerN u v) u
  have hWv := Wsp_invariant (kerN u v) v
  have hno : ¬ ∃ (θ : ℝ) (x : ℕ → G → ℂ), (∀ j, x j ∈ Wsp (kerN u v)) ∧ (∀ j, vn (x j) = 1) ∧
      ∀ j, (avg regρ u v (2 ^ j * θ)).mulVec (x j) = x (j + 1) := by
    rintro ⟨θ, x, hxW, h1, h2⟩
    obtain ⟨y, hy0, hyspan, hfix⟩ := exists_fixed_of_chain regρ u v hgen θ x h1 h2
    have hyW : y ∈ Wsp (kerN u v) :=
      (Submodule.span_le.2 (by rintro _ ⟨j, rfl⟩; exact hxW j)) hyspan
    exact hy0 (Wsp_fixed (kerN u v) y hyW hfix)
  obtain ⟨m, hm, s, hs, h⟩ := uniform_contraction regρ u v (Wsp (kerN u v)) hWu hno
  exact ⟨_, _, (exp_of_contraction regρ u v (Wsp (kerN u v))
    (fprod_mem regρ u v _ hWu hWv) m hm s hs h).choose_spec.choose_spec⟩

theorem norm_xi_apply (N : Subgroup G) (g h : G) : ‖xi N g h‖ ≤ 2 := by
  classical
  have hN : (1 : ℝ) ≤ Nat.card N := by exact_mod_cast Nat.card_pos
  have h1 : ‖delta g h‖ ≤ 1 := by unfold delta; split_ifs <;> simp
  have h2 : ‖psi N g h‖ ≤ 1 := by
    unfold psi
    rw [norm_mul, norm_inv]
    simp only [Complex.norm_natCast]
    have : ‖(if g⁻¹ * h ∈ N then (1 : ℂ) else 0)‖ ≤ 1 := by split_ifs <;> simp
    calc (Nat.card N : ℝ)⁻¹ * ‖(if g⁻¹ * h ∈ N then (1 : ℂ) else 0)‖ ≤ 1 * 1 :=
          mul_le_mul (inv_le_one_of_one_le₀ hN) this (norm_nonneg _) zero_le_one
      _ = 1 := one_mul 1
  simp only [xi, Pi.sub_apply]
  exact (norm_sub_le _ _).trans (by linarith)

theorem vn_xi_le (N : Subgroup G) (g : G) : vn (xi N g) ≤ 2 * Fintype.card G := by
  refine (vn_le_sum _).trans ?_
  calc ∑ i, ‖xi N g i‖ ≤ ∑ _i : G, (2 : ℝ) := Finset.sum_le_sum fun i _ => norm_xi_apply N g i
    _ = 2 * Fintype.card G := by simp [mul_comm]

theorem pT_apply_one (u v : G) (q n : ℕ) (a : ℤ) (lo hi : ℕ) (φ : G → ℂ) :
    pT regρ u v q n a lo hi φ 1 = ∑ X ∈ Finset.Ico lo hi,
      (if (X : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) * φ (wordProd u v (bw n X)) := by
  unfold pT
  rw [Finset.sum_apply]
  refine Finset.sum_congr rfl fun X _ => ?_
  rw [Pi.smul_apply, act_regρ, one_mul, smul_eq_mul]

theorem pT_add (u v : G) (q n : ℕ) (a : ℤ) (lo hi : ℕ) (φ ψ : G → ℂ) :
    pT regρ u v q n a lo hi (φ + ψ) = pT regρ u v q n a lo hi φ + pT regρ u v q n a lo hi ψ := by
  unfold pT
  simp [map_add, smul_add, Finset.sum_add_distrib]

open Classical in
theorem reg_estimate (u v : G) (hgen : Subgroup.closure {u, v} = ⊤) :
    ∃ C s : ℝ, 0 ≤ C ∧ 0 ≤ s ∧ s < 1 ∧ ∀ (q : ℕ), 0 < q → ∀ (a : ℤ) (ℓ lo hi n0 : ℕ),
      lo ≤ hi → hi ≤ 2 ^ ℓ → ∀ g : G,
      ‖(∑ X ∈ Finset.Ico lo hi, (if (X : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) *
          delta g (wordProd u v (bw ℓ X))) -
        (Nat.card (kerN u v) : ℂ)⁻¹ * ∑ X ∈ Finset.Ico lo hi,
          (if (X : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) *
            (if g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v then (1 : ℂ) else 0)‖ ≤
        2 * Fintype.card G * (C * s ^ n0 * ((hi : ℝ) - lo) + 2 ^ (n0 + 1)) := by
  classical
  obtain ⟨C₀, s, hs0, hs1, hC⟩ := reg_contraction u v hgen
  have hC0 : 0 ≤ max C₀ 0 := le_max_right _ _
  refine ⟨max C₀ 0, s, hC0, hs0, hs1, ?_⟩
  intro q hq a ℓ lo hi n0 hlh hhi g
  set ξ := xi (kerN u v) g with hξ
  have hV := vn_xi_le (kerN u v) g
  have hV0 := vn_nonneg ξ
  set ε : ℝ := max C₀ 0 * s ^ n0 * vn ξ with hε
  have hε0 : 0 ≤ ε := by positivity
  have hblk : ∀ n, n0 ≤ n → ∀ a' : ℤ, vn (pT regρ u v q n a' 0 (2 ^ n) ξ) ≤ ε * 2 ^ n := by
    intro n hn a'
    have h1 := prog_sum_norm regρ u v q hq a' n ξ (max C₀ 0 * s ^ n * vn ξ) (fun θ =>
      (hC n θ ξ (xi_mem _ g)).trans (mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right (le_max_left _ _) (pow_nonneg hs0 _)) hV0))
    unfold pT
    rw [← Finset.range_eq_Ico]
    refine h1.trans ?_
    have : s ^ n ≤ s ^ n0 := pow_le_pow_of_le_one hs0 hs1.le hn
    have h2 : max C₀ 0 * s ^ n * vn ξ ≤ ε := by
      rw [hε]
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left this hC0) hV0
    nlinarith [pow_pos (two_pos : (0 : ℝ) < 2) n]
  have hint := pT_interval regρ u v q ξ ε hε0 n0 hblk ℓ a lo hi hlh hhi
  have hdecomp : delta g = psi (kerN u v) g + ξ := by
    rw [hξ]; unfold xi; ring
  have e1 : pT regρ u v q ℓ a lo hi (delta g) 1 =
      (Nat.card (kerN u v) : ℂ)⁻¹ * ∑ X ∈ Finset.Ico lo hi,
          (if (X : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) *
            (if g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v then (1 : ℂ) else 0) +
      pT regρ u v q ℓ a lo hi ξ 1 := by
    rw [hdecomp, pT_add, Pi.add_apply, pT_apply_one, pT_apply_one, Finset.mul_sum]
    congr 1
    refine Finset.sum_congr rfl fun X _ => ?_
    unfold psi
    ring
  rw [pT_apply_one] at e1
  rw [e1, add_sub_cancel_left]
  calc ‖pT regρ u v q ℓ a lo hi ξ 1‖ ≤ vn (pT regρ u v q ℓ a lo hi ξ) := vn_apply_le _ _
    _ ≤ ε * ((hi : ℝ) - lo) + 2 ^ (n0 + 1) * vn ξ := hint
    _ = vn ξ * (max C₀ 0 * s ^ n0 * ((hi : ℝ) - lo) + 2 ^ (n0 + 1)) := by rw [hε]; ring
    _ ≤ 2 * Fintype.card G * (max C₀ 0 * s ^ n0 * ((hi : ℝ) - lo) + 2 ^ (n0 + 1)) := by
        apply mul_le_mul_of_nonneg_right hV
        have : (lo : ℝ) ≤ hi := by exact_mod_cast hlh
        have : 0 ≤ max C₀ 0 * s ^ n0 * ((hi : ℝ) - lo) := by
          apply mul_nonneg (by positivity); linarith
        positivity

end Regular

section Counting

open Classical in
theorem count_AP (m : ℕ) (hm : 0 < m) (c : ℤ) (lo hi : ℕ) (h : lo ≤ hi) :
    |(((Finset.Ico lo hi).filter (fun X : ℕ => (X : ℤ) ≡ c [ZMOD m])).card : ℝ) -
      ((hi : ℝ) - lo) / m| ≤ 1 := by
  have hbr : ((Finset.Ico lo hi).filter (fun X : ℕ => (X : ℤ) ≡ c [ZMOD m])).card =
      ((Finset.Ico (lo : ℤ) hi).filter (fun x : ℤ => x ≡ c [ZMOD m])).card := by
    rw [← Finset.card_map (Nat.castEmbedding : ℕ ↪ ℤ)]
    congr 1
    ext x
    simp only [Finset.mem_map, Finset.mem_filter, Finset.mem_Ico, Nat.castEmbedding_apply]
    constructor
    · rintro ⟨y, ⟨⟨h1, h2⟩, h3⟩, rfl⟩
      exact ⟨⟨Int.ofNat_le.2 h1, Int.ofNat_lt.2 h2⟩, h3⟩
    · rintro ⟨⟨h1, h2⟩, h3⟩
      lift x to ℕ using (by omega)
      exact ⟨x, ⟨⟨Int.ofNat_le.1 h1, Int.ofNat_lt.1 h2⟩, h3⟩, rfl⟩
  have hc := Int.Ico_filter_modEq_card (a := (lo : ℤ)) (b := (hi : ℤ)) (r := (m : ℤ))
    (by exact_mod_cast hm) c
  generalize hP : ⌈(((hi : ℤ) : ℚ) - c) / ((m : ℤ) : ℚ)⌉ = P at hc
  generalize hQ : ⌈(((lo : ℤ) : ℚ) - c) / ((m : ℤ) : ℚ)⌉ = Q at hc
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  have hP1 : ((hi : ℝ) - c) / m ≤ (P : ℝ) := by
    have := Int.le_ceil ((((hi : ℤ) : ℚ) - c) / ((m : ℤ) : ℚ))
    rw [hP] at this
    exact_mod_cast this
  have hP2 : (P : ℝ) < ((hi : ℝ) - c) / m + 1 := by
    have := Int.ceil_lt_add_one ((((hi : ℤ) : ℚ) - c) / ((m : ℤ) : ℚ))
    rw [hP] at this
    exact_mod_cast this
  have hQ1 : ((lo : ℝ) - c) / m ≤ (Q : ℝ) := by
    have := Int.le_ceil ((((lo : ℤ) : ℚ) - c) / ((m : ℤ) : ℚ))
    rw [hQ] at this
    exact_mod_cast this
  have hQ2 : (Q : ℝ) < ((lo : ℝ) - c) / m + 1 := by
    have := Int.ceil_lt_add_one ((((lo : ℤ) : ℚ) - c) / ((m : ℤ) : ℚ))
    rw [hQ] at this
    exact_mod_cast this
  have hAB : ((hi : ℝ) - c) / m - ((lo : ℝ) - c) / m = ((hi : ℝ) - lo) / m := by ring
  have hpos : 0 ≤ ((hi : ℝ) - lo) / m := by
    apply div_nonneg _ hm'.le
    have : (lo : ℝ) ≤ hi := by exact_mod_cast h
    linarith
  rw [hbr]
  have hcR : (((Finset.Ico (lo : ℤ) hi).filter (fun x : ℤ => x ≡ c [ZMOD m])).card : ℝ) =
      ((max (P - Q) 0 : ℤ) : ℝ) := by exact_mod_cast hc
  rw [hcR]
  rcases le_total 0 (P - Q) with hd | hd
  · rw [max_eq_left hd]
    push_cast
    rw [abs_le]
    constructor <;> nlinarith
  · rw [max_eq_right hd]
    have : ((P : ℝ) - Q) ≤ 0 := by exact_mod_cast hd
    push_cast
    rw [zero_sub, abs_neg, abs_of_nonneg hpos]
    nlinarith

theorem crt_int (m n : ℕ) (hmn : Nat.Coprime m n) (a b : ℤ) :
    ∃ c : ℤ, ∀ X : ℤ, (X ≡ a [ZMOD m] ∧ X ≡ b [ZMOD n]) ↔ X ≡ c [ZMOD (m * n : ℕ)] := by
  have hco : IsCoprime (m : ℤ) (n : ℤ) := Nat.isCoprime_iff_coprime.2 hmn
  obtain ⟨u, v, huv⟩ := hco
  refine ⟨a * v * n + b * u * m, fun X => ?_⟩
  have h1 : a * v * n + b * u * m ≡ a [ZMOD m] := by
    have : a * v * n + b * u * m - a = (m : ℤ) * (b * u - a * u) := by linear_combination a * huv
    rw [Int.modEq_comm, Int.modEq_iff_dvd]
    exact ⟨b * u - a * u, this⟩
  have h2 : a * v * n + b * u * m ≡ b [ZMOD n] := by
    rw [Int.modEq_comm, Int.modEq_iff_dvd]
    exact ⟨a * v - b * v, by linear_combination b * huv⟩
  constructor
  · rintro ⟨hX1, hX2⟩
    rw [Nat.cast_mul]
    rw [← Int.modEq_and_modEq_iff_modEq_mul (by simpa using hmn)]
    exact ⟨hX1.trans h1.symm, hX2.trans h2.symm⟩
  · intro hX
    rw [Nat.cast_mul, ← Int.modEq_and_modEq_iff_modEq_mul (by simpa using hmn)] at hX
    exact ⟨hX.1.trans h1, hX.2.trans h2⟩

theorem sample_as_AP (M : ℕ) (c : ℤ) (par : Option Bool) :
    ∃ (q : ℕ) (a : ℤ), q ∣ 2 * 3 ^ M ∧ 0 < q ∧
      ∀ X : ℕ, ((X : ℤ) ≡ c [ZMOD 3 ^ M] ∧ ∀ b, par = some b → X % 2 = b.toNat) ↔
        (X : ℤ) ≡ a [ZMOD q] := by
  cases par with
  | none =>
    refine ⟨3 ^ M, c, ⟨2, by ring⟩, by positivity, fun X => ?_⟩
    simp
  | some b0 =>
    refine ⟨2 * 3 ^ M, c + 3 ^ M * ((b0.toNat : ℤ) - c), dvd_rfl, by positivity, fun X => ?_⟩
    have hodd : Odd ((3 : ℤ) ^ M) := Odd.pow (by decide)
    have h3 : (X : ℤ) ≡ c + 3 ^ M * ((b0.toNat : ℤ) - c) [ZMOD 3 ^ M] ↔ (X : ℤ) ≡ c [ZMOD 3 ^ M] := by
      have : c + 3 ^ M * ((b0.toNat : ℤ) - c) ≡ c [ZMOD 3 ^ M] := by
        rw [Int.modEq_iff_dvd]
        exact ⟨-((b0.toNat : ℤ) - c), by ring⟩
      exact ⟨fun h => h.trans this, fun h => h.trans this.symm⟩
    have h2 : (X : ℤ) ≡ c + 3 ^ M * ((b0.toNat : ℤ) - c) [ZMOD 2] ↔ X % 2 = b0.toNat := by
      have e : c + 3 ^ M * ((b0.toNat : ℤ) - c) ≡ b0.toNat [ZMOD 2] := by
        rw [Int.modEq_comm, Int.modEq_iff_dvd]
        have : Even ((3 : ℤ) ^ M - 1) := hodd.sub_odd odd_one
        obtain ⟨k, hk⟩ := this
        exact ⟨k * ((b0.toNat : ℤ) - c), by linear_combination (b0.toNat - c : ℤ) * hk⟩
      have e2 : (X : ℤ) ≡ c + 3 ^ M * ((b0.toNat : ℤ) - c) [ZMOD 2] ↔ (X : ℤ) ≡ b0.toNat [ZMOD 2] :=
        ⟨fun h => h.trans e, fun h => h.trans e.symm⟩
      rw [e2]
      have h5 : (X : ℤ) ≡ b0.toNat [ZMOD 2] ↔ X ≡ b0.toNat [MOD 2] :=
        Int.natCast_modEq_iff (n := 2)
      rw [h5]
      have : b0.toNat % 2 = b0.toNat := by cases b0 <;> rfl
      unfold Nat.ModEq
      rw [this]
    have hcop : (2 : ℤ).natAbs.Coprime ((3 : ℤ) ^ M).natAbs := by
      simpa using Nat.Coprime.pow_right M (by norm_num : Nat.Coprime 2 3)
    have h4 := Int.modEq_and_modEq_iff_modEq_mul (a := (X : ℤ))
      (b := c + 3 ^ M * ((b0.toNat : ℤ) - c)) hcop
    rw [show (((2 * 3 ^ M : ℕ)) : ℤ) = 2 * 3 ^ M by push_cast; ring, ← h4, h2, h3]
    constructor
    · rintro ⟨hc, hb⟩
      exact ⟨hb b0 rfl, hc⟩
    · rintro ⟨hb, hc⟩
      refine ⟨hc, fun b hb' => ?_⟩
      cases hb'
      exact hb

end Counting

section Support

variable {G : Type} [Group G]

theorem cond_iff (u v : G) (ℓ X : ℕ) (hX : X < 2 ^ ℓ) (g : G) :
    g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v ↔
      (QuotientGroup.mk g : G ⧸ kerN u v) = uQ u v ^ ℓ * (tQ u v ^ X)⁻¹ := by
  rw [← QuotientGroup.eq]
  have := word_identity u v (bw ℓ X)
  rw [length_bw, wordVal_bw ℓ X hX] at this
  rw [this]

theorem r_factor [Finite G] (u v : G) :
    orderOf (tQ u v) = 3 ^ nu u v * rPrime u v ∧ Nat.Coprime (rPrime u v) 3 ∧
      Odd (rPrime u v) := by
  have hr : orderOf (tQ u v) ≠ 0 := (orderOf_pos _).ne'
  have hdvd : 3 ^ nu u v ∣ orderOf (tQ u v) := pow_padicValNat_dvd
  have hfac : orderOf (tQ u v) = 3 ^ nu u v * rPrime u v := by
    unfold rPrime
    rw [Nat.mul_div_cancel' hdvd]
  refine ⟨hfac, ?_, ?_⟩
  · haveI : Fact (Nat.Prime 3) := ⟨by norm_num⟩
    rw [Nat.coprime_comm, Nat.Prime.coprime_iff_not_dvd (by norm_num)]
    intro h3
    apply pow_succ_padicValNat_not_dvd (p := 3) hr
    rw [pow_succ]
    show 3 ^ nu u v * 3 ∣ _
    conv_rhs => rw [hfac]
    exact Nat.mul_dvd_mul_left _ h3
  · exact (orderOf_tQ_odd u v).of_dvd_nat ⟨3 ^ nu u v, by rw [hfac]; ring⟩

theorem cond_iff_mod [Finite G] (u v : G) (ℓ : ℕ) (c : ℤ) (g : G) :
    (g ∉ support u v ℓ c → ∀ X : ℕ, X < 2 ^ ℓ → (X : ℤ) ≡ c [ZMOD 3 ^ nu u v] →
      ¬ (g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v)) ∧
    (g ∈ support u v ℓ c → ∃ x₀ : ℕ, ∀ X : ℕ, X < 2 ^ ℓ → (X : ℤ) ≡ c [ZMOD 3 ^ nu u v] →
      (g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v ↔ X ≡ x₀ [MOD rPrime u v])) := by
  obtain ⟨hfac, hcop3, -⟩ := r_factor u v
  have key : ∀ x : ℕ, (QuotientGroup.mk g : G ⧸ kerN u v) = uQ u v ^ ℓ * (tQ u v ^ x)⁻¹ ↔
      tQ u v ^ x = (QuotientGroup.mk g : G ⧸ kerN u v)⁻¹ * uQ u v ^ ℓ := by
    intro x
    rw [eq_mul_inv_iff_mul_eq, eq_inv_mul_iff_mul_eq, eq_comm]
  refine ⟨fun hg X hX hc hcond => hg ⟨X, hc, ?_⟩, fun hg => ?_⟩
  · exact (cond_iff u v ℓ X hX g).1 hcond
  · obtain ⟨x₀, hx₀c, hx₀⟩ := hg
    refine ⟨x₀, fun X hX hc => ?_⟩
    have hz := (key x₀).1 hx₀
    rw [cond_iff u v ℓ X hX g, key, ← hz, pow_eq_pow_iff_modEq, hfac]
    have hcop : Nat.Coprime (3 ^ nu u v) (rPrime u v) := Nat.Coprime.pow_left _ hcop3.symm
    rw [← Nat.modEq_and_modEq_iff_modEq_mul hcop]
    have h3 : X ≡ x₀ [MOD 3 ^ nu u v] := by
      have h := hc.trans hx₀c.symm
      have h' : (X : ℤ) ≡ x₀ [ZMOD ((3 ^ nu u v : ℕ) : ℤ)] := by simpa using h
      exact Int.natCast_modEq_iff.1 h'
    exact ⟨fun h => h.2, fun h => ⟨h3, h⟩⟩

open Classical in
theorem sample_eq (lo hi M : ℕ) (c : ℤ) (par : Option Bool) (q : ℕ) (a : ℤ)
    (hiff : ∀ X : ℕ, ((X : ℤ) ≡ c [ZMOD 3 ^ M] ∧ ∀ b, par = some b → X % 2 = b.toNat) ↔
      (X : ℤ) ≡ a [ZMOD q]) :
    sample lo hi M c par = (Finset.Ico lo (hi + 1)).filter (fun X : ℕ => (X : ℤ) ≡ a [ZMOD q]) := by
  ext X
  simp only [sample, Finset.mem_filter, Finset.mem_Icc, Finset.mem_Ico]
  rw [← hiff X]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨⟨h1, by omega⟩, h3⟩
  · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨⟨h1, by omega⟩, h3⟩

theorem card_filter_eq_sum (T : Finset ℕ) (p P : ℕ → Prop) [DecidablePred p] [DecidablePred P] :
    (((T.filter p).filter P).card : ℂ) =
      ∑ X ∈ T, (if p X then (1 : ℂ) else 0) * (if P X then (1 : ℂ) else 0) := by
  rw [Finset.card_filter, Finset.sum_filter]
  push_cast
  refine Finset.sum_congr rfl fun X _ => ?_
  by_cases h1 : p X <;> by_cases h2 : P X <;> simp [h1, h2]

theorem card_range_AP (m r' : ℕ) (hm : 0 < m) (c : ℤ) :
    (((Finset.range (m * r')).filter (fun x : ℕ => (x : ℤ) ≡ c [ZMOD m])).card) = r' := by
  classical
  set v₀ : ℕ := (c % m).toNat with hv₀
  have hv₀' : (v₀ : ℤ) = c % m := Int.toNat_of_nonneg (Int.emod_nonneg _ (by exact_mod_cast hm.ne'))
  have hiff : ∀ x : ℕ, (x : ℤ) ≡ c [ZMOD m] ↔ x ≡ v₀ [MOD m] := by
    intro x
    rw [← Int.natCast_modEq_iff, hv₀']
    exact ⟨fun h => h.trans (Int.mod_modEq c m).symm, fun h => h.trans (Int.mod_modEq c m)⟩
  have h := Nat.count_modEq_card (m * r') hm v₀
  rw [Nat.count_eq_card_filter_range] at h
  rw [Finset.filter_congr (fun x _ => hiff x), h]
  simp [Nat.mul_div_cancel_left _ hm]

theorem support_ncard [Finite G] (u v : G) (ℓ : ℕ) (c : ℤ) :
    (support u v ℓ c).ncard = rPrime u v * Nat.card (kerN u v) := by
  classical
  obtain ⟨hfac, hcop3, hodd⟩ := r_factor u v
  have hm : 0 < 3 ^ nu u v := by positivity
  set Φ : ℕ → G ⧸ kerN u v := fun x => uQ u v ^ ℓ * (tQ u v ^ x)⁻¹ with hΦdef
  have hΦ : ∀ x y : ℕ, Φ x = Φ y ↔ x ≡ y [MOD orderOf (tQ u v)] := by
    intro x y
    simp only [hΦdef, mul_right_inj, inv_inj]
    exact pow_eq_pow_iff_modEq
  set F : Finset ℕ := (Finset.range (orderOf (tQ u v))).filter
    (fun x : ℕ => (x : ℤ) ≡ c [ZMOD 3 ^ nu u v]) with hF
  have hFcard : F.card = rPrime u v := by
    rw [hF, hfac]
    have := card_range_AP (3 ^ nu u v) (rPrime u v) hm c
    simpa using this
  have hT : {q : G ⧸ kerN u v | ∃ x : ℕ, (x : ℤ) ≡ c [ZMOD 3 ^ nu u v] ∧ q = Φ x} =
      ↑(F.image Φ) := by
    ext q
    simp only [Set.mem_setOf_eq, Finset.coe_image, Set.mem_image, Finset.mem_coe, hF,
      Finset.mem_filter, Finset.mem_range]
    constructor
    · rintro ⟨x, hx, rfl⟩
      refine ⟨x % orderOf (tQ u v), ⟨Nat.mod_lt _ (orderOf_pos _), ?_⟩, ?_⟩
      · have h1 : x % orderOf (tQ u v) ≡ x [MOD 3 ^ nu u v] := by
          have : 3 ^ nu u v ∣ orderOf (tQ u v) := ⟨rPrime u v, hfac⟩
          exact (Nat.mod_modEq x _).of_dvd this
        have h2 : ((x % orderOf (tQ u v) : ℕ) : ℤ) ≡ x [ZMOD 3 ^ nu u v] := by
          have := Int.natCast_modEq_iff.2 h1
          simpa using this
        exact h2.trans hx
      · rw [hΦ]; exact Nat.mod_modEq _ _
    · rintro ⟨x, ⟨-, hx⟩, rfl⟩
      exact ⟨x, hx, rfl⟩
  have hsupp : support u v ℓ c = QuotientGroup.mk ⁻¹'
      {q : G ⧸ kerN u v | ∃ x : ℕ, (x : ℤ) ≡ c [ZMOD 3 ^ nu u v] ∧ q = Φ x} := by
    ext g
    simp only [support, Set.mem_setOf_eq, Set.mem_preimage, hΦdef]
  rw [← Nat.card_coe_set_eq, hsupp, QuotientGroup.card_preimage_mk, hT,
    Nat.card_coe_set_eq, Set.ncard_coe_finset, Finset.card_image_of_injOn, hFcard, mul_comm]
  intro x hx y hy hxy
  rw [Finset.mem_coe, hF, Finset.mem_filter, Finset.mem_range] at hx hy
  exact Nat.ModEq.eq_of_lt_of_lt ((hΦ x y).1 hxy) hx.1 hy.1

end Support

section Algebra

theorem alg_mem (R Qg N₁ Nn r' L q B : ℝ) (hNn : 1 ≤ Nn) (hr' : 1 ≤ r') (hq : 0 < q)
    (hL : 2 * q ≤ L) (hB : 0 ≤ B)
    (h1 : |R - Qg / Nn| ≤ B) (h2 : |Qg - L / (q * r')| ≤ 1) (h3 : |N₁ - L / q| ≤ 1) :
    |R / N₁ - 1 / (r' * Nn)| ≤ 2 * q * (B + 2) / L := by
  have hLpos : 0 < L := by linarith
  have hLq : 2 ≤ L / q := by rw [le_div_iff₀ hq]; linarith
  have hN₁ : L / (2 * q) ≤ N₁ := by
    have := (abs_le.1 h3).1
    have h4 : L / (2 * q) = L / q / 2 := by field_simp
    rw [h4]; linarith
  have hN₁pos : 0 < N₁ := lt_of_lt_of_le (by positivity) hN₁
  -- first piece
  have e1 : |R / N₁ - Qg / Nn / N₁| ≤ B / N₁ := by
    rw [← sub_div, abs_div, abs_of_pos hN₁pos]
    exact div_le_div_of_nonneg_right h1 hN₁pos.le
  -- second piece
  have e2 : |Qg / Nn / N₁ - 1 / (r' * Nn)| ≤ 2 / N₁ := by
    have : Qg / Nn / N₁ - 1 / (r' * Nn) = (r' * Qg - N₁) / (r' * Nn * N₁) := by
      field_simp
    rw [this, abs_div, abs_of_pos (by positivity : 0 < r' * Nn * N₁)]
    have hnum : |r' * Qg - N₁| ≤ r' + 1 := by
      have : r' * Qg - N₁ = r' * (Qg - L / (q * r')) - (N₁ - L / q) := by field_simp; ring
      rw [this]
      calc |r' * (Qg - L / (q * r')) - (N₁ - L / q)|
          ≤ |r' * (Qg - L / (q * r'))| + |N₁ - L / q| := abs_sub _ _
        _ ≤ r' * 1 + 1 := by
          rw [abs_mul, abs_of_pos (by linarith : 0 < r')]
          have := mul_le_mul_of_nonneg_left h2 (by linarith : 0 ≤ r')
          linarith
        _ = r' + 1 := by ring
    rw [div_le_div_iff₀ (by positivity) hN₁pos]
    have : (r' + 1) * N₁ ≤ 2 * (r' * Nn * N₁) := by
      have ha : r' + 1 ≤ 2 * (r' * Nn) := by nlinarith
      have := mul_le_mul_of_nonneg_right ha hN₁pos.le
      linarith
    calc |r' * Qg - N₁| * N₁ ≤ (r' + 1) * N₁ := mul_le_mul_of_nonneg_right hnum hN₁pos.le
      _ ≤ 2 * (r' * Nn * N₁) := this
  have h5 : |R / N₁ - 1 / (r' * Nn)| ≤ (B + 2) / N₁ := by
    calc |R / N₁ - 1 / (r' * Nn)|
        = |(R / N₁ - Qg / Nn / N₁) + (Qg / Nn / N₁ - 1 / (r' * Nn))| := by ring_nf
      _ ≤ |R / N₁ - Qg / Nn / N₁| + |Qg / Nn / N₁ - 1 / (r' * Nn)| := abs_add_le _ _
      _ ≤ B / N₁ + 2 / N₁ := add_le_add e1 e2
      _ = (B + 2) / N₁ := by ring
  refine h5.trans ?_
  rw [div_le_div_iff₀ hN₁pos hLpos]
  have : (B + 2) * L ≤ 2 * q * (B + 2) * N₁ := by
    have h6 : L ≤ 2 * q * N₁ := by
      rw [div_le_iff₀ (by positivity)] at hN₁
      linarith
    nlinarith
  linarith

theorem alg_nonmem (R N₁ Nn L q B : ℝ) (hNn : 1 ≤ Nn) (hq : 0 < q)
    (hL : 2 * q ≤ L) (hB : 0 ≤ B)
    (h1 : |R - 0 / Nn| ≤ B) (h3 : |N₁ - L / q| ≤ 1) :
    |R / N₁ - 0| ≤ 2 * q * (B + 2) / L := by
  have hLpos : 0 < L := by linarith
  have hLq : 2 ≤ L / q := by rw [le_div_iff₀ hq]; linarith
  have hN₁ : L / (2 * q) ≤ N₁ := by
    have := (abs_le.1 h3).1
    have h4 : L / (2 * q) = L / q / 2 := by field_simp
    rw [h4]; linarith
  have hN₁pos : 0 < N₁ := lt_of_lt_of_le (by positivity) hN₁
  rw [sub_zero, abs_div, abs_of_pos hN₁pos]
  simp only [zero_div, sub_zero] at h1
  calc |R| / N₁ ≤ B / N₁ := div_le_div_of_nonneg_right h1 hN₁pos.le
    _ ≤ (B + 2) / N₁ := div_le_div_of_nonneg_right (by linarith) hN₁pos.le
    _ ≤ 2 * q * (B + 2) / L := by
      rw [div_le_div_iff₀ hN₁pos hLpos]
      have h6 : L ≤ 2 * q * N₁ := by
        rw [div_le_iff₀ (by positivity)] at hN₁
        linarith
      nlinarith

theorem numeric (lam δ A : ℝ) (hlam0 : 0 < lam) (hlam1 : lam < 1) (hδ : 0 < δ) (hA : 0 ≤ A) :
    ∃ C : ℝ, ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ ℓ M : ℕ, K ≤ (ℓ : ℝ) - C * M →
      4 * 3 ^ M ≤ δ * 2 ^ ℓ ∧ A * 3 ^ M * lam ^ (ℓ / 2) ≤ ε := by
  obtain ⟨B, hB⟩ := exists_pow_lt_of_lt_one (by norm_num : (0 : ℝ) < 1 / 3) hlam1
  refine ⟨2 * B + 2, fun ε hε => ?_⟩
  obtain ⟨K₁, hK₁⟩ := exists_pow_lt_of_lt_one (by positivity : 0 < ε / (A + 1)) hlam1
  obtain ⟨K₂, hK₂⟩ := pow_unbounded_of_one_lt (4 / δ) (by norm_num : (1 : ℝ) < 2)
  refine ⟨2 * K₁ + 2 * K₂ + 4, fun ℓ M hK => ?_⟩
  have hnat : 2 * K₁ + 2 * K₂ + 4 + (2 * B + 2) * M ≤ ℓ := by
    have : ((2 * K₁ + 2 * K₂ + 4 + (2 * B + 2) * M : ℕ) : ℝ) ≤ ℓ := by push_cast; linarith
    exact_mod_cast this
  constructor
  · have h1 : (3 : ℝ) ^ M ≤ 2 ^ (2 * M) := by
      rw [pow_mul]; exact pow_le_pow_left₀ (by norm_num) (by norm_num) M
    have h2 : (2 : ℝ) ^ (2 * M) * 2 ^ K₂ ≤ 2 ^ ℓ := by
      rw [← pow_add]; exact pow_le_pow_right₀ (by norm_num) (by nlinarith)
    have h3 : 4 ≤ δ * 2 ^ K₂ := by
      have := (div_lt_iff₀ hδ).1 hK₂
      linarith
    calc 4 * (3 : ℝ) ^ M ≤ 4 * 2 ^ (2 * M) := by linarith
      _ ≤ (δ * 2 ^ K₂) * 2 ^ (2 * M) := mul_le_mul_of_nonneg_right h3 (by positivity)
      _ = δ * (2 ^ (2 * M) * 2 ^ K₂) := by ring
      _ ≤ δ * 2 ^ ℓ := mul_le_mul_of_nonneg_left h2 hδ.le
  · have hn0 : K₁ + B * M ≤ ℓ / 2 := by
      apply (Nat.le_div_iff_mul_le (by norm_num)).2
      nlinarith
    have h1 : lam ^ (ℓ / 2) ≤ lam ^ (K₁ + B * M) :=
      pow_le_pow_of_le_one hlam0.le hlam1.le hn0
    have h2 : (3 : ℝ) ^ M * lam ^ (B * M) ≤ 1 := by
      rw [pow_mul, ← mul_pow]
      apply pow_le_one₀ (by positivity)
      have : lam ^ B ≤ 1 / 3 := hB.le
      linarith
    have h3 : A * lam ^ K₁ ≤ ε := by
      have : lam ^ K₁ * (A + 1) ≤ ε := by
        have := (lt_div_iff₀ (by positivity : (0 : ℝ) < A + 1)).1 hK₁
        linarith
      nlinarith [pow_pos hlam0 K₁]
    calc A * 3 ^ M * lam ^ (ℓ / 2) ≤ A * 3 ^ M * lam ^ (K₁ + B * M) :=
          mul_le_mul_of_nonneg_left h1 (by positivity)
      _ = A * lam ^ K₁ * (3 ^ M * lam ^ (B * M)) := by rw [pow_add]; ring
      _ ≤ A * lam ^ K₁ * 1 := mul_le_mul_of_nonneg_left h2 (by positivity)
      _ ≤ ε := by linarith

theorem err_bound (Gc C₁ sn δ L P X t : ℝ) (hGc : 0 ≤ Gc) (hC₁ : 0 ≤ C₁) (hsn : 0 ≤ sn)
    (hδ : 0 < δ) (hX : 0 < X) (hP : 1 ≤ P) (hL : δ * P ^ 2 ≤ L) (hsnt : sn ≤ t)
    (hPt : 1 / P ≤ t) :
    2 * (2 * X) * (2 * Gc * (C₁ * sn * L + 2 * P) + 2) / L ≤
      (8 * Gc * C₁ + 16 * Gc / δ + 8 / δ) * X * t := by
  have hP0 : 0 < P := by linarith
  have hLpos : 0 < L := lt_of_lt_of_le (by positivity) hL
  have ht0 : 0 ≤ t := le_trans hsn hsnt
  have e : 2 * (2 * X) * (2 * Gc * (C₁ * sn * L + 2 * P) + 2) / L =
      8 * Gc * C₁ * X * sn + 4 * X * (4 * Gc * P + 2) / L := by
    field_simp; ring
  rw [e]
  have h1 : 8 * Gc * C₁ * X * sn ≤ 8 * Gc * C₁ * X * t :=
    mul_le_mul_of_nonneg_left hsnt (by positivity)
  have h2 : (4 * Gc * P + 2) / L ≤ (4 * Gc + 2) / δ * t := by
    calc (4 * Gc * P + 2) / L ≤ (4 * Gc * P + 2) / (δ * P ^ 2) :=
          div_le_div_of_nonneg_left (by positivity) (by positivity) hL
      _ ≤ (4 * Gc + 2) / (δ * P) := by
          rw [div_le_div_iff₀ (by positivity) (by positivity)]
          have : (4 * Gc * P + 2) ≤ (4 * Gc + 2) * P := by nlinarith
          have h3 := mul_le_mul_of_nonneg_right this (by positivity : 0 ≤ δ * P)
          nlinarith
      _ = (4 * Gc + 2) / δ * (1 / P) := by field_simp
      _ ≤ (4 * Gc + 2) / δ * t := mul_le_mul_of_nonneg_left hPt (by positivity)
  have h3 : 4 * X * (4 * Gc * P + 2) / L ≤ 4 * X * ((4 * Gc + 2) / δ * t) := by
    rw [mul_div_assoc]
    exact mul_le_mul_of_nonneg_left h2 (by positivity)
  have e2 : (8 * Gc * C₁ + 16 * Gc / δ + 8 / δ) * X * t =
      8 * Gc * C₁ * X * t + 4 * X * ((4 * Gc + 2) / δ * t) := by
    field_simp; ring
  rw [e2]
  linarith

end Algebra

section Assembly

variable {G : Type} [Group G] [Fintype G] [DecidableEq G]

open Classical in
theorem config_bound (u v : G) (hgen : Subgroup.closure {u, v} = ⊤) :
    ∃ C₁ s : ℝ, 0 ≤ C₁ ∧ 0 ≤ s ∧ s < 1 ∧ ∀ (ℓ M lo hi n0 : ℕ) (c : ℤ) (par : Option Bool),
      nu u v ≤ M → 2 ^ (ℓ - 1) ≤ lo → lo ≤ hi → hi < 2 ^ ℓ →
      4 * 3 ^ M ≤ (hi : ℝ) + 1 - lo → ∀ g : G,
      |readProb u v (sample lo hi M c par) g -
        (if g ∈ support u v ℓ c then 1 / ((rPrime u v : ℝ) * Nat.card (kerN u v)) else 0)| ≤
      2 * (2 * 3 ^ M) *
        (2 * Fintype.card G * (C₁ * s ^ n0 * ((hi : ℝ) + 1 - lo) + 2 ^ (n0 + 1)) + 2) /
        ((hi : ℝ) + 1 - lo) := by
  obtain ⟨C₁, s, hC₁, hs0, hs1, hreg⟩ := reg_estimate u v hgen
  refine ⟨C₁, s, hC₁, hs0, hs1, ?_⟩
  intro ℓ M lo hi n0 c par hν hlo hlh hhi hL g
  obtain ⟨q, a, hqd, hq0, hiff⟩ := sample_as_AP M c par
  have hqle : q ≤ 2 * 3 ^ M := Nat.le_of_dvd (by positivity) hqd
  have hqR : (q : ℝ) ≤ 2 * 3 ^ M := by exact_mod_cast hqle
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq0
  set L : ℝ := (hi : ℝ) + 1 - lo with hLdef
  have hLq : 2 * (q : ℝ) ≤ L := by linarith
  have hS := sample_eq lo hi M c par q a hiff
  set T : Finset ℕ := Finset.Ico lo (hi + 1) with hT
  set S : Finset ℕ := T.filter (fun X : ℕ => (X : ℤ) ≡ a [ZMOD q]) with hSdef
  rw [hS]
  have h3 : |(S.card : ℝ) - L / q| ≤ 1 := by
    have := count_AP q hq0 a lo (hi + 1) (by omega)
    push_cast at this
    exact this
  -- facts about elements of the sample
  have hmemS : ∀ X ∈ S, 2 ^ (ℓ - 1) ≤ X ∧ X < 2 ^ ℓ ∧ (X : ℤ) ≡ c [ZMOD 3 ^ nu u v] := by
    intro X hX
    rw [hSdef, Finset.mem_filter, hT, Finset.mem_Ico] at hX
    refine ⟨by omega, by omega, ?_⟩
    have := ((hiff X).2 hX.2).1
    exact Int.ModEq.of_dvd (pow_dvd_pow 3 hν) this
  -- the two counts
  set Nn : ℝ := (Nat.card (kerN u v) : ℝ) with hNn
  have hNn1 : 1 ≤ Nn := by rw [hNn]; exact_mod_cast Nat.card_pos (α := kerN u v)
  have hRset : S.filter (fun X : ℕ => wordProd u v (binWord X) = g) =
      S.filter (fun X : ℕ => wordProd u v (bw ℓ X) = g) := by
    refine Finset.filter_congr fun X hX => ?_
    obtain ⟨h1, h2, -⟩ := hmemS X hX
    rw [binWord_eq_bw ℓ X h1 h2]
  have hRsum : ((S.filter (fun X : ℕ => wordProd u v (binWord X) = g)).card : ℂ) =
      ∑ X ∈ Finset.Ico lo (hi + 1), (if (X : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) *
        delta g (wordProd u v (bw ℓ X)) := by
    rw [hRset]
    have := card_filter_eq_sum T (fun X : ℕ => (X : ℤ) ≡ a [ZMOD q])
      (fun X : ℕ => wordProd u v (bw ℓ X) = g)
    rw [this]
    refine Finset.sum_congr rfl fun X _ => ?_
    unfold delta
    by_cases h : wordProd u v (bw ℓ X) = g <;> simp [h]
  have hQsum : ((S.filter (fun X : ℕ => g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v)).card : ℂ) =
      ∑ X ∈ Finset.Ico lo (hi + 1), (if (X : ℤ) ≡ a [ZMOD q] then (1 : ℂ) else 0) *
        (if g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v then (1 : ℂ) else 0) := by
    have := card_filter_eq_sum T (fun X : ℕ => (X : ℤ) ≡ a [ZMOD q])
      (fun X : ℕ => g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v)
    exact this
  have hr := hreg q hq0 a ℓ lo (hi + 1) n0 (by omega) (by omega) g
  rw [← hRsum, ← hQsum] at hr
  set Rc : ℝ := ((S.filter (fun X : ℕ => wordProd u v (binWord X) = g)).card : ℝ) with hRc
  set Qc : ℝ := ((S.filter (fun X : ℕ => g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v)).card : ℝ)
    with hQc
  set B : ℝ := 2 * Fintype.card G * (C₁ * s ^ n0 * L + 2 ^ (n0 + 1)) with hB
  have hB0 : 0 ≤ B := by
    have : 0 ≤ L := by linarith
    rw [hB]; positivity
  have h1 : |Rc - Qc / Nn| ≤ B := by
    have e : ((Rc : ℂ)) - (Nat.card (kerN u v) : ℂ)⁻¹ * (Qc : ℂ) = ((Rc - Qc / Nn : ℝ) : ℂ) := by
      rw [hRc, hQc, hNn]; push_cast; ring
    have hr' : ‖((Rc - Qc / Nn : ℝ) : ℂ)‖ ≤ B := by
      rw [← e]
      have hc : (((hi + 1 : ℕ) : ℝ) - lo) = L := by rw [hLdef]; push_cast; ring
      simpa [hRc, hQc, hc, hB] using hr
    rwa [Complex.norm_real, Real.norm_eq_abs] at hr'
  have hfinal : 2 * (q : ℝ) * (B + 2) / L ≤ 2 * (2 * 3 ^ M) * (B + 2) / L := by
    have hLpos : 0 < L := by linarith
    apply div_le_div_of_nonneg_right _ hLpos.le
    have : 0 ≤ B + 2 := by linarith
    nlinarith
  have hrp : readProb u v S g = Rc / (S.card : ℝ) := by
    simp only [readProb, hRc]
    congr
  rw [hrp]
  by_cases hg : g ∈ support u v ℓ c
  · rw [if_pos hg]
    obtain ⟨hfac, hcop3, hodd⟩ := r_factor u v
    obtain ⟨x₀, hx₀⟩ := (cond_iff_mod u v ℓ c g).2 hg
    have hcopq : Nat.Coprime q (rPrime u v) := by
      refine Nat.Coprime.coprime_dvd_left hqd ?_
      exact Nat.Coprime.mul_left (Nat.coprime_two_left.2 hodd) (Nat.Coprime.pow_left _ hcop3.symm)
    obtain ⟨a₂, ha₂⟩ := crt_int q (rPrime u v) hcopq a x₀
    have hQset : S.filter (fun X : ℕ => g⁻¹ * wordProd u v (bw ℓ X) ∈ kerN u v) =
        T.filter (fun X : ℕ => (X : ℤ) ≡ a₂ [ZMOD ((q * rPrime u v : ℕ) : ℤ)]) := by
      ext X
      simp only [hSdef, Finset.mem_filter]
      constructor
      · rintro ⟨⟨hXT, hXa⟩, hXc⟩
        obtain ⟨h1, h2, h3⟩ := hmemS X (by simp [hSdef, hXT, hXa])
        have := (hx₀ X h2 h3).1 hXc
        exact ⟨hXT, (ha₂ X).1 ⟨hXa, by exact_mod_cast Int.natCast_modEq_iff.2 this⟩⟩
      · rintro ⟨hXT, hX⟩
        have hX' := (ha₂ X).2 hX
        obtain ⟨h1, h2, h3⟩ := hmemS X (by simp [hSdef, hXT, hX'.1])
        refine ⟨⟨hXT, hX'.1⟩, (hx₀ X h2 h3).2 ?_⟩
        exact Int.natCast_modEq_iff.1 (by exact_mod_cast hX'.2)
    have hQcount : |Qc - L / ((q : ℝ) * rPrime u v)| ≤ 1 := by
      have := count_AP (q * rPrime u v) (Nat.mul_pos hq0 hodd.pos) a₂ lo (hi + 1) (by omega)
      rw [← hQset] at this
      push_cast at this
      exact this
    have hr1 : (1 : ℝ) ≤ rPrime u v := by exact_mod_cast hodd.pos
    exact (alg_mem Rc Qc (S.card : ℝ) Nn (rPrime u v) L q B hNn1 hr1 hq' hLq hB0 h1 hQcount h3).trans
      hfinal
  · rw [if_neg hg]
    have hQ0 : Qc = 0 := by
      rw [hQc, Nat.cast_eq_zero, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro X hX hcond
      obtain ⟨h1, h2, h3⟩ := hmemS X hX
      exact (cond_iff_mod u v ℓ c g).1 hg X h2 h3 hcond
    rw [hQ0, zero_div] at h1
    exact (alg_nonmem Rc (S.card : ℝ) Nn L q B hNn1 hq' hLq hB0 (by simpa using h1) h3).trans hfinal

open Classical in
theorem lawPart_fintype (u v : G) (hgen : Subgroup.closure {u, v} = ⊤) : LawPart u v := by
  refine ⟨fun ℓ c => support_ncard u v ℓ c, fun δ hδ => ?_⟩
  obtain ⟨C₁, s, hC₁, hs0, hs1, hcfg⟩ := config_bound u v hgen
  set lam : ℝ := max s (1 / 2) with hlam
  have hlam0 : 0 < lam := lt_of_lt_of_le (by norm_num) (le_max_right _ _)
  have hlam1 : lam < 1 := max_lt hs1 (by norm_num)
  set Gc : ℝ := (Fintype.card G : ℝ) with hGc
  have hGc0 : 0 ≤ Gc := Nat.cast_nonneg _
  set A : ℝ := 8 * Gc * C₁ + 16 * Gc / δ + 8 / δ with hA
  have hA0 : 0 ≤ A := by rw [hA]; positivity
  obtain ⟨C, hC⟩ := numeric lam δ A hlam0 hlam1 hδ hA0
  refine ⟨C, fun ε hε => ?_⟩
  obtain ⟨K, hK⟩ := hC ε hε
  refine ⟨K, ?_⟩
  intro ℓ M lo hi c par hν hlo hlh hhi hδL hKcond g
  obtain ⟨ha, hb⟩ := hK ℓ M hKcond
  have hL : 4 * (3 : ℝ) ^ M ≤ (hi : ℝ) + 1 - lo := by linarith
  have h := hcfg ℓ M lo hi (ℓ / 2) c par hν hlo hlh hhi hL g
  have hsup : ((support u v ℓ c).ncard : ℝ) = (rPrime u v : ℝ) * Nat.card (kerN u v) := by
    rw [support_ncard]; push_cast; ring
  rw [hsup]
  rw [show (2 : ℝ) ^ (ℓ / 2 + 1) = 2 * 2 ^ (ℓ / 2) by ring] at h
  refine h.trans ?_
  refine (err_bound Gc C₁ (s ^ (ℓ / 2)) δ ((hi : ℝ) + 1 - lo) (2 ^ (ℓ / 2)) (3 ^ M)
    (lam ^ (ℓ / 2)) hGc0 hC₁ (pow_nonneg hs0 _) hδ (by positivity)
    (one_le_pow₀ (by norm_num)) ?_ (pow_le_pow_left₀ hs0 (le_max_left _ _) _) ?_).trans hb
  · have h1 : ((2 : ℝ) ^ (ℓ / 2)) ^ 2 ≤ 2 ^ ℓ := by
      rw [← pow_mul]
      exact pow_le_pow_right₀ (by norm_num) (by omega)
    have h2 := hδL
    nlinarith
  · rw [one_div, ← inv_pow]
    exact pow_le_pow_left₀ (by positivity) (by rw [hlam]; exact le_max_right _ _ |>.trans' (by norm_num)) _

end Assembly

/-- The claim: the exact reader quotient, the spectral dichotomy and the
fixed-length progression law for every finite digit group. -/
theorem claim : statement := by
  intro G _ _ u v hgen
  have := Fintype.ofFinite G
  classical
  exact ⟨quotientPart u v hgen, dichotomyPart u v hgen, lawPart_fintype u v hgen⟩

end Collatz.L1221
