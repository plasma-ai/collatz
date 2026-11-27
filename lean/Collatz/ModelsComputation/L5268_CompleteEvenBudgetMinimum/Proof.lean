/-
Collatz/ModelsComputation/L5268_CompleteEvenBudgetMinimum/Proof.lean -- proof of claim L5268.

Wiki claim: wiki/theory/models_computation/source_elimination/L5268_complete_even_budget_minimum
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Words and the initial O chain: `run_append`, `run_replicate_true_iff`
  (an O-only word of length `k` is legal exactly when `k ≤ v3(z+1)` and
  then returns `q_k`), and the split of every word at its first E
  (`word_split`).
* The reachable set decomposes at the first E: `reach_zero` is the odd
  chain heads and `reach_succ` adds the sets `reach d (2 q_j)`;
  finiteness follows by induction on `d` (`reach_finite`).
* Canonical attainment: a head with `3 ∣ h + 1` is beaten by appending
  an O letter (`exists_smaller`), so the least head has `3 ∤ h + 1`
  (`attainment_proof`).
* The recurrence is the infimum over the decomposition
  (`minHead_zero`, `minHead_succ`, `recurrence_proof`).
* The one-doubling formula: `bmin (2 q_j)` is infinity for `j < v`
  (`bmin_double_chain`, from `bmin_zero_even`) and `2^s (2q+1) / 3^s` for
  `j = v` (`bmin_pos`), assembled in `oneDoubling_proof`.
* The strict-improvement criterion is the elementary comparison of
  `2^s (2q+1) / 3^s` with `q + 1` (`strictImprovement_proof`).
-/
import Collatz.ModelsComputation.L5268_CompleteEvenBudgetMinimum.Statement

namespace Collatz.L5268

/-! Words and the initial O chain -/

theorem run_append (u w : List Bool) (z : ℕ) :
    run (u ++ w) z = (run u z).bind (run w) := by
  induction u generalizing z with
  | nil => simp [run]
  | cons b u ih => cases h : invStep b z <;> simp [run, h, ih]

theorem run_replicate_true_iff (k z x : ℕ) :
    run (List.replicate k true) z = some x ↔ ∃ m, z + 1 = 3 ^ k * m ∧ x + 1 = 2 ^ k * m := by
  induction k generalizing z with
  | zero => simp [run]; omega
  | succ k ih =>
    rw [List.replicate_succ]
    by_cases hz : z % 3 = 2
    · have hy : invStep true z = some ((2 * z - 1) / 3) := by simp [invStep, hz]
      simp only [run, hy, Option.bind_some]
      rw [ih]
      constructor
      · rintro ⟨m, h1, h2⟩
        obtain ⟨t, ht⟩ : ∃ t, z + 1 = 3 * t := ⟨(z + 1) / 3, by omega⟩
        have h3 : (2 * z - 1) / 3 + 1 = 2 * t := by omega
        rw [h3] at h1
        have hd : 3 ^ k ∣ t := by
          have : 3 ^ k ∣ 2 * t := ⟨m, h1⟩
          exact (Nat.Coprime.pow_left k (by norm_num : Nat.Coprime 3 2)).dvd_of_dvd_mul_left this
        obtain ⟨t', rfl⟩ := hd
        refine ⟨t', ?_, ?_⟩
        · rw [ht]; ring
        · have : m = 2 * t' := by
            have h4 : 3 ^ k * (2 * t') = 3 ^ k * m := by rw [← h1]; ring
            exact (Nat.eq_of_mul_eq_mul_left (by positivity) h4).symm
          rw [h2, this]; ring
      · rintro ⟨m, h1, h2⟩
        have hP : 3 ^ (k + 1) * m = 3 * (3 ^ k * m) := by ring
        have hp : 1 ≤ 3 ^ k * m := by
          rcases Nat.eq_zero_or_pos (3 ^ k * m) with h | h <;> omega
        refine ⟨2 * m, ?_, ?_⟩
        · have : (2 * z - 1) / 3 + 1 = 2 * (3 ^ k * m) := by omega
          rw [this]; ring
        · rw [h2]; ring
    · have hy : invStep true z = none := by simp [invStep, hz]
      simp only [run, hy, Option.bind_none]
      constructor
      · intro h; cases h
      · rintro ⟨m, h1, h2⟩
        exfalso
        have hP : 3 ^ (k + 1) * m = 3 * (3 ^ k * m) := by ring
        omega

theorem qchain_of_eq (k z m : ℕ) (h : z + 1 = 3 ^ k * m) : qchain z k = 2 ^ k * m - 1 := by
  simp only [qchain]
  rw [h, show 2 ^ k * (3 ^ k * m) = 3 ^ k * (2 ^ k * m) by ring,
    Nat.mul_div_cancel_left _ (by positivity)]

theorem run_replicate_true_chain (k z x : ℕ) :
    run (List.replicate k true) z = some x ↔ k ≤ padicValNat 3 (z + 1) ∧ x = qchain z k := by
  rw [run_replicate_true_iff]
  have hz : z + 1 ≠ 0 := by omega
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  constructor
  · rintro ⟨m, h1, h2⟩
    have hm : 1 ≤ m := by
      rcases Nat.eq_zero_or_pos m with h | h
      · subst h; simp at h1
      · exact h
    refine ⟨?_, ?_⟩
    · rw [← padicValNat_dvd_iff_le hz]; exact ⟨m, h1⟩
    · rw [qchain_of_eq k z m h1]; omega
  · rintro ⟨hk, hx⟩
    obtain ⟨m, h1⟩ : 3 ^ k ∣ z + 1 := (padicValNat_dvd_iff_le hz).2 hk
    have hm : 1 ≤ m := by
      rcases Nat.eq_zero_or_pos m with h | h
      · subst h; simp at h1
      · exact h
    have hpos : 1 ≤ 2 ^ k * m := Nat.mul_pos (by positivity) hm
    refine ⟨m, h1, ?_⟩
    rw [hx, qchain_of_eq k z m h1]; omega

theorem word_split (w : List Bool) :
    (∃ k, w = List.replicate k true) ∨
      ∃ k w', w = List.replicate k true ++ false :: w' := by
  induction w with
  | nil => exact Or.inl ⟨0, rfl⟩
  | cons b w ih =>
    cases b
    · exact Or.inr ⟨0, w, rfl⟩
    · rcases ih with ⟨k, rfl⟩ | ⟨k, w', rfl⟩
      · exact Or.inl ⟨k + 1, rfl⟩
      · exact Or.inr ⟨k + 1, w', rfl⟩

/-! The decomposition of the reachable set at the first E -/

/-- The odd heads of the initial O chain. -/
def chainHeads (z : ℕ) : Set ℕ :=
  {h | Odd h ∧ ∃ j ∈ Finset.range (padicValNat 3 (z + 1) + 1), h = qchain z j}

theorem chainHeads_finite (z : ℕ) : (chainHeads z).Finite := by
  refine ((Finset.range (padicValNat 3 (z + 1) + 1)).finite_toSet.image (qchain z)).subset ?_
  rintro h ⟨-, j, hj, rfl⟩
  exact ⟨j, hj, rfl⟩

theorem chainHeads_subset_reach (d z : ℕ) : chainHeads z ⊆ reach d z := by
  rintro h ⟨ho, j, hj, rfl⟩
  refine ⟨ho, List.replicate j true, by simp [List.count_replicate], ?_⟩
  rw [run_replicate_true_chain]
  exact ⟨by simpa [Nat.lt_succ_iff] using hj, rfl⟩

theorem mem_reach_cases {d z h : ℕ} (hh : h ∈ reach d z) :
    h ∈ chainHeads z ∨ ∃ d', d = d' + 1 ∧
      ∃ j ∈ Finset.range (padicValNat 3 (z + 1) + 1), h ∈ reach d' (2 * qchain z j) := by
  obtain ⟨ho, w, hw, hr⟩ := hh
  rcases word_split w with ⟨k, rfl⟩ | ⟨k, w', rfl⟩
  · left
    rw [run_replicate_true_chain] at hr
    exact ⟨ho, k, by simpa [Nat.lt_succ_iff] using hr.1, hr.2⟩
  · right
    rw [run_append] at hr
    cases hk : run (List.replicate k true) z with
    | none => simp [hk] at hr
    | some x =>
      rw [hk] at hr
      rw [run_replicate_true_chain] at hk
      simp only [Option.bind_some, run, invStep] at hr
      refine ⟨d - 1, ?_, k, by simpa [Nat.lt_succ_iff] using hk.1, ho, w', ?_, ?_⟩
      · simp [List.count_append, List.count_replicate] at hw; omega
      · simp [List.count_append, List.count_replicate] at hw; omega
      · rw [hk.2] at hr; exact hr

theorem reach_zero (z : ℕ) : reach 0 z = chainHeads z := by
  refine Set.Subset.antisymm (fun h hh => ?_) (chainHeads_subset_reach 0 z)
  rcases mem_reach_cases hh with h1 | ⟨d', hd', -⟩
  · exact h1
  · omega

theorem reach_succ (d z : ℕ) :
    reach (d + 1) z = chainHeads z ∪
      ⋃ j ∈ Finset.range (padicValNat 3 (z + 1) + 1), reach d (2 * qchain z j) := by
  refine Set.Subset.antisymm (fun h hh => ?_) (Set.union_subset (chainHeads_subset_reach _ z) ?_)
  · rcases mem_reach_cases hh with h1 | ⟨d', hd', j, hj, hmem⟩
    · exact Or.inl h1
    · have : d' = d := by omega
      subst this
      exact Or.inr (Set.mem_iUnion₂.2 ⟨j, hj, hmem⟩)
  · intro h hh
    obtain ⟨j, hj, ⟨ho, w', hw, hr⟩⟩ := Set.mem_iUnion₂.1 hh
    refine ⟨ho, List.replicate j true ++ false :: w', ?_, ?_⟩
    · simp [List.count_append, List.count_replicate]; omega
    · rw [run_append, (run_replicate_true_chain _ _ _).2
        ⟨by simpa [Nat.lt_succ_iff] using hj, rfl⟩]
      simpa [run, invStep] using hr

theorem reach_finite (z d : ℕ) : (reach d z).Finite := by
  induction d generalizing z with
  | zero => rw [reach_zero]; exact chainHeads_finite z
  | succ d ih =>
    rw [reach_succ]
    exact (chainHeads_finite z).union
      (Set.Finite.biUnion (Finset.range _).finite_toSet fun j _ => ih _)

/-! The recurrence -/

theorem iInf_chainHeads (z : ℕ) :
    (⨅ h ∈ chainHeads z, ((h + 1 : ℕ) : ℕ∞)) = bmin z := by
  refine le_antisymm (le_iInf₂ fun j hj => ?_) (le_iInf₂ fun h hh => ?_)
  · by_cases ho : Odd (qchain z j)
    · simp only [ho, ite_true]
      exact iInf₂_le (qchain z j) ⟨ho, j, hj, rfl⟩
    · simp [ho]
  · obtain ⟨ho, j, hj, rfl⟩ := hh
    refine (iInf₂_le j hj).trans ?_
    simp [ho]

theorem minHead_zero (z : ℕ) : minHead 0 z = bmin z := by
  rw [minHead, reach_zero, iInf_chainHeads]

theorem minHead_succ (d z : ℕ) :
    minHead (d + 1) z = min (bmin z)
      (⨅ j ∈ Finset.range (padicValNat 3 (z + 1) + 1), minHead d (2 * qchain z j)) := by
  rw [minHead, reach_succ, iInf_union, iInf_chainHeads]
  congr 1
  simp only [minHead, Set.mem_iUnion, iInf_exists]
  rw [iInf_comm]
  refine iInf_congr fun j => ?_
  rw [iInf_comm]

/-! Canonical attainment -/

theorem exists_smaller {d z h : ℕ} (hh : h ∈ reach d z) (h3 : 3 ∣ h + 1) :
    ∃ h' ∈ reach d z, h' < h := by
  obtain ⟨ho, w, hw, hr⟩ := hh
  have ho' := Nat.odd_iff.1 ho
  have h2 : h % 3 = 2 := by omega
  have hpos : 1 ≤ h := by omega
  refine ⟨(2 * h - 1) / 3, ⟨?_, w ++ [true], ?_, ?_⟩, by omega⟩
  · rw [Nat.odd_iff]; omega
  · simpa using hw
  · rw [run_append, hr]
    simp [run, invStep, h2]

theorem attainment_proof : attainment := by
  intro z d _
  refine ⟨fun h => by simp [minHead, h], fun hne => ?_⟩
  have hmem : sInf (reach d z) ∈ reach d z := Nat.sInf_mem hne
  refine ⟨sInf (reach d z), hmem, le_antisymm (iInf₂_le _ hmem) (le_iInf₂ fun h hh => ?_), ?_⟩
  · exact_mod_cast Nat.succ_le_succ (Nat.sInf_le hh)
  · intro h3
    obtain ⟨h', hh', hlt⟩ := exists_smaller hmem h3
    exact absurd (Nat.sInf_le hh') (by omega)

/-! The one-doubling formula -/

theorem chain_data {n i : ℕ} (hi : i ≤ padicValNat 3 (n + 1)) :
    ∃ m, 1 ≤ m ∧ n + 1 = 3 ^ i * m ∧ 2 ^ i * (n + 1) / 3 ^ i = 2 ^ i * m := by
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  obtain ⟨m, h1⟩ : 3 ^ i ∣ n + 1 := (padicValNat_dvd_iff_le (by omega)).2 hi
  have hm : 1 ≤ m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · subst h; simp at h1
    · exact h
  refine ⟨m, hm, h1, ?_⟩
  rw [h1, show 2 ^ i * (3 ^ i * m) = 3 ^ i * (2 ^ i * m) by ring,
    Nat.mul_div_cancel_left _ (by positivity)]

theorem bmin_pos {n : ℕ} (hs : 1 ≤ padicValNat 3 (n + 1)) :
    bmin n = ((2 ^ padicValNat 3 (n + 1) * (n + 1) / 3 ^ padicValNat 3 (n + 1) : ℕ) : ℕ∞) := by
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  set s := padicValNat 3 (n + 1) with hsdef
  obtain ⟨u, hu, hnu, hEu⟩ := chain_data (n := n) (i := s) le_rfl
  refine le_antisymm ?_ (le_iInf₂ fun i hi => ?_)
  · have hmem : s ∈ Finset.range (s + 1) := by simp
    refine (iInf₂_le s hmem).trans ?_
    have hq : qchain n s = 2 ^ s * u - 1 := qchain_of_eq s n u hnu
    have hpos : 1 ≤ 2 ^ s * u := Nat.mul_pos (by positivity) hu
    have hev : 2 ∣ 2 ^ s * u := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) u
    have hodd : Odd (qchain n s) := by rw [Nat.odd_iff, hq]; omega
    simp only [hodd, ite_true]
    rw [hq, hEu]
    exact_mod_cast le_of_eq (by omega)
  · have hi' : i ≤ s := by simpa [Nat.lt_succ_iff] using hi
    obtain ⟨m, hm, hnm, hEm⟩ := chain_data (n := n) (i := i) hi'
    rw [hEu]
    by_cases ho : Odd (qchain n i)
    · simp only [ho, ite_true]
      rw [qchain_of_eq i n m hnm]
      have hpos : 1 ≤ 2 ^ i * m := Nat.mul_pos (by positivity) hm
      have hmu : m = 3 ^ (s - i) * u := by
        have : 3 ^ i * m = 3 ^ i * (3 ^ (s - i) * u) := by
          rw [← hnm, hnu, ← mul_assoc, ← pow_add, Nat.add_sub_cancel' hi']
        exact Nat.eq_of_mul_eq_mul_left (by positivity) this
      have hle : 2 ^ s * u ≤ 2 ^ i * m := by
        have h2 : 2 ^ s = 2 ^ i * 2 ^ (s - i) := by rw [← pow_add, Nat.add_sub_cancel' hi']
        have h3 : 2 ^ (s - i) ≤ 3 ^ (s - i) := Nat.pow_le_pow_left (by norm_num) _
        rw [hmu, h2, ← mul_assoc]
        exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ h3)
      exact_mod_cast (by omega : 2 ^ s * u ≤ 2 ^ i * m - 1 + 1)
    · simp [ho]

theorem bmin_zero_even {n : ℕ} (hs : padicValNat 3 (n + 1) = 0) (hn : n % 2 = 0) :
    bmin n = ⊤ := by
  simp [bmin, hs, qchain, Nat.odd_iff, hn]

theorem padicValNat_double_chain {z j : ℕ} (hj : j < padicValNat 3 (z + 1)) :
    padicValNat 3 (2 * qchain z j + 1) = 0 := by
  obtain ⟨m, hm, h1, -⟩ := chain_data (n := z) (i := j) hj.le
  obtain ⟨m', hm', h2, -⟩ := chain_data (n := z) (i := j + 1) hj
  have hmm : m = 3 * m' := by
    have : 3 ^ j * m = 3 ^ j * (3 * m') := by rw [← h1, h2]; ring
    exact Nat.eq_of_mul_eq_mul_left (by positivity) this
  have hq : qchain z j = 2 ^ j * m - 1 := qchain_of_eq j z m h1
  have hpos : 1 ≤ 2 ^ j * m := Nat.mul_pos (by positivity) hm
  apply padicValNat.eq_zero_of_not_dvd
  rw [hq, hmm]
  have : 2 ^ j * (3 * m') = 3 * (2 ^ j * m') := by ring
  omega

theorem bmin_double_chain {z j : ℕ} (hj : j < padicValNat 3 (z + 1)) :
    bmin (2 * qchain z j) = ⊤ :=
  bmin_zero_even (padicValNat_double_chain hj) (by omega)

theorem recurrence_proof : recurrence := by
  intro z _
  exact ⟨minHead_zero z, fun d => minHead_succ d z⟩

theorem oneDoubling_proof : oneDoubling := by
  intro z _
  have key : minHead 1 z = min (bmin z)
      (bmin (2 * qchain z (padicValNat 3 (z + 1)))) := by
    rw [minHead_succ]
    simp only [minHead_zero]
    congr 1
    rw [Finset.range_add_one, Finset.iInf_insert]
    have : (⨅ j ∈ Finset.range (padicValNat 3 (z + 1)), bmin (2 * qchain z j)) = ⊤ :=
      iInf₂_eq_top.2 fun j hj => bmin_double_chain (Finset.mem_range.1 hj)
    rw [this, inf_top_eq]
  refine ⟨fun hs => ?_, fun hs => ?_⟩
  · rw [key, bmin_pos (n := 2 * qchain z (padicValNat 3 (z + 1))) (by omega)]
    rfl
  · rw [key, bmin_zero_even (n := 2 * qchain z (padicValNat 3 (z + 1))) (by omega) (by omega)]
    simp

theorem pow_nine_le (s : ℕ) (hs : 2 ≤ s) : 9 * 2 ^ s ≤ 4 * 3 ^ s := by
  induction s, hs using Nat.le_induction with
  | base => norm_num
  | succ s _ ih => rw [pow_succ, pow_succ]; omega

theorem strictImprovement_proof : strictImprovement := by
  intro q _ hq _
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  set s := padicValNat 3 (2 * q + 1) with hsdef
  obtain ⟨u, hu, hnu, hEu⟩ := chain_data (n := 2 * q) (i := s) le_rfl
  have hE : evenTerm q = 2 ^ s * u := hEu
  constructor
  · rintro ⟨hs, hlt⟩
    by_cases hs1 : s = 1
    · rw [hE, hs1] at hlt
      rw [hs1] at hnu
      omega
    · have h2 : 2 ≤ s := by omega
      have : 3 ^ 2 ∣ 2 * q + 1 := by
        rw [hnu]; exact Dvd.dvd.mul_right (pow_dvd_pow 3 h2) u
      omega
  · intro h4
    have h2 : 2 ≤ s := by
      rw [hsdef, ← padicValNat_dvd_iff_le (by omega)]
      omega
    refine ⟨by omega, ?_⟩
    rw [hE]
    have := pow_nine_le s h2
    have h5 : 9 * (2 ^ s * u) ≤ 4 * (3 ^ s * u) := by nlinarith
    omega

theorem claim : statement :=
  ⟨fun z d _ => reach_finite z d, attainment_proof, recurrence_proof, oneDoubling_proof,
    strictImprovement_proof⟩

end Collatz.L5268
