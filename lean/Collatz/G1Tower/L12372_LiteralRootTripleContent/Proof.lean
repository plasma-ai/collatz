/-
Collatz/G1Tower/L12372_LiteralRootTripleContent/Proof.lean -- proof of
claim L12372.

Wiki claim: wiki/theory/g1_tower/L12372_literal_root_triple_content (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit calculus: the odd/even decomposition of an endpoint and the
  step relations (`block_decomp`, `endpoint_pos`, `endpoint_succ`),
  and the complete prefix identity `C + F_N(2/3) = 2^(N+E_N)(x_N+1)/3^N`
  (`prefix_identity`), with the positivity of the source at `w`.
* Contact algebra: integrality of `3^m P(2/3)` for `deg P <= m`
  (`exists_int_eval`), `S(w) = B_N Q(w)` and `R(w) = -C Q(w)`, the
  degree bound on `S`, and the padded triple `(q, qB/3, -qC/3) =
  (q g0/3) P` (`triple_eq`), whose coefficient `q g0/3` is integral
  because `P` is primitive (`triple_content`).
* Distinct-state bound: the real product formula, the sorted odd-state
  comparison with `2i - 1` (`prod_le_odd`), and the sixth-power
  telescoping (`sixth_power`), giving `C + F_N(w) <= (8 x0/3)(N+1)^(1/6)`
  (`distinct_bound`).
* Asymptotics: the logarithm of the exact weighted-height identity
  against the distinct-state bound (`asymptotic`).
-/
import Collatz.G1Tower.L12372_LiteralRootTripleContent.Statement

namespace Collatz.L12372

open Polynomial

theorem block_decomp {x : ℕ} (hx : 0 < x) :
    2 ^ padicValNat 2 x * (x / 2 ^ padicValNat 2 x) = x ∧
      Odd (x / 2 ^ padicValNat 2 x) := by
  obtain ⟨k, m, hm, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hx.ne'
  have hv : padicValNat 2 (2 ^ k * m) = k := by
    have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
    rw [padicValNat.mul (by positivity) hm.pos.ne', padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by simpa [Nat.odd_iff, Nat.dvd_iff_mod_eq_zero] using hm),
      add_zero]
  rw [hv, Nat.mul_div_cancel_left _ (by positivity)]
  exact ⟨rfl, hm⟩

theorem endpoint_pos {x0 : ℕ} (h0 : 0 < x0) (j : ℕ) : 0 < endpoint x0 j := by
  induction j with
  | zero => simpa [endpoint, state] using h0
  | succ j ih =>
    obtain ⟨k, hk⟩ := (block_decomp ih).2
    have : endpoint x0 (j + 1) = (3 * oddState x0 j + 1) / 2 := rfl
    have hk' : oddState x0 j = 2 * k + 1 := hk
    omega

theorem endpoint_split {x0 : ℕ} (h0 : 0 < x0) (j : ℕ) :
    2 ^ blockLen x0 j * oddState x0 j = endpoint x0 j ∧ Odd (oddState x0 j) :=
  block_decomp (endpoint_pos h0 j)

theorem endpoint_succ {x0 : ℕ} (h0 : 0 < x0) (j : ℕ) :
    2 * endpoint x0 (j + 1) = 3 * oddState x0 j + 1 := by
  obtain ⟨k, hk⟩ := (endpoint_split h0 j).2
  have : endpoint x0 (j + 1) = (3 * oddState x0 j + 1) / 2 := rfl
  omega

theorem evenCount_succ (x0 j : ℕ) :
    evenCount x0 (j + 1) = evenCount x0 j + blockLen x0 j := rfl

theorem evalW_source_succ (x0 j : ℕ) :
    evalW (source x0 (j + 1)) =
      evalW (source x0 j) + (blockCoeff x0 j : ℚ) * (2 / 3 : ℚ) ^ j := by
  simp [evalW, source, Finset.sum_range_succ]

theorem prefix_identity {x0 : ℕ} (h0 : 0 < x0) (j : ℕ) :
    (rootConst x0 : ℚ) + evalW (source x0 j) =
      2 ^ (j + evenCount x0 j) * ((endpoint x0 j : ℚ) + 1) / 3 ^ j := by
  induction j with
  | zero => simp [evalW, source, rootConst, endpoint, evenCount, state]
  | succ j ih =>
    rw [evalW_source_succ, ← add_assoc, ih]
    have h1 : (endpoint x0 j : ℚ) = 2 ^ blockLen x0 j * oddState x0 j := by
      exact_mod_cast (endpoint_split h0 j).1.symm
    have h2 : (2 : ℚ) * endpoint x0 (j + 1) = 3 * oddState x0 j + 1 := by
      exact_mod_cast endpoint_succ h0 j
    have h3 : (endpoint x0 (j + 1) : ℚ) = (3 * oddState x0 j + 1) / 2 := by linarith
    rw [evenCount_succ, h3]
    simp only [blockCoeff, h1]
    push_cast
    simp only [div_pow]
    field_simp
    ring

theorem source_eval_nonneg (x0 N : ℕ) : 0 ≤ evalW (source x0 N) := by
  unfold evalW source
  rw [map_sum]
  refine Finset.sum_nonneg fun j _ => ?_
  simp only [map_mul, aeval_X_pow, eq_intCast, map_intCast]
  refine mul_nonneg ?_ (by positivity)
  unfold blockCoeff
  have : (1 : ℤ) ≤ 2 ^ blockLen x0 j := one_le_pow₀ (by norm_num)
  have h : (0 : ℤ) ≤ 2 ^ evenCount x0 j * (2 ^ blockLen x0 j - 1) :=
    mul_nonneg (by positivity) (by omega)
  exact_mod_cast h

theorem exists_int_eval (p : ℤ[X]) (m : ℕ) (hp : ∀ k, m < k → p.coeff k = 0) :
    ∃ a : ℤ, (a : ℚ) = 3 ^ m * evalW p := by
  have hdeg : p.natDegree < m + 1 := by
    rw [Nat.lt_succ_iff]
    exact natDegree_le_iff_coeff_eq_zero.mpr hp
  refine ⟨∑ i ∈ Finset.range (m + 1), p.coeff i * 2 ^ i * 3 ^ (m - i), ?_⟩
  unfold evalW
  rw [aeval_eq_sum_range' hdeg, Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ m := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
  have : (3 : ℚ) ^ m = 3 ^ i * 3 ^ (m - i) := by rw [← pow_add]; congr 1; omega
  rw [zsmul_eq_mul, div_pow, this]
  field_simp

theorem source_natDegree_le (x0 N : ℕ) : (source x0 N).natDegree ≤ N - 1 := by
  unfold source
  refine natDegree_sum_le_of_forall_le _ _ fun j hj => ?_
  have hj' : j < N := Finset.mem_range.mp hj
  exact (natDegree_C_mul_X_pow_le _ _).trans (by omega)

theorem quotient_vanish {x0 N n : ℕ} (hn : 1 ≤ n) (hnN : n ≤ N) {Q R S : ℤ[X]}
    (h : Contact x0 N n Q R S) : ∀ k, n - 1 < k → S.coeff k = 0 := by
  intro k hk
  obtain ⟨hQ, hR, hE, -, -⟩ := h
  have h1 : (X ^ N * S).coeff (k + N) = S.coeff k := coeff_X_pow_mul _ _ _
  rw [← hE, coeff_sub] at h1
  have hQd : Q.natDegree ≤ n := natDegree_le_of_degree_le hQ
  have h2 : (Q * source x0 N).coeff (k + N) = 0 := by
    refine coeff_eq_zero_of_natDegree_lt ((natDegree_mul_le).trans_lt ?_)
    have := source_natDegree_le x0 N
    omega
  have h3 : R.coeff (k + N) = 0 := by
    refine coeff_eq_zero_of_degree_lt (hR.trans_le ?_)
    exact_mod_cast (by omega : n ≤ k + N)
  rw [h2, h3] at h1
  simpa using h1.symm

theorem g0_dvd_three (x0 N : ℕ) : g0 x0 N ∣ 3 := Nat.gcd_dvd_left _ _

theorem g0_dvd_bound (x0 N : ℕ) : g0 x0 N ∣ bound x0 N :=
  (Nat.gcd_dvd_right _ _).trans (Nat.gcd_dvd_left _ _)

theorem g0_dvd_root (x0 N : ℕ) : g0 x0 N ∣ rootConst x0 :=
  (Nat.gcd_dvd_right _ _).trans (Nat.gcd_dvd_right _ _)

theorem g0_pos (x0 N : ℕ) : 0 < g0 x0 N := Nat.gcd_pos_of_pos_left _ (by norm_num)

theorem dirP_primitive (x0 N : ℕ) :
    Int.gcd (dirP x0 N).1 (Int.gcd (dirP x0 N).2.1 (dirP x0 N).2.2 : ℤ) = 1 := by
  have h1 : Nat.gcd (bound x0 N / g0 x0 N) (rootConst x0 / g0 x0 N) =
      Nat.gcd (bound x0 N) (rootConst x0) / g0 x0 N :=
    Nat.gcd_div (g0_dvd_bound x0 N) (g0_dvd_root x0 N)
  have hd : g0 x0 N ∣ Nat.gcd (bound x0 N) (rootConst x0) :=
    Nat.dvd_gcd (g0_dvd_bound x0 N) (g0_dvd_root x0 N)
  have h2 := Nat.gcd_div (g0_dvd_three x0 N) hd
  have h3 : Nat.gcd 3 (Nat.gcd (bound x0 N) (rootConst x0)) / g0 x0 N = 1 :=
    Nat.div_self (g0_pos x0 N)
  rw [h3] at h2
  simp only [dirP]
  rw [Int.gcd_neg]
  simp only [Int.gcd_natCast_natCast, h1]
  exact h2

theorem g0_cases (x0 N : ℕ) : g0 x0 N = 1 ∨ g0 x0 N = 3 :=
  (Nat.dvd_prime Nat.prime_three).mp (g0_dvd_three x0 N)

theorem triple_alg (x0 N : ℕ) (q b c : ℤ) (hb : 3 * b = q * (bound x0 N : ℤ))
    (hc : 3 * c = -(q * (rootConst x0 : ℤ))) :
    ∃ k : ℤ, q = k * (dirP x0 N).1 ∧ b = k * (dirP x0 N).2.1 ∧ c = k * (dirP x0 N).2.2 ∧
      Int.gcd q (Int.gcd b c : ℤ) = k.natAbs ∧ k.natAbs * 3 = g0 x0 N * q.natAbs := by
  have hprim := dirP_primitive x0 N
  have key : ∀ k : ℤ, q = k * (dirP x0 N).1 → b = k * (dirP x0 N).2.1 →
      c = k * (dirP x0 N).2.2 → k.natAbs * 3 = g0 x0 N * q.natAbs →
      ∃ k : ℤ, q = k * (dirP x0 N).1 ∧ b = k * (dirP x0 N).2.1 ∧ c = k * (dirP x0 N).2.2 ∧
        Int.gcd q (Int.gcd b c : ℤ) = k.natAbs ∧ k.natAbs * 3 = g0 x0 N * q.natAbs := by
    intro k h1 h2 h3 h4
    refine ⟨k, h1, h2, h3, ?_, h4⟩
    rw [h1, h2, h3]
    rw [Int.gcd_eq_natAbs] at hprim ⊢
    simp only [Int.gcd_eq_natAbs, Int.natAbs_mul, Int.natAbs_natCast] at hprim ⊢
    rw [Nat.gcd_mul_left, Nat.gcd_mul_left]
    rw [hprim, mul_one]
  have hB3 : (3 : ℤ) ∣ q * (bound x0 N : ℤ) := ⟨b, by omega⟩
  have hC3 : (3 : ℤ) ∣ q * (rootConst x0 : ℤ) := ⟨-c, by omega⟩
  rcases g0_cases x0 N with hG | hG
  · -- g0 = 1: three divides q
    have hq : (3 : ℤ) ∣ q := by
      by_cases hB : 3 ∣ bound x0 N
      · have hC : ¬ 3 ∣ rootConst x0 := fun hC => by
          have : 3 ∣ g0 x0 N := Nat.dvd_gcd dvd_rfl (Nat.dvd_gcd hB hC)
          rw [hG] at this
          omega
        refine (Int.prime_three.dvd_or_dvd hC3).resolve_right fun h => hC ?_
        exact_mod_cast h
      · refine (Int.prime_three.dvd_or_dvd hB3).resolve_right fun h => hB ?_
        exact_mod_cast h
    obtain ⟨k, hk⟩ := hq
    refine key k ?_ ?_ ?_ ?_
    · simp [dirP, hG, hk, mul_comm]
    · have : 3 * b = 3 * (k * (bound x0 N : ℤ)) := by rw [hb, hk]; ring
      simp only [dirP, hG]
      simpa using (mul_left_cancel₀ (by norm_num) this)
    · have : 3 * c = 3 * (k * -(rootConst x0 : ℤ)) := by rw [hc, hk]; ring
      simp only [dirP, hG]
      simpa using (mul_left_cancel₀ (by norm_num) this)
    · rw [hk, hG, Int.natAbs_mul]
      simp [mul_comm]
  · -- g0 = 3: three divides both the boundary and the root constant
    obtain ⟨B', hB'⟩ : 3 ∣ bound x0 N := hG ▸ g0_dvd_bound x0 N
    obtain ⟨C', hC'⟩ : 3 ∣ rootConst x0 := hG ▸ g0_dvd_root x0 N
    refine key q ?_ ?_ ?_ ?_
    · simp [dirP, hG]
    · have : 3 * b = 3 * (q * (B' : ℤ)) := by rw [hb, hB']; push_cast; ring
      simp only [dirP, hG, hB']
      simpa using (mul_left_cancel₀ (by norm_num) this)
    · have : 3 * c = 3 * (q * -(C' : ℤ)) := by rw [hc, hC']; push_cast; ring
      simp only [dirP, hG, hC']
      simpa using (mul_left_cancel₀ (by norm_num) this)
    · rw [hG]
      ring

theorem bound_cast {x0 : ℕ} (h0 : 0 < x0) (N : ℕ) :
    (bound x0 N : ℚ) = (3 / 2 : ℚ) ^ N * ((rootConst x0 : ℚ) + evalW (source x0 N)) := by
  rw [prefix_identity h0 N]
  unfold bound
  push_cast
  rw [div_pow, pow_add]
  field_simp

theorem root_le_bound {x0 : ℕ} (h0 : 0 < x0) (N : ℕ) : rootConst x0 ≤ bound x0 N := by
  have h : (rootConst x0 : ℚ) ≤ bound x0 N := by
    rw [bound_cast h0 N]
    have h1 : (1 : ℚ) ≤ (3 / 2 : ℚ) ^ N := one_le_pow₀ (by norm_num)
    have h2 := source_eval_nonneg x0 N
    have h3 : (0 : ℚ) ≤ rootConst x0 := by positivity
    nlinarith
  exact_mod_cast h

theorem one_le_bound (x0 N : ℕ) : 1 ≤ bound x0 N := by
  unfold bound
  exact Nat.mul_pos (by positivity) (Nat.succ_pos _)

theorem contact_eval {x0 N n : ℕ} (h0 : 0 < x0) {Q R S : ℤ[X]}
    (h : Contact x0 N n Q R S) :
    evalW S = (bound x0 N : ℚ) * evalW Q ∧
      evalW R = -((rootConst x0 : ℚ) * evalW Q) := by
  obtain ⟨-, -, hE, hR, -⟩ := h
  have hR' : evalW R = -((rootConst x0 : ℚ) * evalW Q) := by linarith
  refine ⟨?_, hR'⟩
  have h1 := congrArg (aeval (2 / 3 : ℚ)) hE
  simp only [map_sub, map_mul, aeval_X_pow] at h1
  change evalW Q * evalW (source x0 N) - evalW R = (2 / 3 : ℚ) ^ N * evalW S at h1
  have h2 : (2 / 3 : ℚ) ^ N * evalW S =
      (2 / 3 : ℚ) ^ N * ((bound x0 N : ℚ) * evalW Q) := by
    rw [← h1, hR', bound_cast h0 N]
    have : (2 / 3 : ℚ) ^ N * (3 / 2) ^ N = 1 := by
      rw [← mul_pow]; norm_num
    linear_combination (-(evalW Q) * ((rootConst x0 : ℚ) + evalW (source x0 N))) * this
  exact mul_left_cancel₀ (by positivity) h2

theorem L3_eq {x0 : ℕ} (h0 : 0 < x0) (N : ℕ) :
    L3 (dirP x0 N) = 3 * ((bound x0 N / g0 x0 N : ℕ) : ℤ) := by
  have h1 := root_le_bound h0 N
  have h2 := one_le_bound x0 N
  rcases g0_cases x0 N with hG | hG
  · simp only [L3, dirP, hG, Nat.div_one]
    push_cast
    simp only [abs_neg, Int.abs_eq_natAbs]
    omega
  · have h3 := g0_dvd_bound x0 N
    have h4 := g0_dvd_root x0 N
    rw [hG] at h3 h4
    simp only [L3, dirP, hG]
    push_cast
    simp only [abs_neg, Int.abs_eq_natAbs]
    omega

theorem triple_content {x0 N n : ℕ} (h0 : 0 < x0) (hn : 1 ≤ n) (hnN : n ≤ N)
    {Q R S : ℤ[X]} (h : Contact x0 N n Q R S) : TripleContent x0 N n Q R S := by
  obtain ⟨hSE, hRE⟩ := contact_eval h0 h
  have hQ0 : evalW Q ≠ 0 := h.2.2.2.2
  obtain ⟨q, hq⟩ := exists_int_eval Q n fun k hk =>
    coeff_eq_zero_of_degree_lt (h.1.trans_lt (by exact_mod_cast hk))
  obtain ⟨c, hc⟩ := exists_int_eval R (n - 1) fun k hk =>
    coeff_eq_zero_of_degree_lt (h.2.1.trans_le (by exact_mod_cast (by omega : n ≤ k)))
  obtain ⟨b, hb⟩ := exists_int_eval S (n - 1) (quotient_vanish hn hnN h)
  have hn3 : (3 : ℚ) ^ n = 3 * 3 ^ (n - 1) := by
    rw [← pow_succ']; congr 1; omega
  have hb3 : 3 * b = q * (bound x0 N : ℤ) := by
    have : ((3 * b : ℤ) : ℚ) = ((q * (bound x0 N : ℤ) : ℤ) : ℚ) := by
      push_cast; rw [hb, hq, hSE, hn3]; ring
    exact_mod_cast this
  have hc3 : 3 * c = -(q * (rootConst x0 : ℤ)) := by
    have : ((3 * c : ℤ) : ℚ) = ((-(q * (rootConst x0 : ℤ)) : ℤ) : ℚ) := by
      push_cast; rw [hc, hq, hRE, hn3]; ring
    exact_mod_cast this
  obtain ⟨k, hk1, hk2, hk3, hgcd, hk4⟩ := triple_alg x0 N q b c hb3 hc3
  have hr : (3 : ℚ) ^ n * evalW R = ((3 * c : ℤ) : ℚ) := by
    push_cast; rw [hc, hn3]; ring
  unfold TripleContent
  dsimp only
  rw [← hq, ← hb, ← hc, hr]
  have hcont : content (q : ℚ) (b : ℚ) (c : ℚ) = k.natAbs := by
    simp [content, hgcd]
  rw [hcont]
  have hk1' : (q : ℚ) = (k : ℚ) * ((dirP x0 N).1 : ℚ) := by exact_mod_cast hk1
  have hk2' : (b : ℚ) = (k : ℚ) * ((dirP x0 N).2.1 : ℚ) := by exact_mod_cast hk2
  have hk3' : (c : ℚ) = (k : ℚ) * ((dirP x0 N).2.2 : ℚ) := by exact_mod_cast hk3
  have hk4' : (k.natAbs : ℚ) * 3 = (g0 x0 N : ℚ) * (q.natAbs : ℚ) := by exact_mod_cast hk4
  have hG0 : (0 : ℚ) < g0 x0 N := by exact_mod_cast g0_pos x0 N
  have hL3 : (L3 (dirP x0 N) : ℚ) = 3 * ((bound x0 N : ℚ) / (g0 x0 N : ℚ)) := by
    rw [L3_eq h0 N]
    simp only [Int.cast_mul, Int.cast_natCast, Int.cast_ofNat]
    rw [Nat.cast_div (g0_dvd_bound x0 N) hG0.ne']
  refine ⟨⟨Rat.den_intCast _, Rat.den_intCast _, Rat.den_intCast _, Rat.den_intCast _⟩, dirP_primitive x0 N, ?_, ?_, ?_, ?_⟩
  · rcases le_total 0 k with hk | hk
    · have hkq : ((k.natAbs : ℕ) : ℚ) = k := by
        simp [abs_of_nonneg hk]
      left
      rw [hkq]
      exact ⟨hk1', hk2', hk3'⟩
    · have hkq : ((k.natAbs : ℕ) : ℚ) = -k := by
        simp [abs_of_nonpos hk]
      right
      rw [hkq]
      refine ⟨?_, ?_, ?_⟩ <;> linarith
  · have hgq : Int.gcd (q : ℚ).num ((3 * c : ℤ) : ℚ).num = q.natAbs := by
      rw [Rat.num_intCast, Rat.num_intCast, hc3, Int.gcd_neg, Int.gcd_eq_natAbs]
      simp [Int.natAbs_mul]
    rw [hgq]
    field_simp
    linarith
  · have hB1 : (1 : ℚ) ≤ bound x0 N := by exact_mod_cast one_le_bound x0 N
    have hBC : (rootConst x0 : ℚ) ≤ bound x0 N := by exact_mod_cast root_le_bound h0 N
    have hQpos : 0 < |evalW Q| := abs_pos.mpr hQ0
    have hM : evalMax Q R S = (bound x0 N : ℚ) * |evalW Q| := by
      unfold evalMax
      rw [hSE, hRE, abs_mul, abs_neg, abs_mul, Nat.abs_cast, Nat.abs_cast]
      have h1 : (rootConst x0 : ℚ) * |evalW Q| ≤ (bound x0 N : ℚ) * |evalW Q| :=
        mul_le_mul_of_nonneg_right hBC hQpos.le
      rw [max_eq_left h1, max_eq_right]
      nlinarith
    have hqabs : (q.natAbs : ℚ) = 3 ^ n * |evalW Q| := by
      rw [Nat.cast_natAbs, Int.cast_abs, hq, abs_mul, abs_of_nonneg (by positivity)]
    rw [hM, hL3]
    have hBpos : (0 : ℚ) < bound x0 N := by linarith
    have : (k.natAbs : ℚ) = (g0 x0 N : ℚ) * (3 ^ n * |evalW Q|) / 3 := by
      rw [← hqabs]; linarith
    rw [this]
    field_simp
  · rw [hL3, bound_cast h0 N]
    field_simp

/-- The factor `1 + 1/(3 o)` of the real trajectory identity at the odd
number `o = 2 i + 1`. -/
noncomputable def oddFactor (i : ℕ) : ℚ := 1 + 1 / (3 * (2 * (i : ℚ) + 1))

theorem oddFactor_pos (i : ℕ) : 0 < oddFactor i := by unfold oddFactor; positivity

theorem sixth_power (N : ℕ) (hN : 1 ≤ N) :
    (∏ i ∈ Finset.range N, oddFactor i) ^ 6 ≤ (4 / 3 : ℚ) ^ 6 * N := by
  induction N, hN using Nat.le_induction with
  | base => norm_num [oddFactor]
  | succ N hN ih =>
    rw [Finset.prod_range_succ, mul_pow]
    have hNq : (1 : ℚ) ≤ N := by exact_mod_cast hN
    have hf : oddFactor N ^ 6 * N ≤ (N + 1 : ℚ) := by
      have : oddFactor N = (6 * N + 4) / (6 * N + 3) := by
        unfold oddFactor; field_simp; ring
      rw [this, div_pow, div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
      have : (N + 1 : ℚ) * (6 * N + 3) ^ 6 - (6 * N + 4) ^ 6 * N =
          729 + 5381 * N + 15624 * N ^ 2 + 22140 * N ^ 3 + 15120 * N ^ 4 + 3888 * N ^ 5 := by
        ring
      have h2 : (0 : ℚ) < 729 + 5381 * N + 15624 * N ^ 2 + 22140 * N ^ 3 + 15120 * N ^ 4
          + 3888 * N ^ 5 := by positivity
      linarith
    have hfp : 0 ≤ oddFactor N ^ 6 := by have := oddFactor_pos N; positivity
    push_cast
    nlinarith [mul_le_mul_of_nonneg_right ih hfp]

theorem card_le_of_odd_lt {A : Finset ℕ} {m : ℕ} (hA : ∀ a ∈ A, Odd a ∧ a < m) (hm : Odd m) :
    2 * A.card + 1 ≤ m := by
  obtain ⟨s, hs⟩ := hm
  have : A.card ≤ (Finset.range s).card := by
    refine Finset.card_le_card_of_injOn (fun a => a / 2) (fun a ha => ?_) (fun a ha b hb hab => ?_)
    · obtain ⟨⟨t, ht⟩, hlt⟩ := hA a ha
      simp only [Finset.coe_range, Set.mem_Iio]
      omega
    · obtain ⟨⟨t, ht⟩, -⟩ := hA a ha
      obtain ⟨⟨u, hu⟩, -⟩ := hA b hb
      simp only at hab
      omega
  simp only [Finset.card_range] at this
  omega

theorem prod_le_odd (A : Finset ℕ) (hA : ∀ a ∈ A, Odd a) :
    ∏ a ∈ A, (1 + 1 / (3 * (a : ℚ))) ≤ ∏ i ∈ Finset.range A.card, oddFactor i := by
  induction A using Finset.induction_on_max with
  | empty => simp
  | insert m A' hlt ih =>
    have hm : m ∉ A' := fun h => lt_irrefl _ (hlt m h)
    rw [Finset.prod_insert hm, Finset.card_insert_of_notMem hm, Finset.prod_range_succ,
      mul_comm (∏ i ∈ Finset.range A'.card, oddFactor i)]
    have hodd : ∀ a ∈ A', Odd a := fun a ha => hA a (Finset.mem_insert_of_mem ha)
    have hmo : Odd m := hA m (Finset.mem_insert_self _ _)
    have hc := card_le_of_odd_lt (A := A') (m := m) (fun a ha => ⟨hodd a ha, hlt a ha⟩) hmo
    have h1 : (1 + 1 / (3 * (m : ℚ))) ≤ oddFactor A'.card := by
      unfold oddFactor
      have hc' : (2 * (A'.card : ℚ) + 1) ≤ m := by exact_mod_cast hc
      have : (0 : ℚ) < 2 * (A'.card : ℚ) + 1 := by positivity
      gcongr
    have h2 := ih hodd
    have h3 : 0 ≤ ∏ a ∈ A', (1 + 1 / (3 * (a : ℚ))) :=
      Finset.prod_nonneg fun a _ => by positivity
    exact mul_le_mul h1 h2 h3 (oddFactor_pos _).le

theorem trajectory_identity {x0 : ℕ} (h0 : 0 < x0) (N : ℕ) :
    (endpoint x0 N : ℚ) * 2 ^ (N + evenCount x0 N) =
      x0 * 3 ^ N * ∏ j ∈ Finset.range N, (1 + 1 / (3 * (oddState x0 j : ℚ))) := by
  induction N with
  | zero => simp [endpoint, evenCount, state]
  | succ N ih =>
    rw [Finset.prod_range_succ, evenCount_succ]
    have h1 : (endpoint x0 N : ℚ) = 2 ^ blockLen x0 N * oddState x0 N := by
      exact_mod_cast (endpoint_split h0 N).1.symm
    have h2 : (2 : ℚ) * endpoint x0 (N + 1) = 3 * oddState x0 N + 1 := by
      exact_mod_cast endpoint_succ h0 N
    have h3 : (endpoint x0 (N + 1) : ℚ) = (3 * oddState x0 N + 1) / 2 := by linarith
    have hodd : (0 : ℚ) < oddState x0 N := by
      exact_mod_cast (endpoint_split h0 N).2.pos
    generalize ∏ j ∈ Finset.range N, (1 + 1 / (3 * (oddState x0 j : ℚ))) = T at ih ⊢
    rw [h1] at ih
    rw [h3]
    have : (N + 1 + (evenCount x0 N + blockLen x0 N) : ℕ) =
        (N + evenCount x0 N) + blockLen x0 N + 1 := by ring
    rw [this]
    simp only [pow_succ, pow_add] at ih ⊢
    field_simp
    linear_combination ih

theorem oddState_odd {x0 : ℕ} (h0 : 0 < x0) (j : ℕ) : Odd (oddState x0 j) :=
  (endpoint_split h0 j).2

theorem distinct_sixth {x0 N : ℕ} (h0 : 0 < x0) (hN : 1 ≤ N) (hd : Distinct x0 N) :
    ((rootConst x0 : ℚ) + evalW (source x0 N)) ^ 6 ≤ (8 * (x0 : ℚ) / 3) ^ 6 * (N + 1) := by
  set T : ℚ := ∏ j ∈ Finset.range N, (1 + 1 / (3 * (oddState x0 j : ℚ))) with hT
  have hinj : Set.InjOn (oddState x0) (Finset.range N : Set ℕ) := fun i hi j hj hij => by
    by_contra hne
    exact hd i j (Finset.mem_range.mp hi) (Finset.mem_range.mp hj) hne hij
  have hcard : ((Finset.range N).image (oddState x0)).card = N := by
    rw [Finset.card_image_of_injOn hinj, Finset.card_range]
  have h1 : T ≤ ∏ i ∈ Finset.range N, oddFactor i := by
    have := prod_le_odd ((Finset.range N).image (oddState x0)) (by
      intro a ha
      obtain ⟨j, -, rfl⟩ := Finset.mem_image.mp ha
      exact oddState_odd h0 j)
    rw [hcard, Finset.prod_image hinj] at this
    exact this
  have hTpos : 0 ≤ T := Finset.prod_nonneg fun j _ => by positivity
  have h2 := sixth_power N hN
  have hxN : (0 : ℚ) < endpoint x0 N := by exact_mod_cast endpoint_pos h0 N
  have hx0 : (0 : ℚ) < x0 := by exact_mod_cast h0
  have h3 := trajectory_identity h0 N
  have h4 := prefix_identity h0 N
  rw [← hT] at h3
  have h5 : ((rootConst x0 : ℚ) + evalW (source x0 N)) * endpoint x0 N =
      ((endpoint x0 N : ℚ) + 1) * x0 * T := by
    rw [h4]
    field_simp
    linear_combination h3
  have h6 : (rootConst x0 : ℚ) + evalW (source x0 N) ≤ 2 * x0 * T := by
    refine le_of_mul_le_mul_right ?_ hxN
    rw [h5]
    have : (1 : ℚ) ≤ endpoint x0 N := by exact_mod_cast endpoint_pos h0 N
    have h7 : 0 ≤ (x0 : ℚ) * T := by positivity
    nlinarith
  have hCF : 0 ≤ (rootConst x0 : ℚ) + evalW (source x0 N) := by
    have := source_eval_nonneg x0 N
    positivity
  calc ((rootConst x0 : ℚ) + evalW (source x0 N)) ^ 6 ≤ (2 * x0 * T) ^ 6 :=
        pow_le_pow_left₀ hCF h6 6
    _ = 2 ^ 6 * (x0 : ℚ) ^ 6 * T ^ 6 := by ring
    _ ≤ 2 ^ 6 * (x0 : ℚ) ^ 6 * ((4 / 3 : ℚ) ^ 6 * N) := by
        gcongr
        exact (pow_le_pow_left₀ hTpos h1 6).trans h2
    _ ≤ (8 * (x0 : ℚ) / 3) ^ 6 * (N + 1) := by
        have : (0 : ℚ) ≤ (x0 : ℚ) ^ 6 := by positivity
        have h8 : (N : ℚ) ≤ N + 1 := by linarith
        calc 2 ^ 6 * (x0 : ℚ) ^ 6 * ((4 / 3 : ℚ) ^ 6 * N)
            = (8 * (x0 : ℚ) / 3) ^ 6 * N := by ring
          _ ≤ (8 * (x0 : ℚ) / 3) ^ 6 * (N + 1) := by gcongr

theorem distinct_bound {x0 N : ℕ} (h0 : 0 < x0) (hN : 1 ≤ N) (hd : Distinct x0 N) :
    (((rootConst x0 : ℚ) + evalW (source x0 N) : ℚ) : ℝ) ≤
      8 * (x0 : ℝ) / 3 * ((N : ℝ) + 1) ^ ((1 : ℝ) / 6) := by
  have h := distinct_sixth h0 hN hd
  have h' := (Rat.cast_le (K := ℝ)).mpr h
  have hy : (((N : ℝ) + 1) ^ ((1 : ℝ) / 6)) ^ 6 = (N : ℝ) + 1 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]
    norm_num
  refine le_of_pow_le_pow_left₀ (by norm_num : (6 : ℕ) ≠ 0) (by positivity) ?_
  rw [mul_pow, hy]
  push_cast at h' ⊢
  exact h'

theorem L3_pos {x0 : ℕ} (h0 : 0 < x0) (N : ℕ) : 0 < (L3 (dirP x0 N) : ℚ) := by
  rw [L3_eq h0 N]
  have : 0 < bound x0 N / g0 x0 N :=
    Nat.div_pos (Nat.le_of_dvd (one_le_bound x0 N) (g0_dvd_bound x0 N)) (g0_pos x0 N)
  have h : (0 : ℤ) < 3 * ((bound x0 N / g0 x0 N : ℕ) : ℤ) := by
    have : (0 : ℤ) < ((bound x0 N / g0 x0 N : ℕ) : ℤ) := by exact_mod_cast this
    linarith
  exact_mod_cast h

theorem L3_formula {x0 : ℕ} (h0 : 0 < x0) (N : ℕ) :
    (L3 (dirP x0 N) : ℚ) =
      3 / (g0 x0 N : ℚ) * (3 / 2 : ℚ) ^ N * ((rootConst x0 : ℚ) + evalW (source x0 N)) := by
  have hG0 : (0 : ℚ) < g0 x0 N := by exact_mod_cast g0_pos x0 N
  rw [L3_eq h0 N]
  simp only [Int.cast_mul, Int.cast_natCast, Int.cast_ofNat]
  rw [Nat.cast_div (g0_dvd_bound x0 N) hG0.ne', bound_cast h0 N]
  ring

theorem log_L3_le {x0 N : ℕ} (h0 : 0 < x0) (hN : 1 ≤ N) (hd : Distinct x0 N) :
    Real.log (((L3 (dirP x0 N) : ℚ)) : ℝ) ≤
      Real.log 3 + N * (Real.log 3 - Real.log 2) + Real.log (8 * (x0 : ℝ) / 3) +
        (1 / 6) * Real.log ((N : ℝ) + 1) := by
  have hCF := distinct_bound h0 hN hd
  have hCFpos : (0 : ℝ) < (((rootConst x0 : ℚ) + evalW (source x0 N) : ℚ) : ℝ) := by
    have := source_eval_nonneg x0 N
    have h : (0 : ℚ) < (rootConst x0 : ℚ) + evalW (source x0 N) := by
      have : (0 : ℚ) < rootConst x0 := by unfold rootConst; positivity
      linarith
    exact_mod_cast h
  have hG : (1 : ℝ) ≤ g0 x0 N := by exact_mod_cast g0_pos x0 N
  have hform : (((L3 (dirP x0 N) : ℚ)) : ℝ) =
      3 / (g0 x0 N : ℝ) * (3 / 2 : ℝ) ^ N *
        (((rootConst x0 : ℚ) + evalW (source x0 N) : ℚ) : ℝ) := by
    rw [L3_formula h0 N]
    push_cast
    ring
  have hx0 : (0 : ℝ) < x0 := by exact_mod_cast h0
  have hy : (0 : ℝ) < ((N : ℝ) + 1) ^ ((1 : ℝ) / 6) := by positivity
  have hle : (((L3 (dirP x0 N) : ℚ)) : ℝ) ≤
      3 * (3 / 2 : ℝ) ^ N * (8 * (x0 : ℝ) / 3 * ((N : ℝ) + 1) ^ ((1 : ℝ) / 6)) := by
    rw [hform]
    have h1 : 3 / (g0 x0 N : ℝ) ≤ 3 := by
      rw [div_le_iff₀ (by linarith)]; linarith
    have h2 : (0 : ℝ) ≤ (3 / 2 : ℝ) ^ N := by positivity
    calc 3 / (g0 x0 N : ℝ) * (3 / 2 : ℝ) ^ N *
          (((rootConst x0 : ℚ) + evalW (source x0 N) : ℚ) : ℝ)
        ≤ 3 * (3 / 2 : ℝ) ^ N * (((rootConst x0 : ℚ) + evalW (source x0 N) : ℚ) : ℝ) := by
          gcongr
      _ ≤ _ := by gcongr
  have hpos : (0 : ℝ) < (((L3 (dirP x0 N) : ℚ)) : ℝ) := by exact_mod_cast L3_pos h0 N
  refine (Real.log_le_log hpos hle).trans (le_of_eq ?_)
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_div (by norm_num)
    (by norm_num), Real.log_rpow (by positivity)]
  ring

theorem asymptotic {x0 : ℕ} (h0 : 0 < x0) (d : ℕ) :
    ∃ K : ℝ, ∀ N n : ℕ, 1 ≤ n → n ≤ N → |(N : ℤ) - 2 * n| ≤ d → Distinct x0 N →
      ∀ Q R S : ℤ[X], Contact x0 N n Q R S →
      (2 - Real.logb 2 3) * n - K * Real.log ((n : ℝ) + 1) ≤
        Real.logb 2 (((content (3 ^ n * evalW Q) (3 ^ (n - 1) * evalW S)
          (3 ^ (n - 1) * evalW R) : ℕ) : ℚ) / evalMax Q R S : ℚ) := by
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hl3 : Real.log 2 < Real.log 3 := Real.log_lt_log (by norm_num) (by norm_num)
  have hx0 : (1 : ℝ) ≤ x0 := by exact_mod_cast h0
  have hlx : 0 ≤ Real.log (8 * (x0 : ℝ) / 3) := Real.log_nonneg (by linarith)
  have hld : 0 ≤ Real.log ((d : ℝ) + 2) := by
    have : (0 : ℝ) ≤ d := by positivity
    exact Real.log_nonneg (by linarith)
  set A : ℝ := Real.log 3 + d * (Real.log 3 - Real.log 2) + Real.log (8 * (x0 : ℝ) / 3) +
    (1 / 6) * Real.log ((d : ℝ) + 2) with hA
  have hA0 : 0 ≤ A := by
    have : 0 ≤ (d : ℝ) * (Real.log 3 - Real.log 2) :=
      mul_nonneg (by positivity) (by linarith)
    have : 0 < Real.log 3 := by linarith
    rw [hA]; positivity
  refine ⟨(A / Real.log 2 + 1 / 6) / Real.log 2, ?_⟩
  intro N n hn hnN hNd hdist Q R S hc
  have hN : 1 ≤ N := hn.trans hnN
  obtain ⟨-, -, -, -, hrat, -⟩ := triple_content h0 hn hnN hc
  have hrat' : (((content (3 ^ n * evalW Q) (3 ^ (n - 1) * evalW S)
      (3 ^ (n - 1) * evalW R) : ℕ) : ℚ) / evalMax Q R S : ℚ) =
      3 ^ n / (L3 (dirP x0 N) : ℚ) := hrat
  rw [hrat']
  have hL3 := log_L3_le h0 hN hdist
  have hL3pos : (0 : ℝ) < (((L3 (dirP x0 N) : ℚ)) : ℝ) := by exact_mod_cast L3_pos h0 N
  push_cast at hL3 hL3pos
  have hlog : Real.log (((3 ^ n / (L3 (dirP x0 N) : ℚ) : ℚ)) : ℝ) =
      n * Real.log 3 - Real.log (L3 (dirP x0 N) : ℝ) := by
    push_cast
    rw [Real.log_div (by positivity) hL3pos.ne', Real.log_pow]
  have hNd' : (N : ℝ) ≤ 2 * n + d := by
    have h1 : (N : ℤ) - 2 * n ≤ d := (le_abs_self _).trans hNd
    have h2 : (N : ℤ) ≤ 2 * n + d := by linarith
    exact_mod_cast h2
  have hlogN : Real.log ((N : ℝ) + 1) ≤ Real.log ((d : ℝ) + 2) + Real.log ((n : ℝ) + 1) := by
    rw [← Real.log_mul (by positivity) (by positivity)]
    refine Real.log_le_log (by positivity) ?_
    have : (1 : ℝ) ≤ n := by exact_mod_cast hn
    have : (0 : ℝ) ≤ d := by positivity
    nlinarith
  have hn2 : Real.log 2 ≤ Real.log ((n : ℝ) + 1) := by
    refine Real.log_le_log (by norm_num) ?_
    have : (1 : ℝ) ≤ n := by exact_mod_cast hn
    linarith
  have hNl : (N : ℝ) * (Real.log 3 - Real.log 2) ≤ (2 * n + d) * (Real.log 3 - Real.log 2) :=
    mul_le_mul_of_nonneg_right hNd' (by linarith)
  have hAt : A ≤ A / Real.log 2 * Real.log ((n : ℝ) + 1) := by
    calc A = A / Real.log 2 * Real.log 2 := by field_simp
      _ ≤ _ := mul_le_mul_of_nonneg_left hn2 (by positivity)
  unfold Real.logb
  rw [hlog]
  have e : ((2 - Real.log 3 / Real.log 2) * n -
      (A / Real.log 2 + 1 / 6) / Real.log 2 * Real.log ((n : ℝ) + 1)) * Real.log 2 =
      (2 * Real.log 2 - Real.log 3) * n -
        (A / Real.log 2 + 1 / 6) * Real.log ((n : ℝ) + 1) := by
    field_simp
  rw [le_div_iff₀ hl2, e]
  nlinarith

theorem claim : statement :=
  ⟨fun _ _ h0 hN hd => distinct_bound h0 hN hd,
    fun _ _ _ h0 hn hnN _ _ _ hc => triple_content h0 hn hnN hc,
    fun _ d h0 => asymptotic h0 d⟩

end Collatz.L12372
