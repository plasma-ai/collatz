/-
Collatz/ModelsComputation/L7600_ExpandingPeriodicLocalOrder/Proof.lean
-- proof of claim L7600.

Wiki claim: wiki/theory/models_computation/L7600_expanding_periodic_local_order
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The affine iterate of a parity word is `(3 ^ k * x + wordC w) / 2 ^ L`
  with `wordC` the front recursion `wordC (b :: w) = [b] * 3 ^ k(w) +
  2 * wordC w` (`affIter_eq`); a natural number follows the word exactly
  when `2 ^ L` divides `3 ^ k * x + wordC w`, and then `2 ^ L` times the
  `L`-th shortcut iterate is that number (`follows_iff`,
  `follows_iterate`).
* Residue transfer: a natural number congruent to `rho` modulo `2 ^ M`
  satisfies the divisibility `2 ^ M ∣ D * x - C` in the integers
  (`dvd_of_cong`).
* Witness (the first conclusion): a large positive `x` congruent to `rho`
  modulo `2 ^ (h + L)` follows the word, every source on its path
  exceeds one, so edge inclusion and transitivity give `R x y` with
  `y = T^L x` (`chain`); `y > x` since `3 ^ k > 2 ^ L`, and the affine
  identity `2 ^ L (y - rho) = 3 ^ k (x - rho)` gives `y ≡ rho` modulo
  `2 ^ h` (`witness`).
* Density: a prescribed residue is the cylinder of a parity word `u`;
  appending `j` odd steps makes `w = u ++ 1^j` expanding, and the
  periodic point of `w` lies in the cylinder of `u` (`exists_close`,
  `dense_expandingPoints`).
* The local obstruction is the witness conclusion read at every
  expanding point.
-/
import Collatz.ModelsComputation.L7600_ExpandingPeriodicLocalOrder.Statement

namespace Collatz.L7600

/-- The constant `C` of the affine iterate, by the front recursion. -/
def wordC : List Bool → ℕ
  | [] => 0
  | b :: w => (if b then 3 ^ w.count true else 0) + 2 * wordC w

/-- A natural number follows the parity word along the shortcut map. -/
def Follows : List Bool → ℕ → Prop
  | [], _ => True
  | b :: w, x => (b = true ↔ x % 2 = 1) ∧ Follows w (collatzT x)

theorem affIter_eq (w : List Bool) (x : ℚ) :
    affIter w x = (3 ^ w.count true * x + wordC w) / 2 ^ w.length := by
  induction w generalizing x with
  | nil => simp [affIter, wordC]
  | cons b w ih =>
    rw [affIter, ih]
    cases b <;> simp [affStep, wordC, pow_succ] <;> field_simp <;> ring

theorem isRho_iff (w : List Bool) (rho : ℤ_[2]) :
    IsRho w rho ↔
      (((2 : ℤ) ^ w.length - 3 ^ w.count true : ℤ) : ℤ_[2]) * rho = (wordC w : ℤ_[2]) := by
  constructor
  · rintro ⟨C, hC, h⟩
    have h0 := hC 0
    rw [affIter_eq] at h0
    have : (C : ℚ) = wordC w := by
      have h2 : (2 : ℚ) ^ w.length ≠ 0 := by positivity
      field_simp at h0
      simpa using h0.symm
    have hC' : C = wordC w := by exact_mod_cast this
    rw [← hC']
    exact h
  · intro h
    exact ⟨wordC w, fun x => affIter_eq w x, h⟩

theorem step_identity (b : Bool) (w : List Bool) (x : ℕ) (hb : b = true ↔ x % 2 = 1) :
    3 ^ (b :: w).count true * x + wordC (b :: w)
      = 2 * (3 ^ w.count true * collatzT x + wordC w) := by
  cases b
  · have hx : x % 2 = 0 := by simpa using hb
    have h2 : collatzT x = x / 2 := collatzT_of_even hx
    have hx2 : x = 2 * (x / 2) := by omega
    simp only [wordC, List.count_cons, h2]
    simp
    generalize x / 2 = q at hx2 ⊢
    subst hx2
    ring
  · have hx : x % 2 = 1 := by simpa using hb
    have h2 : collatzT x = (3 * x + 1) / 2 := collatzT_of_odd hx
    have hx2 : 3 * x + 1 = 2 * ((3 * x + 1) / 2) := by omega
    simp only [wordC, List.count_cons, h2]
    simp [pow_succ]
    generalize (3 * x + 1) / 2 = q at hx2 ⊢
    calc _ = 3 ^ w.count true * (3 * x + 1) + 2 * wordC w := by ring
      _ = _ := by rw [hx2]; ring

theorem step_mismatch (b : Bool) (w : List Bool) (x : ℕ) (hb : ¬ (b = true ↔ x % 2 = 1)) :
    (3 ^ (b :: w).count true * x + wordC (b :: w)) % 2 = 1 := by
  have h3 : ∀ c : ℕ, Odd (3 ^ c) := fun c => Odd.pow (by decide)
  cases b
  · have hx : x % 2 = 1 := by simpa using hb
    have : Odd (3 ^ (false :: w).count true * x + wordC (false :: w)) := by
      simp only [wordC, List.count_cons]
      simpa using Odd.add_even (Odd.mul (h3 _) (Nat.odd_iff.2 hx)) (even_two_mul _)
    exact Nat.odd_iff.1 this
  · have hx : x % 2 = 0 := by simpa using hb
    have : Odd (3 ^ (true :: w).count true * x + wordC (true :: w)) := by
      simp only [wordC, List.count_cons]
      have hxe : Even x := Nat.even_iff.2 hx
      have := Even.add_odd (Even.mul_left hxe (3 ^ (w.count true + 1)))
        (Odd.add_even (h3 (w.count true)) (even_two_mul (wordC w)))
      simpa using this
    exact Nat.odd_iff.1 this

theorem follows_iff (w : List Bool) (x : ℕ) :
    Follows w x ↔ 2 ^ w.length ∣ 3 ^ w.count true * x + wordC w := by
  induction w generalizing x with
  | nil => simp [Follows, wordC]
  | cons b w ih =>
    by_cases hb : b = true ↔ x % 2 = 1
    · rw [Follows, step_identity b w x hb, List.length_cons, pow_succ, mul_comm (2 ^ w.length) 2,
        Nat.mul_dvd_mul_iff_left (by norm_num), ← ih]
      simp [hb]
    · have h := step_mismatch b w x hb
      have hnd : ¬ 2 ^ (b :: w).length ∣ 3 ^ (b :: w).count true * x + wordC (b :: w) := by
        intro hd
        have : 2 ∣ 3 ^ (b :: w).count true * x + wordC (b :: w) :=
          (dvd_pow_self 2 (by simp)).trans hd
        omega
      simp only [Follows]
      constructor
      · rintro ⟨h', _⟩
        exact absurd h' hb
      · intro hd
        exact absurd hd hnd

theorem follows_iterate (w : List Bool) (x : ℕ) (h : Follows w x) :
    2 ^ w.length * collatzT^[w.length] x = 3 ^ w.count true * x + wordC w := by
  induction w generalizing x with
  | nil => simp [wordC]
  | cons b w ih =>
    obtain ⟨hb, hf⟩ := h
    rw [step_identity b w x hb, List.length_cons, Function.iterate_succ_apply, pow_succ,
      mul_comm (2 ^ w.length) 2, mul_assoc, ih _ hf]

theorem collatzT_pos {x : ℕ} (hx : 0 < x) : 0 < collatzT x := by
  unfold collatzT
  split_ifs <;> omega

theorem le_two_mul_collatzT (x : ℕ) : x ≤ 2 * collatzT x := by
  unfold collatzT
  split_ifs <;> omega

theorem iterate_pos (n x : ℕ) (hx : 0 < x) : 0 < collatzT^[n] x := by
  induction n generalizing x with
  | zero => simpa using hx
  | succ n ih => rw [Function.iterate_succ_apply]; exact ih _ (collatzT_pos hx)

/-- Edge inclusion and transitivity along a path whose sources exceed one. -/
theorem chain (R : ℕ → ℕ → Prop) (hT : IsPosTrans R) (hE : ∀ n : ℕ, 1 < n → R n (collatzT n))
    (n x : ℕ) (hn : 1 ≤ n) (hx : 2 ^ n < x) : R x (collatzT^[n] x) := by
  induction n generalizing x with
  | zero => omega
  | succ n ih =>
    have hx1 : 1 < x := by
      have : 2 ≤ 2 ^ (n + 1) := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (n + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    have hx0 : 0 < x := by omega
    rw [Function.iterate_succ_apply]
    rcases Nat.eq_zero_or_pos n with rfl | hn'
    · simpa using hE x hx1
    · have h2 : 2 ^ n < collatzT x := by
        have := le_two_mul_collatzT x
        have : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
        omega
      exact hT x (collatzT x) _ hx0 (collatzT_pos hx0)
        (iterate_pos n _ (collatzT_pos hx0)) (hE x hx1) (ih (collatzT x) hn' h2)

/-- Divisibility by `2 ^ n` in `ℤ_[2]` of an integer is divisibility in `ℤ`. -/
theorem int_dvd_of_padic {k : ℤ} {n : ℕ} (h : (2 : ℤ_[2]) ^ n ∣ (k : ℤ_[2])) :
    (2 : ℤ) ^ n ∣ k := by
  have h1 : (k : ℤ_[2]) ∈ Ideal.span {((2 : ℕ) : ℤ_[2]) ^ n} := by
    rw [Ideal.mem_span_singleton]
    simpa using h
  have h2 := (PadicInt.norm_le_pow_iff_mem_span_pow _ _).2 h1
  have h3 := PadicInt.norm_int_le_pow_iff_dvd.1 h2
  simpa using h3

theorem dvd_of_cong (w : List Bool) (rho : ℤ_[2]) (hrho : IsRho w rho) (M x : ℕ)
    (hx : Cong M x rho) :
    (2 : ℤ) ^ M ∣ ((2 : ℤ) ^ w.length - 3 ^ w.count true) * x - wordC w := by
  rw [isRho_iff] at hrho
  apply int_dvd_of_padic
  have : ((((2 : ℤ) ^ w.length - 3 ^ w.count true) * x - wordC w : ℤ) : ℤ_[2])
      = (((2 : ℤ) ^ w.length - 3 ^ w.count true : ℤ) : ℤ_[2]) * ((x : ℤ_[2]) - rho) := by
    push_cast at hrho ⊢
    rw [mul_sub, hrho]
  rw [this]
  exact Dvd.dvd.mul_left hx _

theorem exists_cong (rho : ℤ_[2]) (M t : ℕ) : ∃ x : ℕ, t < x ∧ Cong M x rho := by
  refine ⟨rho.appr M + 2 ^ M * (t + 1), ?_, ?_⟩
  · have : 1 ≤ 2 ^ M := Nat.one_le_two_pow
    nlinarith
  · have h := PadicInt.appr_spec M rho
    rw [Ideal.mem_span_singleton] at h
    unfold Cong
    have : ((rho.appr M + 2 ^ M * (t + 1) : ℕ) : ℤ_[2]) - rho
        = -(rho - (rho.appr M : ℕ)) + 2 ^ M * (t + 1 : ℕ) := by
      push_cast; ring
    rw [this]
    exact dvd_add (dvd_neg.2 (by simpa using h)) (dvd_mul_right _ _)

theorem cong_mono {h M : ℕ} {x : ℕ} {rho : ℤ_[2]} (hM : h ≤ M) (hx : Cong M x rho) :
    Cong h x rho :=
  (pow_dvd_pow _ hM).trans hx

theorem one_le_length (w : List Bool) (hw : 2 ^ w.length < 3 ^ w.count true) : 1 ≤ w.length := by
  rcases Nat.eq_zero_or_pos w.length with h0 | h0
  · rw [List.length_eq_zero_iff] at h0
    subst h0
    simp at hw
  · exact h0

theorem padic_dvd_of_int {k : ℤ} {n : ℕ} (h : (2 : ℤ) ^ n ∣ k) :
    (2 : ℤ_[2]) ^ n ∣ (k : ℤ_[2]) := by
  obtain ⟨c, rfl⟩ := h
  exact ⟨c, by push_cast; ring⟩

theorem witness (R : ℕ → ℕ → Prop) (hT : IsPosTrans R) (hE : ∀ n : ℕ, 1 < n → R n (collatzT n))
    (w : List Bool) (rho : ℤ_[2]) (hw : 2 ^ w.length < 3 ^ w.count true) (hrho : IsRho w rho)
    (h : ℕ) : ∃ x y : ℕ, 0 < x ∧ x < y ∧ Cong h x rho ∧ Cong h y rho ∧ R x y := by
  have hL : 1 ≤ w.length := one_le_length w hw
  obtain ⟨x, hxt, hx⟩ := exists_cong rho (h + w.length) (2 ^ w.length)
  have hxpos : 0 < x := lt_of_le_of_lt (Nat.zero_le _) hxt
  -- the word is followed
  have hdvd := dvd_of_cong w rho hrho _ x hx
  have hdvd2 : (2 : ℤ) ^ w.length ∣ ((3 ^ w.count true * x + wordC w : ℕ) : ℤ) := by
    have h1 : (2 : ℤ) ^ w.length ∣ ((2 : ℤ) ^ w.length - 3 ^ w.count true) * x - wordC w :=
      (pow_dvd_pow _ (Nat.le_add_left _ _)).trans hdvd
    have h2 : (2 : ℤ) ^ w.length ∣ (2 : ℤ) ^ w.length * x := dvd_mul_right _ _
    have := dvd_sub h2 h1
    push_cast
    convert this using 1
    ring
  have hfol : Follows w x := (follows_iff w x).2 (by exact_mod_cast hdvd2)
  have hiter := follows_iterate w x hfol
  set y := collatzT^[w.length] x with hy
  have hxy : x < y := by
    have h2L : 0 < 2 ^ w.length := by positivity
    by_contra hcon
    push Not at hcon
    have := Nat.mul_le_mul_left (2 ^ w.length) hcon
    nlinarith
  refine ⟨x, y, hxpos, hxy, cong_mono (Nat.le_add_right _ _) hx, ?_, ?_⟩
  · -- the affine identity
    have hrho' := (isRho_iff w rho).1 hrho
    have hx' := hx
    obtain ⟨c, hc⟩ := hx'
    have hid : (2 : ℤ_[2]) ^ w.length * ((y : ℤ_[2]) - rho)
        = (3 : ℤ_[2]) ^ w.count true * ((x : ℤ_[2]) - rho) := by
      have hc : ((2 ^ w.length * y : ℕ) : ℤ_[2]) = ((3 ^ w.count true * x + wordC w : ℕ) : ℤ_[2]) :=
        by rw [hiter]
      push_cast at hc hrho'
      linear_combination hc - hrho'
    rw [hc] at hid
    have hne : (2 : ℤ_[2]) ^ w.length ≠ 0 := pow_ne_zero _ (by norm_num)
    have : (y : ℤ_[2]) - rho = 2 ^ h * ((3 : ℤ_[2]) ^ w.count true * c) := by
      apply mul_left_cancel₀ hne
      rw [hid, pow_add]
      ring
    unfold Cong
    rw [this]
    exact dvd_mul_right _ _
  · exact chain R hT hE w.length x hL hxt

theorem follows_append_left (u v : List Bool) (x : ℕ) (h : Follows (u ++ v) x) : Follows u x := by
  induction u generalizing x with
  | nil => trivial
  | cons b u ih => exact ⟨h.1, ih _ h.2⟩

theorem exists_follows (K x : ℕ) : ∃ u : List Bool, u.length = K ∧ Follows u x := by
  induction K generalizing x with
  | zero => exact ⟨[], rfl, trivial⟩
  | succ K ih =>
    obtain ⟨u, hu, hf⟩ := ih (collatzT x)
    exact ⟨decide (x % 2 = 1) :: u, by simp [hu], by simpa [Follows] using hf⟩

/-- Two naturals following the same word are congruent modulo `2 ^ L`. -/
theorem dvd_sub_of_follows (u : List Bool) (x x' : ℕ) (hx : Follows u x) (hx' : Follows u x') :
    (2 : ℤ) ^ u.length ∣ (x : ℤ) - x' := by
  have h1 := (follows_iff u x).1 hx
  have h2 := (follows_iff u x').1 hx'
  have h1' : (2 : ℤ) ^ u.length ∣ ((3 ^ u.count true * x + wordC u : ℕ) : ℤ) := by exact_mod_cast h1
  have h2' : (2 : ℤ) ^ u.length ∣ ((3 ^ u.count true * x' + wordC u : ℕ) : ℤ) := by exact_mod_cast h2
  have h3 := dvd_sub h1' h2'
  have h4 : (2 : ℤ) ^ u.length ∣ (3 : ℤ) ^ u.count true * ((x : ℤ) - x') := by
    convert h3 using 1
    push_cast
    ring
  have hcop : IsCoprime ((2 : ℤ) ^ u.length) ((3 : ℤ) ^ u.count true) :=
    IsCoprime.pow ⟨-1, 1, by norm_num⟩
  exact hcop.dvd_of_dvd_mul_left h4

theorem exists_rho (w : List Bool) (hL : 1 ≤ w.length) : ∃ rho : ℤ_[2], IsRho w rho := by
  have hodd : Odd ((2 : ℤ) ^ w.length - 3 ^ w.count true) :=
    Even.sub_odd (by simp [Nat.pos_iff_ne_zero.1 hL, parity_simps]) (Odd.pow (by decide))
  have hunit : IsUnit ((((2 : ℤ) ^ w.length - 3 ^ w.count true : ℤ)) : ℤ_[2]) := by
    rw [PadicInt.isUnit_iff]
    refine le_antisymm (PadicInt.norm_le_one _) ?_
    by_contra hlt
    push Not at hlt
    have := (PadicInt.norm_int_lt_one_iff_dvd _).1 hlt
    have h2 : (2 : ℤ) ∣ (2 : ℤ) ^ w.length - 3 ^ w.count true := by simpa using this
    exact (Int.not_even_iff_odd.2 hodd) (even_iff_two_dvd.2 h2)
  obtain ⟨b, hb⟩ := hunit.exists_right_inv
  refine ⟨(wordC w : ℤ_[2]) * b, (isRho_iff w _).2 ?_⟩
  rw [mul_left_comm, hb, mul_one]

theorem exists_close (z : ℤ_[2]) (K : ℕ) :
    ∃ rho ∈ expandingPoints, (2 : ℤ_[2]) ^ K ∣ z - rho := by
  obtain ⟨u, hu, hfu⟩ := exists_follows K (z.appr K)
  -- the number of appended odd steps
  obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt ((2 : ℝ) ^ K) (by norm_num : (1 : ℝ) < 3 / 2)
  have hj' : 2 ^ (K + j) < 3 ^ (u.count true + j) := by
    have h1 : (2 : ℝ) ^ (K + j) < 3 ^ j := by
      rw [div_pow, lt_div_iff₀ (by positivity)] at hj
      rw [pow_add]
      exact hj
    have h2 : (3 : ℝ) ^ j ≤ 3 ^ (u.count true + j) :=
      pow_le_pow_right₀ (by norm_num) (Nat.le_add_left _ _)
    exact_mod_cast h1.trans_le h2
  set w := u ++ List.replicate j true with hw
  have hwl : w.length = K + j := by simp [hw, hu]
  have hwc : w.count true = u.count true + j := by simp [hw]
  have hexp : 2 ^ w.length < 3 ^ w.count true := by rw [hwl, hwc]; exact hj'
  have hL : 1 ≤ w.length := one_le_length w hexp
  obtain ⟨rho, hrho⟩ := exists_rho w hL
  refine ⟨rho, ⟨w, hexp, hrho⟩, ?_⟩
  obtain ⟨x', hx't, hx'⟩ := exists_cong rho w.length 0
  have hdvd := dvd_of_cong w rho hrho _ x' hx'
  have hdvd2 : (2 : ℤ) ^ w.length ∣ ((3 ^ w.count true * x' + wordC w : ℕ) : ℤ) := by
    have h2 : (2 : ℤ) ^ w.length ∣ (2 : ℤ) ^ w.length * x' := dvd_mul_right _ _
    have := dvd_sub h2 hdvd
    push_cast
    convert this using 1
    ring
  have hfol : Follows w x' := (follows_iff w x').2 (by exact_mod_cast hdvd2)
  have hfu' : Follows u x' := follows_append_left u _ x' hfol
  have h1 := dvd_sub_of_follows u x' _ hfu' hfu
  rw [hu] at h1
  have h2 : (2 : ℤ_[2]) ^ K ∣ ((z.appr K : ℕ) : ℤ_[2]) - (x' : ℤ_[2]) := by
    have h3 := padic_dvd_of_int (Int.dvd_neg.2 h1)
    have : ((z.appr K : ℕ) : ℤ_[2]) - (x' : ℤ_[2]) = ((-((x' : ℤ) - (z.appr K : ℕ)) : ℤ) : ℤ_[2]) := by
      push_cast; ring
    rw [this]
    exact h3
  have h3 : (2 : ℤ_[2]) ^ K ∣ z - ((z.appr K : ℕ) : ℤ_[2]) := by
    have := PadicInt.appr_spec K z
    rw [Ideal.mem_span_singleton] at this
    simpa using this
  have h4 : (2 : ℤ_[2]) ^ K ∣ (x' : ℤ_[2]) - rho :=
    cong_mono (by omega) hx'
  have : z - rho = (z - ((z.appr K : ℕ) : ℤ_[2])) + (((z.appr K : ℕ) : ℤ_[2]) - (x' : ℤ_[2]))
      + ((x' : ℤ_[2]) - rho) := by ring
  rw [this]
  exact dvd_add (dvd_add h3 h2) h4

theorem dense_expandingPoints : Dense expandingPoints := by
  rw [Metric.dense_iff]
  intro z r hr
  obtain ⟨K, hK⟩ := exists_pow_lt_of_lt_one hr (by norm_num : (1 / 2 : ℝ) < 1)
  obtain ⟨rho, hrho, hd⟩ := exists_close z K
  refine ⟨rho, ?_, hrho⟩
  rw [Metric.mem_ball, dist_eq_norm, norm_sub_rev]
  have h1 : z - rho ∈ (Ideal.span {((2 : ℕ) : ℤ_[2]) ^ K} : Ideal ℤ_[2]) := by
    rw [Ideal.mem_span_singleton]
    simpa using hd
  have h2 := (PadicInt.norm_le_pow_iff_mem_span_pow _ _).2 h1
  refine lt_of_le_of_lt h2 ?_
  have : ((2 : ℕ) : ℝ) ^ (-(K : ℤ)) = (1 / 2) ^ K := by
    rw [zpow_neg, zpow_natCast]
    simp
  rw [this]
  exact hK

theorem claim : statement := by
  intro R hT hE
  refine ⟨fun w rho hw hrho h => witness R hT hE w rho hw hrho h, dense_expandingPoints, ?_⟩
  rintro rho ⟨w, hw, hrho⟩ ⟨h, hh⟩
  obtain ⟨x, y, hx, hxy, cx, cy, hR⟩ := witness R hT hE w rho hw hrho h
  exact hh x y hx hxy cx cy hR

end Collatz.L7600
