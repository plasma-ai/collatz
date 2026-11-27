/-
Collatz/G2Divergence/L169_IndexFixedRecordIdentity/Proof.lean -- proof of
claim L169.

Wiki claim: wiki/theory/g2_divergence/div/L169_index_fixed_record_identity
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The map is well defined: for odd `n`, `q n + d` is odd plus odd, hence
  even, and positive (`q ≥ 3`, `d ≥ -1`); its 2-adic valuation is `≥ 1`,
  the quotient is exact, positive and odd (`step_facts`), so the orbit
  stays odd positive (`orbit_pos_odd`).
* Units mod `p^j`: `2 * 2⁻¹ = 1` (`two_mul_inv`), and `q^k = 0` for
  `k ≥ j` (`q_pow_eq_zero`).
* (b) is the map's defining relation `2^{a_k} n_{k+1} = q n_k + d`
  reduced mod `p^j` and divided by the unit `2^{a_k}`
  (`record_succ`); iterating it, the record stream is the recursion's
  solution from the seed `R_0` (`record_eq_recursionSol`).
* The recursion's telescoped closed form
  `S_k = q^k 2^{-A_k} S_0 + d sum_{m<k} q^m 2^{-(A_k - A_{k-m})}`
  (`recursionSol_closed`) is the prose's orbit identity (*) divided by
  `2^{A_k}`; at the orbit seed `S_0 = q n_0 + d` the seed term becomes
  `q^{k+1} 2^{-A_k} n_0` plus the `m = k` summand, and reducing mod `p^j`
  for `k + 1 ≥ j` kills it and every summand with `m ≥ j`
  (`window_identity`), which is (a).
* The exponent `A_k - A_{k-m}` is the window sum over `[k-m, k)`
  (`prefixSum_sub`), reindexed from the top (`window_sum_eq`), so equal
  windows give equal records (`window_determined`).
* (c): the difference of two solutions obeys the homogeneous recursion,
  so it is `q^k 2^{-A_k}` times the seed difference
  (`recursionSol_sub`); with `q^k = 0` for `k ≥ j` every seed agrees with
  the orbit-true record and with the convention seed `d`.
* The accessible coset is the image of `t ↦ p t + r` on `[0, p^{j-1})`,
  `r` the least residue of `d` mod `p`, injectively
  (`card_accessibleCoset`); records lie in it since `p | q n_k`
  (`record_mem`).
-/
import Collatz.G2Divergence.L169_IndexFixedRecordIdentity.Statement
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Set.Card
import Mathlib.Tactic.LinearCombination

namespace Collatz.L169

open Finset

/-! The map is well defined -/

theorem IsDriver.three_le {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) : 3 ≤ p := by
  have := hD.1.two_le
  have := hD.2.1
  omega

theorem qn_add_d_pos {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {n : ℤ} (hn : 0 < n) :
    0 < q * n + d := by
  have h3 : (3 : ℤ) ≤ p := by exact_mod_cast hD.three_le
  obtain ⟨-, -, rfl, hd⟩ := hD
  have : -1 ≤ d := by rcases hd with rfl | rfl <;> norm_num
  nlinarith

theorem qn_add_d_even {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {n : ℤ} (hn : Odd n) :
    Even (q * n + d) := by
  obtain ⟨hp, hp2, rfl, hd⟩ := hD
  have hq : Odd (p : ℤ) := by exact_mod_cast hp.odd_of_ne_two hp2
  have hdo : Odd d := by rcases hd with rfl | rfl <;> decide
  exact (hq.mul hn).add_odd hdo

theorem step_facts {a : ℤ} (ha : 0 < a) (he : Even a) :
    1 ≤ padicValInt 2 a ∧ 2 ^ padicValInt 2 a * (a / 2 ^ padicValInt 2 a) = a ∧
      0 < a / 2 ^ padicValInt 2 a ∧ Odd (a / 2 ^ padicValInt 2 a) := by
  have hdvd : (2 : ℤ) ^ padicValInt 2 a ∣ a := by exact_mod_cast padicValInt_dvd (p := 2) a
  have hmul : 2 ^ padicValInt 2 a * (a / 2 ^ padicValInt 2 a) = a := Int.mul_ediv_cancel' hdvd
  have hpos : (0 : ℤ) < 2 ^ padicValInt 2 a := by positivity
  refine ⟨?_, hmul, ?_, ?_⟩
  · have h := (padicValInt_dvd_iff (p := 2) 1 a).mp (by simpa using he.two_dvd)
    omega
  · by_contra hc
    nlinarith [not_lt.mp hc]
  · rw [← Int.not_even_iff_odd]
    rintro ⟨c, hc⟩
    have h2 : ((2 : ℕ) : ℤ) ^ (padicValInt 2 a + 1) ∣ a :=
      ⟨c, by rw [pow_succ]; push_cast; linear_combination hmul.symm + 2 ^ padicValInt 2 a * hc⟩
    have h := (padicValInt_dvd_iff (p := 2) _ a).mp h2
    omega

theorem orbit_pos_odd {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {n₀ : ℤ} (hn₀ : 0 < n₀)
    (ho : Odd n₀) (k : ℕ) : 0 < orbit q d n₀ k ∧ Odd (orbit q d n₀ k) := by
  induction k with
  | zero => exact ⟨hn₀, ho⟩
  | succ k ih =>
    have hs := step_facts (qn_add_d_pos hD ih.1) (qn_add_d_even hD ih.2)
    exact ⟨hs.2.2.1, hs.2.2.2⟩

theorem letter_facts {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {n₀ : ℤ} (hn₀ : 0 < n₀)
    (ho : Odd n₀) (k : ℕ) :
    1 ≤ letter q d n₀ k ∧
      2 ^ letter q d n₀ k * orbit q d n₀ (k + 1) = q * orbit q d n₀ k + d := by
  have h := orbit_pos_odd hD hn₀ ho k
  have hs := step_facts (qn_add_d_pos hD h.1) (qn_add_d_even hD h.2)
  exact ⟨hs.1, hs.2.1⟩

/-! Units mod `p^j` -/

theorem two_mul_inv {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) (j : ℕ) :
    (2 : ZMod (p ^ j)) * 2⁻¹ = 1 := by
  have hcop : Nat.Coprime 2 (p ^ j) :=
    Nat.Coprime.pow_right _ ((Nat.coprime_primes Nat.prime_two hD.1).mpr (Ne.symm hD.2.1))
  simpa using ZMod.coe_mul_inv_eq_one 2 hcop

theorem two_inv_pow_mul {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) (j e : ℕ) :
    ((2 : ZMod (p ^ j))⁻¹) ^ e * 2 ^ e = 1 := by
  rw [← mul_pow, mul_comm, two_mul_inv hD, one_pow]

theorem q_pow_eq_zero {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {j k : ℕ} (h : j ≤ k) :
    (q : ZMod (p ^ j)) ^ k = 0 := by
  obtain ⟨-, -, rfl, -⟩ := hD
  rw [Int.cast_natCast, ← Nat.cast_pow, ZMod.natCast_eq_zero_iff]
  exact pow_dvd_pow p h

/-! (b): the cocycle recursion -/

theorem record_succ {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {n₀ : ℤ} (hn₀ : 0 < n₀)
    (ho : Odd n₀) (j k : ℕ) :
    record p q d n₀ (k + 1) j =
      (d : ZMod (p ^ j)) + (q : ZMod (p ^ j)) * (2⁻¹) ^ letter q d n₀ k *
        record p q d n₀ k j := by
  have hdiv := (letter_facts hD hn₀ ho k).2
  have hcast : (2 : ZMod (p ^ j)) ^ letter q d n₀ k * (orbit q d n₀ (k + 1) : ZMod (p ^ j)) =
      ((q * orbit q d n₀ k + d : ℤ) : ZMod (p ^ j)) := by
    rw [← hdiv]; push_cast; ring
  have hN : (orbit q d n₀ (k + 1) : ZMod (p ^ j)) =
      (2⁻¹) ^ letter q d n₀ k * ((q * orbit q d n₀ k + d : ℤ) : ZMod (p ^ j)) := by
    rw [← hcast, ← mul_assoc, two_inv_pow_mul hD, one_mul]
  simp only [record]
  rw [Int.cast_add, Int.cast_mul, hN]
  ring

/-- The record stream is the recursion's solution from the seed `R_0`. -/
theorem record_eq_recursionSol {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {n₀ : ℤ}
    (hn₀ : 0 < n₀) (ho : Odd n₀) (j k : ℕ) :
    record p q d n₀ k j = recursionSol p j q d (letter q d n₀) (record p q d n₀ 0 j) k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [record_succ hD hn₀ ho, ih, recursionSol]

/-! The telescoped closed form of the recursion -/

theorem prefix_mono (a : ℕ → ℕ) {m n : ℕ} (h : m ≤ n) :
    ∑ i ∈ range m, a i ≤ ∑ i ∈ range n, a i :=
  Finset.sum_le_sum_of_subset (Finset.range_subset_range.mpr h)

theorem recursionSol_closed (p j : ℕ) (q d : ℤ) (a : ℕ → ℕ) (S₀ : ZMod (p ^ j)) (k : ℕ) :
    recursionSol p j q d a S₀ k =
      (q : ZMod (p ^ j)) ^ k * (2⁻¹) ^ (∑ i ∈ range k, a i) * S₀ +
        (d : ZMod (p ^ j)) * ∑ m ∈ range k, (q : ZMod (p ^ j)) ^ m *
          (2⁻¹) ^ (∑ i ∈ range k, a i - ∑ i ∈ range (k - m), a i) := by
  induction k with
  | zero => simp [recursionSol]
  | succ k ih =>
    have hA : ∑ i ∈ range (k + 1), a i = ∑ i ∈ range k, a i + a k := Finset.sum_range_succ a k
    rw [recursionSol, ih, hA, Finset.sum_range_succ']
    have hterm : ∀ m ∈ range k,
        (q : ZMod (p ^ j)) ^ (m + 1) *
            (2⁻¹) ^ (∑ i ∈ range k, a i + a k - ∑ i ∈ range (k + 1 - (m + 1)), a i) =
          (q : ZMod (p ^ j)) * (2⁻¹) ^ a k * ((q : ZMod (p ^ j)) ^ m *
            (2⁻¹) ^ (∑ i ∈ range k, a i - ∑ i ∈ range (k - m), a i)) := by
      intro m _
      have hmono := prefix_mono a (Nat.sub_le k m)
      rw [Nat.add_sub_add_right,
        show ∑ i ∈ range k, a i + a k - ∑ i ∈ range (k - m), a i =
          a k + (∑ i ∈ range k, a i - ∑ i ∈ range (k - m), a i) by omega,
        pow_add, pow_succ]
      ring
    rw [Finset.sum_congr rfl hterm, ← Finset.mul_sum]
    simp only [Nat.sub_zero, hA, Nat.sub_self, pow_zero, pow_add, pow_succ]
    ring

/-! (c): seed washout -/

theorem recursionSol_sub (p j : ℕ) (q d : ℤ) (a : ℕ → ℕ) (S₀ S₀' : ZMod (p ^ j)) (k : ℕ) :
    recursionSol p j q d a S₀ k - recursionSol p j q d a S₀' k =
      (q : ZMod (p ^ j)) ^ k * (2⁻¹) ^ (∑ i ∈ range k, a i) * (S₀ - S₀') := by
  induction k with
  | zero => simp [recursionSol]
  | succ k ih =>
    have h : recursionSol p j q d a S₀ (k + 1) - recursionSol p j q d a S₀' (k + 1) =
        (q : ZMod (p ^ j)) * (2⁻¹) ^ a k *
          (recursionSol p j q d a S₀ k - recursionSol p j q d a S₀' k) := by
      simp only [recursionSol]; ring
    rw [h, ih, Finset.sum_range_succ, pow_add, pow_succ]
    ring

theorem recursionSol_eq_of_le {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {j : ℕ} (a : ℕ → ℕ)
    (S₀ S₀' : ZMod (p ^ j)) {k : ℕ} (hk : j ≤ k) :
    recursionSol p j q d a S₀ k = recursionSol p j q d a S₀' k := by
  rw [← sub_eq_zero, recursionSol_sub, q_pow_eq_zero hD hk, zero_mul, zero_mul]

/-! (a): the index-fixed window identity -/

theorem window_identity {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {n₀ : ℤ} (hn₀ : 0 < n₀)
    (ho : Odd n₀) {j : ℕ} (hj : 1 ≤ j) {k : ℕ} (hk : j - 1 ≤ k) :
    record p q d n₀ k j =
      (d : ZMod (p ^ j)) * ∑ m ∈ range j,
        (q : ZMod (p ^ j)) ^ m * (2⁻¹) ^ (prefixSum q d n₀ k - prefixSum q d n₀ (k - m)) := by
  rw [record_eq_recursionSol hD hn₀ ho, recursionSol_closed]
  simp only [prefixSum]
  set F : ℕ → ZMod (p ^ j) := fun m => (q : ZMod (p ^ j)) ^ m *
    (2⁻¹) ^ (∑ i ∈ range k, letter q d n₀ i - ∑ i ∈ range (k - m), letter q d n₀ i) with hF
  have hsplit : ∑ m ∈ range (k + 1), F m = ∑ m ∈ range j, F m := by
    rw [← Finset.sum_range_add_sum_Ico _ (by omega : j ≤ k + 1),
      Finset.sum_eq_zero (s := Finset.Ico j (k + 1)) (fun m hm => by
        simp only [hF, q_pow_eq_zero hD (Finset.mem_Ico.mp hm).1, zero_mul]), add_zero]
  rw [← hsplit, Finset.sum_range_succ]
  have hFk : F k = (q : ZMod (p ^ j)) ^ k * (2⁻¹) ^ (∑ i ∈ range k, letter q d n₀ i) := by
    simp [hF]
  have hqk : (q : ZMod (p ^ j)) ^ k * q = 0 := by
    rw [← pow_succ]; exact q_pow_eq_zero hD (by omega)
  rw [hFk]
  simp only [record, orbit]
  push_cast
  linear_combination ((2⁻¹ : ZMod (p ^ j)) ^ (∑ i ∈ range k, letter q d n₀ i) *
    (n₀ : ZMod (p ^ j))) * hqk

theorem prefixSum_sub (q d n₀ : ℤ) (k m : ℕ) :
    prefixSum q d n₀ k - prefixSum q d n₀ (k - m) =
      ∑ i ∈ Finset.Ico (k - m) k, letter q d n₀ i := by
  have := Finset.sum_range_add_sum_Ico (letter q d n₀) (Nat.sub_le k m)
  simp only [prefixSum]
  omega

theorem window_sum_eq (f g : ℕ → ℕ) {j k k' m : ℕ} (hm : m ≤ j - 1)
    (hfg : ∀ i : ℕ, 1 ≤ i → i ≤ j - 1 → f (k - i) = g (k' - i))
    (hk : m ≤ k) (hk' : m ≤ k') :
    ∑ i ∈ Finset.Ico (k - m) k, f i = ∑ i ∈ Finset.Ico (k' - m) k', g i := by
  rw [Finset.sum_Ico_eq_sum_range, Finset.sum_Ico_eq_sum_range,
    show k - (k - m) = m by omega, show k' - (k' - m) = m by omega]
  refine Finset.sum_congr rfl fun t ht => ?_
  have ht' := Finset.mem_range.mp ht
  rw [show k - m + t = k - (m - t) by omega, show k' - m + t = k' - (m - t) by omega]
  exact hfg (m - t) (by omega) (by omega)

theorem window_determined {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {n₀ n₀' : ℤ}
    (hn₀ : 0 < n₀) (ho : Odd n₀) (hn₀' : 0 < n₀') (ho' : Odd n₀') {j : ℕ} (hj : 1 ≤ j)
    {k k' : ℕ} (hk : j - 1 ≤ k) (hk' : j - 1 ≤ k')
    (hw : ∀ i : ℕ, 1 ≤ i → i ≤ j - 1 → letter q d n₀ (k - i) = letter q d n₀' (k' - i)) :
    record p q d n₀ k j = record p q d n₀' k' j := by
  rw [window_identity hD hn₀ ho hj hk, window_identity hD hn₀' ho' hj hk']
  congr 1
  refine Finset.sum_congr rfl fun m hm => ?_
  have hm' := Finset.mem_range.mp hm
  rw [prefixSum_sub q d n₀ k m, prefixSum_sub q d n₀' k' m,
    window_sum_eq _ _ (by omega : m ≤ j - 1) hw (by omega) (by omega)]

/-! The accessible coset -/

theorem record_mem {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {j : ℕ} (hj : 1 ≤ j) (n₀ : ℤ)
    (k : ℕ) : record p q d n₀ k j ∈ accessibleCoset p j d := by
  obtain ⟨hp, -, rfl, -⟩ := hD
  have : NeZero (p ^ j) := ⟨pow_ne_zero _ hp.ne_zero⟩
  show (((record p p d n₀ k j).val : ℕ) : ℤ) ≡ d [ZMOD p]
  rw [record, ZMod.val_intCast]
  have h1 := Int.mod_modEq ((p : ℤ) * orbit p d n₀ k + d) ((p ^ j : ℕ) : ℤ)
  have h2 := h1.of_dvd (by exact_mod_cast dvd_pow_self p (by omega : j ≠ 0) :
    (p : ℤ) ∣ ((p ^ j : ℕ) : ℤ))
  refine h2.trans (Int.modEq_iff_dvd.mpr ⟨-orbit p d n₀ k, by ring⟩)

theorem card_accessibleCoset {p : ℕ} {q d : ℤ} (hD : IsDriver p q d) {j : ℕ} (hj : 1 ≤ j) :
    Nat.card (accessibleCoset p j d) = p ^ (j - 1) := by
  obtain ⟨hp, -, -, -⟩ := hD
  have : NeZero (p ^ j) := ⟨pow_ne_zero _ hp.ne_zero⟩
  have hp0 : (0 : ℤ) < p := by exact_mod_cast hp.pos
  have hpj : p ^ j = p * p ^ (j - 1) := by
    rw [← pow_succ']; congr 1; omega
  set r : ℕ := (d % p).toNat with hr
  have hrd : ((r : ℕ) : ℤ) = d % p := Int.toNat_of_nonneg (Int.emod_nonneg _ hp0.ne')
  have hr_lt : r < p := by
    have := Int.emod_lt_of_pos d hp0
    omega
  have hmem : ∀ y : ℕ, ((y : ℤ) ≡ d [ZMOD p]) ↔ y % p = r := by
    intro y
    unfold Int.ModEq
    rw [← hrd, ← Int.natCast_mod]
    exact_mod_cast Iff.rfl
  have hval : ∀ t : ℕ, t < p ^ (j - 1) →
      ((p * t + r : ℕ) : ZMod (p ^ j)).val = p * t + r := by
    intro t ht
    rw [ZMod.val_natCast, Nat.mod_eq_of_lt]
    rw [hpj]
    have : p * t + r < p * (t + 1) := by rw [Nat.mul_succ]; omega
    exact lt_of_lt_of_le this (Nat.mul_le_mul_left _ ht)
  have hset : accessibleCoset p j d =
      (fun t : ℕ => ((p * t + r : ℕ) : ZMod (p ^ j))) '' (Finset.range (p ^ (j - 1)) : Set ℕ) := by
    ext x
    constructor
    · intro hx
      have hx' : x.val % p = r := (hmem x.val).mp hx
      refine ⟨x.val / p, ?_, ?_⟩
      · have hlt : x.val < p * p ^ (j - 1) := by rw [← hpj]; exact ZMod.val_lt x
        simp only [Finset.coe_range, Set.mem_Iio]
        exact (Nat.div_lt_iff_lt_mul hp.pos).mpr (by rw [mul_comm]; exact hlt)
      · simp only
        rw [← hx', Nat.div_add_mod, ZMod.natCast_zmod_val]
    · rintro ⟨t, ht, rfl⟩
      simp only [Finset.coe_range, Set.mem_Iio] at ht
      show ((((p * t + r : ℕ) : ZMod (p ^ j)).val : ℕ) : ℤ) ≡ d [ZMOD p]
      rw [hmem, hval t ht, Nat.mul_add_mod, Nat.mod_eq_of_lt hr_lt]
  rw [Nat.card_coe_set_eq, hset, Set.InjOn.ncard_image, Set.ncard_coe_finset, Finset.card_range]
  intro t ht t' ht' h
  simp only [Finset.coe_range, Set.mem_Iio] at ht ht'
  have h' := congrArg ZMod.val h
  simp only at h'
  rw [hval t ht, hval t' ht'] at h'
  exact Nat.eq_of_mul_eq_mul_left hp.pos (by omega)

/-! The claim -/

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro p q d hD
    refine ⟨fun n hn => qn_add_d_even hD hn, fun n₀ hn₀ ho k => ?_⟩
    exact ⟨(orbit_pos_odd hD hn₀ ho k).1, (orbit_pos_odd hD hn₀ ho k).2,
      (letter_facts hD hn₀ ho k).1, (letter_facts hD hn₀ ho k).2⟩
  · intro p q d hD j hj
    exact ⟨two_mul_inv hD j, card_accessibleCoset hD hj,
      fun n₀ _ _ k => record_mem hD hj n₀ k⟩
  · intro p q d hD
    refine ⟨fun n₀ hn₀ ho j hj k hk => window_identity hD hn₀ ho hj hk,
      fun n₀ k m _ => prefixSum_sub q d n₀ k m, ?_⟩
    intro n₀ n₀' hn₀ ho hn₀' ho' j hj k k' hk hk' hw
    exact window_determined hD hn₀ ho hn₀' ho' hj hk hk' hw
  · intro p q d hD n₀ hn₀ ho j _ k
    exact record_succ hD hn₀ ho j k
  · intro p q d hD j _
    refine ⟨fun a S₀ S₀' k => recursionSol_sub p j q d a S₀ S₀' k,
      fun k hk => q_pow_eq_zero hD hk, ?_, ?_⟩
    · intro n₀ hn₀ ho S₀ k hk
      rw [record_eq_recursionSol hD hn₀ ho]
      exact recursionSol_eq_of_le hD _ _ _ hk
    · intro a S₀ k hk
      exact recursionSol_eq_of_le hD a _ _ hk

end Collatz.L169
