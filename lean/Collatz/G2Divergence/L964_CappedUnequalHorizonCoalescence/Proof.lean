/-
Collatz/G2Divergence/L964_CappedUnequalHorizonCoalescence/Proof.lean -- proof of
claim L964.

Wiki claim: wiki/theory/g2_divergence/L964_capped_unequal_horizon_coalescence
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Constants: `d > 0` from `2^(B+1) < 3^B` at `B ≥ 2`, `a > 0`, `d` odd
  and prime to three (`runD_pos`, `runA_pos`, `runD_odd`,
  `isCoprime_two_runD`, `isCoprime_three_runD`).
* Exact maximal-run coordinates: the guard data `d x + a = 2^(B+1) V`
  forces `x + 1 = 2^B w` with `w` odd (`start_shape`); the odd run
  `T^i(x) + 1 = 3^i 2^(B-i) w` (`run_iter`) gives one actual block
  `1^B 0` with depths `B, ..., 0` and `d F_B(x) + a = 3^B V`
  (`block_step`, `start_guard`); iterating gives (2) for `t` blocks
  (`blocks`), and `halvings` gives the final `0^e`.
* Compatible congruences: `v_3(4^(3^t) - 1) ≥ t + 1`
  (`three_pow_dvd_four_pow_sub_one`) makes `h` an integer
  (`integralH_holds`, `tailH_spec`); `9^6 > 2^19` drives
  `2^(6B+7) < 3^(6B)` and the gain at `j = 6e` (`sixESuffices_holds`);
  explicit Bezout combinations over the pairwise coprime moduli give the
  one solution class (`oneClass_holds`), and its large members have
  `A ≥ 1` (`unbounded_holds`).
* The three positive integers: integrality of `n`, `y`, `A`, `m` and
  identity (3) `3^(B(r+j)) A = 2^e d y + a` (`coal_identities`, with
  `runD_dvd_pow_sub` for `3^B = 2^(B+1) mod d`); `0 < y`, `1 < m` and
  the strict gain comparison (4) `m < n` (`coal_sizes`).
* The two actual capped paths: (2) with `V = U`, `t = r` from `n` to
  `y`, and with `V = A`, `t = r + j` from `m` to `2^e y` followed by
  `e` halvings; `U = 0 mod 2^S` with `S ≥ B + 1` puts the endpoint `y`
  at depth `B` (`coalescence_holds`).
* The progression: solutions are one class modulo `M`, the admissible
  ones are an upward-closed set of its members above the least
  nonnegative representative, and a step `M` in `U` is a step
  `2^(H+S) 3^(Bj)` in `n` (`progressionTail_holds`).
* `claim` composes these parts.
-/
import Collatz.G2Divergence.L964_CappedUnequalHorizonCoalescence.Statement
import Mathlib

namespace Collatz.L964

/-! Constants -/

theorem two_pow_succ_lt_three_pow {B : ℕ} (hB : 2 ≤ B) : 2 ^ (B + 1) < 3 ^ B := by
  induction B, hB using Nat.le_induction with
  | base => norm_num
  | succ B _ ih => rw [pow_succ, pow_succ 3]; omega

theorem runD_pos {B : ℕ} (hB : 2 ≤ B) : 0 < runD B := by
  have := two_pow_succ_lt_three_pow hB
  unfold runD
  have : ((2 : ℕ) ^ (B + 1) : ℤ) < ((3 : ℕ) ^ B : ℤ) := by exact_mod_cast this
  push_cast at this
  linarith

theorem runA_pos {B : ℕ} (hB : 1 ≤ B) : 0 < runA B := by
  have : 2 ^ B < 3 ^ B := Nat.pow_lt_pow_left (by norm_num) (by omega)
  unfold runA
  have : ((2 : ℕ) ^ B : ℤ) < ((3 : ℕ) ^ B : ℤ) := by exact_mod_cast this
  push_cast at this
  linarith

theorem runD_odd (B : ℕ) : Odd (runD B) := by
  unfold runD
  exact (Odd.pow (by decide : Odd (3 : ℤ))).sub_even
    ((even_two : Even (2 : ℤ)).pow_of_ne_zero (by omega))

theorem isCoprime_two_runD (B : ℕ) : IsCoprime (2 : ℤ) (runD B) := by
  obtain ⟨k, hk⟩ := runD_odd B
  exact ⟨-k, 1, by rw [hk]; ring⟩

theorem not_three_dvd_runD {B : ℕ} (hB : 1 ≤ B) : ¬ (3 : ℤ) ∣ runD B := by
  intro h
  have h3 : (3 : ℤ) ∣ 3 ^ B := dvd_pow_self 3 (by omega)
  have : (3 : ℤ) ∣ 2 ^ (B + 1) := by
    have := dvd_sub h3 h
    unfold runD at this
    simpa using this
  have := Int.prime_three.dvd_of_dvd_pow this
  omega

theorem isCoprime_three_runD {B : ℕ} (hB : 1 ≤ B) : IsCoprime (3 : ℤ) (runD B) :=
  (Int.prime_three.irreducible.coprime_iff_not_dvd).mpr (not_three_dvd_runD hB)

/-! Word calculus -/

theorem word_zero (x : ℕ) : word x 0 = [] := by simp [word]

theorem word_succ (x j : ℕ) : word x (j + 1) = (x % 2) :: word (collatzT x) j := by
  simp only [word, List.range_succ_eq_map, List.map_cons, List.map_map]
  refine congrArg₂ _ (by simp [parityVec]) ?_
  apply List.map_congr_left
  intro i _
  simp [parityVec, Function.iterate_succ_apply]

theorem word_add (x p q : ℕ) : word x (p + q) = word x p ++ word (collatzT^[p] x) q := by
  induction p generalizing x with
  | zero => simp [word_zero]
  | succ p ih =>
    rw [show p + 1 + q = (p + q) + 1 by omega, word_succ, word_succ, ih,
      Function.iterate_succ_apply]
    rfl

/-! One maximal-run block -/

theorem val_two_pow_mul_le {k B q : ℕ} (hq : Odd q) (hk : k ≤ B) :
    padicValNat 2 (2 ^ k * q) ≤ B := by
  have hq0 : q ≠ 0 := by rcases hq with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ q := by have := Nat.odd_iff.mp hq; omega
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hq0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, add_zero]
  exact hk

theorem run_iter (B w x : ℕ) (hx : x + 1 = 2 ^ B * w) :
    ∀ i ≤ B, collatzT^[i] x + 1 = 3 ^ i * 2 ^ (B - i) * w := by
  intro i
  induction i with
  | zero => intro _; simp [hx]
  | succ i ih =>
    intro hi
    have hz := ih (by omega)
    rw [Function.iterate_succ_apply']
    have h2 : 2 ^ (B - i) = 2 * 2 ^ (B - (i + 1)) := by
      rw [← pow_succ']; congr 1; omega
    set z := collatzT^[i] x
    set P := 3 ^ i * 2 ^ (B - (i + 1)) * w with hP
    have hzP : z + 1 = 2 * P := by rw [hz, h2, hP]; ring
    rw [collatzT_of_odd (by omega)]
    have : (3 * z + 1) / 2 + 1 = 3 * P := by omega
    rw [this, hP]; ring

theorem start_shape {B : ℕ} (x : ℕ) (V : ℤ)
    (h : runD B * x + runA B = 2 ^ (B + 1) * V) :
    ∃ w : ℕ, x + 1 = 2 ^ B * w ∧ Odd w := by
  have e1 : (x + 1 : ℤ) * runD B = 2 ^ B * (2 * V - 1) := by
    unfold runD runA at *; linear_combination h
  have cop : IsCoprime ((2 : ℤ) ^ B) (runD B) := (isCoprime_two_runD B).pow_left
  obtain ⟨w, hw⟩ := cop.dvd_of_dvd_mul_right ⟨_, e1⟩
  have hw0 : 0 ≤ w := by
    have : 0 ≤ (2 : ℤ) ^ B * w := by rw [← hw]; positivity
    exact (mul_nonneg_iff_of_pos_left (by positivity)).mp this
  lift w to ℕ using hw0
  refine ⟨w, by exact_mod_cast hw, ?_⟩
  have e2 : runD B * w = 2 * V - 1 := by
    have : (2 : ℤ) ^ B * (runD B * w) = 2 ^ B * (2 * V - 1) := by rw [← e1, hw]; ring
    exact mul_left_cancel₀ (by positivity) this
  have : Odd (runD B * (w : ℤ)) := by rw [e2]; exact ⟨V - 1, by ring⟩
  exact (Int.odd_coe_nat w).mp (Int.odd_mul.mp this).2

/-- One actual block `1^B 0`: the guard data `d x + a = 2^(B+1) V` gives
the next block start `F_B(x)` with `d F_B(x) + a = 3^B V`, the actual
word `1^B 0`, and depth at most `B` at each of its `B + 1` vertices. -/
theorem block_step {B : ℕ} (x : ℕ) (V : ℤ) (h : runD B * x + runA B = 2 ^ (B + 1) * V) :
    runD B * (collatzT^[B + 1] x : ℕ) + runA B = 3 ^ B * V ∧ word x (B + 1) = block B ∧
      ∀ i < B + 1, padicValNat 2 (collatzT^[i] x + 1) ≤ B := by
  obtain ⟨w, hxw, hw⟩ := start_shape x V h
  have hit := run_iter B w x hxw
  have hB' := hit B le_rfl
  rw [Nat.sub_self, pow_zero, mul_one] at hB'
  have hodd : (3 ^ B * w) % 2 = 1 := Nat.odd_iff.mp ((Odd.pow (by decide)).mul hw)
  have hev : collatzT^[B] x % 2 = 0 := by omega
  have hF : collatzT^[B + 1] x = collatzT^[B] x / 2 := by
    rw [Function.iterate_succ_apply', collatzT_of_even hev]
  refine ⟨?_, ?_, ?_⟩
  · set F := collatzT^[B + 1] x
    have h2F : (2 : ℤ) * F + 1 = 3 ^ B * w := by
      have : 2 * F + 1 = 3 ^ B * w := by omega
      exact_mod_cast this
    have hF2 : (2 : ℤ) ^ (B + 1) * F = 3 ^ B * x + runA B := by
      have hxw' : (x : ℤ) + 1 = 2 ^ B * w := by exact_mod_cast hxw
      unfold runA
      linear_combination 2 ^ B * h2F - 3 ^ B * hxw'
    apply mul_left_cancel₀ (pow_ne_zero (B + 1) (two_ne_zero : (2 : ℤ) ≠ 0))
    unfold runD at h hF2 ⊢
    linear_combination (3 ^ B - 2 ^ (B + 1) : ℤ) * hF2 + 3 ^ B * h
  · unfold word block
    rw [List.range_succ, List.map_append, List.map_singleton]
    congr 1
    · refine List.eq_replicate_iff.mpr ⟨by simp, fun b hb => ?_⟩
      obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hb
      have hi' := List.mem_range.mp hi
      have h2 : 2 ^ (B - i) = 2 * 2 ^ (B - (i + 1)) := by
        rw [← pow_succ']; congr 1; omega
      have := hit i hi'.le
      rw [h2] at this
      unfold parityVec
      have : collatzT^[i] x + 1 = 2 * (3 ^ i * 2 ^ (B - (i + 1)) * w) := by rw [this]; ring
      omega
    · simp [parityVec, hev]
  · intro i hi
    rw [hit i (by omega), show 3 ^ i * 2 ^ (B - i) * w = 2 ^ (B - i) * (3 ^ i * w) by ring]
    exact val_two_pow_mul_le ((Odd.pow (by decide)).mul hw) (by omega)

theorem start_guard {B : ℕ} (x : ℕ) (V : ℤ) (h : runD B * x + runA B = 2 ^ (B + 1) * V) :
    padicValNat 2 (x + 1) ≤ B := by
  simpa using (block_step x V h).2.2 0 (by omega)

/-- `t` actual blocks: `d x + a = 2^((B+1)t) V` gives
`d T^((B+1)t)(x) + a = 3^(Bt) V`, the word `(1^B 0)^t`, and the depth
guard before the end. -/
theorem blocks {B : ℕ} : ∀ (t x : ℕ) (V : ℤ), runD B * x + runA B = 2 ^ ((B + 1) * t) * V →
    runD B * (collatzT^[(B + 1) * t] x : ℕ) + runA B = 3 ^ (B * t) * V ∧
      word x ((B + 1) * t) = (List.replicate t (block B)).flatten ∧
      ∀ i < (B + 1) * t, padicValNat 2 (collatzT^[i] x + 1) ≤ B := by
  intro t
  induction t with
  | zero => intro x V h; simpa [word_zero] using h
  | succ t ih =>
    intro x V h
    have h1 : runD B * x + runA B = 2 ^ (B + 1) * (2 ^ ((B + 1) * t) * V) := by
      rw [h]; ring
    obtain ⟨hF, hw, hg⟩ := block_step x _ h1
    obtain ⟨hF', hw', hg'⟩ := ih (collatzT^[B + 1] x) (3 ^ B * V) (by rw [hF]; ring)
    refine ⟨?_, ?_, ?_⟩
    · rw [show (B + 1) * (t + 1) = (B + 1) * t + (B + 1) by ring, Function.iterate_add_apply,
        hF']
      ring
    · rw [show (B + 1) * (t + 1) = (B + 1) + (B + 1) * t by ring, word_add, hw, hw',
        List.replicate_succ, List.flatten_cons]
    · intro i hi
      by_cases hiB : i < B + 1
      · exact hg i hiB
      · obtain ⟨k, rfl⟩ : ∃ k, i = k + (B + 1) := ⟨i - (B + 1), by omega⟩
        rw [Function.iterate_add_apply]
        exact hg' k (by rw [mul_add] at hi; omega)

/-- `e` final halvings from `2^e y` to `y`: word `0^e`, every vertex
before `y` even, so depth zero. -/
theorem halvings (B y : ℕ) : ∀ k : ℕ, collatzT^[k] (2 ^ k * y) = y ∧
    word (2 ^ k * y) k = List.replicate k 0 ∧
    ∀ i < k, padicValNat 2 (collatzT^[i] (2 ^ k * y) + 1) ≤ B := by
  intro k
  induction k with
  | zero => simp [word_zero]
  | succ k ih =>
    have h2 : 2 ^ (k + 1) * y = 2 * (2 ^ k * y) := by ring
    have hev : 2 ^ (k + 1) * y % 2 = 0 := by rw [h2]; omega
    have hT : collatzT (2 ^ (k + 1) * y) = 2 ^ k * y := by
      rw [collatzT_of_even hev, h2]; omega
    obtain ⟨h1, h2, h3⟩ := ih
    refine ⟨?_, ?_, ?_⟩
    · rw [Function.iterate_succ_apply, hT, h1]
    · rw [word_succ, hT, h2, hev, List.replicate_succ]
    · intro i hi
      rcases i with _ | i
      · rw [Function.iterate_zero_apply, padicValNat.eq_zero_of_not_dvd (by omega)]
        omega
      · rw [Function.iterate_succ_apply, hT]
        exact h3 i (by omega)

/-! The integer `h` and the gain at `j = 6e` -/

theorem three_pow_dvd_four_pow_sub_one (t : ℕ) : (3 : ℤ) ^ (t + 1) ∣ 4 ^ 3 ^ t - 1 := by
  induction t with
  | zero => norm_num
  | succ t ih =>
    obtain ⟨c, hc⟩ := ih
    have hx : (4 : ℤ) ^ 3 ^ t = 1 + 3 ^ (t + 1) * c := by linarith
    refine ⟨c * (1 + 3 ^ (t + 1) * c + 3 ^ (2 * t + 1) * c ^ 2), ?_⟩
    rw [pow_succ 3 t, pow_mul, hx]
    ring

theorem integralH_holds {B r : ℕ} (hB : 1 ≤ B) (hr : 1 ≤ r) : integralH B r := by
  have hK : runOdd B r - 1 + 1 = runOdd B r := by
    unfold runOdd; have := Nat.mul_le_mul hB hr; omega
  unfold integralH
  apply Dvd.dvd.mul_left
  have := three_pow_dvd_four_pow_sub_one (runOdd B r - 1)
  rw [hK] at this
  unfold tailE
  rw [pow_mul]
  norm_num
  exact this

theorem tailH_spec {B r : ℕ} (hB : 1 ≤ B) (hr : 1 ≤ r) :
    3 ^ runOdd B r * tailH B r = runA B * (2 ^ tailE B r - 1) :=
  Int.mul_ediv_cancel' (integralH_holds hB hr)

theorem tailH_nonneg {B r : ℕ} (hB : 1 ≤ B) : 0 ≤ tailH B r := by
  unfold tailH
  apply Int.ediv_nonneg _ (by positivity)
  have := (runA_pos hB).le
  have : (1 : ℤ) ≤ 2 ^ tailE B r := one_le_pow₀ (by norm_num)
  nlinarith

theorem tailE_pos (B r : ℕ) : 0 < tailE B r := by unfold tailE; positivity

theorem two_pow_lt_three_pow_six {B : ℕ} (hB : 2 ≤ B) : 2 ^ (6 * B + 7) < 3 ^ (6 * B) := by
  induction B, hB using Nat.le_induction with
  | base => norm_num
  | succ B _ ih =>
    rw [show 6 * (B + 1) + 7 = (6 * B + 7) + 6 by ring, pow_add,
      show 6 * (B + 1) = 6 * B + 6 by ring, pow_add 3]
    norm_num
    omega

theorem sixESuffices_holds {B : ℕ} (r : ℕ) (hB : 2 ≤ B) : sixESuffices B r := by
  have he := tailE_pos B r
  refine ⟨by omega, ?_⟩
  unfold Gain
  rw [show tailE B r + (B + 1) * (6 * tailE B r) = (6 * B + 7) * tailE B r by ring,
    show B * (6 * tailE B r) = 6 * B * tailE B r by ring, pow_mul, pow_mul]
  exact Nat.pow_lt_pow_left (two_pow_lt_three_pow_six hB) (by omega)

/-! The three congruences -/

theorem modEq_iff_dvd' {n a b : ℤ} : a ≡ b [ZMOD n] ↔ n ∣ a - b :=
  ⟨fun h => Int.modEq_iff_dvd.mp h.symm, fun h => (Int.modEq_iff_dvd.mpr h).symm⟩

theorem solution_iff {B r S j : ℕ} (U : ℤ) :
    IsSolution B r S j U ↔ (2 : ℤ) ^ S ∣ U ∧ runD B ∣ 2 ^ horizon B r * U - runA B ∧
      (3 : ℤ) ^ (B * j) ∣ 2 ^ tailE B r * U - tailH B r := by
  unfold IsSolution
  rw [modEq_iff_dvd', modEq_iff_dvd', modEq_iff_dvd', sub_zero]

theorem isCoprime_two_three : IsCoprime (2 : ℤ) 3 := ⟨-1, 1, by norm_num⟩

theorem oneClass_holds {B : ℕ} (r S j : ℕ) (hB : 1 ≤ B) : oneClass B r S j := by
  set P : ℤ := 2 ^ S
  set D : ℤ := runD B
  set Q : ℤ := 3 ^ (B * j)
  set a : ℤ := runA B
  set h : ℤ := tailH B r
  set α : ℤ := 2 ^ horizon B r * P
  set β : ℤ := 2 ^ tailE B r * P
  have cD2 : ∀ k : ℕ, IsCoprime D ((2 : ℤ) ^ k) := fun k => (isCoprime_two_runD B).pow_left.symm
  have cDQ : IsCoprime D Q := (isCoprime_three_runD hB).pow_left.symm
  have c2Q : ∀ k : ℕ, IsCoprime ((2 : ℤ) ^ k) Q := fun k => isCoprime_two_three.pow
  have cαD : IsCoprime α D := ((cD2 _).symm).mul_left (cD2 S).symm
  have cβQ : IsCoprime β Q := (c2Q _).mul_left (c2Q S)
  obtain ⟨s1, t1, e1⟩ := cαD
  obtain ⟨s2, t2, e2⟩ := cβQ
  obtain ⟨s3, t3, e3⟩ := id cDQ
  set W : ℤ := a * s1 * (t3 * Q) + h * s2 * (s3 * D)
  refine ⟨P * W, fun U => ?_⟩
  rw [solution_iff, modEq_iff_dvd']
  have hD0 : D ∣ 2 ^ horizon B r * (P * W) - a :=
    ⟨-a * t1 - α * a * s1 * s3 + α * h * s2 * s3, by linear_combination a * e1 + α * a * s1 * e3⟩
  have hQ0 : Q ∣ 2 ^ tailE B r * (P * W) - h :=
    ⟨β * a * s1 * t3 - h * t2 - β * h * s2 * t3, by linear_combination h * e2 + β * h * s2 * e3⟩
  constructor
  · rintro ⟨hP, hD, hQ⟩
    have hPd : P ∣ U - P * W := dvd_sub hP (dvd_mul_right P W)
    have hDd : D ∣ U - P * W := by
      apply (cD2 (horizon B r)).dvd_of_dvd_mul_right
      have := dvd_sub hD hD0
      rw [show 2 ^ horizon B r * U - a - (2 ^ horizon B r * (P * W) - a) =
        (U - P * W) * 2 ^ horizon B r by ring] at this
      exact this
    have hQd : Q ∣ U - P * W := by
      apply (c2Q (tailE B r)).symm.dvd_of_dvd_mul_right
      have := dvd_sub hQ hQ0
      rw [show 2 ^ tailE B r * U - h - (2 ^ tailE B r * (P * W) - h) =
        (U - P * W) * 2 ^ tailE B r by ring] at this
      exact this
    exact (cDQ.mul_left (c2Q S)).mul_dvd
      ((cD2 S).mul_dvd hDd hPd) hQd
  · intro hM
    have hP : P ∣ U - P * W := dvd_trans ⟨D * Q, by ring⟩ hM
    have hD : D ∣ U - P * W := dvd_trans ⟨P * Q, by ring⟩ hM
    have hQ : Q ∣ U - P * W := dvd_trans ⟨D * P, by ring⟩ hM
    refine ⟨?_, ?_, ?_⟩
    · have := dvd_add hP (dvd_mul_right P W)
      rwa [sub_add_cancel] at this
    · have := dvd_add (Dvd.dvd.mul_left hD (2 ^ horizon B r)) hD0
      rwa [show 2 ^ horizon B r * (U - P * W) + (2 ^ horizon B r * (P * W) - a) =
        2 ^ horizon B r * U - a by ring] at this
    · have := dvd_add (Dvd.dvd.mul_left hQ (2 ^ tailE B r)) hQ0
      rwa [show 2 ^ tailE B r * (U - P * W) + (2 ^ tailE B r * (P * W) - h) =
        2 ^ tailE B r * U - h by ring] at this

theorem unbounded_holds {B : ℕ} (r S j : ℕ) (hB : 2 ≤ B) : unbounded B r S j := by
  intro N
  obtain ⟨U₀, hU₀⟩ := oneClass_holds (B := B) r S j (by omega)
  have hD := runD_pos hB
  set Q : ℤ := 3 ^ (B * j)
  have hQ : 0 < Q := by positivity
  set M : ℤ := runD B * 2 ^ S * Q
  have hM : 0 < M := by positivity
  set k : ℤ := |N| + |U₀| + |tailH B r| + Q
  have hk : 0 ≤ k := by positivity
  have hMk : k ≤ M * k := by nlinarith
  have hsol : IsSolution B r S j (U₀ + M * k) := (hU₀ _).mpr (modEq_iff_dvd'.mpr ⟨k, by ring⟩)
  have h1 := le_abs_self N
  have h2 := neg_abs_le U₀
  have h3 := le_abs_self (tailH B r)
  have hU : |tailH B r| + Q ≤ U₀ + M * k := by
    have := abs_nonneg N; linarith
  refine ⟨U₀ + M * k, by have := abs_nonneg (tailH B r); linarith, by
    have := abs_nonneg (tailH B r); linarith, hsol, ?_⟩
  unfold coefA
  rw [Int.le_ediv_iff_mul_le hQ, one_mul]
  have h2e : (1 : ℤ) ≤ 2 ^ tailE B r := one_le_pow₀ (by norm_num)
  have : U₀ + M * k ≤ 2 ^ tailE B r * (U₀ + M * k) := by
    have : 0 ≤ U₀ + M * k := by have := abs_nonneg (tailH B r); linarith
    nlinarith
  linarith

/-! The three positive integers -/

theorem runD_dvd_pow_sub (B t : ℕ) : runD B ∣ (3 : ℤ) ^ (B * t) - 2 ^ ((B + 1) * t) := by
  rw [pow_mul, pow_mul]
  exact sub_dvd_pow_sub_pow _ _ t

/-- The integer identities behind `n`, `y`, `A`, `m`, including (3):
`3^(B(r+j)) A = 2^e d y + a`. -/
theorem coal_identities {B r S j : ℕ} (hB : 1 ≤ B) (hr : 1 ≤ r) (U : ℤ)
    (hsol : IsSolution B r S j U) :
    (3 : ℤ) ^ (B * j) ∣ 2 ^ tailE B r * U - tailH B r ∧
    runD B ∣ 2 ^ horizon B r * U - runA B ∧
    runD B ∣ 3 ^ runOdd B r * U - runA B ∧
    runD B ∣ 2 ^ ((B + 1) * (r + j)) * coefA B r j U - runA B ∧
    runD B * startN B r U = 2 ^ horizon B r * U - runA B ∧
    runD B * endY B r U = 3 ^ runOdd B r * U - runA B ∧
    3 ^ (B * j) * coefA B r j U = 2 ^ tailE B r * U - tailH B r ∧
    3 ^ (B * (r + j)) * coefA B r j U = 2 ^ tailE B r * (runD B * endY B r U) + runA B ∧
    runD B * startM B r j U = 2 ^ ((B + 1) * (r + j)) * coefA B r j U - runA B := by
  obtain ⟨_, hD, hQ⟩ := (solution_iff U).mp hsol
  have hDy : runD B ∣ 3 ^ runOdd B r * U - runA B := by
    have := dvd_add hD (dvd_mul_of_dvd_left (runD_dvd_pow_sub B r) U)
    unfold horizon runOdd at *
    convert this using 1
    ring
  have hA := Int.mul_ediv_cancel' hQ
  have hy := Int.mul_ediv_cancel' hDy
  have hspec := tailH_spec hB hr
  have h3 : 3 ^ (B * (r + j)) * coefA B r j U =
      2 ^ tailE B r * (runD B * endY B r U) + runA B := by
    unfold coefA endY
    unfold runOdd at hspec hy ⊢
    rw [mul_add, pow_add, hy]
    linear_combination 3 ^ (B * r) * hA - hspec
  have hDm : runD B ∣ 2 ^ ((B + 1) * (r + j)) * coefA B r j U - runA B := by
    have := dvd_sub (dvd_mul_of_dvd_left (dvd_mul_right (runD B) (endY B r U)) (2 ^ tailE B r))
      (dvd_mul_of_dvd_left (runD_dvd_pow_sub B (r + j)) (coefA B r j U))
    convert this using 1
    linear_combination h3
  exact ⟨hQ, hD, hDy, hDm, Int.mul_ediv_cancel' hD, hy, hA, h3, Int.mul_ediv_cancel' hDm⟩

/-- Positivity and the size comparison (4): `0 < y` and `1 < m < n`. -/
theorem coal_sizes {B r S j : ℕ} (hB : 2 ≤ B) (hr : 1 ≤ r) (hj : 1 ≤ j) (hg : Gain B r j)
    (U : ℤ) (hU : 0 < U) (hsol : IsSolution B r S j U) (hA : 1 ≤ coefA B r j U) :
    0 < endY B r U ∧ 1 < startM B r j U ∧ startM B r j U < startN B r U := by
  obtain ⟨_, _, _, _, hn, hy, hA', _, hm⟩ := coal_identities (by omega) hr U hsol
  have hD := runD_pos hB
  have ha := runA_pos (B := B) (by omega)
  refine ⟨?_, ?_, ?_⟩
  · have h3 : (3 : ℤ) ^ B ≤ 3 ^ runOdd B r :=
      pow_le_pow_right₀ (by norm_num) (by unfold runOdd; nlinarith)
    have : (0 : ℤ) < 2 ^ B := by positivity
    have : runA B < 3 ^ runOdd B r * U := by unfold runA at *; nlinarith
    nlinarith
  · have hX : (2 : ℤ) ^ (2 * B + 2) ≤ 2 ^ ((B + 1) * (r + j)) :=
      pow_le_pow_right₀ (by norm_num) (by nlinarith)
    have h4 : (2 : ℤ) ^ (2 * B + 2) = 4 * 4 ^ B := by rw [pow_add, pow_mul]; norm_num; ring
    have h34 : (3 : ℤ) ^ B ≤ 4 ^ B := pow_le_pow_left₀ (by norm_num) (by norm_num) B
    have : (0 : ℤ) < 2 ^ B := by positivity
    have : runD B + runA B < 2 ^ ((B + 1) * (r + j)) * coefA B r j U := by
      have : (2 : ℤ) ^ ((B + 1) * (r + j)) ≤ 2 ^ ((B + 1) * (r + j)) * coefA B r j U := by
        nlinarith [pow_pos (two_pos : (0 : ℤ) < 2) ((B + 1) * (r + j))]
      unfold runD runA at *
      rw [pow_succ] at *
      nlinarith
    nlinarith
  · have hgain : (2 : ℤ) ^ (tailE B r + (B + 1) * j) < 3 ^ (B * j) := by exact_mod_cast hg
    have hh := tailH_nonneg (B := B) (r := r) (by omega)
    have hQ : (0 : ℤ) < 3 ^ (B * j) := by positivity
    have h2j : (0 : ℤ) < 2 ^ ((B + 1) * j) := by positivity
    have hlt : 2 ^ ((B + 1) * j) * coefA B r j U < U := by
      have : 3 ^ (B * j) * (2 ^ ((B + 1) * j) * coefA B r j U) < 3 ^ (B * j) * U := by
        rw [mul_left_comm, hA', pow_add] at *
        nlinarith
      exact lt_of_mul_lt_mul_left this hQ.le
    have h2H : (0 : ℤ) < 2 ^ horizon B r := by positivity
    have : runD B * startM B r j U < runD B * startN B r U := by
      rw [hm, hn, show (B + 1) * (r + j) = horizon B r + (B + 1) * j by unfold horizon; ring,
        pow_add, mul_assoc]
      nlinarith
    exact lt_of_mul_lt_mul_left this hD.le

/-! The two actual capped paths -/

theorem coalescence_holds {B r S j : ℕ} (hB : 2 ≤ B) (hr : 1 ≤ r) (hS : B + 1 ≤ S)
    (hj : 1 ≤ j) (hg : Gain B r j) : coalescence B r S j := by
  intro U hU hsol hA
  obtain ⟨hQd, hD, hDy, hDm, hn, hy, _, h3, hm⟩ := coal_identities (by omega) hr U hsol
  obtain ⟨hy0, hm1, hmn⟩ := coal_sizes hB hr hj hg U hU hsol hA
  obtain ⟨hP, -, -⟩ := (solution_iff U).mp hsol
  have hD0 : runD B ≠ 0 := (runD_pos hB).ne'
  have hnN : ((startN B r U).toNat : ℤ) = startN B r U := Int.toNat_of_nonneg (by omega)
  have hmN : ((startM B r j U).toNat : ℤ) = startM B r j U := Int.toNat_of_nonneg (by omega)
  have hyN : ((endY B r U).toNat : ℤ) = endY B r U := Int.toNat_of_nonneg (by omega)
  -- the path from n to y
  have hnE : runD B * ((startN B r U).toNat : ℤ) + runA B = 2 ^ ((B + 1) * r) * U := by
    rw [hnN, hn]; unfold horizon; ring
  obtain ⟨hnT, hnW, hnG⟩ := blocks r _ U hnE
  have hTn : collatzT^[horizon B r] (startN B r U).toNat = (endY B r U).toNat := by
    have : ((collatzT^[horizon B r] (startN B r U).toNat : ℕ) : ℤ) = endY B r U := by
      apply mul_left_cancel₀ hD0
      unfold horizon
      unfold runOdd at hy
      linear_combination hnT - hy
    rw [← this, Int.toNat_natCast]
  -- the depth guard at the common endpoint y
  have hyG : padicValNat 2 ((endY B r U).toNat + 1) ≤ B := by
    obtain ⟨U', hU'⟩ := hP
    apply start_guard _ (3 ^ runOdd B r * 2 ^ (S - (B + 1)) * U')
    rw [hyN, hy, hU', show S = (B + 1) + (S - (B + 1)) by omega, pow_add]
    rw [show B + 1 + (S - (B + 1)) - (B + 1) = S - (B + 1) by omega]
    ring
  -- the path from m to 2^e y, then the e halvings
  have hmE : runD B * ((startM B r j U).toNat : ℤ) + runA B =
      2 ^ ((B + 1) * (r + j)) * coefA B r j U := by
    rw [hmN, hm]; ring
  obtain ⟨hmT, hmW, hmG⟩ := blocks (r + j) _ _ hmE
  have hTm : collatzT^[(B + 1) * (r + j)] (startM B r j U).toNat =
      2 ^ tailE B r * (endY B r U).toNat := by
    have : ((collatzT^[(B + 1) * (r + j)] (startM B r j U).toNat : ℕ) : ℤ) =
        ((2 ^ tailE B r * (endY B r U).toNat : ℕ) : ℤ) := by
      apply mul_left_cancel₀ hD0
      push_cast
      rw [hyN]
      linear_combination hmT + h3
    exact_mod_cast this
  obtain ⟨hhT, hhW, hhG⟩ := halvings B (endY B r U).toNat (tailE B r)
  refine ⟨hQd, hD, hDy, hDm, hy0, hm1, hmn, hnW, ?_, ?_, ?_, hTn, ?_⟩
  · unfold longHorizon
    rw [word_add, hmW, hTm, hhW]
  · intro i hi
    rcases lt_or_eq_of_le hi with h | rfl
    · exact hnG i h
    · rw [hTn]; exact hyG
  · intro i hi
    unfold longHorizon at hi
    by_cases h1 : i < (B + 1) * (r + j)
    · exact hmG i h1
    · obtain ⟨k, rfl⟩ : ∃ k, i = k + (B + 1) * (r + j) := ⟨i - (B + 1) * (r + j), by omega⟩
      rw [Function.iterate_add_apply, hTm]
      rcases lt_or_eq_of_le (show k ≤ tailE B r by omega) with h | rfl
      · exact hhG k h
      · rw [hhT]; exact hyG
  · unfold longHorizon
    rw [add_comm, Function.iterate_add_apply, hTm, hhT]

/-! The progression of starts -/

theorem progressionTail_holds {B r S j : ℕ} (hB : 2 ≤ B) : progressionTail B r S j := by
  obtain ⟨U₀, hU₀⟩ := oneClass_holds (B := B) r S j (by omega)
  have hD := runD_pos hB
  have hQ : (0 : ℤ) < 3 ^ (B * j) := by positivity
  set M : ℤ := runD B * 2 ^ S * 3 ^ (B * j) with hMdef
  have hM : 0 < M := by positivity
  set R : ℤ := U₀ % M
  have hR0 : 0 ≤ R := Int.emod_nonneg _ hM.ne'
  have hRM : R < M := Int.emod_lt_of_pos _ hM
  have hRU : R ≡ U₀ [ZMOD M] := Int.mod_modEq U₀ M
  have hsolk : ∀ k : ℕ, IsSolution B r S j (R + M * k) := fun k =>
    (hU₀ _).mpr ((modEq_iff_dvd'.mpr ⟨k, by ring⟩ : R + M * k ≡ R [ZMOD M]).trans hRU)
  have hrep : ∀ U : ℤ, 0 < U → IsSolution B r S j U → ∃ k : ℕ, U = R + M * k := by
    intro U hU hs
    obtain ⟨c, hc⟩ := modEq_iff_dvd'.mp (((hU₀ U).mp hs).trans hRU.symm)
    have hc0 : 0 ≤ c := by
      by_contra hneg
      have : M * c ≤ -M := by nlinarith
      linarith
    exact ⟨c.toNat, by rw [Int.toNat_of_nonneg hc0]; linarith⟩
  have mono : ∀ k : ℕ, (0 < R + M * k ∧ 1 ≤ coefA B r j (R + M * k)) →
      (0 < R + M * (k + 1 : ℕ) ∧ 1 ≤ coefA B r j (R + M * (k + 1 : ℕ))) := by
    intro k ⟨h1, h2⟩
    have hle : R + M * k ≤ R + M * (k + 1 : ℕ) := by push_cast; linarith
    refine ⟨by linarith, le_trans h2 ?_⟩
    unfold coefA
    apply Int.ediv_le_ediv hQ
    have : (0 : ℤ) ≤ 2 ^ tailE B r := by positivity
    nlinarith
  have ex : ∃ k : ℕ, 0 < R + M * k ∧ 1 ≤ coefA B r j (R + M * k) := by
    obtain ⟨U, -, hU, hs, hA⟩ := unbounded_holds (B := B) r S j hB 0
    obtain ⟨k, rfl⟩ := hrep U hU hs
    exact ⟨k, hU, hA⟩
  classical
  set k₀ := Nat.find ex
  have valid_iff : ∀ k : ℕ, (0 < R + M * k ∧ 1 ≤ coefA B r j (R + M * k)) ↔ k₀ ≤ k := by
    intro k
    constructor
    · exact fun h => Nat.find_min' ex h
    · intro hk
      induction k, hk using Nat.le_induction with
      | base => exact Nat.find_spec ex
      | succ k _ ih => exact mono k ih
  have nShift : ∀ (U : ℤ) (k : ℕ), startN B r (U + M * k) =
      startN B r U + k * (2 ^ (horizon B r + S) * 3 ^ (B * j)) := by
    intro U k
    unfold startN
    rw [show 2 ^ horizon B r * (U + M * k) - runA B = (2 ^ horizon B r * U - runA B) +
      runD B * (k * (2 ^ (horizon B r + S) * 3 ^ (B * j))) by rw [hMdef, pow_add]; ring,
      Int.add_mul_ediv_left _ _ hD.ne']
  refine ⟨startN B r (R + M * k₀), ?_⟩
  ext x
  constructor
  · rintro ⟨U, hU, hs, hA, rfl⟩
    obtain ⟨k, rfl⟩ := hrep U hU hs
    have hk := (valid_iff k).mp ⟨hU, hA⟩
    refine ⟨k - k₀, ?_⟩
    rw [show R + M * (k : ℤ) = (R + M * k₀) + M * ((k - k₀ : ℕ) : ℤ) by
      push_cast [Nat.cast_sub hk]; ring, nShift (R + M * k₀) (k - k₀)]
  · rintro ⟨k, rfl⟩
    have hv := (valid_iff (k₀ + k)).mpr (by omega)
    refine ⟨R + M * ((k₀ + k : ℕ) : ℤ), hv.1, hsolk _, hv.2, ?_⟩
    rw [show R + M * ((k₀ + k : ℕ) : ℤ) = (R + M * k₀) + M * (k : ℤ) by push_cast; ring,
      nShift (R + M * k₀) k]

theorem claim : statement := by
  intro B r S hB hr hS
  exact ⟨integralH_holds (by omega) hr, sixESuffices_holds r hB, fun j hj hg =>
    ⟨oneClass_holds r S j (by omega), unbounded_holds r S j hB,
      coalescence_holds hB hr hS hj hg, progressionTail_holds hB⟩⟩

end Collatz.L964
