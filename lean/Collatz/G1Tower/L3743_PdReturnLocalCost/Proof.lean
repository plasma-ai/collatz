/-
Collatz/G1Tower/L3743_PdReturnLocalCost/Proof.lean -- proof of claim
L3743.

Wiki claim: wiki/theory/g1_tower/L3743_pd_return_local_cost (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Fejer-Riesz and Jensen: for unimodular `a_t`, `1 + |sum a_t z^t|^2`
  equals `|G|^2` on the unit circle for a polynomial `G` without zeros in
  the closed disc (`fejer_riesz`, `exists_outer`, by induction on the
  degree of the self-reciprocal polynomial, splitting off the root pair
  `sigma, 1/conj sigma`); Jensen's formula gives
  `integral log |G|^2 = log |G(0)|^2` (`jensen_poly`).
* Causal rows: the multiplier `h = G(0)/G` has initial value one, and
  Bessel's inequality for the first three Fourier rows of `h` and of
  `h * F` (`bessel`, `energy_bound`, with the mean value property
  `mean_value_e'`) bounds `|G(0)|^2` below by the three-row minimum
  `3 - (2/5) Re z` (`quad_ineq`, `inner_bound`).
* Haar integral of the lower bound: `3 - (2/5) cos` factors as
  `c |1 - r e|^2` with `c = (15 + sqrt 221)/10`, `r = (15 - sqrt 221)/2`
  (`three_sub_eq`), and Jensen again gives `integral = log c` for a
  nonzero integer frequency `k` (`outer_integral`), hence
  `M_N >= log c` (`mass_bound`) and the increment bound over
  `M_1 = log 2` (`mass_increment`); `log_gt_third` is the final
  numeric bound.
* The two sources: the orbit is scanned in the kernel (`scan`,
  `scan_x`); the exact depths come from the 2-adic valuation of the
  literal `2^D * m` (`padicValNat_two_mul`); global present-domination
  combines a finite scan with the ternary envelope
  `2^t (x_t + 1) <= 3^t (n + 1)` (`growth`, `sigma_tail`,
  `isPd_of_scan`); `pair_of_checks` assembles one pair and `pair16`,
  `pair64` instantiate it.
-/
import Collatz.G1Tower.L3743_PdReturnLocalCost.Statement

open Complex MeasureTheory intervalIntegral Polynomial

namespace Collatz.L3743



theorem sphere_infinite : (Metric.sphere (0 : ℂ) 1).Infinite := by
  have h1 : (Set.Ico (0 : ℝ) (2 * Real.pi)).Infinite := Set.Ico_infinite (by positivity)
  have h2 := h1.image (f := fun t : ℝ => circleMap 0 1 t)
    (injOn_circleMap_of_abs_sub_le' one_ne_zero (by linarith))
  refine h2.mono ?_
  rintro _ ⟨t, _, rfl⟩
  simp

theorem mul_conj_of_norm_one (z : ℂ) (hz1 : ‖z‖ = 1) : z * starRingEnd ℂ z = 1 := by
  rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, hz1]; simp

/-- A root of a unit-circle-symmetric polynomial reflects across the circle. -/
theorem symm_root (m : ℕ) (q : ℂ[X]) (hdeg : q.natDegree = 2 * m)
    (hcirc : ∀ z : ℂ, ‖z‖ = 1 → ∃ r : ℝ, 0 < r ∧ q.eval z = z ^ m * r)
    (ρ : ℂ) (hρ0 : ρ ≠ 0) (hρ : q.eval ρ = 0) : q.eval (1 / starRingEnd ℂ ρ) = 0 := by
  set qs : ℂ[X] := reflect (2 * m) (q.map (starRingEnd ℂ)) with hqs
  have hmap : (q.map (starRingEnd ℂ)).natDegree ≤ 2 * m := by
    rw [natDegree_map]; exact hdeg.le
  have hconj : ∀ w : ℂ, (q.map (starRingEnd ℂ)).eval (starRingEnd ℂ w) = starRingEnd ℂ (q.eval w) := by
    intro w
    rw [eval_map, ← eval₂_at_apply, eval₂_eq_eval_map]
  have hqq : qs = q := by
    apply eq_of_infinite_eval_eq
    refine sphere_infinite.mono ?_
    intro z hz
    have hz1 : ‖z‖ = 1 := by simpa using hz
    have hzne : z ≠ 0 := by intro h; simp [h] at hz1
    have hcz : starRingEnd ℂ z ≠ 0 := by simpa using hzne
    have : Invertible (starRingEnd ℂ z) := invertibleOfNonzero hcz
    have key := eval₂_reflect_mul_pow (RingHom.id ℂ) (starRingEnd ℂ z) (2 * m) (q.map (starRingEnd ℂ)) hmap
    have hinv : ⅟(starRingEnd ℂ z) = z := by
      rw [invOf_eq_inv]
      exact (inv_eq_of_mul_eq_one_right (by rw [mul_comm]; exact mul_conj_of_norm_one z hz1))
    rw [hinv] at key
    obtain ⟨r, hr, hq⟩ := hcirc z hz1
    simp only [eval₂_id] at key
    rw [hconj] at key
    have hcz2 : (starRingEnd ℂ z) ^ (2 * m) ≠ 0 := pow_ne_zero _ hcz
    show eval z qs = eval z q
    rw [hq]
    have : eval z qs * (starRingEnd ℂ z) ^ (2 * m) = (starRingEnd ℂ z) ^ m * r := by
      rw [hqs]; rw [key, hq]; simp
    have hzz := mul_conj_of_norm_one z hz1
    calc eval z qs = eval z qs * (z * starRingEnd ℂ z) ^ (2 * m) := by rw [hzz]; simp
      _ = (eval z qs * (starRingEnd ℂ z) ^ (2 * m)) * z ^ (2 * m) := by rw [mul_pow]; ring
      _ = z ^ m * r := by
        rw [this]
        calc (starRingEnd ℂ z) ^ m * ↑r * z ^ (2 * m) = (z * starRingEnd ℂ z) ^ m * z ^ m * r := by
              rw [mul_pow, two_mul, pow_add]; ring
          _ = z ^ m * r := by rw [hzz]; simp
  have hρc : starRingEnd ℂ ρ ≠ 0 := by simpa using hρ0
  have : Invertible (starRingEnd ℂ ρ) := invertibleOfNonzero hρc
  have h0 : eval₂ (RingHom.id ℂ) (starRingEnd ℂ ρ) (q.map (starRingEnd ℂ)) = 0 := by
    simp only [eval₂_id]; rw [hconj, hρ]; simp
  have := (eval₂_reflect_eq_zero_iff (RingHom.id ℂ) (starRingEnd ℂ ρ) (2 * m) (q.map (starRingEnd ℂ)) hmap).2 h0
  rw [← hqs, hqq, invOf_eq_inv] at this
  simpa [eval₂_id] using this

/-- on the unit circle, `1 - conj σ z = z * conj (z - σ)`. -/
theorem one_sub_conj_mul (σ z : ℂ) (hz1 : ‖z‖ = 1) :
    1 - starRingEnd ℂ σ * z = z * starRingEnd ℂ (z - σ) := by
  have := mul_conj_of_norm_one z hz1
  rw [map_sub, mul_sub, this]; ring

theorem norm_one_sub_conj_mul (σ z : ℂ) (hz1 : ‖z‖ = 1) :
    ‖1 - starRingEnd ℂ σ * z‖ = ‖z - σ‖ := by
  rw [one_sub_conj_mul σ z hz1, norm_mul, hz1, Complex.norm_conj, one_mul]

theorem fejer_riesz : ∀ (n : ℕ) (q : ℂ[X]), q.natDegree = 2 * n → q.eval 0 ≠ 0 →
    (∀ z : ℂ, ‖z‖ = 1 → ∃ r : ℝ, 0 < r ∧ q.eval z = z ^ n * r) →
    ∃ G : ℂ[X], (∀ z : ℂ, ‖z‖ ≤ 1 → G.eval z ≠ 0) ∧
      ∀ z : ℂ, ‖z‖ = 1 → q.eval z = z ^ n * (‖G.eval z‖ ^ 2 : ℝ) := by
  intro n
  induction n with
  | zero =>
    intro q hdeg _ hcirc
    have hq : q = C (q.coeff 0) := eq_C_of_natDegree_eq_zero (by simpa using hdeg)
    obtain ⟨r, hr, h1⟩ := hcirc 1 (by simp)
    have hc : q.coeff 0 = r := by
      have := congrArg (eval 1) hq
      simpa [h1] using this.symm
    refine ⟨C (Real.sqrt r : ℂ), ?_, ?_⟩
    · intro z _
      simp only [eval_C, ne_eq, Complex.ofReal_eq_zero]
      exact (Real.sqrt_pos.2 hr).ne'
    · intro z hz
      rw [hq, hc]
      simp only [eval_C, pow_zero, one_mul, norm_real]
      rw [Real.norm_eq_abs, abs_of_nonneg (Real.sqrt_nonneg r), Real.sq_sqrt hr.le]
  | succ n ih =>
    intro q hdeg hq0 hcirc
    have hq_ne : q ≠ 0 := by intro h; simp [h] at hq0
    have hpos : 0 < q.degree := by
      rw [degree_eq_natDegree hq_ne]
      exact_mod_cast (by omega : 0 < q.natDegree)
    obtain ⟨ρ, hρ⟩ := Complex.exists_root hpos
    have hρ0 : ρ ≠ 0 := by rintro rfl; exact hq0 hρ
    have hρ1 : ‖ρ‖ ≠ 1 := by
      intro h
      obtain ⟨r, hr, h2⟩ := hcirc ρ h
      have h3 : (ρ ^ (n + 1) * r : ℂ) = 0 := by rw [← h2]; exact hρ
      have hr' : (r : ℂ) ≠ 0 := by exact_mod_cast hr.ne'
      exact mul_ne_zero (pow_ne_zero _ hρ0) hr' h3
    obtain ⟨σ, hσ0, hσ1, hσroot⟩ : ∃ σ : ℂ, σ ≠ 0 ∧ ‖σ‖ < 1 ∧ q.eval σ = 0 := by
      rcases lt_or_gt_of_ne hρ1 with h | h
      · exact ⟨ρ, hρ0, h, hρ⟩
      · refine ⟨1 / starRingEnd ℂ ρ, by simpa using hρ0, ?_,
          symm_root (n + 1) q hdeg hcirc ρ hρ0 hρ⟩
        simp only [one_div, norm_inv, Complex.norm_conj]
        exact inv_lt_one_of_one_lt₀ h
    have hσc : starRingEnd ℂ σ ≠ 0 := by simpa using hσ0
    obtain ⟨τ, hτdef⟩ : ∃ τ : ℂ, τ = 1 / starRingEnd ℂ σ := ⟨_, rfl⟩
    have hτroot : q.eval τ = 0 := by
      rw [hτdef]; exact symm_root (n + 1) q hdeg hcirc σ hσ0 hσroot
    have hτnorm : ‖τ‖ = ‖σ‖⁻¹ := by simp [hτdef]
    have hσpos : 0 < ‖σ‖ := norm_pos_iff.2 hσ0
    have hτσ : τ ≠ σ := by
      intro h
      have h1 : ‖σ‖⁻¹ = ‖σ‖ := by rw [← hτnorm, h]
      have h2 : 1 < ‖σ‖⁻¹ := one_lt_inv₀ hσpos |>.2 hσ1
      linarith
    have e1 := (mul_divByMonic_eq_iff_isRoot (p := q) (a := σ)).2 hσroot
    have hq'τ : (q /ₘ (X - C σ)).IsRoot τ := by
      have := congrArg (eval τ) e1
      rw [hτroot, eval_mul, eval_sub, eval_X, eval_C] at this
      rcases mul_eq_zero.1 this with h | h
      · exact absurd (sub_eq_zero.1 h) hτσ
      · exact h
    have e2 := (mul_divByMonic_eq_iff_isRoot (p := q /ₘ (X - C σ)) (a := τ)).2 hq'τ
    obtain ⟨q'', hfac⟩ : ∃ q'' : ℂ[X], q = (X - C σ) * ((X - C τ) * q'') :=
      ⟨_, by rw [e2, e1]⟩
    have hq''ne : q'' ≠ 0 := by rintro rfl; simp at hfac; exact hq_ne hfac
    have hdeg'' : q''.natDegree = 2 * n := by
      have := hfac ▸ hdeg
      rw [natDegree_mul (X_sub_C_ne_zero σ) (mul_ne_zero (X_sub_C_ne_zero τ) hq''ne),
        natDegree_mul (X_sub_C_ne_zero τ) hq''ne, natDegree_X_sub_C, natDegree_X_sub_C] at this
      omega
    set p : ℂ[X] := C (-starRingEnd ℂ σ) * ((X - C σ) * (X - C τ)) with hp
    set q₁ : ℂ[X] := C (-(starRingEnd ℂ σ)⁻¹) * q'' with hq₁
    have hab : (C (-starRingEnd ℂ σ) * C (-(starRingEnd ℂ σ)⁻¹) : ℂ[X]) = 1 := by
      rw [← C_mul]; simp [hσc]
    have hqpq : q = p * q₁ := by
      calc q = (C (-starRingEnd ℂ σ) * C (-(starRingEnd ℂ σ)⁻¹)) * ((X - C σ) * ((X - C τ) * q'')) := by
            rw [hab, one_mul]; exact hfac
        _ = p * q₁ := by rw [hp, hq₁]; ring
    have hdeg₁ : q₁.natDegree = 2 * n := by
      rw [hq₁, natDegree_C_mul (by simpa using hσc)]; exact hdeg''
    have hp0 : p.eval 0 * q₁.eval 0 ≠ 0 := by
      rw [← eval_mul, ← hqpq]; exact hq0
    have hq₁0 : q₁.eval 0 ≠ 0 := right_ne_zero_of_mul hp0
    have hpz : ∀ z : ℂ, ‖z‖ = 1 → p.eval z = z * ((‖z - σ‖ ^ 2 : ℝ) : ℂ) := by
      intro z hz1
      have h1 : p.eval z = (z - σ) * (1 - starRingEnd ℂ σ * z) := by
        rw [hp]
        simp only [eval_mul, eval_C, eval_sub, eval_X, hτdef]
        field_simp
        ring
      rw [h1, one_sub_conj_mul σ z hz1]
      have := Complex.mul_conj (z - σ)
      rw [Complex.normSq_eq_norm_sq] at this
      rw [← this]; ring
    have hsub : ∀ z : ℂ, ‖z‖ = 1 → ‖z - σ‖ ≠ 0 := by
      intro z hz1 h
      have : z = σ := sub_eq_zero.1 (norm_eq_zero.1 h)
      rw [this] at hz1; linarith
    obtain ⟨G₁, hG₁ne, hG₁⟩ := ih q₁ hdeg₁ hq₁0 (by
      intro z hz1
      obtain ⟨r, hr, hq⟩ := hcirc z hz1
      have hzne : z ≠ 0 := by intro h; simp [h] at hz1
      have hn : (0 : ℝ) < ‖z - σ‖ ^ 2 := by
        have := hsub z hz1
        positivity
      refine ⟨r / ‖z - σ‖ ^ 2, div_pos hr hn, ?_⟩
      have h1 := hq
      rw [hqpq, eval_mul, hpz z hz1] at h1
      have hn' : ((‖z - σ‖ ^ 2 : ℝ) : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
      rw [Complex.ofReal_div, mul_div_assoc', eq_div_iff hn']
      apply mul_left_cancel₀ hzne
      linear_combination h1)
    refine ⟨(1 - C (starRingEnd ℂ σ) * X) * G₁, ?_, ?_⟩
    · intro z hz
      rw [eval_mul]
      refine mul_ne_zero ?_ (hG₁ne z hz)
      simp only [eval_sub, eval_one, eval_mul, eval_C, eval_X]
      intro h
      have h1 : starRingEnd ℂ σ * z = 1 := by linear_combination -h
      have h2 : ‖starRingEnd ℂ σ * z‖ < 1 := by
        rw [norm_mul, Complex.norm_conj]
        calc ‖σ‖ * ‖z‖ ≤ ‖σ‖ * 1 := by gcongr
          _ < 1 := by linarith
      rw [h1] at h2; simp at h2
    · intro z hz1
      obtain ⟨r, hr, hq⟩ := hcirc z hz1
      rw [hqpq, eval_mul, hpz z hz1]
      have := hG₁ z hz1
      rw [this]
      simp only [eval_mul, eval_sub, eval_one, eval_C, eval_X, norm_mul]
      rw [norm_one_sub_conj_mul σ z hz1]
      push_cast
      ring

/-- The polynomial `F = sum_{t<N} a_t X^t`. -/
noncomputable def polyF (N : ℕ) (a : ℕ → ℂ) : ℂ[X] := ∑ t ∈ Finset.range N, C (a t) * X ^ t

/-- The reversed conjugate polynomial `sum_{t<N} conj(a_t) X^(N-1-t)`. -/
noncomputable def polyFt (N : ℕ) (a : ℕ → ℂ) : ℂ[X] :=
  ∑ t ∈ Finset.range N, C (starRingEnd ℂ (a t)) * X ^ (N - 1 - t)

theorem polyF_coeff (N : ℕ) (a : ℕ → ℂ) (j : ℕ) (hj : j < N) : (polyF N a).coeff j = a j := by
  simp only [polyF, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single j]
  · simp
  · intro b _ hb; simp [Ne.symm hb]
  · intro h; exact absurd (Finset.mem_range.2 hj) h

theorem polyF_natDegree (N : ℕ) (a : ℕ → ℂ) (hN : 1 ≤ N) (hlast : a (N - 1) ≠ 0) :
    (polyF N a).natDegree = N - 1 := by
  apply natDegree_eq_of_le_of_coeff_ne_zero
  · apply natDegree_sum_le_of_forall_le
    intro t ht
    have := Finset.mem_range.1 ht
    exact (natDegree_C_mul_X_pow_le _ _).trans (by omega)
  · rw [polyF_coeff N a (N - 1) (by omega)]; exact hlast

theorem polyFt_coeff_top (N : ℕ) (a : ℕ → ℂ) (hN : 1 ≤ N) :
    (polyFt N a).coeff (N - 1) = starRingEnd ℂ (a 0) := by
  simp only [polyFt, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single 0]
  · simp
  · intro b hb h0
    have := Finset.mem_range.1 hb
    simp only [ite_eq_right_iff]
    intro h; omega
  · intro h; exact absurd (Finset.mem_range.2 (by omega)) h

theorem polyFt_coeff_zero (N : ℕ) (a : ℕ → ℂ) (hN : 1 ≤ N) :
    (polyFt N a).coeff 0 = starRingEnd ℂ (a (N - 1)) := by
  simp only [polyFt, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single (N - 1)]
  · simp
  · intro b hb h0
    have := Finset.mem_range.1 hb
    simp only [ite_eq_right_iff]
    intro h; omega
  · intro h; exact absurd (Finset.mem_range.2 (by omega)) h

theorem polyFt_natDegree (N : ℕ) (a : ℕ → ℂ) (hN : 1 ≤ N) (hfirst : a 0 ≠ 0) :
    (polyFt N a).natDegree = N - 1 := by
  apply natDegree_eq_of_le_of_coeff_ne_zero
  · apply natDegree_sum_le_of_forall_le
    intro t ht
    exact (natDegree_C_mul_X_pow_le _ _).trans (by omega)
  · rw [polyFt_coeff_top N a hN]; simpa using hfirst

theorem eval_polyF (N : ℕ) (a : ℕ → ℂ) (z : ℂ) :
    (polyF N a).eval z = ∑ t ∈ Finset.range N, a t * z ^ t := by
  simp [polyF, eval_finsetSum]

theorem eval_polyFt (N : ℕ) (a : ℕ → ℂ) (z : ℂ) (hz1 : ‖z‖ = 1) :
    (polyFt N a).eval z = z ^ (N - 1) * starRingEnd ℂ (∑ t ∈ Finset.range N, a t * z ^ t) := by
  have hzne : z ≠ 0 := by intro h; simp [h] at hz1
  have hzz := mul_conj_of_norm_one z hz1
  simp only [polyFt, eval_finsetSum, eval_mul, eval_C, eval_pow, eval_X, map_sum, map_mul,
    map_pow, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro t ht
  have ht' := Finset.mem_range.1 ht
  have : z ^ (N - 1) = z ^ (N - 1 - t) * z ^ t := by rw [← pow_add]; congr 1; omega
  have h2 : z ^ t * starRingEnd ℂ z ^ t = 1 := by rw [← mul_pow, hzz, one_pow]
  calc starRingEnd ℂ (a t) * z ^ (N - 1 - t)
      = starRingEnd ℂ (a t) * z ^ (N - 1 - t) * (z ^ t * starRingEnd ℂ z ^ t) := by rw [h2, mul_one]
    _ = _ := by rw [this]; ring

theorem exists_outer (N : ℕ) (hN : 2 ≤ N) (a : ℕ → ℂ) (ha : ∀ t, ‖a t‖ = 1) :
    ∃ G : ℂ[X], (∀ z : ℂ, ‖z‖ ≤ 1 → G.eval z ≠ 0) ∧
      ∀ z : ℂ, ‖z‖ = 1 →
        ‖G.eval z‖ ^ 2 = 1 + ‖∑ t ∈ Finset.range N, a t * z ^ t‖ ^ 2 := by
  have ha0 : ∀ t, a t ≠ 0 := fun t h => by have := ha t; simp [h] at this
  have hF := polyF_natDegree N a (by omega) (ha0 _)
  have hFt := polyFt_natDegree N a (by omega) (ha0 _)
  have hFne : polyF N a ≠ 0 := by
    intro h; rw [h] at hF; simp at hF; omega
  have hFtne : polyFt N a ≠ 0 := by
    intro h; rw [h] at hFt; simp at hFt; omega
  set q : ℂ[X] := X ^ (N - 1) + polyF N a * polyFt N a with hq
  have hdeg : q.natDegree = 2 * (N - 1) := by
    have h1 : (polyF N a * polyFt N a).natDegree = 2 * (N - 1) := by
      rw [natDegree_mul hFne hFtne, hF, hFt]; ring
    rw [hq, natDegree_add_eq_right_of_natDegree_lt, h1]
    rw [natDegree_X_pow, h1]; omega
  have hq0 : q.eval 0 ≠ 0 := by
    rw [hq, eval_add, eval_mul, eval_pow, eval_X, zero_pow (by omega), zero_add,
      ← coeff_zero_eq_eval_zero, ← coeff_zero_eq_eval_zero, polyF_coeff N a 0 (by omega),
      polyFt_coeff_zero N a (by omega)]
    exact mul_ne_zero (ha0 _) (by simpa using ha0 _)
  have hqe : ∀ z : ℂ, ‖z‖ = 1 →
      q.eval z = z ^ (N - 1) * ((1 + ‖∑ t ∈ Finset.range N, a t * z ^ t‖ ^ 2 : ℝ) : ℂ) := by
    intro z hz1
    rw [hq, eval_add, eval_mul, eval_pow, eval_X, eval_polyF, eval_polyFt N a z hz1]
    have := Complex.mul_conj (∑ t ∈ Finset.range N, a t * z ^ t)
    rw [Complex.normSq_eq_norm_sq] at this
    push_cast at this ⊢
    rw [← this]; ring
  have hcirc : ∀ z : ℂ, ‖z‖ = 1 → ∃ r : ℝ, 0 < r ∧ q.eval z = z ^ (N - 1) * r :=
    fun z hz1 => ⟨_, by positivity, hqe z hz1⟩
  obtain ⟨G, hG0, hG⟩ := fejer_riesz (N - 1) q hdeg hq0 hcirc
  refine ⟨G, hG0, fun z hz1 => ?_⟩
  have h1 := hG z hz1
  rw [hqe z hz1] at h1
  have hzne : z ^ (N - 1) ≠ 0 := pow_ne_zero _ (by intro h; simp [h] at hz1)
  have h2 := mul_left_cancel₀ hzne h1
  exact_mod_cast h2.symm

theorem e_add (a b : ℝ) : e (a + b) = e a * e b := by
  simp only [e, ← Complex.exp_add]; congr 1; push_cast; ring

theorem e_zero : e 0 = 1 := by simp [e]

theorem norm_e (r : ℝ) : ‖e r‖ = 1 := by
  simp only [e]
  rw [Complex.norm_exp]
  simp

theorem conj_e (r : ℝ) : starRingEnd ℂ (e r) = e (-r) := by
  simp only [e, ← Complex.exp_conj, map_mul, map_ofNat, Complex.conj_ofReal, Complex.conj_I]
  congr 1; push_cast; ring

theorem continuous_e : Continuous e := by
  unfold e; fun_prop

theorem integral_e_int (k : ℤ) : ∫ θ in (0:ℝ)..1, e (k * θ) = if k = 0 then 1 else 0 := by
  by_cases hk : k = 0
  · simp [hk, e]
  · have hite : (if k = 0 then (1 : ℂ) else 0) = 0 := by simp [hk]
    rw [hite]
    have hc : (2 * Real.pi * I * k : ℂ) ≠ 0 := by
      simp [hk, Real.pi_ne_zero]
    have := integral_exp_mul_complex (a := (0:ℝ)) (b := 1) hc
    have h2 : ∀ θ : ℝ, e (k * θ) = Complex.exp ((2 * Real.pi * I * k : ℂ) * θ) := by
      intro θ; simp only [e]; congr 1; push_cast; ring
    simp_rw [h2]
    rw [this]
    simp only [Complex.ofReal_one, mul_one, Complex.ofReal_zero, mul_zero, Complex.exp_zero]
    rw [show (2 * Real.pi * I * k : ℂ) = k * (2 * Real.pi * I) by ring, Complex.exp_int_mul_two_pi_mul_I]
    simp

theorem integral_e_mul_conj (i j : ℕ) :
    ∫ θ in (0:ℝ)..1, e (i * θ) * starRingEnd ℂ (e (j * θ)) = if i = j then 1 else 0 := by
  have h : ∀ θ : ℝ, e (i * θ) * starRingEnd ℂ (e (j * θ)) = e (((i : ℤ) - j : ℤ) * θ) := by
    intro θ
    rw [conj_e, ← e_add]; congr 1; push_cast; ring
  simp_rw [h]
  rw [integral_e_int]
  simp [sub_eq_zero]

theorem bessel (n : ℕ) (g : ℝ → ℂ) (hg : Continuous g) :
    ∑ j ∈ Finset.range n, ‖∫ θ in (0:ℝ)..1, g θ * e (-(j * θ))‖ ^ 2 ≤
      ∫ θ in (0:ℝ)..1, ‖g θ‖ ^ 2 := by
  set c : ℕ → ℂ := fun j => ∫ θ in (0:ℝ)..1, g θ * e (-(j * θ)) with hc
  set P : ℝ → ℂ := fun θ => ∑ j ∈ Finset.range n, c j * e (j * θ) with hP
  have hPc : Continuous P := by
    rw [hP]
    exact continuous_finsetSum _ (fun j _ => continuous_const.mul (continuous_e.comp (by fun_prop)))
  have hX : ∀ f : ℝ → ℂ, Continuous f → IntervalIntegrable f MeasureTheory.volume 0 1 :=
    fun f hf => hf.intervalIntegrable _ _
  have hconjc : Continuous (fun θ => starRingEnd ℂ (g θ)) := Complex.continuous_conj.comp hg
  have hconjP : Continuous (fun θ => starRingEnd ℂ (P θ)) := Complex.continuous_conj.comp hPc
  -- pointwise expansion
  have hpt : ∀ θ : ℝ, (((‖g θ - P θ‖ ^ 2 : ℝ)) : ℂ) =
      g θ * starRingEnd ℂ (g θ) - g θ * starRingEnd ℂ (P θ) - P θ * starRingEnd ℂ (g θ)
        + P θ * starRingEnd ℂ (P θ) := by
    intro θ
    have := Complex.mul_conj (g θ - P θ)
    rw [Complex.normSq_eq_norm_sq] at this
    rw [← this, map_sub]; ring
  have I1 : ∫ θ in (0:ℝ)..1, g θ * starRingEnd ℂ (g θ) = ((∫ θ in (0:ℝ)..1, ‖g θ‖ ^ 2 : ℝ) : ℂ) := by
    rw [← intervalIntegral.integral_ofReal]
    refine intervalIntegral.integral_congr (fun θ _ => ?_)
    have := Complex.mul_conj (g θ)
    rw [Complex.normSq_eq_norm_sq] at this
    simpa using this
  have I2 : ∫ θ in (0:ℝ)..1, g θ * starRingEnd ℂ (P θ) =
      ((∑ j ∈ Finset.range n, ‖c j‖ ^ 2 : ℝ) : ℂ) := by
    have h1 : ∀ θ : ℝ, g θ * starRingEnd ℂ (P θ) =
        ∑ j ∈ Finset.range n, starRingEnd ℂ (c j) * (g θ * e (-(j * θ))) := by
      intro θ
      simp only [hP, map_sum, map_mul, conj_e, Finset.mul_sum]
      refine Finset.sum_congr rfl (fun j _ => ?_)
      ring
    simp_rw [h1]
    rw [intervalIntegral.integral_finsetSum]
    · push_cast
      refine Finset.sum_congr rfl (fun j _ => ?_)
      rw [intervalIntegral.integral_const_mul]
      have := Complex.mul_conj (c j)
      rw [Complex.normSq_eq_norm_sq] at this
      show starRingEnd ℂ (c j) * c j = _
      rw [mul_comm, this]; push_cast; rfl
    · intro j _
      exact (continuous_const.mul (hg.mul (continuous_e.comp (by fun_prop)))).intervalIntegrable _ _
  have I3 : ∫ θ in (0:ℝ)..1, P θ * starRingEnd ℂ (g θ) =
      ((∑ j ∈ Finset.range n, ‖c j‖ ^ 2 : ℝ) : ℂ) := by
    have h1 : ∀ θ : ℝ, P θ * starRingEnd ℂ (g θ) = starRingEnd ℂ (g θ * starRingEnd ℂ (P θ)) := by
      intro θ; rw [map_mul, Complex.conj_conj, mul_comm]
    simp_rw [h1]
    rw [intervalIntegral_conj, I2]
    simp
  have I4 : ∫ θ in (0:ℝ)..1, P θ * starRingEnd ℂ (P θ) =
      ((∑ j ∈ Finset.range n, ‖c j‖ ^ 2 : ℝ) : ℂ) := by
    have h1 : ∀ θ : ℝ, P θ * starRingEnd ℂ (P θ) = ∑ i ∈ Finset.range n, ∑ j ∈ Finset.range n,
        (c i * starRingEnd ℂ (c j)) * (e (i * θ) * starRingEnd ℂ (e (j * θ))) := by
      intro θ
      simp only [hP, map_sum, map_mul, Finset.sum_mul_sum]
      refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
      ring
    simp_rw [h1]
    have hcont : ∀ i j : ℕ, Continuous (fun θ : ℝ => (c i * starRingEnd ℂ (c j)) *
        (e (i * θ) * starRingEnd ℂ (e (j * θ)))) := by
      intro i j
      exact continuous_const.mul ((continuous_e.comp (by fun_prop)).mul
        (Complex.continuous_conj.comp (continuous_e.comp (by fun_prop))))
    rw [intervalIntegral.integral_finsetSum (fun i _ => continuous_finsetSum _
      (fun j _ => hcont i j) |>.intervalIntegrable _ _)]
    push_cast
    refine Finset.sum_congr rfl (fun i hi => ?_)
    rw [intervalIntegral.integral_finsetSum (fun j _ => (hcont i j).intervalIntegrable _ _)]
    simp_rw [intervalIntegral.integral_const_mul, integral_e_mul_conj]
    rw [Finset.sum_eq_single i]
    · have := Complex.mul_conj (c i)
      rw [Complex.normSq_eq_norm_sq] at this
      have hite : (if i = i then (1 : ℂ) else 0) = 1 := by simp
      rw [hite, mul_one, this]; push_cast; rfl
    · intro j _ hji; have hite : (if i = j then (1 : ℂ) else 0) = 0 := by simp [Ne.symm hji]
      rw [hite]; simp
    · intro h; exact absurd hi h
  have hcont1 : ∀ f : ℝ → ℂ, Continuous f → IntervalIntegrable f MeasureTheory.volume 0 1 :=
    fun f hf => hf.intervalIntegrable _ _
  have key : ((∫ θ in (0:ℝ)..1, ‖g θ - P θ‖ ^ 2 : ℝ) : ℂ) =
      ((∫ θ in (0:ℝ)..1, ‖g θ‖ ^ 2 : ℝ) : ℂ) - ((∑ j ∈ Finset.range n, ‖c j‖ ^ 2 : ℝ) : ℂ) := by
    rw [← intervalIntegral.integral_ofReal]
    simp_rw [hpt]
    rw [intervalIntegral.integral_add, intervalIntegral.integral_sub, intervalIntegral.integral_sub,
      I1, I2, I3, I4]
    · ring
    · exact hcont1 _ (hg.mul hconjc)
    · exact hcont1 _ (hg.mul hconjP)
    · exact hcont1 _ ((hg.mul hconjc).sub (hg.mul hconjP))
    · exact hcont1 _ (hPc.mul hconjc)
    · exact hcont1 _ (((hg.mul hconjc).sub (hg.mul hconjP)).sub (hPc.mul hconjc))
    · exact hcont1 _ (hPc.mul hconjP)
  have key' : (∫ θ in (0:ℝ)..1, ‖g θ - P θ‖ ^ 2) =
      (∫ θ in (0:ℝ)..1, ‖g θ‖ ^ 2) - ∑ j ∈ Finset.range n, ‖c j‖ ^ 2 := by
    exact_mod_cast key
  have hnn : 0 ≤ ∫ θ in (0:ℝ)..1, ‖g θ - P θ‖ ^ 2 :=
    intervalIntegral.integral_nonneg (by norm_num) (fun _ _ => by positivity)
  show ∑ j ∈ Finset.range n, ‖c j‖ ^ 2 ≤ _
  linarith

theorem circleMap_eq_e (θ : ℝ) : circleMap 0 1 (2 * Real.pi * θ) = e θ := by
  simp [circleMap, e]
  ring_nf

theorem integral_e_eq_circleAverage {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f : ℂ → E) : ∫ θ in (0:ℝ)..1, f (e θ) = Real.circleAverage f 0 1 := by
  have h2pi : (2 * Real.pi) ≠ 0 := by positivity
  simp_rw [← circleMap_eq_e]
  rw [intervalIntegral.integral_comp_mul_left (fun x => f (circleMap 0 1 x)) h2pi]
  simp [Real.circleAverage_def]

/-- Mean value property over `[0,1]`. -/
theorem mean_value_e (f : ℂ → ℂ) (hf : DiffContOnCl ℂ f (Metric.ball 0 1)) :
    ∫ θ in (0:ℝ)..1, f (e θ) = f 0 := by
  rw [integral_e_eq_circleAverage]
  have hf' : DiffContOnCl ℂ f (Metric.ball (0:ℂ) |(1:ℝ)|) := by simpa using hf
  have := hf'.circleAverage
  simpa using this

theorem mean_value_e' (f : ℂ → ℂ) (hf : DifferentiableOn ℂ f (Metric.closedBall 0 1)) :
    ∫ θ in (0:ℝ)..1, f (e θ) = f 0 := by
  apply mean_value_e
  apply DifferentiableOn.diffContOnCl
  rw [closure_ball _ one_ne_zero]
  exact hf

theorem e_pow (θ : ℝ) (k : ℕ) : e θ ^ k = e (k * θ) := by
  simp only [e, ← Complex.exp_nat_mul]; congr 1; push_cast; ring

theorem mean_value_e_pow (f : ℂ → ℂ) (hf : DifferentiableOn ℂ f (Metric.closedBall 0 1))
    (k : ℕ) (hk : 1 ≤ k) : ∫ θ in (0:ℝ)..1, f (e θ) * e (k * θ) = 0 := by
  have := mean_value_e' (fun z => f z * z ^ k) (hf.mul (differentiableOn_id.pow k))
  simp_rw [e_pow] at this
  rw [this]
  simp [zero_pow (by omega : k ≠ 0)]

theorem continuous_comp_e (f : ℂ → ℂ) (hf : DifferentiableOn ℂ f (Metric.closedBall 0 1)) :
    Continuous (fun θ : ℝ => f (e θ)) :=
  hf.continuousOn.comp_continuous continuous_e (fun θ => by simp [norm_e])

/-- The `j`-th Fourier coefficient on `[0,1]`. -/
noncomputable def cc (g : ℝ → ℂ) (j : ℕ) : ℂ := ∫ θ in (0:ℝ)..1, g θ * e (-(j * θ))

theorem bessel3 (g : ℝ → ℂ) (hg : Continuous g) :
    ‖cc g 0‖ ^ 2 + ‖cc g 1‖ ^ 2 + ‖cc g 2‖ ^ 2 ≤ ∫ θ in (0:ℝ)..1, ‖g θ‖ ^ 2 := by
  have := bessel 3 g hg
  simpa [Finset.sum_range_succ, cc, add_assoc] using this

theorem mvR (f : ℂ → ℂ) (hf : DifferentiableOn ℂ f (Metric.closedBall 0 1)) (k j : ℕ) (hkj : j < k) :
    ∫ θ in (0:ℝ)..1, f (e θ) * e (k * θ + -(j * θ)) = 0 := by
  have h1 : ∀ θ : ℝ, e (k * θ + -(j * θ)) = e (((k - j : ℕ) : ℝ) * θ) := by
    intro θ; congr 1; rw [Nat.cast_sub hkj.le]; ring
  simp_rw [h1]
  exact mean_value_e_pow f hf (k - j) (by omega)

theorem mvS (f : ℂ → ℂ) (hf : DifferentiableOn ℂ f (Metric.closedBall 0 1)) (j : ℕ) :
    ∫ θ in (0:ℝ)..1, f (e θ) * e (j * θ + -(j * θ)) = f 0 := by
  simp only [add_neg_cancel, e_zero, mul_one]
  exact mean_value_e' f hf

theorem mvT (f : ℂ → ℂ) (k j : ℕ) (hkj : k < j) :
    ∫ θ in (0:ℝ)..1, f (e θ) * e (k * θ + -(j * θ)) =
      cc (fun θ => f (e θ)) (j - k) := by
  unfold cc
  refine intervalIntegral.integral_congr (fun θ _ => ?_)
  simp only
  congr 2
  rw [Nat.cast_sub hkj.le]; ring

theorem quad_real (x1 y1 x2 y2 u v : ℝ) (huv : u ^ 2 + v ^ 2 = 1) :
    3 - 2 / 5 * u ≤ 2 + (x1 ^ 2 + y1 ^ 2) + (x2 ^ 2 + y2 ^ 2) + ((1 + x1) ^ 2 + y1 ^ 2)
      + ((x1 + x2 + u) ^ 2 + (y1 + y2 + v) ^ 2) := by
  nlinarith [sq_nonneg (x1 + (2 + u) / 5), sq_nonneg (y1 + v / 5),
    sq_nonneg (x2 - (1 - 2 * u) / 5), sq_nonneg (y2 + 2 * v / 5),
    sq_nonneg (x1 + (2 + u) / 5 + x2 - (1 - 2 * u) / 5),
    sq_nonneg (y1 + v / 5 + y2 + 2 * v / 5)]

theorem quad_ineq (a0 a1 a2 b1 b2 : ℂ) (h0 : ‖a0‖ = 1) (h1 : ‖a1‖ = 1) (h2 : ‖a2‖ = 1) :
    3 - 2 / 5 * (a0 * starRingEnd ℂ a1 ^ 2 * a2).re ≤
      1 + ‖b1‖ ^ 2 + ‖b2‖ ^ 2 + ‖a0‖ ^ 2 + ‖a1 + b1 * a0‖ ^ 2 + ‖a2 + b1 * a1 + b2 * a0‖ ^ 2 := by
  have c0 := mul_conj_of_norm_one a0 h0
  have c1 := mul_conj_of_norm_one a1 h1
  set β1 : ℂ := b1 * a0 * starRingEnd ℂ a1 with hβ1
  set β2 : ℂ := b2 * a0 ^ 2 * starRingEnd ℂ a1 ^ 2 with hβ2
  set w : ℂ := a0 * starRingEnd ℂ a1 ^ 2 * a2 with hw
  have nβ1 : ‖β1‖ = ‖b1‖ := by simp [hβ1, h0, h1]
  have nβ2 : ‖β2‖ = ‖b2‖ := by simp [hβ2, h0, h1]
  have nw : ‖w‖ = 1 := by simp [hw, h0, h1, h2]
  have e1 : a1 + b1 * a0 = a1 * (1 + β1) := by
    rw [hβ1]; linear_combination (-(b1 * a0)) * c1
  have e2 : a2 + b1 * a1 + b2 * a0 = (a1 ^ 2 * starRingEnd ℂ a0) * (w + β1 + β2) := by
    rw [hw, hβ1, hβ2]
    linear_combination (-(a2 + b2 * a0) * (a1 * starRingEnd ℂ a1 + 1) * (a0 * starRingEnd ℂ a0)
      - b1 * a1 * (a0 * starRingEnd ℂ a0)) * c1 + (-(a2 + b2 * a0) - b1 * a1) * c0
  have n1 : ‖a1 + b1 * a0‖ = ‖1 + β1‖ := by rw [e1, norm_mul, h1, one_mul]
  have n2 : ‖a2 + b1 * a1 + b2 * a0‖ = ‖w + β1 + β2‖ := by
    rw [e2, norm_mul]; simp [h0, h1]
  rw [n1, n2, ← nβ1, ← nβ2, h0]
  have key := quad_real β1.re β1.im β2.re β2.im w.re w.im (by
    have := nw
    rw [Complex.norm_def, Real.sqrt_eq_one, Complex.normSq_apply] at this
    nlinarith)
  have hs : ∀ z : ℂ, ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
    intro z; rw [Complex.sq_norm, Complex.normSq_apply]; ring
  rw [hs β1, hs β2, hs (1 + β1), hs (w + β1 + β2)]
  simp only [Complex.add_re, Complex.add_im, Complex.one_re, Complex.one_im]
  nlinarith [key]


/-- The tail `sum_{x<M} a_(3+x) z^x`. -/
noncomputable def Rfun (M : ℕ) (a : ℕ → ℂ) (z : ℂ) : ℂ := ∑ x ∈ Finset.range M, a (3 + x) * z ^ x

theorem sum_split (M : ℕ) (a : ℕ → ℂ) (z : ℂ) :
    ∑ t ∈ Finset.range (3 + M), a t * z ^ t = a 0 + a 1 * z + a 2 * z ^ 2 + z ^ 3 * Rfun M a z := by
  rw [Finset.sum_range_add]
  simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, Rfun, Finset.mul_sum]
  simp only [pow_zero, pow_one, zero_add, mul_one]
  congr 1
  refine Finset.sum_congr rfl (fun x _ => ?_)
  rw [pow_add]; ring

theorem differentiable_Rfun (M : ℕ) (a : ℕ → ℂ) : Differentiable ℂ (Rfun M a) := by
  unfold Rfun
  fun_prop

theorem energy_bound (M : ℕ) (a : ℕ → ℂ) (ha : ∀ t, ‖a t‖ = 1) (h : ℂ → ℂ)
    (hd : DifferentiableOn ℂ h (Metric.closedBall 0 1)) (h0 : h 0 = 1) :
    3 - 2 / 5 * (a 0 * starRingEnd ℂ (a 1) ^ 2 * a 2).re ≤
      (∫ θ in (0:ℝ)..1, ‖h (e θ)‖ ^ 2) +
        ∫ θ in (0:ℝ)..1, ‖h (e θ) * ∑ t ∈ Finset.range (3 + M), a t * e θ ^ t‖ ^ 2 := by
  set g1 : ℝ → ℂ := fun θ => h (e θ) with hg1
  set g2 : ℝ → ℂ := fun θ => h (e θ) * ∑ t ∈ Finset.range (3 + M), a t * e θ ^ t with hg2
  have hF : DifferentiableOn ℂ (fun z => h z * ∑ t ∈ Finset.range (3 + M), a t * z ^ t)
      (Metric.closedBall 0 1) := hd.mul (by fun_prop)
  have hg1c : Continuous g1 := continuous_comp_e h hd
  have hg2c : Continuous g2 := continuous_comp_e _ hF
  have hhR : DifferentiableOn ℂ (fun z => h z * Rfun M a z) (Metric.closedBall 0 1) :=
    hd.mul (differentiable_Rfun M a).differentiableOn
  have hz1 : DifferentiableOn ℂ (fun z => h z * z) (Metric.closedBall 0 1) :=
    hd.mul differentiableOn_id
  -- Bessel for both
  have B1 := bessel3 g1 hg1c
  have B2 := bessel3 g2 hg2c
  -- coefficients of g1
  have c10 : cc g1 0 = 1 := by
    unfold cc
    simp only [Nat.cast_zero, zero_mul, neg_zero, e_zero, mul_one]
    exact (mean_value_e' h hd).trans h0
  -- coefficients of g2 : pointwise decomposition
  have hdec : ∀ (j : ℕ) (θ : ℝ), g2 θ * e (-(j * θ)) =
      a 0 * (g1 θ * e (-(j * θ))) + a 1 * (g1 θ * e (1 * θ + -(j * θ))) +
      a 2 * (g1 θ * e (2 * θ + -(j * θ))) + (h (e θ) * Rfun M a (e θ)) * e (3 * θ + -(j * θ)) := by
    intro j θ
    have E1 : e (1 * θ + -(j * θ)) = e θ * e (-(j * θ)) := by rw [e_add, one_mul]
    have E2 : e (2 * θ + -(j * θ)) = e θ ^ 2 * e (-(j * θ)) := by rw [e_add, e_pow]; norm_num
    have E3 : e (3 * θ + -(j * θ)) = e θ ^ 3 * e (-(j * θ)) := by rw [e_add, e_pow]; norm_num
    rw [E1, E2, E3]
    simp only [hg2, hg1, sum_split]
    ring
  have hint : ∀ (j : ℕ), cc g2 j = a 0 * cc g1 j +
      a 1 * (∫ θ in (0:ℝ)..1, g1 θ * e (1 * θ + -(j * θ))) +
      a 2 * (∫ θ in (0:ℝ)..1, g1 θ * e (2 * θ + -(j * θ))) +
      ∫ θ in (0:ℝ)..1, (h (e θ) * Rfun M a (e θ)) * e (3 * θ + -(j * θ)) := by
    intro j
    unfold cc
    simp_rw [hdec]
    have ce0 : Continuous fun θ : ℝ => e (-(j * θ)) := continuous_e.comp (by fun_prop)
    have ce' : ∀ r s : ℝ, Continuous fun θ : ℝ => e (r * θ + -(s * θ)) :=
      fun r s => continuous_e.comp (by fun_prop)
    have hRc : Continuous fun θ : ℝ => h (e θ) * Rfun M a (e θ) := continuous_comp_e _ hhR
    have hT0 : Continuous fun θ : ℝ => a 0 * (g1 θ * e (-(j * θ))) :=
      continuous_const.mul (hg1c.mul ce0)
    have hT1 : Continuous fun θ : ℝ => a 1 * (g1 θ * e (1 * θ + -(j * θ))) :=
      continuous_const.mul (hg1c.mul (ce' _ _))
    have hT2 : Continuous fun θ : ℝ => a 2 * (g1 θ * e (2 * θ + -(j * θ))) :=
      continuous_const.mul (hg1c.mul (ce' _ _))
    have hT3 : Continuous fun θ : ℝ => (h (e θ) * Rfun M a (e θ)) * e (3 * θ + -(j * θ)) :=
      hRc.mul (ce' _ _)
    have hT01 : Continuous fun θ : ℝ => a 0 * (g1 θ * e (-(j * θ))) +
        a 1 * (g1 θ * e (1 * θ + -(j * θ))) := hT0.add hT1
    have hT012 : Continuous fun θ : ℝ => a 0 * (g1 θ * e (-(j * θ))) +
        a 1 * (g1 θ * e (1 * θ + -(j * θ))) + a 2 * (g1 θ * e (2 * θ + -(j * θ))) := hT01.add hT2
    rw [intervalIntegral.integral_add (hT012.intervalIntegrable _ _)
        (hT3.intervalIntegrable _ _),
      intervalIntegral.integral_add (hT01.intervalIntegrable _ _)
        (hT2.intervalIntegrable _ _),
      intervalIntegral.integral_add (hT0.intervalIntegrable _ _) (hT1.intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const_mul]
  have z1 : ∀ k j : ℕ, j < k → ∫ θ in (0:ℝ)..1, g1 θ * e (k * θ + -(j * θ)) = 0 :=
    fun k j hkj => mvR h hd k j hkj
  have zR : ∀ k j : ℕ, j < k →
      ∫ θ in (0:ℝ)..1, (h (e θ) * Rfun M a (e θ)) * e (k * θ + -(j * θ)) = 0 :=
    fun k j hkj => mvR (fun z => h z * Rfun M a z) hhR k j hkj
  have c20 : cc g2 0 = a 0 := by
    rw [hint 0, c10]
    have t1 := z1 1 0 (by norm_num)
    have t2 := z1 2 0 (by norm_num)
    have t3 := zR 3 0 (by norm_num)
    simp only [Nat.cast_one, Nat.cast_ofNat] at t1 t2 t3 ⊢
    rw [t1, t2, t3]; ring
  have c21 : cc g2 1 = a 0 * cc g1 1 + a 1 := by
    rw [hint 1]
    have t1 := mvS h hd 1
    have t2 := z1 2 1 (by norm_num)
    have t3 := zR 3 1 (by norm_num)
    simp only [Nat.cast_one, Nat.cast_ofNat] at t1 t2 t3 ⊢
    rw [t2, t3]
    have : ∫ θ in (0:ℝ)..1, g1 θ * e (1 * θ + -(1 * θ)) = 1 := t1.trans h0
    rw [this]; ring
  have c22 : cc g2 2 = a 0 * cc g1 2 + a 1 * cc g1 1 + a 2 := by
    rw [hint 2]
    have t1 := mvT h 1 2 (by norm_num)
    have t2 := mvS h hd 2
    have t3 := zR 3 2 (by norm_num)
    simp only [Nat.cast_one, Nat.cast_ofNat] at t1 t2 t3 ⊢
    rw [t3]
    have h1' : ∫ θ in (0:ℝ)..1, g1 θ * e (1 * θ + -(2 * θ)) = cc g1 1 := t1
    have h2' : ∫ θ in (0:ℝ)..1, g1 θ * e (2 * θ + -(2 * θ)) = 1 := t2.trans h0
    rw [h1', h2']; ring
  have Q := quad_ineq (a 0) (a 1) (a 2) (cc g1 1) (cc g1 2) (ha 0) (ha 1) (ha 2)
  rw [c10] at B1
  rw [c20, c21, c22] at B2
  have e1 : a 0 * cc g1 1 + a 1 = a 1 + cc g1 1 * a 0 := by ring
  have e2 : a 0 * cc g1 2 + a 1 * cc g1 1 + a 2 = a 2 + cc g1 1 * a 1 + cc g1 2 * a 0 := by ring
  rw [e1, e2] at B2
  have goal : 3 - 2 / 5 * (a 0 * starRingEnd ℂ (a 1) ^ 2 * a 2).re ≤
      (∫ θ in (0:ℝ)..1, ‖g1 θ‖ ^ 2) + ∫ θ in (0:ℝ)..1, ‖g2 θ‖ ^ 2 := by
    simp only [norm_one, one_pow] at B1 B2 Q ⊢
    linarith
  exact goal

theorem jensen_poly (G : ℂ[X]) (hG : ∀ z : ℂ, ‖z‖ ≤ 1 → G.eval z ≠ 0) :
    ∫ θ in (0:ℝ)..1, Real.log ‖G.eval (e θ)‖ = Real.log ‖G.eval 0‖ := by
  rw [integral_e_eq_circleAverage (fun z => Real.log ‖G.eval z‖)]
  have h1 : AnalyticOnNhd ℂ (fun z => G.eval z) (Metric.closedBall 0 |(1:ℝ)|) :=
    fun z _ => (G.differentiable.analyticAt z)
  have h2 : ∀ u ∈ Metric.closedBall (0:ℂ) |(1:ℝ)|, G.eval u ≠ 0 := by
    intro u hu
    apply hG
    simpa using hu
  have := AnalyticOnNhd.circleAverage_log_norm_of_ne_zero h1 h2
  simpa using this

theorem inner_bound (M : ℕ) (a : ℕ → ℂ) (ha : ∀ t, ‖a t‖ = 1) :
    Real.log (3 - 2 / 5 * (a 0 * starRingEnd ℂ (a 1) ^ 2 * a 2).re) ≤
      ∫ θ in (0:ℝ)..1, Real.log (1 + ‖∑ t ∈ Finset.range (3 + M), a t * e θ ^ t‖ ^ 2) := by
  obtain ⟨G, hGne, hG⟩ := exists_outer (3 + M) (by omega) a ha
  have hG0 : G.eval 0 ≠ 0 := hGne 0 (by simp)
  have hGn : 0 < ‖G.eval 0‖ := norm_pos_iff.2 hG0
  -- the integral of log W
  have hlog : ∫ θ in (0:ℝ)..1, Real.log (1 + ‖∑ t ∈ Finset.range (3 + M), a t * e θ ^ t‖ ^ 2) =
      2 * Real.log ‖G.eval 0‖ := by
    have h1 : ∀ θ : ℝ, Real.log (1 + ‖∑ t ∈ Finset.range (3 + M), a t * e θ ^ t‖ ^ 2) =
        2 * Real.log ‖G.eval (e θ)‖ := by
      intro θ
      rw [← hG (e θ) (norm_e θ), Real.log_pow]; norm_num
    simp_rw [h1]
    have hint : IntervalIntegrable (fun θ : ℝ => Real.log ‖G.eval (e θ)‖) MeasureTheory.volume 0 1 := by
      apply Continuous.intervalIntegrable
      apply Continuous.log (G.continuous.comp continuous_e).norm
      intro θ; exact norm_ne_zero_iff.2 (hGne _ (by simp [norm_e]))
    rw [intervalIntegral.integral_const_mul, jensen_poly G hGne]
  -- the multiplier
  set h : ℂ → ℂ := fun z => G.eval 0 / G.eval z with hh
  have hd : DifferentiableOn ℂ h (Metric.closedBall 0 1) := by
    apply DifferentiableOn.div (differentiableOn_const _) G.differentiable.differentiableOn
    intro z hz; exact hGne z (by simpa using hz)
  have h0 : h 0 = 1 := by simp [hh, hG0]
  have EB := energy_bound M a ha h hd h0
  have hpt : ∀ θ : ℝ, ‖h (e θ)‖ ^ 2 + ‖h (e θ) * ∑ t ∈ Finset.range (3 + M), a t * e θ ^ t‖ ^ 2 =
      ‖G.eval 0‖ ^ 2 := by
    intro θ
    have hne : G.eval (e θ) ≠ 0 := hGne _ (by simp [norm_e])
    have h1 : ‖h (e θ)‖ ^ 2 * ‖G.eval (e θ)‖ ^ 2 = ‖G.eval 0‖ ^ 2 := by
      rw [← mul_pow, ← norm_mul]; congr 2
      simp only [hh]; field_simp
    rw [norm_mul, mul_pow, ← h1, hG (e θ) (norm_e θ)]
    ring
  have hc1 : Continuous fun θ : ℝ => ‖h (e θ)‖ ^ 2 := (continuous_comp_e h hd).norm.pow 2
  have hF : DifferentiableOn ℂ (fun z => h z * ∑ t ∈ Finset.range (3 + M), a t * z ^ t)
      (Metric.closedBall 0 1) := hd.mul (by fun_prop)
  have hc2 : Continuous fun θ : ℝ => ‖h (e θ) * ∑ t ∈ Finset.range (3 + M), a t * e θ ^ t‖ ^ 2 :=
    (continuous_comp_e _ hF).norm.pow 2
  have hsum : (∫ θ in (0:ℝ)..1, ‖h (e θ)‖ ^ 2) +
      (∫ θ in (0:ℝ)..1, ‖h (e θ) * ∑ t ∈ Finset.range (3 + M), a t * e θ ^ t‖ ^ 2) =
      ‖G.eval 0‖ ^ 2 := by
    rw [← intervalIntegral.integral_add (hc1.intervalIntegrable _ _) (hc2.intervalIntegrable _ _)]
    simp_rw [hpt]
    simp
  rw [hsum] at EB
  rw [hlog]
  have hpos : 0 < 3 - 2 / 5 * (a 0 * starRingEnd ℂ (a 1) ^ 2 * a 2).re := by
    have : |(a 0 * starRingEnd ℂ (a 1) ^ 2 * a 2).re| ≤ 1 := by
      refine (Complex.abs_re_le_norm _).trans ?_
      simp [ha]
    have := (abs_le.1 this).2
    linarith
  calc Real.log (3 - 2 / 5 * (a 0 * starRingEnd ℂ (a 1) ^ 2 * a 2).re)
      ≤ Real.log (‖G.eval 0‖ ^ 2) := Real.log_le_log hpos EB
    _ = 2 * Real.log ‖G.eval 0‖ := by rw [Real.log_pow]; norm_num

/-- `r = (15 - sqrt 221) / 2`, the small root of `r^2 - 15 r + 1`. -/
noncomputable def rr : ℝ := (15 - Real.sqrt 221) / 2

theorem sqrt221_bounds : 14 < Real.sqrt 221 ∧ Real.sqrt 221 < 15 := by
  constructor
  · apply Real.lt_sqrt_of_sq_lt; norm_num
  · rw [Real.sqrt_lt' (by norm_num)]; norm_num

theorem rr_pos : 0 < rr := by
  have := sqrt221_bounds; unfold rr; linarith

theorem rr_lt_one : rr < 1 := by
  have h1 : 13 < Real.sqrt 221 := by
    apply Real.lt_sqrt_of_sq_lt; norm_num
  unfold rr; linarith

theorem rr_eq : (15 + Real.sqrt 221) / 10 * rr = 1 / 5 ∧
    (15 + Real.sqrt 221) / 10 * (1 + rr ^ 2) = 3 := by
  have hs : Real.sqrt 221 ^ 2 = 221 := Real.sq_sqrt (by norm_num)
  unfold rr
  constructor <;> nlinarith [hs]

theorem three_sub_eq (α : ℝ) :
    3 - 2 / 5 * (e α).re = (15 + Real.sqrt 221) / 10 * ‖1 - (rr : ℂ) * e α‖ ^ 2 := by
  obtain ⟨h1, h2⟩ := rr_eq
  have hn : ‖1 - (rr : ℂ) * e α‖ ^ 2 = (1 - rr * (e α).re) ^ 2 + (rr * (e α).im) ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply]
    simp; ring
  have hu : (e α).re ^ 2 + (e α).im ^ 2 = 1 := by
    have h := Complex.sq_norm (e α)
    rw [norm_e, Complex.normSq_apply] at h
    nlinarith [h]
  rw [hn]
  have h3 : (1 - rr * (e α).re) ^ 2 + (rr * (e α).im) ^ 2 = (1 + rr ^ 2) - 2 * rr * (e α).re := by
    linear_combination rr ^ 2 * hu
  rw [h3]
  linear_combination (-1 : ℝ) * h2 + 2 * (e α).re * h1

theorem norm_one_sub_e_int (k : ℤ) (φ : ℝ) :
    ‖1 - (rr : ℂ) * e (k * φ)‖ = ‖1 - (rr : ℂ) * e ((k.natAbs : ℝ) * φ)‖ := by
  rcases Int.natAbs_eq k with h | h
  · rw [← Int.cast_natCast (R := ℝ), ← h]
  · have : (k : ℝ) = -(k.natAbs : ℝ) := by exact_mod_cast h
    rw [this, neg_mul, ← conj_e]
    rw [← Complex.norm_conj]
    simp

theorem outer_integral (k : ℤ) (hk : k ≠ 0) :
    ∫ φ in (0:ℝ)..1, Real.log (3 - 2 / 5 * (e (k * φ)).re) = Real.log ((15 + Real.sqrt 221) / 10) := by
  set m := k.natAbs with hm
  set G : ℂ[X] := 1 - C (rr : ℂ) * X ^ m with hGdef
  have hGev : ∀ z : ℂ, G.eval z = 1 - (rr : ℂ) * z ^ m := by
    intro z; simp [hGdef]
  have hGne : ∀ z : ℂ, ‖z‖ ≤ 1 → G.eval z ≠ 0 := by
    intro z hz h
    rw [hGev] at h
    have h1 : (rr : ℂ) * z ^ m = 1 := by linear_combination -h
    have h2 : ‖(rr : ℂ) * z ^ m‖ < 1 := by
      rw [norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs, abs_of_pos rr_pos]
      calc rr * ‖z‖ ^ m ≤ rr * 1 :=
            mul_le_mul_of_nonneg_left (pow_le_one₀ (norm_nonneg _) hz) rr_pos.le
        _ < 1 := by linarith [rr_lt_one]
    rw [h1] at h2; simp at h2
  have hc : 0 < (15 + Real.sqrt 221) / 10 := by
    have := sqrt221_bounds; linarith
  have hnorm : ∀ φ : ℝ, ‖1 - (rr : ℂ) * e (k * φ)‖ = ‖G.eval (e φ)‖ := by
    intro φ
    rw [norm_one_sub_e_int, hGev, e_pow]
  have hpos : ∀ φ : ℝ, 0 < ‖G.eval (e φ)‖ := fun φ =>
    norm_pos_iff.2 (hGne _ (by simp [norm_e]))
  have h1 : ∀ φ : ℝ, Real.log (3 - 2 / 5 * (e (k * φ)).re) =
      Real.log ((15 + Real.sqrt 221) / 10) + 2 * Real.log ‖G.eval (e φ)‖ := by
    intro φ
    rw [three_sub_eq, hnorm, Real.log_mul hc.ne' (by have := hpos φ; positivity), Real.log_pow]
    norm_num
  simp_rw [h1]
  have hint : IntervalIntegrable (fun φ : ℝ => Real.log ‖G.eval (e φ)‖) MeasureTheory.volume 0 1 := by
    apply Continuous.intervalIntegrable
    exact Continuous.log (G.continuous.comp continuous_e).norm (fun φ => (hpos φ).ne')
  rw [intervalIntegral.integral_add intervalIntegrable_const (hint.const_mul 2),
    intervalIntegral.integral_const_mul, jensen_poly G hGne]
  have hm0 : m ≠ 0 := Int.natAbs_ne_zero.2 hk
  have : G.eval 0 = 1 := by simp [hGev, zero_pow hm0]
  rw [this]
  simp

theorem re_e_le_one (α : ℝ) : (e α).re ≤ 1 :=
  (Complex.re_le_norm _).trans (by rw [norm_e])

theorem three_sub_pos (α : ℝ) : 0 < 3 - 2 / 5 * (e α).re := by
  have := re_e_le_one α; linarith

theorem mass_bound (M : ℕ) (X : ℕ → ℤ) (hk : X 0 - 2 * X 1 + X 2 ≠ 0) :
    Real.log ((15 + Real.sqrt 221) / 10) ≤ ∫ φ in (0:ℝ)..1, ∫ θ in (0:ℝ)..1,
      Real.log (1 + ‖∑ t ∈ Finset.range (3 + M), e (t * θ + (X t : ℝ) * φ)‖ ^ 2) := by
  set k : ℤ := X 0 - 2 * X 1 + X 2 with hkdef
  have hcont : Continuous (fun p : ℝ × ℝ => Real.log (1 + ‖∑ t ∈ Finset.range (3 + M),
      e (t * p.2 + (X t : ℝ) * p.1)‖ ^ 2)) := by
    apply Continuous.log
    · have : Continuous fun p : ℝ × ℝ => ∑ t ∈ Finset.range (3 + M), e (t * p.2 + (X t : ℝ) * p.1) :=
        continuous_finsetSum _ (fun t _ => continuous_e.comp (by fun_prop))
      exact continuous_const.add (this.norm.pow 2)
    · intro p; positivity
  have hinner : Continuous (fun φ : ℝ => ∫ θ in (0:ℝ)..1,
      Real.log (1 + ‖∑ t ∈ Finset.range (3 + M), e (t * θ + (X t : ℝ) * φ)‖ ^ 2)) :=
    intervalIntegral.continuous_parametric_intervalIntegral_of_continuous
      (f := fun φ θ => Real.log (1 + ‖∑ t ∈ Finset.range (3 + M), e (t * θ + (X t : ℝ) * φ)‖ ^ 2))
      hcont continuous_const
  have hlow : Continuous (fun φ : ℝ => Real.log (3 - 2 / 5 * (e (k * φ)).re)) :=
    Continuous.log (continuous_const.sub (continuous_const.mul
      (Complex.continuous_re.comp (continuous_e.comp (by fun_prop))))) (fun φ => (three_sub_pos _).ne')
  rw [← outer_integral k hk]
  apply intervalIntegral.integral_mono_on (by norm_num) (hlow.intervalIntegrable _ _)
    (hinner.intervalIntegrable _ _)
  intro φ _
  set a : ℕ → ℂ := fun t => e ((X t : ℝ) * φ) with ha
  have hna : ∀ t, ‖a t‖ = 1 := fun t => norm_e _
  have IB := inner_bound M a hna
  have hw : a 0 * starRingEnd ℂ (a 1) ^ 2 * a 2 = e (k * φ) := by
    simp only [ha, conj_e, hkdef]
    rw [pow_two, ← e_add, ← e_add, ← e_add]
    congr 1; push_cast; ring
  rw [hw] at IB
  have hsum : ∀ θ : ℝ, ∑ t ∈ Finset.range (3 + M), a t * e θ ^ t =
      ∑ t ∈ Finset.range (3 + M), e (t * θ + (X t : ℝ) * φ) := by
    intro θ
    refine Finset.sum_congr rfl (fun t _ => ?_)
    rw [e_pow, ← e_add, add_comm]
  simp_rw [hsum] at IB
  exact IB



/-- Scan a Boolean predicate along the orbit for `f` steps starting at time `j`, state `y`. -/
def scan (P : ℕ → ℕ → Bool) : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => true
  | f + 1, j, y => P j y && scan P f (j + 1) (collatzT y)

theorem scan_spec (P : ℕ → ℕ → Bool) : ∀ (f j y : ℕ), scan P f j y = true →
    ∀ i, i < f → P (j + i) (collatzT^[i] y) = true := by
  intro f
  induction f with
  | zero => intro j y _ i hi; omega
  | succ f ih =>
    intro j y h i hi
    simp only [scan, Bool.and_eq_true] at h
    cases i with
    | zero => simpa using h.1
    | succ i =>
      have := ih (j + 1) (collatzT y) h.2 i (by omega)
      rw [Function.iterate_succ_apply, show j + (i + 1) = j + 1 + i by ring]
      exact this

theorem x_add (n a b : ℕ) : x n (a + b) = collatzT^[b] (x n a) := by
  simp only [x]; rw [add_comm, Function.iterate_add_apply]

theorem scan_x (P : ℕ → ℕ → Bool) (n f j : ℕ) (h : scan P f j (x n j) = true) :
    ∀ i, i < f → P (j + i) (x n (j + i)) = true := by
  intro i hi
  rw [x_add]
  exact scan_spec P f j (x n j) h i hi

theorem x_succ (n t : ℕ) : x n (t + 1) = collatzT (x n t) := by
  simp only [x]; rw [Function.iterate_succ_apply']

theorem growth (n : ℕ) : ∀ t, 2 ^ t * (x n t + 1) ≤ 3 ^ t * (n + 1) := by
  intro t
  induction t with
  | zero => simp [x]
  | succ t ih =>
    rw [x_succ]
    unfold collatzT
    split_ifs with h
    · obtain ⟨y, hy⟩ : ∃ y, x n t = 2 * y := ⟨x n t / 2, by omega⟩
      rw [hy] at ih ⊢
      have h2 : 2 * y / 2 = y := by omega
      rw [h2]
      calc 2 ^ (t + 1) * (y + 1) = 2 ^ t * (2 * y + 2) := by ring
        _ ≤ 2 ^ t * (3 * (2 * y + 1)) := by gcongr; omega
        _ = 3 * (2 ^ t * (2 * y + 1)) := by ring
        _ ≤ 3 * (3 ^ t * (n + 1)) := by gcongr
        _ = 3 ^ (t + 1) * (n + 1) := by ring
    · obtain ⟨y, hy⟩ : ∃ y, x n t = 2 * y + 1 := ⟨x n t / 2, by omega⟩
      rw [hy] at ih ⊢
      have h2 : (3 * (2 * y + 1) + 1) / 2 = 3 * y + 2 := by omega
      rw [h2]
      calc 2 ^ (t + 1) * (3 * y + 2 + 1) = 3 * (2 ^ t * (2 * y + 1 + 1)) := by ring
        _ ≤ 3 * (3 ^ t * (n + 1)) := by gcongr
        _ = 3 ^ (t + 1) * (n + 1) := by ring

theorem sigma_le_of_check (n j B : ℕ) (h : ¬ 2 ^ ((B + 2 * j) / 3 + 1) ∣ x n j + 1) :
    sigma n j ≤ B := by
  by_contra hcon
  have hcon := not_le.1 hcon
  have hd : (B + 2 * j) / 3 + 1 ≤ depth n j := by
    unfold sigma at hcon
    omega
  apply h
  exact (pow_dvd_pow 2 hd).trans (by unfold depth; exact pow_padicValNat_dvd)

theorem sigma_tail (n D T : ℕ) (hD : 2 ≤ D) (hT : (n + 1) ^ 3 * 27 ^ T ≤ 2 ^ (D - 2) * 32 ^ T) :
    ∀ j, T ≤ j → sigma n j ≤ (D : ℤ) - 2 := by
  intro j hj
  by_contra hcon
  have hcon := not_le.1 hcon
  set d := depth n j with hd
  have h3 : D - 1 + 2 * j ≤ 3 * d := by
    unfold sigma at hcon
    omega
  have h1 : 2 ^ d ≤ x n j + 1 := by
    apply Nat.le_of_dvd (by omega)
    unfold depth at hd; rw [hd]; exact pow_padicValNat_dvd
  have h2 : 2 ^ (d + j) ≤ 3 ^ j * (n + 1) := by
    calc 2 ^ (d + j) = 2 ^ d * 2 ^ j := by rw [pow_add]
      _ ≤ (x n j + 1) * 2 ^ j := by gcongr
      _ = 2 ^ j * (x n j + 1) := by ring
      _ ≤ 3 ^ j * (n + 1) := growth n j
  have h4 : 2 ^ (3 * (d + j)) ≤ 27 ^ j * (n + 1) ^ 3 := by
    calc 2 ^ (3 * (d + j)) = (2 ^ (d + j)) ^ 3 := by rw [pow_mul']
      _ ≤ (3 ^ j * (n + 1)) ^ 3 := by gcongr
      _ = 27 ^ j * (n + 1) ^ 3 := by rw [mul_pow, ← pow_mul, mul_comm j 3, pow_mul]; norm_num
  have h5 : 2 ^ (D - 1) * 32 ^ j ≤ 2 ^ (3 * (d + j)) := by
    calc 2 ^ (D - 1) * 32 ^ j = 2 ^ (D - 1 + 5 * j) := by
          rw [pow_add, pow_mul]; norm_num
      _ ≤ 2 ^ (3 * (d + j)) := Nat.pow_le_pow_right (by norm_num) (by omega)
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le hj
  have h6 : (n + 1) ^ 3 * 27 ^ (T + r) ≤ 2 ^ (D - 2) * 32 ^ (T + r) := by
    calc (n + 1) ^ 3 * 27 ^ (T + r) = ((n + 1) ^ 3 * 27 ^ T) * 27 ^ r := by rw [pow_add]; ring
      _ ≤ (2 ^ (D - 2) * 32 ^ T) * 27 ^ r := by gcongr
      _ ≤ (2 ^ (D - 2) * 32 ^ T) * 32 ^ r := by gcongr; norm_num
      _ = 2 ^ (D - 2) * 32 ^ (T + r) := by rw [pow_add]; ring
  have h7 : 2 ^ (D - 1) = 2 * 2 ^ (D - 2) := by
    rw [← pow_succ']; congr 1; omega
  have hpos : 0 < 2 ^ (D - 2) * 32 ^ (T + r) := by positivity
  have := h5.trans h4
  rw [h7] at this
  nlinarith [this, h6, hpos]

theorem padicValNat_two_mul (D m : ℕ) (hm : m % 2 = 1) : padicValNat 2 (2 ^ D * m) = D := by
  have hm0 : m ≠ 0 := by omega
  rw [padicValNat.mul (by positivity) hm0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by omega)]
  simp

theorem isPd_of_scan (n t T B : ℕ) (hs : sigma n t = B) (htT : t ≤ T)
    (hscan : scan (fun j y => !decide (2 ^ ((B + 2 * j) / 3 + 1) ∣ y + 1)) (T - t) t (x n t) = true)
    (htail : ∀ j, T ≤ j → sigma n j ≤ B) : IsPd n t := by
  intro j hj
  rw [hs]
  by_cases hjT : j < T
  · have := scan_x _ n (T - t) t hscan (j - t) (by omega)
    rw [show t + (j - t) = j by omega] at this
    apply sigma_le_of_check
    simpa using this
  · exact htail j (by omega)

theorem mass_one (n : ℕ) : mass n 1 = Real.log 2 := by
  have h : ∀ θ φ : ℝ, massIntegrand n 1 θ φ = Real.log 2 := by
    intro θ φ
    simp only [massIntegrand, Finset.range_one, Finset.sum_singleton, Nat.cast_zero, zero_mul,
      zero_add, norm_e]
    norm_num
  simp [mass, h]

theorem log_gt_third : 1 / 3 < Real.log ((15 + Real.sqrt 221) / 20) := by
  have hs : 14 < Real.sqrt 221 := by
    apply Real.lt_sqrt_of_sq_lt; norm_num
  have hy : (29 : ℝ) / 20 < (15 + Real.sqrt 221) / 20 := by linarith
  have h1 : Real.exp (1 / 3) < (15 + Real.sqrt 221) / 20 := by
    have he : Real.exp 1 < 2.7182818286 := Real.exp_one_lt_d9
    have h3 : Real.exp (1 / 3) ^ 3 = Real.exp 1 := by
      rw [← Real.exp_nat_mul]; norm_num
    have hpos : 0 < Real.exp (1 / 3) := Real.exp_pos _
    by_contra hcon
    have hle : (15 + Real.sqrt 221) / 20 ≤ Real.exp (1 / 3) := not_lt.1 hcon
    have : ((29 : ℝ) / 20) ^ 3 ≤ Real.exp (1 / 3) ^ 3 := by
      apply pow_le_pow_left₀ (by norm_num); linarith
    rw [h3] at this
    norm_num at this
    linarith
  exact (Real.lt_log_iff_exp_lt (by linarith)).2 h1


theorem mass_ge (n D : ℕ) (hD : 1 ≤ D)
    (hk : (x n 0 : ℤ) - 2 * x n 1 + x n 2 ≠ 0) :
    Real.log ((15 + Real.sqrt 221) / 10) ≤ mass n (D + 2) := by
  have := mass_bound (D - 1) (fun t => (x n t : ℤ)) hk
  rw [show 3 + (D - 1) = D + 2 by omega] at this
  simpa [mass, massIntegrand] using this

theorem mass_increment (n D : ℕ) (hD : 1 ≤ D)
    (hk : (x n 0 : ℤ) - 2 * x n 1 + x n 2 ≠ 0) :
    Real.log ((15 + Real.sqrt 221) / 20) ≤ mass n (D + 2) - mass n 1 := by
  have h1 := mass_ge n D hD hk
  rw [mass_one]
  have hs : 0 < Real.sqrt 221 := Real.sqrt_pos.2 (by norm_num)
  have : Real.log ((15 + Real.sqrt 221) / 20) =
      Real.log ((15 + Real.sqrt 221) / 10) - Real.log 2 := by
    rw [← Real.log_div (by positivity) (by norm_num)]
    congr 1; ring
  linarith

theorem pair_of_checks (D n clr T : ℕ) (hD : 2 ≤ D) (hn : 0 < n)
    (hrun : ∀ j, j < D → x n j % 2 = 1) (hend : x n D % 2 = 0) (hnext : x n (D + 1) % 2 = 1)
    (hd0 : depth n 0 = D) (hd1 : depth n (D + 1) = D)
    (hpd0 : IsPd n 0) (hpd1 : IsPd n (D + 1)) (hclr : clearance D 1 = clr)
    (hk : (x n 0 : ℤ) - 2 * x n 1 + x n 2 ≠ 0)
    (hT1 : x n T = 1) (hT2 : ∀ j, j < T → x n j ≠ 1) : PairData D n clr T := by
  have hgap : evenGap n 0 (D + 1) = 1 := by
    unfold evenGap; rw [hd0]; omega
  refine ⟨hn, ⟨?_, Or.inl rfl⟩, hpd0, ⟨hnext, Or.inr (by simpa using hend)⟩, hpd1, ?_, hd0, hd1,
    hrun, ?_, hgap, by rw [hgap]; exact hclr, mass_increment n D (by omega) hk, log_gt_third,
    hT1, hT2⟩
  · exact hrun 0 (by omega)
  · intro t ht0 ht1 ⟨⟨hodd, hprev⟩, _⟩
    by_cases hlt : t < D
    · rcases hprev with h | h
      · omega
      · have := hrun (t - 1) (by omega); omega
    · have : t = D := by omega
      subst this; omega
  · intro j hj1 hj2
    have : j = D := by omega
    subst this; exact hend

theorem pair16 : PairData 16 9785245695 46 268 := by
  have hx16 : x 9785245695 16 % 2 = 0 := by decide +kernel
  have hx17 : x 9785245695 17 = 3213674479615 := by decide +kernel
  have hd0 : depth 9785245695 0 = 16 := by
    show padicValNat 2 (9785245695 + 1) = 16
    rw [show 9785245695 + 1 = 2 ^ 16 * 149311 by norm_num]
    exact padicValNat_two_mul 16 149311 (by norm_num)
  have hd1 : depth 9785245695 17 = 16 := by
    unfold depth
    rw [hx17, show 3213674479615 + 1 = 2 ^ 16 * 49036781 by norm_num]
    exact padicValNat_two_mul 16 49036781 (by norm_num)
  have hT : (9785245695 + 1) ^ 3 * 27 ^ 640 ≤ 2 ^ (16 - 2) * 32 ^ 640 := by decide +kernel
  have htail := sigma_tail 9785245695 16 640 (by norm_num) hT
  apply pair_of_checks 16 9785245695 46 268 (by norm_num) (by norm_num)
  · intro j hj
    have := scan_x (fun _ y => decide (y % 2 = 1)) 9785245695 16 0 (by decide +kernel) j hj
    simpa using this
  · exact hx16
  · rw [hx17]
  · exact hd0
  · exact hd1
  · refine isPd_of_scan 9785245695 0 640 (3 * 16) (by unfold sigma; rw [hd0]; norm_num) (by norm_num)
      (by decide +kernel) ?_
    intro j hj
    have := htail j hj
    simp only [Nat.cast_ofNat] at this ⊢
    omega
  · refine isPd_of_scan 9785245695 17 640 (16 - 2) (by unfold sigma; rw [hd1]; norm_num) (by norm_num)
      (by decide +kernel) ?_
    intro j hj
    have := htail j hj
    simp only [Nat.cast_ofNat] at this ⊢
    omega
  · norm_num [clearance]
  · decide +kernel
  · decide +kernel
  · intro j hj
    have := scan_x (fun _ y => decide (y ≠ 1)) 9785245695 268 0 (by decide +kernel) j hj
    simpa using this

theorem pair64 : PairData 64 28421783759099645432693444557934690303 190 1193 := by
  have hx64 : x 28421783759099645432693444557934690303 64 % 2 = 0 := by decide +kernel
  have hx65 : x 28421783759099645432693444557934690303 65 = 2645220713409284897493309986805374120817820958719 := by decide +kernel
  have hd0 : depth 28421783759099645432693444557934690303 0 = 64 := by
    show padicValNat 2 (28421783759099645432693444557934690303 + 1) = 64
    rw [show 28421783759099645432693444557934690303 + 1 = 2 ^ 64 * 1540747984876453119 by norm_num]
    exact padicValNat_two_mul 64 1540747984876453119 (by norm_num)
  have hd1 : depth 28421783759099645432693444557934690303 65 = 64 := by
    unfold depth
    rw [hx65, show 2645220713409284897493309986805374120817820958719 + 1 = 2 ^ 64 * 143397702209100129805880471045 by norm_num]
    exact padicValNat_two_mul 64 143397702209100129805880471045 (by norm_num)
  have hT : (28421783759099645432693444557934690303 + 1) ^ 3 * 27 ^ 2176 ≤ 2 ^ (64 - 2) * 32 ^ 2176 := by decide +kernel
  have htail := sigma_tail 28421783759099645432693444557934690303 64 2176 (by norm_num) hT
  apply pair_of_checks 64 28421783759099645432693444557934690303 190 1193 (by norm_num) (by norm_num)
  · intro j hj
    have := scan_x (fun _ y => decide (y % 2 = 1)) 28421783759099645432693444557934690303 64 0 (by decide +kernel) j hj
    simpa using this
  · exact hx64
  · rw [hx65]
  · exact hd0
  · exact hd1
  · refine isPd_of_scan 28421783759099645432693444557934690303 0 2176 (3 * 64) (by unfold sigma; rw [hd0]; norm_num) (by norm_num)
      (by decide +kernel) ?_
    intro j hj
    have := htail j hj
    simp only [Nat.cast_ofNat] at this ⊢
    omega
  · refine isPd_of_scan 28421783759099645432693444557934690303 65 2176 (64 - 2) (by unfold sigma; rw [hd1]; norm_num) (by norm_num)
      (by decide +kernel) ?_
    intro j hj
    have := htail j hj
    simp only [Nat.cast_ofNat] at this ⊢
    omega
  · norm_num [clearance]
  · decide +kernel
  · decide +kernel
  · intro j hj
    have := scan_x (fun _ y => decide (y ≠ 1)) 28421783759099645432693444557934690303 1193 0 (by decide +kernel) j hj
    simpa using this

/-- Claim L3743. -/
theorem claim : statement := ⟨pair16, pair64⟩

end Collatz.L3743
