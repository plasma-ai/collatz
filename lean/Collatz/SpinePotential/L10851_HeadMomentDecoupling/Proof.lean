/-
Collatz/SpinePotential/L10851_HeadMomentDecoupling/Proof.lean --
proof of claim L10851.

Wiki claim: wiki/theory/spine_potential/L10851_head_moment_decoupling
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Band mass: `pow_v3_layers` writes `A^(v3 n)` as a sum of divisor layers, the
  count `card_band_dvd` bounds each layer, and `band_pow_sum_le`,
  `VV_le_eight` give `W_H <= 8 * 2^(-3H/4)` (`A = 2^(7/5) < 8/3`).
* Omitted ancestry: `omitted_ancestry` splits `b(B_H)` at the bands `K < N`
  and sums the band payments `bKB_gt` of L10843 against `VV_le_eight`.
* The non-fresh part: `sum_b_mul` pushes `b` forward along the chains,
  `cT_succ_le` bounds a completed exit by the charge `(z/x)^sigma`
  (`lam_rpow_exit`), `b_le_fresh_add` and `fresh_tail_le` sum the tail over
  the bands above `z`, giving `II_le` and `II_div_le`.
* Holder decoupling: `holder_weighted` is the weighted Holder inequality in
  `ℝ≥0∞`; `sum_w_a_le` bounds the fresh term by `W_H M`, `sum_II_a_le` and
  `real_combo` the non-fresh term, and `holder_main` combines them.
* Moment condition: `aa_le_MM` bounds `a(z)` by a normalised `q`-mean
  (`VV_le_mul_ww`), giving `moment_poly`; `MM_le_of_aa_le` and `poly_moment`
  give the converse with `q = 2/eps`, `delta = eps/2`.
* Consequences: `sum_ba_ne_top` sums the Holder bands, `A_split` and
  `D_ne_top` pass to `D` through the identity of L10843, `D_eq_term` and
  `summable_term_of_D` restate `D` as the diagonal sum of L10835, whose
  proof gives the L529 consumer; `claim` composes the parts.
-/
import Collatz.SpinePotential.L10851_HeadMomentDecoupling.Statement
import Collatz.SpinePotential.L10843_SampledHalfDescentRenewal.Proof
import Collatz.SpinePotential.L10836_DiagonalSourceChargeIdentities.Proof
import Collatz.SpinePotential.L10835_CompleteDiagonalGreenConsumer.Proof
import Mathlib.Analysis.MeanInequalities

namespace Collatz.L10851

open Collatz.L10835
open Collatz.L10843
open scoped ENNReal

/-! ## The band bound on `W_H` -/

theorem aa_le_eight_thirds : Collatz.L10836.aa ≤ 8 / 3 := by
  refine le_of_pow_le_pow_left₀ (n := 5) (by norm_num) (by norm_num) ?_
  have : Collatz.L10836.aa ^ 5 = 128 := by
    unfold Collatz.L10836.aa
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  rw [this]; norm_num

/-- Layer decomposition of `A^(v3 n)`. -/
theorem pow_v3_layers (A : ℝ) {J n : ℕ} (hn : 1 ≤ n) (hJ : n < 3 ^ (J + 1)) :
    A ^ padicValNat 3 n =
      1 + ∑ j ∈ Finset.range J, if 3 ^ (j + 1) ∣ n then A ^ j * (A - 1) else 0 := by
  classical
  have hn0 : n ≠ 0 := by omega
  set v := padicValNat 3 n with hv
  have hvJ : v ≤ J := by
    have h1 : 3 ^ v ∣ n := pow_padicValNat_dvd
    have h2 : 3 ^ v ≤ n := Nat.le_of_dvd (by omega) h1
    have h3 : 3 ^ v < 3 ^ (J + 1) := lt_of_le_of_lt h2 hJ
    have := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 3)).mp h3
    omega
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hdiv : ∀ j, 3 ^ (j + 1) ∣ n ↔ j + 1 ≤ v := fun j => padicValNat_dvd_iff_le hn0
  simp_rw [hdiv]
  rw [← Finset.sum_filter]
  have hf : (Finset.range J).filter (fun j => j + 1 ≤ v) = Finset.range v := by
    ext j; simp only [Finset.mem_filter, Finset.mem_range]; omega
  rw [hf]
  have := geom_sum_mul A v
  have h2 : ∑ j ∈ Finset.range v, A ^ j * (A - 1) = A ^ v - 1 := by
    rw [← Finset.sum_mul]; exact this
  rw [h2]; ring

/-- Multiples of `d` among `m + 1`, `m` in a band. -/
theorem card_band_dvd (H d : ℕ) (hd : 0 < d) :
    (((band H).filter fun m => d ∣ m + 1).card : ℝ) ≤ (2 : ℝ) ^ H / d + 1 := by
  classical
  have hinj : ((band H).filter fun m => d ∣ m + 1).card ≤
      (Finset.Ioc (2 ^ H / d) (2 ^ (H + 1) / d)).card := by
    refine Finset.card_le_card_of_injOn (fun m => (m + 1) / d) ?_ ?_
    · intro m hm
      simp only [Finset.mem_coe, Finset.mem_filter, band, Finset.mem_Ico] at hm
      obtain ⟨⟨h1, h2⟩, k, hk⟩ := hm
      simp only [Finset.mem_coe, Finset.mem_Ioc]
      have e : (m + 1) / d = k := by rw [hk]; exact Nat.mul_div_cancel_left k hd
      rw [e]
      constructor
      · rw [Nat.div_lt_iff_lt_mul hd]
        have : 2 ^ H < d * k := by omega
        linarith
      · rw [Nat.le_div_iff_mul_le hd, mul_comm]; omega
    · intro m hm m' hm' h
      simp only [Finset.mem_coe, Finset.mem_filter] at hm hm'
      obtain ⟨-, k, hk⟩ := hm
      obtain ⟨-, k', hk'⟩ := hm'
      simp only at h
      have e : (m + 1) / d = k := by rw [hk]; exact Nat.mul_div_cancel_left k hd
      have e' : (m' + 1) / d = k' := by rw [hk']; exact Nat.mul_div_cancel_left k' hd
      rw [e, e'] at h
      subst h
      omega
  rw [Nat.card_Ioc] at hinj
  have h1 : 2 ^ (H + 1) / d - 2 ^ H / d ≤ 2 ^ H / d + 1 := by
    have h2 : 2 ^ (H + 1) / d < 2 ^ H / d + 2 ^ H / d + 2 := by
      rw [Nat.div_lt_iff_lt_mul hd]
      have a1 := Nat.lt_div_mul_add (a := 2 ^ H) hd
      have a2 := Nat.div_mul_le_self (2 ^ H) d
      have a3 : 2 ^ H = d * (2 ^ H / d) + 2 ^ H % d := (Nat.div_add_mod _ _).symm
      have a4 := Nat.mod_lt (2 ^ H) hd
      have : 2 ^ (H + 1) = 2 ^ H + 2 ^ H := by ring
      nlinarith
    generalize 2 ^ H / d = a at *
    generalize 2 ^ (H + 1) / d = x at *
    omega
  have h3 : ((band H).filter fun m => d ∣ m + 1).card ≤ 2 ^ H / d + 1 := hinj.trans h1
  have h4 : (((2 ^ H / d : ℕ)) : ℝ) ≤ (2 : ℝ) ^ H / d := by
    have := Nat.cast_div_le (α := ℝ) (m := 2 ^ H) (n := d)
    simpa using this
  calc (((band H).filter fun m => d ∣ m + 1).card : ℝ) ≤ ((2 ^ H / d + 1 : ℕ) : ℝ) := by
        exact_mod_cast h3
    _ ≤ _ := by push_cast; linarith

theorem card_band (H : ℕ) : (band H).card = 2 ^ H := by
  simp [band, pow_succ]; omega

theorem band_pow_sum_le (H : ℕ) :
    ∑ m ∈ band H, Collatz.L10836.aa ^ padicValNat 3 (m + 1) ≤ 8 * (2 : ℝ) ^ H := by
  classical
  set A := Collatz.L10836.aa with hA
  have hA1 : 1 ≤ A := Collatz.L10836.aa_one_le
  have hA3 : A < 3 := Collatz.L10836.aa_lt_three
  have hA8 : A ≤ 8 / 3 := aa_le_eight_thirds
  set J := Nat.log 3 (2 ^ (H + 1)) with hJ
  have hlay : ∀ m ∈ band H, A ^ padicValNat 3 (m + 1) =
      1 + ∑ j ∈ Finset.range J, if 3 ^ (j + 1) ∣ m + 1 then A ^ j * (A - 1) else 0 := by
    intro m hm
    simp only [band, Finset.mem_Ico] at hm
    refine pow_v3_layers A (by omega) ?_
    exact lt_of_le_of_lt (by omega) (Nat.lt_pow_succ_log_self (by norm_num) (2 ^ (H + 1)))
  rw [Finset.sum_congr rfl hlay, Finset.sum_add_distrib, Finset.sum_comm]
  have hcard : ∑ m ∈ band H, (1 : ℝ) = 2 ^ H := by
    simp [card_band]
  rw [hcard]
  have hj : ∀ j ∈ Finset.range J, ∑ m ∈ band H, (if 3 ^ (j + 1) ∣ m + 1 then A ^ j * (A - 1) else 0) ≤
      A ^ j * (A - 1) * ((2 : ℝ) ^ H / 3 ^ (j + 1) + 1) := by
    intro j _
    rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const, nsmul_eq_mul]
    have hc := card_band_dvd H (3 ^ (j + 1)) (by positivity)
    have h0 : 0 ≤ A ^ j * (A - 1) := mul_nonneg (by positivity) (by linarith)
    push_cast at hc
    calc _ = A ^ j * (A - 1) * ((((band H).filter fun m => 3 ^ (j + 1) ∣ m + 1).card : ℝ)) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left hc h0
  refine (add_le_add_right (Finset.sum_le_sum hj) _).trans ?_
  have e1 : ∑ j ∈ Finset.range J, A ^ j * (A - 1) * ((2 : ℝ) ^ H / 3 ^ (j + 1) + 1) =
      (A - 1) / 3 * (2 : ℝ) ^ H * ∑ j ∈ Finset.range J, (A / 3) ^ j +
        ∑ j ∈ Finset.range J, A ^ j * (A - 1) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [div_pow, pow_succ]
    field_simp
  have e2 : ∑ j ∈ Finset.range J, A ^ j * (A - 1) = A ^ J - 1 := by
    rw [← Finset.sum_mul]; exact geom_sum_mul A J
  have hr0 : 0 ≤ A / 3 := by positivity
  have hr1 : A / 3 < 1 := by rw [div_lt_one (by norm_num)]; exact hA3
  have e3 : ∑ j ∈ Finset.range J, (A / 3) ^ j ≤ 3 / (3 - A) := by
    have := (summable_geometric_of_lt_one hr0 hr1).sum_le_tsum (Finset.range J)
      (fun j _ => by positivity)
    rw [tsum_geometric_of_lt_one hr0 hr1] at this
    refine this.trans (le_of_eq ?_)
    field_simp
  have e4 : A ^ J ≤ 2 * (2 : ℝ) ^ H := by
    have h1 : A ^ J ≤ 3 ^ J := pow_le_pow_left₀ (by linarith) hA3.le J
    have h2 : 3 ^ J ≤ 2 ^ (H + 1) := Nat.pow_log_le_self 3 (by positivity)
    have h2' : (3 : ℝ) ^ J ≤ 2 ^ (H + 1) := by exact_mod_cast h2
    rw [pow_succ] at h2'
    linarith
  have e5 : (A - 1) / 3 * (3 / (3 - A)) ≤ 5 := by
    have h3 : 0 < 3 - A := by linarith
    rw [show (A - 1) / 3 * (3 / (3 - A)) = (A - 1) / (3 - A) by field_simp]
    rw [div_le_iff₀ h3]; linarith
  rw [e1, e2]
  have h2H : (0 : ℝ) ≤ (2 : ℝ) ^ H := by positivity
  have hq : 0 ≤ (A - 1) / 3 * (2 : ℝ) ^ H := by
    have : 0 ≤ A - 1 := by linarith
    positivity
  calc (2 : ℝ) ^ H + ((A - 1) / 3 * (2 : ℝ) ^ H * ∑ j ∈ Finset.range J, (A / 3) ^ j + (A ^ J - 1))
      ≤ (2 : ℝ) ^ H + ((A - 1) / 3 * (2 : ℝ) ^ H * (3 / (3 - A)) + (A ^ J - 1)) := by
        gcongr
    _ = (2 : ℝ) ^ H * (1 + (A - 1) / 3 * (3 / (3 - A))) + (A ^ J - 1) := by ring
    _ ≤ (2 : ℝ) ^ H * (1 + 5) + (2 * (2 : ℝ) ^ H - 1) := by gcongr
    _ ≤ 8 * (2 : ℝ) ^ H := by linarith

theorem VV_le_eight (H : ℕ) : VV H ≤ 8 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) := by
  have hu : (0 : ℝ) < ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) := by positivity
  have h1 : ∀ m ∈ band H, ww m ≤
      Collatz.L10836.aa ^ padicValNat 3 (m + 1) / ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) := by
    intro m hm
    rw [ww_eq_L, Collatz.L10836.ww_eq]
    have hm' : (2 : ℝ) ^ H ≤ (m : ℝ) + 1 := by
      simp only [band, Finset.mem_Ico] at hm
      have : 2 ^ H ≤ m + 1 := by omega
      exact_mod_cast this
    have h2 : ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) ≤ ((m : ℝ) + 1) ^ ((7 : ℝ) / 4) :=
      Real.rpow_le_rpow (by positivity) hm' (by norm_num)
    have := Collatz.L10836.aa_one_le
    exact div_le_div_of_nonneg_left (by positivity) hu h2
  calc VV H = ∑ m ∈ band H, ww m := rfl
    _ ≤ ∑ m ∈ band H, Collatz.L10836.aa ^ padicValNat 3 (m + 1) / ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) :=
        Finset.sum_le_sum h1
    _ = (∑ m ∈ band H, Collatz.L10836.aa ^ padicValNat 3 (m + 1)) /
          ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) := by rw [Finset.sum_div]
    _ ≤ (8 * (2 : ℝ) ^ H) / ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) :=
        div_le_div_of_nonneg_right (band_pow_sum_le H) hu.le
    _ = 8 * ((2 : ℝ) ^ H / ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4)) := by ring
    _ = _ := by rw [Collatz.L10836.two_pow_div_rpow]

/-! ## The omitted ancestry -/

theorem bKB_ne_top (K H : ℕ) : bKB K H ≠ ⊤ :=
  ne_top_of_le_ne_top ENNReal.ofReal_ne_top bKB_gt

theorem omitted_ancestry (N H : ℕ) :
    bB H - bNB N H ≤ ENNReal.ofReal
      (8 * (2 : ℝ) ^ (sigma * ((H : ℝ) + 1) - (sigma + 3 / 4) * N) /
        (1 - (2 : ℝ) ^ (-(sigma + 3 / 4)))) := by
  have hN : bNB N H = ∑ K ∈ Finset.range N, bKB K H := by
    unfold bNB bKB
    exact Finset.sum_comm
  have hsplit : bB H = bNB N H + ∑' j, bKB (j + N) H := by
    rw [bB_eq, hN]
    exact (Summable.sum_add_tsum_nat_add' (f := fun K => bKB K H) (k := N)
      ENNReal.summable).symm
  have hfin : bNB N H ≠ ⊤ := by
    rw [hN]
    exact ENNReal.sum_ne_top.mpr fun K _ => bKB_ne_top K H
  rw [hsplit, ENNReal.add_sub_cancel_left hfin]
  set c : ℝ := 8 * (2 : ℝ) ^ (sigma * ((H : ℝ) + 1) - (sigma + 3 / 4) * N) with hc
  have hc0 : 0 ≤ c := by positivity
  have hterm : ∀ j : ℕ, bKB (j + N) H ≤ ENNReal.ofReal (c * rho ^ j) := by
    intro j
    refine bKB_gt.trans (ENNReal.ofReal_le_ofReal ?_)
    have h1 := VV_le_eight (j + N)
    have h2 : (0 : ℝ) ≤ (2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - ((j + N : ℕ) : ℝ))) := by positivity
    refine (mul_le_mul_of_nonneg_left h1 h2).trans (le_of_eq ?_)
    unfold rho
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), hc]
    have e : (2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - ((j + N : ℕ) : ℝ))) *
        (8 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * ((j + N : ℕ) : ℝ))) =
        8 * ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - ((j + N : ℕ) : ℝ))) *
        (2 : ℝ) ^ (-((3 : ℝ) / 4) * ((j + N : ℕ) : ℝ))) := by ring
    rw [e]
    have e2 : 8 * (2 : ℝ) ^ (sigma * ((H : ℝ) + 1) - (sigma + 3 / 4) * N) *
        (2 : ℝ) ^ (-(sigma + 3 / 4) * (j : ℝ)) =
        8 * ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1) - (sigma + 3 / 4) * N) *
        (2 : ℝ) ^ (-(sigma + 3 / 4) * (j : ℝ))) := by ring
    rw [e2, ← Real.rpow_add (by norm_num), ← Real.rpow_add (by norm_num)]
    congr 2
    push_cast
    ring
  calc ∑' j, bKB (j + N) H ≤ ∑' j : ℕ, ENNReal.ofReal (c * rho ^ j) :=
        ENNReal.tsum_le_tsum hterm
    _ = ENNReal.ofReal (c * (1 - rho)⁻¹) := tsum_ofReal_geom hc0 rho_pos.le rho_lt_one
    _ = _ := by
        unfold rho
        congr 1

/-! ## Pushforward of `b` along the chains -/

/-- The mass `w(m) lambda_t(m)^sigma` carried by the index `i` of the chain of `m`,
times `phi` at the value reached. -/
noncomputable def cT (m i : ℕ) (phi : ℕ → ℝ≥0∞) : ℝ≥0∞ :=
  match chain m i with
  | some (x, t) => ENNReal.ofReal (ww m * lam t m ^ sigma) * phi x
  | none => 0

theorem bTerm_tsum_phi (K m i : ℕ) (phi : ℕ → ℝ≥0∞) :
    ∑' z, bTerm K z m i * phi z = if m ∈ band K then cT m i phi else 0 := by
  cases hc : chain m i with
  | none => simp [bTerm, cT, hc]
  | some p =>
    obtain ⟨z0, t⟩ := p
    rw [tsum_eq_single z0]
    · by_cases hk : m ∈ band K
      · simp [bTerm, cT, hc, hk]
      · simp [bTerm, hc, hk]
    · intro z hz
      simp [bTerm, hc, Ne.symm hz]

theorem sum_b_mul (phi : ℕ → ℝ≥0∞) :
    ∑' z, b z * phi z = ∑' m, ∑' i, if 1 ≤ m then cT m i phi else 0 := by
  have h1 : ∀ z, b z * phi z = ∑' K, ∑' m, ∑' i, bTerm K z m i * phi z := by
    intro z
    unfold b bK
    rw [← ENNReal.tsum_mul_right]
    refine tsum_congr fun K => ?_
    rw [← ENNReal.tsum_mul_right]
    refine tsum_congr fun m => ?_
    rw [← ENNReal.tsum_mul_right]
  rw [tsum_congr h1, tsum_perm4 (fun z K m i => bTerm K z m i * phi z)]
  refine tsum_congr fun m => tsum_congr fun i => ?_
  simp_rw [bTerm_tsum_phi]
  exact tsum_band_ind m

/-! ## The non-fresh part of `b` -/

/-- Indicator of the value `z`. -/
noncomputable def ind (z x : ℕ) : ℝ≥0∞ :=
  if x = z then 1 else 0

/-- The charge `(z/x)^sigma` of a completed exit `x -> z`, for `x >= 2 z`. -/
noncomputable def charge (z x : ℕ) : ℝ≥0∞ :=
  if 2 * z ≤ x then ENNReal.ofReal ((z : ℝ) ^ sigma * (x : ℝ) ^ (-sigma)) else 0

theorem lam_rpow_exit {m x t s z : ℕ} (hx : 1 ≤ x) (hv : collatzT^[t] m = x)
    (hs : collatzT^[s] x = z) :
    lam (t + s) m ^ sigma ≤ lam t m ^ sigma * ((z : ℝ) ^ sigma * (x : ℝ) ^ (-sigma)) := by
  have hs0 : 0 ≤ sigma := by unfold sigma; norm_num
  have h1 := Collatz.L10836.mul_lam_le hx s
  rw [hs] at h1
  have hx0 : (0 : ℝ) < x := by exact_mod_cast hx
  have h2 : lam s x ≤ (z : ℝ) / x := by
    rw [le_div_iff₀ hx0]; linarith
  rw [Collatz.L10836.lam_add, hv, Real.mul_rpow (Collatz.L10836.lam_pos _ _).le
    (Collatz.L10836.lam_pos _ _).le]
  refine mul_le_mul_of_nonneg_left ?_ (Real.rpow_nonneg (Collatz.L10836.lam_pos _ _).le _)
  calc lam s x ^ sigma ≤ ((z : ℝ) / x) ^ sigma :=
        Real.rpow_le_rpow (Collatz.L10836.lam_pos _ _).le h2 hs0
    _ = _ := by
        rw [Real.div_rpow (by positivity) hx0.le, Real.rpow_neg hx0.le, div_eq_mul_inv]

theorem cT_succ_le {m z : ℕ} (hm : 1 ≤ m) (i : ℕ) :
    cT m (i + 1) (ind z) ≤ cT m i (charge z) := by
  unfold cT
  rw [chain]
  cases hc : chain m i with
  | none => simp
  | some p =>
    obtain ⟨x, t⟩ := p
    simp only [Option.bind_some]
    cases hst : step (x, t) with
    | none => simp
    | some q =>
      obtain ⟨z', t'⟩ := q
      simp only
      obtain ⟨h2, s, rfl, hs⟩ := step_some hst
      by_cases hz : z' = z
      · subst hz
        have hx : 1 ≤ x := chain_pos hm hc
        have hv := chain_visit hc
        have hch : charge z' x = ENNReal.ofReal ((z' : ℝ) ^ sigma * (x : ℝ) ^ (-sigma)) := by
          unfold charge; simp [h2]
        rw [hch, ← ENNReal.ofReal_mul (mul_nonneg (ww_nonneg m) (Real.rpow_nonneg
          (Collatz.L10836.lam_pos _ _).le _))]
        simp only [ind, ↓reduceIte, mul_one]
        refine ENNReal.ofReal_le_ofReal ?_
        rw [mul_assoc]
        exact mul_le_mul_of_nonneg_left (lam_rpow_exit hx hv hs) (ww_nonneg m)
      · simp [ind, hz]

theorem cT_zero (m : ℕ) (phi : ℕ → ℝ≥0∞) :
    cT m 0 phi = ENNReal.ofReal (ww m) * phi m := by
  simp [cT, chain, Collatz.L10836.lam_zero]

theorem b_le_fresh_add {z : ℕ} (hz : 1 ≤ z) :
    b z ≤ ENNReal.ofReal (ww z) + ∑' x, b x * charge z x := by
  have h1 : b z = ∑' x, b x * ind z x := by
    rw [tsum_eq_single z]
    · simp [ind]
    · intro x hx
      simp [ind, hx]
  rw [h1, sum_b_mul, sum_b_mul]
  have h2 : ∀ m, ∑' i, (if 1 ≤ m then cT m i (ind z) else 0) =
      (if 1 ≤ m then cT m 0 (ind z) else 0) +
        ∑' i, (if 1 ≤ m then cT m (i + 1) (ind z) else 0) := fun m =>
    tsum_eq_zero_add' ENNReal.summable
  rw [tsum_congr h2, ENNReal.tsum_add]
  refine add_le_add ?_ (ENNReal.tsum_le_tsum fun m => ENNReal.tsum_le_tsum fun i => ?_)
  · rw [tsum_eq_single z]
    · simp [cT_zero, ind, hz]
    · intro m hm
      by_cases h1m : 1 ≤ m
      · simp [cT_zero, ind, hm]
      · simp [h1m]
  · by_cases h1m : 1 ≤ m
    · simp only [h1m, ↓reduceIte]
      exact cT_succ_le h1m i
    · simp [h1m]

theorem fresh_le_b {z : ℕ} (hz : 1 ≤ z) : ENNReal.ofReal (ww z) ≤ b z := by
  have h1 : b z = ∑' x, b x * ind z x := by
    rw [tsum_eq_single z]
    · simp [ind]
    · intro x hx
      simp [ind, hx]
  rw [h1, sum_b_mul]
  refine le_trans ?_ (ENNReal.le_tsum z)
  refine le_trans ?_ (ENNReal.le_tsum 0)
  simp [cT_zero, ind, hz]

theorem charge_le {z H K x : ℕ} (hz : z ∈ band H) (hx : x ∈ band K) :
    charge z x ≤ ENNReal.ofReal ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1)) * (2 : ℝ) ^ (-sigma * K)) := by
  unfold charge
  split_ifs with h
  · refine ENNReal.ofReal_le_ofReal ?_
    simp only [band, Finset.mem_Ico] at hz hx
    have hs0 : 0 ≤ sigma := by unfold sigma; norm_num
    have hzR : (z : ℝ) ≤ (2 : ℝ) ^ (H + 1) := by exact_mod_cast hz.2.le
    have hxR : (2 : ℝ) ^ K ≤ x := by exact_mod_cast hx.1
    have hK : (0 : ℝ) < (2 : ℝ) ^ K := by positivity
    have h1 : (z : ℝ) ^ sigma ≤ (2 : ℝ) ^ (sigma * ((H : ℝ) + 1)) := by
      calc (z : ℝ) ^ sigma ≤ ((2 : ℝ) ^ (H + 1)) ^ sigma :=
            Real.rpow_le_rpow (Nat.cast_nonneg z) hzR hs0
        _ = _ := by
            rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
            congr 1; push_cast; ring
    have h2 : (x : ℝ) ^ (-sigma) ≤ (2 : ℝ) ^ (-sigma * K) := by
      calc (x : ℝ) ^ (-sigma) ≤ ((2 : ℝ) ^ K) ^ (-sigma) :=
            Real.rpow_le_rpow_of_nonpos hK hxR (by linarith)
        _ = _ := by
            rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
            congr 1; ring
    exact mul_le_mul h1 h2 (by positivity) (by positivity)
  · exact zero_le

theorem charge_zero_of_lt {z H x : ℕ} (hz : z ∈ band H) (hx : x < 2 ^ (H + 1)) :
    charge z x = 0 := by
  simp only [band, Finset.mem_Ico] at hz
  unfold charge
  have h2 : 2 ^ (H + 1) = 2 * 2 ^ H := by ring
  have : ¬ 2 * z ≤ x := by omega
  simp [this]

/-- The constant of the bound on `I`. -/
noncomputable def CI : ℝ := CC * (1 - rho)⁻¹

theorem fresh_tail_le {z H : ℕ} (hz : z ∈ band H) :
    ∑' x, b x * charge z x ≤
      ENNReal.ofReal (CI * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) := by
  rw [tsum_band (by simp [b_zero]),
    ← Summable.sum_add_tsum_nat_add' (k := H + 1) ENNReal.summable]
  have hz0 : ∑ K ∈ Finset.range (H + 1), ∑ x ∈ band K, b x * charge z x = 0 := by
    refine Finset.sum_eq_zero fun K hK => Finset.sum_eq_zero fun x hx => ?_
    have hK' : K + 1 ≤ H + 1 := by have := Finset.mem_range.mp hK; omega
    have hx' : x < 2 ^ (H + 1) := by
      simp only [band, Finset.mem_Ico] at hx
      exact lt_of_lt_of_le hx.2 (Nat.pow_le_pow_right (by norm_num) hK')
    rw [charge_zero_of_lt hz hx', mul_zero]
  rw [hz0, zero_add]
  have hC0 := CC_nonneg
  have h1r := rho_lt_one
  have hterm : ∀ j : ℕ, ∑ x ∈ band (j + (H + 1)), b x * charge z x ≤
      ENNReal.ofReal (CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) * rho ^ j) := by
    intro j
    set K := j + (H + 1) with hK
    calc ∑ x ∈ band K, b x * charge z x
        ≤ ∑ x ∈ band K, b x * ENNReal.ofReal
            ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1)) * (2 : ℝ) ^ (-sigma * K)) :=
          Finset.sum_le_sum fun x hx => mul_le_mul_right (charge_le hz hx) _
      _ = bB K * ENNReal.ofReal
            ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1)) * (2 : ℝ) ^ (-sigma * K)) := by
          rw [bB, Finset.sum_mul]
      _ ≤ ENNReal.ofReal (CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * K)) * ENNReal.ofReal
            ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1)) * (2 : ℝ) ^ (-sigma * K)) :=
          mul_le_mul_left (bB_le K) _
      _ = ENNReal.ofReal (CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * (H + 1)) * rho ^ j) := by
          rw [← ENNReal.ofReal_mul (by positivity)]
          congr 1
          unfold rho
          rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
          have e : CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * (K : ℝ)) *
              ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1)) * (2 : ℝ) ^ (-sigma * (K : ℝ))) =
              CC * ((2 : ℝ) ^ (-((3 : ℝ) / 4) * (K : ℝ)) *
              ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1)) * (2 : ℝ) ^ (-sigma * (K : ℝ)))) := by ring
          rw [e]
          have e2 : CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * ((H : ℝ) + 1)) *
              (2 : ℝ) ^ (-(sigma + 3 / 4) * (j : ℝ)) =
              CC * ((2 : ℝ) ^ (-((3 : ℝ) / 4) * ((H : ℝ) + 1)) *
              (2 : ℝ) ^ (-(sigma + 3 / 4) * (j : ℝ))) := by ring
          rw [e2, ← Real.rpow_add (by norm_num), ← Real.rpow_add (by norm_num),
            ← Real.rpow_add (by norm_num)]
          congr 2
          rw [hK]; push_cast; ring
      _ ≤ _ := by
          refine ENNReal.ofReal_le_ofReal ?_
          have : (2 : ℝ) ^ (-((3 : ℝ) / 4) * ((H : ℝ) + 1)) ≤
              (2 : ℝ) ^ (-((3 : ℝ) / 4) * (H : ℝ)) :=
            Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
          have hr : 0 ≤ rho ^ j := by have := rho_pos; positivity
          have := mul_le_mul_of_nonneg_left this hC0
          exact mul_le_mul_of_nonneg_right this hr
  refine (ENNReal.tsum_le_tsum hterm).trans ?_
  rw [tsum_ofReal_geom (by positivity) rho_pos.le rho_lt_one]
  refine le_of_eq ?_
  unfold CI
  congr 1
  ring

theorem II_le {z H : ℕ} (hz : z ∈ band H) :
    II z ≤ ENNReal.ofReal (CI * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) := by
  have hz1 : 1 ≤ z := by
    simp only [band, Finset.mem_Ico] at hz
    exact le_trans Nat.one_le_two_pow hz.1
  unfold II
  rw [tsub_le_iff_left]
  exact (b_le_fresh_add hz1).trans (by gcongr; exact fresh_tail_le hz)

theorem CI_nonneg : 0 ≤ CI := by
  have := rho_lt_one
  have h : 0 < 1 - rho := by linarith
  unfold CI
  have := CC_nonneg
  positivity

theorem ww_pos (z : ℕ) : 0 < ww z := by
  unfold ww; positivity

theorem two_rpow_seven_four_le : (2 : ℝ) ^ ((7 : ℝ) / 4) ≤ 4 := by
  have h : (2 : ℝ) ^ ((7 : ℝ) / 4) ≤ (2 : ℝ) ^ (2 : ℝ) :=
    Real.rpow_le_rpow_of_exponent_le (by norm_num) (by norm_num)
  have : (2 : ℝ) ^ (2 : ℝ) = 4 := by norm_num
  linarith

theorem II_div_le {z H : ℕ} (hz : z ∈ band H) :
    II z / ENNReal.ofReal (ww z) ≤ ENNReal.ofReal (4 * CI * (2 : ℝ) ^ H *
      (2 : ℝ) ^ (-((7 : ℝ) / 5) * padicValNat 3 (z + 1))) := by
  apply ENNReal.div_le_of_le_mul
  refine (II_le hz).trans ?_
  rw [← ENNReal.ofReal_mul (by have := CI_nonneg; positivity)]
  refine ENNReal.ofReal_le_ofReal ?_
  have hz' := hz
  simp only [band, Finset.mem_Ico] at hz'
  have hzR : (z : ℝ) + 1 ≤ (2 : ℝ) ^ (H + 1) := by exact_mod_cast hz'.2
  have hz0 : (0 : ℝ) < (z : ℝ) + 1 := by positivity
  have h1 : ((z : ℝ) + 1) ^ ((7 : ℝ) / 4) ≤ (2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) := by
    calc ((z : ℝ) + 1) ^ ((7 : ℝ) / 4) ≤ ((2 : ℝ) ^ (H + 1)) ^ ((7 : ℝ) / 4) :=
          Real.rpow_le_rpow hz0.le hzR (by norm_num)
      _ = _ := by
          rw [pow_succ, Real.mul_rpow (by positivity) (by norm_num), mul_comm]
  have hpos : 0 < ((z : ℝ) + 1) ^ ((7 : ℝ) / 4) := by positivity
  have e1 : (4 * CI * (2 : ℝ) ^ H * (2 : ℝ) ^ (-((7 : ℝ) / 5) * padicValNat 3 (z + 1))) * ww z =
      4 * CI * (2 : ℝ) ^ H / ((z : ℝ) + 1) ^ ((7 : ℝ) / 4) := by
    unfold ww
    have h0 : (2 : ℝ) ^ (-((7 : ℝ) / 5) * padicValNat 3 (z + 1)) *
        (2 : ℝ) ^ ((7 / 5 : ℝ) * padicValNat 3 (z + 1)) = 1 := by
      rw [← Real.rpow_add (by norm_num)]
      have : -((7 : ℝ) / 5) * (padicValNat 3 (z + 1) : ℝ) +
          (7 / 5 : ℝ) * padicValNat 3 (z + 1) = 0 := by ring
      rw [this, Real.rpow_zero]
    calc _ = 4 * CI * (2 : ℝ) ^ H * ((2 : ℝ) ^ (-((7 : ℝ) / 5) * padicValNat 3 (z + 1)) *
          (2 : ℝ) ^ ((7 / 5 : ℝ) * padicValNat 3 (z + 1))) / ((z : ℝ) + 1) ^ ((7 : ℝ) / 4) := by
          ring
      _ = _ := by rw [h0]; ring
  rw [e1, le_div_iff₀ hpos]
  have h3 : (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) = (2 : ℝ) ^ H := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← Real.rpow_add (by norm_num)]
    congr 1; ring
  have h2H : (0 : ℝ) < (2 : ℝ) ^ H := by positivity
  calc CI * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) * ((z : ℝ) + 1) ^ ((7 : ℝ) / 4)
      ≤ CI * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) *
        ((2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4)) :=
        mul_le_mul_of_nonneg_left h1 (by have := CI_nonneg; positivity)
    _ = CI * (2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ (-((3 : ℝ) / 4) * H) *
        ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4)) := by ring
    _ = CI * (2 : ℝ) ^ ((7 : ℝ) / 4) * (2 : ℝ) ^ H := by rw [h3]
    _ ≤ 4 * CI * (2 : ℝ) ^ H := by
        have h4 : 0 ≤ 4 - (2 : ℝ) ^ ((7 : ℝ) / 4) := by linarith [two_rpow_seven_four_le]
        have := mul_nonneg (mul_nonneg h4 CI_nonneg) h2H.le
        nlinarith

/-! ## The weighted Holder inequality -/

theorem holder_weighted (s : Finset ℕ) (u a W : ℕ → ℝ≥0∞) (hW0 : ∀ z ∈ s, W z ≠ 0)
    (hWt : ∀ z ∈ s, W z ≠ ⊤) {p q : ℝ} (hpq : p.HolderConjugate q) :
    ∑ z ∈ s, u z * a z ≤
      (∑ z ∈ s, u z ^ p * W z ^ (-(p / q))) ^ (1 / p) * (∑ z ∈ s, W z * a z ^ q) ^ (1 / q) := by
  have hq0 : 0 < q := hpq.symm.pos
  have hp0 : 0 < p := hpq.pos
  have h := ENNReal.inner_le_Lp_mul_Lq s (fun z => u z * W z ^ (-(1 / q)))
    (fun z => W z ^ (1 / q) * a z) hpq
  have e1 : ∀ z ∈ s, (u z * W z ^ (-(1 / q))) * (W z ^ (1 / q) * a z) = u z * a z := by
    intro z hz
    have hne : W z ^ (1 / q) ≠ 0 := by
      have := ENNReal.rpow_pos (pos_iff_ne_zero.mpr (hW0 z hz)) (hWt z hz) (p := 1 / q)
      exact this.ne'
    have hnt : W z ^ (1 / q) ≠ ⊤ := ENNReal.rpow_ne_top_of_nonneg (by positivity) (hWt z hz)
    calc (u z * W z ^ (-(1 / q))) * (W z ^ (1 / q) * a z)
        = u z * (W z ^ (-(1 / q)) * W z ^ (1 / q)) * a z := by ring
      _ = u z * a z := by
          rw [ENNReal.rpow_neg, ENNReal.inv_mul_cancel hne hnt, mul_one]
  have e2 : ∀ z ∈ s, (u z * W z ^ (-(1 / q))) ^ p = u z ^ p * W z ^ (-(p / q)) := by
    intro z hz
    rw [ENNReal.mul_rpow_of_nonneg _ _ hp0.le, ← ENNReal.rpow_mul]
    congr 2; ring
  have e3 : ∀ z ∈ s, (W z ^ (1 / q) * a z) ^ q = W z * a z ^ q := by
    intro z hz
    rw [ENNReal.mul_rpow_of_nonneg _ _ hq0.le, ← ENNReal.rpow_mul]
    have : 1 / q * q = 1 := by field_simp
    rw [this, ENNReal.rpow_one]
  rw [Finset.sum_congr rfl e1, Finset.sum_congr rfl e2, Finset.sum_congr rfl e3] at h
  exact h

theorem band_nonempty (H : ℕ) : (band H).Nonempty := by
  refine ⟨2 ^ H, ?_⟩
  simp only [band, Finset.mem_Ico]
  have : 2 ^ (H + 1) = 2 * 2 ^ H := by ring
  have := Nat.one_le_two_pow (n := H)
  omega

theorem VV_pos (H : ℕ) : 0 < VV H :=
  Finset.sum_pos (fun z _ => ww_pos z) (band_nonempty H)

theorem ofReal_ww_ne_zero (z : ℕ) : ENNReal.ofReal (ww z) ≠ 0 :=
  (ENNReal.ofReal_pos.mpr (ww_pos z)).ne'

theorem ofReal_VV_ne_zero (H : ℕ) : ENNReal.ofReal (VV H) ≠ 0 :=
  (ENNReal.ofReal_pos.mpr (VV_pos H)).ne'

theorem sum_w_a_pow (H : ℕ) {q : ℝ} (hq : 0 < q) :
    ∑ z ∈ band H, ENNReal.ofReal (ww z) * aa z ^ q = ENNReal.ofReal (VV H) * MM H q ^ q := by
  unfold MM
  rw [← ENNReal.rpow_mul, one_div, inv_mul_cancel₀ hq.ne', ENNReal.rpow_one,
    ENNReal.mul_div_cancel (ofReal_VV_ne_zero H) ENNReal.ofReal_ne_top]

theorem sum_ofReal_ww (H : ℕ) : ∑ z ∈ band H, ENNReal.ofReal (ww z) = ENNReal.ofReal (VV H) := by
  unfold VV
  rw [ENNReal.ofReal_sum_of_nonneg (fun z _ => ww_nonneg z)]

/-- The exponent bookkeeping of a Holder pair. -/
theorem holder_exps {p q : ℝ} (hpq : p.HolderConjugate q) :
    1 / p + 1 / q = 1 ∧ p + -(p / q) = 1 := by
  have h := hpq.inv_add_inv_eq_one
  have hp := hpq.pos
  have hq := hpq.symm.pos
  refine ⟨by simpa [one_div] using h, ?_⟩
  have : p / q = p - 1 := by
    have h2 : q⁻¹ = 1 - p⁻¹ := by linarith
    rw [div_eq_mul_inv, h2, mul_sub, mul_inv_cancel₀ hp.ne']
    ring
  rw [this]; ring

theorem sum_w_a_le (H : ℕ) {p q : ℝ} (hpq : p.HolderConjugate q) :
    ∑ z ∈ band H, ENNReal.ofReal (ww z) * aa z ≤ ENNReal.ofReal (VV H) * MM H q := by
  have hq := hpq.symm.pos
  have hp := hpq.pos
  obtain ⟨he1, he2⟩ := holder_exps hpq
  have h := holder_weighted (band H) (fun z => ENNReal.ofReal (ww z)) aa
    (fun z => ENNReal.ofReal (ww z)) (fun z _ => ofReal_ww_ne_zero z)
    (fun z _ => ENNReal.ofReal_ne_top) hpq
  have e1 : ∀ z ∈ band H, ENNReal.ofReal (ww z) ^ p * ENNReal.ofReal (ww z) ^ (-(p / q)) =
      ENNReal.ofReal (ww z) := by
    intro z _
    rw [← ENNReal.rpow_add _ _ (ofReal_ww_ne_zero z) ENNReal.ofReal_ne_top, he2,
      ENNReal.rpow_one]
  rw [Finset.sum_congr rfl e1, sum_ofReal_ww, sum_w_a_pow H hq] at h
  refine h.trans (le_of_eq ?_)
  rw [ENNReal.mul_rpow_of_nonneg _ _ (by positivity), ← ENNReal.rpow_mul,
    show q * (1 / q) = 1 by field_simp, ENNReal.rpow_one]
  have hW0 := ofReal_VV_ne_zero H
  have hWt : ENNReal.ofReal (VV H) ≠ ⊤ := ENNReal.ofReal_ne_top
  calc ENNReal.ofReal (VV H) ^ (1 / p) * (ENNReal.ofReal (VV H) ^ (1 / q) * MM H q)
      = (ENNReal.ofReal (VV H) ^ (1 / p) * ENNReal.ofReal (VV H) ^ (1 / q)) * MM H q := by ring
    _ = _ := by
        rw [← ENNReal.rpow_add _ _ hW0 hWt, he1, ENNReal.rpow_one]

theorem sum_II_a_le (H : ℕ) {p q : ℝ} (hpq : p.HolderConjugate q) (R : ℝ≥0∞)
    (hR : ∀ z ∈ band H, II z ≤ R * ENNReal.ofReal (ww z)) :
    ∑ z ∈ band H, II z * aa z ≤
      (R ^ (p - 1) * ∑ z ∈ band H, II z) ^ (1 / p) *
        (ENNReal.ofReal (VV H) * MM H q ^ q) ^ (1 / q) := by
  have hq := hpq.symm.pos
  have hp := hpq.pos
  obtain ⟨he1, he2⟩ := holder_exps hpq
  have hpq1 : p / q = p - 1 := by linarith
  have hp1 : 0 ≤ p - 1 := by
    have h := hpq.inv_add_inv_eq_one
    have : 0 < q⁻¹ := inv_pos.mpr hq
    have h2 : p⁻¹ < 1 := by linarith
    have : 1 < p := by
      by_contra hc
      push Not at hc
      have : 1 ≤ p⁻¹ := (one_le_inv₀ hp).mpr hc
      linarith
    linarith
  have h := holder_weighted (band H) II aa (fun z => ENNReal.ofReal (ww z))
    (fun z _ => ofReal_ww_ne_zero z) (fun z _ => ENNReal.ofReal_ne_top) hpq
  rw [sum_w_a_pow H hq] at h
  refine h.trans ?_
  refine mul_le_mul_left ?_ _
  refine ENNReal.rpow_le_rpow ?_ (by positivity)
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun z hz => ?_
  have hw0 := ofReal_ww_ne_zero z
  have hwt : ENNReal.ofReal (ww z) ≠ ⊤ := ENNReal.ofReal_ne_top
  have e1 : II z ^ p * ENNReal.ofReal (ww z) ^ (-(p / q)) =
      II z * (II z * (ENNReal.ofReal (ww z))⁻¹) ^ (p - 1) := by
    rw [ENNReal.mul_rpow_of_nonneg _ _ hp1, ENNReal.inv_rpow, hpq1, ENNReal.rpow_neg]
    have : II z ^ p = II z * II z ^ (p - 1) := by
      conv_lhs => rw [show p = 1 + (p - 1) by ring]
      rw [ENNReal.rpow_add_of_nonneg _ _ zero_le_one hp1, ENNReal.rpow_one]
    rw [this]; ring
  rw [e1, mul_comm (R ^ (p - 1))]
  refine mul_le_mul_right ?_ _
  refine ENNReal.rpow_le_rpow ?_ hp1
  calc II z * (ENNReal.ofReal (ww z))⁻¹
      ≤ (R * ENNReal.ofReal (ww z)) * (ENNReal.ofReal (ww z))⁻¹ :=
        mul_le_mul_left (hR z hz) _
    _ = R := by
        rw [mul_assoc, ENNReal.mul_inv_cancel hw0 hwt, mul_one]

theorem real_combo {C1 C2 C3 : ℝ} (h1 : 0 ≤ C1) (h2 : 0 ≤ C2) (h3 : 0 ≤ C3) (H : ℕ) {p q : ℝ}
    (hpq : p.HolderConjugate q) :
    (C1 * (2 : ℝ) ^ H) ^ (1 / q) * (C2 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) ^ (1 / p) *
        (C3 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) ^ (1 / q) =
      C1 ^ (1 / q) * C2 ^ (1 / p) * C3 ^ (1 / q) * (2 : ℝ) ^ ((1 / q - 3 / 4) * H) := by
  obtain ⟨he1, -⟩ := holder_exps hpq
  rw [Real.mul_rpow h1 (by positivity), Real.mul_rpow h2 (by positivity),
    Real.mul_rpow h3 (by positivity), ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
    ← Real.rpow_mul (by norm_num), ← Real.rpow_mul (by norm_num)]
  have e : (2 : ℝ) ^ ((H : ℝ) * (1 / q)) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H * (1 / p)) *
      (2 : ℝ) ^ (-((3 : ℝ) / 4) * H * (1 / q)) = (2 : ℝ) ^ ((1 / q - 3 / 4) * H) := by
    rw [← Real.rpow_add (by norm_num), ← Real.rpow_add (by norm_num)]
    congr 1
    have : 1 / p = 1 - 1 / q := by linarith
    rw [this]; ring
  calc C1 ^ (1 / q) * (2 : ℝ) ^ ((H : ℝ) * (1 / q)) *
        (C2 ^ (1 / p) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H * (1 / p))) *
        (C3 ^ (1 / q) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H * (1 / q)))
      = C1 ^ (1 / q) * C2 ^ (1 / p) * C3 ^ (1 / q) *
        ((2 : ℝ) ^ ((H : ℝ) * (1 / q)) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H * (1 / p)) *
        (2 : ℝ) ^ (-((3 : ℝ) / 4) * H * (1 / q))) := by ring
    _ = _ := by rw [e]

theorem II_le_mul {z H : ℕ} (hz : z ∈ band H) :
    II z ≤ ENNReal.ofReal (4 * CI * (2 : ℝ) ^ H) * ENNReal.ofReal (ww z) := by
  have h1 := II_div_le hz
  have h2 : ENNReal.ofReal (4 * CI * (2 : ℝ) ^ H * (2 : ℝ) ^ (-((7 : ℝ) / 5) * padicValNat 3 (z + 1))) ≤
      ENNReal.ofReal (4 * CI * (2 : ℝ) ^ H) := by
    refine ENNReal.ofReal_le_ofReal ?_
    have : (2 : ℝ) ^ (-((7 : ℝ) / 5) * padicValNat 3 (z + 1)) ≤ 1 :=
      Real.rpow_le_one_of_one_le_of_nonpos (by norm_num)
        (by have := Nat.cast_nonneg (α := ℝ) (padicValNat 3 (z + 1)); nlinarith)
    have h0 : 0 ≤ 4 * CI * (2 : ℝ) ^ H := by have := CI_nonneg; positivity
    nlinarith
  calc II z = II z / ENNReal.ofReal (ww z) * ENNReal.ofReal (ww z) :=
        (ENNReal.div_mul_cancel (ofReal_ww_ne_zero z) ENNReal.ofReal_ne_top).symm
    _ ≤ _ := mul_le_mul_left (h1.trans h2) _

theorem holder_main {q : ℝ} (hq : 1 < q) :
    ∃ Cq : ℝ, ∀ H : ℕ, ∑ z ∈ band H, b z * aa z ≤
      ENNReal.ofReal (Cq * (2 : ℝ) ^ ((1 / q - 3 / 4) * H)) * MM H q := by
  have hpq : q.conjExponent.HolderConjugate q := (Real.HolderConjugate.conjExponent hq).symm
  generalize q.conjExponent = p at hpq
  obtain ⟨he1, he2⟩ := holder_exps hpq
  have hq0 : 0 < q := by linarith
  have hp0 := hpq.pos
  have hp1 : 0 ≤ p - 1 := by
    have h := hpq.inv_add_inv_eq_one
    have : 0 < q⁻¹ := inv_pos.mpr hq0
    have h2 : p⁻¹ < 1 := by linarith
    have : 1 < p := by
      by_contra hc
      push Not at hc
      have : 1 ≤ p⁻¹ := (one_le_inv₀ hp0).mpr hc
      linarith
    linarith
  have hCI := CI_nonneg
  have hCC := CC_nonneg
  refine ⟨8 + (4 * CI) ^ (1 / q) * CC ^ (1 / p) * 8 ^ (1 / q), fun H => ?_⟩
  set M := MM H q with hM
  have hsplit : ∑ z ∈ band H, b z * aa z =
      ∑ z ∈ band H, ENNReal.ofReal (ww z) * aa z + ∑ z ∈ band H, II z * aa z := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun z hz => ?_
    have hz1 : 1 ≤ z := by
      have := Finset.mem_Ico.mp hz
      exact le_trans Nat.one_le_two_pow this.1
    rw [← add_mul]
    congr 1
    unfold II
    rw [add_tsub_cancel_of_le (fresh_le_b hz1)]
  have hW : ENNReal.ofReal (VV H) ≤ ENNReal.ofReal (8 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) :=
    ENNReal.ofReal_le_ofReal (VV_le_eight H)
  have hIB : ∑ z ∈ band H, II z ≤ ENNReal.ofReal (CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) :=
    (Finset.sum_le_sum fun z _ => tsub_le_self (a := b z) (b := ENNReal.ofReal (ww z))).trans
      (bB_le H)
  have hI := sum_II_a_le H hpq (ENNReal.ofReal (4 * CI * (2 : ℝ) ^ H)) fun z hz => II_le_mul hz
  have hI2 : ∑ z ∈ band H, II z * aa z ≤
      ENNReal.ofReal ((4 * CI * (2 : ℝ) ^ H) ^ (1 / q) *
        (CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) ^ (1 / p) *
        (8 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) ^ (1 / q)) * M := by
    refine hI.trans ?_
    have e1 : (p - 1) * (1 / p) = 1 / q := by
      have h1 : 1 / p = 1 - 1 / q := by linarith
      have h2 : (p - 1) * (1 / p) = 1 - 1 / p := by field_simp
      linarith
    have e2 : (MM H q ^ q) ^ (1 / q) = M := by
      rw [← ENNReal.rpow_mul, mul_one_div_cancel hq0.ne', ENNReal.rpow_one]
    rw [ENNReal.mul_rpow_of_nonneg _ _ (by positivity), ← ENNReal.rpow_mul,
      ENNReal.mul_rpow_of_nonneg _ _ (by positivity), e1, e2]
    have h4 : 0 ≤ 4 * CI * (2 : ℝ) ^ H := by positivity
    have hq1 : 0 ≤ 1 / q := by positivity
    have hp2 : 0 ≤ 1 / p := by positivity
    calc ENNReal.ofReal (4 * CI * (2 : ℝ) ^ H) ^ (1 / q) *
          (∑ z ∈ band H, II z) ^ (1 / p) * (ENNReal.ofReal (VV H) ^ (1 / q) * M)
        ≤ ENNReal.ofReal (4 * CI * (2 : ℝ) ^ H) ^ (1 / q) *
          ENNReal.ofReal (CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) ^ (1 / p) *
          (ENNReal.ofReal (8 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) ^ (1 / q) * M) := by
          gcongr
      _ = _ := by
          rw [ENNReal.ofReal_rpow_of_nonneg h4 hq1, ENNReal.ofReal_rpow_of_nonneg
            (by positivity) hp2, ENNReal.ofReal_rpow_of_nonneg (by positivity) hq1,
            ← ENNReal.ofReal_mul (by positivity), ← mul_assoc,
            ← ENNReal.ofReal_mul (by positivity)]
  rw [hsplit, add_mul]
  have hWM : ∑ z ∈ band H, ENNReal.ofReal (ww z) * aa z ≤
      ENNReal.ofReal (8 * (2 : ℝ) ^ ((1 / q - 3 / 4) * H)) * M := by
    refine (sum_w_a_le H hpq).trans ?_
    refine mul_le_mul_left (hW.trans (ENNReal.ofReal_le_ofReal ?_)) _
    refine mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le (by norm_num) ?_) (by norm_num)
    have : (0 : ℝ) ≤ H := Nat.cast_nonneg H
    have : 0 ≤ 1 / q := by positivity
    nlinarith
  rw [real_combo (by positivity) hCC (by norm_num) H hpq] at hI2
  refine (add_le_add hWM hI2).trans ?_
  rw [← add_mul, ← ENNReal.ofReal_add (by positivity) (by positivity)]

/-! ## The moment condition and the polynomial head bound -/

theorem two_pow_mul_rpow (H : ℕ) :
    (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) = (2 : ℝ) ^ H := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← Real.rpow_add (by norm_num)]
  congr 1; ring

/-- `W_H <= 8 * 2^(7/4) * 2^H * w(z)` on `B_H`. -/
theorem VV_le_mul_ww {z H : ℕ} (hz : z ∈ band H) :
    VV H ≤ 8 * (2 : ℝ) ^ ((7 : ℝ) / 4) * (2 : ℝ) ^ H * ww z := by
  have hz' := hz
  simp only [band, Finset.mem_Ico] at hz'
  have hzR : (z : ℝ) + 1 ≤ (2 : ℝ) ^ (H + 1) := by exact_mod_cast hz'.2
  have hz0 : (0 : ℝ) < (z : ℝ) + 1 := by positivity
  have h1 : ((z : ℝ) + 1) ^ ((7 : ℝ) / 4) ≤ (2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) := by
    calc ((z : ℝ) + 1) ^ ((7 : ℝ) / 4) ≤ ((2 : ℝ) ^ (H + 1)) ^ ((7 : ℝ) / 4) :=
          Real.rpow_le_rpow hz0.le hzR (by norm_num)
      _ = _ := by
          rw [pow_succ, Real.mul_rpow (by positivity) (by norm_num), mul_comm]
  have hpos : 0 < ((z : ℝ) + 1) ^ ((7 : ℝ) / 4) := by positivity
  have hnum : 1 ≤ (2 : ℝ) ^ ((7 / 5 : ℝ) * padicValNat 3 (z + 1)) :=
    Real.one_le_rpow (by norm_num) (by positivity)
  have hww : 1 / ((2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4)) ≤ ww z := by
    unfold ww
    calc 1 / ((2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4))
        ≤ 1 / ((z : ℝ) + 1) ^ ((7 : ℝ) / 4) := one_div_le_one_div_of_le hpos h1
      _ ≤ _ := by
          rw [one_div]
          exact div_le_div_of_nonneg_right hnum hpos.le |>.trans_eq' (by simp)
  have hden : 0 < (2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4) := by positivity
  have h3 := two_pow_mul_rpow H
  calc VV H ≤ 8 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) := VV_le_eight H
    _ = 8 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) *
        (((2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4)) *
          (1 / ((2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4)))) := by
        rw [mul_one_div_cancel hden.ne', mul_one]
    _ = 8 * (2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ (-((3 : ℝ) / 4) * H) *
          ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4)) *
        (1 / ((2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4))) := by ring
    _ = 8 * (2 : ℝ) ^ ((7 : ℝ) / 4) * (2 : ℝ) ^ H *
        (1 / ((2 : ℝ) ^ ((7 : ℝ) / 4) * ((2 : ℝ) ^ H) ^ ((7 : ℝ) / 4))) := by rw [h3]
    _ ≤ _ := mul_le_mul_of_nonneg_left hww (by positivity)

theorem aa_le_MM {z H : ℕ} (hz : z ∈ band H) {q : ℝ} (hq : 0 < q) :
    aa z ≤ ENNReal.ofReal ((8 * (2 : ℝ) ^ ((7 : ℝ) / 4) * (2 : ℝ) ^ H) ^ (1 / q)) * MM H q := by
  set K := 8 * (2 : ℝ) ^ ((7 : ℝ) / 4) * (2 : ℝ) ^ H with hK
  have hK0 : 0 ≤ K := by positivity
  have h1 : ENNReal.ofReal (ww z) * aa z ^ q ≤ ENNReal.ofReal (VV H) * MM H q ^ q := by
    rw [← sum_w_a_pow H hq]
    exact Finset.single_le_sum (f := fun z => ENNReal.ofReal (ww z) * aa z ^ q)
      (fun _ _ => zero_le) hz
  have h2 : ENNReal.ofReal (ww z) * aa z ^ q ≤
      ENNReal.ofReal (ww z) * (ENNReal.ofReal K * MM H q ^ q) := by
    refine h1.trans ?_
    rw [← mul_assoc, ← ENNReal.ofReal_mul (ww_pos z).le]
    refine mul_le_mul_left ?_ _
    exact ENNReal.ofReal_le_ofReal (by rw [mul_comm]; exact VV_le_mul_ww hz)
  replace h2 : aa z ^ q ≤ ENNReal.ofReal K * MM H q ^ q := by
    have h0 := ofReal_ww_ne_zero z
    have hI : ENNReal.ofReal (ww z) ≠ ⊤ := ENNReal.ofReal_ne_top
    calc aa z ^ q = (ENNReal.ofReal (ww z))⁻¹ * (ENNReal.ofReal (ww z) * aa z ^ q) := by
          rw [← mul_assoc, ENNReal.inv_mul_cancel h0 hI, one_mul]
      _ ≤ (ENNReal.ofReal (ww z))⁻¹ * (ENNReal.ofReal (ww z) *
          (ENNReal.ofReal K * MM H q ^ q)) := mul_le_mul_right h2 _
      _ = _ := by rw [← mul_assoc, ENNReal.inv_mul_cancel h0 hI, one_mul]
  have h3 := ENNReal.rpow_le_rpow h2 (z := 1 / q) (by positivity)
  rw [← ENNReal.rpow_mul, mul_one_div_cancel hq.ne', ENNReal.rpow_one,
    ENNReal.mul_rpow_of_nonneg _ _ (by positivity), ← ENNReal.rpow_mul,
    mul_one_div_cancel hq.ne', ENNReal.rpow_one,
    ENNReal.ofReal_rpow_of_nonneg hK0 (by positivity)] at h3
  exact h3

theorem moment_poly (h : Moment) : Poly := by
  obtain ⟨q, hq, δ, hδ, C, hC⟩ := h
  have hq0 : 0 < q := by linarith
  set K0 : ℝ := 8 * (2 : ℝ) ^ ((7 : ℝ) / 4) with hK0
  have hK0pos : 0 < K0 := by positivity
  set κ := max (3 / 4 - δ) 0 with hκ
  have hκ0 : 0 ≤ κ := le_max_right _ _
  refine ⟨K0 ^ (1 / q) * max C 0, κ, max_lt (by linarith) (by norm_num), fun z hz1 => ?_⟩
  obtain ⟨H, hzH⟩ : ∃ H, z ∈ band H := by
    refine ⟨Nat.log 2 z, ?_⟩
    simp only [band, Finset.mem_Ico]
    exact (Nat.log_eq_iff (Or.inr ⟨by norm_num, by omega⟩)).mp rfl
  have hMH : MM H q ≤ ENNReal.ofReal (max C 0 * (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * H)) :=
    (hC H).trans (ENNReal.ofReal_le_ofReal
      (mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)))
  refine (aa_le_MM hzH hq0).trans ?_
  refine (mul_le_mul_right hMH _).trans ?_
  rw [← ENNReal.ofReal_mul (by positivity)]
  refine ENNReal.ofReal_le_ofReal ?_
  have hz' := hzH
  simp only [band, Finset.mem_Ico] at hz'
  have hzR : (2 : ℝ) ^ H ≤ z := by exact_mod_cast hz'.1
  have e : (K0 * (2 : ℝ) ^ H) ^ (1 / q) * (max C 0 * (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * H)) =
      K0 ^ (1 / q) * max C 0 * (2 : ℝ) ^ ((3 / 4 - δ) * H) := by
    rw [Real.mul_rpow hK0pos.le (by positivity), ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    have : (2 : ℝ) ^ ((H : ℝ) * (1 / q)) * (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * (H : ℝ)) =
        (2 : ℝ) ^ ((3 / 4 - δ) * (H : ℝ)) := by
      rw [← Real.rpow_add (by norm_num)]; congr 1; ring
    calc K0 ^ (1 / q) * (2 : ℝ) ^ ((H : ℝ) * (1 / q)) *
          (max C 0 * (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * (H : ℝ)))
        = K0 ^ (1 / q) * max C 0 * ((2 : ℝ) ^ ((H : ℝ) * (1 / q)) *
          (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * (H : ℝ))) := by ring
      _ = _ := by rw [this]
  have e' : 8 * (2 : ℝ) ^ ((7 : ℝ) / 4) = K0 := hK0.symm
  rw [e', e]
  have hmain : (2 : ℝ) ^ ((3 / 4 - δ) * (H : ℝ)) ≤ ((z : ℝ) + 1) ^ κ := by
    calc (2 : ℝ) ^ ((3 / 4 - δ) * (H : ℝ)) ≤ (2 : ℝ) ^ (κ * (H : ℝ)) :=
          Real.rpow_le_rpow_of_exponent_le (by norm_num)
            (mul_le_mul_of_nonneg_right (le_max_left _ _) (Nat.cast_nonneg H))
      _ = ((2 : ℝ) ^ (H : ℝ)) ^ κ := by
          rw [← Real.rpow_mul (by norm_num), mul_comm]
      _ ≤ ((z : ℝ) + 1) ^ κ := by
          rw [Real.rpow_natCast]
          exact Real.rpow_le_rpow (by positivity) (by linarith) hκ0
  exact mul_le_mul_of_nonneg_left hmain (by positivity)

theorem MM_le_of_aa_le {H : ℕ} {c : ℝ} (h : ∀ z ∈ band H, aa z ≤ ENNReal.ofReal c)
    {q : ℝ} (hq : 0 < q) : MM H q ≤ ENNReal.ofReal c := by
  unfold MM
  have h1 : ∑ z ∈ band H, ENNReal.ofReal (ww z) * aa z ^ q ≤
      ENNReal.ofReal c ^ q * ENNReal.ofReal (VV H) := by
    calc ∑ z ∈ band H, ENNReal.ofReal (ww z) * aa z ^ q
        ≤ ∑ z ∈ band H, ENNReal.ofReal (ww z) * ENNReal.ofReal c ^ q :=
          Finset.sum_le_sum fun z hz => mul_le_mul_right
            (ENNReal.rpow_le_rpow (h z hz) hq.le) _
      _ = _ := by rw [← Finset.sum_mul, sum_ofReal_ww, mul_comm]
  have h2 := ENNReal.div_le_of_le_mul h1
  have h3 := ENNReal.rpow_le_rpow h2 (z := 1 / q) (by positivity)
  rwa [← ENNReal.rpow_mul, mul_one_div_cancel hq.ne', ENNReal.rpow_one] at h3

theorem poly_moment (h : Poly) : Moment := by
  obtain ⟨C, κ, hκ, hC⟩ := h
  set κ' := max κ 0 with hκ'
  have hκ0 : 0 ≤ κ' := le_max_right _ _
  have hκlt : κ' < 3 / 4 := max_lt hκ (by norm_num)
  set ε : ℝ := 3 / 4 - κ' with hε
  have hε0 : 0 < ε := by linarith
  have hε1 : ε ≤ 3 / 4 := by linarith
  refine ⟨2 / ε, ?_, ε / 2, by positivity, max C 0 * (2 : ℝ) ^ κ', fun H => ?_⟩
  · rw [lt_div_iff₀ hε0]; linarith
  have hq0 : 0 < 2 / ε := by positivity
  have hpt : ∀ z ∈ band H, aa z ≤ ENNReal.ofReal (max C 0 * (((2 : ℝ) ^ κ') ^ H * (2 : ℝ) ^ κ')) := by
    intro z hz
    have hz1 : 1 ≤ z := by
      have := Finset.mem_Ico.mp hz
      exact le_trans Nat.one_le_two_pow this.1
    refine (hC z hz1).trans (ENNReal.ofReal_le_ofReal ?_)
    have h1 : C * ((z : ℝ) + 1) ^ κ ≤ max C 0 * ((z : ℝ) + 1) ^ κ' := by
      have h2 : ((z : ℝ) + 1) ^ κ ≤ ((z : ℝ) + 1) ^ κ' :=
        Real.rpow_le_rpow_of_exponent_le (by have : (0 : ℝ) ≤ z := Nat.cast_nonneg z; linarith)
          (le_max_left _ _)
      have h3 : 0 ≤ ((z : ℝ) + 1) ^ κ := by positivity
      calc C * ((z : ℝ) + 1) ^ κ ≤ max C 0 * ((z : ℝ) + 1) ^ κ :=
            mul_le_mul_of_nonneg_right (le_max_left _ _) h3
        _ ≤ _ := mul_le_mul_of_nonneg_left h2 (le_max_right _ _)
    exact h1.trans (mul_le_mul_of_nonneg_left (band_rpow_le hz hκ0) (le_max_right _ _))
  refine (MM_le_of_aa_le hpt hq0).trans (ENNReal.ofReal_le_ofReal (le_of_eq ?_))
  have e : (3 / 4 - 1 / (2 / ε) - ε / 2) = κ' := by
    rw [one_div_div]; linarith
  rw [e, two_rpow_pow]
  ring

theorem sum_ba_ne_top (h : Moment) : ∑' z : ℕ, b z * aa z ≠ ⊤ := by
  obtain ⟨q, hq, δ, hδ, C, hC⟩ := h
  have hq1 : 1 < q := by linarith
  obtain ⟨Cq, hCq⟩ := holder_main hq1
  rw [tsum_band (by simp [b_zero])]
  set r : ℝ := (2 : ℝ) ^ (-δ) with hr
  have hr0 : 0 < r := by positivity
  have hr1 : r < 1 := Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (by linarith)
  have hH : ∀ H : ℕ, ∑ z ∈ band H, b z * aa z ≤
      ENNReal.ofReal (Cq * max C 0 * r ^ H) := by
    intro H
    have hMH : MM H q ≤ ENNReal.ofReal (max C 0 * (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * H)) :=
      (hC H).trans (ENNReal.ofReal_le_ofReal
        (mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)))
    refine (hCq H).trans ((mul_le_mul_right hMH _).trans (le_of_eq ?_))
    rw [← ENNReal.ofReal_mul' (by positivity)]
    congr 1
    rw [hr, two_rpow_pow]
    have : (2 : ℝ) ^ ((1 / q - 3 / 4) * (H : ℝ)) * (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * (H : ℝ)) =
        (2 : ℝ) ^ (-δ * (H : ℝ)) := by
      rw [← Real.rpow_add (by norm_num)]; congr 1; ring
    calc Cq * (2 : ℝ) ^ ((1 / q - 3 / 4) * (H : ℝ)) *
          (max C 0 * (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * (H : ℝ)))
        = Cq * max C 0 * ((2 : ℝ) ^ ((1 / q - 3 / 4) * (H : ℝ)) *
          (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * (H : ℝ))) := by ring
      _ = _ := by rw [this]
  refine ne_top_of_le_ne_top ?_ (ENNReal.tsum_le_tsum hH)
  by_cases hc : 0 ≤ Cq * max C 0
  · rw [tsum_ofReal_geom hc hr0.le hr1]
    exact ENNReal.ofReal_ne_top
  · have : ∀ H : ℕ, ENNReal.ofReal (Cq * max C 0 * r ^ H) = 0 := fun H =>
      ENNReal.ofReal_eq_zero.mpr (mul_nonpos_of_nonpos_of_nonneg (by linarith) (by positivity))
    simp [this]

/-! ## From `sum b a` to `D` and the L529 consumer -/

theorem A_split (z : ℕ) :
    A z = ∑ g ∈ Finset.range 3,
      (if (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0) + aa z := by
  unfold A aa
  rw [← Summable.sum_add_tsum_nat_add' (k := 3) ENNReal.summable]
  congr 1
  rw [← Summable.sum_add_tsum_nat_add' (k := 3) (f := fun g : ℕ =>
    if 3 ≤ g ∧ (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0)
    ENNReal.summable]
  have h0 : ∑ g ∈ Finset.range 3,
      (if 3 ≤ g ∧ (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0) = 0 := by
    refine Finset.sum_eq_zero fun g hg => ?_
    have := Finset.mem_range.mp hg
    simp [show ¬ (3 ≤ g) by omega]
  rw [h0, zero_add]
  refine tsum_congr fun g => ?_
  have : 3 ≤ g + 3 := by omega
  simp [this]

theorem D_ne_top (h : ∑' z : ℕ, b z * aa z ≠ ⊤) : D ≠ ⊤ := by
  rw [D_eq]
  simp_rw [A_split, mul_add]
  rw [ENNReal.tsum_add]
  exact ENNReal.add_ne_top.mpr ⟨pay_ne_top, h⟩

theorem D_eq_term : D = ∑' q : ℕ × ℕ, ENNReal.ofReal (term q) := by
  refine Eq.trans ?_ (ENNReal.tsum_prod (f := fun a g => ENNReal.ofReal (term (a, g)))).symm
  unfold D
  rw [tsum_eq_zero_add' ENNReal.summable]
  have h0 : ¬ (1 ≤ 0) := by omega
  have h1 : ∀ b : ℕ, 1 ≤ b + 1 := fun b => by omega
  simp only [h0, h1, ↓reduceIte, zero_add]
  refine tsum_congr fun a => ?_
  rw [← ENNReal.tsum_mul_left]
  refine tsum_congr fun g => ?_
  rw [← ENNReal.ofReal_mul (ww_nonneg _), term, ww_eq_L]
  rfl

theorem summable_term_of_D (h : D ≠ ⊤) : Summable term := by
  rw [D_eq_term] at h
  have h1 := ENNReal.summable_toReal h
  refine h1.congr fun q => ?_
  exact ENNReal.toReal_ofReal (Collatz.L10835.term_nonneg q)

theorem consumer (h : Moment ∨ Poly) :
    ∑' z : ℕ, b z * aa z ≠ ⊤ ∧ D ≠ ⊤ ∧
    (∀ n : ℕ, 1 ≤ n → EventuallyPeriodic n) ∧
    (∀ n : ℕ, 1 ≤ n →
      ¬ Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop) := by
  have hM : Moment := h.elim id poly_moment
  have h1 := sum_ba_ne_top hM
  have h2 := D_ne_top h1
  exact ⟨h1, h2, (Collatz.L10835.claim.1 (summable_term_of_D h2)).1,
    (Collatz.L10835.claim.1 (summable_term_of_D h2)).2⟩

/-! ## The claim -/

theorem claim : statement :=
  ⟨VV_le_eight,
    ⟨4 * CI,
      fun _ _ hz => (II_le hz).trans (ENNReal.ofReal_le_ofReal
        (mul_le_mul_of_nonneg_right (by have := CI_nonneg; linarith) (by positivity))),
      fun _ _ hz => II_div_le hz⟩,
    fun _ hq => holder_main hq,
    ⟨moment_poly, poly_moment⟩,
    consumer,
    fun N H _ => omitted_ancestry N H⟩

end Collatz.L10851
