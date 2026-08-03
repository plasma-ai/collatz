/-
Collatz/G2Divergence/L581_SupercriticalCountEscape/GlobalCap.lean
-- plain kernel content: L326's PRIMARY statement (the global cap) implies the
-- L581-PI fragment's divergence interface.

`Clause326iii.lean` exposes L326's *corollary* (iii).  This module proves
corollary (iii)'s content from L326's GLOBAL CAP together with facts about
positive shortcut orbits that are provable outright:

* the mod-3 lemma (L325(b)): no odd point after the first is divisible by 3 --
  proved here from the recurrence;
* the packing floor `max_{j<p} x_j >= 3p-5` -- proved here from
  pairwise-distinctness, oddness and the mod-3 lemma.

So the exposed hypothesis drops from the corollary to the primary statement.
-/
import Collatz.G2Divergence.L581_SupercriticalCountEscape.Clause326iii

namespace Collatz

set_option maxHeartbeats 1000000

/-! ## Integer form of an all-even run -/

/-- Over an all-even run the value is recovered by doubling: this is the exact
integer companion of `l581A_le_of_even_interval`. -/
theorem l581_even_interval_pow {x : ℕ → ℤ}
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n)) {N : ℕ} :
    ∀ {d : ℕ}, (∀ e < d, ¬ Odd (x (N + e))) →
      2 ^ d * x (N + d) = x N
  | 0, _ => by simp
  | d + 1, heven => by
      have hstep : 2 * x (N + 1) = x N := by
        have h := TInt_of_even (q := (3 : ℤ)) (c := (1 : ℤ))
          (heven 0 (by omega))
        simp only [Nat.add_zero] at h
        rw [← hT N] at h
        exact h
      have hrest :
          2 ^ d * x ((N + 1) + d) = x (N + 1) := by
        refine l581_even_interval_pow hT (N := N + 1) (d := d) ?_
        intro e he
        have := heven (e + 1) (by omega)
        simpa [show N + (e + 1) = N + 1 + e by omega] using this
      calc 2 ^ (d + 1) * x (N + (d + 1))
          = 2 * (2 ^ d * x ((N + 1) + d)) := by
            rw [show N + (d + 1) = (N + 1) + d by omega]; ring
        _ = 2 * x (N + 1) := by rw [hrest]
        _ = x N := hstep

/-! ## The mod-3 lemma (L325(b)) for the tail's odd points -/

/-- Between consecutive odd times every letter is even. -/
theorem l581_even_between_oddTimes {x : ℕ → ℤ} {r : ℕ}
    (hinf : {N : ℕ | Odd (x (r + N))}.Infinite) {p t : ℕ}
    (hlow : l581OddTime x r p < t)
    (hhigh : t < l581OddTime x r (p + 1)) :
    ¬ Odd (x (r + t)) := by
  classical
  intro hodd
  have hcount : Nat.nth (fun N => Odd (x (r + N)))
      (Nat.count (fun N => Odd (x (r + N))) t) = t :=
    Nat.nth_count hodd
  set k := Nat.count (fun N => Odd (x (r + N))) t with hk
  have hpk : p < k := by
    have : Nat.nth (fun N => Odd (x (r + N))) p <
        Nat.nth (fun N => Odd (x (r + N))) k := by
      simpa [hcount, l581OddTime] using hlow
    exact (Nat.nth_lt_nth hinf).mp this
  have hkp : k < p + 1 := by
    have : Nat.nth (fun N => Odd (x (r + N))) k <
        Nat.nth (fun N => Odd (x (r + N))) (p + 1) := by
      simpa [hcount, l581OddTime] using hhigh
    exact (Nat.nth_lt_nth hinf).mp this
  omega

/-- **L325(b) for the tail.** No odd point after the first is divisible by `3`.
One odd step gives `2 x' = 3 x + 1`, the following even run only doubles, so
`2^(d+1) x_{p+1} = 3 x_p + 1`; reducing mod `3` would force `3 ∣ 1`. -/
theorem l581_oddPoint_not_three_dvd {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r : ℕ) {p : ℕ} (hp : 1 ≤ p) :
    ¬ ((3 : ℤ) ∣ l581OddPoint x r p) := by
  classical
  have hinf := l581_tail_odd_times_infinite hpos hT r
  obtain ⟨q, hq⟩ : ∃ q, p = q + 1 := ⟨p - 1, by omega⟩
  subst hq
  set a := l581OddTime x r q with ha
  set b := l581OddTime x r (q + 1) with hb
  have hab : a < b := by
    rw [ha, hb, l581OddTime, l581OddTime]
    exact (Nat.nth_lt_nth hinf).mpr (by omega)
  -- the odd step out of the `q`-th odd point
  have haodd : Odd (x (r + a)) := by
    rw [ha, l581OddTime]
    exact Nat.nth_mem_of_infinite hinf q
  have hstep : 2 * x (r + a + 1) = 3 * x (r + a) + 1 := by
    have h := TInt_of_odd (q := (3 : ℤ)) (c := (1 : ℤ))
      ⟨1, by norm_num⟩ ⟨0, by norm_num⟩ haodd
    rw [← hT (r + a)] at h
    exact h
  -- the even run from there to the next odd point
  set d := b - a - 1 with hd
  have hbd : r + b = (r + a + 1) + d := by omega
  have heven : ∀ e < d, ¬ Odd (x ((r + a + 1) + e)) := by
    intro e he
    have hrange : a < a + 1 + e ∧ a + 1 + e < b := by omega
    have := l581_even_between_oddTimes (r := r) hinf
      (p := q) (t := a + 1 + e) (by rw [← ha]; omega) (by rw [← hb]; omega)
    simpa [show r + (a + 1 + e) = r + a + 1 + e by omega] using this
  have hrun : 2 ^ d * x ((r + a + 1) + d) = x (r + a + 1) :=
    l581_even_interval_pow hT heven
  -- combine
  have hcombined :
      2 ^ (d + 1) * x (r + b) = 3 * x (r + a) + 1 := by
    rw [hbd]
    calc 2 ^ (d + 1) * x ((r + a + 1) + d)
        = 2 * (2 ^ d * x ((r + a + 1) + d)) := by ring
      _ = 2 * x (r + a + 1) := by rw [hrun]
      _ = 3 * x (r + a) + 1 := hstep
  intro hdvd
  have hdvd' : (3 : ℤ) ∣ x (r + b) := by
    simpa [l581OddPoint, ← hb] using hdvd
  obtain ⟨c, hc⟩ := hdvd'
  rw [hc] at hcombined
  have hthree : (3 : ℤ) ∣ (1 : ℤ) :=
    ⟨2 ^ (d + 1) * c - x (r + a), by linear_combination -hcombined⟩
  norm_num at hthree

/-! ## The packing floor `max_{j<p} x_j >= 3p-5` -/

/-- `l581H6` enumerates the positive integers coprime to `6` in increasing
order: `1 ↦ 1, 5 ↦ 2, 7 ↦ 3, 11 ↦ 4, 13 ↦ 5, …`.  Its defining property is
`3 * l581H6 t ≤ t + 2`, which is where the card's constant `3p-5` comes from. -/
def l581H6 (t : ℕ) : ℕ :=
  2 * (t / 6) + (if t % 6 = 1 then 1 else 2)

/-- Positive integers coprime to `6` are sparse: any finite set of them bounded
by `M` has `3 * card ≤ M + 2`.  (`1, 5, 7, 11, 13, …` — two per period of six.) -/
theorem l581_card_le_of_coprime_six {M : ℕ} {T : Finset ℕ}
    (hT : ∀ t ∈ T, Odd t ∧ ¬ (3 ∣ t) ∧ t ≤ M) :
    3 * T.card ≤ M + 2 := by
  classical
  have hkey : ∀ t ∈ T, (t % 6 = 1 ∨ t % 6 = 5) ∧ t ≤ M := by
    intro t ht
    obtain ⟨hodd, h3, hle⟩ := hT t ht
    have h2 : t % 2 = 1 := Nat.odd_iff.mp hodd
    have h3' : t % 3 ≠ 0 := fun h => h3 (Nat.dvd_of_mod_eq_zero h)
    exact ⟨by omega, hle⟩
  have hmaps : Set.MapsTo l581H6 ↑T ↑(Finset.Icc 1 ((M + 2) / 3)) := by
    intro t ht
    obtain ⟨h6, hle⟩ := hkey t (by simpa using ht)
    have hdm := Nat.div_add_mod t 6
    simp only [Finset.coe_Icc, Set.mem_Icc, l581H6]
    refine ⟨?_, ?_⟩
    · split <;> omega
    · split <;> omega
  have hinj : Set.InjOn l581H6 ↑T := by
    intro a ha b hb hab
    obtain ⟨h6a, _⟩ := hkey a (by simpa using ha)
    obtain ⟨h6b, _⟩ := hkey b (by simpa using hb)
    have hda := Nat.div_add_mod a 6
    have hdb := Nat.div_add_mod b 6
    simp only [l581H6] at hab
    split at hab <;> split at hab <;> omega
  have hcard := Finset.card_le_card_of_injOn l581H6 hmaps hinj
  rw [Nat.card_Icc] at hcard
  omega

/-- **The packing floor, proved.**  This is the first conjunct of the filed
L326(iii): among the first `p` odd points of a positive shortcut tail with
pairwise distinct values, some index carries a value at least `3p-5`.  The
ingredients are distinctness, oddness, and the mod-3 lemma above — no cap and no
divergence input. -/
theorem l581_oddPoint_max_ge {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    {r : ℕ} (hinj : Function.Injective (l581OddPoint x r))
    {p : ℕ} (hp : 2 ≤ p) :
    ∃ j : ℕ, j < p ∧ 3 * (p : ℤ) - 5 ≤ l581OddPoint x r j := by
  classical
  have hinf := l581_tail_odd_times_infinite hpos hT r
  -- every odd point at index ≥ 1 is a positive odd integer coprime to 3
  have hoddval : ∀ j : ℕ, Odd (l581OddPoint x r j) := by
    intro j
    simpa [l581OddPoint, l581OddTime] using Nat.nth_mem_of_infinite hinf j
  have hposval : ∀ j : ℕ, (1 : ℤ) ≤ l581OddPoint x r j := by
    intro j
    simpa [l581OddPoint] using hpos (r + l581OddTime x r j)
  have hcast : ∀ j : ℕ,
      ((l581OddPoint x r j).toNat : ℤ) = l581OddPoint x r j := by
    intro j
    exact Int.toNat_of_nonneg (by have := hposval j; omega)
  set S : Finset ℕ := Finset.Ico 1 p with hS
  have hSne : S.Nonempty := ⟨1, by simp [hS]; omega⟩
  obtain ⟨j₀, hj₀S, hj₀max⟩ :=
    S.exists_max_image (fun j => (l581OddPoint x r j).toNat) hSne
  set M : ℕ := (l581OddPoint x r j₀).toNat with hM
  -- the odd values at indices `1 ≤ j < p`, viewed in ℕ, are coprime to 6 and ≤ M
  have hTfacts : ∀ j ∈ S,
      Odd ((l581OddPoint x r j).toNat) ∧
        ¬ (3 ∣ (l581OddPoint x r j).toNat) ∧
        (l581OddPoint x r j).toNat ≤ M := by
    intro j hjS
    have hj1 : 1 ≤ j := by simp only [hS, Finset.mem_Ico] at hjS; omega
    refine ⟨?_, ?_, hj₀max j hjS⟩
    · have := hoddval j
      rwa [← hcast j, Int.odd_coe_nat] at this
    · intro hdvd
      refine l581_oddPoint_not_three_dvd hpos hT r hj1 ?_
      rw [← hcast j]
      exact_mod_cast hdvd
  -- so `3 (p-1) ≤ M + 2`
  have hcard := l581_card_le_of_coprime_six
    (M := M) (T := S.image fun j => (l581OddPoint x r j).toNat)
    (by
      intro t ht
      simp only [Finset.mem_image] at ht
      obtain ⟨j, hjS, rfl⟩ := ht
      exact hTfacts j hjS)
  have hcardS : (S.image fun j => (l581OddPoint x r j).toNat).card = p - 1 := by
    rw [Finset.card_image_of_injOn, hS, Nat.card_Ico]
    intro a _ b _ hab
    have hab' : (l581OddPoint x r a).toNat = (l581OddPoint x r b).toNat := hab
    have : l581OddPoint x r a = l581OddPoint x r b := by
      rw [← hcast a, ← hcast b, hab']
    exact hinj this
  rw [hcardS] at hcard
  refine ⟨j₀, ?_, ?_⟩
  · simp only [hS, Finset.mem_Ico] at hj₀S; omega
  · rw [← hcast j₀, ← hM]
    have : 3 * p ≤ M + 5 := by omega
    exact_mod_cast (by omega : 3 * (p : ℤ) - 5 ≤ (M : ℤ))

/-! ## The global cap implies corollary (iii) -/

theorem l581OddP_mono {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r : ℕ) {j k : ℕ} (hjk : j ≤ k) :
    l581OddP x r j ≤ l581OddP x r k := by
  induction k, hjk using Nat.le_induction with
  | base => exact le_refl _
  | succ k hjk ih =>
      have hstep : l581OddP x r (k + 1) =
          l581OddP x r k * (1 + 1 / (3 * (l581OddPoint x r k : ℚ))) := by
        simp [l581OddP, Finset.prod_range_succ]
      have hfac : (1 : ℚ) ≤ 1 + 1 / (3 * (l581OddPoint x r k : ℚ)) := by
        have := l581OddPoint_pos hpos r k
        have hinv : (0 : ℚ) < 1 / (3 * (l581OddPoint x r k : ℚ)) := by positivity
        linarith
      have hPk := l581OddP_pos hpos hT r k
      calc l581OddP x r j ≤ l581OddP x r k := ih
        _ = l581OddP x r k * 1 := by ring
        _ ≤ l581OddP x r k * (1 + 1 / (3 * (l581OddPoint x r k : ℚ))) :=
            mul_le_mul_of_nonneg_left hfac hPk.le
        _ = l581OddP x r (k + 1) := hstep.symm

/-- **L326's GLOBAL CAP as filed**, in exact rational arithmetic.

The card reads: "GLOBAL CAP: for every `k >= 1`,
`P_k <= (10/9) e^{1/3} (3k-2)^{1/9} < (1552/1000)(3k-2)^{1/9}`".  The same two
disclosed weakenings as in `L581Clause326iii` apply and no others: the card's own
certified rational bound `1552/1000` replaces `(10/9) e^{1/3}`, and the ninth
root is cleared by raising both positive sides to the ninth power.  The guard is
L326's pairwise-distinct-odd-points hypothesis, matched exactly. -/
def L581GlobalCap (x : ℕ → ℤ) (r : ℕ) : Prop :=
  Function.Injective (l581OddPoint x r) →
    ∀ k : ℕ, 1 ≤ k →
      (l581OddP x r k) ^ 9 ≤
        ((1552 : ℚ) / 1000) ^ 9 * (3 * (k : ℚ) - 2)

/-- **The global cap implies corollary (iii).**  The cap bounds `P_p`, the
packing floor bounds the argmax value from below, and `P` is monotone — so the
ratio at the argmax is bounded below exactly as clause (iii) states.  Nothing
here consumes divergence beyond the distinctness guard the cap itself carries. -/
theorem l581_clause326iii_of_globalCap {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    {r : ℕ}
    (hcap : L581GlobalCap x r) :
    L581Clause326iii x r := by
  intro hinj p hp
  obtain ⟨j, hjp, hxj⟩ := l581_oddPoint_max_ge hpos hT hinj hp
  refine ⟨j, hjp, ?_⟩
  set C : ℚ := (1552 : ℚ) / 1000 with hC
  set xj : ℚ := (l581OddPoint x r j : ℚ) with hxjdef
  set x0 : ℚ := (l581OddPoint x r 0 : ℚ) with hx0def
  set Pj : ℚ := l581OddP x r j with hPjdef
  have hCpos : (0 : ℚ) < C := by rw [hC]; norm_num
  have hx0pos : (0 : ℚ) < x0 := l581OddPoint_pos hpos r 0
  have hPjpos : (0 : ℚ) < Pj := l581OddP_pos hpos hT r j
  have hPppos : (0 : ℚ) < l581OddP x r p := l581OddP_pos hpos hT r p
  have hA9pos : (0 : ℚ) < 3 * (p : ℚ) - 5 := by
    have : (2 : ℚ) ≤ (p : ℚ) := by exact_mod_cast hp
    linarith
  have hxjpos : (0 : ℚ) < xj := by
    rw [hxjdef]; exact l581OddPoint_pos hpos r j
  have hxjge : 3 * (p : ℚ) - 5 ≤ xj := by
    rw [hxjdef]
    have : ((3 * (p : ℤ) - 5 : ℤ) : ℚ) ≤ ((l581OddPoint x r j : ℤ) : ℚ) := by
      exact_mod_cast hxj
    push_cast at this
    linarith
  -- rewrite the goal's ratio into `C * xj / Pj`
  have hR : C * x0 * l581OddR x r j = C * xj / Pj := by
    unfold l581OddR
    rw [← hxjdef, ← hx0def, ← hPjdef]
    field_simp
  -- the cap, the floor and monotonicity
  have hmono : Pj ≤ l581OddP x r p :=
    l581OddP_mono hpos hT r (le_of_lt hjp)
  have hcap9 : (l581OddP x r p) ^ 9 ≤ C ^ 9 * (3 * (p : ℚ) - 2) := by
    rw [hC]; exact hcap hinj p (by omega)
  have h1 : (3 * (p : ℚ) - 5) ^ 9 ≤ xj ^ 9 :=
    pow_le_pow_left₀ hA9pos.le hxjge 9
  have h2 : Pj ^ 9 ≤ C ^ 9 * (3 * (p : ℚ) - 2) :=
    (pow_le_pow_left₀ hPjpos.le hmono 9).trans hcap9
  have hcleared :
      (3 * (p : ℚ) - 5) ^ 9 * Pj ^ 9 ≤
        (3 * (p : ℚ) - 2) * (C * xj) ^ 9 := by
    calc (3 * (p : ℚ) - 5) ^ 9 * Pj ^ 9
        ≤ xj ^ 9 * (C ^ 9 * (3 * (p : ℚ) - 2)) :=
          mul_le_mul h1 h2 (pow_nonneg hPjpos.le 9) (pow_nonneg hxjpos.le 9)
      _ = (3 * (p : ℚ) - 2) * (C * xj) ^ 9 := by ring
  have hPj9pos : (0 : ℚ) < Pj ^ 9 := by positivity
  rw [hR, div_pow, mul_div_assoc', le_div_iff₀ hPj9pos]
  linarith

/-- The L581 PI core, conditional on L326's **primary** statement. -/
theorem l581_pi_of_globalCap {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x)
    {r W : ℕ}
    (htame : L581TameCofinal x r W)
    (hcap : L581GlobalCap x r) :
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame x r (W + 1) N ∧ B ≤ l581Nu x r N) ∧
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame x r (W + 1) N ∧
          (B : ℚ) ≤ l581S x r N) ∧
    (∀ B : ℕ, ∃ M₀ : ℕ, ∀ M ≥ M₀,
        (B : ℚ) ≤ l581Psi x r (W + 1) M) :=
  l581_pi_of_clause326iii hpos hT haper htame
    (l581_clause326iii_of_globalCap hpos hT hcap)

end Collatz
