/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Occupancy.lean --
claim L607, N18 and N21: drift as non-summable class occupancy, and the
critically slow drift arm.

N18: the drift term `d_i` vanishes exactly on empty odd runs and is
comparable to `1/y_i` otherwise; on a divergent orbit the halves `y_i`
are distinct, `W_k ≤ s_k`, and grouping the reciprocal series by length
class (in `ℝ≥0∞`, `ENNReal.tsum_fiberwise`) turns it into
`sum W_k / s_k`; N16's window then splits the two regimes. N21:
non-summable occupancy beats every summable profile infinitely often,
`W_k ≤ V_k`, and the last visit to a heavily occupied class bounds the
orbit value there by `C (t + 1) (log (t + 2))^2`.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Phase
import Mathlib.Analysis.PSeries

namespace Collatz.L607

open Filter

/-! ### The drift term (N18.1) -/

/-- N18.5: for `0 ≤ u ≤ 1`, `u ≤ log_r(1 + u)`, and `log_r(1 + u) < 3u` once `u > 0`. -/
theorem logb_one_add_bounds {u : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) :
    u ≤ Real.logb (3 / 2) (1 + u) ∧ (0 < u → Real.logb (3 / 2) (1 + u) < 3 * u) := by
  have hr : 0 < Real.log (3 / 2) := Real.log_pos (by norm_num)
  -- `1/3 ≤ ln r ≤ 1/2`
  have hr1 : Real.log (3 / 2) ≤ 1 / 2 := by
    have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 3 / 2 by norm_num)
    linarith
  have hr2 : 1 / 3 ≤ Real.log (3 / 2) := by
    have := Real.one_sub_inv_le_log_of_pos (show (0 : ℝ) < 3 / 2 by norm_num)
    norm_num at this
    linarith
  have hlog : u / (1 + u) ≤ Real.log (1 + u) := by
    have := Real.one_sub_inv_le_log_of_pos (show (0 : ℝ) < 1 + u by linarith)
    have he : 1 - (1 + u)⁻¹ = u / (1 + u) := by field_simp; ring
    linarith
  rw [← Real.log_div_log]
  refine ⟨?_, fun hu => ?_⟩
  · rw [le_div_iff₀ hr]
    have : u / 2 ≤ u / (1 + u) := div_le_div_of_nonneg_left hu0 (by linarith) (by linarith)
    nlinarith
  · rw [div_lt_iff₀ hr]
    have := Real.log_lt_sub_one_of_pos (show (0 : ℝ) < 1 + u by linarith) (by linarith)
    nlinarith

/-- N18.1: the drift vanishes on an empty odd run, and otherwise
`1/(3 y_i) ≤ d_i < 3/y_i`. -/
theorem afsDrift_bounds {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    (afsPassRun n i = 0 → afsDrift n i = 0) ∧
      (1 ≤ afsPassRun n i →
        1 / (3 * (afsPassHalf n i : ℝ)) ≤ afsDrift n i ∧
          afsDrift n i < 3 / (afsPassHalf n i : ℝ)) := by
  refine ⟨fun h => by simp [afsDrift, h], fun h => ?_⟩
  have hy : (1 : ℝ) ≤ afsPassHalf n i := by exact_mod_cast one_le_afsPassHalf hn i
  set y : ℝ := (afsPassHalf n i : ℝ)
  set q : ℝ := ((3 : ℝ) / 2) ^ (-(afsPassRun n i : ℤ))
  -- `0 < q ≤ 2/3`
  have hq0 : 0 < q := zpow_pos (by norm_num) _
  have hqp : q * ((3 : ℝ) / 2) ^ afsPassRun n i = 1 := by
    simp only [q, zpow_neg, zpow_natCast]
    exact inv_mul_cancel₀ (pow_pos (by norm_num) _).ne'
  have hp : (3 : ℝ) / 2 ≤ ((3 : ℝ) / 2) ^ afsPassRun n i := le_self_pow₀ (by norm_num) (by omega)
  have hq1 : q ≤ 2 / 3 := by nlinarith
  have hu1 : 1 / (3 * y) ≤ (1 - q) / y := by
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  have hu2 : (1 - q) / y < 1 / y := div_lt_div_of_pos_right (by linarith) (by positivity)
  have hy1 : 1 / y ≤ 1 := by rw [div_le_one (by positivity)]; exact hy
  have hb := logb_one_add_bounds (u := (1 - q) / y) (div_nonneg (by linarith) (by linarith))
    (by linarith)
  refine ⟨le_trans hu1 hb.1, ?_⟩
  calc afsDrift n i < 3 * ((1 - q) / y) := hb.2 (div_pos (by linarith) (by linarith))
    _ ≤ 3 / y := by
      have := mul_le_mul_of_nonneg_left hu2.le (show (0 : ℝ) ≤ 3 by norm_num)
      rwa [mul_one_div] at this

/-- The drift term is nonnegative. -/
theorem afsDrift_nonneg {n : ℕ} (hn : 1 ≤ n) (i : ℕ) : 0 ≤ afsDrift n i := by
  rcases Nat.eq_zero_or_pos (afsPassRun n i) with h | h
  · exact ((afsDrift_bounds hn i).1 h).ge
  · have hy : (0 : ℝ) < afsPassHalf n i := by exact_mod_cast one_le_afsPassHalf hn i
    exact le_trans (by positivity) ((afsDrift_bounds hn i).2 h).1

/-- The drift term vanishes exactly on empty odd runs. -/
theorem afsDrift_eq_zero_iff {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    afsDrift n i = 0 ↔ afsPassRun n i = 0 := by
  refine ⟨fun h => ?_, (afsDrift_bounds hn i).1⟩
  by_contra h'
  have hy : (0 : ℝ) < afsPassHalf n i := by exact_mod_cast one_le_afsPassHalf hn i
  have := ((afsDrift_bounds hn i).2 (by omega)).1
  rw [h] at this
  exact absurd this (not_le.mpr (by positivity))

/-- The reciprocal series term is nonnegative. -/
theorem driftReciprocal_nonneg (n i : ℕ) : 0 ≤ driftReciprocal n i := by
  unfold driftReciprocal
  split_ifs <;> positivity

/-- N18.2: the drift is summable iff the drift-carrying reciprocals are. -/
theorem summable_afsDrift_iff {n : ℕ} (hn : 1 ≤ n) :
    Summable (afsDrift n) ↔ Summable (driftReciprocal n) := by
  have hy : ∀ i, (0 : ℝ) < afsPassHalf n i := fun i => by
    exact_mod_cast one_le_afsPassHalf hn i
  constructor
  · intro hs
    refine (hs.mul_left 3).of_nonneg_of_le (driftReciprocal_nonneg n) fun i => ?_
    unfold driftReciprocal
    split_ifs with h
    · have := ((afsDrift_bounds hn i).2 h).1
      have h3 : 1 / (afsPassHalf n i : ℝ) = 3 * (1 / (3 * afsPassHalf n i)) := by
        field_simp
      linarith
    · exact mul_nonneg (by norm_num) (afsDrift_nonneg hn i)
  · intro hs
    refine (hs.mul_left 3).of_nonneg_of_le (afsDrift_nonneg hn) fun i => ?_
    unfold driftReciprocal
    split_ifs with h
    · have := ((afsDrift_bounds hn i).2 h).2
      rw [mul_one_div]
      exact this.le
    · rw [(afsDrift_bounds hn i).1 (by omega)]
      simp

/-! ### Distinct halves and class occupancy (N18.3) -/

/-- A divergent orbit's pass halves `y_i` are distinct. -/
theorem afsPassHalf_injective_of_divergent {n : ℕ} (hn : 1 ≤ n) (h : L529.DivergentOrbit n) :
    Function.Injective (afsPassHalf n) := by
  intro i j hij
  rw [afsPassHalf_eq hn, afsPassHalf_eq hn] at hij
  have := iterate_injective_of_divergent h hij
  exact (afsPassTime_strictMono hn).injective (by simpa using this)

/-- The length class `C_k` is the interval `[n_k, n_{k+1})`. -/
theorem setOf_afsLen_eq (k : ℕ) :
    {y : ℕ | afsLen y = k} = Set.Ico (afsClassStart k) (afsClassStart (k + 1)) := by
  ext y
  simp [afsLen_eq_iff]

/-- Class `k` holds `s_k` values. -/
theorem encard_setOf_afsLen_eq (k : ℕ) :
    {y : ℕ | afsLen y = k}.encard = afsClassSize k := by
  rw [setOf_afsLen_eq, ← Finset.coe_Ico, Set.encard_coe_eq_coe_finsetCard, Nat.card_Ico]
  rfl

/-- Every class is nonempty. -/
theorem afsClassSize_pos (k : ℕ) : 0 < afsClassSize k := by
  have := afsClassStart_strictMono (Nat.lt_add_one k)
  unfold afsClassSize
  omega

/-- `W_k ≤ s_k` on a divergent orbit. -/
theorem afsPassOccupancy_le_afsClassSize {n : ℕ} (hn : 1 ≤ n) (h : L529.DivergentOrbit n)
    (k : ℕ) : afsPassOccupancy n k ≤ afsClassSize k := by
  rw [← encard_setOf_afsLen_eq]
  exact Set.encard_le_encard_of_injOn (fun i hi => hi.2)
    (afsPassHalf_injective_of_divergent hn h).injOn

/-- `W_k ≤ V_k`: each counted pass puts a distinct time in class `k`. -/
theorem afsPassOccupancy_le_afsClassVisits {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    afsPassOccupancy n k ≤ afsClassVisits n k := by
  refine Set.encard_le_encard_of_injOn (f := fun i => afsPassTime n i + 1) (fun i hi => ?_)
    (fun i _ j _ hij => (afsPassTime_strictMono hn).injective (by simpa using hij))
  have := hi.2
  rw [afsPassHalf_eq hn] at this
  exact this

/-- On a divergent orbit every class occupancy `W_k` is finite. -/
theorem afsPassOccupancy_ne_top {n : ℕ} (hn : 1 ≤ n) (h : L529.DivergentOrbit n) (k : ℕ) :
    afsPassOccupancy n k ≠ ⊤ :=
  ne_top_of_le_ne_top (ENat.natCast_ne_top _) (afsPassOccupancy_le_afsClassSize hn h k)

/-- A nonnegative real series is summable iff its `ℝ≥0∞` sum is finite. -/
private theorem summable_iff_tsum_ofReal_ne_top {f : ℕ → ℝ} (hf : ∀ i, 0 ≤ f i) :
    Summable f ↔ ∑' i, ENNReal.ofReal (f i) ≠ ⊤ := by
  have hf' : f = fun i => ((f i).toNNReal : ℝ) := funext fun i => (Real.coe_toNNReal _ (hf i)).symm
  conv_lhs => rw [hf']
  rw [NNReal.summable_coe, ← ENNReal.tsum_coe_ne_top_iff_summable]
  rfl

/-- N18.3: on a divergent orbit the drift-carrying reciprocal series is summable iff the
occupancy fractions `W_k / s_k` are (group the series by the class of `y_i`). -/
theorem summable_driftReciprocal_iff {n : ℕ} (hn : 1 ≤ n) (h : L529.DivergentOrbit n) :
    Summable (driftReciprocal n) ↔ Summable (occupancyFraction n) := by
  rw [summable_iff_tsum_ofReal_ne_top (driftReciprocal_nonneg n),
    summable_iff_tsum_ofReal_ne_top (fun k => by unfold occupancyFraction; positivity)]
  -- the class-constant comparison series: `1/s_k` on each drift-carrying pass with `y_i ∈ C_k`
  let G : ℕ → ENNReal := fun i => ENNReal.ofReal
    (if 1 ≤ afsPassRun n i then 1 / (afsClassSize (afsLen (afsPassHalf n i)) : ℝ) else 0)
  have hG : ∀ i, ENNReal.ofReal (driftReciprocal n i) ≤ G i ∧
      G i ≤ 3 * ENNReal.ofReal (driftReciprocal n i) := by
    intro i
    simp only [G, driftReciprocal]
    split_ifs with hi
    · -- `s_k ≤ y ≤ 3 s_k` for `y ∈ C_k`
      have hy := one_le_afsPassHalf hn i
      have hk := one_le_afsLen hy
      have h1 := afsClassStart_afsLen_le (afsPassHalf n i)
      have h2 := lt_afsClassStart_afsLen_succ (afsPassHalf n i)
      have h3 := afsClassSize_eq hk
      have h4 : afsClassSize (afsLen (afsPassHalf n i)) =
          afsClassStart (afsLen (afsPassHalf n i) + 1) - afsClassStart (afsLen (afsPassHalf n i)) :=
        rfl
      have h5 := one_le_afsClassStart hk
      have hs : (afsClassSize (afsLen (afsPassHalf n i)) : ℝ) ≤ afsPassHalf n i := by
        exact_mod_cast (show afsClassSize (afsLen (afsPassHalf n i)) ≤ afsPassHalf n i by omega)
      have hs3 : (afsPassHalf n i : ℝ) ≤ 3 * afsClassSize (afsLen (afsPassHalf n i)) := by
        exact_mod_cast
          (show afsPassHalf n i ≤ 3 * afsClassSize (afsLen (afsPassHalf n i)) by omega)
      have hs0 : (0 : ℝ) < afsClassSize (afsLen (afsPassHalf n i)) := by
        exact_mod_cast afsClassSize_pos _
      have hy0 : (0 : ℝ) < afsPassHalf n i := by exact_mod_cast hy
      refine ⟨ENNReal.ofReal_le_ofReal (one_div_le_one_div_of_le hs0 hs), ?_⟩
      rw [← ENNReal.ofReal_ofNat 3, ← ENNReal.ofReal_mul (by norm_num)]
      refine ENNReal.ofReal_le_ofReal ?_
      rw [mul_one_div, div_le_div_iff₀ hs0 hy0]
      linarith
    · simp
  -- grouping `G` by class gives `W_k / s_k`
  have hsum : ∑' i, G i = ∑' k, ENNReal.ofReal (occupancyFraction n k) := by
    rw [← ENNReal.tsum_fiberwise G (fun i => afsLen (afsPassHalf n i))]
    refine tsum_congr fun k => ?_
    rw [tsum_subtype]
    have hind : ∀ b, ((fun i => afsLen (afsPassHalf n i)) ⁻¹' {k}).indicator G b =
        {i | 1 ≤ afsPassRun n i ∧ afsLen (afsPassHalf n i) = k}.indicator
          (fun _ => ENNReal.ofReal (1 / (afsClassSize k : ℝ))) b := by
      intro b
      by_cases hb : afsLen (afsPassHalf n b) = k
      · by_cases hr : 1 ≤ afsPassRun n b
        · simp [Set.indicator, hb, hr, G]
        · simp [Set.indicator, hb, hr, G]
      · simp [Set.indicator, hb, G]
    rw [tsum_congr hind, ← tsum_subtype, ENNReal.tsum_set_const]
    change ((afsPassOccupancy n k : ℕ∞) : ENNReal) * _ = _
    obtain ⟨m, hm⟩ := ENat.ne_top_iff_exists.mp (afsPassOccupancy_ne_top hn h k)
    rw [occupancyFraction, ← hm, ENat.toNat_natCast, ENat.toENNReal_coe,
      div_eq_mul_one_div (m : ℝ),
      ENNReal.ofReal_mul (Nat.cast_nonneg _), ENNReal.ofReal_natCast]
  constructor
  · intro hne
    rw [← hsum]
    refine ne_top_of_le_ne_top (ENNReal.mul_ne_top (a := 3) (by norm_num) hne) ?_
    rw [← ENNReal.tsum_mul_left]
    exact ENNReal.tsum_le_tsum fun i => (hG i).2
  · intro hne
    rw [← hsum] at hne
    exact ne_top_of_le_ne_top hne (ENNReal.tsum_le_tsum fun i => (hG i).1)

/-! ### The two regimes (N18.4) -/

/-- The drift partial sums are bounded iff the drift is summable. -/
theorem bddAbove_afsDriftSum_iff {n : ℕ} (hn : 1 ≤ n) :
    BddAbove (Set.range (afsDriftSum n)) ↔ Summable (afsDrift n) := by
  constructor
  · rintro ⟨B, hB⟩
    exact summable_of_sum_range_le (afsDrift_nonneg hn) fun N => hB ⟨N, rfl⟩
  · intro hs
    refine ⟨∑' i, afsDrift n i, ?_⟩
    rintro _ ⟨N, rfl⟩
    exact hs.sum_le_tsum _ fun i _ => afsDrift_nonneg hn i

/-- Infinite drift drives the discrepancy to `-∞` (N16's window). -/
theorem tendsto_afsDiscrepancy_atBot {n : ℕ} (hn : 1 ≤ n) (hs : ¬ Summable (afsDrift n)) :
    Tendsto (afsDiscrepancy n) atTop atBot := by
  have hmono : Monotone (afsDriftSum n) := monotone_nat_of_le_succ fun N => by
    unfold afsDriftSum
    rw [Finset.sum_range_succ]
    linarith [afsDrift_nonneg hn N]
  have hunb : ¬ BddAbove (Set.range (afsDriftSum n)) := fun hb =>
    hs ((bddAbove_afsDriftSum_iff hn).1 hb)
  have htend : Tendsto (afsDriftSum n) atTop atTop := by
    refine tendsto_atTop_atTop_of_monotone hmono fun b => ?_
    rw [not_bddAbove_iff] at hunb
    obtain ⟨_, ⟨N, rfl⟩, hN⟩ := hunb b
    exact ⟨N, hN.le⟩
  rw [tendsto_atBot]
  intro b
  filter_upwards [tendsto_atTop.1 htend
    (1 + Real.logb (3 / 2) (1 + 1 / (afsPassSource n 0 : ℝ)) - b)] with N hN
  have := ((conservation_holds.1 n hn).2.1 N).2
  linarith

/-- **N18 (drift is non-summable class occupancy).** -/
theorem driftOccupancy_holds : driftOccupancy := by
  refine ⟨fun k hk => ?_, fun n hn => ⟨fun i => ⟨afsDrift_eq_zero_iff hn i,
    (afsDrift_bounds hn i).2⟩, summable_afsDrift_iff hn, fun h => ?_⟩⟩
  · have h1 := afsClassSize_eq hk
    have h2 := one_le_afsClassStart hk
    exact ⟨h1, by omega, by omega⟩
  refine ⟨afsPassHalf_injective_of_divergent hn h, afsPassOccupancy_le_afsClassSize hn h,
    summable_driftReciprocal_iff hn h, ?_⟩
  have hocc : Summable (afsDrift n) ↔ Summable (occupancyFraction n) :=
    (summable_afsDrift_iff hn).trans (summable_driftReciprocal_iff hn h)
  by_cases hs : Summable (occupancyFraction n)
  · exact Or.inl ⟨⟨(conservation_holds.1 n hn).2.2.1.2 ((bddAbove_afsDriftSum_iff hn).2
      (hocc.2 hs)), hs⟩, fun h' => h'.2 hs⟩
  · exact Or.inr ⟨⟨tendsto_afsDiscrepancy_atBot hn fun h' => hs (hocc.1 h'), hs⟩,
      fun h' => hs h'.2⟩

/-! ### The critically slow drift arm (N21) -/

/-- Non-summable occupancy fractions beat every summable profile infinitely often. -/
theorem frequently_mul_afsClassSize_le {n : ℕ} {g : ℕ → ℝ} (hg : Summable g)
    (hocc : ¬ Summable (occupancyFraction n)) :
    ∃ᶠ k in atTop, g k * afsClassSize k ≤ ((afsPassOccupancy n k).toNat : ℝ) := by
  by_contra hf
  rw [not_frequently] at hf
  refine hocc (Summable.of_norm_bounded_eventually hg ?_)
  rw [Nat.cofinite_eq_atTop]
  filter_upwards [hf] with k hk
  have hs : (0 : ℝ) < afsClassSize k := by exact_mod_cast afsClassSize_pos k
  rw [Real.norm_of_nonneg (by unfold occupancyFraction; positivity), occupancyFraction,
    div_le_iff₀ hs]
  exact (not_le.mp hk).le

/-- `r^k ≤ 3 s_k` for `k ≥ 1`. -/
theorem pow_le_three_mul_afsClassSize {k : ℕ} (hk : 1 ≤ k) :
    ((3 : ℝ) / 2) ^ k ≤ 3 * afsClassSize k := by
  have h1 := (afsClassStart_bounds hk).1
  have h2 : afsClassStart k ≤ 2 * afsClassSize k := by have := afsClassSize_eq hk; omega
  have h3 : ((3 : ℝ) / 2) ^ k = ((3 : ℝ) / 2) ^ (k - 1) * (3 / 2) := by
    rw [← pow_succ]
    congr 1
    omega
  have h4 : (afsClassStart k : ℝ) ≤ 2 * afsClassSize k := by exact_mod_cast h2
  rw [h3]
  linarith

/-- On a divergent orbit a visited class has a last visit time `T`, with `V_k ≤ T + 1` and
`x_T < n_{k+1}`. -/
theorem exists_last_afsClassVisit {n : ℕ} (h : L529.DivergentOrbit n) {k : ℕ}
    (hne : afsClassVisits n k ≠ 0) :
    ∃ T : ℕ, afsClassVisits n k ≤ (T + 1 : ℕ) ∧ collatzT^[T] n < afsClassStart (k + 1) := by
  obtain ⟨t₁, ht₁⟩ := eventually_atTop.1 (tendsto_atTop.1 h (afsClassStart (k + 1)))
  have hsub : {t : ℕ | afsLen (collatzT^[t] n) = k} ⊆ Set.Iio t₁ := by
    intro t ht
    by_contra ht'
    have := ((afsLen_eq_iff _ _).1 ht).2
    have := ht₁ t (not_lt.mp ht')
    omega
  have hfin := (Set.finite_Iio t₁).subset hsub
  have hnon : hfin.toFinset.Nonempty := by
    rw [Set.Finite.toFinset_nonempty]
    exact Set.encard_ne_zero.mp hne
  refine ⟨hfin.toFinset.max' hnon, ?_, ?_⟩
  · refine (Set.encard_le_encard fun t ht => ?_).trans_eq
      ((Set.encard_coe_eq_coe_finsetCard (Finset.range (hfin.toFinset.max' hnon + 1))).trans
        (by rw [Finset.card_range]))
    have := hfin.toFinset.le_max' t (hfin.mem_toFinset.2 ht)
    simp only [Finset.coe_range, Set.mem_Iio]
    omega
  · have := hfin.mem_toFinset.1 (hfin.toFinset.max'_mem hnon)
    exact ((afsLen_eq_iff _ _).1 this).2

/-- N21's time bound at one heavily occupied class: some time `T ≥ k/8` has
`x_T ≤ C (T + 1) (log (T + 2))^2` with `C = 6 / (ln (9/8))^2`. -/
theorem exists_time_bound_of_occupancy {n : ℕ} (hn : 1 ≤ n) (h : L529.DivergentOrbit n)
    {k : ℕ} (hk : 1 ≤ k)
    (hW : (afsClassSize k : ℝ) / (k : ℝ) ^ 2 ≤ ((afsPassOccupancy n k).toNat : ℝ))
    (hpoly : 3 * (k : ℝ) ^ 2 ≤ (4 / 3) ^ k) :
    ∃ T : ℕ, (k : ℝ) / 8 ≤ T ∧
      (collatzT^[T] n : ℝ) ≤
        6 / Real.log (9 / 8) ^ 2 * ((T : ℝ) + 1) * Real.log ((T : ℝ) + 2) ^ 2 := by
  have hk0 : (0 : ℝ) < k := by exact_mod_cast hk
  have hk2 : (0 : ℝ) < (k : ℝ) ^ 2 := by positivity
  have hs0 : (0 : ℝ) < afsClassSize k := by exact_mod_cast afsClassSize_pos k
  -- the class is visited
  have hWne : afsPassOccupancy n k ≠ 0 := by
    intro h0
    rw [h0, ENat.toNat_zero, Nat.cast_zero] at hW
    exact absurd hW (not_le.mpr (by positivity))
  have hVne : afsClassVisits n k ≠ 0 := fun h0 =>
    hWne (le_antisymm ((afsPassOccupancy_le_afsClassVisits hn k).trans h0.le) bot_le)
  obtain ⟨T, hV, hx⟩ := exists_last_afsClassVisit h hVne
  have hWT : (afsPassOccupancy n k).toNat ≤ T + 1 := by
    have := ENat.toNat_le_toNat ((afsPassOccupancy_le_afsClassVisits hn k).trans hV)
      (ENat.natCast_ne_top _)
    rwa [ENat.toNat_natCast] at this
  have hWT' : ((afsPassOccupancy n k).toNat : ℝ) ≤ T + 1 := by exact_mod_cast hWT
  -- `r^k ≤ 3 s_k ≤ 3 k^2 (T + 1)`
  have hsT : (afsClassSize k : ℝ) ≤ (k : ℝ) ^ 2 * (T + 1) := by
    rw [div_le_iff₀ hk2] at hW
    nlinarith [mul_le_mul_of_nonneg_right hWT' hk2.le]
  have hr := pow_le_three_mul_afsClassSize hk
  -- `x_T < n_{k+1} ≤ 2 r^k - 1`
  have hx2 : (collatzT^[T] n : ℝ) ≤ 2 * ((3 : ℝ) / 2) ^ k := by
    have h1 := (afsClassStart_bounds (Nat.le_add_left 1 k)).2
    simp only [Nat.add_sub_cancel] at h1
    have h2 : ((collatzT^[T] n + 1 : ℕ) : ℝ) ≤ afsClassStart (k + 1) := by exact_mod_cast hx
    push_cast at h2
    linarith
  -- `(9/8)^k ≤ T + 1`, so `k ≤ log (T + 2) / log (9/8)`
  have hsplit : ((3 : ℝ) / 2) ^ k = (9 / 8) ^ k * (4 / 3) ^ k := by
    rw [← mul_pow]
    norm_num
  have h98 : ((9 : ℝ) / 8) ^ k ≤ T + 1 := by
    have h1 : ((9 : ℝ) / 8) ^ k * (3 * (k : ℝ) ^ 2) ≤ (T + 1) * (3 * (k : ℝ) ^ 2) := by
      have : (0 : ℝ) ≤ (9 / 8) ^ k := by positivity
      nlinarith
    exact le_of_mul_le_mul_right h1 (by positivity)
  have hc : 0 < Real.log (9 / 8) := Real.log_pos (by norm_num)
  have hkL : (k : ℝ) ≤ Real.log ((T : ℝ) + 2) / Real.log (9 / 8) := by
    rw [le_div_iff₀ hc, ← Real.log_pow]
    exact Real.log_le_log (by positivity) (by linarith)
  have hk2L := pow_le_pow_left₀ hk0.le hkL 2
  refine ⟨T, ?_, ?_⟩
  · have := one_add_mul_le_pow (show (-2 : ℝ) ≤ 1 / 8 by norm_num) k
    norm_num at this
    linarith
  · calc (collatzT^[T] n : ℝ) ≤ 6 * (k : ℝ) ^ 2 * (T + 1) := by nlinarith
      _ ≤ 6 * (Real.log ((T : ℝ) + 2) / Real.log (9 / 8)) ^ 2 * (T + 1) := by gcongr
      _ = 6 / Real.log (9 / 8) ^ 2 * ((T : ℝ) + 1) * Real.log ((T : ℝ) + 2) ^ 2 := by ring

/-- **N21 (the drift arm forces a critically slow orbit).** -/
theorem criticalSlowness_holds : criticalSlowness := by
  refine ⟨fun k hk => ?_, fun n hn h hd => ?_⟩
  · have hk0 : (0 : ℝ) < k := by exact_mod_cast hk
    have hθ := (afsTheta_bounds hk).2
    unfold afsTheta at hθ
    have h2 : afsClassStart k ≤ 2 * afsClassSize k := by have := afsClassSize_eq hk; omega
    have h2' : (afsClassStart k : ℝ) ≤ 2 * afsClassSize k := by exact_mod_cast h2
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  have hocc : ¬ Summable (occupancyFraction n) := fun hs =>
    hd ((summable_afsDrift_iff hn).2 ((summable_driftReciprocal_iff hn h).2 hs))
  have hfreq : ∃ᶠ k in atTop,
      (afsClassSize k : ℝ) / (k : ℝ) ^ 2 ≤ ((afsPassOccupancy n k).toNat : ℝ) := by
    refine (frequently_mul_afsClassSize_le
      (Real.summable_one_div_nat_pow.mpr one_lt_two) hocc).mono fun k hk => ?_
    calc (afsClassSize k : ℝ) / (k : ℝ) ^ 2 = 1 / (k : ℝ) ^ 2 * afsClassSize k := by ring
      _ ≤ _ := hk
  -- infinitely many times with `x_t ≤ C (t + 1) (log (t + 2))^2`
  have htime : ∃ C : ℝ, 0 < C ∧ ∃ᶠ t in atTop,
      (collatzT^[t] n : ℝ) ≤ C * ((t : ℝ) + 1) * Real.log ((t : ℝ) + 2) ^ 2 := by
    have hc : 0 < Real.log (9 / 8) := Real.log_pos (by norm_num)
    refine ⟨6 / Real.log (9 / 8) ^ 2, by positivity, ?_⟩
    rw [frequently_atTop]
    intro t₀
    have hpoly : ∀ᶠ k : ℕ in atTop, 3 * (k : ℝ) ^ 2 ≤ (4 / 3) ^ k := by
      filter_upwards [(tendsto_order.1 (tendsto_pow_const_div_const_pow_of_one_lt 2
        (show (1 : ℝ) < 4 / 3 by norm_num))).2 (1 / 3) (by norm_num)] with k hk
      rw [div_lt_iff₀ (by positivity)] at hk
      linarith
    obtain ⟨k, hk, hpk, hk1⟩ :=
      (hfreq.and_eventually (hpoly.and (eventually_ge_atTop (8 * t₀ + 1)))).exists
    obtain ⟨T, hT, hx⟩ := exists_time_bound_of_occupancy hn h (by omega) hk hpk
    refine ⟨T, ?_, hx⟩
    have h1 : ((8 * t₀ + 1 : ℕ) : ℝ) ≤ k := by exact_mod_cast hk1
    push_cast at h1
    have h2 : (t₀ : ℝ) ≤ T := by linarith
    exact_mod_cast h2
  obtain ⟨C, hC, hfreqT⟩ := htime
  refine ⟨fun c _ hc => frequently_mul_afsClassSize_le hc hocc,
    hfreq.mono fun k hk => ⟨hk, afsPassOccupancy_le_afsClassVisits hn k⟩, ⟨C, hfreqT⟩,
    fun ε hε => ?_⟩
  -- `log C + 3 log (t + 2) ≤ ε t` eventually
  have hlog : ∀ᶠ t : ℕ in atTop, Real.log C + 3 * Real.log ((t : ℝ) + 2) ≤ ε * t := by
    have h1 := Real.tendsto_pow_log_div_mul_add_atTop 1 0 1 one_ne_zero
    have h2 : Tendsto (fun t : ℕ => (t : ℝ) + 2) atTop atTop :=
      tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop
    have h3 := (tendsto_order.1 (h1.comp h2)).2 (ε / 12) (by positivity)
    filter_upwards [h3, eventually_ge_atTop (⌈2 * |Real.log C| / ε⌉₊ + 2)] with t ht ht2
    simp only [Function.comp, pow_one, one_mul, add_zero] at ht
    rw [div_lt_iff₀ (by positivity)] at ht
    have hc1 : (⌈2 * |Real.log C| / ε⌉₊ : ℝ) + 2 ≤ t := by exact_mod_cast ht2
    have hc2 := Nat.le_ceil (2 * |Real.log C| / ε)
    rw [div_le_iff₀ hε] at hc2
    have hc3 : 2 * |Real.log C| ≤ ε * t := by
      have := mul_le_mul_of_nonneg_right (show (⌈2 * |Real.log C| / ε⌉₊ : ℝ) ≤ t by linarith)
        hε.le
      linarith
    have := le_abs_self (Real.log C)
    nlinarith
  refine (hfreqT.and_eventually hlog).mono fun t ⟨hx, hl⟩ => ?_
  have hxpos : (0 : ℝ) < collatzT^[t] n := by exact_mod_cast one_le_iterate hn t
  have hL0 : 0 ≤ Real.log ((t : ℝ) + 2) := Real.log_nonneg (by linarith [t.cast_nonneg (α := ℝ)])
  have hL1 : Real.log ((t : ℝ) + 2) ≤ t + 2 := by
    linarith [Real.log_le_sub_one_of_pos (show (0 : ℝ) < t + 2 by positivity)]
  have hb : (collatzT^[t] n : ℝ) ≤ C * ((t : ℝ) + 2) ^ 3 := by
    refine hx.trans ?_
    calc C * ((t : ℝ) + 1) * Real.log ((t : ℝ) + 2) ^ 2
          ≤ C * ((t : ℝ) + 2) * ((t : ℝ) + 2) ^ 2 := by
          gcongr
          linarith
      _ = C * ((t : ℝ) + 2) ^ 3 := by ring
  calc Real.log (collatzT^[t] n : ℝ) ≤ Real.log (C * ((t : ℝ) + 2) ^ 3) :=
        Real.log_le_log hxpos hb
    _ = Real.log C + 3 * Real.log ((t : ℝ) + 2) := by
        rw [Real.log_mul hC.ne' (by positivity), Real.log_pow]
        push_cast
        ring
    _ ≤ ε * t := hl

end Collatz.L607
