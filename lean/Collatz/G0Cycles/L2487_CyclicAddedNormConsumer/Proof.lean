/-
Collatz/G0Cycles/L2487_CyclicAddedNormConsumer/Proof.lean -- proof of
claim L2487.

Wiki claim: wiki/theory/g0_cycles/L2487_cyclic_added_norm_consumer (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The cyclic prefix sums shift by one letter per phase and total `E`
  over a full period (`prefixSum_succ_phase`, `prefixSum_K`); this gives
  the transport identity `2^e_j P_(j+1) = X P_j - F0` (`transport_all`)
  and the direct expansion of `F1`.
* `P_j` is monic of degree `K - 1` and `F1` has degree `K + 1`
  (`pencil_monic`, `natDegree_F1`). Modulo three `F1 = X^(K+1)` and
  `P_j(0)` is a power of two, so `R_j` is a power of two to the `K + 1`
  modulo three (`res_cast_three`): `R_j` is nonzero and prime to three
  (`res_not_dvd_three`); taking odd parts gives `C_cyc` positive and
  coprime to six.
* Evaluating the transport identity at three gives
  `2^e_j N_(j+1) = 3 N_j + D` (`eval_transport`); with `D` coprime to six,
  `g = gcd(D, N_0)` divides every `N_j` (`gcd_dvd_eval`). The integral
  Bezout identity of the resultant, evaluated at three, shows `g` divides
  each `R_j` (`gcd_dvd_res`), hence each odd part and `C_cyc`.
* A closed integral row system `2^e_j y_(j+1) = 3 y_j + 1` iterates to
  `D y_0 = N_0` (`iterate_rows`), so `|D| = g` divides `C_cyc`.
-/
import Collatz.G0Cycles.L2487_CyclicAddedNormConsumer.Statement

open Polynomial

namespace Collatz.L2487

theorem prefixSum_zero (K : ℕ) (e : ℕ → ℕ) (j : ℕ) : prefixSum K e j 0 = 0 := by
  simp [prefixSum]

theorem prefixSum_succ_phase (K : ℕ) (e : ℕ → ℕ) (j i : ℕ) :
    prefixSum K e (j + 1) i + e (j % K) = prefixSum K e j (i + 1) := by
  have h : prefixSum K e j (i + 1) =
      ∑ l ∈ Finset.range i, e ((j + (l + 1)) % K) + e ((j + 0) % K) :=
    Finset.sum_range_succ' _ _
  rw [h, add_zero]
  unfold prefixSum
  congr 1
  refine Finset.sum_congr rfl fun l _ => ?_
  congr 2
  ring

theorem prefixSum_K (K : ℕ) (e : ℕ → ℕ) (j : ℕ) : prefixSum K e j K = totalE K e := by
  induction j with
  | zero =>
    unfold prefixSum totalE
    refine Finset.sum_congr rfl fun l hl => ?_
    rw [zero_add, Nat.mod_eq_of_lt (Finset.mem_range.1 hl)]
  | succ j ih =>
    have h1 := prefixSum_succ_phase K e j K
    have h2 : prefixSum K e j (K + 1) = prefixSum K e j K + e (j % K) := by
      unfold prefixSum
      rw [Finset.sum_range_succ, Nat.add_mod_right]
    omega

theorem transport_all (K : ℕ) (e : ℕ → ℕ) (hK : 1 ≤ K) (j : ℕ) :
    C ((2 : ℤ) ^ e (j % K)) * pencil K e (j + 1) = X * pencil K e j - F0 K e := by
  obtain ⟨k, rfl⟩ : ∃ k, K = k + 1 := ⟨K - 1, by omega⟩
  have hL : C ((2 : ℤ) ^ e (j % (k + 1))) * pencil (k + 1) e (j + 1) =
      ∑ i ∈ Finset.range k, C ((2 : ℤ) ^ prefixSum (k + 1) e j (i + 1)) * X ^ (k - i) +
        C ((2 : ℤ) ^ totalE (k + 1) e) := by
    unfold pencil
    rw [Finset.mul_sum, Finset.sum_range_succ]
    congr 1
    · refine Finset.sum_congr rfl fun i _ => ?_
      rw [← mul_assoc, ← C_mul, ← pow_add, add_comm (e _), prefixSum_succ_phase]
      congr 3
    · rw [← mul_assoc, ← C_mul, ← pow_add, add_comm (e _), prefixSum_succ_phase,
        prefixSum_K]
      simp
  have hR : X * pencil (k + 1) e j =
      ∑ i ∈ Finset.range k, C ((2 : ℤ) ^ prefixSum (k + 1) e j (i + 1)) * X ^ (k - i) +
        X ^ (k + 1) := by
    unfold pencil
    rw [Finset.mul_sum, Finset.sum_range_succ', prefixSum_zero]
    congr 1
    · refine Finset.sum_congr rfl fun i hi => ?_
      have : k + 1 - 1 - (i + 1) + 1 = k - i := by
        have := Finset.mem_range.1 hi
        omega
      rw [mul_left_comm, ← pow_succ', this]
    · simp [pow_succ']
  rw [hL, hR]
  unfold F0
  ring

theorem pencil_monic (k : ℕ) (e : ℕ → ℕ) (j : ℕ) :
    (pencil (k + 1) e j).Monic ∧ (pencil (k + 1) e j).natDegree = k := by
  have h : pencil (k + 1) e j = ∑ i ∈ Finset.range k,
      C ((2 : ℤ) ^ prefixSum (k + 1) e j (i + 1)) * X ^ (k + 1 - 1 - (i + 1)) + X ^ k := by
    unfold pencil
    rw [Finset.sum_range_succ', prefixSum_zero]
    simp
  have hdeg : (∑ i ∈ Finset.range k,
      C ((2 : ℤ) ^ prefixSum (k + 1) e j (i + 1)) * X ^ (k + 1 - 1 - (i + 1))).degree <
      (X ^ k : ℤ[X]).degree := by
    rw [degree_X_pow]
    refine lt_of_le_of_lt (degree_sum_le _ _) ?_
    rw [Finset.sup_lt_iff (WithBot.bot_lt_coe _)]
    intro i hi
    have hi' := Finset.mem_range.1 hi
    refine lt_of_le_of_lt (degree_C_mul_X_pow_le _ _) ?_
    exact_mod_cast (by omega : k + 1 - 1 - (i + 1) < k)
  have hm : (pencil (k + 1) e j).Monic := by
    rw [h]
    exact (monic_X_pow k).add_of_right hdeg
  refine ⟨hm, ?_⟩
  rw [h, natDegree_add_eq_right_of_degree_lt hdeg, natDegree_X_pow]

theorem natDegree_F1 (K : ℕ) (e : ℕ → ℕ) : (F1 K e).natDegree = K + 1 := by
  unfold F1
  exact natDegree_X_pow_sub_C

theorem coeff_zero_pencil (k : ℕ) (e : ℕ → ℕ) (j : ℕ) :
    (pencil (k + 1) e j).coeff 0 = 2 ^ prefixSum (k + 1) e j k := by
  unfold pencil
  rw [finsetSum_coeff, Finset.sum_eq_single k]
  · rw [coeff_C_mul, coeff_X_pow]
    simp
  · intro i hi hik
    have := Finset.mem_range.1 hi
    have h0 : ¬ (0 = k + 1 - 1 - i) := by omega
    simp only [coeff_C_mul, coeff_X_pow, h0, ↓reduceIte, mul_zero]
  · intro h
    exact absurd (Finset.mem_range.2 (by omega)) h

theorem res_cast_three (k : ℕ) (e : ℕ → ℕ) (j : ℕ) :
    ((resPhase (k + 1) e j : ℤ) : ZMod 3) = (2 : ZMod 3) ^ (prefixSum (k + 1) e j k * (k + 2)) := by
  have hP := pencil_monic k e j
  have hF : (F1 (k + 1) e).map (Int.castRingHom (ZMod 3)) = X ^ (k + 1 + 1) := by
    unfold F1
    have h0 : Int.castRingHom (ZMod 3) (3 * 2 ^ totalE (k + 1) e) = 0 := by
      rw [map_mul]
      have h3 : Int.castRingHom (ZMod 3) 3 = 0 := by decide
      rw [h3, zero_mul]
    rw [Polynomial.map_sub, Polynomial.map_pow, Polynomial.map_X, Polynomial.map_C, h0, C_0,
      sub_zero]
  have := resultant_map_map (F1 (k + 1) e) (pencil (k + 1) e j) (k + 1 + 1) k
    (Int.castRingHom (ZMod 3))
  have hres : resPhase (k + 1) e j =
      (F1 (k + 1) e).resultant (pencil (k + 1) e j) (k + 1 + 1) k := by
    unfold resPhase
    rw [natDegree_F1, hP.2]
  have h2 : (X ^ (k + 1 + 1) : (ZMod 3)[X]).resultant
      ((pencil (k + 1) e j).map (Int.castRingHom (ZMod 3))) (k + 1 + 1) k =
      ((pencil (k + 1) e j).map (Int.castRingHom (ZMod 3))).coeff 0 ^ (k + 1 + 1) :=
    resultant_X_pow_left _ _ _ ((natDegree_map_le).trans hP.2.le)
  rw [hF, h2, coeff_map, coeff_zero_pencil] at this
  rw [hres, ← eq_intCast (Int.castRingHom (ZMod 3)), ← this]
  simp [← pow_mul]

theorem res_not_dvd_three (k : ℕ) (e : ℕ → ℕ) (j : ℕ) :
    ¬ (3 : ℤ) ∣ resPhase (k + 1) e j := by
  intro h
  have h0 : ((resPhase (k + 1) e j : ℤ) : ZMod 3) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).2 (by exact_mod_cast h)
  rw [res_cast_three] at h0
  exact ((IsUnit.of_mul_eq_one (2 : ZMod 3) (by decide : (2 : ZMod 3) * 2 = 1)).pow _).ne_zero h0

theorem totalE_pos (K : ℕ) (e : ℕ → ℕ) (hK : 1 ≤ K) (he : ∀ i < K, 1 ≤ e i) :
    1 ≤ totalE K e :=
  (he 0 hK).trans (Finset.single_le_sum (f := e) (fun _ _ => Nat.zero_le _)
    (Finset.mem_range.2 hK))

theorem denom_coprime_two (K : ℕ) (e : ℕ → ℕ) (hK : 1 ≤ K) (he : ∀ i < K, 1 ≤ e i) :
    IsCoprime (denom K e) 2 := by
  refine (Int.prime_two.coprime_iff_not_dvd.2 fun h => ?_).symm
  have h1 : (2 : ℤ) ∣ 3 ^ K := by
    have := dvd_sub (dvd_pow_self (2 : ℤ) (n := totalE K e) (by have := totalE_pos K e hK he; omega)) h
    simpa [denom] using this
  have := Int.prime_two.dvd_of_dvd_pow h1
  omega

theorem denom_coprime_three (K : ℕ) (e : ℕ → ℕ) (hK : 1 ≤ K) :
    IsCoprime (denom K e) 3 := by
  refine (Int.prime_three.coprime_iff_not_dvd.2 fun h => ?_).symm
  have h1 : (3 : ℤ) ∣ 2 ^ totalE K e := by
    have := dvd_add h (dvd_pow_self (3 : ℤ) (by omega : K ≠ 0))
    simpa [denom] using this
  have := Int.prime_three.dvd_of_dvd_pow h1
  omega

theorem eval_transport (K : ℕ) (e : ℕ → ℕ) (hK : 1 ≤ K) (j : ℕ) :
    2 ^ e (j % K) * (pencil K e (j + 1)).eval 3 = 3 * (pencil K e j).eval 3 + denom K e := by
  have := congrArg (Polynomial.eval 3) (transport_all K e hK j)
  simp only [eval_mul, eval_C, eval_sub, eval_X, F0, eval_pow] at this
  rw [this]
  unfold denom
  ring

theorem gcd_dvd_eval (K : ℕ) (e : ℕ → ℕ) (hK : 1 ≤ K) (he : ∀ i < K, 1 ≤ e i) (j : ℕ) :
    (Int.gcd (denom K e) ((pencil K e 0).eval 3) : ℤ) ∣ (pencil K e j).eval 3 := by
  set g : ℤ := (Int.gcd (denom K e) ((pencil K e 0).eval 3) : ℤ) with hg
  have hgD : g ∣ denom K e := Int.gcd_dvd_left _ _
  have hg2 : IsCoprime g 2 := (denom_coprime_two K e hK he).of_isCoprime_of_dvd_left hgD
  induction j with
  | zero => exact Int.gcd_dvd_right _ _
  | succ j ih =>
    have h1 : g ∣ 2 ^ e (j % K) * (pencil K e (j + 1)).eval 3 := by
      rw [eval_transport K e hK j]
      exact dvd_add (dvd_mul_of_dvd_right ih 3) hgD
    exact (hg2.pow_right (n := e (j % K))).dvd_of_dvd_mul_left h1

theorem gcd_dvd_res (k : ℕ) (e : ℕ → ℕ) (hK : 1 ≤ k + 1) (he : ∀ i < k + 1, 1 ≤ e i) (j : ℕ) :
    (Int.gcd (denom (k + 1) e) ((pencil (k + 1) e 0).eval 3) : ℤ) ∣ resPhase (k + 1) e j := by
  obtain ⟨p, q, -, -, hpq⟩ := exists_mul_add_mul_eq_C_resultant (F1 (k + 1) e)
    (pencil (k + 1) e j) le_rfl le_rfl (Or.inl (by rw [natDegree_F1]; omega))
  have h := congrArg (Polynomial.eval 3) hpq
  simp only [eval_add, eval_mul, eval_C] at h
  have hF : (F1 (k + 1) e).eval 3 = -3 * denom (k + 1) e := by
    simp only [F1, denom, eval_sub, eval_pow, eval_X, eval_C]
    ring
  have hgD : (Int.gcd (denom (k + 1) e) ((pencil (k + 1) e 0).eval 3) : ℤ) ∣ denom (k + 1) e :=
    Int.gcd_dvd_left _ _
  have hR : resPhase (k + 1) e j =
      (F1 (k + 1) e).eval 3 * p.eval 3 + (pencil (k + 1) e j).eval 3 * q.eval 3 := h.symm
  rw [hR, hF]
  exact dvd_add (dvd_mul_of_dvd_left (dvd_mul_of_dvd_right hgD _) _)
    (dvd_mul_of_dvd_left (gcd_dvd_eval (k + 1) e hK he j) _)

theorem oddPart_pos {n : ℤ} (hn : n ≠ 0) : 0 < oddPart n :=
  Nat.div_pos (Nat.le_of_dvd (Int.natAbs_pos.2 hn) pow_padicValNat_dvd)
    (pow_pos (by norm_num) _)

theorem oddPart_dvd (n : ℤ) : oddPart n ∣ n.natAbs :=
  Nat.div_dvd_of_dvd pow_padicValNat_dvd

theorem oddPart_coprime_two {n : ℤ} (hn : n ≠ 0) : Nat.Coprime 2 (oddPart n) := by
  have := Nat.coprime_ordCompl Nat.prime_two (Int.natAbs_ne_zero.2 hn)
  rwa [Nat.factorization_def _ Nat.prime_two] at this

theorem oddPart_mul (n : ℤ) : n.natAbs = 2 ^ padicValNat 2 n.natAbs * oddPart n :=
  (Nat.mul_div_cancel' pow_padicValNat_dvd).symm

theorem gcd_dvd_oddPart (k : ℕ) (e : ℕ → ℕ) (hK : 1 ≤ k + 1) (he : ∀ i < k + 1, 1 ≤ e i)
    (j : ℕ) :
    Int.gcd (denom (k + 1) e) ((pencil (k + 1) e 0).eval 3) ∣ oddPart (resPhase (k + 1) e j) := by
  have h1 := Int.natCast_dvd.1 (gcd_dvd_res k e hK he j)
  have hg2 : IsCoprime (Int.gcd (denom (k + 1) e) ((pencil (k + 1) e 0).eval 3) : ℤ) 2 :=
    (denom_coprime_two (k + 1) e hK he).of_isCoprime_of_dvd_left (Int.gcd_dvd_left _ _)
  have hg2' : Nat.Coprime (Int.gcd (denom (k + 1) e) ((pencil (k + 1) e 0).eval 3)) 2 :=
    Nat.isCoprime_iff_coprime.1 (by exact_mod_cast hg2)
  rw [oddPart_mul (resPhase (k + 1) e j)] at h1
  exact (hg2'.pow_right _).dvd_of_dvd_mul_left h1

theorem prefixSum_succ_last (K : ℕ) (e : ℕ → ℕ) (j n : ℕ) :
    prefixSum K e j (n + 1) = prefixSum K e j n + e ((j + n) % K) :=
  Finset.sum_range_succ _ _

theorem iterate_rows (K : ℕ) (e : ℕ → ℕ) (z : ℕ → ℤ)
    (hz : ∀ j, 2 ^ e (j % K) * z (j + 1) = 3 * z j + 1) (j n : ℕ) :
    2 ^ prefixSum K e j n * z (j + n) = 3 ^ n * z j +
      ∑ i ∈ Finset.range n, 3 ^ (n - 1 - i) * 2 ^ prefixSum K e j i := by
  induction n with
  | zero => simp [prefixSum_zero]
  | succ n ih =>
    have h1 : 2 ^ prefixSum K e j (n + 1) * z (j + (n + 1)) =
        2 ^ prefixSum K e j n * (3 * z (j + n) + 1) := by
      rw [prefixSum_succ_last, pow_add, mul_assoc, ← add_assoc, hz (j + n)]
    have h2 : ∑ i ∈ Finset.range n, 3 ^ (n + 1 - 1 - i) * (2 : ℤ) ^ prefixSum K e j i =
        3 * ∑ i ∈ Finset.range n, 3 ^ (n - 1 - i) * (2 : ℤ) ^ prefixSum K e j i := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i hi => ?_
      have := Finset.mem_range.1 hi
      rw [← mul_assoc, ← pow_succ']
      congr 2
      omega
    rw [h1, Finset.sum_range_succ, h2]
    have h3 : (3 : ℤ) ^ (n + 1 - 1 - n) = 1 := by simp
    rw [h3, pow_succ]
    linear_combination 3 * ih

theorem denom_mul_eq_eval (k : ℕ) (e : ℕ → ℕ) (y : ℕ → ℤ)
    (hy : ∀ j < k + 1, 2 ^ e j * y ((j + 1) % (k + 1)) = 3 * y j + 1) :
    denom (k + 1) e * y 0 = (pencil (k + 1) e 0).eval 3 := by
  have hz : ∀ j, 2 ^ e (j % (k + 1)) * y ((j + 1) % (k + 1)) = 3 * y (j % (k + 1)) + 1 := by
    intro j
    have := hy (j % (k + 1)) (Nat.mod_lt _ (Nat.succ_pos k))
    rwa [Nat.mod_add_mod] at this
  have h := iterate_rows (k + 1) e (fun j => y (j % (k + 1))) hz 0 (k + 1)
  rw [prefixSum_K] at h
  simp only [zero_add, Nat.mod_self, Nat.zero_mod] at h
  have hN : (pencil (k + 1) e 0).eval 3 =
      ∑ i ∈ Finset.range (k + 1), 3 ^ (k + 1 - 1 - i) * (2 : ℤ) ^ prefixSum (k + 1) e 0 i := by
    unfold pencil
    rw [eval_finsetSum]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp [mul_comm]
  rw [hN]
  unfold denom
  linear_combination h

theorem claim : statement := by
  intro K e hK he
  obtain ⟨k, rfl⟩ : ∃ k, K = k + 1 := ⟨K - 1, by omega⟩
  have hdvd : ∀ j < k + 1, Int.gcd (denom (k + 1) e) ((pencil (k + 1) e 0).eval 3) ∣
      oddPart (resPhase (k + 1) e j) := fun j _ => gcd_dvd_oddPart k e hK he j
  have hne : ∀ j, resPhase (k + 1) e j ≠ 0 := fun j h =>
    res_not_dvd_three k e j (by rw [h]; exact dvd_zero _)
  have hcc : cCyc (k + 1) e ∣ oddPart (resPhase (k + 1) e 0) :=
    Finset.gcd_dvd (Finset.mem_range.2 (Nat.succ_pos k))
  have hgc : Int.gcd (denom (k + 1) e) ((pencil (k + 1) e 0).eval 3) ∣ cCyc (k + 1) e :=
    Finset.dvd_gcd fun j hj => hdvd j (Finset.mem_range.1 hj)
  refine ⟨fun j hj => ?_, ?_, fun j _ => hne j, ⟨?_, ?_⟩, hgc, fun y hy => ?_⟩
  · have := transport_all (k + 1) e hK j
    rwa [Nat.mod_eq_of_lt hj] at this
  · simp only [F1, F0, C_mul]
    ring
  · exact Nat.pos_of_dvd_of_pos hcc (oddPart_pos (hne 0))
  · have h3 : Nat.Coprime 3 (oddPart (resPhase (k + 1) e 0)) :=
      (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 fun h =>
        res_not_dvd_three k e 0 (Int.natCast_dvd.2 (h.trans (oddPart_dvd _)))
    have h6 : Nat.Coprime 6 (oddPart (resPhase (k + 1) e 0)) :=
      Nat.Coprime.mul_left (oddPart_coprime_two (hne 0)) h3
    exact (h6.coprime_dvd_right hcc).symm
  · have hD := denom_mul_eq_eval k e y hy
    have hg : Int.gcd (denom (k + 1) e) ((pencil (k + 1) e 0).eval 3) =
        (denom (k + 1) e).natAbs := by
      rw [Int.gcd_eq_natAbs, Nat.gcd_eq_left (Int.natAbs_dvd_natAbs.2 ⟨y 0, hD.symm⟩)]
    rwa [hg] at hgc

end Collatz.L2487
