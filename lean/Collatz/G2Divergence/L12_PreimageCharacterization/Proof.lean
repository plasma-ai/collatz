/-
Collatz/G2Divergence/L12_PreimageCharacterization/Proof.lean -- proof of
claim L12.

Wiki claim: wiki/theory/g2_divergence/c1/L12_preimage_characterization (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parity case split: for `m ≥ 1`, `n` is a preimage of `m` iff
  `n = 2m`, or `m == 4 (mod 6)` and `n = (m-1)/3`
  (`mem_preimages_iff`): the even branch forces `n = 2m`, and the odd
  branch `3n + 1 = m` with `n` odd forces `m == 4 (mod 6)` (`omega`).
* Exactness: the preimage set is `{2m}` off `4 mod 6` and
  `{2m, (m-1)/3}` on it (`preimages_eq`); the odd preimage's exactness,
  oddness, positivity and distinctness from `2m` are residue
  arithmetic (`omega`).
* Corollary A: the two set forms have `ncard` 1 and 2
  (`ncard_preimages`); `4 mod 6` is even and `1 mod 3`, so odd nodes
  and multiples of 3 have one preimage.
* Corollary B: the mod-18 residue table of `(m-1)/3` is linear
  arithmetic (`omega`).
* `claim` composes the three parts.
-/
import Collatz.G2Divergence.L12_PreimageCharacterization.Statement

namespace Collatz.L12

/-- Parity case split: the preimages of `m ≥ 1` are `2m` and, when
`m == 4 (mod 6)`, `(m-1)/3`. -/
theorem mem_preimages_iff {m n : ℕ} (hm : 1 ≤ m) :
    n ∈ preimages m ↔ (n = 2 * m ∨ (m % 6 = 4 ∧ n = (m - 1) / 3)) := by
  simp only [preimages, Set.mem_ofPred_eq, collatzC]
  split_ifs with h <;> omega

/-- Exactness: the preimage set is `{2m}` off `4 mod 6` and
`{2m, (m-1)/3}` on it. -/
theorem preimages_eq (m : ℕ) (hm : 1 ≤ m) :
    (m % 6 ≠ 4 → preimages m = {2 * m}) ∧
    (m % 6 = 4 → preimages m = {2 * m, (m - 1) / 3}) := by
  constructor
  · intro h
    ext n
    rw [mem_preimages_iff hm, Set.mem_singleton_iff]
    omega
  · intro h
    ext n
    rw [mem_preimages_iff hm, Set.mem_insert_iff, Set.mem_singleton_iff]
    omega

/-- Corollary A: off `4 mod 6` there is exactly one preimage, on it
exactly two. -/
theorem ncard_preimages (m : ℕ) (hm : 1 ≤ m) :
    (m % 6 ≠ 4 → (preimages m).ncard = 1) ∧
    (m % 6 = 4 → (preimages m).ncard = 2) := by
  obtain ⟨h1, h2⟩ := preimages_eq m hm
  constructor
  · intro h
    rw [h1 h, Set.ncard_singleton]
  · intro h
    rw [h2 h, Set.ncard_pair (by omega)]

/-- The full claim L12. -/
theorem claim : statement := by
  refine ⟨?_, ?_, ?_⟩
  · intro m hm
    obtain ⟨h1, h2⟩ := preimages_eq m hm
    refine ⟨h1, fun h => ⟨h2 h, by omega, ?_, by omega, by omega⟩⟩
    rw [Nat.odd_iff]
    omega
  · intro m hm
    obtain ⟨c1, c2⟩ := ncard_preimages m hm
    by_cases h : m % 6 = 4
    · have := c2 h
      refine ⟨Or.inr this, ⟨fun _ => h, fun _ => this⟩, fun _ => by omega,
        fun h' => by omega⟩
    · have := c1 h
      refine ⟨Or.inl this, ⟨fun h' => by omega, fun h' => absurd h' h⟩,
        fun h' => absurd h' h, fun _ => this⟩
  · intro m hm h
    refine ⟨by omega, fun _ => by omega, fun _ => by omega, fun _ => by omega⟩

end Collatz.L12
