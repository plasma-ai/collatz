/-
Collatz/SpinePotential/L112_GermChannelLockin/Proof.lean -- proof of
claim L112.

Wiki claim: wiki/theory/spine_potential/L112_germ_channel_lockin (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Valuation arithmetic on the rationals with odd denominator (`Z2`,
  `U2`): the ultrametric sum rule, the tie rule (equal valuations give
  a sum of valuation one higher or a vanishing sum), and the block
  lemma `syrQ_step` (one Syracuse block at an odd unit is an odd unit
  with an exact power-of-2 division); a germ's whole orbit consists of
  odd units (`germ_orbit_U2`), a periodic orbit cannot pass `-1/3`.
* Difference transport and exact divergence along two block sequences
  of odd units (`SeqData.step_agree`, `.diverge_at`, `.agree_prefix`,
  `.first_div`): the difference transports as `2^v (x' - c') = 3 (x - c)`
  while the blocks agree, and diverges at valuation `min (A, B)`.
* (i) from `first_div` and `agree_prefix` (`lock_residual`,
  `exists_firstDiv`, `lockIn_proof`); (ii) from the ultrametric and tie
  rules at an in-lock point (`height_core`, `heightCap_proof`).
* The germ system by explicit block witnesses (`step_m*`): germs,
  channels, flow-closure, the height spectrum on the 90 ordered pairs
  and the nontrivial slots.
* (iii) the composite word is realized by Lemma V (V1) of L93
  (`L93.claim`); its letters are read off the realization
  (`compositeWord_realizes`), `first_div` gives the exact depths at both
  germ points (`boundarySharpness_proof`); the fixed point overshoots by
  (i) (`fixedPointOvershoot_proof`).
* (iv) episode-local charge accounting by (i) (`episode_charge`),
  disjoint sums (`sum_consumed_le`), the prefix cap by induction on
  `2^{e} x_K <= 4^K n_0` (`cap_aux`), the window form by the orbit
  shift (`halvBetween_eq`), and the window counterexample on the orbit
  of 27 by explicit block witnesses (`o1` ... `o41`).
-/
import Collatz.SpinePotential.L112_GermChannelLockin.Statement
import Collatz.SpinePotential.L93_EntrySequenceRealizer.Proof
import Mathlib.Tactic.Linarith

namespace Collatz.L112

/-! ### 2-adic integers and units among the rationals -/

/-- A rational with odd denominator (a 2-adic integer). -/
def Z2 (q : ℚ) : Prop := ∃ a b : ℤ, Odd b ∧ q = a / b

/-- A rational with odd numerator and odd denominator (an odd 2-adic unit). -/
def U2 (q : ℚ) : Prop := ∃ a b : ℤ, Odd a ∧ Odd b ∧ q = a / b

theorem odd_int_ne_zero {a : ℤ} (h : Odd a) : a ≠ 0 := by
  rintro rfl; simp at h

theorem odd_int_cast_ne_zero {a : ℤ} (h : Odd a) : (a : ℚ) ≠ 0 :=
  Int.cast_ne_zero.2 (odd_int_ne_zero h)

theorem Z2_int (z : ℤ) : Z2 z := ⟨z, 1, odd_one, by simp⟩

theorem Z2_of_U2 {q : ℚ} (h : U2 q) : Z2 q := by
  obtain ⟨a, b, _, hb, h⟩ := h; exact ⟨a, b, hb, h⟩

theorem U2_int {z : ℤ} (h : Odd z) : U2 z := ⟨z, 1, h, odd_one, by simp⟩

theorem Z2_add {x y : ℚ} (hx : Z2 x) (hy : Z2 y) : Z2 (x + y) := by
  obtain ⟨a, b, hb, rfl⟩ := hx
  obtain ⟨a', b', hb', rfl⟩ := hy
  refine ⟨a * b' + a' * b, b * b', hb.mul hb', ?_⟩
  have h1 : (b : ℚ) ≠ 0 := odd_int_cast_ne_zero hb
  have h2 : (b' : ℚ) ≠ 0 := odd_int_cast_ne_zero hb'
  push_cast; field_simp

theorem Z2_neg {x : ℚ} (hx : Z2 x) : Z2 (-x) := by
  obtain ⟨a, b, hb, rfl⟩ := hx
  exact ⟨-a, b, hb, by push_cast; ring⟩

theorem Z2_sub {x y : ℚ} (hx : Z2 x) (hy : Z2 y) : Z2 (x - y) := by
  rw [sub_eq_add_neg]; exact Z2_add hx (Z2_neg hy)

theorem pv_odd_int {b : ℤ} (hb : Odd b) : padicValRat 2 (b : ℚ) = 0 := by
  rw [padicValRat.of_int]
  have : ¬ ((2 : ℕ) : ℤ) ∣ b := by
    rintro ⟨k, rfl⟩; simp at hb
    exact absurd hb (by simp [Int.not_odd_iff_even])
  simp [padicValInt.eq_zero_of_not_dvd this]

theorem pv_U2 {q : ℚ} (h : U2 q) : q ≠ 0 ∧ padicValRat 2 q = 0 := by
  obtain ⟨a, b, ha, hb, rfl⟩ := h
  have h1 := odd_int_cast_ne_zero ha
  have h2 := odd_int_cast_ne_zero hb
  refine ⟨div_ne_zero h1 h2, ?_⟩
  rw [padicValRat.div h1 h2, pv_odd_int ha, pv_odd_int hb]; simp

theorem pv_nonneg_Z2 {q : ℚ} (h : Z2 q) (h0 : q ≠ 0) : 0 ≤ padicValRat 2 q := by
  obtain ⟨a, b, hb, rfl⟩ := h
  have h2 := odd_int_cast_ne_zero hb
  have h1 : (a : ℚ) ≠ 0 := fun h => h0 (by simp [h])
  rw [padicValRat.div h1 h2, pv_odd_int hb, padicValRat.of_int]; simp

theorem pv_two_pow_mul (v : ℕ) {y : ℚ} (hy : y ≠ 0) :
    padicValRat 2 (2 ^ v * y) = v + padicValRat 2 y := by
  have h2 : padicValRat 2 (2 : ℚ) = 1 := by simpa using padicValRat.self (p := 2) (by norm_num)
  rw [padicValRat.mul (pow_ne_zero _ (by norm_num)) hy, padicValRat.pow, h2]
  simp

theorem pv_three_mul {y : ℚ} (hy : y ≠ 0) : padicValRat 2 (3 * y) = padicValRat 2 y := by
  have h3 : padicValRat 2 (3 : ℚ) = 0 := by
    have := padicValRat.of_nat (p := 2) (n := 3)
    simp only [Nat.cast_ofNat] at this
    rw [this]
    simp [padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 2 ∣ 3)]
  rw [padicValRat.mul (by norm_num) hy, h3]; simp

theorem exists_two_pow_mul_odd_int {N : ℤ} (hN : N ≠ 0) :
    ∃ (v : ℕ) (u : ℤ), Odd u ∧ N = 2 ^ v * u := by
  obtain ⟨v, m, hm, h⟩ := Nat.exists_eq_two_pow_mul_odd (n := N.natAbs) (by simpa using hN)
  rcases Int.natAbs_eq N with h' | h'
  · exact ⟨v, m, by exact_mod_cast hm, by rw [h', h]; push_cast; ring⟩
  · refine ⟨v, -m, ?_, by rw [h', h]; push_cast; ring⟩
    have : Odd (m : ℤ) := by exact_mod_cast hm
    simpa using this

/-- A nonzero 2-adic integer is a power of 2 times an odd unit. -/
theorem Z2_decomp {x : ℚ} (hx : Z2 x) (h0 : x ≠ 0) :
    ∃ (r : ℕ) (u b : ℤ), Odd u ∧ Odd b ∧ x = 2 ^ r * (u / b) := by
  obtain ⟨a, b, hb, rfl⟩ := hx
  have ha : a ≠ 0 := fun h => h0 (by simp [h])
  obtain ⟨r, u, hu, rfl⟩ := exists_two_pow_mul_odd_int ha
  exact ⟨r, u, b, hu, hb, by push_cast; ring⟩

theorem pv_decomp {r : ℕ} {u b : ℤ} (hu : Odd u) (hb : Odd b) :
    padicValRat 2 (2 ^ r * ((u : ℚ) / b)) = r := by
  obtain ⟨h0, h1⟩ := pv_U2 (⟨u, b, hu, hb, rfl⟩ : U2 ((u : ℚ) / b))
  rw [pv_two_pow_mul r h0, h1]; simp

/-- The tie rule: equal valuations of two nonzero 2-adic integers give a sum
of valuation at least one more, or a vanishing sum. -/
theorem tie_Z2 {x y : ℚ} (hx : Z2 x) (hy : Z2 y) (hx0 : x ≠ 0) (hy0 : y ≠ 0)
    (h : padicValRat 2 x = padicValRat 2 y) :
    x + y = 0 ∨ padicValRat 2 x + 1 ≤ padicValRat 2 (x + y) := by
  obtain ⟨r, u, b, hu, hb, rfl⟩ := Z2_decomp hx hx0
  obtain ⟨r', u', b', hu', hb', rfl⟩ := Z2_decomp hy hy0
  rw [pv_decomp hu hb, pv_decomp hu' hb'] at h
  have hrr : r = r' := by exact_mod_cast h
  subst hrr
  rw [pv_decomp hu hb]
  obtain ⟨t, ht⟩ : Even (u * b' + u' * b) := by
    have h1 : Odd (u * b') := hu.mul hb'
    have h2 : Odd (u' * b) := hu'.mul hb
    exact Odd.add_odd h1 h2
  have hb0 := odd_int_cast_ne_zero hb
  have hb0' := odd_int_cast_ne_zero hb'
  have hsum : (2 : ℚ) ^ r * (u / b) + 2 ^ r * (u' / b') =
      2 ^ (r + 1) * ((t : ℚ) / ((b * b' : ℤ) : ℚ)) := by
    have : ((u * b' + u' * b : ℤ) : ℚ) = ((t + t : ℤ) : ℚ) := by rw [ht]
    push_cast at this ⊢
    field_simp
    rw [pow_succ]
    linear_combination (2 : ℚ) ^ r * this
  rw [hsum]
  by_cases ht0 : t = 0
  · left; simp [ht0]
  · right
    have hq : Z2 ((t : ℚ) / ((b * b' : ℤ) : ℚ)) := ⟨t, b * b', hb.mul hb', rfl⟩
    have hq0 : ((t : ℚ) / ((b * b' : ℤ) : ℚ)) ≠ 0 :=
      div_ne_zero (Int.cast_ne_zero.2 ht0) (Int.cast_ne_zero.2 (odd_int_ne_zero (hb.mul hb')))
    rw [pv_two_pow_mul _ hq0]
    have := pv_nonneg_Z2 hq hq0
    push_cast at this ⊢; omega


/-! ### The valuation `v2` on 2-adic integers -/

theorem v2_eq_nat_iff {q : ℚ} (hq : Z2 q) {k : ℕ} :
    v2 q = k ↔ q ≠ 0 ∧ padicValRat 2 q = k := by
  unfold v2
  by_cases h0 : q = 0
  · simp [h0]
  · have := pv_nonneg_Z2 hq h0
    simp only [h0, ite_false, ne_eq, not_false_eq_true, true_and]
    constructor
    · intro h
      have : (padicValRat 2 q).toNat = k := by exact_mod_cast h
      omega
    · intro h
      have : (padicValRat 2 q).toNat = k := by omega
      rw [this]

theorem le_v2_iff {q : ℚ} (hq : Z2 q) (k : ℕ) :
    (k : ℕ∞) ≤ v2 q ↔ q = 0 ∨ (k : ℤ) ≤ padicValRat 2 q := by
  unfold v2
  by_cases h0 : q = 0
  · simp [h0]
  · have := pv_nonneg_Z2 hq h0
    simp only [h0, ite_false, false_or]
    rw [Nat.cast_le]
    omega

theorem lt_v2_iff {q : ℚ} (hq : Z2 q) (k : ℕ) :
    (k : ℕ∞) < v2 q ↔ q = 0 ∨ (k : ℤ) < padicValRat 2 q := by
  unfold v2
  by_cases h0 : q = 0
  · simp [h0]
  · have := pv_nonneg_Z2 hq h0
    simp only [h0, ite_false, false_or]
    rw [Nat.cast_lt]
    omega

/-! ### One Syracuse block at an odd 2-adic unit -/

theorem vq_zero : vq 0 = 0 := by simp [vq]

theorem syrQ_zero : syrQ 0 = 1 := by simp [syrQ, vq_zero]

theorem vq_one : vq 1 = 2 := by
  have : (3 * (1 : ℚ) + 1) = 2 ^ 2 * 1 := by norm_num
  rw [vq, this, pv_two_pow_mul 2 one_ne_zero, padicValRat.one]
  simp

theorem syrQ_one : syrQ 1 = 1 := by
  rw [syrQ, vq_one]; norm_num

theorem syrQ_step {q : ℚ} (hq : U2 q) (h0 : 3 * q + 1 ≠ 0) :
    U2 (syrQ q) ∧ 2 ^ vq q * syrQ q = 3 * q + 1 ∧ 1 ≤ vq q := by
  obtain ⟨a, b, ha, hb, rfl⟩ := hq
  have hb0 := odd_int_cast_ne_zero hb
  have hN : (3 * ((a : ℚ) / b) + 1) = ((3 * a + b : ℤ) : ℚ) / b := by
    push_cast; field_simp
  have hN0 : 3 * a + b ≠ 0 := by
    intro h; apply h0; rw [hN, h]; simp
  have hNeven : Even (3 * a + b) := by
    have h1 : Odd (3 * a) := (by decide : Odd (3 : ℤ)).mul ha
    exact Odd.add_odd h1 hb
  obtain ⟨v, u, hu, hNu⟩ := exists_two_pow_mul_odd_int hN0
  have hv1 : 1 ≤ v := by
    by_contra hv
    have : v = 0 := by omega
    subst this
    rw [pow_zero, one_mul] at hNu
    rw [hNu] at hNeven
    exact (Int.not_even_iff_odd.2 hu) hNeven
  have h3 : (3 * ((a : ℚ) / b) + 1) = 2 ^ v * ((u : ℚ) / b) := by
    rw [hN, hNu]; push_cast; ring
  have hvq : vq ((a : ℚ) / b) = v := by
    rw [vq, h3, pv_decomp hu hb]
    simp
  have hs : syrQ ((a : ℚ) / b) = (u : ℚ) / b := by
    rw [syrQ, hvq, h3]
    field_simp
  refine ⟨⟨u, b, hu, hb, hs⟩, ?_, by rw [hvq]; exact hv1⟩
  rw [hs, hvq, h3]

theorem germ_U2 {ξ : ℚ} (hξ : Germ ξ) : U2 ξ := by
  obtain ⟨_, hn, hd, _⟩ := hξ
  refine ⟨ξ.num, ξ.den, hn, by exact_mod_cast hd, ?_⟩
  push_cast
  exact (Rat.num_div_den ξ).symm

theorem germ_orbit_U2_aux {ξ : ℚ} (hU : U2 ξ) :
    ∀ k, (∀ j < k, 3 * syrQ^[j] ξ + 1 ≠ 0) → U2 (syrQ^[k] ξ)
  | 0, _ => hU
  | k + 1, h => by
    rw [Function.iterate_succ_apply']
    exact (syrQ_step (germ_orbit_U2_aux hU k (fun j hj => h j (by omega)))
      (h k (by omega))).1

theorem germ_orbit_ne {ξ : ℚ} (hξ : Germ ξ) (k : ℕ) : 3 * syrQ^[k] ξ + 1 ≠ 0 := by
  intro hk
  obtain ⟨hneg, _, _, P, hP, hper⟩ := hξ
  have h1 : syrQ^[k + 1] ξ = 0 := by
    rw [Function.iterate_succ_apply', syrQ, hk]; simp
  have h2 : ∀ j, syrQ^[k + 1 + j] ξ = 0 ∨ syrQ^[k + 1 + j] ξ = 1 := by
    intro j
    induction j with
    | zero => exact Or.inl h1
    | succ j ih =>
      rw [← add_assoc, Function.iterate_succ_apply']
      rcases ih with h | h <;> rw [h]
      · right; exact syrQ_zero
      · right; exact syrQ_one
  have hper' : syrQ^[P * (k + 2)] ξ = ξ := by
    have : Function.IsPeriodicPt syrQ P ξ := hper
    exact (this.mul_const (k + 2))
  have hle : k + 1 ≤ P * (k + 2) := by nlinarith
  obtain ⟨j, hj⟩ := Nat.exists_eq_add_of_le hle
  rw [hj] at hper'
  rcases h2 j with h | h
  · rw [h] at hper'; linarith
  · rw [h] at hper'; linarith

theorem germ_orbit_U2 {ξ : ℚ} (hξ : Germ ξ) (k : ℕ) : U2 (syrQ^[k] ξ) :=
  germ_orbit_U2_aux (germ_U2 hξ) k (fun j _ => germ_orbit_ne hξ j)

theorem chan_step {ξ : ℚ} (hξ : Germ ξ) (k : ℕ) :
    2 ^ chan ξ k * syrQ^[k + 1] ξ = 3 * syrQ^[k] ξ + 1 ∧ 1 ≤ chan ξ k := by
  rw [Function.iterate_succ_apply', chan]
  exact (syrQ_step (germ_orbit_U2 hξ k) (germ_orbit_ne hξ k)).2

/-! ### The orbit of an odd integer -/

theorem orbitPt_succ (n : ℤ) (k : ℕ) : orbitPt n (k + 1) = L93.syr 3 1 (orbitPt n k) :=
  Function.iterate_succ_apply' _ _ _

theorem orbit_odd {n : ℤ} (hn : Odd n) : ∀ k, Odd (orbitPt n k)
  | 0 => hn
  | k + 1 => by
    have h := orbit_odd hn k
    rw [orbitPt_succ]
    obtain ⟨t, ht⟩ := h
    exact (L93.stepZ (a := 3) (b := 1) (n := orbitPt n k) (by omega)).2

theorem orbit_step {n : ℤ} (hn : Odd n) (k : ℕ) :
    2 ^ vOrb n k * orbitPt n (k + 1) = 3 * orbitPt n k + 1 := by
  obtain ⟨t, ht⟩ := orbit_odd hn k
  rw [orbitPt_succ]
  exact (L93.stepZ (a := 3) (b := 1) (n := orbitPt n k) (by omega)).1

theorem vOrb_pos {n : ℤ} (hn : Odd n) (k : ℕ) : 1 ≤ vOrb n k := by
  by_contra h
  have h0 : vOrb n k = 0 := by omega
  have h1 := orbit_step hn k
  rw [h0, pow_zero, one_mul] at h1
  obtain ⟨t, ht⟩ := orbit_odd hn k
  obtain ⟨u, hu⟩ := orbit_odd hn (k + 1)
  omega

theorem orbitPt_add (n : ℤ) (a k : ℕ) : orbitPt (orbitPt n a) k = orbitPt n (a + k) := by
  unfold orbitPt
  rw [← Function.iterate_add_apply, add_comm]

theorem vOrb_add (n : ℤ) (a k : ℕ) : vOrb (orbitPt n a) k = vOrb n (a + k) := by
  unfold vOrb; rw [orbitPt_add]

theorem halv_ge {n : ℤ} (hn : Odd n) (K : ℕ) : K ≤ halv n K := by
  unfold halv
  calc K = ∑ _j ∈ Finset.range K, 1 := by simp
    _ ≤ _ := Finset.sum_le_sum (fun j _ => vOrb_pos hn j)

theorem halv_succ (n : ℤ) (K : ℕ) : halv n (K + 1) = halv n K + vOrb n K := by
  simp [halv, Finset.sum_range_succ]


/-! ### Difference transport and exact divergence along two orbits -/

/-- Two block sequences of odd units: `x` with valuations `v`, `c` with `w`. -/
structure SeqData (x c : ℕ → ℚ) (v w : ℕ → ℕ) : Prop where
  xU : ∀ k, U2 (x k)
  cU : ∀ k, U2 (c k)
  xs : ∀ k, 2 ^ v k * x (k + 1) = 3 * x k + 1
  cs : ∀ k, 2 ^ w k * c (k + 1) = 3 * c k + 1

theorem SeqData.diff_Z2 {x c : ℕ → ℚ} {v w : ℕ → ℕ} (h : SeqData x c v w) (k : ℕ) :
    Z2 (x k - c k) :=
  Z2_sub (Z2_of_U2 (h.xU k)) (Z2_of_U2 (h.cU k))

theorem SeqData.step_agree {x c : ℕ → ℚ} {v w : ℕ → ℕ} (h : SeqData x c v w) (k : ℕ)
    (hvw : v k = w k) (hd : x k - c k ≠ 0) :
    x (k + 1) - c (k + 1) ≠ 0 ∧
      padicValRat 2 (x (k + 1) - c (k + 1)) + v k = padicValRat 2 (x k - c k) := by
  have e : 2 ^ v k * (x (k + 1) - c (k + 1)) = 3 * (x k - c k) := by
    have h1 := h.xs k
    have h2 := h.cs k
    rw [← hvw] at h2
    linear_combination h1 - h2
  have hne : x (k + 1) - c (k + 1) ≠ 0 := by
    intro h0
    rw [h0, mul_zero] at e
    exact hd (by linarith)
  refine ⟨hne, ?_⟩
  have := congrArg (padicValRat 2) e
  rw [pv_two_pow_mul _ hne, pv_three_mul hd] at this
  omega

theorem pv_sum_ne {P Q : ℚ} (hP : P ≠ 0) (hQ : Q ≠ 0)
    (hne : padicValRat 2 P ≠ padicValRat 2 Q) :
    P + Q ≠ 0 ∧ padicValRat 2 (P + Q) = min (padicValRat 2 P) (padicValRat 2 Q) := by
  have h0 : P + Q ≠ 0 := by
    intro h
    have : Q = -P := by linarith
    rw [this, padicValRat.neg] at hne
    exact hne rfl
  exact ⟨h0, padicValRat.add_eq_min h0 hP hQ hne⟩

theorem SeqData.diverge_at {x c : ℕ → ℚ} {v w : ℕ → ℕ} (h : SeqData x c v w) (k : ℕ)
    (hne : v k ≠ w k) :
    x k - c k ≠ 0 ∧ padicValRat 2 (x k - c k) = min (v k) (w k) := by
  have e : 3 * (x k - c k) = 2 ^ v k * x (k + 1) + -(2 ^ w k * c (k + 1)) := by
    have h1 := h.xs k
    have h2 := h.cs k
    linear_combination -(h1 - h2)
  obtain ⟨hx0, hx1⟩ := pv_U2 (h.xU (k + 1))
  obtain ⟨hc0, hc1⟩ := pv_U2 (h.cU (k + 1))
  have hP : (2 : ℚ) ^ v k * x (k + 1) ≠ 0 := mul_ne_zero (pow_ne_zero _ (by norm_num)) hx0
  have hQ : -((2 : ℚ) ^ w k * c (k + 1)) ≠ 0 :=
    neg_ne_zero.2 (mul_ne_zero (pow_ne_zero _ (by norm_num)) hc0)
  have hpP := pv_two_pow_mul (v k) hx0
  have hpQ := pv_two_pow_mul (w k) hc0
  rw [hx1] at hpP
  rw [hc1] at hpQ
  obtain ⟨hs0, hs⟩ := pv_sum_ne hP hQ (by
    rw [padicValRat.neg, hpP, hpQ]; simp; exact hne)
  rw [← e] at hs0 hs
  have hd0 : x k - c k ≠ 0 := fun h0 => hs0 (by rw [h0]; ring)
  refine ⟨hd0, ?_⟩
  rw [pv_three_mul hd0, padicValRat.neg, hpP, hpQ] at hs
  rw [hs]; omega

theorem SeqData.agree_prefix {x c : ℕ → ℚ} {v w : ℕ → ℕ} (h : SeqData x c v w)
    (hd : x 0 - c 0 ≠ 0) :
    ∀ k, (∀ j < k, v j = w j) → x k - c k ≠ 0 ∧
      padicValRat 2 (x k - c k) + ((∑ j ∈ Finset.range k, v j : ℕ) : ℤ) =
        padicValRat 2 (x 0 - c 0)
  | 0, _ => ⟨hd, by simp⟩
  | k + 1, hk => by
    obtain ⟨h1, h2⟩ := h.agree_prefix hd k (fun j hj => hk j (by omega))
    obtain ⟨h3, h4⟩ := h.step_agree k (hk k (by omega)) h1
    refine ⟨h3, ?_⟩
    rw [Finset.sum_range_succ]
    push_cast at h2 h4 ⊢
    omega

theorem SeqData.first_div {x c : ℕ → ℚ} {v w : ℕ → ℕ} (h : SeqData x c v w) (k : ℕ)
    (hag : ∀ j < k, v j = w j) (hne : v k ≠ w k) :
    x 0 - c 0 ≠ 0 ∧
      padicValRat 2 (x 0 - c 0) = ((∑ j ∈ Finset.range k, v j : ℕ) : ℤ) + min (v k) (w k) := by
  have hd : x 0 - c 0 ≠ 0 := by
    intro h0
    have hz : ∀ j ≤ k, x j - c j = 0 := by
      intro j
      induction j with
      | zero => intro _; exact h0
      | succ j ih =>
        intro hj
        have h1 := ih (by omega)
        have e : 2 ^ v j * (x (j + 1) - c (j + 1)) = 3 * (x j - c j) := by
          have e1 := h.xs j
          have e2 := h.cs j
          rw [← hag j (by omega)] at e2
          linear_combination e1 - e2
        rw [h1, mul_zero] at e
        exact (mul_eq_zero.1 e).resolve_left (pow_ne_zero _ (by norm_num))
    have hk0 := hz k le_rfl
    have e : 2 ^ v k * x (k + 1) = 2 ^ w k * c (k + 1) := by
      have e1 := h.xs k
      have e2 := h.cs k
      have : x k = c k := by linarith
      rw [this] at e1
      rw [e1, e2]
    obtain ⟨hx0, hx1⟩ := pv_U2 (h.xU (k + 1))
    obtain ⟨hc0, hc1⟩ := pv_U2 (h.cU (k + 1))
    have := congrArg (padicValRat 2) e
    rw [pv_two_pow_mul _ hx0, pv_two_pow_mul _ hc0, hx1, hc1] at this
    exact hne (by omega)
  obtain ⟨_, h2⟩ := h.agree_prefix hd k hag
  obtain ⟨_, h3⟩ := h.diverge_at k hne
  refine ⟨hd, ?_⟩
  rw [← h2, h3]; push_cast; ring


/-! ### (i) Lock-in -/

theorem seqData {ξ : ℚ} (hξ : Germ ξ) {n : ℤ} (hn : Odd n) :
    SeqData (fun k => (orbitPt n k : ℚ)) (fun k => syrQ^[k] ξ) (vOrb n) (chan ξ) :=
  ⟨fun k => U2_int (orbit_odd hn k), germ_orbit_U2 hξ,
    fun k => by exact_mod_cast orbit_step hn k, fun k => (chan_step hξ k).1⟩

theorem halv_mono (n : ℤ) {a b : ℕ} (h : a ≤ b) : halv n a ≤ halv n b :=
  Finset.sum_le_sum_of_subset (Finset.range_mono h)

/-- The depth hypothesis, read as a valuation of the initial difference. -/
theorem depth_pv {ξ : ℚ} (hξ : Germ ξ) {n : ℤ} (hn : Odd n) {d : ℕ}
    (hd : v2 ((n : ℚ) - ξ) = d) :
    (n : ℚ) - ξ ≠ 0 ∧ padicValRat 2 ((n : ℚ) - ξ) = d :=
  (v2_eq_nat_iff ((seqData hξ hn).diff_Z2 0)).1 hd

theorem lock_residual {ξ : ℚ} (hξ : Germ ξ) {n : ℤ} (hn : Odd n) {d : ℕ}
    (hd : v2 ((n : ℚ) - ξ) = d) (h : ℕ) (hag : ∀ j < h, vOrb n j = chan ξ j) :
    (orbitPt n h : ℚ) - syrQ^[h] ξ ≠ 0 ∧
      padicValRat 2 ((orbitPt n h : ℚ) - syrQ^[h] ξ) + (halv n h : ℤ) = d ∧
      halv n h ≤ d := by
  obtain ⟨h0, hp⟩ := depth_pv hξ hn hd
  have S := seqData hξ hn
  obtain ⟨h1, h2⟩ := S.agree_prefix (by simpa [orbitPt] using h0) h hag
  have h3 := pv_nonneg_Z2 (S.diff_Z2 h) h1
  have h4 : padicValRat 2 (((fun k => (orbitPt n k : ℚ)) 0) - (fun k => syrQ^[k] ξ) 0) = d := by
    simpa [orbitPt] using hp
  refine ⟨h1, by simpa [halv] using h2.trans h4, ?_⟩
  have : padicValRat 2 ((orbitPt n h : ℚ) - syrQ^[h] ξ) + (halv n h : ℤ) = d := by
    simpa [halv] using h2.trans h4
  omega

theorem exists_firstDiv {ξ : ℚ} (hξ : Germ ξ) {n : ℤ} (hn : Odd n) {d : ℕ}
    (hd : v2 ((n : ℚ) - ξ) = d) :
    ∃ k, FirstDiv n ξ k ∧ ∀ j, vOrb n j ≠ chan ξ j → k ≤ j := by
  have hex : ∃ k, vOrb n k ≠ chan ξ k := by
    by_contra hcon
    have hcon' : ∀ j, vOrb n j = chan ξ j := fun j => by_contra fun h => hcon ⟨j, h⟩
    have := (lock_residual hξ hn hd (d + 1) (fun j _ => hcon' j)).2.2
    have := halv_ge hn (d + 1)
    omega
  refine ⟨Nat.find hex, ⟨fun j hj => ?_, Nat.find_spec hex⟩, fun j hj => Nat.find_min' hex hj⟩
  exact not_not.1 (Nat.find_min hex hj)

theorem lockIn_proof : lockIn := by
  intro ξ hξ n hn d _ hd
  obtain ⟨k0, hk0, hmin⟩ := exists_firstDiv hξ hn hd
  refine ⟨⟨k0, hk0⟩, fun k hk => ?_, fun h hh j hj => ?_⟩
  · obtain ⟨hag, hne⟩ := hk
    have S := seqData hξ hn
    obtain ⟨hd0, hp⟩ := depth_pv hξ hn hd
    have hp' : padicValRat 2 (((fun k => (orbitPt n k : ℚ)) 0) - (fun k => syrQ^[k] ξ) 0) = d := by
      simpa [orbitPt] using hp
    obtain ⟨_, hfd⟩ := S.first_div k hag hne
    rw [hp'] at hfd
    have hfd' : (d : ℤ) = (halv n k : ℤ) + min (vOrb n k : ℤ) (chan ξ k : ℤ) := by
      simpa [halv] using hfd
    have hsucc := halv_succ n k
    refine ⟨fun h hh => ?_, ?_, ?_, ?_, ?_⟩
    · obtain ⟨h1, h2, h3⟩ := lock_residual hξ hn hd h (fun j hj => hag j (by omega))
      refine ⟨h3, (v2_eq_nat_iff (S.diff_Z2 h)).2 ⟨h1, ?_⟩⟩
      push_cast [Nat.cast_sub h3]
      omega
    · obtain ⟨h1, h2⟩ := S.diverge_at k hne
      refine (v2_eq_nat_iff (S.diff_Z2 k)).2 ⟨h1, ?_⟩
      simpa using h2
    · omega
    · omega
    · omega
  · by_contra hcon
    have hle := hmin j hcon
    have h1 := halv_mono n (show k0 + 1 ≤ h by omega)
    obtain ⟨hag, hne⟩ := hk0
    have S := seqData hξ hn
    obtain ⟨hd0, hp⟩ := depth_pv hξ hn hd
    have hp' : padicValRat 2 (((fun k => (orbitPt n k : ℚ)) 0) - (fun k => syrQ^[k] ξ) 0) = d := by
      simpa [orbitPt] using hp
    obtain ⟨_, hfd⟩ := S.first_div k0 hag hne
    rw [hp'] at hfd
    have hfd' : (d : ℤ) = (halv n k0 : ℤ) + min (vOrb n k0 : ℤ) (chan ξ k0 : ℤ) := by
      simpa [halv] using hfd
    have hsucc := halv_succ n k0
    omega


/-! ### (ii) Height cap and tie dichotomy -/

theorem sys_int {ξ : ℚ} (h : ξ ∈ sysPoints) : ∃ z : ℤ, Odd z ∧ ξ = z := by
  simp only [sysPoints, List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨-1, by decide, by norm_num⟩
  · exact ⟨-5, by decide, by norm_num⟩
  · exact ⟨-7, by decide, by norm_num⟩
  · exact ⟨-17, by decide, by norm_num⟩
  · exact ⟨-25, by decide, by norm_num⟩
  · exact ⟨-37, by decide, by norm_num⟩
  · exact ⟨-55, by decide, by norm_num⟩
  · exact ⟨-41, by decide, by norm_num⟩
  · exact ⟨-61, by decide, by norm_num⟩
  · exact ⟨-91, by decide, by norm_num⟩

theorem sys_Z2 {ξ : ℚ} (h : ξ ∈ sysPoints) : Z2 ξ := by
  obtain ⟨z, _, rfl⟩ := sys_int h; exact Z2_int z

theorem height_core {ξ : ℚ} (hξ : Germ ξ) {n : ℤ} (hn : Odd n) {d : ℕ}
    (hd : v2 ((n : ℚ) - ξ) = d) (h : ℕ) (hag : ∀ j < h, vOrb n j = chan ξ j)
    {ξ' : ℚ} (hξ' : ξ' ∈ sysPoints) {H : ℕ}
    (hH : v2 (syrQ^[h] ξ - ξ') = H) :
    (d - halv n h ≠ H →
      v2 ((orbitPt n h : ℚ) - ξ') = ((min (d - halv n h) H : ℕ) : ℕ∞)) ∧
    (d - halv n h = H → ((H + 1 : ℕ) : ℕ∞) ≤ v2 ((orbitPt n h : ℚ) - ξ')) := by
  obtain ⟨h1, h2, h3⟩ := lock_residual hξ hn hd h hag
  have S := seqData hξ hn
  have hZc : Z2 (syrQ^[h] ξ - ξ') := Z2_sub (Z2_of_U2 (germ_orbit_U2 hξ h)) (sys_Z2 hξ')
  obtain ⟨hc0, hcp⟩ := (v2_eq_nat_iff hZc).1 hH
  have hZm : Z2 ((orbitPt n h : ℚ) - ξ') :=
    Z2_sub (Z2_of_U2 (U2_int (orbit_odd hn h))) (sys_Z2 hξ')
  have hsplit : (orbitPt n h : ℚ) - ξ' =
      ((orbitPt n h : ℚ) - syrQ^[h] ξ) + (syrQ^[h] ξ - ξ') := by ring
  constructor
  · intro hrH
    have hpne : padicValRat 2 ((orbitPt n h : ℚ) - syrQ^[h] ξ) ≠ padicValRat 2 (syrQ^[h] ξ - ξ') := by
      rw [hcp]; omega
    obtain ⟨hs0, hs⟩ := pv_sum_ne h1 hc0 hpne
    rw [← hsplit] at hs0 hs
    refine (v2_eq_nat_iff hZm).2 ⟨hs0, ?_⟩
    rw [hs, hcp]
    omega
  · intro hrH
    have hpeq : padicValRat 2 ((orbitPt n h : ℚ) - syrQ^[h] ξ) = padicValRat 2 (syrQ^[h] ξ - ξ') := by
      rw [hcp]; omega
    rw [hsplit]
    rw [le_v2_iff (Z2_add (S.diff_Z2 h) hZc)]
    rcases tie_Z2 (S.diff_Z2 h) hZc h1 hc0 hpeq with h0 | h0
    · exact Or.inl h0
    · right; push_cast; omega

theorem heightCap_proof : heightCap := by
  intro ξ hξ n hn d hd1 hd
  refine ⟨fun k hk h hh hr ξ' hξ' _ H hH => ?_, fun h hh ξ' hξ' _ H hH => ?_⟩
  · exact height_core hξ hn hd h (fun j hj => hk.1 j (by omega)) hξ' hH
  · have hag := (lockIn_proof ξ hξ n hn d hd1 hd).2.2 h hh
    obtain ⟨c1, c2⟩ := height_core hξ hn hd h hag hξ' hH
    by_cases hr : d - halv n h = H
    · have hlt := lt_of_lt_of_le (Nat.cast_lt.2 (Nat.lt_succ_self H)) (c2 hr)
      exact ⟨⟨fun _ => hr, fun _ => hlt⟩, fun hh2 => hh2.2 hr⟩
    · have hnlt : ¬ ((H : ℕ) : ℕ∞) < v2 ((orbitPt n h : ℚ) - ξ') := by
        rw [c1 hr, Nat.cast_lt]; omega
      exact ⟨⟨fun hh2 => absurd hh2 hnlt, fun hh2 => absurd hh2 hr⟩, fun hh2 => hnlt hh2.1⟩


/-! ### The germ system: the ten points and their blocks -/

theorem syrQ_of_int {c c' : ℤ} {v : ℕ} (hc' : Odd c') (h : 2 ^ v * c' = 3 * c + 1) :
    syrQ (c : ℚ) = c' ∧ vq (c : ℚ) = v := by
  have hq : (3 * (c : ℚ) + 1) = 2 ^ v * c' := by exact_mod_cast h.symm
  have hv : vq (c : ℚ) = v := by
    rw [vq, hq, pv_two_pow_mul v (odd_int_cast_ne_zero hc'), pv_odd_int hc']
    simp
  refine ⟨?_, hv⟩
  rw [syrQ, hv, hq]
  have : (2 : ℚ) ^ v ≠ 0 := pow_ne_zero _ (by norm_num)
  field_simp

theorem step_m1 : syrQ (-1 : ℚ) = -1 ∧ vq (-1 : ℚ) = 1 := by
  have := syrQ_of_int (c := -1) (c' := -1) (v := 1) (by decide) (by norm_num)
  simpa using this

theorem step_m5 : syrQ (-5 : ℚ) = -7 ∧ vq (-5 : ℚ) = 1 := by
  have := syrQ_of_int (c := -5) (c' := -7) (v := 1) (by decide) (by norm_num)
  simpa using this

theorem step_m7 : syrQ (-7 : ℚ) = -5 ∧ vq (-7 : ℚ) = 2 := by
  have := syrQ_of_int (c := -7) (c' := -5) (v := 2) (by decide) (by norm_num)
  simpa using this

theorem step_m17 : syrQ (-17 : ℚ) = -25 ∧ vq (-17 : ℚ) = 1 := by
  have := syrQ_of_int (c := -17) (c' := -25) (v := 1) (by decide) (by norm_num)
  simpa using this

theorem step_m25 : syrQ (-25 : ℚ) = -37 ∧ vq (-25 : ℚ) = 1 := by
  have := syrQ_of_int (c := -25) (c' := -37) (v := 1) (by decide) (by norm_num)
  simpa using this

theorem step_m37 : syrQ (-37 : ℚ) = -55 ∧ vq (-37 : ℚ) = 1 := by
  have := syrQ_of_int (c := -37) (c' := -55) (v := 1) (by decide) (by norm_num)
  simpa using this

theorem step_m55 : syrQ (-55 : ℚ) = -41 ∧ vq (-55 : ℚ) = 2 := by
  have := syrQ_of_int (c := -55) (c' := -41) (v := 2) (by decide) (by norm_num)
  simpa using this

theorem step_m41 : syrQ (-41 : ℚ) = -61 ∧ vq (-41 : ℚ) = 1 := by
  have := syrQ_of_int (c := -41) (c' := -61) (v := 1) (by decide) (by norm_num)
  simpa using this

theorem step_m61 : syrQ (-61 : ℚ) = -91 ∧ vq (-61 : ℚ) = 1 := by
  have := syrQ_of_int (c := -61) (c' := -91) (v := 1) (by decide) (by norm_num)
  simpa using this

theorem step_m91 : syrQ (-91 : ℚ) = -17 ∧ vq (-91 : ℚ) = 4 := by
  have := syrQ_of_int (c := -91) (c' := -17) (v := 4) (by decide) (by norm_num)
  simpa using this

theorem syrQ_sys {ξ : ℚ} (h : ξ ∈ sysPoints) : syrQ ξ ∈ sysPoints := by
  simp only [sysPoints, List.mem_cons, List.not_mem_nil, or_false] at h ⊢
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · rw [step_m1.1]; simp
  · rw [step_m5.1]; simp
  · rw [step_m7.1]; simp
  · rw [step_m17.1]; simp
  · rw [step_m25.1]; simp
  · rw [step_m37.1]; simp
  · rw [step_m55.1]; simp
  · rw [step_m41.1]; simp
  · rw [step_m61.1]; simp
  · rw [step_m91.1]; simp

theorem flow_sys {ξ : ℚ} (h : ξ ∈ sysPoints) : ∀ k, syrQ^[k] ξ ∈ sysPoints
  | 0 => h
  | k + 1 => by rw [Function.iterate_succ_apply']; exact syrQ_sys (flow_sys h k)


theorem germ_int {z : ℤ} (hz : z < 0) (ho : Odd z) {P : ℕ} (hP : 0 < P)
    (hper : syrQ^[P] (z : ℚ) = z) : Germ (z : ℚ) := by
  refine ⟨by exact_mod_cast hz, by simpa using ho, by simp, P, hP, hper⟩

theorem germ_sys : ∀ ξ ∈ sysPoints, Germ ξ := by
  intro ξ h
  simp only [sysPoints, List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · simpa using germ_int (z := -1) (by norm_num) (by decide) (P := 1) (by norm_num)
      (by simp [step_m1.1])
  · simpa using germ_int (z := -5) (by norm_num) (by decide) (P := 2) (by norm_num)
      (by simp [Function.iterate_succ_apply, step_m5.1, step_m7.1])
  · simpa using germ_int (z := -7) (by norm_num) (by decide) (P := 2) (by norm_num)
      (by simp [Function.iterate_succ_apply, step_m5.1, step_m7.1])
  · simpa using germ_int (z := -17) (by norm_num) (by decide) (P := 7) (by norm_num)
      (by simp [Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1, step_m55.1,
        step_m41.1, step_m61.1, step_m91.1])
  · simpa using germ_int (z := -25) (by norm_num) (by decide) (P := 7) (by norm_num)
      (by simp [Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1, step_m55.1,
        step_m41.1, step_m61.1, step_m91.1])
  · simpa using germ_int (z := -37) (by norm_num) (by decide) (P := 7) (by norm_num)
      (by simp [Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1, step_m55.1,
        step_m41.1, step_m61.1, step_m91.1])
  · simpa using germ_int (z := -55) (by norm_num) (by decide) (P := 7) (by norm_num)
      (by simp [Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1, step_m55.1,
        step_m41.1, step_m61.1, step_m91.1])
  · simpa using germ_int (z := -41) (by norm_num) (by decide) (P := 7) (by norm_num)
      (by simp [Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1, step_m55.1,
        step_m41.1, step_m61.1, step_m91.1])
  · simpa using germ_int (z := -61) (by norm_num) (by decide) (P := 7) (by norm_num)
      (by simp [Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1, step_m55.1,
        step_m41.1, step_m61.1, step_m91.1])
  · simpa using germ_int (z := -91) (by norm_num) (by decide) (P := 7) (by norm_num)
      (by simp [Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1, step_m55.1,
        step_m41.1, step_m61.1, step_m91.1])


/-! ### Channels of the three cycles, the height spectrum, the slots -/

theorem iterate_periodic {ξ : ℚ} {P : ℕ} (hper : syrQ^[P] ξ = ξ) (r m : ℕ) :
    syrQ^[r + P * m] ξ = syrQ^[r] ξ := by
  have : Function.IsPeriodicPt syrQ P ξ := hper
  rw [Function.iterate_add_apply, (this.mul_const m)]

theorem chan_eq_mod {ξ : ℚ} {P : ℕ} (hper : syrQ^[P] ξ = ξ) (k : ℕ) :
    chan ξ k = chan ξ (k % P) := by
  have h : k = k % P + P * (k / P) := (Nat.mod_add_div k P).symm
  conv_lhs => rw [h]
  unfold chan
  rw [iterate_periodic hper]

theorem germSystem_proof : germSystem := by
  refine ⟨germ_sys, fun k => ?_, fun k => ?_, fun k => ?_⟩
  · have : syrQ^[k] (-1 : ℚ) = -1 := Function.iterate_fixed step_m1.1 k
    simp [chan, this, step_m1.2]
  · have hper : syrQ^[2] (-5 : ℚ) = -5 := by
      simp [Function.iterate_succ_apply, step_m5.1, step_m7.1]
    rw [chan_eq_mod hper]
    have h2 : k % 2 < 2 := Nat.mod_lt _ (by norm_num)
    generalize k % 2 = r at h2 ⊢
    interval_cases r
    · simp [chan, step_m5.2]
    · simp [chan, step_m5.1, step_m7.2]
  · have hper : syrQ^[7] (-17 : ℚ) = -17 := by
      simp [Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1, step_m55.1,
        step_m41.1, step_m61.1, step_m91.1]
    rw [chan_eq_mod hper]
    have h2 : k % 7 < 7 := Nat.mod_lt _ (by norm_num)
    generalize k % 7 = r at h2 ⊢
    interval_cases r <;>
      simp [chan, Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1, step_m55.1,
        step_m41.1, step_m61.1,
        step_m17.2, step_m25.2, step_m37.2, step_m55.2,
        step_m41.2, step_m61.2, step_m91.2]

theorem sys_pair_ne (z₁ z₂ : ℤ) (h₁ : z₁ ∈ ([-1, -5, -7, -17, -25, -37, -55, -41, -61, -91] : List ℤ))
    (h₂ : z₂ ∈ ([-1, -5, -7, -17, -25, -37, -55, -41, -61, -91] : List ℤ)) (hne : z₁ ≠ z₂) :
    ¬ ((2 : ℤ) ^ 6 ∣ z₁ - z₂) := by
  simp only [List.mem_cons, List.not_mem_nil, or_false] at h₁ h₂
  rcases h₁ with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    rcases h₂ with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    first | exact absurd rfl hne | decide

theorem sys_mem_int {ξ : ℚ} (h : ξ ∈ sysPoints) :
    ∃ z ∈ ([-1, -5, -7, -17, -25, -37, -55, -41, -61, -91] : List ℤ), ξ = z := by
  simp only [sysPoints, List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨-1, by simp, by norm_num⟩
  · exact ⟨-5, by simp, by norm_num⟩
  · exact ⟨-7, by simp, by norm_num⟩
  · exact ⟨-17, by simp, by norm_num⟩
  · exact ⟨-25, by simp, by norm_num⟩
  · exact ⟨-37, by simp, by norm_num⟩
  · exact ⟨-55, by simp, by norm_num⟩
  · exact ⟨-41, by simp, by norm_num⟩
  · exact ⟨-61, by simp, by norm_num⟩
  · exact ⟨-91, by simp, by norm_num⟩


theorem v2_le_five {c ξ' : ℚ} (hc : c ∈ sysPoints) (hξ : ξ' ∈ sysPoints) (hne : c ≠ ξ')
    {h : ℕ} (hv : v2 (c - ξ') = h) : h ≤ 5 := by
  obtain ⟨z₁, hz₁, rfl⟩ := sys_mem_int hc
  obtain ⟨z₂, hz₂, rfl⟩ := sys_mem_int hξ
  have hZ : Z2 ((z₁ : ℚ) - z₂) := Z2_sub (Z2_int z₁) (Z2_int z₂)
  obtain ⟨_, hp⟩ := (v2_eq_nat_iff hZ).1 hv
  have hz : z₁ ≠ z₂ := fun e => hne (by rw [e])
  by_contra hlt
  have h6 : (2 : ℤ) ^ 6 ∣ z₁ - z₂ := by
    have e : ((z₁ : ℚ) - z₂) = ((z₁ - z₂ : ℤ) : ℚ) := by push_cast; ring
    rw [e, padicValRat.of_int] at hp
    have hp' : padicValInt 2 (z₁ - z₂) = h := by exact_mod_cast hp
    have := (padicValInt_dvd_iff (p := 2) 6 (z₁ - z₂)).2 (Or.inr (by omega))
    exact_mod_cast this
  exact sys_pair_ne z₁ z₂ hz₁ hz₂ hz h6

theorem v2_m5_m37 : v2 ((-5 : ℚ) - (-37 : ℚ)) = 5 := by
  have hZ : Z2 ((-5 : ℚ) - (-37 : ℚ)) :=
    Z2_sub (sys_Z2 (by simp [sysPoints])) (sys_Z2 (by simp [sysPoints]))
  refine (v2_eq_nat_iff hZ).2 ⟨by norm_num, ?_⟩
  have : ((-5 : ℚ) - (-37 : ℚ)) = 2 ^ 5 * 1 := by norm_num
  rw [this, pv_two_pow_mul 5 one_ne_zero, padicValRat.one]
  simp

theorem hMax_isGreatest :
    IsGreatest {h : ℕ | ∃ c ∈ sysPoints, ∃ ξ' ∈ sysPoints, c ≠ ξ' ∧ v2 (c - ξ') = h} 5 := by
  refine ⟨⟨-5, by simp [sysPoints], -37, by simp [sysPoints], by norm_num, v2_m5_m37⟩, ?_⟩
  rintro h ⟨c, hc, ξ', hξ, hne, hv⟩
  exact v2_le_five hc hξ hne hv

theorem le_hMax {c ξ' : ℚ} (hc : c ∈ sysPoints) (hξ : ξ' ∈ sysPoints) (hne : c ≠ ξ')
    {h : ℕ} (hv : v2 (c - ξ') = h) : h ≤ hMax := by
  have : hMax = 5 := hMax_isGreatest.csSup_eq
  rw [this]; exact v2_le_five hc hξ hne hv

theorem heightSpectrum_proof : heightSpectrum :=
  ⟨hMax_isGreatest.csSup_eq, v2_m5_m37⟩

theorem nontrivialSlots_proof : nontrivialSlots := by
  intro ξ h hne
  simp only [sysPoints, List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact absurd rfl hne
  · exact ⟨1, by simp [chan, step_m5.1, step_m7.2]⟩
  · exact ⟨0, by simp [chan, step_m7.2]⟩
  · exact ⟨3, by simp [chan, Function.iterate_succ_apply, step_m17.1, step_m25.1, step_m37.1,
      step_m55.2]⟩
  · exact ⟨2, by simp [chan, Function.iterate_succ_apply, step_m25.1, step_m37.1, step_m55.2]⟩
  · exact ⟨1, by simp [chan, step_m37.1, step_m55.2]⟩
  · exact ⟨0, by simp [chan, step_m55.2]⟩
  · exact ⟨2, by simp [chan, Function.iterate_succ_apply, step_m41.1, step_m61.1, step_m91.2]⟩
  · exact ⟨1, by simp [chan, step_m61.1, step_m91.2]⟩
  · exact ⟨0, by simp [chan, step_m91.2]⟩

theorem chan_pos {ξ : ℚ} (hξ : Germ ξ) (k : ℕ) : 1 ≤ chan ξ k := (chan_step hξ k).2

theorem depth_of_firstDiv {ξ : ℚ} (hξ : Germ ξ) {n : ℤ} (hn : Odd n) {k : ℕ}
    (hk : FirstDiv n ξ k) :
    v2 ((n : ℚ) - ξ) = ((halv n k + min (vOrb n k) (chan ξ k) : ℕ) : ℕ∞) := by
  have S := seqData hξ hn
  obtain ⟨h0, hp⟩ := S.first_div k hk.1 hk.2
  refine (v2_eq_nat_iff (S.diff_Z2 0)).2 ⟨by simpa [orbitPt] using h0, ?_⟩
  change padicValRat 2 ((n : ℚ) - ξ) = _
  have : padicValRat 2 ((n : ℚ) - ξ) = ((∑ j ∈ Finset.range k, vOrb n j : ℕ) : ℤ) +
      min (vOrb n k : ℤ) (chan ξ k : ℤ) := by simpa [orbitPt] using hp
  rw [this]
  unfold halv
  push_cast
  omega

theorem halv_eq_tailSum {ξ : ℚ} {n : ℤ} {L : ℕ} (hag : ∀ j < L, vOrb n j = chan ξ j) :
    halv n L = tailSum ξ L :=
  Finset.sum_congr rfl (fun j hj => hag j (Finset.mem_range.1 hj))

theorem tailSum_succ (ξ : ℚ) (L : ℕ) : tailSum ξ (L + 1) = tailSum ξ L + chan ξ L := by
  simp [tailSum, Finset.sum_range_succ]

theorem le_tailSum {ξ : ℚ} (hξ : Germ ξ) (L : ℕ) : L ≤ tailSum ξ L := by
  induction L with
  | zero => simp
  | succ L ih => rw [tailSum_succ]; have := chan_pos hξ L; omega

theorem stops_exists {ξ : ℚ} (hξ : Germ ξ) {d : ℕ} (hd : 1 ≤ d) : ∃ L, StopsAt ξ d L := by
  have hex : ∃ L, d ≤ tailSum ξ (L + 1) := ⟨d, by have := le_tailSum hξ (d + 1); omega⟩
  refine ⟨Nat.find hex, ?_, Nat.find_spec hex⟩
  rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | hpos
  · rw [h0]; simp [tailSum]; omega
  · have := Nat.find_min hex (show Nat.find hex - 1 < Nat.find hex by omega)
    have h1 : Nat.find hex - 1 + 1 = Nat.find hex := by omega
    rw [h1] at this
    omega

theorem one_le_depth {ξ : ℚ} (hξ : Germ ξ) {n : ℤ} (hn : Odd n) {d : ℕ}
    (hd : v2 ((n : ℚ) - ξ) = d) : 1 ≤ d := by
  obtain ⟨h0, hp⟩ := depth_pv hξ hn hd
  have hnU := U2_int hn
  have hξU := germ_U2 hξ
  have hneg : U2 (-ξ) := by
    obtain ⟨a, b, ha, hb, rfl⟩ := hξU
    exact ⟨-a, b, by simpa using ha, hb, by push_cast; ring⟩
  obtain ⟨_, hp1⟩ := pv_U2 hnU
  obtain ⟨hne2, hp2⟩ := pv_U2 hneg
  rcases tie_Z2 (Z2_of_U2 hnU) (Z2_of_U2 hneg) (pv_U2 hnU).1 hne2 (by rw [hp1, hp2]) with h | h
  · exact absurd (by linarith) h0
  · rw [hp1] at h
    have : (n : ℚ) + -ξ = (n : ℚ) - ξ := by ring
    rw [this, hp] at h
    omega


theorem compositeWord_length (ξ₁ ξ₂ : ℚ) (L₁ L₂ d₂ : ℕ) :
    (compositeWord ξ₁ ξ₂ L₁ L₂ d₂).length = L₁ + 1 + L₂ + 1 := by
  simp [compositeWord]; omega

theorem compositeWord_pos {ξ₁ ξ₂ : ℚ} (h₁ : Germ ξ₁) (h₂ : Germ ξ₂) {L₁ L₂ d₂ : ℕ}
    (hL₁ : 2 ≤ chan ξ₁ L₁) (hrest : 1 ≤ d₂ - tailSum ξ₂ L₂) :
    ∀ x ∈ compositeWord ξ₁ ξ₂ L₁ L₂ d₂, 1 ≤ x := by
  intro x hx
  simp only [compositeWord, List.mem_append, List.mem_map, List.mem_range, List.mem_cons,
    List.not_mem_nil, or_false] at hx
  rcases hx with ⟨k, _, rfl⟩ | rfl | ⟨k, _, rfl⟩ | rfl
  · exact chan_pos h₁ k
  · omega
  · exact chan_pos h₂ k
  · unfold closeVal; split_ifs <;> omega

theorem compositeWord_realizes {ξ₁ ξ₂ : ℚ} {L₁ L₂ d₂ : ℕ} {n : ℤ}
    (hR : L93.Realizes 3 1 (compositeWord ξ₁ ξ₂ L₁ L₂ d₂) n) :
    (∀ k < L₁, vOrb n k = chan ξ₁ k) ∧ vOrb n L₁ = chan ξ₁ L₁ - 1 ∧
    (∀ k < L₂, vOrb n (L₁ + 1 + k) = chan ξ₂ k) ∧
    vOrb n (L₁ + 1 + L₂) = closeVal (chan ξ₂ L₂) (d₂ - tailSum ξ₂ L₂) := by
  have len := compositeWord_length ξ₁ ξ₂ L₁ L₂ d₂
  refine ⟨fun k hk => ?_, ?_, fun k hk => ?_, ?_⟩
  · have := hR k (by omega)
    have e : (compositeWord ξ₁ ξ₂ L₁ L₂ d₂)[k]'(by omega) = chan ξ₁ k := by
      simp [compositeWord, List.getElem_append_left, hk]
    exact (e ▸ this : _)
  · have := hR L₁ (by omega)
    have e : (compositeWord ξ₁ ξ₂ L₁ L₂ d₂)[L₁]'(by omega) = chan ξ₁ L₁ - 1 := by
      simp [compositeWord, List.getElem_append_right]
    exact (e ▸ this : _)
  · have := hR (L₁ + 1 + k) (by omega)
    have e : (compositeWord ξ₁ ξ₂ L₁ L₂ d₂)[L₁ + 1 + k]'(by omega) = chan ξ₂ k := by
      simp only [compositeWord]
      rw [List.getElem_append_right (by simp; omega)]
      simp only [List.length_map, List.length_range, show L₁ + 1 + k - L₁ = k + 1 by omega,
        List.getElem_cons_succ]
      rw [List.getElem_append_left (by simpa using hk)]
      simp
    exact (e ▸ this : _)
  · have := hR (L₁ + 1 + L₂) (by omega)
    have e : (compositeWord ξ₁ ξ₂ L₁ L₂ d₂)[L₁ + 1 + L₂]'(by omega) =
        closeVal (chan ξ₂ L₂) (d₂ - tailSum ξ₂ L₂) := by
      simp only [compositeWord]
      rw [List.getElem_append_right (by simp; omega)]
      simp only [List.length_map, List.length_range, show L₁ + 1 + L₂ - L₁ = L₂ + 1 by omega,
        List.getElem_cons_succ]
      rw [List.getElem_append_right (by simp)]
      simp
    exact (e ▸ this : _)

theorem boundarySharpness_proof : boundarySharpness := by
  intro ξ₁ h₁ ξ₂ h₂ L₁ hL₁ d₂ hd₂
  have g₁ := germ_sys ξ₁ h₁
  have g₂ := germ_sys ξ₂ h₂
  refine ⟨stops_exists g₂ hd₂, fun L₂ hL₂ => ?_⟩
  have hrest : 1 ≤ d₂ - tailSum ξ₂ L₂ := by have := hL₂.1; omega
  have hV1 := (L93.claim.1) 3 1 (by decide) (by decide) _
    (compositeWord_pos g₁ g₂ hL₁ hrest)
  refine ⟨hV1, fun n hn hR => ?_⟩
  obtain ⟨hU1, hU2, hU3, hU4⟩ := compositeWord_realizes hR
  have hfd : FirstDiv n ξ₁ L₁ := ⟨hU1, by rw [hU2]; omega⟩
  have e₁ := halv_eq_tailSum hU1
  have hdep := depth_of_firstDiv g₁ hn hfd
  rw [hU2, e₁] at hdep
  have hm : Odd (orbitPt n (L₁ + 1)) := orbit_odd hn _
  have hag : ∀ j < L₂, vOrb (orbitPt n (L₁ + 1)) j = chan ξ₂ j := by
    intro j hj; rw [vOrb_add]; exact hU3 j hj
  have hne : vOrb (orbitPt n (L₁ + 1)) L₂ ≠ chan ξ₂ L₂ := by
    rw [vOrb_add, hU4]
    have := hL₂.2
    rw [tailSum_succ] at this
    unfold closeVal; split_ifs <;> omega
  have hdep2 := depth_of_firstDiv g₂ hm ⟨hag, hne⟩
  rw [halv_eq_tailSum hag, vOrb_add, hU4] at hdep2
  refine ⟨?_, ⟨hU1, by rw [hU2]; omega⟩, ?_, ?_⟩
  · rw [hdep]; congr 2; simp
  · rw [halv_succ, e₁, hU2]
  · have h3 := hL₂.1
    have h4 := hL₂.2
    rw [tailSum_succ] at h4
    have key : tailSum ξ₂ L₂ + min (closeVal (chan ξ₂ L₂) (d₂ - tailSum ξ₂ L₂)) (chan ξ₂ L₂) =
        d₂ := by
      unfold closeVal; split_ifs <;> omega
    rw [hdep2, key]


theorem fixedPointOvershoot_proof : fixedPointOvershoot := by
  intro n hn d hd k hk
  have g : Germ (-1 : ℚ) := germ_sys (-1) (by simp [sysPoints])
  have hd' : v2 ((n : ℚ) - (-1 : ℚ)) = d := hd
  have h := (lockIn_proof (-1) g n hn d (one_le_depth g hn hd') hd').2.1 k hk
  have hc := germSystem_proof.2.1 k
  have hpos := vOrb_pos hn k
  have hne := hk.2
  rw [hc] at hne h
  omega

/-! ### (iv) The episode budget -/

theorem consumed_eq_halv (n₀ : ℤ) (E : Episode) :
    consumed n₀ E = halv (orbitPt n₀ E.s) E.len := by
  unfold consumed halv
  exact Finset.sum_congr rfl (fun j _ => (vOrb_add n₀ E.s j).symm)

theorem episode_charge {n₀ : ℤ} (hn : Odd n₀) {E : Episode} (hE : IsEpisode n₀ E) :
    E.r ≤ hMax ∧ E.d - E.r ≤ consumed n₀ E := by
  obtain ⟨hξ, hd2, hd, hex⟩ := hE
  have g := germ_sys E.ξ hξ
  have hm : Odd (orbitPt n₀ E.s) := orbit_odd hn _
  rw [consumed_eq_halv]
  rcases hex with ⟨hr, m, hlen, hag, hne⟩ | ⟨hr, hag, hv, ξ', hξ', hne, hH⟩
  · refine ⟨by omega, ?_⟩
    have hfd : FirstDiv (orbitPt n₀ E.s) E.ξ m :=
      ⟨fun j hj => by rw [vOrb_add]; exact hag j hj, by rw [vOrb_add]; exact hne⟩
    have := (lockIn_proof E.ξ g _ hm E.d (by omega) hd).2.1 m hfd
    rw [hlen]
    omega
  · have hag' : ∀ j < E.len, vOrb (orbitPt n₀ E.s) j = chan E.ξ j :=
      fun j hj => by rw [vOrb_add]; exact hag j hj
    obtain ⟨h1, h2, h3⟩ := lock_residual g hm hd E.len hag'
    rw [orbitPt_add] at h1 h2
    obtain ⟨_, hp⟩ := (v2_eq_nat_iff ((seqData g hm).diff_Z2 E.len)).1 (by
      rw [← orbitPt_add] at hv; exact hv)
    refine ⟨le_hMax (flow_sys hξ E.len) hξ' (Ne.symm hne) hH, ?_⟩
    rw [orbitPt_add] at hp
    have : (E.r : ℤ) + halv (orbitPt n₀ E.s) E.len = E.d := by
      rw [← hp]; exact h2
    omega

theorem sum_consumed_le {n₀ : ℤ} (K N : ℕ) (E : Fin N → Episode)
    (hK : ∀ i, (E i).s + (E i).len ≤ K)
    (hdisj : ∀ i j, i ≠ j → Disjoint (Finset.Ico (E i).s ((E i).s + (E i).len))
      (Finset.Ico (E j).s ((E j).s + (E j).len))) :
    ∑ i, consumed n₀ (E i) ≤ halv n₀ K := by
  have h1 : ∀ i, consumed n₀ (E i) =
      ∑ j ∈ Finset.Ico (E i).s ((E i).s + (E i).len), vOrb n₀ j := by
    intro i
    rw [Finset.sum_Ico_eq_sum_range]
    simp [consumed]
  simp_rw [h1]
  rw [← Finset.sum_biUnion (s := Finset.univ)
    (t := fun i => Finset.Ico (E i).s ((E i).s + (E i).len))
    (f := vOrb n₀) (fun i _ j _ hij => hdisj i j hij)]
  unfold halv
  refine Finset.sum_le_sum_of_subset ?_
  intro j hj
  simp only [Finset.mem_biUnion, Finset.mem_univ, true_and, Finset.mem_Ico] at hj
  obtain ⟨i, hi1, hi2⟩ := hj
  have := hK i
  exact Finset.mem_range.2 (by omega)

theorem chargeInequality_proof : chargeInequality := by
  intro n₀ _ hn K N E hE hK hdisj
  refine ⟨fun i => (episode_charge hn (hE i)).1, ?_, sum_consumed_le K N E hK hdisj⟩
  exact Finset.sum_le_sum (fun i _ => (episode_charge hn (hE i)).2)

theorem orbit_pos {n₀ : ℤ} (hn : 0 < n₀) (k : ℕ) : 0 < orbitPt n₀ k :=
  L93.iterate_syr_pos (by norm_num) (by norm_num) hn k

theorem cap_aux {n₀ : ℤ} (hn : Odd n₀) (hp : 0 < n₀) :
    ∀ K, (2 : ℤ) ^ halv n₀ K * orbitPt n₀ K ≤ 4 ^ K * n₀
  | 0 => by simp [halv, orbitPt]
  | K + 1 => by
    have h1 := orbit_step hn K
    have h2 := cap_aux hn hp K
    have hx := orbit_pos hp K
    have h3 : (2 : ℤ) ^ halv n₀ (K + 1) * orbitPt n₀ (K + 1) =
        2 ^ halv n₀ K * (3 * orbitPt n₀ K + 1) := by
      rw [halv_succ, pow_add, mul_assoc, ← h1]
    rw [h3, pow_succ]
    have h4 : (0 : ℤ) < 2 ^ halv n₀ K := by positivity
    nlinarith

theorem prefixCap_proof : prefixCap := by
  intro n₀ hp hn K
  have h1 : (2 : ℤ) ^ halv n₀ K ≤ 4 ^ K * n₀ := by
    have h2 := cap_aux hn hp K
    have hx := orbit_pos hp K
    have h4 : (0 : ℤ) < 2 ^ halv n₀ K := by positivity
    nlinarith
  refine ⟨h1, ?_⟩
  have h5 : (2 : ℝ) ^ halv n₀ K ≤ 4 ^ K * (n₀ : ℝ) := by exact_mod_cast h1
  have hn0 : (0 : ℝ) < n₀ := by exact_mod_cast hp
  have h6 := (Real.logb_le_logb (b := 2) (by norm_num) (by positivity) (by positivity)).2 h5
  rw [Real.logb_mul (by positivity) hn0.ne', Real.logb_pow, Real.logb_pow] at h6
  have h4 : Real.logb 2 (4 : ℝ) = 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
    norm_num
  rw [h4, Real.logb_self_eq_one (by norm_num)] at h6
  push_cast
  linarith

theorem halvBetween_eq (n : ℤ) (s K : ℕ) :
    halvBetween n s (s + K) = halv (orbitPt n s) K := by
  unfold halvBetween halv
  rw [Finset.sum_Ico_eq_sum_range, Nat.add_sub_cancel_left]
  exact Finset.sum_congr rfl (fun j _ => (vOrb_add n s j).symm)

theorem windowCap_proof : windowCap := by
  intro n₀ hp hn s K
  rw [halvBetween_eq]
  exact (prefixCap_proof (orbitPt n₀ s) (orbit_pos hp s) (orbit_odd hn s) K).1

/-! #### The window counterexample on the orbit of 27 -/

theorem orbitPt_zero (n : ℤ) : orbitPt n 0 = n := rfl

theorem orbit_step_eq {n y : ℤ} {k : ℕ} {v : ℕ} {x : ℤ} (hx : orbitPt n k = x)
    (h : 2 ^ v * y = 3 * x + 1) (hy : Odd y) :
    orbitPt n (k + 1) = y ∧ vOrb n k = v := by
  have := L93.stepZ_of (a := 3) (b := 1) (n := x) (m := y) (k := v) h hy
  refine ⟨by rw [orbitPt_succ, hx]; exact this.2, ?_⟩
  unfold vOrb; rw [hx]; exact this.1

theorem o1v : orbitPt 27 1 = 41 ∧ vOrb 27 0 = 1 :=
  orbit_step_eq (orbitPt_zero 27) (by norm_num) (by decide)

theorem o1 : orbitPt 27 1 = 41 := (o1v).1

theorem o2v : orbitPt 27 2 = 31 ∧ vOrb 27 1 = 2 :=
  orbit_step_eq o1 (by norm_num) (by decide)

theorem o2 : orbitPt 27 2 = 31 := (o2v).1

theorem o3v : orbitPt 27 3 = 47 ∧ vOrb 27 2 = 1 :=
  orbit_step_eq o2 (by norm_num) (by decide)

theorem o3 : orbitPt 27 3 = 47 := (o3v).1

theorem o4v : orbitPt 27 4 = 71 ∧ vOrb 27 3 = 1 :=
  orbit_step_eq o3 (by norm_num) (by decide)

theorem o4 : orbitPt 27 4 = 71 := (o4v).1

theorem o5v : orbitPt 27 5 = 107 ∧ vOrb 27 4 = 1 :=
  orbit_step_eq o4 (by norm_num) (by decide)

theorem o5 : orbitPt 27 5 = 107 := (o5v).1

theorem o6v : orbitPt 27 6 = 161 ∧ vOrb 27 5 = 1 :=
  orbit_step_eq o5 (by norm_num) (by decide)

theorem o6 : orbitPt 27 6 = 161 := (o6v).1

theorem o7v : orbitPt 27 7 = 121 ∧ vOrb 27 6 = 2 :=
  orbit_step_eq o6 (by norm_num) (by decide)

theorem o7 : orbitPt 27 7 = 121 := (o7v).1

theorem o8v : orbitPt 27 8 = 91 ∧ vOrb 27 7 = 2 :=
  orbit_step_eq o7 (by norm_num) (by decide)

theorem o8 : orbitPt 27 8 = 91 := (o8v).1

theorem o9v : orbitPt 27 9 = 137 ∧ vOrb 27 8 = 1 :=
  orbit_step_eq o8 (by norm_num) (by decide)

theorem o9 : orbitPt 27 9 = 137 := (o9v).1

theorem o10v : orbitPt 27 10 = 103 ∧ vOrb 27 9 = 2 :=
  orbit_step_eq o9 (by norm_num) (by decide)

theorem o10 : orbitPt 27 10 = 103 := (o10v).1

theorem o11v : orbitPt 27 11 = 155 ∧ vOrb 27 10 = 1 :=
  orbit_step_eq o10 (by norm_num) (by decide)

theorem o11 : orbitPt 27 11 = 155 := (o11v).1

theorem o12v : orbitPt 27 12 = 233 ∧ vOrb 27 11 = 1 :=
  orbit_step_eq o11 (by norm_num) (by decide)

theorem o12 : orbitPt 27 12 = 233 := (o12v).1

theorem o13v : orbitPt 27 13 = 175 ∧ vOrb 27 12 = 2 :=
  orbit_step_eq o12 (by norm_num) (by decide)

theorem o13 : orbitPt 27 13 = 175 := (o13v).1

theorem o14v : orbitPt 27 14 = 263 ∧ vOrb 27 13 = 1 :=
  orbit_step_eq o13 (by norm_num) (by decide)

theorem o14 : orbitPt 27 14 = 263 := (o14v).1

theorem o15v : orbitPt 27 15 = 395 ∧ vOrb 27 14 = 1 :=
  orbit_step_eq o14 (by norm_num) (by decide)

theorem o15 : orbitPt 27 15 = 395 := (o15v).1

theorem o16v : orbitPt 27 16 = 593 ∧ vOrb 27 15 = 1 :=
  orbit_step_eq o15 (by norm_num) (by decide)

theorem o16 : orbitPt 27 16 = 593 := (o16v).1

theorem o17v : orbitPt 27 17 = 445 ∧ vOrb 27 16 = 2 :=
  orbit_step_eq o16 (by norm_num) (by decide)

theorem o17 : orbitPt 27 17 = 445 := (o17v).1

theorem o18v : orbitPt 27 18 = 167 ∧ vOrb 27 17 = 3 :=
  orbit_step_eq o17 (by norm_num) (by decide)

theorem o18 : orbitPt 27 18 = 167 := (o18v).1

theorem o19v : orbitPt 27 19 = 251 ∧ vOrb 27 18 = 1 :=
  orbit_step_eq o18 (by norm_num) (by decide)

theorem o19 : orbitPt 27 19 = 251 := (o19v).1

theorem o20v : orbitPt 27 20 = 377 ∧ vOrb 27 19 = 1 :=
  orbit_step_eq o19 (by norm_num) (by decide)

theorem o20 : orbitPt 27 20 = 377 := (o20v).1

theorem o21v : orbitPt 27 21 = 283 ∧ vOrb 27 20 = 2 :=
  orbit_step_eq o20 (by norm_num) (by decide)

theorem o21 : orbitPt 27 21 = 283 := (o21v).1

theorem o22v : orbitPt 27 22 = 425 ∧ vOrb 27 21 = 1 :=
  orbit_step_eq o21 (by norm_num) (by decide)

theorem o22 : orbitPt 27 22 = 425 := (o22v).1

theorem o23v : orbitPt 27 23 = 319 ∧ vOrb 27 22 = 2 :=
  orbit_step_eq o22 (by norm_num) (by decide)

theorem o23 : orbitPt 27 23 = 319 := (o23v).1

theorem o24v : orbitPt 27 24 = 479 ∧ vOrb 27 23 = 1 :=
  orbit_step_eq o23 (by norm_num) (by decide)

theorem o24 : orbitPt 27 24 = 479 := (o24v).1

theorem o25v : orbitPt 27 25 = 719 ∧ vOrb 27 24 = 1 :=
  orbit_step_eq o24 (by norm_num) (by decide)

theorem o25 : orbitPt 27 25 = 719 := (o25v).1

theorem o26v : orbitPt 27 26 = 1079 ∧ vOrb 27 25 = 1 :=
  orbit_step_eq o25 (by norm_num) (by decide)

theorem o26 : orbitPt 27 26 = 1079 := (o26v).1

theorem o27v : orbitPt 27 27 = 1619 ∧ vOrb 27 26 = 1 :=
  orbit_step_eq o26 (by norm_num) (by decide)

theorem o27 : orbitPt 27 27 = 1619 := (o27v).1

theorem o28v : orbitPt 27 28 = 2429 ∧ vOrb 27 27 = 1 :=
  orbit_step_eq o27 (by norm_num) (by decide)

theorem o28 : orbitPt 27 28 = 2429 := (o28v).1

theorem o29v : orbitPt 27 29 = 911 ∧ vOrb 27 28 = 3 :=
  orbit_step_eq o28 (by norm_num) (by decide)

theorem o29 : orbitPt 27 29 = 911 := (o29v).1

theorem o30v : orbitPt 27 30 = 1367 ∧ vOrb 27 29 = 1 :=
  orbit_step_eq o29 (by norm_num) (by decide)

theorem o30 : orbitPt 27 30 = 1367 := (o30v).1

theorem o31v : orbitPt 27 31 = 2051 ∧ vOrb 27 30 = 1 :=
  orbit_step_eq o30 (by norm_num) (by decide)

theorem o31 : orbitPt 27 31 = 2051 := (o31v).1

theorem o32v : orbitPt 27 32 = 3077 ∧ vOrb 27 31 = 1 :=
  orbit_step_eq o31 (by norm_num) (by decide)

theorem o32 : orbitPt 27 32 = 3077 := (o32v).1

theorem o33v : orbitPt 27 33 = 577 ∧ vOrb 27 32 = 4 :=
  orbit_step_eq o32 (by norm_num) (by decide)

theorem o33 : orbitPt 27 33 = 577 := (o33v).1

theorem o34v : orbitPt 27 34 = 433 ∧ vOrb 27 33 = 2 :=
  orbit_step_eq o33 (by norm_num) (by decide)

theorem o34 : orbitPt 27 34 = 433 := (o34v).1

theorem o35v : orbitPt 27 35 = 325 ∧ vOrb 27 34 = 2 :=
  orbit_step_eq o34 (by norm_num) (by decide)

theorem o35 : orbitPt 27 35 = 325 := (o35v).1

theorem o36v : orbitPt 27 36 = 61 ∧ vOrb 27 35 = 4 :=
  orbit_step_eq o35 (by norm_num) (by decide)

theorem o36 : orbitPt 27 36 = 61 := (o36v).1

theorem o37v : orbitPt 27 37 = 23 ∧ vOrb 27 36 = 3 :=
  orbit_step_eq o36 (by norm_num) (by decide)

theorem o37 : orbitPt 27 37 = 23 := (o37v).1

theorem o38v : orbitPt 27 38 = 35 ∧ vOrb 27 37 = 1 :=
  orbit_step_eq o37 (by norm_num) (by decide)

theorem o38 : orbitPt 27 38 = 35 := (o38v).1

theorem o39v : orbitPt 27 39 = 53 ∧ vOrb 27 38 = 1 :=
  orbit_step_eq o38 (by norm_num) (by decide)

theorem o39 : orbitPt 27 39 = 53 := (o39v).1

theorem o40v : orbitPt 27 40 = 5 ∧ vOrb 27 39 = 5 :=
  orbit_step_eq o39 (by norm_num) (by decide)

theorem o40 : orbitPt 27 40 = 5 := (o40v).1

theorem o41v : orbitPt 27 41 = 1 ∧ vOrb 27 40 = 4 :=
  orbit_step_eq o40 (by norm_num) (by decide)

theorem o41 : orbitPt 27 41 = 1 := (o41v).1

theorem windowCounterexample_proof : windowCounterexample := by
  refine ⟨27, by norm_num, by decide, 32, 9, ?_⟩
  have e : halvBetween 27 32 (32 + 9) = 26 := by
    unfold halvBetween
    rw [Finset.sum_Ico_eq_sum_range]
    simp [Finset.sum_range_succ, (o33v).2, (o34v).2, (o35v).2, (o36v).2, (o37v).2, (o38v).2,
      (o39v).2, (o40v).2, (o41v).2]
  rw [e]
  norm_num


/-- **L112 (germ channel lock-in).** -/
theorem claim : statement :=
  ⟨germSystem_proof, heightSpectrum_proof, lockIn_proof, heightCap_proof,
    boundarySharpness_proof, fixedPointOvershoot_proof, nontrivialSlots_proof,
    chargeInequality_proof, prefixCap_proof, windowCap_proof, windowCounterexample_proof⟩

end Collatz.L112
