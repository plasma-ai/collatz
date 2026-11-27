/-
Collatz/G1Tower/L11743_TwoWindowContactGrade/Proof.lean -- proof of claim
L11743.

Wiki claim: wiki/theory/g1_tower/L11743_two_window_contact_grade (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Field facts: a generator is nonzero, not 1, of order dividing `T`
  (`gen_basic`); the trace is Frobenius invariant (`trace_sq`); `2k`
  consecutive powers of a generator form an `F_2`-basis, so the nondegenerate
  trace pairing detects zero on them (`trace_nondeg`).
* The two windows: doubling the exponents of the windows `[c-s, c-1]` and
  `[T-s, T-1]` (`s = k+1`) interleaves them into `2s` consecutive powers;
  consecutive differences give `beta = 0` and then `tau = 0`
  (`window_beta`).
* Binary border: with `epsilon_i = 1 - 2 u_i` the contact rows become
  `sum_j q_j u_(i-j) = tau` (`rows_const`); reduced mod 2 they give the window
  equations, and the flip rows then force every `q_j` even (`kernel_even`).
* Descent and denominators: even solutions halve, so integer solutions vanish
  (`int_kernel_eq_zero`); rational ones are scaled to integers
  (`rat_kernel_eq_zero`).
* The claim: a pair of grade below `c - k` has coefficient equations of that
  shape, so `Q = 0`, and then `R = 0` (`claim`).
-/
import Collatz.G1Tower.L11743_TwoWindowContactGrade.Statement

namespace Collatz.L11743

open Polynomial

/-- `F_(2^(2k))` is algebraic over `F_2` (it is finite). -/
instance isAlgebraic_L11743 (k : ℕ) :
    Algebra.IsAlgebraic (ZMod 2) (GaloisField 2 (2 * k)) :=
  Algebra.IsAlgebraic.of_finite _ _

/-- The absolute trace is invariant under squaring (Frobenius). -/
theorem trace_sq (k : ℕ) (x : GaloisField 2 (2 * k)) :
    Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (x ^ 2) =
      Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) x := by
  have h := Algebra.trace_eq_of_algEquiv
    (FiniteField.frobeniusAlgEquivOfAlgebraic (ZMod 2) (GaloisField 2 (2 * k))) x
  rw [← h]
  rfl

/-- A generator `alpha` is nonzero, not `1`, and has `alpha ^ T = 1`. -/
theorem gen_basic (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) :
    α ≠ 0 ∧ α ≠ 1 ∧ α ^ (4 ^ k - 1) = 1 := by
  classical
  have : Fintype (GaloisField 2 (2 * k)) := Fintype.ofFinite _
  have hcard : Fintype.card (GaloisField 2 (2 * k)) = 2 ^ (2 * k) := by
    rw [← Nat.card_eq_fintype_card]; exact GaloisField.card 2 (2 * k) (by omega)
  have hbig : 2 < Fintype.card (GaloisField 2 (2 * k)) := by
    rw [hcard]
    calc 2 < 2 ^ 2 := by norm_num
      _ ≤ 2 ^ (2 * k) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hsmall : ∀ h : α = 0 ∨ α = 1, False := by
    intro h
    have hall : ∀ x : GaloisField 2 (2 * k), x ∈ ({0, 1} : Finset (GaloisField 2 (2 * k))) := by
      intro x
      by_cases hx : x = 0
      · simp [hx]
      · obtain ⟨n, hn⟩ := hα x hx
        rcases h with h | h
        · cases n with
          | zero => simp [← hn]
          | succ n => simp [h] at hn; exact absurd hn.symm hx
        · simp [h] at hn; simp [← hn]
    have : Fintype.card (GaloisField 2 (2 * k)) ≤ 2 := by
      calc Fintype.card (GaloisField 2 (2 * k)) = (Finset.univ : Finset (GaloisField 2 (2 * k))).card :=
            Finset.card_univ.symm
        _ ≤ ({0, 1} : Finset (GaloisField 2 (2 * k))).card :=
            Finset.card_le_card (fun x _ => hall x)
        _ ≤ 2 := Finset.card_le_two
    omega
  have h0 : α ≠ 0 := fun h => hsmall (Or.inl h)
  refine ⟨h0, fun h => hsmall (Or.inr h), ?_⟩
  have := FiniteField.pow_card_sub_one_eq_one α h0
  rw [hcard] at this
  rwa [pow_mul] at this


/-- If `Tr(gamma alpha^m) = 0` on `2k` consecutive powers, then `gamma = 0`:
they form an `F_2`-basis and the trace pairing is nondegenerate. -/
theorem trace_nondeg (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x)
    (γ : GaloisField 2 (2 * k))
    (h : ∀ m : ℕ, m < 2 * k → Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (γ * α ^ m) = 0) :
    γ = 0 := by
  classical
  have hfr : Module.finrank (ZMod 2) (GaloisField 2 (2 * k)) = 2 * k :=
    GaloisField.finrank 2 (by omega)
  have hint : IsIntegral (ZMod 2) α := Algebra.IsIntegral.isIntegral α
  have hle : (minpoly (ZMod 2) α).natDegree ≤ 2 * k := by
    have := minpoly.natDegree_le (A := ZMod 2) α
    rwa [hfr] at this
  have htop : IntermediateField.adjoin (ZMod 2) {α} = ⊤ := by
    refine eq_top_iff.mpr (fun x _ => ?_)
    by_cases hx : x = 0
    · rw [hx]; exact zero_mem _
    · obtain ⟨n, hn⟩ := hα x hx
      rw [← hn]
      exact pow_mem (IntermediateField.mem_adjoin_simple_self _ α) n
  have hge : 2 * k ≤ (minpoly (ZMod 2) α).natDegree := by
    rw [← IntermediateField.adjoin.finrank hint, htop, IntermediateField.finrank_top', hfr]
  have hd : (minpoly (ZMod 2) α).natDegree = 2 * k := le_antisymm hle hge
  have hli := linearIndependent_pow (K := ZMod 2) α
  rw [hd] at hli
  have : NeZero (2 * k) := ⟨by omega⟩
  obtain ⟨hb, hbc⟩ : ∃ b : Module.Basis (Fin (2 * k)) (ZMod 2) (GaloisField 2 (2 * k)),
      ⇑b = fun i : Fin (2 * k) => α ^ (i : ℕ) :=
    ⟨basisOfLinearIndependentOfCardEqFinrank hli (by rw [Fintype.card_fin, hfr]),
      coe_basisOfLinearIndependentOfCardEqFinrank _ _⟩
  by_contra hγ
  obtain ⟨y, hy⟩ := Algebra.trace_surjective (ZMod 2) (GaloisField 2 (2 * k)) 1
  have hx := hb.sum_repr (γ⁻¹ * y)
  have hzero : Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (γ * (γ⁻¹ * y)) = 0 := by
    rw [← hx, Finset.mul_sum, map_sum]
    refine Finset.sum_eq_zero (fun i _ => ?_)
    rw [mul_smul_comm, map_smul, hbc, h i i.2, smul_zero]
  rw [← mul_assoc, mul_inv_cancel₀ hγ, one_mul, hy] at hzero
  exact one_ne_zero hzero


theorem zmod_two_add_self (t : ZMod 2) : t + t = 0 := by
  revert t; decide

/-- The two untouched windows force `beta = 0` and `tau = 0` (Frobenius
interleaving of the doubled windows, then consecutive differences). -/
theorem window_beta (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x)
    (c T : ℕ) (hT : T = 2 * c + 1) (hcs : k + 1 ≤ c) (hαT : α ^ T = 1)
    (β : GaloisField 2 (2 * k)) (τ : ZMod 2)
    (h : ∀ i : ℕ, (c - (k + 1) ≤ i ∧ i < c) ∨ (T - (k + 1) ≤ i ∧ i < T) →
      Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (β * α ^ i) = τ) :
    β = 0 ∧ τ = 0 := by
  obtain ⟨h0, h1, -⟩ := gen_basic k hk α hα
  have hj : ∀ j : ℕ, T - 2 * (k + 1) - 1 ≤ j → j ≤ T - 2 →
      Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (β ^ 2 * α ^ j) = τ := by
    intro j hj1 hj2
    obtain ⟨m, hm | hm⟩ : ∃ m, j = T - 2 * (k + 1) - 1 + 2 * m ∨ j = T - 2 * (k + 1) + 2 * m := by
      rcases Nat.even_or_odd' (j - (T - 2 * (k + 1) - 1)) with ⟨m, hm | hm⟩
      · exact ⟨m, Or.inl (by omega)⟩
      · exact ⟨m, Or.inr (by omega)⟩
    · have := h (c - (k + 1) + m) (Or.inl ⟨by omega, by omega⟩)
      rw [← trace_sq, mul_pow, ← pow_mul] at this
      have e : 2 * (c - (k + 1) + m) = j := by omega
      rw [Nat.mul_comm _ 2, e] at this; exact this
    · have := h (T - (k + 1) + m) (Or.inr ⟨by omega, by omega⟩)
      rw [← trace_sq, mul_pow, ← pow_mul] at this
      have e : 2 * (T - (k + 1) + m) = j + T := by omega
      rw [Nat.mul_comm _ 2, e, pow_add, hαT, mul_one] at this; exact this
  have hγ : β ^ 2 * (1 + α) * α ^ (T - 2 * (k + 1) - 1) = 0 := by
    refine trace_nondeg k hk α hα _ (fun m hm => ?_)
    have e1 := hj (T - 2 * (k + 1) - 1 + m) (by omega) (by omega)
    have e2 := hj (T - 2 * (k + 1) - 1 + m + 1) (by omega) (by omega)
    have e3 : β ^ 2 * (1 + α) * α ^ (T - 2 * (k + 1) - 1) * α ^ m =
        β ^ 2 * α ^ (T - 2 * (k + 1) - 1 + m) + β ^ 2 * α ^ (T - 2 * (k + 1) - 1 + m + 1) := by
      rw [pow_succ, pow_add]; ring
    rw [e3, map_add, e1, e2]
    exact zmod_two_add_self τ
  have hβ : β = 0 := by
    have h1' : (1 + α) ≠ 0 := by
      intro hh
      apply h1
      rw [add_eq_zero_iff_eq_neg, CharTwo.neg_eq] at hh
      exact hh.symm
    rcases mul_eq_zero.mp hγ with hh | hh
    · rcases mul_eq_zero.mp hh with hh | hh
      · exact pow_eq_zero_iff (by norm_num) |>.mp hh
      · exact absurd hh h1'
    · exact absurd hh (pow_ne_zero _ h0)
  refine ⟨hβ, ?_⟩
  have := h (c - (k + 1)) (Or.inl ⟨le_refl _, by omega⟩)
  rw [hβ, zero_mul, map_zero] at this
  exact this.symm


/-- The `0/1` integer sequence behind `epsilon`: `epsilon_i = 1 - 2 u_i`. -/
noncomputable def uu (k : ℕ) (α : GaloisField 2 (2 * k)) (i : ℕ) : ℤ :=
  if flipSign k α i = 1 then 0 else 1

theorem flipSign_eq (k : ℕ) (α : GaloisField 2 (2 * k)) (i : ℕ) :
    flipSign k α i = 1 - 2 * uu k α i := by
  unfold uu flipSign traceSign
  generalize Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (α ^ i) = t
  by_cases hc : i = flipPos k <;> by_cases ht : t = 0 <;> simp [hc, ht]

theorem uu_cast (k : ℕ) (α : GaloisField 2 (2 * k)) (i : ℕ) :
    ((uu k α i : ℤ) : ZMod 2) = Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (α ^ i) +
      (if i = flipPos k then 1 else 0) := by
  unfold uu flipSign traceSign
  generalize Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (α ^ i) = t
  have key : ∀ t : ZMod 2, t ≠ 0 → t = 1 := by decide
  by_cases hc : i = flipPos k <;> by_cases ht : t = 0
  · simp [hc, ht]
  · simp [hc, key t ht]
    decide
  · simp [hc, ht]
  · simp [hc, key t ht]


/-- The contact rows say `sum_j q_j u_(i-j)` is the same for every row. -/
theorem rows_const (k : ℕ) (α : GaloisField 2 (2 * k)) (n : ℕ) (q : ℕ → ℤ)
    (heq : ∀ i : ℕ, n ≤ i → i < bigT k →
      ∑ j ∈ Finset.range (n + 1), q j * flipSign k α (i - j) = 0)
    (hnT : n < bigT k) :
    ∀ i : ℕ, n ≤ i → i < bigT k →
      ∑ j ∈ Finset.range (n + 1), q j * uu k α (i - j) =
        ∑ j ∈ Finset.range (n + 1), q j * uu k α (n - j) := by
  have hrow : ∀ i : ℕ, n ≤ i → i < bigT k →
      ∑ j ∈ Finset.range (n + 1), q j - 2 * ∑ j ∈ Finset.range (n + 1), q j * uu k α (i - j) = 0 := by
    intro i h1 h2
    have h := heq i h1 h2
    have e : ∑ j ∈ Finset.range (n + 1), q j * flipSign k α (i - j) =
        ∑ j ∈ Finset.range (n + 1), q j - 2 * ∑ j ∈ Finset.range (n + 1), q j * uu k α (i - j) := by
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl (fun j _ => ?_)
      rw [flipSign_eq]; ring
    rw [← e]; exact h
  intro i h1 h2
  have a := hrow i h1 h2
  have b := hrow n le_rfl hnT
  omega

/-- `Tr(beta alpha^i)` is the row sum of `q_j Tr(alpha^(i-j))`. -/
theorem trace_beta (k : ℕ) (α : GaloisField 2 (2 * k)) (h0 : α ≠ 0) (n : ℕ)
    (b : ℕ → ZMod 2) (i : ℕ) (hi : n ≤ i) :
    Algebra.trace (ZMod 2) (GaloisField 2 (2 * k))
        ((∑ j ∈ Finset.range (n + 1), b j • (α⁻¹) ^ j) * α ^ i) =
      ∑ j ∈ Finset.range (n + 1),
        b j * Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (α ^ (i - j)) := by
  rw [Finset.sum_mul, map_sum]
  refine Finset.sum_congr rfl (fun j hj => ?_)
  have hj' : j ≤ i := by have := Finset.mem_range.mp hj; omega
  have e : (α⁻¹) ^ j * α ^ i = α ^ (i - j) := by
    rw [inv_pow, pow_sub₀ _ h0 hj']
    exact mul_comm _ _
  rw [smul_mul_assoc, e, map_smul, smul_eq_mul]


theorem four_pow_ge (k : ℕ) (hk : 3 ≤ k) : 8 * k + 10 ≤ 4 ^ k := by
  induction k, hk using Nat.le_induction with
  | base => norm_num
  | succ m hm ih => rw [pow_succ]; omega

theorem bigT_eq (k : ℕ) (hk : 3 ≤ k) : bigT k = 2 * flipPos k + 1 := by
  have h1 := four_pow_ge k hk
  have h2 : Even (4 ^ k) := Nat.even_pow.mpr ⟨by decide, by omega⟩
  obtain ⟨m, hm⟩ := h2
  unfold flipPos bigT
  omega

theorem flipPos_ge (k : ℕ) (hk : 3 ≤ k) : k + 1 ≤ flipPos k := by
  have h1 := four_pow_ge k hk
  have h2 := bigT_eq k hk
  unfold bigT at h2
  omega

/-- Every integer contact solution at grade `c - k - 1` has all entries even. -/
theorem kernel_even (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) (q : ℕ → ℤ)
    (heq : ∀ i : ℕ, flipPos k - (k + 1) ≤ i → i < bigT k →
      ∑ j ∈ Finset.range (flipPos k - (k + 1) + 1), q j * flipSign k α (i - j) = 0) :
    ∀ j : ℕ, j ≤ flipPos k - (k + 1) → (2 : ℤ) ∣ q j := by
  obtain ⟨h0, h1, hαT⟩ := gen_basic k (by omega) α hα
  have hTc := bigT_eq k hk
  have hcs := flipPos_ge k hk
  have hαT' : α ^ bigT k = 1 := hαT
  set c := flipPos k with hc
  set T := bigT k with hT
  set n := c - (k + 1) with hn
  have hrc := rows_const k α n q heq (by omega)
  set b : ℕ → ZMod 2 := fun j => (q j : ZMod 2) with hb
  obtain ⟨τ, hrowZ⟩ : ∃ τ : ZMod 2, ∀ i : ℕ, n ≤ i → i < T →
      ∑ j ∈ Finset.range (n + 1), b j *
        (Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (α ^ (i - j)) +
          (if i - j = c then 1 else 0)) = τ := by
    refine ⟨∑ j ∈ Finset.range (n + 1), b j *
        (Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (α ^ (n - j)) +
          (if n - j = c then 1 else 0)), fun i h1 h2 => ?_⟩
    have := congrArg (Int.cast : ℤ → ZMod 2) (hrc i h1 h2)
    push_cast at this
    simp only [uu_cast] at this
    exact this
  set β : GaloisField 2 (2 * k) := ∑ j ∈ Finset.range (n + 1), b j • (α⁻¹) ^ j with hβ
  have hwin : ∀ i : ℕ, (c - (k + 1) ≤ i ∧ i < c) ∨ (T - (k + 1) ≤ i ∧ i < T) →
      Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (β * α ^ i) = τ := by
    intro i hi
    have hi1 : n ≤ i := by omega
    have hi2 : i < T := by omega
    rw [trace_beta k α h0 n b i hi1]
    have := hrowZ i hi1 hi2
    simp only [mul_add, Finset.sum_add_distrib] at this
    have hz : ∑ j ∈ Finset.range (n + 1), b j * (if i - j = c then (1 : ZMod 2) else 0) = 0 := by
      refine Finset.sum_eq_zero (fun j hj => ?_)
      have := Finset.mem_range.mp hj
      rw [if_neg (by omega), mul_zero]
    rw [hz, add_zero] at this
    exact this
  obtain ⟨hβ0, hτ0⟩ := window_beta k (by omega) α hα c T hTc hcs hαT' β τ hwin
  intro j0 hj0
  have hi1 : n ≤ c + j0 := by omega
  have hi2 : c + j0 < T := by omega
  have e1 := hrowZ (c + j0) hi1 hi2
  simp only [mul_add, Finset.sum_add_distrib] at e1
  have e2 := trace_beta k α h0 n b (c + j0) hi1
  rw [← hβ, hβ0, zero_mul, map_zero] at e2
  rw [← e2, zero_add, hτ0] at e1
  rw [Finset.sum_eq_single j0] at e1
  · rw [show c + j0 - j0 = c by omega, if_pos rfl, mul_one] at e1
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd (q j0) 2).mp e1
  · intro j hj hne
    have := Finset.mem_range.mp hj
    rw [if_neg (by omega), mul_zero]
  · intro hj
    exact absurd (Finset.mem_range.mpr (by omega)) hj


/-- Descent: every integer contact solution is divisible by every power of 2. -/
theorem int_kernel_zero (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) :
    ∀ m : ℕ, ∀ q : ℕ → ℤ,
      (∀ i : ℕ, flipPos k - (k + 1) ≤ i → i < bigT k →
        ∑ j ∈ Finset.range (flipPos k - (k + 1) + 1), q j * flipSign k α (i - j) = 0) →
      ∀ j : ℕ, j ≤ flipPos k - (k + 1) → (2 : ℤ) ^ m ∣ q j := by
  intro m
  induction m with
  | zero => intro q _ j _; simp
  | succ m ih =>
    intro q heq j hj
    have heven := kernel_even k hk α hα q heq
    have hq : ∀ j ∈ Finset.range (flipPos k - (k + 1) + 1), 2 * (q j / 2) = q j := fun j hj =>
      Int.mul_ediv_cancel' (heven j (by have := Finset.mem_range.mp hj; omega))
    have h' := ih (fun j => q j / 2) (fun i h1 h2 => by
      have := heq i h1 h2
      rw [Finset.sum_congr rfl (fun j hj => by rw [← mul_assoc, hq j hj] :
        ∀ j ∈ Finset.range (flipPos k - (k + 1) + 1),
          q j * flipSign k α (i - j) = 2 * ((q j / 2) * flipSign k α (i - j)))] at this
      rw [← Finset.mul_sum] at this
      omega) j hj
    rw [pow_succ, mul_comm]
    have := hq j (Finset.mem_range.mpr (by omega))
    rw [← this]
    exact mul_dvd_mul_left 2 h'

/-- The integer contact solutions at grade `c - k - 1` vanish. -/
theorem int_kernel_eq_zero (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) (q : ℕ → ℤ)
    (heq : ∀ i : ℕ, flipPos k - (k + 1) ≤ i → i < bigT k →
      ∑ j ∈ Finset.range (flipPos k - (k + 1) + 1), q j * flipSign k α (i - j) = 0)
    (j : ℕ) (hj : j ≤ flipPos k - (k + 1)) : q j = 0 := by
  have h := int_kernel_zero k hk α hα (q j).natAbs q heq j hj
  refine Int.eq_zero_of_dvd_of_natAbs_lt_natAbs h ?_
  rw [Int.natAbs_pow]
  exact Nat.lt_two_pow_self


/-- The rational contact solutions vanish (clear denominators). -/
theorem rat_kernel_eq_zero (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) (q : ℕ → ℚ)
    (heq : ∀ i : ℕ, flipPos k - (k + 1) ≤ i → i < bigT k →
      ∑ j ∈ Finset.range (flipPos k - (k + 1) + 1), q j * (flipSign k α (i - j) : ℚ) = 0)
    (j : ℕ) (hj : j ≤ flipPos k - (k + 1)) : q j = 0 := by
  obtain ⟨⟨D, hD⟩, hint⟩ := IsLocalization.exist_integer_multiples_of_finset
    (nonZeroDivisors ℤ) (S := ℚ)
    ((Finset.range (flipPos k - (k + 1) + 1)).image q)
  have hD0 : D ≠ 0 := nonZeroDivisors.ne_zero hD
  have hz : ∀ j ∈ Finset.range (flipPos k - (k + 1) + 1), ∃ z : ℤ, (z : ℚ) = D * q j := by
    intro j hj
    obtain ⟨z, hz⟩ := hint (q j) (Finset.mem_image_of_mem q hj)
    exact ⟨z, by simpa [zsmul_eq_mul] using hz⟩
  choose! z hz using hz
  have hzj := int_kernel_eq_zero k hk α hα z (fun i h1 h2 => by
    have := heq i h1 h2
    have e : ((∑ j ∈ Finset.range (flipPos k - (k + 1) + 1), z j * flipSign k α (i - j) : ℤ) : ℚ)
        = D * ∑ j ∈ Finset.range (flipPos k - (k + 1) + 1), q j * (flipSign k α (i - j) : ℚ) := by
      push_cast
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun j hj => ?_)
      rw [hz j hj]; ring
    rw [this, mul_zero] at e
    exact_mod_cast e) j hj
  have := hz j (Finset.mem_range.mpr (by omega))
  rw [hzj] at this
  have hD' : (D : ℚ) ≠ 0 := by exact_mod_cast hD0
  have h2 : (D : ℚ) * q j = 0 := by rw [← this]; simp
  exact (mul_eq_zero.mp h2).resolve_left hD'

theorem genPoly_coeff (k : ℕ) (α : GaloisField 2 (2 * k)) (m : ℕ) (hm : m < bigT k) :
    (genPoly k α).coeff m = (flipSign k α m : ℚ) := by
  unfold genPoly
  rw [Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp [hm]


/-- Claim L11743. -/
theorem claim : statement := by
  intro k hk α hα Q R hne hdvd
  by_contra hlt
  rw [not_le] at hlt
  have hcs := flipPos_ge k hk
  have hTc := bigT_eq k hk
  have hcn : flipPos k - k = (flipPos k - (k + 1)) + 1 := by omega
  rw [hcn] at hlt
  set n := flipPos k - (k + 1) with hn
  have hQ : ∀ j : ℕ, n < j → Q.coeff j = 0 := by
    intro j hj
    refine Polynomial.coeff_eq_zero_of_degree_lt ?_
    refine lt_of_lt_of_le (lt_of_le_of_lt (le_max_left _ _) hlt) ?_
    exact_mod_cast hj
  have hR : ∀ j : ℕ, n ≤ j → R.coeff j = 0 := by
    intro j hj
    by_contra hRj
    have h1 := add_le_add_left (Polynomial.le_degree_of_ne_zero hRj) 1
    have h2 := lt_of_le_of_lt h1 (lt_of_le_of_lt (le_max_right _ _) hlt)
    have h3 : j + 1 < n + 1 := by exact_mod_cast h2
    omega
  obtain ⟨P, hP⟩ := hdvd
  have hcoef : ∀ i : ℕ, i < bigT k → (Q * genPoly k α).coeff i = R.coeff i := by
    intro i hi
    have := congrArg (fun p => Polynomial.coeff p i) hP
    simp only [Polynomial.coeff_sub, Polynomial.coeff_X_pow_mul'] at this
    rw [if_neg (by omega)] at this
    exact sub_eq_zero.mp this
  have hQ0 : ∀ j : ℕ, Q.coeff j = 0 := by
    intro j
    by_cases hj : j ≤ n
    · refine rat_kernel_eq_zero k hk α hα (fun j => Q.coeff j) (fun i h1 h2 => ?_) j hj
      have e := hcoef i h2
      rw [hR i h1, Polynomial.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk] at e
      simp only at e
      calc ∑ j ∈ Finset.range (flipPos k - (k + 1) + 1), Q.coeff j * (flipSign k α (i - j) : ℚ)
          = ∑ j ∈ Finset.range (n + 1), Q.coeff j * (genPoly k α).coeff (i - j) :=
            Finset.sum_congr rfl (fun j _ => by rw [genPoly_coeff k α (i - j) (by omega)])
        _ = ∑ j ∈ Finset.range (i + 1), Q.coeff j * (genPoly k α).coeff (i - j) := by
            refine Finset.sum_subset (Finset.range_subset_range.mpr (by omega)) (fun j hj hjn => ?_)
            have := Finset.mem_range.mp hj
            have := Finset.mem_range.not.mp hjn
            rw [hQ j (by omega), zero_mul]
        _ = 0 := e
    · exact hQ j (by omega)
  have hQz : Q = 0 := Polynomial.ext (fun j => by rw [hQ0 j, Polynomial.coeff_zero])
  have hRz : R = 0 := by
    refine Polynomial.ext (fun i => ?_)
    rw [Polynomial.coeff_zero]
    by_cases hi : i < bigT k
    · have := hcoef i hi
      rw [hQz, zero_mul, Polynomial.coeff_zero] at this
      exact this.symm
    · exact hR i (by omega)
  rcases hne with h | h
  · exact h hQz
  · exact h hRz

end Collatz.L11743
