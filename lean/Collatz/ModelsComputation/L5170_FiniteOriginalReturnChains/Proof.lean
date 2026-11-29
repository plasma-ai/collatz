/-
Collatz/ModelsComputation/L5170_FiniteOriginalReturnChains/Proof.lean --
proof of claim L5170.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5170_finite_original_return_chains
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Rank calculus: `rho` ignores factors of 2 (`rho_T_even`), is explicit
  on odd numbers (`rho_odd`), and is constant along the odd block
  `2^(e+s) c - 1 -> 2^e 3^s c - 1` (`iter_block`, `rho_block`); this is the
  initial `O^15` prefix and the long odd block of `WX`.
* One return (`wordStep`): with `Y + 8 = 2^k w`, `3^(k-6) w = 1025 mod 2048`,
  the literal trajectory of `X = 3Y+2` through `WX` is explicit and
  linear in `g = (3^(k-6) w - 1025)/2048` after the odd block, so every
  rank is `>= (Y+8)/16` (the card's `R_low`, equations (3), (4)) and the
  output is `3 Fk(Y) + 2`.
* The guard chain (`Good`) of the sequence with one extra `k = 19`
  appended is a single binary congruence class (`exists_good`, the
  composition of the card's equation (1)); intersecting it with
  `Y0 = 3^14 - 1 mod 3^15` (Chinese remainder theorem) gives arbitrarily
  large `Y0`, hence `v`.
* Along a good chain `Y` increases (L5169's growth clause), the returns'
  ranks chain to the whole window (`window`), and the card's inequality
  (5) compares `(Y0+8)/16` with `R`.
-/
import Collatz.ModelsComputation.L5170_FiniteOriginalReturnChains.Statement
import Collatz.ModelsComputation.L5169_ClosedPairReturn.Proof

namespace Collatz.L5170

/-! Rank calculus -/

theorem rho_two_mul (n : ℕ) (hn : n ≠ 0) : rho (2 * n) = rho n := by
  have hv : padicValNat 2 (2 * n) = padicValNat 2 n + 1 := by
    rw [padicValNat.mul (by norm_num) hn, padicValNat_self]
    omega
  have ho : oddPart (2 * n) = oddPart n := by
    unfold oddPart
    rw [hv, pow_succ, mul_comm (2 ^ padicValNat 2 n) 2, Nat.mul_div_mul_left _ _ (by norm_num)]
  unfold rho
  rw [ho]

theorem rho_T_even (n : ℕ) (hn : n % 2 = 0) (h0 : n ≠ 0) : rho (collatzT n) = rho n := by
  rw [collatzT_of_even hn]
  have : n = 2 * (n / 2) := by omega
  conv_rhs => rw [this]
  exact (rho_two_mul (n / 2) (by omega)).symm

theorem rho_odd (u b : ℕ) (hu : u % 2 = 1) (hb : padicValNat 3 (u + 1) = b) :
    rho u = ((u + 1 : ℕ) : ℚ) * (2 / 3 : ℚ) ^ b := by
  have h : oddPart u = u := by
    have := oddPart_two_pow_mul (k := 0) (w := u) (Nat.odd_iff.mpr hu)
    simpa using this
  unfold rho
  rw [h, hb]

/-- The odd block: `O` steps lower the power of two and raise the power of three. -/
theorem iter_block (s : ℕ) : ∀ (e c : ℕ), 1 ≤ c →
    collatzT^[s] (2 ^ (e + s) * c - 1) = 2 ^ e * 3 ^ s * c - 1 := by
  induction s with
  | zero => intro e c _; simp
  | succ s ih =>
    intro e c hc
    rw [Function.iterate_succ_apply]
    have hA : 1 ≤ 2 ^ (e + s) * c := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have h1 : 2 ^ (e + (s + 1)) * c - 1 = 2 * (2 ^ (e + s) * c) - 1 := by ring_nf
    have h2 : collatzT (2 ^ (e + (s + 1)) * c - 1) = 2 ^ (e + s) * (3 * c) - 1 := by
      have h3 : 2 ^ (e + s) * (3 * c) = 3 * (2 ^ (e + s) * c) := by ring
      rw [h1, collatzT_of_odd (by omega), h3]
      omega
    rw [h2, ih e (3 * c) (by omega)]
    ring_nf

theorem rho_block (e s c : ℕ) (he : 1 ≤ e) (hc : 1 ≤ c) :
    rho (2 ^ e * 3 ^ s * c - 1) = (2 : ℚ) ^ (e + s) * c * (2 / 3 : ℚ) ^ padicValNat 3 c := by
  have hpos : 1 ≤ 2 ^ e * 3 ^ s * c := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hev : 2 ∣ 2 ^ e * 3 ^ s * c := by
    obtain ⟨d, rfl⟩ : ∃ d, e = d + 1 := ⟨e - 1, by omega⟩
    exact ⟨2 ^ d * 3 ^ s * c, by ring⟩
  have hv : padicValNat 3 (2 ^ e * 3 ^ s * c - 1 + 1) = s + padicValNat 3 c := by
    rw [Nat.sub_add_cancel hpos, padicValNat.mul (by positivity) (by omega),
      padicValNat.mul (by positivity) (by positivity), padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by
        intro h
        have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h)
        omega)]
    ring
  rw [rho_odd _ _ (by omega) hv, Nat.sub_add_cancel hpos]
  push_cast
  rw [pow_add, pow_add, div_pow]
  field_simp

theorem iter_step (n x m : ℕ) (h : collatzT^[n] x = m) : collatzT^[n + 1] x = collatzT m := by
  rw [Function.iterate_succ_apply', h]

theorem rho_unit (u L : ℕ) (hu : u % 2 = 1) (h3 : ¬ 3 ∣ u + 1) (hL : L ≤ u + 1) :
    (L : ℚ) ≤ rho u := by
  rw [rho_odd u 0 hu (padicValNat.eq_zero_of_not_dvd h3)]
  simpa using (by exact_mod_cast hL : (L : ℚ) ≤ ((u + 1 : ℕ) : ℚ))

theorem pow_ge_729 (r : ℕ) (hr : 6 ≤ r) : 729 * 2 ^ r ≤ 64 * 3 ^ r := by
  induction r, hr using Nat.le_induction with
  | base => norm_num
  | succ r hr ih =>
    rw [pow_succ, pow_succ]
    omega

/-! One return: the literal trajectory of `WX` -/

theorem wordStep (r Y : ℕ) (hr : 13 ≤ r) (hg : L5169.guard (r + 6) Y) (h3 : ¬ 3 ∣ Y + 8) :
    (∀ t : ℕ, t < r + 17 → ((Y + 8 : ℕ) : ℚ) / 16 ≤ rho (collatzT^[t] (3 * Y + 2))) ∧
      collatzT^[r + 17] (3 * Y + 2) = 3 * L5169.Fk (r + 6) Y + 2 := by
  obtain ⟨w, hw, hF⟩ := L5169.guard_decomp r Y hg
  have hmod : 3 ^ r * w % 2048 = 1025 := by
    have h := hg.2
    have h1 : r + 6 - 6 = r := by omega
    have h2 : (Y + 8) / 2 ^ (r + 6) = w := by
      rw [hw]; exact Nat.mul_div_cancel_left _ (by positivity)
    rwa [h1, h2] at h
  obtain ⟨g, hg'⟩ : ∃ g, 3 ^ r * w = 2048 * g + 1025 := ⟨3 ^ r * w / 2048, by omega⟩
  obtain ⟨Q, hQdef⟩ : ∃ Q, Q = 2 ^ r * w := ⟨_, rfl⟩
  have hY : Y + 8 = 64 * Q := by rw [hw, hQdef]; ring
  have hw3 : ¬ 3 ∣ w := fun h => h3 (hw ▸ Dvd.dvd.mul_left h _)
  have hw1 : 1 ≤ w := by
    rcases Nat.eq_zero_or_pos w with h | h
    · rw [h] at hw; omega
    · exact h
  have hQ1 : 1 ≤ Q := by rw [hQdef]; exact Nat.one_le_iff_ne_zero.mpr (by positivity)
  have h2Q : 2 ∣ Q := by
    rw [hQdef]
    obtain ⟨d, rfl⟩ : ∃ d, r = d + 1 := ⟨r - 1, by omega⟩
    exact ⟨2 ^ d * w, by ring⟩
  have hbig : 729 * Q ≤ 64 * (2048 * g + 1025) := by
    rw [← hg', hQdef]
    calc 729 * (2 ^ r * w) = (729 * 2 ^ r) * w := by ring
      _ ≤ (64 * 3 ^ r) * w := Nat.mul_le_mul_right _ (pow_ge_729 r (by omega))
      _ = 64 * (3 ^ r * w) := by ring
  have hFk : L5169.Fk (r + 6) Y = 729 * g + 365 := by
    have h1 : 3 ^ (r + 6) * w = 729 * (3 ^ r * w) := by ring
    omega
  have hL : ((Y + 8 : ℕ) : ℚ) / 16 = ((4 * Q : ℕ) : ℚ) := by
    rw [hY]; push_cast; ring
  -- the trajectory
  have e0 : collatzT^[1] (3 * Y + 2) = 96 * Q - 11 := by
    rw [Function.iterate_one, collatzT_of_even (by omega)]; omega
  have e2 : collatzT^[2] (3 * Y + 2) = 144 * Q - 16 :=
    (iter_step 1 _ _ e0).trans (by rw [collatzT_of_odd (by omega)]; omega)
  have e3 : collatzT^[3] (3 * Y + 2) = 72 * Q - 8 :=
    (iter_step 2 _ _ e2).trans (by rw [collatzT_of_even (by omega)]; omega)
  have e4 : collatzT^[4] (3 * Y + 2) = 36 * Q - 4 :=
    (iter_step 3 _ _ e3).trans (by rw [collatzT_of_even (by omega)]; omega)
  have e5 : collatzT^[5] (3 * Y + 2) = 18 * Q - 2 :=
    (iter_step 4 _ _ e4).trans (by rw [collatzT_of_even (by omega)]; omega)
  have e6 : collatzT^[6] (3 * Y + 2) = 2 ^ r * (9 * w) - 1 :=
    (iter_step 5 _ _ e5).trans (by
      rw [collatzT_of_even (by omega)]
      have : 2 ^ r * (9 * w) = 9 * Q := by rw [hQdef]; ring
      omega)
  have hblkval : ∀ s, s ≤ r → collatzT^[s + 6] (3 * Y + 2) = 2 ^ (r - s) * 3 ^ s * (9 * w) - 1 := by
    intro s hs
    rw [Function.iterate_add_apply, e6]
    have := iter_block s (r - s) (9 * w) (by omega)
    rwa [Nat.sub_add_cancel hs] at this
  have hmid : collatzT^[r + 6] (3 * Y + 2) = 18432 * g + 9224 := by
    rw [hblkval r le_rfl]
    have : 2 ^ (r - r) * 3 ^ r * (9 * w) = 9 * (3 ^ r * w) := by
      rw [Nat.sub_self]; ring
    omega
  have m1 : collatzT^[r + 6 + 1] (3 * Y + 2) = 9216 * g + 4612 :=
    (iter_step _ _ _ hmid).trans (by rw [collatzT_of_even (by omega)]; omega)
  have m2 : collatzT^[r + 6 + 2] (3 * Y + 2) = 4608 * g + 2306 :=
    (iter_step _ _ _ m1).trans (by rw [collatzT_of_even (by omega)]; omega)
  have m3 : collatzT^[r + 6 + 3] (3 * Y + 2) = 2304 * g + 1153 :=
    (iter_step _ _ _ m2).trans (by rw [collatzT_of_even (by omega)]; omega)
  have m4 : collatzT^[r + 6 + 4] (3 * Y + 2) = 3456 * g + 1730 :=
    (iter_step _ _ _ m3).trans (by rw [collatzT_of_odd (by omega)]; omega)
  have m5 : collatzT^[r + 6 + 5] (3 * Y + 2) = 1728 * g + 865 :=
    (iter_step _ _ _ m4).trans (by rw [collatzT_of_even (by omega)]; omega)
  have m6 : collatzT^[r + 6 + 6] (3 * Y + 2) = 2592 * g + 1298 :=
    (iter_step _ _ _ m5).trans (by rw [collatzT_of_odd (by omega)]; omega)
  have m7 : collatzT^[r + 6 + 7] (3 * Y + 2) = 1296 * g + 649 :=
    (iter_step _ _ _ m6).trans (by rw [collatzT_of_even (by omega)]; omega)
  have m8 : collatzT^[r + 6 + 8] (3 * Y + 2) = 1944 * g + 974 :=
    (iter_step _ _ _ m7).trans (by rw [collatzT_of_odd (by omega)]; omega)
  have m9 : collatzT^[r + 6 + 9] (3 * Y + 2) = 972 * g + 487 :=
    (iter_step _ _ _ m8).trans (by rw [collatzT_of_even (by omega)]; omega)
  have m10 : collatzT^[r + 6 + 10] (3 * Y + 2) = 1458 * g + 731 :=
    (iter_step _ _ _ m9).trans (by rw [collatzT_of_odd (by omega)]; omega)
  have m11 : collatzT^[r + 6 + 11] (3 * Y + 2) = 2187 * g + 1097 :=
    (iter_step _ _ _ m10).trans (by rw [collatzT_of_odd (by omega)]; omega)
  refine ⟨?_, ?_⟩
  swap
  · rw [hFk, show r + 17 = r + 6 + 11 by omega, m11]; omega
  rw [hL]
  -- ranks
  have ev : ∀ (s n : ℕ), collatzT^[s] (3 * Y + 2) = n → n % 2 = 0 → n ≠ 0 →
      ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[s + 1] (3 * Y + 2)) →
      ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[s] (3 * Y + 2)) := by
    intro s n hs h2 h0 hnext
    rw [Function.iterate_succ_apply', hs, rho_T_even n h2 h0] at hnext
    rw [hs]; exact hnext
  have hv9 : padicValNat 3 (9 * w) = 2 := by
    rw [padicValNat.mul (by norm_num) (by omega), padicValNat.eq_zero_of_not_dvd hw3,
      show (9 : ℕ) = 3 ^ 2 by norm_num, padicValNat.prime_pow]
  have hblk : ∀ s, s < r → ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[s + 6] (3 * Y + 2)) := by
    intro s hs
    rw [hblkval s hs.le, rho_block (r - s) s (9 * w) (by omega) (by omega), hv9,
      show r - s + s = r by omega, hQdef]
    push_cast
    apply le_of_eq
    ring
  have hrk : 4 * Q ≤ 972 * g + 488 := by omega
  have hrk' : ((4 * Q : ℕ) : ℚ) ≤ ((972 * g + 488 : ℕ) : ℚ) := by exact_mod_cast hrk
  have P1 : ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[1] (3 * Y + 2)) := by
    rw [e0]; exact rho_unit _ _ (by omega) (by omega) (by omega)
  have P3 : ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[r + 6 + 3] (3 * Y + 2)) := by
    rw [m3]; exact rho_unit _ _ (by omega) (by omega) (by omega)
  have P5 : ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[r + 6 + 5] (3 * Y + 2)) := by
    rw [m5]; exact rho_unit _ _ (by omega) (by omega) (by omega)
  have P7 : ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[r + 6 + 7] (3 * Y + 2)) := by
    rw [m7]; exact rho_unit _ _ (by omega) (by omega) (by omega)
  have P9 : ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[r + 6 + 9] (3 * Y + 2)) := by
    rw [m9]; exact rho_unit _ _ (by omega) (by omega) (by omega)
  have P10 : ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[r + 6 + 10] (3 * Y + 2)) := by
    rw [m10]
    have hv : padicValNat 3 (1458 * g + 731 + 1) = 1 := by
      rw [show 1458 * g + 731 + 1 = 3 * (486 * g + 244) by omega,
        padicValNat.mul (by norm_num) (by omega), padicValNat_self,
        padicValNat.eq_zero_of_not_dvd (by omega)]
    rw [rho_odd _ 1 (by omega) hv]
    have hn : 3 * (4 * Q) ≤ 2 * (1458 * g + 731 + 1) := by omega
    have hn' : ((3 * (4 * Q) : ℕ) : ℚ) ≤ ((2 * (1458 * g + 731 + 1) : ℕ) : ℚ) := by
      exact_mod_cast hn
    push_cast at hn' ⊢
    linarith
  have Pm2 := ev (r + 6 + 2) _ m2 (by omega) (by omega) P3
  have Pm1 := ev (r + 6 + 1) _ m1 (by omega) (by omega) Pm2
  have Pm0 := ev (r + 6) _ hmid (by omega) (by omega) Pm1
  have Pm4 := ev (r + 6 + 4) _ m4 (by omega) (by omega) P5
  have Pm6 := ev (r + 6 + 6) _ m6 (by omega) (by omega) P7
  have Pm8 := ev (r + 6 + 8) _ m8 (by omega) (by omega) P9
  have P6 : ((4 * Q : ℕ) : ℚ) ≤ rho (collatzT^[5 + 1] (3 * Y + 2)) := hblk 0 (by omega)
  have Pe5 := ev 5 _ e5 (by omega) (by omega) P6
  have Pe4 := ev 4 _ e4 (by omega) (by omega) Pe5
  have Pe3 := ev 3 _ e3 (by omega) (by omega) Pe4
  have Pe2 := ev 2 _ e2 (by omega) (by omega) Pe3
  have Pe0 := ev 0 (3 * Y + 2) rfl (by omega) (by omega) P1
  intro t ht
  by_cases h6 : t < 6
  · interval_cases t
    · exact Pe0
    · exact P1
    · exact Pe2
    · exact Pe3
    · exact Pe4
    · exact Pe5
  by_cases hb : t < r + 6
  · obtain ⟨s, rfl⟩ : ∃ s, t = s + 6 := ⟨t - 6, by omega⟩
    exact hblk s (by omega)
  obtain ⟨j, rfl⟩ : ∃ j, t = r + 6 + j := ⟨t - (r + 6), by omega⟩
  have hj : j < 11 := by omega
  interval_cases j
  · exact Pm0
  · exact Pm1
  · exact Pm2
  · exact P3
  · exact Pm4
  · exact P5
  · exact Pm6
  · exact P7
  · exact Pm8
  · exact P9
  · exact P10

/-! The guard chain -/

/-- Every guard of the chain `k_1, k_2, ...` from `Y` holds. -/
def Good : List ℕ → ℕ → Prop
  | [], _ => True
  | k :: ks, Y => L5169.guard k Y ∧ Good ks (L5169.Fk k Y)

theorem Good.of_append_left : ∀ (l₁ l₂ : List ℕ) (Y : ℕ), Good (l₁ ++ l₂) Y → Good l₁ Y := by
  intro l₁
  induction l₁ with
  | nil => intro l₂ Y _; trivial
  | cons k l ih =>
    intro l₂ Y h
    exact ⟨h.1, ih l₂ _ h.2⟩

theorem run_append (u v : List L5169.Letter) (x : ℕ) :
    L5169.run (u ++ v) x = (L5169.run u x).bind (L5169.run v) := by
  induction u generalizing x with
  | nil => simp [L5169.run]
  | cons a u ih => simp [L5169.run, ih, Option.bind_assoc]

theorem run_replicate_O : ∀ (m c : ℕ), 1 ≤ c →
    L5169.run (List.replicate m L5169.Letter.O) (2 ^ m * c - 1) = some (3 ^ m * c - 1) := by
  intro m
  induction m with
  | zero => intro c _; simp [L5169.run]
  | succ m ih =>
    intro c hc
    have hA : 1 ≤ 2 ^ m * c := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have h1 : 2 ^ (m + 1) * c - 1 = 2 * (2 ^ m * c) - 1 := by ring_nf
    have h2 : (3 * (2 * (2 ^ m * c) - 1) + 1) / 2 = 2 ^ m * (3 * c) - 1 := by
      have : 2 ^ m * (3 * c) = 3 * (2 ^ m * c) := by ring
      omega
    have hodd : (2 * (2 ^ m * c) - 1) % 2 = 1 := by omega
    simp only [List.replicate_succ, L5169.run, L5169.letter, h1, hodd, ↓reduceIte,
      Option.bind_some, h2]
    rw [ih (3 * c) (by omega)]
    ring_nf

theorem run_chain : ∀ (l : List ℕ) (Y : ℕ), (∀ k ∈ l, 19 ≤ k) → 0 < Y → Good l Y →
    L5169.run (l.flatMap L5169.wordX) (3 * Y + 2) = some (3 * Ychain l Y + 2) ∧
      L5169.run (l.flatMap L5169.wordY) Y = some (Ychain l Y) := by
  intro l
  induction l with
  | nil => intro Y _ _ _; simp [L5169.run, Ychain]
  | cons k l ih =>
    intro Y hk hY hg
    obtain ⟨X', Y', hX, hYY, hXY, hFk, h5⟩ :=
      L5169.pairOutput_proof k (hk k (by simp) |>.trans' (by omega)) Y hY hg.1
    have hg2 : Good l Y' := hFk ▸ hg.2
    obtain ⟨ih1, ih2⟩ := ih Y' (fun k' hk' => hk k' (by simp [hk'])) (by omega) hg2
    simp only [List.flatMap_cons, run_append, hX, hYY, Option.bind_some, hXY, Ychain, ← hFk]
    exact ⟨ih1, ih2⟩

/-! The window -/

theorem window : ∀ (ks : List ℕ), (∀ k ∈ ks, 19 ≤ k) → ∀ Y : ℕ, 0 < Y → ¬ 3 ∣ Y + 8 →
    Good (ks ++ [19]) Y → ∀ t : ℕ, t ≤ (ks.map (· + 11)).sum →
      ((Y + 8 : ℕ) : ℚ) / 16 ≤ rho (collatzT^[t] (3 * Y + 2)) := by
  intro ks
  induction ks with
  | nil =>
    intro _ Y _ h3 hg t ht
    have ht0 : t = 0 := by simpa using ht
    subst ht0
    exact (wordStep 13 Y le_rfl hg.1 h3).1 0 (by omega)
  | cons k ks ih =>
    intro hks Y hY h3 hg t ht
    have hk : 19 ≤ k := hks k (by simp)
    obtain ⟨r, rfl⟩ : ∃ r, k = r + 6 := ⟨k - 6, by omega⟩
    obtain ⟨hA, hB⟩ := wordStep r Y (by omega) hg.1 h3
    by_cases htl : t < r + 17
    · exact hA t htl
    obtain ⟨X', Y', hX, hYY, hXY, hFk, h5⟩ := L5169.pairOutput_proof (r + 6) (by omega) Y hY hg.1
    have hgr := L5169.growth_proof (r + 6) hk Y hY hg.1
    rw [← hFk] at hgr hB
    have hg2 : Good (ks ++ [19]) (L5169.Fk (r + 6) Y) := hg.2
    rw [← hFk] at hg2
    obtain ⟨t', rfl⟩ : ∃ t', t = t' + (r + 17) := ⟨t - (r + 17), by omega⟩
    have hsum : t' ≤ (ks.map (· + 11)).sum := by
      simp only [List.map_cons, List.sum_cons] at ht
      omega
    have := ih (fun k' hk' => hks k' (by simp [hk'])) Y' (by omega) (by omega) hg2 t' hsum
    rw [Function.iterate_add_apply, hB]
    refine le_trans ?_ this
    have : ((Y + 8 : ℕ) : ℚ) ≤ ((Y' + 8 : ℕ) : ℚ) := by exact_mod_cast (by omega)
    linarith

/-- The sequence guard is one residue class: composing the card's update (1). -/
theorem exists_good : ∀ ks : List ℕ, (∀ k ∈ ks, 19 ≤ k) →
    ∃ a e : ℕ, ∀ Y : ℕ, Y ≡ a [MOD 2 ^ e] → 0 < Y → Good ks Y := by
  intro ks
  induction ks with
  | nil => intro _; exact ⟨0, 0, fun _ _ _ => trivial⟩
  | cons k ks ih =>
    intro hks
    have hk : 19 ≤ k := hks k (by simp)
    obtain ⟨a', e', H'⟩ := ih (fun k' hk' => hks k' (by simp [hk']))
    obtain ⟨N, hN⟩ : ∃ N, N = k + 11 + e' := ⟨_, rfl⟩
    obtain ⟨C, hC⟩ : ∃ C, C = 8 * 3 ^ k + 295 * 2 ^ k := ⟨_, rfl⟩
    obtain ⟨T0, hT0⟩ : ∃ T0, T0 = 2 ^ (k + 11) * a' := ⟨_, rfl⟩
    have hM1 : 1 < 2 ^ N := Nat.one_lt_two_pow (by omega)
    obtain ⟨d, hd⟩ : ∃ d, 2 ^ N = d + 1 := ⟨2 ^ N - 1, by omega⟩
    obtain ⟨i, -, hi⟩ := Nat.exists_mul_mod_eq_one_of_coprime
      (Nat.Coprime.pow k N (by norm_num : Nat.Coprime 3 2)) hM1
    refine ⟨i * (T0 + d * C), N, ?_⟩
    intro Y hY hY0
    -- the congruence `3^k Y + C = T0 mod 2^N`
    have hS : 3 ^ k * Y + C ≡ T0 [MOD 2 ^ N] := by
      rw [Nat.modEq_iff_dvd] at hY ⊢
      obtain ⟨q1, hq1⟩ := hY
      have hi' : ((2 ^ N : ℕ) : ℤ) ∣ 1 - ((3 ^ k * i : ℕ) : ℤ) := by
        have : (3 ^ k * i : ℕ) ≡ 1 [MOD 2 ^ N] := by
          unfold Nat.ModEq; rw [hi, Nat.mod_eq_of_lt hM1]
        exact Nat.modEq_iff_dvd.mp this
      obtain ⟨q2, hq2⟩ := hi'
      refine ⟨-(C : ℤ) + q2 * ((T0 : ℤ) + d * C) + 3 ^ k * q1, ?_⟩
      have hdz : ((2 ^ N : ℕ) : ℤ) = d + 1 := by exact_mod_cast hd
      push_cast at hq1 hq2 hdz ⊢
      rw [hdz] at hq1 hq2 ⊢
      linear_combination ((3 : ℤ) ^ k) * hq1 + ((T0 : ℤ) + d * C) * hq2
    have hS' : 2 ^ (k + 11) ∣ 3 ^ k * Y + C := by
      have h1 := hS.of_dvd (pow_dvd_pow 2 (by omega : k + 11 ≤ N))
      have h2 : T0 ≡ 0 [MOD 2 ^ (k + 11)] :=
        Nat.modEq_zero_iff_dvd.mpr ⟨a', hT0⟩
      exact Nat.modEq_zero_iff_dvd.mp (h1.trans h2)
    have hk7 : 7 ≤ k := by omega
    have hgd : L5169.guard k Y := by
      rw [(L5169.claim.2.1 k hk7 Y hY0)]
      have : 3 ^ k * (Y + 8) + 295 * 2 ^ k = 3 ^ k * Y + C := by rw [hC]; ring
      rwa [this]
    obtain ⟨F, hF⟩ := hS'
    have hFk : L5169.Fk k Y = F := by
      unfold L5169.Fk
      have : 3 ^ k * (Y + 8) + 295 * 2 ^ k = 2 ^ (k + 11) * F := by rw [← hF, hC]; ring
      rw [this]
      exact Nat.mul_div_cancel_left _ (by positivity)
    obtain ⟨X', Y', hX, hYY, hXY, hFk', h5⟩ := L5169.pairOutput_proof k hk7 Y hY0 hgd
    have hFpos : 0 < F := by rw [hFk] at hFk'; omega
    have hFmod : F ≡ a' [MOD 2 ^ e'] := by
      refine Nat.ModEq.mul_left_cancel' (c := 2 ^ (k + 11)) (by positivity) ?_
      rw [← pow_add, show k + 11 + e' = N from hN.symm]
      rw [← hF, ← hT0]
      exact hS
    refine ⟨hgd, ?_⟩
    rw [hFk]
    exact H' F hFmod hFpos

/-- The initial odd prefix: every rank is that of the start. -/
theorem rho_init (m c s : ℕ) (hs : s < m) (hc : 1 ≤ c) (h3 : ¬ 3 ∣ c) :
    rho (collatzT^[s] (2 ^ m * c - 1)) = (2 : ℚ) ^ m * c := by
  have h := iter_block s (m - s) c hc
  rw [Nat.sub_add_cancel hs.le] at h
  rw [h, rho_block (m - s) s c (by omega) hc, padicValNat.eq_zero_of_not_dvd h3,
    Nat.sub_add_cancel hs.le]
  simp

theorem arith_q (Y0 q : ℕ) (hq : Y0 = 3 ^ 15 * q + (3 ^ 14 - 1)) :
    3 ^ 14 * (3 * q + 1) = Y0 + 1 ∧ ¬ 3 ∣ Y0 + 8 ∧ ¬ 3 ∣ 3 * q + 1 := by
  refine ⟨by omega, by omega, by omega⟩

theorem arith_big (Y0 q N : ℕ) (hq : Y0 = 3 ^ 15 * q + (3 ^ 14 - 1))
    (hY : 3 ^ 15 * (N + 1) ≤ Y0) : N < 3 * q + 1 := by
  omega

theorem arith_yz (Y0 q : ℕ) (hq : Y0 = 3 ^ 15 * q + (3 ^ 14 - 1)) :
    Yzero (3 * q + 1) = Y0 := by
  unfold Yzero; omega

theorem arith_mod6 (q : ℕ) (h : Odd (3 * q + 1)) : (3 * q + 1) % 6 = 1 := by
  have := Nat.odd_iff.mp h
  omega

theorem odd_succ (Y0 : ℕ) (h : 2 ∣ Y0 + 8) : Odd (Y0 + 1) := by
  rw [Nat.odd_iff]; omega

theorem arith_rank (v Y0 : ℕ) (h : 3 ^ 14 * v = Y0 + 1) :
    16 * (2 ^ 15 * v) < Y0 + 8 := by
  omega

theorem arith_run (v Y0 : ℕ) (h : 3 ^ 14 * v = Y0 + 1) : 3 ^ 15 * v - 1 = 3 * Y0 + 2 := by
  omega

theorem arith_t (t S : ℕ) (h : 15 ≤ t) (ht : t ≤ 15 + S) : ∃ t', t = t' + 15 ∧ t' ≤ S :=
  ⟨t - 15, by omega, by omega⟩

theorem claim : statement := by
  intro ks hne hks N
  have hks' : ∀ k ∈ ks ++ [19], 19 ≤ k := by
    intro k hk
    rcases List.mem_append.mp hk with h | h
    · exact hks k h
    · simp at h; omega
  obtain ⟨a, e, ha⟩ := exists_good (ks ++ [19]) hks'
  have hco : Nat.Coprime (2 ^ e) (3 ^ 15) := Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨y0, hy0a, hy0b⟩ := Nat.chineseRemainder hco a (3 ^ 14 - 1)
  obtain ⟨Y0, hY0def⟩ : ∃ Y0, Y0 = y0 + 2 ^ e * (3 ^ 15 * (N + 1)) := ⟨_, rfl⟩
  have h2e : 1 ≤ 2 ^ e := Nat.one_le_two_pow
  have hbig : 3 ^ 15 * (N + 1) ≤ 2 ^ e * (3 ^ 15 * (N + 1)) := Nat.le_mul_of_pos_left _ h2e
  have hYbig : 3 ^ 15 * (N + 1) ≤ Y0 := by rw [hY0def]; exact hbig.trans (Nat.le_add_left _ _)
  have hYa : Y0 ≡ a [MOD 2 ^ e] := by
    have : Y0 ≡ y0 [MOD 2 ^ e] := by
      unfold Nat.ModEq
      rw [hY0def]
      exact Nat.add_mul_mod_self_left _ _ _
    exact this.trans hy0a
  have hYb : Y0 % 3 ^ 15 = 3 ^ 14 - 1 := by
    have h1 : Y0 % 3 ^ 15 = y0 % 3 ^ 15 := by
      rw [hY0def, show 2 ^ e * (3 ^ 15 * (N + 1)) = 3 ^ 15 * (2 ^ e * (N + 1)) by ring]
      exact Nat.add_mul_mod_self_left _ _ _
    rw [h1, hy0b]
    exact Nat.mod_eq_of_lt (by norm_num)
  have hYpos : 0 < Y0 := lt_of_lt_of_le (by positivity) hYbig
  have hgood := ha Y0 hYa hYpos
  have hdiv := Nat.div_add_mod Y0 (3 ^ 15)
  rw [hYb] at hdiv
  obtain ⟨q, hq⟩ : ∃ q, Y0 = 3 ^ 15 * q + (3 ^ 14 - 1) := ⟨_, hdiv.symm⟩
  obtain ⟨hYz, h3, hv3⟩ := arith_q Y0 q hq
  have hqN := arith_big Y0 q N hq hYbig
  obtain ⟨k1, rest, hks1⟩ : ∃ k1 rest, ks = k1 :: rest := by
    cases ks with
    | nil => exact absurd rfl hne
    | cons k1 rest => exact ⟨k1, rest, rfl⟩
  have hk1 : 19 ≤ k1 := hks k1 (by rw [hks1]; simp)
  have hg1 : L5169.guard k1 Y0 := by
    rw [hks1] at hgood
    exact hgood.1
  have h2d : 2 ∣ Y0 + 8 := by
    have h := pow_padicValNat_dvd (p := 2) (n := Y0 + 8)
    rw [hg1.1] at h
    exact (dvd_pow_self 2 (by omega)).trans h
  have hodd : Odd (3 * q + 1) := by
    have h := odd_succ Y0 h2d
    rw [← hYz] at h
    exact (Nat.odd_mul.mp h).2
  have hv1 : 1 ≤ 3 * q + 1 := Nat.le_add_left _ _
  have hYzv : Yzero (3 * q + 1) = Y0 := arith_yz Y0 q hq
  have h3v : 3 ^ 14 * (3 * q + 1) = Y0 + 1 := hYz
  refine ⟨3 * q + 1, hqN, hodd, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [Nat.gcd_comm, Nat.gcd_rec]
    rw [arith_mod6 q hodd]
    rfl
  · have := rho_init 15 (3 * q + 1) 0 (by norm_num) hv1 hv3
    unfold Hof rankR
    exact this
  · have := rho_init 14 (3 * q + 1) 0 (by norm_num) hv1 hv3
    simp only [pof, rankR, Function.iterate_zero, id_eq] at this ⊢
    rw [this]
    ring
  · intro j hj
    have hgj : Good (ks.take j) Y0 := by
      refine Good.of_append_left _ (ks.drop j ++ [19]) Y0 ?_
      rw [← List.append_assoc, List.take_append_drop]
      exact hgood
    have hkj : ∀ k ∈ ks.take j, 19 ≤ k := fun k hk => hks k (List.mem_of_mem_take hk)
    obtain ⟨r1, r2⟩ := run_chain (ks.take j) Y0 hkj hYpos hgj
    rw [hYzv]
    refine ⟨?_, ?_⟩
    · unfold Hof
      rw [run_append, run_replicate_O 15 (3 * q + 1) hv1, Option.bind_some,
        arith_run _ _ h3v]
      exact r1
    · unfold pof
      rw [run_append, run_replicate_O 14 (3 * q + 1) hv1, Option.bind_some]
      have hpY : 3 ^ 14 * (3 * q + 1) - 1 = Y0 := hYzv
      rw [hpY]
      exact r2
  · intro t ht
    have := rho_init 15 (3 * q + 1) t ht hv1 hv3
    unfold Hof rankR
    exact this
  · intro t h15 ht
    obtain ⟨t', rfl, ht'⟩ := arith_t t _ h15 ht
    have hT15 : collatzT^[15] (Hof (3 * q + 1)) = 3 * Y0 + 2 := by
      have := iter_block 15 0 (3 * q + 1) hv1
      simp only [Nat.zero_add, pow_zero, one_mul] at this
      unfold Hof
      rw [this]
      exact arith_run _ _ h3v
    rw [Function.iterate_add_apply, hT15]
    have hw := window ks hks Y0 hYpos h3 hgood t' ht'
    refine lt_of_lt_of_le ?_ hw
    unfold rankR
    rw [lt_div_iff₀ (by norm_num)]
    have h := arith_rank _ _ h3v
    have h' : ((16 * (2 ^ 15 * (3 * q + 1)) : ℕ) : ℚ) < ((Y0 + 8 : ℕ) : ℚ) := by
      exact_mod_cast h
    push_cast at h' ⊢
    linarith

end Collatz.L5170
