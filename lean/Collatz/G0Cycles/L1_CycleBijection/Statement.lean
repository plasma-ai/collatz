/-
Collatz/G0Cycles/L1_CycleBijection/Statement.lean -- the statement of
claim L1 (cycle bijection).

Wiki claim: wiki/theory/g0_cycles/L1_cycle_bijection.
Statement field: maps on the positive integers: charter map
C(x) = x/2 for x even, 3x + 1 for x odd; shortcut map T(x) = x/2 for
x even, (3x+1)/2 for x odd. A cycle of a map is a finite nonempty set
on which the map restricts to a cyclic permutation; the trivial
cycles are {1, 4, 2} for C and {1, 2} for T. Define, for a C-cycle
Gamma_C and a T-cycle Gamma_T: Phi(Gamma_C) := Gamma_C \ D with
D := {3u + 1 : u in Gamma_C odd}, and Psi(Gamma_T) := Gamma_T union E
with E := {3u + 1 : u in Gamma_T odd}. Then Phi maps C-cycles to
T-cycles, Psi maps T-cycles to C-cycles, and they are mutually
inverse bijections between the two sets of cycles. Corresponding
cycles have exactly the same odd elements; a C-cycle of length p with
w odd elements corresponds to a T-cycle of length p - w with the same
w odd elements; the trivial cycles correspond. Consequently there are
no nontrivial T-cycles on Z+ iff there are no nontrivial C-cycles on
Z+, and for every constant B, every nontrivial T-cycle on Z+ has at
least B odd elements iff every nontrivial C-cycle on Z+ does (a
threshold that refers to anything other than the cycle's odd elements,
such as its length, need not transfer). [map: C <-> shortcut T]

Rendering notes (the fidelity file pins these):

* The charter and shortcut maps are Core's `collatzC` / `collatzT`.
* A cycle is `IsCycle f Γ`: a finite (`Finset ℕ`) nonempty subset of
  ℤ+, closed under `f`, on which every element reaches every other by
  iterating `f`. On a finite closed set this says exactly that `f|Γ`
  is a cyclic permutation of `Γ`; the kernel anchor pinning this
  reading is `isCycle_iff_orbit_of_periodic` in Proof.lean (cycle ↔
  orbit of a periodic point), pinned by the fidelity file. The
  `1 ≤ x` condition is the prose's domain ℤ+ (it excludes the junk
  fixed point `C 0 = 0`).
* `D` and `E` are the one construction `oddImage Γ = {3u + 1 : u ∈ Γ
  odd}`; `Φ(Γ) = Γ \ oddImage Γ` and `Ψ(Γ) = Γ ∪ oddImage Γ` are
  `cyclePhi` / `cyclePsi`, total on `Finset ℕ` (a benign widening: the
  statement only reads them at cycles).
* "Mutually inverse bijections between the two sets of cycles" is
  rendered by the two round-trip identities on cycles
  (`mutuallyInverse`), which is the literal bijection content; the
  fidelity file realizes the subtype `Equiv` from them.
* "Same odd elements" and the length arithmetic are stated with the
  cycle hypothesis, per the prose's "corresponding cycles"; the
  filter preservations actually hold for all finite sets (pinned in
  the fidelity file). `p - w` is ℕ-subtraction; `w ≤ p` holds under
  the hypothesis, so it is the prose's subtraction (the untruncated
  form is pinned in the fidelity file).
* "No nontrivial cycles" is rendered as "every cycle is the trivial
  one", and the odd-count bound transfer quantifies over all bounds
  `B`, both exactly as in the prose.
-/
import Collatz.Core
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.SDiff
import Mathlib.Data.Finset.Image
import Mathlib.Data.Finset.Max

namespace Collatz

/-- `IsCycle f Γ`: `Γ` is a *cycle* of `f : ℕ → ℕ` on the positive
integers -- a finite (`Finset`) nonempty subset of ℤ+, closed under
`f`, on which every element reaches every other by iterating `f`.

On a finite closed set the reach-everything condition says exactly
that the restriction `f|Γ` is a cyclic permutation of `Γ`: it forces
`f|Γ` surjective hence bijective (`IsCycle.injOn`), and a permutation
of a finite set is cyclic iff it has a single orbit, which is the
reach-everything condition again. The formal fidelity anchor is
`isCycle_iff_orbit_of_periodic` (cycle ↔ orbit of a periodic point).
The `1 ≤ x` condition is the prose's domain ℤ+ (it excludes the junk
fixed point `C 0 = 0`). -/
def IsCycle (f : ℕ → ℕ) (Γ : Finset ℕ) : Prop :=
  Γ.Nonempty ∧ (∀ x ∈ Γ, 1 ≤ x) ∧ (∀ x ∈ Γ, f x ∈ Γ) ∧
    ∀ x ∈ Γ, ∀ y ∈ Γ, ∃ k : ℕ, f^[k] x = y

/-- `oddImage Γ = {3u + 1 : u ∈ Γ odd}` -- the wiki statement's `D`
(when `Γ` argues a C-cycle) and `E` (when `Γ` argues a T-cycle): the
images of the odd elements of `Γ` under one charter-map odd step
`u ↦ 3u + 1`. Every element is even. -/
def oddImage (Γ : Finset ℕ) : Finset ℕ :=
  (Γ.filter fun u => u % 2 = 1).image fun u => 3 * u + 1

/-- `Φ` of the wiki statement: `Φ(Γ) = Γ \ D`. -/
def cyclePhi (Γ : Finset ℕ) : Finset ℕ :=
  Γ \ oddImage Γ

/-- `Ψ` of the wiki statement: `Ψ(Γ) = Γ ∪ E`. -/
def cyclePsi (Γ : Finset ℕ) : Finset ℕ :=
  Γ ∪ oddImage Γ

end Collatz

namespace Collatz.L1

/-- "Phi maps C-cycles to T-cycles". -/
def phiMapsCycles : Prop :=
  ∀ Γ : Finset ℕ, IsCycle collatzC Γ → IsCycle collatzT (cyclePhi Γ)

/-- "Psi maps T-cycles to C-cycles". -/
def psiMapsCycles : Prop :=
  ∀ Γ : Finset ℕ, IsCycle collatzT Γ → IsCycle collatzC (cyclePsi Γ)

/-- "... and they are mutually inverse bijections between the two
sets of cycles": both round trips are the identity on cycles. With
`phiMapsCycles` and `psiMapsCycles` this is literally the mutually
inverse bijection between the two sets of cycles (the fidelity file
realizes the subtype `Equiv` from exactly these four parts). -/
def mutuallyInverse : Prop :=
  (∀ Γ : Finset ℕ, IsCycle collatzC Γ → cyclePsi (cyclePhi Γ) = Γ) ∧
    ∀ Γ : Finset ℕ, IsCycle collatzT Γ → cyclePhi (cyclePsi Γ) = Γ

/-- "Corresponding cycles have exactly the same odd elements": in
both directions of the correspondence, the odd elements are preserved
as a set. -/
def oddElementsPreserved : Prop :=
  (∀ Γ : Finset ℕ, IsCycle collatzC Γ →
    (cyclePhi Γ).filter (fun u => u % 2 = 1) =
      Γ.filter (fun u => u % 2 = 1)) ∧
    ∀ Γ : Finset ℕ, IsCycle collatzT Γ →
      (cyclePsi Γ).filter (fun u => u % 2 = 1) =
        Γ.filter (fun u => u % 2 = 1)

/-- "A C-cycle of length p with w odd elements corresponds to a
T-cycle of length p - w with the same w odd elements": the length
arithmetic in both directions of the correspondence (`p - w` is
ℕ-subtraction, exact here since `w ≤ p`). -/
def lengthArithmetic : Prop :=
  (∀ Γ : Finset ℕ, IsCycle collatzC Γ →
    (cyclePhi Γ).card = Γ.card - (Γ.filter fun u => u % 2 = 1).card) ∧
    ∀ Γ : Finset ℕ, IsCycle collatzT Γ →
      (cyclePsi Γ).card = Γ.card + (Γ.filter fun u => u % 2 = 1).card

/-- "The trivial cycles are {1, 4, 2} for C and {1, 2} for T ... the
trivial cycles correspond." -/
def trivialCorrespondence : Prop :=
  IsCycle collatzC {1, 4, 2} ∧ IsCycle collatzT {1, 2} ∧
    cyclePhi {1, 4, 2} = {1, 2} ∧ cyclePsi {1, 2} = {1, 4, 2}

/-- "Consequently there are no nontrivial T-cycles on Z+ iff there
are no nontrivial C-cycles on Z+". -/
def noNontrivialEquiv : Prop :=
  (∀ Γ : Finset ℕ, IsCycle collatzT Γ → Γ = {1, 2}) ↔
    ∀ Γ : Finset ℕ, IsCycle collatzC Γ → Γ = {1, 4, 2}

/-- "... and for every constant B, every nontrivial T-cycle on Z+ has
at least B odd elements iff every nontrivial C-cycle on Z+ does." -/
def oddBoundTransfer : Prop :=
  ∀ B : ℕ,
    (∀ Γ : Finset ℕ, IsCycle collatzT Γ → Γ ≠ {1, 2} →
      B ≤ (Γ.filter fun u => u % 2 = 1).card) ↔
    ∀ Γ : Finset ℕ, IsCycle collatzC Γ → Γ ≠ {1, 4, 2} →
      B ≤ (Γ.filter fun u => u % 2 = 1).card

/-- **L1 (cycle bijection).** `Φ(Γ) = Γ \ D` maps C-cycles to
T-cycles and `Ψ(Γ) = Γ ∪ E` maps T-cycles to C-cycles, mutually
inverse (hence bijections between the two sets of cycles);
corresponding cycles have exactly the same odd elements; a C-cycle of
length `p` with `w` odd elements corresponds to a T-cycle of length
`p − w` with the same `w`; the trivial cycles `{1,4,2} ↔ {1,2}`
correspond. Consequently there are no nontrivial T-cycles on ℤ+ iff
there are no nontrivial C-cycles on ℤ+, and for every constant `B`,
every nontrivial T-cycle on ℤ+ has at least `B` odd elements iff every
nontrivial C-cycle on ℤ+ does. -/
def statement : Prop :=
  phiMapsCycles ∧ psiMapsCycles ∧ mutuallyInverse ∧
    oddElementsPreserved ∧ lengthArithmetic ∧ trivialCorrespondence ∧
    noNontrivialEquiv ∧ oddBoundTransfer

end Collatz.L1
