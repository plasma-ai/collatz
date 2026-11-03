/-
Collatz/SpinePotential/L609_LifetimeOccupancyDensity/Closure.lean --
claim L609, the four-piece closure computations of N24 and N24.1 (the
base periods, the period growth law, the least pushed thresholds, the
exponent pairs).

The closure is checked by kernel evaluation over each base `K2` up to one
50-period past the freeze point (the first `k` with `K2 ≤ k'`, from which
the static tiers are constant and the induction tier is live); past it the
period growth law carries the step from `k` to `k + 50`, since the budget
grows by `(r lam)^50` and every piece by at most as much. Leastness
exhibits a failing step in each candidate period: the static dip tier at
`k = K` for `497/500`, the no-dip residue term at `k = K` or `K + 1` for
`993/1000`.
-/
import Collatz.SpinePotential.L609_LifetimeOccupancyDensity.Statement

namespace Collatz.L609

open Filter

/-- The closure computations N24 and N24.1 consume: the closure holds at
every step from each base onward, the pushed bases are least, and the
exponent pairs. -/
def closureFacts : Prop :=
  (∀ k : ℕ, 4078 ≤ k → closureStep (199 / 200) 4078 k) ∧
  (∀ k : ℕ, 4088 ≤ k → closureStep (497 / 500) 4088 k) ∧
  (∀ K : ℕ, 4000 < K → K < 4088 → ¬ periodCloses (497 / 500) K) ∧
  (∀ k : ℕ, 5209 ≤ k → closureStep (993 / 1000) 5209 k) ∧
  (∀ K : ℕ, 4000 < K → K < 5209 → ¬ periodCloses (993 / 1000) K) ∧
  (200 : ℕ) ^ 80 * 2 < 3 * 199 ^ 80 ∧ 3 * (199 : ℕ) ^ 81 < 2 * 200 ^ 81 ∧
  2 * (500 : ℕ) ^ 68 > 3 * 497 ^ 68 ∧ 2 * (500 : ℕ) ^ 67 < 3 * 497 ^ 67 ∧
  2 * (1000 : ℕ) ^ 58 > 3 * 993 ^ 58 ∧ 2 * (1000 : ℕ) ^ 57 < 3 * 993 ^ 57

/-! ### The period growth law -/

/-- Over 50 steps the class cover gains exactly 49. -/
private theorem closure_classCover_add50 (k : ℕ) : classCover (k + 50) = classCover k + 49 := by
  unfold classCover; omega

/-- **The period growth law.** Past the freeze point (`K2 ≤ k'`, so the static tiers are
constant and the induction tier is live), one closure step at `k` gives the step at `k + 50`:
the budget grows by `(r lam)^50` and each piece by at most as much. -/
private theorem closureStep_add50 {lam : ℚ} (h0 : 0 < lam) (hrl : 81 / 80 ≤ 3 / 2 * lam)
    (hp1 : (197 / 200 : ℚ) ^ 25 ≤ lam ^ 50) (hp2 : (197 / 100 : ℚ) ^ 25 ≤ (3 / 2 * lam) ^ 50)
    {K2 k : ℕ} (hK2 : 4001 ≤ K2) (hk : 4000 ≤ k) (hkp : K2 ≤ classCover k)
    (h : closureStep lam K2 k) : closureStep lam K2 (k + 50) := by
  have hs : (k + 50 + 1) / 2 = (k + 1) / 2 + 25 := by omega
  have hk1 : k + 50 - 1 = (k - 1) + 50 := by omega
  have hm1 : min 4000 (classCover k + 1) = 4000 := by omega
  have hm1' : min 4000 (classCover k + 49 + 1) = 4000 := by omega
  have hm2 : min (classCover k) (K2 - 1) = K2 - 1 := by omega
  have hm2' : min (classCover k + 49) (K2 - 1) = K2 - 1 := by omega
  have hb : 4000 ≤ K2 - 1 := by omega
  have hc : K2 ≤ classCover k + 49 := by omega
  simp only [closureStep, closure_classCover_add50, hs, hk1, hm1, hm1', hm2, hm2',
    hb, hkp, hc, ite_true] at h ⊢
  obtain ⟨h1, h2, h3, h4⟩ := h
  -- the common budget factor and its positivity
  have hL : 0 < lam ^ k := pow_pos h0 k
  have hX : (0 : ℚ) < (3 / 2) ^ (k - 1) := by positivity
  have hB : 0 < (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k := by positivity
  have hrl1 : 1 < 3 / 2 * lam := by linarith
  have hgrow : (3 / 2 : ℚ) ^ (k - 1 + 50) / 2 * lam ^ (k + 50) =
      (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k * (3 / 2 * lam) ^ 50 := by
    rw [pow_add, pow_add, mul_pow]; ring
  rw [hgrow]
  have hR : (0 : ℚ) < (3 / 2 * lam) ^ 50 := by positivity
  have hkq : (4000 : ℚ) ≤ k := by exact_mod_cast hk
  have hk50 : ((k + 50 : ℕ) : ℚ) ≤ k * (3 / 2 * lam) := by push_cast; nlinarith
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- piece 1: grows by `r^50 (197/200)^25 ≤ (r lam)^50`
    calc 4 * (2 * (3 / 2 : ℚ) ^ (k - 1 + 50) * (197 / 200) ^ ((k + 1) / 2 + 25))
        = 4 * (2 * (3 / 2 : ℚ) ^ (k - 1) * (197 / 200) ^ ((k + 1) / 2)) *
          ((3 / 2) ^ 50 * (197 / 200) ^ 25) := by rw [pow_add, pow_add]; ring
      _ < (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k * ((3 / 2) ^ 50 * (197 / 200) ^ 25) :=
          mul_lt_mul_of_pos_right h1 (by positivity)
      _ ≤ (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k * ((3 / 2) ^ 50 * lam ^ 50) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hp1 (by positivity)) hB.le
      _ = (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k * (3 / 2 * lam) ^ 50 := by rw [mul_pow]
  · -- piece 2: grows by `(197/100)^25 ≤ (r lam)^50`
    calc 4 * (197 / 100 : ℚ) ^ ((k + 1) / 2 + 25)
        = 4 * (197 / 100 : ℚ) ^ ((k + 1) / 2) * (197 / 100) ^ 25 := by rw [pow_add]; ring
      _ < (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k * (197 / 100) ^ 25 :=
          mul_lt_mul_of_pos_right h2 (by positivity)
      _ ≤ (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k * (3 / 2 * lam) ^ 50 :=
          mul_le_mul_of_nonneg_left hp2 hB.le
  · -- piece 3: the frozen static tiers grow by `(k+50)/k ≤ r lam ≤ (r lam)^50`
    generalize ((afsClassStart 4000 : ℚ) - 1 +
      ((afsClassStart (K2 - 1 + 1) : ℚ) - afsClassStart 4000) / 4000 ^ 2) = M at h3 ⊢
    rcases le_or_gt M 0 with hM | hM
    · have : 4 * (((k + 50 : ℕ) : ℚ) * M) ≤ 0 := by
        have : (0 : ℚ) ≤ ((k + 50 : ℕ) : ℚ) := by positivity
        nlinarith
      linarith [mul_pos hB hR]
    · have hrl50 : 3 / 2 * lam ≤ (3 / 2 * lam) ^ 50 :=
        le_self_pow₀ hrl1.le (by norm_num)
      calc 4 * (((k + 50 : ℕ) : ℚ) * M) ≤ 4 * ((k * (3 / 2 * lam)) * M) := by gcongr
        _ = 4 * ((k : ℚ) * M) * (3 / 2 * lam) := by ring
        _ < (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k * (3 / 2 * lam) :=
            mul_lt_mul_of_pos_right h3 (by positivity)
        _ ≤ (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k * (3 / 2 * lam) ^ 50 :=
            mul_le_mul_of_nonneg_left hrl50 hB.le
  · -- piece 4: the induction tier grows by `(k+50)/k (r lam)^49 ≤ (r lam)^50`
    have hg : 0 < 4 / 3 * (3 / 2 * lam / (3 / 2 * lam - 1)) * (3 / 2 * lam) ^ classCover k := by
      have : 0 < 3 / 2 * lam - 1 := by linarith
      positivity
    generalize 4 / 3 * (3 / 2 * lam / (3 / 2 * lam - 1)) = g at hg h4 ⊢
    calc 4 * (((k + 50 : ℕ) : ℚ) * (g * (3 / 2 * lam) ^ (classCover k + 49)))
        = 4 * (((k + 50 : ℕ) : ℚ) * (g * (3 / 2 * lam) ^ classCover k)) *
          (3 / 2 * lam) ^ 49 := by rw [pow_add]; ring
      _ ≤ 4 * ((k * (3 / 2 * lam)) * (g * (3 / 2 * lam) ^ classCover k)) *
          (3 / 2 * lam) ^ 49 := by gcongr
      _ = 4 * ((k : ℚ) * (g * (3 / 2 * lam) ^ classCover k)) * (3 / 2 * lam) ^ 50 := by ring
      _ < (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k * (3 / 2 * lam) ^ 50 :=
          mul_lt_mul_of_pos_right h4 hR

/-- From the closure over `[K2, K2 + N)` and the freeze point (every `k` with
`K2 + N ≤ k + 50` has `K2 ≤ k'`), the closure holds at every `k ≥ K2`. -/
private theorem closureStep_of_base {lam : ℚ} (h0 : 0 < lam) (hrl : 81 / 80 ≤ 3 / 2 * lam)
    (hp1 : (197 / 200 : ℚ) ^ 25 ≤ lam ^ 50) (hp2 : (197 / 100 : ℚ) ^ 25 ≤ (3 / 2 * lam) ^ 50)
    {K2 N : ℕ} (hK2 : 4001 ≤ K2) (hN : 50 ≤ N) (hbase : ∀ i < N, closureStep lam K2 (K2 + i))
    (hfreeze : ∀ k : ℕ, K2 + N ≤ k + 50 → K2 ≤ classCover k) :
    ∀ k : ℕ, K2 ≤ k → closureStep lam K2 k := by
  intro k hk
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    by_cases hkN : k < K2 + N
    · have h := hbase (k - K2) (by omega)
      rwa [show K2 + (k - K2) = k by omega] at h
    · obtain ⟨j, rfl⟩ : ∃ j, k = j + 50 := ⟨k - 50, by omega⟩
      exact closureStep_add50 h0 hrl hp1 hp2 hK2 (by omega) (hfreeze j (by omega))
        (ih j (by omega) (by omega))

/-! ### The base periods, by kernel evaluation -/

private instance closureStep_decidable (lam : ℚ) (K2 k : ℕ) :
    Decidable (closureStep lam K2 k) := by
  unfold closureStep; infer_instance

/-- `lambda = 199/200`: the closure over `[4078, 4208)`, one period past the
freeze point `4158`. -/
private theorem closure_base_199 : ∀ i < 130, closureStep (199 / 200) 4078 (4078 + i) := by
  decide +kernel

/-- `lambda = 497/500`: the closure over `[4088, 4218)`, one period past the
freeze point `4168`. -/
private theorem closure_base_497 : ∀ i < 130, closureStep (497 / 500) 4088 (4088 + i) := by
  decide +kernel

/-- `lambda = 993/1000`: the closure over `[5209, 5362)`, one period past the
freeze point `5312`. -/
private theorem closure_base_993 : ∀ i < 153, closureStep (993 / 1000) 5209 (5209 + i) := by
  decide +kernel

/-! ### Leastness: a failing step in every earlier period -/

/-- `lambda = 497/500`: every base `K ∈ (4000, 4088)` fails at its own first
step `k = K` (the static dip tier). -/
private theorem closure_least_497 :
    ∀ i < 87, ¬ closureStep (497 / 500) (4001 + i) (4001 + i) := by
  decide +kernel

/-- `lambda = 993/1000`, bases `[4001, 4303)`: each fails at `k = K` or
`k = K + 1` (the no-dip residue term). -/
private theorem closure_least_993_a : ∀ i < 302,
    ¬ closureStep (993 / 1000) (4001 + i) (4001 + i) ∨
      ¬ closureStep (993 / 1000) (4001 + i) (4001 + i + 1) := by
  decide +kernel

/-- `lambda = 993/1000`, bases `[4303, 4605)`. -/
private theorem closure_least_993_b : ∀ i < 302,
    ¬ closureStep (993 / 1000) (4303 + i) (4303 + i) ∨
      ¬ closureStep (993 / 1000) (4303 + i) (4303 + i + 1) := by
  decide +kernel

/-- `lambda = 993/1000`, bases `[4605, 4907)`. -/
private theorem closure_least_993_c : ∀ i < 302,
    ¬ closureStep (993 / 1000) (4605 + i) (4605 + i) ∨
      ¬ closureStep (993 / 1000) (4605 + i) (4605 + i + 1) := by
  decide +kernel

/-- `lambda = 993/1000`, bases `[4907, 5209)`. -/
private theorem closure_least_993_d : ∀ i < 302,
    ¬ closureStep (993 / 1000) (4907 + i) (4907 + i) ∨
      ¬ closureStep (993 / 1000) (4907 + i) (4907 + i + 1) := by
  decide +kernel

/-- A failing step at `k = K` or `k = K + 1` refutes the period at base `K`. -/
private theorem not_periodCloses_of_fail {lam : ℚ} {K : ℕ}
    (h : ¬ closureStep lam K K ∨ ¬ closureStep lam K (K + 1)) : ¬ periodCloses lam K := by
  intro hp
  rcases h with h | h
  · exact h (hp K le_rfl (by omega))
  · exact h (hp (K + 1) (by omega) (by omega))

/-! ### Assembly -/

/-- **The closure computations of N24 and N24.1.** Each base closes from its base onward, the pushed
bases `4088` and `5209` are least, and the exponent pairs hold. -/
theorem closureFacts_holds : closureFacts := by
  refine ⟨?_, ?_, ?_, ?_, ?_, by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, by decide +kernel, by decide +kernel⟩
  · exact closureStep_of_base (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) closure_base_199
      (fun k hk => by unfold classCover; omega)
  · exact closureStep_of_base (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) closure_base_497
      (fun k hk => by unfold classCover; omega)
  · intro K hK hK'
    have h := closure_least_497 (K - 4001) (by omega)
    rw [show 4001 + (K - 4001) = K by omega] at h
    exact not_periodCloses_of_fail (Or.inl h)
  · exact closureStep_of_base (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) closure_base_993
      (fun k hk => by unfold classCover; omega)
  · intro K hK hK'
    apply not_periodCloses_of_fail
    by_cases ha : K < 4303
    · have h := closure_least_993_a (K - 4001) (by omega)
      rwa [show 4001 + (K - 4001) = K by omega] at h
    by_cases hb : K < 4605
    · have h := closure_least_993_b (K - 4303) (by omega)
      rwa [show 4303 + (K - 4303) = K by omega] at h
    by_cases hc : K < 4907
    · have h := closure_least_993_c (K - 4605) (by omega)
      rwa [show 4605 + (K - 4605) = K by omega] at h
    · have h := closure_least_993_d (K - 4907) (by omega)
      rwa [show 4907 + (K - 4907) = K by omega] at h

end Collatz.L609
