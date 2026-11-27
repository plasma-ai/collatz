/-
Collatz/SpinePotential/L683_GarciaTalFloor/Fidelity.lean --
statement-correspondence pins for claim L683.

The inline restatement below was transcribed from the live L683 ledger row and
claim page, not from `Statement.lean`.  Definition pins expose every piece of
the connector vocabulary used to interpret "odd points".  The filed
divergence hypothesis has no known witness, so the non-vacuity checks target
the definitions and the positive-orbit domain rather than pretending to
witness that hypothesis.
-/
import Collatz.SpinePotential.L683_GarciaTalFloor.Proof

/-! # Fidelity: L683, Garcia--Tal FLOOR -/

namespace Collatz.L683

/-! ## Map and orbit vocabulary -/

/-- MAP PIN: the page's shortcut map is Core's positive `collatzT`. -/
private theorem pin_1 (n : ℕ) :
    collatzT n = if n % 2 = 0 then n / 2 else (3 * n + 1) / 2 := rfl

/-- DIVERGENCE PIN: "divergent" means tending to infinity along the actual
shortcut clock, not merely being unbounded on a selected subsequence. -/
private theorem pin_2 (n : ℕ) :
    TOrbitDiverges n ↔
      Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop :=
  Iff.rfl

/-- ODD-TIME PIN: odd points are the actual shortcut times carrying odd
orbit values. -/
private theorem pin_3 (n : ℕ) :
    OddTOrbitTime n = {k : ℕ // Odd (collatzT^[k] n)} := rfl

/-- RECIPROCAL PIN: the full series uses the reciprocal of the actual
`k`-th shortcut iterate. -/
private theorem pin_4 (n k : ℕ) :
    tOrbitReciprocal n k = (((collatzT^[k] n : ℕ) : ℝ))⁻¹ := rfl

/-- ODD-PART/SYRACUSE PIN: the natural-indexed odd point starts at the odd
part and then follows the odd-to-odd Syracuse map. -/
private theorem pin_5 (n j : ℕ) : oddPointNat n j = syracuse^[j] (oddPart n) := rfl

/-- VALUATION PIN: the number of shortcut steps after an odd point is the
displayed `2`-adic valuation. -/
private theorem pin_6 (n j : ℕ) :
    oddPointValuation n j = padicValNat 2 (3 * oddPointNat n j + 1) := rfl

/-- REINDEX PIN: the filed odd-time series is exactly the extracted
odd-point reciprocal series. -/
private theorem pin_7 (n : ℕ) (hn : 1 ≤ n) :
    Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) ↔
      Summable (fun j : ℕ => (oddPointValue n j)⁻¹) :=
  summable_oddTimes_iff_oddPointValues n hn

/-! ## Whole-statement transcription -/

/-- WHOLE-STATEMENT PIN, independently transcribed in primitive vocabulary:
for every positive actual shortcut orbit tending to infinity, both the
odd-time reciprocal series and the complete actual-time reciprocal series
are summable. -/
private theorem pin_8 :
    ∀ n : ℕ, 1 ≤ n →
      Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop →
        Summable
            (fun k : {i : ℕ // Odd (collatzT^[i] n)} =>
              (((collatzT^[k.1] n : ℕ) : ℝ))⁻¹) ∧
          Summable (fun k : ℕ => (((collatzT^[k] n : ℕ) : ℝ))⁻¹) :=
  claim

/-- NAMED-PART PIN: the first named part is precisely odd-time
summability. -/
private theorem pin_9 (n : ℕ) :
    oddPointReciprocalSummable n ↔
      Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) :=
  Iff.rfl

/-- NAMED-PART PIN: the second named part is precisely full actual-time
summability. -/
private theorem pin_10 (n : ℕ) :
    fullOrbitReciprocalSummable n ↔ Summable (tOrbitReciprocal n) :=
  Iff.rfl

/-- DEFINITIONAL BRIDGE PIN: no implication direction is lost between the
claim surface and the assembled plain predicate. -/
private theorem pin_11 : L683.statement ↔ GarciaTalFloor := statement_iff_garciaTalFloor

/-! ## Consequence and non-vacuity probes -/

/-- CONSEQUENCE PIN: the first filed conclusion is individually available. -/
private theorem pin_12 {n : ℕ} (hn : 1 ≤ n) (hdiv : TOrbitDiverges n) :
    Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) :=
  (claim n hn hdiv).1

/-- CONSEQUENCE PIN: the strengthening to the full actual orbit is
individually available. -/
private theorem pin_13 {n : ℕ} (hn : 1 ≤ n) (hdiv : TOrbitDiverges n) :
    Summable (tOrbitReciprocal n) :=
  (claim n hn hdiv).2

/-- DEFINITION NON-VACUITY: the odd-time subtype is inhabited on a positive
actual orbit (`1` is odd at time zero). -/
private def pin_14 : OddTOrbitTime 1 := ⟨0, by norm_num⟩

/-- DEFINITION PIN at a concrete value: the time-zero reciprocal at `1` is
exactly one. -/
private theorem pin_15 : tOrbitReciprocal 1 0 = 1 := by
  norm_num [tOrbitReciprocal]

/-- MAP NON-VACUITY: the positive shortcut domain contains the familiar
`1 -> 2 -> 1` actual orbit. -/
private theorem pin_16 : collatzT 1 = 2 ∧ collatzT 2 = 1 := by decide

/-- BOTH assembled routes (two packagings of one census core) have the
complete filed type. -/
private theorem pin_17 : L683.statement := claim_from_census
private theorem pin_18 : L683.statement := claim_from_dyadic

/-- PACKAGED-SURFACE PIN. -/
private theorem pin_19 : L683.statement := claim

#print axioms Collatz.L683.claim

end Collatz.L683
