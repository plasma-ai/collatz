/-
Collatz/ModelsComputation/L9978_GeneralOriginalRectangleConsumer/Proof.lean --
proof of claim L9978.

Wiki claim: wiki/theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Rectangle rows: the coefficient of `X^m` in `QF` is `∑_k r_k basisCoeff`
  (`coeff_QF`), `K` is the kernel of the `n × (d+1)` local matrix
  (`mem_kernelSet`, `kernelSet_eq`), and a row relation reverses to a
  polynomial of degree `≤ n-1` with `n+1` zeros in its product with `F`, which
  the zero-block lemma of L4471 forbids (`rows_independent`), so the rank is
  `n` and `dim K = d+1-n` (`localMat_rank`, `kernel_dim`).
* Independent restrictions: `P(z)` and `Q(z)` are linear functionals
  (`eval_polyP`, `eval_polyQ`); a functional vanishing on `K` lies in the row
  space, and the telescoping step gives a polynomial of degree `≤ n` with
  `n+2` zeros in its product with `F`, again forbidden by the zero-block
  lemma, so the image has rank two (`eval_rank`).
* Integrality: each term of `3^E P(z)` and `3^E Q(z)` is `3^E q^e z^m` with
  `2e+5m ≤ E` (`exponent_le`), an integer (`int_pow_term`, `term_mem`,
  `origA_int`, `origB_int`).
* Height: `q^(kM) ≤ 1`, the truncated sums satisfy `0 ≤ T_k ≤ z^k/(1-z)`
  (`truncVal_bounds`), and `(243/115)^2 < 5` (`abs_eval_polyP_le`,
  `abs_eval_polyQ_le`, `height_le`).
* Two-adic precision: in `ℚ_[2]` the Cauchy product `Q(z) F_2(z) = ∑ c_m z^m`
  (`hasSum_F`, `hasSum_wTerm`, `hasSum_uTerm`); the first `n` coefficients
  beyond `M` vanish, and for `m ≥ M+n+1` each term has norm at most
  `2^(-V)` (`norm_term_le`, `prec_le`, `norm_uTerm_le`, `tail_bound`).
* Exclusion: a rational `F_2(z) = u/v` makes `vA - uB` an integer of norm
  `≤ 2^(-V)`, hence `≥ 2^V` in size if nonzero, against the surplus; so it is
  zero on every row of a point-spanning set, which forces `v = 0`
  (`pair_relation`, `rational_exclusion`).
-/
import Collatz.ModelsComputation.L9978_GeneralOriginalRectangleConsumer.Statement
import Collatz.ModelsComputation.L4471_RectangularEvaluationRank.Proof

namespace Collatz.L9978

open Polynomial
open Collatz.L4471 (qBase zPoint prefixCount coeffA seriesF coeffA_ne_zero qBase_ne_zero
  coeff_mono_mul coeff_sum_mul coeff_trailing_ne_zero zero_block polyGamma coeff_Gamma_F
  polyGamma_coeff polyGamma_eq_zero natDegree_polyGamma truncVal truncVal_step)

/-! ### The rectangle equations as a matrix -/

/-- `q^(kM)` times the `k`-th shifted coefficient `a_(m-k)`: the
contribution of `r_k` to the coefficient of `X^m` in `QF`. -/
noncomputable def basisCoeff (ε : ℕ → Bool) (M k m : ℕ) : ℚ :=
  qBase ^ (k * M) * (if k ≤ m then coeffA ε (m - k) else 0)

theorem coeff_QF (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℚ) (m : ℕ) :
    PowerSeries.coeff m ((polyQ M d r : PowerSeries ℚ) * seriesF ε) =
      ∑ k : Fin (d + 1), r k * basisCoeff ε M k m := by
  rw [polyQ, coeff_sum_mul]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [coeff_mono_mul, basisCoeff]; ring

/-- The local matrix: row `i` is the coefficient of `X^(M+1+i)` in `QF`. -/
noncomputable def localMat (ε : ℕ → Bool) (n M d : ℕ) : Matrix (Fin n) (Fin (d + 1)) ℚ :=
  fun i k => basisCoeff ε M k (M + 1 + i)

theorem localMat_mulVec (ε : ℕ → Bool) (n M d : ℕ) (r : Fin (d + 1) → ℚ) (i : Fin n) :
    ((localMat ε n M d).mulVec r) i =
      PowerSeries.coeff (M + 1 + i) ((polyQ M d r : PowerSeries ℚ) * seriesF ε) := by
  rw [coeff_QF]
  simp only [Matrix.mulVec, dotProduct, localMat]
  exact Finset.sum_congr rfl fun k _ => mul_comm _ _

theorem mem_kernelSet (ε : ℕ → Bool) (n M d : ℕ) (r : Fin (d + 1) → ℚ) :
    r ∈ kernelSet ε n M d ↔ (localMat ε n M d).mulVec r = 0 := by
  constructor
  · intro hr
    funext i
    rw [localMat_mulVec, Pi.zero_apply]
    have := hr (i + 1) (by omega) (by have := i.isLt; omega)
    rwa [show M + (i + 1) = M + 1 + i by omega] at this
  · intro hA i hi1 hin
    have := congrFun hA ⟨i - 1, by omega⟩
    rw [localMat_mulVec] at this
    simpa [show M + 1 + (i - 1) = M + i by omega] using this

theorem kernelSet_eq (ε : ℕ → Bool) (n M d : ℕ) :
    ((LinearMap.ker (localMat ε n M d).mulVecLin : Submodule ℚ (Fin (d + 1) → ℚ)) :
      Set (Fin (d + 1) → ℚ)) = kernelSet ε n M d := by
  ext r
  simp [mem_kernelSet]

/-! ### Full row rank -/

theorem rows_independent (ε : ℕ → Bool) (n M d : ℕ) (hn : 1 ≤ n) (hd : n + 2 ≤ d)
    (hM : d ≤ M) (γ : Fin n → ℚ)
    (h : ∀ k, k ≤ n → ∑ i : Fin n, γ i * coeffA ε (M + 1 + i - k) = 0) : γ = 0 := by
  by_contra hγ
  have hΓ : polyGamma n γ ≠ 0 := fun h0 => hγ (polyGamma_eq_zero n γ h0)
  have htr : (polyGamma n γ).natTrailingDegree < M :=
    lt_of_le_of_lt ((Polynomial.natTrailingDegree_le_natDegree _).trans (natDegree_polyGamma n γ))
      (by omega)
  obtain ⟨j, hj, hne⟩ := zero_block ε (n - 1) _ hΓ (natDegree_polyGamma n γ) M _ htr
    (coeff_trailing_ne_zero ε _ hΓ)
  apply hne
  rw [Collatz.L4471.coeff_Gamma_F ε n γ _ (by omega)]
  rw [← h (n - j) (by omega)]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [show M + j + 1 + i - n = M + 1 + i - (n - j) by omega]

theorem localMat_rank (ε : ℕ → Bool) (n M d : ℕ) (hn : 1 ≤ n) (hd : n + 2 ≤ d) (hM : d ≤ M) :
    (localMat ε n M d).rank = n := by
  rw [← Matrix.rank_transpose]
  have hinj : Function.Injective (localMat ε n M d).transpose.mulVecLin := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro γ hγ
    apply rows_independent ε n M d hn hd hM γ
    intro k hk
    have h1 := congrFun hγ ⟨k, by omega⟩
    simp only [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, Matrix.transpose_apply,
      localMat, basisCoeff, Pi.zero_apply] at h1
    have hq : qBase ^ (k * M) ≠ 0 := pow_ne_zero _ qBase_ne_zero
    have h2 : qBase ^ (k * M) * ∑ i : Fin n, γ i * coeffA ε (M + 1 + i - k) = 0 := by
      rw [Finset.mul_sum, ← h1]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [ite_eq_left (by omega)]; ring
    exact (mul_eq_zero.mp h2).resolve_left hq
  unfold Matrix.rank
  rw [LinearMap.finrank_range_of_inj hinj, Module.finrank_fin_fun]

theorem kernel_dim (ε : ℕ → Bool) : kernelDim ε := by
  intro n M d hn hd hM
  refine ⟨LinearMap.ker (localMat ε n M d).mulVecLin, kernelSet_eq ε n M d, ?_⟩
  have h1 := LinearMap.finrank_range_add_finrank_ker (localMat ε n M d).mulVecLin
  rw [Module.finrank_fin_fun] at h1
  have h2 := localMat_rank ε n M d hn hd hM
  unfold Matrix.rank at h2
  omega

/-! ### The two evaluation functionals -/

theorem eval_polyQ (M d : ℕ) (r : Fin (d + 1) → ℚ) :
    (polyQ M d r).eval zPoint = ∑ k : Fin (d + 1), r k * (qBase ^ ((k : ℕ) * M) * zPoint ^ (k : ℕ)) := by
  rw [polyQ, Polynomial.eval_finsetSum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X]; ring

theorem eval_polyP (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℚ) :
    (polyP ε M d r).eval zPoint =
      ∑ k : Fin (d + 1), r k * (qBase ^ ((k : ℕ) * M) * truncVal ε (M + 1) k) := by
  rw [polyP, Polynomial.eval_eq_sum_range' (PowerSeries.natDegree_trunc_lt _ _)]
  simp_rw [PowerSeries.coeff_trunc]
  rw [Finset.sum_congr rfl fun m hm => by rw [ite_eq_left (Finset.mem_range.mp hm)]]
  simp_rw [coeff_QF, basisCoeff, Collatz.L4471.truncVal, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun m _ => ?_
  ring

/-! ### Independence of the two evaluation functionals -/

/-- The relation polynomial `U = α z^(M+1) X^n + (X - z) Γ` of a
functional `α P(z) + β Q(z)` written through the rows `γ`. -/
noncomputable def polyU (n M : ℕ) (α : ℚ) (γ : Fin n → ℚ) : ℚ[X] :=
  C (α * zPoint ^ (M + 1)) * X ^ n + (X - C zPoint) * polyGamma n γ

theorem coeff_U_F (ε : ℕ → Bool) (n M : ℕ) (hn : 1 ≤ n) (α : ℚ) (γ : Fin n → ℚ) (k : ℕ)
    (hk : k ≤ M) :
    PowerSeries.coeff (M + n - k) ((polyU n M α γ : PowerSeries ℚ) * seriesF ε) =
      α * zPoint ^ (M + 1) * coeffA ε (M - k) +
        ∑ i : Fin n, γ i * coeffA ε (M + i - k) -
        zPoint * ∑ i : Fin n, γ i * coeffA ε (M + 1 + i - k) := by
  have he : M + n - k = (M + n - k - 1) + 1 := by
    have : k < M + n := by omega
    omega
  have hsplit : (((X - C zPoint) * polyGamma n γ : ℚ[X]) : PowerSeries ℚ) * seriesF ε =
      PowerSeries.X * ((polyGamma n γ : PowerSeries ℚ) * seriesF ε) -
        PowerSeries.C zPoint * ((polyGamma n γ : PowerSeries ℚ) * seriesF ε) := by
    rw [Polynomial.coe_mul, Polynomial.coe_sub, Polynomial.coe_X, Polynomial.coe_C]; ring
  rw [polyU, Polynomial.coe_add, add_mul, map_add, coeff_mono_mul, ite_eq_left (by omega),
    show M + n - k - n = M - k by omega, hsplit, map_sub, he,
    PowerSeries.coeff_succ_X_mul, PowerSeries.coeff_C_mul,
    Collatz.L4471.coeff_Gamma_F ε n γ _ (by omega), Collatz.L4471.coeff_Gamma_F ε n γ _ (by omega),
    ← he]
  have h1 : ∑ i : Fin n, γ i * coeffA ε (M + n - k + i - n) =
      ∑ i : Fin n, γ i * coeffA ε (M + i - k) :=
    Finset.sum_congr rfl fun i _ => by rw [show M + n - k + i - n = M + i - k by omega]
  have h2 : ∑ i : Fin n, γ i * coeffA ε (M + n - k + 1 + i - n) =
      ∑ i : Fin n, γ i * coeffA ε (M + 1 + i - k) :=
    Finset.sum_congr rfl fun i _ => by rw [show M + n - k + 1 + i - n = M + 1 + i - k by omega]
  rw [h1, h2]; ring

theorem natDegree_polyU (n M : ℕ) (hn : 1 ≤ n) (α : ℚ) (γ : Fin n → ℚ) :
    (polyU n M α γ).natDegree ≤ n := by
  apply Polynomial.natDegree_add_le_of_degree_le (Polynomial.natDegree_C_mul_X_pow_le _ _)
  refine (Polynomial.natDegree_mul_le).trans ?_
  rw [Polynomial.natDegree_X_sub_C]
  have := natDegree_polyGamma n γ
  omega

theorem eval_rank (ε : ℕ → Bool) : evalRank ε := by
  intro n M d hn hd hM
  set K := LinearMap.ker (localMat ε n M d).mulVecLin with hKdef
  set wP : Fin (d + 1) → ℚ :=
    fun k => qBase ^ ((k : ℕ) * M) * truncVal ε (M + 1) k with hwP
  set wQ : Fin (d + 1) → ℚ :=
    fun k => qBase ^ ((k : ℕ) * M) * zPoint ^ (k : ℕ) with hwQ
  set evL : (Fin (d + 1) → ℚ) →ₗ[ℚ] ℚ × ℚ :=
    (Fintype.linearCombination ℚ wP).prod (Fintype.linearCombination ℚ wQ) with hevL
  have hfun : (fun r : Fin (d + 1) → ℚ =>
      ((polyP ε M d r).eval zPoint, (polyQ M d r).eval zPoint)) = ⇑evL := by
    funext r
    refine Prod.ext ?_ ?_ <;>
      simp [hevL, Fintype.linearCombination_apply, eval_polyP, eval_polyQ, hwP, hwQ]
  rw [hfun, ← kernelSet_eq, ← Submodule.map_coe, Submodule.span_eq]
  suffices hT : Submodule.map evL K = ⊤ by
    rw [hT, finrank_top, Module.finrank_prod, Module.finrank_self]
  by_contra hne
  obtain ⟨f, hf0, hfK⟩ :=
    Submodule.exists_dual_map_eq_bot_of_lt_top (lt_top_iff_ne_top.mpr hne) inferInstance
  have hφ : f ∘ₗ evL ∈ K.dualAnnihilator := by
    rw [Submodule.mem_dualAnnihilator]
    intro r hr
    have : f (evL r) ∈ Submodule.map f (Submodule.map evL K) := ⟨evL r, ⟨r, hr, rfl⟩, rfl⟩
    rw [hfK, Submodule.mem_bot] at this
    exact this
  rw [hKdef, ← LinearMap.range_dualMap_eq_dualAnnihilator_ker] at hφ
  obtain ⟨ψ, hψ⟩ := hφ
  set γ : Fin n → ℚ := fun i => ψ (fun j => if i = j then 1 else 0) with hγ
  set α := f (1, 0) with hα
  set β := f (0, 1) with hβ
  have hf : ∀ x y : ℚ, f (x, y) = α * x + β * y := by
    intro x y
    have : ((x, y) : ℚ × ℚ) = x • ((1 : ℚ), (0 : ℚ)) + y • ((0 : ℚ), (1 : ℚ)) := by simp
    rw [this, map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul]; ring
  have hE : ∀ k, k ≤ d → α * truncVal ε (M + 1) k + β * zPoint ^ k =
      ∑ i : Fin n, γ i * coeffA ε (M + 1 + i - k) := by
    intro k hk
    have h1 := LinearMap.congr_fun hψ (Pi.single (⟨k, by omega⟩ : Fin (d + 1)) 1)
    rw [LinearMap.dualMap_apply, LinearMap.comp_apply, Matrix.mulVecLin_apply,
      Matrix.mulVec_single_one, LinearMap.pi_apply_eq_sum_univ] at h1
    have h2 : evL (Pi.single (⟨k, by omega⟩ : Fin (d + 1)) 1) =
        (wP ⟨k, by omega⟩, wQ ⟨k, by omega⟩) := by
      simp [hevL, Fintype.linearCombination_apply, Pi.single_apply]
    rw [h2, hf] at h1
    simp only [Matrix.col_apply, localMat, basisCoeff, smul_eq_mul, hwP, hwQ] at h1
    have hq : qBase ^ (k * M) ≠ 0 := pow_ne_zero _ qBase_ne_zero
    apply mul_left_cancel₀ hq
    rw [Finset.mul_sum]
    have h3 : ∑ i : Fin n, qBase ^ (k * M) * (γ i * coeffA ε (M + 1 + i - k)) =
        ∑ i : Fin n, qBase ^ (k * M) *
          (if k ≤ M + 1 + (i : ℕ) then coeffA ε (M + 1 + i - k) else 0) * γ i :=
      Finset.sum_congr rfl fun i _ => by rw [ite_eq_left (by omega)]; ring
    rw [h3, h1]; ring
  have hrel : ∀ k, k + 1 ≤ d →
      α * zPoint ^ (M + 1) * coeffA ε (M - k) +
        ∑ i : Fin n, γ i * coeffA ε (M + i - k) -
        zPoint * ∑ i : Fin n, γ i * coeffA ε (M + 1 + i - k) = 0 := by
    intro k hk
    have e1 := hE (k + 1) hk
    have e0 := hE k (by omega)
    rw [truncVal_step ε M k (by omega)] at e1
    have hidx : ∑ i : Fin n, γ i * coeffA ε (M + 1 + i - (k + 1)) =
        ∑ i : Fin n, γ i * coeffA ε (M + i - k) :=
      Finset.sum_congr rfl fun i _ => by rw [show M + 1 + i - (k + 1) = M + i - k by omega]
    rw [hidx] at e1
    rw [← e1, ← e0]; ring
  have hz : zPoint ≠ 0 := by norm_num [zPoint]
  have hUzero : polyU n M α γ = 0 := by
    by_contra hU
    have hdeg := natDegree_polyU n M (by omega) α γ
    have htr : (polyU n M α γ).natTrailingDegree < M - 1 :=
      lt_of_le_of_lt ((Polynomial.natTrailingDegree_le_natDegree _).trans hdeg) (by omega)
    obtain ⟨j, hj, hne⟩ := zero_block ε n _ hU hdeg (M - 1) _ htr
      (coeff_trailing_ne_zero ε _ hU)
    apply hne
    have := coeff_U_F ε n M (by omega) α γ (n + 1 - j) (by omega)
    rw [show M + n - (n + 1 - j) = M - 1 + j by omega] at this
    rw [this, hrel (n + 1 - j) (by omega)]
  have hα0 : α = 0 := by
    have := congrArg (Polynomial.eval zPoint) hUzero
    simp only [polyU, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C,
      Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_sub, sub_self, zero_mul, add_zero,
      Polynomial.eval_zero] at this
    rcases mul_eq_zero.mp this with h | h
    · rcases mul_eq_zero.mp h with h' | h'
      · exact h'
      · exact absurd (pow_eq_zero_iff (by omega) |>.mp h') hz
    · exact absurd (pow_eq_zero_iff (by omega) |>.mp h) hz
  have hΓ : polyGamma n γ = 0 := by
    have : (X - C zPoint) * polyGamma n γ = 0 := by
      simpa [polyU, hα0] using hUzero
    exact (mul_eq_zero.mp this).resolve_left (Polynomial.X_sub_C_ne_zero _)
  have hγ0 := polyGamma_eq_zero n γ hΓ
  have hβ0 : β = 0 := by
    have := hE 0 (by omega)
    simpa [hα0, hγ0] using this
  apply hf0
  refine LinearMap.ext fun p => ?_
  rcases p with ⟨x, y⟩
  rw [hf, hα0, hβ0]; simp

/-! ### Integrality of the original pair -/

theorem int_pow_term (e m N : ℕ) (h : 2 * e + 5 * m ≤ N) :
    ∃ t : ℤ, (3 : ℚ) ^ N * (qBase ^ e * zPoint ^ m) = t := by
  obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le h
  refine ⟨2 ^ (3 * e + 7 * m) * 3 ^ u, ?_⟩
  have h8 : qBase = 2 ^ 3 / 3 ^ 2 := by norm_num [qBase]
  have h128 : zPoint = 2 ^ 7 / 3 ^ 5 := by norm_num [zPoint]
  rw [h8, h128, div_pow, div_pow, ← pow_mul, ← pow_mul, ← pow_mul, ← pow_mul, pow_add, pow_add,
    pow_add]
  push_cast
  field_simp

theorem prefixCount_le (ε : ℕ → Bool) (j : ℕ) : prefixCount ε j ≤ j := by
  unfold prefixCount
  calc ∑ i ∈ Finset.range j, (ε i).toNat ≤ ∑ i ∈ Finset.range j, 1 :=
        Finset.sum_le_sum fun i _ => by cases ε i <;> simp
    _ = j := by simp

theorem exponent_le (M d k j : ℕ) (hk : k ≤ d) (hdM : d ≤ M) (hjk : j + k ≤ M) :
    2 * (k * M + j * (j - 1) / 2 + j) + 5 * (j + k) ≤ exponentE M d := by
  have h1 : 2 * (j * (j - 1) / 2) ≤ j * (j - 1) := Nat.mul_div_le _ _
  have h2 : j * (j - 1) + j = j * j := by
    rcases j with _ | j
    · simp
    · simp [Nat.mul_succ]
  have h3 : d ≤ M ^ 2 + d ^ 2 + 6 * M := by nlinarith
  unfold exponentE
  generalize j * (j - 1) / 2 = b at *
  generalize j * (j - 1) = w at *
  zify [h3] at *
  have hdk : (k : ℤ) ^ 2 - k ≤ (d : ℤ) ^ 2 - d := by
    rcases eq_or_lt_of_le hk with h | h
    · rw [h]
    · nlinarith
  have hmk : (0 : ℤ) ≤ ((M : ℤ) - k - j) * ((M : ℤ) - k + j) :=
    mul_nonneg (by linarith) (by have := (Nat.cast_nonneg j : (0 : ℤ) ≤ j); linarith)
  nlinarith

/-- The integers inside `ℚ`, as a subring. -/
def intRange : Subring ℚ := (Int.castRingHom ℚ).range

theorem mem_intRange {x : ℚ} : x ∈ intRange ↔ ∃ t : ℤ, (t : ℚ) = x := by
  simp [intRange]

theorem int_mem (t : ℤ) : (t : ℚ) ∈ intRange := mem_intRange.mpr ⟨t, rfl⟩

theorem term_mem (ε : ℕ → Bool) (M d k m : ℕ) (hk : k ≤ d) (hdM : d ≤ M) (hm : m ≤ M) :
    (3 : ℚ) ^ exponentE M d *
      (qBase ^ (k * M) * ((if k ≤ m then coeffA ε (m - k) else 0) * zPoint ^ m)) ∈ intRange := by
  by_cases hkm : k ≤ m
  · rw [ite_eq_left hkm]
    obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le' hkm
    rw [Nat.add_sub_cancel, coeffA]
    have := exponent_le M d k j hk hdM (by omega)
    have h2 := prefixCount_le ε j
    obtain ⟨t, ht⟩ := int_pow_term (k * M + (j * (j - 1) / 2 + prefixCount ε j)) (j + k)
      (exponentE M d) (by omega)
    exact mem_intRange.mpr ⟨t, by rw [← ht]; ring⟩
  · rw [ite_eq_right hkm]; simp

theorem origQ_term_mem (M d k : ℕ) (hk : k ≤ d) (hdM : d ≤ M) :
    (3 : ℚ) ^ exponentE M d * (qBase ^ (k * M) * zPoint ^ k) ∈ intRange := by
  have := exponent_le M d k 0 hk hdM (by omega)
  obtain ⟨t, ht⟩ := int_pow_term (k * M) k (exponentE M d) (by simpa using this)
  exact mem_intRange.mpr ⟨t, ht.symm⟩

theorem origA_int (ε : ℕ → Bool) (M d : ℕ) (hdM : d ≤ M) (r : Fin (d + 1) → ℤ) :
    ∃ a : ℤ, (a : ℚ) = origA ε M d r := by
  rw [← mem_intRange, origA, eval_polyP, Finset.mul_sum]
  refine intRange.sum_mem fun k _ => ?_
  have key : (3 : ℚ) ^ exponentE M d * (intRow r k * (qBase ^ ((k : ℕ) * M) *
      truncVal ε (M + 1) k)) = (r k : ℚ) * ∑ m ∈ Finset.range (M + 1), (3 : ℚ) ^ exponentE M d *
        (qBase ^ ((k : ℕ) * M) * ((if (k : ℕ) ≤ m then coeffA ε (m - k) else 0) * zPoint ^ m)) := by
    simp only [Collatz.L4471.truncVal, intRow, Finset.mul_sum]
    exact Finset.sum_congr rfl fun m _ => by ring
  rw [key]
  exact intRange.mul_mem (int_mem _) (intRange.sum_mem fun m hm =>
    term_mem ε M d k m (by omega) hdM (by have := Finset.mem_range.mp hm; omega))

theorem origB_int (M d : ℕ) (hdM : d ≤ M) (r : Fin (d + 1) → ℤ) :
    ∃ b : ℤ, (b : ℚ) = origB M d r := by
  rw [← mem_intRange, origB, eval_polyQ, Finset.mul_sum]
  refine intRange.sum_mem fun k _ => ?_
  have h := intRange.mul_mem (int_mem (r k)) (origQ_term_mem M d k (by omega) hdM)
  convert h using 1
  simp only [intRow]; ring

/-! ### Height of the original pair -/

theorem zPoint_nonneg : 0 ≤ zPoint := by norm_num [zPoint]

theorem zPoint_lt_one : zPoint < 1 := by norm_num [zPoint]

theorem coeffA_nonneg (ε : ℕ → Bool) (j : ℕ) : 0 ≤ coeffA ε j :=
  pow_nonneg (by norm_num [qBase]) _

theorem coeffA_le_one (ε : ℕ → Bool) (j : ℕ) : coeffA ε j ≤ 1 :=
  pow_le_one₀ (by norm_num [qBase]) (by norm_num [qBase])

theorem geom_le (n : ℕ) : ∑ i ∈ Finset.range n, zPoint ^ i ≤ 243 / 115 := by
  have h := geom_sum_mul_neg zPoint n
  have hz : 0 ≤ zPoint ^ n := pow_nonneg zPoint_nonneg n
  have h1 : (1 : ℚ) - zPoint = 115 / 243 := by norm_num [zPoint]
  rw [h1] at h
  linarith

theorem truncVal_bounds (ε : ℕ → Bool) (k : ℕ) : ∀ L : ℕ,
    0 ≤ truncVal ε L k ∧ truncVal ε L k ≤ zPoint ^ k * (243 / 115) := by
  induction k with
  | zero =>
    intro L
    have hz : ∀ m, 0 ≤ zPoint ^ m := fun m => pow_nonneg zPoint_nonneg m
    refine ⟨Finset.sum_nonneg fun m _ => ?_, ?_⟩
    · split_ifs
      · exact mul_nonneg (coeffA_nonneg ε _) (hz m)
      · simp
    · refine le_trans (Finset.sum_le_sum fun m _ => ?_) (by simpa using geom_le L)
      split_ifs
      · exact mul_le_of_le_one_left (hz m) (coeffA_le_one ε _)
      · simpa using hz m
  | succ k ih =>
    intro L
    cases L with
    | zero =>
      simp only [Collatz.L4471.truncVal, Finset.range_zero, Finset.sum_empty, le_refl, true_and]
      exact mul_nonneg (pow_nonneg zPoint_nonneg _) (by norm_num)
    | succ L =>
      rw [Collatz.L4471.truncVal_succ]
      obtain ⟨h1, h2⟩ := ih L
      exact ⟨mul_nonneg zPoint_nonneg h1, by rw [pow_succ]; nlinarith [zPoint_nonneg]⟩

theorem abs_intRow_le {d : ℕ} (r : Fin (d + 1) → ℤ) (k : Fin (d + 1)) :
    |intRow r k| ≤ (supNorm r : ℚ) := by
  have h : (r k).natAbs ≤ supNorm r := Finset.le_sup (f := fun k => (r k).natAbs) (Finset.mem_univ k)
  have : |intRow r k| = ((r k).natAbs : ℚ) := by simp [intRow]
  rw [this]; exact_mod_cast h

theorem abs_eval_polyQ_le (M d : ℕ) (r : Fin (d + 1) → ℤ) :
    |(polyQ M d (intRow r)).eval zPoint| ≤ (supNorm r : ℚ) * (243 / 115) := by
  rw [eval_polyQ]
  have hq0 : 0 ≤ qBase := by norm_num [qBase]
  have hq1 : qBase ≤ 1 := by norm_num [qBase]
  calc |∑ k : Fin (d + 1), intRow r k * (qBase ^ ((k : ℕ) * M) * zPoint ^ (k : ℕ))|
      ≤ ∑ k : Fin (d + 1), |intRow r k * (qBase ^ ((k : ℕ) * M) * zPoint ^ (k : ℕ))| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ k : Fin (d + 1), (supNorm r : ℚ) * zPoint ^ (k : ℕ) := by
        refine Finset.sum_le_sum fun k _ => ?_
        rw [abs_mul, abs_of_nonneg (mul_nonneg (pow_nonneg hq0 _) (pow_nonneg zPoint_nonneg _))]
        refine mul_le_mul (abs_intRow_le r k) ?_ (mul_nonneg (pow_nonneg hq0 _) (pow_nonneg zPoint_nonneg _))
          (Nat.cast_nonneg _)
        exact mul_le_of_le_one_left (pow_nonneg zPoint_nonneg _) (pow_le_one₀ hq0 hq1)
    _ = (supNorm r : ℚ) * ∑ k ∈ Finset.range (d + 1), zPoint ^ k := by
        rw [← Finset.mul_sum, Fin.sum_univ_eq_sum_range (fun k => zPoint ^ k) (d + 1)]
    _ ≤ (supNorm r : ℚ) * (243 / 115) := mul_le_mul_of_nonneg_left (geom_le _) (by positivity)

theorem abs_eval_polyP_le (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) :
    |(polyP ε M d (intRow r)).eval zPoint| ≤ (supNorm r : ℚ) * (243 / 115) ^ 2 := by
  rw [eval_polyP]
  have hq0 : 0 ≤ qBase := by norm_num [qBase]
  have hq1 : qBase ≤ 1 := by norm_num [qBase]
  calc |∑ k : Fin (d + 1), intRow r k * (qBase ^ ((k : ℕ) * M) * truncVal ε (M + 1) k)|
      ≤ ∑ k : Fin (d + 1), |intRow r k * (qBase ^ ((k : ℕ) * M) * truncVal ε (M + 1) k)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ k : Fin (d + 1), (supNorm r : ℚ) * (zPoint ^ (k : ℕ) * (243 / 115)) := by
        refine Finset.sum_le_sum fun k _ => ?_
        obtain ⟨h1, h2⟩ := truncVal_bounds ε k (M + 1)
        rw [abs_mul, abs_of_nonneg (mul_nonneg (pow_nonneg hq0 _) h1)]
        refine mul_le_mul (abs_intRow_le r k) ?_ (mul_nonneg (pow_nonneg hq0 _) h1) (Nat.cast_nonneg _)
        exact le_trans (mul_le_of_le_one_left h1 (pow_le_one₀ hq0 hq1)) h2
    _ = (supNorm r : ℚ) * (243 / 115) * ∑ k ∈ Finset.range (d + 1), zPoint ^ k := by
        rw [Fin.sum_univ_eq_sum_range
          (fun k => (supNorm r : ℚ) * (zPoint ^ k * (243 / 115))) (d + 1), Finset.mul_sum]
        exact Finset.sum_congr rfl fun k _ => by ring
    _ ≤ (supNorm r : ℚ) * (243 / 115) * (243 / 115) :=
        mul_le_mul_of_nonneg_left (geom_le _) (by positivity)
    _ = (supNorm r : ℚ) * (243 / 115) ^ 2 := by ring

theorem height_le (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) :
    max |origA ε M d r| |origB M d r| ≤ 5 * (supNorm r : ℚ) * (3 : ℚ) ^ exponentE M d := by
  have h3 : (0 : ℚ) ≤ (3 : ℚ) ^ exponentE M d := by positivity
  have hS : (0 : ℚ) ≤ (supNorm r : ℚ) := by positivity
  refine max_le ?_ ?_
  · rw [origA, abs_mul, abs_of_nonneg h3, mul_comm]
    refine le_trans (mul_le_mul_of_nonneg_right (abs_eval_polyP_le ε M d r) h3) ?_
    nlinarith
  · rw [origB, abs_mul, abs_of_nonneg h3, mul_comm]
    refine le_trans (mul_le_mul_of_nonneg_right (abs_eval_polyQ_le M d r) h3) ?_
    nlinarith

/-! ### Two-adic norms of the building blocks -/

theorem norm_qBase : ‖(qBase : ℚ_[2])‖ = 1 / 8 := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero qBase_ne_zero,
    Collatz.L4471.padicValRat_qBase]
  norm_num

theorem padicValRat_zPoint : padicValRat 2 zPoint = 7 := by
  have h128 : padicValRat 2 (128 : ℚ) = 7 := by
    have : (128 : ℚ) = ((2 ^ 7 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.prime_pow]; rfl
  have h243 : padicValRat 2 (243 : ℚ) = 0 := by
    have : (243 : ℚ) = ((243 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
  rw [zPoint, padicValRat.div (by norm_num) (by norm_num), h128, h243]; rfl

theorem zPoint_ne_zero : zPoint ≠ 0 := by norm_num [zPoint]

theorem norm_zPoint : ‖(zPoint : ℚ_[2])‖ = 1 / 128 := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero zPoint_ne_zero, padicValRat_zPoint]
  norm_num

theorem norm_term_le (ε : ℕ → Bool) (M k m : ℕ) :
    ‖((qBase ^ (k * M) * (coeffA ε (m - k) * zPoint ^ m) : ℚ) : ℚ_[2])‖ ≤
      (1 / 2 : ℝ) ^ (3 * (k * M) + 3 * ((m - k) * (m - k - 1) / 2) + 7 * m) := by
  rw [coeffA]
  push_cast
  rw [norm_mul, norm_mul, norm_pow, norm_pow, norm_pow, norm_qBase, norm_zPoint]
  have h8 : (1 / 8 : ℝ) = (1 / 2) ^ 3 := by norm_num
  have h128 : (1 / 128 : ℝ) = (1 / 2) ^ 7 := by norm_num
  rw [h8, h128, ← pow_mul, ← pow_mul, ← pow_mul]
  have : (1 / 2 : ℝ) ^ (3 * ((m - k) * (m - k - 1) / 2 + prefixCount ε (m - k))) ≤
      (1 / 2 : ℝ) ^ (3 * ((m - k) * (m - k - 1) / 2)) :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
  calc (1 / 2 : ℝ) ^ (3 * (k * M)) * ((1 / 2) ^ (3 * ((m - k) * (m - k - 1) / 2 +
        prefixCount ε (m - k))) * (1 / 2) ^ (7 * m))
      ≤ (1 / 2 : ℝ) ^ (3 * (k * M)) * ((1 / 2) ^ (3 * ((m - k) * (m - k - 1) / 2)) *
        (1 / 2) ^ (7 * m)) := by gcongr
    _ = _ := by rw [← pow_add, ← pow_add, add_assoc]

theorem prec_le (n M d k m : ℕ) (hn : 1 ≤ n) (hdM : d ≤ M) (hk : k ≤ d) (hm : M + n + 1 ≤ m) :
    precisionV n M ≤ 3 * (k * M) + 3 * ((m - k) * (m - k - 1) / 2) + 7 * m := by
  obtain ⟨j, hj⟩ : ∃ j, m - k = j := ⟨_, rfl⟩
  rw [hj]
  have hev : 2 * (j * (j - 1) / 2) = j * (j - 1) :=
    Nat.two_mul_div_two_of_even (Nat.even_mul_pred_self j)
  have hV : 2 * precisionV n M ≤ 3 * M ^ 2 + 6 * M * n + 17 * M + 14 * n + 14 :=
    Nat.mul_div_le _ _
  have hjpos : 1 ≤ j := by omega
  have hmj : m = j + k := by omega
  suffices h : 3 * M ^ 2 + 6 * M * n + 17 * M + 14 * n + 14 ≤
      2 * (3 * (k * M) + 3 * (j * (j - 1) / 2) + 7 * m) by omega
  generalize j * (j - 1) / 2 = b at *
  have hjj : ((j * (j - 1) : ℕ) : ℤ) = (j : ℤ) * ((j : ℤ) - 1) := by
    push_cast [Nat.cast_sub hjpos]; ring
  have hb : (2 : ℤ) * b = (j : ℤ) * ((j : ℤ) - 1) := by rw [← hjj]; exact_mod_cast hev
  have hcons : (0 : ℤ) ≤ ((j : ℤ) - M) * ((j : ℤ) - M - 1) := by
    rcases le_or_gt j M with h | h
    · exact mul_nonneg_of_nonpos_of_nonpos (by linarith [(Nat.cast_le (α := ℤ)).mpr h])
        (by linarith [(Nat.cast_le (α := ℤ)).mpr h])
    · exact mul_nonneg (by linarith [(Nat.cast_le (α := ℤ)).mpr h]) (by
        have : (M : ℤ) + 1 ≤ j := by exact_mod_cast h
        linarith)
  subst hmj
  zify at *
  have hpm : (0 : ℤ) ≤ (M : ℤ) * ((j : ℤ) + k - (M + n + 1)) :=
    mul_nonneg (Nat.cast_nonneg _) (by linarith)
  nlinarith

/-! ### The two-adic tail -/

/-- `c_m z^m`, the `m`-th term of `Q(z) F_2(z)` as a Cauchy product. -/
noncomputable def uTerm (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) (m : ℕ) : ℚ_[2] :=
  ((PowerSeries.coeff m ((polyQ M d (intRow r) : PowerSeries ℚ) * seriesF ε) * zPoint ^ m : ℚ) :
    ℚ_[2])

/-- The `k`-th summand of `uTerm`. -/
noncomputable def wTerm (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) (k : Fin (d + 1))
    (m : ℕ) : ℚ_[2] :=
  ((r k : ℤ) : ℚ_[2]) *
    ((qBase ^ ((k : ℕ) * M) * ((if (k : ℕ) ≤ m then coeffA ε (m - k) else 0) * zPoint ^ m) : ℚ) :
      ℚ_[2])

theorem uTerm_eq (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) (m : ℕ) :
    uTerm ε M d r m = ∑ k : Fin (d + 1), wTerm ε M d r k m := by
  rw [uTerm, coeff_QF, Finset.sum_mul]
  push_cast
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [wTerm, intRow, basisCoeff]
  push_cast
  ring

theorem norm_uTerm_le (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) (m B : ℕ)
    (h : ∀ k, k ≤ d → k ≤ m → B ≤ 3 * (k * M) + 3 * ((m - k) * (m - k - 1) / 2) + 7 * m) :
    ‖uTerm ε M d r m‖ ≤ (1 / 2 : ℝ) ^ B := by
  rw [uTerm_eq]
  refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity) fun k _ => ?_
  rw [wTerm, norm_mul]
  by_cases hkm : (k : ℕ) ≤ m
  · simp only [ite_eq_left hkm]
    calc ‖((r k : ℤ) : ℚ_[2])‖ * _ ≤ 1 * (1 / 2 : ℝ) ^ B := by
          refine mul_le_mul (Padic.norm_int_le_one _) ?_ (norm_nonneg _) zero_le_one
          exact (norm_term_le ε M k m).trans
            (pow_le_pow_of_le_one (by norm_num) (by norm_num) (h k (by omega) hkm))
      _ = _ := one_mul _
  · simp only [ite_eq_right hkm]
    simp

/-- The `j`-th term of `F_2(z)`. -/
noncomputable def fTerm (ε : ℕ → Bool) (j : ℕ) : ℚ_[2] := ((coeffA ε j * zPoint ^ j : ℚ) : ℚ_[2])

theorem hasSum_F (ε : ℕ → Bool) : HasSum (fTerm ε) (twoAdicF ε) := by
  have hbound : ∀ j, ‖fTerm ε j‖ ≤ ((1 / 2 : ℝ) ^ 7) ^ j := fun j => by
    have h := norm_term_le ε 0 0 j
    simp only [zero_mul, pow_zero, one_mul, Nat.sub_zero] at h
    calc ‖fTerm ε j‖ ≤ (1 / 2 : ℝ) ^ (3 * 0 + 3 * (j * (j - 1) / 2) + 7 * j) := by
          simpa [fTerm] using h
      _ ≤ (1 / 2 : ℝ) ^ (7 * j) :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
      _ = ((1 / 2 : ℝ) ^ 7) ^ j := by rw [← pow_mul]
  have hs : Summable (fTerm ε) := by
    apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
    rw [tendsto_zero_iff_norm_tendsto_zero, Nat.cofinite_eq_atTop]
    exact squeeze_zero (fun j => norm_nonneg _) hbound
      (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num))
  exact hs.hasSum

theorem hasSum_wTerm (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) (k : Fin (d + 1)) :
    HasSum (wTerm ε M d r k) (((r k : ℤ) : ℚ_[2]) *
      ((qBase ^ ((k : ℕ) * M) * zPoint ^ (k : ℕ) : ℚ) : ℚ_[2]) * twoAdicF ε) := by
  set c : ℚ_[2] := ((r k : ℤ) : ℚ_[2]) * ((qBase ^ ((k : ℕ) * M) * zPoint ^ (k : ℕ) : ℚ) : ℚ_[2])
    with hc
  have h1 : HasSum (fun j => c * fTerm ε j) (c * twoAdicF ε) := (hasSum_F ε).mul_left c
  have h2 : HasSum (fun j => wTerm ε M d r k (j + k)) (c * twoAdicF ε) := by
    convert h1 using 1
    funext j
    simp only [wTerm, fTerm, hc, ite_eq_left (Nat.le_add_left (k : ℕ) j), Nat.add_sub_cancel]
    push_cast
    ring
  have hzero : ∑ i ∈ Finset.range (k : ℕ), wTerm ε M d r k i = 0 := by
    refine Finset.sum_eq_zero fun i hi => ?_
    have : ¬ (k : ℕ) ≤ i := by have := Finset.mem_range.mp hi; omega
    simp [wTerm, ite_eq_right this]
  exact (hasSum_nat_add_iff' (k : ℕ)).mp (by rw [hzero, sub_zero]; exact h2)

theorem hasSum_uTerm (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) :
    HasSum (uTerm ε M d r) ((((polyQ M d (intRow r)).eval zPoint : ℚ) : ℚ_[2]) * twoAdicF ε) := by
  have h := hasSum_sum (s := Finset.univ) fun k _ => hasSum_wTerm ε M d r k
  have e1 : uTerm ε M d r = fun m => ∑ k : Fin (d + 1), wTerm ε M d r k m :=
    funext fun m => uTerm_eq ε M d r m
  rw [e1]
  convert h using 1
  rw [eval_polyQ, ← Finset.sum_mul]
  push_cast
  simp only [intRow]
  push_cast
  rfl

theorem eval_polyP_sum (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℚ) :
    (polyP ε M d r).eval zPoint = ∑ m ∈ Finset.range (M + 1),
      PowerSeries.coeff m ((polyQ M d r : PowerSeries ℚ) * seriesF ε) * zPoint ^ m := by
  rw [polyP, Polynomial.eval_eq_sum_range' (PowerSeries.natDegree_trunc_lt _ _)]
  simp_rw [PowerSeries.coeff_trunc]
  exact Finset.sum_congr rfl fun m hm => by rw [ite_eq_left (Finset.mem_range.mp hm)]

theorem eval_polyP_sum_ell (ε : ℕ → Bool) (n M d : ℕ) (r : Fin (d + 1) → ℤ)
    (hr : intRow r ∈ kernelSet ε n M d) :
    (polyP ε M d (intRow r)).eval zPoint = ∑ m ∈ Finset.range (M + n + 1),
      PowerSeries.coeff m ((polyQ M d (intRow r) : PowerSeries ℚ) * seriesF ε) * zPoint ^ m := by
  rw [eval_polyP_sum]
  refine Finset.sum_subset (Finset.range_subset_range.mpr (by omega)) fun m hm hm' => ?_
  have h1 := Finset.mem_range.mp hm
  have h2 : ¬ m < M + 1 := fun h => hm' (Finset.mem_range.mpr h)
  have h := hr (m - M) (by omega) (by omega)
  rw [show M + (m - M) = m by omega] at h
  rw [h, zero_mul]

theorem norm_three_pow_le (E : ℕ) : ‖((3 : ℚ_[2]) ^ E)‖ ≤ 1 := by
  have : ((3 : ℚ_[2]) ^ E) = (((3 ^ E : ℤ)) : ℚ_[2]) := by push_cast; rfl
  rw [this]; exact Padic.norm_int_le_one _

theorem tail_bound (ε : ℕ → Bool) (n M d : ℕ) (hn : 1 ≤ n) (hdM : d ≤ M)
    (r : Fin (d + 1) → ℤ) (hr : intRow r ∈ kernelSet ε n M d) :
    ‖((origB M d r : ℚ) : ℚ_[2]) * twoAdicF ε - ((origA ε M d r : ℚ) : ℚ_[2])‖ ≤
      ((2 : ℝ) ^ precisionV n M)⁻¹ := by
  have hsum := hasSum_uTerm ε M d r
  have hsplit := hsum.summable.sum_add_tsum_nat_add (M + n + 1)
  rw [hsum.tsum_eq] at hsplit
  have hP : (((polyP ε M d (intRow r)).eval zPoint : ℚ) : ℚ_[2]) =
      ∑ i ∈ Finset.range (M + n + 1), uTerm ε M d r i := by
    rw [eval_polyP_sum_ell ε n M d r hr]
    simp only [uTerm]
    push_cast
    rfl
  have hdiff : (((polyQ M d (intRow r)).eval zPoint : ℚ) : ℚ_[2]) * twoAdicF ε -
      (((polyP ε M d (intRow r)).eval zPoint : ℚ) : ℚ_[2]) =
      ∑' i, uTerm ε M d r (i + (M + n + 1)) := by
    rw [hP, ← hsplit]; ring
  have htail : ‖∑' i, uTerm ε M d r (i + (M + n + 1))‖ ≤ (1 / 2 : ℝ) ^ precisionV n M := by
    refine IsUltrametricDist.norm_tsum_le_of_forall_le fun i => ?_
    exact norm_uTerm_le ε M d r _ _ fun k hk _ => prec_le n M d k _ hn hdM hk (by omega)
  have hAB : ((origB M d r : ℚ) : ℚ_[2]) * twoAdicF ε - ((origA ε M d r : ℚ) : ℚ_[2]) =
      (3 : ℚ_[2]) ^ exponentE M d * ((((polyQ M d (intRow r)).eval zPoint : ℚ) : ℚ_[2]) *
        twoAdicF ε - (((polyP ε M d (intRow r)).eval zPoint : ℚ) : ℚ_[2])) := by
    simp only [origA, origB]
    push_cast
    ring
  rw [hAB, hdiff, norm_mul, one_div, inv_pow] at *
  calc ‖(3 : ℚ_[2]) ^ exponentE M d‖ * ‖∑' i, uTerm ε M d r (i + (M + n + 1))‖
      ≤ 1 * ((2 : ℝ) ^ precisionV n M)⁻¹ :=
        mul_le_mul (norm_three_pow_le _) htail (norm_nonneg _) zero_le_one
    _ = _ := one_mul _

theorem original_pair (ε : ℕ → Bool) : originalPair ε := by
  intro n M d hn hd hM r hr
  exact ⟨origA_int ε M d hM r, origB_int M d hM r, height_le ε M d r,
    tail_bound ε n M d hn hM r hr⟩

/-! ### Excluding a rational value of `F_2(z)` -/

theorem pair_relation (ε : ℕ → Bool) (n M d : ℕ) (hn : 1 ≤ n) (hdM : d ≤ M)
    (r : Fin (d + 1) → ℤ) (hr : intRow r ∈ kernelSet ε n M d) (x : ℚ)
    (hx : twoAdicF ε = (x : ℚ_[2]))
    (s : ℕ) (hs : x.num.natAbs + x.den ≤ s)
    (hsur : max |origA ε M d r| |origB M d r| * (2 : ℚ) ^ s ≤ (2 : ℚ) ^ precisionV n M) :
    (x.den : ℚ) * origA ε M d r - x.num * origB M d r = 0 := by
  obtain ⟨a, ha⟩ := origA_int ε M d hdM r
  obtain ⟨b, hb⟩ := origB_int M d hdM r
  by_contra hne
  set W : ℤ := x.den * a - x.num * b with hWdef
  have hW : (W : ℚ) = (x.den : ℚ) * origA ε M d r - x.num * origB M d r := by
    rw [← ha, ← hb, hWdef]; push_cast; ring
  have hW0 : W ≠ 0 := by
    intro h; apply hne; rw [← hW, h]; simp
  have htail := tail_bound ε n M d hn hdM r hr
  rw [hx, ← ha, ← hb] at htail
  have hxd : (x : ℚ_[2]) * (x.den : ℚ_[2]) = (x.num : ℚ_[2]) := by
    exact_mod_cast Rat.mul_den_eq_num x
  have hWp : (W : ℚ_[2]) = -((x.den : ℚ_[2]) * (((b : ℚ) : ℚ_[2]) * (x : ℚ_[2]) -
      ((a : ℚ) : ℚ_[2]))) := by
    rw [hWdef]
    push_cast
    linear_combination (b : ℚ_[2]) * hxd
  have hden : ‖(x.den : ℚ_[2])‖ ≤ 1 := by
    have := Padic.norm_int_le_one (p := 2) (x.den : ℤ)
    simpa using this
  have hnormW : ‖(W : ℚ_[2])‖ ≤ ((2 : ℕ) : ℝ) ^ (-(precisionV n M : ℕ) : ℤ) := by
    rw [hWp, norm_neg, norm_mul]
    calc ‖(x.den : ℚ_[2])‖ * _ ≤ 1 * ((2 : ℝ) ^ precisionV n M)⁻¹ :=
          mul_le_mul hden htail (norm_nonneg _) zero_le_one
      _ = _ := by simp [zpow_neg]
  have hdvd := (Padic.norm_int_le_pow_iff_dvd (p := 2) W (precisionV n M)).mp hnormW
  have hle : ((2 : ℤ) ^ precisionV n M : ℤ) ≤ |W| :=
    Int.le_of_dvd (abs_pos.mpr hW0) ((dvd_abs _ _).mpr hdvd)
  have hleQ : (2 : ℚ) ^ precisionV n M ≤ |(W : ℚ)| := by
    have := (Int.cast_le (R := ℚ)).mpr hle
    push_cast at this
    exact this
  have hH : |(W : ℚ)| ≤ ((x.den : ℚ) + |(x.num : ℚ)|) * max |origA ε M d r| |origB M d r| := by
    rw [hW]
    refine (abs_sub _ _).trans ?_
    rw [abs_mul, abs_mul, Nat.abs_cast, add_mul]
    exact add_le_add (mul_le_mul_of_nonneg_left (le_max_left _ _) (Nat.cast_nonneg _))
      (mul_le_mul_of_nonneg_left (le_max_right _ _) (abs_nonneg _))
  have hpos : 0 < max |origA ε M d r| |origB M d r| := by
    by_contra h0
    have h0' : max |origA ε M d r| |origB M d r| ≤ 0 := not_lt.mp h0
    have : max |origA ε M d r| |origB M d r| * (2 : ℚ) ^ s ≤ 0 :=
      mul_nonpos_of_nonpos_of_nonneg h0' (by positivity)
    have h2 : (0 : ℚ) < (2 : ℚ) ^ precisionV n M := by positivity
    have h3 : |(W : ℚ)| ≤ 0 := hH.trans (mul_nonpos_of_nonneg_of_nonpos (by positivity) h0')
    linarith
  have hcast : ((x.den : ℚ) + |(x.num : ℚ)|) = ((x.num.natAbs + x.den : ℕ) : ℚ) := by
    push_cast; rw [Nat.cast_natAbs, Int.cast_abs]; ring
  have h1 : max |origA ε M d r| |origB M d r| * (2 : ℚ) ^ s ≤
      ((x.num.natAbs + x.den : ℕ) : ℚ) * max |origA ε M d r| |origB M d r| := by
    rw [← hcast]; linarith
  have h2 : (2 : ℚ) ^ s ≤ ((x.num.natAbs + x.den : ℕ) : ℚ) := by
    nlinarith
  have h3 : ((x.num.natAbs + x.den : ℕ) : ℚ) < (2 : ℚ) ^ s := by
    have := Nat.lt_two_pow_self (n := s)
    have h4 : x.num.natAbs + x.den < 2 ^ s := lt_of_le_of_lt hs this
    exact_mod_cast h4
  linarith

theorem rational_exclusion (ε : ℕ → Bool) : rationalExclusion ε := by
  intro nn Mo dd hcons _hcof rows hker hspan hsur x hx
  obtain ⟨i, hi⟩ := (hsur (x.num.natAbs + x.den)).exists
  have key : ∀ r ∈ rows i, (x.den : ℚ) * origA ε (Mo i) (dd i) r -
      x.num * origB (Mo i) (dd i) r = 0 := fun r hr =>
    pair_relation ε (nn i) (Mo i) (dd i) (hcons i).1 (hcons i).2.2 r (hker i r hr) x hx
      (x.num.natAbs + x.den) le_rfl (hi r hr)
  set φ : ℚ × ℚ →ₗ[ℚ] ℚ := (x.den : ℚ) • LinearMap.fst ℚ ℚ ℚ - (x.num : ℚ) • LinearMap.snd ℚ ℚ ℚ
    with hφ
  have hle : Submodule.span ℚ ((fun r => (origA ε (Mo i) (dd i) r, origB (Mo i) (dd i) r)) ''
      ((rows i : Finset _) : Set (Fin (dd i + 1) → ℤ))) ≤ LinearMap.ker φ := by
    rw [Submodule.span_le]
    rintro _ ⟨r, hr, rfl⟩
    simpa [hφ] using key r hr
  rw [hspan i, top_le_iff] at hle
  have h := LinearMap.congr_fun (LinearMap.ker_eq_top.mp hle) ((1 : ℚ), (0 : ℚ))
  simp [hφ] at h

theorem claim : statement := fun ε =>
  ⟨kernel_dim ε, eval_rank ε, original_pair ε, rational_exclusion ε⟩

end Collatz.L9978
