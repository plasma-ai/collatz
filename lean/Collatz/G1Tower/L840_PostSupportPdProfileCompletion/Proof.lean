/-
Collatz/G1Tower/L840_PostSupportPdProfileCompletion/Proof.lean -- proof of
claim L840.

Wiki claim: wiki/theory/g1_tower/L840_post_support_pd_profile_completion (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Letters and carries: the padded letter `bit v i` of `v 0^∞`, the prefix
  one-count `oc`, and the carry recursion; past the word both freeze
  (`oc_of_le`, `carry_of_le`), the carry is odd (`carry_odd`) and below
  `2^i 3^(O_i)` (`carry_lt`).
* A ternary-unit completion: `yZero_congr` reads `3^O y_0 + C = 0 mod 2^M`
  off the inverse in `ZMod (2^M)`; the lift keeps it (`target_congr`) and
  gives a positive odd target prime to three below `2^(M+1)`.
* Prefix congruences: `carry_shift` splits the carry at any prefix, so
  `2^i ∣ 3^(O_i) y + C_i` for `i <= M` (`dvd_prefix`), and `orbit_step`
  identifies the actual states `2^i T^i(y) = 3^(O_i) y + C_i` with parity
  `w_i` (`orbit_eq`, `orbit_parity`).
* Endpoint: `2^M q = 3^O y + C` gives `1 <= q <= 2 * 3^O`
  (`endpoint_pos`, `endpoint_le`).
* Later scores: `T(x) + 1 <= (3/2)(x + 1)` and `2^d(x) <= x + 1` give
  `2^(3d(T^k q)) 8^k <= 27^(O+1) 27^k` (`score_nat`), hence the real bound
  (`real_bound`) and the strict score comparison (`score_lt`).
* Profile depths: `depth_of_odd` / `depth_of_even` and the run recursion
  `runLen_of_lt` give `d(T^t y) = r_t` for `t <= L` (`depth_profile`);
  `pd_iff` turns this and the tail bound into the finite suffix-score
  decision on any orbit passing through `y`.
* Backward blocks: `block` picks `e in {2,...,7}` by `z mod 9`;
  `iter_block` replays `T^e(z^-) = z`; `prelude_seed` composes `J + 1`
  blocks with `3^(J+1) n < 2^s z`, which at `J = M` gives `n < 2^s`.
* `claim` assembles the parts.
-/
import Collatz.G1Tower.L840_PostSupportPdProfileCompletion.Statement

namespace Collatz.L840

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

/-! The ternary-unit target -/

theorem yZero_congr (v : List Bool) :
    2 ^ modExp v ∣ 3 ^ v.count true * yZero v + carry v v.length := by
  rw [← ZMod.natCast_eq_zero_iff]
  have hcop : Nat.Coprime (3 ^ v.count true) (2 ^ modExp v) :=
    Nat.Coprime.pow _ _ (by norm_num)
  have hinv := ZMod.coe_mul_inv_eq_one _ hcop
  push_cast
  rw [yZero, ZMod.natCast_zmod_val]
  push_cast at hinv ⊢
  linear_combination (-(carry v v.length : ZMod (2 ^ modExp v))) * hinv

theorem target_congr (v : List Bool) :
    2 ^ modExp v ∣ 3 ^ v.count true * target v + carry v v.length := by
  unfold target
  split_ifs
  · have e : 3 ^ v.count true * (yZero v + 2 ^ modExp v) + carry v v.length =
        (3 ^ v.count true * yZero v + carry v v.length) + 2 ^ modExp v * 3 ^ v.count true := by
      ring
    rw [e]
    exact dvd_add (yZero_congr v) (dvd_mul_right _ _)
  · exact yZero_congr v

theorem one_le_length {v : List Bool} (hv : v.head? = some true) : 1 ≤ v.length := by
  cases v with
  | nil => simp at hv
  | cons a t => simp

theorem target_odd {v : List Bool} (hv : v.head? = some true) : target v % 2 = 1 := by
  have hL1 := one_le_length hv
  have hM : modExp v ≠ 0 := by unfold modExp; omega
  have h2 : 2 ∣ 3 ^ v.count true * target v + carry v v.length :=
    (dvd_pow_self 2 hM).trans (target_congr v)
  have hC := carry_odd hv v.length (one_le_length hv)
  have h3 : 3 ^ v.count true % 2 = 1 := by rw [Nat.pow_mod]; simp
  have h4 : 3 ^ v.count true * target v % 2 = target v % 2 := by
    rw [Nat.mul_mod, h3, one_mul, Nat.mod_mod]
  omega

theorem yZero_lt (v : List Bool) : yZero v < 2 ^ modExp v := ZMod.val_lt _

theorem target_lt (v : List Bool) : target v < 2 ^ (modExp v + 1) := by
  have := yZero_lt v
  unfold target; rw [pow_succ]; split_ifs <;> omega

theorem target_not_dvd (v : List Bool) : ¬ 3 ∣ target v := by
  unfold target
  split_ifs with h
  · intro h'
    have : 3 ∣ 2 ^ modExp v := (Nat.dvd_add_right h).mp h'
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three this
    omega
  · exact h

/-! The endpoint -/

theorem endpoint_eq (v : List Bool) :
    2 ^ modExp v * endpoint v = 3 ^ v.count true * target v + carry v v.length := by
  have hL : v.length ≤ modExp v := by unfold modExp; omega
  have h := orbit_eq v (target v) (target_congr v) (modExp v) le_rfl
  rw [oc_of_le hL, oc_length, carry_of_le hL] at h
  exact h

theorem endpoint_pos {v : List Bool} (hv : v.head? = some true) : 1 ≤ endpoint v := by
  have h := endpoint_eq v
  have hy := target_odd hv
  by_contra h0
  have h0' : endpoint v = 0 := by omega
  rw [h0', mul_zero] at h
  have : 0 < 3 ^ v.count true * target v := Nat.mul_pos (by positivity) (by omega)
  omega

theorem three_pow_lt_pad (v : List Bool) : 3 ^ v.count true < 2 ^ pad v := by
  have e : 2 ^ pad v = 8 ^ v.count true * 8 := by
    unfold pad; rw [pow_add, pow_mul]; norm_num
  rw [e]
  have := Nat.pow_le_pow_left (show 3 ≤ 8 by norm_num) (v.count true)
  have := Nat.one_le_pow (v.count true) 8 (by norm_num)
  omega

theorem endpoint_le (v : List Bool) : endpoint v ≤ 2 * 3 ^ v.count true := by
  have h := endpoint_eq v
  have hy := target_lt v
  have hC := carry_lt v v.length
  rw [oc_length] at hC
  have hA := three_pow_lt_pad v
  have hM : 2 ^ modExp v = 2 ^ v.length * 2 ^ pad v := pow_add _ _ _
  rw [pow_succ, hM] at hy
  have h1 : 3 ^ v.count true * (target v + 1) ≤
      3 ^ v.count true * (2 ^ v.length * 2 ^ pad v * 2) := Nat.mul_le_mul_left _ hy
  have h2 : 2 ^ v.length * 3 ^ v.count true ≤ 2 ^ v.length * 2 ^ pad v :=
    Nat.mul_le_mul_left _ hA.le
  have key : 2 ^ modExp v * endpoint v < 2 ^ modExp v * (2 * 3 ^ v.count true + 1) := by
    rw [h, hM]; nlinarith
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

theorem score_nat (x k a : ℕ) (hx : x + 1 ≤ 3 ^ a) :
    2 ^ (3 * depth (collatzT^[k] x)) * 8 ^ k ≤ 27 ^ a * 27 ^ k := by
  have h1 : 2 ^ depth (collatzT^[k] x) * 2 ^ k ≤ 3 ^ a * 3 ^ k := by
    calc 2 ^ depth (collatzT^[k] x) * 2 ^ k ≤ (collatzT^[k] x + 1) * 2 ^ k :=
          Nat.mul_le_mul_right _ (two_pow_depth_le _)
      _ = 2 ^ k * (collatzT^[k] x + 1) := by ring
      _ ≤ 3 ^ k * (x + 1) := iter_le x k
      _ ≤ 3 ^ k * 3 ^ a := Nat.mul_le_mul_left _ hx
      _ = 3 ^ a * 3 ^ k := by ring
  have h3 := Nat.pow_le_pow_left h1 3
  have e1 : 2 ^ (3 * depth (collatzT^[k] x)) * 8 ^ k =
      (2 ^ depth (collatzT^[k] x) * 2 ^ k) ^ 3 := by
    rw [show (8 : ℕ) ^ k = 2 ^ (3 * k) by rw [pow_mul]; norm_num]; ring
  have e2 : 27 ^ a * 27 ^ k = (3 ^ a * 3 ^ k) ^ 3 := by
    rw [show (27 : ℕ) ^ a = 3 ^ (3 * a) by rw [pow_mul]; norm_num,
      show (27 : ℕ) ^ k = 3 ^ (3 * k) by rw [pow_mul]; norm_num]; ring
  rw [e1, e2]; exact h3

theorem two_pow_score (O H k : ℕ) (hH : H = 3 * O + 3) :
    2 ^ (2 * (H + k)) = 64 ^ (O + 1) * 4 ^ k := by
  subst hH
  rw [show 2 * (3 * O + 3 + k) = 6 * (O + 1) + 2 * k by ring, pow_add, pow_mul, pow_mul]
  norm_num

theorem real_bound (D O H k : ℕ) (hH : H = 3 * O + 3)
    (h : 2 ^ (3 * D) * 8 ^ k ≤ 27 ^ (O + 1) * 27 ^ k) :
    (2 : ℝ) ^ (((3 * D : ℕ) : ℤ) - ((2 * (H + k) : ℕ) : ℤ)) ≤
      (27 / 64 : ℝ) ^ (O + 1) * (27 / 32 : ℝ) ^ k := by
  have hN : 2 ^ (3 * D) * (64 ^ (O + 1) * 32 ^ k) ≤
      27 ^ (O + 1) * 27 ^ k * 2 ^ (2 * (H + k)) := by
    rw [two_pow_score O H k hH, show (32 : ℕ) = 8 * 4 by norm_num, mul_pow]
    calc 2 ^ (3 * D) * (64 ^ (O + 1) * (8 ^ k * 4 ^ k))
        = (2 ^ (3 * D) * 8 ^ k) * (64 ^ (O + 1) * 4 ^ k) := by ring
      _ ≤ (27 ^ (O + 1) * 27 ^ k) * (64 ^ (O + 1) * 4 ^ k) := Nat.mul_le_mul_right _ h
  have hR : (2 : ℝ) ^ (3 * D) * (64 ^ (O + 1) * 32 ^ k) ≤
      27 ^ (O + 1) * 27 ^ k * 2 ^ (2 * (H + k)) := by exact_mod_cast hN
  rw [zpow_sub₀ (by norm_num), zpow_natCast, zpow_natCast, div_pow, div_pow,
    div_mul_div_comm, div_le_div_iff₀ (by positivity) (by positivity)]
  exact hR

theorem score_lt (D O H k : ℕ) (hH : H = 3 * O + 3)
    (h : 2 ^ (3 * D) * 8 ^ k ≤ 27 ^ (O + 1) * 27 ^ k) : 3 * D < 2 * (H + k) := by
  have h2 : 27 ^ (O + 1) * 27 ^ k < 64 ^ (O + 1) * 32 ^ k :=
    Nat.mul_lt_mul_of_lt_of_le (Nat.pow_lt_pow_left (by norm_num) (by omega))
      (Nat.pow_le_pow_left (by norm_num) k) (by positivity)
  have h3 : 2 ^ (3 * D) * 8 ^ k < 2 ^ (2 * (H + k)) * 8 ^ k := by
    rw [two_pow_score O H k hH]
    calc 2 ^ (3 * D) * 8 ^ k < 64 ^ (O + 1) * 32 ^ k := lt_of_le_of_lt h h2
      _ = 64 ^ (O + 1) * 4 ^ k * 8 ^ k := by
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

theorem depth_profile (v : List Bool) (y : ℕ)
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

theorem pd_iff (n s y L : ℕ) (r : ℕ → ℕ) (hT : collatzT^[s] n = y)
    (hprof : ∀ t, t ≤ L → depth (collatzT^[t] y) = r t)
    (htail : ∀ t, L < t → 3 * depth (collatzT^[t] y) < 2 * (t - L))
    (p : ℕ) (hp : p ≤ L) :
    IsPd n (s + p) ↔ ∀ k, p ≤ k → k ≤ L → 3 * (r k : ℤ) - 2 * k ≤ 3 * (r p : ℤ) - 2 * p := by
  have hshift : ∀ t, collatzT^[s + t] n = collatzT^[t] y := fun t => by
    rw [add_comm, Function.iterate_add_apply, hT]
  unfold IsPd
  constructor
  · intro h k hpk hkL
    have := h (k - p)
    rw [show s + p + (k - p) = s + k by omega, hshift, hshift, hprof k hkL, hprof p hp] at this
    omega
  · intro h j
    rw [show s + p + j = s + (p + j) by ring, hshift, hshift, hprof p hp]
    by_cases hj : p + j ≤ L
    · have := h (p + j) (by omega) hj
      rw [hprof _ hj]; omega
    · have := htail (p + j) (by omega); omega

/-! Backward blocks -/

theorem iter_two_pow (k z : ℕ) : collatzT^[k] (2 ^ k * z) = z := by
  induction k with
  | zero => simp
  | succ k ih =>
    have e : 2 ^ (k + 1) * z = 2 * (2 ^ k * z) := by ring
    rw [Function.iterate_succ_apply, e, collatzT_of_even (by omega),
      Nat.mul_div_cancel_left _ (by norm_num), ih]

theorem iter_block {n z e : ℕ} (he : 1 ≤ e) (hn : n % 2 = 1) (h : 3 * n + 1 = 2 ^ e * z) :
    collatzT^[e] n = z := by
  obtain ⟨f, rfl⟩ : ∃ f, e = f + 1 := ⟨e - 1, by omega⟩
  rw [Function.iterate_succ_apply, collatzT_of_odd hn, h, pow_succ,
    show 2 ^ f * 2 * z = 2 * (2 ^ f * z) by ring, Nat.mul_div_cancel_left _ (by norm_num),
    iter_two_pow]

theorem block (z : ℕ) (hz : z % 2 = 1) (h3 : z % 3 ≠ 0) :
    ∃ e n, 2 ≤ e ∧ e ≤ 7 ∧ n % 2 = 1 ∧ n % 3 ≠ 0 ∧ 3 * n + 1 = 2 ^ e * z := by
  have : z % 9 = 1 ∨ z % 9 = 2 ∨ z % 9 = 4 ∨ z % 9 = 5 ∨ z % 9 = 7 ∨ z % 9 = 8 := by omega
  rcases this with h | h | h | h | h | h
  · exact ⟨2, (4 * z - 1) / 3, by norm_num, by norm_num, by omega, by omega, by norm_num; omega⟩
  · exact ⟨3, (8 * z - 1) / 3, by norm_num, by norm_num, by omega, by omega, by norm_num; omega⟩
  · exact ⟨2, (4 * z - 1) / 3, by norm_num, by norm_num, by omega, by omega, by norm_num; omega⟩
  · exact ⟨3, (8 * z - 1) / 3, by norm_num, by norm_num, by omega, by omega, by norm_num; omega⟩
  · exact ⟨4, (16 * z - 1) / 3, by norm_num, by norm_num, by omega, by omega, by norm_num; omega⟩
  · exact ⟨5, (32 * z - 1) / 3, by norm_num, by norm_num, by omega, by omega, by norm_num; omega⟩

theorem prelude_seed : ∀ J z : ℕ, z % 2 = 1 → z % 3 ≠ 0 →
    ∃ n s : ℕ, n % 2 = 1 ∧ n % 3 ≠ 0 ∧ s ≤ 7 * (J + 1) ∧ collatzT^[s] n = z ∧
      3 ^ (J + 1) * n < 2 ^ s * z := by
  intro J
  induction J with
  | zero =>
    intro z hz h3
    obtain ⟨e, n, he2, he7, hn, hn3, h⟩ := block z hz h3
    refine ⟨n, e, hn, hn3, by omega, iter_block (by omega) hn h, ?_⟩
    rw [← h]; omega
  | succ J ih =>
    intro z hz h3
    obtain ⟨n, s, hn, hn3, hs, hT, hlt⟩ := ih z hz h3
    obtain ⟨e, m, he2, he7, hm, hm3, h⟩ := block n hn hn3
    refine ⟨m, s + e, hm, hm3, by omega, ?_, ?_⟩
    · rw [Function.iterate_add_apply, iter_block (by omega) hm h, hT]
    · calc 3 ^ (J + 1 + 1) * m = 3 ^ (J + 1) * (3 * m) := by ring
        _ < 3 ^ (J + 1) * (2 ^ e * n) :=
            Nat.mul_lt_mul_of_pos_left (by rw [← h]; omega) (by positivity)
        _ = 2 ^ e * (3 ^ (J + 1) * n) := by ring
        _ < 2 ^ e * (2 ^ s * z) := Nat.mul_lt_mul_of_pos_left hlt (by positivity)
        _ = 2 ^ (s + e) * z := by ring

/-! The claim -/

theorem claim : statement := by
  intro v hv
  have hL1 := one_le_length hv
  have hc := target_congr v
  have hpar := orbit_parity v (target v) hc
  have hodd := target_odd hv
  have hnd := target_not_dvd v
  have hylt := target_lt v
  have hqle := endpoint_le v
  have hq3 : endpoint v + 1 ≤ 3 ^ (v.count true + 1) := by
    rw [pow_succ]; have := Nat.one_le_pow (v.count true) 3 (by norm_num); omega
  have hscore := fun k => score_nat (endpoint v) k _ hq3
  have hOL : v.count true ≤ v.length := List.count_le_length
  -- the prelude seed
  obtain ⟨n, s, hn, -, hs, hT, hlt⟩ :=
    prelude_seed (modExp v) (target v) hodd (by omega)
  have hy3 : target v < 3 ^ (modExp v + 1) :=
    lt_of_lt_of_le hylt (Nat.pow_le_pow_left (by norm_num) _)
  have hn2 : n < 2 ^ s := by
    have h1 : 2 ^ s * target v < 2 ^ s * 3 ^ (modExp v + 1) :=
      Nat.mul_lt_mul_of_pos_left hy3 (by positivity)
    have h2 : 3 ^ (modExp v + 1) * n < 3 ^ (modExp v + 1) * 2 ^ s := by
      rw [mul_comm (3 ^ (modExp v + 1)) (2 ^ s)]; exact lt_trans hlt h1
    exact Nat.lt_of_mul_lt_mul_left h2
  -- profile depths and the tail bound
  have hprof : ∀ t, t ≤ v.length → depth (collatzT^[t] (target v)) = runLen v t :=
    fun t ht => depth_profile v (target v) hpar (v.length - t) t (by omega)
  have htail : ∀ t, v.length < t →
      3 * depth (collatzT^[t] (target v)) < 2 * (t - v.length) := by
    intro t ht
    by_cases htM : t < modExp v
    · rw [depth_of_even (by rw [hpar t htM, bit_of_le ht.le])]; omega
    · obtain ⟨k, rfl⟩ : ∃ k, t = k + modExp v := ⟨t - modExp v, by omega⟩
      rw [Function.iterate_add_apply]
      have := score_lt _ _ (pad v) k rfl (hscore k)
      unfold modExp at this ⊢
      unfold endpoint modExp at this
      omega
  have hpd := fun p hp => pd_iff n s (target v) v.length (runLen v) hT hprof htail p hp
  refine ⟨by omega, Nat.odd_iff.mpr hodd,
    (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 hnd, hylt, ?_, ?_,
    endpoint_pos hv, hqle, ?_, n, s, by omega, Nat.odd_iff.mpr hn,
    Nat.size_le.mpr hn2, hs, by unfold modExp pad; omega, hT, hpd, ?_, ?_, ?_⟩
  · intro i hi
    rw [parityVec, hpar i (by unfold modExp; omega), bit, List.getD_eq_getElem _ _ hi]
  · intro i hi hiM
    rw [parityVec, hpar i hiM, bit_of_le hi]
  · intro k
    refine ⟨real_bound _ _ _ k rfl (hscore k), ?_⟩
    exact lt_of_le_of_lt (mul_le_of_le_one_right (by positivity)
      (pow_le_one₀ (by norm_num) (by norm_num))) (pow_lt_one₀ (by norm_num) (by norm_num) (by omega))
  · intro i hi
    exact Nat.testBit_eq_false_of_lt (lt_of_lt_of_le hn2 (Nat.pow_le_pow_right (by norm_num) hi))
  · exact (hpd v.length le_rfl).2 (fun k hk1 hk2 => by
      rw [show k = v.length by omega])
  · rw [add_comm, Function.iterate_add_apply, hT, hprof _ le_rfl, runLen_length]

end Collatz.L840
