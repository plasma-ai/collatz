/-
Collatz/G2Divergence/L12988_PaidSourceScheduleCompactness/Proof.lean --
proof of claim L12988.

Wiki claim: wiki/theory/g2_divergence/L12988_paid_source_schedule_compactness
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* `non6` calculus: every nonzero natural is `2^a 3^b m` with `m` prime to 6,
  and `non6` returns `m` (`non6_spec`); multiplicativity follows.
* Local rows: the transported row has value `P_t q` and leading coefficient
  `den(P_t q)` (`localRow_value`, `localRow_fst_eq_den`); the exponent
  formula for `den(2^α 3^β U/V)` (`den_formula`) gives `a_t`.
* Price: the comparison triple of two rows is `(S, -R, R - S)` by
  cross-cancellation of the reduced ratio, and the price identities follow
  from `non6` multiplicativity (`pricePart_proof`).
* Admission: the cancelled gcd of `U R0` and `V S0` decides whether the new
  denominator divides `V` (`admissionPart_proof`).
* Expiry and finite branching: `X_t + 1 <= (3/2)^t (n+1)` against the
  `a_t >= 2^(t-e0)` lower bound bounds the cuts at which a fixed row is paid
  (`rowPaid_expiry`), and a bounded numerator/denominator box bounds the
  rows paid at a cut (`rows_finite`).
* König: a finitely branching tree with arbitrarily long paths has an
  infinite path (`konig`).
-/
import Collatz.G2Divergence.L12988_PaidSourceScheduleCompactness.Statement

namespace Collatz.L12988

/-! ## `non6` calculus -/

theorem padicValNat_two_decomp (a b m : ℕ) (hm : 0 < m) (h2 : ¬ 2 ∣ m) :
    padicValNat 2 (2 ^ a * 3 ^ b * m) = a := by
  have h3b : ¬ 2 ∣ 3 ^ b := fun h => by
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_two Nat.prime_three).mp
      (Nat.prime_two.dvd_of_dvd_pow h)
    omega
  rw [padicValNat.mul (by positivity) hm.ne', padicValNat.mul (by positivity) (by positivity),
    padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd h3b, padicValNat.eq_zero_of_not_dvd h2]
  simp

theorem padicValNat_three_decomp (a b m : ℕ) (hm : 0 < m) (h3 : ¬ 3 ∣ m) :
    padicValNat 3 (2 ^ a * 3 ^ b * m) = b := by
  have h2a : ¬ 3 ∣ 2 ^ a := fun h => by
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three Nat.prime_two).mp
      (Nat.prime_three.dvd_of_dvd_pow h)
    omega
  rw [padicValNat.mul (by positivity) hm.ne', padicValNat.mul (by positivity) (by positivity),
    padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd h2a, padicValNat.eq_zero_of_not_dvd h3]
  simp

theorem non6_spec (a b m : ℕ) (hm : 0 < m) (h2 : ¬ 2 ∣ m) (h3 : ¬ 3 ∣ m) :
    non6 ((2 ^ a * 3 ^ b * m : ℕ) : ℤ) = m := by
  unfold non6
  rw [Int.natAbs_natCast, padicValNat_two_decomp a b m hm h2,
    padicValNat_three_decomp a b m hm h3]
  rw [mul_comm (2 ^ a * 3 ^ b) m, Nat.mul_div_cancel _ (by positivity)]

theorem exists_non6_decomp (z : ℤ) (hz : z ≠ 0) :
    ∃ a b m : ℕ, 0 < m ∧ ¬ 2 ∣ m ∧ ¬ 3 ∣ m ∧ z.natAbs = 2 ^ a * 3 ^ b * m := by
  obtain ⟨a, n1, h2, h⟩ := Nat.exists_eq_pow_mul_and_not_dvd (Int.natAbs_ne_zero.mpr hz) 2
    (by norm_num)
  have hn1 : n1 ≠ 0 := by rintro rfl; simp at h; exact hz h
  obtain ⟨b, m, h3, h'⟩ := Nat.exists_eq_pow_mul_and_not_dvd hn1 3 (by norm_num)
  have hm : m ≠ 0 := by rintro rfl; simp at h'; exact hn1 h'
  refine ⟨a, b, m, Nat.pos_of_ne_zero hm, fun h2m => h2 (h' ▸ Dvd.dvd.mul_left h2m _), h3, ?_⟩
  rw [h, h']; ring

theorem non6_eq (z : ℤ) (a b m : ℕ) (hm : 0 < m) (h2 : ¬ 2 ∣ m) (h3 : ¬ 3 ∣ m)
    (h : z.natAbs = 2 ^ a * 3 ^ b * m) : non6 z = m := by
  have : non6 z = non6 ((2 ^ a * 3 ^ b * m : ℕ) : ℤ) := by
    unfold non6; rw [h, Int.natAbs_natCast]
  rw [this, non6_spec a b m hm h2 h3]

theorem non6_neg (z : ℤ) : non6 (-z) = non6 z := by
  unfold non6; rw [Int.natAbs_neg]

theorem non6_coprime (z : ℤ) (hz : z ≠ 0) : 0 < non6 z ∧ ¬ 2 ∣ non6 z ∧ ¬ 3 ∣ non6 z := by
  obtain ⟨a, b, m, hm, h2, h3, h⟩ := exists_non6_decomp z hz
  rw [non6_eq z a b m hm h2 h3 h]
  exact ⟨hm, h2, h3⟩

theorem non6_mul (x y : ℤ) (hx : x ≠ 0) (hy : y ≠ 0) : non6 (x * y) = non6 x * non6 y := by
  obtain ⟨a, b, m, hm, h2, h3, h⟩ := exists_non6_decomp x hx
  obtain ⟨a', b', m', hm', h2', h3', h'⟩ := exists_non6_decomp y hy
  have hmm : 0 < m * m' := Nat.mul_pos hm hm'
  have h2m : ¬ 2 ∣ m * m' := fun hd => by
    rcases (Nat.Prime.dvd_mul Nat.prime_two).mp hd with h | h <;> contradiction
  have h3m : ¬ 3 ∣ m * m' := fun hd => by
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hd with h | h <;> contradiction
  rw [non6_eq x a b m hm h2 h3 h, non6_eq y a' b' m' hm' h2' h3' h',
    non6_eq (x * y) (a + a') (b + b') (m * m') hmm h2m h3m (by
      rw [Int.natAbs_mul, h, h']; ring)]

/-! ## Numerator and denominator of `2^α 3^β U / V` -/

theorem den_num_core (a1 a2 b1 b2 U V : ℕ) (ha : a1 = 0 ∨ a2 = 0) (hb : b1 = 0 ∨ b2 = 0)
    (hU : 0 < U) (hV : 0 < V) (cop : Nat.Coprime U V) (hU6 : Nat.Coprime U 6)
    (hV6 : Nat.Coprime V 6) :
    (((2 : ℚ) ^ ((a1 : ℤ) - a2) * 3 ^ ((b1 : ℤ) - b2) * U / V).den : ℤ) =
        V * 2 ^ a2 * 3 ^ b2 ∧
      (((2 : ℚ) ^ ((a1 : ℤ) - a2) * 3 ^ ((b1 : ℤ) - b2) * U / V).num : ℤ) =
        U * 2 ^ a1 * 3 ^ b1 := by
  have hU2 : Nat.Coprime U 2 := Nat.Coprime.coprime_dvd_right (by norm_num) hU6
  have hU3 : Nat.Coprime U 3 := Nat.Coprime.coprime_dvd_right (by norm_num) hU6
  have hV2 : Nat.Coprime V 2 := Nat.Coprime.coprime_dvd_right (by norm_num) hV6
  have hV3 : Nat.Coprime V 3 := Nat.Coprime.coprime_dvd_right (by norm_num) hV6
  have c23 : Nat.Coprime 2 3 := by norm_num
  have hcop : Nat.Coprime (U * 2 ^ a1 * 3 ^ b1) (V * 2 ^ a2 * 3 ^ b2) := by
    have e22 : Nat.Coprime (2 ^ a1) (2 ^ a2) := by
      rcases ha with h | h <;> simp [h]
    have e33 : Nat.Coprime (3 ^ b1) (3 ^ b2) := by
      rcases hb with h | h <;> simp [h]
    simp only [Nat.coprime_mul_iff_left, Nat.coprime_mul_iff_right]
    repeat' apply And.intro
    all_goals first
      | exact cop
      | exact hU2.pow_right _
      | exact hU3.pow_right _
      | exact hV2.symm.pow_left _
      | exact hV3.symm.pow_left _
      | exact e22
      | exact e33
      | exact c23.pow _ _
      | exact c23.symm.pow _ _
  have hpos : (0 : ℤ) < ((V * 2 ^ a2 * 3 ^ b2 : ℕ) : ℤ) := by positivity
  have hx : (2 : ℚ) ^ ((a1 : ℤ) - a2) * 3 ^ ((b1 : ℤ) - b2) * U / V =
      (((U * 2 ^ a1 * 3 ^ b1 : ℕ) : ℤ) : ℚ) / (((V * 2 ^ a2 * 3 ^ b2 : ℕ) : ℤ) : ℚ) := by
    rw [zpow_sub₀ (by norm_num), zpow_sub₀ (by norm_num)]
    push_cast
    simp only [zpow_natCast]
    field_simp
  rw [hx]
  have hc : (((U * 2 ^ a1 * 3 ^ b1 : ℕ) : ℤ)).natAbs.Coprime
      (((V * 2 ^ a2 * 3 ^ b2 : ℕ) : ℤ)).natAbs := by
    simpa only [Int.natAbs_natCast] using hcop
  refine ⟨?_, ?_⟩
  · rw [Rat.den_div_eq_of_coprime hpos hc]; push_cast; ring
  · rw [Rat.num_div_eq_of_coprime hpos hc]; push_cast; ring

theorem den_num_formula (α β : ℤ) (U V : ℕ) (hU : 0 < U) (hV : 0 < V) (cop : Nat.Coprime U V)
    (hU6 : Nat.Coprime U 6) (hV6 : Nat.Coprime V 6) :
    (((2 : ℚ) ^ α * 3 ^ β * U / V).den : ℤ) =
        V * 2 ^ (max (-α) 0).toNat * 3 ^ (max (-β) 0).toNat ∧
      (((2 : ℚ) ^ α * 3 ^ β * U / V).num : ℤ) =
        U * 2 ^ (max α 0).toNat * 3 ^ (max β 0).toNat := by
  have h1 : α = ((max α 0).toNat : ℤ) - ((max (-α) 0).toNat : ℤ) := by omega
  have h2 : β = ((max β 0).toNat : ℤ) - ((max (-β) 0).toNat : ℤ) := by omega
  have := den_num_core (max α 0).toNat (max (-α) 0).toNat (max β 0).toNat (max (-β) 0).toNat
    U V (by omega) (by omega) hU hV cop hU6 hV6
  rw [← h1, ← h2] at this
  exact this

/-! ## Local rows -/

theorem localRow_mul (n t : ℕ) (A B : ℤ) (hA : 0 < A) :
    0 < Int.gcd (2 ^ t * A) (3 ^ oddCount n t * B - A * Cconst n t) ∧
      (localRow n t A B).1 *
          (Int.gcd (2 ^ t * A) (3 ^ oddCount n t * B - A * Cconst n t) : ℤ) = 2 ^ t * A ∧
      (localRow n t A B).2 *
          (Int.gcd (2 ^ t * A) (3 ^ oddCount n t * B - A * Cconst n t) : ℤ) =
        3 ^ oddCount n t * B - A * Cconst n t ∧
      Int.gcd (localRow n t A B).1 (localRow n t A B).2 = 1 := by
  have hpos : 0 < Int.gcd (2 ^ t * A) (3 ^ oddCount n t * B - A * Cconst n t) := by
    apply Int.gcd_pos_of_ne_zero_left
    positivity
  refine ⟨hpos, Int.ediv_mul_cancel (Int.gcd_dvd_left _ _), Int.ediv_mul_cancel (Int.gcd_dvd_right _ _),
    Int.gcd_div_gcd_div_gcd hpos⟩

theorem localRow_fst_pos (n t : ℕ) (A B : ℤ) (hA : 0 < A) : 0 < (localRow n t A B).1 := by
  obtain ⟨hg, h1, -, -⟩ := localRow_mul n t A B hA
  have hg' : (0 : ℤ) < (Int.gcd (2 ^ t * A) (3 ^ oddCount n t * B - A * Cconst n t) : ℤ) := by
    exact_mod_cast hg
  have : 0 < (localRow n t A B).1 *
      (Int.gcd (2 ^ t * A) (3 ^ oddCount n t * B - A * Cconst n t) : ℤ) := by
    rw [h1]; positivity
  exact pos_of_mul_pos_left this hg'.le

theorem localRow_value (n t : ℕ) (A B : ℤ) (hA : 0 < A) :
    (X n t : ℚ) + (localRow n t A B).2 / (localRow n t A B).1 =
      P n t * origQ n A B := by
  obtain ⟨hg, h1, h2, -⟩ := localRow_mul n t A B hA
  have hapos := localRow_fst_pos n t A B hA
  set a := (localRow n t A B).1
  set b := (localRow n t A B).2
  set g := (Int.gcd (2 ^ t * A) (3 ^ oddCount n t * B - A * Cconst n t) : ℤ)
  have h1' : (a : ℚ) * g = 2 ^ t * A := by exact_mod_cast h1
  have h2' : (b : ℚ) * g = 3 ^ oddCount n t * B - A * Cconst n t := by exact_mod_cast h2
  have haq : (a : ℚ) ≠ 0 := by exact_mod_cast hapos.ne'
  have hAq : (A : ℚ) ≠ 0 := by exact_mod_cast hA.ne'
  have hba : (b : ℚ) / a = (3 ^ oddCount n t * B - A * Cconst n t) / (2 ^ t * A) := by
    rw [div_eq_div_iff haq (by positivity)]
    rw [← h1', ← h2']; ring
  have hC : (Cconst n t : ℚ) = 2 ^ t * X n t - 3 ^ oddCount n t * n := by
    unfold Cconst; push_cast; ring
  rw [hba, hC]
  unfold P origQ
  push_cast
  field_simp
  ring

theorem localRow_fst_eq_den (n t : ℕ) (A B : ℤ) (hA : 0 < A) :
    (localRow n t A B).1 = ((P n t * origQ n A B).den : ℤ) := by
  obtain ⟨hg, h1, h2, hc⟩ := localRow_mul n t A B hA
  have hapos := localRow_fst_pos n t A B hA
  rw [← localRow_value n t A B hA]
  set a := (localRow n t A B).1
  set b := (localRow n t A B).2
  have hx : (X n t : ℚ) + (b : ℚ) / a = (((a * X n t + b : ℤ)) : ℚ) / (a : ℚ) := by
    have haq : (a : ℚ) ≠ 0 := by exact_mod_cast hapos.ne'
    push_cast; field_simp
  rw [hx]
  have hcop : (a * X n t + b).natAbs.Coprime a.natAbs := by
    have : IsCoprime a b := Int.isCoprime_iff_gcd_eq_one.mpr hc
    have h3 : IsCoprime (a * X n t + b) a := by
      have := this.symm.add_mul_left_left (X n t : ℤ)
      rwa [add_comm] at this
    exact Int.isCoprime_iff_gcd_eq_one.mp h3
  rw [Rat.den_div_eq_of_coprime hapos hcop]

theorem Pq_decomp (n t : ℕ) (A B : ℤ) (e f : ℤ) (U V : ℕ) (hV : 0 < V)
    (hq : origQ n A B = (2 : ℚ) ^ e * 3 ^ f * U / V) :
    P n t * origQ n A B =
      (2 : ℚ) ^ (e - t) * 3 ^ ((oddCount n t : ℤ) + f) * U / V := by
  rw [hq]
  unfold P
  rw [zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num)]
  simp only [zpow_natCast]
  field_simp

theorem den_Pq (n t : ℕ) (A B : ℤ) (hA : 0 < A) (e f : ℤ) (U V : ℕ) (hU : 0 < U)
    (hV : 0 < V) (cop : Nat.Coprime U V) (hU6 : Nat.Coprime U 6) (hV6 : Nat.Coprime V 6)
    (hq : origQ n A B = (2 : ℚ) ^ e * 3 ^ f * U / V) :
    (localRow n t A B).1 =
      (V : ℤ) * 2 ^ (max ((t : ℤ) - e) 0).toNat *
        3 ^ (max (-(oddCount n t : ℤ) - f) 0).toNat := by
  rw [localRow_fst_eq_den n t A B hA, Pq_decomp n t A B e f U V hV hq]
  have := (den_num_formula (e - t) ((oddCount n t : ℤ) + f) U V hU hV cop hU6 hV6).1
  rw [this]
  have h1 : -(e - (t : ℤ)) = (t : ℤ) - e := by ring
  have h2 : -((oddCount n t : ℤ) + f) = -(oddCount n t : ℤ) - f := by ring
  rw [h1, h2]

theorem localPart_proof : localPart := by
  intro n _ t A B hO
  refine ⟨⟨localRow_value n t A B hO.1, localRow_fst_eq_den n t A B hO.1⟩, ?_⟩
  intro e f U V hU hV cop hU6 hV6 hq
  exact den_Pq n t A B hO.1 e f U V hU hV cop hU6 hV6 hq

/-! ## Comparison triples and prices -/

theorem ratio_eq (p r R S : ℕ) (hp : 0 < p) (hS : 0 < S)
    (hc : Nat.Coprime R S) (h : r * S = p * R) :
    p = Nat.gcd p r * S ∧ r = Nat.gcd p r * R := by
  obtain ⟨p', r', hcop, hp', hr'⟩ := Nat.exists_coprime p r
  have hg : 0 < Nat.gcd p r := Nat.gcd_pos_of_pos_left _ hp
  set g := Nat.gcd p r
  have h' : r' * S = p' * R := by
    have : (r' * S) * g = (p' * R) * g := by
      rw [hp', hr'] at h; nlinarith
    exact Nat.eq_of_mul_eq_mul_right hg this
  have h1 : p' ∣ S := by
    have h5 : p' ∣ r' * S := ⟨R, by rw [h']⟩
    exact hcop.dvd_of_dvd_mul_left h5
  have h2 : S ∣ p' := by
    have h5 : S ∣ p' * R := ⟨r', by rw [← h']; ring⟩
    exact hc.symm.dvd_of_dvd_mul_right h5
  have h4 : p' = S := Nat.dvd_antisymm h1 h2
  have h3 : r' = R := by
    rw [h4] at h'
    exact Nat.eq_of_mul_eq_mul_right hS (by rw [h', mul_comm])
  rw [h4] at hp'
  rw [h3] at hr'
  exact ⟨by rw [hp']; ring, by rw [hr']; ring⟩

theorem origQ_pos (n : ℕ) (A B : ℤ) (hO : IsOriginal n A B) : 0 < origQ n A B := by
  obtain ⟨hA, -, hE⟩ := hO
  unfold origQ
  have : (0 : ℚ) < ((A * n + B : ℤ) : ℚ) := by exact_mod_cast hE
  have : (0 : ℚ) < (A : ℚ) := by exact_mod_cast hA
  positivity

theorem P_pos (n t : ℕ) : 0 < P n t := by unfold P; positivity

theorem Nval_pos (n t : ℕ) (A B : ℤ) (hO : IsOriginal n A B) :
    0 < (localRow n t A B).1 * (X n t : ℤ) + (localRow n t A B).2 := by
  have hapos := localRow_fst_pos n t A B hO.1
  have hv := localRow_value n t A B hO.1
  have hpos : (0 : ℚ) < P n t * origQ n A B := mul_pos (P_pos n t) (origQ_pos n A B hO)
  have haq : (0 : ℚ) < (localRow n t A B).1 := by exact_mod_cast hapos
  have : (((localRow n t A B).1 * (X n t : ℤ) + (localRow n t A B).2 : ℤ) : ℚ) =
      (localRow n t A B).1 * (P n t * origQ n A B) := by
    rw [← hv]; push_cast; field_simp
  have h2 : (0 : ℚ) < (((localRow n t A B).1 * (X n t : ℤ) + (localRow n t A B).2 : ℤ) : ℚ) := by
    rw [this]; positivity
  exact_mod_cast h2

theorem Nval_div (n t : ℕ) (A B : ℤ) (hO : IsOriginal n A B) :
    (((localRow n t A B).1 * (X n t : ℤ) + (localRow n t A B).2 : ℤ) : ℚ) /
        (localRow n t A B).1 = P n t * origQ n A B := by
  have hapos := localRow_fst_pos n t A B hO.1
  have haq : (localRow n t A B).1 ≠ 0 := hapos.ne'
  rw [← localRow_value n t A B hO.1]
  push_cast; field_simp

theorem pricePart_proof : pricePart := by
  intro n _ t A B A' B' hO hO' hne R S hR hS hRS hratio
  dsimp only
  have hq := origQ_pos n A B hO
  have hq' := origQ_pos n A' B' hO'
  have hP := P_pos n t
  have hRS' : R ≠ S := by
    rintro rfl
    apply hne
    rw [div_eq_iff hq.ne'] at hratio
    rw [hratio]; field_simp
  have hq'q : origQ n A' B' = origQ n A B * ((R : ℚ) / S) := by
    rw [← hratio]; field_simp
  have hPq' : P n t * origQ n A' B' = P n t * origQ n A B * ((R : ℚ) / S) := by
    rw [hq'q]; ring
  -- the rows
  set a := (localRow n t A B).1 with ha
  set b := (localRow n t A B).2 with hb
  set c := (localRow n t A' B').1 with hc
  set d := (localRow n t A' B').2 with hd
  set x : ℤ := (X n t : ℤ) with hx
  have hapos : 0 < a := localRow_fst_pos n t A B hO.1
  have hcpos : 0 < c := localRow_fst_pos n t A' B' hO'.1
  have hNpos : 0 < a * x + b := Nval_pos n t A B hO
  have hMpos : 0 < c * x + d := Nval_pos n t A' B' hO'
  have hvN : (((a * x + b : ℤ)) : ℚ) / a = P n t * origQ n A B := Nval_div n t A B hO
  have hvM : (((c * x + d : ℤ)) : ℚ) / c = P n t * origQ n A' B' := Nval_div n t A' B' hO'
  have haq : (a : ℚ) ≠ 0 := by exact_mod_cast hapos.ne'
  have hcq : (c : ℚ) ≠ 0 := by exact_mod_cast hcpos.ne'
  have hSq : (S : ℚ) ≠ 0 := by exact_mod_cast hS.ne'
  have hN : (((a * x + b : ℤ)) : ℚ) = a * (P n t * origQ n A B) := by
    rw [← hvN]; field_simp
  have hM : (((c * x + d : ℤ)) : ℚ) = c * (P n t * origQ n A' B') := by
    rw [← hvM]; field_simp
  -- cross multiplication
  have hcross : (a * (c * x + d) * S : ℤ) = c * (a * x + b) * R := by
    have : ((a * (c * x + d) * S : ℤ) : ℚ) = ((c * (a * x + b) * R : ℤ) : ℚ) := by
      push_cast at hN hM ⊢
      rw [hN, hM, hPq']; field_simp
    exact_mod_cast this
  obtain ⟨p, hp⟩ := Int.eq_ofNat_of_zero_le (mul_pos hcpos hNpos).le
  obtain ⟨r, hr⟩ := Int.eq_ofNat_of_zero_le (mul_pos hapos hMpos).le
  have hp0 : 0 < p := by have := mul_pos hcpos hNpos; rw [hp] at this; exact_mod_cast this
  have hnat : r * S = p * R := by
    have : (r : ℤ) * S = p * R := by rw [← hp, ← hr]; linarith
    exact_mod_cast this
  have hgcd : compGcd a b c d x = Nat.gcd p r := by
    unfold compGcd; rw [hp, hr, Int.gcd_natCast_natCast]
  obtain ⟨h1, h2⟩ := ratio_eq p r R S hp0 hS hRS hnat
  rw [← hgcd] at h1 h2
  have hcN : c * (a * x + b) = (compGcd a b c d x : ℤ) * S := by rw [hp]; exact_mod_cast h1
  have haM : a * (c * x + d) = (compGcd a b c d x : ℤ) * R := by rw [hr]; exact_mod_cast h2
  have hgpos : (0 : ℤ) < compGcd a b c d x := by
    have : 0 < Nat.gcd p r := Nat.gcd_pos_of_pos_left _ hp0
    rw [hgcd]; exact_mod_cast this
  have htri : compTriple a b c d x = ((S : ℤ), -(R : ℤ), (R : ℤ) - S) := by
    unfold compTriple
    rw [hcN, haM]
    have : (compGcd a b c d x : ℤ) ≠ 0 := hgpos.ne'
    refine Prod.ext ?_ (Prod.ext ?_ ?_)
    · simp [Int.mul_ediv_cancel_left _ this]
    · simp only
      rw [show -((compGcd a b c d x : ℤ) * R) = (compGcd a b c d x : ℤ) * (-R) by ring]
      exact Int.mul_ediv_cancel_left _ this
    · simp only
      rw [← mul_sub]
      exact Int.mul_ediv_cancel_left _ this
  have h0 : (R : ℤ) - S ≠ 0 := by intro h; apply hRS'; omega
  have hCS : non6 ((R : ℤ) * S * ((R : ℤ) - S)) =
      non6 (S : ℤ) * non6 (R : ℤ) * non6 ((R : ℤ) - S) := by
    rw [non6_mul _ _ (by positivity) h0, non6_mul _ _ (by positivity) (by positivity)]
    ring
  have hprice : compPrice a b c d x =
      P n t * origQ n A B * non6 ((R : ℤ) * S * ((R : ℤ) - S)) / S := by
    unfold compPrice
    rw [htri]
    simp only
    rw [non6_neg, hCS]
    have hg : (compGcd a b c d x : ℚ) * S = c * (a * x + b : ℤ) := by exact_mod_cast hcN.symm
    rw [hN] at hg
    have hgq : (compGcd a b c d x : ℚ) = c * (a * (P n t * origQ n A B)) / S := by
      rw [eq_div_iff hSq]; rw [hg]
    rw [hgq]
    push_cast
    field_simp
  refine ⟨htri, hprice, ?_⟩
  rw [hprice, hPq']
  have hPq : 0 < P n t * origQ n A B := mul_pos hP hq
  have hmax : max ((P n t * origQ n A B)) (P n t * origQ n A B * ((R : ℚ) / S)) =
      P n t * origQ n A B * (max (R : ℚ) S / S) := by
    rcases le_total R S with h | h
    · have h' : (R : ℚ) ≤ S := by exact_mod_cast h
      rw [max_eq_right h']
      rw [max_eq_left (by rw [mul_div_assoc']; apply (div_le_iff₀ (by positivity)).mpr; nlinarith)]
      field_simp
    · have h' : (S : ℚ) ≤ R := by exact_mod_cast h
      rw [max_eq_left h']
      rw [max_eq_right (by apply le_mul_of_one_le_right hPq.le; rw [le_div_iff₀ (by positivity)]; linarith)]
  rw [hmax]
  have hmpos : (0 : ℚ) < max (R : ℚ) S := lt_max_of_lt_left (by exact_mod_cast hR)
  field_simp
  push_cast
  rfl

/-! ## Admission of a new denominator -/

theorem admission_nat (U V R0 S0 : ℕ) (hV : 0 < V) (hS0 : 0 < S0)
    (cop : Nat.Coprime U V) (cR : Nat.Coprime R0 S0) :
    (V * S0 / Nat.gcd (U * R0) (V * S0) ∣ V ↔ S0 ∣ U) ∧
      (S0 ∣ U → V * S0 / Nat.gcd (U * R0) (V * S0) = V / Nat.gcd V R0 ∧
        U * R0 / Nat.gcd (U * R0) (V * S0) = U * R0 / (S0 * Nat.gcd V R0)) := by
  have hg1 : Nat.gcd (U * R0) (V * S0) ∣ V * S0 := Nat.gcd_dvd_right _ _
  have hg1U : Nat.gcd (U * R0) (V * S0) ∣ U * R0 := Nat.gcd_dvd_left _ _
  have hVS : 0 < V * S0 := Nat.mul_pos hV hS0
  have hgpos : 0 < Nat.gcd (U * R0) (V * S0) := Nat.gcd_pos_of_pos_right _ hVS
  have hV'pos : 0 < V * S0 / Nat.gcd (U * R0) (V * S0) := Nat.div_pos (Nat.le_of_dvd hVS hg1) hgpos
  have hforward : S0 ∣ U → Nat.gcd (U * R0) (V * S0) = S0 * Nat.gcd V R0 := by
    rintro ⟨U1, rfl⟩
    have hc1 : Nat.Coprime U1 V := Nat.Coprime.coprime_dvd_left (Dvd.intro_left _ rfl) cop
    rw [show S0 * U1 * R0 = S0 * (U1 * R0) by ring, show V * S0 = S0 * V by ring,
      Nat.gcd_mul_left, Nat.Coprime.gcd_mul_left_cancel _ hc1, Nat.gcd_comm R0 V]
  refine ⟨⟨fun ⟨k, hk⟩ => ?_, fun h => ?_⟩, fun h => ⟨?_, by rw [hforward h]⟩⟩
  · -- `V'' ∣ V` forces `S0 ∣ gcd`, hence `S0 ∣ U`
    have hmul := Nat.div_mul_cancel hg1
    set g1 := Nat.gcd (U * R0) (V * S0)
    set V'' := V * S0 / g1
    have : g1 = k * S0 := by
      have h2 : V'' * g1 = V'' * (k * S0) := by
        rw [hmul]; nth_rewrite 1 [hk]; ring
      exact Nat.eq_of_mul_eq_mul_left hV'pos h2
    have hS0g : S0 ∣ g1 := ⟨k, by rw [this]; ring⟩
    exact cR.symm.dvd_of_dvd_mul_right (hS0g.trans hg1U)
  · rw [hforward h, show V * S0 = S0 * V by ring, Nat.mul_div_mul_left _ _ hS0]
    exact Nat.div_dvd_of_dvd (Nat.gcd_dvd_left _ _)
  · rw [hforward h, show V * S0 = S0 * V by ring, Nat.mul_div_mul_left _ _ hS0]

theorem cop6_of {m : ℕ} (h2 : ¬ 2 ∣ m) (h3 : ¬ 3 ∣ m) : Nat.Coprime m 6 := by
  have e2 : Nat.Coprime m 2 := ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr h2).symm
  have e3 : Nat.Coprime m 3 := ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr h3).symm
  exact Nat.Coprime.mul_right e2 e3

theorem not2_of_cop6 {m : ℕ} (h : Nat.Coprime m 6) : ¬ 2 ∣ m := fun hd =>
  absurd (Nat.Coprime.coprime_dvd_right (by norm_num : 2 ∣ 6) h |>.symm |>.eq_one_of_dvd hd)
    (by norm_num)

theorem not3_of_cop6 {m : ℕ} (h : Nat.Coprime m 6) : ¬ 3 ∣ m := fun hd =>
  absurd (Nat.Coprime.coprime_dvd_right (by norm_num : 3 ∣ 6) h |>.symm |>.eq_one_of_dvd hd)
    (by norm_num)

theorem non6_den_num (α β : ℤ) (U V : ℕ) (hU : 0 < U) (hV : 0 < V) (cop : Nat.Coprime U V)
    (hU6 : Nat.Coprime U 6) (hV6 : Nat.Coprime V 6) :
    non6 (((2 : ℚ) ^ α * 3 ^ β * U / V).den : ℤ) = V ∧
      non6 ((2 : ℚ) ^ α * 3 ^ β * U / V).num = U := by
  obtain ⟨hd, hn⟩ := den_num_formula α β U V hU hV cop hU6 hV6
  constructor
  · apply non6_eq _ (max (-α) 0).toNat (max (-β) 0).toNat V hV (not2_of_cop6 hV6)
      (not3_of_cop6 hV6)
    rw [hd]
    have : (V : ℤ) * 2 ^ (max (-α) 0).toNat * 3 ^ (max (-β) 0).toNat =
        ((2 ^ (max (-α) 0).toNat * 3 ^ (max (-β) 0).toNat * V : ℕ) : ℤ) := by push_cast; ring
    rw [this, Int.natAbs_natCast]
  · apply non6_eq _ (max α 0).toNat (max β 0).toNat U hU (not2_of_cop6 hU6) (not3_of_cop6 hU6)
    rw [hn]
    have : (U : ℤ) * 2 ^ (max α 0).toNat * 3 ^ (max β 0).toNat =
        ((2 ^ (max α 0).toNat * 3 ^ (max β 0).toNat * U : ℕ) : ℤ) := by push_cast; ring
    rw [this, Int.natAbs_natCast]

theorem decomp_nat (R : ℕ) (hR : 0 < R) :
    ∃ r2 r3 : ℕ, 0 < non6 (R : ℤ) ∧ ¬ 2 ∣ non6 (R : ℤ) ∧ ¬ 3 ∣ non6 (R : ℤ) ∧
      R = 2 ^ r2 * 3 ^ r3 * non6 (R : ℤ) := by
  have hz : (R : ℤ) ≠ 0 := by exact_mod_cast hR.ne'
  obtain ⟨a, b, m, hm, h2, h3, h⟩ := exists_non6_decomp (R : ℤ) hz
  have e := non6_eq (R : ℤ) a b m hm h2 h3 h
  rw [e]
  exact ⟨a, b, hm, h2, h3, by rw [Int.natAbs_natCast] at h; exact h⟩

theorem admissionPart_proof : admissionPart := by
  intro e f U V hU hV cop hU6 hV6 q' R S hR hS hRS hq'
  obtain ⟨r2, r3, hR0, hR02, hR03, hRd⟩ := decomp_nat R hR
  obtain ⟨s2, s3, hS0, hS02, hS03, hSd⟩ := decomp_nat S hS
  set R0 := non6 (R : ℤ) with hR0def
  set S0 := non6 (S : ℤ) with hS0def
  have cR : Nat.Coprime R0 S0 := by
    have h1 : R0 ∣ R := ⟨2 ^ r2 * 3 ^ r3, by rw [hRd]; ring⟩
    have h2 : S0 ∣ S := ⟨2 ^ s2 * 3 ^ s3, by rw [hSd]; ring⟩
    exact Nat.Coprime.coprime_dvd_left h1 (Nat.Coprime.coprime_dvd_right h2 hRS)
  have hR06 := cop6_of hR02 hR03
  have hS06 := cop6_of hS02 hS03
  set g1 := Nat.gcd (U * R0) (V * S0) with hg1
  have hVS : 0 < V * S0 := Nat.mul_pos hV hS0
  have hUR : 0 < U * R0 := Nat.mul_pos hU hR0
  have hgpos : 0 < g1 := Nat.gcd_pos_of_pos_right _ hVS
  have hUd : g1 ∣ U * R0 := Nat.gcd_dvd_left _ _
  have hVd : g1 ∣ V * S0 := Nat.gcd_dvd_right _ _
  have hU''pos : 0 < U * R0 / g1 := Nat.div_pos (Nat.le_of_dvd hUR hUd) hgpos
  have hV''pos : 0 < V * S0 / g1 := Nat.div_pos (Nat.le_of_dvd hVS hVd) hgpos
  have hcop'' : Nat.Coprime (U * R0 / g1) (V * S0 / g1) := Nat.coprime_div_gcd_div_gcd hgpos
  have hU''6 : Nat.Coprime (U * R0 / g1) 6 :=
    Nat.Coprime.coprime_dvd_left (Nat.div_dvd_of_dvd hUd) (Nat.Coprime.mul_left hU6 hR06)
  have hV''6 : Nat.Coprime (V * S0 / g1) 6 :=
    Nat.Coprime.coprime_dvd_left (Nat.div_dvd_of_dvd hVd) (Nat.Coprime.mul_left hV6 hS06)
  -- the rational identity
  have hU'q : ((U * R0 / g1 : ℕ) : ℚ) = (U : ℚ) * R0 / g1 := by
    rw [Nat.cast_div hUd (by exact_mod_cast hgpos.ne')]; push_cast; ring
  have hV'q : ((V * S0 / g1 : ℕ) : ℚ) = (V : ℚ) * S0 / g1 := by
    rw [Nat.cast_div hVd (by exact_mod_cast hgpos.ne')]; push_cast; ring
  have hq'' : q' = (2 : ℚ) ^ (e + r2 - s2) * 3 ^ (f + r3 - s3) * ((U * R0 / g1 : ℕ) : ℚ) /
      ((V * S0 / g1 : ℕ) : ℚ) := by
    rw [hq', hU'q, hV'q]
    have hRq : (R : ℚ) = 2 ^ r2 * 3 ^ r3 * R0 := by exact_mod_cast hRd
    have hSq : (S : ℚ) = 2 ^ s2 * 3 ^ s3 * S0 := by exact_mod_cast hSd
    rw [hRq, hSq, zpow_sub₀ (by norm_num), zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num),
      zpow_add₀ (by norm_num)]
    simp only [zpow_natCast]
    have : (g1 : ℚ) ≠ 0 := by exact_mod_cast hgpos.ne'
    have : (V : ℚ) ≠ 0 := by exact_mod_cast hV.ne'
    have : (S0 : ℚ) ≠ 0 := by exact_mod_cast hS0.ne'
    field_simp
  obtain ⟨hden, hnum⟩ := non6_den_num (e + r2 - s2) (f + r3 - s3) (U * R0 / g1) (V * S0 / g1)
    hU''pos hV''pos hcop'' hU''6 hV''6
  rw [← hq''] at hden hnum
  obtain ⟨h1, h2⟩ := admission_nat U V R0 S0 hV hS0 cop cR
  rw [hden, hnum]
  exact ⟨h1, h2⟩

/-! ## The orbit -/

theorem X_succ (n t : ℕ) : X n (t + 1) = collatzT (X n t) := by
  unfold X; rw [Function.iterate_succ_apply']

theorem X_zero (n : ℕ) : X n 0 = n := rfl

theorem collatzT_pos {x : ℕ} (hx : 1 ≤ x) : 1 ≤ collatzT x := by
  unfold collatzT; split_ifs <;> omega

theorem X_pos (n : ℕ) (hn : 1 ≤ n) (t : ℕ) : 1 ≤ X n t := by
  induction t with
  | zero => exact hn
  | succ t ih => rw [X_succ]; exact collatzT_pos ih

theorem collatzT_succ_le (x : ℕ) : 2 * (collatzT x + 1) ≤ 3 * (x + 1) := by
  unfold collatzT; split_ifs <;> omega

theorem X_bound (n t : ℕ) : 2 ^ t * (X n t + 1) ≤ 3 ^ t * (n + 1) := by
  induction t with
  | zero => simp [X_zero]
  | succ t ih =>
    rw [X_succ, pow_succ, pow_succ]
    have := collatzT_succ_le (X n t)
    calc 2 ^ t * 2 * (collatzT (X n t) + 1) = 2 ^ t * (2 * (collatzT (X n t) + 1)) := by ring
      _ ≤ 2 ^ t * (3 * (X n t + 1)) := Nat.mul_le_mul_left _ this
      _ = 3 * (2 ^ t * (X n t + 1)) := by ring
      _ ≤ 3 * (3 ^ t * (n + 1)) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ t * 3 * (n + 1) := by ring

theorem X_real_bound (n t : ℕ) : (X n t : ℝ) ≤ (3 / 2 : ℝ) ^ t * (n + 1) := by
  have h : ((2 ^ t * (X n t + 1) : ℕ) : ℝ) ≤ ((3 ^ t * (n + 1) : ℕ) : ℝ) := by
    exact_mod_cast X_bound n t
  push_cast at h
  have h2 : (0 : ℝ) < 2 ^ t := by positivity
  have h3 : (3 / 2 : ℝ) ^ t = 3 ^ t / 2 ^ t := by rw [div_pow]
  rw [h3, div_mul_eq_mul_div, le_div_iff₀ h2]
  nlinarith

/-! ## Originals -/

theorem origQ_den_num (n : ℕ) (A B : ℤ) (hO : IsOriginal n A B) :
    ((origQ n A B).den : ℤ) = A ∧ (origQ n A B).num = A * n + B := by
  obtain ⟨hA, hc, hE⟩ := hO
  have hcop : (A * n + B).natAbs.Coprime A.natAbs := by
    have : IsCoprime A B := Int.isCoprime_iff_gcd_eq_one.mpr hc
    have h3 : IsCoprime (A * n + B) A := by
      have := this.symm.add_mul_left_left (n : ℤ)
      rwa [add_comm] at this
    exact Int.isCoprime_iff_gcd_eq_one.mp h3
  unfold origQ
  exact ⟨Rat.den_div_eq_of_coprime hA hcop, Rat.num_div_eq_of_coprime hA hcop⟩

theorem origQ_injOn (n : ℕ) (A B A' B' : ℤ) (hO : IsOriginal n A B) (hO' : IsOriginal n A' B')
    (h : origQ n A B = origQ n A' B') : A = A' ∧ B = B' := by
  obtain ⟨h1, h2⟩ := origQ_den_num n A B hO
  obtain ⟨h1', h2'⟩ := origQ_den_num n A' B' hO'
  rw [h] at h1 h2
  have hAA : A = A' := by rw [← h1, h1']
  refine ⟨hAA, ?_⟩
  have h5 : A * n + B = A' * n + B' := h2.symm.trans h2'
  rw [hAA] at h5
  linarith

theorem exists_decomp (q : ℚ) (hq : 0 < q) :
    ∃ (e f : ℤ) (U V : ℕ), 0 < U ∧ 0 < V ∧ Nat.Coprime U V ∧ Nat.Coprime U 6 ∧
      Nat.Coprime V 6 ∧ q = (2 : ℚ) ^ e * 3 ^ f * U / V := by
  have hnum : 0 < q.num := Rat.num_pos.mpr hq
  have hden : (q.den : ℤ) ≠ 0 := by exact_mod_cast q.den_nz
  obtain ⟨a1, b1, U, hU, hU2, hU3, hUd⟩ := exists_non6_decomp q.num hnum.ne'
  obtain ⟨a2, b2, V, hV, hV2, hV3, hVd⟩ := exists_non6_decomp (q.den : ℤ) hden
  rw [Int.natAbs_natCast] at hVd
  have hcop : Nat.Coprime U V := by
    have h := q.reduced
    have h1 : U ∣ q.num.natAbs := ⟨2 ^ a1 * 3 ^ b1, by rw [hUd]; ring⟩
    have h2 : V ∣ q.den := ⟨2 ^ a2 * 3 ^ b2, by rw [hVd]; ring⟩
    exact Nat.Coprime.coprime_dvd_left h1 (Nat.Coprime.coprime_dvd_right h2 h)
  refine ⟨(a1 : ℤ) - a2, (b1 : ℤ) - b2, U, V, hU, hV, hcop, cop6_of hU2 hU3, cop6_of hV2 hV3, ?_⟩
  have hnum' : (q.num : ℚ) = 2 ^ a1 * 3 ^ b1 * U := by
    have : q.num = (q.num.natAbs : ℤ) := (Int.natAbs_of_nonneg hnum.le).symm
    rw [this, hUd]; push_cast; ring
  have hden' : (q.den : ℚ) = 2 ^ a2 * 3 ^ b2 * V := by exact_mod_cast hVd
  conv_lhs => rw [← Rat.num_div_den q]
  rw [hnum', hden', zpow_sub₀ (by norm_num), zpow_sub₀ (by norm_num)]
  simp only [zpow_natCast]
  have : (V : ℚ) ≠ 0 := by exact_mod_cast hV.ne'
  field_simp

/-! ## Expiry: a fixed row is paid at only finitely many cuts -/

theorem rowPaid_expiry (n : ℕ) (Ca : ℝ) (hCa : 0 < Ca) (A B : ℤ)
    (hO : IsOriginal n A B) :
    ∃ T0 : ℕ, ∀ t : ℕ, T0 ≤ t →
      ¬ (((localRow n t A B).1 : ℝ) ≤ Ca * (X n t : ℝ) ^ ((3 : ℝ) / 2)) := by
  obtain ⟨e, f, U, V, hU, hV, cop, hU6, hV6, hq⟩ := exists_decomp (origQ n A B)
    (origQ_pos n A B hO)
  set e0 : ℕ := e.toNat with he0
  set K : ℝ := 4 ^ e0 * Ca ^ 2 * ((n : ℝ) + 1) ^ 3 with hK
  have hev : ∀ᶠ t : ℕ in Filter.atTop, K < (32 / 27 : ℝ) ^ t :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 32 / 27)).eventually_gt_atTop K
  obtain ⟨T1, hT1⟩ := Filter.eventually_atTop.mp hev
  refine ⟨max T1 e0, fun t ht hle => ?_⟩
  have ht1 : T1 ≤ t := le_trans (le_max_left _ _) ht
  have ht2 : e0 ≤ t := le_trans (le_max_right _ _) ht
  have hform := den_Pq n t A B hO.1 e f U V hU hV cop hU6 hV6 hq
  set a := (localRow n t A B).1 with ha
  set p := (max ((t : ℤ) - e) 0).toNat with hp
  have hpt : t ≤ p + e0 := by omega
  have h2a : (2 : ℤ) ^ p ≤ a := by
    rw [hform]
    have h1 : (1 : ℤ) ≤ (V : ℤ) * 3 ^ (max (-(oddCount n t : ℤ) - f) 0).toNat := by
      have : (1 : ℤ) ≤ V := by exact_mod_cast hV
      calc (1 : ℤ) ≤ V := this
        _ = V * 1 := by ring
        _ ≤ V * 3 ^ (max (-(oddCount n t : ℤ) - f) 0).toNat :=
          mul_le_mul_of_nonneg_left (one_le_pow₀ (by norm_num)) (by positivity)
    calc (2 : ℤ) ^ p = 2 ^ p * 1 := by ring
      _ ≤ 2 ^ p * ((V : ℤ) * 3 ^ (max (-(oddCount n t : ℤ) - f) 0).toNat) :=
        mul_le_mul_of_nonneg_left h1 (by positivity)
      _ = V * 2 ^ p * 3 ^ (max (-(oddCount n t : ℤ) - f) 0).toNat := by ring
  have h2t : (2 : ℝ) ^ t ≤ 2 ^ e0 * a := by
    have h3 : (2 : ℝ) ^ t ≤ 2 ^ (p + e0) :=
      pow_le_pow_right₀ (by norm_num) hpt
    have h4 : (2 : ℝ) ^ p ≤ a := by exact_mod_cast h2a
    calc (2 : ℝ) ^ t ≤ 2 ^ (p + e0) := h3
      _ = 2 ^ e0 * 2 ^ p := by ring
      _ ≤ 2 ^ e0 * a := mul_le_mul_of_nonneg_left h4 (by positivity)
  have hX3 : ((X n t : ℝ) ^ ((3 : ℝ) / 2)) ^ 2 = (X n t : ℝ) ^ 3 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]
    norm_num
  have hapos : (0 : ℝ) ≤ a := by
    have := localRow_fst_pos n t A B hO.1
    exact_mod_cast this.le
  have hsq : (a : ℝ) ^ 2 ≤ Ca ^ 2 * (X n t : ℝ) ^ 3 := by
    calc (a : ℝ) ^ 2 ≤ (Ca * (X n t : ℝ) ^ ((3 : ℝ) / 2)) ^ 2 := pow_le_pow_left₀ hapos hle 2
      _ = Ca ^ 2 * (X n t : ℝ) ^ 3 := by rw [mul_pow, hX3]
  have hXb := X_real_bound n t
  have hX0 : (0 : ℝ) ≤ X n t := by positivity
  have hX3b : (X n t : ℝ) ^ 3 ≤ (27 / 8 : ℝ) ^ t * ((n : ℝ) + 1) ^ 3 := by
    calc (X n t : ℝ) ^ 3 ≤ ((3 / 2 : ℝ) ^ t * (n + 1)) ^ 3 := pow_le_pow_left₀ hX0 hXb 3
      _ = (27 / 8 : ℝ) ^ t * ((n : ℝ) + 1) ^ 3 := by
        rw [mul_pow, ← pow_mul, mul_comm t 3, pow_mul]; norm_num
  have hfin : (4 : ℝ) ^ t ≤ K * (27 / 8 : ℝ) ^ t := by
    calc (4 : ℝ) ^ t = (2 ^ t) ^ 2 := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
      _ ≤ (2 ^ e0 * a) ^ 2 := pow_le_pow_left₀ (by positivity) h2t 2
      _ = 4 ^ e0 * (a : ℝ) ^ 2 := by rw [mul_pow, ← pow_mul, mul_comm e0 2, pow_mul]; norm_num
      _ ≤ 4 ^ e0 * (Ca ^ 2 * (X n t : ℝ) ^ 3) := mul_le_mul_of_nonneg_left hsq (by positivity)
      _ ≤ 4 ^ e0 * (Ca ^ 2 * ((27 / 8 : ℝ) ^ t * ((n : ℝ) + 1) ^ 3)) := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        exact mul_le_mul_of_nonneg_left hX3b (by positivity)
      _ = K * (27 / 8 : ℝ) ^ t := by rw [hK]; ring
  have h4 : (4 : ℝ) ^ t = (32 / 27 : ℝ) ^ t * (27 / 8 : ℝ) ^ t := by
    rw [← mul_pow]; norm_num
  rw [h4] at hfin
  have := le_of_mul_le_mul_right hfin (by positivity)
  exact absurd (hT1 t ht1) (not_lt.mpr this)

/-! ## Finitely many rows are paid at a cut -/

theorem rat_box_finite (K M : ℕ) : {x : ℚ | 0 < x ∧ x ≤ K ∧ x.den ≤ M}.Finite := by
  refine Set.Finite.of_injOn (f := fun x : ℚ => (x.num, x.den))
    (t := Set.Icc (0 : ℤ) ((K : ℤ) * M) ×ˢ Set.Icc 1 M) ?_ ?_
    ((Set.finite_Icc _ _).prod (Set.finite_Icc _ _))
  · rintro x ⟨hx0, hxK, hxM⟩
    refine ⟨⟨Rat.num_pos.mpr hx0 |>.le, ?_⟩, ⟨x.den_pos, hxM⟩⟩
    have h1 : (x.num : ℚ) = x * x.den := (Rat.mul_den_eq_num x).symm
    have h2 : (x.num : ℚ) ≤ (K : ℚ) * M := by
      rw [h1]
      exact mul_le_mul hxK (by exact_mod_cast hxM) (by positivity) (by positivity)
    exact_mod_cast h2
  · intro x _ y _ h
    simp only [Prod.mk.injEq] at h
    exact Rat.ext h.1 h.2

theorem rows_finite (n : ℕ) (Ca Cv : ℝ) (t : ℕ) :
    {r : ℤ × ℤ | rowPaid n Ca Cv t r.1 r.2}.Finite := by
  refine Set.Finite.of_injOn (f := fun r : ℤ × ℤ => P n t * origQ n r.1 r.2)
    (t := {x : ℚ | 0 < x ∧ x ≤ ⌈Cv * (X n t : ℝ)⌉₊ ∧
      x.den ≤ ⌈Ca * (X n t : ℝ) ^ ((3 : ℝ) / 2)⌉₊}) ?_ ?_ (rat_box_finite _ _)
  · rintro r ⟨hO, hlead, hpos, hval⟩
    refine ⟨by exact_mod_cast hpos, ?_, ?_⟩
    · have h : ((P n t * origQ n r.1 r.2 : ℚ) : ℝ) ≤ (⌈Cv * (X n t : ℝ)⌉₊ : ℝ) :=
        hval.trans (Nat.le_ceil _)
      exact_mod_cast h
    · have hd := localRow_fst_eq_den n t r.1 r.2 hO.1
      rw [hd] at hlead
      have h : ((P n t * origQ n r.1 r.2).den : ℝ) ≤
          (⌈Ca * (X n t : ℝ) ^ ((3 : ℝ) / 2)⌉₊ : ℝ) := by
        have : (((P n t * origQ n r.1 r.2).den : ℤ) : ℝ) = ((P n t * origQ n r.1 r.2).den : ℝ) :=
          by push_cast; rfl
        rw [← this]
        exact hlead.trans (Nat.le_ceil _)
      exact_mod_cast h
  · rintro r ⟨hO, -⟩ r' ⟨hO', -⟩ h
    have hP := P_pos n t
    have : origQ n r.1 r.2 = origQ n r'.1 r'.2 := by
      simpa [mul_right_inj' hP.ne'] using h
    obtain ⟨h1, h2⟩ := origQ_injOn n _ _ _ _ hO hO' this
    exact Prod.ext h1 h2

/-! ## Finite branching -/

theorem edge_finite (n : ℕ) (Ca Cv : ℝ) (hCa : 0 < Ca) (p : Vertex) :
    {w : Vertex | edgeOK n Ca Cv p w}.Finite := by
  by_cases hO : IsOriginal n p.2.1 p.2.2
  · obtain ⟨T0, hT0⟩ := rowPaid_expiry n Ca hCa _ _ hO
    refine Set.Finite.subset ((Set.finite_lt_nat T0).biUnion
      (fun t _ => (rows_finite n Ca Cv t).image (fun r => (t, r)))) ?_
    intro w hw
    obtain ⟨-, hp, hwp⟩ := hw
    have hlt : w.1 < T0 := by
      by_contra hge
      exact hT0 w.1 (not_lt.mp hge) hp.2.1
    exact Set.mem_iUnion₂.mpr ⟨w.1, hlt, ⟨w.2, hwp, rfl⟩⟩
  · refine Set.Finite.subset Set.finite_empty ?_
    intro w hw
    exact absurd hw.2.1.1 hO

/-! ## König's lemma -/

theorem konig (n : ℕ) (Ca Cv : ℝ) (root : Vertex) (T : Set (List Vertex))
    (hT : IsScheduleTree n Ca Cv root T)
    (hfin : ∀ l ∈ T, {v : Vertex | l ++ [v] ∈ T}.Finite)
    (hlong : ∀ N : ℕ, ∃ l ∈ T, N ≤ l.length) :
    ∃ f : ℕ → Vertex, f 0 = root ∧ (∀ i, edgeOK n Ca Cv (f i) (f (i + 1))) ∧
      Filter.Tendsto (fun i => (f i).1) Filter.atTop Filter.atTop ∧
      ∀ k, (List.range (k + 1)).map f ∈ T := by
  obtain ⟨hhead, hclosed⟩ := hT
  -- every member of `T` starts with the root
  have hpre : ∀ l ∈ T, [root] <+: l := by
    intro l hl
    have := (hhead l hl).1
    cases l with
    | nil => simp at this
    | cons x tl =>
      simp only [List.head?_cons, Option.some.injEq] at this
      subst this
      exact ⟨tl, rfl⟩
  let good : List Vertex → Prop := fun l =>
    l ∈ T ∧ ∀ N : ℕ, ∃ l' ∈ T, l <+: l' ∧ N ≤ l'.length
  have hgood0 : good [root] := by
    refine ⟨?_, fun N => ?_⟩
    · obtain ⟨l, hl, hl1⟩ := hlong 1
      refine hclosed l hl [root] (by simp) (hpre l hl)
    · obtain ⟨l, hl, hlN⟩ := hlong N
      exact ⟨l, hl, hpre l hl, hlN⟩
  have hstep : ∀ l, good l → ∃ v, good (l ++ [v]) := by
    intro l hl
    by_contra hcon
    push Not at hcon
    have hC := hfin l hl.1
    have hev : ∀ v ∈ {v : Vertex | l ++ [v] ∈ T}, ∀ᶠ N : ℕ in Filter.atTop,
        ∀ l' ∈ T, l ++ [v] <+: l' → l'.length < N := by
      intro v hv
      have h1 := hcon v
      simp only [good, not_and, not_forall, not_exists] at h1
      obtain ⟨N0, hN0⟩ := h1 hv
      refine Filter.eventually_atTop.mpr ⟨N0, fun N hN l' hl' hpl' => ?_⟩
      have := hN0 l' hl'
      by_contra hge
      exact this hpl' (by omega)
    have hall := (Filter.eventually_all_finite hC).mpr hev
    obtain ⟨N, hN, hNl⟩ := (hall.and (Filter.eventually_ge_atTop (l.length + 1))).exists
    obtain ⟨l', hl'T, hpl', hlen⟩ := hl.2 N
    obtain ⟨s, rfl⟩ := hpl'
    cases s with
    | nil => simp at hlen; omega
    | cons w rest =>
      have hprefix : l ++ [w] <+: l ++ w :: rest := ⟨rest, by simp⟩
      have hwT : l ++ [w] ∈ T := hclosed _ hl'T _ (by simp) hprefix
      have := hN w hwT _ hl'T hprefix
      omega
  choose nxt hnxt using hstep
  let g : ℕ → {l // good l} := fun k =>
    Nat.rec ⟨[root], hgood0⟩ (fun _ s => ⟨s.1 ++ [nxt s.1 s.2], hnxt s.1 s.2⟩) k
  let F : ℕ → Vertex := fun k =>
    Nat.casesOn k root (fun j => nxt (g j).1 (g j).2)
  have hg0 : (g 0).1 = [root] := rfl
  have hgs : ∀ k, (g (k + 1)).1 = (g k).1 ++ [F (k + 1)] := fun k => rfl
  have hgF : ∀ k, (g k).1 = (List.range (k + 1)).map F := by
    intro k
    induction k with
    | zero => simp [hg0, F]
    | succ k ih => rw [hgs, ih, List.range_succ (n := k + 1), List.map_append]; simp
  have hgT : ∀ k, (List.range (k + 1)).map F ∈ T := fun k => hgF k ▸ (g k).2.1
  have hedge : ∀ i, edgeOK n Ca Cv (F i) (F (i + 1)) := by
    intro i
    have hch := (hhead _ (hgT (i + 1))).2
    rw [List.range_succ (n := i + 1), List.map_append, List.isChain_append] at hch
    have hlast : ((List.range (i + 1)).map F).getLast? = some (F i) := by
      rw [List.range_succ]; simp
    exact hch.2.2 (F i) hlast (F (i + 1)) (by simp)
  refine ⟨F, rfl, hedge, ?_, hgT⟩
  exact (strictMono_nat_of_lt_succ (fun i => (hedge i).1)).tendsto_atTop

theorem compactnessPart_proof : compactnessPart := by
  intro n _ Ca Cv hCa _ t0 A0 B0 _ T hT
  have hfin : ∀ l ∈ T, {v : Vertex | l ++ [v] ∈ T}.Finite := by
    intro l hl
    have hne : l ≠ [] := by
      intro h; have := (hT.1 l hl).1; simp [h] at this
    obtain ⟨p, hp⟩ : ∃ p, l.getLast? = some p := by
      cases h : l.getLast? with
      | none => simp [List.getLast?_eq_none_iff] at h; exact absurd h hne
      | some p => exact ⟨p, rfl⟩
    refine Set.Finite.subset (edge_finite n Ca Cv hCa p) ?_
    intro v hv
    have hch := (hT.1 _ hv).2
    rw [List.isChain_append] at hch
    exact hch.2.2 p hp v (by simp)
  refine ⟨hfin, ⟨fun hlong => konig n Ca Cv _ T hT hfin hlong, ?_⟩⟩
  rintro ⟨f, -, -, -, hf⟩ N
  exact ⟨(List.range (N + 1)).map f, hf N, by simp⟩

theorem claim : statement :=
  ⟨localPart_proof, pricePart_proof, admissionPart_proof, compactnessPart_proof⟩

end Collatz.L12988
