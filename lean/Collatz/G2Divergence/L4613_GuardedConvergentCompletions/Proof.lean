/-
Collatz/G2Divergence/L4613_GuardedConvergentCompletions/Proof.lean -- proof of
claim L4613.

Wiki claim: wiki/theory/g2_divergence/pole_excursions/L4613_guarded_convergent_completions (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The order of 2 modulo `3^O` is `2 * 3^(O-1)` (lifting the exponent for
  `4^e - 1`, `two_pow_modEq_one_of_dvd` and `dvd_of_two_pow_modEq_one`), so 2
  generates the units modulo `3^O` (`exists_two_pow_modEq`).
* The exponent: for `w ≡ C mod 9` prime to three, the unit
  `u = C w^(-1)` is `≡ 1 mod 9`, hence `u^(3^(O-2)) ≡ 1 mod 3^O`, which
  forces the discrete logarithm `k` of `u` to be a multiple of three;
  the compatible congruences `J ≡ k mod 2 * 3^(O-1)`, `51 ∣ J` then
  have arbitrarily large solutions (`exists_exponent`).
* The carry `C` of a word (`carry`): `3^O n + C = 2^L m` realizes the
  word literally and lands on `m` (`realizes_of_carry_eq`); for a word
  ending in one `O ≥ 1` and `3 ∤ C` (`carry_facts`).
* The guarded residue `a` in `[1, 927]` with `a 2^L ≡ C mod 9` and
  `a 2^L ≡ 3^O h + C mod 103` (`exists_residue`, by the Chinese
  remainder theorem), and the finite terminal bank: every such `a`
  reaches one and has `3 d(T^s a) - 2 s ≤ 27` (`bankCheck` by
  `decide +kernel`, `bank_sound`).
* The endpoint `a 2^J`, `J ≥ 14`, has envelope zero
  (`envelope_endpoint`), and the preceding envelopes and depths are the
  backward propagation of the word (`back_formula`, from the L4506
  envelope recursion `envelope_eq` and `depth_succ`).
* `claim` composes these: `n = (a 2^(L+J) - C) / 3^O` for `J` large and
  `51 ∣ J` has `n ≡ h mod 103` since `2^51 ≡ 1 mod 103`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Proof
import Collatz.G2Divergence.L4613_GuardedConvergentCompletions.Statement

namespace Collatz.L4613

open Collatz.L4506

theorem totient_three_pow {O : ℕ} (hO : 1 ≤ O) : Nat.totient (3 ^ O) = 2 * 3 ^ (O - 1) := by
  rw [Nat.totient_prime_pow Nat.prime_three (by omega)]
  ring

theorem two_pow_modEq_one_of_dvd {O n : ℕ} (hO : 1 ≤ O) (hn : 2 * 3 ^ (O - 1) ∣ n) :
    2 ^ n ≡ 1 [MOD 3 ^ O] := by
  obtain ⟨c, rfl⟩ := hn
  have h := Nat.ModEq.pow_totient (Nat.Coprime.pow_right O (by norm_num : Nat.Coprime 2 3))
  rw [totient_three_pow hO] at h
  rw [pow_mul]
  simpa using h.pow c

theorem dvd_of_two_pow_modEq_one {O n : ℕ} (hO : 1 ≤ O) (h : 2 ^ n ≡ 1 [MOD 3 ^ O]) :
    2 * 3 ^ (O - 1) ∣ n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · exact dvd_zero _
  have h3 : 2 ^ n ≡ 1 [MOD 3] := by
    exact Nat.ModEq.of_dvd (dvd_pow_self 3 (by omega : O ≠ 0)) h
  obtain ⟨e, he⟩ : ∃ e, n = 2 * e := by
    rcases Nat.even_or_odd' n with ⟨e, rfl | rfl⟩
    · exact ⟨e, rfl⟩
    · exfalso
      have h4 : 4 ^ e ≡ 1 [MOD 3] := by
        simpa using (Nat.ModEq.pow e (by decide : 4 ≡ 1 [MOD 3]))
      have : 2 ^ (2 * e + 1) ≡ 2 [MOD 3] := by
        rw [pow_succ, pow_mul]
        simpa using (h4.mul_right 2 : (2 ^ 2) ^ e * 2 ≡ 1 * 2 [MOD 3])
      have h2 := this.symm.trans h3
      revert h2
      decide
  subst he
  have he0 : e ≠ 0 := by omega
  have h4 : 4 ^ e ≡ 1 [MOD 3 ^ O] := by simpa [pow_mul] using h
  have hd : 3 ^ O ∣ 4 ^ e - 1 ^ e := by
    rw [one_pow]
    exact (Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by norm_num))).1 h4.symm
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hlte : padicValNat 3 (4 ^ e - 1 ^ e) = padicValNat 3 (4 - 1) + padicValNat 3 e :=
    padicValNat.pow_sub_pow (p := 3) (by decide) (x := 4) (y := 1) (by norm_num) (by norm_num)
      (by norm_num) he0
  have hpos : 4 ^ e - 1 ^ e ≠ 0 := by
    rw [one_pow]
    have := Nat.one_lt_pow he0 (by norm_num : 1 < 4)
    omega
  have hle : O ≤ padicValNat 3 (4 ^ e - 1 ^ e) :=
    (padicValNat_dvd_iff_le (p := 3) hpos).1 hd
  rw [hlte] at hle
  have h3v : padicValNat 3 (4 - 1) = 1 := by
    norm_num [show (4 - 1 : ℕ) = 3 by rfl]
  have h3e : 3 ^ (O - 1) ∣ e := by
    refine (pow_dvd_pow 3 (by omega : O - 1 ≤ padicValNat 3 e)).trans pow_padicValNat_dvd
  exact mul_dvd_mul_left 2 h3e

theorem exists_two_pow_modEq {O x : ℕ} (hO : 1 ≤ O) (hx : ¬ 3 ∣ x) :
    ∃ k : ℕ, 2 ^ k ≡ x [MOD 3 ^ O] := by
  have hc2 : Nat.Coprime 2 (3 ^ O) := Nat.Coprime.pow_right O (by norm_num)
  have hcx : Nat.Coprime x (3 ^ O) :=
    Nat.Coprime.pow_right O ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 hx).symm
  have : NeZero (3 ^ O) := ⟨by positivity⟩
  let g : (ZMod (3 ^ O))ˣ := ZMod.unitOfCoprime 2 hc2
  have hgpow : ∀ n : ℕ, ((g ^ n : (ZMod (3 ^ O))ˣ) : ZMod (3 ^ O)) = ((2 ^ n : ℕ) : ZMod (3 ^ O)) := by
    intro n
    simp [g]
  have hord : orderOf g = 2 * 3 ^ (O - 1) := by
    apply Nat.dvd_antisymm
    · apply orderOf_dvd_of_pow_eq_one
      apply Units.ext
      rw [hgpow, Units.val_one]
      have h := (ZMod.natCast_eq_natCast_iff (2 ^ (2 * 3 ^ (O - 1))) 1 (3 ^ O)).2
        (two_pow_modEq_one_of_dvd hO dvd_rfl)
      rwa [Nat.cast_one] at h
    · apply dvd_of_two_pow_modEq_one hO
      have h := pow_orderOf_eq_one g
      have h2 := congrArg (fun u : (ZMod (3 ^ O))ˣ => (u : ZMod (3 ^ O))) h
      simp only [hgpow, Units.val_one] at h2
      exact (ZMod.natCast_eq_natCast_iff (2 ^ orderOf g) 1 (3 ^ O)).1
        (by rw [Nat.cast_one]; exact h2)
  have hcard : Nat.card (ZMod (3 ^ O))ˣ = 2 * 3 ^ (O - 1) := by
    rw [Nat.card_eq_fintype_card, ZMod.card_units_eq_totient, totient_three_pow hO]
  have htop : Subgroup.zpowers g = ⊤ := by
    apply Subgroup.eq_top_of_card_eq
    rw [Nat.card_zpowers, hord, hcard]
  have hmem : ZMod.unitOfCoprime x hcx ∈ Subgroup.zpowers g := by
    rw [htop]; exact Subgroup.mem_top _
  rw [← mem_powers_iff_mem_zpowers] at hmem
  obtain ⟨k, hk⟩ := hmem
  refine ⟨k, ?_⟩
  have h2 := congrArg (fun u : (ZMod (3 ^ O))ˣ => (u : ZMod (3 ^ O))) hk
  simp only [hgpow] at h2
  simpa using (ZMod.natCast_eq_natCast_iff _ _ _).1 h2

/-- `u ≡ 1 mod 9` gives `u^(3^(O-2)) ≡ 1 mod 3^O`, by lifting the exponent. -/
theorem pow_modEq_one_of_modEq_nine {O u : ℕ} (hO : 2 ≤ O) (hu : u ≡ 1 [MOD 9]) :
    u ^ 3 ^ (O - 2) ≡ 1 [MOD 3 ^ O] := by
  rcases Nat.lt_or_ge 1 u with h1 | h1
  · have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
    have h9 : 9 ∣ u - 1 := (Nat.modEq_iff_dvd' (by omega)).1 hu.symm
    have h3 : 3 ∣ u - 1 := (by norm_num : 3 ∣ 9).trans h9
    have hx : ¬ 3 ∣ u := by
      have : u % 9 = 1 := hu
      omega
    have hlte : padicValNat 3 (u ^ 3 ^ (O - 2) - 1 ^ 3 ^ (O - 2)) =
        padicValNat 3 (u - 1) + padicValNat 3 (3 ^ (O - 2)) :=
      padicValNat.pow_sub_pow (p := 3) (by decide) (x := u) (y := 1) h1 h3 hx
        (by positivity)
    have h9v : 2 ≤ padicValNat 3 (u - 1) := by
      have h9' : 3 ^ 2 ∣ u - 1 := by simpa using h9
      exact (padicValNat_dvd_iff_le (p := 3) (by omega)).1 h9'
    rw [padicValNat.prime_pow] at hlte
    have hle : O ≤ padicValNat 3 (u ^ 3 ^ (O - 2) - 1 ^ 3 ^ (O - 2)) := by
      rw [hlte]; omega
    have hpos : u ^ 3 ^ (O - 2) - 1 ^ 3 ^ (O - 2) ≠ 0 := by
      rw [one_pow]
      have := Nat.one_lt_pow (by positivity : 3 ^ (O - 2) ≠ 0) h1
      omega
    have hd : 3 ^ O ∣ u ^ 3 ^ (O - 2) - 1 ^ 3 ^ (O - 2) :=
      (pow_dvd_pow 3 hle).trans pow_padicValNat_dvd
    rw [one_pow] at hd
    exact ((Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by omega))).2 hd).symm
  · have : u = 1 := by
      have : u ≠ 0 := by
        rintro rfl
        revert hu
        decide
      omega
    subst this
    simp [Nat.ModEq]

theorem two_pow_modEq_of_modEq {O a b : ℕ} (hO : 1 ≤ O) (h : a ≡ b [MOD 2 * 3 ^ (O - 1)]) :
    2 ^ a ≡ 2 ^ b [MOD 3 ^ O] := by
  have key : ∀ n : ℕ, 2 ^ n ≡ 2 ^ (n % (2 * 3 ^ (O - 1))) [MOD 3 ^ O] := by
    intro n
    conv_lhs => rw [← Nat.mod_add_div n (2 * 3 ^ (O - 1))]
    rw [pow_add, pow_mul]
    have := ((two_pow_modEq_one_of_dvd hO dvd_rfl).pow (n / (2 * 3 ^ (O - 1)))).mul_left
      (2 ^ (n % (2 * 3 ^ (O - 1))))
    simpa using this.symm.symm
  have hab : 2 ^ (a % (2 * 3 ^ (O - 1))) ≡ 2 ^ (b % (2 * 3 ^ (O - 1))) [MOD 3 ^ O] := by
    rw [show a % (2 * 3 ^ (O - 1)) = b % (2 * 3 ^ (O - 1)) from h]
  exact (key a).trans (hab.trans (key b).symm)

/-- For `w ≡ C mod 9` prime to three there is an exponent `k`, a multiple of
three, with `w 2^k ≡ C mod 3^O`. -/
theorem exists_exponent_three_dvd {O w C : ℕ} (hO : 1 ≤ O) (hC : ¬ 3 ∣ C)
    (hw : w ≡ C [MOD 9]) : ∃ k : ℕ, 3 ∣ k ∧ w * 2 ^ k ≡ C [MOD 3 ^ O] := by
  have hw3 : ¬ 3 ∣ w := by
    have : w % 9 = C % 9 := hw
    omega
  rcases Nat.eq_or_lt_of_le hO with rfl | hO2
  · refine ⟨0, dvd_zero _, ?_⟩
    simpa using Nat.ModEq.of_dvd (by norm_num : 3 ∣ 9) hw
  have hO2 : 2 ≤ O := hO2
  have hcop : Nat.Coprime w (3 ^ O) :=
    Nat.Coprime.pow_right O ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 hw3).symm
  have h3O : 1 < 3 ^ O := Nat.one_lt_pow (by omega) (by norm_num)
  obtain ⟨w', -, hw'⟩ := Nat.exists_mul_mod_eq_one_of_coprime hcop h3O
  have hww' : w * w' ≡ 1 [MOD 3 ^ O] := by
    rw [Nat.ModEq, hw', Nat.mod_eq_of_lt h3O]
  have hu : C * w' * w ≡ C [MOD 3 ^ O] := by
    calc C * w' * w = C * (w' * w) := mul_assoc _ _ _
      _ ≡ C * 1 [MOD 3 ^ O] := by rw [mul_comm w' w]; exact hww'.mul_left C
      _ = C := mul_one C
  have hu3 : ¬ 3 ∣ C * w' := by
    intro h
    have h3 : C * w' * w ≡ C [MOD 3] :=
      Nat.ModEq.of_dvd (dvd_pow_self 3 (by omega : O ≠ 0)) hu
    have h0 : (C * w' * w) % 3 = 0 := Nat.mod_eq_zero_of_dvd (Dvd.dvd.mul_right h w)
    have h3' : (C * w' * w) % 3 = C % 3 := h3
    omega
  obtain ⟨k, hk⟩ := exists_two_pow_modEq hO hu3
  have hk' : w * 2 ^ k ≡ C [MOD 3 ^ O] := by
    calc w * 2 ^ k ≡ w * (C * w') [MOD 3 ^ O] := hk.mul_left w
      _ = C * w' * w := mul_comm _ _
      _ ≡ C [MOD 3 ^ O] := hu
  refine ⟨k, ?_, hk'⟩
  have h9 : C * w' ≡ 1 [MOD 9] := by
    have h9u : C * w' * w ≡ C [MOD 9] := Nat.ModEq.of_dvd (by
      have := pow_dvd_pow 3 hO2
      norm_num at this
      exact this) hu
    have : w * (C * w') ≡ w * 1 [MOD 9] := by
      rw [mul_comm w (C * w'), mul_one]
      exact h9u.trans hw.symm
    refine Nat.ModEq.cancel_left_of_coprime ?_ this
    have : Nat.Coprime 9 w := by
      have h1 : Nat.Coprime 3 w := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 hw3
      simpa using Nat.Coprime.pow_left 2 h1
    exact this
  have hpow := pow_modEq_one_of_modEq_nine hO2 h9
  have h2k : 2 ^ (k * 3 ^ (O - 2)) ≡ 1 [MOD 3 ^ O] := by
    rw [pow_mul]
    exact (hk.pow _).trans hpow
  have hdvd := dvd_of_two_pow_modEq_one hO h2k
  have hO' : 3 ^ (O - 1) = 3 ^ (O - 2) * 3 := by
    rw [← pow_succ]; congr 1; omega
  rw [hO', ← mul_assoc, mul_comm 2 (3 ^ (O - 2)), mul_assoc] at hdvd
  have h6 : 2 * 3 ∣ k := by
    rw [mul_comm k] at hdvd
    exact Nat.dvd_of_mul_dvd_mul_left (by positivity) hdvd
  exact (Dvd.intro_left 2 rfl).trans h6

theorem exists_exponent {O w C : ℕ} (hO : 1 ≤ O) (hC : ¬ 3 ∣ C) (hw : w ≡ C [MOD 9])
    (B : ℕ) : ∃ J : ℕ, B ≤ J ∧ 51 ∣ J ∧ w * 2 ^ J ≡ C [MOD 3 ^ O] := by
  obtain ⟨k, hk3, hk⟩ := exists_exponent_three_dvd hO hC hw
  have hcop17 : Nat.Coprime 17 (2 * 3 ^ (O - 1)) :=
    Nat.Coprime.mul_right (by norm_num) (Nat.Coprime.pow_right _ (by norm_num))
  have hgcd : Nat.gcd (2 * 3 ^ (O - 1)) 51 ∣ k := by
    have : Nat.gcd (2 * 3 ^ (O - 1)) (3 * 17) = Nat.gcd (2 * 3 ^ (O - 1)) 3 :=
      Nat.Coprime.gcd_mul_right_cancel_right 3 hcop17
    rw [show (51 : ℕ) = 3 * 17 by norm_num, this]
    exact (Nat.gcd_dvd_right _ _).trans hk3
  obtain ⟨J0, hJ0M, hJ051⟩ := Nat.chineseRemainder' (n := 2 * 3 ^ (O - 1)) (m := 51) (a := k)
    (b := 0) ((Nat.modEq_zero_iff_dvd.2 hgcd).trans (Nat.modEq_zero_iff_dvd.2 (dvd_zero _)).symm)
  refine ⟨J0 + 51 * (2 * 3 ^ (O - 1)) * B, ?_, ?_, ?_⟩
  · have : 1 ≤ 51 * (2 * 3 ^ (O - 1)) := Nat.one_le_iff_ne_zero.2 (by positivity)
    nlinarith
  · have : J0 ≡ 0 [MOD 51] := hJ051
    exact Nat.modEq_zero_iff_dvd.1 (by
      have h2 : J0 + 51 * (2 * 3 ^ (O - 1)) * B ≡ J0 + 0 [MOD 51] :=
        (Nat.ModEq.refl J0).add (Nat.modEq_zero_iff_dvd.2 ((dvd_mul_right 51 _).mul_right B))
      exact h2.trans (by simpa using this))
  · have hM : J0 + 51 * (2 * 3 ^ (O - 1)) * B ≡ k [MOD 2 * 3 ^ (O - 1)] := by
      have h2 : J0 + 51 * (2 * 3 ^ (O - 1)) * B ≡ J0 + 0 [MOD 2 * 3 ^ (O - 1)] :=
        (Nat.ModEq.refl J0).add (Nat.modEq_zero_iff_dvd.2
          (Dvd.intro_left (51 * B) (by ring)))
      exact (by simpa using h2 : _ ≡ J0 [MOD _]).trans hJ0M
    exact ((two_pow_modEq_of_modEq hO hM).mul_left w).trans hk

/-- The carry `C` of a word: for a start `n` the word's endpoint satisfies
`2^|W| T^|W|(n) = 3^O n + C`, with `O` the number of ones; by the back
recursion `C (b :: w) = [b] 3^O(w) + 2 C(w)`. -/
def carry : List Bool → ℕ
  | [] => 0
  | b :: w => (if b then 3 ^ w.count true else 0) + 2 * carry w

theorem realizes_cons {b : Bool} {W : List Bool} {n : ℕ} :
    Realizes (b :: W) n ↔ n % 2 = (if b then 1 else 0) ∧ Realizes W (collatzT n) := by
  constructor
  · intro h
    refine ⟨h 0 (by simp), fun i hi => ?_⟩
    have := h (i + 1) (by simpa using hi)
    simpa [parityVec, Function.iterate_succ_apply] using this
  · rintro ⟨h0, h1⟩ i hi
    cases i with
    | zero => simpa [parityVec] using h0
    | succ i =>
      have := h1 i (by simpa using hi)
      simpa [parityVec, Function.iterate_succ_apply] using this

theorem realizes_nil (n : ℕ) : Realizes [] n := fun i hi => by simp at hi

theorem step_even {P n c R : ℕ} (hP : P % 2 = 1) (h : P * n + 2 * c = 2 * R) :
    n % 2 = 0 ∧ P * (n / 2) + c = R := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' n
  · have e : P * (2 * k) = 2 * (P * k) := by ring
    rw [e] at h
    refine ⟨by omega, ?_⟩
    rw [Nat.mul_div_cancel_left _ (by norm_num)]
    omega
  · exfalso
    have e : P * (2 * k + 1) = 2 * (P * k) + P := by ring
    rw [e] at h
    omega

theorem step_odd {P n c R : ℕ} (hP : P % 2 = 1) (h : P * (3 * n) + P + 2 * c = 2 * R) :
    n % 2 = 1 ∧ P * ((3 * n + 1) / 2) + c = R := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' n
  · exfalso
    have e : P * (3 * (2 * k)) = 2 * (3 * (P * k)) := by ring
    rw [e] at h
    omega
  · have e : P * (3 * (2 * k + 1)) = 2 * (3 * (P * k)) + 3 * P := by ring
    have e2 : P * ((3 * (2 * k + 1) + 1) / 2) = P * (3 * k + 2) := by
      congr 1; omega
    refine ⟨by omega, ?_⟩
    rw [e2]
    rw [e] at h
    have e3 : P * (3 * k + 2) = 3 * (P * k) + 2 * P := by ring
    omega

/-- Solving the carry equation realizes the word and lands on `m`. -/
theorem realizes_of_carry_eq : ∀ (W : List Bool) (n m : ℕ),
    3 ^ W.count true * n + carry W = 2 ^ W.length * m →
    Realizes W n ∧ collatzT^[W.length] n = m
  | [], n, m, h => by
    simp [carry] at h
    exact ⟨realizes_nil n, by simpa using h⟩
  | b :: W, n, m, h => by
    have hP : 3 ^ W.count true % 2 = 1 := by
      rw [Nat.pow_mod]; simp
    cases b
    · simp only [carry, List.count_cons, List.length_cons, ite_false, Bool.false_eq_true,
        beq_iff_eq, Bool.false_eq_true, add_zero, zero_add] at h ⊢
      have h2 : 3 ^ W.count true * n + 2 * carry W = 2 * (2 ^ W.length * m) := by
        rw [pow_succ] at h
        linarith
      obtain ⟨hn, h'⟩ := step_even hP h2
      rw [← collatzT_of_even hn] at h'
      obtain ⟨h1, h3⟩ := realizes_of_carry_eq W _ _ h'
      refine ⟨realizes_cons.2 ⟨by simpa using hn, h1⟩, ?_⟩
      rw [Function.iterate_succ_apply]
      exact h3
    · simp only [carry, List.count_cons, List.length_cons, beq_self_eq_true, ite_true] at h ⊢
      have h2 : 3 ^ W.count true * (3 * n) + 3 ^ W.count true + 2 * carry W =
          2 * (2 ^ W.length * m) := by
        rw [pow_succ] at h
        rw [pow_succ] at h
        linarith
      obtain ⟨hn, h'⟩ := step_odd hP h2
      rw [← collatzT_of_odd hn] at h'
      obtain ⟨h1, h3⟩ := realizes_of_carry_eq W _ _ h'
      refine ⟨realizes_cons.2 ⟨by simpa using hn, h1⟩, ?_⟩
      rw [Function.iterate_succ_apply]
      exact h3

theorem carry_facts : ∀ W : List Bool, W.getLast? = some true →
    1 ≤ W.count true ∧ ¬ 3 ∣ carry W
  | [], h => by simp at h
  | [b], h => by
    simp only [List.getLast?_singleton, Option.some.injEq] at h
    subst h
    simp [carry]
  | b :: c :: W, h => by
    have h' : (c :: W).getLast? = some true := by simpa using h
    obtain ⟨h1, h2⟩ := carry_facts (c :: W) h'
    have h3 : 3 ∣ 3 ^ (c :: W).count true := dvd_pow_self 3 (by omega)
    refine ⟨?_, ?_⟩
    · rw [List.count_cons]; omega
    · rw [carry]
      cases b <;> simp only [Bool.false_eq_true, ite_true, ite_false, zero_add] <;> omega

theorem padicValNat_le_of_mod_ne {x m : ℕ} (h : (x + 1) % 2 ^ m ≠ 0) :
    padicValNat 2 (x + 1) < m := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  by_contra hc
  rw [not_lt] at hc
  have h2 : 2 ^ m ∣ x + 1 := (padicValNat_dvd_iff_le (p := 2) (by omega)).2 hc
  exact h (Nat.mod_eq_zero_of_dvd h2)

theorem iterate_le_two {x : ℕ} (hx : x = 1 ∨ x = 2) : ∀ i : ℕ, collatzT^[i] x = 1 ∨ collatzT^[i] x = 2
  | 0 => by simpa using hx
  | i + 1 => by
    rw [Function.iterate_succ_apply]
    have : ∀ y : ℕ, (y = 1 ∨ y = 2) → (collatzT y = 1 ∨ collatzT y = 2) := by
      rintro y (rfl | rfl)
      · right; decide
      · left; decide
    exact iterate_le_two (this x hx) i

/-- One run of the bank check: follow the orbit from `x` at time `s`,
checking the depth bound `3 d ≤ 27 + 2 s` until it reaches one. -/
def bankLoop : ℕ → ℕ → ℕ → Bool
  | 0, x, _ => x == 1
  | f + 1, x, s =>
    ((x + 1) % 2 ^ ((27 + 2 * s) / 3 + 1) != 0) && (x == 1 || bankLoop f (collatzT x) (s + 1))

theorem bankLoop_sound : ∀ (f x s : ℕ), bankLoop f x s = true →
    (∃ k : ℕ, collatzT^[k] x = 1) ∧
      ∀ i : ℕ, 3 * padicValNat 2 (collatzT^[i] x + 1) ≤ 27 + 2 * (s + i)
  | 0, x, s, h => by
    simp only [bankLoop, beq_iff_eq] at h
    subst h
    refine ⟨⟨0, rfl⟩, fun i => ?_⟩
    have h2 := iterate_le_two (Or.inl rfl) i
    have : padicValNat 2 (collatzT^[i] 1 + 1) ≤ 1 := by
      rcases h2 with h2 | h2 <;> rw [h2] <;>
        exact Nat.lt_succ_iff.1 (padicValNat_le_of_mod_ne (m := 2) (by norm_num))
    omega
  | f + 1, x, s, h => by
    simp only [bankLoop, Bool.and_eq_true, bne_iff_ne, ne_eq, Bool.or_eq_true, beq_iff_eq] at h
    obtain ⟨h0, h1 | h1⟩ := h
    · have hv := padicValNat_le_of_mod_ne h0
      subst h1
      refine ⟨⟨0, rfl⟩, fun i => ?_⟩
      have h2 := iterate_le_two (Or.inl rfl) i
      have : padicValNat 2 (collatzT^[i] 1 + 1) ≤ 1 := by
        rcases h2 with h2 | h2 <;> rw [h2] <;>
        exact Nat.lt_succ_iff.1 (padicValNat_le_of_mod_ne (m := 2) (by norm_num))
      omega
    · obtain ⟨⟨k, hk⟩, hb⟩ := bankLoop_sound f (collatzT x) (s + 1) h1
      refine ⟨⟨k + 1, by rw [Function.iterate_succ_apply]; exact hk⟩, fun i => ?_⟩
      cases i with
      | zero =>
        have hv := padicValNat_le_of_mod_ne h0
        simp only [Function.iterate_zero, id]
        omega
      | succ i =>
        have := hb i
        rw [Function.iterate_succ_apply]
        omega

/-- The finite terminal bank: every `a < 928` prime to three passes the
bank check, which follows its orbit for at most 120 steps. -/
theorem bankCheck : ∀ a < 928, a = 0 ∨ a % 3 = 0 ∨ bankLoop 120 a 0 = true := by
  decide +kernel

/-- Every `a` in the bank reaches one and has `3 d(T^s a) - 2 s ≤ 27`. -/
theorem bank_sound {a : ℕ} (h1 : 1 ≤ a) (h2 : a ≤ 927) (h3 : ¬ 3 ∣ a) :
    (∃ k : ℕ, collatzT^[k] a = 1) ∧ ∀ s : ℕ, 3 * (depth a s : ℤ) - 2 * s ≤ 27 := by
  rcases bankCheck a (by omega) with h | h | h
  · omega
  · omega
  · obtain ⟨hk, hb⟩ := bankLoop_sound 120 a 0 h
    refine ⟨hk, fun s => ?_⟩
    have := hb s
    simp only [depth]
    omega

theorem iterate_two_pow_mul (a j : ℕ) : ∀ i : ℕ, collatzT^[i] (a * 2 ^ (i + j)) = a * 2 ^ j
  | 0 => by simp
  | i + 1 => by
    have hx : a * 2 ^ (i + 1 + j) = (a * 2 ^ (i + j)) * 2 := by ring
    have he : (a * 2 ^ (i + 1 + j)) % 2 = 0 := by
      rw [hx]; exact Nat.mul_mod_left _ _
    rw [Function.iterate_succ_apply, collatzT_of_even he, hx, Nat.mul_div_cancel _ (by norm_num)]
    exact iterate_two_pow_mul a j i

theorem padicValNat_succ_of_even {x : ℕ} (hx : x % 2 = 0) : padicValNat 2 (x + 1) = 0 :=
  padicValNat.eq_zero_of_not_dvd (by omega)

theorem orbit_add (n L u : ℕ) :
    collatzT^[L + u] n = collatzT^[u] (collatzT^[L] n) := by
  rw [add_comm, Function.iterate_add_apply]

/-- A word ends at `a 2^J` with `J ≥ 14` and the bank bound on `a`:
the terminal envelope is zero. -/
theorem envelope_endpoint {n L a J : ℕ} (hz : collatzT^[L] n = a * 2 ^ J) (hJ : 14 ≤ J)
    (hb : ∀ s : ℕ, 3 * (depth a s : ℤ) - 2 * s ≤ 27) : envelope n L = 0 := by
  have hdepth : ∀ i : ℕ, i < J → depth n (L + i) = 0 := by
    intro i hi
    obtain ⟨j, rfl⟩ : ∃ j, J = i + j := ⟨J - i, by omega⟩
    simp only [depth]
    rw [orbit_add, hz, iterate_two_pow_mul]
    apply padicValNat_succ_of_even
    have : j ≠ 0 := by omega
    obtain ⟨j', rfl⟩ := Nat.exists_eq_succ_of_ne_zero this
    rw [pow_succ, ← mul_assoc]
    exact Nat.mul_mod_left _ _
  have hdepth' : ∀ s : ℕ, depth n (L + (J + s)) = depth a s := by
    intro s
    simp only [depth]
    rw [orbit_add, hz, Nat.add_comm J s, Function.iterate_add_apply]
    have := iterate_two_pow_mul a 0 J
    simp only [Nat.add_zero, pow_zero, mul_one] at this
    rw [this]
  have hg : IsGreatest (Set.range (score n L)) 0 := by
    have h0 : depth n L = 0 := by simpa using hdepth 0 (by omega)
    refine ⟨⟨0, by simp [score, h0]⟩, ?_⟩
    rintro _ ⟨u, rfl⟩
    rcases Nat.lt_or_ge u J with hu | hu
    · simp only [score]
      rw [hdepth u hu]
      push_cast
      omega
    · obtain ⟨s, rfl⟩ : ∃ s, u = J + s := ⟨u - J, by omega⟩
      simp only [score]
      rw [hdepth']
      have := hb s
      push_cast
      omega
  exact (isGreatest_envelope n L).unique hg

/-- Downward induction from the terminal depth and envelope zero. -/
theorem back_formula {n : ℕ} {W : List Bool} (hr : Realizes W n)
    (hd : depth n W.length = 0) (he : envelope n W.length = 0) :
    ∀ d : ℕ, d ≤ W.length → depth n (W.length - d) = depthBack (W.drop (W.length - d)) ∧
      envelope n (W.length - d) = envBack (W.drop (W.length - d))
  | 0, _ => by simp [depthBack, envBack, hd, he]
  | d + 1, hd1 => by
    obtain ⟨ih1, ih2⟩ := back_formula hr hd he d (by omega)
    have hlt : W.length - (d + 1) < W.length := by omega
    have ht : W.length - d = (W.length - (d + 1)) + 1 := by omega
    rw [ht] at ih1 ih2
    set t := W.length - (d + 1) with htdef
    have hpar := hr t hlt
    have hdrop : W.drop t = W[t] :: W.drop (t + 1) := List.drop_eq_getElem_cons hlt
    rw [hdrop]
    have henv := envelope_eq n t
    generalize hb : W[t] = b at hpar hdrop
    cases b
    · have hx : collatzT^[t] n % 2 = 0 := by simpa [parityVec] using hpar
      have hd0 : depth n t = 0 := padicValNat_succ_of_even hx
      refine ⟨by simp [depthBack, hd0], ?_⟩
      rw [henv, hd0, ih2]
      simp [envBack, depthBack]
    · have hx : collatzT^[t] n % 2 = 1 := by simpa [parityVec] using hpar
      have hd1' : 1 ≤ depth n t := by
        apply one_le_padicValNat_of_dvd (by omega)
        omega
      have hs := depth_succ hd1'
      have hdd : depth n t = depthBack (true :: W.drop (t + 1)) := by
        simp only [depthBack]
        omega
      refine ⟨hdd, ?_⟩
      rw [henv, hdd, ih2]
      simp only [envBack]

/-- The guarded residue: some `a` in `[1, 927]` prime to three with
`a 2^L ≡ C mod 9` and `a 2^L ≡ r mod 103`. -/
theorem exists_residue {L C r : ℕ} (hC : ¬ 3 ∣ C) :
    ∃ a : ℕ, 1 ≤ a ∧ a ≤ 927 ∧ ¬ 3 ∣ a ∧ a * 2 ^ L ≡ C [MOD 9] ∧ a * 2 ^ L ≡ r [MOD 103] := by
  obtain ⟨t, ht103, ht9⟩ := Nat.chineseRemainder (by norm_num : Nat.Coprime 103 9) r C
  have hcop : Nat.Coprime (2 ^ L) 927 := Nat.Coprime.pow_left L (by norm_num)
  obtain ⟨v, -, hv⟩ := Nat.exists_mul_mod_eq_one_of_coprime hcop (by norm_num : 1 < 927)
  have hat : (t * v % 927) * 2 ^ L ≡ t [MOD 927] := by
    calc (t * v % 927) * 2 ^ L ≡ (t * v) * 2 ^ L [MOD 927] :=
          (Nat.mod_modEq (t * v) 927).mul_right _
      _ = t * (2 ^ L * v) := by ring
      _ ≡ t * 1 [MOD 927] := by
          refine Nat.ModEq.mul_left t ?_
          rw [Nat.ModEq, hv]
      _ = t := mul_one t
  have h9 : (t * v % 927) * 2 ^ L ≡ C [MOD 9] :=
    (Nat.ModEq.of_dvd (by norm_num : 9 ∣ 927) hat).trans ht9
  have h103 : (t * v % 927) * 2 ^ L ≡ r [MOD 103] :=
    (Nat.ModEq.of_dvd (by norm_num : 103 ∣ 927) hat).trans ht103
  have h3 : ¬ 3 ∣ t * v % 927 := by
    intro h
    have h0 : ((t * v % 927) * 2 ^ L) % 3 = 0 := Nat.mod_eq_zero_of_dvd (Dvd.dvd.mul_right h _)
    have h9' : ((t * v % 927) * 2 ^ L) % 9 = C % 9 := h9
    generalize (t * v % 927) * 2 ^ L = z at h0 h9'
    omega
  refine ⟨t * v % 927, ?_, by have := Nat.mod_lt (t * v) (by norm_num : 927 > 0); omega, h3, h9, h103⟩
  rcases Nat.eq_zero_or_pos (t * v % 927) with h | h
  · exact absurd (h ▸ dvd_zero 3) h3
  · exact h

theorem claim : statement := by
  intro W hW h M
  obtain ⟨hO, hC⟩ := carry_facts W hW
  obtain ⟨a, ha1, ha2, ha3, ha9, ha103⟩ :=
    exists_residue (L := W.length) (r := 3 ^ W.count true * h.val + carry W) hC
  obtain ⟨hk, hb⟩ := bank_sound ha1 ha2 ha3
  obtain ⟨J, hJB, h51, hJ3⟩ := exists_exponent (O := W.count true) (w := a * 2 ^ W.length)
    (C := carry W) hO hC ha9 (3 ^ W.count true * (M + 1) + carry W + 14)
  have hXlt : 3 ^ W.count true * (M + 1) + carry W <
      a * 2 ^ W.length * 2 ^ J := by
    have h1 : J < 2 ^ J := Nat.lt_two_pow_self
    have h2 : 2 ^ J ≤ a * 2 ^ W.length * 2 ^ J := by
      have : 1 ≤ a * 2 ^ W.length := Nat.mul_pos ha1 (by positivity)
      nlinarith
    omega
  obtain ⟨n, hn⟩ := (Nat.modEq_iff_dvd' (by omega : carry W ≤ a * 2 ^ W.length * 2 ^ J)).1
    hJ3.symm
  have hn' : 3 ^ W.count true * n + carry W = 2 ^ W.length * (a * 2 ^ J) := by
    rw [← mul_assoc, mul_comm (2 ^ W.length) a]
    omega
  obtain ⟨hreal, hend⟩ := realizes_of_carry_eq W n (a * 2 ^ J) hn'
  have hnM : M + 1 ≤ n := by
    by_contra hc
    have : 3 ^ W.count true * n ≤ 3 ^ W.count true * M :=
      Nat.mul_le_mul_left _ (by omega)
    rw [mul_add, mul_one] at hXlt
    have hp : 0 < 3 ^ W.count true := by positivity
    omega
  have hJ103 : 2 ^ J ≡ 1 [MOD 103] := by
    obtain ⟨q, rfl⟩ := h51
    rw [pow_mul]
    have : 2 ^ 51 ≡ 1 [MOD 103] := by decide +kernel
    simpa using this.pow q
  have hmod : 3 ^ W.count true * n + carry W ≡ 3 ^ W.count true * h.val + carry W [MOD 103] := by
    rw [hn']
    calc 2 ^ W.length * (a * 2 ^ J) = a * 2 ^ W.length * 2 ^ J := by ring
      _ ≡ a * 2 ^ W.length * 1 [MOD 103] := hJ103.mul_left _
      _ = a * 2 ^ W.length := mul_one _
      _ ≡ _ [MOD 103] := ha103
  have hn103 : n ≡ h.val [MOD 103] := by
    have h1 := Nat.ModEq.add_right_cancel' (carry W) hmod
    refine Nat.ModEq.cancel_left_of_coprime ?_ h1
    have : Nat.Coprime 103 (3 ^ W.count true) := Nat.Coprime.pow_right _ (by norm_num)
    exact this
  have hdepth : depth n W.length = 0 := by
    simp only [depth]
    rw [hend]
    apply padicValNat_succ_of_even
    have : J ≠ 0 := by omega
    obtain ⟨j', rfl⟩ := Nat.exists_eq_succ_of_ne_zero this
    rw [pow_succ, ← mul_assoc]
    exact Nat.mul_mod_left _ _
  have henv : envelope n W.length = 0 := envelope_endpoint hend (by omega) hb
  refine ⟨n, by omega, by omega, ?_, hreal, a, J, ha1, ha2, ha3, hk, by omega, hend, henv, ?_⟩
  · rw [← ZMod.natCast_zmod_val h]
    exact (ZMod.natCast_eq_natCast_iff _ _ _).2 hn103
  · intro t ht
    have := (back_formula hreal hdepth henv (W.length - t) (by omega)).2
    rwa [show W.length - (W.length - t) = t by omega] at this

end Collatz.L4613
