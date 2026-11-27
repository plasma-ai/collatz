/-
Collatz/ModelsComputation/L10429_OrderedPairEnergy/Proof.lean -- proof of
claim L10429.

Wiki claim: wiki/theory/models_computation/pair_trace/L10429_ordered_pair_energy
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Source bijection: appending `3 * 2^n` to a source adds `3^(o_n + 1)` to
  `x_n` and keeps the parities (`orbit_shift`); equal parity sets force
  `2^n` to divide the difference (`dvd_of_parities`), so the parity-set
  map is injective on `M n` and bijective onto the subsets of
  `range n` (`parity_inj`, `sum_pow_oddCount`). The bound
  `x_n < 3^(o_n + 1)` (`orbit_lt_pow`) puts every `t_n` in `(0,1)`
  (`tn_mem`), and the total mass `sum w_n = 2^n kappa^n` follows from the
  binomial sum (`sum_wt`).
* Energy identity: the cumulative function of `mu_n` is a step function
  (`cdf_atoms`), its weighted square integrates to the double sum with
  kernel `(max^{-2} - 1)/2` (`step_product`), and the algebra with
  `kappa^n mu_n(m) = w_n(m)/2^n` gives `E_n = (9/2) D_n - kappa^{2n}/2`
  (`E_eq`).
* Kernel form and diagonal bounds: `exp(-|log a - log b|) = min/max`
  turns `D_n` into the exponential-kernel sum (`D_eq`), whose diagonal
  term and the all-ones kernel give `h^2 <= D_n <= S_n^2`
  (`energy_sq_le_D`, `D_le_S_sq`).
* Dyadic bands: within a band the kernel is at least `1/2`
  (`kernel_ge`), at band distance `d >= 1` it is below `2^(1-d)`
  (`kernel_le`); the lower bound drops the cross-band terms
  (`band_lower`), the upper one applies `2ab <= a^2 + b^2` with row sums
  at most `5` (`kfun_sum_le`, `band_upper`).
* Fair reference: positive carry `theta_n(m) >= m` makes the fair
  cumulative function vanish below `t0` and stay below `3t/2` above it
  (`sigma_cdf_zero`, `sigma_cdf_le`), which integrates to the stated
  bound (`fair_integral_le`); `kappa < 1` sends it to zero
  (`kappa_lt_one`, `fairBound_tendsto`).
* Norm comparison: the Gram form of step functions is positive
  semidefinite (`integral_quad`), so Cauchy-Schwarz bounds the gap of
  the square roots by the fair reference norm (`gram_abs`,
  `abs_sqrt_integral`, `norm_comparison`, `norm_tendsto`).
-/
import Collatz.ModelsComputation.L10429_OrderedPairEnergy.Statement
import Collatz.ModelsComputation.L10427_IntegerEnergyConsumer.Proof

namespace Collatz.L10429

open Filter Topology MeasureTheory Collatz.L10427

/-! Orbit arithmetic -/

theorem orbit_succ_front (m n : ℕ) : orbit m (n + 1) = orbit (collatzT m) n :=
  Function.iterate_succ_apply _ _ _

theorem oddCount_zero (m : ℕ) : oddCount m 0 = 0 := by
  simp [oddCount]

theorem oddCount_succ_front (m n : ℕ) :
    oddCount m (n + 1) = (if m % 2 = 1 then 1 else 0) + oddCount (collatzT m) n := by
  unfold oddCount
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ']
  by_cases h : m % 2 = 1 <;> simp [orbit_succ_front, orbit_zero, add_comm, h]

theorem collatzT_shift (n m c : ℕ) :
    collatzT (m + 2 ^ (n + 1) * c) =
      collatzT m + 2 ^ n * ((if m % 2 = 1 then 3 else 1) * c) := by
  have e : m + 2 ^ (n + 1) * c = m + 2 * (2 ^ n * c) := by ring
  rw [e]
  by_cases hm : m % 2 = 1
  · have e3 : 2 ^ n * (3 * c) = 3 * (2 ^ n * c) := by ring
    simp only [hm, ite_true, e3]
    generalize 2 ^ n * c = P
    unfold collatzT
    split_ifs <;> omega
  · have e3 : 2 ^ n * (1 * c) = 2 ^ n * c := by ring
    simp only [hm, ite_false, e3]
    generalize 2 ^ n * c = P
    unfold collatzT
    split_ifs <;> omega

theorem orbit_shift (n : ℕ) : ∀ m c : ℕ,
    orbit (m + 2 ^ n * c) n = orbit m n + 3 ^ oddCount m n * c ∧
      oddCount (m + 2 ^ n * c) n = oddCount m n := by
  induction n with
  | zero => intro m c; simp [orbit_zero, oddCount_zero]
  | succ n ih =>
    intro m c
    have hpar : (m + 2 ^ (n + 1) * c) % 2 = m % 2 := by
      have e : 2 ^ (n + 1) * c = 2 * (2 ^ n * c) := by ring
      rw [e]; omega
    obtain ⟨h1, h2⟩ := ih (collatzT m) ((if m % 2 = 1 then 3 else 1) * c)
    rw [orbit_succ_front, oddCount_succ_front, orbit_succ_front, oddCount_succ_front,
      collatzT_shift, hpar, h1, h2]
    refine ⟨?_, rfl⟩
    split_ifs <;> ring

theorem dvd_of_parities (n : ℕ) : ∀ m m' : ℕ,
    (∀ j < n, orbit m j % 2 = orbit m' j % 2) → (2 ^ n : ℤ) ∣ (m : ℤ) - m' := by
  induction n with
  | zero => intro m m' _; simp
  | succ n ih =>
    intro m m' h
    have h0 : m % 2 = m' % 2 := by simpa [orbit_zero] using h 0 (by omega)
    have ih' := ih (collatzT m) (collatzT m') (fun j hj => by
      have := h (j + 1) (by omega)
      rwa [orbit_succ_front, orbit_succ_front] at this)
    have hcop : IsCoprime ((2 : ℤ) ^ (n + 1)) 3 :=
      IsCoprime.pow_left (by norm_num)
    by_cases hm : m % 2 = 1
    · have hm' : m' % 2 = 1 := by omega
      have e1 := two_mul_collatzT_odd hm
      have e2 := two_mul_collatzT_odd hm'
      have : (2 : ℤ) ^ (n + 1) ∣ 3 * ((m : ℤ) - m') := by
        have : (2 : ℤ) * ((collatzT m : ℤ) - collatzT m') = 3 * ((m : ℤ) - m') := by
          have e1' : (2 : ℤ) * collatzT m = 3 * m + 1 := by exact_mod_cast e1
          have e2' : (2 : ℤ) * collatzT m' = 3 * m' + 1 := by exact_mod_cast e2
          linarith
        rw [← this, pow_succ, mul_comm ((2 : ℤ) ^ n)]
        exact mul_dvd_mul_left 2 ih'
      exact hcop.dvd_of_dvd_mul_left this
    · have hm' : ¬ m' % 2 = 1 := by omega
      have e1 := two_mul_collatzT_even hm
      have e2 := two_mul_collatzT_even hm'
      have : (2 : ℤ) * ((collatzT m : ℤ) - collatzT m') = (m : ℤ) - m' := by
        have e1' : (2 : ℤ) * collatzT m = m := by exact_mod_cast e1
        have e2' : (2 : ℤ) * collatzT m' = m' := by exact_mod_cast e2
        linarith
      rw [← this, pow_succ, mul_comm ((2 : ℤ) ^ n)]
      exact mul_dvd_mul_left 2 ih'

/-! The sources `M n` -/

theorem mem_M {n m : ℕ} : m ∈ M n ↔ ∃ k, k < 2 ^ n ∧ m = 3 * k + 2 := by
  unfold M
  simp only [Finset.mem_image, Finset.mem_range]
  constructor
  · rintro ⟨k, hk, rfl⟩; exact ⟨k, hk, rfl⟩
  · rintro ⟨k, hk, rfl⟩; exact ⟨k, hk, rfl⟩

theorem card_M (n : ℕ) : (M n).card = 2 ^ n := by
  unfold M
  rw [Finset.card_image_of_injective _ (by intro a b h; simp only at h; omega)]
  simp

theorem pos_of_mem_M {n m : ℕ} (hm : m ∈ M n) : 0 < m := by
  obtain ⟨k, _, rfl⟩ := mem_M.mp hm
  omega

theorem collatzT_lt_of_lt_two_mul {x q : ℕ} (hx : x < 2 * q) :
    (x % 2 = 1 → collatzT x < 3 * q) ∧ (¬ x % 2 = 1 → collatzT x < q) := by
  unfold collatzT
  constructor <;> intro h <;> split_ifs <;> omega

theorem orbit_lt_pow (n : ℕ) : ∀ m ∈ M n, orbit m n < 3 ^ (oddCount m n + 1) := by
  induction n with
  | zero =>
    intro m hm
    obtain ⟨k, hk, rfl⟩ := mem_M.mp hm
    have : k = 0 := by simpa using hk
    subst this
    simp [orbit_zero, oddCount_zero]
  | succ n ih =>
    intro m hm
    obtain ⟨k, hk, rfl⟩ := mem_M.mp hm
    have h2 : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
    have hx : orbit (3 * k + 2) n < 2 * 3 ^ (oddCount (3 * k + 2) n + 1) := by
      by_cases hk' : k < 2 ^ n
      · have := ih (3 * k + 2) (mem_M.mpr ⟨k, hk', rfl⟩)
        omega
      · have hm' : 3 * (k - 2 ^ n) + 2 ∈ M n := mem_M.mpr ⟨k - 2 ^ n, by omega, rfl⟩
        have hsh := orbit_shift n (3 * (k - 2 ^ n) + 2) 3
        have e : 3 * (k - 2 ^ n) + 2 + 2 ^ n * 3 = 3 * k + 2 := by omega
        rw [e] at hsh
        obtain ⟨h1, h2'⟩ := hsh
        have := ih _ hm'
        rw [h1, h2', pow_succ] at *
        omega
    rw [orbit_succ, oddCount_succ]
    obtain ⟨hodd, hev⟩ := collatzT_lt_of_lt_two_mul hx
    by_cases hp : orbit (3 * k + 2) n % 2 = 1
    · have := hodd hp
      simp only [hp, ite_true]
      rw [pow_succ _ (oddCount (3 * k + 2) n + 1)]
      omega
    · have := hev hp
      simp only [hp, ite_false, add_zero]
      exact this

theorem parity_inj {n m m' : ℕ} (hm : m ∈ M n) (hm' : m' ∈ M n)
    (h : (Finset.range n).filter (fun j => orbit m j % 2 = 1) =
      (Finset.range n).filter (fun j => orbit m' j % 2 = 1)) : m = m' := by
  obtain ⟨k, hk, rfl⟩ := mem_M.mp hm
  obtain ⟨k', hk', rfl⟩ := mem_M.mp hm'
  have hpar : ∀ j < n, orbit (3 * k + 2) j % 2 = orbit (3 * k' + 2) j % 2 := by
    intro j hj
    have := Finset.ext_iff.mp h j
    simp only [Finset.mem_filter, Finset.mem_range, hj, true_and] at this
    omega
  have hd := dvd_of_parities n _ _ hpar
  have hd' : (2 : ℤ) ^ n ∣ 3 * ((k : ℤ) - k') := by
    have : ((3 * k + 2 : ℕ) : ℤ) - ((3 * k' + 2 : ℕ) : ℤ) = 3 * ((k : ℤ) - k') := by
      push_cast; ring
    rwa [this] at hd
  have hcop : IsCoprime ((2 : ℤ) ^ n) 3 := IsCoprime.pow_left (by norm_num)
  have hd'' := hcop.dvd_of_dvd_mul_left hd'
  have hz : (k : ℤ) - k' = 0 := by
    apply Int.eq_zero_of_abs_lt_dvd hd''
    rw [abs_lt]
    have : (k : ℤ) < 2 ^ n := by exact_mod_cast hk
    have : (k' : ℤ) < 2 ^ n := by exact_mod_cast hk'
    constructor <;> omega
  have : k = k' := by omega
  rw [this]

theorem sum_pow_oddCount (n : ℕ) (a : ℝ) :
    ∑ m ∈ M n, a ^ oddCount m n = (1 + a) ^ n := by
  have hinj : Set.InjOn (fun m => (Finset.range n).filter (fun j => orbit m j % 2 = 1))
      (M n : Set ℕ) := fun m hm m' hm' h => parity_inj hm hm' h
  have himg : (M n).image (fun m => (Finset.range n).filter (fun j => orbit m j % 2 = 1)) =
      (Finset.range n).powerset := by
    apply Finset.eq_of_subset_of_card_le
    · intro S hS
      obtain ⟨m, _, rfl⟩ := Finset.mem_image.mp hS
      exact Finset.mem_powerset.mpr (Finset.filter_subset _ _)
    · rw [Finset.card_powerset, Finset.card_range, Finset.card_image_of_injOn hinj, card_M]
  have := Finset.sum_image (f := fun S : Finset ℕ => a ^ S.card) hinj
  rw [himg] at this
  have h2 : ∑ S ∈ (Finset.range n).powerset, a ^ S.card = (1 + a) ^ n := by
    have := Finset.prod_one_add (s := Finset.range n) (f := fun _ => a)
    simpa [Finset.prod_const] using this.symm
  rw [← h2, this]
  rfl

theorem tn_eq {n m : ℕ} : tn n m = (orbit m n : ℝ) / 3 ^ (oddCount m n + 1) := by
  unfold tn theta lam
  rw [pow_succ]
  field_simp

theorem tn_mem {n m : ℕ} (hm : m ∈ M n) : 0 < tn n m ∧ tn n m < 1 := by
  rw [tn_eq]
  have hpos : 0 < orbit m n := orbit_pos (pos_of_mem_M hm) n
  refine ⟨by positivity, ?_⟩
  rw [div_lt_one (by positivity)]
  exact_mod_cast orbit_lt_pow n m hm

/-! Integrals of cumulative step functions -/

theorem integrableOn_cut {a : ℝ} {g : ℝ → ℝ}
    (hg : ContinuousOn g (Set.Icc a 1)) :
    IntegrableOn (fun t => if a ≤ t then g t else 0) (Set.Ioc 0 1) := by
  have h1 : IntegrableOn (fun t : ℝ => if a ≤ t then g t else 0) (Set.Ioo 0 a) := by
    refine (integrableOn_zero (μ := volume) (s := Set.Ioo (0 : ℝ) a)).congr_fun ?_
      measurableSet_Ioo
    intro t ht
    simp [not_le.mpr ht.2]
  have h2 : IntegrableOn (fun t : ℝ => if a ≤ t then g t else 0) (Set.Icc a 1) := by
    refine (hg.integrableOn_Icc).congr_fun ?_ measurableSet_Icc
    intro t ht
    simp [ht.1]
  refine (h1.union h2).mono_set ?_
  intro t ht
  by_cases h : t < a
  · exact Or.inl ⟨ht.1, h⟩
  · exact Or.inr ⟨not_lt.mp h, ht.2⟩

theorem integral_cut {a : ℝ} (ha : 0 < a) (ha1 : a ≤ 1) {g : ℝ → ℝ}
    (hg : ContinuousOn g (Set.Icc a 1)) :
    ∫ t in (0 : ℝ)..1, (if a ≤ t then g t else 0) = ∫ t in a..1, g t := by
  have h1 : IntegrableOn (fun t : ℝ => if a ≤ t then g t else 0) (Set.Ioo 0 a) := by
    refine (integrableOn_zero (μ := volume) (s := Set.Ioo (0 : ℝ) a)).congr_fun ?_
      measurableSet_Ioo
    intro t ht
    simp [not_le.mpr ht.2]
  have h2 : IntegrableOn (fun t : ℝ => if a ≤ t then g t else 0) (Set.Icc a 1) := by
    refine (hg.integrableOn_Icc).congr_fun ?_ measurableSet_Icc
    intro t ht
    simp [ht.1]
  have hU : Set.Ioc (0 : ℝ) 1 = Set.Ioo 0 a ∪ Set.Icc a 1 := by
    ext t
    simp only [Set.mem_Ioc, Set.mem_union, Set.mem_Ioo, Set.mem_Icc]
    constructor
    · rintro ⟨h0, h1⟩
      by_cases h : t < a
      · exact Or.inl ⟨h0, h⟩
      · exact Or.inr ⟨not_lt.mp h, h1⟩
    · rintro (⟨h0, h1⟩ | ⟨h0, h1⟩)
      · exact ⟨h0, by linarith⟩
      · exact ⟨by linarith, h1⟩
  have hD : Disjoint (Set.Ioo (0 : ℝ) a) (Set.Icc a 1) := by
    rw [Set.disjoint_left]
    intro t ht ht'
    exact absurd ht'.1 (not_le.mpr ht.2)
  rw [intervalIntegral.integral_of_le zero_le_one, hU, setIntegral_union hD measurableSet_Icc h1 h2]
  have e1 : ∫ t in Set.Ioo (0 : ℝ) a, (if a ≤ t then g t else 0) = 0 := by
    rw [setIntegral_congr_fun measurableSet_Ioo (g := fun _ => (0 : ℝ))]
    · simp
    · intro t ht
      simp [not_le.mpr ht.2]
  have e2 : ∫ t in Set.Icc a 1, (if a ≤ t then g t else 0) = ∫ t in a..1, g t := by
    rw [setIntegral_congr_fun measurableSet_Icc (g := g), integral_Icc_eq_integral_Ioc,
      intervalIntegral.integral_of_le ha1]
    intro t ht
    simp [ht.1]
  rw [e1, e2, zero_add]

theorem integral_inv_cube {a : ℝ} (ha : 0 < a) :
    ∫ t in a..1, (t ^ 3)⁻¹ = (a⁻¹ ^ 2 - 1) / 2 := by
  have : (fun t : ℝ => (t ^ 3)⁻¹) = fun t => t ^ (-3 : ℤ) := by
    funext t; rw [zpow_neg]; norm_cast
  rw [this, integral_zpow]
  · norm_num [zpow_neg]
    ring
  · right
    refine ⟨by norm_num, ?_⟩
    rw [Set.mem_uIcc]
    intro h
    rcases h with h | h <;> linarith [h.1, h.2]

/-- The cumulative step function with atoms `a i` of weights `c i`. -/
noncomputable def stepFn {ι : Type} (s : Finset ι) (a c : ι → ℝ) (t : ℝ) : ℝ :=
  ∑ i ∈ s, if a i ≤ t then c i else 0

theorem step_mul_pointwise {ι : Type} (s : Finset ι) (a c d : ι → ℝ) (t : ℝ) :
    stepFn s a c t * stepFn s a d t / t ^ 3 =
      ∑ i ∈ s, ∑ j ∈ s, c i * d j * (if max (a i) (a j) ≤ t then (t ^ 3)⁻¹ else 0) := by
  unfold stepFn
  rw [Finset.sum_mul_sum, Finset.sum_div]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_div]
  refine Finset.sum_congr rfl fun j _ => ?_
  by_cases h1 : a i ≤ t <;> by_cases h2 : a j ≤ t <;>
    simp [h1, h2, div_eq_mul_inv]

theorem intervalIntegrable_sum' {ι : Type} (s : Finset ι) {f : ι → ℝ → ℝ}
    (h : ∀ i ∈ s, IntervalIntegrable (f i) volume 0 1) :
    IntervalIntegrable (fun t => ∑ i ∈ s, f i t) volume 0 1 := by
  have := IntervalIntegrable.sum (ε := ℝ) (μ := volume) (a := 0) (b := 1) s h
  convert this using 1
  funext t
  simp [Finset.sum_apply]

theorem step_product {ι : Type} (s : Finset ι) (a : ι → ℝ) (ha : ∀ i ∈ s, 0 < a i ∧ a i ≤ 1)
    (c d : ι → ℝ) :
    IntervalIntegrable (fun t => stepFn s a c t * stepFn s a d t / t ^ 3) volume 0 1 ∧
      ∫ t in (0 : ℝ)..1, stepFn s a c t * stepFn s a d t / t ^ 3 =
        ∑ i ∈ s, ∑ j ∈ s, c i * d j * (((max (a i) (a j))⁻¹ ^ 2 - 1) / 2) := by
  have hfun : (fun t => stepFn s a c t * stepFn s a d t / t ^ 3) =
      fun t => ∑ i ∈ s, ∑ j ∈ s, c i * d j * (if max (a i) (a j) ≤ t then (t ^ 3)⁻¹ else 0) :=
    funext (step_mul_pointwise s a c d)
  rw [hfun]
  have hm : ∀ i ∈ s, ∀ j ∈ s, 0 < max (a i) (a j) ∧ max (a i) (a j) ≤ 1 := by
    intro i hi j hj
    exact ⟨lt_max_of_lt_left (ha i hi).1, max_le (ha i hi).2 (ha j hj).2⟩
  have hcont : ∀ i ∈ s, ∀ j ∈ s,
      ContinuousOn (fun t : ℝ => (t ^ 3)⁻¹) (Set.Icc (max (a i) (a j)) 1) := by
    intro i hi j hj
    refine ContinuousOn.inv₀ (by fun_prop) ?_
    intro t ht
    have := (hm i hi j hj).1
    have : 0 < t := lt_of_lt_of_le this ht.1
    positivity
  have hint : ∀ i ∈ s, ∀ j ∈ s, IntervalIntegrable
      (fun t : ℝ => c i * d j * (if max (a i) (a j) ≤ t then (t ^ 3)⁻¹ else 0)) volume 0 1 := by
    intro i hi j hj
    refine IntervalIntegrable.const_mul ?_ _
    rw [intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one]
    exact integrableOn_cut (hcont i hi j hj)
  constructor
  · refine intervalIntegrable_sum' s (fun i hi => ?_)
    exact intervalIntegrable_sum' s (fun j hj => hint i hi j hj)
  · rw [intervalIntegral.integral_finsetSum (fun i hi =>
      intervalIntegrable_sum' s (fun j hj => hint i hi j hj))]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [intervalIntegral.integral_finsetSum (fun j hj => hint i hi j hj)]
    refine Finset.sum_congr rfl fun j hj => ?_
    rw [intervalIntegral.integral_const_mul,
      integral_cut (hm i hi j hj).1 (hm i hi j hj).2 (hcont i hi j hj),
      integral_inv_cube (hm i hi j hj).1]

/-! Cumulative distribution functions of atomic measures -/

theorem cdf_atoms {ι : Type} (s : Finset ι) (a c : ι → ℝ) (ha : ∀ i ∈ s, 0 < a i)
    (hc : ∀ i ∈ s, 0 ≤ c i) (t : ℝ) :
    cdf (∑ i ∈ s, ENNReal.ofReal (c i) • Measure.dirac (a i)) t = stepFn s a c t := by
  unfold cdf stepFn
  rw [Measure.coe_finsetSum, Finset.sum_apply]
  have hterm : ∀ i ∈ s, ((ENNReal.ofReal (c i) • Measure.dirac (a i)) (Set.Ioc 0 t)) =
      ENNReal.ofReal (if a i ≤ t then c i else 0) := by
    intro i hi
    rw [Measure.smul_apply, Measure.dirac_apply' _ measurableSet_Ioc]
    by_cases h : a i ≤ t
    · simp [Set.indicator, h, (ha i hi)]
    · simp [Set.indicator, h]
  rw [Finset.sum_congr rfl hterm, ENNReal.toReal_sum (fun i hi => ENNReal.ofReal_ne_top)]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [ENNReal.toReal_ofReal]
  split_ifs
  · exact hc i hi
  · exact le_refl _

theorem stepFn_const_mul {ι : Type} (s : Finset ι) (a c : ι → ℝ) (r t : ℝ) :
    stepFn s a (fun i => r * c i) t = r * stepFn s a c t := by
  unfold stepFn
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  split_ifs <;> simp

theorem stepFn_sub {ι : Type} (s : Finset ι) (a c d : ι → ℝ) (t : ℝ) :
    stepFn s a (fun i => c i - d i) t = stepFn s a c t - stepFn s a d t := by
  unfold stepFn
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  split_ifs <;> simp

theorem muWt_nonneg (n m : ℕ) : 0 ≤ muWt n m := by
  unfold muWt; positivity

theorem cdf_muMeasure (n : ℕ) (t : ℝ) :
    cdf (muMeasure n) t = stepFn (M n) (tn n) (muWt n) t :=
  cdf_atoms (M n) (tn n) (muWt n) (fun _ hm => (tn_mem hm).1)
    (fun _ _ => muWt_nonneg n _) t

theorem cdf_sigma0 (n : ℕ) (t : ℝ) :
    cdf (sigma0 n) t = stepFn (M n) (tn n) (fun _ => (1 / 2 : ℝ) ^ n) t :=
  cdf_atoms (M n) (tn n) (fun _ => (1 / 2 : ℝ) ^ n) (fun m hm => (tn_mem hm).1)
    (fun _ _ => by positivity) t

/-! The kernel identity -/

theorem three_rpow_oddCount (o : ℕ) :
    (3 : ℝ) ^ ((o : ℝ) / 4) = ((3 : ℝ) ^ ((1 : ℝ) / 4)) ^ o := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  congr 1; ring

theorem wt_eq (m n : ℕ) :
    wt m n = ((3 : ℝ) ^ ((1 : ℝ) / 4)) ^ oddCount m n * ((2 : ℝ) ^ (-((1 : ℝ) / 4))) ^ n := by
  unfold wt lam
  rw [Real.div_rpow (by positivity) (by positivity)]
  have h1 : ((3 : ℝ) ^ oddCount m n) ^ ((1 : ℝ) / 4) =
      ((3 : ℝ) ^ ((1 : ℝ) / 4)) ^ oddCount m n := by
    rw [← Real.rpow_natCast, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
      ← Real.rpow_mul (by norm_num), mul_comm]
  have h2 : ((2 : ℝ) ^ n) ^ ((1 : ℝ) / 4) = ((2 : ℝ) ^ ((1 : ℝ) / 4)) ^ n := by
    rw [← Real.rpow_natCast, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
      ← Real.rpow_mul (by norm_num), mul_comm]
  rw [h1, h2, Real.rpow_neg (by norm_num), inv_pow, div_eq_mul_inv]

theorem kappa_mul_muWt (n m : ℕ) : kappa ^ n * muWt n m = wt m n / 2 ^ n := by
  rw [wt_eq]
  unfold kappa muWt
  rw [three_rpow_oddCount, div_pow, mul_pow]
  have : (0 : ℝ) < 1 + (3 : ℝ) ^ ((1 : ℝ) / 4) := by positivity
  field_simp

theorem sum_wt (n : ℕ) : ∑ m ∈ M n, wt m n = 2 ^ n * kappa ^ n := by
  simp_rw [wt_eq]
  rw [← Finset.sum_mul, sum_pow_oddCount, ← mul_pow, ← mul_pow]
  unfold kappa
  congr 1
  ring

theorem max_tn (n m l : ℕ) :
    max (tn n m) (tn n l) = max (theta m n) (theta l n) / (3 * 2 ^ n) := by
  unfold tn
  rw [max_div_div_right (by positivity)]

theorem four_pow (n : ℕ) : (4 : ℝ) ^ n = (2 ^ n) ^ 2 := by
  rw [← pow_mul, mul_comm, pow_mul]; norm_num

theorem kernel_eq (n m l : ℕ) :
    ((max (tn n m) (tn n l))⁻¹ ^ 2 - 1) / 2 =
      (9 * (2 ^ n) ^ 2 / (max (theta m n) (theta l n)) ^ 2 - 1) / 2 := by
  rw [max_tn]
  by_cases h : max (theta m n) (theta l n) = 0
  · simp [h]
  · field_simp
    ring

theorem E_eq (n : ℕ) : E n = 9 / 2 * D n - kappa ^ (2 * n) / 2 := by
  have hrange : ∀ m ∈ M n, 0 < tn n m ∧ tn n m ≤ 1 := fun m hm =>
    ⟨(tn_mem hm).1, (tn_mem hm).2.le⟩
  have hint := (step_product (M n) (tn n) hrange (muWt n) (muWt n)).2
  unfold E
  have hfun : (fun t => cdf (muMeasure n) t ^ 2 / t ^ 3) =
      fun t => stepFn (M n) (tn n) (muWt n) t * stepFn (M n) (tn n) (muWt n) t / t ^ 3 := by
    funext t; rw [cdf_muMeasure, sq]
  rw [hfun, hint]
  have hterm : ∀ m ∈ M n, ∀ l ∈ M n,
      kappa ^ (2 * n) * (muWt n m * muWt n l *
        (((max (tn n m) (tn n l))⁻¹ ^ 2 - 1) / 2)) =
      9 / 2 * (wt m n * wt l n / (max (theta m n) (theta l n)) ^ 2) -
        1 / 2 * (wt m n * wt l n / (2 ^ n) ^ 2) := by
    intro m _ l _
    rw [kernel_eq, two_mul, pow_add]
    have : kappa ^ n * kappa ^ n * (muWt n m * muWt n l *
        ((9 * (2 ^ n) ^ 2 / max (theta m n) (theta l n) ^ 2 - 1) / 2)) =
        (kappa ^ n * muWt n m) * (kappa ^ n * muWt n l) *
          ((9 * (2 ^ n) ^ 2 / max (theta m n) (theta l n) ^ 2 - 1) / 2) := by ring
    rw [this, kappa_mul_muWt, kappa_mul_muWt]
    by_cases h : max (theta m n) (theta l n) = 0
    · simp [h]
      field_simp
    · field_simp
  calc kappa ^ (2 * n) * ∑ i ∈ M n, ∑ j ∈ M n,
        muWt n i * muWt n j * (((max (tn n i) (tn n j))⁻¹ ^ 2 - 1) / 2)
      = ∑ i ∈ M n, ∑ j ∈ M n, kappa ^ (2 * n) * (muWt n i * muWt n j *
          (((max (tn n i) (tn n j))⁻¹ ^ 2 - 1) / 2)) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum]
    _ = ∑ i ∈ M n, ∑ j ∈ M n, (9 / 2 * (wt i n * wt j n / (max (theta i n) (theta j n)) ^ 2) -
          1 / 2 * (wt i n * wt j n / (2 ^ n) ^ 2)) :=
        Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl fun j hj => hterm i hi j hj
    _ = 9 / 2 * D n - kappa ^ (2 * n) / 2 := by
        simp only [Finset.sum_sub_distrib, ← Finset.mul_sum]
        unfold D
        have h2 : ∑ i ∈ M n, ∑ j ∈ M n, wt i n * wt j n / (2 ^ n) ^ 2 =
            (2 ^ n * kappa ^ n) * (2 ^ n * kappa ^ n) / (2 ^ n) ^ 2 := by
          rw [← sum_wt, Finset.sum_mul_sum, Finset.sum_div]
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [Finset.sum_div]
        rw [h2]
        have : (2 : ℝ) ^ n ≠ 0 := by positivity
        rw [two_mul, pow_add]
        field_simp

/-! The exponential-kernel form and the diagonal bounds -/

theorem exp_neg_abs_log {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    Real.exp (-|Real.log a - Real.log b|) = min a b / max a b := by
  rcases le_total a b with h | h
  · have hl : Real.log a ≤ Real.log b := Real.log_le_log ha h
    rw [abs_of_nonpos (by linarith), neg_neg, min_eq_left h, max_eq_right h]
    rw [Real.exp_sub, Real.exp_log ha, Real.exp_log hb]
  · have hl : Real.log b ≤ Real.log a := Real.log_le_log hb h
    rw [abs_of_nonneg (by linarith), min_eq_right h, max_eq_left h]
    rw [neg_sub, Real.exp_sub, Real.exp_log ha, Real.exp_log hb]

theorem energy_eq_wt_div (m n : ℕ) : energy m n = wt m n / theta m n := rfl

theorem term_eq {m l n : ℕ} (hm : 0 < m) (hl : 0 < l) :
    wt m n * wt l n / (max (theta m n) (theta l n)) ^ 2 =
      energy m n * energy l n *
        Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) := by
  have ha := theta_pos hm n
  have hb := theta_pos hl n
  rw [exp_neg_abs_log ha hb, energy_eq_wt_div, energy_eq_wt_div]
  rcases le_total (theta m n) (theta l n) with h | h
  · rw [min_eq_left h, max_eq_right h]
    field_simp
  · rw [min_eq_right h, max_eq_left h]
    field_simp

theorem D_eq (n : ℕ) : D n = ∑ m ∈ M n, ∑ l ∈ M n,
    energy m n * energy l n * Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) := by
  unfold D
  refine Finset.sum_congr rfl fun m hm => Finset.sum_congr rfl fun l hl => ?_
  exact term_eq (pos_of_mem_M hm) (pos_of_mem_M hl)

theorem kernel_term_nonneg {m l n : ℕ} (hm : m ∈ M n) (hl : l ∈ M n) :
    0 ≤ energy m n * energy l n * Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) := by
  have := energy_pos (pos_of_mem_M hm) n
  have := energy_pos (pos_of_mem_M hl) n
  positivity

theorem energy_sq_le_D {n m : ℕ} (hm : m ∈ M n) : energy m n ^ 2 ≤ D n := by
  rw [D_eq]
  calc energy m n ^ 2
      = energy m n * energy m n * Real.exp (-|Real.log (theta m n) - Real.log (theta m n)|) := by
        simp [sq]
    _ ≤ ∑ l ∈ M n, energy m n * energy l n *
          Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) :=
        Finset.single_le_sum (f := fun l => energy m n * energy l n *
          Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|))
          (fun l hl => kernel_term_nonneg hm hl) hm
    _ ≤ _ :=
        Finset.single_le_sum (f := fun m' => ∑ l ∈ M n, energy m' n * energy l n *
          Real.exp (-|Real.log (theta m' n) - Real.log (theta l n)|))
          (fun m' hm' => Finset.sum_nonneg fun l hl => kernel_term_nonneg hm' hl) hm

theorem D_le_S_sq (n : ℕ) : D n ≤ S n ^ 2 := by
  rw [D_eq, S, sq, Finset.sum_mul_sum]
  refine Finset.sum_le_sum fun m hm => Finset.sum_le_sum fun l hl => ?_
  have h1 := energy_pos (pos_of_mem_M hm) n
  have h2 := energy_pos (pos_of_mem_M hl) n
  have : Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) ≤ 1 :=
    Real.exp_le_one_iff.mpr (by simp)
  nlinarith [mul_pos h1 h2]

/-! Dyadic bands -/

/-- The dyadic band index `floor(log_2 theta_n(m))`. -/
noncomputable def jf (n m : ℕ) : ℤ :=
  Int.log 2 (theta m n)

/-- The decay profile `1` at distance `0` and `2^{1-d}` at distance `d >= 1`. -/
noncomputable def kfun (d : ℤ) : ℝ :=
  if d = 0 then 1 else (2 : ℝ) ^ (1 - |d|)

theorem kfun_nonneg (d : ℤ) : 0 ≤ kfun d := by
  unfold kfun; split_ifs <;> positivity

theorem kfun_neg (d : ℤ) : kfun (-d) = kfun d := by
  unfold kfun
  simp only [neg_eq_zero, abs_neg]

theorem kfun_comm (i j : ℤ) : kfun (i - j) = kfun (j - i) := by
  unfold kfun
  rw [abs_sub_comm]
  have : i - j = 0 ↔ j - i = 0 := by omega
  simp only [this]

theorem band_iff {θ : ℝ} (hθ : 0 < θ) (j : ℤ) :
    ((2 : ℝ) ^ j ≤ θ ∧ θ < (2 : ℝ) ^ (j + 1)) ↔ Int.log 2 θ = j := by
  have h1 : ((2 : ℕ) : ℝ) ^ Int.log 2 θ ≤ θ := Int.zpow_log_le_self (by norm_num) hθ
  have h2 : θ < ((2 : ℕ) : ℝ) ^ (Int.log 2 θ + 1) := Int.lt_zpow_succ_log_self (by norm_num) θ
  push_cast at h1 h2
  constructor
  · rintro ⟨ha, hb⟩
    have e1 : Int.log 2 θ < j + 1 :=
      (zpow_lt_zpow_iff_right₀ (by norm_num : (1 : ℝ) < 2)).mp (lt_of_le_of_lt h1 hb)
    have e2 : j < Int.log 2 θ + 1 :=
      (zpow_lt_zpow_iff_right₀ (by norm_num : (1 : ℝ) < 2)).mp (lt_of_le_of_lt ha h2)
    omega
  · intro h
    rw [← h]
    exact ⟨h1, h2⟩

theorem bandSum_eq (n : ℕ) (j : ℤ) :
    bandSum n j = ∑ m ∈ (M n).filter (fun m => jf n m = j), energy m n := by
  unfold bandSum
  refine Finset.sum_congr ?_ fun _ _ => rfl
  refine Finset.filter_congr fun m hm => ?_
  exact band_iff (theta_pos (pos_of_mem_M hm) n) j

theorem band_bounds {n m : ℕ} (hm : m ∈ M n) :
    (2 : ℝ) ^ jf n m ≤ theta m n ∧ theta m n < (2 : ℝ) ^ (jf n m + 1) :=
  (band_iff (theta_pos (pos_of_mem_M hm) n) _).mpr rfl

theorem ratio_le {a b : ℝ} {i j : ℤ} (hai : a < 2 ^ (i + 1)) (hbj : 2 ^ j ≤ b) (hij : i < j) :
    a / b ≤ 2 ^ (i + 1 - j) := by
  have h2 : (2 : ℝ) ^ (i + 1) ≤ 2 ^ j :=
    zpow_le_zpow_right₀ (by norm_num) (by omega)
  have hb : 0 < b := lt_of_lt_of_le (by positivity) hbj
  rw [zpow_sub₀ (by norm_num), div_le_div_iff₀ hb (by positivity)]
  have : a * 2 ^ j ≤ 2 ^ (i + 1) * b := by
    apply mul_le_mul hai.le hbj (by positivity) (by positivity)
  exact this

theorem kernel_le {n m l : ℕ} (hm : m ∈ M n) (hl : l ∈ M n) :
    Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) ≤ kfun (jf n m - jf n l) := by
  have ha := theta_pos (pos_of_mem_M hm) n
  have hb := theta_pos (pos_of_mem_M hl) n
  rw [exp_neg_abs_log ha hb]
  obtain ⟨hm1, hm2⟩ := band_bounds hm
  obtain ⟨hl1, hl2⟩ := band_bounds hl
  rcases lt_trichotomy (jf n m) (jf n l) with h | h | h
  · have hlt : theta m n < theta l n := by
      have : (2 : ℝ) ^ (jf n m + 1) ≤ 2 ^ jf n l :=
        zpow_le_zpow_right₀ (by norm_num) (by omega)
      linarith
    rw [min_eq_left hlt.le, max_eq_right hlt.le]
    have := ratio_le hm2 hl1 h
    unfold kfun
    rw [ite_eq_right (by omega), abs_of_neg (by omega)]
    convert this using 2
    ring
  · unfold kfun
    rw [h, sub_self, ite_eq_left rfl]
    rw [div_le_one (lt_max_of_lt_left ha)]
    exact min_le_max
  · have hlt : theta l n < theta m n := by
      have : (2 : ℝ) ^ (jf n l + 1) ≤ 2 ^ jf n m :=
        zpow_le_zpow_right₀ (by norm_num) (by omega)
      linarith
    rw [min_eq_right hlt.le, max_eq_left hlt.le]
    have := ratio_le hl2 hm1 h
    unfold kfun
    rw [ite_eq_right (by omega), abs_of_pos (by omega)]
    convert this using 2
    ring

theorem kernel_ge {n m l : ℕ} (hm : m ∈ M n) (hl : l ∈ M n) (h : jf n m = jf n l) :
    1 / 2 ≤ Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) := by
  have ha := theta_pos (pos_of_mem_M hm) n
  have hb := theta_pos (pos_of_mem_M hl) n
  rw [exp_neg_abs_log ha hb]
  obtain ⟨hm1, hm2⟩ := band_bounds hm
  obtain ⟨hl1, hl2⟩ := band_bounds hl
  rw [← h] at hl1 hl2
  have h2 : (2 : ℝ) ^ (jf n m + 1) = 2 * 2 ^ jf n m := by
    rw [zpow_add_one₀ (by norm_num), mul_comm]
  have hmax : 0 < max (theta m n) (theta l n) := lt_max_of_lt_left ha
  rw [le_div_iff₀ hmax]
  have hmax2 : max (theta m n) (theta l n) < 2 * 2 ^ jf n m := by
    rw [← h2]; exact max_lt hm2 hl2
  have hmin : 2 ^ jf n m ≤ min (theta m n) (theta l n) := le_min hm1 hl1
  linarith

theorem kfun_sum_Icc (N : ℕ) : ∑ d ∈ Finset.Icc (-(N : ℤ)) N, kfun d = 5 - 4 * (1 / 2 : ℝ) ^ N := by
  induction N with
  | zero => simp [kfun]; norm_num
  | succ N ih =>
    have hset : Finset.Icc (-((N + 1 : ℕ) : ℤ)) ((N + 1 : ℕ) : ℤ) =
        insert (-((N + 1 : ℕ) : ℤ)) (insert ((N + 1 : ℕ) : ℤ) (Finset.Icc (-(N : ℤ)) N)) := by
      ext x; simp only [Finset.mem_Icc, Finset.mem_insert]; push_cast; omega
    rw [hset, Finset.sum_insert (by simp only [Finset.mem_insert, Finset.mem_Icc]; push_cast; omega),
      Finset.sum_insert (by simp only [Finset.mem_Icc]; push_cast; omega), ih]
    have hk : kfun ((N + 1 : ℕ) : ℤ) = (1 / 2 : ℝ) ^ N := by
      unfold kfun
      rw [ite_eq_right (by omega), abs_of_pos (by omega)]
      rw [show (1 : ℤ) - ((N + 1 : ℕ) : ℤ) = -(N : ℤ) by push_cast; ring, zpow_neg, zpow_natCast,
        one_div, inv_pow]
    have hk' : kfun (-((N + 1 : ℕ) : ℤ)) = (1 / 2 : ℝ) ^ N := by
      rw [kfun_neg, hk]
    rw [hk, hk']
    ring

theorem kfun_sum_le (S : Finset ℤ) : ∑ d ∈ S, kfun d ≤ 5 := by
  obtain ⟨N, hN⟩ : ∃ N : ℕ, ∀ d ∈ S, d.natAbs ≤ N :=
    ⟨S.sup Int.natAbs, fun d hd => Finset.le_sup (f := Int.natAbs) hd⟩
  have hsub : S ⊆ Finset.Icc (-(N : ℤ)) N := by
    intro d hd
    have := hN d hd
    simp only [Finset.mem_Icc]
    omega
  calc ∑ d ∈ S, kfun d ≤ ∑ d ∈ Finset.Icc (-(N : ℤ)) N, kfun d :=
        Finset.sum_le_sum_of_subset_of_nonneg hsub (fun d _ _ => kfun_nonneg d)
    _ ≤ 5 := by
        rw [kfun_sum_Icc]
        have : (0 : ℝ) ≤ 4 * (1 / 2 : ℝ) ^ N := by positivity
        linarith

theorem kfun_row_le (J : Finset ℤ) (i : ℤ) : ∑ j ∈ J, kfun (i - j) ≤ 5 := by
  have : ∑ j ∈ J, kfun (i - j) = ∑ d ∈ J.image (fun j => i - j), kfun d := by
    rw [Finset.sum_image]
    intro a _ b _ h
    simpa using h
  rw [this]
  exact kfun_sum_le _

/-! The two-sided band comparison -/

theorem band_decomp (n : ℕ) (g : ℕ → ℕ → ℝ) :
    ∑ m ∈ M n, ∑ l ∈ M n, g m l =
      ∑ i ∈ (M n).image (jf n), ∑ j ∈ (M n).image (jf n),
        ∑ m ∈ (M n).filter (fun m => jf n m = i), ∑ l ∈ (M n).filter (fun l => jf n l = j),
          g m l := by
  rw [← Finset.sum_fiberwise_of_maps_to (s := M n) (t := (M n).image (jf n)) (g := jf n)
    (fun x hx => Finset.mem_image_of_mem _ hx)]
  refine Finset.sum_congr rfl fun i _ => ?_
  have : ∀ m ∈ (M n).filter (fun m => jf n m = i), ∑ l ∈ M n, g m l =
      ∑ j ∈ (M n).image (jf n), ∑ l ∈ (M n).filter (fun l => jf n l = j), g m l := by
    intro m _
    rw [Finset.sum_fiberwise_of_maps_to (s := M n) (t := (M n).image (jf n)) (g := jf n)
      (fun x hx => Finset.mem_image_of_mem _ hx)]
  rw [Finset.sum_congr rfl this, Finset.sum_comm]

theorem finsum_band_sq (n : ℕ) :
    ∑ᶠ j : ℤ, bandSum n j ^ 2 =
      ∑ i ∈ (M n).image (jf n), (∑ m ∈ (M n).filter (fun m => jf n m = i), energy m n) ^ 2 := by
  rw [finsum_eq_sum_of_support_subset (s := (M n).image (jf n))]
  · exact Finset.sum_congr rfl fun i _ => by rw [bandSum_eq]
  · intro j hj
    simp only [Function.mem_support, ne_eq] at hj
    by_contra hnot
    apply hj
    have : (M n).filter (fun m => jf n m = j) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      intro m hm hmj
      exact hnot (Finset.mem_coe.mpr (Finset.mem_image.mpr ⟨m, hm, hmj⟩))
    rw [bandSum_eq, this]
    simp

theorem band_lower (n : ℕ) : 1 / 2 * ∑ᶠ j : ℤ, bandSum n j ^ 2 ≤ D n := by
  rw [finsum_band_sq, D_eq, band_decomp, Finset.mul_sum]
  have hB : ∀ i j : ℤ, 0 ≤ ∑ m ∈ (M n).filter (fun m => jf n m = i),
      ∑ l ∈ (M n).filter (fun l => jf n l = j),
        energy m n * energy l n * Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) := by
    intro i j
    refine Finset.sum_nonneg fun m hm => Finset.sum_nonneg fun l hl => ?_
    exact kernel_term_nonneg (Finset.mem_filter.mp hm).1 (Finset.mem_filter.mp hl).1
  refine Finset.sum_le_sum fun i hi => ?_
  calc 1 / 2 * (∑ m ∈ (M n).filter (fun m => jf n m = i), energy m n) ^ 2
      ≤ ∑ m ∈ (M n).filter (fun m => jf n m = i), ∑ l ∈ (M n).filter (fun l => jf n l = i),
          energy m n * energy l n *
            Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) := by
        rw [sq, Finset.sum_mul_sum, Finset.mul_sum]
        refine Finset.sum_le_sum fun m hm => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_le_sum fun l hl => ?_
        obtain ⟨hm1, hm2⟩ := Finset.mem_filter.mp hm
        obtain ⟨hl1, hl2⟩ := Finset.mem_filter.mp hl
        have h1 := energy_pos (pos_of_mem_M hm1) n
        have h2 := energy_pos (pos_of_mem_M hl1) n
        have := kernel_ge hm1 hl1 (by rw [hm2, hl2])
        nlinarith [mul_pos h1 h2]
    _ ≤ _ := Finset.single_le_sum (f := fun j => ∑ m ∈ (M n).filter (fun m => jf n m = i),
          ∑ l ∈ (M n).filter (fun l => jf n l = j),
            energy m n * energy l n *
              Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|))
          (fun j _ => hB i j) hi

theorem band_upper (n : ℕ) : D n ≤ 5 * ∑ᶠ j : ℤ, bandSum n j ^ 2 := by
  rw [finsum_band_sq, D_eq, band_decomp]
  set J := (M n).image (jf n) with hJ
  set H : ℤ → ℝ := fun i => ∑ m ∈ (M n).filter (fun m => jf n m = i), energy m n with hH
  have hH0 : ∀ i, 0 ≤ H i := fun i =>
    Finset.sum_nonneg fun m hm => (energy_pos (pos_of_mem_M (Finset.mem_filter.mp hm).1) n).le
  have hB : ∀ i j : ℤ, ∑ m ∈ (M n).filter (fun m => jf n m = i),
      ∑ l ∈ (M n).filter (fun l => jf n l = j),
        energy m n * energy l n * Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) ≤
      kfun (i - j) * (H i * H j) := by
    intro i j
    rw [hH]
    simp only
    rw [Finset.sum_mul_sum, Finset.mul_sum]
    refine Finset.sum_le_sum fun m hm => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun l hl => ?_
    obtain ⟨hm1, hm2⟩ := Finset.mem_filter.mp hm
    obtain ⟨hl1, hl2⟩ := Finset.mem_filter.mp hl
    have h1 := energy_pos (pos_of_mem_M hm1) n
    have h2 := energy_pos (pos_of_mem_M hl1) n
    have := kernel_le hm1 hl1
    rw [hm2, hl2] at this
    nlinarith [mul_pos h1 h2]
  calc ∑ i ∈ J, ∑ j ∈ J, ∑ m ∈ (M n).filter (fun m => jf n m = i),
        ∑ l ∈ (M n).filter (fun l => jf n l = j),
          energy m n * energy l n * Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|)
      ≤ ∑ i ∈ J, ∑ j ∈ J, kfun (i - j) * (H i * H j) :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hB i j
    _ ≤ ∑ i ∈ J, ∑ j ∈ J, kfun (i - j) * ((H i ^ 2 + H j ^ 2) / 2) := by
        refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
        exact mul_le_mul_of_nonneg_left (by nlinarith [sq_nonneg (H i - H j)]) (kfun_nonneg _)
    _ = (∑ i ∈ J, ∑ j ∈ J, kfun (i - j) * H i ^ 2) / 2 +
          (∑ i ∈ J, ∑ j ∈ J, kfun (i - j) * H j ^ 2) / 2 := by
        rw [← add_div, ← Finset.sum_add_distrib]
        simp_rw [← Finset.sum_add_distrib]
        rw [Finset.sum_div]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.sum_div]
        refine Finset.sum_congr rfl fun j _ => ?_
        ring
    _ = ∑ i ∈ J, (∑ j ∈ J, kfun (i - j)) * H i ^ 2 := by
        have h2 : ∑ i ∈ J, ∑ j ∈ J, kfun (i - j) * H j ^ 2 =
            ∑ i ∈ J, ∑ j ∈ J, kfun (i - j) * H i ^ 2 := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
          rw [kfun_comm]
        rw [h2]
        simp_rw [← Finset.sum_mul]
        ring
    _ ≤ ∑ i ∈ J, 5 * H i ^ 2 :=
        Finset.sum_le_sum fun i _ =>
          mul_le_mul_of_nonneg_right (kfun_row_le J i) (sq_nonneg _)
    _ = 5 * ∑ i ∈ J, H i ^ 2 := by rw [Finset.mul_sum]

/-! The fair reference -/

/-- The point `2 / (3 * 2^n)` below which the fair cumulative function vanishes. -/
noncomputable def t0 (n : ℕ) : ℝ :=
  2 / (3 * 2 ^ n)

theorem t0_pos (n : ℕ) : 0 < t0 n := by
  unfold t0; positivity

theorem t0_le_one (n : ℕ) : t0 n ≤ 1 := by
  unfold t0
  rw [div_le_one (by positivity)]
  have : (1 : ℝ) ≤ 2 ^ n := one_le_pow₀ (by norm_num)
  linarith

theorem tn_ge {n m : ℕ} (hm : m ∈ M n) : (m : ℝ) / (3 * 2 ^ n) ≤ tn n m := by
  unfold tn
  exact div_le_div_of_nonneg_right (m_le_theta (pos_of_mem_M hm) n) (by positivity)

theorem two_le_of_mem_M {n m : ℕ} (hm : m ∈ M n) : (2 : ℝ) ≤ m := by
  obtain ⟨k, _, rfl⟩ := mem_M.mp hm
  push_cast
  have : (0 : ℝ) ≤ k := Nat.cast_nonneg k
  linarith

theorem sigma_cdf_nonneg (n : ℕ) (t : ℝ) :
    0 ≤ stepFn (M n) (tn n) (fun _ => (1 / 2 : ℝ) ^ n) t := by
  unfold stepFn
  refine Finset.sum_nonneg fun i _ => ?_
  split_ifs <;> positivity

theorem sigma_cdf_zero {n : ℕ} {t : ℝ} (ht : t < t0 n) :
    stepFn (M n) (tn n) (fun _ => (1 / 2 : ℝ) ^ n) t = 0 := by
  unfold stepFn
  refine Finset.sum_eq_zero fun m hm => ?_
  rw [ite_eq_right]
  have h1 := tn_ge hm
  have h2 := two_le_of_mem_M hm
  have h3 : t0 n ≤ (m : ℝ) / (3 * 2 ^ n) := by
    unfold t0
    exact div_le_div_of_nonneg_right h2 (by positivity)
  intro h
  linarith

theorem sigma_cdf_le {n : ℕ} {t : ℝ} (ht : t0 n ≤ t) :
    stepFn (M n) (tn n) (fun _ => (1 / 2 : ℝ) ^ n) t ≤ 3 / 2 * t := by
  set X : ℝ := 3 * 2 ^ n * t with hX
  have hX2 : 2 ≤ X := by
    have : t0 n * (3 * 2 ^ n) = 2 := by unfold t0; field_simp
    nlinarith [show (0 : ℝ) < 3 * 2 ^ n by positivity]
  have hsum : stepFn (M n) (tn n) (fun _ => (1 / 2 : ℝ) ^ n) t =
      (1 / 2 : ℝ) ^ n * (((M n).filter (fun m => tn n m ≤ t)).card : ℝ) := by
    unfold stepFn
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, mul_comm]
  have hcard : (((M n).filter (fun m => tn n m ≤ t)).card : ℝ) ≤ (X - 2) / 3 + 1 := by
    have hsub : (M n).filter (fun m => tn n m ≤ t) ⊆
        (Finset.range (⌊(X - 2) / 3⌋₊ + 1)).image (fun k => 3 * k + 2) := by
      intro m hm
      obtain ⟨hm1, hm2⟩ := Finset.mem_filter.mp hm
      obtain ⟨k, _, rfl⟩ := mem_M.mp hm1
      refine Finset.mem_image.mpr ⟨k, ?_, rfl⟩
      rw [Finset.mem_range, Nat.lt_succ_iff]
      apply Nat.le_floor
      have h1 := tn_ge hm1
      have h2 : ((3 * k + 2 : ℕ) : ℝ) / (3 * 2 ^ n) ≤ t := le_trans h1 hm2
      rw [div_le_iff₀ (by positivity)] at h2
      push_cast at h2
      rw [le_div_iff₀ (by norm_num)]
      linarith
    have h1 := Finset.card_le_card hsub
    rw [Finset.card_image_of_injective _ (by intro a b h; simp only at h; omega),
      Finset.card_range] at h1
    have h2 : (⌊(X - 2) / 3⌋₊ : ℝ) ≤ (X - 2) / 3 := Nat.floor_le (by linarith)
    have h3 : (((M n).filter (fun m => tn n m ≤ t)).card : ℝ) ≤ ⌊(X - 2) / 3⌋₊ + 1 := by
      exact_mod_cast h1
    linarith
  rw [hsum]
  have hc : (0 : ℝ) < (1 / 2 : ℝ) ^ n := by positivity
  have h4 : (1 / 2 : ℝ) ^ n * ((X - 2) / 3 + 1) ≤ 3 / 2 * t := by
    have e : (1 / 2 : ℝ) ^ n * X = 3 * t := by
      rw [hX, one_div, inv_pow]; field_simp
    have e2 : (1 / 2 : ℝ) ^ n * 2 ≤ 3 * t := by
      have h6 : 3 * t0 n = 2 * (1 / 2 : ℝ) ^ n := by
        unfold t0; rw [one_div, inv_pow]; field_simp
      linarith
    have e3 : (1 / 2 : ℝ) ^ n * ((X - 2) / 3 + 1) = (1 / 2 : ℝ) ^ n * X / 3 +
        (1 / 2 : ℝ) ^ n / 3 := by ring
    rw [e3, e]
    linarith
  calc (1 / 2 : ℝ) ^ n * (((M n).filter (fun m => tn n m ≤ t)).card : ℝ)
      ≤ (1 / 2 : ℝ) ^ n * ((X - 2) / 3 + 1) := mul_le_mul_of_nonneg_left hcard hc.le
    _ ≤ 3 / 2 * t := h4

theorem fair_pointwise {n : ℕ} {t : ℝ} :
    (kappa ^ n * stepFn (M n) (tn n) (fun _ => (1 / 2 : ℝ) ^ n) t) ^ 2 / t ^ 3 ≤
      9 / 4 * kappa ^ (2 * n) * (if t0 n ≤ t then t⁻¹ else 0) := by
  have hk : 0 ≤ kappa := by unfold kappa; positivity
  by_cases ht : t0 n ≤ t
  · have htpos : 0 < t := lt_of_lt_of_le (t0_pos n) ht
    rw [ite_eq_left ht]
    have h1 := sigma_cdf_le ht
    have h0 := sigma_cdf_nonneg n t
    set F := stepFn (M n) (tn n) (fun _ => (1 / 2 : ℝ) ^ n) t
    rw [div_le_iff₀ (by positivity), mul_pow, ← pow_mul]
    have : F ^ 2 ≤ (3 / 2 * t) ^ 2 := pow_le_pow_left₀ h0 h1 2
    have hk2 : 0 ≤ kappa ^ (n * 2) := by positivity
    calc kappa ^ (n * 2) * F ^ 2 ≤ kappa ^ (n * 2) * (3 / 2 * t) ^ 2 :=
          mul_le_mul_of_nonneg_left this hk2
      _ = 9 / 4 * kappa ^ (2 * n) * t⁻¹ * t ^ 3 := by
          rw [mul_comm n 2]; field_simp; ring
  · rw [ite_eq_right ht, sigma_cdf_zero (not_le.mp ht)]
    simp

theorem fair_integral_le {n : ℕ} (hn : 1 ≤ n) :
    ∫ t in (0 : ℝ)..1, (kappa ^ n * cdf (sigma0 n) t) ^ 2 / t ^ 3 ≤ fairBound n := by
  have hrange : ∀ m ∈ M n, 0 < tn n m ∧ tn n m ≤ 1 := fun m hm =>
    ⟨(tn_mem hm).1, (tn_mem hm).2.le⟩
  have hfun : (fun t => (kappa ^ n * cdf (sigma0 n) t) ^ 2 / t ^ 3) =
      fun t => stepFn (M n) (tn n) (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n) t *
        stepFn (M n) (tn n) (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n) t / t ^ 3 := by
    funext t
    rw [cdf_sigma0, stepFn_const_mul (c := fun _ => (1 / 2 : ℝ) ^ n), sq]
  have hint := (step_product (M n) (tn n) hrange (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n)
    (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n)).1
  rw [← hfun] at hint
  have ht0 := t0_pos n
  have hcont : ContinuousOn (fun t : ℝ => t⁻¹) (Set.Icc (t0 n) 1) :=
    ContinuousOn.inv₀ continuousOn_id (fun t ht => ne_of_gt (lt_of_lt_of_le ht0 ht.1))
  have hg : IntervalIntegrable
      (fun t : ℝ => 9 / 4 * kappa ^ (2 * n) * (if t0 n ≤ t then t⁻¹ else 0)) volume 0 1 := by
    refine IntervalIntegrable.const_mul ?_ _
    rw [intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one]
    exact integrableOn_cut hcont
  refine (intervalIntegral.integral_mono_on zero_le_one hint hg
    (fun t _ => by rw [cdf_sigma0]; exact fair_pointwise)).trans (le_of_eq ?_)
  rw [intervalIntegral.integral_const_mul, integral_cut ht0 (t0_le_one n) hcont,
    integral_inv_of_pos ht0 one_pos]
  unfold fairBound
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  congr 2
  unfold t0
  rw [Nat.add_sub_cancel, pow_succ]
  field_simp

/-! The limit of the fair bound -/

theorem kappa_nonneg : 0 ≤ kappa := by
  unfold kappa; positivity

theorem kappa_lt_one : kappa < 1 := by
  have hb4 : ((2 : ℝ) ^ ((1 : ℝ) / 4)) ^ 4 = 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]; norm_num
  have ha4 : ((3 : ℝ) ^ ((1 : ℝ) / 4)) ^ 4 = 3 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]; norm_num
  have hb : (1.18 : ℝ) < (2 : ℝ) ^ ((1 : ℝ) / 4) :=
    lt_of_pow_lt_pow_left₀ 4 (by positivity) (by rw [hb4]; norm_num)
  have ha : (3 : ℝ) ^ ((1 : ℝ) / 4) < 1.36 :=
    lt_of_pow_lt_pow_left₀ 4 (by norm_num) (by rw [ha4]; norm_num)
  unfold kappa
  rw [Real.rpow_neg (by norm_num)]
  have hbpos : (0 : ℝ) < (2 : ℝ) ^ ((1 : ℝ) / 4) := by positivity
  have : ((2 : ℝ) ^ ((1 : ℝ) / 4))⁻¹ * (1 + (3 : ℝ) ^ ((1 : ℝ) / 4)) / 2 =
      (1 + (3 : ℝ) ^ ((1 : ℝ) / 4)) / (2 * (2 : ℝ) ^ ((1 : ℝ) / 4)) := by
    field_simp
  rw [this, div_lt_one (by positivity)]
  linarith

theorem log_fair_le (n : ℕ) : Real.log (3 * 2 ^ (n - 1)) ≤ n + 2 := by
  rw [Real.log_mul (by norm_num) (by positivity), Real.log_pow]
  have h3 : Real.log 3 ≤ 2 := by
    have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 3 by norm_num); linarith
  have h2 : Real.log 2 ≤ 1 := by
    have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 2 by norm_num); linarith
  have h2' : 0 ≤ Real.log 2 := Real.log_nonneg (by norm_num)
  have hn : ((n - 1 : ℕ) : ℝ) ≤ n := by exact_mod_cast Nat.sub_le n 1
  have : ((n - 1 : ℕ) : ℝ) * Real.log 2 ≤ n * 1 :=
    mul_le_mul hn h2 h2' (Nat.cast_nonneg n)
  linarith

theorem fairBound_nonneg (n : ℕ) : 0 ≤ fairBound n := by
  unfold fairBound
  have : 0 ≤ Real.log (3 * 2 ^ (n - 1)) := by
    apply Real.log_nonneg
    have : (1 : ℝ) ≤ 2 ^ (n - 1) := one_le_pow₀ (by norm_num)
    linarith
  have := kappa_nonneg
  positivity

theorem fairBound_tendsto : Tendsto fairBound atTop (𝓝 0) := by
  have hr0 : 0 ≤ kappa ^ 2 := by have := kappa_nonneg; positivity
  have hr1 : kappa ^ 2 < 1 := by
    have := kappa_nonneg; have := kappa_lt_one; nlinarith
  have h1 := tendsto_self_mul_const_pow_of_lt_one hr0 hr1
  have h2 := tendsto_pow_atTop_nhds_zero_of_lt_one hr0 hr1
  have h3 : Tendsto (fun n : ℕ => 9 / 4 * ((n : ℝ) * (kappa ^ 2) ^ n + 2 * (kappa ^ 2) ^ n))
      atTop (𝓝 0) := by
    have := (h1.add (h2.const_mul 2)).const_mul (9 / 4)
    simpa using this
  refine squeeze_zero fairBound_nonneg (fun n => ?_) h3
  unfold fairBound
  rw [pow_mul]
  have hk : 0 ≤ (kappa ^ 2) ^ n := by have := kappa_nonneg; positivity
  have := log_fair_le n
  nlinarith [mul_le_mul_of_nonneg_left this hk]

/-! The weighted norm comparison -/

theorem gram_abs {A B C : ℝ} (h : ∀ s u : ℝ, 0 ≤ s ^ 2 * A + 2 * s * u * B + u ^ 2 * C) :
    |Real.sqrt A - Real.sqrt (A - 2 * B + C)| ≤ Real.sqrt C := by
  have hA : 0 ≤ A := by simpa using h 1 0
  have hC : 0 ≤ C := by simpa using h 0 1
  have hE : 0 ≤ A - 2 * B + C := by have := h 1 (-1); nlinarith
  have cs1 : B ^ 2 ≤ A * C := by
    have := discrim_le_zero (a := A) (b := 2 * B) (c := C)
      (fun x => by have := h x 1; nlinarith)
    unfold discrim at this; nlinarith
  have cs2 : (B - C) ^ 2 ≤ (A - 2 * B + C) * C := by
    have := discrim_le_zero (a := A - 2 * B + C) (b := 2 * (B - C)) (c := C)
      (fun x => by have := h x (1 - x); nlinarith)
    unfold discrim at this; nlinarith
  have hB1 : |B| ≤ Real.sqrt A * Real.sqrt C := by
    have := Real.abs_le_sqrt cs1
    rwa [Real.sqrt_mul hA] at this
  have hB2 : |B - C| ≤ Real.sqrt (A - 2 * B + C) * Real.sqrt C := by
    have := Real.abs_le_sqrt cs2
    rwa [Real.sqrt_mul hE] at this
  have sA := Real.sq_sqrt hA
  have sC := Real.sq_sqrt hC
  have sE := Real.sq_sqrt hE
  have p1 : Real.sqrt A ≤ Real.sqrt (A - 2 * B + C) + Real.sqrt C := by
    refine Real.sqrt_le_iff.mpr ⟨by positivity, ?_⟩
    rw [add_sq, sE, sC]
    have := (le_abs_self (B - C)).trans hB2
    linarith
  have p2 : Real.sqrt (A - 2 * B + C) ≤ Real.sqrt A + Real.sqrt C := by
    refine Real.sqrt_le_iff.mpr ⟨by positivity, ?_⟩
    rw [add_sq, sA, sC]
    have := (neg_le_abs B).trans hB1
    linarith
  rw [abs_sub_le_iff]
  constructor <;> linarith

theorem integral_quad {f g : ℝ → ℝ}
    (hff : IntervalIntegrable (fun t => f t * f t / t ^ 3) volume 0 1)
    (hfg : IntervalIntegrable (fun t => f t * g t / t ^ 3) volume 0 1)
    (hgg : IntervalIntegrable (fun t => g t * g t / t ^ 3) volume 0 1) (s u : ℝ) :
    ∫ t in (0 : ℝ)..1, (s * f t + u * g t) * (s * f t + u * g t) / t ^ 3 =
      s ^ 2 * (∫ t in (0 : ℝ)..1, f t * f t / t ^ 3) +
        2 * s * u * (∫ t in (0 : ℝ)..1, f t * g t / t ^ 3) +
        u ^ 2 * (∫ t in (0 : ℝ)..1, g t * g t / t ^ 3) := by
  have e : (fun t => (s * f t + u * g t) * (s * f t + u * g t) / t ^ 3) =
      fun t => s ^ 2 * (f t * f t / t ^ 3) + 2 * s * u * (f t * g t / t ^ 3) +
        u ^ 2 * (g t * g t / t ^ 3) := by
    funext t; ring
  rw [e, intervalIntegral.integral_add ((hff.const_mul _).add (hfg.const_mul _))
      (hgg.const_mul _),
    intervalIntegral.integral_add (hff.const_mul _) (hfg.const_mul _),
    intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul]

theorem integral_quad_nonneg (f g : ℝ → ℝ) (s u : ℝ) :
    0 ≤ ∫ t in (0 : ℝ)..1, (s * f t + u * g t) * (s * f t + u * g t) / t ^ 3 := by
  refine intervalIntegral.integral_nonneg zero_le_one fun t ht => ?_
  exact div_nonneg (mul_self_nonneg _) (pow_nonneg ht.1 3)

theorem abs_sqrt_integral {f g : ℝ → ℝ}
    (hff : IntervalIntegrable (fun t => f t * f t / t ^ 3) volume 0 1)
    (hfg : IntervalIntegrable (fun t => f t * g t / t ^ 3) volume 0 1)
    (hgg : IntervalIntegrable (fun t => g t * g t / t ^ 3) volume 0 1) :
    |Real.sqrt (∫ t in (0 : ℝ)..1, f t * f t / t ^ 3) -
        Real.sqrt (∫ t in (0 : ℝ)..1,
          (1 * f t + (-1) * g t) * (1 * f t + (-1) * g t) / t ^ 3)| ≤
      Real.sqrt (∫ t in (0 : ℝ)..1, g t * g t / t ^ 3) := by
  have hq := integral_quad hff hfg hgg
  have hpsd : ∀ s u : ℝ, 0 ≤ s ^ 2 * (∫ t in (0 : ℝ)..1, f t * f t / t ^ 3) +
      2 * s * u * (∫ t in (0 : ℝ)..1, f t * g t / t ^ 3) +
      u ^ 2 * (∫ t in (0 : ℝ)..1, g t * g t / t ^ 3) := by
    intro s u
    rw [← hq s u]
    exact integral_quad_nonneg f g s u
  have h1 : (∫ t in (0 : ℝ)..1, (1 * f t + (-1) * g t) * (1 * f t + (-1) * g t) / t ^ 3) =
      (∫ t in (0 : ℝ)..1, f t * f t / t ^ 3) - 2 * (∫ t in (0 : ℝ)..1, f t * g t / t ^ 3) +
        (∫ t in (0 : ℝ)..1, g t * g t / t ^ 3) := by
    rw [hq 1 (-1)]; ring
  rw [h1]
  exact gram_abs hpsd

theorem norm_comparison {n : ℕ} (hn : 1 ≤ n) :
    |Real.sqrt (E n) - Real.sqrt (diffNormSq n)| ≤ Real.sqrt (fairBound n) := by
  have hrange : ∀ m ∈ M n, 0 < tn n m ∧ tn n m ≤ 1 := fun m hm =>
    ⟨(tn_mem hm).1, (tn_mem hm).2.le⟩
  have hff := (step_product (M n) (tn n) hrange (fun m => kappa ^ n * muWt n m)
    (fun m => kappa ^ n * muWt n m)).1
  have hfg := (step_product (M n) (tn n) hrange (fun m => kappa ^ n * muWt n m)
    (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n)).1
  have hgg := (step_product (M n) (tn n) hrange (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n)
    (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n)).1
  have key := abs_sqrt_integral hff hfg hgg
  have hE : E n = ∫ t in (0 : ℝ)..1,
      stepFn (M n) (tn n) (fun m => kappa ^ n * muWt n m) t *
        stepFn (M n) (tn n) (fun m => kappa ^ n * muWt n m) t / t ^ 3 := by
    unfold E
    rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr fun t _ => ?_
    rw [cdf_muMeasure, stepFn_const_mul (c := muWt n)]
    rw [two_mul, pow_add]; ring
  have hD : diffNormSq n = ∫ t in (0 : ℝ)..1,
      (1 * stepFn (M n) (tn n) (fun m => kappa ^ n * muWt n m) t +
        (-1) * stepFn (M n) (tn n) (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n) t) *
      (1 * stepFn (M n) (tn n) (fun m => kappa ^ n * muWt n m) t +
        (-1) * stepFn (M n) (tn n) (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n) t) / t ^ 3 := by
    unfold diffNormSq
    refine intervalIntegral.integral_congr fun t _ => ?_
    rw [cdf_muMeasure, cdf_sigma0, stepFn_const_mul (c := muWt n),
      stepFn_const_mul (c := fun _ => (1 / 2 : ℝ) ^ n)]
    ring
  have hCle : (∫ t in (0 : ℝ)..1,
      stepFn (M n) (tn n) (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n) t *
        stepFn (M n) (tn n) (fun _ => kappa ^ n * (1 / 2 : ℝ) ^ n) t / t ^ 3) ≤ fairBound n := by
    refine le_trans (le_of_eq ?_) (fair_integral_le hn)
    refine intervalIntegral.integral_congr fun t _ => ?_
    rw [cdf_sigma0, stepFn_const_mul (c := fun _ => (1 / 2 : ℝ) ^ n)]
    ring
  rw [hE, hD]
  exact key.trans (Real.sqrt_le_sqrt hCle)

theorem norm_tendsto :
    Tendsto (fun n => |Real.sqrt (E n) - Real.sqrt (diffNormSq n)|) atTop (𝓝 0) := by
  have h : Tendsto (fun n => Real.sqrt (fairBound n)) atTop (𝓝 0) := by
    have := (Real.continuous_sqrt.tendsto 0).comp fairBound_tendsto
    rw [Real.sqrt_zero] at this
    exact this
  refine squeeze_zero' (Filter.Eventually.of_forall fun n => abs_nonneg _) ?_ h
  filter_upwards [Filter.eventually_ge_atTop 1] with n hn
  exact norm_comparison hn

/-- Claim L10429. -/
theorem claim : statement := by
  refine ⟨fun n => ⟨fun m hm => tn_mem hm, E_eq n, D_eq n,
    fun m hm => ⟨energy_sq_le_D hm, D_le_S_sq n⟩, ⟨band_lower n, band_upper n⟩,
    fun hn => fair_integral_le hn⟩, fairBound_tendsto, norm_tendsto⟩

end Collatz.L10429
