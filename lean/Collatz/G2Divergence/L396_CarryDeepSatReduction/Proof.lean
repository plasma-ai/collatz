/-
Collatz/G2Divergence/L396_CarryDeepSatReduction/Proof.lean -- proof of
claim L396.

Wiki claim: wiki/theory/g2_divergence/L396_carry_deep_sat_reduction (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The depth split is propositional logic: a depth assignment is unbounded
  on an orbit or bounded by some `D` (`depthSplit_proof`).
* Odd-point clock: the `p`-th odd point is reached at time
  `t_p = t_0 + e_p` (`oddPointTime_eq_add_exponent`), and exactly `p` odd
  steps precede it (`oddSteps_oddPointTime`, through the resident
  `nextOddIndex_eq_oddSteps`).
* Change of base: odd steps split over a base time (`oddSteps_add`), so a
  balanced arrival `3^p ≤ 2^{e_p}` past the base `s₀` is `s₀`-tame from
  `s₀` (`tame_of_balanced`); this is the card's "the base time is
  immaterial" at the single value `W = s₀`.
* `R_p > 1` eventually: the arrival times are injective, so a CARRY
  realization has only finitely many balanced indices, and
  `2^{e_p} < 3^p` for all large `p` (`eventually_unbalanced`).
* The count `e_p ≥ 2p - n1_p` (`two_mul_le_exponent_add_ascentCount`),
  from `v_j ≥ 1` and `v_j ≥ 2` off the ascent steps.
* The conclusion: `2p - n1_p ≤ e_p < p log2 3` gives
  `n1_p/p > 2 - log2 3` (`ramp_of_unbalanced`), whence the cofinal `≥` form
  (`rampDensity_proof`).
-/
import Collatz.G2Divergence.L396_CarryDeepSatReduction.Statement

namespace Collatz.L396

open scoped BigOperators

/-! ## The depth split -/

theorem depthSplit_proof : depthSplit := by
  intro depth
  have hsplit : ∀ n s₀ : ℕ, IsCarryRealization n s₀ →
      IsCarryDeep depth n s₀ ∨ ∃ D : ℕ, IsCarrySat depth D n s₀ := by
    intro n s₀ hc
    by_cases hdeep : ∀ D : ℕ, ∃ k : ℕ, D < depth n k
    · exact Or.inl ⟨hc, hdeep⟩
    · obtain ⟨D, hD⟩ := not_forall.mp hdeep
      exact Or.inr ⟨D, hc, fun k => not_lt.mp fun hk => hD ⟨k, hk⟩⟩
  refine ⟨hsplit, ?_⟩
  rintro hdeep hsat ⟨n, s₀, hc⟩
  rcases hsplit n s₀ hc with hd | ⟨D, hs⟩
  · exact hdeep ⟨n, s₀, hd⟩
  · exact hsat D ⟨n, s₀, hs⟩

/-! ## The odd-point clock -/

/-- Odd steps split over a base time `a`. -/
theorem oddSteps_add (n a N : ℕ) :
    oddSteps n (a + N) = oddSteps n a + oddSteps (collatzT^[a] n) N := by
  rw [oddSteps, oddSteps, oddSteps, Finset.sum_range_add]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [parityVec]
  rw [← Function.iterate_add_apply, Nat.add_comm i a]

/-- The `p`-th odd point is reached at time `t_0 + e_p`. -/
theorem oddPointTime_eq_add_exponent (n p : ℕ) :
    oddPointTime n p = oddPointTime n 0 + divcloseExponent n p := by
  induction p with
  | zero => simp
  | succ p ih =>
      rw [oddPointTime_succ, ih, divcloseExponent_succ]
      omega

/-- Exactly `p` odd steps precede the `p`-th odd point. -/
theorem oddSteps_oddPointTime {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    oddSteps n (oddPointTime n p) = p := by
  rw [← nextOddIndex_eq_oddSteps hn]
  refine le_antisymm (Nat.find_min' (exists_oddPointTime_ge hn _) le_rfl) ?_
  by_contra hlt
  have h1 := (oddPointTime_strictMono hn) (not_le.mp hlt)
  have h2 := le_oddPointTime_nextOddIndex hn (oddPointTime n p)
  omega

/-! ## Change of base -/

/-- A balanced arrival `3^p ≤ 2^{e_p}` after the base time `s₀` is
`s₀`-tame from `s₀`. -/
theorem tame_of_balanced {n : ℕ} (hn : 1 ≤ n) {s₀ p : ℕ}
    (hs : s₀ < oddPointTime n p)
    (hbal : 3 ^ p ≤ 2 ^ divcloseExponent n p) :
    TClockTame (collatzT^[s₀] n) s₀ (oddPointTime n p - s₀) := by
  have hsplit := oddSteps_add n s₀ (oddPointTime n p - s₀)
  rw [Nat.add_sub_cancel' hs.le, oddSteps_oddPointTime hn] at hsplit
  have hO : oddSteps (collatzT^[s₀] n) (oddPointTime n p - s₀) ≤ p := by
    omega
  have he : divcloseExponent n p ≤ oddPointTime n p - s₀ + s₀ := by
    rw [Nat.sub_add_cancel hs.le, oddPointTime_eq_add_exponent n p]
    omega
  unfold TClockTame
  calc 3 ^ oddSteps (collatzT^[s₀] n) (oddPointTime n p - s₀)
      ≤ 3 ^ p := Nat.pow_le_pow_right (by norm_num) hO
    _ ≤ 2 ^ divcloseExponent n p := hbal
    _ ≤ 2 ^ (oddPointTime n p - s₀ + s₀) := Nat.pow_le_pow_right (by norm_num) he

/-! ## `R_p > 1` eventually -/

/-- On a CARRY realization, `2^{e_p} < 3^p` for all large `p`. -/
theorem eventually_unbalanced {n s₀ : ℕ} (hc : IsCarryRealization n s₀) :
    ∃ p₀ : ℕ, ∀ p : ℕ, p₀ ≤ p → 2 ^ divcloseExponent n p < 3 ^ p := by
  obtain ⟨hn, _, hfin⟩ := hc
  have hpre := (hfin s₀).preimage
    ((oddPointTime_strictMono hn).injective.injOn (s := oddPointTime n ⁻¹' _))
  obtain ⟨M, hM⟩ := hpre.bddAbove
  refine ⟨max (M + 1) (s₀ + 1), fun p hp => ?_⟩
  have hps : s₀ < oddPointTime n p := by
    have : p ≤ oddPointTime n p := (oddPointTime_strictMono hn).id_le p
    omega
  by_contra hlt
  have hbal := not_lt.mp hlt
  have hmem : p ∈ oddPointTime n ⁻¹'
      {k : ℕ | s₀ < k ∧ TClockTame (collatzT^[s₀] n) s₀ (k - s₀)} :=
    ⟨hps, tame_of_balanced hn hps hbal⟩
  have := hM hmem
  omega

/-! ## The count -/

/-- `e_p ≥ 2p - n1_p`, in subtraction-free form. -/
theorem two_mul_le_exponent_add_ascentCount {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    2 * p ≤ divcloseExponent n p + ascentCount n p := by
  induction p with
  | zero => simp
  | succ p ih =>
      have hcount : ascentCount n (p + 1) =
          ascentCount n p + if oddPointValuation n p = 1 then 1 else 0 := by
        simp only [ascentCount, Finset.card_filter, Finset.sum_range_succ]
      have hv := oddPointValuation_pos hn p
      rw [hcount, divcloseExponent_succ]
      split_ifs with h <;> omega

/-! ## The conclusion -/

/-- `2p - n1_p ≤ e_p` and `2^{e_p} < 3^p` give `n1_p/p > 2 - log2 3`. -/
theorem ramp_of_unbalanced {p e a : ℕ} (hp : 1 ≤ p) (hcount : 2 * p ≤ e + a)
    (hlt : 2 ^ e < 3 ^ p) :
    2 - Real.logb 2 3 < (a : ℝ) / p := by
  have hreal : (2 : ℝ) ^ e < (3 : ℝ) ^ p := by exact_mod_cast hlt
  have hlog : (e : ℝ) * Real.log 2 < (p : ℝ) * Real.log 3 := by
    have := Real.log_lt_log (by positivity) hreal
    rwa [Real.log_pow, Real.log_pow] at this
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have he : (e : ℝ) < (p : ℝ) * Real.logb 2 3 := by
    rw [Real.logb, mul_div_assoc', lt_div_iff₀ hlog2]
    exact hlog
  have hcount' : 2 * (p : ℝ) ≤ e + a := by exact_mod_cast hcount
  have hp' : (0 : ℝ) < p := by exact_mod_cast hp
  rw [lt_div_iff₀ hp']
  nlinarith

theorem rampDensity_proof : rampDensity := by
  intro n s₀ hc
  obtain ⟨p₀, hp₀⟩ := eventually_unbalanced hc
  have hn : 1 ≤ n := hc.1
  have hev : ∀ p : ℕ, max p₀ 1 ≤ p →
      2 - Real.logb 2 3 < (ascentCount n p : ℝ) / p := fun p hp =>
    ramp_of_unbalanced (le_of_max_le_right hp)
      (two_mul_le_exponent_add_ascentCount hn p) (hp₀ p (le_of_max_le_left hp))
  refine ⟨⟨max p₀ 1, hev⟩, fun P => ?_⟩
  exact ⟨max P (max p₀ 1), le_max_left _ _, (hev _ (le_max_right _ _)).le⟩

/-- **L396.** The depth split and (F1) ramp density. -/
theorem claim : statement :=
  ⟨depthSplit_proof, rampDensity_proof⟩

end Collatz.L396
