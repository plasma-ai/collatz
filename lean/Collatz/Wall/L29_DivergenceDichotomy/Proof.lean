/-
Collatz/Wall/L29_DivergenceDichotomy/Proof.lean -- proof of claim L29.

Wiki claim: wiki/theory/wall/foundations/L29_divergence_dichotomy (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* 2-adic arithmetic: divisibility by `2` is the norm bound `‖x‖ < 1`
  (`two_dvd_iff_norm_lt_one`), divisibility of a natural by `2^j` is the
  norm bound `(1/2)^j` (`norm_natCast_le_iff`), and `3` is a unit
  (`exists_inv_three`, `norm_three`).
* Conventions: `charterC` agrees with `collatzC` on the naturals
  (`charterC_natCast`); on a common parity class it at most doubles
  distances (`norm_charterC_sub_le`), hence is continuous; the even class
  is the clopen ball `‖x‖ < 1` (`isClopen_evens`).
* (i) by integer pigeonhole: a repeated value forces eventual periodicity
  (`periodic_of_eq`), eventual periodicity bounds the orbit
  (`bounded_of_periodic`), a bounded orbit repeats a value
  (`periodic_of_bounded`), and an unbounded orbit visits each bounded
  range finitely often, so it tends to infinity (`tendsto_of_unbounded`)
  and is injective (`injective_of_unbounded`).
* (ii) by compactness of `Z_2` and continuity of `C`: `C` maps each tail
  onto the next (`image_tailSet`), so the closure image lands in the
  closure (`image_closureK_subset`).
* (iii): `Lambda` is a decreasing intersection of nonempty compact sets
  (`omegaSet_nonempty`); forward invariance from the tail images
  (`image_omegaSet_subset`); the reverse inclusion is the compactness
  pull-back: the closed sets `cl(tail m) ∩ C⁻¹{y}` are nonempty because
  `C` maps the compact `cl(tail m)` onto a closed set containing
  `tail (m+1)` (`closure_tail_succ_subset`), and their intersection gives
  a preimage in `Lambda` (`omegaSet_subset_image`). The decomposition
  `K = O ∪ Lambda` splits off the finite head of the orbit
  (`closureK_eq`); for an injective orbit `Lambda` is the derived set of
  `O` (`omegaSet_eq_accPt`). An eventually periodic orbit has every tail
  past the preperiod equal to the finite cycle (`tailSet_eq_cycle`), so
  `Lambda` is the cycle and the finite value set has no accumulation
  point (`not_accPt_of_finite`).
* (iv): `0 ∈ Lambda` reads as unbounded valuations by the index-escape
  lemma `escape`; the most-recent-odd bookkeeping `orbit_trace` (every
  term times a power of 2 is `n_0` or `3u + 1` for an earlier odd term
  `u`) bounds every valuation by `v_2(n_0)` or some `v_2(3u + 1)`; the
  congruence bridge `norm_natCast_sub_eq` gives
  `‖u - x‖ = ‖3u + 1‖` for the root `x` of `3x + 1 = 0`, so accumulation
  of the odd terms at `x` is unbounded `v_2(3u + 1)`, and the index escape
  puts `x` in `Lambda`.
-/
import Collatz.Wall.L29_DivergenceDichotomy.Statement

namespace Collatz.L29

open Filter Topology

/-! ### 2-adic arithmetic -/

theorem two_dvd_iff_norm_lt_one (x : ℤ_[2]) : (2 : ℤ_[2]) ∣ x ↔ ‖x‖ < 1 := by
  rw [PadicInt.norm_lt_one_iff_dvd]
  norm_num

theorem two_pow_dvd_iff_norm_le (x : ℤ_[2]) (k : ℕ) :
    (2 : ℤ_[2]) ^ k ∣ x ↔ ‖x‖ ≤ (1 / 2 : ℝ) ^ k := by
  have h := PadicInt.norm_le_pow_iff_mem_span_pow (p := 2) x k
  rw [Ideal.mem_span_singleton] at h
  simp only [Nat.cast_ofNat, zpow_neg, zpow_natCast] at h
  rw [one_div, inv_pow]
  exact h.symm

theorem norm_natCast_le_iff (a j : ℕ) :
    ‖(a : ℤ_[2])‖ ≤ (1 / 2 : ℝ) ^ j ↔ 2 ^ j ∣ a := by
  have h := PadicInt.norm_int_le_pow_iff_dvd (p := 2) (k := (a : ℤ)) (n := j)
  simp only [Int.cast_natCast, Nat.cast_ofNat, zpow_neg, zpow_natCast] at h
  rw [one_div, inv_pow, h]
  exact_mod_cast Int.natCast_dvd_natCast

theorem not_two_dvd_one : ¬ (2 : ℤ_[2]) ∣ 1 := by
  rw [two_dvd_iff_norm_lt_one, norm_one]
  exact lt_irrefl 1

theorem two_dvd_iff_of_two_dvd_sub {x y : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ x - y) :
    (2 : ℤ_[2]) ∣ x ↔ (2 : ℤ_[2]) ∣ y := by
  constructor
  · intro hx
    have := dvd_sub hx h
    simpa using this
  · intro hy
    have := dvd_add h hy
    simpa using this

theorem exists_inv_three : ∃ u : ℤ_[2], 3 * u = 1 := by
  have h3 : ‖((3 : ℕ) : ℤ_[2])‖ = 1 :=
    PadicInt.norm_natCast_eq_one_iff.mpr (by norm_num)
  have hu : IsUnit (3 : ℤ_[2]) := PadicInt.isUnit_iff.mpr (by simpa using h3)
  exact hu.exists_right_inv

theorem norm_two : ‖(2 : ℤ_[2])‖ = 1 / 2 := by
  have := PadicInt.norm_p (p := 2)
  simpa using this

theorem norm_three : ‖(3 : ℤ_[2])‖ = 1 := by
  have h3 : ‖((3 : ℕ) : ℤ_[2])‖ = 1 :=
    PadicInt.norm_natCast_eq_one_iff.mpr (by norm_num)
  simpa using h3

theorem three_ne_zero' : (3 : ℤ_[2]) ≠ 0 := by
  intro h
  have := norm_three
  rw [h, norm_zero] at this
  exact zero_ne_one this

/-! ### Halving and the charter map -/

theorem two_mul_half {y : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ y) : 2 * half y = y := by
  unfold half
  simp only [h, ↓reduceDIte]
  exact (Classical.choose_spec h).symm

theorem half_two_mul (c : ℤ_[2]) : half (2 * c) = c :=
  mul_left_cancel₀ two_ne_zero (two_mul_half (dvd_mul_right 2 c))

theorem charterC_of_even {x : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ x) : charterC x = half x := by
  unfold charterC
  simp only [h, ↓reduceIte]

theorem charterC_of_odd {x : ℤ_[2]} (h : ¬ (2 : ℤ_[2]) ∣ x) : charterC x = 3 * x + 1 := by
  unfold charterC
  simp only [h, ↓reduceIte]

/-! ### Conventions: extension of the integer map, clopen branches, continuity -/

theorem charterC_natCast (n : ℕ) : charterC (n : ℤ_[2]) = ((collatzC n : ℕ) : ℤ_[2]) := by
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
  · have hd : (2 : ℤ_[2]) ∣ ((2 * m : ℕ) : ℤ_[2]) := ⟨m, by push_cast; ring⟩
    rw [charterC_of_even hd, collatzC_of_even (by omega)]
    have : ((2 * m : ℕ) : ℤ_[2]) = 2 * (m : ℤ_[2]) := by push_cast; ring
    rw [this, half_two_mul]
    congr 1
    omega
  · have hd : ¬ (2 : ℤ_[2]) ∣ ((2 * m + 1 : ℕ) : ℤ_[2]) := by
      intro h
      apply not_two_dvd_one
      have h2 : (2 : ℤ_[2]) ∣ ((2 * m + 1 : ℕ) : ℤ_[2]) - 2 * m := dvd_sub h (dvd_mul_right 2 _)
      have he : ((2 * m + 1 : ℕ) : ℤ_[2]) - 2 * m = 1 := by push_cast; ring
      rwa [he] at h2
    rw [charterC_of_odd hd, collatzC_of_odd (by omega)]
    push_cast
    ring

/-- On a common parity class the charter map at most doubles distances. -/
theorem norm_charterC_sub_le {x y : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ x - y) :
    ‖charterC x - charterC y‖ ≤ 2 * ‖x - y‖ := by
  by_cases hx : (2 : ℤ_[2]) ∣ x
  · have hy : (2 : ℤ_[2]) ∣ y := (two_dvd_iff_of_two_dvd_sub h).mp hx
    rw [charterC_of_even hx, charterC_of_even hy]
    have he : x - y = 2 * (half x - half y) := by
      rw [mul_sub, two_mul_half hx, two_mul_half hy]
    rw [he, norm_mul, norm_two]
    linarith
  · have hy : ¬ (2 : ℤ_[2]) ∣ y := fun hy => hx ((two_dvd_iff_of_two_dvd_sub h).mpr hy)
    rw [charterC_of_odd hx, charterC_of_odd hy]
    have he : 3 * x + 1 - (3 * y + 1) = 3 * (x - y) := by ring
    rw [he, norm_mul, norm_three]
    linarith [norm_nonneg (x - y)]

theorem continuous_charterC : Continuous charterC := by
  rw [Metric.continuous_iff]
  intro b ε hε
  refine ⟨min 1 (ε / 2), lt_min one_pos (half_pos hε), fun a ha => ?_⟩
  rw [dist_eq_norm] at ha ⊢
  have h1 : ‖a - b‖ < 1 := lt_of_lt_of_le ha (min_le_left _ _)
  have h2 : ‖a - b‖ < ε / 2 := lt_of_lt_of_le ha (min_le_right _ _)
  have := norm_charterC_sub_le ((two_dvd_iff_norm_lt_one (a - b)).mpr h1)
  linarith

theorem isClopen_evens : IsClopen {x : ℤ_[2] | (2 : ℤ_[2]) ∣ x} := by
  constructor
  · have : {x : ℤ_[2] | (2 : ℤ_[2]) ∣ x} = {x | ‖x‖ ≤ (1 / 2 : ℝ) ^ 1} := by
      ext x
      have := two_pow_dvd_iff_norm_le x 1
      simp only [pow_one] at this
      simp [this]
    rw [this]
    exact isClosed_le continuous_norm continuous_const
  · have : {x : ℤ_[2] | (2 : ℤ_[2]) ∣ x} = {x | ‖x‖ < 1} := by
      ext x
      simp [two_dvd_iff_norm_lt_one]
    rw [this]
    exact isOpen_lt continuous_norm continuous_const

theorem conventions_holds : conventions :=
  ⟨charterC_natCast, isClopen_evens, continuous_charterC⟩

/-! ### Orbit basics -/

theorem orbit_zero (n₀ : ℕ) : orbit n₀ 0 = n₀ := rfl

theorem orbit_succ (n₀ k : ℕ) : orbit n₀ (k + 1) = collatzC (orbit n₀ k) := by
  unfold orbit
  rw [Function.iterate_succ_apply']

theorem orbit_add (n₀ t k : ℕ) : orbit n₀ (t + k) = collatzC^[t] (orbit n₀ k) := by
  unfold orbit
  rw [Function.iterate_add_apply]

theorem collatzC_pos {n : ℕ} (h : 0 < n) : 0 < collatzC n := by
  rcases Nat.mod_two_eq_zero_or_one n with h2 | h2
  · rw [collatzC_of_even h2]
    omega
  · rw [collatzC_of_odd h2]
    omega

theorem orbit_pos {n₀ : ℕ} (h : 0 < n₀) (k : ℕ) : 0 < orbit n₀ k := by
  induction k with
  | zero => exact h
  | succ k ih => rw [orbit_succ]; exact collatzC_pos ih

theorem charterC_orbitPt (n₀ k : ℕ) : charterC (orbitPt n₀ k) = orbitPt n₀ (k + 1) := by
  unfold orbitPt
  rw [charterC_natCast, orbit_succ]

/-! ### (i) Dichotomy -/

theorem periodic_of_eq {n₀ i j : ℕ} (hij : i < j) (h : orbit n₀ i = orbit n₀ j) :
    ∀ k, i ≤ k → orbit n₀ (k + (j - i)) = orbit n₀ k := by
  intro k hk
  obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le hk
  have h1 : i + t + (j - i) = t + j := by omega
  rw [h1, orbit_add, ← h, ← orbit_add]
  congr 1
  omega

theorem bounded_of_periodic {n₀ : ℕ} (h : EventuallyPeriodic n₀) : BoundedOrbit n₀ := by
  obtain ⟨k₀, p, hp, hper⟩ := h
  refine ⟨∑ i ∈ Finset.range (k₀ + p), orbit n₀ i, fun k => ?_⟩
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    by_cases hk : k < k₀ + p
    · exact Finset.single_le_sum (fun i _ => Nat.zero_le _) (Finset.mem_range.mpr hk)
    · have h1 : k = (k - p) + p := by omega
      rw [h1, hper (k - p) (by omega)]
      exact ih (k - p) (by omega)

theorem periodic_of_bounded {n₀ : ℕ} (h : BoundedOrbit n₀) : EventuallyPeriodic n₀ := by
  obtain ⟨B, hB⟩ := h
  obtain ⟨x, -, y, -, hxy, hval⟩ := Set.infinite_univ.exists_ne_map_eq_of_mapsTo
    (f := orbit n₀) (t := Set.Iic B) (fun k _ => hB k) (Set.finite_Iic B)
  rcases lt_or_gt_of_ne hxy with hlt | hlt
  · exact ⟨x, y - x, by omega, periodic_of_eq hlt hval⟩
  · exact ⟨y, x - y, by omega, periodic_of_eq hlt hval.symm⟩

theorem tendsto_of_unbounded {n₀ : ℕ} (h : ¬ BoundedOrbit n₀) :
    Tendsto (orbit n₀) atTop atTop := by
  rw [tendsto_atTop]
  intro b
  rw [← Nat.cofinite_eq_atTop, eventually_cofinite]
  by_contra hinf
  obtain ⟨x, hx, y, hy, hxy, hval⟩ := Set.Infinite.exists_ne_map_eq_of_mapsTo
    (f := orbit n₀) (t := Set.Iio b) hinf (fun k hk => by simpa using hk) (Set.finite_Iio b)
  apply h
  rcases lt_or_gt_of_ne hxy with hlt | hlt
  · exact bounded_of_periodic ⟨x, y - x, by omega, periodic_of_eq hlt hval⟩
  · exact bounded_of_periodic ⟨y, x - y, by omega, periodic_of_eq hlt hval.symm⟩

theorem unbounded_of_tendsto {n₀ : ℕ} (h : Tendsto (orbit n₀) atTop atTop) :
    ¬ BoundedOrbit n₀ := by
  rintro ⟨B, hB⟩
  obtain ⟨k, hk⟩ := (tendsto_atTop.mp h (B + 1)).exists
  have := hB k
  omega

theorem injective_of_unbounded {n₀ : ℕ} (h : ¬ BoundedOrbit n₀) :
    Function.Injective (orbit n₀) := by
  intro x y hval
  by_contra hxy
  apply h
  rcases lt_or_gt_of_ne hxy with hlt | hlt
  · exact bounded_of_periodic ⟨x, y - x, by omega, periodic_of_eq hlt hval⟩
  · exact bounded_of_periodic ⟨y, x - y, by omega, periodic_of_eq hlt hval.symm⟩

theorem dichotomy_holds : dichotomy := fun _ _ =>
  ⟨⟨periodic_of_bounded, bounded_of_periodic⟩,
    ⟨tendsto_of_unbounded, unbounded_of_tendsto⟩, injective_of_unbounded⟩

/-! ### Tails and the closure `K` -/

theorem orbitPt_mem_tailSet {n₀ m k : ℕ} (h : m ≤ k) : orbitPt n₀ k ∈ tailSet n₀ m :=
  ⟨k, h, rfl⟩

theorem tailSet_mono {n₀ m m' : ℕ} (h : m ≤ m') : tailSet n₀ m' ⊆ tailSet n₀ m := by
  rintro _ ⟨k, hk, rfl⟩
  exact ⟨k, le_trans h hk, rfl⟩

theorem tailSet_zero (n₀ : ℕ) : tailSet n₀ 0 = orbitSet n₀ := by
  ext y
  constructor
  · rintro ⟨k, -, rfl⟩
    exact ⟨k, rfl⟩
  · rintro ⟨k, rfl⟩
    exact ⟨k, Nat.zero_le k, rfl⟩

theorem image_tailSet (n₀ m : ℕ) : charterC '' tailSet n₀ m = tailSet n₀ (m + 1) := by
  ext y
  constructor
  · rintro ⟨_, ⟨k, hk, rfl⟩, rfl⟩
    rw [charterC_orbitPt]
    exact ⟨k + 1, by simp only [Set.mem_Ici] at hk ⊢; omega, rfl⟩
  · rintro ⟨k, hk, rfl⟩
    simp only [Set.mem_Ici] at hk
    obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
    exact ⟨orbitPt n₀ k', ⟨k', by simp only [Set.mem_Ici]; omega, rfl⟩, charterC_orbitPt n₀ k'⟩

/-- The value set is a tail plus a finite head. -/
theorem orbitSet_eq_union (n₀ m : ℕ) :
    orbitSet n₀ = tailSet n₀ m ∪ orbitPt n₀ '' Set.Iio m := by
  ext y
  constructor
  · rintro ⟨k, rfl⟩
    by_cases hk : m ≤ k
    · exact Or.inl ⟨k, hk, rfl⟩
    · exact Or.inr ⟨k, by simp only [Set.mem_Iio]; omega, rfl⟩
  · rintro (⟨k, -, rfl⟩ | ⟨k, -, rfl⟩) <;> exact ⟨k, rfl⟩

theorem finite_head (n₀ m : ℕ) : (orbitPt n₀ '' Set.Iio m).Finite :=
  (Set.finite_Iio m).image _

theorem head_subset_orbitSet (n₀ m : ℕ) : orbitPt n₀ '' Set.Iio m ⊆ orbitSet n₀ := by
  rintro _ ⟨k, -, rfl⟩
  exact ⟨k, rfl⟩

theorem closure_tailSet_mono {n₀ m m' : ℕ} (h : m ≤ m') :
    closure (tailSet n₀ m') ⊆ closure (tailSet n₀ m) :=
  closure_mono (tailSet_mono h)

theorem isCompact_closure_tailSet (n₀ m : ℕ) : IsCompact (closure (tailSet n₀ m)) :=
  isClosed_closure.isCompact

theorem image_closure_tailSet_subset (n₀ m : ℕ) :
    charterC '' closure (tailSet n₀ m) ⊆ closure (tailSet n₀ (m + 1)) := by
  rw [← image_tailSet]
  exact image_closure_subset_closure_image continuous_charterC

/-- The compactness pull-back: the closure of the next tail is covered by
the image of the closure of this tail. -/
theorem closure_tail_succ_subset (n₀ m : ℕ) :
    closure (tailSet n₀ (m + 1)) ⊆ charterC '' closure (tailSet n₀ m) := by
  have hcl : IsClosed (charterC '' closure (tailSet n₀ m)) :=
    ((isCompact_closure_tailSet n₀ m).image continuous_charterC).isClosed
  rw [hcl.closure_subset_iff, ← image_tailSet]
  exact Set.image_mono subset_closure

theorem image_closureK_subset (n₀ : ℕ) : charterC '' closureK n₀ ⊆ closureK n₀ := by
  unfold closureK
  rw [← tailSet_zero]
  exact (image_closure_tailSet_subset n₀ 0).trans (closure_tailSet_mono (Nat.zero_le 1))

theorem workingObject_holds : workingObject := by
  intro n₀ hn₀ hdiv
  refine ⟨isClosed_closure.isCompact, image_closureK_subset n₀,
    fun k => subset_closure ⟨k, rfl⟩, fun B => ?_⟩
  have hB : ∃ k, B < orbit n₀ k := by
    by_contra hcon
    exact hdiv ⟨B, fun k => by
      by_contra hk
      exact hcon ⟨k, by omega⟩⟩
  obtain ⟨k, hk⟩ := hB
  exact ⟨orbit n₀ k, by omega, hk, subset_closure ⟨k, rfl⟩⟩

/-! ### (iii) The invariant core -/

theorem omegaSet_subset_closure (n₀ m : ℕ) : omegaSet n₀ ⊆ closure (tailSet n₀ m) :=
  Set.iInter_subset _ m

theorem isClosed_omegaSet (n₀ : ℕ) : IsClosed (omegaSet n₀) :=
  isClosed_iInter fun _ => isClosed_closure

theorem isCompact_omegaSet (n₀ : ℕ) : IsCompact (omegaSet n₀) :=
  (isClosed_omegaSet n₀).isCompact

theorem omegaSet_nonempty (n₀ : ℕ) : (omegaSet n₀).Nonempty :=
  IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed
    (fun m => closure (tailSet n₀ m))
    (fun m => closure_tailSet_mono (Nat.le_succ m))
    (fun m => ⟨orbitPt n₀ m, subset_closure (orbitPt_mem_tailSet le_rfl)⟩)
    (isCompact_closure_tailSet n₀ 0)
    (fun _ => isClosed_closure)

theorem image_omegaSet_subset (n₀ : ℕ) : charterC '' omegaSet n₀ ⊆ omegaSet n₀ := by
  rintro _ ⟨y, hy, rfl⟩
  refine Set.mem_iInter.mpr fun m => ?_
  have h1 : charterC y ∈ closure (tailSet n₀ (m + 1)) :=
    image_closure_tailSet_subset n₀ m ⟨y, omegaSet_subset_closure n₀ m hy, rfl⟩
  exact closure_tailSet_mono (Nat.le_succ m) h1

theorem omegaSet_subset_image (n₀ : ℕ) : omegaSet n₀ ⊆ charterC '' omegaSet n₀ := by
  intro y hy
  have hne := IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed
    (fun m => closure (tailSet n₀ m) ∩ charterC ⁻¹' {y})
    (fun m => Set.inter_subset_inter_left _ (closure_tailSet_mono (Nat.le_succ m)))
    (fun m => by
      obtain ⟨z, hz, hzy⟩ := closure_tail_succ_subset n₀ m (omegaSet_subset_closure n₀ (m + 1) hy)
      exact ⟨z, hz, hzy⟩)
    ((isCompact_closure_tailSet n₀ 0).inter_right
      (isClosed_singleton.preimage continuous_charterC))
    (fun _ => isClosed_closure.inter (isClosed_singleton.preimage continuous_charterC))
  obtain ⟨z, hz⟩ := hne
  rw [Set.mem_iInter] at hz
  refine ⟨z, Set.mem_iInter.mpr fun m => (hz m).1, ?_⟩
  exact (hz 0).2

theorem image_omegaSet (n₀ : ℕ) : charterC '' omegaSet n₀ = omegaSet n₀ :=
  (image_omegaSet_subset n₀).antisymm (omegaSet_subset_image n₀)

/-- The closure is the value set together with the omega-limit set. -/
theorem closureK_eq (n₀ : ℕ) : closureK n₀ = orbitSet n₀ ∪ omegaSet n₀ := by
  apply Set.Subset.antisymm
  · intro y hy
    by_cases hO : y ∈ orbitSet n₀
    · exact Or.inl hO
    · refine Or.inr (Set.mem_iInter.mpr fun m => ?_)
      unfold closureK at hy
      rw [orbitSet_eq_union n₀ m, closure_union, (finite_head n₀ m).isClosed.closure_eq] at hy
      rcases hy with hy | hy
      · exact hy
      · exact absurd (head_subset_orbitSet n₀ m hy) hO
  · rintro y (hy | hy)
    · exact subset_closure hy
    · have := omegaSet_subset_closure n₀ 0 hy
      rwa [tailSet_zero] at this

/-- A finite set has no accumulation points. -/
theorem not_accPt_of_finite {S : Set ℤ_[2]} (hS : S.Finite) (y : ℤ_[2]) :
    ¬ AccPt y (𝓟 S) := by
  intro hacc
  rw [accPt_iff_nhds] at hacc
  have hF : IsClosed (S \ {y}) := (hS.sdiff).isClosed
  have hU : (S \ {y})ᶜ ∈ 𝓝 y :=
    hF.isOpen_compl.mem_nhds (fun h => h.2 rfl)
  obtain ⟨z, ⟨hzU, hzS⟩, hzy⟩ := hacc _ hU
  exact hzU ⟨hzS, hzy⟩

/-- Accumulation points of the value set lie in every tail closure. -/
theorem accPt_subset_omegaSet (n₀ : ℕ) :
    {y | AccPt y (𝓟 (orbitSet n₀))} ⊆ omegaSet n₀ := by
  intro y hacc
  simp only [Set.mem_ofPred_eq] at hacc
  rw [accPt_iff_nhds] at hacc
  refine Set.mem_iInter.mpr fun m => mem_closure_iff_nhds.mpr fun U hU => ?_
  have hF : IsClosed ((orbitPt n₀ '' Set.Iio m) \ {y}) := ((finite_head n₀ m).sdiff).isClosed
  have hV : U ∩ ((orbitPt n₀ '' Set.Iio m) \ {y})ᶜ ∈ 𝓝 y :=
    Filter.inter_mem hU (hF.isOpen_compl.mem_nhds (fun h => h.2 rfl))
  obtain ⟨z, ⟨⟨hzU, hzF⟩, hzO⟩, hzy⟩ := hacc _ hV
  rw [orbitSet_eq_union n₀ m] at hzO
  rcases hzO with hz | hz
  · exact ⟨z, hzU, hz⟩
  · exact absurd ⟨hz, hzy⟩ hzF

/-- For an injective orbit, the omega-limit set is the set of accumulation
points of the value set. -/
theorem omegaSet_eq_accPt {n₀ : ℕ} (hinj : Function.Injective (orbitPt n₀)) :
    omegaSet n₀ = {y | AccPt y (𝓟 (orbitSet n₀))} := by
  apply Set.Subset.antisymm _ (accPt_subset_omegaSet n₀)
  intro y hy
  simp only [Set.mem_ofPred_eq]
  rw [accPt_iff_nhds]
  intro U hU
  -- a tail avoiding `y`
  have hm : ∃ m, ∀ k, m ≤ k → orbitPt n₀ k ≠ y := by
    by_cases hex : ∃ k₁, orbitPt n₀ k₁ = y
    · obtain ⟨k₁, hk₁⟩ := hex
      refine ⟨k₁ + 1, fun k hk hky => ?_⟩
      have := hinj (hky.trans hk₁.symm)
      omega
    · push Not at hex
      exact ⟨0, fun k _ => hex k⟩
  obtain ⟨m, hm⟩ := hm
  obtain ⟨z, hzU, ⟨k, hk, rfl⟩⟩ :=
    mem_closure_iff_nhds.mp (omegaSet_subset_closure n₀ m hy) U hU
  exact ⟨orbitPt n₀ k, ⟨hzU, ⟨k, rfl⟩⟩, hm k hk⟩

theorem orbitPt_injective {n₀ : ℕ} (h : ¬ BoundedOrbit n₀) :
    Function.Injective (orbitPt n₀) :=
  Nat.cast_injective.comp (injective_of_unbounded h)

theorem invariantCore_holds : invariantCore := fun n₀ _ hdiv =>
  ⟨omegaSet_eq_accPt (orbitPt_injective hdiv), omegaSet_nonempty n₀, isCompact_omegaSet n₀,
    image_omegaSet n₀, closureK_eq n₀⟩

/-! ### (iii) contrast: eventually periodic orbits -/

theorem orbit_add_mul {n₀ k₀ p : ℕ} (hper : ∀ k, k₀ ≤ k → orbit n₀ (k + p) = orbit n₀ k)
    {k : ℕ} (hk : k₀ ≤ k) (N : ℕ) : orbit n₀ (k + N * p) = orbit n₀ k := by
  induction N with
  | zero => simp
  | succ N ih =>
    have h1 : k + (N + 1) * p = (k + N * p) + p := by ring
    rw [h1, hper _ (by omega), ih]

theorem orbit_mod {n₀ k₀ p : ℕ} (hp : 0 < p)
    (hper : ∀ k, k₀ ≤ k → orbit n₀ (k + p) = orbit n₀ k) (t : ℕ) :
    orbit n₀ (k₀ + t) = orbit n₀ (k₀ + t % p) := by
  induction t using Nat.strong_induction_on with
  | _ t ih =>
    by_cases ht : t < p
    · rw [Nat.mod_eq_of_lt ht]
    · have h1 : k₀ + t = (k₀ + (t - p)) + p := by omega
      rw [h1, hper _ (by omega), ih (t - p) (by omega), ← Nat.mod_eq_sub_mod (by omega : t ≥ p)]

theorem tailSet_eq_cycle {n₀ k₀ p : ℕ} (hp : 0 < p)
    (hper : ∀ k, k₀ ≤ k → orbit n₀ (k + p) = orbit n₀ k) {m : ℕ} (hm : k₀ ≤ m) :
    tailSet n₀ m = orbitPt n₀ '' Set.Ico k₀ (k₀ + p) := by
  ext y
  constructor
  · rintro ⟨k, hk, rfl⟩
    simp only [Set.mem_Ici] at hk
    refine ⟨k₀ + (k - k₀) % p, ⟨by omega, by have := Nat.mod_lt (k - k₀) hp; omega⟩, ?_⟩
    unfold orbitPt
    rw [← orbit_mod hp hper, Nat.add_sub_cancel' (by omega)]
  · rintro ⟨k, hk, rfl⟩
    simp only [Set.mem_Ico] at hk
    refine ⟨k + m * p, ?_, ?_⟩
    · simp only [Set.mem_Ici]
      nlinarith
    · unfold orbitPt
      rw [orbit_add_mul hper hk.1]

theorem periodicContrast_holds : periodicContrast := by
  intro n₀ _ k₀ p hp hper
  have hfin : (orbitPt n₀ '' Set.Ico k₀ (k₀ + p)).Finite := (Set.finite_Ico _ _).image _
  refine ⟨?_, ?_⟩
  · apply Set.Subset.antisymm
    · have h := omegaSet_subset_closure n₀ k₀
      rwa [tailSet_eq_cycle hp hper le_rfl, hfin.isClosed.closure_eq] at h
    · intro y hy
      refine Set.mem_iInter.mpr fun m => subset_closure ?_
      rw [← tailSet_eq_cycle hp hper (le_max_right m k₀)] at hy
      exact tailSet_mono (le_max_left m k₀) hy
  · have hO : (orbitSet n₀).Finite := by
      apply (Set.finite_Iio (k₀ + p)).image (orbitPt n₀) |>.subset
      rintro _ ⟨k, rfl⟩
      by_cases hk : k < k₀ + p
      · exact ⟨k, hk, rfl⟩
      · have hmem : orbitPt n₀ k ∈ tailSet n₀ k₀ := ⟨k, by simp only [Set.mem_Ici]; omega, rfl⟩
        rw [tailSet_eq_cycle hp hper le_rfl] at hmem
        obtain ⟨k', hk', hk'e⟩ := hmem
        exact ⟨k', by simp only [Set.mem_Ico] at hk'; simp only [Set.mem_Iio]; omega, hk'e⟩
    ext y
    simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
    exact not_accPt_of_finite hO y

/-! ### (iv) The degenerate-point criterion -/

/-- Closure membership by `2^-j`-approximation. -/
theorem mem_closure_iff_pow {S : Set ℤ_[2]} {a : ℤ_[2]} :
    a ∈ closure S ↔ ∀ j : ℕ, ∃ b ∈ S, ‖b - a‖ ≤ (1 / 2 : ℝ) ^ j := by
  rw [Metric.mem_closure_iff]
  constructor
  · intro h j
    obtain ⟨b, hb, hd⟩ := h _ (pow_pos (by norm_num : (0 : ℝ) < 1 / 2) j)
    refine ⟨b, hb, ?_⟩
    rw [dist_comm, dist_eq_norm] at hd
    exact hd.le
  · intro h ε hε
    obtain ⟨j, hj⟩ := exists_pow_lt_of_lt_one hε (by norm_num : (1 / 2 : ℝ) < 1)
    obtain ⟨b, hb, hd⟩ := h j
    refine ⟨b, hb, ?_⟩
    rw [dist_comm, dist_eq_norm]
    linarith

/-- Index escape: unbounded values are attained beyond every index. -/
theorem escape (g : ℕ → ℕ) (P : ℕ → Prop) (h : ∀ B, ∃ k, P k ∧ B ≤ g k) (m B : ℕ) :
    ∃ k, m ≤ k ∧ P k ∧ B ≤ g k := by
  obtain ⟨k, hPk, hk⟩ := h (B + ∑ i ∈ Finset.range m, g i + 1)
  refine ⟨k, ?_, hPk, by omega⟩
  by_contra hkm
  have := Finset.single_le_sum (f := g) (fun i _ => Nat.zero_le _)
    (Finset.mem_range.mpr (show k < m by omega))
  omega

theorem pow_dvd_iff_le_val {a : ℕ} (ha : 0 < a) (j : ℕ) : 2 ^ j ∣ a ↔ j ≤ padicValNat 2 a :=
  padicValNat_dvd_iff_le (by omega)

theorem zero_mem_omegaSet_iff {n₀ : ℕ} (hn₀ : 0 < n₀) :
    (0 : ℤ_[2]) ∈ omegaSet n₀ ↔ valUnbounded n₀ := by
  constructor
  · intro h B
    obtain ⟨_, ⟨k, -, rfl⟩, hk⟩ := mem_closure_iff_pow.mp (omegaSet_subset_closure n₀ 0 h) B
    rw [sub_zero] at hk
    exact ⟨k, (pow_dvd_iff_le_val (orbit_pos hn₀ k) B).mp ((norm_natCast_le_iff _ _).mp hk)⟩
  · intro h
    refine Set.mem_iInter.mpr fun m => mem_closure_iff_pow.mpr fun j => ?_
    obtain ⟨k, hmk, -, hk⟩ := escape (fun k => padicValNat 2 (orbit n₀ k)) (fun _ => True)
      (fun B => (h B).imp fun _ hk => ⟨trivial, hk⟩) m j
    refine ⟨orbitPt n₀ k, orbitPt_mem_tailSet hmk, ?_⟩
    rw [sub_zero]
    exact (norm_natCast_le_iff _ _).mpr ((pow_dvd_iff_le_val (orbit_pos hn₀ k) j).mpr hk)

/-- The most-recent-odd bookkeeping: each orbit term times a power of 2 is
`n_0` (the initial halving run) or `3u + 1` for an earlier odd term `u`. -/
theorem orbit_trace (n₀ : ℕ) (k : ℕ) :
    orbit n₀ k * 2 ^ k = n₀ ∨
      ∃ i < k, Odd (orbit n₀ i) ∧ ∃ t, orbit n₀ k * 2 ^ t = 3 * orbit n₀ i + 1 := by
  induction k with
  | zero => left; simp [orbit_zero]
  | succ k ih =>
    rw [orbit_succ]
    rcases Nat.mod_two_eq_zero_or_one (orbit n₀ k) with h2 | h2
    · rw [collatzC_of_even h2]
      have hh : orbit n₀ k / 2 * 2 = orbit n₀ k := Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero h2)
      rcases ih with ih | ⟨i, hi, hodd, t, ht⟩
      · left
        rw [pow_succ, ← mul_assoc, mul_right_comm, hh, ih]
      · right
        refine ⟨i, by omega, hodd, t + 1, ?_⟩
        rw [pow_succ, ← mul_assoc, mul_right_comm, hh, ht]
    · rw [collatzC_of_odd h2]
      right
      exact ⟨k, by omega, Nat.odd_iff.mpr h2, 0, by simp⟩

theorem val_mul_two_pow {a : ℕ} (ha : 0 < a) (t : ℕ) :
    padicValNat 2 (a * 2 ^ t) = padicValNat 2 a + t := by
  rw [padicValNat.mul (by omega) (by positivity), padicValNat.prime_pow]

theorem valUnbounded_iff {n₀ : ℕ} (hn₀ : 0 < n₀) : valUnbounded n₀ ↔ oddValUnbounded n₀ := by
  constructor
  · intro h B
    obtain ⟨k, hk⟩ := h (B + padicValNat 2 n₀ + 1)
    rcases orbit_trace n₀ k with hA | ⟨i, -, hodd, t, ht⟩
    · have := val_mul_two_pow (orbit_pos hn₀ k) k
      rw [hA] at this
      omega
    · refine ⟨i, hodd, ?_⟩
      have := val_mul_two_pow (orbit_pos hn₀ k) t
      rw [ht] at this
      omega
  · intro h B
    obtain ⟨k, hodd, hk⟩ := h B
    refine ⟨k + 1, ?_⟩
    rw [orbit_succ, collatzC_of_odd (Nat.odd_iff.mp hodd)]
    exact hk

/-- The congruence bridge: for the root `x` of `3x + 1 = 0`,
`‖u - x‖ = ‖3u + 1‖`. -/
theorem norm_natCast_sub_eq {x : ℤ_[2]} (hx : 3 * x + 1 = 0) (u : ℕ) :
    ‖(u : ℤ_[2]) - x‖ = ‖((3 * u + 1 : ℕ) : ℤ_[2])‖ := by
  have he : ((3 * u + 1 : ℕ) : ℤ_[2]) = 3 * ((u : ℤ_[2]) - x) := by
    push_cast
    linear_combination hx
  rw [he, norm_mul, norm_three, one_mul]

theorem natCast_ne_root {x : ℤ_[2]} (hx : 3 * x + 1 = 0) (u : ℕ) : (u : ℤ_[2]) ≠ x := by
  intro h
  have h1 : ((3 * u + 1 : ℕ) : ℤ_[2]) = 0 := by
    push_cast
    rw [h, hx]
  have := Nat.cast_eq_zero.mp h1
  omega

theorem oddValUnbounded_iff {n₀ : ℕ} {x : ℤ_[2]} (hx : 3 * x + 1 = 0) :
    oddValUnbounded n₀ ↔ AccPt x (𝓟 (oddSet n₀)) := by
  have hxS : x ∉ oddSet n₀ := by
    rintro ⟨k, -, hk⟩
    exact natCast_ne_root hx (orbit n₀ k) hk.symm
  rw [accPt_principal_iff_clusterPt, Set.sdiff_singleton_eq_self hxS, ← mem_closure_iff_clusterPt,
    mem_closure_iff_pow]
  constructor
  · intro h j
    obtain ⟨k, hodd, hk⟩ := h j
    refine ⟨orbitPt n₀ k, ⟨k, hodd, rfl⟩, ?_⟩
    unfold orbitPt
    rw [norm_natCast_sub_eq hx, norm_natCast_le_iff]
    exact (pow_dvd_iff_le_val (by omega) j).mpr hk
  · intro h B
    obtain ⟨_, ⟨k, hodd, rfl⟩, hk⟩ := h B
    unfold orbitPt at hk
    rw [norm_natCast_sub_eq hx, norm_natCast_le_iff] at hk
    exact ⟨k, hodd, (pow_dvd_iff_le_val (by omega) B).mp hk⟩

theorem root_mem_omegaSet {n₀ : ℕ} {x : ℤ_[2]} (hx : 3 * x + 1 = 0)
    (h : oddValUnbounded n₀) : x ∈ omegaSet n₀ := by
  refine Set.mem_iInter.mpr fun m => mem_closure_iff_pow.mpr fun j => ?_
  obtain ⟨k, hmk, hodd, hk⟩ := escape (fun k => padicValNat 2 (3 * orbit n₀ k + 1))
    (fun k => Odd (orbit n₀ k)) h m j
  refine ⟨orbitPt n₀ k, orbitPt_mem_tailSet hmk, ?_⟩
  unfold orbitPt
  rw [norm_natCast_sub_eq hx, norm_natCast_le_iff]
  exact (pow_dvd_iff_le_val (by omega) j).mpr hk

theorem charterC_root {x : ℤ_[2]} (hx : 3 * x + 1 = 0) : charterC x = 0 := by
  have hodd : ¬ (2 : ℤ_[2]) ∣ x := by
    intro h
    apply not_two_dvd_one
    have h1 : (2 : ℤ_[2]) ∣ 3 * x + 1 - 3 * x := by
      rw [hx]
      exact dvd_sub (dvd_zero 2) (dvd_mul_of_dvd_right h 3)
    simpa using h1
  rw [charterC_of_odd hodd, hx]

theorem existsUnique_root : ∃! x : ℤ_[2], 3 * x + 1 = 0 := by
  obtain ⟨u, hu⟩ := exists_inv_three
  refine ⟨-u, by linear_combination -hu, fun y hy => ?_⟩
  apply mul_left_cancel₀ three_ne_zero'
  linear_combination hy + hu

theorem degenerateCriterion_holds : degenerateCriterion :=
  ⟨existsUnique_root, fun _ hx => ⟨charterC_root hx, fun _ hn₀ =>
    ⟨zero_mem_omegaSet_iff hn₀, valUnbounded_iff hn₀, oddValUnbounded_iff hx,
      root_mem_omegaSet hx⟩⟩⟩

/-! ### The claim -/

theorem claim : statement :=
  ⟨conventions_holds, dichotomy_holds, workingObject_holds, invariantCore_holds,
    periodicContrast_holds, degenerateCriterion_holds⟩

end Collatz.L29
