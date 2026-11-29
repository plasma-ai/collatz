/-
Collatz/G2Divergence/L9383_SublinearOddCountLoss/Proof.lean -- proof of
claim L9383.

Wiki claim: wiki/theory/g2_divergence/L9383_sublinear_odd_count_loss (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Exact orbit formula `x_t 2^t = n 3^(q_x t) corr` with the correction
  product `corr = ∏ (1 + 1/(3 x_s))` over the odd steps (`orbit_formula`),
  `corr ≥ 1`, and `corr > 1` once an odd step occurred (`corr_props`).
* Harmonic product bound for distinct positive integers
  (`harmonic_prod`); a divergent orbit is injective, since a repeat makes
  the orbit periodic and hence bounded (`not_tendsto_of_repeat`,
  `iterate_injective`), so `corr ≤ t + 1` (`corr_le`) and
  `t log 2 ≤ log n + q_x(t) log 3 + log (t+1)` (`log_bound`).
* A non-divergent positive orbit visits a bounded set infinitely often, so
  one value repeats (`exists_repeat`); the cycle equation gives
  `3^a < 2^h` (`cycle_lt`) and the odd count grows at density
  `a/h < log 2 / log 3` (`nondivergent_bound`).
* The finite-set transfer (`finite_transfer`) takes the maximum density and
  constant over `S` and shows the limsup is at most `-δ/2 < 0`; the
  single-output statement is the case `S = {m}` (`claim_part1`).
-/
import Mathlib
import Collatz.G2Divergence.L9383_SublinearOddCountLoss.Statement

namespace Collatz.L9383

theorem collatzT_pos {n : ℕ} (hn : 1 ≤ n) : 1 ≤ collatzT n := by
  unfold collatzT
  split_ifs <;> omega

theorem iterate_pos {n : ℕ} (hn : 1 ≤ n) (t : ℕ) : 1 ≤ collatzT^[t] n := by
  induction t with
  | zero => simpa using hn
  | succ t ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

/-! ## The orbit formula -/

theorem oddCount_eq_sum (n t : ℕ) :
    oddCount n t = ∑ s ∈ Finset.range t, if collatzT^[s] n % 2 = 1 then 1 else 0 := by
  unfold oddCount; rw [Finset.card_filter]

theorem oddCount_add (n s t : ℕ) :
    oddCount n (s + t) = oddCount n s + oddCount (collatzT^[s] n) t := by
  rw [oddCount_eq_sum, oddCount_eq_sum, oddCount_eq_sum, Finset.sum_range_add]
  congr 1
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [← Function.iterate_add_apply, add_comm]

theorem oddCount_succ (n t : ℕ) :
    oddCount n (t + 1) = oddCount n t + if collatzT^[t] n % 2 = 1 then 1 else 0 := by
  rw [oddCount_eq_sum, oddCount_eq_sum, Finset.sum_range_succ]

theorem oddCount_le (n t : ℕ) : oddCount n t ≤ t := by
  unfold oddCount
  calc _ ≤ (Finset.range t).card := Finset.card_filter_le _ _
    _ = t := Finset.card_range t

/-- The multiplicative correction `∏ (1 + 1/(3 x_s))` over the odd steps. -/
noncomputable def corr (n t : ℕ) : ℝ :=
  ∏ s ∈ Finset.range t,
    if collatzT^[s] n % 2 = 1 then 1 + 1 / (3 * (collatzT^[s] n : ℝ)) else 1

theorem orbit_formula {n : ℕ} (hn : 1 ≤ n) (t : ℕ) :
    (collatzT^[t] n : ℝ) * 2 ^ t = n * 3 ^ oddCount n t * corr n t := by
  induction t with
  | zero => simp [corr, oddCount]
  | succ t ih =>
    have hz := iterate_pos hn t
    have hzr : (0 : ℝ) < (collatzT^[t] n : ℝ) := by exact_mod_cast hz
    rw [Function.iterate_succ_apply', oddCount_succ, corr, Finset.prod_range_succ, ← corr]
    by_cases hp : collatzT^[t] n % 2 = 1
    · have hT : collatzT (collatzT^[t] n) = (3 * collatzT^[t] n + 1) / 2 := collatzT_of_odd hp
      have h2 : ((3 * collatzT^[t] n + 1) / 2) * 2 = 3 * collatzT^[t] n + 1 := by omega
      have h2r : (((3 * collatzT^[t] n + 1) / 2 : ℕ) : ℝ) * 2 = 3 * (collatzT^[t] n : ℝ) + 1 := by
        exact_mod_cast h2
      rw [hT]
      simp only [hp, ite_true]
      rw [pow_succ 2 t, pow_succ 3 (oddCount n t)]
      have h3 : (3 * (collatzT^[t] n : ℝ) + 1) * 2 ^ t =
          3 * ((collatzT^[t] n : ℝ) * 2 ^ t) * (1 + 1 / (3 * (collatzT^[t] n : ℝ))) := by
        field_simp
      calc (((3 * collatzT^[t] n + 1) / 2 : ℕ) : ℝ) * (2 ^ t * 2)
          = (((3 * collatzT^[t] n + 1) / 2 : ℕ) : ℝ) * 2 * 2 ^ t := by ring
        _ = (3 * (collatzT^[t] n : ℝ) + 1) * 2 ^ t := by rw [h2r]
        _ = _ := by rw [h3, ih]; ring
    · have hp' : collatzT^[t] n % 2 = 0 := by omega
      have hT : collatzT (collatzT^[t] n) = collatzT^[t] n / 2 := collatzT_of_even hp'
      have h2 : (collatzT^[t] n / 2) * 2 = collatzT^[t] n := by omega
      have h2r : ((collatzT^[t] n / 2 : ℕ) : ℝ) * 2 = (collatzT^[t] n : ℝ) := by
        exact_mod_cast h2
      rw [hT]
      simp only [hp, ite_false]
      rw [pow_succ 2 t]
      calc ((collatzT^[t] n / 2 : ℕ) : ℝ) * (2 ^ t * 2)
          = ((collatzT^[t] n / 2 : ℕ) : ℝ) * 2 * 2 ^ t := by ring
        _ = (collatzT^[t] n : ℝ) * 2 ^ t := by rw [h2r]
        _ = _ := by rw [ih]; ring

theorem corr_props {n : ℕ} (hn : 1 ≤ n) (t : ℕ) :
    1 ≤ corr n t ∧ (1 ≤ oddCount n t → 1 < corr n t) := by
  induction t with
  | zero => simp [corr, oddCount]
  | succ t ih =>
    have hz := iterate_pos hn t
    have hzr : (0 : ℝ) < (collatzT^[t] n : ℝ) := by exact_mod_cast hz
    rw [oddCount_succ, corr, Finset.prod_range_succ, ← corr]
    by_cases hp : collatzT^[t] n % 2 = 1
    · simp only [hp, ite_true]
      have hf : (1 : ℝ) < 1 + 1 / (3 * (collatzT^[t] n : ℝ)) := by
        have : (0 : ℝ) < 1 / (3 * (collatzT^[t] n : ℝ)) := by positivity
        linarith
      refine ⟨by nlinarith [ih.1], fun _ => by nlinarith [ih.1]⟩
    · simp only [hp, ite_false, add_zero, mul_one]
      exact ih

/-! ## The harmonic product bound -/

theorem harmonic_prod (V : Finset ℕ) (hV : ∀ v ∈ V, 1 ≤ v) :
    ∏ v ∈ V, (1 + 1 / (v : ℝ)) ≤ V.card + 1 := by
  induction V using Finset.induction_on_max with
  | empty => simp
  | insert a V hlt ih =>
    have haV : a ∉ V := fun h => lt_irrefl _ (hlt a h)
    have ha1 : 1 ≤ a := hV a (Finset.mem_insert_self _ _)
    have hV' : ∀ v ∈ V, 1 ≤ v := fun v hv => hV v (Finset.mem_insert_of_mem hv)
    have hcard : V.card + 1 ≤ a := by
      have hsub : V ⊆ Finset.Ico 1 a := fun v hv =>
        Finset.mem_Ico.mpr ⟨hV' v hv, hlt v hv⟩
      have := Finset.card_le_card hsub
      simp at this
      omega
    rw [Finset.prod_insert haV, Finset.card_insert_of_notMem haV]
    have hapos : (0 : ℝ) < a := by exact_mod_cast ha1
    have hc : ((V.card : ℝ) + 1) ≤ a := by exact_mod_cast hcard
    have hP := ih hV'
    have hPpos : 0 ≤ ∏ v ∈ V, (1 + 1 / (v : ℝ)) :=
      Finset.prod_nonneg fun v _ => by positivity
    calc (1 + 1 / (a : ℝ)) * ∏ v ∈ V, (1 + 1 / (v : ℝ))
        ≤ (1 + 1 / (a : ℝ)) * ((V.card : ℝ) + 1) := by
          apply mul_le_mul_of_nonneg_left hP (by positivity)
      _ ≤ ((V.card : ℝ) + 1) + 1 := by
          have : ((V.card : ℝ) + 1) / a ≤ 1 := by
            rw [div_le_one hapos]; exact hc
          calc (1 + 1 / (a : ℝ)) * ((V.card : ℝ) + 1)
              = ((V.card : ℝ) + 1) + ((V.card : ℝ) + 1) / a := by ring
            _ ≤ _ := by linarith
      _ = _ := by push_cast; ring

/-! ## Periodic orbits -/

theorem iterate_periodic {n i p : ℕ} (h : collatzT^[i] n = collatzT^[i + p] n) (a r : ℕ) :
    collatzT^[i + p * a + r] n = collatzT^[i + r] n := by
  have h1 : ∀ a : ℕ, collatzT^[i + p * a] n = collatzT^[i] n := by
    intro a
    induction a with
    | zero => simp
    | succ a ih =>
      have : i + p * (a + 1) = p + (i + p * a) := by ring
      rw [this, Function.iterate_add_apply, ih, ← Function.iterate_add_apply,
        add_comm p i, ← h]
  have e1 : i + p * a + r = r + (i + p * a) := by ring
  have e2 : i + r = r + i := by ring
  rw [e1, Function.iterate_add_apply, h1, e2, Function.iterate_add_apply]

theorem iterate_periodic_mod {n i p : ℕ}
    (h : collatzT^[i] n = collatzT^[i + p] n) {t : ℕ} (ht : i ≤ t) :
    collatzT^[t] n = collatzT^[i + (t - i) % p] n := by
  have := iterate_periodic h ((t - i) / p) ((t - i) % p)
  have e : i + p * ((t - i) / p) + (t - i) % p = t := by
    have := Nat.div_add_mod (t - i) p
    omega
  rw [e] at this
  exact this

theorem not_tendsto_of_repeat {n i j : ℕ} (hij : i < j)
    (h : collatzT^[i] n = collatzT^[j] n) :
    ¬ Filter.Tendsto (fun t => collatzT^[t] n) Filter.atTop Filter.atTop := by
  intro hT
  set p := j - i with hpdef
  have hp : 0 < p := by omega
  have hj : j = i + p := by omega
  rw [hj] at h
  set M := (Finset.range j).sup (fun s => collatzT^[s] n) with hM
  have hb : ∀ t, collatzT^[t] n ≤ M := by
    intro t
    by_cases ht : t < j
    · exact Finset.le_sup (f := fun s => collatzT^[s] n) (Finset.mem_range.mpr ht)
    · rw [iterate_periodic_mod h (by omega)]
      refine Finset.le_sup (f := fun s => collatzT^[s] n) (Finset.mem_range.mpr ?_)
      have := Nat.mod_lt (t - i) hp
      omega
  have := (Filter.tendsto_atTop.mp hT (M + 1)).exists
  obtain ⟨t, ht⟩ := this
  have := hb t
  omega

theorem iterate_injective {n : ℕ} (hT : Filter.Tendsto (fun t => collatzT^[t] n)
    Filter.atTop Filter.atTop) : Function.Injective (fun t => collatzT^[t] n) := by
  intro i j hij
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · exact not_tendsto_of_repeat h hij hT
  · exact not_tendsto_of_repeat h hij.symm hT

theorem corr_le {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (fun t => collatzT^[t] n)) (t : ℕ) :
    corr n t ≤ t + 1 := by
  set A := (Finset.range t).filter fun s => collatzT^[s] n % 2 = 1 with hA
  have h1 : corr n t = ∏ s ∈ A, (1 + 1 / (3 * (collatzT^[s] n : ℝ))) := by
    rw [corr, hA, Finset.prod_filter]
  have h2 : ∏ s ∈ A, (1 + 1 / (3 * (collatzT^[s] n : ℝ))) ≤
      ∏ s ∈ A, (1 + 1 / ((collatzT^[s] n : ℕ) : ℝ)) := by
    refine Finset.prod_le_prod₀ (fun s _ => by positivity) fun s _ => ?_
    have hz : (1 : ℝ) ≤ (collatzT^[s] n : ℝ) := by exact_mod_cast iterate_pos hn s
    have : 1 / (3 * (collatzT^[s] n : ℝ)) ≤ 1 / ((collatzT^[s] n : ℕ) : ℝ) := by
      apply one_div_le_one_div_of_le (by linarith); linarith
    linarith
  have h3 : ∏ s ∈ A, (1 + 1 / ((collatzT^[s] n : ℕ) : ℝ)) =
      ∏ v ∈ A.image (fun s => collatzT^[s] n), (1 + 1 / (v : ℝ)) := by
    rw [Finset.prod_image (fun a _ b _ hab => hinj hab)]
  have h4 := harmonic_prod (A.image (fun s => collatzT^[s] n)) (by
    intro v hv
    obtain ⟨s, _, rfl⟩ := Finset.mem_image.mp hv
    exact iterate_pos hn s)
  rw [Finset.card_image_of_injective _ hinj] at h4
  have h5 : (A.card : ℝ) ≤ t := by
    have : A.card ≤ t := by
      calc A.card ≤ (Finset.range t).card := Finset.card_filter_le _ _
        _ = t := Finset.card_range t
    exact_mod_cast this
  linarith

theorem log_bound {n : ℕ} (hn : 1 ≤ n)
    (hT : Filter.Tendsto (fun t => collatzT^[t] n) Filter.atTop Filter.atTop) (t : ℕ) :
    t * Real.log 2 ≤ Real.log n + oddCount n t * Real.log 3 + Real.log (t + 1) := by
  have hf := orbit_formula hn t
  have hz : (1 : ℝ) ≤ (collatzT^[t] n : ℝ) := by exact_mod_cast iterate_pos hn t
  have hc := corr_le hn (iterate_injective hT) t
  have hc1 := (corr_props hn t).1
  have hnr : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have h2 : (2 : ℝ) ^ t ≤ n * 3 ^ oddCount n t * (t + 1) := by
    calc (2 : ℝ) ^ t ≤ (collatzT^[t] n : ℝ) * 2 ^ t := by nlinarith [pow_pos (two_pos (α := ℝ)) t]
      _ = n * 3 ^ oddCount n t * corr n t := hf
      _ ≤ _ := by
        apply mul_le_mul_of_nonneg_left hc (by positivity)
  have h2pos : (0 : ℝ) < (2 : ℝ) ^ t := by positivity
  have := Real.log_le_log h2pos h2
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow] at this
  linarith

/-! ## Non-divergent orbits are eventually periodic with odd density below `γ` -/

theorem exists_repeat {m : ℕ} (hm : 1 ≤ m)
    (h : ¬ Filter.Tendsto (fun t => collatzT^[t] m) Filter.atTop Filter.atTop) :
    ∃ i p : ℕ, 0 < p ∧ collatzT^[i] m = collatzT^[i + p] m := by
  rw [Filter.tendsto_atTop] at h
  obtain ⟨b, hb⟩ := not_forall.mp h
  have hfreq : ∃ᶠ t in Filter.atTop, collatzT^[t] m < b := by
    refine Filter.Frequently.mono (Filter.not_eventually.mp hb) fun t ht => ?_
    exact not_le.mp ht
  have hinf : {t : ℕ | collatzT^[t] m < b}.Infinite :=
    Nat.frequently_atTop_iff_infinite.mp hfreq
  obtain ⟨i, hi, j, hj, hne, heq⟩ := hinf.exists_ne_map_eq_of_mapsTo
    (f := fun t => collatzT^[t] m) (t := Set.Icc 1 b)
    (fun t ht => ⟨iterate_pos hm t, le_of_lt ht⟩) (Set.finite_Icc 1 b)
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · exact ⟨i, j - i, by omega, by rw [show i + (j - i) = j by omega]; exact heq⟩
  · exact ⟨j, i - j, by omega, by rw [show j + (i - j) = i by omega]; exact heq.symm⟩

theorem cycle_lt {w p : ℕ} (hw : 1 ≤ w) (hp : 0 < p) (h : collatzT^[p] w = w) :
    (3 : ℝ) ^ oddCount w p < 2 ^ p := by
  by_cases hA : oddCount w p = 0
  · rw [hA, pow_zero]; exact one_lt_pow₀ (by norm_num) hp.ne'
  · have hf := orbit_formula hw p
    rw [h] at hf
    have hwr : (0 : ℝ) < w := by exact_mod_cast hw
    have hc := (corr_props hw p).2 (by omega)
    have h1 : (2 : ℝ) ^ p = 3 ^ oddCount w p * corr w p := by
      have : (w : ℝ) * 2 ^ p = w * (3 ^ oddCount w p * corr w p) := by rw [hf]; ring
      exact mul_left_cancel₀ hwr.ne' this
    rw [h1]
    have : (0 : ℝ) < 3 ^ oddCount w p := by positivity
    nlinarith

theorem oddCount_periodic {w p : ℕ} (h : collatzT^[p] w = w) (a : ℕ) :
    oddCount w (p * a) = a * oddCount w p := by
  have hp : ∀ a : ℕ, collatzT^[p * a] w = w := by
    intro a
    induction a with
    | zero => simp
    | succ a ih =>
      rw [Nat.mul_succ, Function.iterate_add_apply, h, ih]
  induction a with
  | zero => simp [oddCount]
  | succ a ih =>
    rw [Nat.mul_succ, oddCount_add, ih, hp a]; ring

theorem nondivergent_bound {m : ℕ} (hm : 1 ≤ m)
    (h : ¬ Filter.Tendsto (fun t => collatzT^[t] m) Filter.atTop Filter.atTop) :
    ∃ ρ C : ℝ, 0 ≤ C ∧ ρ < Real.log 2 / Real.log 3 ∧
      ∀ t : ℕ, (oddCount m t : ℝ) ≤ ρ * t + C := by
  obtain ⟨i, p, hp, hrep⟩ := exists_repeat hm h
  set w := collatzT^[i] m with hw
  have hw1 : 1 ≤ w := iterate_pos hm i
  have hcyc : collatzT^[p] w = w :=
    calc collatzT^[p] w = collatzT^[p + i] m := (Function.iterate_add_apply collatzT p i m).symm
      _ = collatzT^[i + p] m := by rw [add_comm]
      _ = w := hrep.symm
  set A := oddCount w p with hA
  have hlt := cycle_lt hw1 hp hcyc
  have hpr : (0 : ℝ) < p := by exact_mod_cast hp
  refine ⟨(A : ℝ) / p, i + p, by positivity, ?_, ?_⟩
  · have hl3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
    rw [div_lt_div_iff₀ hpr hl3]
    have := Real.log_lt_log (by positivity) hlt
    rw [Real.log_pow, Real.log_pow] at this
    linarith
  · intro t
    by_cases ht : t < i
    · have := oddCount_le m t
      have h1 : (oddCount m t : ℝ) ≤ t := by exact_mod_cast this
      have h2 : (0 : ℝ) ≤ (A : ℝ) / p * t := by positivity
      have h3 : (t : ℝ) ≤ i := by exact_mod_cast ht.le
      have h4 : (0 : ℝ) ≤ p := hpr.le
      linarith
    · have ht := not_lt.mp ht
      obtain ⟨a, r, hrl, ht'⟩ : ∃ a r : ℕ, r < p ∧ t = i + (p * a + r) :=
        ⟨(t - i) / p, (t - i) % p, Nat.mod_lt _ hp, by
          have := Nat.div_add_mod (t - i) p
          omega⟩
      have e1 : oddCount m t = oddCount m i + (a * A + oddCount w r) := by
        have e : oddCount w (p * a + r) = oddCount w (p * a) + oddCount w r := by
          rw [oddCount_add]
          congr 2
          have : ∀ a : ℕ, collatzT^[p * a] w = w := by
            intro a
            induction a with
            | zero => simp
            | succ a ih => rw [Nat.mul_succ, Function.iterate_add_apply, hcyc, ih]
          rw [this a]
        rw [ht', oddCount_add, e, oddCount_periodic hcyc]
      have h1 : oddCount m i ≤ i := oddCount_le m i
      have h2 : oddCount w r ≤ r := oddCount_le w r
      have h3 : oddCount m t ≤ i + a * A + p := by omega
      have h4 : (a : ℝ) * p ≤ t := by
        have : p * a ≤ t := by omega
        have : a * p ≤ t := by rw [Nat.mul_comm]; exact this
        exact_mod_cast this
      have h5 : (a : ℝ) * A ≤ (A : ℝ) / p * t := by
        rw [div_mul_eq_mul_div, le_div_iff₀ hpr]
        have : (0 : ℝ) ≤ A := by positivity
        nlinarith
      have h3' : (oddCount m t : ℝ) ≤ i + a * A + p := by exact_mod_cast h3
      linarith

/-! ## The finite-set transfer and the single-output statement -/

theorem eventually_log_le {c : ℝ} (hc : 0 < c) :
    ∀ᶠ t : ℕ in Filter.atTop, Real.log ((t : ℝ) + 1) ≤ c * ((t : ℝ) + 1) := by
  have h1 := Real.isLittleO_log_id_atTop.def hc
  have h2 : Filter.Tendsto (fun t : ℕ => (t : ℝ) + 1) Filter.atTop Filter.atTop :=
    Filter.tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop
  filter_upwards [h2.eventually h1] with t ht
  have hpos : (0 : ℝ) < (t : ℝ) + 1 := by positivity
  simp only [id, Real.norm_eq_abs, abs_of_pos hpos] at ht
  exact le_trans (le_abs_self _) ht

theorem finite_transfer {n : ℕ} (hn : 1 ≤ n)
    (hT : Filter.Tendsto (fun t => collatzT^[t] n) Filter.atTop Filter.atTop)
    (S : Finset ℕ) (hS : S.Nonempty) (hpos : ∀ m ∈ S, 1 ≤ m)
    (hlim : 0 ≤ Filter.limsup
      (fun t : ℕ => (S.sup' hS (fun m => (oddCount m t : ℝ) - oddCount n t)) / t)
      Filter.atTop) :
    ∃ m ∈ S, Filter.Tendsto (fun t => collatzT^[t] m) Filter.atTop Filter.atTop := by
  by_contra hno
  have hno' : ∀ m ∈ S, ¬ Filter.Tendsto (fun t => collatzT^[t] m) Filter.atTop Filter.atTop :=
    fun m hm h => hno ⟨m, hm, h⟩
  have hex : ∀ m ∈ S, ∃ ρ C : ℝ, 0 ≤ C ∧ ρ < Real.log 2 / Real.log 3 ∧
      ∀ t : ℕ, (oddCount m t : ℝ) ≤ ρ * t + C :=
    fun m hm => nondivergent_bound (hpos m hm) (hno' m hm)
  choose! ρ C hC hρ hb using hex
  obtain ⟨m0, hm0⟩ := hS
  have hL : 0 < Real.log 3 := Real.log_pos (by norm_num)
  set L := Real.log 3 with hLdef
  set γ := Real.log 2 / L with hγ
  set ρs := S.sup' ⟨m0, hm0⟩ ρ with hρs
  set Cs := S.sup' ⟨m0, hm0⟩ C with hCs
  have hρs_lt : ρs < γ := (Finset.sup'_lt_iff _).mpr hρ
  have hCs0 : 0 ≤ Cs := le_trans (hC m0 hm0) (Finset.le_sup' C hm0)
  set δ := γ - ρs with hδ
  have hδpos : 0 < δ := by linarith
  have hbound : ∀ m ∈ S, ∀ t : ℕ, (oddCount m t : ℝ) ≤ ρs * t + Cs := by
    intro m hm t
    have h1 := hb m hm t
    have h2 : ρ m ≤ ρs := Finset.le_sup' ρ hm
    have h3 : C m ≤ Cs := Finset.le_sup' C hm
    have h4 : ρ m * t ≤ ρs * t := mul_le_mul_of_nonneg_right h2 (by positivity)
    linarith
  -- the eventual upper bound
  set K : ℝ := Real.log n + Cs * L + δ * L / 4 with hK
  have hevlog := eventually_log_le (c := δ * L / 4) (by positivity)
  have hev : ∀ᶠ t : ℕ in Filter.atTop,
      (S.sup' ⟨m0, hm0⟩ (fun m => (oddCount m t : ℝ) - oddCount n t)) / t ≤ -(δ / 2) := by
    filter_upwards [hevlog, Filter.eventually_ge_atTop ⌈4 * K / (δ * L)⌉₊,
      Filter.eventually_gt_atTop 0] with t hlog ht0 htpos
    have htr : (0 : ℝ) < t := by exact_mod_cast htpos
    have htK : 4 * K / (δ * L) ≤ t := le_trans (Nat.le_ceil _) (by exact_mod_cast ht0)
    have htK' : K ≤ δ * L * t / 4 := by
      rw [div_le_iff₀ (by positivity)] at htK
      linarith
    have hlb := log_bound hn hT t
    rw [div_le_iff₀ htr]
    refine Finset.sup'_le _ _ fun m hm => ?_
    have h1 := hbound m hm t
    -- q_x * L ≥ t * log 2 - log n - log (t+1)
    have hq : (t : ℝ) * Real.log 2 - Real.log n - Real.log (t + 1) ≤ oddCount n t * L := by
      linarith
    have hlog2 : Real.log 2 = γ * L := by rw [hγ]; field_simp
    have hρsγ : ρs = γ - δ := by rw [hδ]; ring
    have key : (oddCount n t : ℝ) * L ≥ (ρs * t + Cs + δ * t / 2) * L := by
      have : (ρs * t + Cs + δ * t / 2) * L = (γ * L) * t - δ * L * t / 2 + Cs * L := by
        rw [hρsγ]; ring
      rw [this]
      have : Real.log (t + 1) ≤ δ * L / 4 * ((t : ℝ) + 1) := hlog
      rw [hlog2] at hq
      nlinarith
    have key' : (oddCount n t : ℝ) ≥ ρs * t + Cs + δ * t / 2 :=
      le_of_mul_le_mul_right key hL
    nlinarith
  have hcob : Filter.IsCoboundedUnder (· ≤ ·) Filter.atTop
      (fun t : ℕ => (S.sup' ⟨m0, hm0⟩ (fun m => (oddCount m t : ℝ) - oddCount n t)) / t) := by
    refine Filter.isCoboundedUnder_le_of_le Filter.atTop (x := -1) fun t => ?_
    rcases Nat.eq_zero_or_pos t with rfl | htpos
    · simp
    · have htr : (0 : ℝ) < t := by exact_mod_cast htpos
      rw [le_div_iff₀ htr]
      refine le_trans ?_ (Finset.le_sup' _ hm0)
      have : (oddCount n t : ℝ) ≤ t := by exact_mod_cast oddCount_le n t
      have : (0 : ℝ) ≤ oddCount m0 t := by positivity
      linarith
  have := Filter.limsup_le_of_le hcob hev
  linarith

theorem claim_part1 : ∀ n m : ℕ, 1 ≤ n → 1 ≤ m →
    Filter.Tendsto (fun t => collatzT^[t] n) Filter.atTop Filter.atTop →
    0 ≤ Filter.limsup (fun t : ℕ => ((oddCount m t : ℝ) - oddCount n t) / t)
      Filter.atTop →
    Filter.Tendsto (fun t => collatzT^[t] m) Filter.atTop Filter.atTop := by
  intro n m hn hm hT hlim
  have hS : ({m} : Finset ℕ).Nonempty := Finset.singleton_nonempty m
  obtain ⟨m', hm', ht⟩ := finite_transfer hn hT {m} hS
    (fun m' hm' => by rw [Finset.mem_singleton.mp hm']; exact hm) (by
      have : (fun t : ℕ => (({m} : Finset ℕ).sup' hS
          (fun m => (oddCount m t : ℝ) - oddCount n t)) / t) =
          fun t : ℕ => ((oddCount m t : ℝ) - oddCount n t) / t := by
        funext t; rw [Finset.sup'_singleton]
      rw [this]; exact hlim)
  rw [Finset.mem_singleton.mp hm'] at ht
  exact ht

theorem claim : statement :=
  ⟨claim_part1, fun _ hn hT S hS hpos hlim => finite_transfer hn hT S hS hpos hlim⟩

end Collatz.L9383
