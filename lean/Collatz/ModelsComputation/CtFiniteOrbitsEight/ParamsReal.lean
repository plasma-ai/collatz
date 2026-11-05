import Collatz.ModelsComputation.CtFiniteOrbitsEight.ParamsArith

/-!
# Source parameters: the real-number ingredients

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. The analysis behind the parameter choice of Sections 1-2 of
the source page `wiki/research/models_computation/ct_finite_orbits/eight_generators`.
A numerator `u p^a q^(n-a)` over `d = D₀ p^(n-1) q` is the ratio
`(u / D₀) θ^a / θ^(n-1)` with `θ = p / q` (`ratio_mul_d`). The target ratio
`ρ = N / b` (`rho`) sits at `1 + 1/D₀ - 3 w` (`rho_add`), and at `ρ` every
ratio other than the trivial `u = D₀`, `a = n - 1` stays at distance at least
`c₀` from one (`sep_rho`). Finitely many ratios move by less than any given
tolerance on a neighborhood of `ρ` (`exists_pert`), and `PrimeIntervals` gives
prime pairs `q < p` at any scale with `p / q` just above `ρ` (`exists_prime_pair`).
-/

namespace Collatz.CtFiniteOrbits

/-- The ratio `(u / D) θ^a / θ^(n-1)` of `u p^a q^(n-a)` to `D p^(n-1) q` at `θ = p / q`. -/
noncomputable def ratio (D n u a : ℕ) (θ : ℝ) : ℝ := (u : ℝ) / D * (θ ^ a / θ ^ (n - 1))

lemma ratio_mul_d {D n u a p q : ℕ} (hD : 0 < D) (hp : 0 < p) (hq : 0 < q) (hn : 1 ≤ n)
    (ha : a ≤ n) :
    ((u * p ^ a * q ^ (n - a) : ℕ) : ℝ) =
      ratio D n u a ((p : ℝ) / q) * ((D * p ^ (n - 1) * q : ℕ) : ℝ) := by
  have hD' : (D : ℝ) ≠ 0 := by positivity
  have hp' : (p : ℝ) ≠ 0 := by positivity
  have hq' : (q : ℝ) ≠ 0 := by positivity
  have h1 : (q : ℝ) ^ (n - a) * q ^ a = q ^ n := by rw [← pow_add, Nat.sub_add_cancel ha]
  have h2 : (q : ℝ) ^ (n - 1) * q = q ^ n := by rw [← pow_succ, Nat.sub_add_cancel hn]
  unfold ratio
  rw [div_pow, div_pow]
  push_cast
  field_simp
  linear_combination (u : ℝ) * (h1 - h2)

/-! ### The target ratio -/

/-- The target ratio `ρ = (D² + D + 1) / (D² + 1)`. -/
noncomputable def rho (D : ℕ) : ℝ := (rhoNum D : ℝ) / rhoDen D

/-- The window unit `w = 1 / (3 D (D² + 1))`: `ρ + 3 w = 1 + 1 / D`. -/
noncomputable def win (D : ℕ) : ℝ := 1 / (3 * D * rhoDen D)

/-- The nonresonance gap `c₀ = 1 / (D b^n N^n)`. -/
noncomputable def gap0 (D n : ℕ) : ℝ := 1 / (D * (rhoDen D : ℝ) ^ n * (rhoNum D : ℝ) ^ n)

lemma rhoDen_pos (D : ℕ) : (0 : ℝ) < rhoDen D := by unfold rhoDen; positivity

lemma rhoNum_pos (D : ℕ) : (0 : ℝ) < rhoNum D := by unfold rhoNum; positivity

lemma win_pos {D : ℕ} (hD : 0 < D) : 0 < win D := by
  have := rhoDen_pos D
  unfold win
  positivity

lemma gap0_pos {D : ℕ} (hD : 0 < D) (n : ℕ) : 0 < gap0 D n := by
  have := rhoDen_pos D
  have := rhoNum_pos D
  unfold gap0
  positivity

lemma rho_add {D : ℕ} (hD : 0 < D) : rho D + 3 * win D = 1 + 1 / D := by
  have hD' : (D : ℝ) ≠ 0 := by positivity
  have := rhoDen_pos D
  unfold rho win rhoNum rhoDen
  push_cast
  field_simp
  ring

lemma rho_sub_one {D : ℕ} (hD : 0 < D) : rho D - 1 = 3 * (D : ℝ) ^ 2 * win D := by
  have hD' : (D : ℝ) ≠ 0 := by positivity
  have := rhoDen_pos D
  unfold rho win rhoNum rhoDen
  push_cast
  field_simp
  ring

lemma one_lt_rho {D : ℕ} (hD : 0 < D) : 1 < rho D := by
  have h := rho_sub_one hD
  have := win_pos hD
  have : (0 : ℝ) < D := by exact_mod_cast hD
  have : 0 < (D : ℝ) ^ 2 * win D := by positivity
  linarith

lemma three_win_le {D : ℕ} (hD : 0 < D) : 3 * win D ≤ rho D - 1 := by
  rw [rho_sub_one hD]
  have := win_pos hD
  have : (1 : ℝ) ≤ D := by exact_mod_cast hD
  have : (1 : ℝ) ≤ (D : ℝ) ^ 2 := one_le_pow₀ this
  nlinarith

lemma rho_add_le_two {D : ℕ} (hD : 0 < D) : rho D + 3 * win D ≤ 2 := by
  rw [rho_add hD]
  have : (1 : ℝ) ≤ D := by exact_mod_cast hD
  have : 1 / (D : ℝ) ≤ 1 := by rw [div_le_one (by positivity)]; exact this
  linarith

/-! ### Nonresonance at the target ratio -/

lemma one_le_abs_sub {x y : ℕ} (h : x ≠ y) : (1 : ℝ) ≤ |(x : ℝ) - y| := by
  rcases Nat.lt_or_gt_of_ne h with h | h
  · have : (x : ℝ) + 1 ≤ y := by exact_mod_cast h
    rw [abs_of_neg (by linarith)]
    linarith
  · have : (y : ℝ) + 1 ≤ x := by exact_mod_cast h
    rw [abs_of_pos (by linarith)]
    linarith

lemma sep_rho {D n u a : ℕ} (hD : 0 < D) (hn : 1 ≤ n) (ha : a ≤ n)
    (hne : ¬ (u = D ∧ a = n - 1)) : gap0 D n ≤ |ratio D n u a (rho D) - 1| := by
  have hb := rhoDen_pos D
  have hN := rhoNum_pos D
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have hb0 := hb.ne'
  have hN0 := hN.ne'
  have hden : (0 : ℝ) < D * (rhoDen D : ℝ) ^ a * (rhoNum D : ℝ) ^ (n - 1) := by positivity
  have key : ratio D n u a (rho D) - 1 =
      (((u * rhoNum D ^ a * rhoDen D ^ (n - 1) : ℕ) : ℝ) -
        ((D * rhoDen D ^ a * rhoNum D ^ (n - 1) : ℕ) : ℝ)) /
        (D * (rhoDen D : ℝ) ^ a * (rhoNum D : ℝ) ^ (n - 1)) := by
    unfold ratio rho
    rw [div_pow, div_pow]
    push_cast
    field_simp
  rw [key, abs_div, abs_of_pos hden, le_div_iff₀ hden]
  refine le_trans ?_ (one_le_abs_sub (nonres hD hn ha hne))
  unfold gap0
  rw [div_mul_eq_mul_div, one_mul, div_le_one (by positivity)]
  have h1 : (rhoDen D : ℝ) ^ a ≤ (rhoDen D : ℝ) ^ n :=
    pow_le_pow_right₀ (by unfold rhoDen; push_cast; nlinarith) ha
  have h2 : (rhoNum D : ℝ) ^ (n - 1) ≤ (rhoNum D : ℝ) ^ n :=
    pow_le_pow_right₀ (by unfold rhoNum; push_cast; nlinarith) (Nat.sub_le n 1)
  have h3 : (0 : ℝ) ≤ (rhoDen D : ℝ) ^ a := by positivity
  have h4 : (0 : ℝ) ≤ (rhoNum D : ℝ) ^ (n - 1) := by positivity
  calc (D : ℝ) * rhoDen D ^ a * rhoNum D ^ (n - 1) ≤ D * rhoDen D ^ n * rhoNum D ^ (n - 1) := by
        gcongr
    _ ≤ D * rhoDen D ^ n * rhoNum D ^ n := by gcongr

/-! ### Perturbation of finitely many ratios -/

lemma exists_pert (n : ℕ) {ρ : ℝ} (hρ : 0 < ρ) {tol : ℝ} (htol : 0 < tol) :
    ∃ ε > 0, ∀ θ : ℝ, |θ - ρ| < ε → ∀ a ≤ n,
      |θ ^ a / θ ^ (n - 1) - ρ ^ a / ρ ^ (n - 1)| < tol := by
  have hev : ∀ᶠ θ in nhds ρ, ∀ a : Fin (n + 1),
      dist (θ ^ (a : ℕ) / θ ^ (n - 1)) (ρ ^ (a : ℕ) / ρ ^ (n - 1)) < tol := by
    refine Filter.eventually_all.2 fun a => ?_
    have hc : ContinuousAt (fun θ : ℝ => θ ^ (a : ℕ) / θ ^ (n - 1)) ρ :=
      ((continuous_pow _).continuousAt).div ((continuous_pow _).continuousAt)
        (pow_ne_zero _ hρ.ne')
    exact Metric.tendsto_nhds.mp hc tol htol
  obtain ⟨ε, hε, H⟩ := Metric.eventually_nhds_iff.1 hev
  refine ⟨ε, hε, fun θ hθ a ha => ?_⟩
  have := H (y := θ) (by rwa [Real.dist_eq]) ⟨a, by omega⟩
  rwa [Real.dist_eq] at this

/-! ### Prime pairs near the target ratio -/

lemma exists_prime_pair (hpi : PrimeIntervals) {N b : ℕ} (hb : 0 < b) (hbN : b < N)
    {ε : ℝ} (hε : 0 < ε) (Q : ℕ) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ Q < q ∧ (N : ℝ) / b < (p : ℝ) / q ∧
      (p : ℝ) / q < (N : ℝ) / b + ε := by
  have hb' : (0 : ℝ) < b := by exact_mod_cast hb
  have hρ : (0 : ℝ) < (N : ℝ) / b := by
    have : (0 : ℝ) < N := by exact_mod_cast (hb.trans hbN)
    positivity
  obtain ⟨η, hη0, hη1⟩ := exists_rat_btwn (div_pos hε hρ)
  have hη : (η : ℝ) * ((N : ℝ) / b) < ε := (lt_div_iff₀ hρ).1 hη1
  obtain ⟨X, hX⟩ := hpi η (by exact_mod_cast hη0)
  obtain ⟨q, hq1, hq⟩ := Nat.exists_infinite_primes (X + Q + 1)
  have hy : X ≤ N * q / b := by
    have : q ≤ N * q / b := (Nat.le_div_iff_mul_le hb).2 (by nlinarith)
    omega
  obtain ⟨p, hp, hyp, hpy⟩ := hX _ hy
  have hq0 : (0 : ℝ) < q := by exact_mod_cast hq.pos
  refine ⟨p, q, hp, hq, by omega, ?_, ?_⟩
  · rw [div_lt_div_iff₀ hb' hq0]
    have h1 := Nat.lt_mul_div_succ (N * q) hb
    have h2 : b * (N * q / b + 1) ≤ p * b := by nlinarith
    exact_mod_cast h1.trans_le h2
  · have h1 : ((N * q / b : ℕ) : ℝ) * b ≤ N * q := by exact_mod_cast Nat.div_mul_le_self _ _
    have h2 : (p : ℝ) ≤ (1 + (η : ℝ)) * ((N * q / b : ℕ) : ℝ) := by
      have := (Rat.cast_le (K := ℝ)).2 hpy
      push_cast at this
      exact this
    have h3 : (p : ℝ) * b ≤ (1 + η) * (N * q) := by
      calc (p : ℝ) * b ≤ (1 + (η : ℝ)) * ((N * q / b : ℕ) : ℝ) * b := by gcongr
        _ = (1 + (η : ℝ)) * (((N * q / b : ℕ) : ℝ) * b) := by ring
        _ ≤ (1 + η) * (N * q) := by gcongr
    rw [div_lt_iff₀ hq0]
    have h4 : (p : ℝ) ≤ (1 + η) * ((N : ℝ) / b) * q := by
      calc (p : ℝ) = p * b / b := by field_simp
        _ ≤ (1 + η) * (N * q) / b := by gcongr
        _ = _ := by ring
    nlinarith

end Collatz.CtFiniteOrbits
