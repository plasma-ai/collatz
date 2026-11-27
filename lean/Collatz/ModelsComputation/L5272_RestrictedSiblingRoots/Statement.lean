/-
Collatz/ModelsComputation/L5272_RestrictedSiblingRoots/Statement.lean --
the statement of claim L5272 (root obstructions to restricted sibling
constructors).

Wiki claim: wiki/theory/models_computation/source_elimination/L5272_restricted_sibling_roots.
Statement field: On positive even ranks prime to3, put Phi(R)=4R-2 for
R=1 mod3 and Phi(R)=kappa(2R-1) for R=2 mod3, where
kappa(a)=2^v3(a)*a/3^v3(a). Phi is injective and its roots Q=2^i*w are
exactly i=1,w=11 mod12 or i>=2,3^i*w=1 mod4. Adding Sigma(R)=kappa(4R-2)
leaves indegree at most one and roots exactly Q=22 mod24. In each graph
there are unbounded starting ranks from which no allowed finite forward
path reaches a smaller rank, so neither graph supplies universal descent
outside a finite base.

Rendering notes:

* Ranks are natural numbers; "positive even ranks prime to 3" is
  `IsRank R` (`0 < R`, `Even R`, `¬ 3 ∣ R`). Natural-number subtraction
  is exact on ranks (`R ≥ 1`).
* `kappa a = 2 ^ v * (a / 3 ^ v)` with `v = padicValNat 3 a` (exact
  division, since `3 ^ v ∣ a`). `Phi` is defined by `R % 3 = 1` versus
  the other case; on ranks the other case is `R % 3 = 2`, the only one
  the prose uses.
* The statement's first two parts say that `Phi` and `Sigma` map ranks
  to ranks, so that each is a graph on ranks; "Phi is injective" is
  injectivity on ranks.
* A root is a rank outside the image on ranks. In the write-up
  `Q = 2^i * w` the factor `w` is odd and prime to 3
  (`Nat.Coprime w 6`) and `i ≥ 1`, which is exactly the set of ranks.
  The Phi root classification is stated for every such `(i, w)`.
* In the enlarged graph the edges are `R -> Phi R` and `R -> Sigma R`;
  "indegree at most one" is that two ranks with an edge into the same
  `Q` coincide (a coincident edge `Phi R = Sigma R` is one edge, so it
  counts once); its roots are the ranks `Q` with no incoming edge from
  a rank, exactly `Q % 24 = 22`.
* "Allowed finite forward path" is `Relation.ReflTransGen` of the edge
  relation (length zero allowed; the enlarged graph chooses either
  move at each step, adaptively). "Reaches a smaller rank" is `R' < R`;
  "unbounded starting ranks" is `∀ N, ∃ R > N` with every reachable
  `R'` satisfying `R ≤ R'`. A finite base `B` is covered because
  `N` bounds any finite set of ranks, so ranks above `N` always include
  ones with no descent path.
-/
import Mathlib

namespace Collatz.L5272

/-- Positive even ranks prime to 3. -/
def IsRank (R : ℕ) : Prop :=
  0 < R ∧ Even R ∧ ¬ 3 ∣ R

/-- `kappa(a) = 2^v3(a) * a / 3^v3(a)`. -/
def kappa (a : ℕ) : ℕ :=
  2 ^ padicValNat 3 a * (a / 3 ^ padicValNat 3 a)

/-- The greedy move: `4R - 2` for `R = 1 mod 3`, `kappa(2R - 1)` for
`R = 2 mod 3`. -/
def Phi (R : ℕ) : ℕ :=
  if R % 3 = 1 then 4 * R - 2 else kappa (2 * R - 1)

/-- The canonical sibling move `kappa(4R - 2)`. -/
def Sigma (R : ℕ) : ℕ :=
  kappa (4 * R - 2)

/-- The `Phi` graph edge relation. -/
def PhiEdge (a b : ℕ) : Prop :=
  b = Phi a

/-- The enlarged graph edge relation: either move. -/
def SigmaEdge (a b : ℕ) : Prop :=
  b = Phi a ∨ b = Sigma a

def statement : Prop :=
  (∀ R, IsRank R → IsRank (Phi R)) ∧
  (∀ R, IsRank R → IsRank (Sigma R)) ∧
  Set.InjOn Phi {R | IsRank R} ∧
  (∀ i w : ℕ, 1 ≤ i → Nat.Coprime w 6 →
    ((¬ ∃ R, IsRank R ∧ Phi R = 2 ^ i * w) ↔
      (i = 1 ∧ w % 12 = 11 ∨ 2 ≤ i ∧ 3 ^ i * w % 4 = 1))) ∧
  (∀ Q R₁ R₂ : ℕ, IsRank R₁ → IsRank R₂ →
    (Phi R₁ = Q ∨ Sigma R₁ = Q) → (Phi R₂ = Q ∨ Sigma R₂ = Q) → R₁ = R₂) ∧
  (∀ Q : ℕ, IsRank Q →
    ((¬ ∃ R, IsRank R ∧ (Phi R = Q ∨ Sigma R = Q)) ↔ Q % 24 = 22)) ∧
  (∀ N : ℕ, ∃ R, IsRank R ∧ N < R ∧
    ∀ R', Relation.ReflTransGen PhiEdge R R' → R ≤ R') ∧
  (∀ N : ℕ, ∃ R, IsRank R ∧ N < R ∧
    ∀ R', Relation.ReflTransGen SigmaEdge R R' → R ≤ R')

end Collatz.L5272
