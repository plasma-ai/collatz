/-
Collatz/G2Divergence/L271_TautCrashAbsorption/Proof.lean -- proof of claim L271.

Wiki claim: wiki/theory/g2_divergence/div/L271_taut_crash_absorption (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* 2-adic inversion: `n_D` solves `3 n_D + c = 2^D mod 2^(D+1)`
  (`classRep_spec`, from `3 * 3⁻¹ = 1` in `ZMod (2^(D+1))`); the pole
  depth is exactly `D` iff `2^(D+1) ∣ 3n + c - 2^D`
  (`poleDepth_eq_iff`), and since 3 is a unit mod `2^(D+1)` that
  congruence is the single class `n = n_D` (`class_iff`), whose
  members are odd automatically (`classRep_odd`).
* The AP: `2^D kappa_D = 3 n_D + c` with `kappa_D` odd
  (`kappa_spec`), so the crash-image formula is `kappa_D + 6m`
  (`member_formula`) and equals `T_c` of the member (`member_tc`).
* `kappa_D ∈ {1, 5}`: `0 < kappa_D < 6` from `1 ≤ n_D < 2^(D+1)`,
  odd, and `kappa_D 2^D = c mod 3` with `2^D mod 3` by parity
  (`two_pow_mod_three`), which fixes the closed form at both signs
  (`kappa_closed`); `crashTables_holds` and `partI_holds` assemble (i).
* Absorption (ii): the crash image is the next odd iterate
  (`tc_cast`), odd and positive (`tc_odd`), so a certified bound
  sends it to 1 and the orbit of `n` follows one step later
  (`partII_holds`).
* Slack floor (iii): `2^D T(n) = 3n + 1` (`two_pow_mul_tc_nat`) turns
  `3n + 1 > V 2^D` into `T(n) > V` (`lt_mul_iff_lt_tc`), and through
  the crash-cell decomposition into the offset form
  (`slackForms_holds`); a tail of a basin-avoiding orbit avoids 1
  (`reachesOne_of_iterate`) and its elements are odd
  (`iterate_odd`), so the contrapositive of (ii) applies at every
  element (`partIII_holds`).
* Twin falsification (iv): `T_{-1}(7) = 5`, `T_{-1}(5) = 7` by the
  depth congruence, so the orbit of 5 stays in `{5, 7}`
  (`twin_iterate`); 7 is `n_2` at `c = -1` by `class_iff`; `1` and
  `3` reach 1 (`tc_neg_three`), and 5 defeats every `V ≥ 5`
  (`partIV_holds`).
-/
import Collatz.G2Divergence.L271_TautCrashAbsorption.Statement
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Collatz.L271

theorem three_isCoprime_two_pow (k : ℕ) : IsCoprime (3 : ℤ) (2 ^ k) := by
  have h : IsCoprime (3 : ℤ) 2 := by
    rw [Int.isCoprime_iff_gcd_eq_one]; rfl
  exact h.pow_right

theorem classRep_spec (c : ℤ) (D : ℕ) :
    classRep c D < 2 ^ (D + 1) ∧
      (2 ^ (D + 1) : ℤ) ∣ 3 * (classRep c D : ℤ) + c - 2 ^ D := by
  have : NeZero (2 ^ (D + 1)) := ⟨by positivity⟩
  refine ⟨ZMod.val_lt _, ?_⟩
  have hcop : Nat.Coprime 3 (2 ^ (D + 1)) :=
    Nat.Coprime.pow_right _ (by decide : Nat.Coprime 3 2)
  have h3 := ZMod.coe_mul_inv_eq_one 3 hcop
  have key : ((3 * (classRep c D : ℤ) + c - 2 ^ D : ℤ) : ZMod (2 ^ (D + 1))) = 0 := by
    unfold classRep
    push_cast
    rw [ZMod.natCast_zmod_val]
    push_cast at h3
    linear_combination ((2 : ZMod (2 ^ (D + 1))) ^ D - c) * h3
  have := (ZMod.intCast_zmod_eq_zero_iff_dvd _ (2 ^ (D + 1))).mp key
  push_cast at this
  exact this

/-! The domain: odd `n` makes `3n + c` positive. -/

theorem pos_of_odd {c : ℤ} (hc : c = 1 ∨ c = -1) {n : ℕ} (hn : Odd n) :
    0 < 3 * (n : ℤ) + c := by
  obtain ⟨j, rfl⟩ := hn
  push_cast
  rcases hc with rfl | rfl <;> omega

/-! Pole depth by a single congruence -/

theorem poleDepth_eq_iff {c : ℤ} {n : ℕ} (hpos : 0 < 3 * (n : ℤ) + c) (D : ℕ) :
    poleDepth c n = D ↔ (2 ^ (D + 1) : ℤ) ∣ 3 * (n : ℤ) + c - 2 ^ D := by
  have haz : (((3 * (n : ℤ) + c).toNat : ℕ) : ℤ) = 3 * (n : ℤ) + c :=
    Int.toNat_of_nonneg hpos.le
  unfold poleDepth
  generalize (3 * (n : ℤ) + c).toNat = a at haz ⊢
  rw [← haz]
  have ha0 : a ≠ 0 := by omega
  constructor
  · intro hD
    obtain ⟨w, hw⟩ : 2 ^ D ∣ a := hD ▸ pow_padicValNat_dvd
    have hnd : ¬ 2 ^ (D + 1) ∣ a := hD ▸ pow_succ_padicValNat_not_dvd ha0
    have hwodd : w % 2 = 1 := by
      by_contra h
      apply hnd
      rw [hw, pow_succ]
      exact Nat.mul_dvd_mul_left _ (by omega)
    obtain ⟨j, hj⟩ : ∃ j, w = 2 * j + 1 := ⟨w / 2, by omega⟩
    refine ⟨j, ?_⟩
    rw [hw, hj]
    push_cast
    ring
  · rintro ⟨j, hj⟩
    have hdec : (a : ℤ) = 2 ^ D * (2 * j + 1) := by
      rw [pow_succ] at hj
      linear_combination hj
    apply le_antisymm
    · by_contra h
      push Not at h
      have h1 : 2 ^ (D + 1) ∣ a := (padicValNat_dvd_iff_le ha0).mpr h
      have hz : (2 ^ (D + 1) : ℤ) ∣ (a : ℤ) := by exact_mod_cast h1
      rw [hdec, pow_succ] at hz
      have h2 := (mul_dvd_mul_iff_left (by positivity : (2 : ℤ) ^ D ≠ 0)).mp hz
      omega
    · apply (padicValNat_dvd_iff_le ha0).mp
      have h1 : (2 ^ D : ℤ) ∣ (a : ℤ) := ⟨_, hdec⟩
      exact_mod_cast h1

/-! The crash image: `T_c(n) = (3n + c)/2^D` and `2^D T_c(n) = 3n + c` -/

theorem tc_cast {c : ℤ} {n : ℕ} (hpos : 0 < 3 * (n : ℤ) + c) :
    (tc c n : ℤ) = (3 * (n : ℤ) + c) / 2 ^ poleDepth c n := by
  unfold tc oddPart poleDepth
  rw [Int.natCast_div]
  push_cast
  rw [Int.toNat_of_nonneg hpos.le]

theorem two_pow_mul_tc {c : ℤ} {n : ℕ} (hpos : 0 < 3 * (n : ℤ) + c) :
    (2 : ℤ) ^ poleDepth c n * tc c n = 3 * (n : ℤ) + c := by
  have h := two_pow_padicValNat_mul_oddPart (3 * (n : ℤ) + c).toNat
  have h' : (((2 ^ padicValNat 2 (3 * (n : ℤ) + c).toNat *
      oddPart (3 * (n : ℤ) + c).toNat : ℕ) : ℤ)) = 3 * (n : ℤ) + c := by
    rw [h]; exact Int.toNat_of_nonneg hpos.le
  push_cast at h'
  exact h'

theorem oddPart_odd {a : ℕ} (ha : a ≠ 0) : Odd (oddPart a) := by
  have h := two_pow_padicValNat_mul_oddPart a
  have hnd : ¬ 2 ^ (padicValNat 2 a + 1) ∣ a := pow_succ_padicValNat_not_dvd ha
  rw [Nat.odd_iff]
  by_contra h'
  apply hnd
  conv_rhs => rw [← h]
  rw [pow_succ]
  exact Nat.mul_dvd_mul_left _ (by omega)

theorem tc_odd {c : ℤ} {n : ℕ} (hpos : 0 < 3 * (n : ℤ) + c) : Odd (tc c n) :=
  oddPart_odd (by omega)

/-! Part (i): the crash tables -/

theorem dvd_sub_iff_mod {M r n : ℕ} (hr : r < M) :
    (M : ℤ) ∣ (n : ℤ) - r ↔ n % M = r := by
  rw [← Nat.modEq_iff_dvd]
  unfold Nat.ModEq
  rw [Nat.mod_eq_of_lt hr]
  exact eq_comm

theorem classRep_odd {c : ℤ} (hc : c = 1 ∨ c = -1) {D : ℕ} (hD : 1 ≤ D) :
    Odd (classRep c D) := by
  obtain ⟨_, t, ht⟩ := classRep_spec c D
  obtain ⟨s, hs⟩ : (2 : ℤ) ∣ 2 ^ D := dvd_pow_self 2 (by omega)
  obtain ⟨q, hq⟩ : (2 : ℤ) ∣ 3 * (classRep c D : ℤ) + c :=
    ⟨s + 2 * s * t, by rw [pow_succ, hs] at ht; linear_combination ht⟩
  rw [Nat.odd_iff]
  rcases hc with rfl | rfl <;> omega

theorem class_iff {c : ℤ} (hc : c = 1 ∨ c = -1) {D : ℕ} (hD : 1 ≤ D) (n : ℕ) :
    (Odd n ∧ poleDepth c n = D) ↔ n % 2 ^ (D + 1) = classRep c D := by
  obtain ⟨hlt, hdvd⟩ := classRep_spec c D
  have key : (2 ^ (D + 1) : ℤ) ∣ 3 * (n : ℤ) + c - 2 ^ D ↔
      (2 ^ (D + 1) : ℤ) ∣ (n : ℤ) - classRep c D := by
    have e : 3 * (n : ℤ) + c - 2 ^ D =
        3 * ((n : ℤ) - classRep c D) + (3 * classRep c D + c - 2 ^ D) := by ring
    rw [e, dvd_add_left hdvd]
    exact ⟨fun h => (three_isCoprime_two_pow (D + 1)).symm.dvd_of_dvd_mul_left h,
      fun h => dvd_mul_of_dvd_right h 3⟩
  rw [← dvd_sub_iff_mod hlt]
  push_cast
  rw [← key]
  constructor
  · rintro ⟨hn, hpd⟩
    exact (poleDepth_eq_iff (pos_of_odd hc hn) D).mp hpd
  · intro h
    have hodd : Odd n := by
      obtain ⟨t, ht⟩ := h
      obtain ⟨s, hs⟩ : (2 : ℤ) ∣ 2 ^ D := dvd_pow_self 2 (by omega)
      obtain ⟨q, hq⟩ : (2 : ℤ) ∣ 3 * (n : ℤ) + c :=
        ⟨s + 2 * s * t, by rw [pow_succ, hs] at ht; linear_combination ht⟩
      rw [Nat.odd_iff]
      rcases hc with rfl | rfl <;> omega
    exact ⟨hodd, (poleDepth_eq_iff (pos_of_odd hc hodd) D).mpr h⟩

theorem kappa_spec (c : ℤ) (D : ℕ) :
    ∃ t : ℤ, kappa c D = 2 * t + 1 ∧
      2 ^ D * kappa c D = 3 * (classRep c D : ℤ) + c := by
  obtain ⟨_, t, ht⟩ := classRep_spec c D
  have e : 3 * (classRep c D : ℤ) + c = 2 ^ D * (2 * t + 1) := by
    rw [pow_succ] at ht
    linear_combination ht
  have hk : kappa c D = 2 * t + 1 := by
    unfold kappa
    rw [e]
    exact Int.mul_ediv_cancel_left _ (by positivity)
  exact ⟨t, hk, by rw [hk, e]⟩

theorem member_formula (c : ℤ) (D m : ℕ) :
    (3 * ((classRep c D : ℤ) + m * 2 ^ (D + 1)) + c) / 2 ^ D = kappa c D + 6 * m := by
  obtain ⟨_, hk⟩ := (kappa_spec c D).imp fun _ h => h.2
  have e : 3 * ((classRep c D : ℤ) + m * 2 ^ (D + 1)) + c =
      2 ^ D * (kappa c D + 6 * m) := by
    rw [pow_succ]
    linear_combination -hk
  rw [e]
  exact Int.mul_ediv_cancel_left _ (by positivity)

theorem member_tc {c : ℤ} (hc : c = 1 ∨ c = -1) {D : ℕ} (hD : 1 ≤ D) (m : ℕ) :
    (tc c (classRep c D + m * 2 ^ (D + 1)) : ℤ) = kappa c D + 6 * m := by
  obtain ⟨hlt, _⟩ := classRep_spec c D
  have hmod : (classRep c D + m * 2 ^ (D + 1)) % 2 ^ (D + 1) = classRep c D := by
    rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hlt]
  obtain ⟨hodd, hpd⟩ := (class_iff hc hD _).mpr hmod
  rw [tc_cast (pos_of_odd hc hodd), hpd, ← member_formula c D m]
  push_cast
  rfl

theorem two_pow_mod_three (D : ℕ) :
    ∃ t : ℤ, (2 : ℤ) ^ D = 3 * t + if D % 2 = 1 then 2 else 1 := by
  induction D with
  | zero => exact ⟨0, by norm_num⟩
  | succ k ih =>
    obtain ⟨t, ht⟩ := ih
    rw [pow_succ, ht]
    by_cases h : k % 2 = 1
    · have h' : ¬ (k + 1) % 2 = 1 := by omega
      exact ⟨2 * t + 1, by rw [if_pos h, if_neg h']; ring⟩
    · have h' : (k + 1) % 2 = 1 := by omega
      exact ⟨2 * t, by rw [if_neg h, if_pos h']; ring⟩

theorem kappa_closed {c : ℤ} (hc : c = 1 ∨ c = -1) {D : ℕ} (hD : 1 ≤ D) :
    (c = 1 → kappa c D = if D % 2 = 1 then 5 else 1) ∧
    (c = -1 → kappa c D = if D % 2 = 1 then 1 else 5) := by
  obtain ⟨t, hkt, hk⟩ := kappa_spec c D
  obtain ⟨hlt, _⟩ := classRep_spec c D
  have hr1 : 1 ≤ classRep c D := (classRep_odd hc hD).pos
  have hP : (0 : ℤ) < 2 ^ D := by positivity
  have hM : ((classRep c D : ℕ) : ℤ) < 2 * 2 ^ D := by
    have : ((classRep c D : ℕ) : ℤ) < ((2 ^ (D + 1) : ℕ) : ℤ) := by exact_mod_cast hlt
    push_cast at this
    rw [pow_succ] at this
    linarith
  have hr1' : (1 : ℤ) ≤ classRep c D := by exact_mod_cast hr1
  generalize kappa c D = κ at hkt hk ⊢
  generalize ((classRep c D : ℕ) : ℤ) = r at hM hr1' hk
  have hpos : 0 < κ := by
    by_contra h
    push Not at h
    have : (2 : ℤ) ^ D * κ ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hP.le h
    rcases hc with rfl | rfl <;> linarith
  have hlt6 : κ < 6 := by
    by_contra h
    push Not at h
    have : (2 : ℤ) ^ D * 6 ≤ 2 ^ D * κ := mul_le_mul_of_nonneg_left h hP.le
    rcases hc with rfl | rfl <;> linarith
  have hκ : κ = 1 ∨ κ = 3 ∨ κ = 5 := by omega
  obtain ⟨s, hs⟩ := two_pow_mod_three D
  generalize (2 : ℤ) ^ D = P at hs hk
  by_cases hD2 : D % 2 = 1
  · rw [if_pos hD2] at hs ⊢
    rw [if_pos hD2]
    rcases hκ with rfl | rfl | rfl <;> rcases hc with rfl | rfl <;> omega
  · rw [if_neg hD2] at hs ⊢
    rw [if_neg hD2]
    rcases hκ with rfl | rfl | rfl <;> rcases hc with rfl | rfl <;> omega

theorem crashTables_holds {c : ℤ} (hc : c = 1 ∨ c = -1) : crashTables c := by
  intro D hD
  obtain ⟨hlt, _⟩ := classRep_spec c D
  refine ⟨⟨(classRep_odd hc hD).pos, hlt, fun n _ hn => hn ▸ Nat.mod_le n _⟩,
    class_iff hc hD, fun m => ⟨member_formula c D m, member_tc hc hD m⟩, ?_, ?_⟩
  · have hf : (fun m : ℕ => (3 * ((classRep c D : ℤ) + m * 2 ^ (D + 1)) + c) / 2 ^ D) =
        fun m : ℕ => kappa c D + 6 * m := funext (member_formula c D)
    rw [hf]
    refine ⟨fun m _ => ⟨m, rfl⟩, fun m _ m' _ h => ?_, fun y hy => ?_⟩
    · simp only at h
      omega
    · obtain ⟨k, hk⟩ := hy
      exact ⟨k, trivial, hk.symm⟩
  · have h := kappa_closed hc hD
    rcases hc with rfl | rfl
    · rw [h.1 rfl]; split_ifs <;> simp
    · rw [h.2 rfl]; split_ifs <;> simp

theorem partI_holds : partI := by
  refine ⟨fun c hc => crashTables_holds hc, fun D hD => ?_, fun D hD => ?_⟩
  · rw [(kappa_closed (Or.inl rfl) hD).1 rfl]
    by_cases h : D % 2 = 1
    · rw [if_pos h, if_pos (Nat.odd_iff.mpr h)]
    · rw [if_neg h, if_neg (fun h' => h (Nat.odd_iff.mp h'))]
  · rw [(kappa_closed (Or.inr rfl) hD).2 rfl]
    by_cases h : D % 2 = 1
    · rw [if_pos h, if_pos (Nat.odd_iff.mpr h)]
    · rw [if_neg h, if_neg (fun h' => h (Nat.odd_iff.mp h'))]

/-! Orbits: tails and the odd-to-odd step -/

theorem reachesOne_of_iterate {f : ℕ → ℕ} {x : ℕ} (k : ℕ)
    (h : ReachesOne f (f^[k] x)) : ReachesOne f x := by
  obtain ⟨j, hj⟩ := h
  exact ⟨j + k, by rw [Function.iterate_add_apply]; exact hj⟩

theorem one_pos_of_odd (n : ℕ) : 0 < 3 * (n : ℤ) + 1 := by positivity

theorem iterate_odd {x : ℕ} (hx : Odd x) (k : ℕ) : Odd ((tc 1)^[k] x) := by
  induction k with
  | zero => exact hx
  | succ k _ =>
    rw [Function.iterate_succ_apply']
    exact tc_odd (one_pos_of_odd _)

/-! Part (ii): absorption at c = +1 -/

theorem partII_holds : partII := by
  intro V hV n D _ hD hle
  have hcast := tc_cast (one_pos_of_odd n)
  rw [← hD] at hcast
  have hodd := tc_odd (one_pos_of_odd n)
  have hle' : tc 1 n ≤ V := by
    have : (tc 1 n : ℤ) ≤ V := hcast ▸ hle
    exact_mod_cast this
  obtain ⟨k, hk⟩ := hV.2 (tc 1 n) hodd hodd.pos hle'
  exact ⟨k + 1, by rw [Function.iterate_succ_apply]; exact hk⟩

/-! Part (iii): the slack floor and its three forms -/

theorem two_pow_mul_tc_nat (n : ℕ) : 2 ^ poleDepth 1 n * tc 1 n = 3 * n + 1 := by
  have h := two_pow_mul_tc (one_pos_of_odd n)
  exact_mod_cast h

theorem lt_mul_iff_lt_tc (V n : ℕ) :
    V * 2 ^ poleDepth 1 n < 3 * n + 1 ↔ V < tc 1 n := by
  rw [← two_pow_mul_tc_nat n]
  have hP : 0 < 2 ^ poleDepth 1 n := by positivity
  constructor
  · intro h
    by_contra h'
    push Not at h'
    have : 2 ^ poleDepth 1 n * tc 1 n ≤ V * 2 ^ poleDepth 1 n := by
      rw [mul_comm]; exact Nat.mul_le_mul_right _ h'
    omega
  · intro h
    rw [mul_comm]
    exact Nat.mul_lt_mul_of_pos_left h hP

theorem one_le_poleDepth {n : ℕ} (hn : Odd n) : 1 ≤ poleDepth 1 n := by
  by_contra h
  have h0 : poleDepth 1 n = 0 := by omega
  have h1 := two_pow_mul_tc_nat n
  rw [h0, pow_zero, one_mul] at h1
  have h2 := tc_odd (one_pos_of_odd n)
  rw [h1] at h2
  obtain ⟨j, rfl⟩ := hn
  rw [Nat.odd_iff] at h2
  omega

theorem slackForms_holds : slackForms := by
  intro V n D hn hD
  have hD1 : 1 ≤ D := hD ▸ one_le_poleDepth hn
  have hcell : ∀ m : ℕ, n = classRep 1 D + m * 2 ^ (D + 1) →
      (V * 2 ^ D < 3 * n + 1 ↔ ((V : ℚ) - kappa 1 D) / 6 < m) := by
    intro m hm
    rw [hD, lt_mul_iff_lt_tc, ← hD]
    have ht := member_tc (Or.inl rfl) hD1 m
    rw [← hm] at ht
    rw [div_lt_iff₀ (by norm_num : (0 : ℚ) < 6)]
    constructor
    · intro h
      have h' : (V : ℤ) < kappa 1 D + 6 * m := by rw [← ht]; exact_mod_cast h
      have h'' : ((V : ℤ) : ℚ) < ((kappa 1 D + 6 * m : ℤ) : ℚ) := by exact_mod_cast h'
      push_cast at h''
      linarith
    · intro h
      have h' : ((V : ℤ) : ℚ) < ((kappa 1 D + 6 * m : ℤ) : ℚ) := by
        push_cast; linarith
      have h'' : (V : ℤ) < tc 1 n := by rw [ht]; exact_mod_cast h'
      exact_mod_cast h''
  refine ⟨⟨fun h => ?_, fun ⟨m, hm, hlt⟩ => (hcell m hm).mpr hlt⟩, by omega⟩
  have hmod : n % 2 ^ (D + 1) = classRep 1 D := (class_iff (Or.inl rfl) hD1 n).mp ⟨hn, hD.symm⟩
  have hm : n = classRep 1 D + n / 2 ^ (D + 1) * 2 ^ (D + 1) := by
    have := Nat.mod_add_div n (2 ^ (D + 1))
    rw [hmod] at this
    linarith
  exact ⟨n / 2 ^ (D + 1), hm, (hcell _ hm).mp h⟩

theorem partIII_holds : partIII := by
  refine ⟨slackForms_holds, ?_⟩
  intro V hV x hx hx1 k n D hn hD
  have hnodd : Odd n := hn ▸ iterate_odd hx k
  have hn1 : ¬ ReachesOne (tc 1) n := fun h => hx1 (reachesOne_of_iterate k (hn ▸ h))
  have hT : V < tc 1 n := by
    by_contra h
    push Not at h
    have hodd := tc_odd (one_pos_of_odd n)
    obtain ⟨j, hj⟩ := hV.2 (tc 1 n) hodd hodd.pos h
    exact hn1 ⟨j + 1, by rw [Function.iterate_succ_apply]; exact hj⟩
  have h1 : V * 2 ^ D < 3 * n + 1 := by rw [hD]; exact (lt_mul_iff_lt_tc V n).mpr hT
  obtain ⟨hcell, hint⟩ := slackForms_holds V n D hnodd hD
  exact ⟨h1, hcell.mp h1, hint.mp h1⟩

/-! Part (iv): the twin falsification at c = -1 -/

theorem poleDepth_neg_seven : poleDepth (-1) 7 = 2 :=
  (poleDepth_eq_iff (by norm_num) 2).mpr (by norm_num)

theorem tc_neg_seven : tc (-1) 7 = 5 := by
  have h := tc_cast (c := -1) (n := 7) (by norm_num)
  rw [poleDepth_neg_seven] at h
  norm_num at h
  exact_mod_cast h

theorem tc_neg_five : tc (-1) 5 = 7 := by
  have h := tc_cast (c := -1) (n := 5) (by norm_num)
  rw [(poleDepth_eq_iff (c := -1) (n := 5) (by norm_num) 1).mpr (by norm_num)] at h
  norm_num at h
  exact_mod_cast h

theorem tc_neg_three : tc (-1) 3 = 1 := by
  have h := tc_cast (c := -1) (n := 3) (by norm_num)
  rw [(poleDepth_eq_iff (c := -1) (n := 3) (by norm_num) 3).mpr (by norm_num)] at h
  norm_num at h
  exact_mod_cast h

theorem twin_iterate {x : ℕ} (hx : x = 5 ∨ x = 7) (k : ℕ) :
    (tc (-1))^[k] x = 5 ∨ (tc (-1))^[k] x = 7 := by
  induction k with
  | zero => exact hx
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h | h <;> rw [h]
    · exact Or.inr tc_neg_five
    · exact Or.inl tc_neg_seven

theorem not_reachesOne_twin {x : ℕ} (hx : x = 5 ∨ x = 7) : ¬ ReachesOne (tc (-1)) x := by
  rintro ⟨k, hk⟩
  rcases twin_iterate hx k with h | h <;> omega

theorem partIV_holds : partIV := by
  refine ⟨crashTables_holds (Or.inr rfl), ⟨?_, poleDepth_neg_seven, tc_neg_seven, tc_neg_five,
    not_reachesOne_twin (Or.inl rfl)⟩, ?_, ?_, ?_⟩
  · have h := (class_iff (c := -1) (Or.inr rfl) (D := 2) (by norm_num) 7).mp
      ⟨⟨3, rfl⟩, poleDepth_neg_seven⟩
    norm_num at h
    exact h.symm
  · intro V hV habs
    refine not_reachesOne_twin (Or.inr rfl) (habs 7 2 ⟨3, rfl⟩ poleDepth_neg_seven.symm ?_)
    norm_num
    exact_mod_cast hV
  · refine ⟨by norm_num, fun u hu h1 h3 => ?_⟩
    have hu' : u = 1 ∨ u = 3 := by
      obtain ⟨j, rfl⟩ := hu
      omega
    rcases hu' with rfl | rfl
    · exact ⟨0, rfl⟩
    · exact ⟨1, tc_neg_three⟩
  · intro V hV hcert
    exact not_reachesOne_twin (Or.inl rfl) (hcert.2 5 ⟨2, rfl⟩ (by norm_num) hV)

theorem claim : statement :=
  ⟨partI_holds, partII_holds, partIII_holds, partIV_holds⟩

end Collatz.L271
