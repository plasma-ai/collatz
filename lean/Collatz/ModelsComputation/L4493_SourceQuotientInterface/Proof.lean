/-
Collatz/ModelsComputation/L4493_SourceQuotientInterface/Proof.lean -- proof of
claim L4493.

Wiki claim: wiki/theory/models_computation/burst_compression/L4493_source_quotient_interface
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Exponent calculus: `a_(M+h) = q^(κ + M h + u_h)` (`coeffA_zpow`), so the
  coefficient of `X^(M+i)` in `Q_r F` is `q^(κ + M i) m_i(r)`
  (`coeff_QF_row`); the truncation `P_r(z)` is the sum of the rows
  `m ≤ M` (`eval_polyP_rows`).
* Rank: the gap rows are independent (`rows_independent`: a relation
  reverses to a polynomial of degree `≤ n-1` whose product with `F` has
  `2n+1` consecutive zeros, contradicting the zero-block lemma of claim
  L4471), so `Λ` is the ℤ-lattice of the rational kernel of rank `n+1`
  (`finrank_int_lattice`, `latticeRank_proof`). A dependence of the two
  evaluation functionals on that kernel gives a nonzero polynomial of
  degree `≤ n` with `2n` zeros (`coeff_U_F`), again forbidden, so the pair
  has rank two (`pairRank_proof`).
* Root division: `b q^M z = a`, so `Q_r(z) = 0` forces `(bX-a) | r`
  (Gauss's lemma, `pairZero_to_factor`), and the identities
  `m_i(r) = b m_(i-1)(s) - a m_i(s)` and
  `P_r(z) = -a z^M q^κ m_0(s)` (`rowVal_prime`, `eval_polyP_prime`) give
  both inclusions of `pairZeroFactor_proof`; the coefficient relation
  `r_(j+1) = b s_j - a s_(j+1)` gives `divisionDescends_proof`.
* Paid vector: claim L4476's short relation, evaluated at `8/9` and scaled
  by `9^(n²)`, is a nonzero paid vector of `Λ` (`exists_short_lattice`);
  repeated division by `bX-a` (strong induction on the degree) reaches one
  with nonzero pair (`paidPairExists_proof`).
* Integral source: `A_r`, `B_r` are integers (`pairA_int`, `pairB_int`) of
  size `< 5 R_n 3^E`; for `F(z) = w` the two-adic tail sum
  `B_r F(z) - A_r = ∑_(i ≥ 1) z^(M+i) q^(κ+Mi) m_i(r)` has every term of
  norm `≤ 2^(-V)` (`tau_norm_le`, `D_norm_le`), so `2^V` divides
  `A_r - w B_r`, which is below `2^V` for large `n` (`big_n_bound`), hence
  zero (`integerSource_proof`).
* Head test: the first live head row dominates `P_r(z)` three-adically
  (`Wt_norm_lt`, `P_decomp`), moving one row earlier raising every term by
  at least `μ` (`Dj_gap`, `F2`); with `Q_r(z)` bounded by its largest term
  the ratio has negative valuation (`headTest_proof`).
-/
import Collatz.ModelsComputation.L4493_SourceQuotientInterface.Statement
import Collatz.ModelsComputation.L4471_RectangularEvaluationRank.Proof
import Collatz.ModelsComputation.L4476_ShortPolynomialRelation.Proof

namespace Collatz.L4493

open Polynomial
open Collatz.L4471 (qBase zPoint prefixCount coeffA seriesF qBase_ne_zero coeffA_ne_zero
  zero_block coeff_mono_mul coeff_sum_mul coeff_trailing_ne_zero polyGamma polyGamma_eq_zero
  natDegree_polyGamma coeff_Gamma_F truncVal truncVal_step prefixCount_succ)

/-! ### Arithmetic of the exponents -/

theorem int_half (h : ℤ) : 2 * (h * (h - 1) / 2) = h * (h - 1) :=
  Int.mul_ediv_cancel' (Int.even_mul_pred_self h).two_dvd

theorem nat_tri_cast (j : ℕ) : ((j * (j - 1) / 2 : ℕ) : ℤ) = (j : ℤ) * ((j : ℤ) - 1) / 2 := by
  rcases j with _ | j
  · simp
  · rw [Int.natCast_div]
    push_cast
    simp

/-- `κ = M(M-1)/2 + C_M`. -/
def kap (ε : ℕ → Bool) (n : ℕ) : ℤ :=
  (bigM n : ℤ) * ((bigM n : ℤ) - 1) / 2 + (prefixCount ε (bigM n) : ℤ)

theorem coeffA_zpow (ε : ℕ → Bool) (n : ℕ) (h : ℤ) (hh : 0 ≤ (bigM n : ℤ) + h) :
    coeffA ε ((bigM n : ℤ) + h).toNat = qBase ^ (kap ε n + (bigM n : ℤ) * h + shiftExp ε n h) := by
  set j := ((bigM n : ℤ) + h).toNat with hjdef
  have hj : (j : ℤ) = (bigM n : ℤ) + h := Int.toNat_of_nonneg hh
  rw [coeffA, ← zpow_natCast]
  congr 1
  rw [Nat.cast_add, nat_tri_cast, hj]
  have h1 := int_half ((bigM n : ℤ) + h)
  have h2 := int_half (bigM n : ℤ)
  have h3 := int_half h
  simp only [kap, shiftExp, ← hjdef]
  nlinarith

theorem coeff_QF (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (t : ℕ) :
    PowerSeries.coeff t ((polyQ n r : PowerSeries ℚ) * seriesF ε) =
      ∑ k : Fin (2 * n + 1), (r k : ℚ) * qBase ^ ((k : ℕ) * bigM n) *
        (if (k : ℕ) ≤ t then coeffA ε (t - k) else 0) := by
  rw [polyQ, coeff_sum_mul]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [coeff_mono_mul]

theorem coeff_QF_row (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℤ)
    (hi : 2 * (n : ℤ) ≤ (bigM n : ℤ) + i) :
    PowerSeries.coeff ((bigM n : ℤ) + i).toNat ((polyQ n r : PowerSeries ℚ) * seriesF ε) =
      qBase ^ (kap ε n + (bigM n : ℤ) * i) * rowVal ε n r i := by
  rw [coeff_QF, rowVal, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hk := k.isLt
  have hkt : (k : ℕ) ≤ ((bigM n : ℤ) + i).toNat := by omega
  have hnn : 0 ≤ (bigM n : ℤ) + (i - (k : ℕ)) := by omega
  have hidx : ((bigM n : ℤ) + i).toNat - (k : ℕ) = ((bigM n : ℤ) + (i - (k : ℕ))).toNat := by omega
  rw [ite_eq_left hkt, hidx, coeffA_zpow ε n _ hnn]
  have key : qBase ^ (((k : ℕ) * bigM n : ℕ) : ℤ) *
      qBase ^ (kap ε n + (bigM n : ℤ) * (i - (k : ℕ)) + shiftExp ε n (i - (k : ℕ))) =
      qBase ^ (kap ε n + (bigM n : ℤ) * i) * qBase ^ shiftExp ε n (i - (k : ℕ)) := by
    rw [← zpow_add₀ qBase_ne_zero, ← zpow_add₀ qBase_ne_zero]
    congr 1
    push_cast
    ring
  rw [← zpow_natCast, mul_assoc, key]
  ring


/-! ### The rank of the lattice -/

/-- The rational matrix of the gap rows: row `i` is the row `m_(i+1)`. -/
noncomputable def rowMat (ε : ℕ → Bool) (n : ℕ) : Matrix (Fin n) (Fin (2 * n + 1)) ℚ :=
  fun i k => qBase ^ shiftExp ε n (((i : ℕ) : ℤ) + 1 - ((k : ℕ) : ℤ))

theorem rowMat_mulVec (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : Fin n) :
    (rowMat ε n).mulVec (fun k => (r k : ℚ)) i = rowVal ε n r (((i : ℕ) : ℤ) + 1) := by
  simp only [Matrix.mulVec, dotProduct, rowMat, rowVal]
  exact Finset.sum_congr rfl fun k _ => mul_comm _ _

theorem mem_latticeSet (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    r ∈ latticeSet ε n ↔ (rowMat ε n).mulVec (fun k => (r k : ℚ)) = 0 := by
  constructor
  · intro h
    funext i
    rw [rowMat_mulVec, Pi.zero_apply]
    have := h ((i : ℕ) + 1) (by omega) (by have := i.isLt; omega)
    simpa using this
  · intro h i hi1 hin
    have := congrFun h ⟨i - 1, by omega⟩
    rw [rowMat_mulVec, Pi.zero_apply] at this
    have e : (((i - 1 : ℕ) : ℤ) + 1) = (i : ℤ) := by omega
    simpa [e] using this

/-- The twist `γ'_i = γ_i q^(-M(i+1))` of a row relation. -/
noncomputable def twist (n : ℕ) (γ : Fin n → ℚ) : Fin n → ℚ :=
  fun i => γ i * qBase ^ (-((bigM n : ℤ) * (((i : ℕ) : ℤ) + 1)))

theorem twist_sum (ε : ℕ → Bool) (n : ℕ) (γ : Fin n → ℚ) (k : ℕ) (hk : k ≤ 2 * n) :
    ∑ i : Fin n, twist n γ i * coeffA ε (bigM n + 1 + i - k) =
      qBase ^ (kap ε n - (bigM n : ℤ) * (k : ℤ)) *
        ∑ i : Fin n, γ i * qBase ^ shiftExp ε n (((i : ℕ) : ℤ) + 1 - (k : ℤ)) := by
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hi := i.isLt
  have hM : bigM n = 18 * n := rfl
  have hnn : 0 ≤ (bigM n : ℤ) + (((i : ℕ) : ℤ) + 1 - (k : ℤ)) := by omega
  have hidx : bigM n + 1 + (i : ℕ) - k =
      ((bigM n : ℤ) + (((i : ℕ) : ℤ) + 1 - (k : ℤ))).toNat := by omega
  rw [hidx, coeffA_zpow ε n _ hnn, twist]
  have key : qBase ^ (-((bigM n : ℤ) * (((i : ℕ) : ℤ) + 1))) *
      qBase ^ (kap ε n + (bigM n : ℤ) * (((i : ℕ) : ℤ) + 1 - (k : ℤ)) +
        shiftExp ε n (((i : ℕ) : ℤ) + 1 - (k : ℤ))) =
      qBase ^ (kap ε n - (bigM n : ℤ) * (k : ℤ)) *
        qBase ^ shiftExp ε n (((i : ℕ) : ℤ) + 1 - (k : ℤ)) := by
    rw [← zpow_add₀ qBase_ne_zero, ← zpow_add₀ qBase_ne_zero]
    congr 1
    ring
  calc γ i * qBase ^ (-((bigM n : ℤ) * (((i : ℕ) : ℤ) + 1))) *
        qBase ^ (kap ε n + (bigM n : ℤ) * (((i : ℕ) : ℤ) + 1 - (k : ℤ)) +
        shiftExp ε n (((i : ℕ) : ℤ) + 1 - (k : ℤ))) =
      γ i * (qBase ^ (-((bigM n : ℤ) * (((i : ℕ) : ℤ) + 1))) * qBase ^ (kap ε n +
        (bigM n : ℤ) * (((i : ℕ) : ℤ) + 1 - (k : ℤ)) +
        shiftExp ε n (((i : ℕ) : ℤ) + 1 - (k : ℤ)))) := by ring
    _ = _ := by rw [key]; ring

theorem twist_eq_zero (n : ℕ) (γ : Fin n → ℚ) (h : twist n γ = 0) : γ = 0 := by
  funext i
  have := congrFun h i
  simp only [twist, Pi.zero_apply] at this
  exact (mul_eq_zero.mp this).resolve_right (zpow_ne_zero _ qBase_ne_zero)

/-- The rows of the gap equations are independent: a relation `γ` reverses to
a polynomial of degree `≤ n-1` whose product with `F` has `2n+1` zeros at
`M-n, …, M+n`. -/
theorem rows_independent (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (γ : Fin n → ℚ)
    (h : ∀ k : ℕ, k ≤ 2 * n →
      ∑ i : Fin n, γ i * qBase ^ shiftExp ε n (((i : ℕ) : ℤ) + 1 - (k : ℤ)) = 0) : γ = 0 := by
  by_contra hγ
  have hγ'0 : twist n γ ≠ 0 := fun h0 => hγ (twist_eq_zero n γ h0)
  have hΓ : polyGamma n (twist n γ) ≠ 0 := fun h0 => hγ'0 (polyGamma_eq_zero n _ h0)
  have hM : bigM n = 18 * n := rfl
  have htr : (polyGamma n (twist n γ)).natTrailingDegree < bigM n - n :=
    lt_of_le_of_lt ((Polynomial.natTrailingDegree_le_natDegree _).trans
      (natDegree_polyGamma n _)) (by omega)
  obtain ⟨j, hj, hne⟩ := zero_block ε (n - 1) _ hΓ (natDegree_polyGamma n _) (bigM n - n) _ htr
    (coeff_trailing_ne_zero ε _ hΓ)
  apply hne
  rw [coeff_Gamma_F ε n _ _ (by omega)]
  have e1 : ∑ i : Fin n, twist n γ i * coeffA ε (bigM n - n + j + 1 + i - n) =
      ∑ i : Fin n, twist n γ i * coeffA ε (bigM n + 1 + i - (2 * n - j)) :=
    Finset.sum_congr rfl fun i _ => by rw [show bigM n - n + j + 1 + (i : ℕ) - n =
      bigM n + 1 + i - (2 * n - j) by omega]
  rw [e1, twist_sum ε n γ _ (by omega), h _ (by omega), mul_zero]

theorem rowMat_rank (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) : (rowMat ε n).rank = n := by
  rw [← Matrix.rank_transpose]
  have hinj : Function.Injective (rowMat ε n).transpose.mulVecLin := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro γ hγ
    apply rows_independent ε n hn γ
    intro k hk
    have h1 := congrFun hγ ⟨k, by omega⟩
    simpa only [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, Matrix.transpose_apply,
      rowMat, Pi.zero_apply, mul_comm] using h1
  unfold Matrix.rank
  rw [LinearMap.finrank_range_of_inj hinj, Module.finrank_fin_fun]

theorem finrank_ker_rowMat (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) :
    Module.finrank ℚ (LinearMap.ker (rowMat ε n).mulVecLin) = n + 1 := by
  have h1 := LinearMap.finrank_range_add_finrank_ker (rowMat ε n).mulVecLin
  rw [Module.finrank_fin_fun] at h1
  have h2 := rowMat_rank ε n hn
  unfold Matrix.rank at h2
  omega

/-- The rank of an integral lattice cut out by a rational subspace. -/
theorem finrank_int_lattice {N : ℕ} (Kq : Submodule ℚ (Fin N → ℚ))
    (L : Submodule ℤ (Fin N → ℤ))
    (hL : ∀ v : Fin N → ℤ, v ∈ L ↔ (fun k => (v k : ℚ)) ∈ Kq) :
    Module.finrank ℤ L = Module.finrank ℚ Kq := by
  set castL : (Fin N → ℤ) →ₗ[ℤ] (Fin N → ℚ) :=
    LinearMap.compLeft (Algebra.linearMap ℤ ℚ) (Fin N) with hcast
  have hcastapp : ∀ v k, castL v k = (v k : ℚ) := by
    intro v k; simp [hcast]
  have hcastinj : Function.Injective castL := by
    intro v w hvw
    funext k
    have := congrFun hvw k
    rw [hcastapp, hcastapp] at this
    exact_mod_cast this
  set b := Module.finBasis ℤ L with hb
  set v : Fin (Module.finrank ℤ L) → (Fin N → ℚ) := fun i => castL (b i : Fin N → ℤ) with hv
  have hli : LinearIndependent ℤ v := by
    have h1 : LinearIndependent ℤ (fun i => (b i : Fin N → ℤ)) :=
      b.linearIndependent.map' L.subtype (LinearMap.ker_eq_bot.mpr Subtype.val_injective)
    exact h1.map' castL (LinearMap.ker_eq_bot.mpr hcastinj)
  have hliq : LinearIndependent ℚ v := (LinearIndependent.iff_fractionRing ℤ ℚ).mp hli
  have hmem : ∀ i, v i ∈ Kq := by
    intro i
    have := (hL _).mp (b i).2
    have e : castL (b i : Fin N → ℤ) = fun k => ((b i : Fin N → ℤ) k : ℚ) :=
      funext (hcastapp _)
    show castL (b i : Fin N → ℤ) ∈ Kq
    rw [e]
    exact this
  have hle1 : Module.finrank ℤ L ≤ Module.finrank ℚ Kq := by
    have hli' : LinearIndependent ℚ (fun i => (⟨v i, hmem i⟩ : Kq)) :=
      LinearIndependent.of_comp Kq.subtype hliq
    simpa using hli'.fintype_card_le_finrank
  have hle2 : Module.finrank ℚ Kq ≤ Module.finrank ℤ L := by
    have hsub : Kq ≤ Submodule.span ℚ (Set.range v) := by
      intro x hx
      set c : ℕ := ∏ k, (x k).den with hc
      have hcpos : 0 < c := Finset.prod_pos fun k _ => (x k).den_pos
      have hcd : ∀ k, (x k).den ∣ c := fun k => Finset.dvd_prod_of_mem _ (Finset.mem_univ k)
      set y : Fin N → ℤ := fun k => (x k).num * ((c / (x k).den : ℕ) : ℤ) with hy
      have hyx : ∀ k, (y k : ℚ) = (c : ℚ) * x k := by
        intro k
        obtain ⟨m, hm⟩ := hcd k
        have hden : ((x k).den : ℚ) ≠ 0 := by exact_mod_cast (x k).den_nz
        have hcm : c / (x k).den = m := by
          rw [hm]; exact Nat.mul_div_cancel_left _ (x k).den_pos
        simp only [hy, hcm]
        have hcq : (c : ℚ) = ((x k).den : ℚ) * (m : ℚ) := by exact_mod_cast hm
        have hxk := Rat.mul_den_eq_num (x k)
        rw [hcq]
        push_cast
        rw [← hxk]
        ring
      have hyL : y ∈ L := by
        rw [hL]
        have : (fun k => (y k : ℚ)) = (c : ℚ) • x := by
          funext k; simp [hyx]
        rw [this]
        exact Kq.smul_mem _ hx
      have hrepr := b.sum_repr (⟨y, hyL⟩ : L)
      have hcy : castL y = ∑ i, (b.repr ⟨y, hyL⟩ i) • v i := by
        have := congrArg (fun z : L => castL (z : Fin N → ℤ)) hrepr
        simp only [map_sum, Submodule.coe_sum, map_smul, Submodule.coe_smul] at this
        exact this.symm
      have hx' : x = ((c : ℚ)⁻¹) • castL y := by
        funext k
        rw [Pi.smul_apply, hcastapp, hyx, smul_eq_mul, ← mul_assoc,
          inv_mul_cancel₀ (by exact_mod_cast hcpos.ne'), one_mul]
      rw [hx', hcy]
      refine Submodule.smul_mem _ _ (Submodule.sum_mem _ fun i _ => ?_)
      exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩)
    calc Module.finrank ℚ Kq ≤ Module.finrank ℚ (Submodule.span ℚ (Set.range v)) :=
          Submodule.finrank_mono hsub
      _ ≤ Fintype.card (Fin (Module.finrank ℤ L)) := finrank_range_le_card v
      _ = Module.finrank ℤ L := Fintype.card_fin _
  omega

theorem latticeRank_proof (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) : latticeRank ε n := by
  set castL : (Fin (2 * n + 1) → ℤ) →ₗ[ℤ] (Fin (2 * n + 1) → ℚ) :=
    LinearMap.compLeft (Algebra.linearMap ℤ ℚ) (Fin (2 * n + 1)) with hcast
  set f : (Fin (2 * n + 1) → ℤ) →ₗ[ℤ] (Fin n → ℚ) :=
    ((rowMat ε n).mulVecLin.restrictScalars ℤ).comp castL with hf
  refine ⟨LinearMap.ker f, ?_, ?_⟩
  · ext r
    simp only [SetLike.mem_coe, LinearMap.mem_ker, hf, LinearMap.comp_apply,
      LinearMap.coe_restrictScalars, Matrix.mulVecLin_apply, mem_latticeSet]
    have : castL r = fun k => (r k : ℚ) := by funext k; simp [hcast]
    rw [this]
  · rw [finrank_int_lattice (LinearMap.ker (rowMat ε n).mulVecLin) (LinearMap.ker f), 
      finrank_ker_rowMat ε n hn]
    intro v
    simp only [LinearMap.mem_ker, hf, LinearMap.comp_apply, LinearMap.coe_restrictScalars,
      Matrix.mulVecLin_apply]
    have : castL v = fun k => (v k : ℚ) := by funext k; simp [hcast]
    rw [this]


/-! ### The two evaluation functionals -/

theorem eval_polyQ (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    (polyQ n r).eval zPoint =
      ∑ k : Fin (2 * n + 1), (r k : ℚ) * (qBase ^ ((k : ℕ) * bigM n) * zPoint ^ (k : ℕ)) := by
  rw [polyQ, Polynomial.eval_finsetSum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X]; ring

theorem eval_polyP (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    (polyP ε n r).eval zPoint =
      ∑ k : Fin (2 * n + 1), (r k : ℚ) *
        (qBase ^ ((k : ℕ) * bigM n) * truncVal ε (bigM n + 1) k) := by
  rw [polyP, Polynomial.eval_eq_sum_range' (PowerSeries.natDegree_trunc_lt _ _)]
  simp_rw [PowerSeries.coeff_trunc]
  rw [Finset.sum_congr rfl fun m hm => by rw [ite_eq_left (Finset.mem_range.mp hm)]]
  simp_rw [coeff_QF, truncVal, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun m _ => ?_
  ring

theorem exists_clear_denoms {N : ℕ} (x : Fin N → ℚ) :
    ∃ (c : ℕ) (y : Fin N → ℤ), 0 < c ∧ ∀ k, (y k : ℚ) = (c : ℚ) * x k := by
  set c : ℕ := ∏ k, (x k).den with hc
  have hcpos : 0 < c := Finset.prod_pos fun k _ => (x k).den_pos
  have hcd : ∀ k, (x k).den ∣ c := fun k => Finset.dvd_prod_of_mem _ (Finset.mem_univ k)
  refine ⟨c, fun k => (x k).num * ((c / (x k).den : ℕ) : ℤ), hcpos, fun k => ?_⟩
  obtain ⟨m, hm⟩ := hcd k
  have hcm : c / (x k).den = m := by
    rw [hm]; exact Nat.mul_div_cancel_left _ (x k).den_pos
  simp only [hcm]
  have hcq : (c : ℚ) = ((x k).den : ℚ) * (m : ℚ) := by exact_mod_cast hm
  have hxk := Rat.mul_den_eq_num (x k)
  rw [hcq]
  push_cast
  rw [← hxk]
  ring


/-! ### Independence of the two evaluation functionals -/

/-- The relation polynomial `U = c X^n + (X - z) Γ`. -/
noncomputable def polyU (n : ℕ) (c : ℚ) (γ : Fin n → ℚ) : ℚ[X] :=
  C c * X ^ n + (X - C zPoint) * polyGamma n γ

theorem coeff_U_F (ε : ℕ → Bool) (n : ℕ) (c : ℚ) (γ : Fin n → ℚ) (k : ℕ) (hk : k < 2 * n) :
    PowerSeries.coeff (bigM n + n - k) ((polyU n c γ : PowerSeries ℚ) * seriesF ε) =
      c * coeffA ε (bigM n - k) +
        ∑ i : Fin n, γ i * coeffA ε (bigM n + i - k) -
        zPoint * ∑ i : Fin n, γ i * coeffA ε (bigM n + 1 + i - k) := by
  have hM : bigM n = 18 * n := rfl
  have he : bigM n + n - k = (bigM n + n - k - 1) + 1 := by omega
  have hsplit : (((X - C zPoint) * polyGamma n γ : ℚ[X]) : PowerSeries ℚ) * seriesF ε =
      PowerSeries.X * ((polyGamma n γ : PowerSeries ℚ) * seriesF ε) -
        PowerSeries.C zPoint * ((polyGamma n γ : PowerSeries ℚ) * seriesF ε) := by
    rw [Polynomial.coe_mul, Polynomial.coe_sub, Polynomial.coe_X, Polynomial.coe_C]; ring
  rw [polyU, Polynomial.coe_add, add_mul, map_add, coeff_mono_mul, ite_eq_left (by omega),
    show bigM n + n - k - n = bigM n - k by omega, hsplit, map_sub, he,
    PowerSeries.coeff_succ_X_mul, PowerSeries.coeff_C_mul,
    coeff_Gamma_F ε n γ _ (by omega), coeff_Gamma_F ε n γ _ (by omega), ← he]
  have h1 : ∑ i : Fin n, γ i * coeffA ε (bigM n + n - k + i - n) =
      ∑ i : Fin n, γ i * coeffA ε (bigM n + i - k) :=
    Finset.sum_congr rfl fun i _ => by rw [show bigM n + n - k + i - n = bigM n + i - k by omega]
  have h2 : ∑ i : Fin n, γ i * coeffA ε (bigM n + n - k + 1 + i - n) =
      ∑ i : Fin n, γ i * coeffA ε (bigM n + 1 + i - k) :=
    Finset.sum_congr rfl fun i _ => by
      rw [show bigM n + n - k + 1 + i - n = bigM n + 1 + i - k by omega]
  rw [h1, h2]; ring

theorem natDegree_polyU (n : ℕ) (hn : 1 ≤ n) (c : ℚ) (γ : Fin n → ℚ) :
    (polyU n c γ).natDegree ≤ n := by
  apply Polynomial.natDegree_add_le_of_degree_le (Polynomial.natDegree_C_mul_X_pow_le _ _)
  refine (Polynomial.natDegree_mul_le).trans ?_
  rw [Polynomial.natDegree_X_sub_C]
  have := natDegree_polyGamma n γ
  omega


/-- The rational span of the lattice is the rational kernel. -/
theorem span_lattice (ε : ℕ → Bool) (n : ℕ) :
    Submodule.span ℚ ((fun r : Fin (2 * n + 1) → ℤ => fun k => (r k : ℚ)) '' latticeSet ε n) =
      LinearMap.ker (rowMat ε n).mulVecLin := by
  apply le_antisymm
  · rw [Submodule.span_le]
    rintro _ ⟨r, hr, rfl⟩
    exact (mem_latticeSet ε n r).mp hr
  · intro x hx
    obtain ⟨c, y, hc, hy⟩ := exists_clear_denoms x
    have hyx : (fun k => (y k : ℚ)) = (c : ℚ) • x := funext fun k => by simp [hy]
    have hyL : y ∈ latticeSet ε n := by
      rw [mem_latticeSet, hyx, Matrix.mulVec_smul]
      have : (rowMat ε n).mulVec x = 0 := hx
      rw [this, smul_zero]
    have hx' : x = ((c : ℚ)⁻¹) • (fun k => (y k : ℚ)) := by
      rw [hyx, smul_smul, inv_mul_cancel₀ (by exact_mod_cast hc.ne'), one_smul]
    rw [hx']
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨y, hyL, rfl⟩)

theorem pairRank_proof (ε : ℕ → Bool) (n : ℕ) (hn : 2 ≤ n) : pairRank ε n := by
  set K := LinearMap.ker (rowMat ε n).mulVecLin with hKdef
  set wP : Fin (2 * n + 1) → ℚ :=
    fun k => 3 ^ EE n * (qBase ^ ((k : ℕ) * bigM n) * truncVal ε (bigM n + 1) k) with hwP
  set wQ : Fin (2 * n + 1) → ℚ :=
    fun k => 3 ^ EE n * (qBase ^ ((k : ℕ) * bigM n) * zPoint ^ (k : ℕ)) with hwQ
  set evL : (Fin (2 * n + 1) → ℚ) →ₗ[ℚ] ℚ × ℚ :=
    (Fintype.linearCombination ℚ wP).prod (Fintype.linearCombination ℚ wQ) with hevL
  have hfun : (fun r : Fin (2 * n + 1) → ℤ => (pairA ε n r, pairB n r)) =
      fun r => evL (fun k => (r k : ℚ)) := by
    funext r
    refine Prod.ext ?_ ?_
    · simp only [pairA, hevL, LinearMap.prod_apply,
        eval_polyP, hwP, Finset.mul_sum]
      exact Finset.sum_congr rfl fun k _ => by ring
    · simp only [pairB, hevL, LinearMap.prod_apply,
        eval_polyQ, hwQ, Finset.mul_sum]
      exact Finset.sum_congr rfl fun k _ => by ring
  have himg : Submodule.span ℚ ((fun r : Fin (2 * n + 1) → ℤ => (pairA ε n r, pairB n r)) ''
      latticeSet ε n) = Submodule.map evL K := by
    rw [hfun, hKdef, ← span_lattice, Submodule.map_span]
    congr 1
    ext p
    simp only [Set.mem_image]
    constructor
    · rintro ⟨r, hr, rfl⟩
      exact ⟨_, ⟨r, hr, rfl⟩, rfl⟩
    · rintro ⟨_, ⟨r, hr, rfl⟩, rfl⟩
      exact ⟨r, hr, rfl⟩
  unfold pairRank
  rw [himg]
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
  have hE : ∀ (k : ℕ) (hk : k ≤ 2 * n), α * wP ⟨k, by omega⟩ + β * wQ ⟨k, by omega⟩ =
      ∑ i : Fin n, γ i * qBase ^ shiftExp ε n (((i : ℕ) : ℤ) + 1 - (k : ℤ)) := by
    intro k hk
    have h1 := LinearMap.congr_fun hψ (Pi.single (⟨k, by omega⟩ : Fin (2 * n + 1)) 1)
    rw [LinearMap.dualMap_apply, LinearMap.comp_apply, Matrix.mulVecLin_apply,
      Matrix.mulVec_single_one, LinearMap.pi_apply_eq_sum_univ] at h1
    have h2 : evL (Pi.single (⟨k, by omega⟩ : Fin (2 * n + 1)) 1) =
        (wP ⟨k, by omega⟩, wQ ⟨k, by omega⟩) := by
      simp [hevL, Fintype.linearCombination_apply, Pi.single_apply]
    rw [h2, hf] at h1
    simp only [Matrix.col_apply, rowMat, smul_eq_mul] at h1
    rw [← h1]
    exact Finset.sum_congr rfl fun i _ => mul_comm _ _
  set a2 : ℚ := α * 3 ^ EE n with ha2
  set b2 : ℚ := β * 3 ^ EE n with hb2
  have hz : zPoint ≠ 0 := by norm_num [Collatz.L4471.zPoint]
  have h3 : (3 : ℚ) ^ EE n ≠ 0 := pow_ne_zero _ (by norm_num)
  have hB : ∀ k : ℕ, k ≤ 2 * n → ∑ i : Fin n, twist n γ i * coeffA ε (bigM n + 1 + i - k) =
      qBase ^ kap ε n * (a2 * truncVal ε (bigM n + 1) k + b2 * zPoint ^ k) := by
    intro k hk
    rw [twist_sum ε n γ k hk, ← hE k hk]
    simp only [hwP, hwQ, ha2, hb2]
    have : qBase ^ (kap ε n - (bigM n : ℤ) * (k : ℤ)) * qBase ^ (k * bigM n) =
        qBase ^ kap ε n := by
      rw [← zpow_natCast, ← zpow_add₀ qBase_ne_zero]
      congr 1
      push_cast
      ring
    calc qBase ^ (kap ε n - (bigM n : ℤ) * (k : ℤ)) *
          (α * (3 ^ EE n * (qBase ^ (k * bigM n) * truncVal ε (bigM n + 1) k)) +
            β * (3 ^ EE n * (qBase ^ (k * bigM n) * zPoint ^ k))) =
        (qBase ^ (kap ε n - (bigM n : ℤ) * (k : ℤ)) * qBase ^ (k * bigM n)) *
          (α * 3 ^ EE n * truncVal ε (bigM n + 1) k + β * 3 ^ EE n * zPoint ^ k) := by ring
      _ = _ := by rw [this]
  have hM : bigM n = 18 * n := rfl
  have hrel : ∀ k : ℕ, k < 2 * n →
      a2 * qBase ^ kap ε n * zPoint ^ (bigM n + 1) * coeffA ε (bigM n - k) +
        ∑ i : Fin n, twist n γ i * coeffA ε (bigM n + i - k) -
        zPoint * ∑ i : Fin n, twist n γ i * coeffA ε (bigM n + 1 + i - k) = 0 := by
    intro k hk
    have e1 := hB (k + 1) (by omega)
    have e0 := hB k (by omega)
    rw [truncVal_step ε (bigM n) k (by omega)] at e1
    have hidx : ∑ i : Fin n, twist n γ i * coeffA ε (bigM n + 1 + i - (k + 1)) =
        ∑ i : Fin n, twist n γ i * coeffA ε (bigM n + i - k) :=
      Finset.sum_congr rfl fun i _ => by
        rw [show bigM n + 1 + (i : ℕ) - (k + 1) = bigM n + i - k by omega]
    rw [hidx] at e1
    rw [e1, e0]
    ring
  have hUzero : polyU n (a2 * qBase ^ kap ε n * zPoint ^ (bigM n + 1)) (twist n γ) = 0 := by
    by_contra hU
    have hdeg := natDegree_polyU n (by omega) (a2 * qBase ^ kap ε n * zPoint ^ (bigM n + 1))
      (twist n γ)
    have htr : (polyU n (a2 * qBase ^ kap ε n * zPoint ^ (bigM n + 1)) (twist n γ)).natTrailingDegree
        < bigM n - n + 1 :=
      lt_of_le_of_lt ((Polynomial.natTrailingDegree_le_natDegree _).trans hdeg) (by omega)
    obtain ⟨j, hj, hne⟩ := zero_block ε n _ hU hdeg (bigM n - n + 1) _ htr
      (coeff_trailing_ne_zero ε _ hU)
    apply hne
    have := coeff_U_F ε n (a2 * qBase ^ kap ε n * zPoint ^ (bigM n + 1)) (twist n γ)
      (2 * n - 1 - j) (by omega)
    rw [show bigM n + n - (2 * n - 1 - j) = bigM n - n + 1 + j by omega] at this
    rw [this, hrel (2 * n - 1 - j) (by omega)]
  have ha20 : a2 = 0 := by
    have := congrArg (Polynomial.eval zPoint) hUzero
    simp only [polyU, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C,
      Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_sub, sub_self, zero_mul, add_zero,
      Polynomial.eval_zero] at this
    have hqk : qBase ^ kap ε n ≠ 0 := zpow_ne_zero _ qBase_ne_zero
    rcases mul_eq_zero.mp this with h | h
    · rcases mul_eq_zero.mp h with h' | h'
      · rcases mul_eq_zero.mp h' with h'' | h''
        · exact h''
        · exact absurd h'' hqk
      · exact absurd h' (pow_ne_zero _ hz)
    · exact absurd h (pow_ne_zero _ hz)
  have hΓ : polyGamma n (twist n γ) = 0 := by
    have : (X - C zPoint) * polyGamma n (twist n γ) = 0 := by
      simpa [polyU, ha20] using hUzero
    exact (mul_eq_zero.mp this).resolve_left (Polynomial.X_sub_C_ne_zero _)
  have hγ0 : γ = 0 :=
    twist_eq_zero n γ (polyGamma_eq_zero n _ hΓ)
  have hα0 : α = 0 := by
    rcases mul_eq_zero.mp ha20 with h | h
    · exact h
    · exact absurd h h3
  have hβ0 : β = 0 := by
    have := hE 0 (by omega)
    rw [hα0, hγ0] at this
    simp only [hwQ] at this
    simpa [h3] using this
  apply hf0
  refine LinearMap.ext fun p => ?_
  rcases p with ⟨x, y⟩
  rw [hf, hα0, hβ0]; simp


/-! ### Natural-index coordinates and the shift identity -/

/-- The coordinate of an integral vector at a natural index, zero beyond the support. -/
def vx {n : ℕ} (r : Fin (2 * n + 1) → ℤ) (k : ℕ) : ℤ :=
  if h : k < 2 * n + 1 then r ⟨k, h⟩ else 0

theorem vx_fin {n : ℕ} (r : Fin (2 * n + 1) → ℤ) (k : Fin (2 * n + 1)) : vx r (k : ℕ) = r k := by
  simp [vx, k.isLt]

theorem vx_ge {n : ℕ} (r : Fin (2 * n + 1) → ℤ) (k : ℕ) (hk : 2 * n + 1 ≤ k) : vx r k = 0 := by
  simp [vx, not_lt.mpr hk]

theorem coeff_vecPoly (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (k : ℕ) :
    (vecPoly n r).coeff k = vx r k := by
  simp only [vecPoly, Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul_X_pow]
  by_cases h : k < 2 * n + 1
  · rw [Finset.sum_eq_single ⟨k, h⟩]
    · simp [vx, h]
    · intro j _ hj
      refine ite_eq_right_iff.mpr fun hjk => absurd (Fin.ext hjk.symm) hj
    · intro hh; exact absurd (Finset.mem_univ _) hh
  · rw [vx_ge r k (by omega)]
    refine Finset.sum_eq_zero fun j _ => ?_
    refine ite_eq_right_iff.mpr fun hjk => ?_
    have := j.isLt
    omega

theorem vecPoly_eq_zero (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : vecPoly n r = 0 ↔ r = 0 := by
  constructor
  · intro h
    funext k
    have := coeff_vecPoly n r k
    rw [h, vx_fin] at this
    simpa using this.symm
  · rintro rfl
    simp [vecPoly]

theorem rowVal_range (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℤ) :
    rowVal ε n r i = ∑ k ∈ Finset.range (2 * n + 1),
      (vx r k : ℚ) * qBase ^ shiftExp ε n (i - (k : ℤ)) := by
  rw [rowVal, ← Fin.sum_univ_eq_sum_range (fun k : ℕ => (vx r k : ℚ) *
    qBase ^ shiftExp ε n (i - (k : ℤ)))]
  exact Finset.sum_congr rfl fun k _ => by rw [vx_fin]

theorem eval_polyQ_range (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    (polyQ n r).eval zPoint = ∑ k ∈ Finset.range (2 * n + 1),
      (vx r k : ℚ) * (qBase ^ (k * bigM n) * zPoint ^ k) := by
  rw [eval_polyQ, ← Fin.sum_univ_eq_sum_range (fun k : ℕ => (vx r k : ℚ) *
    (qBase ^ (k * bigM n) * zPoint ^ k))]
  exact Finset.sum_congr rfl fun k _ => by rw [vx_fin]

theorem eval_polyP_range (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    (polyP ε n r).eval zPoint = ∑ k ∈ Finset.range (2 * n + 1),
      (vx r k : ℚ) * (qBase ^ (k * bigM n) * truncVal ε (bigM n + 1) k) := by
  rw [eval_polyP, ← Fin.sum_univ_eq_sum_range (fun k : ℕ => (vx r k : ℚ) *
    (qBase ^ (k * bigM n) * truncVal ε (bigM n + 1) k))]
  exact Finset.sum_congr rfl fun k _ => by rw [vx_fin]

/-- Multiplication by `b X - a`: the coordinates of `r = (bX - a) s`. -/
theorem vx_prime (n : ℕ) (r s : Fin (2 * n + 1) → ℤ) (a b : ℤ)
    (hrs : vecPoly n r = (C b * X - C a) * vecPoly n s) (k : ℕ) :
    vx r k = (if k = 0 then 0 else b * vx s (k - 1)) - a * vx s k := by
  have h := congrArg (fun P : ℤ[X] => P.coeff k) hrs
  simp only [coeff_vecPoly, sub_mul, Polynomial.coeff_sub, mul_assoc,
    Polynomial.coeff_C_mul] at h
  rw [h]
  rcases k with _ | k
  · simp
  · rw [Polynomial.coeff_X_mul, coeff_vecPoly]
    simp

theorem shift_sum (n : ℕ) (r s : Fin (2 * n + 1) → ℤ) (a b : ℤ)
    (hs : s (Fin.last (2 * n)) = 0) (hrs : vecPoly n r = (C b * X - C a) * vecPoly n s)
    (G : ℕ → ℚ) :
    ∑ k ∈ Finset.range (2 * n + 1), (vx r k : ℚ) * G k =
      ∑ j ∈ Finset.range (2 * n), (vx s j : ℚ) * (b * G (j + 1) - a * G j) := by
  have hs' : vx s (2 * n) = 0 := by
    have := vx_fin s (Fin.last (2 * n))
    simpa [hs] using this
  have h1 : ∑ j ∈ Finset.range (2 * n + 1), (vx s j : ℚ) * G j =
      ∑ j ∈ Finset.range (2 * n), (vx s j : ℚ) * G j := by
    rw [Finset.sum_range_succ, hs']; simp
  rw [Finset.sum_range_succ' _ (2 * n)]
  have e : ∀ k, (vx r k : ℚ) = (((if k = 0 then 0 else b * vx s (k - 1)) - a * vx s k : ℤ) : ℚ) :=
    fun k => by rw [vx_prime n r s a b hrs k]
  simp only [e]
  rw [Finset.sum_range_succ' (fun j => (vx s j : ℚ) * G j) (2 * n)] at h1
  have hL : ∑ x ∈ Finset.range (2 * n),
        (((if x + 1 = 0 then 0 else b * vx s (x + 1 - 1)) - a * vx s (x + 1) : ℤ) : ℚ) * G (x + 1) =
      ∑ x ∈ Finset.range (2 * n), ((b : ℚ) * ((vx s x : ℚ) * G (x + 1)) -
        a * ((vx s (x + 1) : ℚ) * G (x + 1))) :=
    Finset.sum_congr rfl fun x _ => by simp; ring
  have hR : ∑ j ∈ Finset.range (2 * n), (vx s j : ℚ) * (b * G (j + 1) - a * G j) =
      ∑ j ∈ Finset.range (2 * n), ((b : ℚ) * ((vx s j : ℚ) * G (j + 1)) -
        a * ((vx s j : ℚ) * G j)) :=
    Finset.sum_congr rfl fun j _ => by ring
  rw [hL, hR]
  simp only [Finset.sum_sub_distrib, ← Finset.mul_sum, ite_true]
  push_cast
  linear_combination (-(a : ℚ)) * h1


/-! ### The pair-zero lattice -/

/-- `a = 2^(3M+7)`. -/
def aa (n : ℕ) : ℤ := 2 ^ (3 * bigM n + 7)

/-- `b = 3^(2M+5)`. -/
def bb (n : ℕ) : ℤ := 3 ^ (2 * bigM n + 5)

theorem primePoly_eq (n : ℕ) : primePoly n = C (bb n) * X - C (aa n) := rfl

theorem bb_mul_qz (n : ℕ) : (bb n : ℚ) * (qBase ^ bigM n * zPoint) = (aa n : ℚ) := by
  have h1 : qBase ^ bigM n * zPoint = 2 ^ (3 * bigM n + 7) / 3 ^ (2 * bigM n + 5) := by
    simp only [Collatz.L4471.qBase, Collatz.L4471.zPoint]
    rw [show (8 / 9 : ℚ) = 2 ^ 3 / 3 ^ 2 by norm_num, show (128 / 243 : ℚ) = 2 ^ 7 / 3 ^ 5 by norm_num,
      div_pow, ← pow_mul, ← pow_mul, div_mul_div_comm, ← pow_add, ← pow_add]
  rw [h1]
  simp only [bb, aa]
  push_cast
  field_simp

theorem bb_pos (n : ℕ) : 0 < bb n := by unfold bb; positivity

theorem aa_pos (n : ℕ) : 0 < aa n := by unfold aa; positivity

theorem aa_lt_bb (n : ℕ) : aa n < bb n := by
  have hM : bigM n = 18 * n := rfl
  unfold aa bb
  rw [hM]
  have h1 : (2 : ℤ) ^ (54 * n) ≤ 3 ^ (36 * n) := by
    rw [show 54 * n = 54 * n from rfl]
    calc (2 : ℤ) ^ (54 * n) = ((2 : ℤ) ^ 54) ^ n := by rw [← pow_mul]
      _ ≤ ((3 : ℤ) ^ 36) ^ n := pow_le_pow_left₀ (by norm_num) (by norm_num) n
      _ = 3 ^ (36 * n) := by rw [← pow_mul]
  calc (2 : ℤ) ^ (3 * (18 * n) + 7) = 2 ^ (54 * n) * 2 ^ 7 := by rw [← pow_add]; ring_nf
    _ < 3 ^ (36 * n) * 3 ^ 5 := by
        apply mul_lt_mul' h1 (by norm_num) (by norm_num) (by positivity)
    _ = 3 ^ (2 * (18 * n) + 5) := by rw [← pow_add]; ring_nf

theorem primePoly_primitive (n : ℕ) : (primePoly n).IsPrimitive := by
  rw [Polynomial.isPrimitive_iff_isUnit_of_C_dvd]
  intro d hd
  rw [Polynomial.C_dvd_iff_dvd_coeff] at hd
  have h1 : d ∣ bb n := by
    have := hd 1
    rw [primePoly_eq, Polynomial.coeff_sub, Polynomial.coeff_C_mul_X, Polynomial.coeff_C] at this
    simpa using this
  have h0 : d ∣ aa n := by
    have := hd 0
    rw [primePoly_eq, Polynomial.coeff_sub, Polynomial.coeff_C_mul, Polynomial.coeff_X_zero,
      Polynomial.coeff_C] at this
    simpa using this
  have hcop : IsCoprime (bb n) (aa n) :=
    IsCoprime.pow (show IsCoprime (3 : ℤ) 2 from ⟨1, -1, by norm_num⟩)
  exact hcop.isUnit_of_dvd' h1 h0


theorem vx_last {n : ℕ} (s : Fin (2 * n + 1) → ℤ) (hs : s (Fin.last (2 * n)) = 0) :
    vx s (2 * n) = 0 := by
  have := vx_fin s (Fin.last (2 * n))
  simpa [hs] using this

theorem sum_vx_last {n : ℕ} (s : Fin (2 * n + 1) → ℤ) (hs : s (Fin.last (2 * n)) = 0)
    (f : ℕ → ℚ) :
    ∑ j ∈ Finset.range (2 * n + 1), (vx s j : ℚ) * f j =
      ∑ j ∈ Finset.range (2 * n), (vx s j : ℚ) * f j := by
  rw [Finset.sum_range_succ, vx_last s hs]; simp

theorem rowVal_prime (ε : ℕ → Bool) (n : ℕ) (r s : Fin (2 * n + 1) → ℤ)
    (hs : s (Fin.last (2 * n)) = 0) (hrs : vecPoly n r = primePoly n * vecPoly n s) (i : ℤ) :
    rowVal ε n r i = bb n * rowVal ε n s (i - 1) - aa n * rowVal ε n s i := by
  rw [primePoly_eq] at hrs
  rw [rowVal_range, rowVal_range, rowVal_range, shift_sum n r s (aa n) (bb n) hs hrs,
    sum_vx_last s hs, sum_vx_last s hs, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  have e : i - (((j + 1 : ℕ) : ℤ)) = (i - 1) - (j : ℤ) := by push_cast; ring
  rw [e]
  ring

theorem eval_polyQ_prime (n : ℕ) (r s : Fin (2 * n + 1) → ℤ)
    (hs : s (Fin.last (2 * n)) = 0) (hrs : vecPoly n r = primePoly n * vecPoly n s) :
    (polyQ n r).eval zPoint = 0 := by
  rw [primePoly_eq] at hrs
  rw [eval_polyQ_range, shift_sum n r s (aa n) (bb n) hs hrs]
  refine Finset.sum_eq_zero fun j _ => ?_
  have hw := bb_mul_qz n
  have : (bb n : ℚ) * (qBase ^ ((j + 1) * bigM n) * zPoint ^ (j + 1)) -
      (aa n : ℚ) * (qBase ^ (j * bigM n) * zPoint ^ j) = 0 := by
    rw [← hw]; ring
  rw [this, mul_zero]

theorem qM_coeffA (ε : ℕ → Bool) (n j : ℕ) (hj : j ≤ bigM n) :
    qBase ^ (j * bigM n) * coeffA ε (bigM n - j) =
      qBase ^ kap ε n * qBase ^ shiftExp ε n (-(j : ℤ)) := by
  have hnn : 0 ≤ (bigM n : ℤ) + (-(j : ℤ)) := by omega
  have hidx : bigM n - j = ((bigM n : ℤ) + (-(j : ℤ))).toNat := by omega
  rw [hidx, coeffA_zpow ε n _ hnn, ← zpow_natCast]
  rw [← zpow_add₀ qBase_ne_zero, ← zpow_add₀ qBase_ne_zero]
  congr 1
  push_cast
  ring

theorem eval_polyP_prime (ε : ℕ → Bool) (n : ℕ) (r s : Fin (2 * n + 1) → ℤ)
    (hs : s (Fin.last (2 * n)) = 0) (hrs : vecPoly n r = primePoly n * vecPoly n s) :
    (polyP ε n r).eval zPoint =
      -((aa n : ℚ) * zPoint ^ bigM n * (qBase ^ kap ε n * rowVal ε n s 0)) := by
  have hM : bigM n = 18 * n := rfl
  rw [primePoly_eq] at hrs
  rw [eval_polyP_range, shift_sum n r s (aa n) (bb n) hs hrs, rowVal_range, sum_vx_last s hs,
    Finset.mul_sum, Finset.mul_sum, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj' : j < 2 * n := Finset.mem_range.mp hj
  have hw := bb_mul_qz n
  have hT := truncVal_step ε (bigM n) j (by omega)
  have hq := qM_coeffA ε n j (by omega)
  have e : (0 : ℤ) - (j : ℤ) = -(j : ℤ) := by ring
  rw [e, hT]
  have hr : qBase ^ kap ε n * ((vx s j : ℚ) * qBase ^ shiftExp ε n (-(j : ℤ))) =
      (vx s j : ℚ) * (qBase ^ (j * bigM n) * coeffA ε (bigM n - j)) := by rw [hq]; ring
  rw [hr]
  linear_combination ((vx s j : ℚ) * qBase ^ (j * bigM n) *
    (truncVal ε (bigM n + 1) j - coeffA ε (bigM n - j) * zPoint ^ bigM n)) * hw

theorem pairA_prime (ε : ℕ → Bool) (n : ℕ) (r s : Fin (2 * n + 1) → ℤ)
    (hs : s (Fin.last (2 * n)) = 0) (hrs : vecPoly n r = primePoly n * vecPoly n s) :
    pairA ε n r = -(3 ^ EE n * ((aa n : ℚ) * zPoint ^ bigM n *
      (qBase ^ kap ε n * rowVal ε n s 0))) := by
  rw [pairA, eval_polyP_prime ε n r s hs hrs]; ring


theorem natDegree_vecPoly_le (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    (vecPoly n r).natDegree ≤ 2 * n :=
  Polynomial.natDegree_sum_le_of_forall_le _ _ fun k _ =>
    (Polynomial.natDegree_C_mul_X_pow_le _ _).trans (Nat.lt_succ_iff.mp k.isLt)

theorem exists_vec (n : ℕ) (S : ℤ[X]) (h : S.natDegree ≤ 2 * n) :
    ∃ s : Fin (2 * n + 1) → ℤ, vecPoly n s = S := by
  refine ⟨fun k => S.coeff k, ?_⟩
  ext k
  rw [coeff_vecPoly, vx]
  split_ifs with hk
  · rfl
  · exact (Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)).symm

theorem eval_map_vecPoly (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (w : ℚ) :
    ((vecPoly n r).map (Int.castRingHom ℚ)).eval w = ∑ k : Fin (2 * n + 1), (r k : ℚ) * w ^ (k : ℕ) := by
  simp [vecPoly, Polynomial.eval_finsetSum, Polynomial.map_sum]

theorem killSet_subset (ε : ℕ → Bool) (n : ℕ) : killSet ε n ⊆ latticeSet ε n :=
  fun _ hs i _ hin => hs.2 i hin

theorem zero_mem_killSet (ε : ℕ → Bool) (n : ℕ) : (0 : Fin (2 * n + 1) → ℤ) ∈ killSet ε n := by
  refine ⟨rfl, fun i _ => ?_⟩
  simp [rowVal]

theorem pairZero_to_factor (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ)
    (hr : r ∈ pairZeroSet ε n) : ∃ s ∈ killSet ε n, vecPoly n r = primePoly n * vecPoly n s := by
  obtain ⟨hrΛ, hA, hB⟩ := hr
  by_cases hr0 : r = 0
  · exact ⟨0, zero_mem_killSet ε n, by simp [hr0, vecPoly]⟩
  have hQ : (polyQ n r).eval zPoint = 0 := by
    have h3 : (3 : ℚ) ^ EE n ≠ 0 := pow_ne_zero _ (by norm_num)
    exact (mul_eq_zero.mp hB).resolve_left h3
  have hbne : (bb n : ℚ) ≠ 0 := by exact_mod_cast (bb_pos n).ne'
  set w : ℚ := qBase ^ bigM n * zPoint with hw
  have hroot : ((vecPoly n r).map (Int.castRingHom ℚ)).IsRoot w := by
    rw [Polynomial.IsRoot, eval_map_vecPoly, ← hQ, eval_polyQ]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [hw, mul_pow, ← pow_mul']
  have hdvd : primePoly n ∣ vecPoly n r := by
    rw [Polynomial.IsPrimitive.Int.dvd_iff_map_cast_dvd_map_cast _ _ (primePoly_primitive n)]
    have hmap : (primePoly n).map (Int.castRingHom ℚ) =
        Polynomial.C (bb n : ℚ) * (X - Polynomial.C w) := by
      have : (bb n : ℚ) * w = aa n := by rw [hw]; exact bb_mul_qz n
      rw [primePoly_eq, Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_X,
        Polynomial.map_C, mul_sub, ← Polynomial.C_mul, this]
      simp
    rw [hmap, IsUnit.mul_left_dvd (Polynomial.isUnit_C.mpr (isUnit_iff_ne_zero.mpr hbne))]
    exact Polynomial.dvd_iff_isRoot.mpr hroot
  obtain ⟨S, hS⟩ := hdvd
  have hv0 : vecPoly n r ≠ 0 := fun h => hr0 ((vecPoly_eq_zero n r).mp h)
  have hS0 : S ≠ 0 := by
    rintro rfl
    exact hv0 (by rw [hS, mul_zero])
  have hp1 : (primePoly n).natDegree = 1 := by
    rw [primePoly_eq]
    rw [Polynomial.natDegree_sub_C, Polynomial.natDegree_C_mul_X _ (bb_pos n).ne']
  have hp0 : primePoly n ≠ 0 := by
    intro h
    rw [h] at hp1
    simp at hp1
  have hdeg : (vecPoly n r).natDegree = 1 + S.natDegree := by
    rw [hS, Polynomial.natDegree_mul hp0 hS0, hp1]
  have hle := natDegree_vecPoly_le n r
  obtain ⟨s, hs⟩ := exists_vec n S (by omega)
  have hslast : s (Fin.last (2 * n)) = 0 := by
    have h1 := coeff_vecPoly n s (2 * n)
    rw [hs] at h1
    have h2 : S.coeff (2 * n) = 0 := Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
    have h3 := vx_fin s (Fin.last (2 * n))
    simp only [Fin.val_last] at h3
    rw [← h3, ← h1, h2]
  have hS' : vecPoly n r = primePoly n * vecPoly n s := by rw [hs]; exact hS
  have haa : (aa n : ℚ) ≠ 0 := by exact_mod_cast (aa_pos n).ne'
  have hrows : ∀ i : ℕ, i ≤ n → rowVal ε n s (i : ℤ) = 0 := by
    intro i
    induction i with
    | zero =>
      intro _
      have h := pairA_prime ε n r s hslast hS'
      rw [hA] at h
      have h3 : (3 : ℚ) ^ EE n ≠ 0 := pow_ne_zero _ (by norm_num)
      have hz : zPoint ≠ 0 := by norm_num [Collatz.L4471.zPoint]
      have hqk : qBase ^ kap ε n ≠ 0 := zpow_ne_zero _ qBase_ne_zero
      have h' : (3 : ℚ) ^ EE n * ((aa n : ℚ) * zPoint ^ bigM n *
          (qBase ^ kap ε n * rowVal ε n s 0)) = 0 := by linarith
      simpa [h3, haa, hz, hqk] using h'
    | succ k ih =>
      intro hk
      have hprev := ih (by omega)
      have h1 := hrΛ (k + 1) (by omega) hk
      rw [rowVal_prime ε n r s hslast hS'] at h1
      have e : (((k + 1 : ℕ) : ℤ) - 1) = (k : ℤ) := by push_cast; ring
      rw [e, hprev, mul_zero, zero_sub, neg_eq_zero] at h1
      exact (mul_eq_zero.mp h1).resolve_left haa
  exact ⟨s, ⟨hslast, hrows⟩, hS'⟩


theorem factor_to_pairZero (ε : ℕ → Bool) (n : ℕ) (r s : Fin (2 * n + 1) → ℤ)
    (hs : s ∈ killSet ε n) (hrs : vecPoly n r = primePoly n * vecPoly n s) :
    r ∈ pairZeroSet ε n := by
  refine ⟨?_, ?_, ?_⟩
  · intro i h1 hin
    rw [rowVal_prime ε n r s hs.1 hrs]
    have e : ((i : ℤ) - 1) = (((i - 1 : ℕ)) : ℤ) := by omega
    rw [e, hs.2 (i - 1) (by omega), hs.2 i hin]
    ring
  · rw [pairA_prime ε n r s hs.1 hrs]
    have := hs.2 0 (by omega)
    simp only [Nat.cast_zero] at this
    rw [this]
    ring
  · rw [pairB, eval_polyQ_prime n r s hs.1 hrs, mul_zero]

theorem pairZeroFactor_proof (ε : ℕ → Bool) (n : ℕ) : pairZeroFactor ε n := by
  ext r
  constructor
  · intro hr
    exact pairZero_to_factor ε n r hr
  · rintro ⟨s, hs, hrs⟩
    exact factor_to_pairZero ε n r s hs hrs

theorem divisionDescends_proof (n : ℕ) : divisionDescends n := by
  intro r s hrs hr0
  have hv0 : vecPoly n r ≠ 0 := fun h => hr0 ((vecPoly_eq_zero n r).mp h)
  have hS0 : vecPoly n s ≠ 0 := by
    intro h
    exact hv0 (by rw [hrs, h, mul_zero])
  have hp1 : (primePoly n).natDegree = 1 := by
    rw [primePoly_eq]
    rw [Polynomial.natDegree_sub_C, Polynomial.natDegree_C_mul_X _ (bb_pos n).ne']
  have hp0 : primePoly n ≠ 0 := by
    intro h
    rw [h] at hp1
    simp at hp1
  have hdeg : (vecPoly n r).natDegree = 1 + (vecPoly n s).natDegree := by
    rw [hrs, Polynomial.natDegree_mul hp0 hS0, hp1]
  have hle := natDegree_vecPoly_le n r
  refine ⟨by omega, ?_⟩
  rw [primePoly_eq] at hrs
  obtain ⟨j, -, hj⟩ := Finset.exists_mem_eq_sup (Finset.univ : Finset (Fin (2 * n + 1)))
    Finset.univ_nonempty (fun k => (s k).natAbs)
  unfold supNorm
  rw [hj]
  by_cases hsj : s j = 0
  · simp [hsj]
  have hjdeg : (j : ℕ) ≤ (vecPoly n s).natDegree := by
    apply Polynomial.le_natDegree_of_ne_zero
    rw [coeff_vecPoly, vx_fin]
    exact hsj
  have hj1 : (j : ℕ) + 1 < 2 * n + 1 := by omega
  have hvr := vx_prime n r s (aa n) (bb n) hrs ((j : ℕ) + 1)
  rw [ite_eq_right_iff.mpr (fun h => absurd h (by omega)), Nat.add_sub_cancel, vx_fin s j] at hvr
  have hrj : vx r ((j : ℕ) + 1) = r ⟨(j : ℕ) + 1, hj1⟩ := by
    simp [vx, hj1]
  have hsj1 : (vx s ((j : ℕ) + 1)).natAbs ≤ (s j).natAbs := by
    rw [← hj]
    by_cases h : (j : ℕ) + 1 < 2 * n + 1
    · have : vx s ((j : ℕ) + 1) = s ⟨(j : ℕ) + 1, h⟩ := by simp [vx, h]
      rw [this]
      exact Finset.le_sup (f := fun k => (s k).natAbs) (Finset.mem_univ _)
    · simp [vx, h]
  have hrle : (r ⟨(j : ℕ) + 1, hj1⟩).natAbs ≤ Finset.univ.sup fun k => (r k).natAbs :=
    Finset.le_sup (f := fun k => (r k).natAbs) (Finset.mem_univ _)
  refine le_trans ?_ hrle
  rw [← hrj, hvr]
  have hab := aa_lt_bb n
  have hapos := aa_pos n
  zify
  have h1 := abs_sub_abs_le_abs_sub (bb n * s j) (aa n * vx s ((j : ℕ) + 1))
  rw [abs_mul, abs_mul, abs_of_pos (bb_pos n), abs_of_pos hapos] at h1
  have h2 : |vx s ((j : ℕ) + 1)| ≤ |s j| := by
    have := hsj1
    zify at this
    exact this
  have h3 : 0 ≤ |s j| := abs_nonneg _
  nlinarith


/-! ### A nonzero paid vector with nonzero pair -/

theorem prefixCount_mono (ε : ℕ → Bool) {a b : ℕ} (h : a ≤ b) : prefixCount ε a ≤ prefixCount ε b :=
  Finset.sum_le_sum_of_subset (Finset.range_mono h)

theorem prefixCount_le_add (ε : ℕ → Bool) (a d : ℕ) : prefixCount ε (a + d) ≤ prefixCount ε a + d := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [← add_assoc, prefixCount_succ]
    have : (ε (a + d)).toNat ≤ 1 := by cases ε (a + d) <;> simp
    omega

theorem shiftExp_nonneg (ε : ℕ → Bool) (n : ℕ) (h : ℤ) (hh : 0 ≤ (bigM n : ℤ) + h) :
    0 ≤ shiftExp ε n h := by
  unfold shiftExp
  set m := ((bigM n : ℤ) + h).toNat with hm
  have hmz : (m : ℤ) = (bigM n : ℤ) + h := Int.toNat_of_nonneg hh
  have h1 := int_half h
  rcases le_or_gt 0 h with h0 | h0
  · have hmono := prefixCount_mono ε (show bigM n ≤ m by omega)
    have : 0 ≤ h * (h - 1) := by
      rcases eq_or_lt_of_le h0 with h' | hp
      · rw [← h']; simp
      · nlinarith
    have hmono' : (prefixCount ε (bigM n) : ℤ) ≤ prefixCount ε m := by exact_mod_cast hmono
    omega
  · have hle := prefixCount_le_add ε m (bigM n - m)
    rw [show m + (bigM n - m) = bigM n by omega] at hle
    have hle' : (prefixCount ε (bigM n) : ℤ) ≤ prefixCount ε m + ((bigM n : ℤ) - m) := by
      have : bigM n - m = bigM n - m := rfl
      zify [show m ≤ bigM n by omega] at hle
      exact hle
    have : 0 ≤ h * (h + 1) := by nlinarith
    nlinarith

theorem nat_pow_le (n : ℕ) (hn : 1 ≤ n) : (2 * n + 1) ^ 7 ≤ 2 ^ (16 * n ^ 2) := by
  have h1 : 2 * n + 1 ≤ 2 ^ (2 * n) := by
    have := Nat.lt_two_pow_self (n := 2 * n)
    omega
  calc (2 * n + 1) ^ 7 ≤ (2 ^ (2 * n)) ^ 7 := Nat.pow_le_pow_left h1 7
    _ = 2 ^ (14 * n) := by rw [← pow_mul]; ring_nf
    _ ≤ 2 ^ (16 * n ^ 2) := Nat.pow_le_pow_right (by omega) (by nlinarith)


theorem exists_short_lattice (ε : ℕ → Bool) (n : ℕ) (hn : 2 ≤ n) :
    ∃ r ∈ latticeSet ε n, r ≠ 0 ∧ supNorm n r ≤ RR n := by
  have hM : bigM n = 18 * n := rfl
  have hC : Collatz.L4476.IsCompatible n (bigM n) ε (fun j => (prefixCount ε j : ℤ)) := by
    intro j _ _
    simp only [prefixCount_succ]
    push_cast
    ring
  obtain ⟨R, hR0, hRA, hRdeg, hRB, hRev⟩ :=
    (Collatz.L4476.claim n (bigM n) (by omega) (by omega) ε _ hC).1
  set L : ℕ := n ^ 2 with hL
  set r : Fin (2 * n + 1) → ℤ :=
    fun k => ∑ j ∈ Finset.range (L + 1), (R k).coeff j * 8 ^ j * 9 ^ (L - j) with hr
  have hrq : ∀ k, (r k : ℚ) = 9 ^ L * Polynomial.aeval (8 / 9 : ℚ) (R k) := by
    intro k
    rw [Polynomial.aeval_eq_sum_range' (Nat.lt_succ_of_le (hRdeg k)), Finset.mul_sum]
    simp only [hr]
    push_cast
    refine Finset.sum_congr rfl fun j hj => ?_
    have hjL : j ≤ L := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
    rw [zsmul_eq_mul, div_pow]
    have : (9 : ℚ) ^ L = 9 ^ j * 9 ^ (L - j) := by rw [← pow_add]; congr 1; omega
    rw [this]
    field_simp
  have hr0 : r ≠ 0 := by
    intro h0
    apply hRev
    funext k
    have := hrq k
    rw [h0] at this
    simp only [Pi.zero_apply, Int.cast_zero] at this
    have h9 : (9 : ℚ) ^ L ≠ 0 := by positivity
    exact (mul_eq_zero.mp this.symm).resolve_left h9
  refine ⟨r, ?_, hr0, ?_⟩
  · intro i hi1 hin
    have hrow := congrFun hRA ⟨i - 1, by omega⟩
    have h2 := congrArg (Polynomial.aeval (8 / 9 : ℚ)) hrow
    simp only [Matrix.mulVec, dotProduct, Collatz.L4476.relMat, map_sum, map_mul, Polynomial.aeval_X_pow,
      Pi.zero_apply, map_zero] at h2
    rw [rowVal]
    have h3 : ∑ k : Fin (2 * n + 1), (r k : ℚ) * qBase ^ shiftExp ε n ((i : ℤ) - (k : ℕ)) =
        9 ^ L * ∑ k : Fin (2 * n + 1), (8 / 9 : ℚ) ^
          (Collatz.L4476.shiftExp (bigM n) (fun j => (prefixCount ε j : ℤ))
            ((((i - 1 : ℕ) : ℕ) : ℤ) + 1 - (k : ℕ))).toNat * Polynomial.aeval (8 / 9 : ℚ) (R k) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      have hk := k.isLt
      have e : (((i - 1 : ℕ) : ℤ) + 1 - (k : ℕ)) = (i : ℤ) - (k : ℕ) := by omega
      rw [e]
      have hnn : 0 ≤ shiftExp ε n ((i : ℤ) - (k : ℕ)) :=
        shiftExp_nonneg ε n _ (by omega)
      have : (Collatz.L4476.shiftExp (bigM n) (fun j => (prefixCount ε j : ℤ))
          ((i : ℤ) - (k : ℕ))) = shiftExp ε n ((i : ℤ) - (k : ℕ)) := rfl
      have hz : qBase ^ shiftExp ε n ((i : ℤ) - (k : ℕ)) =
          (8 / 9 : ℚ) ^ (shiftExp ε n ((i : ℤ) - (k : ℕ))).toNat := by
        rw [← zpow_natCast, Int.toNat_of_nonneg hnn]
        rfl
      rw [this, hrq k, hz]
      ring
    rw [h3, h2, mul_zero]
  · refine Finset.sup_le fun k _ => ?_
    have hB : ∀ j, |(R k).coeff j| ≤ (((2 * n + 1) ^ 7 : ℕ) : ℤ) := fun j => hRB k j
    have hgeo := geom_sum₂_mul (8 : ℤ) 9 (L + 1)
    have hgeo' : ∑ j ∈ Finset.range (L + 1), (8 : ℤ) ^ j * 9 ^ (L - j) ≤ 9 ^ (L + 1) := by
      have e : ∀ j ∈ Finset.range (L + 1), (8 : ℤ) ^ j * 9 ^ (L + 1 - 1 - j) = 8 ^ j * 9 ^ (L - j) :=
        fun j _ => by rw [Nat.add_sub_cancel]
      rw [Finset.sum_congr rfl e] at hgeo
      have : 0 < (8 : ℤ) ^ (L + 1) := by positivity
      nlinarith
    have hnat := nat_pow_le n (by omega)
    have habs : |r k| ≤ (((2 * n + 1) ^ 7 : ℕ) : ℤ) * 9 ^ (L + 1) := by
      calc |r k| ≤ ∑ j ∈ Finset.range (L + 1), |(R k).coeff j * 8 ^ j * 9 ^ (L - j)| :=
            Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ j ∈ Finset.range (L + 1), (((2 * n + 1) ^ 7 : ℕ) : ℤ) * (8 ^ j * 9 ^ (L - j)) := by
            refine Finset.sum_le_sum fun j _ => ?_
            rw [abs_mul, abs_mul, mul_assoc]
            have h8 : |(8 : ℤ) ^ j| = 8 ^ j := abs_of_pos (by positivity)
            have h9 : |(9 : ℤ) ^ (L - j)| = 9 ^ (L - j) := abs_of_pos (by positivity)
            rw [h8, h9]
            exact mul_le_mul_of_nonneg_right (hB j) (by positivity)
        _ = (((2 * n + 1) ^ 7 : ℕ) : ℤ) * ∑ j ∈ Finset.range (L + 1), (8 : ℤ) ^ j * 9 ^ (L - j) := by
            rw [Finset.mul_sum]
        _ ≤ (((2 * n + 1) ^ 7 : ℕ) : ℤ) * 9 ^ (L + 1) :=
            mul_le_mul_of_nonneg_left hgeo' (by positivity)
    have : ((r k).natAbs : ℤ) ≤ (RR n : ℤ) := by
      rw [Int.natCast_natAbs]
      refine habs.trans ?_
      have : ((2 * n + 1) ^ 7 : ℕ) ≤ 2 ^ (16 * n ^ 2) := hnat
      have h2 : (((2 * n + 1) ^ 7 : ℕ) : ℤ) ≤ 2 ^ (16 * n ^ 2) := by exact_mod_cast this
      simp only [RR]
      push_cast
      nlinarith [pow_pos (show (0 : ℤ) < 9 by norm_num) (L + 1)]
    exact_mod_cast this

theorem paidPairExists_proof (ε : ℕ → Bool) (n : ℕ) (hn : 2 ≤ n) : paidPairExists ε n := by
  obtain ⟨r0, hr0Λ, hr00, hr0n⟩ := exists_short_lattice ε n hn
  suffices H : ∀ d : ℕ, ∀ r ∈ latticeSet ε n, r ≠ 0 → supNorm n r ≤ RR n →
      (vecPoly n r).natDegree = d → paidPairExists ε n from H _ r0 hr0Λ hr00 hr0n rfl
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
    intro r hrΛ hr0 hrn hd
    by_cases hp : (pairA ε n r, pairB n r) = (0, 0)
    · have hmem : r ∈ pairZeroSet ε n := ⟨hrΛ, (Prod.mk.inj hp).1, (Prod.mk.inj hp).2⟩
      obtain ⟨s, hs, hrs⟩ := pairZero_to_factor ε n r hmem
      have hs0 : s ≠ 0 := by
        rintro rfl
        apply hr0
        rw [← vecPoly_eq_zero]
        simpa [vecPoly] using hrs
      obtain ⟨hdeg, hnorm⟩ := divisionDescends_proof n r s hrs hr0
      exact ih (vecPoly n s).natDegree (by omega) s (killSet_subset ε n hs) hs0
        (hnorm.trans hrn) rfl
    · exact ⟨r, hrΛ, hr0, hrn, hp⟩


/-! ### Integrality of the pair -/

theorem int_term (x y E : ℕ) (h : 2 * x + 5 * y ≤ E) :
    ∃ t : ℤ, (3 : ℚ) ^ E * (qBase ^ x * zPoint ^ y) = t := by
  refine ⟨2 ^ (3 * x + 7 * y) * 3 ^ (E - (2 * x + 5 * y)), ?_⟩
  have hE : E = (E - (2 * x + 5 * y)) + (2 * x + 5 * y) := by omega
  generalize E - (2 * x + 5 * y) = d at hE ⊢
  subst hE
  simp only [Collatz.L4471.qBase, Collatz.L4471.zPoint]
  rw [show (8 / 9 : ℚ) = 2 ^ 3 / 3 ^ 2 by norm_num, show (128 / 243 : ℚ) = 2 ^ 7 / 3 ^ 5 by norm_num,
    div_pow, div_pow, ← pow_mul, ← pow_mul, ← pow_mul, ← pow_mul]
  push_cast
  field_simp
  ring

theorem term_bound (n k j : ℕ) (hk : k ≤ 2 * n) (hj : k + j ≤ bigM n) (C : ℕ) (hC : C ≤ j) :
    2 * (k * bigM n + (j * (j - 1) / 2 + C)) + 5 * (k + j) ≤ EE n := by
  have hM : bigM n = 18 * n := rfl
  have h1 : 2 * (j * (j - 1) / 2) + j ≤ j * j := by
    rcases j with _ | j
    · simp
    · have := Nat.div_mul_le_self ((j + 1) * j) 2
      rw [Nat.add_sub_cancel]
      nlinarith
  unfold EE
  rw [hM] at hj ⊢
  generalize j * (j - 1) / 2 = d at h1 ⊢
  zify at *
  have h2 : (0 : ℤ) ≤ ((18 * n - k - j : ℤ)) * (18 * n - k + j + 6) := by
    apply mul_nonneg <;> omega
  rcases Nat.eq_zero_or_pos n with hn0 | hn0
  · subst hn0
    have : (k : ℤ) = 0 := by omega
    have : (j : ℤ) = 0 := by omega
    nlinarith
  · have h3 : (0 : ℤ) ≤ (2 * n - k : ℤ) * (2 * n + k - 1) := by
      apply mul_nonneg <;> omega
    nlinarith

theorem sum_int_mem {ι : Type} (s : Finset ι) (f : ι → ℚ)
    (h : ∀ i ∈ s, ∃ t : ℤ, f i = t) : ∃ t : ℤ, ∑ i ∈ s, f i = t := by
  have : ∑ i ∈ s, f i ∈ (Int.castRingHom ℚ).range :=
    Subring.sum_mem _ fun i hi => by
      obtain ⟨t, ht⟩ := h i hi
      exact ⟨t, by simp [ht]⟩
  obtain ⟨t, ht⟩ := this
  exact ⟨t, by simpa using ht.symm⟩

theorem pairB_int (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ∃ t : ℤ, pairB n r = t := by
  have hM : bigM n = 18 * n := rfl
  rw [pairB, eval_polyQ, Finset.mul_sum]
  refine sum_int_mem _ _ fun k _ => ?_
  have hk := k.isLt
  obtain ⟨t, ht⟩ := int_term ((k : ℕ) * bigM n) (k : ℕ) (EE n) (by
    unfold EE
    rw [hM]
    nlinarith)
  refine ⟨r k * t, ?_⟩
  push_cast
  rw [← ht]
  ring

theorem pairA_int (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ∃ t : ℤ, pairA ε n r = t := by
  have hM : bigM n = 18 * n := rfl
  rw [pairA, eval_polyP, Finset.mul_sum]
  refine sum_int_mem _ _ fun k _ => ?_
  have hk := k.isLt
  have : ∃ t : ℤ, (3 : ℚ) ^ EE n * truncVal ε (bigM n + 1) k * qBase ^ ((k : ℕ) * bigM n) = t := by
    rw [truncVal, Finset.mul_sum, Finset.sum_mul]
    refine sum_int_mem _ _ fun m hm => ?_
    have hm' := Finset.mem_range.mp hm
    by_cases hkm : (k : ℕ) ≤ m
    · rw [ite_eq_left hkm]
      have hC : prefixCount ε (m - k) ≤ m - k := by
        have := prefixCount_le_add ε 0 (m - k)
        simpa [prefixCount] using this
      obtain ⟨t, ht⟩ := int_term ((k : ℕ) * bigM n + ((m - k) * (m - k - 1) / 2 + prefixCount ε (m - k)))
        m (EE n) (by
          have := term_bound n k (m - k) (by omega) (by omega) _ hC
          rwa [show (k : ℕ) + (m - k) = m by omega] at this)
      refine ⟨t, ?_⟩
      rw [← ht, coeffA, pow_add]
      ring
    · rw [ite_eq_right_iff.mpr (fun h => absurd h hkm)]
      exact ⟨0, by simp⟩
  obtain ⟨t, ht⟩ := this
  refine ⟨r k * t, ?_⟩
  push_cast
  rw [← ht]
  ring


/-! ### Size bounds for the pair -/

theorem z_pos : 0 < zPoint := by norm_num [Collatz.L4471.zPoint]

theorem z_lt_one : zPoint < 1 := by norm_num [Collatz.L4471.zPoint]

theorem q_pos : 0 < qBase := by norm_num [Collatz.L4471.qBase]

theorem q_lt_one : qBase < 1 := by norm_num [Collatz.L4471.qBase]

theorem geom_z (L : ℕ) : ∑ m ∈ Finset.range L, zPoint ^ m ≤ 243 / 115 := by
  have h := geom_sum_mul_neg zPoint L
  have hz1 : 1 - zPoint = 115 / 243 := by norm_num [Collatz.L4471.zPoint]
  have hp : 0 ≤ zPoint ^ L := pow_nonneg z_pos.le L
  rw [hz1] at h
  linarith

theorem coeffA_pos (ε : ℕ → Bool) (j : ℕ) : 0 < coeffA ε j := pow_pos q_pos _

theorem coeffA_le_one (ε : ℕ → Bool) (j : ℕ) : coeffA ε j ≤ 1 := pow_le_one₀ q_pos.le q_lt_one.le

theorem truncVal_shift (ε : ℕ → Bool) (L k : ℕ) :
    truncVal ε (L + k) k = zPoint ^ k * truncVal ε L 0 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← add_assoc, Collatz.L4471.truncVal_succ, ih, pow_succ]
    ring

theorem truncVal_zero_bound (ε : ℕ → Bool) (L : ℕ) :
    0 ≤ truncVal ε L 0 ∧ truncVal ε L 0 ≤ 243 / 115 := by
  have h : truncVal ε L 0 = ∑ m ∈ Finset.range L, coeffA ε m * zPoint ^ m := by
    simp [truncVal]
  rw [h]
  refine ⟨Finset.sum_nonneg fun m _ => mul_nonneg (coeffA_pos ε m).le (pow_nonneg z_pos.le m), ?_⟩
  refine le_trans (Finset.sum_le_sum fun m _ => ?_) (geom_z L)
  calc coeffA ε m * zPoint ^ m ≤ 1 * zPoint ^ m :=
        mul_le_mul_of_nonneg_right (coeffA_le_one ε m) (pow_nonneg z_pos.le m)
    _ = zPoint ^ m := one_mul _

theorem abs_cast_le (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (k : Fin (2 * n + 1)) :
    |(r k : ℚ)| ≤ (supNorm n r : ℚ) := by
  have : (r k).natAbs ≤ supNorm n r := Finset.le_sup (f := fun k => (r k).natAbs) (Finset.mem_univ k)
  have h2 : (((r k).natAbs : ℕ) : ℚ) ≤ (supNorm n r : ℚ) := by exact_mod_cast this
  rwa [Nat.cast_natAbs, Int.cast_abs] at h2

theorem sum_zk_le (n : ℕ) : ∑ k : Fin (2 * n + 1), zPoint ^ (k : ℕ) ≤ 243 / 115 := by
  rw [Fin.sum_univ_eq_sum_range (fun k => zPoint ^ k)]
  exact geom_z _

theorem abs_eval_Q (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    |(polyQ n r).eval zPoint| ≤ (supNorm n r : ℚ) * (243 / 115) := by
  rw [eval_polyQ]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  calc ∑ k : Fin (2 * n + 1), |(r k : ℚ) * (qBase ^ ((k : ℕ) * bigM n) * zPoint ^ (k : ℕ))|
      ≤ ∑ k : Fin (2 * n + 1), (supNorm n r : ℚ) * zPoint ^ (k : ℕ) := by
        refine Finset.sum_le_sum fun k _ => ?_
        rw [abs_mul, abs_of_nonneg (mul_nonneg (pow_nonneg q_pos.le _) (pow_nonneg z_pos.le _))]
        have hq : qBase ^ ((k : ℕ) * bigM n) ≤ 1 := pow_le_one₀ q_pos.le q_lt_one.le
        have hzk : 0 ≤ zPoint ^ (k : ℕ) := pow_nonneg z_pos.le _
        calc |(r k : ℚ)| * (qBase ^ ((k : ℕ) * bigM n) * zPoint ^ (k : ℕ))
            ≤ (supNorm n r : ℚ) * (1 * zPoint ^ (k : ℕ)) := by
              apply mul_le_mul (abs_cast_le n r k) _
                (mul_nonneg (pow_nonneg q_pos.le _) hzk) (by positivity)
              exact mul_le_mul_of_nonneg_right hq hzk
          _ = _ := by ring
    _ = (supNorm n r : ℚ) * ∑ k : Fin (2 * n + 1), zPoint ^ (k : ℕ) := by rw [Finset.mul_sum]
    _ ≤ (supNorm n r : ℚ) * (243 / 115) :=
        mul_le_mul_of_nonneg_left (sum_zk_le n) (by positivity)

theorem abs_eval_P (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    |(polyP ε n r).eval zPoint| ≤ (supNorm n r : ℚ) * (243 / 115) ^ 2 := by
  have hM : bigM n = 18 * n := rfl
  rw [eval_polyP]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  calc ∑ k : Fin (2 * n + 1), |(r k : ℚ) * (qBase ^ ((k : ℕ) * bigM n) * truncVal ε (bigM n + 1) k)|
      ≤ ∑ k : Fin (2 * n + 1), (supNorm n r : ℚ) * (zPoint ^ (k : ℕ) * (243 / 115)) := by
        refine Finset.sum_le_sum fun k _ => ?_
        have hk := k.isLt
        have hT : truncVal ε (bigM n + 1) k = zPoint ^ (k : ℕ) * truncVal ε (bigM n + 1 - k) 0 := by
          rw [← truncVal_shift, show bigM n + 1 - (k : ℕ) + (k : ℕ) = bigM n + 1 by omega]
        have hb := truncVal_zero_bound ε (bigM n + 1 - k)
        have hTn : 0 ≤ truncVal ε (bigM n + 1) k := by
          rw [hT]; exact mul_nonneg (pow_nonneg z_pos.le _) hb.1
        have hTb : truncVal ε (bigM n + 1) k ≤ zPoint ^ (k : ℕ) * (243 / 115) := by
          rw [hT]; exact mul_le_mul_of_nonneg_left hb.2 (pow_nonneg z_pos.le _)
        have hq : qBase ^ ((k : ℕ) * bigM n) ≤ 1 := pow_le_one₀ q_pos.le q_lt_one.le
        rw [abs_mul, abs_of_nonneg (mul_nonneg (pow_nonneg q_pos.le _) hTn)]
        apply mul_le_mul (abs_cast_le n r k) _ (mul_nonneg (pow_nonneg q_pos.le _) hTn)
          (by positivity)
        calc qBase ^ ((k : ℕ) * bigM n) * truncVal ε (bigM n + 1) k
            ≤ 1 * (zPoint ^ (k : ℕ) * (243 / 115)) :=
              mul_le_mul hq hTb hTn (by norm_num)
          _ = _ := one_mul _
    _ = (supNorm n r : ℚ) * ((∑ k : Fin (2 * n + 1), zPoint ^ (k : ℕ)) * (243 / 115)) := by
        rw [Finset.sum_mul, Finset.mul_sum]
    _ ≤ (supNorm n r : ℚ) * ((243 / 115) * (243 / 115)) := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        exact mul_le_mul_of_nonneg_right (sum_zk_le n) (by norm_num)
    _ = _ := by ring


/-! ### The asymptotic inequality -/

theorem pow3_lt (e : ℕ) : 3 ^ e < 2 ^ (317 * (e / 200 + 1)) := by
  have h1 : (3 : ℕ) ^ 200 < 2 ^ 317 := by decide +kernel
  have h2 : 3 ^ (e % 200) < 2 ^ 317 :=
    lt_of_le_of_lt (Nat.pow_le_pow_right (by norm_num) (by omega : e % 200 ≤ 200)) h1
  calc 3 ^ e = (3 ^ 200) ^ (e / 200) * 3 ^ (e % 200) := by
        rw [← pow_mul, ← pow_add]; congr 1; omega
    _ ≤ (2 ^ 317) ^ (e / 200) * 3 ^ (e % 200) := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left h1.le _)
    _ < (2 ^ 317) ^ (e / 200) * 2 ^ 317 := Nat.mul_lt_mul_of_pos_left h2 (by positivity)
    _ = 2 ^ (317 * (e / 200 + 1)) := by
        rw [← pow_mul, ← pow_add, mul_add, mul_one]

theorem big_n_bound (W n : ℕ) (hn : 25 ≤ n) (hW : W < 2 ^ n) :
    5 * W * RR n * 3 ^ EE n < 2 ^ VV n := by
  have hRR : RR n * 3 ^ EE n = 3 ^ (2 * n ^ 2 + 2 + EE n) * 2 ^ (16 * n ^ 2) := by
    unfold RR
    rw [show (9 : ℕ) = 3 ^ 2 by norm_num, ← pow_mul, pow_add, pow_add]
    ring
  have h3 := pow3_lt (2 * n ^ 2 + 2 + EE n)
  have hexp : 3 + n + 317 * ((2 * n ^ 2 + 2 + EE n) / 200 + 1) + 16 * n ^ 2 ≤ VV n := by
    unfold EE VV
    obtain ⟨m, hm⟩ : ∃ m, m = n ^ 2 := ⟨_, rfl⟩
    have hmn : 25 * n ≤ m := by rw [hm]; nlinarith
    rw [← hm]
    omega
  calc 5 * W * RR n * 3 ^ EE n = 5 * W * (RR n * 3 ^ EE n) := by ring
    _ = 5 * W * (3 ^ (2 * n ^ 2 + 2 + EE n) * 2 ^ (16 * n ^ 2)) := by rw [hRR]
    _ ≤ 5 * 2 ^ n * (3 ^ (2 * n ^ 2 + 2 + EE n) * 2 ^ (16 * n ^ 2)) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hW.le)
    _ < 5 * 2 ^ n * (2 ^ (317 * ((2 * n ^ 2 + 2 + EE n) / 200 + 1)) * 2 ^ (16 * n ^ 2)) :=
        Nat.mul_lt_mul_of_pos_left (Nat.mul_lt_mul_of_pos_right h3 (by positivity)) (by positivity)
    _ ≤ 2 ^ 3 * 2 ^ n * (2 ^ (317 * ((2 * n ^ 2 + 2 + EE n) / 200 + 1)) * 2 ^ (16 * n ^ 2)) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by norm_num))
    _ = 2 ^ (3 + n + 317 * ((2 * n ^ 2 + 2 + EE n) / 200 + 1) + 16 * n ^ 2) := by
        rw [← pow_add, ← pow_add, ← pow_add]
        congr 1
        ring
    _ ≤ 2 ^ VV n := Nat.pow_le_pow_right (by norm_num) hexp


/-! ### The two-adic consumer -/

theorem norm_ratcast_of_val (x : ℚ) (hx : x ≠ 0) :
    ‖(x : ℚ_[2])‖ = (2 : ℝ) ^ (-padicValRat 2 x) := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero hx]
  push_cast
  simp

theorem padicValRat_z : padicValRat 2 zPoint = 7 := by
  have h128 : padicValRat 2 (128 : ℚ) = 7 := by
    have : (128 : ℚ) = ((2 ^ 7 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.prime_pow]; rfl
  have h243 : padicValRat 2 (243 : ℚ) = 0 := by
    have : (243 : ℚ) = ((243 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
  rw [Collatz.L4471.zPoint, padicValRat.div (by norm_num) (by norm_num), h128, h243]; rfl

theorem norm_q : ‖(qBase : ℚ_[2])‖ = (2 : ℝ) ^ (-3 : ℤ) := by
  rw [norm_ratcast_of_val _ qBase_ne_zero, Collatz.L4471.padicValRat_qBase]

theorem norm_z : ‖(zPoint : ℚ_[2])‖ = (2 : ℝ) ^ (-7 : ℤ) := by
  rw [norm_ratcast_of_val _ z_pos.ne', padicValRat_z]

/-- `‖m_i(r)‖ ≤ 1` whenever every exponent `u_(i-k)` is nonnegative. -/
theorem norm_rowVal_le (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℤ)
    (hi : ∀ k : Fin (2 * n + 1), 0 ≤ shiftExp ε n (i - (k : ℕ))) :
    ‖(rowVal ε n r i : ℚ_[2])‖ ≤ 1 := by
  rw [rowVal]
  push_cast
  refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg zero_le_one fun k _ => ?_
  rw [norm_mul]
  have h1 : ‖((r k : ℤ) : ℚ_[2])‖ ≤ 1 := Padic.norm_int_le_one _
  have h2 : ‖(qBase : ℚ_[2]) ^ shiftExp ε n (i - (k : ℕ))‖ ≤ 1 := by
    rw [norm_zpow, norm_q]
    exact zpow_le_one₀ (by positivity) (by norm_num) (hi k)
  calc ‖((r k : ℤ) : ℚ_[2])‖ * ‖(qBase : ℚ_[2]) ^ shiftExp ε n (i - (k : ℕ))‖ ≤ 1 * 1 :=
        mul_le_mul h1 h2 (norm_nonneg _) zero_le_one
    _ = 1 := one_mul 1


theorem truncVal_zero_eq (ε : ℕ → Bool) (L : ℕ) :
    truncVal ε L 0 = ∑ m ∈ Finset.range L, coeffA ε m * zPoint ^ m := by
  simp [truncVal]

theorem eval_polyP_alt (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    (polyP ε n r).eval zPoint = ∑ k : Fin (2 * n + 1),
      (r k : ℚ) * (qBase ^ ((k : ℕ) * bigM n) * zPoint ^ (k : ℕ)) *
        ∑ j ∈ Finset.range (bigM n + 1 - k), coeffA ε j * zPoint ^ j := by
  have hM : bigM n = 18 * n := rfl
  rw [eval_polyP]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hk := k.isLt
  have hT : truncVal ε (bigM n + 1) k = zPoint ^ (k : ℕ) * truncVal ε (bigM n + 1 - k) 0 := by
    rw [← truncVal_shift, show bigM n + 1 - (k : ℕ) + (k : ℕ) = bigM n + 1 by omega]
  rw [hT, truncVal_zero_eq]
  ring

theorem term_eq (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℕ) :
    ∑ k : Fin (2 * n + 1), ((r k : ℚ) * qBase ^ ((k : ℕ) * bigM n) * zPoint ^ (k : ℕ)) *
        (coeffA ε (i + (bigM n + 1 - k)) * zPoint ^ (i + (bigM n + 1 - k))) =
      zPoint ^ (bigM n + 1 + i) * (qBase ^ (kap ε n + (bigM n : ℤ) * ((i + 1 : ℕ) : ℤ)) *
        rowVal ε n r ((i + 1 : ℕ) : ℤ)) := by
  have hM : bigM n = 18 * n := rfl
  have hrow := coeff_QF_row ε n r ((i + 1 : ℕ) : ℤ) (by push_cast; omega)
  have ht : ((bigM n : ℤ) + ((i + 1 : ℕ) : ℤ)).toNat = bigM n + 1 + i := by omega
  rw [ht, coeff_QF] at hrow
  rw [← hrow, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hk := k.isLt
  rw [ite_eq_left (by omega), show bigM n + 1 + i - (k : ℕ) = i + (bigM n + 1 - k) by omega]
  have : zPoint ^ (bigM n + 1 + i) = zPoint ^ (k : ℕ) * zPoint ^ (i + (bigM n + 1 - k)) := by
    rw [← pow_add]; congr 1; omega
  rw [this]
  ring

theorem tail_hasSum (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (w : ℚ_[2])
    (hsum : HasSum (fun j : ℕ => ((coeffA ε j * zPoint ^ j : ℚ) : ℚ_[2])) w) :
    HasSum (fun i : ℕ => ((zPoint ^ (bigM n + 1 + i) * (qBase ^ (kap ε n + (bigM n : ℤ) *
        ((i + 1 : ℕ) : ℤ)) * rowVal ε n r ((i + 1 : ℕ) : ℤ)) : ℚ) : ℚ_[2]))
      (((polyQ n r).eval zPoint : ℚ) * w - (((polyP ε n r).eval zPoint : ℚ) : ℚ_[2])) := by
  set f : ℕ → ℚ_[2] := fun j => ((coeffA ε j * zPoint ^ j : ℚ) : ℚ_[2]) with hf
  set ρ : Fin (2 * n + 1) → ℚ_[2] :=
    fun k => (((r k : ℚ) * qBase ^ ((k : ℕ) * bigM n) * zPoint ^ (k : ℕ) : ℚ) : ℚ_[2]) with hρ
  have hk : ∀ k ∈ (Finset.univ : Finset (Fin (2 * n + 1))),
      HasSum (fun i : ℕ => ρ k * f (i + (bigM n + 1 - k)))
        (ρ k * (w - ∑ j ∈ Finset.range (bigM n + 1 - k), f j)) := fun k _ =>
    ((hasSum_nat_add_iff' (bigM n + 1 - (k : ℕ))).mpr hsum).mul_left (ρ k)
  have h := hasSum_sum hk
  have hfun : (fun i : ℕ => ((zPoint ^ (bigM n + 1 + i) * (qBase ^ (kap ε n + (bigM n : ℤ) *
        ((i + 1 : ℕ) : ℤ)) * rowVal ε n r ((i + 1 : ℕ) : ℤ)) : ℚ) : ℚ_[2])) =
      fun i => ∑ k : Fin (2 * n + 1), ρ k * f (i + (bigM n + 1 - k)) := by
    funext i
    rw [← term_eq ε n r i]
    simp only [hρ, hf]
    push_cast
    rfl
  have hval : (((polyQ n r).eval zPoint : ℚ) : ℚ_[2]) * w - (((polyP ε n r).eval zPoint : ℚ) : ℚ_[2]) =
      ∑ k : Fin (2 * n + 1), ρ k * (w - ∑ j ∈ Finset.range (bigM n + 1 - k), f j) := by
    rw [eval_polyQ, eval_polyP_alt]
    simp only [hρ, hf]
    push_cast
    rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun x _ => by ring
  rw [hfun, hval]
  exact h


theorem expo_bound (ε : ℕ → Bool) (n i : ℕ) (hi : n ≤ i) :
    (VV n : ℤ) ≤ 7 * ((bigM n + 1 + i : ℕ) : ℤ) + 3 * (kap ε n + (bigM n : ℤ) * ((i + 1 : ℕ) : ℤ)) := by
  have h := int_half ((bigM n : ℤ))
  have hC : (0 : ℤ) ≤ (prefixCount ε (bigM n) : ℤ) := Int.natCast_nonneg _
  have hM : (bigM n : ℤ) = 18 * n := by simp [bigM]
  unfold VV kap
  rw [hM] at h ⊢
  push_cast
  have hn : (0 : ℤ) ≤ n := Int.natCast_nonneg _
  have hin : (n : ℤ) ≤ i := by exact_mod_cast hi
  nlinarith [mul_nonneg hn (sub_nonneg.mpr hin)]

theorem norm_three : ‖((3 : ℚ) : ℚ_[2])‖ = 1 := by
  rw [norm_ratcast_of_val _ (by norm_num)]
  have : padicValRat 2 (3 : ℚ) = 0 := by
    have : (3 : ℚ) = ((3 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
  rw [this]; simp

theorem tau_norm_le (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (hr : r ∈ latticeSet ε n)
    (i : ℕ) :
    ‖((zPoint ^ (bigM n + 1 + i) * (qBase ^ (kap ε n + (bigM n : ℤ) * ((i + 1 : ℕ) : ℤ)) *
        rowVal ε n r ((i + 1 : ℕ) : ℤ)) : ℚ) : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-(VV n : ℤ)) := by
  have hM : bigM n = 18 * n := rfl
  by_cases hi : i + 1 ≤ n
  · rw [hr (i + 1) (by omega) hi]
    simp
  · have hm : ‖(rowVal ε n r ((i + 1 : ℕ) : ℤ) : ℚ_[2])‖ ≤ 1 := by
      apply norm_rowVal_le
      intro k
      apply shiftExp_nonneg
      have := k.isLt
      omega
    simp only [Rat.cast_mul, Rat.cast_pow, Rat.cast_zpow]
    rw [norm_mul, norm_mul, norm_pow, norm_zpow, norm_z, norm_q]
    have h1 : ((2 : ℝ) ^ (-7 : ℤ)) ^ (bigM n + 1 + i) = (2 : ℝ) ^ (-7 * ((bigM n + 1 + i : ℕ) : ℤ)) := by
      rw [← zpow_natCast, ← zpow_mul]
    have h2 : ((2 : ℝ) ^ (-3 : ℤ)) ^ (kap ε n + (bigM n : ℤ) * ((i + 1 : ℕ) : ℤ)) =
        (2 : ℝ) ^ (-3 * (kap ε n + (bigM n : ℤ) * ((i + 1 : ℕ) : ℤ))) := by
      rw [← zpow_mul]
    rw [h1, h2]
    calc (2 : ℝ) ^ (-7 * ((bigM n + 1 + i : ℕ) : ℤ)) *
          ((2 : ℝ) ^ (-3 * (kap ε n + (bigM n : ℤ) * ((i + 1 : ℕ) : ℤ))) *
            ‖(rowVal ε n r ((i + 1 : ℕ) : ℤ) : ℚ_[2])‖)
        ≤ (2 : ℝ) ^ (-7 * ((bigM n + 1 + i : ℕ) : ℤ)) *
          ((2 : ℝ) ^ (-3 * (kap ε n + (bigM n : ℤ) * ((i + 1 : ℕ) : ℤ))) * 1) := by
          gcongr
      _ = (2 : ℝ) ^ (-7 * ((bigM n + 1 + i : ℕ) : ℤ) + -3 * (kap ε n + (bigM n : ℤ) * ((i + 1 : ℕ) : ℤ))) := by
          rw [mul_one, ← zpow_add₀ (by norm_num)]
      _ ≤ (2 : ℝ) ^ (-(VV n : ℤ)) := by
          apply zpow_le_zpow_right₀ (by norm_num)
          have := expo_bound ε n i (by omega)
          linarith


theorem D_norm_le (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (hr : r ∈ latticeSet ε n)
    (w : ℚ_[2]) (hsum : HasSum (fun j : ℕ => ((coeffA ε j * zPoint ^ j : ℚ) : ℚ_[2])) w) :
    ‖(((polyQ n r).eval zPoint : ℚ) : ℚ_[2]) * w - (((polyP ε n r).eval zPoint : ℚ) : ℚ_[2])‖ ≤
      (2 : ℝ) ^ (-(VV n : ℤ)) := by
  have h := tail_hasSum ε n r w hsum
  have hlim := (h.tendsto_sum_nat).norm
  refine le_of_tendsto' hlim fun N => ?_
  exact IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity)
    fun i _ => tau_norm_le ε n r hr i

theorem integerSource_proof (ε : ℕ → Bool) : integerSource ε := by
  intro w hsum
  refine ⟨max 25 (w.natAbs + 1), fun n hn r hrΛ hrn => ?_⟩
  have hn25 : 25 ≤ n := le_trans (le_max_left _ _) hn
  have hWn : w.natAbs + 1 ≤ n := le_trans (le_max_right _ _) hn
  obtain ⟨ZA, hZA⟩ := pairA_int ε n r
  obtain ⟨ZB, hZB⟩ := pairB_int n r
  suffices hΔ : ZA - w * ZB = 0 by
    rw [hZA, hZB]
    have : (ZA : ℚ) - w * ZB = 0 := by exact_mod_cast hΔ
    linarith
  -- the two-adic bound
  have hD := D_norm_le ε n r hrΛ _ hsum
  have hnorm : ‖(((ZA - w * ZB : ℤ) : ℚ) : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-(VV n : ℤ)) := by
    have e : (((ZA - w * ZB : ℤ) : ℚ) : ℚ_[2]) = -(((3 : ℚ) : ℚ_[2]) ^ EE n *
        ((((polyQ n r).eval zPoint : ℚ) : ℚ_[2]) * (w : ℚ_[2]) -
          (((polyP ε n r).eval zPoint : ℚ) : ℚ_[2]))) := by
      have hA : (ZA : ℚ) = 3 ^ EE n * (polyP ε n r).eval zPoint := by rw [← hZA, pairA]
      have hB : (ZB : ℚ) = 3 ^ EE n * (polyQ n r).eval zPoint := by rw [← hZB, pairB]
      have : (((ZA - w * ZB : ℤ) : ℚ)) = -(3 ^ EE n * (((polyQ n r).eval zPoint : ℚ) * w -
          (polyP ε n r).eval zPoint)) := by
        push_cast
        rw [hA, hB]
        ring
      rw [this]
      push_cast
      rfl
    rw [e, norm_neg, norm_mul, norm_pow]
    have h3 : ‖((3 : ℚ) : ℚ_[2])‖ = 1 := norm_three
    rw [h3, one_pow, one_mul]
    exact hD
  have hdvd : (((2 ^ VV n : ℕ) : ℤ)) ∣ ZA - w * ZB := by
    rw [padicNorm.dvd_iff_norm_le]
    have := hnorm
    rw [Padic.eq_padicNorm] at this
    have h2 : padicNorm 2 (((ZA - w * ZB : ℤ)) : ℚ) ≤ ((2 : ℚ) ^ (-(VV n : ℤ))) := by
      have h4 : ((padicNorm 2 (((ZA - w * ZB : ℤ)) : ℚ) : ℚ) : ℝ) ≤
          (((2 : ℚ) ^ (-(VV n : ℤ)) : ℚ) : ℝ) := by
        rw [Rat.cast_zpow, Rat.cast_ofNat]; exact this
      exact Rat.cast_le.mp h4
    simpa using h2
  -- the size bound
  have hsn : (supNorm n r : ℚ) ≤ (RR n : ℚ) := by exact_mod_cast hrn
  have hAb := abs_eval_P ε n r
  have hBb := abs_eval_Q n r
  have h3E : (0 : ℚ) < 3 ^ EE n := by positivity
  have hZAb : |(ZA : ℚ)| ≤ 3 ^ EE n * ((supNorm n r : ℚ) * (243 / 115) ^ 2) := by
    have : (ZA : ℚ) = 3 ^ EE n * (polyP ε n r).eval zPoint := by rw [← hZA, pairA]
    rw [this, abs_mul, abs_of_pos h3E]
    exact mul_le_mul_of_nonneg_left hAb h3E.le
  have hZBb : |(ZB : ℚ)| ≤ 3 ^ EE n * ((supNorm n r : ℚ) * (243 / 115)) := by
    have : (ZB : ℚ) = 3 ^ EE n * (polyQ n r).eval zPoint := by rw [← hZB, pairB]
    rw [this, abs_mul, abs_of_pos h3E]
    exact mul_le_mul_of_nonneg_left hBb h3E.le
  have hbig := big_n_bound (w.natAbs + 1) n hn25
    (lt_of_lt_of_le (Nat.lt_two_pow_self (n := w.natAbs + 1)) (Nat.pow_le_pow_right (by norm_num) hWn))
  have hbig' : (5 : ℚ) * ((w.natAbs : ℚ) + 1) * (RR n : ℚ) * 3 ^ EE n < 2 ^ VV n := by
    exact_mod_cast hbig
  have hsq : ((243 : ℚ) / 115) ^ 2 ≤ 5 := by norm_num
  have hlin : (243 : ℚ) / 115 ≤ 5 := by norm_num
  have habsΔ : |((ZA - w * ZB : ℤ) : ℚ)| < 2 ^ VV n := by
    push_cast
    have hw : |(w : ℚ)| = (w.natAbs : ℚ) := by
      rw [← Int.cast_abs, Int.abs_eq_natAbs]
      exact Int.cast_natCast _
    calc |(ZA : ℚ) - w * ZB| ≤ |(ZA : ℚ)| + |(w : ℚ)| * |(ZB : ℚ)| := by
          calc |(ZA : ℚ) - w * ZB| ≤ |(ZA : ℚ)| + |(w : ℚ) * ZB| := abs_sub _ _
            _ = _ := by rw [abs_mul]
      _ ≤ 3 ^ EE n * ((supNorm n r : ℚ) * (243 / 115) ^ 2) +
            (w.natAbs : ℚ) * (3 ^ EE n * ((supNorm n r : ℚ) * (243 / 115))) := by
          rw [← hw]
          gcongr
      _ ≤ 3 ^ EE n * ((RR n : ℚ) * 5) + (w.natAbs : ℚ) * (3 ^ EE n * ((RR n : ℚ) * 5)) := by
          have h0 : (0 : ℚ) ≤ (supNorm n r : ℚ) := Nat.cast_nonneg _
          have e1 : (supNorm n r : ℚ) * (243 / 115) ^ 2 ≤ (RR n : ℚ) * 5 :=
            (mul_le_mul_of_nonneg_right hsn (by positivity)).trans
              (mul_le_mul_of_nonneg_left hsq (Nat.cast_nonneg _))
          have e2 : (supNorm n r : ℚ) * (243 / 115) ≤ (RR n : ℚ) * 5 :=
            (mul_le_mul_of_nonneg_right hsn (by positivity)).trans
              (mul_le_mul_of_nonneg_left hlin (Nat.cast_nonneg _))
          gcongr
      _ = 5 * ((w.natAbs : ℚ) + 1) * (RR n : ℚ) * 3 ^ EE n := by ring
      _ < 2 ^ VV n := hbig'
  have habsZ : |ZA - w * ZB| < ((2 ^ VV n : ℕ) : ℤ) := by
    have : ((|ZA - w * ZB| : ℤ) : ℚ) < (((2 ^ VV n : ℕ) : ℤ) : ℚ) := by
      rw [Int.cast_abs]
      simpa using habsΔ
    exact_mod_cast this
  exact Int.eq_zero_of_abs_lt_dvd hdvd habsZ


/-! ### The first-live-head test -/

/-- `D_j = j² + 4j + 2 C_j`, the three-adic size of `a_j z^j` per unit of the column. -/
def Dj (ε : ℕ → Bool) (j : ℕ) : ℕ := j * j + 4 * j + 2 * prefixCount ε j

theorem Dj_gap (ε : ℕ → Bool) {j j' : ℕ} (h : j < j') : Dj ε j + (2 * j' + 3) ≤ Dj ε j' := by
  induction j', h using Nat.le_induction with
  | base =>
    simp only [Dj, prefixCount_succ]
    nlinarith
  | succ j' hj ih =>
    simp only [Dj, prefixCount_succ] at ih ⊢
    nlinarith

theorem padicValRat_q3 : padicValRat 3 qBase = -2 := by
  have h8 : padicValRat 3 (8 : ℚ) = 0 := by
    have : (8 : ℚ) = ((8 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
  have h9 : padicValRat 3 (9 : ℚ) = 2 := by
    have : (9 : ℚ) = ((3 ^ 2 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.prime_pow]; rfl
  rw [Collatz.L4471.qBase, padicValRat.div (by norm_num) (by norm_num), h8, h9]; rfl

theorem padicValRat_z3 : padicValRat 3 zPoint = -5 := by
  have h128 : padicValRat 3 (128 : ℚ) = 0 := by
    have : (128 : ℚ) = ((128 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
  have h243 : padicValRat 3 (243 : ℚ) = 5 := by
    have : (243 : ℚ) = ((3 ^ 5 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.prime_pow]; rfl
  rw [Collatz.L4471.zPoint, padicValRat.div (by norm_num) (by norm_num), h128, h243]; rfl

theorem padicValRat_coeffA3 (ε : ℕ → Bool) (j : ℕ) :
    padicValRat 3 (coeffA ε j) = -2 * ((j * (j - 1) / 2 + prefixCount ε j : ℕ) : ℤ) := by
  rw [coeffA, padicValRat.pow qBase, padicValRat_q3]
  ring

theorem val_term (ε : ℕ → Bool) (n : ℕ) (x : ℤ) (hx : x ≠ 0) (k j : ℕ) :
    padicValRat 3 ((x : ℚ) * (qBase ^ (k * bigM n) * (coeffA ε j * zPoint ^ (k + j)))) =
      padicValRat 3 (x : ℚ) - ((k * (2 * bigM n + 5) + Dj ε j : ℕ) : ℤ) := by
  have hx' : (x : ℚ) ≠ 0 := by exact_mod_cast hx
  have hqk : qBase ^ (k * bigM n) ≠ 0 := pow_ne_zero _ qBase_ne_zero
  have haj : coeffA ε j ≠ 0 := coeffA_ne_zero ε j
  have hzk : zPoint ^ (k + j) ≠ 0 := pow_ne_zero _ z_pos.ne'
  rw [padicValRat.mul hx' (mul_ne_zero hqk (mul_ne_zero haj hzk)),
    padicValRat.mul hqk (mul_ne_zero haj hzk), padicValRat.mul haj hzk,
    padicValRat.pow qBase, padicValRat.pow zPoint, padicValRat_q3, padicValRat_z3,
    padicValRat_coeffA3]
  have h1 := nat_tri_cast j
  have h2 := int_half (j : ℤ)
  unfold Dj
  simp only [Nat.cast_add, h1]
  push_cast
  nlinarith


/-- The `(m, k)` entry of the row decomposition of `P_r(z)`. -/
noncomputable def Wt (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (m : ℕ)
    (k : Fin (2 * n + 1)) : ℚ :=
  (r k : ℚ) * (qBase ^ ((k : ℕ) * bigM n) *
    ((if (k : ℕ) ≤ m then coeffA ε (m - k) else 0) * zPoint ^ m))

theorem eval_polyP_rows (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    (polyP ε n r).eval zPoint =
      ∑ m ∈ Finset.range (bigM n + 1), ∑ k : Fin (2 * n + 1), Wt ε n r m k := by
  rw [eval_polyP, Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [truncVal, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun m _ => ?_
  simp only [Wt]

theorem row_sum (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℤ)
    (hi : 2 * (n : ℤ) ≤ (bigM n : ℤ) + i) :
    ∑ k : Fin (2 * n + 1), Wt ε n r ((bigM n : ℤ) + i).toNat k =
      zPoint ^ ((bigM n : ℤ) + i).toNat * (qBase ^ (kap ε n + (bigM n : ℤ) * i) * rowVal ε n r i) := by
  rw [← coeff_QF_row ε n r i hi, coeff_QF, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [Wt]
  ring

theorem P_decomp (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (J : ℕ)
    (hJ : J + 2 * n ≤ bigM n - 2)
    (hz : ∀ i : ℤ, 1 - (J : ℤ) ≤ i → i ≤ 0 → rowVal ε n r i = 0) :
    (polyP ε n r).eval zPoint =
      zPoint ^ (bigM n - J) * (qBase ^ (kap ε n + (bigM n : ℤ) * (-(J : ℤ))) *
        rowVal ε n r (-(J : ℤ))) +
      ∑ m ∈ Finset.range (bigM n - J), ∑ k : Fin (2 * n + 1), Wt ε n r m k := by
  have hMJ : J ≤ bigM n := by omega
  rw [eval_polyP_rows, ← Finset.sum_range_add_sum_Ico _ (show bigM n - J ≤ bigM n + 1 by omega),
    Finset.sum_eq_sum_Ico_succ_bot (show bigM n - J < bigM n + 1 by omega)]
  have hhead : ∑ k : Fin (2 * n + 1), Wt ε n r (bigM n - J) k =
      zPoint ^ (bigM n - J) * (qBase ^ (kap ε n + (bigM n : ℤ) * (-(J : ℤ))) *
        rowVal ε n r (-(J : ℤ))) := by
    have h := row_sum ε n r (-(J : ℤ)) (by omega)
    have e : ((bigM n : ℤ) + -(J : ℤ)).toNat = bigM n - J := by omega
    rw [e] at h
    exact h
  have hhigh : ∑ m ∈ Finset.Ico (bigM n - J + 1) (bigM n + 1),
      ∑ k : Fin (2 * n + 1), Wt ε n r m k = 0 := by
    refine Finset.sum_eq_zero fun m hm => ?_
    have hm' := Finset.mem_Ico.mp hm
    have h := row_sum ε n r ((m : ℤ) - bigM n) (by omega)
    have e : ((bigM n : ℤ) + ((m : ℤ) - bigM n)).toNat = m := by omega
    rw [e, hz _ (by omega) (by omega), mul_zero, mul_zero] at h
    exact h
  rw [hhigh, hhead]
  ring


theorem n3_eq (x : ℚ) (hx : x ≠ 0) : padicNorm 3 x = (3 : ℚ) ^ (-padicValRat 3 x) := by
  have := padicNorm.eq_zpow_of_nonzero (p := 3) hx
  simpa using this

/-- The head row's contribution `z^(M-J) q^(κ - MJ) m_(-J)(r)`. -/
noncomputable def Hhead (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (J : ℕ) : ℚ :=
  zPoint ^ (bigM n - J) * (qBase ^ (kap ε n + (bigM n : ℤ) * (-(J : ℤ))) *
    rowVal ε n r (-(J : ℤ)))

theorem Hhead_val (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (J : ℕ)
    (hne : rowVal ε n r (-(J : ℤ)) ≠ 0) :
    Hhead ε n r J ≠ 0 ∧ padicValRat 3 (Hhead ε n r J) =
      -5 * ((bigM n - J : ℕ) : ℤ) - 2 * (kap ε n + (bigM n : ℤ) * (-(J : ℤ))) +
        padicValRat 3 (rowVal ε n r (-(J : ℤ))) := by
  have h1 : zPoint ^ (bigM n - J) ≠ 0 := pow_ne_zero _ z_pos.ne'
  have h2 : qBase ^ (kap ε n + (bigM n : ℤ) * (-(J : ℤ))) ≠ 0 := zpow_ne_zero _ qBase_ne_zero
  refine ⟨mul_ne_zero h1 (mul_ne_zero h2 hne), ?_⟩
  rw [Hhead, padicValRat.mul h1 (mul_ne_zero h2 hne), padicValRat.mul h2 hne, padicValRat.pow zPoint,
    padicValRat.zpow, padicValRat_z3, padicValRat_q3]
  ring

theorem tau_le (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (J : ℕ) (k : Fin (2 * n + 1))
    (hk : r k ≠ 0) :
    headTau ε n r J ≤ padicValRat 3 (r k : ℚ) - 2 * shiftExp ε n (-(J : ℤ) - (k : ℕ)) := by
  unfold headTau
  apply csInf_le
  · refine Set.Finite.bddBelow ?_
    refine (Set.finite_range (fun k : Fin (2 * n + 1) =>
      padicValRat 3 (r k : ℚ) - 2 * shiftExp ε n (-(J : ℤ) - (k : ℕ)))).subset ?_
    rintro t ⟨k, -, rfl⟩
    exact ⟨k, rfl⟩
  · exact ⟨k, hk, rfl⟩

theorem F2 (ε : ℕ → Bool) (n J k : ℕ) (hk : J + k ≤ bigM n) :
    ((k * (2 * bigM n + 5) + Dj ε (bigM n - J - k) : ℕ) : ℤ) =
      5 * ((bigM n : ℤ) - J) + 2 * (kap ε n - (bigM n : ℤ) * J) +
        2 * shiftExp ε n (-(J : ℤ) - (k : ℕ)) := by
  have hidx : ((bigM n : ℤ) + (-(J : ℤ) - (k : ℕ))).toNat = bigM n - J - k := by omega
  have h1 := int_half (bigM n : ℤ)
  have h2 := int_half (-(J : ℤ) - (k : ℕ))
  unfold shiftExp kap Dj
  rw [hidx]
  have hj : ((bigM n - J - k : ℕ) : ℤ) = (bigM n : ℤ) - J - k := by omega
  push_cast
  rw [hj]
  nlinarith


theorem Wt_norm_lt (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (J : ℕ)
    (_hJ : J + 2 * n ≤ bigM n - 2) (hne : rowVal ε n r (-(J : ℤ)) ≠ 0)
    (hδ : headDelta ε n r J < headMu n J) (m : ℕ) (hm : m < bigM n - J)
    (k : Fin (2 * n + 1)) :
    padicNorm 3 (Wt ε n r m k) < padicNorm 3 (Hhead ε n r J) := by
  obtain ⟨hH0, hHv⟩ := Hhead_val ε n r J hne
  have hHpos : 0 < padicNorm 3 (Hhead ε n r J) :=
    lt_of_le_of_ne (padicNorm.nonneg _) (Ne.symm (padicNorm.nonzero hH0))
  have hk := k.isLt
  by_cases hkm : (k : ℕ) ≤ m
  swap
  · have : Wt ε n r m k = 0 := by simp [Wt, hkm]
    rw [this, padicNorm.zero]
    exact hHpos
  by_cases hrk : r k = 0
  · have : Wt ε n r m k = 0 := by simp [Wt, hrk]
    rw [this, padicNorm.zero]
    exact hHpos
  have hW : Wt ε n r m k = (r k : ℚ) * (qBase ^ ((k : ℕ) * bigM n) *
      (coeffA ε (m - k) * zPoint ^ ((k : ℕ) + (m - k)))) := by
    simp only [Wt, ite_eq_left hkm]
    rw [show (k : ℕ) + (m - k) = m by omega]
  have hWv := val_term ε n (r k) hrk k (m - k)
  have hWne : Wt ε n r m k ≠ 0 := by
    rw [hW]
    exact mul_ne_zero (by exact_mod_cast hrk) (mul_ne_zero (pow_ne_zero _ qBase_ne_zero)
      (mul_ne_zero (coeffA_ne_zero ε _) (pow_ne_zero _ z_pos.ne')))
  rw [n3_eq _ hWne, n3_eq _ hH0]
  apply zpow_lt_zpow_right₀ (by norm_num)
  rw [hW, hWv, hHv]
  have hdel : padicValRat 3 (rowVal ε n r (-(J : ℤ))) = headDelta ε n r J + headTau ε n r J := by
    unfold headDelta; ring
  rw [hdel]
  have htau := tau_le ε n r J k hrk
  have hgap := Dj_gap ε (show m - (k : ℕ) < bigM n - J - k by omega)
  have hF2 := F2 ε n J k (by omega)
  have hmu : headMu n J ≤ 2 * ((bigM n - J - k : ℕ) : ℤ) + 3 := by
    unfold headMu
    omega
  have hgap' : ((Dj ε (m - k) : ℕ) : ℤ) + (2 * ((bigM n - J - k : ℕ) : ℤ) + 3) ≤
      ((Dj ε (bigM n - J - k) : ℕ) : ℤ) := by exact_mod_cast hgap
  have hcast : (((bigM n - J : ℕ)) : ℤ) = (bigM n : ℤ) - J := by omega
  rw [hcast]
  push_cast at hF2 ⊢
  linarith


theorem headTest_proof (ε : ℕ → Bool) (n : ℕ) (hn : 2 ≤ n) : headTest ε n := by
  intro r J hJ hz hne hδ hQ
  have hM : bigM n = 18 * n := rfl
  have hdec := P_decomp ε n r J hJ hz
  obtain ⟨hH0, hHv⟩ := Hhead_val ε n r J hne
  have hHpos : 0 < padicNorm 3 (Hhead ε n r J) :=
    lt_of_le_of_ne (padicNorm.nonneg _) (Ne.symm (padicNorm.nonzero hH0))
  set R : ℚ := ∑ m ∈ Finset.range (bigM n - J), ∑ k : Fin (2 * n + 1), Wt ε n r m k with hR
  have hRlt : padicNorm 3 R < padicNorm 3 (Hhead ε n r J) :=
    padicNorm.sum_lt' (fun m hm => padicNorm.sum_lt' (fun k _ =>
      Wt_norm_lt ε n r J hJ hne hδ m (Finset.mem_range.mp hm) k) hHpos) hHpos
  have hP : (polyP ε n r).eval zPoint = Hhead ε n r J + R := hdec
  have hPnorm : padicNorm 3 ((polyP ε n r).eval zPoint) = padicNorm 3 (Hhead ε n r J) := by
    rw [hP, padicNorm.add_eq_max_of_ne (ne_of_gt hRlt)]
    exact max_eq_left hRlt.le
  have hP0 : (polyP ε n r).eval zPoint ≠ 0 := by
    intro h
    rw [h, padicNorm.zero] at hPnorm
    exact (ne_of_gt hHpos) hPnorm.symm
  refine ⟨hP0, ?_⟩
  -- the denominator
  have hr0 : ∃ k, r k ≠ 0 := by
    by_contra hcon
    have hcon' : ∀ k, r k = 0 := fun k => by_contra fun h => hcon ⟨k, h⟩
    apply hne
    rw [rowVal]
    exact Finset.sum_eq_zero fun k _ => by simp [hcon' k]
  set Qt : Fin (2 * n + 1) → ℚ := fun k =>
    (r k : ℚ) * (qBase ^ ((k : ℕ) * bigM n) * zPoint ^ (k : ℕ)) with hQt
  obtain ⟨k', -, hk'⟩ := Finset.exists_max_image Finset.univ (fun k => padicNorm 3 (Qt k))
    ⟨0, Finset.mem_univ _⟩
  have hQnorm : padicNorm 3 ((polyQ n r).eval zPoint) ≤ padicNorm 3 (Qt k') := by
    rw [eval_polyQ]
    exact padicNorm.sum_le' (fun k _ => hk' k (Finset.mem_univ k)) (padicNorm.nonneg _)
  obtain ⟨k0, hk0⟩ := hr0
  have hQt0 : ∀ k, r k ≠ 0 → Qt k ≠ 0 := fun k hk =>
    mul_ne_zero (by exact_mod_cast hk) (mul_ne_zero (pow_ne_zero _ qBase_ne_zero)
      (pow_ne_zero _ z_pos.ne'))
  have hrk' : r k' ≠ 0 := by
    intro h0
    have h1 := hk' k0 (Finset.mem_univ _)
    have : Qt k' = 0 := by simp [hQt, h0]
    simp only [this, padicNorm.zero] at h1
    exact (padicNorm.nonzero (hQt0 k0 hk0)) (le_antisymm h1 (padicNorm.nonneg _))
  have hQk'ne := hQt0 k' hrk'
  have hQk'v : padicValRat 3 (Qt k') = padicValRat 3 (r k' : ℚ) - (((k' : ℕ) * (2 * bigM n + 5) : ℕ) : ℤ) := by
    have h1 : (r k' : ℚ) ≠ 0 := by exact_mod_cast hrk'
    simp only [hQt]
    rw [padicValRat.mul h1 (mul_ne_zero (pow_ne_zero _ qBase_ne_zero) (pow_ne_zero _ z_pos.ne')),
      padicValRat.mul (pow_ne_zero _ qBase_ne_zero) (pow_ne_zero _ z_pos.ne'),
      padicValRat.pow qBase, padicValRat.pow zPoint, padicValRat_q3, padicValRat_z3]
    push_cast
    ring
  -- comparison of the exponents
  have hdel : padicValRat 3 (rowVal ε n r (-(J : ℤ))) = headDelta ε n r J + headTau ε n r J := by
    unfold headDelta; ring
  have hk'lt := k'.isLt
  have htau := tau_le ε n r J k' hrk'
  have hF2 := F2 ε n J k' (by omega)
  have hmu : headMu n J ≤ 2 * ((bigM n - J - k' : ℕ) : ℤ) + 3 := by
    unfold headMu
    omega
  have hk'2 : (k' : ℕ) ≤ 2 * n := by omega
  have hs2 : 2 ≤ bigM n - J - (k' : ℕ) := by omega
  have hDs : 2 * ((bigM n - J - k' : ℕ) : ℤ) + 3 ≤ ((Dj ε (bigM n - J - k') : ℕ) : ℤ) := by
    unfold Dj
    push_cast
    have : (2 : ℤ) ≤ ((bigM n - J - k' : ℕ) : ℤ) := by exact_mod_cast hs2
    nlinarith [Int.natCast_nonneg (prefixCount ε (bigM n - J - k'))]
  have hcast : (((bigM n - J : ℕ)) : ℤ) = (bigM n : ℤ) - J := by omega
  have hlt : padicNorm 3 (Qt k') < padicNorm 3 (Hhead ε n r J) := by
    rw [n3_eq _ hQk'ne, n3_eq _ hH0]
    apply zpow_lt_zpow_right₀ (by norm_num)
    rw [hQk'v, hHv, hdel, hcast]
    push_cast at hF2 ⊢
    linarith
  -- conclude
  have hQpos : 0 < padicNorm 3 ((polyQ n r).eval zPoint) :=
    lt_of_le_of_ne (padicNorm.nonneg _) (Ne.symm (padicNorm.nonzero hQ))
  have hgt : 1 < padicNorm 3 ((polyP ε n r).eval zPoint / (polyQ n r).eval zPoint) := by
    rw [padicNorm.div, hPnorm, one_lt_div hQpos]
    exact lt_of_le_of_lt hQnorm hlt
  have hne0 : (polyP ε n r).eval zPoint / (polyQ n r).eval zPoint ≠ 0 := div_ne_zero hP0 hQ
  rw [n3_eq _ hne0] at hgt
  by_contra hnn
  have hnn' := not_lt.mp hnn
  have : (3 : ℚ) ^ (-padicValRat 3 ((polyP ε n r).eval zPoint / (polyQ n r).eval zPoint)) ≤ 1 :=
    zpow_le_one_of_nonpos₀ (by norm_num) (by omega)
  linarith


/-! ### The claim -/

theorem claim : statement := by
  intro ε
  refine ⟨fun n hn => ⟨latticeRank_proof ε n (by omega), pairRank_proof ε n hn,
    pairZeroFactor_proof ε n, divisionDescends_proof n, paidPairExists_proof ε n hn,
    headTest_proof ε n hn⟩, integerSource_proof ε⟩

end Collatz.L4493
