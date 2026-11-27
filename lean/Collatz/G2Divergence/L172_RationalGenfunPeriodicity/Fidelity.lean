/-
Collatz/G2Divergence/L172_RationalGenfunPeriodicity/Fidelity.lean --
statement-fidelity suite for claim L172 (rational genfun
periodicity).

Wiki statement (wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity):
the setting's named-map conventions, Lemma A, C1 (exact
biconditional, both faces), C2 (dichotomy and divergence signature),
C3 (Bell-Lagarias sec.-7 resolution at the displayed members
k = ±1). The definition pins fix the vocabulary against an
independent transcription of the card's setting; the restatement
pins transcribe each card conjunct and land it on its NAMED
statement part (delivered by `claim`); the consequence probes run
the theorems on the card's own realization data -- the three 3x−1
expanding cycles and the trivial 3x+1 cycle of the proof page's
realization remark, witnessing that `q > 1` does not force escape --
and inhabit every hypothesis bundle at the named instances
(a = 3, k = ±1; a = 5, k = 1; both normalizations). The guard pins
the card's provenance caveat: pole simplicity in C1 is an output of
orbit dynamics, not a generality about integer series (the sequence
`m ↦ m` has rational GF `z/(1−z)²` with a double pole and is not
eventually periodic).
-/
import Collatz.G2Divergence.L172_RationalGenfunPeriodicity.Proof

namespace Collatz.L172

/-! ### Part delivery: the claim proves each named part -/

private theorem pin_1 : coreInstances := claim.1
private theorem pin_2 : lemmaA := claim.2.1
private theorem pin_3 : c1Biconditional := claim.2.2.1
private theorem pin_4 : c2Dichotomy := claim.2.2.2.1
private theorem pin_5 : c2DivergenceSignature := claim.2.2.2.2.1
private theorem pin_6 : c3BellLagarias := claim.2.2.2.2.2

/-! ### Definition pins

The card's setting: `U(x) = (a x + k) / 2^sigma` for x odd, `x / 2`
for x even; `a_m = U^m(n)`; `F_n(z) = sum_{m>=0} a_m z^m`; "rational"
read formally per the card's license; eventual periodicity = some
period `P >= 1` from some onset `K` on. -/

/-- `gfU` unfolds to exactly the card's parity-driven affine map. -/
private theorem pin_7 (a k : ℤ) (σ : ℕ) (x : ℤ) :
    gfU a k σ x = if x % 2 = 0 then x / 2 else (a * x + k) / 2 ^ σ :=
  rfl

/-- `gfOrbit` is exactly the iterate `a_m = U^m(n)`. -/
private theorem pin_8 (a k : ℤ) (σ : ℕ) (n : ℤ) (m : ℕ) :
    gfOrbit a k σ n m = (gfU a k σ)^[m] n :=
  rfl

/-- The generating function's `m`-th coefficient is exactly `a_m`. -/
private theorem pin_9 (a k : ℤ) (σ : ℕ) (n : ℤ) (m : ℕ) :
    PowerSeries.coeff m (gfGF a k σ n) = gfOrbit a k σ n m := by
  rw [gfGF, PowerSeries.coeff_mk]

/-- `IsRatGF` unfolds to the card's formal-rationality reading:
clearability `Q · F = P` by integer polynomials with `Q ≠ 0`. -/
private theorem pin_10 (F : PowerSeries ℤ) :
    IsRatGF F ↔ ∃ P Q : Polynomial ℤ, Q ≠ 0 ∧
      (Q : PowerSeries ℤ) * F = (P : PowerSeries ℤ) :=
  Iff.rfl

/-- `EventuallyPeriodicSeq` unfolds to the card's eventual
periodicity: some period `P ≥ 1` holding from some onset `K` on. -/
private theorem pin_11 (s : ℕ → ℤ) :
    EventuallyPeriodicSeq s ↔
      ∃ K P : ℕ, 1 ≤ P ∧ ∀ m, K ≤ m → s (m + P) = s m :=
  Iff.rfl

/-! ### Restatement pins

Each card conjunct transcribed independently and landed on its named
part. -/

/-- Lemma A as the card states it: rational GF forces eventually
periodic orbit, over the full setting. -/
private theorem pin_12 : ∀ a k : ℤ, Odd a → 3 ≤ a → Odd k → ∀ σ : ℕ, σ ≤ 1 →
    ∀ n : ℤ, IsRatGF (gfGF a k σ n) →
      EventuallyPeriodicSeq (gfOrbit a k σ n) :=
  claim.2.1

/-- C1 as the card states it: rational iff eventually periodic iff
clearable by the simple-pole denominator `1 - X^p`. -/
private theorem pin_13 : ∀ a k : ℤ, Odd a → 3 ≤ a → Odd k → ∀ σ : ℕ, σ ≤ 1 →
    ∀ n : ℤ,
      (IsRatGF (gfGF a k σ n) ↔ EventuallyPeriodicSeq (gfOrbit a k σ n)) ∧
      (IsRatGF (gfGF a k σ n) ↔
        ∃ p : ℕ, 1 ≤ p ∧ ∃ Pl : Polynomial ℤ,
          ((1 - Polynomial.X ^ p : Polynomial ℤ) : PowerSeries ℤ) *
            gfGF a k σ n = (Pl : PowerSeries ℤ)) :=
  claim.2.2.1

/-- C2 as the card states it: divergence is the only alternative to
eventual periodicity, and a divergent orbit has irrational GF. -/
private theorem pin_14 : ∀ a k : ℤ, Odd a → 3 ≤ a → Odd k → ∀ σ : ℕ, σ ≤ 1 →
    ∀ n : ℤ,
      (EventuallyPeriodicSeq (gfOrbit a k σ n) ∨
        Filter.Tendsto (fun m => |gfOrbit a k σ n m|) Filter.atTop
          Filter.atTop) :=
  claim.2.2.2.1

private theorem pin_15 : ∀ a k : ℤ, Odd a → 3 ≤ a → Odd k → ∀ σ : ℕ, σ ≤ 1 →
    ∀ n : ℤ,
      Filter.Tendsto (fun m => |gfOrbit a k σ n m|) Filter.atTop
        Filter.atTop → ¬IsRatGF (gfGF a k σ n) :=
  claim.2.2.2.2.1

/-- C3 as the card displays it: at `a = 3`, `σ = 1`, `k = ±1`, seeds
`n ≥ 1` -- the biconditional plus the "in particular" divergence
clause. -/
private theorem pin_16 : ∀ k : ℤ, k = 1 ∨ k = -1 → ∀ n : ℤ, 1 ≤ n →
    (IsRatGF (gfGF 3 k 1 n) ↔ EventuallyPeriodicSeq (gfOrbit 3 k 1 n)) ∧
    (Filter.Tendsto (fun m => |gfOrbit 3 k 1 n m|) Filter.atTop
      Filter.atTop → ¬IsRatGF (gfGF 3 k 1 n)) :=
  claim.2.2.2.2.2

/-- The setting's convention sentence: the named instance a = 3,
k = 1 IS the frozen core's `collatzC` (σ = 0) / `collatzT` (σ = 1)
on ℕ. -/
private theorem pin_17 : ∀ x : ℕ, gfU 3 1 0 (x : ℤ) = (collatzC x : ℤ) ∧
    gfU 3 1 1 (x : ℤ) = (collatzT x : ℤ) :=
  claim.1

/-! ### Consequence probes: the proof page's realization remark

The three 3x−1 cycles and the trivial 3x+1 cycle, kernel-checked as
orbit certificates; their (o, e) data certify the expansion split
(`2^e < 3^o` on the 3x−1 rows, `3^o < 2^e` on the trivial row); the
17-cycle feeds C1 to witness that an EXPANDING cycle has rational
GF -- `q > 1` does not force escape. -/

/-- The 3x−1 cycle `1 → 2 → 1` (C-norm), period 2. -/
private theorem pin_18 : gfOrbit 3 (-1) 0 1 2 = 1 := by decide

/-- The 3x−1 cycle `5 → 14 → 7 → 20 → 10 → 5`, period 5. -/
private theorem pin_19 : gfOrbit 3 (-1) 0 5 5 = 5 := by decide

/-- The 3x−1 cycle through 17, period 18. -/
private theorem pin_20 : gfOrbit 3 (-1) 0 17 18 = 17 := by decide

/-- The trivial 3x+1 cycle `1 → 4 → 2 → 1` (C-norm), period 3. -/
private theorem pin_21 : gfOrbit 3 1 0 1 3 = 1 := by decide

/-- The expansion certificates: the three 3x−1 cycles are expanding
(`2^e < 3^o` at (o,e) = (1,1), (2,3), (7,11)) and the trivial 3x+1
cycle is contracting. -/
private theorem pin_22 : (2 : ℤ) ^ 1 < 3 ^ 1 ∧ (2 : ℤ) ^ 3 < 3 ^ 2 ∧
    (2 : ℤ) ^ 11 < 3 ^ 7 ∧ (3 : ℤ) ^ 1 < 2 ^ 2 := by
  norm_num

/-- An EXPANDING cycle has rational generating function (the orbit of
17 under 3x−1, via C1): `q > 1` does not force escape. -/
private theorem pin_23 : IsRatGF (gfGF 3 (-1) 0 17) :=
  (claim.2.2.1 3 (-1) ⟨1, by norm_num⟩ le_rfl ⟨-1, by norm_num⟩ 0
    (by norm_num) 17).1.mpr
    (gf_cycle_evPeriodic (p := 18) (by norm_num) (by decide))

/-! ### Non-vacuity: every hypothesis bundle inhabited at the card's
named instances -/

/-- Lemma A instantiates at the named instance a = 5, k = 1 (both
normalizations). -/
private theorem pin_24 (σ : ℕ) (hσ : σ ≤ 1) (n : ℤ) :
    IsRatGF (gfGF 5 1 σ n) → EventuallyPeriodicSeq (gfOrbit 5 1 σ n) :=
  claim.2.1 5 1 ⟨2, by norm_num⟩ (by norm_num) ⟨0, by norm_num⟩ σ hσ n

/-- C3's biconditional is non-vacuous on both displayed members: the
shortened orbits of seed 1 are cycles (period 2 at k = 1, a fixed
point at k = −1), so both sides of the iff are realized. -/
private theorem pin_25 : IsRatGF (gfGF 3 1 1 1) :=
  ((claim.2.2.2.2.2 1 (Or.inl rfl) 1 le_rfl).1).mpr
    (gf_cycle_evPeriodic (p := 2) (by norm_num) (by decide))

private theorem pin_26 : IsRatGF (gfGF 3 (-1) 1 1) :=
  ((claim.2.2.2.2.2 (-1) (Or.inr rfl) 1 le_rfl).1).mpr
    (gf_cycle_evPeriodic (p := 1) (by norm_num) (by decide))

/-! ### Guard: the card's provenance caveat -/

/-- Pole simplicity in C1 is an output of orbit dynamics, not a
generality about integer series: the sequence `m ↦ m` (rational GF
`z/(1−z)²`, a double pole at 1) is NOT eventually periodic. -/
private theorem pin_27 : ¬EventuallyPeriodicSeq (fun m : ℕ => (m : ℤ)) := by
  rintro ⟨K, P, hP, h⟩
  have := h K le_rfl
  simp only at this
  omega

end Collatz.L172
