/-
Collatz/G1Tower/L829_FinitePdProfileCompletion/Proof.lean -- proof of
claim L829.

Wiki claim: wiki/theory/g1_tower/L829_finite_pd_profile_completion (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Letters and carries: the padded letter `bit v i` of `v 0^∞`, the prefix
  one-count `oc`, and the carry recursion; past the word both freeze
  (`oc_of_le`, `carry_of_le`), the carry is odd (`carry_odd`) and below
  `2^i 3^(O_i)` (`carry_lt`).
* Congruence: `seed_congr` reads `3^O n + C = 0 mod 2^M` off the inverse
  in `ZMod (2^M)`; with the odd carry it makes `n` odd, hence
  `0 < n < 2^M` (`seed_odd`, `seed_lt`).
* Prefix congruences: `carry_shift` splits the carry at any prefix, so
  `2^i ∣ 3^(O_i) n + C_i` for `i <= M` (`dvd_prefix`), and `orbit_step`
  identifies the actual states `2^i T^i(n) = 3^(O_i) n + C_i` with parity
  `w_i` (`orbit_eq`, `orbit_parity`).
* Endpoint: `2^M q = 3^O n + C` (`endpoint_eq`) with `C < 2^L 3^O <= 2^M`
  gives `1 <= q <= 3^O` (`endpoint_pos`, `endpoint_le`).
* Later scores: `T(x) + 1 <= (3/2)(x + 1)` and `2^d(x) <= x + 1` give
  `2^(3d(T^k q)) 8^k <= (q + 1)^3 27^k <= 8 27^O 27^k` (`score_nat`,
  `score_endpoint`), hence the real bound (`real_bound`) and, from
  `8 27^O < 64^O` for `O >= 3`, the strict score comparison (`score_lt`).
* Profile depths: `depth_of_odd` / `depth_of_even` and the run recursion
  `runLen_of_lt` give `d(T^t n) = r_t` for `t <= L` (`depth_profile`);
  the zeros at `L <= t < M` and the tail bound put every later score
  below the score `-2L` at `L`, and `pd_iff` turns this into the finite
  suffix-score decision.
* `claim` assembles the parts, with `M = L + 3O <= 4L` from `O <= L`.
-/
import Collatz.G1Tower.L829_FinitePdProfileCompletion.Statement

namespace Collatz.L829

/-! Letters, prefix one-counts and the carry -/

/-- The padded letter `w_i` of `v 0^∞` as a number. -/
def bit (v : List Bool) (i : ℕ) : ℕ := (v.getD i false).toNat

/-- The prefix one-count `O_i` of the padded word. -/
def oc (v : List Bool) (i : ℕ) : ℕ := ∑ j ∈ Finset.range i, bit v j

theorem bit_le_one (v : List Bool) (i : ℕ) : bit v i ≤ 1 := by
  unfold bit; cases v.getD i false <;> simp

theorem bit_of_le {v : List Bool} {i : ℕ} (h : v.length ≤ i) : bit v i = 0 := by
  rw [bit, List.getD_eq_default _ _ h]; rfl

theorem bit_zero {v : List Bool} (hv : v.head? = some true) : bit v 0 = 1 := by
  cases v with
  | nil => simp at hv
  | cons a t => simp at hv; simp [bit, hv]

theorem carry_succ (v : List Bool) (i : ℕ) :
    carry v (i + 1) = 3 ^ bit v i * carry v i + bit v i * 2 ^ i := rfl

theorem oc_succ (v : List Bool) (i : ℕ) : oc v (i + 1) = oc v i + bit v i :=
  Finset.sum_range_succ _ _

theorem oc_length (v : List Bool) : oc v v.length = v.count true := by
  induction v with
  | nil => simp [oc]
  | cons a t ih =>
    rw [oc, List.length_cons, Finset.sum_range_succ']
    have h : ∀ j, bit (a :: t) (j + 1) = bit t j := fun j => by simp [bit]
    simp only [h]
    rw [← oc, ih]
    cases a <;> simp [bit]

theorem oc_of_le {v : List Bool} {i : ℕ} (h : v.length ≤ i) : oc v i = oc v v.length := by
  induction i, h using Nat.le_induction with
  | base => rfl
  | succ i hi ih => rw [oc_succ, bit_of_le hi, ih, add_zero]

theorem carry_of_le {v : List Bool} {i : ℕ} (h : v.length ≤ i) :
    carry v i = carry v v.length := by
  induction i, h using Nat.le_induction with
  | base => rfl
  | succ i hi ih => rw [carry_succ, bit_of_le hi, ih]; simp

theorem carry_odd {v : List Bool} (hv : v.head? = some true) :
    ∀ i, 1 ≤ i → carry v i % 2 = 1 := by
  intro i hi
  induction i, hi using Nat.le_induction with
  | base => rw [carry_succ, bit_zero hv]; simp [carry]
  | succ i hi ih =>
    rw [carry_succ]
    obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp (bit_le_one v (k + 1)) with h | h <;> rw [h]
    · simpa using ih
    · rw [pow_succ]; omega

theorem carry_lt (v : List Bool) (i : ℕ) : carry v i + 1 ≤ 2 ^ i * 3 ^ oc v i := by
  induction i with
  | zero => simp [carry, oc]
  | succ i ih =>
    rw [carry_succ, oc_succ, pow_succ, pow_add]
    have h3 : 1 ≤ 3 ^ oc v i := Nat.one_le_pow _ _ (by norm_num)
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp (bit_le_one v i) with h | h <;> rw [h]
    · simp; nlinarith
    · simp; nlinarith

/-! Prefix congruences and the actual states -/

theorem carry_shift (v : List Bool) (y i : ℕ) :
    ∀ j, i ≤ j → ∃ δ R : ℕ, 3 ^ oc v j * y + carry v j =
      3 ^ δ * (3 ^ oc v i * y + carry v i) + 2 ^ i * R := by
  intro j hj
  induction j, hj using Nat.le_induction with
  | base => exact ⟨0, 0, by simp⟩
  | succ j hij ih =>
    obtain ⟨δ, R, h⟩ := ih
    obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le hij
    refine ⟨δ + bit v (i + t), 3 ^ bit v (i + t) * R + bit v (i + t) * 2 ^ t, ?_⟩
    have e1 : 3 ^ oc v (i + t + 1) * y + carry v (i + t + 1) =
        3 ^ bit v (i + t) * (3 ^ oc v (i + t) * y + carry v (i + t)) +
          bit v (i + t) * 2 ^ (i + t) := by
      rw [oc_succ, carry_succ]; ring
    rw [e1, h]; ring

theorem dvd_prefix (v : List Bool) (y : ℕ)
    (hc : 2 ^ modExp v ∣ 3 ^ v.count true * y + carry v v.length)
    (i : ℕ) (hi : i ≤ modExp v) : 2 ^ i ∣ 3 ^ oc v i * y + carry v i := by
  obtain ⟨δ, R, h⟩ := carry_shift v y i (modExp v) hi
  have hL : v.length ≤ modExp v := by unfold modExp; omega
  rw [oc_of_le hL, oc_length, carry_of_le hL] at h
  have h1 : 2 ^ i ∣ 3 ^ δ * (3 ^ oc v i * y + carry v i) + 2 ^ i * R :=
    h ▸ (pow_dvd_pow 2 hi).trans hc
  have h2 : 2 ^ i ∣ 3 ^ δ * (3 ^ oc v i * y + carry v i) :=
    (Nat.dvd_add_left (dvd_mul_right _ _)).mp h1
  exact (Nat.Coprime.pow i δ (by norm_num)).dvd_of_dvd_mul_left h2

theorem orbit_step (v : List Bool) (y i x : ℕ)
    (hx : 2 ^ i * x = 3 ^ oc v i * y + carry v i)
    (hd : 2 ^ (i + 1) ∣ 3 ^ oc v (i + 1) * y + carry v (i + 1)) :
    x % 2 = bit v i ∧ 2 ^ (i + 1) * collatzT x = 3 ^ oc v (i + 1) * y + carry v (i + 1) := by
  have e : 3 ^ oc v (i + 1) * y + carry v (i + 1) = 2 ^ i * (3 ^ bit v i * x + bit v i) := by
    rw [oc_succ, carry_succ]
    calc 3 ^ (oc v i + bit v i) * y + (3 ^ bit v i * carry v i + bit v i * 2 ^ i)
        = 3 ^ bit v i * (3 ^ oc v i * y + carry v i) + bit v i * 2 ^ i := by ring
      _ = 2 ^ i * (3 ^ bit v i * x + bit v i) := by rw [← hx]; ring
  rw [e] at hd ⊢
  rw [pow_succ] at hd
  have h2 : 2 ∣ 3 ^ bit v i * x + bit v i :=
    (Nat.mul_dvd_mul_iff_left (by positivity)).mp hd
  rcases Nat.le_one_iff_eq_zero_or_eq_one.mp (bit_le_one v i) with h | h <;> rw [h] at h2 ⊢
  · simp at h2
    have hx2 : x % 2 = 0 := by omega
    refine ⟨hx2, ?_⟩
    rw [collatzT_of_even hx2, pow_succ, mul_assoc]
    congr 1; omega
  · simp at h2
    have hx2 : x % 2 = 1 := by omega
    refine ⟨hx2, ?_⟩
    rw [collatzT_of_odd hx2, pow_succ, mul_assoc]
    congr 1; omega

theorem orbit_eq (v : List Bool) (y : ℕ)
    (hc : 2 ^ modExp v ∣ 3 ^ v.count true * y + carry v v.length) :
    ∀ i, i ≤ modExp v → 2 ^ i * collatzT^[i] y = 3 ^ oc v i * y + carry v i := by
  intro i hi
  induction i with
  | zero => simp [oc, carry]
  | succ i ih =>
    rw [Function.iterate_succ_apply']
    exact (orbit_step v y i _ (ih (by omega)) (dvd_prefix v y hc (i + 1) hi)).2

theorem orbit_parity (v : List Bool) (y : ℕ)
    (hc : 2 ^ modExp v ∣ 3 ^ v.count true * y + carry v v.length)
    (i : ℕ) (hi : i < modExp v) : collatzT^[i] y % 2 = bit v i :=
  (orbit_step v y i _ (orbit_eq v y hc i hi.le) (dvd_prefix v y hc (i + 1) hi)).1

/-! The seed -/

theorem seed_congr (v : List Bool) :
    2 ^ modExp v ∣ 3 ^ v.count true * seed v + carry v v.length := by
  rw [← ZMod.natCast_eq_zero_iff]
  have hcop : Nat.Coprime (3 ^ v.count true) (2 ^ modExp v) :=
    Nat.Coprime.pow _ _ (by norm_num)
  have hinv := ZMod.coe_mul_inv_eq_one _ hcop
  push_cast
  rw [seed, ZMod.natCast_zmod_val]
  push_cast at hinv ⊢
  linear_combination (-(carry v v.length : ZMod (2 ^ modExp v))) * hinv

theorem one_le_length {v : List Bool} (hv : v.head? = some true) : 1 ≤ v.length := by
  cases v with
  | nil => simp at hv
  | cons a t => simp

theorem seed_odd {v : List Bool} (hv : v.head? = some true) : seed v % 2 = 1 := by
  have hL1 := one_le_length hv
  have hM : modExp v ≠ 0 := by unfold modExp; omega
  have h2 : 2 ∣ 3 ^ v.count true * seed v + carry v v.length :=
    (dvd_pow_self 2 hM).trans (seed_congr v)
  have hC := carry_odd hv v.length (one_le_length hv)
  have h3 : 3 ^ v.count true % 2 = 1 := by rw [Nat.pow_mod]; simp
  have h4 : 3 ^ v.count true * seed v % 2 = seed v % 2 := by
    rw [Nat.mul_mod, h3, one_mul, Nat.mod_mod]
  omega

theorem seed_lt (v : List Bool) : seed v < 2 ^ modExp v := ZMod.val_lt _

/-! The endpoint -/

theorem endpoint_eq (v : List Bool) :
    2 ^ modExp v * endpoint v = 3 ^ v.count true * seed v + carry v v.length := by
  have hL : v.length ≤ modExp v := by unfold modExp; omega
  have h := orbit_eq v (seed v) (seed_congr v) (modExp v) le_rfl
  rw [oc_of_le hL, oc_length, carry_of_le hL] at h
  exact h

theorem endpoint_pos {v : List Bool} (hv : v.head? = some true) : 1 ≤ endpoint v := by
  have h := endpoint_eq v
  have hy := seed_odd hv
  by_contra h0
  have h0' : endpoint v = 0 := by omega
  rw [h0', mul_zero] at h
  have : 0 < 3 ^ v.count true * seed v := Nat.mul_pos (by positivity) (by omega)
  omega

theorem three_pow_le_pad (v : List Bool) : 3 ^ v.count true ≤ 2 ^ pad v := by
  have e : 2 ^ pad v = 8 ^ v.count true := by
    unfold pad; rw [pow_mul]; norm_num
  rw [e]
  exact Nat.pow_le_pow_left (by norm_num) _

theorem endpoint_le (v : List Bool) : endpoint v ≤ 3 ^ v.count true := by
  have h := endpoint_eq v
  have hy := seed_lt v
  have hC := carry_lt v v.length
  rw [oc_length] at hC
  have hA := three_pow_le_pad v
  have hM : 2 ^ modExp v = 2 ^ v.length * 2 ^ pad v := pow_add _ _ _
  have h1 : 3 ^ v.count true * (seed v + 1) ≤ 3 ^ v.count true * 2 ^ modExp v :=
    Nat.mul_le_mul_left _ hy
  have h2 : 2 ^ v.length * 3 ^ v.count true ≤ 2 ^ v.length * 2 ^ pad v :=
    Nat.mul_le_mul_left _ hA
  have hC2 : carry v v.length + 1 ≤ 2 ^ modExp v := by rw [hM]; omega
  rw [mul_add, mul_one] at h1
  have key : 2 ^ modExp v * endpoint v < 2 ^ modExp v * (3 ^ v.count true + 1) := by
    have h3 : 0 < 3 ^ v.count true := by positivity
    rw [h, mul_add, mul_one, mul_comm (2 ^ modExp v)]; linarith
  have := Nat.lt_of_mul_lt_mul_left key
  omega

/-! Every later score is below the padded zero -/

theorem step_le (x : ℕ) : 2 * (collatzT x + 1) ≤ 3 * (x + 1) := by
  unfold collatzT; split_ifs <;> omega

theorem iter_le (x k : ℕ) : 2 ^ k * (collatzT^[k] x + 1) ≤ 3 ^ k * (x + 1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply', pow_succ, pow_succ]
    calc 2 ^ k * 2 * (collatzT (collatzT^[k] x) + 1)
        = 2 ^ k * (2 * (collatzT (collatzT^[k] x) + 1)) := by ring
      _ ≤ 2 ^ k * (3 * (collatzT^[k] x + 1)) := Nat.mul_le_mul_left _ (step_le _)
      _ = 3 * (2 ^ k * (collatzT^[k] x + 1)) := by ring
      _ ≤ 3 * (3 ^ k * (x + 1)) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ k * 3 * (x + 1) := by ring

theorem two_pow_depth_le (x : ℕ) : 2 ^ depth x ≤ x + 1 :=
  Nat.le_of_dvd (by omega) pow_padicValNat_dvd

theorem score_nat (x k : ℕ) :
    2 ^ (3 * depth (collatzT^[k] x)) * 8 ^ k ≤ (x + 1) ^ 3 * 27 ^ k := by
  have h1 : 2 ^ depth (collatzT^[k] x) * 2 ^ k ≤ (x + 1) * 3 ^ k := by
    calc 2 ^ depth (collatzT^[k] x) * 2 ^ k ≤ (collatzT^[k] x + 1) * 2 ^ k :=
          Nat.mul_le_mul_right _ (two_pow_depth_le _)
      _ = 2 ^ k * (collatzT^[k] x + 1) := by ring
      _ ≤ 3 ^ k * (x + 1) := iter_le x k
      _ = (x + 1) * 3 ^ k := by ring
  have h3 := Nat.pow_le_pow_left h1 3
  have e1 : 2 ^ (3 * depth (collatzT^[k] x)) * 8 ^ k =
      (2 ^ depth (collatzT^[k] x) * 2 ^ k) ^ 3 := by
    rw [show (8 : ℕ) ^ k = 2 ^ (3 * k) by rw [pow_mul]; norm_num]; ring
  have e2 : (x + 1) ^ 3 * 27 ^ k = ((x + 1) * 3 ^ k) ^ 3 := by
    rw [show (27 : ℕ) ^ k = 3 ^ (3 * k) by rw [pow_mul]; norm_num]; ring
  rw [e1, e2]; exact h3

theorem score_endpoint (v : List Bool) (k : ℕ) :
    2 ^ (3 * depth (collatzT^[k] (endpoint v))) * 8 ^ k ≤
      8 * 27 ^ v.count true * 27 ^ k := by
  have hq := endpoint_le v
  have h1 : endpoint v + 1 ≤ 2 * 3 ^ v.count true := by
    have := Nat.one_le_pow (v.count true) 3 (by norm_num); omega
  have h2 : (endpoint v + 1) ^ 3 ≤ 8 * 27 ^ v.count true := by
    calc (endpoint v + 1) ^ 3 ≤ (2 * 3 ^ v.count true) ^ 3 := Nat.pow_le_pow_left h1 3
      _ = 8 * 27 ^ v.count true := by
          rw [show (27 : ℕ) ^ v.count true = 3 ^ (3 * v.count true) by rw [pow_mul]; norm_num]
          ring
  calc 2 ^ (3 * depth (collatzT^[k] (endpoint v))) * 8 ^ k ≤ (endpoint v + 1) ^ 3 * 27 ^ k :=
        score_nat _ k
    _ ≤ 8 * 27 ^ v.count true * 27 ^ k := Nat.mul_le_mul_right _ h2

theorem two_pow_score (O H k : ℕ) (hH : H = 3 * O) :
    2 ^ (2 * (H + k)) = 64 ^ O * 4 ^ k := by
  subst hH
  rw [show 2 * (3 * O + k) = 6 * O + 2 * k by ring, pow_add, pow_mul, pow_mul]
  norm_num

theorem real_bound (D O H k : ℕ) (hH : H = 3 * O)
    (h : 2 ^ (3 * D) * 8 ^ k ≤ 8 * 27 ^ O * 27 ^ k) :
    (2 : ℝ) ^ (((3 * D : ℕ) : ℤ) - ((2 * (H + k) : ℕ) : ℤ)) ≤
      8 * (27 / 64 : ℝ) ^ O * (27 / 32 : ℝ) ^ k := by
  have hN : 2 ^ (3 * D) * (64 ^ O * 32 ^ k) ≤
      8 * 27 ^ O * 27 ^ k * 2 ^ (2 * (H + k)) := by
    rw [two_pow_score O H k hH, show (32 : ℕ) = 8 * 4 by norm_num, mul_pow]
    calc 2 ^ (3 * D) * (64 ^ O * (8 ^ k * 4 ^ k))
        = (2 ^ (3 * D) * 8 ^ k) * (64 ^ O * 4 ^ k) := by ring
      _ ≤ (8 * 27 ^ O * 27 ^ k) * (64 ^ O * 4 ^ k) := Nat.mul_le_mul_right _ h
  have hR : (2 : ℝ) ^ (3 * D) * (64 ^ O * 32 ^ k) ≤
      8 * 27 ^ O * 27 ^ k * 2 ^ (2 * (H + k)) := by exact_mod_cast hN
  have e : 8 * (27 / 64 : ℝ) ^ O * (27 / 32 : ℝ) ^ k =
      (8 * 27 ^ O * 27 ^ k) / (64 ^ O * 32 ^ k) := by
    rw [div_pow, div_pow]; ring
  rw [zpow_sub₀ (by norm_num), zpow_natCast, zpow_natCast, e,
    div_le_div_iff₀ (by positivity) (by positivity)]
  exact hR

theorem score_lt (D O H k : ℕ) (hO : 3 ≤ O) (hH : H = 3 * O)
    (h : 2 ^ (3 * D) * 8 ^ k ≤ 8 * 27 ^ O * 27 ^ k) : 3 * D < 2 * (H + k) := by
  have hO8 : 8 * 27 ^ O < 64 ^ O := by
    obtain ⟨m, rfl⟩ : ∃ m, O = m + 3 := ⟨O - 3, by omega⟩
    rw [pow_add, pow_add]
    calc 8 * (27 ^ m * 27 ^ 3) = 27 ^ m * (8 * 27 ^ 3) := by ring
      _ < 64 ^ m * 64 ^ 3 :=
          Nat.mul_lt_mul_of_le_of_lt (Nat.pow_le_pow_left (by norm_num) m) (by norm_num)
            (by positivity)
  have h2 : 8 * 27 ^ O * 27 ^ k < 64 ^ O * 32 ^ k :=
    Nat.mul_lt_mul_of_lt_of_le hO8 (Nat.pow_le_pow_left (by norm_num) k) (by positivity)
  have h3 : 2 ^ (3 * D) * 8 ^ k < 2 ^ (2 * (H + k)) * 8 ^ k := by
    rw [two_pow_score O H k hH]
    calc 2 ^ (3 * D) * 8 ^ k < 64 ^ O * 32 ^ k := lt_of_le_of_lt h h2
      _ = 64 ^ O * 4 ^ k * 8 ^ k := by
          rw [show (32 : ℕ) = 4 * 8 by norm_num, mul_pow]; ring
  have h4 := Nat.lt_of_mul_lt_mul_right h3
  by_contra hc
  push Not at hc
  have := Nat.pow_le_pow_right (show 0 < 2 by norm_num) hc
  omega

/-! Depths along the profile -/

theorem depth_of_even {x : ℕ} (h : x % 2 = 0) : depth x = 0 := by
  unfold depth; apply padicValNat.eq_zero_of_not_dvd; omega

theorem depth_of_odd {x : ℕ} (h : x % 2 = 1) : depth x = depth (collatzT x) + 1 := by
  unfold depth
  rw [collatzT_of_odd h]
  obtain ⟨m, rfl⟩ : ∃ m, x = 2 * m + 1 := ⟨x / 2, by omega⟩
  have e1 : 2 * m + 1 + 1 = 2 * (m + 1) := by ring
  have e2 : (3 * (2 * m + 1) + 1) / 2 + 1 = 3 * (m + 1) := by omega
  rw [e1, e2, padicValNat.mul (by norm_num) (by omega), padicValNat.mul (by norm_num) (by omega),
    padicValNat.self (by norm_num), padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 2 ∣ 3)]
  ring

theorem runLen_length (v : List Bool) : runLen v v.length = 0 := by simp [runLen]

theorem runLen_of_lt {v : List Bool} {t : ℕ} (h : t < v.length) :
    runLen v t = if v.getD t false then runLen v (t + 1) + 1 else 0 := by
  unfold runLen
  rw [List.drop_eq_getElem_cons h, List.getD_eq_getElem _ _ h]
  cases v[t] <;> simp

theorem depth_profile (v : List Bool) (y : ℕ) (hO : 1 ≤ v.count true)
    (hpar : ∀ i, i < modExp v → collatzT^[i] y % 2 = bit v i) :
    ∀ m t, t + m = v.length → depth (collatzT^[t] y) = runLen v t := by
  have hpad : 1 ≤ pad v := by unfold pad; omega
  intro m
  induction m with
  | zero =>
    intro t ht
    simp at ht; subst ht
    rw [runLen_length]
    apply depth_of_even
    rw [hpar _ (by unfold modExp; omega), bit_of_le le_rfl]
  | succ m ih =>
    intro t ht
    have htL : t < v.length := by omega
    rw [runLen_of_lt htL]
    have hp := hpar t (by unfold modExp; omega)
    unfold bit at hp
    cases hb : v.getD t false
    · rw [hb] at hp; simp at hp; simp; exact depth_of_even hp
    · rw [hb] at hp; simp at hp; simp
      rw [depth_of_odd hp, ← Function.iterate_succ_apply' collatzT t y, ih (t + 1) (by omega)]

theorem pd_iff (n L : ℕ) (r : ℕ → ℕ)
    (hprof : ∀ t, t ≤ L → depth (collatzT^[t] n) = r t)
    (htail : ∀ t, L < t → 3 * depth (collatzT^[t] n) < 2 * (t - L))
    (p : ℕ) (hp : p ≤ L) :
    IsPd n p ↔ ∀ k, p ≤ k → k ≤ L → 3 * (r k : ℤ) - 2 * k ≤ 3 * (r p : ℤ) - 2 * p := by
  unfold IsPd
  constructor
  · intro h k hpk hkL
    have := h (k - p)
    rw [show p + (k - p) = k by omega, hprof k hkL, hprof p hp] at this
    omega
  · intro h j
    rw [hprof p hp]
    by_cases hj : p + j ≤ L
    · have := h (p + j) (by omega) hj
      rw [hprof _ hj]; omega
    · have := htail (p + j) (by omega); omega

/-! The claim -/

theorem claim : statement := by
  intro v hv hO
  have hL1 := one_le_length hv
  have hc := seed_congr v
  have hpar := orbit_parity v (seed v) hc
  have hodd := seed_odd hv
  have hOL : v.count true ≤ v.length := List.count_le_length
  -- profile depths and the tail bound
  have hprof : ∀ t, t ≤ v.length → depth (collatzT^[t] (seed v)) = runLen v t :=
    fun t ht => depth_profile v (seed v) (by omega) hpar (v.length - t) t (by omega)
  have htail : ∀ t, v.length < t →
      3 * depth (collatzT^[t] (seed v)) < 2 * (t - v.length) := by
    intro t ht
    by_cases htM : t < modExp v
    · rw [depth_of_even (by rw [hpar t htM, bit_of_le ht.le])]; omega
    · obtain ⟨k, rfl⟩ : ∃ k, t = k + modExp v := ⟨t - modExp v, by omega⟩
      rw [Function.iterate_add_apply]
      have := score_lt _ _ (pad v) k hO rfl (score_endpoint v k)
      unfold modExp at this ⊢
      unfold endpoint modExp at this
      omega
  have hpd := fun p hp => pd_iff (seed v) v.length (runLen v) hprof htail p hp
  refine ⟨by omega, seed_lt v, ?_, ?_, ?_, endpoint_pos hv, endpoint_le v, ?_,
    runLen_length v, hpd, ?_, ?_, Nat.size_le.mpr (seed_lt v), ?_⟩
  · intro i hi
    rw [parityVec, hpar i (by unfold modExp; omega), bit, List.getD_eq_getElem _ _ hi]
  · intro i hi hiM
    rw [parityVec, hpar i hiM, bit_of_le hi]
  · rw [eq_div_iff (by positivity)]
    have := endpoint_eq v
    rw [mul_comm] at this
    exact_mod_cast this
  · intro k
    refine ⟨real_bound _ _ _ k rfl (score_endpoint v k), ?_⟩
    have h1 : (27 / 64 : ℝ) ^ v.count true ≤ (27 / 64 : ℝ) ^ 3 :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) hO
    have h2 : (27 / 32 : ℝ) ^ k ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
    calc 8 * (27 / 64 : ℝ) ^ v.count true * (27 / 32 : ℝ) ^ k
        ≤ 8 * (27 / 64 : ℝ) ^ 3 * 1 := by gcongr
      _ < 1 := by norm_num
  · exact (hpd v.length le_rfl).2 (fun k hk1 hk2 => by
      rw [show k = v.length by omega])
  · rw [hprof _ le_rfl, runLen_length]
  · unfold modExp pad; omega

end Collatz.L829
