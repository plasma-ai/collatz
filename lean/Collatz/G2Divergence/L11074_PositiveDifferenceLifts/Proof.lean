/-
Collatz/G2Divergence/L11074_PositiveDifferenceLifts/Proof.lean -- proof of
claim L11074.

Wiki claim: wiki/theory/g2_divergence/L11074_positive_difference_lifts (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Source pairing: the path is strictly increasing (`y_strictMono`), and the
  pairing of `B = F C` with `F = 1 - X^p` or `(1 - X)^d` regroups over the
  antidiagonal as `∑_j c_j T_j` with `T_j` the backward difference at
  `h + 1 - j` (`sum_antidiag_range`, `stateS_eq`); it is strictly positive
  because every `T_j` with `c_j ≠ 0` is (`pairing_pos`, `part_p`, `part_d`).
* Complete price: `B(x) = F(x) C(x) ≤ F(x) H` (`Bx_le`), `B(1) = 0` gives
  `Q = ‖B‖₁ / 2` and `‖B‖₁ ≤ ‖F‖₁ H` through the coefficientwise majorant
  `G` of `|F|` (`1 + X^p`, `(1 + X)^d`; `normOne_le`, `qMax_le`), so the price
  of L11065 is at most the stated bound (`price_le`).
* Rounding: the rational coordinates `α` exist by clearing denominators of
  `v` in the integer kernel basis (`exists_alpha`); the rounded vector is in
  the kernel, within `E_i` of `N v_i` coordinatewise, hence positive, and its
  mass is at most `N + B_mass / 2` with `N ≤ 1 + B_mass / (2 min v)`
  (`round_main`).
* Unbounded `K`: L11065's divisibility and tail bound (`part_main`) give
  `b^K ≤ S`, hence `1 ≤` the price bound (`one_le_U`); the log hypothesis and
  `h ≤ λ K` bound that by a fixed multiple of `exp(-ε K)` (`Z_bound`,
  `no_lift_core`), which is below one for large `K` (`eventually_lt_one`).
-/
import Collatz.G2Divergence.L11074_PositiveDifferenceLifts.Statement
import Collatz.G2Divergence.L11065_CompleteWeightedSourcePrice.Proof

namespace Collatz.L11074

open Collatz.L4796 Collatz.L11065

lemma mass_eq (C : Polynomial ℤ) : mass C = C.eval 1 := by
  unfold mass; rw [Polynomial.eval_eq_sum_range]; simp

lemma aeval_nonneg_le (C : Polynomial ℤ) (hC : ∀ j, 0 ≤ C.coeff j) {x : ℝ} (hx0 : 0 ≤ x)
    (hx1 : x ≤ 1) : 0 ≤ Polynomial.aeval x C ∧ Polynomial.aeval x C ≤ (mass C : ℝ) := by
  rw [Polynomial.aeval_eq_sum_range]; unfold mass; push_cast
  have hc : ∀ j, (0 : ℝ) ≤ C.coeff j := fun j => by exact_mod_cast hC j
  constructor
  · exact Finset.sum_nonneg fun j _ => by
      rw [zsmul_eq_mul]; exact mul_nonneg (hc j) (pow_nonneg hx0 j)
  · refine Finset.sum_le_sum fun j _ => ?_
    rw [zsmul_eq_mul]
    exact mul_le_of_le_one_right (hc j) (pow_le_one₀ hx0 hx1)

lemma polyB_eq {h : ℕ} {B : Polynomial ℤ} (hB : B.natDegree ≤ h) : polyB h B.coeff = B := by
  unfold polyB
  conv_rhs => rw [Polynomial.as_sum_range' B (h + 1) (by omega)]
  exact Finset.sum_congr rfl fun i _ => Polynomial.C_mul_X_pow_eq_monomial

lemma mass_pos {C : Polynomial ℤ} (hC0 : C ≠ 0) (hC : ∀ j, 0 ≤ C.coeff j) : 1 ≤ mass C := by
  have hl : C.coeff C.natDegree ≠ 0 := by
    have := Polynomial.leadingCoeff_ne_zero.2 hC0
    exact this
  have h1 : 1 ≤ C.coeff C.natDegree := by
    have := hC C.natDegree; omega
  calc (1 : ℤ) ≤ C.coeff C.natDegree := h1
    _ ≤ mass C := by
      unfold mass
      exact Finset.single_le_sum (f := fun j => C.coeff j) (fun j _ => hC j)
        (Finset.mem_range.2 (Nat.lt_succ_self _))

lemma coeff_abs_le {F G C : Polynomial ℤ} (hC : ∀ j, 0 ≤ C.coeff j)
    (hFG : ∀ k, |F.coeff k| ≤ G.coeff k) (i : ℕ) :
    |(F * C).coeff i| ≤ (G * C).coeff i := by
  rw [Polynomial.coeff_mul, Polynomial.coeff_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun x _ => ?_)
  rw [abs_mul, abs_of_nonneg (hC x.2)]
  exact mul_le_mul_of_nonneg_right (hFG x.1) (hC x.2)

lemma natDegree_GC_le {F G C : Polynomial ℤ} {h : ℕ} (hF : F ≠ 0) (hC0 : C ≠ 0)
    (hG : G.natDegree ≤ F.natDegree) (hB : (F * C).natDegree ≤ h) :
    (G * C).natDegree ≤ h := by
  rw [Polynomial.natDegree_mul hF hC0] at hB
  exact (Polynomial.natDegree_mul_le.trans (by omega))

lemma normOne_le {F G C : Polynomial ℤ} {h : ℕ} (hF : F ≠ 0) (hC0 : C ≠ 0)
    (hC : ∀ j, 0 ≤ C.coeff j) (hFG : ∀ k, |F.coeff k| ≤ G.coeff k)
    (hG : G.natDegree ≤ F.natDegree) (hB : (F * C).natDegree ≤ h) :
    normOne h (F * C).coeff ≤ ((G.eval 1 : ℤ) : ℝ) * (mass C : ℝ) := by
  have hGC := natDegree_GC_le hF hC0 hG hB
  have h1 : ∑ i ∈ Finset.range (h + 1), |(F * C).coeff i| ≤ G.eval 1 * mass C := by
    calc ∑ i ∈ Finset.range (h + 1), |(F * C).coeff i|
        ≤ ∑ i ∈ Finset.range (h + 1), (G * C).coeff i :=
          Finset.sum_le_sum fun i _ => coeff_abs_le hC hFG i
      _ = (G * C).eval 1 := by
          rw [Polynomial.eval_eq_sum_range' (n := h + 1) (by omega)]; simp
      _ = G.eval 1 * mass C := by rw [Polynomial.eval_mul, mass_eq]
  unfold normOne
  have : ∑ i ∈ Finset.range (h + 1), |(((F * C).coeff i : ℤ) : ℝ)|
      = ((∑ i ∈ Finset.range (h + 1), |(F * C).coeff i| : ℤ) : ℝ) := by
    push_cast; rfl
  rw [this]
  exact_mod_cast h1

lemma qMax_le {F G C : Polynomial ℤ} {h : ℕ} (hF : F ≠ 0) (hC0 : C ≠ 0)
    (hC : ∀ j, 0 ≤ C.coeff j) (hFG : ∀ k, |F.coeff k| ≤ G.coeff k)
    (hG : G.natDegree ≤ F.natDegree) (hB : (F * C).natDegree ≤ h) (hF1 : F.eval 1 = 0) :
    qMax h (F * C).coeff ≤ ((G.eval 1 : ℤ) : ℝ) / 2 * (mass C : ℝ) := by
  have h0 : ∑ i ∈ Finset.range (h + 1), ((F * C).coeff i : ℝ) = 0 := by
    have : ∑ i ∈ Finset.range (h + 1), (F * C).coeff i = 0 := by
      have := Polynomial.eval_eq_sum_range' (p := F * C) (n := h + 1) (by omega) 1
      simp only [one_pow, mul_one] at this
      rw [← this, Polynomial.eval_mul, hF1, zero_mul]
    exact_mod_cast this
  have h1 := pos_sub_neg h (F * C).coeff
  have h2 := pos_add_neg h (F * C).coeff
  have h3 := normOne_le hF hC0 hC hFG hG hB
  rw [qMax_eq]
  rw [h0] at h1
  have : posP h (F * C).coeff = negP h (F * C).coeff := by linarith
  rw [← this, max_self]
  linarith

lemma Bx_le {F C : Polynomial ℤ} (hC : ∀ j, 0 ≤ C.coeff j) {x : ℝ} (hx0 : 0 ≤ x)
    (hx1 : x ≤ 1) (hFx : 0 ≤ Polynomial.aeval x F) :
    0 ≤ Polynomial.aeval x (F * C) ∧
      Polynomial.aeval x (F * C) ≤ Polynomial.aeval x F * (mass C : ℝ) := by
  obtain ⟨h1, h2⟩ := aeval_nonneg_le C hC hx0 hx1
  rw [map_mul]
  exact ⟨mul_nonneg hFx h1, mul_le_mul_of_nonneg_left h2 hFx⟩

lemma price_le {a b M : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ} {F G C : Polynomial ℤ} {h K : ℕ}
    (hba : b < a) (hb0 : 0 < b) (hM : 0 < M) (hξ : 0 ≤ xiReal a b M y e)
    (hF : F ≠ 0) (hC0 : C ≠ 0) (hC : ∀ j, 0 ≤ C.coeff j)
    (hFG : ∀ k, |F.coeff k| ≤ G.coeff k) (hG : G.natDegree ≤ F.natDegree)
    (hB : (F * C).natDegree ≤ h) (hF1 : F.eval 1 = 0)
    (hFx : 0 ≤ Polynomial.aeval ((b : ℝ) / a) F) :
    price a b M y e h K (F * C)
      ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1) * Polynomial.aeval ((b : ℝ) / a) F
            * (mass C : ℝ) / (b : ℝ) ^ K
        + ((M : ℝ) / (a - b)) * (((G.eval 1 : ℤ) : ℝ) / 2) * (mass C : ℝ) / (a : ℝ) ^ K := by
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have hb0' : (0 : ℝ) < b := by exact_mod_cast hb0
  have hab : (0 : ℝ) < (a : ℝ) - b := by
    have : (b : ℝ) < a := by exact_mod_cast hba
    linarith
  have hM0 : (0 : ℝ) < M := by exact_mod_cast hM
  have hx0 : 0 ≤ (b : ℝ) / a := by positivity
  have hx1 : (b : ℝ) / a ≤ 1 := by
    rw [div_le_one ha0]; exact_mod_cast hba.le
  obtain ⟨hB0, hB1⟩ := Bx_le hC hx0 hx1 hFx
  have hq : |qVal a b h (F * C).coeff|
      = (a : ℝ) ^ h * Polynomial.aeval ((b : ℝ) / a) (F * C) := by
    unfold qVal
    rw [polyB_eq hB, abs_of_nonneg (mul_nonneg (by positivity) hB0)]
  have hQ := qMax_le hF hC0 hC hFG hG hB hF1
  unfold price
  rw [hq]
  have hc : 0 ≤ (M : ℝ) / (a - b) := by positivity
  have e1 : xiReal a b M y e * a * ((a : ℝ) ^ h * Polynomial.aeval ((b : ℝ) / a) (F * C))
        / (b : ℝ) ^ (h + K + 1)
      = xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1)
        * Polynomial.aeval ((b : ℝ) / a) (F * C) / (b : ℝ) ^ K := by
    rw [div_pow]; field_simp; ring
  rw [e1]
  refine add_le_add (div_le_div_of_nonneg_right ?_ (by positivity))
    (div_le_div_of_nonneg_right ?_ (by positivity))
  · calc xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1) * Polynomial.aeval ((b : ℝ) / a) (F * C)
        ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1)
            * (Polynomial.aeval ((b : ℝ) / a) F * (mass C : ℝ)) :=
          mul_le_mul_of_nonneg_left hB1 (by positivity)
      _ = _ := by ring
  · rw [mul_assoc]; exact mul_le_mul_of_nonneg_left hQ hc

lemma sum_antidiag_range (f : ℕ → ℕ → ℤ) (h : ℕ) :
    ∑ i ∈ Finset.range (h + 1), ∑ p ∈ Finset.HasAntidiagonal.antidiagonal i, f p.1 p.2
      = ∑ j ∈ Finset.range (h + 1), ∑ k ∈ Finset.range (h + 1 - j), f j k := by
  rw [Finset.sum_sigma', Finset.sum_sigma']
  refine Finset.sum_bij' (fun x _ => ⟨x.2.1, x.2.2⟩) (fun x _ => ⟨x.1 + x.2, (x.1, x.2)⟩)
    ?_ ?_ ?_ ?_ ?_
  · rintro ⟨i, j, k⟩ hx
    simp only [Finset.mem_sigma, Finset.mem_range, Finset.HasAntidiagonal.mem_antidiagonal] at hx ⊢
    omega
  · rintro ⟨j, k⟩ hx
    simp only [Finset.mem_sigma, Finset.mem_range, Finset.HasAntidiagonal.mem_antidiagonal] at hx ⊢
    exact ⟨by omega, trivial⟩
  · rintro ⟨i, j, k⟩ hx
    simp only [Finset.mem_sigma, Finset.mem_range, Finset.HasAntidiagonal.mem_antidiagonal] at hx
    simp only [Sigma.mk.injEq, heq_eq_eq, and_true]
    omega
  · rintro ⟨j, k⟩ hx
    rfl
  · rintro ⟨i, j, k⟩ hx
    rfl

lemma stateS_eq {F C : Polynomial ℤ} {h : ℕ} (y : ℕ → ℤ) :
    stateS h (F * C).coeff y (h + 1)
      = ∑ j ∈ Finset.range (h + 1), C.coeff j
          * ∑ k ∈ Finset.range (h + 1 - j), F.coeff k * y (h + 1 - j - k) := by
  unfold stateS
  have : ∀ i ∈ Finset.range (h + 1), (F * C).coeff i * y (h + 1 - i)
      = ∑ p ∈ Finset.HasAntidiagonal.antidiagonal i, C.coeff p.1 * F.coeff p.2 * y (h + 1 - p.1 - p.2) := by
    intro i _
    rw [mul_comm F C, Polynomial.coeff_mul, Finset.sum_mul]
    refine Finset.sum_congr rfl fun p hp => ?_
    rw [Finset.HasAntidiagonal.mem_antidiagonal] at hp
    have : h + 1 - i = h + 1 - p.1 - p.2 := by omega
    rw [this]
  rw [Finset.sum_congr rfl this, sum_antidiag_range (fun j k => C.coeff j * F.coeff k * y (h + 1 - j - k))]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  ring

lemma pairing_pos {F C : Polynomial ℤ} {h : ℕ} {y : ℕ → ℤ} (hF : F ≠ 0) (hC0 : C ≠ 0)
    (hC : ∀ j, 0 ≤ C.coeff j) (hB : (F * C).natDegree ≤ h)
    (hT : ∀ j, C.coeff j ≠ 0 →
      0 < ∑ k ∈ Finset.range (F.natDegree + 1), F.coeff k * y (h + 1 - j - k)) :
    0 < stateS h (F * C).coeff y (h + 1) := by
  rw [Polynomial.natDegree_mul hF hC0] at hB
  rw [stateS_eq]
  have hinner : ∀ j, C.coeff j ≠ 0 →
      ∑ k ∈ Finset.range (h + 1 - j), F.coeff k * y (h + 1 - j - k)
        = ∑ k ∈ Finset.range (F.natDegree + 1), F.coeff k * y (h + 1 - j - k) := by
    intro j hj
    have hjd : j ≤ C.natDegree := Polynomial.le_natDegree_of_ne_zero hj
    symm
    refine Finset.sum_subset (fun k hk => ?_) fun k hk hk' => ?_
    · simp only [Finset.mem_range] at hk ⊢; omega
    · simp only [Finset.mem_range, not_lt] at hk'
      rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by omega), zero_mul]
  refine Finset.sum_pos' (fun j _ => ?_) ⟨C.natDegree, ?_, ?_⟩
  · by_cases hj : C.coeff j = 0
    · simp [hj]
    · rw [hinner j hj]
      exact mul_nonneg (hC j) (hT j hj).le
  · simp only [Finset.mem_range]; omega
  · have hj : C.coeff C.natDegree ≠ 0 := Polynomial.leadingCoeff_ne_zero.2 hC0
    rw [hinner _ hj]
    exact mul_pos (lt_of_le_of_ne (hC _) (Ne.symm hj)) (hT _ hj)

lemma y_strictMono {a b M : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ} (hba : b < a)
    (hp : ∀ n, IsPath a b M y e n) (hpos : ∀ n, 0 < y n) : StrictMono y := by
  refine strictMono_nat_of_lt_succ fun n => ?_
  obtain ⟨_, hrec⟩ := hp (n + 1) n (by omega)
  have h1 := hpos n
  have h2 : (b : ℤ) < a := by exact_mod_cast hba
  have h3 : (0 : ℤ) ≤ M * e n := by positivity
  by_contra hcon
  have hcon := not_lt.1 hcon
  nlinarith

lemma coeff_pFactor (p k : ℕ) :
    (pFactor p).coeff k = (if k = 0 then 1 else 0) - (if k = p then 1 else 0) := by
  simp [pFactor, Polynomial.coeff_one, Polynomial.coeff_X_pow]

lemma natDegree_pFactor {p : ℕ} (hp : 1 ≤ p) : (pFactor p).natDegree = p := by
  unfold pFactor
  rw [Polynomial.natDegree_sub_eq_right_of_natDegree_lt] <;> simp; omega

lemma pFactor_ne_zero {p : ℕ} (hp : 1 ≤ p) : pFactor p ≠ 0 := by
  intro h0
  have := natDegree_pFactor hp
  rw [h0] at this
  simp at this; omega

lemma coeff_dFactor (d k : ℕ) : (dFactor d).coeff k = (-1) ^ k * (d.choose k : ℤ) := by
  have : (1 - Polynomial.X : Polynomial ℤ) ^ d = ∑ m ∈ Finset.range (d + 1),
      Polynomial.C ((-1) ^ m * (d.choose m : ℤ)) * Polynomial.X ^ m := by
    rw [sub_eq_neg_add, add_pow]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [one_pow, mul_one, neg_eq_neg_one_mul, mul_pow, map_mul, map_pow, map_neg, map_one,
      map_natCast]
    ring
  unfold dFactor
  rw [this, Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow, mul_ite, mul_one, mul_zero]
  by_cases hk : k ≤ d
  · rw [Finset.sum_ite_eq]
    simp [Nat.lt_succ_of_le hk]
  · rw [Finset.sum_eq_zero fun m hm => ?_, Nat.choose_eq_zero_of_lt (by omega)]
    · simp
    · have := Finset.mem_range.1 hm
      simp only [ite_eq_right_iff]; intro hh; omega

lemma natDegree_dFactor {d : ℕ} : (dFactor d).natDegree = d := by
  unfold dFactor
  rw [Polynomial.natDegree_pow, Polynomial.natDegree_sub_eq_right_of_natDegree_lt] <;> simp

lemma dFactor_ne_zero {d : ℕ} (hd : 1 ≤ d) : dFactor d ≠ 0 := by
  intro h0
  have := natDegree_dFactor (d := d)
  rw [h0] at this
  simp at this; omega

lemma pFactor_FG {p : ℕ} (hp : 1 ≤ p) (k : ℕ) :
    |(pFactor p).coeff k| ≤ (1 + Polynomial.X ^ p : Polynomial ℤ).coeff k := by
  rw [coeff_pFactor, Polynomial.coeff_add, Polynomial.coeff_one, Polynomial.coeff_X_pow]
  by_cases hk0 : k = 0
  · subst hk0
    have hp0 : (0 : ℕ) ≠ p := by omega
    simp [hp0]
  · by_cases hkp : k = p
    · subst hkp; simp [hk0]
    · simp [hk0, hkp]

lemma pFactor_G {p : ℕ} (hp : 1 ≤ p) :
    (1 + Polynomial.X ^ p : Polynomial ℤ).natDegree ≤ (pFactor p).natDegree := by
  rw [natDegree_pFactor hp]
  exact Polynomial.natDegree_add_le_of_degree_le (by simp) (by simp)

lemma pFactor_one (p : ℕ) : (pFactor p).eval 1 = 0 := by simp [pFactor]

lemma pFactor_aeval (p : ℕ) (x : ℝ) : Polynomial.aeval x (pFactor p) = 1 - x ^ p := by
  simp [pFactor]

lemma pG_eval (p : ℕ) : (((1 + Polynomial.X ^ p : Polynomial ℤ).eval 1 : ℤ) : ℝ) / 2 = 1 := by
  simp

lemma dFactor_FG (d k : ℕ) :
    |(dFactor d).coeff k| ≤ ((1 + Polynomial.X) ^ d : Polynomial ℤ).coeff k := by
  rw [coeff_dFactor, Polynomial.coeff_one_add_X_pow, abs_mul, abs_pow, abs_neg, abs_one,
    one_pow, one_mul]
  simp

lemma dFactor_G (d : ℕ) :
    ((1 + Polynomial.X) ^ d : Polynomial ℤ).natDegree ≤ (dFactor d).natDegree := by
  rw [natDegree_dFactor]
  have h1 : (1 + Polynomial.X : Polynomial ℤ).natDegree ≤ 1 :=
    Polynomial.natDegree_add_le_of_degree_le (by simp) (by simp)
  have := Polynomial.natDegree_pow_le_of_le d h1
  rwa [mul_one] at this

lemma dFactor_one {d : ℕ} (hd : 1 ≤ d) : (dFactor d).eval 1 = 0 := by
  have : d ≠ 0 := by omega
  simp [dFactor, this]

lemma dFactor_aeval (d : ℕ) (x : ℝ) : Polynomial.aeval x (dFactor d) = (1 - x) ^ d := by
  simp [dFactor]

lemma dG_eval {d : ℕ} (hd : 1 ≤ d) :
    (((((1 + Polynomial.X) ^ d : Polynomial ℤ)).eval 1 : ℤ) : ℝ) / 2 = 2 ^ (d - 1) := by
  obtain ⟨d', rfl⟩ : ∃ d', d = d' + 1 := ⟨d - 1, by omega⟩
  simp [pow_succ]

lemma unit_interval {a b : ℕ} (hba : b < a) :
    0 ≤ (b : ℝ) / a ∧ (b : ℝ) / a ≤ 1 := by
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  refine ⟨by positivity, ?_⟩
  rw [div_le_one ha0]; exact_mod_cast hba.le

lemma part_p {a b M : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ} (hba : b < a) (hb0 : 0 < b) (hM : 0 < M)
    (hp : ∀ n, IsPath a b M y e n) (hpos : ∀ n, 0 < y n) {h K p : ℕ} {C : Polynomial ℤ}
    (hL : PLift e h K p C) :
    0 < stateS h (pFactor p * C).coeff y (h + 1) ∧
      price a b M y e h K (pFactor p * C)
        ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1) * (1 - ((b : ℝ) / a) ^ p)
              * (mass C : ℝ) / (b : ℝ) ^ K
          + ((M : ℝ) / (a - b)) * (mass C : ℝ) / (a : ℝ) ^ K := by
  obtain ⟨-, hp1, hph, hC0, hC, hB, -⟩ := hL
  have hF := pFactor_ne_zero hp1
  have hdeg := natDegree_pFactor hp1
  obtain ⟨hx0, hx1⟩ := unit_interval hba
  have hξ := xi_nonneg hba hb0 hM hp hpos
  constructor
  · refine pairing_pos hF hC0 hC hB fun j hj => ?_
    rw [hdeg]
    have hmul := Polynomial.natDegree_mul hF hC0
    have hjd : j ≤ C.natDegree := Polynomial.le_natDegree_of_ne_zero hj
    have hsum : ∑ k ∈ Finset.range (p + 1), (pFactor p).coeff k * y (h + 1 - j - k)
        = y (h + 1 - j) - y (h + 1 - j - p) := by
      simp [coeff_pFactor, sub_mul, Finset.sum_sub_distrib, ite_mul]
    rw [hsum, sub_pos]
    exact y_strictMono hba hp hpos (by omega)
  · have := price_le (y := y) (e := e) (G := (1 + Polynomial.X ^ p : Polynomial ℤ)) (K := K)
      hba hb0 hM hξ hF hC0 hC (pFactor_FG hp1) (pFactor_G hp1) hB (pFactor_one p)
      (by rw [pFactor_aeval]; exact sub_nonneg.2 (pow_le_one₀ hx0 hx1))
    rw [pFactor_aeval, pG_eval, mul_one] at this
    exact this

lemma part_d {a b M : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ} (hba : b < a) (hb0 : 0 < b) (hM : 0 < M)
    (hp : ∀ n, IsPath a b M y e n) (hpos : ∀ n, 0 < y n) {h K d : ℕ} {C : Polynomial ℤ}
    (hL : DLift y e h K d C) :
    0 < stateS h (dFactor d * C).coeff y (h + 1) ∧
      price a b M y e h K (dFactor d * C)
        ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1) * (1 - (b : ℝ) / a) ^ d
              * (mass C : ℝ) / (b : ℝ) ^ K
          + ((M : ℝ) / (a - b)) * 2 ^ (d - 1) * (mass C : ℝ) / (a : ℝ) ^ K := by
  obtain ⟨hd1, hdh, hC0, hC, hB, -, hsupp⟩ := hL
  have hF := dFactor_ne_zero hd1
  have hdeg := natDegree_dFactor (d := d)
  obtain ⟨hx0, hx1⟩ := unit_interval hba
  have hξ := xi_nonneg hba hb0 hM hp hpos
  constructor
  · refine pairing_pos hF hC0 hC hB fun j hj => ?_
    rw [hdeg]
    simp only [coeff_dFactor]
    exact hsupp j hj
  · have := price_le (y := y) (e := e) (G := ((1 + Polynomial.X) ^ d : Polynomial ℤ)) (K := K)
      hba hb0 hM hξ hF hC0 hC (dFactor_FG d) (dFactor_G d) hB (dFactor_one hd1)
      (by rw [dFactor_aeval]; exact pow_nonneg (sub_nonneg.2 hx1) d)
    rw [dFactor_aeval, dG_eval hd1] at this
    exact this

lemma mulVec_comb {n m d : ℕ} (Δ : Matrix (Fin n) (Fin m) ℤ) (z : Fin d → Fin m → ℤ)
    (hz : ∀ j, Δ.mulVec (z j) = 0) (k : Fin d → ℤ) :
    Δ.mulVec (fun i => ∑ j, k j * z j i) = 0 := by
  funext r
  have : ∀ j, ∑ i, Δ r i * z j i = 0 := fun j => by
    have := congrFun (hz j) r
    simpa [Matrix.mulVec, dotProduct] using this
  simp only [Matrix.mulVec, dotProduct, Pi.zero_apply]
  calc ∑ i, Δ r i * ∑ j, k j * z j i = ∑ j, k j * ∑ i, Δ r i * z j i := by
        simp only [Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
        ring
    _ = 0 := Finset.sum_eq_zero fun j _ => by rw [this j, mul_zero]

lemma exists_alpha {n m d : ℕ} (Δ : Matrix (Fin n) (Fin m) ℤ) (z : Fin d → Fin m → ℤ)
    (v : Fin m → ℚ) (hv : (Δ.map (Int.cast : ℤ → ℚ)).mulVec v = 0)
    (hspan : ∀ w : Fin m → ℤ, Δ.mulVec w = 0 → w ∈ Submodule.span ℤ (Set.range z)) :
    ∃ α : Fin d → ℚ, ∀ i, v i = ∑ j, α j * z j i := by
  set D : ℕ := ∏ i, (v i).den with hD
  have hDpos : 0 < D := Finset.prod_pos fun i _ => (v i).den_pos
  have hDv : ∀ i, ∃ w : ℤ, (w : ℚ) = D * v i := by
    intro i
    obtain ⟨c, hc⟩ : (v i).den ∣ D := Finset.dvd_prod_of_mem _ (Finset.mem_univ i)
    refine ⟨(v i).num * c, ?_⟩
    have h3 : v i * (v i).den = (v i).num := Rat.mul_den_eq_num _
    rw [hc]
    push_cast
    rw [← h3]
    ring
  choose w hw using hDv
  have hker : Δ.mulVec w = 0 := by
    funext r
    have h1 := congrFun hv r
    simp only [Matrix.mulVec, dotProduct, Matrix.map_apply, Pi.zero_apply] at h1 ⊢
    have h2 : ((∑ i, Δ r i * w i : ℤ) : ℚ) = 0 := by
      push_cast
      calc ∑ i, (Δ r i : ℚ) * w i = ∑ i, (D : ℚ) * ((Δ r i : ℚ) * v i) :=
            Finset.sum_congr rfl fun i _ => by rw [hw i]; ring
        _ = 0 := by rw [← Finset.mul_sum, h1, mul_zero]
    exact_mod_cast h2
  obtain ⟨c, hc⟩ := (Submodule.mem_span_range_iff_exists_fun ℤ).1 (hspan w hker)
  refine ⟨fun j => (c j : ℚ) / D, fun i => ?_⟩
  have hD0 : (D : ℚ) ≠ 0 := by exact_mod_cast hDpos.ne'
  have h1 : (w i : ℚ) = ∑ j, (c j : ℚ) * z j i := by
    have := congrFun hc i
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at this
    rw [← this]; push_cast; rfl
  have h2 : v i = (w i : ℚ) / D := by rw [hw i]; field_simp
  rw [h2, h1, Finset.sum_div]
  exact Finset.sum_congr rfl fun j _ => by ring

lemma round_main {n m d : ℕ} (Δ : Matrix (Fin n) (Fin m) ℤ) (z : Fin d → Fin m → ℤ)
    (v : Fin m → ℚ) (hvpos : ∀ i, 0 < v i) (hsum : ∑ i, v i = 1)
    (hz : ∀ j, Δ.mulVec (z j) = 0) (α : Fin d → ℚ) (hα : ∀ i, v i = ∑ j, α j * z j i)
    (δ : ℚ) (N : ℤ) (hδ : ∀ i, δ ≤ v i) (hδ' : ∃ i, v i = δ)
    (hN1 : ∀ i, (∑ j, |(z j i : ℚ)|) / 2 / v i < N)
    (hN2 : ∃ i, (N : ℚ) - 1 ≤ (∑ j, |(z j i : ℚ)|) / 2 / v i)
    (k : Fin d → ℤ) (hk : ∀ j, |(k j : ℚ) - N * α j| ≤ 1 / 2) :
    Δ.mulVec (fun i => ∑ j, k j * z j i) = 0 ∧
      (∀ i, 0 < ∑ j, k j * z j i) ∧
      ((∑ i, ∑ j, k j * z j i : ℤ) : ℚ)
        ≤ 1 + ((∑ j, ∑ i, |z j i| : ℤ) : ℚ) * (1 + 1 / δ) / 2 := by
  set E : Fin m → ℚ := fun i => (∑ j, |(z j i : ℚ)|) / 2 with hE
  have hE0 : ∀ i, 0 ≤ E i := fun i => by
    simp only [hE]; positivity
  have hdev : ∀ i, |((∑ j, k j * z j i : ℤ) : ℚ) - N * v i| ≤ E i := by
    intro i
    have h1 : ((∑ j, k j * z j i : ℤ) : ℚ) - N * v i
        = ∑ j, ((k j : ℚ) - N * α j) * z j i := by
      rw [hα i]
      push_cast
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun j _ => by ring
    rw [h1]
    calc |∑ j, ((k j : ℚ) - N * α j) * z j i|
        ≤ ∑ j, |((k j : ℚ) - N * α j) * z j i| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ j, (1 / 2) * |(z j i : ℚ)| := by
          refine Finset.sum_le_sum fun j _ => ?_
          rw [abs_mul]
          exact mul_le_mul_of_nonneg_right (hk j) (abs_nonneg _)
      _ = E i := by
          simp only [hE]; rw [← Finset.mul_sum]; ring
  have hEN : ∀ i, E i < N * v i := fun i => by
    have := hN1 i
    rw [div_lt_iff₀ (hvpos i)] at this
    exact this
  refine ⟨mulVec_comb Δ z hz k, fun i => ?_, ?_⟩
  · have h1 := hdev i
    have h2 := hEN i
    have h3 : (0 : ℚ) < ((∑ j, k j * z j i : ℤ) : ℚ) := by
      have := (abs_le.1 h1).1
      linarith
    exact_mod_cast h3
  · obtain ⟨i0, hi0⟩ := hN2
    obtain ⟨i1, hi1⟩ := hδ'
    have hδpos : 0 < δ := hi1 ▸ hvpos i1
    set B : ℚ := ((∑ j, ∑ i, |z j i| : ℤ) : ℚ) with hB
    have hEsum : ∑ i, E i = B / 2 := by
      simp only [hE, hB]
      push_cast
      rw [← Finset.sum_div, Finset.sum_comm]
    have hcast : ((∑ i, ∑ j, k j * z j i : ℤ) : ℚ) = ∑ i, ((∑ j, k j * z j i : ℤ) : ℚ) := by
      push_cast; rfl
    have h1 : ∑ i, ((∑ j, k j * z j i : ℤ) : ℚ) ≤ N + B / 2 := by
      calc ∑ i, ((∑ j, k j * z j i : ℤ) : ℚ) ≤ ∑ i, (N * v i + E i) :=
            Finset.sum_le_sum fun i _ => by
              have := (abs_le.1 (hdev i)).2
              linarith
        _ = N + B / 2 := by
            rw [Finset.sum_add_distrib, ← Finset.mul_sum, hsum, hEsum]; ring
    have hE0le : E i0 ≤ B / 2 := by
      rw [← hEsum]
      exact Finset.single_le_sum (f := E) (fun i _ => hE0 i) (Finset.mem_univ i0)
    have h2 : E i0 / v i0 ≤ B / 2 / δ := by
      calc E i0 / v i0 ≤ E i0 / δ :=
            div_le_div_of_nonneg_left (hE0 i0) hδpos (hδ i0)
        _ ≤ B / 2 / δ := div_le_div_of_nonneg_right hE0le hδpos.le
    have h3 : (N : ℚ) ≤ 1 + B / 2 / δ := by
      have : E i0 / v i0 = (∑ j, |(z j i0 : ℚ)|) / 2 / v i0 := rfl
      linarith
    rw [hcast]
    calc ∑ i, ((∑ j, k j * z j i : ℤ) : ℚ) ≤ N + B / 2 := h1
      _ ≤ 1 + B / 2 / δ + B / 2 := by linarith
      _ = 1 + B * (1 + 1 / δ) / 2 := by field_simp; ring

lemma one_le_U {a b t M : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ} (hb : b = 2 ^ t) (hba : b < a)
    (ha : Odd a) (hM : 0 < M) (hp : ∀ n, IsPath a b M y e n) (hpos : ∀ n, 0 < y n)
    {F G C : Polynomial ℤ} {h K : ℕ} (hF : F ≠ 0) (hC0 : C ≠ 0) (hC : ∀ j, 0 ≤ C.coeff j)
    (hFG : ∀ k, |F.coeff k| ≤ G.coeff k) (hG : G.natDegree ≤ F.natDegree)
    (hB : (F * C).natDegree ≤ h) (hF1 : F.eval 1 = 0)
    (hFx : 0 ≤ Polynomial.aeval ((b : ℝ) / a) F) (hcont : contacts e h K (F * C))
    (hS : 0 < stateS h (F * C).coeff y (h + 1)) :
    1 ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1) * Polynomial.aeval ((b : ℝ) / a) F
            * (mass C : ℝ) / (b : ℝ) ^ K
        + ((M : ℝ) / (a - b)) * (((G.eval 1 : ℤ) : ℝ) / 2) * (mass C : ℝ) / (a : ℝ) ^ K := by
  have hb0 : 0 < b := by rw [hb]; positivity
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have hb0' : (0 : ℝ) < b := by exact_mod_cast hb0
  have hab : (0 : ℝ) < (a : ℝ) - b := by
    have : (b : ℝ) < a := by exact_mod_cast hba
    linarith
  have hM0 : (0 : ℝ) < M := by exact_mod_cast hM
  have hx0 : 0 ≤ (b : ℝ) / a := by positivity
  have hx1 : (b : ℝ) / a ≤ 1 := by
    rw [div_le_one ha0]; exact_mod_cast hba.le
  have hξ := xi_nonneg hba hb0 hM hp hpos
  obtain ⟨hdvd, hmain, -, -⟩ := part_main (ℓ := h + K + 1) hb hba ha hM hp hpos h
    (F * C).coeff (by omega) hcont
  have hk : h + K + 1 - h - 1 = K := by omega
  rw [hk] at hdvd hmain
  have hS1 : (b : ℤ) ^ K ≤ stateS h (F * C).coeff y (h + 1) :=
    Int.le_of_dvd hS hdvd
  have hS2 : (b : ℝ) ^ K ≤ |(stateS h (F * C).coeff y (h + 1) : ℝ)| := by
    have : ((b : ℤ) ^ K : ℤ) ≤ (stateS h (F * C).coeff y (h + 1)) := hS1
    have h2 : (((b : ℤ) ^ K : ℤ) : ℝ) ≤ ((stateS h (F * C).coeff y (h + 1) : ℤ) : ℝ) := by
      exact_mod_cast this
    push_cast at h2
    exact h2.trans (le_abs_self _)
  obtain ⟨hB0, hB1⟩ := Bx_le hC hx0 hx1 hFx
  rw [polyB_eq hB, abs_of_nonneg hB0] at hmain
  have hQ := qMax_le hF hC0 hC hFG hG hB hF1
  have hc : 0 ≤ (M : ℝ) / (a - b) := by positivity
  have h3 : (b : ℝ) ^ K ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1)
        * (Polynomial.aeval ((b : ℝ) / a) F * (mass C : ℝ))
      + ((M : ℝ) / (a - b)) * ((b : ℝ) / a) ^ K * (((G.eval 1 : ℤ) : ℝ) / 2 * (mass C : ℝ)) := by
    refine hS2.trans (hmain.trans (add_le_add ?_ ?_))
    · exact mul_le_mul_of_nonneg_left hB1 (by positivity)
    · exact mul_le_mul_of_nonneg_left hQ (by positivity)
  have hbK : (0 : ℝ) < (b : ℝ) ^ K := by positivity
  have haK : (0 : ℝ) < (a : ℝ) ^ K := by positivity
  rw [← div_le_div_iff_of_pos_right hbK] at h3
  rw [div_self hbK.ne'] at h3
  refine h3.trans (le_of_eq ?_)
  rw [add_div]
  congr 1
  · ring
  · rw [div_pow]; field_simp

lemma eventually_lt_one {A eps : ℝ} (heps : 0 < eps) :
    ∃ K0 : ℕ, ∀ K : ℕ, K0 ≤ K → A * Real.exp (-eps * K) < 1 := by
  refine ⟨⌈A / eps⌉₊ + 1, fun K hK => ?_⟩
  have h1 : A / eps ≤ (K : ℝ) - 1 := by
    have : (⌈A / eps⌉₊ : ℝ) + 1 ≤ K := by exact_mod_cast hK
    linarith [Nat.le_ceil (A / eps)]
  have h2 : A + eps ≤ eps * K := by
    have := (div_le_iff₀ heps).1 h1
    nlinarith
  have h3 : 1 + eps * K ≤ Real.exp (eps * K) := by linarith [Real.add_one_le_exp (eps * K)]
  have hpos : 0 < Real.exp (eps * K) := Real.exp_pos _
  rw [neg_mul, Real.exp_neg, ← div_eq_mul_inv, div_lt_one hpos]
  linarith

lemma Z_bound {r B H lam eps : ℝ} {h K : ℕ} (hr : 1 ≤ r) (hB : 0 < B) (hH : 0 < H)
    (hhK : (h : ℝ) ≤ lam * K)
    (hlog : Real.log H ≤ K * (Real.log B - lam * Real.log r - eps)) :
    r ^ (h + 1) * H / B ^ K ≤ r * Real.exp (-eps * K) := by
  have hr0 : 0 < r := by linarith
  have hlr : 0 ≤ Real.log r := Real.log_nonneg hr
  have hZ : 0 < r ^ (h + 1) * H / B ^ K := by positivity
  have e1 : Real.log (r ^ (h + 1) * H / B ^ K)
      = ((h : ℝ) + 1) * Real.log r + Real.log H - K * Real.log B := by
    rw [Real.log_div (by positivity) (by positivity),
      Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow]
    push_cast; ring
  have hlogZ : Real.log (r ^ (h + 1) * H / B ^ K) ≤ Real.log r + -eps * K := by
    rw [e1]
    nlinarith [mul_le_mul_of_nonneg_right hhK hlr]
  calc r ^ (h + 1) * H / B ^ K = Real.exp (Real.log (r ^ (h + 1) * H / B ^ K)) :=
        (Real.exp_log hZ).symm
    _ ≤ Real.exp (Real.log r + -eps * K) := Real.exp_le_exp.2 hlogZ
    _ = r * Real.exp (-eps * K) := by rw [Real.exp_add, Real.exp_log hr0]

lemma no_lift_core {a b t M : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ} (hb : b = 2 ^ t) (hba : b < a)
    (ha : Odd a) (hM : 0 < M) (hp : ∀ n, IsPath a b M y e n) (hpos : ∀ n, 0 < y n)
    {F G : Polynomial ℤ} (hF : F ≠ 0) (hFG : ∀ k, |F.coeff k| ≤ G.coeff k)
    (hG : G.natDegree ≤ F.natDegree) (hF1 : F.eval 1 = 0)
    (hFx0 : 0 ≤ Polynomial.aeval ((b : ℝ) / a) F) (hFx1 : Polynomial.aeval ((b : ℝ) / a) F ≤ 1)
    (hG1 : 0 ≤ (((G.eval 1 : ℤ) : ℝ) / 2)) {lam eps : ℝ} (heps : 0 < eps) :
    ∃ K0 : ℕ, ∀ K : ℕ, K0 ≤ K → ∀ (h : ℕ) (C : Polynomial ℤ), C ≠ 0 → (∀ j, 0 ≤ C.coeff j) →
      (F * C).natDegree ≤ h → contacts e h K (F * C) →
      0 < stateS h (F * C).coeff y (h + 1) → (h : ℝ) / K ≤ lam →
      Real.log (mass C : ℝ) ≤ K * (Real.log b - lam * Real.log ((a : ℝ) / b) - eps) →
      False := by
  have hb0 : 0 < b := by rw [hb]; positivity
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have hb0' : (0 : ℝ) < b := by exact_mod_cast hb0
  have hab : (0 : ℝ) < (a : ℝ) - b := by
    have : (b : ℝ) < a := by exact_mod_cast hba
    linarith
  have hM0 : (0 : ℝ) < M := by exact_mod_cast hM
  have hξ := xi_nonneg hba hb0 hM hp hpos
  have hr : 1 ≤ (a : ℝ) / b := by
    rw [le_div_iff₀ hb0', one_mul]; exact_mod_cast hba.le
  have hc : 0 ≤ (M : ℝ) / (a - b) := by positivity
  obtain ⟨K0', hK0'⟩ := eventually_lt_one
    (A := (xiReal a b M y e + (M : ℝ) / (a - b) * (((G.eval 1 : ℤ) : ℝ) / 2)) * ((a : ℝ) / b))
    heps
  refine ⟨max K0' 1, fun K hK h C hC0 hC hB hcont hS hhK hlog => ?_⟩
  have hK1 : 1 ≤ K := le_trans (le_max_right _ _) hK
  have hKpos : (0 : ℝ) < K := by exact_mod_cast hK1
  have hhK' : (h : ℝ) ≤ lam * K := (div_le_iff₀ hKpos).1 hhK
  have hH1 : (1 : ℝ) ≤ (mass C : ℝ) := by exact_mod_cast mass_pos hC0 hC
  have hH0 : (0 : ℝ) < (mass C : ℝ) := by linarith
  have hZ := Z_bound hr hb0' hH0 hhK' hlog
  have hU := one_le_U hb hba ha hM hp hpos hF hC0 hC hFG hG hB hF1 hFx0 hcont hS
  set Zv : ℝ := ((a : ℝ) / b) ^ (h + 1) * (mass C : ℝ) / (b : ℝ) ^ K with hZv
  have hbK : (0 : ℝ) < (b : ℝ) ^ K := by positivity
  have hZv0 : 0 ≤ Zv := by positivity
  have h1 : xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1) * Polynomial.aeval ((b : ℝ) / a) F
        * (mass C : ℝ) / (b : ℝ) ^ K ≤ xiReal a b M y e * Zv :=
    calc _ = xiReal a b M y e * Polynomial.aeval ((b : ℝ) / a) F * Zv := by rw [hZv]; ring
      _ ≤ xiReal a b M y e * 1 * Zv :=
          mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hFx1 hξ) hZv0
      _ = xiReal a b M y e * Zv := by ring
  have hHa : (mass C : ℝ) / (a : ℝ) ^ K ≤ Zv :=
    calc (mass C : ℝ) / (a : ℝ) ^ K ≤ (mass C : ℝ) / (b : ℝ) ^ K :=
          div_le_div_of_nonneg_left hH0.le hbK
            (pow_le_pow_left₀ hb0'.le (by exact_mod_cast hba.le) K)
      _ ≤ Zv := by
          rw [hZv]
          exact div_le_div_of_nonneg_right
            (le_mul_of_one_le_left hH0.le (one_le_pow₀ hr)) hbK.le
  have h2 : ((M : ℝ) / (a - b)) * (((G.eval 1 : ℤ) : ℝ) / 2) * (mass C : ℝ) / (a : ℝ) ^ K
      ≤ ((M : ℝ) / (a - b)) * (((G.eval 1 : ℤ) : ℝ) / 2) * Zv := by
    rw [mul_div_assoc]
    exact mul_le_mul_of_nonneg_left hHa (mul_nonneg hc hG1)
  have h3 := hK0' K (le_trans (le_max_left _ _) hK)
  have h4 : (xiReal a b M y e + (M : ℝ) / (a - b) * (((G.eval 1 : ℤ) : ℝ) / 2)) * Zv
      ≤ (xiReal a b M y e + (M : ℝ) / (a - b) * (((G.eval 1 : ℤ) : ℝ) / 2))
          * (((a : ℝ) / b) * Real.exp (-eps * K)) :=
    mul_le_mul_of_nonneg_left hZ (add_nonneg hξ (mul_nonneg hc hG1))
  nlinarith

theorem claim : statement := by
  refine ⟨?_, ?_, ?_⟩
  · intro a b t M hb ht hba ha hM0 hM y e hp hpos
    have hb0 : 0 < b := by rw [hb]; positivity
    exact ⟨fun h K p C hL => part_p hba hb0 hM0 hp hpos hL,
      fun h K d C hL => part_d hba hb0 hM0 hp hpos hL⟩
  · intro n m d Δ z v hvpos hsum hker hz hli hspan
    exact ⟨exists_alpha Δ z v hker hspan, fun α hα δ N hδ hδ' hN1 hN2 k hk =>
      round_main Δ z v hvpos hsum hz α hα δ N hδ hδ' hN1 hN2 k hk⟩
  · intro a b t M hb ht hba ha hM0 hM y e hp hpos lam eps _ heps
    have hb0 : 0 < b := by rw [hb]; positivity
    obtain ⟨hx0, hx1⟩ := unit_interval hba
    refine ⟨fun p hp1 => ?_, fun d hd1 => ?_⟩
    · obtain ⟨K0, hK0⟩ := no_lift_core (t := t) (y := y) (e := e) hb hba ha hM0 hp hpos
        (pFactor_ne_zero hp1) (pFactor_FG hp1) (pFactor_G hp1) (pFactor_one p)
        (by rw [pFactor_aeval]; exact sub_nonneg.2 (pow_le_one₀ hx0 hx1))
        (by rw [pFactor_aeval]; linarith [pow_nonneg hx0 p])
        (by rw [pG_eval]; norm_num) (lam := lam) heps
      refine ⟨K0, fun K hK h C hL hhK hlog => ?_⟩
      have hL' := hL
      obtain ⟨-, -, -, hC0, hC, hB, hcont⟩ := hL
      exact hK0 K hK h C hC0 hC hB hcont (part_p hba hb0 hM0 hp hpos hL').1 hhK hlog
    · obtain ⟨K0, hK0⟩ := no_lift_core (t := t) (y := y) (e := e) hb hba ha hM0 hp hpos
        (dFactor_ne_zero hd1) (dFactor_FG d) (dFactor_G d) (dFactor_one hd1)
        (by rw [dFactor_aeval]; exact pow_nonneg (sub_nonneg.2 hx1) d)
        (by rw [dFactor_aeval]; exact pow_le_one₀ (sub_nonneg.2 hx1) (sub_le_self 1 hx0))
        (by rw [dG_eval hd1]; positivity) (lam := lam) heps
      refine ⟨K0, fun K hK h C hL hhK hlog => ?_⟩
      have hL' := hL
      obtain ⟨-, -, hC0, hC, hB, hcont, -⟩ := hL
      exact hK0 K hK h C hC0 hC hB hcont (part_d hba hb0 hM0 hp hpos hL').1 hhK hlog

end Collatz.L11074
