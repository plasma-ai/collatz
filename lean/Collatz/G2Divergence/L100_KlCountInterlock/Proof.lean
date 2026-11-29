/-
Collatz/G2Divergence/L100_KlCountInterlock/Proof.lean -- proof of claim L100.

Wiki claim: wiki/theory/g2_divergence/kl/L100_kl_count_interlock (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Lemma GT (`gt_floor`): two windows over L97(i), `16^(1/4) = 2` making both
  constants exact; the grade subsumption `(x/s)^(1/4) ≥ (x/s)^(9/40)`
  (`gt_floor_grade`); the self-witness case (`self_floor`).
* The cycle witness (`periodic_anc`, `nonPeriodic_of_eq`, `exists_orbit_min`):
  a point `w ≠ m` with `T w = T m` for a periodic `m` is non-periodic, and lies
  in the ancestry of every point of the cycle of `m`.
* S_W (`track_periodic`): on a track, a periodic root has odd orbit-minimal
  index `m`; the witness is the track image of `3 m + 1`, with the integer ratio
  certificate `φ(3 m + 1) + 8 ≤ 16 φ(m)` per track; non-periodic roots are the
  self-witness case (`sw_klcount`).
* T and T_minus (`sys_klcount`): the same witness `w = 2 T(m) = 3 m + eps`, with
  `C1` normalised to `1` by passing to L97's member with the same maps.
* The verdict: L99's compliance, L49's density bound, and the semantic no-go.
-/
import Collatz.G2Divergence.L100_KlCountInterlock.Statement
import Collatz.G2Divergence.L49_TwoTrackWitness.Proof
import Collatz.G2Divergence.L96_BackwardPackageBx.Proof
import Collatz.G2Divergence.L97_BackwardTreeFloor.Proof
import Collatz.G2Divergence.L99_SwFullPackage.Proof

namespace Collatz.L100

open Collatz.L32 Collatz.L33 Collatz.L49 Collatz.L96 Collatz.L97 Collatz.L99

/-! ### Lemma GT -/

lemma sixteen_rpow : (16 : ℝ) ^ (1 / 4 : ℝ) = 2 := by
  have : (16 : ℝ) = 2 ^ (4 : ℝ) := by norm_num
  rw [this, ← Real.rpow_mul (by norm_num)]
  norm_num

lemma count_finite' {X : Type} (S : ParitySystem X) (u : X) (x : ℝ) :
    {v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.Finite := by
  apply (count_finite S ⌈x⌉₊).subset
  intro z hz
  show S.s z ≤ ⌈x⌉₊
  have : (S.s z : ℝ) ≤ (⌈x⌉₊ : ℝ) := hz.2.trans (Nat.le_ceil x)
  exact_mod_cast this

theorem gt_floor {X : Type} (S : ParitySystem X) {eps : ℤ} {lam : Labels X}
    (heps : ¬ (3 : ℤ) ∣ eps) (hL : IsLabeling S eps 2 lam) {u w : X}
    (hw : w ∈ ancestors S.T u) (hnp : NonPeriodic S.T w) (hl : lam 1 w ≠ 0)
    (hs : sTilde S w ≤ 16 * (S.s u : ℝ)) (x : ℝ) (hx : (S.s u : ℝ) ≤ x) :
    (1 / 4 : ℝ) * (x / (S.s u : ℝ)) ^ (1 / 4 : ℝ) ≤
      ({v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ) := by
  have hsu : (0 : ℝ) < S.s u := by exact_mod_cast S.s_pos u
  have hC := S.C1_ge
  have hst : 0 < sTilde S w := by unfold sTilde; positivity
  have hfin := count_finite' S u x
  by_cases hwin : x < sTilde S w
  · -- window 1: the root itself
    have hone : (1 : ℝ) ≤ ({v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ) := by
      have hmem : u ∈ {v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x} := ⟨⟨0, rfl⟩, hx⟩
      have := (Set.ncard_pos hfin).2 ⟨u, hmem⟩
      exact_mod_cast this
    have hx0 : 0 ≤ x := le_trans hsu.le hx
    have h1 : (x / (S.s u : ℝ)) ^ (1 / 4 : ℝ) ≤ (16 : ℝ) ^ (1 / 4 : ℝ) := by
      apply Real.rpow_le_rpow (by positivity) _ (by norm_num)
      rw [div_le_iff₀ hsu]
      linarith
    rw [sixteen_rpow] at h1
    linarith
  · -- window 2: the engine at `w`
    have hwin := not_lt.1 hwin
    have hE := L97.claim.1 X S eps lam heps hL w hnp hl x hwin
    have hsub : {z : X | z ∈ ancestors S.T w ∧ (S.s z : ℝ) ≤ x} ⊆
        {v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x} := by
      rintro z ⟨⟨a, ha⟩, hz⟩
      obtain ⟨b, hb⟩ := hw
      refine ⟨⟨b + a, ?_⟩, hz⟩
      rw [Function.iterate_add_apply, ha, hb]
    have hcard := Set.ncard_le_ncard hsub hfin
    have hcard' : (({z : X | z ∈ ancestors S.T w ∧ (S.s z : ℝ) ≤ x}.ncard : ℕ) : ℝ) ≤
        ({v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ) := by exact_mod_cast hcard
    have hx0 : 0 ≤ x := le_trans hsu.le hx
    have hr : (x / (S.s u : ℝ) / 16) ≤ x / sTilde S w := by
      rw [div_div, div_le_div_iff₀ (by positivity) hst]
      nlinarith
    have h2 : (x / (S.s u : ℝ) / 16) ^ (1 / 4 : ℝ) ≤ (x / sTilde S w) ^ (1 / 4 : ℝ) :=
      Real.rpow_le_rpow (by positivity) hr (by norm_num)
    have hx1 : 0 ≤ x / (S.s u : ℝ) := by positivity
    rw [Real.div_rpow hx1 (by norm_num), sixteen_rpow] at h2
    linarith

theorem rpow_grade {r : ℝ} (hr : 1 ≤ r) : r ^ (9 / 40 : ℝ) ≤ r ^ (1 / 4 : ℝ) :=
  Real.rpow_le_rpow_of_exponent_le hr (by norm_num)

theorem gt_floor_grade {X : Type} (S : ParitySystem X) {eps : ℤ} {lam : Labels X}
    (heps : ¬ (3 : ℤ) ∣ eps) (hL : IsLabeling S eps 2 lam) {u w : X}
    (hw : w ∈ ancestors S.T u) (hnp : NonPeriodic S.T w) (hl : lam 1 w ≠ 0)
    (hs : sTilde S w ≤ 16 * (S.s u : ℝ)) (x : ℝ) (hx : (S.s u : ℝ) ≤ x) :
    (1 / 4 : ℝ) * (x / (S.s u : ℝ)) ^ (9 / 40 : ℝ) ≤
      ({v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ) := by
  have hsu : (0 : ℝ) < S.s u := by exact_mod_cast S.s_pos u
  have h1 : 1 ≤ x / (S.s u : ℝ) := by rw [le_div_iff₀ hsu]; linarith
  have h2 := rpow_grade h1
  linarith [gt_floor S heps hL hw hnp hl hs x hx]

theorem self_floor {X : Type} (S : ParitySystem X) {eps : ℤ} {lam : Labels X}
    (heps : ¬ (3 : ℤ) ∣ eps) (hL : IsLabeling S eps 2 lam) (hC : S.C1 ≤ 7) {u : X}
    (hnp : NonPeriodic S.T u) (hl : lam 1 u ≠ 0) (x : ℝ) (hx : (S.s u : ℝ) ≤ x) :
    (1 / 4 : ℝ) * (x / (S.s u : ℝ)) ^ (1 / 4 : ℝ) ≤
      ({v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ) := by
  have h1 : (1 : ℝ) ≤ S.s u := by exact_mod_cast S.s_pos u
  refine gt_floor S heps hL (u := u) (w := u) ⟨0, rfl⟩ hnp hl ?_ x hx
  unfold sTilde
  linarith

/-! ### The cycle witness -/

lemma exists_orbit_min {X : Type} (T : X → X) (f : X → ℕ) (u : X) :
    ∃ k : ℕ, ∀ j : ℕ, f (T^[k] u) ≤ f (T^[j] u) := by
  classical
  have h : ∃ n, ∃ j, f (T^[j] u) = n := ⟨_, 0, rfl⟩
  obtain ⟨j0, hj0⟩ := Nat.find_spec h
  refine ⟨j0, fun j => ?_⟩
  rw [hj0]
  exact Nat.find_min' h ⟨j, rfl⟩

lemma periodic_anc {X : Type} (T : X → X) {u m w : X} {p a : ℕ} (hp : 1 ≤ p)
    (hu : T^[p] u = u) (hm : T^[a] u = m) (hw : T w = T m) : ∃ b, T^[b] w = u := by
  have h1 : T^[p * (a + 1)] u = u :=
    Function.IsPeriodicPt.mul_const (show Function.IsPeriodicPt T p u from hu) (a + 1)
  have h2 : 1 * (a + 1) ≤ p * (a + 1) := Nat.mul_le_mul_right _ hp
  obtain ⟨c, hc⟩ : ∃ c, p * (a + 1) = c + 1 + a := ⟨p * (a + 1) - a - 1, by omega⟩
  refine ⟨c + 1, ?_⟩
  calc T^[c + 1] w = T^[c] (T w) := Function.iterate_succ_apply _ _ _
    _ = T^[c] (T m) := by rw [hw]
    _ = T^[c + 1] m := (Function.iterate_succ_apply _ _ _).symm
    _ = T^[c + 1] (T^[a] u) := by rw [hm]
    _ = T^[c + 1 + a] u := (Function.iterate_add_apply _ _ _ _).symm
    _ = T^[p * (a + 1)] u := by rw [hc]
    _ = u := h1

lemma nonPeriodic_of_eq {X : Type} (T : X → X) {m w : X} {p : ℕ} (hp : 1 ≤ p)
    (hm : T^[p] m = m) (hw : T w = T m) (hne : w ≠ m) : NonPeriodic T w := by
  intro q hq hwq
  have h1 : T^[q * p] w = w :=
    Function.IsPeriodicPt.mul_const (show Function.IsPeriodicPt T q w from hwq) p
  have h2 : T^[q * p] m = m :=
    Function.IsPeriodicPt.const_mul (show Function.IsPeriodicPt T p m from hm) q
  have h3 : 1 * 1 ≤ q * p := Nat.mul_le_mul hq hp
  obtain ⟨c, hc⟩ : ∃ c, q * p = c + 1 := ⟨q * p - 1, by omega⟩
  apply hne
  calc w = T^[q * p] w := h1.symm
    _ = T^[c + 1] w := by rw [hc]
    _ = T^[c] (T w) := Function.iterate_succ_apply _ _ _
    _ = T^[c] (T m) := by rw [hw]
    _ = T^[c + 1] m := (Function.iterate_succ_apply _ _ _).symm
    _ = T^[q * p] m := by rw [hc]
    _ = m := h2

lemma collatz_nat_odd_min {m : ℕ} (hm : 1 ≤ m) (hmin : m ≤ collatzT m) : m % 2 = 1 := by
  by_contra h
  have : collatzT m = m / 2 := by unfold collatzT; simp [show m % 2 = 0 by omega]
  omega

lemma collatzT_three_mul_add_one {m : ℕ} (hm : m % 2 = 1) :
    collatzT (3 * m + 1) = collatzT m := by
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a + 1 := ⟨m / 2, by omega⟩
  have h1 : 3 * (2 * a + 1) + 1 = 2 * (3 * a + 2) := by ring
  rw [h1, collatzT_even, collatzT_odd]

lemma natCast_ne_zero_three {n : ℕ} (h : ¬ 3 ∣ n) : ((n : ℕ) : ZMod (3 ^ 1)) ≠ 0 := by
  intro h0
  have := (ZMod.natCast_eq_zero_iff n (3 ^ 1)).1 h0
  exact h (by simpa using this)

/-! ### S_W on a track -/

lemma iterT {S : ParitySystem ℕ+} {φ : ℕ → ℕ} {ix : ℕ+ → ℕ} (t : Tr S φ ix) (k : ℕ) :
    ∀ (y : ℕ+) (n : ℕ), 1 ≤ n → (y : ℕ) = φ n →
      ((S.T^[k] y : ℕ+) : ℕ) = φ (collatzT^[k] n) := by
  induction k with
  | zero => intro y n _ h; simpa using h
  | succ k ih =>
    intro y n hn h
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    exact t.T_eq _ _ (iter_collatzT_pos hn k) (ih y n hn h)

theorem track_periodic {S : ParitySystem ℕ+} {eps : ℤ} {lam : Labels ℕ+}
    (heps : ¬ (3 : ℤ) ∣ eps) (hL : IsLabeling S eps 2 lam) {φ : ℕ → ℕ} {ix : ℕ+ → ℕ}
    (t : Tr S φ ix) (hmono : StrictMono φ)
    (hlab : ∀ (x : ℕ+) (n : ℕ), (x : ℕ) = φ n → lam 1 x = (n : ZMod (3 ^ 1)))
    (hs : S.s = fun x : ℕ+ => (x : ℕ)) (hC : S.C1 = 4)
    (hsz : ∀ m : ℕ, 1 ≤ m → φ (3 * m + 1) + 8 ≤ 16 * φ m)
    {u : ℕ+} {n0 : ℕ} (hn0 : 1 ≤ n0) (hu : (u : ℕ) = φ n0)
    (hper : ∃ p : ℕ, 1 ≤ p ∧ S.T^[p] u = u) (x : ℝ) (hx : (S.s u : ℝ) ≤ x) :
    (1 / 4 : ℝ) * (x / (S.s u : ℝ)) ^ (1 / 4 : ℝ) ≤
      ({v : ℕ+ | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ) := by
  obtain ⟨p, hp, hpu⟩ := hper
  obtain ⟨k, hk⟩ := exists_orbit_min collatzT id n0
  simp only [id] at hk
  set m := collatzT^[k] n0 with hm_def
  have hm1 : 1 ≤ m := iter_collatzT_pos hn0 k
  have hmn0 : m ≤ n0 := by simpa using hk 0
  have hmodd : m % 2 = 1 := by
    apply collatz_nat_odd_min hm1
    have := hk (k + 1)
    rwa [Function.iterate_succ_apply'] at this
  -- the cycle point `y` and the witness `w`
  set y : ℕ+ := S.T^[k] u with hy_def
  have hy : (y : ℕ) = φ m := iterT t k u n0 hn0 hu
  have hw1 : 1 ≤ 3 * m + 1 := by omega
  set w : ℕ+ := ⟨φ (3 * m + 1), t.pos _ hw1⟩ with hw_def
  have hw : (w : ℕ) = φ (3 * m + 1) := rfl
  have hTw : S.T w = S.T y := by
    apply PNat.eq
    rw [t.T_eq w (3 * m + 1) hw1 hw, t.T_eq y m hm1 hy, collatzT_three_mul_add_one hmodd]
  have hane : w ≠ y := by
    intro h
    have := congrArg PNat.val h
    rw [hw, hy] at this
    have := hmono.injective this
    omega
  have hyper : S.T^[p] y = y := by
    rw [hy_def, ← Function.iterate_add_apply, add_comm, Function.iterate_add_apply, hpu]
  have hanc : w ∈ ancestors S.T u := periodic_anc S.T hp hpu (m := y) rfl hTw
  have hnp : NonPeriodic S.T w := nonPeriodic_of_eq S.T hp hyper hTw hane
  have hl : lam 1 w ≠ 0 := by
    rw [hlab w (3 * m + 1) hw]
    exact natCast_ne_zero_three (by omega)
  have hsT : sTilde S w ≤ 16 * (S.s u : ℝ) := by
    unfold sTilde
    rw [hs, hC]
    have h1 := hsz m hm1
    have h2 : φ m ≤ φ n0 := hmono.monotone hmn0
    have h3 : φ (3 * m + 1) + 8 ≤ 16 * φ n0 := by omega
    have h4 : ((φ (3 * m + 1) + 8 : ℕ) : ℝ) ≤ ((16 * φ n0 : ℕ) : ℝ) := by exact_mod_cast h3
    push_cast at h4
    simp only [hw, hu]
    linarith
  exact gt_floor S heps hL hanc hnp hl hsT x hx

lemma klcount_grade {X : Type} {S : ParitySystem X} {lam : Labels X}
    (h : KLCount S lam (1 / 4) (1 / 4)) : KLCount S lam (9 / 40) (1 / 4) := by
  intro u hu x hx
  have hsu : (0 : ℝ) < S.s u := by exact_mod_cast S.s_pos u
  have h1 : 1 ≤ x / (S.s u : ℝ) := by rw [le_div_iff₀ hsu]; linarith
  have := rpow_grade h1
  have h2 := h u hu x hx
  linarith

lemma indexLabels_unique {φF φG : ℕ → ℕ} (h : Tracks φF φG) {lam lam' : Labels ℕ+}
    (hl : IndexLabels φF φG lam) (hl' : IndexLabels φF φG lam') : lam = lam' := by
  funext k x
  rcases track_cases h x with ⟨n, -, hx⟩ | ⟨n, -, hx⟩
  · rw [(hl k x n).1 hx, (hl' k x n).1 hx]
  · rw [(hl k x n).2 hx, (hl' k x n).2 hx]

theorem sw_klcount {S : ParitySystem ℕ+} (hS : IsTrackSystem fMap5 gMap S) (hC1 : S.C1 = 4)
    {lam : Labels ℕ+} (hlam : IndexLabels fMap5 gMap lam) : KLCount S lam (1 / 4) (1 / 4) := by
  have h : Tracks fMap5 gMap := tracks_g
  have heps : ¬ (3 : ℤ) ∣ 1 := by decide
  obtain ⟨lam', hid', hL'⟩ := index_labeling h hS 2 (by norm_num)
  have hlam' : lam = lam' := indexLabels_unique h hlam hid'
  subst hlam'
  intro u hu x hx
  by_cases hper : ∃ p : ℕ, 1 ≤ p ∧ S.T^[p] u = u
  · rcases track_cases h u with ⟨n, hn, hun⟩ | ⟨n, hn, hun⟩
    · exact track_periodic heps hL' (trF h hS) f5_strictMono
        (fun x n hx => (hlam 1 x n).1 hx) hS.1 hC1
        (fun m _ => by unfold fMap5; omega) hn hun hper x hx
    · exact track_periodic heps hL' (trG h hS) gMap_strictMono
        (fun x n hx => (hlam 1 x n).2 hx) hS.1 hC1
        (fun m _ => by unfold gMap; omega) hn hun hper x hx
  · exact self_floor S heps hL' (by rw [hC1]; norm_num)
      (fun m hm hm' => hper ⟨m, hm, hm'⟩) hu x hx

/-! ### Genuine `T` and `T_minus` -/

theorem sys_klcount_c1 {b : ℤ} (hpm : b = 1 ∨ b = -1) (hL : LevelM 1 (fun _ => b))
    {S : ParitySystem ↥pointSet} (hS : IsSystemOf pointSet 1 (fun _ => b) S) (hC : S.C1 = 1) :
    KLCount S natLam (1 / 4) (1 / 4) := by
  have heps : ¬ (3 : ℤ) ∣ b := by rcases hpm with rfl | rfl <;> omega
  have hlab := labeling_pm1 hL hS hpm 2 (by norm_num)
  intro u hu x hx
  by_cases hper : ∃ p : ℕ, 1 ≤ p ∧ S.T^[p] u = u
  · obtain ⟨p, hp, hpu⟩ := hper
    obtain ⟨k, hk⟩ := exists_orbit_min S.T (fun z : ↥pointSet => (z : ℕ)) u
    set y : ↥pointSet := S.T^[k] u with hy_def
    have hy1 : 1 ≤ (y : ℕ) := y.2
    have hyu : (y : ℕ) ≤ (u : ℕ) := by simpa using hk 0
    have hyodd : (y : ℕ) % 2 = 1 := by
      by_contra h
      have h1 := sys_T_even hL hS y (by omega)
      have h2 := hk (k + 1)
      rw [Function.iterate_succ_apply'] at h2
      change (y : ℕ) ≤ (S.T y : ℕ) at h2
      omega
    have hodd := sys_T_odd hL hS y hyodd
    have hT1 : 1 ≤ (S.T y : ℕ) := (S.T y).2
    have hw1 : 1 ≤ 2 * (S.T y : ℕ) := by omega
    set w : ↥pointSet := ⟨2 * (S.T y : ℕ), hw1⟩ with hw_def
    have hw : (w : ℕ) = 2 * (S.T y : ℕ) := rfl
    have hTw : S.T w = S.T y := by
      apply Subtype.ext
      rw [sys_T_even hL hS w (by rw [hw]; omega), hw]
      omega
    have hwb : (w : ℕ) = 3 * (y : ℕ) + 1 ∨ (w : ℕ) + 1 = 3 * (y : ℕ) := by
      rcases hpm with rfl | rfl <;> [left; right] <;> omega
    have hane : w ≠ y := by
      intro h
      have := congrArg Subtype.val h
      omega
    have hyper : S.T^[p] y = y := by
      rw [hy_def, ← Function.iterate_add_apply, add_comm, Function.iterate_add_apply, hpu]
    have hanc : w ∈ ancestors S.T u := periodic_anc S.T hp hpu (m := y) rfl hTw
    have hnp : NonPeriodic S.T w := nonPeriodic_of_eq S.T hp hyper hTw hane
    have hl : natLam 1 w ≠ 0 := by
      unfold natLam
      exact natCast_ne_zero_three (by omega)
    have hsT : sTilde S w ≤ 16 * (S.s u : ℝ) := by
      unfold sTilde
      rw [hS.2.1, hS.2.1, hC]
      have h3 : (w : ℕ) + 2 ≤ 16 * (u : ℕ) := by omega
      have h4 : (((w : ℕ) + 2 : ℕ) : ℝ) ≤ ((16 * (u : ℕ) : ℕ) : ℝ) := by exact_mod_cast h3
      push_cast at h4
      linarith
    exact gt_floor S heps hlab hanc hnp hl hsT x hx
  · exact self_floor S heps hlab (by rw [hC]; norm_num)
      (fun m hm hm' => hper ⟨m, hm, hm'⟩) hu x hx

lemma klcount_congr {X : Type} {S S' : ParitySystem X} {lam : Labels X} {θ c : ℝ}
    (hT : S.T = S'.T) (hs : S.s = S'.s) : KLCount S lam θ c ↔ KLCount S' lam θ c := by
  unfold KLCount
  rw [hT, hs]

theorem sys_klcount {b : ℤ} (hpm : b = 1 ∨ b = -1) (hL : LevelM 1 (fun _ => b))
    {S : ParitySystem ↥pointSet} (hS : IsSystemOf pointSet 1 (fun _ => b) S) :
    KLCount S natLam (1 / 4) (1 / 4) := by
  obtain ⟨S0, hS0, hC0⟩ : ∃ S0 : ParitySystem ↥pointSet,
      IsSystemOf pointSet 1 (fun _ => b) S0 ∧ S0.C1 = 1 := by
    rcases hpm with rfl | rfl
    · exact exists_sys_one
    · exact exists_sys_neg
  refine (klcount_congr (lam := natLam) ?_ ?_).2 (sys_klcount_c1 hpm hL hS0 hC0)
  · funext x
    exact Subtype.ext ((hS.1 x).trans (hS0.1 x).symm)
  · funext x
    exact (hS.2.1 x).trans (hS0.2.1 x).symm

/-! ### The verdict -/

theorem lowerBd_sw {S : ParitySystem ℕ+} (hS : IsTrackSystem fMap5 gMap S) :
    LowerBd S (1 / 5) := by
  apply lowerBd_of tracks_g hS (1 / 5) 1 (by norm_num) (by norm_num)
  intro N
  rw [f5_ncard]
  have : (N : ℝ) ≤ 5 * ((N / 5 : ℕ) : ℝ) + 4 := by
    exact_mod_cast (by omega : N ≤ 5 * (N / 5) + 4)
  linarith

theorem sw_member (θ c : ℝ) {S : ParitySystem ℕ+} (hS : IsTrackSystem fMap5 gMap S)
    (hud : UniformDiscrepancy S 2)
    (hk : ∀ lam : Labels ℕ+, IndexLabels fMap5 gMap lam → KLCount S lam θ c) :
    KLMember θ c ℕ+ S := by
  have hg : Tracks fMap5 gMap := tracks_g
  obtain ⟨lam, hid, hl⟩ := index_labeling hg hS ⊤ le_top
  exact ⟨⟨fun eps K heps hK => (full_compliance hg hS K hK).2 eps heps, 2, hud⟩, lam, hl,
    hk lam hid⟩

theorem noEmptyOrNull_of (Γ : (X : Type) → ParitySystem X → Prop) {S : ParitySystem ℕ+}
    (hS : IsTrackSystem fMap5 gMap S) (hΓ : Γ ℕ+ S) : NoEmptyOrNull Γ := by
  intro P hP
  have hPS := hP ℕ+ S hΓ
  refine ⟨fun hall => bad_nonempty tracks_g hS (hall ℕ+ S hPS), fun hall => ?_⟩
  rcases hall ℕ+ S hPS with hn | hl
  · exact (lowerBd_sw hS).not_nat_null (by norm_num) hn
  · exact (lowerBd_sw hS).not_log_null (by norm_num) hl

theorem claim : statement := by
  have hg : Tracks fMap5 gMap := tracks_g
  obtain ⟨S, hS, c0, c1, c2, hpos, -, hud⟩ := exists_SW
  have hk : ∀ lam : Labels ℕ+, IndexLabels fMap5 gMap lam →
      KLCount S lam (1 / 4) (1 / 4) := fun lam hlam => sw_klcount hS c1 hlam
  have hk' : ∀ lam : Labels ℕ+, IndexLabels fMap5 gMap lam →
      KLCount S lam (9 / 40) (1 / 4) := fun lam hlam => klcount_grade (hk lam hlam)
  refine ⟨⟨?_, ?_⟩, ⟨⟨S, hS, c0, c1, c2⟩, ?_⟩, ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩, ⟨?_, ?_, ?_⟩⟩
  · intro X S eps lam heps hL u w hw hnp hl hs x hx
    exact ⟨gt_floor S heps hL hw hnp hl hs x hx, gt_floor_grade S heps hL hw hnp hl hs x hx⟩
  · intro X S eps lam heps hL hC u hnp hl x hx
    exact self_floor S heps hL hC hnp hl x hx
  · intro S' hS' _ hC1' _ lam hlam
    exact ⟨sw_klcount hS' hC1' hlam, klcount_grade (sw_klcount hS' hC1' hlam)⟩
  · obtain ⟨S1, hS1, -⟩ := exists_sys_one
    exact ⟨S1, hS1⟩
  · intro S1 hS1
    exact sys_klcount (Or.inl rfl) levelM_one hS1
  · obtain ⟨S1, hS1, -⟩ := exists_sys_neg
    exact ⟨S1, hS1⟩
  · intro S1 hS1
    exact sys_klcount (Or.inr rfl) levelM_tminus hS1
  · obtain ⟨lam, hid, hl⟩ := index_labeling hg hS ⊤ le_top
    exact ⟨S, hS, c0, c1, c2,
      ⟨fun eps K heps hK => (full_compliance hg hS K hK).2 eps heps, 2, hud⟩,
      ⟨lam, hid, hl, hk lam hid, hk' lam hid⟩, hpos.2.1, hpos.2.2⟩
  · exact noEmptyOrNull_of _ hS (sw_member _ _ hS hud hk')
  · exact noEmptyOrNull_of _ hS (sw_member _ _ hS hud hk)

end Collatz.L100
