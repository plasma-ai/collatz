/-
Collatz/ModelsComputation/L5419_BranchedDistanceFloor/Proof.lean -- proof of
claim L5419.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* The three inverse branches: `r_i = (2^(e0+6i) w - 1)/3` is an odd branch of
  `w` of depth `e0 + 6i` (`root_spec`, `IsRoot`), its orbit is `2^(k-j) w`
  (`root_iter`), so every vertex of the segment is even except `r_i` and `w`
  and stays below `2 r_i` (`root_even`, `root_le`); the three roots are distinct
  (`root_lt`, `root_ne`) and the exponent `e0` exists and is unique
  (`e0_exists`, `e0_unique`).
* Separate cones: two branches cannot both lie on one path below `2A`, since
  the orbit of `w` would then be periodic below `2A` (`roots_order`,
  `periodic_lt`), contradicting that `w` reaches `4A`
  (`not_mem_oddPath_of_path`); a path through `r_i` contains `r_i`
  (`mem_oddPath_of_path`).
* Endpoints of one branch at the two heights: the leaves of L5412 over `r_i`
  are split between the heights `A` and `2A` as in L5416, keeping the sets of
  endpoints, their common exit and their paths through `r_i`
  (`count_two_heights_sets`), and the boxed floor of L5400 gives
  `L <= |Y1| + |Y2|` (`root_sets`).
* The pigeonhole: two of the three branches put at least `L/2` endpoints at
  the same height (`pigeon3`); by the cut formula of L5418 every cross pair
  has distance at least `omega(r_i) + omega(r_j)` (`pair_ge`), so the height's
  `Z` is at least `2 (L/2)^2 (2 delta0) = delta0 L^2` (`Z_cross`,
  `cross_bound`, `pair_floor`).
* The consumer: an unbounded orbit has an odd seed `w` not divisible by 3
  (`exists_seed_root`); the pair floor at all large dyadic `A` beats an upper
  bound `O(A^beta)`, `beta < 41/32`, by `eventually_lt2` and the comparison
  `lower_form` (`bounded_of_bound`).
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5416_UnitEntranceCap.Proof
import Collatz.ModelsComputation.L5418_ExitPairDistance.Proof
import Collatz.ModelsComputation.L5419_BranchedDistanceFloor.Statement

namespace Collatz.L5419

open Collatz Collatz.L5405 Collatz.L5412 Collatz.L5413 Collatz.L5416 Collatz.L5418

/-! ## Inverse branches -/

/-- `r` is an inverse branch of `w` of depth `k`: `r` is odd and
`3 r + 1 = 2 ^ k w`, so `T r = 2 ^ (k - 1) w` and `T^k r = w`. -/
def IsRoot (w r k : ℕ) : Prop :=
  r % 2 = 1 ∧ 3 * r + 1 = 2 ^ k * w ∧ 1 ≤ k

theorem root_iter {w r k j : ℕ} (h : IsRoot w r k) (hj1 : 1 ≤ j) (hjk : j ≤ k) :
    collatzT^[j] r = 2 ^ (k - j) * w := by
  obtain ⟨ho, he, hk⟩ := h
  have h1 : collatzT r = 2 ^ (k - 1) * w := by
    rw [collatzT_of_odd ho]
    have : 2 ^ k * w = 2 * (2 ^ (k - 1) * w) := by
      rw [← mul_assoc, ← pow_succ']
      congr 2
      omega
    omega
  obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
  rw [Function.iterate_succ_apply, h1, halve_iter w (r := j') (e := k - 1) (by omega)]
  congr 2
  omega

theorem root_end {w r k : ℕ} (h : IsRoot w r k) : collatzT^[k] r = w := by
  rw [root_iter h h.2.2 le_rfl]
  simp

theorem root_even {w r k j : ℕ} (h : IsRoot w r k) (hj1 : 1 ≤ j) (hjk : j < k) :
    collatzT^[j] r % 2 = 0 := by
  rw [root_iter h hj1 hjk.le]
  have : 2 ^ (k - j) * w = 2 * (2 ^ (k - j - 1) * w) := by
    rw [← mul_assoc, ← pow_succ']
    congr 2
    omega
  omega

theorem root_le {w r k j : ℕ} (h : IsRoot w r k) (hj : j ≤ k) :
    collatzT^[j] r ≤ 2 * r := by
  rcases Nat.eq_zero_or_pos j with rfl | hj0
  · simp only [Function.iterate_zero, id_eq]; omega
  · rw [root_iter h hj0 hj]
    obtain ⟨ho, he, hk⟩ := h
    have h1 : 2 ^ (k - j) * w ≤ 2 ^ (k - 1) * w :=
      Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) (by omega))
    have h2 : 2 ^ k * w = 2 * (2 ^ (k - 1) * w) := by
      rw [← mul_assoc, ← pow_succ']
      congr 2
      omega
    omega

theorem periodic_lt {w H P : ℕ} (hP : 0 < P) (hper : collatzT^[P] w = w)
    (hlt : ∀ i < P, collatzT^[i] w < H) : ∀ i, collatzT^[i] w < H := by
  intro i
  have hp : Function.IsPeriodicPt collatzT P w := hper
  rw [← hp.iterate_mod_apply i]
  exact hlt _ (Nat.mod_lt _ hP)

/-- Two inverse branches of `w` cannot occur one after the other on a path
below `H`: the orbit of `w` would be periodic below `H`. -/
theorem roots_order {w H r r' k k' y p s : ℕ} (hr : IsRoot w r k) (hr' : IsRoot w r' k')
    (hHr' : 2 * r' < H) (hps : p < s) (hy1 : collatzT^[p] y = r)
    (hy2 : collatzT^[s] y = r') (hbelow : ∀ j ≤ s, collatzT^[j] y < H) :
    ∀ i, collatzT^[i] w < H := by
  have hn : collatzT^[s - p] r = r' := by
    rw [← hy1, ← Function.iterate_add_apply, Nat.sub_add_cancel hps.le, hy2]
  have hkn : k ≤ s - p := by
    by_contra hlt
    have hev := root_even hr (by omega) (by omega : s - p < k)
    rw [hn] at hev
    have := hr'.1
    omega
  have hw1 : collatzT^[s - p - k] w = r' := by
    rw [← root_end hr, ← Function.iterate_add_apply, Nat.sub_add_cancel hkn, hn]
  have hper : collatzT^[(s - p - k) + k'] w = w := by
    rw [add_comm, Function.iterate_add_apply, hw1]
    exact root_end hr'
  refine periodic_lt (P := (s - p - k) + k') (by have := hr'.2.2; omega) hper ?_
  intro i hi
  by_cases hik : i ≤ s - p - k
  · have : collatzT^[i] w = collatzT^[p + k + i] y := by
      rw [show p + k + i = i + (k + p) by ring, Function.iterate_add_apply,
        Function.iterate_add_apply, hy1, root_end hr]
    rw [this]
    exact hbelow _ (by omega)
  · have : collatzT^[i] w = collatzT^[i - (s - p - k)] r' := by
      rw [← hw1, ← Function.iterate_add_apply]
      congr 1
      omega
    rw [this]
    exact lt_of_le_of_lt (root_le hr' (by omega)) hHr'

/-! ## Paths through an inverse branch -/

/-- A start whose orbit reaches the odd value `v` at step `p`, below `2A` all
the way, has `v` on its odd path. -/
theorem mem_oddPath_of_path {A y p v : ℕ} (hEx : Ex A y) (hp : collatzT^[p] y = v)
    (hbd : ∀ j ≤ p, collatzT^[j] y < 2 * A) (hv : v % 2 = 1) : v ∈ oddPath A y := by
  refine mem_oddPath.mpr ⟨p, ?_, hp, hv⟩
  by_contra hlt
  have h1 := (exitTime_spec hEx).1
  have h2 := hbd _ (by omega : exitTime A y ≤ p)
  omega

/-- A path through one inverse branch avoids every other inverse branch of
`w`, since `w` reaches `4A`. -/
theorem not_mem_oddPath_of_path {A w y p r r' k k' : ℕ} (hEx : Ex A y)
    (hr : IsRoot w r k) (hr' : IsRoot w r' k') (hne : r ≠ r')
    (hHr : 2 * r < 2 * A) (hHr' : 2 * r' < 2 * A) (hw : ∃ t, 2 * A ≤ collatzT^[t] w)
    (hp : collatzT^[p] y = r) (hbd : ∀ j ≤ p, collatzT^[j] y < 2 * A) :
    r' ∉ oddPath A y := by
  intro hmem
  obtain ⟨s, hs, hsv, _⟩ := mem_oddPath.mp hmem
  obtain ⟨t, ht⟩ := hw
  have hbs : ∀ j ≤ s, collatzT^[j] y < 2 * A := fun j hj => (exitTime_spec hEx).2 j (by omega)
  have key : ∀ i, collatzT^[i] w < 2 * A := by
    rcases lt_trichotomy p s with h | h | h
    · exact roots_order hr hr' hHr' h hp hsv hbs
    · exact absurd (hp.symm.trans (h ▸ hsv)) hne
    · exact roots_order hr' hr hHr h hsv hp hbd
  have := key t
  omega

/-! ## Two heights with explicit endpoints -/

/-- The data of an endpoint of height `A` in the cone of `b` with upper exit
`a`: a surviving endpoint whose orbit reaches `b` below `2A`. -/
def Cone (A b a y : ℕ) : Prop :=
  y ∈ Surv A ∧ piA A y = (a : ℤ) ∧
    ∃ p, collatzT^[p] y = b ∧ ∀ j ≤ p, collatzT^[j] y < 2 * A

theorem mem_Surv {A y : ℕ} : y ∈ Surv A ↔ y ∈ SA A ∧ (2 * A : ℤ) ≤ piA A y := by
  classical
  simp only [Surv, Finset.mem_filter]

theorem path_lift {H e v b kv : ℕ} (hv : ∀ j ≤ kv, collatzT^[j] v < H)
    (hkv : collatzT^[kv] v = b) (hm : 2 ^ e * v < H) :
    ∃ p, collatzT^[p] (2 ^ e * v) = b ∧ ∀ j ≤ p, collatzT^[j] (2 ^ e * v) < H := by
  refine ⟨kv + e, ?_, ?_⟩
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

theorem cone_of_leaf {D b a y : ℕ} (hy : y % 3 = 2 ∧ 3 * D + 1 ≤ 4 * y ∧ y < D ∧
      FirstExit (2 * (2 * D)) y a)
    (hp : ∃ p, collatzT^[p] y = b ∧ ∀ j ≤ p, collatzT^[j] y < 2 * (2 * D)) :
    Cone (2 * D) b a y := by
  obtain ⟨h3, h1, hD, hf⟩ := hy
  obtain ⟨hI, hpi⟩ := L5414.leaf_in h3 h1 hD hf
  refine ⟨mem_Surv.mpr ⟨IA_sub_SA hI, ?_⟩, hpi, hp⟩
  rw [hpi]
  obtain ⟨_, _, ha, _⟩ := hf
  exact_mod_cast ha

theorem count_two_heights_sets {K b a1 a2 : ℕ} (V : Finset ℕ)
    (hV : ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧
      ∃ kv, collatzT^[kv] v = b ∧ ∀ j ≤ kv, collatzT^[j] v < 2 ^ K)
    (h1 : FirstExit (2 * (2 * 2 ^ K)) b a1)
    (h2 : FirstExit (2 * (2 * (2 * 2 ^ K))) b a2) :
    ∃ Y1 Y2 : Finset ℕ, V.card ≤ Y1.card + Y2.card ∧
      (∀ y ∈ Y1, Cone (2 * 2 ^ K) b a1 y) ∧
      (∀ y ∈ Y2, Cone (2 * (2 * 2 ^ K)) b a2 y) := by
  classical
  set D := 2 ^ K with hD
  set mm : ℕ → ℕ := fun v => v * 2 ^ (K - 1 - Nat.log 2 v) with hmm
  have hleaf : ∀ v ∈ V, mm v < D ∧ 3 * D + 1 ≤ 4 * mm v ∧ ¬ 3 ∣ mm v ∧
      FirstExit (2 * (2 * D)) (mm v) a1 ∧ FirstExit (2 * (2 * (2 * D))) (2 * mm v) a2 ∧
      (∃ p, collatzT^[p] (mm v) = b ∧ ∀ j ≤ p, collatzT^[j] (mm v) < 2 * (2 * D)) ∧
      (∃ p, collatzT^[p] (2 * mm v) = b ∧ ∀ j ≤ p, collatzT^[j] (2 * mm v) < 2 * (2 * (2 * D))) := by
    intro v hv
    obtain ⟨hodd, hv3, hgood, kv, hkv, hbd⟩ := hV v hv
    have hvA : v < 2 ^ K := by
      calc v = collatzT^[0] v := rfl
        _ < 2 ^ K := hbd 0 (Nat.zero_le _)
    obtain ⟨l1, l2, l3⟩ := leaf_facts (e := K - 1 - Nat.log 2 v) hv3 hgood hvA rfl
    have hm1 : 2 ^ (K - 1 - Nat.log 2 v) * v < 2 * (2 * D) := by rw [mul_comm]; omega
    have hm2 : 2 ^ (K - 1 - Nat.log 2 v + 1) * v < 2 * (2 * (2 * D)) := by
      rw [pow_succ]; nlinarith [l1]
    have e2 : 2 ^ (K - 1 - Nat.log 2 v + 1) * v = 2 * mm v := by
      simp only [hmm]; rw [pow_succ]; ring
    refine ⟨l1, l2, l3, ?_, ?_, ?_, ?_⟩
    · have := exit_lift (H := 2 * (2 * D)) (e := K - 1 - Nat.log 2 v) (v := v)
        (fun j hj => by have := hbd j hj; omega) hkv hm1 h1
      simpa only [hmm, mul_comm] using this
    · have := exit_lift (H := 2 * (2 * (2 * D))) (e := K - 1 - Nat.log 2 v + 1) (v := v)
        (fun j hj => by have := hbd j hj; omega) hkv hm2 h2
      rwa [e2] at this
    · have := path_lift (H := 2 * (2 * D)) (e := K - 1 - Nat.log 2 v) (v := v)
        (fun j hj => by have := hbd j hj; omega) hkv hm1
      simpa only [hmm, mul_comm] using this
    · have := path_lift (H := 2 * (2 * (2 * D))) (e := K - 1 - Nat.log 2 v + 1) (v := v)
        (fun j hj => by have := hbd j hj; omega) hkv hm2
      rwa [e2] at this
  have hinj : ∀ v ∈ V, ∀ v' ∈ V, mm v = mm v' → v = v' := by
    intro v hv v' hv' h
    exact odd_mul_pow_inj (hV v hv).1 (hV v' hv').1 h
  have hsplit := Finset.card_filter_add_card_filter_not (s := V) (fun v => mm v % 3 = 1)
  refine ⟨(V.filter fun v => ¬ mm v % 3 = 1).image mm,
    (V.filter fun v => mm v % 3 = 1).image (fun v => 2 * mm v), ?_, ?_, ?_⟩
  · have hc1 : ((V.filter fun v => ¬ mm v % 3 = 1).image mm).card =
        (V.filter fun v => ¬ mm v % 3 = 1).card :=
      Finset.card_image_of_injOn (fun v hv v' hv' h =>
        hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 h)
    have hc2 : ((V.filter fun v => mm v % 3 = 1).image (fun v => 2 * mm v)).card =
        (V.filter fun v => mm v % 3 = 1).card :=
      Finset.card_image_of_injOn (fun v hv v' hv' h =>
        hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 (by simpa using h))
    omega
  · intro y hy
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
    obtain ⟨l1, l2, l3, l4, l5, l6, l7⟩ := hleaf v hvV
    exact cone_of_leaf ⟨by omega, l2, l1, l4⟩ l6
  · intro y hy
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
    obtain ⟨l1, l2, l3, l4, l5, l6, l7⟩ := hleaf v hvV
    exact cone_of_leaf (D := 2 * D) ⟨by omega, by omega, by omega, l5⟩ l7

/-! ## The distance of two separated endpoints -/

theorem pair_ge {A x y r r' : ℕ} (hx : x < 2 * A) (hy : y < 2 * A) (hex : Ex A x)
    (hey : Ex A y) (hsame : piA A x = piA A y) (hr : r ∈ oddPath A x)
    (hry : r ∉ oddPath A y) (hr' : r' ∈ oddPath A y) (hr'x : r' ∉ oddPath A x) :
    omega r + omega r' ≤ pairDist A x y := by
  classical
  rw [pairDist_eq hx hy hex hey hsame]
  have hne : r ≠ r' := fun h => hr'x (h ▸ hr)
  have hrb : r ∈ oddBelow A := mem_oddBelow.mpr (lt_of_mem_oddPath hex hr)
  have hr'b : r' ∈ oddBelow A := mem_oddBelow.mpr (lt_of_mem_oddPath hey hr')
  have h1 : ind A x y r = 1 := by simp [ind, hr, hry]
  have h2 : ind A x y r' = 1 := by simp [ind, hr', hr'x]
  calc omega r + omega r' = ∑ v ∈ ({r, r'} : Finset ℕ), omega v * ind A x y v := by
        rw [Finset.sum_pair hne, h1, h2]; ring
    _ ≤ ∑ v ∈ oddBelow A, omega v * ind A x y v := by
        refine Finset.sum_le_sum_of_subset_of_nonneg ?_ (fun v _ _ => ?_)
        · intro v hv
          rcases Finset.mem_insert.mp hv with rfl | hv
          · exact hrb
          · rw [Finset.mem_singleton.mp hv]; exact hr'b
        · exact mul_nonneg (omega_nonneg v) (ind_le_one A x y v).1

theorem Z_cross {A a r r' : ℕ} (hA : IsDyadic A) (Y Y' : Finset ℕ)
    (hY : ∀ y ∈ Y, y ∈ Surv A ∧ piA A y = (a : ℤ) ∧ r ∈ oddPath A y ∧ r' ∉ oddPath A y)
    (hY' : ∀ y ∈ Y', y ∈ Surv A ∧ piA A y = (a : ℤ) ∧ r' ∈ oddPath A y ∧ r ∉ oddPath A y) :
    2 * ((Y.card : ℝ) * Y'.card) * (omega r + omega r') ≤ Z A := by
  classical
  have hdisj : Disjoint (Y ×ˢ Y') (Y' ×ˢ Y) := by
    rw [Finset.disjoint_left]
    intro p hp1 hp2
    rw [Finset.mem_product] at hp1 hp2
    exact (hY' p.1 hp2.1).2.2.2 (hY p.1 hp1.1).2.2.1
  have hsub : Y ×ˢ Y' ∪ Y' ×ˢ Y ⊆ QQ A := by
    intro p hp
    rw [mem_QQ]
    rcases Finset.mem_union.mp hp with hp | hp
    · rw [Finset.mem_product] at hp
      obtain ⟨a1, a2, a3, a4⟩ := hY p.1 hp.1
      obtain ⟨b1, b2, b3, b4⟩ := hY' p.2 hp.2
      refine ⟨a1, b1, fun h => b4 (h ▸ a3), by rw [a2, b2]⟩
    · rw [Finset.mem_product] at hp
      obtain ⟨a1, a2, a3, a4⟩ := hY' p.1 hp.1
      obtain ⟨b1, b2, b3, b4⟩ := hY p.2 hp.2
      refine ⟨a1, b1, fun h => b4 (h ▸ a3), by rw [a2, b2]⟩
  have h1 : ∀ p ∈ Y ×ˢ Y', omega r + omega r' ≤ pairDist A p.1 p.2 := by
    intro p hp
    rw [Finset.mem_product] at hp
    obtain ⟨a1, a2, a3, a4⟩ := hY p.1 hp.1
    obtain ⟨b1, b2, b3, b4⟩ := hY' p.2 hp.2
    exact pair_ge (Surv_lt hA a1) (Surv_lt hA b1) (Surv_ex a1) (Surv_ex b1) (by rw [a2, b2])
      a3 b4 b3 a4
  have h2 : ∀ p ∈ Y' ×ˢ Y, omega r + omega r' ≤ pairDist A p.1 p.2 := by
    intro p hp
    rw [Finset.mem_product] at hp
    obtain ⟨a1, a2, a3, a4⟩ := hY' p.1 hp.1
    obtain ⟨b1, b2, b3, b4⟩ := hY p.2 hp.2
    rw [add_comm]
    exact pair_ge (Surv_lt hA a1) (Surv_lt hA b1) (Surv_ex a1) (Surv_ex b1) (by rw [a2, b2])
      a3 b4 b3 a4
  have hs1 := Finset.sum_le_sum h1
  have hs2 := Finset.sum_le_sum h2
  rw [Finset.sum_const, nsmul_eq_mul, Finset.card_product] at hs1 hs2
  have hZ : ∑ p ∈ Y ×ˢ Y' ∪ Y' ×ˢ Y, pairDist A p.1 p.2 ≤ Z A := by
    rw [Z_eq_sum]
    exact Finset.sum_le_sum_of_subset_of_nonneg hsub (fun p _ _ => pairDist_nonneg A p.1 p.2)
  rw [Finset.sum_union hdisj] at hZ
  push_cast at hs1 hs2
  nlinarith [hs1, hs2, hZ, mul_comm (Y.card : ℝ) Y'.card]

/-! ## The three inverse branches of `w` -/

theorem pow_mod_nine {w e0 : ℕ} (he9 : (2 ^ e0 * w) % 9 = 7) (i : ℕ) :
    (2 ^ (e0 + 6 * i) * w) % 9 = 7 := by
  have h : 2 ^ (e0 + 6 * i) * w = 64 ^ i * (2 ^ e0 * w) := by
    rw [pow_add, pow_mul]
    norm_num
    ring
  rw [h, Nat.mul_mod, Nat.pow_mod]
  norm_num [he9]

theorem root_spec {w e0 : ℕ} (he1 : 1 ≤ e0) (he9 : (2 ^ e0 * w) % 9 = 7) (i : ℕ) :
    IsRoot w (root w e0 i) (e0 + 6 * i) ∧ root w e0 i % 3 = 2 := by
  have hN := pow_mod_nine he9 i
  have hev : 2 ∣ 2 ^ (e0 + 6 * i) * w :=
    Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) w
  unfold root IsRoot
  generalize 2 ^ (e0 + 6 * i) * w = N at hN hev ⊢
  refine ⟨⟨by omega, by omega, by omega⟩, by omega⟩

theorem root_lt {w e0 i j : ℕ} (hw : 0 < w) (hij : i < j) (he1 : 1 ≤ e0)
    (he9 : (2 ^ e0 * w) % 9 = 7) : root w e0 i < root w e0 j := by
  have h1 := (root_spec he1 he9 i).1.2.1
  have h2 := (root_spec he1 he9 j).1.2.1
  have : 2 ^ (e0 + 6 * i) * w < 2 ^ (e0 + 6 * j) * w :=
    Nat.mul_lt_mul_of_pos_right (Nat.pow_lt_pow_right (by norm_num) (by omega)) hw
  omega

theorem root_ne {w e0 i j : ℕ} (hw : 0 < w) (hij : i ≠ j) (he1 : 1 ≤ e0)
    (he9 : (2 ^ e0 * w) % 9 = 7) : root w e0 i ≠ root w e0 j := by
  rcases lt_or_gt_of_ne hij with h | h
  · exact (root_lt hw h he1 he9).ne
  · exact (root_lt hw h he1 he9).ne'

theorem root_le_R0 {w e0 i : ℕ} (hi : i < 3) : root w e0 i ≤ R0 w e0 := by
  unfold R0
  interval_cases i
  · exact (le_max_left _ _).trans (le_max_left _ _)
  · exact (le_max_right _ _).trans (le_max_left _ _)
  · exact le_max_right _ _

theorem delta0_le {w e0 i : ℕ} (hi : i < 3) : delta0 w e0 ≤ omega (root w e0 i) := by
  unfold delta0
  interval_cases i
  · exact (min_le_left _ _).trans (min_le_left _ _)
  · exact (min_le_left _ _).trans (min_le_right _ _)
  · exact min_le_right _ _

theorem delta0_nonneg (w e0 : ℕ) : 0 ≤ delta0 w e0 := by
  unfold delta0
  exact le_min (le_min (omega_nonneg _) (omega_nonneg _)) (omega_nonneg _)

theorem firstExit_root {w r k H a : ℕ} (hr : IsRoot w r k) (hH : 2 * r < H)
    (h : FirstExit H w a) : FirstExit H r a :=
  fe_prefix (root_end hr) (fun j hj => lt_of_le_of_lt (root_le hr hj) (by omega)) h

/-! ## The endpoints of one inverse branch -/

theorem root_sets {K b R a1 a2 A : ℕ} (hAK : A = 2 * 2 ^ K) (hb : b % 3 = 2) (hbR : b ≤ R)
    (hX : 64 * (R : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40)
    (h1 : FirstExit (2 * (2 * 2 ^ K)) b a1) (h2 : FirstExit (2 * (2 * (2 * 2 ^ K))) b a2) :
    ∃ Y1 Y2 : Finset ℕ,
      (236623599 / 222935164968095780060 : ℝ) *
          ((((A : ℝ) / 2 - 1) / 2 ^ 40) / (R : ℝ)) ^ ((41 : ℝ) / 64) /
        (9330 * (2 + (⌊Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌋ : ℝ))) ≤
          (Y1.card : ℝ) + Y2.card ∧
      (∀ y ∈ Y1, Cone (2 * 2 ^ K) b a1 y) ∧
      (∀ y ∈ Y2, Cone (2 * (2 * 2 ^ K)) b a2 y) := by
  classical
  have hAR : (A : ℝ) / 2 = 2 ^ K := by rw [hAK]; push_cast; ring
  set X : ℝ := ((A : ℝ) / 2 - 1) / 2 ^ 40 with hXdef
  have hb2 : 2 ≤ b := by omega
  have hR2 : (2 : ℝ) ≤ R := by exact_mod_cast hb2.trans hbR
  have hb0 : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
  have hbR' : (b : ℝ) ≤ R := by exact_mod_cast hbR
  have hX128 : (1 : ℝ) ≤ X := by linarith
  have hX0 : 0 ≤ X := by linarith
  have hXb : 64 * (b : ℝ) ≤ X := by linarith
  set Xn := ⌊X⌋₊ with hXn
  have hXnX : (Xn : ℝ) ≤ X := Nat.floor_le hX0
  have hXnA : 2 ^ 40 * Xn + 1 ≤ 2 ^ K := by
    have h1 : (2 : ℝ) ^ 40 * Xn ≤ (2 : ℝ) ^ K - 1 := by
      have : (2 : ℝ) ^ 40 * X = (2 : ℝ) ^ K - 1 := by rw [hXdef, hAR]; field_simp
      nlinarith
    have h2 : ((2 ^ 40 * Xn + 1 : ℕ) : ℝ) ≤ ((2 ^ K : ℕ) : ℝ) := by push_cast; linarith
    exact_mod_cast h2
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
  have hbound : 2 ^ 35 * Xn < 2 ^ K := by omega
  have hV' : ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧
      ∃ kv, collatzT^[kv] v = b ∧ ∀ j ≤ kv, collatzT^[j] v < 2 ^ K := by
    intro v hv
    obtain ⟨h1, h2, h3, kv, hkv, hbd⟩ := hV v hv
    exact ⟨h1, h2, h3, kv, hkv, fun j hj => lt_of_le_of_lt (hbd j hj) hbound⟩
  obtain ⟨Y1, Y2, hVY, hc1, hc2⟩ := count_two_heights_sets V hV' h1 h2
  refine ⟨Y1, Y2, ?_, hc1, hc2⟩
  have hfloor := L5400.claim.1 b hb X hXb
  rw [hPcard] at hfloor
  have hlog : (⌊Real.logb 2 X⌋ : ℝ) = (Nat.log 2 Xn : ℝ) := by
    rw [floor_logb_two hX128]; simp [hXn]
  rw [hlog]
  set c : ℝ := 236623599 / 222935164968095780060 with hc
  have hc0 : 0 < c := by rw [hc]; norm_num
  have hmono : (X / R) ^ ((41 : ℝ) / 64) ≤ (X / b) ^ ((41 : ℝ) / 64) :=
    Real.rpow_le_rpow (by positivity) (div_le_div_of_nonneg_left hX0 hb0 hbR') (by norm_num)
  have hPc : (Pf.card : ℝ) ≤ 9330 * ((Nat.log 2 Xn : ℝ) + 2) * V.card := by
    exact_mod_cast hVc
  have hVY' : (V.card : ℝ) ≤ Y1.card + Y2.card := by exact_mod_cast hVY
  have hL : (0 : ℝ) < 9330 * (2 + (Nat.log 2 Xn : ℝ)) := by positivity
  rw [div_le_iff₀ hL]
  have hlogn : (0 : ℝ) ≤ (Nat.log 2 Xn : ℝ) := Nat.cast_nonneg _
  have hVn : (0 : ℝ) ≤ V.card := Nat.cast_nonneg _
  nlinarith [mul_le_mul_of_nonneg_left hmono hc0.le, mul_le_mul_of_nonneg_left hVY'
    (by positivity : (0 : ℝ) ≤ 9330 * ((Nat.log 2 Xn : ℝ) + 2))]

/-! ## The pair floor -/

theorem cone_sep {A w r r' k k' a y : ℕ} (hr : IsRoot w r k) (hr' : IsRoot w r' k')
    (hne : r ≠ r') (hHr : 2 * r < 2 * A) (hHr' : 2 * r' < 2 * A)
    (hw : ∃ t, 2 * A ≤ collatzT^[t] w) (hc : Cone A r a y) :
    y ∈ Surv A ∧ piA A y = (a : ℤ) ∧ r ∈ oddPath A y ∧ r' ∉ oddPath A y := by
  obtain ⟨hS, hpi, p, hp, hbd⟩ := hc
  exact ⟨hS, hpi, mem_oddPath_of_path (Surv_ex hS) hp hbd hr.1,
    not_mem_oddPath_of_path (Surv_ex hS) hr hr' hne hHr hHr' hw hp hbd⟩

theorem cross_bound {A w r r' k k' a : ℕ} {δ L : ℝ} (hA : IsDyadic A) (hr : IsRoot w r k)
    (hr' : IsRoot w r' k') (hne : r ≠ r') (hHr : 2 * r < 2 * A) (hHr' : 2 * r' < 2 * A)
    (hw : ∃ t, 2 * A ≤ collatzT^[t] w) (hδ : δ ≤ omega r) (hδ' : δ ≤ omega r')
    (hδ0 : 0 ≤ δ) (hL : 0 ≤ L) {Y Y' : Finset ℕ} (hY : ∀ y ∈ Y, Cone A r a y)
    (hY' : ∀ y ∈ Y', Cone A r' a y) (hc : L / 2 ≤ Y.card) (hc' : L / 2 ≤ Y'.card) :
    δ * L ^ 2 ≤ Z A := by
  have hZ := Z_cross hA Y Y' (fun y hy => cone_sep hr hr' hne hHr hHr' hw (hY y hy))
    (fun y hy => cone_sep hr' hr hne.symm hHr' hHr hw (hY' y hy))
  have hP : (L / 2) * (L / 2) ≤ (Y.card : ℝ) * Y'.card :=
    mul_le_mul hc hc' (by positivity) (by positivity)
  have hS : 2 * δ ≤ omega r + omega r' := by linarith
  have hP0 : (0 : ℝ) ≤ (L / 2) * (L / 2) := by positivity
  nlinarith [mul_le_mul hP hS (by linarith) (by positivity)]

theorem pigeon3 (p : ℕ → Prop) : ∃ i j, i < 3 ∧ j < 3 ∧ i ≠ j ∧ (p i ↔ p j) := by
  by_cases h0 : p 0 <;> by_cases h1 : p 1 <;> by_cases h2 : p 2
  · exact ⟨0, 1, by norm_num, by norm_num, by norm_num, iff_of_true h0 h1⟩
  · exact ⟨0, 1, by norm_num, by norm_num, by norm_num, iff_of_true h0 h1⟩
  · exact ⟨0, 2, by norm_num, by norm_num, by norm_num, iff_of_true h0 h2⟩
  · exact ⟨1, 2, by norm_num, by norm_num, by norm_num, iff_of_false h1 h2⟩
  · exact ⟨1, 2, by norm_num, by norm_num, by norm_num, iff_of_true h1 h2⟩
  · exact ⟨0, 2, by norm_num, by norm_num, by norm_num, iff_of_false h0 h2⟩
  · exact ⟨0, 1, by norm_num, by norm_num, by norm_num, iff_of_false h0 h1⟩
  · exact ⟨0, 1, by norm_num, by norm_num, by norm_num, iff_of_false h0 h1⟩

theorem pair_floor {w e0 A : ℕ} (hw1 : w % 2 = 1) (he1 : 1 ≤ e0)
    (he9 : (2 ^ e0 * w) % 9 = 7) (hA : IsDyadic A)
    (hX : 64 * (R0 w e0 : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40)
    (hreach : ∃ k : ℕ, 4 * A ≤ collatzT^[k] w) :
    delta0 w e0 *
      ((236623599 / 222935164968095780060 : ℝ) *
          ((((A : ℝ) / 2 - 1) / 2 ^ 40) / (R0 w e0 : ℝ)) ^ ((41 : ℝ) / 64) /
        (9330 * (2 + (⌊Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌋ : ℝ)))) ^ 2 ≤
      Z A + Z (2 * A) := by
  classical
  obtain ⟨k, hk2, hAk⟩ := hA
  obtain ⟨K, rfl⟩ : ∃ K, k = K + 1 := ⟨k - 1, by omega⟩
  have hAK : A = 2 * 2 ^ K := by rw [hAk, pow_succ]; ring
  have hD1 : IsDyadic (2 * 2 ^ K) := ⟨K + 1, hk2, by rw [pow_succ]; ring⟩
  have hD2 : IsDyadic (2 * (2 * 2 ^ K)) := ⟨K + 2, by omega, by rw [pow_succ, pow_succ]; ring⟩
  have hw0 : 0 < w := by omega
  have hr0 : 2 ≤ root w e0 0 := by have := (root_spec he1 he9 0).2; omega
  have hR2 : 2 ≤ R0 w e0 := hr0.trans (root_le_R0 (by norm_num))
  have hR2' : (2 : ℝ) ≤ R0 w e0 := by exact_mod_cast hR2
  have hRA : R0 w e0 < A := by
    have hAr : (A : ℝ) / 2 = 2 ^ K := by rw [hAK]; push_cast; ring
    have : (R0 w e0 : ℝ) < A := by
      have h40 : (0 : ℝ) < 2 ^ 40 := by positivity
      have h1 : ((A : ℝ) / 2 - 1) / 2 ^ 40 ≤ (A : ℝ) / 2 := by
        rw [div_le_iff₀ h40]; nlinarith [(by norm_num : (1 : ℝ) ≤ 2 ^ 40), hAr, pow_pos (by norm_num : (0 : ℝ) < 2) K]
      linarith
    exact_mod_cast this
  have hX1 : (1 : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40 := by linarith
  have hf0 : (0 : ℝ) ≤ (⌊Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌋ : ℝ) := by
    exact_mod_cast Int.floor_nonneg.mpr (Real.logb_nonneg (by norm_num) hX1)
  have hLnn : 0 ≤ (236623599 / 222935164968095780060 : ℝ) *
          ((((A : ℝ) / 2 - 1) / 2 ^ 40) / (R0 w e0 : ℝ)) ^ ((41 : ℝ) / 64) /
        (9330 * (2 + (⌊Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌋ : ℝ))) := by
    apply div_nonneg
    · positivity
    · exact mul_nonneg (by norm_num) (by linarith)
  set L := (236623599 / 222935164968095780060 : ℝ) *
          ((((A : ℝ) / 2 - 1) / 2 ^ 40) / (R0 w e0 : ℝ)) ^ ((41 : ℝ) / 64) /
        (9330 * (2 + (⌊Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌋ : ℝ))) with hLdef
  -- the common exits
  obtain ⟨a1, ha1⟩ := exists_firstExit (H := 2 * (2 * 2 ^ K)) (n := w) (by
    obtain ⟨t, ht⟩ := hreach; exact ⟨t, by omega⟩)
  obtain ⟨a2, ha2⟩ := exists_firstExit (H := 2 * (2 * (2 * 2 ^ K))) (n := w) (by
    obtain ⟨t, ht⟩ := hreach; exact ⟨t, by omega⟩)
  have hroot : ∀ i, IsRoot w (root w e0 i) (e0 + 6 * i) := fun i => (root_spec he1 he9 i).1
  have h1 : ∀ i, i < 3 → FirstExit (2 * (2 * 2 ^ K)) (root w e0 i) a1 := fun i hi =>
    firstExit_root (hroot i) (by have := root_le_R0 (w := w) (e0 := e0) hi; omega) ha1
  have h2 : ∀ i, i < 3 → FirstExit (2 * (2 * (2 * 2 ^ K))) (root w e0 i) a2 := fun i hi =>
    firstExit_root (hroot i) (by have := root_le_R0 (w := w) (e0 := e0) hi; omega) ha2
  have hsets : ∀ i, i < 3 → ∃ Y1 Y2 : Finset ℕ, L ≤ (Y1.card : ℝ) + Y2.card ∧
      (∀ y ∈ Y1, Cone (2 * 2 ^ K) (root w e0 i) a1 y) ∧
      (∀ y ∈ Y2, Cone (2 * (2 * 2 ^ K)) (root w e0 i) a2 y) := fun i hi =>
    root_sets (R := R0 w e0) hAK (root_spec he1 he9 i).2 (root_le_R0 hi) hX (h1 i hi) (h2 i hi)
  choose! Y1 Y2 hY using hsets
  obtain ⟨i, j, hi, hj, hij, hiff⟩ := pigeon3 (fun i => L / 2 ≤ ((Y1 i).card : ℝ))
  have hne := root_ne hw0 hij he1 he9
  have hbi : 2 * root w e0 i < 2 * (2 * 2 ^ K) := by
    have := root_le_R0 (w := w) (e0 := e0) hi; omega
  have hbj : 2 * root w e0 j < 2 * (2 * 2 ^ K) := by
    have := root_le_R0 (w := w) (e0 := e0) hj; omega
  have hbi2 : 2 * root w e0 i < 2 * (2 * (2 * 2 ^ K)) := by omega
  have hbj2 : 2 * root w e0 j < 2 * (2 * (2 * 2 ^ K)) := by omega
  have hZ0 := Z_nonneg (2 * 2 ^ K)
  have hZ0' := Z_nonneg (2 * (2 * 2 ^ K))
  rw [hAK]
  by_cases hq : L / 2 ≤ ((Y1 i).card : ℝ)
  · have hqj := hiff.mp hq
    have := cross_bound (A := 2 * 2 ^ K) (a := a1) hD1 (hroot i) (hroot j) hne hbi hbj
      (by obtain ⟨t, ht⟩ := hreach; exact ⟨t, by omega⟩) (delta0_le hi) (delta0_le hj)
      (delta0_nonneg w e0) hLnn (hY i hi).2.1 (hY j hj).2.1 hq hqj
    nlinarith
  · have hqj : ¬ L / 2 ≤ ((Y1 j).card : ℝ) := fun h => hq (hiff.mpr h)
    have hqi2 : L / 2 ≤ ((Y2 i).card : ℝ) := by
      have := (hY i hi).1; have := not_le.mp hq; linarith
    have hqj2 : L / 2 ≤ ((Y2 j).card : ℝ) := by
      have := (hY j hj).1; have := not_le.mp hqj; linarith
    have := cross_bound (A := 2 * (2 * 2 ^ K)) (a := a2) hD2 (hroot i) (hroot j) hne hbi2 hbj2
      (by obtain ⟨t, ht⟩ := hreach; exact ⟨t, by omega⟩) (delta0_le hi) (delta0_le hj)
      (delta0_nonneg w e0) hLnn (hY i hi).2.2 (hY j hj).2.2 hqi2 hqj2
    nlinarith

/-! ## The choice of `e0` -/

theorem e0_exists {w : ℕ} (hw3 : ¬ 3 ∣ w) : ∃ e0 : ℕ, 1 ≤ e0 ∧ e0 ≤ 6 ∧ (2 ^ e0 * w) % 9 = 7 := by
  have h : w % 9 = 1 ∨ w % 9 = 2 ∨ w % 9 = 4 ∨ w % 9 = 5 ∨ w % 9 = 7 ∨ w % 9 = 8 := by omega
  rcases h with h | h | h | h | h | h
  · exact ⟨4, by norm_num, by norm_num, by omega⟩
  · exact ⟨3, by norm_num, by norm_num, by omega⟩
  · exact ⟨2, by norm_num, by norm_num, by omega⟩
  · exact ⟨5, by norm_num, by norm_num, by omega⟩
  · exact ⟨6, by norm_num, by norm_num, by omega⟩
  · exact ⟨1, by norm_num, by norm_num, by omega⟩

theorem e0_unique {w e e' : ℕ} (he : 1 ≤ e ∧ e ≤ 6 ∧ (2 ^ e * w) % 9 = 7)
    (he' : 1 ≤ e' ∧ e' ≤ 6 ∧ (2 ^ e' * w) % 9 = 7) : e = e' := by
  obtain ⟨a1, a2, a3⟩ := he
  obtain ⟨b1, b2, b3⟩ := he'
  interval_cases e <;> interval_cases e' <;> omega

/-! ## An unbounded orbit -/

theorem exists_seed_root {n : ℕ} (hn : 1 ≤ n)
    (hunb : ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] n) :
    ∃ w : ℕ, w % 2 = 1 ∧ ¬ 3 ∣ w ∧ ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] w := by
  obtain ⟨b, hb, -, hbunb⟩ := L5400.part3 n hn hunb
  have hb0 : b ≠ 0 := by omega
  have hdec := two_pow_padicValNat_mul_oddPart b
  set v := padicValNat 2 b with hv
  set w := oddPart b with hw
  refine ⟨w, L5400.odd_oddPart hb0, ?_, fun M => ?_⟩
  · rintro ⟨m, hm⟩
    have : b = 2 ^ v * (3 * m) := by rw [← hm, hdec]
    have h3 : 3 ∣ b := ⟨2 ^ v * m, by rw [this]; ring⟩
    omega
  · have hTv : collatzT^[v] b = w := by
      conv_lhs => rw [← hdec]
      exact L5400.iterate_T_two_pow_mul v w
    obtain ⟨k, hk⟩ := hbunb (max M b)
    have hvk : v ≤ k := by
      by_contra hlt
      have h1 : collatzT^[k] b = 2 ^ (v - k) * w := by
        have : b = 2 ^ k * (2 ^ (v - k) * w) := by
          rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' (by omega), hdec]
        conv_lhs => rw [this]
        exact L5400.iterate_T_two_pow_mul k _
      have h2 : 2 ^ (v - k) * w ≤ b := by
        calc 2 ^ (v - k) * w ≤ 2 ^ v * w :=
              Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) (Nat.sub_le _ _))
          _ = b := hdec
      have := le_max_right M b
      omega
    refine ⟨k - v, ?_⟩
    rw [show k - v = k - v from rfl, ← hTv, ← Function.iterate_add_apply,
      Nat.sub_add_cancel hvk]
    exact lt_of_le_of_lt (le_max_left _ _) hk

/-! ## The boundedness consumer -/

theorem eventually_lt2 {θ ρ c C : ℝ} (hρ : ρ < θ) (hc : 0 < c) (hC : 0 ≤ C) :
    ∃ A1 : ℕ, ∀ A : ℕ, A1 ≤ A →
      (1 + (Nat.log 2 A : ℝ)) ^ 2 * (C * (A : ℝ) ^ ρ) < c * (A : ℝ) ^ θ := by
  obtain ⟨A1, h1⟩ := L5400.eventually_lt (θ := (ρ + θ) / 2) (ρ := ρ) (c := 1) (C := C)
    (by linarith) one_pos hC
  obtain ⟨A2, h2⟩ := L5400.eventually_lt (θ := θ) (ρ := (ρ + θ) / 2) (c := c) (C := 1)
    (by linarith) hc zero_le_one
  refine ⟨max A1 A2, fun A hA => ?_⟩
  have hs : (0 : ℝ) < 1 + (Nat.log 2 A : ℝ) := by positivity
  have e1 := h1 A ((le_max_left _ _).trans hA)
  have e2 := h2 A ((le_max_right _ _).trans hA)
  calc (1 + (Nat.log 2 A : ℝ)) ^ 2 * (C * (A : ℝ) ^ ρ)
      = (1 + (Nat.log 2 A : ℝ)) * ((1 + (Nat.log 2 A : ℝ)) * (C * (A : ℝ) ^ ρ)) := by ring
    _ < (1 + (Nat.log 2 A : ℝ)) * (1 * (A : ℝ) ^ ((ρ + θ) / 2)) :=
        mul_lt_mul_of_pos_left e1 hs
    _ < c * (A : ℝ) ^ θ := e2

/-- The pair floor of `A` is at least `Q A^(41/64) / (1 + log_2 A)` before
squaring, with `Q` depending only on `R`. -/
theorem lower_form {A R : ℕ} (hA4 : 4 ≤ A) (hR : 1 ≤ R)
    (hX64 : 64 * (R : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40) :
    (236623599 / 222935164968095780060 : ℝ) /
        (((2 : ℝ) ^ 42 * R) ^ ((41 : ℝ) / 64) * 18660) * (A : ℝ) ^ ((41 : ℝ) / 64) /
      (1 + (Nat.log 2 A : ℝ)) ≤
    (236623599 / 222935164968095780060 : ℝ) *
        ((((A : ℝ) / 2 - 1) / 2 ^ 40) / (R : ℝ)) ^ ((41 : ℝ) / 64) /
      (9330 * (2 + (⌊Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌋ : ℝ))) := by
  have hR' : (1 : ℝ) ≤ R := by exact_mod_cast hR
  have hRp : (0 : ℝ) < (2 : ℝ) ^ 42 * R := by positivity
  have hA4' : (4 : ℝ) ≤ A := by exact_mod_cast hA4
  have hApos : (0 : ℝ) < A := by linarith
  set X : ℝ := ((A : ℝ) / 2 - 1) / 2 ^ 40 with hXdef
  have h240 : (2 : ℝ) ^ 40 = 1099511627776 := by norm_num
  have hXA : (A : ℝ) / 2 ^ 42 ≤ X := by
    rw [hXdef, div_le_div_iff₀ (by positivity) (by positivity)]
    have : (2 : ℝ) ^ 42 = 2 ^ 40 * 4 := by norm_num
    rw [this]
    nlinarith [pow_pos (by norm_num : (0 : ℝ) < 2) 40]
  have hXle : X ≤ A := by
    rw [hXdef, div_le_iff₀ (by positivity), h240]
    nlinarith
  have hX1 : (1 : ℝ) ≤ X := by linarith
  set s : ℝ := 1 + (Nat.log 2 A : ℝ) with hs
  have hs0 : 0 < s := by rw [hs]; positivity
  have hm : (⌊Real.logb 2 X⌋ : ℝ) ≤ (Nat.log 2 A : ℝ) := by
    rw [show (⌊Real.logb 2 X⌋ : ℝ) = (Nat.log 2 ⌊X⌋₊ : ℝ) by
      rw [floor_logb_two hX1]; simp]
    exact_mod_cast Nat.log_mono_right (Nat.floor_le_of_le hXle)
  have hm0 : (0 : ℝ) ≤ (⌊Real.logb 2 X⌋ : ℝ) := by
    exact_mod_cast Int.floor_nonneg.mpr (Real.logb_nonneg (by norm_num) hX1)
  have hXR : (A : ℝ) / ((2 : ℝ) ^ 42 * R) ≤ X / R := by
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    calc (A : ℝ) * R = (A / 2 ^ 42) * R * 2 ^ 42 := by field_simp
      _ ≤ X * R * 2 ^ 42 := by
        have := mul_le_mul_of_nonneg_right hXA (by positivity : (0 : ℝ) ≤ R)
        nlinarith [pow_pos (by norm_num : (0 : ℝ) < 2) 42]
      _ = X * (2 ^ 42 * R) := by ring
  have hpow : (A : ℝ) ^ ((41 : ℝ) / 64) / ((2 : ℝ) ^ 42 * R) ^ ((41 : ℝ) / 64) ≤
      (X / R) ^ ((41 : ℝ) / 64) := by
    rw [← Real.div_rpow hApos.le hRp.le]
    exact Real.rpow_le_rpow (by positivity) hXR (by norm_num)
  set c : ℝ := 236623599 / 222935164968095780060 with hc
  have hc0 : 0 < c := by rw [hc]; norm_num
  have hD : (0 : ℝ) < 9330 * (2 + (⌊Real.logb 2 X⌋ : ℝ)) := by positivity
  have := div_le_div₀ (a := c * ((A : ℝ) ^ ((41 : ℝ) / 64) / ((2 : ℝ) ^ 42 * R) ^ ((41 : ℝ) / 64)))
    (b := 18660 * s) (c := c * (X / R) ^ ((41 : ℝ) / 64))
    (d := 9330 * (2 + (⌊Real.logb 2 X⌋ : ℝ)))
    (mul_nonneg hc0.le (Real.rpow_nonneg (by positivity) _))
    (mul_le_mul_of_nonneg_left hpow hc0.le) hD (by rw [hs]; nlinarith)
  refine le_trans (le_of_eq ?_) this
  field_simp

theorem bounded_of_bound {β : ℝ} (hβ : β < (41 : ℝ) / 32)
    (hZ : ∃ (C : ℝ) (A0 : ℕ), ∀ A : ℕ, IsDyadic A → A0 ≤ A → Z A ≤ C * (A : ℝ) ^ β)
    (n : ℕ) (hn : 1 ≤ n) : ∃ M : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ M := by
  by_contra hcon
  have hunb : ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] n := fun M => by
    by_contra h
    exact hcon ⟨M, fun k => not_lt.mp fun hk => h ⟨k, hk⟩⟩
  obtain ⟨w, hw1, hw3, hwunb⟩ := exists_seed_root hn hunb
  obtain ⟨e0, he1, he6, he9⟩ := e0_exists hw3
  obtain ⟨C, A0, hC⟩ := hZ
  have hw0 : 0 < w := by omega
  have hr0 : 2 ≤ root w e0 0 := by have := (root_spec he1 he9 0).2; omega
  have hR2 : 2 ≤ R0 w e0 := hr0.trans (root_le_R0 (by norm_num))
  have hδ : 0 < delta0 w e0 := by
    have : ∀ v : ℕ, 0 < omega v := fun v => by unfold omega; positivity
    unfold delta0
    exact lt_min (lt_min (this _) (this _)) (this _)
  have hRp : (0 : ℝ) < (2 : ℝ) ^ 42 * (R0 w e0 : ℝ) := by
    have : (0 : ℝ) < R0 w e0 := by exact_mod_cast (by omega : 0 < R0 w e0)
    positivity
  have hRq : (0 : ℝ) < ((2 : ℝ) ^ 42 * (R0 w e0 : ℝ)) ^ ((41 : ℝ) / 64) :=
    Real.rpow_pos_of_pos hRp _
  obtain ⟨Q, hQdef⟩ : ∃ Q : ℝ, Q = (236623599 / 222935164968095780060 : ℝ) /
      (((2 : ℝ) ^ 42 * (R0 w e0 : ℝ)) ^ ((41 : ℝ) / 64) * 18660) := ⟨_, rfl⟩
  have hQ0 : 0 < Q := by rw [hQdef]; positivity
  obtain ⟨c0, hc0def⟩ : ∃ c0 : ℝ, c0 = delta0 w e0 * Q ^ 2 := ⟨_, rfl⟩
  have hc00 : 0 < c0 := by rw [hc0def]; positivity
  obtain ⟨Cs, hCs⟩ : ∃ Cs : ℝ, Cs = max C 0 * (1 + (2 : ℝ) ^ β) := ⟨_, rfl⟩
  have hCs0 : 0 ≤ Cs := by rw [hCs]; positivity
  obtain ⟨A1, hA1⟩ := eventually_lt2 (θ := (41 : ℝ) / 32) (ρ := β) hβ hc00 hCs0
  -- a large dyadic height
  obtain ⟨A, hdy, hAge⟩ : ∃ A : ℕ, IsDyadic A ∧ A0 + A1 + 2 ^ 47 * R0 w e0 + 4 ≤ A :=
    ⟨2 ^ (A0 + A1 + 2 ^ 47 * R0 w e0 + 4), ⟨_, by omega, rfl⟩, Nat.lt_two_pow_self.le⟩
  have hdy2 : IsDyadic (2 * A) := by
    obtain ⟨k, hk2, hAk⟩ := hdy
    exact ⟨k + 1, by omega, by rw [hAk, pow_succ]; ring⟩
  have hAr : ((2 : ℝ) ^ 47 * (R0 w e0 : ℝ) + 4 : ℝ) ≤ A := by
    have : 2 ^ 47 * R0 w e0 + 4 ≤ A := by omega
    exact_mod_cast this
  have hApos : (0 : ℝ) < A := by linarith [pow_pos (by norm_num : (0 : ℝ) < 2) 47]
  have hX64 : 64 * (R0 w e0 : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40 := by
    have h240 : (2 : ℝ) ^ 40 = 1099511627776 := by norm_num
    have h247 : (2 : ℝ) ^ 47 = 140737488355328 := by norm_num
    rw [le_div_iff₀ (by positivity), h240]
    rw [h247] at hAr
    linarith
  have hreach : ∃ k : ℕ, 4 * A ≤ collatzT^[k] w := by
    obtain ⟨k, hk⟩ := hwunb (4 * A)
    exact ⟨k, hk.le⟩
  have hpf := pair_floor (w := w) (e0 := e0) (A := A) hw1 he1 he9 hdy hX64 hreach
  -- the upper bound
  have hZA := hC A hdy (by omega)
  have hZ2A := hC (2 * A) hdy2 (by omega)
  have hcast : ((2 * A : ℕ) : ℝ) = 2 * (A : ℝ) := by push_cast; ring
  rw [hcast, Real.mul_rpow (by norm_num) hApos.le] at hZ2A
  have hAβ : 0 ≤ (A : ℝ) ^ β := Real.rpow_nonneg hApos.le _
  have h2β : 0 < (2 : ℝ) ^ β := Real.rpow_pos_of_pos (by norm_num) _
  have hup : Z A + Z (2 * A) ≤ Cs * (A : ℝ) ^ β := by
    have : C * (A : ℝ) ^ β + C * ((2 : ℝ) ^ β * (A : ℝ) ^ β) ≤ Cs * (A : ℝ) ^ β := by
      have e1 : C * (A : ℝ) ^ β + C * ((2 : ℝ) ^ β * (A : ℝ) ^ β) =
          C * ((1 + (2 : ℝ) ^ β) * (A : ℝ) ^ β) := by ring
      have e2 : Cs * (A : ℝ) ^ β = max C 0 * ((1 + (2 : ℝ) ^ β) * (A : ℝ) ^ β) := by
        rw [hCs]; ring
      rw [e1, e2]
      exact mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)
    linarith
  -- the lower bound
  have hLge := lower_form (A := A) (R := R0 w e0) (by omega) (by omega) hX64
  rw [← hQdef] at hLge
  have hs0 : 0 < 1 + (Nat.log 2 A : ℝ) := by positivity
  have hg0 : 0 ≤ Q * (A : ℝ) ^ ((41 : ℝ) / 64) / (1 + (Nat.log 2 A : ℝ)) := by positivity
  have hsq := pow_le_pow_left₀ hg0 hLge 2
  have hlow : delta0 w e0 *
      (Q * (A : ℝ) ^ ((41 : ℝ) / 64) / (1 + (Nat.log 2 A : ℝ))) ^ 2 ≤ Z A + Z (2 * A) :=
    le_trans (mul_le_mul_of_nonneg_left hsq hδ.le) hpf
  have hA2 : ((A : ℝ) ^ ((41 : ℝ) / 64)) ^ 2 = (A : ℝ) ^ ((41 : ℝ) / 32) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hApos.le]
    norm_num
  have hfin : c0 * (A : ℝ) ^ ((41 : ℝ) / 32) ≤
      (1 + (Nat.log 2 A : ℝ)) ^ 2 * (Cs * (A : ℝ) ^ β) := by
    have h1 : delta0 w e0 *
        (Q * (A : ℝ) ^ ((41 : ℝ) / 64) / (1 + (Nat.log 2 A : ℝ))) ^ 2 *
        (1 + (Nat.log 2 A : ℝ)) ^ 2 = c0 * (A : ℝ) ^ ((41 : ℝ) / 32) := by
      rw [← hA2, hc0def]
      field_simp
    rw [← h1]
    have := mul_le_mul_of_nonneg_right (hlow.trans hup) (sq_nonneg (1 + (Nat.log 2 A : ℝ)))
    linarith
  have := hA1 A (by omega)
  linarith

/-! ## The claim -/

theorem claim : statement := by
  refine ⟨fun w _ hw3 => ?_, fun w hw1 hw3 e0 he1 he6 he9 A hA hX hreach =>
    pair_floor hw1 he1 he9 hA hX hreach, fun β hβ hZ n hn => bounded_of_bound hβ hZ n hn⟩
  obtain ⟨e0, he⟩ := e0_exists hw3
  exact ⟨e0, he, fun e' he' => (e0_unique he he').symm⟩

end Collatz.L5419
