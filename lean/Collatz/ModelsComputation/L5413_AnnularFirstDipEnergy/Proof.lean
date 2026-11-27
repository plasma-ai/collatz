/-
Collatz/ModelsComputation/L5413_AnnularFirstDipEnergy/Proof.lean -- proof
of claim L5413.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Chains in the annulus `[D, 4D)`: `Pr` is the odd predecessor
  `u = (2^s v - 1)/3`, `s ∈ {1, 2}`, through a path inside the annulus
  (`pr_unique`, since the two integrality classes are disjoint), and
  `last_odd` shows that the last odd point of a path to an odd vertex is
  such a predecessor. `PC D k v` says `v` has `k` successive odd
  predecessors (`pc_mono`).
* Merging of paths: an even live point has a predecessor in the annulus,
  so two live points with the same image coincide (`live_unique`), and
  two paths with a common endpoint merge (`merge`). Hence the starts
  with one first boundary value lie on one chain, ordered by the paths
  (`class_chain`, through `chain_depth`: a start with `m` earlier
  vertices on its chain has `m` odd predecessors), and a start that never
  leaves the annulus is a periodic point with arbitrarily many odd
  predecessors (`periodic_of_stay`, `cyc_PC`).
* Chain-square inequality and residue count: `chain_square` and
  `energy_bound` bound the sum of squared class sizes by
  `2k|S| + |B_k|^2`; a word of `k` steps fixes the residue modulo `3^k`
  (`PCw_residue`), so `|B_k| <= 2^k (N/3^k + 1)` (`PC_count`,
  `card_class_le`), and concavity of `x^sigma` (`rpow_chord`) gives
  `2^k (N/3^k + 1) <= 2 N^sigma` (`two_pow_bound`). `part1` composes
  these for the class labels of the statement.
* The selected-source partition: the first-exit calculus of L5405
  (`transport_count`, `fe_step`) with the bijection `m <-> (4m-1)/3`
  between the selected leaves and `N_A` (`transport_eq`, `fe_leaf`)
  and the first boundary value of a start (`fe_iff_boundary`,
  `piA_eq_iff`) give `(K_A eta_A)(a) = sum_(b: pi_A(b) = a) w_A(b)`
  (`count_pi`); expanding the square gives `U(A) = D_A + V_A`
  (`sum_alg`, `U_eq`). Then `D_A <= classEnergy` (`DA_le_energy`).
* Asymptotics: `log_3 4 < 41/32` (`logb_four_lt`, from
  `2^64 < 3^41`) and the little-o of `2kN + 4N^(log_3 4)` against
  `A^(41/32)/(log A)^2` (`fbd_littleO`), transported to the dyadic
  heights (`bound_littleO`). `claim` composes the four parts.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5405_PrimitiveReturnLeafRecurrence.Proof
import Collatz.ModelsComputation.L5413_AnnularFirstDipEnergy.Statement

namespace Collatz.L5413

open Collatz Collatz.L5405 Collatz.L5412 Filter Asymptotics

/-! ## Chains in the annulus `[D, 4D)` -/

/-- `x` lies in the annulus `[D, 4D)`. -/
def Ann (D x : ℕ) : Prop :=
  D ≤ x ∧ x < 4 * D

/-- `u` is the odd predecessor of the odd vertex `v` through a path inside
the annulus: `u = (2^s v - 1)/3` with `s ∈ {1, 2}` and `2^(s-1) v < 4D`. -/
def Pr (D v u : ℕ) : Prop :=
  u % 2 = 1 ∧ v % 2 = 1 ∧ Ann D u ∧ Ann D v ∧
    (3 * u + 1 = 2 * v ∨ (3 * u + 1 = 4 * v ∧ 2 * v < 4 * D))

/-- `PC D k v`: `v` has `k` successive odd predecessors inside the annulus. -/
def PC (D : ℕ) : ℕ → ℕ → Prop
  | 0, v => v % 2 = 1 ∧ Ann D v
  | k + 1, v => ∃ u, Pr D v u ∧ PC D k u

/-- `x` reaches `y` in `j` steps along a path whose points before `y` lie in
the annulus. -/
abbrev Rj (D x y j : ℕ) : Prop :=
  collatzT^[j] x = y ∧ ∀ i < j, Ann D (collatzT^[i] x)

/-- `x` reaches `y` along a path whose points before `y` lie in the annulus. -/
abbrev R (D x y : ℕ) : Prop :=
  ∃ j : ℕ, Rj D x y j

theorem pr_unique {D v u u' : ℕ} (h : Pr D v u) (h' : Pr D v u') : u = u' := by
  obtain ⟨_, _, _, _, h⟩ := h
  obtain ⟨_, _, _, _, h'⟩ := h'
  omega

theorem pc_mono {D : ℕ} : ∀ {k k' v : ℕ}, PC D k v → k' ≤ k → PC D k' v
  | 0, k', v, h, hk => by
    have : k' = 0 := by omega
    subst this; exact h
  | k + 1, 0, v, ⟨u, ⟨_, hv, _, hAv, _⟩, _⟩, _ => ⟨hv, hAv⟩
  | k + 1, k' + 1, v, ⟨u, hp, hu⟩, hk => ⟨u, hp, pc_mono hu (by omega)⟩

theorem R_refl (D x : ℕ) : R D x x := ⟨0, rfl, fun i hi => by omega⟩

theorem Rj_trans {D x y z j1 j2 : ℕ} (h1 : Rj D x y j1) (h2 : Rj D y z j2) :
    Rj D x z (j2 + j1) := by
  obtain ⟨e1, p1⟩ := h1
  obtain ⟨e2, p2⟩ := h2
  refine ⟨?_, fun i hi => ?_⟩
  · rw [Function.iterate_add_apply, e1]; exact e2
  · by_cases hij : i < j1
    · exact p1 i hij
    · have h := p2 (i - j1) (by omega)
      rwa [← e1, ← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)] at h

theorem R_trans {D x y z : ℕ} (h1 : R D x y) (h2 : R D y z) : R D x z := by
  obtain ⟨j1, h1⟩ := h1
  obtain ⟨j2, h2⟩ := h2
  exact ⟨_, Rj_trans h1 h2⟩

theorem R_of_Pr {D v u : ℕ} (h : Pr D v u) : R D u v := by
  obtain ⟨hu, hv, hAu, hAv, h⟩ := h
  rcases h with h | ⟨h, h2⟩
  · refine ⟨1, ?_, fun i hi => ?_⟩
    · simp only [Function.iterate_one]
      rw [collatzT_of_odd hu]; omega
    · have : i = 0 := by omega
      subst this; simpa using hAu
  · have h1 : collatzT u = 2 * v := by rw [collatzT_of_odd hu]; omega
    refine ⟨2, ?_, fun i hi => ?_⟩
    · have : collatzT (2 * v) = v := by rw [collatzT_of_even (by omega)]; omega
      simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
      rw [h1, this]
    · interval_cases i
      · simpa using hAu
      · simp only [Function.iterate_one]
        rw [h1]; unfold Ann at hAv ⊢; omega

theorem iter_even_halve (z : ℕ) : ∀ m : ℕ, (∀ i < m, collatzT^[i] z % 2 = 0) →
    collatzT^[m] z * 2 ^ m = z := by
  intro m
  induction m generalizing z with
  | zero => intro _; simp
  | succ m ih =>
    intro h
    have hz : z % 2 = 0 := by simpa using h 0 (by omega)
    have h1 := ih (collatzT z) (fun i hi => by
      have := h (i + 1) (by omega)
      rwa [Function.iterate_succ_apply] at this)
    rw [Function.iterate_succ_apply, pow_succ]
    have : collatzT z = z / 2 := collatzT_of_even hz
    calc collatzT^[m] (collatzT z) * (2 ^ m * 2)
        = (collatzT^[m] (collatzT z) * 2 ^ m) * 2 := by ring
      _ = collatzT z * 2 := by rw [h1]
      _ = z := by rw [this]; omega

/-- The last odd point on a path to an odd vertex `y` is an odd
predecessor of `y`, and is reached from the start. -/
theorem last_odd {D y : ℕ} (hy : y % 2 = 1) (hAy : Ann D y) :
    ∀ (j x : ℕ), 0 < j → collatzT^[j] x = y → (∀ i < j, Ann D (collatzT^[i] x)) →
      (∃ i < j, collatzT^[i] x % 2 = 1) → ∃ u, R D x u ∧ Pr D y u := by
  intro j
  induction j with
  | zero => intro x h; omega
  | succ j ih =>
    intro x _ hj hpath hodd
    by_cases hlater : ∃ i, 1 ≤ i ∧ i < j + 1 ∧ collatzT^[i] x % 2 = 1
    · -- the last odd point is after the first step
      obtain ⟨i, hi1, hi2, hi3⟩ := hlater
      have hj' : collatzT^[j] (collatzT x) = y := by
        rw [← Function.iterate_succ_apply]; exact hj
      have hjpos : 0 < j := by omega
      obtain ⟨u, hu, hpr⟩ := ih (collatzT x) hjpos hj' (fun i' hi' => by
        have := hpath (i' + 1) (by omega)
        rwa [Function.iterate_succ_apply] at this) ⟨i - 1, by omega, by
        have : collatzT^[i - 1] (collatzT x) = collatzT^[i] x := by
          rw [← Function.iterate_succ_apply]; congr 1; omega
        rw [this]; exact hi3⟩
      refine ⟨u, R_trans ⟨1, rfl, fun i' hi' => ?_⟩ hu, hpr⟩
      have : i' = 0 := by omega
      subst this; simpa using hpath 0 (by omega)
    · -- only the start is odd
      push Not at hlater
      have hx : x % 2 = 1 := by
        obtain ⟨i, hi, hi'⟩ := hodd
        by_cases h0 : i = 0
        · subst h0; simpa using hi'
        · exact absurd hi' (by have := hlater i (by omega) hi; omega)
      have heven : ∀ i < j, collatzT^[i] (collatzT x) % 2 = 0 := by
        intro i hi
        have := hlater (i + 1) (by omega) (by omega)
        rw [Function.iterate_succ_apply] at this
        omega
      have hh := iter_even_halve (collatzT x) j heven
      have hj' : collatzT^[j] (collatzT x) = y := by
        rw [← Function.iterate_succ_apply]; exact hj
      rw [hj'] at hh
      have hTx : collatzT x = (3 * x + 1) / 2 := collatzT_of_odd hx
      have h3 : 3 * x + 1 = 2 ^ (j + 1) * y := by
        rw [pow_succ]
        have : collatzT x * 2 = 3 * x + 1 := by rw [hTx]; omega
        calc 3 * x + 1 = collatzT x * 2 := this.symm
          _ = y * 2 ^ j * 2 := by rw [← hh]
          _ = 2 ^ j * 2 * y := by ring
      have hAT : Ann D (collatzT x) := by
        by_cases hj0 : j = 0
        · subst hj0
          have : collatzT x = y := by simpa using hj
          rw [this]; exact hAy
        · simpa using hpath 1 (by omega)
      have hAx : Ann D x := by simpa using hpath 0 (by omega)
      have hTy : collatzT x = 2 ^ j * y := by rw [← hh]; ring
      have hj2 : j ≤ 1 := by
        by_contra hc
        have h4 : 2 ^ 2 ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) (by omega)
        obtain ⟨hy1, hy2⟩ := hAy
        obtain ⟨_, hT2⟩ := hAT
        rw [hTy] at hT2
        nlinarith
      refine ⟨x, R_refl D x, hx, hy, hAx, hAy, ?_⟩
      interval_cases j
      · left; simpa using h3
      · right
        refine ⟨by simpa using h3, ?_⟩
        obtain ⟨_, hT2⟩ := hAT
        rw [hTy] at hT2; simpa using hT2

/-! ### Liveness and merging of paths -/

/-- `z` is reached from an odd vertex of the annulus along a path inside it. -/
def Live (D z : ℕ) : Prop :=
  ∃ n j : ℕ, n % 2 = 1 ∧ Ann D n ∧ collatzT^[j] n = z ∧ ∀ i < j, Ann D (collatzT^[i] n)

theorem live_self {D n : ℕ} (hn : n % 2 = 1) (hA : Ann D n) : Live D n :=
  ⟨n, 0, hn, hA, rfl, fun i hi => by omega⟩

theorem live_step {D x i : ℕ} (hx : Live D x) (hp : ∀ i' < i, Ann D (collatzT^[i'] x)) :
    Live D (collatzT^[i] x) := by
  obtain ⟨n, j, hn, hA, hxj, hpj⟩ := hx
  refine ⟨n, i + j, hn, hA, ?_, fun i'' hi'' => ?_⟩
  · rw [Function.iterate_add_apply, hxj]
  · by_cases h : i'' < j
    · exact hpj i'' h
    · have := hp (i'' - j) (by omega)
      rwa [← hxj, ← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)] at this

theorem live_even_pred {D x : ℕ} (hx : Live D x) (he : x % 2 = 0) :
    ∃ z, Ann D z ∧ collatzT z = x := by
  obtain ⟨n, j, hn, _, hxj, hpj⟩ := hx
  cases j with
  | zero => simp at hxj; omega
  | succ j =>
    exact ⟨collatzT^[j] n, hpj j (by omega), (Function.iterate_succ_apply' collatzT j n).symm.trans hxj⟩

theorem live_unique_aux {D x x' : ℕ} (hx : Ann D x) (lx' : Live D x') (hx2 : x % 2 = 1)
    (he : x' % 2 = 0) (h : collatzT x = collatzT x') : False := by
  obtain ⟨z, hz, hzx⟩ := live_even_pred lx' he
  rw [collatzT_of_odd hx2, collatzT_of_even he] at h
  have hx'e : x' = 3 * x + 1 := by omega
  obtain ⟨hz1, hz2⟩ := hz
  obtain ⟨hx1, _⟩ := hx
  rcases Nat.mod_two_eq_zero_or_one z with hze | hzo
  · rw [collatzT_of_even hze] at hzx; omega
  · rw [collatzT_of_odd hzo] at hzx; omega

theorem live_unique {D x x' : ℕ} (hx : Ann D x) (hx' : Ann D x') (lx : Live D x)
    (lx' : Live D x') (h : collatzT x = collatzT x') : x = x' := by
  rcases Nat.mod_two_eq_zero_or_one x with hxe | hxo <;>
    rcases Nat.mod_two_eq_zero_or_one x' with hxe' | hxo'
  · rw [collatzT_of_even hxe, collatzT_of_even hxe'] at h; omega
  · exact (live_unique_aux hx' lx hxo' hxe h.symm).elim
  · exact (live_unique_aux hx lx' hxo hxe' h).elim
  · rw [collatzT_of_odd hxo, collatzT_of_odd hxo'] at h; omega

theorem merge {D x x' : ℕ} (lx : Live D x) (lx' : Live D x') :
    ∀ (a' a y : ℕ), a' ≤ a → collatzT^[a] x = y → collatzT^[a'] x' = y →
      (∀ i < a, Ann D (collatzT^[i] x)) → (∀ i < a', Ann D (collatzT^[i] x')) →
      collatzT^[a - a'] x = x' := by
  intro a'
  induction a' with
  | zero =>
    intro a y _ h1 h2 _ _
    simp only [Function.iterate_zero, id] at h2
    simpa [h2] using h1
  | succ a' ih =>
    intro a y hle h1 h2 p1 p2
    obtain ⟨a1, rfl⟩ : ∃ a1, a = a1 + 1 := ⟨a - 1, by omega⟩
    have hA1 := p1 a1 (by omega)
    have hA2 := p2 a' (by omega)
    have l1 := live_step (i := a1) lx (fun i hi => p1 i (by omega))
    have l2 := live_step (i := a') lx' (fun i hi => p2 i (by omega))
    have hEq : collatzT^[a1] x = collatzT^[a'] x' := by
      refine live_unique hA1 hA2 l1 l2 ?_
      exact ((Function.iterate_succ_apply' collatzT a1 x).symm.trans h1).trans
        ((Function.iterate_succ_apply' collatzT a' x').symm.trans h2).symm
    have := ih a1 (collatzT^[a'] x') (by omega) hEq rfl (fun i hi => p1 i (by omega))
      (fun i hi => p2 i (by omega))
    rwa [show a1 + 1 - (a' + 1) = a1 - a' by omega]

/-! ### Cycles and non-exiting orbits -/

/-- The orbit of `c` leaves the annulus. -/
def Exits (D c : ℕ) : Prop :=
  ¬ ∀ i : ℕ, Ann D (collatzT^[i] c)

theorem periodic_stay {D c p : ℕ} (hp : 0 < p) (hc : collatzT^[p] c = c)
    (hpath : ∀ i < p, Ann D (collatzT^[i] c)) : ∀ i : ℕ, Ann D (collatzT^[i] c) := by
  intro i
  have h : Function.IsPeriodicPt collatzT p c := hc
  rw [← h.iterate_mod_apply i]
  exact hpath _ (Nat.mod_lt _ hp)

theorem periodic_of_stay {D n : ℕ} (hn : n % 2 = 1) (hA : Ann D n)
    (hall : ∀ i : ℕ, Ann D (collatzT^[i] n)) : ∃ p : ℕ, 0 < p ∧ collatzT^[p] n = n := by
  have hmap : ∀ i ∈ Finset.range (3 * D + 1), collatzT^[i] n ∈ Finset.Ico D (4 * D) := by
    intro i _
    have := hall i
    simp only [Finset.mem_Ico]; exact this
  have hcard : (Finset.Ico D (4 * D)).card < (Finset.range (3 * D + 1)).card := by
    simp
    omega
  obtain ⟨i, _, j, _, hij, heq⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hcard hmap
  have key : ∀ i j : ℕ, i < j → collatzT^[i] n = collatzT^[j] n →
      ∃ p : ℕ, 0 < p ∧ collatzT^[p] n = n := by
    intro i j hlt he
    have := merge (live_self hn hA) (live_self hn hA) i j (collatzT^[i] n) hlt.le he.symm rfl
      (fun k _ => hall k) (fun k _ => hall k)
    exact ⟨j - i, by omega, this⟩
  rcases lt_or_gt_of_ne hij with h | h
  · exact key i j h heq
  · exact key j i h heq.symm

theorem cyc_PC {D : ℕ} : ∀ (k c : ℕ), c % 2 = 1 → Ann D c → (∀ i : ℕ, Ann D (collatzT^[i] c)) →
    (∃ p : ℕ, 0 < p ∧ collatzT^[p] c = c) → PC D k c := by
  intro k
  induction k with
  | zero => intro c hc hA _ _; exact ⟨hc, hA⟩
  | succ k ih =>
    intro c hc hA hall ⟨p, hp, hpc⟩
    obtain ⟨u, ⟨j, hj, hjp⟩, hpr⟩ := last_odd (D := D) (y := c) hc hA p c hp hpc
      (fun i _ => hall i) ⟨0, hp, by simpa using hc⟩
    obtain ⟨hu, _, hAu, _, hpr5⟩ := hpr
    refine ⟨u, ⟨hu, hc, hAu, hA, hpr5⟩, ih u hu hAu ?_ ?_⟩
    · intro i
      rw [← hj, ← Function.iterate_add_apply]; exact hall _
    · refine ⟨p, hp, ?_⟩
      rw [← hj, ← Function.iterate_add_apply, add_comm, Function.iterate_add_apply, hpc]

/-! ### Chain depth and the classes of a boundary value -/

open Classical in
/-- The odd vertices of the annulus that reach `c` inside it. -/
noncomputable def BB (D c : ℕ) : Finset ℕ :=
  ((Finset.Ico D (4 * D)).filter (fun x => x % 2 = 1)).filter (fun c' => R D c' c)

theorem mem_BB {D c x : ℕ} : x ∈ BB D c ↔ (Ann D x ∧ x % 2 = 1) ∧ R D x c := by
  unfold BB Ann
  simp only [Finset.mem_filter, Finset.mem_Ico]

theorem exits_of_R {D u c : ℕ} (h : R D u c) (hc : Exits D c) : Exits D u := by
  obtain ⟨j, hj, hp⟩ := h
  intro hall
  apply hc
  intro i
  have := hall (i + j)
  rwa [Function.iterate_add_apply, hj] at this

theorem R_loop_false {D c c' j1 j2 : ℕ} (hc : Exits D c) (h : Rj D c c' j1) (h' : Rj D c' c j2)
    (hne : c' ≠ c) : False := by
  have hj2 : j2 ≠ 0 := by
    rintro rfl
    exact hne (by simpa using h'.1)
  have := Rj_trans h h'
  apply hc
  exact periodic_stay (by omega) this.1 this.2

theorem chain_depth {D : ℕ} (hD : 2 ≤ D) : ∀ n c : ℕ, c % 2 = 1 → Ann D c → Exits D c →
    (BB D c).card = n → PC D (n - 1) c := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro c hc hAc hex hcard
    by_cases hsingle : ∀ c' ∈ BB D c, c' = c
    · have hsub : BB D c ⊆ {c} := fun x hx => by simpa using hsingle x hx
      have := Finset.card_le_card hsub
      simp only [Finset.card_singleton] at this
      have h0 : n - 1 = 0 := by omega
      rw [h0]; exact ⟨hc, hAc⟩
    · push Not at hsingle
      obtain ⟨c', hc'BB, hc'ne⟩ := hsingle
      -- the unique last odd predecessor of `c`
      have hlast : ∀ x ∈ BB D c, x ≠ c → ∃ u, R D x u ∧ Pr D c u := by
        intro x hx hxc
        obtain ⟨⟨hxA, hxo⟩, j, hj, hp⟩ := mem_BB.mp hx
        have hjpos : 0 < j := by
          rcases Nat.eq_zero_or_pos j with h0 | h0
          · subst h0; exact absurd (by simpa using hj) hxc
          · exact h0
        exact last_odd hc hAc j x hjpos hj hp ⟨0, hjpos, by simpa using hxo⟩
      obtain ⟨u, hRu, hpr⟩ := hlast c' hc'BB hc'ne
      have huo : u % 2 = 1 := hpr.1
      have huA : Ann D u := hpr.2.2.1
      have hRuc : R D u c := R_of_Pr hpr
      have hsub1 : BB D c ⊆ insert c (BB D u) := by
        intro x hx
        by_cases hxc : x = c
        · simp [hxc]
        · obtain ⟨u', hRu', hpr'⟩ := hlast x hx hxc
          have : u' = u := pr_unique hpr' hpr
          subst this
          exact Finset.mem_insert_of_mem (mem_BB.mpr ⟨(mem_BB.mp hx).1, hRu'⟩)
      have hsub2 : BB D u ⊆ BB D c := by
        intro x hx
        obtain ⟨h1, h2⟩ := mem_BB.mp hx
        exact mem_BB.mpr ⟨h1, R_trans h2 hRuc⟩
      have hcBB : c ∈ BB D c := mem_BB.mpr ⟨⟨hAc, hc⟩, R_refl D c⟩
      have hcnot : c ∉ BB D u := by
        intro hcu
        obtain ⟨_, ⟨j1, h1⟩⟩ := mem_BB.mp hcu
        obtain ⟨j2, h2⟩ := hRuc
        refine R_loop_false hex h1 h2 ?_
        rintro rfl
        obtain ⟨_, _, hA5, _, h5⟩ := hpr
        unfold Ann at hA5
        omega
      have hlt : (BB D u).card < (BB D c).card :=
        Finset.card_lt_card ⟨hsub2, fun h => hcnot (h hcBB)⟩
      have hle := Finset.card_le_card hsub1
      have hcard1 : (insert c (BB D u)).card ≤ (BB D u).card + 1 := Finset.card_insert_le _ _
      have huBB : u ∈ BB D u := mem_BB.mpr ⟨⟨huA, huo⟩, R_refl D u⟩
      have hpos : 0 < (BB D u).card := Finset.card_pos.mpr ⟨u, huBB⟩
      have hih := ih (BB D u).card (by omega) u huo huA (exits_of_R hRuc hex) rfl
      have : PC D ((BB D u).card) c := by
        obtain ⟨m, hm⟩ : ∃ m, (BB D u).card = m + 1 := ⟨(BB D u).card - 1, by omega⟩
        rw [hm]; rw [hm] at hih; exact ⟨u, hpr, hih⟩
      exact pc_mono this (by omega)

open Classical in
theorem class_chain {D : ℕ} (hD : 2 ≤ D) (b k : ℕ) (C : Finset ℕ)
    (hC : ∀ c ∈ C, c % 2 = 1 ∧ Ann D c ∧
      ∃ t : ℕ, collatzT^[t] c = b ∧ ¬ Ann D b ∧ ∀ i < t, Ann D (collatzT^[i] c)) :
    (C.filter (fun c => ¬ PC D k c)).card ≤ k := by
  classical
  have hExits : ∀ c ∈ C, Exits D c := by
    intro c hc hall
    obtain ⟨_, _, t, ht, hb, _⟩ := hC c hc
    exact hb (ht ▸ hall t)
  -- the order of the class along the paths
  have hlin : ∀ c1 ∈ C, ∀ c2 ∈ C, R D c1 c2 ∨ R D c2 c1 := by
    intro c1 hc1 c2 hc2
    obtain ⟨o1, A1, t1, e1, hb1, p1⟩ := hC c1 hc1
    obtain ⟨o2, A2, t2, e2, hb2, p2⟩ := hC c2 hc2
    rcases le_total t2 t1 with h | h
    · left
      have := merge (live_self o1 A1) (live_self o2 A2) t2 t1 b h e1 e2 p1 p2
      exact ⟨t1 - t2, this, fun i hi => p1 i (by omega)⟩
    · right
      have := merge (live_self o2 A2) (live_self o1 A1) t1 t2 b h e2 e1 p2 p1
      exact ⟨t2 - t1, this, fun i hi => p2 i (by omega)⟩
  let pos : ℕ → ℕ := fun c => (C.filter (fun c' => R D c' c)).card
  have hlt : ∀ c1 ∈ C, ∀ c2 ∈ C, c1 ≠ c2 → R D c1 c2 → pos c1 < pos c2 := by
    intro c1 hc1 c2 hc2 hne hR
    have hsub : C.filter (fun c' => R D c' c1) ⊆ C.filter (fun c' => R D c' c2) := by
      intro x hx
      simp only [Finset.mem_filter] at hx ⊢
      exact ⟨hx.1, R_trans hx.2 hR⟩
    have hc2in : c2 ∈ C.filter (fun c' => R D c' c2) := by
      simp only [Finset.mem_filter]; exact ⟨hc2, R_refl D c2⟩
    have hc2out : c2 ∉ C.filter (fun c' => R D c' c1) := by
      intro h
      simp only [Finset.mem_filter] at h
      obtain ⟨j1, h1⟩ := hR
      obtain ⟨j2, h2⟩ := h.2
      exact R_loop_false (hExits c1 hc1) h1 h2 (Ne.symm hne)
    exact Finset.card_lt_card ⟨hsub, fun h => hc2out (h hc2in)⟩
  have hinj : Set.InjOn pos (C.filter (fun c => ¬ PC D k c) : Set ℕ) := by
    intro c1 hc1 c2 hc2 heq
    by_contra hne
    have hc1C := (Finset.mem_filter.mp hc1).1
    have hc2C := (Finset.mem_filter.mp hc2).1
    rcases hlin c1 hc1C c2 hc2C with h | h
    · exact absurd heq (ne_of_lt (hlt c1 hc1C c2 hc2C hne h))
    · exact absurd heq (ne_of_gt (hlt c2 hc2C c1 hc1C (Ne.symm hne) h))
  have hmaps : ∀ c ∈ C.filter (fun c => ¬ PC D k c), pos c ∈ Finset.Icc 1 k := by
    intro c hc
    obtain ⟨hcC, hnpc⟩ := Finset.mem_filter.mp hc
    obtain ⟨o, A, _⟩ := hC c hcC
    have hmem : c ∈ C.filter (fun c' => R D c' c) := by
      simp only [Finset.mem_filter]; exact ⟨hcC, R_refl D c⟩
    have h1 : 1 ≤ pos c := Finset.card_pos.mpr ⟨c, hmem⟩
    have hsub : C.filter (fun c' => R D c' c) ⊆ BB D c := by
      intro x hx
      simp only [Finset.mem_filter] at hx
      obtain ⟨o', A', _⟩ := hC x hx.1
      exact mem_BB.mpr ⟨⟨A', o'⟩, hx.2⟩
    have h2 : pos c ≤ (BB D c).card := Finset.card_le_card hsub
    have h3 : (BB D c).card ≤ k := by
      by_contra hk
      exact hnpc (pc_mono (chain_depth hD _ c o A (hExits c hcC) rfl) (by omega))
    simp only [Finset.mem_Icc]; omega
  have := Finset.card_le_card_of_injOn pos hmaps hinj
  simpa using this

/-! ### The chain-square inequality -/

theorem sum_sq_le_sq_sum {ι : Type*} [DecidableEq ι] (s : Finset ι) (q : ι → ℕ) :
    ∑ i ∈ s, q i ^ 2 ≤ (∑ i ∈ s, q i) ^ 2 := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha]
    nlinarith [Nat.zero_le (q a), Nat.zero_le (∑ i ∈ s, q i)]

theorem chain_square {m q k : ℕ} (h : m ≤ q + k) : m ^ 2 ≤ 2 * k * m + q ^ 2 := by
  rcases le_total m k with hmk | hmk
  · nlinarith [Nat.zero_le q]
  · obtain ⟨r, rfl⟩ : ∃ r, m = k + r := ⟨m - k, by omega⟩
    have : r ≤ q := by omega
    nlinarith [Nat.zero_le q, Nat.zero_le k]

open Classical in
/-- The sum of squared class sizes of the classes of a labelling is at most
`2k|S| + |B_k|^2` when every class has at most `k` vertices outside `B_k`. -/
theorem energy_bound {L : Type*} [DecidableEq L] (D k : ℕ) (S : Finset ℕ) (label : ℕ → L)
    (hcl : ∀ l : L, ((S.filter (fun n => label n = l)).filter (fun n => ¬ PC D k n)).card ≤ k) :
    ∑ l ∈ S.image label, (S.filter (fun n => label n = l)).card ^ 2 ≤
      2 * k * S.card + (S.filter (fun n => PC D k n)).card ^ 2 := by
  classical
  have h1 : ∀ l ∈ S.image label, (S.filter (fun n => label n = l)).card ^ 2 ≤
      2 * k * (S.filter (fun n => label n = l)).card +
        ((S.filter (fun n => label n = l)).filter (fun n => PC D k n)).card ^ 2 := by
    intro l _
    refine chain_square ?_
    have := Finset.card_filter_add_card_filter_not (s := S.filter (fun n => label n = l))
      (fun n => PC D k n)
    have h2 := hcl l
    omega
  have h2 : ∑ l ∈ S.image label, (S.filter (fun n => label n = l)).card = S.card :=
    (Finset.card_eq_sum_card_image label S).symm
  have h3 : ∑ l ∈ S.image label,
      ((S.filter (fun n => label n = l)).filter (fun n => PC D k n)).card =
        (S.filter (fun n => PC D k n)).card := by
    have := Finset.card_eq_sum_card_fiberwise (s := S.filter (fun n => PC D k n))
      (t := S.image label) (f := label) (fun x hx => by
        simp only [Finset.coe_image, Set.mem_image, Finset.mem_coe]
        exact ⟨x, (Finset.mem_filter.mp hx).1, rfl⟩)
    rw [this]
    refine Finset.sum_congr rfl fun l _ => ?_
    congr 1
    ext n
    simp only [Finset.mem_filter]
    tauto
  calc ∑ l ∈ S.image label, (S.filter (fun n => label n = l)).card ^ 2
      ≤ ∑ l ∈ S.image label, (2 * k * (S.filter (fun n => label n = l)).card +
        ((S.filter (fun n => label n = l)).filter (fun n => PC D k n)).card ^ 2) :=
        Finset.sum_le_sum h1
    _ = 2 * k * S.card + ∑ l ∈ S.image label,
        ((S.filter (fun n => label n = l)).filter (fun n => PC D k n)).card ^ 2 := by
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, h2]
    _ ≤ 2 * k * S.card + (S.filter (fun n => PC D k n)).card ^ 2 := by
        rw [← h3]
        exact Nat.add_le_add_left (sum_sq_le_sq_sum _ _) _

/-! ### Counting the vertices with `k` odd predecessors -/

/-- One step of a word: the exponent `s ∈ {1, 2}` (`false`, `true`) of the
odd predecessor. -/
def Prs (D : ℕ) (s : Bool) (v u : ℕ) : Prop :=
  u % 2 = 1 ∧ v % 2 = 1 ∧ Ann D u ∧ Ann D v ∧
    (if s then 3 * u + 1 = 4 * v ∧ 2 * v < 4 * D else 3 * u + 1 = 2 * v)

/-- `PCw D w v`: `v` has a chain of odd predecessors following the word `w`. -/
def PCw (D : ℕ) : List Bool → ℕ → Prop
  | [], v => v % 2 = 1 ∧ Ann D v
  | s :: w, v => ∃ u, Prs D s v u ∧ PCw D w u

theorem PC_iff_words {D : ℕ} : ∀ (k v : ℕ), PC D k v ↔ ∃ w : List Bool, w.length = k ∧ PCw D w v
  | 0, v => by simp [PC, PCw]
  | k + 1, v => by
    constructor
    · rintro ⟨u, ⟨hu, hv, hAu, hAv, h⟩, hk⟩
      obtain ⟨w, hw, hwu⟩ := (PC_iff_words k u).mp hk
      rcases h with h | ⟨h, h2⟩
      · exact ⟨false :: w, by simp [hw], u, ⟨hu, hv, hAu, hAv, by simpa using h⟩, hwu⟩
      · exact ⟨true :: w, by simp [hw], u, ⟨hu, hv, hAu, hAv, by simpa using ⟨h, h2⟩⟩, hwu⟩
    · rintro ⟨w, hw, hwv⟩
      cases w with
      | nil => simp at hw
      | cons s w =>
        obtain ⟨u, ⟨hu, hv, hAu, hAv, h⟩, hwu⟩ := hwv
        refine ⟨u, ⟨hu, hv, hAu, hAv, ?_⟩,
          (PC_iff_words k u).mpr ⟨w, by simpa using hw, hwu⟩⟩
        cases s
        · left; simpa using h
        · right; simpa using h

theorem PCw_residue {D : ℕ} : ∀ (w : List Bool) (v v' : ℕ), PCw D w v → PCw D w v' →
    ((3 : ℤ) ^ w.length) ∣ (v : ℤ) - v'
  | [], v, v', _, _ => by simp
  | s :: w, v, v', ⟨u, hs, hu⟩, ⟨u', hs', hu'⟩ => by
    have ih := PCw_residue w u u' hu hu'
    obtain ⟨_, _, _, _, h⟩ := hs
    obtain ⟨_, _, _, _, h'⟩ := hs'
    have hc : ∃ c : ℤ, IsCoprime ((3 : ℤ) ^ (w.length + 1)) c ∧ 3 * ((u : ℤ) - u') = c * ((v : ℤ) - v') := by
      cases s
      · simp only [Bool.false_eq_true, ite_false] at h h'
        refine ⟨2, ?_, by push_cast; omega⟩
        exact IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])
      · simp only [ite_true] at h h'
        refine ⟨4, ?_, by push_cast; omega⟩
        exact IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])
    obtain ⟨c, hcop, hce⟩ := hc
    have hd : (3 : ℤ) ^ (w.length + 1) ∣ c * ((v : ℤ) - v') := by
      rw [← hce, pow_succ, mul_comm]
      exact mul_dvd_mul_left 3 ih
    simpa using hcop.dvd_of_dvd_mul_left hd

/-- A set of odd numbers in `[D, 4D)` that are congruent modulo `q` (odd)
has at most `(3D - 1)/(2q) + 1` elements. -/
theorem card_class_le {D q : ℕ} (hq : q % 2 = 1) (X : Finset ℕ)
    (hX : ∀ x ∈ X, x % 2 = 1 ∧ Ann D x) (hc : ∀ x ∈ X, ∀ y ∈ X, (q : ℤ) ∣ (x : ℤ) - y) :
    X.card ≤ (3 * D - 1) / (2 * q) + 1 := by
  have hq0 : 0 < q := by omega
  have hmod : ∀ x ∈ X, ∀ y ∈ X, x % (2 * q) = y % (2 * q) := by
    intro x hx y hy
    have h1 : (q : ℤ) ∣ (x : ℤ) - y := hc x hx y hy
    have h2 : (2 : ℤ) ∣ (x : ℤ) - y := by
      have := (hX x hx).1; have := (hX y hy).1; omega
    have hcop : IsCoprime (q : ℤ) 2 := by
      exact ⟨1, -((q / 2 : ℕ) : ℤ), by omega⟩
    have h3 : ((q : ℤ) * 2) ∣ (x : ℤ) - y := hcop.mul_dvd h1 h2
    have h4 : ((2 * q : ℕ) : ℤ) ∣ (x : ℤ) - y := by push_cast; rw [mul_comm]; exact h3
    exact (Nat.modEq_iff_dvd.mpr h4).symm
  have hmaps : ∀ x ∈ X, (x - D) / (2 * q) ∈ Finset.range ((3 * D - 1) / (2 * q) + 1) := by
    intro x hx
    obtain ⟨_, h1, h2⟩ := hX x hx
    simp only [Finset.mem_range]
    have : (x - D) / (2 * q) ≤ (3 * D - 1) / (2 * q) := Nat.div_le_div_right (by omega)
    omega
  have hinj : Set.InjOn (fun x => (x - D) / (2 * q)) (X : Set ℕ) := by
    intro x hx y hy hxy
    simp only at hxy
    have hx' := hX x hx
    have hy' := hX y hy
    have hmx := hmod x hx y hy
    have : (x - D) % (2 * q) = (y - D) % (2 * q) := by
      have e1 : (x - D + D) % (2 * q) = (y - D + D) % (2 * q) := by
        rw [Nat.sub_add_cancel hx'.2.1, Nat.sub_add_cancel hy'.2.1]; exact hmx
      exact Nat.ModEq.add_right_cancel' D e1
    have h1 := Nat.div_add_mod (x - D) (2 * q)
    have h2 := Nat.div_add_mod (y - D) (2 * q)
    rw [hxy, this] at h1
    have := hx'.2.1; have := hy'.2.1
    omega
  have := Finset.card_le_card_of_injOn _ hmaps hinj
  simpa using this

open Classical in
theorem PC_count (D k : ℕ) :
    (((Finset.Ico D (4 * D)).filter (fun x => x % 2 = 1 ∧ PC D k x)).card : ℝ) ≤
      2 ^ k * (3 * D / (2 * 3 ^ k) + 1) := by
  set OS := (Finset.Ico D (4 * D)).filter (fun x => x % 2 = 1) with hOS
  have hsub : (Finset.Ico D (4 * D)).filter (fun x => x % 2 = 1 ∧ PC D k x) ⊆
      (Finset.univ : Finset (List.Vector Bool k)).biUnion
        (fun w => OS.filter (fun x => PCw D w.1 x)) := by
    intro x hx
    simp only [Finset.mem_filter, Finset.mem_Ico] at hx
    obtain ⟨⟨h1, h2⟩, ho, hpc⟩ := hx
    obtain ⟨w, hw, hwx⟩ := (PC_iff_words k x).mp hpc
    simp only [Finset.mem_biUnion, Finset.mem_univ, true_and, Finset.mem_filter, hOS,
      Finset.mem_Ico]
    exact ⟨⟨w, hw⟩, ⟨⟨h1, h2⟩, ho⟩, hwx⟩
  have hq : (3 ^ k) % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
  have hw : ∀ w : List.Vector Bool k,
      (OS.filter (fun x => PCw D w.1 x)).card ≤ (3 * D - 1) / (2 * 3 ^ k) + 1 := by
    intro w
    refine card_class_le hq _ ?_ ?_
    · intro x hx
      simp only [Finset.mem_filter, hOS, Finset.mem_Ico] at hx
      exact ⟨hx.1.2, hx.1.1⟩
    · intro x hx y hy
      simp only [Finset.mem_filter] at hx hy
      have := PCw_residue w.1 x y hx.2 hy.2
      rw [w.2] at this
      exact_mod_cast this
  have hnat : ((Finset.Ico D (4 * D)).filter (fun x => x % 2 = 1 ∧ PC D k x)).card ≤
      2 ^ k * ((3 * D) / (2 * 3 ^ k) + 1) := by
    calc _ ≤ ((Finset.univ : Finset (List.Vector Bool k)).biUnion
          (fun w => OS.filter (fun x => PCw D w.1 x))).card := Finset.card_le_card hsub
      _ ≤ ∑ w : List.Vector Bool k, (OS.filter (fun x => PCw D w.1 x)).card :=
          Finset.card_biUnion_le
      _ ≤ ∑ _w : List.Vector Bool k, ((3 * D) / (2 * 3 ^ k) + 1) := by
          refine Finset.sum_le_sum fun w _ => ?_
          have := hw w
          have : (3 * D - 1) / (2 * 3 ^ k) ≤ (3 * D) / (2 * 3 ^ k) :=
            Nat.div_le_div_right (by omega)
          omega
      _ = 2 ^ k * ((3 * D) / (2 * 3 ^ k) + 1) := by
          simp [card_vector]
  calc _ ≤ ((2 ^ k * ((3 * D) / (2 * 3 ^ k) + 1) : ℕ) : ℝ) := by exact_mod_cast hnat
    _ ≤ 2 ^ k * (3 * D / (2 * 3 ^ k) + 1) := by
        push_cast
        have := Nat.cast_div_le (α := ℝ) (m := 3 * D) (n := 2 * 3 ^ k)
        push_cast at this
        gcongr

theorem rpow_chord {a : ℝ} (h1 : 1 ≤ a) (h3 : a ≤ 3) : (a + 1) / 2 ≤ a ^ (Real.logb 3 2) := by
  have hσ0 : 0 ≤ Real.logb 3 2 := Real.logb_nonneg (by norm_num) (by norm_num)
  have hσ1 : Real.logb 3 2 ≤ 1 := by
    rw [Real.logb_le_iff_le_rpow (by norm_num) (by norm_num)]
    norm_num
  have hc := (Real.concaveOn_rpow hσ0 hσ1).2 (show (1 : ℝ) ∈ Set.Ici 0 by simp)
    (show (3 : ℝ) ∈ Set.Ici 0 by simp) (show (0 : ℝ) ≤ (3 - a) / 2 by linarith)
    (show (0 : ℝ) ≤ (a - 1) / 2 by linarith) (by ring)
  have e3 : (3 : ℝ) ^ (Real.logb 3 2) = 2 := Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)
  simp only [smul_eq_mul, Real.one_rpow, e3] at hc
  have : (3 - a) / 2 * 1 + (a - 1) / 2 * 3 = a := by ring
  rw [this] at hc
  linarith

theorem two_pow_bound {N : ℝ} (hN : 1 ≤ N) (k : ℕ) (hk : k = ⌊Real.logb 3 N⌋₊) :
    2 ^ k * (N / 3 ^ k + 1) ≤ 2 * N ^ (Real.logb 3 2) := by
  have hlog0 : 0 ≤ Real.logb 3 N := Real.logb_nonneg (by norm_num) hN
  have hk1 : ((3 : ℝ) ^ k) ≤ N := by
    have : (k : ℝ) ≤ Real.logb 3 N := by rw [hk]; exact Nat.floor_le hlog0
    calc (3 : ℝ) ^ k = (3 : ℝ) ^ (k : ℝ) := (Real.rpow_natCast _ _).symm
      _ ≤ (3 : ℝ) ^ (Real.logb 3 N) :=
          Real.rpow_le_rpow_of_exponent_le (by norm_num) this
      _ = N := Real.rpow_logb (by norm_num) (by norm_num) (by linarith)
  have hk2 : N < (3 : ℝ) ^ (k + 1) := by
    have : Real.logb 3 N < (k : ℝ) + 1 := by rw [hk]; exact Nat.lt_floor_add_one _
    calc N = (3 : ℝ) ^ (Real.logb 3 N) :=
          (Real.rpow_logb (by norm_num) (by norm_num) (by linarith)).symm
      _ < (3 : ℝ) ^ ((k : ℝ) + 1) := Real.rpow_lt_rpow_of_exponent_lt (by norm_num) this
      _ = (3 : ℝ) ^ (k + 1) := by rw [← Real.rpow_natCast]; push_cast; rfl
  have h3k : (0 : ℝ) < 3 ^ k := by positivity
  set a := N / 3 ^ k with ha
  have ha1 : 1 ≤ a := by rw [ha, le_div_iff₀ h3k]; linarith
  have ha3 : a ≤ 3 := by
    rw [ha, div_le_iff₀ h3k]; rw [pow_succ] at hk2; linarith
  have hNa : N = 3 ^ k * a := by rw [ha]; field_simp
  have e3 : (3 : ℝ) ^ (Real.logb 3 2) = 2 := Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)
  have h2k : ((3 : ℝ) ^ k) ^ (Real.logb 3 2) = 2 ^ k := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), mul_comm, Real.rpow_mul (by norm_num),
      e3, Real.rpow_natCast]
  have hNσ : N ^ (Real.logb 3 2) = 2 ^ k * a ^ (Real.logb 3 2) := by
    rw [hNa, Real.mul_rpow h3k.le (by linarith), h2k]
  have := rpow_chord ha1 ha3
  rw [hNσ]
  have hpos : (0 : ℝ) < 2 ^ k := by positivity
  nlinarith

/-! ## The first boundary value and the class labels -/

theorem inAnn_iff {e n : ℕ} : InAnnulus (4 * e) n ↔ Ann (2 * e) n := by
  unfold InAnnulus Ann; omega

theorem firstBoundary_some {A n b : ℕ} : firstBoundary A n = some b ↔
    ∃ t : ℕ, collatzT^[t] n = b ∧ ¬ InAnnulus A b ∧ ∀ i < t, InAnnulus A (collatzT^[i] n) := by
  classical
  unfold firstBoundary
  constructor
  · intro h
    split_ifs at h with hex
    · simp only [Option.some.injEq] at h
      refine ⟨Nat.find hex, h, ?_, fun i hi => ?_⟩
      · rw [← h]; exact Nat.find_spec hex
      · have := Nat.find_min hex hi
        simpa using this
  · rintro ⟨t, ht, hb, hp⟩
    have hex : ∃ t : ℕ, ¬ InAnnulus A (collatzT^[t] n) := ⟨t, by rw [ht]; exact hb⟩
    rw [dif_pos hex]
    have : Nat.find hex = t := by
      rw [Nat.find_eq_iff]
      exact ⟨by rw [ht]; exact hb, fun i hi => by simpa using hp i hi⟩
    rw [this, ht]

theorem firstBoundary_none {A n : ℕ} : firstBoundary A n = none ↔
    ∀ i : ℕ, InAnnulus A (collatzT^[i] n) := by
  classical
  unfold firstBoundary
  constructor
  · intro h i
    by_contra hi
    have hex : ∃ t : ℕ, ¬ InAnnulus A (collatzT^[t] n) := ⟨i, hi⟩
    rw [dif_pos hex] at h
    simp at h
  · intro h
    have hex : ¬ ∃ t : ℕ, ¬ InAnnulus A (collatzT^[t] n) := by
      push Not; exact h
    rw [dif_neg hex]

theorem classLabel_inl {A n b : ℕ} : classLabel A n = Sum.inl b ↔ firstBoundary A n = some b := by
  unfold classLabel
  cases h : firstBoundary A n <;> simp

theorem classLabel_inr {A n c : ℕ} (h : classLabel A n = Sum.inr c) : firstBoundary A n = none := by
  unfold classLabel at h
  cases h' : firstBoundary A n <;> simp_all

/-! ## Part 1: the annular chain bound -/

open Classical in
theorem class_hyp {e k : ℕ} (he : 1 ≤ e) (S : Finset ℕ)
    (hS : ∀ n ∈ S, n % 2 = 1 ∧ InAnnulus (4 * e) n) (l : ℕ ⊕ ℕ) :
    ((S.filter (fun n => classLabel (4 * e) n = l)).filter
      (fun n => ¬ PC (2 * e) k n)).card ≤ k := by
  classical
  cases l with
  | inl b =>
    refine class_chain (D := 2 * e) (by omega) b k _ ?_
    intro c hc
    simp only [Finset.mem_filter] at hc
    obtain ⟨hcS, hcl⟩ := hc
    obtain ⟨ho, hA⟩ := hS c hcS
    obtain ⟨t, ht, hb, hp⟩ := firstBoundary_some.mp (classLabel_inl.mp hcl)
    exact ⟨ho, inAnn_iff.mp hA, t, ht, fun h => hb (inAnn_iff.mpr h),
      fun i hi => inAnn_iff.mp (hp i hi)⟩
  | inr c =>
    have : ((S.filter (fun n => classLabel (4 * e) n = Sum.inr c)).filter
        (fun n => ¬ PC (2 * e) k n)) = ∅ := by
      refine Finset.eq_empty_of_forall_notMem fun n hn => ?_
      simp only [Finset.mem_filter] at hn
      obtain ⟨⟨hnS, hnl⟩, hnpc⟩ := hn
      obtain ⟨ho, hA⟩ := hS n hnS
      have hall := firstBoundary_none.mp (classLabel_inr hnl)
      have hall' : ∀ i, Ann (2 * e) (collatzT^[i] n) := fun i => inAnn_iff.mp (hall i)
      exact hnpc (cyc_PC k n ho (inAnn_iff.mp hA) hall'
        (periodic_of_stay ho (inAnn_iff.mp hA) hall'))
    rw [this]; simp

theorem card_odd_le {e : ℕ} :
    ((Finset.Ico (2 * e) (4 * (2 * e))).filter (fun x => x % 2 = 1)).card ≤ 3 * e := by
  have hsub : (Finset.Ico (2 * e) (4 * (2 * e))).filter (fun x => x % 2 = 1) ⊆
      (Finset.Ico e (4 * e)).image (fun j => 2 * j + 1) := by
    intro x hx
    simp only [Finset.mem_filter, Finset.mem_Ico] at hx
    simp only [Finset.mem_image, Finset.mem_Ico]
    exact ⟨x / 2, ⟨by omega, by omega⟩, by omega⟩
  have := Finset.card_le_card hsub
  refine this.trans ?_
  refine Finset.card_image_le.trans ?_
  simp; omega

theorem part1 {e : ℕ} (he : 1 ≤ e) (S : Finset ℕ)
    (hS : ∀ n ∈ S, n % 2 = 1 ∧ InAnnulus (4 * e) n) :
    (classEnergy (4 * e) S : ℝ) ≤
      2 * (kA (4 * e) : ℝ) * Nreal (4 * e) + 4 * Nreal (4 * e) ^ (2 * Real.logb 3 2) := by
  classical
  set k := kA (4 * e) with hkdef
  have hN : Nreal (4 * e) = 3 * (e : ℝ) := by unfold Nreal; push_cast; ring
  have hmain := energy_bound (2 * e) k S (classLabel (4 * e)) (class_hyp he S hS)
  have hS1 : S.card ≤ 3 * e := by
    refine (Finset.card_le_card (t := (Finset.Ico (2 * e) (4 * (2 * e))).filter
      (fun x => x % 2 = 1)) fun n hn => ?_).trans card_odd_le
    obtain ⟨ho, hA⟩ := hS n hn
    have := inAnn_iff.mp hA
    simp only [Finset.mem_filter, Finset.mem_Ico]
    exact ⟨⟨this.1, this.2⟩, ho⟩
  have hB : ((S.filter (fun n => PC (2 * e) k n)).card : ℝ) ≤ 2 * Nreal (4 * e) ^ (Real.logb 3 2) := by
    have h1 : (S.filter (fun n => PC (2 * e) k n)).card ≤
        ((Finset.Ico (2 * e) (4 * (2 * e))).filter (fun x => x % 2 = 1 ∧ PC (2 * e) k x)).card := by
      refine Finset.card_le_card fun n hn => ?_
      simp only [Finset.mem_filter] at hn
      obtain ⟨ho, hA⟩ := hS n hn.1
      have := inAnn_iff.mp hA
      simp only [Finset.mem_filter, Finset.mem_Ico]
      exact ⟨⟨this.1, this.2⟩, ho, hn.2⟩
    have h2 := PC_count (2 * e) k
    have h3 := two_pow_bound (N := Nreal (4 * e)) (by rw [hN]; have : (1 : ℝ) ≤ e := by exact_mod_cast he
                                                      linarith) k hkdef
    have h4 : (3 * ((2 * e : ℕ) : ℝ) / (2 * 3 ^ k)) = Nreal (4 * e) / 3 ^ k := by
      rw [hN]; push_cast; field_simp
    rw [h4] at h2
    calc ((S.filter (fun n => PC (2 * e) k n)).card : ℝ) ≤ _ := by exact_mod_cast h1
      _ ≤ _ := h2
      _ ≤ _ := h3
  have hcast : (classEnergy (4 * e) S : ℝ) ≤ 2 * k * (3 * e : ℝ) +
      (2 * Nreal (4 * e) ^ (Real.logb 3 2)) ^ 2 := by
    have h5 : classEnergy (4 * e) S ≤ 2 * k * S.card + (S.filter (fun n => PC (2 * e) k n)).card ^ 2 :=
      hmain
    have h6 : (classEnergy (4 * e) S : ℝ) ≤ 2 * k * (S.card : ℝ) +
        ((S.filter (fun n => PC (2 * e) k n)).card : ℝ) ^ 2 := by exact_mod_cast h5
    have h7 : (S.card : ℝ) ≤ 3 * e := by exact_mod_cast hS1
    have h8 : ((S.filter (fun n => PC (2 * e) k n)).card : ℝ) ^ 2 ≤
        (2 * Nreal (4 * e) ^ (Real.logb 3 2)) ^ 2 := by
      gcongr
    have : (0 : ℝ) ≤ k := Nat.cast_nonneg _
    nlinarith
  have hsq : (Nreal (4 * e) ^ (Real.logb 3 2)) ^ 2 = Nreal (4 * e) ^ (2 * Real.logb 3 2) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by rw [hN]; positivity)]
    norm_num [mul_comm]
  rw [hN] at hcast ⊢
  rw [← hN] at hcast ⊢
  calc (classEnergy (4 * e) S : ℝ) ≤ _ := hcast
    _ = 2 * k * Nreal (4 * e) + 4 * Nreal (4 * e) ^ (2 * Real.logb 3 2) := by
      rw [← hsq, hN]; ring

/-! ## Part 2: the identity `U(A) = D_A + V_A` -/

theorem firstGE_iff {A b a : ℕ} : firstGE A b = some a ↔ FirstExit (2 * A) b a := by
  classical
  unfold firstGE
  constructor
  · intro h
    split_ifs at h with hex
    · simp only [Option.some.injEq] at h
      refine ⟨Nat.find hex, h, ?_, fun j hj => ?_⟩
      · rw [← h]; exact Nat.find_spec hex
      · exact not_le.mp (Nat.find_min hex hj)
  · rintro ⟨k, hk, hb, hp⟩
    have hex : ∃ t : ℕ, 2 * A ≤ collatzT^[t] b := ⟨k, by rw [hk]; exact hb⟩
    rw [dif_pos hex]
    have : Nat.find hex = k := by
      rw [Nat.find_eq_iff]
      exact ⟨by rw [hk]; exact hb, fun i hi => not_le.mpr (hp i hi)⟩
    rw [this, hk]

theorem piA_eq_iff {A b a : ℕ} : piA A b = (a : ℤ) ↔ FirstExit (2 * A) b a := by
  unfold piA
  by_cases hb : 2 * A ≤ b
  · rw [if_pos hb, fe_self hb]
    constructor
    · intro h; exact_mod_cast h.symm
    · intro h; subst h; rfl
  · rw [if_neg hb]
    cases h : firstGE A b with
    | some x =>
      simp only [Nat.cast_inj]
      rw [← firstGE_iff, h]
      simp [eq_comm]
    | none =>
      dsimp only
      constructor
      · intro h; omega
      · intro h'; exact absurd (firstGE_iff.mpr h') (by simp [h])

theorem piA_nonneg_iff {A b : ℕ} : (0 : ℤ) ≤ piA A b ↔ (2 * A : ℤ) ≤ piA A b := by
  constructor
  · intro h
    obtain ⟨a, ha⟩ : ∃ a : ℕ, piA A b = (a : ℤ) := ⟨(piA A b).toNat, by omega⟩
    have := piA_eq_iff.mp ha
    obtain ⟨_, _, h2, _⟩ := this
    rw [ha]; exact_mod_cast h2
  · intro h; omega

theorem fe_step' {A n a : ℕ} (hn : n < 2 * A) :
    FirstExit (2 * A) n a ↔ FirstExit (2 * A) (collatzT n) a := by
  rw [fe_step hn]
  by_cases h : 2 * A ≤ collatzT n
  · rw [fe_self h]
    constructor
    · rintro (⟨_, h2⟩ | ⟨h1, _⟩)
      · exact h2.symm
      · omega
    · intro h2; exact Or.inl ⟨h, h2.symm⟩
  · push Not at h
    constructor
    · rintro (⟨h1, _⟩ | ⟨_, h2⟩)
      · omega
      · exact h2
    · intro h2; exact Or.inr ⟨h, h2⟩

theorem fe_path {A a : ℕ} : ∀ (t n : ℕ), (∀ i < t, collatzT^[i] n < 2 * A) →
    (FirstExit (2 * A) n a ↔ FirstExit (2 * A) (collatzT^[t] n) a) := by
  intro t
  induction t with
  | zero => intro n _; simp
  | succ t ih =>
    intro n hp
    have h0 : n < 2 * A := by simpa using hp 0 (by omega)
    rw [fe_step' h0, Function.iterate_succ_apply]
    exact ih (collatzT n) (fun i hi => by
      have := hp (i + 1) (by omega)
      rwa [Function.iterate_succ_apply] at this)

theorem fe_leaf {A m n a : ℕ} (h : 3 * n + 1 = 4 * m) (hn : n % 2 = 1) (hm : m < A)
    (hnA : n < 2 * A) : FirstExit (2 * A) n a ↔ FirstExit (2 * A) m a := by
  have h1 : collatzT n = 2 * m := by rw [collatzT_of_odd hn]; omega
  have h2 : collatzT (2 * m) = m := by rw [collatzT_of_even (by omega)]; omega
  rw [fe_step' hnA, h1, fe_step' (by omega : 2 * m < 2 * A), h2]

theorem boundary_lt {A n b : ℕ} (hn : InAnnulus A n) (h : firstBoundary A n = some b) :
    b < 3 * A := by
  obtain ⟨t, ht, hb, hp⟩ := firstBoundary_some.mp h
  cases t with
  | zero => simp at ht; subst ht; exact absurd hn hb
  | succ t =>
    have := hp t (by omega)
    rw [Function.iterate_succ_apply'] at ht
    subst ht
    unfold InAnnulus at this
    generalize collatzT^[t] n = x at this ⊢
    unfold collatzT
    split_ifs <;> omega

theorem w_eq_zero {A b : ℕ} (hb : 3 * A ≤ b) : w A b = 0 := by
  classical
  unfold w
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro n hn h
  unfold NA at hn
  simp only [Finset.mem_filter, Finset.mem_Ico] at hn
  have := boundary_lt (A := A) (n := n) (by unfold InAnnulus; omega) h
  omega

/-- A new selected start exits `2A` at `a` exactly when its first boundary value
`b` has `pi_A(b) = a`. -/
theorem fe_iff_boundary {A n a : ℕ} :
    FirstExit (2 * A) n a ↔ ∃ b, firstBoundary A n = some b ∧ piA A b = (a : ℤ) := by
  cases h : firstBoundary A n with
  | none =>
    have hall := firstBoundary_none.mp h
    simp only [reduceCtorEq, false_and, exists_false, iff_false]
    rintro ⟨k, hk, hb, _⟩
    have := (hall k).2
    omega
  | some b =>
    obtain ⟨t, ht, hb, hp⟩ := firstBoundary_some.mp h
    simp only [Option.some.injEq, exists_eq_left', piA_eq_iff]
    rw [fe_path (A := A) t n (fun i hi => (hp i hi).2), ht]

open Classical in
theorem transport_eq (A a : ℕ) :
    transport A (selected A) a = ((NA A).filter (fun n => FirstExit (2 * A) n a)).card := by
  have h1 : transport A (selected A) a =
      ((selectedSet A).filter (fun m => FirstExit (2 * A) m a)).card := by
    rw [transport_count A a (selectedSet A)
      (fun n hn => Finset.mem_range.mp (Finset.mem_filter.mp hn).1)]
    rfl
  rw [h1]
  refine Finset.card_nbij' (fun m => (4 * m - 1) / 3) (fun n => (3 * n + 1) / 4) ?_ ?_ ?_ ?_
  · intro m hm
    have hm' := Finset.mem_coe.mp hm
    simp only [selectedSet, Finset.mem_filter, Finset.mem_range] at hm'
    obtain ⟨⟨hmA, h1, h2⟩, hfe⟩ := hm'
    show _ ∈ (NA A).filter _
    simp only [NA, Finset.mem_filter, Finset.mem_Ico]
    refine ⟨⟨⟨by omega, by omega⟩, by omega, by omega⟩, ?_⟩
    exact (fe_leaf (m := m) (by omega) (by omega) hmA (by omega)).mpr hfe
  · intro n hn
    have hn' := Finset.mem_coe.mp hn
    simp only [NA, Finset.mem_filter, Finset.mem_Ico] at hn'
    obtain ⟨⟨⟨h1, h2⟩, h3, h4⟩, hfe⟩ := hn'
    show _ ∈ (selectedSet A).filter _
    simp only [selectedSet, Finset.mem_filter, Finset.mem_range]
    refine ⟨⟨by omega, by omega, by omega⟩, ?_⟩
    exact (fe_leaf (m := (3 * n + 1) / 4) (by omega) (by omega) (by omega) h2).mp hfe
  · intro m hm
    have hm' := Finset.mem_coe.mp hm
    simp only [selectedSet, Finset.mem_filter, Finset.mem_range] at hm'
    dsimp only
    omega
  · intro n hn
    have hn' := Finset.mem_coe.mp hn
    simp only [NA, Finset.mem_filter, Finset.mem_Ico] at hn'
    dsimp only
    omega

open Classical in
theorem count_pi (A a : ℕ) :
    ((NA A).filter (fun n => FirstExit (2 * A) n a)).card =
      ∑ b ∈ Finset.range (3 * A), if piA A b = (a : ℤ) then w A b else 0 := by
  have hNA : ∀ n ∈ NA A, InAnnulus A n := by
    intro n hn
    simp only [NA, Finset.mem_filter, Finset.mem_Ico] at hn
    unfold InAnnulus; omega
  rw [Finset.card_eq_sum_card_fiberwise (f := fun n => (firstBoundary A n).getD 0)
    (t := Finset.range (3 * A)) (fun n hn => ?_)]
  · refine Finset.sum_congr rfl fun b _ => ?_
    by_cases hpi : piA A b = (a : ℤ)
    · rw [if_pos hpi]
      unfold w
      congr 1
      ext n
      simp only [Finset.mem_filter]
      constructor
      · rintro ⟨⟨hnNA, hFE⟩, hget⟩
        obtain ⟨b', hb', _⟩ := fe_iff_boundary.mp hFE
        rw [hb'] at hget
        simp only [Option.getD_some] at hget
        subst hget
        exact ⟨hnNA, hb'⟩
      · rintro ⟨hnNA, hfb⟩
        exact ⟨⟨hnNA, fe_iff_boundary.mpr ⟨b, hfb, hpi⟩⟩, by simp [hfb]⟩
    · rw [if_neg hpi, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro n hn hget
      simp only [Finset.mem_filter] at hn
      obtain ⟨b', hb', hpi'⟩ := fe_iff_boundary.mp hn.2
      rw [hb'] at hget
      simp only [Option.getD_some] at hget
      subst hget
      exact hpi hpi'
  · simp only [Finset.coe_filter, Set.mem_setOf_eq] at hn
    obtain ⟨hnNA, hFE⟩ := hn
    obtain ⟨b', hb', _⟩ := fe_iff_boundary.mp hFE
    simp only [Finset.coe_range, Set.mem_Iio, hb', Option.getD_some]
    exact boundary_lt (hNA n hnNA) hb'

theorem sum_alg (R : Finset ℕ) (π : ℕ → ℤ) (w : ℕ → ℕ) (Im : Finset ℕ)
    (hIm : ∀ b ∈ R, 0 ≤ π b → (π b).toNat ∈ Im) :
    ∑ a ∈ Im, (∑ b ∈ R, if π b = (a : ℤ) then w b else 0) ^ 2 =
      ∑ b ∈ R, ∑ c ∈ R, if (0 ≤ π b ∧ π b = π c) then w b * w c else 0 := by
  simp_rw [sq, Finset.sum_mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun b hb => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun c _ => ?_
  by_cases h : 0 ≤ π b ∧ π b = π c
  · rw [if_pos h, Finset.sum_eq_single ((π b).toNat)]
    · have h1 : π b = (((π b).toNat : ℕ) : ℤ) := by omega
      have h2 : π c = (((π b).toNat : ℕ) : ℤ) := by omega
      rw [if_pos h1, if_pos h2]
    · intro a _ hne
      by_cases h1 : π b = (a : ℤ)
      · exfalso; apply hne; omega
      · simp [h1]
    · intro hnot; exact absurd (hIm b hb h.1) hnot
  · rw [if_neg h]
    refine Finset.sum_eq_zero fun a _ => ?_
    by_cases h1 : π b = (a : ℤ) ∧ π c = (a : ℤ)
    · exfalso; apply h; constructor <;> omega
    · by_cases h2 : π b = (a : ℤ)
      · have : ¬ π c = (a : ℤ) := fun h3 => h1 ⟨h2, h3⟩
        simp [this]
      · simp [h2]

theorem DA_eq (A : ℕ) :
    DA A = ∑ b ∈ Finset.range (3 * A), if (2 * A : ℤ) ≤ piA A b then w A b ^ 2 else 0 := by
  unfold DA
  refine finsum_eq_sum_of_support_subset _ fun b hb => ?_
  simp only [Function.mem_support, ne_eq] at hb
  simp only [Finset.coe_range, Set.mem_Iio]
  by_contra h
  apply hb
  simp [w_eq_zero (by omega : 3 * A ≤ b)]

theorem VA_eq (A : ℕ) :
    VA A = ∑ b ∈ Finset.range (3 * A), ∑ c ∈ Finset.range (3 * A),
      if b ≠ c ∧ piA A b = piA A c ∧ (2 * A : ℤ) ≤ piA A b then w A b * w A c else 0 := by
  unfold VA
  rw [← Finset.sum_product']
  refine finsum_eq_sum_of_support_subset _ fun p hp => ?_
  simp only [Function.mem_support, ne_eq] at hp
  simp only [Finset.coe_product, Finset.coe_range, Set.mem_prod, Set.mem_Iio]
  by_contra h
  apply hp
  rw [not_and_or] at h
  rcases h with h | h
  · simp [w_eq_zero (by omega : 3 * A ≤ p.1)]
  · simp [w_eq_zero (by omega : 3 * A ≤ p.2)]

theorem U_eq (A : ℕ) : U A = DA A + VA A := by
  classical
  set R := Finset.range (3 * A) with hR
  set Im := R.image (fun b => (piA A b).toNat) with hIm
  have hU : U A = ∑ a ∈ Im, (∑ b ∈ R, if piA A b = (a : ℤ) then w A b else 0) ^ 2 := by
    unfold U
    simp_rw [transport_eq, count_pi]
    refine finsum_eq_sum_of_support_subset _ fun a ha => ?_
    simp only [Function.mem_support, ne_eq] at ha
    by_contra hnot
    apply ha
    rw [Finset.sum_eq_zero]
    · simp
    · intro b hb
      by_cases hpi : piA A b = (a : ℤ)
      · exfalso; apply hnot
        simp only [Finset.mem_coe, hIm, Finset.mem_image]
        exact ⟨b, hb, by omega⟩
      · simp [hpi]
  rw [hU, sum_alg R (piA A) (w A) Im (fun b hb _ => Finset.mem_image_of_mem _ hb),
    DA_eq, VA_eq, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun b hbR => ?_
  have hb : ∀ c, (if (0 ≤ piA A b ∧ piA A b = piA A c) then w A b * w A c else 0) =
      (if b = c then (if (2 * A : ℤ) ≤ piA A b then w A b ^ 2 else 0) else 0) +
      (if b ≠ c ∧ piA A b = piA A c ∧ (2 * A : ℤ) ≤ piA A b then w A b * w A c else 0) := by
    intro c
    by_cases hbc : b = c
    · subst hbc
      by_cases h2 : (2 * A : ℤ) ≤ piA A b
      · simp [h2, piA_nonneg_iff.mpr h2, sq]
      · have : ¬ (0 : ℤ) ≤ piA A b := fun h => h2 (piA_nonneg_iff.mp h)
        simp [h2, this]
    · by_cases h1 : piA A b = piA A c
      · by_cases h2 : (2 * A : ℤ) ≤ piA A b
        · rw [if_pos ⟨piA_nonneg_iff.mpr h2, h1⟩, if_neg hbc, if_pos ⟨hbc, h1, h2⟩]
          simp only [zero_add]
        · rw [if_neg (fun h => h2 (piA_nonneg_iff.mp h.1)), if_neg hbc,
            if_neg (fun h => h2 h.2.2)]
      · rw [if_neg (fun h => h1 h.2), if_neg hbc, if_neg (fun h => h1 h.2.1)]
  rw [Finset.sum_congr rfl fun c _ => hb c, Finset.sum_add_distrib, Finset.sum_ite_eq,
    if_pos hbR]

/-! ## The subcritical asymptotics -/

theorem tendsto_log_pow_div (n : ℕ) {δ : ℝ} (hδ : 0 < δ) :
    Tendsto (fun x : ℝ => Real.log x ^ n / x ^ δ) atTop (nhds 0) := by
  have := (isLittleO_log_rpow_rpow_atTop (n : ℝ) hδ).tendsto_div_nhds_zero
  simpa [Real.rpow_natCast] using this

theorem logb_four_lt : Real.logb 3 4 < 41 / 32 := by
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  by_contra h
  push Not at h
  have h2 : ((3 : ℝ) ^ ((41 : ℝ) / 32)) ^ 32 ≤ 4 ^ 32 := pow_le_pow_left₀ (by positivity) h 32
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)] at h2
  norm_num at h2

theorem logb_four_pos : 0 < Real.logb 3 4 := Real.logb_pos (by norm_num) (by norm_num)

/-- The bound `2kN + 4N^(log_3 4)` as a function of a real `x = A`. -/
noncomputable def fbd (x : ℝ) : ℝ :=
  2 * (⌊Real.logb 3 (3 * x / 4)⌋₊ : ℝ) * (3 * x / 4) + 4 * (3 * x / 4) ^ Real.logb 3 4

theorem fbd_bounds {x : ℝ} (hx : 4 ≤ x) :
    0 ≤ fbd x ∧ fbd x ≤ (2 / Real.log 3) * (x * Real.log x) + 4 * x ^ Real.logb 3 4 := by
  have hN0 : 0 ≤ 3 * x / 4 := by linarith
  have hN1 : 3 * x / 4 ≤ x := by linarith
  have hlogx : 0 ≤ Real.log x := Real.log_nonneg (by linarith)
  have hlog3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hlb0 : 0 ≤ Real.logb 3 (3 * x / 4) := Real.logb_nonneg (by norm_num) (by linarith)
  constructor
  · unfold fbd; positivity
  · unfold fbd
    have hk : (⌊Real.logb 3 (3 * x / 4)⌋₊ : ℝ) ≤ Real.log x / Real.log 3 := by
      refine (Nat.floor_le hlb0).trans ?_
      unfold Real.logb
      gcongr
    have hpow : (3 * x / 4) ^ Real.logb 3 4 ≤ x ^ Real.logb 3 4 :=
      Real.rpow_le_rpow hN0 hN1 logb_four_pos.le
    have h1 : 2 * (⌊Real.logb 3 (3 * x / 4)⌋₊ : ℝ) * (3 * x / 4) ≤
        (2 / Real.log 3) * (x * Real.log x) := by
      calc 2 * (⌊Real.logb 3 (3 * x / 4)⌋₊ : ℝ) * (3 * x / 4)
          ≤ 2 * (Real.log x / Real.log 3) * (3 * x / 4) := by gcongr
        _ = (2 / Real.log 3) * (x * Real.log x) * (3 / 4) := by ring
        _ ≤ (2 / Real.log 3) * (x * Real.log x) := by
          have : 0 ≤ (2 / Real.log 3) * (x * Real.log x) := by positivity
          nlinarith
    linarith

theorem fbd_littleO :
    IsLittleO atTop fbd (fun x : ℝ => x ^ ((41 : ℝ) / 32) / (Real.log x) ^ 2) := by
  have hγ := logb_four_lt
  have hγ0 := logb_four_pos
  rw [isLittleO_iff_tendsto' ?_]
  · have t1 := tendsto_log_pow_div 3 (δ := 9 / 32) (by norm_num)
    have t2 := tendsto_log_pow_div 2 (δ := 41 / 32 - Real.logb 3 4) (by linarith)
    have tup : Tendsto (fun x : ℝ => (2 / Real.log 3) * (Real.log x ^ 3 / x ^ ((9 : ℝ) / 32)) +
        4 * (Real.log x ^ 2 / x ^ ((41 : ℝ) / 32 - Real.logb 3 4))) atTop (nhds 0) := by
      simpa using (t1.const_mul (2 / Real.log 3)).add (t2.const_mul 4)
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds tup ?_ ?_
    · filter_upwards [eventually_ge_atTop (4 : ℝ)] with x hx
      have := (fbd_bounds hx).1
      have hlog : 0 < Real.log x := Real.log_pos (by linarith)
      positivity
    · filter_upwards [eventually_ge_atTop (4 : ℝ)] with x hx
      have hx0 : 0 < x := by linarith
      have hlog : 0 < Real.log x := Real.log_pos (by linarith)
      have hb := (fbd_bounds hx).2
      have e1 : x ^ ((41 : ℝ) / 32) = x * x ^ ((9 : ℝ) / 32) := by
        rw [show (41 : ℝ) / 32 = 1 + 9 / 32 by norm_num, Real.rpow_add hx0, Real.rpow_one]
      have e2 : x ^ ((41 : ℝ) / 32) =
          x ^ Real.logb 3 4 * x ^ ((41 : ℝ) / 32 - Real.logb 3 4) := by
        rw [← Real.rpow_add hx0]; congr 1; ring
      have hp1 : 0 < x ^ ((9 : ℝ) / 32) := Real.rpow_pos_of_pos hx0 _
      have hp2 : 0 < x ^ ((41 : ℝ) / 32 - Real.logb 3 4) := Real.rpow_pos_of_pos hx0 _
      have hp3 : 0 < x ^ Real.logb 3 4 := Real.rpow_pos_of_pos hx0 _
      have hq : fbd x / (x ^ ((41 : ℝ) / 32) / Real.log x ^ 2) =
          fbd x * Real.log x ^ 2 / x ^ ((41 : ℝ) / 32) := by
        field_simp
      rw [hq]
      calc fbd x * Real.log x ^ 2 / x ^ ((41 : ℝ) / 32)
          ≤ ((2 / Real.log 3) * (x * Real.log x) + 4 * x ^ Real.logb 3 4) * Real.log x ^ 2 /
              x ^ ((41 : ℝ) / 32) := by gcongr
        _ = (2 / Real.log 3) * (Real.log x ^ 3 / x ^ ((9 : ℝ) / 32)) +
            4 * (Real.log x ^ 2 / x ^ ((41 : ℝ) / 32 - Real.logb 3 4)) := by
          rw [add_mul, add_div]
          congr 1
          · rw [e1]; field_simp
          · nth_rewrite 1 [e2]; field_simp
  · filter_upwards [eventually_gt_atTop (1 : ℝ)] with x hx h
    exfalso
    have hlog : 0 < Real.log x := Real.log_pos hx
    have : 0 < x ^ ((41 : ℝ) / 32) / Real.log x ^ 2 :=
      div_pos (Real.rpow_pos_of_pos (by linarith) _) (by positivity)
    exact this.ne' h

theorem dyadic_four {A : ℕ} (hA : IsDyadic A) : ∃ e : ℕ, 1 ≤ e ∧ A = 4 * e := by
  obtain ⟨m, hm, rfl⟩ := hA
  refine ⟨2 ^ (m - 2), Nat.one_le_two_pow, ?_⟩
  rw [show m = (m - 2) + 2 by omega, pow_add]
  simp only [Nat.add_sub_cancel]
  ring

open Classical in
theorem DA_le_energy {e : ℕ} :
    DA (4 * e) ≤ classEnergy (4 * e) (NA (4 * e)) := by
  set A := 4 * e with hA
  set S := NA A with hS
  set R := Finset.range (3 * A) with hR
  rw [DA_eq]
  have h1 : (∑ b ∈ R, if (2 * A : ℤ) ≤ piA A b then w A b ^ 2 else 0) ≤ ∑ b ∈ R, w A b ^ 2 := by
    refine Finset.sum_le_sum fun b _ => ?_
    split_ifs <;> simp
  refine h1.trans ?_
  set P := R.filter (fun b => 0 < w A b) with hP
  have h2 : ∑ b ∈ R, w A b ^ 2 = ∑ b ∈ P, w A b ^ 2 := by
    refine (Finset.sum_filter_of_ne fun b _ hb => ?_).symm
    rcases Nat.eq_zero_or_pos (w A b) with h | h
    · simp [h] at hb
    · exact h
  rw [h2]
  have h3 : ∑ b ∈ P, w A b ^ 2 = ∑ l ∈ P.image Sum.inl,
      (S.filter (fun n => classLabel A n = l)).card ^ 2 := by
    rw [Finset.sum_image (fun x _ y _ h => Sum.inl_injective h)]
    refine Finset.sum_congr rfl fun b _ => ?_
    unfold w
    congr 2
    ext n
    simp only [Finset.mem_filter, classLabel_inl, hS]
  rw [h3]
  unfold classEnergy
  refine Finset.sum_le_sum_of_subset ?_
  intro l hl
  simp only [Finset.mem_image] at hl ⊢
  obtain ⟨b, hbP, rfl⟩ := hl
  have hpos := (Finset.mem_filter.mp hbP).2
  unfold w at hpos
  obtain ⟨n, hn⟩ := Finset.card_pos.mp hpos
  simp only [Finset.mem_filter] at hn
  exact ⟨n, hn.1, classLabel_inl.mpr hn.2⟩

theorem DA_le {e : ℕ} (he : 1 ≤ e) : (DA (4 * e) : ℝ) ≤ bound (4 * e) := by
  have h1 : (DA (4 * e) : ℝ) ≤ (classEnergy (4 * e) (NA (4 * e)) : ℝ) := by
    exact_mod_cast DA_le_energy
  have h2 := part1 he (NA (4 * e)) (fun n hn => by
    simp only [NA, Finset.mem_filter, Finset.mem_Ico] at hn
    exact ⟨by omega, by unfold InAnnulus; omega⟩)
  have h3 : (2 : ℝ) * Real.logb 3 2 = Real.logb 3 4 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.logb_pow]
    norm_num
  rw [h3] at h2
  exact h1.trans h2

theorem bound_littleO :
    IsLittleO atTop (fun j : ℕ => bound (2 ^ (j + 2)))
      (fun j : ℕ => (((2 ^ (j + 2) : ℕ) : ℝ) ^ ((41 : ℝ) / 32)) /
        (Real.log ((2 ^ (j + 2) : ℕ) : ℝ)) ^ 2) := by
  have hT : Tendsto (fun j : ℕ => (((2 ^ (j + 2) : ℕ)) : ℝ)) atTop atTop := by
    refine tendsto_natCast_atTop_atTop.comp ?_
    refine tendsto_atTop_mono (fun j : ℕ => ?_) tendsto_id
    have := Nat.lt_two_pow_self (n := j + 2)
    simp only [id]; omega
  exact fbd_littleO.comp_tendsto hT

theorem claim : statement := by
  refine ⟨fun A hA S hS => ?_, fun A hA => ?_, fun A hA => ?_, bound_littleO⟩
  · obtain ⟨e, he, rfl⟩ := dyadic_four hA
    exact part1 he S hS
  · obtain ⟨e, he, rfl⟩ := dyadic_four hA
    exact U_eq (4 * e)
  · obtain ⟨e, he, rfl⟩ := dyadic_four hA
    exact DA_le he

end Collatz.L5413
