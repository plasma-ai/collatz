/-
Collatz/ModelsComputation/L7708_FiniteLexicographicPathSynthesis/Statement.lean -- the
statement of claim L7708 (complete finite synthesis of lexicographic path costs).

Wiki claim: wiki/theory/models_computation/L7708_finite_lexicographic_path_synthesis.
Statement field: Let G be a finite directed graph with distinct start S and
absorbing finish Z, trimmed to vertices on S-to-Z walks. For integer vector
edge costs, every complete walk has strictly positive lexicographic total cost
if and only if successive scalar vertex potentials, zero at S and Z, make the
current coordinate nonnegative on the current graph, followed by restriction
to zero reduced-cost edges and trimming, and no complete walk remains after
the last coordinate. If each coordinate is chosen independently from a
rational polyhedral convex homogeneous parameter cone with homogeneous
rational-linear edge costs, existence of any finite tuple is decidable by
maximal scalar payment; at most |E(G)| coordinates suffice whenever a tuple
exists. Rational data can be scaled coordinatewise to integer data.

Rendering notes:

* A graph is `Graph V E`: a vertex type `V`, an edge type `E` with source and
  target maps (parallel edges and loops allowed), a start and a finish. "Finite"
  is `[Fintype V] [Fintype E]`; `|E(G)|` is `Fintype.card E`. "Absorbing" is
  `Absorbing` (no edge leaves the finish), "distinct" is `start ≠ finish`, and
  "trimmed to vertices on S-to-Z walks" is `Trimmed`: every vertex is reached
  from the start and reaches the finish.
* A walk is a list of consecutive edges (`IsWalk`, vertices may repeat); a
  complete walk runs from the start to the finish. A current graph is an edge
  set `H : Set E` on the vertex set of `G`, and walks in it use only its edges.
  Trimming (`trim`) keeps the edges whose source is reached from the start and
  whose target reaches the finish inside the current graph: these are the edges
  of the subgraph spanned by the vertices that lie on complete walks.
* The total cost of a walk is the sum of its edge costs (`walkCost`); a vector
  is strictly positive lexicographically (`LexPos`) when its first nonzero
  coordinate is positive (the zero vector and the empty vector are not).
* The characterization (`characterization`) is for integer vector costs
  `c : E → Fin d → ℤ`. The layered certificate `LayerCert` is read
  recursively along the coordinates: integer potentials `p : V → ℤ` with
  `p start = p finish = 0` make the reduced cost `c e h + p (src e) - p (tgt e)`
  of the current coordinate nonnegative on every edge of the current graph,
  the next current graph is the trimming of its zero-reduced-cost edges, and
  after the last coordinate no complete walk remains. The first current graph
  is all of `E`. The potentials are integers, as in the card's proof.
* The parameter cone is given by finitely many rational generators
  `g : Fin r → Fin k → ℚ` (`InCone`: nonnegative rational combinations), the
  finite description of a rational polyhedral convex homogeneous cone (a cone
  given by finitely many rational inequalities has such generators by the
  Minkowski-Weyl theorem, which is not formalized here); the
  homogeneous rational-linear edge costs are `linCost L θ e = ∑ i, L e i * θ i`
  with `L : E → Fin k → ℚ`. A tuple of length `d` is `θ : Fin d → Fin k → ℚ`
  with every coordinate independently in the cone; it succeeds when every
  complete walk has lexicographically positive cost vector (`Succeeds`), and
  `TupleExists` asks for a successful tuple of some finite length.
* "Maximal scalar payment" (`payStep`): an edge of the current graph is payable
  (`Payable`) when some cone point and rational potentials, zero at the start
  and the finish and with nonnegative reduced costs on the current graph, give
  it strictly positive reduced cost; one stage removes all payable edges and
  trims. `maxPayment` states that a tuple exists exactly when `|E(G)|` stages,
  started from the trimmed graph, leave no complete walk. This part and the
  coordinate bound are stated for every graph with distinct start and absorbing
  finish: the trimming hypothesis is not needed there, and for a trimmed graph
  the start `trim univ` is all of `E`.
* The coordinate bound (`coordinateBound`): whenever a tuple exists, a
  successful tuple of length at most `|E(G)|` exists whose edge costs are all
  integers.
* Decidability (`decidability`) is the existence of a Mathlib-`Computable` Boolean
  function on the `Primcodable` encoding `Code` that agrees with `TupleExists`
  on every encoded instance with distinct start and absorbing finish (its value
  on other codes is unconstrained). A code
  `(S, Z, edges, k, gens, costs)` has vertices `ℕ` with start `S` and finish
  `Z`; its edges are the entries `(source, target)` of the list `edges`
  (so `Fin edges.length` is the edge type); the parameter dimension is `k`;
  each entry of `gens` is one generator and each entry of `costs` one edge's
  cost functional, both as lists of rationals written `(num, den) : ℤ × ℕ`
  with value `num / den` (`ratOf`, Lean's division, so a zero denominator reads
  as `0`), read at the coordinates `i < k` with missing entries `0`
  (`Code.gens`, `Code.costs`). Every finite instance with vertices in `ℕ` has a
  code; the code part assumes no trimming. "Decidable by maximal scalar
  payment" is rendered by `maxPayment` together with `decidability`: the
  decider of the proof computes these stages, but `decidability` itself only
  asserts a computable decider.
* "Rational data can be scaled coordinatewise to integer data" (`scaling`):
  for rational vector edge costs on a finite edge set there are positive
  integer scales, one per coordinate, whose scaled costs are integers and give
  every walk the same lexicographic sign.
-/
import Mathlib

namespace Collatz.L7708

/-- A directed multigraph with a start vertex and a finish vertex. -/
structure Graph (V E : Type) where
  /-- The source of an edge. -/
  src : E → V
  /-- The target of an edge. -/
  tgt : E → V
  /-- The start vertex `S`. -/
  start : V
  /-- The finish vertex `Z`. -/
  finish : V

namespace Graph

variable {V E : Type} (G : Graph V E)

/-- `G.IsWalk H u w v`: the edge list `w` is a walk from `u` to `v` along edges
of `H`. -/
def IsWalk (H : Set E) : V → List E → V → Prop
  | u, [], v => u = v
  | u, e :: w, v => e ∈ H ∧ G.src e = u ∧ IsWalk H (G.tgt e) w v

/-- `v` is reached from `u` by a walk in `H`. -/
def Reach (H : Set E) (u v : V) : Prop :=
  ∃ w : List E, G.IsWalk H u w v

/-- The current graph `H` has a complete walk (from the start to the finish). -/
def HasComplete (H : Set E) : Prop :=
  ∃ w : List E, G.IsWalk H G.start w G.finish

/-- Trimming: the edges of `H` whose source is reached from the start and whose
target reaches the finish inside `H`. -/
def trim (H : Set E) : Set E :=
  {e | e ∈ H ∧ G.Reach H G.start (G.src e) ∧ G.Reach H (G.tgt e) G.finish}

/-- The finish is absorbing: no edge leaves it. -/
def Absorbing : Prop :=
  ∀ e : E, G.src e ≠ G.finish

/-- The graph is trimmed to the vertices on complete walks. -/
def Trimmed : Prop :=
  ∀ v : V, G.Reach Set.univ G.start v ∧ G.Reach Set.univ v G.finish

/-- The reduced cost `c e + p (src e) - p (tgt e)` of an edge under potentials
`p`. -/
def reduced {R : Type} [AddCommGroup R] (c : E → R) (p : V → R) (e : E) : R :=
  c e + p (G.src e) - p (G.tgt e)

end Graph

/-- The total cost of a walk. -/
def walkCost {E R : Type} [AddCommMonoid R] (c : E → R) (w : List E) : R :=
  (w.map c).sum

/-- Strict lexicographic positivity: the first nonzero coordinate is positive. -/
def LexPos {R : Type} [Zero R] [LT R] {d : ℕ} (x : Fin d → R) : Prop :=
  ∃ h : Fin d, (∀ j : Fin d, j < h → x j = 0) ∧ 0 < x h

namespace Graph

variable {V E : Type} (G : Graph V E)

/-- The layered certificate for the integer vector costs `c` on the current
graph `H`: potentials zero at the start and the finish make the first
coordinate nonnegative on `H`, the remaining coordinates certify the trimmed
zero-reduced-cost graph, and after the last coordinate no complete walk
remains. -/
def LayerCert : (d : ℕ) → (E → Fin d → ℤ) → Set E → Prop
  | 0, _, H => ¬ G.HasComplete H
  | d + 1, c, H => ∃ p : V → ℤ, p G.start = 0 ∧ p G.finish = 0 ∧
      (∀ e ∈ H, 0 ≤ G.reduced (fun f => c f 0) p e) ∧
      LayerCert d (fun f => Fin.tail (c f))
        (G.trim {e | e ∈ H ∧ G.reduced (fun f => c f 0) p e = 0})

end Graph

/-- `θ` lies in the cone generated by `g`: a nonnegative rational combination of
the generators. -/
def InCone {k r : ℕ} (g : Fin r → Fin k → ℚ) (θ : Fin k → ℚ) : Prop :=
  ∃ μ : Fin r → ℚ, (∀ j, 0 ≤ μ j) ∧ θ = ∑ j, μ j • g j

/-- The homogeneous rational-linear edge cost `∑ i, L e i * θ i` at the
parameter `θ`. -/
def linCost {E : Type} {k : ℕ} (L : E → Fin k → ℚ) (θ : Fin k → ℚ) (e : E) : ℚ :=
  ∑ i, L e i * θ i

namespace Graph

variable {V E : Type} (G : Graph V E)

/-- The tuple `θ` succeeds on `H`: every complete walk in `H` has a
lexicographically positive cost vector. -/
def Succeeds {k d : ℕ} (L : E → Fin k → ℚ) (H : Set E) (θ : Fin d → Fin k → ℚ) :
    Prop :=
  ∀ w : List E, G.IsWalk H G.start w G.finish →
    LexPos fun h => walkCost (linCost L (θ h)) w

/-- Some finite tuple of cone points succeeds on the whole graph. -/
def TupleExists {k r : ℕ} (g : Fin r → Fin k → ℚ) (L : E → Fin k → ℚ) : Prop :=
  ∃ (d : ℕ) (θ : Fin d → Fin k → ℚ), (∀ h, InCone g (θ h)) ∧ G.Succeeds L Set.univ θ

/-- An edge of `H` is payable: some cone point and rational potentials, zero at
the start and the finish, with nonnegative reduced costs on `H`, give it strictly
positive reduced cost. -/
def Payable {k r : ℕ} (g : Fin r → Fin k → ℚ) (L : E → Fin k → ℚ) (H : Set E)
    (e : E) : Prop :=
  e ∈ H ∧ ∃ θ : Fin k → ℚ, InCone g θ ∧ ∃ p : V → ℚ, p G.start = 0 ∧ p G.finish = 0 ∧
    (∀ f ∈ H, 0 ≤ G.reduced (linCost L θ) p f) ∧ 0 < G.reduced (linCost L θ) p e

/-- One stage of maximal scalar payment: remove every payable edge and trim. -/
def payStep {k r : ℕ} (g : Fin r → Fin k → ℚ) (L : E → Fin k → ℚ) (H : Set E) :
    Set E :=
  G.trim {e | e ∈ H ∧ ¬ G.Payable g L H e}

end Graph

/-- A rational number written as a numerator and a denominator. -/
def ratOf (q : ℤ × ℕ) : ℚ :=
  q.1 / q.2

/-- An encoded instance `(S, Z, edges, k, gens, costs)`. -/
abbrev Code : Type :=
  ℕ × ℕ × List (ℕ × ℕ) × ℕ × List (List (ℤ × ℕ)) × List (List (ℤ × ℕ))

/-- The graph of a code: vertices `ℕ`, edges the entries of the edge list. -/
def Code.graph (x : Code) : Graph ℕ (Fin x.2.2.1.length) where
  src e := (x.2.2.1.get e).1
  tgt e := (x.2.2.1.get e).2
  start := x.1
  finish := x.2.1

/-- The cone generators of a code, read at the coordinates `i < k`. -/
def Code.gens (x : Code) : Fin x.2.2.2.2.1.length → Fin x.2.2.2.1 → ℚ :=
  fun j i => ratOf ((x.2.2.2.2.1.get j).getD i (0, 1))

/-- The edge cost functionals of a code, read at the coordinates `i < k`. -/
def Code.costs (x : Code) : Fin x.2.2.1.length → Fin x.2.2.2.1 → ℚ :=
  fun e i => ratOf ((x.2.2.2.2.2.getD e []).getD i (0, 1))

/-- The characterization of strictly positive lexicographic walk costs by the
layered potential certificate. -/
def characterization : Prop :=
  ∀ (V E : Type) [Fintype V] [Fintype E] (G : Graph V E),
    G.start ≠ G.finish → G.Absorbing → G.Trimmed →
    ∀ (d : ℕ) (c : E → Fin d → ℤ),
      ((∀ w : List E, G.IsWalk Set.univ G.start w G.finish →
          LexPos fun h => walkCost (fun e => c e h) w) ↔
        G.LayerCert d c Set.univ)

/-- A finite tuple exists exactly when `|E(G)|` stages of maximal scalar payment
leave no complete walk. -/
def maxPayment : Prop :=
  ∀ (V E : Type) [Fintype E] (G : Graph V E) (k r : ℕ) (g : Fin r → Fin k → ℚ)
    (L : E → Fin k → ℚ), G.start ≠ G.finish → G.Absorbing →
    (G.TupleExists g L ↔
      ¬ G.HasComplete ((G.payStep g L)^[Fintype.card E] (G.trim Set.univ)))

/-- At most `|E(G)|` coordinates suffice, with integer edge costs. -/
def coordinateBound : Prop :=
  ∀ (V E : Type) [Fintype E] (G : Graph V E) (k r : ℕ) (g : Fin r → Fin k → ℚ)
    (L : E → Fin k → ℚ), G.start ≠ G.finish → G.Absorbing → G.TupleExists g L →
    ∃ (d : ℕ) (θ : Fin d → Fin k → ℚ), d ≤ Fintype.card E ∧ (∀ h, InCone g (θ h)) ∧
      (∀ h e, ∃ z : ℤ, linCost L (θ h) e = z) ∧ G.Succeeds L Set.univ θ

/-- Existence of a finite tuple is decidable. -/
def decidability : Prop :=
  ∃ f : Code → Bool, Computable f ∧
    ∀ x : Code, x.graph.start ≠ x.graph.finish → x.graph.Absorbing →
      (f x = true ↔ x.graph.TupleExists x.gens x.costs)

/-- Rational vector costs scale coordinatewise to integer costs with the same
lexicographic sign on every walk. -/
def scaling : Prop :=
  ∀ (E : Type) [Fintype E] (d : ℕ) (c : E → Fin d → ℚ),
    ∃ N : Fin d → ℕ, (∀ h, 0 < N h) ∧ ∃ c' : E → Fin d → ℤ,
      (∀ e h, (c' e h : ℚ) = N h * c e h) ∧
      ∀ w : List E, (LexPos (fun h => walkCost (fun e => c e h) w) ↔
        LexPos (fun h => walkCost (fun e => c' e h) w))

/-- The full claim: the layered characterization, maximal payment, the
coordinate bound, decidability, and coordinatewise integer scaling. -/
def statement : Prop :=
  characterization ∧ maxPayment ∧ coordinateBound ∧ decidability ∧ scaling

end Collatz.L7708
