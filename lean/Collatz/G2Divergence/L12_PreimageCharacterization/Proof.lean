/-
Collatz/G2Divergence/L12_PreimageCharacterization/Proof.lean -- proof of
claim L12.

Wiki claim: wiki/theory/g2_divergence/c1/L12_preimage_characterization (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parity case split: `collatzC n = m` holds iff `n` is even with
  `n = 2m`, or `n` is odd with `3n + 1 = m` (`collatzC_eq_iff`).
* Even preimages: `2m` is always a positive preimage and the unique
  even one (`two_mul_mem_preimages`).
* Odd preimages: an odd positive preimage exists iff `m == 4 (mod 6)`,
  and then it is `(m-1)/3`, exact, odd and positive
  (`odd_preimage_iff`, `odd_preimage_props`); distinctness is parity.
* Exactness: the preimage set is `{2m}` off `4 mod 6`
  (`preimages_of_ne`) and `{2m, (m-1)/3}` on it (`preimages_of_eq`).
* Corollary A: the two set forms have `ncard` 1 and 2
  (`ncard_preimages_of_ne`, `ncard_preimages_of_eq`); `4 mod 6` is even
  and `1 mod 3`, so odd nodes and multiples of 3 have one preimage.
* Corollary B: writing `m = 18s + r` with `r ∈ {4, 10, 16}`,
  `(m-1)/3 = 6s + 1, 6s + 3, 6s + 5` (`omega`).
* `claim` composes the three parts.
-/
import Collatz.G2Divergence.L12_PreimageCharacterization.Statement

namespace Collatz.L12

/-- Parity case split of `C(n) = m`. -/
theorem collatzC_eq_iff (n m : ℕ) :
    collatzC n = m ↔ (n % 2 = 0 ∧ n = 2 * m) ∨ (n % 2 = 1 ∧ 3 * n + 1 = m) := by
  unfold collatzC
  split_ifs with h <;> omega

/-- Membership in the preimage set, unfolded through the parity split. -/
theorem mem_preimages (n m : ℕ) :
    n ∈ preimages m ↔
      1 ≤ n ∧ ((n % 2 = 0 ∧ n = 2 * m) ∨ (n % 2 = 1 ∧ 3 * n + 1 = m)) := by
  show 1 ≤ n ∧ collatzC n = m ↔ _
  rw [collatzC_eq_iff]

/-- Even preimages: `2m` is a positive preimage of every `m ≥ 1`. -/
theorem two_mul_mem_preimages {m : ℕ} (hm : 1 ≤ m) : 2 * m ∈ preimages m := by
  rw [mem_preimages]
  omega

/-- Odd preimages: an odd positive `n` with `3n + 1 = m` exists iff
`m == 4 (mod 6)`. -/
theorem odd_preimage_iff (m : ℕ) :
    (∃ n : ℕ, 1 ≤ n ∧ n % 2 = 1 ∧ 3 * n + 1 = m) ↔ m % 6 = 4 := by
  constructor
  · rintro ⟨n, -, hn, rfl⟩
    omega
  · intro h
    exact ⟨(m - 1) / 3, by omega, by omega, by omega⟩

/-- In the case `m == 4 (mod 6)`, `(m-1)/3` is exact, odd, positive and
distinct from `2m`. -/
theorem odd_preimage_props {m : ℕ} (h : m % 6 = 4) :
    3 * ((m - 1) / 3) + 1 = m ∧ Odd ((m - 1) / 3) ∧ 1 ≤ (m - 1) / 3 ∧
      (m - 1) / 3 ≠ 2 * m := by
  refine ⟨by omega, ?_, by omega, by omega⟩
  rw [Nat.odd_iff]
  omega

/-- Exactness off `4 mod 6`: the preimage set is `{2m}`. -/
theorem preimages_of_ne {m : ℕ} (hm : 1 ≤ m) (h : m % 6 ≠ 4) :
    preimages m = {2 * m} := by
  ext n
  rw [mem_preimages, Set.mem_singleton_iff]
  constructor
  · rintro ⟨-, ⟨-, rfl⟩ | ⟨hn, rfl⟩⟩
    · rfl
    · exact absurd ((odd_preimage_iff _).mp ⟨n, by omega, hn, rfl⟩) h
  · rintro rfl
    omega

/-- Exactness on `4 mod 6`: the preimage set is `{2m, (m-1)/3}`. -/
theorem preimages_of_eq {m : ℕ} (h : m % 6 = 4) :
    preimages m = {2 * m, (m - 1) / 3} := by
  ext n
  rw [mem_preimages, Set.mem_insert_iff, Set.mem_singleton_iff]
  omega

/-- Corollary A, single case: off `4 mod 6` there is exactly one
preimage. -/
theorem ncard_preimages_of_ne {m : ℕ} (hm : 1 ≤ m) (h : m % 6 ≠ 4) :
    (preimages m).ncard = 1 := by
  rw [preimages_of_ne hm h, Set.ncard_singleton]

/-- Corollary A, branching case: on `4 mod 6` there are exactly two
preimages. -/
theorem ncard_preimages_of_eq {m : ℕ} (h : m % 6 = 4) :
    (preimages m).ncard = 2 := by
  rw [preimages_of_eq h, Set.ncard_pair (odd_preimage_props h).2.2.2.symm]

/-- The exact preimage sets and the odd preimage's properties. -/
theorem preimageSets_holds : preimageSets := by
  intro m hm
  exact ⟨preimages_of_ne hm, fun h => ⟨preimages_of_eq h, odd_preimage_props h⟩⟩

/-- Corollary A: the branching classification mod 6. -/
theorem branching_holds : branching := by
  intro m hm
  by_cases h : m % 6 = 4
  · rw [ncard_preimages_of_eq h]
    refine ⟨Or.inr rfl, iff_of_true rfl h, fun _ => by omega, fun h' => ?_⟩
    omega
  · rw [ncard_preimages_of_ne hm h]
    exact ⟨Or.inl rfl, iff_of_false (by norm_num) h, fun h' => absurd h' h,
      fun _ => rfl⟩

/-- Corollary B: the odd-preimage residue transition mod 18. -/
theorem residueTransition_holds : residueTransition := by
  intro m _ h
  omega

/-- The full claim L12. -/
theorem claim : statement :=
  ⟨preimageSets_holds, branching_holds, residueTransition_holds⟩

end Collatz.L12
