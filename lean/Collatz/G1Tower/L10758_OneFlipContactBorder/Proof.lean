/-
Collatz/G1Tower/L10758_OneFlipContactBorder/Proof.lean -- proof of claim
L10758.

Wiki claim: wiki/theory/g1_tower/L10758_one_flip_contact_border (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Trace pairing: for a generator `g` of `F_(2^r)^*`, the powers
  `g^s, ..., g^(s+r-1)` span `F_(2^r)` over `F_2`, so the trace form is
  nondegenerate on them (`pow_span_top`, `trace_shift_zero`).
* Bits: `epsilon_j = 1 - 2 u_j` with `u_j` the trace bit plus the flip at
  `j = c` (`ub`, `eps_eq`, `ub_cast`).
* Border independence (`border_independent`): the modulo-two row relation
  (1) of the prose proof, by `r` successive differences, trace
  nondegeneracy, and the pivot columns `b+1 <= j <= c+1`. It gives the
  mod-2 independence of the bordered rows `Bbig` (the rows `U_i`, the
  all-one row, `q_0` and `m`; `Bbig_indep`).
* Integer lifting (`exists_odd_minor`, `adj_sol`, `finrank_ker_of_minor`):
  independence modulo two yields an odd maximal minor; its adjugate gives
  integer kernel vectors with prescribed bordered values, the kernel rank,
  and rational independence of the rows (`rows_indep_Q`).
* The contact kernel `K` is the integer kernel of `Bsmall` through
  `(q, tau)` (`K_mem_iff`, `ker_to_K`, `K_to_ker`, `projK_bijective`),
  and `psi` is read off the rows of `Bbig` (`q0_ell`, `psi_eq`). This
  gives the contact rank (`contactRank_proof`), `rank K = 2b + 2`
  (`kernelRank_proof`), and `psi(K tensor Z_2) = Z_2^2`
  (`psiSurjective_proof`, with the odd minor a unit of `Z_2`).
* Excluded low grade: an integer vector in the grade-`h` kernel, `h <= c-r-1`,
  is even by the same trace argument on the flip-free rows
  (`grade_core`); 2-adic descent (`grade_zero`) and clearing denominators
  give `gradeBound_proof`.
* Primitive cross: `Q = (1 + X) R'` modulo two (`mod2_rel`), so the cross
  is even; the `X^T` coefficient of the cross is `-2` times the `psi`
  determinant (`qG_coeff_T`); for an odd determinant the primitive part has
  an odd constant, and the 2-adic ultrametric inequality gives nonvanishing
  at nonzero rationals of positive 2-adic valuation (`padic_nonvanish`).
-/
import Collatz.G1Tower.L10758_OneFlipContactBorder.Statement

namespace Collatz.L10758

open Polynomial

theorem trace_zero_of_all (r : ℕ) (δ : GaloisField 2 r)
    (h : ∀ x : GaloisField 2 r, Algebra.trace (ZMod 2) (GaloisField 2 r) (δ * x) = 0) : δ = 0 := by
  have := (traceForm_nondegenerate (ZMod 2) (GaloisField 2 r)).1 δ
  simp_rw [Algebra.traceForm_apply] at this
  exact this h

theorem pow_span_top (r : ℕ) (hr : r ≠ 0) (g : GaloisField 2 r)
    (hg : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, g ^ k = x) :
    LinearIndependent (ZMod 2) (fun k : Fin r => g ^ (k : ℕ)) ∧
      Submodule.span (ZMod 2) (Set.range (fun k : Fin r => g ^ (k : ℕ))) = ⊤ := by
  have hint : IsIntegral (ZMod 2) g := Algebra.IsIntegral.isIntegral g
  have hdeg : (minpoly (ZMod 2) g).natDegree = r := by
    rw [← IntermediateField.adjoin.finrank hint]
    have : IntermediateField.adjoin (ZMod 2) {g} = ⊤ := by
      rw [eq_top_iff]
      intro x _
      by_cases hx : x = 0
      · rw [hx]; exact zero_mem _
      · obtain ⟨k, rfl⟩ := hg x hx
        exact pow_mem (IntermediateField.mem_adjoin_simple_self _ g) k
    rw [this, IntermediateField.finrank_top', GaloisField.finrank 2 hr]
  have hli : LinearIndependent (ZMod 2) (fun k : Fin r => g ^ (k : ℕ)) := by
    rw [Fintype.linearIndependent_iff]
    intro c hc k
    by_contra hk
    have hp : (∑ i : Fin r, C (c i) * X ^ (i : ℕ) : (ZMod 2)[X]) ≠ 0 := by
      intro h0
      apply hk
      have := congrArg (fun p => p.coeff (k : ℕ)) h0
      simpa [Polynomial.finsetSum_coeff, coeff_C_mul, coeff_X_pow, Fin.val_inj] using this
    have hz : aeval g (∑ i : Fin r, C (c i) * X ^ (i : ℕ) : (ZMod 2)[X]) = 0 := by
      simp only [map_sum, map_mul, aeval_C, aeval_X_pow]
      rw [← hc]
      simp [Algebra.smul_def]
    have h1 := minpoly.degree_le_of_ne_zero (ZMod 2) g hp hz
    have h2 : (∑ i : Fin r, C (c i) * X ^ (i : ℕ) : (ZMod 2)[X]).degree < r := by
      refine (degree_sum_le _ _).trans_lt ?_
      rw [Finset.sup_lt_iff (WithBot.bot_lt_coe _)]
      intro i _
      refine (degree_C_mul_X_pow_le _ _).trans_lt ?_
      exact_mod_cast i.2
    have h3 : ((minpoly (ZMod 2) g).natDegree : WithBot ℕ) < r := by
      rw [← Polynomial.degree_eq_natDegree (minpoly.ne_zero hint)]
      exact lt_of_le_of_lt h1 h2
    rw [hdeg] at h3
    exact lt_irrefl _ h3
  refine ⟨hli, ?_⟩
  have : Nonempty (Fin r) := ⟨⟨0, Nat.pos_of_ne_zero hr⟩⟩
  exact hli.span_eq_top_of_card_eq_finrank (by simp [GaloisField.finrank 2 hr])

theorem trace_shift_zero (r : ℕ) (hr : 2 ≤ r) (g : GaloisField 2 r)
    (hg : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, g ^ k = x) (γ : GaloisField 2 r) (s : ℕ)
    (h : ∀ k < r, Algebra.trace (ZMod 2) (GaloisField 2 r) (γ * g ^ (s + k)) = 0) : γ = 0 := by
  obtain ⟨hli, hspan⟩ := pow_span_top r (by omega) g hg
  have hg0 : g ≠ 0 := by
    intro h0
    have := hli.ne_zero ⟨1, by omega⟩
    simp [h0] at this
  let L : GaloisField 2 r →ₗ[ZMod 2] ZMod 2 :=
    (Algebra.trace (ZMod 2) (GaloisField 2 r)) ∘ₗ (LinearMap.mulLeft (ZMod 2) (γ * g ^ s))
  have hle : Submodule.span (ZMod 2) (Set.range (fun k : Fin r => g ^ (k : ℕ))) ≤ LinearMap.ker L := by
    rw [Submodule.span_le]
    rintro _ ⟨k, rfl⟩
    have := h k k.2
    simpa [L, mul_assoc, pow_add] using this
  rw [hspan] at hle
  have hall : ∀ x : GaloisField 2 r,
      Algebra.trace (ZMod 2) (GaloisField 2 r) ((γ * g ^ s) * x) = 0 := by
    intro x
    have : x ∈ LinearMap.ker L := hle (Submodule.mem_top)
    simpa [L, mul_assoc] using this
  have := trace_zero_of_all r _ hall
  rcases mul_eq_zero.mp this with h1 | h1
  · exact h1
  · exact absurd (pow_eq_zero_iff'.mp h1).1 hg0


theorem T_eq (r : ℕ) (hr : 1 ≤ r) : T r = 2 * c r + 1 := by
  unfold c T
  have : 2 ^ r = 2 * 2 ^ (r - 1) := by
    rw [← pow_succ']; congr 1; omega
  have h1 : 1 ≤ 2 ^ (r - 1) := Nat.one_le_two_pow
  omega

noncomputable def bitF (r : ℕ) (α : GaloisField 2 r) (j : ℕ) : ZMod 2 :=
  Algebra.trace (ZMod 2) (GaloisField 2 r) (α ^ j)

theorem gen_ne (r : ℕ) (hr : 2 ≤ r) (g : GaloisField 2 r)
    (hg : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, g ^ k = x) : g ≠ 0 ∧ g ≠ 1 := by
  obtain ⟨hli, -⟩ := pow_span_top r (by omega) g hg
  constructor
  · intro h0
    have := hli.ne_zero ⟨1, by omega⟩
    simp [h0] at this
  · intro h1
    have := hli.injective (a₁ := ⟨0, by omega⟩) (a₂ := ⟨1, by omega⟩) (by simp [h1])
    simp [Fin.ext_iff] at this

theorem zmod2_add_eq_zero (x y : ZMod 2) (h : x + y = 0) : x = y := by
  revert x y; decide

theorem border_independent (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r)
    (hα : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) (b : ℕ) (hb : r + 1 ≤ b)
    (n : ℕ) (hnb : c r + 1 + b = n) (hn : n < T r) (a : ℕ → ZMod 2) (l : ZMod 2)
    (H : ∀ j, 1 ≤ j → j ≤ n →
      ∑ k ∈ Finset.range (T r - (n) + 1),
        a k * (bitF r α (n + k - j) + if n + k - j = c r then 1 else 0) + l = 0) :
    (∀ k, k ≤ T r - (n) → a k = 0) ∧ l = 0 := by
  subst hnb
  have hT := T_eq r (by omega)
  obtain ⟨hα0, hα1⟩ := gen_ne r (by omega) α hα
  set ρ : GaloisField 2 r := α⁻¹ with hρ
  have hρg : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, ρ ^ k = x := by
    intro x hx
    obtain ⟨k, hk⟩ := hα x⁻¹ (inv_ne_zero hx)
    exact ⟨k, by rw [hρ, inv_pow, hk, inv_inv]⟩
  have hρ0 : ρ ≠ 0 := inv_ne_zero hα0
  have hρ1 : 1 + ρ ≠ 0 := by
    intro h
    have h2 : ρ = 1 := by
      have : ρ = -1 := by linear_combination h
      rw [this, CharTwo.neg_eq]
    exact hα1 (by rw [hρ, inv_eq_one] at h2; exact h2)
  have hc7 : 7 ≤ c r := by
    have : 2 ^ 4 ≤ 2 ^ r := Nat.pow_le_pow_right (by norm_num) (by omega)
    unfold T at hT
    omega
  have hαρ : α * ρ = 1 := mul_inv_cancel₀ hα0
  set N := c r + 1 + b with hN
  let β : GaloisField 2 r := ∑ k ∈ Finset.range (T r - N + 1), a k • α ^ (N + k)
  have htr : ∀ j, j ≤ N → Algebra.trace (ZMod 2) (GaloisField 2 r) (β * ρ ^ j)
      = ∑ k ∈ Finset.range (T r - N + 1), a k * bitF r α (N + k - j) := by
    intro j hj
    rw [Finset.sum_mul, map_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [smul_mul_assoc, map_smul, smul_eq_mul]
    congr 1
    unfold bitF
    congr 1
    have e : α ^ (N + k) = α ^ (N + k - j) * α ^ j := by
      rw [← pow_add]; congr 1; omega
    rw [e, mul_assoc, ← mul_pow, hαρ, one_pow, mul_one]
  have hsplit : ∀ j, 1 ≤ j → j ≤ N →
      Algebra.trace (ZMod 2) (GaloisField 2 r) (β * ρ ^ j) +
        (∑ k ∈ Finset.range (T r - N + 1), a k * (if N + k - j = c r then (1 : ZMod 2) else 0) + l) = 0 := by
    intro j hj1 hj2
    have := H j hj1 hj2
    rw [htr j hj2]
    simp only [mul_add, Finset.sum_add_distrib] at this
    rw [← add_assoc]
    exact this
  have h1 : ∀ j, 1 ≤ j → j ≤ b → Algebra.trace (ZMod 2) (GaloisField 2 r) (β * ρ ^ j) = l := by
    intro j hj1 hj2
    have := hsplit j hj1 (by omega)
    have hz : ∑ k ∈ Finset.range (T r - N + 1), a k * (if N + k - j = c r then (1 : ZMod 2) else 0) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      have : ¬ (N + k - j = c r) := by omega
      simp [this]
    rw [hz, zero_add] at this
    exact zmod2_add_eq_zero _ _ this
  have h2 : β * (1 + ρ) = 0 := by
    refine trace_shift_zero r (by omega) ρ hρg _ 1 fun k hk => ?_
    have e1 := h1 (1 + k) (by omega) (by omega)
    have e2 := h1 (1 + k + 1) (by omega) (by omega)
    have : β * (1 + ρ) * ρ ^ (1 + k) = β * ρ ^ (1 + k) + β * ρ ^ (1 + k + 1) := by
      rw [pow_succ]; ring
    rw [this, map_add, e1, e2]
    exact CharTwo.add_self_eq_zero _
  have hβ : β = 0 := by
    rcases mul_eq_zero.mp h2 with h | h
    · exact h
    · exact absurd h hρ1
  have hl : l = 0 := by
    have := h1 1 le_rfl (by omega)
    rw [hβ, zero_mul, map_zero] at this
    exact this.symm
  refine ⟨fun k hk => ?_, hl⟩
  have := hsplit (k + b + 1) (by omega) (by omega)
  rw [hβ, zero_mul, map_zero, hl, add_zero, zero_add] at this
  have hsum : ∑ i ∈ Finset.range (T r - N + 1),
      a i * (if N + i - (k + b + 1) = c r then (1 : ZMod 2) else 0) = a k := by
    have : ∀ i, (N + i - (k + b + 1) = c r) ↔ (i = k) := by
      intro i; omega
    simp only [this, mul_ite, mul_one, mul_zero]
    rw [Finset.sum_ite_eq' (Finset.range (T r - N + 1)) k a]
    have hk' : k ∈ Finset.range (T r - N + 1) := Finset.mem_range.mpr (by omega)
    simp [hk']
  rw [hsum] at this
  exact this



theorem exists_odd_minor {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]
    (N : Matrix ι κ ℤ)
    (h : ∀ v : ι → ZMod 2, Matrix.vecMul v (N.map (Int.castRingHom (ZMod 2))) = 0 → v = 0) :
    ∃ s : ι → κ, Function.Injective s ∧ Odd (N.submatrix id s).det := by
  set N2 : Matrix ι κ (ZMod 2) := N.map (Int.castRingHom (ZMod 2)) with hN2
  have hrow : LinearIndependent (ZMod 2) N2.row := by
    rw [Fintype.linearIndependent_iff]
    intro g hg i
    have := h g (by
      ext j
      have := congrFun hg j
      simpa [Matrix.vecMul, dotProduct, Matrix.row] using this)
    exact congrFun this i
  have hrank : N2.rank = Fintype.card ι := by
    rw [Matrix.rank_eq_finrank_span_row, finrank_span_eq_card hrow]
  let cols : κ → (ι → ZMod 2) := fun k i => N2 i k
  have hcols : Submodule.span (ZMod 2) (Set.range cols) = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    have := Matrix.rank_eq_finrank_span_cols N2
    rw [hrank] at this
    simp only [Module.finrank_fintype_fun_eq_card]
    exact this.symm
  obtain ⟨κ', a, ha, hspan, hli⟩ := exists_linearIndependent' (ZMod 2) cols
  have : Fintype κ' := Fintype.ofInjective a ha
  have hcard : Fintype.card κ' = Fintype.card ι := by
    have h1 := finrank_span_eq_card hli
    rw [hspan, hcols] at h1
    simpa using h1.symm
  let e : ι ≃ κ' := (Fintype.equivOfCardEq hcard.symm)
  refine ⟨a ∘ e, ha.comp e.injective, ?_⟩
  have hu : IsUnit (N2.submatrix id (a ∘ e)) := by
    rw [← Matrix.linearIndependent_cols_iff_isUnit]
    have := hli.comp e e.injective
    exact this
  have hdu := (Matrix.isUnit_iff_isUnit_det _).mp hu
  have hmap : (N2.submatrix id (a ∘ e)).det
      = (Int.castRingHom (ZMod 2)) (N.submatrix id (a ∘ e)).det := by
    rw [RingHom.map_det]
    rfl
  rw [hmap] at hdu
  have hne : ((N.submatrix id (a ∘ e)).det : ZMod 2) ≠ 0 := by
    intro h0
    have h0' : (Int.castRingHom (ZMod 2)) (N.submatrix id (a ∘ e)).det = 0 := h0
    rw [h0'] at hdu
    exact not_isUnit_zero hdu
  rw [← Int.not_even_iff_odd]
  intro hev
  exact hne ((ZMod.intCast_eq_zero_iff_even).mpr hev)

theorem adj_sol {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]
    (N : Matrix ι κ ℤ) (s : ι → κ) (y : ι → ℤ) :
    ∃ x : κ → ℤ, N.mulVec x = (N.submatrix id s).det • y ∧ ∀ k, k ∉ Set.range s → x k = 0 := by
  set z : ι → ℤ := (N.submatrix id s).adjugate.mulVec y with hz
  refine ⟨fun k => ∑ j, if s j = k then z j else 0, ?_, ?_⟩
  · have h1 : (N.submatrix id s).mulVec z = (N.submatrix id s).det • y := by
      rw [hz, Matrix.mulVec_mulVec, Matrix.mul_adjugate, Matrix.smul_mulVec, Matrix.one_mulVec]
    rw [← h1]
    ext i
    simp only [Matrix.mulVec, dotProduct, Matrix.submatrix_apply, id]
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp [mul_ite]
  · intro k hk
    refine Finset.sum_eq_zero fun j _ => ?_
    have : s j ≠ k := fun h => hk ⟨j, h⟩
    simp [this]

theorem finrank_ker_of_minor {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]
    (N : Matrix ι κ ℤ) (s : ι → κ) (hD : (N.submatrix id s).det ≠ 0) :
    Module.finrank ℤ (LinearMap.ker N.mulVecLin) = Fintype.card κ - Fintype.card ι := by
  have hrn := Submodule.finrank_quotient_add_finrank (LinearMap.ker N.mulVecLin)
  rw [LinearEquiv.finrank_eq (N.mulVecLin.quotKerEquivRange)] at hrn
  simp only [Module.finrank_fintype_fun_eq_card] at hrn
  have hle : Module.finrank ℤ (LinearMap.range N.mulVecLin) ≤ Fintype.card ι := by
    have := Submodule.finrank_le (LinearMap.range N.mulVecLin)
    simpa using this
  have hge : Fintype.card ι ≤ Module.finrank ℤ (LinearMap.range N.mulVecLin) := by
    let g : (ι → ℤ) →ₗ[ℤ] LinearMap.range N.mulVecLin :=
      ((N.submatrix id s).det • LinearMap.id : (ι → ℤ) →ₗ[ℤ] (ι → ℤ)).codRestrict
        (LinearMap.range N.mulVecLin) (by
          intro y
          obtain ⟨x, hx, -⟩ := adj_sol N s y
          exact ⟨x, by simpa using hx⟩)
    have hinj : Function.Injective g := by
      intro y y' h
      have := congrArg Subtype.val h
      simp only [g, LinearMap.codRestrict_apply, LinearMap.smul_apply, LinearMap.id_apply] at this
      exact smul_right_injective _ hD this
    have := LinearMap.finrank_le_finrank_of_injective hinj
    simpa using this
  omega



/-! The bits `ub` and the row identity -/

noncomputable def ub (r : ℕ) (α : GaloisField 2 r) (j : ℕ) : ℕ :=
  ((bitF r α j).val + if j = c r then 1 else 0) % 2

theorem eps_eq (r : ℕ) (α : GaloisField 2 r) (j : ℕ) : eps r α j = 1 - 2 * (ub r α j : ℤ) := by
  unfold eps ub bitF
  generalize (Algebra.trace (ZMod 2) (GaloisField 2 r) (α ^ j)).val + (if j = c r then 1 else 0) = m
  rcases Nat.even_or_odd m with h | h
  · rw [h.neg_one_pow, Nat.even_iff.mp h]; simp
  · rw [h.neg_one_pow, Nat.odd_iff.mp h]; simp

theorem ub_cast (r : ℕ) (α : GaloisField 2 r) (j : ℕ) :
    ((ub r α j : ℕ) : ZMod 2) = bitF r α j + if j = c r then 1 else 0 := by
  unfold ub
  rw [ZMod.natCast_mod, Nat.cast_add, ZMod.natCast_zmod_val]
  split_ifs <;> simp

theorem ub_cast_int (r : ℕ) (α : GaloisField 2 r) (j : ℕ) :
    (((ub r α j : ℕ) : ℤ) : ZMod 2) = bitF r α j + if j = c r then 1 else 0 := by
  rw [Int.cast_natCast]; exact ub_cast r α j

theorem trace_sum_rho (r : ℕ) (α : GaloisField 2 r) (hα0 : α ≠ 0) (zz : ℕ → ZMod 2) (m i : ℕ)
    (hi : m ≤ i + 1) :
    Algebra.trace (ZMod 2) (GaloisField 2 r)
      ((∑ j ∈ Finset.range m, zz j • (α⁻¹) ^ j) * α ^ i) =
      ∑ j ∈ Finset.range m, zz j * bitF r α (i - j) := by
  rw [Finset.sum_mul, map_sum]
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj' := Finset.mem_range.mp hj
  rw [smul_mul_assoc, map_smul, smul_eq_mul]
  congr 1
  unfold bitF
  congr 1
  have e : α ^ i = α ^ (i - j) * α ^ j := by
    rw [← pow_add]; congr 1; omega
  rw [e, mul_comm (α ^ (i - j)) (α ^ j), ← mul_assoc, inv_pow, inv_mul_cancel₀ (pow_ne_zero _ hα0),
    one_mul]


theorem grade_core (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r)
    (hα : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) (h : ℕ) (hh : h + r + 1 ≤ c r)
    (z : ℕ → ℤ)
    (hz : ∀ i, h ≤ i → i < T r → ∑ j ∈ Finset.range (h + 1), z j * eps r α (i - j) = 0) :
    ∀ j, j ≤ h → 2 ∣ z j := by
  have hT := T_eq r (by omega)
  obtain ⟨hα0, hα1⟩ := gen_ne r (by omega) α hα
  have hrow : ∀ i, h ≤ i → i < T r → ∑ j ∈ Finset.range (h + 1), z j =
      2 * ∑ j ∈ Finset.range (h + 1), z j * (ub r α (i - j) : ℤ) := by
    intro i h1 h2
    have := hz i h1 h2
    simp only [eps_eq, mul_sub, mul_one, Finset.sum_sub_distrib] at this
    have e : ∑ j ∈ Finset.range (h + 1), z j * (2 * (ub r α (i - j) : ℤ))
        = 2 * ∑ j ∈ Finset.range (h + 1), z j * (ub r α (i - j) : ℤ) := by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by ring
    rw [e] at this; linarith
  set τ := ∑ j ∈ Finset.range (h + 1), z j * (ub r α (h - j) : ℤ) with hτdef
  have hτ : ∀ i, h ≤ i → i < T r →
      ∑ j ∈ Finset.range (h + 1), z j * (ub r α (i - j) : ℤ) = τ := by
    intro i h1 h2
    have a := hrow i h1 h2
    have b := hrow h le_rfl (by omega)
    linarith
  have hZ : ∀ i, h ≤ i → i < T r → ∑ j ∈ Finset.range (h + 1), (z j : ZMod 2) *
      (bitF r α (i - j) + if i - j = c r then 1 else 0) = (τ : ZMod 2) := by
    intro i h1 h2
    have := congrArg (Int.cast : ℤ → ZMod 2) (hτ i h1 h2)
    simpa only [Int.cast_sum, Int.cast_mul, ub_cast_int] using this
  set β : GaloisField 2 r := ∑ j ∈ Finset.range (h + 1), (z j : ZMod 2) • (α⁻¹) ^ j with hβdef
  have htrβ : ∀ i, h ≤ i → Algebra.trace (ZMod 2) (GaloisField 2 r) (β * α ^ i) =
      ∑ j ∈ Finset.range (h + 1), (z j : ZMod 2) * bitF r α (i - j) := fun i hi =>
    trace_sum_rho r α hα0 (fun j => (z j : ZMod 2)) (h + 1) i (by omega)
  have hA : ∀ i, h ≤ i → i < c r →
      Algebra.trace (ZMod 2) (GaloisField 2 r) (β * α ^ i) = (τ : ZMod 2) := by
    intro i h1 h2
    rw [htrβ i h1, ← hZ i h1 (by omega)]
    refine Finset.sum_congr rfl fun j hj => ?_
    have hj' := Finset.mem_range.mp hj
    have : ¬ (i - j = c r) := by omega
    simp [this]
  have h2 : β * (1 + α) = 0 := by
    refine trace_shift_zero r (by omega) α hα _ h fun k hk => ?_
    have e1 := hA (h + k) (by omega) (by omega)
    have e2 := hA (h + k + 1) (by omega) (by omega)
    have : β * (1 + α) * α ^ (h + k) = β * α ^ (h + k) + β * α ^ (h + k + 1) := by
      rw [pow_succ]; ring
    rw [this, map_add, e1, e2]
    exact CharTwo.add_self_eq_zero _
  have h1α : 1 + α ≠ 0 := by
    intro h0
    have : α = 1 := by
      have : α = -1 := by linear_combination h0
      rw [this, CharTwo.neg_eq]
    exact hα1 this
  have hβ : β = 0 := by
    rcases mul_eq_zero.mp h2 with h | h
    · exact h
    · exact absurd h h1α
  have hτ0 : (τ : ZMod 2) = 0 := by
    have := hA h le_rfl (by omega)
    rw [hβ, zero_mul, map_zero] at this
    exact this.symm
  intro j0 hj0
  have hrowc := hZ (c r + j0) (by omega) (by omega)
  have hbit : ∑ j ∈ Finset.range (h + 1), (z j : ZMod 2) * bitF r α (c r + j0 - j) = 0 := by
    rw [← htrβ (c r + j0) (by omega), hβ, zero_mul, map_zero]
  simp only [mul_add, Finset.sum_add_distrib, hbit, zero_add, hτ0] at hrowc
  have hsum : ∑ j ∈ Finset.range (h + 1),
      (z j : ZMod 2) * (if c r + j0 - j = c r then (1 : ZMod 2) else 0) = (z j0 : ZMod 2) := by
    have : ∀ j, j ≤ h → ((c r + j0 - j = c r) ↔ (j = j0)) := by
      intro j hj; omega
    rw [Finset.sum_congr rfl (g := fun j => (z j : ZMod 2) * (if j = j0 then (1 : ZMod 2) else 0))
      (fun j hj => by rw [if_congr (this j (by have := Finset.mem_range.mp hj; omega)) rfl rfl])]
    simp only [mul_ite, mul_one, mul_zero]
    rw [Finset.sum_ite_eq' (Finset.range (h + 1)) j0 (fun j => (z j : ZMod 2))]
    have hk' : j0 ∈ Finset.range (h + 1) := Finset.mem_range.mpr (by omega)
    simp [hk']
  rw [hsum] at hrowc
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).mp hrowc


theorem G_coeff (r : ℕ) (α : GaloisField 2 r) (k : ℕ) :
    (G r α).coeff k = if k < T r then eps r α k else 0 := by
  simp only [G, finsetSum_coeff, coeff_C_mul, coeff_X_pow, mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_eq]
  simp [Finset.mem_range]

theorem coeff_mul_G {R : Type} [CommRing R] (φ : ℤ →+* R) (r : ℕ) (α : GaloisField 2 r)
    (Q : R[X]) (i : ℕ) (hi : i < T r) :
    (Q * (G r α).map φ).coeff i = ∑ k ∈ Finset.range (i + 1), Q.coeff k * φ (eps r α (i - k)) := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => Q.coeff a * ((G r α).map φ).coeff b)]
  refine Finset.sum_congr rfl fun k hk => ?_
  have hk' := Finset.mem_range.mp hk
  have : i - k < T r := by omega
  rw [coeff_map, G_coeff]
  simp [this]

theorem grade_zero (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r)
    (hα : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) (h : ℕ) (hh : h + r + 1 ≤ c r) :
    ∀ k : ℕ, ∀ z : ℕ → ℤ,
      (∀ i, h ≤ i → i < T r → ∑ j ∈ Finset.range (h + 1), z j * eps r α (i - j) = 0) →
      ∀ j, j ≤ h → (2 : ℤ) ^ k ∣ z j := by
  intro k
  induction k with
  | zero => intro z _ j _; simp
  | succ k ih =>
    intro z hz j hj
    have hev := grade_core r hr α hα h hh z hz
    have hz' : ∀ j, j ≤ h → z j = 2 * (z j / 2) := fun j hj => (Int.mul_ediv_cancel' (hev j hj)).symm
    have := ih (fun j => z j / 2) (by
      intro i h1 h2
      have e : ∑ j ∈ Finset.range (h + 1), z j * eps r α (i - j)
          = 2 * ∑ j ∈ Finset.range (h + 1), (z j / 2) * eps r α (i - j) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j hj => ?_
        rw [← mul_assoc, ← hz' j (by have := Finset.mem_range.mp hj; omega)]
      have := hz i h1 h2
      rw [e] at this
      omega) j hj
    rw [hz' j hj, pow_succ, mul_comm]
    exact mul_dvd_mul_left 2 this

theorem int_eq_zero_of_pow_dvd (a : ℤ) (h : ∀ k : ℕ, (2 : ℤ) ^ k ∣ a) : a = 0 := by
  refine Int.eq_zero_of_dvd_of_natAbs_lt_natAbs (h a.natAbs) ?_
  rw [Int.natAbs_pow]
  simpa using Nat.lt_two_pow_self

theorem two_pow_ge (r : ℕ) (hr : 4 ≤ r) : r + 2 ≤ 2 ^ (r - 1) := by
  induction r, hr using Nat.le_induction with
  | base => norm_num
  | succ m hm ih =>
    have e : 2 ^ (m + 1 - 1) = 2 * 2 ^ (m - 1) := by
      rw [← pow_succ']; congr 1; omega
    omega

theorem c_ge (r : ℕ) (hr : 4 ≤ r) : r + 1 ≤ c r := by
  have h1 := two_pow_ge r hr
  have e : 2 ^ r = 2 * 2 ^ (r - 1) := by rw [← pow_succ']; congr 1; omega
  unfold c T
  omega


theorem gradeBound_proof (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r)
    (hα : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) (n : ℕ) : gradeBound r α n := by
  intro Q R hne hQ hR hdvd
  by_contra hlt
  rw [not_le] at hlt
  have hcr := c_ge r hr
  have hT := T_eq r (by omega)
  obtain ⟨h, hh⟩ : ∃ h, h = c r - r - 1 := ⟨_, rfl⟩
  have hhh : h + r + 1 ≤ c r := by omega
  have hQdeg : ∀ j, h < j → Q.coeff j = 0 := by
    intro j hj
    apply coeff_eq_zero_of_degree_lt
    have := lt_of_le_of_lt (le_max_left _ _) hlt
    refine lt_of_lt_of_le this ?_
    exact_mod_cast (by omega : c r - r ≤ j)
  have hRdeg : ∀ j, h ≤ j → R.coeff j = 0 := by
    intro j hj
    by_cases hR0 : R = 0
    · simp [hR0]
    apply coeff_eq_zero_of_degree_lt
    have h1 := lt_of_le_of_lt (le_max_right _ _) hlt
    rw [degree_eq_natDegree hR0] at h1 ⊢
    have : R.natDegree + 1 < c r - r := by exact_mod_cast h1
    exact_mod_cast (by omega : R.natDegree < j)
  have hrows : ∀ i, h ≤ i → i < T r →
      ∑ k ∈ Finset.range (h + 1), Q.coeff k * (Int.castRingHom ℚ) (eps r α (i - k)) = 0 := by
    intro i h1 h2
    have hcoef := (X_pow_dvd_iff.mp hdvd) i h2
    rw [coeff_sub, coeff_mul_G (Int.castRingHom ℚ) r α Q i h2, hRdeg i h1, sub_zero] at hcoef
    rw [← hcoef]
    refine Finset.sum_subset (Finset.range_subset_range.mpr (by omega)) ?_
    intro k hk hk'
    have : h < k := by
      have := Finset.mem_range.mp hk
      have := mt Finset.mem_range.mpr hk'
      omega
    rw [hQdeg k this, zero_mul]
  obtain ⟨D, hD⟩ : ∃ D : ℕ, D = ∏ j ∈ Finset.range (h + 1), (Q.coeff j).den := ⟨_, rfl⟩
  have hDpos : 0 < D := by
    rw [hD]; exact Finset.prod_pos fun j _ => Rat.den_pos _
  have hzint : ∀ j, j ≤ h → ∃ z : ℤ, (z : ℚ) = D * Q.coeff j := by
    intro j hj
    have hdvd : (Q.coeff j).den ∣ D := by
      rw [hD]; exact Finset.dvd_prod_of_mem _ (Finset.mem_range.mpr (by omega))
    obtain ⟨m, hm⟩ := hdvd
    refine ⟨(Q.coeff j).num * m, ?_⟩
    have := Rat.mul_den_eq_num (Q.coeff j)
    rw [hm]; push_cast
    calc ((Q.coeff j).num : ℚ) * m = (Q.coeff j * (Q.coeff j).den) * m := by rw [this]
      _ = _ := by ring
  choose! z hz using hzint
  have hzrows : ∀ i, h ≤ i → i < T r →
      ∑ j ∈ Finset.range (h + 1), z j * eps r α (i - j) = 0 := by
    intro i h1 h2
    have : ((∑ j ∈ Finset.range (h + 1), z j * eps r α (i - j) : ℤ) : ℚ) = 0 := by
      push_cast
      have e : ∀ j ∈ Finset.range (h + 1), (z j : ℚ) * (eps r α (i - j) : ℚ)
          = D * (Q.coeff j * (Int.castRingHom ℚ) (eps r α (i - j))) := by
        intro j hj
        rw [hz j (by have := Finset.mem_range.mp hj; omega)]
        simp [mul_assoc]
      rw [Finset.sum_congr rfl e, ← Finset.mul_sum, hrows i h1 h2, mul_zero]
    exact_mod_cast this
  have hQ0 : Q = 0 := by
    ext j
    by_cases hj : j ≤ h
    · have hzj : z j = 0 := int_eq_zero_of_pow_dvd _ fun k =>
        grade_zero r hr α hα h hhh k z hzrows j hj
      have := hz j hj
      rw [hzj] at this
      have hD0 : (D : ℚ) ≠ 0 := by exact_mod_cast hDpos.ne'
      simpa [hD0] using this.symm
    · simpa using hQdeg j (by omega)
  have hR0 : R = 0 := by
    ext i
    by_cases hi : i < T r
    · have hcoef := (X_pow_dvd_iff.mp hdvd) i hi
      rw [hQ0] at hcoef
      simpa using hcoef
    · simpa using hRdeg i (by omega)
  rcases hne with h | h
  · exact h hQ0
  · exact h hR0


theorem qpoly_coeff (n : ℕ) (q : Fin (n + 1) → ℤ) (k : ℕ) :
    (qpoly n q).coeff k = if h : k < n + 1 then q ⟨k, h⟩ else 0 := by
  simp only [qpoly, finsetSum_coeff, coeff_C_mul, coeff_X_pow, mul_ite, mul_one, mul_zero]
  split_ifs with h
  · rw [Finset.sum_eq_single (⟨k, h⟩ : Fin (n + 1))]
    · simp
    · intro j _ hj
      have : ¬ (k = (j : ℕ)) := fun e => hj (Fin.ext e.symm)
      simp [this]
    · simp
  · refine Finset.sum_eq_zero fun j _ => ?_
    have : ¬ (k = (j : ℕ)) := by have := j.2; omega
    simp [this]

theorem qG_coeff (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (q : Fin (n + 1) → ℤ) (i : ℕ)
    (hni : n ≤ i) (hi : i < T r) :
    (qpoly n q * G r α).coeff i = ∑ j : Fin (n + 1), q j * eps r α (i - j) := by
  have := coeff_mul_G (RingHom.id ℤ) r α (qpoly n q) i hi
  rw [Polynomial.map_id] at this
  rw [this]
  simp only [RingHom.id_apply]
  have h1 : ∑ x ∈ Finset.range (i + 1), (qpoly n q).coeff x * eps r α (i - x) =
      ∑ x ∈ Finset.range (n + 1), (qpoly n q).coeff x * eps r α (i - x) := by
    symm
    refine Finset.sum_subset (Finset.range_subset_range.mpr (by omega)) ?_
    intro k hk hk'
    have : ¬ (k < n + 1) := fun h => hk' (Finset.mem_range.mpr h)
    rw [qpoly_coeff]; simp [this]
  rw [h1, ← Fin.sum_univ_eq_sum_range (fun k => (qpoly n q).coeff k * eps r α (i - k)) (n + 1)]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [qpoly_coeff]; simp [j.2]

theorem K_mem_iff (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (_hn : n < T r) (q : Fin (n + 1) → ℤ) :
    q ∈ contactModule r α n ↔
      ∀ i, n ≤ i → i < T r → ∑ j : Fin (n + 1), q j * eps r α (i - j) = 0 := by
  constructor
  · rintro ⟨R, hR, hdvd⟩ i h1 h2
    have hcoef := (X_pow_dvd_iff.mp hdvd) i h2
    rw [coeff_sub, qG_coeff r α n q i h1 h2, coeff_eq_zero_of_degree_lt
      (lt_of_lt_of_le hR (by exact_mod_cast h1)), sub_zero] at hcoef
    exact hcoef
  · intro h
    have hmon : (X ^ n : ℤ[X]).Monic := monic_X_pow n
    have hdeg := degree_modByMonic_lt (qpoly n q * G r α) hmon
    rw [degree_X_pow] at hdeg
    refine ⟨(qpoly n q * G r α) %ₘ (X ^ n), hdeg, ?_⟩
    rw [X_pow_dvd_iff]
    intro d hd
    by_cases hdn : d < n
    · have e : qpoly n q * G r α - (qpoly n q * G r α) %ₘ (X ^ n) =
          X ^ n * ((qpoly n q * G r α) /ₘ (X ^ n)) := by
        have := modByMonic_add_div (qpoly n q * G r α) (X ^ n)
        linear_combination -this
      rw [e, coeff_X_pow_mul']
      simp [show ¬ (n ≤ d) by omega]
    · rw [coeff_sub, coeff_eq_zero_of_degree_lt (lt_of_lt_of_le hdeg (by exact_mod_cast (by omega : n ≤ d))),
        sub_zero, qG_coeff r α n q d (by omega) hd]
      exact h d (by omega) hd


abbrev Rows (r n : ℕ) := (Fin (T r - n) ⊕ Unit) ⊕ Fin 2

abbrev Cols (n : ℕ) := Fin (n + 1) ⊕ Unit

noncomputable def Bbig (r : ℕ) (α : GaloisField 2 r) (n : ℕ) : Matrix (Rows r n) (Cols n) ℤ :=
  fun a j =>
    match a, j with
    | Sum.inl (Sum.inl k), Sum.inl j => (ub r α (n + k - j) : ℤ)
    | Sum.inl (Sum.inl _), Sum.inr _ => -1
    | Sum.inl (Sum.inr _), Sum.inl _ => 1
    | Sum.inl (Sum.inr _), Sum.inr _ => -2
    | Sum.inr t, Sum.inl j =>
        if t = 0 then (if j = 0 then 1 else 0) else (if j = 0 then 0 else -(ub r α (T r - j) : ℤ))
    | Sum.inr t, Sum.inr _ => if t = 0 then 0 else 1

theorem Bbig_col (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (v : Rows r n → ZMod 2) (j : Fin (n + 1)) :
    Matrix.vecMul v ((Bbig r α n).map (Int.castRingHom (ZMod 2))) (Sum.inl j) =
      ∑ k : Fin (T r - n), v (Sum.inl (Sum.inl k)) * (bitF r α (n + k - j) + if n + k - j = c r then 1 else 0)
        + v (Sum.inl (Sum.inr ())) + (v (Sum.inr 0) * (if j = 0 then 1 else 0)
        + v (Sum.inr 1) * (if j = 0 then 0 else (bitF r α (T r - j) + if T r - j = c r then 1 else 0))) := by
  by_cases hj : j = 0 <;>
    simp [Matrix.vecMul, dotProduct, Fintype.sum_sum_type, Bbig, Fin.sum_univ_two, hj, ub_cast, add_comm]


theorem Bbig_indep (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r)
    (hα : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) (b : ℕ) (hb : r + 1 ≤ b) (n : ℕ)
    (hnb : c r + 1 + b = n) (hn : n < T r) (v : Rows r n → ZMod 2)
    (hv : Matrix.vecMul v ((Bbig r α n).map (Int.castRingHom (ZMod 2))) = 0) : v = 0 := by
  have hcol := fun j => congrFun hv (Sum.inl j)
  simp only [Bbig_col, Pi.zero_apply] at hcol
  set a : ℕ → ZMod 2 := fun k => if hk : k < T r - n then v (Sum.inl (Sum.inl ⟨k, hk⟩)) else v (Sum.inr 1)
    with ha
  have hsum : ∀ (f : ℕ → ZMod 2), ∑ k ∈ Finset.range (T r - n + 1), a k * f k =
      ∑ k : Fin (T r - n), v (Sum.inl (Sum.inl k)) * f k + v (Sum.inr 1) * f (T r - n) := by
    intro f
    rw [Finset.sum_range_succ]
    congr 1
    · rw [← Fin.sum_univ_eq_sum_range (fun k => a k * f k) (T r - n)]
      refine Finset.sum_congr rfl fun k _ => ?_
      simp [ha]
    · simp [ha]
  have H : ∀ j, 1 ≤ j → j ≤ n → ∑ k ∈ Finset.range (T r - n + 1),
      a k * (bitF r α (n + k - j) + if n + k - j = c r then 1 else 0) + v (Sum.inl (Sum.inr ())) = 0 := by
    intro j hj1 hj2
    have h := hcol ⟨j, by omega⟩
    have hj0 : (⟨j, by omega⟩ : Fin (n + 1)) ≠ 0 := by
      intro h0; have := congrArg Fin.val h0; simp at this; omega
    simp only [hj0, ite_false, mul_zero, zero_add] at h
    rw [hsum (fun k => bitF r α (n + k - j) + if n + k - j = c r then 1 else 0)]
    have e : n + (T r - n) - j = T r - j := by omega
    rw [e]
    linear_combination h
  obtain ⟨h1, h2⟩ := border_independent r hr α hα b hb n hnb hn a (v (Sum.inl (Sum.inr ()))) H
  have hk : ∀ k : Fin (T r - n), v (Sum.inl (Sum.inl k)) = 0 := by
    intro k
    have := h1 k (by omega)
    simpa [ha] using this
  have hm : v (Sum.inr 1) = 0 := by
    have := h1 (T r - n) le_rfl
    simpa [ha] using this
  have hp : v (Sum.inr 0) = 0 := by
    have h := hcol 0
    simp [hk, hm, h2] at h
    exact h
  funext x
  rcases x with ((k | u) | t)
  · exact hk k
  · rcases u; simpa using h2
  · fin_cases t
    · simpa using hp
    · simpa using hm


theorem rows_indep_Q {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]
    (N : Matrix ι κ ℤ) (s : ι → κ) (hD : (N.submatrix id s).det ≠ 0) (w : ι → ℚ)
    (hw : Matrix.vecMul w (N.map (Int.castRingHom ℚ)) = 0) : w = 0 := by
  have hdet : ((N.submatrix id s).map (Int.castRingHom ℚ)).det ≠ 0 := by
    have : ((N.submatrix id s).map (Int.castRingHom ℚ)).det = ((N.submatrix id s).det : ℚ) := by
      exact (RingHom.map_det (Int.castRingHom ℚ) (N.submatrix id s)).symm
    rw [this]; exact_mod_cast hD
  refine Matrix.eq_zero_of_vecMul_eq_zero hdet ?_
  ext i
  have := congrFun hw (s i)
  simpa [Matrix.vecMul, dotProduct] using this

noncomputable def Bsmall (r : ℕ) (α : GaloisField 2 r) (n : ℕ) :
    Matrix (Fin (T r - n) ⊕ Unit) (Cols n) ℤ :=
  (Bbig r α n).submatrix Sum.inl id

theorem Bsmall_indep (r : ℕ) (α : GaloisField 2 r) (n : ℕ)
    (h : ∀ v : Rows r n → ZMod 2,
      Matrix.vecMul v ((Bbig r α n).map (Int.castRingHom (ZMod 2))) = 0 → v = 0)
    (v₁ : Fin (T r - n) ⊕ Unit → ZMod 2)
    (hv : Matrix.vecMul v₁ ((Bsmall r α n).map (Int.castRingHom (ZMod 2))) = 0) : v₁ = 0 := by
  have := h (Sum.elim v₁ 0) (by
    ext j
    have := congrFun hv j
    simpa [Matrix.vecMul, dotProduct, Fintype.sum_sum_type, Bsmall] using this)
  funext a
  simpa using congrFun this (Sum.inl a)

theorem Bsmall_mulVec_U (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (x : Cols n → ℤ)
    (k : Fin (T r - n)) :
    (Bsmall r α n).mulVec x (Sum.inl k) =
      ∑ j : Fin (n + 1), (ub r α (n + k - j) : ℤ) * x (Sum.inl j) - x (Sum.inr ()) := by
  simp [Bsmall, Bbig, Matrix.mulVec, dotProduct, Fintype.sum_sum_type, sub_eq_add_neg]

theorem Bsmall_mulVec_sigma (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (x : Cols n → ℤ) :
    (Bsmall r α n).mulVec x (Sum.inr ()) =
      ∑ j : Fin (n + 1), x (Sum.inl j) - 2 * x (Sum.inr ()) := by
  simp [Bsmall, Bbig, Matrix.mulVec, dotProduct, Fintype.sum_sum_type, sub_eq_add_neg]

theorem Bbig_mulVec_q0 (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (x : Cols n → ℤ) :
    (Bbig r α n).mulVec x (Sum.inr 0) = x (Sum.inl 0) := by
  simp [Bbig, Matrix.mulVec, dotProduct, Fintype.sum_sum_type]

theorem Bbig_mulVec_m (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (x : Cols n → ℤ) :
    (Bbig r α n).mulVec x (Sum.inr 1) =
      x (Sum.inr ()) - ∑ j : Fin n, (ub r α (T r - (j + 1)) : ℤ) * x (Sum.inl j.succ) := by
  simp [Bbig, Matrix.mulVec, dotProduct, Fintype.sum_sum_type, Fin.sum_univ_succ, sub_eq_add_neg, add_comm]


theorem rowid (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (q : Fin (n + 1) → ℤ) (i : ℕ) :
    ∑ j : Fin (n + 1), q j * eps r α (i - j) =
      ∑ j, q j - 2 * ∑ j : Fin (n + 1), (ub r α (i - j) : ℤ) * q j := by
  simp only [eps_eq, mul_sub, mul_one, Finset.sum_sub_distrib]
  congr 1
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by ring

theorem ker_to_K (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (hn : n < T r) (x : Cols n → ℤ)
    (hx : (Bsmall r α n).mulVec x = 0) :
    (fun j => x (Sum.inl j)) ∈ contactModule r α n ∧
      ∑ j : Fin (n + 1), x (Sum.inl j) = 2 * x (Sum.inr ()) := by
  have hσ : ∑ j : Fin (n + 1), x (Sum.inl j) = 2 * x (Sum.inr ()) := by
    have := congrFun hx (Sum.inr ())
    rw [Bsmall_mulVec_sigma] at this
    simpa [sub_eq_zero] using this
  refine ⟨?_, hσ⟩
  rw [K_mem_iff r α n hn]
  intro i h1 h2
  have := congrFun hx (Sum.inl ⟨i - n, by omega⟩)
  rw [Bsmall_mulVec_U] at this
  have e : n + (i - n) = i := by omega
  simp only [e, Pi.zero_apply, sub_eq_zero] at this
  rw [rowid, hσ]
  have this' : ∑ j : Fin (n + 1), (ub r α (i - j) : ℤ) * x (Sum.inl j) = x (Sum.inr ()) := by
    rw [← this]
  rw [this']
  ring

theorem K_to_ker (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (hn : n < T r) (q : Fin (n + 1) → ℤ)
    (hq : q ∈ contactModule r α n) :
    ∃ x : Cols n → ℤ, (Bsmall r α n).mulVec x = 0 ∧ ∀ j, x (Sum.inl j) = q j := by
  rw [K_mem_iff r α n hn] at hq
  have hrow : ∀ k : Fin (T r - n), ∑ j, q j = 2 * ∑ j : Fin (n + 1), (ub r α (n + k - j) : ℤ) * q j := by
    intro k
    have := hq (n + k) (by omega) (by omega)
    rw [rowid] at this
    linarith
  obtain ⟨k0, -⟩ : ∃ k0 : Fin (T r - n), True := ⟨⟨0, by omega⟩, trivial⟩
  obtain ⟨τ, hτ⟩ : ∃ τ : ℤ, τ = ∑ j : Fin (n + 1), (ub r α (n + k0 - j) : ℤ) * q j := ⟨_, rfl⟩
  have hrow' : ∀ k : Fin (T r - n), ∑ j : Fin (n + 1), (ub r α (n + k - j) : ℤ) * q j = τ := by
    intro k
    have h1 := hrow k
    have h2 := hrow k0
    rw [hτ]
    linarith
  have hσ : ∑ j, q j = 2 * τ := by
    rw [hτ]; exact hrow k0
  refine ⟨Sum.elim q (fun _ => τ), ?_, fun j => rfl⟩
  ext a
  rcases a with k | u
  · rw [Bsmall_mulVec_U]
    simp [hrow' k]
  · rw [Bsmall_mulVec_sigma]
    simp [hσ]

theorem q0_ell (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (x : Cols n → ℤ)
    (hσ : ∑ j : Fin (n + 1), x (Sum.inl j) = 2 * x (Sum.inr ())) :
    x (Sum.inl 0) + ell r α n (fun j => x (Sum.inl j)) = 2 * (Bbig r α n).mulVec x (Sum.inr 1) := by
  have hell : ell r α n (fun j => x (Sum.inl j)) =
      ∑ j : Fin n, x (Sum.inl j.succ) - 2 * ∑ j : Fin n, (ub r α (T r - (j + 1)) : ℤ) * x (Sum.inl j.succ) := by
    unfold ell
    simp only [eps_eq, mul_sub, mul_one, Finset.sum_sub_distrib]
    congr 1
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring
  have hS : ∑ j : Fin (n + 1), x (Sum.inl j) = x (Sum.inl 0) + ∑ j : Fin n, x (Sum.inl j.succ) :=
    Fin.sum_univ_succ _
  rw [Bbig_mulVec_m, hell]
  linarith

theorem psi_eq (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (x : Cols n → ℤ)
    (hσ : ∑ j : Fin (n + 1), x (Sum.inl j) = 2 * x (Sum.inr ())) :
    psi r α n (fun j => x (Sum.inl j)) =
      ((Bbig r α n).mulVec x (Sum.inr 0), (Bbig r α n).mulVec x (Sum.inr 1)) := by
  rw [Bbig_mulVec_q0]
  refine Prod.ext rfl ?_
  show (x (Sum.inl 0) + ell r α n (fun j => x (Sum.inl j))) / 2 = _
  rw [q0_ell r α n x hσ]
  exact Int.mul_ediv_cancel_left _ (by norm_num)


theorem minors (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r)
    (hα : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) (b : ℕ) (hb : r + 1 ≤ b) (n : ℕ)
    (hnb : c r + 1 + b = n) (hn : n < T r) :
    (∃ s : Rows r n → Cols n, Odd ((Bbig r α n).submatrix id s).det) ∧
      ∃ s : (Fin (T r - n) ⊕ Unit) → Cols n, Odd ((Bsmall r α n).submatrix id s).det := by
  have hind := Bbig_indep r hr α hα b hb n hnb hn
  refine ⟨?_, ?_⟩
  · obtain ⟨s, -, hs⟩ := exists_odd_minor (Bbig r α n) hind
    exact ⟨s, hs⟩
  · obtain ⟨s, -, hs⟩ := exists_odd_minor (Bsmall r α n) (Bsmall_indep r α n hind)
    exact ⟨s, hs⟩

theorem odd_ne_zero (d : ℤ) (h : Odd d) : d ≠ 0 := by
  rintro rfl
  exact absurd h (by decide)

theorem ker_mulVec (r : ℕ) {α : GaloisField 2 r} {n : ℕ}
    (x : LinearMap.ker (Bsmall r α n).mulVecLin) : (Bsmall r α n).mulVec x.1 = 0 := by
  have h := LinearMap.mem_ker.mp x.2
  rwa [Matrix.mulVecLin_apply] at h

noncomputable def projK (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (hn : n < T r) :
    LinearMap.ker (Bsmall r α n).mulVecLin →ₗ[ℤ] contactModule r α n :=
  LinearMap.codRestrict (contactModule r α n)
    ((LinearMap.funLeft ℤ ℤ (Sum.inl : Fin (n + 1) → Cols n)) ∘ₗ
      (LinearMap.ker (Bsmall r α n).mulVecLin).subtype)
    (fun x => (ker_to_K r α n hn x.1 (ker_mulVec r x)).1)

theorem projK_bijective (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (hn : n < T r) :
    Function.Bijective (projK r α n hn) := by
  constructor
  · intro x y hxy
    have h1 := ker_to_K r α n hn x.1 (ker_mulVec r x)
    have h2 := ker_to_K r α n hn y.1 (ker_mulVec r y)
    have hq : ∀ j, x.1 (Sum.inl j) = y.1 (Sum.inl j) := fun j => by
      have := congrArg (fun z : contactModule r α n => (z : Fin (n + 1) → ℤ) j) hxy
      exact this
    apply Subtype.ext
    funext a
    rcases a with j | u
    · exact hq j
    · have : 2 * x.1 (Sum.inr ()) = 2 * y.1 (Sum.inr ()) := by
        rw [← h1.2, ← h2.2]
        exact Finset.sum_congr rfl fun j _ => hq j
      simpa using this
  · intro q
    obtain ⟨x, hx, hxq⟩ := K_to_ker r α n hn q.1 q.2
    refine ⟨⟨x, by rw [LinearMap.mem_ker, Matrix.mulVecLin_apply]; exact hx⟩, ?_⟩
    apply Subtype.ext
    funext j
    exact hxq j

theorem kernelRank_proof (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r)
    (hα : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) (b : ℕ) (hb : r + 1 ≤ b) (n : ℕ)
    (hnb : c r + 1 + b = n) (hn : n < T r) : kernelRank r α n b := by
  obtain ⟨-, s, hs⟩ := minors r hr α hα b hb n hnb hn
  have hT := T_eq r (by omega)
  have e := LinearEquiv.finrank_eq (LinearEquiv.ofBijective (projK r α n hn) (projK_bijective r α n hn))
  unfold kernelRank
  rw [← e, finrank_ker_of_minor (Bsmall r α n) s (odd_ne_zero _ hs)]
  simp only [Fintype.card_sum, Fintype.card_fin, Fintype.card_unit]
  omega


theorem eps_rat (r : ℕ) (α : GaloisField 2 r) (m : ℕ) :
    (eps r α m : ℚ) = 1 - 2 * (ub r α m : ℚ) := by
  rw [eps_eq]; push_cast; ring

theorem contactRank_proof (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r)
    (hα : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) (b : ℕ) (hb : r + 1 ≤ b) (n : ℕ)
    (hnb : c r + 1 + b = n) (hn : n < T r) : contactRank r α n := by
  obtain ⟨-, s, hs⟩ := minors r hr α hα b hb n hnb hn
  unfold contactRank
  have hli : LinearIndependent ℚ (contactMatrix r α n).row := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    have hw : Matrix.vecMul (Sum.elim (fun k => -2 * g k) (fun _ => ∑ k, g k))
        ((Bsmall r α n).map (Int.castRingHom ℚ)) = 0 := by
      ext a
      rcases a with j | u
      · have := congrFun hg j
        simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Matrix.row, contactMatrix,
          Pi.zero_apply, eps_rat] at this
        simp [Matrix.vecMul, dotProduct, Fintype.sum_sum_type, Bsmall, Bbig]
        have e : ∑ i, g i * (1 - 2 * (ub r α (n + i - j) : ℚ)) =
            ∑ i, g i - 2 * ∑ i, g i * (ub r α (n + i - j) : ℚ) := by
          simp only [mul_sub, mul_one, Finset.sum_sub_distrib, Finset.mul_sum]
          congr 1
          exact Finset.sum_congr rfl fun i _ => by ring
        rw [e] at this
        have e2 : ∑ x : Fin (T r - n), 2 * g x * (ub r α (n + x - j) : ℚ) =
            2 * ∑ x : Fin (T r - n), g x * (ub r α (n + x - j) : ℚ) := by
          rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun _ _ => by ring
        rw [e2]
        linarith
      · simp [Matrix.vecMul, dotProduct, Fintype.sum_sum_type, Bsmall, Bbig]
        rw [← Finset.mul_sum]
        ring
    have := rows_indep_Q (Bsmall r α n) s (odd_ne_zero _ hs) _ hw
    intro k
    have := congrFun this (Sum.inl k)
    simpa using this
  rw [Matrix.rank_eq_finrank_span_row, finrank_span_eq_card hli]
  simp


theorem psiIntegral_proof (r : ℕ) (_hr : 4 ≤ r) (α : GaloisField 2 r) (n : ℕ) (hn : n < T r) :
    psiIntegral r α n := by
  intro q hq
  obtain ⟨x, hx, hxq⟩ := K_to_ker r α n hn q hq
  have hσ := (ker_to_K r α n hn x hx).2
  have hqx : q = fun j => x (Sum.inl j) := funext fun j => (hxq j).symm
  have := q0_ell r α n x hσ
  rw [hqx]
  exact ⟨_, this⟩

theorem padic_unit_of_odd (D : ℤ) (h : Odd D) : IsUnit (D : ℤ_[2]) := by
  rw [PadicInt.isUnit_iff, PadicInt.norm_intCast_eq_one_iff]
  obtain ⟨k, hk⟩ := h
  exact ⟨1, -k, by push_cast; linarith⟩

theorem psiSurjective_proof (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r)
    (hα : ∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) (b : ℕ) (hb : r + 1 ≤ b) (n : ℕ)
    (hnb : c r + 1 + b = n) (hn : n < T r) : psiSurjective r α n := by
  obtain ⟨⟨s, hs⟩, -⟩ := minors r hr α hα b hb n hnb hn
  set D := ((Bbig r α n).submatrix id s).det with hD
  have hDu := padic_unit_of_odd D hs
  have hpsi : ∀ t : Fin 2, ∃ q ∈ contactModule r α n,
      psi r α n q = (if t = 0 then D else 0, if t = 0 then 0 else D) := by
    intro t
    obtain ⟨x, hx, -⟩ := adj_sol (Bbig r α n) s (Pi.single (Sum.inr t) 1)
    have hsm : (Bsmall r α n).mulVec x = 0 := by
      ext a
      have := congrFun hx (Sum.inl a)
      simpa [Bsmall, Matrix.mulVec, dotProduct] using this
    obtain ⟨hK, hσ⟩ := ker_to_K r α n hn x hsm
    refine ⟨_, hK, ?_⟩
    rw [psi_eq r α n x hσ]
    have h0 := congrFun hx (Sum.inr 0)
    have h1 := congrFun hx (Sum.inr 1)
    fin_cases t
    · simp at h0 h1 ⊢
      simp [h0, h1]
      rfl
    · simp at h0 h1 ⊢
      simp [h0, h1]
      rfl
  obtain ⟨q0, hq0, hp0⟩ := hpsi 0
  obtain ⟨q1, hq1, hp1⟩ := hpsi 1
  unfold psiSurjective
  rw [eq_top_iff]
  rintro ⟨u, v⟩ -
  have m0 : ((D : ℤ_[2]), (0 : ℤ_[2])) ∈ Submodule.span ℤ_[2]
      ((fun q : Fin (n + 1) → ℤ => (((psi r α n q).1 : ℤ_[2]), ((psi r α n q).2 : ℤ_[2]))) ''
        (contactModule r α n : Set (Fin (n + 1) → ℤ))) := by
    refine Submodule.subset_span ⟨q0, hq0, ?_⟩
    simp [hp0]
  have m1 : ((0 : ℤ_[2]), (D : ℤ_[2])) ∈ Submodule.span ℤ_[2]
      ((fun q : Fin (n + 1) → ℤ => (((psi r α n q).1 : ℤ_[2]), ((psi r α n q).2 : ℤ_[2]))) ''
        (contactModule r α n : Set (Fin (n + 1) → ℤ))) := by
    refine Submodule.subset_span ⟨q1, hq1, ?_⟩
    simp [hp1]
  have := Submodule.add_mem _ (Submodule.smul_mem _ (u * ↑hDu.unit⁻¹) m0)
    (Submodule.smul_mem _ (v * ↑hDu.unit⁻¹) m1)
  have hinv : (D : ℤ_[2]) * ↑hDu.unit⁻¹ = 1 := by
    have := hDu.unit.mul_inv
    rwa [IsUnit.unit_spec] at this
  convert this using 1
  ext <;> simp <;> rw [mul_assoc, mul_comm _ (D : ℤ_[2]), hinv, mul_one]


theorem padicNorm_pow (w : ℚ) (k : ℕ) : padicNorm 2 (w ^ k) = padicNorm 2 w ^ k := by
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ, padicNorm.mul, ih, pow_succ]

theorem padic_nonvanish (P : ℤ[X]) (h0 : Odd (P.coeff 0)) (w : ℚ) (hw : w ≠ 0)
    (hv : 0 < padicValRat 2 w) : aeval w P ≠ 0 := by
  have hP : aeval w P = ∑ i ∈ Finset.range P.natDegree, (P.coeff (i + 1) : ℚ) * w ^ (i + 1)
      + (P.coeff 0 : ℚ) := by
    rw [aeval_def, eval₂_eq_sum_range, Finset.sum_range_succ']
    simp
  have hw1 : padicNorm 2 w < 1 := by
    rw [padicNorm.eq_zpow_of_nonzero hw]
    exact zpow_lt_one_of_neg₀ (by norm_num) (by omega)
  have hS : padicNorm 2 (∑ i ∈ Finset.range P.natDegree, (P.coeff (i + 1) : ℚ) * w ^ (i + 1)) < 1 := by
    refine padicNorm.sum_lt' (fun i _ => ?_) one_pos
    rw [padicNorm.mul]
    calc padicNorm 2 (P.coeff (i + 1) : ℚ) * padicNorm 2 (w ^ (i + 1)) ≤ 1 * padicNorm 2 (w ^ (i + 1)) :=
          mul_le_mul_of_nonneg_right (padicNorm.of_int _) (padicNorm.nonneg _)
      _ = padicNorm 2 w ^ (i + 1) := by rw [one_mul, padicNorm_pow]
      _ ≤ padicNorm 2 w := pow_le_of_le_one (padicNorm.nonneg _) hw1.le (by omega)
      _ < 1 := hw1
  have hP0 : padicNorm 2 (P.coeff 0 : ℚ) = 1 := by
    rw [padicNorm.int_eq_one_iff]
    rintro ⟨k, hk⟩
    obtain ⟨m, hm⟩ := h0
    omega
  rw [hP]
  intro h
  have hne : padicNorm 2 (∑ i ∈ Finset.range P.natDegree, (P.coeff (i + 1) : ℚ) * w ^ (i + 1)) ≠
      padicNorm 2 (P.coeff 0 : ℚ) := by
    rw [hP0]; exact hS.ne
  have := padicNorm.add_eq_max_of_ne hne
  rw [h, hP0, padicNorm.zero] at this
  have h2 := le_max_right (padicNorm 2 (∑ i ∈ Finset.range P.natDegree, (P.coeff (i + 1) : ℚ) * w ^ (i + 1))) (1 : ℚ)
  linarith


theorem G_mod2 (r : ℕ) (α : GaloisField 2 r) :
    (G r α).map (Int.castRingHom (ZMod 2)) = ∑ j ∈ Finset.range (T r), (X : (ZMod 2)[X]) ^ j := by
  simp only [G, Polynomial.map_sum, Polynomial.map_mul, map_C, Polynomial.map_pow, map_X]
  refine Finset.sum_congr rfl fun j _ => ?_
  have h2 : (2 : ZMod 2) = 0 := by decide
  have : (Int.castRingHom (ZMod 2)) (eps r α j) = 1 := by
    rw [eps_eq]; simp [h2]
  rw [this, C_1, one_mul]

theorem mod2_rel (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (hn : n < T r) (Q R S : ℤ[X])
    (hQ : ∀ m, n < m → Q.coeff m = 0) (hR : ∀ m, n ≤ m → R.coeff m = 0)
    (e : Q * G r α - R = X ^ T r * S) :
    Q.map (Int.castRingHom (ZMod 2)) = R.map (Int.castRingHom (ZMod 2)) * (1 - X) := by
  have h := congrArg (Polynomial.map (Int.castRingHom (ZMod 2))) e
  simp only [Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_pow, map_X, G_mod2] at h
  have hg := geom_sum_mul (X : (ZMod 2)[X]) (T r)
  have hE : Q.map (Int.castRingHom (ZMod 2)) + R.map (Int.castRingHom (ZMod 2)) * (X - 1) =
      X ^ T r * (Q.map (Int.castRingHom (ZMod 2)) - S.map (Int.castRingHom (ZMod 2)) * (X - 1)) := by
    linear_combination (-(X - 1)) * h + (Q.map (Int.castRingHom (ZMod 2))) * hg
  have hW : Q.map (Int.castRingHom (ZMod 2)) - S.map (Int.castRingHom (ZMod 2)) * (X - 1) = 0 := by
    ext k
    have h1 := congrArg (fun p => p.coeff (k + T r)) hE
    simp only [coeff_X_pow_mul] at h1
    obtain ⟨m', hm'⟩ : ∃ m', k + T r = m' + 1 := ⟨k + T r - 1, by omega⟩
    have hRc : (R.map (Int.castRingHom (ZMod 2)) * (X - 1)).coeff (k + T r) = 0 := by
      rw [hm', mul_sub, mul_one, coeff_sub, coeff_mul_X, coeff_map, coeff_map,
        hR m' (by omega), hR (m' + 1) (by omega)]
      simp
    rw [coeff_add, hRc, add_zero, coeff_map, hQ (k + T r) (by omega)] at h1
    simpa using h1.symm
  rw [hW, mul_zero] at hE
  linear_combination hE


theorem qG_coeff_T (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (hn : n < T r) (q : Fin (n + 1) → ℤ) :
    (qpoly n q * G r α).coeff (T r) = ell r α n q := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun a b => (qpoly n q).coeff a * (G r α).coeff b)]
  have h1 : ∑ k ∈ Finset.range (T r + 1), (qpoly n q).coeff k * (G r α).coeff (T r - k) =
      ∑ k ∈ Finset.range (n + 1), (qpoly n q).coeff k * (G r α).coeff (T r - k) := by
    symm
    refine Finset.sum_subset (Finset.range_subset_range.mpr (by omega)) ?_
    intro k hk hk'
    have : ¬ (k < n + 1) := fun h => hk' (Finset.mem_range.mpr h)
    rw [qpoly_coeff]; simp [this]
  rw [h1, Finset.sum_range_succ']
  simp only [Nat.sub_zero, G_coeff, lt_irrefl, ite_false, mul_zero, add_zero]
  unfold ell
  rw [← Fin.sum_univ_eq_sum_range
    (fun j => (qpoly n q).coeff (j + 1) * (if T r - (j + 1) < T r then eps r α (T r - (j + 1)) else 0)) n]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hj := j.2
  rw [qpoly_coeff]
  have : T r - ((j : ℕ) + 1) < T r := by omega
  simp only [show (j : ℕ) + 1 < n + 1 by omega, ↓reduceDIte, this, ite_true]
  rfl


theorem crossPart_proof (r : ℕ) (hr : 4 ≤ r) (α : GaloisField 2 r) (n : ℕ) (hn : n < T r) :
    crossPart r α n := by
  intro q₀ hq₀ q₁ hq₁ R₀ R₁ S₀ S₁ hR₀ hR₁ e₀ e₁
  have hQ : ∀ q : Fin (n + 1) → ℤ, ∀ m, n < m → (qpoly n q).coeff m = 0 := fun q m hm => by
    rw [qpoly_coeff]; simp [show ¬ m < n + 1 by omega]
  have hRc : ∀ R : ℤ[X], R.degree < n → ∀ m, n ≤ m → R.coeff m = 0 := fun R h m hm =>
    coeff_eq_zero_of_degree_lt (lt_of_lt_of_le h (by exact_mod_cast hm))
  have hcr : qpoly n q₀ * R₁ - qpoly n q₁ * R₀ =
      X ^ T r * (qpoly n q₁ * S₀ - qpoly n q₀ * S₁) := by
    have a0 : R₀ = qpoly n q₀ * G r α - X ^ T r * S₀ := by linear_combination -e₀
    have a1 : R₁ = qpoly n q₁ * G r α - X ^ T r * S₁ := by linear_combination -e₁
    rw [a0, a1]; ring
  -- evenness
  have m0 := mod2_rel r α n hn _ R₀ S₀ (hQ q₀) (hRc R₀ hR₀) e₀
  have m1 := mod2_rel r α n hn _ R₁ S₁ (hQ q₁) (hRc R₁ hR₁) e₁
  have hmap : (qpoly n q₀ * R₁ - qpoly n q₁ * R₀).map (Int.castRingHom (ZMod 2)) = 0 := by
    simp only [Polynomial.map_sub, Polynomial.map_mul]
    rw [m0, m1]; ring
  have hev : ∀ k, 2 ∣ (qpoly n q₀ * R₁ - qpoly n q₁ * R₀).coeff k := by
    intro k
    have := congrArg (fun p => p.coeff k) hmap
    simp only [coeff_map, coeff_zero] at this
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).mp this
  -- the X^T coefficient
  have hS : ∀ (q : Fin (n + 1) → ℤ) (R S : ℤ[X]), R.degree < n →
      qpoly n q * G r α - R = X ^ T r * S → S.coeff 0 = ell r α n q := by
    intro q R S hR e
    have := congrArg (fun p => p.coeff (T r)) e
    simp only [coeff_sub, coeff_X_pow_mul', le_refl, ite_true, Nat.sub_self] at this
    rw [qG_coeff_T r α n hn q, hRc R hR (T r) (by omega)] at this
    linarith
  have hint := psiIntegral_proof r hr α n hn
  have h2m : ∀ q ∈ contactModule r α n, 2 * (psi r α n q).2 = q 0 + ell r α n q := fun q hq =>
    Int.mul_ediv_cancel' (hint q hq)
  have hC0 : (qpoly n q₁ * S₀ - qpoly n q₀ * S₁).coeff 0 = -2 * psiDet r α n q₀ q₁ := by
    rw [coeff_sub, mul_coeff_zero, mul_coeff_zero, hS q₀ R₀ S₀ hR₀ e₀, hS q₁ R₁ S₁ hR₁ e₁,
      qpoly_coeff, qpoly_coeff]
    simp only [show (0 : ℕ) < n + 1 by omega, ↓reduceDIte]
    have h0 := h2m q₀ hq₀
    have h1 := h2m q₁ hq₁
    unfold psiDet psi
    unfold psi at h0 h1
    simp only at h0 h1 ⊢
    show q₁ 0 * ell r α n q₀ - q₀ 0 * ell r α n q₁ = _
    linear_combination (-(q₁ 0)) * h0 + (q₀ 0) * h1
  have hXT : (qpoly n q₀ * R₁ - qpoly n q₁ * R₀).coeff (T r) =
      (qpoly n q₁ * S₀ - qpoly n q₀ * S₁).coeff 0 := by
    rw [hcr, coeff_X_pow_mul']
    simp
  have hCev : ∀ k, 2 ∣ (qpoly n q₁ * S₀ - qpoly n q₀ * S₁).coeff k := by
    intro k
    have := hev (k + T r)
    rw [hcr, coeff_X_pow_mul] at this
    exact this
  refine ⟨hev, by rw [hXT, hC0], fun hodd => ?_⟩
  set C' := qpoly n q₁ * S₀ - qpoly n q₀ * S₁ with hC'
  have hdet0 : psiDet r α n q₀ q₁ ≠ 0 := odd_ne_zero _ hodd
  have hg2 : (2 : ℤ) ∣ C'.content :=
    Polynomial.dvd_content_iff_C_dvd.mpr ((Polynomial.C_dvd_iff_dvd_coeff _ _).mpr hCev)
  obtain ⟨g', hg'⟩ := hg2
  have hdec := Polynomial.eq_C_content_mul_primPart C'
  have hc0 : C'.coeff 0 = C'.content * C'.primPart.coeff 0 := by
    conv_lhs => rw [hdec]
    rw [coeff_C_mul]
  rw [hC0, hg'] at hc0
  have hodd' : Odd (g' * C'.primPart.coeff 0) := by
    have : g' * C'.primPart.coeff 0 = -psiDet r α n q₀ q₁ := by linarith
    rw [this]; exact hodd.neg
  have hP0 : Odd (C'.primPart.coeff 0) := (Int.odd_mul.mp hodd').2
  exact ⟨hP0, fun w hw hv => padic_nonvanish _ hP0 w hw hv⟩


/-! The claim -/

theorem claim : statement := by
  intro r hr α hα b hb hbn
  exact ⟨contactRank_proof r hr α hα b hb _ rfl hbn, kernelRank_proof r hr α hα b hb _ rfl hbn,
    psiIntegral_proof r hr α _ hbn, psiSurjective_proof r hr α hα b hb _ rfl hbn,
    gradeBound_proof r hr α hα _, crossPart_proof r hr α _ hbn⟩


end Collatz.L10758
