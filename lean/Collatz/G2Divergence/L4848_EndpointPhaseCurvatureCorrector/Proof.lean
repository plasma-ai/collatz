/-
Collatz/G2Divergence/L4848_EndpointPhaseCurvatureCorrector/Proof.lean --
proof of claim L4848.

Wiki claim: wiki/theory/g2_divergence/L4848_endpoint_phase_curvature_corrector
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Scalar algebra: `alpha` solves `y a^2 - (y + 2) a + 1 = 0` and
  `alpha (y + 2 + D y) = 2` (`alpha_quad`, `alpha_mul`); `factor_scalar` is
  the exact endpoint factorization at a point of modulus one, and
  `beta_scalar` bounds `|beta| <= sqrt 2 - 1` through `r + 1/r >= 2 sqrt 2`.
* Harmonic expansion: `hasSum_sterm` is the Taylor series of the logarithm,
  `sterm_tail` its tail after `H` terms at modulus at most `1/2`; with
  `half_pow_ceilLog` and `wt_sum` (the weight `1/(N+1)^2` sums to at most 2)
  this gives the pointwise and integrated truncation errors
  (`trunc_bound`, `part_trunc_pointwise`, `part_trunc_integral`).
* Rational weights: `catS` is the Catalan generating function, with
  `catS = 1 + z catS^2` (`catS_eq`, by the Cauchy product and
  `catalan_succ'`) and `alpha (y + 2) = catS (y/(y+2)^2)` (`alpha_eq_catS`);
  `alpha_sub_alphaJ` bounds the positive geometric tail.
* Potential: `hasDerivAt_Phi` differentiates `Phi`; `corr_bounds` bounds the
  corrector by monotonicity (`corr_monotone`) and its limit
  (`corr_tendsto`); `BPhi_nonneg` follows from `alpha_antitone` and the mean
  value theorem.
* Identity and weight replacement: `Ydiff` and `alpha_Ydiff` give the
  pointwise increment, `part_identity` integrates it, and `weight_err`
  with `Ydiff_abs` bounds each weight-replacement error by `2^(-J_N)`.
* `claim` assembles the eleven clauses of `statement`.
-/
import Collatz.G2Divergence.L4848_EndpointPhaseCurvatureCorrector.Statement

namespace Collatz.L4848

open MeasureTheory

theorem D_nonneg (y : ℝ) : 0 ≤ D y := Real.sqrt_nonneg _

theorem D_sq (y : ℝ) : D y ^ 2 = y ^ 2 + 4 := Real.sq_sqrt (by positivity)

theorem D_gt (y : ℝ) (hy : 0 ≤ y) : y < D y := by
  have h := D_sq y
  have h0 := D_nonneg y
  nlinarith

theorem D_pos (y : ℝ) : 0 < D y := Real.sqrt_pos.2 (by positivity)

theorem denom_pos (y : ℝ) (hy : 0 ≤ y) : 0 < y + 2 + D y := by
  have := D_nonneg y; linarith

theorem alpha_pos (y : ℝ) (hy : 0 ≤ y) : 0 < alpha y :=
  div_pos (by norm_num) (denom_pos y hy)

theorem alpha_mul (y : ℝ) (hy : 0 ≤ y) : alpha y * (y + 2 + D y) = 2 := by
  unfold alpha
  exact div_mul_cancel₀ _ (denom_pos y hy).ne'

theorem alpha_quad (y : ℝ) (hy : 0 ≤ y) :
    y * alpha y ^ 2 - (y + 2) * alpha y + 1 = 0 := by
  have h := alpha_mul y hy
  have hD := D_sq y
  have hS := (denom_pos y hy).ne'
  have ha : alpha y = 2 / (y + 2 + D y) := rfl
  rw [ha]
  field_simp
  nlinarith [hD]

theorem alpha_le_one_div (y : ℝ) (hy : 0 ≤ y) : alpha y ≤ 1 / (y + 2) * 2 := by
  have h := alpha_mul y hy
  have hD := D_nonneg y
  have hp := alpha_pos y hy
  rw [div_mul_eq_mul_div, le_div_iff₀ (by linarith)]
  nlinarith

/-- the endpoint factorization at a complex point of modulus one -/
theorem factor_scalar (Fv mv : ℂ) (hm : ‖mv‖ = 1) :
    1 + ‖Fv + mv‖ ^ 2 =
      (alpha (‖Fv‖ ^ 2))⁻¹ *
        ‖1 + mv * ((alpha (‖Fv‖ ^ 2) : ℂ) * (starRingEnd ℂ) Fv)‖ ^ 2 := by
  set a := alpha (‖Fv‖ ^ 2) with ha
  have hy : (0 : ℝ) ≤ ‖Fv‖ ^ 2 := by positivity
  have hq := alpha_quad _ hy
  have hpos := alpha_pos _ hy
  rw [← ha] at hq hpos
  rw [inv_mul_eq_div, eq_div_iff hpos.ne']
  have e1 : ‖Fv + mv‖ ^ 2 = ‖Fv‖ ^ 2 + ‖mv‖ ^ 2 + 2 * (Fv * (starRingEnd ℂ) mv).re := by
    rw [Complex.sq_norm, Complex.sq_norm, Complex.sq_norm, Complex.normSq_add]
  have e2 : ‖1 + mv * ((a : ℂ) * (starRingEnd ℂ) Fv)‖ ^ 2 =
      1 + ‖mv‖ ^ 2 * a ^ 2 * ‖Fv‖ ^ 2 + 2 * a * (Fv * (starRingEnd ℂ) mv).re := by
    rw [Complex.sq_norm, Complex.normSq_add]
    simp [Complex.mul_re, Complex.normSq_mul, Complex.sq_norm, Complex.mul_im]
    ring
  rw [e1, e2, hm]
  nlinarith [hq]

theorem sqrt2_bounds : 0.4 < Real.sqrt 2 - 1 ∧ Real.sqrt 2 - 1 < 1 / 2 := by
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have h0 := Real.sqrt_nonneg 2
  constructor <;> nlinarith

theorem beta_scalar (Fv : ℂ) :
    ‖(alpha (‖Fv‖ ^ 2) : ℂ) * (starRingEnd ℂ) Fv‖ ≤ Real.sqrt 2 - 1 := by
  have hy : (0 : ℝ) ≤ ‖Fv‖ ^ 2 := by positivity
  have hq := alpha_quad _ hy
  have hpos := alpha_pos _ hy
  have hmul := alpha_mul _ hy
  have hD := D_nonneg (‖Fv‖ ^ 2)
  set a := alpha (‖Fv‖ ^ 2)
  set r := ‖Fv‖ with hr
  have hr0 : 0 ≤ r := norm_nonneg _
  rw [norm_mul, Complex.norm_real, Complex.norm_conj, Real.norm_of_nonneg hpos.le]
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs := sqrt2_bounds
  have hlow : 2 * Real.sqrt 2 * r ≤ r ^ 2 + 2 := by
    nlinarith [sq_nonneg (r - Real.sqrt 2)]
  have hb1 : a * r < 1 := by
    have : a * (r ^ 2 + 2) ≤ 2 := by nlinarith
    nlinarith [sq_nonneg (r - 1), mul_nonneg hr0 hpos.le]
  have hb2 : (a * r) ^ 2 + 1 = (r ^ 2 + 2) * a := by nlinarith
  have hb3 : 2 * Real.sqrt 2 * (a * r) ≤ (a * r) ^ 2 + 1 := by
    rw [hb2]; nlinarith
  by_contra hcon
  have hcon := not_le.1 hcon
  nlinarith

/-- the `k`-th term of the logarithm series, as a function of `w = m_N beta_N` -/
noncomputable def sterm (w : ℂ) (k : ℕ) : ℂ := (-1) ^ k * w ^ (k + 1) / ((k : ℂ) + 1)

theorem sterm_norm_le (w : ℂ) (k : ℕ) : ‖sterm w k‖ ≤ ‖w‖ ^ (k + 1) := by
  unfold sterm
  rw [norm_div, norm_mul, norm_pow, norm_neg, norm_one, one_pow, one_mul, norm_pow]
  have : (1 : ℝ) ≤ ‖((k : ℂ) + 1)‖ := by
    have : ((k : ℂ) + 1) = ((k + 1 : ℕ) : ℂ) := by push_cast; ring
    rw [this, Complex.norm_natCast]; exact_mod_cast Nat.succ_pos k
  exact div_le_self (by positivity) this

theorem hasSum_sterm (w : ℂ) (hw : ‖w‖ < 1) : HasSum (sterm w) (Complex.log (1 + w)) := by
  have h := Complex.hasSum_taylorSeries_log hw
  have h' := (hasSum_nat_add_iff (f := fun n : ℕ => (-1) ^ (n + 1) * w ^ n / (n : ℂ)) 1).2
    (by simpa using h)
  convert h' using 2 with k
  unfold sterm
  push_cast
  rw [pow_add (-1 : ℂ) k 2]
  ring

theorem sterm_tail (w : ℂ) (hw : ‖w‖ ≤ 1 / 2) (H : ℕ) :
    ‖Complex.log (1 + w) - ∑ k ∈ Finset.range H, sterm w k‖ ≤ (1 / 2) ^ H := by
  have hs : HasSum (sterm w) (Complex.log (1 + w)) := hasSum_sterm w (by linarith)
  have hsum : Summable (sterm w) := hs.summable
  have h1 := hsum.sum_add_tsum_nat_add H
  rw [hs.tsum_eq] at h1
  have h2 : Complex.log (1 + w) - ∑ k ∈ Finset.range H, sterm w k =
      ∑' k, sterm w (k + H) := by rw [← h1]; ring
  rw [h2]
  have hg : Summable (fun k : ℕ => ((1 : ℝ) / 2) ^ (k + H + 1)) := by
    have := (summable_geometric_two).mul_right ((1 / 2 : ℝ) ^ (H + 1))
    convert this using 2 with k
    rw [← pow_add]; ring_nf
  have hle : ∀ k, ‖sterm w (k + H)‖ ≤ ((1 : ℝ) / 2) ^ (k + H + 1) := fun k =>
    (sterm_norm_le w (k + H)).trans (pow_le_pow_left₀ (norm_nonneg _) hw _)
  calc ‖∑' k, sterm w (k + H)‖ ≤ ∑' k, ‖sterm w (k + H)‖ := norm_tsum_le_tsum_norm
        (hg.of_nonneg_of_le (fun _ => norm_nonneg _) hle)
    _ ≤ ∑' k : ℕ, ((1 : ℝ) / 2) ^ (k + H + 1) :=
        Summable.tsum_le_tsum hle (hg.of_nonneg_of_le (fun _ => norm_nonneg _) hle) hg
    _ = (1 / 2) ^ H := by
        have : ∀ k : ℕ, ((1 : ℝ) / 2) ^ (k + H + 1) = (1 / 2) ^ H * ((1 / 2) ^ k * (1 / 2)) := by
          intro k; ring
        simp_rw [this]
        rw [tsum_mul_left, tsum_mul_right, tsum_geometric_two]
        ring

theorem e_norm (x : ℝ) : ‖e x‖ = 1 := by
  unfold e
  rw [Complex.norm_exp]
  simp

theorem e_ne_zero (x : ℝ) : e x ≠ 0 := by
  intro h
  have := e_norm x
  rw [h] at this
  simp at this

theorem continuous_e : Continuous e := by
  unfold e
  fun_prop

theorem continuous_e_fst : Continuous fun p : ℝ × ℝ => e p.1 := continuous_e.comp continuous_fst

theorem continuous_e_snd : Continuous fun p : ℝ × ℝ => e p.2 := continuous_e.comp continuous_snd

theorem continuous_e_zpow (n : ℤ) : Continuous fun p : ℝ × ℝ => e p.2 ^ n :=
  continuous_e_snd.zpow₀ n (fun _ => Or.inl (e_ne_zero _))

theorem continuous_F (x : ℕ → ℤ) (N : ℕ) : Continuous (F x N) := by
  unfold F
  refine continuous_finsetSum _ fun t _ => ?_
  exact (continuous_e_fst.pow t).mul (continuous_e_zpow (x t))

theorem continuous_m (x : ℕ → ℤ) (N : ℕ) : Continuous (m x N) := by
  unfold m
  exact (continuous_e_fst.pow N).mul (continuous_e_zpow (x N))

theorem m_norm (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : ‖m x N p‖ = 1 := by
  unfold m
  rw [norm_mul, norm_pow, norm_zpow, e_norm, e_norm]
  simp

theorem D_abs (y : ℝ) : |y| ≤ D y := by
  unfold D
  exact Real.abs_le_sqrt (by nlinarith)

theorem denom_pos' (y : ℝ) : 0 < y + 2 + D y := by
  have := D_abs y
  have := neg_abs_le y
  linarith

theorem continuous_D : Continuous D := by
  unfold D
  fun_prop

theorem continuous_alpha : Continuous alpha := by
  unfold alpha
  have := continuous_D
  exact continuous_const.div (by fun_prop) (fun y => (denom_pos' y).ne')

theorem continuous_Phi : Continuous Phi := by
  unfold Phi
  have := continuous_D
  refine Continuous.add (by fun_prop) ?_
  refine Continuous.log (by fun_prop) (fun y => ?_)
  have := D_nonneg y
  positivity

theorem continuous_BPhi : Continuous fun q : ℝ × ℝ => BPhi q.1 q.2 := by
  unfold BPhi
  have := continuous_Phi
  have := continuous_alpha
  fun_prop

theorem continuous_Y (x : ℕ → ℤ) (N : ℕ) : Continuous (Y x N) := by
  unfold Y
  have := continuous_F x N
  fun_prop

theorem continuous_beta (x : ℕ → ℤ) (N : ℕ) : Continuous (beta x N) := by
  unfold beta
  have := continuous_F x N
  have := continuous_alpha.comp (continuous_Y x N)
  fun_prop

theorem Y_nonneg (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : 0 ≤ Y x N p := by
  unfold Y; positivity

theorem continuous_alphaJ (x : ℕ → ℤ) (N J : ℕ) :
    Continuous fun p => alphaJ J (Y x N p) := by
  unfold alphaJ
  refine continuous_finsetSum _ fun j _ => ?_
  have := continuous_Y x N
  refine Continuous.div (by fun_prop) (by fun_prop) (fun p => ?_)
  have := Y_nonneg x N p
  positivity

theorem isCompact_torus : IsCompact torus := isCompact_Icc.prod isCompact_Icc

theorem integrableOn_of_continuous {E : Type} [NormedAddCommGroup E] {f : ℝ × ℝ → E}
    (hf : Continuous f) : IntegrableOn f torus := hf.continuousOn.integrableOn_compact isCompact_torus

theorem volume_torus : volume torus = 1 := by
  unfold torus
  rw [Measure.volume_eq_prod, Measure.prod_prod]
  simp

theorem cat_eq (j : ℕ) : cat j = (catalan j : ℝ) := by
  unfold cat
  rw [catalan_eq_centralBinom_div, Nat.cast_div (Nat.succ_dvd_centralBinom j)
    (by positivity)]
  simp [Nat.centralBinom_eq_two_mul_choose]

theorem cat_nonneg (j : ℕ) : 0 ≤ cat j := by
  unfold cat; positivity

theorem cat_le (j : ℕ) : cat j ≤ 4 ^ j := by
  unfold cat
  have h : ((2 * j).choose j : ℝ) ≤ 4 ^ j := by
    have := Nat.choose_le_two_pow (2 * j) j
    have h4 : (2 : ℝ) ^ (2 * j) = 4 ^ j := by rw [pow_mul]; norm_num
    rw [← h4]; exact_mod_cast this
  calc ((2 * j).choose j : ℝ) / (j + 1) ≤ ((2 * j).choose j : ℝ) :=
        div_le_self (by positivity) (by linarith [(Nat.cast_nonneg j : (0:ℝ) ≤ j)])
    _ ≤ 4 ^ j := h

theorem cat_succ (j : ℕ) :
    cat (j + 1) = ∑ ij ∈ Finset.HasAntidiagonal.antidiagonal j, cat ij.1 * cat ij.2 := by
  rw [cat_eq, catalan_succ']
  push_cast
  simp [cat_eq]

theorem cat_term_le (z : ℝ) (hz0 : 0 ≤ z) (hz : z ≤ 1 / 8) (j : ℕ) :
    cat j * z ^ j ≤ (1 / 2) ^ j := by
  calc cat j * z ^ j ≤ 4 ^ j * z ^ j :=
        mul_le_mul_of_nonneg_right (cat_le j) (by positivity)
    _ = (4 * z) ^ j := by rw [mul_pow]
    _ ≤ (1 / 2) ^ j := pow_le_pow_left₀ (by positivity) (by linarith) j

theorem cat_summable (z : ℝ) (hz0 : 0 ≤ z) (hz : z ≤ 1 / 8) :
    Summable fun j => cat j * z ^ j :=
  summable_geometric_two.of_nonneg_of_le (fun j => mul_nonneg (cat_nonneg j) (by positivity))
    (cat_term_le z hz0 hz)

/-- the Catalan generating function -/
noncomputable def catS (z : ℝ) : ℝ := ∑' j, cat j * z ^ j

theorem catS_eq (z : ℝ) (hz0 : 0 ≤ z) (hz : z ≤ 1 / 8) : catS z = 1 + z * catS z ^ 2 := by
  have hs := cat_summable z hz0 hz
  have hn : Summable fun j => ‖cat j * z ^ j‖ := by
    simpa only [Real.norm_eq_abs] using hs.abs
  have hsq : catS z ^ 2 = ∑' n, ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n,
      (cat kl.1 * z ^ kl.1) * (cat kl.2 * z ^ kl.2) := by
    rw [pow_two]
    exact tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hn hn
  have hterm : ∀ n, ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n,
      (cat kl.1 * z ^ kl.1) * (cat kl.2 * z ^ kl.2) = cat (n + 1) * z ^ n := by
    intro n
    rw [cat_succ, Finset.sum_mul]
    refine Finset.sum_congr rfl fun kl hkl => ?_
    have := Finset.HasAntidiagonal.mem_antidiagonal.1 hkl
    rw [← this, pow_add]; ring
  simp_rw [hterm] at hsq
  have h1 : z * catS z ^ 2 = ∑' n, cat (n + 1) * z ^ (n + 1) := by
    rw [hsq, ← tsum_mul_left]
    refine tsum_congr fun n => ?_
    ring
  have h2 : catS z = cat 0 * z ^ 0 + ∑' n, cat (n + 1) * z ^ (n + 1) := by
    unfold catS
    exact hs.tsum_eq_zero_add
  rw [h1, h2]
  simp [cat]

theorem catS_le (z : ℝ) (hz0 : 0 ≤ z) (hz : z ≤ 1 / 8) : catS z ≤ 2 := by
  have := (cat_summable z hz0 hz).tsum_le_tsum (cat_term_le z hz0 hz) summable_geometric_two
  rw [tsum_geometric_two] at this
  exact this

theorem alpha_eq_catS (y : ℝ) (hy : 0 ≤ y) :
    alpha y * (y + 2) = catS (y / (y + 2) ^ 2) := by
  have hy2 : (0 : ℝ) < y + 2 := by linarith
  have hz0 : 0 ≤ y / (y + 2) ^ 2 := by positivity
  have hz : y / (y + 2) ^ 2 ≤ 1 / 8 := by
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    nlinarith [sq_nonneg (y - 2)]
  set z := y / (y + 2) ^ 2 with hzdef
  set S := catS z with hS
  have hSe := catS_eq z hz0 hz
  have hSle := catS_le z hz0 hz
  rw [← hS] at hSe hSle
  set a := alpha y * (y + 2) with ha
  have hq := alpha_quad y hy
  have hmul := alpha_mul y hy
  have hD := D_nonneg y
  have hap := alpha_pos y hy
  have hale : a ≤ 2 := by nlinarith
  have ha0 : 0 ≤ a := by positivity
  have hae : a = 1 + z * a ^ 2 := by
    have : z * a ^ 2 = y * alpha y ^ 2 := by
      rw [hzdef, ha]; field_simp
    rw [this]; nlinarith
  have hS0 : 0 ≤ S := by
    have : 0 ≤ catS z := tsum_nonneg fun j => mul_nonneg (cat_nonneg j) (by positivity)
    exact this
  have key : (S - a) * (z * (S + a) - 1) = 0 := by nlinarith
  rcases mul_eq_zero.1 key with h | h
  · linarith
  · nlinarith

theorem alpha_sub_alphaJ (J : ℕ) (y : ℝ) (hy : 0 ≤ y) :
    0 ≤ alpha y - alphaJ J y ∧ alpha y - alphaJ J y ≤ 1 / 2 ^ J / (y + 2) := by
  have hy2 : (0 : ℝ) < y + 2 := by linarith
  have hz0 : 0 ≤ y / (y + 2) ^ 2 := by positivity
  have hz : y / (y + 2) ^ 2 ≤ 1 / 8 := by
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    nlinarith [sq_nonneg (y - 2)]
  set z := y / (y + 2) ^ 2 with hzdef
  have hsum := cat_summable z hz0 hz
  have h1 : alphaJ J y = (∑ j ∈ Finset.range (J + 1), cat j * z ^ j) / (y + 2) := by
    unfold alphaJ
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hzdef, div_pow, ← pow_mul, pow_succ]
    field_simp
  have h2 : alpha y = catS z / (y + 2) := by
    rw [← alpha_eq_catS y hy]; field_simp
  have h3 := hsum.sum_add_tsum_nat_add (J + 1)
  have htail : catS z - ∑ j ∈ Finset.range (J + 1), cat j * z ^ j =
      ∑' k, cat (k + (J + 1)) * z ^ (k + (J + 1)) := by
    unfold catS; linarith [h3]
  have hsum' : Summable fun k => cat (k + (J + 1)) * z ^ (k + (J + 1)) :=
    (summable_nat_add_iff (f := fun j => cat j * z ^ j) (J + 1)).2 hsum
  have hnn : 0 ≤ ∑' k, cat (k + (J + 1)) * z ^ (k + (J + 1)) :=
    tsum_nonneg fun k => mul_nonneg (cat_nonneg _) (by positivity)
  have hup : ∑' k, cat (k + (J + 1)) * z ^ (k + (J + 1)) ≤ 1 / 2 ^ J := by
    have hg : Summable fun k : ℕ => ((1 : ℝ) / 2) ^ (k + (J + 1)) := by
      have := (summable_geometric_two).mul_right ((1 / 2 : ℝ) ^ (J + 1))
      convert this using 2 with k
      rw [← pow_add]
    calc ∑' k, cat (k + (J + 1)) * z ^ (k + (J + 1))
        ≤ ∑' k : ℕ, ((1 : ℝ) / 2) ^ (k + (J + 1)) :=
          hsum'.tsum_le_tsum (fun k => cat_term_le z hz0 hz _) hg
      _ = 1 / 2 ^ J := by
          have : ∀ k : ℕ, ((1 : ℝ) / 2) ^ (k + (J + 1)) =
              (1 / 2) ^ J * ((1 / 2) ^ k * (1 / 2)) := by
            intro k; ring
          simp_rw [this]
          rw [tsum_mul_left, tsum_mul_right, tsum_geometric_two, one_div_pow]
          ring
  have hdiff : alpha y - alphaJ J y =
      (∑' k, cat (k + (J + 1)) * z ^ (k + (J + 1))) / (y + 2) := by
    rw [h1, h2, ← htail]; ring
  rw [hdiff]
  exact ⟨by positivity, div_le_div_of_nonneg_right hup hy2.le⟩

theorem hasDerivAt_D (y : ℝ) : HasDerivAt D (y / D y) y := by
  have h1 : HasDerivAt (fun y : ℝ => y ^ 2 + 4) (2 * y) y := by
    simpa using (hasDerivAt_pow 2 y).add_const 4
  have h2 := h1.sqrt (by positivity)
  have hD : D y ≠ 0 := (D_pos y).ne'
  refine HasDerivAt.congr_deriv (f := D) h2 ?_
  have hDe : D y = Real.sqrt (y ^ 2 + 4) := rfl
  rw [← hDe]
  field_simp

theorem hasDerivAt_Phi (y : ℝ) : HasDerivAt Phi (alpha y) y := by
  have hD := hasDerivAt_D y
  have hDp := D_pos y
  have h1 : HasDerivAt (fun y => (y - D y + 2) / 2) ((1 - y / D y) / 2) y :=
    (((hasDerivAt_id y).sub hD).add_const 2).div_const 2
  have h2 : HasDerivAt (fun y => Real.log ((D y + 2) / 4)) ((y / D y / 4) / ((D y + 2) / 4)) y :=
    (((hD.add_const 2).div_const 4).log (by positivity))
  have h3 := h1.add h2
  refine HasDerivAt.congr_deriv (f := Phi) h3 ?_
  have hs := (denom_pos' y).ne'
  have hsq := D_sq y
  have hD0 := hDp.ne'
  have hD2 : D y + 2 ≠ 0 := by positivity
  unfold alpha
  field_simp
  nlinarith [hsq]

theorem alpha_antitone : AntitoneOn alpha (Set.Ici 0) := by
  intro a ha b hb hab
  have ha' : (0 : ℝ) ≤ a := ha
  have hb' : (0 : ℝ) ≤ b := hb
  unfold alpha
  have hDm : D a ≤ D b := by
    unfold D
    exact Real.sqrt_le_sqrt (by nlinarith)
  exact div_le_div_of_nonneg_left (by norm_num) (denom_pos a ha') (by linarith)

theorem BPhi_nonneg (y z : ℝ) (hy : 0 ≤ y) (hz : 0 ≤ z) : 0 ≤ BPhi y z := by
  unfold BPhi
  have hc : Continuous Phi := continuous_Phi
  rcases lt_trichotomy y z with h | h | h
  · obtain ⟨c, hc1, hc2⟩ := exists_hasDerivAt_eq_slope Phi alpha h hc.continuousOn
      (fun c _ => hasDerivAt_Phi c)
    have hc0 : (0 : ℝ) ≤ c := by linarith [hc1.1]
    have : alpha c ≤ alpha y := alpha_antitone hy hc0 hc1.1.le
    rw [eq_div_iff (by linarith)] at hc2
    nlinarith
  · subst h; simp
  · obtain ⟨c, hc1, hc2⟩ := exists_hasDerivAt_eq_slope Phi alpha h hc.continuousOn
      (fun c _ => hasDerivAt_Phi c)
    have hc0 : (0 : ℝ) ≤ c := by linarith [hc1.1]
    have : alpha y ≤ alpha c := alpha_antitone hc0 hy hc1.2.le
    rw [eq_div_iff (by linarith)] at hc2
    nlinarith

/-- the corrector `log(1 + y) - Phi(y)` -/
noncomputable def corr (y : ℝ) : ℝ := Real.log (1 + y) - Phi y

theorem D_zero : D 0 = 2 := by
  unfold D
  rw [show ((0 : ℝ) ^ 2 + 4) = 2 ^ 2 by norm_num]
  exact Real.sqrt_sq (by norm_num)

theorem corr_zero : corr 0 = 0 := by
  unfold corr Phi
  rw [D_zero]
  norm_num

theorem corr_monotone : MonotoneOn corr (Set.Ici 0) := by
  have hcont : ContinuousOn corr (Set.Ici 0) := by
    unfold corr
    refine ContinuousOn.sub ?_ continuous_Phi.continuousOn
    refine ContinuousOn.log (by fun_prop) (fun y hy => ?_)
    have : (0 : ℝ) ≤ y := hy
    linarith
  refine monotoneOn_of_hasDerivWithinAt_nonneg (convex_Ici 0) hcont
    (f' := fun y => 1 / (1 + y) - alpha y) (fun y hy => ?_) (fun y hy => ?_)
  · rw [interior_Ici] at hy
    have hy' : (0 : ℝ) < y := hy
    have h1 : HasDerivAt (fun y : ℝ => Real.log (1 + y)) (1 / (1 + y)) y := by
      have := ((hasDerivAt_id y).const_add 1).log (by simp; linarith)
      simpa using this
    exact (h1.sub (hasDerivAt_Phi y)).hasDerivWithinAt
  · rw [interior_Ici] at hy
    have hy' : (0 : ℝ) < y := hy
    have hD := D_gt y hy'.le
    have hm := alpha_mul y hy'.le
    have hp := alpha_pos y hy'.le
    rw [sub_nonneg, le_div_iff₀ (by linarith)]
    nlinarith

theorem corr_tendsto : Filter.Tendsto corr Filter.atTop (nhds (Real.log 4 - 1)) := by
  -- y - D y -> 0
  have hA : Filter.Tendsto (fun y => y - D y) Filter.atTop (nhds 0) := by
    have h : Filter.Tendsto (fun y : ℝ => -4 / (y + D y)) Filter.atTop (nhds 0) := by
      refine Filter.Tendsto.div_atTop tendsto_const_nhds ?_
      refine Filter.tendsto_atTop_mono' _ ?_ Filter.tendsto_id
      filter_upwards [Filter.eventually_ge_atTop 0] with y hy
      have := D_nonneg y
      simp only [id]; linarith
    refine h.congr' ?_
    filter_upwards [Filter.eventually_ge_atTop 0] with y hy
    have hs : y + D y ≠ 0 := by have := D_gt y hy; linarith
    have := D_sq y
    field_simp
    nlinarith
  -- (D y + 2) / (1 + y) -> 1
  have hB : Filter.Tendsto (fun y => (D y + 2) / (1 + y)) Filter.atTop (nhds 1) := by
    have h1 : Filter.Tendsto (fun y => (D y - y + 1) / (1 + y)) Filter.atTop (nhds 0) := by
      have hn : Filter.Tendsto (fun y => D y - y + 1) Filter.atTop (nhds 1) := by
        have := hA.neg.add_const 1
        rw [neg_zero, zero_add] at this
        exact this.congr (fun y => by ring)
      refine Filter.Tendsto.div_atTop hn ?_
      · exact Filter.tendsto_atTop_add_const_left _ _ Filter.tendsto_id
    have := h1.const_add 1
    simp only [add_zero] at this
    refine this.congr' ?_
    filter_upwards [Filter.eventually_ge_atTop 0] with y hy
    have : (1 + y) ≠ 0 := by linarith
    field_simp
    ring
  have hC : Filter.Tendsto (fun y => 4 * ((1 + y) / (D y + 2))) Filter.atTop (nhds 4) := by
    have := (hB.inv₀ one_ne_zero).const_mul 4
    simp only [inv_one, mul_one] at this
    refine this.congr (fun y => ?_)
    rw [inv_div]
  have hL : Filter.Tendsto (fun y => Real.log (4 * ((1 + y) / (D y + 2))) - (y - D y + 2) / 2)
      Filter.atTop (nhds (Real.log 4 - (0 + 2) / 2)) := by
    refine Filter.Tendsto.sub ((Real.continuousAt_log (by norm_num)).tendsto.comp hC) ?_
    exact ((hA.add_const 2).div_const 2)
  have hL' : Filter.Tendsto (fun y => Real.log (4 * ((1 + y) / (D y + 2))) - (y - D y + 2) / 2)
      Filter.atTop (nhds (Real.log 4 - 1)) := by
    convert hL using 2; norm_num
  refine hL'.congr' ?_
  filter_upwards [Filter.eventually_ge_atTop 0] with y hy
  have h1 : (0 : ℝ) < 1 + y := by linarith
  have h2 : (0 : ℝ) < D y + 2 := by have := D_nonneg y; linarith
  unfold corr Phi
  have : 4 * ((1 + y) / (D y + 2)) = (1 + y) / ((D y + 2) / 4) := by
    field_simp
  rw [this, Real.log_div h1.ne' (by positivity)]
  ring

theorem corr_bounds (y : ℝ) (hy : 0 ≤ y) :
    0 ≤ Real.log (1 + y) - Phi y ∧ Real.log (1 + y) - Phi y ≤ Real.log 4 - 1 := by
  refine ⟨?_, ?_⟩
  · have := corr_monotone (Set.mem_Ici.2 le_rfl) (Set.mem_Ici.2 hy) hy
    rw [corr_zero] at this
    exact this
  · refine ge_of_tendsto corr_tendsto ?_
    filter_upwards [Filter.eventually_ge_atTop y] with t ht
    exact corr_monotone (Set.mem_Ici.2 hy) (Set.mem_Ici.2 (hy.trans ht)) ht

theorem two_pow_ceilLog (N : ℕ) : ((N : ℝ) + 1) ≤ 2 ^ ceilLog N := by
  have hpos : (0 : ℝ) < (N : ℝ) + 1 := by positivity
  have h1 : Real.logb 2 ((N : ℝ) + 1) ≤ (ceilLog N : ℝ) := Nat.le_ceil _
  calc ((N : ℝ) + 1) = (2 : ℝ) ^ Real.logb 2 ((N : ℝ) + 1) := (Real.rpow_logb (by norm_num)
        (by norm_num) hpos).symm
    _ ≤ (2 : ℝ) ^ (ceilLog N : ℝ) :=
        Real.rpow_le_rpow_of_exponent_le (by norm_num) h1
    _ = 2 ^ ceilLog N := Real.rpow_natCast _ _

/-- the summable weight `1/(N+1)^2` -/
noncomputable def wt (N : ℕ) : ℝ := 1 / ((N : ℝ) + 1) ^ 2

theorem half_pow_ceilLog (N : ℕ) : (1 / 2 : ℝ) ^ (2 * ceilLog N) ≤ wt N := by
  unfold wt
  have h := two_pow_ceilLog N
  have h0 : (0 : ℝ) < (N : ℝ) + 1 := by positivity
  have h1 : (1 / 2 : ℝ) ^ (2 * ceilLog N) = 1 / ((2 : ℝ) ^ ceilLog N) ^ 2 := by
    rw [one_div_pow, ← pow_mul, mul_comm]
  rw [h1]
  exact one_div_le_one_div_of_le (by positivity) (pow_le_pow_left₀ h0.le h 2)

theorem wt_sum (K : ℕ) : ∑ N ∈ Finset.range K, wt N ≤ 2 - 2 / ((K : ℝ) + 1) := by
  induction K with
  | zero => norm_num
  | succ K ih =>
    rw [Finset.sum_range_succ]
    have h : wt K ≤ 2 / ((K : ℝ) + 1) - 2 / (((K + 1 : ℕ) : ℝ) + 1) := by
      unfold wt
      push_cast
      rw [div_sub_div _ _ (by positivity) (by positivity), div_le_div_iff₀ (by positivity)
        (by positivity)]
      nlinarith [sq_nonneg (K : ℝ), (Nat.cast_nonneg K : (0 : ℝ) ≤ K)]
    linarith

theorem wt_sum_le (K : ℕ) : ∑ N ∈ Finset.range K, wt N ≤ 2 := by
  have := wt_sum K
  have : 0 ≤ 2 / ((K : ℝ) + 1) := by positivity
  linarith

theorem abs_integral_le (f : ℝ × ℝ → ℝ) (C : ℝ) (h : ∀ p, |f p| ≤ C) :
    |∫ p in torus, f p| ≤ C := by
  have h1 := MeasureTheory.norm_setIntegral_le_of_norm_le_const (μ := volume) (s := torus)
    (f := f) (C := C) (by rw [volume_torus]; exact ENNReal.one_lt_top) (fun p _ => h p)
  have h2 : volume.real torus = 1 := by simp [Measure.real, volume_torus]
  rw [h2, mul_one, Real.norm_eq_abs] at h1
  exact h1

theorem mbeta_norm (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) :
    ‖m x N p * beta x N p‖ ≤ Real.sqrt 2 - 1 := by
  rw [norm_mul, m_norm, one_mul]
  exact beta_scalar _

theorem mbeta_half (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : ‖m x N p * beta x N p‖ ≤ 1 / 2 :=
  (mbeta_norm x N p).trans (by linarith [sqrt2_bounds.2])

theorem mbeta_lt (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : ‖m x N p * beta x N p‖ < 1 := by
  linarith [mbeta_half x N p]

theorem harmTerm_eq (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) (k : ℕ) :
    harmTerm x N p k = sterm (m x N p * beta x N p) k := rfl

theorem harmPartial_eq (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) :
    harmPartial x N p = ∑ k ∈ Finset.range (H N), sterm (m x N p * beta x N p) k := rfl

theorem part_factor : ∀ (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ),
    1 + ‖F x N p + m x N p‖ ^ 2 =
      (alpha (Y x N p))⁻¹ * ‖1 + m x N p * beta x N p‖ ^ 2 := fun x N p =>
  factor_scalar (F x N p) (m x N p) (m_norm x N p)

theorem part_beta : ∀ (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ), ‖beta x N p‖ ≤ Real.sqrt 2 - 1 :=
  fun _ _ _ => beta_scalar _

theorem part_uniform : ∃ M : ℕ → ℝ, Summable M ∧
    ∀ (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) (k : ℕ), ‖harmTerm x N p k‖ ≤ M k := by
  have hq0 : 0 ≤ Real.sqrt 2 - 1 := by linarith [sqrt2_bounds.1]
  have hq1 : Real.sqrt 2 - 1 < 1 := by linarith [sqrt2_bounds.2]
  refine ⟨fun k => (Real.sqrt 2 - 1) ^ (k + 1), ?_, ?_⟩
  · simp_rw [pow_succ]
    exact (summable_geometric_of_lt_one hq0 hq1).mul_right _
  · intro x N p k
    exact (sterm_norm_le _ k).trans (pow_le_pow_left₀ (norm_nonneg _) (mbeta_norm x N p) _)

theorem part_sum : ∀ (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ),
    HasSum (harmTerm x N p) (Complex.log (1 + m x N p * beta x N p)) ∧
    Real.log (1 + ‖F x N p + m x N p‖ ^ 2) =
      -Real.log (alpha (Y x N p)) +
        2 * (Complex.log (1 + m x N p * beta x N p)).re := by
  intro x N p
  refine ⟨hasSum_sterm _ (mbeta_lt x N p), ?_⟩
  have hy := Y_nonneg x N p
  have hap := alpha_pos _ hy
  have hn : 0 < ‖1 + m x N p * beta x N p‖ := by
    have : ‖(1 : ℂ)‖ - ‖m x N p * beta x N p‖ ≤ ‖1 + m x N p * beta x N p‖ := by
      have := norm_sub_norm_le (1 : ℂ) (-(m x N p * beta x N p))
      rwa [sub_neg_eq_add, norm_neg] at this
    simp only [norm_one] at this
    linarith [mbeta_half x N p]
  rw [Complex.log_re, part_factor x N p, Real.log_mul (inv_ne_zero hap.ne') (by positivity),
    Real.log_inv, Real.log_pow]
  push_cast
  ring

theorem trunc_bound (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) :
    |2 * (Complex.log (1 + m x N p * beta x N p) - harmPartial x N p).re| ≤ 1 / 32 * wt N := by
  have h1 := sterm_tail (m x N p * beta x N p) (mbeta_half x N p) (H N)
  rw [← harmPartial_eq] at h1
  have h2 : |2 * (Complex.log (1 + m x N p * beta x N p) - harmPartial x N p).re| ≤
      2 * ‖Complex.log (1 + m x N p * beta x N p) - harmPartial x N p‖ := by
    rw [abs_mul, abs_two]
    exact mul_le_mul_of_nonneg_left (Complex.abs_re_le_norm _) (by norm_num)
  have h3 : (1 / 2 : ℝ) ^ H N ≤ 1 / 64 * wt N := by
    have := half_pow_ceilLog N
    have e : (1 / 2 : ℝ) ^ H N = (1 / 2) ^ 6 * (1 / 2) ^ (2 * ceilLog N) := by
      unfold H; rw [← pow_add]; ring_nf
    rw [e]
    have : (1 / 2 : ℝ) ^ 6 = 1 / 64 := by norm_num
    rw [this]
    exact mul_le_mul_of_nonneg_left (half_pow_ceilLog N) (by norm_num)
  linarith

theorem continuous_clog (x : ℕ → ℤ) (N : ℕ) :
    Continuous fun p => Complex.log (1 + m x N p * beta x N p) := by
  have hc : Continuous fun p => m x N p * beta x N p :=
    (continuous_m x N).mul (continuous_beta x N)
  refine Continuous.clog (by fun_prop) (fun p => ?_)
  rw [Complex.mem_slitPlane_iff]
  left
  have h1 := Complex.abs_re_le_norm (m x N p * beta x N p)
  have h2 := mbeta_half x N p
  simp only [Complex.add_re, Complex.one_re]
  have := neg_abs_le (m x N p * beta x N p).re
  linarith

theorem continuous_partial (x : ℕ → ℤ) (N : ℕ) : Continuous (harmPartial x N) := by
  have hc : Continuous fun p => m x N p * beta x N p :=
    (continuous_m x N).mul (continuous_beta x N)
  unfold harmPartial harmTerm
  refine continuous_finsetSum _ fun k _ => ?_
  fun_prop

theorem part_trunc_pointwise : ∀ x : ℕ → ℤ, ∃ eps : ℕ → ℝ,
    (∀ (N : ℕ) (p : ℝ × ℝ),
      |2 * (Complex.log (1 + m x N p * beta x N p) - harmPartial x N p).re| ≤
        eps N) ∧
    ∀ K : ℕ, ∑ N ∈ Finset.range K, eps N ≤ 1 / 16 := by
  intro x
  refine ⟨fun N => 1 / 32 * wt N, fun N p => trunc_bound x N p, fun K => ?_⟩
  rw [← Finset.mul_sum]
  have := wt_sum_le K
  linarith

theorem part_trunc_integral : ∀ (x : ℕ → ℤ) (K : ℕ),
    ∑ N ∈ Finset.range K,
      |(∫ p in torus, 2 * (Complex.log (1 + m x N p * beta x N p)).re) -
        ∫ p in torus, 2 * (harmPartial x N p).re| ≤ 1 / 16 := by
  intro x K
  have hN : ∀ N ∈ Finset.range K,
      |(∫ p in torus, 2 * (Complex.log (1 + m x N p * beta x N p)).re) -
        ∫ p in torus, 2 * (harmPartial x N p).re| ≤ 1 / 32 * wt N := by
    intro N _
    have i1 : IntegrableOn (fun p => 2 * (Complex.log (1 + m x N p * beta x N p)).re) torus :=
      integrableOn_of_continuous
        (continuous_const.mul (Complex.continuous_re.comp (continuous_clog x N)))
    have i2 : IntegrableOn (fun p => 2 * (harmPartial x N p).re) torus :=
      integrableOn_of_continuous
        (continuous_const.mul (Complex.continuous_re.comp (continuous_partial x N)))
    rw [← integral_sub i1 i2]
    refine abs_integral_le _ _ (fun p => ?_)
    have := trunc_bound x N p
    simpa [Complex.sub_re, mul_sub] using this
  refine (Finset.sum_le_sum hN).trans ?_
  rw [← Finset.mul_sum]
  have := wt_sum_le K
  linarith

theorem F_succ (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : F x (N + 1) p = F x N p + m x N p := by
  unfold F m
  rw [Finset.sum_range_succ]

theorem Ydiff (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) :
    Y x (N + 1) p - Y x N p = 1 + 2 * (F x N p * (starRingEnd ℂ) (m x N p)).re := by
  unfold Y
  rw [F_succ, Complex.sq_norm, Complex.sq_norm, Complex.normSq_add]
  have := m_norm x N p
  rw [← Complex.sq_norm (m x N p), this]
  have h2 : Complex.normSq (F x N p) = ‖F x N p‖ ^ 2 := Complex.sq_norm _ |>.symm
  rw [h2]
  ring

theorem alpha_Ydiff (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) :
    alpha (Y x N p) * (Y x (N + 1) p - Y x N p) =
      alpha (Y x N p) + 2 * (m x N p * beta x N p).re := by
  rw [Ydiff]
  unfold beta
  have : (m x N p * ((alpha (Y x N p) : ℂ) * (starRingEnd ℂ) (F x N p))).re =
      alpha (Y x N p) * (F x N p * (starRingEnd ℂ) (m x N p)).re := by
    simp only [Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im,
      Complex.ofReal_re, Complex.ofReal_im]
    ring
  rw [this]
  ring

theorem part_identity : ∀ (x : ℕ → ℤ) (N : ℕ),
    P x (N + 1) - P x N = A x N + 2 * (H1 x N).re - Dphi x N := by
  intro x N
  have iPhi : ∀ n, IntegrableOn (fun p => Phi (Y x n p)) torus := fun n =>
    integrableOn_of_continuous (continuous_Phi.comp (continuous_Y x n))
  have ialpha : IntegrableOn (fun p => alpha (Y x N p)) torus :=
    integrableOn_of_continuous (continuous_alpha.comp (continuous_Y x N))
  have imb : IntegrableOn (fun p => m x N p * beta x N p) torus :=
    integrableOn_of_continuous ((continuous_m x N).mul (continuous_beta x N))
  have imbre : IntegrableOn (fun p => (m x N p * beta x N p).re) torus :=
    integrableOn_of_continuous (Complex.continuous_re.comp
      ((continuous_m x N).mul (continuous_beta x N)))
  have iB : IntegrableOn (fun p => BPhi (Y x N p) (Y x (N + 1) p)) torus :=
    integrableOn_of_continuous
      (continuous_BPhi.comp ((continuous_Y x N).prodMk (continuous_Y x (N + 1))))
  have hH1 : (H1 x N).re = ∫ p in torus, (m x N p * beta x N p).re := by
    unfold H1
    simpa [RCLike.re_to_complex] using (integral_re imb).symm
  have i3 : IntegrableOn (fun p => alpha (Y x N p) + 2 * (m x N p * beta x N p).re) torus :=
    ialpha.add (imbre.const_mul 2)
  calc P x (N + 1) - P x N
      = ∫ p in torus, (Phi (Y x (N + 1) p) - Phi (Y x N p)) :=
        (integral_sub (iPhi (N + 1)) (iPhi N)).symm
    _ = ∫ p in torus, ((alpha (Y x N p) + 2 * (m x N p * beta x N p).re) -
          BPhi (Y x N p) (Y x (N + 1) p)) := by
        refine integral_congr_ae (Filter.Eventually.of_forall fun p => ?_)
        simp only
        have := alpha_Ydiff x N p
        unfold BPhi
        linarith
    _ = (∫ p in torus, alpha (Y x N p)) + 2 * (∫ p in torus, (m x N p * beta x N p).re) -
          ∫ p in torus, BPhi (Y x N p) (Y x (N + 1) p) := by
        rw [integral_sub i3 iB, integral_add ialpha (imbre.const_mul 2), integral_const_mul]
    _ = A x N + 2 * (H1 x N).re - Dphi x N := by rw [hH1]; rfl

theorem Ydiff_abs (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) :
    |Y x (N + 1) p - Y x N p| ≤ Y x N p + 2 := by
  rw [Ydiff]
  have h1 : |(F x N p * (starRingEnd ℂ) (m x N p)).re| ≤ ‖F x N p‖ := by
    refine (Complex.abs_re_le_norm _).trans ?_
    rw [norm_mul, Complex.norm_conj, m_norm, mul_one]
  have hY : Y x N p = ‖F x N p‖ ^ 2 := rfl
  rw [hY]
  have h2 := abs_le.1 h1
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (‖F x N p‖ - 1), norm_nonneg (F x N p)]

theorem weight_err (x : ℕ → ℤ) (N : ℕ) :
    |(∫ p in torus, alpha (Y x N p) * (Y x (N + 1) p - Y x N p)) -
      ∫ p in torus, alphaJ (Jn N) (Y x N p) * (Y x (N + 1) p - Y x N p)| ≤
      1 / 128 * wt N := by
  have i1 : IntegrableOn (fun p => alpha (Y x N p) * (Y x (N + 1) p - Y x N p)) torus :=
    integrableOn_of_continuous
      ((continuous_alpha.comp (continuous_Y x N)).mul
        ((continuous_Y x (N + 1)).sub (continuous_Y x N)))
  have i2 : IntegrableOn (fun p => alphaJ (Jn N) (Y x N p) * (Y x (N + 1) p - Y x N p)) torus :=
    integrableOn_of_continuous
      ((continuous_alphaJ x N (Jn N)).mul ((continuous_Y x (N + 1)).sub (continuous_Y x N)))
  rw [← integral_sub i1 i2]
  have hJ : (1 / 2 : ℝ) ^ Jn N ≤ 1 / 128 * wt N := by
    have e : (1 / 2 : ℝ) ^ Jn N = (1 / 2) ^ 7 * (1 / 2) ^ (2 * ceilLog N) := by
      unfold Jn; rw [← pow_add]; ring_nf
    rw [e]
    have : (1 / 2 : ℝ) ^ 7 = 1 / 128 := by norm_num
    rw [this]
    exact mul_le_mul_of_nonneg_left (half_pow_ceilLog N) (by norm_num)
  refine (abs_integral_le _ ((1 / 2 : ℝ) ^ Jn N) (fun p => ?_)).trans hJ
  have hy := Y_nonneg x N p
  have hb := alpha_sub_alphaJ (Jn N) (Y x N p) hy
  have hd := Ydiff_abs x N p
  rw [← sub_mul, abs_mul, abs_of_nonneg hb.1]
  have hy2 : (0 : ℝ) < Y x N p + 2 := by linarith
  calc (alpha (Y x N p) - alphaJ (Jn N) (Y x N p)) * |Y x (N + 1) p - Y x N p|
      ≤ (1 / 2 ^ Jn N / (Y x N p + 2)) * (Y x N p + 2) :=
        mul_le_mul hb.2 hd (abs_nonneg _) (by positivity)
    _ = (1 / 2) ^ Jn N := by
        rw [div_mul_cancel₀ _ hy2.ne', one_div_pow]

theorem part_weights : ∀ (x : ℕ → ℤ) (K : ℕ),
    ∑ N ∈ Finset.range K,
      |(∫ p in torus, alpha (Y x N p) * (Y x (N + 1) p - Y x N p)) -
        ∫ p in torus, alphaJ (Jn N) (Y x N p) * (Y x (N + 1) p - Y x N p)| ≤
      1 / 64 := by
  intro x K
  refine (Finset.sum_le_sum fun N _ => weight_err x N).trans ?_
  rw [← Finset.mul_sum]
  have := wt_sum_le K
  linarith

theorem claim : statement :=
  ⟨part_factor, part_beta, part_uniform, part_sum, part_trunc_pointwise, part_trunc_integral,
    fun J y hy => alpha_sub_alphaJ J y hy,
    fun y hy => ⟨(corr_bounds y hy).1, (corr_bounds y hy).2, hasDerivAt_Phi y⟩,
    BPhi_nonneg, part_identity, part_weights⟩

end Collatz.L4848
