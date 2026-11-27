/-
Collatz/G0Cycles/L77_CycleValuationBalance/Proof.lean -- proof of claim L77.

Wiki claim: wiki/theory/g0_cycles/L77_cycle_valuation_balance (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* List bookkeeping: the list `oddElements X n` is the odd-position
  product of L3 read in traversal order (`list_prod_map_filter_range`,
  `oddElements_prod_map`), and its members are odd, nonzero values of
  the traversal (`mem_oddElements`).
* Clause (i): L3's clause (i), `shortcut_cycle_product_of_traversal`,
  gives `2^n / 3^k = Pi (1 + 1/(3 y_i))`; writing each factor as
  `(3 y_i + 1) / (3 y_i)` and clearing the nonzero denominator
  `3^k Pi y_i` gives the integer identity (`prod_identity_finset`,
  `prod_identity`).
* Clause (ii): `padicValInt p` is additive on lists of nonzero
  integers (`padicValInt_list_prod`); applied to both sides of (i),
  `v_p(2^n) = 0` for odd `p` (`padicValInt_two_pow_of_ne_two`), while
  `v_2(2^n) = n` and `v_2(y_i) = 0` for odd `y_i`
  (`valuation_balance_odd`, `valuation_balance_two`).
* Clause (iii): a prime divides some list member iff the summed
  valuation is positive (`exists_dvd_iff_sum_pos`), so (ii) at a single
  odd prime gives the equivalence (`support_closure_odd`). For the
  gloss, an odd prime divides `oddPartZ z` iff it divides `z`
  (`dvd_oddPartZ_iff`), and an odd prime dividing any element of the
  cycle divides an odd element: halving steps keep odd prime factors
  and strictly lower the absolute value (`exists_odd_dvd_of_dvd`).
* `claim` conjoins the three clauses.
-/
import Collatz.G0Cycles.L77_CycleValuationBalance.Statement
import Collatz.G0Cycles.L3_CycleProductIdentity.Proof

namespace Collatz.L77

/-! List bookkeeping -/

/-- A filtered range list product is the filtered `Finset` product. -/
theorem list_prod_map_filter_range {M : Type*} [CommMonoid M] (f : ℕ → M)
    (q : ℕ → Prop) [DecidablePred q] (n : ℕ) :
    (((List.range n).filter fun j => q j).map f).prod =
      ∏ j ∈ (Finset.range n).filter q, f j := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.filter_append, List.map_append, List.prod_append, ih,
      Finset.range_add_one, Finset.filter_insert]
    by_cases hq : q n
    · have hn : n ∉ (Finset.range n).filter q := by simp
      simp [hq, Finset.prod_insert hn, mul_comm]
    · simp [hq]

/-- Products over the odd elements are the odd-position products of L3. -/
theorem oddElements_prod_map (X : ℕ → ℤ) (n : ℕ) (f : ℤ → ℤ) :
    ((oddElements X n).map f).prod =
      ∏ j ∈ shortcutTraversalOddPositions X n, f (X j) := by
  rw [oddElements, List.map_map]
  exact list_prod_map_filter_range (f ∘ X) (fun j => X j % 2 = 1) n

/-- Members of `oddElements X n` are the odd values at positions `j < n`. -/
theorem mem_oddElements {X : ℕ → ℤ} {n : ℕ} {y : ℤ} :
    y ∈ oddElements X n ↔ ∃ j < n, X j % 2 = 1 ∧ X j = y := by
  simp [oddElements, and_assoc]

/-- Every odd element is a nonzero value of the traversal. -/
theorem oddElements_ne_zero {X : ℕ → ℤ} {n : ℕ} (h : IsNonzeroTCycleTraversal X n)
    {y : ℤ} (hy : y ∈ oddElements X n) : y ≠ 0 := by
  obtain ⟨j, hj, -, rfl⟩ := mem_oddElements.1 hy
  exact h.2.1 j (Nat.le_of_lt hj)

/-- Every odd element is odd. -/
theorem oddElements_odd {X : ℕ → ℤ} {n : ℕ} {y : ℤ} (hy : y ∈ oddElements X n) :
    y % 2 = 1 := by
  obtain ⟨j, -, hodd, rfl⟩ := mem_oddElements.1 hy
  exact hodd

/-! Clause (i): the integer product identity -/

/-- L3's rational identity, with each factor written `(3x + 1)/(3x)` and
the nonzero denominator cleared, on the odd positions. -/
theorem prod_identity_finset {X : ℕ → ℤ} {n : ℕ} (h : IsNonzeroTCycleTraversal X n) :
    ∏ j ∈ shortcutTraversalOddPositions X n, (3 * X j + 1) =
      2 ^ n * ∏ j ∈ shortcutTraversalOddPositions X n, X j := by
  set S := shortcutTraversalOddPositions X n with hS
  have hL3 := shortcut_cycle_product_of_traversal X n S.card h rfl
  have hne : ∀ j ∈ S, (X j : ℚ) ≠ 0 := fun j hj => by
    exact_mod_cast h.2.1 j (Nat.le_of_lt ((mem_shortcutTraversalOddPositions X n j).1 hj).1)
  have hfac : ∀ j ∈ S,
      (1 + 1 / (3 * (X j : ℚ))) = (3 * (X j : ℚ) + 1) / (3 * (X j : ℚ)) := by
    intro j hj
    have := hne j hj
    field_simp
  rw [← hS, Finset.prod_congr rfl hfac, Finset.prod_div_distrib, Finset.prod_mul_distrib,
    Finset.prod_const] at hL3
  have hP : (∏ j ∈ S, (X j : ℚ)) ≠ 0 := Finset.prod_ne_zero_iff.2 hne
  have h3 : (3 : ℚ) ^ S.card ≠ 0 := pow_ne_zero _ (by norm_num)
  have hA : (∏ j ∈ S, (3 * (X j : ℚ) + 1)) =
      (2 : ℚ) ^ n / 3 ^ S.card * (3 ^ S.card * ∏ j ∈ S, (X j : ℚ)) := by
    rw [hL3]
    field_simp
  have key : (∏ j ∈ S, (3 * (X j : ℚ) + 1)) = 2 ^ n * ∏ j ∈ S, (X j : ℚ) := by
    rw [hA]
    field_simp
  exact_mod_cast key

/-- Clause (i) over the odd elements in traversal order. -/
theorem prod_identity {X : ℕ → ℤ} {n : ℕ} (h : IsNonzeroTCycleTraversal X n) :
    ((oddElements X n).map fun y => 3 * y + 1).prod = 2 ^ n * (oddElements X n).prod := by
  have hid := oddElements_prod_map X n id
  rw [List.map_id] at hid
  rw [oddElements_prod_map, hid]
  exact prod_identity_finset h

/-! Clause (ii): valuation balance -/

/-- `v_p` is additive on a list of nonzero integers. -/
theorem padicValInt_list_prod (p : ℕ) [Fact p.Prime] (l : List ℤ)
    (hl : ∀ z ∈ l, z ≠ 0) : padicValInt p l.prod = (l.map (padicValInt p)).sum := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have ht : t.prod ≠ 0 := fun h0 =>
      hl 0 (List.mem_cons_of_mem a (List.prod_eq_zero_iff.1 h0)) rfl
    rw [List.prod_cons, List.map_cons, List.sum_cons,
      padicValInt.mul (hl a List.mem_cons_self) ht,
      ih fun z hz => hl z (List.mem_cons_of_mem a hz)]

/-- An odd prime does not divide 2 in ℤ. -/
theorem not_dvd_two_of_ne_two {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) : ¬ (p : ℤ) ∣ 2 := by
  intro hd
  have hd' : p ∣ 2 := by exact_mod_cast hd
  exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).1 hd')

/-- `v_p(2^n) = 0` at an odd prime `p`. -/
theorem padicValInt_two_pow_of_ne_two {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (n : ℕ) :
    padicValInt p (2 ^ n) = 0 :=
  padicValInt.eq_zero_of_not_dvd fun hd =>
    not_dvd_two_of_ne_two hp hp2 ((Nat.prime_iff_prime_int.1 hp).dvd_of_dvd_pow hd)

/-- `v_2(2^n) = n`. -/
theorem padicValInt_two_two_pow (n : ℕ) : padicValInt 2 (2 ^ n) = n := by
  simp [padicValInt, Int.natAbs_pow]

/-- `v_2(y) = 0` at an odd `y`. -/
theorem padicValInt_two_of_odd {y : ℤ} (hy : y % 2 = 1) : padicValInt 2 y = 0 :=
  padicValInt.eq_zero_of_not_dvd fun hd => by
    have hd' : (2 : ℤ) ∣ y := by exact_mod_cast hd
    omega

/-- `v_p` applied to both sides of clause (i). -/
theorem valuation_identity {X : ℕ → ℤ} {n : ℕ} (h : IsNonzeroTCycleTraversal X n)
    (p : ℕ) [Fact p.Prime] :
    ((oddElements X n).map fun y => padicValInt p (3 * y + 1)).sum =
      padicValInt p (2 ^ n) + ((oddElements X n).map fun y => padicValInt p y).sum := by
  have hne := fun y (hy : y ∈ oddElements X n) => oddElements_ne_zero h hy
  have hL := padicValInt_list_prod p ((oddElements X n).map fun y => 3 * y + 1) (by
    intro z hz
    obtain ⟨y, -, rfl⟩ := List.mem_map.1 hz
    omega)
  have hR := padicValInt_list_prod p (oddElements X n) hne
  have hRne : (oddElements X n).prod ≠ 0 := fun h0 =>
    hne 0 (List.prod_eq_zero_iff.1 h0) rfl
  rw [prod_identity h, padicValInt.mul (pow_ne_zero _ two_ne_zero) hRne, hR,
    List.map_map] at hL
  exact hL.symm

/-- Clause (ii) at an odd prime. -/
theorem valuation_balance_odd {X : ℕ → ℤ} {n : ℕ} (h : IsNonzeroTCycleTraversal X n)
    {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) :
    ((oddElements X n).map fun y => padicValInt p (3 * y + 1)).sum =
      ((oddElements X n).map fun y => padicValInt p y).sum := by
  have := Fact.mk hp
  rw [valuation_identity h p, padicValInt_two_pow_of_ne_two hp hp2, zero_add]

/-- Clause (ii) at `p = 2`. -/
theorem valuation_balance_two {X : ℕ → ℤ} {n : ℕ} (h : IsNonzeroTCycleTraversal X n) :
    ((oddElements X n).map fun y => padicValInt 2 (3 * y + 1)).sum = n := by
  have := Fact.mk Nat.prime_two
  have hz : ((oddElements X n).map fun y => padicValInt 2 y) =
      (oddElements X n).map fun _ => 0 :=
    List.map_congr_left fun y hy => padicValInt_two_of_odd (oddElements_odd hy)
  rw [valuation_identity h 2, padicValInt_two_two_pow, hz]
  simp

/-! Clause (iii): support closure -/

/-- A prime divides some value `f y` over a list of nonzero values iff
the summed valuation is positive. -/
theorem exists_dvd_iff_sum_pos (p : ℕ) [Fact p.Prime] (l : List ℤ) (f : ℤ → ℤ)
    (hl : ∀ y ∈ l, f y ≠ 0) :
    (∃ y ∈ l, (p : ℤ) ∣ f y) ↔ 0 < (l.map fun y => padicValInt p (f y)).sum := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have ha : (p : ℤ) ∣ f a ↔ 0 < padicValInt p (f a) := by
      have := padicValInt_dvd_iff (p := p) 1 (f a)
      rw [pow_one] at this
      rw [this]
      have := hl a List.mem_cons_self
      omega
    have hsum : ∀ u v : ℕ, 0 < u + v ↔ 0 < u ∨ 0 < v := by omega
    rw [List.map_cons, List.sum_cons, hsum, ← ha,
      ← ih fun y hy => hl y (List.mem_cons_of_mem a hy)]
    simp only [List.mem_cons, or_and_right, exists_or, exists_eq_left]

/-- Clause (iii), first sentence: (ii) read at a single odd prime. -/
theorem support_closure_odd {X : ℕ → ℤ} {n : ℕ} (h : IsNonzeroTCycleTraversal X n)
    {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) :
    (∃ y ∈ oddElements X n, (p : ℤ) ∣ 3 * y + 1) ↔
      (∃ y ∈ oddElements X n, (p : ℤ) ∣ y) := by
  have := Fact.mk hp
  refine (exists_dvd_iff_sum_pos p _ (fun y => 3 * y + 1) fun y _ => by omega).trans ?_
  rw [valuation_balance_odd h hp hp2]
  exact (exists_dvd_iff_sum_pos p _ (fun y => y) fun y hy => oddElements_ne_zero h hy).symm

/-- An odd prime divides the odd part of `z` iff it divides `z`. -/
theorem dvd_oddPartZ_iff {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (z : ℤ) :
    (p : ℤ) ∣ oddPartZ z ↔ (p : ℤ) ∣ z := by
  have hsplit : (2 : ℤ) ^ padicValInt 2 z * oddPartZ z = z := by
    have hd : (2 : ℤ) ^ padicValInt 2 z ∣ z := by exact_mod_cast padicValInt_dvd (p := 2) z
    exact Int.mul_ediv_cancel' hd
  have hpz := Nat.prime_iff_prime_int.1 hp
  constructor
  · intro hd
    rw [← hsplit]
    exact Dvd.dvd.mul_left hd _
  · intro hd
    rw [← hsplit] at hd
    rcases hpz.dvd_or_dvd hd with h2 | hw
    · exact absurd (hpz.dvd_of_dvd_pow h2) (not_dvd_two_of_ne_two hp hp2)
    · exact hw

/-- An odd prime dividing an element of the cycle divides an odd element:
halving keeps the odd prime factor and lowers the absolute value. -/
theorem exists_odd_dvd_of_dvd {X : ℕ → ℤ} {n : ℕ} (h : IsNonzeroTCycleTraversal X n)
    {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) :
    ∀ m : ℕ, ∀ j < n, (X j).natAbs = m → (p : ℤ) ∣ X j →
      ∃ i < n, X i % 2 = 1 ∧ (p : ℤ) ∣ X i := by
  have hpz := Nat.prime_iff_prime_int.1 hp
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro j hj hm hd
    by_cases hodd : X j % 2 = 1
    · exact ⟨j, hj, hodd, hd⟩
    · have he : X j % 2 = 0 := by omega
      have hstep : X (j + 1) = X j / 2 := by
        rw [h.2.2.1 j hj]
        simp [collatzTZ, he]
      have hxj : X j ≠ 0 := h.2.1 j (Nat.le_of_lt hj)
      have hdbl : X j = 2 * X (j + 1) := by omega
      have hd1 : (p : ℤ) ∣ X (j + 1) := by
        rw [hdbl] at hd
        rcases hpz.dvd_or_dvd hd with h2 | hw
        · exact absurd h2 (not_dvd_two_of_ne_two hp hp2)
        · exact hw
      have hlt : (X (j + 1)).natAbs < m := by
        rw [← hm]
        omega
      by_cases hjn : j + 1 < n
      · exact ih _ hlt (j + 1) hjn rfl hd1
      · have hjn' : j + 1 = n := by omega
        have hx0 : X 0 = X (j + 1) := by rw [hjn', h.2.2.2]
        exact ih _ hlt 0 h.1 (by rw [hx0]) (by rw [hx0]; exact hd1)

/-- Clause (iii), the gloss: the odd prime support is closed under the
odd-part-of-(3y + 1) step, in both directions. -/
theorem support_closure_oddPart {X : ℕ → ℤ} {n : ℕ} (h : IsNonzeroTCycleTraversal X n)
    {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) :
    (∃ y ∈ oddElements X n, (p : ℤ) ∣ oddPartZ (3 * y + 1)) ↔ oddPrimeSupport X n p := by
  simp only [dvd_oddPartZ_iff hp hp2]
  rw [support_closure_odd h hp hp2]
  constructor
  · rintro ⟨y, hy, hd⟩
    obtain ⟨j, hj, -, rfl⟩ := mem_oddElements.1 hy
    exact ⟨j, hj, hd⟩
  · rintro ⟨j, hj, hd⟩
    obtain ⟨i, hi, hodd, hdi⟩ := exists_odd_dvd_of_dvd h hp hp2 _ j hj rfl hd
    exact ⟨X i, mem_oddElements.2 ⟨i, hi, hodd, rfl⟩, hdi⟩

/-! The claim -/

/-- L77: the integer product identity, the valuation balance at odd primes
and at 2, and support closure, over every nonzero T-cycle traversal. -/
theorem claim : statement :=
  ⟨fun _ _ h => prod_identity h,
    fun _ _ h =>
      ⟨fun _ hp hp2 => valuation_balance_odd h hp hp2, valuation_balance_two h,
        fun _ hy => Int.odd_iff.2 (oddElements_odd hy)⟩,
    fun _ _ h _ hp hp2 => ⟨support_closure_odd h hp hp2, support_closure_oddPart h hp hp2⟩⟩

end Collatz.L77
