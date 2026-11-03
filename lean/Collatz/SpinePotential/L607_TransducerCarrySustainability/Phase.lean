/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Phase.lean --
claim L607, N4, N9 and N16: the mean pin, the lifted-phase engine, and
discrepancy-drift conservation.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Growth
import Mathlib.Analysis.Asymptotics.SpecificAsymptotics

namespace Collatz.L607

open Filter

/-! ### N9: the lifted-phase engine -/

/-- `log_r r^k = k`. -/
private lemma phase_logb_pow (k : ℕ) : Real.logb (3 / 2) (((3 : ℝ) / 2) ^ k) = k := by
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  ring

private lemma phase_afsM_pos : 0 < afsM := lt_trans one_pos afsM_bounds.1

/-- `log_r(1 + 1/x) ≤ 1` for `x ≥ 2`. -/
private lemma phase_logb_one_add_le_one {x : ℝ} (hx : 2 ≤ x) :
    Real.logb (3 / 2) (1 + 1 / x) ≤ 1 := by
  have h : 1 / x ≤ 1 / 2 := one_div_le_one_div_of_le (by norm_num) hx
  have hx0 : 0 < 1 / x := by positivity
  calc Real.logb (3 / 2) (1 + 1 / x) ≤ Real.logb (3 / 2) (3 / 2) :=
        Real.logb_le_logb_of_le (by norm_num) (by linarith) (by linarith)
    _ = 1 := Real.logb_self_eq_one (by norm_num)

/-- The even source `x_i = 2 y_i` in `ℝ`. -/
private lemma phase_source_eq_two_mul {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    (afsPassSource n i : ℝ) = 2 * afsPassHalf n i := by
  have h := afsPassSource_even hn i
  have : afsPassSource n i = 2 * afsPassHalf n i := by unfold afsPassHalf; omega
  rw [this]; push_cast; ring

/-- The phase in coordinates: `p_i = log_r x_i - log_r M - ell(x_i)`. -/
private lemma phase_eq {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    afsPhase n i = Real.logb (3 / 2) (afsPassSource n i) - Real.logb (3 / 2) afsM -
      afsLen (afsPassSource n i) := by
  have hx : (0 : ℝ) < afsPassSource n i := by
    have := two_le_afsPassSource hn i; positivity
  unfold afsPhase
  rw [Real.logb_div hx.ne' (by have := phase_afsM_pos; positivity),
    Real.logb_mul phase_afsM_pos.ne' (by positivity), phase_logb_pow]
  ring

/-- `r^(-h) = (r^h)⁻¹ ∈ (0, 1]`. -/
private lemma phase_zpow_neg (h : ℕ) :
    ((3 : ℝ) / 2) ^ (-(h : ℤ)) = (((3 : ℝ) / 2) ^ h)⁻¹ := by
  rw [zpow_neg, zpow_natCast]

/-- The drift factor `1 + (1 - r^(-h))/y` lies in `[1, 1 + 1/y]`. -/
private lemma phase_drift_factor_bounds (h : ℕ) {y : ℝ} (hy : 0 < y) :
    1 ≤ 1 + (1 - ((3 : ℝ) / 2) ^ (-(h : ℤ))) / y ∧
      1 + (1 - ((3 : ℝ) / 2) ^ (-(h : ℤ))) / y ≤ 1 + 1 / y := by
  rw [phase_zpow_neg]
  have h1 : (1 : ℝ) ≤ ((3 : ℝ) / 2) ^ h := one_le_pow₀ (by norm_num)
  have h2 : (((3 : ℝ) / 2) ^ h)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ h1
  have h3 : 0 < (((3 : ℝ) / 2) ^ h)⁻¹ := by positivity
  constructor
  · have : 0 ≤ (1 - (((3 : ℝ) / 2) ^ h)⁻¹) / y := div_nonneg (by linarith) hy.le
    linarith
  · have : (1 - (((3 : ℝ) / 2) ^ h)⁻¹) / y ≤ 1 / y :=
      div_le_div_of_nonneg_right (by linarith) hy.le
    linarith

/-- Even sources have height at least 2 (`x ≥ 2 = n_2`). -/
private lemma phase_two_le_len {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    2 ≤ afsLen (afsPassSource n i) := by
  have h := afsLen_mono (two_le_afsPassSource hn i)
  rwa [show (2 : ℕ) = afsClassStart 2 from rfl, afsLen_afsClassStart] at h

/-- `n_k ≤ M r^k`. -/
private lemma phase_classStart_le (k : ℕ) :
    (afsClassStart k : ℝ) ≤ afsM * ((3 : ℝ) / 2) ^ k := by
  have h := afsClassStart_div_le_afsM k
  rwa [div_le_iff₀ (by positivity)] at h

/-- `M r^k ≤ n_k + 1` for `k ≥ 1`. -/
private lemma phase_le_classStart_add_one {k : ℕ} (hk : 1 ≤ k) :
    afsM * ((3 : ℝ) / 2) ^ k ≤ afsClassStart k + 1 := by
  have h := (afsTheta_bounds hk).2
  unfold afsTheta at h
  linarith

/-- `log_r M r^k = log_r M + k`. -/
private lemma phase_logb_M_pow (k : ℕ) :
    Real.logb (3 / 2) (afsM * ((3 : ℝ) / 2) ^ k) = Real.logb (3 / 2) afsM + k := by
  rw [Real.logb_mul phase_afsM_pos.ne' (by positivity), phase_logb_pow]

/-- `log_r (z + 1) = log_r z + log_r (1 + 1/z)`. -/
private lemma phase_logb_add_one {z : ℝ} (hz : 0 < z) :
    Real.logb (3 / 2) (z + 1) = Real.logb (3 / 2) z + Real.logb (3 / 2) (1 + 1 / z) := by
  rw [← Real.logb_mul hz.ne' (by positivity)]
  congr 1
  field_simp

/-- The one-pass content of N9 along a positive orbit. -/
private lemma phase_pass {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    (afsPassOffset n i = 1 ∨ afsPassOffset n i = 2) ∧
    (afsLen (afsPassSource n (i + 1)) : ℤ) =
      afsLen (afsPassSource n i) - afsPassOffset n i + afsPassRun n i ∧
    (afsPassSource n (i + 1) : ℝ) =
      ((3 : ℝ) / 2) ^ afsPassRun n i * afsPassHalf n i *
        (1 + (1 - ((3 : ℝ) / 2) ^ (-(afsPassRun n i : ℤ))) / afsPassHalf n i) ∧
    afsPhase n (i + 1) = afsPhase n i + afsPassOffset n i - afsBeta + afsDrift n i ∧
    0 ≤ afsDrift n i ∧
    afsPhase n i < 1 ∧
    -Real.logb (3 / 2) (1 + 1 / (afsPassSource n i : ℝ)) ≤ afsPhase n i ∧
    (afsPassOffset n i = 2 → afsPhase n i < afsCut) ∧
    (afsPassOffset n i = 1 →
      afsCut - Real.logb (3 / 2) (1 + 1 / (afsPassHalf n i : ℝ)) ≤ afsPhase n i) ∧
    (∀ H : ℕ, 1 ≤ H → H ≤ afsLen (afsPassHalf n i) →
      Real.logb (3 / 2) (1 + 1 / (afsPassHalf n i : ℝ)) ≤ afsEps H ∧
      Real.logb (3 / 2) (1 + 1 / (afsPassSource n i : ℝ)) ≤ afsEps H ∧
      afsDrift n i ≤ afsEps H) := by
  -- names for the pass's quantities
  set x := afsPassSource n i
  set y := afsPassHalf n i
  set h := afsPassRun n i
  set k := afsLen x
  have hx2 : 2 ≤ x := two_le_afsPassSource hn i
  have hy1 : 1 ≤ y := one_le_afsPassHalf hn i
  have hxe : x % 2 = 0 := afsPassSource_even hn i
  have hxy : (x : ℝ) = 2 * y := phase_source_eq_two_mul hn i
  have hyx : x / 2 = y := rfl
  have hk2 : 2 ≤ k := phase_two_le_len hn i
  have hxR : (0 : ℝ) < x := Nat.cast_pos.mpr (by omega)
  have hyR : (0 : ℝ) < y := Nat.cast_pos.mpr (by omega)
  have hδ : afsPassOffset n i = 1 ∨ afsPassOffset n i = 2 := afsOffset_mem hxe hx2
  have hdrop : afsPassOffset n i + afsLen y = k := afsOffset_add_afsLen_half hxe
  have hlen' : afsLen (afsPassSource n (i + 1)) = afsLen y + h := afsLen_afsPassSource_succ hn i
  -- the drift factor
  set F := 1 + (1 - ((3 : ℝ) / 2) ^ (-(h : ℤ))) / y with hFdef
  have hF := phase_drift_factor_bounds h hyR
  have hd : afsDrift n i = Real.logb (3 / 2) F := rfl
  -- (N9.1)
  have h91 : (afsPassSource n (i + 1) : ℝ) = ((3 : ℝ) / 2) ^ h * y * F := by
    rw [afsPassSource_succ_real hn i, hFdef, phase_zpow_neg]
    field_simp
    ring
  -- logarithms of the sources
  have hlogy : Real.logb (3 / 2) x = afsBeta + Real.logb (3 / 2) y := by
    rw [hxy, Real.logb_mul (by norm_num) hyR.ne']; rfl
  have hlogx' : Real.logb (3 / 2) (afsPassSource n (i + 1)) =
      h + Real.logb (3 / 2) y + Real.logb (3 / 2) F := by
    rw [h91, Real.logb_mul (by positivity) (by linarith), Real.logb_mul (by positivity) hyR.ne',
      phase_logb_pow]
  have hp := phase_eq hn i
  have hp' := phase_eq hn (i + 1)
  have hkR : (k : ℝ) = afsPassOffset n i + afsLen y := by exact_mod_cast hdrop.symm
  have hk'R : (afsLen (afsPassSource n (i + 1)) : ℝ) = afsLen y + h := by exact_mod_cast hlen'
  have hd0 : 0 ≤ afsDrift n i := Real.logb_nonneg (by norm_num) hF.1
  refine ⟨hδ, by omega, h91, ?_, hd0, ?_, ?_, ?_, ?_, ?_⟩
  · -- (N9.2)
    rw [hp', hp, hlogx', hk'R, hlogy, hkR, hd]
    ring
  · -- (N9.3), upper
    have h1 : (x : ℝ) < afsClassStart (k + 1) := by exact_mod_cast lt_afsClassStart_afsLen_succ x
    have h2 := phase_classStart_le (k + 1)
    have h3 := Real.logb_lt_logb (by norm_num : (1 : ℝ) < 3 / 2) hxR (lt_of_lt_of_le h1 h2)
    rw [phase_logb_M_pow] at h3
    rw [hp]; push_cast at h3; linarith
  · -- (N9.3), lower
    have h1 : (afsClassStart k : ℝ) ≤ x := by exact_mod_cast afsClassStart_afsLen_le x
    have h2 := phase_le_classStart_add_one (k := k) (by omega)
    have h3 := Real.logb_le_logb_of_le (by norm_num : (1 : ℝ) < 3 / 2)
      (by have := phase_afsM_pos; positivity) (by linarith : afsM * ((3 : ℝ) / 2) ^ k ≤ x + 1)
    rw [phase_logb_M_pow, phase_logb_add_one hxR] at h3
    rw [hp]; linarith
  · -- (N9.4)
    intro h2
    have hlt : ¬ 2 * afsClassStart (k - 1) ≤ x := by
      intro hle
      have h1 : afsPassOffset n i = 1 := (afsOffset_eq_one_iff hxe hx2).mpr hle
      omega
    have h1 : (x : ℝ) < 2 * afsClassStart (k - 1) := by exact_mod_cast not_le.mp hlt
    have h3 := phase_classStart_le (k - 1)
    have h4 := Real.logb_lt_logb (by norm_num : (1 : ℝ) < 3 / 2) hxR
      (lt_of_lt_of_le h1 (by linarith : 2 * (afsClassStart (k - 1) : ℝ) ≤
        2 * (afsM * ((3 : ℝ) / 2) ^ (k - 1))))
    rw [Real.logb_mul (by norm_num) (by have := phase_afsM_pos; positivity), phase_logb_M_pow]
      at h4
    have hk1 : ((k - 1 : ℕ) : ℝ) = k - 1 := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    rw [hk1] at h4
    rw [hp]; unfold afsCut afsBeta; linarith
  · -- (N9.5)
    intro h1
    have hge : 2 * afsClassStart (k - 1) ≤ x := by
      rw [← afsOffset_eq_one_iff hxe hx2]; exact h1
    have hge' : (afsClassStart (k - 1) : ℝ) ≤ y := by
      have : afsClassStart (k - 1) ≤ y := by omega
      exact_mod_cast this
    have h2 := phase_le_classStart_add_one (k := k - 1) (by omega)
    have h3 := Real.logb_le_logb_of_le (by norm_num : (1 : ℝ) < 3 / 2)
      (by have := phase_afsM_pos; positivity)
      (by linarith : afsM * ((3 : ℝ) / 2) ^ (k - 1) ≤ y + 1)
    rw [phase_logb_M_pow, phase_logb_add_one hyR] at h3
    have hk1 : ((k - 1 : ℕ) : ℝ) = k - 1 := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    rw [hk1] at h3
    rw [hp]; unfold afsCut; linarith
  · -- the error caps
    intro H hH hHy
    have hnH : afsClassStart H ≤ y :=
      le_trans (afsClassStart_strictMono.monotone hHy) (afsClassStart_afsLen_le y)
    have hnH1 : (1 : ℝ) ≤ afsClassStart H := by exact_mod_cast one_le_afsClassStart hH
    have hnHy : (afsClassStart H : ℝ) ≤ y := by exact_mod_cast hnH
    have hinv : 1 / (y : ℝ) ≤ 1 / (afsClassStart H : ℝ) :=
      one_div_le_one_div_of_le (by linarith) hnHy
    have hcap : Real.logb (3 / 2) (1 + 1 / (y : ℝ)) ≤ afsEps H :=
      Real.logb_le_logb_of_le (by norm_num) (by positivity) (by linarith)
    refine ⟨hcap, le_trans ?_ hcap, le_trans ?_ hcap⟩
    · have : 1 / (x : ℝ) ≤ 1 / (y : ℝ) := one_div_le_one_div_of_le hyR (by linarith)
      exact Real.logb_le_logb_of_le (by norm_num) (by positivity) (by linarith)
    · exact Real.logb_le_logb_of_le (by norm_num) (by linarith) hF.2

/-- **N9 (the lifted-phase engine).** -/
theorem phaseEngine_holds : phaseEngine :=
  ⟨fun _ hk => afsTheta_bounds hk, fun _ hn i => phase_pass hn i⟩

/-! ### N16: discrepancy-drift conservation -/

/-- `-1 ≤ p_i < 1`. -/
private lemma phase_bounds {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    -1 ≤ afsPhase n i ∧ afsPhase n i < 1 := by
  obtain ⟨-, -, -, -, -, hlt, hge, -⟩ := phase_pass hn i
  have hx : (2 : ℝ) ≤ afsPassSource n i := by exact_mod_cast two_le_afsPassSource hn i
  have := phase_logb_one_add_le_one hx
  exact ⟨by linarith, hlt⟩

/-- The telescoped engine from pass `i₀`: `sum_{i<N} (delta - beta + d)` over passes
`i₀, ..., i₀ + N - 1` is `p_{i₀+N} - p_{i₀}`. -/
private lemma phase_telescope {n : ℕ} (hn : 1 ≤ n) (i₀ N : ℕ) :
    ∑ i ∈ Finset.range N, ((afsPassOffset n (i₀ + i) : ℝ) - afsBeta + afsDrift n (i₀ + i)) =
      afsPhase n (i₀ + N) - afsPhase n i₀ := by
  have h := Finset.sum_range_sub (fun i => afsPhase n (i₀ + i)) N
  simp only [add_zero] at h
  rw [← h]
  refine Finset.sum_congr rfl fun i _ => ?_
  obtain ⟨-, -, -, hrec, -⟩ := phase_pass hn (i₀ + i)
  rw [← add_assoc, hrec]
  ring

/-- The drift sum is nonnegative. -/
private lemma phase_driftSum_nonneg {n : ℕ} (hn : 1 ≤ n) (N : ℕ) : 0 ≤ afsDriftSum n N :=
  Finset.sum_nonneg fun i _ => (phase_pass hn i).2.2.2.2.1

/-- N16's equality `D_N + Drift_N = p_N - p_0`. -/
private lemma phase_conservation_eq {n : ℕ} (hn : 1 ≤ n) (N : ℕ) :
    afsDiscrepancy n N + afsDriftSum n N = afsPhase n N - afsPhase n 0 := by
  have h := phase_telescope hn 0 N
  simp only [zero_add] at h
  rw [← h, afsDiscrepancy, afsDriftSum, ← Finset.sum_add_distrib]

/-- The orbit of `1` alternates `1, 2, 1, 2, ...`: it is even exactly at odd times. -/
private lemma phase_iterate_one (t : ℕ) :
    collatzT^[t] 1 = if t % 2 = 0 then 1 else 2 := by
  induction t with
  | zero => rfl
  | succ t ih =>
      rw [Function.iterate_succ_apply', ih]
      rcases Nat.mod_two_eq_zero_or_one t with h | h
      · simp [h, show (t + 1) % 2 = 1 by omega]; rfl
      · simp [h, show (t + 1) % 2 = 0 by omega]; rfl

private lemma phase_iterate_one_even (t : ℕ) : collatzT^[t] 1 % 2 = 0 ↔ t % 2 = 1 := by
  rw [phase_iterate_one]
  rcases Nat.mod_two_eq_zero_or_one t with h | h <;> simp [h]

private lemma phase_count_one (i : ℕ) :
    Nat.count (fun t => collatzT^[t] 1 % 2 = 0) (2 * i + 1) = i := by
  induction i with
  | zero => simp [Nat.count_succ, phase_iterate_one_even]
  | succ i ih =>
      have h1 : collatzT^[2 * i + 1] 1 % 2 = 0 := (phase_iterate_one_even _).mpr (by omega)
      have h2 : ¬ collatzT^[2 * i + 1 + 1] 1 % 2 = 0 := by
        rw [phase_iterate_one_even]; omega
      rw [show 2 * (i + 1) + 1 = 2 * i + 1 + 1 + 1 by ring, Nat.count_succ, Nat.count_succ, ih]
      simp only [h1, h2, ↓reduceIte]

/-- On the terminal cycle the `i`-th pass is at time `2i + 1`. -/
private lemma phase_passTime_one (i : ℕ) : afsPassTime 1 i = 2 * i + 1 := by
  have h := Nat.nth_count (p := fun t => collatzT^[t] 1 % 2 = 0)
    ((phase_iterate_one_even (2 * i + 1)).mpr (by omega))
  rwa [phase_count_one] at h

private lemma phase_passSource_one (i : ℕ) : afsPassSource 1 i = 2 := by
  unfold afsPassSource
  rw [phase_passTime_one, phase_iterate_one]
  simp [show (2 * i + 1) % 2 = 1 by omega]

private lemma phase_passOffset_one (i : ℕ) : afsPassOffset 1 i = 1 := by
  unfold afsPassOffset
  rw [phase_passSource_one]
  decide

/-- N16's terminal cycle: `delta - beta = -t` and `d = t` at every pass. -/
private lemma phase_terminal (i : ℕ) :
    (afsPassOffset 1 i : ℝ) - afsBeta = -afsCut ∧ afsDrift 1 i = afsCut := by
  refine ⟨by rw [phase_passOffset_one]; unfold afsCut; push_cast; ring, ?_⟩
  have hy : afsPassHalf 1 i = 1 := by unfold afsPassHalf; rw [phase_passSource_one]
  have hh : afsPassRun 1 i = 1 := by
    unfold afsPassRun; rw [phase_passTime_one, phase_passTime_one]; omega
  -- `d = log_r(1 + (1 - 2/3)) = log_r(2 / r) = beta - 1`
  have hF : (1 : ℝ) + (1 - ((3 : ℝ) / 2) ^ (-((1 : ℕ) : ℤ))) / ((1 : ℕ) : ℝ) = 2 / (3 / 2) := by
    norm_num
  unfold afsDrift afsCut afsBeta
  rw [hy, hh, hF, Real.logb_div (by norm_num) (by norm_num), Real.logb_self_eq_one (by norm_num)]

/-- **N16 (discrepancy-drift conservation) and N16.2.** -/
theorem conservation_holds : conservation := by
  refine ⟨fun n hn => ?_, phase_terminal⟩
  have hb := phase_bounds hn
  have hcons := phase_conservation_eq hn
  have hdrift := phase_driftSum_nonneg hn
  -- `|p_N - p_0| < 2`
  have hwin : ∀ N, |afsPhase n N - afsPhase n 0| < 2 := fun N => by
    have := hb N; have := hb 0
    rw [abs_lt]; constructor <;> linarith
  refine ⟨hcons, fun N => ?_, ?_, ?_, fun N => ?_⟩
  · obtain ⟨-, -, -, -, -, h0, h0', -⟩ := phase_pass hn 0
    obtain ⟨-, -, -, -, -, hN, hN', -⟩ := phase_pass hn N
    rw [hcons]
    constructor <;> linarith
  · constructor
    · rintro ⟨B, hB⟩
      refine ⟨B + 2, ?_⟩
      rintro _ ⟨N, rfl⟩
      have h1 := hB ⟨N, rfl⟩
      have h2 := hwin N
      have h3 := hcons N
      simp only at h1
      have := le_abs_self (afsDiscrepancy n N)
      have := neg_abs_le (afsDiscrepancy n N)
      rw [abs_lt] at h2
      linarith
    · rintro ⟨B, hB⟩
      refine ⟨B + 2, ?_⟩
      rintro _ ⟨N, rfl⟩
      have h1 := hB ⟨N, rfl⟩
      have h2 := hwin N
      have h3 := hcons N
      have h4 := hdrift N
      rw [abs_lt] at h2
      simp only
      rw [abs_le]
      constructor <;> linarith
  · constructor
    · rintro ⟨B, hB⟩
      refine ⟨2 - B, ?_⟩
      rintro _ ⟨N, rfl⟩
      have h1 := hB ⟨N, rfl⟩
      have h2 := hwin N
      have h3 := hcons N
      rw [abs_lt] at h2
      linarith
    · rintro ⟨B, hB⟩
      refine ⟨-2 - B, ?_⟩
      rintro _ ⟨N, rfl⟩
      have h1 := hB ⟨N, rfl⟩
      have h2 := hwin N
      have h3 := hcons N
      rw [abs_lt] at h2
      linarith
  · have := hb N; have := hb 0; have := hcons N; have := hdrift N
    linarith

/-! ### N4: the mean pin -/

/-- `E(t)` counts the even times below `t`. -/
private lemma phase_evenCount_eq (n : ℕ) :
    afsEvenCount n = Nat.count (fun t => collatzT^[t] n % 2 = 0) := by
  funext t
  rw [Nat.count_eq_card_filter_range]
  rfl

/-- Even passes recur: `E(t) → ∞` on a positive orbit. -/
private lemma phase_evenCount_tendsto {n : ℕ} (hn : 1 ≤ n) :
    Tendsto (afsEvenCount n) atTop atTop := by
  rw [phase_evenCount_eq, tendsto_atTop_atTop]
  intro b
  refine ⟨Nat.nth (fun t => collatzT^[t] n % 2 = 0) b, fun t ht => ?_⟩
  rw [← Nat.count_nth_of_infinite (evenTimes_infinite hn) b]
  exact Nat.count_monotone _ ht

/-- On a divergent orbit the drift tends to `0` along every tail. -/
private lemma phase_drift_tendsto {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n)
    (i₀ : ℕ) : Tendsto (fun i => afsDrift n (i₀ + i)) atTop (nhds 0) := by
  -- `y_{i₀+i} → ∞`
  have hidx : Tendsto (fun i => afsPassTime n (i₀ + i) + 1) atTop atTop :=
    (tendsto_add_atTop_nat 1).comp ((afsPassTime_strictMono hn).tendsto_atTop.comp
      ((tendsto_add_atTop_nat i₀).congr fun i => add_comm i i₀))
  have hy : Tendsto (fun i => (afsPassHalf n (i₀ + i) : ℝ)) atTop atTop := by
    simp only [afsPassHalf_eq hn]
    exact tendsto_natCast_atTop_atTop.comp (hdiv.comp hidx)
  -- `log_r(1 + 1/y) → 0`
  have hlog : Tendsto (fun i => Real.logb (3 / 2) (1 + 1 / (afsPassHalf n (i₀ + i) : ℝ)))
      atTop (nhds 0) := by
    have h1 : Tendsto (fun i => 1 + 1 / (afsPassHalf n (i₀ + i) : ℝ)) atTop (nhds 1) := by
      have := (tendsto_inv_atTop_zero.comp hy).const_add 1
      simpa [one_div] using this
    have h2 := ((Real.continuousAt_log one_ne_zero).tendsto.comp h1).div_const (Real.log (3 / 2))
    simpa [Real.log_one, Real.logb] using h2
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hlog
    (fun i => (phase_pass hn (i₀ + i)).2.2.2.2.1) (fun i => ?_)
  have hyR : (0 : ℝ) < afsPassHalf n (i₀ + i) := by
    have := one_le_afsPassHalf hn (i₀ + i); positivity
  have hF := phase_drift_factor_bounds (afsPassRun n (i₀ + i)) hyR
  exact Real.logb_le_logb_of_le (by norm_num) (by linarith) hF.2

/-- N4 along every tail of a divergent orbit: the mean offset tends to `beta`. -/
private lemma phase_mean_tendsto {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n)
    (i₀ : ℕ) :
    Tendsto (fun N : ℕ => (∑ i ∈ Finset.range N, (afsPassOffset n (i₀ + i) : ℝ)) / N)
      atTop (nhds afsBeta) := by
  -- the exact split `sum delta = N beta - sum d + (p_{i₀+N} - p_{i₀})`
  have hsplit : ∀ N : ℕ, (∑ i ∈ Finset.range N, (afsPassOffset n (i₀ + i) : ℝ)) / N =
      (N : ℝ)⁻¹ * (N * afsBeta) - (N : ℝ)⁻¹ * ∑ i ∈ Finset.range N, afsDrift n (i₀ + i) +
        (N : ℝ)⁻¹ * (afsPhase n (i₀ + N) - afsPhase n i₀) := by
    intro N
    rw [← phase_telescope hn i₀ N, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      Finset.sum_const, Finset.card_range, nsmul_eq_mul, div_eq_inv_mul]
    ring
  simp only [hsplit]
  have hβ : Tendsto (fun N : ℕ => (N : ℝ)⁻¹ * (N * afsBeta)) atTop (nhds afsBeta) := by
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with N hN
    have : (N : ℝ) ≠ 0 := by exact_mod_cast (show N ≠ 0 by omega)
    field_simp
  have hd := (phase_drift_tendsto hn hdiv i₀).cesaro
  have hp : Tendsto (fun N : ℕ => (N : ℝ)⁻¹ * (afsPhase n (i₀ + N) - afsPhase n i₀)) atTop
      (nhds 0) := by
    have h2 : Tendsto (fun N : ℕ => (N : ℝ)⁻¹ * 2) atTop (nhds 0) := by
      simpa using
        (tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop).mul_const (2 : ℝ)
    refine squeeze_zero_norm (fun N => ?_) h2
    have h1 := phase_bounds hn (i₀ + N)
    have h0 := phase_bounds hn i₀
    rw [norm_mul, norm_inv, Real.norm_natCast, Real.norm_eq_abs]
    gcongr
    rw [abs_le]; constructor <;> linarith
  simpa using (hβ.sub hd).add hp

/-- `5/3 < log_r 2 < 7/4`, from `3^5 < 2^8` and `2^11 < 3^7`. -/
private lemma phase_beta_bounds : 5 / 3 < afsBeta ∧ afsBeta < 7 / 4 := by
  have hl : 0 < Real.log (3 / 2) := Real.log_pos (by norm_num)
  -- `(3/2)^5 < 2^3` and `2^4 < (3/2)^7`
  have h1 := Real.log_lt_log (by norm_num) (show ((3 : ℝ) / 2) ^ 5 < 2 ^ 3 by norm_num)
  have h2 := Real.log_lt_log (by norm_num) (show (2 : ℝ) ^ 4 < (3 / 2) ^ 7 by norm_num)
  rw [Real.log_pow, Real.log_pow] at h1 h2
  push_cast at h1 h2
  unfold afsBeta Real.logb
  constructor
  · rw [lt_div_iff₀ hl]; linarith
  · rw [div_lt_iff₀ hl]; linarith

/-- **N4 (the mean pin).** -/
theorem meanPin_holds : meanPin := by
  refine ⟨fun n hn => phase_evenCount_tendsto hn, fun n hn hdiv => ?_, ?_, ?_,
    phase_beta_bounds⟩
  · simpa using phase_mean_tendsto hn hdiv 0
  · -- the terminal cycle: every offset is `1`
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with N hN
    simp only [phase_passOffset_one, Nat.cast_one, Finset.sum_const, Finset.card_range,
      nsmul_eq_mul, mul_one]
    have : (N : ℝ) ≠ 0 := by exact_mod_cast (show N ≠ 0 by omega)
    field_simp
  · intro P hP ⟨n, hn, hdiv⟩
    obtain ⟨i₀, hi₀⟩ := hP n hn hdiv
    exact ⟨_, hi₀, phase_mean_tendsto hn hdiv i₀⟩

end Collatz.L607
