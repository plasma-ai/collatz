/-
Collatz/G2Divergence/L4404_IntegerHardyQuotientRationality/Proof.lean -- proof of
claim L4404.

Wiki claim: wiki/theory/g2_divergence/L4404_integer_hardy_quotient_rationality (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Hankel recurrence: if all large integer Hankel determinants vanish over
  `K = ℚ(u)`, take the largest size `r` with `Δ_r ≠ 0`, solve the leading
  system for the recurrence coefficients, and show by the unit triangular
  column operation `colOp` that every residual vanishes
  (`hankel_det_succ_ne_zero`, `exists_recurrence`); the recurrence gives a
  nonzero denominator `q` with `F q` a polynomial (`rational_of_recurrence`).
* Bilinear identity: `tri h * hankel f * (tri h)ᵀ` equals
  `hankel g * (tri h)ᵀ - hankel h * (tri g)ᵀ + h gᵀ`
  (`bilinear_identity`, proved entrywise by a box-sum indicator identity).
* Nuclear-norm step: a polar factor `P⁻¹ Cᴴ` and the arithmetic-geometric mean
  inequality on the eigenvalues of `P = √(Cᴴ C)` give `|det C| ≤ (|tr (W C)| / N)^N`
  for some unitary `W` (`exists_unitary_det_le`); the Frobenius-trace
  Cauchy-Schwarz estimates turn the identity into the pointwise majorant
  `det_D_le`.
* Integer-polynomial separation: the circle mean of `log |P|` for a nonzero
  integer polynomial is the log Mahler measure, hence nonnegative
  (`mahler_circle`); integrating the majorant with the tangent-line bound
  `log y <= log b + y / b - 1` (`integral_le_log_integral`, `core_bound`) and
  letting `N -> infinity` through the Cesaro limit of the tail masses forces
  `P_N = 0` for all large `N` (`eventually_PN_zero`, `part_one`).
* Bidisk: the square-summable coefficient arrays give slices in `u`,
  Cauchy products in `s`, and the coefficient identity `coeff_conv`; the
  boundary functions are the `L²` functions with prescribed Fourier
  coefficients (`bdLp`), the convolution identity holds almost everywhere by
  uniqueness of Fourier coefficients (`conv_ae`), and the finite log mean of
  the first nonzero column follows from Jensen's inequality for the partial
  sums (through the Mahler measure) and Fatou's lemma along an almost
  everywhere convergent subsequence (`log_boundary`); removing the first time
  power reduces to the circle case (`part_two`).
-/
import Mathlib
import Collatz.G2Divergence.L4404_IntegerHardyQuotientRationality.Statement

namespace Collatz.L4404

open MeasureTheory Polynomial Metric Matrix

section Kronecker

variable {K : Type*} [Field K]

/-- The `n × n` Hankel matrix `(f_(i+j))`. -/
def hankel (f : ℕ → K) (n : ℕ) : Matrix (Fin n) (Fin n) K :=
  Matrix.of fun i j => f (i + j)

/-- The recurrence residual `e_m = f_(m+r) - ∑_(k<r) q_k f_(m+k)`. -/
def resid (f : ℕ → K) (r : ℕ) (q : ℕ → K) (m : ℕ) : K :=
  f (m + r) - ∑ k ∈ Finset.range r, q k * f (m + k)

/-- Row `k` of column `j` is touched by the column operation. -/
def ColCond (r j k : ℕ) : Prop := r ≤ j ∧ j - r ≤ k ∧ k < j

instance (r j k : ℕ) : Decidable (ColCond r j k) := by unfold ColCond; infer_instance

/-- The unit upper triangular matrix of the column operation. -/
def colOp (r : ℕ) (q : ℕ → K) (n : ℕ) : Matrix (Fin n) (Fin n) K :=
  Matrix.of fun k j => (if k = j then 1 else 0) -
    (if ColCond r j k then q (k - (j - r)) else 0)

lemma colOp_det (r : ℕ) (q : ℕ → K) (n : ℕ) : (colOp r q n).det = 1 := by
  rw [Matrix.det_of_isUpperTriangular (M := colOp r q n) (by
    intro k j hjk
    have h1 : k ≠ j := ne_of_gt hjk
    have h2 : ¬ ColCond r j k := by unfold ColCond; have := Fin.lt_def.mp (show j < k from hjk); omega
    simp [colOp, h1, h2])]
  refine Finset.prod_eq_one fun j _ => ?_
  have h2 : ¬ ColCond r j j := by unfold ColCond; omega
  simp [colOp, h2]

lemma hankel_mul_colOp (f : ℕ → K) (r : ℕ) (q : ℕ → K) (n : ℕ) (i j : Fin n) :
    (hankel f n * colOp r q n) i j =
      if (j : ℕ) < r then f (i + j) else resid f r q (i + j - r) := by
  simp only [Matrix.mul_apply, hankel, colOp, Matrix.of_apply, mul_sub, Finset.sum_sub_distrib,
    mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_eq' Finset.univ j]
  simp only [Finset.mem_univ, ite_true]
  by_cases hj : (j : ℕ) < r
  · have : ∀ x : Fin n, ¬ ColCond r j x := by
      intro x hx; unfold ColCond at hx; omega
    simp [this, hj]
  · have key : ∑ x : Fin n, (if ColCond r j x then f (i + x) * q (x - (j - r)) else 0)
        = ∑ k ∈ Finset.range r, q k * f (i + j - r + k) := by
      rw [Fin.sum_univ_eq_sum_range (fun x => if ColCond r j x then f (i + x) * q (x - (j - r))
        else 0) n, ← Finset.sum_filter]
      have hfil : Finset.filter (fun x => ColCond r j x) (Finset.range n) =
          Finset.Ico (j - r) j := by
        ext x
        rw [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico]
        unfold ColCond
        have := j.2
        omega
      rw [hfil, Finset.sum_Ico_eq_sum_range]
      have hr : (j : ℕ) - ((j : ℕ) - r) = r := by omega
      rw [hr]
      refine Finset.sum_congr rfl fun k _ => ?_
      have : (j : ℕ) - r + k - (j - r) = k := by omega
      rw [this, mul_comm]
      congr 2
      omega
    rw [key]
    simp only [hj, ite_false, resid]
    have : (i : ℕ) + j - r + r = i + j := by omega
    rw [this]

lemma det_ne_zero_of_inj {n : ℕ} (M : Matrix (Fin n) (Fin n) K)
    (h : ∀ v, M *ᵥ v = 0 → v = 0) : M.det ≠ 0 := by
  intro hd
  obtain ⟨v, hv, hMv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hd
  exact hv (h v hMv)

lemma antitriangular_zero (e : ℕ → K) (l r : ℕ) (hr : r ≤ l) (he : ∀ m < l, e m = 0)
    (hl : e l ≠ 0) (w : ℕ → K)
    (hw : ∀ t, t ≤ l - r → ∑ j ∈ Finset.Ico r (l + 1), e (t + j) * w j = 0) :
    ∀ j, r ≤ j → j ≤ l → w j = 0 := by
  have key : ∀ t, t ≤ l - r → w (l - t) = 0 := by
    intro t
    induction t using Nat.strong_induction_on with
    | _ t ih =>
      intro ht
      have hs := hw t ht
      rw [Finset.sum_eq_single (l - t)] at hs
      · have := mul_eq_zero.mp (by rwa [show t + (l - t) = l by omega] at hs)
        exact this.resolve_left hl
      · intro j hj hne
        rw [Finset.mem_Ico] at hj
        by_cases hlt : t + j < l
        · rw [he _ hlt, zero_mul]
        · have h1 : l - j < t := by omega
          have := ih (l - j) h1 (by omega)
          rw [show l - (l - j) = j by omega] at this
          rw [this, mul_zero]
      · intro hn
        exfalso; apply hn
        rw [Finset.mem_Ico]; omega
  intro j hj1 hj2
  have := key (l - j) (by omega)
  rwa [show l - (l - j) = j by omega] at this

lemma hankel_det_succ_ne_zero (f : ℕ → K) (r : ℕ) (q : ℕ → K) (l : ℕ) (hr : r ≤ l)
    (hdet : (hankel f r).det ≠ 0) (he : ∀ m < l, resid f r q m = 0)
    (hl : resid f r q l ≠ 0) : (hankel f (l + 1)).det ≠ 0 := by
  have hdet' : (hankel f (l + 1)).det = (hankel f (l + 1) * colOp r q (l + 1)).det := by
    rw [Matrix.det_mul, colOp_det, mul_one]
  rw [hdet']
  refine det_ne_zero_of_inj _ fun v hv => ?_
  set w : ℕ → K := fun n => if h : n < l + 1 then v ⟨n, h⟩ else 0 with hw
  have hvw : ∀ j : Fin (l + 1), v j = w j := by
    intro j; simp only [hw, dif_pos j.2]
  have hrow : ∀ i : ℕ, i ≤ l → ∑ j ∈ Finset.range (l + 1),
      (if j < r then f (i + j) else resid f r q (i + j - r)) * w j = 0 := by
    intro i hi
    have := congrFun hv ⟨i, by omega⟩
    simp only [Matrix.mulVec, dotProduct, hankel_mul_colOp, Pi.zero_apply] at this
    rw [← this, ← Fin.sum_univ_eq_sum_range (fun j => (if j < r then f (i + j) else
      resid f r q (i + j - r)) * w j) (l + 1)]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hvw j]
  have hsplit : ∀ i : ℕ, i ≤ l → ∑ j ∈ Finset.range r, f (i + j) * w j +
      ∑ j ∈ Finset.Ico r (l + 1), resid f r q (i + j - r) * w j = 0 := by
    intro i hi
    rw [← hrow i hi, ← Finset.sum_range_add_sum_Ico _ (show r ≤ l + 1 by omega)]
    congr 1
    · refine Finset.sum_congr rfl fun j hj => ?_
      rw [Finset.mem_range] at hj
      simp [hj]
    · refine Finset.sum_congr rfl fun j hj => ?_
      rw [Finset.mem_Ico] at hj
      simp [not_lt.mpr hj.1]
  have hlow : ∀ j, j < r → w j = 0 := by
    have h0 : (hankel f r) *ᵥ (fun j : Fin r => w j) = 0 := by
      ext i
      simp only [Matrix.mulVec, dotProduct, hankel, Matrix.of_apply, Pi.zero_apply]
      have := hsplit i (by omega)
      have h2 : ∑ j ∈ Finset.Ico r (l + 1), resid f r q (i + j - r) * w j = 0 := by
        refine Finset.sum_eq_zero fun j hj => ?_
        rw [Finset.mem_Ico] at hj
        rw [he _ (by omega), zero_mul]
      rw [h2, add_zero] at this
      rw [← this, Fin.sum_univ_eq_sum_range (fun j => f (i + j) * w j) r]
    have := Matrix.eq_zero_of_mulVec_eq_zero hdet h0
    intro j hj
    exact congrFun this ⟨j, hj⟩
  have hhigh : ∀ j, r ≤ j → j ≤ l → w j = 0 := by
    refine antitriangular_zero (resid f r q) l r hr he hl w ?_
    intro t ht
    have := hsplit (r + t) (by omega)
    have h1 : ∑ j ∈ Finset.range r, f (r + t + j) * w j = 0 :=
      Finset.sum_eq_zero fun j hj => by rw [hlow j (Finset.mem_range.mp hj), mul_zero]
    rw [h1, zero_add] at this
    rw [← this]
    refine Finset.sum_congr rfl fun j hj => ?_
    rw [show r + t + j - r = t + j by omega]
  ext j
  rw [hvw j, Pi.zero_apply]
  by_cases hj : (j : ℕ) < r
  · exact hlow j hj
  · exact hhigh j (not_lt.mp hj) (by have := j.2; omega)

lemma exists_recurrence (f : ℕ → K) (N0 : ℕ) (h : ∀ N, N0 ≤ N → (hankel f N).det = 0) :
    ∃ (r : ℕ) (q : ℕ → K), ∀ m, resid f r q m = 0 := by
  classical
  set r := Nat.findGreatest (fun n => (hankel f n).det ≠ 0) N0 with hrdef
  have hr : (hankel f r).det ≠ 0 :=
    Nat.findGreatest_spec (P := fun n => (hankel f n).det ≠ 0) (Nat.zero_le N0)
      (by simp)
  have hmax : ∀ n, r < n → (hankel f n).det = 0 := by
    intro n hn
    by_cases hn0 : n ≤ N0
    · by_contra hne
      exact Nat.findGreatest_is_greatest hn hn0 hne
    · exact h n (by omega)
  -- the solution of the leading recurrence
  set q0 : Fin r → K := (hankel f r)⁻¹ *ᵥ (fun i : Fin r => f (i + r)) with hq0
  set q : ℕ → K := fun k => if hk : k < r then q0 ⟨k, hk⟩ else 0 with hq
  have hlow : ∀ i, i < r → resid f r q i = 0 := by
    intro i hi
    have h1 : (hankel f r) *ᵥ q0 = fun i : Fin r => f (i + r) := by
      rw [hq0, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hr),
        Matrix.one_mulVec]
    have h2 := congrFun h1 ⟨i, hi⟩
    simp only [Matrix.mulVec, dotProduct, hankel, Matrix.of_apply] at h2
    unfold resid
    rw [sub_eq_zero, ← h2, Finset.sum_range]
    refine Finset.sum_congr rfl fun k _ => ?_
    simp [hq, mul_comm]
  refine ⟨r, q, ?_⟩
  by_contra hne
  push Not at hne
  classical
  have hex : ∃ m, resid f r q m ≠ 0 := hne
  set l := Nat.find hex with hl
  have hlne : resid f r q l ≠ 0 := Nat.find_spec hex
  have hlmin : ∀ m < l, resid f r q m = 0 := fun m hm => by
    have := Nat.find_min hex hm
    simpa using this
  have hrl : r ≤ l := by
    by_contra hlt
    exact hlne (hlow l (by omega))
  exact hankel_det_succ_ne_zero f r q l hrl hr hlmin hlne (hmax _ (by omega))

lemma rational_of_recurrence (f : ℕ → K) (r : ℕ) (q : ℕ → K) (hres : ∀ m, resid f r q m = 0) :
    ∃ p q' : K[X], q' ≠ 0 ∧ PowerSeries.mk f * (q' : PowerSeries K) = (p : PowerSeries K) := by
  set Q : K[X] := 1 - ∑ k ∈ Finset.range r, C (q k) * X ^ (r - k) with hQ
  have hcoe : (Q : PowerSeries K) = 1 - ∑ k ∈ Finset.range r,
      PowerSeries.C (q k) * PowerSeries.X ^ (r - k) := by
    have := map_sum (Polynomial.coeToPowerSeries.ringHom (R := K))
      (fun k => (C (q k) * X ^ (r - k) : K[X])) (Finset.range r)
    simp only [hQ] at this ⊢
    simp only [Polynomial.coeToPowerSeries.ringHom_apply] at this
    rw [Polynomial.coe_sub, Polynomial.coe_one, this]
    simp
  have hQ0 : Q ≠ 0 := by
    intro h0
    have h1 := congrArg (fun p : K[X] => p.coeff 0) h0
    have h2 : (∑ k ∈ Finset.range r, C (q k) * X ^ (r - k) : K[X]).coeff 0 = 0 := by
      rw [Polynomial.finset_sum_coeff]
      refine Finset.sum_eq_zero fun k hk => ?_
      rw [Finset.mem_range] at hk
      rw [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow, if_neg (by omega), mul_zero]
    simp only [hQ, Polynomial.coeff_sub, h2, Polynomial.coeff_one_zero, Polynomial.coeff_zero] at h1
    simp at h1
  have hcoef : ∀ n, r ≤ n → PowerSeries.coeff n (PowerSeries.mk f * (Q : PowerSeries K)) = 0 := by
    intro n hn
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le' hn
    rw [hcoe, mul_sub, mul_one, map_sub, Finset.mul_sum, map_sum]
    have := hres m
    unfold resid at this
    rw [PowerSeries.coeff_mk, sub_eq_zero]
    rw [sub_eq_zero] at this
    rw [this]
    refine Finset.sum_congr rfl fun k hk => ?_
    rw [Finset.mem_range] at hk
    rw [mul_left_comm, PowerSeries.coeff_C_mul, PowerSeries.coeff_mul_X_pow',
      if_pos (by omega), PowerSeries.coeff_mk, show m + r - (r - k) = m + k by omega]
  refine ⟨PowerSeries.trunc r (PowerSeries.mk f * (Q : PowerSeries K)), Q, hQ0, ?_⟩
  ext n
  rw [Polynomial.coeff_coe, PowerSeries.coeff_trunc]
  by_cases hn : n < r
  · simp [hn]
  · simp [hn, hcoef n (not_lt.mp hn)]

end Kronecker


section Bilinear

variable {K : Type*} [Field K]

/-- The lower triangular Toeplitz matrix `(b_(i-j) 1_(i ≥ j))`. -/
def tri (b : ℕ → K) (n : ℕ) : Matrix (Fin n) (Fin n) K :=
  Matrix.of fun i j => if (j : ℕ) ≤ i then b (i - j) else 0

/-- The column vector `(b_0, …, b_(n-1))`. -/
def colv (b : ℕ → K) (n : ℕ) : Fin n → K := fun i => b i

lemma sum_range_ite (M k : ℕ) (hk : k ≤ M) (φ : ℕ → K) :
    ∑ c ∈ Finset.range k, φ c = ∑ c ∈ Finset.range M, if c < k then φ c else 0 := by
  rw [← Finset.sum_filter]
  congr 1
  ext c
  simp only [Finset.mem_range, Finset.mem_filter]
  omega

lemma tri_entry_sum (b : ℕ → K) (n : ℕ) (i : Fin n) (φ : ℕ → K) :
    ∑ k : Fin n, (tri b n i k) * φ k = ∑ a ∈ Finset.range ((i : ℕ) + 1), b a * φ (i - a) := by
  simp only [tri, Matrix.of_apply]
  rw [Fin.sum_univ_eq_sum_range (fun k => (if k ≤ (i : ℕ) then b (i - k) else 0) * φ k) n]
  simp only [ite_mul, zero_mul]
  rw [← Finset.sum_filter]
  have : Finset.filter (fun k => k ≤ (i : ℕ)) (Finset.range n) = Finset.range ((i : ℕ) + 1) := by
    ext k; simp only [Finset.mem_filter, Finset.mem_range]; have := i.2; omega
  rw [this, ← Finset.sum_range_reflect]
  refine Finset.sum_congr rfl fun a ha => ?_
  rw [Finset.mem_range] at ha
  rw [show (i : ℕ) + 1 - 1 - a = i - a by omega, show (i : ℕ) - (i - a) = a by omega]

/-- The entry of `T_h H_f T_h^T`. -/
lemma D_entry (h f : ℕ → K) (n : ℕ) (i j : Fin n) :
    (tri h n * hankel f n * (tri h n)ᵀ) i j =
      ∑ a ∈ Finset.range ((i : ℕ) + 1), ∑ b ∈ Finset.range ((j : ℕ) + 1),
        h a * h b * f (i + j - a - b) := by
  simp only [Matrix.mul_apply, Matrix.transpose_apply]
  have h1 : ∀ l : Fin n, ∑ k : Fin n, tri h n i k * hankel f n k l =
      ∑ a ∈ Finset.range ((i : ℕ) + 1), h a * f ((i - a) + l) := by
    intro l
    have := tri_entry_sum h n i (fun k => f (k + l))
    simpa [hankel] using this
  simp only [h1]
  have h2 := tri_entry_sum h n j (fun l => ∑ a ∈ Finset.range ((i : ℕ) + 1), h a * f ((i - a) + l))
  rw [show (∑ l : Fin n, (∑ a ∈ Finset.range ((i : ℕ) + 1), h a * f ((i - a) + l)) * tri h n j l) =
    ∑ l : Fin n, tri h n j l * ∑ a ∈ Finset.range ((i : ℕ) + 1), h a * f ((i - a) + l) from
    Finset.sum_congr rfl fun l _ => mul_comm _ _, h2, Finset.sum_comm]
  refine Finset.sum_congr rfl fun a ha => ?_
  rw [Finset.mem_range] at ha
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun b hb => ?_
  rw [Finset.mem_range] at hb
  rw [show (i : ℕ) + j - b - a = (i - b) + (j - a) by omega]
  ring

lemma sum_dep (M s p : ℕ) (q : ℕ → ℕ) (hp : p ≤ M) (hq : ∀ a < p, q a ≤ M) (φ : ℕ → ℕ → K) :
    ∑ a ∈ Finset.Ico s p, ∑ b ∈ Finset.range (q a), φ a b =
      ∑ a ∈ Finset.range M, ∑ b ∈ Finset.range M, if s ≤ a ∧ a < p ∧ b < q a then φ a b else 0 := by
  have h1 : ∑ a ∈ Finset.Ico s p, ∑ b ∈ Finset.range (q a), φ a b =
      ∑ a ∈ Finset.range M, if s ≤ a ∧ a < p then ∑ b ∈ Finset.range (q a), φ a b else 0 := by
    rw [← Finset.sum_filter]
    congr 1
    ext a
    simp only [Finset.mem_Ico, Finset.mem_filter, Finset.mem_range]
    omega
  rw [h1]
  refine Finset.sum_congr rfl fun a ha => ?_
  by_cases hc : s ≤ a ∧ a < p
  · rw [if_pos hc, sum_range_ite M (q a) (hq a hc.2) (φ a)]
    refine Finset.sum_congr rfl fun b _ => ?_
    simp [hc]
  · rw [if_neg hc]
    refine (Finset.sum_eq_zero fun b _ => ?_).symm
    rw [if_neg (by tauto)]

lemma ite_identity (a b i j : ℕ) (w : K) :
    (if 0 ≤ a ∧ a < i + 1 ∧ b < j + 1 then w else 0) =
      (if 0 ≤ b ∧ b < j + 1 ∧ a < i + j - b + 1 then w else 0) -
      (if i ≤ a ∧ a < i + j + 1 ∧ b < i + j - a + 1 then w else 0) +
      (if i ≤ a ∧ a < i + 1 ∧ b < j + 1 then w else 0) := by
  split_ifs <;> first | (exfalso; omega) | ring

/-- The bilinear filtered-Hankel identity. -/
lemma bilinear_identity (h f g : ℕ → K)
    (hg : ∀ t, g t = ∑ j ∈ Finset.range (t + 1), h j * f (t - j)) (n : ℕ) :
    tri h n * hankel f n * (tri h n)ᵀ =
      hankel g n * (tri h n)ᵀ - hankel h n * (tri g n)ᵀ +
        Matrix.vecMulVec (colv h n) (colv g n) := by
  ext i j
  rw [D_entry, Matrix.add_apply, Matrix.sub_apply]
  set W : ℕ → ℕ → K := fun a b => h a * h b * f (i + j - a - b) with hW
  set M := (i : ℕ) + j + 1 with hM
  have hi := i.2
  have hj := j.2
  -- the first product
  have E1 : (hankel g n * (tri h n)ᵀ) i j =
      ∑ b ∈ Finset.range ((j : ℕ) + 1), ∑ c ∈ Finset.range (i + j - b + 1), W b c := by
    simp only [Matrix.mul_apply, Matrix.transpose_apply, hankel, Matrix.of_apply]
    rw [show (∑ k : Fin n, g (i + k) * tri h n j k) =
      ∑ k : Fin n, tri h n j k * g (i + k) from Finset.sum_congr rfl fun k _ => mul_comm _ _,
      tri_entry_sum h n j (fun k => g (i + k))]
    refine Finset.sum_congr rfl fun b hb => ?_
    rw [Finset.mem_range] at hb
    rw [hg, Finset.mul_sum]
    rw [show (i : ℕ) + (j - b) + 1 = i + j - b + 1 by omega]
    refine Finset.sum_congr rfl fun c hc => ?_
    rw [Finset.mem_range] at hc
    simp only [hW]
    rw [show (i : ℕ) + (j - b) - c = i + j - b - c by omega]
    ring
  -- the second product
  have E2 : (hankel h n * (tri g n)ᵀ) i j =
      ∑ a ∈ Finset.Ico (i : ℕ) (i + j + 1), ∑ c ∈ Finset.range (i + j - a + 1), W a c := by
    simp only [Matrix.mul_apply, Matrix.transpose_apply, hankel, Matrix.of_apply]
    rw [show (∑ k : Fin n, h (i + k) * tri g n j k) =
      ∑ k : Fin n, tri g n j k * h (i + k) from Finset.sum_congr rfl fun k _ => mul_comm _ _,
      tri_entry_sum g n j (fun k => h (i + k)), Finset.sum_Ico_eq_sum_range,
      show (i : ℕ) + j + 1 - i = j + 1 by omega, ← Finset.sum_range_reflect]
    refine Finset.sum_congr rfl fun k hk => ?_
    rw [Finset.mem_range] at hk
    rw [show (j : ℕ) + 1 - 1 - k = j - k by omega, hg, Finset.sum_mul]
    rw [show (j : ℕ) - (j - k) = k by omega,
      show (i : ℕ) + j - (i + k) + 1 = j - k + 1 by omega]
    refine Finset.sum_congr rfl fun c hc => ?_
    rw [Finset.mem_range] at hc
    simp only [hW]
    rw [show (i : ℕ) + j - (i + k) - c = j - k - c by omega]
    ring
  have E3 : Matrix.vecMulVec (colv h n) (colv g n) i j =
      ∑ a ∈ Finset.Ico (i : ℕ) (i + 1), ∑ c ∈ Finset.range ((j : ℕ) + 1), W a c := by
    rw [Nat.Ico_succ_singleton, Finset.sum_singleton]
    simp only [Matrix.vecMulVec_apply, colv, hg, Finset.mul_sum]
    refine Finset.sum_congr rfl fun c hc => ?_
    rw [Finset.mem_range] at hc
    simp only [hW]
    rw [show (i : ℕ) + j - i - c = j - c by omega]
    ring
  have Wsymm : ∀ a b, W b a = W a b := by
    intro a b; simp only [hW]; rw [mul_comm (h b), show (i : ℕ) + j - b - a = i + j - a - b by omega]
  have e1 : ∑ b ∈ Finset.range ((j : ℕ) + 1), ∑ c ∈ Finset.range (i + j - b + 1), W b c =
      ∑ b ∈ Finset.Ico 0 ((j : ℕ) + 1), ∑ c ∈ Finset.range (i + j - b + 1), W b c := by
    rw [Finset.range_eq_Ico]
  have e0 : ∑ a ∈ Finset.range ((i : ℕ) + 1), ∑ b ∈ Finset.range ((j : ℕ) + 1),
      h a * h b * f (i + j - a - b) = ∑ a ∈ Finset.Ico 0 ((i : ℕ) + 1),
      ∑ b ∈ Finset.range ((j : ℕ) + 1), W a b := by
    rw [Finset.range_eq_Ico]
  rw [e0, E1, e1, E2, E3,
    sum_dep M 0 (i + 1) (fun _ => (j : ℕ) + 1) (by omega) (by intro a ha; omega) W,
    sum_dep M 0 (j + 1) (fun b => i + j - b + 1) (by omega) (by intro a ha; omega) W,
    sum_dep M i (i + j + 1) (fun a => i + j - a + 1) (by omega) (by intro a ha; omega) W,
    sum_dep M i (i + 1) (fun _ => (j : ℕ) + 1) (by omega) (by intro a ha; omega) W,
    Finset.sum_comm (s := Finset.range M) (t := Finset.range M)
      (f := fun b c => if 0 ≤ b ∧ b < (j : ℕ) + 1 ∧ c < i + j - b + 1 then W b c else 0),
    ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [Wsymm a b]
  exact ite_identity a b i j (W a b)

end Bilinear


section Trace

open scoped MatrixOrder ComplexOrder

/-- Squared Frobenius norm. -/
noncomputable def fro2 {m n : Type*} [Fintype m] [Fintype n] (A : Matrix m n ℂ) : ℝ :=
  ∑ i, ∑ j, ‖A i j‖ ^ 2

lemma fro2_nonneg {m n : Type*} [Fintype m] [Fintype n] (A : Matrix m n ℂ) : 0 ≤ fro2 A :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

lemma fro2_eq_trace {m n : Type*} [Fintype m] [Fintype n] (A : Matrix m n ℂ) :
    ((fro2 A : ℝ) : ℂ) = trace (Aᴴ * A) := by
  simp only [fro2, trace, diag, mul_apply, conjTranspose_apply]
  push_cast
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [show star (A j i) = (starRingEnd ℂ) (A j i) from rfl, Complex.conj_mul']

lemma fro2_mul_unitary {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m]
    (W : Matrix m m ℂ) (A : Matrix m n ℂ) (hW : Wᴴ * W = 1) : fro2 (W * A) = fro2 A := by
  apply Complex.ofReal_injective
  rw [fro2_eq_trace, fro2_eq_trace, conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Wᴴ W A,
    hW, Matrix.one_mul]

lemma norm_trace_mul_le {m n : Type*} [Fintype m] [Fintype n] (A : Matrix m n ℂ)
    (B : Matrix n m ℂ) : ‖trace (A * B)‖ ≤ Real.sqrt (fro2 A) * Real.sqrt (fro2 B) := by
  have h1 : ‖trace (A * B)‖ ≤ ∑ i, ∑ j, ‖A i j‖ * ‖B j i‖ := by
    simp only [trace, diag, mul_apply]
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => ?_)
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ => ?_)
    rw [norm_mul]
  refine h1.trans ?_
  have h2 := Real.sum_mul_le_sqrt_mul_sqrt (Finset.univ : Finset (m × n))
    (fun p => ‖A p.1 p.2‖) (fun p => ‖B p.2 p.1‖)
  rw [Fintype.sum_prod_type] at h2
  have h3 : ∑ p : m × n, ‖B p.2 p.1‖ ^ 2 = fro2 B := by
    rw [Fintype.sum_prod_type, fro2, Finset.sum_comm]
  have h4 : ∑ p : m × n, ‖A p.1 p.2‖ ^ 2 = fro2 A := by
    rw [Fintype.sum_prod_type, fro2]
  rw [h3, h4] at h2
  exact h2

lemma prod_le_pow_div {n : Type*} [Fintype n] [Nonempty n] (l : n → ℝ) (hl : ∀ i, 0 ≤ l i) :
    ∏ i, l i ≤ ((∑ i, l i) / (Fintype.card n : ℝ)) ^ Fintype.card n := by
  have hN : (0 : ℝ) < Fintype.card n := by exact_mod_cast Fintype.card_pos
  have h1 := Real.geom_mean_le_arith_mean_weighted (Finset.univ : Finset n)
    (fun _ => 1 / (Fintype.card n : ℝ)) l (fun _ _ => by positivity)
    (by simp [Finset.sum_const, Finset.card_univ]) (fun i _ => hl i)
  have h2 : ∏ i, l i = (∏ i, l i ^ (1 / (Fintype.card n : ℝ))) ^ Fintype.card n := by
    rw [← Finset.prod_pow]
    refine Finset.prod_congr rfl fun i _ => ?_
    rw [← Real.rpow_natCast, ← Real.rpow_mul (hl i)]
    field_simp
    simp
  rw [h2]
  refine pow_le_pow_left₀ (Finset.prod_nonneg fun i _ => Real.rpow_nonneg (hl i) _) ?_ _
  refine h1.trans (le_of_eq ?_)
  rw [← Finset.mul_sum]
  ring

lemma exists_unitary_det_le {n : Type*} [Fintype n] [DecidableEq n] [Nonempty n]
    (C : Matrix n n ℂ) : ∃ W : Matrix n n ℂ, Wᴴ * W = 1 ∧
      ‖C.det‖ ≤ (‖trace (W * C)‖ / (Fintype.card n : ℝ)) ^ Fintype.card n := by
  by_cases hd : C.det = 0
  · refine ⟨1, by simp, ?_⟩
    rw [hd, norm_zero]
    positivity
  have hG : 0 ≤ Cᴴ * C := (posSemidef_conjTranspose_mul_self C).nonneg
  set P := CFC.sqrt (Cᴴ * C) with hPdef
  have hPpsd : P.PosSemidef := (CFC.sqrt_nonneg (Cᴴ * C)).posSemidef
  have hPP : P * P = Cᴴ * C := CFC.sqrt_mul_sqrt_self (Cᴴ * C) hG
  have hPh : Pᴴ = P := hPpsd.isHermitian
  have hdetP := hPpsd.det_nonneg
  have hre : 0 ≤ P.det.re := (Complex.nonneg_iff.mp hdetP).1
  have him : P.det.im = 0 := (Complex.nonneg_iff.mp hdetP).2.symm
  have hdetPC : P.det * P.det = (starRingEnd ℂ) C.det * C.det := by
    rw [← det_mul, hPP, det_mul, det_conjTranspose]
    rfl
  have hnorm : P.det.re = ‖C.det‖ := by
    have h1 : P.det = (P.det.re : ℂ) := Complex.ext (by simp) (by simp [him])
    rw [h1, Complex.conj_mul'] at hdetPC
    have h2 : (P.det.re : ℂ) * P.det.re = ((‖C.det‖ ^ 2 : ℝ) : ℂ) := by
      rw [hdetPC]; push_cast; ring
    have h3 : P.det.re * P.det.re = ‖C.det‖ ^ 2 := by exact_mod_cast h2
    nlinarith [norm_nonneg C.det]
  have hunit : IsUnit P.det := by
    rw [isUnit_iff_ne_zero]
    intro h0
    rw [h0] at hnorm
    simp at hnorm
    exact hd (by simpa using hnorm.symm)
  refine ⟨P⁻¹ * Cᴴ, ?_, ?_⟩
  · apply mul_eq_one_comm.mp
    rw [conjTranspose_mul, conjTranspose_conjTranspose, conjTranspose_nonsing_inv, hPh]
    have hunit' : IsUnit P.det := hunit
    calc P⁻¹ * Cᴴ * (C * P⁻¹) = P⁻¹ * (Cᴴ * C) * P⁻¹ := by simp [Matrix.mul_assoc]
      _ = 1 := by
        rw [← hPP, ← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hunit',
          Matrix.one_mul, Matrix.mul_nonsing_inv _ hunit']
  · have hWC : P⁻¹ * Cᴴ * C = P := by
      rw [Matrix.mul_assoc, ← hPP, ← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hunit, Matrix.one_mul]
    rw [hWC]
    have hev := hPpsd.isHermitian.trace_eq_sum_eigenvalues
    have hdet := hPpsd.isHermitian.det_eq_prod_eigenvalues
    have hnn : ∀ i, 0 ≤ hPpsd.isHermitian.eigenvalues i := hPpsd.eigenvalues_nonneg
    have h1 : ‖trace P‖ = ∑ i, hPpsd.isHermitian.eigenvalues i := by
      rw [hev]
      rw [← RCLike.ofReal_sum (K := ℂ), RCLike.norm_ofReal, abs_of_nonneg (Finset.sum_nonneg fun i _ => hnn i)]
    have h2 : ‖C.det‖ = ∏ i, hPpsd.isHermitian.eigenvalues i := by
      rw [← hnorm, hdet]
      rw [← RCLike.ofReal_prod (K := ℂ)]
      exact RCLike.ofReal_re (K := ℂ) _
    rw [h1, h2]
    exact prod_le_pow_div _ hnn

end Trace


section Mahler

instance instL4404ProbCircle : IsProbabilityMeasure (volume : Measure UnitAddCircle) :=
  ⟨by simp⟩

lemma pt_continuous : Continuous pt := (fourier 1).continuous

lemma pt_coe (t : ℝ) : pt (t : UnitAddCircle) = circleMap 0 1 (2 * Real.pi * t) := by
  simp only [pt, fourier_coe_apply, circleMap]
  simp only [Int.cast_one, div_one, zero_add, Complex.ofReal_one, one_mul]
  congr 1
  push_cast
  ring

lemma aeval_eq_eval_map (P : ℤ[X]) (z : ℂ) :
    aeval z P = (P.map (Int.castRingHom ℂ)).eval z := by
  rw [aeval_def, eval₂_eq_eval_map]
  rfl

lemma measurable_log_norm_aeval (P : ℤ[X]) :
    Measurable (fun x : UnitAddCircle => Real.log ‖aeval (pt x) P‖) := by
  have : Continuous (fun x : UnitAddCircle => aeval (pt x) P) :=
    (Polynomial.continuous_aeval P).comp pt_continuous
  exact this.measurable.norm.log

lemma mahler_circle (P : ℤ[X]) (hP : P ≠ 0) :
    Integrable (fun x : UnitAddCircle => Real.log ‖aeval (pt x) P‖) ∧
      0 ≤ ∫ x : UnitAddCircle, Real.log ‖aeval (pt x) P‖ := by
  set Pc := P.map (Int.castRingHom ℂ) with hPc
  set F : UnitAddCircle → ℝ := fun x => Real.log ‖aeval (pt x) P‖ with hF
  have hFt : ∀ t : ℝ, F (t : UnitAddCircle) = Real.log ‖Pc.eval (circleMap 0 1 (2 * Real.pi * t))‖ := by
    intro t
    simp only [hF, aeval_eq_eval_map, pt_coe, hPc]
  have hpi : (0 : ℝ) < 2 * Real.pi := by positivity
  have hint : IntervalIntegrable (fun t : ℝ => F (t : UnitAddCircle)) volume 0 1 := by
    have h1 := (intervalIntegrable_mahlerMeasure (p := Pc)).comp_mul_left (c := 2 * Real.pi)
      enorm_ne_top enorm_ne_top
    rw [zero_div, div_self hpi.ne'] at h1
    simpa [hFt] using h1
  have hmeas : Measurable F := measurable_log_norm_aeval P
  refine ⟨?_, ?_⟩
  · refine ⟨hmeas.aestronglyMeasurable, ?_⟩
    have h2 := UnitAddCircle.lintegral_preimage 0 (fun x => ‖F x‖ₑ)
    rw [HasFiniteIntegral, ← h2]
    have h3 : IntegrableOn (fun t : ℝ => F (t : UnitAddCircle)) (Set.Ioc 0 (0 + 1)) volume := by
      rw [zero_add]
      exact (intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one).mp hint
    exact h3.2
  · have h4 := UnitAddCircle.intervalIntegral_preimage 0 F
    rw [zero_add] at h4
    rw [← h4]
    simp only [hFt]
    rw [intervalIntegral.integral_comp_mul_left (fun θ => Real.log ‖Pc.eval (circleMap 0 1 θ)‖)
      hpi.ne']
    have h5 : Real.circleAverage (fun z => Real.log ‖Pc.eval z‖) 0 1 =
        (2 * Real.pi)⁻¹ * ∫ θ in (0 : ℝ)..2 * Real.pi, Real.log ‖Pc.eval (circleMap 0 1 θ)‖ := by
      rw [Real.circleAverage_def, smul_eq_mul]
    have h6 : 0 ≤ Real.circleAverage (fun z => Real.log ‖Pc.eval z‖) 0 1 := by
      rw [← logMahlerMeasure_def, logMahlerMeasure_eq_log_MahlerMeasure]
      exact Real.log_nonneg (one_le_mahlerMeasure_of_ne_zero hP)
    simp only [mul_zero, smul_eq_mul]
    rw [h5] at h6
    simpa using h6

lemma pt_injective : Function.Injective pt := by
  intro x y hxy
  have h1 : (AddCircle.toCircle ((1 : ℤ) • x) : ℂ) = AddCircle.toCircle ((1 : ℤ) • y) := by
    simpa [pt, fourier_apply] using hxy
  have h2 := AddCircle.injective_toCircle (T := 1) one_ne_zero (Subtype.ext h1)
  simpa using h2

open Filter Topology in
lemma nhdsNE_circle_neBot : (𝓝[≠] (0 : UnitAddCircle)).NeBot := by
  have ht : Tendsto (fun n : ℕ => (((1 : ℝ) / ((n : ℝ) + 2) : ℝ) : UnitAddCircle)) atTop
      (𝓝[≠] (0 : UnitAddCircle)) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
    · have h0 : Tendsto (fun n : ℕ => (1 : ℝ) / ((n : ℝ) + 2)) atTop (𝓝 0) := by
        have := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
        have h2 := this.comp (tendsto_add_atTop_nat 1)
        refine h2.congr fun n => ?_
        simp only [Function.comp, Nat.cast_add, Nat.cast_one]
        ring_nf
      have hc : Continuous (fun x : ℝ => (x : UnitAddCircle)) := AddCircle.continuous_mk' _
      have h3 : (((0 : ℝ)) : UnitAddCircle) = 0 := by simp
      rw [← h3]
      exact (hc.tendsto 0).comp h0
    · filter_upwards with n
      simp only [Set.mem_compl_iff, Set.mem_singleton_iff]
      intro hz
      rw [AddCircle.coe_eq_zero_iff] at hz
      obtain ⟨m, hm⟩ := hz
      have h1 : (0 : ℝ) < 1 / ((n : ℝ) + 2) := by positivity
      have h2 : 1 / ((n : ℝ) + 2) < 1 := by
        rw [div_lt_one (by positivity)]; linarith [(Nat.cast_nonneg n : (0:ℝ) ≤ n)]
      simp only [zsmul_eq_mul, mul_one] at hm
      rw [← hm] at h1 h2
      have h3 : (0 : ℤ) < m := by exact_mod_cast h1
      have h4 : m < (1 : ℤ) := by exact_mod_cast h2
      omega
  exact ht.neBot

open Filter Topology in
lemma ae_aeval_ne_zero (P : ℤ[X]) (hP : P ≠ 0) :
    ∀ᵐ x : UnitAddCircle, aeval (pt x) P ≠ 0 := by
  have : (𝓝[≠] (0 : UnitAddCircle)).NeBot := nhdsNE_circle_neBot
  have hPc : P.map (Int.castRingHom ℂ) ≠ 0 := by
    rw [Ne, Polynomial.map_eq_zero_iff (Int.castRingHom ℂ).injective_int]
    exact hP
  have hfin : (pt ⁻¹' ((P.map (Int.castRingHom ℂ)).roots.toFinset : Set ℂ)).Finite :=
    Set.Finite.preimage pt_injective.injOn (Finset.finite_toSet _)
  have hnull : volume (pt ⁻¹' ((P.map (Int.castRingHom ℂ)).roots.toFinset : Set ℂ)) = 0 :=
    hfin.measure_zero _
  have h := measure_eq_zero_iff_ae_notMem.mp hnull
  filter_upwards [h] with x hx
  intro h0
  apply hx
  simp only [Set.mem_preimage, Finset.mem_coe, Multiset.mem_toFinset]
  rw [mem_roots hPc, IsRoot, ← aeval_eq_eval_map]
  exact h0

end Mahler

section Pointwise

/-- The truncated energy `∑_(r<N) |b_r|²`. -/
noncomputable def sq (b : ℕ → ℂ) (N : ℕ) : ℝ := ∑ r ∈ Finset.range N, ‖b r‖ ^ 2

lemma fro2_transpose {m n : Type*} [Fintype m] [Fintype n] (A : Matrix m n ℂ) :
    fro2 Aᵀ = fro2 A := by
  simp only [fro2, transpose_apply]
  rw [Finset.sum_comm]

lemma fro2_neg {m n : Type*} [Fintype m] [Fintype n] (A : Matrix m n ℂ) :
    fro2 (-A) = fro2 A := by
  simp [fro2]

lemma fro2_tri_le (b : ℕ → ℂ) (N : ℕ) : fro2 (tri b N) ≤ N * sq b N := by
  have h1 : ∀ i : Fin N, ∑ j : Fin N, ‖tri b N i j‖ ^ 2 ≤ sq b N := by
    intro i
    have h2 := tri_entry_sum (fun r => ((‖b r‖ ^ 2 : ℝ))) N i (fun _ => 1)
    simp only [mul_one] at h2
    have h3 : ∀ j : Fin N, ‖tri b N i j‖ ^ 2 = tri (fun r => ((‖b r‖ ^ 2 : ℝ))) N i j * 1 := by
      intro j
      simp only [tri, Matrix.of_apply, mul_one]
      split_ifs <;> simp
    simp only [h3, mul_one]
    rw [h2]
    unfold sq
    exact Finset.sum_le_sum_of_subset_of_nonneg
      (Finset.range_subset_range.mpr (by have := i.2; omega)) (fun _ _ _ => sq_nonneg _)
  calc fro2 (tri b N)
      = ∑ i : Fin N, ∑ j : Fin N, ‖tri b N i j‖ ^ 2 := rfl
    _ ≤ ∑ _i : Fin N, sq b N := Finset.sum_le_sum (fun i _ => h1 i)
    _ = N * sq b N := by simp

lemma fro2_replicateCol {n : Type*} [Fintype n] (a : n → ℂ) :
    fro2 (Matrix.replicateCol Unit a) = ∑ i, ‖a i‖ ^ 2 := by
  simp [fro2]

lemma fro2_replicateRow {n : Type*} [Fintype n] (a : n → ℂ) :
    fro2 (Matrix.replicateRow Unit a) = ∑ i, ‖a i‖ ^ 2 := by
  simp [fro2]

lemma sqrt_mul_le (a b s : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : 0 < s) :
    Real.sqrt a * Real.sqrt b ≤ (a / s + s * b) / 2 := by
  have h1 : Real.sqrt a * Real.sqrt b = Real.sqrt (a / s) * Real.sqrt (s * b) := by
    rw [← Real.sqrt_mul ha, ← Real.sqrt_mul (show 0 ≤ a / s by positivity)]
    congr 1
    field_simp
  rw [h1]
  have h2 := Real.sqrt_nonneg (a / s)
  have h3 := Real.sqrt_nonneg (s * b)
  have h4 := Real.sq_sqrt (show 0 ≤ a / s by positivity)
  have h5 := Real.sq_sqrt (show 0 ≤ s * b by positivity)
  nlinarith [sq_nonneg (Real.sqrt (a / s) - Real.sqrt (s * b))]

lemma norm_trace_unitary_mul_le {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m]
    (W : Matrix m m ℂ) (hW : Wᴴ * W = 1) (A : Matrix m n ℂ) (B : Matrix n m ℂ) (s : ℝ)
    (hs : 0 < s) : ‖trace (W * (A * B))‖ ≤ (fro2 A / s + s * fro2 B) / 2 := by
  rw [← Matrix.mul_assoc]
  refine (norm_trace_mul_le (W * A) B).trans ?_
  rw [fro2_mul_unitary W A hW]
  exact sqrt_mul_le _ _ s (fro2_nonneg _) (fro2_nonneg _) hs

lemma sum_fin_sq (b : ℕ → ℂ) (N : ℕ) : ∑ i : Fin N, ‖b i‖ ^ 2 = sq b N := by
  unfold sq
  exact Fin.sum_univ_eq_sum_range (fun i => ‖b i‖ ^ 2) N

/-- The pointwise nuclear-norm bound on `det D_N`. -/
lemma det_D_le (hx gx fx : ℕ → ℂ)
    (hg : ∀ t, gx t = ∑ j ∈ Finset.range (t + 1), hx j * fx (t - j)) (N : ℕ) (hN : 0 < N)
    (s : ℝ) (hs : 0 < s) :
    ‖(tri hx N * hankel fx N * (tri hx N)ᵀ).det‖ ≤
      (((fro2 (hankel gx N) / s + s * (N * sq hx N)) / 2 +
        (fro2 (hankel hx N) / s + s * (N * sq gx N)) / 2 + (sq hx N + sq gx N) / 2) / N) ^ N := by
  have : Nonempty (Fin N) := ⟨⟨0, hN⟩⟩
  rw [bilinear_identity hx fx gx hg N]
  obtain ⟨W, hW, hdet⟩ := exists_unitary_det_le
    (hankel gx N * (tri hx N)ᵀ - hankel hx N * (tri gx N)ᵀ +
      Matrix.vecMulVec (colv hx N) (colv gx N))
  rw [Fintype.card_fin] at hdet
  refine hdet.trans ?_
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
  refine pow_le_pow_left₀ (by positivity) ?_ N
  refine div_le_div_of_nonneg_right ?_ hNpos.le
  have T1 := norm_trace_unitary_mul_le W hW (hankel gx N) (tri hx N)ᵀ s hs
  have T2 := norm_trace_unitary_mul_le W hW (hankel hx N) (tri gx N)ᵀ s hs
  have T3 := norm_trace_unitary_mul_le W hW (replicateCol Unit (colv hx N))
    (replicateRow Unit (colv gx N)) 1 one_pos
  rw [fro2_transpose] at T1 T2
  rw [fro2_replicateCol, fro2_replicateRow] at T3
  simp only [colv] at T3
  rw [sum_fin_sq, sum_fin_sq] at T3
  rw [← vecMulVec_eq Unit] at T3
  have h1 := fro2_tri_le hx N
  have h2 := fro2_tri_le gx N
  have e : W * (hankel gx N * (tri hx N)ᵀ - hankel hx N * (tri gx N)ᵀ +
      Matrix.vecMulVec (colv hx N) (colv gx N)) =
      W * (hankel gx N * (tri hx N)ᵀ) - W * (hankel hx N * (tri gx N)ᵀ) +
      W * Matrix.vecMulVec (colv hx N) (colv gx N) := by
    rw [Matrix.mul_add, Matrix.mul_sub]
  rw [e, trace_add, trace_sub]
  refine (norm_add_le _ _).trans ?_
  refine (add_le_add (norm_sub_le _ _) le_rfl).trans ?_
  have h3 : s * fro2 (tri hx N) ≤ s * (N * sq hx N) := mul_le_mul_of_nonneg_left h1 hs.le
  have h4 : s * fro2 (tri gx N) ≤ s * (N * sq gx N) := mul_le_mul_of_nonneg_left h2 hs.le
  have hT3 : ‖trace (W * Matrix.vecMulVec (fun i : Fin N => hx i) (fun i : Fin N => gx i))‖ ≤
      (sq hx N / 1 + 1 * sq gx N) / 2 := T3
  linarith

end Pointwise

section Hyp

/-- The hypotheses of the circle-parameter statement. -/
structure Hyp (f : ℕ → ℤ[X]) (h g : ℕ → UnitAddCircle → ℂ) : Prop where
  hmeas : ∀ t, Measurable (h t)
  gmeas : ∀ t, Measurable (g t)
  sumfin : (∑' t, ∫⁻ x, (‖h t x‖ₑ ^ 2 + ‖g t x‖ₑ ^ 2)) ≠ ⊤
  conv : ∀ t, ∀ᵐ x : UnitAddCircle,
    g t x = ∑ j ∈ Finset.range (t + 1), h j x * aeval (pt x) (f (t - j))
  nz : ∀ᵐ x : UnitAddCircle, h 0 x ≠ 0
  logfin : ∫⁻ x, ENNReal.ofReal (-Real.log ‖h 0 x‖) ≠ ⊤

lemma l2_data {φ : UnitAddCircle → ℂ} (hm : Measurable φ) (hfin : ∫⁻ x, ‖φ x‖ₑ ^ 2 ≠ ⊤) :
    Integrable (fun x => ‖φ x‖ ^ 2) ∧
      ENNReal.ofReal (∫ x, ‖φ x‖ ^ 2) = ∫⁻ x, ‖φ x‖ₑ ^ 2 := by
  have e : ∀ x, ENNReal.ofReal (‖φ x‖ ^ 2) = ‖φ x‖ₑ ^ 2 := fun x => by
    rw [ENNReal.ofReal_pow (norm_nonneg _), ofReal_norm_eq_enorm]
  have hint : Integrable (fun x => ‖φ x‖ ^ 2) := by
    refine ⟨(hm.norm.pow_const 2).aestronglyMeasurable, ?_⟩
    unfold HasFiniteIntegral
    have : ∀ x, ‖‖φ x‖ ^ 2‖ₑ = ‖φ x‖ₑ ^ 2 := fun x => by
      rw [← e, Real.enorm_eq_ofReal (sq_nonneg _)]
    simp only [this]
    exact lt_top_iff_ne_top.mpr hfin
  refine ⟨hint, ?_⟩
  rw [ofReal_integral_eq_lintegral_ofReal hint (Filter.Eventually.of_forall fun x => sq_nonneg _)]
  exact lintegral_congr e

namespace Hyp

variable {f : ℕ → ℤ[X]} {h g : ℕ → UnitAddCircle → ℂ}

lemma fin_h (H : Hyp f h g) (t : ℕ) : ∫⁻ x, ‖h t x‖ₑ ^ 2 ≠ ⊤ := by
  have h1 : (∫⁻ x, ‖h t x‖ₑ ^ 2) ≤ ∑' t, ∫⁻ x, (‖h t x‖ₑ ^ 2 + ‖g t x‖ₑ ^ 2) := by
    refine le_trans ?_ (ENNReal.le_tsum t)
    rw [lintegral_add_left ((H.hmeas t).enorm.pow_const 2)]
    exact le_self_add
  exact ne_top_of_le_ne_top H.sumfin h1

lemma fin_g (H : Hyp f h g) (t : ℕ) : ∫⁻ x, ‖g t x‖ₑ ^ 2 ≠ ⊤ := by
  have h1 : (∫⁻ x, ‖g t x‖ₑ ^ 2) ≤ ∑' t, ∫⁻ x, (‖h t x‖ₑ ^ 2 + ‖g t x‖ₑ ^ 2) := by
    refine le_trans ?_ (ENNReal.le_tsum t)
    rw [lintegral_add_left ((H.hmeas t).enorm.pow_const 2)]
    exact le_add_self
  exact ne_top_of_le_ne_top H.sumfin h1

lemma int_h (H : Hyp f h g) (t : ℕ) : Integrable (fun x => ‖h t x‖ ^ 2) :=
  (l2_data (H.hmeas t) (H.fin_h t)).1

lemma int_g (H : Hyp f h g) (t : ℕ) : Integrable (fun x => ‖g t x‖ ^ 2) :=
  (l2_data (H.gmeas t) (H.fin_g t)).1

lemma summable_h (H : Hyp f h g) : Summable (fun t => ∫ x, ‖h t x‖ ^ 2) := by
  have h1 : (∑' t, ∫⁻ x, ‖h t x‖ₑ ^ 2) ≠ ⊤ := by
    refine ne_top_of_le_ne_top H.sumfin (ENNReal.tsum_le_tsum fun t => ?_)
    rw [lintegral_add_left ((H.hmeas t).enorm.pow_const 2)]
    exact le_self_add
  have h2 := ENNReal.summable_toReal h1
  refine h2.congr fun t => ?_
  have := (l2_data (H.hmeas t) (H.fin_h t)).2
  rw [← this, ENNReal.toReal_ofReal (integral_nonneg fun x => sq_nonneg _)]

lemma summable_g (H : Hyp f h g) : Summable (fun t => ∫ x, ‖g t x‖ ^ 2) := by
  have h1 : (∑' t, ∫⁻ x, ‖g t x‖ₑ ^ 2) ≠ ⊤ := by
    refine ne_top_of_le_ne_top H.sumfin (ENNReal.tsum_le_tsum fun t => ?_)
    rw [lintegral_add_left ((H.hmeas t).enorm.pow_const 2)]
    exact le_add_self
  have h2 := ENNReal.summable_toReal h1
  refine h2.congr fun t => ?_
  have := (l2_data (H.gmeas t) (H.fin_g t)).2
  rw [← this, ENNReal.toReal_ofReal (integral_nonneg fun x => sq_nonneg _)]

lemma integrable_log_h0 (H : Hyp f h g) : Integrable (fun x => Real.log ‖h 0 x‖) := by
  have hm : Measurable (fun x => Real.log ‖h 0 x‖) := (H.hmeas 0).norm.log
  have hpos : Integrable (fun x => max (Real.log ‖h 0 x‖) 0) := by
    refine ((H.int_h 0).add (integrable_const (1 : ℝ))).mono'
      (hm.max measurable_const).aestronglyMeasurable ?_
    filter_upwards with x
    rw [Real.norm_of_nonneg (le_max_right _ _)]
    show max (Real.log ‖h 0 x‖) 0 ≤ ‖h 0 x‖ ^ 2 + 1
    refine max_le ?_ (by positivity)
    have := Real.log_le_self (norm_nonneg (h 0 x))
    nlinarith [norm_nonneg (h 0 x), sq_nonneg (‖h 0 x‖ - 1)]
  have hneg : Integrable (fun x => max (-Real.log ‖h 0 x‖) 0) := by
    have hm2 : Measurable (fun x => max (-Real.log ‖h 0 x‖) 0) := hm.neg.max measurable_const
    rw [← lintegral_ofReal_ne_top_iff_integrable hm2.aestronglyMeasurable
      (Filter.Eventually.of_forall fun x => le_max_right _ _)]
    have : ∀ x, ENNReal.ofReal (max (-Real.log ‖h 0 x‖) 0) = ENNReal.ofReal (-Real.log ‖h 0 x‖) := by
      intro x
      rcases le_total (-Real.log ‖h 0 x‖) 0 with h1 | h1
      · rw [max_eq_right h1, ENNReal.ofReal_of_nonpos h1, ENNReal.ofReal_zero]
      · rw [max_eq_left h1]
    simp only [this]
    exact H.logfin
  have := hpos.sub hneg
  refine this.congr (Filter.Eventually.of_forall fun x => ?_)
  simp only [Pi.sub_apply]
  rcases le_total (Real.log ‖h 0 x‖) 0 with h1 | h1
  · rw [max_eq_right h1, max_eq_left (by linarith)]; ring
  · rw [max_eq_left h1, max_eq_right (by linarith)]; ring

end Hyp

end Hyp

section LogIntegral

lemma integral_le_log_integral {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] (w B : Ω → ℝ) (hw : Integrable w μ) (hB : Integrable B μ)
    (hpos : ∀ᵐ x ∂μ, 0 < B x) (hle : ∀ᵐ x ∂μ, w x ≤ Real.log (B x)) :
    0 < ∫ x, B x ∂μ ∧ ∫ x, w x ∂μ ≤ Real.log (∫ x, B x ∂μ) := by
  have hβ : 0 < ∫ x, B x ∂μ := by
    have hnn : 0 ≤ ∫ x, B x ∂μ := integral_nonneg_of_ae (hpos.mono fun x hx => hx.le)
    rcases hnn.lt_or_eq with h | h
    · exact h
    · exfalso
      have h0 := (integral_eq_zero_iff_of_nonneg_ae (hpos.mono fun x hx => hx.le) hB).mp h.symm
      obtain ⟨x, hx1, hx2⟩ := (hpos.and h0).exists
      simp only [Pi.zero_apply] at hx2
      linarith
  refine ⟨hβ, ?_⟩
  set β := ∫ x, B x ∂μ with hβdef
  have h1 : ∫ x, w x ∂μ ≤ ∫ x, (Real.log β + B x / β - 1) ∂μ := by
    refine integral_mono_ae hw ?_ ?_
    · exact ((integrable_const _).add (hB.div_const β)).sub (integrable_const _)
    · filter_upwards [hpos, hle] with x hx1 hx2
      have h2 := Real.log_le_sub_one_of_pos (show 0 < B x / β by positivity)
      rw [Real.log_div hx1.ne' hβ.ne'] at h2
      linarith
  refine h1.trans (le_of_eq ?_)
  have hi : Integrable (fun x => Real.log β + B x / β) μ :=
    (integrable_const _).add (hB.div_const β)
  rw [integral_sub hi (integrable_const _), integral_add (integrable_const _) (hB.div_const β),
    integral_div]
  simp [← hβdef, hβ.ne']

end LogIntegral

section Core

/-- The integer Hankel determinant `P_N(u) = det (f_(i+j)(u))`. -/
noncomputable def PN (f : ℕ → ℤ[X]) (N : ℕ) : ℤ[X] :=
  (Matrix.of fun i j : Fin N => f (i + j)).det

lemma aeval_PN (f : ℕ → ℤ[X]) (N : ℕ) (z : ℂ) :
    aeval z (PN f N) = (hankel (fun t => aeval z (f t)) N).det := by
  unfold PN
  rw [AlgHom.map_det]
  congr 1

lemma det_tri (b : ℕ → ℂ) (N : ℕ) : (tri b N).det = b 0 ^ N := by
  rw [Matrix.det_of_lowerTriangular (tri b N) (by
    intro i j hij
    have : ¬ ((j : ℕ) ≤ i) := by
      have := Fin.lt_def.mp (show i < j from hij)
      omega
    simp only [tri, Matrix.of_apply, this, ite_false])]
  simp [tri]

lemma det_D_eq (hx fx : ℕ → ℂ) (N : ℕ) :
    (tri hx N * hankel fx N * (tri hx N)ᵀ).det = hx 0 ^ (2 * N) * (hankel fx N).det := by
  rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_transpose, det_tri, two_mul, pow_add]
  ring

/-- The pointwise Hankel energy of a coefficient family. -/
noncomputable def hEn (φ : ℕ → UnitAddCircle → ℂ) (N : ℕ) (x : UnitAddCircle) : ℝ :=
  fro2 (hankel (fun t => φ t x) N)

/-- The pointwise truncated energy of a coefficient family. -/
noncomputable def sEn (φ : ℕ → UnitAddCircle → ℂ) (N : ℕ) (x : UnitAddCircle) : ℝ :=
  sq (fun t => φ t x) N

lemma integrable_hEn (φ : ℕ → UnitAddCircle → ℂ) (N : ℕ)
    (hint : ∀ t, Integrable (fun x => ‖φ t x‖ ^ 2)) : Integrable (hEn φ N) := by
  unfold hEn fro2 hankel
  simp only [Matrix.of_apply]
  exact integrable_finset_sum _ fun i _ => integrable_finset_sum _ fun j _ => hint _

lemma integral_hEn (φ : ℕ → UnitAddCircle → ℂ) (N : ℕ)
    (hint : ∀ t, Integrable (fun x => ‖φ t x‖ ^ 2)) :
    ∫ x, hEn φ N x = ∑ i : Fin N, ∑ j : Fin N, ∫ x, ‖φ (i + j) x‖ ^ 2 := by
  unfold hEn fro2 hankel
  simp only [Matrix.of_apply]
  rw [integral_finset_sum _ fun i _ => integrable_finset_sum _ fun j _ => hint _]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [integral_finset_sum _ fun j _ => hint _]

lemma integrable_sEn (φ : ℕ → UnitAddCircle → ℂ) (N : ℕ)
    (hint : ∀ t, Integrable (fun x => ‖φ t x‖ ^ 2)) : Integrable (sEn φ N) := by
  unfold sEn sq
  exact integrable_finset_sum _ fun i _ => hint _

lemma integral_sEn (φ : ℕ → UnitAddCircle → ℂ) (N : ℕ)
    (hint : ∀ t, Integrable (fun x => ‖φ t x‖ ^ 2)) :
    ∫ x, sEn φ N x = ∑ r ∈ Finset.range N, ∫ x, ‖φ r x‖ ^ 2 := by
  unfold sEn sq
  rw [integral_finset_sum _ fun i _ => hint _]

/-- The majorant of `|det D_N|^(1/N)`. -/
noncomputable def Bfun (h g : ℕ → UnitAddCircle → ℂ) (N : ℕ) (s : ℝ) (x : UnitAddCircle) : ℝ :=
  (1 / (2 * N * s)) * (hEn g N x + hEn h N x) +
    (s / 2 + 1 / (2 * N)) * (sEn h N x + sEn g N x)

lemma Bfun_nonneg (h g : ℕ → UnitAddCircle → ℂ) (N : ℕ) (s : ℝ) (hs : 0 < s) (x : UnitAddCircle) :
    0 ≤ Bfun h g N s x := by
  unfold Bfun hEn sEn
  have := fro2_nonneg (hankel (fun t => g t x) N)
  have := fro2_nonneg (hankel (fun t => h t x) N)
  have : 0 ≤ sq (fun t => h t x) N := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have : 0 ≤ sq (fun t => g t x) N := Finset.sum_nonneg fun _ _ => sq_nonneg _
  positivity

lemma det_le_Bfun (hx gx fx : ℕ → ℂ)
    (hg : ∀ t, gx t = ∑ j ∈ Finset.range (t + 1), hx j * fx (t - j)) (N : ℕ) (hN : 0 < N)
    (s : ℝ) (hs : 0 < s) :
    ‖(tri hx N * hankel fx N * (tri hx N)ᵀ).det‖ ≤
      ((1 / (2 * N * s)) * (fro2 (hankel gx N) + fro2 (hankel hx N)) +
        (s / 2 + 1 / (2 * N)) * (sq hx N + sq gx N)) ^ N := by
  refine (det_D_le hx gx fx hg N hN s hs).trans (le_of_eq ?_)
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
  congr 1
  field_simp
  ring

end Core

section CoreBound

variable {f : ℕ → ℤ[X]} {h g : ℕ → UnitAddCircle → ℂ}

lemma integrable_Bfun (H : Hyp f h g) (N : ℕ) (s : ℝ) : Integrable (Bfun h g N s) := by
  unfold Bfun
  exact (((integrable_hEn g N H.int_g).add (integrable_hEn h N H.int_h)).const_mul _).add
    (((integrable_sEn h N H.int_h).add (integrable_sEn g N H.int_g)).const_mul _)

lemma core_bound (H : Hyp f h g) (N : ℕ) (hN : 0 < N) (s : ℝ) (hs : 0 < s)
    (hP : PN f N ≠ 0) :
    0 < ∫ x, Bfun h g N s x ∧ 2 * ∫ x, Real.log ‖h 0 x‖ ≤ Real.log (∫ x, Bfun h g N s x) := by
  obtain ⟨hvint, hvnn⟩ := mahler_circle (PN f N) hP
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
  have hlogint := H.integrable_log_h0
  set u : UnitAddCircle → ℝ := fun x => 2 * Real.log ‖h 0 x‖ +
    (1 / (N : ℝ)) * Real.log ‖aeval (pt x) (PN f N)‖ with hu
  have huint : Integrable u := (hlogint.const_mul 2).add (hvint.const_mul _)
  have hae_conv : ∀ᵐ x : UnitAddCircle, ∀ t, g t x =
      ∑ j ∈ Finset.range (t + 1), h j x * aeval (pt x) (f (t - j)) := ae_all_iff.mpr H.conv
  have hae : ∀ᵐ x : UnitAddCircle, 0 < Bfun h g N s x ∧ u x ≤ Real.log (Bfun h g N s x) := by
    filter_upwards [hae_conv, H.nz, ae_aeval_ne_zero (PN f N) hP] with x hc hnz hPz
    have hdet := det_D_eq (fun t => h t x) (fun t => aeval (pt x) (f t)) N
    have hbd := det_le_Bfun (fun t => h t x) (fun t => g t x) (fun t => aeval (pt x) (f t))
      hc N hN s hs
    rw [hdet, ← aeval_PN] at hbd
    have hbd' : ‖h 0 x‖ ^ (2 * N) * ‖aeval (pt x) (PN f N)‖ ≤ (Bfun h g N s x) ^ N := by
      rw [norm_mul, norm_pow] at hbd
      exact hbd
    have hpos : 0 < ‖h 0 x‖ ^ (2 * N) * ‖aeval (pt x) (PN f N)‖ := by
      have := norm_pos_iff.mpr hnz
      have := norm_pos_iff.mpr hPz
      positivity
    have hBpos : 0 < Bfun h g N s x := by
      rcases (Bfun_nonneg h g N s hs x).lt_or_eq with h1 | h1
      · exact h1
      · exfalso
        rw [← h1, zero_pow hN.ne'] at hbd'
        linarith
    refine ⟨hBpos, ?_⟩
    have h2 := Real.log_le_log hpos hbd'
    rw [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow] at h2
    simp only [hu]
    push_cast at h2
    have h3 : (1 / (N : ℝ)) * (2 * (N : ℝ) * Real.log ‖h 0 x‖ + Real.log ‖aeval (pt x) (PN f N)‖) ≤
        (1 / (N : ℝ)) * ((N : ℝ) * Real.log (Bfun h g N s x)) :=
      mul_le_mul_of_nonneg_left h2 (by positivity)
    have h4 : (1 / (N : ℝ)) * ((N : ℝ) * Real.log (Bfun h g N s x)) = Real.log (Bfun h g N s x) := by
      field_simp
    have h5 : (1 / (N : ℝ)) * (2 * (N : ℝ) * Real.log ‖h 0 x‖ + Real.log ‖aeval (pt x) (PN f N)‖) =
        2 * Real.log ‖h 0 x‖ + (1 / (N : ℝ)) * Real.log ‖aeval (pt x) (PN f N)‖ := by
      field_simp
    linarith
  obtain ⟨hβ, hle⟩ := integral_le_log_integral u (Bfun h g N s) huint (integrable_Bfun H N s)
    (hae.mono fun x hx => hx.1) (hae.mono fun x hx => hx.2)
  refine ⟨hβ, ?_⟩
  have hint_u : ∫ x, u x = 2 * (∫ x, Real.log ‖h 0 x‖) +
      (1 / (N : ℝ)) * ∫ x, Real.log ‖aeval (pt x) (PN f N)‖ := by
    simp only [hu]
    rw [integral_add (hlogint.const_mul 2) (hvint.const_mul _), integral_const_mul,
      integral_const_mul]
  have : 0 ≤ (1 / (N : ℝ)) * ∫ x, Real.log ‖aeval (pt x) (PN f N)‖ := by positivity
  linarith

end CoreBound

section Limit

open Filter Topology

variable {f : ℕ → ℤ[X]} {h g : ℕ → UnitAddCircle → ℂ}

/-- The summed `L²` mass of the coefficients at index `t`. -/
noncomputable def mass (h g : ℕ → UnitAddCircle → ℂ) (t : ℕ) : ℝ :=
  (∫ x, ‖h t x‖ ^ 2) + ∫ x, ‖g t x‖ ^ 2

lemma mass_nonneg (h g : ℕ → UnitAddCircle → ℂ) (t : ℕ) : 0 ≤ mass h g t :=
  add_nonneg (integral_nonneg fun _ => sq_nonneg _) (integral_nonneg fun _ => sq_nonneg _)

lemma summable_mass (H : Hyp f h g) : Summable (mass h g) := H.summable_h.add H.summable_g

/-- The tail `∑_(k ≥ i) mass k`. -/
noncomputable def tailMass (h g : ℕ → UnitAddCircle → ℂ) (i : ℕ) : ℝ :=
  ∑' k, mass h g (k + i)

lemma tailMass_tendsto (H : Hyp f h g) : Tendsto (tailMass h g) atTop (𝓝 0) :=
  tendsto_sum_nat_add (mass h g)

lemma integral_Bfun_le (H : Hyp f h g) (N : ℕ) (hN : 0 < N) (s : ℝ) (hs : 0 < s) :
    ∫ x, Bfun h g N s x ≤ (1 / (2 * s)) *
      ((N : ℝ)⁻¹ * ∑ i ∈ Finset.range N, tailMass h g i) +
      (s / 2 + 1 / (2 * N)) * ∑' t, mass h g t := by
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
  have hA : Integrable (fun x => 1 / (2 * (N : ℝ) * s) * (hEn g N x + hEn h N x)) :=
    ((integrable_hEn g N H.int_g).add (integrable_hEn h N H.int_h)).const_mul _
  have hB : Integrable (fun x => (s / 2 + 1 / (2 * (N : ℝ))) * (sEn h N x + sEn g N x)) :=
    ((integrable_sEn h N H.int_h).add (integrable_sEn g N H.int_g)).const_mul _
  unfold Bfun
  rw [integral_add hA hB, integral_const_mul, integral_const_mul,
    integral_add (integrable_hEn g N H.int_g) (integrable_hEn h N H.int_h),
    integral_add (integrable_sEn h N H.int_h) (integrable_sEn g N H.int_g),
    integral_hEn g N H.int_g, integral_hEn h N H.int_h, integral_sEn h N H.int_h,
    integral_sEn g N H.int_g]
  have hsum := summable_mass H
  -- the Hankel sums
  have h1 : (∑ i : Fin N, ∑ j : Fin N, ∫ x, ‖g (i + j) x‖ ^ 2) +
      (∑ i : Fin N, ∑ j : Fin N, ∫ x, ‖h (i + j) x‖ ^ 2) ≤
      ∑ i ∈ Finset.range N, tailMass h g i := by
    rw [← Finset.sum_add_distrib]
    rw [← Fin.sum_univ_eq_sum_range (fun i => tailMass h g i) N]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [← Finset.sum_add_distrib]
    have : ∀ j : Fin N, (∫ x, ‖g (i + j) x‖ ^ 2) + (∫ x, ‖h (i + j) x‖ ^ 2) = mass h g (j + i) := by
      intro j
      unfold mass
      rw [add_comm (j : ℕ) (i : ℕ), add_comm]
    simp only [this]
    rw [Fin.sum_univ_eq_sum_range (fun j => mass h g (j + i)) N]
    exact Summable.sum_le_tsum (Finset.range N) (fun _ _ => mass_nonneg h g _)
      ((summable_nat_add_iff i).mpr hsum)
  have h2 : (∑ r ∈ Finset.range N, ∫ x, ‖h r x‖ ^ 2) + (∑ r ∈ Finset.range N, ∫ x, ‖g r x‖ ^ 2) ≤
      ∑' t, mass h g t := by
    rw [← Finset.sum_add_distrib]
    exact Summable.sum_le_tsum (Finset.range N) (fun _ _ => mass_nonneg h g _) hsum
  have e : 1 / (2 * (N : ℝ) * s) = 1 / (2 * s) * (N : ℝ)⁻¹ := by
    field_simp
  rw [e, mul_assoc]
  have h3 : 1 / (2 * s) * ((N : ℝ)⁻¹ * ((∑ i : Fin N, ∑ j : Fin N, ∫ x, ‖g (i + j) x‖ ^ 2) +
      ∑ i : Fin N, ∑ j : Fin N, ∫ x, ‖h (i + j) x‖ ^ 2)) ≤
      1 / (2 * s) * ((N : ℝ)⁻¹ * ∑ i ∈ Finset.range N, tailMass h g i) := by
    gcongr
  have h4 : (s / 2 + 1 / (2 * (N : ℝ))) * ((∑ r ∈ Finset.range N, ∫ x, ‖h r x‖ ^ 2) +
      (∑ r ∈ Finset.range N, ∫ x, ‖g r x‖ ^ 2)) ≤
      (s / 2 + 1 / (2 * (N : ℝ))) * ∑' t, mass h g t := by
    gcongr
  linarith

lemma eventually_PN_zero (H : Hyp f h g) : ∀ᶠ N in atTop, PN f N = 0 := by
  set L := ∫ x, Real.log ‖h 0 x‖ with hL
  set c := Real.exp (2 * L) with hc
  have hcpos : 0 < c := Real.exp_pos _
  set Q := ∑' t, mass h g t with hQ
  have hQnn : 0 ≤ Q := tsum_nonneg fun t => mass_nonneg h g t
  set s := c / (Q + 1) with hs
  have hspos : 0 < s := by positivity
  set E : ℕ → ℝ := fun N => (1 / (2 * s)) * ((N : ℝ)⁻¹ * ∑ i ∈ Finset.range N, tailMass h g i) +
    (s / 2 + 1 / (2 * (N : ℝ))) * Q with hE
  have hces := (tailMass_tendsto H).cesaro
  have hinv : Tendsto (fun N : ℕ => 1 / (2 * (N : ℝ))) atTop (𝓝 0) := by
    refine (tendsto_const_div_atTop_nhds_zero_nat (1 / 2 : ℝ)).congr fun N => ?_
    rcases eq_or_ne (N : ℝ) 0 with h0 | h0
    · simp [h0]
    · field_simp
  have hlim : Tendsto E atTop (𝓝 ((1 / (2 * s)) * 0 + (s / 2 + 0) * Q)) :=
    (hces.const_mul _).add ((tendsto_const_nhds.add hinv).mul_const _)
  have hlt : (1 / (2 * s)) * 0 + (s / 2 + 0) * Q < c := by
    have : s * Q < c := by
      rw [hs, div_mul_eq_mul_div, div_lt_iff₀ (by positivity)]
      nlinarith
    linarith
  filter_upwards [hlim.eventually_lt_const hlt, eventually_ge_atTop 1] with N hN1 hN2
  by_contra hP
  have hNpos : 0 < N := hN2
  obtain ⟨hβ, hcore⟩ := core_bound H N hNpos s hspos hP
  have hle := integral_Bfun_le H N hNpos s hspos
  have h1 : Real.log (∫ x, Bfun h g N s x) ≤ Real.log (E N) := Real.log_le_log hβ hle
  have h2 : Real.log (E N) < Real.log c := Real.log_lt_log (hβ.trans_le hle) hN1
  have h3 : Real.log c = 2 * L := by rw [hc, Real.log_exp]
  linarith

end Limit

section Part1

open Filter

/-- `ratImage` as a ring homomorphism. -/
noncomputable def ratHom : ℤ[X] →+* RatFunc ℚ :=
  (algebraMap ℚ[X] (RatFunc ℚ)).comp (Polynomial.mapRingHom (Int.castRingHom ℚ))

lemma ratHom_apply (p : ℤ[X]) : ratHom p = ratImage p := rfl

/-- Kronecker's criterion for integer polynomial series: if all large integer Hankel
determinants vanish, the series is rational over `ℚ(u)`. -/
lemma inQuotientField_of_PN_zero (f : ℕ → ℤ[X]) (N0 : ℕ) (hz : ∀ N, N0 ≤ N → PN f N = 0) :
    InQuotientField f := by
  have hdet : ∀ N, N0 ≤ N → (hankel (fun t => ratImage (f t)) N).det = 0 := by
    intro N hN
    have h1 := RingHom.map_det ratHom (Matrix.of fun i j : Fin N => f (i + j))
    have h2 : ratHom.mapMatrix (Matrix.of fun i j : Fin N => f (i + j)) =
        hankel (fun t => ratImage (f t)) N := by
      ext i j
      simp [hankel, ratHom_apply]
    rw [h2] at h1
    rw [← h1]
    have : (Matrix.of fun i j : Fin N => f (i + j)).det = 0 := hz N hN
    rw [this, map_zero]
  obtain ⟨r, q, hq⟩ := exists_recurrence (fun t => ratImage (f t)) N0 hdet
  exact rational_of_recurrence _ r q hq

theorem part_one (f : ℕ → ℤ[X]) (h g : ℕ → UnitAddCircle → ℂ) (H : Hyp f h g) :
    InQuotientField f := by
  obtain ⟨N0, hN0⟩ := eventually_atTop.mp (eventually_PN_zero H)
  exact inQuotientField_of_PN_zero f N0 hN0

end Part1

section PowerSeries

open Filter Topology

lemma bound_of_summable_ball (a : ℕ → ℂ)
    (ha : ∀ z : ℂ, ‖z‖ < 1 → Summable (fun n => a n * z ^ n)) (r : ℝ) (hr0 : 0 ≤ r) (hr : r < 1) :
    ∃ C : ℝ, ∀ n, ‖a n‖ * r ^ n ≤ C := by
  have h1 := (ha (r : ℂ) (by rw [Complex.norm_real, Real.norm_of_nonneg hr0]; exact hr))
  have h2 := h1.tendsto_atTop_zero
  obtain ⟨C, hC⟩ := h2.norm.bddAbove_range
  refine ⟨C, fun n => ?_⟩
  have := hC ⟨n, rfl⟩
  simpa [norm_mul, norm_pow, Complex.norm_real, Real.norm_of_nonneg hr0] using this

lemma summable_norm_of_summable_ball (a : ℕ → ℂ)
    (ha : ∀ z : ℂ, ‖z‖ < 1 → Summable (fun n => a n * z ^ n)) (z : ℂ) (hz : ‖z‖ < 1) :
    Summable (fun n => ‖a n * z ^ n‖) := by
  set r := (‖z‖ + 1) / 2 with hr
  have hr0 : 0 ≤ r := by positivity
  have hrlt : r < 1 := by linarith
  have hzr : ‖z‖ < r := by linarith
  obtain ⟨C, hC⟩ := bound_of_summable_ball a ha r hr0 hrlt
  have hrpos : 0 < r := lt_of_le_of_lt (norm_nonneg z) hzr
  have hq : ‖z‖ / r < 1 := (div_lt_one hrpos).mpr hzr
  refine Summable.of_nonneg_of_le (fun n => norm_nonneg _) (fun n => ?_)
    ((summable_geometric_of_lt_one (by positivity) hq).mul_left C)
  rw [norm_mul, norm_pow, div_pow]
  have h3 := hC n
  have h4 : ‖a n‖ * ‖z‖ ^ n = (‖a n‖ * r ^ n) * (‖z‖ ^ n / r ^ n) := by
    field_simp
  rw [h4]
  exact mul_le_mul_of_nonneg_right h3 (div_nonneg (by positivity) (pow_nonneg hr0 n))

lemma coeff_unique (d : ℕ → ℂ) (h : ∀ z : ℂ, ‖z‖ < 1 → HasSum (fun n => d n * z ^ n) 0) :
    ∀ n, d n = 0 := by
  set p : FormalMultilinearSeries ℂ ℂ ℂ := FormalMultilinearSeries.ofScalars ℂ d with hp
  have hrad : (1 : ENNReal) ≤ p.radius := by
    refine ENNReal.le_of_forall_nnreal_lt fun r hr => ?_
    have hr1 : (r : ℝ) < 1 := by exact_mod_cast hr
    obtain ⟨C, hC⟩ := bound_of_summable_ball d (fun z hz => (h z hz).summable) r r.2 hr1
    refine p.le_radius_of_bound C fun n => ?_
    rw [hp, FormalMultilinearSeries.ofScalars_norm]
    exact hC n
  have hps : HasFPowerSeriesOnBall (fun _ : ℂ => (0 : ℂ)) p 0 1 := by
    refine ⟨hrad, one_pos, ?_⟩
    intro y hy
    rw [Metric.mem_eball, edist_zero_right, enorm_eq_nnnorm, ENNReal.coe_lt_one_iff] at hy
    have hy' : ‖y‖ < 1 := by exact_mod_cast hy
    simpa [hp, FormalMultilinearSeries.ofScalars_apply_eq, mul_comm] using h y hy'
  have := hps.hasFPowerSeriesAt.eq_zero
  intro n
  have h2 := congrArg (fun q : FormalMultilinearSeries ℂ ℂ ℂ => ‖q n‖) this
  simp only [hp, FormalMultilinearSeries.ofScalars_norm, Pi.zero_apply, norm_zero] at h2
  simpa using h2

end PowerSeries

section Boundary

open MeasureTheory Filter Topology AddCircle

lemma volume_eq_haar : (volume : Measure UnitAddCircle) = haarAddCircle := by
  rw [AddCircle.volume_eq_smul_haarAddCircle]
  simp

/-- The coefficient sequence on `ℤ` supported on the nonnegative integers. -/
def extZ (a : ℕ → ℂ) (m : ℤ) : ℂ := if 0 ≤ m then a m.toNat else 0

lemma memℓp_extZ (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) :
    Memℓp (extZ a) 2 := by
  refine memℓp_gen ?_
  simp only [ENNReal.toReal_ofNat, Real.rpow_two]
  rw [summable_int_iff_summable_nat_and_neg]
  refine ⟨?_, ?_⟩
  · refine ha.congr fun n => ?_
    simp [extZ]
  · refine summable_of_ne_finset_zero (s := {0}) fun n hn => ?_
    have : (n : ℕ) ≠ 0 := by simpa using hn
    simp [extZ, this]

/-- The `L²` boundary function with Fourier coefficients `a`. -/
noncomputable def bdLp (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) :
    Lp ℂ 2 (haarAddCircle : Measure UnitAddCircle) :=
  (fourierBasis (T := 1)).repr.symm ⟨extZ a, memℓp_extZ a ha⟩

lemma fourierCoeff_bdLp (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) (m : ℤ) :
    fourierCoeff (bdLp a ha : UnitAddCircle → ℂ) m = extZ a m := by
  rw [← fourierBasis_repr]
  simp [bdLp]

lemma bd_measurable (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) :
    Measurable (bdLp a ha : UnitAddCircle → ℂ) :=
  (Lp.stronglyMeasurable (bdLp a ha)).measurable

lemma bd_memLp (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) :
    MemLp (bdLp a ha : UnitAddCircle → ℂ) 2 (volume : Measure UnitAddCircle) := by
  rw [volume_eq_haar]
  exact Lp.memLp _

lemma bd_integrable_sq (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) :
    Integrable (fun x => ‖(bdLp a ha : UnitAddCircle → ℂ) x‖ ^ 2) :=
  (memLp_two_iff_integrable_sq_norm (bd_measurable a ha).aestronglyMeasurable).mp (bd_memLp a ha)

lemma bd_parseval (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) :
    ∫ x, ‖(bdLp a ha : UnitAddCircle → ℂ) x‖ ^ 2 = ∑' n, ‖a n‖ ^ 2 := by
  have h1 := tsum_sq_fourierCoeff (bdLp a ha)
  rw [volume_eq_haar, ← h1]
  simp only [fourierCoeff_bdLp]
  have : ∑' m : ℤ, ‖extZ a m‖ ^ 2 = ∑' n : ℕ, ‖extZ a (n : ℤ)‖ ^ 2 := by
    refine (Function.Injective.tsum_eq (g := ((↑) : ℕ → ℤ)) Nat.cast_injective ?_).symm
    intro m hm
    by_contra hmem
    apply hm
    have : m < 0 := by
      by_contra h0
      exact hmem ⟨m.toNat, by omega⟩
    simp [extZ, not_le.mpr this]
  rw [this]
  simp [extZ]

lemma bd_lintegral (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) :
    ∫⁻ x, ‖(bdLp a ha : UnitAddCircle → ℂ) x‖ₑ ^ 2 = ENNReal.ofReal (∑' n, ‖a n‖ ^ 2) := by
  rw [← bd_parseval a ha,
    ofReal_integral_eq_lintegral_ofReal (bd_integrable_sq a ha)
      (Filter.Eventually.of_forall fun x => sq_nonneg _)]
  refine lintegral_congr fun x => ?_
  rw [ENNReal.ofReal_pow (norm_nonneg _), ofReal_norm_eq_enorm]

end Boundary

section Slices

open Filter Topology

/-- The `n`-th slice `∑_m c_(m,n) u^m` of a bivariate coefficient array. -/
noncomputable def slice (c : ℕ × ℕ → ℂ) (n : ℕ) (u : ℂ) : ℂ := ∑' m, c (m, n) * u ^ m

lemma half_mem_ball : ‖(1 / 2 : ℂ)‖ < 1 := by
  rw [norm_div]; norm_num

lemma slice_hasSum (c : ℕ × ℕ → ℂ) (X : ℂ → ℂ → ℂ)
    (hX : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun p : ℕ × ℕ => c p * u ^ p.1 * s ^ p.2) (X u s))
    (u : ℂ) (hu : u ∈ Metric.ball (0 : ℂ) 1) :
    (∀ n, HasSum (fun m => c (m, n) * u ^ m) (slice c n u)) ∧
      ∀ s ∈ Metric.ball (0 : ℂ) 1, HasSum (fun n => slice c n u * s ^ n) (X u s) := by
  have hhalf : (1 / 2 : ℂ) ∈ Metric.ball (0 : ℂ) 1 := by
    rw [mem_ball_zero_iff]; exact half_mem_ball
  have hswap : ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun q : ℕ × ℕ => c (q.2, q.1) * u ^ q.2 * s ^ q.1) (X u s) := by
    intro s hs
    exact ((Equiv.prodComm ℕ ℕ).hasSum_iff (f := fun p : ℕ × ℕ => c p * u ^ p.1 * s ^ p.2)).mpr
      (hX u hu s hs)
  have hsl : ∀ n, Summable (fun m => c (m, n) * u ^ m) := by
    intro n
    have h1 := (hswap (1 / 2) hhalf).summable.prod_factor n
    have h2 := h1.mul_right (((1 : ℂ) / 2) ^ n)⁻¹
    refine h2.congr fun m => ?_
    have : (((1 : ℂ) / 2) ^ n) ≠ 0 := pow_ne_zero n (by norm_num)
    field_simp
  have hs1 : ∀ n, HasSum (fun m => c (m, n) * u ^ m) (slice c n u) := fun n => (hsl n).hasSum
  refine ⟨hs1, fun s hs => ?_⟩
  refine (hswap s hs).prod_fiberwise (fun n => ?_)
  simpa [mul_assoc, mul_comm, mul_left_comm] using (hs1 n).mul_right (s ^ n)

/-- Convolution identity of the slices at a fixed `u`. -/
lemma slice_conv (f : ℕ → ℤ[X]) (F h : ℂ → ℂ → ℂ) (ch cg : ℕ × ℕ → ℂ)
    (hF : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun t => aeval u (f t) * s ^ t) (F u s))
    (hh : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun p : ℕ × ℕ => ch p * u ^ p.1 * s ^ p.2) (h u s))
    (hg : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun p : ℕ × ℕ => cg p * u ^ p.1 * s ^ p.2) (h u s * F u s))
    (u : ℂ) (hu : u ∈ Metric.ball (0 : ℂ) 1) (t : ℕ) :
    slice cg t u = ∑ j ∈ Finset.range (t + 1), slice ch j u * aeval u (f (t - j)) := by
  have hball : ∀ s : ℂ, s ∈ Metric.ball (0 : ℂ) 1 ↔ ‖s‖ < 1 := fun s => mem_ball_zero_iff
  have hA := (slice_hasSum ch h hh u hu).2
  have hG := (slice_hasSum cg (fun u s => h u s * F u s) hg u hu).2
  have hB := hF u hu
  have hsA : ∀ z : ℂ, ‖z‖ < 1 → Summable (fun n => slice ch n u * z ^ n) :=
    fun z hz => (hA z ((hball z).mpr hz)).summable
  have hsB : ∀ z : ℂ, ‖z‖ < 1 → Summable (fun n => aeval u (f n) * z ^ n) :=
    fun z hz => (hB z ((hball z).mpr hz)).summable
  have hprod : ∀ s : ℂ, ‖s‖ < 1 → HasSum (fun t => (∑ j ∈ Finset.range (t + 1),
      slice ch j u * aeval u (f (t - j))) * s ^ t) (h u s * F u s) := by
    intro s hs
    have h1 := summable_norm_of_summable_ball _ hsA s hs
    have h2 := summable_norm_of_summable_ball _ hsB s hs
    have h3 := tsum_mul_tsum_eq_tsum_sum_range_of_summable_norm h1 h2
    have h4 := summable_norm_sum_mul_range_of_summable_norm h1 h2
    have e1 : ∑' n, slice ch n u * s ^ n = h u s := (hA s ((hball s).mpr hs)).tsum_eq
    have e2 : ∑' n, aeval u (f n) * s ^ n = F u s := (hB s ((hball s).mpr hs)).tsum_eq
    rw [e1, e2] at h3
    have h5 : ∀ t, ∑ k ∈ Finset.range (t + 1), (slice ch k u * s ^ k) *
        (aeval u (f (t - k)) * s ^ (t - k)) =
        (∑ j ∈ Finset.range (t + 1), slice ch j u * aeval u (f (t - j))) * s ^ t := by
      intro t
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun k hk => ?_
      rw [Finset.mem_range] at hk
      have : s ^ t = s ^ k * s ^ (t - k) := by rw [← pow_add]; congr 1; omega
      rw [this]; ring
    simp only [h5] at h3 h4
    rw [h3]
    exact h4.of_norm.hasSum
  have hd : ∀ z : ℂ, ‖z‖ < 1 → HasSum (fun n => (slice cg n u - ∑ j ∈ Finset.range (n + 1),
      slice ch j u * aeval u (f (n - j))) * z ^ n) 0 := by
    intro z hz
    have := (hG z ((hball z).mpr hz)).sub (hprod z hz)
    simpa [sub_mul] using this
  exact sub_eq_zero.mp (coeff_unique _ hd t)

end Slices

section CoeffConv

open Filter Topology

/-- The coefficients (over `ℤ`) of `p(u) * ∑ c_m u^m`. -/
noncomputable def shiftConv (c : ℕ → ℂ) (p : ℤ[X]) (m : ℤ) : ℂ :=
  ∑ l ∈ Finset.range (p.natDegree + 1), (p.coeff l : ℂ) * extZ c (m - l)

lemma hasSum_shift (c : ℕ → ℂ) (u S : ℂ) (hc : HasSum (fun m => c m * u ^ m) S) (l : ℕ) :
    HasSum (fun m : ℕ => extZ c ((m : ℤ) - l) * u ^ m) (u ^ l * S) := by
  have h1 : ∀ i ∈ Finset.range l, extZ c ((i : ℤ) - l) * u ^ i = 0 := by
    intro i hi
    rw [Finset.mem_range] at hi
    have : ¬ (0 ≤ (i : ℤ) - l) := by omega
    simp only [extZ, this, ite_false, zero_mul]
  have h3 : HasSum (fun n : ℕ => extZ c (((n + l : ℕ) : ℤ) - l) * u ^ (n + l)) (u ^ l * S) := by
    have h2 := hc.mul_left (u ^ l)
    refine h2.congr_fun fun n => ?_
    simp only [extZ]
    have : (0 : ℤ) ≤ ((n + l : ℕ) : ℤ) - l := by omega
    rw [if_pos this]
    have h4 : (((n + l : ℕ) : ℤ) - l).toNat = n := by omega
    rw [h4, pow_add]; ring
  have := (hasSum_nat_add_iff (f := fun m : ℕ => extZ c ((m : ℤ) - l) * u ^ m) l).mp h3
  rwa [Finset.sum_eq_zero h1, add_zero] at this

lemma hasSum_shiftConv (c : ℕ → ℂ) (p : ℤ[X]) (u S : ℂ) (hc : HasSum (fun m => c m * u ^ m) S) :
    HasSum (fun m : ℕ => shiftConv c p m * u ^ m) (S * aeval u p) := by
  rw [aeval_eq_sum_range]
  have h1 : ∀ l ∈ Finset.range (p.natDegree + 1),
      HasSum (fun m : ℕ => (p.coeff l : ℂ) * extZ c ((m : ℤ) - l) * u ^ m)
        ((p.coeff l : ℂ) * (u ^ l * S)) := by
    intro l _
    have := (hasSum_shift c u S hc l).mul_left (p.coeff l : ℂ)
    simpa [mul_assoc] using this
  have h2 := hasSum_sum h1
  convert h2 using 1
  · ext m
    simp only [shiftConv, Finset.sum_mul]
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun l _ => ?_
    simp [zsmul_eq_mul]
    ring

/-- The coefficient identity behind `g_t = ∑_j h_j f_(t-j)`. -/
lemma coeff_conv (f : ℕ → ℤ[X]) (F h : ℂ → ℂ → ℂ) (ch cg : ℕ × ℕ → ℂ)
    (hF : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun t => aeval u (f t) * s ^ t) (F u s))
    (hh : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun p : ℕ × ℕ => ch p * u ^ p.1 * s ^ p.2) (h u s))
    (hg : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun p : ℕ × ℕ => cg p * u ^ p.1 * s ^ p.2) (h u s * F u s))
    (t m : ℕ) :
    cg (m, t) = ∑ j ∈ Finset.range (t + 1), shiftConv (fun k => ch (k, j)) (f (t - j)) m := by
  have hd : ∀ z : ℂ, ‖z‖ < 1 → HasSum (fun n : ℕ => (cg (n, t) -
      ∑ j ∈ Finset.range (t + 1), shiftConv (fun k => ch (k, j)) (f (t - j)) n) * z ^ n) 0 := by
    intro z hz
    have hzb : z ∈ Metric.ball (0 : ℂ) 1 := mem_ball_zero_iff.mpr hz
    have h1 := (slice_hasSum cg (fun u s => h u s * F u s) hg z hzb).1 t
    have h2 : HasSum (fun n : ℕ => (∑ j ∈ Finset.range (t + 1),
        shiftConv (fun k => ch (k, j)) (f (t - j)) n) * z ^ n)
        (∑ j ∈ Finset.range (t + 1), slice ch j z * aeval z (f (t - j))) := by
      have := hasSum_sum (s := Finset.range (t + 1)) (fun j _ =>
        hasSum_shiftConv (fun k => ch (k, j)) (f (t - j)) z (slice ch j z)
          ((slice_hasSum ch h hh z hzb).1 j))
      simpa [Finset.sum_mul] using this
    rw [← slice_conv f F h ch cg hF hh hg z hzb t] at h2
    have := h1.sub h2
    simpa [sub_mul] using this
  have := coeff_unique _ hd m
  exact sub_eq_zero.mp this

end CoeffConv

section FourierMul

open MeasureTheory Filter Topology AddCircle

lemma pt_norm (x : UnitAddCircle) : ‖pt x‖ = 1 := by
  simp only [pt, fourier_apply]
  exact Circle.norm_coe _

lemma pt_pow (x : UnitAddCircle) (l : ℕ) : pt x ^ l = fourier (l : ℤ) x := by
  induction l with
  | zero => simp [fourier_zero]
  | succ l ih =>
    rw [pow_succ, ih]
    have : ((l + 1 : ℕ) : ℤ) = (l : ℤ) + 1 := by push_cast; ring
    rw [this, fourier_add]
    simp [pt]

lemma norm_aeval_pt_le (p : ℤ[X]) (x : UnitAddCircle) :
    ‖aeval (pt x) p‖ ≤ ∑ l ∈ Finset.range (p.natDegree + 1), ‖(p.coeff l : ℂ)‖ := by
  rw [aeval_eq_sum_range]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun l _ => ?_)
  rw [zsmul_eq_mul, norm_mul, norm_pow, pt_norm, one_pow, mul_one]

lemma ae_of_fourierCoeff_eq {φ₁ φ₂ : UnitAddCircle → ℂ}
    (h₁ : MemLp φ₁ 2 (haarAddCircle : Measure UnitAddCircle))
    (h₂ : MemLp φ₂ 2 (haarAddCircle : Measure UnitAddCircle))
    (h : ∀ m, fourierCoeff φ₁ m = fourierCoeff φ₂ m) :
    φ₁ =ᵐ[(haarAddCircle : Measure UnitAddCircle)] φ₂ := by
  have e1 : (fourierBasis (T := 1)).repr (h₁.toLp φ₁) = (fourierBasis (T := 1)).repr (h₂.toLp φ₂) := by
    ext m
    rw [fourierBasis_repr, fourierBasis_repr]
    rw [fourierCoeff_congr_ae (MemLp.coeFn_toLp h₁), fourierCoeff_congr_ae (MemLp.coeFn_toLp h₂)]
    exact h m
  have e2 := (fourierBasis (T := 1)).repr.injective e1
  have := MemLp.coeFn_toLp h₁
  filter_upwards [MemLp.coeFn_toLp h₁, MemLp.coeFn_toLp h₂] with x hx1 hx2
  rw [← hx1, ← hx2, e2]

lemma continuous_aeval_pt (p : ℤ[X]) : Continuous (fun x : UnitAddCircle => aeval (pt x) p) :=
  (Polynomial.continuous_aeval p).comp pt_continuous

lemma integrable_aeval_mul {φ : UnitAddCircle → ℂ}
    (hφ : Integrable φ (haarAddCircle : Measure UnitAddCircle)) (p : ℤ[X]) :
    Integrable (fun x => aeval (pt x) p * φ x) (haarAddCircle : Measure UnitAddCircle) :=
  hφ.bdd_mul (continuous_aeval_pt p).aestronglyMeasurable
    (Filter.Eventually.of_forall fun x => norm_aeval_pt_le p x)

lemma fourierCoeff_aeval_mul {φ : UnitAddCircle → ℂ}
    (hφ : Integrable φ (haarAddCircle : Measure UnitAddCircle)) (p : ℤ[X]) (m : ℤ) :
    fourierCoeff (fun x => aeval (pt x) p * φ x) m =
      ∑ l ∈ Finset.range (p.natDegree + 1), (p.coeff l : ℂ) * fourierCoeff φ (m - l) := by
  unfold fourierCoeff
  have h1 : ∀ x : UnitAddCircle, fourier (-m) x • (aeval (pt x) p * φ x) =
      ∑ l ∈ Finset.range (p.natDegree + 1), (p.coeff l : ℂ) *
        (fourier (-(m - l)) x • φ x) := by
    intro x
    rw [aeval_eq_sum_range, Finset.sum_mul, Finset.smul_sum]
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [pt_pow, zsmul_eq_mul, smul_eq_mul, smul_eq_mul]
    have : fourier (-(m - l)) x = fourier (-m) x * fourier (l : ℤ) x := by
      rw [← fourier_add]; congr 1; ring
    rw [this]; ring
  simp only [h1]
  have hint : ∀ l ∈ Finset.range (p.natDegree + 1), Integrable
      (fun t : UnitAddCircle => (p.coeff l : ℂ) * (fourier (-(m - l)) t • φ t))
      (haarAddCircle : Measure UnitAddCircle) :=
    fun l _ => (hφ.fourier_smul (-(m - l))).const_mul _
  rw [integral_finsetSum _ hint]
  refine Finset.sum_congr rfl fun l _ => ?_
  rw [integral_const_mul]

end FourierMul

section ConvAE

open MeasureTheory Filter Topology AddCircle

lemma col_sq_summable (c : ℕ × ℕ → ℂ) (hc : Summable (fun p => ‖c p‖ ^ 2)) (n : ℕ) :
    Summable (fun m => ‖c (m, n)‖ ^ 2) :=
  hc.comp_injective (i := fun m : ℕ => (m, n)) (fun a b hab => by simpa using hab)

/-- The boundary function of the `n`-th column of a coefficient array. -/
noncomputable def bdCol (c : ℕ × ℕ → ℂ) (hc : Summable (fun p => ‖c p‖ ^ 2)) (n : ℕ) :
    UnitAddCircle → ℂ :=
  bdLp (fun m => c (m, n)) (col_sq_summable c hc n)

lemma bdCol_measurable (c : ℕ × ℕ → ℂ) (hc : Summable (fun p => ‖c p‖ ^ 2)) (n : ℕ) :
    Measurable (bdCol c hc n) := bd_measurable _ _

lemma bdCol_memLp (c : ℕ × ℕ → ℂ) (hc : Summable (fun p => ‖c p‖ ^ 2)) (n : ℕ) :
    MemLp (bdCol c hc n) 2 (haarAddCircle : Measure UnitAddCircle) := by
  have := bd_memLp (fun m => c (m, n)) (col_sq_summable c hc n)
  rwa [volume_eq_haar] at this

lemma conv_ae (f : ℕ → ℤ[X]) (F h : ℂ → ℂ → ℂ) (ch cg : ℕ × ℕ → ℂ)
    (hch : Summable (fun p => ‖ch p‖ ^ 2)) (hcg : Summable (fun p => ‖cg p‖ ^ 2))
    (hF : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun t => aeval u (f t) * s ^ t) (F u s))
    (hh : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun p : ℕ × ℕ => ch p * u ^ p.1 * s ^ p.2) (h u s))
    (hg : ∀ u ∈ Metric.ball (0 : ℂ) 1, ∀ s ∈ Metric.ball (0 : ℂ) 1,
      HasSum (fun p : ℕ × ℕ => cg p * u ^ p.1 * s ^ p.2) (h u s * F u s)) (t : ℕ) :
    ∀ᵐ x : UnitAddCircle, bdCol cg hcg t x =
      ∑ j ∈ Finset.range (t + 1), bdCol ch hch j x * aeval (pt x) (f (t - j)) := by
  set R : UnitAddCircle → ℂ := fun x => ∑ j ∈ Finset.range (t + 1),
    bdCol ch hch j x * aeval (pt x) (f (t - j)) with hR
  have hterm : ∀ j, MemLp (fun x => aeval (pt x) (f (t - j)) * bdCol ch hch j x) 2
      (haarAddCircle : Measure UnitAddCircle) := by
    intro j
    refine MemLp.of_le_mul (c := ∑ l ∈ Finset.range ((f (t - j)).natDegree + 1),
      ‖((f (t - j)).coeff l : ℂ)‖) (bdCol_memLp ch hch j)
      ((continuous_aeval_pt _).aestronglyMeasurable.mul
        (bdCol_measurable ch hch j).aestronglyMeasurable) ?_
    filter_upwards with x
    rw [norm_mul]
    exact mul_le_mul_of_nonneg_right (norm_aeval_pt_le _ x) (norm_nonneg _)
  have hR2 : MemLp R 2 (haarAddCircle : Measure UnitAddCircle) := by
    have := memLp_finsetSum' (Finset.range (t + 1)) (fun j _ => hterm j)
    refine this.ae_eq (Filter.Eventually.of_forall fun x => ?_)
    simp only [hR, Finset.sum_apply]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  have hint : ∀ j, Integrable (bdCol ch hch j) (haarAddCircle : Measure UnitAddCircle) :=
    fun j => (bdCol_memLp ch hch j).integrable one_le_two
  have hcoef : ∀ m : ℤ, fourierCoeff (bdCol cg hcg t) m = fourierCoeff R m := by
    intro m
    have e1 : fourierCoeff (bdCol cg hcg t) m = extZ (fun k => cg (k, t)) m :=
      fourierCoeff_bdLp _ (col_sq_summable cg hcg t) m
    have e2 : R = ∑ j ∈ Finset.range (t + 1),
        (fun x => aeval (pt x) (f (t - j)) * bdCol ch hch j x) := by
      ext x
      simp only [hR, Finset.sum_apply]
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
    rw [e1, e2, fourierCoeff.sum _ _ (fun j _ => integrable_aeval_mul (hint j) _)]
    simp only [Finset.sum_apply]
    have e3 : ∀ j, fourierCoeff (fun x => aeval (pt x) (f (t - j)) * bdCol ch hch j x) m =
        shiftConv (fun k => ch (k, j)) (f (t - j)) m := by
      intro j
      rw [fourierCoeff_aeval_mul (hint j)]
      unfold shiftConv
      refine Finset.sum_congr rfl fun l _ => ?_
      rw [bdCol, fourierCoeff_bdLp]
    simp only [e3]
    by_cases hm : 0 ≤ m
    · have := coeff_conv f F h ch cg hF hh hg t m.toNat
      simp only [extZ, if_pos hm]
      rw [this]
      refine Finset.sum_congr rfl fun j _ => ?_
      simp [hm]
    · have : ∀ j, shiftConv (fun k => ch (k, j)) (f (t - j)) m = 0 := by
        intro j
        unfold shiftConv
        refine Finset.sum_eq_zero fun l _ => ?_
        have : ¬ (0 ≤ m - l) := by omega
        simp only [extZ, this, ite_false, mul_zero]
      simp [extZ, hm, this]
  have := ae_of_fourierCoeff_eq (bdCol_memLp cg hcg t) hR2 hcoef
  rwa [← volume_eq_haar] at this

end ConvAE

section Truncation

open MeasureTheory Filter Topology AddCircle

/-- The truncation of a sequence to indices `< K`. -/
def truncSeq (a : ℕ → ℂ) (K : ℕ) (m : ℕ) : ℂ := if m < K then a m else 0

/-- The tail of a sequence at indices `≥ K`. -/
def tailSeq (a : ℕ → ℂ) (K : ℕ) (m : ℕ) : ℂ := if m < K then 0 else a m

lemma summable_truncSeq (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) (K : ℕ) :
    Summable (fun m => ‖truncSeq a K m‖ ^ 2) := by
  refine Summable.of_nonneg_of_le (fun _ => sq_nonneg _) (fun m => ?_) ha
  unfold truncSeq; split_ifs <;> simp

lemma summable_tailSeq (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) (K : ℕ) :
    Summable (fun m => ‖tailSeq a K m‖ ^ 2) := by
  refine Summable.of_nonneg_of_le (fun _ => sq_nonneg _) (fun m => ?_) ha
  unfold tailSeq; split_ifs <;> simp

/-- The partial sum `∑_(l<K) a_l u^l` as a function on the circle. -/
noncomputable def partialSum (a : ℕ → ℂ) (K : ℕ) (x : UnitAddCircle) : ℂ :=
  ∑ l ∈ Finset.range K, a l * pt x ^ l

lemma partialSum_continuous (a : ℕ → ℂ) (K : ℕ) : Continuous (partialSum a K) := by
  unfold partialSum
  exact continuous_finset_sum _ fun l _ => continuous_const.mul (pt_continuous.pow l)

lemma partialSum_integrable (a : ℕ → ℂ) (K : ℕ) :
    Integrable (partialSum a K) (haarAddCircle : Measure UnitAddCircle) :=
  (partialSum_continuous a K).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

lemma fourierCoeff_partialSum (a : ℕ → ℂ) (K : ℕ) (m : ℤ) :
    fourierCoeff (partialSum a K) m = extZ (truncSeq a K) m := by
  have h1 : partialSum a K = ∑ l ∈ Finset.range K, (fun x => a l * fourier (l : ℤ) x) := by
    ext x
    simp only [partialSum, Finset.sum_apply, pt_pow]
  have hint : ∀ l ∈ Finset.range K, Integrable (fun x : UnitAddCircle => a l * fourier (l : ℤ) x)
      (haarAddCircle : Measure UnitAddCircle) := by
    intro l _
    exact (Continuous.integrable_of_hasCompactSupport
      (continuous_const.mul (fourier (l : ℤ)).continuous : Continuous fun x : UnitAddCircle => a l * fourier (l : ℤ) x)
      (HasCompactSupport.of_compactSpace _))
  rw [h1, fourierCoeff.sum _ _ hint]
  simp only [Finset.sum_apply, fourierCoeff.const_mul, fourierCoeff_fourier]
  by_cases hm : 0 ≤ m ∧ m.toNat < K
  · rw [Finset.sum_eq_single m.toNat]
    · simp only [extZ, truncSeq, if_pos hm.1, if_pos hm.2]
      have : ((m.toNat : ℕ) : ℤ) = m := Int.toNat_of_nonneg hm.1
      rw [this]; simp
    · intro l hl hne
      have : ((l : ℕ) : ℤ) ≠ m := by omega
      simp [Pi.single_apply, this.symm]
    · intro h; exact absurd (Finset.mem_range.mpr hm.2) h
  · rw [Finset.sum_eq_zero]
    · simp only [extZ, truncSeq]
      by_cases h0 : 0 ≤ m
      · have : ¬ (m.toNat < K) := fun h => hm ⟨h0, h⟩
        simp [h0, this]
      · simp [h0]
    · intro l hl
      have : ((l : ℕ) : ℤ) ≠ m := by
        intro h
        apply hm
        rw [Finset.mem_range] at hl
        exact ⟨by omega, by omega⟩
      simp [Pi.single_apply, this.symm]

lemma fourierCoeff_sub' {f g : UnitAddCircle → ℂ}
    (hf : Integrable f (haarAddCircle : Measure UnitAddCircle))
    (hg : Integrable g (haarAddCircle : Measure UnitAddCircle)) (m : ℤ) :
    fourierCoeff (fun x => f x - g x) m = fourierCoeff f m - fourierCoeff g m := by
  unfold fourierCoeff
  simp only [smul_sub]
  exact integral_sub (hf.fourier_smul _) (hg.fourier_smul _)

lemma ae_sub_partial (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) (K : ℕ) :
    (fun x => bdLp a ha x - partialSum a K x) =ᵐ[(haarAddCircle : Measure UnitAddCircle)]
      bdLp (tailSeq a K) (summable_tailSeq a ha K) := by
  have hψ : MemLp (bdLp a ha : UnitAddCircle → ℂ) 2 (haarAddCircle : Measure UnitAddCircle) :=
    Lp.memLp _
  have hP : MemLp (partialSum a K) 2 (haarAddCircle : Measure UnitAddCircle) :=
    MemLp.of_bound (partialSum_continuous a K).aestronglyMeasurable
      (∑ l ∈ Finset.range K, ‖a l‖) (Filter.Eventually.of_forall fun x => by
        unfold partialSum
        refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun l _ => ?_)
        rw [norm_mul, norm_pow, pt_norm, one_pow, mul_one])
  refine ae_of_fourierCoeff_eq (hψ.sub hP) (Lp.memLp _) fun m => ?_
  rw [fourierCoeff_sub' (hψ.integrable one_le_two) (hP.integrable one_le_two),
    fourierCoeff_partialSum, fourierCoeff_bdLp, fourierCoeff_bdLp]
  simp only [extZ, truncSeq, tailSeq]
  by_cases h0 : 0 ≤ m
  · simp only [if_pos h0]
    split_ifs <;> simp
  · simp [h0]

lemma tail_sum_tendsto (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) :
    Tendsto (fun K => ∑' m, ‖tailSeq a K m‖ ^ 2) atTop (𝓝 0) := by
  have h1 := ha.hasSum.tendsto_sum_nat
  have h2 : Tendsto (fun K => (∑' m, ‖a m‖ ^ 2) - ∑ i ∈ Finset.range K, ‖a i‖ ^ 2) atTop (𝓝 0) := by
    have := (tendsto_const_nhds (x := ∑' m, ‖a m‖ ^ 2)).sub h1
    rwa [sub_self] at this
  refine h2.congr fun K => ?_
  have h3 := Summable.sum_add_tsum_nat_add K ha
  have h4 : ∑' m, ‖tailSeq a K m‖ ^ 2 = ∑' m, ‖a (m + K)‖ ^ 2 := by
    rw [← Summable.sum_add_tsum_nat_add K (summable_tailSeq a ha K)]
    have : ∑ i ∈ Finset.range K, ‖tailSeq a K i‖ ^ 2 = 0 := by
      refine Finset.sum_eq_zero fun i hi => ?_
      simp [tailSeq, Finset.mem_range.mp hi]
    rw [this, zero_add]
    refine tsum_congr fun m => ?_
    simp [tailSeq]
  rw [h4]
  linarith

lemma lintegral_sub_partial_tendsto (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) :
    Tendsto (fun K => ∫⁻ x, ‖bdLp a ha x - partialSum a K x‖ₑ ^ 2) atTop (𝓝 0) := by
  have h1 : ∀ K, ∫⁻ x, ‖bdLp a ha x - partialSum a K x‖ₑ ^ 2 =
      ENNReal.ofReal (∑' m, ‖tailSeq a K m‖ ^ 2) := by
    intro K
    rw [← bd_lintegral _ (summable_tailSeq a ha K), volume_eq_haar]
    refine lintegral_congr_ae ?_
    filter_upwards [ae_sub_partial a ha K] with x hx
    rw [hx]
  simp only [h1]
  have := (ENNReal.tendsto_ofReal (tail_sum_tendsto a ha))
  simpa using this

end Truncation

section MahlerC

open MeasureTheory Filter Topology

lemma circle_log_eval (Q : ℂ[X]) (hQ : Q ≠ 0) :
    Integrable (fun x : UnitAddCircle => Real.log ‖Q.eval (pt x)‖) ∧
      ∫ x : UnitAddCircle, Real.log ‖Q.eval (pt x)‖ = Q.logMahlerMeasure := by
  set F : UnitAddCircle → ℝ := fun x => Real.log ‖Q.eval (pt x)‖ with hF
  have hFt : ∀ t : ℝ, F (t : UnitAddCircle) =
      Real.log ‖Q.eval (circleMap 0 1 (2 * Real.pi * t))‖ := by
    intro t
    simp only [hF, pt_coe]
  have hpi : (0 : ℝ) < 2 * Real.pi := by positivity
  have hint : IntervalIntegrable (fun t : ℝ => F (t : UnitAddCircle)) volume 0 1 := by
    have h1 := (intervalIntegrable_mahlerMeasure (p := Q)).comp_mul_left (c := 2 * Real.pi)
      enorm_ne_top enorm_ne_top
    rw [zero_div, div_self hpi.ne'] at h1
    simpa [hFt] using h1
  have hmeas : Measurable F :=
    ((Polynomial.continuous_eval₂ Q (RingHom.id ℂ)).comp pt_continuous).measurable.norm.log
  refine ⟨?_, ?_⟩
  · refine ⟨hmeas.aestronglyMeasurable, ?_⟩
    have h2 := UnitAddCircle.lintegral_preimage 0 (fun x => ‖F x‖ₑ)
    rw [HasFiniteIntegral, ← h2]
    have h3 : IntegrableOn (fun t : ℝ => F (t : UnitAddCircle)) (Set.Ioc 0 (0 + 1)) volume := by
      rw [zero_add]
      exact (intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one).mp hint
    exact h3.2
  · have h4 := UnitAddCircle.intervalIntegral_preimage 0 F
    rw [zero_add] at h4
    rw [← h4]
    simp only [hFt]
    rw [intervalIntegral.integral_comp_mul_left (fun θ => Real.log ‖Q.eval (circleMap 0 1 θ)‖)
      hpi.ne']
    have h5 : Real.circleAverage (fun z => Real.log ‖Q.eval z‖) 0 1 =
        (2 * Real.pi)⁻¹ * ∫ θ in (0 : ℝ)..2 * Real.pi, Real.log ‖Q.eval (circleMap 0 1 θ)‖ := by
      rw [Real.circleAverage_def, smul_eq_mul]
    rw [logMahlerMeasure_def, h5]
    simp

lemma ae_eval_ne_zero (Q : ℂ[X]) (hQ : Q ≠ 0) : ∀ᵐ x : UnitAddCircle, Q.eval (pt x) ≠ 0 := by
  have : (𝓝[≠] (0 : UnitAddCircle)).NeBot := nhdsNE_circle_neBot
  have hfin : (pt ⁻¹' (Q.roots.toFinset : Set ℂ)).Finite :=
    Set.Finite.preimage pt_injective.injOn (Finset.finite_toSet _)
  have hnull : volume (pt ⁻¹' (Q.roots.toFinset : Set ℂ)) = 0 := hfin.measure_zero _
  have h := measure_eq_zero_iff_ae_notMem.mp hnull
  filter_upwards [h] with x hx
  intro h0
  apply hx
  simp only [Set.mem_preimage, Finset.mem_coe, Multiset.mem_toFinset]
  rw [mem_roots hQ, IsRoot]
  exact h0

lemma log_integral_ge (Q : ℂ[X]) (hQ : Q.coeff 0 ≠ 0) :
    Real.log ‖Q.coeff 0‖ ≤ ∫ x : UnitAddCircle, Real.log ‖Q.eval (pt x)‖ := by
  have hQ0 : Q ≠ 0 := fun h => hQ (by simp [h])
  rw [(circle_log_eval Q hQ0).2, logMahlerMeasure_eq_log_MahlerMeasure]
  have h1 := norm_coeff_le_choose_mul_mahlerMeasure 0 Q
  simp only [Nat.choose_zero_right, Nat.cast_one, one_mul] at h1
  exact Real.log_le_log (norm_pos_iff.mpr hQ) h1

end MahlerC

section FatouPrep

open MeasureTheory Filter Topology AddCircle

/-- The shifted polynomial `∑_(l<J) a_(m0+l) X^l`. -/
noncomputable def shiftPoly (a : ℕ → ℂ) (m0 J : ℕ) : ℂ[X] :=
  ∑ l ∈ Finset.range J, C (a (m0 + l)) * X ^ l

lemma shiftPoly_coeff_zero (a : ℕ → ℂ) (m0 J : ℕ) (hJ : 1 ≤ J) :
    (shiftPoly a m0 J).coeff 0 = a m0 := by
  unfold shiftPoly
  rw [Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single 0]
  · simp
  · intro l _ hl
    simp [Ne.symm hl]
  · intro h
    exact absurd (Finset.mem_range.mpr hJ) h

lemma partialSum_eq (a : ℕ → ℂ) (m0 : ℕ) (hlow : ∀ m < m0, a m = 0) (J : ℕ) (x : UnitAddCircle) :
    partialSum a (m0 + J) x = pt x ^ m0 * (shiftPoly a m0 J).eval (pt x) := by
  unfold partialSum shiftPoly
  rw [Finset.sum_range_add]
  have : ∑ i ∈ Finset.range m0, a i * pt x ^ i = 0 :=
    Finset.sum_eq_zero fun i hi => by rw [hlow i (Finset.mem_range.mp hi), zero_mul]
  rw [this, zero_add, Polynomial.eval_finset_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun l _ => ?_
  simp only [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X]
  ring

lemma norm_partialSum_eq (a : ℕ → ℂ) (m0 : ℕ) (hlow : ∀ m < m0, a m = 0) (J : ℕ)
    (x : UnitAddCircle) :
    ‖partialSum a (m0 + J) x‖ = ‖(shiftPoly a m0 J).eval (pt x)‖ := by
  rw [partialSum_eq a m0 hlow, norm_mul, norm_pow, pt_norm, one_pow, one_mul]

lemma partialSum_ae_bd (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) (K : ℕ) :
    partialSum a K =ᵐ[(volume : Measure UnitAddCircle)]
      bdLp (truncSeq a K) (summable_truncSeq a ha K) := by
  rw [volume_eq_haar]
  have hP : MemLp (partialSum a K) 2 (haarAddCircle : Measure UnitAddCircle) :=
    MemLp.of_bound (partialSum_continuous a K).aestronglyMeasurable
      (∑ l ∈ Finset.range K, ‖a l‖) (Filter.Eventually.of_forall fun x => by
        unfold partialSum
        refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun l _ => ?_)
        rw [norm_mul, norm_pow, pt_norm, one_pow, mul_one])
  refine ae_of_fourierCoeff_eq hP (Lp.memLp _) fun m => ?_
  rw [fourierCoeff_partialSum, fourierCoeff_bdLp]

lemma integral_sq_partialSum_le (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) (K : ℕ) :
    ∫ x, ‖partialSum a K x‖ ^ 2 ≤ ∑' m, ‖a m‖ ^ 2 := by
  have h1 : ∫ x, ‖partialSum a K x‖ ^ 2 =
      ∫ x, ‖(bdLp (truncSeq a K) (summable_truncSeq a ha K) : UnitAddCircle → ℂ) x‖ ^ 2 := by
    refine integral_congr_ae ?_
    filter_upwards [partialSum_ae_bd a ha K] with x hx
    rw [hx]
  rw [h1, bd_parseval]
  refine Summable.tsum_le_tsum (fun m => ?_) (summable_truncSeq a ha K) ha
  unfold truncSeq; split_ifs <;> simp

lemma lintegral_neg_log_le (T : UnitAddCircle → ℂ) (hT : Measurable T)
    (hint : Integrable (fun x => Real.log ‖T x‖))
    (hsq : Integrable (fun x => ‖T x‖ ^ 2)) (A c : ℝ)
    (hA : ∫ x, ‖T x‖ ^ 2 ≤ A) (hc : c ≤ ∫ x, Real.log ‖T x‖) :
    ∫⁻ x, ENNReal.ofReal (-Real.log ‖T x‖) ≤ ENNReal.ofReal ((1 + A) / 2 - c) := by
  have hpos : Integrable (fun x => max (Real.log ‖T x‖) 0) := hint.pos_part
  have hneg : Integrable (fun x => max (-Real.log ‖T x‖) 0) := hint.neg.pos_part
  have e1 : ∀ x, ENNReal.ofReal (-Real.log ‖T x‖) = ENNReal.ofReal (max (-Real.log ‖T x‖) 0) := by
    intro x
    rcases le_total (-Real.log ‖T x‖) 0 with h1 | h1
    · rw [max_eq_right h1, ENNReal.ofReal_of_nonpos h1, ENNReal.ofReal_zero]
    · rw [max_eq_left h1]
  simp only [e1]
  rw [← ofReal_integral_eq_lintegral_ofReal hneg
    (Filter.Eventually.of_forall fun x => le_max_right _ _)]
  refine ENNReal.ofReal_le_ofReal ?_
  have e2 : ∀ x, max (-Real.log ‖T x‖) 0 = max (Real.log ‖T x‖) 0 - Real.log ‖T x‖ := by
    intro x
    rcases le_total (Real.log ‖T x‖) 0 with h1 | h1
    · rw [max_eq_right h1, max_eq_left (by linarith)]; ring
    · rw [max_eq_left h1, max_eq_right (by linarith)]; ring
  simp only [e2]
  rw [integral_sub hpos hint]
  have h3 : ∫ x, max (Real.log ‖T x‖) 0 ≤ ∫ x, (1 + ‖T x‖ ^ 2) / 2 := by
    refine integral_mono hpos ((integrable_const _).add hsq |>.div_const 2) fun x => ?_
    refine max_le ?_ (by positivity)
    have := Real.log_le_self (norm_nonneg (T x))
    nlinarith [sq_nonneg (‖T x‖ - 1), norm_nonneg (T x)]
  have h4 : ∫ x, (1 + ‖T x‖ ^ 2) / 2 = (1 + ∫ x, ‖T x‖ ^ 2) / 2 := by
    rw [integral_div, integral_add (integrable_const _) hsq]
    simp
  linarith

end FatouPrep

section Fatou

open MeasureTheory Filter Topology

lemma ae_subseq (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) (m0 : ℕ) :
    ∃ ns : ℕ → ℕ, StrictMono ns ∧ ∀ᵐ x : UnitAddCircle,
      Tendsto (fun k => partialSum a (m0 + ns k + 1) x) atTop (𝓝 (bdLp a ha x)) := by
  have hlim : Tendsto (fun k : ℕ => ∫⁻ x, ‖bdLp a ha x - partialSum a (m0 + k + 1) x‖ₑ ^ 2)
      atTop (𝓝 0) :=
    (lintegral_sub_partial_tendsto a ha).comp
      (tendsto_atTop_mono (fun k => by show k ≤ m0 + k + 1; omega) tendsto_id)
  have hmeas : ∀ k, AEStronglyMeasurable (fun x => partialSum a (m0 + k + 1) x)
      (volume : Measure UnitAddCircle) :=
    fun k => (partialSum_continuous a _).aestronglyMeasurable
  have hg : AEStronglyMeasurable (bdLp a ha : UnitAddCircle → ℂ) (volume : Measure UnitAddCircle) :=
    (bd_measurable a ha).aestronglyMeasurable
  have hnorm : Tendsto (fun k : ℕ => eLpNorm ((fun x => partialSum a (m0 + k + 1) x) -
      (bdLp a ha : UnitAddCircle → ℂ)) 2 (volume : Measure UnitAddCircle)) atTop (𝓝 0) := by
    have h1 : ∀ k : ℕ, eLpNorm ((fun x => partialSum a (m0 + k + 1) x) -
        (bdLp a ha : UnitAddCircle → ℂ)) 2 (volume : Measure UnitAddCircle) =
        (∫⁻ x, ‖bdLp a ha x - partialSum a (m0 + k + 1) x‖ₑ ^ 2) ^ (1 / (2 : ℝ)) := by
      intro k
      rw [eLpNorm_eq_lintegral_rpow_enorm_toReal (by norm_num) (by norm_num)
        ((hmeas k).sub hg)]
      simp only [ENNReal.toReal_ofNat, Pi.sub_apply]
      congr 1
      refine lintegral_congr fun x => ?_
      rw [enorm_sub_rev, ENNReal.rpow_two]
    simp only [h1]
    have := (ENNReal.continuous_rpow_const (y := 1 / (2 : ℝ))).tendsto 0 |>.comp hlim
    rw [ENNReal.zero_rpow_of_pos (by norm_num : (0 : ℝ) < 1 / 2)] at this
    exact this
  have hmeasure := tendstoInMeasure_of_tendsto_eLpNorm (by norm_num) hnorm
  exact hmeasure.exists_seq_tendsto_ae

lemma log_boundary (a : ℕ → ℂ) (ha : Summable (fun m => ‖a m‖ ^ 2)) (m0 : ℕ) (hm0 : a m0 ≠ 0)
    (hlow : ∀ m < m0, a m = 0) :
    (∀ᵐ x : UnitAddCircle, bdLp a ha x ≠ 0) ∧
      ∫⁻ x : UnitAddCircle, ENNReal.ofReal (-Real.log ‖bdLp a ha x‖) ≠ ⊤ := by
  obtain ⟨ns, hns, hae⟩ := ae_subseq a ha m0
  set A := ∑' m, ‖a m‖ ^ 2 with hA
  set c := Real.log ‖a m0‖ with hc
  set T : ℕ → UnitAddCircle → ℂ := fun k => partialSum a (m0 + ns k + 1) with hT
  have hJ : ∀ k, m0 + ns k + 1 = m0 + (ns k + 1) := fun k => by omega
  have hQ0 : ∀ k, shiftPoly a m0 (ns k + 1) ≠ 0 := by
    intro k h
    have := shiftPoly_coeff_zero a m0 (ns k + 1) (by omega)
    rw [h] at this
    simp only [Polynomial.coeff_zero] at this
    exact hm0 this.symm
  have hnorm : ∀ k x, ‖T k x‖ = ‖(shiftPoly a m0 (ns k + 1)).eval (pt x)‖ := by
    intro k x
    show ‖partialSum a (m0 + ns k + 1) x‖ = _
    rw [hJ k]
    exact norm_partialSum_eq a m0 hlow _ x
  have hlogeq : ∀ k, (fun x => Real.log ‖T k x‖) =
      fun x => Real.log ‖(shiftPoly a m0 (ns k + 1)).eval (pt x)‖ := by
    intro k; funext x; rw [hnorm]
  have hint : ∀ k, Integrable (fun x => Real.log ‖T k x‖) := by
    intro k; rw [hlogeq]; exact (circle_log_eval _ (hQ0 k)).1
  have hge : ∀ k, c ≤ ∫ x, Real.log ‖T k x‖ := by
    intro k
    rw [hlogeq]
    have := log_integral_ge (shiftPoly a m0 (ns k + 1))
      (by rw [shiftPoly_coeff_zero a m0 _ (by omega)]; exact hm0)
    rwa [shiftPoly_coeff_zero a m0 _ (by omega)] at this
  have hnz : ∀ k, ∀ᵐ x : UnitAddCircle, T k x ≠ 0 := by
    intro k
    filter_upwards [ae_eval_ne_zero _ (hQ0 k)] with x hx h0
    apply hx
    have := hnorm k x
    rw [h0, norm_zero] at this
    exact norm_eq_zero.mp this.symm
  have hTcont : ∀ k, Continuous (T k) := fun k => partialSum_continuous a _
  have hTmeas : ∀ k, Measurable (T k) := fun k => (hTcont k).measurable
  have hTsq : ∀ k, Integrable (fun x => ‖T k x‖ ^ 2) := fun k =>
    ((hTcont k).norm.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  set K : ℝ := (1 + A) / 2 - c with hK
  have hbound : ∀ k, ∫⁻ x, ENNReal.ofReal (-Real.log ‖T k x‖) ≤ ENNReal.ofReal K := fun k =>
    lintegral_neg_log_le (T k) (hTmeas k) (hint k) (hTsq k) A c
      (integral_sq_partialSum_le a ha _) (hge k)
  set φ : ℕ → UnitAddCircle → ENNReal := fun k x => ENNReal.ofReal (-Real.log ‖T k x‖) with hφ
  have hφmeas : ∀ k, Measurable (φ k) := fun k => (hTmeas k).norm.log.neg.ennreal_ofReal
  have hF := lintegral_liminf_le (μ := (volume : Measure UnitAddCircle)) (u := atTop) hφmeas
  have hlim : Filter.liminf (fun k => ∫⁻ x, φ k x) atTop ≤ ENNReal.ofReal K :=
    Filter.liminf_le_of_frequently_le' (Filter.Eventually.frequently
      (Filter.Eventually.of_forall hbound))
  have hfin : ∫⁻ x, Filter.liminf (fun k => φ k x) atTop ≠ ⊤ :=
    ne_top_of_le_ne_top ENNReal.ofReal_ne_top (hF.trans hlim)
  have hVmeas : Measurable (fun x => Filter.liminf (fun k => φ k x) atTop) :=
    Measurable.liminf hφmeas
  have hVlt := ae_lt_top hVmeas hfin
  have hgood : ∀ᵐ x : UnitAddCircle, (∀ k, T k x ≠ 0) ∧
      Tendsto (fun k => T k x) atTop (𝓝 (bdLp a ha x)) := (ae_all_iff.mpr hnz).and hae
  have hpt : ∀ᵐ x : UnitAddCircle, bdLp a ha x ≠ 0 ∧
      Filter.liminf (fun k => φ k x) atTop = ENNReal.ofReal (-Real.log ‖bdLp a ha x‖) := by
    filter_upwards [hgood, hVlt] with x hx hlt
    obtain ⟨hTx, hTl⟩ := hx
    have hn : Tendsto (fun k => ‖T k x‖) atTop (𝓝 ‖bdLp a ha x‖) := hTl.norm
    by_cases hψ : bdLp a ha x = 0
    · exfalso
      rw [hψ, norm_zero] at hn
      have h1 : Tendsto (fun k => ‖T k x‖) atTop (𝓝[>] 0) :=
        tendsto_nhdsWithin_iff.mpr ⟨hn, Filter.Eventually.of_forall fun k =>
          Set.mem_Ioi.mpr (norm_pos_iff.mpr (hTx k))⟩
      have h2 := Real.tendsto_log_nhdsGT_zero.comp h1
      have h3 := ENNReal.tendsto_ofReal_atTop.comp (tendsto_neg_atBot_atTop.comp h2)
      have h4 : Filter.liminf (fun k => φ k x) atTop = ⊤ := h3.liminf_eq
      rw [h4] at hlt
      exact lt_irrefl _ hlt
    · refine ⟨hψ, ?_⟩
      have hpos : 0 < ‖bdLp a ha x‖ := norm_pos_iff.mpr hψ
      have h2 := (Real.continuousAt_log hpos.ne').tendsto.comp hn
      have h3 := (ENNReal.continuous_ofReal.tendsto _).comp h2.neg
      exact h3.liminf_eq
  refine ⟨hpt.mono fun x hx => hx.1, ?_⟩
  have : ∫⁻ x, ENNReal.ofReal (-Real.log ‖bdLp a ha x‖) =
      ∫⁻ x, Filter.liminf (fun k => φ k x) atTop :=
    lintegral_congr_ae (hpt.mono fun x hx => hx.2.symm)
  rw [this]
  exact hfin

end Fatou

section Part2

open MeasureTheory Filter Topology

lemma bdCol_zero (c : ℕ × ℕ → ℂ) (hc : Summable (fun p => ‖c p‖ ^ 2)) (n : ℕ)
    (h0 : ∀ m, c (m, n) = 0) : ∀ᵐ x : UnitAddCircle, bdCol c hc n x = 0 := by
  have h1 := bd_parseval (fun m => c (m, n)) (col_sq_summable c hc n)
  have h2 : ∑' m, ‖c (m, n)‖ ^ 2 = 0 := by simp [h0]
  rw [h2] at h1
  have h3 := (integral_eq_zero_iff_of_nonneg (fun x => sq_nonneg _)
    (bd_integrable_sq (fun m => c (m, n)) (col_sq_summable c hc n))).mp h1
  filter_upwards [h3] with x hx
  simpa [bdCol] using hx

lemma colsq_summable (c : ℕ × ℕ → ℂ) (hc : Summable (fun p => ‖c p‖ ^ 2)) :
    Summable (fun n => ∑' m, ‖c (m, n)‖ ^ 2) := by
  have h1 : Summable (fun q : ℕ × ℕ => ‖c (q.2, q.1)‖ ^ 2) :=
    (Equiv.prodComm ℕ ℕ).summable_iff.mpr hc
  exact h1.prod

theorem part_two (f : ℕ → ℤ[X]) (F h : ℂ → ℂ → ℂ) (hS : IsSeriesSum f F)
    (hnz : ∃ u ∈ Metric.ball (0 : ℂ) 1, ∃ s ∈ Metric.ball (0 : ℂ) 1, h u s ≠ 0)
    (hH : IsHardy2 h) (hHF : IsHardy2 (fun u s => h u s * F u s)) : InQuotientField f := by
  obtain ⟨ch, hch, hhX⟩ := hH
  obtain ⟨cg, hcg, hgX⟩ := hHF
  have hF := hS.2
  -- a nonzero column of `ch`
  have hex : ∃ n, ∃ m, ch (m, n) ≠ 0 := by
    by_contra hcon
    push Not at hcon
    obtain ⟨u, hu, s, hs, hne⟩ := hnz
    apply hne
    have := hhX u hu s hs
    have h0 : (fun p : ℕ × ℕ => ch p * u ^ p.1 * s ^ p.2) = fun _ => 0 := by
      funext p; rw [hcon p.2 p.1]; simp
    rw [h0] at this
    exact this.unique hasSum_zero
  classical
  set r := Nat.find hex with hr
  have hrne : ∃ m, ch (m, r) ≠ 0 := Nat.find_spec hex
  have hrmin : ∀ n < r, ∀ m, ch (m, n) = 0 := by
    intro n hn m
    have := Nat.find_min hex hn
    push Not at this
    exact this m
  set m0 := Nat.find hrne with hm0def
  have hm0 : ch (m0, r) ≠ 0 := Nat.find_spec hrne
  have hm0min : ∀ m < m0, ch (m, r) = 0 := by
    intro m hm
    have := Nat.find_min hrne hm
    push Not at this
    exact this
  refine part_one f (fun t => bdCol ch hch (r + t)) (fun t => bdCol cg hcg (r + t)) ?_
  refine ⟨fun t => bdCol_measurable ch hch _, fun t => bdCol_measurable cg hcg _, ?_, ?_, ?_, ?_⟩
  · -- finiteness of the total mass
    have e1 : ∀ t, ∫⁻ x, (‖bdCol ch hch (r + t) x‖ₑ ^ 2 + ‖bdCol cg hcg (r + t) x‖ₑ ^ 2) =
        ENNReal.ofReal (∑' m, ‖ch (m, r + t)‖ ^ 2) + ENNReal.ofReal (∑' m, ‖cg (m, r + t)‖ ^ 2) := by
      intro t
      rw [lintegral_add_left ((bdCol_measurable ch hch _).enorm.pow_const 2)]
      rw [bdCol, bdCol, bd_lintegral, bd_lintegral]
    simp only [e1]
    rw [ENNReal.tsum_add]
    have s1 : Summable (fun t => ∑' m, ‖ch (m, r + t)‖ ^ 2) :=
      (colsq_summable ch hch).comp_injective (add_right_injective r)
    have s2 : Summable (fun t => ∑' m, ‖cg (m, r + t)‖ ^ 2) :=
      (colsq_summable cg hcg).comp_injective (add_right_injective r)
    rw [← ENNReal.ofReal_tsum_of_nonneg (fun t => tsum_nonneg fun m => sq_nonneg _) s1,
      ← ENNReal.ofReal_tsum_of_nonneg (fun t => tsum_nonneg fun m => sq_nonneg _) s2]
    exact ENNReal.add_ne_top.mpr ⟨ENNReal.ofReal_ne_top, ENNReal.ofReal_ne_top⟩
  · -- the convolution identity
    intro t
    have hc := conv_ae f F h ch cg hch hcg hF hhX hgX (r + t)
    have hlow : ∀ j < r, ∀ᵐ x : UnitAddCircle, bdCol ch hch j x = 0 :=
      fun j hj => bdCol_zero ch hch j (hrmin j hj)
    have hlow0 : ∀ᵐ x : UnitAddCircle, ∀ j : ℕ, j < r → bdCol ch hch j x = 0 := by
      refine ae_all_iff.mpr fun j => ?_
      by_cases hj : j < r
      · filter_upwards [hlow j hj] with x hx _ using hx
      · exact Filter.Eventually.of_forall fun x h => absurd h hj
    have hlow' : ∀ᵐ x : UnitAddCircle, ∀ j ∈ Finset.range r, bdCol ch hch j x = 0 :=
      hlow0.mono fun x hx j hj => hx j (Finset.mem_range.mp hj)
    filter_upwards [hc, hlow'] with x hx hx0
    rw [hx]
    show _ = ∑ j ∈ Finset.range (t + 1), bdCol ch hch (r + j) x * aeval (pt x) (f (t - j))
    rw [show r + t + 1 = r + (t + 1) from rfl, Finset.sum_range_add]
    rw [Finset.sum_eq_zero fun j hj => by rw [hx0 j hj, zero_mul], zero_add]
    refine Finset.sum_congr rfl fun j hj => ?_
    rw [Finset.mem_range] at hj
    rw [show r + t - (r + j) = t - j by omega]
  · exact (log_boundary (fun m => ch (m, r)) (col_sq_summable ch hch r) m0 hm0 hm0min).1
  · exact (log_boundary (fun m => ch (m, r)) (col_sq_summable ch hch r) m0 hm0 hm0min).2

end Part2

/-- The claim L4404. -/
theorem claim : statement :=
  ⟨fun f h g hm gm sf cv nz lf => part_one f h g ⟨hm, gm, sf, cv, nz, lf⟩,
    fun f F h hS hnz hH hHF => part_two f F h hS hnz hH hHF⟩

end Collatz.L4404
