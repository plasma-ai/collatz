/-
Collatz/Wall/L224_C2bTheoremR6/Closures.lean -- the generic Direction
B closure routes: `realizedClass_r_le_E`, the r <= 2 route, the
non-very-high route, and the bar-class route.

PROVENANCE + SCOPE (vocabulary landing, no claim surface). Kernel
fragment of the card collatz/theory/wall/chains/L224_c2b_theorem_r6, carrying
the D2/Dbar/Dnvh closure apparatus of
collatz/theory/wall/chains/L216_direction_b_confinement (cross-card provenance
disclosed) in general-r form:

* `realizedClass_r_le_E` -- realized classes have `r <= E`;
* `no_veryHigh_r_le_two` (D2) -- at `r <= 2` no realized class is
  very-high (Lemma U route);
* `directionB_nvh` (Dnvh) -- when `mu_- <= 2^(E+1)`, the shift map
  alone closes the class pair, every `r >= 1`;
* `directionB_bar` (Dbar) -- Direction B on the bar class `(r, r)`,
  every `r >= 1`, no data needed.

These routes reduce the card's Direction B to the very-high non-bar
classes, which the executed r = 6 census (sibling Census leaf)
closes one by one. No card clause is rendered by this module alone;
it is the frame the headline `c2b_le_six` assembles.
-/
import Collatz.Wall.L224_C2bTheoremR6.Reflection

namespace Collatz

/-! ### Generic closure routes (L216_direction_b_confinement D2/Dbar/Dnvh apparatus) -/

/-- Realized classes have `r ≤ E` (letters are positive). -/
theorem realizedClass_r_le_E {c : ℤ} (hc : c = 1 ∨ c = -1) {r E : ℕ}
    (hcls : RealizedClass c r E) : r ≤ E := by
  obtain ⟨n, v, e, hv, hE, -⟩ := hcls
  have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
  rw [← hE]
  exact hv.wE_ge hcodd (le_refl r)

/-- D2 (Lemma U route): at `r ≤ 2` no realized class is very-high. -/
theorem no_veryHigh_r_le_two {c : ℤ} (hc : c = 1 ∨ c = -1) {r E : ℕ}
    (hr : 1 ≤ r) (hr2 : r ≤ 2) (hcls : RealizedClass c r E) :
    muE c r E ≤ 2 ^ (E + 1) := by
  obtain ⟨n, hn⟩ := hcls
  obtain ⟨v, e, hv, hE, -⟩ := hn
  have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
  have hU := rho_le_bar_shift (e := e) (fun i hi => hv.e_pos hcodd hi) hE
  have hle : muE c r E ≤ rho r e := muE_le ⟨v, e, hv, hE, rfl⟩
  have h2 : (2 : ℕ) ^ (E + 1) = 2 * 2 ^ E := by
    rw [pow_succ]
    ring
  interval_cases r
  · rw [show (2:ℕ) ^ 1 = 2 by norm_num, show (3:ℕ) ^ 1 = 3 by norm_num] at hU
    omega
  · rw [show (2:ℕ) ^ 2 = 4 by norm_num, show (3:ℕ) ^ 2 = 9 by norm_num] at hU
    omega

/-- Direction B, non-very-high route (Dnvh): when `mu_- ≤ 2^(E+1)`,
the shift map closes the class pair at every `r ≥ 1`. -/
theorem directionB_nvh {r E : ℕ} (hr : 1 ≤ r) (hcls : RealizedClass (-1) r E)
    (hnvh : muE (-1) r E ≤ 2 ^ (E + 1)) :
    RealizedClass 1 r (E + 3 ^ (r - 1)) ∧
      muE 1 r (E + 3 ^ (r - 1)) = muE (-1) r E := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hmin := muE_mem hcls
  have hup' := rhoSetE_shift_up hm1 hr hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (r - 1) + 1 ≤ e (r - 1)
  · have hv' : Realized (-(-1) : ℤ) r v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 hr hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp hr hv hE' (by omega)
    rw [hrho] at hfs
    have h32 : 3 * 2 ^ (r - 1) ≤ 3 ^ r := by
      have hp : 2 ^ (r - 1) ≤ 3 ^ (r - 1) :=
        Nat.pow_le_pow_left (by norm_num) (r - 1)
      have h3r : (3 : ℕ) ^ r = 3 * 3 ^ (r - 1) := by
        conv_lhs => rw [show r = (r - 1) + 1 by omega]
        rw [pow_succ]
        ring
      omega
    omega

/-- Direction B on the bar class `(r, r)` (Dbar): closure at every
`r ≥ 1`, no data needed -- the sharp floor clears the bar witness. -/
theorem directionB_bar {r : ℕ} (hr : 1 ≤ r) :
    RealizedClass 1 r (r + 3 ^ (r - 1)) ∧
      muE 1 r (r + 3 ^ (r - 1)) = muE (-1) r r := by
  have hm1 : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hclsbar : RealizedClass (-1) r r :=
    ⟨rho r (fun _ => 1), fun _ => 1, fun _ => 1, oneLoop_realized r,
      wE_const_one r, rfl⟩
  have hwit : muE (-1) r r + 2 ^ r ≤ 3 ^ r := by
    have hle := muE_le (c := -1) (r := r) (E := r)
      ⟨fun _ => 1, fun _ => 1, oneLoop_realized r, wE_const_one r, rfl⟩
    have hbar := rho_const_one r
    omega
  have hmin := muE_mem hclsbar
  have hup' := rhoSetE_shift_up hm1 hr hmin
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup'
  refine ⟨⟨_, hup'⟩, le_antisymm (muE_le hup') (le_csInf ⟨_, hup'⟩ ?_)⟩
  intro n hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (r - 1) + 1 ≤ e (r - 1)
  · have hv' : Realized (-(-1) : ℤ) r v e := by
      rw [show (-(-1) : ℤ) = 1 by norm_num]
      exact hv
    have hdown := rhoSetE_shift_down hm1 hr hv' hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · have hfs := blocked_floor_sharp hr hv hE' (by omega)
    rw [hrho] at hfs
    have h2r : 2 ^ r = 2 * 2 ^ (r - 1) := by
      conv_lhs => rw [show r = (r - 1) + 1 by omega]
      rw [pow_succ]
      ring
    have h2r1 : 2 ^ (r + 1) = 2 * 2 ^ r := by
      rw [pow_succ]
      ring
    omega


end Collatz
