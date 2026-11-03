/-
Collatz/G2Divergence/L876_LinearFloorBasesBoundedShadow/Proof.lean -- proof
of claim L876.

Wiki claim: wiki/theory/g2_divergence/L876_linear_floor_bases_bounded_shadow
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Increments: on a positive orbit `W(t+1) - W(t)` is
  `log_2(3/2) + eta_t` at an odd time and `-1` at an even one
  (`logOrbit_succ_odd`, `logOrbit_succ_even`), with
  `eta_t = log_2(1 + 1/(3 z_t))` eventually below any `ε > 0`
  (`eventually_eta_le`); every increment is at most `1`, so `W(t)/t` is
  bounded and its liminf `g` lies in `[0, log_2(3/2)]`
  (`growthRate_nonneg`, `growthRate_le`).
* Clause (a): `u ∈ U_c` iff `F(t) = W(t) - ct` is minimal at `u` on its
  future (`mem_floor_iff`); `U_c` is empty for `c > g` (`floor_empty`)
  and consists of odd times for `c > 0` (`floor_odd`). The tail minimum
  `M(t)` (`tailMin`) stays put off `U_c` and rises on it by at most
  `log_2(3/2) - c + eta_t` (`tailMin_eq_of_not_mem`,
  `tailMin_step_of_mem`); summing (`tailMin_telescope`) against
  `M(T) ≥ (g'-c)T` gives the lower-density bound (`floor_density`).
* Clause (b): the geometric floor bounds the reciprocal sum
  (`recip_tsum_le`); the logarithms of the factors of `P_t` are at most
  `1/(3 z_s)`, so every `P_t` with `t ≥ u` converges and equals
  `exp(log P_t)` (`shadow_multipliable`, `shadowProduct_eq_exp`), and
  `0 < log P_u ≤ K_c / z_u` gives the bound on `r_u`
  (`shadowError_bounds`). `S_t = z_t P_t` obeys the cocycle step
  (`shadow_step`, `shadow_cocycle`); the partial sums telescope
  (`seriesTerm_partial`, `shadowError_split`), the remainder is squeezed
  to zero by the tail of the product (`remainder_tendsto_zero`), and the
  offset-indexed series is re-indexed by the odd offsets `e_j`, which are
  infinite on a positive orbit (`oddOffsets_infinite`,
  `shadowError_hasSum`).
* Clause (c): a run of odd values of length `j+1` forces
  `2^(j+1) ∣ z_t + 1` (`run_dvd`), so under the ceiling every `B+1`
  consecutive times contain an even one and `O(N) ≤ (B/(B+1))N + B`
  (`oddTotal_le`); the exact increments then bound the liminf
  (`growthRate_le_depth`).
* `claim` composes these; the dichotomy splits on `g = 0` or `g > 0`
  and reuses (a) and (b).
-/
import Collatz.G2Divergence.L876_LinearFloorBasesBoundedShadow.Statement

namespace Collatz.L876

open Filter Topology

/-! ## The orbit and its increments -/

theorem orbit_succ (n t : ℕ) : orbit n (t + 1) = collatzT (orbit n t) :=
  Function.iterate_succ_apply' collatzT t n

/-- An odd value steps to `(3 z_t + 1) / 2`. -/
theorem orbit_succ_odd {n t : ℕ} (h : Odd (orbit n t)) :
    2 * orbit n (t + 1) = 3 * orbit n t + 1 := by
  rw [orbit_succ, collatzT]
  obtain ⟨k, hk⟩ := h
  rw [hk]
  split_ifs with h2 <;> omega

/-- An even value steps to `z_t / 2`. -/
theorem orbit_succ_even {n t : ℕ} (h : ¬Odd (orbit n t)) :
    2 * orbit n (t + 1) = orbit n t := by
  rw [orbit_succ, collatzT]
  rw [Nat.not_odd_iff_even] at h
  obtain ⟨k, hk⟩ := h
  rw [hk]
  split_ifs with h2 <;> omega

theorem orbit_pos {n : ℕ} (hn : 0 < n) (t : ℕ) : 0 < orbit n t := by
  induction t with
  | zero => exact hn
  | succ t ih =>
    by_cases h : Odd (orbit n t)
    · have := orbit_succ_odd h
      omega
    · have := orbit_succ_even h
      rw [Nat.not_odd_iff_even] at h
      obtain ⟨k, hk⟩ := h
      omega

theorem orbit_pos_real {n : ℕ} (hn : 0 < n) (t : ℕ) : (0 : ℝ) < orbit n t := by
  exact_mod_cast orbit_pos hn t

theorem orbit_succ_odd_real {n t : ℕ} (h : Odd (orbit n t)) :
    (orbit n (t + 1) : ℝ) = (3 * orbit n t + 1) / 2 := by
  have h2 : ((2 * orbit n (t + 1) : ℕ) : ℝ) = ((3 * orbit n t + 1 : ℕ) : ℝ) := by
    rw [orbit_succ_odd h]
  push_cast at h2
  linarith

theorem orbit_succ_even_real {n t : ℕ} (h : ¬Odd (orbit n t)) :
    (orbit n (t + 1) : ℝ) = orbit n t / 2 := by
  have h2 : ((2 * orbit n (t + 1) : ℕ) : ℝ) = ((orbit n t : ℕ) : ℝ) := by
    rw [orbit_succ_even h]
  push_cast at h2
  linarith

/-- `log_2(3/2)`, the increment of `W` at an odd time, up to `eta`. -/
noncomputable def oddSlope : ℝ :=
  Real.logb 2 (3 / 2)

theorem oddSlope_pos : 0 < oddSlope :=
  Real.logb_pos one_lt_two (by norm_num)

theorem logb_three : Real.logb 2 3 = oddSlope + 1 := by
  rw [oddSlope, show (3 : ℝ) = 3 / 2 * 2 by norm_num, Real.logb_mul (by norm_num) (by norm_num),
    Real.logb_self_eq_one one_lt_two]
  norm_num

/-- `eta_t = log_2(1 + 1/(3 z_t))`. -/
noncomputable def eta (n t : ℕ) : ℝ :=
  Real.logb 2 (1 + 1 / (3 * (orbit n t : ℝ)))

/-- `W(t+1) - W(t) = log_2(3/2) + eta_t` at an odd time. -/
theorem logOrbit_succ_odd {n t : ℕ} (hn : 0 < n) (h : Odd (orbit n t)) :
    logOrbit n (t + 1) = logOrbit n t + oddSlope + eta n t := by
  have hz := orbit_pos_real hn t
  unfold logOrbit eta oddSlope
  rw [orbit_succ_odd_real h]
  have hsplit : (3 * (orbit n t : ℝ) + 1) / 2 =
      (orbit n t : ℝ) * (3 / 2) * (1 + 1 / (3 * (orbit n t : ℝ))) := by
    field_simp
  rw [hsplit, Real.logb_mul (by positivity) (by positivity),
    Real.logb_mul (by positivity) (by positivity)]

/-- `W(t+1) - W(t) = -1` at an even time. -/
theorem logOrbit_succ_even {n t : ℕ} (hn : 0 < n) (h : ¬Odd (orbit n t)) :
    logOrbit n (t + 1) = logOrbit n t - 1 := by
  have hz := orbit_pos_real hn t
  unfold logOrbit
  rw [orbit_succ_even_real h, Real.logb_div hz.ne' (by norm_num),
    Real.logb_self_eq_one one_lt_two]

theorem logOrbit_nonneg {n : ℕ} (hn : 0 < n) (t : ℕ) : 0 ≤ logOrbit n t := by
  have : (1 : ℝ) ≤ orbit n t := by exact_mod_cast orbit_pos hn t
  exact Real.logb_nonneg one_lt_two this

/-- Every increment of `W` is at most `1`, since `z_(t+1) ≤ 2 z_t`. -/
theorem logOrbit_succ_le {n : ℕ} (hn : 0 < n) (t : ℕ) :
    logOrbit n (t + 1) ≤ logOrbit n t + 1 := by
  have hz := orbit_pos_real hn t
  have hz1 := orbit_pos_real hn (t + 1)
  have hle : (orbit n (t + 1) : ℝ) ≤ 2 * orbit n t := by
    by_cases h : Odd (orbit n t)
    · rw [orbit_succ_odd_real h]
      have : (1 : ℝ) ≤ orbit n t := by exact_mod_cast orbit_pos hn t
      linarith
    · rw [orbit_succ_even_real h]
      linarith
  unfold logOrbit
  have := (Real.logb_le_logb one_lt_two hz1 (by positivity)).2 hle
  rw [Real.logb_mul (by norm_num) hz.ne', Real.logb_self_eq_one one_lt_two] at this
  linarith

/-- `eta_t ≤ (1/(3 z_t)) / log 2`. -/
theorem eta_le {n : ℕ} (hn : 0 < n) (t : ℕ) :
    eta n t ≤ 1 / (3 * (orbit n t : ℝ)) / Real.log 2 := by
  have hz := orbit_pos_real hn t
  unfold eta
  rw [Real.logb]
  apply div_le_div_of_nonneg_right _ (Real.log_pos one_lt_two).le
  have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 1 + 1 / (3 * (orbit n t : ℝ)) by positivity)
  linarith

/-- `eta_t` tends to zero: it is eventually at most any `ε > 0`. -/
theorem eventually_eta_le {n : ℕ} (hn : 0 < n) (hdiv : Tendsto (orbit n) atTop atTop)
    (ε : ℝ) (hε : 0 < ε) : ∃ T0 : ℕ, ∀ t, T0 ≤ t → eta n t ≤ ε := by
  have hl := Real.log_pos one_lt_two
  obtain ⟨T0, hT0⟩ := eventually_atTop.1 (tendsto_atTop.1 hdiv ⌈1 / (3 * ε * Real.log 2)⌉₊)
  refine ⟨T0, fun t ht => (eta_le hn t).trans ?_⟩
  have hz := orbit_pos_real hn t
  have hK : 1 / (3 * ε * Real.log 2) ≤ (orbit n t : ℝ) :=
    (Nat.le_ceil _).trans (by exact_mod_cast hT0 t ht)
  rw [div_le_iff₀ (by positivity)] at hK
  rw [div_div, div_le_iff₀ (by positivity)]
  nlinarith

/-! ## The range of `g` -/

/-- A linear bound from a uniform increment bound. -/
theorem le_of_step_le {f : ℕ → ℝ} {a : ℝ} {T0 : ℕ}
    (h : ∀ t, T0 ≤ t → f (t + 1) ≤ f t + a) (k : ℕ) : f (T0 + k) ≤ f T0 + a * k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have := h (T0 + k) (by omega)
    rw [← add_assoc]
    push_cast
    linarith

theorem logOrbit_le_linear {n : ℕ} (hn : 0 < n) (t : ℕ) :
    logOrbit n t ≤ logOrbit n 0 + t := by
  have := le_of_step_le (f := logOrbit n) (T0 := 0) (fun t _ => logOrbit_succ_le hn t) t
  simpa using this

theorem ratio_nonneg {n : ℕ} (hn : 0 < n) (t : ℕ) : 0 ≤ logOrbit n t / t :=
  div_nonneg (logOrbit_nonneg hn t) (Nat.cast_nonneg t)

theorem ratio_le {n : ℕ} (hn : 0 < n) (t : ℕ) : logOrbit n t / t ≤ logOrbit n 0 + 1 := by
  rcases Nat.eq_zero_or_pos t with rfl | ht
  · simp only [Nat.cast_zero, div_zero]
    linarith [logOrbit_nonneg hn 0]
  · have htr : (1 : ℝ) ≤ t := by exact_mod_cast ht
    rw [div_le_iff₀ (by positivity)]
    have := logOrbit_le_linear hn t
    nlinarith [logOrbit_nonneg hn 0]

theorem ratio_bddBelow {n : ℕ} (hn : 0 < n) :
    IsBoundedUnder (· ≥ ·) atTop (fun t : ℕ => logOrbit n t / t) :=
  isBoundedUnder_of ⟨0, fun t => ratio_nonneg hn t⟩

theorem ratio_cobdd {n : ℕ} (hn : 0 < n) :
    IsCoboundedUnder (· ≥ ·) atTop (fun t : ℕ => logOrbit n t / t) :=
  isCoboundedUnder_ge_of_le atTop (fun t => ratio_le hn t)

theorem growthRate_nonneg {n : ℕ} (hn : 0 < n) : 0 ≤ growthRate n :=
  le_liminf_of_le (ratio_cobdd hn) (Eventually.of_forall fun t => ratio_nonneg hn t)

theorem growthRate_le {n : ℕ} (hn : 0 < n) (hdiv : Tendsto (orbit n) atTop atTop) :
    growthRate n ≤ oddSlope := by
  refine le_of_forall_pos_le_add fun δ hδ => ?_
  obtain ⟨T0, hT0⟩ := eventually_eta_le hn hdiv (δ / 2) (by positivity)
  have hstep : ∀ t, T0 ≤ t → logOrbit n (t + 1) ≤ logOrbit n t + (oddSlope + δ / 2) := by
    intro t ht
    by_cases h : Odd (orbit n t)
    · rw [logOrbit_succ_odd hn h]
      linarith [hT0 t ht]
    · rw [logOrbit_succ_even hn h]
      linarith [oddSlope_pos]
  unfold growthRate
  refine liminf_le_of_frequently_le (Eventually.frequently ?_) (ratio_bddBelow hn)
  rw [eventually_atTop]
  refine ⟨T0 + ⌈2 * logOrbit n T0 / δ⌉₊ + 1, fun t ht => ?_⟩
  obtain ⟨k, rfl⟩ : ∃ k, t = T0 + k := ⟨t - T0, by omega⟩
  have hk := le_of_step_le hstep k
  have hW0 := logOrbit_nonneg hn T0
  have hceil : 2 * logOrbit n T0 / δ ≤ (k : ℝ) := by
    refine (Nat.le_ceil _).trans ?_
    exact_mod_cast (show ⌈2 * logOrbit n T0 / δ⌉₊ ≤ k by omega)
  rw [div_le_iff₀ hδ] at hceil
  have hkpos : (1 : ℝ) ≤ k := by exact_mod_cast (show 1 ≤ k by omega)
  rw [div_le_iff₀ (by push_cast; positivity)]
  push_cast
  nlinarith [oddSlope_pos, (Nat.cast_nonneg T0 : (0 : ℝ) ≤ T0)]

/-! ## Linear-floor times -/

/-- `F(t) = W(t) - c t`. -/
noncomputable def floorGap (n : ℕ) (c : ℝ) (t : ℕ) : ℝ :=
  logOrbit n t - c * t

/-- `u ∈ U_c` iff `F(u) ≤ F(u+s)` for every `s`. -/
theorem mem_floor_iff {n : ℕ} (hn : 0 < n) {c : ℝ} {u : ℕ} :
    u ∈ linearFloorSet n c ↔ ∀ s : ℕ, floorGap n c u ≤ floorGap n c (u + s) := by
  have key : ∀ s : ℕ, ((2 : ℝ) ^ (c * s) * orbit n u ≤ orbit n (u + s) ↔
      floorGap n c u ≤ floorGap n c (u + s)) := by
    intro s
    have hz := orbit_pos_real hn u
    rw [← Real.logb_le_logb one_lt_two (by positivity) (orbit_pos_real hn (u + s)),
      Real.logb_mul (by positivity) hz.ne', Real.logb_rpow (by norm_num) (by norm_num)]
    unfold floorGap logOrbit
    push_cast
    constructor <;> intro h <;> linarith
  exact forall_congr' key

/-- (a), first part: `U_c` is empty for `c > g`. -/
theorem floor_empty {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : growthRate n < c) :
    linearFloorSet n c = ∅ := by
  ext u
  simp only [Set.mem_empty_iff_false, iff_false]
  intro hu
  rw [mem_floor_iff hn] at hu
  set c' := (growthRate n + c) / 2 with hc'
  have hlt : growthRate n < c' := by rw [hc']; linarith
  have hfreq := frequently_lt_of_liminf_lt (ratio_cobdd hn) hlt
  have hcc : 0 < c - c' := by rw [hc']; linarith
  have hc0 : 0 < c := lt_of_le_of_lt (growthRate_nonneg hn) hc
  obtain ⟨s, hs, hsN⟩ := (hfreq.and_eventually
    (eventually_ge_atTop (u + ⌈c * u / (c - c')⌉₊ + 1))).exists
  obtain ⟨k, rfl⟩ : ∃ k, s = u + k := ⟨s - u, by omega⟩
  have hfl := hu k
  have hspos : (0 : ℝ) < ((u + k : ℕ) : ℝ) := by
    have : 1 ≤ u + k := by omega
    exact_mod_cast this
  rw [div_lt_iff₀ hspos] at hs
  have hceil : c * u / (c - c') ≤ ((u + k : ℕ) : ℝ) := by
    refine (Nat.le_ceil _).trans ?_
    exact_mod_cast (show ⌈c * u / (c - c')⌉₊ ≤ u + k by omega)
  rw [div_le_iff₀ hcc] at hceil
  have hW := logOrbit_nonneg hn u
  unfold floorGap at hfl
  nlinarith

/-- Every linear-floor time with `c > 0` is an odd time. -/
theorem floor_odd {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) : Odd (orbit n u) := by
  by_contra h
  have h1 := hu 1
  rw [orbit_succ_even_real h, Nat.cast_one, mul_one] at h1
  have h2 : (1 : ℝ) ≤ (2 : ℝ) ^ c := Real.one_le_rpow (by norm_num) hc.le
  have hz := orbit_pos_real hn u
  nlinarith [mul_le_mul_of_nonneg_right h2 hz.le]

/-! ## The tail minimum and the density bound -/

/-- `M(t) = min_{s ≥ t} F(s)`. -/
noncomputable def tailMin (n : ℕ) (c : ℝ) (t : ℕ) : ℝ :=
  ⨅ s : ℕ, floorGap n c (t + s)

theorem tailMin_le {n : ℕ} {c : ℝ} {m : ℝ} (hm : ∀ s, m ≤ floorGap n c s) (t s : ℕ) :
    tailMin n c t ≤ floorGap n c (t + s) :=
  ciInf_le ⟨m, by rintro _ ⟨s, rfl⟩; exact hm _⟩ s

theorem le_tailMin {n : ℕ} {c : ℝ} {a : ℝ} {t : ℕ} (h : ∀ s, a ≤ floorGap n c (t + s)) :
    a ≤ tailMin n c t :=
  le_ciInf h

/-- Off `U_c` the tail minimum does not move. -/
theorem tailMin_eq_of_not_mem {n : ℕ} (hn : 0 < n) {c : ℝ} {m : ℝ}
    (hm : ∀ s, m ≤ floorGap n c s) {t : ℕ} (ht : t ∉ linearFloorSet n c) :
    tailMin n c t = tailMin n c (t + 1) := by
  rw [mem_floor_iff hn] at ht
  push Not at ht
  obtain ⟨s0, hs0⟩ := ht
  have hs0' : s0 ≠ 0 := by
    rintro rfl
    simp at hs0
  obtain ⟨s1, rfl⟩ : ∃ s1, s0 = s1 + 1 := ⟨s0 - 1, by omega⟩
  apply le_antisymm
  · refine le_tailMin fun s => ?_
    have := tailMin_le hm t (s + 1)
    rwa [show t + (s + 1) = t + 1 + s by omega] at this
  · refine le_tailMin fun s => ?_
    rcases s with _ | s
    · have := tailMin_le hm (t + 1) s1
      rw [show t + 1 + s1 = t + (s1 + 1) by omega] at this
      simp only [add_zero]
      linarith
    · have := tailMin_le hm (t + 1) s
      rwa [show t + 1 + s = t + (s + 1) by omega] at this

/-- On `U_c` the tail minimum rises by at most the increment of `F`. -/
theorem tailMin_step_of_mem {n : ℕ} (hn : 0 < n) {c : ℝ} {m : ℝ}
    (hm : ∀ s, m ≤ floorGap n c s) {t : ℕ} (ht : t ∈ linearFloorSet n c) :
    tailMin n c (t + 1) - tailMin n c t ≤ floorGap n c (t + 1) - floorGap n c t := by
  rw [mem_floor_iff hn] at ht
  have h1 : floorGap n c t ≤ tailMin n c t := le_tailMin ht
  have h2 := tailMin_le hm (t + 1) 0
  simp only [add_zero] at h2
  linarith

theorem floorCount_succ_of_mem {n : ℕ} {c : ℝ} {T : ℕ} (h : T ∈ linearFloorSet n c) :
    floorCount n c (T + 1) = floorCount n c T + 1 := by
  unfold floorCount
  rw [Nat.count_succ]
  simp [h]

theorem floorCount_succ_of_not_mem {n : ℕ} {c : ℝ} {T : ℕ} (h : T ∉ linearFloorSet n c) :
    floorCount n c (T + 1) = floorCount n c T := by
  unfold floorCount
  rw [Nat.count_succ]
  simp [h]

theorem floorCount_le (n : ℕ) (c : ℝ) (T : ℕ) : floorCount n c T ≤ T := by
  classical
  unfold floorCount
  exact Nat.count_le _

/-- Summing the rises: `M(T) - M(T_0) ≤ a #(U_c ∩ [T_0, T))`. -/
theorem tailMin_telescope {n : ℕ} (hn : 0 < n) {c : ℝ} {m : ℝ}
    (hm : ∀ s, m ≤ floorGap n c s) {a : ℝ} {T0 : ℕ}
    (ha : ∀ t, T0 ≤ t → t ∈ linearFloorSet n c → floorGap n c (t + 1) - floorGap n c t ≤ a)
    (k : ℕ) :
    tailMin n c (T0 + k) - tailMin n c T0 ≤
      a * ((floorCount n c (T0 + k) : ℝ) - floorCount n c T0) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← add_assoc]
    by_cases h : T0 + k ∈ linearFloorSet n c
    · rw [floorCount_succ_of_mem h]
      have h1 := tailMin_step_of_mem hn hm h
      have h2 := ha (T0 + k) (by omega) h
      push_cast
      linarith
    · rw [floorCount_succ_of_not_mem h, ← tailMin_eq_of_not_mem hn hm h]
      exact ih

/-- For `g' < g`, eventually `W(s) ≥ g' s`. -/
theorem eventually_linear_lower {n : ℕ} (hn : 0 < n) {g' : ℝ} (hg : g' < growthRate n) :
    ∃ S : ℕ, ∀ s, S ≤ s → g' * s ≤ logOrbit n s := by
  obtain ⟨S, hS⟩ := eventually_atTop.1 (eventually_lt_of_lt_liminf hg (ratio_bddBelow hn))
  refine ⟨S + 1, fun s hs => ?_⟩
  have h := hS s (by omega)
  have hspos : (0 : ℝ) < s := by exact_mod_cast (show 0 < s by omega)
  rw [lt_div_iff₀ hspos] at h
  exact h.le

/-- (a), second part: the lower-density bound. -/
theorem floor_density {n : ℕ} (hn : 0 < n) (hdiv : Tendsto (orbit n) atTop atTop) {c : ℝ}
    (hc : 0 < c) (hcg : c < growthRate n) :
    (growthRate n - c) / (oddSlope - c) ≤ lowerDensity n c := by
  have hgL := growthRate_le hn hdiv
  set g := growthRate n with hg
  have hLc : 0 < oddSlope - c := by linarith
  unfold lowerDensity
  refine le_of_forall_lt_imp_le_of_dense fun b hb => ?_
  have hcob : IsCoboundedUnder (· ≥ ·) atTop (fun T : ℕ => (floorCount n c T : ℝ) / T) := by
    refine isCoboundedUnder_ge_of_le atTop (x := 1) fun T => ?_
    rcases Nat.eq_zero_or_pos T with rfl | hT
    · simp
    · rw [div_le_iff₀ (by exact_mod_cast hT), one_mul]
      exact_mod_cast floorCount_le n c T
  refine le_liminf_of_le hcob ?_
  by_cases hb0 : b ≤ 0
  · exact Eventually.of_forall fun T => hb0.trans (by positivity)
  push Not at hb0
  rw [lt_div_iff₀ hLc] at hb
  set d := (g - c) - b * (oddSlope - c) with hd
  have hdpos : 0 < d := by rw [hd]; linarith
  obtain ⟨S, hS⟩ := eventually_linear_lower hn (g' := g - d / 4) (by linarith)
  obtain ⟨T0, hT0⟩ := eventually_eta_le hn hdiv (d / (4 * b)) (by positivity)
  have hgc : 0 < g - d / 4 - c := by rw [hd]; nlinarith
  have hm : ∀ s, -(c * S) ≤ floorGap n c s := by
    intro s
    unfold floorGap
    by_cases hs : S ≤ s
    · have := hS s hs
      have : (0 : ℝ) ≤ (g - d / 4 - c) * s := by positivity
      nlinarith [(Nat.cast_nonneg S : (0 : ℝ) ≤ S)]
    · have : (s : ℝ) ≤ S := by exact_mod_cast (show s ≤ S by omega)
      nlinarith [logOrbit_nonneg hn s]
  set a := oddSlope - c + d / (4 * b) with ha_def
  have hapos : 0 < a := by rw [ha_def]; positivity
  have ha : ∀ t, T0 ≤ t → t ∈ linearFloorSet n c → floorGap n c (t + 1) - floorGap n c t ≤ a := by
    intro t ht hu
    have hodd := floor_odd hn hc hu
    unfold floorGap
    rw [logOrbit_succ_odd hn hodd]
    push_cast
    linarith [hT0 t ht]
  have hM : ∀ T, S ≤ T → (g - d / 4 - c) * T ≤ tailMin n c T := by
    intro T hT
    refine le_tailMin fun s => ?_
    have := hS (T + s) (by omega)
    unfold floorGap
    push_cast at this ⊢
    nlinarith [(Nat.cast_nonneg s : (0 : ℝ) ≤ s)]
  have hba : b * a = g - d / 4 - c - d / 2 := by
    rw [ha_def, hd]
    field_simp
    ring
  filter_upwards [eventually_ge_atTop (T0 + S + ⌈2 * |tailMin n c T0| / d⌉₊ + 1)] with T hT
  obtain ⟨k, rfl⟩ : ∃ k, T = T0 + k := ⟨T - T0, by omega⟩
  have htel := tailMin_telescope hn hm ha k
  have hMT := hM (T0 + k) (by omega)
  have hceil : 2 * |tailMin n c T0| / d ≤ ((T0 + k : ℕ) : ℝ) := by
    refine (Nat.le_ceil _).trans ?_
    exact_mod_cast (show ⌈2 * |tailMin n c T0| / d⌉₊ ≤ T0 + k by omega)
  rw [div_le_iff₀ hdpos] at hceil
  have hTpos : (0 : ℝ) < ((T0 + k : ℕ) : ℝ) := by
    exact_mod_cast (show 0 < T0 + k by omega)
  rw [le_div_iff₀ hTpos]
  have habs := le_abs_self (tailMin n c T0)
  have hc0 : (0 : ℝ) ≤ a * floorCount n c T0 := by positivity
  have key : a * (b * ((T0 + k : ℕ) : ℝ)) ≤ a * floorCount n c (T0 + k) := by
    have e : a * (b * ((T0 + k : ℕ) : ℝ)) = (g - d / 4 - c - d / 2) * ((T0 + k : ℕ) : ℝ) := by
      rw [← hba]
      ring
    rw [e]
    nlinarith
  exact le_of_mul_le_mul_left key hapos

/-- The density bound is positive. -/
theorem density_bound_pos {n : ℕ} (hn : 0 < n) (hdiv : Tendsto (orbit n) atTop atTop) {c : ℝ}
    (hcg : c < growthRate n) : 0 < (growthRate n - c) / (oddSlope - c) := by
  have hgL := growthRate_le hn hdiv
  exact div_pos (by linarith) (by linarith)

/-! ## Clause (b): the geometric floor -/

theorem two_rpow_mul_nat (c : ℝ) (s : ℕ) : (2 : ℝ) ^ (c * s) = ((2 : ℝ) ^ c) ^ s := by
  rw [Real.rpow_mul (by norm_num), Real.rpow_natCast]

/-- `1/z_(u+s) ≤ (1/z_u) (2^(-c))^s` on `U_c`. -/
theorem recip_le {n : ℕ} (hn : 0 < n) {c : ℝ} {u : ℕ} (hu : u ∈ linearFloorSet n c) (s : ℕ) :
    1 / (orbit n (u + s) : ℝ) ≤ 1 / (orbit n u : ℝ) * (1 / (2 : ℝ) ^ c) ^ s := by
  have hz := orbit_pos_real hn u
  have h := hu s
  rw [two_rpow_mul_nat] at h
  have hp : (0 : ℝ) < ((2 : ℝ) ^ c) ^ s := by positivity
  calc 1 / (orbit n (u + s) : ℝ) ≤ 1 / (((2 : ℝ) ^ c) ^ s * orbit n u) :=
        one_div_le_one_div_of_le (by positivity) h
    _ = 1 / (orbit n u : ℝ) * (1 / (2 : ℝ) ^ c) ^ s := by
        rw [div_pow, one_pow]
        field_simp

theorem ratio_lt_one {c : ℝ} (hc : 0 < c) : 1 / (2 : ℝ) ^ c < 1 := by
  have : (1 : ℝ) < (2 : ℝ) ^ c := Real.one_lt_rpow (by norm_num) hc
  rw [div_lt_one (by positivity)]
  exact this

theorem recip_summable {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) : Summable (fun s : ℕ => 1 / (orbit n (u + s) : ℝ)) :=
  Summable.of_nonneg_of_le (fun s => (one_div_pos.2 (orbit_pos_real hn (u + s))).le)
    (recip_le hn hu)
    ((summable_geometric_of_lt_one (by positivity) (ratio_lt_one hc)).mul_left _)

theorem recip_tsum_le {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) :
    ∑' s : ℕ, 1 / (orbit n (u + s) : ℝ) ≤
      (2 : ℝ) ^ c / (((2 : ℝ) ^ c - 1) * orbit n u) := by
  have hz := orbit_pos_real hn u
  have h2 : (1 : ℝ) < (2 : ℝ) ^ c := Real.one_lt_rpow (by norm_num) hc
  have hg := summable_geometric_of_lt_one (by positivity) (ratio_lt_one hc)
  calc ∑' s : ℕ, 1 / (orbit n (u + s) : ℝ)
        ≤ ∑' s : ℕ, 1 / (orbit n u : ℝ) * (1 / (2 : ℝ) ^ c) ^ s :=
          Summable.tsum_le_tsum (recip_le hn hu) (recip_summable hn hc hu) (hg.mul_left _)
    _ = 1 / (orbit n u : ℝ) * (1 - 1 / (2 : ℝ) ^ c)⁻¹ := by
          rw [tsum_mul_left, tsum_geometric_of_lt_one (by positivity) (ratio_lt_one hc)]
    _ = (2 : ℝ) ^ c / (((2 : ℝ) ^ c - 1) * orbit n u) := by
          have : (2 : ℝ) ^ c - 1 ≠ 0 := by linarith
          field_simp

theorem recip_summable_tail {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) (k : ℕ) :
    Summable (fun s : ℕ => 1 / (orbit n (u + k + s) : ℝ)) := by
  have := (summable_nat_add_iff k).2 (recip_summable hn hc hu)
  refine this.congr fun s => ?_
  rw [show u + (s + k) = u + k + s by omega]

/-! ## Clause (b): the shadow product -/

theorem shadowFactor_pos {n : ℕ} (hn : 0 < n) (s : ℕ) : 0 < shadowFactor n s := by
  have hz := orbit_pos_real hn s
  unfold shadowFactor
  split_ifs <;> positivity

theorem one_le_shadowFactor {n : ℕ} (hn : 0 < n) (s : ℕ) : 1 ≤ shadowFactor n s := by
  have hz := orbit_pos_real hn s
  unfold shadowFactor
  split_ifs
  · have : 0 < 1 / (3 * (orbit n s : ℝ)) := by positivity
    linarith
  · exact le_rfl

theorem log_shadowFactor_nonneg {n : ℕ} (hn : 0 < n) (s : ℕ) :
    0 ≤ Real.log (shadowFactor n s) :=
  Real.log_nonneg (one_le_shadowFactor hn s)

theorem log_shadowFactor_le {n : ℕ} (hn : 0 < n) (s : ℕ) :
    Real.log (shadowFactor n s) ≤ 1 / 3 * (1 / (orbit n s : ℝ)) := by
  have hz := orbit_pos_real hn s
  have := Real.log_le_sub_one_of_pos (shadowFactor_pos hn s)
  have e : 1 / 3 * (1 / (orbit n s : ℝ)) = 1 / (3 * (orbit n s : ℝ)) := by
    field_simp
  rw [e]
  unfold shadowFactor at this ⊢
  split_ifs at this ⊢
  · linarith
  · rw [Real.log_one]
    positivity

/-- The log-sum `log P_t = ∑_s log(factor(t+s))`. -/
noncomputable def logShadow (n t : ℕ) : ℝ :=
  ∑' s : ℕ, Real.log (shadowFactor n (t + s))

theorem log_summable {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) {t : ℕ} (ht : u ≤ t) :
    Summable (fun s : ℕ => Real.log (shadowFactor n (t + s))) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le ht
  exact Summable.of_nonneg_of_le (fun _ => log_shadowFactor_nonneg hn _)
    (fun _ => log_shadowFactor_le hn _) ((recip_summable_tail hn hc hu k).mul_left (1 / 3))

theorem shadow_multipliable {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) {t : ℕ} (ht : u ≤ t) :
    Multipliable (fun s : ℕ => shadowFactor n (t + s)) :=
  Real.multipliable_of_summable_log (fun _ => shadowFactor_pos hn _) (log_summable hn hc hu ht)

theorem shadowProduct_eq_exp {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) {t : ℕ} (ht : u ≤ t) :
    shadowProduct n t = Real.exp (logShadow n t) :=
  (Real.rexp_tsum_eq_tprod (fun _ => shadowFactor_pos hn _) (log_summable hn hc hu ht)).symm

theorem logShadow_nonneg {n : ℕ} (hn : 0 < n) (t : ℕ) : 0 ≤ logShadow n t :=
  tsum_nonneg fun _ => log_shadowFactor_nonneg hn _

theorem one_le_shadowProduct {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) {t : ℕ} (ht : u ≤ t) : 1 ≤ shadowProduct n t := by
  rw [shadowProduct_eq_exp hn hc hu ht]
  exact Real.one_le_exp (logShadow_nonneg hn t)

theorem shadowError_nonneg {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) {t : ℕ} (ht : u ≤ t) : 0 ≤ shadowError n t := by
  unfold shadowError
  have := one_le_shadowProduct hn hc hu ht
  have := orbit_pos_real hn t
  nlinarith

/-- `P_t = factor(t) P_(t+1)`. -/
theorem shadowProduct_succ {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) {t : ℕ} (ht : u ≤ t) :
    shadowProduct n t = shadowFactor n t * shadowProduct n (t + 1) := by
  have hsplit : logShadow n t = Real.log (shadowFactor n t) + logShadow n (t + 1) := by
    unfold logShadow
    rw [(log_summable hn hc hu ht).tsum_eq_zero_add]
    simp only [add_zero]
    congr 1
    refine tsum_congr fun s => ?_
    rw [show t + (s + 1) = t + 1 + s by omega]
  rw [shadowProduct_eq_exp hn hc hu ht, shadowProduct_eq_exp hn hc hu (by omega), hsplit,
    Real.exp_add, Real.exp_log (shadowFactor_pos hn t)]

/-- `S_t = z_t P_t = z_t + r_t`. -/
theorem orbit_add_shadowError (n t : ℕ) :
    (orbit n t : ℝ) + shadowError n t = orbit n t * shadowProduct n t := by
  unfold shadowError
  ring

/-- The shadow cocycle step: `S_(t+1) = (3/2) S_t` at odd `z_t`, `S_t / 2` at even. -/
theorem shadow_step {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) {t : ℕ} (ht : u ≤ t) :
    (orbit n (t + 1) : ℝ) * shadowProduct n (t + 1) =
      (if Odd (orbit n t) then 3 else 1) / 2 * ((orbit n t : ℝ) * shadowProduct n t) := by
  have hz := orbit_pos_real hn t
  rw [shadowProduct_succ hn hc hu ht]
  by_cases h : Odd (orbit n t)
  · rw [orbit_succ_odd_real h]
    unfold shadowFactor
    simp only [h, ↓reduceIte]
    field_simp
  · rw [orbit_succ_even_real h]
    unfold shadowFactor
    simp only [h, ↓reduceIte]
    ring

theorem oddCount_succ (n u N : ℕ) :
    oddCount n u (N + 1) = oddCount n u N + if Odd (orbit n (u + N)) then 1 else 0 := by
  unfold oddCount
  rw [Nat.count_succ]

/-- `z_(u+N) + r_(u+N) = (z_u + r_u) 3^(O_u(N)) / 2^N`. -/
theorem shadow_cocycle {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) (N : ℕ) :
    (orbit n (u + N) : ℝ) + shadowError n (u + N) =
      ((orbit n u : ℝ) + shadowError n u) * 3 ^ oddCount n u N / 2 ^ N := by
  induction N with
  | zero => simp [oddCount]
  | succ N ih =>
    rw [orbit_add_shadowError] at ih ⊢
    rw [← add_assoc, shadow_step hn hc hu (by omega), ih, oddCount_succ]
    by_cases h : Odd (orbit n (u + N))
    · simp only [h, ↓reduceIte, pow_succ]
      field_simp
    · simp only [h, ↓reduceIte, add_zero, pow_succ]
      field_simp

/-! ## Clause (b): the bound on `r_u` -/

theorem logShadow_le {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) : logShadow n u ≤ shadowConst c / orbit n u := by
  have hz := orbit_pos_real hn u
  have h2 : (1 : ℝ) < (2 : ℝ) ^ c := Real.one_lt_rpow (by norm_num) hc
  calc logShadow n u ≤ ∑' s : ℕ, 1 / 3 * (1 / (orbit n (u + s) : ℝ)) :=
        Summable.tsum_le_tsum (fun _ => log_shadowFactor_le hn _) (log_summable hn hc hu le_rfl)
          ((recip_summable hn hc hu).mul_left _)
    _ = 1 / 3 * ∑' s : ℕ, 1 / (orbit n (u + s) : ℝ) := tsum_mul_left
    _ ≤ 1 / 3 * ((2 : ℝ) ^ c / (((2 : ℝ) ^ c - 1) * orbit n u)) := by
        have := recip_tsum_le hn hc hu
        linarith
    _ = shadowConst c / orbit n u := by
        unfold shadowConst
        have : (2 : ℝ) ^ c - 1 ≠ 0 := by linarith
        field_simp

theorem logShadow_pos {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) : 0 < logShadow n u := by
  have hodd := floor_odd hn hc hu
  have hz := orbit_pos_real hn u
  have h0 : 0 < Real.log (shadowFactor n (u + 0)) := by
    apply Real.log_pos
    unfold shadowFactor
    simp only [add_zero, hodd, ↓reduceIte]
    have : 0 < 1 / (3 * (orbit n u : ℝ)) := by positivity
    linarith
  exact h0.trans_le ((log_summable hn hc hu le_rfl).le_tsum 0
    (fun j _ => log_shadowFactor_nonneg hn _))

/-- `0 < r_u ≤ K_c exp(K_c / z_u)`. -/
theorem shadowError_bounds {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) :
    0 < shadowError n u ∧
      shadowError n u ≤ shadowConst c * Real.exp (shadowConst c / orbit n u) := by
  have hz := orbit_pos_real hn u
  have hpos := logShadow_pos hn hc hu
  have hle := logShadow_le hn hc hu
  have hP := shadowProduct_eq_exp hn hc hu le_rfl
  unfold shadowError
  rw [hP]
  set y := logShadow n u
  constructor
  · have := Real.add_one_lt_exp hpos.ne'
    have : 0 < Real.exp y - 1 := by linarith
    positivity
  · -- `exp y - 1 ≤ y exp y`
    have h1 : Real.exp y - 1 ≤ y * Real.exp y := by
      have := Real.add_one_le_exp (-y)
      have e : Real.exp (-y) * Real.exp y = 1 := by rw [← Real.exp_add]; simp
      nlinarith [Real.exp_pos y]
    have h2 : y * Real.exp y ≤ shadowConst c / orbit n u * Real.exp (shadowConst c / orbit n u) :=
      mul_le_mul hle (Real.exp_le_exp.2 hle) (Real.exp_pos y).le (hpos.le.trans hle)
    calc (orbit n u : ℝ) * (Real.exp y - 1)
        ≤ orbit n u * (shadowConst c / orbit n u * Real.exp (shadowConst c / orbit n u)) := by
          apply mul_le_mul_of_nonneg_left (h1.trans h2) hz.le
      _ = shadowConst c * Real.exp (shadowConst c / orbit n u) := by
          field_simp

/-! ## Clause (b): the series for `r_u` -/

/-- The term of the series at offset `s`: `2^s / 3^(O_u(s)+1)` at an odd
offset, `0` otherwise. -/
noncomputable def seriesTerm (n u s : ℕ) : ℝ :=
  if Odd (orbit n (u + s)) then (2 : ℝ) ^ s / 3 ^ (oddCount n u s + 1) else 0

theorem seriesTerm_nonneg (n u s : ℕ) : 0 ≤ seriesTerm n u s := by
  unfold seriesTerm
  split_ifs <;> positivity

/-- The partial sums telescope: `∑_(s<N) term(s) = 2^N z_(u+N) / 3^(O_u(N)) - z_u`. -/
theorem seriesTerm_partial {n : ℕ} (u N : ℕ) :
    ∑ s ∈ Finset.range N, seriesTerm n u s =
      (2 : ℝ) ^ N / 3 ^ oddCount n u N * orbit n (u + N) - orbit n u := by
  induction N with
  | zero => simp [oddCount]
  | succ N ih =>
    rw [Finset.sum_range_succ, ih, oddCount_succ, ← add_assoc]
    unfold seriesTerm
    by_cases h : Odd (orbit n (u + N))
    · rw [orbit_succ_odd_real h]
      simp only [h, ↓reduceIte, pow_succ]
      field_simp
      ring
    · rw [orbit_succ_even_real h]
      simp only [h, ↓reduceIte, add_zero, pow_succ]
      field_simp

/-- `r_u = ∑_(s<N) term(s) + (2^N / 3^(O_u(N))) r_(u+N)`. -/
theorem shadowError_split {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) (N : ℕ) :
    shadowError n u = ∑ s ∈ Finset.range N, seriesTerm n u s +
      (2 : ℝ) ^ N / 3 ^ oddCount n u N * shadowError n (u + N) := by
  have h := shadow_cocycle hn hc hu N
  rw [seriesTerm_partial]
  have e : (2 : ℝ) ^ N / 3 ^ oddCount n u N * ((orbit n (u + N) : ℝ) + shadowError n (u + N)) =
      (orbit n u : ℝ) + shadowError n u := by
    rw [h]
    field_simp
  linarith [e]

/-- `P_(u+N) → 1`, a tail of the convergent product. -/
theorem shadowProduct_tendsto_one {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) :
    Tendsto (fun N : ℕ => shadowProduct n (u + N)) atTop (𝓝 1) := by
  have hlog : Tendsto (fun N : ℕ => logShadow n (u + N)) atTop (𝓝 0) := by
    have := tendsto_sum_nat_add (fun k : ℕ => Real.log (shadowFactor n (u + k)))
    refine this.congr fun N => ?_
    unfold logShadow
    refine tsum_congr fun s => ?_
    rw [show u + (s + N) = u + N + s by omega]
  have hexp := (Real.continuous_exp.tendsto 0).comp hlog
  rw [Real.exp_zero] at hexp
  refine hexp.congr fun N => ?_
  exact (shadowProduct_eq_exp hn hc hu (by omega)).symm

/-- The remainder `(2^N / 3^(O_u(N))) r_(u+N)` tends to zero. -/
theorem remainder_tendsto_zero {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) :
    Tendsto (fun N : ℕ => (2 : ℝ) ^ N / 3 ^ oddCount n u N * shadowError n (u + N))
      atTop (𝓝 0) := by
  have hP := shadowProduct_tendsto_one hn hc hu
  have hup : Tendsto (fun N : ℕ =>
      ((orbit n u : ℝ) + shadowError n u) * (shadowProduct n (u + N) - 1)) atTop (𝓝 0) := by
    have := (hP.sub_const 1).const_mul ((orbit n u : ℝ) + shadowError n u)
    simpa using this
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hup (fun N => ?_)
    (fun N => ?_)
  · exact mul_nonneg (by positivity) (shadowError_nonneg hn hc hu (by omega))
  · -- the remainder is `D_N (P_(u+N) - 1)` with `D_N ≤ z_u + r_u`
    have hsplit := shadowError_split hn hc hu N
    have hpart := seriesTerm_partial (n := n) u N
    have hsum : 0 ≤ ∑ s ∈ Finset.range N, seriesTerm n u s :=
      Finset.sum_nonneg fun s _ => seriesTerm_nonneg n u s
    have hP1 : 0 ≤ shadowProduct n (u + N) - 1 := by
      linarith [one_le_shadowProduct hn hc hu (show u ≤ u + N by omega)]
    have hD : (2 : ℝ) ^ N / 3 ^ oddCount n u N * orbit n (u + N) ≤
        (orbit n u : ℝ) + shadowError n u := by
      have := shadowError_nonneg hn hc hu (show u ≤ u + N by omega)
      have : 0 ≤ (2 : ℝ) ^ N / 3 ^ oddCount n u N * shadowError n (u + N) := by positivity
      linarith
    have e : (2 : ℝ) ^ N / 3 ^ oddCount n u N * shadowError n (u + N) =
        (2 : ℝ) ^ N / 3 ^ oddCount n u N * orbit n (u + N) * (shadowProduct n (u + N) - 1) := by
      unfold shadowError
      ring
    rw [e]
    exact mul_le_mul_of_nonneg_right hD hP1

/-- The offsets with odd `z_(u+s)` are infinite on a positive orbit. -/
theorem oddOffsets_infinite {n : ℕ} (hn : 0 < n) (u : ℕ) :
    (Set.ofPred (fun s => Odd (orbit n (u + s)))).Infinite := by
  refine Set.infinite_of_forall_exists_gt fun m => ?_
  by_contra hcon
  push Not at hcon
  have heven : ∀ s, m < s → ¬Odd (orbit n (u + s)) := by
    intro s hs hodd
    exact absurd (hcon s hodd) (by omega)
  have hhalf : ∀ k, 2 ^ k * orbit n (u + (m + 1) + k) = orbit n (u + (m + 1)) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have h := orbit_succ_even (heven (m + 1 + k) (by omega))
      rw [show u + (m + 1 + k) = u + (m + 1) + k by omega] at h
      rw [← add_assoc, pow_succ, mul_assoc, h, ih]
  have h := hhalf (orbit n (u + (m + 1)))
  have hpos := orbit_pos hn (u + (m + 1) + orbit n (u + (m + 1)))
  have hlt : orbit n (u + (m + 1)) < 2 ^ orbit n (u + (m + 1)) := Nat.lt_two_pow_self
  have : 2 ^ orbit n (u + (m + 1)) ≤
      2 ^ orbit n (u + (m + 1)) * orbit n (u + (m + 1) + orbit n (u + (m + 1))) :=
    Nat.le_mul_of_pos_right _ hpos
  omega

/-- `r_u = ∑_j 2^(e_j) / 3^(j+1)`. -/
theorem shadowError_hasSum {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) :
    HasSum (fun j : ℕ => (2 : ℝ) ^ oddOffset n u j / 3 ^ (j + 1)) (shadowError n u) := by
  have hterm : HasSum (seriesTerm n u) (shadowError n u) := by
    rw [hasSum_iff_tendsto_nat_of_nonneg (seriesTerm_nonneg n u)]
    have := (remainder_tendsto_zero hn hc hu).const_sub (shadowError n u)
    rw [sub_zero] at this
    refine this.congr fun N => ?_
    rw [shadowError_split hn hc hu N]
    ring
  have hinf := oddOffsets_infinite hn u
  have hinj := (Nat.nth_strictMono hinf).injective
  have hzero : ∀ x ∉ Set.range (Nat.nth fun s => Odd (orbit n (u + s))), seriesTerm n u x = 0 := by
    intro x hx
    rw [Nat.range_nth_of_infinite hinf] at hx
    unfold seriesTerm
    rw [ite_eq_right_iff]
    intro hodd
    exact absurd hodd hx
  rw [← hinj.hasSum_iff hzero] at hterm
  refine hterm.congr_fun fun j => ?_
  have hmem := Nat.nth_mem_of_infinite hinf j
  have hcount : oddCount n u (Nat.nth (fun s => Odd (orbit n (u + s))) j) = j :=
    Nat.count_nth_of_infinite hinf j
  simp only [Function.comp, seriesTerm, oddOffset]
  simp only [hmem, ↓reduceIte, hcount]

/-- (b) at one time: every bound of `shadowBounds`. -/
theorem shadow_bounds {n : ℕ} (hn : 0 < n) {c : ℝ} (hc : 0 < c) {u : ℕ}
    (hu : u ∈ linearFloorSet n c) : shadowBounds n c u :=
  ⟨⟨recip_summable hn hc hu, recip_tsum_le hn hc hu⟩,
    fun _ ht => shadow_multipliable hn hc hu ht,
    shadowError_bounds hn hc hu,
    shadow_cocycle hn hc hu,
    shadowError_hasSum hn hc hu⟩

/-! ## Clause (c): the depth ceiling -/

/-- A run of odd values `z_t, ..., z_(t+j)` forces `2^(j+1) ∣ z_t + 1`. -/
theorem run_dvd {n : ℕ} (j : ℕ) :
    ∀ t, (∀ i ≤ j, Odd (orbit n (t + i))) → 2 ^ (j + 1) ∣ orbit n t + 1 := by
  induction j with
  | zero =>
    intro t h
    obtain ⟨k, hk⟩ := h 0 le_rfl
    rw [add_zero] at hk
    exact ⟨k + 1, by omega⟩
  | succ j ih =>
    intro t h
    have h1 := ih (t + 1) fun i hi => by
      have := h (i + 1) (by omega)
      rwa [show t + (i + 1) = t + 1 + i by omega] at this
    have h0 := h 0 (Nat.zero_le _)
    rw [add_zero] at h0
    have hstep := orbit_succ_odd h0
    have h2 : 2 ^ (j + 1 + 1) ∣ 3 * (orbit n t + 1) := by
      rw [pow_succ, mul_comm, show 3 * (orbit n t + 1) = 2 * (orbit n (t + 1) + 1) by omega]
      exact mul_dvd_mul_left 2 h1
    exact (Nat.Coprime.pow_left _ (by norm_num : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h2

/-- Under the ceiling, every `B+1` consecutive times contain an even value. -/
theorem run_bound {n : ℕ} {B : ℕ}
    (hB : ∀ t : ℕ, Odd (orbit n t) → padicValNat 2 (orbit n t + 1) ≤ B) (t : ℕ) :
    ∃ i ≤ B, ¬Odd (orbit n (t + i)) := by
  by_contra hcon
  push Not at hcon
  have hd := run_dvd B t hcon
  have h0 := hcon 0 (Nat.zero_le _)
  rw [add_zero] at h0
  have hle := (padicValNat_dvd_iff_le (p := 2) (by omega)).1 hd
  have := hB t h0
  omega

/-- `O(N)`: the number of odd `z_t` with `t < N`. -/
def oddTotal (n N : ℕ) : ℕ :=
  Nat.count (fun s => Odd (orbit n s)) N

theorem oddTotal_block {n : ℕ} {B : ℕ}
    (hB : ∀ t : ℕ, Odd (orbit n t) → padicValNat 2 (orbit n t + 1) ≤ B) (t : ℕ) :
    oddTotal n (t + (B + 1)) ≤ oddTotal n t + B := by
  unfold oddTotal
  rw [Nat.count_add]
  obtain ⟨i, hi, hev⟩ := run_bound hB t
  have hlt : Nat.count (fun k => Odd (orbit n (t + k))) (B + 1) < B + 1 := by
    rw [Nat.count_eq_card_filter_range]
    calc (Finset.filter (fun k => Odd (orbit n (t + k))) (Finset.range (B + 1))).card
        < (Finset.range (B + 1)).card :=
          Finset.card_lt_card (Finset.filter_ssubset.2 ⟨i, Finset.mem_range.2 (by omega), hev⟩)
      _ = B + 1 := Finset.card_range _
  omega

theorem oddTotal_blocks {n : ℕ} {B : ℕ}
    (hB : ∀ t : ℕ, Odd (orbit n t) → padicValNat 2 (orbit n t + 1) ≤ B) (k : ℕ) :
    oddTotal n (k * (B + 1)) ≤ k * B := by
  induction k with
  | zero => simp [oddTotal]
  | succ k ih =>
    have := oddTotal_block hB (k * (B + 1))
    rw [show (k + 1) * (B + 1) = k * (B + 1) + (B + 1) by ring]
    nlinarith

/-- `O(N) ≤ (B/(B+1)) N + B`. -/
theorem oddTotal_le {n : ℕ} {B : ℕ}
    (hB : ∀ t : ℕ, Odd (orbit n t) → padicValNat 2 (orbit n t + 1) ≤ B) (N : ℕ) :
    (oddTotal n N : ℝ) ≤ (B / (B + 1) : ℝ) * N + B := by
  set k := N / (B + 1)
  have hN : N ≤ (k + 1) * (B + 1) := by
    have h1 : (B + 1) * k + N % (B + 1) = N := Nat.div_add_mod N (B + 1)
    have h2 := Nat.mod_lt N (show B + 1 > 0 by omega)
    rw [mul_comm] at h1
    rw [show (k + 1) * (B + 1) = k * (B + 1) + (B + 1) by ring]
    omega
  have h1 : oddTotal n N ≤ (k + 1) * B :=
    (Nat.count_monotone _ hN).trans (oddTotal_blocks hB (k + 1))
  have h2 : (k : ℝ) ≤ (N : ℝ) / (B + 1) := by
    have := Nat.cast_div_le (α := ℝ) (m := N) (n := B + 1)
    push_cast at this
    exact this
  have h1' : (oddTotal n N : ℝ) ≤ ((k : ℝ) + 1) * B := by exact_mod_cast h1
  have hB0 : (0 : ℝ) ≤ B := Nat.cast_nonneg B
  have e : (B / (B + 1) : ℝ) * N = B * (N / (B + 1)) := by
    field_simp
  rw [e]
  nlinarith

/-- (c): `g ≤ (B/(B+1)) log_2 3 - 1` under the depth ceiling. -/
theorem growthRate_le_depth {n : ℕ} (hn : 0 < n) (hdiv : Tendsto (orbit n) atTop atTop)
    {B : ℕ} (hB : ∀ t : ℕ, Odd (orbit n t) → padicValNat 2 (orbit n t + 1) ≤ B) :
    growthRate n ≤ (B / (B + 1) : ℝ) * Real.logb 2 3 - 1 := by
  set α := Real.logb 2 3 with hα
  have hαpos : 0 < α := by rw [hα, logb_three]; linarith [oddSlope_pos]
  set β := (B / (B + 1) : ℝ) with hβ
  have hβ0 : 0 ≤ β := by positivity
  have hβ1 : β ≤ 1 := by
    rw [hβ, div_le_one (by positivity)]
    linarith
  refine le_of_forall_pos_le_add fun δ hδ => ?_
  obtain ⟨T0, hT0⟩ := eventually_eta_le hn hdiv (δ / 2) (by positivity)
  -- `W(T_0+k) ≤ W(T_0) - k + (α+ε) (O(T_0+k) - O(T_0))`
  have hstep : ∀ k : ℕ, logOrbit n (T0 + k) ≤ logOrbit n T0 - k +
      (α + δ / 2) * ((oddTotal n (T0 + k) : ℝ) - oddTotal n T0) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [← add_assoc]
      unfold oddTotal at ih ⊢
      rw [Nat.count_succ]
      by_cases h : Odd (orbit n (T0 + k))
      · rw [logOrbit_succ_odd hn h]
        simp only [h, ↓reduceIte]
        have := hT0 (T0 + k) (by omega)
        rw [hα, logb_three] at ih ⊢
        push_cast
        linarith
      · rw [logOrbit_succ_even hn h]
        simp only [h, ↓reduceIte, add_zero]
        push_cast
        linarith
  set C := logOrbit n T0 + T0 + (α + δ / 2) * B with hC
  have hC0 : 0 ≤ C := by
    rw [hC]
    have := logOrbit_nonneg hn T0
    positivity
  unfold growthRate
  refine liminf_le_of_frequently_le (Eventually.frequently ?_) (ratio_bddBelow hn)
  rw [eventually_atTop]
  refine ⟨T0 + ⌈2 * C / δ⌉₊ + 1, fun N hN => ?_⟩
  obtain ⟨k, rfl⟩ : ∃ k, N = T0 + k := ⟨N - T0, by omega⟩
  have hk := hstep k
  have hO := oddTotal_le hB (T0 + k)
  have hO0 : (0 : ℝ) ≤ oddTotal n T0 := Nat.cast_nonneg _
  have hNpos : (0 : ℝ) < ((T0 + k : ℕ) : ℝ) := by exact_mod_cast (show 0 < T0 + k by omega)
  have hceil : 2 * C / δ ≤ ((T0 + k : ℕ) : ℝ) := by
    refine (Nat.le_ceil _).trans ?_
    exact_mod_cast (show ⌈2 * C / δ⌉₊ ≤ T0 + k by omega)
  rw [div_le_iff₀ hδ] at hceil
  rw [div_le_iff₀ hNpos]
  set M : ℝ := ((T0 + k : ℕ) : ℝ) with hM
  have hMk : M = T0 + k := by rw [hM]; push_cast; ring
  -- `W(N) ≤ C - N + (α + δ/2) β N`
  have hW : logOrbit n (T0 + k) ≤ C - M + (α + δ / 2) * (β * M) := by
    have h1 : (α + δ / 2) * ((oddTotal n (T0 + k) : ℝ) - oddTotal n T0) ≤
        (α + δ / 2) * (β * M + B) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      linarith
    rw [hC]
    nlinarith
  have h3 : δ / 2 * (β * M) ≤ δ / 2 * M := by
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    nlinarith
  nlinarith

/-! ## The claim -/

theorem claim : statement := by
  intro n hn hdiv
  have hrange : growthRange n := ⟨growthRate_nonneg hn, growthRate_le hn hdiv⟩
  have hempty : floorEmpty n := fun c hc => floor_empty hn hc
  have hdense : floorDense n := fun c hc hcg =>
    ⟨fun u hu => floor_odd hn hc hu, floor_density hn hdiv hc hcg,
      density_bound_pos hn hdiv hcg⟩
  have hshadow : floorShadow n := fun c hc u hu => shadow_bounds hn hc hu
  refine ⟨hrange, hempty, hdense, hshadow, fun B _ hB => ⟨growthRate_le_depth hn hdiv hB, ?_⟩⟩
  rcases (growthRate_nonneg hn).eq_or_lt with h0 | hpos
  · exact Or.inl ⟨h0.symm, fun c hc => floor_empty hn (h0 ▸ hc)⟩
  · refine Or.inr ⟨hpos, fun c hc hcg => ⟨fun u hu => shadow_bounds hn hc hu, ?_⟩⟩
    exact (density_bound_pos hn hdiv hcg).trans_le (floor_density hn hdiv hc hcg)

end Collatz.L876
