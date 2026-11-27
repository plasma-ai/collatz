/-
Collatz/ModelsComputation/L5156_ExcursionHeadFamily/Proof.lean -- proof of
claim L5156.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5156_excursion_head_family
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parametrization: a state of the domain has `t = 2 + 3^d (2u')` with `u'`
  an odd ternary unit, and `2 + 4^d (2u') = 2m` with `m = 1 + 4^d u'`
  (`dom_param`, `s_param`, `dom_facts`).
* The burst chain `n_i = 1 + 4^i 3^(d-i) (2u')` (`nn`): the burst of the
  address of `n_(i+1)` is the address of `n_i` (`chain_step`), the address
  of `n_d` is `P(x)` and that of `n_0 = H(x)` is `x` (`dom_facts`), so
  `Q^d P(x) = x` (`chain_iter`) through states (`chain_isSt`).
* The height inequality (3) is the natural-number inequality
  `height_nat`; the vector `k_x` telescopes (`pushL_delta`,
  `pushL_iter_delta`, `pushL_sum_delta`) and has norm `d`
  (`headFamily_holds`).
* The incoming reconstruction: `fwd` computes `e`, `u`, `t` from `P(x)` and
  recovers `x`; `bwd` shows the recovered state lies in the domain and maps
  to `p`; they give `injective_holds`, `preimage_holds`, `preimageIs_holds`.
* The congruence form (6) of the domain: `core_iff` (divisibility form) and
  `zmod_iff` (`ZMod` with the inverse of `4^d`), assembled in
  `depthDomain_holds`.
* The sparse classes: the powers of `4` cover the residues `1 mod 3` modulo
  `3^L` (`exists_four_pow`, by lifting the exponent `v3(4^n - 1) = 1 +
  v3(n)` and counting), which gives exponents `n` in infinitely many classes
  with `4^(n+d) = 4^d - 3^d + 3^(s+d)` modulo `3^(s+d+1)` and so the exact
  valuations `d` and `s` (`valuations_of_modEq`, `sparse_of`,
  `sparse_holds`).
* `claim` composes the parts.
-/
import Collatz.ModelsComputation.L5156_ExcursionHeadFamily.Statement
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Proof
import Mathlib

namespace Collatz.L5156

/-! ## Parametrization of the domain -/

theorem three_pow_mod_four (d : ℕ) : 3 ^ d % 4 = 1 ∨ 3 ^ d % 4 = 3 := by
  induction d with
  | zero => left; rfl
  | succ d ih => rw [pow_succ]; omega

theorem three_pow_odd (d : ℕ) : 3 ^ d % 2 = 1 := by
  rcases three_pow_mod_four d with h | h <;> omega

/-- A state of the domain has `t = 2 + 3^d (2u')` with `u'` an odd ternary unit. -/
theorem dom_param {x : L5150.State} (hx : inDom x) :
    ∃ u' : ℕ, Odd u' ∧ ¬ 3 ∣ u' ∧ tVal x.1 = 2 + 3 ^ depth x.1 * (2 * u') ∧
      uVal x.1 = 2 * u' := by
  obtain ⟨⟨hj, _⟩, hd, _⟩ := hx
  obtain ⟨hx1, hx2, _, _⟩ := x.2
  have h4 : 4 ∣ tVal x.1 := by
    unfold tVal
    exact Dvd.dvd.mul_right (by
      obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hj
      rw [hk, pow_add]; exact Dvd.dvd.mul_right (by norm_num) _) _
  have ht : 4 ≤ tVal x.1 := by
    unfold tVal
    calc 4 = 2 ^ 2 * 1 := by norm_num
      _ ≤ 2 ^ x.1.1 * x.1.2 := Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num) hj) hx2
  have hne : tVal x.1 - 2 ≠ 0 := by omega
  have hdvd : 3 ^ depth x.1 ∣ tVal x.1 - 2 := pow_padicValNat_dvd
  obtain ⟨u, hu⟩ := hdvd
  have hndvd : ¬ 3 ^ (depth x.1 + 1) ∣ tVal x.1 - 2 := pow_succ_padicValNat_not_dvd hne
  have hu3 : ¬ 3 ∣ u := by
    rintro ⟨w, rfl⟩
    exact hndvd ⟨w, by rw [hu]; ring⟩
  have hu4 : u % 4 = 2 := by
    have h1 : (3 ^ depth x.1 * u) % 4 = 2 := by omega
    have := Nat.mul_mod (3 ^ depth x.1) u 4
    rcases three_pow_mod_four (depth x.1) with h | h <;> rw [h] at this <;> omega
  refine ⟨u / 2, by rw [Nat.odd_iff]; omega, fun h => hu3 (by omega), ?_, ?_⟩
  · have : 2 * (u / 2) = u := by omega
    rw [this]; omega
  · unfold uVal
    rw [hu, Nat.mul_div_cancel_left _ (by positivity)]
    omega

/-- The `3`-adic valuation of `2 + 4^d (2u')` is that of `m = 1 + 4^d u'`; the
cofactor `w` of `3^s` is a unit of `ZMod 6`. -/
theorem s_param {d u' : ℕ} (hd : 1 ≤ d) :
    ∃ w : ℕ, Nat.Coprime w 6 ∧
      1 + 4 ^ d * u' = 3 ^ padicValNat 3 (2 + 4 ^ d * (2 * u')) * w := by
  have hm : 2 + 4 ^ d * (2 * u') = 2 * (1 + 4 ^ d * u') := by ring
  have hm0 : 1 + 4 ^ d * u' ≠ 0 := by omega
  have hmodd : (1 + 4 ^ d * u') % 2 = 1 := by
    have : 2 ∣ 4 ^ d * u' := Dvd.dvd.mul_right (dvd_pow (by norm_num) (by omega)) _
    omega
  have hv : padicValNat 3 (2 + 4 ^ d * (2 * u')) = padicValNat 3 (1 + 4 ^ d * u') := by
    rw [hm, padicValNat.mul (by norm_num) hm0]
    have : padicValNat 3 2 = 0 := padicValNat.eq_zero_of_not_dvd (by norm_num)
    omega
  rw [hv]
  generalize 1 + 4 ^ d * u' = m at hm0 hmodd ⊢
  obtain ⟨w, hw⟩ : 3 ^ padicValNat 3 m ∣ m := pow_padicValNat_dvd
  have hnd : ¬ 3 ^ (padicValNat 3 m + 1) ∣ m := pow_succ_padicValNat_not_dvd hm0
  refine ⟨w, L5150.coprime_six_iff.mpr ⟨?_, ?_⟩, hw⟩
  · rintro ⟨k, rfl⟩
    have h3 := three_pow_odd (padicValNat 3 m)
    have : m = 2 * (3 ^ padicValNat 3 m * k) := hw.trans (by ring)
    omega
  · rintro ⟨k, rfl⟩
    exact hnd ⟨k, hw.trans (by ring)⟩

/-! ## The burst chain `n_i = 1 + 4^i 3^(d-i) u` -/

/-- `n_i = 1 + 4^i 3^(d-i) (2u')`. -/
def nn (d u' i : ℕ) : ℕ :=
  1 + 2 * 4 ^ i * 3 ^ (d - i) * u'

/-- A pair that is a state of `X`. -/
def IsSt (p : ℕ × ℕ) : Prop :=
  1 ≤ p.1 ∧ 1 ≤ p.2 ∧ Nat.Coprime p.2 6 ∧ p ≠ (1, 1)

/-- The address of `2m - 1` for odd `m`: `m = 3^b q`, address `(1 + b, q)`. -/
theorem burstAddr_two_mul {m : ℕ} (hm : m % 2 = 1) :
    ∃ b q : ℕ, Nat.Coprime q 6 ∧ m = 3 ^ b * q ∧ L5150.burstAddr (2 * m - 1) = (1 + b, q) := by
  obtain ⟨b, q, hq3, hmq⟩ := Nat.exists_eq_pow_mul_and_not_dvd (show m ≠ 0 by omega) 3
    (by norm_num)
  have hq2 : ¬ 2 ∣ q := by
    rintro ⟨k, rfl⟩
    have := three_pow_odd b
    have : m = 2 * (3 ^ b * k) := hmq.trans (by ring)
    omega
  have hq : Nat.Coprime q 6 := L5150.coprime_six_iff.mpr ⟨hq2, hq3⟩
  refine ⟨b, q, hq, hmq, ?_⟩
  have hpos : 3 ^ b * q ≠ 0 := hmq ▸ (show m ≠ 0 by omega)
  have h2m : 2 * m = 2 ^ 1 * 3 ^ b * q := by rw [hmq]; ring
  rw [L5150.burstAddr_eq, show 2 * m - 1 + 1 = 2 ^ 1 * 3 ^ b * q by omega]
  exact L5150.addr_eq 1 b q hq

/-- The state of an address of `2m - 1` with `m` odd and `m > 1`. -/
theorem isSt_burstAddr {m : ℕ} (hm : m % 2 = 1) (hm1 : 1 < m) :
    IsSt (L5150.burstAddr (2 * m - 1)) := by
  obtain ⟨b, q, hq, hmq, h⟩ := burstAddr_two_mul hm
  rw [h]
  refine ⟨by simp, ?_, hq, ?_⟩
  · simp only
    rcases Nat.eq_zero_or_pos q with h0 | h0
    · subst h0; simp at hmq; omega
    · exact h0
  · intro h1
    simp only [Prod.mk.injEq] at h1
    obtain ⟨h1, h2⟩ := h1
    have : b = 0 := by omega
    subst this; subst h2
    simp at hmq; omega

/-- The burst of a head address of `2m - 1` is the address of `n'`, where `3m - 1 = 2n'`. -/
theorem burstSucc_addr {m n' : ℕ} (hm : m % 2 = 1) (hn' : n' % 2 = 1) (h : 3 * m = 2 * n' + 1) :
    L5150.burstSucc (L5150.burstAddr (2 * m - 1)) = L5150.burstAddr n' := by
  obtain ⟨b, q, hq, hmq, h1⟩ := burstAddr_two_mul hm
  rw [h1]
  simp only [L5150.burstSucc]
  rw [show 3 ^ (1 + b) * q - 1 = 2 ^ 1 * n' by
    rw [show 3 ^ (1 + b) * q = 3 * (3 ^ b * q) by ring, ← hmq]; omega]
  rw [oddPart_two_pow_mul (Nat.odd_iff.mpr hn')]

theorem nn_odd (d u' i : ℕ) : nn d u' i % 2 = 1 := by
  unfold nn
  have : 2 ∣ 2 * 4 ^ i * 3 ^ (d - i) * u' := ⟨4 ^ i * 3 ^ (d - i) * u', by ring⟩
  omega

/-- `n_i + 1 = 2 m_i`, `m_i = 1 + 4^i 3^(d-i) u'`. -/
theorem nn_succ (d u' i : ℕ) : nn d u' i + 1 = 2 * (1 + 4 ^ i * 3 ^ (d - i) * u') := by
  unfold nn; ring

theorem mm_odd {d u' i : ℕ} (hi : 1 ≤ i) : (1 + 4 ^ i * 3 ^ (d - i) * u') % 2 = 1 := by
  have : 2 ∣ 4 ^ i * 3 ^ (d - i) * u' :=
    Dvd.dvd.mul_right (Dvd.dvd.mul_right (dvd_pow (by norm_num) (by omega)) _) _
  omega

theorem chain_step {d u' i : ℕ} (hi : i + 1 ≤ d) :
    L5150.burstSucc (L5150.burstAddr (nn d u' (i + 1))) = L5150.burstAddr (nn d u' i) := by
  obtain ⟨e, rfl⟩ := Nat.exists_eq_add_of_le hi
  have h1 : nn (i + 1 + e) u' (i + 1) + 1 = 2 * (1 + 4 ^ (i + 1) * 3 ^ e * u') := by
    rw [nn_succ, show i + 1 + e - (i + 1) = e by omega]
  have hm : (1 + 4 ^ (i + 1) * 3 ^ e * u') % 2 = 1 := by
    have := mm_odd (d := i + 1 + e) (u' := u') (i := i + 1) (by omega)
    rwa [show i + 1 + e - (i + 1) = e by omega] at this
  rw [show nn (i + 1 + e) u' (i + 1) = 2 * (1 + 4 ^ (i + 1) * 3 ^ e * u') - 1 by omega]
  refine burstSucc_addr hm (nn_odd _ _ _) ?_
  unfold nn
  rw [show i + 1 + e - i = e + 1 by omega]
  ring

theorem chain_iter {d u' : ℕ} {k : ℕ} (hk : k ≤ d) :
    L5150.burstSucc^[k] (L5150.burstAddr (nn d u' d)) = L5150.burstAddr (nn d u' (d - k)) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih (by omega), show d - k = (d - (k + 1)) + 1 by omega,
      chain_step (by omega)]

theorem chain_isSt {d u' i : ℕ} (hu' : u' % 2 = 1) (hi : 1 ≤ i) :
    IsSt (L5150.burstAddr (nn d u' i)) := by
  have h := nn_succ d u' i
  rw [show nn d u' i = 2 * (1 + 4 ^ i * 3 ^ (d - i) * u') - 1 by omega]
  refine isSt_burstAddr (mm_odd hi) ?_
  have : 0 < 4 ^ i * 3 ^ (d - i) * u' := by
    have h3 : 0 < u' := by omega
    positivity
  omega

/-! ## The vector `k_x` -/

theorem delta_nonneg (a : ℕ × ℕ) (z : L5150.State) : 0 ≤ delta a z := by
  unfold delta; split_ifs <;> norm_num

theorem delta_summable (a : ℕ × ℕ) : Summable (delta a) := by
  apply summable_of_hasFiniteSupport
  refine Set.Finite.subset (Set.Subsingleton.finite (s := {z : L5150.State | z.1 = a})
    (fun z hz z' hz' => Subtype.ext (hz.trans hz'.symm))) ?_
  intro z hz
  by_contra h
  exact hz (by simp [delta, show z.1 ≠ a from h])

theorem tsum_delta {a : ℕ × ℕ} (ha : IsSt a) : ∑' z, delta a z = 1 := by
  rw [tsum_eq_single (⟨a, ha⟩ : L5150.State)]
  · simp [delta]
  · intro b hb
    have : b.1 ≠ a := fun h => hb (Subtype.ext h)
    simp [delta, this]

theorem pushL_delta {a : ℕ × ℕ} (ha : IsSt a) :
    L5150.pushL (delta a) = delta (L5150.burstSucc a) := by
  funext y
  unfold L5150.pushL delta
  rw [tsum_eq_single (⟨a, ha⟩ : L5150.State)]
  · by_cases h : L5150.burstSucc a = y.1
    · simp [h]
    · simp [h, Ne.symm h]
  · intro b hb
    have : b.1 ≠ a := fun h => hb (Subtype.ext h)
    simp [this]

theorem pushL_iter_delta {a : ℕ × ℕ} {k : ℕ} (h : ∀ i < k, IsSt (L5150.burstSucc^[i] a)) :
    L5150.pushL^[k] (delta a) = delta (L5150.burstSucc^[k] a) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply',
      ih (fun i hi => h i (by omega)), pushL_delta (h k (by omega))]

theorem summable_sum_delta (f : ℕ → ℕ × ℕ) (n : ℕ) :
    Summable (∑ i ∈ Finset.range n, delta (f i) : L5150.State → ℝ) := by
  induction n with
  | zero =>
    rw [Finset.range_zero, Finset.sum_empty]
    exact summable_zero
  | succ n ih =>
    rw [Finset.sum_range_succ]
    exact ih.add (delta_summable _)

theorem pushL_sum_delta (f : ℕ → ℕ × ℕ) {n : ℕ} (hf : ∀ i < n, IsSt (f i)) :
    L5150.pushL (∑ i ∈ Finset.range n, delta (f i)) =
      ∑ i ∈ Finset.range n, delta (L5150.burstSucc (f i)) := by
  induction n with
  | zero =>
    funext y
    simp [L5150.pushL]
  | succ n ih =>
    have hs := summable_sum_delta f n
    have e : (∑ i ∈ Finset.range (n + 1), delta (f i)) =
        (∑ i ∈ Finset.range n, delta (f i)) + delta (f n) := Finset.sum_range_succ _ _
    rw [e, L5150.pushL_add hs (delta_summable (f n)), ih (fun i hi => hf i (by omega)),
      pushL_delta (hf n (by omega)), Finset.sum_range_succ]

theorem pushL_neg (g : L5150.State → ℝ) : L5150.pushL (-g) = -L5150.pushL g := by
  rw [← neg_one_smul ℝ g, L5150.pushL_smul, neg_one_smul]

theorem pow_two_d (d : ℕ) (hd : 1 ≤ d) : 2 ^ (2 * d - 1) * 2 = 4 ^ d := by
  rw [← pow_succ, show 2 * d - 1 + 1 = 2 * d by omega, pow_mul]; norm_num

/-- All the data of a state of the domain. -/
theorem dom_facts {x : L5150.State} (hx : inDom x) :
    ∃ u' w : ℕ, u' % 2 = 1 ∧ tVal x.1 = 2 + 3 ^ depth x.1 * (2 * u') ∧
      uVal x.1 = 2 * u' ∧ 1 + 4 ^ depth x.1 * u' = 3 ^ sVal x.1 * w ∧ Nat.Coprime w 6 ∧
      headMap x.1 = (sVal x.1 + 1, w) ∧
      L5150.burstAddr (nn (depth x.1) u' (depth x.1)) = headMap x.1 ∧
      L5150.burstAddr (nn (depth x.1) u' 0) = x.1 := by
  obtain ⟨u', hu'o, hu'3, ht, hu⟩ := dom_param hx
  have hd1 : 1 ≤ depth x.1 := hx.2.1
  obtain ⟨w, hw6, hw⟩ := s_param hd1 (u' := u')
  have hs : sVal x.1 = padicValNat 3 (2 + 4 ^ depth x.1 * (2 * u')) := by
    unfold sVal; rw [hu]
  rw [← hs] at hw
  have hP : headMap x.1 = (sVal x.1 + 1, w) := by
    unfold headMap
    rw [hu, show 2 ^ (2 * depth x.1 - 1) * (2 * u') = 4 ^ depth x.1 * u' by
      rw [← pow_two_d _ hd1]; ring, hw, Nat.mul_div_cancel_left _ (by positivity)]
  refine ⟨u', w, Nat.odd_iff.mp hu'o, ht, hu, hw, hw6, hP, ?_, ?_⟩
  · rw [hP, L5150.burstAddr_eq,
      show nn (depth x.1) u' (depth x.1) + 1 = 2 ^ 1 * 3 ^ sVal x.1 * w by
        rw [nn_succ, Nat.sub_self, pow_zero, mul_one, hw]; ring,
      L5150.addr_eq _ _ _ hw6]
    simp [add_comm]
  · obtain ⟨hx1, hx2, hx3, _⟩ := x.2
    rw [L5150.burstAddr_eq,
      show nn (depth x.1) u' 0 + 1 = 2 ^ x.1.1 * 3 ^ 0 * x.1.2 by
        have : tVal x.1 = 2 ^ x.1.1 * x.1.2 := rfl
        have e1 : 2 * 3 ^ depth x.1 * u' = 3 ^ depth x.1 * (2 * u') := by ring
        simp only [nn, Nat.sub_zero, pow_zero, mul_one]
        omega,
      L5150.addr_eq _ _ _ hx3]
    simp

/-! ## The head family -/

theorem height_nat {d e u' w : ℕ} (hd : 1 ≤ d) (hw : 1 + 4 ^ d * u' = 3 ^ (d + e) * w) :
    9 ^ d * (2 ^ (d + e + 1) * w) < 8 ^ d * (2 + 3 ^ d * (2 * u')) := by
  have h9 : (9 : ℕ) ^ d = (3 ^ d) ^ 2 := by
    rw [show (9 : ℕ) = 3 ^ 2 by norm_num]; exact pow_right_comm _ _ _
  have h4 : (4 : ℕ) ^ d = (2 ^ d) ^ 2 := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num]; exact pow_right_comm _ _ _
  have h8 : (8 : ℕ) ^ d = (2 ^ d) ^ 3 := by
    rw [show (8 : ℕ) = 2 ^ 3 by norm_num]; exact pow_right_comm _ _ _
  have hY : 3 ^ d < 4 ^ d := Nat.pow_lt_pow_left (by norm_num) (by omega)
  have he : 2 ^ e ≤ 3 ^ e := Nat.pow_le_pow_left (by norm_num) e
  have hYp : 0 < 3 ^ d := by positivity
  have hZp : 0 < 2 ^ d := by positivity
  have hAp : 0 < 3 ^ e := by positivity
  rw [h4] at hY hw
  rw [h9, h8, pow_add, pow_succ, pow_add]
  rw [pow_add] at hw
  generalize 3 ^ d = Y at *
  generalize 2 ^ d = Z at *
  generalize 3 ^ e = A at *
  generalize 2 ^ e = B at *
  have h1 : Y + Y * Z ^ 2 * u' < Z ^ 2 + Z ^ 2 * Y * u' := by
    have := Nat.add_lt_add_right hY (Y * Z ^ 2 * u')
    calc Y + Y * Z ^ 2 * u' < Z ^ 2 + Y * Z ^ 2 * u' := this
      _ = Z ^ 2 + Z ^ 2 * Y * u' := by ring
  have key : Y * B * (1 + Z ^ 2 * u') < Z ^ 2 * A * (1 + Y * u') :=
    calc Y * B * (1 + Z ^ 2 * u') ≤ Y * A * (1 + Z ^ 2 * u') := by gcongr
      _ = A * (Y + Y * Z ^ 2 * u') := by ring
      _ < A * (Z ^ 2 + Z ^ 2 * Y * u') := Nat.mul_lt_mul_of_pos_left h1 hAp
      _ = Z ^ 2 * A * (1 + Y * u') := by ring
  refine Nat.lt_of_mul_lt_mul_left (a := Y * A) ?_
  calc Y * A * (Y ^ 2 * (Z * B * 2 * w)) = 2 * Y ^ 2 * Z * B * (Y * A * w) := by ring
    _ = 2 * Y ^ 2 * Z * B * (1 + Z ^ 2 * u') := by rw [← hw]
    _ = (2 * Y * Z) * (Y * B * (1 + Z ^ 2 * u')) := by ring
    _ < (2 * Y * Z) * (Z ^ 2 * A * (1 + Y * u')) :=
        Nat.mul_lt_mul_of_pos_left key (by positivity)
    _ = Y * A * (Z ^ 3 * (2 + Y * (2 * u'))) := by ring

theorem headFamily_holds : headFamily := by
  intro x hx
  obtain ⟨u', w, hu'o, ht, hu, hw, hw6, hP, hTop, hBot⟩ := dom_facts hx
  have hd1 : 1 ≤ depth x.1 := hx.2.1
  have hds : depth x.1 ≤ sVal x.1 := hx.2.2
  have hw0 : 0 < w := Nat.pos_of_ne_zero (by rintro rfl; simp at hw6)
  have hz : ∀ i < depth x.1, IsSt (L5150.burstSucc^[i] (headMap x.1)) := fun i hi => by
    rw [← hTop, chain_iter (by omega)]; exact chain_isSt hu'o (by omega)
  have hQ : L5150.burstSucc^[depth x.1] (headMap x.1) = x.1 := by
    rw [← hTop, chain_iter le_rfl, Nat.sub_self, hBot]
  have hm : 1 + 2 ^ (2 * depth x.1 - 1) * uVal x.1 = 3 ^ sVal x.1 * w := by
    rw [hu, show 2 ^ (2 * depth x.1 - 1) * (2 * u') = 4 ^ depth x.1 * u' by
      rw [← pow_two_d _ hd1]; ring]
    exact hw
  have hPst : IsSt (headMap x.1) := by
    rw [← hTop]; exact chain_isSt hu'o hd1
  have hk : kVec x.1 = -∑ i ∈ Finset.range (depth x.1),
      delta (L5150.burstSucc^[i] (headMap x.1)) := by
    unfold kVec
    congr 1
    refine Finset.sum_congr rfl (fun i hi => ?_)
    exact pushL_iter_delta (fun j hj => hz j (by have := Finset.mem_range.mp hi; omega))
  refine ⟨?_, ⟨w, hm⟩, hQ, ?_, ?_, ?_⟩
  · refine ⟨⟨headMap x.1, hPst⟩, rfl, ?_⟩
    show 2 ≤ (headMap x.1).1 ∧ 3 ^ (headMap x.1).1 * (headMap x.1).2 % 4 = 3
    rw [hP]
    refine ⟨by simp only; omega, ?_⟩
    show 3 ^ (sVal x.1 + 1) * w % 4 = 3
    have h3 : 3 ^ (sVal x.1 + 1) * w = 3 * (1 + 4 ^ depth x.1 * u') := by rw [hw]; ring
    have h4 : 4 ∣ 4 ^ depth x.1 * u' := Dvd.dvd.mul_right (dvd_pow_self 4 (by omega)) _
    omega
  · have hv : headVal (headMap x.1) + 1 = 2 ^ (sVal x.1 + 1) * w := by
      rw [hP]
      unfold headVal
      have : 0 < 2 ^ (sVal x.1 + 1) * w := by positivity
      simp only
      omega
    obtain ⟨e, he⟩ := Nat.exists_eq_add_of_le hds
    have hn : 9 ^ depth x.1 * (headVal (headMap x.1) + 1) < 8 ^ depth x.1 * tVal x.1 := by
      rw [hv, ht, he]
      rw [he] at hw
      exact height_nat hd1 hw
    have h' : (9 : ℝ) ^ depth x.1 * ((headVal (headMap x.1) : ℝ) + 1) <
        8 ^ depth x.1 * (tVal x.1 : ℝ) := by exact_mod_cast hn
    rw [div_pow, div_mul_eq_mul_div, lt_div_iff₀ (by positivity)]
    linarith
  · intro z
    rw [hk, pushL_neg, pushL_sum_delta (fun i => L5150.burstSucc^[i] (headMap x.1)) hz]
    simp only [Pi.neg_apply, Finset.sum_apply]
    have h1 := Finset.sum_range_succ (fun i => delta (L5150.burstSucc^[i] (headMap x.1)) z)
      (depth x.1)
    have h2 := Finset.sum_range_succ' (fun i => delta (L5150.burstSucc^[i] (headMap x.1)) z)
      (depth x.1)
    have hf : ∀ i, L5150.burstSucc (L5150.burstSucc^[i] (headMap x.1)) =
        L5150.burstSucc^[i + 1] (headMap x.1) := fun i =>
      (Function.iterate_succ_apply' _ _ _).symm
    simp only [hf]
    simp only [hQ, Function.iterate_zero, id] at h1 h2
    linarith
  · have habs : ∀ z, |kVec x.1 z| = ∑ i ∈ Finset.range (depth x.1),
        delta (L5150.burstSucc^[i] (headMap x.1)) z := by
      intro z
      rw [hk]
      simp only [Pi.neg_apply, Finset.sum_apply, abs_neg]
      exact abs_of_nonneg (Finset.sum_nonneg fun i _ => delta_nonneg _ _)
    unfold L5150.l1norm
    simp_rw [habs]
    rw [Summable.tsum_finsetSum (fun i _ => delta_summable _)]
    rw [Finset.sum_congr rfl (fun i hi => tsum_delta (hz i (Finset.mem_range.mp hi)))]
    simp

/-! ## The incoming reconstruction -/

theorem depth_eq {x : ℕ × ℕ} {d u : ℕ} (hu3 : ¬ 3 ∣ u)
    (ht : tVal x = 2 + 3 ^ d * u) : depth x = d ∧ uVal x = u := by
  have hu0 : u ≠ 0 := by rintro rfl; exact hu3 (dvd_zero 3)
  have h1 : tVal x - 2 = 3 ^ d * u := by omega
  have hdep : depth x = d := by
    unfold depth
    rw [h1, padicValNat.mul (by positivity) hu0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd hu3]
    simp
  refine ⟨hdep, ?_⟩
  unfold uVal
  rw [hdep, h1, Nat.mul_div_cancel_left _ (by positivity)]

theorem sVal_eq {x : ℕ × ℕ} {d u : ℕ} (hdep : depth x = d) (hu : uVal x = u) :
    sVal x = padicValNat 3 (2 + 4 ^ d * u) := by
  unfold sVal; rw [hdep, hu]

theorem headMap_eq {x : ℕ × ℕ} {d u : ℕ} (hdep : depth x = d) (hu : uVal x = u) :
    headMap x = (padicValNat 3 (2 + 4 ^ d * u) + 1,
      (1 + 2 ^ (2 * d - 1) * u) / 3 ^ padicValNat 3 (2 + 4 ^ d * u)) := by
  unfold headMap
  rw [sVal_eq hdep hu, hdep, hu]

theorem padicValNat_two_pow_mul {j v : ℕ} (hv : v % 2 = 1) : padicValNat 2 (2 ^ j * v) = j := by
  have hv0 : v ≠ 0 := by rintro rfl; simp at hv
  rw [padicValNat.mul (by positivity) hv0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by omega)]
  simp

theorem fwd {x : L5150.State} (hx : inDom x) :
    preE (headMap x.1) = 2 * depth x.1 ∧ recover (headMap x.1) = x.1 := by
  obtain ⟨u', w, hu'o, ht, hu, hw, hw6, hP, _, _⟩ := dom_facts hx
  have hd1 : 1 ≤ depth x.1 := hx.2.1
  have hN : preN (headMap x.1) = 4 ^ depth x.1 * u' := by
    rw [hP]
    unfold preN
    simp only [Nat.add_sub_cancel]
    rw [← hw]
    omega
  have hE : preE (headMap x.1) = 2 * depth x.1 := by
    unfold preE
    rw [hN, show 4 ^ depth x.1 = 2 ^ (2 * depth x.1) by rw [pow_mul]; norm_num]
    exact padicValNat_two_pow_mul hu'o
  refine ⟨hE, ?_⟩
  have hhalf : 2 * depth x.1 / 2 = depth x.1 := Nat.mul_div_cancel_left _ (by norm_num)
  have e4 : 4 ^ depth x.1 * u' = 2 ^ (2 * depth x.1 - 1) * (2 * u') := by
    rw [← pow_two_d _ hd1]; ring
  have hU : preU (headMap x.1) = 2 * u' := by
    unfold preU
    rw [hN, hE, hhalf, e4, Nat.mul_div_cancel_left _ (by positivity)]
  have hT : preT (headMap x.1) = tVal x.1 := by
    unfold preT
    rw [hE, hU, hhalf, ht]
  have hv : x.1.2 % 2 = 1 := (L5150.coprime_six_mod x.2.2.2.1).1
  have hxt : tVal x.1 = 2 ^ x.1.1 * x.1.2 := rfl
  unfold recover
  rw [hT, hxt, padicValNat_two_pow_mul hv, Nat.mul_div_cancel_left _ (by positivity)]

theorem bwd {p : L5150.State} (hp : p ∈ L5150.setD) (he : Even (preE p.1)) (he0 : 0 < preE p.1)
    (hdh : preE p.1 / 2 ≤ p.1.1 - 1) {x : L5150.State} (hxr : x.1 = recover p.1)
    (hxD : x ∈ L5150.setD) : inDom x ∧ headMap x.1 = p.1 := by
  obtain ⟨⟨h, w⟩, hpp⟩ := p
  obtain ⟨_, hw1, hw6, _⟩ := hpp
  have hh : 2 ≤ h := hp.1
  dsimp only at hdh he he0 hxr ⊢
  have hw3 : ¬ 3 ∣ w := (L5150.coprime_six_iff.mp hw6).2
  have h3 : 3 ≤ 3 ^ (h - 1) := by
    calc 3 = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ (h - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hpos : 3 ≤ 3 ^ (h - 1) * w := by
    calc 3 = 3 * 1 := by norm_num
      _ ≤ 3 ^ (h - 1) * w := Nat.mul_le_mul h3 hw1
  have hN3 : (3 ^ (h - 1) * w) % 3 = 0 := by
    obtain ⟨k, hk⟩ : ∃ k, h - 1 = k + 1 := ⟨h - 2, by omega⟩
    rw [hk, pow_succ]
    simp [Nat.mul_mod]
  set N := 3 ^ (h - 1) * w - 1 with hNdef
  have hNe : preE (h, w) = padicValNat 2 N := rfl
  have hN0 : N ≠ 0 := by omega
  obtain ⟨r, hr⟩ := he
  have hNo : N = 2 ^ (r + r) * oddPart N := by
    rw [← hr, hNe]; exact (two_pow_padicValNat_mul_oddPart N).symm
  have hN'o : oddPart N % 2 = 1 := Nat.odd_iff.mp (L5150.oddPart_odd hN0)
  have hN'3 : ¬ 3 ∣ oddPart N := by
    intro h3d
    have : 3 ∣ N := by rw [hNo]; exact Dvd.dvd.mul_left h3d _
    omega
  have hr1 : 1 ≤ r := by omega
  generalize oddPart N = N' at hNo hN'o hN'3
  have e2 : 2 ^ (r + r) = 2 ^ (2 * r - 1) * 2 := by
    rw [← pow_succ]; congr 1; omega
  have hNu : N = 2 ^ (2 * r - 1) * (2 * N') := by rw [hNo, e2]; ring
  have hhalf : (r + r) / 2 = r := by omega
  have hU : preU (h, w) = 2 * N' := by
    unfold preU
    rw [hr, hhalf]
    show N / 2 ^ (2 * r - 1) = 2 * N'
    rw [hNu, Nat.mul_div_cancel_left _ (by positivity)]
  have hT : preT (h, w) = 2 + 3 ^ r * (2 * N') := by
    unfold preT; rw [hr, hhalf, hU]
  have hxt : tVal x.1 = 2 + 3 ^ r * (2 * N') := by
    rw [← hT, hxr]
    unfold recover tVal
    simp only
    exact Nat.mul_div_cancel' pow_padicValNat_dvd
  have hu3 : ¬ 3 ∣ 2 * N' := fun h3d => hN'3 (by omega)
  obtain ⟨hdep, hu⟩ := depth_eq hu3 hxt
  have hS : 2 + 4 ^ r * (2 * N') = 2 ^ 1 * 3 ^ (h - 1) * w := by
    rw [show 4 ^ r = 2 ^ (r + r) by rw [← two_mul, pow_mul]; norm_num,
      show 2 ^ (r + r) * (2 * N') = 2 * N by rw [hNo]; ring,
      show 2 ^ 1 * 3 ^ (h - 1) * w = 2 * (3 ^ (h - 1) * w) by ring]
    omega
  have hs : sVal x.1 = h - 1 := by
    rw [sVal_eq hdep hu, hS, L5150.padicValNat_three_decomp _ _ _ hw6]
  rw [hr, hhalf] at hdh
  refine ⟨⟨hxD, by omega, by omega⟩, ?_⟩
  rw [headMap_eq hdep hu, hS, L5150.padicValNat_three_decomp _ _ _ hw6,
    ← hNu, show 1 + N = 3 ^ (h - 1) * w by omega, Nat.mul_div_cancel_left _ (by positivity)]
  simp only [Prod.mk.injEq]
  exact ⟨by omega, trivial⟩

theorem injective_holds : injective := by
  intro x y hx hy h
  apply Subtype.ext
  rw [← (fwd hx).2, ← (fwd hy).2, h]

theorem preimageIs_holds : preimageIs :=
  fun _ hp he he0 hdh _ hxr hxD => bwd hp he he0 hdh hxr hxD

theorem preimage_holds : preimage := by
  intro p hp
  constructor
  · rintro ⟨x, hx, hxp⟩
    obtain ⟨hE, hR⟩ := fwd hx
    obtain ⟨u', w, _, _, _, _, _, hP, _, _⟩ := dom_facts hx
    rw [hxp] at hE hR
    have hp1 : p.1.1 = sVal x.1 + 1 := by rw [← hxp, hP]
    have hd1 := hx.2.1
    have hds := hx.2.2
    exact ⟨⟨depth x.1, by omega⟩, by omega, by omega, x, hR.symm, hx.1⟩
  · rintro ⟨he, he0, hdh, x, hxr, hxD⟩
    exact ⟨x, (bwd hp he he0 hdh hxr hxD).1, (bwd hp he he0 hdh hxr hxD).2⟩

/-! ## The congruence form of the domain -/

theorem core_iff {k d : ℕ} (hd : 1 ≤ d) (_hk : 2 ≤ k) :
    (padicValNat 3 k = d ∧ d ≤ padicValNat 3 (2 + 4 ^ d * (k / 3 ^ d))) ↔
      3 ^ (2 * d) ∣ 4 ^ d * k + 2 * 3 ^ d := by
  have hsq : 3 ^ (2 * d) = 3 ^ d * 3 ^ d := by rw [two_mul, pow_add]
  constructor
  · rintro ⟨h1, h2⟩
    obtain ⟨u, hu⟩ : 3 ^ d ∣ k := h1 ▸ pow_padicValNat_dvd
    rw [hu, Nat.mul_div_cancel_left _ (by positivity)] at h2
    obtain ⟨c, hc⟩ : 3 ^ d ∣ 2 + 4 ^ d * u :=
      (padicValNat_dvd_iff_le (by positivity)).mpr h2
    refine ⟨c, ?_⟩
    rw [hsq, hu]
    calc 4 ^ d * (3 ^ d * u) + 2 * 3 ^ d = 3 ^ d * (2 + 4 ^ d * u) := by ring
      _ = 3 ^ d * (3 ^ d * c) := by rw [hc]
      _ = 3 ^ d * 3 ^ d * c := by ring
  · rintro ⟨c, hc⟩
    have h1 : 3 ^ d ∣ 4 ^ d * k + 2 * 3 ^ d := ⟨3 ^ d * c, by rw [hc, hsq]; ring⟩
    have h2 : 3 ^ d ∣ 4 ^ d * k := (Nat.dvd_add_left (dvd_mul_left (3 ^ d) 2)).mp h1
    have hcop : Nat.Coprime (3 ^ d) (4 ^ d) := Nat.Coprime.pow d d (by norm_num)
    obtain ⟨u, hu⟩ : 3 ^ d ∣ k := hcop.dvd_of_dvd_mul_left h2
    have h3 : 4 ^ d * u + 2 = 3 ^ d * c := by
      refine Nat.eq_of_mul_eq_mul_left (show 0 < 3 ^ d by positivity) ?_
      calc 3 ^ d * (4 ^ d * u + 2) = 4 ^ d * (3 ^ d * u) + 2 * 3 ^ d := by ring
        _ = 3 ^ d * 3 ^ d * c := by rw [← hu, hc, hsq]
        _ = 3 ^ d * (3 ^ d * c) := by ring
    have hu3 : ¬ 3 ∣ u := by
      intro h3d
      have h4 : 3 ∣ 3 ^ d * c := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
      have h5 : 3 ∣ 4 ^ d * u := Dvd.dvd.mul_left h3d _
      rw [← h3] at h4
      have := (Nat.dvd_add_right h5).mp h4
      omega
    have hu0 : u ≠ 0 := by rintro rfl; simp at hu; omega
    refine ⟨?_, ?_⟩
    · rw [hu, padicValNat.mul (by positivity) hu0, padicValNat.prime_pow,
        padicValNat.eq_zero_of_not_dvd hu3]
      simp
    · rw [hu, Nat.mul_div_cancel_left _ (by positivity)]
      refine (padicValNat_dvd_iff_le (by positivity)).mp ⟨c, ?_⟩
      omega

theorem zmod_iff {k d : ℕ} :
    (((k + 2 : ℕ) : ZMod (3 ^ (2 * d))) =
      2 - 2 * 3 ^ d * ((4 : ZMod (3 ^ (2 * d))) ^ d)⁻¹) ↔
      3 ^ (2 * d) ∣ 4 ^ d * k + 2 * 3 ^ d := by
  have hcop : Nat.Coprime (4 ^ d) (3 ^ (2 * d)) := Nat.Coprime.pow _ _ (by norm_num)
  have hinv : (4 : ZMod (3 ^ (2 * d))) ^ d * ((4 : ZMod (3 ^ (2 * d))) ^ d)⁻¹ = 1 := by
    have := ZMod.coe_mul_inv_eq_one (4 ^ d) hcop
    simpa using this
  have hmod : ((4 ^ d * (k + 2) + 2 * 3 ^ d : ℕ) : ZMod (3 ^ (2 * d))) =
      ((2 * 4 ^ d : ℕ) : ZMod (3 ^ (2 * d))) ↔ 3 ^ (2 * d) ∣ 4 ^ d * k + 2 * 3 ^ d := by
    rw [ZMod.natCast_eq_natCast_iff, Nat.ModEq.comm,
      Nat.modEq_iff_dvd' (by have := Nat.mul_le_mul_left (4 ^ d) (show 2 ≤ k + 2 by omega); omega)]
    rw [show 4 ^ d * (k + 2) + 2 * 3 ^ d - 2 * 4 ^ d = 4 ^ d * k + 2 * 3 ^ d by
      rw [Nat.mul_add]; omega]
  rw [← hmod]
  push_cast
  generalize ((4 : ZMod (3 ^ (2 * d))) ^ d)⁻¹ = V at hinv ⊢
  constructor
  · intro h
    linear_combination (4 : ZMod (3 ^ (2 * d))) ^ d * h - 2 * 3 ^ d * hinv
  · intro h
    linear_combination V * h - ((k : ℕ) : ZMod (3 ^ (2 * d))) * hinv

theorem depthDomain_holds : depthDomain := by
  intro d hd x hx
  obtain ⟨hj, _⟩ := hx
  have ht4 : 4 ≤ tVal x.1 := by
    unfold tVal
    calc 4 = 2 ^ 2 * 1 := by norm_num
      _ ≤ 2 ^ x.1.1 * x.1.2 := Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num) hj) x.2.2.1
  obtain ⟨k, hk⟩ : ∃ k, k = tVal x.1 - 2 := ⟨_, rfl⟩
  have htk : tVal x.1 = k + 2 := by omega
  have hdep : ∀ e, depth x.1 = e ↔ padicValNat 3 k = e := by
    intro e; unfold depth; rw [← hk]
  have hleft : (depth x.1 = d ∧ d ≤ sVal x.1) ↔
      (padicValNat 3 k = d ∧ d ≤ padicValNat 3 (2 + 4 ^ d * (k / 3 ^ d))) := by
    constructor
    · rintro ⟨h1, h2⟩
      have hu : uVal x.1 = k / 3 ^ d := by unfold uVal; rw [h1, ← hk]
      exact ⟨(hdep d).mp h1, by rw [← sVal_eq h1 hu]; exact h2⟩
    · rintro ⟨h1, h2⟩
      have h1' := (hdep d).mpr h1
      have hu : uVal x.1 = k / 3 ^ d := by unfold uVal; rw [h1', ← hk]
      exact ⟨h1', by rw [sVal_eq h1' hu]; exact h2⟩
  rw [hleft, core_iff hd (by omega), ← zmod_iff, htk]

/-! ## The sparse classes -/

theorem v3_eq_of_dvd {a N : ℕ} (hN : N ≠ 0) (h1 : 3 ^ a ∣ N) (h2 : ¬ 3 ^ (a + 1) ∣ N) :
    padicValNat 3 N = a := by
  have e1 := (padicValNat_dvd_iff_le (p := 3) hN).mp h1
  have e2 : ¬ a + 1 ≤ padicValNat 3 N := fun h => h2 ((padicValNat_dvd_iff_le hN).mpr h)
  omega

/-- Lifting the exponent: `v3(4^n - 1) = 1 + v3(n)`. -/
theorem v3_four_pow_sub_one {n : ℕ} (hn : n ≠ 0) :
    padicValNat 3 (4 ^ n - 1) = 1 + padicValNat 3 n := by
  have h := padicValNat.pow_sub_pow (p := 3) (x := 4) (y := 1) ⟨1, rfl⟩ (by norm_num)
    (by norm_num) (by norm_num) hn
  rw [one_pow] at h
  rw [h, show (4 : ℕ) - 1 = 3 by norm_num]
  simp

theorem four_pow_modEq_one_iff {L n : ℕ} :
    4 ^ n ≡ 1 [MOD 3 ^ L] ↔ 3 ^ (L - 1) ∣ n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [Nat.ModEq.refl]
  have h4 : 1 ≤ 4 ^ n := Nat.one_le_pow _ _ (by norm_num)
  have h4' : 4 ^ n - 1 ≠ 0 := by
    have : 4 ^ 1 ≤ 4 ^ n := Nat.pow_le_pow_right (by norm_num) hn
    omega
  rw [Nat.ModEq.comm, Nat.modEq_iff_dvd' h4, padicValNat_dvd_iff_le h4',
    v3_four_pow_sub_one (by omega), padicValNat_dvd_iff_le (by omega)]
  omega

theorem four_pow_inj {L a b : ℕ} (ha : a < 3 ^ (L - 1)) (hb : b < 3 ^ (L - 1))
    (h : 4 ^ a ≡ 4 ^ b [MOD 3 ^ L]) : a = b := by
  have key : ∀ a b : ℕ, a ≤ b → b < 3 ^ (L - 1) → 4 ^ a ≡ 4 ^ b [MOD 3 ^ L] → a = b := by
    intro a b hab hb h
    obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le hab
    rw [pow_add] at h
    have hcop : Nat.gcd (3 ^ L) (4 ^ a) = 1 :=
      Nat.Coprime.pow _ _ (by norm_num)
    have h1 : 4 ^ c ≡ 1 [MOD 3 ^ L] :=
      (Nat.ModEq.cancel_left_of_coprime (m := 3 ^ L) (c := 4 ^ a) hcop
        (by rw [mul_one]; exact h.symm))
    have h2 := four_pow_modEq_one_iff.mp h1
    have : c = 0 := Nat.eq_zero_of_dvd_of_lt h2 (by omega)
    omega
  rcases le_total a b with hab | hab
  · exact key a b hab hb h
  · exact (key b a hab ha h.symm).symm

/-- Every residue `1 mod 3` modulo `3^L` is a power of `4`. -/
theorem exists_four_pow {L z : ℕ} (hL : 1 ≤ L) (hz : z % 3 = 1) :
    ∃ e : ℕ, 4 ^ e ≡ z [MOD 3 ^ L] := by
  have h3 : 3 ^ L = 3 * 3 ^ (L - 1) := by
    rw [← pow_succ']; congr 1; omega
  have hsurj := Finset.surjOn_of_injOn_of_card_le
    (s := Finset.range (3 ^ (L - 1)))
    (t := (Finset.range (3 ^ L)).filter (fun y => y % 3 = 1))
    (fun e => 4 ^ e % 3 ^ L) (fun e _ => by
      rw [Finset.mem_coe, Finset.mem_filter, Finset.mem_range]
      refine ⟨Nat.mod_lt _ (by positivity), ?_⟩
      rw [Nat.mod_mod_of_dvd _ (dvd_pow_self 3 (by omega)), Nat.pow_mod]
      norm_num)
    (fun a ha b hb h => four_pow_inj (by simpa using ha) (by simpa using hb) h)
    (by
      calc ((Finset.range (3 ^ L)).filter (fun y => y % 3 = 1)).card
          ≤ ((Finset.range (3 ^ (L - 1))).image (fun a => 3 * a + 1)).card := by
            apply Finset.card_le_card
            intro y hy
            simp only [Finset.mem_filter, Finset.mem_range] at hy
            simp only [Finset.mem_image, Finset.mem_range]
            exact ⟨y / 3, by omega, by omega⟩
        _ ≤ (Finset.range (3 ^ (L - 1))).card := Finset.card_image_le
        )
  have hmem : z % 3 ^ L ∈ ((Finset.range (3 ^ L)).filter (fun y => y % 3 = 1) : Finset ℕ) := by
    simp only [Finset.mem_filter, Finset.mem_range]
    refine ⟨Nat.mod_lt _ (by positivity), ?_⟩
    rw [Nat.mod_mod_of_dvd _ (dvd_pow_self 3 (by omega))]
    exact hz
  obtain ⟨e, _, he⟩ := hsurj hmem
  exact ⟨e, he⟩

/-- The two valuations of an exponent `n` with `4^(n+d) = 4^d - 3^d + 3^(s+d)` modulo
`3^(s+d+1)`. -/
theorem valuations_of_modEq {d s n : ℕ} (hd : 1 ≤ d) (hds : d ≤ s) (hn : 1 ≤ n)
    (h : 4 ^ (n + d) ≡ (4 ^ d - 3 ^ d) + 3 ^ (s + d) [MOD 3 ^ (s + d + 1)]) :
    padicValNat 3 (4 ^ n - 1) = d ∧ padicValNat 3 (3 ^ d + 4 ^ d * (4 ^ n - 1)) = s + d := by
  have h43 : 3 ^ d ≤ 4 ^ d := Nat.pow_le_pow_left (by norm_num) d
  have h4n : 4 ^ 1 ≤ 4 ^ n := Nat.pow_le_pow_right (by norm_num) hn
  obtain ⟨m, hm⟩ : ∃ m, 4 ^ n = m + 1 := ⟨4 ^ n - 1, by omega⟩
  have hm1 : 4 ^ n - 1 = m := by omega
  have hm3 : 3 ≤ m := by omega
  rw [hm1]
  have e1 : 3 ^ d + 4 ^ d * m + 4 ^ d = 4 ^ (n + d) + 3 ^ d := by
    rw [pow_add, hm]; ring
  have e2 : (4 ^ d - 3 ^ d) + 3 ^ (s + d) + 3 ^ d = 3 ^ (s + d) + 4 ^ d := by omega
  have h1 : 3 ^ d + 4 ^ d * m + 4 ^ d ≡ 3 ^ (s + d) + 4 ^ d [MOD 3 ^ (s + d + 1)] := by
    rw [e1, ← e2]
    exact Nat.ModEq.add_right _ h
  have hGm : 3 ^ d + 4 ^ d * m ≡ 3 ^ (s + d) [MOD 3 ^ (s + d + 1)] :=
    Nat.ModEq.add_right_cancel' _ h1
  have hdv : 3 ^ (s + d) ∣ 3 ^ d + 4 ^ d * m := by
    have h2 := Nat.ModEq.of_dvd (pow_dvd_pow 3 (Nat.le_succ (s + d))) hGm
    exact Nat.modEq_zero_iff_dvd.mp (h2.trans (Nat.modEq_zero_iff_dvd.mpr dvd_rfl))
  have hndv : ¬ 3 ^ (s + d + 1) ∣ 3 ^ d + 4 ^ d * m := by
    intro hdv'
    have h2 : 3 ^ (s + d + 1) ∣ 3 ^ (s + d) :=
      Nat.modEq_zero_iff_dvd.mp (hGm.symm.trans (Nat.modEq_zero_iff_dvd.mpr hdv'))
    have h3 := Nat.le_of_dvd (by positivity) h2
    have h4 : 3 ^ (s + d) < 3 ^ (s + d + 1) := Nat.pow_lt_pow_right (by norm_num) (by omega)
    omega
  have hG0 : 3 ^ d + 4 ^ d * m ≠ 0 := by positivity
  refine ⟨?_, v3_eq_of_dvd hG0 hdv hndv⟩
  have hd1 : 3 ^ d ∣ 3 ^ d + 4 ^ d * m := (pow_dvd_pow 3 (by omega)).trans hdv
  have hd2 : 3 ^ d ∣ 4 ^ d * m := (Nat.dvd_add_right dvd_rfl).mp hd1
  have hcop : Nat.Coprime (3 ^ d) (4 ^ d) := Nat.Coprime.pow d d (by norm_num)
  have hd3 : 3 ^ d ∣ m := hcop.dvd_of_dvd_mul_left hd2
  refine v3_eq_of_dvd (by omega) hd3 ?_
  intro hd4
  have hd5 : 3 ^ (d + 1) ∣ 3 ^ d + 4 ^ d * m := (pow_dvd_pow 3 (by omega)).trans hdv
  have hd6 : 3 ^ (d + 1) ∣ 3 ^ d :=
    (Nat.dvd_add_left (dvd_mul_of_dvd_right hd4 _)).mp hd5
  have := Nat.le_of_dvd (by positivity) hd6
  have h7 : 3 ^ d < 3 ^ (d + 1) := Nat.pow_lt_pow_right (by norm_num) (by omega)
  omega

/-- From the two valuation conditions on `n`, the pair `(1 + 2n, 1)` has depth `d` and `s`. -/
theorem sparse_of {d s n : ℕ} (hn : 1 ≤ n) (hv : padicValNat 3 (4 ^ n - 1) = d)
    (hG : padicValNat 3 (3 ^ d + 4 ^ d * (4 ^ n - 1)) = s + d) :
    depth (1 + 2 * n, 1) = d ∧ sVal (1 + 2 * n, 1) = s := by
  have h4n : 4 ^ 1 ≤ 4 ^ n := Nat.pow_le_pow_right (by norm_num) hn
  have hne : 4 ^ n - 1 ≠ 0 := by omega
  obtain ⟨c0, hc0⟩ : 3 ^ d ∣ 4 ^ n - 1 := hv ▸ pow_padicValNat_dvd
  have hc03 : ¬ 3 ∣ c0 := by
    rintro ⟨c1, rfl⟩
    have := (padicValNat_dvd_iff_le (p := 3) (n := d + 1) hne).mp ⟨c1, by rw [hc0]; ring⟩
    omega
  have ht : tVal (1 + 2 * n, 1) = 2 + 3 ^ d * (2 * c0) := by
    show 2 ^ (1 + 2 * n) * 1 = _
    rw [pow_add, pow_mul, mul_one, show (2 : ℕ) ^ 2 = 4 by norm_num]
    have : 3 ^ d * (2 * c0) = 2 * (4 ^ n - 1) := by rw [hc0]; ring
    omega
  obtain ⟨hdep, hu⟩ := depth_eq (fun h => hc03 (by omega)) ht
  refine ⟨hdep, ?_⟩
  rw [sVal_eq hdep hu]
  have hM : 2 + 4 ^ d * (2 * c0) = 2 * (1 + 4 ^ d * c0) := by ring
  have hM0 : 1 + 4 ^ d * c0 ≠ 0 := by omega
  have hGM : 3 ^ d + 4 ^ d * (4 ^ n - 1) = 3 ^ d * (1 + 4 ^ d * c0) := by rw [hc0]; ring
  rw [hGM, padicValNat.mul (by positivity) hM0, padicValNat.prime_pow] at hG
  rw [hM, padicValNat.mul (by norm_num) hM0, padicValNat.eq_zero_of_not_dvd (by norm_num)]
  omega

theorem three_pow_odd_mod (n : ℕ) : 3 ^ (1 + 2 * n) % 4 = 3 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have : 3 ^ (1 + 2 * (n + 1)) = 3 ^ (1 + 2 * n) * 9 := by
      rw [show 1 + 2 * (n + 1) = (1 + 2 * n) + 2 by ring, pow_add]; norm_num
    rw [this]; omega

theorem sparse_holds : sparse := by
  intro d s hd hds
  have hL : 1 ≤ s + d + 1 := by omega
  have h43 : 3 ^ d ≤ 4 ^ d := Nat.pow_le_pow_left (by norm_num) d
  have hz : ((4 ^ d - 3 ^ d) + 3 ^ (s + d)) % 3 = 1 := by
    have h1 : 4 ^ d % 3 = 1 := by rw [Nat.pow_mod]; norm_num
    have h2 : 3 ^ d % 3 = 0 := Nat.mod_eq_zero_of_dvd (dvd_pow_self 3 (by omega))
    have h3 : 3 ^ (s + d) % 3 = 0 := Nat.mod_eq_zero_of_dvd (dvd_pow_self 3 (by omega))
    omega
  obtain ⟨e, he⟩ := exists_four_pow hL hz
  have hP4 : 4 ^ (3 ^ (s + d)) ≡ 1 [MOD 3 ^ (s + d + 1)] :=
    four_pow_modEq_one_iff.mpr (by simp)
  have hPd : d < 3 ^ (s + d) := lt_of_le_of_lt (by omega) (Nat.lt_pow_self (by norm_num : 1 < 3))
  obtain ⟨N0, hN0⟩ : ∃ N0, N0 + d = e + 3 ^ (s + d) := ⟨e + 3 ^ (s + d) - d, by omega⟩
  have hN01 : 1 ≤ N0 := by omega
  have hmod : ∀ j : ℕ, 4 ^ (N0 + 3 ^ (s + d) * j + d) ≡ (4 ^ d - 3 ^ d) + 3 ^ (s + d)
      [MOD 3 ^ (s + d + 1)] := by
    intro j
    have h1 : 4 ^ (N0 + 3 ^ (s + d) * j + d) = 4 ^ e * 4 ^ (3 ^ (s + d)) * (4 ^ (3 ^ (s + d))) ^ j
        := by
      rw [show N0 + 3 ^ (s + d) * j + d = (N0 + d) + 3 ^ (s + d) * j by ring, hN0, pow_add,
        pow_add, pow_mul]
    rw [h1]
    have h2 : (4 ^ (3 ^ (s + d))) ^ j ≡ 1 [MOD 3 ^ (s + d + 1)] := by
      simpa using hP4.pow j
    simpa using (he.mul hP4).mul h2
  refine Set.infinite_of_injective_forall_mem (f := fun j => 1 + 2 * (N0 + 3 ^ (s + d) * j))
    ?_ ?_
  · intro j j' h
    have : 3 ^ (s + d) * j = 3 ^ (s + d) * j' := by simp only at h; omega
    exact Nat.eq_of_mul_eq_mul_left (by positivity) this
  · intro j
    obtain ⟨hv, hG⟩ := valuations_of_modEq hd hds (show 1 ≤ N0 + 3 ^ (s + d) * j by omega)
      (hmod j)
    obtain ⟨hdep, hs⟩ := sparse_of (show 1 ≤ N0 + 3 ^ (s + d) * j by omega) hv hG
    have hn1 : 1 ≤ N0 + 3 ^ (s + d) * j := by omega
    generalize N0 + 3 ^ (s + d) * j = n at hn1 hdep hs ⊢
    refine ⟨⟨n, by ring⟩, ⟨(1 + 2 * n, 1), by simp only; omega, le_rfl, Nat.coprime_one_left _,
      fun h => by have := congrArg Prod.fst h; simp only at this; omega⟩, rfl,
      ⟨by simp only; omega, ?_⟩, hdep, hs⟩
    show 3 ^ (1 + 2 * n) * 1 % 4 = 3
    rw [mul_one]
    exact three_pow_odd_mod n

theorem claim : statement :=
  ⟨headFamily_holds, depthDomain_holds, injective_holds, preimage_holds, preimageIs_holds,
    sparse_holds⟩

end Collatz.L5156
