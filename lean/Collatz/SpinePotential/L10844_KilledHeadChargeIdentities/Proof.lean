/-
Collatz/SpinePotential/L10844_KilledHeadChargeIdentities/Proof.lean --
proof of claim L10844.

Wiki claim: wiki/theory/spine_potential/L10844_killed_head_charge_identities
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Closed form: iterating the deterministic kernel gives `fg_eq`,
  `f_g(z,x) = b(z) lambda_tau_g(z)^sigma 1_(g<gamma(z)) 1_(x=R^g(z))`
  (`lam_add`, `R_iter`, `lt_gamma_iff`); hence all values are finite
  (`b_ne_top`, from the band bounds of L10843) and `UU_eq` gives `U_(H,g)`.
* Guarded transfer: `Kop` is additive on finite sums (`Kop_FF`), so
  `K F_N = sum_(g<N) f_(g+1)`, which reindexes to `F_N - f_0 + f_N`.
* Signed-defect telescope: algebra in ℝ (`telescope`); the equivalence uses
  `sum_(H,g) U_(H,g) = D` (`sum_UU`, the identity `D = sum_z b(z) A(z)` of
  L10843 and `tsum_band`), the bound `Delta^+ <= U_(H,g+1)` and the
  telescope with `sum_H U_(H,0) = sum_H b(B_H) < infinity`.
* Carry pairing: `rr x * (R x)^(-sigma) = x^(-sigma) C_R(x)^(-sigma)`
  (`rr_mul`) gives `p_(g+1) + charge_g = p_g` per root (`pair_step`), and
  summing over roots with the finite moment of L10843 gives the charge
  identity; `C_R >= 1` is `carry_ge_one`.
-/
import Collatz.SpinePotential.L10843_SampledHalfDescentRenewal.Proof
import Collatz.SpinePotential.L10844_KilledHeadChargeIdentities.Statement

namespace Collatz.L10844

open Collatz.L10835
open Collatz.L10843
open scoped ENNReal

/-! ## Conditional rewriting -/

theorem ite_of_pos' {α : Type} {p : Prop} [Decidable p] {a b : α} (h : p) :
    (if p then a else b) = a := by simp [h]

theorem ite_of_neg' {α : Type} {p : Prop} [Decidable p] {a b : α} (h : ¬ p) :
    (if p then a else b) = b := by simp [h]

/-! ## Finiteness of the incoming mass -/

theorem band_of_pos {z : ℕ} (hz : 1 ≤ z) : z ∈ band (Nat.log 2 z) := by
  simp only [band, Finset.mem_Ico]
  exact ⟨Nat.pow_log_le_self 2 (by omega), Nat.lt_pow_succ_log_self (by norm_num) z⟩

theorem b_ne_top (z : ℕ) : b z ≠ ⊤ := by
  by_cases hz : 1 ≤ z
  · have h1 : b z ≤ bB (Nat.log 2 z) :=
      Finset.single_le_sum (f := b) (fun _ _ => bot_le) (band_of_pos hz)
    exact ne_top_of_le_ne_top ENNReal.ofReal_ne_top (h1.trans (bB_le _))
  · have : z = 0 := by omega
    subst this
    rw [b_zero]; exact ENNReal.zero_ne_top

/-! ## The closed form of `f_g` -/

theorem gamma_pos (z : ℕ) : (0 : ℕ∞) < gamma z := by
  have := lt_gamma_iff (z := z) (g := 0)
  simp only [Nat.cast_zero] at this
  exact this.mpr (fun h h1 h2 => by omega)

theorem gamma_succ_iff (z g : ℕ) :
    ((g + 1 : ℕ) : ℕ∞) < gamma z ↔ (g : ℕ∞) < gamma z ∧ z < 2 * R^[g + 1] z := by
  rw [lt_gamma_iff, lt_gamma_iff]
  constructor
  · intro h
    refine ⟨fun k hk1 hk2 => h k hk1 (by omega), ?_⟩
    have := h (g + 1) (by omega) le_rfl
    omega
  · rintro ⟨h1, h2⟩ k hk1 hk2
    by_cases hk : k ≤ g
    · exact h1 k hk1 hk
    · have : k = g + 1 := by omega
      subst this
      omega

theorem fg_succ (g : ℕ) : fg (g + 1) = Kop (fg g) := by
  unfold fg
  rw [Function.iterate_succ_apply']

theorem fg_zero : fg 0 = f0 := rfl

theorem lam_step (z g : ℕ) :
    ENNReal.ofReal (rr (R^[g] z)) * ENNReal.ofReal (lam (tau z g) z ^ sigma) =
      ENNReal.ofReal (lam (tau z (g + 1)) z ^ sigma) := by
  rw [← ENNReal.ofReal_mul (show 0 ≤ rr (R^[g] z) from
    Real.rpow_nonneg (Collatz.L10836.lam_pos _ _).le _)]
  congr 1
  rw [tau_succ, Collatz.L10836.lam_add, ← R_iter, Real.mul_rpow
    (Collatz.L10836.lam_pos _ _).le (Collatz.L10836.lam_pos _ _).le]
  unfold rr
  ring

theorem fg_eq (g z x : ℕ) :
    fg g z x = if x = R^[g] z ∧ (g : ℕ∞) < gamma z then
      b z * ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0 := by
  induction g generalizing x with
  | zero =>
    simp [fg_zero, f0, gamma_pos, tau, Collatz.L10836.lam_zero]
  | succ g ih =>
    rw [fg_succ]
    unfold Kop
    have hs : (∑' x' : ℕ, if R x' = x then ENNReal.ofReal (rr x') * fg g z x' else 0) =
        if R (R^[g] z) = x then ENNReal.ofReal (rr (R^[g] z)) * fg g z (R^[g] z) else 0 := by
      refine tsum_eq_single (R^[g] z) fun x' hx' => ?_
      rw [ih x']
      simp [hx']
    rw [hs, ih (R^[g] z)]
    have h1 : R (R^[g] z) = R^[g + 1] z := (Function.iterate_succ_apply' R g z).symm
    have hl := lam_step z g
    have hQ := gamma_succ_iff z g
    rw [h1]
    generalize R^[g] z = x0 at *
    generalize R^[g + 1] z = x1 at *
    by_cases hP : (g : ℕ∞) < gamma z
    · by_cases hx : x1 = x
      · subst hx
        by_cases hz : z < 2 * x1
        · have hq : ((g + 1 : ℕ) : ℕ∞) < gamma z := hQ.mpr ⟨hP, hz⟩
          rw [ite_of_pos' hz, ite_of_pos' rfl, ite_of_pos' ⟨rfl, hP⟩, ite_of_pos' ⟨rfl, hq⟩, ← mul_assoc,
            mul_comm (ENNReal.ofReal _) (b z), mul_assoc, hl]
        · have hq : ¬ ((g + 1 : ℕ) : ℕ∞) < gamma z := fun h => hz (hQ.mp h).2
          rw [ite_of_neg' hz, ite_of_neg' (fun h => hq h.2)]
      · have hq : ¬ (x = x1 ∧ ((g + 1 : ℕ) : ℕ∞) < gamma z) := fun h => hx h.1.symm
        by_cases hz : z < 2 * x
        · rw [ite_of_pos' hz, ite_of_neg' hx, ite_of_neg' hq]
        · rw [ite_of_neg' hz, ite_of_neg' hq]
    · have hq : ¬ (x = x1 ∧ ((g + 1 : ℕ) : ℕ∞) < gamma z) := fun h => hP (hQ.mp h.2).1
      by_cases hz : z < 2 * x
      · rw [ite_of_pos' hz, ite_of_neg' hq]
        by_cases hx : x1 = x
        · rw [ite_of_pos' hx, ite_of_neg' (fun h => hP h.2)]; simp
        · rw [ite_of_neg' hx]
      · rw [ite_of_neg' hz, ite_of_neg' hq]

/-! ## Values of `f_g` and `U_(H,g)` -/

theorem tsum_fg (g z : ℕ) : ∑' x, fg g z x =
    b z * (if (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0) := by
  rw [tsum_eq_single (R^[g] z)]
  · rw [fg_eq]
    by_cases h : (g : ℕ∞) < gamma z <;> simp [h]
  · intro x hx
    rw [fg_eq]
    simp [hx]

theorem fg_ne_top (g z x : ℕ) : fg g z x ≠ ⊤ := by
  rw [fg_eq]
  split_ifs
  · exact ENNReal.mul_ne_top (b_ne_top z) ENNReal.ofReal_ne_top
  · exact ENNReal.zero_ne_top

theorem UU_eq (H g : ℕ) : UU H g = ∑ z ∈ band H, b z *
    (if (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0) := by
  unfold UU
  exact Finset.sum_congr rfl fun z _ => tsum_fg g z

theorem UU_ne_top (H g : ℕ) : UU H g ≠ ⊤ := by
  rw [UU_eq]
  refine ENNReal.sum_ne_top.mpr fun z _ => ENNReal.mul_ne_top (b_ne_top z) ?_
  split_ifs
  · exact ENNReal.ofReal_ne_top
  · exact ENNReal.zero_ne_top

/-! ## The guarded transfer identity -/

theorem Kop_FF (N z y : ℕ) : Kop (FF N) z y = ∑ g ∈ Finset.range N, fg (g + 1) z y := by
  simp only [fg_succ]
  unfold Kop FF
  by_cases hz : z < 2 * y
  · simp only [hz, ite_true]
    rw [← Summable.tsum_finsetSum (fun _ _ => ENNReal.summable)]
    refine tsum_congr fun x => ?_
    by_cases hx : R x = y
    · simp [hx, Finset.mul_sum]
    · simp [hx]
  · simp [hz]

theorem FF_succ_identity (N z x : ℕ) :
    ∑ g ∈ Finset.range N, fg (g + 1) z x + f0 z x = FF N z x + fg N z x := by
  unfold FF
  rw [← fg_zero, ← Finset.sum_range_succ' (fun g => fg g z x) N,
    Finset.sum_range_succ (fun g => fg g z x) N]

theorem part1 (N z x : ℕ) :
    FF N z x ≠ ⊤ ∧ fg N z x ≠ ⊤ ∧ Kop (FF N) z x ≠ ⊤ ∧ f0 z x ≠ ⊤ ∧
    (Kop (FF N) z x).toReal =
      (FF N z x).toReal - (f0 z x).toReal + (fg N z x).toReal := by
  have hF : FF N z x ≠ ⊤ := ENNReal.sum_ne_top.mpr fun g _ => fg_ne_top g z x
  have h0 : f0 z x ≠ ⊤ := fg_ne_top 0 z x
  have hN : fg N z x ≠ ⊤ := fg_ne_top N z x
  have hK : Kop (FF N) z x ≠ ⊤ := by
    rw [Kop_FF]; exact ENNReal.sum_ne_top.mpr fun g _ => fg_ne_top _ z x
  refine ⟨hF, hN, hK, h0, ?_⟩
  have h := FF_succ_identity N z x
  rw [← Kop_FF] at h
  have h2 := congrArg ENNReal.toReal h
  rw [ENNReal.toReal_add hK h0, ENNReal.toReal_add hF hN] at h2
  linarith

/-! ## The signed-defect telescope -/

theorem telescope (u : ℕ → ℝ) (ρ : ℝ) (N : ℕ) :
    (1 - ρ) * ∑ g ∈ Finset.range N, u g =
      u 0 - u N + ∑ g ∈ Finset.range N, (u (g + 1) - ρ * u g) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, mul_add, ih]
    ring

theorem part2 (ρ : ℝ) (H N : ℕ) :
    (1 - ρ) * ∑ g ∈ Finset.range N, (UU H g).toReal =
      (UU H 0).toReal - (UU H N).toReal + ∑ g ∈ Finset.range N, Delta ρ H g :=
  telescope (fun g => (UU H g).toReal) ρ N

/-! ## The sum of the `U_(H,g)` is `D` -/

theorem tsum_UU (H : ℕ) :
    ∑' g, UU H g = ∑ z ∈ band H, b z * A z := by
  simp only [UU_eq]
  rw [Summable.tsum_finsetSum (fun _ _ => ENNReal.summable)]
  refine Finset.sum_congr rfl fun z _ => ?_
  rw [A, ENNReal.tsum_mul_left]

theorem sum_UU : ∑' H, ∑' g, UU H g = D := by
  simp only [tsum_UU]
  rw [← tsum_band (f := fun z => b z * A z) (by simp [b_zero]), D_eq]

theorem UU_zero (H : ℕ) : UU H 0 = bB H := by
  rw [UU_eq, bB]
  refine Finset.sum_congr rfl fun z _ => ?_
  simp [gamma_pos, tau, Collatz.L10836.lam_zero]

theorem sum_bB_ne_top : ∑' H, bB H ≠ ⊤ := by
  have h := moment_ne_top (κ := 0) (by norm_num)
  simp only [Real.rpow_zero, ENNReal.ofReal_one, mul_one] at h
  rw [tsum_band (f := b) b_zero] at h
  exact h

theorem delta_pos_le {ρ : ℝ} (hρ : 0 < ρ) (H g : ℕ) :
    ENNReal.ofReal (max (Delta ρ H g) 0) ≤ UU H (g + 1) := by
  have h0 : 0 ≤ (UU H g).toReal := ENNReal.toReal_nonneg
  have h1 : 0 ≤ (UU H (g + 1)).toReal := ENNReal.toReal_nonneg
  calc ENNReal.ofReal (max (Delta ρ H g) 0) ≤ ENNReal.ofReal (UU H (g + 1)).toReal := by
        apply ENNReal.ofReal_le_ofReal
        refine max_le ?_ h1
        unfold Delta
        nlinarith
    _ = UU H (g + 1) := ENNReal.ofReal_toReal (UU_ne_top _ _)

theorem delta_budget {ρ : ℝ} (hρ1 : ρ < 1) (H : ℕ) :
    ENNReal.ofReal (1 - ρ) * ∑' g, UU H g ≤
      bB H + ∑' g, ENNReal.ofReal (max (Delta ρ H g) 0) := by
  rw [← ENNReal.tsum_mul_left]
  refine ENNReal.tsum_le_of_sum_range_le fun N => ?_
  have hreal : (1 - ρ) * ∑ g ∈ Finset.range N, (UU H g).toReal ≤
      (UU H 0).toReal + ∑ g ∈ Finset.range N, max (Delta ρ H g) 0 := by
    rw [part2 ρ H N]
    have h1 : 0 ≤ (UU H N).toReal := ENNReal.toReal_nonneg
    have h2 : ∑ g ∈ Finset.range N, Delta ρ H g ≤ ∑ g ∈ Finset.range N, max (Delta ρ H g) 0 :=
      Finset.sum_le_sum fun g _ => le_max_left _ _
    linarith
  have hnn : ∀ g ∈ Finset.range N, 0 ≤ max (Delta ρ H g) 0 := fun g _ => le_max_right _ _
  have h3 := ENNReal.ofReal_le_ofReal hreal
  rw [ENNReal.ofReal_add ENNReal.toReal_nonneg (Finset.sum_nonneg hnn),
    ENNReal.ofReal_sum_of_nonneg hnn, ENNReal.ofReal_toReal (UU_ne_top _ _),
    ENNReal.ofReal_mul (by linarith), ENNReal.ofReal_sum_of_nonneg
      (fun g _ => ENNReal.toReal_nonneg)] at h3
  simp only [ENNReal.ofReal_toReal (UU_ne_top _ _)] at h3
  rw [← UU_zero H, ← Finset.mul_sum]
  calc _ ≤ _ := h3
    _ ≤ _ := by
      gcongr
      exact ENNReal.sum_le_tsum _

theorem part6 {ρ : ℝ} (hρ0 : 0 < ρ) (hρ1 : ρ < 1) :
    ((∑' p : ℕ × ℕ, ENNReal.ofReal (max (Delta ρ p.1 p.2) 0) ≠ ⊤) ↔ D ≠ ⊤) := by
  rw [ENNReal.tsum_prod (f := fun H g => ENNReal.ofReal (max (Delta ρ H g) 0))]
  constructor
  · intro hP hD
    have h1 : ENNReal.ofReal (1 - ρ) * D ≤
        ∑' H, bB H + ∑' H, ∑' g, ENNReal.ofReal (max (Delta ρ H g) 0) := by
      rw [← ENNReal.tsum_add, ← sum_UU, ← ENNReal.tsum_mul_left]
      exact ENNReal.tsum_le_tsum fun H => delta_budget hρ1 H
    rw [hD, ENNReal.mul_top (by simpa using hρ1)] at h1
    exact (ENNReal.add_ne_top.mpr ⟨sum_bB_ne_top, hP⟩) (top_le_iff.mp h1)
  · intro hD hP
    have h1 : ∑' H, ∑' g, ENNReal.ofReal (max (Delta ρ H g) 0) ≤ D := by
      rw [← sum_UU]
      refine ENNReal.tsum_le_tsum fun H => ?_
      calc ∑' g, ENNReal.ofReal (max (Delta ρ H g) 0) ≤ ∑' g, UU H (g + 1) :=
            ENNReal.tsum_le_tsum fun g => delta_pos_le hρ0 H g
        _ ≤ ∑' g, UU H g :=
            ENNReal.tsum_comp_le_tsum_of_injective Nat.succ_injective (fun g => UU H g)
    rw [hP] at h1
    exact hD (top_le_iff.mp h1)

/-! ## The carry factor -/

theorem rr_nonneg (x : ℕ) : 0 ≤ rr x := Real.rpow_nonneg (Collatz.L10836.lam_pos _ _).le _

theorem sigma_pos : 0 < sigma := by unfold sigma; norm_num

theorem R_zero : R 0 = 0 := by
  unfold R
  exact Function.iterate_fixed (by simp [collatzT]) _

theorem R_pos {x : ℕ} (hx : 1 ≤ x) : 1 ≤ R x := iter_pos hx _

theorem CR_eq_carry {x : ℕ} (hx : 1 ≤ x) : CR x = carry (ell x) x := by
  have h := orbit_formula (m := x) hx (ell x)
  have hl := Collatz.L10836.lam_pos (ell x) x
  have hx' : (0 : ℝ) < x := by exact_mod_cast hx
  unfold CR
  have : (R x : ℝ) = (x : ℝ) * lam (ell x) x * carry (ell x) x := h
  rw [this]
  field_simp

theorem one_le_CR {x : ℕ} (hx : 1 ≤ x) : 1 ≤ CR x := by
  rw [CR_eq_carry hx]
  exact Collatz.L10836.carry_ge_one _ _

theorem CR_rpow_le_one (x : ℕ) : CR x ^ (-sigma) ≤ 1 := by
  by_cases hx : 1 ≤ x
  · exact Real.rpow_le_one_of_one_le_of_nonpos (one_le_CR hx) (by linarith [sigma_pos])
  · have : x = 0 := by omega
    subst this
    simp [CR, R_zero, Real.zero_rpow (neg_ne_zero.mpr sigma_pos.ne')]

theorem rr_mul (x : ℕ) :
    rr x * ((R x : ℕ) : ℝ) ^ (-sigma) = (x : ℝ) ^ (-sigma) * CR x ^ (-sigma) := by
  by_cases hx : 1 ≤ x
  · have h := orbit_formula (m := x) hx (ell x)
    have hl := Collatz.L10836.lam_pos (ell x) x
    have hx' : (0 : ℝ) < x := by exact_mod_cast hx
    have hc : (0 : ℝ) < CR x := by linarith [one_le_CR hx]
    have hR : (R x : ℝ) = lam (ell x) x * (x : ℝ) * CR x := by
      rw [CR_eq_carry hx]
      have : (R x : ℝ) = (x : ℝ) * lam (ell x) x * carry (ell x) x := h
      rw [this]; ring
    rw [hR, Real.mul_rpow (by positivity) hc.le, Real.mul_rpow hl.le hx'.le]
    unfold rr
    rw [Real.rpow_neg hl.le]
    have : lam (ell x) x ^ sigma ≠ 0 := (Real.rpow_pos_of_pos hl _).ne'
    field_simp
  · have : x = 0 := by omega
    subst this
    simp [R_zero, Real.zero_rpow (neg_ne_zero.mpr sigma_pos.ne')]

/-! ## The carry pairing -/

/-- The weight `x^(-sigma) C_R(x)^(-sigma) 1_(R(x)>z/2)`. -/
noncomputable def wa (z x : ℕ) : ℝ :=
  ((x : ℝ) ^ (-sigma)) * CR x ^ (-sigma) * (if z < 2 * R x then 1 else 0)

/-- The weight `x^(-sigma) [1 - C_R(x)^(-sigma) 1_(R(x)>z/2)]`. -/
noncomputable def wc (z x : ℕ) : ℝ :=
  ((x : ℝ) ^ (-sigma)) * (1 - CR x ^ (-sigma) * (if z < 2 * R x then 1 else 0))

theorem wa_nonneg (z x : ℕ) : 0 ≤ wa z x := by
  unfold wa
  have : 0 ≤ CR x ^ (-sigma) := by
    by_cases hx : 1 ≤ x
    · exact Real.rpow_nonneg (by linarith [one_le_CR hx]) _
    · have : x = 0 := by omega
      subst this
      rw [show CR 0 = 0 by simp [CR, R_zero]]
      exact Real.rpow_nonneg le_rfl _
  split_ifs <;> positivity

theorem wc_nonneg (z x : ℕ) : 0 ≤ wc z x := by
  unfold wc
  have h := CR_rpow_le_one x
  have : 0 ≤ (x : ℝ) ^ (-sigma) := Real.rpow_nonneg (by positivity) _
  have h1 : CR x ^ (-sigma) * (if z < 2 * R x then 1 else 0) ≤ 1 := by
    split_ifs
    · linarith
    · simp
  exact mul_nonneg this (by linarith)

theorem wa_add_wc (z x : ℕ) : wa z x + wc z x = (x : ℝ) ^ (-sigma) := by
  unfold wa wc; ring

theorem pair_K (f : ℕ → ℕ → ℝ≥0∞) (z : ℕ) :
    ∑' y : ℕ, Kop f z y * ENNReal.ofReal ((y : ℝ) ^ (-sigma)) =
      ∑' x : ℕ, f z x * ENNReal.ofReal (wa z x) := by
  have h1 : ∀ y : ℕ, Kop f z y * ENNReal.ofReal ((y : ℝ) ^ (-sigma)) =
      ∑' x : ℕ, if z < 2 * y ∧ R x = y then
        ENNReal.ofReal (rr x) * f z x * ENNReal.ofReal ((y : ℝ) ^ (-sigma)) else 0 := by
    intro y
    unfold Kop
    by_cases hz : z < 2 * y
    · simp only [hz, ite_true, true_and]
      rw [← ENNReal.tsum_mul_right]
      refine tsum_congr fun x => ?_
      by_cases hx : R x = y <;> simp [hx]
    · simp [hz]
  simp only [h1]
  rw [ENNReal.tsum_comm]
  refine tsum_congr fun x => ?_
  rw [tsum_eq_single (R x)]
  · by_cases hz : z < 2 * R x
    · have hwa : wa z x = rr x * ((R x : ℕ) : ℝ) ^ (-sigma) := by
        unfold wa; rw [ite_of_pos' hz, mul_one, rr_mul]
      simp only [hz, and_self, ite_true]
      rw [hwa, ENNReal.ofReal_mul (rr_nonneg x)]
      ring
    · simp [hz, wa]
  · intro y hy
    simp [Ne.symm hy]

/-- The paired mass `p_g(z) = sum_x f_g(z,x) x^(-sigma)`. -/
noncomputable def pp (g z : ℕ) : ℝ≥0∞ :=
  ∑' x : ℕ, fg g z x * ENNReal.ofReal ((x : ℝ) ^ (-sigma))

theorem pair_step (g z : ℕ) :
    pp (g + 1) z + ∑' x : ℕ, fg g z x * ENNReal.ofReal (wc z x) = pp g z := by
  have h1 : pp (g + 1) z = ∑' x : ℕ, fg g z x * ENNReal.ofReal (wa z x) := by
    unfold pp
    rw [fg_succ]
    exact pair_K (fg g) z
  rw [h1, ← ENNReal.tsum_add]
  unfold pp
  refine tsum_congr fun x => ?_
  rw [← mul_add, ← ENNReal.ofReal_add (wa_nonneg z x) (wc_nonneg z x), wa_add_wc]

theorem pp_zero (z : ℕ) : pp 0 z = b z * ENNReal.ofReal ((z : ℝ) ^ (-sigma)) := by
  unfold pp
  rw [tsum_eq_single z]
  · simp [fg_zero, f0]
  · intro x hx
    simp [fg_zero, f0, hx]

theorem pp_le (g z : ℕ) : pp g z ≤ pp 0 z := by
  induction g with
  | zero => exact le_rfl
  | succ g ih => exact le_trans (le_add_right le_rfl |>.trans_eq (pair_step g z)) ih

theorem pp_ne_top (g z : ℕ) : pp g z ≠ ⊤ := by
  refine ne_top_of_le_ne_top ?_ (pp_le g z)
  rw [pp_zero]
  exact ENNReal.mul_ne_top (b_ne_top z) ENNReal.ofReal_ne_top

theorem pair_sum (N z : ℕ) :
    ∑ g ∈ Finset.range N, ∑' x : ℕ, fg g z x * ENNReal.ofReal (wc z x) + pp N z = pp 0 z := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ, add_assoc, add_comm _ (pp (N + 1) z), pair_step, ih]

theorem rpow_neg_le (z : ℕ) (hz : 1 ≤ z) :
    (z : ℝ) ^ (-sigma) ≤ (2 : ℝ) ^ sigma * ((z : ℝ) + 1) ^ (-sigma) := by
  have hz' : (1 : ℝ) ≤ z := by exact_mod_cast hz
  have h1 : ((z : ℝ) + 1) ^ sigma ≤ (2 : ℝ) ^ sigma * (z : ℝ) ^ sigma := by
    rw [← Real.mul_rpow (by norm_num) (by linarith)]
    exact Real.rpow_le_rpow (by linarith) (by linarith) sigma_pos.le
  have h2 : 0 < (z : ℝ) ^ sigma := Real.rpow_pos_of_pos (by linarith) _
  have h3 : 0 < ((z : ℝ) + 1) ^ sigma := Real.rpow_pos_of_pos (by linarith) _
  rw [Real.rpow_neg (by linarith), Real.rpow_neg (by linarith), ← div_eq_mul_inv,
    inv_eq_one_div, div_le_div_iff₀ h2 h3]
  linarith

theorem initMass_ne_top : initMass ≠ ⊤ := by
  have h := moment_ne_top (κ := -sigma) (by linarith [sigma_pos])
  have h2 : initMass ≤ ENNReal.ofReal ((2 : ℝ) ^ sigma) *
      ∑' z : ℕ, b z * ENNReal.ofReal (((z : ℝ) + 1) ^ (-sigma)) := by
    unfold initMass
    rw [← ENNReal.tsum_mul_left]
    refine ENNReal.tsum_le_tsum fun z => ?_
    by_cases hz : 1 ≤ z
    · calc b z * ENNReal.ofReal ((z : ℝ) ^ (-sigma))
          ≤ b z * ENNReal.ofReal ((2 : ℝ) ^ sigma * ((z : ℝ) + 1) ^ (-sigma)) := by
            gcongr
            exact rpow_neg_le z hz
        _ = _ := by
            rw [ENNReal.ofReal_mul (Real.rpow_nonneg (by norm_num) _)]
            ring
    · have : z = 0 := by omega
      subst this
      simp [b_zero]
  exact ne_top_of_le_ne_top (ENNReal.mul_ne_top ENNReal.ofReal_ne_top h) h2

theorem part5 (N : ℕ) : initMass ≠ ⊤ ∧ termMass N ≠ ⊤ ∧ charge N ≠ ⊤ ∧
    (charge N).toReal = initMass.toReal - (termMass N).toReal := by
  have h : charge N + termMass N = initMass := by
    unfold charge termMass initMass
    rw [← ENNReal.tsum_add]
    refine tsum_congr fun z => ?_
    rw [← pp_zero, ← pair_sum N z]
    rfl
  have hc : charge N ≠ ⊤ := ne_top_of_le_ne_top initMass_ne_top (h ▸ le_self_add)
  have ht : termMass N ≠ ⊤ := ne_top_of_le_ne_top initMass_ne_top (h ▸ le_add_self)
  refine ⟨initMass_ne_top, ht, hc, ?_⟩
  have h2 := congrArg ENNReal.toReal h
  rw [ENNReal.toReal_add hc ht] at h2
  linarith

/-- The charge identity, signed-defect telescope and finiteness equivalence. -/
theorem claim : statement :=
  ⟨part1, UU_ne_top, fun ρ _ _ H N => part2 ρ H N, fun _ hx => one_le_CR hx, part5,
    fun _ h0 h1 => part6 h0 h1⟩

end Collatz.L10844
