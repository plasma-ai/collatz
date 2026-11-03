/-
Collatz/G1Tower/L761_DepthRelativeWidthExit/Proof.lean -- proof of
claim L761.

Wiki claim: wiki/theory/g1_tower/L761_depth_relative_width_exit (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Coefficient prefix: `c_succ`, `c_bounds` give `1 <= c_i <= 2^i` for
  `i < M`, hence `|[z^j] H_M| <= 2^j` (`H_coeff`, `abs_H_coeff_le`) and
  `1 <= H_M(q) <= 1/(1-2q)` (`H_ge_one`, `H_le`, `geom_le`). The finite
  prefix `H_M` itself carries the real bound, so the auxiliary infinite
  series of the prose is not needed.
* The real bound: the contact quotient `Q H_M - P = z^M S` (`contact`,
  `eval_contact`) has `|[z^n](Q H_M)| <= 2^n N(Q)` (`QH_coeff_le`,
  `partial_le_normN`), giving `|Q(q) H_M(q) - P(q)| <= E` (`tail_le`);
  with `E, eta > 0` (`normN_pos`, `E_pos`, `eta_pos`) this is display
  (1), `|xi + 1| <= V` (`abs_xi_add_one_le`), and `0 < V < 1 + 1/eta`
  (`V_pos`, `V_lt`). No sign assumption is used.
* Exact depth: `depth_le` is display (2), `2^d <= B |y + 1|` for
  `v_2(y+1) = d` and `B` positive and odd. `denominatorBound_holds`
  combines it with (1) and (4).
* The literal value: `homog_eq` identifies `F^h = D^ell F(q)` and
  `I_eq` is display (3); `literalTest_holds` and
  `eventualNonvanishing_holds` follow.
* Depth of the row value: in the 2-adic norm (`pn_two_pow`,
  `pn_three_pow`, `pn_q`, `pn_u`, `pn_one_sub_u`, `pn_q_pow`,
  `pn_H_sub_one`, `pn_aeval_le`), the integer `J = D^ell Q(q)` has
  `|J| <= C D^ell/(1-q)` (`abs_homog_le`) and `1 <= |J|_2 |J|`
  (`pn_int_mul_abs`), which is display (5); with (6) this gives
  `|xi + 1|_2 = 2^(-d)` (`RowData.pn_xi_add_one`). `rowDepth_holds`
  reads off `v_2(xi + 1) = d`, the odd reduced denominator, and applies
  (2) and (1) to `xi`.
* `claim` assembles the four parts.
-/
import Collatz.G1Tower.L761_DepthRelativeWidthExit.Statement

namespace Collatz.L761

open Polynomial

theorem geom_le {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    {r : K} (h0 : 0 ≤ r) (h1 : r < 1) (n : ℕ) :
    ∑ i ∈ Finset.range n, r ^ i ≤ 1 / (1 - r) := by
  rw [le_div_iff₀ (by linarith), geom_sum_mul_neg]
  linarith [pow_nonneg h0 n]

namespace RowData

variable {R : RowData}

theorem D_pos : (0 : ℚ) < R.D := by unfold D; positivity

theorem q_pos : 0 < R.q := by unfold q x D; positivity

theorem u_pos : 0 < R.u := by unfold u D; positivity

theorem u_lt_q (h : R.Admissible) : R.u < R.q := by
  unfold u q x D
  push_cast
  apply div_lt_div_of_pos_right _ (by positivity)
  exact pow_lt_pow_right₀ (by norm_num) h.2.1

theorem q_lt (h : R.Admissible) : R.q < 1 / 4 := h.2.2.2.1

theorem c_succ (h : R.Admissible) (i : ℕ) (hi : i + 1 < R.M) (hc : R.c i ≠ 0) :
    R.c (i + 1) = R.c i ∨ R.c (i + 1) = 2 * R.c i := by
  have hr := h.2.2.2.2.2.1 i hi
  have hc' : (R.c i : ℚ) ≠ 0 := by exact_mod_cast hc
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hr
  rcases hr with hr | hr
  · left
    rw [div_eq_iff hc', one_mul] at hr
    exact_mod_cast hr
  · right
    rw [div_eq_iff hc'] at hr
    exact_mod_cast hr

theorem c_bounds (h : R.Admissible) : ∀ i, i < R.M → 1 ≤ R.c i ∧ R.c i ≤ 2 ^ i := by
  intro i
  induction i with
  | zero => intro _; rw [h.2.2.2.2.1]; simp
  | succ k ih =>
    intro hk
    obtain ⟨h1, h2⟩ := ih (by omega)
    rcases c_succ h k hk (by omega) with e | e <;> rw [e, pow_succ] <;> constructor <;>
      nlinarith [pow_pos (by norm_num : (0 : ℤ) < 2) k]

theorem H_coeff (j : ℕ) : R.H.coeff j = if j < R.M then R.c j else 0 := by
  unfold H
  simp only [finsetSum_coeff, coeff_C_mul, coeff_X_pow, mul_ite, mul_one, mul_zero]
  simp [Finset.mem_range]

theorem abs_H_coeff_le (h : R.Admissible) (j : ℕ) : |(R.H.coeff j : ℚ)| ≤ 2 ^ j := by
  rw [H_coeff]
  split_ifs with hj
  · obtain ⟨h1, h2⟩ := c_bounds h j hj
    rw [abs_of_pos (by exact_mod_cast (by omega : (0 : ℤ) < R.c j))]
    exact_mod_cast h2
  · simp

theorem aeval_H : aeval R.q R.H = ∑ i ∈ Finset.range R.M, (R.c i : ℚ) * R.q ^ i := by
  unfold H
  simp [map_sum]

theorem H_ge_one (h : R.Admissible) : 1 ≤ aeval R.q R.H := by
  rw [aeval_H]
  obtain ⟨M', hM'⟩ : ∃ M', R.M = M' + 1 := ⟨R.M - 1, by have := h.2.2.1; omega⟩
  rw [hM', Finset.sum_range_succ', h.2.2.2.2.1]
  have : 0 ≤ ∑ i ∈ Finset.range M', (R.c (i + 1) : ℚ) * R.q ^ (i + 1) := by
    apply Finset.sum_nonneg
    intro i hi
    have := (c_bounds h (i + 1) (by simp at hi; omega)).1
    have : (0 : ℚ) ≤ R.c (i + 1) := by exact_mod_cast (by omega : (0 : ℤ) ≤ R.c (i + 1))
    have := q_pos (R := R)
    positivity
  simp
  linarith

theorem H_le (h : R.Admissible) : aeval R.q R.H * (1 - 2 * R.q) ≤ 1 := by
  have hq := q_pos (R := R)
  have hq4 := q_lt h
  have hle : aeval R.q R.H ≤ ∑ i ∈ Finset.range R.M, (2 * R.q) ^ i := by
    rw [aeval_H]
    apply Finset.sum_le_sum
    intro i hi
    have := (c_bounds h i (by simpa using hi)).2
    have : (R.c i : ℚ) ≤ 2 ^ i := by exact_mod_cast this
    rw [mul_pow]
    exact mul_le_mul_of_nonneg_right this (by positivity)
  have := geom_le (r := 2 * R.q) (by positivity) (by linarith) R.M
  rw [le_div_iff₀ (by linarith)] at this
  nlinarith

theorem Q_ne_zero (h : R.Admissible) : R.Q ≠ 0 := by
  intro hQ
  apply h.2.2.2.2.2.2.2.2.2.2
  rw [hQ, map_zero]

theorem partial_le_normN (m : ℕ) :
    ∑ j ∈ Finset.range m, |(R.Q.coeff j : ℚ)| / 2 ^ j ≤ R.normN := by
  unfold normN
  rcases le_total m (R.Q.natDegree + 1) with hm | hm
  · exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.2 hm)
      (fun _ _ _ => by positivity)
  · apply le_of_eq
    symm
    apply Finset.sum_subset (Finset.range_subset_range.2 hm)
    intro j _ hj'
    simp only [Finset.mem_range, not_lt] at hj'
    rw [coeff_eq_zero_of_natDegree_lt (by omega)]
    simp

theorem normN_pos (h : R.Admissible) : 0 < R.normN := by
  unfold normN
  have hl : R.Q.coeff R.Q.natDegree ≠ 0 := leadingCoeff_ne_zero.2 (Q_ne_zero h)
  have hl' : (0 : ℚ) < |(R.Q.coeff R.Q.natDegree : ℚ)| / 2 ^ R.Q.natDegree := by
    have : (R.Q.coeff R.Q.natDegree : ℚ) ≠ 0 := by exact_mod_cast hl
    positivity
  exact lt_of_lt_of_le hl' (Finset.single_le_sum (f := fun j => |(R.Q.coeff j : ℚ)| / 2 ^ j)
    (fun _ _ => by positivity) (by simp))

theorem QH_coeff_le (h : R.Admissible) (n : ℕ) :
    |((R.Q * R.H).coeff n : ℚ)| ≤ 2 ^ n * R.normN := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun i j => R.Q.coeff i * R.H.coeff j)]
  push_cast
  calc |∑ k ∈ Finset.range (n + 1), (R.Q.coeff k : ℚ) * (R.H.coeff (n - k) : ℚ)|
      ≤ ∑ k ∈ Finset.range (n + 1), |(R.Q.coeff k : ℚ) * (R.H.coeff (n - k) : ℚ)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ k ∈ Finset.range (n + 1), 2 ^ n * (|(R.Q.coeff k : ℚ)| / 2 ^ k) := by
        apply Finset.sum_le_sum
        intro k hk
        have hkn : k ≤ n := by simp at hk; omega
        rw [abs_mul]
        have e : (2 : ℚ) ^ n * (|(R.Q.coeff k : ℚ)| / 2 ^ k) =
            |(R.Q.coeff k : ℚ)| * 2 ^ (n - k) := by
          rw [← pow_sub_mul_pow (2 : ℚ) hkn]
          field_simp
        rw [e]
        exact mul_le_mul_of_nonneg_left (abs_H_coeff_le h _) (abs_nonneg _)
    _ = 2 ^ n * ∑ k ∈ Finset.range (n + 1), |(R.Q.coeff k : ℚ)| / 2 ^ k :=
        (Finset.mul_sum _ _ _).symm
    _ ≤ 2 ^ n * R.normN := by
        gcongr
        exact partial_le_normN _

/-- The contact quotient: `Q H_M - P = z^M S`. -/
theorem contact (h : R.Admissible) :
    ∃ S : ℤ[X], R.Q * R.H - R.P = X ^ R.M * S ∧ ∀ k, S.coeff k = (R.Q * R.H).coeff (k + R.M) := by
  obtain ⟨S, hS⟩ := h.2.2.2.2.2.2.2.2.2.1
  refine ⟨S, hS, fun k => ?_⟩
  have e := congrArg (fun F : ℤ[X] => F.coeff (k + R.M)) hS
  simp only [coeff_sub] at e
  rw [coeff_X_pow_mul] at e
  have hP := h.2.2.2.2.2.2.1
  have hlM := h.2.2.2.2.2.2.2.2.1
  rw [← e, coeff_eq_zero_of_natDegree_lt (p := R.P) (by omega), sub_zero]

theorem eval_contact (S : ℤ[X]) (hS : R.Q * R.H - R.P = X ^ R.M * S) :
    aeval R.q R.Q * aeval R.q R.H - aeval R.q R.P = R.q ^ R.M * aeval R.q S := by
  have e := congrArg (aeval R.q) hS
  simpa [map_sub, map_mul, map_pow, aeval_X] using e

/-- The real tail estimate `|Q(q) H_M(q) - P(q)| ≤ E`. -/
theorem tail_le (h : R.Admissible) :
    |aeval R.q R.Q * aeval R.q R.H - aeval R.q R.P| ≤ R.E := by
  obtain ⟨S, hS, hSc⟩ := contact h
  rw [eval_contact S hS]
  have hq := q_pos (R := R)
  have hq4 := q_lt h
  have hS : |aeval R.q S| ≤ 2 ^ R.M * R.normN * (1 / (1 - 2 * R.q)) := by
    rw [aeval_eq_sum_range]
    calc |∑ k ∈ Finset.range (S.natDegree + 1), S.coeff k • R.q ^ k|
        ≤ ∑ k ∈ Finset.range (S.natDegree + 1), |S.coeff k • R.q ^ k| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ k ∈ Finset.range (S.natDegree + 1), 2 ^ R.M * R.normN * (2 * R.q) ^ k := by
          apply Finset.sum_le_sum
          intro k _
          rw [zsmul_eq_mul, abs_mul, abs_of_pos (pow_pos hq k), hSc, mul_pow]
          have := QH_coeff_le h (k + R.M)
          rw [pow_add] at this
          have hq' : 0 < R.q ^ k := pow_pos hq k
          have := mul_le_mul_of_nonneg_right this hq'.le
          linarith
      _ = 2 ^ R.M * R.normN * ∑ k ∈ Finset.range (S.natDegree + 1), (2 * R.q) ^ k :=
          (Finset.mul_sum _ _ _).symm
      _ ≤ 2 ^ R.M * R.normN * (1 / (1 - 2 * R.q)) := by
          have := normN_pos h
          gcongr
          exact geom_le (by positivity) (by linarith) _
  rw [abs_mul, abs_of_pos (pow_pos hq _)]
  unfold E
  calc R.q ^ R.M * |aeval R.q S| ≤ R.q ^ R.M * (2 ^ R.M * R.normN * (1 / (1 - 2 * R.q))) :=
        mul_le_mul_of_nonneg_left hS (by positivity)
    _ = R.normN * (2 * R.q) ^ R.M / (1 - 2 * R.q) := by rw [mul_pow]; ring

theorem E_pos (h : R.Admissible) : 0 < R.E := by
  unfold E
  have := normN_pos h
  have := q_pos (R := R)
  have := q_lt h
  apply div_pos (by positivity) (by linarith)

theorem eta_pos (h : R.Admissible) : 0 < R.eta := by
  unfold eta
  exact div_pos (abs_pos.2 h.2.2.2.2.2.2.2.2.2.2) (E_pos h)

/-- Display (1): `|xi + 1| ≤ V`, with no sign assumption. -/
theorem abs_xi_add_one_le (h : R.Admissible) : |R.xi + 1| ≤ R.V := by
  have hq := q_pos (R := R)
  have hq4 := q_lt h
  have hu := u_pos (R := R)
  have huq := u_lt_q h
  have hQ := h.2.2.2.2.2.2.2.2.2.2
  have hH1 := H_ge_one h
  have hH2 := H_le h
  set Qq := aeval R.q R.Q
  set Pq := aeval R.q R.P
  set Hq := aeval R.q R.H
  have hT := tail_le h
  have hrat : |Pq / Qq - Hq| ≤ 1 / R.eta := by
    have e : Pq / Qq - Hq = -(Qq * Hq - Pq) / Qq := by field_simp; ring
    rw [e, abs_div, abs_neg, eta, one_div_div]
    exact div_le_div_of_nonneg_right hT (abs_nonneg _)
  have hlin : |1 - (1 - R.u) * Hq| ≤ (2 * R.q - R.u) / (1 - 2 * R.q) := by
    have ht : 0 < 1 - 2 * R.q := by linarith
    rw [abs_le]
    constructor
    · rw [← neg_div, div_le_iff₀ ht]
      nlinarith
    · rw [le_div_iff₀ ht]
      nlinarith
  have e : R.xi + 1 = (1 - (1 - R.u) * Hq) + (-(1 - R.u)) * (Pq / Qq - Hq) := by
    unfold xi; ring
  rw [e]
  calc |(1 - (1 - R.u) * Hq) + (-(1 - R.u)) * (Pq / Qq - Hq)|
      ≤ |1 - (1 - R.u) * Hq| + |(-(1 - R.u)) * (Pq / Qq - Hq)| := abs_add_le _ _
    _ ≤ (2 * R.q - R.u) / (1 - 2 * R.q) + (1 - R.u) * (1 / R.eta) := by
        rw [abs_mul, abs_neg, abs_of_pos (by linarith : (0 : ℚ) < 1 - R.u)]
        gcongr
        linarith
    _ = R.V := by unfold V; ring

theorem V_pos (h : R.Admissible) : 0 < R.V := by
  have hq := q_pos (R := R)
  have hq4 := q_lt h
  have hu := u_pos (R := R)
  have huq := u_lt_q h
  have := eta_pos h
  unfold V
  have : 0 < (2 * R.q - R.u) / (1 - 2 * R.q) := div_pos (by linarith) (by linarith)
  have : 0 < (1 - R.u) / R.eta := div_pos (by linarith) (by assumption)
  linarith

theorem V_lt (h : R.Admissible) : R.V < 1 + 1 / R.eta := by
  have hq := q_pos (R := R)
  have hq4 := q_lt h
  have hu := u_pos (R := R)
  have he := eta_pos h
  unfold V
  have : (2 * R.q - R.u) / (1 - 2 * R.q) < 1 := by
    rw [div_lt_one (by linarith)]; linarith
  have : (1 - R.u) / R.eta < 1 / R.eta := div_lt_div_of_pos_right (by linarith) he
  linarith

/-- `F^h = D^ell F(q)` for `deg F ≤ ell`. -/
theorem homog_eq (F : ℤ[X]) (hF : F.natDegree ≤ R.ell) :
    (R.homog F : ℚ) = (R.D : ℚ) ^ R.ell * aeval R.q F := by
  unfold homog
  rw [aeval_eq_sum_range' (n := R.ell + 1) (by omega), Finset.mul_sum]
  push_cast
  apply Finset.sum_congr rfl
  intro j hj
  have hjl : j ≤ R.ell := by simp at hj; omega
  have hD : (R.D : ℚ) ≠ 0 := D_pos.ne'
  rw [zsmul_eq_mul, q, div_pow, ← pow_sub_mul_pow (R.D : ℚ) hjl]
  field_simp

/-- Display (3): `I = B D^(ell+1) Q(q) (y - xi)`. -/
theorem I_eq (h : R.Admissible) (A B : ℤ) (hB : B ≠ 0) :
    (R.I A B : ℚ) =
      B * (R.D : ℚ) ^ (R.ell + 1) * aeval R.q R.Q * ((A : ℚ) / B - R.xi) := by
  unfold I
  push_cast
  rw [homog_eq R.P h.2.2.2.2.2.2.1, homog_eq R.Q h.2.2.2.2.2.2.2.1]
  have hQ := h.2.2.2.2.2.2.2.2.2.2
  have hD : (R.D : ℚ) ≠ 0 := D_pos.ne'
  have hB' : (B : ℚ) ≠ 0 := by exact_mod_cast hB
  unfold xi u
  field_simp
  ring

end RowData

theorem pn_two_pow (n : ℕ) : padicNorm 2 ((2 : ℚ) ^ n) = (1 / 2) ^ n := by
  rw [IsAbsoluteValue.abv_pow (padicNorm 2)]
  have := padicNorm.padicNorm_p_of_prime (p := 2)
  push_cast at this
  rw [this, one_div]

theorem pn_three_pow (n : ℕ) : padicNorm 2 ((3 : ℚ) ^ n) = 1 := by
  rw [IsAbsoluteValue.abv_pow (padicNorm 2)]
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have := padicNorm.padicNorm_of_prime_of_ne (p := 2) (q := 3) (by norm_num)
  push_cast at this
  rw [this, one_pow]

/-- An integer nonzero `n` has `1 ≤ |n|_2 |n|`. -/
theorem pn_int_mul_abs (n : ℤ) (hn : n ≠ 0) : 1 ≤ padicNorm 2 n * |(n : ℚ)| := by
  rw [padicNorm.eq_zpow_of_nonzero (by exact_mod_cast hn), padicValRat.of_int]
  have hdvd := padicValInt_dvd (p := 2) n
  have hle : (2 : ℤ) ^ padicValInt 2 n ≤ |n| :=
    Int.le_of_dvd (abs_pos.2 hn) ((dvd_abs _ _).2 (by exact_mod_cast hdvd))
  have hle' : (2 : ℚ) ^ padicValInt 2 n ≤ |(n : ℚ)| := by exact_mod_cast hle
  rw [zpow_neg, zpow_natCast]
  push_cast
  rw [inv_mul_eq_div, le_div_iff₀ (by positivity)]
  linarith

namespace RowData

variable {R : RowData}

theorem pn_q : padicNorm 2 R.q = (1 / 2) ^ R.a := by
  unfold q x D
  push_cast
  rw [padicNorm.div, pn_two_pow, pn_three_pow, div_one]

theorem pn_u : padicNorm 2 R.u = (1 / 2) ^ R.d := by
  unfold u D
  push_cast
  rw [padicNorm.div, pn_two_pow, pn_three_pow, div_one]

theorem pn_one_sub_u (h : R.Admissible) : padicNorm 2 (1 - R.u) = 1 := by
  have e : 1 - R.u = (((3 : ℤ) ^ R.d - 2 ^ R.d : ℤ) : ℚ) / (3 : ℚ) ^ R.d := by
    unfold u D
    push_cast
    field_simp
  rw [e, padicNorm.div, pn_three_pow, div_one, padicNorm.int_eq_one_iff]
  push_cast
  intro hdvd
  have h3 : Odd ((3 : ℤ) ^ R.d) := Odd.pow ⟨1, by norm_num⟩
  have h2 : (2 : ℤ) ∣ 2 ^ R.d := dvd_pow_self 2 (by have := h.1; omega)
  have : (2 : ℤ) ∣ 3 ^ R.d := by
    have := dvd_add hdvd h2
    simpa using this
  exact (Int.not_even_iff_odd.2 h3) (even_iff_two_dvd.2 this)

theorem pn_q_pow (k : ℕ) : padicNorm 2 (R.q ^ k) = ((1 / 2) ^ R.a) ^ k := by
  rw [IsAbsoluteValue.abv_pow (padicNorm 2), pn_q]

theorem pn_H_sub_one (h : R.Admissible) :
    padicNorm 2 (aeval R.q R.H - 1) ≤ (1 / 2) ^ R.a := by
  rw [aeval_H]
  obtain ⟨M', hM'⟩ : ∃ M', R.M = M' + 1 := ⟨R.M - 1, by have := h.2.2.1; omega⟩
  rw [hM', Finset.sum_range_succ', h.2.2.2.2.1]
  simp only [Int.cast_one, pow_zero, mul_one, add_sub_cancel_right]
  apply padicNorm.sum_le' _ (by positivity)
  intro i _
  rw [padicNorm.mul, pn_q_pow]
  have h1 := padicNorm.of_int (p := 2) (R.c (i + 1))
  have h2 : ((1 / 2 : ℚ) ^ R.a) ^ (i + 1) ≤ (1 / 2) ^ R.a :=
    pow_le_of_le_one (by positivity) (pow_le_one₀ (by norm_num) (by norm_num)) (by omega)
  have h3 := padicNorm.nonneg (p := 2) ((R.c (i + 1) : ℤ) : ℚ)
  calc padicNorm 2 (R.c (i + 1) : ℚ) * ((1 / 2) ^ R.a) ^ (i + 1) ≤ 1 * (1 / 2) ^ R.a :=
        mul_le_mul h1 h2 (by positivity) (by norm_num)
    _ = (1 / 2) ^ R.a := one_mul _

theorem pn_aeval_le (S : ℤ[X]) : padicNorm 2 (aeval R.q S) ≤ 1 := by
  rw [aeval_eq_sum_range]
  apply padicNorm.sum_le' _ (by norm_num)
  intro k _
  rw [zsmul_eq_mul, padicNorm.mul, pn_q_pow]
  have h1 := padicNorm.of_int (p := 2) (S.coeff k)
  have h2 : ((1 / 2 : ℚ) ^ R.a) ^ k ≤ 1 :=
    pow_le_one₀ (by positivity) (pow_le_one₀ (by norm_num) (by norm_num))
  calc padicNorm 2 (S.coeff k : ℚ) * ((1 / 2) ^ R.a) ^ k ≤ 1 * 1 :=
        mul_le_mul h1 h2 (by positivity) (by norm_num)
    _ = 1 := one_mul _

/-- The real size of `J = D^ell Q(q)`: `|J| ≤ C D^ell / (1-q)`. -/
theorem abs_homog_le (h : R.Admissible) (C : ℝ) (hC : ∀ j, |(R.Q.coeff j : ℝ)| ≤ C) :
    |(R.homog R.Q : ℝ)| ≤ C * (R.D : ℝ) ^ R.ell / (1 - (R.q : ℝ)) := by
  have hC0 : 0 ≤ C := le_trans (abs_nonneg _) (hC 0)
  have hqr : (R.q : ℝ) = (R.x : ℝ) / R.D := by unfold q; push_cast; rfl
  have hD : (0 : ℝ) < R.D := by unfold D; positivity
  have hq0 : (0 : ℝ) ≤ R.q := by exact_mod_cast (q_pos (R := R)).le
  have hq1 : (R.q : ℝ) < 1 := by
    have := q_lt h
    exact_mod_cast (by linarith : R.q < 1)
  unfold homog
  push_cast
  calc |∑ j ∈ Finset.range (R.ell + 1), (R.Q.coeff j : ℝ) * (R.x : ℝ) ^ j * (R.D : ℝ) ^ (R.ell - j)|
      ≤ ∑ j ∈ Finset.range (R.ell + 1),
          |(R.Q.coeff j : ℝ) * (R.x : ℝ) ^ j * (R.D : ℝ) ^ (R.ell - j)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j ∈ Finset.range (R.ell + 1), C * (R.D : ℝ) ^ R.ell * (R.q : ℝ) ^ j := by
        apply Finset.sum_le_sum
        intro j hj
        have hjl : j ≤ R.ell := by simp at hj; omega
        have e : (R.x : ℝ) ^ j * (R.D : ℝ) ^ (R.ell - j) = (R.D : ℝ) ^ R.ell * (R.q : ℝ) ^ j := by
          rw [hqr, div_pow, ← pow_sub_mul_pow (R.D : ℝ) hjl]
          field_simp
        rw [mul_assoc, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (R.x : ℝ) ^ j * (R.D : ℝ) ^ (R.ell - j)), e,
          ← mul_assoc]
        gcongr
        exact hC j
    _ = C * (R.D : ℝ) ^ R.ell * ∑ j ∈ Finset.range (R.ell + 1), (R.q : ℝ) ^ j :=
        (Finset.mul_sum _ _ _).symm
    _ ≤ C * (R.D : ℝ) ^ R.ell * (1 / (1 - (R.q : ℝ))) := by
        gcongr
        exact geom_le hq0 hq1 _
    _ = C * (R.D : ℝ) ^ R.ell / (1 - (R.q : ℝ)) := by ring

end RowData

/-- Display (2): exact depth `d` of `y + 1` at a reduced `y = A/B` with
`B` positive and odd forces `2^d ≤ |A + B| = B |y + 1|`. -/
theorem depth_le (d : ℕ) (hd : 1 ≤ d) (A B : ℤ) (hB : 0 < B) (hodd : Odd B)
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
  have hB0 : padicValInt 2 B = 0 := padicValInt.eq_zero_of_not_dvd (by
    push_cast
    rintro ⟨m, hm⟩
    obtain ⟨n, hn⟩ := hodd
    omega)
  rw [e, padicValRat.div (by exact_mod_cast hAB) (by exact_mod_cast hB.ne'),
    padicValRat.of_int, padicValRat.of_int, hB0] at hv
  simp only [Nat.cast_zero, sub_zero, Nat.cast_inj] at hv
  have hdvd := padicValInt_dvd (p := 2) (A + B)
  rw [hv] at hdvd
  have hle : (2 : ℤ) ^ d ≤ |A + B| :=
    Int.le_of_dvd (abs_pos.2 hAB) ((dvd_abs _ _).2 (by exact_mod_cast hdvd))
  rw [e, abs_div, abs_of_pos (by exact_mod_cast hB : (0 : ℚ) < (B : ℤ)), mul_div_cancel₀ _ hB']
  exact_mod_cast hle

theorem denominatorBound_holds : denominatorBound := by
  intro R h A B hy hxi
  obtain ⟨hB, hodd, _hcop, hv⟩ := hy
  have hV := RowData.V_pos h
  have he := RowData.eta_pos h
  have hdep := depth_le R.d h.1 A B hB hodd hv
  rw [← hxi] at hdep
  have hb := RowData.abs_xi_add_one_le h
  have hBq : (0 : ℚ) < B := by exact_mod_cast hB
  constructor
  · rw [div_le_iff₀ hV]
    nlinarith
  · have e : (2 : ℚ) ^ R.d * R.eta / (1 + R.eta) = (2 : ℚ) ^ R.d / (1 + 1 / R.eta) := by
      field_simp
      ring
    rw [e]
    exact div_lt_div_of_pos_left (by positivity) hV (RowData.V_lt h)

theorem literalTest_holds : literalTest := by
  intro R h A B hy hBV hI
  have hB := hy.1
  have hQ := h.2.2.2.2.2.2.2.2.2.2
  have e := RowData.I_eq h A B hB.ne'
  rw [hI, Int.cast_zero, eq_comm] at e
  have hB' : (B : ℚ) ≠ 0 := by exact_mod_cast hB.ne'
  have hD : (R.D : ℚ) ≠ 0 := RowData.D_pos.ne'
  have hxi : R.xi = (A : ℚ) / B := by
    rcases mul_eq_zero.1 e with e | e
    · exfalso
      simp_all
    · linarith
  have := (denominatorBound_holds R h A B hy hxi).1
  have hV := RowData.V_pos h
  rw [div_le_iff₀ hV] at this
  linarith

theorem eventualNonvanishing_holds : eventualNonvanishing := by
  intro R A B hR _hd ⟨Bmax, hBmax⟩ hlim
  obtain ⟨K, hK⟩ := Filter.eventually_atTop.1 (Filter.tendsto_atTop.1 hlim ((Bmax : ℚ) + 1))
  refine ⟨K, fun k hk => literalTest_holds (R k) (hR k).1 (A k) (B k) (hR k).2 ?_⟩
  have h1 := hK k hk
  have h2 := (denominatorBound_holds (R k) (hR k).1 (A k) (B k) (hR k).2)
  have hV := RowData.V_pos (hR k).1
  have he := RowData.eta_pos (hR k).1
  have hlt : (2 : ℚ) ^ (R k).d * (R k).eta / (1 + (R k).eta) < (2 : ℚ) ^ (R k).d / (R k).V := by
    have e : (2 : ℚ) ^ (R k).d * (R k).eta / (1 + (R k).eta) =
        (2 : ℚ) ^ (R k).d / (1 + 1 / (R k).eta) := by
      field_simp
      ring
    rw [e]
    exact div_lt_div_of_pos_left (by positivity) hV (RowData.V_lt (hR k).1)
  have hBk : ((B k : ℤ) : ℚ) ≤ Bmax := by exact_mod_cast hBmax k
  have : (B k : ℚ) < (2 : ℚ) ^ (R k).d / (R k).V := by linarith
  rwa [lt_div_iff₀ hV] at this

/-- Displays (5) and (6): under the height condition the row value has
`|xi + 1|_2 = 2^(-d)`. -/
theorem RowData.pn_xi_add_one (R : RowData) (h : R.Admissible) (C : ℝ)
    (hC : ∀ j, |(R.Q.coeff j : ℝ)| ≤ C)
    (hgap : C * (R.D : ℝ) ^ R.ell / (1 - (R.q : ℝ)) < (2 : ℝ) ^ (R.a * R.M - R.d)) :
    padicNorm 2 (R.xi + 1) = (1 / 2) ^ R.d := by
  have hdM : R.d ≤ R.a * R.M := by
    have := h.2.1
    have := h.2.2.1
    nlinarith
  have hQ := h.2.2.2.2.2.2.2.2.2.2
  set Qq := aeval R.q R.Q
  set Pq := aeval R.q R.P
  set Hq := aeval R.q R.H
  -- `J = D^ell Q(q)` is a nonzero integer of real size below `2^(aM-d)`.
  set J := R.homog R.Q
  have hJ : (J : ℚ) = (R.D : ℚ) ^ R.ell * Qq := RowData.homog_eq R.Q h.2.2.2.2.2.2.2.1
  have hD : (R.D : ℚ) ≠ 0 := RowData.D_pos.ne'
  have hJ0 : J ≠ 0 := by
    intro h0
    have : (J : ℚ) = 0 := by exact_mod_cast h0
    rw [hJ] at this
    exact hQ (by simpa [hD] using this)
  have hJr : |(J : ℝ)| < (2 : ℝ) ^ (R.a * R.M - R.d) :=
    lt_of_le_of_lt (RowData.abs_homog_le h C hC) hgap
  have hJq : |(J : ℚ)| < (2 : ℚ) ^ (R.a * R.M - R.d) := by
    have : ((|J| : ℤ) : ℝ) < ((2 ^ (R.a * R.M - R.d) : ℤ) : ℝ) := by push_cast; exact hJr
    have : |J| < 2 ^ (R.a * R.M - R.d) := by exact_mod_cast this
    exact_mod_cast this
  have hpnJ : padicNorm 2 Qq = padicNorm 2 (J : ℚ) := by
    rw [hJ, padicNorm.mul]
    unfold RowData.D
    push_cast
    rw [← pow_mul, pn_three_pow, one_mul]
  have hpnQ : (1 / 2 : ℚ) ^ (R.a * R.M - R.d) < padicNorm 2 Qq := by
    rw [hpnJ]
    have h1 := pn_int_mul_abs J hJ0
    have hpos : 0 < |(J : ℚ)| := abs_pos.2 (by exact_mod_cast hJ0)
    have h2 : (1 / 2 : ℚ) ^ (R.a * R.M - R.d) * |(J : ℚ)| < 1 := by
      rw [one_div, inv_pow, inv_mul_lt_iff₀ (by positivity), mul_one]
      exact hJq
    nlinarith
  -- The two perturbations of `u` have norm below `2^(-d)`.
  have hu1 := RowData.pn_one_sub_u h
  have hr1 : padicNorm 2 ((1 - R.u) * (Hq - 1)) < (1 / 2) ^ R.d := by
    rw [padicNorm.mul, hu1, one_mul]
    exact lt_of_le_of_lt (RowData.pn_H_sub_one h)
      (pow_lt_pow_right_of_lt_one₀ (by norm_num) (by norm_num) h.2.1)
  obtain ⟨S, hS, _⟩ := RowData.contact h
  have hev := RowData.eval_contact S hS
  have hr2 : padicNorm 2 ((1 - R.u) * (Pq / Qq - Hq)) < (1 / 2) ^ R.d := by
    have e : Pq / Qq - Hq = -(R.q ^ R.M * aeval R.q S) / Qq := by
      rw [← hev]
      field_simp
      ring
    rw [padicNorm.mul, hu1, one_mul, e, padicNorm.div, padicNorm.neg, padicNorm.mul,
      RowData.pn_q_pow, ← pow_mul]
    have hS1 := RowData.pn_aeval_le (R := R) S
    have hpos : 0 < padicNorm 2 Qq := lt_of_le_of_lt (by positivity) hpnQ
    rw [div_lt_iff₀ hpos]
    have e2 : (1 / 2 : ℚ) ^ (R.a * R.M) = (1 / 2) ^ (R.a * R.M - R.d) * (1 / 2) ^ R.d := by
      rw [← pow_add]
      congr 1
      omega
    have h0 : 0 ≤ padicNorm 2 (aeval R.q S) := padicNorm.nonneg _
    calc (1 / 2 : ℚ) ^ (R.a * R.M) * padicNorm 2 (aeval R.q S) ≤ (1 / 2) ^ (R.a * R.M) * 1 :=
          mul_le_mul_of_nonneg_left hS1 (by positivity)
      _ = (1 / 2) ^ (R.a * R.M - R.d) * (1 / 2) ^ R.d := by rw [mul_one, e2]
      _ < padicNorm 2 Qq * (1 / 2) ^ R.d := by
          apply mul_lt_mul_of_pos_right hpnQ (by positivity)
      _ = (1 / 2) ^ R.d * padicNorm 2 Qq := mul_comm _ _
  -- `xi + 1 = u - (1-u)(H_M(q) - 1) - (1-u)(P(q)/Q(q) - H_M(q))`.
  have e : R.xi + 1 = R.u + (-((1 - R.u) * (Hq - 1)) + -((1 - R.u) * (Pq / Qq - Hq))) := by
    unfold RowData.xi
    ring
  have hrest : padicNorm 2 (-((1 - R.u) * (Hq - 1)) + -((1 - R.u) * (Pq / Qq - Hq))) <
      (1 / 2) ^ R.d := by
    apply lt_of_le_of_lt padicNorm.nonarchimedean
    rw [padicNorm.neg, padicNorm.neg]
    exact max_lt hr1 hr2
  rw [e, padicNorm.add_eq_max_of_ne, RowData.pn_u]
  · exact max_eq_left hrest.le
  · rw [RowData.pn_u]
    exact hrest.ne'

theorem rowDepth_holds : rowDepth := by
  intro R h C hC hgap
  have hw := R.pn_xi_add_one h C hC hgap
  have hd := h.1
  have hpos : (0 : ℚ) < (1 / 2) ^ R.d := by positivity
  have hw0 : R.xi + 1 ≠ 0 := by
    intro h0
    rw [h0, padicNorm.zero] at hw
    exact hpos.ne hw
  -- Exact depth.
  have hv : padicValRat 2 (R.xi + 1) = R.d := by
    rw [padicNorm.eq_zpow_of_nonzero hw0] at hw
    have e : (1 / 2 : ℚ) ^ R.d = ((2 : ℕ) : ℚ) ^ (-(R.d : ℤ)) := by
      rw [zpow_neg, zpow_natCast, one_div, inv_pow]
      norm_num
    rw [e] at hw
    have := (zpow_right_inj₀ (by norm_num) (by norm_num)).1 hw
    omega
  -- `xi` is 2-integral, so its reduced denominator is odd.
  have hxi1 : padicNorm 2 R.xi ≤ 1 := by
    have e : R.xi = (R.xi + 1) + -1 := by ring
    rw [e]
    apply le_trans padicNorm.nonarchimedean
    rw [padicNorm.neg, padicNorm.one, hw]
    exact max_le (pow_le_one₀ (by norm_num) (by norm_num)) le_rfl
  have hodd : Odd R.xi.den := by
    by_contra hne
    rw [Nat.not_odd_iff_even, even_iff_two_dvd] at hne
    have hnum : ¬ ((2 : ℕ) : ℤ) ∣ R.xi.num := by
      intro h2
      have h2' : 2 ∣ R.xi.num.natAbs := by
        have := Int.natAbs_dvd_natAbs.2 h2
        simpa using this
      have := Nat.dvd_gcd h2' hne
      rw [R.xi.reduced] at this
      omega
    have h1 : padicNorm 2 (R.xi.num : ℚ) = 1 := (padicNorm.int_eq_one_iff _).2 hnum
    have h2 : padicNorm 2 (R.xi.den : ℚ) < 1 := (padicNorm.nat_lt_one_iff _).2 hne
    have h3 : 0 < padicNorm 2 (R.xi.den : ℚ) :=
      lt_of_le_of_ne (padicNorm.nonneg _)
        (padicNorm.nonzero (by exact_mod_cast R.xi.den_nz)).symm
    rw [← Rat.num_div_den R.xi, padicNorm.div, h1] at hxi1
    rw [div_le_iff₀ h3] at hxi1
    linarith
  refine ⟨hv, hodd, ?_⟩
  -- Apply (2) to `xi` itself, then (1).
  have hden : (0 : ℤ) < (R.xi.den : ℤ) := by exact_mod_cast R.xi.den_pos
  have hodd' : Odd (R.xi.den : ℤ) := by exact_mod_cast hodd
  have e : ((R.xi.num : ℤ) : ℚ) / ((R.xi.den : ℤ) : ℚ) = R.xi := by
    push_cast
    exact Rat.num_div_den R.xi
  have hdep := depth_le R.d hd R.xi.num R.xi.den hden hodd' (by rw [e]; exact hv)
  rw [e] at hdep
  push_cast at hdep
  have hb := RowData.abs_xi_add_one_le h
  have hV := RowData.V_pos h
  rw [div_le_iff₀ hV]
  have : (0 : ℚ) ≤ R.xi.den := by positivity
  nlinarith

/-- L761: all four parts. -/
theorem claim : statement :=
  ⟨denominatorBound_holds, literalTest_holds, eventualNonvanishing_holds, rowDepth_holds⟩

end Collatz.L761
