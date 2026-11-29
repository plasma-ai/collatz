/-
Collatz/ModelsComputation/L11207_PolynomialQuadraticKernel/Proof.lean -- proof of
claim L11207.

Wiki claim: wiki/theory/models_computation/L11207_polynomial_quadratic_kernel (see
Statement.lean for the statement transcription; the card's _proof.md page carries
the prose proof this module renders).

Proof route:

* Exponent combinatorics: Abel summation and the sum of distinct naturals
  (`sum_distinct_ge`, `S_lower`, `S_upper`) bound the exponent of every term of
  every maximal minor of `K` between `A_n` and `d*C(n) - A_n` (`exSum_bounds`,
  `minor_dvd`, `minor_natDegree`); the minimizing permutation of the leftmost
  columns is unique (`minimizer_eq_rev`), so that minor is nonzero
  (`det_firstCols_ne_zero`).
* Kernel family: a unimodular completion of the kernel columns
  (`exists_unimodular_kernel_columns`), reduced to independent leading rows
  (`pB2_reduce`, `pB2_main`), has degree sum at most `d*C(n) - 2*A_n`: a
  block-determinant identity (`pB2_ident`) gives
  `deg(minor of K) = deg(minor of kernel) + deg(det P)`, with `X^(A_n)`
  dividing `det P` (`pB2_deg_bound`). This yields the dimension bound
  `kerSpace_finrank_ge`, `dim_lower`.
* Reduced bases: predictable degree (`pred_deg`) gives the dimension identity
  `dim_identity`, and the rank bound `rank_le` shows a reduced basis has at most
  `k` rows, so its degree sum obeys the bound (`part2`).
* Integral relation: the weights `w_k` have the closed form `wk_formula`;
  clearing each row by `5*3^(...)` gives integer entries `Wint` below `B`
  (`Wint_eq`, `Wint_le`). The pigeonhole `siegel_abstract` against a maximal
  independent set of coefficient rows, with the dimension bound and the counting
  inequality `count_ineq` (`hnum_aux`), gives a small integral kernel tuple
  (`exists_integral_kernel`); dividing out `6561 X - 1024` while the tuple
  vanishes at `q0` (`ell_step`, `reduce_q0`) keeps the coefficient bound and
  gives `P(q0) != 0` (`part3`).
* Specialization price: `lamVal` is the integral vector, its cast is the
  stated expression, it lies in `Gamma` by the row identity and
  `h_k = z0^k w_k`, and the weighted bound follows from `|P_j(q0)| <= H/(1-q0)`,
  `2^(38d) z0^(-j) <= 3^(27d)` and monotonicity of `L_j` (`part4`).
-/
import Collatz.ModelsComputation.L11207_PolynomialQuadraticKernel.Statement

set_option exponentiation.threshold 400

namespace Collatz.L11207

open Polynomial Collatz.L11178 Finset

theorem triC_eq_choose (n : ℕ) : triC n = n.choose 2 := (Nat.choose_two_right n).symm

theorem triC_succ (n : ℕ) : triC (n + 1) = triC n + n := by
  rw [triC_eq_choose, triC_eq_choose, Nat.choose_succ_succ, Nat.choose_one_right]
  ring

theorem AA_eq_choose (n : ℕ) : AA n = n.choose 3 := by
  unfold AA
  rw [Nat.choose_eq_descFactorial_div_factorial]
  simp only [Nat.descFactorial_succ, Nat.descFactorial_zero, Nat.factorial]
  have : (n - 2) * ((n - 1) * ((n - 0) * 1)) = n * (n - 1) * (n - 2) := by
    rw [Nat.sub_zero]; ring
  rw [this]

theorem AA_succ (n : ℕ) : AA (n + 1) = AA n + triC n := by
  rw [AA_eq_choose, AA_eq_choose, Nat.choose_succ_succ, triC_eq_choose]
  ring

/-- Distinct naturals have sum at least `C(card)`. -/
theorem sum_distinct_ge (S : Finset ℕ) : triC S.card ≤ ∑ x ∈ S, x := by
  refine Finset.induction_on_max S (by simp [triC]) ?_
  intro a s h ih
  · have ha : a ∉ s := fun hm => lt_irrefl _ (h a hm)
    rw [Finset.sum_insert ha, Finset.card_insert_of_notMem ha, triC_succ]
    have : s.card ≤ a := by
      calc s.card ≤ (Finset.range a).card :=
            Finset.card_le_card (fun x hx => Finset.mem_range.2 (h x hx))
        _ = a := by simp
    omega

theorem sum_inj_ge (T : Finset ℕ) (g : ℕ → ℕ) (hg : Set.InjOn g T) :
    triC T.card ≤ ∑ t ∈ T, g t := by
  have h := sum_distinct_ge (T.image g)
  rw [Finset.card_image_of_injOn hg, Finset.sum_image hg] at h
  exact h

theorem sum_inj_le (T : Finset ℕ) (g : ℕ → ℕ) (d : ℕ) (hg : Set.InjOn g T)
    (hd : ∀ t ∈ T, g t ≤ d) : ∑ t ∈ T, g t + triC T.card ≤ T.card * d := by
  have hinj : Set.InjOn (fun t => d - g t) T := by
    intro a ha b hb hab
    have := hd a ha; have := hd b hb
    apply hg ha hb
    simp only at hab
    omega
  have h := sum_inj_ge T (fun t => d - g t) hinj
  have h2 : ∑ t ∈ T, (d - g t) + ∑ t ∈ T, g t = T.card * d := by
    rw [← Finset.sum_add_distrib]
    rw [Finset.sum_congr rfl (fun t ht => Nat.sub_add_cancel (hd t ht))]
    simp
  omega

theorem S_lower (g : ℕ → ℕ) : ∀ n, Set.InjOn g (Set.Iio n) →
    AA n ≤ ∑ t ∈ range n, t * g t := by
  intro n
  induction n generalizing g with
  | zero => intro _; simp [AA]
  | succ n ih =>
    intro hg
    have h1 : Set.InjOn (fun t => g (t + 1)) (Set.Iio n) := by
      intro a ha b hb hab
      have := hg (show a + 1 ∈ Set.Iio (n + 1) by simp at ha ⊢; omega)
        (show b + 1 ∈ Set.Iio (n + 1) by simp at hb ⊢; omega) hab
      omega
    have h2 := ih (fun t => g (t + 1)) h1
    have h3 := sum_inj_ge (Finset.range n) (fun t => g (t + 1)) (h1.mono (by intro x hx; simpa using hx))
    rw [Finset.card_range] at h3
    rw [Finset.sum_range_succ' (fun t => t * g t) n, AA_succ]
    have : ∑ t ∈ range n, (t + 1) * g (t + 1) =
        ∑ t ∈ range n, t * g (t + 1) + ∑ t ∈ range n, g (t + 1) := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun t _ => by ring
    simp only [zero_mul, add_zero]
    omega

theorem S_upper (d : ℕ) (g : ℕ → ℕ) : ∀ n, Set.InjOn g (Set.Iio n) → (∀ t < n, g t ≤ d) →
    ∑ t ∈ range n, t * g t + AA n ≤ d * triC n := by
  intro n
  induction n generalizing g with
  | zero => intro _ _; simp [AA]
  | succ n ih =>
    intro hg hd
    have h1 : Set.InjOn (fun t => g (t + 1)) (Set.Iio n) := by
      intro a ha b hb hab
      have := hg (show a + 1 ∈ Set.Iio (n + 1) by simp at ha ⊢; omega)
        (show b + 1 ∈ Set.Iio (n + 1) by simp at hb ⊢; omega) hab
      omega
    have h2 := ih (fun t => g (t + 1)) h1 (fun t ht => hd (t + 1) (by omega))
    have h3 := sum_inj_le (Finset.range n) (fun t => g (t + 1)) d
      (h1.mono (by intro x hx; simpa using hx)) (fun t ht => hd (t + 1) (by simp at ht; omega))
    rw [Finset.card_range] at h3
    rw [Finset.sum_range_succ' (fun t => t * g t) n, AA_succ, triC_succ]
    have : ∑ t ∈ range n, (t + 1) * g (t + 1) =
        ∑ t ∈ range n, t * g (t + 1) + ∑ t ∈ range n, g (t + 1) := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun t _ => by ring
    simp only [zero_mul, add_zero]
    have h4 : d * (triC n + n) = d * triC n + n * d := by ring
    omega

theorem wk_eq (ε : ℕ → Bool) (k : ℕ) :
    wk ε k = (2 / 3 : ℚ) ^ bigE ε k * (c0 + c1 * (32 / 27 : ℚ) ^ k) := by
  unfold wk hk z1
  have hz : z0 ^ k ≠ 0 := pow_ne_zero _ (by unfold z0; positivity)
  rw [mul_pow]
  field_simp

theorem wk_pos (ε : ℕ → Bool) (k : ℕ) : 0 < wk ε k := by
  rw [wk_eq]
  have h1 : (1 : ℚ) ≤ (32 / 27 : ℚ) ^ k := one_le_pow₀ (by norm_num)
  have h2 : 0 < c0 + c1 * (32 / 27 : ℚ) ^ k := by
    unfold c0 c1
    have : (56 / 5 * (32 / 27 : ℚ) ^ 5) * 1 ≤ (56 / 5 * (32 / 27 : ℚ) ^ 5) * (32 / 27 : ℚ) ^ k :=
      mul_le_mul_of_nonneg_left h1 (by positivity)
    norm_num at this ⊢
    linarith
  positivity

theorem wk_ne (ε : ℕ → Bool) (k : ℕ) : wk ε k ≠ 0 := (wk_pos ε k).ne'

/-- Exponent of the term of the permutation `σ` in the minor on the columns `c`. -/
def exSum {n d : ℕ} (c : Fin n → Fin (d + 1)) (σ : Equiv.Perm (Fin n)) : ℕ :=
  ∑ i, (σ i : ℕ) * (c i : ℕ)

theorem exSum_eq_range {n d : ℕ} (c : Fin n → Fin (d + 1)) (σ : Equiv.Perm (Fin n)) :
    exSum c σ = ∑ t ∈ range n, t * (fun t : ℕ => if h : t < n then (c (σ.symm ⟨t, h⟩) : ℕ) else 0) t := by
  unfold exSum
  rw [← Fin.sum_univ_eq_sum_range (fun t => t * (fun t : ℕ => if h : t < n then (c (σ.symm ⟨t, h⟩) : ℕ) else 0) t) n]
  rw [← Equiv.sum_comp σ (fun t : Fin n => (t : ℕ) * (fun t : ℕ => if h : t < n then (c (σ.symm ⟨t, h⟩) : ℕ) else 0) t)]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp

theorem exSum_bounds {n d : ℕ} (c : Fin n → Fin (d + 1)) (hc : Function.Injective c)
    (σ : Equiv.Perm (Fin n)) :
    AA n ≤ exSum c σ ∧ exSum c σ + AA n ≤ d * triC n := by
  set g : ℕ → ℕ := fun t => if h : t < n then (c (σ.symm ⟨t, h⟩) : ℕ) else 0 with hg
  have hinj : Set.InjOn g (Set.Iio n) := by
    intro a ha b hb hab
    simp only [Set.mem_Iio] at ha hb
    simp only [hg, ha, hb, ↓reduceDIte] at hab
    have h1 := hc (Fin.ext hab)
    have h2 := σ.symm.injective h1
    simpa using congrArg Fin.val h2
  rw [exSum_eq_range]
  refine ⟨S_lower g n hinj, S_upper d g n hinj ?_⟩
  intro t ht
  simp only [hg, ht, ↓reduceDIte]
  have := (c (σ.symm ⟨t, ht⟩)).2
  omega

theorem det_minor_eq (ε : ℕ → Bool) (J n d : ℕ) (c : Fin n → Fin (d + 1)) :
    ((Kmat ε J n d).submatrix id c).det =
      ∑ σ : Equiv.Perm (Fin n),
        C (((Equiv.Perm.sign σ : ℤˣ) : ℚ) * ∏ i, wk ε (J + (σ i : ℕ) + (c i : ℕ))) *
          X ^ exSum c σ := by
  rw [Matrix.det_apply']
  refine Finset.sum_congr rfl fun σ _ => ?_
  simp only [Matrix.submatrix_apply, id, Kmat]
  rw [Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum, ← map_prod, exSum]
  simp only [map_mul, map_intCast, map_prod]
  ring

theorem minor_dvd (ε : ℕ → Bool) (J n d : ℕ) (c : Fin n → Fin (d + 1)) (hc : Function.Injective c) :
    (X : ℚ[X]) ^ AA n ∣ ((Kmat ε J n d).submatrix id c).det := by
  rw [det_minor_eq]
  refine Finset.dvd_sum fun σ _ => ?_
  refine Dvd.dvd.mul_left ?_ _
  exact pow_dvd_pow _ (exSum_bounds c hc σ).1

theorem minor_natDegree (ε : ℕ → Bool) (J n d : ℕ) (c : Fin n → Fin (d + 1))
    (hc : Function.Injective c) :
    (((Kmat ε J n d).submatrix id c).det).natDegree + AA n ≤ d * triC n := by
  have : (((Kmat ε J n d).submatrix id c).det).natDegree ≤ d * triC n - AA n := by
    rw [det_minor_eq]
    refine Polynomial.natDegree_sum_le_of_forall_le _ _ fun σ _ => ?_
    refine (Polynomial.natDegree_C_mul_X_pow_le _ _).trans ?_
    have := (exSum_bounds c hc σ).2
    omega
  have h2 : AA n ≤ d * triC n := by
    have := (exSum_bounds c hc 1).2
    omega
  omega

/-- The first `n` columns. -/
def firstCols (n d : ℕ) (h : n ≤ d + 1) : Fin n → Fin (d + 1) := Fin.castLE h

theorem firstCols_inj (n d : ℕ) (h : n ≤ d + 1) : Function.Injective (firstCols n d h) :=
  Fin.castLE_injective h

theorem exSum_swap {n d : ℕ} (c : Fin n → Fin (d + 1)) (σ : Equiv.Perm (Fin n)) (i j : Fin n)
    (hij : i < j) :
    (exSum c (σ * Equiv.swap i j) : ℤ) =
      exSum c σ + ((σ i : ℕ) - (σ j : ℕ) : ℤ) * ((c j : ℕ) - (c i : ℕ) : ℤ) := by
  unfold exSum
  push_cast
  rw [← sub_eq_iff_eq_add', ← Finset.sum_sub_distrib]
  rw [Finset.sum_eq_add i j (ne_of_lt hij) (by
    intro k _ hk
    simp [Equiv.swap_apply_of_ne_of_ne hk.1 hk.2]) (by simp) (by simp)]
  simp [Equiv.swap_apply_left, Equiv.swap_apply_right]
  ring


theorem minimizer_eq_rev (n d : ℕ) (h : n ≤ d + 1) (σ : Equiv.Perm (Fin n))
    (hmin : ∀ τ, exSum (firstCols n d h) σ ≤ exSum (firstCols n d h) τ) :
    σ = Fin.revPerm := by
  have hanti : ∀ i j : Fin n, i < j → σ j < σ i := by
    intro i j hij
    by_contra hnot
    have hne : σ i ≠ σ j := fun e => (ne_of_lt hij) (σ.injective e)
    have hlt : σ i < σ j := lt_of_le_of_ne (not_lt.1 hnot) hne
    have h1 := hmin (σ * Equiv.swap i j)
    have h2 := exSum_swap (firstCols n d h) σ i j hij
    have h3 : (σ i : ℕ) < σ j := hlt
    have h4 : (i : ℕ) < j := hij
    have e1 : ((firstCols n d h j : Fin (d + 1)) : ℕ) = j := rfl
    have e2 : ((firstCols n d h i : Fin (d + 1)) : ℕ) = i := rfl
    rw [e1, e2] at h2
    have h5 : ((σ i : ℕ) - (σ j : ℕ) : ℤ) < 0 := by omega
    have h6 : (0 : ℤ) < ((j : ℕ) - (i : ℕ) : ℤ) := by omega
    have h7 := mul_neg_of_neg_of_pos h5 h6
    have h8 : (exSum (firstCols n d h) σ : ℤ) ≤ exSum (firstCols n d h) (σ * Equiv.swap i j) := by
      exact_mod_cast h1
    omega
  have hsm : StrictMono (fun i : Fin n => σ (Fin.rev i)) := by
    intro i j hij
    exact hanti _ _ (Fin.rev_lt_rev.2 hij)
  have hid := hsm.eq_id
  ext i
  have := congrFun hid (Fin.rev i)
  simp only [id] at this
  simp only [Fin.revPerm_apply]
  rw [← this]
  simp

theorem det_firstCols_ne_zero (ε : ℕ → Bool) (J n d : ℕ) (h : n ≤ d + 1) :
    ((Kmat ε J n d).submatrix id (firstCols n d h)).det ≠ 0 := by
  classical
  by_cases hn : n = 0
  · subst hn; simp
  have hne : (Finset.univ : Finset (Equiv.Perm (Fin n))).Nonempty := Finset.univ_nonempty
  obtain ⟨σ0, -, hσ0⟩ := Finset.exists_min_image Finset.univ (exSum (firstCols n d h)) hne
  have hmin : ∀ τ, exSum (firstCols n d h) σ0 ≤ exSum (firstCols n d h) τ :=
    fun τ => hσ0 τ (Finset.mem_univ _)
  have hrev0 := minimizer_eq_rev n d h σ0 hmin
  intro hdet
  have hcoef := congrArg (fun p => p.coeff (exSum (firstCols n d h) σ0)) hdet
  simp only [det_minor_eq, finsetSum_coeff, coeff_C_mul_X_pow, coeff_zero] at hcoef
  rw [Finset.sum_eq_single σ0] at hcoef
  · simp only [ite_true] at hcoef
    have hne1 : (((Equiv.Perm.sign σ0 : ℤˣ) : ℤ) : ℚ) ≠ 0 := by
      have := Units.ne_zero (Equiv.Perm.sign σ0)
      exact_mod_cast this
    have hne2 : ∏ i, wk ε (J + (σ0 i : ℕ) + (firstCols n d h i : ℕ)) ≠ 0 :=
      Finset.prod_ne_zero_iff.mpr fun i _ => wk_ne _ _
    exact mul_ne_zero hne1 hne2 hcoef
  · intro τ _ hτ
    refine ite_eq_right_iff.mpr fun he => absurd ?_ hτ
    have hmin' : ∀ ρ, exSum (firstCols n d h) τ ≤ exSum (firstCols n d h) ρ := by
      intro ρ
      rw [← he]; exact hmin ρ
    rw [minimizer_eq_rev n d h τ hmin', hrev0]
  · simp

section KernelColumns


theorem pB1_cols_indep {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℚ[X]) (g : Fin n → Fin m)
    (hg : (A.submatrix id g).det ≠ 0) :
    LinearIndependent ℚ[X] (fun i : Fin n => (fun k => A k (g i))) := by
  rw [Fintype.linearIndependent_iff]
  intro c hc
  have h : (A.submatrix id g).mulVec c = 0 := by
    funext r
    have := congrFun hc r
    simpa [Matrix.mulVec, dotProduct, mul_comm] using this
  exact fun i => congrFun (Matrix.eq_zero_of_mulVec_eq_zero hg h) i

theorem pB1_kernel_vecs {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℚ[X])
    (g : Fin n → Fin m) (hg : (A.submatrix id g).det ≠ 0) :
    ∃ v : {j // j ∉ Set.range g} → (Fin m → ℚ[X]),
      (∀ j, A.mulVec (v j) = 0) ∧ LinearIndependent ℚ[X] v := by
  classical
  set B := A.submatrix id g with hB
  let w : Fin m → (Fin n → ℚ[X]) := fun j => B.adjugate.mulVec (fun r => A r j)
  let v : {j // j ∉ Set.range g} → (Fin m → ℚ[X]) := fun j =>
    B.det • Pi.single j.1 1 - ∑ i, (w j.1 i) • Pi.single (g i) 1
  have hv : ∀ j, ∀ k, v j k = B.det * (Pi.single j.1 (1 : ℚ[X]) : Fin m → ℚ[X]) k -
      ∑ i, w j.1 i * (Pi.single (g i) (1 : ℚ[X]) : Fin m → ℚ[X]) k := by
    intro j k
    simp [v]
  refine ⟨v, ?_, ?_⟩
  · intro j
    have h1 : B.mulVec (w j.1) = B.det • (fun r => A r j.1) := by
      simp only [w, Matrix.mulVec_mulVec, Matrix.mul_adjugate]
      simp [Matrix.smul_mulVec]
    funext r
    have h2 := congrFun h1 r
    simp only [hB, Matrix.mulVec, dotProduct, Matrix.submatrix_apply, id, Pi.smul_apply,
      smul_eq_mul] at h2
    simp only [Matrix.mulVec, dotProduct, hv, mul_sub, Finset.sum_sub_distrib, Pi.zero_apply]
    have e1 : ∑ x, A r x * (B.det * (Pi.single j.1 (1 : ℚ[X]) :
        Fin m → ℚ[X]) x) = B.det * A r j.1 := by
      simp [Pi.single_apply, mul_comm]
    have e2 : ∑ x, A r x * ∑ i, w j.1 i * (Pi.single (g i) (1 : ℚ[X]) :
        Fin m → ℚ[X]) x = ∑ x, A r (g x) * w j.1 x := by
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp [Pi.single_apply, mul_comm]
    rw [e1, e2, h2]
    ring
  · rw [Fintype.linearIndependent_iff]
    intro c hc j0
    have h := congrFun hc j0.1
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, hv, Pi.zero_apply] at h
    have hj : ∀ i, (Pi.single (g i) (1 : ℚ[X]) : Fin m → ℚ[X]) j0.1 = 0 :=
      fun i => Pi.single_eq_of_ne (fun h => j0.2 ⟨i, h.symm⟩) _
    simp only [hj] at h
    rw [Finset.sum_eq_single j0] at h
    · simpa [hg] using h
    · intro b _ hb
      have : j0.1 ≠ b.1 := fun h => hb (Subtype.ext h.symm)
      simp [this]
    · simp

theorem exists_unimodular_kernel_columns (n m kr : ℕ) (hmk : n + kr = m) (A : Matrix (Fin n) (Fin m) ℚ[X])
    (hne : ∃ g : Fin n → Fin m, Function.Injective g ∧
      (A.submatrix id g).det ≠ 0) :
    ∃ (U : Matrix (Fin m) (Fin m) ℚ[X]) (J : Finset (Fin m)),
      IsUnit U.det ∧ J.card = kr ∧ ∀ j ∈ J, A.mulVec (fun k => U k j) = 0 := by
  classical
  obtain ⟨g, hginj, hgdet⟩ := hne
  let K : Submodule ℚ[X] (Fin m → ℚ[X]) := LinearMap.ker A.mulVecLin
  obtain ⟨r, snf⟩ := K.smithNormalForm (Pi.basisFun ℚ[X] (Fin m))
  have hker : ∀ i, A.mulVec (snf.bM (snf.f i)) = 0 := by
    intro i
    have h1 : (snf.bN i : Fin m → ℚ[X]) ∈ K := (snf.bN i).2
    have h2 := snf.snf i
    have ha : snf.a i ≠ 0 := by
      intro h0
      have : snf.bN i = 0 := by
        apply Subtype.ext
        simp [h2, h0]
      exact snf.bN.ne_zero i this
    rw [h2] at h1
    have h3 : snf.a i • A.mulVec (snf.bM (snf.f i)) = 0 := by
      simpa [K, Matrix.mulVec_smul] using h1
    exact (smul_eq_zero.mp h3).resolve_left ha
  have hrank : Module.finrank ℚ[X] K = r := by
    rw [Module.finrank_eq_card_basis snf.bN]
    simp
  -- lower bound
  have hlow : kr ≤ r := by
    obtain ⟨v, hv, hvi⟩ := pB1_kernel_vecs A g hgdet
    let v' : {j // j ∉ Set.range g} → K := fun j => ⟨v j, hv j⟩
    have hvi' : LinearIndependent ℚ[X] v' := LinearIndependent.of_comp K.subtype hvi
    have := hvi'.fintype_card_le_finrank
    rw [hrank] at this
    have hc : Fintype.card {j // j ∉ Set.range g} = kr := by
      have hr : Fintype.card {x // x ∈ Set.range g} = n := by
        have h := Set.card_range_of_injective hginj
        rw [Fintype.card_fin] at h
        convert h
      rw [Fintype.card_subtype_compl, hr]
      simp
      omega
    omega
  -- upper bound
  have hle : r ≤ m := by
    simpa using Fintype.card_le_of_embedding snf.f
  let J : Finset (Fin m) := Finset.univ.image snf.f
  have hJ : J.card = r := by
    rw [Finset.card_image_of_injective _ snf.f.injective]
    simp
  have hup : n ≤ m - r := by
    let w : {j // j ∉ J} → (Fin n → ℚ[X]) := fun j => A.mulVec (snf.bM j.1)
    have hcol : ∀ i : Fin n, (fun k => A k (g i)) ∈ Submodule.span ℚ[X] (Set.range w) := by
      intro i
      have hx : (fun k => A k (g i)) = A.mulVec (Pi.single (g i) 1) := by
        ext k
        simp [Matrix.mulVec, dotProduct, Pi.single_apply]
      rw [hx]
      have hrepr := (snf.bM).sum_repr (Pi.single (g i) (1 : ℚ[X]))
      rw [← hrepr, Matrix.mulVec_sum]
      refine Submodule.sum_mem _ fun j _ => ?_
      rw [Matrix.mulVec_smul]
      by_cases hj : j ∈ J
      · obtain ⟨i', _, rfl⟩ := Finset.mem_image.mp hj
        rw [hker i', smul_zero]
        exact Submodule.zero_mem _
      · exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨⟨j, hj⟩, rfl⟩)
    have hind := pB1_cols_indep A g hgdet
    have h1 : Module.finrank ℚ[X] (Submodule.span ℚ[X]
        (Set.range (fun i : Fin n => (fun k => A k (g i))))) = n := by
      rw [finrank_span_eq_card hind]
      simp
    have h2 := Submodule.finrank_mono (Submodule.span_le.mpr (Set.range_subset_iff.mpr hcol))
    have h3 : Module.finrank ℚ[X] (Submodule.span ℚ[X] (Set.range w)) ≤
        Fintype.card {j // j ∉ J} := finrank_range_le_card (R := ℚ[X]) w
    have hc : Fintype.card {j // j ∉ J} = m - r := by
      rw [Fintype.card_subtype_compl, Fintype.card_coe, hJ]
      simp
    omega
  refine ⟨(Pi.basisFun ℚ[X] (Fin m)).toMatrix snf.bM, J, ?_, hJ.trans (by omega), ?_⟩
  · rw [← Module.Basis.det_apply]
    exact (Pi.basisFun ℚ[X] (Fin m)).isUnit_det snf.bM
  · intro j hj
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hj
    simpa [Module.Basis.toMatrix_apply] using hker i




open Matrix

theorem pB2_compl (k l m : ℕ) (h : k + l = m) (f : Fin k → Fin m)
    (hf : Function.Injective f) :
    ∃ f' : Fin l → Fin m, Function.Bijective (Sum.elim f f') := by
  classical
  set S : Finset (Fin m) := (Finset.univ.image f)ᶜ with hS
  have hc : S.card = l := by
    rw [hS, Finset.card_compl, Finset.card_image_of_injective _ hf]
    simp; omega
  refine ⟨fun i => S.orderEmbOfFin hc i, ?_⟩
  rw [Fintype.bijective_iff_injective_and_card]
  refine ⟨?_, by simp [h]⟩
  have hmem : ∀ i, S.orderEmbOfFin hc i ∈ S := fun i => Finset.orderEmbOfFin_mem S hc i
  rintro (a | a) (b | b) hab
  · simp only [Sum.elim_inl] at hab; rw [hf hab]
  · simp only [Sum.elim_inl, Sum.elim_inr] at hab
    exfalso
    have : S.orderEmbOfFin hc b ∉ Finset.univ.image f := Finset.mem_compl.mp (hmem b)
    rw [← hab] at this
    exact this (Finset.mem_image_of_mem _ (Finset.mem_univ _))
  · simp only [Sum.elim_inl, Sum.elim_inr] at hab
    exfalso
    have : S.orderEmbOfFin hc a ∉ Finset.univ.image f := Finset.mem_compl.mp (hmem a)
    rw [hab] at this
    exact this (Finset.mem_image_of_mem _ (Finset.mem_univ _))
  · simp only [Sum.elim_inr] at hab
    rw [(S.orderEmbOfFin hc).injective hab]

theorem pB2_compl' (k l m : ℕ) (h : k + l = m) (f : Fin k → Fin m)
    (hf : Function.Injective f) :
    ∃ f' : Fin l → Fin m, Function.Bijective (Sum.elim f' f) := by
  obtain ⟨f', hf'⟩ := pB2_compl k l m h f hf
  refine ⟨f', ?_⟩
  have : Sum.elim f' f = Sum.elim f f' ∘ Sum.swap := by
    funext x; cases x <;> rfl
  rw [this]
  exact hf'.comp (Equiv.sumComm (Fin l) (Fin k)).bijective

theorem pB2_ident {n m kr : ℕ} (A : Matrix (Fin n) (Fin m) ℚ[X])
    (U : Matrix (Fin m) (Fin m) ℚ[X])
    (ρ γ : Fin n ⊕ Fin kr ≃ Fin m)
    (hker : ∀ b, A.mulVec (fun k => U k (γ (Sum.inr b))) = 0) :
    ∃ s : ℚ[X], IsUnit s ∧
      (A.submatrix id (fun i => ρ (Sum.inl i))).det * (s * U.det) =
        ((A * U).submatrix id (fun i => γ (Sum.inl i))).det *
          (U.submatrix (fun a => ρ (Sum.inr a)) (fun b => γ (Sum.inr b))).det := by
  classical
  set Wq : Matrix (Fin n ⊕ Fin kr) (Fin n ⊕ Fin kr) ℚ[X] :=
    Matrix.fromBlocks (A.submatrix id (fun i => ρ (Sum.inl i)))
      (A.submatrix id (fun a => ρ (Sum.inr a))) 0 1 with hWq
  set Uq : Matrix (Fin n ⊕ Fin kr) (Fin n ⊕ Fin kr) ℚ[X] := U.submatrix ρ γ with hUq
  have hdetW : Wq.det = (A.submatrix id (fun i => ρ (Sum.inl i))).det := by
    rw [hWq, Matrix.det_fromBlocks_zero₂₁]; simp
  have hprod : Wq * Uq = Matrix.fromBlocks ((A * U).submatrix id (fun i => γ (Sum.inl i))) 0
      (U.submatrix (fun a => ρ (Sum.inr a)) (fun i => γ (Sum.inl i)))
      (U.submatrix (fun a => ρ (Sum.inr a)) (fun b => γ (Sum.inr b))) := by
    have hrow : ∀ i y, ∑ x, A i (ρ x) * U (ρ x) (γ y) = (A * U) i (γ y) := by
      intro i y
      rw [Matrix.mul_apply]
      exact Equiv.sum_comp ρ (fun z => A i z * U z (γ y))
    refine Matrix.ext fun i k => ?_
    rcases i with i | a <;> rcases k with k | b
    · simp only [hWq, hUq, Matrix.mul_apply, Fintype.sum_sum_type, Matrix.fromBlocks_apply₁₁,
        Matrix.fromBlocks_apply₁₂, Matrix.submatrix_apply, id]
      have := hrow i (Sum.inl k)
      simp only [Fintype.sum_sum_type] at this
      exact this
    · have h0 := congrFun (hker b) i
      simp only [Matrix.mulVec, dotProduct] at h0
      simp only [hWq, hUq, Matrix.mul_apply, Fintype.sum_sum_type, Matrix.fromBlocks_apply₁₁,
        Matrix.fromBlocks_apply₁₂, Matrix.submatrix_apply, id, Matrix.zero_apply]
      have := hrow i (Sum.inr b)
      simp only [Fintype.sum_sum_type] at this
      rw [this, Matrix.mul_apply]
      simpa using h0
    · simp [hWq, hUq, Matrix.mul_apply, Fintype.sum_sum_type, Matrix.one_apply]
    · simp [hWq, hUq, Matrix.mul_apply, Fintype.sum_sum_type, Matrix.one_apply]
  have hdetUq : Uq.det = ((Equiv.Perm.sign (γ.trans ρ.symm) : ℤˣ) : ℤ) * U.det := by
    have : Uq = (U.submatrix ρ ρ).submatrix id (γ.trans ρ.symm) := by
      refine Matrix.ext fun x y => ?_; simp [hUq]
    rw [this, Matrix.det_permute', Matrix.det_submatrix_equiv_self]
  refine ⟨(((Equiv.Perm.sign (γ.trans ρ.symm) : ℤˣ) : ℤ) : ℚ[X]), ?_, ?_⟩
  · exact (Units.isUnit _).map (Int.castRingHom ℚ[X])
  · have h1 := congrArg Matrix.det hprod
    rw [Matrix.det_mul, hdetW, hdetUq, Matrix.det_fromBlocks_zero₁₂] at h1
    rw [← h1]

theorem pB2_coeff_prod {N : Type} [DecidableEq N] (s : Finset N) (f : N → ℚ[X]) (d : N → ℕ)
    (h : ∀ i ∈ s, (f i).natDegree ≤ d i) :
    (∏ i ∈ s, f i).natDegree ≤ ∑ i ∈ s, d i ∧
      (∏ i ∈ s, f i).coeff (∑ i ∈ s, d i) = ∏ i ∈ s, (f i).coeff (d i) := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    have ih' := ih (fun i hi => h i (Finset.mem_insert_of_mem hi))
    have ha' := h a (Finset.mem_insert_self a s)
    rw [Finset.prod_insert ha, Finset.sum_insert ha, Finset.prod_insert ha]
    refine ⟨?_, ?_⟩
    · exact Polynomial.natDegree_mul_le.trans (add_le_add ha' ih'.1)
    · exact (Polynomial.coeff_mul_add_eq_of_natDegree_le ha' ih'.1).trans (by rw [ih'.2])

theorem pB2_det_lead {N : Type} [Fintype N] [DecidableEq N] (B : Matrix N N ℚ[X])
    (mu : N → ℕ) (hmu : ∀ a b, (B a b).natDegree ≤ mu b) :
    B.det.natDegree ≤ ∑ b, mu b ∧
      B.det.coeff (∑ b, mu b) = (Matrix.of fun a b => (B a b).coeff (mu b)).det := by
  have key : ∀ σ : Equiv.Perm N, (∏ i, B (σ i) i).natDegree ≤ ∑ b, mu b ∧
      (∏ i, B (σ i) i).coeff (∑ b, mu b) = ∏ i, (B (σ i) i).coeff (mu i) :=
    fun σ => pB2_coeff_prod Finset.univ _ mu (fun i _ => hmu _ _)
  constructor
  · rw [Matrix.det_apply]
    apply Polynomial.natDegree_sum_le_of_forall_le
    intro σ _
    rw [Units.smul_def]
    exact (Polynomial.natDegree_smul_le _ _).trans (key σ).1
  · rw [Matrix.det_apply, Matrix.det_apply, Polynomial.finsetSum_coeff]
    refine Finset.sum_congr rfl fun σ _ => ?_
    rw [Units.smul_def, Units.smul_def, Polynomial.coeff_smul, (key σ).2]
    rfl

theorem pB2_sum_le_natDegree {N : Type} [Fintype N] [DecidableEq N] (B : Matrix N N ℚ[X])
    (mu : N → ℕ) (hmu : ∀ a b, (B a b).natDegree ≤ mu b)
    (hlead : (Matrix.of fun a b => (B a b).coeff (mu b)).det ≠ 0) :
    ∑ b, mu b ≤ B.det.natDegree := by
  have h := (pB2_det_lead B mu hmu).2
  rw [← h] at hlead
  exact Polynomial.le_natDegree_of_ne_zero hlead


theorem pB2_exists_rows {m N : ℕ} (ell : Fin N → (Fin m → ℚ)) (hli : LinearIndependent ℚ ell) :
    ∃ t : Fin N → Fin m, Function.Injective t ∧
      (Matrix.of fun a b => ell b (t a)).det ≠ 0 := by
  classical
  let L : Matrix (Fin m) (Fin N) ℚ := Matrix.of fun k a => ell a k
  have hcols : LinearIndependent ℚ L.col := hli
  have hrank : L.rank = N := by
    rw [Matrix.rank_eq_finrank_span_cols, finrank_span_eq_card hcols]; simp
  have hrow : Module.finrank ℚ (Submodule.span ℚ (Set.range L.row)) = N := by
    rw [← Matrix.rank_eq_finrank_span_row, hrank]
  have htop : Submodule.span ℚ (Set.range L.row) = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    rw [hrow]; simp
  obtain ⟨κ, a, ainj, hsp, hli'⟩ := exists_linearIndependent' ℚ (fun k => L.row k)
  have : Fintype κ := Fintype.ofInjective a ainj
  have hcard : Fintype.card κ = N := by
    have h1 := finrank_span_eq_card hli'
    have h2 : Submodule.span ℚ (Set.range ((fun k => L.row k) ∘ a)) = ⊤ := by
      rw [hsp]; exact htop
    rw [h2, finrank_top] at h1
    simpa using h1.symm
  let e : Fin N ≃ κ := (Fintype.equivFinOfCardEq hcard).symm
  refine ⟨fun i => a (e i), ainj.comp e.injective, ?_⟩
  have hM : LinearIndependent ℚ (Matrix.of fun i b => ell b (a (e i))).row := by
    have := hli'.comp e e.injective
    exact this
  have hu := Matrix.linearIndependent_rows_iff_isUnit.mp hM
  exact (isUnit_iff_ne_zero.mp ((Matrix.isUnit_iff_isUnit_det _).mp hu))


theorem pB2_det_update {m : ℕ} {κ : Type} [DecidableEq κ] (U : Matrix (Fin m) (Fin m) ℚ[X])
    (j0 : Fin m) (e : κ → Fin m) (f : κ → ℚ[X]) (t : Finset κ)
    (he : ∀ a ∈ t, e a ≠ j0) :
    (Matrix.updateCol U j0 (fun k => U k j0 + ∑ a ∈ t, f a * U k (e a))).det = U.det := by
  induction t using Finset.induction_on with
  | empty => simp
  | insert a t ha ih =>
    have ih' := ih (fun b hb => he b (Finset.mem_insert_of_mem hb))
    have hae : e a ≠ j0 := he a (Finset.mem_insert_self a t)
    set U1 := Matrix.updateCol U j0 (fun k => U k j0 + ∑ a ∈ t, f a * U k (e a)) with hU1
    have hEq : Matrix.updateCol U j0 (fun k => U k j0 + ∑ b ∈ insert a t, f b * U k (e b)) =
        Matrix.updateCol U1 j0 (fun k => U1 k j0 + f a * U1 k (e a)) := by
      refine Matrix.ext fun i j => ?_
      by_cases hj : j = j0
      · subst hj
        simp [hU1, Finset.sum_insert ha, Matrix.updateCol_ne hae]
        ring
      · simp [hU1, Matrix.updateCol_ne hj]
    rw [hEq]
    have := Matrix.det_updateCol_add_smul_self U1 (i := j0) (j := e a) (Ne.symm hae) (f a)
    simp only [smul_eq_mul] at this
    rw [this, ih']


/-- Degree of a column. -/
def pB2_mu {m : ℕ} (U : Matrix (Fin m) (Fin m) ℚ[X]) (j : Fin m) : ℕ :=
  vdeg (fun k => U k j)

/-- Leading coefficient vector of a column. -/
noncomputable def pB2_ell {m : ℕ} (U : Matrix (Fin m) (Fin m) ℚ[X]) (j : Fin m) : Fin m → ℚ :=
  fun k => (U k j).coeff (pB2_mu U j)

theorem pB2_natDegree_le_mu {m : ℕ} (U : Matrix (Fin m) (Fin m) ℚ[X]) (k j : Fin m) :
    (U k j).natDegree ≤ pB2_mu U j :=
  Finset.le_sup (f := fun k => (U k j).natDegree) (Finset.mem_univ k)

theorem pB2_col_ne {m : ℕ} (U : Matrix (Fin m) (Fin m) ℚ[X]) (hU : IsUnit U.det) (j : Fin m) :
    ∃ k, U k j ≠ 0 := by
  by_contra h
  push Not at h
  exact hU.ne_zero (Matrix.det_eq_zero_of_column_eq_zero j h)

theorem det_map_eval0 {q : ℕ} (M : Matrix (Fin q) (Fin q) ℚ[X]) (x : ℚ) :
    (M.map (Polynomial.eval x)).det = Polynomial.eval x M.det := by
  have := RingHom.map_det (Polynomial.evalRingHom x) M
  simpa [RingHom.mapMatrix_apply] using this.symm

theorem exists_row_nonzero_at_zero {m kr : ℕ} (U : Matrix (Fin m) (Fin m) ℚ[X]) (hU : IsUnit U.det)
    (jJ : Fin kr → Fin m) (hjJ : Function.Injective jJ) :
    ∃ t : Fin kr → Fin m, Function.Injective t ∧
      Polynomial.eval 0 (U.submatrix t jJ).det ≠ 0 := by
  classical
  set U0 : Matrix (Fin m) (Fin m) ℚ := U.map (Polynomial.eval 0) with hU0
  have hdet : U0.det ≠ 0 := by
    have : U0.det = Polynomial.eval 0 U.det := det_map_eval0 U 0
    rw [this]
    exact (hU.map (Polynomial.evalRingHom 0)).ne_zero
  have hcols := Matrix.linearIndependent_cols_of_det_ne_zero hdet
  have hli : LinearIndependent ℚ (fun a : Fin kr => (fun k => U0 k (jJ a))) := hcols.comp jJ hjJ
  obtain ⟨t, htinj, hdet'⟩ := pB2_exists_rows (fun a : Fin kr => (fun k => U0 k (jJ a))) hli
  refine ⟨t, htinj, ?_⟩
  have : (Matrix.of fun a b => (fun k => U0 k (jJ b)) (t a)) =
      (U.submatrix t jJ).map (Polynomial.eval 0) := by
    ext a b; simp [hU0]
  rw [this, det_map_eval0] at hdet'
  exact hdet'

theorem pB2_deg_bound (n m kr D a : ℕ) (hmk : n + kr = m) (A : Matrix (Fin n) (Fin m) ℚ[X])
    (hD : ∀ g : Fin n → Fin m, Function.Injective g →
      ((A.submatrix id g).det).natDegree ≤ D)
    (ha : ∀ g : Fin n → Fin m, Function.Injective g →
      (X : ℚ[X]) ^ a ∣ (A.submatrix id g).det)
    (hne : ∃ g : Fin n → Fin m, Function.Injective g ∧
      (A.submatrix id g).det ≠ 0)
    (U : Matrix (Fin m) (Fin m) ℚ[X]) (hU : IsUnit U.det)
    (jJ : Fin kr → Fin m) (hjJ : Function.Injective jJ)
    (hker : ∀ b, A.mulVec (fun k => U k (jJ b)) = 0)
    (tT : Fin kr → Fin m) (htT : Function.Injective tT) :
    (U.submatrix tT jJ).det.natDegree + a ≤ D := by
  classical
  have hcard : n + kr = m := hmk
  have hcard' : kr + n = m := by omega
  obtain ⟨jc, hjc⟩ := pB2_compl' kr n _ hcard' jJ hjJ
  let γ : Fin n ⊕ Fin kr ≃ Fin m := Equiv.ofBijective _ hjc
  have hγl : ∀ i, γ (Sum.inl i) = jc i := fun i => rfl
  have hγr : ∀ b, γ (Sum.inr b) = jJ b := fun b => rfl
  have hker' : ∀ b, A.mulVec (fun k => U k (γ (Sum.inr b))) = 0 := by
    intro b; rw [hγr]; exact hker b
  have hUne : U.det ≠ 0 := hU.ne_zero
  -- the determinant of `P` is nonzero
  have hP : ((A * U).submatrix id jc).det ≠ 0 := by
    obtain ⟨g0, hg0, hg0ne⟩ := hne
    obtain ⟨t0, ht0⟩ := pB2_compl n kr _ hcard g0 hg0
    let ρ0 : Fin n ⊕ Fin kr ≃ Fin m := Equiv.ofBijective _ ht0
    obtain ⟨s, hs, hid⟩ := pB2_ident A U ρ0 γ hker'
    have h1 : (A.submatrix id (fun i => ρ0 (Sum.inl i))).det * (s * U.det) ≠ 0 :=
      mul_ne_zero hg0ne (mul_ne_zero hs.ne_zero hUne)
    rw [hid] at h1
    exact left_ne_zero_of_mul h1
  -- `X^a` divides the determinant of `P`
  have hPa : (X : ℚ[X]) ^ a ∣ ((A * U).submatrix id jc).det := by
    obtain ⟨t1, ht1, hev⟩ := exists_row_nonzero_at_zero U hU jJ hjJ
    obtain ⟨g1, hg1⟩ := pB2_compl' kr n _ hcard' t1 ht1
    let ρ1 : Fin n ⊕ Fin kr ≃ Fin m := Equiv.ofBijective _ hg1
    obtain ⟨s1, hs1, hid1⟩ := pB2_ident A U ρ1 γ hker'
    have hg1inj : Function.Injective g1 := fun a b hab => by
      exact Sum.inl_injective (hg1.1 (show Sum.elim g1 t1 (Sum.inl a) = Sum.elim g1 t1 (Sum.inl b)
        from hab))
    have hd1 : (X : ℚ[X]) ^ a ∣ (A.submatrix id g1).det * (s1 * U.det) :=
      Dvd.dvd.mul_right (ha g1 hg1inj) _
    have hid1' : (A.submatrix id g1).det * (s1 * U.det) =
        ((A * U).submatrix id jc).det * (U.submatrix t1 jJ).det := hid1
    rw [hid1'] at hd1
    have hnd : ¬ (X : ℚ[X]) ∣ (U.submatrix t1 jJ).det := by
      rw [Polynomial.X_dvd_iff, Polynomial.coeff_zero_eq_eval_zero]
      exact hev
    have hcop : IsCoprime ((X : ℚ[X]) ^ a) (U.submatrix t1 jJ).det :=
      (Polynomial.irreducible_X.coprime_iff_not_dvd.mpr hnd).pow_left
    exact hcop.dvd_of_dvd_mul_right hd1
  have hPdeg : a ≤ (((A * U).submatrix id jc).det).natDegree := by
    have := Polynomial.natDegree_le_of_dvd hPa hP
    simpa using this
  by_cases hB : (U.submatrix tT jJ).det = 0
  · rw [hB]
    obtain ⟨g0, hg0, hg0ne⟩ := hne
    have h1 := Polynomial.natDegree_le_of_dvd (ha g0 hg0) hg0ne
    have h2 := hD g0 hg0
    simp only [Polynomial.natDegree_zero, natDegree_X_pow] at h1 ⊢
    omega
  obtain ⟨g, hg⟩ := pB2_compl' kr n _ hcard' tT htT
  let ρ : Fin n ⊕ Fin kr ≃ Fin m := Equiv.ofBijective _ hg
  obtain ⟨s, hs, hid⟩ := pB2_ident A U ρ γ hker'
  have hginj : Function.Injective g := fun a b hab => by
    exact Sum.inl_injective (hg.1 (show Sum.elim g tT (Sum.inl a) = Sum.elim g tT (Sum.inl b)
      from hab))
  have hl : ((A.submatrix id g).det * (s * U.det)).natDegree ≤ D := by
    have h0 : (s * U.det).natDegree = 0 := Polynomial.natDegree_eq_zero_of_isUnit (hs.mul hU)
    refine (Polynomial.natDegree_mul_le).trans ?_
    rw [h0, add_zero]
    exact hD g hginj
  have hid' : (A.submatrix id g).det * (s * U.det) =
      ((A * U).submatrix id jc).det * (U.submatrix tT jJ).det := hid
  rw [hid'] at hl
  rw [Polynomial.natDegree_mul hP hB] at hl
  omega


theorem pB2_reduce {n m kr : ℕ} (A : Matrix (Fin n) (Fin m) ℚ[X])
    (U : Matrix (Fin m) (Fin m) ℚ[X]) (hU : IsUnit U.det)
    (jJ : Fin kr → Fin m) (hjJ : Function.Injective jJ)
    (hker : ∀ b, A.mulVec (fun k => U k (jJ b)) = 0)
    (hdep : ¬ LinearIndependent ℚ (fun a => pB2_ell U (jJ a))) :
    ∃ U' : Matrix (Fin m) (Fin m) ℚ[X], IsUnit U'.det ∧
      (∀ b, A.mulVec (fun k => U' k (jJ b)) = 0) ∧
      ∑ b, pB2_mu U' (jJ b) < ∑ b, pB2_mu U (jJ b) := by
  classical
  obtain ⟨c, hc, a1, ha1⟩ := Fintype.not_linearIndependent_iff.mp hdep
  set s : Finset (Fin kr) := Finset.univ.filter (fun a => c a ≠ 0) with hs
  have hsne : s.Nonempty := ⟨a1, by simp [hs, ha1]⟩
  obtain ⟨a0, ha0s, ha0max⟩ := Finset.exists_max_image s (fun a => pB2_mu U (jJ a)) hsne
  have hca0 : c a0 ≠ 0 := by simpa [hs] using ha0s
  set t := s.erase a0 with ht
  set j0 := jJ a0 with hj0
  set mu0 := pB2_mu U j0 with hmu0
  let f : Fin kr → ℚ[X] := fun a =>
    Polynomial.C (c a / c a0) * Polynomial.X ^ (mu0 - pB2_mu U (jJ a))
  let v : Fin m → ℚ[X] := fun k => U k j0 + ∑ a ∈ t, f a * U k (jJ a)
  have hta : ∀ a ∈ t, a ≠ a0 := fun a ha => Finset.ne_of_mem_erase ha
  have htmu : ∀ a ∈ t, pB2_mu U (jJ a) ≤ mu0 := fun a ha =>
    ha0max a (Finset.mem_of_mem_erase ha)
  have hne0 : ∀ a ∈ t, jJ a ≠ j0 := fun a ha h => hta a ha (hjJ h)
  -- the new matrix
  let U' := Matrix.updateCol U j0 v
  have hU'det : U'.det = U.det := pB2_det_update U j0 jJ f t hne0
  have hU' : IsUnit U'.det := by rw [hU'det]; exact hU
  -- kernel property
  have hv : v = (fun k => U k j0) + ∑ a ∈ t, f a • (fun k => U k (jJ a)) := by
    funext k; simp [v, Finset.sum_apply]
  have hAv : A.mulVec v = 0 := by
    rw [hv, Matrix.mulVec_add, Matrix.mulVec_sum]
    simp only [Matrix.mulVec_smul]
    rw [hker a0]
    simp [hker]
  -- degree bound
  have hdeg : ∀ k, (v k).natDegree ≤ mu0 := by
    intro k
    refine Polynomial.natDegree_add_le_of_degree_le (pB2_natDegree_le_mu U k j0) ?_
    apply Polynomial.natDegree_sum_le_of_forall_le
    intro a ha
    have h1 : (f a).natDegree ≤ mu0 - pB2_mu U (jJ a) := Polynomial.natDegree_C_mul_X_pow_le _ _
    have h2 := pB2_natDegree_le_mu U k (jJ a)
    have h3 := htmu a ha
    refine Polynomial.natDegree_mul_le.trans ?_
    omega
  -- coefficient vanishes
  have hcoef : ∀ k, (v k).coeff mu0 = 0 := by
    intro k
    have hterm : ∀ a ∈ t, (f a * U k (jJ a)).coeff mu0 = (c a / c a0) * pB2_ell U (jJ a) k := by
      intro a ha
      have h3 := htmu a ha
      simp only [f, mul_assoc, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow_mul', pB2_ell]
      rw [ite_eq_left_iff.mpr (fun h => absurd (Nat.sub_le _ _) h)]
      congr 2
      omega
    have hsum := congrFun hc k
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at hsum
    have hsum2 : ∑ a ∈ s, c a * pB2_ell U (jJ a) k = 0 := by
      rw [hs, Finset.sum_filter_of_ne, hsum]
      intro a _ h hca
      exact h (by rw [hca, zero_mul])
    rw [← Finset.add_sum_erase s _ ha0s] at hsum2
    simp only [v, Polynomial.coeff_add, Polynomial.finsetSum_coeff]
    rw [Finset.sum_congr rfl hterm]
    have hS : ∑ x ∈ t, c x / c a0 * pB2_ell U (jJ x) k =
        (c a0)⁻¹ * ∑ x ∈ t, c x * pB2_ell U (jJ x) k := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun a _ => by rw [div_eq_inv_mul, mul_assoc]
    have hS2 : ∑ x ∈ t, c x * pB2_ell U (jJ x) k = -(c a0 * pB2_ell U (jJ a0) k) := by
      rw [ht]; linarith
    rw [hS, hS2]
    show pB2_ell U (jJ a0) k + _ = 0
    field_simp
    ring
  -- the new column is nonzero
  obtain ⟨k0, hk0⟩ := pB2_col_ne U' hU' j0
  have hk0' : v k0 ≠ 0 := by simpa [U'] using hk0
  have hlt : ∀ k, (v k).natDegree < mu0 ∨ v k = 0 := by
    intro k
    by_cases hk : v k = 0
    · exact Or.inr hk
    · refine Or.inl (lt_of_le_of_ne (hdeg k) fun h => hk ?_)
      have := hcoef k
      rwa [← h, Polynomial.coeff_natDegree, Polynomial.leadingCoeff_eq_zero] at this
  have hmu0pos : 0 < mu0 := by
    rcases hlt k0 with h | h
    · exact lt_of_le_of_lt (Nat.zero_le _) h
    · exact absurd h hk0'
  have hnewlt : vdeg (fun k => U' k j0) < mu0 := by
    rw [vdeg, Finset.sup_lt_iff (by simpa using hmu0pos)]
    intro k _
    simp only [U', Matrix.updateCol_self]
    rcases hlt k with h | h
    · exact h
    · rw [h]; simpa using hmu0pos
  refine ⟨U', hU', ?_, ?_⟩
  · intro b
    by_cases hb : b = a0
    · subst hb
      simpa [U', hj0] using hAv
    · have : jJ b ≠ j0 := fun h => hb (hjJ h)
      simpa [U', Matrix.updateCol_ne this] using hker b
  · apply Finset.sum_lt_sum
    · intro b _
      by_cases hb : b = a0
      · subst hb
        exact le_of_lt hnewlt
      · have : jJ b ≠ j0 := fun h => hb (hjJ h)
        simp [pB2_mu, U', Matrix.updateCol_ne this]
    · exact ⟨a0, Finset.mem_univ _, hnewlt⟩


theorem pB2_indep (n m kr D a : ℕ) (hmk : n + kr = m) (A : Matrix (Fin n) (Fin m) ℚ[X])
    (hD : ∀ g : Fin n → Fin m, Function.Injective g →
      ((A.submatrix id g).det).natDegree ≤ D)
    (ha : ∀ g : Fin n → Fin m, Function.Injective g →
      (X : ℚ[X]) ^ a ∣ (A.submatrix id g).det)
    (hne : ∃ g : Fin n → Fin m, Function.Injective g ∧
      (A.submatrix id g).det ≠ 0)
    (U : Matrix (Fin m) (Fin m) ℚ[X]) (hU : IsUnit U.det)
    (jJ : Fin kr → Fin m) (hjJ : Function.Injective jJ)
    (hker : ∀ b, A.mulVec (fun k => U k (jJ b)) = 0)
    (hli : LinearIndependent ℚ (fun a => pB2_ell U (jJ a))) :
    ∑ b, pB2_mu U (jJ b) + a ≤ D := by
  obtain ⟨t, htinj, hdet⟩ := pB2_exists_rows (fun a => pB2_ell U (jJ a)) hli
  have h1 := pB2_sum_le_natDegree (U.submatrix t jJ) (fun b => pB2_mu U (jJ b))
    (fun a b => pB2_natDegree_le_mu U _ _) hdet
  have h2 := pB2_deg_bound n m kr D a hmk A hD ha hne U hU jJ hjJ hker t htinj
  omega

theorem pB2_main (n m kr D a : ℕ) (hmk : n + kr = m) (A : Matrix (Fin n) (Fin m) ℚ[X])
    (hD : ∀ g : Fin n → Fin m, Function.Injective g →
      ((A.submatrix id g).det).natDegree ≤ D)
    (ha : ∀ g : Fin n → Fin m, Function.Injective g →
      (X : ℚ[X]) ^ a ∣ (A.submatrix id g).det)
    (hne : ∃ g : Fin n → Fin m, Function.Injective g ∧
      (A.submatrix id g).det ≠ 0)
    (jJ : Fin kr → Fin m) (hjJ : Function.Injective jJ) :
    ∀ (w : ℕ) (U : Matrix (Fin m) (Fin m) ℚ[X]), IsUnit U.det →
      (∀ b, A.mulVec (fun k => U k (jJ b)) = 0) → ∑ b, pB2_mu U (jJ b) = w →
      ∃ U' : Matrix (Fin m) (Fin m) ℚ[X], IsUnit U'.det ∧
        (∀ b, A.mulVec (fun k => U' k (jJ b)) = 0) ∧ ∑ b, pB2_mu U' (jJ b) + a ≤ D := by
  intro w
  induction w using Nat.strong_induction_on with
  | _ w ih =>
    intro U hU hker hw
    by_cases hli : LinearIndependent ℚ (fun a => pB2_ell U (jJ a))
    · exact ⟨U, hU, hker, pB2_indep n m kr D a hmk A hD ha hne U hU jJ hjJ hker hli⟩
    · obtain ⟨U', hU', hker', hlt⟩ := pB2_reduce A U hU jJ hjJ hker hli
      exact ih _ (hw ▸ hlt) U' hU' hker' rfl

theorem reduced_family (n m kr D a : ℕ) (hmk : n + kr = m) (A : Matrix (Fin n) (Fin m) ℚ[X])
    (hD : ∀ g : Fin n → Fin m, Function.Injective g →
      ((A.submatrix id g).det).natDegree ≤ D)
    (ha : ∀ g : Fin n → Fin m, Function.Injective g →
      (X : ℚ[X]) ^ a ∣ (A.submatrix id g).det)
    (hne : ∃ g : Fin n → Fin m, Function.Injective g ∧
      (A.submatrix id g).det ≠ 0)
    (U : Matrix (Fin m) (Fin m) ℚ[X]) (J : Finset (Fin m))
    (hU : IsUnit U.det) (hJ : J.card = kr)
    (hker : ∀ j ∈ J, A.mulVec (fun k => U k j) = 0) :
    ∃ b : Fin kr → (Fin m → ℚ[X]),
      (∀ j, A.mulVec (b j) = 0) ∧ LinearIndependent ℚ[X] b ∧ ∑ j, vdeg (b j) + a ≤ D := by
  classical
  let jJ : Fin kr → Fin m := fun a => J.orderEmbOfFin hJ a
  have hjJ : Function.Injective jJ := (J.orderEmbOfFin hJ).injective
  have hker' : ∀ b, A.mulVec (fun k => U k (jJ b)) = 0 := fun b =>
    hker _ (Finset.orderEmbOfFin_mem J hJ b)
  obtain ⟨U', hU', hkU', hle⟩ := pB2_main n m kr D a hmk A hD ha hne jJ hjJ _ U hU hker' rfl
  refine ⟨fun a k => U' k (jJ a), hkU', ?_, hle⟩
  have hcols := Matrix.linearIndependent_cols_of_det_ne_zero hU'.ne_zero
  exact hcols.comp jJ hjJ

end KernelColumns

theorem pCD_mem {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℚ[X]) (L : ℕ)
    (R : Fin m → ℚ[X]) :
    R ∈ kerSpace A L ↔ A.mulVec R = 0 ∧ ∀ k, (R k).degree ≤ (L : WithBot ℕ) := by
  simp [kerSpace, Submodule.mem_inf, Submodule.mem_iInf, Polynomial.mem_degreeLE]

theorem pCD_finLE (L : ℕ) : Module.Finite ℚ (Polynomial.degreeLE ℚ (L : WithBot ℕ)) := by
  rw [← Polynomial.degreeLT_succ_eq_degreeLE]
  exact Module.Finite.equiv (Polynomial.degreeLTEquiv ℚ (L+1)).symm

theorem kerSpace_finite {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℚ[X]) (L : ℕ) :
    Module.Finite ℚ (kerSpace A L) := by
  have := pCD_finLE L
  let f : kerSpace A L →ₗ[ℚ] (Fin m → Polynomial.degreeLE ℚ (L : WithBot ℕ)) :=
    LinearMap.pi fun k => LinearMap.codRestrict _
      ((LinearMap.proj (R := ℚ)  k).comp (kerSpace A L).subtype)
      (fun R => Polynomial.mem_degreeLE.mpr (((pCD_mem A L R.1).mp R.2).2 k))
  refine Module.Finite.of_injective f ?_
  intro R S h
  apply Subtype.ext
  funext k
  exact congrArg (fun g => (g k : ℚ[X])) h

theorem kerSpace_finrank_ge {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℚ[X])
    {r : ℕ} (b : Fin r → (Fin m → ℚ[X])) (hb : ∀ j, A.mulVec (b j) = 0)
    (hli : LinearIndependent ℚ[X] b) (L : ℕ) :
    (r : ℤ) * (L + 1) - ∑ j, (vdeg (b j) : ℤ) ≤ Module.finrank ℚ (kerSpace A L) := by
  have := kerSpace_finite A L
  let v : (Σ j : Fin r, Fin (L + 1 - vdeg (b j))) → (Fin m → ℚ[X]) :=
    fun p => (X ^ (p.2 : ℕ) : ℚ[X]) • b p.1
  have hv : ∀ p, v p ∈ kerSpace A L := by
    intro p
    rw [pCD_mem]
    refine ⟨?_, fun k => ?_⟩
    · simp only [v, Matrix.mulVec_smul, hb, smul_zero]
    · apply Polynomial.degree_le_of_natDegree_le
      have h1 : (b p.1 k).natDegree ≤ vdeg (b p.1) :=
        Finset.le_sup (f := fun k => (b p.1 k).natDegree) (Finset.mem_univ k)
      have h2 := p.2.isLt
      calc (((X ^ (p.2 : ℕ) : ℚ[X]) • b p.1) k).natDegree
          = ((X ^ (p.2 : ℕ) : ℚ[X]) * b p.1 k).natDegree := rfl
        _ ≤ (X ^ (p.2 : ℕ) : ℚ[X]).natDegree + (b p.1 k).natDegree := natDegree_mul_le
        _ ≤ (p.2 : ℕ) + vdeg (b p.1) := by
            gcongr
            exact (natDegree_X_pow_le _)
        _ ≤ L := by omega
  have hind : LinearIndependent ℚ (fun p => (⟨v p, hv p⟩ : kerSpace A L)) := by
    apply LinearIndependent.of_comp (kerSpace A L).subtype
    show LinearIndependent ℚ v
    rw [Fintype.linearIndependent_iff]
    intro g hg
    have key : ∀ j, (∑ a : Fin (L + 1 - vdeg (b j)),
        (C (g ⟨j, a⟩) * X ^ (a : ℕ) : ℚ[X])) = 0 := by
      have h2 := (Fintype.linearIndependent_iff.mp hli)
        (fun j => ∑ a : Fin (L + 1 - vdeg (b j)), (C (g ⟨j, a⟩) * X ^ (a : ℕ) : ℚ[X])) (by
          funext k
          have := congrFun hg k
          simp only [v, Finset.sum_apply, Pi.smul_apply, Pi.zero_apply] at this ⊢
          rw [← this, Fintype.sum_sigma]
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [Finset.sum_smul]
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [smul_eq_mul, smul_eq_mul, Polynomial.smul_eq_C_mul]
          ring)
      exact h2
    rintro ⟨j, a⟩
    have := congrArg (fun p => p.coeff (a : ℕ)) (key j)
    simp only [finsetSum_coeff, coeff_C_mul_X_pow, coeff_zero] at this
    simpa [Fin.val_inj] using this
  have hc := hind.fintype_card_le_finrank
  rw [Fintype.card_sigma] at hc
  simp only [Fintype.card_fin] at hc
  have : (r : ℤ) * (L + 1) - ∑ j, (vdeg (b j) : ℤ) ≤
      ((∑ j, (L + 1 - vdeg (b j)) : ℕ) : ℤ) := by
    push_cast
    have h3 : (r : ℤ) * (L + 1) = ∑ _j : Fin r, ((L : ℤ) + 1) := by simp
    rw [h3, ← Finset.sum_sub_distrib]
    refine Finset.sum_le_sum fun j _ => ?_
    have h4 : ((L + 1 - vdeg (b j) : ℕ) : ℤ) ≥ (L : ℤ) + 1 - vdeg (b j) := by omega
    exact h4
  exact this.trans (by exact_mod_cast hc)

theorem family_exists (n m kr D a : ℕ) (hmk : n + kr = m) (A : Matrix (Fin n) (Fin m) ℚ[X])
    (hD : ∀ g : Fin n → Fin m, Function.Injective g →
      ((A.submatrix id g).det).natDegree ≤ D)
    (ha : ∀ g : Fin n → Fin m, Function.Injective g →
      (X : ℚ[X]) ^ a ∣ (A.submatrix id g).det)
    (hne : ∃ g : Fin n → Fin m, Function.Injective g ∧ (A.submatrix id g).det ≠ 0) :
    ∃ b : Fin kr → (Fin m → ℚ[X]),
      (∀ j, A.mulVec (b j) = 0) ∧ LinearIndependent ℚ[X] b ∧ ∑ j, vdeg (b j) + a ≤ D := by
  obtain ⟨U, J, hU, hJ, hker⟩ := exists_unimodular_kernel_columns n m kr hmk A hne
  exact reduced_family n m kr D a hmk A hD ha hne U J hU hJ hker

theorem kernel_family (ε : ℕ → Bool) (J n d : ℕ) (hnd : n ≤ d + 1) :
    ∃ b : Fin (d + 1 - n) → (Fin (d + 1) → ℚ[X]),
      (∀ j, (Kmat ε J n d).mulVec (b j) = 0) ∧ LinearIndependent ℚ[X] b ∧
        ∑ j, vdeg (b j) + AA n ≤ d * triC n - AA n := by
  refine family_exists n (d + 1) (d + 1 - n) (d * triC n - AA n) (AA n) (by omega) _ ?_ ?_
    ⟨firstCols n d hnd, firstCols_inj n d hnd, det_firstCols_ne_zero ε J n d hnd⟩
  · intro g hg
    have := minor_natDegree ε J n d g hg
    omega
  · intro g hg
    exact minor_dvd ε J n d g hg

theorem dim_lower (ε : ℕ → Bool) (J n d : ℕ) (hnd : n ≤ d + 1) (L : ℕ) :
    ((d + 1 - n : ℕ) : ℤ) * (L + 1) - (d : ℤ) * triC n + 2 * AA n ≤
      (Module.finrank ℚ (kerSpace (Kmat ε J n d) L) : ℤ) := by
  obtain ⟨b, hb, hli, hsum⟩ := kernel_family ε J n d hnd
  have h := kerSpace_finrank_ge (Kmat ε J n d) b hb hli L
  have h2 : (∑ j, vdeg (b j) : ℕ) + AA n ≤ d * triC n - AA n := hsum
  have h3 : AA n ≤ d * triC n := by
    have := (exSum_bounds (firstCols n d hnd) (firstCols_inj n d hnd) 1).2
    omega
  have h4 : ∑ j, (vdeg (b j) : ℤ) + AA n ≤ (d : ℤ) * triC n - AA n := by
    have : (((∑ j, vdeg (b j) : ℕ) + AA n : ℕ) : ℤ) ≤ ((d * triC n - AA n : ℕ) : ℤ) := by
      exact_mod_cast h2
    push_cast [Nat.cast_sub h3] at this
    exact this
  linarith

theorem natDegree_le_vdeg {m : ℕ} (v : Fin m → ℚ[X]) (j : Fin m) :
    (v j).natDegree ≤ vdeg v :=
  Finset.le_sup (f := fun j => (v j).natDegree) (Finset.mem_univ j)

theorem pred_deg {m r : ℕ} (b : Fin r → Fin m → ℚ[X])
    (hlead : LinearIndependent ℚ (fun i => leadRow (b i)))
    (f : Fin r → ℚ[X]) (D : ℕ) (h : ∀ j, ((∑ i, f i • b i) j).natDegree ≤ D) :
    ∀ i, f i = 0 ∨ (f i).natDegree + vdeg (b i) ≤ D := by
  classical
  by_contra hcon
  push Not at hcon
  obtain ⟨i1, hi1, hi1D⟩ := hcon
  set S := Finset.univ.filter (fun i => f i ≠ 0) with hS
  have hi1S : i1 ∈ S := by simp [hS, hi1]
  obtain ⟨i0, hi0S, hmax⟩ := Finset.exists_max_image S
    (fun i => (f i).natDegree + vdeg (b i)) ⟨i1, hi1S⟩
  set M := (f i0).natDegree + vdeg (b i0) with hM
  have hMD : D < M := lt_of_lt_of_le hi1D (hmax i1 hi1S)
  have hi0 : f i0 ≠ 0 := by simpa [hS] using hi0S
  set c : Fin r → ℚ := fun i =>
    if f i ≠ 0 ∧ (f i).natDegree + vdeg (b i) = M then (f i).leadingCoeff else 0 with hc
  have key : ∀ j, ∑ i, c i * leadRow (b i) j = 0 := by
    intro j
    have h1 := h j
    have h2 : ((∑ i, f i • b i) j).coeff M = 0 :=
      coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt h1 hMD)
    rw [Finset.sum_apply, finsetSum_coeff] at h2
    rw [← h2]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [Pi.smul_apply, smul_eq_mul]
    by_cases hfi : f i = 0
    · simp [hc, hfi]
    · have hiS : i ∈ S := by simp [hS, hfi]
      have hle := hmax i hiS
      rcases lt_or_eq_of_le hle with hlt | heq
      · have hnd : (f i * b i j).natDegree < M := by
          refine lt_of_le_of_lt natDegree_mul_le (lt_of_le_of_lt ?_ hlt)
          exact add_le_add le_rfl (natDegree_le_vdeg _ _)
        rw [coeff_eq_zero_of_natDegree_lt hnd]
        have : ¬ (f i ≠ 0 ∧ (f i).natDegree + vdeg (b i) = M) := fun hh => absurd hh.2 hlt.ne
        simp [hc, this]
      · have hcond : f i ≠ 0 ∧ (f i).natDegree + vdeg (b i) = M := ⟨hfi, heq⟩
        have := coeff_mul_add_eq_of_natDegree_le (f := f i) (g := b i j) (df := (f i).natDegree)
          (dg := vdeg (b i)) le_rfl (natDegree_le_vdeg _ _)
        rw [heq] at this
        rw [this]
        have hcc : c i = (f i).leadingCoeff := by
          simp only [hc]; simp only [hcond, ne_eq, not_false_eq_true, and_self, ↓reduceIte]
        rw [hcc]
        rfl
  have hsum : ∑ i, c i • leadRow (b i) = 0 := by
    funext j
    simpa using key j
  have := Fintype.linearIndependent_iff.mp hlead c hsum i0
  have hcond : f i0 ≠ 0 ∧ (f i0).natDegree + vdeg (b i0) = M := ⟨hi0, rfl⟩
  rw [show c i0 = (f i0).leadingCoeff by simp [hc, hcond]] at this
  exact (leadingCoeff_ne_zero.mpr hi0) this

theorem mem_degreeLT_iff (f : ℚ[X]) (D δ : ℕ) :
    f ∈ Polynomial.degreeLT ℚ (D + 1 - δ) ↔ f = 0 ∨ f.natDegree + δ ≤ D := by
  by_cases hf : f = 0
  · simp [hf]
  · rw [Polynomial.mem_degreeLT, ← Polynomial.natDegree_lt_iff_degree_lt hf]
    simp only [hf, false_or]
    constructor
    · intro h
      omega
    · intro h
      omega

/-- The map `f ↦ ∑ f_i b_i` on coefficient tuples of bounded degree. -/
noncomputable def psiMap {m r : ℕ} (b : Fin r → Fin m → ℚ[X]) (D : ℕ) :
    ((i : Fin r) → Polynomial.degreeLT ℚ (D + 1 - vdeg (b i))) →ₗ[ℚ] (Fin m → ℚ[X]) where
  toFun f := ∑ i, (f i : ℚ[X]) • b i
  map_add' := by
    intro f g
    simp [add_smul, Finset.sum_add_distrib]
  map_smul' := by
    intro c f
    simp [Finset.smul_sum, smul_assoc]

theorem psiMap_mem {n m r : ℕ} (K : Matrix (Fin n) (Fin m) ℚ[X]) (b : Fin r → Fin m → ℚ[X])
    (hb : ∀ i, K.mulVec (b i) = 0) (D : ℕ)
    (f : (i : Fin r) → Polynomial.degreeLT ℚ (D + 1 - vdeg (b i))) :
    psiMap b D f ∈ kerSpace K D := by
  rw [pCD_mem]
  constructor
  · simp only [psiMap, LinearMap.coe_mk, AddHom.coe_mk]
    rw [Matrix.mulVec_sum]
    refine Finset.sum_eq_zero fun i _ => ?_
    rw [Matrix.mulVec_smul, hb i, smul_zero]
  · intro j
    apply Polynomial.degree_le_of_natDegree_le
    simp only [psiMap, LinearMap.coe_mk, AddHom.coe_mk, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    refine Polynomial.natDegree_sum_le_of_forall_le _ _ fun i _ => ?_
    have h := (mem_degreeLT_iff _ D _).mp (f i).2
    rcases h with h | h
    · rw [h]; simp
    · refine natDegree_mul_le.trans ?_
      have := natDegree_le_vdeg (b i) j
      omega

theorem dim_identity {n m r : ℕ} (K : Matrix (Fin n) (Fin m) ℚ[X]) (b : Fin r → Fin m → ℚ[X])
    (hb : IsReducedBasis K b) (D : ℕ) :
    Module.finrank ℚ (kerSpace K D) = ∑ i, (D + 1 - vdeg (b i)) := by
  obtain ⟨hker, hind, hspan, hlead⟩ := hb
  let Ψ : ((i : Fin r) → Polynomial.degreeLT ℚ (D + 1 - vdeg (b i))) →ₗ[ℚ] kerSpace K D :=
    LinearMap.codRestrict (kerSpace K D) (psiMap b D) (psiMap_mem K b hker D)
  have hbij : Function.Bijective Ψ := by
    constructor
    · rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
      intro f hf
      have h0 : psiMap b D f = 0 := congrArg Subtype.val hf
      simp only [psiMap, LinearMap.coe_mk, AddHom.coe_mk] at h0
      have := Fintype.linearIndependent_iff.mp hind (fun i => (f i : ℚ[X])) h0
      funext i
      exact Subtype.ext (this i)
    · intro v
      have hv := (pCD_mem K D v.1).mp v.2
      obtain ⟨f, hf⟩ := hspan v.1 hv.1
      have hdeg : ∀ j, ((∑ i, f i • b i) j).natDegree ≤ D := by
        intro j
        rw [← hf]
        exact Polynomial.natDegree_le_of_degree_le (hv.2 j)
      have hpd := pred_deg b hlead f D hdeg
      refine ⟨fun i => ⟨f i, (mem_degreeLT_iff _ D _).mpr (hpd i)⟩, ?_⟩
      apply Subtype.ext
      simp only [Ψ, LinearMap.codRestrict_apply, psiMap, LinearMap.coe_mk, AddHom.coe_mk]
      exact hf.symm
  rw [← (LinearEquiv.ofBijective Ψ hbij).finrank_eq]
  rw [Module.finrank_pi_fintype]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [(Polynomial.degreeLTEquiv ℚ (D + 1 - vdeg (b i))).finrank_eq]
  simp

theorem kernel_zero_of_compl {n m : ℕ} (K : Matrix (Fin n) (Fin m) ℚ[X]) (c0 : Fin n → Fin m)
    (hc0 : Function.Injective c0) (hdet : (K.submatrix id c0).det ≠ 0) (y : Fin m → ℚ[X])
    (hy : K.mulVec y = 0) (hT : ∀ t, t ∉ Set.range c0 → y t = 0) : y = 0 := by
  classical
  have hS : (K.submatrix id c0).mulVec (fun s => y (c0 s)) = 0 := by
    funext i
    have h1 := congrFun hy i
    simp only [Matrix.mulVec, dotProduct, Pi.zero_apply] at h1 ⊢
    rw [← h1]
    simp only [Matrix.submatrix_apply, id]
    have h2 : ∑ s, K i (c0 s) * y (c0 s) = ∑ j ∈ Finset.univ.image c0, K i j * y j := by
      rw [Finset.sum_image (fun a _ b _ hab => hc0 hab)]
    rw [h2]
    refine Finset.sum_subset (Finset.subset_univ _) fun j _ hj => ?_
    have : j ∉ Set.range c0 := fun ⟨s, hs⟩ => hj (Finset.mem_image.2 ⟨s, Finset.mem_univ _, hs⟩)
    rw [hT j this, mul_zero]
  have h3 := Matrix.eq_zero_of_mulVec_eq_zero hdet hS
  funext j
  by_cases hj : j ∈ Set.range c0
  · obtain ⟨s, rfl⟩ := hj
    exact congrFun h3 s
  · exact hT j hj

theorem rank_le {n m r : ℕ} (K : Matrix (Fin n) (Fin m) ℚ[X]) (c0 : Fin n → Fin m)
    (hc0 : Function.Injective c0) (hdet : (K.submatrix id c0).det ≠ 0)
    (b : Fin r → Fin m → ℚ[X]) (hker : ∀ i, K.mulVec (b i) = 0)
    (hind : LinearIndependent ℚ[X] b) : r ≤ m - n := by
  classical
  let T := {x : Fin m // x ∉ Set.range c0}
  let e : Fin r → (T → ℚ[X]) := fun i t => b i t.1
  have he : LinearIndependent ℚ[X] e := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    have hy : K.mulVec (∑ i, g i • b i) = 0 := by
      rw [Matrix.mulVec_sum]
      refine Finset.sum_eq_zero fun i _ => ?_
      rw [Matrix.mulVec_smul, hker i, smul_zero]
    have hT : ∀ t, t ∉ Set.range c0 → (∑ i, g i • b i) t = 0 := by
      intro t ht
      have := congrFun hg ⟨t, ht⟩
      simpa [e, Finset.sum_apply] using this
    have h0 := kernel_zero_of_compl K c0 hc0 hdet _ hy hT
    exact Fintype.linearIndependent_iff.mp hind g h0
  have h1 := he.fintype_card_le_finrank
  rw [Module.finrank_fintype_fun_eq_card] at h1
  have h2 : Fintype.card T = m - n := by
    simp only [T]
    have hr : Fintype.card {x // x ∈ Set.range c0} = n := by
      have h := Set.card_range_of_injective hc0
      rw [Fintype.card_fin] at h
      convert h
    rw [Fintype.card_subtype_compl, hr]
    simp
  simpa [h2] using h1

theorem part2 (ε : ℕ → Bool) (n : ℕ) (_hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J r : ℕ)
    (b : Fin r → Fin (d + 1) → ℚ[X]) (hb : IsReducedBasis (Kmat ε J n d) b) :
    (((∑ i, vdeg (b i) : ℕ) : ℤ) ≤ (d : ℤ) * triC n - 2 * AA n) ∧
    ∀ D : ℕ,
      ((Module.finrank ℚ (kerSpace (Kmat ε J n d) D) : ℕ) : ℤ) =
          ∑ i, max ((D : ℤ) - vdeg (b i) + 1) 0 ∧
      ((d + 1 - n : ℕ) : ℤ) * (D + 1) - (d : ℤ) * triC n + 2 * AA n ≤
          ((Module.finrank ℚ (kerSpace (Kmat ε J n d) D) : ℕ) : ℤ) := by
  have hnd : n ≤ d + 1 := by omega
  have hidn : ∀ D, ((Module.finrank ℚ (kerSpace (Kmat ε J n d) D) : ℕ) : ℤ) =
      ∑ i, max ((D : ℤ) - vdeg (b i) + 1) 0 := by
    intro D
    rw [dim_identity _ b hb D]
    push_cast
    refine Finset.sum_congr rfl fun i _ => ?_
    omega
  refine ⟨?_, fun D => ⟨hidn D, dim_lower ε J n d hnd D⟩⟩
  have hrk : r ≤ d + 1 - n :=
    rank_le (Kmat ε J n d) (firstCols n d hnd) (firstCols_inj n d hnd)
      (det_firstCols_ne_zero ε J n d hnd) b hb.1 hb.2.1
  set D := Finset.univ.sup (fun i => vdeg (b i)) with hD
  have hDi : ∀ i, vdeg (b i) ≤ D := fun i => Finset.le_sup (f := fun i => vdeg (b i)) (Finset.mem_univ i)
  have h1 := hidn D
  have h2 := dim_lower ε J n d hnd D
  have h3 : ∑ i, max ((D : ℤ) - vdeg (b i) + 1) 0 = ∑ i, (((D : ℤ) + 1) - vdeg (b i)) := by
    refine Finset.sum_congr rfl fun i _ => ?_
    have := hDi i
    omega
  have h4 : ∑ i, (((D : ℤ) + 1) - vdeg (b i)) = (r : ℤ) * (D + 1) - ∑ i, (vdeg (b i) : ℤ) := by
    rw [Finset.sum_sub_distrib]
    simp
  have h5 : (r : ℤ) * (D + 1) ≤ ((d + 1 - n : ℕ) : ℤ) * (D + 1) :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hrk) (by positivity)
  push_cast
  linarith

theorem q0_pos : 0 < q0 := by unfold q0; norm_num
theorem q0_lt_one : q0 < 1 := by unfold q0; norm_num
theorem qR_eq : qR = q0 := by unfold qR q0; norm_num
theorem z0_pos : 0 < z0 := by unfold z0; norm_num
theorem z0_lt_one : z0 < 1 := by unfold z0; norm_num

theorem hk_eq (ε : ℕ → Bool) (k : ℕ) : hk ε k = z0 ^ k * wk ε k := by
  unfold wk
  have : z0 ^ k ≠ 0 := (pow_pos z0_pos k).ne'
  field_simp

theorem pow_two_inv (d j : ℕ) (hj : j ≤ d) :
    (2 : ℚ) ^ (38 * d) * (z0 ^ j)⁻¹ = 2 ^ (38 * (d - j)) * 3 ^ (27 * j) := by
  obtain ⟨e, rfl⟩ := Nat.exists_eq_add_of_le hj
  have h1 : j + e - j = e := by omega
  rw [h1]
  unfold z0
  rw [div_pow, ← pow_mul, ← pow_mul, mul_add, pow_add]
  field_simp

theorem pow_q0 (D i : ℕ) (hi : i ≤ D) :
    (6561 : ℚ) ^ D * q0 ^ i = 1024 ^ i * 6561 ^ (D - i) := by
  obtain ⟨e, rfl⟩ := Nat.exists_eq_add_of_le hi
  have h1 : i + e - i = e := by omega
  rw [h1]
  unfold q0
  rw [div_pow, pow_add]
  field_simp

theorem eval_q0_expand (p : ℤ[X]) (D : ℕ) (hp : p.natDegree ≤ D) :
    (p.map (Int.castRingHom ℚ)).eval q0 = ∑ i ∈ range (D + 1), (p.coeff i : ℚ) * q0 ^ i := by
  rw [Polynomial.eval_eq_sum_range' (n := D + 1)]
  · simp
  · calc _ ≤ p.natDegree := natDegree_map_le
      _ < D + 1 := by omega

theorem geom_le (D : ℕ) : ∑ i ∈ range (D + 1), q0 ^ i ≤ 1 / (1 - q0) := by
  have h1 : 0 < 1 - q0 := by have := q0_lt_one; linarith
  rw [le_div_iff₀ h1, geom_sum_mul_neg]
  have : 0 ≤ q0 ^ (D + 1) := by have := q0_pos; positivity
  linarith

theorem triC_mono {a b : ℕ} (h : a ≤ b) : triC a ≤ triC b := by
  unfold triC
  exact Nat.div_le_div_right (Nat.mul_le_mul h (Nat.sub_le_sub_right h 1))

/-- The integer vector `lambda`. -/
def lamVal (d D : ℕ) (P : Fin (d + 1) → ℤ[X]) (j : Fin (d + 1)) : ℤ :=
  2 ^ (38 * (d - (j : ℕ))) * 3 ^ (27 * (j : ℕ)) *
    ∑ i ∈ range (D + 1), (P j).coeff i * 1024 ^ i * 6561 ^ (D - i)

theorem lamVal_cast (d D : ℕ) (P : Fin (d + 1) → ℤ[X]) (hdeg : ∀ j, (P j).natDegree ≤ D)
    (j : Fin (d + 1)) :
    (lamVal d D P j : ℚ) = 2 ^ (38 * d) * 6561 ^ D * (z0 ^ (j : ℕ))⁻¹ *
      ((P j).map (Int.castRingHom ℚ)).eval q0 := by
  have hj : (j : ℕ) ≤ d := Nat.lt_succ_iff.mp j.2
  rw [eval_q0_expand _ D (hdeg j)]
  have h1 := pow_two_inv d j hj
  unfold lamVal
  push_cast
  rw [Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hiD : i ≤ D := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
  have h2 := pow_q0 D i hiD
  calc (2 : ℚ) ^ (38 * (d - (j : ℕ))) * 3 ^ (27 * (j : ℕ)) * ((P j).coeff i * 1024 ^ i * 6561 ^ (D - i))
      = (2 ^ (38 * (d - (j : ℕ))) * 3 ^ (27 * (j : ℕ))) * (P j).coeff i * (1024 ^ i * 6561 ^ (D - i)) := by ring
    _ = (2 ^ (38 * d) * (z0 ^ (j : ℕ))⁻¹) * (P j).coeff i * (6561 ^ D * q0 ^ i) := by rw [h1, h2]
    _ = _ := by ring


theorem ev_abs_le (p : ℤ[X]) (D H : ℕ) (hp : p.natDegree ≤ D) (hH : ∀ i, |p.coeff i| ≤ (H : ℤ)) :
    |(p.map (Int.castRingHom ℚ)).eval q0| ≤ H / (1 - q0) := by
  rw [eval_q0_expand p D hp]
  calc |∑ i ∈ range (D + 1), (p.coeff i : ℚ) * q0 ^ i|
      ≤ ∑ i ∈ range (D + 1), |(p.coeff i : ℚ) * q0 ^ i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ range (D + 1), (H : ℚ) * q0 ^ i := by
        refine Finset.sum_le_sum fun i _ => ?_
        rw [abs_mul, abs_of_pos (pow_pos q0_pos i)]
        refine mul_le_mul_of_nonneg_right ?_ (pow_pos q0_pos i).le
        have := hH i
        have h2 : |(p.coeff i : ℚ)| ≤ (H : ℚ) := by exact_mod_cast this
        exact h2
    _ = H * ∑ i ∈ range (D + 1), q0 ^ i := by rw [Finset.mul_sum]
    _ ≤ H * (1 / (1 - q0)) := mul_le_mul_of_nonneg_left (geom_le D) (Nat.cast_nonneg _)
    _ = H / (1 - q0) := by ring

theorem part4 (ε : ℕ → Bool) (n : ℕ) (d : ℕ) (J D : ℕ)
    (P : Fin (d + 1) → ℤ[X]) (H : ℕ)
    (hdeg : ∀ j, (P j).natDegree ≤ D)
    (hK : Matrix.mulVec (Kmat ε J n d) (fun j => (P j).map (Int.castRingHom ℚ)) = 0)
    (hH : ∀ j i, |(P j).coeff i| ≤ (H : ℤ)) :
    ∃ l : Fin (d + 1) → ℤ,
      (∀ j, (l j : ℚ) = 2 ^ (38 * d) * 6561 ^ D * (z0 ^ (j : ℕ))⁻¹ *
        ((P j).map (Int.castRingHom ℚ)).eval q0) ∧
      l ∈ kerGamma ε J n d ∧
      ∀ j : Fin (d + 1), |(q0 ^ (triC j + J * (j : ℕ)))⁻¹ * (l j : ℚ)| ≤
        H * 6561 ^ D * 3 ^ (27 * d) * (q0 ^ (triC d + J * d))⁻¹ / (1 - q0) := by
  refine ⟨lamVal d D P, lamVal_cast d D P hdeg, ?_, ?_⟩
  · show ∀ t : Fin n, ∑ j, Amat ε J n d t j * ((lamVal d D P j : ℤ) : ℚ) = 0
    intro t
    have hKt := congrFun hK t
    have hev : ∑ j : Fin (d + 1), q0 ^ ((t : ℕ) * (j : ℕ)) * wk ε (J + (t : ℕ) + (j : ℕ)) *
        ((P j).map (Int.castRingHom ℚ)).eval q0 = 0 := by
      have := congrArg (Polynomial.eval q0) hKt
      simp only [Matrix.mulVec, dotProduct, Kmat, Pi.zero_apply, eval_zero, eval_finsetSum,
        eval_mul, eval_pow, eval_X, eval_C] at this
      exact this
    calc ∑ j, Amat ε J n d t j * ((lamVal d D P j : ℤ) : ℚ)
        = z0 ^ (J + (t : ℕ)) * (2 ^ (38 * d) * 6561 ^ D) *
            ∑ j : Fin (d + 1), q0 ^ ((t : ℕ) * (j : ℕ)) * wk ε (J + (t : ℕ) + (j : ℕ)) *
              ((P j).map (Int.castRingHom ℚ)).eval q0 := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [lamVal_cast d D P hdeg j]
          unfold Amat
          rw [qR_eq, hk_eq ε (J + (t : ℕ) + (j : ℕ)), pow_add z0 (J + (t : ℕ)) (j : ℕ)]
          have : z0 ^ (j : ℕ) ≠ 0 := (pow_pos z0_pos _).ne'
          field_simp
      _ = 0 := by rw [hev, mul_zero]
  · intro j
    have hj : (j : ℕ) ≤ d := Nat.lt_succ_iff.mp j.2
    rw [lamVal_cast d D P hdeg j]
    have hE := ev_abs_le (P j) D H (hdeg j) (fun i => hH j i)
    have hz : (2 : ℚ) ^ (38 * d) * (z0 ^ (j : ℕ))⁻¹ ≤ 3 ^ (27 * d) := by
      have h1 : (z0 ^ d)⁻¹ ≥ (z0 ^ (j : ℕ))⁻¹ :=
        inv_anti₀ (pow_pos z0_pos _) (pow_le_pow_of_le_one z0_pos.le z0_lt_one.le hj)
      have h2 := pow_two_inv d d le_rfl
      rw [Nat.sub_self] at h2
      calc (2 : ℚ) ^ (38 * d) * (z0 ^ (j : ℕ))⁻¹ ≤ 2 ^ (38 * d) * (z0 ^ d)⁻¹ :=
            mul_le_mul_of_nonneg_left h1 (by positivity)
        _ = 3 ^ (27 * d) := by rw [h2]; simp
    have hq : (q0 ^ (triC j + J * (j : ℕ)))⁻¹ ≤ (q0 ^ (triC d + J * d))⁻¹ := by
      have hle : triC j + J * (j : ℕ) ≤ triC d + J * d :=
        Nat.add_le_add (triC_mono hj) (Nat.mul_le_mul_left _ hj)
      exact inv_anti₀ (pow_pos q0_pos _) (pow_le_pow_of_le_one q0_pos.le q0_lt_one.le hle)
    have hqpos : 0 < (q0 ^ (triC j + J * (j : ℕ)))⁻¹ := by
      have := q0_pos; positivity
    have hzpos : 0 < (z0 ^ (j : ℕ))⁻¹ := by
      have := z0_pos; positivity
    have h1q : 0 < 1 - q0 := by have := q0_lt_one; linarith
    calc |(q0 ^ (triC j + J * (j : ℕ)))⁻¹ *
          (2 ^ (38 * d) * 6561 ^ D * (z0 ^ (j : ℕ))⁻¹ *
            ((P j).map (Int.castRingHom ℚ)).eval q0)|
        = (q0 ^ (triC j + J * (j : ℕ)))⁻¹ * (6561 ^ D * (2 ^ (38 * d) * (z0 ^ (j : ℕ))⁻¹)) *
            |((P j).map (Int.castRingHom ℚ)).eval q0| := by
          rw [abs_mul, abs_mul, abs_mul, abs_mul, abs_of_pos hqpos]
          rw [abs_of_pos (by positivity : (0 : ℚ) < 2 ^ (38 * d)),
            abs_of_pos (by positivity : (0 : ℚ) < 6561 ^ D), abs_of_pos hzpos]
          ring
      _ ≤ (q0 ^ (triC d + J * d))⁻¹ * (6561 ^ D * 3 ^ (27 * d)) * (H / (1 - q0)) := by
          have hc : (0 : ℚ) ≤ 6561 ^ D := by positivity
          have hB : (0 : ℚ) ≤ 2 ^ (38 * d) * (z0 ^ (j : ℕ))⁻¹ := by positivity
          have hq' : (0 : ℚ) ≤ (q0 ^ (triC d + J * d))⁻¹ := by have := q0_pos; positivity
          have s1 := mul_le_mul hq (mul_le_mul_of_nonneg_left hz hc) (mul_nonneg hc hB) hq'
          exact mul_le_mul s1 hE (abs_nonneg _) (mul_nonneg hq' (by positivity))
      _ = H * 6561 ^ D * 3 ^ (27 * d) * (q0 ^ (triC d + J * d))⁻¹ / (1 - q0) := by
          ring

/-- Abstract Siegel lemma: a pigeonhole on the integer box against a maximal
independent set of rows. -/
theorem siegel_abstract {ρ P : Type} [Fintype P] (M : ρ → P → ℕ) (Sbd R0 H : ℕ)
    (hrow : ∀ c, ∑ p, M c p ≤ Sbd) (V : Submodule ℚ (P → ℚ))
    (hV : ∀ x ∈ V, ∀ c, ∑ p, (M c p : ℚ) * x p = 0)
    (hdim : Fintype.card P ≤ Module.finrank ℚ V + R0)
    (hnum : (Sbd * H + 1) ^ R0 < (H + 1) ^ Fintype.card P) :
    ∃ z : P → ℤ, z ≠ 0 ∧ (∀ p, |z p| ≤ (H : ℤ)) ∧ ∀ c, ∑ p, (M c p : ℤ) * z p = 0 := by
  classical
  let Φ : ρ → Module.Dual ℚ (P → ℚ) := fun c =>
    ∑ p, (M c p : ℚ) • (LinearMap.proj p : (P → ℚ) →ₗ[ℚ] ℚ)
  have hΦ : ∀ c x, Φ c x = ∑ p, (M c p : ℚ) * x p := by
    intro c x
    simp [Φ, LinearMap.sum_apply]
  obtain ⟨b, hbsub, hspan, hli⟩ := exists_linearIndependent ℚ (Set.range Φ)
  have : Finite b := hli.finite
  let _ : Fintype b := Fintype.ofFinite b
  have hcard : Fintype.card b = Module.finrank ℚ (Submodule.span ℚ (Set.range Φ)) := by
    have h := finrank_span_eq_card hli
    rw [Subtype.range_coe, hspan] at h
    exact h.symm
  have hdimW := Subspace.finrank_add_finrank_dualCoannihilator_eq (Submodule.span ℚ (Set.range Φ))
  have hN : Module.finrank ℚ (P → ℚ) = Fintype.card P := by simp
  have hVle : V ≤ (Submodule.span ℚ (Set.range Φ)).dualCoannihilator := by
    intro x hx
    rw [Submodule.mem_dualCoannihilator]
    intro φ hφ
    induction hφ using Submodule.span_induction with
    | mem φ hφ =>
      obtain ⟨c, rfl⟩ := hφ
      rw [hΦ]
      exact hV x hx c
    | zero => simp
    | add x y _ _ hx hy => simp [hx, hy]
    | smul a x _ hx => simp [hx]
  have hκ := Submodule.finrank_mono hVle
  have hs : Fintype.card b ≤ R0 := by
    rw [hcard]
    omega
  -- the chosen functionals
  have hb : ∀ f : b, ∃ c, Φ c = f.1 := fun f => hbsub f.2
  choose cf hcf using hb
  let natval : b → (P → Fin (H + 1)) → ℕ := fun f x => ∑ p, M (cf f) p * (x p : ℕ)
  have hbound : ∀ f x, natval f x ≤ Sbd * H := by
    intro f x
    calc natval f x ≤ ∑ p, M (cf f) p * H := by
          refine Finset.sum_le_sum fun p _ => ?_
          exact Nat.mul_le_mul_left _ (Nat.lt_succ_iff.mp (x p).2)
      _ = (∑ p, M (cf f) p) * H := by rw [Finset.sum_mul]
      _ ≤ Sbd * H := Nat.mul_le_mul_right _ (hrow _)
  let g : (P → Fin (H + 1)) → (b → Fin (Sbd * H + 1)) :=
    fun x f => ⟨natval f x, Nat.lt_succ_of_le (hbound f x)⟩
  have hlt : Fintype.card (b → Fin (Sbd * H + 1)) < Fintype.card (P → Fin (H + 1)) := by
    simp only [Fintype.card_fun, Fintype.card_fin]
    calc (Sbd * H + 1) ^ Fintype.card b ≤ (Sbd * H + 1) ^ R0 :=
          Nat.pow_le_pow_right (Nat.succ_pos _) hs
      _ < (H + 1) ^ Fintype.card P := hnum
  obtain ⟨x, y, hxy, hg⟩ := Fintype.exists_ne_map_eq_of_card_lt g hlt
  have hnat : ∀ f, natval f x = natval f y := fun f => by
    have := congrFun hg f
    exact congrArg Fin.val this
  let z : P → ℤ := fun p => (x p : ℤ) - (y p : ℤ)
  have hz : ∀ c, ∑ p, (M c p : ℤ) * z p = 0 := by
    intro c
    have hmem : (fun p => (z p : ℚ)) ∈
        (Submodule.span ℚ (Set.range Φ)).dualCoannihilator := by
      rw [Submodule.mem_dualCoannihilator]
      intro φ hφ
      rw [← hspan] at hφ
      induction hφ using Submodule.span_induction with
      | mem φ hφ =>
        have h1 := hcf ⟨φ, hφ⟩
        have h2 := hnat ⟨φ, hφ⟩
        simp only at h1
        rw [← h1, hΦ]
        simp only [natval] at h2
        have h3 : ((∑ p, M (cf ⟨φ, hφ⟩) p * (x p : ℕ) : ℕ) : ℚ) =
            ((∑ p, M (cf ⟨φ, hφ⟩) p * (y p : ℕ) : ℕ) : ℚ) := by rw [h2]
        push_cast at h3
        have h4 : ∀ p, (M (cf ⟨φ, hφ⟩) p : ℚ) * (z p : ℚ) =
            (M (cf ⟨φ, hφ⟩) p : ℚ) * ((x p : ℕ) : ℚ) - (M (cf ⟨φ, hφ⟩) p : ℚ) * ((y p : ℕ) : ℚ) := by
          intro p
          simp only [z]
          push_cast
          ring
        rw [Finset.sum_congr rfl fun p _ => h4 p, Finset.sum_sub_distrib, h3, sub_self]
      | zero => simp
      | add u v _ _ hu hv => simp [hu, hv]
      | smul a u _ hu => simp [hu]
    have hρ : Φ c ∈ Submodule.span ℚ (Set.range Φ) := Submodule.subset_span ⟨c, rfl⟩
    have := (Submodule.mem_dualCoannihilator _).mp hmem _ hρ
    rw [hΦ] at this
    exact_mod_cast this
  refine ⟨z, ?_, ?_, hz⟩
  · intro h0
    apply hxy
    funext p
    have h1 := congrFun h0 p
    have h2 : (x p : ℤ) = (y p : ℤ) := by simpa [z, sub_eq_zero] using h1
    exact Fin.ext (by exact_mod_cast h2)
  · intro p
    have h1 := (x p).2
    have h2 := (y p).2
    simp only [z]
    rw [abs_le]
    omega

theorem coeff_X_pow_mul_sum {S : Type} [Semiring S] (p : S[X]) (L e t : ℕ)
    (hp : p.natDegree ≤ L) :
    (X ^ e * p).coeff t = ∑ j : Fin (L + 1), if e + (j : ℕ) = t then p.coeff j else 0 := by
  rw [Fin.sum_univ_eq_sum_range (fun j => if e + j = t then p.coeff j else 0) (L + 1)]
  conv_lhs => rw [p.as_sum_range' (L + 1) (by omega)]
  simp only [Finset.mul_sum, finsetSum_coeff, X_pow_mul_monomial, coeff_monomial]
  refine Finset.sum_congr rfl fun j _ => ?_
  by_cases h : e + j = t
  · simp [h, add_comm]
  · simp [h, add_comm]

/-- The coefficient rows: row `(t, i)` has entry `Wint t j` at the unknown `(j, e)` with
`t j + e = i`. -/
def Mrow (d D : ℕ) {n : ℕ} (Wint : Fin n → Fin (d + 1) → ℕ) :
    (Fin n × ℕ) → (Fin (d + 1) × Fin (D + 1)) → ℕ :=
  fun c p => if (c.1 : ℕ) * (p.1 : ℕ) + (p.2 : ℕ) = c.2 then Wint c.1 p.1 else 0

/-- The coefficient map. -/
noncomputable def coefMap (d D : ℕ) :
    (Fin (d + 1) → ℚ[X]) →ₗ[ℚ] (Fin (d + 1) × Fin (D + 1) → ℚ) :=
  LinearMap.pi fun p => (Polynomial.lcoeff ℚ (p.2 : ℕ)).comp (LinearMap.proj p.1)

theorem Mrow_coef (ε : ℕ → Bool) (J n d D : ℕ) (Wint : Fin n → Fin (d + 1) → ℕ) (ct : Fin n → ℚ)
    (hW : ∀ t j, (Wint t j : ℚ) = ct t * wk ε (J + (t : ℕ) + (j : ℕ)))
    (R : Fin (d + 1) → ℚ[X]) (hR : ∀ j, (R j).natDegree ≤ D) (c : Fin n × ℕ) :
    ∑ p, (Mrow d D Wint c p : ℚ) * coefMap d D R p =
      ct c.1 * ((Kmat ε J n d).mulVec R c.1).coeff c.2 := by
  simp only [Matrix.mulVec, dotProduct, Kmat, finsetSum_coeff]
  rw [Fintype.sum_prod_type, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  have h1 : (X ^ ((c.1 : ℕ) * (j : ℕ)) * C (wk ε (J + (c.1 : ℕ) + (j : ℕ))) * R j).coeff c.2 =
      wk ε (J + (c.1 : ℕ) + (j : ℕ)) * (X ^ ((c.1 : ℕ) * (j : ℕ)) * R j).coeff c.2 := by
    rw [mul_comm (X ^ _) (C _), mul_assoc, coeff_C_mul]
  rw [h1, coeff_X_pow_mul_sum (R j) D _ _ (hR j), Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun e _ => ?_
  simp only [Mrow, coefMap, LinearMap.pi_apply, LinearMap.comp_apply, LinearMap.proj_apply,
    Polynomial.lcoeff_apply]
  by_cases h : (c.1 : ℕ) * (j : ℕ) + (e : ℕ) = c.2
  · simp only [h, ↓reduceIte]
    rw [hW]
    ring
  · simp [h]

theorem Mrow_sum_le (d D : ℕ) {n : ℕ} (Wint : Fin n → Fin (d + 1) → ℕ) (Bw : ℕ)
    (hWB : ∀ t j, Wint t j ≤ Bw) (c : Fin n × ℕ) :
    ∑ p, Mrow d D Wint c p ≤ (d + 1) * Bw := by
  rw [Fintype.sum_prod_type]
  calc ∑ j, ∑ e, Mrow d D Wint c (j, e) ≤ ∑ _j : Fin (d + 1), Bw := by
        refine Finset.sum_le_sum fun j _ => ?_
        have hle : ∑ e : Fin (D + 1), Mrow d D Wint c (j, e) ≤ Wint c.1 j := by
          simp only [Mrow]
          rw [← Finset.sum_filter]
          have : (Finset.univ.filter fun e : Fin (D + 1) =>
              (c.1 : ℕ) * (j : ℕ) + (e : ℕ) = c.2).card ≤ 1 := by
            rw [Finset.card_le_one]
            intro a ha b hb
            simp only [Finset.mem_filter, Finset.mem_univ, true_and] at ha hb
            exact Fin.ext (by omega)
          calc _ = (Finset.univ.filter fun e : Fin (D + 1) =>
                (c.1 : ℕ) * (j : ℕ) + (e : ℕ) = c.2).card * Wint c.1 j := by
                rw [Finset.sum_const, smul_eq_mul]
            _ ≤ 1 * Wint c.1 j := Nat.mul_le_mul_right _ this
            _ = Wint c.1 j := one_mul _
        exact hle.trans (hWB _ _)
    _ = (d + 1) * Bw := by simp

theorem coefMap_injective (d D : ℕ) (R : Fin (d + 1) → ℚ[X]) (hR : ∀ j, (R j).natDegree ≤ D)
    (h0 : coefMap d D R = 0) : R = 0 := by
  funext k
  refine Polynomial.ext fun j => ?_
  by_cases hj : j ≤ D
  · have := congrFun h0 (k, ⟨j, Nat.lt_succ_of_le hj⟩)
    simpa [coefMap] using this
  · simp [coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt (hR k) (not_le.mp hj))]

theorem kerSpace_natDegree {n m : ℕ} (K : Matrix (Fin n) (Fin m) ℚ[X]) (D : ℕ)
    (R : Fin m → ℚ[X]) (hR : R ∈ kerSpace K D) :
    (∀ k, (R k).natDegree ≤ D) ∧ K.mulVec R = 0 := by
  have := (pCD_mem K D R).mp hR
  exact ⟨fun k => natDegree_le_of_degree_le (this.2 k), this.1⟩

theorem finrank_le_image (d D : ℕ) {n : ℕ} (K : Matrix (Fin n) (Fin (d + 1)) ℚ[X]) :
    Module.finrank ℚ (kerSpace K D) ≤
      Module.finrank ℚ ((kerSpace K D).map (coefMap d D)) := by
  let f : kerSpace K D →ₗ[ℚ] ((kerSpace K D).map (coefMap d D)) :=
    ((coefMap d D).domRestrict (kerSpace K D)).codRestrict _
      (fun R => ⟨R.1, R.2, rfl⟩)
  refine LinearMap.finrank_le_finrank_of_injective (f := f) ?_
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro R hR
  obtain ⟨hdeg, -⟩ := kerSpace_natDegree K D R.1 R.2
  have h0 : coefMap d D R.1 = 0 := congrArg Subtype.val hR
  apply Subtype.ext
  exact coefMap_injective d D R.1 hdeg h0

theorem coeff_sum_monomial {L : ℕ} (w : Fin (L + 1) → ℤ) (j : ℕ) :
    (∑ j' : Fin (L + 1), monomial (j' : ℕ) (w j')).coeff j =
      if h : j < L + 1 then w ⟨j, h⟩ else 0 := by
  simp only [finsetSum_coeff, coeff_monomial]
  split_ifs with h
  · rw [Finset.sum_eq_single ⟨j, h⟩]
    · simp
    · intro b _ hb
      have : (b : ℕ) ≠ j := fun h' => hb (Fin.ext h')
      simp [this]
    · simp
  · refine Finset.sum_eq_zero fun b _ => ?_
    have : (b : ℕ) ≠ j := fun h' => h (h' ▸ b.2)
    simp [this]

theorem natDegree_sum_monomial {L : ℕ} (w : Fin (L + 1) → ℤ) :
    (∑ j' : Fin (L + 1), monomial (j' : ℕ) (w j')).natDegree ≤ L := by
  refine natDegree_sum_le_of_forall_le _ _ fun j _ => ?_
  exact (natDegree_monomial_le _).trans (Nat.lt_succ_iff.mp j.2)

theorem exists_integral_kernel (ε : ℕ → Bool) (J n d D : ℕ)
    (Wint : Fin n → Fin (d + 1) → ℕ) (ct : Fin n → ℚ) (hct : ∀ t, ct t ≠ 0)
    (hW : ∀ t j, (Wint t j : ℚ) = ct t * wk ε (J + (t : ℕ) + (j : ℕ)))
    (Bw H R0 : ℕ) (hWB : ∀ t j, Wint t j ≤ Bw)
    (hdim : (d + 1) * (D + 1) ≤ Module.finrank ℚ (kerSpace (Kmat ε J n d) D) + R0)
    (hnum : ((d + 1) * Bw * H + 1) ^ R0 < (H + 1) ^ ((d + 1) * (D + 1))) :
    ∃ R : Fin (d + 1) → ℤ[X], R ≠ 0 ∧
      Matrix.mulVec (Kmat ε J n d) (fun j => (R j).map (Int.castRingHom ℚ)) = 0 ∧
      (∀ j, (R j).natDegree ≤ D) ∧ ∀ j i, |(R j).coeff i| ≤ (H : ℤ) := by
  classical
  have hcardP : Fintype.card (Fin (d + 1) × Fin (D + 1)) = (d + 1) * (D + 1) := by simp
  obtain ⟨z, hz0, hzB, hzM⟩ := siegel_abstract (Mrow d D Wint) ((d + 1) * Bw) R0 H
    (Mrow_sum_le d D Wint Bw hWB) ((kerSpace (Kmat ε J n d) D).map (coefMap d D))
    (by
      intro x hx c
      obtain ⟨R, hR, rfl⟩ := hx
      obtain ⟨hdeg, hK⟩ := kerSpace_natDegree _ D R hR
      rw [Mrow_coef ε J n d D Wint ct hW R hdeg c, hK]
      simp)
    (by
      rw [hcardP]
      exact hdim.trans (Nat.add_le_add_right (finrank_le_image d D _) _))
    (by rw [hcardP]; exact hnum)
  let R : Fin (d + 1) → ℤ[X] := fun k => ∑ j : Fin (D + 1), monomial (j : ℕ) (z (k, j))
  have hRdeg : ∀ k, (R k).natDegree ≤ D := fun k => natDegree_sum_monomial _
  refine ⟨R, ?_, ?_, hRdeg, ?_⟩
  · intro h0
    apply hz0
    funext p
    have h1 := congrArg (fun R => (R p.1).coeff p.2) h0
    simp only [Pi.zero_apply, coeff_zero, R, coeff_sum_monomial, p.2.2, dite_true, Fin.eta,
      Prod.mk.eta] at h1
    simpa using h1
  · have hcoef : ∀ k j, (R k).coeff j = if h : j < D + 1 then z (k, ⟨j, h⟩) else 0 :=
      fun k j => coeff_sum_monomial _ j
    set Rq : Fin (d + 1) → ℚ[X] := fun j => (R j).map (Int.castRingHom ℚ) with hRq
    have hRqdeg : ∀ j, (Rq j).natDegree ≤ D := fun j => natDegree_map_le.trans (hRdeg j)
    have hcm : coefMap d D Rq = fun p => (z p : ℚ) := by
      funext p
      simp only [coefMap, LinearMap.pi_apply, LinearMap.comp_apply, LinearMap.proj_apply,
        Polynomial.lcoeff_apply, hRq, coeff_map, hcoef, p.2.2, dite_true, Fin.eta, Prod.mk.eta]
      simp
    funext t
    refine Polynomial.ext fun i => ?_
    have h1 := Mrow_coef ε J n d D Wint ct hW Rq hRqdeg (t, i)
    rw [hcm] at h1
    have h2 : ∑ p, (Mrow d D Wint (t, i) p : ℚ) * (z p : ℚ) = 0 := by
      have := hzM (t, i)
      exact_mod_cast this
    rw [h2] at h1
    have h3 := (mul_eq_zero.mp h1.symm).resolve_left (hct t)
    simpa using h3
  · intro k j
    rw [show (R k).coeff j = _ from coeff_sum_monomial _ j]
    split_ifs
    · exact hzB _
    · simp

/-- The primitive integer polynomial `6561 X - 1024` with root `q0`. -/
noncomputable def ellP : ℤ[X] := C 6561 * X + C (-1024)

theorem ellP_ne : ellP ≠ 0 := by
  intro h
  have := congrArg (fun p => p.coeff 1) h
  simp [ellP, coeff_X] at this

theorem ellP_primitive : ellP.IsPrimitive := by
  intro r hr
  rw [C_dvd_iff_dvd_coeff] at hr
  have h1 := hr 1
  have h0 := hr 0
  simp [ellP, coeff_X] at h1 h0
  -- r divides 6561 and 1024, hence 1
  have h2 : r ∣ 6561 - 1024 * 6 := dvd_sub h1 (dvd_mul_of_dvd_right h0 6)
  have h3 : r ∣ 1024 := h0
  have h4 : r ∣ 6561 := h1
  have h5 : r ∣ 6561 * 1 - 1024 * 6 := by simpa using h2
  have h6 : r ∣ 417 := by
    have : (6561 : ℤ) - 1024 * 6 = 417 := by norm_num
    rwa [this] at h2
  have h7 : r ∣ 1024 - 417 * 2 := dvd_sub h3 (dvd_mul_of_dvd_right h6 2)
  have h8 : r ∣ 190 := by
    have : (1024 : ℤ) - 417 * 2 = 190 := by norm_num
    rwa [this] at h7
  have h9 : r ∣ 417 - 190 * 2 := dvd_sub h6 (dvd_mul_of_dvd_right h8 2)
  have h10 : r ∣ 37 := by
    have : (417 : ℤ) - 190 * 2 = 37 := by norm_num
    rwa [this] at h9
  have h11 : r ∣ 190 - 37 * 5 := dvd_sub h8 (dvd_mul_of_dvd_right h10 5)
  have h12 : r ∣ 5 := by
    have : (190 : ℤ) - 37 * 5 = 5 := by norm_num
    rwa [this] at h11
  have h13 : r ∣ 37 - 5 * 7 := dvd_sub h10 (dvd_mul_of_dvd_right h12 7)
  have h14 : r ∣ 2 := by
    have : (37 : ℤ) - 5 * 7 = 2 := by norm_num
    rwa [this] at h13
  have h15 : r ∣ 5 - 2 * 2 := dvd_sub h12 (dvd_mul_of_dvd_right h14 2)
  exact isUnit_of_dvd_one (by simpa using h15)

theorem ellP_dvd (p : ℤ[X]) (h : (p.map (Int.castRingHom ℚ)).eval q0 = 0) : ellP ∣ p := by
  rw [Polynomial.IsPrimitive.Int.dvd_iff_map_cast_dvd_map_cast _ _ ellP_primitive]
  have hroot : IsRoot (p.map (Int.castRingHom ℚ)) q0 := h
  have h1 : X - C q0 ∣ p.map (Int.castRingHom ℚ) := dvd_iff_isRoot.mpr hroot
  have h2 : ellP.map (Int.castRingHom ℚ) = C (6561 : ℚ) * (X - C q0) := by
    have h3 : C (6561 : ℚ) * (X - C q0) = C 6561 * X + C (-1024) := by
      rw [mul_sub, ← C_mul, sub_eq_add_neg, ← C_neg]
      unfold q0
      norm_num
    rw [h3]
    simp only [ellP, Polynomial.map_add, Polynomial.map_mul, map_C, Polynomial.map_X]
    norm_num
  rw [h2, (isUnit_C.mpr (by norm_num : IsUnit (6561 : ℚ))).mul_left_dvd]
  exact h1

theorem ellP_coeff_bound (R S : ℤ[X]) (B : ℕ) (h : R = ellP * S)
    (hB : ∀ j, |R.coeff j| ≤ (B : ℤ)) : ∀ j, |S.coeff j| ≤ (B : ℤ) := by
  obtain ⟨j0, -, hmax⟩ := Finset.exists_max_image (Finset.range (S.natDegree + 1))
    (fun j => |S.coeff j|) ⟨0, by simp⟩
  have hall : ∀ j, |S.coeff j| ≤ |S.coeff j0| := by
    intro j
    by_cases hj : j ≤ S.natDegree
    · exact hmax j (Finset.mem_range.mpr (Nat.lt_succ_of_le hj))
    · rw [coeff_eq_zero_of_natDegree_lt (not_le.mp hj)]
      simp
  have hc : R.coeff (j0 + 1) = 6561 * S.coeff j0 + (-1024) * S.coeff (j0 + 1) := by
    rw [h]
    simp [ellP, add_mul, mul_assoc, coeff_X_mul]
  have h1 := abs_le.mp (hB (j0 + 1))
  have h2 := abs_le.mp (hall (j0 + 1))
  have h3 : |S.coeff j0| ≤ (B : ℤ) := by
    rcases abs_cases (S.coeff j0) with ⟨h4, _⟩ | ⟨h4, _⟩ <;> rw [h4] at h2 ⊢ <;> linarith
  exact fun j => (hall j).trans h3

theorem ell_step (ε : ℕ → Bool) (J n d L B : ℕ) (R : Fin (d + 1) → ℤ[X]) (hR : R ≠ 0)
    (hK : Matrix.mulVec (Kmat ε J n d) (fun j => (R j).map (Int.castRingHom ℚ)) = 0)
    (hdeg : ∀ k, (R k).natDegree ≤ L)
    (hB : ∀ k j, |(R k).coeff j| ≤ (B : ℤ))
    (hz : ∀ k, ((R k).map (Int.castRingHom ℚ)).eval q0 = 0) :
    ∃ L' : ℕ, ∃ S : Fin (d + 1) → ℤ[X], L = L' + 1 ∧ S ≠ 0 ∧
      Matrix.mulVec (Kmat ε J n d) (fun j => (S j).map (Int.castRingHom ℚ)) = 0 ∧
      (∀ k, (S k).natDegree ≤ L') ∧ ∀ k j, |(S k).coeff j| ≤ (B : ℤ) := by
  have hd : ∀ k, ellP ∣ R k := fun k => ellP_dvd _ (hz k)
  choose S hS using hd
  have hSne : S ≠ 0 := by
    intro h
    apply hR
    funext k
    simp [hS k, h]
  have hellq : ellP.map (Int.castRingHom ℚ) ≠ 0 := by
    intro h0
    have := Polynomial.map_injective (Int.castRingHom ℚ) (RingHom.injective_int _)
      (h0.trans (Polynomial.map_zero _).symm)
    exact ellP_ne this
  have hKS : Matrix.mulVec (Kmat ε J n d) (fun j => (S j).map (Int.castRingHom ℚ)) = 0 := by
    have h1 : (fun j => (R j).map (Int.castRingHom ℚ)) =
        (ellP.map (Int.castRingHom ℚ)) • (fun j => (S j).map (Int.castRingHom ℚ)) := by
      funext k
      simp [hS k]
    rw [h1, Matrix.mulVec_smul] at hK
    funext i
    have := congrFun hK i
    simp only [Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at this ⊢
    exact (mul_eq_zero.mp this).resolve_left hellq
  have hP1 : ellP.natDegree = 1 := by
    simp only [ellP]
    exact natDegree_linear (by norm_num)
  have hdS : ∀ k, S k ≠ 0 → (S k).natDegree + 1 ≤ L := by
    intro k hk
    have := hdeg k
    rw [hS k, natDegree_mul ellP_ne hk, hP1] at this
    omega
  obtain ⟨k0, hk0⟩ := Function.ne_iff.mp hSne
  have hL := hdS k0 hk0
  refine ⟨L - 1, S, by omega, hSne, hKS, fun k => ?_, fun k => ?_⟩
  · by_cases hk : S k = 0
    · simp [hk]
    · have := hdS k hk
      omega
  · exact ellP_coeff_bound (R k) (S k) B (hS k) (hB k)

theorem reduce_q0 (ε : ℕ → Bool) (J n d L B : ℕ) (R : Fin (d + 1) → ℤ[X]) (hR : R ≠ 0)
    (hK : Matrix.mulVec (Kmat ε J n d) (fun j => (R j).map (Int.castRingHom ℚ)) = 0)
    (hdeg : ∀ k, (R k).natDegree ≤ L)
    (hB : ∀ k j, |(R k).coeff j| ≤ (B : ℤ)) :
    ∃ R' : Fin (d + 1) → ℤ[X], R' ≠ 0 ∧
      Matrix.mulVec (Kmat ε J n d) (fun j => (R' j).map (Int.castRingHom ℚ)) = 0 ∧
      (∀ k, (R' k).natDegree ≤ L) ∧ (∀ k j, |(R' k).coeff j| ≤ (B : ℤ)) ∧
      ∃ k, ((R' k).map (Int.castRingHom ℚ)).eval q0 ≠ 0 := by
  induction L generalizing R with
  | zero =>
    by_cases hz : ∀ k, ((R k).map (Int.castRingHom ℚ)).eval q0 = 0
    · obtain ⟨L', S, hL, -⟩ := ell_step ε J n d 0 B R hR hK hdeg hB hz
      omega
    · push Not at hz
      exact ⟨R, hR, hK, hdeg, hB, hz⟩
  | succ L ih =>
    by_cases hz : ∀ k, ((R k).map (Int.castRingHom ℚ)).eval q0 = 0
    · obtain ⟨L', S, hL, hS, hKS, hdS, hBS⟩ := ell_step ε J n d (L + 1) B R hR hK hdeg hB hz
      have hL' : L' = L := by omega
      subst hL'
      obtain ⟨R', h1, h2, h3, h4, h5⟩ := ih S hS hKS hdS hBS
      exact ⟨R', h1, h2, fun k => (h3 k).trans (Nat.le_succ _), h4, h5⟩
    · push Not at hz
      exact ⟨R, hR, hK, hdeg, hB, hz⟩

/-- The integer `N_k = 7*2^(5k+28) - 51*3^(3k+15)` (positive). -/
def Nk (k : ℕ) : ℕ := 7 * 2 ^ (5 * k + 28) - 51 * 3 ^ (3 * k + 15)

theorem Nk_lt_aux (k : ℕ) : 51 * 3 ^ (3 * k + 15) < 7 * 2 ^ (5 * k + 28) := by
  have h1 : 3 ^ (3 * k + 15) = 3 ^ 15 * 27 ^ k := by
    rw [pow_add, pow_mul]; norm_num; ring
  have h2 : 2 ^ (5 * k + 28) = 2 ^ 28 * 32 ^ k := by
    rw [pow_add, pow_mul]; norm_num; ring
  have h3 : 27 ^ k ≤ 32 ^ k := Nat.pow_le_pow_left (by norm_num) k
  rw [h1, h2]
  have h4 : 51 * (3 ^ 15 * 27 ^ k) ≤ 51 * 3 ^ 15 * 32 ^ k := by
    rw [← mul_assoc]; exact Nat.mul_le_mul_left _ h3
  have h5 : 0 < 32 ^ k := by positivity
  have : 51 * 3 ^ 15 * 32 ^ k < 7 * (2 ^ 28 * 32 ^ k) := by
    rw [← mul_assoc]
    exact Nat.mul_lt_mul_of_pos_right (by norm_num) h5
  omega

theorem Nk_pos (k : ℕ) : 0 < Nk k := by
  have := Nk_lt_aux k
  unfold Nk
  omega

theorem Nk_cast (k : ℕ) : (Nk k : ℚ) = 7 * 2 ^ (5 * k + 28) - 51 * 3 ^ (3 * k + 15) := by
  unfold Nk
  rw [Nat.cast_sub (Nk_lt_aux k).le]
  push_cast
  ring

theorem Nk_lt (k : ℕ) : Nk k < 2 ^ (5 * k + 32) := by
  unfold Nk
  have : 7 * 2 ^ (5 * k + 28) < 2 ^ (5 * k + 32) := by
    rw [pow_add (2 : ℕ) (5 * k) 32, pow_add (2 : ℕ) (5 * k) 28]
    have : (0 : ℕ) < 2 ^ (5 * k) := by positivity
    nlinarith
  omega

theorem wk_formula (ε : ℕ → Bool) (k : ℕ) :
    wk ε k = 2 ^ bigE ε k * (Nk k : ℚ) / (5 * 3 ^ (3 * k + bigE ε k + 15)) := by
  rw [wk_eq, Nk_cast]
  unfold c0 c1
  have h32 : (32 : ℚ) = 2 ^ 5 := by norm_num
  have h27 : (27 : ℚ) = 3 ^ 3 := by norm_num
  have e1 : ((32 : ℚ) / 27) ^ k = 2 ^ (5 * k) / 3 ^ (3 * k) := by
    rw [div_pow, h32, h27, ← pow_mul, ← pow_mul]
  have e2 : ((32 : ℚ) / 27) ^ 5 = 2 ^ 25 / 3 ^ 15 := by norm_num
  rw [e1, e2]
  rw [div_pow]
  field_simp
  ring

theorem bigE_succ (ε : ℕ → Bool) (k : ℕ) : bigE ε (k + 1) = bigE ε k + bit ε (k + 1) := by
  unfold bigE
  rw [Finset.sum_range_succ]

theorem bit_le_one (ε : ℕ → Bool) (k : ℕ) : bit ε k ≤ 1 := by
  unfold bit; split_ifs <;> simp

theorem bigE_le (ε : ℕ → Bool) (k : ℕ) : bigE ε k ≤ k + 1 := by
  induction k with
  | zero => unfold bigE; simp [bit_le_one]
  | succ k ih =>
    rw [bigE_succ]
    have := bit_le_one ε (k + 1)
    omega

theorem bigE_mono (ε : ℕ → Bool) {a b : ℕ} (h : a ≤ b) : bigE ε a ≤ bigE ε b := by
  induction b, h using Nat.le_induction with
  | base => exact le_rfl
  | succ b _ ih => rw [bigE_succ]; omega

theorem bigE_diff (ε : ℕ → Bool) {a b : ℕ} (h : a ≤ b) : bigE ε b ≤ bigE ε a + (b - a) := by
  induction b, h using Nat.le_induction with
  | base => simp
  | succ b hb ih =>
    rw [bigE_succ]
    have := bit_le_one ε (b + 1)
    omega

/-- The cleared integer weight of row `t`, column `j`. -/
def Wint (ε : ℕ → Bool) (J n d : ℕ) (t : Fin n) (j : Fin (d + 1)) : ℕ :=
  3 ^ (3 * ((J + (t : ℕ) + d) - (J + (t : ℕ) + (j : ℕ))) +
      (bigE ε (J + (t : ℕ) + d) - bigE ε (J + (t : ℕ) + (j : ℕ)))) *
    2 ^ bigE ε (J + (t : ℕ) + (j : ℕ)) * Nk (J + (t : ℕ) + (j : ℕ))

/-- The row multiplier. -/
def ctRow (ε : ℕ → Bool) (J n d : ℕ) (t : Fin n) : ℚ :=
  5 * 3 ^ (3 * (J + (t : ℕ) + d) + bigE ε (J + (t : ℕ) + d) + 15)

theorem ctRow_ne (ε : ℕ → Bool) (J n d : ℕ) (t : Fin n) : ctRow ε J n d t ≠ 0 := by
  unfold ctRow; positivity

theorem weight_eq_aux (a e E k N : ℕ) :
    ((3 ^ (3 * a + e) * 2 ^ E * N : ℕ) : ℚ) =
      5 * 3 ^ (3 * (k + a) + (E + e) + 15) * (2 ^ E * (N : ℚ) / (5 * 3 ^ (3 * k + E + 15))) := by
  have h : (3 : ℚ) ^ (3 * (k + a) + (E + e) + 15) = 3 ^ (3 * k + E + 15) * 3 ^ (3 * a + e) := by
    rw [← pow_add]; congr 1; ring
  rw [h]
  have h3 : (3 : ℚ) ^ (3 * k + E + 15) ≠ 0 := by positivity
  push_cast
  field_simp

theorem Wint_eq (ε : ℕ → Bool) (J n d : ℕ) (t : Fin n) (j : Fin (d + 1)) :
    (Wint ε J n d t j : ℚ) = ctRow ε J n d t * wk ε (J + (t : ℕ) + (j : ℕ)) := by
  have hj : (j : ℕ) ≤ d := Nat.lt_succ_iff.mp j.2
  have hk : J + (t : ℕ) + (j : ℕ) ≤ J + (t : ℕ) + d := by omega
  have hE := bigE_mono ε hk
  obtain ⟨a, ha⟩ := Nat.exists_eq_add_of_le hk
  obtain ⟨e, he⟩ := Nat.exists_eq_add_of_le hE
  unfold Wint ctRow
  rw [wk_formula]
  have h1 : J + (t : ℕ) + d - (J + (t : ℕ) + (j : ℕ)) = a := by omega
  have h2 : bigE ε (J + (t : ℕ) + d) - bigE ε (J + (t : ℕ) + (j : ℕ)) = e := by omega
  rw [h1, h2]
  rw [he, ha]
  exact weight_eq_aux a e _ _ _

theorem Wint_le (ε : ℕ → Bool) (J n d : ℕ) (t : Fin n) (j : Fin (d + 1)) :
    Wint ε J n d t j ≤ Bcoef J n d := by
  have hj : (j : ℕ) ≤ d := Nat.lt_succ_iff.mp j.2
  have ht : (t : ℕ) < n := t.2
  have hk : J + (t : ℕ) + (j : ℕ) ≤ J + (t : ℕ) + d := by omega
  have hd := bigE_diff ε hk
  have hEk := bigE_le ε (J + (t : ℕ) + (j : ℕ))
  have hN := Nk_lt (J + (t : ℕ) + (j : ℕ))
  unfold Wint Bcoef
  set a := J + (t : ℕ) + d - (J + (t : ℕ) + (j : ℕ)) with ha
  set k := J + (t : ℕ) + (j : ℕ) with hkk
  set e := bigE ε (J + (t : ℕ) + d) - bigE ε k with he
  have hea : e ≤ a := by omega
  have h3 : 3 ^ (3 * a + e) ≤ 2 ^ (7 * a) := by
    calc 3 ^ (3 * a + e) ≤ 3 ^ (4 * a) := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 81 ^ a := by rw [pow_mul]; norm_num
      _ ≤ 128 ^ a := Nat.pow_le_pow_left (by norm_num) a
      _ = 2 ^ (7 * a) := by rw [pow_mul]; norm_num
  have h4 : 2 ^ bigE ε k ≤ 2 ^ (k + 1) := Nat.pow_le_pow_right (by norm_num) hEk
  have h5 : Nk k ≤ 2 ^ (5 * k + 32) := hN.le
  calc 3 ^ (3 * a + e) * 2 ^ bigE ε k * Nk k ≤ 2 ^ (7 * a) * 2 ^ (k + 1) * 2 ^ (5 * k + 32) :=
        Nat.mul_le_mul (Nat.mul_le_mul h3 h4) h5
    _ = 2 ^ (7 * a + (k + 1) + (5 * k + 32)) := by ring
    _ ≤ 2 ^ (7 * (J + n + d) + 34) := Nat.pow_le_pow_right (by norm_num) (by omega)

theorem two_triC (n : ℕ) : 2 * triC n = n * (n - 1) := by
  unfold triC
  exact Nat.mul_div_cancel' (Nat.even_mul_pred_self n).two_dvd

theorem six_AA (n : ℕ) : 6 * AA n = n * (n - 1) * (n - 2) := by
  rw [AA_eq_choose]
  have h := Nat.descFactorial_eq_factorial_mul_choose n 3
  simp only [Nat.descFactorial_succ, Nat.descFactorial_zero, Nat.factorial] at h
  have : (n - 2) * ((n - 1) * ((n - 0) * 1)) = n * (n - 1) * (n - 2) := by
    rw [Nat.sub_zero]; ring
  rw [this] at h
  omega

theorem two_AA_le (n d : ℕ) (h : n ≤ d + 1) : 2 * AA n ≤ d * triC n := by
  have := (exSum_bounds (firstCols n d h) (firstCols_inj n d h) 1)
  omega

theorem dOf_bounds (n : ℕ) : 3 * n ≤ 2 * dOf n ∧ 2 * dOf n ≤ 3 * n + 1 := by
  unfold dOf
  have h1 := Nat.le_ceil (3 * (n : ℚ) / 2)
  have h2 := Nat.ceil_lt_add_one (show (0 : ℚ) ≤ 3 * (n : ℚ) / 2 by positivity)
  constructor
  · have : (3 * n : ℚ) ≤ 2 * (⌈3 * (n : ℚ) / 2⌉₊ : ℚ) := by linarith
    exact_mod_cast this
  · have : (2 * ⌈3 * (n : ℚ) / 2⌉₊ : ℚ) < 3 * n + 2 := by linarith
    have : 2 * ⌈3 * (n : ℚ) / 2⌉₊ < 3 * n + 2 := by exact_mod_cast this
    omega

theorem DOf_bounds (n : ℕ) : 21 * n ^ 2 ≤ 25 * DOf n ∧ 25 * DOf n ≤ 21 * n ^ 2 + 24 := by
  unfold DOf
  have h1 := Nat.le_ceil (21 * (n : ℚ) ^ 2 / 25)
  have h2 := Nat.ceil_lt_add_one (show (0 : ℚ) ≤ 21 * (n : ℚ) ^ 2 / 25 by positivity)
  constructor
  · have : (21 * (n : ℚ) ^ 2) ≤ 25 * (⌈21 * (n : ℚ) ^ 2 / 25⌉₊ : ℚ) := by linarith
    exact_mod_cast this
  · have : (25 * ⌈21 * (n : ℚ) ^ 2 / 25⌉₊ : ℚ) < 21 * n ^ 2 + 25 := by linarith
    have : 25 * ⌈21 * (n : ℚ) ^ 2 / 25⌉₊ < 21 * n ^ 2 + 25 := by exact_mod_cast this
    omega

theorem count_ineq (n d D : ℕ) (hn : 1 ≤ n) (hd : 3 * n ≤ 2 * d ∧ 2 * d ≤ 3 * n + 1)
    (hD : 21 * n ^ 2 ≤ 25 * D ∧ 25 * D ≤ 21 * n ^ 2 + 24) :
    378 * (n * (D + 1) + (d * triC n - 2 * AA n)) ≤ 377 * ((d + 1) * (D + 1)) := by
  have hnd : n ≤ d + 1 := by omega
  have h2A := two_AA_le n d hnd
  have hC := two_triC n
  have hA := six_AA n
  have hC' : 2 * (triC n : ℤ) = n * (n - 1) := by
    have : ((2 * triC n : ℕ) : ℤ) = ((n * (n - 1) : ℕ) : ℤ) := by rw [hC]
    push_cast [Nat.cast_sub hn] at this
    exact this
  have hA' : 6 * (AA n : ℤ) = n * (n - 1) * (n - 2) := by
    have h1 : ((6 * AA n : ℕ) : ℤ) = ((n * (n - 1) * (n - 2) : ℕ) : ℤ) := by rw [hA]
    rcases Nat.lt_or_ge n 2 with h | h
    · have : n = 1 := by omega
      subst this
      simp [AA] at h1 ⊢
    · push_cast [Nat.cast_sub hn, Nat.cast_sub h] at h1
      exact h1
  have key : (378 * ((n : ℤ) * (D + 1) + ((d : ℤ) * triC n - 2 * AA n)) ≤ 377 * ((d + 1) * (D + 1))) := by
    have ha : (0 : ℤ) ≤ 2 * d - 3 * n := by omega
    have hb : (0 : ℤ) ≤ 25 * D - 21 * n ^ 2 := by
      have := hD.1
      have : ((21 * n ^ 2 : ℕ) : ℤ) ≤ ((25 * D : ℕ) : ℤ) := by exact_mod_cast this
      push_cast at this
      linarith
    set a : ℤ := 2 * d - 3 * n with ha'
    set b : ℤ := 25 * D - 21 * n ^ 2 with hb'
    have hn' : (1 : ℤ) ≤ n := by exact_mod_cast hn
    have hdd : 2 * (d : ℤ) = 3 * n + a := by omega
    have hDD : 25 * (D : ℤ) = 21 * n ^ 2 + b := by omega
    nlinarith [mul_nonneg ha hb, mul_nonneg ha (sq_nonneg (n : ℤ)), mul_nonneg hb (sq_nonneg (n : ℤ)),
      mul_nonneg ha (by linarith : (0:ℤ) ≤ n), mul_nonneg hb (by linarith : (0:ℤ) ≤ n),
      sq_nonneg (n : ℤ), mul_pos (by linarith : (0:ℤ) < n) (by linarith : (0:ℤ) < n)]
  have : ((378 * (n * (D + 1) + (d * triC n - 2 * AA n)) : ℕ) : ℤ) ≤ ((377 * ((d + 1) * (D + 1)) : ℕ) : ℤ) := by
    push_cast [Nat.cast_sub h2A]
    exact key
  exact_mod_cast this

theorem hnum_aux (d D R0 B : ℕ) (hB : 1 ≤ B)
    (hcount : 378 * R0 ≤ 377 * ((d + 1) * (D + 1))) :
    ((d + 1) * B * (3 * ((d + 1) * (D + 1)) * B) ^ 377 + 1) ^ R0 <
      ((3 * ((d + 1) * (D + 1)) * B) ^ 377 + 1) ^ ((d + 1) * (D + 1)) := by
  obtain ⟨N, hN⟩ : ∃ N, N = (d + 1) * (D + 1) := ⟨_, rfl⟩
  rw [← hN] at hcount ⊢
  have hNpos : 0 < N := by rw [hN]; positivity
  obtain ⟨c, hc⟩ : ∃ c, c = 3 * N * B := ⟨_, rfl⟩
  rw [← hc]
  have hc1 : 1 ≤ c := by rw [hc]; exact Nat.mul_pos (Nat.mul_pos (by norm_num) hNpos) hB
  have hdN : d + 1 ≤ N := by
    rw [hN]
    exact Nat.le_mul_of_pos_right _ (by omega)
  obtain ⟨H, hH⟩ : ∃ H, H = c ^ 377 := ⟨_, rfl⟩
  rw [← hH]
  have hHpos : 1 ≤ H := by rw [hH]; exact Nat.one_le_pow _ _ hc1
  have hM : (d + 1) * B * H + 1 ≤ c * H := by
    have h1 : (d + 1) * B * H ≤ N * B * H := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hdN)
    have h2 : 1 ≤ N * B * H := Nat.mul_pos (Nat.mul_pos hNpos hB) hHpos
    rw [hc]
    nlinarith
  calc ((d + 1) * B * H + 1) ^ R0 ≤ (c * H) ^ R0 := Nat.pow_le_pow_left hM _
    _ = c ^ (378 * R0) := by rw [hH, ← pow_succ', ← pow_mul, mul_comm]
    _ ≤ c ^ (377 * N) := Nat.pow_le_pow_right hc1 hcount
    _ = H ^ N := by rw [hH, ← pow_mul, mul_comm]
    _ < (H + 1) ^ N := Nat.pow_lt_pow_left (Nat.lt_succ_self H) hNpos.ne'

theorem Bcoef_pos (J n d : ℕ) : 1 ≤ Bcoef J n d := Nat.one_le_two_pow

theorem part3 (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) :
    ∃ P : Fin (dOf n + 1) → ℤ[X], P ≠ 0 ∧
      (∀ j, (P j).natDegree ≤ DOf n) ∧
      Matrix.mulVec (Kmat ε (JOf n) n (dOf n))
        (fun j => (P j).map (Int.castRingHom ℚ)) = 0 ∧
      (∀ j i, |(P j).coeff i| ≤ (Hbound (JOf n) n (dOf n) (DOf n) : ℤ)) ∧
      ∃ j, ((P j).map (Int.castRingHom ℚ)).eval q0 ≠ 0 := by
  have hd := dOf_bounds n
  have hD := DOf_bounds n
  generalize dOf n = d at hd ⊢
  generalize DOf n = D at hD ⊢
  generalize JOf n = J
  have hnd : n ≤ d + 1 := by omega
  have h2A := two_AA_le n d hnd
  obtain ⟨R0, hR0⟩ : ∃ R0 : ℕ, R0 = n * (D + 1) + (d * triC n - 2 * AA n) := ⟨_, rfl⟩
  have hdimZ := dim_lower ε J n d hnd D
  have hdim : (d + 1) * (D + 1) ≤ Module.finrank ℚ (kerSpace (Kmat ε J n d) D) + R0 := by
    have h1 : (((d + 1) * (D + 1) : ℕ) : ℤ) ≤
        (Module.finrank ℚ (kerSpace (Kmat ε J n d) D) : ℤ) + R0 := by
      rw [hR0]
      push_cast [Nat.cast_sub h2A, Nat.cast_sub hnd] at hdimZ ⊢
      nlinarith [hdimZ]
    exact_mod_cast h1
  have hcount : 378 * R0 ≤ 377 * ((d + 1) * (D + 1)) := by
    rw [hR0]; exact count_ineq n d D hn hd hD
  have hnum := hnum_aux d D R0 (Bcoef J n d) (Bcoef_pos J n d) hcount
  obtain ⟨R, hR0', hRK, hRdeg, hRB⟩ := exists_integral_kernel ε J n d D (Wint ε J n d)
    (ctRow ε J n d) (ctRow_ne ε J n d) (Wint_eq ε J n d) (Bcoef J n d)
    (Hbound J n d D) R0 (Wint_le ε J n d) hdim hnum
  obtain ⟨R', h0, hK, hdeg, hBd, hev⟩ := reduce_q0 ε J n d D (Hbound J n d D) R hR0' hRK hRdeg hRB
  exact ⟨R', h0, hdeg, hK, hBd, hev⟩

/-- The proof of claim L11207. -/
theorem claim : statement := by
  unfold statement
  refine ⟨?_, ?_, ?_⟩
  · intro ε n hn d hd J r b hb
    exact part2 ε n hn d hd J r b hb
  · intro ε n hn
    exact part3 ε n hn
  · intro ε n _hn d _hd J D P H hdeg hK hH
    exact part4 ε n d J D P H hdeg hK hH

end Collatz.L11207
