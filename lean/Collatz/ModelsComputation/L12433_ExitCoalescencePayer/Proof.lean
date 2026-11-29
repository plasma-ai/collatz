/-
Collatz/ModelsComputation/L12433_ExitCoalescencePayer/Proof.lean -- proof of
claim L12433.

Wiki claim: wiki/theory/models_computation/source_elimination/L12433_exit_coalescence_payer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Affine words: `aff n x` is the pair `(o, k)` of odd-letter count and
  physical constant of the first `n` parity letters of `x`, with
  `2^n T^n x = 3^o x + k` (`aff_spec`); it depends only on `x` modulo
  `2^n` (`aff_congr`).
* Modular powers: `powModAux` is square-and-multiply, `powModAux_spec`
  its correctness; the kernel checks the divisor congruences modulo
  `3^24` and the order of `3` modulo `2^1165`.
* Source prefix: the literal word `(OOE)^10 EOOO` takes `R - 1` to
  `2^(N+2) - 5`, the packet `T^3 (8u-5) = 9u-5` repeated `N/3` times and
  two odd steps reach `3^A - 10`.
* Donor prefix: `T^m (2^m w - 1) = 3^m w - 1` gives `T^F (Q-1) = 3^F - 1`.
* Meeting: both 1165-letter words are read off the residue of `3^A`
  modulo `2^1165`, which is constant on the guard class, and the exact
  affine identity of the constants closes the chain.
-/
import Collatz.ModelsComputation.L12433_ExitCoalescencePayer.Statement

namespace Collatz.L12433

/-! ## Affine words -/

/-- Odd-letter count and physical constant of the first `n` parity letters of `x`. -/
def aff : ℕ → ℕ → ℕ × ℕ
  | 0, _ => (0, 0)
  | n + 1, x =>
    match aff n (collatzT x) with
    | (o, k) => if x % 2 = 0 then (o, 2 * k) else (o + 1, 2 * k + 3 ^ o)

theorem aff_succ (n x : ℕ) : aff (n + 1) x =
    if x % 2 = 0 then ((aff n (collatzT x)).1, 2 * (aff n (collatzT x)).2)
    else ((aff n (collatzT x)).1 + 1,
      2 * (aff n (collatzT x)).2 + 3 ^ (aff n (collatzT x)).1) := by
  simp only [aff]

theorem aff_spec (n : ℕ) : ∀ x : ℕ,
    2 ^ n * collatzT^[n] x = 3 ^ (aff n x).1 * x + (aff n x).2 := by
  induction n with
  | zero => intro x; simp [aff]
  | succ n ih =>
    intro x
    have h := ih (collatzT x)
    rw [Function.iterate_succ_apply]
    by_cases hx : x % 2 = 0
    · have hT : 2 * collatzT x = x := by simp only [collatzT, hx, ite_true]; omega
      rw [aff_succ]; simp only [hx, ite_true]
      rw [pow_succ]
      calc 2 ^ n * 2 * collatzT^[n] (collatzT x) = 2 * (2 ^ n * collatzT^[n] (collatzT x)) := by
            ring
        _ = 2 * (3 ^ (aff n (collatzT x)).1 * collatzT x + (aff n (collatzT x)).2) := by rw [h]
        _ = 3 ^ (aff n (collatzT x)).1 * (2 * collatzT x) + 2 * (aff n (collatzT x)).2 := by ring
        _ = _ := by rw [hT]
    · have hT : 2 * collatzT x = 3 * x + 1 := by simp only [collatzT, hx, ite_false]; omega
      rw [aff_succ]; simp only [hx, ite_false]
      rw [pow_succ]
      calc 2 ^ n * 2 * collatzT^[n] (collatzT x) = 2 * (2 ^ n * collatzT^[n] (collatzT x)) := by
            ring
        _ = 2 * (3 ^ (aff n (collatzT x)).1 * collatzT x + (aff n (collatzT x)).2) := by rw [h]
        _ = 3 ^ (aff n (collatzT x)).1 * (2 * collatzT x) + 2 * (aff n (collatzT x)).2 := by ring
        _ = _ := by rw [hT]; ring

theorem collatzT_modEq (n x y : ℕ) (h : x ≡ y [MOD 2 ^ (n + 1)]) :
    collatzT x ≡ collatzT y [MOD 2 ^ n] := by
  have hp : x % 2 = y % 2 := by
    have := Nat.ModEq.of_dvd (dvd_pow_self 2 (Nat.succ_ne_zero n)) h
    exact this
  have hd : x / 2 ≡ y / 2 [MOD 2 ^ n] := by
    unfold Nat.ModEq at h ⊢
    have h1 : x % (2 * 2 ^ n) / 2 = y % (2 * 2 ^ n) / 2 := by
      rw [pow_succ'] at h; rw [h]
    rwa [Nat.mod_mul_right_div_self, Nat.mod_mul_right_div_self] at h1
  unfold collatzT
  by_cases hx : x % 2 = 0
  · have hy : y % 2 = 0 := by omega
    simpa [hx, hy] using hd
  · have hy : y % 2 ≠ 0 := by omega
    simp only [hx, hy, ite_false]
    have e1 : (3 * x + 1) / 2 = 3 * (x / 2) + 2 := by omega
    have e2 : (3 * y + 1) / 2 = 3 * (y / 2) + 2 := by omega
    rw [e1, e2]
    exact (hd.mul_left 3).add_right 2

theorem aff_congr (n : ℕ) : ∀ x y : ℕ, x ≡ y [MOD 2 ^ n] → aff n x = aff n y := by
  induction n with
  | zero => intro x y _; simp [aff]
  | succ n ih =>
    intro x y h
    have hp : x % 2 = y % 2 :=
      Nat.ModEq.of_dvd (dvd_pow_self 2 (Nat.succ_ne_zero n)) h
    have h2 := ih _ _ (collatzT_modEq n x y h)
    rw [aff_succ, aff_succ]; simp only [hp, h2]

/-! ## Modular powers -/

/-- Square-and-multiply with fuel `f`: `acc * b ^ e` modulo `m` for `e < 2 ^ f`. -/
def powModAux (m : ℕ) : ℕ → ℕ → ℕ → ℕ → ℕ
  | 0, _, _, acc => acc
  | f + 1, b, e, acc =>
    powModAux m f (b * b % m) (e / 2) (if e % 2 = 1 then acc * b % m else acc)

theorem powModAux_spec (m : ℕ) (f : ℕ) : ∀ b e acc : ℕ, e < 2 ^ f →
    powModAux m f b e acc % m = acc * b ^ e % m := by
  induction f with
  | zero =>
    intro b e acc he
    have : e = 0 := by simpa using he
    subst this
    simp [powModAux]
  | succ f ih =>
    intro b e acc he
    have he' : e / 2 < 2 ^ f := by rw [pow_succ] at he; omega
    simp only [powModAux]
    rw [ih _ _ _ he']
    have hb : (b * b % m) ^ (e / 2) % m = b ^ (2 * (e / 2)) % m := by
      rw [pow_mul, sq, Nat.pow_mod]; simp [Nat.pow_mod]
    by_cases h : e % 2 = 1
    · simp only [h, ite_true]
      have : e = 2 * (e / 2) + 1 := by omega
      conv_rhs => rw [this, pow_succ]
      rw [Nat.mul_mod, Nat.mod_mod, hb, ← Nat.mul_mod]
      congr 1; ring
    · simp only [h, ite_false]
      have : e = 2 * (e / 2) := by omega
      conv_rhs => rw [this]
      rw [Nat.mul_mod, hb, ← Nat.mul_mod]

/-! ## The source prefix: divisibility and canonicity -/

theorem modEq_of_powMod (m b e r f : ℕ) (he : e < 2 ^ f)
    (h : powModAux m f b e 1 % m = r % m) : b ^ e ≡ r [MOD m] := by
  have := powModAux_spec m f b e 1 he
  rw [h, one_mul] at this
  exact this.symm

theorem pow2_P_mod : 2 ^ 188286357654 ≡ 1 [MOD 3 ^ 24] :=
  modEq_of_powMod (3 ^ 24) 2 188286357654 1 40 (by norm_num) (by decide +kernel)

theorem pow2_N0_mod : 2 ^ (181549864782 + 36) ≡ 452462283127 [MOD 3 ^ 24] :=
  modEq_of_powMod (3 ^ 24) 2 (181549864782 + 36) 452462283127 40 (by norm_num)
    (by decide +kernel)

theorem pow2_modEq (j : ℕ) : 2 ^ (N j + 36) ≡ 452462283127 [MOD 3 ^ 24] := by
  have e : N j + 36 = (181549864782 + 36) + 188286357654 * j := by unfold N; omega
  rw [e, pow_add, pow_mul]
  have h2 : (2 ^ 188286357654) ^ j ≡ 1 ^ j [MOD 3 ^ 24] := Nat.ModEq.pow j pow2_P_mod
  have := pow2_N0_mod.mul h2
  rwa [one_pow, mul_one] at this

theorem big_le (j : ℕ) : 452462283127 < 2 ^ (N j + 36) := by
  have h : 2 ^ 40 ≤ 2 ^ (N j + 36) :=
    Nat.pow_le_pow_right (by norm_num) (by unfold N; omega)
  exact lt_of_lt_of_le (by norm_num) h

theorem two_pow_even (j : ℕ) : 2 ∣ 2 ^ (N j + 36) := dvd_pow_self 2 (by omega)

/-- The quotient `R - 1`. -/
theorem R_sub (j : ℕ) : R j - 1 = (2 ^ (N j + 36) - 452462283127) / 3 ^ 23 := by
  unfold R; simp

theorem R_pos (j : ℕ) : 0 < R j := by
  unfold R; exact Nat.succ_pos _

theorem nn_mul (j : ℕ) :
    3 ^ 23 * (R j - 1) = 2 ^ (N j + 36) - 452462283127 := by
  have h : 3 ^ 24 ∣ 2 ^ (N j + 36) - 452462283127 :=
    (Nat.modEq_iff_dvd' (big_le j).le).mp (pow2_modEq j).symm
  have h23 : 3 ^ 23 ∣ 2 ^ (N j + 36) - 452462283127 :=
    (pow_dvd_pow 3 (by norm_num)).trans h
  rw [R_sub]
  exact Nat.mul_div_cancel' h23

theorem three_dvd_nn (j : ℕ) : 3 ∣ R j - 1 := by
  have h : 3 ^ 24 ∣ 2 ^ (N j + 36) - 452462283127 :=
    (Nat.modEq_iff_dvd' (big_le j).le).mp (pow2_modEq j).symm
  rw [← nn_mul j, show (3 : ℕ) ^ 24 = 3 ^ 23 * 3 by norm_num] at h
  exact Nat.dvd_of_mul_dvd_mul_left (by positivity) h

theorem odd_nn (j : ℕ) : (R j - 1) % 2 = 1 := by
  have h := nn_mul j
  have hE := two_pow_even j
  have hb := big_le j
  generalize 2 ^ (N j + 36) = E at h hE hb
  generalize R j - 1 = n at h ⊢
  rw [show (3 : ℕ) ^ 23 = 94143178827 by norm_num] at h
  omega

theorem R_canonical (j : ℕ) : CanonicalRank (R j) := by
  have h3 := three_dvd_nn j
  have ho := odd_nn j
  have hR : R j - 1 + 1 = R j := Nat.sub_add_cancel (R_pos j)
  generalize R j - 1 = n at h3 ho hR
  rw [← hR]
  refine ⟨by omega, by omega, by omega⟩

theorem Q_canonical (j : ℕ) : CanonicalRank (Q j) := by
  refine ⟨by unfold Q; positivity, ?_, ?_⟩
  · unfold Q
    exact dvd_pow_self 2 (by omega)
  · unfold Q
    intro h
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
    omega

/-! ## The source prefix: the path from `R - 1` to `3^A - 10` -/

theorem collatzT_even (x : ℕ) (h : x % 2 = 0) : collatzT x = x / 2 := by
  simp [collatzT, h]

theorem collatzT_odd (x : ℕ) (h : x % 2 = 1) : collatzT x = (3 * x + 1) / 2 := by
  simp [collatzT, h]

/-- The literal parity word `(OOE)^10 EOOO` of the residue of `R - 1` modulo `2^34`. -/
theorem aff_prefix : aff 34 3221225467 = (23, 452462283127 - 5 * 2 ^ 34) := by decide +kernel

theorem nn_modEq (j : ℕ) : R j - 1 ≡ 3221225467 [MOD 2 ^ 34] := by
  have h := nn_mul j
  have hE : 2 ^ 34 ∣ 2 ^ (N j + 36) := pow_dvd_pow 2 (by unfold N; omega)
  have hb := big_le j
  obtain ⟨q, hq⟩ := hE
  generalize R j - 1 = n at h ⊢
  rw [hq] at h hb
  have h1 : 94143178827 * n + 452462283127 = 2 ^ 34 * q := by
    rw [show (3 : ℕ) ^ 23 = 94143178827 by norm_num] at h; omega
  have h2 : 94143178827 * n + 452462283127 ≡ 94143178827 * 3221225467 + 452462283127
      [MOD 2 ^ 34] := by
    have e : 94143178827 * 3221225467 + 452462283127 = 2 ^ 34 * 17651846029 := by norm_num
    rw [h1, e]
    simp [Nat.ModEq, Nat.mul_mod_right]
  have h3 := Nat.ModEq.add_right_cancel' _ h2
  exact (Nat.ModEq.cancel_left_of_coprime (by norm_num) h3)

theorem T34 (j : ℕ) : collatzT^[34] (R j - 1) = 2 ^ (N j + 2) - 5 := by
  have hs := aff_spec 34 (R j - 1)
  rw [aff_congr 34 _ _ (nn_modEq j), aff_prefix] at hs
  have h := nn_mul j
  have hE : 2 ^ (N j + 36) = 2 ^ 34 * 2 ^ (N j + 2) := by
    rw [← pow_add, show 34 + (N j + 2) = N j + 36 by omega]
  have hb : 5 ≤ 2 ^ (N j + 2) := by
    calc 5 ≤ 2 ^ 3 := by norm_num
      _ ≤ 2 ^ (N j + 2) := Nat.pow_le_pow_right (by norm_num) (by unfold N; omega)
  dsimp only at hs
  rw [show (3 : ℕ) ^ 23 = 94143178827 by norm_num] at hs h
  have hbig := big_le j
  rw [hE] at h hbig
  rw [show (2 : ℕ) ^ 34 = 17179869184 by norm_num] at hs h hbig
  generalize 2 ^ (N j + 2) = F at h hb hbig ⊢
  generalize collatzT^[34] (R j - 1) = t at hs ⊢
  generalize R j - 1 = n at h hs
  clear hE
  have h' : 94143178827 * n + 452462283127 = 17179869184 * F := by
    have := Nat.sub_add_cancel hbig.le
    rw [← h] at this
    exact this
  have e : (452462283127 - 5 * 17179869184 : ℕ) = 366562937207 := by norm_num
  rw [e] at hs
  have h2 : 17179869184 * (t + 5) = 17179869184 * F := by linarith
  have := Nat.eq_of_mul_eq_mul_left (by norm_num) h2
  clear h2 h' hs h hbig
  omega

theorem packet (u : ℕ) (hu : 1 ≤ u) : collatzT^[3] (8 * u - 5) = 9 * u - 5 := by
  have h1 : collatzT (8 * u - 5) = 12 * u - 7 := by
    rw [collatzT_odd _ (by omega)]; omega
  have h2 : collatzT (12 * u - 7) = 18 * u - 10 := by
    rw [collatzT_odd _ (by omega)]; omega
  have h3 : collatzT (18 * u - 10) = 9 * u - 5 := by
    rw [collatzT_even _ (by omega)]; omega
  simp [Function.iterate_succ_apply, h1, h2, h3]

theorem packets (m : ℕ) : ∀ v : ℕ, 1 ≤ v →
    collatzT^[3 * m] (4 * 8 ^ m * v - 5) = 4 * 9 ^ m * v - 5 := by
  induction m with
  | zero => intro v _; simp
  | succ m ih =>
    intro v hv
    have e : 4 * 8 ^ (m + 1) * v - 5 = 8 * (4 * 8 ^ m * v) - 5 := by ring_nf
    have hpos : 1 ≤ 4 * 8 ^ m * v := by
      have : 1 ≤ 8 ^ m := Nat.one_le_pow _ _ (by norm_num)
      nlinarith
    have e2 : 3 * (m + 1) = 3 * m + 3 := by ring
    rw [e, e2, Function.iterate_add_apply, packet _ hpos]
    have := ih (9 * v) (by omega)
    have e3 : 9 * (4 * 8 ^ m * v) = 4 * 8 ^ m * (9 * v) := by ring
    rw [e3, this]
    have e4 : 4 * 9 ^ (m + 1) * v = 4 * 9 ^ m * (9 * v) := by ring
    rw [e4]

theorem two_steps (w : ℕ) (hw : 2 ≤ w) :
    collatzT^[2] (4 * w - 5) = 9 * w - 10 := by
  have h1 : collatzT (4 * w - 5) = 6 * w - 7 := by
    rw [collatzT_odd _ (by omega)]; omega
  have h2 : collatzT (6 * w - 7) = 9 * w - 10 := by
    rw [collatzT_odd _ (by omega)]; omega
  simp [Function.iterate_succ_apply, h1, h2]

theorem three_dvd_N (j : ℕ) : 3 ∣ N j := by unfold N; omega

theorem source_path (j : ℕ) : collatzT^[N j + 36] (R j - 1) = 3 ^ A j - 10 := by
  obtain ⟨m, hm⟩ : ∃ m, N j = 3 * m := (three_dvd_N j)
  have hA : A j = 2 * m + 2 := by unfold A; omega
  have hm1 : 1 ≤ m := by unfold N at hm; omega
  have e : N j + 36 = 2 + (3 * m + 34) := by omega
  rw [e, Function.iterate_add_apply, Function.iterate_add_apply, T34, hm,
    show 2 ^ (3 * m + 2) = 4 * 8 ^ m * 1 by rw [pow_add, pow_mul]; norm_num; ring,
    packets m 1 le_rfl, hA]
  have h9 : 2 ≤ 9 ^ m := by
    calc 2 ≤ 9 ^ 1 := by norm_num
      _ ≤ 9 ^ m := Nat.pow_le_pow_right (by norm_num) hm1
  have := two_steps (9 ^ m) h9
  rw [mul_one, this]
  congr 1
  rw [pow_succ, pow_succ, pow_mul]; norm_num; ring

/-! ## The meeting after the exits -/

/-- The residue of the exponent `A` on the guard class modulo `2^1163`. -/
def a0 : ℕ := A jStar % 2 ^ 1163

/-- `3^A` modulo `2^1165` on the guard class. -/
def c3 : ℕ := powModAux (2 ^ 1165) 1164 3 a0 1 % 2 ^ 1165

/-- The residue of `y = 3^A - 10` modulo `2^1165`. -/
def ry : ℕ := (c3 + (2 ^ 1165 - 10)) % 2 ^ 1165

/-- The residue of `z = 3^(A+63) - 1` modulo `2^1165`. -/
def rz : ℕ := (c3 * 3 ^ 63 + (2 ^ 1165 - 1)) % 2 ^ 1165

theorem words_odd : (aff 1165 ry).1 = 649 ∧ (aff 1165 rz).1 = 586 := by decide +kernel

theorem words_const : (aff 1165 ry).2 + 3 ^ 586 = (aff 1165 rz).2 + 10 * 3 ^ 649 := by
  decide +kernel

theorem modEq_sub (m c x s : ℕ) (hs : s ≤ m) (h : x + s ≡ c [MOD m]) :
    x ≡ (c + (m - s)) % m [MOD m] := by
  have a := h.add_right (m - s)
  have b : x + s + (m - s) = x + m := by omega
  rw [b] at a
  have c' : x + m ≡ x [MOD m] := by simp [Nat.ModEq]
  exact (c'.symm.trans a).trans (Nat.mod_modEq _ _).symm

theorem A_eq (j : ℕ) : A j = 121033243190 + 125524238436 * j := by unfold A N; omega

theorem three_le_A (j : ℕ) : 3 ≤ A j := by rw [A_eq]; omega

theorem A_modEq (j : ℕ) (hj : j ≡ jStar [MOD 2 ^ 1161]) : A j ≡ A jStar [MOD 2 ^ 1163] := by
  have h1 : 4 * j ≡ 4 * jStar [MOD 4 * 2 ^ 1161] := hj.mul_left' 4
  have e : 4 * 2 ^ 1161 = 2 ^ 1163 := by rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_add]
  rw [e] at h1
  rw [A_eq, A_eq]
  have e2 : (125524238436 : ℕ) = 31381059609 * 4 := by norm_num
  rw [e2, mul_assoc, mul_assoc]
  exact (h1.mul_left _).add_left _

theorem three_pow_order : 3 ^ (2 ^ 1163) ≡ 1 [MOD 2 ^ 1165] :=
  modEq_of_powMod (2 ^ 1165) 3 (2 ^ 1163) 1 1164
    (Nat.pow_lt_pow_right (by norm_num) (by norm_num)) (by decide +kernel)

theorem three_pow_A (j : ℕ) (hj : j ≡ jStar [MOD 2 ^ 1161]) : 3 ^ A j ≡ c3 [MOD 2 ^ 1165] := by
  have h1 : A j % 2 ^ 1163 = a0 := A_modEq j hj
  have h2 : 3 ^ a0 ≡ c3 [MOD 2 ^ 1165] :=
    modEq_of_powMod (2 ^ 1165) 3 a0 c3 1164
      (lt_trans (Nat.mod_lt _ (by positivity)) (Nat.pow_lt_pow_right (by norm_num) (by norm_num)))
      (by unfold c3; simp)
  have h3 : 3 ^ A j = 3 ^ a0 * (3 ^ (2 ^ 1163)) ^ (A j / 2 ^ 1163) := by
    have e := (Nat.mod_add_div (A j) (2 ^ 1163)).symm
    rw [h1] at e
    calc 3 ^ A j = 3 ^ (a0 + 2 ^ 1163 * (A j / 2 ^ 1163)) := congrArg _ e
      _ = _ := by rw [pow_add, pow_mul]
  rw [h3]
  have h4 := Nat.ModEq.pow (A j / 2 ^ 1163) three_pow_order
  rw [one_pow] at h4
  simpa using h2.mul h4

theorem y_modEq (j : ℕ) (hj : j ≡ jStar [MOD 2 ^ 1161]) : 3 ^ A j - 10 ≡ ry [MOD 2 ^ 1165] := by
  have h10 : 10 ≤ 3 ^ A j := by
    calc 10 ≤ 3 ^ 3 := by norm_num
      _ ≤ 3 ^ A j := Nat.pow_le_pow_right (by norm_num) (three_le_A j)
  have hm : 10 ≤ 2 ^ 1165 :=
    le_trans (by norm_num) (Nat.pow_le_pow_right (by norm_num) (by norm_num : 4 ≤ 1165))
  refine modEq_sub _ _ _ 10 hm ?_
  rw [Nat.sub_add_cancel h10]
  exact three_pow_A j hj

theorem z_modEq (j : ℕ) (hj : j ≡ jStar [MOD 2 ^ 1161]) :
    3 ^ (A j + 63) - 1 ≡ rz [MOD 2 ^ 1165] := by
  have h1 : 1 ≤ 3 ^ (A j + 63) := Nat.one_le_pow _ _ (by norm_num)
  have hm : 1 ≤ 2 ^ 1165 := Nat.one_le_pow _ _ (by norm_num)
  refine modEq_sub _ _ _ 1 hm ?_
  rw [Nat.sub_add_cancel h1, pow_add]
  exact (three_pow_A j hj).mul_right _

theorem meeting_abs (j ry rz : ℕ) (hry : 3 ^ A j - 10 ≡ ry [MOD 2 ^ 1165])
    (hrz : 3 ^ (A j + 63) - 1 ≡ rz [MOD 2 ^ 1165])
    (hoy : (aff 1165 ry).1 = 649) (hoz : (aff 1165 rz).1 = 586)
    (hk : (aff 1165 ry).2 + 3 ^ 586 = (aff 1165 rz).2 + 10 * 3 ^ 649) :
    collatzT^[1165] (3 ^ A j - 10) = collatzT^[1165] (3 ^ (A j + 63) - 1) := by
  have hy := aff_spec 1165 (3 ^ A j - 10)
  have hz := aff_spec 1165 (3 ^ (A j + 63) - 1)
  rw [aff_congr 1165 _ _ hry] at hy
  rw [aff_congr 1165 _ _ hrz] at hz
  rw [hoy] at hy
  rw [hoz] at hz
  have h10 : 10 ≤ 3 ^ A j := by
    calc 10 ≤ 3 ^ 3 := by norm_num
      _ ≤ 3 ^ A j := Nat.pow_le_pow_right (by norm_num) (three_le_A j)
  have h1 : 1 ≤ 3 ^ (A j + 63) := Nat.one_le_pow _ _ (by norm_num)
  have hy' : 3 ^ 649 * (3 ^ A j - 10) + 10 * 3 ^ 649 = 3 ^ 649 * 3 ^ A j := by
    rw [mul_comm 10, ← Nat.mul_add, Nat.sub_add_cancel h10]
  have hz' : 3 ^ 586 * (3 ^ (A j + 63) - 1) + 3 ^ 586 = 3 ^ 649 * 3 ^ A j := by
    rw [show 3 ^ 586 * (3 ^ (A j + 63) - 1) + 3 ^ 586 = 3 ^ 586 * 3 ^ (A j + 63) by
      rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel h1]]
    rw [← pow_add, ← pow_add, show 586 + (A j + 63) = 649 + A j by ring]
  have e : 2 ^ 1165 * collatzT^[1165] (3 ^ A j - 10) =
      2 ^ 1165 * collatzT^[1165] (3 ^ (A j + 63) - 1) := by
    generalize collatzT^[1165] (3 ^ A j - 10) = ty at hy ⊢
    generalize collatzT^[1165] (3 ^ (A j + 63) - 1) = tz at hz ⊢
    generalize 3 ^ 649 * (3 ^ A j - 10) = u at hy hy'
    generalize 3 ^ 586 * (3 ^ (A j + 63) - 1) = v at hz hz'
    generalize (aff 1165 ry).2 = ky at hy hk
    generalize (aff 1165 rz).2 = kz at hz hk
    generalize 3 ^ 586 = p at hk hz'
    generalize 10 * 3 ^ 649 = q at hk hy'
    generalize 3 ^ 649 * 3 ^ A j = w at hy' hz'
    linarith
  exact Nat.eq_of_mul_eq_mul_left (by positivity) e

theorem meeting (j : ℕ) (hj : j ≡ jStar [MOD 2 ^ 1161]) :
    collatzT^[1165] (3 ^ A j - 10) = collatzT^[1165] (3 ^ (A j + 63) - 1) :=
  meeting_abs j ry rz (y_modEq j hj) (z_modEq j hj) words_odd.1 words_odd.2 words_const

/-! ## The donor prefix and the price `Q < R` -/

theorem donor_iter (m : ℕ) : ∀ w : ℕ, 1 ≤ w → collatzT^[m] (2 ^ m * w - 1) = 3 ^ m * w - 1 := by
  induction m with
  | zero => intro w _; simp
  | succ m ih =>
    intro w hw
    have hX : 1 ≤ 2 ^ m * w := Nat.mul_pos (by positivity) hw
    have e : 2 ^ (m + 1) * w - 1 = 2 * (2 ^ m * w) - 1 := by ring_nf
    have h1 : collatzT (2 ^ (m + 1) * w - 1) = 2 ^ m * (3 * w) - 1 := by
      rw [e, collatzT_odd _ (by omega)]
      have : 2 ^ m * (3 * w) = 3 * (2 ^ m * w) := by ring
      rw [this]; omega
    rw [Function.iterate_succ_apply, h1, ih _ (by omega)]
    ring_nf

theorem donor_path (j : ℕ) : collatzT^[A j + 63] (Q j - 1) = 3 ^ (A j + 63) - 1 := by
  have := donor_iter (A j + 63) 1 le_rfl
  simpa [Q] using this

theorem R_gt (j : ℕ) : 2 ^ (N j - 1) < R j - 1 := by
  have h := nn_mul j
  have hE : 2 ^ (N j + 36) = 2 ^ 37 * 2 ^ (N j - 1) := by
    rw [← pow_add, show 37 + (N j - 1) = N j + 36 by unfold N; omega]
  have hX : 2 ^ 40 ≤ 2 ^ (N j - 1) := Nat.pow_le_pow_right (by norm_num) (by unfold N; omega)
  have hbig := big_le j
  rw [hE] at h hbig
  clear hE
  generalize 2 ^ (N j - 1) = X at h hX hbig ⊢
  generalize R j - 1 = n at h ⊢
  rw [show (3 : ℕ) ^ 23 = 94143178827 by norm_num] at h
  rw [show (2 : ℕ) ^ 37 = 137438953472 by norm_num] at h hbig
  rw [show (2 : ℕ) ^ 40 = 1099511627776 by norm_num] at hX
  have h' : 94143178827 * n + 452462283127 = 137438953472 * X := by
    have := Nat.sub_add_cancel hbig.le
    rw [← h] at this
    exact this
  by_contra hn
  have hn' : n ≤ X := not_lt.mp hn
  have := Nat.mul_le_mul_left 94143178827 hn'
  linarith

theorem Q_lt_R (j : ℕ) : Q j < R j := by
  obtain ⟨m, hm⟩ := three_dvd_N j
  have hm1 : 66 ≤ m := by unfold N at hm; omega
  have hA : A j + 63 ≤ N j - 1 := by unfold A; omega
  have h1 : 2 ^ (A j + 63) ≤ 2 ^ (N j - 1) := Nat.pow_le_pow_right (by norm_num) hA
  exact lt_of_le_of_lt h1 (lt_of_lt_of_le (R_gt j) (Nat.sub_le _ _))

theorem claim : statement := by
  intro j hj
  have l1 : collatzT^[N j + 1201] (R j - 1) = collatzT^[1165] (3 ^ A j - 10) := by
    rw [show N j + 1201 = 1165 + (N j + 36) by omega, Function.iterate_add_apply, source_path]
  have l2 : collatzT^[A j + 1228] (Q j - 1) = collatzT^[1165] (3 ^ (A j + 63) - 1) := by
    rw [show A j + 1228 = 1165 + (A j + 63) by omega, Function.iterate_add_apply, donor_path]
  have hm := meeting j hj
  exact ⟨three_dvd_N j, ⟨R j - 1, (nn_mul j).symm⟩, R_canonical j, Q_canonical j, Q_lt_R j,
    l1.trans (hm.trans l2.symm), l2.trans hm.symm, hm⟩

end Collatz.L12433
