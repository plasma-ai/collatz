/-
Collatz/ModelsComputation/L9962_PaidConstantAndEdgeGhosts/Proof.lean --
proof of claim L9962.

Wiki claim: wiki/theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Gaussian binomials: `gb q N m` is defined by the Pascal recursion
  `[N+1, m+1] = q^(m+1) [N, m+1] + [N, m]` over any commutative ring
  (`gb`, `map_gb`), and the homogeneous `q`-binomial theorem
  `prod_(a<N) (y - q^(a+1+s)) = sum_m (-1)^m q^(tri m + s m) [N, m] y^(N-m)`
  is proved by induction on `N` with the shift `s` generalized (`qbin`).
  Over `Polynomial ℤ` the binomials have nonnegative coefficients
  (`gb_nn`), degree at most `m (N - m)` (`natDegree_gb`) and coefficient
  sum `choose N m` (`eval_one_gb`).
* Evaluation at a power of `Y`: `qsum_pos` and `qsum_zero` turn a row
  whose exponents are the bracket exponents plus a constant into the
  evaluated product, which vanishes when the evaluation point hits a
  factor; no negative powers or gcds occur.
* Constant windows: the window `s` makes `Phi(h) = Es s h`
  (`phi_const`); the rows `rowC s n j` (coefficient
  `(-1)^m Y^(shift) [n, m]`) kill every row of the matrix
  (`T0_rowC_sum`), have degree at most `n^2` (`natDegree_rowC_le`) and
  coefficient-sum at most `2^n` (`coeffNorm_rowC_le`), and have first
  nonzero column `j`, so their values at 8/9 are independent by the
  triangular pivot lemma (`linIndep_of_pivots`, `family_const`).
* Edge defect: only the entry `(1, 2n)` differs from the zero word
  (`phi_edge`, `kernelMatrix_edge_ne`, `kernelMatrix_edge_eq`); the
  rows `Z^(j)`, `j < n`, do not meet it; the vector `U` has response
  `Y^a D` in row 1 and `0` elsewhere (`T0_Ucol_sum`); and the
  replacement row `W = D' Z - (-1)^n Y^s U` is killed exactly
  (`edge_split`, `edge_kernel`, using `D = (1 - Y) D'` and
  `s + a = b`). Degree (`natDegree_Wcol_le`), coefficient-sum
  (`coeffNorm_Wcol_le`, by coefficientwise domination `Dom`) and
  independence by the last coordinate (`linIndep_edge`) follow, and
  `family_edge` assembles the family.
* Homogenization: `homog_exists` produces the integer vector
  `9^K R(8/9)` with `|.| <= 9^K ||R||_1`; `family_of` transfers the
  kernel equation and the row bound to the original kernel, and
  `surplus_const`/`surplus_edge` evaluate `V - log2(5 ||r|| 3^E)` against
  the explicit quadratic, positive since `log2 3 < 8/5` and `log2 5 < 3`.
-/
import Collatz.ModelsComputation.L9962_PaidConstantAndEdgeGhosts.Statement

namespace Collatz.L9962

/-- The triangular numbers `tri m = m (m + 1) / 2`. -/
def tri : ℕ → ℕ
  | 0 => 0
  | m + 1 => tri m + (m + 1)

theorem two_mul_tri (m : ℕ) : 2 * tri m = m * (m + 1) := by
  induction m with
  | zero => rfl
  | succ m ih => simp only [tri]; nlinarith

/-- The Gaussian binomial coefficient `[N, m]_q`, by the Pascal recursion
`[N+1, m+1] = q^(m+1) [N, m+1] + [N, m]`. -/
def gb {R : Type*} [CommRing R] (q : R) : ℕ → ℕ → R
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | _ + 1, 0 => 1
  | N + 1, m + 1 => q ^ (m + 1) * gb q N (m + 1) + gb q N m

theorem gb_zero_right {R : Type*} [CommRing R] (q : R) (N : ℕ) : gb q N 0 = 1 := by
  cases N <;> rfl

theorem gb_eq_zero {R : Type*} [CommRing R] (q : R) :
    ∀ N m : ℕ, N < m → gb q N m = 0
  | 0, 0, h => absurd h (by omega)
  | 0, _ + 1, _ => rfl
  | N + 1, 0, h => absurd h (by omega)
  | N + 1, m + 1, h => by
    simp only [gb]
    rw [gb_eq_zero q N (m + 1) (by omega), gb_eq_zero q N m (by omega)]
    simp

theorem gb_self {R : Type*} [CommRing R] (q : R) : ∀ N : ℕ, gb q N N = 1
  | 0 => rfl
  | N + 1 => by
    simp only [gb]
    rw [gb_eq_zero q N (N + 1) (by omega), gb_self q N]
    simp

theorem map_gb {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (q : R) :
    ∀ N m : ℕ, f (gb q N m) = gb (f q) N m
  | 0, 0 => by simp [gb]
  | 0, _ + 1 => by simp [gb]
  | _ + 1, 0 => by simp [gb]
  | N + 1, m + 1 => by
    simp only [gb, map_add, map_mul, map_pow, map_gb f q N (m + 1), map_gb f q N m]

/-- The `q`-binomial theorem in homogeneous form. -/
theorem qbin {R : Type*} [CommRing R] (q y : R) :
    ∀ N s : ℕ, ∏ a ∈ Finset.range N, (y - q ^ (a + 1 + s)) =
      ∑ m ∈ Finset.range (N + 1),
        (-1) ^ m * q ^ (tri m + s * m) * gb q N m * y ^ (N - m)
  | 0, s => by simp [gb, tri]
  | N + 1, s => by
    rw [Finset.prod_range_succ']
    have ih := qbin q y N (s + 1)
    have e : ∀ a, a + 1 + 1 + s = a + 1 + (s + 1) := fun a => by ring
    simp only [e, ih]
    rw [Finset.sum_mul, Finset.sum_range_succ' _ (N + 1)]
    have h1 : ∀ m ∈ Finset.range (N + 1),
        (-1) ^ m * q ^ (tri m + (s + 1) * m) * gb q N m * y ^ (N - m) * (y - q ^ (0 + 1 + s))
          = (-1) ^ m * q ^ (tri m + (s + 1) * m) * gb q N m * y ^ (N + 1 - m)
            - q ^ (0 + 1 + s) * ((-1) ^ m * q ^ (tri m + (s + 1) * m) * gb q N m * y ^ (N - m)) := by
      intro m hm
      have hm' : m ≤ N := by simpa [Nat.lt_succ_iff] using hm
      have : N + 1 - m = (N - m) + 1 := by omega
      rw [this, pow_succ]; ring
    rw [Finset.sum_congr rfl h1, Finset.sum_sub_distrib]
    have h2 : ∑ m ∈ Finset.range (N + 1),
        (-1) ^ m * q ^ (tri m + (s + 1) * m) * gb q N m * y ^ (N + 1 - m)
        = (-1) ^ 0 * q ^ (tri 0 + (s + 1) * 0) * gb q N 0 * y ^ (N + 1 - 0)
          + ∑ m ∈ Finset.range (N + 1),
            (-1) ^ (m + 1) * q ^ (tri (m + 1) + (s + 1) * (m + 1)) * gb q N (m + 1) * y ^ (N - m) := by
      rw [Finset.sum_range_succ' _ N, Finset.sum_range_succ _ N,
        gb_eq_zero q N (N + 1) (by omega)]
      simp only [mul_zero, zero_mul, add_zero, Nat.add_sub_add_right]
      ring
    rw [h2, add_sub_assoc, ← Finset.sum_sub_distrib, add_comm]
    congr 1
    · apply Finset.sum_congr rfl
      intro m hm
      simp only [gb, tri]
      have : (-1 : R) ^ (m + 1) = -((-1) ^ m) := by rw [pow_succ]; ring
      have h4 : q ^ (tri m + (m + 1) + s * (m + 1)) =
          q ^ (0 + 1 + s) * q ^ (tri m + (s + 1) * m) := by
        rw [← pow_add]; congr 1; ring
      have h5 : q ^ (tri m + (m + 1) + s * (m + 1)) * q ^ (m + 1) =
          q ^ (tri m + (m + 1) + (s + 1) * (m + 1)) := by
        rw [← pow_add]; congr 1; ring
      rw [this, Nat.add_sub_add_right, ← h5]
      rw [h4]
      ring
    · simp [gb_zero_right, tri]

open Polynomial

/-- Coefficientwise nonnegativity. -/
def NN (p : Polynomial ℤ) : Prop := ∀ i, 0 ≤ p.coeff i

/-- Coefficientwise domination of `p` by `q`. -/
def Dom (p q : Polynomial ℤ) : Prop := ∀ i, |p.coeff i| ≤ q.coeff i

theorem NN.add {p q : Polynomial ℤ} (hp : NN p) (hq : NN q) : NN (p + q) := fun i => by
  rw [coeff_add]; exact add_nonneg (hp i) (hq i)

theorem NN.mul {p q : Polynomial ℤ} (hp : NN p) (hq : NN q) : NN (p * q) := fun i => by
  rw [coeff_mul]
  exact Finset.sum_nonneg fun x _ => mul_nonneg (hp _) (hq _)

theorem NN.X_pow (k : ℕ) : NN (X ^ k : Polynomial ℤ) := fun i => by
  rw [coeff_X_pow]; split_ifs <;> norm_num

theorem NN.one : NN (1 : Polynomial ℤ) := by
  simpa using NN.X_pow 0

theorem NN.zero : NN (0 : Polynomial ℤ) := fun i => by simp

theorem NN.sum {ι : Type*} (s : Finset ι) {f : ι → Polynomial ℤ} (h : ∀ i ∈ s, NN (f i)) :
    NN (∑ i ∈ s, f i) := fun m => by
  rw [finsetSum_coeff]; exact Finset.sum_nonneg fun i hi => h i hi m

theorem NN.prod {ι : Type*} (s : Finset ι) {f : ι → Polynomial ℤ} (h : ∀ i ∈ s, NN (f i)) :
    NN (∏ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using NN.one
  | insert a s ha ih =>
    rw [Finset.prod_insert ha]
    exact (h a (Finset.mem_insert_self a s)).mul
      (ih fun i hi => h i (Finset.mem_insert_of_mem hi))

theorem Dom.nn {p q : Polynomial ℤ} (h : Dom p q) : NN q := fun i =>
  le_trans (abs_nonneg _) (h i)

theorem Dom.of_nn {p : Polynomial ℤ} (h : NN p) : Dom p p := fun i => by
  rw [abs_of_nonneg (h i)]

theorem Dom.add {p₁ p₂ q₁ q₂ : Polynomial ℤ} (h₁ : Dom p₁ q₁) (h₂ : Dom p₂ q₂) :
    Dom (p₁ + p₂) (q₁ + q₂) := fun i => by
  rw [coeff_add, coeff_add]
  exact le_trans (abs_add_le _ _) (add_le_add (h₁ i) (h₂ i))

theorem Dom.neg {p q : Polynomial ℤ} (h : Dom p q) : Dom (-p) q := fun i => by
  rw [coeff_neg, abs_neg]; exact h i

theorem Dom.sub {p₁ p₂ q₁ q₂ : Polynomial ℤ} (h₁ : Dom p₁ q₁) (h₂ : Dom p₂ q₂) :
    Dom (p₁ - p₂) (q₁ + q₂) := by
  rw [sub_eq_add_neg]; exact h₁.add h₂.neg

theorem Dom.mul {p₁ p₂ q₁ q₂ : Polynomial ℤ} (h₁ : Dom p₁ q₁) (h₂ : Dom p₂ q₂) :
    Dom (p₁ * p₂) (q₁ * q₂) := fun i => by
  rw [coeff_mul, coeff_mul]
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) (Finset.sum_le_sum fun x _ => ?_)
  rw [abs_mul]
  exact mul_le_mul (h₁ _) (h₂ _) (abs_nonneg _) ((abs_nonneg _).trans (h₁ _))

theorem Dom.zero_left (q : Polynomial ℤ) (h : NN q) : Dom 0 q := fun i => by
  simpa using h i

theorem Dom.neg_one_pow_mul (k : ℕ) {p q : Polynomial ℤ} (h : Dom p q) :
    Dom ((-1) ^ k * p) q := by
  rcases neg_one_pow_eq_or (Polynomial ℤ) k with hk | hk <;> rw [hk]
  · simpa using h
  · simpa using h.neg

theorem Dom.X_pow_mul (k : ℕ) {p q : Polynomial ℤ} (h : Dom p q) :
    Dom (X ^ k * p) (X ^ k * q) := by
  simpa using (Dom.of_nn (NN.X_pow k)).mul h

theorem coeffNorm_le_eval_one {p q : Polynomial ℤ} (h : Dom p q) :
    coeffNorm p ≤ q.eval 1 := by
  have hq := h.nn
  unfold coeffNorm
  rw [eval_eq_sum_range]
  simp only [one_pow, mul_one]
  have hsub : p.support ⊆ Finset.range (q.natDegree + 1) := by
    intro m hm
    rw [Finset.mem_range, Nat.lt_succ_iff]
    apply le_natDegree_of_ne_zero
    intro h0
    have := h m
    rw [h0] at this
    have h1 : p.coeff m = 0 := abs_nonpos_iff.mp this
    exact (mem_support_iff.mp hm) h1
  calc ∑ m ∈ p.support, |p.coeff m| ≤ ∑ m ∈ p.support, q.coeff m :=
        Finset.sum_le_sum fun m _ => h m
    _ ≤ ∑ m ∈ Finset.range (q.natDegree + 1), q.coeff m :=
        Finset.sum_le_sum_of_subset_of_nonneg hsub fun m _ _ => hq m

theorem gb_nn : ∀ N m : ℕ, NN (gb (X : Polynomial ℤ) N m)
  | 0, 0 => by simpa [gb] using NN.one
  | 0, _ + 1 => by simpa [gb] using NN.zero
  | _ + 1, 0 => by simpa [gb] using NN.one
  | N + 1, m + 1 => by
    simp only [gb]
    exact ((NN.X_pow _).mul (gb_nn N (m + 1))).add (gb_nn N m)

theorem natDegree_gb : ∀ N m : ℕ, (gb (X : Polynomial ℤ) N m).natDegree ≤ m * (N - m)
  | 0, 0 => by simp [gb]
  | 0, _ + 1 => by simp [gb]
  | _ + 1, 0 => by simp [gb]
  | N + 1, m + 1 => by
    simp only [gb]
    refine natDegree_add_le_of_degree_le ?_ ?_
    · rcases le_or_gt (m + 1) N with h | h
      · refine (natDegree_mul_le_of_le (natDegree_X_pow_le (m + 1))
          (natDegree_gb N (m + 1))).trans ?_
        have : N + 1 - (m + 1) = N - (m + 1) + 1 := by omega
        rw [this]; nlinarith
      · rw [gb_eq_zero _ N (m + 1) h]; simp
    · refine (natDegree_gb N m).trans ?_
      have : N + 1 - (m + 1) = N - m := by omega
      rw [this]; nlinarith

theorem eval_one_gb (N m : ℕ) : (gb (X : Polynomial ℤ) N m).eval 1 = (N.choose m : ℤ) := by
  have key : ∀ N m : ℕ, gb (1 : ℤ) N m = (N.choose m : ℤ) := by
    intro N
    induction N with
    | zero => intro m; cases m <;> simp [gb]
    | succ N ih =>
      intro m
      cases m with
      | zero => simp [gb]
      | succ m => simp only [gb, ih, one_pow, one_mul, Nat.choose_succ_succ, Nat.cast_add]; ring
  have := map_gb (evalRingHom (1 : ℤ)) (X : Polynomial ℤ) N m
  simp only [coe_evalRingHom, eval_X] at this
  rw [this, key]

theorem gb_dom (N m : ℕ) : Dom (gb (X : Polynomial ℤ) N m) (gb (X : Polynomial ℤ) N m) :=
  Dom.of_nn (gb_nn N m)

theorem qsum_pos (N s ye d : ℕ) (ex : ℕ → ℕ)
    (h : ∀ m ≤ N, (ex m : ℤ) = ((tri m + s * m + ye * (N - m) : ℕ) : ℤ) + d) :
    ∑ m ∈ Finset.range (N + 1), (-1 : Polynomial ℤ) ^ m * (X ^ ex m * gb X N m) =
      X ^ d * ∏ a ∈ Finset.range N, (X ^ ye - X ^ (a + 1 + s)) := by
  rw [qbin X (X ^ ye) N s, Finset.mul_sum]
  refine Finset.sum_congr rfl fun m hm => ?_
  have hm' : m ≤ N := by simpa [Nat.lt_succ_iff] using Finset.mem_range.mp hm
  have e : ex m = d + (tri m + s * m + ye * (N - m)) := by
    have := h m hm'
    omega
  rw [e, ← pow_mul, pow_add, pow_add, pow_add]
  ring

theorem qsum_zero (N s ye : ℕ) (h1 : s + 1 ≤ ye) (h2 : ye ≤ s + N) (ex : ℕ → ℕ) (c : ℤ)
    (h : ∀ m ≤ N, (ex m : ℤ) = ((tri m + s * m + ye * (N - m) : ℕ) : ℤ) + c) :
    ∑ m ∈ Finset.range (N + 1), (-1 : Polynomial ℤ) ^ m * (X ^ ex m * gb X N m) = 0 := by
  have hP : ∏ a ∈ Finset.range N, (X ^ ye - X ^ (a + 1 + s) : Polynomial ℤ) = 0 := by
    apply Finset.prod_eq_zero (i := ye - s - 1)
    · rw [Finset.mem_range]; omega
    · have : ye - s - 1 + 1 + s = ye := by omega
      rw [this, sub_self]
  rcases le_or_gt 0 c with hc | hc
  · obtain ⟨d, rfl⟩ := Int.eq_ofNat_of_zero_le hc
    rw [qsum_pos N s ye d ex h, hP, mul_zero]
  · obtain ⟨d, hd⟩ := Int.eq_ofNat_of_zero_le (neg_nonneg.mpr hc.le)
    have h' : ∀ m ≤ N, (ex m + d : ℕ) = tri m + s * m + ye * (N - m) := by
      intro m hm
      have := h m hm
      zify
      omega
    have key : (X : Polynomial ℤ) ^ d * ∑ m ∈ Finset.range (N + 1),
        (-1 : Polynomial ℤ) ^ m * (X ^ ex m * gb X N m) = 0 := by
      rw [← hP, qbin X (X ^ ye) N s, Finset.mul_sum]
      refine Finset.sum_congr rfl fun m hm => ?_
      have hm' : m ≤ N := by simpa [Nat.lt_succ_iff] using Finset.mem_range.mp hm
      have e := h' m hm'
      have e2 : (X : Polynomial ℤ) ^ d * X ^ ex m =
          X ^ (tri m + s * m) * X ^ (ye * (N - m)) := by
        rw [← pow_add, add_comm d, e, pow_add]
      rw [← pow_mul]
      linear_combination ((-1) ^ m * gb X N m) * e2
    rcases mul_eq_zero.mp key with h0 | h0
    · exact absurd h0 (pow_ne_zero _ X_ne_zero)
    · exact h0

/-- The exponent `Es s h = h (h - 1) / 2 + s h`. -/
def Es (s : ℕ) (h : ℤ) : ℤ := h * (h - 1) / 2 + s * h

theorem two_mul_Es (s : ℕ) (h : ℤ) : 2 * Es s h = h * (h - 1) + 2 * s * h := by
  unfold Es
  have := Int.mul_ediv_cancel' (Int.even_mul_pred_self h).two_dvd
  linarith

theorem Es_nonneg {s : ℕ} (hs : s ≤ 1) (h : ℤ) : 0 ≤ Es s h := by
  have := two_mul_Es s h
  interval_cases s
  · simp at this
    rcases le_or_gt h 0 with h0 | h0 <;> nlinarith
  · simp at this
    rcases le_or_gt h (-1) with h0 | h0 <;> nlinarith

/-- The kernel matrix of a constant window, `T_(i,k) = Y^(Es s (i + 1 - k))`. -/
noncomputable def T0 (s i k : ℕ) : Polynomial ℤ :=
  X ^ (Es s ((i : ℤ) + 1 - k)).toNat

/-- The shift exponent of the constant-window row `j`. -/
def exC (s n j m : ℕ) : ℕ := if s ≤ j then (j - s) * (n - m) else m

/-- The constant-window kernel row `j`, indexed by column. -/
noncomputable def rowC (s n j k : ℕ) : Polynomial ℤ :=
  if j ≤ k then (-1) ^ (k - j) * (X ^ exC s n j (k - j) * gb X n (k - j)) else 0

theorem rowC_eq_zero_of_lt (s n j k : ℕ) (h : k < j) : rowC s n j k = 0 := by
  simp [rowC, not_le.mpr h]

theorem rowC_eq_zero_of_gt (s n j k : ℕ) (h : j + n < k) : rowC s n j k = 0 := by
  unfold rowC
  split_ifs with h1
  · rw [gb_eq_zero _ n (k - j) (by omega)]; simp
  · rfl

theorem T0_rowC_sum (s n j i : ℕ) (hs : s ≤ 1) (hj : j ≤ n) (hi : i < n) :
    ∑ k ∈ Finset.range (2 * n + 1), T0 s i k * rowC s n j k = 0 := by
  have hsub : Finset.Ico j (j + n + 1) ⊆ Finset.range (2 * n + 1) := by
    intro k hk
    rw [Finset.mem_Ico] at hk
    rw [Finset.mem_range]; omega
  rw [← Finset.sum_subset hsub]
  · rw [Finset.sum_Ico_eq_sum_range]
    have e : j + n + 1 - j = n + 1 := by omega
    rw [e]
    have key : ∀ m ∈ Finset.range (n + 1), T0 s i (j + m) * rowC s n j (j + m) =
        (-1) ^ m * (X ^ ((Es s ((i : ℤ) + 1 - ((j + m : ℕ) : ℤ))).toNat + exC s n j m) *
          gb X n m) := by
      intro m _
      simp only [T0, rowC, le_add_iff_nonneg_right, zero_le, ite_true, Nat.add_sub_cancel_left]
      rw [pow_add]; ring
    rw [Finset.sum_congr rfl key]
    refine qsum_zero n s (i + 1 + s) (by omega) (by omega) _
      ((tri (i + 1 + s) : ℤ) - ((i + 1 + s : ℕ) : ℤ) + (tri j : ℤ)
        - ((i + 1 + s : ℕ) : ℤ) * j + ((j : ℤ) - s) * n - ((i + 1 + s : ℕ) : ℤ) * n
        + (if s ≤ j then 0 else n)) ?_
    intro m hm
    have hE := Es_nonneg hs ((i : ℤ) + 1 - ((j + m : ℕ) : ℤ))
    have hE2 := two_mul_Es s ((i : ℤ) + 1 - ((j + m : ℕ) : ℤ))
    have t1 := two_mul_tri m
    have t2 := two_mul_tri (i + 1 + s)
    have t3 := two_mul_tri j
    have t1' : 2 * (tri m : ℤ) = m * (m + 1) := by exact_mod_cast t1
    have t2' : 2 * (tri (i + 1 + s) : ℤ) = (i + 1 + s : ℕ) * ((i + 1 + s : ℕ) + 1) := by
      exact_mod_cast t2
    have t3' : 2 * (tri j : ℤ) = j * (j + 1) := by exact_mod_cast t3
    have hnm : ((n - m : ℕ) : ℤ) = (n : ℤ) - m := Nat.cast_sub hm
    unfold exC
    split_ifs with hsj
    · rw [Nat.cast_add, Int.toNat_of_nonneg hE, Nat.cast_mul, Nat.cast_sub hsj, Nat.cast_sub hm]
      push_cast
      push_cast at hE2 t2'
      rw [hnm]
      rcases (by omega : s = 0 ∨ s = 1) with rfl | rfl <;> push_cast at * <;> nlinarith
    · rw [Nat.cast_add, Int.toNat_of_nonneg hE]
      push_cast
      push_cast at hE2 t2'
      rw [hnm]
      rcases (by omega : s = 0 ∨ s = 1) with rfl | rfl <;> push_cast at * <;> nlinarith
  · intro k _ hk
    rw [Finset.mem_Ico, not_and_or] at hk
    simp only [T0]
    rcases hk with hk | hk
    · rw [rowC_eq_zero_of_lt s n j k (by omega), mul_zero]
    · rw [rowC_eq_zero_of_gt s n j k (by omega), mul_zero]

theorem wordSum_add (eps : ℕ → ℕ) (M d : ℕ) :
    wordSum eps (M + d) = wordSum eps M + ∑ a ∈ Finset.range d, (eps (M + a) : ℤ) := by
  unfold wordSum
  rw [Finset.sum_range_add]

theorem wordSum_sub (eps : ℕ → ℕ) (M d : ℕ) (hd : d ≤ M) :
    wordSum eps M = wordSum eps (M - d) + ∑ a ∈ Finset.range d, (eps (M - d + a) : ℤ) := by
  have := wordSum_add eps (M - d) d
  rwa [Nat.sub_add_cancel hd] at this

/-- On the window, the prefix count grows by `s` per step. -/
theorem wordSum_window (eps : ℕ → ℕ) (n s : ℕ)
    (hw : ∀ a, 6 * n + 1 ≤ a → a ≤ 9 * n - 1 → eps a = s) (h : ℤ)
    (h1 : 1 - 2 * (n : ℤ) ≤ h) (h2 : h ≤ n) (hn : 1 ≤ n) :
    wordSum eps (8 * n + h).toNat - wordSum eps (8 * n) = s * h := by
  rcases le_or_gt 0 h with h0 | h0
  · obtain ⟨d, rfl⟩ := Int.eq_ofNat_of_zero_le h0
    have e : (8 * (n : ℤ) + d).toNat = 8 * n + d := by omega
    rw [e, wordSum_add]
    have : ∑ a ∈ Finset.range d, (eps (8 * n + a) : ℤ) = d * s := by
      rw [Finset.sum_congr rfl (g := fun _ => (s : ℤ))]
      · simp
      · intro a ha
        rw [Finset.mem_range] at ha
        rw [hw (8 * n + a) (by omega) (by omega)]
    rw [this]; ring
  · obtain ⟨d, hd⟩ := Int.eq_ofNat_of_zero_le (neg_nonneg.mpr h0.le)
    have e : (8 * (n : ℤ) + h).toNat = 8 * n - d := by omega
    rw [e, wordSum_sub eps (8 * n) d (by omega)]
    have : ∑ a ∈ Finset.range d, (eps (8 * n - d + a) : ℤ) = d * s := by
      rw [Finset.sum_congr rfl (g := fun _ => (s : ℤ))]
      · simp
      · intro a ha
        rw [Finset.mem_range] at ha
        rw [hw (8 * n - d + a) (by omega) (by omega)]
    rw [this]
    have : h = -(d : ℤ) := by omega
    rw [this]; ring

theorem phi_const (eps : ℕ → ℕ) (n s : ℕ)
    (hw : ∀ a, 6 * n + 1 ≤ a → a ≤ 9 * n - 1 → eps a = s) (h : ℤ)
    (h1 : 1 - 2 * (n : ℤ) ≤ h) (h2 : h ≤ n) (hn : 1 ≤ n) : phi eps n h = Es s h := by
  unfold phi Es
  have := wordSum_window eps n s hw h h1 h2 hn
  linarith

theorem phi_edge (eps : ℕ → ℕ) (n : ℕ)
    (hw1 : eps (6 * n + 1) = 1) (hw0 : ∀ a, 6 * n + 2 ≤ a → a ≤ 9 * n - 1 → eps a = 0)
    (h : ℤ) (h1 : 1 - 2 * (n : ℤ) ≤ h) (h2 : h ≤ n) (hn : 1 ≤ n) :
    phi eps n h = Es 0 h - (if h = 1 - 2 * (n : ℤ) then 1 else 0) := by
  unfold phi Es
  rcases le_or_gt 0 h with h0 | h0
  · obtain ⟨d, rfl⟩ := Int.eq_ofNat_of_zero_le h0
    have e : (8 * (n : ℤ) + d).toNat = 8 * n + d := by omega
    rw [e, wordSum_add]
    have : ∑ a ∈ Finset.range d, (eps (8 * n + a) : ℤ) = 0 := by
      apply Finset.sum_eq_zero
      intro a ha
      rw [Finset.mem_range] at ha
      rw [hw0 (8 * n + a) (by omega) (by omega)]; rfl
    rw [this, if_neg (by omega)]
    simp
  · obtain ⟨d, hd⟩ := Int.eq_ofNat_of_zero_le (neg_nonneg.mpr h0.le)
    have e : (8 * (n : ℤ) + h).toNat = 8 * n - d := by omega
    have hh : h = -(d : ℤ) := by omega
    rw [e]
    have key : wordSum eps (8 * n) - wordSum eps (8 * n - d) =
        if d = 2 * n - 1 then 1 else 0 := by
      rw [wordSum_sub eps (8 * n) d (by omega)]
      simp only [add_sub_cancel_left]
      by_cases hd2 : d = 2 * n - 1
      · rw [if_pos hd2]
        have hd3 : d = (2 * n - 2) + 1 := by omega
        rw [hd3, Finset.sum_range_succ']
        have z : ∑ a ∈ Finset.range (2 * n - 2), (eps (8 * n - (2 * n - 2 + 1) + (a + 1)) : ℤ) = 0 := by
          apply Finset.sum_eq_zero
          intro a ha
          rw [Finset.mem_range] at ha
          rw [hw0 _ (by omega) (by omega)]; rfl
        rw [z]
        have : 8 * n - (2 * n - 2 + 1) + 0 = 6 * n + 1 := by omega
        rw [this, hw1]; simp
      · rw [if_neg hd2]
        apply Finset.sum_eq_zero
        intro a ha
        rw [Finset.mem_range] at ha
        rw [hw0 _ (by omega) (by omega)]; rfl
    have hdd : (h = 1 - 2 * (n : ℤ)) ↔ d = 2 * n - 1 := by omega
    by_cases hc : h = 1 - 2 * (n : ℤ)
    · rw [if_pos hc]
      rw [if_pos (hdd.mp hc)] at key
      simp only [Nat.cast_zero, zero_mul, add_zero]
      linarith
    · rw [if_neg hc]
      rw [if_neg (fun h' => hc (hdd.mpr h'))] at key
      simp only [Nat.cast_zero, zero_mul, add_zero]
      linarith

theorem kernelMatrix_const (eps : ℕ → ℕ) (n s : ℕ)
    (hw : ∀ a, 6 * n + 1 ≤ a → a ≤ 9 * n - 1 → eps a = s) (hn : 1 ≤ n)
    (i : Fin n) (k : Fin (2 * n + 1)) : kernelMatrix eps n i k = T0 s i k := by
  have hi := i.isLt
  have hk := k.isLt
  unfold kernelMatrix T0
  rw [phi_const eps n s hw _ (by omega) (by omega) hn]

theorem kernelMatrix_edge_ne (eps : ℕ → ℕ) (n : ℕ)
    (hw1 : eps (6 * n + 1) = 1) (hw0 : ∀ a, 6 * n + 2 ≤ a → a ≤ 9 * n - 1 → eps a = 0)
    (hn : 1 ≤ n) (i : Fin n) (k : Fin (2 * n + 1))
    (hc : ¬ ((i : ℕ) = 0 ∧ (k : ℕ) = 2 * n)) : kernelMatrix eps n i k = T0 0 i k := by
  have hi := i.isLt
  have hk := k.isLt
  unfold kernelMatrix T0
  rw [phi_edge eps n hw1 hw0 _ (by omega) (by omega) hn]
  have e1 : ¬ ((i : ℤ) + 1 - k) = 1 - 2 * (n : ℤ) := by
    intro h; apply hc; omega
  rw [if_neg e1]
  simp

/-- The exponent of the changed entry. -/
def bEdge (n : ℕ) : ℕ := 2 * n ^ 2 - n - 1

theorem bEdge_cast (n : ℕ) (hn : 1 ≤ n) : (bEdge n : ℤ) = 2 * (n : ℤ) ^ 2 - n - 1 := by
  unfold bEdge
  have : n + 1 ≤ 2 * n ^ 2 := by nlinarith
  rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega)]
  push_cast; ring

theorem kernelMatrix_edge_eq (eps : ℕ → ℕ) (n : ℕ)
    (hw1 : eps (6 * n + 1) = 1) (hw0 : ∀ a, 6 * n + 2 ≤ a → a ≤ 9 * n - 1 → eps a = 0)
    (hn : 1 ≤ n) (i : Fin n) (k : Fin (2 * n + 1))
    (hc : (i : ℕ) = 0 ∧ (k : ℕ) = 2 * n) :
    kernelMatrix eps n i k = X ^ bEdge n ∧ T0 0 i k = X ^ (bEdge n + 1) := by
  have hi := i.isLt
  have hk := k.isLt
  have e1 : ((i : ℤ) + 1 - k) = 1 - 2 * (n : ℤ) := by omega
  have hEs : Es 0 ((i : ℤ) + 1 - k) = 2 * (n : ℤ) ^ 2 - n := by
    have := two_mul_Es 0 ((i : ℤ) + 1 - k)
    rw [e1] at this ⊢
    push_cast at this
    nlinarith
  have hb := bEdge_cast n hn
  constructor
  · unfold kernelMatrix
    rw [phi_edge eps n hw1 hw0 _ (by omega) (by omega) hn, if_pos e1, hEs]
    congr 1
    omega
  · unfold T0
    rw [hEs]
    congr 1
    omega

theorem homog_exists (p : Polynomial ℤ) (K : ℕ) (hK : p.natDegree ≤ K) :
    ∃ z : ℤ, (z : ℚ) = 9 ^ K * aeval (8 / 9 : ℚ) p ∧ |z| ≤ 9 ^ K * coeffNorm p := by
  refine ⟨∑ m ∈ Finset.range (K + 1), p.coeff m * (8 ^ m * 9 ^ (K - m)), ?_, ?_⟩
  · rw [aeval_eq_sum_range' (Nat.lt_succ_of_le hK), Finset.mul_sum]
    push_cast
    refine Finset.sum_congr rfl fun m hm => ?_
    have hm' : m ≤ K := by simpa [Nat.lt_succ_iff] using Finset.mem_range.mp hm
    rw [zsmul_eq_mul, div_pow]
    have : (9 : ℚ) ^ K = 9 ^ m * 9 ^ (K - m) := by rw [← pow_add]; congr 1; omega
    rw [this]
    field_simp
  · have hsub : p.support ⊆ Finset.range (K + 1) := by
      intro m hm
      rw [Finset.mem_range, Nat.lt_succ_iff]
      exact (le_natDegree_of_mem_supp m hm).trans hK
    have hn : coeffNorm p = ∑ m ∈ Finset.range (K + 1), |p.coeff m| := by
      unfold coeffNorm
      apply Finset.sum_subset hsub
      intro m _ hm
      rw [notMem_support_iff.mp hm]; simp
    rw [hn, Finset.mul_sum]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun m hm => ?_)
    have hm' : m ≤ K := by simpa [Nat.lt_succ_iff] using Finset.mem_range.mp hm
    rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℤ) ≤ 8 ^ m * 9 ^ (K - m))]
    have h89 : (8 : ℤ) ^ m * 9 ^ (K - m) ≤ 9 ^ K := by
      have : (9 : ℤ) ^ K = 9 ^ m * 9 ^ (K - m) := by rw [← pow_add]; congr 1; omega
      rw [this]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by norm_num) (by norm_num) m)
        (by positivity)
    nlinarith [abs_nonneg (p.coeff m)]

theorem linIndep_of_pivots {ι κ : Type*} [Fintype ι] [Fintype κ] (v : ι → κ → ℚ)
    (piv : ι → κ) (ord : ι → ℕ) (h1 : ∀ j, v j (piv j) ≠ 0)
    (h2 : ∀ j j', j ≠ j' → v j' (piv j) ≠ 0 → ord j' < ord j) :
    LinearIndependent ℚ v := by
  classical
  rw [Fintype.linearIndependent_iff]
  intro c hc
  have key : ∀ N : ℕ, ∀ j, ord j = N → c j = 0 := by
    intro N
    induction N using Nat.strong_induction_on with
    | _ N ih =>
      intro j hj
      have h := congrFun hc (piv j)
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at h
      rw [Finset.sum_eq_single j] at h
      · rcases mul_eq_zero.mp h with h0 | h0
        · exact h0
        · exact absurd h0 (h1 j)
      · intro j' _ hne
        by_cases hv : v j' (piv j) = 0
        · rw [hv, mul_zero]
        · have := h2 j j' (Ne.symm hne) hv
          rw [ih (ord j') (hj ▸ this) j' rfl, zero_mul]
      · intro hj'; exact absurd (Finset.mem_univ j) hj'
  exact fun j => key _ j rfl

theorem logb_two_three_lt : Real.logb 2 3 < 8 / 5 := by
  have h1 : Real.logb 2 ((3 : ℝ) ^ 5) = 5 * Real.logb 2 3 := by
    rw [Real.logb_pow]; norm_num
  have h2 : Real.logb 2 ((2 : ℝ) ^ 8) = 8 := by
    rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]; norm_num
  have h3 : Real.logb 2 ((3 : ℝ) ^ 5) < Real.logb 2 ((2 : ℝ) ^ 8) :=
    Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
  linarith

theorem logb_two_five_lt : Real.logb 2 5 < 3 := by
  have h2 : Real.logb 2 ((2 : ℝ) ^ 3) = 3 := by
    rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]; norm_num
  have h3 : Real.logb 2 (5 : ℝ) < Real.logb 2 ((2 : ℝ) ^ 3) :=
    Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
  linarith

theorem logb_two_three_pos : 0 < Real.logb 2 3 :=
  Real.logb_pos (by norm_num) (by norm_num)

theorem logb_le_of_le {x y : ℝ} (hx : 0 ≤ x) (hxy : x ≤ y) (hy : 1 ≤ y) :
    Real.logb 2 x ≤ Real.logb 2 y := by
  rcases eq_or_lt_of_le hx with h | h
  · rw [← h, Real.logb_zero]
    exact Real.logb_nonneg (by norm_num) hy
  · exact Real.logb_le_logb_of_le (by norm_num) h hxy

theorem logb_pack (a e : ℕ) :
    Real.logb 2 (5 * 2 ^ a * 3 ^ e) = Real.logb 2 5 + a + e * Real.logb 2 3 := by
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
    Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  ring

theorem surplus_const (n : ℕ) (X : ℝ) (hX0 : 0 ≤ X) (hX : X ≤ 9 ^ (n ^ 2) * 2 ^ n) :
    (120 - 70 * Real.logb 2 3) * (n : ℝ) ^ 2 + (74 - 46 * Real.logb 2 3) * n
      + (7 - Real.logb 2 5) ≤
      (120 * (n : ℝ) ^ 2 + 75 * n + 7) -
        Real.logb 2 (5 * X * 3 ^ (68 * n ^ 2 + 46 * n)) := by
  have hpack : (5 : ℝ) * (9 ^ (n ^ 2) * 2 ^ n) * 3 ^ (68 * n ^ 2 + 46 * n) =
      5 * 2 ^ n * 3 ^ (2 * n ^ 2 + (68 * n ^ 2 + 46 * n)) := by
    rw [show (9 : ℝ) = 3 ^ 2 by norm_num, ← pow_mul, pow_add]; ring
  have h1 : Real.logb 2 (5 * X * 3 ^ (68 * n ^ 2 + 46 * n)) ≤
      Real.logb 2 (5 * (9 ^ (n ^ 2) * 2 ^ n) * 3 ^ (68 * n ^ 2 + 46 * n)) := by
    apply logb_le_of_le (by positivity)
    · gcongr
    · rw [hpack]
      have : (1 : ℝ) ≤ 5 * 2 ^ n * 3 ^ (2 * n ^ 2 + (68 * n ^ 2 + 46 * n)) := by
        have h5 : (1 : ℝ) ≤ 5 := by norm_num
        have h2 : (1 : ℝ) ≤ 2 ^ n := one_le_pow₀ (by norm_num)
        have h3 : (1 : ℝ) ≤ 3 ^ (2 * n ^ 2 + (68 * n ^ 2 + 46 * n)) := one_le_pow₀ (by norm_num)
        calc (1 : ℝ) = 1 * 1 * 1 := by norm_num
          _ ≤ _ := by gcongr
      exact this
  rw [hpack, logb_pack] at h1
  push_cast at h1
  nlinarith [h1]

theorem natDegree_neg_one_pow_mul (c : ℕ) (p : Polynomial ℤ) :
    ((-1 : Polynomial ℤ) ^ c * p).natDegree ≤ p.natDegree := by
  rcases neg_one_pow_eq_or (Polynomial ℤ) c with h | h <;> rw [h]
  · simp
  · simp

theorem exC_deg (s n j m : ℕ) (hj : j ≤ n) (hm : m ≤ n) :
    exC s n j m + m * (n - m) ≤ n ^ 2 := by
  obtain ⟨d, rfl⟩ : ∃ d, n = m + d := ⟨n - m, by omega⟩
  unfold exC
  split_ifs with hsj
  · have h1 : (j - s) * d ≤ (m + d) * d := Nat.mul_le_mul_right _ (by omega)
    rw [Nat.add_sub_cancel_left]
    nlinarith
  · rw [Nat.add_sub_cancel_left]
    nlinarith [Nat.le_mul_self m]

theorem natDegree_rowC_le (s n j k : ℕ) (hj : j ≤ n) : (rowC s n j k).natDegree ≤ n ^ 2 := by
  unfold rowC
  split_ifs with hjk
  · refine (natDegree_neg_one_pow_mul _ _).trans ?_
    by_cases hm : k - j ≤ n
    · exact (natDegree_mul_le_of_le (natDegree_X_pow_le _) (natDegree_gb n (k - j))).trans
        (exC_deg s n j _ hj hm)
    · rw [gb_eq_zero _ n (k - j) (by omega)]; simp
  · simp

theorem coeffNorm_rowC_le (s n j k : ℕ) : coeffNorm (rowC s n j k) ≤ 2 ^ n := by
  unfold rowC
  split_ifs with hjk
  · have hd : Dom ((-1) ^ (k - j) * (X ^ exC s n j (k - j) * gb X n (k - j)))
        (X ^ exC s n j (k - j) * gb X n (k - j)) :=
      Dom.neg_one_pow_mul _ (Dom.X_pow_mul _ (gb_dom n (k - j)))
    refine (coeffNorm_le_eval_one hd).trans ?_
    rw [eval_mul, eval_pow, eval_X, one_pow, one_mul, eval_one_gb]
    exact_mod_cast Nat.choose_le_two_pow n (k - j)
  · simp [coeffNorm]

theorem aeval_rowC_pivot_ne (s n j : ℕ) : aeval (8 / 9 : ℚ) (rowC s n j j) ≠ 0 := by
  simp only [rowC, le_refl, if_true, Nat.sub_self, pow_zero, one_mul, gb_zero_right, mul_one]
  rw [map_pow, aeval_X]
  positivity

theorem family_of (eps : ℕ → ℕ) (n K H : ℕ) (α β γ : ℝ) (hα : 0 < α) (hβ : 0 < β) (hγ : 0 < γ)
    (R : Fin (n + 1) → Fin (2 * n + 1) → Polynomial ℤ)
    (hker : ∀ j i, ∑ k, kernelMatrix eps n i k * R j k = 0)
    (hdeg : ∀ j k, (R j k).natDegree ≤ K)
    (hnorm : ∀ j k, coeffNorm (R j k) ≤ (H : ℤ))
    (hind : LinearIndependent ℚ (fun j k => aeval (8 / 9 : ℚ) (R j k)))
    (hsur : ∀ X : ℝ, 0 ≤ X → X ≤ 9 ^ K * H →
      α * (n : ℝ) ^ 2 + β * n + γ ≤
        (120 * (n : ℝ) ^ 2 + 75 * n + 7) - Real.logb 2 (5 * X * 3 ^ (68 * n ^ 2 + 46 * n))) :
    Family eps n K H α β γ := by
  refine ⟨hα, hβ, hγ, R, hker, hdeg, hnorm, hind, fun j => ?_⟩
  choose r hr1 hr2 using fun k => homog_exists (R j k) K (hdeg j k)
  refine ⟨r, hr1, ?_, ?_⟩
  · intro i
    have h0 := congrArg (aeval (8 / 9 : ℚ)) (hker j i)
    rw [map_sum, map_zero] at h0
    calc ∑ k, aeval (8 / 9 : ℚ) (kernelMatrix eps n i k) * (r k : ℚ)
        = 9 ^ K * ∑ k, aeval (8 / 9 : ℚ) (kernelMatrix eps n i k * R j k) := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun k _ => ?_
          rw [hr1 k, map_mul]; ring
      _ = 0 := by rw [h0, mul_zero]
  · apply hsur
    · positivity
    · have : (Finset.univ.sup fun k => (r k).natAbs : ℕ) ≤ 9 ^ K * H := by
        apply Finset.sup_le
        intro k _
        have h1 : |r k| ≤ 9 ^ K * (H : ℤ) :=
          (hr2 k).trans (mul_le_mul_of_nonneg_left (hnorm j k) (by positivity))
        have h2 : ((r k).natAbs : ℤ) ≤ ((9 ^ K * H : ℕ) : ℤ) := by
          rw [Int.natCast_natAbs]; push_cast; exact h1
        exact_mod_cast h2
      exact_mod_cast this

theorem family_const (eps : ℕ → ℕ) (n s : ℕ) (hn : 2 ≤ n) (hs : s ≤ 1)
    (hw : ∀ a, 6 * n + 1 ≤ a → a ≤ 9 * n - 1 → eps a = s) :
    Family eps n (n ^ 2) (2 ^ n) (120 - 70 * Real.logb 2 3) (74 - 46 * Real.logb 2 3)
      (7 - Real.logb 2 5) := by
  have h1 := logb_two_three_lt
  have h2 := logb_two_five_lt
  refine family_of eps n (n ^ 2) (2 ^ n) _ _ _ (by linarith) (by linarith) (by linarith)
    (fun j k => rowC s n j k) ?_ ?_ ?_ ?_ ?_
  · intro j i
    have := T0_rowC_sum s n j i hs (by have := j.isLt; omega) i.isLt
    rw [← Fin.sum_univ_eq_sum_range (fun k => T0 s i k * rowC s n j k) (2 * n + 1)] at this
    rw [← this]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [kernelMatrix_const eps n s hw (by omega)]
  · intro j k
    exact natDegree_rowC_le s n j k (by have := j.isLt; omega)
  · intro j k
    exact_mod_cast coeffNorm_rowC_le s n j k
  · refine linIndep_of_pivots _ (fun j => ⟨j, by have := j.isLt; omega⟩) (fun j => (j : ℕ)) ?_ ?_
    · intro j
      exact aeval_rowC_pivot_ne s n j
    · intro j j' hne hv
      by_contra hlt
      rw [not_lt] at hlt
      have hlt' : (j : ℕ) < j' := lt_of_le_of_ne hlt (fun h => hne (Fin.ext h))
      apply hv
      simp only [rowC_eq_zero_of_lt s n j' j hlt', map_zero]
  · intro X hX0 hX
    apply surplus_const n X hX0
    exact_mod_cast hX

/-- The auxiliary interpolation vector `U` of the edge defect, indexed by column. -/
noncomputable def Ucol (n k : ℕ) : Polynomial ℤ :=
  if n ≤ k then (-1) ^ (k - n) * (X ^ ((n - 1) * (n - 1 - (k - n))) * gb X (n - 1) (k - n))
  else 0

/-- The exponent `a = (n-1)(3n-2)/2` of the response of `U`. -/
def aU (n : ℕ) : ℕ := tri (n - 1) + (n - 1) ^ 2

/-- The product `D = prod_(h=1)^(n-1) (1 - Y^h)`. -/
noncomputable def Dd (n : ℕ) : Polynomial ℤ := ∏ a ∈ Finset.range (n - 1), (1 - X ^ (a + 1))

theorem Ucol_eq_zero_of_lt (n k : ℕ) (h : k < n) : Ucol n k = 0 := by
  simp [Ucol, not_le.mpr h]

theorem Ucol_eq_zero_of_ge (n k : ℕ) (h : 2 * n ≤ k) (hn : 1 ≤ n) : Ucol n k = 0 := by
  unfold Ucol
  split_ifs with h1
  · rw [gb_eq_zero _ (n - 1) (k - n) (by omega)]; simp
  · rfl

theorem T0_Ucol_sum (n i : ℕ) (hn : 1 ≤ n) (hi : i < n) :
    ∑ k ∈ Finset.range (2 * n + 1), T0 0 i k * Ucol n k =
      if i = 0 then X ^ aU n * Dd n else 0 := by
  have hsub : Finset.Ico n (n + (n - 1) + 1) ⊆ Finset.range (2 * n + 1) := by
    intro k hk
    rw [Finset.mem_Ico] at hk
    rw [Finset.mem_range]; omega
  rw [← Finset.sum_subset hsub]
  · rw [Finset.sum_Ico_eq_sum_range]
    have e : n + (n - 1) + 1 - n = (n - 1) + 1 := by omega
    rw [e]
    have key : ∀ m ∈ Finset.range ((n - 1) + 1), T0 0 i (n + m) * Ucol n (n + m) =
        (-1) ^ m * (X ^ ((Es 0 ((i : ℤ) + 1 - ((n + m : ℕ) : ℤ))).toNat
          + (n - 1) * (n - 1 - m)) * gb X (n - 1) m) := by
      intro m _
      simp only [T0, Ucol, le_add_iff_nonneg_right, zero_le, ite_true, Nat.add_sub_cancel_left]
      rw [pow_add]; ring
    rw [Finset.sum_congr rfl key]
    obtain ⟨N, rfl⟩ : ∃ N, n = N + 1 := ⟨n - 1, by omega⟩
    simp only [Nat.add_sub_cancel] at *
    by_cases hi0 : i = 0
    · subst hi0
      rw [if_pos rfl]
      rw [qsum_pos N 0 0 (aU (N + 1)) _ ?_]
      · simp only [Dd, Nat.add_sub_cancel, pow_zero, add_zero]
      · intro m hm
        have hE := Es_nonneg (s := 0) (by omega) (((0 : ℕ) : ℤ) + 1 - ((N + 1 + m : ℕ) : ℤ))
        have hE2 := two_mul_Es 0 (((0 : ℕ) : ℤ) + 1 - ((N + 1 + m : ℕ) : ℤ))
        have t1 := two_mul_tri m
        have t2 := two_mul_tri (N + 1)
        have t3 := two_mul_tri N
        have t1' : 2 * (tri m : ℤ) = m * (m + 1) := by exact_mod_cast t1
        have t2' : 2 * (tri (N + 1) : ℤ) = (N + 1 : ℕ) * ((N + 1 : ℕ) + 1) := by exact_mod_cast t2
        have t3' : 2 * (tri N : ℤ) = N * (N + 1) := by exact_mod_cast t3
        have hnm : ((N - m : ℕ) : ℤ) = (N : ℤ) - m := Nat.cast_sub hm
        unfold aU
        simp only [Nat.add_sub_cancel]
        rw [Nat.cast_add, Int.toNat_of_nonneg hE, Nat.cast_mul, Nat.cast_sub (by omega : m ≤ N)]
        push_cast
        push_cast at hE2 t2'
        nlinarith
    · rw [if_neg hi0]
      refine qsum_zero N 0 i (by omega) (by omega) _
        ((tri i : ℤ) - ((i : ℤ) + 1) * (N + 1) + (tri (N + 1) : ℤ) + (N : ℤ) ^ 2
          - (i : ℤ) * N) ?_
      intro m hm
      have hE := Es_nonneg (s := 0) (by omega) ((i : ℤ) + 1 - ((N + 1 + m : ℕ) : ℤ))
      have hE2 := two_mul_Es 0 ((i : ℤ) + 1 - ((N + 1 + m : ℕ) : ℤ))
      have t1 := two_mul_tri m
      have t2 := two_mul_tri (N + 1)
      have t3 := two_mul_tri i
      have t1' : 2 * (tri m : ℤ) = m * (m + 1) := by exact_mod_cast t1
      have t2' : 2 * (tri (N + 1) : ℤ) = (N + 1 : ℕ) * ((N + 1 : ℕ) + 1) := by exact_mod_cast t2
      have t3' : 2 * (tri i : ℤ) = i * (i + 1) := by exact_mod_cast t3
      have hnm : ((N - m : ℕ) : ℤ) = (N : ℤ) - m := Nat.cast_sub hm
      rw [Nat.cast_add, Int.toNat_of_nonneg hE, Nat.cast_mul, Nat.cast_sub (by omega : m ≤ N)]
      push_cast
      push_cast at hE2 t2'
      nlinarith
  · intro k _ hk
    rw [Finset.mem_Ico, not_and_or] at hk
    rcases hk with hk | hk
    · rw [Ucol_eq_zero_of_lt n k (by omega), mul_zero]
    · rw [Ucol_eq_zero_of_ge n k (by omega) hn, mul_zero]

/-- The product `D' = D / (1 - Y) = prod_(h=2)^(n-1) (1 - Y^h)`. -/
noncomputable def Dp (n : ℕ) : Polynomial ℤ := ∏ a ∈ Finset.range (n - 2), (1 - X ^ (a + 2))

/-- The shift exponent `s = (n^2+3n-4)/2` of `U` in the replacement row. -/
def sW (n : ℕ) : ℕ := tri (n - 1) + 2 * (n - 1)

/-- The replacement kernel row `W = D' Z - (-1)^n Y^s U`, indexed by column. -/
noncomputable def Wcol (n k : ℕ) : Polynomial ℤ :=
  Dp n * rowC 0 n n k - (-1) ^ n * X ^ sW n * Ucol n k

/-- The edge-window family of rows, indexed by row and column. -/
noncomputable def Redge (n j k : ℕ) : Polynomial ℤ :=
  if j < n then rowC 0 n j k else Wcol n k

theorem Dd_eq (n : ℕ) (hn : 2 ≤ n) : Dd n = (1 - X) * Dp n := by
  obtain ⟨M, rfl⟩ : ∃ M, n = M + 2 := ⟨n - 2, by omega⟩
  unfold Dd Dp
  have : M + 2 - 1 = M + 1 := by omega
  rw [this, Finset.prod_range_succ', Nat.add_sub_cancel]
  simp only [zero_add, pow_one]
  ring

theorem sW_add_aU (n : ℕ) (hn : 1 ≤ n) : sW n + aU n = bEdge n := by
  obtain ⟨N, rfl⟩ : ∃ N, n = N + 1 := ⟨n - 1, by omega⟩
  have t := two_mul_tri N
  unfold sW aU bEdge
  simp only [Nat.add_sub_cancel]
  have : 2 * (N + 1) ^ 2 - (N + 1) - 1 = 2 * N ^ 2 + 3 * N := by
    have h : 2 * (N + 1) ^ 2 = 2 * N ^ 2 + 3 * N + (N + 1) + 1 := by ring
    omega
  rw [this]
  nlinarith

theorem edge_split (eps : ℕ → ℕ) (n : ℕ)
    (hw1 : eps (6 * n + 1) = 1) (hw0 : ∀ a, 6 * n + 2 ≤ a → a ≤ 9 * n - 1 → eps a = 0)
    (hn : 1 ≤ n) (i : Fin n) (R : ℕ → Polynomial ℤ) :
    ∑ k : Fin (2 * n + 1), kernelMatrix eps n i k * R k =
      ∑ k ∈ Finset.range (2 * n + 1), T0 0 i k * R k +
        (if (i : ℕ) = 0 then (X ^ bEdge n - X ^ (bEdge n + 1)) * R (2 * n) else 0) := by
  have h1 : ∑ k : Fin (2 * n + 1), kernelMatrix eps n i k * R k =
      ∑ k : Fin (2 * n + 1), T0 0 i k * R k +
        ∑ k : Fin (2 * n + 1), (kernelMatrix eps n i k - T0 0 i k) * R k := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    ring
  rw [h1, Fin.sum_univ_eq_sum_range (fun k => T0 0 i k * R k) (2 * n + 1)]
  congr 1
  by_cases hi : (i : ℕ) = 0
  · rw [if_pos hi]
    rw [Finset.sum_eq_single (⟨2 * n, by omega⟩ : Fin (2 * n + 1))]
    · have := kernelMatrix_edge_eq eps n hw1 hw0 hn i ⟨2 * n, by omega⟩ ⟨hi, rfl⟩
      rw [this.1, this.2]
    · intro k _ hk
      rw [kernelMatrix_edge_ne eps n hw1 hw0 hn i k (by
        rintro ⟨_, h2⟩
        exact hk (Fin.ext h2)), sub_self, zero_mul]
    · intro h; exact absurd (Finset.mem_univ _) h
  · rw [if_neg hi]
    apply Finset.sum_eq_zero
    intro k _
    rw [kernelMatrix_edge_ne eps n hw1 hw0 hn i k (by
      rintro ⟨h1, _⟩; exact hi h1), sub_self, zero_mul]

theorem edge_kernel (eps : ℕ → ℕ) (n : ℕ)
    (hw1 : eps (6 * n + 1) = 1) (hw0 : ∀ a, 6 * n + 2 ≤ a → a ≤ 9 * n - 1 → eps a = 0)
    (hn : 2 ≤ n) (j : Fin (n + 1)) (i : Fin n) :
    ∑ k : Fin (2 * n + 1), kernelMatrix eps n i k * Redge n j k = 0 := by
  have hj := j.isLt
  rw [edge_split eps n hw1 hw0 (by omega) i (fun k => Redge n j k)]
  by_cases hjn : (j : ℕ) < n
  · have e : ∀ k, Redge n j k = rowC 0 n j k := fun k => by simp [Redge, hjn]
    simp only [e]
    rw [T0_rowC_sum 0 n j i (by omega) (by omega) i.isLt,
      rowC_eq_zero_of_gt 0 n j (2 * n) (by omega)]
    simp
  · have hj' : (j : ℕ) = n := by omega
    have e : ∀ k, Redge n j k = Wcol n k := fun k => by simp [Redge, hjn]
    simp only [e]
    have hsum : ∑ k ∈ Finset.range (2 * n + 1), T0 0 i k * Wcol n k =
        -((-1) ^ n * X ^ sW n * (if (i : ℕ) = 0 then X ^ aU n * Dd n else 0)) := by
      have : ∀ k, T0 0 i k * Wcol n k = Dp n * (T0 0 i k * rowC 0 n n k)
          - (-1) ^ n * X ^ sW n * (T0 0 i k * Ucol n k) := fun k => by unfold Wcol; ring
      simp only [this, Finset.sum_sub_distrib, ← Finset.mul_sum]
      rw [T0_rowC_sum 0 n n i (by omega) le_rfl i.isLt, T0_Ucol_sum n i (by omega) i.isLt]
      simp
    have hW : Wcol n (2 * n) = Dp n * (-1) ^ n := by
      unfold Wcol
      rw [Ucol_eq_zero_of_ge n (2 * n) le_rfl (by omega)]
      simp only [rowC, show n ≤ 2 * n by omega, ite_true, mul_zero, sub_zero]
      have : 2 * n - n = n := by omega
      rw [this, gb_self]
      simp [exC]
    rw [hsum, hW]
    by_cases hi : (i : ℕ) = 0
    · simp only [hi, if_true]
      have hs := sW_add_aU n (by omega)
      have hD := Dd_eq n hn
      rw [hD]
      have : (X : Polynomial ℤ) ^ bEdge n = X ^ sW n * X ^ aU n := by rw [← pow_add, hs]
      rw [pow_succ, this]
      ring
    · simp [hi]

theorem sum_range_add_two (M : ℕ) : ∑ a ∈ Finset.range M, (a + 2) + 1 = tri (M + 1) := by
  induction M with
  | zero => simp [tri]
  | succ M ih => rw [Finset.sum_range_succ, tri]; omega

theorem natDegree_Dp_le (n : ℕ) (hn : 2 ≤ n) : (Dp n).natDegree + 1 ≤ tri (n - 1) := by
  have h1 : (Dp n).natDegree ≤ ∑ a ∈ Finset.range (n - 2), (a + 2) := by
    refine (natDegree_prod_le _ _).trans (Finset.sum_le_sum fun a _ => ?_)
    show (1 - X ^ (a + 2) : Polynomial ℤ).natDegree ≤ a + 2
    exact (natDegree_sub_le _ _).trans (max_le (by rw [natDegree_one]; exact Nat.zero_le _) (natDegree_X_pow_le _))
  have h2 := sum_range_add_two (n - 2)
  have : n - 2 + 1 = n - 1 := by omega
  rw [this] at h2
  omega

theorem natDegree_Ucol_le (n k : ℕ) (hn : 1 ≤ n) : (Ucol n k).natDegree ≤ (n - 1) ^ 2 := by
  unfold Ucol
  split_ifs with hk
  · refine (natDegree_neg_one_pow_mul _ _).trans ?_
    by_cases hm : k - n ≤ n - 1
    · refine (natDegree_mul_le_of_le (natDegree_X_pow_le _) (natDegree_gb (n - 1) (k - n))).trans ?_
      obtain ⟨d, hd⟩ : ∃ d, n - 1 = (k - n) + d := ⟨n - 1 - (k - n), by omega⟩
      rw [hd, Nat.add_sub_cancel_left]
      nlinarith
    · rw [gb_eq_zero _ (n - 1) (k - n) (by omega)]; simp
  · simp

theorem natDegree_Wcol_le (n k : ℕ) (hn : 2 ≤ n) :
    (Wcol n k).natDegree ≤ sW n + (n - 1) ^ 2 := by
  unfold Wcol
  refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
  · refine (natDegree_mul_le (p := Dp n)).trans ?_
    have h1 := natDegree_Dp_le n hn
    have h2 := natDegree_rowC_le 0 n n k le_rfl
    obtain ⟨N, rfl⟩ : ∃ N, n = N + 1 := ⟨n - 1, by omega⟩
    unfold sW
    simp only [Nat.add_sub_cancel] at *
    nlinarith
  · refine (natDegree_mul_le).trans (add_le_add ?_ (natDegree_Ucol_le n k (by omega)))
    refine (natDegree_neg_one_pow_mul n (X ^ sW n)).trans ?_
    simp

/-- The domination bound of a constant-window row. -/
noncomputable def qrow (s n j k : ℕ) : Polynomial ℤ :=
  if j ≤ k then X ^ exC s n j (k - j) * gb X n (k - j) else 0

theorem dom_rowC (s n j k : ℕ) : Dom (rowC s n j k) (qrow s n j k) := by
  unfold rowC qrow
  split_ifs with h
  · exact Dom.neg_one_pow_mul _ (Dom.X_pow_mul _ (gb_dom n (k - j)))
  · exact Dom.zero_left _ NN.zero

theorem eval_qrow_le (s n j k : ℕ) : (qrow s n j k).eval 1 ≤ 2 ^ n := by
  unfold qrow
  split_ifs with h
  · rw [eval_mul, eval_pow, eval_X, one_pow, one_mul, eval_one_gb]
    exact_mod_cast Nat.choose_le_two_pow n (k - j)
  · simp

/-- The domination bound of the vector `U`. -/
noncomputable def qU (n k : ℕ) : Polynomial ℤ :=
  if n ≤ k then X ^ ((n - 1) * (n - 1 - (k - n))) * gb X (n - 1) (k - n) else 0

theorem dom_Ucol (n k : ℕ) : Dom (Ucol n k) (qU n k) := by
  unfold Ucol qU
  split_ifs with h
  · exact Dom.neg_one_pow_mul _ (Dom.X_pow_mul _ (gb_dom (n - 1) (k - n)))
  · exact Dom.zero_left _ NN.zero

theorem eval_qU_le (n k : ℕ) : (qU n k).eval 1 ≤ 2 ^ (n - 1) := by
  unfold qU
  split_ifs with h
  · rw [eval_mul, eval_pow, eval_X, one_pow, one_mul, eval_one_gb]
    exact_mod_cast Nat.choose_le_two_pow (n - 1) (k - n)
  · simp

theorem Dom.prod_range (M : ℕ) (f g : ℕ → Polynomial ℤ) (h : ∀ a, Dom (f a) (g a)) :
    Dom (∏ a ∈ Finset.range M, f a) (∏ a ∈ Finset.range M, g a) := by
  induction M with
  | zero => simpa using Dom.of_nn NN.one
  | succ M ih => rw [Finset.prod_range_succ, Finset.prod_range_succ]; exact ih.mul (h M)

/-- The domination bound of `D'`. -/
noncomputable def DpQ (n : ℕ) : Polynomial ℤ := ∏ a ∈ Finset.range (n - 2), (1 + X ^ (a + 2))

theorem dom_Dp (n : ℕ) : Dom (Dp n) (DpQ n) :=
  Dom.prod_range _ _ _ fun _ => Dom.sub (Dom.of_nn NN.one) (Dom.of_nn (NN.X_pow _))

theorem eval_DpQ (n : ℕ) : (DpQ n).eval 1 = 2 ^ (n - 2) := by
  unfold DpQ
  rw [eval_prod]
  simp only [eval_add, eval_one, eval_pow, eval_X, one_pow, Finset.prod_const, Finset.card_range]
  norm_num

theorem coeffNorm_Wcol_le (n k : ℕ) (hn : 2 ≤ n) : coeffNorm (Wcol n k) ≤ 2 ^ (2 * n - 1) := by
  have hd : Dom (Wcol n k) (DpQ n * qrow 0 n n k + X ^ sW n * qU n k) := by
    unfold Wcol
    refine Dom.sub (Dom.mul (dom_Dp n) (dom_rowC 0 n n k)) ?_
    exact Dom.mul (Dom.neg_one_pow_mul n (Dom.of_nn (NN.X_pow _))) (dom_Ucol n k)
  refine (coeffNorm_le_eval_one hd).trans ?_
  rw [eval_add, eval_mul, eval_mul, eval_pow, eval_X, one_pow, one_mul, eval_DpQ]
  have h1 := eval_qrow_le 0 n n k
  have h2 := eval_qU_le n k
  have h3 : (2 : ℤ) ^ (n - 2) * 2 ^ n + 2 ^ (n - 1) ≤ 2 ^ (2 * n - 1) := by
    obtain ⟨N, rfl⟩ : ∃ N, n = N + 2 := ⟨n - 2, by omega⟩
    have e1 : 2 * (N + 2) - 1 = (N + 1) + (N + 2) := by omega
    have e2 : N + 2 - 2 = N := by omega
    have e3 : N + 2 - 1 = N + 1 := by omega
    have e4 : (2 : ℤ) ^ (N + 1 + (N + 2)) = 8 * (2 ^ N * 2 ^ N) := by ring
    have e5 : (2 : ℤ) ^ (N + 2) = 4 * 2 ^ N := by ring
    have e6 : (2 : ℤ) ^ (N + 1) = 2 * 2 ^ N := by ring
    rw [e1, e2, e3, e4, e5, e6]
    have h4 : (1 : ℤ) ≤ 2 ^ N := one_le_pow₀ (by norm_num)
    nlinarith
  have h4 : (0 : ℤ) ≤ 2 ^ (n - 2) := by positivity
  calc (2 : ℤ) ^ (n - 2) * (qrow 0 n n k).eval 1 + (qU n k).eval 1
      ≤ 2 ^ (n - 2) * 2 ^ n + 2 ^ (n - 1) := add_le_add (mul_le_mul_of_nonneg_left h1 h4) h2
    _ ≤ _ := h3

theorem Wcol_last (n : ℕ) (hn : 1 ≤ n) : Wcol n (2 * n) = Dp n * (-1) ^ n := by
  unfold Wcol
  rw [Ucol_eq_zero_of_ge n (2 * n) le_rfl hn]
  simp only [rowC, show n ≤ 2 * n by omega, ite_true, mul_zero, sub_zero]
  have : 2 * n - n = n := by omega
  rw [this, gb_self]
  simp [exC]

theorem aeval_Dp_ne (n : ℕ) : aeval (8 / 9 : ℚ) (Dp n) ≠ 0 := by
  unfold Dp
  rw [map_prod]
  refine Finset.prod_ne_zero_iff.mpr fun a _ => ?_
  have h : ((8 : ℚ) / 9) ^ (a + 2) < 1 := pow_lt_one₀ (by norm_num) (by norm_num) (by omega)
  simp only [map_sub, map_one, map_pow, aeval_X]
  linarith

theorem linIndep_edge (n : ℕ) (hn : 2 ≤ n) :
    LinearIndependent ℚ (fun (j : Fin (n + 1)) (k : Fin (2 * n + 1)) =>
      aeval (8 / 9 : ℚ) (Redge n j k)) := by
  refine linIndep_of_pivots _
    (fun j => if h : (j : ℕ) < n then ⟨j, by omega⟩ else ⟨2 * n, by omega⟩)
    (fun j => (j : ℕ)) ?_ ?_
  · intro j
    by_cases hj : (j : ℕ) < n
    · simp only [dif_pos hj, Redge, if_pos hj]
      exact aeval_rowC_pivot_ne 0 n j
    · simp only [dif_neg hj, Redge, if_neg hj]
      rw [Wcol_last n (by omega), map_mul, map_pow]
      refine mul_ne_zero (aeval_Dp_ne n) (pow_ne_zero _ ?_)
      simp
  · intro j j' hne hv
    by_cases hj : (j : ℕ) < n
    · simp only [dif_pos hj] at hv
      by_cases hj' : (j' : ℕ) < n
      · simp only [Redge, hj', if_true] at hv
        by_contra hlt
        rw [not_lt] at hlt
        have hlt' : (j : ℕ) < j' := lt_of_le_of_ne hlt (fun h => hne (Fin.ext h))
        apply hv
        simp only [rowC_eq_zero_of_lt 0 n j' j hlt', map_zero]
      · exfalso
        simp only [Redge, hj', if_false] at hv
        apply hv
        unfold Wcol
        rw [rowC_eq_zero_of_lt 0 n n j hj, Ucol_eq_zero_of_lt n j hj]
        simp
    · simp only [dif_neg hj] at hv
      have hj2 : (j : ℕ) = n := by have := j.isLt; omega
      have hj' : (j' : ℕ) < n := by
        have := j'.isLt
        rcases lt_or_eq_of_le (Nat.lt_succ_iff.mp this) with h | h
        · exact h
        · exact absurd (Fin.ext (h.trans hj2.symm)) (Ne.symm hne)
      exfalso
      simp only [Redge, hj', if_true] at hv
      apply hv
      rw [rowC_eq_zero_of_gt 0 n j' (2 * n) (by have := j'.isLt; omega)]
      simp

theorem K_spec (n : ℕ) (hn : 1 ≤ n) : 2 * ((3 * n ^ 2 - n - 2) / 2) + n + 2 = 3 * n ^ 2 := by
  obtain ⟨N, rfl⟩ : ∃ N, n = N + 1 := ⟨n - 1, by omega⟩
  have t := two_mul_tri N
  have e : 3 * (N + 1) ^ 2 = 2 * (3 * tri N + N) + (N + 1) + 2 := by nlinarith [t]
  have h : 3 * (N + 1) ^ 2 - (N + 1) - 2 = 2 * (3 * tri N + N) := by omega
  rw [h]
  omega

theorem sW_deg (n : ℕ) (hn : 1 ≤ n) : sW n + (n - 1) ^ 2 = (3 * n ^ 2 - n - 2) / 2 := by
  have h1 := K_spec n hn
  obtain ⟨N, rfl⟩ : ∃ N, n = N + 1 := ⟨n - 1, by omega⟩
  have t := two_mul_tri N
  unfold sW
  simp only [Nat.add_sub_cancel] at *
  have : 2 * (tri N + 2 * N + N ^ 2) + (N + 1) + 2 = 3 * (N + 1) ^ 2 := by nlinarith
  omega

theorem surplus_edge (n : ℕ) (hn : 2 ≤ n) (X : ℝ) (hX0 : 0 ≤ X)
    (hX : X ≤ 9 ^ ((3 * n ^ 2 - n - 2) / 2) * 2 ^ (2 * n - 1)) :
    (120 - 71 * Real.logb 2 3) * (n : ℝ) ^ 2 + (73 - 45 * Real.logb 2 3) * n
      + (8 + 2 * Real.logb 2 3 - Real.logb 2 5) ≤
      (120 * (n : ℝ) ^ 2 + 75 * n + 7) -
        Real.logb 2 (5 * X * 3 ^ (68 * n ^ 2 + 46 * n)) := by
  set K := (3 * n ^ 2 - n - 2) / 2 with hKdef
  have hK := K_spec n (by omega)
  rw [← hKdef] at hK
  have hKr : 2 * (K : ℝ) + n + 2 = 3 * (n : ℝ) ^ 2 := by exact_mod_cast hK
  have hpack : (5 : ℝ) * (9 ^ K * 2 ^ (2 * n - 1)) * 3 ^ (68 * n ^ 2 + 46 * n) =
      5 * 2 ^ (2 * n - 1) * 3 ^ (2 * K + (68 * n ^ 2 + 46 * n)) := by
    rw [show (9 : ℝ) = 3 ^ 2 by norm_num, ← pow_mul, pow_add]; ring
  have h1 : Real.logb 2 (5 * X * 3 ^ (68 * n ^ 2 + 46 * n)) ≤
      Real.logb 2 (5 * (9 ^ K * 2 ^ (2 * n - 1)) * 3 ^ (68 * n ^ 2 + 46 * n)) := by
    apply logb_le_of_le (by positivity)
    · gcongr
    · rw [hpack]
      have h5 : (1 : ℝ) ≤ 5 := by norm_num
      have h2 : (1 : ℝ) ≤ 2 ^ (2 * n - 1) := one_le_pow₀ (by norm_num)
      have h3 : (1 : ℝ) ≤ 3 ^ (2 * K + (68 * n ^ 2 + 46 * n)) := one_le_pow₀ (by norm_num)
      calc (1 : ℝ) = 1 * 1 * 1 := by norm_num
        _ ≤ _ := by gcongr
  rw [hpack, logb_pack] at h1
  have hc : ((2 * n - 1 : ℕ) : ℝ) = 2 * (n : ℝ) - 1 := by
    rw [Nat.cast_sub (by omega)]; push_cast; ring
  rw [hc] at h1
  push_cast at h1
  have hKL : (2 * (K : ℝ)) * Real.logb 2 3 = (3 * (n : ℝ) ^ 2 - n - 2) * Real.logb 2 3 := by
    congr 1; linarith
  nlinarith [h1, hKL]

theorem family_edge (eps : ℕ → ℕ) (n : ℕ) (hn : 2 ≤ n)
    (hw1 : eps (6 * n + 1) = 1) (hw0 : ∀ a, 6 * n + 2 ≤ a → a ≤ 9 * n - 1 → eps a = 0) :
    Family eps n ((3 * n ^ 2 - n - 2) / 2) (2 ^ (2 * n - 1))
      (120 - 71 * Real.logb 2 3) (73 - 45 * Real.logb 2 3)
      (8 + 2 * Real.logb 2 3 - Real.logb 2 5) := by
  have h1 := logb_two_three_lt
  have h2 := logb_two_five_lt
  have h3 := logb_two_three_pos
  have hK := K_spec n (by omega)
  refine family_of eps n _ _ _ _ _ (by linarith) (by linarith) (by linarith)
    (fun j k => Redge n j k) ?_ ?_ ?_ (linIndep_edge n hn) ?_
  · intro j i
    exact edge_kernel eps n hw1 hw0 hn j i
  · intro j k
    by_cases hj : (j : ℕ) < n
    · simp only [Redge, hj, if_true]
      refine (natDegree_rowC_le 0 n j k (by omega)).trans ?_
      have : n ^ 2 ≤ (3 * n ^ 2 - n - 2) / 2 := by nlinarith
      exact this
    · simp only [Redge, hj, if_false]
      rw [← sW_deg n (by omega)]
      exact natDegree_Wcol_le n k hn
  · intro j k
    by_cases hj : (j : ℕ) < n
    · simp only [Redge, hj, if_true]
      refine (coeffNorm_rowC_le 0 n j k).trans ?_
      exact_mod_cast pow_le_pow_right₀ (by norm_num : 1 ≤ 2) (by omega : n ≤ 2 * n - 1)
    · simp only [Redge, hj, if_false]
      exact_mod_cast coeffNorm_Wcol_le n k hn
  · intro X hX0 hX
    apply surplus_edge n hn X hX0
    exact_mod_cast hX

theorem claim : statement := by
  intro n hn eps
  exact ⟨fun s hs hw => family_const eps n s hn hs hw,
    fun h => family_edge eps n hn h.1 h.2⟩

end Collatz.L9962
