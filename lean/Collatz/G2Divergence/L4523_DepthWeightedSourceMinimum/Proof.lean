/-
Collatz/G2Divergence/L4523_DepthWeightedSourceMinimum/Proof.lean -- proof of
claim L4523.

Wiki claim: wiki/theory/g2_divergence/L4523_depth_weighted_source_minimum (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Height: `J_p(n) 2^{(p-1) d(n)} = (n+1)^p` (`J_mul`) gives `n + 1 ≤ J_p(n)`
  and `J_p(n) ≤ (n+1)^p`, hence finite sublevel sets.
* Shifts: the orbit, depth, score, envelope, pd times, H2 and
  divergence of `T^h x` are the `h`-shifts of those of `x`
  (`depth_iter`, `envelope_iter`, `isH2_iter`, `isSource_iter`), so the
  set of sources is closed under `T` and its positive predecessors.
* Minimizer: a maximizing time `h` of the envelope at `n` gives a pd
  iterate `x = T^h n`; the growth bound `2^h (x+1) ≤ 3^h (n+1)` with
  `3^{3p} < 2^{5p-2}` makes `J_p(x) < J_p(n)` unless `D(n) = 3 d(n)`
  (`DD_eq_of_minimizer`). An even `n` has `J_p(T n) < J_p(n)`, an
  `n ≡ 1 (4)` with `n > 1` reaches a smaller odd `y` with `d(y) ≥ 1 = d(n)`,
  `1` is not divergent, and for `n ≡ 2 (3)` the predecessor
  `(2n-1)/3` has `J_p = (2/3^p) J_p(n)`.
* Extraction: the bank `{m | J_p(m) < J_p(n)}` is finite, so one `m`
  recurs along infinitely many `j`; its orbit is unbounded, hence
  divergent (a bounded-infinitely-often orbit is eventually periodic),
  the times `r_j ≤ s_j` tend to infinity along the recurrences, and
  `D(T^{s_j} m) = envelope m s_j ≤ W` there, so L4506
  (`isH2_of_frequently_envelope_le`) makes `m` an H2 source.
-/
import Collatz.G2Divergence.L4523_DepthWeightedSourceMinimum.Statement
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Proof

namespace Collatz.L4523

open Filter
open Collatz.L4506 (depth score envelope IsPd IsH2)

/-! The height -/

theorem two_pow_dd_mul_uu (n : ℕ) : 2 ^ dd n * uu n = n + 1 :=
  Nat.mul_div_cancel' pow_padicValNat_dvd

theorem uu_pos (n : ℕ) : 0 < uu n := by
  rcases Nat.eq_zero_or_pos (uu n) with h | h
  · have := two_pow_dd_mul_uu n
    rw [h] at this
    omega
  · exact h

theorem J_mul {p : ℕ} (hp : 1 ≤ p) (n : ℕ) : J p n * 2 ^ ((p - 1) * dd n) = (n + 1) ^ p := by
  obtain ⟨q, rfl⟩ : ∃ q, p = q + 1 := ⟨p - 1, by omega⟩
  have h := two_pow_dd_mul_uu n
  simp only [J, Nat.add_sub_cancel]
  calc 2 ^ dd n * uu n ^ (q + 1) * 2 ^ (q * dd n)
      = (2 ^ dd n * uu n) ^ (q + 1) := by
        rw [mul_pow, ← pow_mul]
        ring
    _ = (n + 1) ^ (q + 1) := by rw [h]

theorem J_le {p : ℕ} (hp : 1 ≤ p) (n : ℕ) : J p n ≤ (n + 1) ^ p := by
  rw [← J_mul hp n]
  exact Nat.le_mul_of_pos_right _ (by positivity)

theorem succ_le_J {p : ℕ} (hp : 1 ≤ p) (n : ℕ) : n + 1 ≤ J p n := by
  have h := two_pow_dd_mul_uu n
  have hu := uu_pos n
  calc n + 1 = 2 ^ dd n * uu n := h.symm
    _ ≤ 2 ^ dd n * uu n ^ p :=
        Nat.mul_le_mul_left _ (Nat.le_self_pow (by omega) _)

theorem J_pos {p : ℕ} (hp : 1 ≤ p) (n : ℕ) : 0 < J p n :=
  lt_of_lt_of_le (Nat.succ_pos n) (succ_le_J hp n)

theorem sublevel_finite {p : ℕ} (hp : 1 ≤ p) (c : ℕ) : {n : ℕ | 0 < n ∧ J p n ≤ c}.Finite := by
  refine (Finset.range c).finite_toSet.subset ?_
  rintro n ⟨-, hn⟩
  have := succ_le_J hp n
  simp only [Finset.coe_range, Set.mem_Iio]
  omega

/-! Shifts of the orbit -/

theorem collatzT_pos {n : ℕ} (h : 0 < n) : 0 < collatzT n := by
  rcases Nat.mod_two_eq_zero_or_one n with h2 | h2
  · rw [collatzT_of_even h2]; omega
  · rw [collatzT_of_odd h2]; omega

theorem iterate_pos {n : ℕ} (h : 0 < n) (k : ℕ) : 0 < collatzT^[k] n := by
  induction k with
  | zero => exact h
  | succ k ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

theorem depth_iter (x h k : ℕ) : depth (collatzT^[h] x) k = depth x (k + h) := by
  simp only [depth, ← Function.iterate_add_apply]

theorem score_iter (x h k s : ℕ) : score (collatzT^[h] x) k s = score x (k + h) s := by
  simp only [score, depth_iter]
  rw [show k + s + h = k + h + s by omega]

theorem envelope_iter (x h k : ℕ) : envelope (collatzT^[h] x) k = envelope x (k + h) := by
  have : score (collatzT^[h] x) k = score x (k + h) := funext (score_iter x h k)
  simp only [envelope, this]

theorem isPd_iter (x h k : ℕ) : IsPd (collatzT^[h] x) k ↔ IsPd x (k + h) := by
  simp only [IsPd, score_iter, depth_iter]

theorem isH2_iter (x h : ℕ) : IsH2 (collatzT^[h] x) ↔ IsH2 x := by
  constructor
  · rintro ⟨B, hB⟩
    refine ⟨B, fun N => ?_⟩
    obtain ⟨k, hk, hpd, hd⟩ := hB N
    rw [isPd_iter] at hpd
    rw [depth_iter] at hd
    exact ⟨k + h, by omega, hpd, hd⟩
  · rintro ⟨B, hB⟩
    refine ⟨B, fun N => ?_⟩
    obtain ⟨k, hk, hpd, hd⟩ := hB (N + h)
    refine ⟨k - h, by omega, ?_, ?_⟩
    · rw [isPd_iter, Nat.sub_add_cancel (by omega)]
      exact hpd
    · rw [depth_iter, Nat.sub_add_cancel (by omega)]
      exact hd

theorem isDivergent_iter (x h : ℕ) : IsDivergent (collatzT^[h] x) ↔ IsDivergent x := by
  have h1 : (fun k => collatzT^[k] (collatzT^[h] x)) = fun k => collatzT^[k + h] x :=
    funext fun k => (Function.iterate_add_apply collatzT k h x).symm
  simp only [IsDivergent, h1]
  exact tendsto_add_atTop_iff_nat (f := fun k => collatzT^[k] x) h

theorem isSource_iter {x : ℕ} (hx : 0 < x) (h : ℕ) : IsSource (collatzT^[h] x) ↔ IsSource x := by
  simp only [IsSource, isH2_iter, isDivergent_iter]
  exact and_congr_left' ⟨fun _ => hx, fun _ => iterate_pos hx h⟩

theorem isSource_T {x : ℕ} (hx : 0 < x) : IsSource (collatzT x) ↔ IsSource x := by
  simpa using isSource_iter hx 1

/-! The growth comparison -/

theorem three_pow_lt {q : ℕ} (hq : 8 ≤ q) : 3 ^ (3 * q + 3) < 2 ^ (5 * q + 3) := by
  induction q, hq using Nat.le_induction with
  | base => norm_num
  | succ q hq ih =>
    have h1 : 3 ^ (3 * (q + 1) + 3) = 27 * 3 ^ (3 * q + 3) := by ring
    have h2 : 2 ^ (5 * (q + 1) + 3) = 32 * 2 ^ (5 * q + 3) := by ring
    omega

/-- If `2^h (x+1) ≤ 3^h (n+1)` and the depth of `x` exceeds that of `n`
by more than `2h/3`, then `J_p(x) < J_p(n)` (`p = q + 1 ≥ 9`). -/
theorem J_lt_of {q n x h : ℕ} (hq : 8 ≤ q) (hg : 2 ^ h * (x + 1) ≤ 3 ^ h * (n + 1))
    (hd : 3 * dd n + 2 * h + 1 ≤ 3 * dd x) : J (q + 1) x < J (q + 1) n := by
  by_contra hcon
  rw [not_lt] at hcon
  have hp : 1 ≤ q + 1 := by omega
  have hx := J_mul hp x
  have hn := J_mul hp n
  simp only [Nat.add_sub_cancel] at hx hn
  set a := dd n with ha
  set b := dd x with hb
  set X := x + 1 with hX
  set N := n + 1 with hN
  -- the cubed growth bound
  have h1 : (2 ^ h * X) ^ (3 * (q + 1)) ≤ (3 ^ h * N) ^ (3 * (q + 1)) :=
    Nat.pow_le_pow_left hg _
  have h2 : (3 ^ (3 * q + 3)) ^ h ≤ (2 ^ (5 * q + 3)) ^ h :=
    Nat.pow_le_pow_left (three_pow_lt hq).le h
  have h3 : 2 ^ (3 * (q + 1) * h) * X ^ (3 * (q + 1)) ≤
      2 ^ (3 * (q + 1) * h) * (2 ^ (2 * q * h) * N ^ (3 * (q + 1))) := by
    calc 2 ^ (3 * (q + 1) * h) * X ^ (3 * (q + 1))
        = (2 ^ h * X) ^ (3 * (q + 1)) := by
          rw [mul_pow, ← pow_mul, show h * (3 * (q + 1)) = 3 * (q + 1) * h by ring]
      _ ≤ (3 ^ h * N) ^ (3 * (q + 1)) := h1
      _ = (3 ^ (3 * q + 3)) ^ h * N ^ (3 * (q + 1)) := by
          rw [mul_pow, ← pow_mul, ← pow_mul, show h * (3 * (q + 1)) = (3 * q + 3) * h by ring]
      _ ≤ (2 ^ (5 * q + 3)) ^ h * N ^ (3 * (q + 1)) := Nat.mul_le_mul_right _ h2
      _ = 2 ^ (3 * (q + 1) * h) * (2 ^ (2 * q * h) * N ^ (3 * (q + 1))) := by
          rw [← pow_mul, ← mul_assoc, ← pow_add,
            show 3 * (q + 1) * h + 2 * q * h = (5 * q + 3) * h by ring]
  have h4 : X ^ (3 * (q + 1)) ≤ 2 ^ (2 * q * h) * N ^ (3 * (q + 1)) :=
    Nat.le_of_mul_le_mul_left h3 (by positivity)
  have h5 : 2 ^ (2 * q * h + 3 * q * a) < 2 ^ (3 * q * b) :=
    Nat.pow_lt_pow_right (by norm_num) (by nlinarith)
  -- A < B
  have h6 : (X ^ (q + 1) * 2 ^ (q * a)) ^ 3 < (N ^ (q + 1) * 2 ^ (q * b)) ^ 3 := by
    calc (X ^ (q + 1) * 2 ^ (q * a)) ^ 3
        = X ^ (3 * (q + 1)) * 2 ^ (3 * q * a) := by ring
      _ ≤ (2 ^ (2 * q * h) * N ^ (3 * (q + 1))) * 2 ^ (3 * q * a) :=
          Nat.mul_le_mul_right _ h4
      _ = N ^ (3 * (q + 1)) * 2 ^ (2 * q * h + 3 * q * a) := by ring
      _ < N ^ (3 * (q + 1)) * 2 ^ (3 * q * b) :=
          Nat.mul_lt_mul_of_pos_left h5 (by positivity)
      _ = (N ^ (q + 1) * 2 ^ (q * b)) ^ 3 := by ring
  have h7 : N ^ (q + 1) * 2 ^ (q * b) ≤ X ^ (q + 1) * 2 ^ (q * a) := by
    rw [← hx, ← hn]
    calc J (q + 1) n * 2 ^ (q * a) * 2 ^ (q * b)
        ≤ J (q + 1) x * 2 ^ (q * a) * 2 ^ (q * b) :=
          Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hcon)
      _ = J (q + 1) x * 2 ^ (q * b) * 2 ^ (q * a) := by ring
  have h8 := Nat.pow_le_pow_left h7 3
  omega

/-! The minimizer is pd -/

theorem depth_zero (n : ℕ) : depth n 0 = dd n := rfl

theorem dd_iter (n h : ℕ) : dd (collatzT^[h] n) = depth n h := by
  rw [← depth_zero, depth_iter, Nat.zero_add]

theorem not_lt_of_minimizer {p n y : ℕ} (hmin : IsMinimizer p n) (hy : IsSource y) :
    ¬ J p y < J p n :=
  not_lt.2 (hmin.2 y hy)

theorem DD_eq_of_minimizer {q n : ℕ} (hq : 8 ≤ q) (hmin : IsMinimizer (q + 1) n) :
    DD n = 3 * (dd n : ℤ) := by
  obtain ⟨h, hh⟩ := Collatz.L4506.exists_score_eq n 0
  have h0 : 3 * (dd n : ℤ) ≤ DD n := by
    have := Collatz.L4506.three_depth_le_envelope n 0
    rwa [depth_zero] at this
  by_contra hne
  have hlt : 3 * (dd n : ℤ) < DD n := lt_of_le_of_ne h0 (Ne.symm hne)
  have hx : IsSource (collatzT^[h] n) := (isSource_iter hmin.1.1 h).2 hmin.1
  refine not_lt_of_minimizer hmin hx (J_lt_of (h := h) hq ?_ ?_)
  · simpa using Collatz.L4506.orbit_growth n 0 h
  · have h1 : DD n = 3 * (depth n (0 + h) : ℤ) - 2 * h := by
      show envelope n 0 = _
      rw [← hh]; simp [score]
    rw [dd_iter]
    simp only [Nat.zero_add] at h1
    omega

theorem odd_of_minimizer {p n : ℕ} (hp : 1 ≤ p) (hmin : IsMinimizer p n) : n % 2 = 1 := by
  by_contra hodd
  have heven : n % 2 = 0 := by omega
  have hn : 0 < n := hmin.1.1
  have hd : dd n = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    omega
  have hJn : J p n = (n + 1) ^ p := by
    have := J_mul hp n
    rw [hd] at this
    simpa using this
  refine not_lt_of_minimizer hmin ((isSource_T hn).2 hmin.1) ?_
  rw [hJn]
  refine lt_of_le_of_lt (J_le hp _) (Nat.pow_lt_pow_left ?_ (by omega))
  rw [collatzT_of_even heven]
  omega

theorem iterate_two_pow_mul (w k : ℕ) : collatzT^[k] (2 ^ k * w) = w := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply, pow_succ]
    have : collatzT (2 ^ k * 2 * w) = 2 ^ k * w := by
      rw [show 2 ^ k * 2 * w = 2 * (2 ^ k * w) by ring, collatzT_of_even (by omega)]
      omega
    rw [this, ih]

theorem iterate_two_one (k : ℕ) : collatzT^[2 * k] 1 = 1 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [show 2 * (k + 1) = 2 * k + 2 by ring, Function.iterate_add_apply]
    simpa [collatzT] using ih

theorem not_isDivergent_one : ¬ IsDivergent 1 := by
  intro h
  obtain ⟨K, hK⟩ := Filter.eventually_atTop.1 (tendsto_atTop.1 h 2)
  have := hK (2 * K) (by omega)
  rw [iterate_two_one] at this
  omega

theorem not_one_mod_four {p n : ℕ} (hp : 1 ≤ p) (hmin : IsMinimizer p n) : n % 4 ≠ 1 := by
  intro h4
  obtain ⟨q, rfl⟩ : ∃ q, p = q + 1 := ⟨p - 1, by omega⟩
  obtain ⟨a, ha⟩ : ∃ a, n = 4 * a + 1 := ⟨n / 4, by omega⟩
  have hn : 0 < n := hmin.1.1
  have ha1 : 1 ≤ a := by
    by_contra h0
    have : n = 1 := by omega
    exact not_isDivergent_one (this ▸ hmin.1.2.1)
  have hT1 : collatzT n = 6 * a + 2 := by
    rw [collatzT_of_odd (by omega)]
    omega
  have hT2 : collatzT^[2] n = 3 * a + 1 := by
    show collatzT (collatzT n) = _
    rw [hT1, collatzT_of_even (by omega)]
    omega
  obtain ⟨k, w, hw, hkw⟩ := Nat.exists_eq_two_pow_mul_odd (n := 3 * a + 1) (by omega)
  have hy : collatzT^[k + 2] n = w := by
    rw [Function.iterate_add_apply, hT2, hkw, iterate_two_pow_mul]
  have hwodd : w % 2 = 1 := Nat.odd_iff.1 hw
  have hwle : w ≤ 3 * a + 1 := by
    rw [hkw]
    exact Nat.le_mul_of_pos_left _ (by positivity)
  have hdn : dd n = 1 := by
    have : n + 1 = 2 * (2 * a + 1) := by omega
    simp only [dd]
    rw [this, padicValNat.mul (by norm_num) (by omega), padicValNat.self (by norm_num),
      padicValNat.eq_zero_of_not_dvd (by omega)]
  have hdy : 1 ≤ dd w := by
    apply one_le_padicValNat_of_dvd (by omega)
    omega
  have hsrc : IsSource w := hy ▸ (isSource_iter hn (k + 2)).2 hmin.1
  refine not_lt_of_minimizer hmin hsrc ?_
  have h1 := J_mul (Nat.succ_pos q) w
  have h2 := J_mul (Nat.succ_pos q) n
  simp only [hdn, Nat.mul_one] at h1 h2
  have h3 : 2 ^ q ≤ 2 ^ (q * dd w) :=
    Nat.pow_le_pow_right (by norm_num) (Nat.le_mul_of_pos_right _ hdy)
  have h4 : (w + 1) ^ (q + 1) < (n + 1) ^ (q + 1) :=
    Nat.pow_lt_pow_left (by omega) (by omega)
  have h5 : J (q + 1) w * 2 ^ q < J (q + 1) n * 2 ^ q := by
    calc J (q + 1) w * 2 ^ q ≤ J (q + 1) w * 2 ^ (q * dd w) := Nat.mul_le_mul_left _ h3
      _ = (w + 1) ^ (q + 1) := h1
      _ < (n + 1) ^ (q + 1) := h4
      _ = J (q + 1) n * 2 ^ q := h2.symm
  exact Nat.lt_of_mul_lt_mul_right h5

theorem not_two_mod_three {p n : ℕ} (hp : 1 ≤ p) (hmin : IsMinimizer p n) : n % 3 ≠ 2 := by
  intro h3
  obtain ⟨q, rfl⟩ : ∃ q, p = q + 1 := ⟨p - 1, by omega⟩
  obtain ⟨t, ht⟩ : ∃ t, n = 3 * t + 2 := ⟨n / 3, by omega⟩
  have hTm : collatzT (2 * t + 1) = n := by
    rw [collatzT_of_odd (by omega)]
    omega
  have hsrc : IsSource (2 * t + 1) := (isSource_T (by omega)).1 (hTm ▸ hmin.1)
  refine not_lt_of_minimizer hmin hsrc ?_
  have hn1 : n + 1 = 3 * (t + 1) := by omega
  have hm1 : 2 * t + 1 + 1 = 2 * (t + 1) := by omega
  have hdn : dd n = padicValNat 2 (t + 1) := by
    simp only [dd]
    rw [hn1, padicValNat.mul (by norm_num) (by omega),
      padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 2 ∣ 3), Nat.zero_add]
  have hdm : dd (2 * t + 1) = padicValNat 2 (t + 1) + 1 := by
    simp only [dd]
    rw [hm1, padicValNat.mul (by norm_num) (by omega), padicValNat.self (by norm_num),
      Nat.add_comm]
  have h1 : J (q + 1) (2 * t + 1) * 2 ^ (q * dd (2 * t + 1)) = (2 * t + 1 + 1) ^ (q + 1) :=
    J_mul (Nat.succ_pos q) _
  have h2 : J (q + 1) n * 2 ^ (q * dd n) = (n + 1) ^ (q + 1) := J_mul (Nat.succ_pos q) _
  rw [hdm, hm1] at h1
  rw [hdn, hn1] at h2
  set e := padicValNat 2 (t + 1)
  have hV : 0 < (t + 1) ^ (q + 1) := by positivity
  have h3' : J (q + 1) (2 * t + 1) * 2 ^ (q * e) = 2 * (t + 1) ^ (q + 1) := by
    have : J (q + 1) (2 * t + 1) * 2 ^ (q * e) * 2 ^ q = 2 * (t + 1) ^ (q + 1) * 2 ^ q := by
      calc J (q + 1) (2 * t + 1) * 2 ^ (q * e) * 2 ^ q
          = J (q + 1) (2 * t + 1) * 2 ^ (q * (e + 1)) := by ring
        _ = 2 ^ (q + 1) * (t + 1) ^ (q + 1) := by rw [h1, mul_pow]
        _ = 2 * (t + 1) ^ (q + 1) * 2 ^ q := by ring
    exact Nat.eq_of_mul_eq_mul_right (by positivity) this
  have h4' : J (q + 1) n * 2 ^ (q * e) = 3 ^ (q + 1) * (t + 1) ^ (q + 1) := by
    rw [h2, mul_pow]
  have h5 : 2 < 3 ^ (q + 1) :=
    lt_of_lt_of_le (by norm_num) (Nat.pow_le_pow_right (by norm_num : 0 < 3) (by omega : 1 ≤ q + 1))
  have h6 : J (q + 1) (2 * t + 1) * 2 ^ (q * e) < J (q + 1) n * 2 ^ (q * e) := by
    rw [h3', h4']
    exact Nat.mul_lt_mul_of_pos_right h5 hV
  exact Nat.lt_of_mul_lt_mul_right h6

theorem minimizerPart_proof : minimizerPart := by
  intro p hp n hmin
  obtain ⟨q, rfl⟩ : ∃ q, p = q + 1 := ⟨p - 1, by omega⟩
  have h1 := not_one_mod_four (by omega) hmin
  have h2 := not_two_mod_three (p := q + 1) (by omega) hmin
  have h3 := odd_of_minimizer (p := q + 1) (by omega) hmin
  exact ⟨by omega, h2, DD_eq_of_minimizer (by omega) hmin⟩

/-! An unbounded orbit diverges -/

/-- An orbit that visits a fixed finite interval infinitely often is
eventually periodic, hence bounded. -/
theorem isDivergent_of_unbounded {m : ℕ} (h : ∀ M : ℕ, ∃ k : ℕ, M ≤ collatzT^[k] m) :
    IsDivergent m := by
  by_contra hnd
  rw [IsDivergent, tendsto_atTop] at hnd
  push Not at hnd
  obtain ⟨M, hM⟩ := hnd
  have hfreq : ∃ᶠ k in atTop, collatzT^[k] m < M := by
    simpa [Filter.Frequently, not_le] using hM
  have hinf : {k : ℕ | collatzT^[k] m < M}.Infinite :=
    Nat.frequently_atTop_iff_infinite.1 hfreq
  obtain ⟨k₁, hk₁, k₂, hk₂, hne, heq⟩ := hinf.exists_ne_map_eq_of_mapsTo
    (f := fun k => collatzT^[k] m) (t := Set.Iio M) (fun k hk => hk) (Set.finite_Iio M)
  -- order the two visits
  obtain ⟨a, b, hab, hfab⟩ : ∃ a b : ℕ, a < b ∧ collatzT^[a] m = collatzT^[b] m := by
    rcases lt_or_gt_of_ne hne with h' | h'
    · exact ⟨k₁, k₂, h', heq⟩
    · exact ⟨k₂, k₁, h', heq.symm⟩
  have hper : Function.IsPeriodicPt collatzT (b - a) (collatzT^[a] m) := by
    show collatzT^[b - a] (collatzT^[a] m) = collatzT^[a] m
    rw [← Function.iterate_add_apply, Nat.sub_add_cancel hab.le, hfab]
  set L := (Finset.range (b - a + a)).sup (fun k => collatzT^[k] m) with hL
  obtain ⟨k, hk⟩ := h (L + 1)
  have hbd : ∀ k : ℕ, collatzT^[k] m ≤ L := by
    intro k
    by_cases hk : k < b - a + a
    · exact Finset.le_sup (f := fun k => collatzT^[k] m) (Finset.mem_range.2 hk)
    · have hka : a ≤ k := by omega
      have h1 : collatzT^[k] m = collatzT^[(k - a) % (b - a) + a] m := by
        have := hper.iterate_mod_apply (k - a)
        rw [show k = (k - a) + a by omega, Function.iterate_add_apply, ← this,
          ← Function.iterate_add_apply]
        simp [Nat.sub_add_cancel hka]
      rw [h1]
      exact Finset.le_sup (f := fun k => collatzT^[k] m)
        (Finset.mem_range.2 (by have := Nat.mod_lt (k - a) (Nat.sub_pos_of_lt hab); omega))
  have := hbd k
  omega

/-! The finite bank consumer -/

theorem consumerPart_proof : consumerPart := by
  intro p hp n hn m r s W hdata
  obtain ⟨hm, hJ, hrs, hr, hD⟩ := hdata
  have hp1 : 1 ≤ p := by omega
  have hfin := sublevel_finite hp1 (J p n)
  -- one bank member recurs along infinitely many `j`
  let f : ℕ → ↥{x : ℕ | 0 < x ∧ J p x ≤ J p n} :=
    fun j => ⟨m j, hm j, (hJ j).le⟩
  have : Finite ↥{x : ℕ | 0 < x ∧ J p x ≤ J p n} := hfin.to_subtype
  obtain ⟨y, hy⟩ := Finite.exists_infinite_fiber f
  have hA : {j : ℕ | m j = y.1}.Infinite := by
    have := Set.infinite_coe_iff.1 hy
    refine this.mono ?_
    intro j hj
    exact congrArg Subtype.val (show f j = y from hj)
  set m₀ := y.1 with hm₀
  have hm₀pos : 0 < m₀ := y.2.1
  -- along the recurrences the orbit values are arbitrarily large
  have hbig : ∀ M : ℕ, ∃ j, m j = m₀ ∧ M ≤ collatzT^[r j] m₀ := by
    intro M
    obtain ⟨J₀, hJ₀⟩ := Filter.eventually_atTop.1 (tendsto_atTop.1 hr M)
    obtain ⟨j, hj, hjJ⟩ := hA.exists_gt J₀
    refine ⟨j, hj, ?_⟩
    have := hJ₀ j hjJ.le
    rwa [hj] at this
  have hdiv : IsDivergent m₀ := by
    apply isDivergent_of_unbounded
    intro M
    obtain ⟨j, -, hj⟩ := hbig M
    exact ⟨r j, hj⟩
  -- the times `r j`, hence `s j`, are arbitrarily large
  have hlate : ∀ N : ℕ, ∃ j, m j = m₀ ∧ N < s j := by
    intro N
    obtain ⟨j, hj, hjM⟩ := hbig ((Finset.range (N + 1)).sup (fun k => collatzT^[k] m₀) + 1)
    refine ⟨j, hj, ?_⟩
    by_contra hcon
    have hrj : r j < N + 1 := by have := hrs j; omega
    have := Finset.le_sup (f := fun k => collatzT^[k] m₀) (Finset.mem_range.2 hrj)
    omega
  have hH2 : IsH2 m₀ := by
    refine Collatz.L4506.isH2_of_frequently_envelope_le ⟨W, fun N => ?_⟩
    obtain ⟨j, hj, hjN⟩ := hlate N
    refine ⟨s j, hjN.le, ?_⟩
    have h1 := hD j
    rw [hj] at h1
    have h2 : DD (collatzT^[s j] m₀) = envelope m₀ (s j) := by
      show envelope (collatzT^[s j] m₀) 0 = _
      rw [envelope_iter, Nat.zero_add]
    rwa [h2] at h1
  obtain ⟨j₀, hj₀⟩ := hA.nonempty
  exact ⟨j₀, by rw [show m j₀ = m₀ from hj₀]; exact ⟨hm₀pos, hdiv, hH2⟩,
    hJ j₀⟩

theorem claim : statement := by
  refine ⟨fun p hp => ⟨fun n _ => J_pos (by omega) n, sublevel_finite (by omega)⟩,
    minimizerPart_proof, consumerPart_proof, ?_⟩
  intro p hp n hmin m r s W hdata
  obtain ⟨j, hj, hJ⟩ := consumerPart_proof p hp n hmin.1.1 m r s W hdata
  exact not_lt_of_minimizer hmin hj hJ

end Collatz.L4523
