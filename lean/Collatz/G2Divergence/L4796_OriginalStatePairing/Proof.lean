/-
Collatz/G2Divergence/L4796_OriginalStatePairing/Proof.lean -- proof of claim
L4796.

Wiki claim: wiki/theory/g2_divergence/L4796_original_state_pairing (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Window recursion: `b S_(n+1) = a S_n + M E_n` for `d ≤ n` on the path
  (`stateS_succ`), iterated to `b^q S_(n+q) = a^q S_n + M D_q`
  (`stateS_iter`, `defect_succ`).
* The pairing identity `J = b^(d+1) S_(d+1)`: the state iteration
  `b^k y_k = a^k y_0 + M ∑ a^(k-1-j) b^j e_j` (`iter_y`), the coefficient
  identification `coeff (B F) k = E_k` (`coeff_polyB_mul_polyF`), and a
  diagonal flip of the double sum (`bigJ_eq`).
* Integrality: `a` odd makes `a^q` coprime to `b^q`, so the vanishing window
  gives `b^(m-d-1) ∣ S_(d+1)`, and `J = 0` forces `S_m = 0` and then
  `b^q ∣ D_q` (`dvd_defect_of_stateS_zero`).
* Eventual certification: `b^q ∣ D_q` with `b^q S_(m+q) = a^q S_m + M D_q`
  forces `b^q ∣ S_m`, impossible once `b^q > |S_m|` (`eventually_certify`).
* Real tail bound: `y_n = ξ r^n - (M/a) T_n` with `T_n` the tail series,
  `0 ≤ (M/a) T_n ≤ c` (`y_eq_xi`, `tail_bounds`), then the centered
  estimate on `∑ β_i w_i` and the triangle inequality (`real_bound`).
-/
import Collatz.G2Divergence.L4796_OriginalStatePairing.Statement

namespace Collatz.L4796

open Finset

lemma isPath_mono {a b M : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ} {n k : ℕ}
    (h : IsPath a b M y e n) (hk : k ≤ n) : IsPath a b M y e k :=
  fun j hj => h j (lt_of_lt_of_le hj hk)

lemma convE_of_ge {d n : ℕ} {β : ℕ → ℤ} {e : ℕ → ℕ} (hn : d ≤ n) :
    convE d β e n = ∑ i ∈ range (d + 1), β i * (e (n - i) : ℤ) := by
  unfold convE
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ n := by have := Finset.mem_range.1 hi; omega
  simp [hi']

lemma convE_of_le {d k : ℕ} {β : ℕ → ℤ} {e : ℕ → ℕ} (hk : k ≤ d) :
    convE d β e k = ∑ i ∈ range (k + 1), β i * (e (k - i) : ℤ) := by
  unfold convE
  rw [← Finset.sum_subset (Finset.range_subset_range.2 (by omega : k + 1 ≤ d + 1))]
  · refine Finset.sum_congr rfl fun i hi => ?_
    have hi' : i ≤ k := by have := Finset.mem_range.1 hi; omega
    simp [hi']
  · intro i _ hi
    have hi' : ¬ i ≤ k := by have := Finset.mem_range.not.1 hi; omega
    simp [hi']

lemma stateS_succ {a b M : ℕ} {d n : ℕ} {β : ℕ → ℤ} {y : ℕ → ℤ} {e : ℕ → ℕ}
    (hd : d ≤ n) (hp : IsPath a b M y e (n + 1)) :
    (b : ℤ) * stateS d β y (n + 1)
      = a * stateS d β y n + M * convE d β e n := by
  rw [convE_of_ge hd]
  unfold stateS
  simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ d := by have := Finset.mem_range.1 hi; omega
  have h1 : n + 1 - i = (n - i) + 1 := by omega
  rw [h1]
  have := (hp (n - i) (by omega)).2
  linear_combination β i * this

lemma defect_succ {a b d m q : ℕ} {β : ℕ → ℤ} {e : ℕ → ℕ} :
    defectD a b d β e m (q + 1)
      = a * defectD a b d β e m q + (b : ℤ) ^ q * convE d β e (m + q) := by
  unfold defectD
  rw [Finset.sum_range_succ, Finset.mul_sum]
  congr 1
  · refine Finset.sum_congr rfl fun j hj => ?_
    have hj' := Finset.mem_range.1 hj
    have h1 : q + 1 - 1 - j = (q - 1 - j) + 1 := by omega
    rw [h1]; ring
  · simp

lemma stateS_iter {a b M : ℕ} {d m : ℕ} {β : ℕ → ℤ} {y : ℕ → ℤ} {e : ℕ → ℕ}
    (hd : d ≤ m) (q : ℕ) (hp : IsPath a b M y e (m + q)) :
    (b : ℤ) ^ q * stateS d β y (m + q)
      = (a : ℤ) ^ q * stateS d β y m + M * defectD a b d β e m q := by
  induction q with
  | zero => simp [defectD]
  | succ q ih =>
    have ih' := ih (isPath_mono hp (by omega))
    have h1 := stateS_succ (β := β) (show d ≤ m + q by omega)
      (by simpa [add_assoc] using hp)
    rw [defect_succ, pow_succ, ← add_assoc, mul_assoc, h1]
    linear_combination (a : ℤ) * ih'

lemma iter_y {a b M : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ} (k : ℕ)
    (hp : IsPath a b M y e k) :
    (b : ℤ) ^ k * y k = (a : ℤ) ^ k * y 0
      + M * ∑ j ∈ range k, (a : ℤ) ^ (k - 1 - j) * (b : ℤ) ^ j * (e j : ℤ) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have ih' := ih (isPath_mono hp (by omega))
    have h1 := (hp k (by omega)).2
    rw [Finset.sum_range_succ, pow_succ, mul_assoc, h1]
    have h2 : ∑ j ∈ range k, (a : ℤ) ^ (k + 1 - 1 - j) * (b : ℤ) ^ j * (e j : ℤ)
        = a * ∑ j ∈ range k, (a : ℤ) ^ (k - 1 - j) * (b : ℤ) ^ j * (e j : ℤ) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j hj => ?_
      have hj' := Finset.mem_range.1 hj
      have h3 : k + 1 - 1 - j = (k - 1 - j) + 1 := by omega
      rw [h3]; ring
    rw [h2]
    simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul]
    linear_combination (a : ℤ) * ih'

lemma coeff_polyB (d i : ℕ) (β : ℕ → ℤ) :
    (polyB d β).coeff i = if i ≤ d then β i else 0 := by
  unfold polyB
  rw [Polynomial.finsetSum_coeff]
  simp [Polynomial.coeff_X_pow]

lemma coeff_polyF (m i : ℕ) (e : ℕ → ℕ) :
    (polyF m e).coeff i = if i < m then (e i : ℤ) else 0 := by
  unfold polyF
  rw [Polynomial.finsetSum_coeff]
  simp [Polynomial.coeff_X_pow]

lemma coeff_BF {d m k : ℕ} {β : ℕ → ℤ} {e : ℕ → ℕ} (hk : k ≤ d) (hd : d < m) :
    (polyB d β * polyF m e).coeff k = convE d β e k := by
  rw [Polynomial.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk,
    convE_of_le hk]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' := Finset.mem_range.1 hi
  rw [coeff_polyB, coeff_polyF]
  have h1 : i ≤ d := by omega
  have h2 : k - i < m := by omega
  simp [h1, h2]

lemma aeval_polyA {d m : ℕ} {β : ℕ → ℤ} {e : ℕ → ℕ} (hd : d < m) (x : ℚ) :
    Polynomial.aeval x (polyA d β m e)
      = ∑ k ∈ range (d + 1), (convE d β e k : ℚ) * x ^ k := by
  unfold polyA truncLE
  rw [map_sum]
  refine Finset.sum_congr rfl fun k hk => ?_
  have hk' : k ≤ d := by have := Finset.mem_range.1 hk; omega
  rw [Polynomial.aeval_monomial, coeff_BF hk' hd]
  simp

lemma aeval_polyB {K : Type} [CommRing K] {d : ℕ} {β : ℕ → ℤ} (x : K) :
    Polynomial.aeval x (polyB d β) = ∑ i ∈ range (d + 1), (β i : K) * x ^ i := by
  unfold polyB
  simp [map_sum]

lemma S_formula {a b M : ℕ} {d : ℕ} {β : ℕ → ℤ} {y : ℕ → ℤ} {e : ℕ → ℕ}
    (hp : IsPath a b M y e (d + 1)) :
    (b : ℤ) ^ (d + 1) * stateS d β y (d + 1)
      = ∑ i ∈ range (d + 1), β i * ((b : ℤ) ^ i * (a : ℤ) ^ (d + 1 - i) * y 0)
        + M * ∑ i ∈ range (d + 1), ∑ j ∈ range (d + 1 - i),
            β i * (e j : ℤ) * (a : ℤ) ^ (d - (i + j)) * (b : ℤ) ^ (i + j) := by
  unfold stateS
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ d := by have := Finset.mem_range.1 hi; omega
  have hb : (b : ℤ) ^ (d + 1) = (b : ℤ) ^ i * (b : ℤ) ^ (d + 1 - i) := by
    rw [← pow_add]; congr 1; omega
  have hy := iter_y (d + 1 - i) (isPath_mono hp (by omega))
  have hs : ∑ j ∈ range (d + 1 - i),
      (a : ℤ) ^ (d + 1 - i - 1 - j) * (b : ℤ) ^ j * (e j : ℤ) * (β i * (b : ℤ) ^ i)
      = ∑ j ∈ range (d + 1 - i),
        β i * (e j : ℤ) * (a : ℤ) ^ (d - (i + j)) * (b : ℤ) ^ (i + j) := by
    refine Finset.sum_congr rfl fun j hj => ?_
    have h3 : d + 1 - i - 1 - j = d - (i + j) := by omega
    rw [h3, pow_add]; ring
  calc (b : ℤ) ^ (d + 1) * (β i * y (d + 1 - i))
      = β i * (b : ℤ) ^ i * ((b : ℤ) ^ (d + 1 - i) * y (d + 1 - i)) := by
        rw [hb]; ring
    _ = β i * (b : ℤ) ^ i * ((a : ℤ) ^ (d + 1 - i) * y 0
          + M * ∑ j ∈ range (d + 1 - i),
            (a : ℤ) ^ (d + 1 - i - 1 - j) * (b : ℤ) ^ j * (e j : ℤ)) := by rw [hy]
    _ = _ := by
        have key : β i * (b : ℤ) ^ i * ((M : ℤ) * ∑ j ∈ range (d + 1 - i),
            (a : ℤ) ^ (d + 1 - i - 1 - j) * (b : ℤ) ^ j * (e j : ℤ))
            = M * ∑ j ∈ range (d + 1 - i),
              (a : ℤ) ^ (d + 1 - i - 1 - j) * (b : ℤ) ^ j * (e j : ℤ)
                * (β i * (b : ℤ) ^ i) := by
          rw [← Finset.sum_mul]; ring
        rw [mul_add, key, hs]; ring

lemma pow_scale {a b : ℕ} (ha : 0 < a) {d k : ℕ} (hk : k ≤ d) :
    (a : ℚ) ^ d * ((b : ℚ) / a) ^ k = (a : ℚ) ^ (d - k) * (b : ℚ) ^ k := by
  obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le hk
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha.ne'
  rw [Nat.add_sub_cancel_left, pow_add, div_pow]
  field_simp

lemma bigJ_eq {a b M : ℕ} (ha : 0 < a) {m d : ℕ} {β : ℕ → ℤ} {y : ℕ → ℤ}
    {e : ℕ → ℕ} (hp : IsPath a b M y e m) (hd : d < m) :
    bigJ a b M y e m d β = (b : ℚ) ^ (d + 1) * (stateS d β y (d + 1) : ℚ) := by
  have hS := S_formula (β := β) (isPath_mono hp (by omega : d + 1 ≤ m))
  have hSq := congrArg (fun z : ℤ => (z : ℚ)) hS
  push_cast at hSq
  unfold bigJ
  rw [aeval_polyA hd, aeval_polyB, hSq]
  have h1 : (a : ℚ) ^ d * ∑ k ∈ range (d + 1), (convE d β e k : ℚ) * ((b : ℚ) / a) ^ k
      = ∑ k ∈ range (d + 1), (a : ℚ) ^ (d - k) * (b : ℚ) ^ k * (convE d β e k : ℚ) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k hk => ?_
    have hk' : k ≤ d := by have := Finset.mem_range.1 hk; omega
    rw [← mul_assoc, mul_comm ((a : ℚ) ^ d), mul_assoc, pow_scale ha hk']
    ring
  have h2 : (a : ℚ) ^ d * ((a : ℚ) * y 0 * ∑ i ∈ range (d + 1), (β i : ℚ) * ((b : ℚ) / a) ^ i)
      = ∑ i ∈ range (d + 1), (β i : ℚ) * ((b : ℚ) ^ i * (a : ℚ) ^ (d + 1 - i) * y 0) := by
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hi' : i ≤ d := by have := Finset.mem_range.1 hi; omega
    have := pow_scale ha (show i ≤ d + 1 by omega) (b := b) (d := d + 1)
    rw [pow_succ] at this
    linear_combination (β i : ℚ) * (y 0 : ℚ) * this
  have h3 : ∑ k ∈ range (d + 1), (a : ℚ) ^ (d - k) * (b : ℚ) ^ k * (convE d β e k : ℚ)
      = ∑ i ∈ range (d + 1), ∑ j ∈ range (d + 1 - i),
          (β i : ℚ) * (e j : ℚ) * (a : ℚ) ^ (d - (i + j)) * (b : ℚ) ^ (i + j) := by
    rw [← Finset.sum_range_diag_flip (d + 1)
      (fun i j => (β i : ℚ) * (e j : ℚ) * (a : ℚ) ^ (d - (i + j)) * (b : ℚ) ^ (i + j))]
    refine Finset.sum_congr rfl fun k hk => ?_
    have hk' : k ≤ d := by have := Finset.mem_range.1 hk; omega
    rw [convE_of_le hk']
    push_cast
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hi' : i ≤ k := by have := Finset.mem_range.1 hi; omega
    have h4 : i + (k - i) = k := by omega
    simp only [h4]; ring
  calc (a : ℚ) ^ d * ((M : ℚ) * ∑ k ∈ range (d + 1), (convE d β e k : ℚ) * ((b : ℚ) / a) ^ k
        + (a : ℚ) * y 0 * ∑ i ∈ range (d + 1), (β i : ℚ) * ((b : ℚ) / a) ^ i)
      = (M : ℚ) * ((a : ℚ) ^ d * ∑ k ∈ range (d + 1), (convE d β e k : ℚ) * ((b : ℚ) / a) ^ k)
        + (a : ℚ) ^ d * ((a : ℚ) * y 0 * ∑ i ∈ range (d + 1), (β i : ℚ) * ((b : ℚ) / a) ^ i) := by
        ring
    _ = _ := by rw [h1, h2, h3]; ring

lemma coprime_pow {a b t : ℕ} (hb : b = 2 ^ t) (ha : Odd a) (q : ℕ) :
    IsCoprime ((b : ℤ) ^ q) ((a : ℤ) ^ q) := by
  apply IsCoprime.pow
  have : Nat.Coprime b a := by
    rw [hb]; exact Nat.Coprime.pow_left t (Nat.coprime_two_left.2 ha)
  exact Nat.isCoprime_iff_coprime.2 this

lemma coprime_pow_M {M b t : ℕ} (hb : b = 2 ^ t) (hM : Odd M) (q : ℕ) :
    IsCoprime ((b : ℤ) ^ q) (M : ℤ) := by
  have : Nat.Coprime b M := by
    rw [hb]; exact Nat.Coprime.pow_left t (Nat.coprime_two_left.2 hM)
  exact (Nat.isCoprime_iff_coprime.2 this).pow_left

lemma vanish_dvd {a b t M : ℕ} (hb : b = 2 ^ t) (ha : Odd a) {m d : ℕ}
    {β : ℕ → ℤ} {y : ℕ → ℤ} {e : ℕ → ℕ} (hp : IsPath a b M y e m) (hd : d < m)
    (hE : ∀ n, d < n → n < m → convE d β e n = 0) :
    (b : ℤ) ^ (m - d - 1) ∣ stateS d β y (d + 1) := by
  have hm : d + 1 + (m - d - 1) = m := by omega
  have hit := stateS_iter (β := β) (show d ≤ d + 1 by omega) (m - d - 1)
    (by rw [hm]; exact hp)
  rw [hm] at hit
  have hD : defectD a b d β e (d + 1) (m - d - 1) = 0 := by
    unfold defectD
    refine Finset.sum_eq_zero fun j hj => ?_
    have := Finset.mem_range.1 hj
    rw [hE (d + 1 + j) (by omega) (by omega)]; simp
  rw [hD, mul_zero, add_zero] at hit
  exact (coprime_pow hb ha _).dvd_of_dvd_mul_left ⟨_, by rw [← hit]⟩

lemma dvd_defect_of_stateS_zero {a b t M : ℕ} (hb : b = 2 ^ t) (hM : Odd M)
    {m d q : ℕ} {β : ℕ → ℤ} {y : ℕ → ℤ} {e : ℕ → ℕ}
    (hp : IsPath a b M y e (m + q)) (hd : d ≤ m) (h0 : stateS d β y m = 0) :
    (b : ℤ) ^ q ∣ defectD a b d β e m q := by
  have hit := stateS_iter (β := β) hd q hp
  rw [h0, mul_zero, zero_add] at hit
  exact (coprime_pow_M hb hM q).dvd_of_dvd_mul_left ⟨_, by rw [← hit]⟩

lemma part_finite {a b t M : ℕ} (hb : b = 2 ^ t) (ha : Odd a) (hM : Odd M)
    (hapos : 0 < a) {m d : ℕ} {β : ℕ → ℤ} {y : ℕ → ℤ} {e : ℕ → ℕ}
    (hp : IsPath a b M y e m) (hd : d < m) :
    bigJ a b M y e m d β = (b : ℚ) ^ (d + 1) * (stateS d β y (d + 1) : ℚ) ∧
    ((∀ n, d < n → n < m → convE d β e n = 0) →
      (b : ℤ) ^ (m - d - 1) ∣ stateS d β y (d + 1)) ∧
    ∀ q, IsPath a b M y e (m + q) →
      (b : ℤ) ^ q * stateS d β y (m + q)
          = (a : ℤ) ^ q * stateS d β y m + M * defectD a b d β e m q ∧
      ((∀ n, d < n → n < m → convE d β e n = 0) →
        ¬ (b : ℤ) ^ q ∣ defectD a b d β e m q → bigJ a b M y e m d β ≠ 0) := by
  refine ⟨bigJ_eq hapos hp hd, fun hE => vanish_dvd hb ha hp hd hE, fun q hq => ?_⟩
  refine ⟨stateS_iter (by omega) q hq, fun hE hnd hJ => hnd ?_⟩
  have hbpos : (b : ℚ) ^ (d + 1) ≠ 0 := by
    have : 0 < b := by rw [hb]; positivity
    positivity
  rw [bigJ_eq hapos hp hd] at hJ
  have h1 : stateS d β y (d + 1) = 0 := by
    have := (mul_eq_zero.1 hJ).resolve_left hbpos
    exact_mod_cast this
  have h2 := vanish_dvd hb ha hp hd hE
  have hm : d + 1 + (m - d - 1) = m := by omega
  have hit := stateS_iter (β := β) (show d ≤ d + 1 by omega) (m - d - 1)
    (by rw [hm]; exact hp)
  have hD : defectD a b d β e (d + 1) (m - d - 1) = 0 := by
    unfold defectD
    refine Finset.sum_eq_zero fun j hj => ?_
    have := Finset.mem_range.1 hj
    rw [hE (d + 1 + j) (by omega) (by omega)]; simp
  rw [hm, hD, h1] at hit
  have hbne : (b : ℤ) ^ (m - d - 1) ≠ 0 := by
    have : 0 < b := by rw [hb]; positivity
    positivity
  have h3 : stateS d β y m = 0 := by simpa [hbne] using hit
  exact dvd_defect_of_stateS_zero hb hM hq (by omega) h3

lemma eventually_certify {a b t M : ℕ} (hb : b = 2 ^ t) (ht : 1 ≤ t) (ha : Odd a)
    {m d : ℕ} {β : ℕ → ℤ} {y : ℕ → ℤ} {e : ℕ → ℕ}
    (hp : ∀ n, IsPath a b M y e n) (hd : d ≤ m) (hS : stateS d β y m ≠ 0) :
    ∃ q0 : ℕ, ∀ q, q0 ≤ q → ¬ (b : ℤ) ^ q ∣ defectD a b d β e m q := by
  refine ⟨(stateS d β y m).natAbs, fun q hq hdiv => ?_⟩
  have hit := stateS_iter (β := β) hd q (hp (m + q))
  have h1 : (b : ℤ) ^ q ∣ (a : ℤ) ^ q * stateS d β y m + M * defectD a b d β e m q :=
    ⟨_, hit.symm⟩
  have h2 : (b : ℤ) ^ q ∣ (a : ℤ) ^ q * stateS d β y m :=
    (dvd_add_left (dvd_mul_of_dvd_right hdiv _)).1 h1
  have h3 : (b : ℤ) ^ q ∣ stateS d β y m :=
    (coprime_pow hb ha q).dvd_of_dvd_mul_left h2
  have h4 := Int.natAbs_dvd_natAbs.2 h3
  have h5 := Nat.le_of_dvd (Int.natAbs_pos.2 hS) h4
  have hb2 : 1 < b := by
    rw [hb]; exact Nat.one_lt_two_pow (by omega)
  have h6 : q < b ^ q := Nat.lt_pow_self hb2
  simp only [Int.natAbs_pow, Int.natAbs_natCast] at h5
  omega

/-- The tail series `T_n = ∑_j e_(n+j) x^j`. -/
noncomputable def tailT (x : ℝ) (e : ℕ → ℕ) (n : ℕ) : ℝ :=
  ∑' j, (e (n + j) : ℝ) * x ^ j

lemma summable_tail {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x < 1) {e : ℕ → ℕ}
    (he : ∀ n, e n ≤ 1) (n : ℕ) :
    Summable (fun j => (e (n + j) : ℝ) * x ^ j) := by
  refine Summable.of_nonneg_of_le (fun j => by positivity) (fun j => ?_)
    (summable_geometric_of_lt_one hx0 hx1)
  have : (e (n + j) : ℝ) ≤ 1 := by exact_mod_cast he (n + j)
  calc (e (n + j) : ℝ) * x ^ j ≤ 1 * x ^ j := by gcongr
    _ = x ^ j := one_mul _

lemma tailT_bounds {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x < 1) {e : ℕ → ℕ}
    (he : ∀ n, e n ≤ 1) (n : ℕ) : 0 ≤ tailT x e n ∧ tailT x e n ≤ 1 / (1 - x) := by
  unfold tailT
  refine ⟨tsum_nonneg fun j => by positivity, ?_⟩
  have := (summable_tail hx0 hx1 he n).tsum_le_tsum (f := fun j => (e (n + j) : ℝ) * x ^ j)
    (g := fun j => x ^ j) (fun j => ?_) (summable_geometric_of_lt_one hx0 hx1)
  · rw [tsum_geometric_of_lt_one hx0 hx1] at this
    rw [one_div]; exact this
  · have : (e (n + j) : ℝ) ≤ 1 := by exact_mod_cast he (n + j)
    calc (e (n + j) : ℝ) * x ^ j ≤ 1 * x ^ j := by gcongr
      _ = x ^ j := one_mul _

lemma tailT_succ {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x < 1) {e : ℕ → ℕ}
    (he : ∀ n, e n ≤ 1) (n : ℕ) :
    tailT x e n = e n + x * tailT x e (n + 1) := by
  unfold tailT
  rw [(summable_tail hx0 hx1 he n).tsum_eq_zero_add, ← tsum_mul_left]
  simp only [add_zero, pow_zero, mul_one]
  congr 1
  refine tsum_congr fun j => ?_
  rw [show n + (j + 1) = n + 1 + j by omega, pow_succ]; ring

lemma y_eq_xi {a b M : ℕ} (hba : b < a) (hb0 : 0 < b) {y : ℕ → ℤ} {e : ℕ → ℕ}
    (hp : ∀ n, IsPath a b M y e n) (n : ℕ) :
    (y n : ℝ) = xiReal a b M y e * ((a : ℝ) / b) ^ n
      - ((M : ℝ) / a) * tailT ((b : ℝ) / a) e n := by
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have hb0' : (0 : ℝ) < b := by exact_mod_cast hb0
  have hx0 : 0 ≤ (b : ℝ) / a := by positivity
  have hx1 : (b : ℝ) / a < 1 := by
    rw [div_lt_one ha0]; exact_mod_cast hba
  have he : ∀ n, e n ≤ 1 := fun n => (hp (n + 1) n (by omega)).1
  have hxi : xiReal a b M y e = y 0 + ((M : ℝ) / a) * tailT ((b : ℝ) / a) e 0 := by
    unfold xiReal tailT; simp
  induction n with
  | zero => rw [hxi]; simp
  | succ n ih =>
    have hrec : (b : ℝ) * y (n + 1) = a * y n + M * e n := by
      exact_mod_cast (hp (n + 1) n (by omega)).2
    have hT := tailT_succ hx0 hx1 he n
    rw [pow_succ]
    rw [ih] at hrec
    have hrec' : (b : ℝ) * y (n + 1) = a * (xiReal a b M y e * ((a : ℝ) / b) ^ n)
        - M * tailT ((b : ℝ) / a) e n + M * e n := by
      rw [hrec]; field_simp
    field_simp at hT ⊢
    linear_combination (a : ℝ) * hrec' - (M : ℝ) * hT

lemma real_bound {a b M : ℕ} (hba : b < a) (hb0 : 0 < b) (hM : 0 < M)
    {y : ℕ → ℤ} {e : ℕ → ℕ} (hp : ∀ n, IsPath a b M y e n) (hpos : ∀ n, 0 < y n)
    (d : ℕ) (β : ℕ → ℤ) :
    |(stateS d β y (d + 1) : ℝ)|
        ≤ |xiReal a b M y e * ((a : ℝ) / b) ^ (d + 1)
              * Polynomial.aeval ((b : ℝ) / a) (polyB d β)
            - ((M : ℝ) / (a - b)) / 2 * Polynomial.aeval (1 : ℝ) (polyB d β)|
          + ((M : ℝ) / (a - b)) / 2 * normOne d β ∧
    |xiReal a b M y e * ((a : ℝ) / b) ^ (d + 1)
              * Polynomial.aeval ((b : ℝ) / a) (polyB d β)
            - ((M : ℝ) / (a - b)) / 2 * Polynomial.aeval (1 : ℝ) (polyB d β)|
          + ((M : ℝ) / (a - b)) / 2 * normOne d β
        ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (d + 1)
              * |Polynomial.aeval ((b : ℝ) / a) (polyB d β)|
          + ((M : ℝ) / (a - b)) * normOne d β := by
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have hb0' : (0 : ℝ) < b := by exact_mod_cast hb0
  have hM0 : (0 : ℝ) < M := by exact_mod_cast hM
  have hab : (0 : ℝ) < (a : ℝ) - b := by
    have : (b : ℝ) < a := by exact_mod_cast hba
    linarith
  have hx0 : 0 ≤ (b : ℝ) / a := by positivity
  have hx1 : (b : ℝ) / a < 1 := by
    rw [div_lt_one ha0]; exact_mod_cast hba
  have he : ∀ n, e n ≤ 1 := fun n => (hp (n + 1) n (by omega)).1
  have hy := y_eq_xi hba hb0 hp
  have hc0 : 0 ≤ (M : ℝ) / (a - b) := by positivity
  -- the weights `w_i = (M/a) T_(d+1-i)` lie in `[0, c]`
  have hw : ∀ n, 0 ≤ (M : ℝ) / a * tailT ((b : ℝ) / a) e n
      ∧ (M : ℝ) / a * tailT ((b : ℝ) / a) e n ≤ (M : ℝ) / (a - b) := by
    intro n
    obtain ⟨h1, h2⟩ := tailT_bounds hx0 hx1 he n
    refine ⟨by positivity, ?_⟩
    calc (M : ℝ) / a * tailT ((b : ℝ) / a) e n ≤ (M : ℝ) / a * (1 / (1 - (b : ℝ) / a)) := by
          gcongr
      _ = (M : ℝ) / (a - b) := by field_simp
  have hxi0 : 0 ≤ xiReal a b M y e := by
    have h0 : (0 : ℝ) < y 0 := by exact_mod_cast hpos 0
    have h1 := (hw 0).1
    have : xiReal a b M y e = y 0 + (M : ℝ) / a * tailT ((b : ℝ) / a) e 0 := by
      unfold xiReal tailT; simp
    rw [this]; linarith
  set ξ := xiReal a b M y e with hξ
  set R : ℝ := (a : ℝ) / b with hR
  set c : ℝ := (M : ℝ) / (a - b) with hc
  set w : ℕ → ℝ := fun i => (M : ℝ) / a * tailT ((b : ℝ) / a) e (d + 1 - i) with hwdef
  have hRx : (a : ℝ) / b * ((b : ℝ) / a) = 1 := by field_simp
  have hS : (stateS d β y (d + 1) : ℝ)
      = ξ * R ^ (d + 1) * ∑ i ∈ range (d + 1), (β i : ℝ) * ((b : ℝ) / a) ^ i
        - ∑ i ∈ range (d + 1), (β i : ℝ) * w i := by
    unfold stateS
    push_cast
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hi' : i ≤ d := by have := Finset.mem_range.1 hi; omega
    rw [hy (d + 1 - i)]
    have h1 : R ^ (d + 1 - i) = R ^ (d + 1) * ((b : ℝ) / a) ^ i := by
      have h2 : R ^ (d + 1) = R ^ (d + 1 - i) * R ^ i := by
        rw [← pow_add]; congr 1; omega
      rw [h2, mul_assoc, ← mul_pow, hR, hRx, one_pow, mul_one]
    rw [h1]
    simp only [hwdef]
    ring
  have hB1 : Polynomial.aeval (1 : ℝ) (polyB d β) = ∑ i ∈ range (d + 1), (β i : ℝ) := by
    rw [aeval_polyB]; simp
  rw [aeval_polyB, hB1]
  unfold normOne
  set P : ℝ := ξ * R ^ (d + 1) * ∑ i ∈ range (d + 1), (β i : ℝ) * ((b : ℝ) / a) ^ i with hP
  have hdec : ∑ i ∈ range (d + 1), (β i : ℝ) * w i
      = c / 2 * ∑ i ∈ range (d + 1), (β i : ℝ)
        + ∑ i ∈ range (d + 1), (β i : ℝ) * (w i - c / 2) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    ring
  have hrem : |∑ i ∈ range (d + 1), (β i : ℝ) * (w i - c / 2)|
      ≤ c / 2 * ∑ i ∈ range (d + 1), |(β i : ℝ)| := by
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [abs_mul]
    have hwi := hw (d + 1 - i)
    have : |w i - c / 2| ≤ c / 2 := by
      rw [abs_le]; constructor <;> simp only [hwdef] <;> linarith [hwi.1, hwi.2]
    calc |(β i : ℝ)| * |w i - c / 2| ≤ |(β i : ℝ)| * (c / 2) := by gcongr
      _ = c / 2 * |(β i : ℝ)| := by ring
  have hsum : |∑ i ∈ range (d + 1), (β i : ℝ)| ≤ ∑ i ∈ range (d + 1), |(β i : ℝ)| :=
    Finset.abs_sum_le_sum_abs _ _
  constructor
  · rw [hS, hdec]
    have : P - (c / 2 * ∑ i ∈ range (d + 1), (β i : ℝ)
        + ∑ i ∈ range (d + 1), (β i : ℝ) * (w i - c / 2))
        = (P - c / 2 * ∑ i ∈ range (d + 1), (β i : ℝ))
          - ∑ i ∈ range (d + 1), (β i : ℝ) * (w i - c / 2) := by ring
    rw [this]
    calc |(P - c / 2 * ∑ i ∈ range (d + 1), (β i : ℝ))
          - ∑ i ∈ range (d + 1), (β i : ℝ) * (w i - c / 2)|
        ≤ |P - c / 2 * ∑ i ∈ range (d + 1), (β i : ℝ)|
          + |∑ i ∈ range (d + 1), (β i : ℝ) * (w i - c / 2)| := abs_sub _ _
      _ ≤ _ := by linarith
  · have hR0 : 0 ≤ R := by positivity
    have hPabs : |P| = ξ * R ^ (d + 1)
        * |∑ i ∈ range (d + 1), (β i : ℝ) * ((b : ℝ) / a) ^ i| := by
      rw [hP, abs_mul, abs_mul, abs_of_nonneg hxi0, abs_of_nonneg (by positivity)]
    have h3 : |c / 2 * ∑ i ∈ range (d + 1), (β i : ℝ)|
        ≤ c / 2 * ∑ i ∈ range (d + 1), |(β i : ℝ)| := by
      rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ c / 2)]
      gcongr
    have h4 := abs_sub P (c / 2 * ∑ i ∈ range (d + 1), (β i : ℝ))
    rw [hPabs] at h4
    linarith

theorem claim : statement := by
  intro a b t M hb ht hba ha hM0 hM
  have hapos : 0 < a := by omega
  have hb0 : 0 < b := by rw [hb]; positivity
  refine ⟨fun m d y e β hp hd => part_finite hb ha hM hapos hp hd,
    fun m d y e β hp hd hS => eventually_certify hb ht ha hp hd hS,
    fun d y e β hp hpos => real_bound hba hb0 hM0 hp hpos d β⟩

end Collatz.L4796
