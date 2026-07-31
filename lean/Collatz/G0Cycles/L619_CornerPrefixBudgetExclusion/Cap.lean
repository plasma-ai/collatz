/-
Optional stage-1 stretch: instantiate the abstract tail minimum on an actual
shortcut-orbit suffix and assemble the safe rational `k <= 122` cap.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.CornerFloorCertificate
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.TailMinimum

namespace Collatz.CornerPrefixBudget

/-- Boolean rendering of one shortcut parity (`true` means odd). -/
def parityLetter (x i : ℕ) : Bool := decide (parityVec x i = 1)

/-- The next `n` shortcut parities beginning at time `k`. -/
def orbitTail (x k : ℕ) : ℕ → List Bool
  | 0 => []
  | n + 1 => parityLetter x k :: orbitTail x (k + 1) n

theorem orbitTail_length (x k n : ℕ) : (orbitTail x k n).length = n := by
  induction n generalizing k with
  | zero => simp [orbitTail]
  | succ n ih => simp [orbitTail, ih]

theorem oddSteps_le_time (x k : ℕ) : oddSteps x k ≤ k := by
  induction k with
  | zero => simp [oddSteps]
  | succ k ih =>
      rw [oddSteps_succ]
      have hp := parityVec_le_one x k
      omega

/-- The odd-count carried by `orbitTail` is exactly the increment of
`oddSteps` across its interval. -/
theorem oddSteps_add_eq_tailOddCount (x k n : ℕ) :
    oddSteps x (k + n) =
      oddSteps x k + tailOddCount (orbitTail x k n) := by
  induction n generalizing k with
  | zero => simp [orbitTail, tailOddCount]
  | succ n ih =>
      have hindex : k + (n + 1) = (k + 1) + n := by omega
      rw [hindex, ih]
      rcases parityVec_eq_zero_or_one x k with h | h
      · rw [oddSteps_succ, h]
        simp [orbitTail, parityLetter, h, tailOddCount]
      · rw [oddSteps_succ, h]
        simp [orbitTail, parityLetter, h, tailOddCount]
        omega

/-- Splitting the filed orbit sum at `k` produces exactly the abstract carry
of the actual Boolean suffix. -/
theorem prefixBudget_add_eq_tailBudget (x k n : ℕ) :
    prefixBudget x (k + n) =
      prefixBudget x k +
        tailBudget k (oddSteps x k) (orbitTail x k n) := by
  induction n generalizing k with
  | zero => simp [orbitTail, tailBudget]
  | succ n ih =>
      have hindex : k + (n + 1) = (k + 1) + n := by omega
      rw [hindex, ih]
      rcases parityVec_eq_zero_or_one x k with h | h
      · rw [prefixBudget_succ_of_even h, oddSteps_succ, h]
        simp [orbitTail, parityLetter, h, tailBudget]
        ring
      · rw [prefixBudget_succ_of_odd h, oddSteps_succ, h]
        simp [orbitTail, parityLetter, h, tailBudget]

/-- Counts of the actual suffix of a closing `(A,K)` orbit. -/
theorem corner_orbitTail_counts {x k : ℕ}
    (hk : k ≤ cornerA)
    (hcount : oddSteps x cornerA = cornerK) :
    tailOddCount (orbitTail x k (cornerA - k)) =
        cornerK - oddSteps x k ∧
      tailEvenCount (orbitTail x k (cornerA - k)) =
        cornerA - k - (cornerK - oddSteps x k) := by
  have hadd := oddSteps_add_eq_tailOddCount x k (cornerA - k)
  have hka : k + (cornerA - k) = cornerA := by omega
  rw [hka, hcount] at hadd
  have hf : oddSteps x k ≤ cornerK := by omega
  have hodd :
      tailOddCount (orbitTail x k (cornerA - k)) =
        cornerK - oddSteps x k := by omega
  have hlen := tail_length_eq_counts (orbitTail x k (cornerA - k))
  rw [orbitTail_length, hodd] at hlen
  constructor
  · exact hodd
  · omega

/-- A closing orbit's actual suffix has at least the exact sorted-tail carry,
so the prefix budget is bounded by total budget minus `R_min`. -/
theorem prefixBudget_le_closure_sub_tailMinimum {x k : ℕ}
    (hk : k ≤ cornerA)
    (hcount : oddSteps x cornerA = cornerK) :
    prefixBudget x k ≤ prefixBudget x cornerA -
      ((2 : ℚ) ^ cornerA -
        (2 : ℚ) ^ (k + cornerK - oddSteps x k)) /
          (3 : ℚ) ^ cornerK := by
  have hka : k + (cornerA - k) = cornerA := by omega
  have hsplit := prefixBudget_add_eq_tailBudget x k (cornerA - k)
  rw [hka] at hsplit
  have hraw := oddSteps_add_eq_tailOddCount x k (cornerA - k)
  rw [hka, hcount] at hraw
  have hf : oddSteps x k ≤ cornerK := by omega
  have hcounts := corner_orbitTail_counts (x := x) hk hcount
  have hlen := tail_length_eq_counts (orbitTail x k (cornerA - k))
  rw [orbitTail_length, hcounts.1] at hlen
  have hfit : k + (cornerK - oddSteps x k) ≤ cornerA := by omega
  have htail := corner_tail_minimum
    (orbitTail x k (cornerA - k)) hf hfit hcounts.1 hcounts.2
  linarith

/-- Algebraic form of `B_A - R_min` used on the filed row. -/
theorem closure_sub_tailMinimum_eq_envelope {x k f : ℕ} (hf : f ≤ k) :
    ((x : ℚ) + 1) * cornerDelta / (3 : ℚ) ^ cornerK -
        ((2 : ℚ) ^ cornerA - (2 : ℚ) ^ (k + cornerK - f)) /
          (3 : ℚ) ^ cornerK =
      (x : ℚ) / cornerThreshold - 1 +
        (2 : ℚ) ^ (k - f) * (2 / 3 : ℚ) ^ cornerK := by
  have hexp : k + cornerK - f = (k - f) + cornerK := by omega
  rw [cornerThreshold, cornerDelta, hexp, pow_add, div_pow]
  have hdelta :
      (2 : ℚ) ^ cornerA - (3 : ℚ) ^ cornerK ≠ 0 :=
    ne_of_gt cornerDelta_pos
  field_simp [hdelta]
  ring

/-- First inequality of L619(i), before the numerical cap. -/
theorem prefixBudget_le_corner_envelope {x k : ℕ}
    (hk : k ≤ cornerA)
    (hclose : (collatzT^[cornerA]) x = x)
    (hcount : oddSteps x cornerA = cornerK) :
    prefixBudget x k ≤
      (x : ℚ) / cornerThreshold - 1 +
        (2 : ℚ) ^ (k - oddSteps x k) *
          (2 / 3 : ℚ) ^ cornerK := by
  have hprefix := prefixBudget_le_closure_sub_tailMinimum
    (x := x) hk hcount
  rw [closure_budget_identity hclose hcount] at hprefix
  exact hprefix.trans_eq
    (closure_sub_tailMinimum_eq_envelope (oddSteps_le_time x k))

/-- The completion tail is far below the one-unit slack in the rational cap.
The huge exponent is never normalized: monotonicity reduces it to the fixed
592-step certificate, whose exact rational comparison is discharged by
`norm_num`. -/
theorem corner_decay_lt_inv_t0 {k f : ℕ} (hk : k ≤ 122) :
    (2 : ℚ) ^ (k - f) * (2 / 3 : ℚ) ^ cornerK <
      1 / (cornerT0 : ℚ) := by
  have hsub : k - f ≤ 122 := (Nat.sub_le k f).trans hk
  have htwo : (2 : ℚ) ^ (k - f) ≤ (2 : ℚ) ^ 122 :=
    pow_le_pow_right₀ (by norm_num) hsub
  have hK : 592 ≤ cornerK := by norm_num [cornerK]
  have hq : (2 / 3 : ℚ) ^ cornerK ≤ (2 / 3 : ℚ) ^ 592 :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) hK
  have hbase : (2 / 3 : ℚ) ^ 3 < (1 / 2 : ℚ) := by norm_num
  have hpow :
      ((2 / 3 : ℚ) ^ 3) ^ 197 < ((1 / 2 : ℚ)) ^ 197 :=
    pow_lt_pow_left₀ hbase (by positivity) (by norm_num)
  have h592 : (2 / 3 : ℚ) ^ 592 < (1 / 2 : ℚ) ^ 197 := by
    calc
      (2 / 3 : ℚ) ^ 592 =
          ((2 / 3 : ℚ) ^ 3) ^ 197 * (2 / 3 : ℚ) := by
        rw [show 592 = 3 * 197 + 1 by norm_num, pow_add, pow_mul, pow_one]
      _ ≤ ((2 / 3 : ℚ) ^ 3) ^ 197 :=
        mul_le_of_le_one_right (by positivity) (by norm_num)
      _ < (1 / 2 : ℚ) ^ 197 := hpow
  have hscaled :
      (2 : ℚ) ^ 122 * (2 / 3 : ℚ) ^ 592 <
        1 / (2 : ℚ) ^ 75 := by
    calc
      (2 : ℚ) ^ 122 * (2 / 3 : ℚ) ^ 592 <
          (2 : ℚ) ^ 122 * (1 / 2 : ℚ) ^ 197 :=
        mul_lt_mul_of_pos_left h592 (by positivity)
      _ = 1 / (2 : ℚ) ^ 75 := by
        rw [div_pow, one_pow,
          show 197 = 122 + 75 by norm_num, pow_add]
        field_simp
  have hinv : 1 / (2 : ℚ) ^ 75 < 1 / (cornerT0 : ℚ) := by
    apply one_div_lt_one_div_of_lt (by norm_num [cornerT0])
    norm_num [cornerT0]
  calc
    (2 : ℚ) ^ (k - f) * (2 / 3 : ℚ) ^ cornerK ≤
        (2 : ℚ) ^ 122 * (2 / 3 : ℚ) ^ 592 := by
      exact mul_le_mul htwo hq (by positivity) (by positivity)
    _ < 1 / (cornerT0 : ℚ) := hscaled.trans hinv

/-- The strict floor certificate and `x <= Xstar` bound the archimedean
part of the envelope by `D/t0`. -/
theorem corner_value_term_lt_D_div_t0 {x : ℕ} (hx : x ≤ cornerXstar) :
    (x : ℚ) / cornerThreshold - 1 <
      (cornerD : ℚ) / cornerT0 := by
  have ht0pos : (0 : ℚ) < cornerT0 := by norm_num [cornerT0]
  have hthresholdpos : (0 : ℚ) < cornerThreshold :=
    lt_trans ht0pos cornerT0_lt_threshold
  have hxq : (x : ℚ) ≤ cornerXstar := by exact_mod_cast hx
  have hnum :
      (x : ℚ) / cornerThreshold ≤
        (cornerXstar : ℚ) / cornerThreshold :=
    div_le_div_of_nonneg_right hxq hthresholdpos.le
  have hdenom :
      (cornerXstar : ℚ) / cornerThreshold <
        (cornerXstar : ℚ) / cornerT0 := by
    rw [div_lt_div_iff₀ hthresholdpos ht0pos]
    nlinarith [cornerT0_lt_threshold,
      (show (0 : ℚ) < cornerXstar by norm_num [cornerXstar])]
  have hD :
      (cornerD : ℚ) / cornerT0 =
        (cornerXstar : ℚ) / cornerT0 - 1 := by
    norm_num [cornerD, cornerXstar, cornerT0]
  linarith

theorem corner_envelope_lt_cap {x k : ℕ}
    (hx : x ≤ cornerXstar) (hk : k ≤ 122) :
    (x : ℚ) / cornerThreshold - 1 +
        (2 : ℚ) ^ (k - oddSteps x k) * (2 / 3 : ℚ) ^ cornerK <
      (cornerD + 1 : ℚ) / cornerT0 := by
  have hvalue := corner_value_term_lt_D_div_t0 hx
  have hdecay := corner_decay_lt_inv_t0 (f := oddSteps x k) hk
  have hcombine :
      (cornerD : ℚ) / cornerT0 + 1 / (cornerT0 : ℚ) =
        (cornerD + 1 : ℚ) / cornerT0 := by
    have ht0 : (cornerT0 : ℚ) ≠ 0 := by norm_num [cornerT0]
    field_simp [ht0]
  linarith

/-- The optional stage-1 cap, in the filed orbit-sum vocabulary.  The row's
lower bound `2 <= k`, oddness of `x`, and minimality are not used. -/
theorem prefixBudget_lt_corner_cap {x k : ℕ}
    (hx : x ≤ cornerXstar)
    (hk : k ≤ 122)
    (hclose : (collatzT^[cornerA]) x = x)
    (hcount : oddSteps x cornerA = cornerK) :
    prefixBudget x k < (cornerD + 1 : ℚ) / cornerT0 := by
  have hkA : k ≤ cornerA := by
    have h122 : 122 ≤ cornerA := by norm_num [cornerA]
    omega
  exact lt_of_le_of_lt
    (prefixBudget_le_corner_envelope hkA hclose hcount)
    (corner_envelope_lt_cap hx hk)

/-- Integer-state form of the cap.  This is strict `<`; the equality case is
deliberately not turned into an exclusion predicate. -/
theorem prefixState_integer_cap {x k : ℕ}
    (hx : x ≤ cornerXstar)
    (hk : k ≤ 122)
    (hclose : (collatzT^[cornerA]) x = x)
    (hcount : oddSteps x cornerA = cornerK) :
    (prefixState x k).2 * cornerT0 <
      (cornerD + 1) * 3 ^ (prefixState x k).1 := by
  have hcap := prefixBudget_lt_corner_cap hx hk hclose hcount
  rw [(prefixState_budget_spec x k).2] at hcap
  have hthree : (0 : ℚ) < (3 : ℚ) ^ (prefixState x k).1 := by positivity
  have ht0 : (0 : ℚ) < cornerT0 := by norm_num [cornerT0]
  have hcross := (div_lt_div_iff₀ hthree ht0).mp hcap
  exact_mod_cast hcross

/-- A strict kill predicate on a representative excludes every closing orbit
element sharing its prefix.  Minimality, oddness, and a lower-window bound are
not consumed. -/
theorem strict_prefix_predicate_excludes_corner_closure
    {representative y k : ℕ}
    (hsame : SamePrefix representative y k)
    (hy : y ≤ cornerXstar)
    (hk : k ≤ 122)
    (hclose : (collatzT^[cornerA]) y = y)
    (hcount : oddSteps y cornerA = cornerK)
    (hstrict :
      (cornerD + 1) * 3 ^ (prefixState representative k).1 <
        (prefixState representative k).2 * cornerT0) : False := by
  have hstate := prefixState_eq_of_samePrefix hsame
  have hcap := prefixState_integer_cap hy hk hclose hcount
  rw [← hstate] at hcap
  exact (Nat.not_lt_of_ge hstrict.le) hcap

end Collatz.CornerPrefixBudget
