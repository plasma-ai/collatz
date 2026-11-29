/-
Collatz/ModelsComputation/L5449_SpatialEscapeResolvent/Proof.lean -- proof of
claim L5449.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The spatial identity: below `H` the hit mask is invariant under `T_c`
  (`hitMask_tern`); splitting `1 ≤ n ≤ x` by parity, the even starts give
  `F(⌊x/2⌋)` and the odd images `3m + (3+c)/2` fill the progression
  `≡ (3+c)/2 (mod 3)` up to `⌊(3x+1)/2⌋` exactly once
  (`massF_identity`); the quadratic normalization `3 g(a) + g(b) = 3 g(x)`
  is a two-case computation (`g_identity`), and gives the chain's
  probabilities (`pDown_qUp`).
* The chain: `chainValue` is monotone in the horizon and in the rewards,
  and `chainValue 1 0` is the partial sum of the survival probabilities
  (`chainValue_one_eq_sum_surv`). The duration bound is the logarithmic
  drift (`drift_even`, `drift_odd`, `duration_bound`).
* The decomposition: the one-step identity `F/g = p F(a)/g(a) + q F(b)/g(b)
  + Delta(b)/(3 g)` iterates to `F/g = B_t + U+_t - U-_t + e_t`, where the
  remainder `e_t` lies between 0 and the survival probability, which tends
  to 0 (`decomposition_t`, `decomposition`); `B ≤ 1/H` is
  `Bterm_le`.
* The count bound is `decomposition` at `x = R - 1` with `U- ≥ 0`
  (`count_bound`). The boundedness implication feeds the count bound at
  `H = R^3` into the fixed-root consumer, claim L5440
  (`Collatz.L5440.claim`), at `κ = 3` (`boundedness`).
-/
import Mathlib
import Collatz.ModelsComputation.L5449_SpatialEscapeResolvent.Statement
import Collatz.ModelsComputation.L5440_PolynomialClimberConsumer.Proof

namespace Collatz.L5449

/-! ## The map `T_c` and the hit mask -/

theorem tern_even (c : ℤ) {n : ℕ} (h : n % 2 = 0) : tern c n = n / 2 := by
  simp [tern, h]

theorem tern_odd (c : ℤ) (hc : c = 1 ∨ c = -1) (m : ℕ) :
    tern c (2 * m + 1) = 3 * m + (if c = 1 then 2 else 1) := by
  have h : ¬ (2 * m + 1) % 2 = 0 := by omega
  unfold tern
  simp only [h, ↓reduceIte]
  rcases hc with rfl | rfl
  · have : (3 * ((2 * m + 1 : ℕ) : ℤ) + 1) / 2 = ((3 * m + 2 : ℕ) : ℤ) := by push_cast; omega
    rw [this, Int.toNat_natCast]; simp
  · have : (3 * ((2 * m + 1 : ℕ) : ℤ) + -1) / 2 = ((3 * m + 1 : ℕ) : ℤ) := by push_cast; omega
    rw [this, Int.toNat_natCast]; simp

theorem hitMask_nonneg (c : ℤ) (H n : ℕ) : 0 ≤ hitMask c H n := by
  unfold hitMask; split_ifs <;> norm_num

theorem hitMask_le_one (c : ℤ) (H n : ℕ) : hitMask c H n ≤ 1 := by
  unfold hitMask; split_ifs <;> norm_num

theorem hitMask_of_le {c : ℤ} {H n : ℕ} (h : H ≤ n) : hitMask c H n = 1 := by
  unfold hitMask
  simp only [ite_eq_left_iff, zero_ne_one]
  exact fun hn => absurd ⟨0, by simpa using h⟩ hn

theorem hitMask_tern (c : ℤ) {H n : ℕ} (h : n < H) : hitMask c H (tern c n) = hitMask c H n := by
  classical
  unfold hitMask
  have : (∃ t : ℕ, H ≤ (tern c)^[t] (tern c n)) ↔ ∃ t : ℕ, H ≤ (tern c)^[t] n := by
    constructor
    · rintro ⟨t, ht⟩
      exact ⟨t + 1, by rwa [Function.iterate_succ_apply]⟩
    · rintro ⟨t, ht⟩
      cases t with
      | zero => simp at ht; omega
      | succ t => exact ⟨t, by rwa [Function.iterate_succ_apply] at ht⟩
  exact if_congr this rfl rfl

theorem tern_le_two (c : ℤ) (hc : c = 1 ∨ c = -1) {n : ℕ} (h : n ≤ 2) : tern c n ≤ 2 := by
  interval_cases n
  · simp [tern]
  · have := tern_odd c hc 0
    simp only [Nat.mul_zero, Nat.zero_add] at this
    rw [this]; split_ifs <;> omega
  · rw [tern_even c (by omega)]; omega

theorem hitMask_one (c : ℤ) (hc : c = 1 ∨ c = -1) {H : ℕ} (hH : 3 ≤ H) : hitMask c H 1 = 0 := by
  unfold hitMask
  have hn : ¬ ∃ t : ℕ, H ≤ (tern c)^[t] 1 := by
    rintro ⟨t, ht⟩
    exact absurd ht (by
      have : ∀ t : ℕ, (tern c)^[t] 1 ≤ 2 := by
        intro t
        induction t with
        | zero => simp
        | succ t ih => rw [Function.iterate_succ_apply']; exact tern_le_two c hc ih
      have := this t
      omega)
  simp only [hn, ↓reduceIte]

theorem massF_nonneg (c : ℤ) (H x : ℕ) : 0 ≤ massF c H x :=
  Finset.sum_nonneg fun n _ => hitMask_nonneg c H n

theorem massF_le (c : ℤ) (H x : ℕ) : massF c H x ≤ x := by
  unfold massF
  calc ∑ n ∈ Finset.Icc 1 x, hitMask c H n ≤ ∑ n ∈ Finset.Icc 1 x, (1 : ℝ) :=
        Finset.sum_le_sum fun n _ => hitMask_le_one c H n
    _ = x := by simp

/-! ## The spatial identity -/

theorem g_identity (x : ℕ) : 3 * g (lo x) + g (hi x) = 3 * g x := by
  obtain ⟨u, rfl | rfl⟩ := Nat.even_or_odd' x
  · have h1 : lo (2 * u) = u := by unfold lo; omega
    have h2 : hi (2 * u) = 3 * u := by unfold hi; omega
    rw [h1, h2]; unfold g; push_cast; ring
  · have h1 : lo (2 * u + 1) = u := by unfold lo; omega
    have h2 : hi (2 * u + 1) = 3 * u + 2 := by unfold hi; omega
    rw [h1, h2]; unfold g; push_cast; ring

theorem g_pos {x : ℕ} (hx : 1 ≤ x) : 0 < g x := by
  unfold g
  have : (1 : ℝ) ≤ x := by exact_mod_cast hx
  positivity

theorem g_nonneg (x : ℕ) : 0 ≤ g x := by unfold g; positivity

theorem pDown_qUp {x : ℕ} (hx : 2 ≤ x) : 0 < pDown x ∧ 0 < qUp x ∧ pDown x + qUp x = 1 := by
  have hg := g_pos (show 1 ≤ x by omega)
  have ha := g_pos (show 1 ≤ lo x by unfold lo; omega)
  have hb := g_pos (show 1 ≤ hi x by unfold hi; omega)
  refine ⟨div_pos ha hg, div_pos hb (by positivity), ?_⟩
  unfold pDown qUp
  have := g_identity x
  field_simp
  linarith

theorem tern_sum_image (c : ℤ) (hc : c = 1 ∨ c = -1) (H x : ℕ) :
    ∑ n ∈ (Finset.Icc 1 x).filter (fun n : ℕ => n % 2 = 1), hitMask c H (tern c n)
      = ∑ k ∈ (Finset.Icc 1 (hi x)).filter
          (fun k : ℕ => (k : ℤ) % 3 = ((3 + c) / 2) % 3), hitMask c H k := by
  have h1 : (Finset.Icc 1 x).filter (fun n : ℕ => n % 2 = 1)
      = (Finset.range ((x + 1) / 2)).image (fun m => 2 * m + 1) := by
    ext n
    simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_image, Finset.mem_range]
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨n / 2, by omega, by omega⟩
    · rintro ⟨m, hm, rfl⟩; omega
  have h2 : (Finset.Icc 1 (hi x)).filter (fun k : ℕ => (k : ℤ) % 3 = ((3 + c) / 2) % 3)
      = (Finset.range ((x + 1) / 2)).image (fun m => 3 * m + (if c = 1 then 2 else 1)) := by
    ext k
    simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_image, Finset.mem_range, hi]
    rcases hc with rfl | rfl
    · simp only [ite_true]
      constructor
      · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨k / 3, by omega, by omega⟩
      · rintro ⟨m, hm, rfl⟩; omega
    · simp only [show ((-1 : ℤ) = 1) = False by decide, ite_false]
      constructor
      · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨k / 3, by omega, by omega⟩
      · rintro ⟨m, hm, rfl⟩; omega
  rw [h1, h2, Finset.sum_image (by intro a _ b _ h; simp only at h; omega),
    Finset.sum_image (by intro a _ b _ h; simp only at h; omega)]
  exact Finset.sum_congr rfl fun m _ => by rw [tern_odd c hc]

theorem massF_identity (c : ℤ) (hc : c = 1 ∨ c = -1) (H : ℕ) {x : ℕ} (hx : x < H) :
    massF c H x = massF c H (lo x) + massF c H (hi x) / 3 + delta c H (hi x) / 3 := by
  have hsplit : massF c H x
      = ∑ n ∈ (Finset.Icc 1 x).filter (fun n : ℕ => n % 2 = 0), hitMask c H (tern c n)
        + ∑ n ∈ (Finset.Icc 1 x).filter (fun n : ℕ => n % 2 = 1), hitMask c H (tern c n) := by
    unfold massF
    rw [← Finset.sum_filter_add_sum_filter_not (Finset.Icc 1 x) (fun n : ℕ => n % 2 = 0)]
    congr 1
    · exact Finset.sum_congr rfl fun n hn => by
        have h := Finset.mem_Icc.mp (Finset.mem_filter.mp hn).1
        rw [hitMask_tern c (by omega)]
    · refine Finset.sum_congr (by ext n; simp only [Finset.mem_filter, Finset.mem_Icc]; omega) fun n hn => ?_
      have h := Finset.mem_Icc.mp (Finset.mem_filter.mp hn).1
      rw [hitMask_tern c (by omega)]
  have heven : ∑ n ∈ (Finset.Icc 1 x).filter (fun n : ℕ => n % 2 = 0), hitMask c H (tern c n)
      = massF c H (lo x) := by
    have h1 : (Finset.Icc 1 x).filter (fun n : ℕ => n % 2 = 0)
        = (Finset.Icc 1 (lo x)).image (fun m => 2 * m) := by
      ext n
      simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_image, lo]
      constructor
      · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨n / 2, by omega, by omega⟩
      · rintro ⟨m, hm, rfl⟩; omega
    rw [h1, Finset.sum_image (by intro a _ b _ h; simp only at h; omega)]
    exact Finset.sum_congr rfl fun m _ => by rw [tern_even c (by omega)]; congr 1; omega
  have hdelta : delta c H (hi x) + massF c H (hi x)
      = 3 * ∑ k ∈ (Finset.Icc 1 (hi x)).filter
          (fun k : ℕ => (k : ℤ) % 3 = ((3 + c) / 2) % 3), hitMask c H k := by
    unfold delta; ring
  rw [hsplit, heven, tern_sum_image c hc]
  linarith

/-! ## The chain: basic facts -/

theorem pDown_nonneg (x : ℕ) : 0 ≤ pDown x := div_nonneg (g_nonneg _) (g_nonneg _)

theorem qUp_nonneg (x : ℕ) : 0 ≤ qUp x :=
  div_nonneg (g_nonneg _) (by have := g_nonneg x; positivity)

/-- An unstopped state `x ≥ 1` has `2 ≤ x < H`. -/
theorem active_bounds {H x : ℕ} (hx : 1 ≤ x) (h : ¬ (x = 1 ∨ H ≤ x)) : 2 ≤ x ∧ x < H := by
  omega

theorem chainValue_nonneg {H : ℕ} {w ψ : ℕ → ℝ} (hw : ∀ y, 0 ≤ w y) (hψ : ∀ y, 0 ≤ ψ y) :
    ∀ t x, 0 ≤ chainValue H w ψ t x := by
  intro t
  induction t with
  | zero => intro x; unfold chainValue; split_ifs <;> simp [hψ]
  | succ t ih =>
    intro x
    unfold chainValue
    split_ifs
    · exact hψ x
    · have := ih (lo x); have := ih (hi x); have := pDown_nonneg x; have := qUp_nonneg x
      have := hw x
      positivity

theorem chainValue_mono_t {H : ℕ} {w ψ : ℕ → ℝ} (hw : ∀ y, 0 ≤ w y) (hψ : ∀ y, 0 ≤ ψ y) :
    ∀ t x, chainValue H w ψ t x ≤ chainValue H w ψ (t + 1) x := by
  intro t
  induction t with
  | zero =>
    intro x
    have := chainValue_nonneg (H := H) hw hψ 0 (lo x)
    have := chainValue_nonneg (H := H) hw hψ 0 (hi x)
    have := pDown_nonneg x; have := qUp_nonneg x; have := hw x
    unfold chainValue
    split_ifs
    · exact le_rfl
    · positivity
  | succ t ih =>
    intro x
    conv_lhs => unfold chainValue
    conv_rhs => unfold chainValue
    split_ifs
    · exact le_rfl
    · have h1 := ih (lo x); have h2 := ih (hi x)
      have := pDown_nonneg x; have := qUp_nonneg x
      nlinarith

theorem chainValue_mono_w {H : ℕ} {w₁ w₂ ψ₁ ψ₂ : ℕ → ℝ}
    (hw : ∀ y, 1 ≤ y → w₁ y ≤ w₂ y) (hψ : ∀ y, ψ₁ y ≤ ψ₂ y) :
    ∀ t x, 1 ≤ x → chainValue H w₁ ψ₁ t x ≤ chainValue H w₂ ψ₂ t x := by
  intro t
  induction t with
  | zero => intro x _; unfold chainValue; split_ifs <;> simp [hψ]
  | succ t ih =>
    intro x hx
    unfold chainValue
    split_ifs with h
    · exact hψ x
    · have hb := active_bounds hx h
      have h1 := ih (lo x) (by unfold lo; omega)
      have h2 := ih (hi x) (by unfold hi; omega)
      have := hw x hx
      have := pDown_nonneg x; have := qUp_nonneg x
      nlinarith

/-- The survival probability `P_x(τ > t)`. -/
noncomputable def surv (H : ℕ) : ℕ → ℕ → ℝ
  | 0, x => if x = 1 ∨ H ≤ x then 0 else 1
  | t + 1, x => if x = 1 ∨ H ≤ x then 0 else pDown x * surv H t (lo x) + qUp x * surv H t (hi x)

theorem surv_nonneg (H : ℕ) : ∀ t x, 0 ≤ surv H t x := by
  intro t
  induction t with
  | zero => intro x; unfold surv; split_ifs <;> norm_num
  | succ t ih =>
    intro x
    unfold surv
    split_ifs
    · exact le_rfl
    · have := ih (lo x); have := ih (hi x); have := pDown_nonneg x; have := qUp_nonneg x
      positivity

theorem surv_stop {H x : ℕ} (h : x = 1 ∨ H ≤ x) : ∀ t, surv H t x = 0 := by
  intro t; cases t <;> simp [surv, h]

theorem chainValue_one_eq_sum_surv (H : ℕ) :
    ∀ t x, chainValue H (fun _ => 1) (fun _ => 0) t x = ∑ s ∈ Finset.range t, surv H s x := by
  intro t
  induction t with
  | zero => intro x; simp [chainValue]
  | succ t ih =>
    intro x
    by_cases h : x = 1 ∨ H ≤ x
    · rw [Finset.sum_eq_zero fun s _ => surv_stop h s]
      simp [chainValue, h]
    · rw [Finset.sum_range_succ']
      have h1 : chainValue H (fun _ => 1) (fun _ => 0) (t + 1) x
          = 1 + pDown x * chainValue H (fun _ => 1) (fun _ => 0) t (lo x)
              + qUp x * chainValue H (fun _ => 1) (fun _ => 0) t (hi x) := by
        conv_lhs => unfold chainValue
        simp [h]
      rw [h1, ih, ih]
      have h2 : ∀ s, surv H (s + 1) x = pDown x * surv H s (lo x) + qUp x * surv H s (hi x) := by
        intro s; conv_lhs => unfold surv
        simp [h]
      simp only [h2, Finset.sum_add_distrib, ← Finset.mul_sum]
      have h3 : surv H 0 x = 1 := by simp [surv, h]
      rw [h3]; ring

/-! ## The duration bound -/

theorem log_ineq : 1 / 9 ≤ 2 * Real.log 3 - 3 * Real.log 2 := by
  have h := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 8 / 9 by norm_num)
  have h8 : Real.log (8 / 9) = 3 * Real.log 2 - 2 * Real.log 3 := by
    rw [Real.log_div (by norm_num) (by norm_num),
      show (8 : ℝ) = 2 ^ 3 by norm_num, show (9 : ℝ) = 3 ^ 2 by norm_num,
      Real.log_pow, Real.log_pow]
    push_cast; ring
  linarith

theorem drift_even {u : ℕ} (hu : 1 ≤ u) :
    1 ≤ 36 * (pDown (2 * u) * (Real.log (lo (2 * u) : ℕ) - Real.log (2 * u : ℕ))
      + qUp (2 * u) * (Real.log (hi (2 * u) : ℕ) - Real.log (2 * u : ℕ))) := by
  have h1 : lo (2 * u) = u := by unfold lo; omega
  have h2 : hi (2 * u) = 3 * u := by unfold hi; omega
  obtain ⟨hp, hq, hpq⟩ := pDown_qUp (show 2 ≤ 2 * u by omega)
  have huR : (1 : ℝ) ≤ u := by exact_mod_cast hu
  have hp3 : pDown (2 * u) ≤ 1 / 3 := by
    unfold pDown; rw [h1]; unfold g
    rw [div_le_iff₀ (by push_cast; positivity)]
    push_cast; nlinarith
  rw [h1, h2]
  have hl2 : Real.log ((2 * u : ℕ) : ℝ) = Real.log 2 + Real.log u := by
    push_cast; rw [Real.log_mul (by norm_num) (by positivity)]
  have hl3 : Real.log ((3 * u : ℕ) : ℝ) = Real.log 3 + Real.log u := by
    push_cast; rw [Real.log_mul (by norm_num) (by positivity)]
  rw [hl2, hl3]
  have hq' : qUp (2 * u) = 1 - pDown (2 * u) := by linarith
  rw [hq']
  have := log_ineq
  have h3 : 0 ≤ Real.log 3 := Real.log_nonneg (by norm_num)
  nlinarith

theorem drift_odd {u : ℕ} (hu : 1 ≤ u) :
    1 ≤ 36 * (pDown (2 * u + 1) * (Real.log (lo (2 * u + 1) : ℕ) - Real.log (2 * u + 1 : ℕ))
      + qUp (2 * u + 1) * (Real.log (hi (2 * u + 1) : ℕ) - Real.log (2 * u + 1 : ℕ))) := by
  have h1 : lo (2 * u + 1) = u := by unfold lo; omega
  have h2 : hi (2 * u + 1) = 3 * u + 2 := by unfold hi; omega
  obtain ⟨hp, hq, hpq⟩ := pDown_qUp (show 2 ≤ 2 * u + 1 by omega)
  have huR : (1 : ℝ) ≤ u := by exact_mod_cast hu
  have hp4 : pDown (2 * u + 1) ≤ 1 / 4 := by
    unfold pDown; rw [h1]; unfold g
    rw [div_le_iff₀ (by push_cast; positivity)]
    push_cast; nlinarith
  rw [h1, h2]
  have hpos : (0 : ℝ) < ((2 * u + 1 : ℕ) : ℝ) := by positivity
  have hA : -Real.log 3 ≤ Real.log u - Real.log ((2 * u + 1 : ℕ) : ℝ) := by
    have : Real.log ((2 * u + 1 : ℕ) : ℝ) ≤ Real.log 3 + Real.log u := by
      rw [← Real.log_mul (by norm_num) (by positivity)]
      apply Real.log_le_log hpos
      push_cast; linarith
    linarith
  have hB : Real.log 3 - Real.log 2 ≤
      Real.log ((3 * u + 2 : ℕ) : ℝ) - Real.log ((2 * u + 1 : ℕ) : ℝ) := by
    have : Real.log 3 - Real.log 2 + Real.log ((2 * u + 1 : ℕ) : ℝ)
        ≤ Real.log ((3 * u + 2 : ℕ) : ℝ) := by
      rw [← Real.log_div (by norm_num) (by norm_num), ← Real.log_mul (by norm_num) hpos.ne']
      apply Real.log_le_log (by positivity)
      push_cast; linarith
    linarith
  have hq' : qUp (2 * u + 1) = 1 - pDown (2 * u + 1) := by linarith
  rw [hq']
  have := log_ineq
  have h3 : Real.log 2 ≤ Real.log 3 := Real.log_le_log (by norm_num) (by norm_num)
  have h2' : 0 ≤ Real.log 2 := Real.log_nonneg (by norm_num)
  have h4 := mul_le_mul_of_nonneg_left hA hp.le
  have h5 := mul_le_mul_of_nonneg_left hB (show 0 ≤ 1 - pDown (2 * u + 1) by linarith)
  have h6 := mul_le_mul_of_nonneg_right hp4 (show 0 ≤ 2 * Real.log 3 - Real.log 2 by linarith)
  nlinarith

theorem drift {x : ℕ} (hx : 2 ≤ x) :
    1 ≤ 36 * (pDown x * (Real.log (lo x : ℕ) - Real.log x)
      + qUp x * (Real.log (hi x : ℕ) - Real.log x)) := by
  obtain ⟨u, rfl | rfl⟩ := Nat.even_or_odd' x
  · exact_mod_cast drift_even (show 1 ≤ u by omega)
  · exact_mod_cast drift_odd (show 1 ≤ u by omega)

theorem duration_aux (H : ℕ) :
    ∀ t x, 1 ≤ x → x ≤ hi (H - 1) →
      chainValue H (fun _ => 1) (fun _ => 0) t x ≤ 36 * (Real.log (hi (H - 1) : ℕ) - Real.log x) := by
  intro t
  induction t with
  | zero =>
    intro x hx hxD
    have hxR : (0 : ℝ) < x := by exact_mod_cast hx
    have : Real.log x ≤ Real.log (hi (H - 1) : ℕ) := Real.log_le_log hxR (by exact_mod_cast hxD)
    unfold chainValue; split_ifs <;> simp <;> linarith
  | succ t ih =>
    intro x hx hxD
    unfold chainValue
    split_ifs with h
    · have hxR : (0 : ℝ) < x := by exact_mod_cast hx
      have : Real.log x ≤ Real.log (hi (H - 1) : ℕ) := Real.log_le_log hxR (by exact_mod_cast hxD)
      simp; linarith
    · have hb := active_bounds hx h
      have hlo : 1 ≤ lo x := by unfold lo; omega
      have hhi : 1 ≤ hi x := by unfold hi; omega
      have h1 := ih (lo x) hlo (by unfold lo hi at *; omega)
      have h2 := ih (hi x) hhi (by unfold hi at *; omega)
      obtain ⟨hp, hq, hpq⟩ := pDown_qUp hb.1
      have hd := drift hb.1
      have hq' : qUp x = 1 - pDown x := by linarith
      have h1' := mul_le_mul_of_nonneg_left h1 hp.le
      have h2' := mul_le_mul_of_nonneg_left h2 hq.le
      rw [hq'] at h2' hd ⊢
      nlinarith

theorem duration_bound (H : ℕ) {x : ℕ} (hx : 1 ≤ x) (hxH : x < H) (t : ℕ) :
    chainValue H (fun _ => 1) (fun _ => 0) t x ≤ 36 * Real.log (hi (H - 1) : ℕ) := by
  have h := duration_aux H t x hx (by unfold hi; omega)
  have : 0 ≤ Real.log x := Real.log_nonneg (by exact_mod_cast hx)
  linarith

/-! ## The decomposition `F / g = B + U₊ - U₋` -/

theorem sum_filter_le (c : ℤ) (H z : ℕ) :
    ∑ n ∈ (Finset.Icc 1 z).filter (fun n : ℕ => (n : ℤ) % 3 = ((3 + c) / 2) % 3),
      hitMask c H n ≤ z := by
  calc _ ≤ ((Finset.Icc 1 z).filter (fun n : ℕ => (n : ℤ) % 3 = ((3 + c) / 2) % 3)).card • (1 : ℝ) :=
        Finset.sum_le_card_nsmul _ _ _ fun n _ => hitMask_le_one c H n
    _ ≤ z := by
        rw [nsmul_one]
        exact_mod_cast (Finset.card_le_card (Finset.filter_subset _ _)).trans (by simp)

theorem delta_le (c : ℤ) (H z : ℕ) : delta c H z ≤ 3 * z ∧ -delta c H z ≤ z := by
  have h1 := sum_filter_le c H z
  have h2 : 0 ≤ ∑ n ∈ (Finset.Icc 1 z).filter (fun n : ℕ => (n : ℤ) % 3 = ((3 + c) / 2) % 3),
      hitMask c H n := Finset.sum_nonneg fun n _ => hitMask_nonneg c H n
  have h3 := massF_nonneg c H z
  have h4 := massF_le c H z
  unfold delta
  constructor <;> linarith

theorem hi_le_g {y : ℕ} (hy : 1 ≤ y) : (hi y : ℝ) ≤ g y := by
  have h1 : hi y ≤ 2 * y := by unfold hi; omega
  have h2 : (hi y : ℝ) ≤ 2 * y := by exact_mod_cast h1
  have : (1 : ℝ) ≤ y := by exact_mod_cast hy
  unfold g; nlinarith

theorem costPlus_nonneg (c : ℤ) (H y : ℕ) : 0 ≤ costPlus c H y := by
  unfold costPlus
  have := g_nonneg y
  positivity

theorem costMinus_nonneg (c : ℤ) (H y : ℕ) : 0 ≤ costMinus c H y := by
  unfold costMinus
  have := g_nonneg y
  positivity

theorem costPlus_le_one (c : ℤ) (H : ℕ) {y : ℕ} (hy : 1 ≤ y) : costPlus c H y ≤ 1 := by
  unfold costPlus
  have hg := g_pos hy
  rw [div_le_one (by positivity)]
  have := hi_le_g hy
  have := (delta_le c H (hi y)).1
  exact max_le (by linarith) (by positivity)

theorem costMinus_le_one (c : ℤ) (H : ℕ) {y : ℕ} (hy : 1 ≤ y) : costMinus c H y ≤ 1 := by
  unfold costMinus
  have hg := g_pos hy
  rw [div_le_one (by positivity)]
  have := hi_le_g hy
  have := (delta_le c H (hi y)).2
  exact max_le (by linarith) (by positivity)

theorem phi_step (c : ℤ) (hc : c = 1 ∨ c = -1) (H : ℕ) {x : ℕ} (hx : 2 ≤ x) (hxH : x < H) :
    massF c H x / g x = pDown x * (massF c H (lo x) / g (lo x))
      + qUp x * (massF c H (hi x) / g (hi x)) + (costPlus c H x - costMinus c H x) := by
  have hg := g_pos (show 1 ≤ x by omega)
  have ha := g_pos (show 1 ≤ lo x by unfold lo; omega)
  have hb := g_pos (show 1 ≤ hi x by unfold hi; omega)
  have hid := massF_identity c hc H hxH
  have hm : ∀ d : ℝ, max d 0 - max (-d) 0 = d := by
    intro d; rcases le_total d 0 with h | h
    · rw [max_eq_right h, max_eq_left (by linarith)]; ring
    · rw [max_eq_left h, max_eq_right (by linarith)]; ring
  unfold costPlus costMinus pDown qUp
  rw [← sub_div, hm, hid]
  field_simp

theorem decomposition_t (c : ℤ) (hc : c = 1 ∨ c = -1) (H : ℕ) :
    ∀ t x, 1 ≤ x →
      0 ≤ massF c H x / g x - chainValue H (fun _ => 0) (fun y => massF c H y / g y) t x
          - chainValue H (costPlus c H) (fun _ => 0) t x
          + chainValue H (costMinus c H) (fun _ => 0) t x ∧
      massF c H x / g x - chainValue H (fun _ => 0) (fun y => massF c H y / g y) t x
          - chainValue H (costPlus c H) (fun _ => 0) t x
          + chainValue H (costMinus c H) (fun _ => 0) t x ≤ surv H t x := by
  intro t
  induction t with
  | zero =>
    intro x hx
    by_cases h : x = 1 ∨ H ≤ x
    · simp [chainValue, surv, h]
    · have hg := g_pos hx
      have h1 := massF_le c H x
      have h0 := massF_nonneg c H x
      simp only [chainValue, surv, h, ↓reduceIte]
      refine ⟨by simp; positivity, ?_⟩
      simp only [sub_zero, add_zero]
      rw [div_le_one hg]
      unfold g
      have : (1 : ℝ) ≤ x := by exact_mod_cast hx
      nlinarith
  | succ t ih =>
    intro x hx
    by_cases h : x = 1 ∨ H ≤ x
    · simp [chainValue, surv, h]
    · have hb := active_bounds hx h
      obtain ⟨hp, hq, hpq⟩ := pDown_qUp hb.1
      have hstep := phi_step c hc H hb.1 hb.2
      have e1 := ih (lo x) (by unfold lo; omega)
      have e2 := ih (hi x) (by unfold hi; omega)
      simp only [chainValue, surv, h, ↓reduceIte]
      have key : massF c H x / g x
          - (0 + pDown x * chainValue H (fun _ => 0) (fun y => massF c H y / g y) t (lo x)
              + qUp x * chainValue H (fun _ => 0) (fun y => massF c H y / g y) t (hi x))
          - (costPlus c H x + pDown x * chainValue H (costPlus c H) (fun _ => 0) t (lo x)
              + qUp x * chainValue H (costPlus c H) (fun _ => 0) t (hi x))
          + (costMinus c H x + pDown x * chainValue H (costMinus c H) (fun _ => 0) t (lo x)
              + qUp x * chainValue H (costMinus c H) (fun _ => 0) t (hi x))
        = pDown x * (massF c H (lo x) / g (lo x)
              - chainValue H (fun _ => 0) (fun y => massF c H y / g y) t (lo x)
              - chainValue H (costPlus c H) (fun _ => 0) t (lo x)
              + chainValue H (costMinus c H) (fun _ => 0) t (lo x))
          + qUp x * (massF c H (hi x) / g (hi x)
              - chainValue H (fun _ => 0) (fun y => massF c H y / g y) t (hi x)
              - chainValue H (costPlus c H) (fun _ => 0) t (hi x)
              + chainValue H (costMinus c H) (fun _ => 0) t (hi x)) := by
        rw [hstep]; ring
      rw [key]
      constructor
      · have := mul_nonneg hp.le e1.1; have := mul_nonneg hq.le e2.1; linarith
      · have := mul_le_mul_of_nonneg_left e1.2 hp.le
        have := mul_le_mul_of_nonneg_left e2.2 hq.le
        linarith

theorem phi_stop_le (c : ℤ) (hc : c = 1 ∨ c = -1) {H x : ℕ} (hH : 3 ≤ H) (h : x = 1 ∨ H ≤ x) :
    massF c H x / g x ≤ 1 / H := by
  have hH0 : (0 : ℝ) < H := by exact_mod_cast (show 0 < H by omega)
  rcases h with rfl | h
  · have : massF c H 1 = 0 := by
      unfold massF; simp [hitMask_one c hc hH]
    rw [this]; simp
  · have hx : 1 ≤ x := by omega
    have hg := g_pos hx
    have h1 := massF_le c H x
    have hxH : (H : ℝ) ≤ x := by exact_mod_cast h
    rw [div_le_div_iff₀ hg hH0]
    unfold g at *
    nlinarith

theorem Bterm_aux (c : ℤ) (hc : c = 1 ∨ c = -1) {H : ℕ} (hH : 3 ≤ H) :
    ∀ t x, 1 ≤ x → chainValue H (fun _ => 0) (fun y => massF c H y / g y) t x ≤ 1 / H := by
  have hH0 : (0 : ℝ) < H := by exact_mod_cast (show 0 < H by omega)
  intro t
  induction t with
  | zero =>
    intro x hx
    unfold chainValue
    split_ifs with h
    · exact phi_stop_le c hc hH h
    · positivity
  | succ t ih =>
    intro x hx
    unfold chainValue
    split_ifs with h
    · exact phi_stop_le c hc hH h
    · have hb := active_bounds hx h
      obtain ⟨hp, hq, hpq⟩ := pDown_qUp hb.1
      have h1 := mul_le_mul_of_nonneg_left (ih (lo x) (by unfold lo; omega)) hp.le
      have h2 := mul_le_mul_of_nonneg_left (ih (hi x) (by unfold hi; omega)) hq.le
      have : pDown x * (1 / (H : ℝ)) + qUp x * (1 / (H : ℝ)) = 1 / H := by
        rw [← add_mul, hpq, one_mul]
      simp only [zero_add]
      linarith

theorem tendsto_chainLimit {H : ℕ} {w ψ : ℕ → ℝ} (hw : ∀ y, 0 ≤ w y) (hψ : ∀ y, 0 ≤ ψ y) {x : ℕ}
    (hb : BddAbove (Set.range fun t : ℕ => chainValue H w ψ t x)) :
    Filter.Tendsto (fun t : ℕ => chainValue H w ψ t x) Filter.atTop
      (nhds (chainLimit H w ψ x)) :=
  tendsto_atTop_ciSup (monotone_nat_of_le_succ fun t => chainValue_mono_t hw hψ t x) hb

theorem chainLimit_nonneg {H : ℕ} {w ψ : ℕ → ℝ} (hw : ∀ y, 0 ≤ w y) (hψ : ∀ y, 0 ≤ ψ y) (x : ℕ) :
    0 ≤ chainLimit H w ψ x :=
  Real.iSup_nonneg fun t => chainValue_nonneg hw hψ t x

theorem decomposition (c : ℤ) (hc : c = 1 ∨ c = -1) {H : ℕ} (hH : 3 ≤ H) {x : ℕ}
    (hx : 1 ≤ x) (hxH : x < H) :
    BddAbove (Set.range fun t : ℕ => chainValue H (costPlus c H) (fun _ => 0) t x) ∧
    BddAbove (Set.range fun t : ℕ => chainValue H (costMinus c H) (fun _ => 0) t x) ∧
    massF c H x / g x = Bterm c H x + Uplus c H x - Uminus c H x ∧
    Bterm c H x ≤ 1 / H := by
  have hH0 : (0 : ℝ) < H := by exact_mod_cast (show 0 < H by omega)
  have hz : ∀ y : ℕ, 0 ≤ (fun _ : ℕ => (0 : ℝ)) y := fun _ => le_rfl
  have hφ : ∀ y : ℕ, 0 ≤ (fun y : ℕ => massF c H y / g y) y := fun y =>
    div_nonneg (massF_nonneg c H y) (g_nonneg y)
  have hP : BddAbove (Set.range fun t : ℕ => chainValue H (costPlus c H) (fun _ => 0) t x) := by
    refine ⟨36 * Real.log (hi (H - 1) : ℕ), ?_⟩
    rintro _ ⟨t, rfl⟩
    exact (chainValue_mono_w (H := H) (w₁ := costPlus c H) (w₂ := fun _ => 1)
      (ψ₁ := fun _ => 0) (ψ₂ := fun _ => 0) (fun y hy => costPlus_le_one c H hy)
      (fun _ => le_rfl) t x hx).trans (duration_bound H hx hxH t)
  have hM : BddAbove (Set.range fun t : ℕ => chainValue H (costMinus c H) (fun _ => 0) t x) := by
    refine ⟨36 * Real.log (hi (H - 1) : ℕ), ?_⟩
    rintro _ ⟨t, rfl⟩
    exact (chainValue_mono_w (H := H) (w₁ := costMinus c H) (w₂ := fun _ => 1)
      (ψ₁ := fun _ => 0) (ψ₂ := fun _ => 0) (fun y hy => costMinus_le_one c H hy)
      (fun _ => le_rfl) t x hx).trans (duration_bound H hx hxH t)
  have hB : BddAbove (Set.range fun t : ℕ =>
      chainValue H (fun _ => 0) (fun y => massF c H y / g y) t x) := by
    refine ⟨1 / H, ?_⟩
    rintro _ ⟨t, rfl⟩
    exact Bterm_aux c hc hH t x hx
  have tB := tendsto_chainLimit hz hφ hB
  have tP := tendsto_chainLimit (costPlus_nonneg c H) hz hP
  have tM := tendsto_chainLimit (costMinus_nonneg c H) hz hM
  -- the survival probability tends to zero
  have hsum : Summable fun s : ℕ => surv H s x := by
    refine summable_of_sum_range_le (surv_nonneg H · x) (c := 36 * Real.log (hi (H - 1) : ℕ)) ?_
    intro n
    rw [← chainValue_one_eq_sum_surv]
    exact duration_bound H hx hxH n
  have tS := hsum.tendsto_atTop_zero
  have tE : Filter.Tendsto (fun t : ℕ => massF c H x / g x
      - chainValue H (fun _ => 0) (fun y => massF c H y / g y) t x
      - chainValue H (costPlus c H) (fun _ => 0) t x
      + chainValue H (costMinus c H) (fun _ => 0) t x) Filter.atTop (nhds 0) :=
    squeeze_zero (fun t => (decomposition_t c hc H t x hx).1)
      (fun t => (decomposition_t c hc H t x hx).2) tS
  have tE' := (((tendsto_const_nhds (x := massF c H x / g x)).sub tB).sub tP).add tM
  have := tendsto_nhds_unique tE tE'
  refine ⟨hP, hM, ?_, ?_⟩
  · unfold Bterm Uplus Uminus; linarith
  · exact ciSup_le fun t => Bterm_aux c hc hH t x hx

/-! ## The count bound -/

theorem climbCount_eq (c : ℤ) (R H : ℕ) :
    (climbCount c R H : ℝ) = massF c H (R - 1) := by
  classical
  unfold climbCount massF hitMask
  have hset : {u : ℕ | 1 ≤ u ∧ u < R ∧ ∃ t : ℕ, H ≤ (tern c)^[t] u}
      = ↑((Finset.Icc 1 (R - 1)).filter (fun u : ℕ => ∃ t : ℕ, H ≤ (tern c)^[t] u)) := by
    ext u
    simp only [Set.mem_ofPred_eq, Finset.coe_filter, Finset.mem_Icc]
    constructor
    · rintro ⟨h1, h2, h3⟩; exact ⟨⟨h1, by omega⟩, h3⟩
    · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨h1, by omega, h3⟩
  rw [hset, Set.ncard_coe_finset, Finset.sum_boole]

theorem count_bound (c : ℤ) (hc : c = 1 ∨ c = -1) {H R : ℕ} (hH : 3 ≤ H) (hR : 3 ≤ R)
    (hRH : R ≤ H) :
    (climbCount c R H : ℝ) ≤
      (R : ℝ) * ((R : ℝ) - 1) / H + (R : ℝ) * ((R : ℝ) - 1) * Uplus c H (R - 1) := by
  have hH0 : (0 : ℝ) < H := by exact_mod_cast (show 0 < H by omega)
  obtain ⟨_, _, hdec, hB⟩ := decomposition c hc hH (x := R - 1) (by omega) (by omega)
  have hg := g_pos (show 1 ≤ R - 1 by omega)
  have hgx : g (R - 1) = (R : ℝ) * ((R : ℝ) - 1) := by
    unfold g; rw [Nat.cast_sub (by omega)]; push_cast; ring
  have hUm : 0 ≤ Uminus c H (R - 1) :=
    chainLimit_nonneg (costMinus_nonneg c H) (fun _ => le_rfl) _
  have hF : massF c H (R - 1) = g (R - 1) * (Bterm c H (R - 1) + Uplus c H (R - 1)
      - Uminus c H (R - 1)) := by
    rw [← hdec]; field_simp
  rw [climbCount_eq, hF, hgx]
  have : (R : ℝ) * ((R : ℝ) - 1) ≥ 0 := by rw [← hgx]; exact hg.le
  have h2 := mul_le_mul_of_nonneg_left (show Bterm c H (R - 1) + Uplus c H (R - 1)
      - Uminus c H (R - 1) ≤ 1 / H + Uplus c H (R - 1) by linarith) this
  calc _ ≤ _ := h2
    _ = _ := by ring

/-! ## Boundedness from the count bound -/

theorem tern_one : tern 1 = Collatz.collatzT := by
  funext n
  unfold tern Collatz.collatzT
  split_ifs with h
  · rfl
  · have : (3 * (n : ℤ) + 1) / 2 = (((3 * n + 1) / 2 : ℕ) : ℤ) := by push_cast; omega
    rw [this, Int.toNat_natCast]

theorem climbCount_eq_5440 (j : ℕ) :
    Collatz.L5440.climbCount ((2 : ℝ) ^ j) ⌈((2 : ℝ) ^ j) ^ (3 : ℝ)⌉₊
      = climbCount 1 (2 ^ j) ((2 ^ j) ^ 3) := by
  have h3 : ((2 : ℝ) ^ j) ^ (3 : ℝ) = (((2 ^ j) ^ 3 : ℕ) : ℝ) := by
    rw [show (3 : ℝ) = ((3 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]; push_cast; rfl
  rw [h3, Nat.ceil_natCast]
  unfold Collatz.L5440.climbCount climbCount
  rw [tern_one]
  congr 1
  ext u
  simp only [Set.mem_ofPred_eq]
  constructor
  · rintro ⟨h1, h2, h3⟩; exact ⟨h1, by exact_mod_cast h2, h3⟩
  · rintro ⟨h1, h2, h3⟩; exact ⟨h1, by exact_mod_cast h2, h3⟩

theorem boundedness :
    (∀ ε : ℝ, 0 < ε → ∀ J : ℕ, ∃ j : ℕ, J ≤ j ∧
      Uplus 1 ((2 ^ j) ^ 3) (2 ^ j - 1) ≤ ε * ((2 : ℝ) ^ j) ^ (-(43 / 32 : ℝ))) →
    ∀ n : ℕ, 1 ≤ n → ∃ B : ℕ, ∀ t : ℕ, (tern 1)^[t] n ≤ B := by
  intro hyp
  have h5440 := Collatz.L5440.claim
  unfold Collatz.L5440.statement at h5440
  rw [tern_one]
  refine h5440.2.1 3 (by norm_num) ?_
  intro ε hε J
  obtain ⟨J', hJ'⟩ : ∃ J' : ℕ, 2 / ε < (2 : ℝ) ^ J' := pow_unbounded_of_one_lt _ one_lt_two
  obtain ⟨j, hjJ, hj⟩ := hyp (ε / 2) (by positivity) (max (max J J') 2)
  have hj2 : 2 ≤ j := le_trans (le_max_right _ _) hjJ
  have hjJ' : J' ≤ j := le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) hjJ
  have hjJ0 : J ≤ j := le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) hjJ
  refine ⟨j, hjJ0, ?_⟩
  rw [climbCount_eq_5440]
  have hRr : 2 / ε ≤ (2 : ℝ) ^ j :=
    hJ'.le.trans (pow_le_pow_right₀ (by norm_num) hjJ')
  have hR4 : (4 : ℝ) ≤ (2 : ℝ) ^ j := by
    calc (4 : ℝ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ j := pow_le_pow_right₀ (by norm_num) hj2
  have hR4n : 4 ≤ 2 ^ j := by exact_mod_cast hR4
  have hle : 2 ^ j ≤ (2 ^ j) ^ 3 := Nat.le_self_pow (by norm_num) _
  have hcb := count_bound 1 (Or.inl rfl) (H := (2 ^ j) ^ 3) (R := 2 ^ j)
    (by omega) (by omega) hle
  push_cast at hcb
  set Rr : ℝ := (2 : ℝ) ^ j with hRrdef
  set U := Uplus 1 ((2 ^ j) ^ 3) (2 ^ j - 1) with hU
  have hU0 : 0 ≤ U :=
    chainLimit_nonneg (costPlus_nonneg 1 _) (fun _ => le_rfl) _
  have hRpos : 0 < Rr := by positivity
  have hRr1 : 1 ≤ Rr := by linarith
  have hθ : (1 : ℝ) ≤ Rr ^ Collatz.L5440.theta := Real.one_le_rpow hRr1 (by unfold Collatz.L5440.theta; norm_num)
  have hfirst : Rr * (Rr - 1) / Rr ^ 3 ≤ ε / 2 := by
    rw [div_le_iff₀ (by positivity)]
    have : 2 / ε ≤ Rr := hRr
    rw [div_le_iff₀ hε] at this
    nlinarith [sq_nonneg Rr, mul_pos hRpos hRpos]
  have hpow : Rr ^ 2 * Rr ^ (-(43 / 32 : ℝ)) = Rr ^ Collatz.L5440.theta := by
    rw [← Real.rpow_natCast, ← Real.rpow_add hRpos]
    unfold Collatz.L5440.theta; norm_num
  have hsecond : Rr * (Rr - 1) * U ≤ ε / 2 * Rr ^ Collatz.L5440.theta := by
    have h1 : Rr * (Rr - 1) * U ≤ Rr ^ 2 * U :=
      mul_le_mul_of_nonneg_right (by nlinarith) hU0
    have h2 := mul_le_mul_of_nonneg_left hj (show 0 ≤ Rr ^ 2 by positivity)
    calc _ ≤ _ := h1
      _ ≤ _ := h2
      _ = _ := by rw [← hpow]; ring
  have hε2 : ε / 2 ≤ ε / 2 * Rr ^ Collatz.L5440.theta := by nlinarith
  calc _ ≤ _ := hcb
    _ ≤ ε / 2 * Rr ^ Collatz.L5440.theta + ε / 2 * Rr ^ Collatz.L5440.theta := by linarith
    _ = _ := by ring

/-! ## The theorem -/

/-- The spatial escape resolvent: the exact identities, the chain's duration
bound and decomposition, the count bound, and boundedness for `3x + 1`. -/
theorem claim : statement := by
  refine ⟨fun c hc H hH => ⟨fun x hx hxH => ⟨massF_identity c hc H hxH, g_identity x⟩,
      fun x hx _ => pDown_qUp hx, fun x hx hxH => ?_,
      fun R hR hRH => count_bound c hc hH hR hRH⟩, boundedness⟩
  obtain ⟨hP, hM, hdec, hB⟩ := decomposition c hc hH hx hxH
  exact ⟨duration_bound H hx hxH, hP, hM, hdec, hB⟩

end Collatz.L5449
