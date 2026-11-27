/-
Collatz/Wall/L213_LastLetterShift/Fidelity.lean --
statement-fidelity suite for claim L213 (last-letter shift).

Wiki statement (wiki/theory/wall/chains/L213_last_letter_shift): Lemma L
(the AP characterization of completing exponents with minimal element
delta_3(r), the simultaneous level transfer, canonicity of the
shift), Theorem S (the up-shift on chains, injectivity, the unblocked
image with rho-preserving inverse, the blocked floor with r = 1
vacuity, the rho-set consequence), Theorem S+ (Direction A of C2'b as
an equality theorem), and Corollary B (inequality, exact strictness,
HIGH necessity, the exact residue of C2'b, congruence pinning,
outright closure, the nine-class census, the +1 positivity cap). The
definition pins fix the vocabulary against an independent
transcription of the card's setting; the consequence probes run the
theorems on realization data the card itself supplies (the c = -1
all-ones 1-loop -- the card's extreme high class (2, 2) with
mu_- = bar_3(2) = 5; the +1 unit 1-loop of word (2), whose up-shift
is the (1, 3, -1) class of word (3)); the fence probes check the
census caps at both faces (the smallest high class is in, the r = 1
classes are out). Guard pins document the junk values (`delta3 0`,
`bar3 0`; `muE` of an unrealized class is guarded everywhere).
-/
import Collatz.Wall.L213_LastLetterShift.Proof

namespace Collatz.L213

/-! ### Part delivery: the claim proves each named part -/

private theorem pin_1 : lemmaLi := claim.1
private theorem pin_2 : lemmaLii := claim.2.1
private theorem pin_3 : lemmaLCanonicity := claim.2.2.1
private theorem pin_4 : shiftRealizes := claim.2.2.2.1
private theorem pin_5 : shiftInjective := claim.2.2.2.2.1
private theorem pin_6 : shiftImage := claim.2.2.2.2.2.1
private theorem pin_7 : blockedFloor := claim.2.2.2.2.2.2.1
private theorem pin_8 : rhoSetShift := claim.2.2.2.2.2.2.2.1
private theorem pin_9 : directionA := claim.2.2.2.2.2.2.2.2.1
private theorem pin_10 : corBLe := claim.2.2.2.2.2.2.2.2.2.1
private theorem pin_11 : corBStrictIff := claim.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_12 : corBHigh := claim.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_13 : c2bResidue := claim.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_14 : corBPinned := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_15 : corBClosesLow := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_16 : highCensus := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
private theorem pin_17 : plusCap := claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2

/-! ### Definition pins

The card's setting: the shared chains conventions (Wall/Common,
Tower) with the class objects of Shift.lean, the shift `delta_3(r)`,
the bar `bar_3(r)`, the conjecture C2'b, the undercut shape, and the
census list. -/

/-- `delta3` is the card's `delta_3(r) = 3^{r-1}`. -/
private theorem pin_18 (r : ℕ) : delta3 r = 3 ^ (r - 1) := rfl

/-- `bar3` is the card's `bar_3(r) = 3^r - 2^r`. -/
private theorem pin_19 (r : ℕ) : bar3 r = 3 ^ r - 2 ^ r := rfl

/-- `rhoSetE` is the card's realized rho-set `S_c(r, E)`, E-graded. -/
private theorem pin_20 (c : ℤ) (r E : ℕ) :
    rhoSetE c r E = {n | ∃ v e, Realized c r v e ∧ wE e r = E ∧ rho r e = n} :=
  rfl

/-- `muE` is the card's `mu_c(r, E) = min S_c(r, E)` (ℕ infimum;
attained on realized classes by Shift.lean's `muE_mem`). -/
private theorem pin_21 (c : ℤ) (r E : ℕ) : muE c r E = sInf (rhoSetE c r E) := rfl

/-- The word action of the card's Phi: `lastMod` bumps exactly the
last letter, leaving every other letter unread. -/
private theorem pin_22 (e : ℕ → ℕ) (r Δ : ℕ) :
    lastMod e r Δ (r - 1) = e (r - 1) + Δ := by
  simp [lastMod]

private theorem pin_23 (e : ℕ → ℕ) (r Δ j : ℕ) (h : j ≠ r - 1) :
    lastMod e r Δ j = e j := by
  simp [lastMod, h]

/-- `C2b` unfolds to the card's mu-shift conjecture (defined, never
asserted). -/
private theorem pin_24 : C2b ↔ (∀ (c : ℤ), c = 1 ∨ c = -1 → ∀ (r E : ℕ), 1 ≤ r →
    RealizedClass c r E → muE c r E = muE (-c) r (E + delta3 r)) :=
  Iff.rfl

/-- `Undercut` unfolds to the card's counterexample shape: a blocked
+1 chain of the partner class under `mu_-(r, E)`. -/
private theorem pin_25 (r E : ℕ) : Undercut r E ↔
    (∃ v e, Realized 1 r v e ∧ wE e r = E + delta3 r ∧
      e (r - 1) ≤ delta3 r ∧ rho r e < muE (-1) r E) :=
  Iff.rfl

/-- `highList` carries the card's nine census classes, in the card's
order. -/
private theorem pin_26 : highList = [(2, 2), (3, 3), (3, 5), (3, 7), (4, 4), (4, 6),
    (4, 8), (4, 9), (4, 10)] := rfl

/-! ### Consequence probes -/

/-- The +1 unit 1-loop of word (2) (`3·1 + 1 = 2^2·1`): the card's
(1, 2, +1) class with rho = 1. -/
theorem unitLoop : Realized 1 1 (fun _ => 1) fun _ => 2 := by
  refine ⟨fun _ _ => odd_one, rfl, fun i _ => ?_⟩
  norm_num

/-- Probe (Theorem S.1 on card data): the up-shift of the unit loop
lands in the (1, 2 + delta_3(1), -1) = (1, 3, -1) class with the same
rho. -/
private theorem pin_27 : ∃ v', Realized (-1) 1 v' (lastMod (fun _ => 2) 1 (delta3 1)) ∧
    wE (lastMod (fun _ => 2) 1 (delta3 1)) 1 = 2 + delta3 1 ∧
    rho 1 (lastMod (fun _ => 2) 1 (delta3 1)) = rho 1 (fun _ => 2) := by
  have hshift := claim.2.2.2.1
  have hneg : (-(1 : ℤ)) = -1 := rfl
  have hwE : wE (fun _ => 2) 1 = 2 := by simp [wE]
  simpa [hneg] using
    hshift 1 1 2 (fun _ => 1) (fun _ => 2) (Or.inl rfl) le_rfl unitLoop hwE

/-- Probe (the census, positive face): the card's extreme high class
(2, 2) -- realized by the c = -1 all-ones 1-loop with
`rho = bar_3(2) = 5 > 2^2` -- is in the census. -/
private theorem pin_28 : RealizedClass (-1) 2 2 ∧ 2 ^ 2 < muE (-1) 2 2 :=
  (claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1 2 2 (by norm_num) (by norm_num)
    (by norm_num)).mpr (by decide)

/-- Probe (the census, negative face): no r = 1 class is HIGH (in-cap
instance E = 5; at r = 1 rho = 1 identically). -/
private theorem pin_29 : ¬ (RealizedClass (-1) 1 5 ∧ 2 ^ 5 < muE (-1) 1 5) := fun h => by
  have hmem := (claim.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1 1 5 (by norm_num)
    (by norm_num) (by norm_num)).mp h
  simp [highList] at hmem

/-- Probe (the all-ones classes attain the bar): the card's
convention `bar_3` meets Wall/Common's `rho_const_one` -- at the
extreme high class (2, 2), `rho = 5`. -/
private theorem pin_30 : rho 2 (fun _ => 1) = 5 := by
  have hbar := rho_const_one 2
  have h4 : (2 : ℕ) ^ 2 = 4 := by norm_num
  have h9 : (3 : ℕ) ^ 2 = 9 := by norm_num
  omega

/-! ### Guard pins (junk values, none load-bearing) -/

/-- `delta3 0 = 1` (natural subtraction in the exponent); every
consumer has `1 <= r`. -/
private theorem pin_31 : delta3 0 = 1 := rfl

/-- `bar3 0 = 0`; every consumer has `1 <= r`. -/
private theorem pin_32 : bar3 0 = 0 := rfl

end Collatz.L213
