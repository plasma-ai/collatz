/-
Collatz/G0Cycles/L167_MarfNoDecreaseCertificate/Proof.lean -- proof of
claim L167.

Wiki claim: wiki/theory/g0_cycles/L167_marf_no_decrease_certificate (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Both maps over ℤ: `tz e` is the honest map at `e = 1` and the twin at
  `e = -1` (`collatzT_cast`, `twinT_cast`, `iterate_cast`); the even
  descent `tz_iter_double`, the climb `tz_iter_climb` (_proof.md P1:
  `x + e = 2^t·v` loses one factor 2 per odd step) and the descent
  entry `tz_entry` (the odd step `3z + e = 2W`).
* 2-adic reads: at a point `2^d·v + q` (`v` odd, `d` past every pinned
  read) each form reads depth `d` if it vanishes at `q` and its pinned
  value otherwise (`nu_form`), so the reads are `d·B_q + C_q`
  (`reads_eq`); a start pinned away from every root has bounded reads
  (`nu_bound`).
* Sign step (the CLIMB and DESC families, P3/P4): one window from deep
  in the climb at `-e`, resp. the descent at `0`, moves the reads by
  exactly `-k·B_q` with the gamma class fixed; with `α ≥ 0` on the
  climb, resp. `α < 0` on the descent, the log term is nonnegative and
  validity forces `B_{-e} > 0`, resp. `B_0 > 0` (`window_pos`).
* Jump step (the climb-entry jump, P5, in the amortization-proof form
  of Proposition 2): chaining the chosen windows (`multi_window`) from a
  start `2^s·(2^t·w - e)`, resp. `2^s·z` with `3z + e = 2^(t+1)·w'`,
  past its `s` (resp. `s + 1`) entry steps ends `≥ t - K_max` deep near
  `-e`, resp. `0`, while the start's reads stay bounded (the scale `s`
  keeps the start off every form's root, `excl`, which also covers the
  window-length-tuned forms); the potential rises by about `t·B_q`
  against validity (`jump_false`).
* `adaptive_kill` combines the two steps for adaptive schedules
  `k(x) ≤ K_max`, for either map and every finite legal `U`; the fixed
  window is the schedule `k ≡ K` (`fixed_of_adaptive`) and the patched
  notion only adds a conjunct (`patched_of_fixed`). The coupling
  `ν₂(3x+1) = ν₂(T(x)) + 1` is `3x+1 = 2·T(x)`, and the enclosure
  `84/53 < log₂ 3 < 485/306` comes from `2^84 < 3^53` and
  `3^306 < 2^485`.
-/
import Collatz.G0Cycles.L167_MarfNoDecreaseCertificate.Statement

namespace Collatz.L167

/-! ## The two maps over ℤ -/

/-- The honest map (`e = 1`) and the 3n-1 twin (`e = -1`) over ℤ. -/
def tz (e : ℤ) (z : ℤ) : ℤ :=
  if z % 2 = 0 then z / 2 else (3 * z + e) / 2

theorem collatzT_cast (n : ℕ) : ((collatzT n : ℕ) : ℤ) = tz 1 n := by
  unfold collatzT tz
  split_ifs <;> omega

theorem twinT_cast (n : ℕ) : ((twinT n : ℕ) : ℤ) = tz (-1) n := by
  unfold twinT tz
  split_ifs <;> omega

theorem iterate_cast {f : ℕ → ℕ} {e : ℤ} (hf : ∀ n : ℕ, ((f n : ℕ) : ℤ) = tz e n)
    (k n : ℕ) : ((f^[k] n : ℕ) : ℤ) = (tz e)^[k] n := by
  induction k with
  | zero => simp
  | succ k ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hf, ih]

theorem tz_double (e z : ℤ) : tz e (2 * z) = z := by
  unfold tz
  split_ifs <;> omega

theorem tz_iter_double (e : ℤ) (i d : ℕ) (z : ℤ) :
    (tz e)^[i] (2 ^ (d + i) * z) = 2 ^ d * z := by
  induction i generalizing z with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply,
      show (2 : ℤ) ^ (d + (i + 1)) * z = 2 * (2 ^ (d + i) * z) by ring, tz_double, ih]

theorem tz_climb {e : ℤ} (he : Odd e) (d : ℕ) (v : ℤ) :
    tz e (2 ^ (d + 1) * v - e) = 2 ^ d * (3 * v) - e := by
  obtain ⟨k, rfl⟩ := he
  rw [show (2 : ℤ) ^ (d + 1) * v = 2 * (2 ^ d * v) by ring,
    show (2 : ℤ) ^ d * (3 * v) = 3 * (2 ^ d * v) by ring]
  generalize 2 ^ d * v = A
  unfold tz
  split_ifs <;> omega

theorem tz_iter_climb {e : ℤ} (he : Odd e) (i d : ℕ) (v : ℤ) :
    (tz e)^[i] (2 ^ (d + i) * v - e) = 2 ^ d * (3 ^ i * v) - e := by
  induction i generalizing v with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply, show d + (i + 1) = (d + i) + 1 by omega, tz_climb he, ih,
      pow_succ]
    ring_nf

theorem tz_entry {e z W : ℤ} (he : Odd e) (h : 3 * z + e = 2 * W) : tz e z = W := by
  obtain ⟨k, rfl⟩ := he
  unfold tz
  split_ifs <;> omega

/-! ## Growth bounds on ℕ -/

theorem collatzT_bounds (n : ℕ) (hn : 1 ≤ n) :
    1 ≤ collatzT n ∧ collatzT n ≤ 2 * n ∧ n ≤ 2 * collatzT n := by
  unfold collatzT
  split_ifs <;> omega

theorem twinT_bounds (n : ℕ) (hn : 1 ≤ n) :
    1 ≤ twinT n ∧ twinT n ≤ 2 * n ∧ n ≤ 2 * twinT n := by
  unfold twinT
  split_ifs <;> omega

theorem iter_bounds {f : ℕ → ℕ} (hf : ∀ n, 1 ≤ n → 1 ≤ f n ∧ f n ≤ 2 * n ∧ n ≤ 2 * f n)
    (j n : ℕ) (hn : 1 ≤ n) : 1 ≤ f^[j] n ∧ f^[j] n ≤ 2 ^ j * n ∧ n ≤ 2 ^ j * f^[j] n := by
  induction j with
  | zero => simp [hn]
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    obtain ⟨h1, h2, h3⟩ := ih
    obtain ⟨g1, g2, g3⟩ := hf _ h1
    refine ⟨g1, ?_, ?_⟩ <;> rw [pow_succ] <;> nlinarith

/-! ## 2-adic valuations -/

theorem nu_eq {X : ℤ} {n : ℕ} (h1 : (2 : ℤ) ^ n ∣ X) (h2 : ¬ (2 : ℤ) ^ (n + 1) ∣ X) :
    padicValInt 2 X = n := by
  have hX : X ≠ 0 := by rintro rfl; exact h2 (dvd_zero _)
  have a := (padicValInt_dvd_iff (p := 2) n X).mp (by exact_mod_cast h1)
  have b : ¬ (X = 0 ∨ n + 1 ≤ padicValInt 2 X) := fun h =>
    h2 (by exact_mod_cast (padicValInt_dvd_iff (p := 2) (n + 1) X).mpr h)
  omega

theorem nu_le {X : ℤ} {n : ℕ} (h2 : ¬ (2 : ℤ) ^ (n + 1) ∣ X) : padicValInt 2 X ≤ n := by
  by_contra h
  exact h2 (by exact_mod_cast (padicValInt_dvd_iff (p := 2) (n + 1) X).mpr (Or.inr (by omega)))

theorem not_dvd_succ {e : ℤ} (he : e ≠ 0) : ¬ (2 : ℤ) ^ (padicValInt 2 e + 1) ∣ e := by
  intro h
  have := (padicValInt_dvd_iff (p := 2) (padicValInt 2 e + 1) e).mp (by exact_mod_cast h)
  omega

theorem dvd_nu (e : ℤ) : (2 : ℤ) ^ padicValInt 2 e ∣ e := by
  exact_mod_cast padicValInt_dvd (p := 2) e

/-- A read at `2^d·v + q` of a form with odd slope: depth `d` at a root,
the pinned value `ν₂(c·q + a)` elsewhere. -/
theorem nu_form {c a q v : ℤ} {d : ℕ} (hc : Odd c) (hv : Odd v)
    (hd : padicValInt 2 (c * q + a) < d) :
    padicValInt 2 (c * (2 ^ d * v + q) + a) =
      if c * q + a = 0 then d else padicValInt 2 (c * q + a) := by
  rw [show c * (2 ^ d * v + q) + a = 2 ^ d * (c * v) + (c * q + a) by ring]
  split_ifs with h
  · rw [h, add_zero]
    apply nu_eq (dvd_mul_right _ _)
    rw [pow_succ, mul_dvd_mul_iff_left (pow_ne_zero _ (by norm_num))]
    have := (hc.mul hv)
    rintro ⟨k, hk⟩
    obtain ⟨j, hj⟩ := this
    omega
  · apply nu_eq
    · exact dvd_add ((pow_dvd_pow 2 hd.le).mul_right _) (dvd_nu _)
    · rw [dvd_add_right
        ((pow_dvd_pow 2 (by omega : padicValInt 2 (c * q + a) + 1 ≤ d)).mul_right _)]
      exact not_dvd_succ h

/-- A read bounded through an odd-or-not multiplier: if `g·Y = 2^D·Z + e`
with `e ≠ 0` shallower than `D`, then `ν₂(Y) ≤ ν₂(e)`. -/
theorem nu_bound {g Y Z e : ℤ} {D : ℕ} (h : g * Y = 2 ^ D * Z + e) (he : e ≠ 0)
    (hD : padicValInt 2 e < D) : padicValInt 2 Y ≤ padicValInt 2 e := by
  apply nu_le
  intro hY
  have h1 : (2 : ℤ) ^ (padicValInt 2 e + 1) ∣ g * Y := dvd_mul_of_dvd_right hY _
  rw [h, dvd_add_right ((pow_dvd_pow 2 (by omega : padicValInt 2 e + 1 ≤ D)).mul_right _)]
    at h1
  exact not_dvd_succ he h1

/-! ## Reads and the potential over ℤ -/

/-- The read part `Σ_{u ∈ U} β_u ν₂(u(z))` of a MARF potential. -/
noncomputable def reads (U : Finset (ℤ × ℤ)) (β : ℤ × ℤ → ℝ) (z : ℤ) : ℝ :=
  ∑ u ∈ U, β u * (padicValInt 2 (u.1 * z + u.2) : ℝ)

/-- `B_q`: the summed coefficients of the forms vanishing at `q`. -/
noncomputable def bq (U : Finset (ℤ × ℤ)) (β : ℤ × ℤ → ℝ) (q : ℤ) : ℝ :=
  ∑ u ∈ U.filter (fun u => u.1 * q + u.2 = 0), β u

/-- The pinned reads at `q` of the forms not vanishing there. -/
noncomputable def cq (U : Finset (ℤ × ℤ)) (β : ℤ × ℤ → ℝ) (q : ℤ) : ℝ :=
  ∑ u ∈ U, β u * (if u.1 * q + u.2 = 0 then 0 else (padicValInt 2 (u.1 * q + u.2) : ℝ))

/-- A depth threshold past every pinned read at `q`. -/
def nq (U : Finset (ℤ × ℤ)) (q : ℤ) : ℕ :=
  ∑ u ∈ U, padicValInt 2 (u.1 * q + u.2)

/-- The reads at a point `2^d·v + q` deep near `q`: `d·B_q` plus the
pinned reads. -/
theorem reads_eq {U : Finset (ℤ × ℤ)} (β : ℤ × ℤ → ℝ) {q v : ℤ} {d : ℕ}
    (hU : ∀ u ∈ U, Odd u.1) (hv : Odd v) (hd : nq U q < d) :
    reads U β (2 ^ d * v + q) = d * bq U β q + cq U β q := by
  have hterm : ∀ u ∈ U, β u * (padicValInt 2 (u.1 * (2 ^ d * v + q) + u.2) : ℝ) =
      d * (if u.1 * q + u.2 = 0 then β u else 0) +
        β u * (if u.1 * q + u.2 = 0 then 0 else (padicValInt 2 (u.1 * q + u.2) : ℝ)) := by
    intro u hu
    have hle : padicValInt 2 (u.1 * q + u.2) ≤ nq U q :=
      Finset.single_le_sum (f := fun u : ℤ × ℤ => padicValInt 2 (u.1 * q + u.2))
        (fun _ _ => Nat.zero_le _) hu
    rw [nu_form (hU u hu) hv (by omega)]
    split_ifs <;> ring
  rw [reads, Finset.sum_congr rfl hterm, Finset.sum_add_distrib, ← Finset.mul_sum,
    ← Finset.sum_filter, bq, cq]

theorem eval_eq {m : ℕ} (U : Finset (ℤ × ℤ)) (R : Marf m) (x : ℕ) :
    R.eval U x = R.α * Real.logb 2 x + reads U R.β x + R.γ ((x : ℤ) : ZMod (2 ^ m)) := by
  simp only [Marf.eval, reads, Int.cast_natCast]

/-! ## Chaining windows -/

/-- Chaining the chosen windows from `x` past `M` steps: some orbit point
`f^j(x)` with `M ≤ j < M + K_max` has `R(f^j(x)) ≤ R(x)`. -/
theorem multi_window {f : ℕ → ℕ} {Kmax m : ℕ} {U : Finset (ℤ × ℤ)} {R : Marf m} {δ : ℝ}
    {n0 : ℕ} (hδ : 0 < δ)
    (hv : ∀ x : ℕ, n0 ≤ x → ∃ k : ℕ, k ≤ Kmax ∧ R.eval U (f^[k] x) - R.eval U x ≤ -δ) :
    ∀ M x, (∀ i ≤ M, n0 ≤ f^[i] x) →
      ∃ j, M ≤ j ∧ j < M + Kmax ∧ R.eval U (f^[j] x) ≤ R.eval U x := by
  intro M
  induction M using Nat.strong_induction_on with
  | _ M ih =>
  intro x hx
  obtain ⟨k, hk, hR⟩ := hv x (by simpa using hx 0 (Nat.zero_le _))
  have hk1 : 1 ≤ k := by
    rcases Nat.eq_zero_or_pos k with h | h
    · subst h
      simp at hR
      linarith
    · exact h
  by_cases hM0 : M = 0
  · exact ⟨0, by omega, by omega, by simp⟩
  by_cases hMk : M ≤ k
  · exact ⟨k, hMk, by omega, by linarith⟩
  obtain ⟨j', hj1, hj2, hR'⟩ := ih (M - k) (by omega) (f^[k] x) (fun i hi => by
    rw [← Function.iterate_add_apply]
    exact hx _ (by omega))
  refine ⟨j' + k, by omega, by omega, ?_⟩
  rw [Function.iterate_add_apply]
  linarith

/-! ## The sign step: one window deep near a fixed point -/

/-- A window started `t`-deep near `q` and ending `(t-k)`-deep near `q`
moves the reads by exactly `-k·B_q`; when the log term is nonnegative,
validity forces `B_q > 0`. -/
theorem window_pos {f : ℕ → ℕ} {Kmax m : ℕ} {U : Finset (ℤ × ℤ)} {R : Marf m} {δ : ℝ}
    {n0 : ℕ} (hU : ∀ u ∈ U, Odd u.1) (hδ : 0 < δ)
    (hv : ∀ x : ℕ, n0 ≤ x → ∃ k : ℕ, k ≤ Kmax ∧ R.eval U (f^[k] x) - R.eval U x ≤ -δ)
    {q w : ℤ} {x0 t : ℕ} (hx0 : n0 ≤ x0) (hw : Odd w) (hx0eq : (x0 : ℤ) = 2 ^ t * w + q)
    (ht : nq U q + Kmax + m < t)
    (hy : ∀ k, 1 ≤ k → k ≤ Kmax → ∃ w' : ℤ, Odd w' ∧
      ((f^[k] x0 : ℕ) : ℤ) = 2 ^ (t - k) * w' + q ∧
      0 ≤ R.α * (Real.logb 2 (f^[k] x0 : ℕ) - Real.logb 2 x0)) :
    0 < bq U R.β q := by
  obtain ⟨k, hk, hR⟩ := hv x0 hx0
  have hk1 : 1 ≤ k := by
    rcases Nat.eq_zero_or_pos k with h | h
    · subst h
      simp at hR
      linarith
    · exact h
  obtain ⟨w', hw', hyeq, hsgn⟩ := hy k hk1 hk
  rw [eval_eq, eval_eq, hyeq, hx0eq, reads_eq R.β hU hw' (by omega),
    reads_eq R.β hU hw (by omega)] at hR
  have hγ : ((2 ^ (t - k) * w' + q : ℤ) : ZMod (2 ^ m)) =
      ((2 ^ t * w + q : ℤ) : ZMod (2 ^ m)) := by
    rw [ZMod.intCast_eq_intCast_iff_dvd_sub]
    have h1 : (2 : ℤ) ^ m ∣ 2 ^ (t - k) := pow_dvd_pow 2 (by omega)
    have h2 : (2 : ℤ) ^ (t - k) ∣ 2 ^ t := pow_dvd_pow 2 (by omega)
    push_cast
    rw [show (2 ^ t * w + q) - (2 ^ (t - k) * w' + q) = 2 ^ t * w - 2 ^ (t - k) * w' by ring]
    exact dvd_sub ((h1.trans h2).mul_right _) (h1.mul_right _)
  rw [hγ] at hR
  have hcast : ((t - k : ℕ) : ℝ) = (t : ℝ) - k := by
    rw [Nat.cast_sub (by omega : k ≤ t)]
  rw [hcast] at hR
  have hkpos : (0 : ℝ) < k := by exact_mod_cast hk1
  by_contra hB
  have hB' := not_lt.mp hB
  nlinarith

/-! ## The jump step: the climb-entry jump -/

/-- The climb-entry jump: a family of starts pinned away from every root
(`g·x0 = 2^D·W + r`, no form vanishing at `r/g`) whose chained windows
all end deep near `q` forces `R` up by about `d·B_q`, against validity
when `B_q > 0`. -/
theorem jump_false {f : ℕ → ℕ} {Kmax m : ℕ} {U : Finset (ℤ × ℤ)} {R : Marf m} {δ : ℝ}
    {n0 : ℕ} (hfb : ∀ n, 1 ≤ n → 1 ≤ f n ∧ f n ≤ 2 * n ∧ n ≤ 2 * f n)
    (hU : ∀ u ∈ U, Odd u.1) (hδ : 0 < δ)
    (hv : ∀ x : ℕ, n0 ≤ x → ∃ k : ℕ, k ≤ Kmax ∧ R.eval U (f^[k] x) - R.eval U x ≤ -δ)
    (q g r : ℤ) (M : ℕ) (hex : ∀ u ∈ U, g * u.2 + u.1 * r ≠ 0) (hB : 0 < bq U R.β q)
    (hfam : ∀ T : ℕ, ∃ x0 : ℕ, 1 ≤ x0 ∧ (∀ i ≤ M, n0 ≤ f^[i] x0) ∧
      (∃ (D : ℕ) (W : ℤ), T ≤ D ∧ g * x0 = 2 ^ D * W + r) ∧
      ∀ j, M ≤ j → j < M + Kmax → ∃ (d : ℕ) (v : ℤ), T ≤ d ∧ Odd v ∧
        ((f^[j] x0 : ℕ) : ℤ) = 2 ^ d * v + q) : False := by
  set G : ℝ := ∑ z : ZMod (2 ^ m), |R.γ z| with hG
  set Cx : ℝ := ∑ u ∈ U, |R.β u| * (padicValInt 2 (g * u.2 + u.1 * r) : ℝ) with hCx
  set Nx : ℕ := ∑ u ∈ U, padicValInt 2 (g * u.2 + u.1 * r) with hNx
  set X : ℝ := |R.α| * (M + Kmax) + |cq U R.β q| + Cx + 2 * G with hX
  obtain ⟨T0, hT0⟩ := exists_nat_gt (X / bq U R.β q)
  set T : ℕ := T0 + nq U q + Nx + 1 with hT
  have hTX : X < T * bq U R.β q := by
    have h1 : X / bq U R.β q < T := lt_of_lt_of_le hT0 (by rw [hT]; push_cast; linarith)
    exact (div_lt_iff₀ hB).mp h1
  obtain ⟨x0, hx1, horb, ⟨D, W, hD, hgx⟩, hfj⟩ := hfam T
  obtain ⟨j, hj1, hj2, hRj⟩ := multi_window hδ hv M x0 horb
  obtain ⟨d, v, hd, hvo, hyeq⟩ := hfj j hj1 hj2
  obtain ⟨b1, b2, b3⟩ := iter_bounds hfb j x0 hx1
  rw [eval_eq, eval_eq, hyeq, reads_eq R.β hU hvo (by omega)] at hRj
  have hrx : reads U R.β x0 ≤ Cx := by
    apply Finset.sum_le_sum
    intro u hu
    have hNle : padicValInt 2 (g * u.2 + u.1 * r) ≤ Nx :=
      Finset.single_le_sum (f := fun u : ℤ × ℤ => padicValInt 2 (g * u.2 + u.1 * r))
        (fun _ _ => Nat.zero_le _) hu
    have hle : padicValInt 2 (u.1 * x0 + u.2) ≤ padicValInt 2 (g * u.2 + u.1 * r) := by
      apply nu_bound (g := g) (Z := u.1 * W) (D := D) _ (hex u hu) (by omega)
      linear_combination u.1 * hgx
    calc R.β u * (padicValInt 2 (u.1 * x0 + u.2) : ℝ)
        ≤ |R.β u| * (padicValInt 2 (u.1 * x0 + u.2) : ℝ) :=
          mul_le_mul_of_nonneg_right (le_abs_self _) (Nat.cast_nonneg _)
      _ ≤ |R.β u| * (padicValInt 2 (g * u.2 + u.1 * r) : ℝ) :=
          mul_le_mul_of_nonneg_left (by exact_mod_cast hle) (abs_nonneg _)
  have hγb : ∀ z, |R.γ z| ≤ G := fun z =>
    Finset.single_le_sum (f := fun z => |R.γ z|) (fun _ _ => abs_nonneg _) (Finset.mem_univ z)
  have hγ1 := neg_abs_le (R.γ ((2 ^ d * v + q : ℤ) : ZMod (2 ^ m)))
  have hγ2 := le_abs_self (R.γ (((x0 : ℤ)) : ZMod (2 ^ m)))
  have hγ3 := hγb ((2 ^ d * v + q : ℤ) : ZMod (2 ^ m))
  have hγ4 := hγb (((x0 : ℤ)) : ZMod (2 ^ m))
  have hy0 : (0 : ℝ) < (f^[j] x0 : ℕ) := by exact_mod_cast (show 0 < f^[j] x0 by omega)
  have hx0 : (0 : ℝ) < (x0 : ℝ) := by exact_mod_cast (show 0 < x0 by omega)
  have hlog : ∀ a b : ℕ, (0 : ℝ) < a → (0 : ℝ) < b → (b : ℝ) ≤ 2 ^ j * a →
      Real.logb 2 b ≤ j + Real.logb 2 a := by
    intro a b ha hb hab
    calc Real.logb 2 b ≤ Real.logb 2 ((2 : ℝ) ^ j * a) := Real.logb_le_logb_of_le one_lt_two hb hab
      _ = j + Real.logb 2 a := by
        rw [Real.logb_mul (by positivity) ha.ne', Real.logb_pow, Real.logb_self_eq_one one_lt_two,
          mul_one]
  have hL1 := hlog x0 (f^[j] x0) hx0 hy0 (by exact_mod_cast b2)
  have hL2 := hlog (f^[j] x0) x0 hy0 hx0 (by exact_mod_cast b3)
  have hjJ : (j : ℝ) ≤ M + Kmax := by exact_mod_cast hj2.le
  have habs : |Real.logb 2 (f^[j] x0 : ℕ) - Real.logb 2 x0| ≤ (M + Kmax : ℝ) :=
    abs_le.mpr ⟨by linarith, by linarith⟩
  have hαlog : -(|R.α| * (M + Kmax)) ≤ R.α * (Real.logb 2 (f^[j] x0 : ℕ) - Real.logb 2 x0) := by
    have h1 := neg_abs_le (R.α * (Real.logb 2 (f^[j] x0 : ℕ) - Real.logb 2 x0))
    rw [abs_mul] at h1
    have h2 := mul_le_mul_of_nonneg_left habs (abs_nonneg R.α)
    linarith
  have hdT : (T : ℝ) * bq U R.β q ≤ d * bq U R.β q :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hd) hB.le
  have hcq := neg_abs_le (cq U R.β q)
  rw [hX] at hTX
  linarith

/-! ## The kill for either map -/

/-- The scale choice `s` keeps every start `-e·2^s` (times `g ≤ 3`) off
the roots of the forms. -/
theorem excl {a c e g : ℤ} {s : ℕ} (he : e = 1 ∨ e = -1) (hc : 1 ≤ c) (hg1 : 1 ≤ g)
    (hg3 : g ≤ 3) (ha : 3 * |a| < 2 ^ s) : g * a + c * (-e * 2 ^ s) ≠ 0 := by
  intro h
  have hP : (0 : ℤ) < 2 ^ s := by positivity
  have h1 := neg_abs_le a
  have h2 := le_abs_self a
  have h3 : g * a ≤ 3 * |a| := by nlinarith [abs_nonneg a]
  have h4 : -(3 * |a|) ≤ g * a := by nlinarith [abs_nonneg a]
  have h5 : 2 ^ s ≤ c * 2 ^ s := by nlinarith
  rcases he with rfl | rfl <;> nlinarith

/-- The adaptive kill for a map `f` that is the honest map (`e = 1`) or
the twin (`e = -1`) on ℕ. -/
theorem adaptive_kill {f : ℕ → ℕ} {e : ℤ} (he : e = 1 ∨ e = -1)
    (hbr : ∀ n : ℕ, ((f n : ℕ) : ℤ) = tz e n)
    (hfb : ∀ n, 1 ≤ n → 1 ≤ f n ∧ f n ≤ 2 * n ∧ n ≤ 2 * f n) : noAdaptiveCertificate f := by
  rintro Kmax m U hU ⟨R, δ, n0, hδ, hv⟩
  have hUo : ∀ u ∈ U, Odd u.1 := fun u hu => (hU u hu).1
  have heo : Odd e := by
    rcases he with rfl | rfl
    exacts [⟨0, rfl⟩, ⟨-1, by norm_num⟩]
  have hit := iterate_cast hbr
  have he1 : -1 ≤ e ∧ e ≤ 1 := by rcases he with rfl | rfl <;> norm_num
  set A : ℕ := ∑ u ∈ U, u.2.natAbs with hA
  set s : ℕ := 3 * A + 1 with hs
  have hsA : ∀ u ∈ U, 3 * |u.2| < (2 : ℤ) ^ s := by
    intro u hu
    have h1 : u.2.natAbs ≤ A :=
      Finset.single_le_sum (f := fun u : ℤ × ℤ => u.2.natAbs) (fun _ _ => Nat.zero_le _) hu
    have h2 : s < 2 ^ s := Nat.lt_two_pow_self
    have h3 : 3 * u.2.natAbs < 2 ^ s := by omega
    rw [Int.abs_eq_natAbs]
    exact_mod_cast h3
  have hexc : ∀ g : ℤ, 1 ≤ g → g ≤ 3 → ∀ u ∈ U, g * u.2 + u.1 * (-e * 2 ^ s) ≠ 0 :=
    fun g hg1 hg3 u hu => excl he (hU u hu).2 hg1 hg3 (hsA u hu)
  set w : ℤ := 2 * n0 + 3 with hw
  have hwo : Odd w := ⟨n0 + 1, by rw [hw]; ring⟩
  have hw3 : (n0 : ℤ) + 3 ≤ w := by rw [hw]; omega
  by_cases hα : 0 ≤ R.α
  · -- the climb side: `B_{-e} > 0`, then the climb-entry jump
    have hB : 0 < bq U R.β (-e) := by
      set t : ℕ := nq U (-e) + Kmax + m + 1 with ht
      have hpt : (1 : ℤ) ≤ 2 ^ t := one_le_pow₀ (by norm_num)
      have hX : (n0 : ℤ) + 2 ≤ 2 ^ t * w - e := by nlinarith
      obtain ⟨x0, hx0⟩ : ∃ x0 : ℕ, (x0 : ℤ) = 2 ^ t * w - e :=
        ⟨_, Int.toNat_of_nonneg (by omega)⟩
      have hx0n : n0 ≤ x0 := by omega
      have hx0p : (0 : ℝ) < x0 := by exact_mod_cast (show 0 < x0 by omega)
      apply window_pos (q := -e) (t := t) hUo hδ hv hx0n hwo (by rw [hx0]; ring) (by omega)
      intro k hk1 hk
      have h := tz_iter_climb heo k (t - k) w
      rw [show t - k + k = t by omega] at h
      have hy : ((f^[k] x0 : ℕ) : ℤ) = 2 ^ (t - k) * (3 ^ k * w) - e := by rw [hit, hx0, h]
      refine ⟨3 ^ k * w, (Odd.pow ⟨1, rfl⟩).mul hwo, by rw [hy]; ring, ?_⟩
      have hle : (x0 : ℤ) ≤ ((f^[k] x0 : ℕ) : ℤ) := by
        have h23 : (2 : ℤ) ^ k ≤ 3 ^ k := pow_le_pow_left₀ (by norm_num) (by norm_num) k
        have hpow : (2 : ℤ) ^ t = 2 ^ (t - k) * 2 ^ k := by
          rw [← pow_add, Nat.sub_add_cancel (by omega)]
        have hp0 : (0 : ℤ) < 2 ^ (t - k) := by positivity
        rw [hy, hx0, hpow]
        have : (2 : ℤ) ^ (t - k) * 2 ^ k ≤ 2 ^ (t - k) * 3 ^ k :=
          mul_le_mul_of_nonneg_left h23 hp0.le
        nlinarith
      have hle' : (x0 : ℝ) ≤ ((f^[k] x0 : ℕ) : ℝ) := by exact_mod_cast hle
      exact mul_nonneg hα (sub_nonneg.mpr (Real.logb_le_logb_of_le one_lt_two hx0p hle'))
    apply jump_false hfb hUo hδ hv (-e) 1 (-e * 2 ^ s) s (hexc 1 le_rfl (by norm_num)) hB
    intro T
    set t : ℕ := T + Kmax with ht
    have hpt : (1 : ℤ) ≤ 2 ^ t := one_le_pow₀ (by norm_num)
    have hps : (1 : ℤ) ≤ 2 ^ s := one_le_pow₀ (by norm_num)
    have hY : (n0 : ℤ) + 2 ≤ 2 ^ t * w - e := by nlinarith
    have hX : (n0 : ℤ) + 2 ≤ 2 ^ s * (2 ^ t * w - e) := by nlinarith
    obtain ⟨x0, hx0⟩ : ∃ x0 : ℕ, (x0 : ℤ) = 2 ^ s * (2 ^ t * w - e) :=
      ⟨_, Int.toNat_of_nonneg (by omega)⟩
    have hdown : ∀ i ≤ s, ((f^[i] x0 : ℕ) : ℤ) = 2 ^ (s - i) * (2 ^ t * w - e) := by
      intro i hi
      have h := tz_iter_double e i (s - i) (2 ^ t * w - e)
      rw [show s - i + i = s by omega] at h
      rw [hit, hx0, h]
    refine ⟨x0, by omega, fun i hi => ?_, ⟨s + t, w, by omega, by rw [hx0]; ring⟩, ?_⟩
    · have h := hdown i hi
      have : (1 : ℤ) ≤ 2 ^ (s - i) := one_le_pow₀ (by norm_num)
      have : (n0 : ℤ) ≤ ((f^[i] x0 : ℕ) : ℤ) := by rw [h]; nlinarith
      exact_mod_cast this
    · intro j hj1 hj2
      obtain ⟨i, rfl⟩ : ∃ i, j = i + s := ⟨j - s, by omega⟩
      have h := tz_iter_climb heo i (t - i) w
      rw [show t - i + i = t by omega] at h
      refine ⟨t - i, 3 ^ i * w, by omega, (Odd.pow ⟨1, rfl⟩).mul hwo, ?_⟩
      have h0 := hdown s le_rfl
      rw [Nat.sub_self, pow_zero, one_mul] at h0
      rw [Function.iterate_add_apply, hit, h0, h]
      ring
  · -- the descent side: `B_0 > 0`, then the descent-entry jump
    have hα' : R.α ≤ 0 := (not_le.mp hα).le
    have hB : 0 < bq U R.β 0 := by
      set t : ℕ := nq U 0 + Kmax + m + 1 with ht
      have hpt : (1 : ℤ) ≤ 2 ^ t := one_le_pow₀ (by norm_num)
      have hX : (n0 : ℤ) + 3 ≤ 2 ^ t * w := by nlinarith
      obtain ⟨x0, hx0⟩ : ∃ x0 : ℕ, (x0 : ℤ) = 2 ^ t * w :=
        ⟨_, Int.toNat_of_nonneg (by omega)⟩
      have hx0n : n0 ≤ x0 := by omega
      apply window_pos (q := 0) (t := t) hUo hδ hv hx0n hwo (by rw [hx0]; ring) (by omega)
      intro k hk1 hk
      have h := tz_iter_double e k (t - k) w
      rw [show t - k + k = t by omega] at h
      have hy : ((f^[k] x0 : ℕ) : ℤ) = 2 ^ (t - k) * w := by rw [hit, hx0, h]
      refine ⟨w, hwo, by rw [hy]; ring, ?_⟩
      have hp0 : (1 : ℤ) ≤ 2 ^ (t - k) := one_le_pow₀ (by norm_num)
      have hle : ((f^[k] x0 : ℕ) : ℤ) ≤ (x0 : ℤ) := by
        have hpow : (2 : ℤ) ^ t = 2 ^ (t - k) * 2 ^ k := by
          rw [← pow_add, Nat.sub_add_cancel (by omega)]
        have h2k : (1 : ℤ) ≤ 2 ^ k := one_le_pow₀ (by norm_num)
        rw [hy, hx0, hpow]
        have : (2 : ℤ) ^ (t - k) * 1 ≤ 2 ^ (t - k) * 2 ^ k :=
          mul_le_mul_of_nonneg_left h2k (by positivity)
        nlinarith
      have hy0 : (0 : ℝ) < ((f^[k] x0 : ℕ) : ℝ) := by
        have : (0 : ℤ) < ((f^[k] x0 : ℕ) : ℤ) := by rw [hy]; nlinarith
        exact_mod_cast this
      have hle' : ((f^[k] x0 : ℕ) : ℝ) ≤ (x0 : ℝ) := by exact_mod_cast hle
      exact mul_nonneg_of_nonpos_of_nonpos hα'
        (sub_nonpos.mpr (Real.logb_le_logb_of_le one_lt_two hy0 hle'))
    apply jump_false hfb hUo hδ hv 0 3 (-e * 2 ^ s) (s + 1) (hexc 3 (by norm_num) le_rfl) hB
    intro T
    set t : ℕ := T + Kmax with ht
    set P : ℤ := 2 ^ (t + 1) with hP
    obtain ⟨Q, hQ⟩ : (3 : ℤ) ∣ 4 ^ (t + 1) - 1 := by
      have := sub_dvd_pow_sub_pow (4 : ℤ) 1 (t + 1)
      norm_num at this
      exact this
    have hP2 : P * P = 4 ^ (t + 1) := by rw [hP, ← mul_pow]; norm_num
    have hP1 : (2 : ℤ) ≤ P := by
      rw [hP, pow_succ]
      have : (1 : ℤ) ≤ 2 ^ t := one_le_pow₀ (by norm_num)
      linarith
    set L : ℤ := P + n0 with hL
    set w' : ℤ := e * P + 3 + 6 * L with hw'
    set z : ℤ := e * Q + P * (1 + 2 * L) with hz
    have hz3 : 3 * z + e = P * w' := by
      rw [hz, hw']
      linear_combination (-e) * hQ - e * hP2
    have hw'o : Odd w' := ⟨e * 2 ^ t + 1 + 3 * L, by rw [hw', hP, pow_succ]; ring⟩
    have hw'n : 6 * (n0 : ℤ) + 3 ≤ w' := by rw [hw', hL]; nlinarith
    have hPw : w' ≤ P * w' := by nlinarith
    have hzn : 2 * (n0 : ℤ) + 1 ≤ z := by omega
    have hps : (1 : ℤ) ≤ 2 ^ s := one_le_pow₀ (by norm_num)
    have hX : (n0 : ℤ) + 1 ≤ 2 ^ s * z := by nlinarith
    obtain ⟨x0, hx0⟩ : ∃ x0 : ℕ, (x0 : ℤ) = 2 ^ s * z :=
      ⟨_, Int.toNat_of_nonneg (by omega)⟩
    have hdown : ∀ i ≤ s, ((f^[i] x0 : ℕ) : ℤ) = 2 ^ (s - i) * z := by
      intro i hi
      have h := tz_iter_double e i (s - i) z
      rw [show s - i + i = s by omega] at h
      rw [hit, hx0, h]
    have hentry : ((f^[s + 1] x0 : ℕ) : ℤ) = 2 ^ t * w' := by
      rw [Function.iterate_succ_apply', hbr, hdown s le_rfl, Nat.sub_self, pow_zero, one_mul]
      apply tz_entry heo
      rw [hz3, hP, pow_succ]
      ring
    have hpt : (1 : ℤ) ≤ 2 ^ t := one_le_pow₀ (by norm_num)
    refine ⟨x0, by omega, fun i hi => ?_, ⟨s + t + 1, w', by omega, ?_⟩, ?_⟩
    · rcases Nat.lt_or_ge i (s + 1) with hi' | hi'
      · have h := hdown i (by omega)
        have h1 : (1 : ℤ) ≤ 2 ^ (s - i) := one_le_pow₀ (by norm_num)
        have : (n0 : ℤ) ≤ ((f^[i] x0 : ℕ) : ℤ) := by
          rw [h]
          exact le_trans (by omega) (le_mul_of_one_le_left (by omega) h1)
        exact_mod_cast this
      · obtain rfl : i = s + 1 := by omega
        have : (n0 : ℤ) ≤ ((f^[s + 1] x0 : ℕ) : ℤ) := by
          rw [hentry]
          exact le_trans (by omega) (le_mul_of_one_le_left (by omega) hpt)
        exact_mod_cast this
    · rw [hx0, show (2 : ℤ) ^ (s + t + 1) = 2 ^ s * P by rw [hP, ← pow_add, add_assoc]]
      linear_combination 2 ^ s * hz3
    · intro j hj1 hj2
      obtain ⟨i, rfl⟩ : ∃ i, j = i + (s + 1) := ⟨j - (s + 1), by omega⟩
      have h := tz_iter_double e i (t - i) w'
      rw [show t - i + i = t by omega] at h
      refine ⟨t - i, w', by omega, hw'o, ?_⟩
      rw [Function.iterate_add_apply, hit, hentry, h]
      ring

theorem fixed_of_adaptive {f : ℕ → ℕ} (h : noAdaptiveCertificate f) : noCertificate f := by
  rintro K m U - hU ⟨R, δ, n0, hδ, hv⟩
  exact h K m U hU ⟨R, δ, n0, hδ, fun x hx => ⟨K, le_rfl, hv x hx⟩⟩

theorem patched_of_fixed {f : ℕ → ℕ} (h : noCertificate f) : noPatchedCertificate f := by
  rintro K m U hK hU ⟨R, δ, n0, hδ, hv, -⟩
  exact h K m U hK hU ⟨R, δ, n0, hδ, hv⟩

theorem shifted_coupling : shiftedCoupling := by
  intro x hx
  rw [collatzT_of_odd hx]
  set y := (3 * x + 1) / 2 with hy
  have h : 3 * x + 1 = 2 * y := by omega
  rw [h, padicValNat.mul (by norm_num) (by omega), padicValNat.self (by norm_num), add_comm]

theorem enclosure : log2ThreeEnclosure := by
  constructor
  · rw [Real.lt_logb_iff_rpow_lt one_lt_two (by norm_num)]
    by_contra h
    have h1 : (3 : ℝ) ^ 53 ≤ ((2 : ℝ) ^ ((84 : ℝ) / 53)) ^ (53 : ℕ) :=
      pow_le_pow_left₀ (by norm_num) (not_lt.mp h) 53
    have h2 : ((2 : ℝ) ^ ((84 : ℝ) / 53)) ^ (53 : ℕ) = 2 ^ (84 : ℕ) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    rw [h2] at h1
    norm_num at h1
  · rw [Real.logb_lt_iff_lt_rpow one_lt_two (by norm_num)]
    by_contra h
    have h1 : ((2 : ℝ) ^ ((485 : ℝ) / 306)) ^ (306 : ℕ) ≤ (3 : ℝ) ^ 306 :=
      pow_le_pow_left₀ (by positivity) (not_lt.mp h) 306
    have h2 : ((2 : ℝ) ^ ((485 : ℝ) / 306)) ^ (306 : ℕ) = 2 ^ (485 : ℕ) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    rw [h2] at h1
    have h3 : (3 : ℝ) ^ 306 < 2 ^ (485 : ℕ) := by
      exact_mod_cast (show 3 ^ 306 < 2 ^ 485 by decide +kernel)
    exact (not_le.mpr h3) h1

theorem claim : statement := by
  have hT : noAdaptiveCertificate collatzT :=
    adaptive_kill (Or.inl rfl) collatzT_cast collatzT_bounds
  have hT' : noAdaptiveCertificate twinT :=
    adaptive_kill (Or.inr rfl) twinT_cast twinT_bounds
  exact ⟨fixed_of_adaptive hT, patched_of_fixed (fixed_of_adaptive hT), hT,
    fixed_of_adaptive hT', patched_of_fixed (fixed_of_adaptive hT'), hT',
    shifted_coupling, enclosure⟩

end Collatz.L167
