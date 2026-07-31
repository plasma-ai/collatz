/-
CONVERGE 70.4 new work: the L326 GLOBAL CAP at the sharper rational constant
`40/27`, with the filed `L581GlobalCap` recovered as a corollary.

`40/27 = 1.481481... < (10/9) e^{1/3} = 1.550680... < 1552/1000`, so this is a
strict strengthening of L326's filed GLOBAL CAP sentence -- proved by the same
exact-rational route, with no `Real.exp` and no logarithm.

Plain namespace content: no `Collatz.L<n>` claim surface.
-/
import Collatz.G2Divergence.L581_SupercriticalCountEscape.GlobalCapDischarge

namespace Collatz

set_option maxHeartbeats 2000000

/-- **L326 GLOBAL CAP at the sharper constant `40/27`.**

The head factor of a `3`-divisible first odd point is at most `10/9`, and the
coprime-to-six tail is capped by `4/3` (`l581_coprime_six_prod_pow9_le`, whose
constant is attained at `T = {1}` and so cannot be lowered).  Their product
`40/27` is strictly below the card's analytic constant `(10/9) e^{1/3}`. -/
theorem l581_globalCap_sharp_of_orbit {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r : ℕ)
    (hinj : Function.Injective (l581OddPoint x r)) :
    ∀ k : ℕ, 1 ≤ k →
      (l581OddP x r k) ^ 9 ≤ ((40 : ℚ) / 27) ^ 9 * (3 * (k : ℚ) - 2) := by
  classical
  intro k hk
  have hinf := l581_tail_odd_times_infinite hpos hT r
  let g : ℕ → ℕ := fun j => (l581OddPoint x r j).toNat
  have hpointpos : ∀ j : ℕ, (1 : ℤ) ≤ l581OddPoint x r j := by
    intro j
    simpa [l581OddPoint] using hpos (r + l581OddTime x r j)
  have hcast : ∀ j : ℕ, ((g j : ℕ) : ℤ) = l581OddPoint x r j := by
    intro j
    dsimp [g]
    exact Int.toNat_of_nonneg (by have := hpointpos j; omega)
  have hcastQ : ∀ j : ℕ, ((g j : ℕ) : ℚ) = (l581OddPoint x r j : ℚ) := by
    intro j
    exact_mod_cast hcast j
  have hodd : ∀ j : ℕ, Odd (g j) := by
    intro j
    have hjodd : Odd (l581OddPoint x r j) := by
      simpa [l581OddPoint, l581OddTime] using Nat.nth_mem_of_infinite hinf j
    rwa [← hcast j, Int.odd_coe_nat] at hjodd
  have hginj : Function.Injective g := by
    intro a b hab
    apply hinj
    calc
      l581OddPoint x r a = ((g a : ℕ) : ℤ) := (hcast a).symm
      _ = ((g b : ℕ) : ℤ) := by exact_mod_cast hab
      _ = l581OddPoint x r b := hcast b
  have hprod_image : ∀ S : Finset ℕ,
      (∏ m ∈ S.image g, (1 + 1 / (3 * (m : ℚ)))) =
        ∏ j ∈ S, (1 + 1 / (3 * (l581OddPoint x r j : ℚ))) := by
    intro S
    calc
      (∏ m ∈ S.image g, (1 + 1 / (3 * (m : ℚ)))) =
          ∏ j ∈ S, (1 + 1 / (3 * (g j : ℚ))) := Finset.prod_image hginj.injOn
      _ = ∏ j ∈ S, (1 + 1 / (3 * (l581OddPoint x r j : ℚ))) := by
            apply Finset.prod_congr rfl
            intro j _
            rw [hcastQ j]
  have hlinear : (0 : ℚ) ≤ 3 * (k : ℚ) - 2 := by
    have hkQ : (1 : ℚ) ≤ (k : ℚ) := by exact_mod_cast hk
    linarith
  by_cases hthree0 : (3 : ℤ) ∣ l581OddPoint x r 0
  · -- the first odd point is divisible by 3: its factor is at most 10/9
    have hx0ge : (3 : ℤ) ≤ l581OddPoint x r 0 := by
      obtain ⟨c, hc⟩ := hthree0
      have hcpos : (1 : ℤ) ≤ c := by
        have := hpointpos 0
        rw [hc] at this
        omega
      rw [hc]
      nlinarith
    have hx0geQ : (3 : ℚ) ≤ (l581OddPoint x r 0 : ℚ) := by exact_mod_cast hx0ge
    have hinv0 : (1 : ℚ) / (3 * (l581OddPoint x r 0 : ℚ)) ≤ 1 / 9 := by
      apply (div_le_div_iff₀
        (by positivity : (0 : ℚ) < 3 * (l581OddPoint x r 0 : ℚ))
        (by norm_num : (0 : ℚ) < 9)).2
      nlinarith
    have hfac0 : 1 + 1 / (3 * (l581OddPoint x r 0 : ℚ)) ≤ (10 : ℚ) / 9 := by
      norm_num at *
      linarith
    have hfac09 : (1 + 1 / (3 * (l581OddPoint x r 0 : ℚ))) ^ 9 ≤ ((10 : ℚ) / 9) ^ 9 :=
      pow_le_pow_left₀ (by positivity) hfac0 9
    by_cases hk1 : k = 1
    · subst k
      rw [show l581OddP x r 1 = 1 + 1 / (3 * (l581OddPoint x r 0 : ℚ)) by
        simp [l581OddP]]
      calc
        (1 + 1 / (3 * (l581OddPoint x r 0 : ℚ))) ^ 9 ≤ ((40 : ℚ) / 27) ^ 9 :=
          hfac09.trans (pow_le_pow_left₀ (by norm_num)
            (by norm_num : (10 : ℚ) / 9 ≤ 40 / 27) 9)
        _ = ((40 : ℚ) / 27) ^ 9 * (3 * (1 : ℚ) - 2) := by norm_num
    · have hk2 : 2 ≤ k := by omega
      let S : Finset ℕ := Finset.Ico 1 k
      let V : Finset ℕ := S.image g
      have hSne : S.Nonempty := by
        refine ⟨1, ?_⟩
        simp [S]
        omega
      have hVne : V.Nonempty := hSne.image g
      have hVcard : V.card = k - 1 := by
        dsimp [V]
        rw [Finset.card_image_of_injOn hginj.injOn]
        simp [S]
      have hVfacts : ∀ m ∈ V, Odd m ∧ ¬ (3 ∣ m) := by
        intro m hm
        simp only [V, Finset.mem_image] at hm
        obtain ⟨j, hjS, rfl⟩ := hm
        have hj1 : 1 ≤ j := by
          simp only [S, Finset.mem_Ico] at hjS
          omega
        refine ⟨hodd j, ?_⟩
        intro hd
        apply l581_oddPoint_not_three_dvd hpos hT r hj1
        rw [← hcast j]
        exact_mod_cast hd
      have htail := l581_coprime_six_prod_pow9_le V hVne hVfacts
      have htailprod :
          (∏ j ∈ S, (1 + 1 / (3 * (l581OddPoint x r j : ℚ)))) ^ 9 ≤
            ((4 : ℚ) / 3) ^ 9 * (3 * ((k - 1 : ℕ) : ℚ) - 2) := by
        rw [← hprod_image S, ← hVcard]
        exact htail
      have htailnonneg : 0 ≤ (3 : ℚ) * ((k - 1 : ℕ) : ℚ) - 2 := by
        have : (1 : ℚ) ≤ ((k - 1 : ℕ) : ℚ) := by
          exact_mod_cast (show 1 ≤ k - 1 by omega)
        linarith
      have htailbasepos :
          (0 : ℚ) < ∏ j ∈ S, (1 + 1 / (3 * (l581OddPoint x r j : ℚ))) := by
        apply Finset.prod_pos
        intro j _
        have := l581OddPoint_pos hpos r j
        positivity
      have hmul :
          (1 + 1 / (3 * (l581OddPoint x r 0 : ℚ))) ^ 9 *
              (∏ j ∈ S, (1 + 1 / (3 * (l581OddPoint x r j : ℚ)))) ^ 9 ≤
            ((10 : ℚ) / 9) ^ 9 *
              (((4 : ℚ) / 3) ^ 9 * (3 * ((k - 1 : ℕ) : ℚ) - 2)) :=
        mul_le_mul hfac09 htailprod (pow_nonneg htailbasepos.le 9) (by positivity)
      -- the sharp constant: (10/9)(4/3) = 40/27, with EQUALITY, not a weakening
      have hconst : ((10 : ℚ) / 9) ^ 9 * ((4 : ℚ) / 3) ^ 9 = ((40 : ℚ) / 27) ^ 9 := by
        rw [← mul_pow]
        norm_num
      have hshort : (3 : ℚ) * ((k - 1 : ℕ) : ℚ) - 2 ≤ 3 * (k : ℚ) - 2 := by
        rw [Nat.cast_sub (by omega : 1 ≤ k)]
        push_cast
        linarith
      have hfinal :
          ((10 : ℚ) / 9) ^ 9 * (((4 : ℚ) / 3) ^ 9 * (3 * ((k - 1 : ℕ) : ℚ) - 2)) ≤
            ((40 : ℚ) / 27) ^ 9 * (3 * (k : ℚ) - 2) := by
        calc
          ((10 : ℚ) / 9) ^ 9 * (((4 : ℚ) / 3) ^ 9 * (3 * ((k - 1 : ℕ) : ℚ) - 2)) =
              ((40 : ℚ) / 27) ^ 9 * (3 * ((k - 1 : ℕ) : ℚ) - 2) := by
                rw [← hconst]; ring
          _ ≤ ((40 : ℚ) / 27) ^ 9 * (3 * (k : ℚ) - 2) :=
              mul_le_mul_of_nonneg_left hshort (by positivity)
      have hrange : Finset.range k = insert 0 S := by
        ext j
        simp [S]
        omega
      rw [l581OddP, hrange, Finset.prod_insert (by simp [S]), mul_pow]
      exact hmul.trans hfinal
  · -- no odd point is divisible by 3: the whole prefix is one coprime packing
    let S : Finset ℕ := Finset.range k
    let V : Finset ℕ := S.image g
    have hSne : S.Nonempty := by
      refine ⟨0, ?_⟩
      simp [S]
      omega
    have hVne : V.Nonempty := hSne.image g
    have hVcard : V.card = k := by
      dsimp [V]
      rw [Finset.card_image_of_injOn hginj.injOn]
      simp [S]
    have hVfacts : ∀ m ∈ V, Odd m ∧ ¬ (3 ∣ m) := by
      intro m hm
      simp only [V, Finset.mem_image] at hm
      obtain ⟨j, hjS, rfl⟩ := hm
      refine ⟨hodd j, ?_⟩
      intro hd
      have hdInt : (3 : ℤ) ∣ l581OddPoint x r j := by
        rw [← hcast j]
        exact_mod_cast hd
      by_cases hj0 : j = 0
      · subst j
        exact hthree0 hdInt
      · exact l581_oddPoint_not_three_dvd hpos hT r (by omega) hdInt
    have hpack := l581_coprime_six_prod_pow9_le V hVne hVfacts
    have hC : ((4 : ℚ) / 3) ^ 9 ≤ ((40 : ℚ) / 27) ^ 9 := by
      apply pow_le_pow_left₀ (by norm_num)
      norm_num
    calc
      (l581OddP x r k) ^ 9 = (∏ m ∈ V, (1 + 1 / (3 * (m : ℚ)))) ^ 9 := by
            rw [l581OddP, hprod_image S]
      _ ≤ ((4 : ℚ) / 3) ^ 9 * (3 * (V.card : ℚ) - 2) := hpack
      _ = ((4 : ℚ) / 3) ^ 9 * (3 * (k : ℚ) - 2) := by rw [hVcard]
      _ ≤ ((40 : ℚ) / 27) ^ 9 * (3 * (k : ℚ) - 2) :=
          mul_le_mul_of_nonneg_right hC hlinear

/-- The filed `L581GlobalCap` interface follows from the sharper cap, since
`40/27 < 1552/1000`.  This exhibits the landed discharge as factoring through a
strictly stronger rational bound. -/
theorem l581_globalCap_of_orbit_via_sharp {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r : ℕ) :
    L581GlobalCap x r := by
  intro hinj k hk
  have hsharp := l581_globalCap_sharp_of_orbit hpos hT r hinj k hk
  have hC : ((40 : ℚ) / 27) ^ 9 ≤ ((1552 : ℚ) / 1000) ^ 9 := by
    apply pow_le_pow_left₀ (by norm_num)
    norm_num
  have hlinear : (0 : ℚ) ≤ 3 * (k : ℚ) - 2 := by
    have hkQ : (1 : ℚ) ≤ (k : ℚ) := by exact_mod_cast hk
    linarith
  exact hsharp.trans (mul_le_mul_of_nonneg_right hC hlinear)

end Collatz
