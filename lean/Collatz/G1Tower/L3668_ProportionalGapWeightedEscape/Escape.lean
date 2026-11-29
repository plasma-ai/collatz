/-
Collatz/G1Tower/L3668_ProportionalGapWeightedEscape/Escape.lean -- the Gram--Schmidt bound for `N_h` and the conditional exclusion of the positive integer bank.
-/
import Collatz.G1Tower.L3668_ProportionalGapWeightedEscape.Glue
import Collatz.G1Tower.L3668_ProportionalGapWeightedEscape.Estimate
import Collatz.G1Tower.L3650_ProportionalGapNormalization.Proof

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

theorem abs_coord_le_norm (v : Euc) (i : Option (Fin 3 × Fin 20)) : |v i| ≤ ‖v‖ := by
  have := PiLp.norm_apply_le v i
  simpa using this

theorem norm_le_of_coord (v : Euc) {m : ℝ} (hm : 0 ≤ m) (hv : ∀ i, |v i| ≤ m) : ‖v‖ ≤ 8 * m := by
  rw [EuclideanSpace.norm_eq]
  have h1 : ∑ i, ‖v i‖ ^ 2 ≤ ∑ _i : Option (Fin 3 × Fin 20), m ^ 2 := by
    refine Finset.sum_le_sum fun i _ => ?_
    rw [Real.norm_eq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) (hv i) 2
  have h2 : ∑ _i : Option (Fin 3 × Fin 20), m ^ 2 = 61 * m ^ 2 := by
    simp [Finset.sum_const, Fintype.card_option]
  rw [h2] at h1
  calc Real.sqrt (∑ i, ‖v i‖ ^ 2) ≤ Real.sqrt (61 * m ^ 2) := Real.sqrt_le_sqrt h1
    _ ≤ 8 * m := by
      rw [Real.sqrt_le_left (by positivity)]
      nlinarith

theorem gamma_pos {v : Fin 55 → Euc} (hv : LinearIndependent ℝ v) : 0 < gamma v := by
  unfold gamma
  obtain ⟨i, -, hi⟩ := Finset.exists_mem_eq_inf' (s := (Finset.univ : Finset (Fin 55)))
    ⟨0, Finset.mem_univ _⟩ (fun i => ‖gramSchmidt ℝ v i‖)
  rw [hi]
  exact norm_pos_iff.2 (gramSchmidt_ne_zero i hv)

theorem gamma_le_norm (η : ℤ) {h : ℕ}
    (b : Module.Basis (Fin 55) ℤ ↥(Submodule.span ℤ (Nh η h))) {w : Euc} (hw : w ∈ Nh η h)
    (hw0 : w ≠ 0) : gamma (fun i => ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc)) ≤ ‖w‖ := by
  classical
  have hwS : w ∈ Submodule.span ℤ (Nh η h) := Submodule.subset_span hw
  obtain ⟨z, hz⟩ : ∃ z : Fin 55 → ℤ, z = fun i => b.repr ⟨w, hwS⟩ i := ⟨_, rfl⟩
  have hsum : w = ∑ i, (z i : ℝ) • ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc) := by
    rw [hz]
    have := b.sum_repr ⟨w, hwS⟩
    have h2 := congrArg (fun y : ↥(Submodule.span ℤ (Nh η h)) => (y : Euc)) this
    simp only [Submodule.coe_sum, Submodule.coe_smul] at h2
    refine h2.symm.trans (Finset.sum_congr rfl fun i _ => ?_)
    exact (Int.cast_smul_eq_zsmul ℝ _ _).symm
  have hz0 : z ≠ 0 := by
    intro h0
    apply hw0
    rw [hsum]
    simp only [h0, Pi.zero_apply, Int.cast_zero, zero_smul, Finset.sum_const_zero]
  obtain ⟨j, hj⟩ := gs_lower (fun i => ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc)) z hz0 w hsum
  unfold gamma
  refine (Finset.inf'_le _ (Finset.mem_univ j)).trans ?_
  exact hj

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

theorem form_ne (η : ℤ) {h : ℕ} (hh : 1 ≤ h) {x : Vec} (hx : x ∈ Sh 3 h) (hxB : x ∉ Bh η h)
    {c : ℤ × ℤ} (hc : IsForm 3 η h x c) (M : ℤ) : c.1 * M + c.2 ≠ 0 := by
  intro H
  have hd1 : (3 : ℤ) ^ eh h ∣ c.1 := c1_div hh hc
  have hd2 : ¬ (3 : ℤ) ^ eh h ∣ c.2 := fun hd => hxB ⟨hx, by rw [c0_eq hc]; exact hd⟩
  apply hd2
  have : c.2 = -(c.1 * M) := by linarith
  rw [this]
  exact (hd1.mul_right M).neg_right

theorem KK_nonneg (h : ℕ) : 0 ≤ KK h := by
  have := KK_ge h
  have h2 : (0 : ℝ) ≤ (299 / 20 : ℝ) * (h : ℝ) ^ 2 := by positivity
  exact_mod_cast h2.trans this

theorem val_bound (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) {x : Vec} (hx : x ∈ Sh 3 h)
    {c : ℤ × ℤ} (hc : IsForm 3 η h x c) (M : ℕ) (hM0 : 0 < M)
    (hρ : ((M : ℤ) : ℚ_[2]) = Collatz.L3650.rho 3 η) (hne : c.1 * (M : ℤ) + c.2 ≠ 0) :
    ∃ n : ℕ, (n : ℝ) = (KK h : ℝ) ∧ (2 : ℝ) ^ n ≤ M * (|(c.1 : ℝ)| + |(c.2 : ℝ)|) := by
  have ha : Odd (3 : ℕ) := by decide
  have hv := value_bound ha hη hh hx hc
  rw [← hρ] at hv
  obtain ⟨n, hn⟩ : ∃ n : ℕ, (n : ℤ) = KK h := ⟨(KK h).toNat, Int.toNat_of_nonneg (KK_nonneg h)⟩
  refine ⟨n, by rw [← hn]; norm_cast, ?_⟩
  have hv' : ‖((c.1 * (M : ℤ) + c.2 : ℤ) : ℚ_[2])‖ ≤ ((2 : ℕ) : ℝ) ^ (-(n : ℤ)) := by
    push_cast
    rw [hn]
    simpa using hv
  have hdvd := (Padic.norm_int_le_pow_iff_dvd (p := 2) _ _).1 hv'
  have hle : ((2 : ℤ) ^ n : ℤ) ≤ |c.1 * (M : ℤ) + c.2| :=
    Int.le_of_dvd (abs_pos.2 hne) ((dvd_abs _ _).2 (by exact_mod_cast hdvd))
  have hle' : (2 : ℝ) ^ n ≤ |(c.1 : ℝ) * M + c.2| := by exact_mod_cast hle
  refine hle'.trans ?_
  calc |(c.1 : ℝ) * M + c.2| ≤ |(c.1 : ℝ) * M| + |(c.2 : ℝ)| := abs_add_le _ _
    _ = |(c.1 : ℝ)| * M + |(c.2 : ℝ)| := by rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ M)]
    _ ≤ M * (|(c.1 : ℝ)| + |(c.2 : ℝ)|) := by
      have hM1 : (1 : ℝ) ≤ M := by exact_mod_cast hM0
      nlinarith [abs_nonneg (c.1 : ℝ), abs_nonneg (c.2 : ℝ)]

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

theorem hT_ok {h : ℕ} {C : ℝ} (hHC : 132 * (|C| + 3) ≤ h) :
    (h : ℝ) ^ 2 / 20 + C * h + 3 < (eh h : ℝ) * Real.logb 2 3 / 55 := by
  have hα := logb_three_gt
  have he : (0 : ℝ) < eh h := by unfold eh; positivity
  have h1 : (eh h : ℝ) * (19 / 12) < (eh h : ℝ) * Real.logb 2 3 := mul_lt_mul_of_pos_left hα he
  have hh0 : (0 : ℝ) ≤ h := by positivity
  have hC : C * h ≤ |C| * h := mul_le_mul_of_nonneg_right (le_abs_self _) hh0
  have h396 : (396 : ℝ) ≤ h := by
    have := abs_nonneg C
    nlinarith
  have hE : (eh h : ℝ) = 2 * (h : ℝ) ^ 2 + 29 * h + 60 := by unfold eh; push_cast; ring
  rw [lt_div_iff₀ (by norm_num)]
  nlinarith [abs_nonneg C]

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

theorem coordMax_le (x : Vec) {m : ℝ} (h : ∀ p, |(x p : ℝ)| ≤ m) : coordMax x ≤ m :=
  Finset.sup'_le _ _ fun p _ => h p

/-- the weighted vector of the nonzero input of L3667 is short -/
theorem norm_E_x0 {η : ℤ} {h : ℕ} {T : ℝ} {x : Vec} (hx0 : (2 : ℝ) ^ pp h * coordMax x ≤ (2 : ℝ) ^ T)
    {c : ℤ × ℤ} (hc : IsForm 3 η h x c) (hc1 : |(c.1 : ℝ)| ≤ (2 : ℝ) ^ T) :
    ‖Ehx h x‖ ≤ 8 * (2 : ℝ) ^ T := by
  refine norm_le_of_coord _ (by positivity) fun i => ?_
  rcases i with _ | p
  · rw [Ehx_apply_none, c1_eq hc]; exact hc1
  · rw [Ehx_apply_some, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ 2 ^ pp h)]
    exact (mul_le_mul_of_nonneg_left (abs_le_coordMax x p) (by positivity)).trans hx0

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

theorem no_bank (η : ℤ) (hη : η = 1 ∨ η = -1)
    (bs : (h : ℕ) → 1 ≤ h → Module.Basis (Fin 55) ℤ ↥(Submodule.span ℤ (Nh η h)))
    (hcof : ∃ C : ℝ, ∀ H : ℕ, ∃ h : ℕ, H ≤ h ∧ ∃ hh : 1 ≤ h,
      delta (fun i => ((bs h hh i : ↥(Submodule.span ℤ (Nh η h))) : Euc)) ≤ (h : ℝ) ^ 2 / 20 + C * h) :
    ¬ ∃ M : ℤ, 0 < M ∧ ∀ i : ℕ, ∃ n : ℤ, Collatz.L3650.resetY ℚ 3 η (M : ℚ) i = n := by
  rintro ⟨M, hM0, hM⟩
  obtain ⟨C, hC⟩ := hcof
  obtain ⟨C₁, hC₁⟩ := weighted_part
  have hρ : ((M : ℤ) : ℚ_[2]) = Collatz.L3650.rho 3 η :=
    (Collatz.L3650.claim 3 (by norm_num) (by decide) η hη).2.2.1 M hM0 hM
  obtain ⟨Mn, hMn⟩ : ∃ Mn : ℕ, (Mn : ℤ) = M := ⟨M.toNat, Int.toNat_of_nonneg hM0.le⟩
  have hMn0 : 0 < Mn := by omega
  obtain ⟨h, hHle, hh, hδ⟩ := hC (max 15 (max ⌈132 * (|C| + 3)⌉₊ ⌈2 * (|C₁| + Mn + 6)⌉₊))
  have h15 : 15 ≤ h := (le_max_left _ _).trans hHle
  have hHC : 132 * (|C| + 3) ≤ (h : ℝ) :=
    (Nat.le_ceil _).trans (by exact_mod_cast ((le_max_left _ _).trans (le_max_right _ _)).trans hHle)
  have hH1 : 2 * (|C₁| + Mn + 6) ≤ (h : ℝ) :=
    (Nat.le_ceil _).trans (by exact_mod_cast ((le_max_right _ _).trans (le_max_right _ _)).trans hHle)
  have ha : Odd (3 : ℕ) := by decide
  set b := bs h hh with hb
  obtain ⟨hind, hpos, y, hyL, hy0, hymin, hy55⟩ := lattice_main η hη hh b
  set v : Fin 55 → Euc := fun i => ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc) with hv
  have hγ := gamma_pos hind
  have hκ : 0 < covol v := Real.sqrt_pos.2 hpos
  have hκ2 : (covol v) ^ 2 = (gramM v).det := Real.sq_sqrt hpos.le
  have hylt : ‖y‖ < gamma v := by
    refine norm_lt_gamma (e := eh h) (norm_pos_iff.2 hy0) hγ ?_ hδ ?_
    · rw [hκ2]; exact hy55
    · have := hT_ok (C := C) hHC
      linarith
  -- the input behind `y`
  obtain ⟨x, hxS, hxy⟩ : y ∈ Ehx h '' Sh 3 h := by
    have : y ∈ (LS hh : Set Euc) := by
      have := hyL
      rwa [← coe_LS hh] at this
    rw [coe_LS hh] at this
    exact this
  have hxB : x ∉ Bh η h := by
    intro hxB
    have hyN : y ∈ Nh η h := ⟨x, hxB, hxy⟩
    exact absurd (gamma_le_norm η b hyN hy0) (not_le.2 hylt)
  obtain ⟨c, hc⟩ := form_exists ha hη hh x
  obtain ⟨x0, hx0S, hx0ne, hx0cm, hx0c⟩ := hC₁ η hη h hh
  obtain ⟨c0', hc0'⟩ := form_exists ha hη hh x0
  obtain ⟨T0, hT0⟩ : ∃ T0 : ℝ, T0 = (3862 / 275 : ℝ) * h ^ 2 + C₁ * h := ⟨_, rfl⟩
  rw [← hT0] at hx0cm hx0c
  have hE0 : ‖Ehx h x0‖ ≤ 8 * (2 : ℝ) ^ T0 := norm_E_x0 hx0cm hc0' (hx0c c0' hc0').1
  have hE0L : Ehx h x0 ∈ Lh h := ⟨x0, hx0S, rfl⟩
  have hE0ne : Ehx h x0 ≠ 0 := by
    intro h0
    apply hx0ne
    exact Eadd_injective hh (by rw [Eadd_apply, h0, map_zero])
  have hY : ‖y‖ ≤ 8 * (2 : ℝ) ^ T0 := (hymin _ hE0L hE0ne).trans hE0
  have hc1 : |(c.1 : ℝ)| ≤ ‖y‖ := by
    rw [← hxy, ← c1_eq hc]
    exact abs_coord_le_norm (Ehx h x) none
  have hxp : ∀ p, (2 : ℝ) ^ pp h * |(x p : ℝ)| ≤ ‖y‖ := by
    intro p
    have := abs_coord_le_norm y (some p)
    rw [← hxy, Ehx_apply_some, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ 2 ^ pp h)] at this
    rw [← hxy]
    exact this
  have hB : coordMax x ≤ (2 : ℝ) ^ (T0 + 3 - (pp h : ℝ)) := by
    refine coordMax_le x fun p => ?_
    have h2p : (0 : ℝ) < (2 : ℝ) ^ pp h := by positivity
    have e : (2 : ℝ) ^ (T0 + 3 - (pp h : ℝ)) = 8 * (2 : ℝ) ^ T0 / (2 : ℝ) ^ pp h := by
      rw [Real.rpow_sub (by norm_num), Real.rpow_add (by norm_num), Real.rpow_natCast]
      norm_num
      ring
    rw [e, le_div_iff₀ h2p]
    calc |(x p : ℝ)| * (2 : ℝ) ^ pp h = (2 : ℝ) ^ pp h * |(x p : ℝ)| := by ring
      _ ≤ ‖y‖ := hxp p
      _ ≤ _ := hY
  have hR := Rmaj_le_gen hh hB
  have hR2 : Rmaj 3 h (coordMax x) ≤ (2 : ℝ) ^ (T0 + 3) :=
    hR.trans (Real.rpow_le_rpow_of_exponent_le (by norm_num) (exponent_ok h15 T0))
  obtain ⟨-, hnorm⟩ := real_part ha le_rfl hη hxS hc
  have h8 : (8 : ℝ) * (2 : ℝ) ^ T0 = (2 : ℝ) ^ (T0 + 3) := by
    rw [Real.rpow_add (by norm_num)]
    norm_num
    ring
  have hS2 : |(c.1 : ℝ)| + |(c.2 : ℝ)| ≤ (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + C₁ * h + 5) := by
    rw [← hT0]
    have h32 : (2 : ℝ) ^ (T0 + 5) = 4 * (2 : ℝ) ^ (T0 + 3) := by
      rw [Real.rpow_add (by norm_num), Real.rpow_add (by norm_num)]
      norm_num
      ring
    have hpos3 : (0 : ℝ) < (2 : ℝ) ^ (T0 + 3) := by positivity
    rw [h32]
    have hc1' : |(c.1 : ℝ)| ≤ (2 : ℝ) ^ (T0 + 3) := by rw [← h8]; exact hc1.trans hY
    linarith
  have hne := form_ne η hh hxS hxB hc M
  obtain ⟨n, hn, h2n⟩ := val_bound η hη hh hxS hc Mn hMn0 (by rw [hMn]; exact hρ)
    (by rw [hMn]; exact hne)
  have hK : (299 / 20 : ℝ) * h ^ 2 ≤ n := by rw [hn]; exact KK_ge h
  exact final_contra h15 hH1 hK h2n hS2

end Collatz.L3668
end
