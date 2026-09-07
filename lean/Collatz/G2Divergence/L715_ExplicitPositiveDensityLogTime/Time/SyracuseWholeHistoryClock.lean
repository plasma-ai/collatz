import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Time.LogTimeBridge

/-!
# L715 support: Time.SyracuseWholeHistoryClock

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/SyracuseWholeHistoryOrdinaryClock.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Endpoint-retaining ordinary clock for an actual whole Syracuse history

This is a conditional trajectory estimate, not an improved density theorem.
It retains the final odd state and one lower bound on ALL preterminal odd
states. Its intended consumer is the unchanged root-side full terminal path;
that physical lower bound and the cumulative depth budget must be supplied.
-/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section

/-- A positive odd Syracuse step grows by at most two, including every
intermediate state of a non-monotone physical history. -/
theorem syracuse_iterate_le_twoPow_mul (n M : ℕ) (hM : Odd M) :
    (Tao.syracuse^[n]) M ≤ 2 ^ n * M := by
  have hstep (x : ℕ) (hx : Odd x) : Tao.syracuse x ≤ 2 * x := by
    have hp : 2 ≤ 2 ^ Tao.syracuseExponent x := by
      simpa using Nat.pow_le_pow_right (by norm_num : 1 ≤ (2 : ℕ))
        (Tao.syracuseExponent_pos_of_odd hx)
    have hmul := Nat.mul_le_mul_right (Tao.syracuse x) hp
    rw [Tao.two_pow_syracuseExponent_mul_syracuse] at hmul
    have hpos := Odd.pos hx
    omega
  induction n generalizing M with
  | zero => simp
  | succ n ih =>
      rw [Function.iterate_succ_apply, pow_succ]
      calc
        _ ≤ 2 ^ n * Tao.syracuse M := ih _ (Tao.syracuse_odd M)
        _ ≤ 2 ^ n * (2 * M) := Nat.mul_le_mul_left _ (hstep M hM)
        _ = _ := by ring

/-- An endpoint lower bound and the literal total depth force a lower floor
at every earlier odd state; no monotonicity of the orbit is presumed. -/
theorem history_floor_of_terminal_bound
    (R n M : ℕ) (hM : Odd M)
    (hterminal : R * 2 ^ n ≤ (Tao.syracuse^[n]) M) :
    ∀ j ≤ n, R ≤ (Tao.syracuse^[j]) M := by
  intro j hj
  have htail := syracuse_iterate_le_twoPow_mul (n - j) ((Tao.syracuse^[j]) M)
    (Tao.syracuse_iterate_odd j M hM)
  rw [← Function.iterate_add_apply, Nat.sub_add_cancel hj] at htail
  have hpow := Nat.pow_le_pow_right (by norm_num : 1 ≤ (2 : ℕ)) (Nat.sub_le n j)
  have h := hterminal.trans (htail.trans
    (Nat.mul_le_mul_right ((Tao.syracuse^[j]) M) hpow))
  rw [Nat.mul_comm R] at h
  exact Nat.le_of_mul_le_mul_left h (by positivity)

/-- Telescope `3x+1 <= (3+1/R)x` along the actual valuation history, without
discarding the terminal factor or replacing its word by a reference law. -/
theorem twoPow_valuationWeight_mul_terminal_le_of_history_floor
    (R : ℕ) (hR : 0 < R) (n M : ℕ) (hM : Odd M)
    (hfloor : ∀ j < n, R ≤ (Tao.syracuse^[j]) M) :
    (2 : ℝ) ^ Tao.taoTupleWeight (Tao.syracuseValuationPNatList n M hM) *
        ((Tao.syracuse^[n]) M : ℝ) ≤
      (3 + 1 / (R : ℝ)) ^ n * (M : ℝ) := by
  induction n generalizing M with
  | zero => simp [Tao.syracuseValuationPNatList, Tao.taoTupleWeight]
  | succ n ih =>
      let a := Tao.syracuseExponent M
      let W := Tao.taoTupleWeight
        (Tao.syracuseValuationPNatList n (Tao.syracuse M) (Tao.syracuse_odd M))
      let r : ℝ := 3 + 1 / (R : ℝ)
      have hRreal : (0 : ℝ) < R := by exact_mod_cast hR
      have hr : 0 ≤ r := by dsimp [r]; positivity
      have htail := ih (Tao.syracuse M) (Tao.syracuse_odd M)
        (fun j hj => by
          simpa only [Function.iterate_succ_apply] using hfloor (j + 1) (by omega))
      have hRM : (R : ℝ) ≤ M := by exact_mod_cast hfloor 0 (by omega)
      have hdiv : 1 ≤ (M : ℝ) / R := (le_div_iff₀ hRreal).2 (by simpa using hRM)
      have hstep : 3 * (M : ℝ) + 1 ≤ r * M := by
        dsimp [r]
        rw [div_eq_mul_inv] at hdiv ⊢
        nlinarith only [hdiv]
      have hid : (2 : ℝ) ^ a * (Tao.syracuse M : ℝ) = 3 * (M : ℝ) + 1 := by
        exact_mod_cast Tao.two_pow_syracuseExponent_mul_syracuse M
      simp only [Tao.syracuseValuationPNatList, Tao.taoTupleWeight,
        Function.iterate_succ_apply]
      change (2 : ℝ) ^ (a + W) * ((Tao.syracuse^[n]) (Tao.syracuse M) : ℝ) ≤
        r ^ (n + 1) * M
      calc
        _ = (2 : ℝ) ^ a * ((2 : ℝ) ^ W *
            ((Tao.syracuse^[n]) (Tao.syracuse M) : ℝ)) := by rw [pow_add]; ring
        _ ≤ (2 : ℝ) ^ a * (r ^ n * (Tao.syracuse M : ℝ)) :=
          mul_le_mul_of_nonneg_left htail (by positivity)
        _ = r ^ n * (3 * (M : ℝ) + 1) := by rw [← hid]; ring
        _ ≤ r ^ n * (r * M) := mul_le_mul_of_nonneg_left hstep (pow_nonneg hr n)
        _ = _ := by rw [pow_succ]; ring

/-- Exact ordinary simulation time, with the whole-history floor and the
terminal logarithm retained. Multiplication by log2 avoids a rounded clock. -/
theorem rawTime_mul_logTwo_le_of_history_floor
    (R : ℕ) (hR : 0 < R) (n M : ℕ) (hM : Odd M)
    (hfloor : ∀ j < n, R ≤ (Tao.syracuse^[j]) M) :
    ((n + Tao.taoTupleWeight (Tao.syracuseValuationPNatList n M hM) : ℕ) : ℝ) *
        Real.log 2 ≤
      (n : ℝ) * (Real.log 2 + Real.log (3 + 1 / (R : ℝ))) +
        Real.log (M : ℝ) - Real.log ((Tao.syracuse^[n]) M : ℝ) := by
  have hRreal : (0 : ℝ) < R := by exact_mod_cast hR
  have hr : 0 < (3 + 1 / (R : ℝ)) := by positivity
  have hMreal : (0 : ℝ) < M := by exact_mod_cast Odd.pos hM
  have hend : (0 : ℝ) < (Tao.syracuse^[n]) M := by
    exact_mod_cast Odd.pos (Tao.syracuse_iterate_odd n M hM)
  have hlog := Real.log_le_log (mul_pos (pow_pos (by norm_num) _) hend)
    (twoPow_valuationWeight_mul_terminal_le_of_history_floor R hR n M hM hfloor)
  rw [Real.log_mul (pow_ne_zero _ (by norm_num)) hend.ne',
    Real.log_mul (pow_ne_zero _ hr.ne') hMreal.ne', Real.log_pow, Real.log_pow] at hlog
  push_cast
  nlinarith only [hlog]

end
end Collatz.L715.ND.PositiveDensity
