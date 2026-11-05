import Collatz.ModelsComputation.CtFiniteOrbitsEight.Statement
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Flowcharts

/-!
# Intermediate models of the eight-generator reduction

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface. The reduction of the
source page `wiki/research/models_computation/ct_finite_orbits/eight_generators`
passes through four models, defined here.

* FRACTRAN (`fracStep`, `UniformHalt`): a program is a list of fractions
  `a / b`, tried in order; `N` goes to `a * N / b` for the first fraction with
  `b ∣ a * N`, and the run halts when none applies. Uniform halting is halting
  from every positive integer.
* The bounded mask map of the page's Section 7 (`maskStep`,
  `MaskTerminates`): from `(A, N)` it takes the least set bit `r` of `A` with
  `d ∣ (d + r) * N`, sending the state to `(M + A / 2 ^ r - 1, (d + r) * N / d)`,
  and halts when there is none. `maskProg M d` is the FRACTRAN program of the
  fractions `(d + r) / d` for the set bits `r` of `M`, in increasing order.
* Guarded translation systems (`Row`, `AllComponentsFinite`): rows on `K`
  nonnegative counters, each with exact-value and lower-bound guards and a
  translation vector; the page's seven-row interpreter is one such system, and
  the question is whether every component of its undirected graph is finite.
* `PrimeIntervals`: every fixed relative interval `(x, (1 + ε) x]` contains a
  prime once `x` is large, the consequence of a prime-interval estimate the
  page's prime choice uses.

`iter` and `Stops` are the L977 vocabulary for partial step functions.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness

/-! ### FRACTRAN -/

/-- A FRACTRAN program: fractions `a / b`, as pairs `(a, b)`, tried in order. -/
abbrev FracProg := List (ℕ × ℕ)

/-- Every fraction has positive numerator and denominator. -/
def FracProg.WF (P : FracProg) : Prop := ∀ f ∈ P, 0 < f.1 ∧ 0 < f.2

/-- One FRACTRAN step: the first fraction `a / b` with `b ∣ a * N` sends `N` to
`a * N / b`; `none` when no fraction applies. -/
def fracStep (P : FracProg) (N : ℕ) : Option ℕ :=
  (P.find? fun f => decide (f.2 ∣ f.1 * N)).map fun f => f.1 * N / f.2

/-- Uniform halting: the program halts from every positive integer. -/
def UniformHalt (P : FracProg) : Prop := ∀ N, 0 < N → Stops (fracStep P) N

/-! ### The bounded mask map -/

/-- The least set bit `r` of `A` with `d ∣ (d + r) * N`. -/
def maskPick (d A N : ℕ) : Option ℕ :=
  (List.range (Nat.size A)).find? fun r => A.testBit r && decide (d ∣ (d + r) * N)

/-- One step of the mask map with program mask `M` and denominator `d`. -/
def maskStep (M d : ℕ) (s : ℕ × ℕ) : Option (ℕ × ℕ) :=
  (maskPick d s.1 s.2).map fun r => (M + s.1 / 2 ^ r - 1, (d + r) * s.2 / d)

/-- The mask map terminates from every even mask `A` with `M ≤ A ≤ 2 M` and
every positive `N`. -/
def MaskTerminates (M d : ℕ) : Prop :=
  ∀ A N, Even A → M ≤ A → A ≤ 2 * M → 0 < N → Stops (maskStep M d) (A, N)

/-- The FRACTRAN program of the mask: the fractions `(d + r) / d` for the set
bits `r` of `M`, in increasing order of `r`. -/
def maskProg (M d : ℕ) : FracProg :=
  ((List.range (Nat.size M)).filter fun r => M.testBit r).map fun r => (d + r, d)

/-- The hypotheses of the page's Section 5 synchronization argument, for a
mask `M` with highest set bit `H`: every set bit `r` of `M` is a positive
offset in `pres`; offsets in `pres` lie in `[2, H + 1]`; no set bit of `M` is a
sum of two or more offsets in `pres` (Section 4); and the phase count `Φ` never
increases along a fraction `(d + r) / d` with `1 ≤ r ≤ H + 1`, and stays
constant only when `r` is in `pres` (Section 3). -/
def SyncHyps (M d H : ℕ) (pres : ℕ → Prop) (Φ : ℕ → ℕ) : Prop :=
  0 < d ∧ (∀ r, M.testBit r → 1 ≤ r ∧ pres r) ∧ M.testBit H ∧ M < 2 ^ (H + 1) ∧
    (∀ r, pres r → 2 ≤ r ∧ r ≤ H + 1) ∧
    (∀ g, M.testBit g → ∀ rs : List ℕ, 2 ≤ rs.length → (∀ r ∈ rs, pres r) → rs.sum ≠ g) ∧
    ∀ N r, 0 < N → 1 ≤ r → r ≤ H + 1 → d ∣ (d + r) * N →
      Φ ((d + r) * N / d) ≤ Φ N ∧ (Φ ((d + r) * N / d) = Φ N → pres r)

/-! ### Guarded translation systems -/

/-- A row on `K` counters: counter `i` must be at least `lo i`, and must equal
`t` when `eqv i = some t`; the row adds `delta` to the counters. -/
structure Row (K : ℕ) where
  /-- The exact-value guards. -/
  eqv : Fin K → Option ℕ
  /-- The lower-bound guards. -/
  lo : Fin K → ℕ
  /-- The translation vector. -/
  delta : Fin K → ℤ

namespace Row

variable {K : ℕ}

/-- The guards of the row hold at `c`. -/
def Enabled (ρ : Row K) (c : Fin K → ℕ) : Prop :=
  ∀ i, ρ.lo i ≤ c i ∧ ∀ t, ρ.eqv i = some t → c i = t

/-- The row moves `c` to `c'`. -/
def Fires (ρ : Row K) (c c' : Fin K → ℕ) : Prop :=
  ρ.Enabled c ∧ ∀ i, (c' i : ℤ) = c i + ρ.delta i

/-- The guards are consistent and justify every decrement. -/
def Sound (ρ : Row K) : Prop :=
  (∀ i t, ρ.eqv i = some t → ρ.lo i ≤ t) ∧
    ∀ i, ρ.delta i < 0 →
      (-ρ.delta i).toNat ≤ ρ.lo i ∨ ∃ t, ρ.eqv i = some t ∧ (-ρ.delta i).toNat ≤ t

end Row

variable {K : ℕ}

/-- Some row of the system moves `c` to `c'`. -/
def Edge (R : List (Row K)) (c c' : Fin K → ℕ) : Prop := ∃ ρ ∈ R, ρ.Fires c c'

/-- An undirected edge of the system's graph. -/
def Linked (R : List (Row K)) (c c' : Fin K → ℕ) : Prop := Edge R c c' ∨ Edge R c' c

/-- The component of `c` in the undirected graph of the system. -/
def component (R : List (Row K)) (c : Fin K → ℕ) : Set (Fin K → ℕ) :=
  {c' | Relation.ReflTransGen (Linked R) c c'}

/-- Every component of the undirected graph is finite. -/
def AllComponentsFinite (R : List (Row K)) : Prop := ∀ c, (component R c).Finite

/-- The conditions the class-transposition compiler needs: sound rows,
pairwise distinct translation vectors, and a clock counter every row
increments by one. -/
def RowsOK (R : List (Row K)) : Prop :=
  (∀ ρ ∈ R, ρ.Sound) ∧ R.Pairwise (fun ρ σ => ρ.delta ≠ σ.delta) ∧
    ∃ i : Fin K, ∀ ρ ∈ R, ρ.delta i = 1

/-! ### Primes in short intervals -/

/-- Every fixed relative interval `(x, (1 + ε) x]` contains a prime for all
large `x`. -/
def PrimeIntervals : Prop :=
  ∀ ε : ℚ, 0 < ε → ∃ X : ℕ, ∀ x : ℕ, X ≤ x → ∃ p : ℕ, p.Prime ∧ x < p ∧ (p : ℚ) ≤ (1 + ε) * x

end Collatz.CtFiniteOrbits
