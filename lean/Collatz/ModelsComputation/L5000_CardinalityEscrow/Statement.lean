/-
Collatz/ModelsComputation/L5000_CardinalityEscrow/Statement.lean -- the
statement of claim L5000 (cardinality escrow for non-return excursions).

Wiki claim: wiki/theory/models_computation/annular_gluing/L5000_cardinality_escrow.
Statement field: For the odd 3n+1 map, on the domain where the required
annular charts and upward climbs are finite, let q(p), L(p), tau(p), E(p)
have the first-exit meanings in the card and set
beta(p)=L(p)+2^(j(q(p))+1)-2. Then beta(p)=tau(p)+beta(E(p)) for an upward
exit; for a downward exit from D_J with h=j(q(E(p)))<J,
beta(p)>=tau(p)+beta(E(p)); for h>=J the deficit is
tau(p)+L(E(p))+2^(h+1)-2^(J+1)>0.

Rendering notes:

* `S` is `syracuse` (the odd part of `3n+1`) and `j(n) = ⌊log_2 n⌋` is
  `annulus n = Nat.log 2 n`; the port `p` ranges over positive odd
  integers (`Odd p`), on which the orbit of `S` stays odd and positive,
  so leaving `D_{j(n)}` is exactly changing `annulus`.
* The chart at `n` is finite (`Exits n`) when some time `t ≥ 1` has
  `annulus (S^t n) ≠ annulus n`; `tau n` is the least such `t`
  (`Nat.find`) and `E n = S^(tau n) n` is the actual exit address. A chart
  with an interior cycle has no exit time; the conventions `tau = 0`,
  `E n = n` then apply, which gives the card's `tau(1) = 0`, `E(1) = 1`
  (the orbit of `1` is the fixed point `1`, so `Exits 1` fails).
* An exit is upward (`Up n`) when `annulus n < annulus (E n)` and downward
  (`Down n`) when `annulus (E n) < annulus n`.
* The climb from a port is the relation `Climb p q L`: the finite
  concatenation of charts with upward exits starting at `p`, stopping at
  `1` or at the first chart whose exit is downward, with final port `q`
  and total number `L` of odd-map steps (`Climb.stopOne`, `Climb.stopDown`,
  `Climb.step`). "On the domain where the climbs are finite" is rendered
  by quantifying over the climb data `q L` (resp. `q' L'` for the climb of
  `E p`) of the port `p` (resp. `E p`) as hypotheses; a climb is
  deterministic, so these are the values `q(p), L(p)` (resp.
  `q(E p), L(E p)`) wherever they exist.
* `beta` is `L + F(j(q))` with `F(j) = 2^(j+1) - 2`, read in `ℤ`.
* Upward equality: `p` has an upward exit and finite climbs from `p` and
  from `E p`. Non-return: `p` has a downward exit from `D_J`
  (`J = annulus p`), the climb of `E p` ends at `q'` with
  `h = annulus q' < J`. Return (`J ≤ h`): the deficit
  `tau p + beta(E p) - beta p` equals
  `tau p + L(E p) + 2^(h+1) - 2^(J+1)` and this is positive; both
  assertions are stated.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5000

/-- `j(n) = ⌊log_2 n⌋`: the annulus index of `n`. -/
def annulus (n : ℕ) : ℕ := Nat.log 2 n

/-- The chart at `n` is finite: the orbit under `syracuse` leaves the
annulus of `n`. -/
def Exits (n : ℕ) : Prop :=
  ∃ t : ℕ, 0 < t ∧ annulus (syracuse^[t] n) ≠ annulus n

open scoped Classical in
/-- `tau(n)`: the first exit time from the annulus of `n` (`0` when the
chart is not finite, in particular at `n = 1`). -/
noncomputable def tau (n : ℕ) : ℕ :=
  if h : Exits n then Nat.find h else 0

/-- `E(n) = S^tau(n) n`: the actual exit address. -/
noncomputable def E (n : ℕ) : ℕ := syracuse^[tau n] n

/-- The chart at `n` is finite and exits upward in the annular index. -/
def Up (n : ℕ) : Prop := Exits n ∧ annulus n < annulus (E n)

/-- The chart at `n` is finite and exits downward in the annular index. -/
def Down (n : ℕ) : Prop := Exits n ∧ annulus (E n) < annulus n

/-- `Climb p q L`: the climb from the port `p` is finite, with final port
`q` and `L` odd-map steps in total. -/
inductive Climb : ℕ → ℕ → ℕ → Prop
  | stopOne : Climb 1 1 0
  | stopDown {p : ℕ} : Down p → Climb p p 0
  | step {p q L : ℕ} : Up p → Climb (E p) q L → Climb p q (tau p + L)

/-- `F(j) = 2^(j+1) - 2`. -/
def F (j : ℕ) : ℤ := 2 ^ (j + 1) - 2

/-- `beta = L + F(j(q))` for a climb with final port `q` and length `L`. -/
def beta (L q : ℕ) : ℤ := (L : ℤ) + F (annulus q)

/-- The full claim: the exact upward equality, the non-return inequality,
and the exact positive deficit at returns. -/
def statement : Prop :=
  ∀ p : ℕ, Odd p →
    (∀ q L q' L' : ℕ, Up p → Climb p q L → Climb (E p) q' L' →
      beta L q = (tau p : ℤ) + beta L' q') ∧
    (∀ q L q' L' : ℕ, Down p → Climb p q L → Climb (E p) q' L' →
      annulus q' < annulus p →
      beta L q ≥ (tau p : ℤ) + beta L' q') ∧
    (∀ q L q' L' : ℕ, Down p → Climb p q L → Climb (E p) q' L' →
      annulus p ≤ annulus q' →
      (tau p : ℤ) + beta L' q' - beta L q
          = (tau p : ℤ) + (L' : ℤ) + 2 ^ (annulus q' + 1) - 2 ^ (annulus p + 1) ∧
        0 < (tau p : ℤ) + (L' : ℤ) + 2 ^ (annulus q' + 1) - 2 ^ (annulus p + 1))

end Collatz.L5000
