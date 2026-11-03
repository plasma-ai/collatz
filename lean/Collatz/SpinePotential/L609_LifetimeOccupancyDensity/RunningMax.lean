/-
Collatz/SpinePotential/L609_LifetimeOccupancyDensity/RunningMax.lean --
claim L609, N24.2: the superlinear running maximum.

With `K = ell(X_T)`, all `T + 1` times `t ≤ T` have `x_t ≤ X_T < n_(K+1)`,
so N24.1 gives `T + 1 ≤ n_4078 + (796/197) q^K`; inverting with
`q^gamma = r` and `X_T ≥ n_K ≥ r^(K-1)` gives the display, and the liminf
follows. `gamma > 81/80` is `(200/199)^81 > 3/2`. The density clause is
N24.1's sublinear occupation, read on the image by injectivity. The orbit
of `1` is `1, 2, 1, 2, ...`.
-/
import Collatz.SpinePotential.L609_LifetimeOccupancyDensity.Lifetime

namespace Collatz.L609

open Filter

/-! ### The running maximum -/

/-- `x_t ≤ X_T` for `t ≤ T`. -/
private theorem le_runningMax (n : ℕ) {T t : ℕ} (ht : t ≤ T) :
    collatzT^[t] n ≤ runningMax n T :=
  Finset.le_sup (f := fun t => collatzT^[t] n) (Finset.mem_range.2 (by omega))

/-- `q^gamma = r`. -/
private theorem rpow_growthExponent : (597 / 400 : ℝ) ^ growthExponent = 3 / 2 := by
  have hq : Real.log (597 / 400 : ℝ) ≠ 0 := (Real.log_pos (by norm_num)).ne'
  rw [Real.rpow_def_of_pos (by norm_num), growthExponent, mul_div_cancel₀ _ hq,
    Real.exp_log (by norm_num)]

/-- `gamma ≥ 0`. -/
private theorem growthExponent_nonneg : 0 ≤ growthExponent :=
  div_nonneg (Real.log_nonneg (by norm_num)) (Real.log_nonneg (by norm_num))

/-- `gamma > 81/80`, from `(200/199)^81 > 3/2`. -/
theorem growthExponent_gt : 81 / 80 < growthExponent := by
  have hq : Real.log (597 / 400) = Real.log (3 / 2) + Real.log (199 / 200) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]
    norm_num
  have hpos : 0 < Real.log (597 / 400 : ℝ) := Real.log_pos (by norm_num)
  rw [growthExponent, lt_div_iff₀ hpos, hq, log_lam_eq]
  linarith [log_three_halves_lt]

/-- **N24.2's display.** Whenever `T + 1 > n_4078`,
`X_T ≥ (2/3)((197/796)(T + 1 - n_4078))^gamma`. -/
theorem runningMax_lower {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) {T : ℕ}
    (hT : (afsClassStart 4078 : ℝ) < T + 1) :
    2 / 3 * (197 / 796 * ((T : ℝ) + 1 - afsClassStart 4078)) ^ growthExponent ≤
      runningMax n T := by
  have hX1 : 1 ≤ runningMax n T :=
    (L607.one_le_iterate hn 0).trans (le_runningMax n (Nat.zero_le T))
  have hK1 : 1 ≤ afsLen (runningMax n T) := L607.one_le_afsLen hX1
  -- every time `t ≤ T` lies below `n_(K+1)`, `K = ell(X_T)`
  obtain ⟨hfin, hle⟩ := occupation_le hn hdiv
    (M := afsClassStart (afsLen (runningMax n T) + 1)) (afsLen (runningMax n T)) le_rfl
  have hsub : ((Finset.range (T + 1) : Finset ℕ) : Set ℕ) ⊆
      {t : ℕ | collatzT^[t] n < afsClassStart (afsLen (runningMax n T) + 1)} := by
    intro t ht
    simp only [Finset.coe_range, Set.mem_Iio] at ht
    exact (le_runningMax n (show t ≤ T by omega)).trans_lt
      (L607.lt_afsClassStart_afsLen_succ _)
  have hT1 := Set.encard_le_encard hsub
  rw [Set.encard_coe_eq_coe_finsetCard, Finset.card_range] at hT1
  have hT2 := ENat.toNat_le_toNat hT1 hfin
  rw [ENat.toNat_natCast] at hT2
  have hT3 : (T : ℝ) + 1 ≤ ({t : ℕ | collatzT^[t] n <
      afsClassStart (afsLen (runningMax n T) + 1)}.encard.toNat : ℝ) := by
    exact_mod_cast hT2
  have hy0 : 0 ≤ 197 / 796 * ((T : ℝ) + 1 - afsClassStart 4078) := by
    have : 0 < (T : ℝ) + 1 - afsClassStart 4078 := by linarith
    positivity
  have hyq : 197 / 796 * ((T : ℝ) + 1 - afsClassStart 4078) ≤
      (597 / 400 : ℝ) ^ afsLen (runningMax n T) := by linarith
  have h1 := Real.rpow_le_rpow hy0 hyq growthExponent_nonneg
  rw [← Real.rpow_natCast_mul (by norm_num), mul_comm ((afsLen (runningMax n T) : ℕ) : ℝ),
    Real.rpow_mul_natCast (by norm_num), rpow_growthExponent] at h1
  have h4 := (L607.afsClassStart_bounds hK1).1
  have h5 : (afsClassStart (afsLen (runningMax n T)) : ℝ) ≤ runningMax n T := by
    exact_mod_cast L607.afsClassStart_afsLen_le _
  have h3 : 2 / 3 * ((3 : ℝ) / 2) ^ afsLen (runningMax n T) =
      ((3 : ℝ) / 2) ^ (afsLen (runningMax n T) - 1) := by
    obtain ⟨i, hi⟩ : ∃ i, afsLen (runningMax n T) = i + 1 :=
      ⟨_, (Nat.sub_add_cancel hK1).symm⟩
    rw [hi, Nat.add_sub_cancel, pow_succ]
    ring
  linarith

/-- **N24.2's liminf**, as an eventual bound for every `ε > 0`. -/
theorem runningMax_liminf {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) {ε : ℝ}
    (hε : 0 < ε) :
    ∀ᶠ T : ℕ in atTop, growthExponent - ε ≤ Real.log (runningMax n T) / Real.log T := by
  set D : ℝ := |Real.log (2 / 3) + growthExponent * Real.log (197 / 1592)|
  rw [Filter.eventually_atTop]
  refine ⟨2 * afsClassStart 4078 + ⌈Real.exp (D / ε + 1)⌉₊ + 1, fun T hT => ?_⟩
  have hTe : Real.exp (D / ε + 1) ≤ T := by
    have h1 := Nat.le_ceil (Real.exp (D / ε + 1))
    have h2 : (⌈Real.exp (D / ε + 1)⌉₊ : ℝ) ≤ T := by
      exact_mod_cast (show _ ≤ T by omega)
    linarith
  have hT0 : 0 < (T : ℝ) := (Real.exp_pos _).trans_le hTe
  have hlogT : D / ε + 1 ≤ Real.log T := by
    rw [← Real.log_exp (D / ε + 1)]
    exact Real.log_le_log (Real.exp_pos _) hTe
  have hDε : 0 ≤ D / ε := div_nonneg (abs_nonneg _) hε.le
  have hlogT0 : 0 < Real.log T := by linarith
  have hεD : D ≤ ε * Real.log T := by
    have := (div_le_iff₀' hε).1 (show D / ε ≤ Real.log T by linarith)
    linarith
  have hTN : (2 * afsClassStart 4078 : ℝ) ≤ T := by exact_mod_cast (show _ ≤ T by omega)
  -- `log X_T ≥ log(2/3) + gamma (log(197/1592) + log T) ≥ gamma log T - D`
  have hlow := runningMax_lower hn hdiv (T := T) (by linarith)
  have hy0 : 0 < 197 / 1592 * (T : ℝ) := by positivity
  have hy : 197 / 1592 * (T : ℝ) ≤ 197 / 796 * ((T : ℝ) + 1 - afsClassStart 4078) := by
    linarith
  have hypos := hy0.trans_le hy
  have hXpos :
      0 < 2 / 3 * (197 / 796 * ((T : ℝ) + 1 - afsClassStart 4078)) ^ growthExponent := by
    have := Real.rpow_pos_of_pos hypos growthExponent
    positivity
  have hlogX := Real.log_le_log hXpos hlow
  rw [Real.log_mul (by norm_num) (Real.rpow_pos_of_pos hypos _).ne',
    Real.log_rpow hypos] at hlogX
  have hlogy : Real.log (197 / 1592) + Real.log T ≤
      Real.log (197 / 796 * ((T : ℝ) + 1 - afsClassStart 4078)) := by
    rw [← Real.log_mul (by norm_num) hT0.ne']
    exact Real.log_le_log hy0 hy
  have hD := neg_abs_le (Real.log (2 / 3) + growthExponent * Real.log (197 / 1592))
  have hγy := mul_le_mul_of_nonneg_left hlogy growthExponent_nonneg
  rw [le_div_iff₀ hlogT0]
  linarith

/-! ### The terminal cycle -/

/-- The orbit of `1` is the terminal cycle `1, 2, 1, 2, ...`. -/
private theorem iterate_one (t : ℕ) : collatzT^[t] 1 = if t % 2 = 0 then 1 else 2 := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [Function.iterate_succ_apply', ih]
    by_cases h : t % 2 = 0
    · simp only [h, show ¬ (t + 1) % 2 = 0 by omega, ↓reduceIte]
      decide
    · simp only [h, show (t + 1) % 2 = 0 by omega, ↓reduceIte]
      decide

/-! ### N24.2 -/

/-- **N24.2 (superlinear running maximum).** The display, the liminf, the image density
`O(V^(-1/81))`, `gamma > 81/80`, and the terminal cycle refuting the unconditional
forms. -/
theorem runningMaxBound_holds : runningMaxBound := by
  refine ⟨fun n hn hdiv => ⟨fun T hT => runningMax_lower hn hdiv hT,
    fun ε hε => runningMax_liminf hn hdiv hε, ?_⟩, growthExponent_gt, fun T => ?_, ?_⟩
  · refine ⟨afsClassStart 4078 + 796 / 197 * (597 / 400), fun V hV => ?_⟩
    have hset : {v : ℕ | v < V ∧ ∃ t, collatzT^[t] n = v} =
        (fun t => collatzT^[t] n) '' {t : ℕ | collatzT^[t] n < V} := by
      ext v
      constructor
      · rintro ⟨hv, t, rfl⟩
        exact ⟨t, hv, rfl⟩
      · rintro ⟨t, ht, rfl⟩
        exact ⟨ht, t, rfl⟩
    rw [hset, (L607.iterate_injective_of_divergent hdiv).encard_image]
    obtain ⟨hfin, hle⟩ := occupation_sublinear hn hdiv hV
    refine ⟨hfin, hle.trans ?_⟩
    have hV' : (1 : ℝ) ≤ V := by exact_mod_cast hV
    have h1 : 1 ≤ (V : ℝ) ^ (1 - 1 / 81 : ℝ) := Real.one_le_rpow hV' (by norm_num)
    have h2 : (V : ℝ) ^ (1 - sparsityExponent (199 / 200)) ≤ (V : ℝ) ^ (1 - 1 / 81 : ℝ) :=
      Real.rpow_le_rpow_of_exponent_le hV' (by linarith [sparsityExponent_bounds.1])
    have h0 : (0 : ℝ) ≤ afsClassStart 4078 := Nat.cast_nonneg _
    show _ ≤ (afsClassStart 4078 + 796 / 197 * (597 / 400)) * (V : ℝ) ^ (1 - 1 / 81 : ℝ)
    nlinarith
  · exact Finset.sup_le fun t _ => by rw [iterate_one]; split_ifs <;> omega
  · refine Set.infinite_of_injective_forall_mem (f := fun m : ℕ => 2 * m)
      (fun a b h => by simpa using h) fun m => ?_
    show collatzT^[2 * m] 1 < afsClassStart 2
    rw [iterate_one]
    simp only [show 2 * m % 2 = 0 by omega, ↓reduceIte]
    decide

end Collatz.L609
