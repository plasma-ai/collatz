/-
Collatz/G2Divergence/L1016_P5DyadicJointHitCriterion/Proof.lean -- proof of
claim L1016.

Wiki claim: wiki/theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Anchor arithmetic: an anchor is `2^d * m` with `m` odd, so the block
  identity `2^(d+1) * next z = 3^d * z + 2^d` is exact (`anchor_decomp`,
  `next_spec`).
* Orbit growth: along an orbit the anchors strictly increase, are
  unbounded and satisfy `a (j+1) < 2 * a j` (`orbit_lt_next`,
  `orbit_next_lt_two_mul`, `orbit_le_pow_mul`).
* The cofinal ratio estimate: `3^(K_j) * a_0 ≥ 2^j * a_j` for the odd
  count `K_j = ∑_{i<j} d_i` (`orbit_growth`), the integral form of
  `3^K_j / (2 z_j) → ∞`.
* The two windows of an orbit anchor: the forward blocks follow the
  orbit (`orbit_fwd`), the backward chain through the actual past is
  permitted (`orbit_backBlock`, `orbit_back`).
* The first crossing of a dyadic boundary lands in the band, so each
  large band is hit (`orbit_hit`); the two exclusions follow from the
  eventual hit (`claim`).
-/
import Collatz.G2Divergence.L1016_P5DyadicJointHitCriterion.Statement

namespace Collatz.L1016

theorem anchor_decomp {z : ℕ} (hz : IsAnchor z) :
    ∃ m, z = 2 ^ depth z * m ∧ Odd m := by
  have hz0 : z ≠ 0 := by have := hz.1; omega
  obtain ⟨m, hm⟩ := pow_padicValNat_dvd (p := 2) (n := z)
  refine ⟨m, hm, ?_⟩
  by_contra hodd
  have heven : Even m := Nat.not_odd_iff_even.mp hodd
  obtain ⟨c, hc⟩ := heven
  apply pow_succ_padicValNat_not_dvd (p := 2) (n := z) hz0
  refine ⟨c, ?_⟩
  calc z = 2 ^ depth z * m := hm
    _ = 2 ^ (depth z + 1) * c := by rw [hc, pow_succ]; ring

theorem next_spec {z : ℕ} (hz : IsAnchor z) :
    2 ^ (depth z + 1) * next z = 3 ^ depth z * z + 2 ^ depth z := by
  obtain ⟨m, hm, hodd⟩ := anchor_decomp hz
  have h3 : Odd (3 ^ depth z * m) := Odd.mul (Odd.pow (by decide)) hodd
  obtain ⟨c, hc⟩ := h3
  have hsum : 3 ^ depth z * z + 2 ^ depth z = 2 ^ (depth z + 1) * (c + 1) := by
    have : 3 ^ depth z * z = 2 ^ depth z * (3 ^ depth z * m) := by
      calc 3 ^ depth z * z = 3 ^ depth z * (2 ^ depth z * m) := by rw [← hm]
        _ = _ := by ring
    rw [this, hc, pow_succ]; ring
  have hn : next z = c + 1 := by
    unfold next
    rw [hsum]
    exact Nat.mul_div_cancel_left _ (by positivity)
  rw [hn, hsum]

section Orbit

variable {a : ℕ → ℕ} (h : IsP5Orbit a)
include h

theorem orbit_depth (j : ℕ) : depth (a j) = 2 ∨ depth (a j) = 3 := (h j).1.2

theorem orbit_four (j : ℕ) : 4 ≤ a j := (h j).1.1

theorem orbit_spec (j : ℕ) :
    2 ^ (depth (a j) + 1) * a (j + 1) = 3 ^ depth (a j) * a j + 2 ^ depth (a j) := by
  rw [(h j).2]
  exact next_spec (h j).1

theorem orbit_lt_next (j : ℕ) : a j < a (j + 1) := by
  have hs := orbit_spec h j
  have h4 := orbit_four h j
  rcases orbit_depth h j with hd | hd <;> rw [hd] at hs <;> omega

theorem orbit_next_lt_two_mul (j : ℕ) : a (j + 1) < 2 * a j := by
  have hs := orbit_spec h j
  have h4 := orbit_four h j
  rcases orbit_depth h j with hd | hd <;> rw [hd] at hs <;> omega

theorem orbit_ge (j : ℕ) : j ≤ a j := by
  induction j with
  | zero => exact Nat.zero_le _
  | succ n ih => have := orbit_lt_next h n; omega

theorem orbit_le_pow_mul (j : ℕ) : a j ≤ 2 ^ j * a 0 := by
  induction j with
  | zero => simp
  | succ n ih =>
    have := orbit_next_lt_two_mul h n
    rw [pow_succ]
    nlinarith

/-- The odd count `K_j = ∑_{i<j} d_i` of the first `j` blocks. -/
noncomputable def oddCount (a : ℕ → ℕ) (j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range j, depth (a i)

theorem orbit_growth (j : ℕ) : 2 ^ j * a j ≤ 3 ^ oddCount a j * a 0 := by
  induction j with
  | zero => simp [oddCount]
  | succ n ih =>
    have hs := orbit_spec h n
    have h4 := orbit_four h n
    have h2 : 2 * a (n + 1) ≤ 3 ^ depth (a n) * a n := by
      rcases orbit_depth h n with hd | hd <;> rw [hd] at hs ⊢ <;> omega
    have hK : oddCount a (n + 1) = oddCount a n + depth (a n) := by
      simp [oddCount, Finset.sum_range_succ]
    rw [hK, pow_succ, pow_add]
    calc 2 ^ n * 2 * a (n + 1) = 2 ^ n * (2 * a (n + 1)) := by ring
      _ ≤ 2 ^ n * (3 ^ depth (a n) * a n) := Nat.mul_le_mul_left _ h2
      _ = 3 ^ depth (a n) * (2 ^ n * a n) := by ring
      _ ≤ 3 ^ depth (a n) * (3 ^ oddCount a n * a 0) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ oddCount a n * 3 ^ depth (a n) * a 0 := by ring

theorem orbit_fwd (m j : ℕ) : ∃ t, 3 * m ≤ t ∧ FwdReach (a j) t (a (j + m)) := by
  induction m generalizing j with
  | zero => exact ⟨0, le_refl _, FwdReach.refl (h j).1⟩
  | succ n ih =>
    obtain ⟨t, ht, hr⟩ := ih (j + 1)
    have hd := orbit_depth h j
    refine ⟨t + depth (a j) + 1, by omega, ?_⟩
    have hr' : FwdReach (next (a j)) t (a (j + (n + 1))) := by
      rw [← (h j).2, show j + (n + 1) = j + 1 + n by omega]
      exact hr
    exact FwdReach.step (h j).1 hr'

theorem orbit_backBlock (j : ℕ) : BackBlock (depth (a j)) (a (j + 1)) (a j) := by
  have hs := orbit_spec h j
  obtain ⟨m, hm, -⟩ := anchor_decomp (h j).1
  have h4 := orbit_four h j
  have hpos : 0 < 2 ^ depth (a j) := by positivity
  have h1 : 2 * a (j + 1) = 3 ^ depth (a j) * m + 1 := by
    apply Nat.eq_of_mul_eq_mul_left hpos
    have : 3 ^ depth (a j) * a j = 2 ^ depth (a j) * (3 ^ depth (a j) * m) := by
      calc 3 ^ depth (a j) * a j = 3 ^ depth (a j) * (2 ^ depth (a j) * m) := by
            rw [← hm]
        _ = _ := by ring
    rw [pow_succ] at hs
    nlinarith
  have h2 : 2 * a (j + 1) - 1 = 3 ^ depth (a j) * m := by omega
  refine ⟨orbit_depth h j, ?_, ?_, h4⟩
  · rw [h2]; exact Dvd.intro _ rfl
  · rw [h2, Nat.mul_div_cancel_left _ (by positivity)]
    exact hm

theorem orbit_back (j : ℕ) : BackReach (a j) (oddCount a j) := by
  induction j with
  | zero => simpa [oddCount] using BackReach.refl (a 0)
  | succ n ih =>
    have hK : oddCount a (n + 1) = oddCount a n + depth (a n) := by
      simp [oddCount, Finset.sum_range_succ]
    rw [hK]
    exact BackReach.step _ (orbit_backBlock h n) ih

theorem orbit_hit : ∃ b₀, ∀ b, b₀ ≤ b → 1 ≤ N b := by
  refine ⟨2 * a 0 ^ 2 + a 0 + 1, fun b hb => ?_⟩
  have hbX : b < 2 ^ b := Nat.lt_two_pow_self
  have ha0 : 4 ≤ a 0 := orbit_four h 0
  have hX1 : 2 * a 0 ^ 2 < 2 ^ b := by omega
  have hX2 : a 0 < 2 ^ b := by omega
  have hex : ∃ j, 2 ^ b ≤ a j := ⟨2 ^ b, orbit_ge h _⟩
  classical
  obtain ⟨n, hn⟩ : ∃ n, a n < 2 ^ b ∧ 2 ^ b ≤ a (n + 1) := by
    have hj := Nat.find_spec hex
    have hmin := fun k => @Nat.find_min _ _ hex k
    cases hf : Nat.find hex with
    | zero => rw [hf] at hj; omega
    | succ n =>
      refine ⟨n, ?_, ?_⟩
      · have := hmin n (by omega); omega
      · rw [hf] at hj; exact hj
  obtain ⟨hn1, hn2⟩ := hn
  have hlt2 := orbit_next_lt_two_mul h n
  have hle := orbit_le_pow_mul h (n + 1)
  have hz4 : 0 < a (n + 1) := by omega
  -- the index is large
  have hbig : 2 * a 0 < 2 ^ (n + 1) := by
    apply Nat.lt_of_mul_lt_mul_right (a := a 0)
    nlinarith
  have hgr := orbit_growth h (n + 1)
  have h3 : 2 * a (n + 1) < 3 ^ oddCount a (n + 1) := by
    apply Nat.lt_of_mul_lt_mul_right (a := a 0)
    have : 2 * a 0 * a (n + 1) < 2 ^ (n + 1) * a (n + 1) :=
      Nat.mul_lt_mul_of_pos_right hbig hz4
    nlinarith
  have hK : Kb b ≤ oddCount a (n + 1) := by
    apply Nat.sInf_le
    show 2 * 2 ^ b < 3 ^ oddCount a (n + 1)
    omega
  obtain ⟨t, ht, hf⟩ := orbit_fwd h (b + 1) (n + 1)
  have hmem : a (n + 1) ∈ hitSet b :=
    ⟨hn2, by omega, ⟨t, a (n + 1 + (b + 1)), by unfold Lb; omega, hf⟩,
      ⟨oddCount a (n + 1), hK, orbit_back h (n + 1)⟩⟩
  have hfin : (hitSet b).Finite :=
    (Set.finite_Ico (2 ^ b) (2 * 2 ^ b)).subset (fun z hz => ⟨hz.1, hz.2.1⟩)
  exact Nat.succ_le_of_lt ((Set.ncard_pos hfin).mpr ⟨_, hmem⟩)

end Orbit

theorem claim : statement := by
  refine ⟨fun ⟨a, h⟩ => orbit_hit h, ?_, ?_⟩
  · rintro hinf ⟨a, h⟩
    obtain ⟨b₀, hb₀⟩ := orbit_hit h
    obtain ⟨b, ⟨-, hb0⟩, hb⟩ := hinf.exists_gt b₀
    have := hb₀ b hb.le
    omega
  · rintro htend ⟨a, h⟩
    obtain ⟨b₀, hb₀⟩ := orbit_hit h
    set c := max b₀ 3 with hc
    have hev : ∀ᶠ B : ℕ in Filter.atTop,
        (∑ b ∈ Finset.Icc 3 B, (N b : ℝ)) / B < 1 / 2 :=
      htend (Iio_mem_nhds (by norm_num))
    obtain ⟨B, hB⟩ := (hev.and (Filter.eventually_ge_atTop (2 * c))).exists
    obtain ⟨hlt, hBc⟩ := hB
    have hc3 : 3 ≤ c := le_max_right _ _
    have hsub : Finset.Icc c B ⊆ Finset.Icc 3 B := Finset.Icc_subset_Icc hc3 le_rfl
    have hsum : (B + 1 - c : ℕ) ≤ ∑ b ∈ Finset.Icc 3 B, (N b : ℝ) := by
      calc ((B + 1 - c : ℕ) : ℝ) = ∑ b ∈ Finset.Icc c B, (1 : ℝ) := by simp
        _ ≤ ∑ b ∈ Finset.Icc c B, (N b : ℝ) := by
          apply Finset.sum_le_sum
          intro b hb
          have := hb₀ b (le_trans (le_max_left _ _) (Finset.mem_Icc.mp hb).1)
          exact_mod_cast this
        _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => by positivity)
    have hBpos : (0 : ℝ) < B := by
      have : 0 < B := by omega
      exact_mod_cast this
    rw [div_lt_iff₀ hBpos] at hlt
    have h1 : ((B + 1 - c : ℕ) : ℝ) = (B : ℝ) + 1 - c := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    have h2 : (2 * c : ℝ) ≤ B := by exact_mod_cast hBc
    linarith

end Collatz.L1016
