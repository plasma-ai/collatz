/-
Collatz/G2Divergence/L1012_ShallowPdGapDepthEquivalence/Proof.lean -- proof
of claim L1012.

Wiki claim: wiki/theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Gap to depth: a late time `t` lies in `[a_k, a_(k+1))` for a late
  anchor `a_k` (`exists_anchor_before`), so `0 ≤ t - a_k ≤ L - 1` and the
  pd inequality at `a_k` gives `3 d_t ≤ 3V + 2(L-1)` (`gap_depth_bound`).
* Depth to pd times: on the tail where `d ≤ B`, with `R = floor(3B/2)`,
  the score `3 d_(t+s) - 2s` is negative for `s > R` and nonnegative at
  `s = 0`, so a maximizer over `[t, t+R]` is pd (`exists_pd_window`).
  Cofinality, the depth clause and the gap clause follow, the last by
  applying the window one step after a pd time (`bounded_depth_pd`).
* Equivalence: one direction is the gap-to-depth bound with the
  ceiling `V + L`; the other chains the pd windows into a sequence of
  pd times with gaps at most `R + 1` (`induction_iff_bounded`).
* Deep excursion: at depth `D` the next `D` shortcut steps are odd and
  lower the depth by one each (`depthSeq_succ`, `depthSeq_add`), so a
  shallow right anchor satisfies `b - u ≥ D - V`, while pd at `a` gives
  `2(u - a) ≥ 3(D - V)` (`deep_excursion_return`).
-/
import Collatz.G2Divergence.L1012_ShallowPdGapDepthEquivalence.Statement

namespace Collatz.L1012

/-! Gap to depth -/

/-- Every time at or after `a K` lies in `[a k, a (k+1))` for some
`k ≥ K`. -/
theorem exists_anchor_before {a : ℕ → ℕ} (ha : StrictMono a) {K t : ℕ}
    (ht : a K ≤ t) : ∃ k, K ≤ k ∧ a k ≤ t ∧ t < a (k + 1) := by
  have hex : ∃ m, t < a m := ⟨t + 1, lt_of_lt_of_le (Nat.lt_succ_self t) ha.le_apply⟩
  classical
  let m := Nat.find hex
  have hm : t < a m := Nat.find_spec hex
  have hKm : K < m := by
    by_contra h
    exact absurd (lt_of_lt_of_le hm (ha.monotone (not_lt.mp h))) (not_lt.mpr ht)
  obtain ⟨k, hk⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
  refine ⟨k, by omega, ?_, hk ▸ hm⟩
  have := Nat.find_min hex (show k < m by omega)
  exact not_lt.mp this

theorem gap_depth_bound : gapDepthBound := by
  intro d V L a ⟨ha, hpd, K, hK⟩
  refine ⟨a K, fun t ht => ?_⟩
  obtain ⟨k, hKk, hkt, htk⟩ := exists_anchor_before ha ht
  obtain ⟨hV, hL⟩ := hK k hKk
  have hs := hpd k (t - a k)
  rw [Nat.add_sub_cancel' hkt] at hs
  have hgap : t - a k + 1 ≤ L := by omega
  have hz : (3 : ℤ) * d t ≤ 3 * V + 2 * ((L : ℤ) - 1) := by
    have h1 : ((t - a k : ℕ) : ℤ) + 1 ≤ L := by exact_mod_cast hgap
    have h2 : (d (a k) : ℤ) ≤ V := by exact_mod_cast hV
    linarith
  have hq : (3 : ℚ) * d t ≤ 3 * V + 2 * ((L : ℚ) - 1) := by exact_mod_cast hz
  linarith

/-! Depth to pd times -/

/-- On the tail where `d ≤ B`, every window `[t, t + floor(3B/2)]`
contains a pd time: a maximizer of the score `3 d_(t+s) - 2s`. -/
theorem exists_pd_window {d : ℕ → ℕ} {B T : ℕ} (hT : ∀ t, T ≤ t → d t ≤ B)
    {t : ℕ} (ht : T ≤ t) : ∃ u, t ≤ u ∧ u ≤ t + 3 * B / 2 ∧ IsPd d u := by
  set R := 3 * B / 2
  let f : ℕ → ℤ := fun s => 3 * (d (t + s) : ℤ) - 2 * s
  obtain ⟨s₀, hs₀, hmax⟩ := (Finset.range (R + 1)).exists_max_image f
    ⟨0, Finset.mem_range.mpr (Nat.succ_pos R)⟩
  have hs₀R : s₀ ≤ R := Nat.lt_succ_iff.mp (Finset.mem_range.mp hs₀)
  refine ⟨t + s₀, Nat.le_add_right t s₀, by omega, fun s => ?_⟩
  have hf0 : f 0 ≤ f s₀ := hmax 0 (Finset.mem_range.mpr (Nat.succ_pos R))
  have hf0' : 0 ≤ f 0 := by simp [f]
  rw [Nat.add_assoc]
  by_cases hs : s₀ + s ≤ R
  · have h := hmax (s₀ + s) (Finset.mem_range.mpr (Nat.lt_succ_of_le hs))
    simp only [f] at h
    push_cast at h
    linarith
  · have hB : d (t + (s₀ + s)) ≤ B := hT _ (by omega)
    have hB' : (d (t + (s₀ + s)) : ℤ) ≤ B := by exact_mod_cast hB
    have hR2 : 3 * B < 2 * (s₀ + s) := by omega
    have hR2' : (3 * B : ℤ) < 2 * ((s₀ : ℤ) + s) := by exact_mod_cast hR2
    simp only [f] at hf0 hf0'
    linarith

theorem bounded_depth_pd : boundedDepthPd := by
  intro d B ⟨T, hT⟩
  refine ⟨fun N => ?_, ⟨T, fun t ht _ => hT t ht⟩, ⟨T, fun t t' ht htt' _ ht' hbetween => ?_⟩⟩
  · obtain ⟨u, hu, -, hpd⟩ := exists_pd_window hT (le_max_right N T)
    exact ⟨u, le_trans (le_max_left N T) hu, hpd⟩
  · obtain ⟨u, hu, huR, hpd⟩ := exists_pd_window hT (show T ≤ t + 1 by omega)
    have : t' ≤ u := by
      by_contra h
      exact hbetween u (by omega) (by omega) hpd
    omega

/-! The equivalence -/

theorem induction_iff_bounded : inductionIffBounded := by
  intro d
  constructor
  · rintro ⟨V, L, a, h⟩
    obtain ⟨T, hT⟩ := gap_depth_bound d V L a h
    refine ⟨V + L, T, fun t ht => ?_⟩
    have h1 := hT t ht
    have h2 : (d t : ℚ) ≤ V + L := by
      have : (0 : ℚ) ≤ L := Nat.cast_nonneg L
      linarith
    exact_mod_cast h2
  · rintro ⟨B, T, hT⟩
    have hw : ∀ t : ℕ, ∃ u, max t T ≤ u ∧ u ≤ max t T + 3 * B / 2 ∧ IsPd d u :=
      fun t => exists_pd_window hT (le_max_right t T)
    choose g hg₁ hg₂ hg₃ using hw
    let a : ℕ → ℕ := fun k => Nat.rec (g 0) (fun _ x => g (x + 1)) k
    have ha0 : a 0 = g 0 := rfl
    have haS : ∀ k, a (k + 1) = g (a k + 1) := fun k => rfl
    have hT' : ∀ k, T ≤ a k := by
      intro k
      cases k with
      | zero => exact le_trans (le_max_right _ _) (ha0 ▸ hg₁ 0)
      | succ k => exact le_trans (le_max_right _ _) ((haS k).symm ▸ hg₁ _)
    refine ⟨B, 3 * B / 2 + 1, a, ?_, ?_, 0, fun k _ => ⟨hT _ (hT' k), ?_⟩⟩
    · refine strictMono_nat_of_lt_succ fun k => ?_
      rw [haS k]
      exact lt_of_lt_of_le (Nat.lt_succ_self _) (le_trans (le_max_left _ _) (hg₁ _))
    · intro k
      cases k with
      | zero => exact ha0 ▸ hg₃ 0
      | succ k => exact (haS k).symm ▸ hg₃ _
    · rw [haS k]
      have h1 := hg₁ (a k + 1)
      have h2 := hg₂ (a k + 1)
      have h3 : max (a k + 1) T = a k + 1 := max_eq_left (by have := hT' k; omega)
      omega

/-! Deep excursions -/

/-- One shortcut step at positive depth lowers the depth by one. -/
theorem depthSeq_succ {n t D : ℕ} (h : depthSeq n t = D + 1) :
    depthSeq n (t + 1) = D := by
  unfold depthSeq at h ⊢
  rw [Function.iterate_succ_apply']
  set x := collatzT^[t] n
  have hdvd : 2 ∣ x + 1 := by
    have : 2 ^ (D + 1) ∣ x + 1 := h ▸ pow_padicValNat_dvd
    exact dvd_trans (dvd_pow_self 2 (Nat.succ_ne_zero D)) this
  have hodd : x % 2 = 1 := by omega
  rw [collatzT_of_odd hodd]
  have hx : (3 * x + 1) / 2 + 1 = 3 * ((x + 1) / 2) := by omega
  rw [hx, padicValNat.mul (by norm_num) (by omega), padicValNat.div hdvd, h]
  have : padicValNat 2 3 = 0 := padicValNat.eq_zero_of_not_dvd (by norm_num)
  omega

/-- For `j` up to the depth `D` at `u`, the depth at `u + j` is
`D - j`. -/
theorem depthSeq_add {n u : ℕ} :
    ∀ j, j ≤ depthSeq n u → depthSeq n (u + j) = depthSeq n u - j
  | 0, _ => by simp
  | j + 1, hj => by
    have h := depthSeq_add (n := n) (u := u) j (by omega)
    rw [← Nat.add_assoc]
    exact depthSeq_succ (by rw [h]; omega)

theorem deep_excursion_return : deepExcursionReturn := by
  intro n V a b u D hau hub hpda hda _ hdb hdu hVD
  -- pd at `a`: `2(u - a) ≥ 3(D - V)`
  have hs := hpda (u - a)
  rw [Nat.add_sub_cancel' hau.le, hdu] at hs
  have hleft : 3 * D ≤ 3 * V + 2 * (u - a) := by
    have h2 : (depthSeq n a : ℤ) ≤ V := by exact_mod_cast hda
    have : (3 * D : ℤ) ≤ 3 * V + 2 * ((u - a : ℕ) : ℤ) := by linarith
    exact_mod_cast this
  -- the shallow right anchor: `b - u ≥ D - V`
  have hright : u + (D - V) ≤ b := by
    by_contra h
    have hj := depthSeq_add (n := n) (u := u) (b - u) (by omega)
    rw [Nat.add_sub_cancel' hub.le] at hj
    omega
  have hn : 5 * (D - V) ≤ 2 * (b - a) := by omega
  have hq : (5 : ℚ) * ((D - V : ℕ) : ℚ) ≤ 2 * ((b - a : ℕ) : ℚ) := by exact_mod_cast hn
  rw [Nat.cast_sub hVD.le, Nat.cast_sub (hau.trans hub).le] at hq
  linarith

/-- The full claim. -/
theorem claim : statement :=
  ⟨gap_depth_bound, bounded_depth_pd, induction_iff_bounded, deep_excursion_return⟩

end Collatz.L1012
