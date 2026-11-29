/-
Collatz/G2Divergence/L804_FirstFailureModularSelector/Proof.lean -- proof of
claim L804.

Wiki claim: wiki/theory/g2_divergence/L804_first_failure_modular_selector
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Bridge to L805: the coefficients `[GF]_n` of the power series product
  agree with those of `G` times the truncation `F a r` for `n ≤ 3r`
  (`gf_eq`); all signs are odd and `G(1) = 0`, so `[GF]_n` is even for
  `n ≥ deg G` (`gf_even`) and bounded by `W` (`abs_gf_le`).
* The first failure discrepancy `[GF]_N` is a unit modulo the prime in
  every admissible case (`not_dvd_gf`: size bound, evenness, and for
  `p = 5` the bound `W ≤ 8`), so the hypotheses of the long-prefix
  selector L805 hold at the first failure (`budget_L805`, `conclusion`):
  the jump `L_g(N-2) ≤ e-1 < N-1-(e-1) ≤ L_g(N-1)`, both ranks, the
  integral `Q` of height `2^((9/2)r)` and the integrality of the `d_i`.
* The two explicit height bounds are proved here from the triangular
  recurrence `D v = d^r h` over `ℚ` (`vq_row`): the ordered budget of
  (B) bounds the adjugate coefficients by `16^(r-1)` (`vq_bound`), and in
  case (A) the geometric sum `C_0^i - D_0^i = (W/2) ∑ D_0^(i-1-j) C_0^j`
  with `C_0 = D_0 + W/2 ≤ W` bounds them by `W^(r-1)`
  (`Qcoef_bound_A`, `Qcoef_bound_B`).
* Existence of the first failure: a source on which `G` is a recurrence
  forever is determined by its first `e` letters through a finite state
  space, hence eventually periodic (`exists_first_failure`).
* The unbounded-level statements follow from the pointwise construction,
  since `N ≥ m + 2` forces `r = N / 2 ≥ m / 2 + 1`.
-/
import Collatz.G2Divergence.L804_FirstFailureModularSelector.Statement
import Collatz.G2Divergence.L805_LongPrefixFirstFailureSelector.Proof

open Polynomial Finset

namespace Collatz.L804

lemma F_coeff' (a : ℕ → ℤ) (r n : ℕ) (h : n ≤ 3 * r) :
    (Collatz.L805.F a r).coeff n = a n := by
  rw [Collatz.L805.F_coeff]; simp [h]

lemma gf_eq (a : ℕ → ℤ) (G : ℤ[X]) (r n : ℕ) (hn : n ≤ 3 * r) :
    gf a G n = (G * Collatz.L805.F a r).coeff n := by
  unfold gf
  rw [PowerSeries.coeff_mul, Polynomial.coeff_mul]
  apply sum_congr rfl
  intro x hx
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hx
  rw [Polynomial.coeff_coe, PowerSeries.coeff_mk, F_coeff' a r _ (by omega)]

lemma abs_gf_le (a : ℕ → ℤ) (G : ℤ[X]) (ha : ∀ j, a j = 1 ∨ a j = -1) (n : ℕ) :
    |gf a G n| ≤ W G := by
  rw [gf_eq a G n n (by omega)]
  have := Collatz.L805.abs_coeff_mul_le G (Collatz.L805.F a n) 1 (fun y => by
    rw [Collatz.L805.F_coeff]; split_ifs with h
    · rcases ha y with h' | h' <;> simp [h']
    · simp) n
  simpa [Collatz.L805.W, W] using this

lemma gf_even (a : ℕ → ℤ) (G : ℤ[X]) (ha : ∀ j, a j = 1 ∨ a j = -1) (hG1 : G.eval 1 = 0)
    (n : ℕ) (hn : G.natDegree ≤ n) : (2 : ℤ) ∣ gf a G n := by
  rw [gf_eq a G n n (by omega),
    Collatz.L805.coeff_mul_range' G _ G.natDegree n le_rfl hn]
  have h1 : ∑ k ∈ range (G.natDegree + 1), G.coeff k = 0 := by
    have := hG1
    rw [eval_eq_sum_range] at this
    simpa using this
  have h2 : ∑ k ∈ range (G.natDegree + 1),
      G.coeff k * (Collatz.L805.F a n).coeff (n - k) =
      ∑ k ∈ range (G.natDegree + 1), G.coeff k +
        ∑ k ∈ range (G.natDegree + 1),
          G.coeff k * ((Collatz.L805.F a n).coeff (n - k) - 1) := by
    rw [← sum_add_distrib]
    apply sum_congr rfl; intro k _; ring
  rw [h2, h1, zero_add]
  apply dvd_sum
  intro k hk
  rw [mem_range] at hk
  apply Dvd.dvd.mul_left
  rw [F_coeff' a n _ (by omega)]
  rcases ha (n - k) with h | h <;> rw [h] <;> norm_num

lemma gf_sum (a : ℕ → ℤ) (G : ℤ[X]) (n : ℕ) (hn : G.natDegree ≤ n) :
    gf a G n = ∑ k ∈ range (G.natDegree + 1), G.coeff k * a (n - k) := by
  rw [gf_eq a G n n (by omega),
    Collatz.L805.coeff_mul_range' G _ G.natDegree n le_rfl hn]
  apply sum_congr rfl
  intro k hk
  rw [mem_range] at hk
  rw [F_coeff' a n _ (by omega)]

lemma exists_first_failure (a : ℕ → ℤ) (G : ℤ[X]) (e m : ℕ) (ha : ∀ j, a j = 1 ∨ a j = -1)
    (hnp : ¬ EventuallyPeriodic a) (hdeg : G.natDegree = e) (h0 : G.coeff 0 ≠ 0)
    (hz : ∀ n, e + 1 ≤ n → n ≤ m + 1 → gf a G n = 0) :
    ∃ n, m + 2 ≤ n ∧ gf a G n ≠ 0 := by
  by_contra hcon
  push Not at hcon
  have hzero : ∀ n, e + 1 ≤ n → gf a G n = 0 := by
    intro n hn
    by_cases h : n ≤ m + 1
    · exact hz n hn h
    · exact hcon n (by omega)
  -- the recurrence determines each letter from the previous `e` letters
  have hdet : ∀ N N', e + 1 ≤ N → e + 1 ≤ N' → (∀ k, 1 ≤ k → k ≤ e → a (N - k) = a (N' - k)) →
      a N = a N' := by
    intro N N' hN hN' hk
    have e1 := hzero N hN
    have e2 := hzero N' hN'
    rw [gf_sum a G N (by omega), hdeg, sum_range_succ'] at e1
    rw [gf_sum a G N' (by omega), hdeg, sum_range_succ'] at e2
    have e3 : ∑ k ∈ range e, G.coeff (k + 1) * a (N - (k + 1)) =
        ∑ k ∈ range e, G.coeff (k + 1) * a (N' - (k + 1)) := by
      apply sum_congr rfl; intro k hk'; rw [mem_range] at hk'
      rw [hk (k + 1) (by omega) (by omega)]
    rw [e3] at e1
    simp only [Nat.sub_zero] at e1 e2
    have e4 : G.coeff 0 * a N = G.coeff 0 * a N' := by linarith
    exact mul_left_cancel₀ h0 e4
  obtain ⟨x, y, hxy, hS⟩ := Finite.exists_ne_map_eq_of_infinite
    (fun n : ℕ => fun i : Fin e => decide (a (n + 1 + i) = 1))
  have key : ∀ i P : ℕ, 1 ≤ P → (∀ k, k < e → a (i + 1 + k) = a (i + 1 + P + k)) →
      ∃ N P : ℕ, 1 ≤ P ∧ ∀ n, N ≤ n → a (n + P) = a n := by
    intro i P hP hst
    refine ⟨i + 1, P, hP, ?_⟩
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
    intro hn
    by_cases hne : n < i + 1 + e
    · have := hst (n - (i + 1)) (by omega)
      rw [show i + 1 + (n - (i + 1)) = n by omega,
        show i + 1 + P + (n - (i + 1)) = n + P by omega] at this
      exact this.symm
    · have := hdet (n + P) n (by omega) (by omega) (fun k hk1 hk2 => by
        rw [show n + P - k = (n - k) + P by omega]
        exact ih (n - k) (by omega) (by omega))
      exact this
  apply hnp
  rcases lt_or_gt_of_ne hxy with hlt | hlt
  · refine key x (y - x) (by omega) (fun k hk => ?_)
    have := congrFun hS ⟨k, hk⟩
    simp only [decide_eq_decide] at this
    rw [show x + 1 + (y - x) + k = y + 1 + k by omega]
    rcases ha (x + 1 + k) with h1 | h1 <;> rcases ha (y + 1 + k) with h2 | h2 <;>
      simp_all
  · refine key y (x - y) (by omega) (fun k hk => ?_)
    have := congrFun hS ⟨k, hk⟩
    simp only [decide_eq_decide] at this
    rw [show y + 1 + (x - y) + k = x + 1 + k by omega]
    rcases ha (y + 1 + k) with h1 | h1 <;> rcases ha (x + 1 + k) with h2 | h2 <;>
      simp_all

lemma abs_coeff_mul_leQ (G : ℤ[X]) (R : ℚ[X]) (B : ℚ) (hR : ∀ y, |R.coeff y| ≤ B) (m : ℕ) :
    |(G.map (Int.castRingHom ℚ) * R).coeff m| ≤ (W G : ℚ) * B := by
  have hB : 0 ≤ B := le_trans (abs_nonneg _) (hR 0)
  rw [Collatz.L805.coeff_mul_range]
  calc |∑ k ∈ range (m + 1), (G.map (Int.castRingHom ℚ)).coeff k * R.coeff (m - k)|
      ≤ ∑ k ∈ range (m + 1), |(G.map (Int.castRingHom ℚ)).coeff k * R.coeff (m - k)| :=
        abs_sum_le_sum_abs _ _
    _ ≤ ∑ k ∈ range (m + 1), |(G.coeff k : ℚ)| * B := by
        apply sum_le_sum; intro k _; rw [abs_mul, coeff_map, eq_intCast]
        exact mul_le_mul_of_nonneg_left (hR _) (abs_nonneg _)
    _ = (∑ k ∈ range (m + 1), |(G.coeff k : ℚ)|) * B := by rw [sum_mul]
    _ ≤ (W G : ℚ) * B := by
        apply mul_le_mul_of_nonneg_right _ hB
        have hW : (W G : ℚ) = ∑ k ∈ range (G.natDegree + 1), |(G.coeff k : ℚ)| := by
          unfold W; push_cast; rfl
        rw [hW]
        calc ∑ k ∈ range (m + 1), |(G.coeff k : ℚ)|
            ≤ ∑ k ∈ range (m + 1 + (G.natDegree + 1)), |(G.coeff k : ℚ)| :=
              sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega))
                (fun _ _ _ => abs_nonneg _)
          _ = ∑ k ∈ range (G.natDegree + 1), |(G.coeff k : ℚ)| := by
              symm; apply sum_subset (range_subset_range.mpr (by omega))
              intro x hx hx'; simp only [mem_range] at hx hx'
              rw [coeff_eq_zero_of_natDegree_lt (by omega)]; simp

lemma vq_bound (r : ℕ) (hr : 1 ≤ r) (c : ℚ) (_hc : 0 ≤ c) (zd v b : ℕ → ℚ)
    (hrow : ∀ i, i < r → ∑ j ∈ range (i + 1), zd (i - j) * v j = zd 0 ^ r * b i)
    (hb : ∀ i, i < r → |b i| ≤ 1) (hδ : 0 < |zd 0|)
    (HB : ∀ i, i < r →
      |zd 0| ^ i + ∑ j ∈ range i, |zd (i - j)| * |zd 0| ^ (i - 1 - j) * c ^ j ≤ c ^ i) :
    ∀ i, i < r → |zd 0| ^ i * |v i| ≤ |zd 0| ^ (r - 1) * c ^ i := by
  intro i
  induction i using Nat.strong_induction_on with
  | _ i ih =>
  intro hi
  have e1 := hrow i hi
  rw [sum_range_succ, Nat.sub_self] at e1
  have habs : |zd 0| * |v i| ≤ |zd 0| ^ r + ∑ j ∈ range i, |zd (i - j)| * |v j| := by
    have h2 : zd 0 * v i = zd 0 ^ r * b i - ∑ j ∈ range i, zd (i - j) * v j := by linarith
    calc |zd 0| * |v i| = |zd 0 * v i| := (abs_mul _ _).symm
      _ = |zd 0 ^ r * b i - ∑ j ∈ range i, zd (i - j) * v j| := by rw [h2]
      _ ≤ |zd 0 ^ r * b i| + |∑ j ∈ range i, zd (i - j) * v j| := abs_sub _ _
      _ ≤ |zd 0| ^ r + ∑ j ∈ range i, |zd (i - j)| * |v j| := by
        apply add_le_add
        · rw [abs_mul, abs_pow]
          calc |zd 0| ^ r * |b i| ≤ |zd 0| ^ r * 1 :=
                mul_le_mul_of_nonneg_left (hb i hi) (by positivity)
            _ = _ := mul_one _
        · calc _ ≤ ∑ j ∈ range i, |zd (i - j) * v j| := abs_sum_le_sum_abs _ _
            _ = _ := by simp only [abs_mul]
  have hterm : ∀ j ∈ range i, |zd (i - j)| * (|zd 0| ^ i * |v j|) ≤
      |zd 0| ^ r * (|zd (i - j)| * |zd 0| ^ (i - 1 - j) * c ^ j) := by
    intro j hj
    rw [mem_range] at hj
    have hih := ih j hj (by omega)
    have hp : |zd 0| ^ i = |zd 0| ^ (i - j) * |zd 0| ^ j := by
      rw [← pow_add]; congr 1; omega
    have hp2 : |zd 0| ^ (i - j) * |zd 0| ^ (r - 1) = |zd 0| ^ r * |zd 0| ^ (i - 1 - j) := by
      rw [← pow_add, ← pow_add]; congr 1; omega
    calc |zd (i - j)| * (|zd 0| ^ i * |v j|)
        = |zd (i - j)| * |zd 0| ^ (i - j) * (|zd 0| ^ j * |v j|) := by rw [hp]; ring
      _ ≤ |zd (i - j)| * |zd 0| ^ (i - j) * (|zd 0| ^ (r - 1) * c ^ j) :=
          mul_le_mul_of_nonneg_left hih (by positivity)
      _ = |zd (i - j)| * (|zd 0| ^ (i - j) * |zd 0| ^ (r - 1)) * c ^ j := by ring
      _ = |zd 0| ^ r * (|zd (i - j)| * |zd 0| ^ (i - 1 - j) * c ^ j) := by rw [hp2]; ring
  have hr' : |zd 0| ^ r = |zd 0| * |zd 0| ^ (r - 1) := by
    rw [← pow_succ']; congr 1; omega
  have hmain : |zd 0| * (|zd 0| ^ i * |v i|) ≤ |zd 0| * (|zd 0| ^ (r - 1) * c ^ i) := by
    calc |zd 0| * (|zd 0| ^ i * |v i|) = |zd 0| ^ i * (|zd 0| * |v i|) := by ring
      _ ≤ |zd 0| ^ i * (|zd 0| ^ r + ∑ j ∈ range i, |zd (i - j)| * |v j|) :=
          mul_le_mul_of_nonneg_left habs (by positivity)
      _ = |zd 0| ^ r * |zd 0| ^ i + ∑ j ∈ range i, |zd (i - j)| * (|zd 0| ^ i * |v j|) := by
          rw [mul_add, mul_sum]
          congr 1
          · ring
          · apply sum_congr rfl; intro j _; ring
      _ ≤ |zd 0| ^ r * |zd 0| ^ i +
            ∑ j ∈ range i, |zd 0| ^ r * (|zd (i - j)| * |zd 0| ^ (i - 1 - j) * c ^ j) :=
          add_le_add_right (sum_le_sum hterm) _
      _ = |zd 0| ^ r * (|zd 0| ^ i + ∑ j ∈ range i, |zd (i - j)| * |zd 0| ^ (i - 1 - j) * c ^ j) := by
          rw [mul_add, mul_sum]
      _ ≤ |zd 0| ^ r * c ^ i := mul_le_mul_of_nonneg_left (HB i hi) (by positivity)
      _ = |zd 0| * (|zd 0| ^ (r - 1) * c ^ i) := by rw [hr']; ring
  exact le_of_mul_le_mul_left hmain hδ

/-- The coefficients `v_j` of `v = adj(D) h`, extended by zero. -/
noncomputable def vv (a : ℕ → ℤ) (r : ℕ) (G : ℤ[X]) (N : ℕ) : ℕ → ℚ := fun n =>
  if h : n < r then ((Dmat (dq a G N) r).adjugate.mulVec
    (((Mr a r).map (Int.cast : ℤ → ℚ)).mulVec (Pi.single 0 1))) ⟨n, h⟩ else 0

lemma Q_eq (a : ℕ → ℤ) (r : ℕ) (G : ℤ[X]) (N s : ℕ) :
    Q a r G N s = C (2 * dq a G N 0 ^ r) - X ^ s * G.map (Int.castRingHom ℚ) *
      ∑ j ∈ range r, C (vv a r G N j) * X ^ j := by
  unfold Q
  congr 2
  rw [← Fin.sum_univ_eq_sum_range (fun j => C (vv a r G N j) * X ^ j) r]
  apply sum_congr rfl
  intro j _
  simp [vv, j.isLt]

lemma vv_row (a : ℕ → ℤ) (r : ℕ) (G : ℤ[X]) (N i : ℕ) (hi : i < r) :
    ∑ j ∈ range (i + 1), dq a G N (i - j) * vv a r G N j =
      dq a G N 0 ^ r * ((a (2 * r + 1 + i) : ℤ) : ℚ) := by
  have hdet : (Dmat (dq a G N) r).det = dq a G N 0 ^ r := by
    rw [Matrix.det_of_isLowerTriangular]
    · simp [Dmat]
    · intro i j hij
      have h' : i < j := by simpa using hij
      have h'' : ¬ ((j : ℕ) ≤ i) := by have := Fin.lt_def.mp h'; omega
      simp [Dmat, show ¬ j ≤ i from fun h => h'' (Fin.le_def.mp h)]
  obtain ⟨hh, hhd⟩ : ∃ hh : Fin r → ℚ, hh = fun i : Fin r => ((a (2 * r + 1 + (i : ℕ)) : ℤ) : ℚ) :=
    ⟨_, rfl⟩
  have hhq : ((Mr a r).map (Int.cast : ℤ → ℚ)).mulVec (Pi.single 0 1) = hh := by
    rw [hhd]; ext i; simp [Mr]
  obtain ⟨v, hv⟩ : ∃ v : Fin r → ℚ, v = (Dmat (dq a G N) r).adjugate.mulVec hh := ⟨_, rfl⟩
  have hvv : ∀ j : Fin r, vv a r G N j = v j := by
    intro j; simp [vv, j.isLt, hv, hhq]
  have hDv : (Dmat (dq a G N) r).mulVec v = dq a G N 0 ^ r • hh := by
    rw [hv, Matrix.mulVec_mulVec, Matrix.mul_adjugate, hdet, Matrix.smul_mulVec,
      Matrix.one_mulVec]
  have := congrFun hDv ⟨i, hi⟩
  simp only [Matrix.mulVec, dotProduct, Dmat, Matrix.of_apply, Pi.smul_apply, smul_eq_mul,
    hhd, ← hvv] at this
  rw [← this, Fin.sum_univ_eq_sum_range
    (fun j => (if j ≤ i then dq a G N (i - j) else 0) * vv a r G N j) r]
  symm
  rw [show ∑ j ∈ range (i + 1), dq a G N (i - j) * vv a r G N j =
    ∑ j ∈ range (i + 1), (if j ≤ i then dq a G N (i - j) else 0) * vv a r G N j from
      sum_congr rfl (fun j hj => by rw [mem_range] at hj; simp [Nat.lt_succ_iff.mp hj])]
  symm
  apply sum_subset (range_subset_range.mpr (by omega))
  intro j hj hj'; simp only [mem_range] at hj hj'; simp [show ¬ j ≤ i by omega]

lemma Qcoef_le (a : ℕ → ℤ) (r : ℕ) (G : ℤ[X]) (N s : ℕ) (B : ℚ)
    (hv : ∀ n, |vv a r G N n| ≤ B) (k : ℕ) :
    |(Q a r G N s).coeff k| ≤ 2 * |dq a G N 0| ^ r + (W G : ℚ) * B := by
  have hB : 0 ≤ B := le_trans (abs_nonneg _) (hv 0)
  have hW0 : (0 : ℚ) ≤ W G := by
    have : 0 ≤ W G := sum_nonneg (fun _ _ => abs_nonneg _)
    exact_mod_cast this
  have hVc : ∀ y, (∑ j ∈ range r, C (vv a r G N j) * X ^ j).coeff y = vv a r G N y := by
    intro y
    rw [finsetSum_coeff]
    simp only [coeff_C_mul_X_pow]
    rw [sum_ite_eq]
    split_ifs with h
    · rfl
    · simp [vv, show ¬ y < r by simpa using h]
  rw [Q_eq, mul_assoc, coeff_sub]
  refine (abs_sub _ _).trans (add_le_add ?_ ?_)
  · rw [coeff_C]; split_ifs
    · simp [abs_mul, abs_pow]
    · simp only [abs_zero]; positivity
  · rw [coeff_X_pow_mul']; split_ifs
    · exact abs_coeff_mul_leQ G _ B (fun y => by rw [hVc]; exact hv y) _
    · rw [abs_zero]; exact mul_nonneg hW0 hB

lemma Qcoef_bound_B (a : ℕ → ℤ) (r : ℕ) (G : ℤ[X]) (N s : ℕ) (ha : ∀ j, a j = 1 ∨ a j = -1)
    (hr : 1 ≤ r) (hd0 : dq a G N 0 ≠ 0) (hd16 : |dq a G N 0| ≤ 16)
    (HB : ∀ i, i < r → |dq a G N 0| ^ i +
      ∑ j ∈ range i, |dq a G N (i - j)| * |dq a G N 0| ^ (i - 1 - j) * 16 ^ j ≤ 16 ^ i) (k : ℕ) :
    |(Q a r G N s).coeff k| ≤ 2 * |dq a G N 0| ^ r + (W G : ℚ) * 16 ^ (r - 1) := by
  have hδ : 0 < |dq a G N 0| := abs_pos.mpr hd0
  apply Qcoef_le a r G N s
  intro n
  by_cases hn : n < r
  · have h1 := vq_bound r hr 16 (by norm_num) (dq a G N) (vv a r G N)
      (fun i => ((a (2 * r + 1 + i) : ℤ) : ℚ)) (fun i hi => vv_row a r G N i hi)
      (fun i hi => by rcases ha (2 * r + 1 + i) with h' | h' <;> simp [h']) hδ HB n hn
    have h2 : |dq a G N 0| ^ (r - 1) * 16 ^ n ≤ |dq a G N 0| ^ n * 16 ^ (r - 1) := by
      rw [show r - 1 = n + (r - 1 - n) by omega, pow_add, pow_add]
      have := pow_le_pow_left₀ (abs_nonneg (dq a G N 0)) hd16 (r - 1 - n)
      calc |dq a G N 0| ^ n * |dq a G N 0| ^ (r - 1 - n) * 16 ^ n
          = (|dq a G N 0| ^ n * 16 ^ n) * |dq a G N 0| ^ (r - 1 - n) := by ring
        _ ≤ (|dq a G N 0| ^ n * 16 ^ n) * 16 ^ (r - 1 - n) :=
          mul_le_mul_of_nonneg_left this (by positivity)
        _ = |dq a G N 0| ^ n * (16 ^ n * 16 ^ (r - 1 - n)) := by ring
    exact le_of_mul_le_mul_left (h1.trans h2) (pow_pos hδ n)
  · simp [vv, hn]

lemma Qcoef_bound_A (a : ℕ → ℤ) (r : ℕ) (G : ℤ[X]) (N s : ℕ) (ha : ∀ j, a j = 1 ∨ a j = -1)
    (hr : 1 ≤ r) (hd0 : dq a G N 0 ≠ 0) (k : ℕ) :
    |(Q a r G N s).coeff k| ≤ 2 * (W G : ℚ) ^ r := by
  have hδ : 0 < |dq a G N 0| := abs_pos.mpr hd0
  have hW0 : (0 : ℚ) ≤ W G := by
    have : 0 ≤ W G := sum_nonneg (fun _ _ => abs_nonneg _)
    exact_mod_cast this
  have hdk : ∀ i, |dq a G N i| ≤ (W G : ℚ) / 2 := by
    intro i
    unfold dq
    rw [abs_div, abs_two]
    have := abs_gf_le a G ha (N + i)
    have h2 : |((gf a G (N + i) : ℤ) : ℚ)| ≤ (W G : ℚ) := by exact_mod_cast this
    linarith
  have hc0 : 0 ≤ |dq a G N 0| + (W G : ℚ) / 2 := by positivity
  have hcW : |dq a G N 0| + (W G : ℚ) / 2 ≤ W G := by linarith [hdk 0]
  have HB : ∀ i, i < r → |dq a G N 0| ^ i +
      ∑ j ∈ range i, |dq a G N (i - j)| * |dq a G N 0| ^ (i - 1 - j) *
        (|dq a G N 0| + (W G : ℚ) / 2) ^ j ≤ (|dq a G N 0| + (W G : ℚ) / 2) ^ i := by
    intro i _
    have hgeom := geom_sum₂_mul (|dq a G N 0| + (W G : ℚ) / 2) (|dq a G N 0|) i
    rw [add_sub_cancel_left] at hgeom
    have hle : ∑ j ∈ range i, |dq a G N (i - j)| * |dq a G N 0| ^ (i - 1 - j) *
        (|dq a G N 0| + (W G : ℚ) / 2) ^ j ≤
        ∑ j ∈ range i, ((W G : ℚ) / 2) * (|dq a G N 0| ^ (i - 1 - j) *
        (|dq a G N 0| + (W G : ℚ) / 2) ^ j) := by
      apply sum_le_sum; intro j _
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (hdk _) (by positivity))
        (by positivity)
    have hs : ∑ j ∈ range i, ((W G : ℚ) / 2) * (|dq a G N 0| ^ (i - 1 - j) *
        (|dq a G N 0| + (W G : ℚ) / 2) ^ j) =
        (|dq a G N 0| + (W G : ℚ) / 2) ^ i - |dq a G N 0| ^ i := by
      rw [← hgeom, sum_mul]
      apply sum_congr rfl; intro j _; ring
    linarith
  have hd1 : |dq a G N 0| ≤ W G := by linarith [hdk 0]
  have hvb : ∀ n, |vv a r G N n| ≤ (W G : ℚ) ^ (r - 1) := by
    intro n
    by_cases hn : n < r
    · have h1 := vq_bound r hr _ hc0 (dq a G N) (vv a r G N)
        (fun i => ((a (2 * r + 1 + i) : ℤ) : ℚ)) (fun i hi => vv_row a r G N i hi)
        (fun i hi => by rcases ha (2 * r + 1 + i) with h' | h' <;> simp [h']) hδ HB n hn
      have h2 : |dq a G N 0| ^ (r - 1) * (|dq a G N 0| + (W G : ℚ) / 2) ^ n ≤
          |dq a G N 0| ^ n * (W G : ℚ) ^ (r - 1) := by
        rw [show r - 1 = n + (r - 1 - n) by omega, pow_add, pow_add]
        have e1 := pow_le_pow_left₀ (abs_nonneg (dq a G N 0)) hd1 (r - 1 - n)
        have e2 := pow_le_pow_left₀ hc0 hcW n
        calc |dq a G N 0| ^ n * |dq a G N 0| ^ (r - 1 - n) *
              (|dq a G N 0| + (W G : ℚ) / 2) ^ n
            ≤ |dq a G N 0| ^ n * (W G : ℚ) ^ (r - 1 - n) * (W G : ℚ) ^ n := by
              apply mul_le_mul (mul_le_mul_of_nonneg_left e1 (by positivity)) e2 (by positivity)
                (by positivity)
          _ = |dq a G N 0| ^ n * ((W G : ℚ) ^ n * (W G : ℚ) ^ (r - 1 - n)) := by ring
      exact le_of_mul_le_mul_left (h1.trans h2) (pow_pos hδ n)
    · simp [vv, hn]; positivity
  refine (Qcoef_le a r G N s _ hvb k).trans ?_
  have h3 : |dq a G N 0| ^ r ≤ (W G : ℚ) / 2 * (W G : ℚ) ^ (r - 1) := by
    obtain ⟨t, rfl⟩ : ∃ t, r = t + 1 := ⟨r - 1, by omega⟩
    simp only [Nat.add_sub_cancel]
    rw [pow_succ]
    calc |dq a G N 0| ^ t * |dq a G N 0| ≤ (W G : ℚ) ^ t * ((W G : ℚ) / 2) :=
          mul_le_mul (pow_le_pow_left₀ (abs_nonneg _) hd1 t) (hdk 0) (abs_nonneg _)
            (by positivity)
      _ = (W G : ℚ) / 2 * (W G : ℚ) ^ t := by ring
  have h4 : (W G : ℚ) * (W G : ℚ) ^ (r - 1) = (W G : ℚ) ^ r := by
    rw [← pow_succ']; congr 1; omega
  linarith

lemma sum_Icc_reflect (f : ℕ → ℚ) (i : ℕ) :
    ∑ j ∈ Icc 1 i, f j = ∑ j ∈ range i, f (i - j) := by
  rw [show Icc 1 i = Ico 1 (i + 1) by ext x; simp only [mem_Icc, mem_Ico]; omega,
    Finset.sum_Ico_eq_sum_range, Nat.add_sub_cancel, ← Finset.sum_range_reflect]
  apply sum_congr rfl
  intro j hj
  rw [mem_range] at hj
  congr 1
  omega

lemma not_dvd_gf (p : ℕ) (a : ℕ → ℤ) (G : ℤ[X]) (e m N : ℕ) (ha : ∀ j, a j = 1 ∨ a j = -1)
    (hS : Setting p a G e m N) : ¬ (p : ℤ) ∣ gf a G N := by
  obtain ⟨⟨hdeg, he2, hp0, hG1, hm, hLg, hz⟩, ⟨hN1, hNne, hNv⟩, hAdm⟩ := hS
  have hev := gf_even a G ha hG1 N (by omega)
  have hab := abs_gf_le a G ha N
  have hpos : 0 < |gf a G N| := abs_pos.mpr hNne
  obtain ⟨z, hz2⟩ := hev
  rcases hAdm with ⟨rfl, hW | hB⟩ | ⟨rfl, hW⟩
  · intro h
    have := Int.le_of_dvd hpos ((dvd_abs _ _).mpr h)
    omega
  · obtain ⟨-, hB1, hB16, -, -⟩ := hB
    have hd : dq a G N 0 = (z : ℚ) := by
      unfold dq; rw [Nat.add_zero, hz2]; push_cast; ring
    rw [hd] at hB1 hB16
    have h1 : 1 ≤ |z| := by exact_mod_cast hB1
    have h2 : |z| ≤ 16 := by exact_mod_cast hB16
    intro h
    rw [hz2] at h
    rw [abs_le] at h2
    rw [le_abs'] at h1
    push_cast at h
    omega
  · intro h
    rw [hz2] at h hab hpos
    have h3 := abs_le.mp (hab.trans hW)
    have h4 := abs_pos.mp hpos
    push_cast at h
    omega

lemma conclusion (p : ℕ) (a : ℕ → ℤ) (G : ℤ[X]) (e m N : ℕ) (hp : p = 23 ∨ p = 5)
    (ha : ∀ j, a j = 1 ∨ a j = -1) (hS : Setting p a G e m N) : Conclusion p a G N := by
  have hpN := not_dvd_gf p a G e m N ha hS
  obtain ⟨⟨hdeg, he2, hp0, hG1, hm, hLg, hz⟩, ⟨hN1, hNne, hNv⟩, hAdm⟩ := hS
  obtain ⟨r, hr⟩ : ∃ r, r = N / 2 := ⟨_, rfl⟩
  unfold Conclusion
  rw [← hr]
  have hre : e ≤ r := by omega
  have hNr : N ≤ 2 * r + 1 := by omega
  have hrN : 2 * r ≤ N := by omega
  have hzero : ∀ j, e + 1 ≤ j → j < N → gf a G j = 0 := by
    intro j h1 h2
    by_cases h : j ≤ m + 1
    · exact hz j h1 h
    · exact hNv j (by omega) h2
  have hdq : ∀ i, i < r → Collatz.L805.dq a r G N i = dq a G N i := by
    intro i hi
    unfold Collatz.L805.dq dq
    rw [gf_eq a G r (N + i) (by omega)]
  have hd0 : dq a G N 0 ≠ 0 := by
    unfold dq
    rw [Nat.add_zero]
    have : ((gf a G N : ℤ) : ℚ) ≠ 0 := by exact_mod_cast hNne
    positivity
  have hr0 : 0 < r := by omega
  have hd00 : Collatz.L805.dq a r G N 0 = dq a G N 0 := hdq 0 hr0
  have hHB : BudgetB a G N → ∀ i, i < r → |dq a G N 0| ^ i +
      ∑ j ∈ range i, |dq a G N (i - j)| * |dq a G N 0| ^ (i - 1 - j) * 16 ^ j ≤ 16 ^ i := by
    intro hB i hi
    obtain ⟨-, -, -, -, hsum⟩ := hB
    rw [← hr] at hsum
    rcases Nat.eq_zero_or_pos i with rfl | hi1
    · simp
    have hs := hsum i hi1 hi
    rw [sum_Icc_reflect (fun j => |dq a G N j| * |dq a G N 0| ^ (j - 1) * 16 ^ (i - j))] at hs
    have heq : ∑ j ∈ range i, |dq a G N (i - j)| * |dq a G N 0| ^ (i - j - 1) *
        16 ^ (i - (i - j)) =
        ∑ j ∈ range i, |dq a G N (i - j)| * |dq a G N 0| ^ (i - 1 - j) * 16 ^ j := by
      apply sum_congr rfl
      intro j hj
      rw [mem_range] at hj
      rw [show i - j - 1 = i - 1 - j by omega, show i - (i - j) = j by omega]
    linarith
  -- reduction to the long-prefix selector L805
  have hbudget : Collatz.L805.Budget a r G N := by
    rcases hAdm with ⟨-, hW | hB⟩ | ⟨-, hW⟩
    · exact Or.inl hW
    · right
      have hB2 := hB
      obtain ⟨h4, h1, h16, hW2, -⟩ := hB2
      rw [← hr] at h4 hW2
      refine ⟨h4, ?_, ?_, hW2, ?_⟩
      · rw [hd00]; exact h1
      · rw [hd00]; exact h16
      · intro i hi1 hi
        have hs := hHB hB i hi
        rw [Collatz.L805.T_closed, hd00]
        have hs' : ∑ j ∈ range i, |dq a G N (i - j)| * |dq a G N 0| ^ (i - 1 - j) * 16 ^ j ≤
            (16 : ℚ) ^ i - |dq a G N 0| ^ i := by linarith
        refine le_trans (le_of_eq ?_) hs'
        apply sum_congr rfl
        intro j hj
        rw [mem_range] at hj
        rw [hdq (i - j) (by omega)]
    · exact Or.inl (le_trans (show Collatz.L805.W G ≤ 8 from hW) (by norm_num))
  have hval : ∀ j, e - 1 + 2 ≤ j → j < N → (G * Collatz.L805.F a r).coeff j = 0 := by
    intro j h1 h2
    rw [← gf_eq a G r j (by omega)]
    exact hzero j (by omega) h2
  have hpN' : ¬ (p : ℤ) ∣ (G * Collatz.L805.F a r).coeff N := by
    rw [← gf_eq a G r N (by omega)]; exact hpN
  obtain ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14⟩ :=
    Collatz.L805.claim p N (e - 1) r (2 * r + 1 - N) a G hp.symm (by omega) (by omega) hr
      (fun j _ => ha j) (by omega) (by omega) hG1 hp0 hval hpN' rfl hbudget
  have hD : Collatz.L805.Dmat (Collatz.L805.dq a r G N) r = Dmat (dq a G N) r := by
    ext i j
    have := i.isLt
    simp only [Collatz.L805.Dmat, Dmat, Matrix.of_apply]
    split_ifs
    · exact hdq _ (by omega)
    · rfl
  have hQ : Collatz.L805.Q a r G N (2 * r + 1 - N) = Q a r G N (2 * r + 1 - N) := by
    unfold Collatz.L805.Q Q
    rw [hD, hd00]
    rfl
  rw [hQ] at c3 c4 c5 c6 c7 c8
  rw [hd00] at c7
  have hr1 : 1 ≤ r := hr0
  refine ⟨?_, fun i hi => ?_, ?_, lt_of_le_of_lt c9 (lt_of_lt_of_le c10 c11), c12, c13, c14,
    c3, c4, c5, c7, c8, c6, ?_, ?_⟩
  · intro i j
    have hi := i.isLt
    have hj := j.isLt
    simp only [Dmat, Matrix.of_apply]
    split_ifs with hji
    · unfold dq
      rw [show N + (i : ℕ) - j = N + (i - j) by omega]
    · rw [hzero (N + i - j) (by omega) (by omega)]
      simp
  · obtain ⟨z, hz'⟩ := c1 i hi
    exact ⟨z, by rw [← hdq i hi]; exact hz'⟩
  · obtain ⟨z, hz', hz''⟩ := c2
    exact ⟨z, by rw [← hd00]; exact hz', hz''⟩
  · intro hW k
    refine ⟨Qcoef_bound_A a r G N _ ha hr1 hd0 k, ?_⟩
    have hW0 : (0 : ℚ) ≤ W G := by
      have : 0 ≤ W G := sum_nonneg (fun _ _ => abs_nonneg _)
      exact_mod_cast this
    have hW16 : (W G : ℚ) ≤ 16 := by exact_mod_cast hW
    calc 2 * (W G : ℚ) ^ r ≤ 2 * 16 ^ r := by
          have := pow_le_pow_left₀ hW0 hW16 r
          linarith
      _ = 2 ^ (4 * r + 1) := by
          rw [pow_succ, pow_mul]; norm_num; ring
  · intro hB k
    have hd16 : |dq a G N 0| ≤ 16 := hB.2.2.1
    exact Qcoef_bound_B a r G N _ ha hr1 hd0 hd16 (hHB hB) k

lemma level_of_conclusion (p : ℕ) (a : ℕ → ℤ) (G : ℤ[X]) (N : ℕ) (hN : 2 ≤ N)
    (hC : Conclusion p a G N) : Level p a (N / 2) := by
  obtain ⟨-, -, -, c4, c5, c6, c7, c8, c9, c10, -, c12, c13, -, -⟩ := hC
  refine ⟨⟨N - 1, by omega, ?_, ?_⟩, c6, c7, _, c8, c9, c10, c12, c13⟩
  · rw [show N - 1 - 1 = N - 2 by omega]; exact c4
  · rw [← c5, show N - 2 + 1 = N - 1 by omega]

theorem claim : statement := by
  refine ⟨fun p a G e m N hp ha hS => conclusion p a G e m N hp ha hS, ?_, ?_⟩
  · intro p a G e m hp ha hnp hI
    obtain ⟨hdeg, he2, hp0, hG1, hm, hLg, hz⟩ := hI
    have h0 : G.coeff 0 ≠ 0 := fun h => hp0 (by rw [h]; exact dvd_zero _)
    classical
    have hex := exists_first_failure a G e m ha hnp hdeg h0 hz
    refine ⟨Nat.find hex, (Nat.find_spec hex).1, (Nat.find_spec hex).2, ?_⟩
    intro n hn1 hn2
    by_contra hne
    exact Nat.find_min hex hn2 ⟨hn1, hne⟩
  · intro p a hp ha hnp hH
    have key : ∀ R : ℕ, ∃ r, R ≤ r ∧ Level p a r := by
      intro R
      obtain ⟨m, hm, G, e, N, hS⟩ := hH (2 * R)
      have hN1 : m + 2 ≤ N := hS.2.1.1
      exact ⟨N / 2, by omega, level_of_conclusion p a G N (by omega)
        (conclusion p a G e m N hp ha hS)⟩
    refine ⟨key, ?_⟩
    rintro ⟨R₀, hR₀⟩ R
    obtain ⟨r, hr, hL⟩ := key (max R R₀)
    exact ⟨r, (le_max_left _ _).trans hr, hL, hR₀ r ((le_max_right _ _).trans hr)⟩

end Collatz.L804
