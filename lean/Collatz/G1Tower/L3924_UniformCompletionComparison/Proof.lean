/-
Collatz/G1Tower/L3924_UniformCompletionComparison/Proof.lean -- proof of claim L3924.

Wiki claim: wiki/theory/g1_tower/L3924_uniform_completion_comparison (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* One-step laws: an odd input multiplies the normalized value
  `rr x L = x_L * 2^L / 3^S` by `1 + 1/(3 x_L)`, an even input leaves it
  unchanged (`rr_succ`), and `oddInputs` and `prefixCarry` grow by the same
  indicator (`oddInputs_succ`, `prefixCarry_succ`).
* Path comparison: `rr` is nondecreasing, so `x_0 <= rr x L`
  (`le_rr`); the logarithmic carry of L6000 gives `rr x L <= C_M * x_0`
  (`rr_le`), which rearranges to `u/v <= P <= C_M * u/v`.
* A divergent orbit has distinct points (`distinct_of_tendsto`), so the path
  comparison applies to every prefix; the nondecreasing, bounded sequence `rr`
  converges, `2^t/3^s_t` tends to zero, and the shifted completion term is
  nondecreasing from `u + 1`, which gives the existence and both bounds of the
  completion.
-/
import Collatz.G1Tower.L3924_UniformCompletionComparison.Statement
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Proof

namespace Collatz.L3924

open Finset Filter

/-- The normalized value `x_L * 2^L / 3^S`, `S` the number of odd inputs. -/
noncomputable def rr (x : ℕ → ℕ) (L : ℕ) : ℝ :=
  (x L : ℝ) * 2 ^ L / 3 ^ oddInputs L x

theorem oddInputs_succ (x : ℕ → ℕ) (L : ℕ) :
    oddInputs (L + 1) x = oddInputs L x + if x L % 2 = 1 then 1 else 0 := by
  unfold oddInputs
  rw [range_add_one, filter_insert]
  split_ifs with h
  · rw [card_insert_of_notMem (by simp)]
  · simp

theorem prefixCarry_succ (x : ℕ → ℕ) (L : ℕ) :
    L6000.prefixCarry (L + 1) x = L6000.prefixCarry L x +
      if x L % 2 = 1 then Real.log (1 + 1 / (3 * (x L : ℝ))) else 0 := by
  unfold L6000.prefixCarry
  rw [range_add_one, filter_insert]
  split_ifs with h
  · rw [sum_insert (by simp), add_comm]
  · simp

theorem rr_succ {x : ℕ → ℕ} {L : ℕ} (hpos : 0 < x L) (hstep : x (L + 1) = collatzT (x L)) :
    rr x (L + 1) = rr x L * if x L % 2 = 1 then 1 + 1 / (3 * (x L : ℝ)) else 1 := by
  have hx : (0 : ℝ) < x L := by exact_mod_cast hpos
  unfold rr
  rw [oddInputs_succ]
  by_cases h : x L % 2 = 1
  · have hT : 2 * x (L + 1) = 3 * x L + 1 := by
      rw [hstep, collatzT_of_odd h]; omega
    have hTr : (2 : ℝ) * x (L + 1) = 3 * x L + 1 := by exact_mod_cast hT
    simp only [h, ↓reduceIte, pow_succ]
    field_simp
    nlinarith [hTr]
  · have h0 : x L % 2 = 0 := by omega
    have hT : 2 * x (L + 1) = x L := by
      rw [hstep, collatzT_of_even h0]; omega
    have hTr : (2 : ℝ) * x (L + 1) = x L := by exact_mod_cast hT
    simp only [h, ↓reduceIte, pow_succ, add_zero]
    field_simp
    nlinarith [hTr]

theorem rr_nonneg {x : ℕ → ℕ} (L : ℕ) : 0 ≤ rr x L := by
  unfold rr; positivity

theorem rr_le_succ {x : ℕ → ℕ} {L : ℕ} (hpos : 0 < x L) (hstep : x (L + 1) = collatzT (x L)) :
    rr x L ≤ rr x (L + 1) := by
  rw [rr_succ hpos hstep]
  have hx : (0 : ℝ) < x L := by exact_mod_cast hpos
  have := rr_nonneg (x := x) L
  split_ifs
  · have : (0 : ℝ) ≤ 1 / (3 * (x L : ℝ)) := by positivity
    nlinarith
  · simp

theorem le_rr {x : ℕ → ℕ} {L : ℕ} (hpos : ∀ i < L, 0 < x i)
    (hstep : ∀ i < L, x (i + 1) = collatzT (x i)) : (x 0 : ℝ) ≤ rr x L := by
  induction L with
  | zero => simp [rr, oddInputs]
  | succ L ih =>
    exact (ih (fun i hi => hpos i (by omega)) (fun i hi => hstep i (by omega))).trans
      (rr_le_succ (hpos L (by omega)) (hstep L (by omega)))

theorem rr_le {x : ℕ → ℕ} {L : ℕ} (hpos : ∀ i < L, 0 < x i)
    (hstep : ∀ i < L, x (i + 1) = collatzT (x i)) :
    rr x L ≤ x 0 * Real.exp (L6000.prefixCarry L x) := by
  induction L with
  | zero => simp [rr, oddInputs, L6000.prefixCarry]
  | succ L ih =>
    have ih := ih (fun i hi => hpos i (by omega)) (fun i hi => hstep i (by omega))
    have hp := hpos L (by omega)
    have hx : (0 : ℝ) < x L := by exact_mod_cast hp
    rw [rr_succ hp (hstep L (by omega)), prefixCarry_succ]
    split_ifs
    · have hz : (0 : ℝ) < 1 + 1 / (3 * (x L : ℝ)) := by positivity
      rw [Real.exp_add, Real.exp_log hz]
      calc rr x L * (1 + 1 / (3 * (x L : ℝ)))
          ≤ (x 0 * Real.exp (L6000.prefixCarry L x)) * (1 + 1 / (3 * (x L : ℝ))) := by gcongr
        _ = _ := by ring
    · simpa using ih

theorem pathComparison_holds : pathComparison := by
  intro L x hx M hM hxM
  have hpos : ∀ i < L, 0 < x i := fun i hi => hx.1 i hi.le
  have hstep := hx.2.2
  have hL : (0 : ℝ) < x L := by exact_mod_cast hx.1 L le_rfl
  have hlow := le_rr hpos hstep
  have hup := rr_le hpos hstep
  have hcarry := L6000.carry hx hM hxM
  have hrr : rr x L = x L * ((2 : ℝ) ^ L / 3 ^ oddInputs L x) := by
    unfold rr; ring
  constructor
  · rw [div_le_iff₀ hL]
    linarith [mul_comm (x L : ℝ) ((2 : ℝ) ^ L / 3 ^ oddInputs L x)]
  · rw [le_div_iff₀ hL]
    have : (x 0 : ℝ) * Real.exp (L6000.prefixCarry L x) ≤ x 0 * completionConst M := by
      gcongr
      exact Real.exp_le_exp.mpr hcarry
    nlinarith [mul_comm (x L : ℝ) ((2 : ℝ) ^ L / 3 ^ oddInputs L x)]

/-! The completion -/

theorem distinct_of_tendsto {u : ℕ}
    (hdiv : Tendsto (fun t => collatzT^[t] u) atTop atTop) {i j : ℕ}
    (hij : collatzT^[i] u = collatzT^[j] u) : i = j := by
  by_contra hne
  wlog hlt : i < j generalizing i j
  · exact this hij.symm (Ne.symm hne) (by omega)
  obtain ⟨p, rfl⟩ : ∃ p, j = i + p := ⟨j - i, by omega⟩
  have hp : 0 < p := by omega
  have hfin : ∀ k, ∃ m < i + p, collatzT^[k] u = collatzT^[m] u := by
    intro k
    induction k using Nat.strong_induction_on with
    | _ k ih =>
      by_cases hk : k < i + p
      · exact ⟨k, hk, rfl⟩
      · obtain ⟨m, hm, hm'⟩ := ih (k - p) (by omega)
        refine ⟨m, hm, ?_⟩
        rw [← hm']
        have e1 : collatzT^[k] u = collatzT^[k - (i + p)] (collatzT^[i + p] u) := by
          rw [← Function.iterate_add_apply]; congr 1; omega
        have e2 : collatzT^[k - p] u = collatzT^[k - (i + p)] (collatzT^[i] u) := by
          rw [← Function.iterate_add_apply]; congr 1; omega
        rw [e1, e2, ← hij]
  obtain ⟨N, hN⟩ := tendsto_atTop_atTop.mp hdiv
    (((range (i + p)).sup fun m => collatzT^[m] u) + 1)
  obtain ⟨m, hm, hm'⟩ := hfin N
  have := hN N le_rfl
  have hle : collatzT^[m] u ≤ (range (i + p)).sup fun m => collatzT^[m] u :=
    le_sup (f := fun m => collatzT^[m] u) (mem_range.mpr hm)
  omega

theorem completionTerm_eq (u t : ℕ) :
    completionTerm u t = ((collatzT^[t] u : ℕ) + 1 : ℝ) * 2 ^ t /
      3 ^ oddInputs t (fun i => collatzT^[i] u) := by
  unfold completionTerm
  rw [div_div_eq_mul_div]

theorem completionTerm_le_succ (u t : ℕ) : completionTerm u t ≤ completionTerm u (t + 1) := by
  set x : ℕ → ℕ := fun i => collatzT^[i] u with hx
  have hstep : x (t + 1) = collatzT (x t) := Function.iterate_succ_apply' _ _ _
  rw [completionTerm_eq, completionTerm_eq]
  show ((x t : ℕ) + 1 : ℝ) * 2 ^ t / 3 ^ oddInputs t x ≤
    ((x (t + 1) : ℕ) + 1 : ℝ) * 2 ^ (t + 1) / 3 ^ oddInputs (t + 1) x
  rw [oddInputs_succ]
  have ha : (0 : ℝ) < 2 ^ t := by positivity
  have hb : (0 : ℝ) < 3 ^ oddInputs t x := by positivity
  by_cases h : x t % 2 = 1
  · have hT : 2 * x (t + 1) = 3 * x t + 1 := by
      rw [hstep, collatzT_of_odd h]; omega
    have hTr : (2 : ℝ) * x (t + 1) = 3 * x t + 1 := by exact_mod_cast hT
    simp only [h, ↓reduceIte, pow_succ]
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have : (x t : ℝ) + 1 = ((x (t + 1) : ℝ) + 1) * 2 / 3 := by linarith
    nlinarith [mul_pos ha hb]
  · have h0 : x t % 2 = 0 := by omega
    have hT : 2 * x (t + 1) = x t := by
      rw [hstep, collatzT_of_even h0]; omega
    have hTr : (2 : ℝ) * x (t + 1) = x t := by exact_mod_cast hT
    simp only [h, ↓reduceIte, pow_succ, add_zero]
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [mul_pos ha hb]

theorem completionComparison_holds : completionComparison := by
  intro u M hM hge hdiv
  set x : ℕ → ℕ := fun i => collatzT^[i] u with hx
  have hstep : ∀ i, x (i + 1) = collatzT (x i) := fun i => Function.iterate_succ_apply' _ _ _
  have hpos : ∀ i, 0 < x i := fun i => by
    have : (1 : ℝ) ≤ x i := hM.trans (hge i)
    exact_mod_cast this
  have hdist : ∀ L, L6000.IsDistinctPrefix L x := fun L =>
    ⟨fun i _ => hpos i, fun i _ j _ h => distinct_of_tendsto hdiv h, fun i _ => hstep i⟩
  have hup : ∀ t, rr x t ≤ completionConst M * u := fun t => by
    have h1 := rr_le (x := x) (L := t) (fun i _ => hpos i) (fun i _ => hstep i)
    have h2 := L6000.carry (hdist t) hM (fun i _ => hge i)
    have h3 : Real.exp (L6000.prefixCarry t x) ≤ completionConst M :=
      Real.exp_le_exp.mpr h2
    have h4 : (x 0 : ℝ) = u := rfl
    calc rr x t ≤ x 0 * Real.exp (L6000.prefixCarry t x) := h1
      _ ≤ x 0 * completionConst M := by gcongr
      _ = completionConst M * u := by rw [h4, mul_comm]
  have hlow : ∀ t, (u : ℝ) ≤ rr x t := fun t =>
    le_rr (x := x) (L := t) (fun i _ => hpos i) (fun i _ => hstep i)
  have hmono : Monotone (rr x) :=
    monotone_nat_of_le_succ fun t => rr_le_succ (hpos t) (hstep t)
  have hbdd : BddAbove (Set.range (rr x)) := ⟨_, by rintro _ ⟨t, rfl⟩; exact hup t⟩
  have hR : Tendsto (rr x) atTop (nhds (⨆ t, rr x t)) := tendsto_atTop_ciSup hmono hbdd
  have hy : Tendsto (fun t => (x t : ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.comp hdiv
  have hzero : Tendsto (fun t => (2 : ℝ) ^ t / 3 ^ oddInputs t x) atTop (nhds 0) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds
      (tendsto_const_nhds.div_atTop hy : Tendsto (fun t => completionConst M * u / (x t : ℝ))
        atTop (nhds 0)) (fun t => by positivity) (fun t => ?_)
    have hy0 : (0 : ℝ) < x t := by exact_mod_cast hpos t
    rw [le_div_iff₀ hy0]
    have := hup t
    unfold rr at this
    calc (2 : ℝ) ^ t / 3 ^ oddInputs t x * x t = x t * 2 ^ t / 3 ^ oddInputs t x := by ring
      _ ≤ _ := this
  have hct : ∀ t, completionTerm u t = rr x t + (2 : ℝ) ^ t / 3 ^ oddInputs t x := fun t => by
    rw [completionTerm_eq]
    unfold rr
    show ((x t : ℕ) + 1 : ℝ) * 2 ^ t / 3 ^ oddInputs t x = _
    ring
  have hlim : Tendsto (completionTerm u) atTop (nhds (⨆ t, rr x t)) := by
    have := hR.add hzero
    rw [add_zero] at this
    exact this.congr fun t => (hct t).symm
  refine ⟨⨆ t, rr x t, hlim, ?_, ciSup_le hup⟩
  have hmono' : Monotone (completionTerm u) := monotone_nat_of_le_succ (completionTerm_le_succ u)
  have h0 : completionTerm u 0 = (u : ℝ) + 1 := by
    rw [completionTerm_eq]; simp [oddInputs]
  exact h0 ▸ ge_of_tendsto' hlim fun t => h0 ▸ hmono' (Nat.zero_le t)

theorem claim : statement :=
  ⟨pathComparison_holds, completionComparison_holds⟩

end Collatz.L3924
