/-
Collatz/Wall/Common.lean -- shared chains vocabulary: words, rho,
realized INTO-1 chains, the margin identity, and the
completion-congruence bank.

PROVENANCE + SCOPE (vocabulary landing, no claim surface). This
module is the shared engine of the wall/chains kernel fragments: the
conventions block common to the cards
collatz/theory/wall/chains/L212_chain_structure_theorem,
collatz/theory/wall/chains/L213_last_letter_shift, and
collatz/theory/wall/chains/L224_c2b_theorem_r6 (odd INTO-1 chains at q = 3,
full extraction, ORBIT words, `E_i` partial sums, `rho`, the margin
identity `2^E = 3^r v_0 + c rho`), plus the elementary
completion-congruence bank (LTE-exact divisibilities) their proofs
consume. It carries NO card's claim: the blind-bar attainment theory
these definitions originally served (witness families, bar
attainment, anchor progressions, C1) is NOT rendered here -- only
the definitions and the ~dozen lemmas the three chains landings
consume. `wE`, `rho`, `Realized` are abbrevs deliberately: the
downstream proofs unfold them definitionally.

Junk values documented (none load-bearing):

* `wE e 0 = 0` (empty sum) is the intended `E_{-1} = 0`.
* `rho 0 e = 0` (empty sum); every consumer reads `rho r e` with
  `1 <= r`.
* `Realized c 0 v e` says only that `v 0 = 1` (odd) -- the empty
  chain sitting at 1; harmless.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Zify
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Positivity

namespace Collatz

/-! ### Words, rho, realized chains (the chains cards' Conventions block) -/

/-- Partial word sum: `wE e i = e 0 + ... + e (i-1)` -- the cards'
`E_{i-1}` (so `wE e 0 = 0 = E_{-1}` and `wE e r` is the cards' total
`E`). -/
abbrev wE (e : ℕ → ℕ) (i : ℕ) : ℕ := ∑ k ∈ Finset.range i, e k

/-- The cards' `rho(V) = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}}`.
Only the first `r` letters are read, and the last letter `e (r-1)`
enters no term (rho reads `E_{i-1}` for `i <= r-1` only). -/
abbrev rho (r : ℕ) (e : ℕ → ℕ) : ℕ :=
  ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ wE e i

/-- Realized INTO-1 odd chain at q = 3, sign `c`, with `r` odd steps:
values `v 0, ..., v r` all odd, `v r = 1`, and each step satisfies
`3 v_i + c = 2^{e_i} v_{i+1}` exactly. Since `v (i+1)` is odd, the
exponent `e i` is forced to the exact 2-adic valuation of
`3 v_i + c` -- this IS the cards' full-extraction convention. -/
abbrev Realized (c : ℤ) (r : ℕ) (v e : ℕ → ℕ) : Prop :=
  (∀ i ≤ r, Odd (v i)) ∧ v r = 1 ∧
    ∀ i < r, 3 * (v i : ℤ) + c = 2 ^ e i * (v (i + 1) : ℤ)

/-- Word sums peel at the back: `wE e (i+1) = wE e i + e i` (the
cards' `E_i = E_{i-1} + e_i`). -/
theorem wE_succ (e : ℕ → ℕ) (i : ℕ) : wE e (i + 1) = wE e i + e i :=
  Finset.sum_range_succ e i

/-- Word sums of the all-ones word: `wE = i` (the all-ones 1-loop's
word data). -/
theorem wE_const_one (i : ℕ) : wE (fun _ => 1) i = i := by
  simp [wE]

/-- Chain values are positive (they are odd naturals). -/
theorem Realized.v_pos {c : ℤ} {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) {i : ℕ} (hi : i ≤ r) : 1 ≤ v i := by
  obtain ⟨k, hk⟩ := h.1 i hi
  omega

/-- Every letter is >= 1 on realized chains at odd sign: `3 v_i + c`
is even while `v (i+1)` is odd. This is the cards' "on the odd
domain every letter has e >= 1". -/
theorem Realized.e_pos {c : ℤ} {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) (hc : Odd c) {i : ℕ} (hi : i < r) :
    1 ≤ e i := by
  by_contra h0
  have he : e i = 0 := by omega
  have hstep := h.2.2 i hi
  rw [he, pow_zero, one_mul] at hstep
  obtain ⟨a, ha⟩ := h.1 i (le_of_lt hi)
  obtain ⟨b, hb⟩ := h.1 (i + 1) hi
  obtain ⟨t, rfl⟩ := hc
  have ha' : (v i : ℤ) = 2 * a + 1 := by exact_mod_cast ha
  have hb' : (v (i + 1) : ℤ) = 2 * b + 1 := by exact_mod_cast hb
  rw [ha', hb'] at hstep
  omega

/-- Partial word sums dominate the count of letters: `wE e i >= i`. -/
theorem Realized.wE_ge {c : ℤ} {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) (hc : Odd c) {i : ℕ} (hi : i ≤ r) :
    i ≤ wE e i := by
  calc i = ∑ _k ∈ Finset.range i, 1 := by simp
  _ ≤ wE e i := Finset.sum_le_sum fun k hk =>
      h.e_pos hc (lt_of_lt_of_le (Finset.mem_range.mp hk) hi)

/-- The geometric identity behind the blind bar, subtraction-free:
`sum_{i<r} 3^(r-1-i) 2^i + 2^r = 3^r`. -/
theorem geom_bar (r : ℕ) :
    (∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ i) + 2 ^ r = 3 ^ r := by
  induction r with
  | zero => simp
  | succ n ih =>
    have hsplit : (∑ i ∈ Finset.range (n + 1), 3 ^ (n - i) * 2 ^ i)
        = 3 * (∑ i ∈ Finset.range n, 3 ^ (n - 1 - i) * 2 ^ i) + 2 ^ n := by
      rw [Finset.sum_range_succ, Nat.sub_self, pow_zero, one_mul,
        Finset.mul_sum]
      congr 1
      refine Finset.sum_congr rfl fun i hi => ?_
      have hlt := Finset.mem_range.mp hi
      have hni : n - i = (n - 1 - i) + 1 := by omega
      rw [hni, pow_succ]
      ring
    simp only [Nat.add_sub_cancel]
    rw [hsplit, pow_succ 2, pow_succ 3]
    omega

/-! ### The margin identity (the cards' `m' = 2^E - 3^r v_0 = c rho`) -/

/-- Telescoped prefix form of the margin identity, over ℤ. -/
theorem margin_prefix {c : ℤ} {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) :
    ∀ k, k ≤ r → (2 : ℤ) ^ wE e k * v k
      = 3 ^ k * v 0 + c * ∑ i ∈ Finset.range k, 3 ^ (k - 1 - i) * 2 ^ wE e i := by
  intro k
  induction k with
  | zero => intro _; simp [wE]
  | succ n ih =>
    intro hn1
    have hstep := h.2.2 n (by omega)
    have ihn := ih (by omega)
    have hsplit : (∑ i ∈ Finset.range (n + 1), (3 : ℤ) ^ (n - i) * 2 ^ wE e i)
        = 3 * (∑ i ∈ Finset.range n, (3 : ℤ) ^ (n - 1 - i) * 2 ^ wE e i)
          + 2 ^ wE e n := by
      rw [Finset.sum_range_succ, Nat.sub_self, pow_zero, one_mul,
        Finset.mul_sum]
      congr 1
      refine Finset.sum_congr rfl fun i hi => ?_
      have hlt := Finset.mem_range.mp hi
      have hni : n - i = (n - 1 - i) + 1 := by omega
      rw [hni, pow_succ]
      ring
    simp only [Nat.add_sub_cancel]
    rw [wE_succ, pow_add, hsplit]
    linear_combination (-(2 : ℤ) ^ wE e n) * hstep + 3 * ihn

/-- The margin identity on realized chains: `2^E = 3^r v_0 + c rho`
(the cards' `m'(V) = 2^E - 3^r v_0 = c rho(V)`), over ℤ. -/
theorem margin {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} (h : Realized c r v e) :
    (2 : ℤ) ^ wE e r = 3 ^ r * v 0 + c * rho r e := by
  have hm := margin_prefix h r le_rfl
  rw [h.2.1] at hm
  have hcast : ((rho r e : ℕ) : ℤ)
      = ∑ i ∈ Finset.range r, (3 : ℤ) ^ (r - 1 - i) * 2 ^ wE e i := by
    push_cast [rho]
    ring
  rw [hcast]
  simpa using hm

/-- Margin identity at c = +1, in ℕ: `2^E = 3^r v_0 + rho`. -/
theorem margin_plus {r : ℕ} {v e : ℕ → ℕ} (h : Realized 1 r v e) :
    2 ^ wE e r = 3 ^ r * v 0 + rho r e := by
  have hm := margin h
  rw [one_mul] at hm
  exact_mod_cast hm

/-! ### The completion-congruence bank (LTE-exact, elementary) -/

/-- LTE-exactness at the cards' exponent, by elementary cube
induction: `nu_3(2^(3^s) + 1) = s + 1` exactly, packaged as an exact
factorization with a 3-free cofactor. (The cards cite
lifting-the-exponent; the induction below IS that proof specialized
to base 2, exponent a power of 3.) -/
theorem exists_exact (s : ℕ) :
    ∃ u : ℕ, 2 ^ 3 ^ s + 1 = 3 ^ (s + 1) * u ∧ ¬ 3 ∣ u := by
  induction s with
  | zero => exact ⟨1, by norm_num, by norm_num⟩
  | succ n ih =>
    obtain ⟨u, hu, hu3⟩ := ih
    have hupos : 1 ≤ u := by
      rcases Nat.eq_zero_or_pos u with h0 | h1
      · rw [h0, mul_zero] at hu
        omega
      · exact h1
    have hy : (1 : ℕ) ≤ 3 ^ n := Nat.one_le_pow _ _ (by norm_num)
    have hyu : 1 ≤ 3 ^ n * u := Nat.mul_le_mul hy hupos
    -- the 3-free cofactor of the next level
    set w : ℕ := (3 * 3 ^ n * u * (3 ^ n * u) - 3 * 3 ^ n * u) + 1 with hw
    have hle : 3 * 3 ^ n * u ≤ 3 * 3 ^ n * u * (3 ^ n * u) :=
      Nat.le_mul_of_pos_right _ (by omega)
    -- cast the data to ℤ
    have huz : (2 : ℤ) ^ 3 ^ n + 1 = 3 * 3 ^ n * u := by
      have h' : (2 : ℤ) ^ 3 ^ n + 1 = 3 ^ (n + 1) * u := by exact_mod_cast hu
      rw [pow_succ] at h'
      linear_combination h'
    have hwz : (w : ℤ) = 3 * 3 ^ n * u * (3 ^ n * u) - 3 * 3 ^ n * u + 1 := by
      rw [hw]
      push_cast [Nat.cast_sub hle]
      ring
    -- key: x^2 - x + 1 = 3 w for x = 2^(3^n), subtraction-free form
    have hkey : ((2 : ℤ) ^ 3 ^ n) ^ 2 + 1 = 2 ^ 3 ^ n + 3 * w := by
      rw [hwz]
      linear_combination ((2 : ℤ) ^ 3 ^ n + 3 * (3 : ℤ) ^ n * u - 2) * huz
    refine ⟨u * w, ?_, ?_⟩
    · -- 2^(3^(n+1)) + 1 = (x+1)(x^2 - x + 1) = 3^(n+2) (u w)
      have hz : (2 : ℤ) ^ 3 ^ (n + 1) + 1 = 3 ^ (n + 2) * (u * w) := by
        have hx3 : (2 : ℤ) ^ 3 ^ (n + 1) = ((2 : ℤ) ^ 3 ^ n) ^ 3 := by
          rw [← pow_mul]
          congr 1
        rw [hx3]
        linear_combination (((2:ℤ) ^ 3 ^ n) ^ 2 - 2 ^ 3 ^ n + 1) * huz
          + (3 * (3:ℤ) ^ n * (u : ℤ)) * hkey
      exact_mod_cast hz
    · -- 3 does not divide u * w : w == 1 mod 3
      have hw3 : ¬ 3 ∣ w := by
        have hA : 3 * 3 ^ n * u * (3 ^ n * u) = 3 * (3 ^ n * u * (3 ^ n * u)) := by
          ring
        have hB : 3 * 3 ^ n * u = 3 * (3 ^ n * u) := by ring
        rw [hw, hA, hB]
        omega
      intro hdvd
      rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hdvd with h | h
      · exact hu3 h
      · exact hw3 h

/-- `3^(s+1) ∣ 2^(3^s (2k+1)) + 1`: every ODD multiple of the
minimal exponent completes (the cards' "any 2j - 1 == 3^(r-1) mod
2 3^(r-1) completes", sufficiency half). -/
theorem dvd_two_pow_add_one (s k : ℕ) :
    (3 : ℕ) ^ (s + 1) ∣ 2 ^ (3 ^ s * (2 * k + 1)) + 1 := by
  obtain ⟨u, hu, -⟩ := exists_exact s
  have hmod : (2 : ℤ) ^ 3 ^ s ≡ -1 [ZMOD (3 : ℤ) ^ (s + 1)] := by
    rw [Int.modEq_iff_dvd]
    have h' : (2 : ℤ) ^ 3 ^ s + 1 = 3 ^ (s + 1) * u := by exact_mod_cast hu
    exact ⟨-u, by linear_combination -h'⟩
  have hpow := hmod.pow (2 * k + 1)
  rw [Odd.neg_one_pow ⟨k, by ring⟩] at hpow
  have hdvd := Int.modEq_iff_dvd.mp hpow
  have hz : ((3 : ℤ) ^ (s + 1)) ∣ (2 : ℤ) ^ (3 ^ s * (2 * k + 1)) + 1 := by
    rw [pow_mul]
    have hneg : ((2 : ℤ) ^ 3 ^ s) ^ (2 * k + 1) + 1
        = -(-1 - ((2 : ℤ) ^ 3 ^ s) ^ (2 * k + 1)) := by ring
    rw [hneg]
    exact dvd_neg.mpr hdvd
  have hz' : ((3 ^ (s + 1) : ℕ) : ℤ) ∣ ((2 ^ (3 ^ s * (2 * k + 1)) + 1 : ℕ) : ℤ) := by
    push_cast
    exact hz
  exact_mod_cast hz'

/-- `3^(s+1) ∣ 2^(2 3^s k) - 1`: every multiple of the full order
gives the c = -1 completion (sufficiency half). -/
theorem dvd_two_pow_sub_one (s k : ℕ) :
    (3 : ℕ) ^ (s + 1) ∣ 2 ^ (2 * 3 ^ s * k) - 1 := by
  obtain ⟨u, hu, -⟩ := exists_exact s
  have hmod : (2 : ℤ) ^ 3 ^ s ≡ -1 [ZMOD (3 : ℤ) ^ (s + 1)] := by
    rw [Int.modEq_iff_dvd]
    have h' : (2 : ℤ) ^ 3 ^ s + 1 = 3 ^ (s + 1) * u := by exact_mod_cast hu
    exact ⟨-u, by linear_combination -h'⟩
  have hsq : (2 : ℤ) ^ (2 * 3 ^ s) ≡ 1 [ZMOD (3 : ℤ) ^ (s + 1)] := by
    have h2 := hmod.pow 2
    rw [neg_one_sq] at h2
    rw [mul_comm 2 (3 ^ s), pow_mul]
    exact h2
  have hpow := hsq.pow k
  rw [one_pow] at hpow
  have hdvd := Int.modEq_iff_dvd.mp hpow
  have hz : ((3 : ℤ) ^ (s + 1)) ∣ (2 : ℤ) ^ (2 * 3 ^ s * k) - 1 := by
    rw [pow_mul]
    have hneg : ((2 : ℤ) ^ (2 * 3 ^ s)) ^ k - 1
        = -(1 - ((2 : ℤ) ^ (2 * 3 ^ s)) ^ k) := by ring
    rw [hneg]
    exact dvd_neg.mpr hdvd
  have h1 : (1 : ℕ) ≤ 2 ^ (2 * 3 ^ s * k) := Nat.one_le_pow _ _ (by norm_num)
  have hz' : ((3 ^ (s + 1) : ℕ) : ℤ) ∣ ((2 ^ (2 * 3 ^ s * k) - 1 : ℕ) : ℤ) := by
    push_cast [Nat.cast_sub h1]
    exact hz
  exact_mod_cast hz'

/-- The c = -1 all-ones 1-loop (`3*1 - 1 = 2^1 * 1`): realized at
every length, word all ones. -/
theorem oneLoop_realized (r : ℕ) : Realized (-1) r (fun _ => 1) (fun _ => 1) := by
  refine ⟨fun _ _ => odd_one, rfl, fun i _ => ?_⟩
  norm_num

/-- The all-ones word attains the bar. -/
theorem rho_const_one (r : ℕ) : rho r (fun _ => 1) + 2 ^ r = 3 ^ r := by
  have hcongr : rho r (fun _ => 1) = ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ i :=
    Finset.sum_congr rfl fun i _ => by rw [wE_const_one]
  rw [hcongr]
  exact geom_bar r


end Collatz
