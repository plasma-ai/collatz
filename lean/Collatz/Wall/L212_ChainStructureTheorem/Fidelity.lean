/-
Collatz/Wall/L212_ChainStructureTheorem/Fidelity.lean --
statement-fidelity suite for claim L212 (chain-structure theorem).

Wiki statement (wiki/theory/wall/chains/L212_chain_structure_theorem): the
charter-family conventions (letter positivity, the margin identity),
Theorem D (injectivity with the explicit 2-adic peeling inverse),
Theorem T (the realization tower with value ladder, uniqueness, and
the level-0/completion identification), Theorem V (the 2-adic
unconditional and exactly-fenced simplified forms, the 3-adic and
Archimedean readings), Corollary VR (the four floor-class collapses
through the one translation formula and the mu terrain), and
Corollary A (the anchor identity and bar-attainer anchoring). The
definition pins fix the vocabulary against an independent
transcription of the card's setting; the consequence probes run the
theorems on realization data the card itself supplies (the +1 unit
1-loop -- the card's r = 1 bar attainment; the double +1 1-loop of
word (2, 2), the card's (2, 4, +1) class minimum; the c = -1
all-ones 1-loop meeting Wall/Common's `rho_const_one`); the fence
probe runs (V.1)'s "and only there" on the double loop at k = E and
k = E + 1. The guard pins document the peel junk value past r and
the card's r = 1 peel triviality (`rho = 1 always`).
-/
import Collatz.Wall.L212_ChainStructureTheorem.Proof

namespace Collatz.L212

/-! ### Part delivery: the claim proves each named part -/

private theorem pin_1 : letterPos := claim.1
private theorem pin_2 : marginIdentity := claim.2.1
private theorem pin_3 : determination := claim.2.2.1
private theorem pin_4 : peelRecursion := claim.2.2.2.1
private theorem pin_5 : peelValuation := claim.2.2.2.2.1
private theorem pin_6 : letterRecovery := claim.2.2.2.2.2.1
private theorem pin_7 : valueFormula := claim.2.2.2.2.2.2.1
private theorem pin_8 : towerCharacterization := claim.2.2.2.2.2.2.2.1
private theorem pin_9 : towerValues := claim.2.2.2.2.2.2.2.2.1
private theorem pin_10 : towerUnique := claim.2.2.2.2.2.2.2.2.2.1
private theorem pin_11 : completionCongruence := claim.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_12 : v1Unconditional := claim.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_13 : v1SimplifiedIff := claim.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_14 : v2Triadic := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_15 : vr1Collapse := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_16 : vr2Collapse := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_17 : vr3Collapse := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_18 : vr4Collapse := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_19 : muCharacterization := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_20 : anchor := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_21 : anchorBar := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2

/-! ### Definition pins

The card's setting: realized INTO-1 odd chains under full extraction
(`3 v_i + c = 2^{e_i} v_{i+1}` with all values odd, `v_r = 1`), ORBIT
words with prefix sums `wE`, the word formula `rho`, the peel's
closed form, the suffix-congruence tower, and the VR vocabulary. -/

/-- `Realized` unfolds to exactly the card's chain conventions. -/
private theorem pin_22 (c : ℤ) (r : ℕ) (v e : ℕ → ℕ) :
    Realized c r v e ↔
      (∀ i ≤ r, Odd (v i)) ∧ v r = 1 ∧
        ∀ i < r, 3 * (v i : ℤ) + c = 2 ^ e i * (v (i + 1) : ℤ) :=
  Iff.rfl

/-- `rho` is the card's word formula
`sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}}` (with `wE e i` the card's
`E_{i-1}`). -/
private theorem pin_23 (r : ℕ) (e : ℕ → ℕ) :
    rho r e = ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ wE e i :=
  rfl

/-- `peelR` is the closed form of the card's peel sequence. -/
private theorem pin_24 (r : ℕ) (e : ℕ → ℕ) (i : ℕ) :
    peelR r e i = ∑ k ∈ Finset.Ico i r, 3 ^ (r - 1 - k) * 2 ^ wE e k :=
  rfl

/-- The tower reads the suffix word in orbit orientation: position
`j` of the suffix at `i` is letter `i + j`. -/
private theorem pin_25 (e : ℕ → ℕ) (i j : ℕ) : eSh e i j = e (i + j) := rfl

/-- `towerHolds` unfolds to the card's suffix congruences. -/
private theorem pin_26 (c : ℤ) (r : ℕ) (e : ℕ → ℕ) :
    towerHolds c r e ↔
      ∀ i < r, (2 : ℤ) ^ wE (eSh e i) (r - i)
        ≡ c * rho (r - i) (eSh e i) [ZMOD (3 : ℤ) ^ (r - i)] :=
  Iff.rfl

/-- `bar3`, the translation formula, and the mu vocabulary unfold to
the card's displays. -/
private theorem pin_27 (r : ℕ) : bar3 r = 3 ^ r - 2 ^ r := rfl
private theorem pin_28 (c : ℤ) (r E R : ℕ) : v0Of c r E R = ((2 : ℤ) ^ E - c * R) / 3 ^ r := rfl
private theorem pin_29 (c : ℤ) (r E : ℕ) :
    rhoSet c r E = {R | ∃ v e, Realized c r v e ∧ wE e r = E ∧ rho r e = R} :=
  rfl
private theorem pin_30 (c : ℤ) (r E : ℕ) : mu c r E = sInf (rhoSet c r E) := rfl

/-- The four floor schemas unfold to the card's menu. -/
private theorem pin_31 (g : ℤ → ℤ) (k r : ℕ) (x R : ℤ) :
    vr1Floor g k r x R ↔ (bar3 r : ℤ) + g (x % 2 ^ k) ≤ R := Iff.rfl
private theorem pin_32 (g : ℤ → ℤ) (j r : ℕ) (x R : ℤ) :
    vr2Floor g j r x R ↔ (bar3 r : ℤ) + g (x % 3 ^ j) ≤ R := Iff.rfl
private theorem pin_33 (g : ℕ → ℕ → ℤ → ℤ) (m r E : ℕ) (x R : ℤ) :
    vr3Floor g m r E x R ↔ g r E (x % m) ≤ R := Iff.rfl
private theorem pin_34 (g h : ℤ → ℤ) (m : ℕ) (x R : ℤ) :
    vr4Floor g h m x R ↔ g x * h (x % m) ≤ R := Iff.rfl

/-! ### Consequence probes -/

/-- The +1 unit 1-loop (`3·1 + 1 = 2^2·1`): the card's r = 1 bar
attainment (`rho = 1 = bar_3(1)`). -/
theorem unitLoop_realized : Realized 1 1 (fun _ => 1) fun _ => 2 := by
  refine ⟨fun _ _ => odd_one, rfl, fun i _ => ?_⟩
  norm_num

/-- The double +1 1-loop of word (2, 2) -- the card's (2, 4, +1)
class minimum. -/
theorem doubleLoop_realized : Realized 1 2 (fun _ => 1) fun _ => 2 := by
  refine ⟨fun _ _ => odd_one, rfl, fun i _ => ?_⟩
  norm_num

/-- Its margin data as the card computes them: `E = 4`, `rho = 7`,
and the margin identity `2^4 = 3^2·1 + 1·7`. -/
private theorem pin_35 : wE (fun _ => 2) 2 = 4 ∧ rho 2 (fun _ => 2) = 7 := by decide
private theorem pin_36 : (2 : ℤ) ^ wE (fun _ => 2) 2
    = 3 ^ 2 * ((1 : ℕ) : ℤ) + 1 * rho 2 (fun _ => 2) := by
  have h := claim.2.1 1 2 (fun _ => 1) (fun _ => 2) (Or.inl rfl)
    doubleLoop_realized
  simpa using h

/-- The peel on the double loop: `R_1 = rho - 3 = 4` with
`v2(R_1) = 2 = E_0`, the staircase digit. -/
private theorem pin_37 : peelR 2 (fun _ => 2) 1 = 4 ∧ wE (fun _ => 2) 1 = 2 ∧
    peelR 2 (fun _ => 2) 1 = 2 ^ 2 * 1 := by decide

/-- The anchor consequence on the unit 1-loop: `rho = 1` attains
`bar_3(1) = 1`, so its start value anchors -- `1 ≡ -1 (mod 2)`. -/
private theorem pin_38 : ((1 : ℕ) : ℤ) ≡ -1 [ZMOD (2 : ℤ) ^ 1] := by
  have h := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2 1 (fun _ => 1)
    (fun _ => 2) unitLoop_realized (by decide) 1 le_rfl
  simpa using h

/-- The c = -1 all-ones 1-loop (Wall/Common's realization data): the
margin identity on it is exactly Common's bar attainment
`rho + 2^r = 3^r` read over ℤ. -/
private theorem pin_39 (r : ℕ) :
    (2 : ℤ) ^ r = 3 ^ r * ((1 : ℕ) : ℤ) + (-1) * rho r (fun _ => 1) := by
  have h := claim.2.1 (-1) r (fun _ => 1) (fun _ => 1) (Or.inr rfl)
    (oneLoop_realized r)
  simpa [wE_const_one] using h

/-- The (V.1) fence, run on the double loop (`E = 4`): the simplified
form holds at `k = 4` and fails at `k = 5` -- the card's "for k <= E,
and only there". -/
private theorem pin_40 :
    (((1 : ℕ) : ZMod (2 ^ 4))
        = -(((1 : ℤ) : ZMod (2 ^ 4)) * ((3 : ZMod (2 ^ 4)) ^ 2)⁻¹
          * ((rho 2 (fun _ => 2) : ℕ) : ZMod (2 ^ 4)))) ∧
    ¬(((1 : ℕ) : ZMod (2 ^ 5))
        = -(((1 : ℤ) : ZMod (2 ^ 5)) * ((3 : ZMod (2 ^ 5)) ^ 2)⁻¹
          * ((rho 2 (fun _ => 2) : ℕ) : ZMod (2 ^ 5)))) := by
  constructor
  · exact (claim.2.2.2.2.2.2.2.2.2.2.2.2.1 1 2 (fun _ => 1) (fun _ => 2)
      (Or.inl rfl) doubleLoop_realized 4 (by norm_num)).mpr (by decide)
  · intro hcontra
    have h := (claim.2.2.2.2.2.2.2.2.2.2.2.2.1 1 2 (fun _ => 1) (fun _ => 2)
      (Or.inl rfl) doubleLoop_realized 5 (by norm_num)).mp hcontra
    revert h
    decide

/-! ### Guard pins -/

/-- The documented `peelR` junk value past `r` (empty sum; the
statement's termination clause consumes exactly `i = r`). -/
private theorem pin_41 (e : ℕ → ℕ) : peelR 2 e 3 = 0 := by
  unfold peelR
  simp

/-- The card's r = 1 peel triviality: `rho = 1 always and the word
is (E)`. -/
private theorem pin_42 (e : ℕ → ℕ) : rho 1 e = 1 := by
  simp [rho, wE]

end Collatz.L212
