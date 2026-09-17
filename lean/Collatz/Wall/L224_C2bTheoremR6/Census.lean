/-
Collatz/Wall/L224_C2bTheoremR6/Census.lean -- Direction B closed on
the eleven very-high classes at r = 4, 5, 6, and the headline
theorem `c2b_le_six`: C2'b at q = 3 for ALL r <= 6, uncapped, both
directions.

PROVENANCE + SCOPE (vocabulary landing, no claim surface). Kernel
fragment of the card collatz/theory/wall/chains/L224_c2b_theorem_r6 -- the
card's assembly layer:

* `directionB_class_4_6` .. `directionB_class_6_13` -- Direction B
  closed on each very-high class: unblocked partner members pull
  back through the down-shift; blocked members are cleared by the
  sharp floor, the window lattice (Lemma Q), and the non-word kills
  (Tables leaf). These are the card's (X6) window closures at r = 6
  (plus their r = 4, 5 analogs) in kernel form. Card disclosure:
  at (6, 8) the card notes the lattice meets the window NOWHERE; the
  kernel form uniformly clears every lattice point in range by a
  kill certificate, subsuming that emptiness observation.
* `c2b_le_six` -- the card's headline (i): the mu-shift identity
  `mu_{-c}(r, E + 3^(r-1)) = mu_c(r, E)` with partner realization,
  on every realized class with `1 <= r <= 6`, both signs, E
  UNCAPPED. Direction A is the shift theorem (Shift leaf,
  collatz/theory/wall/chains/L213_last_letter_shift); Direction B assembles
  the generic routes (Closures leaf) with the census above. This is
  the card's (A6) assembly; the card's r <= 5 citation of
  collatz/theory/wall/chains/L245_direction_b_closure_r5 is subsumed -- the
  proof here is r-uniform over r <= 6 and does not consume an
  external r <= 5 result.

The card's standing prose names `Collatz.veryHigh_bound` (Frames
leaf), the general-r census face, as its kernel-bearing declaration;
the card's `lean:` cell stays empty (vocabulary landing, no claim
surface). This leaf holds the executed headline the card's
kernel-scope split lists first.
-/
import Collatz.Wall.L224_C2bTheoremR6.Tables

namespace Collatz

/-! ### Direction B on the very-high classes (window closures) -/

/-- Direction B closed on the very-high class (4,6): the partner
`(+1, 4, 6 + 3^3)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_4_6 (hcls : RealizedClass (-1) 4 6) :
    RealizedClass 1 4 (6 + 3 ^ (4 - 1)) ∧
      muE 1 4 (6 + 3 ^ (4 - 1)) = muE (-1) 4 6 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 4 (6 + 3 ^ (4 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (4 - 1) + 1 ≤ e (4 - 1)
  · have hv' : Realized (-(-1) : ℤ) 4 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_4_6
    omega

/-- Direction B closed on the very-high class (4,8): the partner
`(+1, 4, 8 + 3^3)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_4_8 (hcls : RealizedClass (-1) 4 8) :
    RealizedClass 1 4 (8 + 3 ^ (4 - 1)) ∧
      muE 1 4 (8 + 3 ^ (4 - 1)) = muE (-1) 4 8 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 4 (8 + 3 ^ (4 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (4 - 1) + 1 ≤ e (4 - 1)
  · have hv' : Realized (-(-1) : ℤ) 4 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_4_8
    by_cases hlt : n < muE (-1) 4 8
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 4) hnmem
      have hd := delta_pow_neg (r := 4) 4 (by norm_num) (le_refl 4)
      have hZ : (3 : ℤ) ^ 4 ∣ (2 ^ 8 + (n : ℤ)) := by
        have hid : (2 ^ 8 + (n : ℤ))
            = 2 ^ 8 * (2 ^ (3 ^ (4 - 1)) - (-1))
              - (2 ^ (8 + 3 ^ (4 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 4 : ℕ) ∣ 2 ^ 8 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 8 + n) % 3 ^ 4 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_4_8 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      exact hw
    · omega

/-- Direction B closed on the very-high class (5,7): the partner
`(+1, 5, 7 + 3^4)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_5_7 (hcls : RealizedClass (-1) 5 7) :
    RealizedClass 1 5 (7 + 3 ^ (5 - 1)) ∧
      muE 1 5 (7 + 3 ^ (5 - 1)) = muE (-1) 5 7 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 5 (7 + 3 ^ (5 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (5 - 1) + 1 ≤ e (5 - 1)
  · have hv' : Realized (-(-1) : ℤ) 5 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_5_7
    by_cases hlt : n < muE (-1) 5 7
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 5) hnmem
      have hd := delta_pow_neg (r := 5) 5 (by norm_num) (le_refl 5)
      have hZ : (3 : ℤ) ^ 5 ∣ (2 ^ 7 + (n : ℤ)) := by
        have hid : (2 ^ 7 + (n : ℤ))
            = 2 ^ 7 * (2 ^ (3 ^ (5 - 1)) - (-1))
              - (2 ^ (7 + 3 ^ (5 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 5 : ℕ) ∣ 2 ^ 7 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 7 + n) % 3 ^ 5 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_5_7 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      exact hw
    · omega

/-- Direction B closed on the very-high class (5,9): the partner
`(+1, 5, 9 + 3^4)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_5_9 (hcls : RealizedClass (-1) 5 9) :
    RealizedClass 1 5 (9 + 3 ^ (5 - 1)) ∧
      muE 1 5 (9 + 3 ^ (5 - 1)) = muE (-1) 5 9 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 5 (9 + 3 ^ (5 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (5 - 1) + 1 ≤ e (5 - 1)
  · have hv' : Realized (-(-1) : ℤ) 5 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_5_9
    by_cases hlt : n < muE (-1) 5 9
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 5) hnmem
      have hd := delta_pow_neg (r := 5) 5 (by norm_num) (le_refl 5)
      have hZ : (3 : ℤ) ^ 5 ∣ (2 ^ 9 + (n : ℤ)) := by
        have hid : (2 ^ 9 + (n : ℤ))
            = 2 ^ 9 * (2 ^ (3 ^ (5 - 1)) - (-1))
              - (2 ^ (9 + 3 ^ (5 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 5 : ℕ) ∣ 2 ^ 9 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 9 + n) % 3 ^ 5 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_5_9 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      rcases hw with rfl
      · exact kill_1675 e (fun i hi => hv.e_pos (by decide) hi) hrho
    · omega

/-- Direction B closed on the very-high class (5,10): the partner
`(+1, 5, 10 + 3^4)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_5_10 (hcls : RealizedClass (-1) 5 10) :
    RealizedClass 1 5 (10 + 3 ^ (5 - 1)) ∧
      muE 1 5 (10 + 3 ^ (5 - 1)) = muE (-1) 5 10 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 5 (10 + 3 ^ (5 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (5 - 1) + 1 ≤ e (5 - 1)
  · have hv' : Realized (-(-1) : ℤ) 5 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_5_10
    by_cases hlt : n < muE (-1) 5 10
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 5) hnmem
      have hd := delta_pow_neg (r := 5) 5 (by norm_num) (le_refl 5)
      have hZ : (3 : ℤ) ^ 5 ∣ (2 ^ 10 + (n : ℤ)) := by
        have hid : (2 ^ 10 + (n : ℤ))
            = 2 ^ 10 * (2 ^ (3 ^ (5 - 1)) - (-1))
              - (2 ^ (10 + 3 ^ (5 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 5 : ℕ) ∣ 2 ^ 10 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 10 + n) % 3 ^ 5 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_5_10 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      exact hw
    · omega

/-- Direction B closed on the very-high class (5,11): the partner
`(+1, 5, 11 + 3^4)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_5_11 (hcls : RealizedClass (-1) 5 11) :
    RealizedClass 1 5 (11 + 3 ^ (5 - 1)) ∧
      muE 1 5 (11 + 3 ^ (5 - 1)) = muE (-1) 5 11 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 5 (11 + 3 ^ (5 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (5 - 1) + 1 ≤ e (5 - 1)
  · have hv' : Realized (-(-1) : ℤ) 5 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_5_11
    by_cases hlt : n < muE (-1) 5 11
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 5) hnmem
      have hd := delta_pow_neg (r := 5) 5 (by norm_num) (le_refl 5)
      have hZ : (3 : ℤ) ^ 5 ∣ (2 ^ 11 + (n : ℤ)) := by
        have hid : (2 ^ 11 + (n : ℤ))
            = 2 ^ 11 * (2 ^ (3 ^ (5 - 1)) - (-1))
              - (2 ^ (11 + 3 ^ (5 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 5 : ℕ) ∣ 2 ^ 11 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 11 + n) % 3 ^ 5 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_5_11 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      rcases hw with rfl
      · exact kill_4513 e (fun i hi => hv.e_pos (by decide) hi) hrho
    · omega

/-- Direction B closed on the very-high class (6,8): the partner
`(+1, 6, 8 + 3^5)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_6_8 (hcls : RealizedClass (-1) 6 8) :
    RealizedClass 1 6 (8 + 3 ^ (6 - 1)) ∧
      muE 1 6 (8 + 3 ^ (6 - 1)) = muE (-1) 6 8 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 6 (8 + 3 ^ (6 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (6 - 1) + 1 ≤ e (6 - 1)
  · have hv' : Realized (-(-1) : ℤ) 6 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_6_8
    by_cases hlt : n < muE (-1) 6 8
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 6) hnmem
      have hd := delta_pow_neg (r := 6) 6 (by norm_num) (le_refl 6)
      have hZ : (3 : ℤ) ^ 6 ∣ (2 ^ 8 + (n : ℤ)) := by
        have hid : (2 ^ 8 + (n : ℤ))
            = 2 ^ 8 * (2 ^ (3 ^ (6 - 1)) - (-1))
              - (2 ^ (8 + 3 ^ (6 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 6 : ℕ) ∣ 2 ^ 8 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 8 + n) % 3 ^ 6 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_6_8 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      exact hw
    · omega

/-- Direction B closed on the very-high class (6,10): the partner
`(+1, 6, 10 + 3^5)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_6_10 (hcls : RealizedClass (-1) 6 10) :
    RealizedClass 1 6 (10 + 3 ^ (6 - 1)) ∧
      muE 1 6 (10 + 3 ^ (6 - 1)) = muE (-1) 6 10 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 6 (10 + 3 ^ (6 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (6 - 1) + 1 ≤ e (6 - 1)
  · have hv' : Realized (-(-1) : ℤ) 6 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_6_10
    by_cases hlt : n < muE (-1) 6 10
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 6) hnmem
      have hd := delta_pow_neg (r := 6) 6 (by norm_num) (le_refl 6)
      have hZ : (3 : ℤ) ^ 6 ∣ (2 ^ 10 + (n : ℤ)) := by
        have hid : (2 ^ 10 + (n : ℤ))
            = 2 ^ 10 * (2 ^ (3 ^ (6 - 1)) - (-1))
              - (2 ^ (10 + 3 ^ (6 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 6 : ℕ) ∣ 2 ^ 10 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 10 + n) % 3 ^ 6 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_6_10 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      rcases hw with rfl | rfl
      · exact kill_4079 e (fun i hi => hv.e_pos (by decide) hi) hrho
      · exact kill_5537 e (fun i hi => hv.e_pos (by decide) hi) hrho
    · omega

/-- Direction B closed on the very-high class (6,11): the partner
`(+1, 6, 11 + 3^5)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_6_11 (hcls : RealizedClass (-1) 6 11) :
    RealizedClass 1 6 (11 + 3 ^ (6 - 1)) ∧
      muE 1 6 (11 + 3 ^ (6 - 1)) = muE (-1) 6 11 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 6 (11 + 3 ^ (6 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (6 - 1) + 1 ≤ e (6 - 1)
  · have hv' : Realized (-(-1) : ℤ) 6 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_6_11
    by_cases hlt : n < muE (-1) 6 11
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 6) hnmem
      have hd := delta_pow_neg (r := 6) 6 (by norm_num) (le_refl 6)
      have hZ : (3 : ℤ) ^ 6 ∣ (2 ^ 11 + (n : ℤ)) := by
        have hid : (2 ^ 11 + (n : ℤ))
            = 2 ^ 11 * (2 ^ (3 ^ (6 - 1)) - (-1))
              - (2 ^ (11 + 3 ^ (6 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 6 : ℕ) ∣ 2 ^ 11 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 11 + n) % 3 ^ 6 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_6_11 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      rcases hw with rfl | rfl
      · exact kill_5971 e (fun i hi => hv.e_pos (by decide) hi) hrho
      · exact kill_7429 e (fun i hi => hv.e_pos (by decide) hi) hrho
    · omega

/-- Direction B closed on the very-high class (6,12): the partner
`(+1, 6, 12 + 3^5)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_6_12 (hcls : RealizedClass (-1) 6 12) :
    RealizedClass 1 6 (12 + 3 ^ (6 - 1)) ∧
      muE 1 6 (12 + 3 ^ (6 - 1)) = muE (-1) 6 12 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 6 (12 + 3 ^ (6 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (6 - 1) + 1 ≤ e (6 - 1)
  · have hv' : Realized (-(-1) : ℤ) 6 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_6_12
    by_cases hlt : n < muE (-1) 6 12
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 6) hnmem
      have hd := delta_pow_neg (r := 6) 6 (by norm_num) (le_refl 6)
      have hZ : (3 : ℤ) ^ 6 ∣ (2 ^ 12 + (n : ℤ)) := by
        have hid : (2 ^ 12 + (n : ℤ))
            = 2 ^ 12 * (2 ^ (3 ^ (6 - 1)) - (-1))
              - (2 ^ (12 + 3 ^ (6 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 6 : ℕ) ∣ 2 ^ 12 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 12 + n) % 3 ^ 6 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_6_12 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      rcases hw with rfl | rfl | rfl | rfl | rfl
      · exact kill_9755 e (fun i hi => hv.e_pos (by decide) hi) hrho
      · exact kill_11213 e (fun i hi => hv.e_pos (by decide) hi) hrho
      · exact kill_12671 e (fun i hi => hv.e_pos (by decide) hi) hrho
      · exact kill_14129 e (fun i hi => hv.e_pos (by decide) hi) hrho
      · exact kill_15587 e (fun i hi => hv.e_pos (by decide) hi) hrho
    · omega

/-- Direction B closed on the very-high class (6,13): the partner
`(+1, 6, 13 + 3^5)` class is realized with equal minimum
(unblocked members pull back through S.2; blocked members are
cleared by the sharp floor, the window, and the non-word kills). -/
theorem directionB_class_6_13 (hcls : RealizedClass (-1) 6 13) :
    RealizedClass 1 6 (13 + 3 ^ (6 - 1)) ∧
      muE 1 6 (13 + 3 ^ (6 - 1)) = muE (-1) 6 13 := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 (by norm_num) hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  have hnmem : n ∈ rhoSetE 1 6 (13 + 3 ^ (6 - 1)) := hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (6 - 1) + 1 ≤ e (6 - 1)
  · have hv' : Realized (-(-1) : ℤ) 6 v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 (by norm_num) hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp (by norm_num) hv hE' (by omega)
    rw [hrho] at hfs
    norm_num at hfs
    have hM := mu_le_6_13
    by_cases hlt : n < muE (-1) 6 13
    · exfalso
      obtain ⟨hodd, hcong⟩ := mem_odd_and_congr (Or.inl rfl)
        (by norm_num : 1 ≤ 6) hnmem
      have hd := delta_pow_neg (r := 6) 6 (by norm_num) (le_refl 6)
      have hZ : (3 : ℤ) ^ 6 ∣ (2 ^ 13 + (n : ℤ)) := by
        have hid : (2 ^ 13 + (n : ℤ))
            = 2 ^ 13 * (2 ^ (3 ^ (6 - 1)) - (-1))
              - (2 ^ (13 + 3 ^ (6 - 1)) - 1 * n) := by
          rw [pow_add]
          ring
        rw [hid]
        exact dvd_sub (Dvd.dvd.mul_left hd _) hcong
      have hdN : (3 ^ 6 : ℕ) ∣ 2 ^ 13 + n := by
        exact_mod_cast hZ
      have hcongN : (2 ^ 13 + n) % 3 ^ 6 = 0 := by
        obtain ⟨q, hq⟩ := hdN
        omega
      have hw := window_6_13 n (by omega) (by omega)
        (Nat.odd_iff.mp hodd) hcongN
      rcases hw with rfl | rfl
      · exact kill_17323 e (fun i hi => hv.e_pos (by decide) hi) hrho
      · exact kill_18781 e (fun i hi => hv.e_pos (by decide) hi) hrho
    · omega

/-! ### The theorem: C2'b at q = 3 for ALL r ≤ 6, uncapped, both
directions (the card's headline) -/

/-- C2'b (the mu-shift identity, L186 form) holds at q = 3 on every
realized class with `1 ≤ r ≤ 6`, both signs, with NO cap on `E`:
the partner class `(-c, r, E + 3^(r-1))` is realized and has the
same minimum. -/
theorem c2b_le_six {c : ℤ} (hc : c = 1 ∨ c = -1) {r E : ℕ}
    (hr : 1 ≤ r) (hr6 : r ≤ 6) (hcls : RealizedClass c r E) :
    RealizedClass (-c) r (E + 3 ^ (r - 1)) ∧
      muE (-c) r (E + 3 ^ (r - 1)) = muE c r E := by
  rcases hc with rfl | rfl
  · exact directionA hr hcls
  · rw [show (-(-1) : ℤ) = 1 by norm_num]
    by_cases hvh : muE (-1) r E ≤ 2 ^ (E + 1)
    · exact directionB_nvh hr hcls hvh
    · rw [Nat.not_le] at hvh
      rcases Nat.lt_or_ge r 3 with hr3 | hr3
      · exact absurd (no_veryHigh_r_le_two (Or.inr rfl) hr (by omega) hcls)
          (by omega)
      have hEr := realizedClass_r_le_E (Or.inr rfl) hcls
      have hVt := veryHigh_bound (Or.inr rfl) hr hcls hvh
      have hmod : E % (2 * 3 ^ (r - 1)) < 2 * 3 ^ (r - 1) :=
        Nat.mod_lt _ (by positivity)
      interval_cases r
      · -- r = 3
        have htbl := vt_tbl_r3 _ hmod
        have hle := le_trans hVt htbl
        have hEmax : E ≤ 8 := by
          by_contra hgt
          have hpw : (2:ℕ) ^ 9 ≤ 2 ^ E :=
            Nat.pow_le_pow_right (by norm_num) (by omega)
          norm_num at hpw
          omega
        interval_cases E
        · exact directionB_bar (by norm_num)
        · exact absurd hcls empty_3_4
        · exfalso
          have hK := mu_le_3_5
          norm_num at hvh
          omega
        · exact absurd hcls empty_3_6
        · exfalso
          have hK := mu_le_3_7
          norm_num at hvh
          omega
        · exfalso
          have hK := mu_le_3_8
          norm_num at hvh
          omega
      · -- r = 4
        have htbl := vt_tbl_r4 _ hmod
        have hle := le_trans hVt htbl
        have hEmax : E ≤ 10 := by
          by_contra hgt
          have hpw : (2:ℕ) ^ 11 ≤ 2 ^ E :=
            Nat.pow_le_pow_right (by norm_num) (by omega)
          norm_num at hpw
          omega
        interval_cases E
        · exact directionB_bar (by norm_num)
        · exact absurd hcls empty_4_5
        · exact directionB_class_4_6 hcls
        · exact absurd hcls empty_4_7
        · exact directionB_class_4_8 hcls
        · exfalso
          have hK := mu_le_4_9
          norm_num at hvh
          omega
        · exfalso
          have hK := mu_le_4_10
          norm_num at hvh
          omega
      · -- r = 5
        have htbl := vt_tbl_r5 _ hmod
        have hle := le_trans hVt htbl
        have hEmax : E ≤ 13 := by
          by_contra hgt
          have hpw : (2:ℕ) ^ 14 ≤ 2 ^ E :=
            Nat.pow_le_pow_right (by norm_num) (by omega)
          norm_num at hpw
          omega
        interval_cases E
        · exact directionB_bar (by norm_num)
        · exact absurd hcls empty_5_6
        · exact directionB_class_5_7 hcls
        · exact absurd hcls empty_5_8
        · exact directionB_class_5_9 hcls
        · exact directionB_class_5_10 hcls
        · exact directionB_class_5_11 hcls
        · exfalso
          have hK := mu_le_5_12
          norm_num at hvh
          omega
        · exfalso
          have hK := mu_le_5_13
          norm_num at hvh
          omega
      · -- r = 6
        have htbl := vt_tbl_r6 _ hmod
        have hle := le_trans hVt htbl
        have hEmax : E ≤ 15 := by
          by_contra hgt
          have hpw : (2:ℕ) ^ 16 ≤ 2 ^ E :=
            Nat.pow_le_pow_right (by norm_num) (by omega)
          norm_num at hpw
          omega
        interval_cases E
        · exact directionB_bar (by norm_num)
        · exact absurd hcls empty_6_7
        · exact directionB_class_6_8 hcls
        · exact absurd hcls empty_6_9
        · exact directionB_class_6_10 hcls
        · exact directionB_class_6_11 hcls
        · exact directionB_class_6_12 hcls
        · exact directionB_class_6_13 hcls
        · exfalso
          have hK := mu_le_6_14
          norm_num at hvh
          omega
        · exfalso
          have hK := mu_le_6_15
          norm_num at hvh
          omega


end Collatz
