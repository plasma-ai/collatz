/-
Collatz/ModelsComputation/L5412_SelectedLeafFloor/Proof.lean -- proof of
claim L5412.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The bounded inverse construction: `Reach n w v` is `n` fertile-child
  steps `3u + 1 = 2^s w` with `s ∈ [3, 8]`; `exists_child` supplies one
  step, `reach_path` bounds the shortcut path from `v` down to `w` by
  `128^n w`, `reach_inv` records the exact form
  `3^n v + E = 2^S u` with `5E < 2^S`, and `exists_j_good` is the
  covering certificate: some `j ≤ 4` further steps put the binary
  mantissa of `v` in `[3/2, 2)` (`Good`). `reach_fiber_all` bounds the
  fibre of an output by `6 + 6^2 + ... + 6^5 = 9330`.
* The transfer of the boxed predecessor count: `wmap` sends a boxed
  start to the first non-multiple of three on its orbit,
  `wmap_fiber` bounds its fibres by `2 + log_2 X`, and `count_leaves`
  composes it with the inverse construction into `V`, at least
  `|P| / (B0 (2 + log_2 X))` odd fertile points whose paths to `b` stay
  below `2^35 X`.
* The two-height consumer: `leaf_facts` and `exit_lift` place the top of
  each `v ∈ V` in `Z_A` (or double it into `Z_(2A)`) with first exit
  `a_A` (or `a_(2A)`); `U_ge` reads `eta_A(a_A)^2 <= U(A)` from the
  transport of L5405; `lower_nat` gives `N^2 <= 2 (U(A) + U(2A))`, and
  `part1` multiplies in the boxed floor of L5400.
* The consequences: `growth` (a power of 2 beats `(k+2)^2`), `lw_lower`
  (the lower bound at `A = 2^k` against `A^(5/4)` when `b^42 <= 2^42 A`),
  `no_reach` (an eventual bound `D A^(5/4)` forbids an orbit of such a `b`
  from reaching `4A`), then `part2a` (the root of L5400 along an unbounded
  orbit) and `part2b` (`A` with `m^42 <= A < 2 m^42`; `post_odd` gives
  the first post-odd point `b <= 2m` of an orbit that reaches `4A`).
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5400_BoxedPredecessorExitFloor.Proof
import Collatz.ModelsComputation.L5405_PrimitiveReturnLeafRecurrence.Proof
import Collatz.ModelsComputation.L5412_SelectedLeafFloor.Statement

namespace Collatz.L5412

open Collatz Collatz.L5405 Filter

/-! ## The inverse construction -/

/-! ## Basic facts on `T` -/

theorem T_le (x : ℕ) : 2 * collatzT x ≤ 3 * x + 1 := by
  unfold collatzT; split_ifs <;> omega

theorem T_two_mul (x : ℕ) : collatzT (2 * x) = x := by
  rw [collatzT_of_even (by omega)]; omega

/-! ## The inverse construction -/

/-- `Reach n w v`: `v` is obtained from `w` by `n` fertile-child steps
`u = (2^s w - 1)/3` with exponents `s ∈ [3, 8]`. -/
def Reach : ℕ → ℕ → ℕ → Prop
  | 0, w, v => w = v
  | n + 1, w, v => ∃ s u : ℕ, 3 ≤ s ∧ s ≤ 8 ∧ 3 * u + 1 = 2 ^ s * w ∧ ¬ 3 ∣ u ∧ Reach n u v

theorem exists_child {w : ℕ} (hw : ¬ 3 ∣ w) :
    ∃ s u : ℕ, 3 ≤ s ∧ s ≤ 8 ∧ 3 * u + 1 = 2 ^ s * w ∧ ¬ 3 ∣ u := by
  have h9 : w % 9 = 1 ∨ w % 9 = 2 ∨ w % 9 = 4 ∨ w % 9 = 5 ∨ w % 9 = 7 ∨ w % 9 = 8 := by omega
  rcases h9 with h | h | h | h | h | h
  · exact ⟨4, (16 * w - 1) / 3, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨3, (8 * w - 1) / 3, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨6, (64 * w - 1) / 3, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨3, (8 * w - 1) / 3, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨4, (16 * w - 1) / 3, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨5, (32 * w - 1) / 3, by norm_num, by norm_num, by omega, by omega⟩

theorem reach_exists (j : ℕ) : ∀ u : ℕ, ¬ 3 ∣ u → ∃ v, Reach j u v := by
  induction j with
  | zero => intro u _; exact ⟨u, rfl⟩
  | succ j ih =>
    intro u hu
    obtain ⟨s, u1, h1, h2, h3, h4⟩ := exists_child hu
    obtain ⟨v, hv⟩ := ih u1 h4
    exact ⟨v, s, u1, h1, h2, h3, h4, hv⟩

theorem reach_trans (n m : ℕ) : ∀ w u v : ℕ, Reach n w u → Reach m u v → Reach (n + m) w v := by
  induction n with
  | zero => intro w u v h1 h2; rw [Nat.zero_add]; rw [← h1] at h2; exact h2
  | succ n ih =>
    intro w u v h1 h2
    obtain ⟨s, w1, hs1, hs2, he, hf, hr⟩ := h1
    rw [Nat.succ_add]
    exact ⟨s, w1, hs1, hs2, he, hf, ih w1 u v hr h2⟩

theorem halve_iter {e r : ℕ} (w : ℕ) (h : r ≤ e) :
    collatzT^[r] (2 ^ e * w) = 2 ^ (e - r) * w := by
  have : 2 ^ e * w = 2 ^ r * (2 ^ (e - r) * w) := by
    rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' h]
  rw [this]; exact L5400.iterate_T_two_pow_mul r _

/-- The path from `v` down to `w` stays below `128^n w`. -/
theorem reach_path (n : ℕ) : ∀ w v : ℕ, Reach n w v →
    ∃ k : ℕ, collatzT^[k] v = w ∧ ∀ i ≤ k, collatzT^[i] v ≤ 128 ^ n * w := by
  induction n with
  | zero =>
    intro w v h
    have h' : w = v := h
    subst h'
    exact ⟨0, rfl, fun i hi => by
      have : i = 0 := by omega
      subst this; simp⟩
  | succ n ih =>
    intro w v h
    obtain ⟨s, u, hs1, hs2, he, hf, hr⟩ := h
    obtain ⟨k, hk, hb⟩ := ih u v hr
    have hs : 2 ^ s ≤ 256 := by
      calc 2 ^ s ≤ 2 ^ 8 := Nat.pow_le_pow_right (by norm_num) hs2
        _ = 256 := by norm_num
    have hu128 : u ≤ 128 * w := by
      have : 0 < w := by
        rcases Nat.eq_zero_or_pos w with h0 | h0
        · subst h0; simp at he
        · exact h0
      nlinarith
    have h2s : 2 ^ s = 2 * 2 ^ (s - 1) := by
      rw [← pow_succ']; congr 1; omega
    have hc : 3 * u + 1 = 2 * (2 ^ (s - 1) * w) := by rw [he, h2s]; ring
    have hu_odd : u % 2 = 1 := by omega
    have hTu : collatzT u = 2 ^ (s - 1) * w := by
      rw [collatzT_of_odd hu_odd]; omega
    have hs128 : 2 ^ (s - 1) ≤ 128 := by
      calc 2 ^ (s - 1) ≤ 2 ^ 7 := Nat.pow_le_pow_right (by norm_num) (by omega)
        _ = 128 := by norm_num
    have hpos : 0 < 128 ^ n := by positivity
    refine ⟨(s - 1) + (1 + k), ?_, fun i hi => ?_⟩
    · rw [Function.iterate_add_apply, Function.iterate_add_apply, hk, Function.iterate_one, hTu]
      have := halve_iter (e := s - 1) (r := s - 1) w le_rfl
      simpa using this
    · by_cases hik : i ≤ k
      · calc collatzT^[i] v ≤ 128 ^ n * u := hb i hik
          _ ≤ 128 ^ n * (128 * w) := Nat.mul_le_mul_left _ hu128
          _ = 128 ^ (n + 1) * w := by ring
      · have hi1 : collatzT^[i] v = collatzT^[i - k - 1] (collatzT u) := by
          have : i = (i - k - 1) + 1 + k := by omega
          rw [this, Function.iterate_add_apply, Function.iterate_add_apply, hk, Function.iterate_one]
          simp
        rw [hi1, hTu, halve_iter w (by omega : i - k - 1 ≤ s - 1)]
        calc 2 ^ (s - 1 - (i - k - 1)) * w ≤ 128 * w := Nat.mul_le_mul_right _ (le_trans
              (Nat.pow_le_pow_right (by norm_num) (Nat.sub_le _ _)) hs128)
          _ = 128 ^ 1 * w := by ring
          _ ≤ 128 ^ (n + 1) * w :=
              Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) (by omega))

/-- The exact form of the inverse chain: `v = (2^S / 3^n)(u - e)` with `e < 1/5`. -/
theorem reach_inv (n : ℕ) : ∀ u v : ℕ, Reach n u v →
    ∃ S E : ℕ, 3 * n ≤ S ∧ 3 ^ n * v + E = 2 ^ S * u ∧
      5 * E * 8 ^ n + 2 ^ S * 3 ^ n ≤ 2 ^ S * 8 ^ n := by
  induction n with
  | zero =>
    intro u v h
    have h' : u = v := h
    subst h'
    exact ⟨0, 0, le_rfl, by simp, by simp⟩
  | succ n ih =>
    intro u v h
    obtain ⟨s, u1, hs1, hs2, he, hf, hr⟩ := h
    obtain ⟨S1, E1, hS1, hE, hI⟩ := ih u1 v hr
    refine ⟨S1 + s, 3 * E1 + 2 ^ S1, by omega, ?_, ?_⟩
    · calc 3 ^ (n + 1) * v + (3 * E1 + 2 ^ S1) = 3 * (3 ^ n * v + E1) + 2 ^ S1 := by ring
        _ = 3 * (2 ^ S1 * u1) + 2 ^ S1 := by rw [hE]
        _ = 2 ^ S1 * (3 * u1 + 1) := by ring
        _ = 2 ^ S1 * (2 ^ s * u) := by rw [he]
        _ = 2 ^ (S1 + s) * u := by ring
    · obtain ⟨r, hr8⟩ : ∃ r, 2 ^ s = 8 + r := ⟨2 ^ s - 8, by
        have : 2 ^ 3 ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num) hs1
        norm_num at this; omega⟩
      have hba : 3 ^ n ≤ 8 ^ n := Nat.pow_le_pow_left (by norm_num) n
      have hP : 0 ≤ 2 ^ S1 * r := Nat.zero_le _
      have hk : 2 ^ S1 * r * (3 * 3 ^ n) ≤ 2 ^ S1 * r * (8 * 8 ^ n) :=
        Nat.mul_le_mul_left _ (by omega)
      have e1 : 2 ^ (S1 + s) = 2 ^ S1 * (8 + r) := by rw [pow_add, hr8]
      rw [e1, pow_succ 8 n, pow_succ 3 n]
      nlinarith [hI, hk]

theorem reach_fiber (n : ℕ) : ∀ v : ℕ, ∃ F : Finset ℕ, F.card ≤ 6 ^ n ∧ ∀ w, Reach n w v → w ∈ F := by
  induction n with
  | zero =>
    intro v
    exact ⟨{v}, by simp, fun w h => by
      have h' : w = v := h
      simp [h']⟩
  | succ n ih =>
    intro v
    obtain ⟨F, hc, hF⟩ := ih v
    refine ⟨(F ×ˢ Finset.Icc 3 8).image (fun p => (3 * p.1 + 1) / 2 ^ p.2), ?_, ?_⟩
    · calc _ ≤ (F ×ˢ Finset.Icc 3 8).card := Finset.card_image_le
        _ = F.card * 6 := by simp
        _ ≤ 6 ^ n * 6 := Nat.mul_le_mul_right _ hc
        _ = 6 ^ (n + 1) := by ring
    · intro w h
      obtain ⟨s, u, hs1, hs2, he, hf, hr⟩ := h
      refine Finset.mem_image.mpr ⟨(u, s), Finset.mem_product.mpr ⟨hF u hr, ?_⟩, ?_⟩
      · simp [hs1, hs2]
      · simp only
        rw [he, Nat.mul_div_cancel_left _ (by positivity)]

theorem reach_fiber_all (v : ℕ) :
    ∃ F : Finset ℕ, F.card ≤ 9330 ∧ ∀ n w, 1 ≤ n → n ≤ 5 → Reach n w v → w ∈ F := by
  choose G hG1 hG2 using fun n => reach_fiber n v
  refine ⟨(Finset.Icc 1 5).biUnion G, ?_, ?_⟩
  · calc _ ≤ ∑ n ∈ Finset.Icc 1 5, (G n).card := Finset.card_biUnion_le
      _ ≤ ∑ n ∈ Finset.Icc 1 5, 6 ^ n := Finset.sum_le_sum fun n _ => hG1 n
      _ = 9330 := by decide
  · intro n w h1 h2 h
    exact Finset.mem_biUnion.mpr ⟨n, Finset.mem_Icc.mpr ⟨h1, h2⟩, hG2 n w h⟩

/-- `v` has binary mantissa in `[3/2, 2)`. -/
def Good (v : ℕ) : Prop := 3 * 2 ^ Nat.log 2 v ≤ 2 * v

theorem good_of_window {v t : ℕ} (h1 : 3 * 2 ^ t ≤ 2 * v) (h2 : v < 2 ^ (t + 1)) : Good v := by
  have h3 : 2 ^ t ≤ v := by omega
  have := Nat.log_eq_of_pow_le_of_lt_pow h3 h2
  unfold Good; rw [this]; exact h1

/-! ## Mantissa window -/

/-- Some chain of at most four further steps from `u ≥ 5` reaches a `Good` point. -/
theorem exists_j_good {u : ℕ} (hu5 : 5 ≤ u) (hu3 : ¬ 3 ∣ u) :
    ∃ j v : ℕ, j ≤ 4 ∧ Reach j u v ∧ Good v := by
  set p := Nat.log 2 u with hp
  have hq1 : 2 ^ p ≤ u := Nat.pow_log_le_self 2 (by omega)
  have hq2 : u < 2 ^ (p + 1) := Nat.lt_pow_succ_log_self (by norm_num) u
  have hp2 : 2 ≤ p := by
    by_contra h
    have : p ≤ 1 := by omega
    have : 2 ^ (p + 1) ≤ 2 ^ 2 := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  set q := 2 ^ p with hq
  have hq2' : u < 2 * q := by rw [pow_succ] at hq2; omega
  have hqpos : 0 < q := by positivity
  have hcover : 2048 * u ≤ 2511 * q ∨ (75 * q ≤ 64 * u ∧ 64 * u ≤ 93 * q) ∨
      (675 * q ≤ 512 * u ∧ 512 * u ≤ 837 * q) ∨ (25 * q ≤ 16 * u ∧ 16 * u ≤ 31 * q) ∨
      (225 * q ≤ 128 * u ∧ u < 2 * q) := by omega
  -- the common data of a chain of `j` steps
  have key : ∀ j : ℕ, ∀ v : ℕ, Reach j u v → ∃ S E : ℕ, 3 * j ≤ S ∧
      3 ^ j * v + E = 2 ^ S * u ∧ 5 * E ≤ 2 ^ S := by
    intro j v hv
    obtain ⟨S, E, hS, hE, hI⟩ := reach_inv j u v hv
    refine ⟨S, E, hS, hE, ?_⟩
    have h1 : 5 * E * 8 ^ j ≤ 2 ^ S * 8 ^ j := le_trans (Nat.le_add_right _ _) hI
    exact Nat.le_of_mul_le_mul_right h1 (by positivity)
  have hMq : ∀ S : ℕ, 0 < 2 ^ S * q := fun S => by positivity
  rcases hcover with h | h | h | h | h
  · -- j = 4
    obtain ⟨v, hv⟩ := reach_exists 4 u hu3
    obtain ⟨S, E, hS, hE, h5⟩ := key 4 v hv
    refine ⟨4, v, le_rfl, hv, good_of_window (t := S + p - 7) ?_ ?_⟩
    · have hZ : 2 ^ (S + p - 7) * 2 ^ 7 = 2 ^ S * q := by
        rw [← pow_add, hq, ← pow_add]; congr 1; omega
      have a1 := Nat.mul_le_mul_left (2 ^ S) hq1
      have a2 : 2 ^ S * 5 ≤ 2 ^ S * u := Nat.mul_le_mul_left _ hu5
      norm_num at hE hZ
      nlinarith
    · have hZ : 2 ^ (S + p - 7) * 2 ^ 7 = 2 ^ S * q := by
        rw [← pow_add, hq, ← pow_add]; congr 1; omega
      have a1 := Nat.mul_le_mul_left (2 ^ S) h
      have := hMq S
      rw [pow_succ]
      norm_num at hE hZ
      nlinarith
  · -- j = 1
    obtain ⟨v, hv⟩ := reach_exists 1 u hu3
    obtain ⟨S, E, hS, hE, h5⟩ := key 1 v hv
    have hZ : 2 ^ (S + p - 2) * 2 ^ 2 = 2 ^ S * q := by
      rw [← pow_add, hq, ← pow_add]; congr 1; omega
    have a2 : 2 ^ S * 5 ≤ 2 ^ S * u := Nat.mul_le_mul_left _ hu5
    have a1 : (2 ^ S * q) * 75 ≤ (2 ^ S * u) * 64 := by
      have := Nat.mul_le_mul_left (2 ^ S) h.1; linarith
    have a3 : (2 ^ S * u) * 64 ≤ (2 ^ S * q) * 93 := by
      have := Nat.mul_le_mul_left (2 ^ S) h.2; linarith
    have a4 := hMq S
    refine ⟨1, v, by norm_num, hv, good_of_window (t := S + p - 2) ?_ ?_⟩
    · norm_num at hE hZ ⊢
      nlinarith
    · rw [pow_succ]
      norm_num at hE hZ ⊢
      nlinarith
  · -- j = 3
    obtain ⟨v, hv⟩ := reach_exists 3 u hu3
    obtain ⟨S, E, hS, hE, h5⟩ := key 3 v hv
    have hZ : 2 ^ (S + p - 5) * 2 ^ 5 = 2 ^ S * q := by
      rw [← pow_add, hq, ← pow_add]; congr 1; omega
    have a2 : 2 ^ S * 5 ≤ 2 ^ S * u := Nat.mul_le_mul_left _ hu5
    have a1 : (2 ^ S * q) * 675 ≤ (2 ^ S * u) * 512 := by
      have := Nat.mul_le_mul_left (2 ^ S) h.1; linarith
    have a3 : (2 ^ S * u) * 512 ≤ (2 ^ S * q) * 837 := by
      have := Nat.mul_le_mul_left (2 ^ S) h.2; linarith
    have a4 := hMq S
    refine ⟨3, v, by norm_num, hv, good_of_window (t := S + p - 5) ?_ ?_⟩
    · norm_num at hE hZ ⊢
      nlinarith
    · rw [pow_succ]
      norm_num at hE hZ ⊢
      nlinarith
  · -- j = 0
    obtain ⟨v, hv⟩ := reach_exists 0 u hu3
    obtain ⟨S, E, hS, hE, h5⟩ := key 0 v hv
    have hZ : 2 ^ (S + p - 0) * 2 ^ 0 = 2 ^ S * q := by
      rw [← pow_add, hq, ← pow_add]; congr 1
    have a2 : 2 ^ S * 5 ≤ 2 ^ S * u := Nat.mul_le_mul_left _ hu5
    have a1 : (2 ^ S * q) * 25 ≤ (2 ^ S * u) * 16 := by
      have := Nat.mul_le_mul_left (2 ^ S) h.1; linarith
    have a3 : (2 ^ S * u) * 16 ≤ (2 ^ S * q) * 31 := by
      have := Nat.mul_le_mul_left (2 ^ S) h.2; linarith
    have a4 := hMq S
    refine ⟨0, v, by norm_num, hv, good_of_window (t := S + p - 0) ?_ ?_⟩
    · norm_num at hE hZ ⊢
      nlinarith
    · rw [pow_succ]
      norm_num at hE hZ ⊢
      nlinarith
  · -- j = 2
    obtain ⟨v, hv⟩ := reach_exists 2 u hu3
    obtain ⟨S, E, hS, hE, h5⟩ := key 2 v hv
    have hZ : 2 ^ (S + p - 3) * 2 ^ 3 = 2 ^ S * q := by
      rw [← pow_add, hq, ← pow_add]; congr 1; omega
    have a2 : 2 ^ S * 5 ≤ 2 ^ S * u := Nat.mul_le_mul_left _ hu5
    have a1 : (2 ^ S * q) * 225 ≤ (2 ^ S * u) * 128 := by
      have := Nat.mul_le_mul_left (2 ^ S) h.1; linarith
    have a3 : (2 ^ S * u) * 1 ≤ (2 ^ S * q) * 2 := by
      have := Nat.mul_le_mul_left (2 ^ S) (Nat.succ_le_of_lt h.2); linarith
    have a4 := hMq S
    refine ⟨2, v, by norm_num, hv, good_of_window (t := S + p - 3) ?_ ?_⟩
    · norm_num at hE hZ ⊢
      nlinarith
    · rw [pow_succ]
      norm_num at hE hZ ⊢
      nlinarith

theorem exists_good_chain {w : ℕ} (hw : ¬ 3 ∣ w) :
    ∃ n v : ℕ, 1 ≤ n ∧ n ≤ 5 ∧ Reach n w v ∧ Good v := by
  obtain ⟨s, u, hs1, hs2, he, hf⟩ := exists_child hw
  have h2s : 2 ^ s = 2 * 2 ^ (s - 1) := by
    rw [← pow_succ']; congr 1; omega
  have h8 : 2 ^ 3 ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num) hs1
  have hw0 : 1 ≤ w := by
    rcases Nat.eq_zero_or_pos w with h0 | h0
    · subst h0; simp at hw
    · exact h0
  have hge : 8 ≤ 2 ^ s * w := by
    calc 8 = 2 ^ 3 * 1 := by norm_num
      _ ≤ 2 ^ s * w := Nat.mul_le_mul h8 hw0
  have hodd : u % 2 = 1 := by
    have : 3 * u + 1 = 2 * (2 ^ (s - 1) * w) := by rw [he, h2s]; ring
    omega
  have hu5 : 5 ≤ u := by omega
  obtain ⟨j, v, hj, hv, hgood⟩ := exists_j_good hu5 hf
  refine ⟨1 + j, v, by omega, by omega, reach_trans 1 j w u v ?_ hv, hgood⟩
  exact ⟨s, u, hs1, hs2, he, hf, rfl⟩

/-! ## Boxed starts and the first fertile point -/

/-- Before the first non-multiple of three on the orbit of `n`, every value is
a multiple of three, and the orbit is a halving ray into an odd multiple of three. -/
theorem ray_to_fertile : ∀ (i n : ℕ), (∀ j < i, 3 ∣ collatzT^[j] n) → ¬ 3 ∣ collatzT^[i] n →
    (i = 0 → n = collatzT^[i] n) ∧
    (0 < i → ∃ r o : ℕ, n = 2 ^ r * o ∧ 3 * o + 1 = 2 * collatzT^[i] n) := by
  intro i
  induction i with
  | zero => intro n _ _; exact ⟨fun _ => rfl, fun h => by omega⟩
  | succ i ih =>
    intro n hj hw
    have h3n : 3 ∣ n := by simpa using hj 0 (by omega)
    refine ⟨fun h => by omega, fun _ => ?_⟩
    rw [Function.iterate_succ_apply] at hw ⊢
    rcases Nat.eq_zero_or_pos i with hi | hi
    · subst hi
      simp only [Function.iterate_zero, id] at hw ⊢
      have hodd : n % 2 = 1 := by
        by_contra h
        rw [collatzT_of_even (by omega)] at hw
        omega
      refine ⟨0, n, by simp, ?_⟩
      rw [collatzT_of_odd hodd]; omega
    · have hj' : ∀ j < i, 3 ∣ collatzT^[j] (collatzT n) := fun j hjl => by
        have := hj (j + 1) (by omega)
        rwa [Function.iterate_succ_apply] at this
      obtain ⟨r, o, hno, hoe⟩ := (ih (collatzT n) hj' hw).2 hi
      have h3Tn : 3 ∣ collatzT n := by
        have := hj 1 (by omega)
        simpa using this
      have hev : n % 2 = 0 := by
        by_contra h
        rw [collatzT_of_odd (by omega)] at h3Tn
        omega
      refine ⟨r + 1, o, ?_, hoe⟩
      rw [collatzT_of_even hev] at hno
      have e2 : 2 ^ (r + 1) * o = 2 * (2 ^ r * o) := by ring
      omega

open Classical in
/-- The first non-multiple of three on the orbit of `n`. -/
noncomputable def wmap (n : ℕ) : ℕ :=
  if h : ∃ i, ¬ 3 ∣ collatzT^[i] n then collatzT^[Nat.find h] n else 0

theorem wmap_spec {n b k : ℕ} (hb : b % 3 = 2) (hk : collatzT^[k] n = b) :
    ∃ i, i ≤ k ∧ wmap n = collatzT^[i] n ∧ ¬ 3 ∣ wmap n ∧ (∀ j < i, 3 ∣ collatzT^[j] n) := by
  classical
  have hex : ∃ i, ¬ 3 ∣ collatzT^[i] n := ⟨k, by rw [hk]; omega⟩
  have hw : wmap n = collatzT^[Nat.find hex] n := by unfold wmap; simp [hex]
  refine ⟨Nat.find hex, Nat.find_min' hex (by rw [hk]; omega), hw, ?_, fun j hj => ?_⟩
  · rw [hw]; exact Nat.find_spec hex
  · have := Nat.find_min hex hj
    omega

/-- The fibre of `wmap` over `w` inside a box. -/
theorem wmap_fiber {b Xn w : ℕ} (hb : b % 3 = 2) (P : Finset ℕ)
    (hP : ∀ n ∈ P, 1 ≤ n ∧ n ≤ Xn ∧ ∃ k, collatzT^[k] n = b ∧ ∀ j ≤ k, collatzT^[j] n ≤ Xn) :
    (P.filter fun n => wmap n = w).card ≤ Nat.log 2 Xn + 2 := by
  classical
  have hsub : P.filter (fun n => wmap n = w) ⊆
      insert w ((Finset.range (Nat.log 2 Xn + 1)).image fun r => 2 ^ r * ((2 * w - 1) / 3)) := by
    intro n hn
    obtain ⟨hnP, hnw⟩ := Finset.mem_filter.mp hn
    obtain ⟨hn1, hnX, k, hk, _⟩ := hP n hnP
    obtain ⟨i, hik, hwi, hw3, hj⟩ := wmap_spec hb hk
    have hr := ray_to_fertile i n hj (by rw [← hwi]; exact hw3)
    rw [Finset.mem_insert]
    rcases Nat.eq_zero_or_pos i with hi | hi
    · left
      have := hr.1 hi
      rw [hi] at this hwi
      simp only [Function.iterate_zero, id] at this hwi
      omega
    · right
      obtain ⟨r, o, hno, hoe⟩ := hr.2 hi
      rw [← hwi, hnw] at hoe
      have ho : o = (2 * w - 1) / 3 := by omega
      refine Finset.mem_image.mpr ⟨r, Finset.mem_range.mpr ?_, by rw [← ho, hno]⟩
      have ho1 : 1 ≤ o := by
        rcases Nat.eq_zero_or_pos o with h0 | h0
        · rw [h0] at hno; omega
        · exact h0
      have : 2 ^ r ≤ Xn := by
        calc 2 ^ r = 2 ^ r * 1 := by ring
          _ ≤ 2 ^ r * o := Nat.mul_le_mul_left _ ho1
          _ = n := hno.symm
          _ ≤ Xn := hnX
      have := Nat.le_log_of_pow_le (by norm_num) this
      omega
  calc _ ≤ _ := Finset.card_le_card hsub
    _ ≤ _ := Finset.card_insert_le _ _
    _ ≤ (Finset.range (Nat.log 2 Xn + 1)).card + 1 := by
        have := Finset.card_image_le (s := Finset.range (Nat.log 2 Xn + 1))
          (f := fun r => 2 ^ r * ((2 * w - 1) / 3))
        omega
    _ = Nat.log 2 Xn + 2 := by simp

/-! ## Leaf counting -/

theorem reach_odd (n : ℕ) : ∀ w v : ℕ, Reach n w v → 1 ≤ n → v % 2 = 1 ∧ ¬ 3 ∣ v := by
  induction n with
  | zero => intro w v _ h; omega
  | succ n ih =>
    intro w v h _
    obtain ⟨s, u, hs1, hs2, he, hf, hr⟩ := h
    rcases Nat.eq_zero_or_pos n with hn | hn
    · subst hn
      have hv : u = v := hr
      subst hv
      refine ⟨?_, hf⟩
      have h2s : 2 ^ s = 2 * 2 ^ (s - 1) := by
        rw [← pow_succ']; congr 1; omega
      have : 3 * u + 1 = 2 * (2 ^ (s - 1) * w) := by rw [he, h2s]; ring
      omega
    · exact ih u v hr hn

theorem count_leaves {b Xn : ℕ} (hb : b % 3 = 2) (P : Finset ℕ)
    (hP : ∀ n ∈ P, 1 ≤ n ∧ n ≤ Xn ∧ ∃ k, collatzT^[k] n = b ∧ ∀ j ≤ k, collatzT^[j] n ≤ Xn) :
    ∃ V : Finset ℕ, P.card ≤ 9330 * (Nat.log 2 Xn + 2) * V.card ∧
      ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧
        ∃ k, collatzT^[k] v = b ∧ ∀ j ≤ k, collatzT^[j] v ≤ 2 ^ 35 * Xn := by
  classical
  set W := P.image wmap with hW
  have hWp : ∀ w ∈ W, ¬ 3 ∣ w ∧ ∃ k, collatzT^[k] w = b ∧ ∀ j ≤ k, collatzT^[j] w ≤ Xn := by
    intro w hw
    obtain ⟨n, hnP, rfl⟩ := Finset.mem_image.mp hw
    obtain ⟨hn1, hnX, k, hk, hbd⟩ := hP n hnP
    obtain ⟨i, hik, hwi, hw3, _⟩ := wmap_spec hb hk
    refine ⟨hw3, k - i, ?_, fun j hj => ?_⟩
    · rw [hwi, ← Function.iterate_add_apply, Nat.sub_add_cancel hik]; exact hk
    · rw [hwi, ← Function.iterate_add_apply]; exact hbd _ (by omega)
  have hc1 : P.card ≤ (Nat.log 2 Xn + 2) * W.card :=
    Finset.card_le_mul_card_image P _ (fun w _ => wmap_fiber hb P hP)
  have H : ∀ w : ℕ, ∃ n v : ℕ, ¬ 3 ∣ w → (1 ≤ n ∧ n ≤ 5 ∧ Reach n w v ∧ Good v) := by
    intro w
    by_cases hw : 3 ∣ w
    · exact ⟨0, 0, fun h => absurd hw h⟩
    · obtain ⟨n, v, h⟩ := exists_good_chain hw
      exact ⟨n, v, fun _ => h⟩
  choose nn g hg using H
  have hc2 : W.card ≤ 9330 * (W.image g).card := by
    refine Finset.card_le_mul_card_image W 9330 (fun v _ => ?_)
    obtain ⟨F, hF, hFm⟩ := reach_fiber_all v
    calc _ ≤ F.card := by
          refine Finset.card_le_card (fun w hw => ?_)
          obtain ⟨hwW, hgw⟩ := Finset.mem_filter.mp hw
          have h := hg w (hWp w hwW).1
          exact hFm (nn w) w h.1 h.2.1 (by rw [← hgw]; exact h.2.2.1)
      _ ≤ 9330 := hF
  refine ⟨W.image g, ?_, ?_⟩
  · calc P.card ≤ (Nat.log 2 Xn + 2) * W.card := hc1
      _ ≤ (Nat.log 2 Xn + 2) * (9330 * (W.image g).card) := Nat.mul_le_mul_left _ hc2
      _ = 9330 * (Nat.log 2 Xn + 2) * (W.image g).card := by ring
  · intro v hv
    obtain ⟨w, hwW, rfl⟩ := Finset.mem_image.mp hv
    obtain ⟨hw3, kw, hkw, hbw⟩ := hWp w hwW
    have h := hg w hw3
    obtain ⟨hodd, hf⟩ := reach_odd (nn w) w (g w) h.2.2.1 h.1
    refine ⟨hodd, hf, h.2.2.2, ?_⟩
    obtain ⟨k1, hk1, hb1⟩ := reach_path (nn w) w (g w) h.2.2.1
    have hpow : 128 ^ (nn w) ≤ 2 ^ 35 := by
      calc 128 ^ (nn w) ≤ 128 ^ 5 := Nat.pow_le_pow_right (by norm_num) h.2.1
        _ = 2 ^ 35 := by norm_num
    have hwX : w ≤ Xn := by simpa using hbw 0 (Nat.zero_le _)
    refine ⟨kw + k1, ?_, fun j hj => ?_⟩
    · rw [Function.iterate_add_apply, hk1]; exact hkw
    · by_cases hjk : j ≤ k1
      · calc collatzT^[j] (g w) ≤ 128 ^ (nn w) * w := hb1 j hjk
          _ ≤ 2 ^ 35 * Xn := Nat.mul_le_mul hpow hwX
      · have : j = (j - k1) + k1 := by omega
        rw [this, Function.iterate_add_apply, hk1]
        calc collatzT^[j - k1] w ≤ Xn := hbw _ (by omega)
          _ ≤ 2 ^ 35 * Xn := Nat.le_mul_of_pos_left _ (by positivity)

/-! ## First exits and the energy -/

/-! ## First exits and the energy -/

theorem exists_firstExit {H n : ℕ} (h : ∃ k, H ≤ collatzT^[k] n) : ∃ a, FirstExit H n a := by
  classical
  let k0 := Nat.find h
  have hk0 : H ≤ collatzT^[k0] n := Nat.find_spec h
  exact ⟨collatzT^[k0] n, k0, rfl, hk0, fun j hj => by
    have := Nat.find_min h hj
    omega⟩

theorem fe_prefix {H n b a p : ℕ} (h : collatzT^[p] n = b) (hp : ∀ j ≤ p, collatzT^[j] n < H)
    (hb : FirstExit H b a) : FirstExit H n a := by
  obtain ⟨k, hk, ha, hj⟩ := hb
  refine ⟨k + p, by rw [Function.iterate_add_apply, h]; exact hk, ha, fun j hjl => ?_⟩
  by_cases hjp : j ≤ p
  · exact hp j hjp
  · have : j = (j - p) + p := by omega
    rw [this, Function.iterate_add_apply, h]
    exact hj _ (by omega)

theorem support_finite (H : ℕ) :
    (Function.support fun a : ℕ => (transport H (selected H) a) ^ 2).Finite := by
  refine (Finset.range (4 * H)).finite_toSet.subset (fun a ha => ?_)
  rw [Function.mem_support] at ha
  rw [Finset.mem_coe, Finset.mem_range]
  by_contra hlt
  apply ha
  have : transport H (selected H) a = 0 := by
    unfold transport
    refine Finset.sum_eq_zero fun x hx => ?_
    have hn : ¬ FirstExit (2 * H) x a := fun hfe => by
      have := (fe_mem hfe (Finset.mem_Ico.mp hx).2).2
      omega
    simp [hn]
  rw [this]; norm_num

theorem U_ge {H b a1 a2 : ℕ} (hb : b < H) (h1 : FirstExit H b a1) (h2 : FirstExit (2 * H) b a2) :
    (selected H a1) ^ 2 ≤ U H := by
  classical
  have ha1 := fe_mem h1 hb
  obtain ⟨x, hx1, hx2⟩ := fe_two.mp h2
  have hxa : x = a1 := fe_unique hx1 h1
  subst hxa
  have hle : selected H x ≤ transport H (selected H) a2 := by
    unfold transport
    have := Finset.single_le_sum (f := fun y => if FirstExit (2 * H) y a2 then selected H y else 0)
      (fun _ _ => Nat.zero_le _) (Finset.mem_Ico.mpr ⟨ha1.1, ha1.2⟩ : x ∈ Finset.Ico H (2 * H))
    simpa [hx2] using this
  calc selected H x ^ 2 ≤ (transport H (selected H) a2) ^ 2 := Nat.pow_le_pow_left hle 2
    _ ≤ U H := single_le_finsum (f := fun a : ℕ => (transport H (selected H) a) ^ 2) a2
        (support_finite H) (fun _ => Nat.zero_le _)

/-! ## Leaves of the two heights -/

theorem odd_mul_pow_inj_aux {v v' e e' : ℕ} (hv : v % 2 = 1) (h : v * 2 ^ e = v' * 2 ^ e')
    (hle : e ≤ e') : v = v' := by
  have h2 : v * 2 ^ e = (v' * 2 ^ (e' - e)) * 2 ^ e := by
    rw [h, mul_assoc, ← pow_add, Nat.sub_add_cancel hle]
  have h3 : v = v' * 2 ^ (e' - e) := Nat.eq_of_mul_eq_mul_right (by positivity) h2
  rcases Nat.eq_zero_or_pos (e' - e) with h0 | h0
  · rw [h0] at h3; simpa using h3
  · exfalso
    have : 2 ∣ 2 ^ (e' - e) := dvd_pow_self 2 (by omega)
    have : 2 ∣ v := by rw [h3]; exact Dvd.dvd.mul_left this _
    omega

theorem odd_mul_pow_inj {v v' e e' : ℕ} (hv : v % 2 = 1) (hv' : v' % 2 = 1)
    (h : v * 2 ^ e = v' * 2 ^ e') : v = v' := by
  rcases le_total e e' with hle | hle
  · exact odd_mul_pow_inj_aux hv h hle
  · exact (odd_mul_pow_inj_aux hv' h.symm hle).symm

/-- The top `m = v 2^e` of a good `v` below `2^k` lies in `(3 A / 4, A)`. -/
theorem leaf_facts {k v e : ℕ} (hv3 : ¬ 3 ∣ v) (hgood : Good v) (hvA : v < 2 ^ k)
    (he : e = k - 1 - Nat.log 2 v) :
    v * 2 ^ e < 2 ^ k ∧ 3 * 2 ^ k + 1 ≤ 4 * (v * 2 ^ e) ∧ ¬ 3 ∣ v * 2 ^ e := by
  have hgood' : 3 * 2 ^ Nat.log 2 v ≤ 2 * v := hgood
  have h2 : v < 2 ^ (Nat.log 2 v + 1) := Nat.lt_pow_succ_log_self (by norm_num) v
  have hv0 : v ≠ 0 := by rintro rfl; simp at hv3
  have htk : Nat.log 2 v < k := by
    by_contra hge
    have : 2 ^ k ≤ 2 ^ Nat.log 2 v := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hek : Nat.log 2 v + 1 + e = k := by omega
  have hpe : 2 ^ (Nat.log 2 v + 1) * 2 ^ e = 2 ^ k := by rw [← pow_add, hek]
  have hpe' : 2 ^ Nat.log 2 v * 2 ^ e * 2 = 2 ^ k := by
    rw [← hpe, pow_succ]; ring
  have hnd : ¬ 3 ∣ v * 2 ^ e := by
    intro hd
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hd with h | h
    · exact hv3 h
    · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
      omega
  refine ⟨?_, ?_, hnd⟩
  · calc v * 2 ^ e < 2 ^ (Nat.log 2 v + 1) * 2 ^ e := Nat.mul_lt_mul_of_pos_right h2 (by positivity)
      _ = 2 ^ k := hpe
  · have h1 : 3 * (2 ^ Nat.log 2 v * 2 ^ e) ≤ 2 * v * 2 ^ e := by
      rw [← mul_assoc]; exact Nat.mul_le_mul_right _ hgood'
    have h3 : 3 * 2 ^ k ≤ 4 * (v * 2 ^ e) := by
      rw [← hpe']; nlinarith
    have h4 : 3 * 2 ^ k ≠ 4 * (v * 2 ^ e) := by
      intro heq
      apply hnd
      omega
    omega

theorem exit_lift {H e v b a kv : ℕ} (hv : ∀ j ≤ kv, collatzT^[j] v < H)
    (hkv : collatzT^[kv] v = b) (hm : 2 ^ e * v < H) (hb : FirstExit H b a) :
    FirstExit H (2 ^ e * v) a := by
  refine fe_prefix (p := kv + e) ?_ ?_ hb
  · rw [Function.iterate_add_apply, L5400.iterate_T_two_pow_mul, hkv]
  · intro j hj
    by_cases hje : j ≤ e
    · rw [halve_iter v hje]
      calc 2 ^ (e - j) * v ≤ 2 ^ e * v :=
            Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) (Nat.sub_le _ _))
        _ < H := hm
    · have : j = (j - e) + e := by omega
      rw [this, Function.iterate_add_apply, L5400.iterate_T_two_pow_mul]
      exact hv _ (by omega)

theorem lower_nat {k b : ℕ} (hb : b % 3 = 2) (V : Finset ℕ)
    (hV : ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧
      ∃ kv, collatzT^[kv] v = b ∧ ∀ j ≤ kv, collatzT^[j] v < 2 ^ k)
    (hreach : ∃ kk, 4 * 2 ^ k ≤ collatzT^[kk] b) :
    V.card ^ 2 ≤ 2 * (U (2 ^ k) + U (2 * 2 ^ k)) := by
  classical
  rcases V.eq_empty_or_nonempty with rfl | ⟨v0, hv0⟩
  · simp
  set A := 2 ^ k with hA
  have hbA : b < A := by
    obtain ⟨_, _, _, kv, hkv, hbd⟩ := hV v0 hv0
    rw [← hkv]; exact hbd kv le_rfl
  obtain ⟨a4, h4⟩ := exists_firstExit (H := 2 * (2 * A)) (n := b) (by
    obtain ⟨kk, hkk⟩ := hreach; exact ⟨kk, by omega⟩)
  obtain ⟨a2, h2a, h2b⟩ := fe_two.mp h4
  obtain ⟨a1, h1a, h1b⟩ := fe_two.mp h2a
  have hU1 := U_ge hbA h1a h2a
  have hU2 := U_ge (by omega : b < 2 * A) h2a h4
  -- the leaves
  set mm : ℕ → ℕ := fun v => v * 2 ^ (k - 1 - Nat.log 2 v) with hmm
  have hleaf : ∀ v ∈ V, mm v < A ∧ 3 * A + 1 ≤ 4 * mm v ∧ ¬ 3 ∣ mm v ∧
      FirstExit A (mm v) a1 ∧ FirstExit (2 * A) (2 * mm v) a2 := by
    intro v hv
    obtain ⟨hodd, hv3, hgood, kv, hkv, hbd⟩ := hV v hv
    have hvA : v < 2 ^ k := by rw [← hkv] at hbA; calc v = collatzT^[0] v := rfl
      _ < 2 ^ k := hbd 0 (Nat.zero_le _)
    obtain ⟨l1, l2, l3⟩ := leaf_facts (e := k - 1 - Nat.log 2 v) hv3 hgood hvA rfl
    refine ⟨l1, l2, l3, ?_, ?_⟩
    · have := exit_lift (H := A) (e := k - 1 - Nat.log 2 v) (v := v) hbd hkv
        (by rw [mul_comm]; exact l1) h1a
      simpa only [hmm, mul_comm] using this
    · have := exit_lift (H := 2 * A) (e := k - 1 - Nat.log 2 v + 1) (v := v)
        (fun j hj => by have := hbd j hj; omega) hkv
        (by rw [pow_succ]; nlinarith [l1]) h2a
      have e2 : 2 ^ (k - 1 - Nat.log 2 v + 1) * v = 2 * mm v := by
        simp only [hmm]; rw [pow_succ]; ring
      rwa [e2] at this
  have hinj : ∀ v ∈ V, ∀ v' ∈ V, mm v = mm v' → v = v' := by
    intro v hv v' hv' h
    exact odd_mul_pow_inj (hV v hv).1 (hV v' hv').1 h
  have hsplit := Finset.card_filter_add_card_filter_not (s := V) (fun v => mm v % 3 = 1)
  have hx : (V.filter fun v => mm v % 3 = 1).card ≤ selected A a1 := by
    unfold selected
    refine Finset.card_le_card_of_injOn mm (fun v hv => ?_) (fun v hv v' hv' h => ?_)
    · obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
      obtain ⟨l1, l2, l3, l4, l5⟩ := hleaf v hvV
      refine Finset.mem_coe.mpr (Finset.mem_filter.mpr ⟨?_, l4⟩)
      unfold selectedSet
      exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr l1, l2, hv1⟩
    · exact hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 h
  have hy : (V.filter fun v => ¬ mm v % 3 = 1).card ≤ selected (2 * A) a2 := by
    unfold selected
    refine Finset.card_le_card_of_injOn (fun v => 2 * mm v) (fun v hv => ?_) (fun v hv v' hv' h => ?_)
    · obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
      obtain ⟨l1, l2, l3, l4, l5⟩ := hleaf v hvV
      refine Finset.mem_coe.mpr (Finset.mem_filter.mpr ⟨?_, l5⟩)
      unfold selectedSet
      beta_reduce
      refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), by omega, by omega⟩
    · have h' : mm v = mm v' := by simpa using h
      exact hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 h'
  set x := selected A a1
  set y := selected (2 * A) a2
  have hN : V.card ≤ x + y := by omega
  calc V.card ^ 2 ≤ (x + y) ^ 2 := Nat.pow_le_pow_left hN 2
    _ ≤ 2 * (x ^ 2 + y ^ 2) := by nlinarith [sq_nonneg ((x : ℤ) - y)]
    _ ≤ 2 * (U A + U (2 * A)) := by omega

/-! ## The selected-leaf floor -/

theorem floor_logb_two {X : ℝ} (hX : 1 ≤ X) : ⌊Real.logb 2 X⌋ = (Nat.log 2 ⌊X⌋₊ : ℤ) := by
  have := Real.floor_logb_natCast (b := 2) (r := X) (by linarith)
  rw [Nat.cast_ofNat] at this
  rw [this, Int.log_of_one_le_right 2 hX]

theorem part1 : ∀ A : ℕ, IsDyadic A → ∀ b : ℕ, b % 3 = 2 →
    64 * (b : ℝ) ≤ ((A : ℝ) - 1) / 2 ^ 40 →
    (∃ k : ℕ, 4 * A ≤ collatzT^[k] b) →
      ((236623599 / 222935164968095780060 : ℝ) ^ 2 /
          (2 * (9330 : ℝ) ^ 2 * (2 + (⌊Real.logb 2 (((A : ℝ) - 1) / 2 ^ 40)⌋ : ℝ)) ^ 2)) *
        ((((A : ℝ) - 1) / 2 ^ 40) / b) ^ ((41 : ℝ) / 32) ≤ (U A : ℝ) + (U (2 * A) : ℝ) := by
  intro A ⟨k, hk2, hAk⟩ b hb hX hreach
  set X : ℝ := ((A : ℝ) - 1) / 2 ^ 40 with hXdef
  have hb0 : (0 : ℝ) < b := by
    have : 1 ≤ b := by omega
    exact_mod_cast this
  have hb1 : (1 : ℝ) ≤ b := by
    have : 1 ≤ b := by omega
    exact_mod_cast this
  have hX128 : (1 : ℝ) ≤ X := by linarith
  have hX0 : 0 ≤ X := by linarith
  set Xn := ⌊X⌋₊ with hXn
  have hXnX : (Xn : ℝ) ≤ X := Nat.floor_le hX0
  have hXnA : 2 ^ 40 * Xn + 1 ≤ A := by
    have h1 : (2 : ℝ) ^ 40 * Xn ≤ (A : ℝ) - 1 := by
      have : (2 : ℝ) ^ 40 * X = (A : ℝ) - 1 := by rw [hXdef]; field_simp
      nlinarith
    have h2 : ((2 ^ 40 * Xn + 1 : ℕ) : ℝ) ≤ A := by push_cast; linarith
    exact_mod_cast h2
  -- the boxed starts
  have hfin := L5400.boxedStarts_finite b X
  set Pf := hfin.toFinset with hPf
  have hPcard : (L5400.K b X : ℝ) = Pf.card := by
    unfold L5400.K
    rw [Set.ncard_eq_toFinset_card _ hfin]
  have hP : ∀ n ∈ Pf, 1 ≤ n ∧ n ≤ Xn ∧
      ∃ k, collatzT^[k] n = b ∧ ∀ j ≤ k, collatzT^[j] n ≤ Xn := by
    intro n hn
    obtain ⟨h1, h2, kk, hkk, hj⟩ := (Set.Finite.mem_toFinset hfin).mp hn
    refine ⟨h1, Nat.le_floor h2, kk, hkk, fun j hjk => Nat.le_floor (hj j hjk)⟩
  obtain ⟨V, hVc, hV⟩ := count_leaves hb Pf hP
  have hbound : 2 ^ 35 * Xn < 2 ^ k := by rw [← hAk]; omega
  have hV' : ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧
      ∃ kv, collatzT^[kv] v = b ∧ ∀ j ≤ kv, collatzT^[j] v < 2 ^ k := by
    intro v hv
    obtain ⟨h1, h2, h3, kv, hkv, hbd⟩ := hV v hv
    exact ⟨h1, h2, h3, kv, hkv, fun j hj => lt_of_le_of_lt (hbd j hj) hbound⟩
  have hlow := lower_nat (k := k) hb V hV' (by rw [← hAk]; exact hreach)
  -- the floor of L5400
  rw [← hAk] at hlow
  have hfloor := L5400.claim.1 b hb X hX
  rw [hPcard] at hfloor
  have hlog : (⌊Real.logb 2 X⌋ : ℝ) = (Nat.log 2 Xn : ℝ) := by
    rw [floor_logb_two hX128]; simp [hXn]
  rw [hlog]
  set c : ℝ := 236623599 / 222935164968095780060 with hc
  have hc0 : 0 < c := by rw [hc]; norm_num
  set y : ℝ := (X / b) ^ ((41 : ℝ) / 64) with hy
  have hy0 : 0 ≤ y := by rw [hy]; positivity
  have hy2 : (X / b) ^ ((41 : ℝ) / 32) = y ^ 2 := by
    have : (41 : ℝ) / 32 = (41 / 64) * 2 := by norm_num
    rw [this, Real.rpow_mul (by positivity), Real.rpow_two]
  rw [hy2]
  have h1 : c * y ≤ 9330 * ((Nat.log 2 Xn : ℝ) + 2) * V.card := by
    have : (Pf.card : ℝ) ≤ 9330 * ((Nat.log 2 Xn : ℝ) + 2) * V.card := by exact_mod_cast hVc
    linarith
  have h2 : ((V.card : ℝ)) ^ 2 ≤ 2 * ((U A : ℝ) + (U (2 * A) : ℝ)) := by exact_mod_cast hlow
  have hL : (0 : ℝ) < 2 + (Nat.log 2 Xn : ℝ) := by positivity
  have h3 : (c * y) ^ 2 ≤ (9330 * ((Nat.log 2 Xn : ℝ) + 2) * V.card) ^ 2 :=
    pow_le_pow_left₀ (by positivity) h1 2
  rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
  have h4 : (9330 * ((Nat.log 2 Xn : ℝ) + 2) * V.card) ^ 2 =
      9330 ^ 2 * ((Nat.log 2 Xn : ℝ) + 2) ^ 2 * (V.card : ℝ) ^ 2 := by ring
  nlinarith [h2, h3, h4, mul_pos (by positivity : (0 : ℝ) < 9330 ^ 2) (pow_pos hL 2)]

/-! ## Growth and the lower bound at powers of two -/

theorem growth (Q : ℝ) :
    ∃ k1 : ℕ, ∀ k : ℕ, k1 ≤ k → Q * ((k : ℝ) + 2) ^ 2 < (2 : ℝ) ^ ((k : ℝ) / 1344) := by
  set r : ℝ := (2 : ℝ) ^ ((1 : ℝ) / 1344) with hr
  have hr1 : 1 < r := Real.one_lt_rpow (by norm_num) (by norm_num)
  have hrk : ∀ k : ℕ, (2 : ℝ) ^ ((k : ℝ) / 1344) = r ^ k := by
    intro k
    rw [hr, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    congr 1; ring
  have ht := tendsto_pow_const_div_const_pow_of_one_lt 2 hr1
  have hε : (0 : ℝ) < 1 / (9 * (|Q| + 1)) := by positivity
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.mp (ht.eventually (Iio_mem_nhds hε))
  refine ⟨max N 1, fun k hk => ?_⟩
  have hkN := hN k (le_trans (le_max_left _ _) hk)
  have hk1 : (1 : ℝ) ≤ k := by exact_mod_cast le_trans (le_max_right _ _) hk
  have hrpos : 0 < r ^ k := by positivity
  rw [hrk k]
  have h1 : (k : ℝ) ^ 2 < 1 / (9 * (|Q| + 1)) * r ^ k := by
    have := (div_lt_iff₀ hrpos).mp hkN
    exact this
  have h2 : ((k : ℝ) + 2) ^ 2 ≤ 9 * (k : ℝ) ^ 2 := by nlinarith
  have hQ : Q ≤ |Q| := le_abs_self Q
  have h3 : Q * ((k : ℝ) + 2) ^ 2 ≤ |Q| * (9 * (k : ℝ) ^ 2) := by
    have h0 : 0 ≤ ((k : ℝ) + 2) ^ 2 := by positivity
    calc Q * ((k : ℝ) + 2) ^ 2 ≤ |Q| * ((k : ℝ) + 2) ^ 2 := mul_le_mul_of_nonneg_right hQ h0
      _ ≤ |Q| * (9 * (k : ℝ) ^ 2) := mul_le_mul_of_nonneg_left h2 (abs_nonneg Q)
  have h4 : |Q| * (9 * (k : ℝ) ^ 2) < r ^ k := by
    have hQ0 := abs_nonneg Q
    calc |Q| * (9 * (k : ℝ) ^ 2) ≤ |Q| * (9 * (1 / (9 * (|Q| + 1)) * r ^ k)) := by
          apply mul_le_mul_of_nonneg_left _ hQ0
          nlinarith
      _ = |Q| / (|Q| + 1) * r ^ k := by field_simp
      _ < r ^ k := by
          have : |Q| / (|Q| + 1) < 1 := by rw [div_lt_one (by positivity)]; linarith
          nlinarith
  linarith

theorem lw_lower {k b : ℕ} (hk : 2 ≤ k) (hb1 : 1 ≤ b) (hb42 : (b : ℝ) ^ 42 ≤ 2 ^ 42 * 2 ^ k)
    (hX : 64 * (b : ℝ) ≤ ((2 : ℝ) ^ k - 1) / 2 ^ 40) :
    ((236623599 / 222935164968095780060 : ℝ) ^ 2 / (2 * (9330 : ℝ) ^ 2) *
        (2 : ℝ) ^ (-(1722 / 32 : ℝ))) * (2 : ℝ) ^ ((k : ℝ) / 1344) * (2 : ℝ) ^ ((5 : ℝ) / 4 * k) /
        ((k : ℝ) + 2) ^ 2 ≤
      ((236623599 / 222935164968095780060 : ℝ) ^ 2 /
          (2 * (9330 : ℝ) ^ 2 *
            (2 + (⌊Real.logb 2 (((2 : ℝ) ^ k - 1) / 2 ^ 40)⌋ : ℝ)) ^ 2)) *
        ((((2 : ℝ) ^ k - 1) / 2 ^ 40) / b) ^ ((41 : ℝ) / 32) := by
  set X : ℝ := ((2 : ℝ) ^ k - 1) / 2 ^ 40 with hXdef
  have hb1' : (1 : ℝ) ≤ b := by exact_mod_cast hb1
  have hb0 : (0 : ℝ) < b := by linarith
  have h2k : (4 : ℝ) ≤ 2 ^ k := by
    calc (4 : ℝ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ k := pow_le_pow_right₀ (by norm_num) hk
  have hX1 : (1 : ℝ) ≤ X := by linarith
  have hX0 : (0 : ℝ) < X := by linarith
  set a : ℝ := (2 : ℝ) ^ ((k : ℝ) / 42) with ha
  have hapos : 0 < a := by positivity
  have ha42 : a ^ 42 = 2 ^ k := by
    rw [ha, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← Real.rpow_natCast (2 : ℝ) k]
    congr 1
    push_cast; ring
  have ha41 : a ^ 41 = (2 : ℝ) ^ ((41 : ℝ) / 42 * k) := by
    rw [ha, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    congr 1
    push_cast; ring
  have hba : (b : ℝ) ≤ 2 * a := by
    refine le_of_pow_le_pow_left₀ (n := 42) (by norm_num) (by positivity) ?_
    rw [mul_pow, ha42]; exact hb42
  have hXa : a ^ 42 / 2 ^ 41 ≤ X := by
    rw [ha42, hXdef, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [pow_pos (by norm_num : (0 : ℝ) < 2) 40]
  have hT0 : a ^ 41 / 2 ^ 42 ≤ X / b := by
    rw [le_div_iff₀ hb0]
    calc a ^ 41 / 2 ^ 42 * b ≤ a ^ 41 / 2 ^ 42 * (2 * a) :=
          mul_le_mul_of_nonneg_left hba (by positivity)
      _ = a ^ 42 / 2 ^ 41 := by ring
      _ ≤ X := hXa
  have hT0e : a ^ 41 / 2 ^ 42 = (2 : ℝ) ^ ((41 : ℝ) / 42 * k - 42) := by
    rw [Real.rpow_sub (by norm_num), ha41]
    congr 1
    rw [show (42 : ℝ) = ((42 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
  have hpow : (a ^ 41 / 2 ^ 42) ^ ((41 : ℝ) / 32) ≤ (X / b) ^ ((41 : ℝ) / 32) :=
    Real.rpow_le_rpow (by positivity) hT0 (by norm_num)
  have hexp : (a ^ 41 / 2 ^ 42) ^ ((41 : ℝ) / 32) =
      (2 : ℝ) ^ ((k : ℝ) / 1344) * (2 : ℝ) ^ ((5 : ℝ) / 4 * k) * (2 : ℝ) ^ (-(1722 / 32 : ℝ)) := by
    rw [hT0e, ← Real.rpow_mul (by norm_num), ← Real.rpow_add (by norm_num),
      ← Real.rpow_add (by norm_num)]
    congr 1
    ring
  -- the logarithmic factor
  have hlog0 : (0 : ℝ) ≤ ⌊Real.logb 2 X⌋ := by
    have : 0 ≤ ⌊Real.logb 2 X⌋ := Int.floor_nonneg.mpr (Real.logb_nonneg (by norm_num) hX1)
    exact_mod_cast this
  have hlogk : (⌊Real.logb 2 X⌋ : ℝ) ≤ k := by
    have h1 : Real.logb 2 X ≤ k := by
      rw [Real.logb_le_iff_le_rpow (by norm_num) hX0, Real.rpow_natCast]
      have : X ≤ 2 ^ k := by
        rw [hXdef]
        have : (0 : ℝ) < 2 ^ 40 := by positivity
        rw [div_le_iff₀ this]
        nlinarith [pow_pos (by norm_num : (0 : ℝ) < 2) 40, pow_pos (by norm_num : (0 : ℝ) < 2) k]
      exact this
    exact le_trans (Int.floor_le _) h1
  set Lr : ℝ := 2 + (⌊Real.logb 2 X⌋ : ℝ) with hLr
  have hLr0 : 0 < Lr := by rw [hLr]; linarith
  have hLrk : Lr ≤ k + 2 := by rw [hLr]; linarith
  set c : ℝ := 236623599 / 222935164968095780060 with hc
  have hc0 : 0 < c := by rw [hc]; norm_num
  have hrhs : (0 : ℝ) ≤ (X / b) ^ ((41 : ℝ) / 32) := by positivity
  calc _ = c ^ 2 / (2 * 9330 ^ 2 * ((k : ℝ) + 2) ^ 2) *
          ((2 : ℝ) ^ ((k : ℝ) / 1344) * (2 : ℝ) ^ ((5 : ℝ) / 4 * k) * (2 : ℝ) ^ (-(1722 / 32 : ℝ))) := by
        field_simp
    _ ≤ c ^ 2 / (2 * 9330 ^ 2 * ((k : ℝ) + 2) ^ 2) * (X / b) ^ ((41 : ℝ) / 32) := by
        rw [← hexp]
        exact mul_le_mul_of_nonneg_left hpow (by positivity)
    _ ≤ c ^ 2 / (2 * 9330 ^ 2 * Lr ^ 2) * (X / b) ^ ((41 : ℝ) / 32) := by
        refine mul_le_mul_of_nonneg_right ?_ hrhs
        apply div_le_div_of_nonneg_left (by positivity) (by positivity)
        have : Lr ^ 2 ≤ ((k : ℝ) + 2) ^ 2 := pow_le_pow_left₀ hLr0.le hLrk 2
        nlinarith

/-! ## Eventual bound forbids reaching 4A -/

theorem no_reach {D : ℝ} {A0 : ℕ}
    (hU : ∀ A : ℕ, IsDyadic A → A0 ≤ A → (U A : ℝ) ≤ D * (A : ℝ) ^ ((5 : ℝ) / 4)) :
    ∃ k1 : ℕ, ∀ k : ℕ, k1 ≤ k → ∀ b : ℕ, b % 3 = 2 → (b : ℝ) ^ 42 ≤ 2 ^ 42 * 2 ^ k →
      64 * (b : ℝ) ≤ ((2 : ℝ) ^ k - 1) / 2 ^ 40 → ¬ ∃ j : ℕ, 4 * 2 ^ k ≤ collatzT^[j] b := by
  set c : ℝ := 236623599 / 222935164968095780060 with hc
  set K0 : ℝ := c ^ 2 / (2 * (9330 : ℝ) ^ 2) * (2 : ℝ) ^ (-(1722 / 32 : ℝ)) with hK0
  have hK0pos : 0 < K0 := by rw [hK0, hc]; positivity
  set D' : ℝ := 5 * |D| + 1 with hD'
  have hD'pos : 0 < D' := by rw [hD']; positivity
  obtain ⟨k1g, hk1g⟩ := growth (D' / K0)
  refine ⟨max (max k1g A0) 2, fun k hk b hb hb42 hX ⟨j, hj⟩ => ?_⟩
  have hk1 : k1g ≤ k := le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) hk
  have hkA0 : A0 ≤ k := le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) hk
  have hk2 : 2 ≤ k := le_trans (le_max_right _ _) hk
  have hb1 : 1 ≤ b := by omega
  have hA0 : A0 ≤ 2 ^ k := le_trans hkA0 (Nat.lt_two_pow_self).le
  have hp1 := part1 (2 ^ k) ⟨k, hk2, rfl⟩ b hb (by push_cast; exact hX) ⟨j, hj⟩
  have hlw := lw_lower hk2 hb1 hb42 hX
  have hU1 := hU (2 ^ k) ⟨k, hk2, rfl⟩ hA0
  have hU2 := hU (2 * 2 ^ k) ⟨k + 1, by omega, by ring⟩
    (le_trans hA0 (by omega))
  set P : ℝ := (2 : ℝ) ^ ((5 : ℝ) / 4 * k) with hP
  have hPpos : 0 < P := by positivity
  have hAP : (((2 ^ k : ℕ) : ℝ)) ^ ((5 : ℝ) / 4) = P := by
    rw [hP]; push_cast
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    congr 1; ring
  have h2P : (((2 * 2 ^ k : ℕ) : ℝ)) ^ ((5 : ℝ) / 4) ≤ 4 * P := by
    have : (((2 * 2 ^ k : ℕ) : ℝ)) ^ ((5 : ℝ) / 4) = (2 : ℝ) ^ ((5 : ℝ) / 4) * P := by
      rw [← hAP, ← Real.mul_rpow (by norm_num) (by positivity)]
      push_cast; rfl
    rw [this]
    have h4 : (2 : ℝ) ^ ((5 : ℝ) / 4) ≤ 4 := by
      calc (2 : ℝ) ^ ((5 : ℝ) / 4) ≤ (2 : ℝ) ^ (2 : ℝ) :=
            Real.rpow_le_rpow_of_exponent_le (by norm_num) (by norm_num)
        _ = 4 := by rw [Real.rpow_two]; norm_num
    exact mul_le_mul_of_nonneg_right h4 hPpos.le
  rw [hAP] at hU1
  have hU3 : (U (2 ^ k) : ℝ) + (U (2 * 2 ^ k) : ℝ) ≤ D' * P := by
    have e1 : D * P ≤ |D| * P := mul_le_mul_of_nonneg_right (le_abs_self D) hPpos.le
    have hQ0 : (0 : ℝ) ≤ (((2 * 2 ^ k : ℕ) : ℝ)) ^ ((5 : ℝ) / 4) := by positivity
    have e2 : D * (((2 * 2 ^ k : ℕ) : ℝ)) ^ ((5 : ℝ) / 4) ≤ |D| * (4 * P) :=
      le_trans (mul_le_mul_of_nonneg_right (le_abs_self D) hQ0)
        (mul_le_mul_of_nonneg_left h2P (abs_nonneg D))
    have e3 : |D| * P * 5 < D' * P := by rw [hD']; nlinarith
    nlinarith
  have hlw' : K0 * (2 : ℝ) ^ ((k : ℝ) / 1344) * P / ((k : ℝ) + 2) ^ 2 ≤ D' * P :=
    le_trans hlw (le_trans (by simpa only [Nat.cast_pow, Nat.cast_ofNat] using hp1) hU3)
  have hg := hk1g k hk1
  have hk2pos : (0 : ℝ) < ((k : ℝ) + 2) ^ 2 := by positivity
  rw [div_le_iff₀ hk2pos] at hlw'
  have hg' : D' * ((k : ℝ) + 2) ^ 2 < K0 * (2 : ℝ) ^ ((k : ℝ) / 1344) := by
    have := mul_lt_mul_of_pos_left hg hK0pos
    calc D' * ((k : ℝ) + 2) ^ 2 = K0 * (D' / K0 * ((k : ℝ) + 2) ^ 2) := by field_simp
      _ < K0 * (2 : ℝ) ^ ((k : ℝ) / 1344) := this
  nlinarith

/-! ## Conclusions -/

theorem post_odd : ∀ (j m : ℕ), m < collatzT^[j] m →
    ∃ b : ℕ, b % 3 = 2 ∧ 2 * b ≤ 3 * m + 1 ∧ ∃ j' : ℕ, collatzT^[j'] b = collatzT^[j] m := by
  intro j
  induction j with
  | zero => intro m h; simp at h
  | succ j ih =>
    intro m h
    rw [Function.iterate_succ_apply] at h ⊢
    by_cases hodd : m % 2 = 1
    · refine ⟨collatzT m, ?_, ?_, j, rfl⟩
      · rw [collatzT_of_odd hodd]; omega
      · rw [collatzT_of_odd hodd]; omega
    · have hev : m % 2 = 0 := by omega
      have hT : collatzT m = m / 2 := collatzT_of_even hev
      rw [hT] at h ⊢
      obtain ⟨b, hb3, hb2, j', hj'⟩ := ih (m / 2) (by omega)
      exact ⟨b, hb3, by omega, j', hj'⟩

theorem part2a {D : ℝ} {A0 : ℕ}
    (hU : ∀ A : ℕ, IsDyadic A → A0 ≤ A → (U A : ℝ) ≤ D * (A : ℝ) ^ ((5 : ℝ) / 4)) :
    ∀ n : ℕ, 1 ≤ n → ∃ M : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ M := by
  intro n hn
  by_contra hcon
  have hunb : ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] n := by
    intro M
    by_contra h
    push Not at h
    exact hcon ⟨M, h⟩
  obtain ⟨b, hb3, _, hbunb⟩ := L5400.claim.2.2.1 n hn hunb
  obtain ⟨k1, hk1⟩ := no_reach hU
  set N : ℕ := max k1 (max (b ^ 42) (2 ^ 46 * b + 1)) with hN
  have hN1 : k1 ≤ N := le_max_left _ _
  have hN2 : b ^ 42 ≤ N := le_trans (le_max_left _ _) (le_max_right _ _)
  have hN3 : 2 ^ 46 * b + 1 ≤ N := le_trans (le_max_right _ _) (le_max_right _ _)
  have hN4 : N < 2 ^ N := Nat.lt_two_pow_self
  have hb42 : (b : ℝ) ^ 42 ≤ 2 ^ 42 * 2 ^ N := by
    have : b ^ 42 ≤ 2 ^ 42 * 2 ^ N := by
      have : 1 ≤ 2 ^ 42 := Nat.one_le_two_pow
      nlinarith
    exact_mod_cast this
  have hX : 64 * (b : ℝ) ≤ ((2 : ℝ) ^ N - 1) / 2 ^ 40 := by
    have h1 : 2 ^ 46 * b + 2 ≤ 2 ^ N := by omega
    have h2 : (2 : ℝ) ^ 46 * b + 2 ≤ 2 ^ N := by exact_mod_cast h1
    rw [le_div_iff₀ (by positivity)]
    nlinarith
  obtain ⟨j, hj⟩ := hbunb (4 * 2 ^ N)
  exact hk1 N hN1 b hb3 hb42 hX ⟨j, hj.le⟩

theorem part2b {D : ℝ} {A0 : ℕ}
    (hU : ∀ A : ℕ, IsDyadic A → A0 ≤ A → (U A : ℝ) ≤ D * (A : ℝ) ^ ((5 : ℝ) / 4)) :
    ∃ m0 : ℕ, ∀ m : ℕ, m0 ≤ m → ∃ M : ℕ, M < 8 * m ^ 42 ∧ ∀ j : ℕ, collatzT^[j] m ≤ M := by
  obtain ⟨k1, hk1⟩ := no_reach hU
  refine ⟨max (2 ^ k1) 4, fun m hm => ?_⟩
  have hm1 : 2 ^ k1 ≤ m := le_trans (le_max_left _ _) hm
  have hm4 : 4 ≤ m := le_trans (le_max_right _ _) hm
  set k : ℕ := Nat.clog 2 (m ^ 42) with hk
  have hmpow : m ≤ m ^ 42 := Nat.le_self_pow (by norm_num) m
  have hm42 : 2 ≤ m ^ 42 := by omega
  have hA1 : m ^ 42 ≤ 2 ^ k := Nat.le_pow_clog (by norm_num) _
  have hA2 : 2 ^ k < 2 * m ^ 42 := by
    have h := Nat.pow_pred_clog_lt_self (b := 2) (x := m ^ 42) (by norm_num) (by omega)
    have h' : 2 ^ (k - 1) < m ^ 42 := by simpa only [hk, Nat.pred_eq_sub_one] using h
    have hkpos : 0 < k := by
      rw [hk]; exact Nat.clog_pos (by norm_num) (by omega)
    calc 2 ^ k = 2 * 2 ^ (k - 1) := by rw [← pow_succ']; congr 1; omega
      _ < 2 * m ^ 42 := by omega
  have hkk : k1 ≤ k := by
    by_contra h
    have : 2 ^ k < 2 ^ k1 := Nat.pow_lt_pow_right (by norm_num) (by omega)
    omega
  refine ⟨4 * 2 ^ k - 1, by omega, fun j => ?_⟩
  by_contra hj
  push Not at hj
  have hj' : 4 * 2 ^ k ≤ collatzT^[j] m := by omega
  obtain ⟨b, hb3, hb2, j', hb'⟩ := post_odd j m (by omega)
  have hb2m : b ≤ 2 * m := by omega
  have hb42 : (b : ℝ) ^ 42 ≤ 2 ^ 42 * 2 ^ k := by
    have : b ^ 42 ≤ 2 ^ 42 * 2 ^ k := by
      calc b ^ 42 ≤ (2 * m) ^ 42 := Nat.pow_le_pow_left hb2m 42
        _ = 2 ^ 42 * m ^ 42 := by ring
        _ ≤ 2 ^ 42 * 2 ^ k := Nat.mul_le_mul_left _ hA1
    exact_mod_cast this
  have hX : 64 * (b : ℝ) ≤ ((2 : ℝ) ^ k - 1) / 2 ^ 40 := by
    have h41 : 4 ^ 41 ≤ m ^ 41 := Nat.pow_le_pow_left hm4 41
    have h1 : 2 ^ 47 * m + 1 ≤ 2 ^ k := by
      have : m ^ 42 = m * m ^ 41 := by ring
      have h2 : m * 4 ^ 41 ≤ m * m ^ 41 := Nat.mul_le_mul_left _ h41
      have h3 : (4 : ℕ) ^ 41 = 2 ^ 82 := by norm_num
      have h4 : (2 : ℕ) ^ 82 = 2 ^ 47 * 2 ^ 35 := by norm_num
      have h5 : m * 2 ^ 82 = 2 ^ 47 * m * 2 ^ 35 := by rw [h4]; ring
      have h6 : 2 ^ 47 * m * 2 ^ 35 ≥ 2 ^ 47 * m * 2 := Nat.mul_le_mul_left _ (by norm_num)
      have : 2 ^ 47 * m + 1 ≤ m ^ 42 := by
        rw [‹m ^ 42 = m * m ^ 41›]
        rw [h3] at h2
        have : 0 < 2 ^ 47 * m := by positivity
        omega
      omega
    have h2 : (2 : ℝ) ^ 47 * m + 1 ≤ 2 ^ k := by exact_mod_cast h1
    have hbm : (b : ℝ) ≤ 2 * m := by exact_mod_cast hb2m
    rw [le_div_iff₀ (by positivity)]
    nlinarith
  exact hk1 k hkk b hb3 hb42 hX ⟨j', by rw [hb']; exact hj'⟩

theorem claim : statement :=
  ⟨part1, fun _ _ hU => ⟨part2a hU, part2b hU⟩⟩

end Collatz.L5412
