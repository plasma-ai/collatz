/-
Collatz/G0Cycles/L2798_ChangedCountQuotientImages/Proof.lean -- proof of
claim L2798.

Wiki claim: wiki/theory/g0_cycles/L2798_changed_count_quotient_images (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Denominators: scaling a source phase by `p 2^(e_i)` gives reduced
  denominator `b / gcd(b, p)` since `b` is odd; after subtracting the
  lifted residue `q` divides the numerator, and dividing by `q` and
  removing the power of two keeps the denominator with an odd numerator
  (`exact_div_parts`, `scaled_den`, `sub_int_num`, `lifted_quotient_den`,
  `oddPart_parts`).
* Target rows: rearranging the defining equations gives the target rows
  and the decorated inverse, and for `b = 1` every target is an odd
  integer (`claim`).
* Period: the `n`-th iterate from `Y_0` is `Y_(n mod k)`, injectivity
  makes the return times the multiples of `k`, so the primitive period and
  the vertex count are `k`, and the sign, exclusion and rank hypotheses
  give the rank-decreasing target (`period_of_cycle`, `claim`).
-/
import Collatz.G0Cycles.L2798_ChangedCountQuotientImages.Statement

namespace Collatz.L2798

open Collatz.L2798

/-- Dividing an exact factor out of the numerator preserves reducedness. -/
private theorem exact_div_parts (x : ℚ) {n : ℕ} {a : ℤ} (hn : n ≠ 0)
    (h : x.num = n * a) :
    (x / n).num = a ∧ (x / n).den = x.den := by
  have hdvd : a ∣ x.num := by
    rw [h]
    exact dvd_mul_left _ _
  have hcop := x.reduced.of_dvd_left (Int.natAbs_dvd_natAbs.mpr hdvd)
  let y : ℚ := ⟨a, x.den, x.den_nz, hcop⟩
  have heq : x / n = y := calc
    x / n = (a : ℚ) / x.den := by
      apply (div_eq_div_iff (Nat.cast_ne_zero.mpr hn) (Nat.cast_ne_zero.mpr x.den_nz)).mpr
      rw [Rat.mul_den_eq_num, mul_comm (a : ℚ)]
      exact_mod_cast h
    _ = y := Rat.num_div_den y
  rw [heq]
  exact ⟨rfl, rfl⟩

private theorem scaled_den (x : ℚ) (p e : ℕ) (hx : Odd x.den) :
    ((p : ℚ) * 2 ^ e * x).den = x.den / Nat.gcd x.den p := by
  have hscale : (p : ℚ) * 2 ^ e = ((p * 2 ^ e : ℕ) : ℚ) := by
    push_cast
    rfl
  rw [hscale, Rat.mul_den, Rat.den_natCast, one_mul, Rat.num_natCast, Int.natAbs_mul,
    Int.natAbs_natCast, x.reduced.gcd_mul_right_cancel,
    (hx.coprime_two_left.pow_left e).gcd_mul_right_cancel, Nat.gcd_comm p x.den]

private theorem sub_int_num (w : ℚ) (r : ℤ) :
    (w - r).num = w.num - w.den * r := by
  have h := (w - (r : ℚ)).mul_den_eq_num.symm
  rw [Rat.sub_intCast_den, sub_mul, Rat.mul_den_eq_num, mul_comm (r : ℚ)] at h
  exact_mod_cast h

private theorem lifted_quotient_den (w : ℚ) {q : ℕ} (r z : ℤ) (hq : q ≠ 0)
    (hr : IsCenteredResidue q w r) :
    ((w - ((r + q * z : ℤ) : ℚ)) / q).den = w.den := by
  obtain ⟨t, ht⟩ := hr.2.2
  have h : (w - ((r + q * z : ℤ) : ℚ)).num = q * (t - w.den * z) := by
    rw [sub_int_num]
    linear_combination ht
  rw [(exact_div_parts _ hq h).2, Rat.sub_intCast_den]

private theorem oddPart_parts (v : ℚ) (hv : v ≠ 0) (hd : Odd v.den) :
    Odd (oddPart v).num ∧ (oddPart v).den = v.den := by
  let s := padicValInt 2 v.num
  have hval : padicValRat 2 v = (s : ℤ) := by
    simp [padicValRat, padicValNat.eq_zero_of_not_dvd hd.not_two_dvd_nat, s]
  obtain ⟨a, ha⟩ := padicValInt_dvd (p := 2) v.num
  have hfactor : v.num = ((2 ^ s : ℕ) : ℤ) * a := by
    simpa [s] using ha
  have hparts := exact_div_parts v (by positivity : 2 ^ s ≠ 0) hfactor
  have heq : oddPart v = v / ((2 ^ s : ℕ) : ℚ) := by
    simp [oddPart, hval]
  have haodd : Odd a := by
    apply Int.odd_iff.mpr
    apply Int.two_dvd_ne_zero.mp
    intro htwo
    have hbad : (2 : ℤ) ^ (s + 1) ∣ v.num := by
      rw [ha, pow_succ]
      exact mul_dvd_mul_left _ htwo
    rcases (padicValInt_dvd_iff (p := 2) _ _).mp hbad with hzero | hle
    · exact (Rat.num_ne_zero.mpr hv) hzero
    · dsimp [s] at hle
      omega
  rw [heq, hparts.1, hparts.2]
  exact ⟨haodd, rfl⟩

open scoped Fin.NatCast in
private theorem period_of_cycle {α : Type*} (f : α → α) {k : ℕ} (hk : 0 < k)
    (Y : Fin k → α) (hY : Function.Injective Y)
    (hedge : ∀ j, Y (finRotate k j) = f (Y j)) :
    Function.minimalPeriod f (Y ⟨0, hk⟩) = k := by
  let : NeZero k := ⟨hk.ne'⟩
  change Function.minimalPeriod f (Y 0) = k
  have orbit (n : ℕ) : f^[n] (Y 0) = Y (n : Fin k) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Function.iterate_succ_apply', ih, ← hedge]
      simp
  have per (n : ℕ) : Function.IsPeriodicPt f n (Y 0) ↔ k ∣ n := by
    change f^[n] (Y 0) = Y 0 ↔ k ∣ n
    rw [orbit, hY.eq_iff, Fin.natCast_eq_zero]
  exact Nat.dvd_antisymm ((per k).mpr dvd_rfl).minimalPeriod_dvd
    ((per _).mp (Function.isPeriodicPt_minimalPeriod f (Y 0)))

open Collatz.L2798 in
/-- Claim L2798. -/
theorem claim : statement := by
  intro m d _ _ K X hprim _ b hb e p q R hp hq _ r0 hr k hk Y ι z _
    hcand hedge hinj _
  have hq0 : q ≠ 0 := by omega
  let V (j : Fin k) := quotientValue p q (e (ι j)) (X (ι j)) (r0 (ι j) + q * z j)
  have denV (j : Fin k) : (V j).den = b / Nat.gcd b p := calc
    (V j).den = ((p : ℚ) * 2 ^ e (ι j) * X (ι j)).den :=
      Collatz.L2798.lifted_quotient_den _ _ (z j) hq0 (hr (ι j))
    _ = (X (ι j)).den / Nat.gcd (X (ι j)).den p :=
      Collatz.L2798.scaled_den _ _ _ (hprim.2.1 (ι j)).2.1
    _ = b / Nat.gcd b p := by rw [hb]
  have hbOdd : Odd b := by
    simpa only [hb] using (hprim.2.1 (ι ⟨0, hk⟩)).2.1
  have hdenOdd : Odd (b / Nat.gcd b p) :=
    Nat.coprime_two_left.mp (hbOdd.coprime_two_left.of_dvd_right
      (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left b p)))
  have parts (j : Fin k) : Odd (Y j).num ∧ (Y j).den = b / Nat.gcd b p := by
    have hvOdd : Odd (V j).den := by rwa [denV]
    have hpart := Collatz.L2798.oddPart_parts (V j) (hcand j).1 hvOdd
    rw [(hcand j).2]
    exact ⟨hpart.1, hpart.2.trans (denV j)⟩
  have cycle : IsOddCycle m d k Y := by
    intro j
    exact ⟨(parts j).1, (parts j).2.symm ▸ hdenOdd, hedge j⟩
  refine ⟨cycle, ?_, fun j => (parts j).2, ?_, ?_,
    Collatz.L2798.period_of_cycle _ hk Y hinj (fun j => (hedge j).2.2), ?_, ?_⟩
  · intro j
    rw [(hedge j).2.2, oddMap]
    exact mul_div_cancel₀ _ (zpow_ne_zero _ (by norm_num : (2 : ℚ) ≠ 0))
  · intro j
    have hp0 : (p : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr hp.pos.ne'
    apply (eq_div_iff (mul_ne_zero hp0 (pow_ne_zero _ (by norm_num)))).mpr
    rw [(hcand j).2, oddPart, mul_assoc (q : ℚ), mul_div_cancel₀ _ (by positivity),
      quotientValue, mul_div_cancel₀ _ (Nat.cast_ne_zero.mpr hq0), sub_add_cancel, mul_comm]
  · simpa using Finset.card_image_of_injective Finset.univ hinj
  · intro hb1 j
    have hj : (Y j).den = 1 := by simpa [hb1] using (parts j).2
    exact ⟨(Y j).num, (parts j).1, (Rat.coe_int_num_of_den_eq_one hj).symm⟩
  · exact fun hs hn hrank => ⟨⟨hk, cycle, hinj⟩, hs, hn, hrank⟩

end Collatz.L2798
