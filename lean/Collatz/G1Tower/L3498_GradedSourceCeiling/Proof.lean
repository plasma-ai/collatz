/-
Collatz/G1Tower/L3498_GradedSourceCeiling/Proof.lean -- proof of claim L3498.

Wiki claim: wiki/theory/g1_tower/L3498_graded_source_ceiling (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The weights: the inner sum `wq` and the graded norm `W` are
  nonnegative, subadditive, homogeneous and definite (`wq_add`, `W_add`,
  `W_smul`, `W_eq_zero`), computed on monomials, and submultiplicative
  with additive degrees by expanding a product into monomials
  (`wq_mul_le`, `W_mul_le`, `qDegLE_mul`).
* The evaluation bound is the triangle inequality on the `eval₂` sum
  (`abs_pow_mul_evalC_le`).
* The source: `W` of `sourceC` splits as the `A_k` parts plus the weight
  of the truncation `B` (`W_sourceC_le`); the weight of `B` is bounded by
  the truncated power-series weight `T_L`, which is submultiplicative
  (`T_mul_le`), so `wq B ≤ ∑ a_k F_L^k` (`wq_truncB_le`); the binomial
  step `b^k + F^k ≤ (b + F)^k` gives `V_b`.
* The ceiling: the integer value of `R` at a bank is `p^L C(2/p, N)`
  (`Rpoly_eval_cast`), so `|R(N)| ≤ U_N`; the 2-adic certificate makes
  `z(N)` an integer divisible by `2^κ`, hence `|z(N)| ≥ 2^κ`; bank
  monotonicity gives the exclusion, and `N^k ≤ N^D` together with
  `r = (N + F)/(1 + F)` gives the last comparison.
-/
import Collatz.G1Tower.L3498_GradedSourceCeiling.Statement

namespace Collatz.L3498

open Polynomial

/-! ### The inner weight `wq` -/

lemma wq_eq_sum_of {p L : ℕ} {q : ℤ[X]} (s : Finset ℕ)
    (h : ∀ i ∉ s, q.coeff i = 0) :
    wq p L q = ∑ i ∈ s, |(q.coeff i : ℝ)| * 2 ^ i * (p : ℝ) ^ (L - i) := by
  unfold wq
  have h1 : ∑ i ∈ q.support, |(q.coeff i : ℝ)| * 2 ^ i * (p : ℝ) ^ (L - i) =
      ∑ i ∈ s ∪ q.support, |(q.coeff i : ℝ)| * 2 ^ i * (p : ℝ) ^ (L - i) :=
    Finset.sum_subset Finset.subset_union_right (by
      intro i _ hi
      simp [Polynomial.notMem_support_iff.mp hi])
  have h2 : ∑ i ∈ s, |(q.coeff i : ℝ)| * 2 ^ i * (p : ℝ) ^ (L - i) =
      ∑ i ∈ s ∪ q.support, |(q.coeff i : ℝ)| * 2 ^ i * (p : ℝ) ^ (L - i) :=
    Finset.sum_subset Finset.subset_union_left (by
      intro i _ his
      simp [h i his])
  rw [h1, h2]

lemma wq_nonneg (p L : ℕ) (q : ℤ[X]) : 0 ≤ wq p L q := by
  unfold wq
  positivity

lemma wq_zero (p L : ℕ) : wq p L 0 = 0 := by
  simp [wq]

lemma wq_add (p L : ℕ) (q₁ q₂ : ℤ[X]) :
    wq p L (q₁ + q₂) ≤ wq p L q₁ + wq p L q₂ := by
  have hs : ∀ q : ℤ[X], (∀ i ∉ q₁.support ∪ q₂.support, q.coeff i = 0) →
      wq p L q = ∑ i ∈ q₁.support ∪ q₂.support,
        |(q.coeff i : ℝ)| * 2 ^ i * (p : ℝ) ^ (L - i) :=
    fun q h => wq_eq_sum_of _ h
  rw [hs (q₁ + q₂) (by
      intro i hi
      simp only [Finset.mem_union, not_or, Polynomial.notMem_support_iff] at hi
      simp [hi.1, hi.2]),
    hs q₁ (by
      intro i hi
      simp only [Finset.mem_union, not_or, Polynomial.notMem_support_iff] at hi
      exact hi.1),
    hs q₂ (by
      intro i hi
      simp only [Finset.mem_union, not_or, Polynomial.notMem_support_iff] at hi
      exact hi.2),
    ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [← add_mul, ← add_mul]
  refine mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right ?_ (by positivity))
    (by positivity)
  simpa using abs_add_le (q₁.coeff i : ℝ) (q₂.coeff i : ℝ)

lemma wq_smul (p L : ℕ) (m : ℤ) (q : ℤ[X]) :
    wq p L (m • q) = |(m : ℝ)| * wq p L q := by
  rw [wq_eq_sum_of (p := p) (L := L) (q := m • q) q.support (by
      intro i hi
      simp [Polynomial.notMem_support_iff.mp hi]), wq, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [abs_mul]
  ring

lemma wq_monomial (p L n : ℕ) (c : ℤ) :
    wq p L (monomial n c) = |(c : ℝ)| * 2 ^ n * (p : ℝ) ^ (L - n) := by
  rw [wq_eq_sum_of (p := p) (L := L) (q := monomial n c) {n} (by
      intro i hi
      have : n ≠ i := fun h => hi (by simp [h])
      simp [coeff_monomial, this])]
  simp

lemma wq_eq_zero {p : ℕ} (hp : 0 < p) {L : ℕ} {q : ℤ[X]} (h : wq p L q = 0) :
    q = 0 := by
  by_contra hq
  obtain ⟨i, hi⟩ : q.support.Nonempty := Polynomial.support_nonempty.mpr hq
  have hc : q.coeff i ≠ 0 := Polynomial.mem_support_iff.mp hi
  unfold wq at h
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun i _ => by positivity)] at h
  have := h i hi
  have hp' : (0 : ℝ) < p := by exact_mod_cast hp
  have : 0 < |(q.coeff i : ℝ)| * 2 ^ i * (p : ℝ) ^ (L - i) := by
    have : (q.coeff i : ℝ) ≠ 0 := by exact_mod_cast hc
    positivity
  linarith

lemma wq_sum_le (p L : ℕ) {ι : Type} (s : Finset ι) (g : ι → ℤ[X]) :
    wq p L (∑ i ∈ s, g i) ≤ ∑ i ∈ s, wq p L (g i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [wq_zero]
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha]
    exact (wq_add p L _ _).trans (by linarith)

/-! ### The graded norm `W` -/

lemma W_eq_sum_of {p L : ℕ} {b : ℝ} {C : ℤ[X][X]} (s : Finset ℕ)
    (h : ∀ k ∉ s, C.coeff k = 0) :
    W p L b C = ∑ k ∈ s, wq p L (C.coeff k) * b ^ k := by
  unfold W
  have h1 : ∑ k ∈ C.support, wq p L (C.coeff k) * b ^ k =
      ∑ k ∈ s ∪ C.support, wq p L (C.coeff k) * b ^ k :=
    Finset.sum_subset Finset.subset_union_right (by
      intro k _ hk
      simp [Polynomial.notMem_support_iff.mp hk, wq_zero])
  have h2 : ∑ k ∈ s, wq p L (C.coeff k) * b ^ k =
      ∑ k ∈ s ∪ C.support, wq p L (C.coeff k) * b ^ k :=
    Finset.sum_subset Finset.subset_union_left (by
      intro k _ hks
      simp [h k hks, wq_zero])
  rw [h1, h2]

lemma W_nonneg (p L : ℕ) {b : ℝ} (hb : 0 ≤ b) (C : ℤ[X][X]) :
    0 ≤ W p L b C := by
  unfold W
  exact Finset.sum_nonneg fun k _ => mul_nonneg (wq_nonneg _ _ _) (pow_nonneg hb k)

lemma W_zero (p L : ℕ) (b : ℝ) : W p L b 0 = 0 := by
  simp [W]

lemma W_add (p L : ℕ) {b : ℝ} (hb : 0 ≤ b) (C₁ C₂ : ℤ[X][X]) :
    W p L b (C₁ + C₂) ≤ W p L b C₁ + W p L b C₂ := by
  have hs : ∀ C : ℤ[X][X], (∀ k ∉ C₁.support ∪ C₂.support, C.coeff k = 0) →
      W p L b C = ∑ k ∈ C₁.support ∪ C₂.support, wq p L (C.coeff k) * b ^ k :=
    fun C h => W_eq_sum_of _ h
  rw [hs (C₁ + C₂) (by
      intro k hk
      simp only [Finset.mem_union, not_or, Polynomial.notMem_support_iff] at hk
      simp [hk.1, hk.2]),
    hs C₁ (by
      intro k hk
      simp only [Finset.mem_union, not_or, Polynomial.notMem_support_iff] at hk
      exact hk.1),
    hs C₂ (by
      intro k hk
      simp only [Finset.mem_union, not_or, Polynomial.notMem_support_iff] at hk
      exact hk.2),
    ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun k _ => ?_
  rw [← add_mul]
  exact mul_le_mul_of_nonneg_right (by simpa using wq_add p L (C₁.coeff k) (C₂.coeff k))
    (pow_nonneg hb k)

lemma W_smul (p L : ℕ) (b : ℝ) (m : ℤ) (C : ℤ[X][X]) :
    W p L b (m • C) = |(m : ℝ)| * W p L b C := by
  rw [W_eq_sum_of (p := p) (L := L) (b := b) (C := m • C) C.support (by
      intro k hk
      simp [Polynomial.notMem_support_iff.mp hk]), W, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Polynomial.coeff_smul, wq_smul]
  ring

lemma W_monomial (p L k : ℕ) (b : ℝ) (u : ℤ[X]) :
    W p L b (monomial k u) = wq p L u * b ^ k := by
  rw [W_eq_sum_of (p := p) (L := L) (b := b) (C := monomial k u) {k} (by
      intro i hi
      have : k ≠ i := fun h => hi (by simp [h])
      simp [coeff_monomial, this])]
  simp

lemma W_sum_le (p L : ℕ) {b : ℝ} (hb : 0 ≤ b) {ι : Type} (s : Finset ι)
    (g : ι → ℤ[X][X]) : W p L b (∑ i ∈ s, g i) ≤ ∑ i ∈ s, W p L b (g i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [W_zero]
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha]
    exact (W_add p L hb _ _).trans (by linarith)

lemma W_eq_zero {p : ℕ} (hp : 0 < p) {L : ℕ} {b : ℝ} (hb : 0 < b) {C : ℤ[X][X]}
    (h : W p L b C = 0) : C = 0 := by
  by_contra hC
  obtain ⟨k, hk⟩ : C.support.Nonempty := Polynomial.support_nonempty.mpr hC
  have hc : C.coeff k ≠ 0 := Polynomial.mem_support_iff.mp hk
  unfold W at h
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun k _ =>
    mul_nonneg (wq_nonneg _ _ _) (pow_nonneg hb.le k))] at h
  have h1 := h k hk
  have h2 : wq p L (C.coeff k) = 0 := by
    rcases mul_eq_zero.mp h1 with h | h
    · exact h
    · exact absurd h (pow_pos hb k).ne'
  exact hc (wq_eq_zero hp h2)

lemma W_mono (p L : ℕ) {b₁ b₂ : ℝ} (h₁ : 0 ≤ b₁) (h : b₁ ≤ b₂) (C : ℤ[X][X]) :
    W p L b₁ C ≤ W p L b₂ C := by
  unfold W
  exact Finset.sum_le_sum fun k _ =>
    mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h₁ h k) (wq_nonneg _ _ _)

/-! ### Submultiplicativity with additive degrees -/

lemma wq_mul_le (p : ℕ) {L₁ L₂ : ℕ} {q₁ q₂ : ℤ[X]} (h₁ : q₁.natDegree ≤ L₁)
    (h₂ : q₂.natDegree ≤ L₂) :
    wq p (L₁ + L₂) (q₁ * q₂) ≤ wq p L₁ q₁ * wq p L₂ q₂ := by
  rw [Polynomial.mul_eq_sum_sum]
  simp only [Polynomial.sum_def]
  refine (wq_sum_le p _ _ _).trans ?_
  unfold wq
  rw [Finset.sum_mul_sum]
  refine Finset.sum_le_sum fun i hi => ?_
  refine (wq_sum_le p _ _ _).trans ?_
  refine Finset.sum_le_sum fun j hj => ?_
  have hi' : i ≤ L₁ := (Polynomial.le_natDegree_of_mem_supp i hi).trans h₁
  have hj' : j ≤ L₂ := (Polynomial.le_natDegree_of_mem_supp j hj).trans h₂
  rw [wq_monomial]
  have e : L₁ + L₂ - (i + j) = (L₁ - i) + (L₂ - j) := by omega
  rw [e, pow_add, pow_add, Int.cast_mul, abs_mul]
  apply le_of_eq
  ring

lemma qDegLE_mul {L₁ L₂ : ℕ} {C₁ C₂ : ℤ[X][X]} (h₁ : QDegLE L₁ C₁)
    (h₂ : QDegLE L₂ C₂) : QDegLE (L₁ + L₂) (C₁ * C₂) := by
  intro n
  rw [Polynomial.coeff_mul]
  refine Polynomial.natDegree_sum_le_of_forall_le _ _ fun x _ => ?_
  exact (Polynomial.natDegree_mul_le).trans (add_le_add (h₁ _) (h₂ _))

lemma W_mul_le (p : ℕ) {b : ℝ} (hb : 0 ≤ b) {L₁ L₂ : ℕ} {C₁ C₂ : ℤ[X][X]}
    (h₁ : QDegLE L₁ C₁) (h₂ : QDegLE L₂ C₂) :
    W p (L₁ + L₂) b (C₁ * C₂) ≤ W p L₁ b C₁ * W p L₂ b C₂ := by
  rw [Polynomial.mul_eq_sum_sum]
  simp only [Polynomial.sum_def]
  refine (W_sum_le p _ hb _ _).trans ?_
  unfold W
  rw [Finset.sum_mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  refine (W_sum_le p _ hb _ _).trans ?_
  refine Finset.sum_le_sum fun j _ => ?_
  rw [W_monomial, pow_add]
  have := wq_mul_le p (h₁ i) (h₂ j)
  have hbi : 0 ≤ b ^ i := pow_nonneg hb i
  have hbj : 0 ≤ b ^ j := pow_nonneg hb j
  calc wq p (L₁ + L₂) (C₁.coeff i * C₂.coeff j) * (b ^ i * b ^ j)
      ≤ (wq p L₁ (C₁.coeff i) * wq p L₂ (C₂.coeff j)) * (b ^ i * b ^ j) :=
        mul_le_mul_of_nonneg_right this (mul_nonneg hbi hbj)
    _ = _ := by ring

/-! ### The evaluation bound -/

lemma pow_mul_eval₂ {p : ℕ} (hp : 0 < p) {L : ℕ} {q : ℤ[X]}
    (hq : q.natDegree ≤ L) :
    (p : ℝ) ^ L * q.eval₂ (Int.castRingHom ℝ) (2 / (p : ℝ)) =
      ∑ i ∈ q.support, (q.coeff i : ℝ) * 2 ^ i * (p : ℝ) ^ (L - i) := by
  rw [Polynomial.eval₂_eq_sum, Polynomial.sum_def, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ L := (Polynomial.le_natDegree_of_mem_supp i hi).trans hq
  have hp' : (p : ℝ) ≠ 0 := by exact_mod_cast hp.ne'
  have e : (p : ℝ) ^ L = (p : ℝ) ^ i * (p : ℝ) ^ (L - i) := by
    rw [← pow_add]
    congr 1
    omega
  rw [e, div_pow]
  simp only [eq_intCast]
  field_simp

lemma abs_pow_mul_eval₂_le {p : ℕ} (hp : 0 < p) {L : ℕ} {q : ℤ[X]}
    (hq : q.natDegree ≤ L) :
    |(p : ℝ) ^ L * q.eval₂ (Int.castRingHom ℝ) (2 / (p : ℝ))| ≤ wq p L q := by
  rw [pow_mul_eval₂ hp hq, wq]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [abs_mul, abs_mul]
  simp

lemma abs_pow_mul_evalC_le {p : ℕ} (hp : 0 < p) {b : ℝ} (hb : 0 ≤ b) {L : ℕ}
    {C : ℤ[X][X]} (hC : QDegLE L C) :
    |(p : ℝ) ^ L * evalC p b C| ≤ W p L b C := by
  unfold evalC
  rw [Polynomial.eval₂_eq_sum, Polynomial.sum_def, Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  unfold W
  refine Finset.sum_le_sum fun k _ => ?_
  have := abs_pow_mul_eval₂_le hp (hC k)
  calc |(p : ℝ) ^ L * ((eval₂RingHom (Int.castRingHom ℝ) (2 / (p : ℝ))) (C.coeff k) * b ^ k)|
      = |(p : ℝ) ^ L * (C.coeff k).eval₂ (Int.castRingHom ℝ) (2 / (p : ℝ))| * b ^ k := by
        rw [← mul_assoc, abs_mul, abs_of_nonneg (pow_nonneg hb k)]
        rfl
    _ ≤ _ := mul_le_mul_of_nonneg_right this (pow_nonneg hb k)

lemma Rpoly_eval_cast {p : ℕ} (hp : 0 < p) {L : ℕ} {C : ℤ[X][X]} (hC : QDegLE L C)
    (N : ℤ) :
    (((Rpoly p L C).eval N : ℤ) : ℝ) = (p : ℝ) ^ L * evalC p (N : ℝ) C := by
  unfold Rpoly evalC
  rw [Polynomial.eval_finsetSum, Polynomial.eval₂_eq_sum, Polynomial.sum_def,
    Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [eval_monomial]
  push_cast
  have := pow_mul_eval₂ hp (hC k)
  rw [← this, coe_eval₂RingHom]
  ring

/-! ### The truncated power-series weight `T_L` -/

/-- `T_L(H) = ∑_(i≤L) |H_i| x^i`, the weight of a power series at `x = 2/p`. -/
noncomputable def Tw (x : ℝ) (L : ℕ) (H : PowerSeries ℤ) : ℝ :=
  ∑ i ∈ Finset.range (L + 1), |((PowerSeries.coeff i H : ℤ) : ℝ)| * x ^ i

lemma Tw_nonneg {x : ℝ} (hx : 0 ≤ x) (L : ℕ) (H : PowerSeries ℤ) : 0 ≤ Tw x L H := by
  unfold Tw
  positivity

lemma sum_antidiagonal_le (g : ℕ → ℕ → ℝ) (hg : ∀ a b, 0 ≤ g a b) (L : ℕ) :
    ∑ n ∈ Finset.range (L + 1), ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n, g p.1 p.2 ≤
      ∑ a ∈ Finset.range (L + 1), ∑ b ∈ Finset.range (L + 1), g a b := by
  rw [← Finset.sum_product' (f := g)]
  calc ∑ n ∈ Finset.range (L + 1), ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n, g p.1 p.2
      = ∑ x ∈ (Finset.range (L + 1)).sigma Finset.HasAntidiagonal.antidiagonal, g x.2.1 x.2.2 :=
        Finset.sum_sigma' _ _ (fun (_ : ℕ) (p : ℕ × ℕ) => g p.1 p.2)
    _ = ∑ p ∈ ((Finset.range (L + 1)).sigma Finset.HasAntidiagonal.antidiagonal).image Sigma.snd,
          g p.1 p.2 := by
        symm
        refine Finset.sum_image ?_
        rintro ⟨n, p⟩ hp ⟨m, q⟩ hq h
        simp only [Finset.coe_sigma, Set.mem_sigma_iff, Finset.mem_coe,
          Finset.HasAntidiagonal.mem_antidiagonal] at hp hq
        simp only at h
        subst h
        have : n = m := by rw [← hp.2, ← hq.2]
        subst this
        rfl
    _ ≤ ∑ p ∈ Finset.range (L + 1) ×ˢ Finset.range (L + 1), g p.1 p.2 := by
        refine Finset.sum_le_sum_of_subset_of_nonneg ?_ (fun p _ _ => hg _ _)
        intro p hp
        simp only [Finset.mem_image, Finset.mem_sigma, Finset.mem_range,
          Finset.HasAntidiagonal.mem_antidiagonal] at hp
        obtain ⟨⟨n, q⟩, ⟨hn, hq⟩, rfl⟩ := hp
        simp only [Finset.mem_product, Finset.mem_range]
        dsimp only at hn hq ⊢
        omega

lemma Tw_mul_le {x : ℝ} (hx : 0 ≤ x) (L : ℕ) (H₁ H₂ : PowerSeries ℤ) :
    Tw x L (H₁ * H₂) ≤ Tw x L H₁ * Tw x L H₂ := by
  unfold Tw
  rw [Finset.sum_mul_sum]
  refine le_trans ?_ (sum_antidiagonal_le
    (fun a b => |((PowerSeries.coeff a H₁ : ℤ) : ℝ)| * x ^ a *
      (|((PowerSeries.coeff b H₂ : ℤ) : ℝ)| * x ^ b)) (fun a b => by positivity) L)
  refine Finset.sum_le_sum fun n _ => ?_
  rw [PowerSeries.coeff_mul]
  push_cast
  calc |∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
        ((PowerSeries.coeff p.1 H₁ : ℤ) : ℝ) * ((PowerSeries.coeff p.2 H₂ : ℤ) : ℝ)| * x ^ n
      ≤ (∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
        |((PowerSeries.coeff p.1 H₁ : ℤ) : ℝ) * ((PowerSeries.coeff p.2 H₂ : ℤ) : ℝ)|) *
          x ^ n :=
        mul_le_mul_of_nonneg_right (Finset.abs_sum_le_sum_abs _ _) (by positivity)
    _ = _ := by
        rw [Finset.sum_mul]
        refine Finset.sum_congr rfl fun p hp => ?_
        rw [Finset.HasAntidiagonal.mem_antidiagonal] at hp
        rw [abs_mul, ← hp, pow_add]
        ring

lemma Tw_sum_le {x : ℝ} (hx : 0 ≤ x) (L : ℕ) {ι : Type} (s : Finset ι)
    (H : ι → PowerSeries ℤ) : Tw x L (∑ k ∈ s, H k) ≤ ∑ k ∈ s, Tw x L (H k) := by
  unfold Tw
  rw [Finset.sum_comm]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [map_sum]
  push_cast
  rw [← Finset.sum_mul]
  exact mul_le_mul_of_nonneg_right (by
    simpa [Finset.sum_mul] using Finset.abs_sum_le_sum_abs
      (fun k => ((PowerSeries.coeff i (H k) : ℤ) : ℝ)) s) (pow_nonneg hx i)
  
lemma Tw_pow_le {x : ℝ} (hx : 0 ≤ x) (L : ℕ) (H : PowerSeries ℤ) (k : ℕ) :
    Tw x L (H ^ k) ≤ Tw x L H ^ k := by
  induction k with
  | zero =>
    simp only [pow_zero, Tw]
    rw [Finset.sum_eq_single 0]
    · simp
    · intro i _ hi
      simp [PowerSeries.coeff_one, hi]
    · simp
  | succ k ih =>
    rw [pow_succ, pow_succ]
    exact (Tw_mul_le hx L _ _).trans
      (mul_le_mul_of_nonneg_right ih (Tw_nonneg hx L H))

/-! ### The weight of the truncation `B` -/

lemma two_div_nonneg (p : ℕ) : 0 ≤ 2 / (p : ℝ) := by positivity

lemma wq_eq_pow_mul_Tw {p : ℕ} (hp : 0 < p) {L : ℕ} (G : PowerSeries ℤ) (q : ℤ[X])
    (hq : ∀ i, q.coeff i = if i < L + 1 then PowerSeries.coeff i G else 0) :
    wq p L q = (p : ℝ) ^ L * Tw (2 / (p : ℝ)) L G := by
  rw [wq_eq_sum_of (p := p) (L := L) (q := q) (Finset.range (L + 1)) (by
      intro i hi
      rw [hq i]
      simp only [Finset.mem_range] at hi
      simp [hi]), Tw, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ L := by simpa [Nat.lt_succ_iff] using hi
  have hp' : (p : ℝ) ≠ 0 := by exact_mod_cast hp.ne'
  have e : (p : ℝ) ^ L = (p : ℝ) ^ i * (p : ℝ) ^ (L - i) := by
    rw [← pow_add]
    congr 1
    omega
  simp only [hq i, Finset.mem_range.mp hi, ↓reduceIte]
  rw [e, div_pow]
  field_simp

lemma Tw_fSeries (p L : ℕ) (f : ℕ → ℕ) :
    Tw (2 / (p : ℝ)) L (fSeries f) = FL p L f := by
  unfold Tw FL fSeries
  refine Finset.sum_congr rfl fun i _ => ?_
  simp

lemma wq_truncB_le {p : ℕ} (hp : 0 < p) {L D : ℕ} (f : ℕ → ℕ) {A : ℕ → ℤ[X]}
    (hA : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L) :
    wq p L (truncB L D f A) ≤
      ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * FL p L f ^ k := by
  have hB := wq_eq_pow_mul_Tw (p := p) hp (L := L)
    (∑ k ∈ Finset.Icc 1 D, (A k : PowerSeries ℤ) * fSeries f ^ k) (truncB L D f A)
    (fun i => by simp [truncB, PowerSeries.coeff_trunc])
  rw [hB]
  have hpL : (0 : ℝ) ≤ (p : ℝ) ^ L := by positivity
  have hx := two_div_nonneg p
  calc (p : ℝ) ^ L * Tw (2 / (p : ℝ)) L
        (∑ k ∈ Finset.Icc 1 D, (A k : PowerSeries ℤ) * fSeries f ^ k)
      ≤ (p : ℝ) ^ L * ∑ k ∈ Finset.Icc 1 D,
          Tw (2 / (p : ℝ)) L ((A k : PowerSeries ℤ) * fSeries f ^ k) :=
        mul_le_mul_of_nonneg_left (Tw_sum_le hx L _ _) hpL
    _ = ∑ k ∈ Finset.Icc 1 D, (p : ℝ) ^ L *
          Tw (2 / (p : ℝ)) L ((A k : PowerSeries ℤ) * fSeries f ^ k) := by
        rw [Finset.mul_sum]
    _ ≤ _ := by
        refine Finset.sum_le_sum fun k hk => ?_
        have hq : wq p L (A k) = (p : ℝ) ^ L * Tw (2 / (p : ℝ)) L (A k : PowerSeries ℤ) :=
          wq_eq_pow_mul_Tw hp _ _ (fun i => by
            have := hA k hk
            by_cases hi : i < L + 1
            · simp [hi]
            · simp only [hi, ↓reduceIte]
              exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega))
        rw [hq]
        calc (p : ℝ) ^ L * Tw (2 / (p : ℝ)) L ((A k : PowerSeries ℤ) * fSeries f ^ k)
            ≤ (p : ℝ) ^ L * (Tw (2 / (p : ℝ)) L (A k : PowerSeries ℤ) *
                Tw (2 / (p : ℝ)) L (fSeries f ^ k)) :=
              mul_le_mul_of_nonneg_left (Tw_mul_le hx L _ _) hpL
          _ ≤ (p : ℝ) ^ L * (Tw (2 / (p : ℝ)) L (A k : PowerSeries ℤ) *
                Tw (2 / (p : ℝ)) L (fSeries f) ^ k) :=
              mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (Tw_pow_le hx L _ k)
                (Tw_nonneg hx L _)) hpL
          _ = _ := by rw [Tw_fSeries]; ring

/-! ### The source polynomial -/

lemma sourceC_coeff (L D : ℕ) (e : ℤ) (f : ℕ → ℕ) (A : ℕ → ℤ[X]) (k : ℕ) :
    (sourceC L D e f A).coeff k =
      (if k ∈ Finset.Icc 1 D then (-e) ^ k • A k else 0) -
        (if k = 0 then truncB L D f A else 0) := by
  unfold sourceC
  rw [Polynomial.coeff_sub, Polynomial.finsetSum_coeff, Polynomial.coeff_C]
  congr 1
  simp only [coeff_monomial]
  rw [Finset.sum_ite_eq']

lemma natDegree_truncB_le (L D : ℕ) (f : ℕ → ℕ) (A : ℕ → ℤ[X]) :
    (truncB L D f A).natDegree ≤ L := by
  rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
  intro n hn
  simp [truncB, PowerSeries.coeff_trunc, Nat.not_lt.mpr (Nat.succ_le_of_lt hn)]

lemma qDegLE_sourceC {L D : ℕ} (e : ℤ) (f : ℕ → ℕ) {A : ℕ → ℤ[X]}
    (hA : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L) :
    QDegLE L (sourceC L D e f A) := by
  intro k
  rw [sourceC_coeff]
  refine (Polynomial.natDegree_sub_le _ _).trans (max_le ?_ ?_)
  · split_ifs with h
    · exact (Polynomial.natDegree_smul_le _ _).trans (hA k h)
    · simp
  · split_ifs
    · exact natDegree_truncB_le L D f A
    · simp

lemma sourceC_coeff_eq_zero {L D : ℕ} (e : ℤ) (f : ℕ → ℕ) (A : ℕ → ℤ[X]) {k : ℕ}
    (hk : D < k) : (sourceC L D e f A).coeff k = 0 := by
  rw [sourceC_coeff]
  have h1 : k ∉ Finset.Icc 1 D := by simp [Finset.mem_Icc]; omega
  have h2 : k ≠ 0 := by omega
  simp [h1, h2]

lemma abs_neg_pow_cast {e : ℤ} (he : e = 1 ∨ e = -1) (k : ℕ) :
    |(((-e) ^ k : ℤ) : ℝ)| = 1 := by
  rcases he with rfl | rfl <;> simp

lemma W_sourceC_le {p : ℕ} {b : ℝ} (hb : 0 ≤ b) {L D : ℕ} {e : ℤ}
    (he : e = 1 ∨ e = -1) (f : ℕ → ℕ) (A : ℕ → ℤ[X]) :
    W p L b (sourceC L D e f A) ≤
      ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * b ^ k + wq p L (truncB L D f A) := by
  have hsplit : sourceC L D e f A =
      ∑ k ∈ Finset.Icc 1 D, monomial k ((-e) ^ k • A k) +
        (-1 : ℤ) • monomial 0 (truncB L D f A) := by
    rw [sourceC, sub_eq_add_neg, neg_one_zsmul, Polynomial.monomial_zero_left]
  rw [hsplit]
  refine (W_add p L hb _ _).trans ?_
  refine add_le_add ?_ ?_
  · refine (W_sum_le p L hb _ _).trans (le_of_eq ?_)
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [W_monomial, wq_smul, abs_neg_pow_cast he, one_mul]
  · rw [W_smul, W_monomial]
    simp

lemma FL_nonneg (p L : ℕ) (f : ℕ → ℕ) : 0 ≤ FL p L f := by
  unfold FL
  positivity

lemma W_sourceC_pow_le {p : ℕ} {L D : ℕ} (e : ℤ) (f : ℕ → ℕ) (A : ℕ → ℤ[X])
    {N : ℝ} (hN : 1 ≤ N) :
    W p L N (sourceC L D e f A) ≤ N ^ D * W p L 1 (sourceC L D e f A) := by
  have hN0 : 0 ≤ N := zero_le_one.trans hN
  rw [W_eq_sum_of (p := p) (L := L) (b := N) (C := sourceC L D e f A)
      (Finset.range (D + 1)) (fun k hk => sourceC_coeff_eq_zero e f A (by
        simp only [Finset.mem_range] at hk
        omega)),
    W_eq_sum_of (p := p) (L := L) (b := 1) (C := sourceC L D e f A)
      (Finset.range (D + 1)) (fun k hk => sourceC_coeff_eq_zero e f A (by
        simp only [Finset.mem_range] at hk
        omega)),
    Finset.mul_sum]
  refine Finset.sum_le_sum fun k hk => ?_
  have hk' : k ≤ D := by simpa [Nat.lt_succ_iff] using hk
  have : N ^ k ≤ N ^ D := pow_le_pow_right₀ hN hk'
  calc wq p L ((sourceC L D e f A).coeff k) * N ^ k
      ≤ wq p L ((sourceC L D e f A).coeff k) * N ^ D :=
        mul_le_mul_of_nonneg_left this (wq_nonneg _ _ _)
    _ = _ := by simp; ring

/-! ### The three parts of the statement -/

lemma normStatement_holds : normStatement := by
  intro p hodd h3 b hb
  have hp : 0 < p := by omega
  refine ⟨fun L C _ => W_nonneg p L hb C, fun L C₁ C₂ _ _ => W_add p L hb C₁ C₂,
    fun L m C _ => W_smul p L b m C, fun hb0 L C _ h => W_eq_zero hp hb0 h,
    fun L₁ L₂ C₁ C₂ h₁ h₂ => ⟨qDegLE_mul h₁ h₂, W_mul_le p hb h₁ h₂⟩,
    fun L C hC => abs_pow_mul_evalC_le hp hb hC⟩

lemma source_bound {p : ℕ} {L D : ℕ} {e : ℤ} (he : e = 1 ∨ e = -1) (f : ℕ → ℕ)
    {A : ℕ → ℤ[X]} (hp : 0 < p) (hA : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L)
    {b : ℝ} (hb : 0 ≤ b) :
    W p L b (sourceC L D e f A) ≤
        ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * (b ^ k + FL p L f ^ k) ∧
      ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * (b ^ k + FL p L f ^ k) ≤
        Vb p L D f A b := by
  have h1 : ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * (b ^ k + FL p L f ^ k) =
      ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * b ^ k +
        ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * FL p L f ^ k := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun k _ => by ring
  refine ⟨?_, ?_⟩
  · rw [h1]
    exact (W_sourceC_le hb he f A).trans (add_le_add le_rfl (wq_truncB_le hp f hA))
  · unfold Vb
    refine Finset.sum_le_sum fun k hk => ?_
    have hk1 : k ≠ 0 := by
      have := (Finset.mem_Icc.mp hk).1
      omega
    exact mul_le_mul_of_nonneg_left (pow_add_pow_le hb (FL_nonneg p L f) hk1)
      (wq_nonneg _ _ _)

lemma boundStatement_holds : boundStatement := by
  intro p hodd h3 L D e he f A hA
  have hp : 0 < p := by omega
  refine ⟨fun b hb => source_bound he f hp hA hb, fun N hN => ?_⟩
  exact W_sourceC_pow_le e f A (by exact_mod_cast hN)

lemma two_pow_le_abs_eval {z : ℤ[X]} {α : ℚ_[2]} {κ : ℕ} {N : ℕ}
    (hα : α = (N : ℚ_[2])) (hc : CertifiedOrder z α κ) (hz : z.eval (N : ℤ) ≠ 0) :
    (2 : ℝ) ^ κ ≤ |((z.eval (N : ℤ) : ℤ) : ℝ)| := by
  unfold CertifiedOrder at hc
  rw [hα, Polynomial.eval_natCast_map] at hc
  have hc' : ‖((z.eval (N : ℤ) : ℤ) : ℚ_[2])‖ ≤ ((2 : ℕ) : ℝ) ^ (-(κ : ℤ)) := by
    simpa [zpow_neg] using hc
  have hd := (Padic.norm_int_le_pow_iff_dvd (p := 2) (z.eval (N : ℤ)) κ).mp hc'
  have hle : (2 : ℤ) ^ κ ≤ |z.eval (N : ℤ)| :=
    Int.le_of_dvd (abs_pos.mpr hz) ((dvd_abs _ _).mpr hd)
  have : ((2 : ℤ) ^ κ : ℤ) ≤ |z.eval (N : ℤ)| := hle
  rw [← Int.cast_abs]
  exact_mod_cast this

lemma integer_ceiling {p : ℕ} (hp : 0 < p) {L D : ℕ} {e : ℤ} {f : ℕ → ℕ} {A : ℕ → ℤ[X]}
    (hA : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L) {κ : ℕ}
    (hκ : CertifiedOrder (Rpoly p L (sourceC L D e f A)).primPart (alpha2 e p f) κ)
    {N : ℕ} (hα : alpha2 e p f = (N : ℚ_[2]))
    (hz : (Rpoly p L (sourceC L D e f A)).primPart.eval (N : ℤ) ≠ 0) :
    (2 : ℝ) ^ κ * ((Rpoly p L (sourceC L D e f A)).content : ℝ) ≤
      W p L (N : ℝ) (sourceC L D e f A) := by
  set R := Rpoly p L (sourceC L D e f A) with hRdef
  have hg0 : 0 ≤ R.content :=
    Int.nonneg_of_normalize_eq_self (Polynomial.normalize_content (p := R))
  have hceil := two_pow_le_abs_eval hα hκ hz
  have hRN : R.eval (N : ℤ) = R.content * R.primPart.eval (N : ℤ) := by
    conv_lhs => rw [Polynomial.eq_C_content_mul_primPart R]
    simp
  have hC := qDegLE_sourceC (L := L) (D := D) e f hA
  have h1 := Rpoly_eval_cast hp hC (N : ℤ)
  have h2 := abs_pow_mul_evalC_le hp (Nat.cast_nonneg N) hC
  rw [← hRdef] at h1
  have h3 : |((R.eval (N : ℤ) : ℤ) : ℝ)| ≤ W p L (N : ℝ) (sourceC L D e f A) := by
    rw [h1]
    simpa using h2
  rw [hRN] at h3
  push_cast at h3
  rw [abs_mul, abs_of_nonneg (by exact_mod_cast hg0 : (0 : ℝ) ≤ (R.content : ℝ))] at h3
  calc (2 : ℝ) ^ κ * (R.content : ℝ) = (R.content : ℝ) * (2 : ℝ) ^ κ := by ring
    _ ≤ (R.content : ℝ) * |((R.primPart.eval (N : ℤ) : ℤ) : ℝ)| :=
        mul_le_mul_of_nonneg_left hceil (by exact_mod_cast hg0)
    _ ≤ _ := h3

lemma Vb_pos {p : ℕ} (hp : 0 < p) {L D : ℕ} {e : ℤ} {f : ℕ → ℕ} {A : ℕ → ℤ[X]}
    (hR : Rpoly p L (sourceC L D e f A) ≠ 0) : 0 < Vb p L D f A 1 := by
  have hF := FL_nonneg p L f
  have hnn : ∀ k ∈ Finset.Icc 1 D, 0 ≤ wq p L (A k) * (1 + FL p L f) ^ k :=
    fun k _ => mul_nonneg (wq_nonneg _ _ _) (by positivity)
  refine lt_of_le_of_ne (Finset.sum_nonneg hnn) ?_
  intro h0
  have h := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp h0.symm
  have hAk : ∀ k ∈ Finset.Icc 1 D, A k = 0 := by
    intro k hk
    have := h k hk
    rcases mul_eq_zero.mp this with h | h
    · exact wq_eq_zero hp h
    · exact absurd h (by positivity)
  apply hR
  have hC : sourceC L D e f A = 0 := by
    simp only [sourceC, truncB]
    rw [Finset.sum_eq_zero (fun k hk => by simp [hAk k hk]),
      Finset.sum_eq_zero (fun k hk => by simp [hAk k hk])]
    simp
  simp [hC, Rpoly]

lemma ceilingStatement_holds : ceilingStatement := by
  intro p hodd h3 L D e he f A hA hR κ hκ
  have hp : 0 < p := by omega
  have hceil : ∀ N : ℕ, alpha2 e p f = (N : ℚ_[2]) →
      (Rpoly p L (sourceC L D e f A)).primPart.eval (N : ℤ) ≠ 0 →
      (2 : ℝ) ^ κ * ((Rpoly p L (sourceC L D e f A)).content : ℝ) ≤
        W p L (N : ℝ) (sourceC L D e f A) :=
    fun N hα hz => integer_ceiling hp hA hκ hα hz
  refine ⟨fun N _ hα hz => hceil N hα hz, ?_, ?_⟩
  · intro b hb hlt N _ hNb ⟨hα, hz⟩
    have h1 := hceil N hα hz
    have h2 := W_mono p L (Nat.cast_nonneg N) hNb (sourceC L D e f A)
    linarith
  · intro hD N hN hα hz
    have h1 := hceil N hα hz
    have hF := FL_nonneg p L f
    have hN1 : (1 : ℝ) ≤ N := by exact_mod_cast hN
    have h2 := (source_bound he f hp hA (Nat.cast_nonneg N)).1.trans
      (source_bound he f hp hA (Nat.cast_nonneg N)).2
    have hV1 := Vb_pos hp hR
    have hr1 : 1 ≤ ((N : ℝ) + FL p L f) / (1 + FL p L f) := by
      rw [le_div_iff₀ (by positivity)]
      linarith
    set r := ((N : ℝ) + FL p L f) / (1 + FL p L f) with hr
    have hNF : (N : ℝ) + FL p L f = r * (1 + FL p L f) := by
      rw [hr, div_mul_cancel₀ _ (by positivity)]
    have h3' : Vb p L D f A (N : ℝ) ≤ r ^ D * Vb p L D f A 1 := by
      unfold Vb
      rw [Finset.mul_sum]
      refine Finset.sum_le_sum fun k hk => ?_
      have hkD : k ≤ D := (Finset.mem_Icc.mp hk).2
      have : r ^ k ≤ r ^ D := pow_le_pow_right₀ hr1 hkD
      rw [hNF, mul_pow]
      have hw := wq_nonneg p L (A k)
      have : 0 ≤ (1 + FL p L f) ^ k := by positivity
      nlinarith [mul_nonneg hw this]
    have h4 : (2 : ℝ) ^ κ * ((Rpoly p L (sourceC L D e f A)).content : ℝ) ≤
        r ^ D * Vb p L D f A 1 := h1.trans (h2.trans h3')
    have h5 : ((2 : ℝ) ^ κ * ((Rpoly p L (sourceC L D e f A)).content : ℝ)) /
        Vb p L D f A 1 ≤ r ^ D := by
      rw [div_le_iff₀ hV1]
      exact h4
    have hD0 : D ≠ 0 := by omega
    have hg0 : 0 ≤ (Rpoly p L (sourceC L D e f A)).content :=
      Int.nonneg_of_normalize_eq_self (Polynomial.normalize_content)
    have hx0 : 0 ≤ ((2 : ℝ) ^ κ * ((Rpoly p L (sourceC L D e f A)).content : ℝ)) /
        Vb p L D f A 1 := by
      have : (0 : ℝ) ≤ ((Rpoly p L (sourceC L D e f A)).content : ℝ) := by
        exact_mod_cast hg0
      positivity
    calc (((2 : ℝ) ^ κ * ((Rpoly p L (sourceC L D e f A)).content : ℝ)) /
          Vb p L D f A 1) ^ ((1 : ℝ) / D)
        ≤ (r ^ D) ^ ((1 : ℝ) / D) :=
          Real.rpow_le_rpow hx0 h5 (by positivity)
      _ = r := by
          rw [one_div]
          exact Real.pow_rpow_inv_natCast (by linarith) hD0

/-- The claim: the graded norm, the source bounds and the ceiling. -/
theorem claim : statement :=
  ⟨normStatement_holds, boundStatement_holds, ceilingStatement_holds⟩

end Collatz.L3498
