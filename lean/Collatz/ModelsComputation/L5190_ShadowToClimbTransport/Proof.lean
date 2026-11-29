/-
Collatz/ModelsComputation/L5190_ShadowToClimbTransport/Proof.lean -- proof of
claim L5190.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The class and the cofactor: the congruence of `inClass` gives the integrality
  of `u = (1 + 2^(K-2) v) / 3^(2q)` and the `r = 2` original congruence of L5188
  modulo `3^(a+1)`; `v` and `u` are prime to `3` and `u` odd (`class_dvd`,
  `cong_u`, `v_not3`, `u_odd`).
* The constructor: for `v` large the original `n = exitN` has the exit of `u`
  (`exit_of_cong` of L5188), its boundary is `X = 2^K v - 1` and `Y` (the boundary
  of L5188), and the next `K` steps are `T^i X = 3^i 2^(K-i) v - 1` with the
  constant address `(K, v)` (`iter_climb`, `burstAddr_form`, `climb_core`,
  `climb_holds`).
* The progression: a lift of `v` by `2 * 3^(a+2q+1) k` lifts `u`, the exit and the
  original by `3 * 2^(L+3q+K+1) k` (`u_shift`, `shift_eq`).
* The certificates: along the affine progression `x + k D` the odd part is
  `o + 2 k 3^(s+1) G` with the same `3`-adic valuation `s` of `o + 1`, so the rank is
  affine in `k` (`step_rank`) and the parity and next state are those of the seed
  (`step_T`); the seed and slope inequalities `StepSpec` checked along the climb
  (`chk`, `chk_sound`) prove no descent for all `k`. The finite check of each of the
  six triples, with the least `v` computed from the inverse of `2`, is `cert`,
  decided by the kernel (`cert_1` ... `cert_6`); `least_eq` identifies the least
  `v` of the statement with the computed one.
-/
import Collatz.ModelsComputation.L5190_ShadowToClimbTransport.Statement
import Mathlib
import Collatz.ModelsComputation.L5188_InjectiveShadowBoundary.Proof

namespace Collatz.L5190

open Collatz Collatz.L5150
open Collatz.L5184 (origin companion rank)
open Collatz.L5188 (carryB Params IsExit exitN exitZ boundaryX boundaryY N0)

/-! ## The class and the cofactor `u` -/

theorem two_pow_cop (m e : ℕ) : Nat.Coprime (3 ^ m) (2 ^ e) :=
  Nat.Coprime.pow _ _ (by norm_num)

theorem class_dvd {p q K v : ℕ} (hK : 2 ≤ K) (hc : inClass p q K v) :
    3 ^ (2 * q) ∣ 1 + 2 ^ (K - 2) * v := by
  obtain ⟨j, rfl⟩ : ∃ j, K = j + 2 := ⟨K - 2, by omega⟩
  unfold inClass at hc
  have h1 := Nat.ModEq.of_dvd (pow_dvd_pow 3 (show 2 * q ≤ 44 + 7 * p + 2 * q + 1 by omega)) hc
  have h2 : (v * 2 ^ (67 + 11 * p + 3 * q + (j + 2)) + 2 ^ (67 + 11 * p + 3 * q + 2)) %
      3 ^ (2 * q) = 0 := by
    rw [h1]; simp [Nat.mul_mod_right]
  have h3 := Nat.dvd_of_mod_eq_zero h2
  have e : v * 2 ^ (67 + 11 * p + 3 * q + (j + 2)) + 2 ^ (67 + 11 * p + 3 * q + 2) =
      (1 + 2 ^ j * v) * 2 ^ (67 + 11 * p + 3 * q + 2) := by ring
  rw [e] at h3
  have := Nat.Coprime.dvd_of_dvd_mul_right (two_pow_cop (2 * q) (67 + 11 * p + 3 * q + 2)) h3
  simpa using this

theorem u_spec {p q K v : ℕ} (hK : 2 ≤ K) (hc : inClass p q K v) :
    3 ^ (2 * q) * uOf q K v = 1 + 2 ^ (K - 2) * v :=
  Nat.mul_div_cancel' (class_dvd hK hc)

theorem cong_u {p q K v : ℕ} (hK : 2 ≤ K) (hc : inClass p q K v) :
    Nat.ModEq (3 ^ (44 + 7 * p + 1)) (uOf q K v * 2 ^ (67 + 11 * p + 3 * q + 2))
      (carryB p + 5 * 2 ^ (67 + 11 * p)) := by
  obtain ⟨j, rfl⟩ : ∃ j, K = j + 2 := ⟨K - 2, by omega⟩
  have hu := u_spec hK hc
  simp only [Nat.add_sub_cancel] at hu
  unfold inClass at hc
  have e1 : 3 ^ (2 * q) * (uOf q (j + 2) v * 2 ^ (67 + 11 * p + 3 * q + 2)) =
      v * 2 ^ (67 + 11 * p + 3 * q + (j + 2)) + 2 ^ (67 + 11 * p + 3 * q + 2) := by
    calc 3 ^ (2 * q) * (uOf q (j + 2) v * 2 ^ (67 + 11 * p + 3 * q + 2))
        = (3 ^ (2 * q) * uOf q (j + 2) v) * 2 ^ (67 + 11 * p + 3 * q + 2) := by ring
      _ = (1 + 2 ^ j * v) * 2 ^ (67 + 11 * p + 3 * q + 2) := by rw [hu]
      _ = _ := by ring
  rw [← e1] at hc
  have e2 : 3 ^ (44 + 7 * p + 2 * q + 1) = 3 ^ (2 * q) * 3 ^ (44 + 7 * p + 1) := by ring
  rw [e2] at hc
  have hc' := Nat.ModEq.mul_left_cancel' (by positivity) hc
  rw [add_comm (5 * 2 ^ (67 + 11 * p)) (carryB p)] at hc'
  exact hc'

theorem v_not3 {p q K v : ℕ} (hq : 1 ≤ q) (hc : inClass p q K v) : ¬ 3 ∣ v := by
  intro h3
  unfold inClass at hc
  have h1 := Nat.ModEq.of_dvd (pow_dvd_pow 3 (show 1 ≤ 44 + 7 * p + 2 * q + 1 by omega)) hc
  have h3a : 3 ∣ 3 ^ (2 * q) := dvd_pow_self 3 (by omega)
  have h2 : (v * 2 ^ (67 + 11 * p + 3 * q + K) + 2 ^ (67 + 11 * p + 3 * q + 2)) % 3 = 0 := by
    rw [pow_one] at h1
    rw [h1]
    exact Nat.mod_eq_zero_of_dvd (Dvd.dvd.mul_right h3a _)
  have h4 : 3 ∣ v * 2 ^ (67 + 11 * p + 3 * q + K) + 2 ^ (67 + 11 * p + 3 * q + 2) :=
    Nat.dvd_of_mod_eq_zero h2
  have h5 : 3 ∣ 2 ^ (67 + 11 * p + 3 * q + 2) :=
    (Nat.dvd_add_right (Dvd.dvd.mul_right h3 _)).1 h4
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h5
  omega

theorem u_odd {q K v : ℕ} (hK : 3 ≤ K) (hc : ∃ p, inClass p q K v) :
    uOf q K v % 2 = 1 := by
  obtain ⟨p, hc⟩ := hc
  have hu := u_spec (show 2 ≤ K by omega) hc
  obtain ⟨j, rfl⟩ : ∃ j, K = j + 3 := ⟨K - 3, by omega⟩
  have h2 : 2 ∣ 2 ^ (j + 3 - 2) * v := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _
  have h3 : 3 ^ (2 * q) % 2 = 1 := by rw [Nat.pow_mod]; norm_num
  rcases Nat.mod_two_eq_zero_or_one (uOf q (j + 3) v) with h | h
  · have : 2 ∣ 3 ^ (2 * q) * uOf q (j + 3) v := Dvd.dvd.mul_left (Nat.dvd_of_mod_eq_zero h) _
    omega
  · exact h

/-! ## The boundary and the climb -/

theorem burstAddr_form (k s w : ℕ) (hw : w % 2 = 1) (hw3 : ¬ 3 ∣ w) :
    burstAddr (2 ^ k * 3 ^ s * w - 1) = (k + s, w) := by
  have hpos : 0 < 2 ^ k * 3 ^ s * w := by
    have : 0 < w := by omega
    positivity
  have e : 2 ^ k * 3 ^ s * w - 1 + 1 = 2 ^ k * 3 ^ s * w := by omega
  have h2 : padicValNat 2 (2 ^ k * 3 ^ s * w) = k := by
    rw [mul_assoc]
    apply Collatz.L5188.val2_mul
    have h3 : 3 ^ s % 2 = 1 := by rw [Nat.pow_mod]; norm_num
    rw [Nat.mul_mod, h3, hw]
  have h3 : padicValNat 3 (2 ^ k * 3 ^ s * w) = s := by
    rw [show 2 ^ k * 3 ^ s * w = 3 ^ s * (2 ^ k * w) by ring]
    apply Collatz.L5188.val3_mul
    intro h
    rcases (Nat.Prime.dvd_mul Nat.prime_three).1 h with h | h
    · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
      omega
    · exact hw3 h
  unfold burstAddr
  rw [e, h2, h3]
  refine Prod.ext rfl ?_
  show 2 ^ k * 3 ^ s * w / (2 ^ k * 3 ^ s) = w
  exact Nat.mul_div_cancel_left _ (by positivity)

theorem iter_climb (K v : ℕ) (hv : 0 < v) : ∀ i : ℕ, i ≤ K →
    collatzT^[i] (2 ^ K * v - 1) = 3 ^ i * 2 ^ (K - i) * v - 1 := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    rw [Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨e, he⟩ : ∃ e, K - i = e + 1 := ⟨K - i - 1, by omega⟩
    have he' : K - (i + 1) = e := by omega
    rw [he', he]
    have hm : 0 < 3 ^ i * 2 ^ e * v := by positivity
    have e1 : 3 ^ i * 2 ^ (e + 1) * v = 2 * (3 ^ i * 2 ^ e * v) := by ring
    have e2 : 3 ^ (i + 1) * 2 ^ e * v = 3 * (3 ^ i * 2 ^ e * v) := by ring
    rw [e1, e2]
    generalize 3 ^ i * 2 ^ e * v = m at hm ⊢
    unfold collatzT
    have : (2 * m - 1) % 2 = 1 := by omega
    simp only [this, one_ne_zero, ite_false]
    omega

theorem odd_climb (K v : ℕ) (hv : 0 < v) (i : ℕ) (hi : i < K) :
    (3 ^ i * 2 ^ (K - i) * v - 1) % 2 = 1 := by
  obtain ⟨e, he⟩ : ∃ e, K - i = e + 1 := ⟨K - i - 1, by omega⟩
  rw [he]
  have hm : 0 < 3 ^ i * 2 ^ e * v := by positivity
  have e1 : 3 ^ i * 2 ^ (e + 1) * v = 2 * (3 ^ i * 2 ^ e * v) := by ring
  rw [e1]
  generalize 3 ^ i * 2 ^ e * v = m at hm ⊢
  omega

theorem climb_core {p q K v : ℕ} (hp : 1 ≤ p) (hq : 1 ≤ q) (hK : 4 ≤ K) (hv : v % 2 = 1)
    (hc : inClass p q K v) (hN : N0 ≤ exitN p q 2 (uOf q K v)) :
    3 ^ (2 * q) ∣ 1 + 2 ^ (K - 2) * v ∧ ¬ 3 ∣ v ∧
      0 < uOf q K v ∧ uOf q K v % 2 = 1 ∧ ¬ 3 ∣ uOf q K v ∧
      ∃ n : ℕ, 0 < n ∧ IsExit p q 2 (uOf q K v) n ∧ n = exitN p q 2 (uOf q K v) ∧
        collatzT^[67 + 11 * p + 3 * q] n = 2 ^ K * v - 1 ∧
        collatzT^[67 + 11 * p - 2 + 2 * q] (companion n) =
          2 ^ (q + 2) * 3 ^ q * uOf q K v + 1 ∧
        IsPosOdd3Unit (2 ^ K * v - 1) ∧ IsPosOdd3Unit (2 ^ (q + 2) * 3 ^ q * uOf q K v + 1) ∧
        climbSteps p q K v n := by
  have hv0 : 0 < v := by omega
  have hu := u_spec (show 2 ≤ K by omega) hc
  have hupos : 0 < uOf q K v := by
    rcases Nat.eq_zero_or_pos (uOf q K v) with h | h
    · rw [h] at hu
      have : 0 < 2 ^ (K - 2) * v := by positivity
      omega
    · exact h
  have huodd := u_odd (show 3 ≤ K by omega) ⟨p, hc⟩
  have hP : Params p q 2 (uOf q K v) := ⟨hp, hq, Or.inr (Or.inl rfl), hupos, huodd⟩
  have hE := Collatz.L5188.exit_of_cong hP (cong_u (show 2 ≤ K by omega) hc) hN
  have hn0 : 0 < exitN p q 2 (uOf q K v) := lt_of_lt_of_le (by unfold N0; norm_num) hN
  obtain ⟨-, -, -, -, hXe, hYe, -, -⟩ := Collatz.L5188.boundary_holds p q 2 _ _ hP hE
  have hX : collatzT^[67 + 11 * p + 3 * q] (exitN p q 2 (uOf q K v)) = 2 ^ K * v - 1 := by
    rw [hXe]
    unfold Collatz.L5188.boundaryX
    obtain ⟨j, rfl⟩ : ∃ j, K = j + 2 := ⟨K - 2, by omega⟩
    simp only [Nat.add_sub_cancel] at hu
    have e : 2 ^ 2 * 3 ^ (2 * q) * uOf q (j + 2) v = 4 * (1 + 2 ^ j * v) := by
      rw [← hu]; ring
    have e2 : 2 ^ (j + 2) * v = 4 * (2 ^ j * v) := by ring
    rw [e, e2]
    omega
  have hXadd := Collatz.L5188.boundaryX_add q 2 (uOf q K v) hq (by omega) hupos
  have h3q : 3 ∣ 3 ^ (2 * q) := dvd_pow_self 3 (by omega)
  have hXpos : 0 < 2 ^ K * v - 1 := by
    have : 16 ≤ 2 ^ K := by
      calc 16 = 2 ^ 4 := by norm_num
        _ ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) hK
    have : 2 ^ K ≤ 2 ^ K * v := Nat.le_mul_of_pos_right _ hv0
    omega
  have hXodd : (2 ^ K * v - 1) % 2 = 1 := by
    have : 2 ∣ 2 ^ K * v := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _
    omega
  have hX3 : ¬ 3 ∣ 2 ^ K * v - 1 := by
    rw [← hX, hXe]
    have : 3 ∣ 2 ^ 2 * 3 ^ (2 * q) * uOf q K v :=
      Dvd.dvd.mul_right (Dvd.dvd.mul_left h3q _) _
    omega
  have hYodd : (2 ^ (q + 2) * 3 ^ q * uOf q K v + 1) % 2 = 1 := by
    have : 2 ∣ 2 ^ (q + 2) * 3 ^ q * uOf q K v :=
      Dvd.dvd.mul_right (Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _) _
    omega
  have hY3 : ¬ 3 ∣ 2 ^ (q + 2) * 3 ^ q * uOf q K v + 1 := by
    have : 3 ∣ 2 ^ (q + 2) * 3 ^ q * uOf q K v :=
      Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) _) _
    omega
  refine ⟨class_dvd (by omega) hc, v_not3 hq hc, hupos, huodd, Collatz.L5188.u_not3 hP hE,
    exitN p q 2 (uOf q K v), hn0, hE, rfl, hX, ?_, ⟨hXpos, hXodd, hX3⟩,
    ⟨by omega, hYodd, hY3⟩, ?_, ?_, ?_⟩
  · rw [hYe]; rfl
  · intro i hi
    rw [add_comm (67 + 11 * p + 3 * q) i, Function.iterate_add_apply, hX]
    exact iter_climb K v hv0 i hi
  · intro i hi
    rw [add_comm (67 + 11 * p + 3 * q) i, Function.iterate_add_apply, hX,
      iter_climb K v hv0 i hi.le]
    refine ⟨odd_climb K v hv0 i hi, ?_⟩
    have hv3 := v_not3 hq hc
    have h1 := burstAddr_form (K - i) i v hv hv3
    have h2 := burstAddr_form K 0 v hv hv3
    rw [show 3 ^ i * 2 ^ (K - i) * v = 2 ^ (K - i) * 3 ^ i * v by ring, h1]
    rw [show 2 ^ K * v = 2 ^ K * 3 ^ 0 * v by ring, h2]
    simp; omega
  · rw [add_comm (67 + 11 * p + 3 * q) K, Function.iterate_add_apply, hX,
      iter_climb K v hv0 K le_rfl]
    simp only [Nat.sub_self, pow_zero, mul_one]
    have h3 : 3 ^ K % 2 = 1 := by rw [Nat.pow_mod]; norm_num
    have h1 : (3 ^ K * v) % 2 = 1 := by rw [Nat.mul_mod, h3, hv]
    have : 0 < 3 ^ K * v := by positivity
    omega

theorem exitN_ge (p q u : ℕ) (hq : 1 ≤ q) (hu : 3 ^ (44 + 7 * p) * N0 + carryB p ≤ u) :
    N0 ≤ exitN p q 2 u := by
  have hN0 : 0 < N0 := by unfold N0; norm_num
  have hupos : 0 < u := by
    have : 0 < 3 ^ (44 + 7 * p) * N0 := by positivity
    omega
  have hz5 := Collatz.L5188.exitZ_add q 2 u hq (by norm_num) hupos
  have h32 : 32 ≤ 2 ^ (3 * q + 2) := by
    calc 32 = 2 ^ 5 := by norm_num
      _ ≤ 2 ^ (3 * q + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have h1 : 32 * u ≤ 2 ^ (3 * q + 2) * u := Nat.mul_le_mul_right _ h32
  have hzu : u ≤ exitZ q 2 u := by omega
  have h2 : exitZ q 2 u ≤ 2 ^ (67 + 11 * p) * exitZ q 2 u :=
    Nat.le_mul_of_pos_left _ (by positivity)
  unfold exitN
  rw [Nat.le_div_iff_mul_le (by positivity)]
  rw [mul_comm]
  omega

theorem exists_class (p q K N : ℕ) : ∃ v : ℕ, N ≤ v ∧ v % 2 = 1 ∧ inClass p q K v := by
  set M := 3 ^ (44 + 7 * p + 2 * q + 1) with hM
  have hMpos : 0 < M := by positivity
  have hModd : M % 2 = 1 := by rw [hM, Nat.pow_mod]; norm_num
  have hcop : Nat.Coprime (2 ^ (67 + 11 * p + 3 * q + K)) M :=
    (two_pow_cop _ _).symm
  set c := 2 ^ (67 + 11 * p + 3 * q + K) with hcdef
  set e := 2 ^ (67 + 11 * p + 3 * q + 2) with he
  set d := 3 ^ (2 * q) * (5 * 2 ^ (67 + 11 * p) + carryB p) with hd
  obtain ⟨m, -, hm⟩ := Nat.exists_mul_mod_eq_of_coprime (d + (M - e % M)) hcop hMpos.ne'
  have hsol : ∀ j : ℕ, inClass p q K (m + M * j) := by
    intro j
    unfold inClass
    rw [← hM, ← hcdef, ← he, ← hd]
    unfold Nat.ModEq
    have e1 : (m + M * j) * c + e = (c * m + e) + M * (j * c) := by ring
    rw [e1, Nat.add_mul_mod_self_left, Nat.add_mod, hm, ← Nat.add_mod]
    have h1 := Nat.mod_add_div e M
    have h2 : e % M < M := Nat.mod_lt _ hMpos
    have e2 : d + (M - e % M) + e = d + M * (1 + e / M) := by
      have : M * (1 + e / M) = M + M * (e / M) := by ring
      omega
    rw [e2, Nat.add_mul_mod_self_left]
  by_cases hb : (m + M * N) % 2 = 1
  · refine ⟨m + M * N, ?_, hb, hsol N⟩
    have : N ≤ M * N := Nat.le_mul_of_pos_left _ hMpos
    omega
  · refine ⟨m + M * (N + 1), ?_, ?_, hsol (N + 1)⟩
    · have : N + 1 ≤ M * (N + 1) := Nat.le_mul_of_pos_left _ hMpos
      omega
    · have e3 : m + M * (N + 1) = (m + M * N) + M := by ring
      omega

theorem climb_holds : climb := by
  intro p q K hp hq hK
  refine ⟨3 ^ (2 * q) * (3 ^ (44 + 7 * p) * N0 + carryB p), ?_, ?_⟩
  · exact exists_class p q K _
  · intro v hNv hv hc
    have hu := u_spec (show 2 ≤ K by omega) hc
    have hU : 3 ^ (44 + 7 * p) * N0 + carryB p ≤ uOf q K v := by
      apply Nat.le_of_mul_le_mul_left _ (show 0 < 3 ^ (2 * q) by positivity)
      rw [hu]
      have : v ≤ 2 ^ (K - 2) * v := Nat.le_mul_of_pos_left _ (by positivity)
      omega
    exact climb_core hp hq hK hv hc (exitN_ge p q _ hq hU)

/-! ## The seed and slope certificate along an affine progression -/

/-- The valuation of `x` at the prime-like base `b`, by `fuel` trial divisions. -/
def val (b : ℕ) : ℕ → ℕ → ℕ
  | 0, _ => 0
  | f + 1, x => if x % b = 0 then val b f (x / b) + 1 else 0

/-- The seed and slope inequalities at the state `x` with increment `D` per unit lift:
`x = 2^d o` with `o` odd, `o + 1 = 3^s w` with `3 ∤ w`, the increment has `2`-adic
valuation above `d` and `3`-adic valuation above `s`, the seed rank `2^s w` is at least
`n0 + 1`, and the slope `(2/3)^s D / 2^d` is at least `P`. -/
def StepSpec (n0 P x D d s : ℕ) : Prop :=
  x = 2 ^ d * (x / 2 ^ d) ∧ (x / 2 ^ d) % 2 = 1 ∧ (x / 2 ^ d + 1) % 3 ^ s = 0 ∧
    (x / 2 ^ d + 1) % 3 ^ (s + 1) ≠ 0 ∧ D % 2 ^ (d + 1) = 0 ∧ D % 3 ^ (s + 1) = 0 ∧
    3 ^ s * (n0 + 1) ≤ 2 ^ s * (x / 2 ^ d + 1) ∧ 3 ^ s * (P * 2 ^ d) ≤ 2 ^ s * D

instance stepSpecDecidable (n0 P x D d s : ℕ) : Decidable (StepSpec n0 P x D d s) := by
  unfold StepSpec; infer_instance

/-- The checker of one state. -/
def stepOK (n0 P x D : ℕ) : Bool :=
  decide (StepSpec n0 P x D (val 2 2000 x) (val 3 2000 (x / 2 ^ val 2 2000 x + 1)))

/-- The increment of the next state. -/
def nextD (x D : ℕ) : ℕ :=
  if x % 2 = 1 then 3 * D / 2 else D / 2

/-- The checker along `m + 1` states. -/
def chk (n0 P : ℕ) : ℕ → ℕ → ℕ → Bool
  | 0, x, D => stepOK n0 P x D
  | m + 1, x, D => stepOK n0 P x D && chk n0 P m (collatzT x) (nextD x D)

theorem step_T {x D : ℕ} (hD : 2 ∣ D) (k : ℕ) :
    (x + k * D) % 2 = x % 2 ∧ collatzT (x + k * D) = collatzT x + k * nextD x D := by
  obtain ⟨D2, rfl⟩ := hD
  have e : k * (2 * D2) = 2 * (k * D2) := by ring
  rw [e]
  obtain ⟨m, hm⟩ : ∃ m, m = k * D2 := ⟨_, rfl⟩
  rw [← hm]
  refine ⟨by omega, ?_⟩
  have hn : nextD x (2 * D2) = if x % 2 = 1 then 3 * D2 else D2 := by
    unfold nextD; split_ifs <;> omega
  rw [hn]
  have h2 : k * (3 * D2) = 3 * m := by rw [hm]; ring
  unfold collatzT
  split_ifs <;> omega

theorem step_dvd {n0 P x D d s : ℕ} (h : StepSpec n0 P x D d s) : 2 ∣ D := by
  obtain ⟨-, -, -, -, h5, -⟩ := h
  have h1 : 2 ∣ 2 ^ (d + 1) := dvd_pow_self 2 (by omega)
  exact dvd_trans h1 (Nat.dvd_of_mod_eq_zero h5)

theorem step_rank {n0 P x D d s : ℕ} (h : StepSpec n0 P x D d s) (k : ℕ) :
    n0 + 1 + k * P ≤ rank (oddPart (x + k * D)) := by
  obtain ⟨hx, ho, hs1, hs2, hD2, hD3, hc1, hc2⟩ := h
  obtain ⟨o, ho'⟩ : ∃ o, o = x / 2 ^ d := ⟨_, rfl⟩
  rw [← ho'] at hx ho hs1 hs2 hc1
  -- the factorizations
  obtain ⟨F, hF⟩ := Nat.dvd_of_mod_eq_zero hD2
  have h3F : 3 ^ (s + 1) ∣ F := by
    have : 3 ^ (s + 1) ∣ 2 ^ (d + 1) * F := hF ▸ Nat.dvd_of_mod_eq_zero hD3
    exact Nat.Coprime.dvd_of_dvd_mul_left (two_pow_cop (s + 1) (d + 1)) this
  obtain ⟨G, hG⟩ := h3F
  obtain ⟨w, hw⟩ := Nat.dvd_of_mod_eq_zero hs1
  have hw3 : ¬ 3 ∣ w := by
    intro h3
    obtain ⟨w', rfl⟩ := h3
    apply hs2
    apply Nat.mod_eq_zero_of_dvd
    rw [hw]
    exact ⟨w', by ring⟩
  -- the lifted state
  have hDe : D = 2 ^ (d + 1) * (3 ^ (s + 1) * G) := by rw [hF, hG]
  have hx' : x + k * D = 2 ^ d * (o + 2 * k * (3 ^ (s + 1) * G)) := by
    rw [hDe]; nth_rewrite 1 [hx]; ring
  set o' := o + 2 * k * (3 ^ (s + 1) * G) with ho'def
  have ho'odd : o' % 2 = 1 := by
    have e : 2 * k * (3 ^ (s + 1) * G) = 2 * (k * (3 ^ (s + 1) * G)) := by ring
    rw [ho'def, e]; omega
  have hodd : oddPart (x + k * D) = o' := by
    unfold oddPart
    rw [hx', Collatz.L5188.val2_mul _ _ ho'odd]
    exact Nat.mul_div_cancel_left _ (by positivity)
  rw [hodd]
  have hos : o' + 1 = 3 ^ s * (w + 6 * k * G) := by
    rw [ho'def]
    have : o + 1 = 3 ^ s * w := hw
    calc o + 2 * k * (3 ^ (s + 1) * G) + 1 = (o + 1) + 2 * k * (3 ^ (s + 1) * G) := by ring
      _ = 3 ^ s * w + 2 * k * (3 ^ (s + 1) * G) := by rw [this]
      _ = _ := by ring
  have hw3' : ¬ 3 ∣ w + 6 * k * G := by
    intro h3
    apply hw3
    have : 3 ∣ 6 * k * G := ⟨2 * k * G, by ring⟩
    exact (Nat.dvd_add_left this).1 h3
  have hv3 : padicValNat 3 (o' + 1) = s := by
    rw [hos]; exact Collatz.L5188.val3_mul _ _ hw3'
  have hrm := Collatz.L5188.rank_mul o'
  rw [hv3, hos] at hrm
  have hrank : rank o' = 2 ^ s * (w + 6 * k * G) := by
    have h3s : 0 < 3 ^ s := by positivity
    apply Nat.eq_of_mul_eq_mul_right h3s
    rw [hrm]; ring
  rw [hrank]
  -- the seed and slope inequalities
  have hseed : n0 + 1 ≤ 2 ^ s * w := by
    have : 3 ^ s * (n0 + 1) ≤ 3 ^ s * (2 ^ s * w) := by
      calc 3 ^ s * (n0 + 1) ≤ 2 ^ s * (o + 1) := hc1
        _ = 3 ^ s * (2 ^ s * w) := by rw [hw]; ring
    exact Nat.le_of_mul_le_mul_left this (by positivity)
  have hslope : P ≤ 6 * 2 ^ s * G := by
    have : (3 ^ s * 2 ^ d) * P ≤ (3 ^ s * 2 ^ d) * (6 * 2 ^ s * G) := by
      calc (3 ^ s * 2 ^ d) * P = 3 ^ s * (P * 2 ^ d) := by ring
        _ ≤ 2 ^ s * D := hc2
        _ = (3 ^ s * 2 ^ d) * (6 * 2 ^ s * G) := by rw [hDe]; ring
    exact Nat.le_of_mul_le_mul_left this (by positivity)
  have : k * P ≤ k * (6 * 2 ^ s * G) := Nat.mul_le_mul_left _ hslope
  calc n0 + 1 + k * P ≤ 2 ^ s * w + k * (6 * 2 ^ s * G) := by omega
    _ = 2 ^ s * (w + 6 * k * G) := by ring

theorem stepOK_sound {n0 P x D : ℕ} (h : stepOK n0 P x D = true) :
    2 ∣ D ∧ ∀ k : ℕ, n0 + 1 + k * P ≤ rank (oddPart (x + k * D)) := by
  have h' := of_decide_eq_true h
  exact ⟨step_dvd h', step_rank h'⟩

theorem chk_sound (n0 P : ℕ) : ∀ (m x D : ℕ), chk n0 P m x D = true →
    ∀ k t : ℕ, t ≤ m → n0 + 1 + k * P ≤ rank (oddPart (collatzT^[t] (x + k * D))) := by
  intro m
  induction m with
  | zero =>
    intro x D h k t ht
    obtain rfl : t = 0 := by omega
    exact (stepOK_sound h).2 k
  | succ m ih =>
    intro x D h k t ht
    simp only [chk, Bool.and_eq_true] at h
    obtain ⟨hs, hr⟩ := h
    cases t with
    | zero => exact (stepOK_sound hs).2 k
    | succ t =>
      rw [Function.iterate_succ_apply, (step_T (stepOK_sound hs).1 k).2]
      exact ih _ _ hr k t (by omega)

/-! ## The six certificates -/

instance inClassDecidable (p q K v : ℕ) : Decidable (inClass p q K v) := by
  unfold inClass; infer_instance

/-- The least positive odd element of the class, computed from the inverse
`(M + 1) / 2` of `2` modulo `M = 3^(a+2q+1)`. -/
def vC (p q K : ℕ) : ℕ :=
  let M := 3 ^ (44 + 7 * p + 2 * q + 1)
  let r := ((3 ^ (2 * q) * (5 * 2 ^ (67 + 11 * p) + carryB p) - 2 ^ (67 + 11 * p + 3 * q + 2)) *
    ((M + 1) / 2) ^ (67 + 11 * p + 3 * q + K)) % M
  if r % 2 = 1 then r else r + M

/-- The whole check of one triple. -/
def cert (p q K : ℕ) : Bool :=
  decide (inClass p q K (vC p q K)) && decide (0 < vC p q K) &&
    decide (vC p q K % 2 = 1) && decide (vC p q K < 2 * 3 ^ (44 + 7 * p + 2 * q + 1)) &&
    decide (N0 ≤ exitN p q 2 (uOf q K (vC p q K))) &&
    chk (exitN p q 2 (uOf q K (vC p q K))) (3 * 2 ^ (67 + 11 * p + 3 * q + K + 1))
      (67 + 11 * p + 3 * q + K - 1) (exitN p q 2 (uOf q K (vC p q K)))
      (3 * 2 ^ (67 + 11 * p + 3 * q + K + 1))

theorem cert_1 : cert 1 1 4 = true := by decide +kernel

theorem cert_2 : cert 1 8 40 = true := by decide +kernel

theorem cert_3 : cert 1 40 80 = true := by decide +kernel

theorem cert_4 : cert 14 1 15 = true := by decide +kernel

theorem cert_5 : cert 14 20 40 = true := by decide +kernel

theorem cert_6 : cert 14 100 80 = true := by decide +kernel

theorem exitN_mono (p q r : ℕ) {u u' : ℕ} (h : u ≤ u') : exitN p q r u ≤ exitN p q r u' := by
  unfold exitN exitZ
  apply Nat.div_le_div_right
  apply Nat.sub_le_sub_right
  apply Nat.mul_le_mul_left
  apply Nat.sub_le_sub_right
  exact Nat.mul_le_mul_left _ h

theorem class_unique {p q K v w : ℕ} (hv : inClass p q K v) (hw : inClass p q K w) :
    Nat.ModEq (3 ^ (44 + 7 * p + 2 * q + 1)) v w := by
  unfold inClass at hv hw
  have h1 := hv.trans hw.symm
  have h2 := Nat.ModEq.add_right_cancel' _ h1
  exact Nat.ModEq.cancel_right_of_coprime (by
    have := (two_pow_cop (44 + 7 * p + 2 * q + 1) (67 + 11 * p + 3 * q + K))
    exact this) h2

theorem least_eq {p q K v₀ : ℕ} (hv : leastV p q K v₀)
    (h1 : inClass p q K (vC p q K)) (h2 : 0 < vC p q K) (h3 : vC p q K % 2 = 1)
    (h4 : vC p q K < 2 * 3 ^ (44 + 7 * p + 2 * q + 1)) : v₀ = vC p q K := by
  have hle : v₀ ≤ vC p q K := hv.2 ⟨h2, h3, h1⟩
  obtain ⟨hv0, hv1, hv2⟩ := hv.1
  have hM := class_unique hv2 h1
  have hpar : Nat.ModEq 2 v₀ (vC p q K) := by
    unfold Nat.ModEq; rw [hv1, h3]
  have hcop : Nat.Coprime 2 (3 ^ (44 + 7 * p + 2 * q + 1)) :=
    Nat.Coprime.pow_right _ (by norm_num)
  have h2M := (Nat.modEq_and_modEq_iff_modEq_mul hcop).1 ⟨hpar, hM⟩
  unfold Nat.ModEq at h2M
  rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt h4] at h2M
  exact h2M

theorem class_lift {p q K v : ℕ} (hc : inClass p q K v) (k : ℕ) :
    inClass p q K (v + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k) := by
  unfold inClass at *
  have e : (v + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k) * 2 ^ (67 + 11 * p + 3 * q + K) +
      2 ^ (67 + 11 * p + 3 * q + 2) =
      (v * 2 ^ (67 + 11 * p + 3 * q + K) + 2 ^ (67 + 11 * p + 3 * q + 2)) +
        3 ^ (44 + 7 * p + 2 * q + 1) * (2 * k * 2 ^ (67 + 11 * p + 3 * q + K)) := by ring
  rw [e]
  exact (Nat.add_mul_mod_self_left _ _ _).trans hc

theorem u_shift {p q K v : ℕ} (hK : 2 ≤ K) (hc : inClass p q K v) (k : ℕ) :
    uOf q K (v + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k) =
      uOf q K v + 2 ^ (K - 1) * 3 ^ (44 + 7 * p + 1) * k := by
  have h1 := u_spec hK (class_lift hc k)
  have h0 := u_spec hK hc
  obtain ⟨j, rfl⟩ : ∃ j, K = j + 2 := ⟨K - 2, by omega⟩
  simp only [Nat.add_sub_cancel, show j + 2 - 1 = j + 1 from rfl] at h1 h0 ⊢
  apply Nat.eq_of_mul_eq_mul_left (show 0 < 3 ^ (2 * q) by positivity)
  rw [h1]
  have e : 3 ^ (2 * q) * (uOf q (j + 2) v + 2 ^ (j + 1) * 3 ^ (44 + 7 * p + 1) * k) =
      3 ^ (2 * q) * uOf q (j + 2) v + 2 ^ (j + 1) * 3 ^ (2 * q + (44 + 7 * p + 1)) * k := by
    ring
  rw [e, h0]
  have e2 : 3 ^ (44 + 7 * p + 2 * q + 1) = 3 ^ (2 * q + (44 + 7 * p + 1)) := by
    congr 1; omega
  rw [e2]
  ring

theorem params_class {p q K v : ℕ} (hp : 1 ≤ p) (hq : 1 ≤ q) (hK : 4 ≤ K)
    (hc : inClass p q K v) : Params p q 2 (uOf q K v) := by
  have hu := u_spec (show 2 ≤ K by omega) hc
  have hupos : 0 < uOf q K v := by
    rcases Nat.eq_zero_or_pos (uOf q K v) with h | h
    · rw [h] at hu
      omega
    · exact h
  exact ⟨hp, hq, Or.inr (Or.inl rfl), hupos, u_odd (show 3 ≤ K by omega) ⟨p, hc⟩⟩

theorem shift_eq (A Z Q W B nk n0 zk z0 uk u0 k : ℕ)
    (h1 : Z * zk = A * nk + B) (h0 : Z * z0 = A * n0 + B)
    (hzk : zk + 5 = Q * uk) (hz0 : z0 + 5 = Q * u0) (hu : uk = u0 + W * (3 * A) * k)
    (hA : 0 < A) : nk = n0 + k * (3 * (Z * Q * W)) := by
  apply Nat.eq_of_mul_eq_mul_left hA
  zify at *
  linear_combination (-1 : ℤ) * h1 + h0 + (Z : ℤ) * hzk - (Z : ℤ) * hz0 + (Z : ℤ) * Q * hu

theorem cert_sound {p q K : ℕ} (hp : 1 ≤ p) (hq : 1 ≤ q) (hK : 4 ≤ K)
    (h : cert p q K = true) (v₀ : ℕ) (hv : leastV p q K v₀) (k : ℕ) :
    IsExit p q 2 (uOf q K (v₀ + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k))
        (exitN p q 2 (uOf q K (v₀ + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k))) ∧
      ∀ t : ℕ, t ≤ 67 + 11 * p + 3 * q + K - 1 →
        rank (exitN p q 2 (uOf q K (v₀ + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k))) ≤
          rank (oddPart (collatzT^[t]
            (exitN p q 2 (uOf q K (v₀ + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k))))) := by
  simp only [cert, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, hchk⟩ := h
  have hv0 := least_eq hv h1 h2 h3 h4
  subst hv0
  set v := vC p q K with hvdef
  set n0 := exitN p q 2 (uOf q K v) with hn0
  have hK2 : 2 ≤ K := by omega
  have hcl := class_lift h1 k
  have hodd : (v + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k) % 2 = 1 := by
    have : 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k = 2 * (3 ^ (44 + 7 * p + 2 * q + 1) * k) := by
      ring
    omega
  have hP0 := params_class hp hq hK h1
  have hPk := params_class hp hq hK hcl
  have hush := u_shift hK2 h1 k
  have hmono : exitN p q 2 (uOf q K v) ≤
      exitN p q 2 (uOf q K (v + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k)) :=
    exitN_mono p q 2 (by rw [hush]; omega)
  have hE0 := Collatz.L5188.exit_of_cong hP0 (cong_u hK2 h1) h5
  have hEk := Collatz.L5188.exit_of_cong hPk (cong_u hK2 hcl) (le_trans h5 hmono)
  refine ⟨hEk, ?_⟩
  -- the original of the lift
  have hw0 := Collatz.L5188.wordEq hP0 hE0
  have hwk := Collatz.L5188.wordEq hPk hEk
  have hz0 := Collatz.L5188.exitZ_add q 2 (uOf q K v) hq (by norm_num) hP0.2.2.2.1
  have hzk := Collatz.L5188.exitZ_add q 2 _ hq (by norm_num) hPk.2.2.2.1
  have hshift := shift_eq (3 ^ (44 + 7 * p)) (2 ^ (67 + 11 * p)) (2 ^ (3 * q + 2))
    (2 ^ (K - 1)) (carryB p) _ n0 _ _ _ _ k hwk hw0 hzk hz0 (by
      rw [hush]
      congr 2
      rw [pow_succ]; ring) (by positivity)
  have hpow : 2 ^ (67 + 11 * p) * 2 ^ (3 * q + 2) * 2 ^ (K - 1) =
      2 ^ (67 + 11 * p + 3 * q + K + 1) := by
    rw [← pow_add, ← pow_add]; congr 1; omega
  rw [hpow] at hshift
  intro t ht
  obtain ⟨l, hl, -⟩ := hEk
  rw [hl, (Collatz.L5184.family_holds l).1, ← hl, hshift]
  have := chk_sound _ _ _ _ _ hchk k t ht
  omega

theorem certified_holds : certified := by
  intro p q K hmem v₀ hv k
  simp only [sixTriples, List.mem_cons, Prod.mk.injEq, List.not_mem_nil, or_false] at hmem
  rcases hmem with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ |
    ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩
  · exact cert_sound (by norm_num) (by norm_num) (by norm_num) cert_1 v₀ hv k
  · exact cert_sound (by norm_num) (by norm_num) (by norm_num) cert_2 v₀ hv k
  · exact cert_sound (by norm_num) (by norm_num) (by norm_num) cert_3 v₀ hv k
  · exact cert_sound (by norm_num) (by norm_num) (by norm_num) cert_4 v₀ hv k
  · exact cert_sound (by norm_num) (by norm_num) (by norm_num) cert_5 v₀ hv k
  · exact cert_sound (by norm_num) (by norm_num) (by norm_num) cert_6 v₀ hv k

theorem claim : statement :=
  ⟨climb_holds, certified_holds⟩

end Collatz.L5190
