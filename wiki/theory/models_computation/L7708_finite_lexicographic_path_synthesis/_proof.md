---
name: theory/models_computation/L7708_finite_lexicographic_path_synthesis/_proof
title: "Proof of complete finite lexicographic path synthesis"
desc: "Shortest-path potentials isolate zero-cost complete walks, and maximal payment preserves every possible later coordinate."
tags: []
sources: []
created: 2026-10-27T12:10:11Z
updated: 2026-10-27T12:10:11Z
---

# Proof of complete finite lexicographic path synthesis

***

## 1. The overly uniform path certificate loses legal resets

Let a finite directed graph have a start S and an absorbing finish Z. Its
edges carry vectors in Z^d, and complete paths are finite S-to-Z paths. The
desired property is that every complete path has positive lexicographic
total cost. Requiring vector potentials that make every internal edge
lexicographically nonnegative is sufficient, but is not necessary.

The three edges S->v, v->v, v->Z with costs (1,0), (0,-1), (0,0) have complete
costs (1,-k), k>=0. Every cost is positive, but a potential cancels on the
self-loop and cannot make (0,-1) lexicographically nonnegative. The first
coordinate has already paid; the second coordinate can reset freely.
`evidence/util/path_potentials.py` accepts this example, rejects the unpaid version
with costs (0,0),(0,-1),(0,1), rejects a zero completed path, and accepts
payment solely in the second coordinate. All four are exact finite tests.

## 2. Scalar graph potentials are complete on a trimmed graph

Trim the graph so every vertex is reachable from S and can reach Z. For
integer edge costs c(e), the following are equivalent:

1. Every complete path has cost at least zero.
2. There are integer potentials p with p(S)=p(Z)=0 and
   c(u,v)+p(u)-p(v)>=0 on every edge.

The backward implication is telescoping. For the forward implication, a
negative directed cycle would lie on a complete path, and enough repetitions
would give negative total cost. Thus no negative cycle exists. Let d(v) be
the shortest cost from S to v. A shortest simple path exists, all distances
are integers, d(S)=0 and d(Z)>=0. Set p(v)=d(v) for v!=Z and p(Z)=0. Every
internal reduced cost is nonnegative by the shortest-path inequality; every
edge into Z has reduced cost at least d(Z)>=0. There are no edges out of Z.

For any such potentials, a complete path has zero cost exactly when all its
reduced edge costs are zero. This follows because each is nonnegative and
their sum is the unchanged path cost.

## 3. A complete certificate for a fixed lexicographic tuple

Start with the trimmed graph H_0. At coordinate h:

- Find scalar potentials making coordinate h nonnegative on H_(h-1).
- Retain its zero-reduced-cost edges, then trim to complete paths; call the
  resulting graph H_h.

The tuple is positive on every complete path if and only if these potentials
exist for all d coordinates and H_d has no complete path. This is proved
inductively. H_h consists exactly of the paths whose first h coordinate
totals vanish. On that set the next coordinate of a positive lexicographic
tuple must be nonnegative. The scalar lemma supplies the next potentials.
Conversely, any complete path either pays at one coordinate or would survive
to H_d, which is forbidden.

This is a finite certificate with integer data. To synthesize unknown costs,
reachability can also be encoded finitely. At each level use forward flags
seeded at S and backward flags seeded at Z, closed along tight edges. Only
edges with a forward source and backward target remain active. Exact flag
sets witness completeness; larger flag sets can only impose extra
conditions, not certify a false path. The last forward flag at Z is false.
The prototype `evidence/util/path_potentials.py` implements these implications and
rechecks extracted potentials with actual graph reachability.

The distinction from uniform generator payment matters: a later coordinate
is tested only on whole paths whose earlier totals are zero. A positive
earlier payment can shield a later negative cycle. No entrywise lexicographic
maximum rule is assumed.

## 4. Arbitrary finite tuple length can also be decided

Suppose a scalar rank candidate is parameterized by an integer point in a
rational homogeneous cone C, and its graph costs are homogeneous linear
expressions in those parameters. The nonnegative transition and final
weights of a fixed deterministic word machine have exactly this form.

On a current trimmed graph H, impose the scalar potential inequalities.
Call an edge payable if some feasible candidate and potentials give it
strictly positive reduced cost. Integrality makes this equivalent to a
margin of at least one. There are finitely many edges. Sum one feasible
candidate/potential pair for every payable edge. Closure of C under addition
produces a single pair whose positive reduced edges are exactly all payable
edges. Nonpayable edges are zero in every feasible pair.

Retain the zero edges of this maximal payment and trim. If no complete path
remains, a scalar rank has finished this stage. Otherwise continue on the
remaining graph with a fresh scalar candidate, thereby adding a coordinate.
If no edge is payable while a complete path remains, no finite lexicographic
tuple from C can finish that graph.

Why this greedy choice is complete: every complete path retained by maximal
payment has zero cost for EVERY feasible weak scalar candidate on H. If one
such candidate paid a retained path, one of its reduced edges on the path
would be positive, and maximal payment would have removed that edge. Hence
the first coordinate of any successful tuple vanishes on the retained graph;
the remaining coordinates must solve that graph. This proves completeness
by induction. Each successful stage deletes at least one edge, so at most
the original number of edges is ever needed. A stalled graph refutes all
finite tuple lengths within this fixed cone, not only a chosen dimension.

The search need not make one query per edge. On the active graph all reduced
costs are nonnegative. The single inequality

    sum(reduced cost of every still-unpaid edge) >= 1

asks whether any further edge can be paid. Sum each returned witness until
this query is unsatisfiable. This has the same maximal-payment property and
uses at most one successful query per edge, plus one final unsatisfiable
query. A solver timeout is undecided and cannot justify the stalled verdict.

There is also a short exact dual certificate for maximal payment. Write the
edge costs as C_e theta with independent parameters theta>=0. Supply a
nonnegative rational vector z on the active edges such that its net flow at
every vertex other than S,Z is zero and

    sum_e z_e*C_e <= 0 componentwise.

For any weak candidate and its scalar potentials, its reduced costs r_e are
nonnegative and

    sum_e z_e*r_e = (sum_e z_e*C_e)*theta <= 0.

The potential terms cancel, including at S,Z because their potentials are
zero. Therefore every edge with z_e>0 is forced to have r_e=0 for every
weak candidate. A primal candidate with r_e>0 on a set P, together with such
a z positive on every active edge outside P and zero on P, proves exact
maximality. In particular, a z positive on the entire active graph proves a
stall without trusting any numerical infeasibility verdict.

These certificates use exact rational arithmetic. A numerical optimum or
an infeasibility report without the required exact warrant does not supply
a certificate. Scaling a successful coordinate clears its denominators.

`evidence/util/greedy_paths.py` tests a graph with two branches whose complete scalar
costs are a-k*b and b, with a,b>=0. No single scalar candidate is positive on
both families: b>0 loses to large k, while b=0 fails the second branch. The
procedure constructs two lexicographic coordinates. Adding a loop of cost
-a on the second branch makes the two families incompatible and correctly
returns no finite tuple. Thus the test exercises both a necessary reset and
an actual obstruction, rather than merely rechecking a scalar method.
