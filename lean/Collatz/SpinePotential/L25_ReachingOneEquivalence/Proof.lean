/-
Collatz/SpinePotential/L25_ReachingOneEquivalence/Proof.lean -- the
proof of claim L25 (map bridges), following the wiki proof page
(wiki/theory/spine_potential/L25_reaching_one_equivalence/_proof.md) step for
step: the step-fusing identities, then four orbit implications (two
orbit-inclusions, two strong inductions on the step count of the
ASSUMED reaching orbit -- never assuming unproved termination), then
the certificate-transfer corollary through L24's schema at the two
named instantiations.
-/
import Collatz.SpinePotential.L25_ReachingOneEquivalence.Statement
import Collatz.SpinePotential.L24_WindowedDescentSchema.Proof
import Mathlib.Data.Nat.MaxPowDiv

namespace Collatz.L25

/-! ### Step-fusing identities (_proof.md, "Step-fusing identities") -/

/-- For even `n`, one T-step is one C-step: `T(n) = C(n)`. -/
theorem collatzT_eq_C_of_even {n : ℕ} (h : n % 2 = 0) :
    collatzT n = collatzC n := by
  simp [collatzT, collatzC, h]

/-- For odd `n`, one T-step is two C-steps: `T(n) = C(C(n))`
(`C(n) = 3n+1` is even). -/
theorem collatzT_eq_CC_of_odd {n : ℕ} (h : n % 2 = 1) :
    collatzT n = collatzC (collatzC n) := by
  have h1 : (3 * n + 1) % 2 = 0 := by omega
  simp [collatzT, collatzC, h, h1]

/-- Halving chain: as long as `2^i` divides into `m`'s 2-part, `i`
T-steps from `m` are exact halvings: `T^[i](m) = m / 2^i`. -/
theorem iterate_T_div_pow :
    ∀ i m : ℕ, i ≤ padicValNat 2 m → collatzT^[i] m = m / 2 ^ i
  | 0, m, _ => by simp
  | i + 1, m, hi => by
    have hdvd : 2 ^ (i + 1) ∣ m := (padicValNat_dvd_iff (i + 1) m).mpr (Or.inr hi)
    have h2 : m % 2 = 0 := by
      obtain ⟨c, hc⟩ := hdvd
      have h : m = 2 * (2 ^ i * c) := by rw [hc]; ring
      omega
    have h21 : padicValNat 2 2 = 1 := padicValNat.prime_pow (p := 2) 1
    have hv : i ≤ padicValNat 2 (m / 2) := by
      rw [padicValNat.div_of_dvd (Nat.dvd_of_mod_eq_zero h2), h21]
      omega
    rw [Function.iterate_succ_apply, collatzT_of_even h2,
      iterate_T_div_pow i (m / 2) hv, Nat.div_div_eq_div_mul, ← pow_succ']

/-- For odd `n` and `1 ≤ j ≤ v2(3n+1)`, the T-orbit runs down the
2-part of `3n+1`: `T^[j](n) = (3n+1) / 2^j` (_proof.md's
`T^i(n) = (3n+1)/2^i for i ≤ v(n)`). -/
theorem iterate_T_of_odd {n : ℕ} (hodd : n % 2 = 1) {j : ℕ} (hj : 1 ≤ j)
    (hjv : j ≤ padicValNat 2 (3 * n + 1)) :
    collatzT^[j] n = (3 * n + 1) / 2 ^ j := by
  obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
  have h31 : (3 * n + 1) % 2 = 0 := by omega
  have h21 : padicValNat 2 2 = 1 := padicValNat.prime_pow (p := 2) 1
  have hv : i ≤ padicValNat 2 ((3 * n + 1) / 2) := by
    rw [padicValNat.div_of_dvd (Nat.dvd_of_mod_eq_zero h31), h21]
    omega
  rw [Function.iterate_succ_apply, collatzT_of_odd hodd,
    iterate_T_div_pow i _ hv, Nat.div_div_eq_div_mul, ← pow_succ']

/-! ### Odd-part and Syracuse basics -/

/-- The odd part of an odd number is itself. -/
theorem oddPart_of_odd {m : ℕ} (h : m % 2 = 1) : oddPart m = m := by
  unfold oddPart
  rw [padicValNat.eq_zero_of_not_dvd (by omega)]
  simp

/-- The odd part of a nonzero number is positive. -/
theorem oddPart_pos {m : ℕ} (hm : m ≠ 0) : 1 ≤ oddPart m := by
  unfold oddPart
  exact (Nat.one_le_div_iff (by positivity)).mpr
    (Nat.le_of_dvd (by omega) pow_padicValNat_dvd)

/-- Halving an even number preserves the odd part. -/
theorem oddPart_half {m : ℕ} (hm : m ≠ 0) (h : m % 2 = 0) :
    oddPart (m / 2) = oddPart m := by
  have hdvd : 2 ∣ m := Nat.dvd_of_mod_eq_zero h
  have hv1 : 1 ≤ padicValNat 2 m := one_le_padicValNat_of_dvd hm hdvd
  have h21 : padicValNat 2 2 = 1 := padicValNat.prime_pow (p := 2) 1
  unfold oddPart
  rw [padicValNat.div_of_dvd hdvd, h21, Nat.div_div_eq_div_mul]
  congr 1
  rw [← pow_succ']
  congr 1
  omega

/-- The Syracuse map lands on a positive number. -/
theorem syracuse_pos (n : ℕ) : 1 ≤ syracuse n := by
  unfold syracuse
  exact oddPart_pos (by omega)

/-- Fusing identity `odd(n) = T^[v2(n)](n)` (_proof.md): the odd part
is reached by `v2(n)` even T-steps. -/
theorem iterate_T_oddPart (n : ℕ) :
    collatzT^[padicValNat 2 n] n = oddPart n :=
  iterate_T_div_pow _ n le_rfl

/-- Fusing identity `Syr(n) = T^[v(3n+1)](n)` for odd `n` (_proof.md):
one Syracuse step is `v2(3n+1)` T-steps. -/
theorem iterate_T_syracuse {n : ℕ} (hodd : n % 2 = 1) :
    collatzT^[padicValNat 2 (3 * n + 1)] n = syracuse n := by
  have h31 : (3 * n + 1) % 2 = 0 := by omega
  have hv1 : 1 ≤ padicValNat 2 (3 * n + 1) :=
    one_le_padicValNat_of_dvd (by omega) (Nat.dvd_of_mod_eq_zero h31)
  rw [iterate_T_of_odd hodd hv1 le_rfl]
  rfl

/-! ### The four orbit implications (_proof.md, main lemma) -/

private lemma reachesOne_of_step {f : ℕ → ℕ} {n : ℕ}
    (h : ReachesOne f (f n)) : ReachesOne f n := by
  obtain ⟨k, hk⟩ := h
  exact ⟨k + 1, by rw [Function.iterate_succ_apply]; exact hk⟩

/-- The T-orbit is a sub-orbit of the C-orbit: every T-orbit point of
`n` is a C-orbit point of `n` (_proof.md, "(ii) ⇒ (i)"). -/
theorem exists_iterate_C_eq_iterate_T (n j : ℕ) :
    ∃ i : ℕ, collatzC^[i] n = collatzT^[j] n := by
  induction j with
  | zero => exact ⟨0, rfl⟩
  | succ j ih =>
    obtain ⟨i, hi⟩ := ih
    rw [Function.iterate_succ_apply']
    by_cases h : (collatzT^[j] n) % 2 = 0
    · exact ⟨i + 1, by
        rw [Function.iterate_succ_apply', hi, collatzT_eq_C_of_even h]⟩
    · have h1 : (collatzT^[j] n) % 2 = 1 := by omega
      exact ⟨i + 1 + 1, by
        rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hi,
          collatzT_eq_CC_of_odd h1]⟩

/-- (ii) ⇒ (i): if the T-orbit of `n` contains 1, so does the
C-orbit. -/
theorem reachesOne_C_of_T {n : ℕ} (h : ReachesOne collatzT n) :
    ReachesOne collatzC n := by
  obtain ⟨k, hk⟩ := h
  obtain ⟨i, hi⟩ := exists_iterate_C_eq_iterate_T n k
  exact ⟨i, hi.trans hk⟩

/-- (i) ⇒ (ii) auxiliary, by strong induction on the C-step count
(_proof.md, "(i) ⇒ (ii)"): the induction is on the finite step count
of the ASSUMED reaching orbit -- no termination is assumed. -/
private lemma reachesOne_T_of_C_aux :
    ∀ k n : ℕ, 1 ≤ n → collatzC^[k] n = 1 → ReachesOne collatzT n := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro n hn hk
    rcases eq_or_ne n 1 with rfl | hne
    · exact ⟨0, rfl⟩
    · obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := by
        cases k with
        | zero => rw [Function.iterate_zero_apply] at hk; omega
        | succ j => exact ⟨j, rfl⟩
      rw [Function.iterate_succ_apply] at hk
      by_cases hpar : n % 2 = 0
      · -- even: T(n) = C(n) = n/2, recurse at j
        have hpos : 1 ≤ collatzC n := by rw [collatzC_of_even hpar]; omega
        have h' := ih j (by omega) (collatzC n) hpos hk
        rw [← collatzT_eq_C_of_even hpar] at h'
        exact reachesOne_of_step h'
      · -- odd: C(n) = 3n+1 ≠ 1 forces one more step; T(n) = C(C(n))
        have hpar1 : n % 2 = 1 := by omega
        obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := by
          cases j with
          | zero =>
            rw [Function.iterate_zero_apply, collatzC_of_odd hpar1] at hk
            omega
          | succ i => exact ⟨i, rfl⟩
        rw [Function.iterate_succ_apply] at hk
        have hpos : 1 ≤ collatzC (collatzC n) := by
          rw [collatzC_of_odd hpar1, collatzC_of_even (by omega)]
          omega
        have h' := ih i (by omega) (collatzC (collatzC n)) hpos hk
        rw [← collatzT_eq_CC_of_odd hpar1] at h'
        exact reachesOne_of_step h'

/-- (i) ⇒ (ii): if the C-orbit of `n ≥ 1` contains 1, so does the
T-orbit. -/
theorem reachesOne_T_of_C {n : ℕ} (hn : 1 ≤ n)
    (h : ReachesOne collatzC n) : ReachesOne collatzT n := by
  obtain ⟨k, hk⟩ := h
  exact reachesOne_T_of_C_aux k n hn hk

/-- The Syr-orbit of `odd(n)` is a sub-orbit of the T-orbit of `n`
(_proof.md, "(iii) ⇒ (ii)"). -/
theorem exists_iterate_T_eq_iterate_syracuse {n : ℕ} (hn : n ≠ 0) (j : ℕ) :
    ∃ i : ℕ, collatzT^[i] n = syracuse^[j] (oddPart n) := by
  induction j with
  | zero => exact ⟨padicValNat 2 n, iterate_T_oddPart n⟩
  | succ j ih =>
    obtain ⟨i, hi⟩ := ih
    have hodd : (syracuse^[j] (oddPart n)) % 2 = 1 := by
      cases j with
      | zero =>
        rw [Function.iterate_zero_apply]
        exact Nat.odd_iff.mp (oddPart_odd hn)
      | succ j' =>
        rw [Function.iterate_succ_apply']
        exact Nat.odd_iff.mp (syracuse_odd _)
    refine ⟨padicValNat 2 (3 * syracuse^[j] (oddPart n) + 1) + i, ?_⟩
    rw [Function.iterate_add_apply, hi, Function.iterate_succ_apply']
    exact iterate_T_syracuse hodd

/-- (iii) ⇒ (ii): if the Syr-orbit of `odd(n)` contains 1 (`n ≥ 1`),
so does the T-orbit of `n`. -/
theorem reachesOne_T_of_syracuse {n : ℕ} (hn : 1 ≤ n)
    (h : ReachesOne syracuse (oddPart n)) : ReachesOne collatzT n := by
  obtain ⟨k, hk⟩ := h
  obtain ⟨i, hi⟩ := exists_iterate_T_eq_iterate_syracuse (n := n) (by omega) k
  exact ⟨i, hi.trans hk⟩

/-- (ii) ⇒ (iii) auxiliary, by strong induction on the T-step count
(_proof.md, "(ii) ⇒ (iii)"): again induction on the step count of the
ASSUMED reaching orbit. -/
private lemma reachesOne_syracuse_of_T_aux :
    ∀ k n : ℕ, 1 ≤ n → collatzT^[k] n = 1 →
      ReachesOne syracuse (oddPart n) := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro n hn hk
    rcases eq_or_ne n 1 with rfl | hne
    · exact ⟨0, oddPart_of_odd (by norm_num)⟩
    · obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := by
        cases k with
        | zero => rw [Function.iterate_zero_apply] at hk; omega
        | succ j => exact ⟨j, rfl⟩
      by_cases hpar : n % 2 = 0
      · -- even: T(n) = n/2 and odd(n/2) = odd(n), recurse at j
        rw [Function.iterate_succ_apply, collatzT_of_even hpar] at hk
        have h' := ih j (by omega) (n / 2) (by omega) hk
        rwa [oddPart_half (by omega) hpar] at h'
      · -- odd: v := v2(3n+1) ≤ k, then recurse at k - v from Syr(n)
        have hpar1 : n % 2 = 1 := by omega
        have h31 : (3 * n + 1) % 2 = 0 := by omega
        have hv1 : 1 ≤ padicValNat 2 (3 * n + 1) :=
          one_le_padicValNat_of_dvd (by omega) (Nat.dvd_of_mod_eq_zero h31)
        have hvk : padicValNat 2 (3 * n + 1) ≤ j + 1 := by
          -- otherwise T^[j+1](n) = (3n+1)/2^(j+1) is even, never 1
          by_contra hlt
          have hje : collatzT^[j + 1] n = (3 * n + 1) / 2 ^ (j + 1) :=
            iterate_T_of_odd hpar1 (by omega) (by omega)
          obtain ⟨t, ht⟩ : 2 ^ (j + 2) ∣ 3 * n + 1 :=
            (padicValNat_dvd_iff (j + 2) (3 * n + 1)).mpr (Or.inr (by omega))
          rw [hk, ht, show (2:ℕ) ^ (j + 2) = 2 ^ (j + 1) * 2 by ring,
            mul_assoc, Nat.mul_div_cancel_left _ (by positivity)] at hje
          omega
        have hk' : collatzT^[j + 1 - padicValNat 2 (3 * n + 1)]
            (syracuse n) = 1 := by
          rw [← iterate_T_syracuse hpar1, ← Function.iterate_add_apply,
            show j + 1 - padicValNat 2 (3 * n + 1) +
              padicValNat 2 (3 * n + 1) = j + 1 by omega]
          exact hk
        have h' := ih (j + 1 - padicValNat 2 (3 * n + 1)) (by omega)
          (syracuse n) (syracuse_pos n) hk'
        rw [oddPart_of_odd (Nat.odd_iff.mp (syracuse_odd n))] at h'
        rw [oddPart_of_odd hpar1]
        obtain ⟨t, ht⟩ := h'
        exact ⟨t + 1, by rw [Function.iterate_succ_apply]; exact ht⟩

/-- (ii) ⇒ (iii): if the T-orbit of `n ≥ 1` contains 1, so does the
Syr-orbit of `odd(n)`. -/
theorem reachesOne_syracuse_of_T {n : ℕ} (hn : 1 ≤ n)
    (h : ReachesOne collatzT n) : ReachesOne syracuse (oddPart n) := by
  obtain ⟨k, hk⟩ := h
  exact reachesOne_syracuse_of_T_aux k n hn hk

/-! ### The equivalences and the plain conjecture-form transfers -/

/-- **(i) ⇔ (ii)**: for `n ≥ 1`, the C-orbit of `n` contains 1 iff
the T-orbit of `n` contains 1. -/
theorem reachesOne_C_iff_T {n : ℕ} (hn : 1 ≤ n) :
    ReachesOne collatzC n ↔ ReachesOne collatzT n :=
  ⟨reachesOne_T_of_C hn, reachesOne_C_of_T⟩

/-- **(ii) ⇔ (iii)**: for `n ≥ 1`, the T-orbit of `n` contains 1 iff
the Syr-orbit of `odd(n)` contains 1. -/
theorem reachesOne_T_iff_syracuse_oddPart {n : ℕ} (hn : 1 ≤ n) :
    ReachesOne collatzT n ↔ ReachesOne syracuse (oddPart n) :=
  ⟨reachesOne_syracuse_of_T hn, reachesOne_T_of_syracuse hn⟩

/-- **(i) ⇔ (iii)**: for `n ≥ 1`, the C-orbit of `n` contains 1 iff
the Syr-orbit of `odd(n)` contains 1 (transitivity of the chain). -/
theorem reachesOne_C_iff_syracuse_oddPart {n : ℕ} (hn : 1 ≤ n) :
    ReachesOne collatzC n ↔ ReachesOne syracuse (oddPart n) :=
  (reachesOne_C_iff_T hn).trans (reachesOne_T_iff_syracuse_oddPart hn)

/-- Conjecture-form transfer, T side: the shortcut-form conjecture
implies the charter conjecture. -/
theorem collatzConjectureT_implies_C :
    CollatzConjectureT → CollatzConjectureC :=
  fun h n hn => (reachesOne_C_iff_T hn).mpr (h n hn)

/-- Conjecture-form transfer, Syracuse side: the Syracuse-form
conjecture implies the charter conjecture. -/
theorem collatzConjectureSyr_implies_C :
    CollatzConjectureSyr → CollatzConjectureC := by
  intro h n hn
  exact (reachesOne_C_iff_syracuse_oddPart hn).mpr
    (h _ (oddPart_odd (by omega)))

/-! ### The certificate-transfer corollary through L24's schema -/

/-- Orbit bridge for the `Pos` instantiation: iterating the lifted
map is iterating `T` on the underlying naturals. -/
theorem posT_iterate (k : ℕ) (p : Pos) :
    (posT^[k] p).1 = collatzT^[k] p.1 := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
      exact congrArg collatzT ih

/-- Orbit bridge for the `OddPos` instantiation: iterating the lifted
map is iterating `Syr` on the underlying naturals. -/
theorem oddSyr_iterate (k : ℕ) (q : OddPos) :
    (oddSyr^[k] q).1 = syracuse^[k] q.1 := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
      exact congrArg syracuse ih

/-- **Certificate transfer, T side** (the corollary's first arm): an
L24-schema certificate for `(Z_{>=1}, T, 1)` yields the shortcut-form
conjecture through `L24.claim`, which the (i) ⇔ (ii) bridge carries
to the charter map. -/
theorem transferT_holds : transferT := by
  intro W r hwf Φ m hhyp
  have hconv := L24.claim Pos W posT posOne r hwf Φ m hhyp
  have hT : CollatzConjectureT := by
    intro n hn
    obtain ⟨k, hk⟩ := hconv ⟨n, hn⟩
    exact ⟨k, by
      have := congrArg Subtype.val hk
      rwa [posT_iterate k ⟨n, hn⟩] at this⟩
  exact collatzConjectureT_implies_C hT

/-- **Certificate transfer, Syracuse side** (the corollary's second
arm): an L24-schema certificate for `(odd Z_{>=1}, Syr, 1)` yields
the Syracuse-form conjecture through `L24.claim`, which the
(i) ⇔ (iii) bridge carries to the charter map. -/
theorem transferSyr_holds : transferSyr := by
  intro W r hwf Φ m hhyp
  have hconv := L24.claim OddPos W oddSyr oddPosOne r hwf Φ m hhyp
  have hSyr : CollatzConjectureSyr := by
    intro n hn
    obtain ⟨k, hk⟩ := hconv ⟨n, hn⟩
    exact ⟨k, by
      have := congrArg Subtype.val hk
      rwa [oddSyr_iterate k ⟨n, hn⟩] at this⟩
  exact collatzConjectureSyr_implies_C hSyr

/-- **Claim L25**: the two equivalences and the two schema-transfer
arms, packaged. -/
theorem claim : L25.statement :=
  ⟨fun _ hn => reachesOne_C_iff_T hn,
   fun _ hn => reachesOne_T_iff_syracuse_oddPart hn,
   transferT_holds, transferSyr_holds⟩

end Collatz.L25
