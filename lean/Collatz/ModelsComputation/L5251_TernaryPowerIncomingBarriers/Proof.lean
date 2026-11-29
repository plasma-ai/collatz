/-
Collatz/ModelsComputation/L5251_TernaryPowerIncomingBarriers/Proof.lean
-- proof of claim L5251.

Wiki claim: wiki/theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Part 1 (no smaller direct parent): the fiber of `pi(3^d)` is `{3^d, m}`
  (`burstPi_three_pow_eq`); `3^d` is excluded mod 3, and for `m` the
  endpoint `N = 2^k 3^(d+1) + 2^k + 1` has 3-adic valuation `1 + v3(k)`
  by lifting the exponent, which forces the rank above `4 * 3^d`.
* Part 2 (inverse odd-count boundary): the shortcut map on integers `Tz`,
  the pair lemma (`pair_lemma`: two integers differing by `2^s e` follow
  the same parities for `s` steps and their images differ by
  `3^q e`), the shadow `c = m - 2^(t-1) 3^(d+1-q)`, zero's unique
  integer predecessor, and sign separation.
-/
import Collatz.ModelsComputation.L5251_TernaryPowerIncomingBarriers.Statement
import Mathlib.NumberTheory.Multiplicity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Collatz.L5251

/-! Part 2: the integer shortcut map and the shadow argument -/

/-- The shortcut map on integers. -/
def Tz (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- Odd letters among the first `s` steps of the `Tz`-orbit. -/
def oddc (x : ℤ) : ℕ → ℕ
  | 0 => 0
  | s + 1 => (if x % 2 = 1 then 1 else 0) + oddc (Tz x) s

theorem Tz_spec (x : ℤ) :
    (x % 2 = 0 ∧ 2 * Tz x = x) ∨ (x % 2 = 1 ∧ 2 * Tz x = 3 * x + 1) := by
  unfold Tz
  by_cases h : x % 2 = 0
  · left; refine ⟨h, ?_⟩; simp only [h, ite_true]; omega
  · right; refine ⟨by omega, ?_⟩; simp only [h, ite_false]; omega

theorem pair_lemma : ∀ s : ℕ, ∀ x y e : ℤ, x - y = 2 ^ s * e →
    oddc x s = oddc y s ∧ Tz^[s] x - Tz^[s] y = 3 ^ oddc x s * e := by
  intro s
  induction s with
  | zero => intro x y e h; exact ⟨rfl, by simp only [oddc, pow_zero, one_mul, Function.iterate_zero, id]; simpa using h⟩
  | succ s ih =>
    intro x y e h
    obtain ⟨f, hf⟩ : ∃ f : ℤ, f = 2 ^ s * e := ⟨_, rfl⟩
    have h' : x - y = 2 * f := by rw [h, hf, pow_succ]; ring
    rcases Tz_spec x with ⟨hx, hx2⟩ | ⟨hx, hx2⟩ <;> rcases Tz_spec y with ⟨hy, hy2⟩ | ⟨hy, hy2⟩
    · have := ih (Tz x) (Tz y) e (by rw [← hf]; omega)
      refine ⟨?_, ?_⟩
      · simp only [oddc, hx, hy]; simpa using this.1
      · rw [Function.iterate_succ_apply, Function.iterate_succ_apply]
        simpa [oddc, hx] using this.2
    · omega
    · omega
    · have := ih (Tz x) (Tz y) (3 * e) (by rw [pow_succ] at h; rw [show 2 ^ s * (3 * e) = 3 * f by rw [hf]; ring]; omega)
      refine ⟨?_, ?_⟩
      · simp only [oddc, hx, hy]; simpa using this.1
      · rw [Function.iterate_succ_apply, Function.iterate_succ_apply]
        have h2 := this.2
        simp only [oddc, hx, ite_true]
        rw [h2, pow_add]; ring


theorem oddc_succ_end : ∀ s : ℕ, ∀ x : ℤ,
    oddc x (s + 1) = oddc x s + (if Tz^[s] x % 2 = 1 then 1 else 0) := by
  intro s
  induction s with
  | zero => intro x; simp only [oddc, Function.iterate_zero, id]; by_cases h : x % 2 = 1 <;> simp [h]
  | succ s ih =>
    intro x
    rw [oddc, ih, Function.iterate_succ_apply, oddc]
    ring

theorem affine_lemma : ∀ s : ℕ, ∀ x : ℤ, ∃ B : ℤ, 0 ≤ B ∧
    2 ^ s * Tz^[s] x = 3 ^ oddc x s * x + B := by
  intro s
  induction s with
  | zero => intro x; exact ⟨0, le_refl _, by simp [oddc]⟩
  | succ s ih =>
    intro x
    obtain ⟨B, hB, h⟩ := ih (Tz x)
    rw [Function.iterate_succ_apply]
    rcases Tz_spec x with ⟨hx, hx2⟩ | ⟨hx, hx2⟩
    · refine ⟨2 * B, by omega, ?_⟩
      have e1 : oddc x (s + 1) = oddc (Tz x) s := by simp [oddc, hx]
      rw [e1]
      linear_combination 2 * h + 3 ^ oddc (Tz x) s * hx2
    · refine ⟨3 ^ oddc (Tz x) s + 2 * B, by positivity, ?_⟩
      have e1 : oddc x (s + 1) = oddc (Tz x) s + 1 := by simp [oddc, hx, add_comm]
      rw [e1]
      linear_combination 2 * h + 3 ^ oddc (Tz x) s * hx2

theorem Tz_iter_nonpos : ∀ s : ℕ, ∀ x : ℤ, x ≤ 0 → Tz^[s] x ≤ 0 := by
  intro s
  induction s with
  | zero => intro x hx; simpa using hx
  | succ s ih =>
    intro x hx
    rw [Function.iterate_succ_apply]
    apply ih
    rcases Tz_spec x with ⟨hx', hx2⟩ | ⟨hx', hx2⟩ <;> omega

theorem Tz_iter_eq_zero : ∀ s : ℕ, ∀ x : ℤ, Tz^[s] x = 0 → x = 0 := by
  intro s
  induction s with
  | zero => intro x hx; simpa using hx
  | succ s ih =>
    intro x hx
    rw [Function.iterate_succ_apply] at hx
    have := ih _ hx
    rcases Tz_spec x with ⟨hx', hx2⟩ | ⟨hx', hx2⟩ <;> omega

theorem oddc_zero : ∀ s : ℕ, oddc 0 s = 0 := by
  intro s
  induction s with
  | zero => rfl
  | succ s ih =>
    have h0 : Tz 0 = 0 := by simp [Tz]
    simp [oddc, h0, ih]

theorem cast_collatzT (n : ℕ) : ((collatzT n : ℕ) : ℤ) = Tz (n : ℤ) := by
  unfold collatzT Tz
  by_cases h : n % 2 = 0
  · have h' : (n : ℤ) % 2 = 0 := by omega
    simp only [h, h', ite_true]; omega
  · have h' : ¬ (n : ℤ) % 2 = 0 := by omega
    simp only [h, h', ite_false]; omega

theorem cast_iterate (i : ℕ) : ∀ n : ℕ, ((collatzT^[i] n : ℕ) : ℤ) = Tz^[i] (n : ℤ) := by
  induction i with
  | zero => intro n; simp
  | succ i ih =>
    intro n
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, ← cast_collatzT]
    exact ih _

theorem oddSteps_succ (m t : ℕ) :
    oddSteps m (t + 1) = (if m % 2 = 1 then 1 else 0) + oddSteps (collatzT m) t := by
  unfold oddSteps
  rw [Finset.card_filter, Finset.sum_range_succ', Finset.card_filter]
  simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
  rw [add_comm]
  congr

theorem oddSteps_eq_oddc : ∀ t : ℕ, ∀ m : ℕ, oddSteps m t = oddc (m : ℤ) t := by
  intro t
  induction t with
  | zero => intro m; simp [oddSteps, oddc]
  | succ t ih =>
    intro m
    rw [oddSteps_succ, ih, oddc, ← cast_collatzT]
    by_cases h : m % 2 = 1
    · have h' : (m : ℤ) % 2 = 1 := by omega
      simp [h, h']
    · have h' : ¬ (m : ℤ) % 2 = 1 := by omega
      simp [h, h']

theorem part2 (d : ℕ) (_hd : 1 ≤ d) (m : ℕ) (hm : 0 < m) (hmd : m < 3 ^ d) (t : ℕ)
    (ht : collatzT^[t] m = (3 ^ (d + 1) + 1) / 2) : d + 1 < oddSteps m t := by
  by_contra hq
  push Not at hq
  have hodd : Odd (3 ^ (d + 1)) := Odd.pow (by decide)
  have hodd' : (3 ^ (d + 1)) % 2 = 1 := Nat.odd_iff.mp hodd
  have h3 : 3 ^ (d + 1) = 3 * 3 ^ d := by ring
  have hpos : 0 < 3 ^ d := by positivity
  rcases t with _ | s
  · simp at ht
    omega
  obtain ⟨M, hMdef⟩ : ∃ M : ℕ, M = (3 ^ (d + 1) + 1) / 2 := ⟨_, rfl⟩
  have hM : 2 * M = 3 ^ (d + 1) + 1 := by omega
  have hMz : 2 * (M : ℤ) = 3 ^ (d + 1) + 1 := by exact_mod_cast hM
  rw [← hMdef] at ht
  -- the last step of the trajectory
  rw [Function.iterate_succ_apply'] at ht
  have hlast : Tz ((collatzT^[s] m : ℕ) : ℤ) = M := by
    rw [← cast_collatzT, ht]
  rw [cast_iterate] at hlast
  have hq' := hq
  rw [oddSteps_eq_oddc, oddc_succ_end] at hq'
  obtain ⟨q, hqdef⟩ : ∃ q : ℕ, q = oddc (m : ℤ) (s + 1) := ⟨_, rfl⟩
  rw [oddSteps_eq_oddc, ← hqdef] at hq
  rw [oddc_succ_end] at hqdef
  have hqle : q ≤ d + 1 := hq
  obtain ⟨c, hc⟩ : ∃ c : ℤ, c = (m : ℤ) - 2 ^ s * 3 ^ (d + 1 - q) := ⟨_, rfl⟩
  obtain ⟨hq1, hq2⟩ := pair_lemma s (m : ℤ) c (3 ^ (d + 1 - q)) (by rw [hc]; ring)
  have h2s : (1 : ℤ) ≤ 2 ^ s := one_le_pow₀ (by norm_num)
  have hP : (0 : ℤ) < 3 ^ (d + 1 - q) := by positivity
  have hmz : (m : ℤ) < 3 ^ d := by exact_mod_cast hmd
  rcases Tz_spec (Tz^[s] (m : ℤ)) with ⟨hx, hx2⟩ | ⟨hx, hx2⟩
  · -- even last letter: the shadow reaches 1
    have hqq : q = oddc (m : ℤ) s := by rw [hqdef]; simp [hx]
    have hprod : (3 : ℤ) ^ oddc (m : ℤ) s * 3 ^ (d + 1 - q) = 3 ^ (d + 1) := by
      rw [← pow_add]; congr 1; omega
    have hcs : Tz^[s] c = 1 := by
      have : Tz^[s] (m : ℤ) = 3 ^ (d + 1) + 1 := by rw [hlast] at hx2; omega
      have h7 := hq2
      rw [hprod, this] at h7
      omega
    have hc1 : 1 ≤ c := by
      by_contra hcon
      have := Tz_iter_nonpos s c (by omega)
      omega
    obtain ⟨B, hB, hBe⟩ := affine_lemma s c
    rw [hcs, ← hq1, ← hqq] at hBe
    have h1 : (3 : ℤ) ^ q * c * 3 ^ (d + 1 - q) ≤ 2 ^ s * 3 ^ (d + 1 - q) := by
      apply mul_le_mul_of_nonneg_right _ hP.le
      linarith
    have h4 : (3 : ℤ) ^ q * c * 3 ^ (d + 1 - q) = c * 3 ^ (d + 1) := by
      rw [← hqq] at hprod; rw [← hprod]; ring
    have h5 : (0 : ℤ) < 3 ^ d := by positivity
    have h6 : (3 : ℤ) ^ (d + 1) = 3 * 3 ^ d := by ring
    nlinarith
  · -- odd last letter: the shadow reaches 0
    have hqq : q = oddc (m : ℤ) s + 1 := by rw [hqdef]; simp [hx]
    have hprod : (3 : ℤ) ^ oddc (m : ℤ) s * 3 ^ (d + 1 - q) = 3 ^ d := by
      rw [← pow_add]; congr 1; omega
    have ha : Tz^[s] (m : ℤ) = 3 ^ d := by
      rw [hlast] at hx2
      have h6 : (3 : ℤ) ^ (d + 1) = 3 * 3 ^ d := by ring
      omega
    have hcs : Tz^[s] c = 0 := by
      have := hq2
      rw [hprod, ha] at this
      omega
    have hc0 : c = 0 := Tz_iter_eq_zero s c hcs
    rw [hc0, oddc_zero] at hq1
    have hq1' : q = 1 := by omega
    rw [hq1'] at hc
    have : (1 : ℤ) * 3 ^ d ≤ 2 ^ s * 3 ^ (d + 1 - 1) := by
      simp only [Nat.add_sub_cancel]
      exact mul_le_mul_of_nonneg_right h2s (by positivity)
    simp only [Nat.add_sub_cancel] at hc this
    omega

/-! Part 1: no smaller direct parent of an odd power of three -/

theorem two_mul_le_two_pow {k : ℕ} (hk : 1 ≤ k) : 2 * k ≤ 2 ^ k := by
  induction k, hk using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    have : 2 ≤ 2 ^ k := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) hk
    rw [pow_succ]; omega

/-- For odd `k`, `3 ∣ 2^k + 1`. For even `k`, it is not. -/
theorem three_dvd_two_pow_add_one_iff {k : ℕ} : 3 ∣ 2 ^ k + 1 ↔ Odd k := by
  rcases Nat.even_or_odd' k with ⟨i, rfl | rfl⟩
  · have : 2 ^ (2 * i) % 3 = 1 := by
      rw [pow_mul, Nat.pow_mod]; norm_num
    simp only [Nat.not_odd_iff_even.mpr (even_two_mul i), iff_false]; omega
  · have : 2 ^ (2 * i + 1) % 3 = 2 := by
      rw [pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod]; norm_num
    simp only [odd_two_mul_add_one, iff_true]; omega

/-- The arithmetic core of part 1: the endpoint `2^k 3^(d+1) + 2^k + 1`
cannot equal `3^j v` with `gcd(v,3) = 1` and `2^j v < 3^d + 1`. -/
theorem arith_core (d k j v : ℕ) (hd : 1 ≤ d) (hj : 1 ≤ j) (hv3 : ¬ 3 ∣ v) (hv : 1 ≤ v)
    (hN : 3 ^ j * v = 2 ^ k * 3 ^ (d + 1) + 2 ^ k + 1) (hρ : 2 ^ j * v < 3 ^ d + 1) :
    False := by
  have h3d : 3 ≤ 3 ^ d := by
    calc 3 = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ d := Nat.pow_le_pow_right (by norm_num) hd
  have h3d1 : 3 ^ (d + 1) = 3 * 3 ^ d := by ring
  have h2k : 1 ≤ 2 ^ k := Nat.one_le_two_pow
  -- the endpoint is divisible by 3, so `k` is odd
  have h3N : 3 ∣ 3 ^ j * v := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) v
  have h3k : 3 ∣ 2 ^ k + 1 := by
    have : 3 ∣ 2 ^ k * 3 ^ (d + 1) := Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) _
    omega
  have hkodd : Odd k := three_dvd_two_pow_add_one_iff.mp h3k
  have hk1 : 1 ≤ k := hkodd.pos
  -- the rank bound forces `k < 3^d`
  have hkd : k < 3 ^ d := by
    by_contra hcon
    push Not at hcon
    have hρ1 : 1 ≤ 2 ^ j * v := Nat.mul_pos (by positivity) hv
    have h35 : 3 ^ (5 * j) < 2 ^ (8 * j) := by
      rw [pow_mul, pow_mul]; exact Nat.pow_lt_pow_left (by norm_num) (by omega)
    have h2j : 2 ^ j ≤ 2 ^ j * v := Nat.le_mul_of_pos_right _ hv
    have hv5 : 0 < v ^ 5 := by positivity
    have hA : (3 ^ j * v) ^ 5 < (2 ^ j * v) ^ 8 := by
      calc (3 ^ j * v) ^ 5 = 3 ^ (5 * j) * v ^ 5 := by ring
        _ < 2 ^ (8 * j) * v ^ 5 := Nat.mul_lt_mul_of_pos_right h35 hv5
        _ = (2 ^ j * v) ^ 5 * (2 ^ j) ^ 3 := by ring
        _ ≤ (2 ^ j * v) ^ 5 * (2 ^ j * v) ^ 3 :=
            Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h2j 3)
        _ = (2 ^ j * v) ^ 8 := by ring
    have hB : (2 ^ j * v) ^ 8 < (3 ^ d + 1) ^ 8 := Nat.pow_lt_pow_left hρ (by norm_num)
    have hC : 2 ^ k * (3 ^ d + 1) ≤ 3 ^ j * v := by
      rw [hN, h3d1]; nlinarith
    have hD : (2 ^ k * (3 ^ d + 1)) ^ 5 < (3 ^ d + 1) ^ 8 :=
      lt_of_le_of_lt (Nat.pow_le_pow_left hC 5) (lt_trans hA hB)
    have hE : (2 ^ k) ^ 5 < (3 ^ d + 1) ^ 3 := by
      have hR : 0 < (3 ^ d + 1) ^ 5 := by positivity
      have : (2 ^ k) ^ 5 * (3 ^ d + 1) ^ 5 < (3 ^ d + 1) ^ 3 * (3 ^ d + 1) ^ 5 := by
        calc (2 ^ k) ^ 5 * (3 ^ d + 1) ^ 5 = (2 ^ k * (3 ^ d + 1)) ^ 5 := by ring
          _ < (3 ^ d + 1) ^ 8 := hD
          _ = (3 ^ d + 1) ^ 3 * (3 ^ d + 1) ^ 5 := by ring
      exact lt_of_mul_lt_mul_right this (Nat.zero_le _)
    have hF : 3 ^ d + 1 < 2 ^ (3 ^ d + 1) := Nat.lt_two_pow_self
    have hG : (3 ^ d + 1) ^ 3 < (2 ^ (3 ^ d + 1)) ^ 3 := Nat.pow_lt_pow_left hF (by norm_num)
    have hH : 2 ^ (3 * (3 ^ d + 1)) ≤ 2 ^ (5 * k) :=
      Nat.pow_le_pow_right (by norm_num) (by omega)
    have : (2 ^ (3 ^ d + 1)) ^ 3 = 2 ^ (3 * (3 ^ d + 1)) := by ring
    have : (2 ^ k) ^ 5 = 2 ^ (5 * k) := by ring
    omega
  -- lifting the exponent
  have hlte : padicValNat 3 (2 ^ k + 1) = 1 + padicValNat 3 k := by
    have := padicValNat.pow_add_pow (p := 3) (x := 2) (y := 1) (by decide)
      (by norm_num) (by norm_num) hkodd
    simp only [one_pow] at this
    rw [this]
    norm_num [padicValNat.self]
  have hvk : padicValNat 3 k < d := by
    have h1 : 3 ^ padicValNat 3 k ≤ k := Nat.le_of_dvd (by omega) pow_padicValNat_dvd
    have : 3 ^ padicValNat 3 k < 3 ^ d := lt_of_le_of_lt h1 hkd
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp this
  obtain ⟨s, hs⟩ : ∃ s, s = 1 + padicValNat 3 k := ⟨_, rfl⟩
  have hsd : s ≤ d := by omega
  -- factor `2^k + 1 = 3^s u`
  obtain ⟨u, hu⟩ : 3 ^ s ∣ 2 ^ k + 1 := by
    rw [hs, ← hlte]; exact pow_padicValNat_dvd
  have hu3 : ¬ 3 ∣ u := by
    intro h3u
    have h1 : 3 ^ (padicValNat 3 (2 ^ k + 1) + 1) ∣ 2 ^ k + 1 := by
      rw [hlte, ← hs, pow_succ, hu]; exact Nat.mul_dvd_mul_left _ h3u
    exact pow_succ_padicValNat_not_dvd (by omega) h1
  have hW : 3 ^ j * v = 3 ^ s * (2 ^ k * 3 ^ (d + 1 - s) + u) := by
    have : 3 ^ (d + 1) = 3 ^ s * 3 ^ (d + 1 - s) := by rw [← pow_add]; congr 1; omega
    rw [hN, this]
    nlinarith
  have hW3 : ¬ 3 ∣ (2 ^ k * 3 ^ (d + 1 - s) + u) := by
    intro h
    have : 3 ∣ 2 ^ k * 3 ^ (d + 1 - s) := Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) _
    exact hu3 ((Nat.dvd_add_right this).mp h)
  have hjs : j = s := by
    have e1 : padicValNat 3 (3 ^ j * v) = j := by
      rw [padicValNat.mul (by positivity) (by omega), padicValNat.prime_pow,
        padicValNat.eq_zero_of_not_dvd hv3, add_zero]
    have e2 : padicValNat 3 (3 ^ s * (2 ^ k * 3 ^ (d + 1 - s) + u)) = s := by
      rw [padicValNat.mul (by positivity) (by omega), padicValNat.prime_pow,
        padicValNat.eq_zero_of_not_dvd hW3, add_zero]
    rw [hW] at e1
    omega
  -- the rank lower bound
  have h3k' : 3 ^ (j - 1) ≤ k := by
    have : 3 ^ padicValNat 3 k ≤ k := Nat.le_of_dvd (by omega) pow_padicValNat_dvd
    have e : j - 1 = padicValNat 3 k := by omega
    rwa [e]
  have h2k2 : 2 * k ≤ 2 ^ k := two_mul_le_two_pow hk1
  have h2j : 2 ≤ 2 ^ j := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) hj
  have hjj : 3 ^ j = 3 * 3 ^ (j - 1) := by rw [← pow_succ']; congr 1; omega
  have hkey : 4 * 3 ^ (j - 1) ≤ 2 ^ j * 2 ^ k := by nlinarith
  have hρN : (2 ^ j * v) * 3 ^ j = 2 ^ j * (3 ^ j * v) := by ring
  have hbig : 4 * 3 ^ d * 3 ^ j < (2 ^ j * v) * 3 ^ j := by
    rw [hρN, hN]
    have : 3 ^ (d + 1) = 3 * 3 ^ d := h3d1
    have hpos : 0 < 3 ^ j := by positivity
    nlinarith
  have := lt_of_mul_lt_mul_right hbig (Nat.zero_le _)
  omega

theorem three_pow_add_one_mod_eight {d : ℕ} (hd : Odd d) : (3 ^ d + 1) % 8 = 4 := by
  obtain ⟨e, rfl⟩ := hd
  have : 9 ^ e % 8 = 1 := by rw [Nat.pow_mod]; norm_num
  have h : 3 ^ (2 * e + 1) = 3 * 9 ^ e := by rw [pow_succ, pow_mul]; norm_num; ring
  rw [h]; omega

theorem burstPi_three_pow {d : ℕ} (hd : Odd d) :
    burstPi (3 ^ d) = (2, (3 ^ d + 1) / 4) := by
  have h8 := three_pow_add_one_mod_eight hd
  have hd1 : 1 ≤ d := hd.pos
  have h2 : padicValNat 2 (3 ^ d + 1) = 2 := by
    obtain ⟨u, hu⟩ : ∃ u, 3 ^ d + 1 = 4 * u := ⟨(3 ^ d + 1) / 4, by omega⟩
    have hu2 : ¬ 2 ∣ u := by omega
    rw [hu, padicValNat.mul (by norm_num) (by omega), padicValNat.eq_zero_of_not_dvd hu2]
    have : padicValNat 2 4 = 2 := by
      rw [show (4 : ℕ) = 2 ^ 2 by norm_num, padicValNat.prime_pow]
    omega
  have h3 : padicValNat 3 (3 ^ d + 1) = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    have : 3 ∣ 3 ^ d := dvd_pow_self 3 (by omega)
    omega
  unfold burstPi
  rw [h2, h3]
  norm_num

theorem burstPi_fiber {d : ℕ} (hd : Odd d) {n : ℕ} (hn : n % 2 = 1)
    (h : burstPi n = burstPi (3 ^ d)) : n = 3 ^ d ∨ 2 * n = 3 ^ (d + 1) + 1 := by
  rw [burstPi_three_pow hd] at h
  have h8 := three_pow_add_one_mod_eight hd
  unfold burstPi at h
  obtain ⟨k, hk⟩ : ∃ k, k = padicValNat 2 (n + 1) := ⟨_, rfl⟩
  obtain ⟨s, hs⟩ : ∃ s, s = padicValNat 3 (n + 1) := ⟨_, rfl⟩
  rw [← hk, ← hs] at h
  obtain ⟨h1, h2⟩ := Prod.mk.inj h
  have hdvd : 2 ^ k * 3 ^ s ∣ n + 1 := by
    rw [hk, hs]
    exact Nat.Coprime.mul_dvd_of_dvd_of_dvd (Nat.Coprime.pow _ _ (by decide : Nat.Coprime 2 3))
      pow_padicValNat_dvd pow_padicValNat_dvd
  have hmul := Nat.mul_div_cancel' hdvd
  rw [h2] at hmul
  have hk1 : 1 ≤ k := by
    rw [hk]; exact one_le_padicValNat_of_dvd (by omega) (by omega)
  have : k = 1 ∨ k = 2 := by omega
  rcases this with rfl | rfl
  · have : s = 1 := by omega
    subst this
    right
    have h3 : 3 ^ (d + 1) = 3 * 3 ^ d := by ring
    omega
  · have : s = 0 := by omega
    subst this
    left
    omega

theorem part1 (d : ℕ) (hd : Odd d) (p : ℕ × ℕ) (hp : InX p) (hQ : burstQ p = burstPi (3 ^ d))
    (hlt : burstRho p < 3 ^ d + 1) : False := by
  obtain ⟨j, v⟩ := p
  obtain ⟨hj, hv, hcop, hne⟩ := hp
  simp only at hj hv hcop
  have hd1 : 1 ≤ d := hd.pos
  have hv2 : ¬ 2 ∣ v := by
    intro h
    have := Nat.dvd_gcd h (by norm_num : 2 ∣ 6)
    rw [hcop] at this
    omega
  have hv3 : ¬ 3 ∣ v := by
    intro h
    have := Nat.dvd_gcd h (by norm_num : 3 ∣ 6)
    rw [hcop] at this
    omega
  have h3j : 3 ≤ 3 ^ j := by
    calc 3 = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ j := Nat.pow_le_pow_right (by norm_num) hj
  have hNodd : (3 ^ j * v) % 2 = 1 := by
    have : (3 ^ j) % 2 = 1 := by rw [Nat.pow_mod]; norm_num
    rw [Nat.mul_mod, this]; omega
  have hN3 : 3 ≤ 3 ^ j * v := by nlinarith
  have hfac := two_pow_padicValNat_mul_oddPart (3 ^ j * v - 1)
  obtain ⟨n, hn⟩ : ∃ n, n = oddPart (3 ^ j * v - 1) := ⟨_, rfl⟩
  obtain ⟨ell, hell⟩ : ∃ ell, ell = padicValNat 2 (3 ^ j * v - 1) := ⟨_, rfl⟩
  rw [← hn, ← hell] at hfac
  have hn0 : n ≠ 0 := by intro h; rw [h] at hfac; omega
  have hnodd : n % 2 = 1 := by
    have e : padicValNat 2 (2 ^ ell * n) = ell := by
      rw [hfac, ← hell]
    rw [padicValNat.mul (by positivity) hn0, padicValNat.prime_pow] at e
    have : padicValNat 2 n = 0 := by omega
    rcases (padicValNat.eq_zero_iff.mp this) with h | h | h
    · omega
    · omega
    · omega
  have hell1 : 1 ≤ ell := by
    by_contra hcon
    have : ell = 0 := by omega
    rw [this] at hfac
    simp at hfac
    omega
  have hQ' : burstPi n = burstPi (3 ^ d) := by rw [hn]; exact hQ
  rcases burstPi_fiber hd hnodd hQ' with h | h
  · have h3 : 3 ∣ 3 ^ j * v := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) v
    have h3' : 3 ∣ 2 ^ ell * n := by
      rw [h]; exact Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) _
    omega
  · obtain ⟨k, hk⟩ : ∃ k, ell = k + 1 := ⟨ell - 1, by omega⟩
    rw [hk] at hfac
    have e : 2 ^ (k + 1) * n = 2 ^ k * (2 * n) := by ring
    rw [h] at e
    have e2 : 2 ^ k * (3 ^ (d + 1) + 1) = 2 ^ k * 3 ^ (d + 1) + 2 ^ k := by ring
    exact arith_core d k j v hd1 hj hv3 hv (by omega) hlt

theorem claim : statement := by
  refine ⟨fun d hd p hp hQ => part1 d hd p hp hQ, ?_⟩
  intro d hd m hm hmd t ht
  exact part2 d hd m hm hmd t ht

end Collatz.L5251
