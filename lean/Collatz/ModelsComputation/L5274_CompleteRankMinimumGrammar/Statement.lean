/-
Collatz/ModelsComputation/L5274_CompleteRankMinimumGrammar/Statement.lean -- the
statement of claim L5274 (a complete weighted grammar for inverse minima).

Wiki claim: wiki/theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar.
Statement field: For R=2^i*w in S, let Child(R) contain (kappa(2R-1),1) when R=2 mod3 and (kappa(2^(i-j+2)*3^j*w-2),2) for every 0<=j<i. Then M_d(R)=min(R,min_(Q,c in Child(R),c<=d) M_(d-c)(Q)) is a finite recursion and equals F_d(Psi(R)) for every d>=0. Along the unchanged original R0, A_k=P^k(R0) and D_k=sum_(j<k)c(A_j) give M_(D_k+b)(A_k)<=R0 nonincreasing in k. The universal existence of k,b giving strict inequality for each R0>2 is equivalent to Collatz and is not proved by this finite identity.

Rendering notes:

* `S` is the set of `IsRank` naturals of claim L5272 (`0 < R`, `Even R`,
  `¬ 3 ∣ R`), `kappa` is that claim's `kappa` applied without taking an
  odd part first (the reading of claim L5273's `Edge`), `P`, `Psi`,
  `cost` (the card's `c`) and `evenSteps` are claim L5273's, and
  `F_d` is claim L5268's `minHead d` (an element of `ℕ∞`). A rank
  `R = 2^i * w` has `i = padicValNat 2 R` and `w = oddPart R`.
* `child R` is the finite set of pairs `(Q, c)` of the card, exactly the
  listed ones: `(kappa (2R-1), 1)` when `R % 3 = 2` and
  `(kappa (2^(i-j+2) * 3^j * w - 2), 2)` for `j < i` (the natural
  subtraction is exact since the arguments are `≥ 2`). The cost `c` is a
  positive natural (`ℕ+`), which is what makes the recursion terminate.
* `M d R` is the recursion of the card, defined by well-founded recursion
  on `d`: `M d R = min R (min over (Q,c) in child R with c ≤ d of
  M (d - c) Q)`, valued in `ℕ∞` (an empty minimum is `⊤`, so the
  outer `min` with `R` is the value `R`). "Is a finite recursion" is
  rendered by the unfolding equation `recursion` for every rank and
  `d` (the recursion itself is the definition of `M`, each call lowers `d`
  because `c ≥ 1`) together with `child R` having at most `i + 1`
  elements.
* "Equals `F_d(Psi R)`" is `M d R = minHead d (Psi R)` in `ℕ∞` for every
  rank `R` and `d`.
* `A R0 k = P^[k] R0` and `D R0 k = ∑_{j<k} cost (A R0 j)`. The orbit
  clause is stated for every rank `R0` (the card fixes `R0` in `S`) and
  all `k, b`: `M (D k + b) (A k) ≤ R0`, and for each `b` the sequence
  `k ↦ M (D k + b) (A k)` does not increase.
* "The universal existence of `k, b` giving strict inequality for each
  `R0 > 2` is equivalent to Collatz" is the biconditional between
  `∀ R0 rank, 2 < R0 → ∃ k b, M (D R0 k + b) (A R0 k) < R0` and the
  corpus `CollatzConjectureT`. The remark that this is not proved by the
  finite identity alone is a comment about the other clauses and is not
  a formal part.
-/
import Collatz.Core
import Collatz.ModelsComputation.L5268_CompleteEvenBudgetMinimum.Statement
import Collatz.ModelsComputation.L5273_FiberParentFirstReturn.Statement
import Mathlib

namespace Collatz.L5274

open Collatz.L5272 (IsRank kappa)
open Collatz.L5273 (P Psi cost)
open Collatz.L5268 (minHead)

/-- The children `(Q, c)` of the rank `R = 2^i * w`: `(kappa (2R-1), 1)`
when `R = 2 mod 3` and `(kappa (2^(i-j+2) * 3^j * w - 2), 2)` for
`0 ≤ j < i`. -/
def child (R : ℕ) : Finset (ℕ × ℕ+) :=
  (if R % 3 = 2 then {(kappa (2 * R - 1), 1)} else ∅) ∪
    (Finset.range (padicValNat 2 R)).image fun j =>
      (kappa (2 ^ (padicValNat 2 R - j + 2) * 3 ^ j * oddPart R - 2), 2)

/-- The recursion `M_d(R) = min(R, min_{(Q,c) in Child(R), c <= d} M_(d-c)(Q))`,
by well-founded recursion on `d`. -/
noncomputable def M (d R : ℕ) : ℕ∞ :=
  min (R : ℕ∞) (⨅ p ∈ child R, if _h : (p.2 : ℕ) ≤ d then M (d - p.2) p.1 else ⊤)
termination_by d
decreasing_by
  have := p.2.pos
  omega

/-- `A_k = P^k(R0)`. -/
def A (R0 k : ℕ) : ℕ :=
  P^[k] R0

/-- `D_k = sum_{j<k} c(A_j)`. -/
def D (R0 k : ℕ) : ℕ :=
  ∑ j ∈ Finset.range k, cost (A R0 j)

/-- The recursion is finite: each rank has at most `i + 1` children. -/
def finiteness : Prop :=
  ∀ R, IsRank R → (child R).card ≤ padicValNat 2 R + 1

/-- The unfolding of the recursion (20). -/
def recursion : Prop :=
  ∀ R, IsRank R → ∀ d : ℕ, M d R =
    min (R : ℕ∞) (⨅ p ∈ child R, if (p.2 : ℕ) ≤ d then M (d - p.2) p.1 else ⊤)

/-- The identity (21): `M_d(R) = F_d(Psi(R))`. -/
def identity : Prop :=
  ∀ R, IsRank R → ∀ d : ℕ, M d R = minHead d (Psi R)

/-- Along the original `R0` the values are at most `R0` and nonincreasing
in `k`. -/
def orbit : Prop :=
  ∀ R0, IsRank R0 → ∀ k b : ℕ,
    M (D R0 k + b) (A R0 k) ≤ R0 ∧
      M (D R0 (k + 1) + b) (A R0 (k + 1)) ≤ M (D R0 k + b) (A R0 k)

/-- The universal strict-improvement statement (22) is equivalent to
Collatz. -/
def universal : Prop :=
  (∀ R0, IsRank R0 → 2 < R0 → ∃ k b : ℕ, M (D R0 k + b) (A R0 k) < R0) ↔
    CollatzConjectureT

/-- The full claim. -/
def statement : Prop :=
  finiteness ∧ recursion ∧ identity ∧ orbit ∧ universal

end Collatz.L5274
