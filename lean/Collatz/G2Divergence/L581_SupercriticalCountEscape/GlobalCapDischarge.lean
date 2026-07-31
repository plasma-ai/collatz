/-
Scratch candidate for the L326 global-cap discharge.

This module is deliberately plain namespace content: it renders only L326's
GLOBAL CAP sentence and composes the already-landed L581-PI bridge.  It creates
no `Collatz.L<n>` claim surface.
-/
import Collatz.G2Divergence.L581_SupercriticalCountEscape.GlobalCap

namespace Collatz

set_option maxHeartbeats 2000000

/-! ## A rational telescoping substitute for the logarithmic proof -/

/-- A fixed-degree geometric majorant.  Its coefficientwise content is

`1 - (1 - 9t)(1+t)^9 =
  45t^2 + 240t^3 + 630t^4 + 1008t^5 + 1050t^6 +
  720t^7 + 315t^8 + 80t^9 + 9t^10`.
-/
theorem l581_one_add_pow9_le_geometric {t : ℚ}
    (ht : 0 ≤ t) (hlt : 9 * t < 1) :
    (1 + t) ^ 9 ≤ 1 / (1 - 9 * t) := by
  have hpoly :
      0 ≤ 45 * t ^ 2 + 240 * t ^ 3 + 630 * t ^ 4 +
        1008 * t ^ 5 + 1050 * t ^ 6 + 720 * t ^ 7 +
        315 * t ^ 8 + 80 * t ^ 9 + 9 * t ^ 10 := by
    positivity
  have hid :
      1 - (1 - 9 * t) * (1 + t) ^ 9 =
        45 * t ^ 2 + 240 * t ^ 3 + 630 * t ^ 4 +
          1008 * t ^ 5 + 1050 * t ^ 6 + 720 * t ^ 7 +
          315 * t ^ 8 + 80 * t ^ 9 + 9 * t ^ 10 := by
    ring
  have hmul : (1 - 9 * t) * (1 + t) ^ 9 ≤ 1 := by
    linarith
  have hden : 0 < 1 - 9 * t := by linarith
  apply (le_div_iff₀ hden).2
  nlinarith [hmul]

/-- The local factor at a coprime-scale value `m ≥ 4` is bounded by the
telescoping ratio `m/(m-3)`. -/
theorem l581_factor_pow9_le_ratio {m : ℕ} (hm : 4 ≤ m) :
    (1 + 1 / (3 * (m : ℚ))) ^ 9 ≤ (m : ℚ) / ((m : ℚ) - 3) := by
  have hmQ : (4 : ℚ) ≤ (m : ℚ) := by exact_mod_cast hm
  have hmpos : (0 : ℚ) < (m : ℚ) := by linarith
  set t : ℚ := 1 / (3 * (m : ℚ)) with htdef
  have ht : 0 ≤ t := by
    rw [htdef]
    positivity
  have hlt : 9 * t < 1 := by
    rw [htdef]
    have hrewrite :
        9 * (1 / (3 * (m : ℚ))) = 3 / (m : ℚ) := by
      field_simp
      ring
    rw [hrewrite, div_lt_one hmpos]
    linarith
  have hgeom := l581_one_add_pow9_le_geometric ht hlt
  calc
    (1 + 1 / (3 * (m : ℚ))) ^ 9 = (1 + t) ^ 9 := by rw [htdef]
    _ ≤ 1 / (1 - 9 * t) := hgeom
    _ = (m : ℚ) / ((m : ℚ) - 3) := by
      rw [htdef]
      have hm3pos : (0 : ℚ) < (m : ℚ) - 3 := by linarith
      have hden :
          1 - 9 * (1 / (3 * (m : ℚ))) =
            ((m : ℚ) - 3) / (m : ℚ) := by
        field_simp [ne_of_gt hmpos]
        ring
      rw [hden]
      field_simp [ne_of_gt hmpos, ne_of_gt hm3pos]

/-! ## Extremal product over a finite coprime-to-six set -/

/-- A nonempty finite set of distinct positive odd numbers coprime to `3`
obeys the rational ninth-power packing bound.  The proof removes a maximum.
The already-landed counting lemma forces that maximum above `3 card - 2`;
`l581_factor_pow9_le_ratio` then makes the successive bounds telescope. -/
theorem l581_coprime_six_prod_pow9_le (T : Finset ℕ)
    (hne : T.Nonempty)
    (hT : ∀ m ∈ T, Odd m ∧ ¬ (3 ∣ m)) :
    (∏ m ∈ T, (1 + 1 / (3 * (m : ℚ)))) ^ 9 ≤
      ((4 : ℚ) / 3) ^ 9 * (3 * (T.card : ℚ) - 2) := by
  classical
  induction T using Finset.strongInduction with
  | H T ih =>
      let M : ℕ := T.max' hne
      have hMmem : M ∈ T := by
        dsimp [M]
        exact Finset.max'_mem T hne
      let U : Finset ℕ := T.erase M
      have hUsub : U ⊂ T := by
        dsimp [U]
        exact Finset.erase_ssubset hMmem
      have hprod :
          (∏ m ∈ T, (1 + 1 / (3 * (m : ℚ)))) =
            (∏ m ∈ U, (1 + 1 / (3 * (m : ℚ)))) *
              (1 + 1 / (3 * (M : ℚ))) := by
        exact (Finset.prod_erase_mul T
          (fun m : ℕ => (1 + 1 / (3 * (m : ℚ)))) hMmem).symm
      have hcardU : U.card = T.card - 1 := by
        dsimp [U]
        exact Finset.card_erase_of_mem hMmem
      by_cases hUne : U.Nonempty
      · have hUT : ∀ m ∈ U, Odd m ∧ ¬ (3 ∣ m) := by
          intro m hm
          exact hT m (hUsub.subset hm)
        have hIH := ih U hUsub hUne hUT
        set n : ℕ := U.card with hndef
        have hn : 1 ≤ n := by
          rw [hndef]
          exact Finset.one_le_card.mpr hUne
        have hcardT : T.card = n + 1 := by
          rw [hndef] at *
          omega
        have hpack : 3 * T.card ≤ M + 2 := by
          apply l581_card_le_of_coprime_six (M := M) (T := T)
          intro m hm
          obtain ⟨hodd, h3⟩ := hT m hm
          exact ⟨hodd, h3, Finset.le_max' T m hm⟩
        have hMfloorNat : 3 * n + 1 ≤ M := by omega
        have hM4 : 4 ≤ M := by omega
        have hMfloorQ : (3 : ℚ) * (n : ℚ) + 1 ≤ (M : ℚ) := by
          exact_mod_cast hMfloorNat
        have hnQ : (1 : ℚ) ≤ (n : ℚ) := by exact_mod_cast hn
        have hM3pos : (0 : ℚ) < (M : ℚ) - 3 := by
          have hM3Q : (3 : ℚ) < (M : ℚ) := by
            exact_mod_cast (show (3 : ℕ) < M by omega)
          linarith
        have hfac :=
          l581_factor_pow9_le_ratio (m := M) hM4
        have huppernonneg :
            0 ≤ ((4 : ℚ) / 3) ^ 9 * (3 * (U.card : ℚ) - 2) := by
          have : (0 : ℚ) ≤ 3 * (U.card : ℚ) - 2 := by
            rw [← hndef]
            linarith
          positivity
        have hmul :
            ((∏ m ∈ U, (1 + 1 / (3 * (m : ℚ)))) ^ 9) *
                (1 + 1 / (3 * (M : ℚ))) ^ 9 ≤
              (((4 : ℚ) / 3) ^ 9 * (3 * (U.card : ℚ) - 2)) *
                ((M : ℚ) / ((M : ℚ) - 3)) := by
          exact mul_le_mul hIH hfac (by positivity) huppernonneg
        have hratio :
            (3 * (n : ℚ) - 2) *
                ((M : ℚ) / ((M : ℚ) - 3)) ≤
              3 * (n : ℚ) + 1 := by
          calc
            (3 * (n : ℚ) - 2) *
                  ((M : ℚ) / ((M : ℚ) - 3)) =
                ((3 * (n : ℚ) - 2) * (M : ℚ)) /
                  ((M : ℚ) - 3) := by ring
            _ ≤ 3 * (n : ℚ) + 1 := by
              apply (div_le_iff₀ hM3pos).2
              nlinarith
        rw [hprod, mul_pow, hcardT]
        calc
          (∏ m ∈ U, (1 + 1 / (3 * (m : ℚ)))) ^ 9 *
                (1 + 1 / (3 * (M : ℚ))) ^ 9
              ≤ (((4 : ℚ) / 3) ^ 9 *
                    (3 * (U.card : ℚ) - 2)) *
                  ((M : ℚ) / ((M : ℚ) - 3)) := hmul
          _ = ((4 : ℚ) / 3) ^ 9 *
                ((3 * (n : ℚ) - 2) *
                  ((M : ℚ) / ((M : ℚ) - 3))) := by
              rw [← hndef]
              ring
          _ ≤ ((4 : ℚ) / 3) ^ 9 * (3 * (n : ℚ) + 1) :=
              mul_le_mul_of_nonneg_left hratio (by positivity)
          _ = ((4 : ℚ) / 3) ^ 9 *
                (3 * ((n + 1 : ℕ) : ℚ) - 2) := by
              push_cast
              ring
      · have hUempty : U = ∅ := Finset.not_nonempty_iff_eq_empty.mp hUne
        have hcardT : T.card = 1 := by
          rw [hUempty] at hcardU
          simp at hcardU
          have := Finset.card_pos.mpr hne
          omega
        obtain ⟨hModd, _⟩ := hT M hMmem
        have hMposNat : 1 ≤ M := by
          rw [Nat.one_le_iff_ne_zero]
          intro hMzero
          have hmod := Nat.odd_iff.mp hModd
          simp [hMzero] at hmod
        have hMpos : (0 : ℚ) < (M : ℚ) := by
          exact_mod_cast hMposNat
        have hMone : (1 : ℚ) ≤ (M : ℚ) := by
          exact_mod_cast hMposNat
        have hinv :
            (1 : ℚ) / (3 * (M : ℚ)) ≤ 1 / 3 := by
          apply (div_le_div_iff₀ (by positivity : (0 : ℚ) < 3 * (M : ℚ))
            (by norm_num : (0 : ℚ) < 3)).2
          nlinarith
        have hfac :
            (1 + 1 / (3 * (M : ℚ))) ^ 9 ≤
              ((4 : ℚ) / 3) ^ 9 := by
          apply pow_le_pow_left₀ (by positivity)
          norm_num at *
          linarith
        rw [hprod, hUempty, hcardT]
        norm_num at *
        simpa using hfac

/-! ## Discharge of the filed global-cap interface -/

/-- **L326 GLOBAL CAP, derived from the positive shortcut recurrence.**

The proof is a rational strengthening of the card's logarithmic route.  If the
first odd point is coprime to `3`, all first `k` values lie in one coprime-to-six
packing.  If it is divisible by `3`, its factor is at most `10/9` and the tail
lies in such a packing.  The finite-set lemma above bounds the packing by a
telescoping ninth-power product. -/
theorem l581_globalCap_of_orbit {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r : ℕ) :
    L581GlobalCap x r := by
  classical
  intro hinj k hk
  have hinf := l581_tail_odd_times_infinite hpos hT r
  let g : ℕ → ℕ := fun j => (l581OddPoint x r j).toNat
  have hpointpos : ∀ j : ℕ, (1 : ℤ) ≤ l581OddPoint x r j := by
    intro j
    simpa [l581OddPoint] using hpos (r + l581OddTime x r j)
  have hcast : ∀ j : ℕ, ((g j : ℕ) : ℤ) = l581OddPoint x r j := by
    intro j
    dsimp [g]
    exact Int.toNat_of_nonneg (by have := hpointpos j; omega)
  have hcastQ : ∀ j : ℕ, ((g j : ℕ) : ℚ) =
      (l581OddPoint x r j : ℚ) := by
    intro j
    exact_mod_cast hcast j
  have hodd : ∀ j : ℕ, Odd (g j) := by
    intro j
    have hjodd : Odd (l581OddPoint x r j) := by
      simpa [l581OddPoint, l581OddTime] using
        Nat.nth_mem_of_infinite hinf j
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
          ∏ j ∈ S, (1 + 1 / (3 * (g j : ℚ))) :=
            Finset.prod_image hginj.injOn
      _ = ∏ j ∈ S,
          (1 + 1 / (3 * (l581OddPoint x r j : ℚ))) := by
            apply Finset.prod_congr rfl
            intro j _
            rw [hcastQ j]
  have hlinear : (0 : ℚ) ≤ 3 * (k : ℚ) - 2 := by
    have hkQ : (1 : ℚ) ≤ (k : ℚ) := by exact_mod_cast hk
    linarith
  by_cases hthree0 : (3 : ℤ) ∣ l581OddPoint x r 0
  · have hx0ge : (3 : ℤ) ≤ l581OddPoint x r 0 := by
      obtain ⟨c, hc⟩ := hthree0
      have hcpos : (1 : ℤ) ≤ c := by
        have := hpointpos 0
        rw [hc] at this
        omega
      rw [hc]
      nlinarith
    have hx0posQ : (0 : ℚ) < (l581OddPoint x r 0 : ℚ) :=
      l581OddPoint_pos hpos r 0
    have hx0geQ : (3 : ℚ) ≤ (l581OddPoint x r 0 : ℚ) := by
      exact_mod_cast hx0ge
    have hinv0 :
        (1 : ℚ) / (3 * (l581OddPoint x r 0 : ℚ)) ≤ 1 / 9 := by
      apply (div_le_div_iff₀
        (by positivity : (0 : ℚ) <
          3 * (l581OddPoint x r 0 : ℚ))
        (by norm_num : (0 : ℚ) < 9)).2
      nlinarith
    have hfac0 :
        1 + 1 / (3 * (l581OddPoint x r 0 : ℚ)) ≤
          (10 : ℚ) / 9 := by
      norm_num at *
      linarith
    have hfac09 :
        (1 + 1 / (3 * (l581OddPoint x r 0 : ℚ))) ^ 9 ≤
          ((10 : ℚ) / 9) ^ 9 :=
      pow_le_pow_left₀ (by positivity) hfac0 9
    by_cases hk1 : k = 1
    · subst k
      rw [show l581OddP x r 1 =
          1 + 1 / (3 * (l581OddPoint x r 0 : ℚ)) by
        simp [l581OddP]]
      calc
        (1 + 1 / (3 * (l581OddPoint x r 0 : ℚ))) ^ 9
            ≤ ((1552 : ℚ) / 1000) ^ 9 :=
          hfac09.trans (pow_le_pow_left₀ (by norm_num)
            (by norm_num : (10 : ℚ) / 9 ≤ 1552 / 1000) 9)
        _ = ((1552 : ℚ) / 1000) ^ 9 * (3 * (1 : ℚ) - 2) := by
          norm_num
    · have hk2 : 2 ≤ k := by omega
      let S : Finset ℕ := Finset.Ico 1 k
      let V : Finset ℕ := S.image g
      have hSne : S.Nonempty := by
        refine ⟨1, ?_⟩
        simp [S]
        omega
      have hVne : V.Nonempty := by
        exact hSne.image g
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
      have htail :=
        l581_coprime_six_prod_pow9_le V hVne hVfacts
      have htailprod :
          (∏ j ∈ S,
              (1 + 1 / (3 * (l581OddPoint x r j : ℚ)))) ^ 9 ≤
            ((4 : ℚ) / 3) ^ 9 *
              (3 * ((k - 1 : ℕ) : ℚ) - 2) := by
        rw [← hprod_image S, ← hVcard]
        exact htail
      have htailnonneg :
          0 ≤ (3 : ℚ) * ((k - 1 : ℕ) : ℚ) - 2 := by
        have : (1 : ℚ) ≤ ((k - 1 : ℕ) : ℚ) := by
          exact_mod_cast (show 1 ≤ k - 1 by omega)
        linarith
      have htailbasepos :
          (0 : ℚ) < ∏ j ∈ S,
            (1 + 1 / (3 * (l581OddPoint x r j : ℚ))) := by
        apply Finset.prod_pos
        intro j _
        have := l581OddPoint_pos hpos r j
        positivity
      have htailpow_nonneg :
          (0 : ℚ) ≤
            (∏ j ∈ S,
              (1 + 1 / (3 * (l581OddPoint x r j : ℚ)))) ^ 9 :=
        pow_nonneg htailbasepos.le 9
      have hmul :
          (1 + 1 / (3 * (l581OddPoint x r 0 : ℚ))) ^ 9 *
              (∏ j ∈ S,
                (1 + 1 / (3 * (l581OddPoint x r j : ℚ)))) ^ 9 ≤
            ((10 : ℚ) / 9) ^ 9 *
              (((4 : ℚ) / 3) ^ 9 *
                (3 * ((k - 1 : ℕ) : ℚ) - 2)) := by
        exact mul_le_mul hfac09 htailprod htailpow_nonneg (by positivity)
      have hconst :
          ((10 : ℚ) / 9) ^ 9 * ((4 : ℚ) / 3) ^ 9 ≤
            ((1552 : ℚ) / 1000) ^ 9 := by
        rw [← mul_pow]
        apply pow_le_pow_left₀ (by norm_num)
        norm_num
      have hshort :
          (3 : ℚ) * ((k - 1 : ℕ) : ℚ) - 2 ≤
            3 * (k : ℚ) - 2 := by
        rw [Nat.cast_sub (by omega : 1 ≤ k)]
        push_cast
        linarith
      have hfinal :
          ((10 : ℚ) / 9) ^ 9 *
                (((4 : ℚ) / 3) ^ 9 *
                  (3 * ((k - 1 : ℕ) : ℚ) - 2)) ≤
              ((1552 : ℚ) / 1000) ^ 9 * (3 * (k : ℚ) - 2) := by
        calc
          ((10 : ℚ) / 9) ^ 9 *
                (((4 : ℚ) / 3) ^ 9 *
                  (3 * ((k - 1 : ℕ) : ℚ) - 2)) =
              (((10 : ℚ) / 9) ^ 9 * ((4 : ℚ) / 3) ^ 9) *
                (3 * ((k - 1 : ℕ) : ℚ) - 2) := by ring
          _ ≤ ((1552 : ℚ) / 1000) ^ 9 *
                (3 * ((k - 1 : ℕ) : ℚ) - 2) :=
              mul_le_mul_of_nonneg_right hconst htailnonneg
          _ ≤ ((1552 : ℚ) / 1000) ^ 9 * (3 * (k : ℚ) - 2) :=
              mul_le_mul_of_nonneg_left hshort (by positivity)
      have hrange :
          Finset.range k = insert 0 S := by
        ext j
        simp [S]
        omega
      rw [l581OddP, hrange, Finset.prod_insert (by simp [S]), mul_pow]
      exact hmul.trans hfinal
  · let S : Finset ℕ := Finset.range k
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
    have hpack :=
      l581_coprime_six_prod_pow9_le V hVne hVfacts
    have hC :
        ((4 : ℚ) / 3) ^ 9 ≤ ((1552 : ℚ) / 1000) ^ 9 := by
      apply pow_le_pow_left₀ (by norm_num)
      norm_num
    calc
      (l581OddP x r k) ^ 9 =
          (∏ m ∈ V, (1 + 1 / (3 * (m : ℚ)))) ^ 9 := by
            rw [l581OddP, hprod_image S]
      _ ≤ ((4 : ℚ) / 3) ^ 9 * (3 * (V.card : ℚ) - 2) := hpack
      _ = ((4 : ℚ) / 3) ^ 9 * (3 * (k : ℚ) - 2) := by rw [hVcard]
      _ ≤ ((1552 : ℚ) / 1000) ^ 9 * (3 * (k : ℚ) - 2) :=
          mul_le_mul_of_nonneg_right hC hlinear

/-! ## Unconditional composition with the L581-PI bridge -/

/-- The filed L581-PI core with its L326 GLOBAL CAP input discharged from the
positive shortcut recurrence.  The only exposed hypotheses are the four
premises of the PI core itself. -/
theorem l581_pi_supercritical_count_escape_of_orbit {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x)
    {r W : ℕ}
    (htame : L581TameCofinal x r W) :
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame x r (W + 1) N ∧ B ≤ l581Nu x r N) ∧
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame x r (W + 1) N ∧
          (B : ℚ) ≤ l581S x r N) ∧
    (∀ B : ℕ, ∃ M₀ : ℕ, ∀ M ≥ M₀,
        (B : ℚ) ≤ l581Psi x r (W + 1) M) :=
  l581_pi_of_globalCap hpos hT haper htame
    (l581_globalCap_of_orbit hpos hT r)

end Collatz
