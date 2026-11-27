/-
Collatz/G1Tower/L763_SingleDefectWindowExit/Proof.lean -- proof of
claim L763.

Wiki claim: wiki/theory/g1_tower/L763_single_defect_window_exit (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Phase counts: `cnt w s n` counts the ones of `w` on `[s, s + n)`
  (`cnt_add`, `cnt_le`); for a `p`-periodic `w` the count over one period
  is phase-independent (`cnt_shift`), so the periodic coefficients
  `pe w s i = 2^(cnt w s i)` satisfy `e_(i+p) = 2^h e_i` (`pe_per`), with
  `e_i ≤ e_(i+1) ≤ 2 e_i` (`pe_le_succ`, `pe_succ_le`) and `e_i ≤ 2^i`.
* The selected segment: where the choices agree with `w`, the
  normalized coefficients are `c_(t+i)/c_t = e_i` (`coef_seg`,
  `coef_ratio`).
* The row: `A = ∑_(i<p) e_i z^i` (`rowA`, `rowA_coeff`, `rowA_degree`)
  and `B = 1 - 2^h z^p` (`rowB_coeff`, `rowB_natDegree`). The
  coefficient identity `pe_identity` gives both `(∑ e_i z^i) B = A` in
  `ℚ⟦z⟧`, hence the series agreement (`series_coeff`), and the order-K
  contact (`contact`); the height bound is `height`.
* Display (1): the finite telescoping bounds `sum_lower` and
  `sum_upper` give `B(q) ≤ A(q)(1-q)` and `A(q)(1-2q) ≤ B(q)`
  (`aeval_bounds`), with `B(q) > 1/2` (`aeval_B_gt`); `xi_bounds` is
  `-2 < xi < -1`.
* Display (2): `depth_le`, `2^d ≤ B_y |y + 1|` for `v_2(y+1) = d`;
  with `B_y ≤ 2^d` and `|xi + 1| < 1` it gives `xi ≠ y`. `homog_eq`
  and `cleared_eq` identify the cleared form with
  `B_y D^(p+1) B(q) (y - xi)`.
* Display (3): `normN_rowB` is `N(B) = 1 + 2^(h-p) ≤ 2`, and
  `eta_gt` is `eta > 2^(K-3)`.
* `row_holds` assembles one selected segment; `claim` splits at the
  changed bit and keeps the longer side, the left one on a tie.
-/
import Collatz.G1Tower.L763_SingleDefectWindowExit.Statement

namespace Collatz.L763

open Polynomial

/-! Phase counts and the periodic coefficients -/

/-- The number of ones of `w` on `[s, s + n)`. -/
def cnt (w : ℕ → Bool) (s : ℕ) : ℕ → ℕ
  | 0 => 0
  | n + 1 => cnt w s n + (w (s + n)).toNat

theorem cnt_add (w : ℕ → Bool) (s i : ℕ) :
    ∀ j, cnt w s (i + j) = cnt w s i + cnt w (s + i) j
  | 0 => rfl
  | j + 1 => by
    show cnt w s (i + j) + (w (s + (i + j))).toNat = _
    rw [cnt_add w s i j, cnt, Nat.add_assoc s i j]
    ring

theorem cnt_le (w : ℕ → Bool) (s : ℕ) : ∀ n, cnt w s n ≤ n
  | 0 => le_rfl
  | n + 1 => by
    have := cnt_le w s n
    have := Bool.toNat_le (w (s + n))
    simp only [cnt]
    omega

theorem cnt_shift {w : ℕ → Bool} {p : ℕ} (hw : ∀ i, w (i + p) = w i) (s : ℕ) :
    ∀ i, cnt w (s + i) p = cnt w s p
  | 0 => rfl
  | i + 1 => by
    have h1 := cnt_add w (s + i) 1 p
    have h2 := cnt_add w (s + i) p 1
    rw [Nat.add_comm 1 p, h2] at h1
    simp only [cnt, Nat.zero_add, Nat.add_zero, hw] at h1
    rw [← Nat.add_assoc, ← cnt_shift hw s i]
    omega

/-- The periodic coefficients `e_i = 2^(cnt w s i)`. -/
def pe (w : ℕ → Bool) (s i : ℕ) : ℕ := 2 ^ cnt w s i

theorem pe_zero (w : ℕ → Bool) (s : ℕ) : pe w s 0 = 1 := rfl

theorem pe_succ (w : ℕ → Bool) (s i : ℕ) :
    pe w s (i + 1) = 2 ^ (w (s + i)).toNat * pe w s i := by
  unfold pe
  rw [cnt, pow_add, Nat.mul_comm]

theorem pe_per {w : ℕ → Bool} {p : ℕ} (hw : ∀ i, w (i + p) = w i) (s i : ℕ) :
    pe w s (i + p) = 2 ^ cnt w s p * pe w s i := by
  unfold pe
  rw [cnt_add, cnt_shift hw, pow_add, Nat.mul_comm]

theorem pe_le_succ (w : ℕ → Bool) (s i : ℕ) : pe w s i ≤ pe w s (i + 1) := by
  rw [pe_succ]
  exact Nat.le_mul_of_pos_left _ (by positivity)

theorem pe_succ_le (w : ℕ → Bool) (s i : ℕ) : pe w s (i + 1) ≤ 2 * pe w s i := by
  rw [pe_succ]
  apply Nat.mul_le_mul_right
  have := Bool.toNat_le (w (s + i))
  calc 2 ^ (w (s + i)).toNat ≤ 2 ^ 1 := Nat.pow_le_pow_right (by norm_num) this
    _ = 2 := rfl

theorem pe_le (w : ℕ → Bool) (s i : ℕ) : pe w s i ≤ 2 ^ i :=
  Nat.pow_le_pow_right (by norm_num) (cnt_le w s i)

/-! The selected segment -/

theorem coef_pos (b : ℕ → Bool) : ∀ i, 0 < coef b i
  | 0 => Nat.one_pos
  | i + 1 => by
    simp only [coef]
    exact Nat.mul_pos (by positivity) (coef_pos b i)

theorem coef_seg {b w : ℕ → Bool} {t K : ℕ}
    (hag : ∀ k, t ≤ k → k + 1 < t + K → b k = w k) :
    ∀ i, i < K → coef b (t + i) = coef b t * pe w t i
  | 0, _ => by simp [pe_zero]
  | i + 1, hi => by
    rw [← Nat.add_assoc, coef, pe_succ, hag (t + i) (by omega) (by omega),
      coef_seg hag i (by omega)]
    ring

theorem coef_ratio {b w : ℕ → Bool} {t K : ℕ}
    (hag : ∀ k, t ≤ k → k + 1 < t + K → b k = w k) (i : ℕ) (hi : i < K) :
    (coef b (t + i) : ℚ) / coef b t = pe w t i := by
  have hc : (coef b t : ℚ) ≠ 0 := by exact_mod_cast (coef_pos b t).ne'
  rw [coef_seg hag i hi]
  push_cast
  field_simp

/-! The row -/

/-- `A = ∑_(i<p) e_i z^i`. -/
noncomputable def rowA (w : ℕ → Bool) (s p : ℕ) : ℤ[X] :=
  ∑ i ∈ Finset.range p, C (pe w s i : ℤ) * X ^ i

theorem rowA_coeff (w : ℕ → Bool) (s p j : ℕ) :
    (rowA w s p).coeff j = if j < p then (pe w s j : ℤ) else 0 := by
  simp [rowA]

theorem rowA_natDegree_le (w : ℕ → Bool) (s p : ℕ) : (rowA w s p).natDegree ≤ p := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro j hj
  rw [rowA_coeff, if_neg (by omega)]

theorem rowA_degree (w : ℕ → Bool) (s p : ℕ) (hp : 1 ≤ p) :
    (rowA w s p).degree = ((p - 1 : ℕ) : WithBot ℕ) := by
  apply degree_eq_of_le_of_coeff_ne_zero
  · rw [degree_le_iff_coeff_zero]
    intro m hm
    have : p - 1 < m := by exact_mod_cast hm
    rw [rowA_coeff, if_neg (by omega)]
  · rw [rowA_coeff, if_pos (by omega)]
    unfold pe
    positivity

theorem rowB_coeff (p h j : ℕ) :
    (rowB p h).coeff j = (if j = 0 then 1 else 0) - (if j = p then (2 : ℤ) ^ h else 0) := by
  rw [rowB, coeff_sub, coeff_one, coeff_C_mul_X_pow]

theorem rowB_natDegree (p h : ℕ) (hp : 1 ≤ p) : (rowB p h).natDegree = p := by
  have hdeg : (C ((2 : ℤ) ^ h) * X ^ p).natDegree = p :=
    natDegree_C_mul_X_pow p _ (by positivity)
  unfold rowB
  rw [natDegree_sub_eq_right_of_natDegree_lt (by rw [hdeg, natDegree_one]; omega), hdeg]

/-- The coefficient identity of `(∑ e_i z^i) (1 - 2^h z^p) = A`. -/
theorem pe_identity {w : ℕ → Bool} {p : ℕ} (hw : ∀ i, w (i + p) = w i) (s n : ℕ) :
    (pe w s n : ℚ) - 2 ^ cnt w s p * (if p ≤ n then (pe w s (n - p) : ℚ) else 0) =
      if n < p then (pe w s n : ℚ) else 0 := by
  by_cases hn : n < p
  · rw [if_neg (by omega), if_pos hn]
    ring
  · rw [if_pos (by omega), if_neg hn]
    have := pe_per hw s (n - p)
    rw [Nat.sub_add_cancel (by omega)] at this
    rw [this]
    push_cast
    ring

theorem map_rowB (p h : ℕ) :
    (rowB p h).map (Int.castRingHom ℚ) = 1 - C ((2 : ℚ) ^ h) * X ^ p := by
  rw [rowB, Polynomial.map_sub, Polynomial.map_one, Polynomial.map_mul, Polynomial.map_C,
    Polynomial.map_pow, Polynomial.map_X, eq_intCast, Int.cast_pow, Int.cast_ofNat]

theorem series_coeff {w : ℕ → Bool} {p : ℕ} (hw : ∀ i, w (i + p) = w i) (hp : 1 ≤ p)
    (s i : ℕ) :
    PowerSeries.coeff i
        ((((rowA w s p).map (Int.castRingHom ℚ) : ℚ[X]) : PowerSeries ℚ) *
          ((((rowB p (cnt w s p)).map (Int.castRingHom ℚ) : ℚ[X]) : PowerSeries ℚ))⁻¹) =
      (pe w s i : ℚ) := by
  set S : PowerSeries ℚ := PowerSeries.mk fun i => (pe w s i : ℚ)
  have hconst : PowerSeries.constantCoeff
      ((((rowB p (cnt w s p)).map (Int.castRingHom ℚ) : ℚ[X]) : PowerSeries ℚ)) ≠ 0 := by
    rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply, coeff_coe, coeff_map, rowB_coeff,
      if_pos rfl, if_neg (by omega)]
    norm_num
  have hSB : S * ((((rowB p (cnt w s p)).map (Int.castRingHom ℚ) : ℚ[X]) : PowerSeries ℚ)) =
      (((rowA w s p).map (Int.castRingHom ℚ) : ℚ[X]) : PowerSeries ℚ) := by
    ext n
    rw [coeff_coe, coeff_map, rowA_coeff, map_rowB]
    simp only [coe_sub, coe_one, coe_mul, coe_C, coe_pow, coe_X]
    rw [mul_sub, mul_one, ← mul_assoc, mul_comm S, mul_assoc, map_sub,
      PowerSeries.coeff_C_mul, PowerSeries.coeff_mul_X_pow', PowerSeries.coeff_mk]
    have := pe_identity hw s n
    split_ifs at this ⊢ <;> simp_all [S]
  have hS := (PowerSeries.eq_mul_inv_iff_mul_eq hconst).2 hSB
  rw [← hS, PowerSeries.coeff_mk]

theorem segH_coeff {b w : ℕ → Bool} {t K : ℕ}
    (hag : ∀ k, t ≤ k → k + 1 < t + K → b k = w k) (n : ℕ) :
    (segH b t K).coeff n = if n < K then (pe w t n : ℚ) else 0 := by
  simp only [segH, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp only [Finset.mem_range]
  split_ifs with hn
  · exact coef_ratio hag n hn
  · rfl

theorem contact {b w : ℕ → Bool} {t K p : ℕ} (hw : ∀ i, w (i + p) = w i)
    (hag : ∀ k, t ≤ k → k + 1 < t + K → b k = w k) :
    X ^ K ∣ (rowB p (cnt w t p)).map (Int.castRingHom ℚ) * segH b t K -
      (rowA w t p).map (Int.castRingHom ℚ) := by
  rw [X_pow_dvd_iff]
  intro n hn
  rw [map_rowB, sub_mul, one_mul, mul_assoc, coeff_sub, coeff_sub, coeff_C_mul,
    coeff_X_pow_mul', coeff_map, rowA_coeff, segH_coeff hag, if_pos hn]
  have := pe_identity hw t n
  split_ifs at this ⊢ with h1 h2 <;> simp_all
  · rw [segH_coeff hag, if_pos (by omega)] at *
    linarith
  · rw [segH_coeff hag, if_pos (by omega)] at *
    linarith

theorem height (w : ℕ → Bool) (s p : ℕ) (hp : 1 ≤ p) (j : ℕ) :
    |(rowA w s p).coeff j| ≤ 2 ^ p ∧ |(rowB p (cnt w s p)).coeff j| ≤ 2 ^ p := by
  have hh : (2 : ℤ) ^ cnt w s p ≤ 2 ^ p := pow_le_pow_right₀ (by norm_num) (cnt_le w s p)
  have h1 : (1 : ℤ) ≤ 2 ^ p := one_le_pow₀ (by norm_num)
  constructor
  · rw [rowA_coeff]
    split_ifs with hj
    · rw [abs_of_nonneg (by positivity)]
      have : pe w s j ≤ 2 ^ p :=
        (pe_le w s j).trans (Nat.pow_le_pow_right (by norm_num) hj.le)
      exact_mod_cast this
    · simp
  · rw [rowB_coeff]
    have : (0 : ℤ) < 2 ^ cnt w s p := by positivity
    by_cases h0 : j = 0 <;> by_cases hj : j = p
    · omega
    · rw [if_pos h0, if_neg hj, sub_zero, abs_one]
      exact h1
    · rw [if_neg h0, if_pos hj, zero_sub, abs_neg, abs_of_pos this]
      exact hh
    · rw [if_neg h0, if_neg hj, sub_zero, abs_zero]
      positivity

/-! Display (1): the real bounds -/

theorem sum_lower (e : ℕ → ℚ) (q : ℚ) (he0 : e 0 = 1) (hmono : ∀ i, e i ≤ e (i + 1))
    (hq : 0 ≤ q) :
    ∀ n, 1 - e n * q ^ n ≤ (∑ i ∈ Finset.range n, e i * q ^ i) * (1 - q)
  | 0 => by simp [he0]
  | n + 1 => by
    have ih := sum_lower e q he0 hmono hq n
    rw [Finset.sum_range_succ, pow_succ]
    nlinarith [mul_le_mul_of_nonneg_right (hmono n) (mul_nonneg (pow_nonneg hq n) hq)]

theorem sum_upper (e : ℕ → ℚ) (q : ℚ) (he0 : e 0 = 1) (hdbl : ∀ i, e (i + 1) ≤ 2 * e i)
    (hq : 0 ≤ q) :
    ∀ n, (∑ i ∈ Finset.range n, e i * q ^ i) * (1 - 2 * q) ≤ 1 - e n * q ^ n
  | 0 => by simp [he0]
  | n + 1 => by
    have ih := sum_upper e q he0 hdbl hq n
    rw [Finset.sum_range_succ, pow_succ]
    nlinarith [mul_le_mul_of_nonneg_right (hdbl n) (mul_nonneg (pow_nonneg hq n) hq)]

theorem q_pos (a d : ℕ) : 0 < q a d := by unfold q; positivity

theorem u_pos (d : ℕ) : (0 : ℚ) < 2 ^ d / 3 ^ d := by positivity

theorem u_lt_q {a d : ℕ} (hda : d < a) : (2 : ℚ) ^ d / 3 ^ d < q a d := by
  unfold q
  apply div_lt_div_of_pos_right _ (by positivity)
  exact pow_lt_pow_right₀ (by norm_num) hda

theorem aeval_A (w : ℕ → Bool) (s p : ℕ) (x : ℚ) :
    aeval x (rowA w s p) = ∑ i ∈ Finset.range p, (pe w s i : ℚ) * x ^ i := by
  simp [rowA]

theorem aeval_B (p h : ℕ) (x : ℚ) : aeval x (rowB p h) = 1 - 2 ^ h * x ^ p := by
  rw [rowB, map_sub, map_one, map_mul, aeval_C, aeval_X_pow]
  simp

theorem aeval_B_gt {p h : ℕ} (hp : 1 ≤ p) (hh : h ≤ p) {x : ℚ} (hx0 : 0 < x) (hx : x < 1 / 4) :
    1 / 2 < aeval x (rowB p h) := by
  rw [aeval_B]
  have h1 : (2 : ℚ) ^ h * x ^ p ≤ (2 * x) ^ p := by
    rw [mul_pow]
    exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hh) (by positivity)
  have h2 : (2 * x) ^ p ≤ 2 * x := pow_le_of_le_one (by positivity) (by linarith) (by omega)
  linarith

theorem aeval_bounds {w : ℕ → Bool} {p : ℕ} (hw : ∀ i, w (i + p) = w i) (s : ℕ)
    {x : ℚ} (hx : 0 ≤ x) :
    aeval x (rowB p (cnt w s p)) ≤ aeval x (rowA w s p) * (1 - x) ∧
      aeval x (rowA w s p) * (1 - 2 * x) ≤ aeval x (rowB p (cnt w s p)) := by
  have hep : (pe w s p : ℚ) = 2 ^ cnt w s p := by
    have := pe_per hw s 0
    rw [Nat.zero_add, pe_zero, mul_one] at this
    exact_mod_cast this
  have he0 : (pe w s 0 : ℚ) = 1 := by simp [pe_zero]
  have hmono : ∀ i, (pe w s i : ℚ) ≤ pe w s (i + 1) := fun i => by
    exact_mod_cast pe_le_succ w s i
  have hdbl : ∀ i, (pe w s (i + 1) : ℚ) ≤ 2 * pe w s i := fun i => by
    exact_mod_cast pe_succ_le w s i
  have hl := sum_lower (fun i => (pe w s i : ℚ)) x he0 hmono hx p
  have hu := sum_upper (fun i => (pe w s i : ℚ)) x he0 hdbl hx p
  simp only [hep] at hl hu
  rw [aeval_A, aeval_B]
  exact ⟨hl, hu⟩

theorem xi_bounds {w : ℕ → Bool} {p : ℕ} (hw : ∀ i, w (i + p) = w i) (hp : 1 ≤ p) (s : ℕ)
    {a d : ℕ} (hda : d < a) (hq : q a d < 1 / 4) :
    -2 < xi a d p (cnt w s p) (rowA w s p) ∧ xi a d p (cnt w s p) (rowA w s p) < -1 := by
  have hq0 := q_pos a d
  have hu0 := u_pos d
  have huq := u_lt_q hda
  obtain ⟨hl, hu⟩ := aeval_bounds hw s hq0.le (p := p)
  have hB := aeval_B_gt hp (cnt_le w s p) hq0 hq
  set Aq := aeval (q a d) (rowA w s p)
  set Bq := aeval (q a d) (rowB p (cnt w s p))
  set u := (2 : ℚ) ^ d / 3 ^ d
  have hA : 0 < Aq := by nlinarith
  unfold xi
  rw [neg_mul, neg_div]
  constructor
  · rw [neg_lt_neg_iff, div_lt_iff₀ (by linarith)]
    nlinarith
  · rw [neg_lt_neg_iff, lt_div_iff₀ (by linarith)]
    nlinarith

/-! Display (2): the literal exit -/

/-- Display (2): exact depth `d ≥ 1` of `y + 1` at `y = A/B` with `B > 0`
forces `2^d ≤ |A + B| = B |y + 1|`. -/
theorem depth_le (d : ℕ) (hd : 1 ≤ d) (A B : ℤ) (hB : 0 < B)
    (hv : padicValRat 2 ((A : ℚ) / B + 1) = d) :
    (2 : ℚ) ^ d ≤ B * |(A : ℚ) / B + 1| := by
  have hB' : (B : ℚ) ≠ 0 := by exact_mod_cast hB.ne'
  have e : (A : ℚ) / B + 1 = ((A + B : ℤ) : ℚ) / (B : ℤ) := by
    push_cast; field_simp
  have hAB : A + B ≠ 0 := by
    intro h0
    rw [e, h0] at hv
    simp at hv
    omega
  rw [e, padicValRat.div (by exact_mod_cast hAB) (by exact_mod_cast hB.ne'),
    padicValRat.of_int, padicValRat.of_int] at hv
  have hle : d ≤ padicValInt 2 (A + B) := by omega
  have hdvd : (2 : ℤ) ^ d ∣ A + B :=
    (pow_dvd_pow 2 hle).trans (by exact_mod_cast padicValInt_dvd (p := 2) (A + B))
  have hle' : (2 : ℤ) ^ d ≤ |A + B| :=
    Int.le_of_dvd (abs_pos.2 hAB) ((dvd_abs _ _).2 hdvd)
  rw [e, abs_div, abs_of_pos (by exact_mod_cast hB : (0 : ℚ) < (B : ℤ)), mul_div_cancel₀ _ hB']
  exact_mod_cast hle'

/-- `F^h = D^p F(q)` for `deg F ≤ p`. -/
theorem homog_eq (a d p : ℕ) (F : ℤ[X]) (hF : F.natDegree ≤ p) :
    (homog a d p F : ℚ) = ((3 : ℚ) ^ d) ^ p * aeval (q a d) F := by
  unfold homog
  rw [aeval_eq_sum_range' (n := p + 1) (by omega), Finset.mul_sum]
  push_cast
  apply Finset.sum_congr rfl
  intro j hj
  have hjl : j ≤ p := by simp at hj; omega
  have hD : ((3 : ℚ) ^ d) ≠ 0 := by positivity
  rw [zsmul_eq_mul, q, div_pow, ← pow_sub_mul_pow ((3 : ℚ) ^ d) hjl]
  field_simp

/-- The cleared form is `B_y D^(p+1) B(q) (y - xi)`. -/
theorem cleared_eq (a d p h : ℕ) (A : ℤ[X]) (hA : A.natDegree ≤ p) (hp : 1 ≤ p)
    (Ay By : ℤ) (hBy : By ≠ 0) (hBq : aeval (q a d) (rowB p h) ≠ 0) :
    (cleared a d p h A Ay By : ℚ) =
      By * ((3 : ℚ) ^ d) ^ (p + 1) * aeval (q a d) (rowB p h) *
        ((Ay : ℚ) / By - xi a d p h A) := by
  unfold cleared
  push_cast
  rw [homog_eq a d p A hA, homog_eq a d p (rowB p h) (rowB_natDegree p h hp).le]
  have hD : ((3 : ℚ) ^ d) ≠ 0 := by positivity
  have hBy' : (By : ℚ) ≠ 0 := by exact_mod_cast hBy
  unfold xi
  field_simp
  ring

/-! Display (3): the relative ratio -/

theorem normN_rowB (p h : ℕ) (hp : 1 ≤ p) :
    normN (rowB p h) = 1 + (2 : ℚ) ^ h / 2 ^ p := by
  unfold normN
  rw [rowB_natDegree p h hp]
  have hterm : ∀ j, |((rowB p h).coeff j : ℚ)| / 2 ^ j =
      (if j = 0 then 1 else 0) + (if j = p then (2 : ℚ) ^ h / 2 ^ p else 0) := by
    intro j
    rw [rowB_coeff]
    by_cases h0 : j = 0
    · subst h0
      have h1 : p ≠ 0 := by omega
      have h2 : (0 : ℕ) ≠ p := by omega
      simp [h2]
    · by_cases hj : j = p
      · subst hj
        simp [h0, abs_of_pos (by positivity : (0 : ℚ) < 2 ^ h)]
      · simp [h0, hj]
  rw [Finset.sum_congr rfl (fun j _ => hterm j), Finset.sum_add_distrib, Finset.sum_ite_eq',
    Finset.sum_ite_eq']
  simp

theorem eta_gt {p h K : ℕ} (hp : 1 ≤ p) (hh : h ≤ p) (hK : 3 ≤ K) {a d : ℕ}
    (hq : q a d < 1 / 4) :
    (2 : ℚ) ^ (K - 3) < eta a d p h K := by
  have hq0 := q_pos a d
  have hB := aeval_B_gt hp hh hq0 hq
  have hN : normN (rowB p h) ≤ 2 := by
    rw [normN_rowB p h hp]
    have : (2 : ℚ) ^ h / 2 ^ p ≤ 1 := by
      rw [div_le_one (by positivity)]
      exact pow_le_pow_right₀ (by norm_num) hh
    linarith
  have hN0 : 0 < normN (rowB p h) := by
    rw [normN_rowB p h hp]
    positivity
  have h8 : (2 : ℚ) ^ (K - 3) * 8 = 2 ^ K := by
    rw [show (8 : ℚ) = 2 ^ 3 by norm_num, ← pow_add, Nat.sub_add_cancel hK]
  have h4 : (2 : ℚ) ^ K * (2 * q a d) ^ K < 1 := by
    rw [← mul_pow]
    exact pow_lt_one₀ (by positivity) (by linarith) (by omega)
  set Y := (2 : ℚ) ^ (K - 3) * (2 * q a d) ^ K
  have hX : 8 * Y < 1 := by
    have : 8 * Y = (2 : ℚ) ^ K * (2 * q a d) ^ K := by
      simp only [Y]
      rw [← h8]
      ring
    linarith
  have hX0 : 0 ≤ Y := by positivity
  unfold eta
  rw [abs_of_pos (by linarith), lt_div_iff₀ (by
    apply div_pos (mul_pos hN0 (by positivity)) (by linarith))]
  rw [mul_div_assoc', div_lt_iff₀ (by linarith)]
  have : (2 : ℚ) ^ (K - 3) * (normN (rowB p h) * (2 * q a d) ^ K) = normN (rowB p h) * Y := by
    simp only [Y]
    ring
  rw [this]
  nlinarith

/-! Assembly -/

theorem row_holds (M : ℕ) (b w : ℕ → Bool) (t K : ℕ) (hM : 8 ≤ M)
    (hw : ∀ i, w (i + per M) = w i) (ht : t ≤ M / 2) (hK : (M + 1) / 2 ≤ K) (htK : t + K ≤ M)
    (hag : ∀ k, t ≤ k → k + 1 < t + K → b k = w k) :
    SegmentRow M b t K (cnt w t (per M)) (rowA w t (per M)) ∧
      ValueExit M K (cnt w t (per M)) (rowA w t (per M)) := by
  have hp : 1 ≤ per M := by unfold per; omega
  have hpK : per M < K := by unfold per; omega
  refine ⟨⟨ht, hK, htK, cnt_le w t _, rowA_degree w t _ hp, fun i hi => ?_, contact hw hag,
    rowB_natDegree _ _ hp, hpK, height w t _ hp⟩, ?_⟩
  · rw [series_coeff hw hp, coef_ratio hag i hi]
  · intro a d hd hda hq
    have hxi := xi_bounds hw hp t hda hq
    refine ⟨hxi, fun Ay By hy => ?_, eta_gt hp (cnt_le w t _) (by omega) hq⟩
    obtain ⟨hBy, hBy2, _hcop, hv⟩ := hy
    have hne : xi a d (per M) (cnt w t (per M)) (rowA w t (per M)) ≠ (Ay : ℚ) / By := by
      intro he
      have hdep := depth_le d hd Ay By hBy hv
      rw [← he] at hdep
      have h1 : |xi a d (per M) (cnt w t (per M)) (rowA w t (per M)) + 1| < 1 := by
        rw [abs_lt]
        constructor <;> linarith [hxi.1, hxi.2]
      have hBq : (0 : ℚ) < By := by exact_mod_cast hBy
      have hBq2 : (By : ℚ) ≤ 2 ^ d := by exact_mod_cast hBy2
      nlinarith [abs_nonneg (xi a d (per M) (cnt w t (per M)) (rowA w t (per M)) + 1)]
    refine ⟨hne, fun h0 => ?_⟩
    have hBq := aeval_B_gt hp (cnt_le w t _) (q_pos a d) hq
    have e := cleared_eq a d (per M) (cnt w t (per M)) (rowA w t (per M))
      (rowA_natDegree_le w t _) hp Ay By hBy.ne' (by linarith)
    rw [h0, Int.cast_zero, eq_comm] at e
    have hBy' : (By : ℚ) ≠ 0 := by exact_mod_cast hBy.ne'
    have hD : ((3 : ℚ) ^ d) ^ (per M + 1) ≠ 0 := by positivity
    rcases mul_eq_zero.1 e with e | e
    · rcases mul_eq_zero.1 e with e | e
      · rcases mul_eq_zero.1 e with e | e
        · exact hBy' e
        · exact hD e
      · linarith
    · exact hne (by linarith)

theorem claim : statement := by
  intro M hM b ⟨w, hw, hcard⟩
  have huniq : ∀ i j, i < M - 1 → j < M - 1 → b i ≠ w i → b j ≠ w j → i = j := by
    intro i j hi hj hbi hbj
    exact Finset.card_le_one.1 hcard i (by simp [hi, hbi]) j (by simp [hj, hbj])
  by_cases hex : ∃ j, j < M - 1 ∧ b j ≠ w j
  · obtain ⟨j, hj, hbj⟩ := hex
    have hag : ∀ k, k < M - 1 → k ≠ j → b k = w k := by
      intro k hk hkj
      by_contra hne
      exact hkj (huniq k j hk hj hne hbj)
    by_cases hle : M - j - 1 ≤ j + 1
    · exact ⟨0, j + 1, _, _, row_holds M b w 0 (j + 1) hM hw (by omega) (by omega) (by omega)
        (fun k _ hk => hag k (by omega) (by omega))⟩
    · exact ⟨j + 1, M - j - 1, _, _, row_holds M b w (j + 1) (M - j - 1) hM hw (by omega)
        (by omega) (by omega) (fun k hk1 hk2 => hag k (by omega) (by omega))⟩
  · push Not at hex
    exact ⟨0, M, _, _, row_holds M b w 0 M hM hw (by omega) (by omega) (by omega)
      (fun k _ hk => hex k (by omega))⟩

end Collatz.L763
