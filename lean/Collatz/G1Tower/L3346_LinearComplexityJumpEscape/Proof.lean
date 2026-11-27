/-
Collatz/G1Tower/L3346_LinearComplexityJumpEscape/Proof.lean -- proof of
claim L3346.

Wiki claim: wiki/theory/g1_tower/L3346_linear_complexity_jump_escape.

Proof route:

* Coefficient calculus: a polynomial times a power series with vanishing
  constant term is a finite convolution (`coeff_poly_mul`); a recurrence
  of length `l` is the same as a normalized polynomial `C` of degree at
  most `l` whose product with `f` vanishes on `l < k ≤ T`
  (`coeff_rec`, `recurrence_iff`).
* Cross-product degree bound: comparing the coefficient at `u + 1` of
  `D (C f)` and `C (D f)` shows that a recurrence failing first at
  `u + 1` and another fitting through `u + 1` have lengths summing to
  at least `u + 1` (`cross_bound`, `gap_bound`, `jump_bound`).
* The estimate `L(T) > T - n` for `n ≤ T < 2n` follows by taking the
  first failure of a short recurrence (`lc_gt`).
* A singular `rowMat` (the Hankel matrix with reversed columns) gives a
  nonzero kernel polynomial `Q`; dividing out its trailing power gives a
  recurrence of length `T - n`, contradicting the estimate
  (`shift_normalize`, `rowMat_det_ne`, `hankel_det_ne_of_rowMat`).
* Row independence is `Matrix.linearIndependent_rows_of_det_ne_zero`
  restricted to the window, and the character `Q` solves
  `rowMat q = e_0` (`rows_and_character`).
* Over a finite field, bounded complexity gives one coefficient tuple
  fitting unboundedly long prefixes (pigeonhole), hence a recurrence at
  all large indices and eventual periodicity of a finite window state
  (`exists_tuple`, `eventuallyPeriodic_of_recurrence`,
  `jump_orders_unbounded`).
-/
import Collatz.G1Tower.L3346_LinearComplexityJumpEscape.Statement

namespace Collatz.L3346

variable {F : Type} [Field F]

/-- Coefficients of a polynomial times a power series with vanishing
constant term, as a finite convolution (truncated subtraction is harmless
because the constant coefficient vanishes). -/
theorem coeff_poly_mul (Q : Polynomial F) (g : PowerSeries F)
    (hg : PowerSeries.coeff 0 g = 0) (m : ℕ) (hQ : ∀ l, m ≤ l → Q.coeff l = 0) (k : ℕ) :
    PowerSeries.coeff k ((Q : PowerSeries F) * g) =
      ∑ l ∈ Finset.range m, Q.coeff l * PowerSeries.coeff (k - l) g := by
  rw [PowerSeries.coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp only [Polynomial.coeff_coe]
  have h1 : ∑ l ∈ Finset.range (k + 1), Q.coeff l * PowerSeries.coeff (k - l) g =
      ∑ l ∈ Finset.range (k + 1 + m), Q.coeff l * PowerSeries.coeff (k - l) g := by
    apply Finset.sum_subset
    · intro x hx; simp only [Finset.mem_range] at hx ⊢; omega
    · intro x hx hx'
      simp only [Finset.mem_range] at hx hx'
      have : k - x = 0 := by omega
      simp [this, hg]
  have h2 : ∑ l ∈ Finset.range m, Q.coeff l * PowerSeries.coeff (k - l) g =
      ∑ l ∈ Finset.range (k + 1 + m), Q.coeff l * PowerSeries.coeff (k - l) g := by
    apply Finset.sum_subset
    · intro x hx; simp only [Finset.mem_range] at hx ⊢; omega
    · intro x hx hx'
      simp only [Finset.mem_range] at hx hx'
      rw [hQ x (by omega)]
      simp
  rw [h1, h2]

theorem seriesF_coeff_zero (s : ℕ → F) : PowerSeries.coeff 0 (seriesF s) = 0 := by
  simp [seriesF]

theorem seriesF_coeff (s : ℕ → F) {k : ℕ} (hk : k ≠ 0) :
    PowerSeries.coeff k (seriesF s) = s k := by
  simp [seriesF, hk]

/-- The discrepancy of a normalized polynomial of degree at most `l` at an
index above `l`, in recurrence form. -/
theorem coeff_rec (s : ℕ → F) (C : Polynomial F) (l : ℕ) (h0 : C.coeff 0 = 1)
    (hd : C.natDegree ≤ l) {k : ℕ} (hk : l < k) :
    PowerSeries.coeff k ((C : PowerSeries F) * seriesF s) =
      s k + ∑ i ∈ Finset.range l, C.coeff (i + 1) * s (k - (i + 1)) := by
  rw [coeff_poly_mul C _ (seriesF_coeff_zero s) (l + 1)
    (fun x hx => Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)),
    Finset.sum_range_succ', h0, Nat.sub_zero, seriesF_coeff s (by omega), one_mul, add_comm]
  congr 1
  apply Finset.sum_congr rfl
  intro i hi
  simp only [Finset.mem_range] at hi
  rw [seriesF_coeff s (by omega)]

/-- Polynomial form of a recurrence fitting a prefix. -/
def PolyRec (s : ℕ → F) (l T : ℕ) : Prop :=
  ∃ C : Polynomial F, C.coeff 0 = 1 ∧ C.natDegree ≤ l ∧
    ∀ k, l < k → k ≤ T → PowerSeries.coeff k ((C : PowerSeries F) * seriesF s) = 0

theorem coeff_succ_sum (c : ℕ → F) (l i : ℕ) (hi : i < l) :
    (∑ j ∈ Finset.range l, Polynomial.C (c j) * Polynomial.X ^ (j + 1)).coeff (i + 1) = c i := by
  simp [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow, hi]

theorem recurrence_iff (s : ℕ → F) (l T : ℕ) : Recurrence s l T ↔ PolyRec s l T := by
  constructor
  · rintro ⟨c, hc⟩
    have h0 : (1 - ∑ i ∈ Finset.range l,
        Polynomial.C (c i) * Polynomial.X ^ (i + 1) : Polynomial F).coeff 0 = 1 := by
      simp [Polynomial.coeff_X_pow]
    have hd : (1 - ∑ i ∈ Finset.range l,
        Polynomial.C (c i) * Polynomial.X ^ (i + 1) : Polynomial F).natDegree ≤ l := by
      refine (Polynomial.natDegree_sub_le _ _).trans (max_le (by simp) ?_)
      apply Polynomial.natDegree_sum_le_of_forall_le
      intro i hi
      simp only [Finset.mem_range] at hi
      exact (Polynomial.natDegree_C_mul_X_pow_le _ _).trans (by omega)
    refine ⟨_, h0, hd, fun k hk hkT => ?_⟩
    rw [coeff_rec s _ l h0 hd hk, hc k hk hkT]
    have : ∀ i ∈ Finset.range l, (1 - ∑ j ∈ Finset.range l,
        Polynomial.C (c j) * Polynomial.X ^ (j + 1) : Polynomial F).coeff (i + 1) * s (k - (i + 1))
        = - (c i * s (k - (i + 1))) := by
      intro i hi
      simp only [Finset.mem_range] at hi
      rw [Polynomial.coeff_sub, Polynomial.coeff_one, coeff_succ_sum c l i hi]
      simp
    rw [Finset.sum_congr rfl this, Finset.sum_neg_distrib]
    ring
  · rintro ⟨C, h0, hd, hC⟩
    refine ⟨fun i => - C.coeff (i + 1), fun k hk hkT => ?_⟩
    have := hC k (by omega) hkT
    rw [coeff_rec s C l h0 hd (by omega)] at this
    simp only [neg_mul, Finset.sum_neg_distrib]
    linear_combination this

/-- Cross-product bound: a normalized polynomial of degree at most `l` that
fits through `u` and first fails at `u + 1` forces any normalized
polynomial of degree at most `b` fitting through `u + 1` to satisfy
`u + 1 ≤ b + l`. -/
theorem cross_bound (s : ℕ → F) (C D : Polynomial F) (l b u : ℕ)
    (hD0 : D.coeff 0 = 1) (hCd : C.natDegree ≤ l) (hDd : D.natDegree ≤ b)
    (hCfit : ∀ k, l < k → k ≤ u → PowerSeries.coeff k ((C : PowerSeries F) * seriesF s) = 0)
    (hCfail : PowerSeries.coeff (u + 1) ((C : PowerSeries F) * seriesF s) ≠ 0)
    (hD : ∀ k, b < k → k ≤ u + 1 → PowerSeries.coeff k ((D : PowerSeries F) * seriesF s) = 0) :
    u + 1 ≤ b + l := by
  by_contra hlt
  have hz : ∀ (E : Polynomial F), PowerSeries.coeff 0 ((E : PowerSeries F) * seriesF s) = 0 := by
    intro E
    rw [coeff_poly_mul E _ (seriesF_coeff_zero s) (E.natDegree + 1)
      (fun x hx => Polynomial.coeff_eq_zero_of_natDegree_lt (by omega))]
    simp [seriesF_coeff_zero]
  have hcomm : (D : PowerSeries F) * ((C : PowerSeries F) * seriesF s) =
      (C : PowerSeries F) * ((D : PowerSeries F) * seriesF s) := by ring
  have h1 := congrArg (PowerSeries.coeff (u + 1)) hcomm
  rw [coeff_poly_mul D _ (hz C) (b + 1)
    (fun x hx => Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)),
    coeff_poly_mul C _ (hz D) (l + 1)
    (fun x hx => Polynomial.coeff_eq_zero_of_natDegree_lt (by omega))] at h1
  rw [Finset.sum_range_succ', Finset.sum_eq_zero, Finset.sum_eq_zero] at h1
  · apply hCfail
    simpa [hD0] using h1
  · intro i hi
    simp only [Finset.mem_range] at hi
    rw [hD _ (by omega) (by omega), mul_zero]
  · intro i hi
    simp only [Finset.mem_range] at hi
    rw [hCfit _ (by omega) (by omega), mul_zero]

theorem recurrence_self (s : ℕ → F) (T : ℕ) : Recurrence s T T :=
  ⟨fun _ => 0, fun k hk hkT => by omega⟩

theorem lc_spec (s : ℕ → F) (T : ℕ) : Recurrence s (linComplexity s T) T :=
  Nat.sInf_mem (s := {l | Recurrence s l T}) ⟨T, recurrence_self s T⟩

theorem lc_le (s : ℕ → F) {l T : ℕ} (h : Recurrence s l T) : linComplexity s T ≤ l :=
  Nat.sInf_le h

theorem lc_le_self (s : ℕ → F) (T : ℕ) : linComplexity s T ≤ T :=
  lc_le s (recurrence_self s T)

theorem recurrence_mono_T {s : ℕ → F} {l T T' : ℕ} (h : Recurrence s l T) (hT : T' ≤ T) :
    Recurrence s l T' := by
  obtain ⟨c, hc⟩ := h
  exact ⟨c, fun k hk hkT => hc k hk (by omega)⟩

theorem lc_mono (s : ℕ → F) {T T' : ℕ} (h : T ≤ T') : linComplexity s T ≤ linComplexity s T' :=
  lc_le s (recurrence_mono_T (lc_spec s T') h)

theorem polyRec_mono_l {s : ℕ → F} {l l' T : ℕ} (h : PolyRec s l T) (hl : l ≤ l') :
    PolyRec s l' T := by
  obtain ⟨C, h0, hd, hC⟩ := h
  exact ⟨C, h0, hd.trans hl, fun k hk hkT => hC k (by omega) hkT⟩

/-- A polynomial of degree at most `l` fitting through `u` and failing at `u + 1`
forces the complexity at `u + 1` to be large. -/
theorem gap_bound (s : ℕ → F) (C : Polynomial F) (l u : ℕ) (hCd : C.natDegree ≤ l)
    (hCfit : ∀ k, l < k → k ≤ u → PowerSeries.coeff k ((C : PowerSeries F) * seriesF s) = 0)
    (hCfail : PowerSeries.coeff (u + 1) ((C : PowerSeries F) * seriesF s) ≠ 0) :
    u + 1 ≤ linComplexity s (u + 1) + l := by
  obtain ⟨D, hD0, hDd, hD⟩ := (recurrence_iff s _ _).1 (lc_spec s (u + 1))
  have := cross_bound s C D l (linComplexity s (u + 1)) u hD0 hCd hDd hCfit hCfail hD
  omega

/-- The jump lower bound `n + L(t) ≥ t + 1`. -/
theorem jump_bound (s : ℕ → F) (t : ℕ) (hjump : linComplexity s t < linComplexity s (t + 1)) :
    t + 1 ≤ linComplexity s (t + 1) + linComplexity s t := by
  obtain ⟨C, hC0, hCd, hC⟩ := (recurrence_iff s _ _).1 (lc_spec s t)
  have hfail : PowerSeries.coeff (t + 1) ((C : PowerSeries F) * seriesF s) ≠ 0 := by
    intro h0
    have := lc_le s (l := linComplexity s t) (T := t + 1)
      ((recurrence_iff s _ _).2 ⟨C, hC0, hCd, fun k hk hkT => by
        rcases Nat.lt_or_ge t k with h | h
        · have : k = t + 1 := by omega
          subst this; exact h0
        · exact hC k hk h⟩)
    omega
  exact gap_bound s C _ t hCd hC hfail

/-- Part 1: `L(T) > T - n` for `n ≤ T < 2n`. -/
theorem lc_gt (s : ℕ → F) (t : ℕ) (hjump : linComplexity s t < linComplexity s (t + 1))
    (T : ℕ) (hnT : linComplexity s (t + 1) ≤ T) (hT : T < 2 * linComplexity s (t + 1)) :
    T - linComplexity s (t + 1) < linComplexity s T := by
  have h1 := jump_bound s t hjump
  rcases Nat.lt_or_ge t T with htT | htT
  · have := lc_mono s (T := t + 1) (T' := T) (by omega)
    omega
  by_contra hle
  push Not at hle
  obtain ⟨C, hC0, hCd, hC⟩ := (recurrence_iff s _ _).1 (lc_spec s T)
  have hex : ∃ k, T < k ∧ k ≤ t ∧ PowerSeries.coeff k ((C : PowerSeries F) * seriesF s) ≠ 0 := by
    by_contra hno
    push Not at hno
    have := lc_le s (l := linComplexity s T) (T := t)
      ((recurrence_iff s _ _).2 ⟨C, hC0, hCd, fun k hk hkt => by
        rcases Nat.lt_or_ge T k with h | h
        · exact hno k h hkt
        · exact hC k hk h⟩)
    omega
  classical
  let m := Nat.find hex
  obtain ⟨hmT, hmt, hmne⟩ := Nat.find_spec hex
  have hmin : ∀ k, k < m → ¬ (T < k ∧ k ≤ t ∧
      PowerSeries.coeff k ((C : PowerSeries F) * seriesF s) ≠ 0) := fun k hk => Nat.find_min hex hk
  have hfit : ∀ k, linComplexity s T < k → k ≤ m - 1 →
      PowerSeries.coeff k ((C : PowerSeries F) * seriesF s) = 0 := by
    intro k hk hkm
    rcases Nat.lt_or_ge T k with h | h
    · by_contra hne
      exact hmin k (by omega) ⟨h, by omega, hne⟩
    · exact hC k hk h
  have hfail : PowerSeries.coeff (m - 1 + 1) ((C : PowerSeries F) * seriesF s) ≠ 0 := by
    rwa [Nat.sub_add_cancel (by omega)]
  have h2 := gap_bound s C _ (m - 1) hCd hfit hfail
  have h3 := lc_mono s (T := m - 1 + 1) (T' := t) (by omega)
  omega

/-- The polynomial `∑_{l<n} q_l z^l`. -/
noncomputable def polyOf (q : ℕ → F) (n : ℕ) : Polynomial F :=
  ∑ i ∈ Finset.range n, Polynomial.C (q i) * Polynomial.X ^ i

theorem coeff_polyOf (q : ℕ → F) (n l : ℕ) :
    (polyOf q n).coeff l = if l < n then q l else 0 := by
  simp [polyOf, Polynomial.coeff_X_pow]

theorem coeff_polyOf_mul (s : ℕ → F) (q : ℕ → F) (n k : ℕ) (hk : n ≤ k) :
    PowerSeries.coeff k ((polyOf q n : PowerSeries F) * seriesF s) =
      ∑ l ∈ Finset.range n, q l * s (k - l) := by
  rw [coeff_poly_mul _ _ (seriesF_coeff_zero s) n (fun l hl => by simp [coeff_polyOf, not_lt.2 hl])]
  apply Finset.sum_congr rfl
  intro l hl
  simp only [Finset.mem_range] at hl
  rw [coeff_polyOf, seriesF_coeff s (by omega)]
  simp [hl]

/-- The row matrix `(s_(n+i-l))`, the Hankel matrix with columns reversed. -/
def rowMat (s : ℕ → F) (n : ℕ) : Matrix (Fin n) (Fin n) F :=
  Matrix.of fun i l => s (n + i - l)

theorem rowMat_eq (s : ℕ → F) (n : ℕ) :
    rowMat s n = (hankel s n).submatrix id Fin.revPerm := by
  ext i l
  simp only [rowMat, hankel, Matrix.of_apply, Matrix.submatrix_apply, id, Fin.revPerm_apply,
    Fin.val_rev]
  congr 1
  have := l.isLt
  omega

theorem hankel_det_ne_of_rowMat (s : ℕ → F) (n : ℕ) (h : (rowMat s n).det ≠ 0) :
    (hankel s n).det ≠ 0 := by
  intro h0
  apply h
  rw [rowMat_eq, Matrix.det_permute', h0, mul_zero]

/-- The window coefficients of the polynomial with coefficient vector `qv` are
the entries of `rowMat · qv`. -/
theorem rowMat_coeff (s : ℕ → F) (n : ℕ) (qv : Fin n → F) (k : ℕ) (hk1 : n ≤ k)
    (hk2 : k < 2 * n) :
    PowerSeries.coeff k
      ((polyOf (fun l => if h : l < n then qv ⟨l, h⟩ else 0) n : PowerSeries F) * seriesF s) =
      (rowMat s n).mulVec qv ⟨k - n, by omega⟩ := by
  rw [coeff_polyOf_mul s _ n k hk1]
  simp only [Matrix.mulVec, dotProduct, rowMat, Matrix.of_apply]
  rw [← Fin.sum_univ_eq_sum_range (fun l => (if h : l < n then qv ⟨l, h⟩ else 0) * s (k - l)) n]
  apply Finset.sum_congr rfl
  intro l _
  simp only [l.isLt, ↓reduceDIte]
  rw [mul_comm]
  congr 2
  have := l.isLt
  omega

/-- Dividing out the trailing power turns a nonzero polynomial vanishing on a
window into a recurrence of length `T - n` fitting `s_1, …, s_T`. -/
theorem shift_normalize (s : ℕ → F) (Q : Polynomial F) (n : ℕ) (hQne : Q ≠ 0)
    (hQdeg : ∀ l, n ≤ l → Q.coeff l = 0)
    (hvan : ∀ k, n ≤ k → k < 2 * n → PowerSeries.coeff k ((Q : PowerSeries F) * seriesF s) = 0) :
    ∃ T, n ≤ T ∧ T < 2 * n ∧ PolyRec s (T - n) T := by
  set b := Q.natTrailingDegree with hb
  have hQb : Q.coeff b ≠ 0 := by
    have : Q.trailingCoeff ≠ 0 := fun h => hQne (Polynomial.trailingCoeff_eq_zero.1 h)
    exact this
  have hbn : b < n := by
    by_contra h
    exact hQb (hQdeg b (by omega))
  obtain ⟨Q0, hQ0⟩ : (Polynomial.X : Polynomial F) ^ b ∣ Q :=
    Polynomial.X_pow_dvd_iff.2 fun d hd => Polynomial.coeff_eq_zero_of_lt_natTrailingDegree hd
  have hQ0ne : Q0 ≠ 0 := by
    rintro rfl
    exact hQne (by simpa using hQ0)
  have ha : Q0.coeff 0 ≠ 0 := by
    rw [hQ0] at hQb
    simpa [Polynomial.coeff_X_pow_mul'] using hQb
  have hdeg : Q0.natDegree + b ≤ n - 1 := by
    have h1 : Q.natDegree ≤ n - 1 :=
      Polynomial.natDegree_le_iff_coeff_eq_zero.2 fun N hN => hQdeg N (by omega)
    have h2 : Q.natDegree = b + Q0.natDegree := by
      rw [hQ0, Polynomial.natDegree_mul (pow_ne_zero _ Polynomial.X_ne_zero) hQ0ne,
        Polynomial.natDegree_X_pow]
    omega
  refine ⟨2 * n - 1 - b, by omega, by omega, Polynomial.C (Q0.coeff 0)⁻¹ * Q0, ?_, ?_, ?_⟩
  · rw [Polynomial.coeff_C_mul, inv_mul_cancel₀ ha]
  · exact (Polynomial.natDegree_C_mul_le _ _).trans (by omega)
  · intro k hk1 hk2
    have h := hvan (k + b) (by omega) (by omega)
    have hcoe : (Q : PowerSeries F) * seriesF s =
        PowerSeries.X ^ b * ((Q0 : PowerSeries F) * seriesF s) := by
      rw [hQ0]
      simp only [Polynomial.coe_mul, Polynomial.coe_pow, Polynomial.coe_X]
      ring
    rw [hcoe, PowerSeries.coeff_X_pow_mul] at h
    simp only [Polynomial.coe_mul, Polynomial.coe_C, mul_assoc, PowerSeries.coeff_C_mul]
    rw [h, mul_zero]

/-- The row matrix is nonsingular at a jump. -/
theorem rowMat_det_ne (s : ℕ → F) (t : ℕ)
    (hjump : linComplexity s t < linComplexity s (t + 1)) :
    (rowMat s (linComplexity s (t + 1))).det ≠ 0 := by
  intro hdet
  set n := linComplexity s (t + 1) with hn
  obtain ⟨qv, hqv, hq⟩ := Matrix.exists_mulVec_eq_zero_iff.2 hdet
  set q : ℕ → F := fun l => if h : l < n then qv ⟨l, h⟩ else 0 with hqdef
  set Q := polyOf q n with hQ
  have hQcoeff : ∀ l, Q.coeff l = q l ∧ (n ≤ l → Q.coeff l = 0) := by
    intro l
    rw [hQ, coeff_polyOf]
    refine ⟨?_, fun h => by simp [not_lt.2 h]⟩
    by_cases h : l < n
    · simp [h]
    · simp [h, hqdef]
  have hvan : ∀ k, n ≤ k → k < 2 * n →
      PowerSeries.coeff k ((Q : PowerSeries F) * seriesF s) = 0 :=
    fun k h1 h2 => by rw [rowMat_coeff s n qv k h1 h2, hq]; rfl
  have hQne : Q ≠ 0 := by
    obtain ⟨j, hj⟩ := Function.ne_iff.1 hqv
    intro h0
    have := (hQcoeff j).1
    rw [h0, Polynomial.coeff_zero] at this
    simp [hqdef, j.isLt] at this
    exact hj (by simpa using this.symm)
  obtain ⟨T, hT1, hT2, hT⟩ := shift_normalize s Q n hQne (fun l hl => (hQcoeff l).2 hl) hvan
  have h1 := lc_le s ((recurrence_iff s _ _).2 hT)
  have h2 := lc_gt s t hjump T hT1 hT2
  omega

/-- Parts 3 and 4: independence of the rows and the character `Q`. -/
theorem rows_and_character (s : ℕ → F) (t : ℕ)
    (hjump : linComplexity s t < linComplexity s (t + 1)) (N : ℕ)
    (hN1 : linComplexity s (t + 1) < N) (hN2 : N ≤ 2 * linComplexity s (t + 1)) :
    LinearIndependent F (fun k : Set.Ico (linComplexity s (t + 1)) N =>
      fun j : Fin (linComplexity s (t + 1)) => s (k - j)) ∧
    ∃ Q : Polynomial F, Q.degree < linComplexity s (t + 1) ∧
      (∀ k, linComplexity s (t + 1) < k → k < N →
        PowerSeries.coeff k ((Q : PowerSeries F) * seriesF s) = 0) ∧
      PowerSeries.coeff (linComplexity s (t + 1)) ((Q : PowerSeries F) * seriesF s) ≠ 0 := by
  set n := linComplexity s (t + 1) with hn
  have hdet := rowMat_det_ne s t hjump
  rw [← hn] at hdet
  refine ⟨?_, ?_⟩
  · have hli := Matrix.linearIndependent_rows_of_det_ne_zero hdet
    have hg : Function.Injective (fun k : Set.Ico n N => (⟨k - n, by
        have := k.2.1; have := k.2.2; omega⟩ : Fin n)) := by
      intro a b hab
      have := congrArg Fin.val hab
      simp only at this
      have := a.2.1; have := b.2.1
      exact Subtype.ext (by omega)
    convert hli.comp _ hg using 1
    funext k j
    simp only [Function.comp, rowMat, Matrix.of_apply]
    have := k.2.1
    congr 2
    omega
  · have hn0 : 0 < n := by omega
    have hu : IsUnit (rowMat s n).det := isUnit_iff_ne_zero.2 hdet
    set qv := (rowMat s n)⁻¹.mulVec (Pi.single ⟨0, hn0⟩ 1) with hqv
    have hqe : (rowMat s n).mulVec qv = Pi.single ⟨0, hn0⟩ 1 := by
      rw [hqv, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hu, Matrix.one_mulVec]
    refine ⟨polyOf (fun l => if h : l < n then qv ⟨l, h⟩ else 0) n, ?_, ?_, ?_⟩
    · rw [Polynomial.degree_lt_iff_coeff_zero]
      intro m hm
      rw [coeff_polyOf]
      simp [not_lt.2 hm]
    · intro k hk1 hk2
      rw [rowMat_coeff s n qv k hk1.le (by omega), hqe]
      apply Pi.single_eq_of_ne
      intro h
      have := congrArg Fin.val h
      simp at this
      omega
    · rw [rowMat_coeff s n qv n le_rfl (by omega), hqe]
      simp

theorem exists_tuple (s : ℕ → F) (B T : ℕ) (h : PolyRec s B T) :
    ∃ v : Fin B → F, ∀ k, B < k → k ≤ T →
      s k + ∑ i : Fin B, v i * s (k - (i + 1)) = 0 := by
  obtain ⟨C, h0, hd, hC⟩ := h
  refine ⟨fun i => C.coeff (i + 1), fun k hk hkT => ?_⟩
  have := hC k hk hkT
  rw [coeff_rec s C B h0 hd hk] at this
  rw [Fin.sum_univ_eq_sum_range (fun i => C.coeff (i + 1) * s (k - (i + 1))) B]
  exact this

/-- A recurrence valid at every index from some length on gives eventual
periodicity over a finite field. -/
theorem eventuallyPeriodic_of_recurrence [Finite F] (s : ℕ → F) (B : ℕ) (v : Fin B → F)
    (hrec : ∀ k, B < k → s k + ∑ i : Fin B, v i * s (k - (i + 1)) = 0) :
    EventuallyPeriodic s := by
  obtain ⟨x, y, hxy, hW⟩ := Finite.exists_ne_map_eq_of_infinite
    (fun k : ℕ => (fun i : Fin (B + 1) => s (k + 1 + i)))
  have key : ∀ a b : ℕ, a < b → (fun i : Fin (B + 1) => s (a + 1 + i)) =
      (fun i : Fin (B + 1) => s (b + 1 + i)) → EventuallyPeriodic s := by
    intro a b hab hW
    have hj : ∀ j, s (a + 1 + j) = s (b + 1 + j) := by
      intro j
      induction j using Nat.strong_induction_on with
      | _ j ih =>
        rcases Nat.lt_or_ge B j with hBj | hBj
        · have h1 := hrec (a + 1 + j) (by omega)
          have h2 := hrec (b + 1 + j) (by omega)
          have : ∀ i : Fin B, s (a + 1 + j - (i + 1)) = s (b + 1 + j - (i + 1)) := by
            intro i
            have := ih (j - (i + 1)) (by omega)
            have e1 : a + 1 + j - (i + 1) = a + 1 + (j - (i + 1)) := by omega
            have e2 : b + 1 + j - (i + 1) = b + 1 + (j - (i + 1)) := by omega
            rw [e1, e2]; exact this
          simp only [this] at h1
          linear_combination h1 - h2
        · exact congrFun hW ⟨j, by omega⟩
    refine ⟨a + 1, b - a, by omega, fun k hk => ?_⟩
    have := hj (k - (a + 1))
    have e1 : a + 1 + (k - (a + 1)) = k := by omega
    have e2 : b + 1 + (k - (a + 1)) = k + (b - a) := by omega
    rw [e1, e2] at this
    exact this.symm
  rcases lt_or_gt_of_ne hxy with h | h
  · exact key x y h hW
  · exact key y x h hW.symm

/-- Part 5: over a finite field, jump orders are unbounded unless the sequence
is eventually periodic. -/
theorem jump_orders_unbounded [Finite F] (s : ℕ → F) (hnp : ¬ EventuallyPeriodic s) (B : ℕ) :
    ∃ t, linComplexity s t < linComplexity s (t + 1) ∧ B < linComplexity s (t + 1) := by
  by_contra hcon
  push Not at hcon
  have hbd : ∀ t, linComplexity s t ≤ B := by
    intro t
    induction t with
    | zero => exact (lc_le_self s 0).trans (Nat.zero_le B)
    | succ t ih =>
      by_cases h : linComplexity s t < linComplexity s (t + 1)
      · exact hcon t h
      · push Not at h; omega
  have hex : ∀ T, ∃ v : Fin B → F, ∀ k, B < k → k ≤ T →
      s k + ∑ i : Fin B, v i * s (k - (i + 1)) = 0 := fun T =>
    exists_tuple s B T (polyRec_mono_l ((recurrence_iff s _ _).1 (lc_spec s T)) (hbd T))
  choose g hg using hex
  obtain ⟨y, hy⟩ := Finite.exists_infinite_fiber g
  refine hnp (eventuallyPeriodic_of_recurrence s B y fun k hk => ?_)
  obtain ⟨T, hT, hkT⟩ := (Set.infinite_coe_iff.1 hy).exists_gt k
  have : g T = y := hT
  have := hg T k hk hkT.le
  rwa [‹g T = y›] at this

theorem claim : statement := by
  refine ⟨?_, fun F _ _ s hnp B => jump_orders_unbounded s hnp B⟩
  intro F _ s t n hjump hn
  subst hn
  exact ⟨fun T h1 h2 => lc_gt s t hjump T h1 h2,
    hankel_det_ne_of_rowMat s _ (rowMat_det_ne s t hjump),
    fun N h1 h2 => rows_and_character s t hjump N h1 h2⟩

end Collatz.L3346
