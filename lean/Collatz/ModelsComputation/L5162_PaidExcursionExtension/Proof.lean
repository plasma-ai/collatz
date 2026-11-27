/-
Collatz/ModelsComputation/L5162_PaidExcursionExtension/Proof.lean -- proof of
claim L5162.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5162_paid_excursion_extension
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The excursion formula for every `s >= 0`: the parametrization of a state of
  the domain (`dom_param`, `dom_facts`), the burst chain `n_i = 1 + 4^i 3^(d-i) u`
  of L5156 (`chain_iter`, `chain_isSt`, reused), the exact height identity
  `H(P)+1 = rho t + 2 (2/3)^s (1 - (4/3)^d)` (`formula_holds`) and the
  correction `k = -sum_(i<d) L^i delta_P` (`coreCorrection_holds`).
* The reconstruction `v2(N) = 2d`, `recover P = x` and its converse for every
  `h >= 1` (`fwd`, `bwd`, `injective_holds`, `preimage_holds`), and the
  residue classes with exact valuations `d`, `s` for every `s >= 1`
  (`valuations_of_modEq`, `sparse_holds`).
* The eighth-power guard: `rho^8 <= (8/9)^d` is the integer inequality
  `2^(13d+8s) <= 3^(6d+8s)` (`guardInequality_holds`), and `4s >= 3d` implies
  it because `2^19 < 3^12` (`four_s_holds`).
* The transport with charge `g` and guard `9^g R_new^8 <= 8^g R_old^8`: the
  admitted resets of a list contribute a vector of norm at most the charge and
  shrink the stored record by `(8/9)^(g/8)` (`list_lemma`), the total charge of a
  label is at most `8 log(H(x)+1)/log(9/8)` (`charge_budget`), and the L5157
  summation identity (`abstract_bound`, `wsum`) gives the occupation error
  `16 J/log(9/8)` (`transport_holds`); the old rules with charge multiplied by
  eight and the excursion rule satisfy the hypotheses (`scaledOld_holds`,
  `excursionRule_holds`).
-/
import Collatz.ModelsComputation.L5162_PaidExcursionExtension.Statement
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Proof
import Collatz.ModelsComputation.L5155_ShiftedHeadTransport.Proof
import Collatz.ModelsComputation.L5156_ExcursionHeadFamily.Proof
import Collatz.ModelsComputation.L5157_RecordChargedTransport.Proof
import Mathlib

namespace Collatz.L5162

open Collatz.L5150 Collatz.L5156

/-! ## Parametrization of the domain -/

theorem dom_param {x : State} (hx : inDom x) :
    ∃ u' : ℕ, Odd u' ∧ ¬ 3 ∣ u' ∧ tVal x.1 = 2 + 3 ^ depth x.1 * (2 * u') ∧
      uVal x.1 = 2 * u' := by
  obtain ⟨⟨hj, _⟩, hd⟩ := hx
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

/-- All the data of a state of the domain. -/
theorem dom_facts {x : State} (hx : inDom x) :
    ∃ u' w : ℕ, u' % 2 = 1 ∧ tVal x.1 = 2 + 3 ^ depth x.1 * (2 * u') ∧
      uVal x.1 = 2 * u' ∧ 1 + 4 ^ depth x.1 * u' = 3 ^ sVal x.1 * w ∧ Nat.Coprime w 6 ∧
      headMap x.1 = (sVal x.1 + 1, w) ∧
      burstAddr (nn (depth x.1) u' (depth x.1)) = headMap x.1 ∧
      burstAddr (nn (depth x.1) u' 0) = x.1 := by
  obtain ⟨u', hu'o, hu'3, ht, hu⟩ := dom_param hx
  have hd1 : 1 ≤ depth x.1 := hx.2
  obtain ⟨w, hw6, hw⟩ := s_param hd1 (u' := u')
  have hs : sVal x.1 = padicValNat 3 (2 + 4 ^ depth x.1 * (2 * u')) := by
    unfold sVal; rw [hu]
  rw [← hs] at hw
  have hP : headMap x.1 = (sVal x.1 + 1, w) := by
    unfold headMap
    rw [hu, show 2 ^ (2 * depth x.1 - 1) * (2 * u') = 4 ^ depth x.1 * u' by
      rw [← pow_two_d _ hd1]; ring, hw, Nat.mul_div_cancel_left _ (by positivity)]
  refine ⟨u', w, Nat.odd_iff.mp hu'o, ht, hu, hw, hw6, hP, ?_, ?_⟩
  · rw [hP, burstAddr_eq,
      show nn (depth x.1) u' (depth x.1) + 1 = 2 ^ 1 * 3 ^ sVal x.1 * w by
        rw [nn_succ, Nat.sub_self, pow_zero, mul_one, hw]; ring,
      addr_eq _ _ _ hw6]
    simp [add_comm]
  · obtain ⟨hx1, hx2, hx3, _⟩ := x.2
    rw [burstAddr_eq,
      show nn (depth x.1) u' 0 + 1 = 2 ^ x.1.1 * 3 ^ 0 * x.1.2 by
        have : tVal x.1 = 2 ^ x.1.1 * x.1.2 := rfl
        have e1 : 2 * 3 ^ depth x.1 * u' = 3 ^ depth x.1 * (2 * u') := by ring
        simp only [nn, Nat.sub_zero, pow_zero, mul_one]
        omega,
      addr_eq _ _ _ hx3]
    simp

/-! ## The excursion formula -/

theorem formula_holds : formula := by
  intro x hx
  obtain ⟨u', w, hu'o, ht, hu, hw, hw6, hP, hTop, hBot⟩ := dom_facts hx
  have hd1 : 1 ≤ depth x.1 := hx.2
  have hw0 : 0 < w := Nat.pos_of_ne_zero (by rintro rfl; simp at hw6)
  have hz : ∀ i < depth x.1, IsSt (burstSucc^[i] (headMap x.1)) := fun i hi => by
    rw [← hTop, chain_iter (by omega)]; exact chain_isSt hu'o (by omega)
  have hQ : burstSucc^[depth x.1] (headMap x.1) = x.1 := by
    rw [← hTop, chain_iter le_rfl, Nat.sub_self, hBot]
  have hm : 1 + 2 ^ (2 * depth x.1 - 1) * uVal x.1 = 3 ^ sVal x.1 * w := by
    rw [hu, show 2 ^ (2 * depth x.1 - 1) * (2 * u') = 4 ^ depth x.1 * u' by
      rw [← pow_two_d _ hd1]; ring]
    exact hw
  have hPst : IsSt (headMap x.1) := by
    rw [← hTop]; exact chain_isSt hu'o hd1
  have hid : (headVal (headMap x.1) : ℝ) + 1 =
      rho x.1 * (tVal x.1 : ℝ) + 2 * (2 / 3 : ℝ) ^ sVal x.1 * (1 - (4 / 3 : ℝ) ^ depth x.1) := by
    have hv : headVal (headMap x.1) + 1 = 2 ^ (sVal x.1 + 1) * w := by
      rw [hP]
      unfold headVal
      have : 0 < 2 ^ (sVal x.1 + 1) * w := by positivity
      simp only
      omega
    have hvR : (headVal (headMap x.1) : ℝ) + 1 = 2 ^ (sVal x.1 + 1) * (w : ℝ) := by
      exact_mod_cast hv
    have hwR : (3 : ℝ) ^ sVal x.1 * w = 1 + 4 ^ depth x.1 * u' := by exact_mod_cast hw.symm
    have htR : (tVal x.1 : ℝ) = 2 + 3 ^ depth x.1 * (2 * u') := by exact_mod_cast ht
    have h4 : (4 : ℝ) ^ depth x.1 = 2 ^ (2 * depth x.1) := by
      rw [pow_mul]; norm_num
    have e4 : (4 / 3 : ℝ) ^ depth x.1 = 2 ^ (2 * depth x.1) / 3 ^ depth x.1 := by
      rw [div_pow, h4]
    have h3s : (3 : ℝ) ^ sVal x.1 ≠ 0 := by positivity
    have h3d : (3 : ℝ) ^ depth x.1 ≠ 0 := by positivity
    have hwR' : (w : ℝ) = (1 + 2 ^ (2 * depth x.1) * u') / 3 ^ sVal x.1 := by
      rw [← h4]; field_simp; linarith
    rw [hvR, htR, rho, e4, hwR', div_pow]
    field_simp
    ring
  refine ⟨⟨⟨headMap x.1, hPst⟩, rfl⟩, ⟨w, hm⟩, hQ, hid, ?_⟩
  rw [hid]
  have hr : 0 < 2 * (2 / 3 : ℝ) ^ sVal x.1 := by positivity
  have h43 : (1 : ℝ) < (4 / 3 : ℝ) ^ depth x.1 := one_lt_pow₀ (by norm_num) (by omega)
  nlinarith

theorem coreCorrection_holds : coreCorrection := by
  intro x hx hs1
  obtain ⟨u', w, hu'o, ht, hu, hw, hw6, hP, hTop, hBot⟩ := dom_facts hx
  have hd1 : 1 ≤ depth x.1 := hx.2
  have hz : ∀ i < depth x.1, IsSt (burstSucc^[i] (headMap x.1)) := fun i hi => by
    rw [← hTop, chain_iter (by omega)]; exact chain_isSt hu'o (by omega)
  have hQ : burstSucc^[depth x.1] (headMap x.1) = x.1 := by
    rw [← hTop, chain_iter le_rfl, Nat.sub_self, hBot]
  have hPst : IsSt (headMap x.1) := by
    rw [← hTop]; exact chain_isSt hu'o hd1
  have hk : kVec x.1 = -∑ i ∈ Finset.range (depth x.1),
      delta (burstSucc^[i] (headMap x.1)) := by
    unfold kVec
    congr 1
    refine Finset.sum_congr rfl (fun i hi => ?_)
    exact pushL_iter_delta (fun j hj => hz j (by have := Finset.mem_range.mp hi; omega))
  refine ⟨?_, ?_, ?_⟩
  · refine ⟨⟨headMap x.1, hPst⟩, rfl, ?_⟩
    show 2 ≤ (headMap x.1).1 ∧ 3 ^ (headMap x.1).1 * (headMap x.1).2 % 4 = 3
    rw [hP]
    refine ⟨by simp only; omega, ?_⟩
    show 3 ^ (sVal x.1 + 1) * w % 4 = 3
    have h3 : 3 ^ (sVal x.1 + 1) * w = 3 * (1 + 4 ^ depth x.1 * u') := by rw [hw]; ring
    have h4 : 4 ∣ 4 ^ depth x.1 * u' := Dvd.dvd.mul_right (dvd_pow_self 4 (by omega)) _
    omega
  · intro z
    rw [hk, pushL_neg, pushL_sum_delta (fun i => burstSucc^[i] (headMap x.1)) hz]
    simp only [Pi.neg_apply, Finset.sum_apply]
    have h1 := Finset.sum_range_succ (fun i => delta (burstSucc^[i] (headMap x.1)) z)
      (depth x.1)
    have h2 := Finset.sum_range_succ' (fun i => delta (burstSucc^[i] (headMap x.1)) z)
      (depth x.1)
    have hf : ∀ i, burstSucc (burstSucc^[i] (headMap x.1)) =
        burstSucc^[i + 1] (headMap x.1) := fun i =>
      (Function.iterate_succ_apply' _ _ _).symm
    simp only [hf]
    simp only [hQ, Function.iterate_zero, id] at h1 h2
    linarith
  · have habs : ∀ z, |kVec x.1 z| = ∑ i ∈ Finset.range (depth x.1),
        delta (burstSucc^[i] (headMap x.1)) z := by
      intro z
      rw [hk]
      simp only [Pi.neg_apply, Finset.sum_apply, abs_neg]
      exact abs_of_nonneg (Finset.sum_nonneg fun i _ => delta_nonneg _ _)
    unfold l1norm
    simp_rw [habs]
    rw [Summable.tsum_finsetSum (fun i _ => delta_summable _)]
    rw [Finset.sum_congr rfl (fun i hi => tsum_delta (hz i (Finset.mem_range.mp hi)))]
    simp

/-! ## The reconstruction -/

theorem fwd {x : State} (hx : inDom x) :
    preE (headMap x.1) = 2 * depth x.1 ∧ recover (headMap x.1) = x.1 := by
  obtain ⟨u', w, hu'o, ht, hu, hw, hw6, hP, _, _⟩ := dom_facts hx
  have hd1 : 1 ≤ depth x.1 := hx.2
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
  have hv : x.1.2 % 2 = 1 := (coprime_six_mod x.2.2.2.1).1
  have hxt : tVal x.1 = 2 ^ x.1.1 * x.1.2 := rfl
  unfold recover
  rw [hT, hxt, padicValNat_two_pow_mul hv, Nat.mul_div_cancel_left _ (by positivity)]

theorem bwd {p : State} (he : Even (preE p.1)) (he0 : 0 < preE p.1)
    (hunit : p.1.1 = 1 → ¬ 3 ∣ preN p.1) {x : State} (hxr : x.1 = recover p.1)
    (hxD : x ∈ setD) : inDom x ∧ headMap x.1 = p.1 := by
  obtain ⟨⟨h, w⟩, hpp⟩ := p
  obtain ⟨hh1, hw1, hw6, hne⟩ := hpp
  dsimp only at hunit he he0 hxr ⊢
  have hw3 : ¬ 3 ∣ w := (coprime_six_iff.mp hw6).2
  have hpos : 1 ≤ 3 ^ (h - 1) * w := Nat.mul_pos (by positivity) hw1
  set N := 3 ^ (h - 1) * w - 1 with hNdef
  have hNe : preE (h, w) = padicValNat 2 N := rfl
  have hN0 : N ≠ 0 := by
    rcases Nat.eq_or_lt_of_le hh1 with h1 | h2
    · subst h1
      have : w ≠ 1 := fun hw => hne (by rw [hw])
      simp only [Nat.sub_self, pow_zero, one_mul] at hNdef
      omega
    · have h3 : 3 ≤ 3 ^ (h - 1) := by
        calc 3 = 3 ^ 1 := by norm_num
          _ ≤ 3 ^ (h - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      have : 3 ≤ 3 ^ (h - 1) * w := by
        calc 3 = 3 * 1 := by norm_num
          _ ≤ 3 ^ (h - 1) * w := Nat.mul_le_mul h3 hw1
      omega
  have hN3 : ¬ 3 ∣ N := by
    rcases Nat.eq_or_lt_of_le hh1 with h1 | h2
    · subst h1
      exact hunit rfl
    · obtain ⟨k, hk⟩ : ∃ k, h - 1 = k + 1 := ⟨h - 2, by omega⟩
      have : (3 ^ (h - 1) * w) % 3 = 0 := by
        rw [hk, pow_succ]
        simp [Nat.mul_mod]
      omega
  obtain ⟨r, hr⟩ := he
  have hNo : N = 2 ^ (r + r) * oddPart N := by
    rw [← hr, hNe]; exact (two_pow_padicValNat_mul_oddPart N).symm
  have hN'o : oddPart N % 2 = 1 := Nat.odd_iff.mp (oddPart_odd hN0)
  have hN'3 : ¬ 3 ∣ oddPart N := by
    intro h3d
    exact hN3 (by rw [hNo]; exact Dvd.dvd.mul_left h3d _)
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
  refine ⟨⟨hxD, by omega⟩, ?_⟩
  rw [headMap_eq hdep hu, hS, padicValNat_three_decomp _ _ _ hw6,
    ← hNu, show 1 + N = 3 ^ (h - 1) * w by omega, Nat.mul_div_cancel_left _ (by positivity)]
  simp only [Prod.mk.injEq]
  exact ⟨by omega, trivial⟩

theorem injective_holds : injective := by
  intro x y hx hy h
  apply Subtype.ext
  rw [← (fwd hx).2, ← (fwd hy).2, h]

theorem preimageIs_holds : preimageIs :=
  fun _ he he0 hu _ hxr hxD => bwd he he0 hu hxr hxD

theorem reconstruction_holds : reconstruction := fun _ hx => fwd hx

theorem preimage_holds : preimage := by
  intro p
  constructor
  · rintro ⟨x, hx, hxp⟩
    obtain ⟨hE, hR⟩ := fwd hx
    obtain ⟨u', w, _, _, hu, hw, _, hP, _, _⟩ := dom_facts hx
    rw [hxp] at hE hR
    refine ⟨⟨depth x.1, by omega⟩, by have := hx.2; omega, ?_, x, hR.symm, hx.1⟩
    intro _
    have hpN : preN p.1 = 4 ^ depth x.1 * u' := by
      rw [← hxp, hP]
      unfold preN
      simp only [Nat.add_sub_cancel]
      rw [← hw]
      omega
    obtain ⟨u'', _, hu''3, _, hu''⟩ := dom_param hx
    have hu'3 : ¬ 3 ∣ u' := fun h3 => hu''3 (by
      have : u'' = u' := by omega
      rw [this]; exact h3)
    rw [hpN]
    intro h3
    exact hu'3 ((Nat.Coprime.pow_right (depth x.1) (by norm_num : Nat.Coprime 3 4)).dvd_of_dvd_mul_left h3)
  · rintro ⟨he, he0, hu, x, hxr, hxD⟩
    exact ⟨x, (bwd he he0 hu hxr hxD).1, (bwd he he0 hu hxr hxD).2⟩

/-! ## The sparse classes -/

/-- The two valuations of an exponent `n` with `4^(n+d) = 4^d - 3^d + 3^(s+d)` modulo
`3^(s+d+1)`. -/
theorem valuations_of_modEq {d s n : ℕ} (hs : 1 ≤ s) (hn : 1 ≤ n)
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

theorem sparse_holds : sparse := by
  intro d s hd hs1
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
    obtain ⟨hv, hG⟩ := valuations_of_modEq hs1 (show 1 ≤ N0 + 3 ^ (s + d) * j by omega)
      (hmod j)
    obtain ⟨hdep, hsv⟩ := sparse_of (show 1 ≤ N0 + 3 ^ (s + d) * j by omega) hv hG
    have hn1 : 1 ≤ N0 + 3 ^ (s + d) * j := by omega
    generalize N0 + 3 ^ (s + d) * j = n at hn1 hdep hsv ⊢
    refine ⟨⟨(1 + 2 * n, 1), by simp only; omega, le_rfl, Nat.coprime_one_left _,
      fun h => by have := congrArg Prod.fst h; simp only at this; omega⟩, rfl,
      ⟨by simp only; omega, ?_⟩, hdep, hsv⟩
    show 3 ^ (1 + 2 * n) * 1 % 4 = 3
    rw [mul_one]
    exact three_pow_odd_mod n

/-! ## The eighth-power guard -/

theorem four_s_holds : four_s := by
  intro d s h
  obtain ⟨m, hm⟩ : ∃ m, 8 * s = 6 * d + m := ⟨8 * s - 6 * d, by omega⟩
  rw [show 13 * d + 8 * s = 19 * d + m by omega, show 6 * d + 8 * s = 12 * d + m by omega,
    pow_add, pow_add, pow_mul, pow_mul]
  exact Nat.mul_le_mul (Nat.pow_le_pow_left (by norm_num) d) (Nat.pow_le_pow_left (by norm_num) m)

theorem guard_nat {d s : ℕ} (h : 2 ^ (13 * d + 8 * s) ≤ 3 ^ (6 * d + 8 * s)) :
    9 ^ d * 2 ^ (16 * d + 8 * s) ≤ 8 ^ d * 3 ^ (8 * d + 8 * s) := by
  have h9 : (9 : ℕ) ^ d = 3 ^ (2 * d) := by rw [pow_mul]; norm_num
  have h8 : (8 : ℕ) ^ d = 2 ^ (3 * d) := by rw [pow_mul]; norm_num
  have e1 : 9 ^ d * 2 ^ (16 * d + 8 * s) = (3 ^ (2 * d) * 2 ^ (3 * d)) * 2 ^ (13 * d + 8 * s) := by
    rw [h9, show 16 * d + 8 * s = 3 * d + (13 * d + 8 * s) by omega, pow_add]
    ring
  have e2 : 8 ^ d * 3 ^ (8 * d + 8 * s) = (3 ^ (2 * d) * 2 ^ (3 * d)) * 3 ^ (6 * d + 8 * s) := by
    rw [h8, show 8 * d + 8 * s = 2 * d + (6 * d + 8 * s) by omega, pow_add]
    ring
  rw [e1, e2]
  exact Nat.mul_le_mul_left _ h

theorem guardInequality_holds : guardInequality := by
  intro x hx h
  have hf := (formula_holds x hx).2.2.2.2
  have hrho : rho x.1 ^ 8 = 2 ^ (16 * depth x.1 + 8 * sVal x.1) / 3 ^ (8 * depth x.1 + 8 * sVal x.1) := by
    unfold rho
    rw [div_pow, ← pow_mul, ← pow_mul]
    congr 2 <;> ring
  have hr0 : 0 ≤ rho x.1 := by unfold rho; positivity
  have hA : (0 : ℝ) < (headVal (headMap x.1) : ℝ) + 1 := by positivity
  have ht0 : (0 : ℝ) ≤ (tVal x.1 : ℝ) := by positivity
  have h8 : ((headVal (headMap x.1) : ℝ) + 1) ^ 8 < (rho x.1 * (tVal x.1 : ℝ)) ^ 8 :=
    pow_lt_pow_left₀ hf hA.le (by norm_num)
  have hg := guard_nat h
  have hgR : (9 : ℝ) ^ depth x.1 * 2 ^ (16 * depth x.1 + 8 * sVal x.1) ≤
      8 ^ depth x.1 * 3 ^ (8 * depth x.1 + 8 * sVal x.1) := by exact_mod_cast hg
  have h3p : (0 : ℝ) < 3 ^ (8 * depth x.1 + 8 * sVal x.1) := by positivity
  have hrr : (9 : ℝ) ^ depth x.1 * rho x.1 ^ 8 ≤ 8 ^ depth x.1 := by
    rw [hrho, ← mul_div_assoc, div_le_iff₀ h3p]
    exact hgR
  have h9 : (0 : ℝ) < 9 ^ depth x.1 := by positivity
  have hfin : (9 : ℝ) ^ depth x.1 * ((headVal (headMap x.1) : ℝ) + 1) ^ 8 <
      8 ^ depth x.1 * (tVal x.1 : ℝ) ^ 8 := by
    calc (9 : ℝ) ^ depth x.1 * ((headVal (headMap x.1) : ℝ) + 1) ^ 8
        < 9 ^ depth x.1 * (rho x.1 * (tVal x.1 : ℝ)) ^ 8 := mul_lt_mul_of_pos_left h8 h9
      _ = (9 ^ depth x.1 * rho x.1 ^ 8) * (tVal x.1 : ℝ) ^ 8 := by rw [mul_pow]; ring
      _ ≤ 8 ^ depth x.1 * (tVal x.1 : ℝ) ^ 8 :=
          mul_le_mul_of_nonneg_right hrr (by positivity)
  exact_mod_cast hfin

/-! ## The transport with charge `g` -/

theorem guard_le {g A R : ℕ} (h : 9 ^ g * A ^ 8 ≤ 8 ^ g * R ^ 8) : A ≤ R := by
  have h1 : 8 ^ g * R ^ 8 ≤ 9 ^ g * R ^ 8 :=
    Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) g)
  have h2 : A ^ 8 ≤ R ^ 8 := Nat.le_of_mul_le_mul_left (h.trans h1) (by positivity)
  exact (Nat.pow_le_pow_iff_left (by norm_num)).mp h2

theorem list_lemma {Rules : Set L5157.ResetRule} (hR : ∀ r ∈ Rules, corrHyp r) :
    ∀ (l : List L5157.ResetRule) (c : L5157.Cfg), listValid Rules c l → 1 ≤ c.2 →
      ∃ κ : State → ℝ, Summable κ ∧ l1norm κ ≤ (((l.map L5157.ResetRule.charge).sum : ℕ) : ℝ) ∧
        (∀ y, L5157.posVec (l.foldl L5157.applyRule c).1 y =
          L5157.posVec c.1 y - (κ y - pushL κ y)) ∧
        1 ≤ (l.foldl L5157.applyRule c).2 ∧ (l.foldl L5157.applyRule c).2 ≤ c.2 ∧
        9 ^ (l.map L5157.ResetRule.charge).sum * ((l.foldl L5157.applyRule c).2) ^ 8 ≤
          8 ^ (l.map L5157.ResetRule.charge).sum * c.2 ^ 8 := by
  intro l
  induction l with
  | nil =>
    intro c _ hc
    refine ⟨0, summable_zero, by simp [l1norm], fun y => ?_, hc, le_rfl, by simp⟩
    simp [L5157.pushL_zero]
  | cons r rs ih =>
    intro c hv hc
    obtain ⟨⟨hrR, hsrc, hg⟩, hv'⟩ := hv
    obtain ⟨hc1, k, hks, hkid, hkn⟩ := hR r hrR
    obtain ⟨κ', hκs, hκn, hκid, hκ1, hκm, hκr⟩ :=
      ih (L5157.applyRule c r) hv' (L5157.one_le_recordOf r.tgt)
    have hA : L5157.recordOf r.tgt ≤ c.2 := guard_le hg
    refine ⟨k + κ', hks.add hκs, ?_, fun y => ?_, hκ1, ?_, ?_⟩
    · have := L5155.l1norm_add_le hks hκs
      simp only [List.map_cons, List.sum_cons]
      rw [Nat.cast_add]
      linarith
    · have e1 := hκid y
      have e2 : L5157.posVec (L5157.applyRule c r).1 y = L5155.delta r.tgt.1 y := rfl
      have e3 : L5157.posVec c.1 y = L5155.delta r.src.1 y := by rw [hsrc]; rfl
      have e4 := hkid y
      have e5 : pushL (k + κ') y = pushL k y + pushL κ' y := by
        rw [pushL_add hks hκs]; rfl
      simp only [List.foldl_cons, Pi.add_apply]
      rw [e1, e2, e3, e5]
      linarith
    · simp only [List.foldl_cons]
      exact hκm.trans hA
    · simp only [List.foldl_cons, List.map_cons, List.sum_cons, pow_add]
      have h1 : 9 ^ r.charge * (L5157.recordOf r.tgt) ^ 8 ≤ 8 ^ r.charge * c.2 ^ 8 := hg
      calc 9 ^ r.charge * 9 ^ (rs.map L5157.ResetRule.charge).sum *
            ((rs.foldl L5157.applyRule (L5157.applyRule c r)).2) ^ 8
          = 9 ^ r.charge * (9 ^ (rs.map L5157.ResetRule.charge).sum *
            ((rs.foldl L5157.applyRule (L5157.applyRule c r)).2) ^ 8) := by ring
        _ ≤ 9 ^ r.charge * (8 ^ (rs.map L5157.ResetRule.charge).sum *
            (L5157.recordOf r.tgt) ^ 8) := Nat.mul_le_mul_left _ hκr
        _ = 8 ^ (rs.map L5157.ResetRule.charge).sum *
            (9 ^ r.charge * (L5157.recordOf r.tgt) ^ 8) := by ring
        _ ≤ 8 ^ (rs.map L5157.ResetRule.charge).sum * (8 ^ r.charge * c.2 ^ 8) :=
            Nat.mul_le_mul_left _ h1
        _ = 8 ^ r.charge * 8 ^ (rs.map L5157.ResetRule.charge).sum * c.2 ^ 8 := by ring

/-! ## One label -/

theorem record_inv {Rules : Set L5157.ResetRule} {P : L5157.Plan} (x : State)
    (hv : runValid Rules P) (hR : ∀ r ∈ Rules, corrHyp r) :
    ∀ t, 1 ≤ (L5157.postCfg P x t).2 ∧
      (L5157.postCfg P x t).2 ≤ (L5157.preCfg P x t).2 ∧
      (L5157.preCfg P x t).2 ≤ L5157.recordOf x ∧
      9 ^ L5157.chargeUpTo P x (t + 1) * ((L5157.postCfg P x t).2) ^ 8 ≤
        8 ^ L5157.chargeUpTo P x (t + 1) * (L5157.recordOf x) ^ 8 := by
  intro t
  induction t with
  | zero =>
    obtain ⟨-, -, -, -, h1, h2, h3⟩ := list_lemma hR (P x 0) (L5157.preCfg P x 0) (hv x 0)
      (L5157.one_le_recordOf x)
    rw [L5157.postCfg_eq]
    refine ⟨h1, h2, le_rfl, ?_⟩
    simpa [L5157.chargeUpTo, L5157.preCfg, L5157.initCfg] using h3
  | succ t ih =>
    obtain ⟨ih1, ih2, ih3, ih4⟩ := ih
    obtain ⟨-, -, -, -, h1, h2, h3⟩ := list_lemma hR (P x (t + 1)) (L5157.preCfg P x (t + 1))
      (hv x (t + 1)) ih1
    rw [L5157.postCfg_eq]
    have hpre : (L5157.preCfg P x (t + 1)).2 = (L5157.postCfg P x t).2 := rfl
    refine ⟨h1, h2, ?_, ?_⟩
    · rw [hpre]; exact ih2.trans ih3
    · rw [L5157.chargeUpTo_succ P x (t + 1), pow_add, pow_add]
      calc 9 ^ L5157.chargeUpTo P x (t + 1) * 9 ^ ((P x (t + 1)).map L5157.ResetRule.charge).sum *
            ((List.foldl L5157.applyRule (L5157.preCfg P x (t + 1)) (P x (t + 1))).2) ^ 8
          = 9 ^ L5157.chargeUpTo P x (t + 1) *
            (9 ^ ((P x (t + 1)).map L5157.ResetRule.charge).sum *
            ((List.foldl L5157.applyRule (L5157.preCfg P x (t + 1)) (P x (t + 1))).2) ^ 8) := by
            ring
        _ ≤ 9 ^ L5157.chargeUpTo P x (t + 1) *
            (8 ^ ((P x (t + 1)).map L5157.ResetRule.charge).sum *
            ((L5157.preCfg P x (t + 1)).2) ^ 8) := Nat.mul_le_mul_left _ h3
        _ = 8 ^ ((P x (t + 1)).map L5157.ResetRule.charge).sum *
            (9 ^ L5157.chargeUpTo P x (t + 1) * ((L5157.postCfg P x t).2) ^ 8) := by
            rw [hpre]; ring
        _ ≤ 8 ^ ((P x (t + 1)).map L5157.ResetRule.charge).sum *
            (8 ^ L5157.chargeUpTo P x (t + 1) * (L5157.recordOf x) ^ 8) :=
            Nat.mul_le_mul_left _ ih4
        _ = 8 ^ L5157.chargeUpTo P x (t + 1) *
            8 ^ ((P x (t + 1)).map L5157.ResetRule.charge).sum * (L5157.recordOf x) ^ 8 := by
            ring

theorem charge_budget {Rules : Set L5157.ResetRule} {P : L5157.Plan} (x : State)
    (hv : runValid Rules P) (hR : ∀ r ∈ Rules, corrHyp r) (N : ℕ) :
    (L5157.chargeUpTo P x N : ℝ) ≤ 8 * Real.log (L5157.recordOf x) / Real.log (9 / 8) := by
  have hlog := L5157.log_nine_eighths_pos
  have hrec : (0 : ℝ) < L5157.recordOf x := by exact_mod_cast L5157.one_le_recordOf x
  rcases N with _ | t
  · simp only [L5157.chargeUpTo, Finset.range_zero, Finset.sum_empty, Nat.cast_zero]
    exact div_nonneg (mul_nonneg (by norm_num) (Real.log_nonneg
      (by exact_mod_cast L5157.one_le_recordOf x))) hlog.le
  · obtain ⟨h1, -, -, h4⟩ := record_inv x hv hR t
    set G := L5157.chargeUpTo P x (t + 1) with hG
    have h4' : (9 : ℝ) ^ G ≤ 8 ^ G * (L5157.recordOf x : ℝ) ^ 8 := by
      have h5 : (9 : ℝ) ^ G * (((L5157.postCfg P x t).2 : ℕ) : ℝ) ^ 8 ≤
          8 ^ G * (L5157.recordOf x : ℝ) ^ 8 := by exact_mod_cast h4
      have h6 : (1 : ℝ) ≤ (((L5157.postCfg P x t).2 : ℕ) : ℝ) := by exact_mod_cast h1
      have h7 : (1 : ℝ) ≤ (((L5157.postCfg P x t).2 : ℕ) : ℝ) ^ 8 := one_le_pow₀ h6
      have h9 : (0 : ℝ) ≤ 9 ^ G := by positivity
      nlinarith
    have h8 := Real.log_le_log (by positivity) h4'
    rw [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow,
      Real.log_pow] at h8
    have e : Real.log (9 / 8) = Real.log 9 - Real.log 8 := Real.log_div (by norm_num) (by norm_num)
    rw [le_div_iff₀ hlog, e]
    push_cast at h8
    nlinarith

theorem label_bound {Rules : Set L5157.ResetRule} {P : L5157.Plan} (x : State)
    (hv : runValid Rules P) (hR : ∀ r ∈ Rules, corrHyp r) (N : ℕ) :
    l1norm (occupation N (L5155.delta x.1) -
      ∑ t ∈ Finset.range N, L5157.posVec (L5157.postCfg P x t).1) ≤
      2 * (L5157.chargeUpTo P x N : ℝ) := by
  have hrec : ∀ t, 1 ≤ (L5157.preCfg P x t).2 := by
    intro t
    cases t with
    | zero => exact L5157.one_le_recordOf x
    | succ t => exact (record_inv x hv hR t).1
  have key : ∀ t, ∃ κ : State → ℝ, Summable κ ∧
      l1norm κ ≤ (((P x t).map L5157.ResetRule.charge).sum : ℝ) ∧
      ∀ y, L5157.posVec (L5157.postCfg P x t).1 y =
        L5157.posVec (L5157.preCfg P x t).1 y - (κ y - pushL κ y) := by
    intro t
    obtain ⟨κ, h1, h2, h3, -⟩ := list_lemma hR (P x t) (L5157.preCfg P x t) (hv x t) (hrec t)
    rw [← L5157.postCfg_eq] at h3
    exact ⟨κ, h1, h2, h3⟩
  choose κ hκs hκn hκid using key
  have hF : ∀ t, Summable (L5157.posVec (L5157.postCfg P x t).1) := fun t =>
    L5157.posVec_summable _
  have h0 : ∀ y, L5157.posVec (L5157.postCfg P x 0).1 y =
      L5155.delta x.1 y - (κ 0 y - pushL (κ 0) y) := fun y => hκid 0 y
  have hs : ∀ t y, L5157.posVec (L5157.postCfg P x (t + 1)).1 y =
      pushL (L5157.posVec (L5157.postCfg P x t).1) y -
        (κ (t + 1) y - pushL (κ (t + 1)) y) := by
    intro t y
    rw [hκid (t + 1) y]
    show L5157.posVec (L5157.stepPos (L5157.postCfg P x t).1) y - _ = _
    rw [← L5157.pushL_posVec]
  refine (L5157.abstract_bound (L5155.delta_summable x.1) hF hκs h0 hs N).trans ?_
  have : ∑ s ∈ Finset.range N, l1norm (κ s) ≤
      ∑ s ∈ Finset.range N, (((P x s).map L5157.ResetRule.charge).sum : ℝ) :=
    Finset.sum_le_sum (fun s _ => hκn s)
  have e : (L5157.chargeUpTo P x N : ℝ) =
      ∑ s ∈ Finset.range N, (((P x s).map L5157.ResetRule.charge).sum : ℝ) := by
    simp [L5157.chargeUpTo]
  rw [e]
  linarith

/-! ## Assembly of the transport bound -/

theorem transport_holds : transport := by
  intro Rules P hR hv
  have hlog := L5157.log_nine_eighths_pos
  refine ⟨fun x => rfl, fun x t => ⟨(record_inv x hv hR t).2.1, (record_inv x hv hR t).2.2.1⟩,
    fun x N => charge_budget x hv hR N, fun N => ?_, fun t => ?_, fun N => ?_⟩
  · have hc : 0 ≤ 8 / Real.log (9 / 8) := div_nonneg (by norm_num) hlog.le
    have hb : ∀ x : State, source x * (L5157.chargeUpTo P x N : ℝ) ≤
        8 / Real.log (9 / 8) * (source x * Real.log (L5157.recordOf x)) := by
      intro x
      have := charge_budget x hv hR N
      calc source x * (L5157.chargeUpTo P x N : ℝ)
          ≤ source x * (8 * Real.log (L5157.recordOf x) / Real.log (9 / 8)) :=
            mul_le_mul_of_nonneg_left this (source_pos x).le
        _ = _ := by ring
    have hsum : Summable (fun x : State => source x * (L5157.chargeUpTo P x N : ℝ)) :=
      Summable.of_nonneg_of_le (fun x => mul_nonneg (source_pos x).le (Nat.cast_nonneg _)) hb
        (L5157.jTerm_summable.mul_left (8 / Real.log (9 / 8)))
    refine ⟨hsum, ?_⟩
    calc ∑' x : State, source x * (L5157.chargeUpTo P x N : ℝ)
        ≤ ∑' x : State, 8 / Real.log (9 / 8) * (source x * Real.log (L5157.recordOf x)) :=
          Summable.tsum_le_tsum hb hsum (L5157.jTerm_summable.mul_left (8 / Real.log (9 / 8)))
      _ = 8 * L5157.jMoment / Real.log (9 / 8) := by
          rw [tsum_mul_left]
          unfold L5157.jMoment
          ring
  · rw [L5157.projSource_eq]
    refine ⟨L5157.wsum_summable (L5157.posVec_wok _), fun y => ?_⟩
    unfold L5157.wsum
    refine tsum_nonneg (fun x => ?_)
    show 0 ≤ source x * L5157.posVec (L5157.postCfg P x t).1 y
    rw [L5157.posVec_apply]
    have := (source_pos x).le
    split_ifs <;> simp [this]
  · have hA := L5157.wok_occupation L5157.delta_wok N
    have hB := L5157.wok_finsum (G := fun t x => L5157.posVec (L5157.postCfg P x t).1)
      (fun t => L5157.posVec_wok _) N
    have hdiff : occupation N source - ∑ t ∈ Finset.range N, L5157.projSource P t =
        L5157.wsum (L5157.labelErr P N) := by
      have e1 : occupation N source =
          L5157.wsum (fun x => occupation N (L5155.delta x.1)) := by
        rw [L5157.source_eq_wsum, L5157.occupation_wsum L5157.delta_wok N]
      have e2 : ∑ t ∈ Finset.range N, L5157.projSource P t =
          L5157.wsum (fun x => ∑ t ∈ Finset.range N, L5157.posVec (L5157.postCfg P x t).1) := by
        simp only [L5157.projSource_eq]
        exact L5157.wsum_finsum (G := fun t x => L5157.posVec (L5157.postCfg P x t).1)
          (fun t => L5157.posVec_wok _) N
      rw [e1, e2, L5157.wsum_sub hA hB]
      rfl
    have hEs : ∀ x, Summable (L5157.labelErr P N x) := fun x =>
      (occupation_summable (L5155.delta_summable x.1) N).sub
        (L5157.l1norm_sum_le (κ := fun t => L5157.posVec (L5157.postCfg P x t).1)
          (fun t => L5157.posVec_summable _) N).1
    have hEb : ∀ x, l1norm (L5157.labelErr P N x) ≤
        16 / Real.log (9 / 8) * Real.log (L5157.recordOf x) := by
      intro x
      refine (label_bound x hv hR N).trans ?_
      have := charge_budget x hv hR N
      calc 2 * (L5157.chargeUpTo P x N : ℝ)
          ≤ 2 * (8 * Real.log (L5157.recordOf x) / Real.log (9 / 8)) := by linarith
        _ = _ := by ring
    have hEw : L5157.WOK (L5157.labelErr P N) := by
      refine ⟨hEs, Summable.of_nonneg_of_le
        (fun x => mul_nonneg (source_pos x).le (L5155.l1norm_nonneg _)) (fun x => ?_)
        (L5157.jTerm_summable.mul_left (16 / Real.log (9 / 8)))⟩
      calc source x * l1norm (L5157.labelErr P N x)
          ≤ source x * (16 / Real.log (9 / 8) * Real.log (L5157.recordOf x)) :=
            mul_le_mul_of_nonneg_left (hEb x) (source_pos x).le
        _ = 16 / Real.log (9 / 8) * (source x * Real.log (L5157.recordOf x)) := by ring
    rw [hdiff]
    refine (sq_summable (L5157.wsum_summable hEw)).2.trans ?_
    refine (L5157.wsum_l1 hEw).trans ?_
    calc ∑' x, source x * l1norm (L5157.labelErr P N x)
        ≤ ∑' x, 16 / Real.log (9 / 8) * (source x * Real.log (L5157.recordOf x)) := by
          refine Summable.tsum_le_tsum (fun x => ?_) hEw.wnorm
            (L5157.jTerm_summable.mul_left (16 / Real.log (9 / 8)))
          calc source x * l1norm (L5157.labelErr P N x)
              ≤ source x * (16 / Real.log (9 / 8) * Real.log (L5157.recordOf x)) :=
                mul_le_mul_of_nonneg_left (hEb x) (source_pos x).le
            _ = _ := by ring
      _ = 16 * L5157.jMoment / Real.log (9 / 8) := by
          rw [tsum_mul_left]
          unfold L5157.jMoment
          ring

/-! ## The rules -/

theorem jBound_holds : jBound := ⟨L5157.jTerm_summable, L5157.jMoment_le⟩

theorem guard_scaled_iff (c A R : ℕ) :
    9 ^ (8 * c) * A ^ 8 ≤ 8 ^ (8 * c) * R ^ 8 ↔ (A : ℝ) ≤ (8 / 9 : ℝ) ^ c * R := by
  have h1 : 9 ^ (8 * c) * A ^ 8 = (9 ^ c * A) ^ 8 := by rw [mul_pow, ← pow_mul, mul_comm c 8]
  have h2 : 8 ^ (8 * c) * R ^ 8 = (8 ^ c * R) ^ 8 := by rw [mul_pow, ← pow_mul, mul_comm c 8]
  rw [h1, h2, Nat.pow_le_pow_iff_left (by norm_num)]
  have h9 : (0 : ℝ) < 9 ^ c := by positivity
  rw [div_pow, div_mul_eq_mul_div, le_div_iff₀ h9]
  constructor
  · intro h; exact_mod_cast (by rw [mul_comm]; exact_mod_cast h : (A : ℝ) * 9 ^ c ≤ 8 ^ c * R)
  · intro h
    have : (A : ℝ) * 9 ^ c ≤ 8 ^ c * R := h
    exact_mod_cast (by rw [mul_comm]; exact this : (9 : ℝ) ^ c * A ≤ 8 ^ c * R)

theorem scaledOld_holds : scaledOld := by
  intro r hc
  obtain ⟨hc1, k, hks, hkid, hkn⟩ := hc
  refine ⟨⟨by show 1 ≤ 8 * r.charge; omega, k, hks, hkid, ?_⟩, fun R => ?_⟩
  · show l1norm k ≤ ((8 * r.charge : ℕ) : ℝ)
    push_cast
    exact hkn
  · exact guard_scaled_iff r.charge _ R

theorem excursionRule_holds : excursionRule := by
  intro x hx hs1 h
  obtain ⟨⟨y, hy, hyD⟩, hid, hn⟩ := coreCorrection_holds x hx hs1
  have hd1 : 1 ≤ depth x.1 := hx.2
  have hk : Summable (kVec x.1) := by
    unfold kVec
    exact (occupation_summable (delta_summable _) (depth x.1)).neg
  have hg := guardInequality_holds x hx h
  refine ⟨y, hyD, hy, ⟨hd1, kVec x.1, hk, fun z => ?_, ?_⟩, fun R hR => ?_⟩
  · have := hid z
    show L5155.delta x.1 z - L5155.delta y.1 z = _
    rw [hy]
    exact this
  · rw [hn]
  · show 9 ^ depth x.1 * (L5157.recordOf y) ^ 8 ≤ 8 ^ depth x.1 * R ^ 8
    have e1 : L5157.recordOf y = headVal (headMap x.1) + 1 := by rw [← hy]; rfl
    have e2 : L5157.recordOf x = tVal x.1 := by rw [L5157.recordOf_nat]; rfl
    rw [e2] at hR
    rw [e1]
    exact hg.le.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hR 8))

theorem claim : statement :=
  ⟨formula_holds, coreCorrection_holds, injective_holds, reconstruction_holds, preimage_holds,
    preimageIs_holds, sparse_holds, guardInequality_holds, four_s_holds, jBound_holds,
    transport_holds, scaledOld_holds, excursionRule_holds⟩

end Collatz.L5162
