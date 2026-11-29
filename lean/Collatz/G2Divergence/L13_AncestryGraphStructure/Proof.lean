/-
Collatz/G2Divergence/L13_AncestryGraphStructure/Proof.lean -- proof of
claim L13.

Wiki claim: wiki/theory/g2_divergence/c1/L13_ancestry_graph_structure (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Elementary iterate facts: halving undoes doubling
  (`iterate_double`), `0` is fixed (`iterate_zero`), `C` preserves
  positivity, and `{1, 2, 4}` is closed under `C` (`cycle3_iterate`).
* (a) A periodic point of `Anc` has a periodic multiple-of-period
  iterate past its arrival at 1, hence lies on the cycle
  (`periodic_mem_cycle3`); the orbit and exact period of 1 are explicit.
* (b) Onto: `C n ∈ Anc` by shifting the path to 1, and `2n` is a
  preimage in `Anc` (`mapsOnto_proof`). The non-cycle preimages of the
  cycle nodes are residue arithmetic on the parity split (`attachment_proof`);
  the decomposition `Anc = {1, 2, 4} ∪ Tree 8` is the induction on the
  number of steps to 1 (`reach_cycle_or_tree`); the forest properties of
  `Tree r` follow from the cycle's closure and (a)
  (`disjointTrees_proof`).
* (c) By the parity split, a `C`-preimage of a node `2^k m` with `3 ∣ m`
  is `2^(k+1) m` (an odd preimage would be `1 mod 3`), so ancestors are
  `2^k m` by induction on the number of steps (`ancestors_eq`); the count
  is the image of `range (log₂ ⌊x/m⌋ + 1)` under the injective
  `k ↦ 2^k m` (`ray_count`).
* (d) is the explicit orbit `3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1`.
-/
import Mathlib.Algebra.Order.Floor.Semifield
import Mathlib.Dynamics.PeriodicPts.Lemmas
import Collatz.G2Divergence.L13_AncestryGraphStructure.Statement

namespace Collatz.L13

/-! Elementary facts -/

theorem iterate_double (k m : ℕ) : collatzC^[k] (2 ^ k * m) = m := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h : 2 ^ (k + 1) * m = 2 * (2 ^ k * m) := by ring
    rw [Function.iterate_succ_apply, h]
    have : collatzC (2 * (2 ^ k * m)) = 2 ^ k * m := by simp [collatzC]
    rw [this, ih]

theorem iterate_zero (k : ℕ) : collatzC^[k] 0 = 0 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply]
    have : collatzC 0 = 0 := by simp [collatzC]
    rw [this, ih]

theorem collatzC_pos {n : ℕ} (h : 1 ≤ n) : 1 ≤ collatzC n := by
  unfold collatzC
  split_ifs <;> omega

theorem cycle3_step {x : ℕ} (h : x ∈ cycle3) : collatzC x ∈ cycle3 := by
  simp only [cycle3, Set.mem_insert_iff, Set.mem_singleton_iff] at h ⊢
  rcases h with h | h | h <;> subst h <;> decide

theorem cycle3_iterate (k : ℕ) {x : ℕ} (h : x ∈ cycle3) : collatzC^[k] x ∈ cycle3 := by
  induction k generalizing x with
  | zero => exact h
  | succ k ih =>
    rw [Function.iterate_succ_apply]
    exact ih (cycle3_step h)

theorem cycle3_subset : cycle3 ⊆ Anc := by
  intro x hx
  simp only [cycle3, Set.mem_insert_iff, Set.mem_singleton_iff] at hx
  rcases hx with h | h | h <;> subst h
  · exact ⟨le_refl _, 0, rfl⟩
  · exact ⟨by norm_num, 1, by decide⟩
  · exact ⟨by norm_num, 2, by decide⟩

theorem mem_anc_of {n k : ℕ} (hn : 1 ≤ n) (h : collatzC^[k] n = 1) : n ∈ Anc :=
  ⟨hn, k, h⟩

theorem eight_mem_anc : 8 ∈ Anc := ⟨by norm_num, 3, by decide⟩

/-! (a) -/

theorem periodic_mem_cycle3 {x : ℕ} (hx : x ∈ Anc) (p : ℕ) (hp : 0 < p)
    (hper : collatzC^[p] x = x) : x ∈ cycle3 := by
  obtain ⟨_, k, hk⟩ := hx
  have h1 : Function.IsPeriodicPt collatzC p x := hper
  have h2 := h1.mul_const k
  have hle : k ≤ p * k := Nat.le_mul_of_pos_left k hp
  have h3 : collatzC^[p * k - k] (collatzC^[k] x) = x := by
    rw [← Function.iterate_add_apply, Nat.sub_add_cancel hle]
    exact h2
  rw [hk] at h3
  have h4 : collatzC^[p * k - k] 1 ∈ cycle3 := cycle3_iterate _ (by simp [cycle3])
  rwa [h3] at h4

theorem orbit_of_cycle3 {x : ℕ} (h : x ∈ cycle3) : orbit x = {1, 4, 2} := by
  ext y
  constructor
  · rintro ⟨i, rfl⟩
    have := cycle3_iterate i h
    simp only [cycle3, Set.mem_insert_iff, Set.mem_singleton_iff] at this ⊢
    omega
  · intro hy
    simp only [cycle3, Set.mem_insert_iff, Set.mem_singleton_iff] at h hy
    rcases h with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl
    · exact ⟨0, rfl⟩
    · exact ⟨1, by decide⟩
    · exact ⟨2, by decide⟩
    · exact ⟨1, by decide⟩
    · exact ⟨2, by decide⟩
    · exact ⟨0, rfl⟩
    · exact ⟨2, by decide⟩
    · exact ⟨0, rfl⟩
    · exact ⟨1, by decide⟩

theorem uniquePeriodicOrbit_proof : uniquePeriodicOrbit := by
  refine ⟨by decide, by decide, by decide, ?_, ?_⟩
  · have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
    exact Function.minimalPeriod_eq_prime (by decide) (by decide)
  · intro x hx ⟨p, hp, hper⟩
    exact orbit_of_cycle3 (periodic_mem_cycle3 hx p hp hper)

/-! (b) -/

theorem mapsOnto_proof : mapsOnto := by
  ext n
  constructor
  · rintro ⟨x, ⟨hx, k, hk⟩, rfl⟩
    refine ⟨collatzC_pos hx, ?_⟩
    cases k with
    | zero =>
      simp only [Function.iterate_zero, id] at hk
      subst hk
      exact ⟨2, by decide⟩
    | succ k =>
      exact ⟨k, by rwa [Function.iterate_succ_apply] at hk⟩
  · rintro ⟨hn, k, hk⟩
    refine ⟨2 * n, ⟨by omega, k + 1, ?_⟩, by simp [collatzC]⟩
    rw [Function.iterate_succ_apply]
    have : collatzC (2 * n) = n := by simp [collatzC]
    rw [this]
    exact hk

theorem attachment_proof : attachment := by
  refine ⟨cycle3_subset, ?_, ?_, ?_, ?_⟩
  · ext n
    simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false, cycle3,
      Set.mem_insert_iff, Set.mem_singleton_iff]
    rintro ⟨_, hnc, hC⟩
    unfold collatzC at hC
    split_ifs at hC <;> omega
  · ext n
    simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false, cycle3,
      Set.mem_insert_iff, Set.mem_singleton_iff]
    rintro ⟨_, hnc, hC⟩
    unfold collatzC at hC
    split_ifs at hC <;> omega
  · ext n
    simp only [Set.mem_ofPred_eq, Set.mem_singleton_iff, cycle3, Set.mem_insert_iff]
    constructor
    · rintro ⟨_, hnc, hC⟩
      unfold collatzC at hC
      split_ifs at hC <;> omega
    · rintro rfl
      exact ⟨eight_mem_anc, by omega, by decide⟩
  · ext r
    simp only [Set.mem_ofPred_eq, Set.mem_singleton_iff, IsRoot, cycle3,
      Set.mem_insert_iff]
    constructor
    · rintro ⟨_, hnc, hC⟩
      unfold collatzC at hC
      split_ifs at hC <;> omega
    · rintro rfl
      exact ⟨eight_mem_anc, by omega, by decide⟩

theorem reach_cycle_or_tree (k : ℕ) : ∀ n : ℕ, collatzC^[k] n = 1 →
    n ∈ cycle3 ∨ ∃ j : ℕ, collatzC^[j] n = 8 := by
  induction k with
  | zero =>
    intro n h
    simp only [Function.iterate_zero, id] at h
    subst h
    left
    simp [cycle3]
  | succ k ih =>
    intro n h
    rw [Function.iterate_succ_apply] at h
    rcases ih _ h with hc | ⟨j, hj⟩
    · simp only [cycle3, Set.mem_insert_iff, Set.mem_singleton_iff] at hc
      unfold collatzC at hc
      simp only [cycle3, Set.mem_insert_iff, Set.mem_singleton_iff]
      by_cases h8 : n = 8
      · right
        exact ⟨0, h8⟩
      · left
        split_ifs at hc <;> omega
    · right
      exact ⟨j + 1, by rwa [Function.iterate_succ_apply]⟩

theorem tree_subset_anc {r : ℕ} (hr : IsRoot r) : Tree r ⊆ Anc := by
  intro n ⟨hn, k, hk⟩
  obtain ⟨_, j, hj⟩ := hr.1
  refine ⟨hn, j + k, ?_⟩
  rw [Function.iterate_add_apply, hk]
  exact hj

theorem decomposition_proof : decomposition := by
  ext n
  constructor
  · intro hn
    obtain ⟨h1, k, hk⟩ := hn
    rcases reach_cycle_or_tree k n hk with h | ⟨j, hj⟩
    · exact Or.inl h
    · exact Or.inr ⟨h1, j, hj⟩
  · rintro (h | ⟨hn, k, hk⟩)
    · exact cycle3_subset h
    · refine ⟨hn, 3 + k, ?_⟩
      rw [Function.iterate_add_apply, hk]
      decide

theorem tree_not_cycle {r : ℕ} (hr : IsRoot r) {n : ℕ} (hn : n ∈ Tree r) :
    n ∉ cycle3 := by
  intro hc
  obtain ⟨_, k, hk⟩ := hn
  have := cycle3_iterate k hc
  rw [hk] at this
  exact hr.2.1 this

theorem disjointTrees_proof : disjointTrees := by
  refine ⟨fun r hr => ⟨?_, ⟨hr.1.1, 0, rfl⟩, ?_, ?_⟩, ?_, ?_⟩
  · intro n hn
    exact ⟨tree_subset_anc hr hn, tree_not_cycle hr hn⟩
  · rintro n ⟨hn, k, hk⟩ hne
    refine ⟨collatzC_pos hn, ?_⟩
    cases k with
    | zero => exact absurd hk hne
    | succ k => exact ⟨k, by rwa [Function.iterate_succ_apply] at hk⟩
  · intro n hn p hp hper
    exact tree_not_cycle hr hn (periodic_mem_cycle3 (tree_subset_anc hr hn) p hp hper)
  · intro r r' hr hr' hne
    rw [Set.disjoint_left]
    rintro n ⟨hn, k, hk⟩ ⟨_, k', hk'⟩
    -- the orbit of `n` passes through `r` and `r'`; after `r` it stays on the cycle
    rcases le_total k k' with hle | hle
    · have h1 : collatzC^[k' - k] r = r' := by
        rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel hle]
        exact hk'
      cases hd : k' - k with
      | zero =>
        rw [hd] at h1
        exact hne h1
      | succ d =>
        rw [hd, Function.iterate_succ_apply] at h1
        exact hr'.2.1 (h1 ▸ cycle3_iterate d hr.2.2)
    · have h1 : collatzC^[k - k'] r' = r := by
        rw [← hk', ← Function.iterate_add_apply, Nat.sub_add_cancel hle]
        exact hk
      cases hd : k - k' with
      | zero =>
        rw [hd] at h1
        exact hne h1.symm
      | succ d =>
        rw [hd, Function.iterate_succ_apply] at h1
        exact hr.2.1 (h1 ▸ cycle3_iterate d hr'.2.2)
  · intro n hn hnc
    obtain ⟨h1, k, hk⟩ := hn
    rcases reach_cycle_or_tree k n hk with h | ⟨j, hj⟩
    · exact absurd h hnc
    · exact ⟨8, ⟨eight_mem_anc, by simp [cycle3], by simp [cycle3, collatzC]⟩, h1, j, hj⟩

/-! (c) -/

theorem ancestor_form {m : ℕ} (hm : 3 ∣ m) (j : ℕ) :
    ∀ n : ℕ, collatzC^[j] n = m → ∃ k : ℕ, n = 2 ^ k * m := by
  induction j with
  | zero =>
    intro n h
    exact ⟨0, by simpa using h⟩
  | succ j ih =>
    intro n h
    rw [Function.iterate_succ_apply] at h
    obtain ⟨k, hk⟩ := ih _ h
    have h3 : 3 ∣ 2 ^ k * m := Dvd.dvd.mul_left hm _
    refine ⟨k + 1, ?_⟩
    unfold collatzC at hk
    split_ifs at hk with he
    · rw [pow_succ]
      nlinarith [hk, Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero he)]
    · omega

theorem ancestors_eq {m : ℕ} (hm : 1 ≤ m) (h3 : 3 ∣ m) :
    ancestors m = {n : ℕ | ∃ k : ℕ, n = 2 ^ k * m} := by
  ext n
  constructor
  · rintro ⟨_, j, hj⟩
    exact ancestor_form h3 j n hj
  · rintro ⟨k, rfl⟩
    exact ⟨Nat.mul_pos ((by positivity)) hm, k, iterate_double k m⟩

theorem ray_count {m : ℕ} (hm : 1 ≤ m) (h3 : 3 ∣ m) (x : ℕ) (hx : m ≤ x) :
    (ancestors m ∩ {n : ℕ | n ≤ x}).ncard = Nat.log 2 (x / m) + 1 := by
  have hq : x / m ≠ 0 := by
    have := (Nat.le_div_iff_mul_le hm).2 (by omega : 1 * m ≤ x)
    omega
  have hset : ancestors m ∩ {n : ℕ | n ≤ x} =
      ((Finset.range (Nat.log 2 (x / m) + 1)).image (fun k => 2 ^ k * m) : Finset ℕ) := by
    rw [ancestors_eq hm h3]
    ext n
    simp only [Set.mem_inter_iff, Set.mem_ofPred_eq, Finset.coe_image, Finset.coe_range,
      Set.mem_image, Set.mem_Iio]
    constructor
    · rintro ⟨⟨k, rfl⟩, hle⟩
      refine ⟨k, ?_, rfl⟩
      have : 2 ^ k ≤ x / m := (Nat.le_div_iff_mul_le hm).2 hle
      have := (Nat.le_log_iff_pow_le (by norm_num) hq).2 this
      omega
    · rintro ⟨k, hk, rfl⟩
      refine ⟨⟨k, rfl⟩, ?_⟩
      have := (Nat.le_log_iff_pow_le (by norm_num) hq).1 (by omega : k ≤ Nat.log 2 (x / m))
      exact (Nat.le_div_iff_mul_le hm).1 this
  rw [hset, Set.ncard_coe_finset, Finset.card_image_of_injective, Finset.card_range]
  intro a b hab
  exact Nat.pow_right_injective (le_refl 2) (Nat.eq_of_mul_eq_mul_right hm hab)

theorem rayEquality_proof : rayEquality := by
  intro m hm h3
  refine ⟨ancestors_eq hm h3, fun x hx => ?_⟩
  rw [ray_count hm h3 x hx]
  have hm' : (0 : ℚ) < m := by exact_mod_cast hm
  have hge : (1 : ℚ) ≤ (x : ℚ) / m := by
    rw [le_div_iff₀ hm']
    exact_mod_cast (by omega : 1 * m ≤ x)
  rw [Int.log_of_one_le_right 2 hge, Nat.floor_div_eq_div]
  push_cast
  ring

/-! The full claim -/

/-- The full claim L13. -/
theorem claim : statement := by
  refine ⟨uniquePeriodicOrbit_proof, ⟨mapsOnto_proof, attachment_proof,
    disjointTrees_proof, decomposition_proof⟩, rayEquality_proof, ?_⟩
  exact ⟨by norm_num, 7, by decide⟩

end Collatz.L13
