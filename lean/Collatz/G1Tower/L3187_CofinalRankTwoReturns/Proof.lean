/-
Collatz/G1Tower/L3187_CofinalRankTwoReturns/Proof.lean -- proof of claim L3187.

Wiki claim: wiki/theory/g1_tower/L3187_cofinal_rank_two_returns (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Dimension bookkeeping for the modules `M_N` of pairs `(P, B)` with
  `q^N ∣ P f - B`: `E f N m` is the subspace of degree-below-`m` pairs,
  `two_mul_le` is the rank-nullity count `2m ≤ N + dim E`, and
  `finrank_E_succ_le` says that passing from degree below `m` to below
  `m + 1` adds at most the rank of the evaluation at `θ ≠ 0`, because the
  evaluation kernel is `(X - θ)` times the level below (`ker_ev_le`).
  This replaces the reduced-basis construction of the prose proof.
* `counting`: if the evaluation rank at level `n` is at most one, the
  increments of `dim E` are at most one up to level `n + 1` and at most two
  after it, contradicting `dim E ≥ N` at level `N`; hence a nonzero row
  of degree at most `N - n - 1` exists (`exists_small_row`).
* The cross determinant of the small rows at consecutive levels has degree
  below `N_n` and is divisible by `q^N_n`, so it vanishes
  (`cross_det_zero`); all rows then share one ratio, and the order of
  `P f - B` exceeds every `n`, so `f` is rational (`rational_of_rows`,
  `cofinal_of_not_rational`).
* The carry series: coefficients are read off the positions of the ones
  (`carryExp_eq`), a run of ones gives a block of zero coefficients
  (`carryCoeff_run`), a zero between consecutive ones gives a later nonzero
  coefficient (`carryCoeff_ne`), and a rational series' recurrence
  propagates a long zero block forever (`zero_propagate`), so the carry
  series is not rational (`carry_not_rational`).
* The cutoff `floor((19n+5)/10)` satisfies the hypotheses
  (`cutoffHyp_floor`), and `claim` assembles the three parts.
-/
import Mathlib
import Collatz.G1Tower.L3187_CofinalRankTwoReturns.Statement

namespace Collatz.L3187

open Polynomial

/-! ### Dimension bookkeeping for the modules `M_N` -/

/-- Pairs of polynomials of degree below `m`. -/
noncomputable def V (m : ℕ) : Submodule ℚ (ℚ[X] × ℚ[X]) := (degreeLT ℚ m).prod (degreeLT ℚ m)

/-- The first `N` coefficients of `P f - B`. -/
noncomputable def Φ (f : PowerSeries ℚ) (N : ℕ) : (ℚ[X] × ℚ[X]) →ₗ[ℚ] (Fin N → ℚ) where
  toFun x := fun j => PowerSeries.coeff (j : ℕ) ((x.1 : PowerSeries ℚ) * f - (x.2 : PowerSeries ℚ))
  map_add' x y := by
    ext j
    simp [add_mul, sub_eq_add_neg]
    abel
  map_smul' c x := by
    ext j
    simp [Polynomial.smul_eq_C_mul, mul_assoc, mul_sub]

/-- Pairs of degree below `m` with `q^N ∣ P f - B`. -/
noncomputable def E (f : PowerSeries ℚ) (N m : ℕ) : Submodule ℚ (ℚ[X] × ℚ[X]) :=
  (LinearMap.ker ((Φ f N).domRestrict (V m))).map (V m).subtype

theorem mem_E {f : PowerSeries ℚ} {N m : ℕ} {x : ℚ[X] × ℚ[X]} :
    x ∈ E f N m ↔ x ∈ V m ∧ (PowerSeries.X : PowerSeries ℚ) ^ N ∣
      (x.1 : PowerSeries ℚ) * f - (x.2 : PowerSeries ℚ) := by
  rw [PowerSeries.X_pow_dvd_iff]
  constructor
  · rintro ⟨y, hy, rfl⟩
    refine ⟨y.2, fun k hk => ?_⟩
    have := congrFun (LinearMap.mem_ker.mp hy) ⟨k, hk⟩
    simpa [Φ] using this
  · rintro ⟨hx, h⟩
    refine ⟨⟨x, hx⟩, ?_, rfl⟩
    change (Φ f N).domRestrict (V m) ⟨x, hx⟩ = 0
    ext j
    simpa [Φ] using h j j.2

theorem finrank_V (m : ℕ) : Module.finrank ℚ (V m) = 2 * m := by
  have h : Module.finrank ℚ (degreeLT ℚ m) = m := by
    rw [(degreeLTEquiv ℚ m).finrank_eq]; simp
  unfold V
  rw [(Submodule.prodEquiv _ _).finrank_eq, Module.finrank_prod, h]; ring

instance instFiniteDegreeLT (m : ℕ) : Module.Finite ℚ (degreeLT ℚ m) :=
  Module.Finite.equiv (degreeLTEquiv ℚ m).symm

instance instFiniteV (m : ℕ) : Module.Finite ℚ (V m) :=
  Module.Finite.equiv (Submodule.prodEquiv (degreeLT ℚ m) (degreeLT ℚ m)).symm

instance instFiniteE (f : PowerSeries ℚ) (N m : ℕ) : Module.Finite ℚ (E f N m) := by
  unfold E; infer_instance

theorem E_mono (f : PowerSeries ℚ) (N m : ℕ) : E f N m ≤ E f N (m + 1) := by
  intro x hx
  rw [mem_E] at hx ⊢
  refine ⟨⟨degreeLT_mono (Nat.le_succ m) hx.1.1, degreeLT_mono (Nat.le_succ m) hx.1.2⟩, hx.2⟩

theorem finrank_E_mono (f : PowerSeries ℚ) (N : ℕ) : Monotone fun m => Module.finrank ℚ (E f N m) := by
  refine monotone_nat_of_le_succ fun m => ?_
  exact Submodule.finrank_mono (E_mono f N m)

/-- Dimension count: `2m ≤ N + dim E`. -/
theorem two_mul_le (f : PowerSeries ℚ) (N m : ℕ) : 2 * m ≤ N + Module.finrank ℚ (E f N m) := by
  have h := LinearMap.finrank_range_add_finrank_ker ((Φ f N).domRestrict (V m))
  rw [finrank_V] at h
  have h1 : Module.finrank ℚ (LinearMap.range ((Φ f N).domRestrict (V m))) ≤ N := by
    have := Submodule.finrank_le (LinearMap.range ((Φ f N).domRestrict (V m)))
    simpa using this
  have h2 : Module.finrank ℚ (E f N m) =
      Module.finrank ℚ (LinearMap.ker ((Φ f N).domRestrict (V m))) :=
    Submodule.finrank_map_subtype_eq _ _
  omega

/-- Evaluation at `θ`. -/
noncomputable def ev (θ : ℚ) : (ℚ[X] × ℚ[X]) →ₗ[ℚ] (ℚ × ℚ) :=
  (Polynomial.leval θ).prodMap (Polynomial.leval θ)

/-- Multiplication of both components by `X - θ`. -/
noncomputable def mulPair (θ : ℚ) : (ℚ[X] × ℚ[X]) →ₗ[ℚ] (ℚ[X] × ℚ[X]) :=
  (LinearMap.mulLeft ℚ (X - C θ)).prodMap (LinearMap.mulLeft ℚ (X - C θ))

theorem ev_apply (θ : ℚ) (x : ℚ[X] × ℚ[X]) : ev θ x = (x.1.eval θ, x.2.eval θ) := rfl

theorem mem_degreeLT_of_mul {θ : ℚ} {P P' : ℚ[X]} {m : ℕ} (h : (X - C θ) * P' = P)
    (hP : P ∈ degreeLT ℚ (m + 1)) : P' ∈ degreeLT ℚ m := by
  rw [mem_degreeLT] at hP ⊢
  by_cases hne : P' = 0
  · simp [hne]
  · rw [← h, degree_mul, degree_X_sub_C, degree_eq_natDegree hne] at hP
    rw [degree_eq_natDegree hne]
    have h1 : 1 + natDegree P' < m + 1 := by exact_mod_cast hP
    exact_mod_cast (by omega : natDegree P' < m)

theorem ker_ev_le {f : PowerSeries ℚ} {N m : ℕ} {θ : ℚ} (hθ : θ ≠ 0) {x : ℚ[X] × ℚ[X]}
    (hx : x ∈ E f N (m + 1)) (h0 : ev θ x = 0) : x ∈ (E f N m).map (mulPair θ) := by
  rw [mem_E] at hx
  obtain ⟨⟨hP, hB⟩, hd⟩ := hx
  have h1 : x.1.IsRoot θ := (Prod.ext_iff.mp h0).1
  have h2 : x.2.IsRoot θ := (Prod.ext_iff.mp h0).2
  set P' := x.1 /ₘ (X - C θ)
  set B' := x.2 /ₘ (X - C θ)
  have hP' : (X - C θ) * P' = x.1 := mul_divByMonic_eq_iff_isRoot.mpr h1
  have hB' : (X - C θ) * B' = x.2 := mul_divByMonic_eq_iff_isRoot.mpr h2
  refine ⟨(P', B'), ?_, ?_⟩
  · refine mem_E.mpr ?_
    refine ⟨⟨mem_degreeLT_of_mul hP' hP, mem_degreeLT_of_mul hB' hB⟩, ?_⟩
    have hu : IsUnit ((PowerSeries.X : PowerSeries ℚ) - PowerSeries.C θ) := by
      rw [PowerSeries.isUnit_iff_constantCoeff]
      simpa using hθ
    have heq : (x.1 : PowerSeries ℚ) * f - (x.2 : PowerSeries ℚ) =
        ((PowerSeries.X : PowerSeries ℚ) - PowerSeries.C θ) *
          ((P' : PowerSeries ℚ) * f - (B' : PowerSeries ℚ)) := by
      rw [← hP', ← hB']
      push_cast
      ring
    rw [heq] at hd
    exact (hu.dvd_mul_left).mp hd
  · ext
    · simp [mulPair, hP']
    · simp [mulPair, hB']

/-- Rank-nullity for the evaluation on `E`: the kernel is `(X - θ)` times the level below. -/
theorem finrank_E_succ_le {f : PowerSeries ℚ} {N m : ℕ} {θ : ℚ} (hθ : θ ≠ 0) :
    Module.finrank ℚ (E f N (m + 1)) ≤
      Module.finrank ℚ (E f N m) + Module.finrank ℚ ((E f N (m + 1)).map (ev θ)) := by
  have h := LinearMap.finrank_range_add_finrank_ker ((ev θ).domRestrict (E f N (m + 1)))
  have hr : LinearMap.range ((ev θ).domRestrict (E f N (m + 1))) = (E f N (m + 1)).map (ev θ) := by
    rw [LinearMap.range_domRestrict]
  have hk : Module.finrank ℚ (LinearMap.ker ((ev θ).domRestrict (E f N (m + 1)))) ≤
      Module.finrank ℚ (E f N m) := by
    rw [← Submodule.finrank_map_subtype_eq]
    refine le_trans (Submodule.finrank_mono ?_) (Submodule.finrank_map_le (mulPair θ) (E f N m))
    rintro _ ⟨y, hy, rfl⟩
    exact ker_ev_le hθ y.2 (LinearMap.mem_ker.mp hy)
  rw [hr] at h
  omega

/-- The counting contradiction behind the small row. -/
theorem counting (g ρ : ℕ → ℕ) (hg : ∀ m, g (m + 1) ≤ g m + ρ (m + 1)) (hρ : Monotone ρ)
    (h2 : ∀ m, ρ m ≤ 2) {n N : ℕ} (hn : n < N) (hN : N ≤ 2 * n + 1) (h1 : ρ (n + 1) ≤ 1)
    (h0 : g (N - n) = 0) (hgN : N ≤ g N) : False := by
  have A : ∀ k, N - n + k ≤ n + 1 → g (N - n + k) ≤ k := by
    intro k
    induction k with
    | zero => intro _; simp [h0]
    | succ k ih =>
      intro hk
      have h3 := ih (by omega)
      have h4 := hg (N - n + k)
      have h5 : ρ (N - n + k + 1) ≤ 1 := le_trans (hρ (by omega)) h1
      rw [show N - n + (k + 1) = N - n + k + 1 by omega]
      omega
  have B : ∀ k, g (n + 1 + k) ≤ g (n + 1) + 2 * k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have h4 := hg (n + 1 + k)
      have h5 := h2 (n + 1 + k + 1)
      rw [show n + 1 + (k + 1) = n + 1 + k + 1 by omega]
      omega
  have h6 := A (2 * n + 1 - N) (by omega)
  have h7 := B (N - n - 1)
  rw [show N - n + (2 * n + 1 - N) = n + 1 by omega] at h6
  rw [show n + 1 + (N - n - 1) = N by omega] at h7
  omega

theorem rho_mono (f : PowerSeries ℚ) (N : ℕ) (θ : ℚ) :
    Monotone fun m => Module.finrank ℚ ((E f N m).map (ev θ)) := by
  refine monotone_nat_of_le_succ fun m => ?_
  exact Submodule.finrank_mono (Submodule.map_mono (E_mono f N m))

theorem rho_le_two (f : PowerSeries ℚ) (N m : ℕ) (θ : ℚ) :
    Module.finrank ℚ ((E f N m).map (ev θ)) ≤ 2 := by
  have := Submodule.finrank_le ((E f N m).map (ev θ))
  simpa [Module.finrank_prod] using this

/-- If the evaluation image has rank at most one, a nonzero row of low degree exists. -/
theorem exists_small_row {f : PowerSeries ℚ} {θ : ℚ} (hθ : θ ≠ 0) {n N : ℕ} (hn : n < N)
    (hN : N ≤ 2 * n + 1)
    (h1 : Module.finrank ℚ ((E f N (n + 1)).map (ev θ)) ≤ 1) :
    ∃ x : ℚ[X] × ℚ[X], x ≠ 0 ∧ x ∈ E f N (N - n) := by
  by_contra hcon
  have h0 : E f N (N - n) = ⊥ := by
    rw [Submodule.eq_bot_iff]
    intro x hx
    by_contra hx0
    exact hcon ⟨x, hx0, hx⟩
  refine counting (fun m => Module.finrank ℚ (E f N m))
    (fun m => Module.finrank ℚ ((E f N m).map (ev θ)))
    (fun m => finrank_E_succ_le hθ) (rho_mono f N θ) (fun m => rho_le_two f N m θ) hn hN h1
    (by simp [h0]) ?_
  have := two_mul_le f N N
  omega

/-! ### Degree helpers -/

theorem degree_le_iff_mem (p : ℚ[X]) (n : ℕ) : p.degree ≤ n ↔ p ∈ degreeLT ℚ (n + 1) := by
  rw [mem_degreeLT]
  by_cases h : p = 0
  · simp [h]
  · rw [degree_eq_natDegree h]; norm_cast; omega

theorem natDegree_lt_of_mem {D : ℚ[X]} {b : ℕ} (hb : 1 ≤ b) (h : D ∈ degreeLT ℚ b) :
    D.natDegree + 1 ≤ b := by
  rw [mem_degreeLT] at h
  by_cases h0 : D = 0
  · simp [h0, hb]
  · rw [degree_eq_natDegree h0] at h
    have : D.natDegree < b := by exact_mod_cast h
    omega

theorem mem_of_natDegree_lt {D : ℚ[X]} {b : ℕ} (h : D.natDegree < b) : D ∈ degreeLT ℚ b := by
  rw [mem_degreeLT]
  by_cases h0 : D = 0
  · simp [h0]
  · rw [degree_eq_natDegree h0]; exact_mod_cast h

theorem eq_zero_of_dvd {D : ℚ[X]} {b : ℕ} (hD : D ∈ degreeLT ℚ b)
    (h : (PowerSeries.X : PowerSeries ℚ) ^ b ∣ (D : PowerSeries ℚ)) : D = 0 := by
  by_contra h0
  have h1 := natDegree_lt_of_mem (b := b) (by
    rw [mem_degreeLT] at hD
    by_contra hb
    have : b = 0 := by omega
    subst this
    rw [degree_eq_natDegree h0] at hD
    simp at hD) hD
  rw [PowerSeries.X_pow_dvd_iff] at h
  have := h D.natDegree (by omega)
  rw [Polynomial.coeff_coe] at this
  exact h0 (Polynomial.leadingCoeff_eq_zero.mp this)

theorem hasRankTwo_iff {f : PowerSeries ℚ} {θ : ℚ} {N n : ℕ} :
    HasRankTwo f θ N n ↔ Module.finrank ℚ ((E f N (n + 1)).map (ev θ)) = 2 := by
  have h1 : pairSet f N n = ↑(E f N (n + 1)) := by
    ext x
    rw [SetLike.mem_coe, mem_E]
    simp only [pairSet, V, Set.mem_ofPred_eq, Submodule.mem_prod, degree_le_iff_mem]
    tauto
  have h2 : Submodule.span ℚ (evalImage f θ N n) = (E f N (n + 1)).map (ev θ) := by
    unfold evalImage
    rw [h1]
    exact (Submodule.span_image (ev θ)).trans (by rw [Submodule.span_eq])
  unfold HasRankTwo
  rw [h2]

/-! ### Cofinal rank two for nonrational series -/

/-- Cross-determinant of two rows at consecutive levels vanishes. -/
theorem cross_det_zero {f : PowerSeries ℚ} {a a' b b' : ℕ} (hab : a ≤ a') {x y : ℚ[X] × ℚ[X]}
    (hx : x ∈ E f a b) (hy : y ∈ E f a' b') (hb : 1 ≤ b) (hb' : 1 ≤ b') (hcap : b + b' ≤ a + 1) :
    x.1 * y.2 = y.1 * x.2 := by
  rw [mem_E] at hx hy
  obtain ⟨⟨hx1, hx2⟩, hxd⟩ := hx
  obtain ⟨⟨hy1, hy2⟩, hyd⟩ := hy
  have hD : x.1 * y.2 - y.1 * x.2 ∈ degreeLT ℚ a := by
    refine mem_of_natDegree_lt ?_
    have e1 := natDegree_lt_of_mem hb hx1
    have e2 := natDegree_lt_of_mem hb hx2
    have e3 := natDegree_lt_of_mem hb' hy1
    have e4 := natDegree_lt_of_mem hb' hy2
    have h5 := natDegree_mul_le (p := x.1) (q := y.2)
    have h6 := natDegree_mul_le (p := y.1) (q := x.2)
    have h7 := natDegree_sub_le (x.1 * y.2) (y.1 * x.2)
    omega
  have hdvd : (PowerSeries.X : PowerSeries ℚ) ^ a ∣ ((x.1 * y.2 - y.1 * x.2 : ℚ[X]) : PowerSeries ℚ) := by
    have h1 : (PowerSeries.X : PowerSeries ℚ) ^ a ∣ (y.1 : PowerSeries ℚ) * f - (y.2 : PowerSeries ℚ) :=
      (pow_dvd_pow _ hab).trans hyd
    have h2 := dvd_sub (hxd.mul_left (y.1 : PowerSeries ℚ)) (h1.mul_left (x.1 : PowerSeries ℚ))
    have h3 : ((x.1 * y.2 - y.1 * x.2 : ℚ[X]) : PowerSeries ℚ) =
        (y.1 : PowerSeries ℚ) * ((x.1 : PowerSeries ℚ) * f - (x.2 : PowerSeries ℚ)) -
          (x.1 : PowerSeries ℚ) * ((y.1 : PowerSeries ℚ) * f - (y.2 : PowerSeries ℚ)) := by
      push_cast; ring
    rw [h3]; exact h2
  exact sub_eq_zero.mp (eq_zero_of_dvd hD hdvd)

/-- A series killed by infinitely deep polynomial rows is rational. -/
theorem rational_of_rows {f : PowerSeries ℚ} {N : ℕ → ℕ} {n1 : ℕ} {x : ℕ → ℚ[X] × ℚ[X]}
    (hx : ∀ n, n1 ≤ n → x n ≠ 0 ∧ x n ∈ E f (N n) (N n - n))
    (hlt : ∀ n, n1 ≤ n → n < N n) (hcon : ∀ n, n1 ≤ n → (x n).1 * (x (n + 1)).2 =
      (x (n + 1)).1 * (x n).2) : IsRational f := by
  have hP : ∀ n, n1 ≤ n → (x n).1 ≠ 0 := by
    intro n hn h0
    have hm := (mem_E.mp (hx n hn).2)
    obtain ⟨⟨_, hB⟩, hd⟩ := hm
    rw [h0] at hd
    have hB' : (x n).2 ∈ degreeLT ℚ (N n) :=
      degreeLT_mono (by omega) hB
    have hd' : (PowerSeries.X : PowerSeries ℚ) ^ N n ∣ (((x n).2 : ℚ[X]) : PowerSeries ℚ) := by
      have := dvd_neg.mpr hd
      simpa using this
    have := eq_zero_of_dvd hB' hd'
    exact (hx n hn).1 (Prod.ext h0 this)
  have hprop : ∀ n, n1 ≤ n → (x n).1 * (x n1).2 = (x n1).1 * (x n).2 := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => ring
    | succ n hn ih =>
      have hc := hcon n hn
      have hne := hP n hn
      apply mul_left_cancel₀ hne
      calc (x n).1 * ((x (n + 1)).1 * (x n1).2)
          = (x (n + 1)).1 * ((x n).1 * (x n1).2) := by ring
        _ = (x (n + 1)).1 * ((x n1).1 * (x n).2) := by rw [ih]
        _ = (x n1).1 * ((x (n + 1)).1 * (x n).2) := by ring
        _ = (x n1).1 * ((x n).1 * (x (n + 1)).2) := by rw [hc]
        _ = (x n).1 * ((x n1).1 * (x (n + 1)).2) := by ring
  refine ⟨(x n1).2, (x n1).1, hP n1 le_rfl, ?_⟩
  set φ : PowerSeries ℚ := ((x n1).1 : PowerSeries ℚ) * f - (((x n1).2 : ℚ[X]) : PowerSeries ℚ) with hφ
  suffices h0 : φ = 0 from sub_eq_zero.mp h0
  by_contra hne
  obtain ⟨k, hk⟩ := (PowerSeries.exists_coeff_ne_zero_iff_ne_zero.mpr hne)
  set n := max n1 k with hn
  have hn1 : n1 ≤ n := le_max_left _ _
  have hkn : k ≤ n := le_max_right _ _
  have hdvd : (PowerSeries.X : PowerSeries ℚ) ^ N n ∣ ((x n).1 : PowerSeries ℚ) * φ := by
    have hd := (mem_E.mp (hx n hn1).2).2
    have hq : (((x n).1 : ℚ[X]) : PowerSeries ℚ) * φ =
        ((x n1).1 : PowerSeries ℚ) * (((x n).1 : PowerSeries ℚ) * f - (((x n).2 : ℚ[X]) : PowerSeries ℚ)) := by
      have := congrArg (fun p : ℚ[X] => (p : PowerSeries ℚ)) (hprop n hn1)
      simp only [Polynomial.coe_mul] at this
      rw [hφ]
      linear_combination -this
    rw [hq]; exact hd.mul_left _
  have hord1 : ((N n : ℕ) : ℕ∞) ≤ (((x n).1 : ℚ[X]) : PowerSeries ℚ).order + φ.order := by
    rw [← PowerSeries.order_mul]
    exact PowerSeries.nat_le_order _ _ (PowerSeries.X_pow_dvd_iff.mp hdvd)
  have hord2 : (((x n).1 : ℚ[X]) : PowerSeries ℚ).order ≤ (((x n).1).natDegree : ℕ) := by
    apply PowerSeries.order_le
    rw [Polynomial.coeff_coe]
    exact Polynomial.leadingCoeff_ne_zero.mpr (hP n hn1)
  have hord3 : φ.order ≤ (k : ℕ) := PowerSeries.order_le _ hk
  have hdeg := natDegree_lt_of_mem (b := N n - n) (by have := hlt n hn1; omega)
    (mem_E.mp (hx n hn1).2).1.1
  have h4 := hord1.trans (add_le_add hord2 hord3)
  have h5 : N n ≤ (x n).1.natDegree + k := by exact_mod_cast h4
  have := hlt n hn1
  omega

theorem cofinal_of_not_rational {f : PowerSeries ℚ} {θ : ℚ} {N : ℕ → ℕ} (hθ : θ ≠ 0)
    (hN : CutoffHyp N) (hf : ¬ IsRational f) : CofinalRankTwo f θ N := by
  intro n0
  by_contra hno
  have hno' : ∀ n, n0 ≤ n → ¬ HasRankTwo f θ (N n) n := fun n hn h => hno ⟨n, hn, h⟩
  obtain ⟨hmono, hev⟩ := hN
  obtain ⟨n2, h2⟩ := Filter.eventually_atTop.mp hev
  set n1 := max n0 n2 with hn1
  have hn01 : ∀ n, n1 ≤ n → n0 ≤ n ∧ n2 ≤ n := fun n hn =>
    ⟨le_trans (le_max_left _ _) hn, le_trans (le_max_right _ _) hn⟩
  have hlt : ∀ n, n1 ≤ n → n < N n := fun n hn => (h2 n (hn01 n hn).2).1
  have hcap : ∀ n, n1 ≤ n → N (n + 1) ≤ 2 * n + 2 := fun n hn => by
    have := (h2 n (hn01 n hn).2).2
    omega
  have hcap' : ∀ n, n1 ≤ n → N n ≤ 2 * n + 1 := fun n hn => by
    have : N n < N (n + 1) := hmono (Nat.lt_succ_self n)
    have := hcap n hn
    omega
  have hrow : ∀ n, ∃ x : ℚ[X] × ℚ[X], n1 ≤ n → x ≠ 0 ∧ x ∈ E f (N n) (N n - n) := by
    intro n
    by_cases h : n1 ≤ n
    · have hr : Module.finrank ℚ ((E f (N n) (n + 1)).map (ev θ)) ≤ 1 := by
        have h1 := hno' n (hn01 n h).1
        rw [hasRankTwo_iff] at h1
        have := rho_le_two f (N n) (n + 1) θ
        omega
      obtain ⟨x, hx⟩ := exists_small_row hθ (hlt n h) (hcap' n h) hr
      exact ⟨x, fun _ => hx⟩
    · exact ⟨0, fun h' => absurd h' h⟩
  choose x hx using hrow
  refine hf (rational_of_rows hx hlt fun n hn => ?_)
  have hb : ∀ n, n1 ≤ n → 1 ≤ N n - n := fun n hn => by have := hlt n hn; omega
  refine cross_det_zero (a := N n) (a' := N (n + 1)) (b := N n - n) (b' := N (n + 1) - (n + 1))
    (hmono.monotone (Nat.le_succ n)) (hx n hn).2 (hx (n + 1) (by omega)).2 (hb n hn)
    (hb (n + 1) (by omega)) ?_
  have := hcap n hn
  have := hlt n hn
  omega

/-! ### The carry series is not rational -/

theorem ones_infinite {w : ℕ → Bool} (hr : LongRuns w) :
    (Set.ofPred fun i => w i = true).Infinite := by
  refine Set.infinite_of_forall_exists_gt fun a => ?_
  obtain ⟨i, hi⟩ := hr (a + 2)
  exact ⟨i + (a + 1), hi (a + 1) (by omega), by omega⟩

theorem carryExp_eq {w : ℕ → Bool} (hr : LongRuns w) (j : ℕ) :
    carryExp w j = Nat.nth (fun i => w i = true) j - j := by
  have hinf := ones_infinite hr
  set n := Nat.nth (fun i => w i = true) j with hn
  have h1 : ((Finset.range n).filter (fun i => w i = true)).card = j := by
    rw [← Nat.count_eq_card_filter_range, hn, Nat.count_nth_of_infinite hinf]
  have h2 := Finset.card_filter_add_card_filter_not (s := Finset.range n) (fun i => w i = true)
  have h3 : (Finset.range n).filter (fun i => w i = false) =
      (Finset.range n).filter (fun i => ¬ w i = true) := by
    refine Finset.filter_congr fun i _ => ?_
    simp
  unfold carryExp
  rw [← hn, h3]
  simp only [Finset.card_range] at h2
  omega

theorem carryCoeff_succ {w : ℕ → Bool} (hr : LongRuns w) (j : ℕ) :
    carryCoeff w (j + 1) =
      2 ^ (Nat.nth (fun i => w i = true) (j + 1) - (j + 1)) -
        2 ^ (Nat.nth (fun i => w i = true) j - j) := by
  simp only [carryCoeff, carryExp_eq hr]

theorem carryCoeff_run {w : ℕ → Bool} (hr : LongRuns w) (L : ℕ) :
    ∃ j0 : ℕ, ∀ t : ℕ, t < L → carryCoeff w (j0 + t + 1) = 0 := by
  have hinf := ones_infinite hr
  obtain ⟨i, hi⟩ := hr (L + 1)
  set p : ℕ → Prop := fun i => w i = true with hp
  refine ⟨Nat.count p i, fun t ht => ?_⟩
  have hcount : ∀ t, t ≤ L → Nat.count p (i + t) = Nat.count p i + t := by
    intro t
    induction t with
    | zero => intro _; simp
    | succ t ih =>
      intro h
      rw [← add_assoc, Nat.count_succ, ih (by omega)]
      have : p (i + t) := hi t (by omega)
      simp [this, add_assoc]
  have hnth : ∀ t, t ≤ L → Nat.nth p (Nat.count p i + t) = i + t := by
    intro t h
    rw [← hcount t h]
    exact Nat.nth_count (hi t (by omega))
  rw [carryCoeff_succ hr, show Nat.count p i + t + 1 = Nat.count p i + (t + 1) by ring,
    hnth (t + 1) (by omega), hnth t (by omega)]
  have : Nat.count p i ≤ i := Nat.count_le p
  rw [show i + (t + 1) - (Nat.count p i + (t + 1)) = i + t - (Nat.count p i + t) by omega]
  simp

theorem carryCoeff_ne {w : ℕ → Bool} (hr : LongRuns w) (hz : InfZeros w) (J : ℕ) :
    ∃ j : ℕ, J ≤ j ∧ carryCoeff w (j + 1) ≠ 0 := by
  have hinf := ones_infinite hr
  set p : ℕ → Prop := fun i => w i = true with hp
  have hmono : StrictMono (Nat.nth p) := Nat.nth_strictMono hinf
  obtain ⟨z, hz1, hz2⟩ := hz (Nat.nth p J + 1)
  -- the number of ones before the zero `z`
  have hJ : J < Nat.count p z := (Nat.lt_nth_iff_count_lt hinf).mpr (by omega)
  obtain ⟨j, hj⟩ : ∃ j, Nat.count p z = j + 1 := ⟨Nat.count p z - 1, by omega⟩
  have h1 : Nat.nth p j < z := (Nat.lt_nth_iff_count_lt hinf).mp (by omega)
  have h2 : z ≤ Nat.nth p (j + 1) := by
    by_contra hlt
    have := (Nat.lt_nth_iff_count_lt hinf).mpr (show Nat.nth p (j + 1) < z by omega)
    omega
  have h3 : z ≠ Nat.nth p (j + 1) := by
    intro h
    have : p (Nat.nth p (j + 1)) := Nat.nth_mem_of_infinite hinf (j + 1)
    rw [← h] at this
    simp [hp, hz2] at this
  refine ⟨j, by omega, ?_⟩
  rw [carryCoeff_succ hr]
  have h4 : Nat.nth p j < Nat.nth p (j + 1) := hmono (Nat.lt_succ_self j)
  have h5 : Nat.nth p j - j < Nat.nth p (j + 1) - (j + 1) := by
    have : j ≤ Nat.nth p j := hmono.id_le j
    omega
  have h6 : (2 : ℚ) ^ (Nat.nth p j - j) < 2 ^ (Nat.nth p (j + 1) - (j + 1)) :=
    pow_lt_pow_right₀ (by norm_num) h5
  intro h
  linarith

/-- A rational series has a recurrence: a long enough block of zero coefficients kills the rest. -/
theorem zero_propagate {f : PowerSeries ℚ} {P Q : ℚ[X]} (hQ : Q ≠ 0)
    (h : (Q : PowerSeries ℚ) * f = (P : PowerSeries ℚ)) :
    ∃ T e : ℕ, ∀ T0 : ℕ, T ≤ T0 → (∀ k, T0 ≤ k → k < T0 + e → PowerSeries.coeff k f = 0) →
      ∀ r : ℕ, PowerSeries.coeff (T0 + e + r) f = 0 := by
  set s := Q.natTrailingDegree with hs
  set e := Q.natDegree - s with he
  have hsd : s ≤ Q.natDegree := Polynomial.natTrailingDegree_le_natDegree Q
  have hlead : Q.coeff s ≠ 0 := by
    exact Polynomial.trailingCoeff_nonzero_iff_nonzero.mpr hQ
  refine ⟨P.natDegree + 1 + e, e, fun T0 hT0 hblock => ?_⟩
  -- one step of the recurrence
  have step : ∀ m, P.natDegree < m → e ≤ m →
      (∀ k, m - e ≤ k → k < m → PowerSeries.coeff k f = 0) → PowerSeries.coeff m f = 0 := by
    intro m hm hem hk
    have h1 := congrArg (PowerSeries.coeff (m + s)) h
    rw [PowerSeries.coeff_mul] at h1
    simp only [Polynomial.coeff_coe] at h1
    rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)] at h1
    rw [Finset.sum_eq_single (s, m)] at h1
    · simpa [hlead] using h1
    · intro x hx hne
      rw [Finset.HasAntidiagonal.mem_antidiagonal] at hx
      by_cases hlt : x.1 < s
      · rw [Polynomial.coeff_eq_zero_of_lt_natTrailingDegree hlt, zero_mul]
      by_cases hgt : Q.natDegree < x.1
      · rw [Polynomial.coeff_eq_zero_of_natDegree_lt hgt, zero_mul]
      have hx1 : s < x.1 := by
        rcases Nat.lt_or_ge s x.1 with h' | h'
        · exact h'
        · exfalso
          apply hne
          have : x.1 = s := by omega
          exact Prod.ext this (by simp only; omega)
      rw [hk x.2 (by omega) (by omega), mul_zero]
    · intro hnot
      exfalso
      exact hnot (by rw [Finset.HasAntidiagonal.mem_antidiagonal]; simp [add_comm])
  intro r
  induction r using Nat.strong_induction_on with
  | _ r ih =>
    refine step (T0 + e + r) (by omega) (by omega) fun k hk1 hk2 => ?_
    by_cases hk : k < T0 + e
    · exact hblock k (by omega) hk
    · have := ih (k - (T0 + e)) (by omega)
      rwa [show T0 + e + (k - (T0 + e)) = k by omega] at this

theorem carry_not_rational {w : ℕ → Bool} (hr : LongRuns w) (hz : InfZeros w) :
    ¬ IsRational (carrySeries w) := by
  rintro ⟨P, Q, hQ, h⟩
  obtain ⟨T, e, hprop⟩ := zero_propagate hQ h
  obtain ⟨j0, hj0⟩ := carryCoeff_run hr (T + e)
  have hblock : ∀ k, max T (j0 + 1) ≤ k → k < max T (j0 + 1) + e →
      PowerSeries.coeff k (carrySeries w) = 0 := by
    intro k hk1 hk2
    have h1 := hj0 (k - j0 - 1) (by omega)
    rw [show j0 + (k - j0 - 1) + 1 = k by omega] at h1
    simpa [carrySeries] using h1
  have hall := hprop (max T (j0 + 1)) (le_max_left _ _) hblock
  obtain ⟨j, hj, hne⟩ := carryCoeff_ne hr hz (max T (j0 + 1) + e)
  have := hall (j + 1 - (max T (j0 + 1) + e))
  rw [show max T (j0 + 1) + e + (j + 1 - (max T (j0 + 1) + e)) = j + 1 by omega] at this
  exact hne (by simpa [carrySeries] using this)

theorem cutoffHyp_floor : CutoffHyp (fun n => (19 * n + 5) / 10) := by
  refine ⟨strictMono_nat_of_lt_succ fun n => by show (19 * n + 5) / 10 < (19 * (n + 1) + 5) / 10; omega, ?_⟩
  rw [Filter.eventually_atTop]
  exact ⟨1, fun n hn => by
    show n < (19 * n + 5) / 10 ∧ (19 * (n + 1) + 5) / 10 < 2 * n + 3
    omega⟩

theorem claim : statement :=
  ⟨fun _ _ _ hθ hN hf => cofinal_of_not_rational hθ hN hf,
    ⟨cutoffHyp_floor, fun _ _ hθ hf => cofinal_of_not_rational hθ cutoffHyp_floor hf⟩,
    fun _ hr hz => ⟨carry_not_rational hr hz,
      fun _ _ hθ hN => cofinal_of_not_rational hθ hN (carry_not_rational hr hz)⟩⟩

end Collatz.L3187
