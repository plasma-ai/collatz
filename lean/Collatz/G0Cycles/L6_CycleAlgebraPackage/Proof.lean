/-
Collatz/G0Cycles/L6_CycleAlgebraPackage/Proof.lean -- proof of claim L6.

Wiki claim: wiki/theory/g0_cycles/L6_cycle_algebra_package (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* (i) The s-driven map composes front to back (`drive_append`); the
  front recursion of `rho` (`rho_cons`) gives the composition formula
  by induction on the parity vector (`composition_aux`).
* (ii) The formula makes the n-step map affine with slope `3^k/2^n`;
  `2^n - 3^k` is odd, hence nonzero, so the fixed point is unique
  (`drive_eq_self_iff`).
* (iii) `fixedPt` has odd-denominator (`fixedPt_odd`); driving it by a
  prefix lands on the fixed point of the rotation (`drive_take_fixed`),
  and an s-driven step between two odd-denominator rationals must match
  the numerator parity (`step_parity`), so the genuine orbit is the
  s-driven one (`orbit_eq_drive`, `part_iii`).
* (iv) Integrality is `D | rho` through the unique fixed point; `T_d`
  preserves integers (`Td_intCast`); an integer cycle is the fixed point
  of its own parity vector (`drive_parityVec`).
* (v) Along a cycle `2^m x_m = x_0 * prod (3 + d / x_j)` over odd steps
  (`pow_mul_orbit`, `prod_form`); the strict and weak product bounds give
  the pinch, equality forces every odd element to equal the minimum, and
  `m^k | (3m+1)^k` with `gcd(m, 3m+1) = 1` forces `m = 1`
  (`pos_bounds`); the negative and cousin cases bound each factor in
  `[2, 3)` (`neg_pinch`).
* (vi) A cycle element `<= V` would put 1 in the cycle, whence the cycle
  is trivial (`trivial_of_reaches_one`); otherwise `x_min > V` and the
  pinch gives `V^k 2^n < (3V+1)^k`; monotonicity is `2^n <= 2^n'`, and
  `nMin` is the least `n` with `3^k < 2^n` (`part_vi`).
* (vii) The contraction of a `C_d`-cycle set is a `T_d`-cycle set
  (`contract_isTCycleZ`: closure by injectivity of `C_d` on a cycle,
  transitivity by strong induction on the `C_d`-distance) and the
  expansion `S ∪ intermediates` of a `T_d`-cycle set is a `C_d`-cycle set
  (`expand_isCCycle`, the collision case by injectivity of `T_d`,
  `not_mem_inter_of_mem`); they are mutually inverse, which gives the
  bijection, the counts `N = n + k`, `K = k`, and the minimum transfer
  for positive cycles; the `-17` cycle is the explicit negative witness.
-/
import Collatz.G0Cycles.L6_CycleAlgebraPackage.Statement

namespace Collatz.L6

/-! Composition formula (part (i)) -/

theorem weight_cons (b : Bool) (t : List Bool) :
    weight (b :: t) = weight t + if b = true then 1 else 0 := by
  cases b <;> simp [weight]

theorem rho_cons (b : Bool) (t : List Bool) :
    rho (b :: t) = (if b = true then 3 ^ weight t else 0) + 2 * rho t := by
  unfold rho
  rw [List.length_cons, Finset.sum_range_succ', Finset.mul_sum]
  simp only [List.getD_cons_succ, List.drop_succ_cons, List.getD_cons_zero,
    pow_zero, mul_one]
  rw [add_comm]
  refine congrArg₂ _ ?_ (Finset.sum_congr rfl fun j _ => ?_)
  · cases b <;> simp [weight]
  · split_ifs <;> ring

theorem drive_append (d : ℤ) (u v : List Bool) (x : ℚ) :
    drive d (u ++ v) x = drive d v (drive d u x) := by
  induction u generalizing x with
  | nil => rfl
  | cons b t ih => simp [drive, ih]

theorem composition_aux (d : ℤ) (s : List Bool) (x : ℚ) :
    (2 : ℚ) ^ s.length * drive d s x = 3 ^ weight s * x + d * (rho s : ℚ) := by
  induction s generalizing x with
  | nil => simp [drive, weight, rho]
  | cons b t ih =>
    rw [drive, List.length_cons, pow_succ, mul_assoc, ← mul_assoc _ (2:ℚ), mul_comm _ (2:ℚ), mul_assoc, ih,
      weight_cons, rho_cons]
    cases b <;> simp [stepD] <;> ring

/-! Fixed point (part (ii)) -/

theorem denom_odd (s : List Bool) (hs : s ≠ []) : Odd ((2 : ℤ) ^ s.length - 3 ^ weight s) := by
  have h2 : Even ((2 : ℤ) ^ s.length) :=
    even_two.pow_of_ne_zero (List.length_pos_of_ne_nil hs).ne'
  have h3 : Odd ((3 : ℤ) ^ weight s) := Odd.pow (by decide)
  exact h2.sub_odd h3

theorem denom_ne_zero (s : List Bool) (hs : s ≠ []) :
    ((2 : ℚ) ^ s.length - 3 ^ weight s) ≠ 0 := by
  intro h0
  have h : ((2 : ℤ) ^ s.length - 3 ^ weight s : ℤ) = 0 := by exact_mod_cast h0
  have := denom_odd s hs
  rw [h] at this
  exact absurd this (by decide)

theorem fixedPt_eq (d : ℤ) (s : List Bool) :
    fixedPt d s = d * (rho s : ℚ) / ((2 : ℚ) ^ s.length - 3 ^ weight s) := by
  unfold fixedPt; push_cast; rfl

theorem drive_eq_self_iff (d : ℤ) (s : List Bool) (hs : s ≠ []) (x : ℚ) :
    drive d s x = x ↔ x = fixedPt d s := by
  have hD := denom_ne_zero s hs
  have key := composition_aux d s x
  rw [fixedPt_eq, eq_div_iff hD]
  constructor
  · intro h
    rw [h] at key
    linear_combination key
  · intro h
    have h2 : (2 : ℚ) ^ s.length * drive d s x = (2 : ℚ) ^ s.length * x := by
      rw [key]; linear_combination -h
    exact mul_left_cancel₀ (pow_ne_zero _ (by norm_num)) h2

theorem part_i : compositionFormula := by
  intro d _ s x₀ _ m hm
  have := composition_aux d (s.take m) x₀
  rwa [List.length_take, min_eq_left hm] at this

theorem part_ii : uniqueFixedPoint := by
  intro d _ s hs x
  exact drive_eq_self_iff d s hs x

/-! Rotation of the fixed point and parity matching -/

theorem fixedPt_odd (d : ℤ) (s : List Bool) (hs : s ≠ []) : IsQOdd (fixedPt d s) := by
  have h : fixedPt d s = Rat.divInt (d * rho s) ((2 : ℤ) ^ s.length - 3 ^ weight s) := by
    rw [Rat.divInt_eq_div]; rfl
  rw [h]
  have hd := Rat.den_dvd (d * rho s) ((2 : ℤ) ^ s.length - 3 ^ weight s)
  have h1 : (Rat.divInt (d * rho s) ((2 : ℤ) ^ s.length - 3 ^ weight s)).den ∣
      ((2 : ℤ) ^ s.length - 3 ^ weight s).natAbs := Int.natCast_dvd.mp hd
  exact Odd.of_dvd_nat (Int.natAbs_odd.mpr (denom_odd s hs)) h1

theorem drive_take_fixed (d : ℤ) (s : List Bool) (hs : s ≠ []) (j : ℕ) :
    drive d (s.take j) (fixedPt d s) = fixedPt d (s.drop j ++ s.take j) := by
  have hfix : drive d s (fixedPt d s) = fixedPt d s := (drive_eq_self_iff d s hs _).mpr rfl
  have hne : s.drop j ++ s.take j ≠ [] := by
    intro h
    obtain ⟨h1, h2⟩ := List.append_eq_nil_iff.mp h
    apply hs
    rw [← List.take_append_drop j s, h1, h2]; rfl
  refine ((drive_eq_self_iff d _ hne _).mp ?_)
  rw [drive_append (d := d) (s.drop j) (s.take j)]
  have h2 : drive d (s.drop j) (drive d (s.take j) (fixedPt d s)) =
      drive d s (fixedPt d s) := by
    rw [← drive_append, List.take_append_drop]
  rw [h2, hfix]


theorem step_parity (d : ℤ) (hd : d = 1 ∨ d = -1) (b : Bool) (x : ℚ) (hx : IsQOdd x)
    (hy : IsQOdd (stepD d b x)) : b = true ↔ ¬ Even x.num := by
  have hdo : ¬ Even d := by rcases hd with rfl | rfl <;> decide
  have hq : ¬ Even (x.den : ℤ) := by
    rw [Int.not_even_iff_odd]; exact Int.odd_coe_nat _ |>.mpr hx
  have hv : ¬ Even ((stepD d b x).den : ℤ) := by
    rw [Int.not_even_iff_odd]; exact Int.odd_coe_nat _ |>.mpr hy
  have hxe := Rat.num_div_den x
  have hye := Rat.num_div_den (stepD d b x)
  have hq0 : (x.den : ℚ) ≠ 0 := by exact_mod_cast x.den_nz
  have hv0 : ((stepD d b x).den : ℚ) ≠ 0 := by exact_mod_cast (stepD d b x).den_nz
  set p := x.num with hp
  set u := (stepD d b x).num with hu
  set q := x.den with hqd
  set v := (stepD d b x).den with hvd
  cases b
  · have hye' : (u : ℚ) / v = x / 2 := by simpa [stepD] using hye
    rw [← hxe] at hye'
    field_simp at hye'
    have hz : u * q * 2 = v * p := by exact_mod_cast hye'
    have he : Even ((v : ℤ) * p) := ⟨u * q, by linarith⟩
    rcases Int.even_mul.mp he with h | h
    · exact absurd h hv
    · simpa using h
  · have hye' : (u : ℚ) / v = (3 * x + d) / 2 := by simpa [stepD] using hye
    rw [← hxe] at hye'
    field_simp at hye'
    have hz : u * q * 2 = v * (3 * p + q * d) := by exact_mod_cast hye'
    have he : Even ((v : ℤ) * (3 * p + q * d)) := ⟨u * q, by linarith⟩
    simp only [true_iff]
    intro hpe
    rcases Int.even_mul.mp he with h | h
    · exact hv h
    · simp [Int.even_add, Int.even_mul, hpe, hq, hdo] at h

/-! Realization (part (iii)) -/

theorem Td_eq_stepD (d : ℤ) (x : ℚ) : Td d x = stepD d (parity x) x := by
  unfold Td stepD parity
  by_cases h : Even x.num <;> simp [h]

theorem parity_eq_of_iff {b : Bool} {x : ℚ} (h : b = true ↔ ¬ Even x.num) : parity x = b := by
  unfold parity
  cases b <;> simp_all

theorem drive_take_succ (d : ℤ) (s : List Bool) (j : ℕ) (hj : j < s.length) (x : ℚ) :
    drive d (s.take (j + 1)) x = stepD d (s.getD j false) (drive d (s.take j) x) := by
  rw [List.take_add_one, drive_append, List.getElem?_eq_getElem hj,
    List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hj]
  rfl

theorem parity_drive (d : ℤ) (hd : d = 1 ∨ d = -1) (s : List Bool) (hs : s ≠ []) (j : ℕ)
    (hj : j < s.length) :
    parity (drive d (s.take j) (fixedPt d s)) = s.getD j false := by
  apply parity_eq_of_iff
  apply step_parity d hd
  · rw [drive_take_fixed d s hs j]
    exact fixedPt_odd d _ (by
      intro h
      obtain ⟨h1, h2⟩ := List.append_eq_nil_iff.mp h
      apply hs
      rw [← List.take_append_drop j s, h1, h2]; rfl)
  · rw [← drive_take_succ d s j hj, drive_take_fixed d s hs (j + 1)]
    exact fixedPt_odd d _ (by
      intro h
      obtain ⟨h1, h2⟩ := List.append_eq_nil_iff.mp h
      apply hs
      rw [← List.take_append_drop (j + 1) s, h1, h2]; rfl)

theorem orbit_eq_drive (d : ℤ) (hd : d = 1 ∨ d = -1) (s : List Bool) (hs : s ≠ []) (j : ℕ)
    (hj : j ≤ s.length) :
    (Td d)^[j] (fixedPt d s) = drive d (s.take j) (fixedPt d s) := by
  induction j with
  | zero => simp [drive]
  | succ j ih =>
    rw [Function.iterate_succ_apply', ih (by omega), Td_eq_stepD,
      parity_drive d hd s hs j (by omega), drive_take_succ d s j (by omega)]

theorem part_iii : realization := by
  intro d hd s hs
  have hfix : drive d s (fixedPt d s) = fixedPt d s := (drive_eq_self_iff d s hs _).mpr rfl
  refine ⟨fixedPt_odd d s hs, ?_, ?_⟩
  · apply List.ext_getElem
    · simp [parityVec]
    · intro j h1 h2
      simp only [parityVec, List.getElem_map, List.getElem_range]
      rw [orbit_eq_drive d hd s hs j (by omega), parity_drive d hd s hs j h2,
        List.getD_eq_getElem?_getD, List.getElem?_eq_getElem h2]
      rfl
  · rw [orbit_eq_drive d hd s hs _ le_rfl, List.take_length, hfix]

/-! Integer cycles (part (iv)) -/

/-- `T_d` on `ℤ`. -/
def tz (d : ℤ) (z : ℤ) : ℤ := if Even z then z / 2 else (3 * z + d) / 2

theorem Td_intCast (d : ℤ) (hd : d = 1 ∨ d = -1) (z : ℤ) :
    Td d (z : ℚ) = ((tz d z : ℤ) : ℚ) := by
  unfold Td tz
  rw [Rat.num_intCast]
  split_ifs with h
  · obtain ⟨r, hr⟩ := h
    have : z / 2 = r := by omega
    rw [this]; subst hr; push_cast; ring
  · rw [Int.not_even_iff_odd] at h
    obtain ⟨r, hr⟩ := h
    rcases hd with rfl | rfl
    · have : (3 * z + 1) / 2 = 3 * r + 2 := by omega
      rw [this]; subst hr; push_cast; ring
    · have : (3 * z + -1) / 2 = 3 * r + 1 := by omega
      rw [this]; subst hr; push_cast; ring

theorem Td_iter_intCast (d : ℤ) (hd : d = 1 ∨ d = -1) (x : ℤ) (j : ℕ) :
    (Td d)^[j] (x : ℚ) = (((tz d)^[j] x : ℤ) : ℚ) := by
  induction j with
  | zero => rfl
  | succ j ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih, Td_intCast d hd]

theorem parityVec_succ (d : ℤ) (x : ℚ) (m : ℕ) :
    parityVec d x (m + 1) = parity x :: parityVec d (Td d x) m := by
  simp [parityVec, List.range_succ_eq_map, Function.iterate_succ_apply]

theorem drive_parityVec (d : ℤ) (m : ℕ) : ∀ x : ℚ,
    drive d (parityVec d x m) x = (Td d)^[m] x := by
  induction m with
  | zero => intro x; rfl
  | succ m ih =>
    intro x
    rw [parityVec_succ, drive, ← Td_eq_stepD, ih, Function.iterate_succ_apply]

theorem part_iv : integrality := by
  intro d hd
  refine ⟨fun s hs => ?_, fun x n hn hx => ?_⟩
  · have hDq : (((2 : ℤ) ^ s.length - 3 ^ weight s : ℤ) : ℚ) = (2 : ℚ) ^ s.length - 3 ^ weight s := by
      push_cast; rfl
    have hD := denom_ne_zero s hs
    have hdd : (d : ℤ) * d = 1 := by rcases hd with rfl | rfl <;> norm_num
    constructor
    · intro h
      have h0 := h 0
      simp only [Function.iterate_zero, id] at h0
      have h1 := Rat.coe_int_num_of_den_eq_one h0
      have h2 : (fixedPt d s).num * ((2 : ℚ) ^ s.length - 3 ^ weight s) = d * (rho s : ℚ) := by
        rw [h1, fixedPt_eq]; field_simp
      have h3 : (fixedPt d s).num * ((2 : ℤ) ^ s.length - 3 ^ weight s) = d * rho s := by
        rw [← hDq] at h2; exact_mod_cast h2
      refine ⟨d * (fixedPt d s).num, ?_⟩
      linear_combination (-d) * h3 - (rho s) * hdd
    · rintro ⟨c, hc⟩ i
      have : fixedPt d s = ((d * c : ℤ) : ℚ) := by
        rw [fixedPt_eq, hc]; push_cast
        field_simp
      rw [this, Td_iter_intCast d hd]
      exact Rat.den_intCast _
  · have hs : parityVec d (x : ℚ) n ≠ [] := by
      intro h
      have := congrArg List.length h
      simp [parityVec] at this
      omega
    exact (drive_eq_self_iff d _ hs _).mp (by rw [drive_parityVec]; exact hx)

/-! Product form and the trivial orbit -/

theorem tz_pos (d : ℤ) (hd : d = 1 ∨ d = -1) (z : ℤ) (hz : 0 < z) : 0 < tz d z := by
  unfold tz
  split_ifs with h
  · rw [Int.even_iff] at h; omega
  · rw [Int.not_even_iff] at h
    rcases hd with rfl | rfl <;> omega

theorem tz_neg (d : ℤ) (hd : d = 1 ∨ d = -1) (z : ℤ) (hz : z < 0) : tz d z < 0 := by
  unfold tz
  split_ifs with h
  · rw [Int.even_iff] at h; omega
  · rw [Int.not_even_iff] at h
    rcases hd with rfl | rfl <;> omega

theorem tz_iter_pos (d : ℤ) (hd : d = 1 ∨ d = -1) (x : ℤ) (hx : 0 < x) (j : ℕ) :
    0 < (tz d)^[j] x := by
  induction j with
  | zero => simpa using hx
  | succ j ih => rw [Function.iterate_succ_apply']; exact tz_pos d hd _ ih

theorem tz_iter_neg (d : ℤ) (hd : d = 1 ∨ d = -1) (x : ℤ) (hx : x < 0) (j : ℕ) :
    (tz d)^[j] x < 0 := by
  induction j with
  | zero => simpa using hx
  | succ j ih => rw [Function.iterate_succ_apply']; exact tz_neg d hd _ ih

theorem Td_mul (d : ℤ) (y : ℚ) (hy : y ≠ 0) :
    Td d y = y * (if parity y = true then 3 + d / y else 1) / 2 := by
  unfold Td parity
  by_cases h : Even y.num
  · simp [h]
  · simp only [h, ite_false, decide_true, ite_true, not_false_eq_true]
    field_simp

theorem pow_mul_orbit (d : ℤ) (x : ℚ) (m : ℕ) (h : ∀ j < m, (Td d)^[j] x ≠ 0) :
    (2 : ℚ) ^ m * (Td d)^[m] x = x * ∏ j ∈ Finset.range m,
      (if parity ((Td d)^[j] x) = true then 3 + d / (Td d)^[j] x else 1) := by
  induction m with
  | zero => simp
  | succ m ih =>
    have ih' := ih (fun j hj => h j (by omega))
    rw [Finset.prod_range_succ, Function.iterate_succ_apply', Td_mul d _ (h m (by omega)), pow_succ]
    generalize (if parity ((Td d)^[m] x) = true then 3 + (d : ℚ) / (Td d)^[m] x else 1) = g at *
    generalize (Td d)^[m] x = y at *
    linear_combination g * ih'

theorem prod_form (d : ℤ) (x : ℤ) (n : ℕ) (hx : (Td d)^[n] (x : ℚ) = x) (hx0 : (x : ℚ) ≠ 0)
    (h : ∀ j < n, (Td d)^[j] (x : ℚ) ≠ 0) :
    (2 : ℚ) ^ n = ∏ j ∈ oddSteps d x n, (3 + d / (Td d)^[j] (x : ℚ)) := by
  have h1 := pow_mul_orbit d (x : ℚ) n h
  rw [hx] at h1
  have h2 : (2 : ℚ) ^ n = ∏ j ∈ Finset.range n,
      (if parity ((Td d)^[j] (x : ℚ)) = true then 3 + d / (Td d)^[j] (x : ℚ) else 1) :=
    mul_left_cancel₀ hx0 (by linear_combination h1)
  rw [oddSteps, Finset.prod_filter]
  exact h2

theorem Td_one_one : Td 1 (1 : ℚ) = 2 := by
  norm_num [Td]

theorem Td_one_two : Td 1 (2 : ℚ) = 1 := by
  simp [Td]

theorem Td_iter_one_two (t : ℕ) : (Td 1)^[t] (1 : ℚ) = 1 ∨ (Td 1)^[t] (1 : ℚ) = 2 := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h | h <;> rw [h]
    · right; exact Td_one_one
    · left; exact Td_one_two

theorem orbit_periodic (d : ℤ) (y : ℚ) (n : ℕ) (hy : (Td d)^[n] y = y) (j : ℕ) :
    (Td d)^[j] y = (Td d)^[j % n] y := by
  have h : Function.IsPeriodicPt (Td d) n y := hy
  exact (h.iterate_mod_apply j).symm

theorem trivial_of_reaches_one (y : ℚ) (n : ℕ) (hn : 1 ≤ n) (hy : (Td 1)^[n] y = y) (i : ℕ)
    (hi : (Td 1)^[i] y = 1) (j : ℕ) : (Td 1)^[j] y = 1 ∨ (Td 1)^[j] y = 2 := by
  have h1 : (Td 1)^[j + n * (i + 1)] y = (Td 1)^[j] y := by
    rw [orbit_periodic 1 y n hy (j + n * (i + 1)), orbit_periodic 1 y n hy j]
    rw [Nat.add_mul_mod_self_left]
  rw [← h1]
  have h2 : j + n * (i + 1) = (j + n * (i + 1) - i) + i := by
    have : i ≤ n * (i + 1) := by nlinarith
    omega
  rw [h2, Function.iterate_add_apply, hi]
  exact Td_iter_one_two _

/-! Pinch for positive cycles (part (v)) -/

theorem orbit_pos (d : ℤ) (hd : d = 1 ∨ d = -1) (x : ℤ) (hx : 0 < x) (j : ℕ) :
    (0 : ℚ) < (Td d)^[j] (x : ℚ) := by
  rw [Td_iter_intCast d hd]; exact_mod_cast tz_iter_pos d hd x hx j

theorem orbit_neg (d : ℤ) (hd : d = 1 ∨ d = -1) (x : ℤ) (hx : x < 0) (j : ℕ) :
    (Td d)^[j] (x : ℚ) < 0 := by
  rw [Td_iter_intCast d hd]; exact_mod_cast tz_iter_neg d hd x hx j

theorem parity_two : parity (2 : ℚ) = false := by
  simp [parity]

theorem pos_prod (x : ℤ) (hx : 0 < x) (n : ℕ) (hc : (Td 1)^[n] (x : ℚ) = x) :
    (2 : ℚ) ^ n = ∏ j ∈ oddSteps 1 x n, (3 + 1 / (Td 1)^[j] (x : ℚ)) := by
  have h := prod_form 1 x n hc (by exact_mod_cast hx.ne')
    (fun j _ => (orbit_pos 1 (Or.inl rfl) x hx j).ne')
  simpa only [Int.cast_one] using h

theorem pos_bounds (x : ℤ) (hx : 0 < x) (n : ℕ) (hn : 1 ≤ n) (hc : (Td 1)^[n] (x : ℚ) = x)
    (m : ℤ) (hm1 : ∃ j < n, (Td 1)^[j] (x : ℚ) = m)
    (hm2 : ∀ j < n, (m : ℚ) ≤ (Td 1)^[j] (x : ℚ)) :
    3 ^ (oddSteps 1 x n).card < 2 ^ n ∧
      (2 : ℚ) ^ n ≤ (3 + 1 / (m : ℚ)) ^ (oddSteps 1 x n).card ∧
      ((2 : ℚ) ^ n = (3 + 1 / (m : ℚ)) ^ (oddSteps 1 x n).card ↔
        ∀ j : ℕ, (Td 1)^[j] (x : ℚ) = 1 ∨ (Td 1)^[j] (x : ℚ) = 2) := by
  have hP := pos_prod x hx n hc
  set K := oddSteps 1 x n with hK
  have hmpos : (0 : ℚ) < m := by
    obtain ⟨j, _, hj⟩ := hm1
    rw [← hj]; exact orbit_pos 1 (Or.inl rfl) x hx j
  have hKne : K.Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty] at h
    rw [h] at hP
    have : (2 : ℚ) ^ 1 ≤ 2 ^ n := pow_le_pow_right₀ (by norm_num) hn
    simp at hP
    linarith
  have hKn : ∀ j ∈ K, j < n := fun j hj => Finset.mem_range.mp (Finset.mem_filter.mp hj).1
  have hfac : ∀ j ∈ K, (3 : ℚ) < 3 + 1 / (Td 1)^[j] (x : ℚ) := fun j _ => by
    have := orbit_pos 1 (Or.inl rfl) x hx j
    have : (0 : ℚ) < 1 / (Td 1)^[j] (x : ℚ) := by positivity
    linarith
  have hfpos : ∀ j ∈ K, (0 : ℚ) < 3 + 1 / (Td 1)^[j] (x : ℚ) := fun j hj => by
    linarith [hfac j hj]
  have hlow : (3 : ℚ) ^ K.card < 2 ^ n := by
    rw [hP]
    calc (3 : ℚ) ^ K.card = ∏ j ∈ K, (3 : ℚ) := (Finset.prod_const 3).symm
      _ < _ := Finset.prod_lt_prod_of_nonempty₀ (fun _ _ => by norm_num) hfac hKne
  have hle : ∀ j ∈ K, 3 + 1 / (Td 1)^[j] (x : ℚ) ≤ 3 + 1 / (m : ℚ) := fun j hj => by
    have := one_div_le_one_div_of_le hmpos (hm2 j (hKn j hj))
    linarith
  have hup : (2 : ℚ) ^ n ≤ (3 + 1 / (m : ℚ)) ^ K.card := by
    rw [hP]
    calc _ ≤ ∏ j ∈ K, (3 + 1 / (m : ℚ)) := Finset.prod_le_prod₀ (fun j hj => (hfpos j hj).le) hle
      _ = _ := Finset.prod_const _
  refine ⟨by exact_mod_cast hlow, hup, ⟨fun heq => ?_, fun htriv => ?_⟩⟩
  · -- equality forces every odd element to equal `m`, hence `m = 1`
    have hall : ∀ j ∈ K, (Td 1)^[j] (x : ℚ) = m := by
      by_contra hne
      push Not at hne
      obtain ⟨j, hj, hjm⟩ := hne
      have hlt : (Td 1)^[j] (x : ℚ) > m := lt_of_le_of_ne (hm2 j (hKn j hj)) (Ne.symm hjm)
      have : 3 + 1 / (Td 1)^[j] (x : ℚ) < 3 + 1 / (m : ℚ) := by
        have := one_div_lt_one_div_of_lt hmpos hlt
        linarith
      have h2 := Finset.prod_lt_prod₀ hfpos hle ⟨j, hj, this⟩
      rw [Finset.prod_const, ← hP, heq] at h2
      exact lt_irrefl _ h2
    have hk : K.card ≠ 0 := (Finset.card_pos.mpr hKne).ne'
    have hm0 : (m : ℚ) ≠ 0 := hmpos.ne'
    have h1 : (2 : ℚ) ^ n * (m : ℚ) ^ K.card = (3 * (m : ℚ) + 1) ^ K.card := by
      rw [heq, ← mul_pow]; congr 1; field_simp
    have h2 : (2 : ℤ) ^ n * m ^ K.card = (3 * m + 1) ^ K.card := by exact_mod_cast h1
    have hdvd : (m : ℤ) ^ K.card ∣ (3 * m + 1) ^ K.card := ⟨2 ^ n, by rw [← h2]; ring⟩
    have hcop : IsCoprime ((m : ℤ) ^ K.card) ((3 * m + 1) ^ K.card) :=
      (show IsCoprime m (3 * m + 1) from ⟨-3, 1, by ring⟩).pow
    have hunit : IsUnit ((m : ℤ) ^ K.card) := hcop.isUnit_of_dvd' dvd_rfl hdvd
    have hm1' : IsUnit m := (isUnit_pow_iff hk).mp hunit
    have hmone : m = 1 := by
      rcases Int.isUnit_iff.mp hm1' with h | h
      · exact h
      · rw [h] at hmpos; norm_num at hmpos
    obtain ⟨j0, hj0⟩ := hKne
    have h0 := hall j0 hj0
    rw [hmone] at h0
    exact trivial_of_reaches_one (x : ℚ) n hn hc j0 (by simpa using h0)
  · -- the trivial cycle: every odd element is 1
    have hone : ∀ j ∈ K, (Td 1)^[j] (x : ℚ) = 1 := by
      intro j hj
      rcases htriv j with h | h
      · exact h
      · have := (Finset.mem_filter.mp hj).2
        rw [h, parity_two] at this
        exact absurd this (by decide)
    obtain ⟨j0, hj0⟩ := hKne
    have hm1' : m = 1 := by
      have h1 : (m : ℚ) ≤ 1 := by
        have := hm2 j0 (hKn j0 hj0); rwa [hone j0 hj0] at this
      have h2 : m ≤ 1 := by exact_mod_cast h1
      have h3 : 0 < m := by exact_mod_cast hmpos
      omega
    rw [hP, Finset.prod_congr rfl (fun j hj => by rw [hone j hj]), Finset.prod_const, hm1']
    norm_num

/-! Negative and cousin pinch -/

theorem neg_pinch (d : ℤ) (x : ℤ) (n : ℕ) (hn : 1 ≤ n) (hc : (Td d)^[n] (x : ℚ) = x)
    (hcond : ∀ j : ℕ, (d : ℚ) / (Td d)^[j] (x : ℚ) < 0 ∧ -1 ≤ (d : ℚ) / (Td d)^[j] (x : ℚ)) :
    2 ^ n < 3 ^ (oddSteps d x n).card := by
  have hnz : ∀ j : ℕ, (Td d)^[j] (x : ℚ) ≠ 0 := fun j h => by
    have := (hcond j).1
    rw [h, div_zero] at this
    exact lt_irrefl _ this
  have hP := prod_form d x n hc (by simpa using hnz 0) (fun j _ => hnz j)
  set K := oddSteps d x n with hK
  have hKne : K.Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty] at h
    rw [h] at hP
    have : (2 : ℚ) ^ 1 ≤ 2 ^ n := pow_le_pow_right₀ (by norm_num) hn
    simp at hP
    linarith
  have hfpos : ∀ j ∈ K, (0 : ℚ) < 3 + d / (Td d)^[j] (x : ℚ) := fun j _ => by
    linarith [(hcond j).2]
  have hflt : ∀ j ∈ K, 3 + (d : ℚ) / (Td d)^[j] (x : ℚ) < 3 := fun j _ => by
    linarith [(hcond j).1]
  have h1 : (2 : ℚ) ^ n < 3 ^ K.card := by
    rw [hP]
    calc _ < ∏ j ∈ K, (3 : ℚ) := Finset.prod_lt_prod_of_nonempty₀ hfpos hflt hKne
      _ = _ := Finset.prod_const _
  exact_mod_cast h1

theorem orbit_int (d : ℤ) (hd : d = 1 ∨ d = -1) (x : ℤ) (j : ℕ) :
    ∃ z : ℤ, (Td d)^[j] (x : ℚ) = z := ⟨_, Td_iter_intCast d hd x j⟩

theorem part_v : pinch := by
  refine ⟨?_, ?_, ?_⟩
  · intro x hx n hn hc
    exact ⟨pos_prod x hx n hc, fun m hm1 hm2 => pos_bounds x hx n hn hc m hm1 hm2⟩
  · intro x hx n hn hc
    refine neg_pinch 1 x n hn hc fun j => ?_
    obtain ⟨z, hz⟩ := orbit_int 1 (Or.inl rfl) x j
    have hneg : (z : ℚ) < 0 := hz ▸ orbit_neg 1 (Or.inl rfl) x hx j
    have hz1 : (z : ℚ) ≤ -1 := by
      have : z < 0 := by exact_mod_cast hneg
      exact_mod_cast (by omega : z ≤ -1)
    rw [hz]
    refine ⟨?_, ?_⟩
    · simpa using hneg
    · simp only [Int.cast_one]
      rw [le_div_iff_of_neg hneg]; linarith
  · intro x hx n hn hc
    refine neg_pinch (-1) x n hn hc fun j => ?_
    obtain ⟨z, hz⟩ := orbit_int (-1) (Or.inr rfl) x j
    have hpos : (0 : ℚ) < z := hz ▸ orbit_pos (-1) (Or.inr rfl) x hx j
    have hz1 : (1 : ℚ) ≤ z := by
      have : 0 < z := by exact_mod_cast hpos
      exact_mod_cast (by omega : 1 ≤ z)
    rw [hz]
    refine ⟨?_, ?_⟩
    · simp only [Int.cast_neg, Int.cast_one]
      exact div_neg_of_neg_of_pos (by norm_num) hpos
    · simp only [Int.cast_neg, Int.cast_one]
      rw [le_div_iff₀ hpos]; linarith

/-! Floor dead test (part (vi)) -/

theorem pos_cycle_min (x : ℤ) (hx : 0 < x) (n : ℕ) (hn : 1 ≤ n) (hc : (Td 1)^[n] (x : ℚ) = x) :
    ∃ m : ℤ, 0 < m ∧ (∃ j < n, (Td 1)^[j] (x : ℚ) = m) ∧
      3 ^ (oddSteps 1 x n).card < 2 ^ n ∧ 1 ≤ (oddSteps 1 x n).card ∧
      (2 : ℚ) ^ n ≤ (3 + 1 / (m : ℚ)) ^ (oddSteps 1 x n).card := by
  obtain ⟨j0, hj0, hmin⟩ := Finset.exists_min_image (Finset.range n)
    (fun j => (tz 1)^[j] x) ⟨0, Finset.mem_range.mpr hn⟩
  have hm1 : ∃ j < n, (Td 1)^[j] (x : ℚ) = (((tz 1)^[j0] x : ℤ) : ℚ) :=
    ⟨j0, Finset.mem_range.mp hj0, Td_iter_intCast 1 (Or.inl rfl) x j0⟩
  have hm2 : ∀ j < n, ((((tz 1)^[j0] x : ℤ)) : ℚ) ≤ (Td 1)^[j] (x : ℚ) := fun j hj => by
    rw [Td_iter_intCast 1 (Or.inl rfl) x j]
    exact_mod_cast hmin j (Finset.mem_range.mpr hj)
  obtain ⟨h1, h2, -⟩ := pos_bounds x hx n hn hc _ hm1 hm2
  refine ⟨(tz 1)^[j0] x, tz_iter_pos 1 (Or.inl rfl) x hx j0, hm1, h1, ?_, h2⟩
  rcases Nat.eq_zero_or_pos (oddSteps 1 x n).card with h | h
  · rw [h] at h2
    have : (2 : ℚ) ^ 1 ≤ 2 ^ n := pow_le_pow_right₀ (by norm_num) hn
    simp at h2
    linarith
  · exact h

theorem nMin_le (k n : ℕ) (h : 3 ^ k < 2 ^ n) : nMin k ≤ n := Nat.sInf_le h

theorem part_vi : deadTest := by
  have hcol : ∀ k n : ℕ, n < nMin k → ∀ x : ℤ, ¬ IsPosCycle n k x := by
    rintro k n hlt x ⟨hx, hn, hc, hk⟩
    obtain ⟨m, -, -, h1, -, -⟩ := pos_cycle_min x hx n hn hc
    rw [hk] at h1
    exact absurd (nMin_le k n h1) (by omega)
  refine ⟨hcol, fun V hV => ?_⟩
  have hexcl : ∀ n k : ℕ, DeadTest V n k → ∀ x : ℤ, IsPosCycle n k x → x = 1 ∨ x = 2 := by
    rintro n k hdead x ⟨hx, hn, hc, hk⟩
    by_contra hnt
    obtain ⟨m, hm0, ⟨j, hj, hjm⟩, -, hk1, hup⟩ := pos_cycle_min x hx n hn hc
    rw [hk] at hk1 hup
    have hVm : V < m := by
      by_contra hle
      push Not at hle
      obtain ⟨i, hi⟩ := hV m.toNat (by omega) (by omega)
      have hcast : ((m.toNat : ℕ) : ℚ) = (m : ℚ) := by
        have : ((m.toNat : ℤ)) = m := Int.toNat_of_nonneg hm0.le
        exact_mod_cast this
      rw [hcast, ← hjm, ← Function.iterate_add_apply] at hi
      rcases trivial_of_reaches_one (x : ℚ) n hn hc (i + j) hi 0 with h | h
      · exact hnt (Or.inl (by simp only [Function.iterate_zero, id] at h; exact_mod_cast h))
      · exact hnt (Or.inr (by simp only [Function.iterate_zero, id] at h; exact_mod_cast h))
    unfold DeadTest at hdead
    rcases Nat.eq_zero_or_pos V with hV0 | hV0
    · subst hV0
      simp [zero_pow (by omega : k ≠ 0)] at hdead
    · have hVq : (0 : ℚ) < V := by exact_mod_cast hV0
      have hmq : (V : ℚ) < m := by exact_mod_cast hVm
      have hlt : 1 / (m : ℚ) < 1 / V := one_div_lt_one_div_of_lt hVq hmq
      have hpow : (3 + 1 / (m : ℚ)) ^ k < (3 + 1 / (V : ℚ)) ^ k :=
        pow_lt_pow_left₀ (by linarith) (by positivity) (by omega)
      have h1 : (2 : ℚ) ^ n < (3 + 1 / (V : ℚ)) ^ k := lt_of_le_of_lt hup hpow
      have h2 : (V : ℚ) ^ k * 2 ^ n < (3 * V + 1) ^ k := by
        have : ((3 : ℚ) * V + 1) ^ k = V ^ k * (3 + 1 / (V : ℚ)) ^ k := by
          rw [← mul_pow]; congr 1; field_simp
        rw [this]
        exact mul_lt_mul_of_pos_left h1 (by positivity)
      have h3 : (V ^ k * 2 ^ n : ℕ) < (3 * V + 1) ^ k := by exact_mod_cast h2
      omega
  refine ⟨hexcl, fun n n' k hle hd => ?_, fun k hk n x hx => ?_⟩
  · unfold DeadTest at *
    exact hd.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num) hle))
  · by_cases h : n < nMin k
    · exact absurd hx (hcol k n h x)
    · push Not at h
      refine hexcl n k ?_ x hx
      unfold DeadTest at *
      exact hk.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num) h))

/-! Cycle sets and `T_d` on `ℤ` -/

theorem Cd_odd (d z : ℤ) (hz : ¬ Even z) : Cd d z = 3 * z + d := by simp [Cd, hz]

theorem Cd_even (d z : ℤ) (hz : Even z) : Cd d z = z / 2 := by simp [Cd, hz]

theorem tz_even (d z : ℤ) (hz : Even z) : tz d z = z / 2 := by simp [tz, hz]

theorem tz_odd (d z : ℤ) (hz : ¬ Even z) : tz d z = (3 * z + d) / 2 := by simp [tz, hz]

theorem even_inter (d : ℤ) (hd : d = 1 ∨ d = -1) (y : ℤ) (hy : ¬ Even y) :
    Even (3 * y + d) := by
  rw [Int.not_even_iff] at hy
  rw [Int.even_iff]
  rcases hd with rfl | rfl <;> omega

theorem Cd_Cd_odd (d : ℤ) (hd : d = 1 ∨ d = -1) (z : ℤ) (hz : ¬ Even z) :
    Cd d (Cd d z) = tz d z := by
  rw [Cd_odd d z hz, Cd_even d _ (even_inter d hd z hz), tz_odd d z hz]

theorem Cd_eq_tz_even (d z : ℤ) (hz : Even z) : Cd d z = tz d z := by
  rw [Cd_even d z hz, tz_even d z hz]

theorem cycle_inj (f : ℤ → ℤ) (S : Finset ℤ) (hm : ∀ x ∈ S, f x ∈ S)
    (ht : ∀ x ∈ S, ∀ y ∈ S, ∃ i : ℕ, f^[i] x = y) : ∀ x ∈ S, ∀ y ∈ S, f x = f y → x = y := by
  have hmaps : Set.MapsTo f S S := fun x hx => hm x hx
  have hsurj : Set.SurjOn f S S := by
    intro y hy
    have hy' : y ∈ S := hy
    obtain ⟨i, hi⟩ := ht (f y) (hm y hy') y hy'
    cases i with
    | zero => exact ⟨y, hy, by simpa using hi⟩
    | succ i =>
      refine ⟨f^[i] (f y), ?_, ?_⟩
      · exact hmaps.iterate i (hm y hy')
      · rw [← Function.iterate_succ_apply' f i (f y)]
        exact hi
  have := (Set.Finite.surjOn_iff_bijOn_of_mapsTo (Finset.finite_toSet S) hmaps).mp hsurj
  exact fun x hx y hy h => this.injOn hx hy h

/-- `T_d`-cycle in integer form. -/
def IsTCycleZ (d : ℤ) (S : Finset ℤ) : Prop :=
  S.Nonempty ∧ 0 ∉ S ∧ (∀ x ∈ S, tz d x ∈ S) ∧ ∀ x ∈ S, ∀ y ∈ S, ∃ i : ℕ, (tz d)^[i] x = y

theorem isTCycle_iff (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) :
    IsTCycle d S ↔ IsTCycleZ d S := by
  unfold IsTCycle IsTCycleZ
  refine and_congr Iff.rfl (and_congr Iff.rfl (and_congr ?_ ?_))
  · refine forall₂_congr fun x hx => ?_
    rw [Td_intCast d hd]
    constructor
    · rintro ⟨y, hy, h⟩
      have : tz d x = y := by exact_mod_cast h
      rw [this]; exact hy
    · intro h; exact ⟨_, h, rfl⟩
  · refine forall₂_congr fun x hx => forall₂_congr fun y hy => ?_
    simp only [Td_iter_intCast d hd, Int.cast_inj]

/-! Contraction of a `C_d`-cycle -/

theorem mem_inter (d : ℤ) (S : Finset ℤ) (w : ℤ) :
    w ∈ intermediates d S ↔ ∃ y ∈ S, ¬ Even y ∧ w = 3 * y + d := by
  simp only [intermediates, Finset.mem_image, Finset.mem_filter]
  constructor
  · rintro ⟨y, ⟨hy, ho⟩, h⟩; exact ⟨y, hy, ho, h.symm⟩
  · rintro ⟨y, hy, ho, h⟩; exact ⟨y, ⟨hy, ho⟩, h.symm⟩

theorem inter_even (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (w : ℤ)
    (h : w ∈ intermediates d S) : Even w := by
  obtain ⟨y, _, ho, rfl⟩ := (mem_inter d S w).mp h
  exact even_inter d hd y ho

theorem inter_subset (d : ℤ) (S : Finset ℤ) (hS : IsCCycle d S) : intermediates d S ⊆ S := by
  intro w hw
  obtain ⟨y, hy, ho, rfl⟩ := (mem_inter d S w).mp hw
  rw [← Cd_odd d y ho]
  exact hS.2.2.1 y hy

theorem mem_contract (d : ℤ) (S : Finset ℤ) (x : ℤ) :
    x ∈ contract d S ↔ x ∈ S ∧ ¬ ∃ y ∈ S, ¬ Even y ∧ x = 3 * y + d := by
  unfold contract
  rw [Finset.mem_sdiff, mem_inter]

theorem cCycle_inj (d : ℤ) (S : Finset ℤ) (hS : IsCCycle d S) :
    ∀ x ∈ S, ∀ y ∈ S, Cd d x = Cd d y → x = y :=
  cycle_inj (Cd d) S hS.2.2.1 hS.2.2.2

theorem tz_mem_of_cCycle (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsCCycle d S)
    (x : ℤ) (hx : x ∈ S) : tz d x ∈ S := by
  by_cases hxe : Even x
  · rw [← Cd_eq_tz_even d x hxe]; exact hS.2.2.1 x hx
  · rw [← Cd_Cd_odd d hd x hxe]; exact hS.2.2.1 _ (hS.2.2.1 x hx)

theorem contract_tz_mem (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsCCycle d S)
    (x : ℤ) (hx : x ∈ contract d S) : tz d x ∈ contract d S := by
  rw [mem_contract] at hx ⊢
  obtain ⟨hxS, hxn⟩ := hx
  refine ⟨tz_mem_of_cCycle d hd S hS x hxS, ?_⟩
  rintro ⟨y, hyS, hyo, hy⟩
  have hCy : Cd d y = tz d x := by rw [Cd_odd d y hyo, hy]
  by_cases hxe : Even x
  · have h1 : Cd d y = Cd d x := by rw [hCy, Cd_eq_tz_even d x hxe]
    exact hyo (cCycle_inj d S hS y hyS x hxS h1 ▸ hxe)
  · have hCx : Cd d x ∈ S := hS.2.2.1 x hxS
    have h1 : Cd d y = Cd d (Cd d x) := by rw [hCy, Cd_Cd_odd d hd x hxe]
    have h2 := cCycle_inj d S hS y hyS _ hCx h1
    rw [Cd_odd d x hxe] at h2
    exact hyo (h2 ▸ even_inter d hd x hxe)

theorem contract_nonempty (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsCCycle d S) :
    (contract d S).Nonempty := by
  obtain ⟨x, hx, hmin⟩ := Finset.exists_min_image S (fun x => x.natAbs) hS.1
  refine ⟨x, (mem_contract d S x).mpr ⟨hx, ?_⟩⟩
  rintro ⟨y, hy, hyo, hxy⟩
  have h := hmin y hy
  rw [Int.not_even_iff] at hyo
  rcases hd with rfl | rfl <;> omega

theorem reach_aux (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsCCycle d S) :
    ∀ m : ℕ, ∀ x ∈ contract d S, ∀ y ∈ contract d S, (Cd d)^[m] x = y →
      ∃ i : ℕ, (tz d)^[i] x = y := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro x hx y hy h
    cases m with
    | zero => exact ⟨0, by simpa using h⟩
    | succ m' =>
      rw [Function.iterate_succ_apply] at h
      by_cases hxe : Even x
      · have hx' := contract_tz_mem d hd S hS x hx
        rw [← Cd_eq_tz_even d x hxe] at hx'
        obtain ⟨i, hi⟩ := ih m' (by omega) (Cd d x) hx' y hy h
        exact ⟨i + 1, by rw [Function.iterate_succ_apply, ← Cd_eq_tz_even d x hxe]; exact hi⟩
      · cases m' with
        | zero =>
          exfalso
          have h' : y = 3 * x + d := by rw [← h, Cd_odd d x hxe]; rfl
          exact ((mem_contract d S y).mp hy).2 ⟨x, ((mem_contract d S x).mp hx).1, hxe, h'⟩
        | succ m'' =>
          rw [Function.iterate_succ_apply, Cd_Cd_odd d hd x hxe] at h
          obtain ⟨i, hi⟩ := ih m'' (by omega) (tz d x) (contract_tz_mem d hd S hS x hx) y hy h
          exact ⟨i + 1, by rw [Function.iterate_succ_apply]; exact hi⟩

theorem contract_isTCycleZ (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsCCycle d S) :
    IsTCycleZ d (contract d S) := by
  refine ⟨contract_nonempty d hd S hS, ?_, contract_tz_mem d hd S hS, ?_⟩
  · intro h
    exact hS.2.1 ((mem_contract d S 0).mp h).1
  · intro x hx y hy
    obtain ⟨m, hm⟩ := hS.2.2.2 x ((mem_contract d S x).mp hx).1 y ((mem_contract d S y).mp hy).1
    exact reach_aux d hd S hS m x hx y hy hm

/-! Expansion of a `T_d`-cycle -/

/-- Expanding the odd steps: `S` together with its intermediates. -/
def expand (d : ℤ) (S : Finset ℤ) : Finset ℤ := S ∪ intermediates d S

theorem intermediates_congr (d : ℤ) (S S' : Finset ℤ)
    (h : S.filter (fun x => ¬ Even x) = S'.filter (fun x => ¬ Even x)) :
    intermediates d S = intermediates d S' := by
  unfold intermediates; rw [h]

theorem odd_filter_contract (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) :
    (contract d S).filter (fun x => ¬ Even x) = S.filter (fun x => ¬ Even x) := by
  ext x
  simp only [Finset.mem_filter, contract, Finset.mem_sdiff]
  constructor
  · rintro ⟨⟨h1, _⟩, h3⟩; exact ⟨h1, h3⟩
  · rintro ⟨h1, h3⟩
    exact ⟨⟨h1, fun h => h3 (inter_even d hd S x h)⟩, h3⟩

theorem odd_filter_expand (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) :
    (expand d S).filter (fun x => ¬ Even x) = S.filter (fun x => ¬ Even x) := by
  ext x
  simp only [Finset.mem_filter, expand, Finset.mem_union]
  constructor
  · rintro ⟨h1 | h1, h3⟩
    · exact ⟨h1, h3⟩
    · exact absurd (inter_even d hd S x h1) h3
  · rintro ⟨h1, h3⟩; exact ⟨Or.inl h1, h3⟩

theorem inter_expand (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) :
    intermediates d (expand d S) = intermediates d S :=
  intermediates_congr d _ _ (odd_filter_expand d hd S)

theorem inter_contract (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) :
    intermediates d (contract d S) = intermediates d S :=
  intermediates_congr d _ _ (odd_filter_contract d hd S)

theorem expand_contract (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsCCycle d S) :
    expand d (contract d S) = S := by
  unfold expand
  rw [inter_contract d hd S]
  exact Finset.sdiff_union_of_subset (inter_subset d S hS)

theorem tcycle_inj (d : ℤ) (S : Finset ℤ) (hS : IsTCycleZ d S) :
    ∀ x ∈ S, ∀ y ∈ S, tz d x = tz d y → x = y :=
  cycle_inj (tz d) S hS.2.2.1 hS.2.2.2

theorem not_mem_inter_of_mem (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsTCycleZ d S)
    (x : ℤ) (hx : x ∈ S) : x ∉ intermediates d S := by
  intro h
  have hxe := inter_even d hd S x h
  obtain ⟨y, hy, ho, rfl⟩ := (mem_inter d S x).mp h
  have h1 : tz d (3 * y + d) = tz d y := by rw [tz_even d _ hxe, tz_odd d y ho]
  exact ho (tcycle_inj d S hS _ hx y hy h1 ▸ hxe)

theorem contract_expand (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsTCycleZ d S) :
    contract d (expand d S) = S := by
  unfold contract
  rw [inter_expand d hd S]
  ext x
  simp only [Finset.mem_sdiff, expand, Finset.mem_union]
  constructor
  · rintro ⟨h1 | h1, h2⟩
    · exact h1
    · exact absurd h1 h2
  · intro h; exact ⟨Or.inl h, not_mem_inter_of_mem d hd S hS x h⟩

theorem tz_iter_mem (d : ℤ) (S : Finset ℤ) (hS : IsTCycleZ d S) (x : ℤ) (hx : x ∈ S) (i : ℕ) :
    (tz d)^[i] x ∈ S := by
  induction i with
  | zero => simpa using hx
  | succ i ih => rw [Function.iterate_succ_apply']; exact hS.2.2.1 _ ih

theorem reach_expand (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsTCycleZ d S)
    (x : ℤ) (hx : x ∈ S) (i : ℕ) : ∃ j : ℕ, (Cd d)^[j] x = (tz d)^[i] x := by
  induction i with
  | zero => exact ⟨0, rfl⟩
  | succ i ih =>
    obtain ⟨j, hj⟩ := ih
    have hz := tz_iter_mem d S hS x hx i
    by_cases hze : Even ((tz d)^[i] x)
    · refine ⟨j + 1, ?_⟩
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hj, Cd_eq_tz_even d _ hze]
    · refine ⟨j + 2, ?_⟩
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', Function.iterate_succ_apply',
        hj, Cd_Cd_odd d hd _ hze]

theorem expand_isCCycle (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsTCycleZ d S) :
    IsCCycle d (expand d S) := by
  have hI : ∀ w ∈ intermediates d S, ∃ y ∈ S, ¬ Even y ∧ w = 3 * y + d :=
    fun w hw => (mem_inter d S w).mp hw
  refine ⟨hS.1.mono Finset.subset_union_left, ?_, ?_, ?_⟩
  · intro h
    rcases Finset.mem_union.mp h with h | h
    · exact hS.2.1 h
    · obtain ⟨y, _, ho, h0⟩ := hI 0 h
      rw [Int.not_even_iff] at ho
      rcases hd with rfl | rfl <;> omega
  · intro x hx
    rcases Finset.mem_union.mp hx with hx | hx
    · by_cases hxe : Even x
      · rw [Cd_eq_tz_even d x hxe]
        exact Finset.mem_union_left _ (hS.2.2.1 x hx)
      · rw [Cd_odd d x hxe]
        exact Finset.mem_union_right _ ((mem_inter d S _).mpr ⟨x, hx, hxe, rfl⟩)
    · obtain ⟨y, hy, ho, rfl⟩ := hI x hx
      rw [Cd_even d _ (even_inter d hd y ho), ← tz_odd d y ho]
      exact Finset.mem_union_left _ (hS.2.2.1 y hy)
  · have toS : ∀ u ∈ expand d S, ∃ u' ∈ S, ∃ j : ℕ, (Cd d)^[j] u = u' := by
      intro u hu
      rcases Finset.mem_union.mp hu with hu | hu
      · exact ⟨u, hu, 0, rfl⟩
      · obtain ⟨y, hy, ho, rfl⟩ := hI u hu
        refine ⟨tz d y, hS.2.2.1 y hy, 1, ?_⟩
        rw [Function.iterate_one, Cd_even d _ (even_inter d hd y ho), tz_odd d y ho]
    have fromS : ∀ v ∈ expand d S, ∃ v' ∈ S, ∃ e : ℕ, (Cd d)^[e] v' = v := by
      intro v hv
      rcases Finset.mem_union.mp hv with hv | hv
      · exact ⟨v, hv, 0, rfl⟩
      · obtain ⟨y, hy, ho, rfl⟩ := hI v hv
        exact ⟨y, hy, 1, by rw [Function.iterate_one, Cd_odd d y ho]⟩
    intro u hu v hv
    obtain ⟨u', hu', j, hj⟩ := toS u hu
    obtain ⟨v', hv', e, he⟩ := fromS v hv
    obtain ⟨i, hi⟩ := hS.2.2.2 u' hu' v' hv'
    obtain ⟨j', hj'⟩ := reach_expand d hd S hS u' hu' i
    refine ⟨e + (j' + j), ?_⟩
    rw [Function.iterate_add_apply, Function.iterate_add_apply, hj, hj', hi, he]

/-! Counts, minima and the bijection -/

theorem card_inter (d : ℤ) (S : Finset ℤ) : (intermediates d S).card = oddCount S := by
  unfold intermediates oddCount
  exact Finset.card_image_of_injective _ (fun a b h => by simpa using h)

theorem contract_counts (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsCCycle d S) :
    S.card = (contract d S).card + oddCount (contract d S) ∧
      oddCount S = oddCount (contract d S) := by
  have h2 : oddCount S = oddCount (contract d S) := by
    unfold oddCount; rw [odd_filter_contract d hd S]
  refine ⟨?_, h2⟩
  have h1 := Finset.card_sdiff_add_card_eq_card (inter_subset d S hS)
  have h3 := card_inter d S
  rw [← h2]
  unfold contract
  omega

theorem min_pos (d : ℤ) (hd : d = 1 ∨ d = -1) (S : Finset ℤ) (hS : IsCCycle d S)
    (hpos : ∀ x ∈ S, 0 < x) (m : ℤ) :
    IsLeast (S : Set ℤ) m ↔ IsLeast ((contract d S : Finset ℤ) : Set ℤ) m := by
  constructor
  · rintro ⟨hm, hlb⟩
    have hmS : m ∈ S := hm
    refine ⟨?_, fun z hz => hlb ((mem_contract d S z).mp hz).1⟩
    rw [Finset.mem_coe, mem_contract]
    refine ⟨hmS, ?_⟩
    rintro ⟨y, hy, hyo, h⟩
    have h1 := hlb (Finset.mem_coe.mpr hy)
    have h2 := hpos y hy
    rcases hd with rfl | rfl <;> omega
  · rintro ⟨hm, hlb⟩
    have hm' := (mem_contract d S m).mp hm
    refine ⟨hm'.1, fun z hz => ?_⟩
    have hz : z ∈ S := hz
    by_cases hzc : z ∈ contract d S
    · exact hlb hzc
    · rw [mem_contract, not_and, not_not] at hzc
      obtain ⟨y, hy, hyo, h⟩ := hzc hz
      have hyc : y ∈ contract d S := by
        rw [mem_contract]
        refine ⟨hy, ?_⟩
        rintro ⟨y', _, _, h'⟩
        exact hyo (h' ▸ even_inter d hd y' ‹_›)
      have h1 := hlb hyc
      have h2 := hpos y hy
      rcases hd with rfl | rfl <;> omega

theorem part_vii_bij (d : ℤ) (hd : d = 1 ∨ d = -1) :
    Set.BijOn (contract d) {S | IsCCycle d S} {S | IsTCycle d S} := by
  refine ⟨?_, ?_, ?_⟩
  · intro S hS
    exact (isTCycle_iff d hd _).mpr (contract_isTCycleZ d hd S hS)
  · intro S1 h1 S2 h2 h
    have e1 := expand_contract d hd S1 h1
    have e2 := expand_contract d hd S2 h2
    rw [← e1, ← e2]
    rw [h]
  · intro S' hS'
    have hS'z := (isTCycle_iff d hd S').mp hS'
    exact ⟨expand d S', expand_isCCycle d hd S' hS'z, contract_expand d hd S' hS'z⟩

/-! The negative-minimum witness and the bridge -/

/-- The `-17` cycle of `C_1`, as an element set. -/
def witCycle : Finset ℤ :=
  {-17, -50, -25, -74, -37, -110, -55, -164, -82, -41, -122, -61, -182, -91, -272, -136, -68,
    -34}

theorem witCycle_isC : IsCCycle 1 witCycle := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, ?_⟩
  have h1 : ∀ x ∈ witCycle, ∃ i ∈ Finset.range 18, (Cd 1)^[i] x = -17 := by decide +kernel
  have h2 : ∀ y ∈ witCycle, ∃ i ∈ Finset.range 18, (Cd 1)^[i] (-17) = y := by decide +kernel
  intro x hx y hy
  obtain ⟨i, -, hi⟩ := h1 x hx
  obtain ⟨j, -, hj⟩ := h2 y hy
  exact ⟨j + i, by rw [Function.iterate_add_apply, hi, hj]⟩

theorem witCycle_contract :
    contract 1 witCycle = {-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34} := by
  decide +kernel

theorem part_vii_witness : ∃ S : Finset ℤ, IsCCycle 1 S ∧ (∀ x ∈ S, x < 0) ∧
    ∃ m m' : ℤ, IsLeast (S : Set ℤ) m ∧ IsLeast ((contract 1 S : Finset ℤ) : Set ℤ) m' ∧
      m ≠ m' := by
  refine ⟨witCycle, witCycle_isC, by decide +kernel, -272, -136, ?_, ?_, by norm_num⟩
  · refine ⟨by decide +kernel, fun y hy => ?_⟩
    exact (by decide +kernel : ∀ y ∈ witCycle, (-272 : ℤ) ≤ y) y (Finset.mem_coe.mp hy)
  · rw [witCycle_contract]
    refine ⟨by decide +kernel, fun y hy => ?_⟩
    exact (by decide +kernel :
      ∀ y ∈ ({-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34} : Finset ℤ),
        (-136 : ℤ) ≤ y) y (Finset.mem_coe.mp hy)

theorem part_vii : bridge := by
  refine ⟨fun d hd => ⟨part_vii_bij d hd, fun S hS => contract_counts d hd S hS,
    fun S hS hpos m => min_pos d hd S hS hpos m⟩, part_vii_witness⟩

theorem claim : statement :=
  ⟨part_i, part_ii, part_iii, part_iv, part_v, part_vi, part_vii⟩

end Collatz.L6
