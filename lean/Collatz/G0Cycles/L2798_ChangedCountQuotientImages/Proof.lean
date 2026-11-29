/-
Collatz/G0Cycles/L2798_ChangedCountQuotientImages/Proof.lean -- proof of
claim L2798.

Wiki claim: wiki/theory/g0_cycles/L2798_changed_count_quotient_images (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Cycle bookkeeping: a cyclic family of distinct points along a map has
  minimal period equal to its length (`minimalPeriod_cycle`).
* Full denominator: the scaled phase `p 2^e X` has reduced denominator
  `b / gcd(b, p)` (`den_scaled`); a centered-residue lift divides out
  exactly, so the quotient is `v / b0` with `v` coprime to `b0`
  (`cand_spec`), and removing the power of two leaves the reduced
  denominator `b0` and an odd numerator (`oddPart_div`).
* The claim composes: the edge hypotheses give the odd cycle and its
  literal rows, the decoration identity is `V = 2^s Y` rearranged, the
  period is `minimalPeriod_cycle`, integrality is denominator one, and
  the rank-decreasing clause repackages its acceptance tests.
-/
import Collatz.G0Cycles.L2798_ChangedCountQuotientImages.Statement

namespace Collatz.L2798

lemma padicValRat_two_odd_int (c : ℤ) (h : Odd c) : padicValRat 2 (c : ℚ) = 0 := by
  rw [padicValRat.of_int]
  have : ¬ (2 : ℕ) ∣ c.natAbs := by
    rw [← even_iff_two_dvd]
    rw [Int.natAbs_even]; exact Int.not_even_iff_odd.mpr h
  simp [padicValInt, padicValNat.eq_zero_of_not_dvd this]

lemma minimalPeriod_cycle {α : Type} (T : α → α) (k : ℕ) (hk : 0 < k) (Y : Fin k → α)
    (hinj : Function.Injective Y) (hY : ∀ j, Y (finRotate k j) = T (Y j)) :
    Function.minimalPeriod T (Y ⟨0, hk⟩) = k := by
  obtain ⟨k, rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  have hiter : ∀ n (hn : n < k + 1), T^[n] (Y ⟨0, hk⟩) = Y ⟨n, hn⟩ := by
    intro n
    induction n with
    | zero => intro hn; rfl
    | succ n ih =>
      intro hn
      rw [Function.iterate_succ_apply', ih (by omega), ← hY, finRotate_of_lt (by omega)]
  have hper : Function.IsPeriodicPt T (k + 1) (Y ⟨0, hk⟩) := by
    have h1 : T^[k] (Y ⟨0, hk⟩) = Y ⟨k, by omega⟩ := hiter _ (by omega)
    unfold Function.IsPeriodicPt Function.IsFixedPt
    rw [Function.iterate_succ_apply', h1, ← hY]
    have : Fin.last k = ⟨k, by omega⟩ := rfl
    rw [← this, finRotate_last]
    rfl
  apply le_antisymm (hper.minimalPeriod_le (by omega))
  by_contra hlt
  rw [not_le] at hlt
  have hpos : 0 < Function.minimalPeriod T (Y ⟨0, hk⟩) := hper.minimalPeriod_pos (by omega)
  have h2 := Function.iterate_minimalPeriod (f := T) (x := Y ⟨0, hk⟩)
  rw [hiter _ (by omega)] at h2
  have := congrArg Fin.val (hinj h2)
  simp only at this
  omega

lemma int_two_pow_mul_odd (v : ℤ) (hv : v ≠ 0) : ∃ (s : ℕ) (v' : ℤ), Odd v' ∧ v = 2 ^ s * v' := by
  obtain ⟨s, m, hm, hsm⟩ := Nat.exists_eq_two_pow_mul_odd (Int.natAbs_ne_zero.mpr hv)
  rcases Int.natAbs_eq v with h | h
  · refine ⟨s, m, by exact_mod_cast hm, ?_⟩
    rw [h, hsm]; push_cast; ring
  · refine ⟨s, -m, (by exact_mod_cast hm : Odd (m : ℤ)).neg, ?_⟩
    rw [h, hsm]; push_cast; ring

lemma oddPart_div (v : ℤ) (b0 : ℕ) (hb0 : Odd b0) (hv : v ≠ 0)
    (hc : IsCoprime v (b0 : ℤ)) :
    ∃ s : ℕ, ((v : ℚ) / b0 = 2 ^ s * oddPart ((v : ℚ) / b0)) ∧
      padicValRat 2 ((v : ℚ) / b0) = s ∧ (oddPart ((v : ℚ) / b0)).den = b0 ∧
      Odd (oddPart ((v : ℚ) / b0)).num := by
  obtain ⟨s, v', hv', hvv⟩ := int_two_pow_mul_odd v hv
  have hb0z : Odd (b0 : ℤ) := by exact_mod_cast hb0
  have hb0q : (b0 : ℚ) ≠ 0 := by
    have : b0 ≠ 0 := by rintro rfl; simp at hb0
    exact_mod_cast this
  have hv'0 : v' ≠ 0 := by rintro rfl; simp at hv'
  have hval : padicValRat 2 ((v : ℚ) / b0) = s := by
    have hvq : (v : ℚ) ≠ 0 := by exact_mod_cast hv
    have h22 : padicValRat 2 (2 : ℚ) = 1 := by
      simpa using padicValRat.self (p := 2) (by norm_num)
    have h1 : padicValRat 2 (v : ℚ) = s := by
      have : (v : ℚ) = (2 : ℚ) ^ s * (v' : ℚ) := by rw [hvv]; push_cast; ring
      rw [this, padicValRat.mul (by positivity) (by exact_mod_cast hv'0),
        padicValRat.pow (p := 2) (q := (2 : ℚ)) (k := s), h22,
        padicValRat_two_odd_int v' hv']
      simp
    have h2 : padicValRat 2 (b0 : ℚ) = 0 := by
      have := padicValRat_two_odd_int (b0 : ℤ) hb0z
      simpa using this
    rw [padicValRat.div hvq hb0q, h1, h2]; simp
  have hop : oddPart ((v : ℚ) / b0) = (v' : ℚ) / b0 := by
    unfold oddPart
    rw [hval, zpow_natCast, hvv]
    push_cast
    field_simp
  have hcop' : Nat.Coprime v'.natAbs (b0 : ℤ).natAbs := by
    have : IsCoprime v' (b0 : ℤ) := by
      apply IsCoprime.of_mul_left_right (x := (2 : ℤ) ^ s)
      rw [← hvv]; exact hc
    have h := Int.isCoprime_iff_gcd_eq_one.mp this
    simpa [Int.gcd, Nat.Coprime] using h
  refine ⟨s, ?_, hval, ?_, ?_⟩
  · rw [hop]; field_simp
    rw [hvv]; push_cast; ring
  · rw [hop]
    have := Rat.den_div_eq_of_coprime (a := v') (b := (b0 : ℤ)) (by exact_mod_cast
      (by rintro rfl; simp at hb0 : b0 ≠ 0).bot_lt) hcop'
    simpa using this
  · rw [hop]
    have := Rat.num_div_eq_of_coprime (a := v') (b := (b0 : ℤ)) (by exact_mod_cast
      (by rintro rfl; simp at hb0 : b0 ≠ 0).bot_lt) hcop'
    rw [show ((v' : ℚ) / b0) = ((v' : ℤ) : ℚ) / (((b0 : ℤ)) : ℚ) by push_cast; rfl, this]
    exact hv'

lemma den_scaled (X : ℚ) (b p e : ℕ) (hb : X.den = b) (hbodd : Odd b) (hp : 0 < p) :
    ((p : ℚ) * (2 : ℚ) ^ e * X).den = b / Nat.gcd b p := by
  have hb0 : 0 < b := by rw [← hb]; exact X.den_pos
  obtain ⟨b0, p0, hcop, hbb, hpp⟩ := Nat.exists_coprime b p
  have hg : 0 < Nat.gcd b p := Nat.gcd_pos_of_pos_left _ hb0
  have hb0pos : 0 < b0 := by
    rcases Nat.eq_zero_or_pos b0 with h | h
    · rw [h] at hbb; omega
    · exact h
  generalize Nat.gcd b p = g at hbb hpp hg ⊢
  subst hbb
  subst hpp
  have hdiv : b0 * g / g = b0 := Nat.mul_div_cancel _ hg
  rw [hdiv]
  have hb0odd : Odd b0 := hbodd.of_dvd_nat (dvd_mul_right _ _)
  have hnum : X = (X.num : ℚ) / (b0 * g : ℕ) := by
    have := Rat.num_div_den X
    rw [hb] at this
    exact this.symm
  have hgq : ((g : ℕ) : ℚ) ≠ 0 := by exact_mod_cast hg.ne'
  have hb0q : (b0 : ℚ) ≠ 0 := by exact_mod_cast hb0pos.ne'
  have hw : ((p0 * g : ℕ) : ℚ) * (2 : ℚ) ^ e * X = (((p0 * 2 ^ e * X.num : ℤ)) : ℚ) / ((b0 : ℤ) : ℚ) := by
    generalize X.num = n at hnum ⊢
    rw [hnum]
    push_cast
    field_simp
  have hcn : Nat.Coprime X.num.natAbs b0 := by
    have := X.reduced
    rw [hb] at this
    exact this.coprime_dvd_right (dvd_mul_right _ _)
  have hc2 : Nat.Coprime (2 ^ e) b0 :=
    Nat.Coprime.pow_left e ((Nat.coprime_two_left).mpr hb0odd)
  have hcc : Nat.Coprime (p0 * 2 ^ e * X.num : ℤ).natAbs (b0 : ℤ).natAbs := by
    rw [Int.natAbs_mul, Int.natAbs_mul]
    simp only [Int.natAbs_natCast, Int.natAbs_pow]
    exact Nat.Coprime.mul_left (Nat.Coprime.mul_left hcop.symm hc2) hcn
  rw [hw]
  have := Rat.den_div_eq_of_coprime (a := (p0 * 2 ^ e * X.num : ℤ)) (b := (b0 : ℤ))
    (by exact_mod_cast hb0pos) hcc
  exact_mod_cast this

lemma cand_spec (w : ℚ) (b0 : ℕ) (hb0 : Odd b0) (hden : w.den = b0) (q : ℕ) (hq : 0 < q)
    (r0 z : ℤ) (hdiv : (q : ℤ) ∣ w.num - w.den * r0)
    (hV : (w - ((r0 + q * z : ℤ) : ℚ)) / q ≠ 0) :
    ∃ s : ℕ, (w - ((r0 + q * z : ℤ) : ℚ)) / q
        = 2 ^ s * oddPart ((w - ((r0 + q * z : ℤ) : ℚ)) / q) ∧
      padicValRat 2 ((w - ((r0 + q * z : ℤ) : ℚ)) / q) = s ∧
      (oddPart ((w - ((r0 + q * z : ℤ) : ℚ)) / q)).den = b0 ∧
      Odd (oddPart ((w - ((r0 + q * z : ℤ) : ℚ)) / q)).num := by
  obtain ⟨c, hc⟩ := hdiv
  rw [hden] at hc
  have hb0pos : 0 < b0 := Nat.pos_of_ne_zero (by rintro rfl; simp at hb0)
  have hb0q : (b0 : ℚ) ≠ 0 := by exact_mod_cast hb0pos.ne'
  have hqq : (q : ℚ) ≠ 0 := by exact_mod_cast hq.ne'
  have hw : w = (w.num : ℚ) / b0 := by
    have := Rat.num_div_den w
    rw [hden] at this
    exact this.symm
  have hVeq : (w - ((r0 + q * z : ℤ) : ℚ)) / q = ((c - b0 * z : ℤ) : ℚ) / b0 := by
    have hc' : (w.num : ℚ) = b0 * r0 + q * c := by exact_mod_cast (by linarith : w.num = b0 * r0 + q * c)
    rw [hw, hc']
    push_cast
    field_simp
    ring
  rw [hVeq] at hV ⊢
  have hv : (c - b0 * z : ℤ) ≠ 0 := by
    intro h; apply hV; rw [h]; simp
  have hcop : IsCoprime w.num (b0 : ℤ) := by
    have := w.reduced
    rw [hden] at this
    exact Int.isCoprime_iff_gcd_eq_one.mpr (by simpa [Int.gcd, Nat.Coprime] using this)
  have hcv : IsCoprime (c - b0 * z : ℤ) (b0 : ℤ) := by
    obtain ⟨u, t, hut⟩ := hcop
    refine ⟨u * q, u * (r0 + q * z) + t, ?_⟩
    have : w.num = q * (c - b0 * z) + b0 * (r0 + q * z) := by linarith
    rw [this] at hut
    linarith
  exact oddPart_div _ b0 hb0 hv hcv

theorem claim : statement := by
  intro m d hm hd K X hX hsgn b hb e p q R hp hq hcop r0 hr0 k hk Y ι z hz hcand hedge hinj hcyc
  obtain ⟨hK, hOdd, hXinj⟩ := hX
  have hbodd : Odd b := by
    have := (hOdd ⟨0, hK⟩).2.1
    rwa [hb] at this
  have hb0odd : Odd (b / Nat.gcd b p) :=
    hbodd.of_dvd_nat (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left b p))
  have hp0 : 0 < p := hp.pos
  have hq0 : 0 < q := by omega
  have hspec : ∀ j, ∃ s : ℕ,
      quotientValue p q (e (ι j)) (X (ι j)) (r0 (ι j) + q * z j) = 2 ^ s * Y j ∧
      padicValRat 2 (quotientValue p q (e (ι j)) (X (ι j)) (r0 (ι j) + q * z j)) = s ∧
      (Y j).den = b / Nat.gcd b p ∧ Odd (Y j).num := by
    intro j
    obtain ⟨hne, hYj⟩ := hcand j
    have := cand_spec ((p : ℚ) * (2 : ℚ) ^ e (ι j) * X (ι j)) (b / Nat.gcd b p) hb0odd
      (den_scaled _ b p _ (hb _) hbodd hp0) q hq0 (r0 (ι j)) (z j) (hr0 (ι j)).2.2 hne
    rw [hYj]
    exact this
  have hIsOdd : IsOddCycle m d k Y := by
    intro j
    obtain ⟨s, -, -, hd', hn'⟩ := hspec j
    obtain ⟨h1, h2, h3⟩ := hedge j
    exact ⟨hn', by rw [hd']; exact hb0odd, h1, h2, h3⟩
  refine ⟨hIsOdd, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro j
    obtain ⟨-, -, h3⟩ := hedge j
    rw [h3]
    unfold oddMap
    exact mul_div_cancel₀ _ (zpow_ne_zero _ (by norm_num))
  · intro j
    obtain ⟨s, -, -, hd', -⟩ := hspec j
    exact hd'
  · intro j
    obtain ⟨s, h1, h2, -, -⟩ := hspec j
    rw [h2, zpow_natCast]
    have hqq : (q : ℚ) ≠ 0 := by exact_mod_cast hq0.ne'
    have hpp : (p : ℚ) * (2 : ℚ) ^ e (ι j) ≠ 0 := by positivity
    rw [eq_div_iff hpp]
    rw [mul_assoc, ← h1]
    unfold quotientValue
    field_simp
    ring
  · rw [Finset.card_image_of_injective _ hinj]; simp
  · exact minimalPeriod_cycle _ k hk Y hinj (fun j => (hedge j).2.2)
  · intro hb1 j
    obtain ⟨s, -, -, hd', hn'⟩ := hspec j
    have hd1 : (Y j).den = 1 := by rw [hd', hb1]; simp
    exact ⟨(Y j).num, hn', (Rat.coe_int_num_of_den_eq_one hd1).symm⟩
  · intro h1 h2 h3
    exact ⟨⟨hk, hIsOdd, hinj⟩, h1, h2, h3⟩

end Collatz.L2798
