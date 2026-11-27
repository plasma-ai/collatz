/-
Collatz/ModelsComputation/L5360_TwoCoordinateNonnegativeCertificateObstruction/Proof.lean -- proof of
claim L5360.

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Canonical comparisons: the binary states `st` (`Y_1 = a`,
  `Y_2n = F Y_n`, `Y_(2n+1) = T Y_n`) are positive (`st_pos`); the six
  carries and three leading-unit comparisons give
  `Y_(3n+c) ≤ M_c Y_n` (`st_norm`), so the potential `h(n) = r Y_n`
  satisfies the Collatz comparisons with one parity strict throughout
  (`dyn_of_cert`, packaged as `Dyn`). `F = T` makes the comparisons at
  `3` and `4` opposite (`false_of_F_eq_T`).
* Common positive right eigenvector (`common_eig_false`): the carry
  inequalities on `v` force `F, T` and `A, B, C` to share eigenvalues
  `λ, μ`; the dynamic rows give `λ ≥ 1`, `λ ≥ μ`, one strict, and
  `Y_(3^k) ≤ A^k a` against `Y_n ≳ λ^(log₂ n)` gives `μ ≥ λ^(log₂ 3)`.
  Dimension one is this case (`dim_one`).
* Support reduction (`support_two`): the six defects sum to the
  commutator `VS - SV` (`defect_sum`); in two dimensions it is either
  simultaneously upper or lower triangular (lower reduces to upper by
  reversing the coordinates, `cert_submatrix`), or all carries are exact
  (`exact_of_comm`) with `S = F + T` irreducible (Perron vector,
  `perron_two`) or scalar.
* Triangular case (`upper_false`): the scalar diagonal carries
  (`tri_alg`) exclude `r = (0, r₁)`, `τ = 0` and `A₀₀ = 0`, and
  otherwise give `F, T` a common diagonal `(α, λ)`, `α ≥ 1`. For
  `λ ≥ 1` the potential is prefix-monotone and the segment
  `27 → 890` of L5358 applies (`prefix_false`). For `λ < 1` the card's
  mantissa limit and its Fourier step are replaced by finite chains of
  odd steps `4m - 1 → 9m - 1` (`nine_le_four`): for `α > 1` the bounds
  `r₀ x α^L ≤ h ≤ K α^L` along `4^j - 1 → 9^j - 1` give `α³ ≤ α²`;
  for `α = 1` the step `9 → 14` gives `f ≥ t`, the chains
  `4·2^L - 1 → 9·2^L - 1` (`st_ones`) give `f ≤ t` as `λ^L → 0`, and
  then `F = T`.
* Exact singular cases: rank-one factorizations (`rank_one`,
  `comm_outer`, `outer_eq`) and the two-dimensional facts
  `scalar_of_indep` and `eig_eq_of_pos`. `F, A` singular
  (`case_sing_sing`, and with `F ↔ T`, `A ↔ C` for `T, C` singular):
  a common positive eigenvector, or `C` and `T²` scalar and `B ∥ T`
  against `AT = TB`. `F` singular, `A` invertible (`case_sing_inv`):
  a common eigenvector, or `A = C = μ I` and the comparisons on `u, v`
  with `Ca ≥ TFa` force `λ = μ = 1`. `F` invertible, `T` singular,
  `C` invertible contradicts `det(BT) = det(FC)`. `F, T` invertible,
  `A` singular (`case_inv_sing`): positive eigenvectors of `T` and `F`
  for the eigenvalue `λ` make `T u ∥ u`, without the card's analysis of
  the eigenvalue `-λ`.
* Invertible case (`case_inv_inv`): `U = T F⁻¹` satisfies
  `FU = U²F` and `AU = U³A`; determinant and traces
  (`trace_conj`, `ch_two`) give `tr U = 2`, `det U = 1`, so
  `N = U - 1` has `N² = 0`. `N = 0` is `F = T`; otherwise
  `SN = 2NS` and the spectral bound `abs_eig_le` put the positive
  eigenvector of `S` in `ker N`, which `F` and `A` preserve
  (`FN = 2NF`, `AN = 3NA`), a common positive eigenvector.
* `claim` composes `dim_one` and `dim_two` (`exact_false` gathers the
  exact cases).
-/
import Collatz.ModelsComputation.L5360_TwoCoordinateNonnegativeCertificateObstruction.Statement
import Mathlib

namespace Collatz.L5360

open Matrix Finset

variable {d : ℕ}

/-! Entrywise order helpers -/

theorem IsNonneg.mulVec_nonneg {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    {v : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) : ∀ i, 0 ≤ (M *ᵥ v) i := fun i => by
  simp only [Matrix.mulVec, dotProduct]
  exact Finset.sum_nonneg fun j _ => mul_nonneg (hM i j) (hv j)

theorem IsNonneg.mulVec_mono {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    {v w : Fin d → ℝ} (h : ∀ i, v i ≤ w i) : ∀ i, (M *ᵥ v) i ≤ (M *ᵥ w) i := fun i => by
  simp only [Matrix.mulVec, dotProduct]
  exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (h j) (hM i j)

theorem mulVec_le_of_entry {M N : Matrix (Fin d) (Fin d) ℝ} (h : ∀ i j, M i j ≤ N i j)
    {v : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) : ∀ i, (M *ᵥ v) i ≤ (N *ᵥ v) i := fun i => by
  simp only [Matrix.mulVec, dotProduct]
  exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_right (h i j) (hv j)

theorem exists_pos_of_nonneg_ne_zero {v : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hne : v ≠ 0) :
    ∃ j, 0 < v j := by
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hne
  exact ⟨j, lt_of_le_of_ne (hv j) (Ne.symm hj)⟩

theorem dotProduct_pos {v x : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hne : v ≠ 0)
    (hx : ∀ i, 0 < x i) : 0 < v ⬝ᵥ x := by
  obtain ⟨j, hj⟩ := exists_pos_of_nonneg_ne_zero hv hne
  simp only [dotProduct]
  calc (0 : ℝ) < v j * x j := mul_pos hj (hx j)
    _ ≤ ∑ k, v k * x k :=
      Finset.single_le_sum (f := fun k => v k * x k)
        (fun k _ => mul_nonneg (hv k) (hx k).le) (Finset.mem_univ j)

theorem dotProduct_nonneg' {v x : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hx : ∀ i, 0 ≤ x i) :
    0 ≤ v ⬝ᵥ x :=
  Finset.sum_nonneg fun k _ => mul_nonneg (hv k) (hx k)

theorem dotProduct_mono_right {v x y : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (h : ∀ i, x i ≤ y i) :
    v ⬝ᵥ x ≤ v ⬝ᵥ y :=
  Finset.sum_le_sum fun k _ => mul_le_mul_of_nonneg_left (h k) (hv k)

/-- A positive-row-sum nonnegative matrix sends positive vectors to
positive vectors. -/
theorem posRow_mulVec_pos {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    (hR : HasPosRowSums M) {w : Fin d → ℝ} (hw : ∀ j, 0 < w j) :
    ∀ i, 0 < (M *ᵥ w) i := fun i => by
  by_contra hcon
  have hle : (M *ᵥ w) i ≤ 0 := not_lt.mp hcon
  have hz : ∑ j, M i j * w j = 0 := by
    have h0 : 0 ≤ ∑ j, M i j * w j :=
      Finset.sum_nonneg fun j _ => mul_nonneg (hM i j) (hw j).le
    simp only [Matrix.mulVec, dotProduct] at hle
    linarith
  rw [Finset.sum_eq_zero_iff_of_nonneg fun j _ => mul_nonneg (hM i j) (hw j).le] at hz
  have : ∑ j, M i j = 0 := Finset.sum_eq_zero fun j hj => by
    rcases mul_eq_zero.mp (hz j hj) with h | h
    · exact h
    · exact absurd h (hw j).ne'
  exact (hR i).ne' this

/-- A nonnegative matrix that sends some positive vector to a positive
vector has positive row sums. -/
theorem hasPosRowSums_of_mulVec_pos {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    {w : Fin d → ℝ} (hMw : ∀ i, 0 < (M *ᵥ w) i) : HasPosRowSums M := fun i => by
  by_contra hcon
  have hs : ∑ j, M i j = 0 :=
    le_antisymm (not_lt.mp hcon) (Finset.sum_nonneg fun j _ => hM i j)
  have hz : ∀ j, M i j = 0 := fun j =>
    (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => hM i j)).mp hs j (Finset.mem_univ j)
  have := hMw i
  simp [Matrix.mulVec, dotProduct, hz] at this

theorem exists_le_smul {v w : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hw : ∀ i, 0 < w i) :
    ∃ R : ℝ, 0 ≤ R ∧ ∀ i, v i ≤ R * w i := by
  refine ⟨∑ j, v j / w j, Finset.sum_nonneg fun j _ => div_nonneg (hv j) (hw j).le,
    fun i => ?_⟩
  have h1 : v i / w i ≤ ∑ j, v j / w j :=
    Finset.single_le_sum (f := fun j => v j / w j)
      (fun j _ => div_nonneg (hv j) (hw j).le) (Finset.mem_univ i)
  rw [div_le_iff₀ (hw i)] at h1
  exact h1

theorem exists_smul_le (hd : 1 ≤ d) {v w : Fin d → ℝ} (hv : ∀ i, 0 < v i)
    (hw : ∀ i, 0 < w i) : ∃ θ : ℝ, 0 < θ ∧ ∀ i, θ * w i ≤ v i := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨⟨0, hd⟩, Finset.mem_univ _⟩
  refine ⟨Finset.univ.inf' hne (fun i => v i / w i), ?_, fun i => ?_⟩
  · rw [Finset.lt_inf'_iff]
    exact fun i _ => div_pos (hv i) (hw i)
  · have : Finset.univ.inf' hne (fun i => v i / w i) ≤ v i / w i :=
      Finset.inf'_le _ (Finset.mem_univ i)
    rwa [le_div_iff₀ (hw i)] at this

/-- A uniform bound `θ u^K ≤ Θ v^K` over all `K` forces `u ≤ v`. -/
theorem le_of_pow_bound {u v θ Θ : ℝ} (hv : 0 < v) (hθ : 0 < θ)
    (h : ∀ K : ℕ, θ * u ^ K ≤ Θ * v ^ K) : u ≤ v := by
  by_contra hlt'
  have hlt := not_le.mp hlt'
  have h1 : 1 < u / v := by rw [one_lt_div hv]; exact hlt
  obtain ⟨K, hK⟩ := pow_unbounded_of_one_lt (Θ / θ) h1
  have h2 := h K
  rw [div_pow, div_lt_div_iff₀ hθ (pow_pos hv K)] at hK
  have h3 : 0 < v ^ K := pow_pos hv K
  nlinarith

/-- `3^(2j) ≥ 8^j`, so its binary length is at least `3j`. -/
theorem three_mul_le_log (j : ℕ) : 3 * j ≤ Nat.log 2 (3 ^ (2 * j)) := by
  refine Nat.le_log_of_pow_le (by norm_num) ?_
  rw [pow_mul, pow_mul]
  exact Nat.pow_le_pow_left (by norm_num) j

/-! Binary states -/

/-- The state of a positive integer read in binary from its leading
digit: `st v 1 = v`, `st v (2m) = F (st v m)` and
`st v (2m + 1) = T (st v m)`. -/
def st (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) : ℕ → Fin d → ℝ
  | 0 => v
  | 1 => v
  | n + 2 => (if (n + 2) % 2 = 0 then F else T) *ᵥ st F T v ((n + 2) / 2)
decreasing_by omega

theorem st_one (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) : st F T v 1 = v := by
  rw [st]

theorem st_even (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) {m : ℕ} (hm : 1 ≤ m) :
    st F T v (2 * m) = F *ᵥ st F T v m := by
  obtain ⟨n, hn⟩ : ∃ n, 2 * m = n + 2 := ⟨2 * m - 2, by omega⟩
  have h : (n + 2) % 2 = 0 := by omega
  rw [hn, st]
  simp only [h, ↓reduceIte, show (n + 2) / 2 = m by omega]

theorem st_odd (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) {m : ℕ} (hm : 1 ≤ m) :
    st F T v (2 * m + 1) = T *ᵥ st F T v m := by
  obtain ⟨n, hn⟩ : ∃ n, 2 * m + 1 = n + 2 := ⟨2 * m - 1, by omega⟩
  have h : ¬ (n + 2) % 2 = 0 := by omega
  rw [hn, st]
  simp only [h, ↓reduceIte, show (n + 2) / 2 = m by omega]

theorem st_two (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) :
    st F T v 2 = F *ᵥ v := by
  simpa [st_one] using st_even F T v (le_refl 1)

theorem st_three (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) :
    st F T v 3 = T *ᵥ v := by
  simpa [st_one] using st_odd F T v (le_refl 1)

theorem st_four (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) :
    st F T v 4 = F *ᵥ (F *ᵥ v) := by
  simpa [st_two] using st_even F T v (m := 2) (by norm_num)

theorem st_five (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) :
    st F T v 5 = T *ᵥ (F *ᵥ v) := by
  simpa [st_two] using st_odd F T v (m := 2) (by norm_num)

/-- Induction over the positive integers by appending binary digits. -/
theorem bin_induction {P : ℕ → Prop} (h1 : P 1)
    (h2 : ∀ m, 1 ≤ m → P m → P (2 * m) ∧ P (2 * m + 1)) : ∀ n, 1 ≤ n → P n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    rcases Nat.lt_or_ge n 2 with h | h
    · obtain rfl : n = 1 := by omega
      exact h1
    · have hm : 1 ≤ n / 2 := by omega
      have hP := h2 (n / 2) hm (ih (n / 2) (by omega) hm)
      rcases Nat.even_or_odd' n with ⟨k, hk | hk⟩
      · have e : n / 2 = k := by omega
        rw [e] at hP
        rw [hk]
        exact hP.1
      · have e : n / 2 = k := by omega
        rw [e] at hP
        rw [hk]
        exact hP.2

theorem log_two_mul {m : ℕ} (hm : 1 ≤ m) : Nat.log 2 (2 * m) = Nat.log 2 m + 1 := by
  rw [mul_comm, Nat.log_mul_base (by norm_num) (by omega)]

theorem log_two_mul_add_one {m : ℕ} (hm : 1 ≤ m) :
    Nat.log 2 (2 * m + 1) = Nat.log 2 m + 1 := by
  rw [Nat.log_of_one_lt_of_le (by norm_num) (by omega), show (2 * m + 1) / 2 = m by omega]

theorem st_pos {F T : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) {v : Fin d → ℝ} (hv : ∀ i, 0 < v i) :
    ∀ n, 1 ≤ n → ∀ i, 0 < st F T v n i := by
  refine bin_induction ?_ ?_
  · rw [st_one]; exact hv
  · intro m hm ih
    rw [st_even F T v hm, st_odd F T v hm]
    exact ⟨posRow_mulVec_pos hF hFR ih, posRow_mulVec_pos hT hTR ih⟩

theorem step_le {M X Y Z : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M) {s u : Fin d → ℝ}
    (hs : ∀ i, s i ≤ (X *ᵥ u) i) (hc : ∀ i j, (M * X) i j ≤ (Y * Z) i j)
    (hu : ∀ i, 0 ≤ u i) : ∀ i, (M *ᵥ s) i ≤ (Y *ᵥ (Z *ᵥ u)) i := fun i => by
  calc (M *ᵥ s) i ≤ (M *ᵥ (X *ᵥ u)) i := hM.mulVec_mono hs i
    _ = ((M * X) *ᵥ u) i := by rw [Matrix.mulVec_mulVec]
    _ ≤ ((Y * Z) *ᵥ u) i := mulVec_le_of_entry hc hu i
    _ = (Y *ᵥ (Z *ᵥ u)) i := by rw [Matrix.mulVec_mulVec]

/-- Normalization of a ternary digit: `Y_(3n+c) ≤ M_c Y_n` for
`n ≥ 1`, from the six carries and the three leading-unit comparisons. -/
theorem st_norm {F T A B C : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) {a : Fin d → ℝ} (ha : ∀ i, 0 < a i)
    (h1 : ∀ i j, (F * A) i j ≤ (A * F) i j) (h2 : ∀ i j, (T * A) i j ≤ (B * F) i j)
    (h3 : ∀ i j, (F * B) i j ≤ (C * F) i j) (h4 : ∀ i j, (T * B) i j ≤ (A * T) i j)
    (h5 : ∀ i j, (F * C) i j ≤ (B * T) i j) (h6 : ∀ i j, (T * C) i j ≤ (C * T) i j)
    (hl1 : ∀ i, (T *ᵥ a) i ≤ (A *ᵥ a) i) (hl2 : ∀ i, ((F ^ 2) *ᵥ a) i ≤ (B *ᵥ a) i)
    (hl3 : ∀ i, ((T * F) *ᵥ a) i ≤ (C *ᵥ a) i) :
    ∀ n, 1 ≤ n → (∀ i, st F T a (3 * n) i ≤ (A *ᵥ st F T a n) i) ∧
      (∀ i, st F T a (3 * n + 1) i ≤ (B *ᵥ st F T a n) i) ∧
      (∀ i, st F T a (3 * n + 2) i ≤ (C *ᵥ st F T a n) i) := by
  refine bin_induction ?_ ?_
  · rw [st_one]
    refine ⟨?_, ?_, ?_⟩
    · rw [show 3 * 1 = 3 by rfl, st_three]; exact hl1
    · rw [show 3 * 1 + 1 = 4 by rfl, st_four, Matrix.mulVec_mulVec, ← pow_two]; exact hl2
    · rw [show 3 * 1 + 2 = 5 by rfl, st_five, Matrix.mulVec_mulVec]; exact hl3
  · intro m hm ⟨ih0, ih1, ih2⟩
    have hu : ∀ i, 0 ≤ st F T a m i := fun i => (st_pos hF hT hFR hTR ha m hm i).le
    refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩
    · rw [show 3 * (2 * m) = 2 * (3 * m) by ring, st_even F T a (by omega),
        st_even F T a hm]
      exact step_le hF ih0 h1 hu
    · rw [show 3 * (2 * m) + 1 = 2 * (3 * m) + 1 by ring, st_odd F T a (by omega),
        st_even F T a hm]
      exact step_le hT ih0 h2 hu
    · rw [show 3 * (2 * m) + 2 = 2 * (3 * m + 1) by ring, st_even F T a (by omega),
        st_even F T a hm]
      exact step_le hF ih1 h3 hu
    · rw [show 3 * (2 * m + 1) = 2 * (3 * m + 1) + 1 by ring, st_odd F T a (by omega),
        st_odd F T a hm]
      exact step_le hT ih1 h4 hu
    · rw [show 3 * (2 * m + 1) + 1 = 2 * (3 * m + 2) by ring, st_even F T a (by omega),
        st_odd F T a hm]
      exact step_le hF ih2 h5 hu
    · rw [show 3 * (2 * m + 1) + 2 = 2 * (3 * m + 2) + 1 by ring, st_odd F T a (by omega),
        st_odd F T a hm]
      exact step_le hT ih2 h6 hu

/-! The potential `h(n) = r Y_n` and its Collatz comparisons -/

/-- The potential `h(n) = r · Y_n`. -/
def pot (F T : Matrix (Fin d) (Fin d) ℝ) (a r : Fin d → ℝ) (n : ℕ) : ℝ :=
  r ⬝ᵥ st F T a n

/-- The Collatz comparisons of a potential: `h(n) ≥ h(n/2)` for even
`n ≥ 2`, `h(n) ≥ h((3n+1)/2)` for odd `n ≥ 3`, and one of the two
parities strict throughout. -/
structure Dyn (h : ℕ → ℝ) : Prop where
  even : ∀ m, 1 ≤ m → h m ≤ h (2 * m)
  odd : ∀ m, 1 ≤ m → h (3 * m + 2) ≤ h (2 * m + 1)
  strict : (∀ m, 1 ≤ m → h m < h (2 * m)) ∨ (∀ m, 1 ≤ m → h (3 * m + 2) < h (2 * m + 1))

theorem dyn_of_cert {F T A B C : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F)
    (hT : IsNonneg T) (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) {a r : Fin d → ℝ}
    (hc : IsCertificate F T A B C a r) : Dyn (pot F T a r) := by
  obtain ⟨ha, hr, hrne, h1, h2, h3, h4, h5, h6, hl1, hl2, hl3, he, ho, heo⟩ := hc
  have hN := st_norm hF hT hFR hTR ha h1 h2 h3 h4 h5 h6 hl1 hl2 hl3
  have hpos := st_pos hF hT hFR hTR ha
  have hev : ∀ m, 1 ≤ m →
      pot F T a r (2 * m) - pot F T a r m = (r ᵥ* F - r) ⬝ᵥ st F T a m := by
    intro m hm
    simp only [pot]
    rw [st_even F T a hm, Matrix.dotProduct_mulVec, sub_dotProduct]
  have hod : ∀ m, 1 ≤ m →
      (r ᵥ* T - r ᵥ* C) ⬝ᵥ st F T a m ≤ pot F T a r (2 * m + 1) - pot F T a r (3 * m + 2) := by
    intro m hm
    have hle := dotProduct_mono_right hr (hN m hm).2.2
    simp only [pot]
    rw [st_odd F T a hm, sub_dotProduct, ← Matrix.dotProduct_mulVec,
      ← Matrix.dotProduct_mulVec]
    linarith
  have hstr : (r ᵥ* F - r) ≠ 0 ∨ (r ᵥ* T - r ᵥ* C) ≠ 0 := by
    by_contra hcon
    push Not at hcon
    exact heo (by rw [hcon.1, hcon.2, add_zero])
  refine ⟨fun m hm => ?_, fun m hm => ?_, ?_⟩
  · have := hev m hm
    have := dotProduct_nonneg' he (fun i => (hpos m hm i).le)
    linarith
  · have := hod m hm
    have := dotProduct_nonneg' ho (fun i => (hpos m hm i).le)
    linarith
  · rcases hstr with hne | hne
    · left
      intro m hm
      have := hev m hm
      have := dotProduct_pos he hne (hpos m hm)
      linarith
    · right
      intro m hm
      have := hod m hm
      have := dotProduct_pos ho hne (hpos m hm)
      linarith

/-- If `F = T`, then `Y_3 = Y_2` and `Y_5 = Y_4`, so the even comparison
at `4` and the odd comparison at `3` are opposite. -/
theorem false_of_F_eq_T {F A B C : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F)
    (hFR : HasPosRowSums F) {a r : Fin d → ℝ} (hc : IsCertificate F F A B C a r) : False := by
  have hD := dyn_of_cert hF hF hFR hFR hc
  have e3 : pot F F a r 3 = pot F F a r 2 := by simp only [pot, st_three, st_two]
  have e5 : pot F F a r 5 = pot F F a r 4 := by simp only [pot, st_five, st_four]
  have hE := hD.even 2 (by norm_num)
  have hO := hD.odd 1 (by norm_num)
  norm_num at hE hO
  rcases hD.strict with h | h
  · have := h 2 (by norm_num); norm_num at this; linarith
  · have := h 1 (by norm_num); norm_num at this; linarith

/-! The common positive right eigenvector obstruction -/

theorem common_eig_false (hd : 1 ≤ d) {F T A B C : Matrix (Fin d) (Fin d) ℝ}
    (hF : IsNonneg F) (hT : IsNonneg T) (hA : IsNonneg A) (hB : IsNonneg B)
    (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) (hAR : HasPosRowSums A)
    (hBR : HasPosRowSums B) {a r : Fin d → ℝ} (hc : IsCertificate F T A B C a r)
    {v : Fin d → ℝ} (hv : ∀ i, 0 < v i) {l t α β γ : ℝ} (hFv : F *ᵥ v = l • v)
    (hTv : T *ᵥ v = t • v) (hAv : A *ᵥ v = α • v) (hBv : B *ᵥ v = β • v)
    (hCv : C *ᵥ v = γ • v) : False := by
  obtain ⟨ha, hr, hrne, h1, h2, h3, h4, h5, h6, hl1, hl2, hl3, he, ho, heo⟩ := hc
  set i0 : Fin d := ⟨0, hd⟩
  have hv0 := hv i0
  have key : ∀ (M N P Q : Matrix (Fin d) (Fin d) ℝ) (x y z w : ℝ), M *ᵥ v = x • v →
      N *ᵥ v = y • v → P *ᵥ v = z • v → Q *ᵥ v = w • v →
      (∀ i j, (M * N) i j ≤ (P * Q) i j) → y * x ≤ w * z := by
    intro M N P Q x y z w hM hN hP hQ hle
    have := mulVec_le_of_entry hle (fun i => (hv i).le) i0
    rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hN, Matrix.mulVec_smul, hM, hQ,
      Matrix.mulVec_smul, hP] at this
    simp only [Pi.smul_apply, smul_eq_mul] at this
    have : (y * x) * v i0 ≤ (w * z) * v i0 := by linarith
    exact le_of_mul_le_mul_right this hv0
  have eig_pos : ∀ (M : Matrix (Fin d) (Fin d) ℝ) (x : ℝ), IsNonneg M → HasPosRowSums M →
      M *ᵥ v = x • v → 0 < x := by
    intro M x hM hMR hMv
    have := posRow_mulVec_pos hM hMR hv i0
    rw [hMv, Pi.smul_apply, smul_eq_mul] at this
    exact pos_of_mul_pos_left this hv0.le
  have hl := eig_pos F l hF hFR hFv
  have ht := eig_pos T t hT hTR hTv
  have hα := eig_pos A α hA hAR hAv
  have hβ := eig_pos B β hB hBR hBv
  have k2 := key T A B F t α β l hTv hAv hBv hFv h2
  have k3 := key F B C F l β γ l hFv hBv hCv hFv h3
  have k4 := key T B A T t β α t hTv hBv hAv hTv h4
  have k5 := key F C B T l γ β t hFv hCv hBv hTv h5
  -- the chain `tα ≤ lβ ≤ lγ ≤ tβ ≤ tα` closes
  have hβα : β ≤ α := le_of_mul_le_mul_left (show t * β ≤ t * α by nlinarith [k4]) ht
  have hαβ : α ≤ β := le_of_mul_le_mul_left (show t * α ≤ t * β by nlinarith [k2, k3, k5]) ht
  have hαβe : β = α := le_antisymm hβα hαβ
  rw [hαβe] at k2 k3 k5 hBv
  have hγ1 : α ≤ γ := le_of_mul_le_mul_left (show l * α ≤ l * γ by nlinarith [k3]) hl
  have hγ2 : γ ≤ α := le_of_mul_le_mul_left (show l * γ ≤ l * α by nlinarith [k2, k5]) hl
  have hγe : γ = α := le_antisymm hγ2 hγ1
  rw [hγe] at hCv
  have htl1 : t ≤ l := le_of_mul_le_mul_left (show α * t ≤ α * l by nlinarith [k2]) hα
  have htl2 : l ≤ t := le_of_mul_le_mul_left (show α * l ≤ α * t by nlinarith [k5]) hα
  have htl : t = l := le_antisymm htl1 htl2
  rw [htl] at hTv
  -- the dynamic rows evaluated on `v`
  have hrv := dotProduct_pos hr hrne hv
  have hev : (r ᵥ* F - r) ⬝ᵥ v = (l - 1) * (r ⬝ᵥ v) := by
    rw [sub_dotProduct, ← Matrix.dotProduct_mulVec, hFv, dotProduct_smul, smul_eq_mul]; ring
  have hov : (r ᵥ* T - r ᵥ* C) ⬝ᵥ v = (l - α) * (r ⬝ᵥ v) := by
    rw [sub_dotProduct, ← Matrix.dotProduct_mulVec, ← Matrix.dotProduct_mulVec, hTv, hCv,
      dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]; ring
  have he0 := dotProduct_nonneg' he (fun i => (hv i).le)
  have ho0 := dotProduct_nonneg' ho (fun i => (hv i).le)
  rw [hev] at he0
  rw [hov] at ho0
  have hlone : 1 ≤ l := by nlinarith
  have hαl : α ≤ l := by nlinarith
  -- growth: `θ l^(log₂ 3^k) ≤ Θ α^k`
  obtain ⟨θ, hθ, hθa⟩ := exists_smul_le hd ha hv
  obtain ⟨Θ, hΘ0, hΘa⟩ := exists_le_smul (fun i => (ha i).le) hv
  have hN := st_norm hF hT hFR hTR ha h1 h2 h3 h4 h5 h6 hl1 hl2 hl3
  have lower : ∀ n, 1 ≤ n → ∀ i, θ * l ^ Nat.log 2 n * v i ≤ st F T a n i := by
    refine bin_induction ?_ ?_
    · intro i; rw [st_one, Nat.log_one_right, pow_zero, mul_one]; exact hθa i
    · intro m hm ih
      have hsm : ∀ i, ((θ * l ^ Nat.log 2 m) • v) i ≤ st F T a m i := fun i => by
        rw [Pi.smul_apply, smul_eq_mul]; exact ih i
      constructor
      · intro i
        have := hF.mulVec_mono hsm i
        rw [st_even F T a hm, log_two_mul hm]
        rw [Matrix.mulVec_smul, hFv, Pi.smul_apply, Pi.smul_apply, smul_eq_mul,
          smul_eq_mul] at this
        rw [pow_succ]; linarith
      · intro i
        have := hT.mulVec_mono hsm i
        rw [st_odd F T a hm, log_two_mul_add_one hm]
        rw [Matrix.mulVec_smul, hTv, Pi.smul_apply, Pi.smul_apply, smul_eq_mul,
          smul_eq_mul] at this
        rw [pow_succ]; linarith
  have upper : ∀ k : ℕ, ∀ i, st F T a (3 ^ k) i ≤ Θ * α ^ k * v i := by
    intro k
    induction k with
    | zero => intro i; rw [pow_zero, st_one, pow_zero, mul_one]; exact hΘa i
    | succ k ih =>
      intro i
      have hk : 1 ≤ 3 ^ k := Nat.one_le_pow k 3 (by norm_num)
      have hsm : ∀ i, st F T a (3 ^ k) i ≤ ((Θ * α ^ k) • v) i := fun i => by
        rw [Pi.smul_apply, smul_eq_mul]; exact ih i
      have := hA.mulVec_mono hsm i
      rw [Matrix.mulVec_smul, hAv, Pi.smul_apply, Pi.smul_apply, smul_eq_mul,
        smul_eq_mul] at this
      have h3k := (hN (3 ^ k) hk).1 i
      rw [pow_succ', pow_succ]
      nlinarith
  have growth : ∀ k : ℕ, θ * l ^ Nat.log 2 (3 ^ k) ≤ Θ * α ^ k := by
    intro k
    have hk : 1 ≤ 3 ^ k := Nat.one_le_pow k 3 (by norm_num)
    have := (lower (3 ^ k) hk i0).trans (upper k i0)
    exact le_of_mul_le_mul_right this hv0
  rcases lt_or_ge 1 l with hl1' | hl1'
  · -- `l > 1`: `θ l^(3j) ≤ Θ l^(2j)`
    have : l ^ 3 ≤ l ^ 2 := by
      refine le_of_pow_bound (by positivity) hθ (Θ := Θ) fun j => ?_
      calc θ * (l ^ 3) ^ j = θ * l ^ (3 * j) := by rw [← pow_mul]
        _ ≤ θ * l ^ Nat.log 2 (3 ^ (2 * j)) :=
            mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hl1'.le (three_mul_le_log j)) hθ.le
        _ ≤ Θ * α ^ (2 * j) := growth (2 * j)
        _ ≤ Θ * l ^ (2 * j) :=
            mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hα.le hαl (2 * j)) hΘ0
        _ = Θ * (l ^ 2) ^ j := by rw [← pow_mul]
    have h2 : 0 < l ^ 2 := by positivity
    nlinarith [mul_lt_mul_of_pos_left hl1' h2]
  · -- `l = 1`: the even row vanishes on `v`, so the odd row is strict and `α < 1`
    have hle : l = 1 := le_antisymm hl1' hlone
    rw [hle] at hev hov growth
    have hene : ¬ (r ᵥ* F - r) ≠ 0 := fun hne => by
      have := dotProduct_pos he hne hv
      rw [hev] at this
      linarith
    have hone : ¬ (r ᵥ* T - r ᵥ* C) = 0 := fun h0 => heo (by
      rw [not_not.mp hene, h0, add_zero])
    have hα1 : α < 1 := by
      have := dotProduct_pos ho hone hv
      rw [hov] at this
      nlinarith
    have : (1 : ℝ) ≤ α :=
      le_of_pow_bound hα hθ (Θ := Θ) fun k => by simpa using growth k
    linarith

/-! Row positivity of the ternary matrices and dimension one -/

theorem abc_posRow {F T A B C : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (hA : IsNonneg A) (hB : IsNonneg B) (hC : IsNonneg C) (hFR : HasPosRowSums F)
    (hTR : HasPosRowSums T) {a r : Fin d → ℝ} (hc : IsCertificate F T A B C a r) :
    HasPosRowSums A ∧ HasPosRowSums B ∧ HasPosRowSums C := by
  obtain ⟨ha, -, -, -, -, -, -, -, -, hl1, hl2, hl3, -⟩ := hc
  have hFa := posRow_mulVec_pos hF hFR ha
  refine ⟨hasPosRowSums_of_mulVec_pos hA (w := a) fun i => ?_,
    hasPosRowSums_of_mulVec_pos hB (w := a) fun i => ?_,
    hasPosRowSums_of_mulVec_pos hC (w := a) fun i => ?_⟩
  · exact (posRow_mulVec_pos hT hTR ha i).trans_le (hl1 i)
  · have := hl2 i
    rw [pow_two, ← Matrix.mulVec_mulVec] at this
    exact (posRow_mulVec_pos hF hFR hFa i).trans_le this
  · have := hl3 i
    rw [← Matrix.mulVec_mulVec] at this
    exact (posRow_mulVec_pos hT hTR hFa i).trans_le this

/-- Dimension one: every positive vector is a common eigenvector. -/
theorem dim_one {F T A B C : Matrix (Fin 1) (Fin 1) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (hA : IsNonneg A) (hB : IsNonneg B) (hC : IsNonneg C) (hFR : HasPosRowSums F)
    (hTR : HasPosRowSums T) {a r : Fin 1 → ℝ} (hc : IsCertificate F T A B C a r) : False := by
  obtain ⟨hAR, hBR, -⟩ := abc_posRow hF hT hA hB hC hFR hTR hc
  have e : ∀ M : Matrix (Fin 1) (Fin 1) ℝ, M *ᵥ (fun _ => (1 : ℝ)) = M 0 0 • fun _ => 1 :=
    fun M => by
      ext i
      fin_cases i
      simp [Matrix.mulVec, dotProduct]
  exact common_eig_false le_rfl hF hT hA hB hFR hTR hAR hBR hc (fun _ => one_pos)
    (e F) (e T) (e A) (e B) (e C)

/-! Coordinate symmetry -/

theorem isNonneg_submatrix {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    (σ : Fin d ≃ Fin d) : IsNonneg (M.submatrix σ σ) := fun _ _ => hM _ _

theorem hasPosRowSums_submatrix {M : Matrix (Fin d) (Fin d) ℝ} (hM : HasPosRowSums M)
    (σ : Fin d ≃ Fin d) : HasPosRowSums (M.submatrix σ σ) := fun i => by
  have := hM (σ i)
  simpa [Matrix.submatrix_apply, Equiv.sum_comp σ (fun j => M (σ i) j)] using this

theorem submatrix_mulVec_comp (M : Matrix (Fin d) (Fin d) ℝ) (σ : Fin d ≃ Fin d)
    (v : Fin d → ℝ) : M.submatrix σ σ *ᵥ (v ∘ σ) = (M *ᵥ v) ∘ σ := by
  rw [Matrix.submatrix_mulVec_equiv]
  congr 2
  funext x
  simp

theorem comp_vecMul_submatrix (M : Matrix (Fin d) (Fin d) ℝ) (σ : Fin d ≃ Fin d)
    (v : Fin d → ℝ) : (v ∘ σ) ᵥ* M.submatrix σ σ = (v ᵥ* M) ∘ σ := by
  rw [Matrix.submatrix_vecMul_equiv]
  congr 2
  funext x
  simp

/-- A simultaneous permutation of coordinates preserves certificates. -/
theorem cert_submatrix {F T A B C : Matrix (Fin d) (Fin d) ℝ} {a r : Fin d → ℝ}
    (hc : IsCertificate F T A B C a r) (σ : Fin d ≃ Fin d) :
    IsCertificate (F.submatrix σ σ) (T.submatrix σ σ) (A.submatrix σ σ) (B.submatrix σ σ)
      (C.submatrix σ σ) (a ∘ σ) (r ∘ σ) := by
  obtain ⟨ha, hr, hrne, h1, h2, h3, h4, h5, h6, hl1, hl2, hl3, he, ho, heo⟩ := hc
  have hm : ∀ M N : Matrix (Fin d) (Fin d) ℝ,
      M.submatrix σ σ * N.submatrix σ σ = (M * N).submatrix σ σ :=
    fun M N => Matrix.submatrix_mul_equiv M N σ σ σ
  refine ⟨fun _ => ha _, fun _ => hr _, fun h => hrne ?_, fun _ _ => ?_, fun _ _ => ?_,
    fun _ _ => ?_, fun _ _ => ?_, fun _ _ => ?_, fun _ _ => ?_, fun _ => ?_, fun _ => ?_,
    fun _ => ?_, fun i => ?_, fun i => ?_, fun h => heo ?_⟩
  · funext i
    have := congrFun h (σ.symm i)
    simpa using this
  · rw [hm, hm]; exact h1 _ _
  · rw [hm, hm]; exact h2 _ _
  · rw [hm, hm]; exact h3 _ _
  · rw [hm, hm]; exact h4 _ _
  · rw [hm, hm]; exact h5 _ _
  · rw [hm, hm]; exact h6 _ _
  · rw [submatrix_mulVec_comp, submatrix_mulVec_comp]; exact hl1 _
  · rw [pow_two, hm, ← pow_two, submatrix_mulVec_comp, submatrix_mulVec_comp]; exact hl2 _
  · rw [hm, submatrix_mulVec_comp, submatrix_mulVec_comp]; exact hl3 _
  · rw [comp_vecMul_submatrix]
    have := he (σ i)
    simpa using this
  · rw [comp_vecMul_submatrix, comp_vecMul_submatrix]
    have := ho (σ i)
    simpa using this
  · rw [comp_vecMul_submatrix, comp_vecMul_submatrix, comp_vecMul_submatrix] at h
    funext i
    have := congrFun h (σ.symm i)
    simpa using this

/-! Two-dimensional linear algebra -/

/-- Two independent eigenvectors with one eigenvalue make a `2 × 2`
matrix scalar. -/
theorem scalar_of_indep {M : Matrix (Fin 2) (Fin 2) ℝ} {x y : Fin 2 → ℝ} {ν : ℝ}
    (hx : M *ᵥ x = ν • x) (hy : M *ᵥ y = ν • y) (hxy : x 0 * y 1 - x 1 * y 0 ≠ 0) :
    M = ν • 1 := by
  have ex0 := congrFun hx 0
  have ex1 := congrFun hx 1
  have ey0 := congrFun hy 0
  have ey1 := congrFun hy 1
  simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at ex0 ex1 ey0 ey1
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> apply mul_left_cancel₀ hxy
  · linear_combination y 1 * ex0 - x 1 * ey0
  · linear_combination -(y 0 * ex0) + x 0 * ey0
  · linear_combination y 1 * ex1 - x 1 * ey1
  · linear_combination -(y 0 * ex1) + x 0 * ey1

/-- Two positive eigenvectors of a nonnegative matrix share their
eigenvalue. -/
theorem eig_eq_of_pos (hd : 1 ≤ d) {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    {x y : Fin d → ℝ} (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i) {α β : ℝ}
    (hMx : M *ᵥ x = α • x) (hMy : M *ᵥ y = β • y) : α = β := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨⟨0, hd⟩, Finset.mem_univ _⟩
  -- at an index `i` minimizing (resp. maximizing) `x/y`, compare `y_i (Mx)_i` and `x_i (My)_i`
  have cmp : ∀ i, (∀ j, x i * y j ≤ x j * y i) → β ≤ α := by
    intro i hi
    have hsum : x i * (M *ᵥ y) i ≤ y i * (M *ᵥ x) i := by
      simp only [Matrix.mulVec, dotProduct, Finset.mul_sum]
      exact Finset.sum_le_sum fun j _ => by nlinarith [hM i j, hi j]
    rw [hMx, hMy] at hsum
    simp only [Pi.smul_apply, smul_eq_mul] at hsum
    have := mul_pos (hx i) (hy i)
    nlinarith
  have cmp' : ∀ i, (∀ j, x j * y i ≤ x i * y j) → α ≤ β := by
    intro i hi
    have hsum : y i * (M *ᵥ x) i ≤ x i * (M *ᵥ y) i := by
      simp only [Matrix.mulVec, dotProduct, Finset.mul_sum]
      exact Finset.sum_le_sum fun j _ => by nlinarith [hM i j, hi j]
    rw [hMx, hMy] at hsum
    simp only [Pi.smul_apply, smul_eq_mul] at hsum
    have := mul_pos (hx i) (hy i)
    nlinarith
  obtain ⟨i, -, hi⟩ := Finset.exists_min_image Finset.univ (fun i => x i / y i) hne
  obtain ⟨k, -, hk⟩ := Finset.exists_max_image Finset.univ (fun i => x i / y i) hne
  refine le_antisymm (cmp' k fun j => ?_) (cmp i fun j => ?_)
  · have := hk j (Finset.mem_univ j)
    rwa [div_le_div_iff₀ (hy j) (hy k)] at this
  · have := hi j (Finset.mem_univ j)
    rwa [div_le_div_iff₀ (hy i) (hy j)] at this

/-- A real eigenvalue of a nonnegative matrix with a positive eigenvector
`v` is at most the eigenvalue of `v` in absolute value. -/
theorem abs_eig_le (hd : 1 ≤ d) {S : Matrix (Fin d) (Fin d) ℝ} (hS : IsNonneg S)
    {v : Fin d → ℝ} (hv : ∀ i, 0 < v i) {ρ : ℝ} (hSv : S *ᵥ v = ρ • v)
    {w : Fin d → ℝ} {ν : ℝ} (hSw : S *ᵥ w = ν • w) (hw : w ≠ 0) : |ν| ≤ ρ := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨⟨0, hd⟩, Finset.mem_univ _⟩
  obtain ⟨i, -, hi⟩ := Finset.exists_max_image Finset.univ (fun j => |w j| / v j) hne
  set c := |w i| / v i with hc
  have hwj : ∀ j, |w j| ≤ c * v j := fun j => by
    have := hi j (Finset.mem_univ j)
    rwa [div_le_iff₀ (hv j)] at this
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hw
  have hc0 : 0 < c := by
    have := hwj j
    have : 0 < |w j| := abs_pos.mpr hj
    have := hv j
    by_contra h
    push Not at h
    nlinarith
  have hwi : |w i| = c * v i := by rw [hc, div_mul_cancel₀ _ (hv i).ne']
  have key : |ν| * |w i| ≤ ρ * |w i| := by
    have e := congrFun hSw i
    simp only [Pi.smul_apply, smul_eq_mul] at e
    rw [← abs_mul, ← e]
    calc |(S *ᵥ w) i| = |∑ j, S i j * w j| := rfl
      _ ≤ ∑ j, |S i j * w j| := Finset.abs_sum_le_sum_abs _ _
      _ = ∑ j, S i j * |w j| := by
          congr 1; funext j; rw [abs_mul, abs_of_nonneg (hS i j)]
      _ ≤ ∑ j, S i j * (c * v j) :=
          Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hwj j) (hS i j)
      _ = c * (S *ᵥ v) i := by
          simp only [Matrix.mulVec, dotProduct, Finset.mul_sum]; congr 1; funext j; ring
      _ = ρ * |w i| := by
          rw [hSv, Pi.smul_apply, smul_eq_mul, hwi]; ring
  have : 0 < |w i| := by rw [hwi]; exact mul_pos hc0 (hv i)
  exact le_of_mul_le_mul_right key this

/-- An irreducible nonnegative `2 × 2` matrix has a positive eigenvector. -/
theorem perron_two {S : Matrix (Fin 2) (Fin 2) ℝ} (h01 : 0 < S 0 1) (h10 : 0 < S 1 0) :
    ∃ v : Fin 2 → ℝ, (∀ i, 0 < v i) ∧ ∃ ρ : ℝ, S *ᵥ v = ρ • v := by
  set D := (S 0 0 - S 1 1) ^ 2 + 4 * S 0 1 * S 1 0 with hD
  have hD0 : 0 ≤ D := by positivity
  set q := Real.sqrt D with hq
  have hq2 : q ^ 2 = D := Real.sq_sqrt hD0
  have hq0 : 0 ≤ q := Real.sqrt_nonneg _
  have hpos : 0 < S 1 1 - S 0 0 + q := by nlinarith [mul_pos h01 h10]
  refine ⟨![S 0 1, (S 1 1 - S 0 0 + q) / 2], fun i => ?_, (S 0 0 + S 1 1 + q) / 2, ?_⟩
  · fin_cases i
    · simpa using h01
    · simp; linarith
  · ext i
    fin_cases i
    · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]; ring
    · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
      linear_combination (-1 / 4 : ℝ) * hq2

/-- A nonnegative `2 × 2` matrix with positive row sums and zero
determinant is an outer product `u p` with `u > 0`, `p ≥ 0`, `p ≠ 0`. -/
theorem rank_one {M : Matrix (Fin 2) (Fin 2) ℝ} (hM : IsNonneg M) (hMR : HasPosRowSums M)
    (hdet : M.det = 0) : ∃ u p : Fin 2 → ℝ, (∀ i, 0 < u i) ∧ (∀ j, 0 ≤ p j) ∧ p ≠ 0 ∧
      M = vecMulVec u p := by
  have h0 := hMR 0
  have h1 := hMR 1
  simp only [Fin.sum_univ_two] at h0 h1
  rw [Matrix.det_fin_two] at hdet
  refine ⟨fun i => ∑ j, M i j, fun j => M 0 j / (M 0 0 + M 0 1), fun i => hMR i,
    fun j => div_nonneg (hM 0 j) h0.le, fun h => ?_, ?_⟩
  · have e0 := congrFun h 0
    have e1 := congrFun h 1
    simp only [Pi.zero_apply, div_eq_zero_iff] at e0 e1
    rcases e0 with e0 | e0 <;> rcases e1 with e1 | e1 <;> linarith
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [vecMulVec_apply, Fin.sum_univ_two] <;>
      field_simp <;>
      first
        | linear_combination hdet
        | linear_combination -hdet

/-- Equal outer products have proportional factors. -/
theorem outer_eq {x y p q : Fin d → ℝ} (h : vecMulVec x p = vecMulVec y q) (hy : y ≠ 0)
    (hp : p ≠ 0) : ∃ c : ℝ, x = c • y ∧ q = c • p := by
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hp
  obtain ⟨i, hi⟩ := Function.ne_iff.mp hy
  have e : ∀ k l, x k * p l = y k * q l := fun k l => by
    have := congrFun (congrFun h k) l
    simpa [vecMulVec_apply] using this
  have hj' : p j ≠ 0 := by simpa using hj
  have hi' : y i ≠ 0 := by simpa using hi
  refine ⟨q j / p j, funext fun k => ?_, funext fun l => ?_⟩
  · simp only [Pi.smul_apply, smul_eq_mul]
    rw [div_mul_eq_mul_div, eq_div_iff hj']
    linear_combination e k j
  · simp only [Pi.smul_apply, smul_eq_mul]
    have h1 := e i j
    have h2 := e i l
    rw [div_mul_eq_mul_div, eq_div_iff hj']
    apply mul_left_cancel₀ hi'
    linear_combination p l * h1 - p j * h2

/-- `(M u) p = u (p N)` makes `u` and `p` eigenvectors with one eigenvalue. -/
theorem comm_outer {M N : Matrix (Fin d) (Fin d) ℝ} {u p : Fin d → ℝ}
    (h : M * vecMulVec u p = vecMulVec u p * N) (hu : u ≠ 0) (hp : p ≠ 0) :
    ∃ c : ℝ, M *ᵥ u = c • u ∧ p ᵥ* N = c • p := by
  rw [Matrix.mul_vecMulVec, Matrix.vecMulVec_mul] at h
  exact outer_eq h hu hp

/-- In two dimensions, a vector proportional-by-determinant to a
positive vector is a multiple of it. -/
theorem eq_smul_of_det {x y : Fin 2 → ℝ} (hy : ∀ i, 0 < y i)
    (h : x 0 * y 1 - x 1 * y 0 = 0) : x = (x 0 / y 0) • y := by
  have := hy 0
  ext i
  fin_cases i
  · simp; field_simp
  · simp; field_simp; linear_combination -h

/-! Support reduction -/

/-- The six carry defects sum to the commutator `VS - SV` with
`V = A + B + C`, `S = F + T`. -/
theorem defect_sum (F T A B C : Matrix (Fin d) (Fin d) ℝ) :
    (A + B + C) * (F + T) - (F + T) * (A + B + C) =
      (A * F - F * A) + (B * F - T * A) + (C * F - F * B) + (A * T - T * B) +
        (B * T - F * C) + (C * T - T * C) := by
  simp only [Matrix.mul_add, Matrix.add_mul]
  abel

/-- The six exact carries. -/
structure Exact (F T A B C : Matrix (Fin d) (Fin d) ℝ) : Prop where
  aF : A * F = F * A
  bF : B * F = T * A
  cF : C * F = F * B
  aT : A * T = T * B
  bT : B * T = F * C
  cT : C * T = T * C

theorem Exact.swap {F T A B C : Matrix (Fin d) (Fin d) ℝ} (h : Exact F T A B C) :
    Exact T F C B A := ⟨h.cT, h.bT, h.aT, h.cF, h.bF, h.aF⟩

/-- If the commutator vanishes, every carry is exact. -/
theorem exact_of_comm {F T A B C : Matrix (Fin d) (Fin d) ℝ}
    (h1 : ∀ i j, (F * A) i j ≤ (A * F) i j) (h2 : ∀ i j, (T * A) i j ≤ (B * F) i j)
    (h3 : ∀ i j, (F * B) i j ≤ (C * F) i j) (h4 : ∀ i j, (T * B) i j ≤ (A * T) i j)
    (h5 : ∀ i j, (F * C) i j ≤ (B * T) i j) (h6 : ∀ i j, (T * C) i j ≤ (C * T) i j)
    (h0 : (A + B + C) * (F + T) - (F + T) * (A + B + C) = 0) : Exact F T A B C := by
  rw [defect_sum] at h0
  have e : ∀ i j, (A * F - F * A) i j + (B * F - T * A) i j + (C * F - F * B) i j +
      (A * T - T * B) i j + (B * T - F * C) i j + (C * T - T * C) i j = 0 := fun i j => by
    have := congrFun (congrFun h0 i) j
    simpa using this
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> ext i j <;>
    · have := e i j
      simp only [Matrix.sub_apply] at this
      linarith [h1 i j, h2 i j, h3 i j, h4 i j, h5 i j, h6 i j]

/-- The `2 × 2` support reduction: a nonnegative pair `V, S` with
entrywise nonnegative commutator `VS - SV` is simultaneously upper or
lower triangular, or commutes with `S` irreducible or scalar. -/
theorem support_two {V S : Matrix (Fin 2) (Fin 2) ℝ} (hV : IsNonneg V) (hS : IsNonneg S)
    (hK : ∀ i j, 0 ≤ (V * S - S * V) i j) :
    (S 1 0 = 0 ∧ V 1 0 = 0) ∨ (S 0 1 = 0 ∧ V 0 1 = 0) ∨
      (V * S - S * V = 0 ∧
        ((0 < S 0 1 ∧ 0 < S 1 0) ∨ (S 0 1 = 0 ∧ S 1 0 = 0 ∧ S 0 0 = S 1 1))) := by
  have k00 := hK 0 0
  have k01 := hK 0 1
  have k10 := hK 1 0
  have k11 := hK 1 1
  simp [Matrix.mul_apply, Fin.sum_univ_two] at k00 k01 k10 k11
  have v01 := hV 0 1
  have v10 := hV 1 0
  have s01 := hS 0 1
  have s10 := hS 1 0
  have hdiag : V 0 1 * S 1 0 = S 0 1 * V 1 0 := by linarith
  have hcomm : ∀ (h01 : (V * S - S * V) 0 1 = 0) (h10 : (V * S - S * V) 1 0 = 0),
      V * S - S * V = 0 := by
    intro h01 h10
    ext i j
    fin_cases i <;> fin_cases j
    · simp [Matrix.mul_apply, Fin.sum_univ_two]; linarith
    · exact h01
    · exact h10
    · simp [Matrix.mul_apply, Fin.sum_univ_two]; linarith
  rcases s10.lt_or_eq with s10p | s10z
  · rcases s01.lt_or_eq with s01p | s01z
    · -- irreducible: `s10 X01 + s01 X10 = 0`
      right; right
      have hsum : S 1 0 * (V 0 0 * S 0 1 + V 0 1 * S 1 1 - (S 0 0 * V 0 1 + S 0 1 * V 1 1)) +
          S 0 1 * (V 1 0 * S 0 0 + V 1 1 * S 1 0 - (S 1 0 * V 0 0 + S 1 1 * V 1 0)) = 0 := by
        linear_combination (S 1 1 - S 0 0) * hdiag
      have hx : V 0 0 * S 0 1 + V 0 1 * S 1 1 - (S 0 0 * V 0 1 + S 0 1 * V 1 1) = 0 := by
        nlinarith [mul_nonneg s10p.le (sub_nonneg.mpr k01),
          mul_nonneg s01p.le (sub_nonneg.mpr k10)]
      have hy : V 1 0 * S 0 0 + V 1 1 * S 1 0 - (S 1 0 * V 0 0 + S 1 1 * V 1 0) = 0 := by
        nlinarith [mul_nonneg s10p.le (sub_nonneg.mpr k01),
          mul_nonneg s01p.le (sub_nonneg.mpr k10)]
      refine ⟨hcomm ?_ ?_, Or.inl ⟨s01p, s10p⟩⟩
      · simp [Matrix.mul_apply, Fin.sum_univ_two]; linarith
      · simp [Matrix.mul_apply, Fin.sum_univ_two]; linarith
    · -- `S` lower triangular: the diagonal entry forces `V 0 1 = 0`
      right; left
      refine ⟨s01z.symm, ?_⟩
      rw [← s01z] at hdiag
      have := mul_eq_zero.mp (by linarith : V 0 1 * S 1 0 = 0)
      rcases this with h | h
      · exact h
      · linarith
  · rcases s01.lt_or_eq with s01p | s01z
    · -- `S` upper triangular: the diagonal entry forces `V 1 0 = 0`
      left
      refine ⟨s10z.symm, ?_⟩
      rw [← s10z] at hdiag
      have := mul_eq_zero.mp (by linarith : S 0 1 * V 1 0 = 0)
      rcases this with h | h
      · linarith
      · exact h
    · -- `S` diagonal
      have hs10 : S 1 0 = 0 := s10z.symm
      have hs01 : S 0 1 = 0 := s01z.symm
      simp only [hs10, hs01, zero_mul, mul_zero, add_zero, zero_add] at k01 k10
      rcases lt_trichotomy (S 0 0) (S 1 1) with hlt | heq | hgt
      · left
        refine ⟨hs10, ?_⟩
        nlinarith
      · right; right
        refine ⟨hcomm ?_ ?_, Or.inr ⟨hs01, hs10, heq⟩⟩
        · simp [Matrix.mul_apply, Fin.sum_univ_two, hs01, heq]
          ring
        · simp [Matrix.mul_apply, Fin.sum_univ_two, hs10, heq]
          ring
      · right; left
        refine ⟨hs01, ?_⟩
        nlinarith

/-! The finite prefix obstruction and trajectory chains -/

/-- The prefix obstruction of L5358: the segment `27 → 890` of the
shortcut trajectory against the binary extension
`27 → 55 → 111 → 222 → 445 → 890`. -/
theorem prefix_false {h : ℕ → ℝ} (hD : Dyn h) (hP : ∀ n, 1 ≤ n → h n ≤ h (2 * n + 1)) :
    False := by
  have o1 := hD.odd 13 (by norm_num)
  have o2 := hD.odd 20 (by norm_num)
  have e3 := hD.even 31 (by norm_num)
  have o4 := hD.odd 15 (by norm_num)
  have o5 := hD.odd 23 (by norm_num)
  have o6 := hD.odd 35 (by norm_num)
  have o7 := hD.odd 53 (by norm_num)
  have o8 := hD.odd 80 (by norm_num)
  have e9 := hD.even 121 (by norm_num)
  have o10 := hD.odd 60 (by norm_num)
  have e11 := hD.even 91 (by norm_num)
  have o12 := hD.odd 45 (by norm_num)
  have o13 := hD.odd 68 (by norm_num)
  have e14 := hD.even 103 (by norm_num)
  have o15 := hD.odd 51 (by norm_num)
  have o16 := hD.odd 77 (by norm_num)
  have o17 := hD.odd 116 (by norm_num)
  have e18 := hD.even 175 (by norm_num)
  have o19 := hD.odd 87 (by norm_num)
  have o20 := hD.odd 131 (by norm_num)
  have o21 := hD.odd 197 (by norm_num)
  have o22 := hD.odd 296 (by norm_num)
  have p1 := hP 27 (by norm_num)
  have p2 := hP 55 (by norm_num)
  have p3 := hD.even 111 (by norm_num)
  have p4 := hP 222 (by norm_num)
  have p5 := hD.even 445 (by norm_num)
  norm_num at o1 o2 e3 o4 o5 o6 o7 o8 e9 o10 e11 o12 o13 e14 o15 o16 o17 e18 o19
  norm_num at o20 o21 o22 p1 p2 p3 p4 p5
  rcases hD.strict with hs | hs
  · have := hs 31 (by norm_num)
    norm_num at this
    linarith
  · have := hs 13 (by norm_num)
    norm_num at this
    linarith

/-- Two odd steps: `4m - 1 → 6m - 1 → 9m - 1`. -/
theorem nine_le_four {h : ℕ → ℝ} (hD : Dyn h) {m : ℕ} (hm : 1 ≤ m) :
    h (9 * m - 1) ≤ h (4 * m - 1) := by
  obtain ⟨k, rfl⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
  have h1 := hD.odd (2 * k + 1) (by omega)
  have h2 := hD.odd (3 * k + 2) (by omega)
  rw [show 9 * (k + 1) - 1 = 3 * (3 * k + 2) + 2 by omega,
    show 4 * (k + 1) - 1 = 2 * (2 * k + 1) + 1 by omega]
  rw [show 2 * (3 * k + 2) + 1 = 3 * (2 * k + 1) + 2 by omega] at h2
  linarith

theorem nine_pow_le_four_pow {h : ℕ → ℝ} (hD : Dyn h) (j : ℕ) :
    ∀ m, 1 ≤ m → h (9 ^ j * m - 1) ≤ h (4 ^ j * m - 1) := by
  induction j with
  | zero => intro m _; simp
  | succ j ih =>
    intro m hm
    have h4 : 1 ≤ 4 ^ j * m := Nat.one_le_iff_ne_zero.mpr (by positivity)
    calc h (9 ^ (j + 1) * m - 1) = h (9 ^ j * (9 * m) - 1) := by rw [pow_succ, mul_assoc]
      _ ≤ h (4 ^ j * (9 * m) - 1) := ih (9 * m) (by omega)
      _ = h (9 * (4 ^ j * m) - 1) := by ring_nf
      _ ≤ h (4 * (4 ^ j * m) - 1) := nine_le_four hD h4
      _ = h (4 ^ (j + 1) * m - 1) := by ring_nf

/-- Appending `L` ones: `Y_(2^L (n+1) - 1) = T^L Y_n`. -/
theorem st_ones (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) {n : ℕ} (hn : 1 ≤ n) :
    ∀ L : ℕ, st F T v (2 ^ L * (n + 1) - 1) = (fun w => T *ᵥ w)^[L] (st F T v n) := by
  intro L
  induction L with
  | zero => simp
  | succ L ih =>
    have h1 : 1 ≤ 2 ^ L * (n + 1) - 1 := by
      have := Nat.one_le_two_pow (n := L)
      have : 2 ≤ 2 ^ L * (n + 1) := by nlinarith
      omega
    rw [Function.iterate_succ_apply', ← ih, ← st_odd F T v h1]
    congr 1
    have := Nat.one_le_two_pow (n := L)
    rw [pow_succ]
    have : 1 ≤ 2 ^ L * (n + 1) := by nlinarith
    rw [show 2 ^ L * 2 * (n + 1) = 2 * (2 ^ L * (n + 1)) by ring]
    omega

/-! The simultaneously upper-triangular case -/

/-- The scalar part of the triangular case, with `F = [[α,f],[0,l]]`,
`T = [[τ,t],[0,η]]`, `A = [[a1,a0],[0,a2]]`, `B = [[b1,b0],[0,b2]]`,
`C = [[c1,c0],[0,c2]]`, `a = (x,y)` and `r = (r0,r1)`: either a
contradiction, or `r0 > 0`, `α ≥ 1` and the binary matrices share their
diagonal. -/
theorem tri_alg {α f l τ t η a1 a0 a2 b1 b0 b2 c1 c0 c2 x y r0 r1 : ℝ}
    (hf : 0 ≤ f) (hτ : 0 ≤ τ) (ht : 0 ≤ t) (ha1 : 0 ≤ a1) (hb1 : 0 ≤ b1) (hc1 : 0 ≤ c1)
    (hx : 0 < x) (hy : 0 < y)
    (hr0 : 0 ≤ r0) (hr1 : 0 ≤ r1) (hr : 0 < r0 ∨ 0 < r1)
    (hl : 0 < l) (hη : 0 < η) (hτt : 0 < τ + t)
    (c1' : α * a0 + f * a2 ≤ a1 * f + a0 * l)
    (c200 : τ * a1 ≤ b1 * α)
    (c211 : η * a2 ≤ b2 * l)
    (c300 : α * b1 ≤ c1 * α)
    (c301 : α * b0 + f * b2 ≤ c1 * f + c0 * l)
    (c311 : l * b2 ≤ c2 * l)
    (c400 : τ * b1 ≤ a1 * τ)
    (c411 : η * b2 ≤ a2 * η)
    (c500 : α * c1 ≤ b1 * τ)
    (c501 : α * c0 + f * c2 ≤ b1 * t + b0 * η)
    (c511 : l * c2 ≤ b2 * η)
    (c6 : τ * c0 + t * c2 ≤ c1 * t + c0 * η)
    (b10 : τ * x + t * y ≤ a1 * x + a0 * y)
    (b11 : η * y ≤ a2 * y)
    (b21 : l * l * y ≤ b2 * y)
    (b30 : τ * α * x + (τ * f + t * l) * y ≤ c1 * x + c0 * y)
    (e0 : 0 ≤ r0 * α - r0) (e1 : 0 ≤ r0 * f + r1 * l - r1)
    (o0 : 0 ≤ r0 * τ - r0 * c1) (o1 : 0 ≤ r0 * t + r1 * η - (r0 * c0 + r1 * c2))
    (heo : r0 * α - r0 = 0 → r0 * f + r1 * l - r1 = 0 → r0 * τ - r0 * c1 = 0 →
      r0 * t + r1 * η - (r0 * c0 + r1 * c2) = 0 → False) :
    0 < r0 ∧ 1 ≤ α ∧ τ = α ∧ η = l := by
  -- the bottom diagonal: `η = l` and `a2 = b2 = c2 = μ ≥ max(l, l²)`
  have hb2 : l * l ≤ b2 := le_of_mul_le_mul_right b21 hy
  have hηa : η ≤ a2 := le_of_mul_le_mul_right b11 hy
  have hb2p : 0 < b2 := lt_of_lt_of_le (mul_pos hl hl) hb2
  have hab : a2 = b2 := by
    have : η * a2 ≤ η * b2 := by linarith
    have : η * b2 ≤ η * a2 := by linarith
    exact mul_left_cancel₀ hη.ne' (by linarith)
  have hcb : c2 = b2 := by
    have : l * c2 ≤ l * b2 := by linarith
    have : l * b2 ≤ l * c2 := by linarith
    exact mul_left_cancel₀ hl.ne' (by linarith)
  subst hab hcb
  have hηl : η = l := by
    have : η * c2 ≤ l * c2 := by linarith
    have : l * c2 ≤ η * c2 := by linarith
    exact mul_right_cancel₀ hb2p.ne' (by linarith)
  subst hηl
  -- from here `μ = c2` and `l = η`
  have hμl : η ≤ c2 := hηa
  rcases hr0.lt_or_eq with hr0p | hr0z
  · have hα1 : 1 ≤ α := by
      have : r0 * 1 ≤ r0 * α := by linarith
      exact le_of_mul_le_mul_left this hr0p
    have hαp : 0 < α := by linarith
    -- the odd output row gives `t ≥ c0`
    have htc : c0 ≤ t := by
      have h1 : r1 * η ≤ r1 * c2 := mul_le_mul_of_nonneg_left hμl hr1
      have : r0 * c0 ≤ r0 * t := by linarith
      exact le_of_mul_le_mul_left this hr0p
    rcases hτ.lt_or_eq with hτp | hτz
    · rcases ha1.lt_or_eq with ha1p | ha1z
      · -- `τ = α` and `a1 = b1 = c1`
        have k1 : τ * b1 ≤ τ * a1 := by linarith
        have k2 : α * b1 ≤ α * c1 := by linarith
        have k3 : α * c1 ≤ τ * b1 := by linarith
        have hba : b1 = a1 := by
          have : τ * a1 ≤ τ * b1 := by linarith
          exact mul_left_cancel₀ hτp.ne' (by linarith)
        have hb1p : 0 < b1 := by rw [hba]; exact ha1p
        have e : τ * b1 = α * b1 := by linarith
        exact ⟨hr0p, hα1, mul_right_cancel₀ hb1p.ne' e, rfl⟩
      · -- `A₀₀ = 0`: the `t2` carry contradicts `τ c0 > 0`
        subst ha1z
        have hb1z : b1 = 0 := by
          have : τ * b1 ≤ 0 := by linarith
          have := mul_nonneg hτp.le hb1
          exact (mul_eq_zero.mp (by linarith : τ * b1 = 0)).resolve_left hτp.ne'
        subst hb1z
        have hc1z : c1 = 0 := by
          have : α * c1 ≤ 0 := by linarith
          have := mul_nonneg hαp.le hc1
          exact (mul_eq_zero.mp (by linarith : α * c1 = 0)).resolve_left hαp.ne'
        subst hc1z
        have hc0p : 0 < c0 := by
          have : 0 < τ * α * x := by positivity
          have h0 : 0 ≤ (τ * f + t * η) * y := by positivity
          have : 0 < c0 * y := by linarith
          exact pos_of_mul_pos_left this hy.le
        have : c0 * η ≤ t * c2 := mul_le_mul htc hμl hl.le ht
        have : 0 < τ * c0 := mul_pos hτp hc0p
        linarith
    · -- `τ = 0`
      subst hτz
      have hc1z : c1 = 0 := by
        have : α * c1 ≤ 0 := by linarith
        have := mul_nonneg hαp.le hc1
        exact (mul_eq_zero.mp (by linarith : α * c1 = 0)).resolve_left hαp.ne'
      subst hc1z
      have hb1z : b1 = 0 := by
        have : α * b1 ≤ 0 := by linarith
        have := mul_nonneg hαp.le hb1
        exact (mul_eq_zero.mp (by linarith : α * b1 = 0)).resolve_left hαp.ne'
      subst hb1z
      have htp : 0 < t := by linarith
      -- `tμ ≤ c0 η ≤ t η` gives `μ = η` and `c0 = t`
      have k1 : t * c2 ≤ c0 * η := by linarith
      have k2 : c0 * η ≤ t * η := mul_le_mul_of_nonneg_right htc hl.le
      have hμe : c2 = η := by
        have : t * c2 ≤ t * η := by linarith
        exact le_antisymm (le_of_mul_le_mul_left this htp) hμl
      have hc0t : c0 = t := by
        rw [hμe] at k1
        exact le_antisymm htc (le_of_mul_le_mul_right k1 hl)
      have hl1 : η ≤ 1 := by
        rw [hμe] at hb2
        nlinarith only [hb2, hl]
      -- the `f2` and `t1` carries
      have k3 : α * b0 + f * η ≤ t * η := by
        have := c301; rw [hμe, hc0t] at this; linarith
      have k4 : α * t + f * η ≤ b0 * η := by
        have := c501; rw [hμe, hc0t] at this; linarith
      have key : (α * α - η * η) * t + η * (α + η) * f ≤ 0 := by
        nlinarith only [mul_le_mul_of_nonneg_left k3 hl.le, mul_le_mul_of_nonneg_left k4 hαp.le]
      have h1 : 0 ≤ (α * α - η * η) * t := by
        apply mul_nonneg _ htp.le
        nlinarith only [hα1, hl1, hl]
      have h2 : 0 ≤ η * (α + η) * f := by positivity
      have hαα : α * α - η * η = 0 := by
        have : (α * α - η * η) * t = 0 := by linarith
        exact (mul_eq_zero.mp this).resolve_right htp.ne'
      have hαe : α = 1 := by nlinarith only [hαα, hα1, hl1, hl]
      have hle : η = 1 := by nlinarith only [hαα, hα1, hl1, hl]
      have hfz : f = 0 := by
        have : η * (α + η) * f = 0 := by linarith
        rcases mul_eq_zero.mp this with h | h
        · exfalso
          have : 0 < η * (α + η) := by positivity
          linarith
        · exact h
      exact (heo (by linear_combination r0 * hαe) (by linear_combination r0 * hfz + r1 * hle)
        (by ring) (by linear_combination (-r0) * hc0t + (-r1) * hμe)).elim
  · -- `r0 = 0`: the output row sees only the second coordinate
    subst hr0z
    have hr1p : 0 < r1 := hr.resolve_left (lt_irrefl 0)
    have hl1 : 1 ≤ η := by
      have : r1 * 1 ≤ r1 * η := by linarith
      exact le_of_mul_le_mul_left this hr1p
    have hc2 : c2 ≤ η := by
      have : r1 * c2 ≤ r1 * η := by linarith
      exact le_of_mul_le_mul_left this hr1p
    have hle : η = 1 := by nlinarith only [hb2, hc2, hl1]
    have hae : c2 = 1 := by nlinarith only [hb2, hc2, hl1, hle]
    exact (heo (by ring) (by linear_combination r1 * hle) (by ring)
      (by linear_combination r1 * hle - r1 * hae)).elim

theorem log_nine_pow (j : ℕ) : 3 * (j + 1) ≤ Nat.log 2 (9 ^ (j + 1) - 1) := by
  refine Nat.le_log_of_pow_le (by norm_num) ?_
  have : 8 ^ (j + 1) < 9 ^ (j + 1) := Nat.pow_lt_pow_left (by norm_num) (by omega)
  rw [pow_mul]
  norm_num
  omega

theorem log_four_pow (j : ℕ) : Nat.log 2 (4 ^ j - 1) ≤ 2 * j := by
  calc Nat.log 2 (4 ^ j - 1) ≤ Nat.log 2 (4 ^ j) := Nat.log_mono_right (Nat.sub_le _ _)
    _ = 2 * j := by
        rw [show (4 : ℕ) ^ j = 2 ^ (2 * j) by rw [pow_mul]; norm_num,
          Nat.log_pow (by norm_num)]

theorem mulVec_upper {M : Matrix (Fin 2) (Fin 2) ℝ} (h : M 1 0 = 0) (w : Fin 2 → ℝ) :
    (M *ᵥ w) 0 = M 0 0 * w 0 + M 0 1 * w 1 ∧ (M *ᵥ w) 1 = M 1 1 * w 1 := by
  simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two, h]

theorem upper_false {F T A B C : Matrix (Fin 2) (Fin 2) ℝ} (hF : IsNonneg F)
    (hT : IsNonneg T) (hA : IsNonneg A) (hB : IsNonneg B) (hC : IsNonneg C)
    (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) {a r : Fin 2 → ℝ}
    (hc : IsCertificate F T A B C a r) (hF10 : F 1 0 = 0) (hT10 : T 1 0 = 0)
    (hA10 : A 1 0 = 0) (hB10 : B 1 0 = 0) (hC10 : C 1 0 = 0) : False := by
  have hD := dyn_of_cert hF hT hFR hTR hc
  have hc' := hc
  obtain ⟨ha, hr, hrne, h1, h2, h3, h4, h5, h6, hl1, hl2, hl3, he, ho, heo⟩ := hc
  have heo' : r 0 * F 0 0 - r 0 = 0 → r 0 * F 0 1 + r 1 * F 1 1 - r 1 = 0 →
      r 0 * T 0 0 - r 0 * C 0 0 = 0 →
      r 0 * T 0 1 + r 1 * T 1 1 - (r 0 * C 0 1 + r 1 * C 1 1) = 0 → False := by
    intro e0 e1 o0 o1
    apply heo
    ext i
    fin_cases i <;>
      simp [Matrix.vecMul, dotProduct, Fin.sum_univ_two, hF10, hT10, hC10] <;> linarith
  have hrpos : 0 < r 0 ∨ 0 < r 1 := by
    by_contra hcon
    push Not at hcon
    apply hrne
    ext i
    fin_cases i
    · simp; linarith [hr 0]
    · simp; linarith [hr 1]
  have c1 := h1 0 1
  have c200 := h2 0 0
  have c211 := h2 1 1
  have c300 := h3 0 0
  have c301 := h3 0 1
  have c311 := h3 1 1
  have c400 := h4 0 0
  have c411 := h4 1 1
  have c500 := h5 0 0
  have c501 := h5 0 1
  have c511 := h5 1 1
  have c6 := h6 0 1
  have b10 := hl1 0
  have b11 := hl1 1
  have b21 := hl2 1
  have b30 := hl3 0
  have e0 := he 0
  have e1 := he 1
  have o0 := ho 0
  have o1 := ho 1
  have fr1 := hFR 1
  have tr0 := hTR 0
  have tr1 := hTR 1
  simp only [Matrix.mul_apply, Fin.sum_univ_two, hF10, hT10, hA10, hB10, hC10, mul_zero,
    zero_mul, add_zero, zero_add] at c1 c200 c211 c300 c301 c311 c400 c411 c500 c501 c511 c6
  simp only [Matrix.mul_apply, Fin.sum_univ_two, Matrix.mulVec, dotProduct, Matrix.vecMul,
    pow_two, Pi.sub_apply, hF10, hT10, hA10, hB10, hC10, mul_zero, zero_mul, add_zero,
    zero_add] at b10 b11 b21 b30 e0 e1 o0 o1 fr1 tr0 tr1
  obtain ⟨hr0, hα1, hτα, hηl⟩ := tri_alg (hF 0 1) (hT 0 0) (hT 0 1) (hA 0 0) (hB 0 0)
    (hC 0 0) (ha 0) (ha 1) (hr 0) (hr 1) hrpos fr1 tr1 tr0 c1 c200
    c211 c300 c301 c311 c400 c411 c500 c501 c511 c6 b10 b11 b21 b30 e0 e1 o0 o1 heo'
  clear c1 c200 c211 c300 c301 c311 c400 c411 c500 c501 c511 c6 b10 b11 b21 b30 o0 o1 heo'
    h1 h2 h3 h4 h5 h6 hl1 hl2 hl3 ho heo
  have hpos := st_pos hF hT hFR hTR ha
  have hpot : ∀ n, pot F T a r n = r 0 * st F T a n 0 + r 1 * st F T a n 1 := fun n => by
    simp [pot, dotProduct, Fin.sum_univ_two]
  have hf := hF 0 1
  have ht := hT 0 1
  -- the second coordinate: `Y_n = (·, l^L y)`
  have hY1 : ∀ n, 1 ≤ n → st F T a n 1 = F 1 1 ^ Nat.log 2 n * a 1 := by
    refine bin_induction (by simp [st_one]) fun m hm ih => ⟨?_, ?_⟩
    · rw [st_even F T a hm, (mulVec_upper hF10 _).2, ih, log_two_mul hm, pow_succ]; ring
    · rw [st_odd F T a hm, (mulVec_upper hT10 _).2, ih, log_two_mul_add_one hm, pow_succ,
        hηl]; ring
  rcases le_or_gt 1 (F 1 1) with hl1 | hl1
  · -- `l ≥ 1`: both binary matrices dominate the identity, so `h` is prefix-monotone
    refine prefix_false hD fun n hn => ?_
    rw [hpot, hpot, st_odd F T a hn, (mulVec_upper hT10 _).1, (mulVec_upper hT10 _).2, hτα,
      hηl]
    have y0 := (hpos n hn 0).le
    have y1 := (hpos n hn 1).le
    have k1 := mul_nonneg (mul_nonneg hr0.le (sub_nonneg.mpr hα1)) y0
    have k2 := mul_nonneg (mul_nonneg hr0.le ht) y1
    have k3 := mul_nonneg (mul_nonneg (hr 1) (sub_nonneg.mpr hl1)) y1
    nlinarith only [k1, k2, k3]
  · rcases hα1.lt_or_eq with hα1' | hα1'
    · -- `α > 1`: the leading coordinate grows like `α^L` on both sides of the trajectory
      have hl0 : 0 < F 1 1 := fr1
      have hαl : 0 < F 0 0 - F 1 1 := by linarith
      set E := (F 0 1 + T 0 1) * a 1 / (F 0 0 - F 1 1) with hE
      have hE0 : 0 ≤ E := div_nonneg (mul_nonneg (add_nonneg hf ht) (ha 1).le) hαl.le
      have hEe : E * (F 0 0 - F 1 1) = (F 0 1 + T 0 1) * a 1 := by
        rw [hE]; field_simp
      have hY0 : ∀ n, 1 ≤ n → F 0 0 ^ Nat.log 2 n * a 0 ≤ st F T a n 0 ∧
          st F T a n 0 + E * F 1 1 ^ Nat.log 2 n ≤ F 0 0 ^ Nat.log 2 n * (a 0 + E) := by
        refine bin_induction (by simp [st_one]) fun m hm ih => ⟨?_, ?_⟩
        · rw [st_even F T a hm, (mulVec_upper hF10 _).1, hY1 m hm, log_two_mul hm, pow_succ,
            pow_succ]
          obtain ⟨ih1, ih2⟩ := ih
          have hlL : 0 ≤ F 1 1 ^ Nat.log 2 m := by positivity
          have k1 := mul_le_mul_of_nonneg_left ih1 (hF 0 0)
          have k2 := mul_le_mul_of_nonneg_left ih2 (hF 0 0)
          have k3 := mul_nonneg hf (mul_nonneg hlL (ha 1).le)
          have k4 := mul_nonneg hlL (mul_nonneg ht (ha 1).le)
          have k5 := congrArg (fun z => F 1 1 ^ Nat.log 2 m * z) hEe
          constructor
          · nlinarith only [k1, k3]
          · nlinarith only [k2, k4, k5]
        · rw [st_odd F T a hm, (mulVec_upper hT10 _).1, hY1 m hm, log_two_mul_add_one hm,
            pow_succ, pow_succ, hτα]
          obtain ⟨ih1, ih2⟩ := ih
          have hlL : 0 ≤ F 1 1 ^ Nat.log 2 m := by positivity
          have k1 := mul_le_mul_of_nonneg_left ih1 (hF 0 0)
          have k2 := mul_le_mul_of_nonneg_left ih2 (hF 0 0)
          have k3 := mul_nonneg ht (mul_nonneg hlL (ha 1).le)
          have k4 := mul_nonneg hlL (mul_nonneg hf (ha 1).le)
          have k5 := congrArg (fun z => F 1 1 ^ Nat.log 2 m * z) hEe
          constructor
          · nlinarith only [k1, k3]
          · nlinarith only [k2, k4, k5]
      set K := r 0 * (a 0 + E) + r 1 * a 1 with hK
      have lo : ∀ n, 1 ≤ n → r 0 * a 0 * F 0 0 ^ Nat.log 2 n ≤ pot F T a r n := by
        intro n hn
        rw [hpot]
        have := mul_le_mul_of_nonneg_left (hY0 n hn).1 hr0.le
        have := mul_nonneg (hr 1) (hpos n hn 1).le
        nlinarith only [this, mul_le_mul_of_nonneg_left (hY0 n hn).1 hr0.le]
      have hi : ∀ n, 1 ≤ n → pot F T a r n ≤ K * F 0 0 ^ Nat.log 2 n := by
        intro n hn
        rw [hpot, hY1 n hn, hK]
        have hlL : F 1 1 ^ Nat.log 2 n ≤ 1 := pow_le_one₀ hl0.le hl1.le
        have hαL : 1 ≤ F 0 0 ^ Nat.log 2 n := one_le_pow₀ hα1
        have k1 := mul_le_mul_of_nonneg_left (hY0 n hn).2 hr0.le
        have k2 := mul_nonneg hr0.le (mul_nonneg hE0 (pow_nonneg hl0.le (Nat.log 2 n)))
        have k3 := mul_le_mul_of_nonneg_left (hlL.trans hαL) (mul_nonneg (hr 1) (ha 1).le)
        nlinarith only [k1, k2, k3]
      have hθ : 0 < r 0 * a 0 * F 0 0 ^ 3 := by have := ha 0; positivity
      have hαp : 0 < F 0 0 := by linarith
      have : F 0 0 ^ 3 ≤ F 0 0 ^ 2 := by
        refine le_of_pow_bound (by positivity) hθ (Θ := K * F 0 0 ^ 2) fun j => ?_
        have h9 : 1 ≤ 9 ^ (j + 1) - 1 := by
          have : 9 ≤ 9 ^ (j + 1) := Nat.le_self_pow (by omega) 9
          omega
        have h4 : 1 ≤ 4 ^ (j + 1) - 1 := by
          have : 4 ≤ 4 ^ (j + 1) := Nat.le_self_pow (by omega) 4
          omega
        have hc := nine_pow_le_four_pow hD (j + 1) 1 le_rfl
        simp only [mul_one] at hc
        have l1 := lo _ h9
        have l2 := hi _ h4
        have p1 : F 0 0 ^ (3 * (j + 1)) ≤ F 0 0 ^ Nat.log 2 (9 ^ (j + 1) - 1) :=
          pow_le_pow_right₀ hα1 (log_nine_pow j)
        have p2 : F 0 0 ^ Nat.log 2 (4 ^ (j + 1) - 1) ≤ F 0 0 ^ (2 * (j + 1)) :=
          pow_le_pow_right₀ hα1 (log_four_pow (j + 1))
        have hK0 : 0 ≤ K := by
          have h0 : 0 ≤ r 0 * a 0 * F 0 0 ^ Nat.log 2 (9 ^ (j + 1) - 1) := by
            have := ha 0; positivity
          have hpp := h0.trans ((l1.trans hc).trans l2)
          exact le_of_mul_le_mul_right (by rw [zero_mul]; exact hpp) (by positivity)
        calc r 0 * a 0 * F 0 0 ^ 3 * (F 0 0 ^ 3) ^ j = r 0 * a 0 * F 0 0 ^ (3 * (j + 1)) := by
              ring
          _ ≤ r 0 * a 0 * F 0 0 ^ Nat.log 2 (9 ^ (j + 1) - 1) :=
              mul_le_mul_of_nonneg_left p1 (by have := ha 0; positivity)
          _ ≤ K * F 0 0 ^ Nat.log 2 (4 ^ (j + 1) - 1) := (l1.trans hc).trans l2
          _ ≤ K * F 0 0 ^ (2 * (j + 1)) := mul_le_mul_of_nonneg_left p2 hK0
          _ = K * F 0 0 ^ 2 * (F 0 0 ^ 2) ^ j := by ring
      have h2 : 0 < F 0 0 ^ 2 := by positivity
      nlinarith [mul_lt_mul_of_pos_left hα1' h2]
    · -- `α = 1`: the two binary off-diagonal entries agree, so `F = T`
      have hl0 : 0 < F 1 1 := fr1
      have hra : 0 < r 0 * a 1 := mul_pos hr0 (ha 1)
      -- `h(9) ≥ h(14)` gives `f ≥ t`
      have htf : T 0 1 ≤ F 0 1 := by
        have hO := hD.odd 4 (by norm_num)
        norm_num at hO
        have e9 : st F T a 9 = T *ᵥ (F *ᵥ (F *ᵥ a)) := by
          rw [show 9 = 2 * 4 + 1 from rfl, st_odd F T a (by norm_num), st_four]
        have e14 : st F T a 14 = F *ᵥ (T *ᵥ (T *ᵥ a)) := by
          rw [show 14 = 2 * 7 from rfl, st_even F T a (by norm_num),
            show 7 = 2 * 3 + 1 from rfl, st_odd F T a (by norm_num), st_three]
        rw [hpot, hpot, e9, e14] at hO
        simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_two, hF10, hT10, hτα, hηl,
          ← hα1', zero_mul, zero_add, one_mul] at hO
        have key : 0 ≤ r 0 * a 1 * ((F 0 1 - T 0 1) * (1 + F 1 1 - F 1 1 ^ 2)) := by
          nlinarith only [hO]
        have hq : 0 < 1 + F 1 1 - F 1 1 ^ 2 := by nlinarith only [hl0, hl1]
        have key2 : 0 ≤ (F 0 1 - T 0 1) * (1 + F 1 1 - F 1 1 ^ 2) :=
          (mul_nonneg_iff_of_pos_left hra).mp key
        by_contra hcon
        push Not at hcon
        have : (F 0 1 - T 0 1) * (1 + F 1 1 - F 1 1 ^ 2) < 0 :=
          mul_neg_of_neg_of_pos (by linarith) hq
        linarith
      -- the chains `4·2^L - 1 → 9·2^L - 1` give `f ≤ t` in the limit
      have hft : F 0 1 ≤ T 0 1 := by
        by_contra hlt
        push Not at hlt
        have hit : ∀ (L : ℕ) (w : Fin 2 → ℝ),
            ((fun v => T *ᵥ v)^[L] w) 1 = F 1 1 ^ L * w 1 ∧
            ((fun v => T *ᵥ v)^[L] w) 0 * (1 - F 1 1) =
              w 0 * (1 - F 1 1) + T 0 1 * w 1 * (1 - F 1 1 ^ L) := by
          intro L w
          induction L with
          | zero => simp
          | succ L ih =>
            rw [Function.iterate_succ_apply', (mulVec_upper hT10 _).1, (mulVec_upper hT10 _).2,
              ih.1, hτα, hηl, ← hα1', pow_succ]
            constructor
            · ring
            · linear_combination ih.2
        set l := F 1 1 with hldef
        set G := r 0 * a 1 * ((1 - l) * (1 + l + l ^ 2) * (F 0 1 - T 0 1)) with hG
        set K := a 1 * l * (1 - l ^ 2) * (r 1 * (1 - l) - r 0 * T 0 1) with hKdef
        have hG0 : 0 < G := by
          have : 0 < (1 - l) * (1 + l + l ^ 2) * (F 0 1 - T 0 1) := by
            have : 0 < 1 + l + l ^ 2 := by positivity
            have : 0 < 1 - l := by linarith
            have : 0 < F 0 1 - T 0 1 := by linarith
            positivity
          positivity
        have bound : ∀ L : ℕ, G ≤ l ^ L * K := by
          intro L
          have hc := nine_le_four hD (m := 2 ^ L) Nat.one_le_two_pow
          rw [show 9 * 2 ^ L - 1 = 2 ^ L * (8 + 1) - 1 by ring_nf,
            show 4 * 2 ^ L - 1 = 2 ^ L * (3 + 1) - 1 by ring_nf, hpot, hpot,
            st_ones F T a (by norm_num), st_ones F T a (by norm_num)] at hc
          obtain ⟨w81, w80⟩ := hit L (st F T a 8)
          obtain ⟨w31, w30⟩ := hit L (st F T a 3)
          rw [w81, w31] at hc
          have e8 : st F T a 8 = F *ᵥ (F *ᵥ (F *ᵥ a)) := by
            rw [show 8 = 2 * 4 from rfl, st_even F T a (by norm_num), st_four]
          rw [e8] at w80 hc
          rw [st_three] at w30 hc
          simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_two, hF10, hT10, hτα, hηl,
            ← hα1', zero_mul, zero_add, one_mul] at w80 w30 hc
          have hc' := mul_le_mul_of_nonneg_left hc (show 0 ≤ 1 - l by linarith)
          have k1 := congrArg (fun z => r 0 * z) w80
          have k2 := congrArg (fun z => r 0 * z) w30
          rw [hG, hKdef]
          nlinarith only [hc', k1, k2]
        have hK1 : 0 < |K| + 1 := by positivity
        obtain ⟨L, hL⟩ := exists_pow_lt_of_lt_one (div_pos hG0 hK1) hl1
        rw [lt_div_iff₀ hK1] at hL
        have h1 := bound L
        have h2 : l ^ L * K ≤ l ^ L * (|K| + 1) :=
          mul_le_mul_of_nonneg_left (by linarith [le_abs_self K]) (by positivity)
        linarith
      have hFT : T = F := by
        ext i j
        fin_cases i <;> fin_cases j
        · exact hτα
        · exact le_antisymm htf hft
        · simp [hF10, hT10]
        · exact hηl
      subst hFT
      exact false_of_F_eq_T hF hFR hc'

/-! Exact carries in two dimensions -/

theorem IsNonneg.add {M N : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M) (hN : IsNonneg N) :
    IsNonneg (M + N) := fun i j => by
  rw [Matrix.add_apply]
  exact add_nonneg (hM i j) (hN i j)

theorem IsNonneg.mul {M N : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M) (hN : IsNonneg N) :
    IsNonneg (M * N) := fun i j => by
  rw [Matrix.mul_apply]
  exact Finset.sum_nonneg fun k _ => mul_nonneg (hM i k) (hN k j)

theorem outer_mulVec (u p w : Fin d → ℝ) : vecMulVec u p *ᵥ w = (p ⬝ᵥ w) • u := by
  ext i
  simp only [Matrix.mulVec, dotProduct, vecMulVec_apply, Pi.smul_apply, smul_eq_mul,
    Finset.sum_mul]
  exact Finset.sum_congr rfl fun j _ => by ring

theorem eq_div_smul {x y : Fin d → ℝ} {l κ : ℝ} (hl : l ≠ 0) (h : l • x = κ • y) :
    x = (κ / l) • y := by
  rw [← one_smul ℝ x, ← inv_mul_cancel₀ hl, ← smul_smul, h, smul_smul, div_eq_inv_mul]

theorem eig_pos {M : Matrix (Fin 2) (Fin 2) ℝ} (hM : IsNonneg M) (hMR : HasPosRowSums M)
    {v : Fin 2 → ℝ} (hv : ∀ i, 0 < v i) {c : ℝ} (h : M *ᵥ v = c • v) : 0 < c := by
  have := posRow_mulVec_pos hM hMR hv 0
  rw [h, Pi.smul_apply, smul_eq_mul] at this
  exact pos_of_mul_pos_left this (hv 0).le

theorem ne_zero_of_pos {v : Fin 2 → ℝ} (hv : ∀ i, 0 < v i) : v ≠ 0 :=
  fun h => (hv 0).ne' (by rw [h]; rfl)

/-- A vector in the kernel of a nonzero `2 × 2` matrix that kills a
positive vector is a multiple of it. -/
theorem smul_of_ker {N : Matrix (Fin 2) (Fin 2) ℝ} (hN : N ≠ 0) {v x : Fin 2 → ℝ}
    (hv : ∀ i, 0 < v i) (hNv : N *ᵥ v = 0) (hNx : N *ᵥ x = 0) : x = (x 0 / v 0) • v := by
  refine eq_smul_of_det hv (by_contra fun h => hN ?_)
  have := scalar_of_indep (ν := 0) (by rw [hNx, zero_smul]) (by rw [hNv, zero_smul]) h
  simpa using this

/-- Some positive vector is a common right eigenvector of the five
matrices. -/
def CommonEig (F T A B C : Matrix (Fin 2) (Fin 2) ℝ) : Prop :=
  ∃ v : Fin 2 → ℝ, (∀ i, 0 < v i) ∧ (∃ l : ℝ, F *ᵥ v = l • v) ∧
    (∃ l : ℝ, T *ᵥ v = l • v) ∧ (∃ l : ℝ, A *ᵥ v = l • v) ∧ (∃ l : ℝ, B *ᵥ v = l • v) ∧
    (∃ l : ℝ, C *ᵥ v = l • v)

theorem CommonEig.swap {F T A B C : Matrix (Fin 2) (Fin 2) ℝ} (h : CommonEig T F C B A) :
    CommonEig F T A B C := by
  obtain ⟨v, hv, h1, h2, h3, h4, h5⟩ := h
  exact ⟨v, hv, h2, h1, h5, h4, h3⟩

/-- `F` and `A` singular: the exact carries leave a common positive
right eigenvector or contradict themselves. -/
theorem case_sing_sing {F T A B C : Matrix (Fin 2) (Fin 2) ℝ} (hF : IsNonneg F)
    (hT : IsNonneg T) (hA : IsNonneg A) (hFR : HasPosRowSums F)
    (hTR : HasPosRowSums T) (hAR : HasPosRowSums A) (hE : Exact F T A B C)
    (hdF : F.det = 0) (hdA : A.det = 0) : CommonEig F T A B C := by
  obtain ⟨u, p, hu, hp, hpne, hFup⟩ := rank_one hF hFR hdF
  have hune := ne_zero_of_pos hu
  set l := p ⬝ᵥ u with hl
  have hl0 : 0 < l := dotProduct_pos hp hpne hu
  have hFu : F *ᵥ u = l • u := by rw [hFup, outer_mulVec]
  obtain ⟨κ, hAu, hpA⟩ := comm_outer (M := A) (N := A) (by rw [← hFup]; exact hE.aF) hune hpne
  have hκ : 0 < κ := eig_pos hA hAR hu hAu
  set w := T *ᵥ u with hwdef
  have hw : ∀ i, 0 < w i := posRow_mulVec_pos hT hTR hu
  set δ := p ⬝ᵥ w with hδ
  -- the image of the singular `A` is the line of `u`
  obtain ⟨u', p', -, hp', hp'ne, hAup⟩ := rank_one hA hAR hdA
  have hp'u : 0 < p' ⬝ᵥ u := dotProduct_pos hp' hp'ne hu
  have hu' : u' = (κ / (p' ⬝ᵥ u)) • u := by
    have h1 : A *ᵥ u = (p' ⬝ᵥ u) • u' := by rw [hAup, outer_mulVec]
    rw [hAu] at h1
    exact eq_div_smul hp'u.ne' h1.symm
  have hAw : A *ᵥ w = (κ * δ / l) • u := by
    have hc : A *ᵥ w = ((p' ⬝ᵥ w) * (κ / (p' ⬝ᵥ u))) • u := by
      rw [hAup, outer_mulVec, hu', smul_smul]
    set c := (p' ⬝ᵥ w) * (κ / (p' ⬝ᵥ u))
    have e := Matrix.dotProduct_mulVec p A w
    rw [hc, hpA, dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul] at e
    rw [hc]
    congr 1
    field_simp
    linarith
  -- the carries evaluated on `u`
  have hBu : B *ᵥ u = (κ / l) • w := by
    have := congrArg (· *ᵥ u) hE.bF
    simp only [← Matrix.mulVec_mulVec, hFu, hAu, Matrix.mulVec_smul] at this
    exact eq_div_smul hl0.ne' this
  have hTw : T *ᵥ w = δ • u := by
    have := congrArg (· *ᵥ u) hE.aT
    simp only [← Matrix.mulVec_mulVec, ← hwdef, hBu, Matrix.mulVec_smul, hAw] at this
    have h := eq_div_smul (div_pos hκ hl0).ne' this.symm
    rw [h]
    congr 1
    field_simp
  obtain ⟨γ, hCu, hpB⟩ := comm_outer (M := C) (N := B) (by rw [← hFup]; exact hE.cF) hune hpne
  have hCw : C *ᵥ w = γ • w := by
    have := congrArg (· *ᵥ u) hE.cT
    simp only [← Matrix.mulVec_mulVec, ← hwdef, hCu, Matrix.mulVec_smul] at this
    exact this
  by_cases hdep : w 0 * u 1 - w 1 * u 0 = 0
  · -- `T u ∥ u`: `u` is a common eigenvector
    have hws := eq_smul_of_det hu hdep
    refine ⟨u, hu, ⟨l, hFu⟩, ⟨w 0 / u 0, hws⟩, ⟨κ, hAu⟩, ⟨κ / l * (w 0 / u 0), ?_⟩, ⟨γ, hCu⟩⟩
    rw [hBu, ← smul_smul, ← hws]
  · -- `u, T u` independent: `C, T^2` scalar and `B ∥ T` contradict `AT = TB`
    exfalso
    have hFw : F *ᵥ w = δ • u := by rw [hFup, outer_mulVec]
    have hBw : B *ᵥ w = (γ * l) • u := by
      have := congrArg (· *ᵥ u) hE.bT
      simp only [← Matrix.mulVec_mulVec, ← hwdef, hCu, Matrix.mulVec_smul, hFu, smul_smul]
        at this
      exact this
    have hγ : γ * l = κ * δ / l := by
      have e := Matrix.dotProduct_mulVec p B u
      rw [hBu, hpB, dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, ← hl,
        ← hδ] at e
      rw [← e]
      ring
    have hBT : B = (κ / l) • T := by
      have h0 := scalar_of_indep (M := B - (κ / l) • T) (ν := 0) (x := w) (y := u)
        (by rw [Matrix.sub_mulVec, Matrix.smul_mulVec, hBw, hTw, hγ, smul_smul, zero_smul,
              sub_eq_zero]
            congr 1
            field_simp)
        (by rw [Matrix.sub_mulVec, Matrix.smul_mulVec, hBu, ← hwdef, zero_smul, sub_self])
        hdep
      rw [zero_smul] at h0
      exact sub_eq_zero.mp h0
    have hTT : T * T = δ • (1 : Matrix (Fin 2) (Fin 2) ℝ) :=
      scalar_of_indep (x := w) (y := u)
        (by rw [← Matrix.mulVec_mulVec, hTw, Matrix.mulVec_smul, ← hwdef])
        (by rw [← Matrix.mulVec_mulVec, ← hwdef, hTw]) hdep
    have hAT := hE.aT
    rw [hBT, Matrix.mul_smul, hTT, smul_smul] at hAT
    have := congrArg Matrix.det hAT
    rw [Matrix.det_mul, hdA, zero_mul, Matrix.det_smul, Matrix.det_one] at this
    simp only [Fintype.card_fin, mul_one] at this
    have : 0 < κ / l * δ := mul_pos (div_pos hκ hl0) (dotProduct_pos hp hpne hw)
    have : (κ / l * δ) ^ 2 = 0 := by linarith
    nlinarith

theorem smul_left_cancel_of_pos {p : Fin 2 → ℝ} (hp : ∀ j, 0 ≤ p j) (hpne : p ≠ 0) {x y : ℝ}
    (h : x • p = y • p) : x = y := by
  obtain ⟨j, hj⟩ := exists_pos_of_nonneg_ne_zero hp hpne
  have := congrFun h j
  simp only [Pi.smul_apply, smul_eq_mul] at this
  exact mul_right_cancel₀ hj.ne' this

/-- `F` singular and `A` invertible: a common positive right eigenvector,
or the comparisons on `u` and `v` and the third leading-unit comparison
contradict each other. -/
theorem case_sing_inv {F T A B C : Matrix (Fin 2) (Fin 2) ℝ} (hF : IsNonneg F)
    (hT : IsNonneg T) (hA : IsNonneg A) (hC : IsNonneg C) (hFR : HasPosRowSums F)
    (hTR : HasPosRowSums T) (hAR : HasPosRowSums A) {a r : Fin 2 → ℝ}
    (hc : IsCertificate F T A B C a r) (hE : Exact F T A B C) (hdF : F.det = 0)
    (hdA : A.det ≠ 0) : CommonEig F T A B C := by
  obtain ⟨ha, hr, hrne, -, -, -, -, -, -, -, -, hl3, he, ho, heo⟩ := hc
  obtain ⟨u, p, hu, hp, hpne, hFup⟩ := rank_one hF hFR hdF
  have hune := ne_zero_of_pos hu
  set l := p ⬝ᵥ u with hl
  have hl0 : 0 < l := dotProduct_pos hp hpne hu
  have hFu : F *ᵥ u = l • u := by rw [hFup, outer_mulVec]
  have hdT : T.det = 0 := by
    have := congrArg Matrix.det hE.bF
    rw [Matrix.det_mul, Matrix.det_mul, hdF, mul_zero] at this
    exact (mul_eq_zero.mp this.symm).resolve_right hdA
  obtain ⟨v, q, hv, hq, hqne, hTvq⟩ := rank_one hT hTR hdT
  obtain ⟨α, hAu, hpA⟩ := comm_outer (M := A) (N := A) (by rw [← hFup]; exact hE.aF) hune hpne
  obtain ⟨α', hAv, hqB⟩ := comm_outer (M := A) (N := B) (by rw [← hTvq]; exact hE.aT)
    (ne_zero_of_pos hv) hqne
  obtain ⟨γ, hCu, hpB⟩ := comm_outer (M := C) (N := B) (by rw [← hFup]; exact hE.cF) hune hpne
  have hBF := hE.bF
  rw [hFup, hTvq, Matrix.mul_vecMulVec, Matrix.vecMulVec_mul] at hBF
  by_cases hdep : v 0 * u 1 - v 1 * u 0 = 0
  · -- `v ∥ u`: `u` is a common eigenvector
    have hvs := eq_smul_of_det hu hdep
    obtain ⟨c, hc1, -⟩ := outer_eq hBF (ne_zero_of_pos hv) hpne
    have hTu : T *ᵥ u = (q ⬝ᵥ u) • v := by rw [hTvq, outer_mulVec]
    refine ⟨u, hu, ⟨l, hFu⟩, ⟨q ⬝ᵥ u * (v 0 / u 0), ?_⟩, ⟨α, hAu⟩, ⟨c * (v 0 / u 0), ?_⟩,
      ⟨γ, hCu⟩⟩
    · rw [hTu, ← smul_smul, ← hvs]
    · rw [hc1, ← smul_smul, ← hvs]
  · -- `u, v` independent: `A = α I` and the comparisons force `λ = α = 1`
    exfalso
    have hα : 0 < α := eig_pos hA hAR hu hAu
    have hαα : α' = α := eig_eq_of_pos (by norm_num) hA hv hu hAv hAu
    rw [hαα] at hAv hqB
    have hAs : A = α • (1 : Matrix (Fin 2) (Fin 2) ℝ) := scalar_of_indep hAv hAu hdep
    rw [hAs, Matrix.vecMul_smul, Matrix.vecMul_one] at hBF
    obtain ⟨c, hBu, hqp⟩ := outer_eq hBF (ne_zero_of_pos hv) hpne
    have hc0 : 0 < c := by
      obtain ⟨j, hj⟩ := exists_pos_of_nonneg_ne_zero hq hqne
      have e := congrFun hqp j
      simp only [Pi.smul_apply, smul_eq_mul] at e
      have : 0 < c * p j := by rw [← e]; positivity
      exact pos_of_mul_pos_left this (hp j)
    have hcα : 0 < c / α := div_pos hc0 hα
    set v' := (c / α) • v with hv'def
    have hv' : ∀ i, 0 < v' i := fun i => by
      simp only [hv'def, Pi.smul_apply, smul_eq_mul]
      exact mul_pos hcα (hv i)
    have hq' : q = (c / α) • p := eq_div_smul hα.ne' hqp
    have hTv'p : T = vecMulVec v' p := by
      rw [hTvq, hq', Matrix.vecMulVec_smul, ← Matrix.smul_vecMulVec]
    have hBu' : B *ᵥ u = α • v' := by
      rw [hBu, hv'def, smul_smul]
      congr 1
      field_simp
    have hpB' : p ᵥ* B = α • p := by
      rw [hq', Matrix.smul_vecMul, smul_smul] at hqB
      rw [eq_div_smul hcα.ne' hqB]
      congr 1
      field_simp
    have hγ : γ = α := smul_left_cancel_of_pos hp hpne (hpB.symm.trans hpB')
    obtain ⟨γ', hCv', hpC⟩ := comm_outer (M := C) (N := C) (by rw [← hTv'p]; exact hE.cT)
      (ne_zero_of_pos hv') hpne
    have hγ' : γ' = α := by rw [← hγ]; exact eig_eq_of_pos (by norm_num) hC hv' hu hCv' hCu
    have hpv' : p ⬝ᵥ v' = l := by
      have e := Matrix.dotProduct_mulVec p B u
      rw [hBu', hpB', dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul] at e
      exact mul_left_cancel₀ hα.ne' e
    have hrv' := dotProduct_pos hr hrne hv'
    have hru := dotProduct_pos hr hrne hu
    have hev : (r ᵥ* F - r) ⬝ᵥ u = (l - 1) * (r ⬝ᵥ u) := by
      rw [sub_dotProduct, ← Matrix.dotProduct_mulVec, hFu, dotProduct_smul, smul_eq_mul]; ring
    have hTv' : T *ᵥ v' = l • v' := by rw [hTv'p, outer_mulVec, hpv']
    have hov : (r ᵥ* T - r ᵥ* C) ⬝ᵥ v' = (l - α) * (r ⬝ᵥ v') := by
      rw [sub_dotProduct, ← Matrix.dotProduct_mulVec, ← Matrix.dotProduct_mulVec, hTv', hCv',
        hγ']
      simp only [dotProduct_smul, smul_eq_mul]
      ring
    -- the third leading-unit comparison, read through `p`
    have hpa : 0 < p ⬝ᵥ a := dotProduct_pos hp hpne ha
    have hlead : l * l * (p ⬝ᵥ a) ≤ α * (p ⬝ᵥ a) := by
      have h := dotProduct_mono_right hp hl3
      rw [← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec p C a, hpC, hγ', smul_dotProduct,
        smul_eq_mul] at h
      have hFa : F *ᵥ a = (p ⬝ᵥ a) • u := by rw [hFup, outer_mulVec]
      rw [hFa, Matrix.mulVec_smul, hTv'p, outer_mulVec, ← hl, smul_smul,
        dotProduct_smul, smul_eq_mul, hpv'] at h
      linarith
    have he0 := dotProduct_nonneg' he (fun i => (hu i).le)
    have ho0 := dotProduct_nonneg' ho (fun i => (hv' i).le)
    rw [hev] at he0
    rw [hov] at ho0
    have hl1 : 1 ≤ l := by nlinarith
    have hαl : α ≤ l := by nlinarith
    have hll : l * l ≤ α := le_of_mul_le_mul_right hlead hpa
    have hle : l = 1 := by nlinarith
    have hαe : α = 1 := by nlinarith
    apply heo
    have hez : r ᵥ* F - r = 0 := by
      by_contra hne
      have := dotProduct_pos he hne hu
      rw [hev, hle] at this
      linarith
    have hoz : r ᵥ* T - r ᵥ* C = 0 := by
      by_contra hne
      have := dotProduct_pos ho hne hv'
      rw [hov, hle, hαe] at this
      linarith
    rw [hez, hoz, add_zero]

theorem outer_cancel {x y p u : Fin 2 → ℝ} (hpu : p ⬝ᵥ u ≠ 0)
    (h : vecMulVec x p = vecMulVec y p) : x = y := by
  have := congrArg (· *ᵥ u) h
  simp only [outer_mulVec] at this
  exact smul_right_injective _ hpu this

theorem cancel_right {M N X : Matrix (Fin 2) (Fin 2) ℝ} (hX : X.det ≠ 0)
    (h : M * X = N * X) : M = N := by
  have := congrArg (· * X⁻¹) h
  simpa [Matrix.mul_assoc, Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hX)] using this

/-- `F, T` invertible and `A` singular: a common positive right
eigenvector. -/
theorem case_inv_sing {F T A B C : Matrix (Fin 2) (Fin 2) ℝ} (hF : IsNonneg F)
    (hT : IsNonneg T) (hFR : HasPosRowSums F) (hTR : HasPosRowSums T)
    (hA : IsNonneg A) (hAR : HasPosRowSums A) (hE : Exact F T A B C)
    (hdF : F.det ≠ 0) (hdA : A.det = 0) : CommonEig F T A B C := by
  obtain ⟨u, p, hu, hp, hpne, hAup⟩ := rank_one hA hAR hdA
  have hune := ne_zero_of_pos hu
  have hpu : 0 < p ⬝ᵥ u := dotProduct_pos hp hpne hu
  obtain ⟨l, hFu, hpF⟩ := comm_outer (M := F) (N := F) (by rw [← hAup]; exact hE.aF.symm)
    hune hpne
  have hl0 : 0 < l := eig_pos hF hFR hu hFu
  set w := T *ᵥ u with hwdef
  have hw : ∀ i, 0 < w i := posRow_mulVec_pos hT hTR hu
  have hB : B = (1 / l) • vecMulVec w p := by
    apply cancel_right hdF
    rw [hE.bF, hAup, Matrix.mul_vecMulVec, Matrix.smul_mul, Matrix.vecMulVec_mul, hpF,
      Matrix.vecMulVec_smul, smul_smul, one_div_mul_cancel hl0.ne', one_smul]
  have hC : C = (1 / l ^ 2) • vecMulVec (F *ᵥ w) p := by
    apply cancel_right hdF
    rw [hE.cF, hB, Matrix.mul_smul, Matrix.mul_vecMulVec, Matrix.smul_mul, Matrix.vecMulVec_mul,
      hpF, Matrix.vecMulVec_smul, smul_smul]
    congr 1
    field_simp
  -- `AT = TB`: `p T = τ p` and `T w = l τ u`
  have hAT := hE.aT
  rw [hAup, hB, Matrix.vecMulVec_mul, Matrix.mul_smul, Matrix.mul_vecMulVec,
    ← Matrix.smul_vecMulVec] at hAT
  obtain ⟨τ, hTw', hpT⟩ := outer_eq hAT.symm hune hpne
  have hTw : T *ᵥ w = (l * τ) • u := by
    rw [eq_div_smul (one_div_pos.mpr hl0).ne' hTw']
    congr 1
    field_simp
  -- `BT = FC`: `F² w = l τ w`
  have hFFw : F *ᵥ (F *ᵥ w) = (l * τ) • w := by
    have hBT := hE.bT
    rw [hB, hC, Matrix.smul_mul, Matrix.vecMulVec_mul, hpT, Matrix.mul_smul,
      Matrix.mul_vecMulVec, Matrix.vecMulVec_smul, smul_smul, ← Matrix.smul_vecMulVec,
      ← Matrix.smul_vecMulVec] at hBT
    have := outer_cancel hpu.ne' hBT
    rw [eq_div_smul (one_div_pos.mpr (pow_pos hl0 2)).ne' this.symm]
    congr 1
    field_simp
  -- `CT = TC`: `T (F w) = τ F w`
  have hTFw : T *ᵥ (F *ᵥ w) = τ • (F *ᵥ w) := by
    have hCT := hE.cT
    rw [hC, Matrix.smul_mul, Matrix.vecMulVec_mul, hpT, Matrix.mul_smul,
      Matrix.mul_vecMulVec, Matrix.vecMulVec_smul, smul_smul, ← Matrix.smul_vecMulVec,
      ← Matrix.smul_vecMulVec] at hCT
    have := outer_cancel hpu.ne' hCT
    rw [eq_div_smul (one_div_pos.mpr (pow_pos hl0 2)).ne' this.symm]
    congr 1
    field_simp
  -- `F²` has positive eigenvectors `u` (`l²`) and `w` (`lτ`), so `τ = l`
  have hτ : τ = l := by
    have h1 : (F * F) *ᵥ u = (l * l) • u := by
      rw [← Matrix.mulVec_mulVec, hFu, Matrix.mulVec_smul, hFu, smul_smul]
    have h2 : (F * F) *ᵥ w = (l * τ) • w := by rw [← Matrix.mulVec_mulVec, hFFw]
    have := eig_eq_of_pos (by norm_num) (IsNonneg.mul hF hF) hu hw h1 h2
    exact (mul_left_cancel₀ hl0.ne' this).symm
  rw [hτ] at hTw hFFw hTFw
  by_cases hdep : w 0 * u 1 - w 1 * u 0 = 0
  · -- `w ∥ u`: `u` is a common eigenvector
    have hws := eq_smul_of_det hu hdep
    refine ⟨u, hu, ⟨l, hFu⟩, ⟨w 0 / u 0, hws⟩, ⟨p ⬝ᵥ u, by rw [hAup, outer_mulVec]⟩,
      ⟨1 / l * (p ⬝ᵥ u) * (w 0 / u 0), ?_⟩, ⟨1 / l ^ 2 * (p ⬝ᵥ u) * (w 0 / u 0 * l), ?_⟩⟩
    · rw [hB, Matrix.smul_mulVec, outer_mulVec, smul_smul]
      conv_lhs => rw [hws]
      rw [smul_smul]
    · rw [hC, Matrix.smul_mulVec, outer_mulVec, smul_smul]
      conv_lhs => rw [hws, Matrix.mulVec_smul, hFu, smul_smul]
      rw [smul_smul]
      congr 1
      ring
  · -- `w, u` independent: positive `λ`-eigenvectors of `T` and of `F` force a contradiction
    exfalso
    have hFw := posRow_mulVec_pos hF hFR hw
    have hy1p : ∀ i, 0 < (w + l • u) i := fun i => by
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      have := hw i; have := hu i; positivity
    have hTy1 : T *ᵥ (w + l • u) = l • (w + l • u) := by
      rw [Matrix.mulVec_add, Matrix.mulVec_smul, hTw, ← hwdef, smul_add, smul_smul, add_comm]
    have hTx1 : T *ᵥ (F *ᵥ w) = l • (F *ᵥ w) := hTFw
    by_cases hT1 : (F *ᵥ w) 0 * (w + l • u) 1 - (F *ᵥ w) 1 * (w + l • u) 0 = 0
    · have hxs := eq_smul_of_det hy1p hT1
      have hs1 : 0 < (F *ᵥ w) 0 / (w + l • u) 0 := div_pos (hFw 0) (hy1p 0)
      set s1 := (F *ᵥ w) 0 / (w + l • u) 0
      have e0 := congrFun hxs 0
      have e1 := congrFun hxs 1
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at e0 e1
      have hy2p : ∀ i, 0 < (F *ᵥ w + l • w) i := fun i => by
        simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
        have := hw i; have := hFw i; positivity
      have hFy2 : F *ᵥ (F *ᵥ w + l • w) = l • (F *ᵥ w + l • w) := by
        rw [Matrix.mulVec_add, Matrix.mulVec_smul, hFFw, smul_add, smul_smul, add_comm]
      by_cases hF2 : (F *ᵥ w + l • w) 0 * u 1 - (F *ᵥ w + l • w) 1 * u 0 = 0
      · have hys := eq_smul_of_det hu hF2
        set s2 := (F *ᵥ w + l • w) 0 / u 0
        have f0 := congrFun hys 0
        have f1 := congrFun hys 1
        simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at f0 f1
        have g0 : (s1 + l) * w 0 = (s2 - s1 * l) * u 0 := by linear_combination f0 - e0
        have g1 : (s1 + l) * w 1 = (s2 - s1 * l) * u 1 := by linear_combination f1 - e1
        have key : (s1 + l) * (w 0 * u 1 - w 1 * u 0) = 0 := by
          linear_combination u 1 * g0 - u 0 * g1
        have := (mul_eq_zero.mp key).resolve_right hdep
        linarith
      · have hFs : F = l • (1 : Matrix (Fin 2) (Fin 2) ℝ) := scalar_of_indep hFy2 hFu hF2
        have hFw' : F *ᵥ w = l • w := by rw [hFs, Matrix.smul_mulVec, Matrix.one_mulVec]
        rw [hFw'] at e0 e1
        simp only [Pi.smul_apply, smul_eq_mul] at e0 e1
        have g0 : (l - s1) * w 0 = s1 * l * u 0 := by linear_combination e0
        have g1 : (l - s1) * w 1 = s1 * l * u 1 := by linear_combination e1
        have key : (l - s1) * (w 0 * u 1 - w 1 * u 0) = 0 := by
          linear_combination u 1 * g0 - u 0 * g1
        have hls := (mul_eq_zero.mp key).resolve_right hdep
        have : 0 < s1 * l * u 0 := by have := hu 0; positivity
        rw [hls, zero_mul] at g0
        linarith
    · have hTs : T = l • (1 : Matrix (Fin 2) (Fin 2) ℝ) := scalar_of_indep hTx1 hTy1 hT1
      have hwl : w = l • u := by rw [hwdef, hTs, Matrix.smul_mulVec, Matrix.one_mulVec]
      apply hdep
      rw [hwl]
      simp only [Pi.smul_apply, smul_eq_mul]
      ring

theorem ch_two (M : Matrix (Fin 2) (Fin 2) ℝ) :
    M * M = M.trace • M - M.det • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace_fin_two, Matrix.det_fin_two] <;> ring

theorem trace_conj {M X Y : Matrix (Fin 2) (Fin 2) ℝ} (hM : M.det ≠ 0) (h : M * X = Y * M) :
    Y.trace = X.trace := by
  have hu := isUnit_iff_ne_zero.mpr hM
  calc Y.trace = (Y * M * M⁻¹).trace := by rw [Matrix.mul_nonsing_inv_cancel_right _ _ hu]
    _ = (M * X * M⁻¹).trace := by rw [h]
    _ = (M⁻¹ * (M * X)).trace := Matrix.trace_mul_comm _ _
    _ = X.trace := by rw [← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hu, Matrix.one_mul]

/-- `F, T, A` invertible: the exact carries make `U = T F⁻¹` unipotent,
so `F = T` or the Perron vector of `F + T` is a common eigenvector. -/
theorem case_inv_inv {F T A B C : Matrix (Fin 2) (Fin 2) ℝ} (hF : IsNonneg F)
    (hT : IsNonneg T) (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) (hE : Exact F T A B C)
    (hdF : F.det ≠ 0) (hdT : T.det ≠ 0) (hdA : A.det ≠ 0)
    (hS : ∃ v : Fin 2 → ℝ, (∀ i, 0 < v i) ∧ ∃ ρ : ℝ, (F + T) *ᵥ v = ρ • v) :
    CommonEig F T A B C ∨ T = F := by
  have hFu := isUnit_iff_ne_zero.mpr hdF
  obtain ⟨U, hUdef⟩ : ∃ U, U = T * F⁻¹ := ⟨_, rfl⟩
  have hUF : U * F = T := by rw [hUdef, Matrix.nonsing_inv_mul_cancel_right _ _ hFu]
  obtain ⟨W, hWdef⟩ : ∃ W, W = F * U * F⁻¹ := ⟨_, rfl⟩
  have hWF : W * F = F * U := by rw [hWdef, Matrix.nonsing_inv_mul_cancel_right _ _ hFu]
  have hB : B = U * A := cancel_right hdF (by
    rw [hE.bF, Matrix.mul_assoc, hE.aF, ← Matrix.mul_assoc, hUF])
  have hC : C = W * A := cancel_right hdF (by
    rw [hE.cF, hB, Matrix.mul_assoc W, hE.aF, ← Matrix.mul_assoc W, hWF, Matrix.mul_assoc])
  have hAU : A * U = U * W * A := cancel_right hdF (by
    calc A * U * F = A * T := by rw [Matrix.mul_assoc, hUF]
      _ = T * B := hE.aT
      _ = U * F * (U * A) := by rw [hUF, hB]
      _ = U * (F * U) * A := by simp only [Matrix.mul_assoc]
      _ = U * (W * F) * A := by rw [hWF]
      _ = U * W * (F * A) := by simp only [Matrix.mul_assoc]
      _ = U * W * A * F := by rw [← hE.aF]; simp only [Matrix.mul_assoc])
  have hX : U * U * W * F = F * W := cancel_right hdA (by
    calc U * U * W * F * A = U * (U * W * A) * F := by
          rw [Matrix.mul_assoc (U * U * W) F A, ← hE.aF]; simp only [Matrix.mul_assoc]
      _ = U * (A * U) * F := by rw [hAU]
      _ = U * A * (U * F) := by simp only [Matrix.mul_assoc]
      _ = B * T := by rw [hUF, hB]
      _ = F * C := hE.bT
      _ = F * W * A := by rw [hC, Matrix.mul_assoc])
  have hdFA : (F * A).det ≠ 0 := by rw [Matrix.det_mul]; exact mul_ne_zero hdF hdA
  have hY : W * U * W = U * U * U * W := cancel_right hdFA (by
    calc W * U * W * (F * A) = W * (U * W * A) * F := by
          rw [← hE.aF]; simp only [Matrix.mul_assoc]
      _ = W * (A * U) * F := by rw [hAU]
      _ = W * A * (U * F) := by simp only [Matrix.mul_assoc]
      _ = C * T := by rw [hUF, hC]
      _ = T * C := hE.cT
      _ = U * F * (W * A) := by rw [hUF, hC]
      _ = U * (F * W) * A := by simp only [Matrix.mul_assoc]
      _ = U * (U * U * W * F) * A := by rw [hX]
      _ = U * U * U * W * (F * A) := by simp only [Matrix.mul_assoc])
  have hdU : U.det ≠ 0 := by
    have := congrArg Matrix.det hUF
    rw [Matrix.det_mul] at this
    intro h0
    rw [h0, zero_mul] at this
    exact hdT this.symm
  have hdW : W.det ≠ 0 := by
    have := congrArg Matrix.det hWF
    rw [Matrix.det_mul, Matrix.det_mul, mul_comm F.det U.det] at this
    rw [mul_right_cancel₀ hdF this]
    exact hdU
  have hWU : W = U * U := cancel_right hdU (cancel_right hdW hY)
  have hFU : F * U = U * U * F := by rw [← hWF, hWU]
  have hAU3 : A * U = U * U * U * A := by rw [hAU, hWU]; simp only [Matrix.mul_assoc]
  -- `det U = 1`, `tr U² = tr U³ = tr U`, hence `tr U = 2` and `(U - 1)² = 0`
  have hd1 : U.det = 1 := by
    have e := congrArg Matrix.det hFU
    rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_mul] at e
    have : (U.det - 1) * (U.det * F.det) = 0 := by linear_combination -e
    exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_right (mul_ne_zero hdU hdF))
  have ht2 : (U * U).trace = U.trace := trace_conj hdF hFU
  have ht3 : (U * U * U).trace = U.trace := trace_conj hdA hAU3
  have hch := ch_two U
  rw [hd1, one_smul] at hch
  have e2 : (U * U).trace = U.trace * U.trace - 2 := by
    rw [hch, Matrix.trace_sub, Matrix.trace_smul, Matrix.trace_one]
    simp
  have e3 : (U * U * U).trace = U.trace * (U * U).trace - U.trace := by
    rw [hch, Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul, Matrix.trace_sub,
      Matrix.trace_smul, ← hch, smul_eq_mul]
  have hs : U.trace = 2 := by
    rw [ht2] at e2
    rw [ht3, ht2] at e3
    have h1 : (U.trace - 2) * (U.trace + 1) = 0 := by linear_combination -e2
    rcases mul_eq_zero.mp h1 with h | h
    · linarith
    · have : U.trace = -1 := by linarith
      rw [this] at e3
      norm_num at e3
  rw [hs, two_smul] at hch
  by_cases hU1 : U = 1
  · right
    rw [← hUF, hU1, Matrix.one_mul]
  · left
    obtain ⟨N, hNdef⟩ : ∃ N, N = U - 1 := ⟨_, rfl⟩
    have hN0 : N ≠ 0 := fun h => hU1 (sub_eq_zero.mp (hNdef ▸ h))
    have hUN : U = N + 1 := by rw [hNdef, sub_add_cancel]
    have hD2 : U * U - (U + U - 1) = 0 := by rw [hch, sub_self]
    have hD1 : F * U - U * U * F = 0 := by rw [hFU, sub_self]
    have hD3 : A * U - U * U * U * A = 0 := by rw [hAU3, sub_self]
    have hFN : F * N = N * F + N * F := by
      rw [← sub_eq_zero, hNdef]
      have : F * (U - 1) - ((U - 1) * F + (U - 1) * F) =
          (F * U - U * U * F) + (U * U - (U + U - 1)) * F := by noncomm_ring
      rw [this, hD1, hD2]
      simp
    have hAN : A * N = N * A + N * A + N * A := by
      rw [← sub_eq_zero, hNdef]
      have : A * (U - 1) - ((U - 1) * A + (U - 1) * A + (U - 1) * A) =
          (A * U - U * U * U * A) + (U * (U * U - (U + U - 1)) + (U * U - (U + U - 1)) +
            (U * U - (U + U - 1))) * A := by noncomm_ring
      rw [this, hD3, hD2]
      simp
    have hSN : (F + T) * N = N * (F + T) + N * (F + T) := by
      rw [← sub_eq_zero, hNdef, ← hUF]
      have : (F + U * F) * (U - 1) - ((U - 1) * (F + U * F) + (U - 1) * (F + U * F)) =
          (F * U - U * U * F) + U * (F * U - U * U * F) +
            (U * U - (U + U - 1)) * (U + 1) * F := by noncomm_ring
      rw [this, hD1, hD2]
      simp
    obtain ⟨v, hv, ρ, hSv⟩ := hS
    have hSR : HasPosRowSums (F + T) := fun i => by
      have := hFR i
      have := hTR i
      simp only [Matrix.add_apply, Finset.sum_add_distrib]
      linarith
    have hρ : 0 < ρ := eig_pos (hF.add hT) hSR hv hSv
    -- `S N = 2 N S`, so `N v` would be an eigenvector of `S` for `2ρ`
    have hz : N *ᵥ v = 0 := by
      by_contra hne
      have hSz : (F + T) *ᵥ (N *ᵥ v) = (2 * ρ) • (N *ᵥ v) := by
        rw [Matrix.mulVec_mulVec, hSN, Matrix.add_mulVec, ← Matrix.mulVec_mulVec, hSv,
          Matrix.mulVec_smul, ← add_smul, show ρ + ρ = 2 * ρ by ring]
      have := abs_eig_le (by norm_num) (hF.add hT) hv hSv hSz hne
      rw [abs_of_pos (by positivity)] at this
      linarith
    have hNFv : N *ᵥ (F *ᵥ v) = 0 := by
      have e := congrArg (· *ᵥ v) hFN
      simp only [Matrix.add_mulVec, ← Matrix.mulVec_mulVec, hz, Matrix.mulVec_zero] at e
      have : (2 : ℝ) • (N *ᵥ (F *ᵥ v)) = 0 := by rw [two_smul]; exact e.symm
      exact (smul_eq_zero.mp this).resolve_left two_ne_zero
    have hNAv : N *ᵥ (A *ᵥ v) = 0 := by
      have e := congrArg (· *ᵥ v) hAN
      simp only [Matrix.add_mulVec, ← Matrix.mulVec_mulVec, hz, Matrix.mulVec_zero] at e
      have : (3 : ℝ) • (N *ᵥ (A *ᵥ v)) = 0 := by
        rw [show (3 : ℝ) = 1 + 1 + 1 by norm_num, add_smul, add_smul, one_smul]
        exact e.symm
      exact (smul_eq_zero.mp this).resolve_left three_ne_zero
    obtain ⟨c, hFv⟩ : ∃ c : ℝ, F *ᵥ v = c • v := ⟨_, smul_of_ker hN0 hv hz hNFv⟩
    obtain ⟨c', hAv⟩ : ∃ c' : ℝ, A *ᵥ v = c' • v := ⟨_, smul_of_ker hN0 hv hz hNAv⟩
    have hUv : U *ᵥ v = v := by
      rw [hUN, Matrix.add_mulVec, hz, Matrix.one_mulVec, zero_add]
    refine ⟨v, hv, ⟨c, hFv⟩, ⟨c, ?_⟩, ⟨c', hAv⟩, ⟨c', ?_⟩, ⟨c', ?_⟩⟩
    · rw [← hUF, ← Matrix.mulVec_mulVec, hFv, Matrix.mulVec_smul, hUv]
    · rw [hB, ← Matrix.mulVec_mulVec, hAv, Matrix.mulVec_smul, hUv]
    · rw [hC, hWU, ← Matrix.mulVec_mulVec, hAv, Matrix.mulVec_smul, ← Matrix.mulVec_mulVec,
        hUv, hUv]

/-! The exact case and the claim -/

/-- Exact carries with a positive eigenvector of `F + T`: every
singular and invertible configuration ends in a common positive right
eigenvector or `F = T`. -/
theorem exact_false {F T A B C : Matrix (Fin 2) (Fin 2) ℝ} (hF : IsNonneg F)
    (hT : IsNonneg T) (hA : IsNonneg A) (hB : IsNonneg B) (hC : IsNonneg C)
    (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) {a r : Fin 2 → ℝ}
    (hc : IsCertificate F T A B C a r) (hE : Exact F T A B C)
    (hS : ∃ v : Fin 2 → ℝ, (∀ i, 0 < v i) ∧ ∃ ρ : ℝ, (F + T) *ᵥ v = ρ • v) : False := by
  obtain ⟨hAR, hBR, hCR⟩ := abc_posRow hF hT hA hB hC hFR hTR hc
  have ceo : CommonEig F T A B C → False := by
    rintro ⟨v, hv, ⟨l1, e1⟩, ⟨l2, e2⟩, ⟨l3, e3⟩, ⟨l4, e4⟩, ⟨l5, e5⟩⟩
    exact common_eig_false (by norm_num) hF hT hA hB hFR hTR hAR hBR hc hv e1 e2 e3 e4 e5
  by_cases hdF : F.det = 0
  · by_cases hdA : A.det = 0
    · exact ceo (case_sing_sing hF hT hA hFR hTR hAR hE hdF hdA)
    · exact ceo (case_sing_inv hF hT hA hC hFR hTR hAR hc hE hdF hdA)
  · by_cases hdT : T.det = 0
    · by_cases hdC : C.det = 0
      · exact ceo (case_sing_sing hT hF hC hTR hFR hCR hE.swap hdT hdC).swap
      · -- `BT = FC` equates a singular and an invertible matrix
        have := congrArg Matrix.det hE.bT
        rw [Matrix.det_mul, Matrix.det_mul, hdT, mul_zero] at this
        exact mul_ne_zero hdF hdC this.symm
    · by_cases hdA : A.det = 0
      · exact ceo (case_inv_sing hF hT hFR hTR hA hAR hE hdF hdA)
      · rcases case_inv_inv hF hT hFR hTR hE hdF hdT hdA hS with h | h
        · exact ceo h
        · subst h
          exact false_of_F_eq_T hF hFR hc

/-- Dimension two: the support reduction leaves a simultaneously
triangular certificate or exact carries with `F + T` irreducible or
scalar. -/
theorem dim_two {F T A B C : Matrix (Fin 2) (Fin 2) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (hA : IsNonneg A) (hB : IsNonneg B) (hC : IsNonneg C) (hFR : HasPosRowSums F)
    (hTR : HasPosRowSums T) {a r : Fin 2 → ℝ} (hc : IsCertificate F T A B C a r) : False := by
  obtain ⟨-, -, -, h1, h2, h3, h4, h5, h6, -⟩ := id hc
  have hK : ∀ i j, 0 ≤ ((A + B + C) * (F + T) - (F + T) * (A + B + C)) i j := by
    intro i j
    rw [defect_sum]
    simp only [Matrix.add_apply, Matrix.sub_apply]
    linarith [h1 i j, h2 i j, h3 i j, h4 i j, h5 i j, h6 i j]
  rcases support_two ((hA.add hB).add hC) (hF.add hT) hK with
    ⟨hS10, hV10⟩ | ⟨hS01, hV01⟩ | ⟨hcomm, hirr⟩
  · -- simultaneously upper triangular
    simp only [Matrix.add_apply] at hS10 hV10
    have := hF 1 0; have := hT 1 0; have := hA 1 0; have := hB 1 0; have := hC 1 0
    exact upper_false hF hT hA hB hC hFR hTR hc (by linarith) (by linarith) (by linarith)
      (by linarith) (by linarith)
  · -- simultaneously lower triangular: reverse the coordinates
    simp only [Matrix.add_apply] at hS01 hV01
    have := hF 0 1; have := hT 0 1; have := hA 0 1; have := hB 0 1; have := hC 0 1
    have e : ∀ M : Matrix (Fin 2) (Fin 2) ℝ,
        (M.submatrix (Equiv.swap (0 : Fin 2) 1) (Equiv.swap (0 : Fin 2) 1)) 1 0 = M 0 1 :=
      fun M => by simp [Matrix.submatrix_apply, Equiv.swap_apply_left, Equiv.swap_apply_right]
    exact upper_false (isNonneg_submatrix hF _) (isNonneg_submatrix hT _)
      (isNonneg_submatrix hA _) (isNonneg_submatrix hB _) (isNonneg_submatrix hC _)
      (hasPosRowSums_submatrix hFR _) (hasPosRowSums_submatrix hTR _)
      (cert_submatrix hc (Equiv.swap (0 : Fin 2) 1)) (by rw [e]; linarith)
      (by rw [e]; linarith) (by rw [e]; linarith) (by rw [e]; linarith) (by rw [e]; linarith)
  · -- exact carries
    refine exact_false hF hT hA hB hC hFR hTR hc (exact_of_comm h1 h2 h3 h4 h5 h6 hcomm) ?_
    rcases hirr with ⟨h01, h10⟩ | ⟨h01, h10, hdiag⟩
    · exact perron_two h01 h10
    · simp only [Matrix.add_apply] at h01 h10 hdiag
      refine ⟨fun _ => 1, fun _ => one_pos, F 0 0 + T 0 0, ?_⟩
      ext i
      fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> linarith

theorem claim : statement := by
  intro d hd F T A B C hF hT hA hB hC hFR hTR ⟨a, r, hc⟩
  rcases hd with rfl | rfl
  · exact dim_one hF hT hA hB hC hFR hTR hc
  · exact dim_two hF hT hA hB hC hFR hTR hc

end Collatz.L5360
