/-
Collatz/G1Tower/L3454_PositiveIntegerRootMinimum/Proof.lean -- proof of
claim L3454.

Wiki claim: wiki/theory/g1_tower/L3454_positive_integer_root_minimum (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Gauss reduction: for a reduced pair, every vector with a nonzero
  `w`-coefficient has squared length at least `‖w‖²` (`comb_ge`), whence
  `v` is a shortest nonzero vector and `w` a shortest one independent of
  `v`.
* The bad cone: a nonzero row with a real root at least one has weighted
  coordinates `(-ρ t, t)` with `ρ ≥ 1` (`root_param`); the Gram entries
  of two such rows factor through `ρ` (`gram_formula`), and the cone
  inequality `key_ineq` gives `4 ⟨x,y⟩² > ‖x‖² ‖y‖²`, which no reduced
  pair satisfies (`not_both_roots`), also with the source-aligned
  stretch.
* The minimum rule: a positive integer root of `v` is shared by all its
  multiples, so every usable row has a nonzero `w`-coefficient
  (`minimumRule`).
* The original bank: `|W(M)| ≤ M · paid norm` for `M ≥ 1`
  (`abs_bankForm_le`); two independent rows cannot both vanish at `M`.
-/
import Collatz.G1Tower.L3454_PositiveIntegerRootMinimum.Statement

namespace Collatz.L3454

/-- The cone inequality: in the squared length with stretch, two rows of
the bad cone are at angle with `cos² > 1/4`. -/
theorem key_ineq (ρ1 ρ2 φ L : ℝ) (h1 : 1 ≤ ρ1) (h2 : 1 ≤ ρ2) (hφ0 : 0 ≤ φ) (hφ1 : φ ≤ 1)
    (hL : 0 ≤ L) :
    (ρ1 ^ 2 + 1 + L * (ρ1 + φ) ^ 2) * (ρ2 ^ 2 + 1 + L * (ρ2 + φ) ^ 2) <
      4 * (ρ1 * ρ2 + 1 + L * ((ρ1 + φ) * (ρ2 + φ))) ^ 2 := by
  have hP : 0 < ρ1 * ρ2 := by positivity
  have hQ : ρ1 * ρ2 ≤ (ρ1 + φ) * (ρ2 + φ) := by nlinarith
  have hΔ : (ρ1 - ρ2) ^ 2 ≤ (ρ1 * ρ2) ^ 2 := by
    have a1 : 0 ≤ ρ1 * ρ2 - ρ1 + ρ2 := by nlinarith
    have a2 : 0 ≤ ρ1 * ρ2 + ρ1 - ρ2 := by nlinarith
    nlinarith [mul_nonneg a1 a2]
  set u := ρ1 * ρ2 + 1 with hu
  set Q := (ρ1 + φ) * (ρ2 + φ) with hQdef
  have hQpos : 0 ≤ L * Q := by positivity
  have hlag : (ρ1 ^ 2 + 1 + L * (ρ1 + φ) ^ 2) * (ρ2 ^ 2 + 1 + L * (ρ2 + φ) ^ 2) =
      (u + L * Q) ^ 2 + (ρ1 - ρ2) ^ 2 * (1 + L * (1 + φ ^ 2)) := by
    simp only [hu, hQdef]; ring
  have e1 : (ρ1 - ρ2) ^ 2 < 3 * u ^ 2 := by nlinarith
  have e2 : (ρ1 - ρ2) ^ 2 ≤ u * Q := by nlinarith
  have e3 : L * (ρ1 - ρ2) ^ 2 * (1 + φ ^ 2) ≤ 2 * (L * (ρ1 - ρ2) ^ 2) := by
    have hφ2 : φ ^ 2 ≤ 1 := by nlinarith
    nlinarith [mul_nonneg (mul_nonneg hL (sq_nonneg (ρ1 - ρ2))) (sub_nonneg.2 hφ2)]
  have e4 : L * (ρ1 - ρ2) ^ 2 ≤ L * (u * Q) := mul_le_mul_of_nonneg_left e2 hL
  rw [hlag]
  nlinarith [mul_nonneg hL (sq_nonneg (ρ1 - ρ2)), mul_nonneg (by positivity : (0 : ℝ) ≤ u) hQpos]

/-- Gauss reduction: a combination with a nonzero `w`-coefficient is at
least as long as `w`. -/
theorem comb_ge (p q r : ℝ) (hp : 0 < p) (hpr : p ≤ r) (hq : 2 * |q| ≤ p) (k l : ℤ)
    (hl : l ≠ 0) : r ≤ k ^ 2 * p + 2 * k * l * q + l ^ 2 * r := by
  have hq' := abs_le.1 (show |q| ≤ p / 2 by linarith)
  have hr : 0 < r := lt_of_lt_of_le hp hpr
  by_cases hl1 : l ^ 2 = 1
  · have hl1' : (l : ℝ) ^ 2 = 1 := by exact_mod_cast hl1
    have hm : (k : ℝ) ^ 2 = ((k * l : ℤ) : ℝ) ^ 2 := by push_cast; nlinarith
    have hmm : (|k * l| : ℤ) ≤ (k * l) ^ 2 := by
      rw [Int.abs_eq_natAbs]; exact Int.natAbs_le_self_sq _
    have hmm' : (|((k * l : ℤ) : ℝ)|) ≤ ((k * l : ℤ) : ℝ) ^ 2 := by exact_mod_cast hmm
    have hm2 : 2 * (k : ℝ) * l * q ≥ -(|((k * l : ℤ) : ℝ)| * p) := by
      push_cast
      rcases le_total 0 ((k : ℝ) * l) with h | h
      · rw [abs_of_nonneg h]; nlinarith [mul_nonneg h (show 0 ≤ p + 2 * q by linarith)]
      · rw [abs_of_nonpos h]; nlinarith [mul_nonneg (neg_nonneg.2 h) (show 0 ≤ p - 2 * q by linarith)]
    nlinarith [mul_le_mul_of_nonneg_right hmm' hp.le]
  · have hl4 : (4 : ℝ) ≤ (l : ℝ) ^ 2 := by
      have : (4 : ℤ) ≤ l ^ 2 := by
        have h : l = 1 ∨ l = -1 ∨ 2 ≤ l ∨ l ≤ -2 := by omega
        rcases h with h | h | h | h
        · exact absurd (by rw [h]; norm_num) hl1
        · exact absurd (by rw [h]; norm_num) hl1
        · nlinarith
        · nlinarith
      exact_mod_cast this
    have hq2 : q ^ 2 ≤ p ^ 2 / 4 := by nlinarith [abs_nonneg q, sq_abs q]
    have h1 : p * (k ^ 2 * p + 2 * k * l * q + l ^ 2 * r) =
        (k * p + l * q) ^ 2 + l ^ 2 * (p * r - q ^ 2) := by ring
    have h2 : (3 / 4) * (p * r) ≤ p * r - q ^ 2 := by nlinarith
    have h3 : p * r ≤ p * (k ^ 2 * p + 2 * k * l * q + l ^ 2 * r) := by
      rw [h1]
      nlinarith [sq_nonneg ((k : ℝ) * p + l * q), mul_pos hp hr,
        mul_le_mul_of_nonneg_left h2 (sq_nonneg (l : ℝ))]
    exact le_of_mul_le_mul_left h3 hp

theorem weightA_pos (T : ℕ) : 0 < weightA T := by unfold weightA; positivity

theorem weightB_pos (S d E : ℕ) : 0 < weightB S d E := by unfold weightB; positivity

theorem gram_self_nonneg (S T d E : ℕ) (κ f : ℝ) (x : ℤ × ℤ) :
    0 ≤ gram S T d E κ f x x := by
  unfold gram
  nlinarith [mul_self_nonneg (weightA T * (x.1 : ℝ)), mul_self_nonneg (weightB S d E * (x.2 : ℝ)),
    mul_nonneg (sq_nonneg κ) (mul_self_nonneg ((x.1 : ℝ) - f * x.2))]

theorem gram_self_pos (S T d E : ℕ) (κ f : ℝ) (x : ℤ × ℤ) (hx : x ≠ 0) :
    0 < gram S T d E κ f x x := by
  have hA := weightA_pos T
  have hB := weightB_pos S d E
  unfold gram
  have h3 := mul_nonneg (sq_nonneg κ) (mul_self_nonneg ((x.1 : ℝ) - f * x.2))
  by_cases h1 : x.1 = 0
  · have h2 : x.2 ≠ 0 := by
      intro h2; apply hx; exact Prod.ext h1 h2
    have : (x.2 : ℝ) ≠ 0 := by exact_mod_cast h2
    have := mul_self_pos.2 (mul_ne_zero hB.ne' this)
    nlinarith [mul_self_nonneg (weightA T * (x.1 : ℝ))]
  · have : (x.1 : ℝ) ≠ 0 := by exact_mod_cast h1
    have := mul_self_pos.2 (mul_ne_zero hA.ne' this)
    nlinarith [mul_self_nonneg (weightB S d E * (x.2 : ℝ))]

theorem gram_comm (S T d E : ℕ) (κ f : ℝ) (x y : ℤ × ℤ) :
    gram S T d E κ f x y = gram S T d E κ f y x := by
  unfold gram; ring

/-- The squared length of an integer combination. -/
theorem gram_comb (S T d E : ℕ) (κ f : ℝ) (v w : ℤ × ℤ) (k l : ℤ) :
    gram S T d E κ f (k * v.1 + l * w.1, k * v.2 + l * w.2)
        (k * v.1 + l * w.1, k * v.2 + l * w.2) =
      (k : ℝ) ^ 2 * gram S T d E κ f v v + 2 * k * l * gram S T d E κ f v w +
        (l : ℝ) ^ 2 * gram S T d E κ f w w := by
  unfold gram; push_cast; ring

/-- `W` is linear in the row. -/
theorem bankForm_comb {R : Type} [CommRing R] (S T d E : ℕ) (v w : ℤ × ℤ) (k l : ℤ) (Z : R) :
    bankForm S T d E (k * v.1 + l * w.1, k * v.2 + l * w.2) Z =
      k * bankForm S T d E v Z + l * bankForm S T d E w Z := by
  unfold bankForm; push_cast; ring

theorem bankForm_cast (S T d E : ℕ) (r : ℤ × ℤ) (m : ℤ) :
    ((bankForm S T d E r m : ℤ) : ℝ) = bankForm S T d E r (m : ℝ) := by
  unfold bankForm; push_cast; ring

theorem real_root_of_posInt (S T d E : ℕ) (r : ℤ × ℤ) (h : HasPosIntRoot S T d E r) :
    HasRealRootGeOne S T d E r := by
  obtain ⟨m, hm, h0⟩ := h
  refine ⟨(m : ℝ), by exact_mod_cast hm, ?_⟩
  have := bankForm_cast S T d E r (m : ℤ)
  rw [h0] at this
  simpa using this.symm

theorem row_ne_zero_of_det {v w : ℤ × ℤ} (h : v.1 * w.2 - v.2 * w.1 ≠ 0) : v ≠ 0 := by
  intro h0; apply h; rw [h0]; simp

theorem row_ne_zero_of_det' {v w : ℤ × ℤ} (h : v.1 * w.2 - v.2 * w.1 ≠ 0) : w ≠ 0 := by
  intro h0; apply h; rw [h0]; simp

/-- A nonzero row with a real root at least one lies in the bad cone. -/
theorem root_param (S T d E : ℕ) (r : ℤ × ℤ) (hr : r ≠ 0) (h : HasRealRootGeOne S T d E r) :
    ∃ ρ t : ℝ, 1 ≤ ρ ∧ t ≠ 0 ∧ (r.1 : ℝ) = -ρ * t / weightA T ∧
      (r.2 : ℝ) = t / weightB S d E := by
  obtain ⟨Z, hZ, h0⟩ := h
  have hA := weightA_pos T
  have hB := weightB_pos S d E
  have hE : (0 : ℝ) < (E : ℝ) + 3 ^ S := by positivity
  have h3 : (1 : ℝ) ≤ 3 ^ S := one_le_pow₀ (by norm_num)
  unfold bankForm at h0
  have hb : (r.2 : ℝ) ≠ 0 := by
    intro hb0
    rw [hb0] at h0
    have h1 : (r.1 : ℝ) = 0 := by
      have : (2 : ℝ) ^ T * (r.1 : ℝ) = 0 := by linarith
      rcases mul_eq_zero.1 this with h | h
      · exact absurd h (by positivity)
      · exact h
    apply hr
    exact Prod.ext (by exact_mod_cast h1) (by exact_mod_cast hb0)
  refine ⟨((E : ℝ) + 3 ^ S * Z) / ((E : ℝ) + 3 ^ S), weightB S d E * r.2, ?_, ?_, ?_, ?_⟩
  · rw [le_div_iff₀ hE]
    have : (0 : ℝ) ≤ E := by positivity
    nlinarith
  · exact mul_ne_zero hB.ne' hb
  · unfold weightA weightB at *
    field_simp
    rw [pow_add] at h0
    linear_combination h0
  · unfold weightB; field_simp


theorem gram_formula (a b κ f ρ t ρ' t' : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) :
    (a * (-ρ * t / a)) * (a * (-ρ' * t' / a)) + (b * (t / b)) * (b * (t' / b)) +
        κ ^ 2 * (-ρ * t / a - f * (t / b)) * (-ρ' * t' / a - f * (t' / b)) =
      t * t' * (ρ * ρ' + 1 + (κ ^ 2 / a ^ 2) * ((ρ + a * f / b) * (ρ' + a * f / b))) := by
  field_simp; ring

/-- Two nonzero rows with real roots at least one satisfy
`4 ⟨x,y⟩² > ⟨x,x⟩ ⟨y,y⟩`. -/
theorem cone_gram (S T d E : ℕ) (κ f : ℝ) (hf0 : 0 ≤ weightA T * f)
    (hf1 : weightA T * f ≤ weightB S d E) (x y : ℤ × ℤ) (hx : x ≠ 0) (hy : y ≠ 0)
    (hxr : HasRealRootGeOne S T d E x) (hyr : HasRealRootGeOne S T d E y) :
    gram S T d E κ f x x * gram S T d E κ f y y < 4 * gram S T d E κ f x y ^ 2 := by
  have hA := weightA_pos T
  have hB := weightB_pos S d E
  obtain ⟨ρ, t, hρ, ht, hx1, hx2⟩ := root_param S T d E x hx hxr
  obtain ⟨ρ', t', hρ', ht', hy1, hy2⟩ := root_param S T d E y hy hyr
  have hφ0 : 0 ≤ weightA T * f / weightB S d E := div_nonneg hf0 hB.le
  have hφ1 : weightA T * f / weightB S d E ≤ 1 := (div_le_one hB).2 hf1
  have hL : 0 ≤ κ ^ 2 / weightA T ^ 2 := by positivity
  have hxy : gram S T d E κ f x y = t * t' * (ρ * ρ' + 1 + (κ ^ 2 / weightA T ^ 2) *
      ((ρ + weightA T * f / weightB S d E) * (ρ' + weightA T * f / weightB S d E))) := by
    unfold gram
    rw [hx1, hx2, hy1, hy2]
    exact gram_formula _ _ _ _ _ _ _ _ hA.ne' hB.ne'
  have hxx : gram S T d E κ f x x = t * t * (ρ * ρ + 1 + (κ ^ 2 / weightA T ^ 2) *
      ((ρ + weightA T * f / weightB S d E) * (ρ + weightA T * f / weightB S d E))) := by
    unfold gram
    rw [hx1, hx2]
    exact gram_formula _ _ _ _ _ _ _ _ hA.ne' hB.ne'
  have hyy : gram S T d E κ f y y = t' * t' * (ρ' * ρ' + 1 + (κ ^ 2 / weightA T ^ 2) *
      ((ρ' + weightA T * f / weightB S d E) * (ρ' + weightA T * f / weightB S d E))) := by
    unfold gram
    rw [hy1, hy2]
    exact gram_formula _ _ _ _ _ _ _ _ hA.ne' hB.ne'
  have key := key_ineq ρ ρ' _ _ hρ hρ' hφ0 hφ1 hL
  have hpos : 0 < (t * t') ^ 2 := by positivity
  rw [hxy, hxx, hyy]
  have := mul_lt_mul_of_pos_left key hpos
  nlinarith [this]

/-- A reduced pair cannot have both rows with real roots at least one. -/
theorem not_both_roots (S T d E : ℕ) (κ f : ℝ) (hf0 : 0 ≤ weightA T * f)
    (hf1 : weightA T * f ≤ weightB S d E) (Λ : Submodule ℤ (ℤ × ℤ)) (v w : ℤ × ℤ)
    (hΛ : IsGaussBasis S T d E κ f Λ v w) :
    ¬ (HasRealRootGeOne S T d E v ∧ HasRealRootGeOne S T d E w) := by
  rintro ⟨hv, hw⟩
  obtain ⟨-, -, -, hdet, hnorm, hred⟩ := hΛ
  have hgvw := gram_self_nonneg S T d E κ f w
  have hle : gram S T d E κ f v v ≤ gram S T d E κ f w w :=
    (Real.sqrt_le_sqrt_iff hgvw).1 hnorm
  have hcone := cone_gram S T d E κ f hf0 hf1 v w (row_ne_zero_of_det hdet)
    (row_ne_zero_of_det' hdet) hv hw
  have h0 := gram_self_nonneg S T d E κ f v
  have h1 : 4 * gram S T d E κ f v w ^ 2 ≤ gram S T d E κ f v v ^ 2 := by
    have := abs_nonneg (gram S T d E κ f v w)
    nlinarith [sq_abs (gram S T d E κ f v w)]
  nlinarith [mul_le_mul_of_nonneg_left hle h0]


theorem comb_of_mem (Λ : Submodule ℤ (ℤ × ℤ)) (v w x : ℤ × ℤ) (hspan : Submodule.span ℤ {v, w} = Λ)
    (hx : x ∈ Λ) : ∃ k l : ℤ, x = (k * v.1 + l * w.1, k * v.2 + l * w.2) := by
  rw [← hspan] at hx
  obtain ⟨k, l, h⟩ := Submodule.mem_span_pair.1 hx
  refine ⟨k, l, ?_⟩
  rw [← h]
  ext <;> simp

/-- The minimum rule in the metric `gram κ f`. -/
theorem minimumRule (S T d E : ℕ) (κ f : ℝ) (hf0 : 0 ≤ weightA T * f)
    (hf1 : weightA T * f ≤ weightB S d E) (Λ : Submodule ℤ (ℤ × ℤ)) (v w : ℤ × ℤ)
    (hΛ : IsGaussBasis S T d E κ f Λ v w) : MinimumRule S T d E κ f Λ v w := by
  have hboth := not_both_roots S T d E κ f hf0 hf1 Λ v w hΛ
  obtain ⟨hvΛ, hwΛ, hspan, hdet, hnorm, hred⟩ := hΛ
  have hv0 := row_ne_zero_of_det hdet
  have hw0 := row_ne_zero_of_det' hdet
  have hgvv := gram_self_pos S T d E κ f v hv0
  have hgww := gram_self_pos S T d E κ f w hw0
  have hle : gram S T d E κ f v v ≤ gram S T d E κ f w w :=
    (Real.sqrt_le_sqrt_iff hgww.le).1 hnorm
  -- every usable row has a nonzero `w`-coefficient or is a multiple of `v`
  have hcomb : ∀ x ∈ Λ, x ≠ 0 → ∃ k l : ℤ,
      x = (k * v.1 + l * w.1, k * v.2 + l * w.2) ∧
        (l ≠ 0 → gram S T d E κ f w w ≤ gram S T d E κ f x x) := by
    intro x hx hx0
    obtain ⟨k, l, hkl⟩ := comb_of_mem Λ v w x hspan hx
    refine ⟨k, l, hkl, fun hl => ?_⟩
    rw [hkl, gram_comb]
    have := comb_ge _ _ _ hgvv hle hred k l hl
    nlinarith [this]
  refine ⟨fun hv => ?_, fun hv => ?_, fun hv hw => hboth ⟨real_root_of_posInt S T d E v hv, hw⟩⟩
  · refine ⟨⟨v, hvΛ, hv0, hv, rfl⟩, ?_⟩
    rintro t ⟨x, hx, hx0, -, rfl⟩
    apply Real.sqrt_le_sqrt
    obtain ⟨k, l, hkl, hl⟩ := hcomb x hx hx0
    by_cases hl0 : l = 0
    · subst hl0
      have hk : k ≠ 0 := by
        rintro rfl; apply hx0; rw [hkl]; simp
      rw [hkl, gram_comb]
      have : (1 : ℝ) ≤ (k : ℝ) ^ 2 := by
        have : (1 : ℤ) ≤ k ^ 2 := by
          rcases lt_or_gt_of_ne hk with h | h <;> nlinarith
        exact_mod_cast this
      simp
      nlinarith
    · exact hle.trans (hl hl0)
  · have hw1 : ¬ HasPosIntRoot S T d E w := fun h =>
      hboth ⟨real_root_of_posInt S T d E v hv, real_root_of_posInt S T d E w h⟩
    refine ⟨⟨w, hwΛ, hw0, hw1, rfl⟩, ?_⟩
    rintro t ⟨x, hx, hx0, hx1, rfl⟩
    apply Real.sqrt_le_sqrt
    obtain ⟨k, l, hkl, hl⟩ := hcomb x hx hx0
    apply hl
    rintro rfl
    apply hx1
    obtain ⟨m, hm, h0⟩ := hv
    refine ⟨m, hm, ?_⟩
    rw [hkl, bankForm_comb, h0]
    simp


/-- `|W(M)| ≤ M · paid norm` for an integer bank `M ≥ 1`. -/
theorem abs_bankForm_le (S T d E M : ℕ) (r : ℤ × ℤ) (hM : 1 ≤ M) :
    |bankForm S T d E r (M : ℝ)| ≤ M * paidNorm S T d E r := by
  have hM' : (1 : ℝ) ≤ M := by exact_mod_cast hM
  have hA := weightA_pos T
  have hB := weightB_pos S d E
  have hE : (0 : ℝ) ≤ E := by positivity
  have h3 : (0 : ℝ) < 3 ^ S := by positivity
  have hW : bankForm S T d E r (M : ℝ) =
      weightA T * r.1 + (3 ^ d * ((E : ℝ) + 3 ^ S * M)) * r.2 := by
    unfold bankForm weightA; rw [pow_add]; ring
  have hc : 0 ≤ (3 : ℝ) ^ d * ((E : ℝ) + 3 ^ S * M) := by positivity
  have hc' : (3 : ℝ) ^ d * ((E : ℝ) + 3 ^ S * M) ≤ M * weightB S d E := by
    unfold weightB
    have : (E : ℝ) + 3 ^ S * M ≤ M * ((E : ℝ) + 3 ^ S) := by nlinarith
    have h3d : (0 : ℝ) ≤ 3 ^ d := by positivity
    nlinarith [mul_le_mul_of_nonneg_left this h3d]
  rw [hW]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul, abs_of_pos hA, abs_of_nonneg hc]
  unfold paidNorm
  nlinarith [abs_nonneg (r.1 : ℝ), abs_nonneg (r.2 : ℝ),
    mul_le_mul_of_nonneg_right hc' (abs_nonneg (r.2 : ℝ)),
    mul_le_mul_of_nonneg_left hM' (mul_nonneg hA.le (abs_nonneg (r.1 : ℝ)))]

theorem bank_bound (S T d E e M : ℕ) (r : ℤ × ℤ) (hM : 1 ≤ M)
    (h0 : bankForm S T d E r (M : ℤ) ≠ 0) (hd : (2 : ℤ) ^ (e + T) ∣ bankForm S T d E r (M : ℤ)) :
    (2 : ℝ) ^ (e + T) ≤ M * paidNorm S T d E r := by
  have h1 : (2 : ℤ) ^ (e + T) ≤ |bankForm S T d E r (M : ℤ)| :=
    Int.le_of_dvd (abs_pos.2 h0) ((dvd_abs _ _).2 hd)
  have h2 : (2 : ℝ) ^ (e + T) ≤ |((bankForm S T d E r (M : ℤ) : ℤ) : ℝ)| := by
    exact_mod_cast h1
  rw [bankForm_cast] at h2
  push_cast at h2
  exact h2.trans (abs_bankForm_le S T d E M r hM)

theorem paidNorm_pos (S T d E : ℕ) (r : ℤ × ℤ) (hr : r ≠ 0) : 0 < paidNorm S T d E r := by
  have hA := weightA_pos T
  have hB := weightB_pos S d E
  unfold paidNorm
  by_cases h1 : r.1 = 0
  · have h2 : r.2 ≠ 0 := fun h2 => hr (Prod.ext h1 h2)
    have : (0 : ℝ) < |(r.2 : ℝ)| := abs_pos.2 (by exact_mod_cast h2)
    nlinarith [mul_nonneg hA.le (abs_nonneg (r.1 : ℝ)), mul_pos hB this]
  · have : (0 : ℝ) < |(r.1 : ℝ)| := abs_pos.2 (by exact_mod_cast h1)
    nlinarith [mul_nonneg hB.le (abs_nonneg (r.2 : ℝ)), mul_pos hA this]

theorem row_ne_zero_of_bank (S T d E M : ℕ) (r : ℤ × ℤ) (h : bankForm S T d E r (M : ℤ) ≠ 0) :
    r ≠ 0 := by
  rintro rfl; apply h; simp [bankForm]

/-- Claim L3454. -/
theorem claim : statement := by
  refine ⟨?_, ?_, ?_⟩
  · intro S T d E Λ _
    refine ⟨fun v w h => minimumRule S T d E 0 0 (by simp) (by simpa using (weightB_pos S d E).le)
      Λ v w h, fun κ f _ hf0 hf1 v w h => minimumRule S T d E κ f hf0 hf1 Λ v w h⟩
  · intro S T d E e M r hM hg hd
    have h0 : bankForm S T d E r (M : ℤ) ≠ 0 := fun h => hg ⟨M, hM, h⟩
    have hp := paidNorm_pos S T d E r (row_ne_zero_of_bank S T d E M r h0)
    rw [div_le_iff₀ hp]
    exact bank_bound S T d E e M r hM h0 hd
  · intro S T d E e M r₁ r₂ hM hdet hd₁ hd₂
    have hT : (0 : ℤ) < 2 ^ T := by positivity
    have hex : bankForm S T d E r₁ (M : ℤ) ≠ 0 ∨ bankForm S T d E r₂ (M : ℤ) ≠ 0 := by
      by_contra hcon
      rw [not_or, not_not, not_not] at hcon
      obtain ⟨h1, h2⟩ := hcon
      unfold bankForm at h1 h2
      apply hdet
      have : (2 : ℤ) ^ T * (r₁.1 * r₂.2 - r₁.2 * r₂.1) = 0 := by
        linear_combination r₂.2 * h1 - r₁.2 * h2
      rcases mul_eq_zero.1 this with h | h
      · exact absurd h hT.ne'
      · exact h
    rcases hex with h | h
    · have hp := paidNorm_pos S T d E r₁ (row_ne_zero_of_bank S T d E M r₁ h)
      have hb := bank_bound S T d E e M r₁ hM h hd₁
      have hpm : 0 < max (paidNorm S T d E r₁) (paidNorm S T d E r₂) :=
        lt_of_lt_of_le hp (le_max_left _ _)
      rw [div_le_iff₀ hpm]
      exact hb.trans (mul_le_mul_of_nonneg_left (le_max_left _ _) (Nat.cast_nonneg M))
    · have hp := paidNorm_pos S T d E r₂ (row_ne_zero_of_bank S T d E M r₂ h)
      have hb := bank_bound S T d E e M r₂ hM h hd₂
      have hpm : 0 < max (paidNorm S T d E r₁) (paidNorm S T d E r₂) :=
        lt_of_lt_of_le hp (le_max_right _ _)
      rw [div_le_iff₀ hpm]
      exact hb.trans (mul_le_mul_of_nonneg_left (le_max_right _ _) (Nat.cast_nonneg M))

end Collatz.L3454
