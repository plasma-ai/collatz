/-
Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/Fidelity.lean
-- statement-correspondence pins for L619.

The whole-statement example below was transcribed from the live L619 ledger
row, not copied from `Statement.lean`.  It unfolds the connector predicates
to the resident orbit vocabulary, so changes to the window, closure, prefix,
strictness, horizon, or minimum clauses become type errors.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.Proof
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.ThresholdIrrational

/-! # Fidelity: L619, corner-prefix budget exclusion -/

namespace Collatz.L619

open Collatz.CornerPrefixBudget
open Finset

/-! ## Map, constants, and corner threshold -/

/-- MAP PIN: the row's shortcut map is Core's positive `collatzT`. -/
private theorem pin_1 (n : ℕ) :
    collatzT n = if n % 2 = 0 then n / 2 else (3 * n + 1) / 2 := rfl

/-- LITERAL PINS: the named corner-cell constants are exactly the filed
integers. -/
private theorem pin_2 : cornerK = 205632218873398596256 := rfl
private theorem pin_3 : cornerA = 325919355854421968365 := rfl
private theorem pin_4 : cornerT0 = 11235001691093021257301 := rfl
private theorem pin_5 : cornerXstar = 17233559145553948757361 := rfl
private theorem pin_6 : cornerD = 5998557454460927500060 := rfl

/-- DELTA/THRESHOLD PINS: the huge natural powers remain symbolic and the
threshold has the row's exact rational definition. -/
private theorem pin_7 : cornerDelta = (2 : ℚ) ^ cornerA - (3 : ℚ) ^ cornerK := rfl
private theorem pin_8 : cornerThreshold = (3 : ℚ) ^ cornerK / cornerDelta := rfl
private theorem pin_9 : cornerD = cornerXstar - cornerT0 := cornerD_eq_sub

/-- CERTIFICATE PINS: `Delta > 0`, the strict certified bracket, and the
literal floor all hold.  Strictness is load-bearing in the cap. -/
private theorem pin_10 : 0 < cornerDelta := cornerDelta_pos
private theorem pin_11 :
    (cornerT0 : ℚ) < cornerThreshold ∧
      cornerThreshold < (cornerT0 : ℚ) + 1 :=
  ⟨cornerT0_lt_threshold, threshold_lt_cornerT0_add_one⟩
private theorem pin_12 : ⌊cornerThreshold⌋ = (cornerT0 : ℤ) := cornerThreshold_floor_eq
private theorem pin_13 : cornerThreshold ≠ (cornerT0 : ℚ) :=
  cornerThreshold_ne_natCast cornerT0

/-! ## Prefix and transfer vocabulary -/

/-- BUDGET PIN: the positive carry budget is the sum over even shortcut
steps with the filed powers of two and three. -/
private theorem pin_14 (x k : ℕ) :
    prefixBudget x k =
      ∑ i ∈ Finset.range k,
        if parityVec x i = 0 then
          (2 : ℚ) ^ i / (3 : ℚ) ^ oddSteps x i
        else 0 := rfl

/-- STATE PIN: the exact `(f,b)` recurrence, with the time index on the even
increment, is definitional. -/
private theorem pin_15 (x : ℕ) : prefixState x 0 = (0, 0) := rfl
private theorem pin_16 (x k : ℕ) :
    prefixState x (k + 1) =
      let s := prefixState x k
      if parityVec x k = 1 then (s.1 + 1, 3 * s.2)
      else (s.1, s.2 + 2 ^ k) := rfl

/-- NORMALIZATION PIN: this is exactly the filed `Y_i`; the `+1` is the
positive-lane sign-site. -/
private theorem pin_17 (x i : ℕ) :
    normalizedY x i =
      (2 : ℚ) ^ i * (((collatzT^[i]) x : ℚ) + 1) /
        (3 : ℚ) ^ oddSteps x i := rfl

/-- CONNECTOR PINS: window, closure, and shared prefix have their literal
filed meanings. -/
private theorem pin_18 (x : ℕ) :
    InCornerWindow x ↔ cornerThreshold < (x : ℚ) ∧ x ≤ cornerXstar :=
  Iff.rfl
private theorem pin_19 (x : ℕ) :
    ClosesAtCorner x ↔
      (collatzT^[cornerA]) x = x ∧ oddSteps x cornerA = cornerK :=
  Iff.rfl
private theorem pin_20 (x y k : ℕ) :
    SamePrefix x y k ↔
      ∀ i < k, parityVec x i = parityVec y i :=
  Iff.rfl

/-- STRICT-PREDICATE PIN: the advertised pruning rule is `>`, not `≥`. -/
private theorem pin_21 (x k : ℕ) :
    BudgetKilled x k ↔
      (cornerD + 1) * 3 ^ (prefixState x k).1 <
        (prefixState x k).2 * cornerT0 :=
  Iff.rfl

/-! ## Whole-statement transcription -/

/-- WHOLE-STATEMENT PIN, transcribed from row 461 in primitive connector
vocabulary.  It keeps the row's full hypotheses even where the core modules
proved a strengthening with fewer hypotheses. -/
private theorem pin_22 :
    ((∀ x k : ℕ,
        normalizedY x k = (x : ℚ) + 1 + prefixBudget x k) ∧
      (∀ x : ℕ,
        ((collatzT^[cornerA]) x = x ∧
            oddSteps x cornerA = cornerK) →
          prefixBudget x cornerA =
              ((x : ℚ) + 1) * cornerDelta /
                (3 : ℚ) ^ cornerK ∧
            prefixBudget x cornerA =
              ((x : ℚ) + 1) / cornerThreshold) ∧
      ∀ x k : ℕ,
        (prefixState x k).1 = oddSteps x k ∧
          prefixBudget x k =
            ((prefixState x k).2 : ℚ) /
              (3 : ℚ) ^ (prefixState x k).1) ∧
    (∀ x k : ℕ,
      x % 2 = 1 →
      (cornerThreshold < (x : ℚ) ∧ x ≤ cornerXstar) →
      2 ≤ k → k ≤ 122 →
      ((collatzT^[cornerA]) x = x ∧
          oddSteps x cornerA = cornerK) →
        prefixBudget x k ≤
            (x : ℚ) / cornerThreshold - 1 +
              (2 : ℚ) ^ (k - oddSteps x k) *
                (2 / 3 : ℚ) ^ cornerK ∧
          (x : ℚ) / cornerThreshold - 1 +
                (2 : ℚ) ^ (k - oddSteps x k) *
                  (2 / 3 : ℚ) ^ cornerK <
              (cornerD + 1 : ℚ) / cornerT0 ∧
          prefixBudget x k < (cornerD + 1 : ℚ) / cornerT0 ∧
          (prefixState x k).2 * cornerT0 <
            (cornerD + 1) * 3 ^ (prefixState x k).1) ∧
    (∀ representative k : ℕ,
      (cornerD + 1) * 3 ^ (prefixState representative k).1 <
          (prefixState representative k).2 * cornerT0 →
        ∀ y : ℕ,
          (∀ i < k,
            parityVec representative i = parityVec y i) →
          y % 2 = 1 →
          (cornerThreshold < (y : ℚ) ∧ y ≤ cornerXstar) →
          2 ≤ k → k ≤ 122 →
          ((collatzT^[cornerA]) y = y ∧
              oddSteps y cornerA = cornerK) → False) ∧
    ∀ (Γ : Finset ℕ), IsCycle collatzT Γ →
      ∀ x : ℕ, x ∈ Γ →
        (∀ y ∈ Γ, x ≤ y) → 1 < x →
          x % 2 = 1 ∧ x % 4 = 3 := by
  simpa [statement, partA, partB, partC, partD, BudgetKilled,
    InCornerWindow, ClosesAtCorner, SamePrefix] using claim

/-! ## Named parts and consequences -/

private theorem pin_23 : partA := claim.1
private theorem pin_24 : partB := claim.2.1
private theorem pin_25 : partC := claim.2.2.1
private theorem pin_26 : partD := claim.2.2.2

/-- TELESCOPE CONSEQUENCE: the exact `+1` identity is individually
available. -/
private theorem pin_27 (x k : ℕ) :
    normalizedY x k = (x : ℚ) + 1 + prefixBudget x k :=
  claim.1.1 x k

/-- CLOSURE CONSEQUENCE: no minimality assumption enters the total-budget
identity or its threshold form. -/
private theorem pin_28 {x : ℕ} (hclose : ClosesAtCorner x) :
    prefixBudget x cornerA =
        ((x : ℚ) + 1) * cornerDelta / (3 : ℚ) ^ cornerK ∧
      prefixBudget x cornerA = ((x : ℚ) + 1) / cornerThreshold :=
  claim.1.2.1 x hclose

/-- CAP CONSEQUENCE: every relation of the row-461 clause-(i) chain is
available under the row's own hypothesis set. -/
private theorem pin_29 {x k : ℕ}
    (hodd : x % 2 = 1) (hwin : InCornerWindow x)
    (hk2 : 2 ≤ k) (hk122 : k ≤ 122)
    (hclose : ClosesAtCorner x) :
    prefixBudget x k ≤
        (x : ℚ) / cornerThreshold - 1 +
          (2 : ℚ) ^ (k - oddSteps x k) * (2 / 3 : ℚ) ^ cornerK ∧
      (x : ℚ) / cornerThreshold - 1 +
            (2 : ℚ) ^ (k - oddSteps x k) * (2 / 3 : ℚ) ^ cornerK <
          (cornerD + 1 : ℚ) / cornerT0 ∧
      prefixBudget x k < (cornerD + 1 : ℚ) / cornerT0 ∧
      (prefixState x k).2 * cornerT0 <
        (cornerD + 1) * 3 ^ (prefixState x k).1 :=
  claim.2.1 x k hodd hwin hk2 hk122 hclose

/-- CHAIN PIN: the row writes clause (i) as the chain
`B_k <= x/T - 1 + 2^{k-f}(2/3)^K < (D+1)/t_0`, so the middle relation is
asserted on its own.  It is the sharper half: the envelope sits under the cap
before any budget is mentioned, which is where the strict floor `T > t_0`, the
ceiling `x <= X*`, and the decay bound are consumed. -/
private theorem pin_30 (x k : ℕ) (hx : x ≤ cornerXstar) (hk : k ≤ 122) :
    (x : ℚ) / cornerThreshold - 1 +
        (2 : ℚ) ^ (k - oddSteps x k) * (2 / 3 : ℚ) ^ cornerK <
      (cornerD + 1 : ℚ) / cornerT0 :=
  corner_envelope_lt_cap hx hk

/-- EQUIVALENCE PIN: the rational and integer cap forms are exactly
equivalent for every prefix state. -/
private theorem pin_31 (x k : ℕ) :
    prefixBudget x k < (cornerD + 1 : ℚ) / cornerT0 ↔
      (prefixState x k).2 * cornerT0 <
        (cornerD + 1) * 3 ^ (prefixState x k).1 :=
  prefixBudget_lt_cap_iff_integer_cap x k

/-- CLASS CONSEQUENCE: the representative is arbitrary, `y` is explicit,
and closure rather than minimality is consumed. -/
private theorem pin_32 {representative y k : ℕ}
    (hkill : BudgetKilled representative k)
    (hsame : SamePrefix representative y k)
    (hyodd : y % 2 = 1) (hwin : InCornerWindow y)
    (hk2 : 2 ≤ k) (hk122 : k ≤ 122)
    (hclose : ClosesAtCorner y) : False :=
  claim.2.2.1 representative k hkill y hsame hyodd hwin hk2 hk122 hclose

/-- MINIMUM CONSEQUENCE: the general mod-four residue, with no corner-cell
restriction. -/
private theorem pin_33 {Gamma : Finset ℕ} (hGamma : IsCycle collatzT Gamma)
    {x : ℕ} (hxGamma : x ∈ Gamma)
    (hmin : ∀ y ∈ Gamma, x ≤ y) (hx : 1 < x) :
    x % 2 = 1 ∧ x % 4 = 3 :=
  claim.2.2.2 Gamma hGamma x hxGamma hmin hx

/-! ## Non-vacuity and scope probes -/

/-- WINDOW NON-VACUITY: an explicit odd natural lies strictly above the
certified threshold and below `X*`; this does not pretend to witness the
unknown corner-closure hypothesis. -/
private theorem pin_34 :
    (cornerT0 + 2) % 2 = 1 ∧ InCornerWindow (cornerT0 + 2) := by
  constructor
  · norm_num [cornerT0]
  · constructor
    · calc
        cornerThreshold < (cornerT0 : ℚ) + 1 :=
          threshold_lt_cornerT0_add_one
        _ < ((cornerT0 + 2 : ℕ) : ℚ) := by norm_num
    · norm_num [cornerT0, cornerXstar]

/-- PREFIX NON-VACUITY: the strict class predicate is inhabited (the even-even
prefix of `4` at depth two); the theorem still only excludes a class member
when that member also meets the filed window and closure hypotheses. -/
private theorem pin_35 : BudgetKilled 4 2 := by
  norm_num [BudgetKilled, prefixState, parityVec, collatzT, cornerD, cornerT0]

/-- SHARED-PREFIX NON-VACUITY: reflexive classes exist at the full filed
horizon. -/
private theorem pin_36 (x : ℕ) : SamePrefix x x 122 := by
  intro i hi
  rfl

/-!
SCOPE NOTES (not extra mathematical conjuncts):

* Equality `b*t0 = (D+1)*3^f` is deliberately not pruned.  The only class
  predicate above is the strict `BudgetKilled` predicate.
* No exclusion outside `(cornerThreshold, X*]`, at another cell, or for
  `k > 122` is packaged.
* The separate word-descent branch `2^k > 3^f` and the open L588 extension
  are absent.
* The finite demo's tighter printed brackets are not the kernel certificate;
  the claim uses the symbolic strict sandwich proved in the core modules.
-/

/-- PACKAGED-SURFACE PIN. -/
private theorem pin_37 : L619.statement := claim

#print axioms Collatz.L619.claim

end Collatz.L619
