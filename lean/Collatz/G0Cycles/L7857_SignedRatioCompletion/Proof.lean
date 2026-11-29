/-
Collatz/G0Cycles/L7857_SignedRatioCompletion/Proof.lean -- proof of claim
L7857.

Wiki claim: wiki/theory/g0_cycles/unit_support/L7857_signed_ratio_completion
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* An accepted ratio is `R = (T + 1) / T` with `T` a positive integer
  (`accepted_ratio`), and `p`-adic valuations turn the product into the
  sum `v_p(R) = ∑ h_i (v_p(t_i + 1) - v_p(t_i))` (`padicValRat_ratio`),
  while `v_p(R) = v_p(T + 1) - v_p(T)` (`padicValRat_accepted`).
* Support: a prime dividing `T (T + 1)` divides exactly one of the
  coprime `T`, `T + 1`, so `v_p(R) ≠ 0`, so some summand is nonzero and
  `p` divides `t_i (t_i + 1)` (`supportedBy_of_accepted`).
* Unit offset: at `p = 3` and `p = 2` the summands collapse to
  `-∑ h_i = -1` and `E > 0`, forcing `v_3(T) = 1`, `T` odd and
  `v_2(T + 1) = E` (`unit_offset`).
* `Psi` and `Xi` outputs are accepted ratios of the two- and
  three-parameter products with exponents `(1, 1)` and `(1, 1, -1)`
  (`psi_support`, `xi_support`).
-/
import Collatz.G0Cycles.L7857_SignedRatioCompletion.Statement
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

namespace Collatz.L7857

theorem padicValRat_zpow' (p : ℕ) [Fact p.Prime] (q : ℚ) (z : ℤ) :
    padicValRat p (q ^ z) = z * padicValRat p q := by
  rcases Int.eq_nat_or_neg z with ⟨n, rfl | rfl⟩
  · rw [zpow_natCast, padicValRat.pow]
  · rw [zpow_neg, zpow_natCast, padicValRat.inv, padicValRat.pow]; simp

theorem ratio_ne_zero {k : ℕ} (t : Fin k → ℕ) (ht : ∀ i, 0 < t i) (i : Fin k) :
    ((t i : ℚ) + 1) / (t i : ℚ) ≠ 0 := by
  have : (0 : ℚ) < t i := by exact_mod_cast ht i
  exact div_ne_zero (by positivity) this.ne'

theorem padicValRat_ratio (p : ℕ) [Fact p.Prime] {k : ℕ} (t : Fin k → ℕ)
    (h : Fin k → ℤ) (ht : ∀ i, 0 < t i) :
    padicValRat p (ratio t h) =
      ∑ i, h i * ((padicValNat p (t i + 1) : ℤ) - padicValNat p (t i)) := by
  unfold ratio
  have key : ∀ s : Finset (Fin k),
      padicValRat p (∏ i ∈ s, (((t i : ℚ) + 1) / (t i : ℚ)) ^ (h i)) =
        ∑ i ∈ s, h i * ((padicValNat p (t i + 1) : ℤ) - padicValNat p (t i)) := by
    intro s
    induction s using Finset.induction_on with
    | empty => simp
    | insert a s ha ih =>
      rw [Finset.prod_insert ha, Finset.sum_insert ha, padicValRat.mul, ih,
        padicValRat_zpow' p _ _]
      · have hpos : (0 : ℚ) < t a := by exact_mod_cast ht a
        have h1 : ((t a : ℚ) + 1) = ((t a + 1 : ℕ) : ℚ) := by push_cast; ring
        have h2 : ((t a + 1 : ℕ) : ℚ) ≠ 0 := Nat.cast_ne_zero.2 (Nat.succ_ne_zero _)
        rw [padicValRat.div (by rw [h1]; exact h2) hpos.ne',
          h1, padicValRat.of_nat, padicValRat.of_nat]
      · exact zpow_ne_zero _ (ratio_ne_zero t ht a)
      · exact Finset.prod_ne_zero_iff.2 fun i _ => zpow_ne_zero _ (ratio_ne_zero t ht i)
  exact key Finset.univ

theorem accepted_ratio {k : ℕ} (t : Fin k → ℕ) (h : Fin k → ℤ) (T : ℤ)
    (hR : 1 < ratio t h) (hT : (T : ℚ) = 1 / (ratio t h - 1)) :
    0 < T ∧ ratio t h = ((T.toNat : ℚ) + 1) / (T.toNat : ℚ) := by
  have hpos : (0 : ℚ) < T := by
    rw [hT]; exact one_div_pos.2 (by linarith)
  have hT0 : 0 < T := by exact_mod_cast hpos
  refine ⟨hT0, ?_⟩
  have hc : ((T.toNat : ℤ)) = T := Int.toNat_of_nonneg hT0.le
  have hc' : ((T.toNat : ℚ)) = T := by exact_mod_cast hc
  rw [hc']
  have hne : ratio t h - 1 ≠ 0 := by linarith
  have : (ratio t h - 1) * T = 1 := by rw [hT]; exact mul_one_div_cancel hne
  rw [eq_div_iff hpos.ne']
  linarith

theorem padicValRat_accepted (p : ℕ) [Fact p.Prime] (n : ℕ) (hn : 0 < n) :
    padicValRat p (((n : ℚ) + 1) / (n : ℚ)) =
      (padicValNat p (n + 1) : ℤ) - padicValNat p n := by
  have h1 : ((n : ℚ) + 1) = ((n + 1 : ℕ) : ℚ) := by push_cast; ring
  have h2 : ((n + 1 : ℕ) : ℚ) ≠ 0 := Nat.cast_ne_zero.2 (Nat.succ_ne_zero _)
  rw [padicValRat.div (by rw [h1]; exact h2)
    (by exact_mod_cast hn.ne'), h1, padicValRat.of_nat, padicValRat.of_nat]

theorem valuation_identity (p : ℕ) [Fact p.Prime] {k : ℕ} (t : Fin k → ℕ)
    (h : Fin k → ℤ) (ht : ∀ i, 0 < t i) (T : ℤ) (hR : 1 < ratio t h)
    (hT : (T : ℚ) = 1 / (ratio t h - 1)) :
    (padicValNat p (T.toNat + 1) : ℤ) - padicValNat p T.toNat =
      ∑ i, h i * ((padicValNat p (t i + 1) : ℤ) - padicValNat p (t i)) := by
  obtain ⟨hT0, hrat⟩ := accepted_ratio t h T hR hT
  rw [← padicValRat_ratio p t h ht, hrat, padicValRat_accepted p _ (by omega)]

theorem supportedBy_of_accepted {k : ℕ} (t : Fin k → ℕ) (h : Fin k → ℤ) (T : ℤ)
    (ht : ∀ i, 0 < t i) (hR : 1 < ratio t h)
    (hT : (T : ℚ) = 1 / (ratio t h - 1)) : SupportedBy t T := by
  intro p hp hdvd
  have : Fact p.Prime := ⟨hp⟩
  obtain ⟨hT0, -⟩ := accepted_ratio t h T hR hT
  have hid := valuation_identity p t h ht T hR hT
  set n := T.toNat with hn
  have hnT : (n : ℤ) = T := Int.toNat_of_nonneg hT0.le
  have hn0 : 0 < n := by omega
  have hd : p ∣ n * (n + 1) := by
    have : (p : ℤ) ∣ (n : ℤ) * ((n : ℤ) + 1) := by rw [hnT]; exact hdvd
    exact_mod_cast this
  have hne : (padicValNat p (n + 1) : ℤ) - padicValNat p n ≠ 0 := by
    rcases (Nat.Prime.dvd_mul hp).1 hd with h1 | h1
    · have h2 : ¬ p ∣ n + 1 := fun h2 => by
        have := (Nat.dvd_add_right h1).1 h2
        exact hp.one_lt.ne' (Nat.dvd_one.1 this)
      have : padicValNat p (n + 1) = 0 := padicValNat.eq_zero_of_not_dvd h2
      have : 0 < padicValNat p n := by
        rw [Nat.pos_iff_ne_zero]; intro h0
        exact (padicValNat.eq_zero_iff.1 h0).elim (fun h => hp.one_lt.ne' h)
          (fun h => h.elim (fun h => by omega) fun h => h h1)
      omega
    · have h2 : ¬ p ∣ n := fun h2 => by
        have := (Nat.dvd_add_right h2).1 h1
        exact hp.one_lt.ne' (Nat.dvd_one.1 this)
      have : padicValNat p n = 0 := padicValNat.eq_zero_of_not_dvd h2
      have : 0 < padicValNat p (n + 1) := by
        rw [Nat.pos_iff_ne_zero]; intro h0
        exact (padicValNat.eq_zero_iff.1 h0).elim (fun h => hp.one_lt.ne' h)
          (fun h => h.elim (fun h => by omega) fun h => h h1)
      omega
  rw [hid] at hne
  obtain ⟨i, -, hi⟩ := Finset.exists_ne_zero_of_sum_ne_zero hne
  refine ⟨i, ?_⟩
  have hi' : (padicValNat p (t i + 1) : ℤ) - padicValNat p (t i) ≠ 0 := by
    intro h0; apply hi; rw [h0, mul_zero]
  by_contra hcon
  have hn1 : ¬ p ∣ t i := fun h1 => hcon (Dvd.dvd.mul_right h1 _)
  have hn2 : ¬ p ∣ t i + 1 := fun h1 => hcon (Dvd.dvd.mul_left h1 _)
  apply hi'
  rw [padicValNat.eq_zero_of_not_dvd hn1, padicValNat.eq_zero_of_not_dvd hn2]
  simp

theorem unit_offset {k : ℕ} (t n : Fin k → ℕ) (h : Fin k → ℤ) (T : ℤ)
    (hn : ∀ i, 0 < n i ∧ Odd (n i) ∧ ¬ 3 ∣ n i ∧ t i = 3 * n i)
    (hR : 1 < ratio t h) (hT : (T : ℚ) = 1 / (ratio t h - 1))
    (hsum : ∑ i, h i = 1)
    (hE : 0 < ∑ i, h i * (padicValNat 2 (t i + 1) : ℤ)) :
    ∃ m : ℤ, T = 3 * m ∧ 0 < m ∧ Odd m ∧ ¬ (3 : ℤ) ∣ m ∧
      3 * m + 1 = 2 ^ (∑ i, h i * (padicValNat 2 (t i + 1) : ℤ)).toNat *
        (oddPart (T + 1).toNat : ℤ) := by
  have ht : ∀ i, 0 < t i := fun i => by
    obtain ⟨h1, -, -, h4⟩ := hn i; omega
  obtain ⟨hT0, -⟩ := accepted_ratio t h T hR hT
  have hnT : (T.toNat : ℤ) = T := Int.toNat_of_nonneg hT0.le
  set N := T.toNat with hN
  have hN0 : 0 < N := by omega
  -- the 3-adic leg
  have v3 : (padicValNat 3 (N + 1) : ℤ) - padicValNat 3 N =
      ∑ i, h i * ((padicValNat 3 (t i + 1) : ℤ) - padicValNat 3 (t i)) :=
    valuation_identity 3 t h ht T hR hT
  have v3t : ∀ i, (padicValNat 3 (t i + 1) : ℤ) - padicValNat 3 (t i) = -1 := fun i => by
    obtain ⟨h1, -, h3, h4⟩ := hn i
    have a : ¬ 3 ∣ t i + 1 := fun hd => by omega
    have b : padicValNat 3 (t i) = 1 := by
      rw [h4, padicValNat.mul (by norm_num) h1.ne', padicValNat.eq_zero_of_not_dvd h3]
      simp
    rw [padicValNat.eq_zero_of_not_dvd a, b]; simp
  simp only [v3t, mul_neg_one, Finset.sum_neg_distrib, hsum] at v3
  have h3N : 3 ∣ N := by
    apply dvd_of_one_le_padicValNat; omega
  have h3N1 : padicValNat 3 (N + 1) = 0 :=
    padicValNat.eq_zero_of_not_dvd fun hd => by omega
  have h3v : padicValNat 3 N = 1 := by omega
  obtain ⟨m, hm⟩ := h3N
  have hm0 : 0 < m := by omega
  have h3m : ¬ 3 ∣ m := fun hd => by
    have := one_le_padicValNat_of_dvd hm0.ne' hd
    rw [hm, padicValNat.mul (by norm_num) hm0.ne'] at h3v
    simp at h3v; omega
  -- the 2-adic leg
  have v2 : (padicValNat 2 (N + 1) : ℤ) - padicValNat 2 N =
      ∑ i, h i * ((padicValNat 2 (t i + 1) : ℤ) - padicValNat 2 (t i)) :=
    valuation_identity 2 t h ht T hR hT
  have v2t : ∀ i, (padicValNat 2 (t i + 1) : ℤ) - padicValNat 2 (t i) =
      (padicValNat 2 (t i + 1) : ℤ) := fun i => by
    obtain ⟨h1, h2, h3, h4⟩ := hn i
    have : ¬ 2 ∣ t i := fun hd => by
      rw [h4] at hd
      rcases (Nat.Prime.dvd_mul Nat.prime_two).1 hd with hd | hd
      · omega
      · exact (Nat.not_even_iff_odd.2 h2) (even_iff_two_dvd.2 hd)
    rw [padicValNat.eq_zero_of_not_dvd this]; simp
  have v2' : (padicValNat 2 (N + 1) : ℤ) - padicValNat 2 N =
      ∑ i, h i * (padicValNat 2 (t i + 1) : ℤ) := by
    rw [v2]; exact Finset.sum_congr rfl fun i _ => by rw [v2t]
  have hodd : ¬ 2 ∣ N := fun hd => by
    have : padicValNat 2 (N + 1) = 0 :=
      padicValNat.eq_zero_of_not_dvd fun h2 => by omega
    omega
  have hv2 : (padicValNat 2 (N + 1) : ℤ) = ∑ i, h i * (padicValNat 2 (t i + 1) : ℤ) := by
    rw [← v2', padicValNat.eq_zero_of_not_dvd hodd]; simp
  refine ⟨(m : ℤ), by omega, by omega, ?_, by exact_mod_cast h3m, ?_⟩
  · rw [Int.odd_coe_nat, Nat.odd_iff]; omega
  · have hE' : (∑ i, h i * (padicValNat 2 (t i + 1) : ℤ)).toNat = padicValNat 2 (N + 1) := by
      rw [← hv2]; simp
    rw [hE', ← hnT]
    have : (N : ℤ) + 1 = ((N + 1 : ℕ) : ℤ) := by push_cast; ring
    rw [this, Int.toNat_natCast]
    have hd : 2 ^ padicValNat 2 (N + 1) ∣ N + 1 := pow_padicValNat_dvd
    have : 2 ^ padicValNat 2 (N + 1) * oddPart (N + 1) = N + 1 := by
      unfold oddPart; exact Nat.mul_div_cancel' hd
    have h2 : ((2 ^ padicValNat 2 (N + 1) * oddPart (N + 1) : ℕ) : ℤ) = ((N + 1 : ℕ) : ℤ) := by
      rw [this]
    push_cast at h2
    rw [h2]; omega

theorem accepted_of_inv {k : ℕ} (t : Fin k → ℕ) (h : Fin k → ℤ) (T : ℕ) (hT : 0 < T)
    (hr : ratio t h = 1 + 1 / (T : ℚ)) :
    1 < ratio t h ∧ ((T : ℤ) : ℚ) = 1 / (ratio t h - 1) := by
  have hp : (0 : ℚ) < T := by exact_mod_cast hT
  refine ⟨by rw [hr]; have := one_div_pos.2 hp; linarith, ?_⟩
  rw [hr]; push_cast; simp

theorem psi_support (a b T : ℕ) (ha : 0 < a) (hb : 0 < b) (hT : 0 < T)
    (hpsi : (T : ℚ) = Psi a b) (p : ℕ) (hp : p.Prime) (hd : p ∣ T * (T + 1)) :
    p ∣ a * (a + 1) ∨ p ∣ b * (b + 1) := by
  have ha' : (0 : ℚ) < a := by exact_mod_cast ha
  have hb' : (0 : ℚ) < b := by exact_mod_cast hb
  have hr : ratio ![a, b] ![1, 1] = 1 + 1 / (T : ℚ) := by
    rw [hpsi]
    simp only [ratio, Fin.prod_univ_two, Psi]
    simp
    field_simp
    ring
  obtain ⟨h1, h2⟩ := accepted_of_inv _ _ T hT hr
  have := supportedBy_of_accepted ![a, b] ![1, 1] (T : ℤ)
    (fun i => by fin_cases i <;> simpa) h1 h2 p hp (by exact_mod_cast hd)
  obtain ⟨i, hi⟩ := this
  fin_cases i
  · exact Or.inl hi
  · exact Or.inr hi

theorem xi_support (a b c T : ℕ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hT : 0 < T)
    (hxi : (T : ℚ) = Xi a b c) (p : ℕ) (hp : p.Prime) (hd : p ∣ T * (T + 1)) :
    p ∣ a * (a + 1) ∨ p ∣ b * (b + 1) ∨ p ∣ c * (c + 1) := by
  have ha' : (0 : ℚ) < a := by exact_mod_cast ha
  have hb' : (0 : ℚ) < b := by exact_mod_cast hb
  have hc' : (0 : ℚ) < c := by exact_mod_cast hc
  have hT' : (0 : ℚ) < T := by exact_mod_cast hT
  have hD : (c : ℚ) * ((a : ℚ) + b + 1) - (a : ℚ) * b ≠ 0 := fun h0 => by
    rw [Xi, h0, div_zero] at hxi; linarith
  have hr : ratio ![a, b, c] ![1, 1, -1] = 1 + 1 / (T : ℚ) := by
    rw [hxi]
    simp only [ratio, Fin.prod_univ_three, Xi]
    simp
    field_simp
    ring
  obtain ⟨h1, h2⟩ := accepted_of_inv _ _ T hT hr
  have := supportedBy_of_accepted ![a, b, c] ![1, 1, -1] (T : ℤ)
    (fun i => by fin_cases i <;> simpa) h1 h2 p hp (by exact_mod_cast hd)
  obtain ⟨i, hi⟩ := this
  fin_cases i
  · exact Or.inl hi
  · exact Or.inr (Or.inl hi)
  · exact Or.inr (Or.inr hi)

/-- Claim L7857. -/
theorem claim : statement :=
  ⟨fun _ t h T ht hR hT => supportedBy_of_accepted t h T ht hR hT,
    fun _ t n h T hn hR hT hsum hE => unit_offset t n h T hn hR hT hsum hE,
    fun a b T ha hb hT hpsi p hp hd => psi_support a b T ha hb hT hpsi p hp hd,
    fun a b c T ha hb hc hT hxi p hp hd => xi_support a b c T ha hb hc hT hxi p hp hd⟩

end Collatz.L7857
