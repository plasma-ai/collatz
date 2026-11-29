/-
Collatz/ModelsComputation/L9483_PaddingRankIncrements/Proof.lean -- proof of
claim L9483.

Wiki claim: wiki/theory/models_computation/L9483_padding_rank_increments (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Arithmetic block: `4` has 3-adic valuation `t + 1` on `4^(3^t) - 1`
  (lifting the exponent), so `2` has order `2 * 3^(t+1)` modulo
  `3^(t+2)` and generates the unit group (`orderOf_two`); this gives
  `j` with `2^j y = -1` modulo `3^(k+1)` (`exists_two_pow`), and with
  `H`, `x = 2^k H - 1` the odd path `T^i(x) + 1 = 3^i 2^(k-i) H`
  followed by `j` halvings (`exists_block`).
* Pumping: a pigeonhole on the states of a run through a repeated
  letter gives a pumpable period (`pump_state`, `pump_accepts`); the
  convolution of `x` with `2^m y` splits as head, padding run, tail
  (`conv_two_pow_mul`), so pumping the padding run keeps the source and
  multiplies the target by `2^q` (`rel_pump`).
* Rank: halving edges give `rho(y) + m <= rho(2^m y)`
  (`rk_halving`), pumped targets give `rho(y) + omega <= rho(x)`
  (`rank_increment`), iteration gives `omega * n <= rho(y_n)`
  (`exists_rank_ge`) and the `omega^2` bound (`omega_sq_le`); a
  lexicographically descending `F` bounds the rank by
  `omega * F_1 + F_2` (`rk_le_lex`), contradicting the iteration
  (`no_lex_descent`).
* A transitive all-edge relation contains the orbit pairs by induction
  on the path length (`orbitPairs_of_transitive`); `claim` assembles the
  parts.
-/
import Mathlib
import Collatz.ModelsComputation.L9483_PaddingRankIncrements.Statement

namespace Collatz.L9483

theorem exists_k (c : ℕ) (hc : 2 ≤ c) : ∃ k, c * 2 ^ k < 3 ^ k := by
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (c : ℝ) (by norm_num : (1 : ℝ) < 3 / 2)
  refine ⟨k, ?_⟩
  have h2 : (0 : ℝ) < 2 ^ k := by positivity
  have : (c : ℝ) * 2 ^ k < 3 ^ k := by
    rw [div_pow] at hk
    rwa [lt_div_iff₀ h2] at hk
  exact_mod_cast this

/-- 3-adic valuation of `4^(3^t) - 1` is `t + 1`. -/
theorem padic_four (t : ℕ) : padicValNat 3 (4 ^ (3 ^ t) - 1) = t + 1 := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h := padicValNat.pow_sub_pow (p := 3) (x := 4) (y := 1) (by decide : Odd 3)
    (by norm_num) (by norm_num) (by norm_num) (n := 3 ^ t) (by positivity)
  rw [one_pow] at h
  rw [h]
  simp
  omega

/-- `3^(k+1)` does not divide `4^(3^(k-1)) - 1`. -/
theorem not_dvd_four (t : ℕ) : ¬ 3 ^ (t + 2) ∣ 4 ^ (3 ^ t) - 1 := by
  intro h
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hne : 4 ^ (3 ^ t) - 1 ≠ 0 := by
    have : 1 < 4 ^ (3 ^ t) := Nat.one_lt_pow (by positivity) (by norm_num)
    omega
  have := (padicValNat_dvd_iff_le hne).1 h
  rw [padic_four] at this
  omega

theorem two_pow_ne_one_mod_three (t : ℕ) : ¬ 2 ^ (3 ^ t) ≡ 1 [MOD 3] := by
  have hodd : Odd (3 ^ t) := Odd.pow (by decide)
  obtain ⟨m, hm⟩ := hodd
  rw [hm, pow_succ, pow_mul]
  intro h
  have h4 : (2 ^ 2) ^ m ≡ 1 [MOD 3] := by
    have : (2 ^ 2 : ℕ) ≡ 1 [MOD 3] := by decide
    simpa using this.pow m
  have := (h4.mul_right 2)
  have h2 := h.symm.trans this
  revert h2
  decide +revert

theorem orderOf_two (t : ℕ) : orderOf (2 : ZMod (3 ^ (t + 2))) = 2 * 3 ^ (t + 1) := by
  have hcast : ∀ n : ℕ, (2 : ZMod (3 ^ (t + 2))) ^ n = 1 ↔ 2 ^ n ≡ 1 [MOD 3 ^ (t + 2)] := by
    intro n
    rw [← ZMod.natCast_eq_natCast_iff]
    push_cast
    rfl
  apply orderOf_eq_of_pow_and_pow_div_prime (by positivity)
  · rw [hcast]
    have hc : Nat.Coprime 2 (3 ^ (t + 2)) := Nat.Coprime.pow_right _ (by decide)
    have := Nat.ModEq.pow_totient hc
    rw [Nat.totient_prime_pow_succ Nat.prime_three] at this
    rwa [mul_comm] at this
  · intro p hp hpd
    have h23 : p = 2 ∨ p = 3 := by
      rcases (Nat.Prime.dvd_mul hp).1 hpd with h | h
      · left; exact (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).1 h
      · right; exact (Nat.prime_dvd_prime_iff_eq hp Nat.prime_three).1 (hp.dvd_of_dvd_pow h)
    rcases h23 with rfl | rfl
    · have : 2 * 3 ^ (t + 1) / 2 = 3 ^ (t + 1) := by omega
      rw [this, Ne, hcast]
      intro h
      exact two_pow_ne_one_mod_three (t + 1) (Nat.ModEq.of_dvd (dvd_pow_self 3 (by omega : t + 2 ≠ 0)) h)
    · have : 2 * 3 ^ (t + 1) / 3 = 2 * 3 ^ t := by
        rw [pow_succ]; omega
      rw [this, Ne, hcast]
      intro h
      have h4 : 2 ^ (2 * 3 ^ t) = 4 ^ (3 ^ t) := by
        rw [pow_mul]; norm_num
      rw [h4] at h
      have hle : 1 ≤ 4 ^ (3 ^ t) := Nat.one_le_pow _ _ (by norm_num)
      exact not_dvd_four t ((Nat.modEq_iff_dvd' hle).1 h.symm)

theorem exists_two_pow (t y : ℕ) (hy : ¬ 3 ∣ y) : ∃ j, 3 ^ (t + 2) ∣ 2 ^ j * y + 1 := by
  have hc2 : Nat.Coprime 2 (3 ^ (t + 2)) := Nat.Coprime.pow_right _ (by decide)
  have hcy : Nat.Coprime y (3 ^ (t + 2)) :=
    Nat.Coprime.pow_right _ ((Nat.coprime_comm.1 ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 hy)))
  let u : (ZMod (3 ^ (t + 2)))ˣ := ZMod.unitOfCoprime 2 hc2
  let v : (ZMod (3 ^ (t + 2)))ˣ := ZMod.unitOfCoprime y hcy
  have hu : orderOf u = Nat.card (ZMod (3 ^ (t + 2)))ˣ := by
    have h1 : orderOf u = orderOf (2 : ZMod (3 ^ (t + 2))) := by
      rw [← orderOf_units]; simp [u]
    haveI : NeZero (3 ^ (t + 2)) := ⟨by positivity⟩
    rw [h1, orderOf_two, Nat.card_eq_fintype_card, ZMod.card_units_eq_totient,
      Nat.totient_prime_pow_succ Nat.prime_three]
    simp [mul_comm]
  have htop : Subgroup.zpowers u = ⊤ := by
    apply Subgroup.eq_top_of_card_eq
    rw [Nat.card_zpowers, hu]
  have hw : -(v⁻¹) ∈ Subgroup.zpowers u := by rw [htop]; trivial
  obtain ⟨j, hj⟩ := (mem_powers_iff_mem_zpowers).2 hw
  refine ⟨j, ?_⟩
  have h1 := congrArg Units.val hj
  have h2 : ((2 : ZMod (3 ^ (t + 2))) ^ j) * (y : ZMod (3 ^ (t + 2))) = -1 := by
    have : (((u ^ j : (ZMod (3 ^ (t + 2)))ˣ)) : ZMod (3 ^ (t + 2))) =
        (2 : ZMod (3 ^ (t + 2))) ^ j := by simp [u]
    rw [← this, h1]
    simp [v]
  have h3 : (((2 ^ j * y + 1 : ℕ)) : ZMod (3 ^ (t + 2))) = 0 := by
    push_cast
    rw [h2]; ring
  exact (ZMod.natCast_eq_zero_iff _ _).1 h3


theorem collatzT_two_pow_succ (m y : ℕ) : collatzT (2 ^ (m + 1) * y) = 2 ^ m * y := by
  have h : 2 ^ (m + 1) * y = 2 * (2 ^ m * y) := by ring
  rw [collatzT_of_even (by omega), h]
  omega

theorem iterate_halve (m y : ℕ) :
    ∀ l ≤ m, collatzT^[l] (2 ^ m * y) = 2 ^ (m - l) * y := by
  intro l
  induction l with
  | zero => intro _; simp
  | succ l ih =>
    intro hl
    rw [Function.iterate_succ_apply', ih (by omega)]
    have : m - l = (m - (l + 1)) + 1 := by omega
    rw [this, collatzT_two_pow_succ]

theorem iterate_phase_one (k H : ℕ) (hH : 0 < H) :
    ∀ i ≤ k, collatzT^[i] (2 ^ k * H - 1) + 1 = 3 ^ i * 2 ^ (k - i) * H := by
  intro i
  induction i with
  | zero =>
    intro _
    have : 0 < 2 ^ k * H := by positivity
    simp
    omega
  | succ i ih =>
    intro hi
    have h := ih (by omega)
    have hk : k - i = (k - (i + 1)) + 1 := by omega
    set v := collatzT^[i] (2 ^ k * H - 1) with hv
    set w := 3 ^ i * 2 ^ (k - (i + 1)) * H with hw
    have hw1 : v + 1 = 2 * w := by
      rw [h, hk, hw]; ring
    have hodd : v % 2 = 1 := by omega
    rw [Function.iterate_succ_apply', ← hv, collatzT_of_odd hodd]
    have : 3 ^ (i + 1) * 2 ^ (k - (i + 1)) * H = 3 * w := by
      rw [hw]; ring
    rw [this]
    omega

theorem iterate_phase_one_ne (k H : ℕ) (hH : 2 ≤ H) :
    ∀ i < k, collatzT^[i] (2 ^ k * H - 1) ≠ 1 := by
  intro i hi h1
  have h := iterate_phase_one k H (by omega) i hi.le
  rw [h1] at h
  have hk : k - i = (k - (i + 1)) + 1 := by omega
  rw [hk] at h
  have : 2 ≤ 3 ^ i * 2 ^ (k - (i + 1)) * H :=
    hH.trans (Nat.le_mul_of_pos_left H (by positivity))
  have h4 : 3 ^ i * 2 ^ (k - (i + 1) + 1) * H = 2 * (3 ^ i * 2 ^ (k - (i + 1)) * H) := by ring
  omega

/-- The unit-preserving odd block: a positive `x`, not divisible by 3, with
a halted path of `k` odd steps to `2^j y`, and then `j` halvings to `y`,
whose length `j` leaves `Q` spare columns above `x`. -/
theorem exists_block (y Q : ℕ) (hy : 0 < y) (h3 : ¬ 3 ∣ y) :
    ∃ k j x, 1 ≤ k ∧ 0 < x ∧ ¬ 3 ∣ x ∧ 2 ^ Q * x < 2 ^ j ∧
      HaltedPath x k ∧ collatzT^[k] x = 2 ^ j * y ∧
      HaltedPath x (k + j) ∧ collatzT^[k + j] x = y := by
  have hc : 2 ≤ 2 ^ (Q + 1) * y :=
    (Nat.le_mul_of_pos_right _ hy).trans' (by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ (Q + 1) := Nat.pow_le_pow_right (by norm_num) (by omega))
  obtain ⟨k, hk⟩ := exists_k _ hc
  have hk1 : 1 ≤ k := by
    rcases Nat.eq_zero_or_pos k with rfl | h
    · simp at hk; omega
    · exact h
  obtain ⟨t, rfl⟩ : ∃ t, k = t + 1 := ⟨k - 1, by omega⟩
  obtain ⟨j, m, hm⟩ := exists_two_pow t y h3
  have hJy : 1 ≤ 2 ^ j * y := Nat.one_le_iff_ne_zero.2 (by positivity)
  have hm1 : 1 ≤ m := by
    rcases Nat.eq_zero_or_pos m with rfl | h
    · simp at hm
    · exact h
  -- H = 3 m, x = 2^k H - 1
  have hH : 3 ^ (t + 1) * (3 * m) = 2 ^ j * y + 1 := by
    rw [hm]; ring
  set H := 3 * m with hHdef
  have hH3 : 3 ≤ H := by omega
  have hBpos : 0 < 2 ^ (t + 1) := by positivity
  have hxH : 2 ^ (t + 1) * H ≥ 2 := by
    calc 2 ^ (t + 1) * H ≥ 1 * 3 := Nat.mul_le_mul hBpos hH3
      _ ≥ 2 := by norm_num
  set x := 2 ^ (t + 1) * H - 1 with hx
  have hx1 : x + 1 = 2 ^ (t + 1) * H := by omega
  refine ⟨t + 1, j, x, hk1, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · have : 2 ^ (t + 1) * H ≥ 2 ^ 1 * 3 := Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num) (by omega)) hH3
    omega
  · intro hd
    obtain ⟨c, hc'⟩ := hd
    have : x + 1 = 3 * (2 ^ (t + 1) * m) := by rw [hx1, hHdef]; ring
    omega
  · by_contra hcon
    push_neg at hcon
    have h1 : 3 ^ (t + 1) * x < 2 * 2 ^ (t + 1) * 2 ^ j * y := by
      have e : 3 ^ (t + 1) * (x + 1) = 2 ^ (t + 1) * (2 ^ j * y + 1) := by
        rw [hx1]; calc 3 ^ (t + 1) * (2 ^ (t + 1) * H) = 2 ^ (t + 1) * (3 ^ (t + 1) * H) := by ring
          _ = _ := by rw [hH]
      have hp : 0 < 3 ^ (t + 1) := by positivity
      nlinarith
    have h2 : 2 * 2 ^ Q * y * 2 ^ (t + 1) < 3 ^ (t + 1) := by
      have : 2 ^ (Q + 1) * y * 2 ^ (t + 1) = 2 * 2 ^ Q * y * 2 ^ (t + 1) := by ring
      omega
    have h3' : 3 ^ (t + 1) * 2 ^ j ≤ 3 ^ (t + 1) * (2 ^ Q * x) := Nat.mul_le_mul_left _ hcon
    have h4 : 2 ^ Q * (3 ^ (t + 1) * x) < 2 ^ Q * (2 * 2 ^ (t + 1) * 2 ^ j * y) :=
      Nat.mul_lt_mul_of_pos_left h1 (by positivity)
    have h5 : (2 * 2 ^ Q * y * 2 ^ (t + 1)) * 2 ^ j < 3 ^ (t + 1) * 2 ^ j :=
      Nat.mul_lt_mul_of_pos_right h2 (by positivity)
    nlinarith
  · intro i hi
    exact iterate_phase_one_ne (t + 1) H (by omega) i hi
  · have h : collatzT^[t + 1] x + 1 = 3 ^ (t + 1) * 2 ^ (t + 1 - (t + 1)) * H :=
      iterate_phase_one (t + 1) H (by omega) (t + 1) le_rfl
    rw [Nat.sub_self, pow_zero, mul_one] at h
    omega
  · have hk : collatzT^[t + 1] x = 2 ^ j * y := by
      have h : collatzT^[t + 1] x + 1 = 3 ^ (t + 1) * 2 ^ (t + 1 - (t + 1)) * H :=
        iterate_phase_one (t + 1) H (by omega) (t + 1) le_rfl
      rw [Nat.sub_self, pow_zero, mul_one] at h
      omega
    intro l hl
    by_cases hlk : l < t + 1
    · exact iterate_phase_one_ne (t + 1) H (by omega) l hlk
    · obtain ⟨l', rfl⟩ : ∃ l', l = (t + 1) + l' := ⟨l - (t + 1), by omega⟩
      rw [add_comm (t + 1) l', Function.iterate_add_apply, hk, iterate_halve j y l' (by omega)]
      have : 2 ≤ 2 ^ (j - l') := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (j - l') := Nat.pow_le_pow_right (by norm_num) (by omega)
      nlinarith
  · have hk : collatzT^[t + 1] x = 2 ^ j * y := by
      have h : collatzT^[t + 1] x + 1 = 3 ^ (t + 1) * 2 ^ (t + 1 - (t + 1)) * H :=
        iterate_phase_one (t + 1) H (by omega) (t + 1) le_rfl
      rw [Nat.sub_self, pow_zero, mul_one] at h
      omega
    rw [add_comm (t + 1) j, Function.iterate_add_apply, hk, iterate_halve j y j le_rfl]
    simp

section Pumping

variable {α σ : Type} (M : NFA α σ)

/-- Chaining two runs. -/
theorem eval_trans {s x y : σ} {w₁ w₂ : List α} (h₁ : x ∈ M.evalFrom {s} w₁)
    (h₂ : y ∈ M.evalFrom {x} w₂) : y ∈ M.evalFrom {s} (w₁ ++ w₂) := by
  rw [NFA.evalFrom_append, NFA.mem_evalFrom_iff_exists]
  exact ⟨x, h₁, h₂⟩

/-- A run on a repeated letter is a sequence of states. -/
theorem exists_run (c : α) :
    ∀ (m : ℕ) (s s' : σ), s' ∈ M.evalFrom {s} (List.replicate m c) →
      ∃ f : ℕ → σ, f 0 = s ∧ f m = s' ∧ ∀ i < m, f (i + 1) ∈ M.step (f i) c := by
  intro m
  induction m with
  | zero =>
    intro s s' h
    simp at h
    exact ⟨fun _ => s, rfl, h.symm, fun i hi => absurd hi (by omega)⟩
  | succ m ih =>
    intro s s' h
    rw [List.replicate_succ, NFA.evalFrom_cons, NFA.stepSet_singleton,
      NFA.mem_evalFrom_iff_exists] at h
    obtain ⟨u, hu, hu'⟩ := h
    obtain ⟨f, hf0, hfm, hf⟩ := ih u s' hu'
    refine ⟨fun i => if i = 0 then s else f (i - 1), by simp, ?_, ?_⟩
    · simp [hfm]
    · intro i hi
      rcases Nat.eq_zero_or_pos i with rfl | hpos
      · simpa [hf0] using hu
      · have : f (i - 1 + 1) ∈ M.step (f (i - 1)) c := hf (i - 1) (by omega)
        have e : i - 1 + 1 = i := by omega
        simp [Nat.pos_iff_ne_zero.1 hpos, e] at this ⊢
        exact this

/-- Sub-runs of a run. -/
theorem run_sub (c : α) (f : ℕ → σ) (m : ℕ)
    (hf : ∀ i < m, f (i + 1) ∈ M.step (f i) c) :
    ∀ a b, a ≤ b → b ≤ m → f b ∈ M.evalFrom {f a} (List.replicate (b - a) c) := by
  intro a b hab
  induction b, hab using Nat.le_induction with
  | base => intro _; simp
  | succ b hab ih =>
    intro hb
    have e : b + 1 - a = (b - a) + 1 := by omega
    rw [e, List.replicate_succ', ]
    apply eval_trans M (ih (by omega))
    rw [NFA.evalFrom_singleton, NFA.stepSet_singleton]
    exact hf b (by omega)

/-- Pumping a repeated letter by pigeonhole on the run's states. -/
theorem pump_state [Fintype σ] (c : α) (m : ℕ) (s s' : σ)
    (hm : Fintype.card σ ≤ m) (h : s' ∈ M.evalFrom {s} (List.replicate m c)) :
    ∃ p, 1 ≤ p ∧ ∀ t, s' ∈ M.evalFrom {s} (List.replicate (m + p * t) c) := by
  obtain ⟨f, hf0, hfm, hf⟩ := exists_run M c m s s' h
  obtain ⟨x, y, hxy, hg⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun i : Fin (Fintype.card σ + 1) => f i) (by simp)
  have key : ∃ a b, a < b ∧ b ≤ Fintype.card σ ∧ f a = f b := by
    rcases lt_or_gt_of_ne (Fin.val_ne_of_ne hxy) with h | h
    · exact ⟨x, y, h, by omega, hg⟩
    · exact ⟨y, x, h, by omega, hg.symm⟩
  obtain ⟨a, b, hab, hb, hfab⟩ := key
  have hbm : b ≤ m := hb.trans hm
  have hpre : f a ∈ M.evalFrom {s} (List.replicate a c) := by
    have := run_sub M c f m hf 0 a (Nat.zero_le _) (by omega)
    simpa [hf0] using this
  have hloop : f a ∈ M.evalFrom {f a} (List.replicate (b - a) c) := by
    have := run_sub M c f m hf a b hab.le hbm
    rwa [← hfab] at this
  have hsuf : s' ∈ M.evalFrom {f a} (List.replicate (m - b) c) := by
    have := run_sub M c f m hf b m hbm le_rfl
    rwa [hfm, ← hfab] at this
  refine ⟨b - a, by omega, fun t => ?_⟩
  have hloops : ∀ t : ℕ, f a ∈ M.evalFrom {f a} (List.replicate ((b - a) * t) c) := by
    intro t
    induction t with
    | zero => simp
    | succ t ih =>
      rw [Nat.mul_succ, List.replicate_add]
      exact eval_trans M ih hloop
  have := eval_trans M hpre (eval_trans M (hloops t) (eval_trans M hloop hsuf))
  rw [← List.replicate_add, ← List.replicate_add, ← List.replicate_add] at this
  have e : a + ((b - a) * t + ((b - a) + (m - b))) = m + (b - a) * t := by
    have : (b - a) * t = (b - a) * t := rfl
    omega
  rwa [e] at this

/-- Pumping a repeated-letter interval inside an accepted word. -/
theorem pump_accepts [Fintype σ] (A B : List α) (c : α) (m : ℕ)
    (hm : Fintype.card σ ≤ m) (h : A ++ List.replicate m c ++ B ∈ M.accepts) :
    ∃ p, 1 ≤ p ∧ ∀ t, A ++ List.replicate (m + p * t) c ++ B ∈ M.accepts := by
  rw [NFA.mem_accepts] at h
  obtain ⟨S, hS, hS'⟩ := h
  rw [NFA.evalFrom_append, NFA.mem_evalFrom_iff_exists] at hS'
  obtain ⟨s', hs', hS''⟩ := hS'
  rw [NFA.evalFrom_append, NFA.mem_evalFrom_iff_exists] at hs'
  obtain ⟨s, hs, hs''⟩ := hs'
  obtain ⟨p, hp, hpump⟩ := pump_state M c m s s' hm hs''
  refine ⟨p, hp, fun t => ?_⟩
  rw [NFA.mem_accepts]
  refine ⟨S, hS, ?_⟩
  rw [NFA.evalFrom_append, NFA.mem_evalFrom_iff_exists]
  refine ⟨s', ?_, hS''⟩
  rw [NFA.evalFrom_append, NFA.mem_evalFrom_iff_exists]
  exact ⟨s, hs, hpump t⟩

end Pumping

theorem word_two_pow_mul (m y : ℕ) (hy : 0 < y) :
    word (2 ^ m * y) = List.replicate m false ++ word y := by
  simp [word, Nat.digits_base_pow_mul (by norm_num : 1 < 2) hy, List.map_replicate]

theorem zipPad_nil_left (pad : Option Bool) (v : List Bool) :
    zipPad pad [] v = v.map fun b => (pad, some b) := by
  induction v with
  | nil => simp [zipPad]
  | cons b v ih => simp [zipPad, ih]

theorem zipPad_split (pad : Option Bool) (u : List Bool) :
    ∀ (n : ℕ) (v : List Bool), u.length ≤ n →
      zipPad pad u (List.replicate n false ++ v) =
        u.map (fun a => (some a, some false)) ++
          List.replicate (n - u.length) (pad, some false) ++
          v.map (fun b => (pad, some b)) := by
  induction u with
  | nil =>
    intro n v _
    simp [zipPad_nil_left, List.map_replicate]
  | cons a u ih =>
    intro n v h
    obtain ⟨n, rfl⟩ : ∃ n', n = n' + 1 := ⟨n - 1, by simp at h; omega⟩
    simp only [List.replicate_succ, List.cons_append, zipPad, List.map_cons, List.length_cons]
    rw [ih n v (by simp at h; omega)]
    simp

/-- The convolution of `x` with `2^m y` splits at the end of `x`'s word:
a fixed head, a run of `m - |x|` identical padding columns, and a fixed
tail. -/
theorem conv_two_pow_mul (p : Padding) (x y m : ℕ) (hy : 0 < y)
    (hm : (word x).length ≤ m) :
    conv p x (2 ^ m * y) =
      (word x).map (fun a => (some a, some false)) ++
        List.replicate (m - (word x).length) (p.symbol, some false) ++
        (word y).map (fun b => (p.symbol, some b)) := by
  rw [conv, word_two_pow_mul m y hy]
  exact zipPad_split _ _ _ _ hm

/-- Pumping the padding interval keeps the source and multiplies the
target by `2^q`. -/
theorem rel_pump (p : Padding) {σ : Type} [Fintype σ]
    (M : NFA (Option Bool × Option Bool) σ) (x y j : ℕ) (hx : 0 < x) (hy : 0 < y)
    (hj : 2 ^ Fintype.card σ * x < 2 ^ j) (h : rel p M x (2 ^ j * y)) :
    ∃ q, 1 ≤ q ∧ ∀ t, rel p M x (2 ^ (j + q * t) * y) := by
  have hQj : Fintype.card σ ≤ j := by
    by_contra hc
    push_neg at hc
    have : 2 ^ j < 2 ^ Fintype.card σ := Nat.pow_lt_pow_right (by norm_num) hc
    have := Nat.le_mul_of_pos_right (2 ^ Fintype.card σ) hx
    omega
  have hxj : x < 2 ^ (j - Fintype.card σ) := by
    have e : 2 ^ j = 2 ^ Fintype.card σ * 2 ^ (j - Fintype.card σ) := by
      rw [← pow_add]; congr 1; omega
    rw [e] at hj
    exact lt_of_mul_lt_mul_left hj (Nat.zero_le _)
  have hL : (word x).length ≤ j - Fintype.card σ := by
    rw [word, List.length_map, Nat.digits_length_le_iff (by norm_num)]
    exact hxj
  obtain ⟨_, _, hacc⟩ := h
  rw [conv_two_pow_mul p x y j hy (by omega)] at hacc
  obtain ⟨q, hq, hpump⟩ := pump_accepts M _ _ _ (j - (word x).length) (by omega) hacc
  refine ⟨q, hq, fun t => ⟨hx, by positivity, ?_⟩⟩
  rw [conv_two_pow_mul p x y (j + q * t) hy (by omega)]
  have e : j + q * t - (word x).length = j - (word x).length + q * t := by omega
  rw [e]
  exact hpump t

section Rank

/-- The rank rho of the well-founded direction `x S z`. -/
noncomputable abbrev rk (S : ℕ → ℕ → Prop) [WellFounded (fun z x => S x z)] (x : ℕ) :
    Ordinal.{0} :=
  WellFounded.rank (fun z x => S x z) x

theorem rk_lt {S : ℕ → ℕ → Prop} [WellFounded (fun z x => S x z)] {x z : ℕ}
    (h : S x z) : rk S z < rk S x :=
  WellFounded.rank_lt_of_rel (r := fun z x => S x z) h

theorem rk_halving {S : ℕ → ℕ → Prop} [WellFounded (fun z x => S x z)]
    (hS : OrbitPairs S) (y : ℕ) (hy : 0 < y) :
    ∀ m : ℕ, rk S y + (m : Ordinal) ≤ rk S (2 ^ m * y) := by
  intro m
  induction m with
  | zero => simp
  | succ m ih =>
    have hpos : 0 < 2 ^ (m + 1) * y := by positivity
    have hge : 2 ≤ 2 ^ (m + 1) * y := by
      have : 2 ^ 1 ≤ 2 ^ (m + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      have := Nat.le_mul_of_pos_right (2 ^ (m + 1)) hy
      omega
    have hedge : S (2 ^ (m + 1) * y) (2 ^ m * y) := by
      have := hS (2 ^ (m + 1) * y) 1 hpos le_rfl (by
        intro k hk
        obtain rfl : k = 0 := by omega
        simp)
      simpa [collatzT_two_pow_succ] using this
    have hlt := rk_lt hedge
    rw [Nat.cast_succ, ← add_assoc]
    exact Order.add_one_le_of_lt (lt_of_le_of_lt ih hlt)

theorem rank_increment (p : Padding) {σ : Type} [Fintype σ]
    (M : NFA (Option Bool × Option Bool) σ)
    [WellFounded (fun z x => rel p M x z)] (hop : OrbitPairs (rel p M))
    (y : ℕ) (hy : 0 < y) (h3 : ¬ 3 ∣ y) :
    ∃ x, 0 < x ∧ ¬ 3 ∣ x ∧ Reaches x y ∧ rk (rel p M) y + Ordinal.omega0 ≤ rk (rel p M) x := by
  obtain ⟨k, j, x, hk1, hx, hx3, hQ, hH1, hT1, hH2, hT2⟩ := exists_block y (Fintype.card σ) hy h3
  refine ⟨x, hx, hx3, ⟨k + j, hH2, hT2⟩, ?_⟩
  have hpair : rel p M x (2 ^ j * y) := by
    have := hop x k hx hk1 hH1
    rwa [hT1] at this
  obtain ⟨q, hq, hpump⟩ := rel_pump p M x y j hx hy hQ hpair
  rw [Ordinal.add_le_iff_of_isSuccLimit Ordinal.isSuccLimit_omega0]
  intro b hb
  obtain ⟨n, rfl⟩ := Ordinal.lt_omega0.1 hb
  have h1 := rk_lt (hpump n)
  have h2 := rk_halving hop y hy (j + q * n)
  have h3' : rk (rel p M) y + (n : Ordinal) ≤ rk (rel p M) y + ((j + q * n : ℕ) : Ordinal) := by
    apply add_le_add_right
    exact_mod_cast (by nlinarith : n ≤ j + q * n)
  exact (h3'.trans h2).trans h1.le

theorem exists_rank_ge (p : Padding) {σ : Type} [Fintype σ]
    (M : NFA (Option Bool × Option Bool) σ)
    [WellFounded (fun z x => rel p M x z)] (hop : OrbitPairs (rel p M)) :
    ∀ n : ℕ, ∃ y, 0 < y ∧ ¬ 3 ∣ y ∧ Ordinal.omega0 * (n : Ordinal) ≤ rk (rel p M) y := by
  intro n
  induction n with
  | zero => exact ⟨1, by norm_num, by norm_num, by simp⟩
  | succ n ih =>
    obtain ⟨y, hy, hy3, hyr⟩ := ih
    obtain ⟨x, hx, hx3, _, hxr⟩ := rank_increment p M hop y hy hy3
    refine ⟨x, hx, hx3, ?_⟩
    rw [Nat.cast_succ, mul_add_one]
    exact (add_le_add_left hyr _).trans hxr

theorem omega_sq_le (p : Padding) {σ : Type} [Fintype σ]
    (M : NFA (Option Bool × Option Bool) σ)
    [WellFounded (fun z x => rel p M x z)] (hop : OrbitPairs (rel p M)) :
    Ordinal.omega0 ^ 2 ≤ ⨆ x : {x : ℕ // 0 < x}, (rk (rel p M) x + 1) := by
  rw [pow_two, Ordinal.mul_le_iff_of_isSuccLimit Ordinal.isSuccLimit_omega0]
  intro b hb
  obtain ⟨n, rfl⟩ := Ordinal.lt_omega0.1 hb
  obtain ⟨y, hy, _, hyr⟩ := exists_rank_ge p M hop n
  exact (hyr.trans (le_self_add)).trans
    (le_ciSup (f := fun x : {x : ℕ // 0 < x} => rk (rel p M) x + 1)
      Ordinal.bddAbove_of_small (⟨y, hy⟩ : {x : ℕ // 0 < x}))

/-- Rank is bounded by the ordinal value of a lexicographically descending
function. -/
theorem rk_le_lex {S : ℕ → ℕ → Prop} [inst : WellFounded (fun z x => S x z)] (d : ℕ)
    (F : ℕ → Fin d × ℕ) (hF : ∀ x y, S x y → Prod.Lex (· < ·) (· < ·) (F y) (F x)) :
    ∀ n, rk S n ≤ Ordinal.omega0 * (((F n).1 : ℕ) : Ordinal) + (((F n).2 : ℕ) : Ordinal) := by
  intro n
  induction n using WellFounded.induction inst with
  | _ n IH =>
    show WellFounded.rank (fun z x => S x z) n ≤ _
    rw [WellFounded.rank_eq]
    refine Ordinal.iSup_le fun b => ?_
    have hb := IH b.1 b.2
    have hlex := (Prod.lex_def.1 (hF n b.1 b.2))
    rw [Order.succ_eq_add_one]
    rcases hlex with h1 | ⟨h1, h2⟩
    · have h1' : ((F b.1).1 : ℕ) + 1 ≤ ((F n).1 : ℕ) := h1
      calc rk S b.1 + 1
          ≤ Ordinal.omega0 * (((F b.1).1 : ℕ) : Ordinal) + (((F b.1).2 : ℕ) : Ordinal) + 1 :=
            add_le_add_left hb 1
        _ = Ordinal.omega0 * (((F b.1).1 : ℕ) : Ordinal) + ((((F b.1).2 + 1 : ℕ)) : Ordinal) := by
            rw [add_assoc]; norm_cast
        _ ≤ Ordinal.omega0 * (((F b.1).1 : ℕ) : Ordinal) + Ordinal.omega0 :=
            add_le_add_right (Ordinal.natCast_lt_omega0 _).le _
        _ = Ordinal.omega0 * ((((F b.1).1 + 1 : ℕ)) : Ordinal) := by
            rw [Nat.cast_add_one, mul_add_one]
        _ ≤ Ordinal.omega0 * (((F n).1 : ℕ) : Ordinal) := by
            apply mul_le_mul_right
            exact_mod_cast h1'
        _ ≤ _ := le_self_add
    · have h1' : ((F b.1).1 : ℕ) = ((F n).1 : ℕ) := by rw [h1]
      have h2' : ((F b.1).2 : ℕ) + 1 ≤ ((F n).2 : ℕ) := h2
      calc rk S b.1 + 1
          ≤ Ordinal.omega0 * (((F b.1).1 : ℕ) : Ordinal) + (((F b.1).2 : ℕ) : Ordinal) + 1 :=
            add_le_add_left hb 1
        _ = Ordinal.omega0 * (((F b.1).1 : ℕ) : Ordinal) + ((((F b.1).2 + 1 : ℕ)) : Ordinal) := by
            rw [add_assoc]; norm_cast
        _ ≤ Ordinal.omega0 * (((F n).1 : ℕ) : Ordinal) + (((F n).2 : ℕ) : Ordinal) := by
            rw [h1']
            apply add_le_add_right
            exact_mod_cast h2'

theorem no_lex_descent (p : Padding) {σ : Type} [Fintype σ]
    (M : NFA (Option Bool × Option Bool) σ)
    [WellFounded (fun z x => rel p M x z)] (hop : OrbitPairs (rel p M)) (d : ℕ) :
    ¬ ∃ F : ℕ → Fin d × ℕ, ∀ x y, rel p M x y →
      Prod.Lex (· < ·) (· < ·) (F y) (F x) := by
  rintro ⟨F, hF⟩
  obtain ⟨y, _, _, hyr⟩ := exists_rank_ge p M hop d
  have hle := hyr.trans (rk_le_lex d F hF y)
  have ha : ((F y).1 : ℕ) + 1 ≤ d := (F y).1.2
  have h1 : Ordinal.omega0 * (((F y).1 : ℕ) : Ordinal) + (((F y).2 : ℕ) : Ordinal) <
      Ordinal.omega0 * (((F y).1 : ℕ) : Ordinal) + Ordinal.omega0 :=
    add_lt_add_right (Ordinal.natCast_lt_omega0 _) _
  have h2 : Ordinal.omega0 * (((F y).1 : ℕ) : Ordinal) + Ordinal.omega0 ≤
      Ordinal.omega0 * (d : Ordinal) := by
    rw [← mul_add_one, ← Nat.cast_add_one]
    apply mul_le_mul_right
    exact_mod_cast ha
  exact absurd (hle.trans_lt (h1.trans_le h2)) (lt_irrefl _)

end Rank

theorem iterate_pos (x : ℕ) (hx : 0 < x) : ∀ i, 0 < collatzT^[i] x := by
  intro i
  induction i with
  | zero => simpa using hx
  | succ i ih =>
    rw [Function.iterate_succ_apply']
    generalize collatzT^[i] x = v at ih
    unfold collatzT
    split_ifs <;> omega

theorem orbitPairs_of_transitive (S : ℕ → ℕ → Prop) (htr : ∀ a b c, S a b → S b c → S a c)
    (hall : AllEdge S) : OrbitPairs S := by
  intro x i hx hi hh
  induction i, hi using Nat.le_induction with
  | base =>
    have h0 : x ≠ 1 := by simpa using hh 0 (by omega)
    simpa using hall x (by omega)
  | succ i hi ih =>
    have hh' : HaltedPath x i := fun k hk => hh k (by omega)
    have h1 := ih hh'
    have hne : collatzT^[i] x ≠ 1 := hh i (by omega)
    have hpos := iterate_pos x hx i
    have h2 := hall (collatzT^[i] x) (by omega)
    rw [Function.iterate_succ_apply']
    exact htr _ _ _ h1 h2

/-- Claim L9483. -/
theorem claim : statement := by
  refine ⟨?_, ?_⟩
  · intro p σ _ M hop _
    refine ⟨?_, omega_sq_le p M hop, no_lex_descent p M hop⟩
    intro y hy h3
    exact rank_increment p M hop y hy h3
  · intro S htr hall
    exact orbitPairs_of_transitive S htr hall

end Collatz.L9483
