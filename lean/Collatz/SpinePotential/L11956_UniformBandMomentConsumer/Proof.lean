/-
Collatz/SpinePotential/L11956_UniformBandMomentConsumer/Proof.lean -- proof
of claim L11956.

Wiki claim: wiki/theory/spine_potential/L11956_uniform_band_moment_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Exact step identity: `orbit_eq` multiplies the step identities into
  `x_t = E lambda_t(E) prod_(i<t, x_i odd) (1 + 1/(3 x_i))`; the
  product is at least one (`one_le_prodf`).
* Distinct odd inputs: `sum_inv_odd_le` bounds the reciprocal sum of a
  finite set of odd numbers by the first odd reciprocals,
  `sum_range_inv_odd_le` bounds that by `3/2 + (1/2) log (m+1)`, and
  `prod_le_of_injOn` gives the product bound
  `exp(1/2) (t+1)^(1/6)` before a first repetition.
* Counting: `key` combines the product bound, a bound on `lambda`, and
  `G` distinct positive integers having maximum at least `G`, into
  `G <= A^(6/5)` and every value at most `A^(6/5)`.
* Repetition: `exists_rep_of_lam_bdd` takes the first repetition index
  and shows the orbit is eventually periodic (`mem_prefix`).
* `claim` assembles the uniform-moment consequences (`lam_le_of_uniform`)
  and the equivalence with per-band boundedness
  (`bdd_of_not_divergent`, `not_divergent_of_bdd`).
-/
import Collatz.SpinePotential.L11956_UniformBandMomentConsumer.Statement
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Collatz.L11956

/-- The state of the orbit of `E` after `t` steps. -/
theorem orbit_pos {E : ℕ} (hE : 1 ≤ E) (t : ℕ) : 1 ≤ collatzT^[t] E := by
  induction t with
  | zero => simpa using hE
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    generalize collatzT^[t] E = n at ih ⊢
    unfold collatzT
    split_ifs with h <;> omega

theorem T_odd_real {n : ℕ} (h : n % 2 = 1) :
    (collatzT n : ℝ) = (3 * (n : ℝ) + 1) / 2 := by
  rw [collatzT_of_odd h]
  have : (3 * n + 1) % 2 = 0 := by omega
  obtain ⟨k, hk⟩ := Nat.dvd_of_mod_eq_zero this
  rw [hk, Nat.mul_div_cancel_left _ (by norm_num)]
  have : (3 * (n : ℝ) + 1) = 2 * k := by exact_mod_cast hk
  rw [this]; ring

theorem T_even_real {n : ℕ} (h : n % 2 = 0) : (collatzT n : ℝ) = (n : ℝ) / 2 := by
  rw [collatzT_of_even h]
  obtain ⟨k, hk⟩ := Nat.dvd_of_mod_eq_zero h
  rw [hk, Nat.mul_div_cancel_left _ (by norm_num)]
  push_cast; ring

/-- The product `prod_(i<t, x_i odd) (1 + 1/(3 x_i))`. -/
noncomputable def prodf (E t : ℕ) : ℝ :=
  ∏ i ∈ (Finset.range t).filter (fun i => collatzT^[i] E % 2 = 1),
    (1 + 1 / (3 * (collatzT^[i] E : ℝ)))

theorem oddCount_succ (E t : ℕ) :
    oddCount E (t + 1) = oddCount E t + if collatzT^[t] E % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem prodf_succ (E t : ℕ) :
    prodf E (t + 1) = prodf E t *
      if collatzT^[t] E % 2 = 1 then (1 + 1 / (3 * (collatzT^[t] E : ℝ))) else 1 := by
  unfold prodf
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.prod_insert (by simp), mul_comm]
  · simp

theorem orbit_eq {E : ℕ} (hE : 1 ≤ E) (t : ℕ) :
    (collatzT^[t] E : ℝ) = E * lam E t * prodf E t := by
  induction t with
  | zero => simp [lam, prodf, oddCount]
  | succ t ih =>
    have hpos : (0 : ℝ) < collatzT^[t] E := by exact_mod_cast orbit_pos hE t
    rw [Function.iterate_succ_apply', prodf_succ]
    unfold lam at *
    rw [oddCount_succ]
    by_cases h : collatzT^[t] E % 2 = 1
    · rw [T_odd_real h]
      simp only [h, ↓reduceIte]
      rw [pow_succ, pow_succ]
      have : ((collatzT^[t] E : ℕ) : ℝ) ≠ 0 := hpos.ne'
      field_simp
      rw [ih]
      field_simp
    · have h' : collatzT^[t] E % 2 = 0 := by omega
      rw [T_even_real h']
      simp only [h, ↓reduceIte]
      rw [ih]
      simp only [add_zero, mul_one, pow_succ]
      field_simp

theorem one_le_prodf {E : ℕ} (hE : 1 ≤ E) (t : ℕ) : 1 ≤ prodf E t := by
  unfold prodf
  calc (1 : ℝ) = ∏ _i ∈ (Finset.range t).filter (fun i => collatzT^[i] E % 2 = 1), (1 : ℝ) := by
        simp
    _ ≤ _ := by
        gcongr with i hi
        have : (0 : ℝ) < collatzT^[i] E := by exact_mod_cast orbit_pos hE i
        have : 0 ≤ 1 / (3 * (collatzT^[i] E : ℝ)) := by positivity
        linarith

/-- The reciprocal sum of a finite set of odd numbers is at most the first
odd reciprocals. -/
theorem sum_inv_odd_le (S : Finset ℕ) (hS : ∀ x ∈ S, x % 2 = 1) :
    ∑ x ∈ S, (1 : ℝ) / x ≤ ∑ j ∈ Finset.range S.card, 1 / (2 * (j : ℝ) + 1) := by
  induction S using Finset.induction_on_max with
  | empty => simp
  | insert a s hlt ih =>
    have has : a ∉ s := fun h => lt_irrefl _ (hlt a h)
    have hs : ∀ x ∈ s, x % 2 = 1 := fun x hx => hS x (Finset.mem_insert_of_mem hx)
    have ha : a % 2 = 1 := hS a (Finset.mem_insert_self _ _)
    have hcard : s.card ≤ a / 2 := by
      have : s.card ≤ (Finset.range (a / 2)).card := by
        apply Finset.card_le_card_of_injOn (fun x => x / 2)
        · intro x hx
          have := hlt x hx
          have := hs x hx
          simp only [Finset.coe_range, Set.mem_Iio]
          omega
        · intro x hx y hy hxy
          have := hs x hx
          have := hs y hy
          simp only at hxy
          omega
      simpa using this
    rw [Finset.sum_insert has, Finset.card_insert_of_notMem has, Finset.sum_range_succ]
    have h1 : (1 : ℝ) / a ≤ 1 / (2 * (s.card : ℝ) + 1) := by
      apply one_div_le_one_div_of_le (by positivity)
      have : 2 * s.card + 1 ≤ a := by omega
      exact_mod_cast this
    linarith [ih hs]

theorem sum_range_inv_odd_le (m : ℕ) :
    ∑ j ∈ Finset.range m, 1 / (2 * (j : ℝ) + 1) ≤ 3 / 2 + Real.log ((m : ℝ) + 1) / 2 := by
  cases m with
  | zero => simp; norm_num
  | succ k =>
    rw [Finset.sum_range_succ']
    have h1 : ∑ j ∈ Finset.range k, 1 / (2 * ((j + 1 : ℕ) : ℝ) + 1)
        ≤ ∑ j ∈ Finset.range k, (1 / 2) * (1 / ((j : ℝ) + 1)) := by
      apply Finset.sum_le_sum
      intro j _
      push_cast
      have : (1 / 2 : ℝ) * (1 / ((j : ℝ) + 1)) = 1 / (2 * ((j : ℝ) + 1)) := by
        field_simp
      rw [this]
      apply one_div_le_one_div_of_le (by positivity)
      linarith
    have h2 : ∑ j ∈ Finset.range k, (1 / 2 : ℝ) * (1 / ((j : ℝ) + 1)) = (1 / 2) * (harmonic k : ℝ) := by
      rw [← Finset.mul_sum]
      simp [harmonic]
    have h3 : (harmonic k : ℝ) ≤ 1 + Real.log k := harmonic_le_one_add_log k
    have h4 : Real.log (k : ℝ) ≤ Real.log (((k + 1 : ℕ) : ℝ) + 1) := by
      rcases Nat.eq_zero_or_pos k with rfl | hk
      · simp only [Nat.cast_zero, Real.log_zero]
        exact Real.log_nonneg (by norm_num)
      · apply Real.log_le_log (by exact_mod_cast hk)
        push_cast; linarith
    simp only [Nat.cast_zero, mul_zero, zero_add, div_one]
    linarith

theorem prod_le_of_odd (S : Finset ℕ) (hS : ∀ x ∈ S, x % 2 = 1) :
    ∏ x ∈ S, (1 + 1 / (3 * (x : ℝ))) ≤
      Real.exp (1 / 2) * ((S.card : ℝ) + 1) ^ (1 / 6 : ℝ) := by
  have h1 : ∏ x ∈ S, (1 + 1 / (3 * (x : ℝ))) ≤ ∏ x ∈ S, Real.exp (1 / (3 * (x : ℝ))) := by
    gcongr with x hx
    rw [add_comm]
    exact Real.add_one_le_exp _
  rw [← Real.exp_sum] at h1
  have h2 : ∑ x ∈ S, 1 / (3 * (x : ℝ)) ≤ 1 / 2 + Real.log ((S.card : ℝ) + 1) / 6 := by
    have e : ∑ x ∈ S, 1 / (3 * (x : ℝ)) = (1 / 3) * ∑ x ∈ S, (1 : ℝ) / x := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro x _
      field_simp
    rw [e]
    have := sum_inv_odd_le S hS
    have := sum_range_inv_odd_le S.card
    linarith
  have h3 : Real.exp (1 / 2 + Real.log ((S.card : ℝ) + 1) / 6) =
      Real.exp (1 / 2) * ((S.card : ℝ) + 1) ^ (1 / 6 : ℝ) := by
    rw [Real.exp_add, Real.rpow_def_of_pos (by positivity)]
    congr 2
    ring
  calc _ ≤ _ := h1
    _ ≤ Real.exp (1 / 2 + Real.log ((S.card : ℝ) + 1) / 6) := Real.exp_le_exp.mpr h2
    _ = _ := h3

theorem prodf_le {E t : ℕ}
    (hinj : Set.InjOn (fun i => collatzT^[i] E) (Finset.range t : Set ℕ)) :
    prodf E t ≤ Real.exp (1 / 2) * ((t : ℝ) + 1) ^ (1 / 6 : ℝ) := by
  set F := (Finset.range t).filter (fun i => collatzT^[i] E % 2 = 1) with hF
  have hFsub : (F : Set ℕ) ⊆ (Finset.range t : Set ℕ) := by
    intro i hi
    simp only [hF, Finset.mem_coe, Finset.mem_filter] at hi
    exact Finset.mem_coe.mpr hi.1
  have hinjF : Set.InjOn (fun i => collatzT^[i] E) (F : Set ℕ) := hinj.mono hFsub
  have hprod : prodf E t = ∏ y ∈ F.image (fun i => collatzT^[i] E), (1 + 1 / (3 * (y : ℝ))) := by
    rw [Finset.prod_image hinjF]
    rfl
  have hcard : (F.image (fun i => collatzT^[i] E)).card ≤ t := by
    rw [Finset.card_image_of_injOn hinjF]
    calc F.card ≤ (Finset.range t).card := Finset.card_le_card (Finset.filter_subset _ _)
      _ = t := Finset.card_range t
  have hodd : ∀ y ∈ F.image (fun i => collatzT^[i] E), y % 2 = 1 := by
    intro y hy
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hy
    simp only [hF, Finset.mem_filter] at hi
    exact hi.2
  rw [hprod]
  refine (prod_le_of_odd _ hodd).trans ?_
  gcongr

/-- The counting core: `G` distinct states, with `lambda` bounded by `Λ`
before time `G`, force `G` and every earlier value to be at most
`(E Λ exp(1/2))^(6/5)`. -/
theorem key {E G : ℕ} {Λ : ℝ} (hE : 1 ≤ E) (hΛ : 0 ≤ Λ) (hG : 1 ≤ G)
    (hinj : Set.InjOn (fun i => collatzT^[i] E) (Finset.range G : Set ℕ))
    (hlam : ∀ t < G, lam E t ≤ Λ) :
    (G : ℝ) ≤ ((E : ℝ) * Λ * Real.exp (1 / 2)) ^ (6 / 5 : ℝ) ∧
      ∀ t < G, (collatzT^[t] E : ℝ) ≤ ((E : ℝ) * Λ * Real.exp (1 / 2)) ^ (6 / 5 : ℝ) := by
  set A : ℝ := (E : ℝ) * Λ * Real.exp (1 / 2) with hA
  have hE0 : (0 : ℝ) < E := by exact_mod_cast hE
  have hG0 : (0 : ℝ) < G := by exact_mod_cast hG
  have hA0 : 0 ≤ A := by positivity
  have hval : ∀ t < G, (collatzT^[t] E : ℝ) ≤ A * (G : ℝ) ^ (1 / 6 : ℝ) := by
    intro t ht
    have hinjt : Set.InjOn (fun i => collatzT^[i] E) (Finset.range t : Set ℕ) :=
      hinj.mono (by
        intro i hi
        simp only [Finset.coe_range, Set.mem_Iio] at hi ⊢
        omega)
    have h1 := prodf_le hinjt
    have h2 : ((t : ℝ) + 1) ^ (1 / 6 : ℝ) ≤ (G : ℝ) ^ (1 / 6 : ℝ) := by
      gcongr
      exact_mod_cast ht
    have hl0 : 0 ≤ lam E t := by unfold lam; positivity
    rw [orbit_eq hE t]
    calc (E : ℝ) * lam E t * prodf E t
        ≤ (E : ℝ) * Λ * (Real.exp (1 / 2) * (G : ℝ) ^ (1 / 6 : ℝ)) := by
          have : prodf E t ≤ Real.exp (1 / 2) * (G : ℝ) ^ (1 / 6 : ℝ) :=
            h1.trans (by gcongr)
          have h3 := hlam t ht
          have h4 : 0 ≤ prodf E t := le_trans zero_le_one (one_le_prodf hE t)
          calc (E : ℝ) * lam E t * prodf E t ≤ (E : ℝ) * Λ * prodf E t := by gcongr
            _ ≤ _ := by gcongr
      _ = A * (G : ℝ) ^ (1 / 6 : ℝ) := by rw [hA]; ring
  -- some value among the first `G` is at least `G`
  have hbig : ∃ t < G, G ≤ collatzT^[t] E := by
    by_contra hcon
    push Not at hcon
    have hmaps : Set.MapsTo (fun i => collatzT^[i] E) (Finset.range G : Set ℕ)
        (Finset.Icc 1 (G - 1) : Set ℕ) := by
      intro i hi
      simp only [Finset.coe_range, Set.mem_Iio] at hi
      have h1 := hcon i hi
      have h2 := orbit_pos hE i
      simp only [Finset.coe_Icc, Set.mem_Icc]
      omega
    have := Finset.card_le_card_of_injOn _ hmaps hinj
    simp at this
    omega
  obtain ⟨t0, ht0, hge⟩ := hbig
  have hG1 : (G : ℝ) ≤ A * (G : ℝ) ^ (1 / 6 : ℝ) :=
    le_trans (by exact_mod_cast hge) (hval t0 ht0)
  have hpow : (G : ℝ) ^ (5 / 6 : ℝ) ≤ A := by
    have hsplit : (G : ℝ) = (G : ℝ) ^ (1 / 6 : ℝ) * (G : ℝ) ^ (5 / 6 : ℝ) := by
      rw [← Real.rpow_add hG0]
      norm_num
    have hp : (0 : ℝ) < (G : ℝ) ^ (1 / 6 : ℝ) := by positivity
    by_contra hcon
    push Not at hcon
    have := mul_lt_mul_of_pos_left hcon hp
    rw [← hsplit] at this
    linarith
  have hGA : (G : ℝ) ≤ A ^ (6 / 5 : ℝ) := by
    calc (G : ℝ) = ((G : ℝ) ^ (5 / 6 : ℝ)) ^ (6 / 5 : ℝ) := by
          rw [← Real.rpow_mul hG0.le]; norm_num
      _ ≤ A ^ (6 / 5 : ℝ) := by gcongr
  refine ⟨hGA, fun t ht => ?_⟩
  have hApos : 0 < A := by
    by_contra hcon
    have : A = 0 := le_antisymm (not_lt.mp hcon) hA0
    rw [this, Real.zero_rpow (by norm_num)] at hGA
    linarith
  calc (collatzT^[t] E : ℝ) ≤ A * (G : ℝ) ^ (1 / 6 : ℝ) := hval t ht
    _ ≤ A * (A ^ (6 / 5 : ℝ)) ^ (1 / 6 : ℝ) := by gcongr
    _ = A ^ (6 / 5 : ℝ) := by
        rw [← Real.rpow_mul hApos.le]
        nth_rewrite 1 [← Real.rpow_one A]
        rw [← Real.rpow_add hApos]
        norm_num

/-- After a repetition the orbit stays among the states before the second
occurrence. -/
theorem mem_prefix {E i j : ℕ} (hij : i < j)
    (heq : collatzT^[i] E = collatzT^[j] E) (t : ℕ) :
    ∃ s < j, collatzT^[t] E = collatzT^[s] E := by
  induction t using Nat.strong_induction_on with
  | _ t ih =>
    by_cases ht : t < j
    · exact ⟨t, ht, rfl⟩
    · obtain ⟨k, rfl⟩ : ∃ k, t = k + j := ⟨t - j, by omega⟩
      have h1 : collatzT^[k + j] E = collatzT^[k + i] E := by
        rw [Function.iterate_add_apply, Function.iterate_add_apply, heq]
      rw [h1]
      exact ih (k + i) (by omega)

theorem bdd_of_rep {E : ℕ} (hrep : ∃ i j, i < j ∧ collatzT^[i] E = collatzT^[j] E) :
    ∃ B : ℝ, ∀ t, (collatzT^[t] E : ℝ) ≤ B := by
  obtain ⟨i, j, hij, heq⟩ := hrep
  refine ⟨∑ s ∈ Finset.range j, (collatzT^[s] E : ℝ), fun t => ?_⟩
  obtain ⟨s, hs, hts⟩ := mem_prefix hij heq t
  rw [hts]
  exact Finset.single_le_sum (f := fun s => (collatzT^[s] E : ℝ))
    (fun _ _ => by positivity) (Finset.mem_range.mpr hs)

theorem not_divergent_of_bdd {E : ℕ} {B : ℝ} (h : ∀ t, (collatzT^[t] E : ℝ) ≤ B) :
    ¬ L529.DivergentOrbit E := by
  intro hdiv
  obtain ⟨i, hi⟩ := Filter.tendsto_atTop_atTop.mp hdiv (⌈B⌉₊ + 1)
  have h1 := hi i le_rfl
  have h2 : ((⌈B⌉₊ + 1 : ℕ) : ℝ) ≤ collatzT^[i] E := by exact_mod_cast h1
  have h3 := h i
  have h4 := Nat.le_ceil B
  push_cast at h2
  linarith

/-- A nonrepeating orbit is injective, hence tends to infinity. -/
theorem rep_of_not_divergent {E : ℕ} (h : ¬ L529.DivergentOrbit E) :
    ∃ i j, i < j ∧ collatzT^[i] E = collatzT^[j] E := by
  by_contra hcon
  push Not at hcon
  have hinj : Function.Injective (fun k => collatzT^[k] E) := by
    intro a b hab
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
    · exact hcon a b hlt hab
    · exact hcon b a hlt hab.symm
  apply h
  refine Filter.tendsto_atTop_atTop.mpr ?_
  intro b
  have hfin : (((fun k => collatzT^[k] E) ⁻¹' Set.Iio b) : Set ℕ).Finite :=
    (Set.finite_Iio b).preimage hinj.injOn
  obtain ⟨N, hN⟩ := hfin.bddAbove
  refine ⟨N + 1, fun a ha => ?_⟩
  by_contra hlt
  push Not at hlt
  have : a ∈ (fun k => collatzT^[k] E) ⁻¹' Set.Iio b := hlt
  have := hN this
  omega

theorem rep_bound {E : ℕ} {Λ : ℝ} (hE : 1 ≤ E) (hΛ : 0 ≤ Λ) (hlam : ∀ t, lam E t ≤ Λ) :
    ∃ j, FirstRepetition E j ∧ (j : ℝ) ≤ ((E : ℝ) * Λ * Real.exp (1 / 2)) ^ (6 / 5 : ℝ) ∧
      ∀ t, (collatzT^[t] E : ℝ) ≤ ((E : ℝ) * Λ * Real.exp (1 / 2)) ^ (6 / 5 : ℝ) := by
  set B : ℝ := ((E : ℝ) * Λ * Real.exp (1 / 2)) ^ (6 / 5 : ℝ) with hB
  have hrep : ∃ j, ∃ i, i < j ∧ collatzT^[i] E = collatzT^[j] E := by
    by_contra hcon
    push Not at hcon
    have hinj : Function.Injective (fun k => collatzT^[k] E) := by
      intro a b hab
      by_contra hne
      rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
      · exact hcon b a hlt hab
      · exact hcon a b hlt hab.symm
    have := (key hE hΛ (G := ⌈B⌉₊ + 1) (by omega) (hinj.injOn) (fun t _ => hlam t)).1
    have h2 := Nat.le_ceil B
    push_cast at this
    linarith
  classical
  set j := Nat.find hrep with hj
  have hjspec := Nat.find_spec hrep
  have hmin : ∀ j' < j, ∀ i, i < j' → collatzT^[i] E ≠ collatzT^[j'] E := by
    intro j' hj' i hi heq
    exact Nat.find_min hrep hj' ⟨i, hi, heq⟩
  obtain ⟨i0, hi0, heq0⟩ := hjspec
  have hinj : Set.InjOn (fun i => collatzT^[i] E) (Finset.range j : Set ℕ) := by
    intro a ha b hb hab
    simp only [Finset.coe_range, Set.mem_Iio] at ha hb
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
    · exact hmin b hb a hlt hab
    · exact hmin a ha b hlt hab.symm
  obtain ⟨hk1, hk2⟩ := key hE hΛ (G := j) (by omega) hinj (fun t _ => hlam t)
  refine ⟨j, ⟨⟨i0, hi0, heq0⟩, hmin⟩, hk1, fun t => ?_⟩
  obtain ⟨s, hs, hts⟩ := mem_prefix hi0 heq0 t
  rw [hts]
  exact hk2 s hs

theorem lam_nonneg (E t : ℕ) : 0 ≤ lam E t := by
  unfold lam; positivity

theorem lam_le_orbit {E : ℕ} (hE : 1 ≤ E) (t : ℕ) : lam E t ≤ (collatzT^[t] E : ℝ) := by
  have h1 := orbit_eq hE t
  have h2 := one_le_prodf hE t
  have h3 := lam_nonneg E t
  have hE1 : (1 : ℝ) ≤ E := by exact_mod_cast hE
  have : (E : ℝ) * lam E t * 1 ≤ E * lam E t * prodf E t := by gcongr
  nlinarith

/-- `lambda_t(E)^q <= 2^K U`-type bound from the band of `E`. -/
theorem lam_le_of_band {q U : ℝ} (hq : 0 < q) (hU : 0 ≤ U) {E K : ℕ} (hE : 1 ≤ E)
    (hK : K = Nat.log 2 E) (hu : ∀ t, u q t K ≤ U) (t : ℕ) :
    lam E t ≤ ((E : ℝ) * U) ^ (1 / q) := by
  have hEK : E ∈ band K := by
    subst hK
    exact Finset.mem_Ico.mpr ⟨Nat.pow_log_le_self 2 (by omega),
      Nat.lt_pow_succ_log_self (by norm_num) E⟩
  have h2K : (2 ^ K : ℕ) ≤ E := (Finset.mem_Ico.mp hEK).1
  have h2Kr : (2 : ℝ) ^ K ≤ E := by exact_mod_cast h2K
  have hpos : (0 : ℝ) < 2 ^ K := by positivity
  have h1 : lam E t ^ q ≤ ∑ E' ∈ band K, lam E' t ^ q :=
    Finset.single_le_sum (f := fun E' => lam E' t ^ q)
      (fun E' _ => Real.rpow_nonneg (lam_nonneg E' t) q) hEK
  have h3 : lam E t ^ q ≤ (2 : ℝ) ^ K * U := by
    have := hu t
    unfold u at this
    rw [inv_mul_le_iff₀ hpos] at this
    linarith
  have h4 : lam E t ^ q ≤ (E : ℝ) * U := h3.trans (by gcongr)
  calc lam E t = (lam E t ^ q) ^ (1 / q) := by
        rw [← Real.rpow_mul (lam_nonneg E t), mul_one_div_cancel hq.ne', Real.rpow_one]
    _ ≤ _ := by
        gcongr
        exact Real.rpow_nonneg (lam_nonneg E t) q

theorem bound_eq {q U : ℝ} (hq : 0 < q) (hU : 0 < U) {E : ℕ} (hE : 1 ≤ E) :
    ((E : ℝ) * ((E : ℝ) * U) ^ (1 / q) * Real.exp (1 / 2)) ^ (6 / 5 : ℝ) =
      (Real.exp (1 / 2) * U ^ (1 / q)) ^ (6 / 5 : ℝ) *
        (E : ℝ) ^ (6 * (1 + q) / (5 * q)) := by
  have hE0 : (0 : ℝ) < E := by exact_mod_cast hE
  have h1 : (E : ℝ) * ((E : ℝ) * U) ^ (1 / q) * Real.exp (1 / 2) =
      (Real.exp (1 / 2) * U ^ (1 / q)) * (E : ℝ) ^ (1 + 1 / q) := by
    rw [Real.mul_rpow hE0.le hU.le, Real.rpow_add hE0, Real.rpow_one]
    ring
  rw [h1, Real.mul_rpow (by positivity) (by positivity), ← Real.rpow_mul hE0.le]
  congr 2
  field_simp
  ring

theorem claim : statement := by
  intro q hq
  refine ⟨fun U => ?_, ?_⟩
  · set U' : ℝ := max U 1 with hU'
    have hU'pos : 0 < U' := lt_of_lt_of_le one_pos (le_max_right _ _)
    refine ⟨(Real.exp (1 / 2) * U' ^ (1 / q)) ^ (6 / 5 : ℝ), by positivity, fun hU => ?_⟩
    have hbound : ∀ E : ℕ, 1 ≤ E → ∃ j, FirstRepetition E j ∧
        (j : ℝ) ≤ (Real.exp (1 / 2) * U' ^ (1 / q)) ^ (6 / 5 : ℝ) *
          (E : ℝ) ^ (6 * (1 + q) / (5 * q)) ∧
        ∀ t, (collatzT^[t] E : ℝ) ≤ (Real.exp (1 / 2) * U' ^ (1 / q)) ^ (6 / 5 : ℝ) *
          (E : ℝ) ^ (6 * (1 + q) / (5 * q)) := by
      intro E hE
      have hlam : ∀ t, lam E t ≤ ((E : ℝ) * U') ^ (1 / q) := fun t =>
        lam_le_of_band hq hU'pos.le hE rfl
          (fun t => (hU _ t).trans (le_max_left _ _)) t
      have := rep_bound hE (Real.rpow_nonneg (by positivity) _) hlam
      rwa [bound_eq hq hU'pos hE] at this
    refine ⟨fun E hE => ?_, fun n hn => ?_⟩
    · obtain ⟨j, hj, hj1, hj2⟩ := hbound E hE
      exact ⟨⟨hj.1.choose, j, hj.1.choose_spec.1, hj.1.choose_spec.2⟩, j, hj, hj1, hj2⟩
    · obtain ⟨j, hj, hj1, hj2⟩ := hbound n hn
      exact not_divergent_of_bdd hj2
  · constructor
    · intro hL K
      have hbd : ∀ E : ℕ, ∃ Bd : ℝ, 1 ≤ E → ∀ t, lam E t ≤ Bd := by
        intro E
        by_cases hE : 1 ≤ E
        · obtain ⟨B, hB⟩ := bdd_of_rep (rep_of_not_divergent (hL E hE))
          exact ⟨B, fun _ t => (lam_le_orbit hE t).trans (hB t)⟩
        · exact ⟨0, fun h => absurd h hE⟩
      choose Bd hBd using hbd
      refine ⟨((2 : ℝ) ^ K)⁻¹ * ∑ E ∈ band K, Bd E ^ q, fun t => ?_⟩
      unfold u
      gcongr with E hE
      · exact lam_nonneg E t
      · have hE1 : 1 ≤ E :=
          le_trans Nat.one_le_two_pow (Finset.mem_Ico.mp hE).1
        exact hBd E hE1 t
    · intro hb n hn
      obtain ⟨M, hM⟩ := hb (Nat.log 2 n)
      have hlam : ∀ t, lam n t ≤ ((n : ℝ) * max M 0) ^ (1 / q) := fun t =>
        lam_le_of_band hq (le_max_right _ _) hn rfl
          (fun t => (hM t).trans (le_max_left _ _)) t
      obtain ⟨j, hj, hj1, hj2⟩ := rep_bound hn (Real.rpow_nonneg (by positivity) _) hlam
      exact not_divergent_of_bdd hj2

end Collatz.L11956
