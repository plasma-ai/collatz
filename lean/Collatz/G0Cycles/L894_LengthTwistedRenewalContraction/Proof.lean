/-
Collatz/G0Cycles/L894_LengthTwistedRenewalContraction/Proof.lean -- proof of
claim L894.

Wiki claim: wiki/theory/g0_cycles/L894_length_twisted_renewal_contraction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Operator facts: `B` and `C` are isometries (precomposition with a
  permutation of `ZMod D`), `1 - a • B` is a unit for `‖a‖ < 1`, and
  `H0` is invariant under `P` (`H0_inv`).
* Upper bound: a one-step identity for the resolvent (`step_id`,
  `one_step`) and the commutator of `C` with translations
  (`tr_V`, `C_tr_V`) give a two-step defect estimate through averaging
  over translates of a mean-zero input (`sum_tr`, `eta_bound`,
  `tr_pow_bound`, `upper_core`, `upper_point`), packaged as
  `upper_main` with `L = ceil(log_2 D)`.
* Lower bound: the finite monomial packet of characters `chi`, with
  the frequencies `r * 2^s` separated by `2^N <= D` (`injOn_pow`,
  `F_mem_H0`), the action of `B` and `C` on it (`B_F`, `C_F`), the
  phase bound (`phase_bound`) and the explicit coefficient sums
  (`sum_c_sq`, `sum_d_sq`) feed `lower_from_test`, `lower_step` and
  `lower_core`.
* The claim composes: part one from `H0_inv` and `upper_main`; part
  two from `lower_core` at `N = floor((log_6 D)/2)` using
  `36^N <= D`; part three from `lower_core` at `E = 36^N + 1`, with
  `N` large enough that `2500/N^2 < 1 - c`.
-/
import Collatz.G0Cycles.L894_LengthTwistedRenewalContraction.Statement


open Finset

namespace Collatz.L894

variable {D : ℕ} [NeZero D]

set_option linter.unusedSectionVars false
set_option linter.unusedSimpArgs false

lemma norm_comp_equiv (e : ZMod D ≃ ZMod D) (f : Fn D) :
    ‖(WithLp.toLp 2 (fun x => f (e x)) : Fn D)‖ = ‖f‖ := by
  rw [EuclideanSpace.norm_eq, EuclideanSpace.norm_eq]
  congr 1
  exact Equiv.sum_comp e (fun x => ‖f x‖ ^ 2)

/-- Translation. -/
noncomputable def tr (t : ZMod D) (f : Fn D) : Fn D := WithLp.toLp 2 (fun x => f (x + t))

lemma norm_tr (t : ZMod D) (f : Fn D) : ‖tr t f‖ = ‖f‖ :=
  norm_comp_equiv (Equiv.addRight t) f

lemma tr_sub (t : ZMod D) (f g : Fn D) : tr t (f - g) = tr t f - tr t g := by
  ext x; simp [tr]

lemma tr_tr (s t : ZMod D) (f : Fn D) : tr s (tr t f) = tr (s + t) f := by
  ext x; simp [tr, add_assoc, add_comm s t]

lemma tr_zero (f : Fn D) : tr 0 f = f := by ext x; simp [tr]

noncomputable def eB (h2 : (2 : ZMod D) * 2⁻¹ = 1) : ZMod D ≃ ZMod D where
  toFun x := 2⁻¹ * x
  invFun x := 2 * x
  left_inv x := by simp only; rw [← mul_assoc, h2, one_mul]
  right_inv x := by simp only; rw [← mul_assoc, mul_comm (2⁻¹ : ZMod D) 2, h2, one_mul]

noncomputable def eC (h3 : (3 : ZMod D) * 3⁻¹ = 1) : ZMod D ≃ ZMod D where
  toFun x := 3 * x + 1
  invFun y := 3⁻¹ * (y - 1)
  left_inv x := by simp only; rw [add_sub_cancel_right, ← mul_assoc, mul_comm (3⁻¹ : ZMod D) 3, h3, one_mul]
  right_inv y := by simp only; rw [← mul_assoc, h3, one_mul, sub_add_cancel]

lemma norm_B (h2 : (2 : ZMod D) * 2⁻¹ = 1) (f : Fn D) : ‖B D f‖ = ‖f‖ :=
  norm_comp_equiv (eB h2) f

lemma norm_C (h3 : (3 : ZMod D) * 3⁻¹ = 1) (f : Fn D) : ‖C D f‖ = ‖f‖ :=
  norm_comp_equiv (eC h3) f

lemma isUnit_S (h2 : (2 : ZMod D) * 2⁻¹ = 1) (a : ℂ) (ha : ‖a‖ < 1) :
    IsUnit (1 - a • B D) := by
  rw [LinearMap.isUnit_iff_ker_eq_bot, LinearMap.ker_eq_bot']
  intro g hg
  simp [sub_eq_zero] at hg
  have hn : ‖g‖ = ‖a‖ * ‖g‖ := by
    conv_lhs => rw [hg]
    rw [norm_smul, norm_B h2]
  have : ‖g‖ = 0 := by nlinarith [norm_nonneg g, norm_nonneg a]
  exact norm_eq_zero.mp this

lemma step_id (V : Fn D →ₗ[ℂ] Fn D) (hV : ∀ x, ‖V x‖ = ‖x‖) (p q : ℝ) (hpq : p + q = 1)
    (g : Fn D) :
    ‖g - (q:ℂ) • V g‖ ^ 2 - ‖(p:ℂ) • V g‖ ^ 2 = q * ‖V g - g‖ ^ 2 := by
  have e1 := norm_sub_sq (𝕜 := ℂ) g ((q:ℂ) • V g)
  have e2 := norm_sub_sq (𝕜 := ℂ) (V g) g
  rw [inner_smul_right, norm_smul, hV] at e1
  rw [hV, inner_re_symm] at e2
  rw [e1, e2, norm_smul, hV]
  simp only [RCLike.re_to_complex, Complex.re_ofReal_mul, Complex.norm_real, Real.norm_eq_abs,
    mul_pow, sq_abs]
  obtain rfl : p = 1 - q := by linarith
  ring


lemma two_mul_inv (h : Nat.Coprime D 6) : (2 : ZMod D) * 2⁻¹ = 1 := by
  have h' : Nat.Coprime 2 D := (Nat.Coprime.coprime_dvd_right (by norm_num : 2 ∣ 6) h).symm
  simpa using ZMod.coe_mul_inv_eq_one 2 h'

lemma three_mul_inv (h : Nat.Coprime D 6) : (3 : ZMod D) * 3⁻¹ = 1 := by
  have h' : Nat.Coprime 3 D := (Nat.Coprime.coprime_dvd_right (by norm_num : 3 ∣ 6) h).symm
  simpa using ZMod.coe_mul_inv_eq_one 3 h'

noncomputable def Mop (p : ℝ) (z : ℂ) (f : Fn D) : Fn D :=
  ((p:ℂ) * z) • B D (Ring.inverse (1 - (((1 - p : ℝ) : ℂ) * z) • B D) f)

lemma P_apply (p : ℝ) (z : ℂ) (f : Fn D) : P D p z f = C D (Mop p z f) := by
  simp only [P, Mop, LinearMap.smul_apply, Module.End.mul_apply, map_smul]

lemma one_step (h2 : (2 : ZMod D) * 2⁻¹ = 1) (p : ℝ) (hp0 : 0 < p) (hp1 : p ≤ 1) (z : ℂ)
    (hz : ‖z‖ = 1) (f : Fn D) :
    ‖f‖ ^ 2 - ‖Mop p z f‖ ^ 2 = (1 - p) * ‖Mop p z f - f‖ ^ 2 ∧
    ‖z • B D f - f‖ ≤ (2 - p) * ‖Mop p z f - f‖ ∧
    p * ‖Mop p z f - f‖ ≤ ‖z • B D f - f‖ := by
  have hSu : IsUnit (1 - (((1 - p : ℝ) : ℂ) * z) • B D) := isUnit_S h2 _ (by
    rw [norm_mul, hz, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (by linarith)]
    linarith)
  have key := LinearMap.congr_fun (Ring.mul_inverse_cancel _ hSu) f
  rw [Module.End.mul_apply, Module.End.one_apply] at key
  simp only [Mop]
  generalize Ring.inverse (1 - (((1 - p : ℝ) : ℂ) * z) • B D) f = g at key ⊢
  rw [LinearMap.sub_apply, Module.End.one_apply, LinearMap.smul_apply] at key
  subst key
  have hV : ∀ x, ‖(z • B D) x‖ = ‖x‖ := fun x => by
    rw [LinearMap.smul_apply, norm_smul, hz, norm_B h2, one_mul]
  have hq : ((1 - p : ℝ) : ℂ) = 1 - (p:ℂ) := by push_cast; ring
  have hm : ((p:ℂ) * z) • B D g - (g - (((1 - p : ℝ) : ℂ) * z) • B D g) = z • B D g - g := by
    rw [hq]; module
  have hVf : z • B D (g - (((1 - p : ℝ) : ℂ) * z) • B D g) - (g - (((1 - p : ℝ) : ℂ) * z) • B D g)
      = (z • B D g - g) - ((1 - p : ℝ) : ℂ) • (z • B D (z • B D g - g)) := by
    simp only [map_sub, map_smul]; module
  have hw : ‖((1 - p : ℝ) : ℂ) • (z • B D (z • B D g - g))‖ = (1 - p) * ‖z • B D g - g‖ := by
    rw [norm_smul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (by linarith), norm_smul,
      hz, norm_B h2, one_mul]
  rw [hm, hVf]
  refine ⟨?_, ?_, ?_⟩
  · have := step_id (z • B D) hV p (1 - p) (by ring) g
    simp only [LinearMap.smul_apply] at this
    rw [mul_smul, mul_smul]
    exact this
  · calc _ ≤ ‖z • B D g - g‖ + ‖((1 - p : ℝ) : ℂ) • (z • B D (z • B D g - g))‖ := norm_sub_le _ _
      _ = (2 - p) * ‖z • B D g - g‖ := by rw [hw]; ring
  · have := norm_sub_norm_le (z • B D g - g) (((1 - p : ℝ) : ℂ) • (z • B D (z • B D g - g)))
    rw [hw] at this
    linarith

lemma tr_V (h2 : (2 : ZMod D) * 2⁻¹ = 1) (z : ℂ) (t : ZMod D) (f : Fn D) :
    tr (2 * t) (z • B D f) = z • B D (tr t f) := by
  ext x
  have : 2⁻¹ * (x + 2 * t) = 2⁻¹ * x + t := by linear_combination t * h2
  simp [tr, B, this]

lemma C_tr_V (h2 : (2 : ZMod D) * 2⁻¹ = 1) (z : ℂ) (f : Fn D) :
    C D (tr 1 (z • B D f)) = z • B D (C D f) := by
  ext y
  have : 2⁻¹ * (3 * y + 1 + 1) = 3 * (2⁻¹ * y) + 1 := by linear_combination h2
  simp [tr, B, C, this]

lemma sum_tr (f : Fn D) (hf : f ∈ H0 D) : ∑ t : ZMod D, tr t f = 0 := by
  ext x
  simp only [tr, WithLp.ofLp_sum, Finset.sum_apply]
  have := Equiv.sum_comp (Equiv.addLeft x) (fun y => f y)
  simp only [Equiv.coe_addLeft] at this
  rw [this]
  simpa [H0] using hf


lemma eta_bound (h2 : (2 : ZMod D) * 2⁻¹ = 1) (h3 : (3 : ZMod D) * 3⁻¹ = 1) (z : ℂ)
    (hz : ‖z‖ = 1) (f : Fn D) (ε ε' : ℝ)
    (he : ‖z • B D f - f‖ ≤ ε) (he' : ‖z • B D (C D f) - C D f‖ ≤ ε') :
    ‖tr 1 f - f‖ ≤ 3 * ε + ε' := by
  have e1 : tr 1 f - f = tr 1 (f - z • B D f) + (tr 1 (z • B D f) - z • B D f) +
      (z • B D f - f) := by
    rw [tr_sub]; abel
  have e2 : ‖tr 1 (z • B D f) - z • B D f‖ ≤ ε' + ε := by
    rw [← norm_C h3, map_sub, C_tr_V h2]
    calc ‖z • B D (C D f) - C D (z • B D f)‖
        ≤ ‖z • B D (C D f) - C D f‖ + ‖C D f - C D (z • B D f)‖ :=
          norm_sub_le_norm_sub_add_norm_sub _ _ _
      _ ≤ ε' + ε := by
        rw [← map_sub, norm_C h3, norm_sub_rev f]; linarith
  have e3 : ‖tr 1 (f - z • B D f)‖ ≤ ε := by rw [norm_tr, norm_sub_rev]; exact he
  rw [e1]
  calc _ ≤ ‖tr 1 (f - z • B D f) + (tr 1 (z • B D f) - z • B D f)‖ + ‖z • B D f - f‖ :=
        norm_add_le _ _
    _ ≤ ‖tr 1 (f - z • B D f)‖ + ‖tr 1 (z • B D f) - z • B D f‖ + ‖z • B D f - f‖ := by
        gcongr; exact norm_add_le _ _
    _ ≤ 3 * ε + ε' := by linarith

lemma tr_double (h2 : (2 : ZMod D) * 2⁻¹ = 1) (z : ℂ) (hz : ‖z‖ = 1) (f : Fn D) (ε : ℝ)
    (he : ‖z • B D f - f‖ ≤ ε) (t : ZMod D) :
    ‖tr (2 * t) f - f‖ ≤ 2 * ε + ‖tr t f - f‖ := by
  have e1 : tr (2 * t) f - f = tr (2 * t) (f - z • B D f) + (tr (2 * t) (z • B D f) - z • B D f)
      + (z • B D f - f) := by
    rw [tr_sub]; abel
  rw [e1, tr_V h2, ← smul_sub, ← map_sub]
  have e3 : ‖tr (2 * t) (f - z • B D f)‖ ≤ ε := by rw [norm_tr, norm_sub_rev]; exact he
  have e4 : ‖z • B D (tr t f - f)‖ = ‖tr t f - f‖ := by rw [norm_smul, hz, norm_B h2, one_mul]
  calc _ ≤ ‖tr (2 * t) (f - z • B D f) + z • B D (tr t f - f)‖ + ‖z • B D f - f‖ :=
        norm_add_le _ _
    _ ≤ ‖tr (2 * t) (f - z • B D f)‖ + ‖z • B D (tr t f - f)‖ + ‖z • B D f - f‖ := by
        gcongr; exact norm_add_le _ _
    _ ≤ 2 * ε + ‖tr t f - f‖ := by linarith

lemma tr_one_add (f : Fn D) (t : ZMod D) :
    ‖tr (1 + t) f - f‖ ≤ ‖tr t f - f‖ + ‖tr 1 f - f‖ := by
  have : tr (1 + t) f - f = tr 1 (tr t f - f) + (tr 1 f - f) := by rw [tr_sub, tr_tr]; abel
  rw [this]
  calc _ ≤ ‖tr 1 (tr t f - f)‖ + ‖tr 1 f - f‖ := norm_add_le _ _
    _ = _ := by rw [norm_tr]

lemma tr_pow_bound (h2 : (2 : ZMod D) * 2⁻¹ = 1) (z : ℂ) (hz : ‖z‖ = 1) (f : Fn D) (ε : ℝ)
    (he : ‖z • B D f - f‖ ≤ ε) : ∀ k n : ℕ, n < 2 ^ k →
    ‖tr (n : ZMod D) f - f‖ ≤ k * (2 * ε + ‖tr 1 f - f‖) := by
  have hε : 0 ≤ ε := le_trans (norm_nonneg _) he
  have hη := norm_nonneg (tr 1 f - f)
  intro k
  induction k with
  | zero =>
    intro n hn
    have : n = 0 := by simpa using hn
    subst this
    simp [tr_zero]
  | succ k ih =>
    intro n hn
    have hm : n / 2 < 2 ^ k := by rw [pow_succ] at hn; omega
    have hih := ih (n / 2) hm
    have hd := tr_double h2 z hz f ε he ((n / 2 : ℕ) : ZMod D)
    push_cast
    rcases Nat.mod_two_eq_zero_or_one n with h | h
    · have hn' : (n : ZMod D) = 2 * ((n / 2 : ℕ) : ZMod D) := by
        have : n = 2 * (n / 2) := by omega
        conv_lhs => rw [this]
        push_cast; ring
      rw [hn']
      nlinarith
    · have hn' : (n : ZMod D) = 1 + 2 * ((n / 2 : ℕ) : ZMod D) := by
        have : n = 1 + 2 * (n / 2) := by omega
        conv_lhs => rw [this]
        push_cast; ring
      rw [hn']
      have := tr_one_add f (2 * ((n / 2 : ℕ) : ZMod D))
      nlinarith

lemma upper_core (h2 : (2 : ZMod D) * 2⁻¹ = 1) (h3 : (3 : ZMod D) * 3⁻¹ = 1) (z : ℂ)
    (hz : ‖z‖ = 1) (f : Fn D) (hf : f ∈ H0 D) (L : ℕ) (hL : D ≤ 2 ^ L) (ε ε' : ℝ)
    (he : ‖z • B D f - f‖ ≤ ε) (he' : ‖z • B D (C D f) - C D f‖ ≤ ε') :
    ‖f‖ ≤ L * (5 * ε + ε') := by
  have hη := eta_bound h2 h3 z hz f ε ε' he he'
  have hb : ∀ t : ZMod D, ‖f - tr t f‖ ≤ L * (5 * ε + ε') := by
    intro t
    have := tr_pow_bound h2 z hz f ε he L t.val (lt_of_lt_of_le (ZMod.val_lt t) hL)
    rw [ZMod.natCast_zmod_val] at this
    rw [norm_sub_rev]
    have hL0 : (0:ℝ) ≤ L := Nat.cast_nonneg L
    calc _ ≤ _ := this
      _ ≤ L * (5 * ε + ε') := by apply mul_le_mul_of_nonneg_left _ hL0; linarith
  have hsum : ∑ t : ZMod D, (f - tr t f) = D • f := by
    rw [Finset.sum_sub_distrib, sum_tr f hf, sub_zero, Finset.sum_const, Finset.card_univ,
      ZMod.card]
  have hmain : (D:ℝ) * ‖f‖ ≤ D * (L * (5 * ε + ε')) := by
    calc (D:ℝ) * ‖f‖ = ‖D • f‖ := by rw [RCLike.norm_nsmul ℂ, nsmul_eq_mul]
      _ = ‖∑ t : ZMod D, (f - tr t f)‖ := by rw [hsum]
      _ ≤ ∑ t : ZMod D, ‖f - tr t f‖ := norm_sum_le _ _
      _ ≤ ∑ t : ZMod D, (L * (5 * ε + ε') : ℝ) := Finset.sum_le_sum (fun t _ => hb t)
      _ = D * (L * (5 * ε + ε')) := by
        rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul]
  have hD : (0:ℝ) < D := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne D)
  exact le_of_mul_le_mul_left hmain hD


lemma normOn_sq_le (S : Set (Fn D)) (A : Fn D →ₗ[ℂ] Fn D) (c : ℝ) (hc : 0 ≤ c)
    (h : ∀ f ∈ S, ‖f‖ ≤ 1 → ‖A f‖ ^ 2 ≤ c) : normOn S A ^ 2 ≤ c := by
  have h1 : normOn S A ≤ Real.sqrt c := by
    apply Real.sSup_le _ (Real.sqrt_nonneg c)
    rintro _ ⟨f, ⟨hfS, hf1⟩, rfl⟩
    exact Real.le_sqrt_of_sq_le (h f hfS hf1)
  have h0 : 0 ≤ normOn S A := Real.sSup_nonneg (by rintro _ ⟨f, -, rfl⟩; exact norm_nonneg _)
  calc normOn S A ^ 2 ≤ Real.sqrt c ^ 2 := pow_le_pow_left₀ h0 h1 2
    _ = c := Real.sq_sqrt hc

lemma sum_B (h2 : (2 : ZMod D) * 2⁻¹ = 1) (g : Fn D) : ∑ x, B D g x = ∑ x, g x :=
  Equiv.sum_comp (eB h2) (fun x => g x)

lemma sum_C (h3 : (3 : ZMod D) * 3⁻¹ = 1) (g : Fn D) : ∑ x, C D g x = ∑ x, g x :=
  Equiv.sum_comp (eC h3) (fun x => g x)

lemma H0_inv (h2 : (2 : ZMod D) * 2⁻¹ = 1) (h3 : (3 : ZMod D) * 3⁻¹ = 1) (p : ℝ) (hp0 : 0 < p)
    (hp1 : p ≤ 1) (z : ℂ) (hz : ‖z‖ = 1) (f : Fn D) (hf : f ∈ H0 D) : P D p z f ∈ H0 D := by
  have hSu : IsUnit (1 - (((1 - p : ℝ) : ℂ) * z) • B D) := isUnit_S h2 _ (by
    rw [norm_mul, hz, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (by linarith)]
    linarith)
  have key := LinearMap.congr_fun (Ring.mul_inverse_cancel _ hSu) f
  rw [Module.End.mul_apply, Module.End.one_apply] at key
  simp only [H0, Set.mem_setOf_eq] at hf ⊢
  rw [P_apply, sum_C h3]
  simp only [Mop]
  generalize Ring.inverse (1 - (((1 - p : ℝ) : ℂ) * z) • B D) f = g at key ⊢
  rw [LinearMap.sub_apply, Module.End.one_apply, LinearMap.smul_apply] at key
  subst key
  simp [Finset.sum_sub_distrib, ← Finset.mul_sum] at hf ⊢
  rw [sum_B h2] at hf ⊢
  have hne : (1 - ((1 - p : ℝ) : ℂ) * z) ≠ 0 := by
    intro h0
    have h1 := congrArg norm (sub_eq_zero.mp h0)
    rw [norm_one, norm_mul, hz, Complex.norm_real, Real.norm_eq_abs,
      abs_of_nonneg (by linarith)] at h1
    linarith
  have : (1 - ((1 - p : ℝ) : ℂ) * z) * ∑ x, g x = 0 := by push_cast; linear_combination hf
  rcases mul_eq_zero.mp this with h | h
  · exact absurd h hne
  · simp [h]

lemma upper_point (h2 : (2 : ZMod D) * 2⁻¹ = 1) (h3 : (3 : ZMod D) * 3⁻¹ = 1) (p : ℝ)
    (hp1 : 4 / 7 ≤ p) (hp2 : p ≤ 2 / 3) (z : ℂ) (hz : ‖z‖ = 1) (L : ℕ) (hL : D ≤ 2 ^ L)
    (hL1 : 1 ≤ L) (f : Fn D) (hf : f ∈ H0 D) (hf1 : ‖f‖ ≤ 1) :
    ‖P D p z (P D p z f)‖ ^ 2 ≤ 1 - 1 / (512 * (L:ℝ) ^ 2) := by
  obtain ⟨i1, i2, -⟩ := one_step h2 p (by linarith) (by linarith) z hz f
  obtain ⟨j1, j2, -⟩ := one_step h2 p (by linarith) (by linarith) z hz (C D (Mop p z f))
  have hPP : P D p z (P D p z f) = C D (Mop p z (C D (Mop p z f))) := by rw [P_apply, P_apply]
  rw [hPP, norm_C h3]
  rw [norm_C h3] at j1
  have hCf : ‖C D (Mop p z f) - C D f‖ = ‖Mop p z f - f‖ := by rw [← map_sub, norm_C h3]
  have he' : ‖z • B D (C D f) - C D f‖ ≤
      2 * ‖Mop p z f - f‖ + (2 - p) * ‖Mop p z (C D (Mop p z f)) - C D (Mop p z f)‖ := by
    have e : z • B D (C D f) - C D f = z • B D (C D f - C D (Mop p z f)) +
        (z • B D (C D (Mop p z f)) - C D (Mop p z f)) + (C D (Mop p z f) - C D f) := by
      simp only [map_sub, smul_sub]; abel
    rw [e]
    have : ‖z • B D (C D f - C D (Mop p z f))‖ = ‖Mop p z f - f‖ := by
      rw [norm_smul, hz, norm_B h2, one_mul, norm_sub_rev, hCf]
    calc _ ≤ ‖z • B D (C D f - C D (Mop p z f)) + (z • B D (C D (Mop p z f)) - C D (Mop p z f))‖
          + ‖C D (Mop p z f) - C D f‖ := norm_add_le _ _
      _ ≤ ‖z • B D (C D f - C D (Mop p z f))‖ + ‖z • B D (C D (Mop p z f)) - C D (Mop p z f)‖
          + ‖C D (Mop p z f) - C D f‖ := by gcongr; exact norm_add_le _ _
      _ ≤ _ := by rw [this, hCf]; linarith
  have hu := upper_core h2 h3 z hz f hf L hL _ _ i2 he'
  have ha := norm_nonneg (Mop p z f - f)
  have hb := norm_nonneg (Mop p z (C D (Mop p z f)) - C D (Mop p z f))
  have hn0 := norm_nonneg f
  generalize ‖Mop p z f - f‖ = a at *
  generalize ‖Mop p z (C D (Mop p z f)) - C D (Mop p z f)‖ = b at *
  generalize ‖Mop p z f‖ = n1 at *
  generalize ‖Mop p z (C D (Mop p z f))‖ = n2 at *
  generalize ‖f‖ = n0 at *
  have hL0 : (1:ℝ) ≤ L := by exact_mod_cast hL1
  have hX : 5 * ((2 - p) * a) + (2 * a + (2 - p) * b) ≤ (64/7) * a + (10/7) * b := by nlinarith
  have hn0' : n0 ≤ L * ((64/7) * a + (10/7) * b) :=
    hu.trans (mul_le_mul_of_nonneg_left hX (by linarith))
  have hsq : n0 ^ 2 ≤ (L:ℝ) ^ 2 * ((64/7) * a + (10/7) * b) ^ 2 := by
    rw [← mul_pow]; exact pow_le_pow_left₀ hn0 hn0' 2
  have hcs : ((64/7) * a + (10/7) * b) ^ 2 ≤ (4196/49) * (a ^ 2 + b ^ 2) := by
    nlinarith [sq_nonneg ((10/7) * a - (64/7) * b)]
  have hδ : a ^ 2 + b ^ 2 ≤ 3 * (n0 ^ 2 - n2 ^ 2) := by
    nlinarith [mul_nonneg (show (0:ℝ) ≤ 1 - p - 1/3 by linarith) (add_nonneg (sq_nonneg a) (sq_nonneg b))]
  have hK : (1:ℝ) ≤ (L:ℝ) ^ 2 := by nlinarith
  have hY : n0 ^ 2 ≤ (12588/49) * (L:ℝ) ^ 2 * (n0 ^ 2 - n2 ^ 2) := by
    calc n0 ^ 2 ≤ (L:ℝ) ^ 2 * ((64/7) * a + (10/7) * b) ^ 2 := hsq
      _ ≤ (L:ℝ) ^ 2 * ((4196/49) * (a ^ 2 + b ^ 2)) :=
          mul_le_mul_of_nonneg_left hcs (by positivity)
      _ ≤ (L:ℝ) ^ 2 * ((4196/49) * (3 * (n0 ^ 2 - n2 ^ 2))) := by gcongr
      _ = _ := by ring
  have hn01 : n0 ^ 2 ≤ 1 := by nlinarith only [hn0, hf1]
  have hc1 : (0:ℝ) ≤ (12588/49) * (L:ℝ) ^ 2 - 1 := by linarith
  have hprod := mul_le_mul_of_nonneg_right hn01 hc1
  have hZ : (12588/49) * (L:ℝ) ^ 2 * n2 ^ 2 ≤ (12588/49) * (L:ℝ) ^ 2 - 1 := by
    nlinarith only [hY, hprod]
  have : 1 / (512 * (L:ℝ) ^ 2) ≤ 1 - n2 ^ 2 := by
    rw [div_le_iff₀ (by positivity)]; nlinarith only [hZ, hK]
  linarith

lemma upper_main (D : ℕ) [NeZero D] (hD5 : 5 ≤ D) (hcop : Nat.Coprime D 6) (p : ℝ)
    (hp1 : 4 / 7 ≤ p) (hp2 : p ≤ 2 / 3) (z : ℂ) (hz : ‖z‖ = 1) :
    normOn (H0 D) (P D p z * P D p z) ^ 2 ≤ 1 - 1 / (512 * (⌈Real.logb 2 D⌉₊ : ℝ) ^ 2) := by
  have h2 := two_mul_inv hcop
  have h3 := three_mul_inv hcop
  have hD1 : (1:ℝ) < D := by exact_mod_cast (show 1 < D by omega)
  have hLpos : 0 < Real.logb 2 D := Real.logb_pos (by norm_num) hD1
  have hL1 : 1 ≤ ⌈Real.logb 2 D⌉₊ := Nat.one_le_iff_ne_zero.mpr (Nat.ceil_pos.mpr hLpos).ne'
  have hL : D ≤ 2 ^ ⌈Real.logb 2 D⌉₊ := by
    have h1 : Real.logb 2 D ≤ ⌈Real.logb 2 D⌉₊ := Nat.le_ceil _
    rw [Real.logb_le_iff_le_rpow (by norm_num) (by linarith), Real.rpow_natCast] at h1
    exact_mod_cast h1
  apply normOn_sq_le
  · have : (1:ℝ) ≤ (⌈Real.logb 2 D⌉₊ : ℝ) ^ 2 := by
      have : (1:ℝ) ≤ (⌈Real.logb 2 D⌉₊ : ℝ) := by exact_mod_cast hL1
      nlinarith
    rw [sub_nonneg, div_le_one (by positivity)]; linarith
  · intro f hf hf1
    rw [Module.End.mul_apply]
    exact upper_point h2 h3 p hp1 hp2 z hz _ hL hL1 f hf hf1

/-! ### Characters and the lower bound -/

noncomputable def chi (m : ZMod D) : Fn D := WithLp.toLp 2 (fun x => ZMod.stdAddChar (m * x))

lemma inner_chi (m m' : ZMod D) :
    inner ℂ (chi m) (chi m') = if m = m' then (D : ℂ) else 0 := by
  rw [chi, chi, EuclideanSpace.inner_toLp_toLp]
  simp only [dotProduct, Pi.star_apply, RCLike.star_def]
  have : ∀ x : ZMod D, ZMod.stdAddChar (m' * x) * (starRingEnd ℂ) (ZMod.stdAddChar (m * x)) =
      ZMod.stdAddChar (x * (m' - m)) := by
    intro x
    rw [← AddChar.map_neg_eq_conj, ← AddChar.map_add_eq_mul]
    congr 1; ring
  simp only [this]
  rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar D)]
  by_cases h : m = m'
  · subst h; simp [ZMod.card]
  · have : m' - m ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
    simp [h, this]

noncomputable def F (r : ZMod D) (a : ℕ → ℂ) (N : ℕ) : Fn D :=
  ∑ s ∈ range N, a s • chi (r * 2 ^ s)

lemma norm_sq_F (r : ZMod D) (a : ℕ → ℂ) (N : ℕ)
    (hinj : Set.InjOn (fun s => r * (2:ZMod D) ^ s) (range N)) :
    ‖F r a N‖ ^ 2 = D * ∑ s ∈ range N, ‖a s‖ ^ 2 := by
  have h : inner ℂ (F r a N) (F r a N) = ((D * ∑ s ∈ range N, ‖a s‖ ^ 2 : ℝ) : ℂ) := by
    simp only [F, sum_inner, inner_sum, inner_smul_left, inner_smul_right, inner_chi]
    push_cast
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro s hs
    rw [Finset.sum_eq_single s]
    · rw [if_pos rfl, ← mul_assoc, Complex.mul_conj']
      push_cast; ring
    · intro t ht hts
      have : r * 2 ^ s ≠ r * 2 ^ t := fun h => hts (hinj ht hs h.symm)
      have h' : r * 2 ^ t ≠ r * 2 ^ s := fun h => hts (hinj ht hs h)
      simp [this, h']
    · intro h; exact absurd hs h
  rw [inner_self_eq_norm_sq_to_K] at h
  have h' : ((‖F r a N‖ ^ 2 : ℝ) : ℂ) = ((D * ∑ s ∈ range N, ‖a s‖ ^ 2 : ℝ) : ℂ) := by
    rw [← h]; simp
  exact Complex.ofReal_inj.mp h'

lemma B_chi (m : ZMod D) : B D (chi m) = chi (m * 2⁻¹) := by
  ext x; simp [B, chi, mul_assoc]

lemma C_chi (m : ZMod D) : C D (chi m) = ZMod.stdAddChar m • chi (3 * m) := by
  ext x
  simp [C, chi]
  rw [← AddChar.map_add_eq_mul]
  congr 1; ring

lemma B_F (h2 : (2 : ZMod D) * 2⁻¹ = 1) (r : ZMod D) (a : ℕ → ℂ) (N : ℕ) (ha0 : a 0 = 0)
    (haN : a N = 0) : B D (F r a N) = F r (fun s => a (s + 1)) N := by
  cases N with
  | zero => simp [F]
  | succ n =>
    simp only [F, map_sum, map_smul, B_chi]
    rw [Finset.sum_range_succ', Finset.sum_range_succ, ha0, haN, zero_smul, zero_smul, add_zero,
      add_zero]
    apply Finset.sum_congr rfl
    intro s _
    congr 2
    rw [pow_succ]; linear_combination (r * 2 ^ s) * h2

lemma C_F (a : ℕ → ℂ) (N : ℕ) :
    C D (F 1 a N) = F 3 (fun s => a s * ZMod.stdAddChar ((2 : ZMod D) ^ s)) N := by
  simp [F, C_chi, smul_smul]

lemma F_sub (r : ZMod D) (a b : ℕ → ℂ) (N : ℕ) :
    F r a N - F r b N = F r (fun s => a s - b s) N := by
  simp [F, ← Finset.sum_sub_distrib, sub_smul]

lemma pow_lt_of (N s : ℕ) (hs : s < N) (hN : 2 ^ N ≤ D) : 2 ^ s < D :=
  lt_of_lt_of_le (Nat.pow_lt_pow_right (by norm_num) hs) hN

lemma injOn_pow (r r' : ZMod D) (hr : r' * r = 1) (N : ℕ) (hN : 2 ^ N ≤ D) :
    Set.InjOn (fun s => r * (2:ZMod D) ^ s) (range N) := by
  intro s hs t ht hst
  simp only [Finset.coe_range, Set.mem_Iio] at hs ht
  simp only at hst
  have h1 : (2:ZMod D) ^ s = 2 ^ t := by
    have := congrArg (r' * ·) hst
    simpa [← mul_assoc, hr] using this
  have h2 : ((2 ^ s : ℕ) : ZMod D) = ((2 ^ t : ℕ) : ZMod D) := by push_cast; exact h1
  have := congrArg ZMod.val h2
  rw [ZMod.val_cast_of_lt (pow_lt_of N s hs hN), ZMod.val_cast_of_lt (pow_lt_of N t ht hN)] at this
  exact Nat.pow_right_injective (le_refl 2) this

lemma sum_eq_inner (f : Fn D) : ∑ x, f x = inner ℂ (chi 0) f := by
  simp [EuclideanSpace.inner_eq_star_dotProduct, dotProduct, chi]

lemma F_mem_H0 (r r' : ZMod D) (hr : r' * r = 1) (a : ℕ → ℂ) (N : ℕ) (hN : 2 ^ N ≤ D) :
    F r a N ∈ H0 D := by
  simp only [H0, Set.mem_setOf_eq]
  rw [sum_eq_inner]
  simp only [F, inner_sum, inner_smul_right, inner_chi]
  apply Finset.sum_eq_zero
  intro s hs
  have hne : (0 : ZMod D) ≠ r * 2 ^ s := by
    intro h0
    have h1 : (2 : ZMod D) ^ s = 0 := by
      have := congrArg (r' * ·) h0.symm
      simpa [← mul_assoc, hr] using this
    have h2 : ((2 ^ s : ℕ) : ZMod D) = 0 := by push_cast; exact h1
    have := congrArg ZMod.val h2
    rw [ZMod.val_cast_of_lt (pow_lt_of N s (Finset.mem_range.mp hs) hN), ZMod.val_zero] at this
    exact pow_ne_zero s two_ne_zero this
  simp [hne]

lemma phase_bound (s : ℕ) (hs : 2 * Real.pi * 2 ^ s ≤ D) :
    ‖ZMod.stdAddChar ((2:ZMod D) ^ s) - 1‖ ≤ 4 * Real.pi * 2 ^ s / D := by
  have h := ZMod.stdAddChar_coe (N := D) ((2 ^ s : ℕ) : ℤ)
  push_cast at h
  rw [h]
  have hD : (0:ℝ) < D := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne D)
  have hx : ‖(2 * Real.pi * Complex.I * 2 ^ s / D : ℂ)‖ = 2 * Real.pi * 2 ^ s / D := by
    simp [abs_of_pos Real.pi_pos]
  calc _ ≤ 2 * ‖(2 * Real.pi * Complex.I * 2 ^ s / D : ℂ)‖ :=
        Complex.norm_exp_sub_one_le (by rw [hx, div_le_one hD]; exact hs)
    _ = _ := by rw [hx]; ring

lemma sum_c_sq (x : ℝ) (n : ℕ) : ∑ s ∈ range n, ((s:ℝ) * (x - s)) ^ 2 =
    x ^ 2 * (((n:ℝ) - 1) * n * (2 * n - 1) / 6) - 2 * x * ((n:ℝ) * (n - 1) / 2) ^ 2 +
    ((n:ℝ) - 1) * n * (2 * n - 1) * (3 * ((n:ℝ) - 1) ^ 2 + 3 * (n - 1) - 1) / 30 := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih]; push_cast; ring

lemma sum_d_sq (x : ℝ) (n : ℕ) : ∑ s ∈ range n, (x - 2 * s - 1) ^ 2 =
    n * (x - 1) ^ 2 - 2 * (x - 1) * n * (n - 1) + 2 * ((n:ℝ) - 1) * n * (2 * n - 1) / 3 := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih]; push_cast; ring


lemma norm_P_le (h2 : (2 : ZMod D) * 2⁻¹ = 1) (h3 : (3 : ZMod D) * 3⁻¹ = 1) (p : ℝ) (hp0 : 0 < p)
    (hp1 : p ≤ 1) (z : ℂ) (hz : ‖z‖ = 1) (f : Fn D) : ‖P D p z f‖ ≤ ‖f‖ := by
  obtain ⟨i1, -, -⟩ := one_step h2 p hp0 hp1 z hz f
  rw [P_apply, norm_C h3]
  have : ‖Mop p z f‖ ^ 2 ≤ ‖f‖ ^ 2 := by
    nlinarith [mul_nonneg (show (0:ℝ) ≤ 1 - p by linarith) (sq_nonneg ‖Mop p z f - f‖)]
  exact (sq_le_sq₀ (norm_nonneg _) (norm_nonneg _)).mp this

lemma lower_from_test (h2 : (2 : ZMod D) * 2⁻¹ = 1) (h3 : (3 : ZMod D) * 3⁻¹ = 1) (p : ℝ)
    (hp0 : 0 < p) (hp1 : p ≤ 1) (f : Fn D) (hf : f ∈ H0 D) (hf0 : 0 < ‖f‖) (K : ℝ)
    (h : ‖f‖ ^ 2 - ‖P D p 1 (P D p 1 f)‖ ^ 2 ≤ K * ‖f‖ ^ 2) :
    1 - K ≤ normOn (H0 D) (P D p 1 * P D p 1) ^ 2 := by
  have hf' : ((‖f‖⁻¹ : ℝ) : ℂ) • f ∈ H0 D := by
    simp only [H0, Set.mem_setOf_eq] at hf ⊢
    simp [← Finset.mul_sum, hf]
  have hn' : ‖((‖f‖⁻¹ : ℝ) : ℂ) • f‖ = 1 := by
    rw [norm_smul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hf0),
      inv_mul_cancel₀ hf0.ne']
  have hPP : ‖P D p 1 (P D p 1 (((‖f‖⁻¹ : ℝ) : ℂ) • f))‖ = ‖f‖⁻¹ * ‖P D p 1 (P D p 1 f)‖ := by
    rw [map_smul, map_smul, norm_smul, Complex.norm_real, Real.norm_eq_abs,
      abs_of_pos (inv_pos.mpr hf0)]
  have hbdd : BddAbove ((fun g => ‖(P D p 1 * P D p 1) g‖) '' {g | g ∈ H0 D ∧ ‖g‖ ≤ 1}) := by
    refine ⟨1, ?_⟩
    rintro _ ⟨g, ⟨hg, hg1⟩, rfl⟩
    dsimp only
    rw [Module.End.mul_apply]
    exact (norm_P_le h2 h3 p hp0 hp1 1 (by simp) (P D p 1 g)).trans
      ((norm_P_le h2 h3 p hp0 hp1 1 (by simp) g).trans hg1)
  have hle : ‖P D p 1 (P D p 1 (((‖f‖⁻¹ : ℝ) : ℂ) • f))‖ ≤ normOn (H0 D) (P D p 1 * P D p 1) :=
    le_csSup hbdd ⟨_, ⟨hf', hn'.le⟩, by simp only [Module.End.mul_apply]⟩
  have hsq := pow_le_pow_left₀ (norm_nonneg _) hle 2
  have : 1 - K ≤ ‖P D p 1 (P D p 1 (((‖f‖⁻¹ : ℝ) : ℂ) • f))‖ ^ 2 := by
    rw [hPP, mul_pow, inv_pow, le_inv_mul_iff₀ (by positivity)]
    nlinarith
  linarith

lemma lower_step (h2 : (2 : ZMod D) * 2⁻¹ = 1) (h3 : (3 : ZMod D) * 3⁻¹ = 1) (p : ℝ)
    (hp1 : 4 / 7 ≤ p) (hp2 : p ≤ 2 / 3) (f : Fn D) (ε ε' : ℝ)
    (he : ‖B D f - f‖ ≤ ε) (he' : ‖B D (C D f) - C D f‖ ≤ ε') :
    ‖f‖ ^ 2 - ‖P D p 1 (P D p 1 f)‖ ^ 2 ≤ (7/4 * ε) ^ 2 + (7/4 * (7/2 * ε + ε')) ^ 2 := by
  obtain ⟨i1, -, i3⟩ := one_step h2 p (by linarith) (by linarith) 1 (by simp) f
  obtain ⟨j1, -, j3⟩ := one_step h2 p (by linarith) (by linarith) 1 (by simp) (C D (Mop p 1 f))
  simp only [one_smul] at i3 j3
  rw [P_apply, P_apply, norm_C h3]
  rw [norm_C h3] at j1
  have hCf : ‖C D (Mop p 1 f) - C D f‖ = ‖Mop p 1 f - f‖ := by rw [← map_sub, norm_C h3]
  have hBh : ‖B D (C D (Mop p 1 f)) - C D (Mop p 1 f)‖ ≤ 2 * ‖Mop p 1 f - f‖ + ε' := by
    have e : B D (C D (Mop p 1 f)) - C D (Mop p 1 f) = B D (C D (Mop p 1 f) - C D f) +
        (B D (C D f) - C D f) + (C D f - C D (Mop p 1 f)) := by
      simp only [map_sub]; abel
    rw [e]
    have : ‖B D (C D (Mop p 1 f) - C D f)‖ = ‖Mop p 1 f - f‖ := by rw [norm_B h2, hCf]
    calc _ ≤ ‖B D (C D (Mop p 1 f) - C D f) + (B D (C D f) - C D f)‖ +
          ‖C D f - C D (Mop p 1 f)‖ := norm_add_le _ _
      _ ≤ ‖B D (C D (Mop p 1 f) - C D f)‖ + ‖B D (C D f) - C D f‖ +
          ‖C D f - C D (Mop p 1 f)‖ := by gcongr; exact norm_add_le _ _
      _ ≤ _ := by rw [this, norm_sub_rev (C D f) (C D (Mop p 1 f)), hCf]; linarith
  have ha := norm_nonneg (Mop p 1 f - f)
  have hb := norm_nonneg (Mop p 1 (C D (Mop p 1 f)) - C D (Mop p 1 f))
  generalize ‖Mop p 1 f - f‖ = a at *
  generalize ‖Mop p 1 (C D (Mop p 1 f)) - C D (Mop p 1 f)‖ = b at *
  generalize ‖B D (C D (Mop p 1 f)) - C D (Mop p 1 f)‖ = w at *
  have hA : a ≤ 7/4 * ε := by nlinarith [mul_nonneg (sub_nonneg.mpr hp1) ha]
  have hB : b ≤ 7/4 * (7/2 * ε + ε') := by nlinarith [mul_nonneg (sub_nonneg.mpr hp1) hb]
  have hA2 := pow_le_pow_left₀ ha hA 2
  have hB2 := pow_le_pow_left₀ hb hB 2
  nlinarith [mul_nonneg (show (0:ℝ) ≤ p by linarith) (add_nonneg (sq_nonneg a) (sq_nonneg b))]

lemma thirteen_bound (N : ℕ) (hN : 1 ≤ N) : 13 * N * 2 ^ N ≤ 36 ^ N := by
  induction N, hN using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    rw [pow_succ, pow_succ]
    nlinarith [Nat.one_le_two_pow (n := n)]

set_option maxHeartbeats 800000 in
lemma lower_core (D : ℕ) [NeZero D] (hcop : Nat.Coprime D 6) (p : ℝ) (hp1 : 4 / 7 ≤ p)
    (hp2 : p ≤ 2 / 3) (N : ℕ) (hN : 2 ≤ N) (hD : 13 * N * 2 ^ N ≤ D) :
    1 - 2500 / (N:ℝ) ^ 2 ≤ normOn (H0 D) (P D p 1 * P D p 1) ^ 2 := by
  have h2 := two_mul_inv hcop
  have h3 := three_mul_inv hcop
  have h2N : 2 ^ N ≤ D := le_trans (by nlinarith [Nat.one_le_two_pow (n := N)]) hD
  have hNr : (2:ℝ) ≤ N := by exact_mod_cast hN
  have hDr : (13:ℝ) * N * 2 ^ N ≤ D := by exact_mod_cast hD
  have hD0 : (0:ℝ) < D := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne D)
  let c : ℕ → ℂ := fun s => (((s:ℝ) * ((N:ℝ) - s) : ℝ) : ℂ)
  have hc0 : c 0 = 0 := by simp [c]
  have hcN : c N = 0 := by simp [c]
  have inj1 := injOn_pow (D := D) 1 1 (by ring) N h2N
  have inj3 := injOn_pow (D := D) 3 3⁻¹ (by rw [mul_comm]; exact h3) N h2N
  have hSc : ∑ s ∈ range N, ‖c s‖ ^ 2 = ((N:ℝ) ^ 5 - N) / 30 := by
    simp only [c, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    rw [sum_c_sq]; ring
  have hSd : ∑ s ∈ range N, ‖c (s + 1) - c s‖ ^ 2 = ((N:ℝ) ^ 3 - N) / 3 := by
    have : ∀ s, c (s + 1) - c s = (((N:ℝ) - 2 * s - 1 : ℝ) : ℂ) := by
      intro s; simp only [c]; push_cast; ring
    simp only [this, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    rw [sum_d_sq]; ring
  have hfH : (F 1 c N : Fn D) ∈ H0 D := F_mem_H0 1 1 (by ring) c N h2N
  have hf2 : ‖(F 1 c N : Fn D)‖ ^ 2 = D * (((N:ℝ) ^ 5 - N) / 30) := by rw [norm_sq_F 1 c N inj1, hSc]
  have hBf : ‖B D ((F 1 c N : Fn D)) - (F 1 c N : Fn D)‖ ^ 2 = D * (((N:ℝ) ^ 3 - N) / 3) := by
    rw [B_F h2 1 c N hc0 hcN, F_sub, norm_sq_F 1 _ N inj1, hSd]
  have hBg : ‖B D ((F 3 c N : Fn D)) - (F 3 c N : Fn D)‖ ^ 2 = D * (((N:ℝ) ^ 3 - N) / 3) := by
    rw [B_F h2 3 c N hc0 hcN, F_sub, norm_sq_F 3 _ N inj3, hSd]
  have hph : ∀ s ∈ range N, ‖ZMod.stdAddChar ((2:ZMod D) ^ s) - 1‖ ≤ 1 / N := by
    intro s hs
    have hs' := Finset.mem_range.mp hs
    have h2s : (2:ℝ) ^ s ≤ 2 ^ N := pow_le_pow_right₀ (by norm_num) hs'.le
    have hpi := Real.pi_lt_d2
    have hpi0 := Real.pi_pos
    have hb := phase_bound (D := D) s (by
      calc 2 * Real.pi * 2 ^ s ≤ 2 * 3.15 * 2 ^ N := by gcongr
        _ ≤ 13 * N * 2 ^ N := by nlinarith only [hNr, pow_pos (two_pos (α := ℝ)) N]
        _ ≤ D := hDr)
    refine hb.trans ?_
    rw [div_le_div_iff₀ hD0 (by positivity)]
    calc 4 * Real.pi * 2 ^ s * N ≤ 4 * 3.15 * 2 ^ N * N := by gcongr
      _ ≤ 1 * D := by nlinarith only [hDr, hNr, pow_pos (two_pos (α := ℝ)) N]
  have hCg : ‖C D ((F 1 c N : Fn D)) - (F 3 c N : Fn D)‖ ^ 2 ≤ D * (((N:ℝ) ^ 5 - N) / 30) / N ^ 2 := by
    rw [C_F, F_sub, norm_sq_F 3 _ N inj3, ← hSc, mul_div_assoc, Finset.sum_div]
    apply mul_le_mul_of_nonneg_left _ hD0.le
    apply Finset.sum_le_sum
    intro s hs
    rw [show c s * ZMod.stdAddChar ((2:ZMod D) ^ s) - c s =
      c s * (ZMod.stdAddChar ((2:ZMod D) ^ s) - 1) by ring, norm_mul, mul_pow, div_eq_mul_one_div]
    apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
    calc ‖ZMod.stdAddChar ((2:ZMod D) ^ s) - 1‖ ^ 2 ≤ (1 / N) ^ 2 :=
          pow_le_pow_left₀ (norm_nonneg _) (hph s hs) 2
      _ = 1 / N ^ 2 := by ring
  -- numerics
  have h4 : (16:ℝ) ≤ (N:ℝ) ^ 4 := by
    have := pow_le_pow_left₀ (by norm_num) hNr 4; norm_num at this; linarith
  have hpos : (0:ℝ) < ((N:ℝ) ^ 5 - N) / 30 := by
    nlinarith only [mul_le_mul_of_nonneg_left h4 (show (0:ℝ) ≤ N by linarith), hNr]
  have hn : 0 < ‖(F 1 c N : Fn D)‖ := by
    rcases (norm_nonneg ((F 1 c N : Fn D))).lt_or_eq with h | h
    · exact h
    · rw [← h] at hf2; nlinarith only [mul_pos hD0 hpos, hf2]
  have hN0 : (0:ℝ) < N := by linarith
  have hN2 : (4:ℝ) ≤ (N:ℝ) ^ 2 := by nlinarith only [hNr]
  have hN3 : 4 * (N:ℝ) ≤ (N:ℝ) ^ 3 := by
    nlinarith only [mul_le_mul_of_nonneg_left hN2 hN0.le]
  have key : ((N:ℝ) ^ 3 - N) / 3 * N ^ 2 ≤ (16/5) ^ 2 * (((N:ℝ) ^ 5 - N) / 30) := by
    nlinarith only [hN3, pow_pos hN0 5, hN0]
  have hεf : ‖B D ((F 1 c N : Fn D)) - (F 1 c N : Fn D)‖ * N ≤ 16/5 * ‖(F 1 c N : Fn D)‖ := by
    rw [← sq_le_sq₀ (by positivity) (by positivity), mul_pow, hBf, mul_pow, hf2]
    nlinarith only [mul_le_mul_of_nonneg_left key hD0.le]
  have hεg : ‖B D ((F 3 c N : Fn D)) - (F 3 c N : Fn D)‖ * N ≤ 16/5 * ‖(F 1 c N : Fn D)‖ := by
    rw [← sq_le_sq₀ (by positivity) (by positivity), mul_pow, hBg, mul_pow, hf2]
    nlinarith only [mul_le_mul_of_nonneg_left key hD0.le]
  have hγ : ‖C D ((F 1 c N : Fn D)) - (F 3 c N : Fn D)‖ * N ≤ ‖(F 1 c N : Fn D)‖ := by
    rw [← sq_le_sq₀ (by positivity) (by positivity), mul_pow, hf2]
    have := mul_le_mul_of_nonneg_right hCg (sq_nonneg (N:ℝ))
    rwa [div_mul_cancel₀ _ (by positivity)] at this
  have hε' : ‖B D (C D ((F 1 c N : Fn D))) - C D ((F 1 c N : Fn D))‖ ≤
      2 * ‖C D ((F 1 c N : Fn D)) - (F 3 c N : Fn D)‖ + ‖B D ((F 3 c N : Fn D)) - (F 3 c N : Fn D)‖ := by
    have e : B D (C D ((F 1 c N : Fn D))) - C D ((F 1 c N : Fn D)) = B D (C D ((F 1 c N : Fn D)) - (F 3 c N : Fn D)) +
        (B D ((F 3 c N : Fn D)) - (F 3 c N : Fn D)) + ((F 3 c N : Fn D) - C D ((F 1 c N : Fn D))) := by
      simp only [map_sub]; abel
    rw [e]
    calc _ ≤ ‖B D (C D ((F 1 c N : Fn D)) - (F 3 c N : Fn D)) + (B D ((F 3 c N : Fn D)) - (F 3 c N : Fn D))‖ +
          ‖(F 3 c N : Fn D) - C D ((F 1 c N : Fn D))‖ := norm_add_le _ _
      _ ≤ ‖B D (C D ((F 1 c N : Fn D)) - (F 3 c N : Fn D))‖ + ‖B D ((F 3 c N : Fn D)) - (F 3 c N : Fn D)‖ +
          ‖(F 3 c N : Fn D) - C D ((F 1 c N : Fn D))‖ := by gcongr; exact norm_add_le _ _
      _ = _ := by rw [norm_B h2, norm_sub_rev ((F 3 c N : Fn D))]; ring
  have hstep := lower_step h2 h3 p hp1 hp2 ((F 1 c N : Fn D)) _ _ le_rfl hε'
  apply lower_from_test h2 h3 p (by linarith) (by linarith) ((F 1 c N : Fn D)) hfH hn
  refine hstep.trans ?_
  have he1 : 0 ≤ ‖B D ((F 1 c N : Fn D)) - (F 1 c N : Fn D)‖ := norm_nonneg _
  have he2 : 0 ≤ ‖C D ((F 1 c N : Fn D)) - (F 3 c N : Fn D)‖ := norm_nonneg _
  have he3 : 0 ≤ ‖B D ((F 3 c N : Fn D)) - (F 3 c N : Fn D)‖ := norm_nonneg _
  have hn0 : 0 ≤ ‖(F 1 c N : Fn D)‖ := norm_nonneg _
  generalize ‖B D ((F 1 c N : Fn D)) - (F 1 c N : Fn D)‖ = e1 at *
  generalize ‖C D ((F 1 c N : Fn D)) - (F 3 c N : Fn D)‖ = e2 at *
  generalize ‖B D ((F 3 c N : Fn D)) - (F 3 c N : Fn D)‖ = e3 at *
  generalize ‖(F 1 c N : Fn D)‖ = n at *
  rw [show 2500 / (N:ℝ) ^ 2 * n ^ 2 = (2500 * n ^ 2) / (N:ℝ) ^ 2 by ring,
    le_div_iff₀ (by positivity)]
  have expand : ((7/4 * e1) ^ 2 + (7/4 * (7/2 * e1 + (2 * e2 + e3))) ^ 2) * (N:ℝ) ^ 2 =
      (7/4 * (e1 * N)) ^ 2 + (7/4 * (7/2 * (e1 * N) + (2 * (e2 * N) + e3 * N))) ^ 2 := by ring
  rw [expand]
  have hX : 7/2 * (e1 * N) + (2 * (e2 * N) + e3 * N) ≤ 7/2 * (16/5 * n) + (2 * n + 16/5 * n) := by
    linarith
  have hA0 : 0 ≤ 7/4 * (e1 * N) := by have := mul_nonneg he1 hN0.le; linarith
  have hB0 : 0 ≤ 7/4 * (7/2 * (e1 * N) + (2 * (e2 * N) + e3 * N)) := by
    have := mul_nonneg he1 hN0.le; have := mul_nonneg he2 hN0.le; have := mul_nonneg he3 hN0.le
    linarith
  have q1 := pow_le_pow_left₀ hA0
    (mul_le_mul_of_nonneg_left hεf (by norm_num : (0:ℝ) ≤ 7/4)) 2
  have q2 := pow_le_pow_left₀ hB0
    (mul_le_mul_of_nonneg_left hX (by norm_num : (0:ℝ) ≤ 7/4)) 2
  nlinarith only [q1, q2, sq_nonneg n]

/-- Claim L894: `statement` holds. -/
theorem claim : statement := by
  intro D _ hD5 hcop p hp1 hp2
  have h2 := two_mul_inv hcop
  have h3 := three_mul_inv hcop
  refine ⟨fun z hz => ⟨fun f hf => H0_inv h2 h3 p (by linarith) (by linarith) z hz f hf,
    upper_main D hD5 hcop p hp1 hp2 z hz⟩, ?_, ?_⟩
  · intro hD
    have hD0 : (0:ℝ) < D := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne D)
    have hlog : ((4:ℕ):ℝ) ≤ Real.logb 6 D := by
      rw [Real.le_logb_iff_rpow_le (by norm_num) hD0, Real.rpow_natCast]
      exact_mod_cast hD
    push_cast at hlog
    have hT2 : 2 ≤ ⌊Real.logb 6 D / 2⌋₊ := Nat.le_floor (by push_cast; linarith)
    have h36 : 36 ^ ⌊Real.logb 6 D / 2⌋₊ ≤ D := by
      have hT : (⌊Real.logb 6 D / 2⌋₊ : ℝ) ≤ Real.logb 6 D / 2 :=
        Nat.floor_le (by linarith)
      have h1 : ((2 * ⌊Real.logb 6 D / 2⌋₊ : ℕ) : ℝ) ≤ Real.logb 6 D := by push_cast; linarith
      rw [Real.le_logb_iff_rpow_le (by norm_num) hD0, Real.rpow_natCast, pow_mul] at h1
      norm_num at h1
      exact_mod_cast h1
    exact lower_core D hcop p hp1 hp2 _ hT2
      (le_trans (thirteen_bound _ (by omega)) h36)
  · intro c hc
    set N := ⌈2500 / (1 - c)⌉₊ + 2 with hNdef
    have hN : 2 ≤ N := by omega
    have hc1 : 0 < 1 - c := by linarith
    have hNr : 2500 / (1 - c) < N := by
      have := Nat.le_ceil (2500 / (1 - c)); rw [hNdef]; push_cast; linarith
    have hN2 : 2500 / (N:ℝ) ^ 2 < 1 - c := by
      have hN0 : (2:ℝ) ≤ N := by exact_mod_cast hN
      rw [div_lt_iff₀ hc1] at hNr
      rw [div_lt_iff₀ (by positivity)]
      nlinarith
    have hmod : (36 ^ N + 1) % 6 = 1 := by
      obtain ⟨k, hk⟩ : ∃ k, N = k + 1 := ⟨N - 1, by omega⟩
      rw [hk, pow_succ]; omega
    have hcop' : Nat.Coprime (36 ^ N + 1) 6 := by
      show Nat.gcd (36 ^ N + 1) 6 = 1
      rw [Nat.gcd_comm, Nat.gcd_rec, hmod]; rfl
    refine ⟨36 ^ N + 1, inferInstance, ?_, hcop', ?_⟩
    · have : 36 ≤ 36 ^ N := Nat.le_self_pow (by omega) 36
      omega
    · have := lower_core (36 ^ N + 1) hcop' p hp1 hp2 N hN
        (le_trans (thirteen_bound N (by omega)) (Nat.le_succ _))
      linarith

end Collatz.L894
