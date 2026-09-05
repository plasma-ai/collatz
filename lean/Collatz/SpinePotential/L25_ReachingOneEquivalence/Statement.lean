/-
Collatz/SpinePotential/L25_ReachingOneEquivalence/Statement.lean --
the statement of claim L25 (map bridges: reaching 1 is equivalent
across C, T, Syr, with the certificate-transfer corollary).

Wiki claim: collatz/theory/spine_potential/L25_reaching_one_equivalence.
Statement field: with C, T, Syr the three maps and odd(n) the odd
part (all four are Core vocabulary: `collatzC`, `collatzT`,
`syracuse`, `oddPart`): for every integer n >= 1 the following are
equivalent: (i) the C-orbit of n contains 1; (ii) the T-orbit of n
contains 1; (iii) the Syr-orbit of odd(n) contains 1. Corollary
(certificate transfer): if (W, Phi, m) satisfies the hypothesis of
L24 for (S, F, t) = (Z_{>=1}, T, 1) or (odd Z_{>=1}, Syr, 1), then
every C-orbit on Z_{>=1} reaches 1. [map: C/T/Syr]

Rendering notes:

* "The following are equivalent" is rendered as the two chained
  equivalences (i) <-> (ii) and (ii) <-> (iii); (i) <-> (iii) follows
  by transitivity (the fidelity file exhibits it).
* The transfer corollary quantifies over L24-schema certificate data
  `(W, r, Φ, m)` and consumes `L24.Hypothesis` at the two named
  instantiations. The instantiation domains Z_{>=1} and odd Z_{>=1}
  are the subtypes `Pos` and `OddPos` below, with `T`, `Syr`, and the
  target 1 lifted to them (`Syr` maps odd to odd -- `syracuse_odd`
  below -- and oddness on ℕ forces positivity).
-/
import Collatz.SpinePotential.L24_WindowedDescentSchema.Statement
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz.L25

/-! ### The two instantiation domains of the transfer corollary -/

/-- `Z_{>=1}` as a type: the positive naturals. -/
def Pos : Type := {n : ℕ // 1 ≤ n}

/-- The target `1` of the `(Z_{>=1}, T, 1)` instantiation. -/
def posOne : Pos := ⟨1, le_refl 1⟩

/-- `T` preserves `Z_{>=1}`: both branches of `collatzT` keep
positive inputs positive. -/
theorem collatzT_pos {n : ℕ} (hn : 1 ≤ n) : 1 ≤ collatzT n := by
  by_cases h : n % 2 = 0
  · rw [collatzT_of_even h]; omega
  · have h1 : n % 2 = 1 := by omega
    rw [collatzT_of_odd h1]; omega

/-- The shortcut map `T` on `Z_{>=1}` -- the `F` of the
`(Z_{>=1}, T, 1)` instantiation. -/
def posT (p : Pos) : Pos := ⟨collatzT p.1, collatzT_pos p.2⟩

/-- odd `Z_{>=1}` as a type: the odd naturals (ℕ-oddness forces
`n ≥ 1`). -/
def OddPos : Type := {n : ℕ // Odd n}

/-- The target `1` of the `(odd Z_{>=1}, Syr, 1)` instantiation. -/
def oddPosOne : OddPos := ⟨1, odd_one⟩

/-- The odd part of a nonzero number is odd (`2^{v2(m)}` divides out
every factor of 2). -/
theorem oddPart_odd {m : ℕ} (hm : m ≠ 0) : Odd (oddPart m) := by
  rw [Nat.odd_iff]
  by_contra h
  have h2 : 2 ∣ oddPart m := by omega
  obtain ⟨t, ht⟩ := h2
  have hdvd : 2 ^ (padicValNat 2 m + 1) ∣ m := by
    obtain ⟨c, hc⟩ := (pow_padicValNat_dvd : 2 ^ padicValNat 2 m ∣ m)
    have hc' : oddPart m = c :=
      show m / 2 ^ padicValNat 2 m = c from
        Nat.div_eq_of_eq_mul_right (by positivity) hc
    refine ⟨t, ?_⟩
    calc m = 2 ^ padicValNat 2 m * c := hc
      _ = 2 ^ padicValNat 2 m * (2 * t) := by rw [← hc', ht]
      _ = 2 ^ (padicValNat 2 m + 1) * t := by ring
  exact pow_succ_padicValNat_not_dvd hm hdvd

/-- The Syracuse map always lands on an odd number (`3n+1 ≠ 0`). -/
theorem syracuse_odd (n : ℕ) : Odd (syracuse n) := by
  unfold syracuse
  exact oddPart_odd (by omega)

/-- The Syracuse map on odd `Z_{>=1}` -- the `F` of the
`(odd Z_{>=1}, Syr, 1)` instantiation. -/
def oddSyr (q : OddPos) : OddPos := ⟨syracuse q.1, syracuse_odd q.1⟩

/-! ### The named statement parts -/

/-- **(i) <-> (ii)**: for every `n ≥ 1`, the C-orbit of `n` contains
1 iff the T-orbit of `n` contains 1. -/
def equivalenceCT : Prop :=
  ∀ n : ℕ, 1 ≤ n → (ReachesOne collatzC n ↔ ReachesOne collatzT n)

/-- **(ii) <-> (iii)**: for every `n ≥ 1`, the T-orbit of `n`
contains 1 iff the Syr-orbit of `odd(n)` contains 1. -/
def equivalenceTSyr : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    (ReachesOne collatzT n ↔ ReachesOne syracuse (oddPart n))

/-- **Certificate transfer, T side**: any L24-schema certificate
`(W, r, Φ, m)` for `(Z_{>=1}, T, 1)` proves the charter conjecture. -/
def transferT : Prop :=
  ∀ (W : Type) (r : W → W → Prop), WellFounded r →
    ∀ (Φ : Pos → W) (m : Pos → ℕ),
      L24.Hypothesis posT posOne r Φ m → CollatzConjectureC

/-- **Certificate transfer, Syracuse side**: any L24-schema
certificate `(W, r, Φ, m)` for `(odd Z_{>=1}, Syr, 1)` proves the
charter conjecture. -/
def transferSyr : Prop :=
  ∀ (W : Type) (r : W → W → Prop), WellFounded r →
    ∀ (Φ : OddPos → W) (m : OddPos → ℕ),
      L24.Hypothesis oddSyr oddPosOne r Φ m → CollatzConjectureC

/-- **L25 (map bridges).** Reaching 1 is equivalent across C, T, Syr
-- (i) <-> (ii) and (ii) <-> (iii) for every `n ≥ 1` -- and any
L24-schema certificate for `(Z_{>=1}, T, 1)` or
`(odd Z_{>=1}, Syr, 1)` transfers to the charter conjecture. -/
def statement : Prop :=
  equivalenceCT ∧ equivalenceTSyr ∧ transferT ∧ transferSyr

end Collatz.L25
