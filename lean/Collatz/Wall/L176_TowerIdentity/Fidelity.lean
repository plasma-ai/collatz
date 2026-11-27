/-
Collatz/Wall/L176_TowerIdentity/Fidelity.lean -- statement-fidelity
suite for claim L176 (tower identity).

Wiki statement (wiki/theory/wall/sign_datum/L176_tower_identity): the
backward-tree conventions with the channel R(w) and its generation
recursion, the rho identification, the tower identity (i) with its
root-normalized pullback (ii), the channel-determines-cuts refutation
(exhibit N = 121, structural clause, robust N = 13, least
both-nonvacuous N = 11 under the stated fences), the generation-1
degeneracy with depth-2 nondegeneracy, and the c = -1 mirror
witnesses. The definition pins fix the vocabulary against an
independent transcription of the card's setting; the ledger pins
reproduce the proof page's witness tuples digit-for-digit
(kernel-checked); the consequence probes run the theorems on
realization data the card itself supplies (the c = -1 all-ones
1-loop, on which the tower identity meets Wall/Common's bar
attainment `rho_const_one` through the rho identification); the
orientation probe checks the reversal reading of "rho along the
chain" on the exhibit chain (the reversed backward chain satisfies
the INTO-1 step equations of Wall/Common's chains cards). The guard
pin documents the `ladder` junk value at v = 0 (never consumed:
chain values are odd).
-/
import Collatz.Wall.L176_TowerIdentity.Proof

namespace Collatz.L176

/-! ### Part delivery: the claim proves each named part -/

private theorem pin_1 : channelRecursion := claim.1
private theorem pin_2 : rhoIdentification := claim.2.1
private theorem pin_3 : ladderMax := claim.2.2.1
private theorem pin_4 : towerIdentity := claim.2.2.2.1
private theorem pin_5 : pullbackCut := claim.2.2.2.2.1
private theorem pin_6 : exhibit := claim.2.2.2.2.2.1
private theorem pin_7 : noFaithfulFiltration := claim.2.2.2.2.2.2.1
private theorem pin_8 : witnessThirteen := claim.2.2.2.2.2.2.2.1
private theorem pin_9 : leastWitness := claim.2.2.2.2.2.2.2.2.1
private theorem pin_10 : degeneracyGenOne := claim.2.2.2.2.2.2.2.2.2.1
private theorem pin_11 : depthTwoNondegenerate := claim.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_12 : mirrorDepthOne := claim.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_13 : mirrorUnitsDepthTwo := claim.2.2.2.2.2.2.2.2.2.2.2.2

/-! ### Definition pins

The card's setting: children of an odd node `v` are the odd positive
`(2^s v - c)/3` with `s ≥ 1` (equivalently `3 v' = 2^s v - c`); the
channel's closed sum; the ladder as `max {i : 2^i v ≤ 3^b N}` with
`-1` on vacuous cuts. -/

/-- `bChain` unfolds to exactly the fenced generation-step form. -/
private theorem pin_14 (c : ℤ) (N r : ℕ) (w v : ℕ → ℕ) :
    bChain c N r w v ↔
      v 0 = N ∧ (∀ j ≤ r, Odd (v j)) ∧ (∀ j < r, 1 ≤ w j) ∧
        ∀ j < r, 3 * (v (j + 1) : ℤ) = 2 ^ w j * (v j : ℤ) - c :=
  Iff.rfl

/-- `chR` unfolds to the card's closed sum (zero-indexed): term
`m` carries `3^m` against the 2-power of the suffix letter sum. -/
private theorem pin_15 (r : ℕ) (w : ℕ → ℕ) :
    chR r w
      = ∑ m ∈ Finset.range r, 3 ^ m * 2 ^ (∑ k ∈ Finset.Ico (m + 1) r, w k) :=
  rfl

/-- The card's `E(w)` is the shared chains layer's word sum. -/
private theorem pin_16 (r : ℕ) (w : ℕ → ℕ) : wE w r = ∑ k ∈ Finset.range r, w k := rfl

/-- The ladder's max-characterization, at the exhibit: every cut index
at or below the recorded entry fires, none above (the `ladderMax` part
run at `v = 107`, `N = 121`, `b = 2`, recorded entry 3). -/
private theorem pin_17 : (∀ i : ℕ, 2 ^ i * 107 ≤ 3 ^ 2 * 121 ↔ (i : ℤ) ≤ 3) := by
  have h := (claim.2.2.1 121 107 2 (by norm_num)).1
  have hl : ladder 121 107 2 = 3 := by decide
  simpa [hl] using h

/-! ### Ledger pins: the proof page's witness tuples,
digit-for-digit -/

/-- Exhibit ladders (b = 0..4): `(0, 1, 3, 4, 6)` vs
`(-1, -1, -1, -1, 0)`. -/
private theorem pin_18 :
    (ladder 121 107 0, ladder 121 107 1, ladder 121 107 2,
      ladder 121 107 3, ladder 121 107 4) = (0, 1, 3, 4, 6) ∧
    (ladder 121 6883 0, ladder 121 6883 1, ladder 121 6883 2,
      ladder 121 6883 3, ladder 121 6883 4) = (-1, -1, -1, -1, 0) := by
  decide

/-- N = 13 ladders: `(0, 1, 3, 4, 6)` vs `(-1, -1, -1, -1, 0)`. -/
private theorem pin_19 :
    (ladder 13 11 0, ladder 13 11 1, ladder 13 11 2, ladder 13 11 3,
      ladder 13 11 4) = (0, 1, 3, 4, 6) ∧
    (ladder 13 739 0, ladder 13 739 1, ladder 13 739 2, ladder 13 739 3,
      ladder 13 739 4) = (-1, -1, -1, -1, 0) := by
  decide

/-- N = 11 ladders: `(0, 1, 3, 5, 6)` vs `(-1, -1, -1, -1, 0)`. -/
private theorem pin_20 :
    (ladder 11 9 0, ladder 11 9 1, ladder 11 9 2, ladder 11 9 3,
      ladder 11 9 4) = (0, 1, 3, 5, 6) ∧
    (ladder 11 625 0, ladder 11 625 1, ladder 11 625 2, ladder 11 625 3,
      ladder 11 625 4) = (-1, -1, -1, -1, 0) := by
  decide

/-- Mirror ladders: depth-1 `(-1, 1, 2, 4)` vs `(-1, -1, 0, 2)`
(b ≤ 3); units depth-2 `(-1, -1, 1, 2, 4)` vs all-vacuous (b ≤ 4). -/
private theorem pin_21 :
    (ladder 5 7 0, ladder 5 7 1, ladder 5 7 2, ladder 5 7 3)
      = (-1, 1, 2, 4) ∧
    (ladder 5 27 0, ladder 5 27 1, ladder 5 27 2, ladder 5 27 3)
      = (-1, -1, 0, 2) ∧
    (ladder 5 19 0, ladder 5 19 1, ladder 5 19 2, ladder 5 19 3,
      ladder 5 19 4) = (-1, -1, 1, 2, 4) ∧
    (ladder 5 1139 0, ladder 5 1139 1, ladder 5 1139 2, ladder 5 1139 3,
      ladder 5 1139 4) = (-1, -1, -1, -1, -1) := by
  decide

/-- The exhibit channels as the closed sum evaluates them:
`R((2,1)) = 2 + 3 = 5 = R((8,1))`, and the depth-2 channel varies
(`R((2,3)) = 11`). -/
private theorem pin_22 : chR 2 (pairW 2 1) = 5 ∧ chR 2 (pairW 8 1) = 5 ∧
    chR 2 (pairW 2 3) = 11 := by
  refine ⟨?_, ?_, ?_⟩ <;> rw [chR_pair] <;> norm_num

/-! ### Consequence probes -/

/-- The c = -1 all-ones 1-loop is a backward chain at every depth
(the card's realization data: `3·1 = 2^1·1 + 1`). -/
theorem oneLoop_bChain (r : ℕ) :
    bChain (-1) 1 r (fun _ => 1) fun _ => 1 := by
  refine ⟨rfl, fun _ _ => odd_one, fun _ _ => le_rfl, fun j _ => ?_⟩
  norm_num

/-- The tower identity on the all-ones loop meets Wall/Common's bar
attainment through the rho identification:
`chR r (all-ones) + 2^r = 3^r`. -/
private theorem pin_23 (r : ℕ) : chR r (fun _ => 1) + 2 ^ r = 3 ^ r := by
  have h := chR_eq_rho r (fun _ => 1)
  rw [h]
  exact rho_const_one r

/-- The tower identity, instantiated on the exhibit chain:
`3^2 · 107 = 2^3 · 121 - 1 · R((2,1))` with `E((2,1)) = 3`. -/
private theorem pin_24 : (3 : ℤ) ^ 2 * 107 = 2 ^ wE (pairW 2 1) 2 * 121
    - 1 * chR 2 (pairW 2 1) := by
  have h := tower_identity 1 (Or.inl rfl) 121 2 _ _ exhibit_holds.1
  simpa [pairV] using h

/-- Orientation probe: the exhibit chain REVERSED satisfies the
INTO-1 step equations of Wall/Common's chains cards (`3 u_i + c =
2^{e_i} u_{i+1}` with the reversed word) -- the reading under which
`chR` is "rho along the chain". -/
private theorem pin_25 :
    (∀ i < 2, 3 * (pairV 107 161 121 i : ℤ) + 1
      = 2 ^ pairW 1 2 i * (pairV 107 161 121 (i + 1) : ℤ)) := by
  decide

/-! ### Guard pin -/

/-- The documented `ladder` junk value at `v = 0` (never consumed:
chain values are odd, hence `≥ 1`). -/
private theorem pin_26 : ladder 5 0 0 = 5 := by decide

end Collatz.L176
