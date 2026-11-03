/-
Collatz/G2Divergence/L957_OddMultiplierCirculationLattice/Statement.lean --
the statement of claim L957 (odd multiplier circulation lattice).

Wiki claim: wiki/theory/g2_divergence/L957_odd_multiplier_circulation_lattice.
Statement field: Let a>=3 be odd, K>=1 and M=2^K. Let G_M have vertices
0,...,M-1 and edges I=0,...,2M-1, from I mod M to floor(I/2). Let H_(a,M)
have vertices 0,...,aM-1 and edges R=0,...,2aM-1, from R mod aM to
floor(R/2). The input edge projection is floor(R/a), the output edge
projection is R mod 2M, and the corresponding vertex projections are
floor(r/a) and r mod M. Write C_G and C_H for their integral circulation
lattices and ell for total edge count. The joint image L of C_H in
C_G x C_G has finite index in D={(u,v):ell(u)=ell(v)}. Its input
projection is all of C_G. Both graphs are strongly connected. The all-one
H edge vector is a positive circulation and each of its two projected edge
vectors is the constant vector a. These assertions concern signed integer
circulations; positive path realization additionally requires the stated
boundary balance and connectivity. [map: binary multiplication]

Rendering notes:

* Vertices and edges of `G_M` and `H_(a,M)` are `Fin N` and `Fin (2 * N)`
  with `N = M` and `N = a * M`; the one pair `src N`, `tgt N` renders both
  graphs (edge `R` runs from `R mod N` to `floor(R/2)`, by ℕ division).
  The four projections are `inEdge`, `outEdge`, `inVert`, `outVert`, with
  `a` and `M` explicit.
* `C_G`, `C_H` are `circ M`, `circ (a * M)`: the integer edge vectors whose
  outgoing sum equals the incoming sum at every vertex. `ell` is the
  total edge count `∑ I, f I`, and `D` is `eqLen M`, the pairs of
  circulations of `G_M` with equal total edge count.
* The joint image `L` is `jointImage a M`, the image of `circ (a * M)`
  under the pair of edge pushforwards `push (inEdge a M)` and
  `push (outEdge a M)` (sums over fibers). "Finite index in `D`" is
  `relIndex ≠ 0` together with `L ≤ D`, since `relIndex` is `0` for infinite
  index; "its input projection is all of `C_G`" is the image of `L` under
  the first coordinate equal to `circ M`.
* "Strongly connected" is `StronglyConnected N`: every vertex reaches every
  vertex along `Adj N`, the reflexive-transitive closure of the edge
  relation.
* The vertex projections are stated as compatibility of the edge
  projections with `src` and `tgt` (all four conjuncts, for every edge
  `R`), the form in which the prose uses them.
* The positive circulation is the all-one vector `(1 : Fin (2 * (a * M)) → ℤ)`:
  it lies in `circ (a * M)`, has every entry positive, and both pushforwards
  are the constant vector with value `a`.
* The hypotheses `a ≥ 3`, `a` odd, `K ≥ 1`, `M = 2 ^ K` are quantified
  in `statement`. The closing sentence of the field, that positive path
  realization needs boundary balance and connectivity, is a scope note on
  the intended use of the signed results and is not a conjunct.
-/
import Mathlib

namespace Collatz.L957

/-- Source vertex `R mod N` of edge `R` of the binary graph on `N` vertices. -/
def src (N : ℕ) (R : Fin (2 * N)) : Fin N :=
  ⟨R.val % N, Nat.mod_lt _ (by have := R.2; omega)⟩

/-- Target vertex `floor(R/2)` of edge `R` of the binary graph on `N` vertices. -/
def tgt (N : ℕ) (R : Fin (2 * N)) : Fin N :=
  ⟨R.val / 2, by have := R.2; omega⟩

/-- There is an edge from `u` to `v`. -/
def Adj (N : ℕ) (u v : Fin N) : Prop :=
  ∃ R : Fin (2 * N), src N R = u ∧ tgt N R = v

/-- Every vertex is reachable from every vertex. -/
def StronglyConnected (N : ℕ) : Prop :=
  ∀ u v : Fin N, Relation.ReflTransGen (Adj N) u v

/-- Integral circulations: outgoing sum equals incoming sum at every vertex. -/
def circ (N : ℕ) : AddSubgroup (Fin (2 * N) → ℤ) where
  carrier := {f | ∀ v : Fin N, ∑ R with src N R = v, f R = ∑ R with tgt N R = v, f R}
  zero_mem' := by intro v; simp
  add_mem' := by
    intro f g hf hg v
    simp only [Pi.add_apply, Finset.sum_add_distrib]
    rw [hf v, hg v]
  neg_mem' := by
    intro f hf v
    simp only [Pi.neg_apply, Finset.sum_neg_distrib]
    rw [hf v]

/-- Total edge count of an edge vector. -/
def ell (N : ℕ) : (Fin (2 * N) → ℤ) →+ ℤ where
  toFun f := ∑ I, f I
  map_zero' := by simp
  map_add' := by intro f g; simp [Finset.sum_add_distrib]

/-- Pushforward of edge vectors along a map of edge sets. -/
def push {E E' : Type} [Fintype E] [DecidableEq E'] (g : E → E') : (E → ℤ) →+ (E' → ℤ) where
  toFun f e' := ∑ e with g e = e', f e
  map_zero' := by ext; simp
  map_add' := by intro f g; ext; simp [Finset.sum_add_distrib]

/-- Input edge projection `R ↦ floor(R/a)`. -/
def inEdge (a M : ℕ) (R : Fin (2 * (a * M))) : Fin (2 * M) :=
  ⟨R.val / a, Nat.div_lt_of_lt_mul (by have := R.2; linarith)⟩

/-- Output edge projection `R ↦ R mod 2M`. -/
def outEdge (a M : ℕ) (R : Fin (2 * (a * M))) : Fin (2 * M) :=
  ⟨R.val % (2 * M), Nat.mod_lt _ (by
    have h := R.2
    rcases Nat.eq_zero_or_pos M with h0 | h0
    · subst h0; simp at h
    · omega)⟩

/-- Input vertex projection `r ↦ floor(r/a)`. -/
def inVert (a M : ℕ) (r : Fin (a * M)) : Fin M :=
  ⟨r.val / a, Nat.div_lt_of_lt_mul (by have := r.2; linarith)⟩

/-- Output vertex projection `r ↦ r mod M`. -/
def outVert (a M : ℕ) (r : Fin (a * M)) : Fin M :=
  ⟨r.val % M, Nat.mod_lt _ (by
    have h := r.2
    rcases Nat.eq_zero_or_pos M with h0 | h0
    · subst h0; simp at h
    · exact h0)⟩

/-- The joint image `L` of `C_H` in `C_G × C_G` under the input and output edge projections. -/
def jointImage (a M : ℕ) : AddSubgroup ((Fin (2 * M) → ℤ) × (Fin (2 * M) → ℤ)) :=
  (circ (a * M)).map ((push (inEdge a M)).prod (push (outEdge a M)))

/-- `D = {(u,v) ∈ C_G × C_G : ell(u) = ell(v)}`. -/
def eqLen (M : ℕ) : AddSubgroup ((Fin (2 * M) → ℤ) × (Fin (2 * M) → ℤ)) where
  carrier := {p | p.1 ∈ circ M ∧ p.2 ∈ circ M ∧ ell M p.1 = ell M p.2}
  zero_mem' := by simp [(circ M).zero_mem]
  add_mem' := by
    intro p q hp hq
    refine ⟨(circ M).add_mem hp.1 hq.1, (circ M).add_mem hp.2.1 hq.2.1, ?_⟩
    simp [hp.2.2, hq.2.2]
  neg_mem' := by
    intro p hp
    refine ⟨(circ M).neg_mem hp.1, (circ M).neg_mem hp.2.1, ?_⟩
    simp [hp.2.2]

/-- Claim L957. -/
def statement : Prop :=
  ∀ a K M : ℕ, 3 ≤ a → Odd a → 1 ≤ K → M = 2 ^ K →
    jointImage a M ≤ eqLen M ∧
    (jointImage a M).relIndex (eqLen M) ≠ 0 ∧
    (jointImage a M).map (AddMonoidHom.fst _ _) = circ M ∧
    StronglyConnected M ∧
    StronglyConnected (a * M) ∧
    (∀ R : Fin (2 * (a * M)),
      inVert a M (src (a * M) R) = src M (inEdge a M R) ∧
      inVert a M (tgt (a * M) R) = tgt M (inEdge a M R) ∧
      outVert a M (src (a * M) R) = src M (outEdge a M R) ∧
      outVert a M (tgt (a * M) R) = tgt M (outEdge a M R)) ∧
    ((1 : Fin (2 * (a * M)) → ℤ) ∈ circ (a * M) ∧
      (∀ R : Fin (2 * (a * M)), 0 < (1 : Fin (2 * (a * M)) → ℤ) R) ∧
      push (inEdge a M) 1 = (fun _ => (a : ℤ)) ∧
      push (outEdge a M) 1 = (fun _ => (a : ℤ)))

end Collatz.L957
