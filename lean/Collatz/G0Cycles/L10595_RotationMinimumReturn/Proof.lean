/-
Collatz/G0Cycles/L10595_RotationMinimumReturn/Proof.lean -- proof of
claim L10595.

Wiki claim: wiki/theory/g0_cycles/L10595_rotation_minimum_return (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Rotations and heights: the rotation attaining the minimum at `i + 1`
  gives `V_i >= 1`, and telescoping the shifted prefix heights gives the
  total exponent `A` (`S_step`, `S_period`, `min_period`, `level`,
  `level_step`, `sum_V`, `min_pos`, `total_V`).
* Cycle values: iterating the cycle recurrence writes each entry as
  `b/(2^A - m^K)` times a positive weighted sum, positive by the source
  cycle (`weight`, `weight_end`, `weight_positive`, `weight_odd`,
  `traverse`, `cycle_value`, `cycle_from_weight`).
* Strict maximum: an attaining rotation bounds every prefix sum of the new
  word, and a different profile makes one bound strict within the period
  (`win`, `prefix_win`, `win_step`, `win_period`, `win_gap`,
  `weight_strict`, `weight_eq_of_profile`).
* Conductor and fold: `2^A - m^K` is odd, so powers of two cancel in the
  conductor test and divisibility propagates around the cycle; in the
  folded case a shift by `t` permutes the profiles and raises the shifted
  prefix height by `a` (`delta_odd`, `weight_shift`, `Ch_weight`,
  `conductor`, `membership`, `folded`).
-/
import Collatz.G0Cycles.L10595_RotationMinimumReturn.Statement

open Finset Function Collatz.L10595

namespace Collatz.L10595

namespace RotationProof

private theorem S_zero (e : ℕ → ℕ) : S e 0 = 0 := by simp [S]

private theorem S_step (e : ℕ → ℕ) (i : ℕ) : S e (i + 1) = S e i + e i := by
  simp [S, sum_range_succ]

private theorem S_period {e : ℕ → ℕ} {K A : ℕ} (he : Periodic e K) (hA : A = S e K)
    (i : ℕ) : S e (i + K) = S e i + A := by
  induction i with
  | zero => simpa only [zero_add, S_zero] using hA.symm
  | succ i ih => rw [Nat.succ_add, S_step, ih, he, S_step]; omega

private theorem H_period {e : ℕ → ℕ} {K A : ℕ} (he : Periodic e K) (hA : A = S e K)
    (j : ℕ) : Periodic (H K A e j) K := by
  intro i
  unfold H
  rw [Nat.add_right_comm i K j, S_period he hA, S_period he hA]
  push_cast
  ring

private theorem min_period {e : ℕ → ℕ} {K A : ℕ} {J : Finset ℕ} {c h : ℕ → ℤ}
    (he : Periodic e K) (hA : A = S e K) (hh : IsRotationMin K A e J c h) :
    Periodic h K := by
  intro i
  apply le_antisymm
  · obtain ⟨j, hj, hji⟩ := (hh i).2
    calc h (i + K) ≤ H K A e j (i + K) + c j := (hh _).1 j hj
         _ = h i := by rw [H_period he hA j i, hji]
  · obtain ⟨j, hj, hji⟩ := (hh (i + K)).2
    calc h i ≤ H K A e j i + c j := (hh _).1 j hj
         _ = h (i + K) := by rw [hji, H_period he hA j i]

private def level (e : ℕ → ℕ) (h : ℕ → ℤ) (i : ℕ) : ℤ := S e i + h i

private theorem level_step (e : ℕ → ℕ) (h : ℕ → ℤ) (i : ℕ) :
    level e h (i + 1) = level e h i + V e h i := by
  simp only [level, S_step, Nat.cast_add, V]
  ring

private theorem sum_V (e : ℕ → ℕ) (h : ℕ → ℤ) (i n : ℕ) :
    ∑ l ∈ range n, V e h (i + l) = level e h (i + n) - level e h i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, Nat.add_succ, level_step]
    ring

private theorem profile_word (e : ℕ → ℕ) (K A j : ℕ) (c : ℤ) (i : ℕ) :
    V e (fun l => H K A e j l + c) i = e (i + j) := by
  simp only [V, H, Nat.add_right_comm i 1 j, S_step, Nat.cast_add]
  ring

private theorem min_pos {e : ℕ → ℕ} {K A : ℕ} {J : Finset ℕ} {c h : ℕ → ℤ}
    (he : ∀ i, 1 ≤ e i) (hh : IsRotationMin K A e J c h) (i : ℕ) : 1 ≤ V e h i := by
  obtain ⟨j, hj, hji⟩ := (hh (i + 1)).2
  have hl := (hh i).1 j hj
  have hp := profile_word e K A j (c j) i
  have hpos := he (i + j)
  dsimp only [V] at hp ⊢
  omega

private theorem V_period {e : ℕ → ℕ} {h : ℕ → ℤ} {K : ℕ}
    (he : Periodic e K) (hh : Periodic h K) : Periodic (V e h) K := by
  intro i
  simp only [V, Nat.add_right_comm i K 1, he i, hh (i + 1), hh i]

private theorem total_V {e : ℕ → ℕ} {h : ℕ → ℤ} {K A : ℕ} (hA : A = S e K)
    (hh : Periodic h K) : ∑ i ∈ range K, V e h i = A := by
  simpa only [zero_add, level, S_zero, Nat.cast_zero, hA, hh.eq, add_sub_cancel_right]
    using sum_V e h 0 K

private theorem membership {e : ℕ → ℕ} {K A : ℕ} (hK : 0 < K)
    (he : Periodic e K) (hA : A = S e K) (h cs : ℕ → ℤ)
    (hcs : ∀ j < K, (∀ l < K, h l - H K A e j l ≤ cs j) ∧
      ∃ l < K, h l - H K A e j l = cs j) :
    IsRotationMinClass K A e h ↔ IsRotationMin K A e (range K) cs h := by
  constructor
  · rintro ⟨J, _, hJ, c, hm⟩
    have hper := min_period he hA hm
    have lower (i j : ℕ) (hj : j < K) : h i ≤ H K A e j i + cs j := by
      have hb := (hcs j hj).1 (i % K) (Nat.mod_lt _ hK)
      rw [hper.map_mod_nat, (H_period he hA j).map_mod_nat] at hb
      omega
    intro i
    refine ⟨fun j hj => lower i j (mem_range.mp hj), ?_⟩
    obtain ⟨j, hj, hji⟩ := (hm i).2
    have hjK := hJ j hj
    obtain ⟨l, _, hl⟩ := (hcs j hjK).2
    have hbound := (hm l).1 j hj
    exact ⟨j, mem_range.mpr hjK, by have := lower i j hjK; omega⟩
  · intro hm
    exact ⟨range K, nonempty_range_iff.mpr hK.ne', fun _ => mem_range.mp, cs, hm⟩

private theorem folded {e : ℕ → ℕ} {K A : ℕ} (he : Periodic e K) (hA : A = S e K)
    (d t a : ℕ) (hd : 0 < d) (ht : 0 < t) (hKd : K = d * t) (hAd : A = d * a)
    (h : ℕ → ℤ) (hm : IsRotationMin K A e ((range d).image (· * t)) (fun _ => 0) h) :
    (∀ i, V e h (i + t) = V e h i) ∧ ∀ i, ∑ l ∈ range t, V e h (i + l) = a := by
  let F (i k : ℕ) : ℤ := S e (i + k * t) - (k : ℤ) * a
  have floor_eq (k : ℕ) : ⌊((k * t : ℕ) : ℚ) * A / K⌋ = (k : ℤ) * a := by
    have rat_eq : ((k * t : ℕ) : ℚ) * A / K = ((k * a : ℕ) : ℚ) := by
      rw [hKd, hAd]
      push_cast
      field_simp
    rw [rat_eq, Int.floor_natCast, Nat.cast_mul]
  have eval (i k : ℕ) : (S e i : ℤ) + H K A e (k * t) i = F i k := by
    simp only [H, floor_eq, F]; ring
  have lb (i k : ℕ) (hk : k < d) : level e h i ≤ F i k := by
    rw [← eval]
    have hb := (hm i).1 (k * t) (mem_image.mpr ⟨k, mem_range.mpr hk, rfl⟩)
    simp only [add_zero] at hb
    unfold level
    omega
  have att (i : ℕ) : ∃ k < d, level e h i = F i k := by
    obtain ⟨j, hj, hy⟩ := (hm i).2
    obtain ⟨k, hk, rfl⟩ := mem_image.mp hj
    exact ⟨k, mem_range.mp hk, by simp only [level, hy, add_zero, eval]⟩
  have rotate (i k : ℕ) : F (i + t) k = F i (k + 1) + a := by
    have hi : i + t + k * t = i + (k + 1) * t := by ring
    simp only [F, hi, Nat.cast_add, Nat.cast_one]; ring
  have wrap (i : ℕ) : F i d = F i 0 := by
    simp only [F, ← hKd, S_period he hA, Nat.cast_add, hAd, Nat.cast_mul,
      Nat.cast_zero, zero_mul, add_zero, sub_zero]
    ring
  have shift (i : ℕ) : level e h (i + t) = level e h i + a := by
    apply le_antisymm
    · obtain ⟨k, hk, heq⟩ := att i
      cases k with
      | zero =>
        have hb := lb (i+t) (d-1) (by omega)
        rw [rotate, Nat.sub_add_cancel (by omega : 1 ≤ d), wrap, ← heq] at hb
        exact hb
      | succ k =>
        have hb := lb (i+t) k (by omega)
        rw [rotate, ← heq] at hb
        exact hb
    · obtain ⟨k, hk, heq⟩ := att (i + t)
      rw [heq, rotate]
      suffices level e h i ≤ F i (k + 1) by omega
      by_cases hk' : k + 1 < d
      · exact lb i (k+1) hk'
      · rw [show k + 1 = d by omega, wrap]
        exact lb i 0 hd
  constructor
  · intro i
    have h1 := level_step e h (i + t)
    rw [Nat.add_right_comm i t 1, shift, shift] at h1
    have h2 := level_step e h i
    omega
  · intro i
    rw [sum_V, shift]
    ring

/-- The total of a window of letters starting at an arbitrary index. -/
private def win (w : ℕ → ℕ) (i n : ℕ) : ℕ := ∑ l ∈ range n, w (i + l)

private theorem prefix_win (w : ℕ → ℕ) (i n : ℕ) : S w (i+n) = S w i + win w i n :=
  sum_range_add w i n

private theorem win_full {w : ℕ → ℕ} {K A : ℕ} (hw : Periodic w K) (hA : A = S w K)
    (i : ℕ) : win w i K = A := by
  have h := S_period hw hA i
  rw [prefix_win] at h
  omega

private theorem win_step (w : ℕ → ℕ) (i n : ℕ) :
    win w i (n+1) = win w i n + w (i+n) := by simp [win, sum_range_succ]

private theorem win_first (w : ℕ → ℕ) (i n : ℕ) :
    win w i (n+1) = w i + win w (i+1) n := by
  have h₁ := prefix_win w i (n+1)
  have h₂ := prefix_win w (i+1) n
  rw [show i+1+n = i+(n+1) by omega, S_step w i] at h₂
  omega

private theorem win_period {w : ℕ → ℕ} {K : ℕ} (hw : Periodic w K) (i n : ℕ) :
    win w (i+K) n = win w i n := by
  apply sum_congr rfl
  intro l _
  rw [Nat.add_right_comm i K l, hw]

private theorem win_level {w e : ℕ → ℕ} {h : ℕ → ℤ} (hw : ∀ i, (w i : ℤ) = V e h i)
    (i n : ℕ) : (win w i n : ℤ) = level e h (i+n) - level e h i := by
  simp only [win, Nat.cast_sum, hw, sum_V]

/-- The numerator contributed by the constant term in a traversal of length n. -/
private def weight (m : ℤ) (w : ℕ → ℕ) (i n : ℕ) : ℤ :=
  ∑ l ∈ range n, m ^ (n-1-l) * 2 ^ win w i l

private theorem weight_end (m : ℤ) (w : ℕ → ℕ) (i n : ℕ) :
    weight m w i (n+1) = m * weight m w i n + 2 ^ win w i n := by
  unfold weight
  rw [sum_range_succ, mul_sum]
  simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul]
  congr 1
  apply sum_congr rfl
  intro l hl
  have hl' := mem_range.mp hl
  rw [show n - l = (n-1-l)+1 by omega, pow_succ]
  ring

private theorem weight_first (m : ℤ) (w : ℕ → ℕ) (i n : ℕ) :
    weight m w i (n+1) = 2 ^ w i * weight m w (i+1) n + m ^ n := by
  unfold weight
  rw [sum_range_succ', mul_sum]
  simp only [Nat.add_sub_cancel, Nat.sub_zero, win, range_zero, sum_empty, pow_zero, mul_one]
  congr 1
  apply sum_congr rfl
  intro l _
  change m ^ (n-(l+1)) * 2 ^ win w i (l+1) = 2 ^ w i * (m ^ (n-1-l) * 2 ^ win w (i+1) l)
  rw [win_first, pow_add, show n-(l+1) = n-1-l by omega]
  ring

private theorem weight_positive {m : ℤ} (hm : 0 < m) (w : ℕ → ℕ) {n : ℕ} (hn : 0 < n)
    (i : ℕ) : 0 < weight m w i n :=
  sum_pos (fun _ _ => mul_pos (pow_pos hm _) (pow_pos (by decide) _)) (nonempty_range_iff.2 hn.ne')

private theorem weight_odd {m : ℤ} (hm : Odd m) {w : ℕ → ℕ} (hw : ∀ i, 0 < w i)
    {n : ℕ} (hn : 0 < n) (i : ℕ) : Odd (weight m w i n) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
  rw [weight_first]
  exact ((even_two.pow_of_ne_zero (hw i).ne').mul_right _).add_odd hm.pow

private theorem weight_period {w : ℕ → ℕ} {K : ℕ} (hw : Periodic w K) (m : ℤ) (n : ℕ) :
    Periodic (fun i => weight m w i n) K := by
  intro i
  simp only [weight, win_period hw]

private def delta (m : ℤ) (K A : ℕ) : ℤ := 2^A - m^K

private theorem delta_odd {m : ℤ} {K A : ℕ} (hm : Odd m) (ha : 0 < A) :
    Odd (delta m K A) := (even_two.pow_of_ne_zero ha.ne').sub_odd hm.pow

private theorem weight_shift {w : ℕ → ℕ} {K A : ℕ} (hw : Periodic w K) (hA : A = S w K)
    (m : ℤ) (i : ℕ) :
    2 ^ w i * weight m w (i+1) K = m * weight m w i K + delta m K A := by
  have he := weight_end m w i K
  rw [win_full hw hA, weight_first] at he
  unfold delta
  linarith

private theorem traverse {m b : ℤ} {w : ℕ → ℕ} {u : ℕ → ℚ}
    (hu : ∀ i, (2 : ℚ) ^ (w i) * u (i+1) = m * u i + b) (i n : ℕ) :
    (2 : ℚ) ^ win w i n * u (i+n) = (m : ℚ)^n * u i + b * (weight m w i n : ℚ) := by
  induction n with
  | zero => simp [win, weight]
  | succ n ih =>
    rw [win_step, pow_add, Nat.add_succ, mul_assoc, hu, weight_end, pow_succ (m : ℚ)]
    push_cast
    linear_combination (m : ℚ) * ih

private def scale (m b : ℤ) (K A : ℕ) : ℚ := (b : ℚ) / delta m K A

private theorem cycle_value {m b : ℤ} {w : ℕ → ℕ} {K A : ℕ} {u : ℕ → ℚ}
    (hd : delta m K A ≠ 0) (hw : Periodic w K) (hA : A = S w K) (hp : Periodic u K)
    (hu : ∀ i, (2 : ℚ) ^ (w i) * u (i+1) = m * u i + b) (i : ℕ) :
    u i = scale m b K A * weight m w i K := by
  have h := traverse hu i K
  rw [win_full hw hA, hp i] at h
  have hd' : (delta m K A : ℚ) ≠ 0 := by exact_mod_cast hd
  calc
    u i = (b * (weight m w i K : ℚ)) / delta m K A := by
      apply (eq_div_iff hd').mpr
      unfold delta
      push_cast
      linear_combination h
    _ = _ := by unfold scale; ring

private theorem cycle_from_weight {m b : ℤ} {w : ℕ → ℕ} {K A : ℕ}
    (hd : delta m K A ≠ 0) (hm : 0 < m) (hK : 0 < K) (hw : Periodic w K) (hA : A = S w K)
    (hs : 0 < scale m b K A) :
    IsCycle m b K (fun i => (w i : ℤ)) (fun i => scale m b K A * weight m w i K) := by
  refine ⟨fun i => mul_pos hs (by exact_mod_cast weight_positive hm w hK i), ?_, ?_⟩
  · intro i
    have hp : weight m w (i+K) K = weight m w i K := weight_period hw m K i
    dsimp only
    rw [hp]
  · intro i
    simp only [zpow_natCast]
    have hrec : (2 : ℚ) ^ w i * weight m w (i+1) K =
        (m : ℚ) * weight m w i K + delta m K A := by exact_mod_cast weight_shift hw hA m i
    have hd' : (delta m K A : ℚ) ≠ 0 := by exact_mod_cast hd
    have heq : scale m b K A * delta m K A = b := div_mul_cancel₀ _ hd'
    linear_combination (scale m b K A) * hrec + heq

/-- Equality of periodic functions on any consecutive period determines them everywhere. -/
private theorem ext_window {α : Type*} {f g : ℕ → α} {K : ℕ} (hK : 0 < K)
    (hf : Periodic f K) (hg : Periodic g K) (i : ℕ) (hw : ∀ l < K, f (i+l) = g (i+l)) :
    f = g := by
  have hf' : Periodic (fun l => f (i+l)) K := fun l => by
    simpa only [← Nat.add_assoc] using hf (i+l)
  have hg' : Periodic (fun l => g (i+l)) K := fun l => by
    simpa only [← Nat.add_assoc] using hg (i+l)
  have he (l : ℕ) : f (i+l) = g (i+l) :=
    (hf'.map_mod_nat l).symm.trans ((hw _ (Nat.mod_lt l hK)).trans (hg'.map_mod_nat l))
  funext k
  have hi : i ≤ i*K := by simpa using Nat.mul_le_mul_left i hK
  have heq := he (k+i*K-i)
  rw [show i+(k+i*K-i) = k+i*K by omega] at heq
  have hfK : f (k+i*K) = f k := by simpa using hf.nat_mul i k
  have hgK : g (k+i*K) = g k := by simpa using hg.nat_mul i k
  exact hfK.symm.trans (heq.trans hgK)

private theorem win_gap {w e : ℕ → ℕ} {h : ℕ → ℤ} (hw : ∀ i, (w i : ℤ) = V e h i)
    (K A j i n : ℕ) (c : ℤ) :
    (win w i n : ℤ) - win e (i+j) n =
      (h (i+n) - (H K A e j (i+n) + c)) - (h i - (H K A e j i + c)) := by
  have hp : (S e (i+j+n) : ℤ) = S e (i+j) + (win e (i+j) n : ℤ) := by
    exact_mod_cast prefix_win e (i+j) n
  rw [win_level hw]
  simp only [level, H, Nat.add_right_comm i n j]
  omega

private theorem weight_strict {m : ℤ} {K A : ℕ} {w e : ℕ → ℕ} {h c : ℕ → ℤ} {J : Finset ℕ}
    (hK : 0 < K) (hm : 0 < m) (he : Periodic e K) (hA : A = S e K)
    (hh : IsRotationMin K A e J c h) (hw : ∀ i, (w i : ℤ) = V e h i)
    (i j : ℕ) (hj : j ∈ J) (hij : h i = H K A e j i + c j)
    (hne : h ≠ fun k => H K A e j k + c j) :
    weight m w i K < weight m e (i+j) K := by
  have hle (n : ℕ) : win w i n ≤ win e (i+j) n := by
    have := win_gap hw K A j i n (c j)
    have := (hh (i+n)).1 j hj
    omega
  have hlt : ∃ n < K, win w i n < win e (i+j) n := by
    by_contra! hn
    apply hne
    have hp : Periodic (fun k => H K A e j k + c j) K := fun k => by
      dsimp only
      rw [H_period he hA j k]
    apply ext_window hK (min_period he hA hh) hp i
    intro n hn'
    have hg := win_gap hw K A j i n (c j)
    have := hn n hn'
    have := hle n
    omega
  unfold weight
  apply sum_lt_sum
  · intro l _
    exact mul_le_mul_of_nonneg_left
      (pow_le_pow_right₀ (by decide : (1 : ℤ) ≤ 2) (hle l)) (pow_nonneg hm.le _)
  · obtain ⟨n, hn, hlt'⟩ := hlt
    exact ⟨n, mem_range.mpr hn, mul_lt_mul_of_pos_left
      (pow_lt_pow_right₀ (by decide : (1 : ℤ) < 2) hlt') (pow_pos hm _)⟩

private theorem weight_eq_of_profile {K A : ℕ} {w e : ℕ → ℕ} {h : ℕ → ℤ}
    (hw : ∀ i, (w i : ℤ) = V e h i) (m : ℤ) (i j : ℕ) (c : ℤ)
    (heq : h = fun k => H K A e j k + c) :
    weight m w i K = weight m e (i+j) K := by
  unfold weight
  apply sum_congr rfl
  intro l _
  have hg := win_gap hw K A j i l c
  rw [congrFun heq (i+l), congrFun heq i] at hg
  rw [show win w i l = win e (i+j) l by omega]

private theorem Ch_weight {w e : ℕ → ℕ} {h : ℕ → ℤ} (hw : ∀ i, (w i : ℤ) = V e h i)
    (m : ℤ) (K : ℕ) (s : ℤ) (hs : ∀ i, 0 ≤ h i + s) :
    Ch m K e (fun i => h i + s) = 2 ^ (h 0+s).toNat * weight m w 0 K := by
  unfold Ch weight
  rw [mul_sum]
  apply sum_congr rfl
  intro l _
  have hl := win_level hw 0 l
  simp only [level, zero_add, S_zero, Nat.cast_zero] at hl
  have h₁ := hs 0
  have h₂ := hs l
  have hexp : S e l + (h l+s).toNat = (h 0+s).toNat + win w 0 l := by omega
  rw [hexp, pow_add]
  ring

private theorem conductor {m b Q : ℤ} {K A : ℕ} {w e : ℕ → ℕ} {h : ℕ → ℤ} {y : ℕ → ℚ}
    (hK : 0 < K) (hm : Odd m) (hb : Odd b) (hQ : Odd Q) (hd : Odd (delta m K A))
    (hwp : Periodic w K) (hwA : A = S w K) (hpos : ∀ i, 0 < w i)
    (hw : ∀ i, (w i : ℤ) = V e h i) (hy : ∀ i, y i = scale m b K A * weight m w i K)
    (s : ℤ) (hs : ∀ i, 0 ≤ h i + s) :
    (∀ i, ∃ n : ℤ, Odd n ∧ (Q : ℚ) * y i = n) ↔
      delta m K A ∣ b * Q * Ch m K e (fun i => h i + s) := by
  have hd0 : delta m K A ≠ 0 := by rintro hz; simp [hz] at hd
  have hdq : (delta m K A : ℚ) ≠ 0 := by exact_mod_cast hd0
  have test (i : ℕ) (n : ℤ) :
      (Q : ℚ) * y i = n ↔ b * Q * weight m w i K = delta m K A * n := by
    have hrew : (Q : ℚ) * ((b : ℚ) / delta m K A * weight m w i K) =
        ((b : ℚ) * Q * weight m w i K) / delta m K A := by ring
    rw [hy i, scale, hrew, div_eq_iff hdq, mul_comm (n : ℚ)]
    norm_cast
  rw [Ch_weight hw m K s hs, show b * Q * (2 ^ (h 0+s).toNat * weight m w 0 K) =
      2 ^ (h 0+s).toNat * (b * Q * weight m w 0 K) by ring,
    hd.isCoprime_two.pow_right.dvd_mul_left_iff]
  constructor
  · intro hall
    obtain ⟨n, _, hn⟩ := hall 0
    exact ⟨n, (test 0 n).mp hn⟩
  · intro hz
    have hall (i : ℕ) : delta m K A ∣ b * Q * weight m w i K := by
      induction i with
      | zero => exact hz
      | succ i ih =>
        apply (hd.isCoprime_two.pow_right (n := w i)).dvd_of_dvd_mul_left
        calc
          delta m K A ∣ m * (b * Q * weight m w i K) + (b*Q) * delta m K A :=
            dvd_add (ih.mul_left _) (dvd_mul_left _ _)
          _ = 2 ^ w i * (b * Q * weight m w (i+1) K) := by
            linear_combination -(b * Q) * weight_shift hwp hwA m i
    intro i
    obtain ⟨n, hn⟩ := hall i
    have hodd := (hb.mul hQ).mul (weight_odd hm hpos hK i)
    rw [hn] at hodd
    exact ⟨n, (Int.odd_mul.mp hodd).2, (test i n).mpr hn⟩

end RotationProof

open RotationProof in
/-- Claim L10595. -/
theorem claim : statement := by
  intro m b K A e x hm hmOdd hb hK hepos heper hA hxpos hxper _ hxrec
  have hep : Periodic e K := heper
  have hxp : Periodic x K := hxper
  have ha : 0 < A := by
    rw [hA]
    exact sum_pos (fun i _ => hepos i) (nonempty_range_iff.mpr hK.ne')
  have hmpos : 0 < m := by omega
  have hD := delta_odd (K := K) hmOdd ha
  have hd : delta m K A ≠ 0 := by rintro hz; simp [hz] at hD
  have hxval := cycle_value hd hep hA hxp hxrec
  have hscl : 0 < scale m b K A := by
    have hpos : (0 : ℚ) < weight m e 0 K := by exact_mod_cast weight_positive hmpos e hK 0
    exact (mul_pos_iff_of_pos_right hpos).mp (by rw [← hxval 0]; exact hxpos 0)
  refine ⟨?_, membership hK hep hA, ?_⟩
  · intro J c h _ _ hh
    have hper := min_period hep hA hh
    have hvpos := min_pos hepos hh
    have hvper := V_period hep hper
    have hvsum := total_V hA hper
    let w (i : ℕ) := (V e h i).toNat
    have hw (i : ℕ) : (w i : ℤ) = V e h i := Int.toNat_of_nonneg (by have := hvpos i; omega)
    have hwp : Periodic w K := fun i => congrArg Int.toNat (hvper i)
    have hwpos (i : ℕ) : 0 < w i := by have := hw i; have := hvpos i; omega
    have hwA : A = S w K := by
      have hsum : (S w K : ℤ) = (A : ℤ) := by
        simp only [S, Nat.cast_sum, hw, hvsum]
      exact_mod_cast hsum.symm
    refine ⟨⟨hvpos, hvper, hvsum⟩, ?_, ?_⟩
    · have hc := cycle_from_weight hd hmpos hK hwp hwA hscl
      rw [show (fun i => (w i : ℤ)) = V e h by exact funext hw] at hc
      exact ⟨_, hc⟩
    · intro y hy
      have hrec (i : ℕ) : (2 : ℚ)^w i * y (i+1) = m * y i + b := by
        simpa only [← hw i, zpow_natCast] using hy.2.2 i
      have hyval := cycle_value hd hwp hwA hy.2.1 hrec
      refine ⟨?_, ?_, ?_⟩
      · intro hK' hdiff
        apply (sup'_lt_iff _).mpr
        intro i _
        obtain ⟨j, hj, hji⟩ := (hh i).2
        have hlt := weight_strict hK hmpos hep hA hh hw i j hj hji (hdiff j hj)
        have hxy : y i < x (i+j) := by
          rw [hyval, hxval]
          exact mul_lt_mul_of_pos_left (by exact_mod_cast hlt) hscl
        apply hxy.trans_le
        rw [← hxp.map_mod_nat (i+j)]
        exact le_sup' x (mem_range.mpr (Nat.mod_lt _ hK'))
      · intro j _ heq i
        rw [hyval, hxval, weight_eq_of_profile hw m i j (c j) heq]
      · intro Q _ hQ s hs
        exact conductor hK hmOdd hb hQ hD hwp hwA hwpos hw hyval s hs
  · intro d t a hd' ht _ hKd hAd h hh
    exact folded hep hA d t a hd' ht hKd hAd h hh

end Collatz.L10595
