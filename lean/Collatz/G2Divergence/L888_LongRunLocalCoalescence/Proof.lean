/-
Collatz/G2Divergence/L888_LongRunLocalCoalescence/Proof.lean -- proof of
claim L888.

Wiki claim: wiki/theory/g2_divergence/L888_long_run_local_coalescence (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Word and weight calculus: `word` and `oddSteps` split along sums of
  horizons (`word_succ`, `word_add`, `oddSteps_eq_sum`,
  `oddSteps_add`, `oddSteps_le`).
* Segment bounds on the potential `3 ^ oddSteps x L * (x + 1)` against
  `2 ^ L * (T^[L] x + 1)`: monotonicity, an upper and a lower bound
  (`seg1`, `seg2`, `seg3`), with exact equalities on all-even and
  all-odd segments (`all_even`, `all_odd`) and the odd-run law
  `run_odd`.
* A competitor `m <= n` with the same image after `d + e` steps is
  classified by `subset_part`: at least `d` odd steps among its first
  `d + e` (step 1), a block-counting window bound on `e` consecutive
  odd steps (`window`, step 2), the exact integer equation at an
  index `j0` (`key_eq`, `step1_aux`, step 3), the
  carry bounds `boundA`, `boundB` and the auxiliary inequalities
  `key5_aux`, `allodd_aux`, `oneeven_aux` forcing the odd run up to
  `d` (step 4) and at most one odd step among the last `e` (step 5),
  and the prefix comparison giving `m = n`, `n - 1`, or `(n - 2) / 3`
  (step 6). The threshold `N e <= d` is used as `e * e + e <= d`.
* `cand_facts` computes the actual words and weights of the two smaller
  alternatives and checks that they reach the image of `n`.
* `claim` composes: the odd run `run_odd` and the even gap `all_even`
  fix `T^[d + e] n`, the set equality is `subset_part` for one
  inclusion and `cand_facts` for the other, and the word and weight
  conjuncts are read off `cand_facts`.
-/
import Collatz.G2Divergence.L888_LongRunLocalCoalescence.Statement

namespace Collatz.L888

theorem T_even {x : ℕ} (h : x % 2 = 0) : collatzT x = x / 2 := collatzT_of_even h
theorem T_odd {x : ℕ} (h : x % 2 = 1) : collatzT x = (3 * x + 1) / 2 := collatzT_of_odd h

theorem word_zero (x : ℕ) : word x 0 = [] := by simp [word]

theorem word_succ (x j : ℕ) : word x (j + 1) = (x % 2) :: word (collatzT x) j := by
  simp only [word, List.range_succ_eq_map, List.map_cons, List.map_map]
  refine congrArg₂ _ (by simp [parityVec]) ?_
  apply List.map_congr_left
  intro i _
  simp [parityVec, Function.iterate_succ_apply]

theorem word_length (x j : ℕ) : (word x j).length = j := by simp [word]

theorem word_add (x p q : ℕ) : word x (p + q) = word x p ++ word (collatzT^[p] x) q := by
  induction p generalizing x with
  | zero => simp [word_zero]
  | succ p ih =>
    rw [show p + 1 + q = (p + q) + 1 by omega, word_succ, word_succ, ih,
      Function.iterate_succ_apply]
    rfl

theorem oddSteps_succ (x L : ℕ) : oddSteps x (L + 1) = x % 2 + oddSteps (collatzT x) L := by
  simp only [oddSteps, Finset.sum_range_succ']
  rw [add_comm]
  congr 1

theorem oddSteps_eq_sum (x L : ℕ) : oddSteps x L = (word x L).sum := by
  induction L generalizing x with
  | zero => simp [oddSteps, word_zero]
  | succ L ih => rw [oddSteps_succ, word_succ, List.sum_cons, ih]

theorem oddSteps_add (x p q : ℕ) :
    oddSteps x (p + q) = oddSteps x p + oddSteps (collatzT^[p] x) q := by
  rw [oddSteps_eq_sum, oddSteps_eq_sum, oddSteps_eq_sum, word_add, List.sum_append]

theorem oddSteps_le (x L : ℕ) : oddSteps x L ≤ L := by
  induction L generalizing x with
  | zero => simp [oddSteps]
  | succ L ih =>
    rw [oddSteps_succ]
    have := ih (collatzT x)
    have : x % 2 < 2 := Nat.mod_lt _ (by norm_num)
    omega

/-- S1: monotonicity of `Φ`. -/
theorem seg1 (L x : ℕ) : 3 ^ oddSteps x L * (x + 1) ≤ 2 ^ L * (collatzT^[L] x + 1) := by
  induction L generalizing x with
  | zero => simp [oddSteps]
  | succ L ih =>
    rw [oddSteps_succ, Function.iterate_succ_apply]
    have h := ih (collatzT x)
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · obtain ⟨q, rfl⟩ : ∃ q, x = 2 * q := ⟨x / 2, by omega⟩
      have hT : collatzT (2 * q) = q := by rw [T_even hx]; omega
      rw [hT] at h ⊢
      rw [hx, zero_add, pow_succ]
      generalize collatzT^[L] q + 1 = G at h ⊢
      generalize oddSteps q L = s at h ⊢
      generalize 3 ^ s = R at h ⊢
      generalize 2 ^ L = K at h ⊢
      nlinarith
    · obtain ⟨q, rfl⟩ : ∃ q, x = 2 * q + 1 := ⟨x / 2, by omega⟩
      have hT : collatzT (2 * q + 1) = 3 * q + 2 := by rw [T_odd hx]; omega
      rw [hT] at h ⊢
      rw [hx, pow_succ, add_comm 1, pow_succ]
      generalize collatzT^[L] (3 * q + 2) + 1 = G at h ⊢
      generalize oddSteps (3 * q + 2) L = s at h ⊢
      generalize 3 ^ s = R at h ⊢
      generalize 2 ^ L = K at h ⊢
      nlinarith

/-- S2: the upper bound. -/
theorem seg2 (L x : ℕ) :
    2 ^ oddSteps x L * (2 ^ L * (collatzT^[L] x + 1)) + 2 ^ oddSteps x L * 3 ^ oddSteps x L ≤
      2 ^ L * 3 ^ oddSteps x L + 2 ^ oddSteps x L * 3 ^ oddSteps x L * (x + 1) := by
  induction L generalizing x with
  | zero => simp [oddSteps]
  | succ L ih =>
    rw [oddSteps_succ, Function.iterate_succ_apply]
    have h := ih (collatzT x)
    have hsL : 2 ^ oddSteps (collatzT x) L ≤ 2 ^ L :=
      Nat.pow_le_pow_right (by norm_num) (oddSteps_le _ _)
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · obtain ⟨q, rfl⟩ : ∃ q, x = 2 * q := ⟨x / 2, by omega⟩
      have hT : collatzT (2 * q) = q := by rw [T_even hx]; omega
      rw [hT] at h hsL ⊢
      rw [hx, zero_add, pow_succ 2 L]
      generalize collatzT^[L] q + 1 = G at h ⊢
      generalize oddSteps q L = s at h hsL ⊢
      generalize 2 ^ s = P at h hsL ⊢
      generalize 3 ^ s = R at h hsL ⊢
      generalize 2 ^ L = K at h hsL ⊢
      nlinarith
    · obtain ⟨q, rfl⟩ : ∃ q, x = 2 * q + 1 := ⟨x / 2, by omega⟩
      have hT : collatzT (2 * q + 1) = 3 * q + 2 := by rw [T_odd hx]; omega
      rw [hT] at h hsL ⊢
      rw [hx, add_comm 1, pow_succ 2 L, pow_succ 2 (oddSteps _ _), pow_succ 3 (oddSteps _ _)]
      generalize collatzT^[L] (3 * q + 2) + 1 = G at h ⊢
      generalize oddSteps (3 * q + 2) L = s at h hsL ⊢
      generalize 2 ^ s = P at h hsL ⊢
      generalize 3 ^ s = R at h hsL ⊢
      generalize 2 ^ L = K at h hsL ⊢
      have hPR : P * R ≤ K * R := Nat.mul_le_mul_right _ hsL
      nlinarith

/-- S3: the lower bound. -/
theorem seg3 (L x : ℕ) :
    3 ^ oddSteps x L * (x + 1) + 2 ^ L ≤ 2 ^ L * (collatzT^[L] x + 1) + 2 ^ oddSteps x L := by
  induction L generalizing x with
  | zero => simp [oddSteps]
  | succ L ih =>
    rw [oddSteps_succ, Function.iterate_succ_apply]
    have h := ih (collatzT x)
    have hPR : 2 ^ oddSteps (collatzT x) L ≤ 3 ^ oddSteps (collatzT x) L := Nat.pow_le_pow_left (by norm_num) _
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · obtain ⟨q, rfl⟩ : ∃ q, x = 2 * q := ⟨x / 2, by omega⟩
      have hT : collatzT (2 * q) = q := by rw [T_even hx]; omega
      rw [hT] at h hPR ⊢
      rw [hx, zero_add, pow_succ 2 L]
      generalize collatzT^[L] q + 1 = G at h ⊢
      generalize oddSteps q L = s at h hPR ⊢
      generalize 2 ^ s = P at h hPR ⊢
      generalize 3 ^ s = R at h hPR ⊢
      generalize 2 ^ L = K at h hPR ⊢
      nlinarith
    · obtain ⟨q, rfl⟩ : ∃ q, x = 2 * q + 1 := ⟨x / 2, by omega⟩
      have hT : collatzT (2 * q + 1) = 3 * q + 2 := by rw [T_odd hx]; omega
      rw [hT] at h hPR ⊢
      rw [hx, add_comm 1, pow_succ 2 L, pow_succ 2 (oddSteps _ _), pow_succ 3 (oddSteps _ _)]
      generalize collatzT^[L] (3 * q + 2) + 1 = G at h ⊢
      generalize oddSteps (3 * q + 2) L = s at h hPR ⊢
      generalize 2 ^ s = P at h hPR ⊢
      generalize 3 ^ s = R at h hPR ⊢
      generalize 2 ^ L = K at h hPR ⊢
      nlinarith


theorem all_even (L x : ℕ) (h : oddSteps x L = 0) : 2 ^ L * (collatzT^[L] x + 1) = x + 2 ^ L := by
  have h2 := seg2 L x
  have h3 := seg3 L x
  rw [h] at h2 h3
  simp at h2 h3
  omega

theorem all_odd (L x : ℕ) (h : oddSteps x L = L) : 2 ^ L * (collatzT^[L] x + 1) = 3 ^ L * (x + 1) := by
  have h1 := seg1 L x
  have h2 := seg2 L x
  rw [h] at h1 h2
  have hp : 0 < 2 ^ L := by positivity
  have : 2 ^ L * (2 ^ L * (collatzT^[L] x + 1)) ≤ 2 ^ L * (3 ^ L * (x + 1)) := by nlinarith
  have := Nat.le_of_mul_le_mul_left this hp
  omega

theorem run_odd (j : ℕ) : ∀ x r w : ℕ, x + 1 = 2 ^ (j + r) * w →
    collatzT^[j] x + 1 = 3 ^ j * 2 ^ r * w ∧ word x j = List.replicate j 1 := by
  induction j with
  | zero => intro x r w h; simp [word_zero]; simpa using h
  | succ j ih =>
    intro x r w h
    have h2 : x + 1 = 2 * (2 ^ (j + r) * w) := by
      rw [h, show j + 1 + r = (j + r) + 1 by omega, pow_succ]; ring
    have hx : x % 2 = 1 := by omega
    have hT : collatzT x + 1 = 2 ^ (j + r) * (3 * w) := by
      rw [T_odd hx, show 2 ^ (j + r) * (3 * w) = 3 * (2 ^ (j + r) * w) by ring]; omega
    obtain ⟨ih1, ih2⟩ := ih (collatzT x) r (3 * w) hT
    refine ⟨?_, ?_⟩
    · rw [Function.iterate_succ_apply, ih1, pow_succ]; ring
    · rw [word_succ, hx, ih2, List.replicate_succ]

theorem window (m k e : ℕ) (T' : ℕ) (hT : T' * e ≤ k)
    (h : ∀ t, t < T' → oddSteps (collatzT^[k - (t + 1) * e] m) e < e) :
    oddSteps (collatzT^[k - T' * e] m) (T' * e) ≤ T' * (e - 1) := by
  induction T' with
  | zero => simp [oddSteps]
  | succ T' ih =>
    have hs : (T' + 1) * e = T' * e + e := by ring
    have hT2 : T' * e ≤ k := by rw [hs] at hT; omega
    have ih' := ih hT2 (fun t ht => h t (by omega))
    have h0 := h T' (by omega)
    rw [hs] at hT ⊢
    rw [show T' * e + e = e + T' * e by ring, oddSteps_add, ← Function.iterate_add_apply,
      show e + (k - (e + T' * e)) = k - T' * e by omega]
    rw [hs, show T' * e + e = e + T' * e by ring] at h0
    have : (T' + 1) * (e - 1) = (e - 1) + T' * (e - 1) := by ring
    omega

theorem key_eq (Φ V M : ℕ) (h1 : M ∣ Φ) (h2 : M ∣ V) (h3 : Φ < V + M)
    (h4 : V < Φ + M) : Φ = V := by
  obtain ⟨α, rfl⟩ := h1
  obtain ⟨β, rfl⟩ := h2
  have h3' : M * α < M * (β + 1) := by rw [mul_add, mul_one]; exact h3
  have h4' : M * β < M * (α + 1) := by rw [mul_add, mul_one]; exact h4
  have := Nat.lt_of_mul_lt_mul_left h3'
  have := Nat.lt_of_mul_lt_mul_left h4'
  have : α = β := by omega
  rw [this]

theorem step1_aux (P Q W Z E u y m : ℕ) (hP : 0 < P) (hQ : 0 < Q) (hZ : W + 1 ≤ Z)
    (hE : E ≤ P * W) (hu : 1 ≤ u)
    (h1 : P * (P * W * (E * (y + 1))) + P * Q ≤ P * W * E * Q + P * Q * (m + 1))
    (h2 : Q * Z * u ≤ E * (y + 1)) (h3 : m + 1 ≤ P * W * u) : False := by
  have h4 : P * (P * W * (Q * Z * u)) ≤ P * (P * W * (E * (y + 1))) :=
    Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h2)
  have h5 : P * Q * (m + 1) ≤ P * Q * (P * W * u) := Nat.mul_le_mul_left _ h3
  have h6 : P * (P * W * (Q * (W + 1) * u)) ≤ P * (P * W * (Q * Z * u)) :=
    Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _
      (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hZ)))
  have h7 : P * Q * (P * W * (W + 1) * u + 1) ≤ P * Q * (W * E + P * W * u) := by
    nlinarith
  have h8 := Nat.le_of_mul_le_mul_left h7 (by positivity)
  have h9 : W * (P * W * u) < W * E := by nlinarith
  have h10 := Nat.lt_of_mul_lt_mul_left h9
  have h11 : P * W ≤ P * W * u := Nat.le_mul_of_pos_right _ hu
  omega


theorem boundA (PD PA PE PJ PL QA QE Q3 u y G : ℕ)
    (hjL : PJ * PL = PD * PA * PE) (hS1 : QA * G ≤ PL * (y + 1))
    (hst : PE * (y + 1) + 1 = Q3 * u + PE) (hA23 : PA ≤ QA) (he23 : PE ≤ QE) (hpos : 0 < PD * PA) :
    QA * PJ * G < PD * PA * Q3 * u + PD * (QA * QE) := by
  have h1 : QA * PJ * G ≤ PD * PA * (PE * (y + 1)) := by
    calc QA * PJ * G = PJ * (QA * G) := by ring
      _ ≤ PJ * (PL * (y + 1)) := Nat.mul_le_mul_left _ hS1
      _ = PD * PA * (PE * (y + 1)) := by rw [← mul_assoc, hjL]; ring
  have h2 : PD * PA * (PE * (y + 1) + 1) = PD * PA * (Q3 * u + PE) := by rw [hst]
  have h3 : PD * PA * PE ≤ PD * (QA * QE) := by
    rw [mul_assoc]; exact Nat.mul_le_mul_left _ (Nat.mul_le_mul hA23 he23)
  linarith

theorem boundB (PD PA PE PJ PL QA QE Q3 u y G : ℕ)
    (hjL : PJ * PL = PD * PA * PE)
    (hS2 : PA * (PL * (y + 1)) + PA * QA ≤ PL * QA + PA * QA * G)
    (hst : PE * (y + 1) + 1 = Q3 * u + PE) (he23 : PE ≤ QE) (he1 : 1 ≤ PE)
    (hApos : 0 < PA) (h3pos : 0 < QA) (hjpos : 0 < PJ) :
    PD * PA * Q3 * u < QA * PJ * G + PD * (QA * QE) := by
  have h1 := Nat.mul_le_mul_left PJ hS2
  have e1 : PJ * (PA * (PL * (y + 1)) + PA * QA) =
      PA * (PD * PA * (PE * (y + 1))) + PA * QA * PJ := by
    rw [show PJ * (PA * (PL * (y + 1)) + PA * QA) = PA * ((PJ * PL) * (y + 1)) + PA * QA * PJ
      by ring, hjL]; ring
  have e2 : PJ * (PL * QA + PA * QA * G) = PA * (PD * PE * QA) + PA * (QA * PJ * G) := by
    rw [show PJ * (PL * QA + PA * QA * G) = (PJ * PL) * QA + PA * (QA * PJ * G) by ring, hjL]
    ring
  rw [e1, e2] at h1
  have h2 : Q3 * u ≤ PE * (y + 1) := by omega
  have h3 : PA * (PD * PA * (Q3 * u)) ≤ PA * (PD * PA * (PE * (y + 1))) :=
    Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h2)
  have h4 : PA * (PD * PE * QA) ≤ PA * (PD * (QA * QE)) := by
    apply Nat.mul_le_mul_left
    rw [mul_comm QA QE, ← mul_assoc]
    exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ he23)
  have h5 : 0 < PA * QA * PJ := by positivity
  have h6 : PA * (PD * PA * Q3 * u) < PA * (QA * PJ * G + PD * (QA * QE)) := by
    have : PA * (PD * PA * Q3 * u) = PA * (PD * PA * (Q3 * u)) := by ring
    rw [this, mul_add]
    linarith
  exact Nat.lt_of_mul_lt_mul_left h6

theorem key5_aux (S P2 E1 z w y : ℕ) (hS3 : S * (w + 1) + E1 ≤ E1 * (y + 1) + P2)
    (hstar : 2 * E1 * (y + 1) + 1 = S * (z + 1) + 2 * E1)
    (hA1 : S * (2 * (w + 1)) = S * (z + 2)) : S + 1 ≤ 2 * P2 := by
  linarith

theorem allodd_aux (P2 Q3 P m : ℕ) (hpos : 0 < P2) (h1 : Q3 * (m + 1) ≤ P)
    (h2 : P2 * P + P2 * Q3 ≤ P2 * Q3 + P2 * Q3 * (m + 1)) : P = Q3 * (m + 1) := by
  have h3 : P2 * P ≤ P2 * (Q3 * (m + 1)) := by linarith
  have := Nat.le_of_mul_le_mul_left h3 hpos
  omega

theorem oneeven_aux (P2 Q3 m V : ℕ) (hpos : 0 < P2) (hq : 0 < Q3)
    (h2 : P2 * (Q3 * V) + P2 * Q3 ≤ P2 * 2 * Q3 + P2 * Q3 * (m + 1))
    (h3 : Q3 * (m + 1) + P2 * 2 ≤ Q3 * V + P2) : V = m + 2 := by
  have h4 : P2 * (Q3 * V) ≤ P2 * (Q3 * (m + 2)) := by linarith
  have h5 := Nat.le_of_mul_le_mul_left h4 hpos
  have h6 := Nat.le_of_mul_le_mul_left h5 hq
  have h7 : Q3 * (m + 1) < Q3 * V := by linarith
  have h8 := Nat.lt_of_mul_lt_mul_left h7
  omega

theorem two_pow_succ_lt (D : ℕ) : 2 ^ (D + 1) + 1 ≤ 3 ^ (D + 1) := by
  induction D with
  | zero => norm_num
  | succ D ih => rw [pow_succ 2 (D + 1), pow_succ 3 (D + 1)]; omega

theorem subset_part (e d u n m : ℕ) (he : 1 ≤ e) (hd : e * e + e ≤ d) (hu : Odd u)
    (hn : n + 1 = 2 ^ d * u)
    (hstar : 2 ^ e * (collatzT^[d + e] n + 1) + 1 = 3 ^ d * u + 2 ^ e)
    (hmn : m ≤ n) (hm : collatzT^[d + e] m = collatzT^[d + e] n) :
    m = n ∨ (2 ≤ e ∧ m = n - 1) ∨ (2 ≤ e ∧ 3 ∣ u ∧ m = (n - 2) / 3) := by
  have hu1 : 1 ≤ u := hu.pos
  generalize hy : collatzT^[d + e] n = y at hstar hm
  have hk2 : (2 : ℕ) ^ (d + e) = 2 ^ d * 2 ^ e := pow_add _ _ _
  -- Step 1: at least `d` odd steps
  have ha_ge : d ≤ oddSteps m (d + e) := by
    by_contra hlt
    push_neg at hlt
    obtain ⟨D, hD⟩ : ∃ D, d = oddSteps m (d + e) + (D + 1) := ⟨d - oddSteps m (d + e) - 1, by omega⟩
    have hS2 := seg2 (d + e) m
    rw [hm, hk2] at hS2
    generalize oddSteps m (d + e) = a at hS2 hD
    have hZ : 2 ^ (D + 1) + 1 ≤ 3 ^ (D + 1) := two_pow_succ_lt D
    have h2d : (2 : ℕ) ^ d = 2 ^ a * 2 ^ (D + 1) := by rw [hD, pow_add]
    have h3d : (3 : ℕ) ^ d = 3 ^ a * 3 ^ (D + 1) := by rw [hD, pow_add]
    have hE : 2 ^ e ≤ 2 ^ a * 2 ^ (D + 1) := by
      rw [← h2d]; exact Nat.pow_le_pow_right (by norm_num) (by nlinarith)
    have he1 : 1 ≤ 2 ^ e := Nat.one_le_two_pow
    have h2 : 3 ^ a * 3 ^ (D + 1) * u ≤ 2 ^ e * (y + 1) := by rw [← h3d]; omega
    have h3 : m + 1 ≤ 2 ^ a * 2 ^ (D + 1) * u := by rw [← h2d]; omega
    rw [h2d] at hS2
    exact step1_aux (2 ^ a) (3 ^ a) (2 ^ (D + 1)) (3 ^ (D + 1)) (2 ^ e) u y m
      (by positivity) (by positivity) hZ hE hu1 (by linarith) h2 h3
  -- Step 2: a window of `e` consecutive odd steps
  have hW : (e + 1) * e ≤ d + e := by nlinarith
  obtain ⟨t, ht, hwin⟩ : ∃ t, t ≤ e ∧ oddSteps (collatzT^[d + e - (t + 1) * e] m) e = e := by
    by_contra hno
    push_neg at hno
    have hlt : ∀ t, t < e + 1 → oddSteps (collatzT^[d + e - (t + 1) * e] m) e < e := fun t ht =>
      lt_of_le_of_ne (oddSteps_le _ _) (hno t (by omega))
    have hw := window m (d + e) e (e + 1) hW hlt
    have hsplit := oddSteps_add m (d + e - (e + 1) * e) ((e + 1) * e)
    rw [Nat.sub_add_cancel hW] at hsplit
    have hle := oddSteps_le m (d + e - (e + 1) * e)
    have hWV : (e + 1) * e = (e + 1) * (e - 1) + e + 1 := by
      obtain ⟨e', rfl⟩ := Nat.exists_eq_add_of_le he
      rw [Nat.add_sub_cancel_left]; ring
    generalize (e + 1) * e = W at *
    generalize (e + 1) * (e - 1) = V at *
    omega
  -- Step 3: the exact equation at `j0`
  have hte : (t + 1) * e = t * e + e := by ring
  have htW : (t + 1) * e ≤ d + e := le_trans (Nat.mul_le_mul_right e (by omega)) hW
  have hL2 : t * e ≤ e * e := Nat.mul_le_mul_right e ht
  set i0 := d + e - (t + 1) * e with hi0
  set L2 := t * e with hL2def
  set j0 := i0 + e with hj0
  have hjk : j0 + L2 = d + e := by omega
  have hodd := all_odd e (collatzT^[i0] m) hwin
  rw [← Function.iterate_add_apply, show e + i0 = j0 by omega] at hodd
  set x0 := collatzT^[j0] m with hx0
  have h3G : 3 ^ e ∣ x0 + 1 := by
    have : 3 ^ e ∣ 2 ^ e * (x0 + 1) := ⟨_, hodd⟩
    exact (Nat.Coprime.pow e e (by decide : Nat.Coprime 3 2)).dvd_of_dvd_mul_left this
  have hTx0 : collatzT^[L2] x0 = y := by
    rw [hx0, ← Function.iterate_add_apply, show L2 + j0 = d + e by omega, hm]
  have hao : oddSteps m (d + e) = oddSteps m j0 + oddSteps x0 L2 := by
    rw [← hjk, oddSteps_add]
  set A := oddSteps x0 L2 with hA
  set o := oddSteps m j0 with ho
  have hAL : A ≤ L2 := oddSteps_le _ _
  have hoj : o ≤ j0 := oddSteps_le _ _
  have hS1 := seg1 L2 x0
  have hS2 := seg2 L2 x0
  rw [hTx0, ← hA] at hS1 hS2
  obtain ⟨D, hD⟩ : ∃ D, d = D + A := ⟨d - A, by omega⟩
  have hDj : D ≤ j0 := by omega
  have hAe : A + e ≤ d := by omega
  have hkey : 3 ^ A * 2 ^ j0 * (x0 + 1) = 2 ^ d * 3 ^ d * u := by
    have hcop : Nat.Coprime (2 ^ D) (3 ^ (A + e)) := Nat.Coprime.pow D (A + e) (by decide)
    have hM1 : 2 ^ D * 3 ^ (A + e) ∣ 3 ^ A * 2 ^ j0 * (x0 + 1) := by
      apply hcop.mul_dvd_of_dvd_of_dvd
      · exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (pow_dvd_pow 2 hDj) _) _
      · rw [pow_add, mul_assoc]
        exact mul_dvd_mul_left _ (Dvd.dvd.mul_left h3G _)
    have hM2 : 2 ^ D * 3 ^ (A + e) ∣ 2 ^ d * 3 ^ d * u := by
      apply hcop.mul_dvd_of_dvd_of_dvd
      · exact Dvd.dvd.mul_right (Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) _) _
      · exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (pow_dvd_pow 3 hAe) _) _
    have hjL : 2 ^ j0 * 2 ^ L2 = 2 ^ D * 2 ^ A * 2 ^ e := by
      rw [← pow_add, ← pow_add, ← pow_add, hjk, hD]
    have h2d : (2 : ℕ) ^ d = 2 ^ D * 2 ^ A := by rw [hD, pow_add]
    have h3Ae : (3 : ℕ) ^ (A + e) = 3 ^ A * 3 ^ e := pow_add _ _ _
    have hA23 : 2 ^ A ≤ 3 ^ A := Nat.pow_le_pow_left (by norm_num) _
    have he23 : 2 ^ e ≤ 3 ^ e := Nat.pow_le_pow_left (by norm_num) _
    have he1 : 1 ≤ 2 ^ e := Nat.one_le_two_pow
    have hDpos : 0 < 2 ^ D := by positivity
    have hApos : 0 < 2 ^ A := by positivity
    have h3pos : 0 < 3 ^ A := by positivity
    have hjpos : 0 < 2 ^ j0 := by positivity
    rw [h3Ae] at hM1 hM2
    rw [h2d] at hM2 ⊢
    apply key_eq _ _ _ hM1 hM2
    · exact boundA (2 ^ D) (2 ^ A) (2 ^ e) (2 ^ j0) (2 ^ L2) (3 ^ A) (3 ^ e) (3 ^ d) u y (x0 + 1)
        hjL hS1 hstar hA23 he23 (by positivity)
    · exact boundB (2 ^ D) (2 ^ A) (2 ^ e) (2 ^ j0) (2 ^ L2) (3 ^ A) (3 ^ e) (3 ^ d) u y (x0 + 1)
        hjL hS2 hstar he23 he1 hApos h3pos hjpos
  -- Step 4: the run of odd steps from `j0` up to `d`
  have hodd3 : Odd (3 ^ d * u) := (Odd.pow (by decide : Odd 3)).mul hu
  have hj0d : j0 ≤ d := by
    by_contra hlt
    push_neg at hlt
    obtain ⟨r, hr⟩ : ∃ r, j0 = d + 1 + r := ⟨j0 - d - 1, by omega⟩
    rw [hr, pow_add, pow_add, pow_one] at hkey
    have h := Nat.eq_of_mul_eq_mul_left (by positivity : 0 < 2 ^ d)
      (show 2 ^ d * (2 * (3 ^ A * 2 ^ r * (x0 + 1))) = 2 ^ d * (3 ^ d * u) by
        rw [← mul_assoc (2 ^ d) (3 ^ d), ← hkey]; ring)
    obtain ⟨c, hc⟩ := hodd3
    omega
  obtain ⟨ρ, hρ⟩ : ∃ ρ, d = j0 + ρ := ⟨d - j0, by omega⟩
  have hG : x0 + 1 = 2 ^ (ρ + 0) * (3 ^ D * u) := by
    have h2d' : (2 : ℕ) ^ d = 2 ^ j0 * 2 ^ ρ := by rw [hρ, pow_add]
    have h3d' : (3 : ℕ) ^ d = 3 ^ D * 3 ^ A := by rw [hD, pow_add]
    rw [h2d', h3d'] at hkey
    apply Nat.eq_of_mul_eq_mul_left (by positivity : 0 < 3 ^ A * 2 ^ j0)
    rw [hkey]; ring
  obtain ⟨hrun1, hrun2⟩ := run_odd ρ x0 0 (3 ^ D * u) hG
  have hoddρ : oddSteps x0 ρ = ρ := by rw [oddSteps_eq_sum, hrun2]; simp
  have hL2e : L2 = ρ + e := by omega
  set z := collatzT^[ρ] x0 with hz
  set σ := oddSteps z e with hσdef
  have hAσ : A = ρ + σ := by
    have h := oddSteps_add x0 ρ e
    rw [hoddρ, ← hL2e, ← hA] at h
    exact h
  have hTz : collatzT^[e] z = y := by
    rw [hz, ← Function.iterate_add_apply, show e + ρ = L2 by omega, hTx0]
  have hz1 : z + 1 = 3 ^ (D + ρ) * u := by
    rw [hrun1, pow_add]; ring
  have hdσ : D + ρ + σ = d := by omega
  -- Step 5: at most one odd step among the last `e`
  have hzodd : Odd (z + 1) := by rw [hz1]; exact (Odd.pow (by decide : Odd 3)).mul hu
  have hz2 : z % 2 = 0 := by obtain ⟨c, hc⟩ := hzodd; omega
  obtain ⟨e1, he1⟩ : ∃ e1, e = e1 + 1 := ⟨e - 1, by omega⟩
  have hz1v : 2 * (collatzT z + 1) = z + 2 := by rw [T_even hz2]; omega
  have hσ : σ = oddSteps (collatzT z) e1 := by
    rw [hσdef, he1, oddSteps_succ, hz2, zero_add]
  have hTz1 : collatzT^[e1] (collatzT z) = y := by
    rw [← Function.iterate_succ_apply, Nat.succ_eq_add_one, ← he1, hTz]
  have hS3 := seg3 e1 (collatzT z)
  rw [hTz1, ← hσ] at hS3
  have hσe1 : σ ≤ e1 := by rw [hσ]; exact oddSteps_le _ _
  have key5 : 3 ^ σ + 1 ≤ 2 * 2 ^ σ := by
    have h3du : 3 ^ d * u = 3 ^ σ * (z + 1) := by
      rw [hz1, ← mul_assoc, ← pow_add, show σ + (D + ρ) = d by omega]
    have h2e : (2 : ℕ) ^ e = 2 * 2 ^ e1 := by rw [he1, pow_succ]; ring
    rw [h2e, h3du] at hstar
    have hA1 : 3 ^ σ * (2 * (collatzT z + 1)) = 3 ^ σ * (z + 2) := by rw [hz1v]
    exact key5_aux _ _ _ _ _ _ hS3 hstar hA1
  have hσ1 : σ ≤ 1 := by
    by_contra hgt
    push_neg at hgt
    obtain ⟨s, hs⟩ : ∃ s, σ = s + 2 := ⟨σ - 2, by omega⟩
    rw [hs, pow_add, pow_add] at key5
    have : 2 ^ s ≤ 3 ^ s := Nat.pow_le_pow_left (by norm_num) _
    norm_num at key5
    omega
  -- Step 6: the prefix
  have hoσ : j0 ≤ o + σ := by omega
  have hP1 := seg1 j0 m
  have hP2 := seg2 j0 m
  have hP3 := seg3 j0 m
  rw [← hx0, ← ho] at hP1 hP2 hP3
  have hkey' : 3 ^ A * (2 ^ j0 * (x0 + 1)) = 2 ^ d * 3 ^ d * u := by rw [← hkey]; ring
  generalize 2 ^ j0 * (x0 + 1) = P at hP1 hP2 hP3 hkey'
  have hdu : 2 ^ d * u = n + 1 := hn.symm
  rcases Nat.lt_or_ge σ 1 with hσ0 | hσ1'
  · -- σ = 0
    left
    have hoj' : o = j0 := by omega
    have hP : P = 3 ^ j0 * (m + 1) := by
      rw [hoj'] at hP1 hP2
      exact allodd_aux _ _ _ _ (by positivity) hP1 hP2
    rw [hP, ← mul_assoc, ← pow_add, show A + j0 = d by omega,
      mul_comm (2 ^ d), mul_assoc] at hkey'
    have := Nat.eq_of_mul_eq_mul_left (by positivity) hkey'
    omega
  · right
    have hσeq : σ = 1 := by omega
    have he2 : 2 ≤ e := by omega
    rcases Nat.lt_or_ge o j0 with hoj' | hoj'
    · -- one even step in the prefix: `m = n - 1`
      left
      refine ⟨he2, ?_⟩
      have hoj1 : j0 = o + 1 := by omega
      rw [hoj1, pow_succ] at hP2 hP3
      have hA' : 3 ^ d = 3 ^ A * 3 ^ o := by rw [← pow_add]; congr 1; omega
      rw [hA', mul_comm (2 ^ d), mul_assoc, mul_assoc] at hkey'
      have hPv := Nat.eq_of_mul_eq_mul_left (by positivity) hkey'
      rw [hPv] at hP2 hP3
      have := oneeven_aux _ _ _ _ (by positivity) (by positivity) hP2 hP3
      omega
    · -- the prefix is all odd: `m = (n - 2) / 3`
      right
      have hoj'' : o = j0 := by omega
      have hP : P = 3 ^ j0 * (m + 1) := by
        rw [hoj''] at hP1 hP2
        exact allodd_aux _ _ _ _ (by positivity) hP1 hP2
      rw [hP, ← mul_assoc, ← pow_add, show A + j0 = d + 1 by omega, pow_succ,
        mul_comm (2 ^ d), mul_assoc, mul_assoc] at hkey'
      have h3 := Nat.eq_of_mul_eq_mul_left (by positivity) hkey'
      have h3u : 3 ∣ u := by
        have : 3 ∣ 2 ^ d * u := ⟨m + 1, h3.symm⟩
        exact (Nat.Coprime.pow_right d (by decide : Nat.Coprime 3 2)).dvd_of_dvd_mul_left this
      refine ⟨he2, h3u, ?_⟩
      omega


theorem word_two (x : ℕ) : word x 2 = [x % 2, collatzT x % 2] := by
  rw [word_succ, word_succ, word_zero]

theorem cand_facts (e d u n : ℕ) (he2 : 2 ≤ e) (hd : 2 ≤ d) (hu : Odd u)
    (hn : n + 1 = 2 ^ d * u) (hY0 : word (collatzT^[d] n) e = List.replicate e 0) :
    (collatzT^[d + e] (n - 1) = collatzT^[d + e] n ∧
      word (n - 1) (d + e) =
        [0] ++ List.replicate (d - 1) 1 ++ [0, 1] ++ List.replicate (e - 2) 0 ∧
      oddSteps (n - 1) (d + e) = d) ∧
    (3 ∣ u → collatzT^[d + e] ((n - 2) / 3) = collatzT^[d + e] n ∧
      word ((n - 2) / 3) (d + e) = List.replicate d 1 ++ [0, 1] ++ List.replicate (e - 2) 0 ∧
      oddSteps ((n - 2) / 3) (d + e) = d + 1) := by
  obtain ⟨d1, rfl⟩ : ∃ d1, d = d1 + 1 := ⟨d - 1, by omega⟩
  obtain ⟨e2, rfl⟩ : ∃ e2, e = e2 + 2 := ⟨e - 2, by omega⟩
  have hu1 : 1 ≤ u := hu.pos
  obtain ⟨hY1, -⟩ := run_odd (d1 + 1) n 0 u (by simpa using hn)
  generalize hY : collatzT^[d1 + 1] n = Y at hY1 hY0
  rw [show e2 + 2 = 2 + e2 by omega, word_add, List.replicate_add] at hY0
  obtain ⟨hY2, hv⟩ := List.append_inj hY0 (by simp [word_length])
  rw [word_two] at hY2
  simp only [List.replicate, List.cons.injEq, and_true] at hY2
  obtain ⟨hYa, hYb⟩ := hY2
  generalize hvdef : collatzT^[2] Y = v at hv
  have hTY : collatzT Y = Y / 2 := T_even hYa
  have hv' : v = Y / 2 / 2 := by
    rw [← hvdef, show (2 : ℕ) = 1 + 1 from rfl, Function.iterate_succ_apply, Function.iterate_one,
      hTY, T_even (by rw [← hTY]; exact hYb)]
  have hY4 : Y = 4 * v := by rw [hTY] at hYb; omega
  -- the common point `z = 3^d1 u - 1`
  have h3pos : 1 ≤ 3 ^ d1 * u := Nat.one_le_iff_ne_zero.mpr (by positivity)
  obtain ⟨z, hz⟩ : ∃ z, z + 1 = 3 ^ d1 * u := ⟨3 ^ d1 * u - 1, by omega⟩
  have hz3 : 3 * z + 2 = Y := by
    have : Y + 1 = 3 * (3 ^ d1 * u) := by rw [hY1, pow_succ]; ring
    omega
  have hzodd : Odd (z + 1) := by rw [hz]; exact (Odd.pow (by decide : Odd 3)).mul hu
  have hz2 : z % 2 = 0 := by obtain ⟨c, hc⟩ := hzodd; omega
  have hTz : collatzT z = z / 2 := T_even hz2
  have hTz2 : collatzT z % 2 = 1 := by rw [hTz]; omega
  have hTTz : collatzT (collatzT z) = v := by rw [T_odd hTz2, hTz]; omega
  have hz2v : collatzT^[2] z = v := by
    rw [show (2 : ℕ) = 1 + 1 from rfl, Function.iterate_succ_apply, Function.iterate_one, hTTz]
  have hwz : word z 2 = [0, 1] := by rw [word_two, hz2, hTz2]
  have hTn : collatzT^[d1 + 1 + (e2 + 2)] n = collatzT^[e2] v := by
    rw [show d1 + 1 + (e2 + 2) = e2 + (2 + (d1 + 1)) by omega, Function.iterate_add_apply,
      Function.iterate_add_apply, hY, hvdef]
  have hsum : ∀ x L, oddSteps x L = (word x L).sum := oddSteps_eq_sum
  refine ⟨?_, ?_⟩
  · -- `n - 1`
    have hn2 : 2 ≤ 2 ^ (d1 + 1) * u := by
      have : 2 ≤ 2 ^ (d1 + 1) := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (d1 + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      nlinarith
    have hn' : n + 1 = 2 * (2 ^ d1 * u) := by rw [hn, pow_succ]; ring
    have hp : (n - 1) % 2 = 0 := by omega
    have hT1 : collatzT (n - 1) + 1 = 2 ^ (d1 + 0) * u := by
      rw [T_even hp]; simp; omega
    obtain ⟨hr1, hr2⟩ := run_odd d1 (collatzT (n - 1)) 0 u hT1
    have hzT : collatzT^[d1] (collatzT (n - 1)) = z := by simp at hr1; omega
    have hw : word (n - 1) (d1 + 1 + (e2 + 2)) =
        [0] ++ (List.replicate d1 1 ++ ([0, 1] ++ List.replicate e2 0)) := by
      rw [show d1 + 1 + (e2 + 2) = (d1 + (2 + e2)) + 1 by omega, word_succ, hp, word_add,
        hzT, hr2, word_add, hwz, hz2v, hv]
      rfl
    refine ⟨?_, ?_, ?_⟩
    · have h1 : collatzT^[d1 + 1] (n - 1) = z := by rw [Function.iterate_succ_apply, hzT]
      rw [hTn, show d1 + 1 + (e2 + 2) = e2 + (2 + (d1 + 1)) by omega, Function.iterate_add_apply,
        Function.iterate_add_apply, h1, hz2v]
    · rw [hw]; simp
    · rw [hsum, hw]; simp
  · -- `(n - 2) / 3`
    rintro ⟨u3, rfl⟩
    have hm3 : (n - 2) / 3 + 1 = 2 ^ (d1 + 1 + 0) * u3 := by
      have : 1 ≤ 2 ^ (d1 + 1) * u3 := by
        have : 0 < u3 := by
          rcases Nat.eq_zero_or_pos u3 with h | h
          · rw [h] at hu; simp at hu
          · exact h
        exact Nat.one_le_iff_ne_zero.mpr (by positivity)
      rw [show 2 ^ (d1 + 1) * (3 * u3) = 3 * (2 ^ (d1 + 1) * u3) by ring] at hn
      simp
      omega
    obtain ⟨hr1, hr2⟩ := run_odd (d1 + 1) ((n - 2) / 3) 0 u3 hm3
    have hzT : collatzT^[d1 + 1] ((n - 2) / 3) = z := by
      rw [pow_succ] at hr1
      have : 3 ^ d1 * 3 * 2 ^ 0 * u3 = 3 ^ d1 * (3 * u3) := by ring
      omega
    have hw : word ((n - 2) / 3) (d1 + 1 + (e2 + 2)) =
        List.replicate (d1 + 1) 1 ++ ([0, 1] ++ List.replicate e2 0) := by
      rw [show d1 + 1 + (e2 + 2) = (d1 + 1) + (2 + e2) by omega, word_add, hr2, hzT, word_add,
        hwz, hz2v, hv]
    refine ⟨?_, ?_, ?_⟩
    · rw [hTn, show d1 + 1 + (e2 + 2) = e2 + (2 + (d1 + 1)) by omega, Function.iterate_add_apply,
        Function.iterate_add_apply, hzT, hz2v]
    · rw [hw]; simp
    · rw [hsum, hw]; simp


theorem claim : statement := by
  intro e d u he hNd hu n hn hw
  have hu1 : 1 ≤ u := hu.pos
  have hd : e * e + e ≤ d := by
    have h1 : e + 1 < 2 ^ (e + 1) := Nat.lt_two_pow_self
    have h2 : e + 1 ≤ 2 ^ (e + 1) - 1 := by omega
    have h3 : (2 * e + 2) * (e + 1) ≤ N e := Nat.mul_le_mul_left _ h2
    nlinarith
  have hd2 : 2 ≤ d := by nlinarith
  have h4d : 4 ≤ 2 ^ d := by
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ d := Nat.pow_le_pow_right (by norm_num) hd2
  have hpos : 4 ≤ 2 ^ d * u := by nlinarith
  have hn1 : n + 1 = 2 ^ d * u := by omega
  obtain ⟨hY1, -⟩ := run_odd d n 0 u (by simpa using hn1)
  rw [word_add] at hw
  obtain ⟨-, hY0⟩ := List.append_inj hw (by simp [word_length])
  have hY0s : oddSteps (collatzT^[d] n) e = 0 := by rw [oddSteps_eq_sum, hY0]; simp
  have hev := all_even e _ hY0s
  have hstar : 2 ^ e * (collatzT^[d + e] n + 1) + 1 = 3 ^ d * u + 2 ^ e := by
    rw [add_comm d e, Function.iterate_add_apply, hev]; simp at hY1; omega
  refine ⟨?_, fun he2 => ?_, fun he2 h3 => ?_⟩
  · ext m
    simp only [Set.mem_setOf_eq, Set.mem_union, Set.mem_singleton_iff]
    constructor
    · rintro ⟨-, hmn, hm⟩
      rcases subset_part e d u n m he hd hu hn1 hstar hmn hm with h | h | h
      · exact Or.inl (Or.inl h)
      · exact Or.inl (Or.inr h)
      · exact Or.inr h
    · rintro ((rfl | ⟨he2, rfl⟩) | ⟨he2, h3, rfl⟩)
      · exact ⟨by omega, le_refl _, rfl⟩
      · obtain ⟨⟨h1, -, -⟩, -⟩ := cand_facts e d u n he2 hd2 hu hn1 hY0
        exact ⟨by omega, by omega, h1⟩
      · obtain ⟨-, h⟩ := cand_facts e d u n he2 hd2 hu hn1 hY0
        obtain ⟨h1, -, -⟩ := h h3
        have hu3 : 3 ≤ u := Nat.le_of_dvd hu1 h3
        have : 12 ≤ 2 ^ d * u := by nlinarith
        exact ⟨by omega, by omega, h1⟩
  · obtain ⟨⟨-, h1, h2⟩, -⟩ := cand_facts e d u n he2 hd2 hu hn1 hY0
    exact ⟨h1, h2⟩
  · obtain ⟨-, h⟩ := cand_facts e d u n he2 hd2 hu hn1 hY0
    obtain ⟨-, h1, h2⟩ := h h3
    exact ⟨h1, h2⟩

end Collatz.L888
