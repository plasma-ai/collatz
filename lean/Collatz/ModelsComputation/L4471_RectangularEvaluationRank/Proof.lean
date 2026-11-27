/-
Collatz/ModelsComputation/L4471_RectangularEvaluationRank/Proof.lean -- proof
of claim L4471.

Wiki claim: wiki/theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Two-adic slopes: `v_2(a_j) = vF ε j = 3 (j(j-1)/2 + C_j)`
  (`padicValRat_coeffA`), with successive differences `3 (j + ε_j)`
  (`vF_succ`), nondecreasing and taking no value three times.
* Newton faces at one slope: at every rational slope `λ`, the weighted
  valuation of `F` has a smallest minimizer `lo` and nothing beyond
  `lo + 2` attains it (`F_min`); a nonzero polynomial has a smallest
  minimizer (`U_min`). Ultrametric sums (`sum_val_ge`, `sum_val_gt`,
  `sum_val_eq`) give the product facts for `U*F`: the minimum is the sum
  of the minima, attained without cancellation at the sum of the smallest
  minimizers (`prod_eq`, `prod_ge`), and strictly exceeded below it and
  beyond `deg U + lo_F + 2` (`prod_gt_low`, `prod_gt_high`).
* The zero-block lemma: a zero block with nonzero coefficients on both
  sides is bridged by a supporting line touching both sides (`bridge`,
  using the growth from `prod_ge` at every slope and a nonzero
  coefficient beyond the block from `prod_eq` at a steep slope); the
  product facts bound that face by `h + 2`, so `h + 2` zeros cannot occur
  (`zero_block`).
* Full row rank: `QF` has coefficients `∑_k r_k basisCoeff` (`coeff_QF`),
  `K` is the kernel of the local matrix (`mem_kernelSet`,
  `kernelSet_eq`), and a row relation `γ` reverses to `Γ` of degree
  `≤ n-1` with `2n+1` zeros at `M-n, …, M+n` (`coeff_Gamma_F`,
  `rows_independent`), so the rank is `n` (`localMat_rank`) and the kernel
  has dimension `n + 1` (`kernel_dim`).
* Evaluation rank: `P(z)` and `Q(z)` are linear functionals
  (`eval_polyP`, `eval_polyQ`). If the image of `K` were not all of
  `ℚ^2`, a nonzero functional `α P(z) + β Q(z)` would vanish on `K`, hence
  lie in the row space (`LinearMap.range_dualMap_eq_dualAnnihilator_ker`);
  the telescoping step `truncVal_step` turns the row identities into the
  `2n` zeros at `M-n+1, …, M+n` of `U = α z^(M+1) X^n + (X - z) Γ`
  (`coeff_U_F`), which the zero-block lemma with `h = n` forbids for
  `n ≥ 2`; so `U = 0`, which forces `α = 0`, `γ = 0` and `β = 0`
  (`eval_rank`).
-/
import Collatz.ModelsComputation.L4471_RectangularEvaluationRank.Statement

namespace Collatz.L4471

open Polynomial

/-! ### Two-adic valuations of the coefficients -/

theorem padicValRat_qBase : padicValRat 2 qBase = 3 := by
  have h8 : padicValRat 2 (8 : ℚ) = 3 := by
    have : (8 : ℚ) = ((2 ^ 3 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.prime_pow]; rfl
  have h9 : padicValRat 2 (9 : ℚ) = 0 := by
    have : (9 : ℚ) = ((9 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
  rw [qBase, padicValRat.div (by norm_num) (by norm_num), h8, h9]; rfl

/-- `v_2(a_j) = 3 (j(j-1)/2 + C_j)`. -/
def vF (ε : ℕ → Bool) (j : ℕ) : ℤ :=
  3 * ((j * (j - 1) / 2 + prefixCount ε j : ℕ) : ℤ)

theorem qBase_ne_zero : qBase ≠ 0 := by norm_num [qBase]

theorem coeffA_ne_zero (ε : ℕ → Bool) (j : ℕ) : coeffA ε j ≠ 0 :=
  pow_ne_zero _ qBase_ne_zero

theorem padicValRat_coeffA (ε : ℕ → Bool) (j : ℕ) :
    padicValRat 2 (coeffA ε j) = vF ε j := by
  rw [coeffA, padicValRat.pow, padicValRat_qBase, vF]; ring

theorem prefixCount_succ (ε : ℕ → Bool) (j : ℕ) :
    prefixCount ε (j + 1) = prefixCount ε j + (ε j).toNat :=
  Finset.sum_range_succ _ _

theorem vF_succ (ε : ℕ → Bool) (j : ℕ) :
    vF ε (j + 1) = vF ε j + 3 * ((j : ℤ) + (ε j).toNat) := by
  simp only [vF, prefixCount_succ, Nat.triangle_succ]
  push_cast; ring

theorem vF_nonneg (ε : ℕ → Bool) (j : ℕ) : 0 ≤ vF ε j := by
  unfold vF; positivity

/-! ### Weighted valuations at a slope -/

/-- The weighted valuation `v_2(a_j) - λ j` of `F`. -/
noncomputable def wtF (ε : ℕ → Bool) (lam : ℚ) (j : ℕ) : ℚ :=
  (vF ε j : ℚ) - lam * j

/-- The weighted valuation `v_2(u_i) - λ i` of a polynomial. -/
noncomputable def wtU (U : ℚ[X]) (lam : ℚ) (i : ℕ) : ℚ :=
  (padicValRat 2 (U.coeff i) : ℚ) - lam * i

/-- At every slope the weighted valuation of `F` has a smallest minimizer
`lo`, and every index beyond `lo + 2` is strictly larger: the faces of the
Newton polygon of `F` have length at most two. -/
theorem F_min (ε : ℕ → Bool) (lam : ℚ) : ∃ lo : ℕ,
    (∀ j, wtF ε lam lo ≤ wtF ε lam j) ∧
    (∀ j, j < lo → wtF ε lam lo < wtF ε lam j) ∧
    (∀ j, lo + 2 < j → wtF ε lam lo < wtF ε lam j) := by
  classical
  set D : ℕ → ℚ := fun j => 3 * ((j : ℚ) + (ε j).toNat) with hD
  have hstep : ∀ j, wtF ε lam (j + 1) = wtF ε lam j + (D j - lam) := by
    intro j; simp only [wtF, hD, vF_succ]; push_cast; ring
  have hle1 : ∀ j, ((ε j).toNat : ℚ) ≤ 1 := fun j => by
    exact_mod_cast Bool.toNat_le (ε j)
  have hDmono : Monotone D := by
    apply monotone_nat_of_le_succ; intro j
    have h1 := hle1 j
    have h2 : (0 : ℚ) ≤ (ε (j + 1)).toNat := Nat.cast_nonneg _
    simp only [hD]; push_cast; linarith
  have hex : ∃ j, lam ≤ D j := ⟨⌈lam⌉₊, by
    have h1 := Nat.le_ceil lam
    have h2 : (0 : ℚ) ≤ (ε ⌈lam⌉₊).toNat := Nat.cast_nonneg _
    have h3 : (0 : ℚ) ≤ (⌈lam⌉₊ : ℚ) := Nat.cast_nonneg _
    simp only [hD]; linarith⟩
  refine ⟨Nat.find hex, ?_⟩
  set lo := Nat.find hex with hlo
  have hlo_spec : lam ≤ D lo := Nat.find_spec hex
  have hbelow : ∀ j, j < lo → D j < lam := fun j hj => lt_of_not_ge (Nat.find_min hex hj)
  have hup : ∀ j0, lo ≤ j0 → ∀ j, j0 ≤ j → wtF ε lam j0 ≤ wtF ε lam j := by
    intro j0 hj0 j hj
    induction j, hj using Nat.le_induction with
    | base => exact le_rfl
    | succ k hk ih =>
      rw [hstep]; have := hDmono (hj0.trans hk); linarith
  have hdown : ∀ e j, j + e + 1 ≤ lo → wtF ε lam (j + e + 1) < wtF ε lam j := by
    intro e; induction e with
    | zero =>
      intro j hj; rw [add_zero, hstep]; have := hbelow j (by omega); linarith
    | succ e ih =>
      intro j hj
      have h1 := ih j (by omega)
      rw [show j + (e + 1) + 1 = (j + e + 1) + 1 by ring, hstep]
      have := hbelow (j + e + 1) (by omega); linarith
  have hlt : ∀ j, j < lo → wtF ε lam lo < wtF ε lam j := by
    intro j hj
    have := hdown (lo - j - 1) j (by omega)
    rwa [show j + (lo - j - 1) + 1 = lo by omega] at this
  refine ⟨fun j => ?_, hlt, fun j hj => ?_⟩
  · rcases le_or_gt lo j with h | h
    · exact hup lo le_rfl j h
    · exact (hlt j h).le
  · have h2 : wtF ε lam lo ≤ wtF ε lam (lo + 2) := hup lo le_rfl _ (by omega)
    have h3 : D lo < D (lo + 2) := by
      have h1 := hle1 lo
      have : (0 : ℚ) ≤ (ε (lo + 2)).toNat := Nat.cast_nonneg _
      simp only [hD]; push_cast; linarith
    have h4 : wtF ε lam (lo + 2) < wtF ε lam (lo + 3) := by
      rw [show lo + 3 = (lo + 2) + 1 from rfl, hstep (lo + 2)]; linarith
    have h5 : wtF ε lam (lo + 3) ≤ wtF ε lam j := hup (lo + 3) (by omega) j (by omega)
    linarith

/-- A nonzero polynomial has a smallest minimizer of its weighted
valuation over its support. -/
theorem U_min (U : ℚ[X]) (hU : U ≠ 0) (lam : ℚ) : ∃ lo : ℕ, U.coeff lo ≠ 0 ∧
    (∀ i, U.coeff i ≠ 0 → wtU U lam lo ≤ wtU U lam i) ∧
    (∀ i, i < lo → U.coeff i ≠ 0 → wtU U lam lo < wtU U lam i) := by
  classical
  obtain ⟨i0, hi0, hmin⟩ :=
    U.support.exists_min_image (wtU U lam) (Polynomial.nonempty_support_iff.mpr hU)
  have hex : ∃ i, U.coeff i ≠ 0 ∧ wtU U lam i ≤ wtU U lam i0 :=
    ⟨i0, Polynomial.mem_support_iff.mp hi0, le_rfl⟩
  obtain ⟨hlo1, hlo2⟩ := Nat.find_spec hex
  refine ⟨Nat.find hex, hlo1, fun i hi => ?_, fun i hi hne => ?_⟩
  · exact hlo2.trans (hmin i (Polynomial.mem_support_iff.mpr hi))
  · have := Nat.find_min hex hi
    have h3 : ¬ wtU U lam i ≤ wtU U lam i0 := fun h' => this ⟨hne, h'⟩
    exact lt_of_le_of_lt hlo2 (lt_of_not_ge h3)

/-! ### Ultrametric sums -/

theorem sum_val_ge {α : Type} (s : Finset α) (f : α → ℚ) (B : ℚ)
    (h : ∀ x ∈ s, f x ≠ 0 → B ≤ padicValRat 2 (f x)) :
    (∑ x ∈ s, f x) = 0 ∨ B ≤ padicValRat 2 (∑ x ∈ s, f x) := by
  refine Finset.sum_induction f (fun y => y = 0 ∨ B ≤ padicValRat 2 y) ?_ (Or.inl rfl) ?_
  · intro a b ha hb
    by_cases hab : a + b = 0
    · exact Or.inl hab
    right
    rcases ha with ha | ha
    · rcases hb with hb | hb
      · exact absurd (by rw [ha, hb, add_zero]) hab
      · rwa [ha, zero_add]
    rcases hb with hb | hb
    · rwa [hb, add_zero]
    have h1 := padicValRat.min_le_padicValRat_add (p := 2) hab
    have h2 : B ≤ ((min (padicValRat 2 a) (padicValRat 2 b) : ℤ) : ℚ) := by
      rw [Int.cast_min]; exact le_min ha hb
    exact h2.trans (by exact_mod_cast h1)
  · intro x hx
    by_cases hfx : f x = 0
    · exact Or.inl hfx
    · exact Or.inr (h x hx hfx)

theorem sum_val_gt {α : Type} (s : Finset α) (f : α → ℚ) (B : ℚ)
    (h : ∀ x ∈ s, f x ≠ 0 → B < padicValRat 2 (f x)) :
    (∑ x ∈ s, f x) = 0 ∨ B < padicValRat 2 (∑ x ∈ s, f x) := by
  refine Finset.sum_induction f (fun y => y = 0 ∨ B < padicValRat 2 y) ?_ (Or.inl rfl) ?_
  · intro a b ha hb
    by_cases hab : a + b = 0
    · exact Or.inl hab
    right
    rcases ha with ha | ha
    · rcases hb with hb | hb
      · exact absurd (by rw [ha, hb, add_zero]) hab
      · rwa [ha, zero_add]
    rcases hb with hb | hb
    · rwa [hb, add_zero]
    have h1 := padicValRat.min_le_padicValRat_add (p := 2) hab
    have h2 : B < ((min (padicValRat 2 a) (padicValRat 2 b) : ℤ) : ℚ) := by
      rw [Int.cast_min]; exact lt_min ha hb
    exact h2.trans_le (by exact_mod_cast h1)
  · intro x hx
    by_cases hfx : f x = 0
    · exact Or.inl hfx
    · exact Or.inr (h x hx hfx)

theorem sum_val_eq {α : Type} [DecidableEq α] (s : Finset α) (f : α → ℚ) (B : ℚ)
    (x0 : α) (hx0 : x0 ∈ s) (hf0 : f x0 ≠ 0) (hv0 : (padicValRat 2 (f x0) : ℚ) = B)
    (h : ∀ x ∈ s, x ≠ x0 → f x ≠ 0 → B < padicValRat 2 (f x)) :
    (∑ x ∈ s, f x) ≠ 0 ∧ (padicValRat 2 (∑ x ∈ s, f x) : ℚ) = B := by
  rw [← Finset.add_sum_erase s f hx0]
  rcases sum_val_gt (s.erase x0) f B (fun x hx hne => h x (Finset.mem_of_mem_erase hx)
      (Finset.ne_of_mem_erase hx) hne) with h0 | h1
  · rw [h0, add_zero]; exact ⟨hf0, hv0⟩
  · set R := ∑ x ∈ s.erase x0, f x
    by_cases hR : R = 0
    · rw [hR, add_zero]; exact ⟨hf0, hv0⟩
    have hlt : padicValRat 2 (f x0) < padicValRat 2 R := by
      have : (padicValRat 2 (f x0) : ℚ) < padicValRat 2 R := by rw [hv0]; exact h1
      exact_mod_cast this
    have hsum : f x0 + R ≠ 0 := by
      intro hs
      have : R = -f x0 := by linear_combination hs
      rw [this, padicValRat.neg] at hlt
      exact lt_irrefl _ hlt
    refine ⟨hsum, ?_⟩
    rw [padicValRat.add_eq_of_lt hsum hf0 hR hlt, hv0]

/-! ### The product `U*F` at one slope -/

theorem coeff_UF (ε : ℕ → Bool) (U : ℚ[X]) (m : ℕ) :
    PowerSeries.coeff m ((U : PowerSeries ℚ) * seriesF ε) =
      ∑ p ∈ Finset.HasAntidiagonal.antidiagonal m, U.coeff p.1 * coeffA ε p.2 := by
  rw [PowerSeries.coeff_mul]
  simp only [Polynomial.coeff_coe, seriesF, PowerSeries.coeff_mk]

/-- The weighted valuation `v_2(g_m) - λ m` of `g = U*F`. -/
noncomputable def wtG (ε : ℕ → Bool) (U : ℚ[X]) (lam : ℚ) (m : ℕ) : ℚ :=
  (padicValRat 2 (PowerSeries.coeff m ((U : PowerSeries ℚ) * seriesF ε)) : ℚ) - lam * m

theorem wt_term (ε : ℕ → Bool) {U : ℚ[X]} (lam : ℚ) {i j m : ℕ} (hu : U.coeff i ≠ 0)
    (hm : i + j = m) :
    (padicValRat 2 (U.coeff i * coeffA ε j) : ℚ) = wtU U lam i + wtF ε lam j + lam * m := by
  rw [padicValRat.mul hu (coeffA_ne_zero ε j), padicValRat_coeffA, wtU, wtF, ← hm]
  push_cast; ring

/-- Every nonzero coefficient of `U*F` has weighted valuation at least the
sum of the two minima. -/
theorem prod_ge (ε : ℕ → Bool) (U : ℚ[X]) (lam : ℚ) (loU loF : ℕ)
    (hUmin : ∀ i, U.coeff i ≠ 0 → wtU U lam loU ≤ wtU U lam i)
    (hFmin : ∀ j, wtF ε lam loF ≤ wtF ε lam j) (m : ℕ)
    (hm : PowerSeries.coeff m ((U : PowerSeries ℚ) * seriesF ε) ≠ 0) :
    wtU U lam loU + wtF ε lam loF ≤ wtG ε U lam m := by
  rw [coeff_UF] at hm
  have := sum_val_ge (Finset.HasAntidiagonal.antidiagonal m) (fun p => U.coeff p.1 * coeffA ε p.2)
    (wtU U lam loU + wtF ε lam loF + lam * m) (by
      intro p hp hne
      have hu : U.coeff p.1 ≠ 0 := left_ne_zero_of_mul hne
      rw [wt_term ε lam hu (Finset.HasAntidiagonal.mem_antidiagonal.mp hp)]
      linarith [hUmin p.1 hu, hFmin p.2])
  rcases this with h0 | h1
  · exact absurd h0 hm
  · rw [wtG, coeff_UF]; linarith

/-- Below the sum of the smallest minimizers the inequality is strict. -/
theorem prod_gt_low (ε : ℕ → Bool) (U : ℚ[X]) (lam : ℚ) (loU loF : ℕ)
    (hUmin : ∀ i, U.coeff i ≠ 0 → wtU U lam loU ≤ wtU U lam i)
    (hUlt : ∀ i, i < loU → U.coeff i ≠ 0 → wtU U lam loU < wtU U lam i)
    (hFmin : ∀ j, wtF ε lam loF ≤ wtF ε lam j)
    (hFlt : ∀ j, j < loF → wtF ε lam loF < wtF ε lam j) (m : ℕ) (hml : m < loU + loF)
    (hm : PowerSeries.coeff m ((U : PowerSeries ℚ) * seriesF ε) ≠ 0) :
    wtU U lam loU + wtF ε lam loF < wtG ε U lam m := by
  rw [coeff_UF] at hm
  have := sum_val_gt (Finset.HasAntidiagonal.antidiagonal m) (fun p => U.coeff p.1 * coeffA ε p.2)
    (wtU U lam loU + wtF ε lam loF + lam * m) (by
      intro p hp hne
      have hu : U.coeff p.1 ≠ 0 := left_ne_zero_of_mul hne
      have hpm := Finset.HasAntidiagonal.mem_antidiagonal.mp hp
      rw [wt_term ε lam hu hpm]
      rcases lt_or_ge p.1 loU with h1 | h1
      · linarith [hUlt p.1 h1 hu, hFmin p.2]
      · linarith [hUmin p.1 hu, hFlt p.2 (by omega)])
  rcases this with h0 | h1
  · exact absurd h0 hm
  · rw [wtG, coeff_UF]; linarith

/-- Beyond `h + lo_F + 2` the inequality is strict. -/
theorem prod_gt_high (ε : ℕ → Bool) (U : ℚ[X]) (h : ℕ) (hdeg : U.natDegree ≤ h) (lam : ℚ)
    (loU loF : ℕ)
    (hUmin : ∀ i, U.coeff i ≠ 0 → wtU U lam loU ≤ wtU U lam i)
    (hFgt : ∀ j, loF + 2 < j → wtF ε lam loF < wtF ε lam j) (m : ℕ)
    (hml : h + loF + 2 < m)
    (hm : PowerSeries.coeff m ((U : PowerSeries ℚ) * seriesF ε) ≠ 0) :
    wtU U lam loU + wtF ε lam loF < wtG ε U lam m := by
  rw [coeff_UF] at hm
  have := sum_val_gt (Finset.HasAntidiagonal.antidiagonal m) (fun p => U.coeff p.1 * coeffA ε p.2)
    (wtU U lam loU + wtF ε lam loF + lam * m) (by
      intro p hp hne
      have hu : U.coeff p.1 ≠ 0 := left_ne_zero_of_mul hne
      have hpm := Finset.HasAntidiagonal.mem_antidiagonal.mp hp
      have hp1 : p.1 ≤ h := (Polynomial.le_natDegree_of_ne_zero hu).trans hdeg
      rw [wt_term ε lam hu hpm]
      linarith [hUmin p.1 hu, hFgt p.2 (by omega)])
  rcases this with h0 | h1
  · exact absurd h0 hm
  · rw [wtG, coeff_UF]; linarith

/-- At the sum of the smallest minimizers there is no cancellation. -/
theorem prod_eq (ε : ℕ → Bool) (U : ℚ[X]) (lam : ℚ) (loU loF : ℕ) (hU0 : U.coeff loU ≠ 0)
    (hUlt : ∀ i, i < loU → U.coeff i ≠ 0 → wtU U lam loU < wtU U lam i)
    (hUmin : ∀ i, U.coeff i ≠ 0 → wtU U lam loU ≤ wtU U lam i)
    (hFmin : ∀ j, wtF ε lam loF ≤ wtF ε lam j)
    (hFlt : ∀ j, j < loF → wtF ε lam loF < wtF ε lam j) :
    PowerSeries.coeff (loU + loF) ((U : PowerSeries ℚ) * seriesF ε) ≠ 0 ∧
      wtG ε U lam (loU + loF) = wtU U lam loU + wtF ε lam loF := by
  have := sum_val_eq (Finset.HasAntidiagonal.antidiagonal (loU + loF)) (fun p => U.coeff p.1 * coeffA ε p.2)
    (wtU U lam loU + wtF ε lam loF + lam * ((loU + loF : ℕ) : ℚ)) (loU, loF)
    (Finset.HasAntidiagonal.mem_antidiagonal.mpr rfl) (mul_ne_zero hU0 (coeffA_ne_zero ε loF))
    (wt_term ε lam hU0 rfl) (by
      intro p hp hne hne0
      have hu : U.coeff p.1 ≠ 0 := left_ne_zero_of_mul hne0
      have hpm := Finset.HasAntidiagonal.mem_antidiagonal.mp hp
      rw [wt_term ε lam hu hpm]
      rcases lt_or_ge p.1 loU with h1 | h1
      · linarith [hUlt p.1 h1 hu, hFmin p.2]
      · rcases lt_or_ge p.2 loF with h2 | h2
        · linarith [hUmin p.1 hu, hFlt p.2 h2]
        · exact absurd (Prod.ext (by simp; omega) (by simp; omega)) hne)
  rw [coeff_UF, wtG, coeff_UF]
  refine ⟨this.1, ?_⟩
  rw [this.2]; ring

/-! ### The bridging face across a zero block -/

/-- A sequence with nonzero entries on both sides of a gap, whose values
grow faster than every line, has a supporting line touching an entry
before the gap and an entry after it: the face of its lower polygon that
bridges the gap. -/
theorem bridge (nz : ℕ → Prop) [DecidablePred nz] (v : ℕ → ℚ) (t s : ℕ)
    (hA : ∃ m, m ≤ t ∧ nz m) (hblock : ∀ m, t < m → m ≤ t + s → ¬ nz m)
    (hB : ∃ k, t + s < k ∧ nz k)
    (hgrow : ∀ lam : ℚ, ∃ c : ℚ, ∀ m, nz m → c + lam * m ≤ v m) :
    ∃ lam : ℚ, ∃ i k : ℕ, i ≤ t ∧ t + s < k ∧ nz i ∧ nz k ∧
      v k - lam * k = v i - lam * i ∧ ∀ m, nz m → v i - lam * i ≤ v m - lam * m := by
  obtain ⟨i0, hi0t, hi0⟩ := hA
  obtain ⟨k0, hk0, hk0nz⟩ := hB
  set A := (Finset.range (t + 1)).filter nz with hAdef
  have hmemA : ∀ i, i ∈ A ↔ i ≤ t ∧ nz i := by
    intro i; simp only [hAdef, Finset.mem_filter, Finset.mem_range, Nat.lt_succ_iff]
  have hi0A : i0 ∈ A := (hmemA i0).mpr ⟨hi0t, hi0⟩
  have hAne : A.Nonempty := ⟨i0, hi0A⟩
  set sl : ℕ → ℕ → ℚ := fun i k => (v k - v i) / ((k : ℚ) - i) with hsl
  set τ : ℕ → ℚ := fun k => A.sup' hAne (fun i => sl i k) with hτdef
  have hpos : ∀ i k, i ∈ A → t + s < k → (0 : ℚ) < (k : ℚ) - i := by
    intro i k hi hk
    have := ((hmemA i).mp hi).1
    have : (i : ℚ) < k := by exact_mod_cast (show i < k by omega)
    linarith
  set S := τ k0 with hS
  obtain ⟨c, hc⟩ := hgrow (S + 1)
  set N := ⌈v i0 - c - S * i0⌉₊ with hN
  set B' := (Finset.Ioc (t + s) (max N k0)).filter nz with hB'def
  have hmemB' : ∀ k, k ∈ B' ↔ (t + s < k ∧ k ≤ max N k0) ∧ nz k := by
    intro k; simp only [hB'def, Finset.mem_filter, Finset.mem_Ioc]
  have hk0B : k0 ∈ B' := (hmemB' k0).mpr ⟨⟨hk0, le_max_right _ _⟩, hk0nz⟩
  obtain ⟨ks, hksB, hksmin⟩ := B'.exists_min_image τ ⟨k0, hk0B⟩
  have hks : t + s < ks ∧ nz ks := by
    have := (hmemB' ks).mp hksB; exact ⟨this.1.1, this.2⟩
  have hτ : ∀ k, t + s < k → nz k → τ ks ≤ τ k := by
    intro k hk hnz
    by_cases hkN : k ≤ max N k0
    · exact hksmin k ((hmemB' k).mpr ⟨⟨hk, hkN⟩, hnz⟩)
    · have hkN' : N < k := lt_of_le_of_lt (le_max_left _ _) (lt_of_not_ge hkN)
      have h1 : sl i0 k ≤ τ k := Finset.le_sup' (fun i => sl i k) hi0A
      have h2 : S < sl i0 k := by
        rw [hsl, lt_div_iff₀ (hpos i0 k hi0A hk)]
        have h3 := hc k hnz
        have h4 := Nat.le_ceil (v i0 - c - S * i0)
        have h5 : (N : ℚ) + 1 ≤ k := by exact_mod_cast hkN'
        rw [← hN] at h4
        nlinarith
      have h3 : τ ks ≤ S := hksmin k0 hk0B
      linarith
  obtain ⟨is, hisA, his⟩ := Finset.exists_mem_eq_sup' hAne (fun i => sl i ks)
  have hisA' := (hmemA is).mp hisA
  set lam := τ ks with hlam
  have hlam' : lam * ((ks : ℚ) - is) = v ks - v is := by
    have hp := hpos is ks hisA hks.1
    have : lam = sl is ks := his
    rw [this, hsl]; field_simp
  have hleft : ∀ i ∈ A, v is - lam * is ≤ v i - lam * i := by
    intro i hi
    have h1 : sl i ks ≤ lam := Finset.le_sup' (fun i => sl i ks) hi
    rw [hsl, div_le_iff₀ (hpos i ks hi hks.1)] at h1
    linarith
  refine ⟨lam, is, ks, hisA'.1, hks.1, hisA'.2, hks.2, by linarith, ?_⟩
  intro m hm
  by_cases hmt : m ≤ t
  · exact hleft m ((hmemA m).mpr ⟨hmt, hm⟩)
  · have hmts : t + s < m := by
      by_contra hc'
      exact hblock m (by omega) (by omega) hm
    obtain ⟨i2, hi2A, hi2⟩ := Finset.exists_mem_eq_sup' hAne (fun i => sl i m)
    have h1 : lam ≤ sl i2 m := by
      have := hτ m hmts hm
      rw [hτdef] at this; simp only at this; rw [hi2] at this; exact this
    rw [hsl, le_div_iff₀ (hpos i2 m hi2A hmts)] at h1
    have := hleft i2 hi2A
    linarith

/-! ### The zero-block lemma -/

/-- The zero-block lemma: for nonzero `U` of degree at most `h`, the
coefficients of `U*F` have no `h+2` consecutive zeros beyond a nonzero
coefficient. -/
theorem zero_block (ε : ℕ → Bool) (h : ℕ) (U : ℚ[X]) (hU : U ≠ 0) (hdeg : U.natDegree ≤ h)
    (b m : ℕ) (hmb : m < b)
    (hm : PowerSeries.coeff m ((U : PowerSeries ℚ) * seriesF ε) ≠ 0) :
    ∃ j < h + 2, PowerSeries.coeff (b + j) ((U : PowerSeries ℚ) * seriesF ε) ≠ 0 := by
  classical
  by_contra hcon
  have hzero : ∀ j, j < h + 2 → PowerSeries.coeff (b + j) ((U : PowerSeries ℚ) * seriesF ε) = 0 :=
    fun j hj => by_contra fun hne => hcon ⟨j, hj, hne⟩
  set g : ℕ → ℚ := fun m => PowerSeries.coeff m ((U : PowerSeries ℚ) * seriesF ε) with hg
  set t := b - 1 with ht
  have hgrow : ∀ lam : ℚ, ∃ c : ℚ, ∀ m, g m ≠ 0 → c + lam * m ≤ padicValRat 2 (g m) := by
    intro lam
    obtain ⟨loU, _, hUmin, _⟩ := U_min U hU lam
    obtain ⟨loF, hFmin, _, _⟩ := F_min ε lam
    refine ⟨wtU U lam loU + wtF ε lam loF, fun m hm => ?_⟩
    have := prod_ge ε U lam loU loF hUmin hFmin m hm
    rw [wtG] at this; linarith
  have hB : ∃ k, t + (h + 2) < k ∧ g k ≠ 0 := by
    set T := t + (h + 2)
    set lam : ℚ := (vF ε (T + 1) : ℚ) + 1 with hlam
    obtain ⟨loU, hU0, hUmin, hUlt⟩ := U_min U hU lam
    obtain ⟨loF, hFmin, hFlt, _⟩ := F_min ε lam
    have hTlo : T < loF := by
      by_contra hle
      have h1 := hFmin (T + 1)
      simp only [wtF] at h1
      have h2 := vF_nonneg ε loF
      have h3 : (1 : ℚ) ≤ ((T + 1 : ℕ) : ℚ) - loF := by
        have : loF + 1 ≤ T + 1 := by omega
        have : ((loF + 1 : ℕ) : ℚ) ≤ ((T + 1 : ℕ) : ℚ) := by exact_mod_cast this
        push_cast at this ⊢; linarith
      have h4 : (0 : ℚ) ≤ vF ε loF := by exact_mod_cast h2
      have h5 : (0 : ℚ) < lam := by
        have := vF_nonneg ε (T + 1)
        have : (0 : ℚ) ≤ vF ε (T + 1) := by exact_mod_cast this
        linarith
      nlinarith
    exact ⟨loU + loF, by omega, (prod_eq ε U lam loU loF hU0 hUlt hUmin hFmin hFlt).1⟩
  obtain ⟨lam, i, k, hit, hk, hi, hknz, heq, hmin⟩ :=
    bridge (fun m => g m ≠ 0) (fun m => (padicValRat 2 (g m) : ℚ)) t (h + 2)
      ⟨m, by omega, hm⟩
      (fun m' h1 h2 hne => hne (by
        have := hzero (m' - b) (by omega)
        rwa [show b + (m' - b) = m' by omega] at this))
      hB hgrow
  obtain ⟨loU, hU0, hUmin, hUlt⟩ := U_min U hU lam
  obtain ⟨loF, hFmin, hFlt, hFgt⟩ := F_min ε lam
  obtain ⟨hlo0, hlo⟩ := prod_eq ε U lam loU loF hU0 hUlt hUmin hFmin hFlt
  have hwi : wtG ε U lam i = wtU U lam loU + wtF ε lam loF := by
    have h1 := hmin (loU + loF) hlo0
    have h2 := prod_ge ε U lam loU loF hUmin hFmin i hi
    simp only [wtG] at hlo h2 ⊢
    push_cast at h1 hlo
    linarith
  have hwk : wtG ε U lam k = wtU U lam loU + wtF ε lam loF := by
    simp only [wtG] at hwi ⊢; linarith
  have hil : loU + loF ≤ i := by
    by_contra hlt
    have := prod_gt_low ε U lam loU loF hUmin hUlt hFmin hFlt i (by omega) hi
    linarith
  have hkh : k ≤ h + loF + 2 := by
    by_contra hlt
    have := prod_gt_high ε U h hdeg lam loU loF hUmin hFgt k (by omega) hknz
    linarith
  omega

/-! ### Coefficients of polynomial multiples of `F` -/

theorem coeff_mono_mul (ε : ℕ → Bool) (c : ℚ) (e m : ℕ) :
    PowerSeries.coeff m (((C c * X ^ e : ℚ[X]) : PowerSeries ℚ) * seriesF ε) =
      c * (if e ≤ m then coeffA ε (m - e) else 0) := by
  rw [Polynomial.coe_mul, Polynomial.coe_C, Polynomial.coe_pow, Polynomial.coe_X, mul_assoc,
    PowerSeries.coeff_C_mul, PowerSeries.coeff_X_pow_mul']
  split_ifs <;> simp [seriesF, PowerSeries.coeff_mk]

theorem coeff_sum_mul (ε : ℕ → Bool) {ι : Type} (s : Finset ι) (f : ι → ℚ[X]) (m : ℕ) :
    PowerSeries.coeff m (((∑ i ∈ s, f i : ℚ[X]) : PowerSeries ℚ) * seriesF ε) =
      ∑ i ∈ s, PowerSeries.coeff m ((f i : PowerSeries ℚ) * seriesF ε) := by
  rw [show ((∑ i ∈ s, f i : ℚ[X]) : PowerSeries ℚ) = ∑ i ∈ s, (f i : PowerSeries ℚ) from
    map_sum Polynomial.coeToPowerSeries.ringHom f s, Finset.sum_mul, map_sum]

/-- The first nonzero coefficient of `U*F` sits at the trailing degree of
`U`, since `a_0 ≠ 0`. -/
theorem coeff_trailing_ne_zero (ε : ℕ → Bool) (U : ℚ[X]) (hU : U ≠ 0) :
    PowerSeries.coeff U.natTrailingDegree ((U : PowerSeries ℚ) * seriesF ε) ≠ 0 := by
  rw [coeff_UF, Finset.sum_eq_single (U.natTrailingDegree, 0)]
  · exact mul_ne_zero (Polynomial.trailingCoeff_nonzero_iff_nonzero.mpr hU)
      (coeffA_ne_zero ε 0)
  · intro p hp hne
    have hpm := Finset.HasAntidiagonal.mem_antidiagonal.mp hp
    have hlt : p.1 < U.natTrailingDegree := by
      by_contra hge
      exact hne (Prod.ext (by simp; omega) (by simp; omega))
    rw [Polynomial.coeff_eq_zero_of_lt_natTrailingDegree hlt, zero_mul]
  · intro h; exact absurd (Finset.HasAntidiagonal.mem_antidiagonal.mpr (by simp)) h

/-- `q^(kM)` times the `k`-th shifted coefficient `a_(m-k)`: the
contribution of `r_k` to the coefficient of `X^m` in `QF`. -/
noncomputable def basisCoeff (ε : ℕ → Bool) (n k m : ℕ) : ℚ :=
  qBase ^ (k * (8 * n)) * (if k ≤ m then coeffA ε (m - k) else 0)

theorem coeff_QF (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℚ) (m : ℕ) :
    PowerSeries.coeff m ((polyQ n r : PowerSeries ℚ) * seriesF ε) =
      ∑ k : Fin (2 * n + 1), r k * basisCoeff ε n k m := by
  rw [polyQ, coeff_sum_mul]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [coeff_mono_mul, basisCoeff]; ring

/-- The local matrix: row `i` is the coefficient of `X^(M+1+i)` in `QF`. -/
noncomputable def localMat (ε : ℕ → Bool) (n : ℕ) : Matrix (Fin n) (Fin (2 * n + 1)) ℚ :=
  fun i k => basisCoeff ε n k (8 * n + 1 + i)

theorem localMat_mulVec (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℚ) (i : Fin n) :
    ((localMat ε n).mulVec r) i =
      PowerSeries.coeff (8 * n + 1 + i) ((polyQ n r : PowerSeries ℚ) * seriesF ε) := by
  rw [coeff_QF]
  simp only [Matrix.mulVec, dotProduct, localMat]
  exact Finset.sum_congr rfl fun k _ => mul_comm _ _

theorem mem_kernelSet (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℚ) :
    r ∈ kernelSet ε n ↔ (localMat ε n).mulVec r = 0 := by
  set G := (polyQ n r : PowerSeries ℚ) * seriesF ε with hG
  have hd : ∀ m, PowerSeries.coeff m (G - (polyP ε n r : PowerSeries ℚ)) =
      if m < 8 * n + 1 then 0 else PowerSeries.coeff m G := by
    intro m
    rw [map_sub, Polynomial.coeff_coe, polyP, PowerSeries.coeff_trunc, ← hG]
    split_ifs <;> simp
  rw [kernelSet, Set.mem_ofPred_eq]
  constructor
  · intro hr
    funext i
    rw [localMat_mulVec, Pi.zero_apply]
    have hlt : ((8 * n + 1 + i : ℕ) : ℕ∞) < ((8 * n + n + 1 : ℕ) : ℕ∞) := by
      exact_mod_cast (show 8 * n + 1 + (i : ℕ) < 8 * n + n + 1 by omega)
    have := PowerSeries.coeff_of_lt_order (8 * n + 1 + i) (lt_of_lt_of_le hlt hr)
    rwa [hd, ite_eq_right (by omega)] at this
  · intro hA
    apply PowerSeries.nat_le_order
    intro m hm
    rw [hd]
    split_ifs with h1
    · rfl
    · have := congrFun hA ⟨m - (8 * n + 1), by omega⟩
      rw [localMat_mulVec] at this
      simpa [show 8 * n + 1 + (m - (8 * n + 1)) = m by omega] using this

theorem kernelSet_eq (ε : ℕ → Bool) (n : ℕ) :
    ((LinearMap.ker (localMat ε n).mulVecLin : Submodule ℚ (Fin (2 * n + 1) → ℚ)) :
      Set (Fin (2 * n + 1) → ℚ)) = kernelSet ε n := by
  ext r
  simp [mem_kernelSet]

/-! ### The reversed row polynomial -/

/-- `Γ(X) = ∑_{i<n} γ_i X^(n-1-i)`, the reversal of a row relation. -/
noncomputable def polyGamma (n : ℕ) (γ : Fin n → ℚ) : ℚ[X] :=
  ∑ i : Fin n, C (γ i) * X ^ (n - 1 - i)

theorem coeff_Gamma_F (ε : ℕ → Bool) (n : ℕ) (γ : Fin n → ℚ) (e : ℕ) (he : n ≤ e + 1) :
    PowerSeries.coeff e ((polyGamma n γ : PowerSeries ℚ) * seriesF ε) =
      ∑ i : Fin n, γ i * coeffA ε (e + 1 + i - n) := by
  rw [polyGamma, coeff_sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  have := i.isLt
  rw [coeff_mono_mul, ite_eq_left (by omega), show e - (n - 1 - i) = e + 1 + i - n by omega]

theorem polyGamma_coeff (n : ℕ) (γ : Fin n → ℚ) (i : Fin n) :
    (polyGamma n γ).coeff (n - 1 - i) = γ i := by
  rw [polyGamma, Polynomial.finsetSum_coeff, Finset.sum_eq_single i]
  · rw [Polynomial.coeff_C_mul_X_pow, ite_eq_left rfl]
  · intro j _ hji
    rw [Polynomial.coeff_C_mul_X_pow, ite_eq_right]
    intro h
    have := i.isLt; have := j.isLt
    exact hji (Fin.ext (by omega))
  · intro h; exact absurd (Finset.mem_univ i) h

theorem polyGamma_eq_zero (n : ℕ) (γ : Fin n → ℚ) (h : polyGamma n γ = 0) : γ = 0 := by
  funext i
  rw [← polyGamma_coeff n γ i, h, Polynomial.coeff_zero, Pi.zero_apply]

theorem natDegree_polyGamma (n : ℕ) (γ : Fin n → ℚ) : (polyGamma n γ).natDegree ≤ n - 1 := by
  apply Polynomial.natDegree_sum_le_of_forall_le
  intro i _
  exact (Polynomial.natDegree_C_mul_X_pow_le _ _).trans (by omega)

/-! ### Full row rank -/

/-- The rows of the local equations are independent: a relation `γ`
reverses to a polynomial of degree `≤ n-1` whose product with `F` has the
`2n+1` zeros at `M-n, …, M+n`. -/
theorem rows_independent (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (γ : Fin n → ℚ)
    (h : ∀ k, k ≤ 2 * n → ∑ i : Fin n, γ i * coeffA ε (8 * n + 1 + i - k) = 0) : γ = 0 := by
  by_contra hγ
  have hΓ : polyGamma n γ ≠ 0 := fun h0 => hγ (polyGamma_eq_zero n γ h0)
  have htr : (polyGamma n γ).natTrailingDegree < 7 * n :=
    lt_of_le_of_lt ((Polynomial.natTrailingDegree_le_natDegree _).trans (natDegree_polyGamma n γ))
      (by omega)
  obtain ⟨j, hj, hne⟩ := zero_block ε (n - 1) _ hΓ (natDegree_polyGamma n γ) (7 * n) _ htr
    (coeff_trailing_ne_zero ε _ hΓ)
  apply hne
  rw [coeff_Gamma_F ε n γ _ (by omega)]
  rw [← h (2 * n - j) (by omega)]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [show 7 * n + j + 1 + i - n = 8 * n + 1 + i - (2 * n - j) by omega]

theorem localMat_rank (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) : (localMat ε n).rank = n := by
  rw [← Matrix.rank_transpose]
  have hinj : Function.Injective (localMat ε n).transpose.mulVecLin := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro γ hγ
    apply rows_independent ε n hn γ
    intro k hk
    have h1 := congrFun hγ ⟨k, by omega⟩
    simp only [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, Matrix.transpose_apply,
      localMat, basisCoeff, Pi.zero_apply] at h1
    have hq : qBase ^ (k * (8 * n)) ≠ 0 := pow_ne_zero _ qBase_ne_zero
    have h2 : qBase ^ (k * (8 * n)) * ∑ i : Fin n, γ i * coeffA ε (8 * n + 1 + i - k) = 0 := by
      rw [Finset.mul_sum, ← h1]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [ite_eq_left (by omega)]; ring
    exact (mul_eq_zero.mp h2).resolve_left hq
  unfold Matrix.rank
  rw [LinearMap.finrank_range_of_inj hinj, Module.finrank_fin_fun]

theorem kernel_dim (ε : ℕ → Bool) : kernelDim ε := by
  intro n hn
  refine ⟨LinearMap.ker (localMat ε n).mulVecLin, kernelSet_eq ε n, ?_⟩
  have h1 := LinearMap.finrank_range_add_finrank_ker (localMat ε n).mulVecLin
  rw [Module.finrank_fin_fun] at h1
  have h2 := localMat_rank ε n hn
  unfold Matrix.rank at h2
  omega

/-! ### The two evaluation functionals -/

/-- `T_k = ∑_{m ≤ L-1} [k ≤ m] a_(m-k) z^m`, the value at `z` of the
truncation of `X^k F` below degree `L`. -/
noncomputable def truncVal (ε : ℕ → Bool) (L k : ℕ) : ℚ :=
  ∑ m ∈ Finset.range L, (if k ≤ m then coeffA ε (m - k) else 0) * zPoint ^ m

theorem truncVal_succ (ε : ℕ → Bool) (L k : ℕ) :
    truncVal ε (L + 1) (k + 1) = zPoint * truncVal ε L k := by
  rw [truncVal, Finset.sum_range_succ', ite_eq_right (by omega), zero_mul, add_zero, truncVal,
    Finset.mul_sum]
  refine Finset.sum_congr rfl fun m _ => ?_
  by_cases hkm : k ≤ m
  · rw [ite_eq_left (by omega), ite_eq_left hkm, show m + 1 - (k + 1) = m - k by omega]; ring
  · rw [ite_eq_right (by omega), ite_eq_right hkm]; ring

/-- The telescoping step `T_(k+1) - z T_k = -a_(M-k) z^(M+1)`. -/
theorem truncVal_step (ε : ℕ → Bool) (M k : ℕ) (hk : k ≤ M) :
    truncVal ε (M + 1) (k + 1) = zPoint * truncVal ε (M + 1) k - coeffA ε (M - k) * zPoint ^ (M + 1) := by
  have h1 := truncVal_succ ε (M + 1) k
  rw [truncVal, Finset.sum_range_succ, ite_eq_left (by omega),
    show M + 1 - (k + 1) = M - k by omega] at h1
  rw [truncVal]; linarith

theorem eval_polyQ (n : ℕ) (r : Fin (2 * n + 1) → ℚ) :
    (polyQ n r).eval zPoint = ∑ k : Fin (2 * n + 1), r k * (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ)) := by
  rw [polyQ, Polynomial.eval_finsetSum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X]; ring

theorem eval_polyP (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℚ) :
    (polyP ε n r).eval zPoint =
      ∑ k : Fin (2 * n + 1), r k * (qBase ^ ((k : ℕ) * (8 * n)) * truncVal ε (8 * n + 1) k) := by
  rw [polyP, Polynomial.eval_eq_sum_range' (PowerSeries.natDegree_trunc_lt _ _)]
  simp_rw [PowerSeries.coeff_trunc]
  rw [Finset.sum_congr rfl fun m hm => by rw [ite_eq_left (Finset.mem_range.mp hm)]]
  simp_rw [coeff_QF, basisCoeff, truncVal, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun m _ => ?_
  ring

/-! ### Independence of the two evaluation functionals -/

/-- The relation polynomial `U = α z^(M+1) X^n + (X - z) Γ` of a
functional `α P(z) + β Q(z)` written through the rows `γ`. -/
noncomputable def polyU (n : ℕ) (α : ℚ) (γ : Fin n → ℚ) : ℚ[X] :=
  C (α * zPoint ^ (8 * n + 1)) * X ^ n + (X - C zPoint) * polyGamma n γ

theorem coeff_U_F (ε : ℕ → Bool) (n : ℕ) (α : ℚ) (γ : Fin n → ℚ) (k : ℕ) (hk : k < 2 * n) :
    PowerSeries.coeff (8 * n + n - k) ((polyU n α γ : PowerSeries ℚ) * seriesF ε) =
      α * zPoint ^ (8 * n + 1) * coeffA ε (8 * n - k) +
        ∑ i : Fin n, γ i * coeffA ε (8 * n + i - k) -
        zPoint * ∑ i : Fin n, γ i * coeffA ε (8 * n + 1 + i - k) := by
  have he : 8 * n + n - k = (8 * n + n - k - 1) + 1 := by omega
  have hsplit : (((X - C zPoint) * polyGamma n γ : ℚ[X]) : PowerSeries ℚ) * seriesF ε =
      PowerSeries.X * ((polyGamma n γ : PowerSeries ℚ) * seriesF ε) -
        PowerSeries.C zPoint * ((polyGamma n γ : PowerSeries ℚ) * seriesF ε) := by
    rw [Polynomial.coe_mul, Polynomial.coe_sub, Polynomial.coe_X, Polynomial.coe_C]; ring
  rw [polyU, Polynomial.coe_add, add_mul, map_add, coeff_mono_mul, ite_eq_left (by omega),
    show 8 * n + n - k - n = 8 * n - k by omega, hsplit, map_sub, he,
    PowerSeries.coeff_succ_X_mul, PowerSeries.coeff_C_mul,
    coeff_Gamma_F ε n γ _ (by omega), coeff_Gamma_F ε n γ _ (by omega), ← he]
  have h1 : ∑ i : Fin n, γ i * coeffA ε (8 * n + n - k + i - n) =
      ∑ i : Fin n, γ i * coeffA ε (8 * n + i - k) :=
    Finset.sum_congr rfl fun i _ => by rw [show 8 * n + n - k + i - n = 8 * n + i - k by omega]
  have h2 : ∑ i : Fin n, γ i * coeffA ε (8 * n + n - k + 1 + i - n) =
      ∑ i : Fin n, γ i * coeffA ε (8 * n + 1 + i - k) :=
    Finset.sum_congr rfl fun i _ => by rw [show 8 * n + n - k + 1 + i - n = 8 * n + 1 + i - k by omega]
  rw [h1, h2]; ring

theorem natDegree_polyU (n : ℕ) (hn : 1 ≤ n) (α : ℚ) (γ : Fin n → ℚ) :
    (polyU n α γ).natDegree ≤ n := by
  apply Polynomial.natDegree_add_le_of_degree_le (Polynomial.natDegree_C_mul_X_pow_le _ _)
  refine (Polynomial.natDegree_mul_le).trans ?_
  rw [Polynomial.natDegree_X_sub_C]
  have := natDegree_polyGamma n γ
  omega

theorem eval_rank (ε : ℕ → Bool) : evalRank ε := by
  intro n hn
  set K := LinearMap.ker (localMat ε n).mulVecLin with hKdef
  set wP : Fin (2 * n + 1) → ℚ :=
    fun k => qBase ^ ((k : ℕ) * (8 * n)) * truncVal ε (8 * n + 1) k with hwP
  set wQ : Fin (2 * n + 1) → ℚ :=
    fun k => qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ) with hwQ
  set evL : (Fin (2 * n + 1) → ℚ) →ₗ[ℚ] ℚ × ℚ :=
    (Fintype.linearCombination ℚ wP).prod (Fintype.linearCombination ℚ wQ) with hevL
  have hfun : (fun r : Fin (2 * n + 1) → ℚ =>
      ((polyP ε n r).eval zPoint, (polyQ n r).eval zPoint)) = ⇑evL := by
    funext r
    refine Prod.ext ?_ ?_ <;>
      simp [hevL, Fintype.linearCombination_apply, eval_polyP, eval_polyQ, hwP, hwQ]
  rw [hfun, ← kernelSet_eq, ← Submodule.map_coe, Submodule.span_eq]
  suffices hT : Submodule.map evL K = ⊤ by
    rw [hT, finrank_top, Module.finrank_prod, Module.finrank_self]
  by_contra hne
  obtain ⟨f, hf0, hfK⟩ :=
    Submodule.exists_dual_map_eq_bot_of_lt_top (lt_top_iff_ne_top.mpr hne) inferInstance
  have hφ : f ∘ₗ evL ∈ K.dualAnnihilator := by
    rw [Submodule.mem_dualAnnihilator]
    intro r hr
    have : f (evL r) ∈ Submodule.map f (Submodule.map evL K) := ⟨evL r, ⟨r, hr, rfl⟩, rfl⟩
    rw [hfK, Submodule.mem_bot] at this
    exact this
  rw [hKdef, ← LinearMap.range_dualMap_eq_dualAnnihilator_ker] at hφ
  obtain ⟨ψ, hψ⟩ := hφ
  set γ : Fin n → ℚ := fun i => ψ (fun j => if i = j then 1 else 0) with hγ
  set α := f (1, 0) with hα
  set β := f (0, 1) with hβ
  have hf : ∀ x y : ℚ, f (x, y) = α * x + β * y := by
    intro x y
    have : ((x, y) : ℚ × ℚ) = x • ((1 : ℚ), (0 : ℚ)) + y • ((0 : ℚ), (1 : ℚ)) := by simp
    rw [this, map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul]; ring
  have hE : ∀ k, k ≤ 2 * n → α * truncVal ε (8 * n + 1) k + β * zPoint ^ k =
      ∑ i : Fin n, γ i * coeffA ε (8 * n + 1 + i - k) := by
    intro k hk
    have h1 := LinearMap.congr_fun hψ (Pi.single (⟨k, by omega⟩ : Fin (2 * n + 1)) 1)
    rw [LinearMap.dualMap_apply, LinearMap.comp_apply, Matrix.mulVecLin_apply,
      Matrix.mulVec_single_one, LinearMap.pi_apply_eq_sum_univ] at h1
    have h2 : evL (Pi.single (⟨k, by omega⟩ : Fin (2 * n + 1)) 1) =
        (wP ⟨k, by omega⟩, wQ ⟨k, by omega⟩) := by
      simp [hevL, Fintype.linearCombination_apply, Pi.single_apply]
    rw [h2, hf] at h1
    simp only [Matrix.col_apply, localMat, basisCoeff, smul_eq_mul, hwP, hwQ] at h1
    have hq : qBase ^ (k * (8 * n)) ≠ 0 := pow_ne_zero _ qBase_ne_zero
    apply mul_left_cancel₀ hq
    rw [Finset.mul_sum]
    have h3 : ∑ i : Fin n, qBase ^ (k * (8 * n)) * (γ i * coeffA ε (8 * n + 1 + i - k)) =
        ∑ i : Fin n, qBase ^ (k * (8 * n)) *
          (if k ≤ 8 * n + 1 + (i : ℕ) then coeffA ε (8 * n + 1 + i - k) else 0) * γ i :=
      Finset.sum_congr rfl fun i _ => by rw [ite_eq_left (by omega)]; ring
    rw [h3, h1]; ring
  have hrel : ∀ k, k < 2 * n →
      α * zPoint ^ (8 * n + 1) * coeffA ε (8 * n - k) +
        ∑ i : Fin n, γ i * coeffA ε (8 * n + i - k) -
        zPoint * ∑ i : Fin n, γ i * coeffA ε (8 * n + 1 + i - k) = 0 := by
    intro k hk
    have e1 := hE (k + 1) (by omega)
    have e0 := hE k (by omega)
    rw [truncVal_step ε (8 * n) k (by omega)] at e1
    have hidx : ∑ i : Fin n, γ i * coeffA ε (8 * n + 1 + i - (k + 1)) =
        ∑ i : Fin n, γ i * coeffA ε (8 * n + i - k) :=
      Finset.sum_congr rfl fun i _ => by rw [show 8 * n + 1 + i - (k + 1) = 8 * n + i - k by omega]
    rw [hidx] at e1
    rw [← e1, ← e0]; ring
  have hz : zPoint ≠ 0 := by norm_num [zPoint]
  have hUzero : polyU n α γ = 0 := by
    by_contra hU
    have hdeg := natDegree_polyU n (by omega) α γ
    have htr : (polyU n α γ).natTrailingDegree < 7 * n + 1 :=
      lt_of_le_of_lt ((Polynomial.natTrailingDegree_le_natDegree _).trans hdeg) (by omega)
    obtain ⟨j, hj, hne⟩ := zero_block ε n _ hU hdeg (7 * n + 1) _ htr
      (coeff_trailing_ne_zero ε _ hU)
    apply hne
    have := coeff_U_F ε n α γ (2 * n - 1 - j) (by omega)
    rw [show 8 * n + n - (2 * n - 1 - j) = 7 * n + 1 + j by omega] at this
    rw [this, hrel (2 * n - 1 - j) (by omega)]
  have hα0 : α = 0 := by
    have := congrArg (Polynomial.eval zPoint) hUzero
    simp only [polyU, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C,
      Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_sub, sub_self, zero_mul, add_zero,
      Polynomial.eval_zero] at this
    rcases mul_eq_zero.mp this with h | h
    · rcases mul_eq_zero.mp h with h' | h'
      · exact h'
      · exact absurd (pow_eq_zero_iff (by omega) |>.mp h') hz
    · exact absurd (pow_eq_zero_iff (by omega) |>.mp h) hz
  have hΓ : polyGamma n γ = 0 := by
    have : (X - C zPoint) * polyGamma n γ = 0 := by
      simpa [polyU, hα0] using hUzero
    exact (mul_eq_zero.mp this).resolve_left (Polynomial.X_sub_C_ne_zero _)
  have hγ0 := polyGamma_eq_zero n γ hΓ
  have hβ0 : β = 0 := by
    have := hE 0 (by omega)
    simpa [hα0, hγ0] using this
  apply hf0
  refine LinearMap.ext fun p => ?_
  rcases p with ⟨x, y⟩
  rw [hf, hα0, hβ0]; simp

/-! ### The claim -/

theorem claim : statement := fun ε =>
  ⟨kernel_dim ε, eval_rank ε, fun h U hU hdeg b m hmb hm => zero_block ε h U hU hdeg b m hmb hm⟩

end Collatz.L4471
