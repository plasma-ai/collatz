/-
Collatz/G2Divergence/L4823_LagCollisionPriceAndFiniteLifts/Proof.lean -- proof of claim L4823.

Wiki claim: wiki/theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Orthogonality of the characters `e θ ^ k * e φ ^ j` on the torus
  (`integral_chi`), and the expansion of `|F_N|^2` as the sum of the
  characters of the displacements of ordered pairs of times
  (`normSq_sum`); hence `∫ |F_N|^2 = N` (`integral_normSq`) and
  `E_N` is the number of pairs of ordered pairs with equal
  displacement (`integral_fourth`).
* The exact count `E_N + N = 2 N^2 + 4 P_N` (`pairCount_add`): the
  diagonal contributes `N^2`, the pairs `t < t'` and `t' < t`
  contribute equally (`sum_grid_split`), the pairs `t' < t` with a
  fixed lag displacement are the lag counts `a(h, δ)`
  (`card_upper_fiber`, `sum_upper_key`), and `a^2 = a + 2 binom(a, 2)`.
* The mass bound (`mass_lower`): the Cauchy-Schwarz step of the card
  is carried by the pointwise AM-GM inequality
  `X / (1 + l X) ≥ (2 a - a^2) X - a^2 l X^2`, integrated over
  `l ∈ [0, 1]` with `a = 1 / (1 + l E / N)` (`log_ge_quad`) and then
  over the torus, using `∫ X = N`, `∫ X^2 = E`; the multiplier
  integrals combine to `N log (1 + E / N) / (E / N)` (`coef_combine`).
* The price (`price`) from `E_N ≥ N^2` and the mass bound.
* Finite lifts: the lift formula `x_t(r + 2^M m) = x_t(r) +
  w_t 2^(M-t) m` with odd `w_t` (`lift_formula`, `wt_odd`), the
  parities (`lift_parity`), the lag-displacement coefficient and its
  non-vanishing by a parity argument (`lagCoef_ne`), the unique
  possible colliding parameter per triple `(h, t, u)` (`badM_spec`),
  the `binom(N, 3)` count of triples (`card_badSet_le`), and the mass
  bound at `P_N = 0` (`mass_zero_collisions`).
-/
import Collatz.G2Divergence.L4823_LagCollisionPriceAndFiniteLifts.Statement

open MeasureTheory Finset Set

namespace Collatz.L4823

/-! ### Characters and orthogonality -/

lemma norm_e (θ : ℝ) : ‖e θ‖ = 1 := by
  unfold e
  rw [Complex.norm_exp]
  simp

lemma e_ne_zero (θ : ℝ) : e θ ≠ 0 := by
  intro h
  have := norm_e θ
  rw [h] at this
  simp at this

lemma continuous_e : Continuous e := by
  unfold e
  fun_prop

lemma e_zpow (θ : ℝ) (k : ℤ) : e θ ^ k = Complex.exp (2 * Real.pi * Complex.I * (k * θ)) := by
  unfold e
  rw [← Complex.exp_int_mul]
  congr 1
  ring

lemma conj_e (θ : ℝ) : (starRingEnd ℂ) (e θ) = (e θ)⁻¹ := by
  have h1 : (starRingEnd ℂ) (e θ) * e θ = 1 := by
    rw [mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq, norm_e]
    simp
  exact eq_inv_of_mul_eq_one_left h1

instance instIsProbabilityMeasureTorusL4823 : IsProbabilityMeasure torus := by
  unfold torus
  have : IsProbabilityMeasure (volume.restrict (Ioc (0 : ℝ) 1)) :=
    ⟨by simp [Measure.restrict_apply MeasurableSet.univ]⟩
  infer_instance

lemma integral_e_zpow (k : ℤ) :
    ∫ θ in Ioc (0 : ℝ) 1, e θ ^ k = if k = 0 then 1 else 0 := by
  by_cases hk : k = 0
  · simp [hk]
  · simp only [hk, ↓reduceIte]
    have hc : (2 * Real.pi * Complex.I * (k : ℂ)) ≠ 0 := by
      have : (k : ℂ) ≠ 0 := by exact_mod_cast hk
      simp [Real.pi_ne_zero, this, Complex.I_ne_zero]
    have h1 : ∫ θ in Ioc (0 : ℝ) 1, e θ ^ k =
        ∫ θ in (0 : ℝ)..1, Complex.exp ((2 * Real.pi * Complex.I * (k : ℂ)) * θ) := by
      rw [intervalIntegral.integral_of_le zero_le_one]
      refine setIntegral_congr_fun measurableSet_Ioc (fun θ _ => ?_)
      rw [e_zpow]
      congr 1
      ring
    rw [h1, integral_exp_mul_complex hc]
    have h2 : Complex.exp ((2 * Real.pi * Complex.I * (k : ℂ)) * (1 : ℝ)) = 1 := by
      have := Complex.exp_int_mul_two_pi_mul_I k
      rw [← this]
      congr 1
      push_cast
      ring
    rw [h2]
    simp

/-- The character `θ, φ ↦ e θ ^ d.1 * e φ ^ d.2`. -/
noncomputable def chi (d : ℤ × ℤ) (p : ℝ × ℝ) : ℂ := e p.1 ^ d.1 * e p.2 ^ d.2

lemma continuous_chi (d : ℤ × ℤ) : Continuous (chi d) := by
  unfold chi
  have h1 : Continuous fun p : ℝ × ℝ => e p.1 ^ d.1 :=
    (continuous_e.comp continuous_fst).zpow₀ _ (fun p => Or.inl (e_ne_zero _))
  have h2 : Continuous fun p : ℝ × ℝ => e p.2 ^ d.2 :=
    (continuous_e.comp continuous_snd).zpow₀ _ (fun p => Or.inl (e_ne_zero _))
  exact h1.mul h2

lemma norm_chi (d : ℤ × ℤ) (p : ℝ × ℝ) : ‖chi d p‖ = 1 := by
  unfold chi
  rw [norm_mul, norm_zpow, norm_zpow, norm_e, norm_e]
  simp

lemma integrable_chi (d : ℤ × ℤ) : Integrable (chi d) torus :=
  Integrable.of_bound (continuous_chi d).aestronglyMeasurable 1
    (Filter.Eventually.of_forall fun p => (norm_chi d p).le)

lemma integral_chi (d : ℤ × ℤ) : ∫ p, chi d p ∂torus = if d = 0 then 1 else 0 := by
  unfold chi torus
  rw [integral_prod_mul (fun θ => e θ ^ d.1) (fun φ => e φ ^ d.2)]
  rw [integral_e_zpow, integral_e_zpow]
  obtain ⟨k, j⟩ := d
  by_cases hk : k = 0 <;> by_cases hj : j = 0 <;> simp [hk, hj, Prod.ext_iff]

lemma chi_add (d d' : ℤ × ℤ) (p : ℝ × ℝ) : chi (d + d') p = chi d p * chi d' p := by
  unfold chi
  simp only [Prod.fst_add, Prod.snd_add]
  rw [zpow_add₀ (e_ne_zero _), zpow_add₀ (e_ne_zero _)]
  ring

lemma chi_neg (d : ℤ × ℤ) (p : ℝ × ℝ) : chi (-d) p = (starRingEnd ℂ) (chi d p) := by
  unfold chi
  simp only [Prod.fst_neg, Prod.snd_neg, map_mul, map_zpow₀, conj_e, zpow_neg, inv_zpow]

/-! ### Expansion of `|F_N|^2` and the moments -/

/-- The displacement `(t - t', x_t - x_t')` of an ordered pair of times. -/
def disp (x : ℕ → ℤ) (q : ℕ × ℕ) : ℤ × ℤ := ((q.1 : ℤ) - q.2, x q.1 - x q.2)

lemma tapeF_eq_sum_chi (N : ℕ) (x : ℕ → ℤ) (p : ℝ × ℝ) :
    tapeF N x p.1 p.2 = ∑ t ∈ range N, chi ((t : ℤ), x t) p := by
  unfold tapeF chi
  refine Finset.sum_congr rfl (fun t _ => ?_)
  simp [zpow_natCast]

lemma normSq_sum (N : ℕ) (x : ℕ → ℤ) (p : ℝ × ℝ) :
    ((‖tapeF N x p.1 p.2‖ ^ 2 : ℝ) : ℂ) = ∑ q ∈ range N ×ˢ range N, chi (disp x q) p := by
  have h1 : ((‖tapeF N x p.1 p.2‖ ^ 2 : ℝ) : ℂ) =
      tapeF N x p.1 p.2 * (starRingEnd ℂ) (tapeF N x p.1 p.2) := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]
  rw [h1, tapeF_eq_sum_chi, map_sum, Finset.sum_mul_sum, Finset.sum_product]
  refine Finset.sum_congr rfl (fun t _ => Finset.sum_congr rfl (fun t' _ => ?_))
  rw [← chi_neg, ← chi_add]
  rfl

lemma integral_normSq (N : ℕ) (x : ℕ → ℤ) :
    ∫ p, ‖tapeF N x p.1 p.2‖ ^ 2 ∂torus = N := by
  have h1 : ((∫ p, ‖tapeF N x p.1 p.2‖ ^ 2 ∂torus : ℝ) : ℂ) = (N : ℂ) := by
    rw [← integral_complex_ofReal]
    simp_rw [normSq_sum]
    rw [integral_finsetSum _ (fun q _ => integrable_chi _)]
    simp_rw [integral_chi]
    rw [Finset.sum_ite]
    simp only [Finset.sum_const_zero, add_zero, Finset.sum_const, nsmul_eq_mul, mul_one]
    have : ((range N ×ˢ range N).filter fun q => disp x q = 0) =
        (range N).image fun t => (t, t) := by
      ext ⟨a, b⟩
      simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_range, Finset.mem_image,
        Prod.mk.injEq, disp, Prod.mk_eq_zero, sub_eq_zero]
      constructor
      · rintro ⟨⟨ha, hb⟩, hab, -⟩
        have : a = b := by exact_mod_cast hab
        exact ⟨a, ha, rfl, this⟩
      · rintro ⟨t, ht, rfl, rfl⟩
        exact ⟨⟨ht, ht⟩, rfl, rfl⟩
    rw [this, Finset.card_image_of_injective _ (fun a b h => (Prod.mk.inj h).1)]
    simp
  exact_mod_cast h1

/-- Number of ordered pairs of ordered pairs of times with equal displacement. -/
def pairCount (N : ℕ) (x : ℕ → ℤ) : ℕ :=
  (((range N ×ˢ range N) ×ˢ (range N ×ˢ range N)).filter
    fun r => disp x r.1 = disp x r.2).card

lemma integral_fourth (N : ℕ) (x : ℕ → ℤ) : energy N x = pairCount N x := by
  have h1 : ((energy N x : ℝ) : ℂ) = (pairCount N x : ℂ) := by
    unfold energy
    rw [← integral_complex_ofReal]
    have : ∀ p : ℝ × ℝ, (((‖tapeF N x p.1 p.2‖ ^ 4 : ℝ)) : ℂ) =
        ∑ q ∈ (range N ×ˢ range N) ×ˢ (range N ×ˢ range N),
          chi (disp x q.1 - disp x q.2) p := by
      intro p
      have h2 : (((‖tapeF N x p.1 p.2‖ ^ 4 : ℝ)) : ℂ) =
          ((‖tapeF N x p.1 p.2‖ ^ 2 : ℝ) : ℂ) * (starRingEnd ℂ) ((‖tapeF N x p.1 p.2‖ ^ 2 : ℝ) : ℂ) := by
        rw [Complex.conj_ofReal]
        push_cast
        ring
      rw [h2, normSq_sum, map_sum, Finset.sum_mul_sum,
        Finset.sum_product (s := range N ×ˢ range N) (t := range N ×ˢ range N)]
      refine Finset.sum_congr rfl (fun q _ => Finset.sum_congr rfl (fun q' _ => ?_))
      rw [sub_eq_add_neg, chi_add, chi_neg]
    simp_rw [this]
    rw [integral_finsetSum _ (fun q _ => integrable_chi _)]
    simp only [integral_chi, sub_eq_zero, Finset.sum_boole]
    rfl
  exact_mod_cast h1

/-! ### The exact energy identity -/

/-- The square of times `[0, N)^2`. -/
def grid (N : ℕ) : Finset (ℕ × ℕ) := range N ×ˢ range N

/-- Pairs of times `(t + h, t)` with `h ≥ 1`. -/
def upper (N : ℕ) : Finset (ℕ × ℕ) := (grid N).filter fun q => q.2 < q.1

/-- The number of pairs with the same displacement as `q`. -/
def cnt (N : ℕ) (x : ℕ → ℤ) (q : ℕ × ℕ) : ℕ :=
  ((grid N).filter fun q' => disp x q' = disp x q).card

lemma mem_grid {N : ℕ} {q : ℕ × ℕ} : q ∈ grid N ↔ q.1 < N ∧ q.2 < N := by
  simp [grid]

lemma pairCount_eq_sum_cnt (N : ℕ) (x : ℕ → ℤ) :
    pairCount N x = ∑ q ∈ grid N, cnt N x q := by
  unfold pairCount cnt
  rw [Finset.card_filter, Finset.sum_product]
  refine Finset.sum_congr rfl (fun q _ => ?_)
  rw [Finset.card_filter]
  refine Finset.sum_congr rfl (fun q' _ => ?_)
  simp only [eq_comm]

lemma disp_swap (x : ℕ → ℤ) (q : ℕ × ℕ) : disp x q.swap = - disp x q := by
  simp [disp]

lemma card_upper_fiber (N : ℕ) (x : ℕ → ℤ) (h : ℕ) (hh : 1 ≤ h) (δ : ℤ) :
    ((upper N).filter fun q => disp x q = ((h : ℤ), δ)).card = lagCount N x h δ := by
  unfold lagCount
  symm
  refine Finset.card_bij (fun t _ => (t + h, t)) ?_ ?_ ?_
  · intro t ht
    simp only [Finset.mem_filter, Finset.mem_range] at ht
    refine Finset.mem_filter.2 ⟨?_, ?_⟩
    · simp only [upper, grid, Finset.mem_filter, Finset.mem_product, Finset.mem_range]
      exact ⟨⟨ht.2.1, ht.1⟩, by omega⟩
    · simp only [disp, Prod.mk.injEq]
      exact ⟨by push_cast; ring, ht.2.2⟩
  · intro a _ b _ hab
    exact (Prod.mk.inj hab).2
  · intro q hq
    simp only [upper, grid, Finset.mem_filter, Finset.mem_product, Finset.mem_range, disp,
      Prod.mk.injEq] at hq
    obtain ⟨⟨⟨h1, h2⟩, h3⟩, h4, h5⟩ := hq
    have h6 : q.1 = q.2 + h := by omega
    refine ⟨q.2, ?_, ?_⟩
    · simp only [Finset.mem_filter, Finset.mem_range]
      refine ⟨h2, by omega, ?_⟩
      rw [← h6]; exact h5
    · ext <;> simp [h6]

lemma cnt_of_upper (N : ℕ) (x : ℕ → ℤ) (q : ℕ × ℕ) (hq : q ∈ upper N) :
    cnt N x q = lagCount N x (q.1 - q.2) (x q.1 - x q.2) := by
  simp only [upper, Finset.mem_filter] at hq
  have h1 : (((q.1 - q.2 : ℕ)) : ℤ) = (q.1 : ℤ) - q.2 := by omega
  rw [← card_upper_fiber N x (q.1 - q.2) (by omega)]
  unfold cnt
  congr 1
  ext q'
  simp only [upper, Finset.mem_filter, disp, Prod.mk.injEq, h1, and_assoc]
  constructor
  · rintro ⟨h2, h3, h4⟩
    refine ⟨h2, ?_, h3, h4⟩
    omega
  · rintro ⟨h2, -, h3, h4⟩
    exact ⟨h2, h3, h4⟩

lemma cnt_swap (N : ℕ) (x : ℕ → ℤ) (q : ℕ × ℕ) : cnt N x q.swap = cnt N x q := by
  unfold cnt
  refine Finset.card_bij (fun q' _ => q'.swap) ?_ ?_ ?_
  · intro q' hq'
    simp only [Finset.mem_filter, mem_grid] at hq' ⊢
    refine ⟨⟨hq'.1.2, hq'.1.1⟩, ?_⟩
    rw [disp_swap, hq'.2, disp_swap, neg_neg]
  · intro a _ b _ hab
    simpa using hab
  · intro q' hq'
    simp only [Finset.mem_filter, mem_grid] at hq'
    refine ⟨q'.swap, ?_, by simp⟩
    simp only [Finset.mem_filter, mem_grid]
    refine ⟨⟨hq'.1.2, hq'.1.1⟩, ?_⟩
    rw [disp_swap, disp_swap, hq'.2]

lemma sum_grid_split (N : ℕ) (f : ℕ × ℕ → ℕ) (c : ℕ) (hswap : ∀ q, f q.swap = f q)
    (hdiag : ∀ q ∈ grid N, q.1 = q.2 → f q = c) :
    ∑ q ∈ grid N, f q = N * c + 2 * ∑ q ∈ upper N, f q := by
  rw [← Finset.sum_filter_add_sum_filter_not (grid N) (fun q => q.2 < q.1)]
  rw [← Finset.sum_filter_add_sum_filter_not ((grid N).filter fun q => ¬ q.2 < q.1)
    (fun q => q.1 < q.2)]
  have h1 : ∑ q ∈ ((grid N).filter fun q => ¬ q.2 < q.1).filter (fun q => q.1 < q.2), f q =
      ∑ q ∈ upper N, f q := by
    refine Finset.sum_nbij' Prod.swap Prod.swap ?_ ?_ ?_ ?_ ?_
    · intro q hq
      simp only [upper, Finset.mem_filter, mem_grid, Finset.mem_coe, Prod.fst_swap,
        Prod.snd_swap] at hq ⊢
      omega
    · intro q hq
      simp only [upper, Finset.mem_filter, mem_grid, Finset.mem_coe, Prod.fst_swap,
        Prod.snd_swap] at hq ⊢
      omega
    · intro q _; simp
    · intro q _; simp
    · intro q _; exact (hswap q).symm
  have h2 : ∑ q ∈ ((grid N).filter fun q => ¬ q.2 < q.1).filter (fun q => ¬ q.1 < q.2), f q =
      N * c := by
    rw [Finset.sum_const_nat (m := c) (fun q hq => by
      simp only [Finset.mem_filter, mem_grid] at hq
      exact hdiag q (mem_grid.2 hq.1.1) (by omega))]
    congr 1
    refine Eq.trans (Finset.card_nbij' (t := range N) Prod.fst (fun t => (t, t)) ?_ ?_ ?_ ?_)
      (Finset.card_range N)
    · intro q hq
      simp only [Finset.mem_filter, mem_grid, Finset.mem_coe, Finset.mem_range] at hq ⊢
      omega
    · intro t ht
      simp only [Finset.mem_filter, mem_grid, Finset.mem_coe, Finset.mem_range] at ht ⊢
      omega
    · intro q hq
      simp only [Finset.mem_filter, mem_grid, Finset.mem_coe] at hq
      ext <;> simp <;> omega
    · intro t _; rfl
  rw [h1, h2]
  unfold upper
  ring

lemma card_diag (N : ℕ) : ((grid N).filter fun q => q.1 = q.2).card = N := by
  refine Eq.trans (Finset.card_nbij' (t := range N) Prod.fst (fun t => (t, t)) ?_ ?_ ?_ ?_)
    (Finset.card_range N)
  · intro q hq
    simp only [Finset.mem_filter, mem_grid, Finset.mem_coe, Finset.mem_range] at hq ⊢
    omega
  · intro t ht
    simp only [Finset.mem_coe, Finset.mem_range] at ht
    exact Finset.mem_filter.2 ⟨mem_grid.2 ⟨ht, ht⟩, rfl⟩
  · intro q hq
    simp only [Finset.mem_filter, mem_grid, Finset.mem_coe] at hq
    ext <;> simp <;> omega
  · intro t _; rfl

lemma cnt_diag (N : ℕ) (x : ℕ → ℤ) (q : ℕ × ℕ) (h : q.1 = q.2) : cnt N x q = N := by
  have hd : disp x q = 0 := by
    simp [disp, h]
  unfold cnt
  rw [hd]
  refine Eq.trans ?_ (card_diag N)
  congr 1
  ext q'
  simp only [Finset.mem_filter, disp, Prod.mk_eq_zero, sub_eq_zero]
  constructor
  · rintro ⟨h1, h2, -⟩
    exact ⟨h1, by exact_mod_cast h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, by exact_mod_cast h2, by rw [h2]⟩

/-- A finite window of integers containing every lag displacement. -/
def box (N : ℕ) (x : ℕ → ℤ) : Finset ℤ :=
  Icc (-(2 * ∑ t ∈ range N, |x t|)) (2 * ∑ t ∈ range N, |x t|)

lemma abs_le_sum (N : ℕ) (x : ℕ → ℤ) {t : ℕ} (ht : t < N) : |x t| ≤ ∑ s ∈ range N, |x s| :=
  Finset.single_le_sum (f := fun s => |x s|) (fun s _ => abs_nonneg _) (Finset.mem_range.2 ht)

lemma diff_mem_box (N : ℕ) (x : ℕ → ℤ) {s t : ℕ} (hs : s < N) (ht : t < N) :
    x s - x t ∈ box N x := by
  have h1 := abs_le_sum N x hs
  have h2 := abs_le_sum N x ht
  have h3 := abs_le.1 (abs_sub (x s) (x t))
  simp only [box, Finset.mem_Icc]
  constructor <;> linarith [abs_nonneg (x s), abs_nonneg (x t), le_abs_self (x s),
    neg_abs_le (x s), le_abs_self (x t), neg_abs_le (x t)]

lemma sum_upper_key (N : ℕ) (x : ℕ → ℤ) (φ : ℕ → ℤ → ℕ) :
    ∑ q ∈ upper N, φ (q.1 - q.2) (x q.1 - x q.2) =
      ∑ h ∈ Finset.Ico 1 N, ∑ δ ∈ box N x, lagCount N x h δ * φ h δ := by
  rw [← Finset.sum_product']
  rw [← Finset.sum_fiberwise_of_maps_to (s := upper N) (t := Finset.Ico 1 N ×ˢ box N x)
    (g := fun q => (q.1 - q.2, x q.1 - x q.2))]
  · refine Finset.sum_congr rfl (fun d hd => ?_)
    obtain ⟨h, δ⟩ := d
    simp only [Finset.mem_product, Finset.mem_Ico] at hd
    rw [Finset.sum_congr rfl (g := fun _ => φ h δ) (fun q hq => by
      simp only [Finset.mem_filter, Prod.mk.injEq] at hq
      rw [hq.2.1, hq.2.2]), Finset.sum_const, smul_eq_mul]
    congr 1
    rw [← card_upper_fiber N x h hd.1.1 δ]
    congr 1
    ext q
    simp only [upper, Finset.mem_filter, disp, Prod.mk.injEq, mem_grid]
    constructor
    · rintro ⟨⟨hq, h1⟩, h2, h3⟩
      refine ⟨⟨hq, h1⟩, ?_, h3⟩
      omega
    · rintro ⟨⟨hq, h1⟩, h2, h3⟩
      refine ⟨⟨hq, h1⟩, ?_, h3⟩
      omega
  · intro q hq
    simp only [upper, Finset.mem_filter, mem_grid] at hq
    simp only [Finset.mem_product, Finset.mem_Ico]
    exact ⟨⟨by omega, by omega⟩, diff_mem_box N x hq.1.1 hq.1.2⟩

lemma lagCount_eq_zero (N : ℕ) (x : ℕ → ℤ) (h : ℕ) (δ : ℤ) (hδ : δ ∉ box N x) :
    lagCount N x h δ = 0 := by
  unfold lagCount
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro t ht ⟨h1, h2⟩
  rw [Finset.mem_range] at ht
  exact hδ (h2 ▸ diff_mem_box N x h1 ht)

lemma collisions_eq (N : ℕ) (x : ℕ → ℤ) :
    collisions N x = ∑ h ∈ Finset.Ico 1 N, ∑ δ ∈ box N x, (lagCount N x h δ).choose 2 := by
  unfold collisions
  refine Finset.sum_congr rfl (fun h _ => ?_)
  refine finsum_eq_sum_of_support_subset _ ?_
  intro δ hδ
  by_contra hn
  apply hδ
  simp only [Function.mem_support, Finset.mem_coe] at hδ hn
  simp [lagCount_eq_zero N x h δ hn]

lemma mul_self_eq_add_choose (a : ℕ) : a * a = a + 2 * a.choose 2 := by
  rw [Nat.choose_two_right]
  rcases a with _ | a
  · simp
  · rw [Nat.add_sub_cancel]
    have h1 : (a + 1) * a % 2 = 0 := by
      rcases Nat.even_or_odd a with ⟨k, hk⟩ | ⟨k, hk⟩ <;> subst hk <;> ring_nf <;> omega
    have h2 : (a + 1) * (a + 1) = (a + 1) * a + (a + 1) := by ring
    omega

lemma pairCount_add (N : ℕ) (x : ℕ → ℤ) :
    pairCount N x + N = 2 * (N * N) + 4 * collisions N x := by
  have h1 : pairCount N x = N * N + 2 * ∑ q ∈ upper N, cnt N x q := by
    rw [pairCount_eq_sum_cnt, sum_grid_split N (cnt N x) N (cnt_swap N x)
      (fun q _ hq => cnt_diag N x q hq)]
  have h2 : ∑ q ∈ upper N, cnt N x q = ∑ q ∈ upper N, lagCount N x (q.1 - q.2) (x q.1 - x q.2) :=
    Finset.sum_congr rfl (fun q hq => cnt_of_upper N x q hq)
  have h3 := sum_upper_key N x (fun h δ => lagCount N x h δ)
  have h4 := sum_upper_key N x (fun _ _ => 1)
  have h5 : ∑ q ∈ grid N, (1 : ℕ) = N * 1 + 2 * ∑ q ∈ upper N, (1 : ℕ) :=
    sum_grid_split N (fun _ => 1) 1 (fun _ => rfl) (fun _ _ _ => rfl)
  have h6 : ∑ q ∈ grid N, (1 : ℕ) = N * N := by
    simp [grid]
  have h7 : ∑ h ∈ Finset.Ico 1 N, ∑ δ ∈ box N x, lagCount N x h δ * lagCount N x h δ =
      ∑ h ∈ Finset.Ico 1 N, ∑ δ ∈ box N x, (lagCount N x h δ + 2 * (lagCount N x h δ).choose 2) :=
    Finset.sum_congr rfl (fun h _ => Finset.sum_congr rfl (fun δ _ => mul_self_eq_add_choose _))
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, mul_one] at h4 h7
  rw [collisions_eq]
  omega

/-! ### The logarithmic mass bound -/

/-- The multiplier `1 / (1 + λ k)`. -/
noncomputable def alpha (k l : ℝ) : ℝ := 1 / (1 + l * k)

/-- `∫_0^1 (2 α - α^2) dλ`. -/
noncomputable def coefA (k : ℝ) : ℝ := ∫ l in (0 : ℝ)..1, (2 * alpha k l - alpha k l ^ 2)

/-- `∫_0^1 α^2 λ dλ`. -/
noncomputable def coefB (k : ℝ) : ℝ := ∫ l in (0 : ℝ)..1, alpha k l ^ 2 * l

lemma one_add_pos {k l : ℝ} (hk : 0 < k) (hl : 0 ≤ l) : 0 < 1 + l * k := by positivity

lemma continuousOn_alpha {k : ℝ} (hk : 0 < k) : ContinuousOn (alpha k) (Set.uIcc 0 1) := by
  unfold alpha
  refine ContinuousOn.div continuousOn_const (by fun_prop) (fun l hl => ?_)
  rw [Set.uIcc_of_le zero_le_one] at hl
  exact (one_add_pos hk hl.1).ne'

lemma log_eq_integral {X : ℝ} (hX : 0 ≤ X) :
    Real.log (1 + X) = ∫ l in (0 : ℝ)..1, X / (1 + l * X) := by
  have hpos : ∀ l ∈ Set.uIcc (0 : ℝ) 1, 0 < 1 + l * X := by
    intro l hl
    rw [Set.uIcc_of_le zero_le_one] at hl
    have := hl.1
    positivity
  have := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := fun l : ℝ => Real.log (1 + l * X)) (f' := fun l => X / (1 + l * X)) (a := 0) (b := 1)
    (fun l hl => by
      have h1 : HasDerivAt (fun l : ℝ => 1 + l * X) X l := by
        simpa using ((hasDerivAt_id l).mul_const X).const_add 1
      exact h1.log (hpos l hl).ne')
    (ContinuousOn.intervalIntegrable (by
      refine ContinuousOn.div continuousOn_const (by fun_prop) (fun l hl => (hpos l hl).ne')))
  rw [this]
  simp

lemma pointwise_quad {X l a : ℝ} (hX : 0 ≤ X) (hl : 0 ≤ l) :
    (2 * a - a ^ 2) * X - a ^ 2 * l * X ^ 2 ≤ X / (1 + l * X) := by
  have hz : 0 < 1 + l * X := by positivity
  rw [le_div_iff₀ hz]
  nlinarith [mul_nonneg hX (sq_nonneg (1 - a * (1 + l * X)))]

lemma log_ge_quad {k : ℝ} (hk : 0 < k) {X : ℝ} (hX : 0 ≤ X) :
    coefA k * X - coefB k * X ^ 2 ≤ Real.log (1 + X) := by
  rw [log_eq_integral hX]
  have hA : IntervalIntegrable (fun l => 2 * alpha k l - alpha k l ^ 2) MeasureTheory.volume 0 1 :=
    ContinuousOn.intervalIntegrable (by
      have := continuousOn_alpha hk
      fun_prop)
  have hB : IntervalIntegrable (fun l => alpha k l ^ 2 * l) MeasureTheory.volume 0 1 :=
    ContinuousOn.intervalIntegrable (by
      have := continuousOn_alpha hk
      fun_prop)
  have h1 : coefA k * X - coefB k * X ^ 2 =
      ∫ l in (0 : ℝ)..1, ((2 * alpha k l - alpha k l ^ 2) * X - alpha k l ^ 2 * l * X ^ 2) := by
    unfold coefA coefB
    rw [intervalIntegral.integral_sub (hA.mul_const X) (hB.mul_const (X ^ 2)),
      intervalIntegral.integral_mul_const, intervalIntegral.integral_mul_const]
  rw [h1]
  have hpos : ∀ l ∈ Set.uIcc (0 : ℝ) 1, 0 < 1 + l * X := by
    intro l hl
    rw [Set.uIcc_of_le zero_le_one] at hl
    have := hl.1
    positivity
  refine intervalIntegral.integral_mono_on zero_le_one ?_ ?_ (fun l hl => pointwise_quad hX hl.1)
  · exact (hA.mul_const X).sub (hB.mul_const (X ^ 2))
  · exact ContinuousOn.intervalIntegrable (ContinuousOn.div continuousOn_const (by fun_prop)
      (fun l hl => (hpos l hl).ne'))

lemma integral_alpha {k : ℝ} (hk : 0 < k) : ∫ l in (0 : ℝ)..1, alpha k l = Real.log (1 + k) / k := by
  have hpos : ∀ l ∈ Set.uIcc (0 : ℝ) 1, 0 < 1 + l * k := fun l hl => by
    rw [Set.uIcc_of_le zero_le_one] at hl
    exact one_add_pos hk hl.1
  have := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := fun l : ℝ => Real.log (1 + l * k) / k) (f' := alpha k) (a := 0) (b := 1)
    (fun l hl => by
      have h1 : HasDerivAt (fun l : ℝ => 1 + l * k) k l := by
        simpa using ((hasDerivAt_id l).mul_const k).const_add 1
      have h2 := (h1.log (hpos l hl).ne').div_const k
      convert h2 using 1
      unfold alpha
      field_simp)
    (continuousOn_alpha hk).intervalIntegrable
  rw [this]
  simp

lemma coef_combine {k : ℝ} (hk : 0 < k) (N : ℝ) :
    coefA k * N - coefB k * (k * N) = N * (Real.log (1 + k) / k) := by
  have hA : IntervalIntegrable (fun l => 2 * alpha k l - alpha k l ^ 2) MeasureTheory.volume 0 1 :=
    ContinuousOn.intervalIntegrable (by
      have := continuousOn_alpha hk
      fun_prop)
  have hB : IntervalIntegrable (fun l => alpha k l ^ 2 * l) MeasureTheory.volume 0 1 :=
    ContinuousOn.intervalIntegrable (by
      have := continuousOn_alpha hk
      fun_prop)
  rw [← integral_alpha hk, ← intervalIntegral.integral_const_mul]
  unfold coefA coefB
  rw [← intervalIntegral.integral_mul_const, ← intervalIntegral.integral_mul_const,
    ← intervalIntegral.integral_sub (hA.mul_const N) (hB.mul_const (k * N))]
  refine intervalIntegral.integral_congr (fun l hl => ?_)
  rw [Set.uIcc_of_le zero_le_one] at hl
  have h1 := one_add_pos hk hl.1
  simp only [alpha]
  field_simp
  ring

lemma norm_tapeF_le (N : ℕ) (x : ℕ → ℤ) (p : ℝ × ℝ) : ‖tapeF N x p.1 p.2‖ ≤ N := by
  rw [tapeF_eq_sum_chi]
  refine (norm_sum_le _ _).trans ?_
  simp [norm_chi]

lemma continuous_tapeF (N : ℕ) (x : ℕ → ℤ) : Continuous fun p : ℝ × ℝ => tapeF N x p.1 p.2 := by
  simp_rw [tapeF_eq_sum_chi]
  exact continuous_finsetSum _ (fun t _ => continuous_chi _)

lemma integrable_normSq_pow (N : ℕ) (x : ℕ → ℤ) (n : ℕ) :
    Integrable (fun p : ℝ × ℝ => ‖tapeF N x p.1 p.2‖ ^ n) torus :=
  Integrable.of_bound ((continuous_tapeF N x).norm.pow n).aestronglyMeasurable ((N : ℝ) ^ n)
    (Filter.Eventually.of_forall fun p => by
      rw [norm_pow, norm_norm]
      exact pow_le_pow_left₀ (norm_nonneg _) (norm_tapeF_le N x p) n)

lemma integrable_log (N : ℕ) (x : ℕ → ℤ) :
    Integrable (fun p : ℝ × ℝ => Real.log (1 + ‖tapeF N x p.1 p.2‖ ^ 2)) torus := by
  refine Integrable.of_bound ?_ ((N : ℝ) ^ 2) (Filter.Eventually.of_forall fun p => ?_)
  · refine (Continuous.log (continuous_const.add ((continuous_tapeF N x).norm.pow 2)) (fun p => ?_))
      |>.aestronglyMeasurable
    show 1 + ‖tapeF N x p.1 p.2‖ ^ 2 ≠ 0
    positivity
  · have h0 : 0 ≤ ‖tapeF N x p.1 p.2‖ ^ 2 := by positivity
    have h1 : 0 ≤ Real.log (1 + ‖tapeF N x p.1 p.2‖ ^ 2) := Real.log_nonneg (by linarith)
    rw [Real.norm_of_nonneg h1]
    have h2 := Real.log_le_sub_one_of_pos (show 0 < 1 + ‖tapeF N x p.1 p.2‖ ^ 2 by positivity)
    have h3 := pow_le_pow_left₀ (norm_nonneg _) (norm_tapeF_le N x p) 2
    linarith

lemma energy_identity (N : ℕ) (x : ℕ → ℤ) :
    energy N x = 2 * (N : ℝ) ^ 2 - N + 4 * (collisions N x : ℝ) := by
  rw [integral_fourth]
  have := pairCount_add N x
  have h : (pairCount N x : ℝ) + N = 2 * ((N : ℝ) * N) + 4 * (collisions N x : ℝ) := by
    exact_mod_cast this
  linarith [h]

lemma mass_lower (N : ℕ) (x : ℕ → ℤ) (hN : 1 ≤ N) :
    logMass N x ≥ ((N : ℝ) ^ 2 / energy N x) * Real.log (1 + energy N x / N) := by
  have hNr : (1 : ℝ) ≤ N := by exact_mod_cast hN
  have hE := energy_identity N x
  have hP : (0 : ℝ) ≤ (collisions N x : ℝ) := Nat.cast_nonneg _
  have hEpos : 0 < energy N x := by nlinarith
  set E := energy N x with hEdef
  have hk : 0 < E / N := by positivity
  have hX : ∀ p : ℝ × ℝ, 0 ≤ ‖tapeF N x p.1 p.2‖ ^ 2 := fun p => by positivity
  have h1 : coefA (E / N) * (N : ℝ) - coefB (E / N) * E ≤ logMass N x := by
    have h2 : ∫ p, (coefA (E / N) * ‖tapeF N x p.1 p.2‖ ^ 2 -
        coefB (E / N) * (‖tapeF N x p.1 p.2‖ ^ 2) ^ 2) ∂torus ≤ logMass N x :=
      integral_mono ((((integrable_normSq_pow N x 2).const_mul _).sub
        ((integrable_normSq_pow N x 4).const_mul _ |>.congr (Filter.Eventually.of_forall fun p => by
          simp only; ring)))) (integrable_log N x) (fun p => log_ge_quad hk (hX p))
    refine le_trans (le_of_eq ?_) h2
    rw [integral_sub ((integrable_normSq_pow N x 2).const_mul _)
      (((integrable_normSq_pow N x 4).const_mul _).congr (Filter.Eventually.of_forall fun p => by
        simp only; ring)), integral_const_mul, integral_const_mul, integral_normSq]
    have : ∫ p, (‖tapeF N x p.1 p.2‖ ^ 2) ^ 2 ∂torus = E := by
      rw [hEdef]; unfold energy
      congr 1; funext p; ring
    rw [this]
  have h3 := coef_combine hk (N : ℝ)
  have h4 : (E / N) * (N : ℝ) = E := by field_simp
  rw [h4] at h3
  have h5 : (N : ℝ) * (Real.log (1 + E / N) / (E / N)) =
      ((N : ℝ) ^ 2 / E) * Real.log (1 + E / N) := by
    field_simp
  linarith [h1, h3, h5]

lemma price (N : ℕ) (x : ℕ → ℤ) (C : ℝ) (hN : 1 ≤ N) (hC : 0 < C) (hM : logMass N x ≤ C) :
    (collisions N x : ℝ) ≥
      ((N : ℝ) ^ 2 / (4 * C)) * Real.log (1 + N) - (N : ℝ) ^ 2 / 2 + (N : ℝ) / 4 := by
  have hNr : (1 : ℝ) ≤ N := by exact_mod_cast hN
  have hE := energy_identity N x
  have hP : (0 : ℝ) ≤ (collisions N x : ℝ) := Nat.cast_nonneg _
  have hEge : (N : ℝ) ^ 2 ≤ energy N x := by nlinarith
  have hEpos : 0 < energy N x := by nlinarith
  have hmass := mass_lower N x hN
  have h1 : Real.log (1 + N) ≤ Real.log (1 + energy N x / N) := by
    apply Real.log_le_log (by positivity)
    have : (N : ℝ) ≤ energy N x / N := by
      rw [le_div_iff₀ (by positivity)]; nlinarith
    linarith
  have h2 : ((N : ℝ) ^ 2 / energy N x) * Real.log (1 + N) ≤ C := by
    refine le_trans ?_ (hmass.trans hM)
    exact mul_le_mul_of_nonneg_left h1 (by positivity)
  have h3 : (N : ℝ) ^ 2 * Real.log (1 + N) ≤ C * energy N x := by
    rw [div_mul_eq_mul_div, div_le_iff₀ hEpos] at h2
    exact h2
  have h4 : (N : ℝ) ^ 2 / (4 * C) * Real.log (1 + N) ≤ energy N x / 4 := by
    rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    nlinarith
  linarith

/-! ### Finite parity lifts -/

lemma shortcutTape_succ (a c n : ℤ) (t : ℕ) :
    shortcutTape a c n (t + 1) = shortcut a c (shortcutTape a c n t) := by
  unfold shortcutTape
  rw [Function.iterate_succ_apply']

lemma shortcut_add (a c y k : ℤ) :
    shortcut a c (y + 2 * k) = shortcut a c y + (if y % 2 = 0 then k else a * k) := by
  unfold shortcut
  have hp : (y + 2 * k) % 2 = y % 2 := by omega
  rw [hp]
  split_ifs with h
  · omega
  · have : a * (y + 2 * k) + c = (a * y + c) + (a * k) * 2 := by ring
    rw [this, Int.add_mul_ediv_right _ _ (by norm_num)]

/-- The odd multiplier `a ^ (#odd steps before t)` of the lifts of `r`. -/
def wt (a c r : ℤ) : ℕ → ℤ
  | 0 => 1
  | t + 1 => if shortcutTape a c r t % 2 = 0 then wt a c r t else a * wt a c r t

lemma wt_succ (a c r : ℤ) (t : ℕ) : wt a c r (t + 1) =
    if shortcutTape a c r t % 2 = 0 then wt a c r t else a * wt a c r t := rfl

lemma wt_odd {a : ℤ} (ha : Odd a) (c r : ℤ) (t : ℕ) : Odd (wt a c r t) := by
  induction t with
  | zero => simp [wt]
  | succ t ih =>
    rw [wt_succ]
    split_ifs
    · exact ih
    · exact ha.mul ih

lemma lift_formula (a c r : ℤ) (M : ℕ) :
    ∀ t ≤ M, ∀ m : ℤ, shortcutTape a c (r + 2 ^ M * m) t =
      shortcutTape a c r t + wt a c r t * 2 ^ (M - t) * m := by
  intro t
  induction t with
  | zero => intro _ m; simp [shortcutTape, wt]
  | succ t ih =>
    intro ht m
    have h1 := ih (by omega) m
    have h2 : (2 : ℤ) ^ (M - t) = 2 * 2 ^ (M - (t + 1)) := by
      rw [← pow_succ']; congr 1; omega
    rw [shortcutTape_succ, shortcutTape_succ, h1]
    have h3 : shortcutTape a c r t + wt a c r t * 2 ^ (M - t) * m =
        shortcutTape a c r t + 2 * (wt a c r t * 2 ^ (M - (t + 1)) * m) := by
      rw [h2]; ring
    rw [h3, shortcut_add, wt_succ]
    split_ifs <;> ring

lemma lift_parity (a c r : ℤ) (M : ℕ) (m : ℤ) (t : ℕ) (ht : t < M) :
    shortcutTape a c (r + 2 ^ M * m) t % 2 = shortcutTape a c r t % 2 := by
  rw [lift_formula a c r M t ht.le m]
  have h2 : (2 : ℤ) ^ (M - t) = 2 * 2 ^ (M - t - 1) := by
    rw [← pow_succ']; congr 1; omega
  have h3 : wt a c r t * 2 ^ (M - t) * m = 2 * (wt a c r t * 2 ^ (M - t - 1) * m) := by
    rw [h2]; ring
  rw [h3]
  omega

/-- The coefficient of `m` in the lag-`h` displacement at time `t` of the lift. -/
def lagCoef (a c r : ℤ) (M t h : ℕ) : ℤ :=
  wt a c r (t + h) * 2 ^ (M - (t + h)) - wt a c r t * 2 ^ (M - t)

lemma lag_formula (a c r : ℤ) (M t h : ℕ) (hth : t + h ≤ M) (m : ℤ) :
    shortcutTape a c (r + 2 ^ M * m) (t + h) - shortcutTape a c (r + 2 ^ M * m) t =
      (shortcutTape a c r (t + h) - shortcutTape a c r t) + lagCoef a c r M t h * m := by
  rw [lift_formula a c r M (t + h) hth m, lift_formula a c r M t (by omega) m]
  unfold lagCoef
  ring

lemma odd_bracket (A B C D : ℤ) (hC : Odd C) (s h : ℕ) :
    A * 2 ^ (s + 1) - B * 2 ^ (s + 1 + (h + 1)) - C + D * 2 ^ (h + 1) ≠ 0 := by
  obtain ⟨g, rfl⟩ := hC
  have : A * 2 ^ (s + 1) - B * 2 ^ (s + 1 + (h + 1)) - (2 * g + 1) + D * 2 ^ (h + 1) =
      2 * (A * 2 ^ s - B * 2 ^ (s + 1 + h) + D * 2 ^ h - g) - 1 := by ring
  rw [this]
  generalize A * 2 ^ s - B * 2 ^ (s + 1 + h) + D * 2 ^ h - g = Z
  omega

lemma lagCoef_ne {a : ℤ} (ha : Odd a) (c r : ℤ) (M t u h : ℕ) (htu : t < u) (hh : 1 ≤ h)
    (huh : u + h ≤ M) : lagCoef a c r M t h ≠ lagCoef a c r M u h := by
  obtain ⟨s, hs⟩ : ∃ s, u - t = s + 1 := ⟨u - t - 1, by omega⟩
  obtain ⟨h', hh'⟩ : ∃ h', h = h' + 1 := ⟨h - 1, by omega⟩
  have e1 : M - (t + h) = (M - (u + h)) + (s + 1) := by omega
  have e2 : M - t = (M - (u + h)) + (s + 1 + (h' + 1)) := by omega
  have e3 : M - (u + h) = M - (u + h) := rfl
  have e4 : M - u = (M - (u + h)) + (h' + 1) := by omega
  unfold lagCoef
  rw [e1, e2, e4]
  intro heq
  have h1 : 2 ^ (M - (u + h)) * (wt a c r (t + h) * 2 ^ (s + 1) - wt a c r t * 2 ^ (s + 1 + (h' + 1)) -
      wt a c r (u + h) + wt a c r u * 2 ^ (h' + 1)) = 0 := by
    have : (2 : ℤ) ^ (M - (u + h)) * 2 ^ (h' + 1) = 2 ^ ((M - (u + h)) + (h' + 1)) := (pow_add _ _ _).symm
    have h3 : (2 : ℤ) ^ ((M - (u + h)) + (s + 1)) = 2 ^ (M - (u + h)) * 2 ^ (s + 1) := pow_add _ _ _
    have h4 : (2 : ℤ) ^ ((M - (u + h)) + (s + 1 + (h' + 1))) =
        2 ^ (M - (u + h)) * 2 ^ (s + 1 + (h' + 1)) := pow_add _ _ _
    have h5 : (2 : ℤ) ^ ((M - (u + h)) + (h' + 1)) = 2 ^ (M - (u + h)) * 2 ^ (h' + 1) := pow_add _ _ _
    rw [h3, h4, h5] at heq
    linarith
  rcases mul_eq_zero.1 h1 with hz | hz
  · exact pow_ne_zero _ (by norm_num) hz
  · exact odd_bracket _ _ _ _ (wt_odd ha c r (u + h)) s h' hz

/-- The unique lift parameter at which two lag displacements could coincide. -/
def badM (a c r : ℤ) (M h t u : ℕ) : ℕ :=
  (((shortcutTape a c r (u + h) - shortcutTape a c r u) -
      (shortcutTape a c r (t + h) - shortcutTape a c r t)) /
    (lagCoef a c r M t h - lagCoef a c r M u h)).toNat

lemma badM_spec {a : ℤ} (ha : Odd a) (c r : ℤ) (M h t u : ℕ) (htu : t < u) (hh : 1 ≤ h)
    (huh : u + h ≤ M) (m : ℕ)
    (heq : shortcutTape a c (r + 2 ^ M * (m : ℤ)) (t + h) - shortcutTape a c (r + 2 ^ M * (m : ℤ)) t =
      shortcutTape a c (r + 2 ^ M * (m : ℤ)) (u + h) - shortcutTape a c (r + 2 ^ M * (m : ℤ)) u) :
    m = badM a c r M h t u := by
  rw [lag_formula a c r M t h (by omega), lag_formula a c r M u h huh] at heq
  have hne := sub_ne_zero.2 (lagCoef_ne ha c r M t u h htu hh huh)
  have h1 : (shortcutTape a c r (u + h) - shortcutTape a c r u) -
      (shortcutTape a c r (t + h) - shortcutTape a c r t) =
      (m : ℤ) * (lagCoef a c r M t h - lagCoef a c r M u h) := by
    linarith
  unfold badM
  rw [h1, Int.mul_ediv_cancel _ hne]
  simp

/-- The finite set of lift parameters at which some lag collision can occur. -/
def badSet (a c r : ℤ) (M N : ℕ) : Finset ℕ :=
  (Finset.Ico 1 N).biUnion fun h =>
    (range (N - h)).biUnion fun u => (range u).image fun t => badM a c r M h t u

lemma sum_range_choose_two (n : ℕ) : ∑ j ∈ range n, j.choose 2 = n.choose 3 := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih, Nat.choose_succ_succ' n 2, add_comm]

lemma sum_Ico_choose_two (N : ℕ) : ∑ h ∈ Finset.Ico 1 N, (N - h).choose 2 = N.choose 3 := by
  rw [← sum_range_choose_two]
  rcases Nat.eq_zero_or_pos N with rfl | hN
  · simp
  · rw [Finset.range_eq_Ico, Finset.sum_eq_sum_Ico_succ_bot hN]
    simp only [Nat.choose_eq_zero_of_lt (by norm_num : 0 < 2), zero_add]
    refine Finset.sum_nbij' (fun h => N - h) (fun h => N - h) ?_ ?_ ?_ ?_ ?_
    · intro h hh; simp only [Finset.mem_Ico, Finset.mem_coe] at hh ⊢; omega
    · intro h hh; simp only [Finset.mem_Ico, Finset.mem_coe] at hh ⊢; omega
    · intro h hh; simp only [Finset.mem_Ico, Finset.mem_coe] at hh; omega
    · intro h hh; simp only [Finset.mem_Ico, Finset.mem_coe] at hh; omega
    · intro h _; rfl

lemma card_badSet_le (a c r : ℤ) (M N : ℕ) : (badSet a c r M N).card ≤ N.choose 3 := by
  unfold badSet
  refine (Finset.card_biUnion_le).trans ?_
  rw [← sum_Ico_choose_two N]
  refine Finset.sum_le_sum (fun h _ => ?_)
  refine (Finset.card_biUnion_le).trans ?_
  calc ∑ u ∈ range (N - h), ((range u).image fun t => badM a c r M h t u).card
      ≤ ∑ u ∈ range (N - h), u := Finset.sum_le_sum (fun u _ =>
        (Finset.card_image_le).trans (by simp))
    _ = (N - h).choose 2 := by
      rw [Finset.sum_range_id, Nat.choose_two_right]

lemma lagCount_le_one {a : ℤ} (ha : Odd a) (c r : ℤ) (M N : ℕ) (hNM : N ≤ M) (m : ℕ)
    (hm : 0 < m) (hmS : m ∉ badSet a c r M N) (h : ℕ) (hh : h ∈ Finset.Ico 1 N) (δ : ℤ) :
    lagCount N (shortcutTape a c (r + 2 ^ M * (m : ℤ))) h δ ≤ 1 := by
  rw [Finset.mem_Ico] at hh
  have key : ∀ t u : ℕ, t < u → u + h < N →
      shortcutTape a c (r + 2 ^ M * (m : ℤ)) (t + h) - shortcutTape a c (r + 2 ^ M * (m : ℤ)) t =
        shortcutTape a c (r + 2 ^ M * (m : ℤ)) (u + h) - shortcutTape a c (r + 2 ^ M * (m : ℤ)) u →
      False := by
    intro t u htu huN heq
    apply hmS
    have := badM_spec ha c r M h t u htu hh.1 (by omega) m heq
    rw [this]
    unfold badSet
    simp only [Finset.mem_biUnion, Finset.mem_Ico, Finset.mem_range, Finset.mem_image]
    exact ⟨h, hh, u, by omega, t, htu, rfl⟩
  unfold lagCount
  refine Finset.card_le_one.2 (fun t1 ht1 t2 ht2 => ?_)
  simp only [Finset.mem_filter, Finset.mem_range] at ht1 ht2
  rcases lt_trichotomy t1 t2 with hlt | heq | hgt
  · exact (key t1 t2 hlt ht2.2.1 (by rw [ht1.2.2, ht2.2.2])).elim
  · exact heq
  · exact (key t2 t1 hgt ht1.2.1 (by rw [ht1.2.2, ht2.2.2])).elim

lemma collisions_zero {a : ℤ} (ha : Odd a) (c r : ℤ) (M N : ℕ) (hNM : N ≤ M) (m : ℕ)
    (hm : 0 < m) (hmS : m ∉ badSet a c r M N) :
    collisions N (shortcutTape a c (r + 2 ^ M * (m : ℤ))) = 0 := by
  unfold collisions
  refine Finset.sum_eq_zero (fun h hh => ?_)
  have : ∀ δ : ℤ, (lagCount N (shortcutTape a c (r + 2 ^ M * (m : ℤ))) h δ).choose 2 = 0 :=
    fun δ => Nat.choose_eq_zero_of_lt
      (by have := lagCount_le_one ha c r M N hNM m hm hmS h hh δ; omega)
  simp [this]

lemma mass_zero_collisions (N : ℕ) (x : ℕ → ℤ) (hN : 1 ≤ N) (hP : collisions N x = 0) :
    logMass N x ≥ ((N : ℝ) / (2 * N - 1)) * Real.log (2 * N) := by
  have hNr : (1 : ℝ) ≤ N := by exact_mod_cast hN
  have h1 := mass_lower N x hN
  have hE := energy_identity N x
  rw [hP] at hE
  have hE' : energy N x = (N : ℝ) * (2 * N - 1) := by
    rw [hE]; push_cast; ring
  have h2 : (N : ℝ) ^ 2 / energy N x = (N : ℝ) / (2 * N - 1) := by
    rw [hE']
    have : (2 * (N : ℝ) - 1) ≠ 0 := by linarith
    field_simp
  have h3 : 1 + energy N x / N = 2 * N := by
    rw [hE']
    field_simp
    ring
  rw [h2, h3] at h1
  exact h1

theorem claim : statement := by
  refine ⟨fun N x hN => ⟨energy_identity N x, mass_lower N x hN⟩,
    fun N x C hN hC hM => price N x C hN hC hM, ?_⟩
  intro a c ha _ _ N M r hN hNM _
  refine ⟨fun m _ t ht => lift_parity a c r M m t ht, badSet a c r M N, card_badSet_le a c r M N,
    fun m hm hmS => ?_⟩
  have h0 := collisions_zero ha c r M N hNM m hm hmS
  exact ⟨h0, mass_zero_collisions N _ hN h0⟩

end Collatz.L4823
