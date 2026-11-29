/-
Collatz/G2Divergence/L97_BackwardTreeFloor/Proof.lean -- proof of claim L97.

Wiki claim: wiki/theory/g2_divergence/bx/L97_backward_tree_floor (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The derived binary tree: subtrees of two distinct preimages of a
  non-periodic point have disjoint ancestries (`anc_disjoint`), and a
  one-branching-step hypothesis on a set of non-periodic points yields
  `2^d` distinct ancestors within `16^d` times the root weight
  (`tree_exists`); the floor arithmetic `floor_arith` turns that into
  `(1/2) r^(1/4)`.
* The mod-9 steering tables, by kernel decision over `Z/9`
  (`steer_exists`, `live_reach`, `live_far`, `live_near_one`,
  `live_near_neg`, `tables_pos`, `tables_neg`, `doubling_cycle`,
  `steering_radius`, `steering_tables`).
* The engine step: steer along the even ray, at most 3 doublings, to a
  live class, then split into the even and odd children, both unit-label
  and non-periodic, at `s~`-cost at most 16 (`even_ray`, `engine_step`);
  the floor for the bare Ax2 structure with the level-2 package
  (`engine_finset`, `part_ii_floor`) and for every class-A member
  (`part_i_floor`).
* Applications: iterated-map bookkeeping on `Z_{>=1}` (`sys_iter`),
  the generic floor for a `T_b` member with `C1 = 1` (`reachFloor_of`),
  non-periodicity and basins from forward-closed lists
  (`nonPeriodic_of_closed`, `basin_of`), genuine `T` with root 8 and
  `T_minus` with roots 2, 14, 50 (`part_iii_pos`, `part_iii_neg`).
* The no-go: the `T_minus` member of L33 satisfies `BX(eps, K)` for every
  unit `eps` and every `K` (L96), so any `Q` forced by the package holds
  there, together with its three disjoint cycles and the floors
  (`tminus_cycle_data`, `no_go`).
-/
import Collatz.G2Divergence.L97_BackwardTreeFloor.Statement
import Collatz.G2Divergence.L96_BackwardPackageBx.Proof

namespace Collatz.L97

open Collatz.L32 Collatz.L33 Collatz.L96

section Tree

variable {X : Type} {T : X → X}

lemma anc_disjoint {v c₁ c₂ : X} {m : ℕ} (hv : NonPeriodic T v) (hne : c₁ ≠ c₂)
    (h₁ : T^[m] c₁ = v) (h₂ : T^[m] c₂ = v) {z : X} {a b : ℕ}
    (ha : T^[a] z = c₁) (hb : T^[b] z = c₂) : False := by
  have ha' : T^[m + a] z = v := by rw [Function.iterate_add_apply, ha, h₁]
  have hb' : T^[m + b] z = v := by rw [Function.iterate_add_apply, hb, h₂]
  rcases lt_trichotomy a b with h | h | h
  · apply hv (b - a) (by omega)
    have : T^[m + b] z = T^[b - a] (T^[m + a] z) := by
      rw [← Function.iterate_add_apply]; congr 1; omega
    rw [ha'] at this
    rw [← this, hb']
  · subst h; exact hne (ha.symm.trans hb)
  · apply hv (a - b) (by omega)
    have : T^[m + a] z = T^[a - b] (T^[m + b] z) := by
      rw [← Function.iterate_add_apply]; congr 1; omega
    rw [hb'] at this
    rw [← this, ha']

lemma tree_exists (w : X → ℝ) (G : Set X)
    (hnp : ∀ v ∈ G, NonPeriodic T v)
    (hstep : ∀ v ∈ G, ∃ (m : ℕ) (c₁ c₂ : X), c₁ ∈ G ∧ c₂ ∈ G ∧ c₁ ≠ c₂ ∧
      T^[m] c₁ = v ∧ T^[m] c₂ = v ∧ w c₁ ≤ 16 * w v ∧ w c₂ ≤ 16 * w v) :
    ∀ d : ℕ, ∀ v ∈ G, ∃ D : Finset X, D.card = 2 ^ d ∧
      ∀ z ∈ D, (∃ n : ℕ, T^[n] z = v) ∧ w z ≤ 16 ^ d * w v := by
  classical
  intro d
  induction d with
  | zero =>
    intro v _
    exact ⟨{v}, by simp, fun z hz => by
      rw [Finset.mem_singleton] at hz
      subst hz
      exact ⟨⟨0, rfl⟩, by simp⟩⟩
  | succ d ih =>
    intro v hv
    obtain ⟨m, c₁, c₂, h₁, h₂, hne, hT₁, hT₂, hw₁, hw₂⟩ := hstep v hv
    obtain ⟨D₁, hc₁, hD₁⟩ := ih c₁ h₁
    obtain ⟨D₂, hc₂, hD₂⟩ := ih c₂ h₂
    have hdisj : Disjoint D₁ D₂ := by
      rw [Finset.disjoint_left]
      intro z hz₁ hz₂
      obtain ⟨a, ha⟩ := (hD₁ z hz₁).1
      obtain ⟨b, hb⟩ := (hD₂ z hz₂).1
      exact anc_disjoint (hnp v hv) hne hT₁ hT₂ ha hb
    refine ⟨D₁ ∪ D₂, by rw [Finset.card_union_of_disjoint hdisj, hc₁, hc₂]; ring, ?_⟩
    have h16 : (0 : ℝ) ≤ 16 ^ d := by positivity
    intro z hz
    rcases Finset.mem_union.1 hz with hz | hz
    · obtain ⟨⟨a, ha⟩, hb⟩ := hD₁ z hz
      refine ⟨⟨m + a, by rw [Function.iterate_add_apply, ha, hT₁]⟩, ?_⟩
      calc w z ≤ 16 ^ d * w c₁ := hb
        _ ≤ 16 ^ d * (16 * w v) := mul_le_mul_of_nonneg_left hw₁ h16
        _ = 16 ^ (d + 1) * w v := by ring
    · obtain ⟨⟨a, ha⟩, hb⟩ := hD₂ z hz
      refine ⟨⟨m + a, by rw [Function.iterate_add_apply, ha, hT₂]⟩, ?_⟩
      calc w z ≤ 16 ^ d * w c₂ := hb
        _ ≤ 16 ^ d * (16 * w v) := mul_le_mul_of_nonneg_left hw₂ h16
        _ = 16 ^ (d + 1) * w v := by ring

end Tree

section Arith

lemma floor_arith (r : ℝ) (hr : 1 ≤ r) :
    ∃ d : ℕ, (16 : ℝ) ^ d ≤ r ∧ (1 / 2 : ℝ) * r ^ (1 / 4 : ℝ) ≤ 2 ^ d := by
  obtain ⟨d, h1, h2⟩ := exists_nat_pow_near hr (by norm_num : (1 : ℝ) < 16)
  refine ⟨d, h1, ?_⟩
  have hr0 : 0 ≤ r := by linarith
  have h4 : (r ^ (1 / 4 : ℝ)) ^ 4 = r := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hr0]; norm_num
  have h0 : 0 ≤ r ^ (1 / 4 : ℝ) := Real.rpow_nonneg hr0 _
  have hlt : r ^ (1 / 4 : ℝ) < 2 ^ (d + 1) := by
    by_contra hcon
    have hcon := not_lt.1 hcon
    have := pow_le_pow_left₀ (by positivity) hcon 4
    rw [h4] at this
    have h16 : ((2 : ℝ) ^ (d + 1)) ^ 4 = 16 ^ (d + 1) := by
      rw [← pow_mul, mul_comm, pow_mul]; norm_num
    rw [h16] at this
    linarith
  rw [pow_succ] at hlt
  linarith

end Arith

section ModNine

lemma steer_exists (e a : ZMod (3 ^ 2)) (he : red12 e ≠ 0) (ha : red12 a ≠ 0) :
    ∃ j : ℕ, j ≤ 3 ∧ red12 (2 ^ j * a) = 2 * red12 e ∧ 2 * (2 ^ j * a) - e ≠ 0 := by
  revert e a
  unfold red12 red
  decide +kernel

lemma ne_of_three_mul (b : ZMod (3 ^ 2)) (h : 3 * b ≠ 0) : red12 b ≠ 0 := by
  revert b
  unfold red12 red
  decide +kernel

lemma unit_double (a : ZMod (3 ^ 2)) (h : red12 a ≠ 0) : red12 (2 * a) ≠ 0 := by
  revert a
  unfold red12 red
  decide +kernel

end ModNine

section Engine

variable {X : Type} {S : Ax2System X} {eps : ℤ} {lam : Labels X}

lemma nonPeriodic_of_iter {T : X → X} {y v : X} {j : ℕ} (h : T^[j] y = v)
    (hv : NonPeriodic T v) : NonPeriodic T y := by
  intro p hp hy
  apply hv p hp
  have : T^[p] (T^[j] y) = T^[j] (T^[p] y) := by
    rw [← Function.iterate_add_apply, ← Function.iterate_add_apply, add_comm]
  rw [h, hy] at this
  rw [this, h]

lemma ax2_lipschitz (S : Ax2System X) (y : X) :
    S.sTilde y ≤ 2 * S.sTilde (S.T y) := by
  unfold Ax2System.sTilde
  have hC := S.C1_ge
  have hs : (0 : ℝ) ≤ S.s (S.T y) := Nat.cast_nonneg _
  rcases fin2_cases (S.pi y) with h | h
  · have := S.ax2_even y h
    rw [abs_le] at this
    linarith [this.1, this.2]
  · have := S.ax2_odd y h
    rw [abs_le] at this
    linarith [this.1, this.2]

lemma sTilde_nonneg (S : Ax2System X) (z : X) : 0 ≤ S.sTilde z := by
  unfold Ax2System.sTilde
  have := S.C1_ge
  positivity

lemma raw_coherent (hL : RawLabeling S.T S.pi eps 2 lam) (x : X) :
    red12 (lam 2 x) = lam 1 x :=
  hL.2.1 1 le_rfl (by norm_num) x

lemma raw_even_pre (hL : RawLabeling S.T S.pi eps 2 lam) (x : X) :
    ∃ y : X, S.pi y = 0 ∧ S.T y = x := (hL.2.2.1 x).exists

lemma raw_even_lam (hL : RawLabeling S.T S.pi eps 2 lam) (y : X) (hy : S.pi y = 0) :
    lam 2 y = 2 * lam 2 (S.T y) :=
  (hL.2.2.2.1 2 (by norm_num) le_rfl).1 y hy

lemma raw_odd_lam (hL : RawLabeling S.T S.pi eps 2 lam) (y : X) (hy : S.pi y = 1) :
    2 * lam 2 (S.T y) = 3 * lam 2 y + (eps : ZMod (3 ^ 2)) :=
  (hL.2.2.2.1 2 (by norm_num) le_rfl).2 y hy

lemma raw_odd_pre (hL : RawLabeling S.T S.pi eps 2 lam) (x : X)
    (hx : lam 1 x = 2 * (eps : ZMod (3 ^ 1))) : ∃ y : X, S.pi y = 1 ∧ S.T y = x :=
  ((hL.2.2.2.2 x).1).2 hx

lemma even_ray (hL : RawLabeling S.T S.pi eps 2 lam) (v : X) (j : ℕ) :
    ∃ y : X, S.T^[j] y = v ∧ lam 2 y = 2 ^ j * lam 2 v ∧
      S.sTilde y ≤ 2 ^ j * S.sTilde v := by
  induction j with
  | zero => exact ⟨v, rfl, by simp, by simp⟩
  | succ j ih =>
    obtain ⟨y, hT, hl, hs⟩ := ih
    obtain ⟨y', hp, hy'⟩ := raw_even_pre hL y
    refine ⟨y', ?_, ?_, ?_⟩
    · rw [Function.iterate_succ_apply, hy', hT]
    · rw [raw_even_lam hL y' hp, hy', hl]; ring
    · have := ax2_lipschitz S y'
      rw [hy'] at this
      calc S.sTilde y' ≤ 2 * S.sTilde y := this
        _ ≤ 2 * (2 ^ j * S.sTilde v) := by linarith
        _ = 2 ^ (j + 1) * S.sTilde v := by ring

lemma eps_unit (heps : ¬ (3 : ℤ) ∣ eps) : red12 (eps : ZMod (3 ^ 2)) ≠ 0 := by
  rw [map_intCast]
  intro h
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at h
  apply heps
  exact_mod_cast h

lemma two_mul_ne (b : ZMod (3 ^ 1)) (h : b ≠ 0) : 2 * b ≠ 0 := by
  revert b; decide

lemma engine_step (hL : RawLabeling S.T S.pi eps 2 lam) (heps : ¬ (3 : ℤ) ∣ eps) (v : X)
    (hv : NonPeriodic S.T v) (hlam : lam 1 v ≠ 0) :
    ∃ (m : ℕ) (c₁ c₂ : X), (NonPeriodic S.T c₁ ∧ lam 1 c₁ ≠ 0) ∧
      (NonPeriodic S.T c₂ ∧ lam 1 c₂ ≠ 0) ∧ c₁ ≠ c₂ ∧
      S.T^[m] c₁ = v ∧ S.T^[m] c₂ = v ∧
      S.sTilde c₁ ≤ 16 * S.sTilde v ∧ S.sTilde c₂ ≤ 16 * S.sTilde v := by
  have hv2 : red12 (lam 2 v) ≠ 0 := by rw [raw_coherent hL]; exact hlam
  obtain ⟨j, hj, hred, hne⟩ := steer_exists (eps : ZMod (3 ^ 2)) (lam 2 v) (eps_unit heps) hv2
  obtain ⟨w, hT, hl, hs⟩ := even_ray hL v j
  rw [← hl] at hred hne
  have hw1 : lam 1 w = 2 * (eps : ZMod (3 ^ 1)) := by
    rw [← raw_coherent hL, hred, map_intCast]
  have hwu : red12 (lam 2 w) ≠ 0 := by
    rw [hred]; exact two_mul_ne _ (eps_unit heps)
  obtain ⟨o, hpo, hTo⟩ := raw_odd_pre hL w hw1
  obtain ⟨ec, hpe, hTe⟩ := raw_even_pre hL w
  have hodd := raw_odd_lam hL o hpo
  rw [hTo] at hodd
  have h3 : 3 * lam 2 o ≠ 0 := by
    intro h0
    apply hne
    have e : 2 * lam 2 w - (eps : ZMod (3 ^ 2)) = 3 * lam 2 o := by rw [hodd]; ring
    rw [e]
    exact h0
  have hlo : lam 1 o ≠ 0 := by
    rw [← raw_coherent hL]; exact ne_of_three_mul _ h3
  have hle : lam 1 ec ≠ 0 := by
    rw [← raw_coherent hL, raw_even_lam hL ec hpe, hTe, map_mul]
    rw [map_ofNat red12 2]
    exact two_mul_ne _ hwu
  have hsv := sTilde_nonneg S v
  have h2j : (2 : ℝ) * 2 ^ j ≤ 16 := by
    interval_cases j <;> norm_num
  refine ⟨j + 1, ec, o, ⟨?_, hle⟩, ⟨?_, hlo⟩, ?_, ?_, ?_, ?_, ?_⟩
  · exact nonPeriodic_of_iter (j := j + 1) (by rw [Function.iterate_succ_apply, hTe, hT]) hv
  · exact nonPeriodic_of_iter (j := j + 1) (by rw [Function.iterate_succ_apply, hTo, hT]) hv
  · intro h
    rw [h] at hpe
    rw [hpe] at hpo
    exact absurd hpo (by decide)
  · rw [Function.iterate_succ_apply, hTe, hT]
  · rw [Function.iterate_succ_apply, hTo, hT]
  · have := ax2_lipschitz S ec
    rw [hTe] at this
    nlinarith
  · have := ax2_lipschitz S o
    rw [hTo] at this
    nlinarith

lemma sTilde_pos (S : Ax2System X) (z : X) : 0 < S.sTilde z := by
  unfold Ax2System.sTilde
  have := S.C1_ge
  have : (0 : ℝ) ≤ S.s z := Nat.cast_nonneg _
  linarith

lemma engine_finset (hL : RawLabeling S.T S.pi eps 2 lam) (heps : ¬ (3 : ℤ) ∣ eps) (u0 : X)
    (hnp : NonPeriodic S.T u0) (hlam : lam 1 u0 ≠ 0) (x : ℝ) (hx : S.sTilde u0 ≤ x) :
    ∃ D : Finset X, (1 / 2 : ℝ) * (x / S.sTilde u0) ^ (1 / 4 : ℝ) ≤ D.card ∧
      ∀ z ∈ D, (∃ m : ℕ, S.T^[m] z = u0) ∧ (S.s z : ℝ) ≤ x := by
  set G : Set X := {v | (∃ n : ℕ, S.T^[n] v = u0) ∧ NonPeriodic S.T v ∧ lam 1 v ≠ 0} with hG
  have hu0 : u0 ∈ G := ⟨⟨0, rfl⟩, hnp, hlam⟩
  have hstep : ∀ v ∈ G, ∃ (m : ℕ) (c₁ c₂ : X), c₁ ∈ G ∧ c₂ ∈ G ∧ c₁ ≠ c₂ ∧
      S.T^[m] c₁ = v ∧ S.T^[m] c₂ = v ∧ S.sTilde c₁ ≤ 16 * S.sTilde v ∧
      S.sTilde c₂ ≤ 16 * S.sTilde v := by
    rintro v ⟨⟨n, hn⟩, hv, hl⟩
    obtain ⟨m, c₁, c₂, ⟨hp₁, hl₁⟩, ⟨hp₂, hl₂⟩, hne, hT₁, hT₂, hs₁, hs₂⟩ :=
      engine_step hL heps v hv hl
    refine ⟨m, c₁, c₂, ⟨⟨n + m, ?_⟩, hp₁, hl₁⟩, ⟨⟨n + m, ?_⟩, hp₂, hl₂⟩, hne, hT₁, hT₂, hs₁, hs₂⟩
    · rw [Function.iterate_add_apply, hT₁, hn]
    · rw [Function.iterate_add_apply, hT₂, hn]
  have hst := sTilde_pos S u0
  have hr : 1 ≤ x / S.sTilde u0 := by rw [le_div_iff₀ hst]; linarith
  obtain ⟨d, hd16, hd2⟩ := floor_arith _ hr
  obtain ⟨D, hcard, hD⟩ := tree_exists S.sTilde G (fun v hv => hv.2.1) hstep d u0 hu0
  refine ⟨D, ?_, fun z hz => ⟨(hD z hz).1, ?_⟩⟩
  · have : (D.card : ℝ) = 2 ^ d := by exact_mod_cast hcard
    rw [this]; exact hd2
  · have h1 := (hD z hz).2
    have h2 : (16 : ℝ) ^ d * S.sTilde u0 ≤ x := by
      rw [le_div_iff₀ hst] at hd16; exact hd16
    have h3 : (S.s z : ℝ) ≤ S.sTilde z := by
      unfold Ax2System.sTilde; have := S.C1_ge; linarith
    linarith

end Engine

section PartsIII

lemma part_ii_floor : ∀ (X : Type) (S : Ax2System X) (eps : ℤ) (lam : Labels X),
    ¬ (3 : ℤ) ∣ eps → RawLabeling S.T S.pi eps 2 lam →
    ∀ u0 : X, NonPeriodic S.T u0 → lam 1 u0 ≠ 0 →
    ∀ x : ℝ, S.sTilde u0 ≤ x →
      ENNReal.ofReal ((1 / 2 : ℝ) * (x / S.sTilde u0) ^ (1 / 4 : ℝ)) ≤
        {z : X | (∃ m : ℕ, S.T^[m] z = u0) ∧ (S.s z : ℝ) ≤ x}.encard := by
  intro X S eps lam heps hL u0 hnp hl x hx
  obtain ⟨D, hD, hmem⟩ := engine_finset hL heps u0 hnp hl x hx
  calc ENNReal.ofReal ((1 / 2 : ℝ) * (x / S.sTilde u0) ^ (1 / 4 : ℝ))
      ≤ ENNReal.ofReal (D.card : ℝ) := ENNReal.ofReal_le_ofReal hD
    _ = ((D : Set X).encard : ℕ∞) := by
        rw [ENNReal.ofReal_natCast, Set.encard_coe_eq_coe_finsetCard]; rfl
    _ ≤ _ := by
        have : (D : Set X).encard ≤ {z : X | (∃ m : ℕ, S.T^[m] z = u0) ∧ (S.s z : ℝ) ≤ x}.encard :=
          Set.encard_le_encard (fun z hz => hmem z hz)
        exact_mod_cast this

/-- A parity system is a bare Ax2 system. -/
def toAx2 {X : Type} (S : ParitySystem X) : Ax2System X :=
  ⟨S.T, S.s, S.pi, S.C1, S.s_pos, S.C1_ge, S.ax2_even, S.ax2_odd⟩

lemma part_i_floor : ∀ (X : Type) (S : ParitySystem X) (eps : ℤ) (lam : Labels X),
    ¬ (3 : ℤ) ∣ eps → IsLabeling S eps 2 lam →
    ∀ u0 : X, NonPeriodic S.T u0 → lam 1 u0 ≠ 0 →
    ∀ x : ℝ, sTilde S u0 ≤ x →
      (1 / 2 : ℝ) * (x / sTilde S u0) ^ (1 / 4 : ℝ) ≤
        ({z : X | z ∈ ancestors S.T u0 ∧ (S.s z : ℝ) ≤ x}.ncard : ℝ) := by
  intro X S eps lam heps hL u0 hnp hl x hx
  obtain ⟨D, hD, hmem⟩ := engine_finset (S := toAx2 S) (eps := eps) (lam := lam) hL heps u0 hnp hl x hx
  have hfin : {z : X | z ∈ ancestors S.T u0 ∧ (S.s z : ℝ) ≤ x}.Finite := by
    apply (count_finite S ⌈x⌉₊).subset
    intro z hz
    have h := hz.2
    show S.s z ≤ ⌈x⌉₊
    have : (S.s z : ℝ) ≤ (⌈x⌉₊ : ℝ) := h.trans (Nat.le_ceil x)
    exact_mod_cast this
  have hsub : (D : Set X) ⊆ {z : X | z ∈ ancestors S.T u0 ∧ (S.s z : ℝ) ≤ x} :=
    fun z hz => hmem z hz
  have := Set.ncard_le_ncard hsub hfin
  rw [Set.ncard_coe_finset] at this
  refine hD.trans ?_
  exact_mod_cast this

lemma gamma_eq : Real.log 2 / Real.log 16 = 1 / 4 := by
  have h : Real.log 16 = 4 * Real.log 2 := by
    rw [show (16 : ℝ) = 2 ^ 4 by norm_num, Real.log_pow]; norm_num
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  rw [h]; field_simp

end PartsIII

section Tables

/-- The live-parent predicate on `Z/9` representatives. -/
def LiveP (e a : ZMod (3 ^ 2)) : Prop :=
  red12 a = 2 * red12 e ∧ ∃ c : ZMod (3 ^ 1),
    (∃ q : ZMod (3 ^ 2), 2 * a - e = 3 * q ∧ red12 q = c) ∧ c ≠ 0

instance (e a : ZMod (3 ^ 2)) : Decidable (LiveP e a) := by
  unfold LiveP red12 red; infer_instance

lemma mem_liveSet (eps : ℤ) (a : ZMod (3 ^ 2)) :
    a ∈ liveSet eps ↔ LiveP (eps : ZMod (3 ^ 2)) a := by
  simp only [liveSet, childLabel, Set.mem_ofPred_eq, LiveP, map_intCast]

lemma steerDist_le {eps : ℤ} {a : ZMod (3 ^ 2)} {j : ℕ}
    (h : LiveP (eps : ZMod (3 ^ 2)) (2 ^ j * a)) : steerDist eps a ≤ j :=
  Nat.sInf_le ((mem_liveSet eps _).2 h)

lemma steerDist_eq {eps : ℤ} {a : ZMod (3 ^ 2)} {j : ℕ}
    (h : LiveP (eps : ZMod (3 ^ 2)) (2 ^ j * a))
    (hlt : ∀ i < j, ¬ LiveP (eps : ZMod (3 ^ 2)) (2 ^ i * a)) : steerDist eps a = j := by
  apply le_antisymm (steerDist_le h)
  have hne : {j : ℕ | 2 ^ j * a ∈ liveSet eps}.Nonempty := ⟨j, (mem_liveSet eps _).2 h⟩
  have hm := Nat.sInf_mem hne
  by_contra hc
  exact hlt _ (not_le.1 hc) ((mem_liveSet eps _).1 hm)

lemma live_reach (e a : ZMod (3 ^ 2)) (he : red12 e ≠ 0) (ha : red12 a ≠ 0) :
    ∃ j < 4, LiveP e (2 ^ j * a) := by
  revert e a
  unfold red12 red
  decide +kernel

lemma live_far (e : ZMod (3 ^ 2)) (he : red12 e ≠ 0) :
    ∃ a : ZMod (3 ^ 2), red12 a ≠ 0 ∧ ∀ j < 3, ¬ LiveP e (2 ^ j * a) := by
  revert e
  unfold red12 red
  decide +kernel

lemma steering_radius : SteeringRadius := by
  intro eps heps
  have he := eps_unit heps
  refine ⟨fun a ha => ?_, ?_⟩
  · obtain ⟨j, hj, hl⟩ := live_reach _ a he ha
    exact (steerDist_le hl).trans (by omega)
  · obtain ⟨a, ha, hfar⟩ := live_far _ he
    obtain ⟨j, hj, hl⟩ := live_reach _ a he ha
    refine ⟨a, ha, le_antisymm ((steerDist_le hl).trans (by omega)) ?_⟩
    have hne : {j : ℕ | 2 ^ j * a ∈ liveSet eps}.Nonempty := ⟨j, (mem_liveSet eps _).2 hl⟩
    have hm := (mem_liveSet eps _).1 (Nat.sInf_mem hne)
    by_contra hc
    exact hfar _ (not_le.1 hc) hm

lemma live_neg (a : ZMod (3 ^ 2)) : LiveP (-1) a ↔ LiveP 1 (-a) := by
  revert a
  decide +kernel

lemma live_near_one (a : ZMod (3 ^ 2)) (ha : red12 a ≠ 0) (h7 : a ≠ 7) :
    ∃ j < 3, LiveP 1 (2 ^ j * a) := by
  revert a
  unfold red12 red
  decide +kernel

lemma live_near_neg (a : ZMod (3 ^ 2)) (ha : red12 a ≠ 0) (h2 : a ≠ 2) :
    ∃ j < 3, LiveP (-1) (2 ^ j * a) := by
  revert a
  unfold red12 red
  decide +kernel

lemma doubling_cycle : DoublingCycle := by
  unfold DoublingCycle red12 red
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [orderOf_eq_iff (by norm_num)]
    decide +kernel
  · ext a
    simp only [Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
    revert a
    decide +kernel
  all_goals decide +kernel

lemma tables_pos : ({a : ZMod (3 ^ 2) | red12 a ≠ 0 ∧ red12 a = 2 * ((1 : ℤ) : ZMod (3 ^ 1))} =
      {2, 5, 8} ∧
    (∀ c, childLabel 1 2 c ↔ c = 1) ∧ (∀ c, childLabel 1 5 c ↔ c = 0) ∧
    (∀ c, childLabel 1 8 c ↔ c = 2) ∧ liveSet 1 = {2, 8}) := by
  unfold childLabel red12 red
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · ext a
    simp only [Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
    revert a
    decide +kernel
  all_goals first
    | (intro c; revert c; decide +kernel)
    | skip
  ext a
  rw [mem_liveSet]
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  revert a
  unfold LiveP
  decide +kernel

lemma tables_neg : ({a : ZMod (3 ^ 2) | red12 a ≠ 0 ∧ red12 a = 2 * ((-1 : ℤ) : ZMod (3 ^ 1))} =
      {1, 4, 7} ∧
    (∀ c, childLabel (-1) 1 c ↔ c = 1) ∧ (∀ c, childLabel (-1) 4 c ↔ c = 0) ∧
    (∀ c, childLabel (-1) 7 c ↔ c = 2) ∧ liveSet (-1) = {1, 7}) := by
  unfold childLabel red12 red
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · ext a
    simp only [Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
    revert a
    decide +kernel
  all_goals first
    | (intro c; revert c; decide +kernel)
    | skip
  ext a
  rw [mem_liveSet]
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  revert a
  unfold LiveP
  decide +kernel

lemma liveSet_neg : liveSet (-1) = (fun a => -a) '' liveSet 1 := by
  ext a
  simp only [Set.mem_image, mem_liveSet]
  constructor
  · intro h
    refine ⟨-a, ?_, neg_neg a⟩
    have := (live_neg a).1 (by simpa using h)
    simpa using this
  · rintro ⟨b, hb, rfl⟩
    have := (live_neg (-b)).2 (by simpa using hb)
    simpa using this

lemma steerDist_neg (a : ZMod (3 ^ 2)) : steerDist (-1) a = steerDist 1 (-a) := by
  unfold steerDist
  congr 1
  ext j
  simp only [Set.mem_ofPred_eq, mem_liveSet]
  have h := live_neg (2 ^ j * a)
  have e : -(2 ^ j * a) = 2 ^ j * -a := by ring
  rw [e] at h
  simpa using h

lemma steerDist_one_seven : steerDist 1 7 = 3 := by
  apply steerDist_eq
  · simpa using (by decide +kernel : LiveP 1 (2 ^ 3 * 7))
  · intro i hi
    have key : ∀ i : Fin 3, ¬ LiveP 1 (2 ^ (i : ℕ) * 7) := by decide +kernel
    simpa using key ⟨i, hi⟩

lemma steerDist_one_le (a : ZMod (3 ^ 2)) (ha : red12 a ≠ 0) (h7 : a ≠ 7) :
    steerDist 1 a ≤ 2 := by
  obtain ⟨j, hj, hl⟩ := live_near_one a ha h7
  have := steerDist_le (eps := 1) (a := a) (j := j) (by simpa using hl)
  omega

lemma steerDist_neg_le (a : ZMod (3 ^ 2)) (ha : red12 a ≠ 0) (h2 : a ≠ 2) :
    steerDist (-1) a ≤ 2 := by
  obtain ⟨j, hj, hl⟩ := live_near_neg a ha h2
  have := steerDist_le (eps := -1) (a := a) (j := j) (by simpa using hl)
  omega

lemma steering_tables : SteeringTables := by
  refine ⟨tables_pos, tables_neg, liveSet_neg, steerDist_neg, ⟨steerDist_one_seven, ?_⟩, ⟨?_, ?_⟩⟩
  · exact fun a ha h7 => steerDist_one_le a ha h7
  · rw [steerDist_neg]
    have : (-2 : ZMod (3 ^ 2)) = 7 := by decide
    rw [this]; exact steerDist_one_seven
  · intro a ha h2
    exact steerDist_neg_le a ha h2

end Tables

section Apps

lemma sys_iter {b : ZMod (2 ^ 1) → ℤ} (S : ParitySystem ↥pointSet)
    (hS : IsSystemOf pointSet 1 b S) (m : ℕ) (x : ↥pointSet) :
    ((S.T^[m] x : ↥pointSet) : ℕ) = (Tb 1 b)^[m] (x : ℕ) := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hS.1, ← ih]

lemma reachSet_finite (T : ℕ → ℕ) (u : ℕ) (x : ℝ) : (reachSet T u x).Finite := by
  refine (Set.finite_Icc 0 ⌈x⌉₊).subset (fun n hn => ⟨Nat.zero_le _, ?_⟩)
  have : (n : ℝ) ≤ (⌈x⌉₊ : ℝ) := hn.2.1.trans (Nat.le_ceil x)
  exact_mod_cast this

lemma reachFloor_of {b : ZMod (2 ^ 1) → ℤ} (S : ParitySystem ↥pointSet)
    (hS : IsSystemOf pointSet 1 b S) (hC : S.C1 = 1) {eps : ℤ} (heps : ¬ (3 : ℤ) ∣ eps)
    (hL : IsLabeling S eps 2 natLam) (u0 : ℕ) (hu : 1 ≤ u0) (hnp : NonPeriodic (Tb 1 b) u0)
    (hl : ((u0 : ℕ) : ZMod (3 ^ 1)) ≠ 0) (st : ℝ) (hst : st = u0 + 2) :
    ReachFloor (Tb 1 b) u0 st := by
  intro x hx
  set u : ↥pointSet := ⟨u0, hu⟩ with hu_def
  have hnp' : NonPeriodic S.T u := by
    intro m hm h
    apply hnp m hm
    have := congrArg Subtype.val h
    rwa [sys_iter S hS] at this
  have hs : sTilde S u = st := by
    unfold sTilde
    rw [hS.2.1, hC, hst]
    simp [u]
  have h1 := part_i_floor ↥pointSet S eps natLam heps hL u hnp' hl x (by rw [hs]; exact hx)
  rw [hs] at h1
  refine h1.trans ?_
  have hfin := reachSet_finite (Tb 1 b) u0 x
  have hsub : (Subtype.val '' {z : ↥pointSet | z ∈ ancestors S.T u ∧ (S.s z : ℝ) ≤ x}) ⊆
      reachSet (Tb 1 b) u0 x := by
    rintro _ ⟨z, ⟨⟨m, hm⟩, hz⟩, rfl⟩
    refine ⟨z.2, ?_, m, ?_⟩
    · rw [hS.2.1] at hz; exact hz
    · have := congrArg Subtype.val hm
      rwa [sys_iter S hS] at this
  have h2 := Set.ncard_le_ncard hsub hfin
  rw [Set.ncard_image_of_injective _ Subtype.val_injective] at h2
  exact_mod_cast h2

lemma reachFloor_mono {T : ℕ → ℕ} {u u' : ℕ} {st : ℝ}
    (h : ∀ n : ℕ, (∃ m : ℕ, T^[m] n = u) → ∃ m : ℕ, T^[m] n = u')
    (hF : ReachFloor T u st) : ReachFloor T u' st := by
  intro x hx
  refine (hF x hx).trans ?_
  have hsub : reachSet T u x ⊆ reachSet T u' x := fun n hn =>
    ⟨hn.1, hn.2.1, h n hn.2.2⟩
  exact_mod_cast Set.ncard_le_ncard hsub (reachSet_finite T u' x)

lemma iter_mem_of_closed (T : ℕ → ℕ) (l : List ℕ) (hcl : ∀ y ∈ l, T y ∈ l) {x : ℕ}
    (hx : x ∈ l) (m : ℕ) : T^[m] x ∈ l := by
  induction m with
  | zero => exact hx
  | succ m ih => rw [Function.iterate_succ_apply']; exact hcl _ ih

lemma nonPeriodic_of_closed (T : ℕ → ℕ) (l : List ℕ) (hcl : ∀ y ∈ l, T y ∈ l) (u0 : ℕ)
    (hT : T u0 ∈ l) (hu : u0 ∉ l) : NonPeriodic T u0 := by
  intro m hm h
  apply hu
  obtain ⟨k, rfl⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
  rw [← h, Function.iterate_succ_apply]
  exact iter_mem_of_closed T l hcl hT k

lemma basin_of (T : ℕ → ℕ) (u : ℕ) (l : List ℕ) (hT : T u ∈ l) : Basin T u l := by
  rintro n ⟨m, hm⟩
  exact ⟨m + 1, by rw [Function.iterate_succ_apply', hm]; exact hT⟩

lemma Tb_one (n : ℕ) : Tb 1 (fun _ => (1 : ℤ)) n = collatzT n := by
  unfold Tb stepZ collatzT
  beta_reduce
  split_ifs <;> omega

lemma levelM_one : LevelM 1 (fun _ => (1 : ℤ)) := by
  refine ⟨le_refl _, fun _ _ => ⟨0, by norm_num⟩, ?_, fun h => absurd h (by norm_num)⟩
  intro n hn
  unfold stepZ
  beta_reduce
  split_ifs <;> omega

lemma maxOff_one : maxOff 1 (fun _ => (1 : ℤ)) = 1 := by
  unfold maxOff
  decide +kernel

lemma maxOff_neg : maxOff 1 (fun _ => (-1 : ℤ)) = 1 := by
  unfold maxOff
  decide +kernel

lemma exists_sys_one : ∃ S : ParitySystem ↥pointSet,
    IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S ∧ S.C1 = 1 := by
  obtain ⟨S, hS, -, hC, -⟩ := Collatz.L33.part_a 1 _ levelM_one
  refine ⟨S, hS, ?_⟩
  rw [hC, maxOff_one]; norm_num

lemma exists_sys_neg : ∃ S : ParitySystem ↥pointSet,
    IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S ∧ S.C1 = 1 := by
  obtain ⟨S, hS, -, hC, -⟩ := Collatz.L33.part_a 1 _ levelM_tminus
  refine ⟨S, hS, ?_⟩
  rw [hC, maxOff_neg]; norm_num

lemma labeling_one (S : ParitySystem ↥pointSet) (hS : IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S) :
    IsLabeling S 1 2 natLam :=
  ((Collatz.L96.claim.2.2.2.2.2.1.2 S hS).1 2 (by norm_num)).1

lemma labeling_neg (S : ParitySystem ↥pointSet) (hS : IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S) :
    IsLabeling S (-1) 2 natLam :=
  ((Collatz.L96.claim.2.2.2.2.2.2.1.2 S hS).1 2 (by norm_num)).1

lemma tb_one_eq : Tb 1 (fun _ => (1 : ℤ)) = collatzT := funext Tb_one

lemma nonPeriodic_eight : NonPeriodic collatzT 8 :=
  nonPeriodic_of_closed collatzT [1, 2, 4] (by decide +kernel) 8 (by decide +kernel)
    (by decide +kernel)

lemma part_iii_pos : ((∀ n : ℕ, Tb 1 (fun _ => (1 : ℤ)) n = collatzT n) ∧
    (∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S ∧ S.C1 = 1) ∧
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S → S.C1 = 1 →
      IsLabeling S 1 2 natLam ∧ NonPeriodic collatzT 8 ∧
      ((8 : ℕ) : ZMod (3 ^ 1)) ≠ 0 ∧
      ReachFloor collatzT 8 10 ∧ ReachFloor collatzT 1 10) := by
  refine ⟨Tb_one, exists_sys_one, fun S hS hC => ?_⟩
  have h8 : ReachFloor collatzT 8 10 := by
    have := reachFloor_of S hS hC (eps := 1) (by norm_num) (labeling_one S hS) 8
      (by norm_num) (by rw [tb_one_eq]; exact nonPeriodic_eight) (by decide) 10 (by norm_num)
    rwa [tb_one_eq] at this
  refine ⟨labeling_one S hS, nonPeriodic_eight, by decide, h8, ?_⟩
  refine reachFloor_mono (fun n hn => ?_) h8
  obtain ⟨m, hm⟩ := hn
  exact ⟨3 + m, by rw [Function.iterate_add_apply, hm]; decide +kernel⟩

lemma tminus_floors : TminusFloors := by
  obtain ⟨S, hS, hC⟩ := exists_sys_neg
  have hl := labeling_neg S hS
  have hn : ¬ (3 : ℤ) ∣ (-1) := by norm_num
  have hcl1 : ∀ y ∈ [1], Collatz.L33.Tm y ∈ [1] := closed1
  have hcl5 : ∀ y ∈ [5, 7, 10], Collatz.L33.Tm y ∈ [5, 7, 10] := closed5
  have hcl17 : ∀ y ∈ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34],
      Collatz.L33.Tm y ∈ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] := closed17
  have t2 : Tb 1 (fun _ => (-1 : ℤ)) 2 = 1 := by unfold Tb stepZ; decide +kernel
  have t14 : Tb 1 (fun _ => (-1 : ℤ)) 14 = 7 := by unfold Tb stepZ; decide +kernel
  have t50 : Tb 1 (fun _ => (-1 : ℤ)) 50 = 25 := by unfold Tb stepZ; decide +kernel
  have n2 : NonPeriodic (Tb 1 (fun _ => (-1 : ℤ))) 2 :=
    nonPeriodic_of_closed _ [1] hcl1 2 (by change Tb 1 (fun _ => (-1 : ℤ)) 2 ∈ _; rw [t2]; simp) (by decide)
  have n14 : NonPeriodic (Tb 1 (fun _ => (-1 : ℤ))) 14 :=
    nonPeriodic_of_closed _ [5, 7, 10] hcl5 14 (by change Tb 1 (fun _ => (-1 : ℤ)) 14 ∈ _; rw [t14]; simp) (by decide)
  have n50 : NonPeriodic (Tb 1 (fun _ => (-1 : ℤ))) 50 :=
    nonPeriodic_of_closed _ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] hcl17 50
      (by change Tb 1 (fun _ => (-1 : ℤ)) 50 ∈ _; rw [t50]; simp) (by decide)
  refine ⟨reachFloor_of S hS hC hn hl 2 (by norm_num) n2 (by decide) 4 (by norm_num),
    reachFloor_of S hS hC hn hl 14 (by norm_num) n14 (by decide) 16 (by norm_num),
    reachFloor_of S hS hC hn hl 50 (by norm_num) n50 (by decide) 52 (by norm_num),
    basin_of _ 2 [1] (by change Tb 1 (fun _ => (-1 : ℤ)) 2 ∈ _; rw [t2]; simp), basin_of _ 14 [5, 7, 10] (by change Tb 1 (fun _ => (-1 : ℤ)) 14 ∈ _; rw [t14]; simp),
    basin_of _ 50 _ (by change Tb 1 (fun _ => (-1 : ℤ)) 50 ∈ _; rw [t50]; simp)⟩

lemma part_iii_neg : ((∃ S : ParitySystem ↥pointSet,
      IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S ∧ S.C1 = 1) ∧
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S → S.C1 = 1 →
      IsLabeling S (-1) 2 natLam ∧
      NonPeriodic (Tb 1 (fun _ => (-1 : ℤ))) 2 ∧
      NonPeriodic (Tb 1 (fun _ => (-1 : ℤ))) 14 ∧
      NonPeriodic (Tb 1 (fun _ => (-1 : ℤ))) 50 ∧
      ((2 : ℕ) : ZMod (3 ^ 1)) ≠ 0 ∧ ((14 : ℕ) : ZMod (3 ^ 1)) ≠ 0 ∧
      ((50 : ℕ) : ZMod (3 ^ 1)) ≠ 0 ∧
      2 ∉ [1] ∧ 14 ∉ [5, 7, 10] ∧ 50 ∉ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] ∧
      Tb 1 (fun _ => (-1 : ℤ)) 2 = 1 ∧ Tb 1 (fun _ => (-1 : ℤ)) 14 = 7 ∧
      Tb 1 (fun _ => (-1 : ℤ)) 50 = 25 ∧
      TminusFloors) := by
  refine ⟨exists_sys_neg, fun S hS _ => ?_⟩
  have hcl1 : ∀ y ∈ [1], Collatz.L33.Tm y ∈ [1] := closed1
  have hcl5 : ∀ y ∈ [5, 7, 10], Collatz.L33.Tm y ∈ [5, 7, 10] := closed5
  have hcl17 : ∀ y ∈ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34],
      Collatz.L33.Tm y ∈ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] := closed17
  have t2 : Tb 1 (fun _ => (-1 : ℤ)) 2 = 1 := by unfold Tb stepZ; decide +kernel
  have t14 : Tb 1 (fun _ => (-1 : ℤ)) 14 = 7 := by unfold Tb stepZ; decide +kernel
  have t50 : Tb 1 (fun _ => (-1 : ℤ)) 50 = 25 := by unfold Tb stepZ; decide +kernel
  exact ⟨labeling_neg S hS,
    nonPeriodic_of_closed _ [1] hcl1 2 (by change Tb 1 (fun _ => (-1 : ℤ)) 2 ∈ _; rw [t2]; simp) (by decide),
    nonPeriodic_of_closed _ [5, 7, 10] hcl5 14 (by change Tb 1 (fun _ => (-1 : ℤ)) 14 ∈ _; rw [t14]; simp) (by decide),
    nonPeriodic_of_closed _ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] hcl17 50
      (by change Tb 1 (fun _ => (-1 : ℤ)) 50 ∈ _; rw [t50]; simp) (by decide),
    by decide, by decide, by decide, by decide, by decide, by decide, t2, t14, t50,
    tminus_floors⟩

lemma tminus_cycle_data (S : ParitySystem ↥pointSet)
    (hS : IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S) :
    (∃ x : Fin 3 → ↥pointSet, (∀ i, IsPeriodicPt S.T (x i)) ∧
      ∀ i j, i ≠ j → ∀ m : ℕ, S.T^[m] (x i) ≠ x j) ∧
    ¬ UniqueCycle S ∧ (∃ x : ↥pointSet, IsPeriodicPt S.T x ∧ (x : ℕ) ≠ 1) := by
  set x : Fin 3 → ↥pointSet :=
    ![pt 1 (by norm_num), pt 5 (by norm_num), pt 17 (by norm_num)] with hx
  have hper : ∀ i, IsPeriodicPt S.T (x i) := by
    intro i
    fin_cases i
    · refine ⟨1, le_refl _, Subtype.ext ?_⟩
      rw [sys_iter S hS]
      change Collatz.L33.Tm^[1] 1 = 1
      unfold Collatz.L33.Tm Tb stepZ; decide +kernel
    · refine ⟨3, by norm_num, Subtype.ext ?_⟩
      rw [sys_iter S hS]
      change Collatz.L33.Tm^[3] 5 = 5
      unfold Collatz.L33.Tm Tb stepZ; decide +kernel
    · refine ⟨11, by norm_num, Subtype.ext ?_⟩
      rw [sys_iter S hS]
      change Collatz.L33.Tm^[11] 17 = 17
      unfold Collatz.L33.Tm Tb stepZ; decide +kernel
  have hdis : ∀ i j, i ≠ j → ∀ m : ℕ, S.T^[m] (x i) ≠ x j := by
    intro i j hij m h
    have h2 : ((S.T^[m] (x i) : ↥pointSet) : ℕ) = (x j : ℕ) := congrArg Subtype.val h
    rw [sys_iter S hS] at h2
    fin_cases i <;> fin_cases j
    · exact hij rfl
    · exact Collatz.L33.orbit_ne Collatz.L33.closed1 (x := 1) (y := 5) (by simp) (by simp) m h2
    · exact Collatz.L33.orbit_ne Collatz.L33.closed1 (x := 1) (y := 17) (by simp) (by simp) m h2
    · exact Collatz.L33.orbit_ne Collatz.L33.closed5 (x := 5) (y := 1) (by simp) (by simp) m h2
    · exact hij rfl
    · exact Collatz.L33.orbit_ne Collatz.L33.closed5 (x := 5) (y := 17) (by simp) (by simp) m h2
    · exact Collatz.L33.orbit_ne Collatz.L33.closed17 (x := 17) (y := 1) (by simp) (by simp) m h2
    · exact Collatz.L33.orbit_ne Collatz.L33.closed17 (x := 17) (y := 5) (by simp) (by simp) m h2
    · exact hij rfl
  refine ⟨⟨x, hper, hdis⟩, ?_, x 1, hper 1, by simp [hx, pt]⟩
  intro hu
  obtain ⟨m, hm⟩ := hu (x 0) (x 1) (hper 0) (hper 1)
  exact hdis 0 1 (by decide) m hm

lemma no_go : ∀ (eps : ℤ) (K : ℕ∞) (Q : ∀ X : Type, ParitySystem X → Prop),
    ¬ (3 : ℤ) ∣ eps → 1 ≤ K → (∀ (X : Type) (S : ParitySystem X), BX S eps K → Q X S) →
    NoGoWitness Q eps K := by
  intro eps K Q heps hK hQ
  obtain ⟨S, hS, hC⟩ := exists_sys_neg
  have hBX : BX S eps K := ((Collatz.L96.claim.2.2.2.2.2.2.1.2 S hS).1 K hK).2 eps heps
  obtain ⟨hp, hu, hq⟩ := tminus_cycle_data S hS
  exact ⟨S, hS, hC, hBX, hQ _ S hBX, hp, hu, hq, tminus_floors⟩

end Apps

/-- **L97, kernel proof.** -/
theorem claim : statement :=
  ⟨part_i_floor, ⟨part_ii_floor, gamma_eq, doubling_cycle, steering_radius⟩,
    ⟨part_iii_pos, part_iii_neg⟩, ⟨steering_tables, no_go⟩⟩

end Collatz.L97
