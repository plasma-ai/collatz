/-
Collatz/G0Cycles/L2760_MixedReturnClosure/Proof.lean -- proof of claim
L2760.

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Composition: `u_k Q_k = 3^(S_k) u_0 + N_k` along any run of the maps
  `R_(t_j)` (`comp`), so a closing sequence satisfies `u_0 D = N_m`
  (`closing_mul`); `D` is odd, hence nonzero, and `N_m > 0`, so a closing
  sequence forces `D > 0` and `u_0 = N_m/D`, and conversely `D > 0` gives the
  closing sequence `(3^(S_j) N_m/D + N_j)/Q_j` (`exists_closing`).
* Valuations: for every word `N_m = 2^(t_0+5) * odd` (`Nseq_form`), since
  the later terms of `N_m` carry the denominator exponents `Q_k`. Every
  phase of a closing sequence is the initial value of the rotated word
  (`core`, through the periodic extension `per_step`), so
  `u_j = 2^(t_j+5) o/D'` with `o`, `D'` odd; this gives
  `v2(u_j) = t_j+5`, the odd numerator and denominator of `z_j`, and the
  residue, since `(3^(t_j) z_j + 1)/8 = u_(j+1)` has odd denominator
  (`part_c`).
* Integrality: `u_0 = N_m/D` is integral iff `D | N_m`; each next value has a
  power-of-two denominator by the affine formula and an odd denominator by
  the valuation, so it is integral (`part_d`).
* The integer cycle: an integral closing sequence lies in the cylinders of
  L2759 (`cyl_of_integral`), whose return paths (`Collatz.L2759.claim`)
  give exact odd-exponent row chains `Rch` for the physical numerators
  `n = 6U - 1`. The returns alternate between the low and the high path
  (`hchain`); after two traversals the chain returns to `6 u_0 - 1`. The
  resulting orbit has a minimal period, its exponent word is not a proper
  power (`period_of_word`: a power-period of the exponent word is a period
  of the orbit, since the rows have the unique cycle), and `6` divides every
  `n_i + 1` (`int_cycle`, `orbit_cycle`).
* The finite test: positivity of `D` bounds `T` by `13, 27, 41, 54, 68, 82`
  for `m = 1..6` (`pow_bound`); the enumeration of the words of letters
  `>= 11` below the bound is a structurally recursive Boolean check
  evaluated by the kernel (`chkWords`, `chk1`..`chk6`), sound by
  `chkWords_sound`, and `Pchk` is the test that `D <= 0` or `D` does not
  divide `N_m` (`part_f`).
* The controls: the numerators of the two rational cycles are explicit
  lists, and the kernel checks the rows, the exact exponents, the
  coprimality, the minimum, the primitive exponent word, the exponent
  sum, the gcd and the relation to `N_m/D` (`cycle_of_chk`, `yields_two`,
  `yields_three`).
-/
import Collatz.G0Cycles.L2760_MixedReturnClosure.Statement
import Collatz.G0Cycles.L2759_UnboundedSameStateReturns.Proof

namespace Collatz.L2760

/-! Composition of the maps and the closing equation -/

theorem wordSum_succ (t : ℕ → ℕ) (k : ℕ) : wordSum t (k + 1) = wordSum t k + t k := by
  simp [wordSum, Finset.sum_range_succ]

theorem Qseq_eq (t : ℕ → ℕ) (k : ℕ) : Qseq t k = 2 ^ (wordSum t k + 8 * k) := by
  induction k with
  | zero => simp [Qseq, wordSum]
  | succ k ih =>
    rw [Qseq, ih, ← pow_add, wordSum_succ]
    congr 1
    ring

theorem Qseq_pos (t : ℕ → ℕ) (k : ℕ) : 0 < Qseq t k := by
  rw [Qseq_eq]; positivity

theorem Nseq_pos (t : ℕ → ℕ) {k : ℕ} (hk : 1 ≤ k) : 0 < Nseq t k := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  rw [Nseq]
  have : 0 < 2 ^ (t j + 5) * Qseq t j := by have := Qseq_pos t j; positivity
  omega

/-- Composition of the maps `R_(t_j)`. -/
theorem comp (t : ℕ → ℕ) (u : ℕ → ℚ) (k : ℕ)
    (h : ∀ j < k, u (j + 1) = Collatz.L2759.R (t j) (u j)) :
    u k * (Qseq t k : ℚ) = 3 ^ wordSum t k * u 0 + Nseq t k := by
  induction k with
  | zero => simp [Qseq, Nseq, wordSum]
  | succ k ih =>
    have ih' := ih (fun j hj => h j (by omega))
    rw [h k (by omega), Qseq, Nseq, wordSum_succ]
    unfold Collatz.L2759.R
    push_cast
    rw [pow_add]
    field_simp
    linear_combination (3 ^ t k * 2 ^ 3 : ℚ) * ih'

theorem Dval_odd (t : ℕ → ℕ) {m : ℕ} (hm : 1 ≤ m) : Odd (Dval t m) := by
  unfold Dval
  have h2 : Even ((2 : ℤ) ^ (wordSum t m + 8 * m)) :=
    Int.even_pow.mpr ⟨even_two, by omega⟩
  exact h2.sub_odd (Odd.pow (by decide))

theorem Dval_ne_zero (t : ℕ → ℕ) {m : ℕ} (hm : 1 ≤ m) : Dval t m ≠ 0 := by
  have := Dval_odd t hm
  rintro h
  rw [h] at this
  exact absurd this (by decide)

theorem Dval_cast (t : ℕ → ℕ) (m : ℕ) :
    (Dval t m : ℚ) = (Qseq t m : ℚ) - 3 ^ wordSum t m := by
  rw [Qseq_eq]; unfold Dval; push_cast; ring

theorem closing_mul (t : ℕ → ℕ) {m : ℕ} {u : ℕ → ℚ} (h : Closing t m u) :
    u 0 * (Dval t m : ℚ) = Nseq t m := by
  have := comp t u m (fun j hj => (h.1 j hj).2)
  rw [h.2] at this
  rw [Dval_cast]
  linear_combination this

theorem closing_zero (t : ℕ → ℕ) {m : ℕ} {u : ℕ → ℚ} (hm : 1 ≤ m) (h : Closing t m u) :
    u 0 = (Nseq t m : ℚ) / (Dval t m : ℚ) := by
  have hD : (Dval t m : ℚ) ≠ 0 := by exact_mod_cast Dval_ne_zero t hm
  rw [eq_div_iff hD]
  exact closing_mul t h

theorem Dval_pos_of_closing (t : ℕ → ℕ) {m : ℕ} {u : ℕ → ℚ} (hm : 1 ≤ m) (h : Closing t m u) :
    0 < Dval t m := by
  have h0 : 0 < u 0 := (h.1 0 (by omega)).1
  have hN : (0 : ℚ) < Nseq t m := by exact_mod_cast Nseq_pos t hm
  have := closing_mul t h
  rw [← this] at hN
  have : (0 : ℚ) < Dval t m := pos_of_mul_pos_right hN h0.le
  exact_mod_cast this

/-- The closing sequence determined by `D > 0`. -/
theorem exists_closing (t : ℕ → ℕ) {m : ℕ} (hm : 1 ≤ m) (hD : 0 < Dval t m) :
    ∃ u, Closing t m u := by
  have hDq : (0 : ℚ) < Dval t m := by exact_mod_cast hD
  have hNq : (0 : ℚ) < Nseq t m := by exact_mod_cast Nseq_pos t hm
  refine ⟨fun j => (3 ^ wordSum t j * ((Nseq t m : ℚ) / Dval t m) + Nseq t j) / Qseq t j, ?_, ?_⟩
  · intro j _
    have hQ : (0 : ℚ) < Qseq t j := by exact_mod_cast Qseq_pos t j
    refine ⟨by positivity, ?_⟩
    beta_reduce
    unfold Collatz.L2759.R
    rw [Qseq, Nseq, wordSum_succ]
    push_cast
    rw [pow_add]
    field_simp
    ring
  · have hDc := Dval_cast t m
    have h0 : wordSum t 0 = 0 := by simp [wordSum]
    simp only [h0, pow_zero, Qseq, Nseq, Nat.cast_zero,
      add_zero, Nat.cast_one, div_one, one_mul]
    have hQp : (0 : ℚ) < Qseq t m := by exact_mod_cast Qseq_pos t m
    rw [div_eq_iff hQp.ne']
    field_simp
    rw [hDc]
    ring

/-! Valuations of the cyclic numerators -/

theorem Qseq_dvd (s : ℕ → ℕ) {k : ℕ} (hk : 1 ≤ k) : 2 ^ (s 0 + 8) ∣ Qseq s k := by
  rw [Qseq_eq]
  apply pow_dvd_pow
  have : s 0 ≤ wordSum s k := by
    unfold wordSum
    exact Finset.single_le_sum (f := s) (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr (by omega))
  omega

theorem Nseq_form (s : ℕ → ℕ) {k : ℕ} (hk : 1 ≤ k) :
    ∃ o, Odd o ∧ Nseq s k = 2 ^ (s 0 + 5) * o := by
  induction k, hk using Nat.le_induction with
  | base => exact ⟨1, odd_one, by simp [Nseq, Qseq]⟩
  | succ k hk ih =>
    obtain ⟨o, ho, hN⟩ := ih
    obtain ⟨c, hc⟩ := Qseq_dvd s hk
    refine ⟨3 ^ s k * o + 2 ^ (s k + 8) * c, ?_, ?_⟩
    · exact ((Odd.pow (by decide : Odd 3)).mul ho).add_even
        (Even.mul_right (Nat.even_pow.mpr ⟨even_two, by omega⟩) _)
    · rw [Nseq, hN, hc]
      ring

theorem odd_div (o : ℕ) (D : ℤ) (ho : Odd o) (hD : Odd D) :
    Odd (((o : ℚ) / (D : ℚ)).num) ∧ Odd (((o : ℚ) / (D : ℚ)).den) := by
  have hD0 : D ≠ 0 := by rintro rfl; exact absurd hD (by decide)
  have h : ((o : ℚ) / (D : ℚ)) = Rat.divInt (o : ℤ) D := by
    rw [Rat.divInt_eq_div]; push_cast; rfl
  rw [h]
  have key : ∀ (a b : ℤ), a ∣ b → Odd b → Odd a := fun a b ⟨c, hc⟩ hb => by
    rw [hc] at hb; exact (Int.odd_mul.mp hb).1
  constructor
  · have ho' : Odd (o : ℤ) := by exact_mod_cast ho
    exact key _ _ (Rat.num_dvd (o : ℤ) hD0) ho'
  · have := key _ _ (Rat.den_dvd (o : ℤ) D) hD
    exact_mod_cast this

/-! Periodic extension of a closing sequence and the cyclic values -/

theorem closing_mod {t : ℕ → ℕ} {m : ℕ} {u : ℕ → ℚ} (h : Closing t m u) :
    ∀ k ≤ m, u k = u (k % m) := by
  intro k hk
  rcases Nat.lt_or_ge k m with hlt | hge
  · rw [Nat.mod_eq_of_lt hlt]
  · have : k = m := by omega
    subst this
    rw [h.2, Nat.mod_self]

theorem succ_mod_of_lt (k m : ℕ) (hlt : k % m + 1 < m) : (k + 1) % m = k % m + 1 := by
  have hk : k + 1 = m * (k / m) + (k % m + 1) := by linarith [Nat.div_add_mod k m]
  rw [hk, Nat.mul_add_mod, Nat.mod_eq_of_lt hlt]

theorem succ_mod_of_eq (k m : ℕ) (heq : k % m + 1 = m) : (k + 1) % m = 0 := by
  have hk : k + 1 = m * (k / m) + (k % m + 1) := by linarith [Nat.div_add_mod k m]
  rw [hk, Nat.mul_add_mod, heq, Nat.mod_self]

theorem per_step {t : ℕ → ℕ} {m : ℕ} {u : ℕ → ℚ} (h : Closing t m u) (hm : 1 ≤ m) (k : ℕ) :
    0 < u (k % m) ∧
      u ((k + 1) % m) = Collatz.L2759.R (t (k % m)) (u (k % m)) := by
  have hr : k % m < m := Nat.mod_lt _ hm
  refine ⟨(h.1 _ hr).1, ?_⟩
  have e := (h.1 _ hr).2
  by_cases hlt : k % m + 1 < m
  · rw [succ_mod_of_lt k m hlt]; exact e
  · have heq : k % m + 1 = m := by omega
    rw [succ_mod_of_eq k m heq]
    calc u 0 = u m := h.2.symm
      _ = u (k % m + 1) := by rw [heq]
      _ = _ := e

theorem core {t : ℕ → ℕ} {m : ℕ} {u : ℕ → ℚ} (h : Closing t m u) (hm : 1 ≤ m) (k : ℕ) :
    ∃ z : ℚ, u (k % m) = 2 ^ (t (k % m) + 5) * z ∧ Odd z.num ∧ Odd z.den ∧
      Odd (u (k % m)).den := by
  have hv : Closing (fun i => t ((i + k) % m)) m (fun i => u ((i + k) % m)) := by
    refine ⟨fun j _ => ?_, ?_⟩
    · have := per_step h hm (j + k)
      refine ⟨this.1, ?_⟩
      have e : j + 1 + k = j + k + 1 := by omega
      simp only [e]
      exact this.2
    · simp only [Nat.add_mod_left, zero_add]
  have h0 := closing_zero _ hm hv
  obtain ⟨o, ho, hN⟩ := Nseq_form (fun i => t ((i + k) % m)) hm
  have hD := Dval_odd (fun i => t ((i + k) % m)) hm
  obtain ⟨hn, hd⟩ := odd_div o _ ho hD
  simp only [zero_add] at h0 hN
  refine ⟨(o : ℚ) / (Dval (fun i => t ((i + k) % m)) m : ℚ), ?_, hn, hd, ?_⟩
  · rw [h0, hN]; push_cast; ring
  · have e1 : u (k % m) = 2 ^ (t (k % m) + 5) * ((o : ℚ) / (Dval (fun i => t ((i + k) % m)) m : ℚ)) := by
      rw [h0, hN]; push_cast; ring
    rw [e1]
    have := Rat.mul_den_dvd ((2 : ℚ) ^ (t (k % m) + 5))
      ((o : ℚ) / (Dval (fun i => t ((i + k) % m)) m : ℚ))
    have h2 : ((2 : ℚ) ^ (t (k % m) + 5)).den = 1 := by
      have : ((2 : ℚ) ^ (t (k % m) + 5)) = ((2 ^ (t (k % m) + 5) : ℕ) : ℚ) := by push_cast; rfl
      rw [this, Rat.den_natCast]
    rw [h2, one_mul] at this
    exact Odd.of_dvd_nat hd this

/-! Valuation, residue and integrality clauses -/

theorem padicValRat_odd (z : ℚ) (hn : Odd z.num) (hd : Odd z.den) : padicValRat 2 z = 0 := by
  unfold padicValRat
  have h1 : padicValInt 2 z.num = 0 := by
    apply padicValInt.eq_zero_of_not_dvd
    intro h
    have := even_iff_two_dvd.mpr h
    exact (Int.not_even_iff_odd.mpr hn) this
  have h2 : padicValNat 2 z.den = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    intro h
    have := Nat.odd_iff.mp hd
    omega
  rw [h1, h2]; simp

theorem part_c {t : ℕ → ℕ} {m : ℕ} {u : ℕ → ℚ} (h : Closing t m u) (hm : 1 ≤ m) :
    ∀ j < m, padicValRat 2 (u j) = ((t j + 5 : ℕ) : ℤ) ∧
      ∃ z : ℚ, u j = 2 ^ (t j + 5) * z ∧ Odd z.num ∧ Odd z.den ∧
        Odd (((3 : ℚ) ^ t j * z + 1) / 8).den := by
  intro j hj
  have hjm : u j = u (j % m) := closing_mod h j hj.le
  obtain ⟨z, hz, hn, hd, _⟩ := core h hm j
  rw [← hjm] at hz
  have hjm' : j % m = j := Nat.mod_eq_of_lt hj
  rw [hjm'] at hz
  refine ⟨?_, z, hz, hn, hd, ?_⟩
  · have hz0 : z ≠ 0 := by
      rintro rfl
      simp at hn
    rw [hz, padicValRat.mul (by positivity) hz0, padicValRat_odd z hn hd, padicValRat.pow (q := 2)]
    have h22 : padicValRat 2 (2 : ℚ) = 1 := by simpa using padicValRat.self (p := 2) (by norm_num)
    rw [h22]; push_cast; ring
  · have e1 : (((3 : ℚ) ^ t j * z + 1) / 8) = u (j + 1) := by
      rw [(h.1 j hj).2, hz]
      unfold Collatz.L2759.R
      rw [pow_add (2 : ℚ) (t j) 8, pow_add (2 : ℚ) (t j) 5]
      field_simp
      ring
    rw [e1, closing_mod h (j + 1) hj]
    exact (core h hm (j + 1)).choose_spec.2.2.2

theorem den_dvd_pow {a : ℤ} {k : ℕ} (x : ℚ) (hx : x = ((a : ℚ) / ((2 : ℚ) ^ k))) :
    x.den ∣ 2 ^ k := by
  have h : x = Rat.divInt a ((2 ^ k : ℕ) : ℤ) := by
    rw [hx, Rat.divInt_eq_div]; push_cast; rfl
  have := Rat.den_dvd a ((2 ^ k : ℕ) : ℤ)
  rw [← h] at this
  exact_mod_cast this

theorem part_d {t : ℕ → ℕ} {m : ℕ} {u : ℕ → ℚ} (h : Closing t m u) (hm : 1 ≤ m) :
    ((∀ j < m, (u j).den = 1) ↔ Dval t m ∣ (Nseq t m : ℤ)) := by
  have hmul := closing_mul t h
  constructor
  · intro hall
    have h0 := hall 0 (by omega)
    have hu0 : u 0 = (((u 0).num : ℤ) : ℚ) := (Rat.coe_int_num_of_den_eq_one h0).symm
    refine ⟨(u 0).num, ?_⟩
    have : ((Nseq t m : ℤ) : ℚ) = ((Dval t m * (u 0).num : ℤ) : ℚ) := by
      push_cast
      rw [← hmul]
      nth_rewrite 1 [hu0]
      ring
    exact_mod_cast this
  · rintro ⟨c, hc⟩ 
    have hDq : (Dval t m : ℚ) ≠ 0 := by exact_mod_cast Dval_ne_zero t hm
    have hu0 : u 0 = (c : ℚ) := by
      have hc' : (Nseq t m : ℚ) = Dval t m * c := by exact_mod_cast hc
      rw [closing_zero t hm h, hc']; field_simp
    intro j
    induction j with
    | zero => intro _; rw [hu0]; exact Rat.den_intCast c
    | succ j ih =>
      intro hj
      have hdj := ih (by omega)
      have hu : u j = (((u j).num : ℤ) : ℚ) := (Rat.coe_int_num_of_den_eq_one hdj).symm
      have hodd : Odd (u (j + 1)).den := by
        have := (core h hm (j + 1)).choose_spec.2.2.2
        rwa [Nat.mod_eq_of_lt hj] at this
      have hdv : (u (j + 1)).den ∣ 2 ^ (t j + 8) := by
        apply den_dvd_pow (a := 3 ^ t j * (u j).num + 2 ^ (t j + 5))
        rw [(h.1 j (by omega)).2]
        unfold Collatz.L2759.R
        nth_rewrite 1 [hu]
        push_cast
        rw [pow_add (2 : ℚ) (t j) 8, pow_add (2 : ℚ) (t j) 5]
        field_simp
        ring
      have hcop : Nat.Coprime (u (j + 1)).den (2 ^ (t j + 8)) := by
        apply Nat.Coprime.pow_right
        apply Nat.Coprime.symm
        rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
        intro h2
        have := Nat.odd_iff.mp hodd
        omega
      exact Nat.Coprime.eq_one_of_dvd hcop hdv

/-! The odd Collatz map and exact row chains -/

/-- The odd Collatz map on positive integers. -/
def fmap (x : ℕ) : ℕ := (3 * x + 1) / 2 ^ padicValNat 2 (3 * x + 1)

/-- The exponent of a step. -/
def vexp (x : ℕ) : ℕ := padicValNat 2 (3 * x + 1)

/-- The shifted value `U` of `x = 6U - 1` is positive. -/
def Good (x : ℕ) : Prop := ∃ U : ℕ, 1 ≤ U ∧ x + 1 = 6 * U

/-- `L` steps from `x` reach `y` through good values with odd exponents. -/
def Rch (x y L : ℕ) : Prop :=
  fmap^[L] x = y ∧ (∀ s ≤ L, Good (fmap^[s] x)) ∧ ∀ s < L, Odd (vexp (fmap^[s] x))

theorem fmap_eq {x e y : ℕ} (h : 3 * x + 1 = 2 ^ e * y) (hy : Odd y) :
    fmap x = y ∧ vexp x = e := by
  have hy0 : y ≠ 0 := by rintro rfl; simp at hy
  have hv : padicValNat 2 (3 * x + 1) = e := by
    rw [h, padicValNat.mul (by positivity) hy0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by intro h2; have := Nat.odd_iff.mp hy; omega)]
    rfl
  refine ⟨?_, hv⟩
  unfold fmap
  rw [hv, h]
  exact Nat.mul_div_cancel_left _ (by positivity)

theorem row_step {U V x y : ℕ} (hr : Collatz.L2759.Row U V) (hx : x + 1 = 6 * U) (hy : y + 1 = 6 * V) :
    ∃ e, Odd e ∧ 3 * x + 1 = 2 ^ e * y := by
  obtain ⟨hV, k, hk⟩ := hr
  refine ⟨1 + 2 * k, ⟨k, by ring⟩, ?_⟩
  have hP : 2 * 4 ^ k = 2 ^ (1 + 2 * k) := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]; ring
  have h4 : 1 ≤ 4 ^ k := Nat.one_le_pow _ _ (by norm_num)
  zify [h4] at hk
  have hP' : (2 : ℤ) * 4 ^ k = 2 ^ (1 + 2 * k) := by exact_mod_cast hP
  have hx' : (x : ℤ) = 6 * U - 1 := by omega
  have hy' : (y : ℤ) = 6 * V - 1 := by omega
  zify
  rw [hx', hy']
  linear_combination (-2) * hk - hP'

theorem rows_rch (z : ℕ → ℕ) (t : ℕ) (h0 : 1 ≤ z 0)
    (h : ∀ i < t, Collatz.L2759.Row (z i) (z (i + 1))) :
    Rch (6 * z 0 - 1) (6 * z t - 1) t := by
  have hpos : ∀ i ≤ t, 1 ≤ z i := by
    intro i hi
    cases i with
    | zero => exact h0
    | succ i => exact (h i (by omega)).1
  have key : ∀ s ≤ t, fmap^[s] (6 * z 0 - 1) = 6 * z s - 1 := by
    intro s
    induction s with
    | zero => intro _; rfl
    | succ s ih =>
      intro hs
      rw [Function.iterate_succ_apply', ih (by omega)]
      obtain ⟨e, he, hh⟩ := row_step (h s (by omega)) (x := 6 * z s - 1) (y := 6 * z (s + 1) - 1)
        (by have := hpos s (by omega); omega) (by have := hpos (s + 1) (by omega); omega)
      exact (fmap_eq hh (by
        have := hpos (s + 1) (by omega)
        exact ⟨3 * z (s + 1) - 1, by omega⟩)).1
  refine ⟨key t le_rfl, fun s hs => ?_, fun s hs => ?_⟩
  · rw [key s hs]; exact ⟨z s, hpos s hs, by have := hpos s hs; omega⟩
  · rw [key s hs.le]
    obtain ⟨e, he, hh⟩ := row_step (h s hs) (x := 6 * z s - 1) (y := 6 * z (s + 1) - 1)
      (by have := hpos s hs.le; omega) (by have := hpos (s + 1) (by omega); omega)
    have := (fmap_eq hh (by
        have := hpos (s + 1) (by omega)
        exact ⟨3 * z (s + 1) - 1, by omega⟩)).2
    rw [this]
    exact he

theorem Rch.trans {x y w a b : ℕ} (h1 : Rch x y a) (h2 : Rch y w b) : Rch x w (a + b) := by
  obtain ⟨e1, g1, o1⟩ := h1
  obtain ⟨e2, g2, o2⟩ := h2
  refine ⟨?_, fun s hs => ?_, fun s hs => ?_⟩
  · rw [add_comm, Function.iterate_add_apply, e1, e2]
  · by_cases hsa : s ≤ a
    · exact g1 s hsa
    · obtain ⟨s', rfl⟩ : ∃ s', s = a + s' := ⟨s - a, by omega⟩
      rw [add_comm, Function.iterate_add_apply, e1]
      exact g2 s' (by omega)
  · by_cases hsa : s < a
    · exact o1 s hsa
    · obtain ⟨s', rfl⟩ : ∃ s', s = a + s' := ⟨s - a, by omega⟩
      rw [add_comm, Function.iterate_add_apply, e1]
      exact o2 s' (by omega)

/-! Orbits, primitive periods and the integer cycle -/

theorem period_of_word (X e : ℕ → ℕ) (p d : ℕ) (hp : 0 < p) (hXp : ∀ i, X (i + p) = X i)
    (hrow : ∀ i, 3 * X i + 1 = 2 ^ e i * X (i + 1)) (hodd : ∀ i, Odd (e i))
    (he : ∀ i, e (i + d) = e i) : ∀ i, X (i + d) = X i := by
  have hz : ∀ i, 3 * ((X (i + d) : ℤ) - X i) = 2 ^ e i * ((X (i + 1 + d) : ℤ) - X (i + 1)) := by
    intro i
    have h1 := hrow i
    have h2 := hrow (i + d)
    rw [he i] at h2
    have e1 : i + d + 1 = i + 1 + d := by omega
    rw [e1] at h2
    have h1' : (3 * (X i : ℤ) + 1) = 2 ^ e i * X (i + 1) := by exact_mod_cast h1
    have h2' : (3 * (X (i + d) : ℤ) + 1) = 2 ^ e i * X (i + 1 + d) := by exact_mod_cast h2
    linear_combination h2' - h1'
  have hiter : ∀ s i, (2 : ℤ) ^ (∑ k ∈ Finset.range s, e (i + k)) *
      ((X (i + s + d) : ℤ) - X (i + s)) = 3 ^ s * ((X (i + d) : ℤ) - X i) := by
    intro s
    induction s with
    | zero => intro i; simp
    | succ s ih =>
      intro i
      rw [Finset.sum_range_succ, pow_add, pow_succ, show i + (s + 1) = i + s + 1 by omega]
      have := hz (i + s)
      have ih' := ih i
      linear_combination 3 * ih' - (2 : ℤ) ^ (∑ k ∈ Finset.range s, e (i + k)) * this
  intro i
  have h := hiter p i
  have e3 : X (i + p + d) = X (i + d) := by
    rw [show i + p + d = (i + d) + p by omega, hXp]
  rw [e3, hXp] at h
  have hS : 1 ≤ ∑ k ∈ Finset.range p, e (i + k) := by
    have : e (i + 0) ≤ ∑ k ∈ Finset.range p, e (i + k) :=
      Finset.single_le_sum (f := fun k => e (i + k)) (fun _ _ => Nat.zero_le _)
        (Finset.mem_range.mpr hp)
    have := (hodd (i + 0)).pos
    omega
  have hev : Even ((2 : ℤ) ^ (∑ k ∈ Finset.range p, e (i + k))) :=
    Int.even_pow.mpr ⟨even_two, by omega⟩
  have hod : Odd ((2 : ℤ) ^ (∑ k ∈ Finset.range p, e (i + k)) - 3 ^ p) :=
    hev.sub_odd (Odd.pow (by decide))
  have h0 : ((2 : ℤ) ^ (∑ k ∈ Finset.range p, e (i + k)) - 3 ^ p) * ((X (i + d) : ℤ) - X i) = 0 := by
    linear_combination h
  have hne : ((2 : ℤ) ^ (∑ k ∈ Finset.range p, e (i + k)) - 3 ^ p) ≠ 0 := by
    intro h00; rw [h00] at hod; exact absurd hod (by decide)
  have := (mul_eq_zero.mp h0).resolve_left hne
  omega

theorem good_odd {x : ℕ} (h : Good x) : Odd x ∧ 1 < x := by
  obtain ⟨U, hU, hx⟩ := h
  exact ⟨⟨3 * U - 1, by omega⟩, by omega⟩

theorem orbit_cycle (x0 L : ℕ) (hL : 1 ≤ L) (h : Rch x0 x0 L) :
    ∃ p : ℕ, 0 < p ∧ LiteralUnitCycle 1 p (fun i => fmap^[i] x0) (fun i => vexp (fmap^[i] x0)) ∧
      (∀ i, Odd (vexp (fmap^[i] x0))) ∧ 6 ≤ CycleGcd 1 p (fun i => fmap^[i] x0) := by
  classical
  obtain ⟨hfix, hg, ho⟩ := h
  have hper : Function.Periodic (fun i => fmap^[i] x0) L := by
    intro i
    show fmap^[i + L] x0 = fmap^[i] x0
    rw [Function.iterate_add_apply, hfix]
  have hGood : ∀ i, Good (fmap^[i] x0) := by
    intro i
    have := hper.map_mod_nat i
    beta_reduce at this
    rw [← this]
    exact hg _ (Nat.mod_lt _ hL).le
  have hOdd : ∀ i, Odd (vexp (fmap^[i] x0)) := by
    intro i
    have := hper.map_mod_nat i
    beta_reduce at this
    rw [← this]
    exact ho _ (Nat.mod_lt _ hL)
  have hrow : ∀ i, 3 * fmap^[i] x0 + 1 = 2 ^ vexp (fmap^[i] x0) * fmap^[i + 1] x0 := by
    intro i
    rw [Function.iterate_succ_apply']
    unfold fmap vexp
    exact (Nat.mul_div_cancel' (pow_padicValNat_dvd)).symm
  have hex : ∃ p, 0 < p ∧ Function.Periodic (fun i => fmap^[i] x0) p := ⟨L, hL, hper⟩
  obtain ⟨hp0, hpp⟩ := Nat.find_spec hex
  have hmin := fun d => @Nat.find_min _ _ hex d
  refine ⟨Nat.find hex, hp0, ⟨by norm_num, odd_one, hp0, fun i => ⟨hpp i, ?_⟩, fun i => ?_, ?_⟩,
    hOdd, ?_⟩
  · show vexp (fmap^[i + Nat.find hex] x0) = vexp (fmap^[i] x0)
    rw [show fmap^[i + Nat.find hex] x0 = fmap^[i] x0 from hpp i]
  · obtain ⟨hoX, h1X⟩ := good_odd (hGood i)
    exact ⟨hoX, h1X, Nat.coprime_one_right _, hrow i |>.trans (by rfl) |> fun h => by simpa using h⟩
  · intro d hd hdp _
    by_contra hcon
    push Not at hcon
    have := period_of_word (fun i => fmap^[i] x0) (fun i => vexp (fmap^[i] x0)) (Nat.find hex) d hp0
      hpp (fun i => by simpa using hrow i) hOdd (fun i => hcon i)
    exact hmin d hdp ⟨hd, this⟩
  · have h6 : ∀ i, 6 ∣ fmap^[i] x0 + 1 := by
      intro i
      obtain ⟨U, _, hU⟩ := hGood i
      exact ⟨U, hU⟩
    have hd : 6 ∣ CycleGcd 1 (Nat.find hex) (fun i => fmap^[i] x0) :=
      Finset.dvd_gcd fun i _ => h6 i
    refine Nat.le_of_dvd ?_ hd
    apply Nat.pos_of_ne_zero
    intro h0
    unfold CycleGcd at h0
    rw [Finset.gcd_eq_zero_iff] at h0
    have := h0 0 (Finset.mem_range.mpr hp0)
    omega

/-! Integral closing sequences lie in the cylinders of L2759 -/

theorem nat_of_den (q : ℚ) (hq : 0 < q) (hd : q.den = 1) : ∃ c : ℕ, q = c ∧ 1 ≤ c := by
  have h1 : q = (q.num : ℚ) := (Rat.coe_int_num_of_den_eq_one hd).symm
  have hn : 0 < q.num := Rat.num_pos.mpr hq
  refine ⟨q.num.toNat, ?_, by omega⟩
  calc q = (q.num : ℚ) := h1
    _ = ((q.num.toNat : ℤ) : ℚ) := by rw [Int.toNat_of_nonneg hn.le]
    _ = (q.num.toNat : ℚ) := Int.cast_natCast _

theorem cyl_of_integral {t : ℕ → ℕ} {m : ℕ} {u : ℕ → ℚ} (h : Closing t m u) (hm : 1 ≤ m)
    (j : ℕ) (hj : j < m) (c c' : ℕ) (hc : u j = c) (hc1 : 1 ≤ c)
    (hc' : (c' : ℚ) = Collatz.L2759.R (t j) c) :
    Collatz.L2759.Cyl (t j) c := by
  obtain ⟨_, z, hz, hn, hd, _⟩ := part_c h hm j hj
  rw [hc] at hz
  have hzden : z.den = 1 := by
    have hdv : z.den ∣ 2 ^ (t j + 5) := by
      apply den_dvd_pow (a := (c : ℤ))
      push_cast; rw [hz]; field_simp
    have hcop : Nat.Coprime z.den (2 ^ (t j + 5)) := by
      apply Nat.Coprime.pow_right
      apply Nat.Coprime.symm
      rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
      intro h2
      have := Nat.odd_iff.mp hd
      omega
    exact Nat.Coprime.eq_one_of_dvd hcop hdv
  have hzw : z = (z.num : ℚ) := (Rat.coe_int_num_of_den_eq_one hzden).symm
  have hw : 0 < z.num := by
    have : (0 : ℚ) < z := by
      have hc0 : (0 : ℚ) < c := by exact_mod_cast hc1
      rw [hz] at hc0
      exact pos_of_mul_pos_right hc0 (by positivity)
    exact Rat.num_pos.mpr this
  obtain ⟨zn, hzn⟩ : ∃ zn : ℕ, z.num = zn := ⟨z.num.toNat, (Int.toNat_of_nonneg hw.le).symm⟩
  rw [hzn] at hzw hn
  simp only [Int.cast_natCast] at hzw
  have hcz : c = 2 ^ (t j + 5) * zn := by
    have : (c : ℚ) = 2 ^ (t j + 5) * zn := by rw [hz, hzw]
    exact_mod_cast this
  have h8 : 8 * c' = 3 ^ t j * zn + 1 := by
    have : (8 * c' : ℚ) = 3 ^ t j * zn + 1 := by
      rw [hc']
      unfold Collatz.L2759.R
      rw [hz, hzw]
      rw [pow_add (2 : ℚ) (t j) 8, pow_add (2 : ℚ) (t j) 5]
      field_simp
      ring
    exact_mod_cast this
  refine ⟨zn, ?_, ?_, hcz⟩
  · exact_mod_cast hn
  · generalize 3 ^ t j * zn = A at h8
    omega

/-! The integer cycle from the closing sequence -/

/-- `x = 6U - 1` for the low value `U`. -/
def lo (c : ℕ) : ℕ := 6 * c - 1

/-- `x = 6U - 1` for the high value `U = 256 c - 32`. -/
def hi (c : ℕ) : ℕ := 6 * (256 * c - 32) - 1

theorem return_rch {t c c' : ℕ} (hc : 1 ≤ c) (h : Collatz.L2759.FirstReturn t c c') :
    Rch (lo c) (hi c') t ∧ Rch (hi c) (lo c') t := by
  obtain ⟨x, y, hx0, hy0, hrows, _, hyt, hcr⟩ := h
  have hxt : x t + 32 = 256 * c' := by
    have := hcr.2.1
    rw [hyt] at this
    omega
  have hx := rows_rch x t (by omega) (fun i hi => (hrows i hi).1)
  have hy := rows_rch y t (by omega) (fun i hi => (hrows i hi).2)
  constructor
  · have e1 : 6 * x 0 - 1 = lo c := by unfold lo; rw [hx0]
    have e2 : 6 * x t - 1 = hi c' := by unfold hi; omega
    rw [e1, e2] at hx
    exact hx
  · have e1 : 6 * y 0 - 1 = hi c := by unfold hi; omega
    have e2 : 6 * y t - 1 = lo c' := by unfold lo; rw [hyt]
    rw [e1, e2] at hy
    exact hy

theorem int_cycle {t : ℕ → ℕ} {m : ℕ} {u : ℕ → ℚ} (h : Closing t m u) (hw : WordOK t m)
    (hall : ∀ j < m, (u j).den = 1) :
    ∃ (K : ℕ) (n e : ℕ → ℕ), LiteralUnitCycle 1 K n e ∧ (∀ i, Odd (e i)) ∧
      6 ≤ CycleGcd 1 K n ∧ 2 * 1 < CycleGcd 1 K n ∧ ((n 0 : ℚ) + 1 = 6 * u 0) := by
  have hm := hw.1
  have hpos : ∀ k, 0 < u (k % m) := fun k => (h.1 _ (Nat.mod_lt _ hm)).1
  have hex : ∀ k, ∃ c : ℕ, u (k % m) = c ∧ 1 ≤ c := fun k =>
    nat_of_den _ (hpos k) (hall _ (Nat.mod_lt _ hm))
  choose c hc hc1 using hex
  have hret : ∀ k, Collatz.L2759.FirstReturn (t (k % m)) (c k) (c (k + 1)) := by
    intro k
    have hlt : k % m < m := Nat.mod_lt _ hm
    have hR : ((c (k + 1) : ℕ) : ℚ) = Collatz.L2759.R (t (k % m)) (c k) := by
      rw [← hc (k + 1), (per_step h hm k).2, hc k]
    have hcyl := cyl_of_integral h hm (k % m) hlt (c k) (c (k + 1)) (hc k) (hc1 k) hR
    obtain ⟨v, hv⟩ := Collatz.L2759.claim.1 (t (k % m)) (hw.2 _ hlt) (c k) hcyl
    have hv' : v = c (k + 1) := by
      have : (v : ℚ) = c (k + 1) := hv.2.2.trans hR.symm
      exact_mod_cast this
    rw [← hv']
    exact hv.2.1
  have hstep : ∀ k, (Even k → Rch (lo (c k)) (hi (c (k + 1))) (t (k % m))) ∧
      (¬ Even k → Rch (hi (c k)) (lo (c (k + 1))) (t (k % m))) := by
    intro k
    have := return_rch (hc1 k) (hret k)
    exact ⟨fun _ => this.1, fun _ => this.2⟩
  let pos : ℕ → ℕ := fun K => if Even K then lo (c K) else hi (c K)
  have hchain : ∀ K, Rch (lo (c 0)) (pos K) (∑ i ∈ Finset.range K, t (i % m)) := by
    intro K
    induction K with
    | zero =>
      refine ⟨rfl, fun s hs => ?_, fun s hs => absurd hs (Nat.not_lt_zero _)⟩
      rw [Finset.sum_range_zero] at hs
      have : s = 0 := by omega
      subst this
      show Good (lo (c 0))
      exact ⟨c 0, hc1 0, by unfold lo; have := hc1 0; omega⟩
    | succ K ih =>
      rw [Finset.sum_range_succ]
      refine Rch.trans ih ?_
      by_cases hK : Even K
      · have := (hstep K).1 hK
        simpa [pos, hK, Nat.even_add_one] using this
      · have := (hstep K).2 hK
        simpa [pos, hK, Nat.even_add_one] using this
  have h2m := hchain (2 * m)
  have hc2m : c (2 * m) = c 0 := by
    have hq : ((c (2 * m) : ℕ) : ℚ) = c 0 := by
      rw [← hc, ← hc, Nat.mul_mod_left, Nat.zero_mod]
    exact_mod_cast hq
  have hpe : pos (2 * m) = lo (c 0) := by
    simp [pos, hc2m]
  rw [hpe] at h2m
  have hL : 1 ≤ ∑ i ∈ Finset.range (2 * m), t (i % m) := by
    have : t (0 % m) ≤ ∑ i ∈ Finset.range (2 * m), t (i % m) :=
      Finset.single_le_sum (f := fun i => t (i % m)) (fun _ _ => Nat.zero_le _)
        (Finset.mem_range.mpr (by omega))
    have := hw.2 (0 % m) (Nat.mod_lt _ hm)
    omega
  obtain ⟨p, hp, hcyc, hodd, h6⟩ := orbit_cycle _ _ hL h2m
  refine ⟨p, _, _, hcyc, hodd, h6, by omega, ?_⟩
  show ((fmap^[0] (lo (c 0)) : ℕ) : ℚ) + 1 = 6 * u 0
  have h0 := hc 0
  rw [Nat.zero_mod] at h0
  rw [h0]
  simp only [Function.iterate_zero, id]
  unfold lo
  have := hc1 0
  have : 1 ≤ 6 * c 0 := by omega
  push_cast [Nat.cast_sub this]
  ring

/-! The finite enumeration -/

/-- Enumerate all words of `m` more letters `>= 11` with letter sum at most `B`
(extending the prefix `w`) and test `P` on each. -/
def chkWords (P : List ℕ → Bool) : ℕ → ℕ → List ℕ → Bool
  | 0, _, w => P w
  | m + 1, B, w =>
    (List.range' 11 (B + 1 - 11 - 11 * m)).all fun t => chkWords P m (B - t) (w ++ [t])

theorem sum_ge (ws : List ℕ) (h : ∀ x ∈ ws, 11 ≤ x) : 11 * ws.length ≤ ws.sum := by
  induction ws with
  | nil => simp
  | cons a ws ih =>
    have := ih (fun x hx => h x (by simp [hx]))
    have := h a (by simp)
    simp only [List.length_cons, List.sum_cons]
    omega

theorem chkWords_sound (P : List ℕ → Bool) :
    ∀ (m B : ℕ) (w : List ℕ), chkWords P m B w = true →
      ∀ ws : List ℕ, ws.length = m → (∀ x ∈ ws, 11 ≤ x) → ws.sum ≤ B → P (w ++ ws) = true := by
  intro m
  induction m with
  | zero =>
    intro B w h ws hl _ _
    have : ws = [] := List.length_eq_zero_iff.mp hl
    subst this
    simpa [chkWords] using h
  | succ m ih =>
    intro B w h ws hl h11 hs
    obtain ⟨t, ws', rfl⟩ : ∃ t ws', ws = t :: ws' := by
      cases ws with
      | nil => simp at hl
      | cons t ws' => exact ⟨t, ws', rfl⟩
    simp only [List.length_cons, Nat.add_right_cancel_iff] at hl
    simp only [List.sum_cons] at hs
    have ht : 11 ≤ t := h11 t (by simp)
    have hws' : 11 * m ≤ ws'.sum := by
      have := sum_ge ws' (fun x hx => h11 x (by simp [hx]))
      rw [hl] at this; omega
    simp only [chkWords, List.all_eq_true, List.mem_range'_1] at h
    have := h t (by omega)
    have := ih (B - t) (w ++ [t]) this ws' hl (fun x hx => h11 x (by simp [hx])) (by omega)
    simpa using this

/-! The kernel checks for m <= 6 -/

/-- One step of the numerator/denominator recurrence on pairs `(N, Q)`. -/
def stepNQ (p : ℕ × ℕ) (t : ℕ) : ℕ × ℕ := (3 ^ t * p.1 + 2 ^ (t + 5) * p.2, 2 ^ (t + 8) * p.2)

/-- The numerator `N_m` of a word given as a list. -/
def Nlist (w : List ℕ) : ℕ := (w.foldl stepNQ (0, 1)).1

/-- The test: either `D <= 0` or `D` does not divide `N_m`. -/
def Pchk (w : List ℕ) : Bool :=
  decide (2 ^ (w.sum + 8 * w.length) ≤ 3 ^ w.sum) ||
    decide (Nlist w % (2 ^ (w.sum + 8 * w.length) - 3 ^ w.sum) ≠ 0)

theorem chk1 : chkWords Pchk 1 13 [] = true := by decide +kernel
theorem chk2 : chkWords Pchk 2 27 [] = true := by decide +kernel
theorem chk3 : chkWords Pchk 3 41 [] = true := by decide +kernel
theorem chk4 : chkWords Pchk 4 54 [] = true := by decide +kernel
theorem chk5 : chkWords Pchk 5 68 [] = true := by decide +kernel
theorem chk6 : chkWords Pchk 6 82 [] = true := by decide +kernel

/-! Nondivisibility for m <= 6 -/

theorem foldl_range (t : ℕ → ℕ) (k : ℕ) :
    ((List.range k).map t).foldl stepNQ (0, 1) = (Nseq t k, Qseq t k) := by
  induction k with
  | zero => simp [Nseq, Qseq]
  | succ k ih =>
    rw [List.range_succ, List.map_append, List.foldl_append, ih]
    simp [stepNQ, Nseq, Qseq]

theorem pow_bound (m B : ℕ) (h : 2 ^ (B + 1 + 8 * m) < 3 ^ (B + 1)) :
    ∀ T, B + 1 ≤ T → 2 ^ (T + 8 * m) < 3 ^ T := by
  intro T hT
  induction T, hT using Nat.le_induction with
  | base => exact h
  | succ T hT ih =>
    calc 2 ^ (T + 1 + 8 * m) = 2 * 2 ^ (T + 8 * m) := by ring
      _ < 2 * 3 ^ T := by omega
      _ ≤ 3 ^ (T + 1) := by rw [pow_succ]; omega

theorem list_sum_range (t : ℕ → ℕ) (m : ℕ) : ((List.range m).map t).sum = wordSum t m := by
  induction m with
  | zero => simp [wordSum]
  | succ m ih => rw [List.range_succ, List.map_append, List.sum_append, ih, wordSum_succ]; simp

theorem part_f_aux {t : ℕ → ℕ} {m : ℕ} (B : ℕ) (hw : WordOK t m)
    (hck : chkWords Pchk m B [] = true) (hB : 2 ^ (B + 1 + 8 * m) < 3 ^ (B + 1))
    (hD : 0 < Dval t m) : ¬ Dval t m ∣ (Nseq t m : ℤ) := by
  have hD' : 3 ^ wordSum t m < 2 ^ (wordSum t m + 8 * m) := by
    have : (3 : ℤ) ^ wordSum t m < 2 ^ (wordSum t m + 8 * m) := by
      unfold Dval at hD; linarith
    exact_mod_cast this
  have hT : wordSum t m ≤ B := by
    by_contra hc
    have := pow_bound m B hB (wordSum t m) (by omega)
    omega
  have hlen : ((List.range m).map t).length = m := by simp
  have hsum := list_sum_range t m
  have h11 : ∀ x ∈ (List.range m).map t, 11 ≤ x := by
    intro x hx
    obtain ⟨j, hj, rfl⟩ := List.mem_map.mp hx
    exact hw.2 j (List.mem_range.mp hj)
  have hP := chkWords_sound Pchk m B [] hck _ hlen h11 (by omega)
  simp only [List.nil_append, Pchk, hlen, hsum, Bool.or_eq_true, decide_eq_true_eq] at hP
  have hN : Nlist ((List.range m).map t) = Nseq t m := by
    unfold Nlist; rw [foldl_range]
  rcases hP with h | h
  · omega
  · rw [hN] at h
    intro hdvd
    have hD2 : Dval t m = ((2 ^ (wordSum t m + 8 * m) - 3 ^ wordSum t m : ℕ) : ℤ) := by
      unfold Dval; push_cast [Nat.cast_sub hD'.le]; ring
    rw [hD2] at hdvd
    exact h (Nat.mod_eq_zero_of_dvd (Int.natCast_dvd_natCast.mp hdvd))

theorem part_f {t : ℕ → ℕ} {m : ℕ} (hw : WordOK t m) (hm6 : m ≤ 6) (hD : 0 < Dval t m) :
    ¬ Dval t m ∣ (Nseq t m : ℤ) := by
  have hm1 := hw.1
  obtain rfl | rfl | rfl | rfl | rfl | rfl : m = 1 ∨ m = 2 ∨ m = 3 ∨ m = 4 ∨ m = 5 ∨ m = 6 := by omega
  · exact part_f_aux 13 hw chk1 (by decide +kernel) hD
  · exact part_f_aux 27 hw chk2 (by decide +kernel) hD
  · exact part_f_aux 41 hw chk3 (by decide +kernel) hD
  · exact part_f_aux 54 hw chk4 (by decide +kernel) hD
  · exact part_f_aux 68 hw chk5 (by decide +kernel) hD
  · exact part_f_aux 82 hw chk6 (by decide +kernel) hD

/-! Literal-unit cycles from finite lists -/

/-- The numerators of the cycle for the word (13,14). -/
def numerators2 : List ℕ :=
  [12949533982651, 20009548742587, 30599570882491, 46484604092347,
   70312153907131, 106053478629307, 159665465712571, 240083446337467,
   360710417274811, 541650873680827, 813061558289851, 1220177585203387,
   1830851625573691, 2746862686129147, 4120879276962331, 6181904163212107,
   9273441492586771, 13910747486648767, 20866706477741761, 7825161241095313,
   2934581777352895, 4402457913797953, 1651068029616385, 619296823048297,
   14523913786579, 22371118448479, 34141925441329]

/-- The numerators of the cycle for the word (13,14,14). -/
def numerators3 : List ℕ :=
  [94785287812948670563, 142388177604547164259, 213792512291944904803,
   320899014323041515619, 481558767369686431843, 722548396939653806179,
   1084032841294604867683, 1626259507827031459939, 2439599507625671348323,
   3659609507323631180899, 5489624506870570929763, 8234647006190980553059,
   12352180755171594988003, 18528481378642516640419,
   27792932313848899119043, 41689608716658472836979,
   62534623320872833413883, 93802145227194374279239,
   140703428086676685577273, 52763838093975038131081,
   19786491846711920338759, 29679948015953004666553,
   11130033067453657789561, 4173814961766402710689, 97827073258355128507,
   146950855772656851175, 220636529544109435177, 82791260050322077795,
   124397135960607275107, 186805949826035071075, 280419170624176765027,
   420839001821389305955, 631468748617208117347, 947413368810936334435,
   1421330299101528660067, 2132205694537417148515, 3198518787691249881187,
   4797988427421998980195, 7197192887018122628707, 10795999576412308101475,
   16194209610503586310627, 24291524661640503624355,
   36437497238345879594947, 54656456103403943550835,
   81984894400991039484667, 122977551847371683385415,
   184466538016942649236537, 69175004317824774503305,
   25940679180655571478343, 38911229016868481375929,
   14591763442796961555577, 5471963852520141622945, 128252437885395884263,
   192588902713217984809, 72273399988737783907, 108620345868230834275,
   163140764687470409827, 244921392916329773155, 367592335259618818147,
   551598748774552385635, 827608369046952736867, 1241622799455553263715,
   1862644445068454053987, 2794176913487805239395, 4191475616116832017507,
   6287423670060372184675, 9431345750975682435427, 14147228872348647811555,
   21221053554408095875747, 31831790577497267972035,
   47747896112131026116467, 71622054414081663333115,
   107433291867007619158087, 161150148046396552895545,
   60431358078869988375433, 22661811841047526680391,
   33992928007456414179001, 12747400564267436356729, 4780327773071569673377,
   112042217273319979195, 168273571795104127207, 252620603577780349225]

/-- The test that the lists `nl` (numerators) and `el` (exponents) of length `K`
form a literal-unit cycle over the denominator `q` with a primitive exponent
word. -/
def ctlChk (q K : ℕ) (nl el : List ℕ) : Bool :=
  nl.length == K && el.length == K &&
    (List.range K).all (fun i =>
      nl.getD i 0 % 2 == 1 && decide (q < nl.getD i 0) && Nat.gcd (nl.getD i 0) q == 1 &&
        3 * nl.getD i 0 + q == 2 ^ el.getD i 0 * nl.getD ((i + 1) % K) 0) &&
    (List.range K).all (fun d =>
      d == 0 || K ≤ d || K % d != 0 ||
        (List.range K).any fun i => el.getD ((i + d) % K) 0 != el.getD i 0)

theorem cycle_of_chk (q K : ℕ) (nl el : List ℕ) (hq : 0 < q) (hqo : Odd q) (hK : 0 < K)
    (h : ctlChk q K nl el = true) :
    LiteralUnitCycle q K (fun i => nl.getD (i % K) 0) (fun i => el.getD (i % K) 0) := by
  simp only [ctlChk, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, List.mem_range,
    decide_eq_true_eq, bne_iff_ne, ne_eq, Bool.or_eq_true, List.any_eq_true] at h
  obtain ⟨⟨⟨hnl, hel⟩, hrow⟩, hprim⟩ := h
  refine ⟨hq, hqo, hK, fun i => ⟨by simp, by simp⟩, fun i => ?_, ?_⟩
  · have hi : i % K < K := Nat.mod_lt _ hK
    obtain ⟨⟨⟨h1, h2⟩, h3⟩, h4⟩ := hrow (i % K) hi
    have e : (i % K + 1) % K = (i + 1) % K := by rw [Nat.mod_add_mod]
    rw [e] at h4
    refine ⟨Nat.odd_iff.mpr h1, h2, h3, h4⟩
  · intro d hd hdK hdv
    obtain ⟨i, hi, hne⟩ : ∃ i < K, el.getD ((i + d) % K) 0 ≠ el.getD i 0 := by
      have := hprim d (by omega)
      rcases this with ((h0 | h0) | h0) | ⟨i, hi, hne⟩
      · omega
      · omega
      · exact absurd (Nat.mod_eq_zero_of_dvd hdv) h0
      · exact ⟨i, hi, by simpa using hne⟩
    refine ⟨i, ?_⟩
    simpa [Nat.mod_eq_of_lt hi] using hne

/-! The two rational controls -/

theorem yields_two : YieldsCycle [13, 14] 27 43 1170495537221 6 := by
  refine ⟨fun i => numerators2.getD (i % 27) 0, fun i => (pathWord [13, 14]).getD (i % 27) 0,
    cycle_of_chk _ _ numerators2 (pathWord [13, 14]) (by norm_num) (by decide) (by norm_num)
      (by decide +kernel), ?_, ?_, fun i => rfl, ?_⟩
  · decide +kernel
  · decide +kernel
  · decide +kernel

theorem yields_three : YieldsCycle [13, 14, 14] 82 130 420491770248316829 6 := by
  refine ⟨fun i => numerators3.getD (i % 82) 0, fun i => (pathWord [13, 14, 14]).getD (i % 82) 0,
    cycle_of_chk _ _ numerators3 (pathWord [13, 14, 14]) (by norm_num) (by decide) (by norm_num)
      (by decide +kernel), ?_, ?_, fun i => rfl, ?_⟩
  · decide +kernel
  · decide +kernel
  · decide +kernel

/-! The claim -/

theorem claim : statement := by
  refine ⟨fun m t hw => ⟨?_, ?_, ?_, ?_, ?_⟩, fun m t hw hm6 hD => part_f hw hm6 hD,
    yields_two, yields_three⟩
  · exact ⟨fun ⟨u, hu⟩ => Dval_pos_of_closing t hw.1 hu, exists_closing t hw.1⟩
  · exact fun u hu => closing_zero t hw.1 hu
  · exact fun u hu => part_c hu hw.1
  · exact fun u hu => part_d hu hw.1
  · exact fun u hu hdvd => int_cycle hu hw ((part_d hu hw.1).mpr hdvd)

end Collatz.L2760
