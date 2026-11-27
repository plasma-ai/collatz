/-
Collatz/ModelsComputation/L5273_FiberParentFirstReturn/Statement.lean -- the
statement of claim L5273 (the complete fiber parent and its first-return
conjugacy).

Wiki claim: wiki/theory/models_computation/source_elimination/L5273_fiber_parent_first_return.
Statement field: On S={positive even integers prime to3}, take B edges
R->kappa(2R-1) for R=2 mod3 and sibling edges from every
h_j=2^(i-j)*3^j*w-1 in the fiber R=2^i*w, 0<=j<i. Every rank Q=2^i*w has
exactly one parent: P(Q)=(3^i*w+1)/2 if 3^i*w=3 mod4;
P(Q)=(3^(i-1)*w+1)/2 if i>=2 and 3^i*w=1 mod4; and P(Q)=kappa((Q+2)/4)
otherwise. Psi(Q)=3^i*w-1 bijects S with positive integers congruent to2
mod6 and conjugates P to the first positive-time return of T to that
section. The parent edge has exactly one even step in the first case and
two in the others. Hence universal P convergence to2 is equivalent to
Collatz. Also P^floor(a/2)(rho(n))=rho((3n+1)/2^a) for every positive odd
n and a=v2(3n+1).

Rendering notes:

* `S` is the set of `IsRank` naturals of claim L5272 (`0 < R`, `Even R`,
  `¬ 3 ∣ R`), and `kappa` is that claim's `kappa`
  (`2^v3(a) * (a / 3^v3(a))`). A rank `Q = 2^i * w` has `i = padicValNat 2 Q`
  and `w = oddPart Q` (the corpus `oddPart`, `Q / 2^i`), which is the
  unique decomposition with `w` odd; for a rank `w` is also prime to 3.
* The sibling of a head `h` is the head `4h + 1` (the corpus map `V`), whose
  rank is `kappa(4h + 2)`; for `h = h_j` with `j >= 1` this is the card's
  rank `Q_j = 2^(i-j+2) 3^j w - 2`, and for `j = 0` it is `kappa(4R-2)`.
  `head R j` is `h_j = 2^(i-j) * 3^j * w - 1` (exact subtraction), and
  `Edge R Q` is the edge relation of the graph on `S`: `R` is a rank and
  either `R % 3 = 2` and `Q = kappa(2R-1)` (a B edge) or `Q` is the rank
  of the sibling of some head `h_j`, `j < i` (a sibling edge).
* "Every rank has exactly one parent" is part (1): `P Q` is a rank, has an
  edge into `Q`, and every `R` with an edge into `Q` equals `P Q`. `P` is
  the three-case formula of the card on `Q`'s own decomposition; its
  third case is "otherwise" (not the first two). `P` is total on `ℕ`, its
  values off `S` are not used.
* `Psi` is `3^i * w - 1` on `Q`'s decomposition; "bijects S with the
  positive integers congruent to 2 mod 6" is `Set.BijOn Psi S sectionM`
  with `sectionM = {y | 0 < y ∧ y % 6 = 2}`.
* `T` is the corpus shortcut map `collatzT`. "The first positive-time
  return of T to the section from y" landing at `z` after `t` steps is
  `IsFirstReturn y t z`: `1 <= t`, `T^t y = z`, `z` in the section, and no
  `T^s y`, `0 < s < t`, in the section. "Conjugates P to the first
  return" is part (3): for every rank `Q` the first return from `Psi Q`
  exists, lands at `Psi (P Q)`, and (the last part of that clause) its
  number of even steps, counted over the times `s < t` at which `T^s y`
  is even, equals `cost Q`, which is 1 when `3^i * w % 4 = 3` and 2
  otherwise.
* "Universal P convergence to 2" is `∀ Q, IsRank Q → ∃ k, P^[k] Q = 2`;
  "Collatz" is the corpus `CollatzConjectureT` (shortcut form).
* `rho n = kappa (n + 1)` for odd `n`; the last part is stated for every
  odd `n` (positive automatically), with `a = padicValNat 2 (3n+1)` and
  `floor(a/2)` the natural-number division `a / 2`.
-/
import Collatz.Core
import Collatz.ModelsComputation.L5272_RestrictedSiblingRoots.Statement
import Mathlib

namespace Collatz.L5273

open Collatz.L5272 (IsRank kappa)

/-- The head `h_j = 2^(i-j) * 3^j * w - 1` of the fiber of the rank
`R = 2^i * w`. -/
def head (R j : ℕ) : ℕ :=
  2 ^ (padicValNat 2 R - j) * 3 ^ j * oddPart R - 1

/-- The edges of the graph on `S`: the B edge `R -> kappa(2R-1)` for
`R = 2 mod 3`, and the sibling edge from every head `h_j`, `j < i`, of the
fiber of `R` to the rank `kappa(4 h_j + 2)` of its sibling `4 h_j + 1`. -/
def Edge (R Q : ℕ) : Prop :=
  IsRank R ∧ (R % 3 = 2 ∧ Q = kappa (2 * R - 1) ∨
    ∃ j, j < padicValNat 2 R ∧ Q = kappa (4 * head R j + 2))

/-- The parent `P(Q)` of a rank `Q = 2^i * w`. -/
def P (Q : ℕ) : ℕ :=
  if 3 ^ padicValNat 2 Q * oddPart Q % 4 = 3 then
    (3 ^ padicValNat 2 Q * oddPart Q + 1) / 2
  else if 2 ≤ padicValNat 2 Q ∧ 3 ^ padicValNat 2 Q * oddPart Q % 4 = 1 then
    (3 ^ (padicValNat 2 Q - 1) * oddPart Q + 1) / 2
  else kappa ((Q + 2) / 4)

/-- `Psi(Q) = 3^i * w - 1` for `Q = 2^i * w`. -/
def Psi (Q : ℕ) : ℕ :=
  3 ^ padicValNat 2 Q * oddPart Q - 1

/-- The section `M`: positive integers congruent to 2 modulo 6. -/
def sectionM : Set ℕ :=
  {y | 0 < y ∧ y % 6 = 2}

/-- `z` is the first positive-time return of `T` to the section from `y`,
reached after `t` steps. -/
def IsFirstReturn (y t z : ℕ) : Prop :=
  1 ≤ t ∧ collatzT^[t] y = z ∧ z ∈ sectionM ∧
    ∀ s, 1 ≤ s → s < t → collatzT^[s] y ∉ sectionM

/-- The number of even steps among the first `t` steps of the `T`-orbit
of `y`. -/
def evenSteps (y t : ℕ) : ℕ :=
  ((Finset.range t).filter fun s => Even (collatzT^[s] y)).card

/-- The even cost of the parent edge into `Q = 2^i * w`: 1 when
`3^i * w = 3 mod 4`, otherwise 2. -/
def cost (Q : ℕ) : ℕ :=
  if 3 ^ padicValNat 2 Q * oddPart Q % 4 = 3 then 1 else 2

/-- The rank `rho(n) = kappa(n + 1)` of an odd `n`. -/
def rho (n : ℕ) : ℕ :=
  kappa (n + 1)

def statement : Prop :=
  (∀ Q, IsRank Q → IsRank (P Q) ∧ Edge (P Q) Q ∧ ∀ R, Edge R Q → R = P Q) ∧
  Set.BijOn Psi {Q | IsRank Q} sectionM ∧
  (∀ Q, IsRank Q → ∃ t, IsFirstReturn (Psi Q) t (Psi (P Q)) ∧
    evenSteps (Psi Q) t = cost Q) ∧
  ((∀ Q, IsRank Q → ∃ k, P^[k] Q = 2) ↔ CollatzConjectureT) ∧
  (∀ n, Odd n →
    P^[padicValNat 2 (3 * n + 1) / 2] (rho n) =
      rho ((3 * n + 1) / 2 ^ padicValNat 2 (3 * n + 1)))

end Collatz.L5273
