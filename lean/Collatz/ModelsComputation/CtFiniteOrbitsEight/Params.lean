import Collatz.ModelsComputation.CtFiniteOrbitsEight.ParamsGood

/-!
# Source parameters exist

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. Sections 1-2 of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators` choose the
parameters in a fixed order, and `exists_good` follows it: the target ratio
`ρ = (D₀² + D₀ + 1) / (D₀² + 1)` and the window unit `w` with
`ρ + 3 w = 1 + 1 / D₀`; an exponent `n ≥ 2` with `D₀ ρ^(n-1) w` above the
width of the root coefficients; the coefficients `u_i = C_i e_i`,
`C_i ≡ 1 [MOD D₀]`, increasing with every root ratio `u_i / (D₀ ρ^(n-1))` in
`(ρ + w, ρ + 2 w)`; the nonresonance gap `c₀` and a neighborhood of `ρ` on
which every ratio `(u / D₀) θ^(a-n+1)` with `u ≤ D₀ 2^n` moves by less than
`min(c₀, w) / 2`; and finally, by `PrimeIntervals`, primes `q < p` above every
constant with `θ = p / q` in that neighborhood and below `ρ + w / 2`.
`good_of` then gives every clause of `Good`.
-/

namespace Collatz.CtFiniteOrbits

theorem exists_good (hpi : PrimeIntervals) {P : FracProg} (hP : P.WF) :
    ∃ σ : SrcParams, Good P σ := by
  set D := D0 P with hDdef
  have hD : 0 < D := D0_pos hP
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have hfr : ∀ f ∈ P, 0 < f.1 ∧ f.2 ∣ D * f.1 := fun f hf =>
    ⟨(hP f hf).1, snd_dvd_D0_mul hf⟩
  have he : ∀ f ∈ P, 0 < rootE D f := fun f hf =>
    Nat.div_pos (Nat.le_of_dvd (Nat.mul_pos hD (hP f hf).1) (hfr f hf).2) (hP f hf).2
  -- The target ratio `ρ` and the window unit `w`.
  have hw := win_pos hD
  have hρ1 := one_lt_rho hD
  have hρw := rho_add hD
  have h3w := three_win_le hD
  have hρ2 := rho_add_le_two hD
  set ρ := rho D with hρdef
  set w := win D with hwdef
  -- The exponent `n`: the window `D ρ^(n-1) w` holds every root coefficient.
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt ((1 + rootSum D P) / (D * w)) hρ1
  set n := k + 2 with hndef
  have hn : 2 ≤ n := by omega
  set T : ℝ := D * ρ ^ (n - 1) with hTdef
  have hT0 : 0 < T := by positivity
  have hT : 1 + (rootSum D P : ℝ) ≤ T * w := by
    have h1 : ρ ^ k ≤ ρ ^ (n - 1) := pow_le_pow_right₀ hρ1.le (by omega)
    have h2 := hk.trans_le h1
    rw [div_lt_iff₀ (by positivity)] at h2
    have h3 : T * w = ρ ^ (n - 1) * (D * w) := by rw [hTdef]; ring
    linarith
  -- The root coefficients: every root ratio `u / T` lies in `(ρ + w, ρ + 2 w)`.
  set lo := ⌈T * (ρ + w)⌉₊ with hlodef
  set us := mkUs D lo P with husdef
  have hus : ∀ u ∈ us, T * (ρ + w) < u ∧ (u : ℝ) < T * (ρ + 2 * w) := by
    intro u hu
    obtain ⟨h1, h2⟩ := mkUs_bounds hD he lo u hu
    have h3 : T * (ρ + w) ≤ lo := Nat.le_ceil _
    have h4 : (lo : ℝ) < T * (ρ + w) + 1 := Nat.ceil_lt_add_one (by positivity)
    have h1' : (lo : ℝ) < u := by exact_mod_cast h1
    have h2' : (u : ℝ) ≤ lo + rootSum D P := by exact_mod_cast h2
    have h5 : T * (ρ + 2 * w) = T * (ρ + w) + T * w := by ring
    constructor <;> linarith
  set U0 := D * 2 ^ n with hU0def
  have hU0 : 0 < U0 := by positivity
  have hTU : T * (ρ + 2 * w) ≤ (U0 : ℝ) := by
    have h1 : ρ ^ (n - 1) ≤ 2 ^ (n - 1) := pow_le_pow_left₀ (by linarith) (by linarith) _
    have h2 : (2 : ℝ) ^ n = 2 ^ (n - 1) * 2 := by
      rw [← pow_succ, Nat.sub_add_cancel (by omega)]
    rw [hTdef, hU0def]
    push_cast
    rw [h2]
    have h3 : 0 ≤ ρ + 2 * w := by linarith
    calc (D : ℝ) * ρ ^ (n - 1) * (ρ + 2 * w) ≤ D * 2 ^ (n - 1) * (ρ + 2 * w) := by gcongr
      _ ≤ D * 2 ^ (n - 1) * 2 := by gcongr; linarith
      _ = _ := by ring
  have husU : ∀ u ∈ us, u < U0 := by
    intro u hu
    have : (u : ℝ) < U0 := (hus u hu).2.trans_le hTU
    exact_mod_cast this
  -- The gap and the perturbation neighborhood.
  set c0 := gap0 D n with hc0def
  have hc0 := gap0_pos hD n
  set τ := min c0 w / 2 with hτdef
  have hτ : 0 < τ := by positivity
  have hτc : τ ≤ c0 / 2 := by
    have := min_le_left c0 w
    rw [hτdef]
    linarith
  have hτw : τ ≤ w / 2 := by
    have := min_le_right c0 w
    rw [hτdef]
    linarith
  obtain ⟨ε, hε, hpert⟩ :=
    exists_pert n (by linarith : (0 : ℝ) < ρ) (tol := τ * D / U0) (by positivity)
  -- The scale.
  set Q := ⌈1 / (c0 / 2)⌉₊ * U0 + U0 + ⌈4 / (c0 / 2)⌉₊ + ⌈4 / w⌉₊ + D +
    (P.map Prod.fst).sum + (P.map Prod.snd).sum + us.sum with hQdef
  obtain ⟨p, q, hp, hq, hQq, hθ1, hθ2⟩ :=
    exists_prime_pair hpi (N := rhoNum D) (b := rhoDen D) (by unfold rhoDen; omega)
      (by unfold rhoDen rhoNum; omega) (lt_min hε (half_pos hw)) Q
  have hq0' : (0 : ℝ) < q := by exact_mod_cast hq.pos
  set θ : ℝ := (p : ℝ) / q with hθdef
  have hθ : ρ < θ := hθ1
  have hθ2' : θ < ρ + min ε (w / 2) := hθ2
  have hθw : θ < ρ + w / 2 := by
    have := min_le_right ε (w / 2)
    linarith
  have hθε : |θ - ρ| < ε := by
    rw [abs_sub_lt_iff]
    have := min_le_left ε (w / 2)
    constructor <;> linarith
  -- Every ratio with `u ≤ U0` moves by less than `τ` from `ρ` to `θ`.
  have hpertR : ∀ u a, u ≤ U0 → a ≤ n → |ratio D n u a θ - ratio D n u a ρ| < τ := by
    intro u a hu ha
    have h1 := hpert θ hθε a ha
    have h2 : (u : ℝ) / D ≤ U0 / D :=
      div_le_div_of_nonneg_right (by exact_mod_cast hu) hD'.le
    unfold ratio
    rw [← mul_sub, abs_mul, abs_of_nonneg (by positivity)]
    calc (u : ℝ) / D * |θ ^ a / θ ^ (n - 1) - ρ ^ a / ρ ^ (n - 1)|
        ≤ U0 / D * |θ ^ a / θ ^ (n - 1) - ρ ^ a / ρ ^ (n - 1)| :=
          mul_le_mul_of_nonneg_right h2 (abs_nonneg _)
      _ < U0 / D * (τ * D / U0) := mul_lt_mul_of_pos_left h1 (by positivity)
      _ = τ := by field_simp
  have hqQ : ∀ x, x ≤ Q → x < q := fun x hx => by omega
  refine ⟨_, good_of (c := c0 / 2) hn hp hq ?_ ?_ hw (by positivity) hρw h3w hθ hθw
    (mkUs_length D lo P) (mkUs_zip hD hfr lo) (mkUs_pairwise hD he lo) ?_ ?_ ?_ ?_ ?_ ?_ ?_⟩
  · -- `q < p`.
    have : (q : ℝ) < p := (one_lt_div hq0').1 (by linarith)
    exact_mod_cast this
  · -- `p < 2 q`.
    have : (p : ℝ) < 2 * q := (div_lt_iff₀ hq0').1 (by linarith)
    exact_mod_cast this
  · -- Every input number is positive and below `q`.
    intro x hx
    simp only [List.mem_cons, List.mem_append] at hx
    rcases hx with rfl | (hx | hx) | hx
    · exact ⟨hD, hqQ _ (by omega)⟩
    · have := List.le_sum_of_mem hx
      obtain ⟨f, hf, rfl⟩ := List.mem_map.1 hx
      exact ⟨(hP f hf).1, hqQ _ (by omega)⟩
    · have := List.le_sum_of_mem hx
      obtain ⟨f, hf, rfl⟩ := List.mem_map.1 hx
      exact ⟨(hP f hf).2, hqQ _ (by omega)⟩
    · have : x ≤ us.sum := List.le_sum_of_mem hx
      exact ⟨(Nat.zero_le lo).trans_lt (mkUs_bounds hD he lo x hx).1, hqQ _ (by omega)⟩
  · -- Every root ratio lies in `(θ, ρ + 5 w / 2]`.
    intro u hu
    have h1 := hpertR u 0 (husU u hu).le (Nat.zero_le n)
    have h2 : ratio D n u 0 ρ = u / T := by
      unfold ratio
      rw [hTdef]
      field_simp
    have h3 : ρ + w < u / T := by rw [lt_div_iff₀ hT0]; linarith [(hus u hu).1]
    have h4 : u / T < ρ + 2 * w := by rw [div_lt_iff₀ hT0]; linarith [(hus u hu).2]
    rw [h2, abs_sub_lt_iff] at h1
    constructor <;> linarith
  · -- Every nontrivial ratio stays at distance `c₀ / 2` from one.
    intro u a hu hUu ha hne
    have h1 := sep_rho hD (by omega : 1 ≤ n) ha hne
    have h2 := hpertR u a hUu.le ha
    have h3 := abs_sub_abs_le_abs_sub (ratio D n u a ρ - 1) (ratio D n u a θ - 1)
    rw [show ratio D n u a ρ - 1 - (ratio D n u a θ - 1) =
      -(ratio D n u a θ - ratio D n u a ρ) by ring, abs_neg] at h3
    linarith
  · -- `4 ≤ w q`.
    have h1 : 4 / w ≤ (q : ℝ) := by
      have := Nat.le_ceil (4 / w)
      have h2 : ⌈4 / w⌉₊ < q := hqQ _ (by omega)
      have h3 : (⌈4 / w⌉₊ : ℝ) < q := by exact_mod_cast h2
      linarith
    rw [div_le_iff₀ hw] at h1
    linarith
  · -- `4 ≤ (c₀ / 2) q`.
    have h1 : 4 / (c0 / 2) ≤ (q : ℝ) := by
      have := Nat.le_ceil (4 / (c0 / 2))
      have h2 : ⌈4 / (c0 / 2)⌉₊ < q := hqQ _ (by omega)
      have h3 : (⌈4 / (c0 / 2)⌉₊ : ℝ) < q := by exact_mod_cast h2
      linarith
    rw [div_le_iff₀ (by positivity)] at h1
    linarith
  · show ⌈1 / (c0 / 2)⌉₊ * U0 < q
    exact hqQ _ (by omega)
  · show U0 < q
    exact hqQ _ (by omega)

end Collatz.CtFiniteOrbits
