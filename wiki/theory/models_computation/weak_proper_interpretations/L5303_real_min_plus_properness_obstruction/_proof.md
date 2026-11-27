---
name: theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/_proof
desc: "Positive-cycle properness, path-compatible min-plus bounds, and finite integer expansion."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/_proof

***

The premises consumed from
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof|L1201's support and arithmetic argument]]
are: the Boolean occupied-class permutation and the component finite-entry
rate of Section C; fixed-window smoothing in Section D; and the positive
integer family and finite support matching in Sections B and F. The scalar
comparison from Section E is not assumed after dualization: Sections 3--4
below prove the required directions for min-plus. These are author-recorded
conditional premises, not a citation of an unrefereed external theorem.

## 1. Proper finite min-plus automata have positive cycles

Trim the binary automaton to states reachable from a finite initial weight
and able to reach a finite final weight. If a directed cycle has total
weight <=0, fix an entrance and an exit path. Repeating the cycle gives
arbitrarily long actual binary words whose min-plus value is bounded above
by the weight of that path. This contradicts uniform properness.

Conversely, if every directed cycle in the finite trimmed graph has positive
weight, let delta>0 be the minimum weight/length ratio of its simple cycles.
Every path is a simple path plus cycles. Its weight is at least
delta*length-C, uniformly over endpoints, so the same bound holds for its
min-plus value. This is valid for arbitrary finite real weights, not just
integers. A graph with no cycles cannot read all binary words, so it is
irrelevant to a finite-valued interpretation on all canonical numerals.

One may make the positivity local. Subtract any 0<delta'<delta from each
edge; there are no negative cycles. Shortest-path potentials h from an
added zero-cost source satisfy

    w(i,j)+h(i)-h(j) >= delta'.

Replace u_i by u_i-h(i), c_j by c_j+h(j), and each edge by the displayed
weight. Every word value is unchanged. Hence assume henceforth that all
finite digit weights lie in [delta',M], with delta'>0.

## 2. The component rate statement in the min-plus semiring

For each nonkilling support SCC C, let a_C(w) and b_C(w) be the minimum
and maximum finite entries of its min-plus product. Both obey the elementary
product bounds

    a_C(xy) >= a_C(x)+a_C(y),
    b_C(xy) <= b_C(x)+b_C(y).

For the second bound, each finite endpoint pair has at least one compatible
intermediate state; choosing minimizing paths for that pair of blocks costs
at most b_C(x)+b_C(y). This is the stitching fact the direct negation of a
scalar max-plus comparison does not provide.

Replace every min-plus edge w by the max-plus edge M-w. For any word v,
the finite entries of its max-plus product are exactly

    M*|v| - (the corresponding min-plus entries).

Thus L1201's common minimum/maximum entry-rate lemma supplies a number
gamma_C in [delta',M] such that all finite min-plus entries on a sufficiently
long uniform word are between (gamma_C-epsilon)|v| and
(gamma_C+epsilon)|v|, outside a small exceptional set. It also gives
E[b_C(word_H)]/H -> gamma_C along suitable H.

The rate lemma extends from integer to real edge weights without any
weakness assumption: approximate the finitely many real weights on their
fixed supports by rational weights within eta. Every product entry and its
per-letter rate changes by at most eta per letter. Scale the rational
weights to integers, apply the lemma there, and let eta decrease. This
approximation is used only for component rates, never to assert weak
orientation for a rounded interpretation.

## 3. Exit minimum and the starting upper bound

Use the global minimal support idempotent E and its marker e. At an
occurrence of e let I be the occupied upper set of reflexive row classes.
For fixed final suffix z define

    beta_z(I) = min { gamma_C(j) : j in I and beta_j can read z to a final state }.

Here beta_j is the Boolean row, while beta_z(I) is a numerical rate.
The set minimized over is nonempty because the canonical scalar is finite.
Every included component is nonkilling, by support transport. Consequently
beta_z(I)>=delta'>0.

Consider a starting word of the type supplied in L1201's matched family:
apart from a negligible initial portion and bounded ends, it has nearly
uniform short windows on a fixed fine partition into macroscopic intervals.
Choose an occurrence of e in its first epsilon fraction. A final occupied
class attaining beta_z(I_final) is the permutation-transport of an occupied
class at this early marker, in the same SCC C. Reach that early class at
cost at most O(M epsilon N)+O(1), stay in C, and exit through the final e
and z.

The required internal path exists for every intervening word by the local
support group. For the final jump outside C, an internal path reaching the
final class determines a pre-e state a in C with a E q_j. Transitivity of E
gives beta_j subset E_a, so the same final occurrence of e can be rerouted
to the desired exiting state. No extra occurrence of e is inserted.

For any internal interval, split it into blocks of length H in each offset.
The subadditivity bound for b_C permits minimizing paths to be stitched
through any endpoint pair that actually survives. Average the H offset
bounds. Near-uniform H-window frequencies and
E[b_C(word_H)]/H <= gamma_C+epsilon yield an upper bound
(gamma_C+O(epsilon))*length+O(MH). Add the finitely many intervals and
the short entrance and exit. Thus

    V_min(x0) <= (beta_z(I_final)+C_A epsilon)*length(x0)+C_epsilon.

This is a starting UPPER bound for the min-plus value, as required.

## 4. The ending lower bound applies to every path

The ending word in the same arithmetic family has two long pieces close
to uniform, covering all but boundedly many digits. Partition each piece
into a fixed number of subintervals of length at most epsilon N. Require
each subinterval to contain e and to satisfy the component lower entry
bound for every nonkilling SCC. There are only finitely many intervals and
components, so the union bound applies with an arbitrarily small total
failure probability. No independence between the two pieces is needed.

Take any accepting path. It changes support SCC at most D-1 times.
Discard subintervals containing a change; their total length is O(D epsilon N).
A remaining interval lies inside one SCC and contains e. It cannot be in
a killable component. At its marker the path factors through an occupied
class in that component, transported to a final class able to read z.
Therefore its rate gamma_C is at least beta_z(I_final).

Every path segment through this subinterval has weight at least its
minimum finite min-plus entry, hence at least
(beta_z(I_final)-epsilon)*length. Finite digit weights are positive, so
discarded intervals cannot contribute a negative unbounded term. Boundary
weights contribute a fixed constant. Summing proves, for EVERY accepting
path and thus for their minimum,

    V_min(x1) >= (beta_z(I_final)-C_B epsilon)*length(x1)-C_0.

This avoids the unjustified union over O(N^2) arbitrary random subwords:
only a fixed partition is tested, and the few SCC changes lose short pieces.

## 5. Matching and contradiction

In the deterministic support automaton minimize beta_z over the reachable
terminal support states immediately before the fixed common suffix, exactly
as L1201 Section F minimizes its exit maximum. The aligning-word and
positive-density free-bit argument depends only on supports. It therefore
gives an initial configuration attaining this minimum beta>0, while the
ending recurrent configuration has rate at least beta.

The same actual positive-integer family gives

    length(x1)-length(x0) >= k/256,
    length(x0), length(x1) <= 50k+C_epsilon.

The starting upper bound and ending lower bound hold on good sets whose
complement probabilities can be chosen smaller than the fixed positive
start-configuration probability. Choose their common member. Weakness of
the interpretation along the literal finite numeral derivation gives
V_min(x1)<=V_min(x0), whereas the two bounds imply

    beta*k/256 <= 50(C_A+C_B)*epsilon*k+C'_epsilon.

Choose epsilon sufficiently small, then k large: contradiction.

Subject to the named L1201 premises and the direction-sensitive transport
above, no finite min-plus interpretation with arbitrary real finite weights
can be both weak on all eleven rules and uniformly proper on binary
canonical numerals. This excludes a certificate class; it proves no orbit
divergent and no Collatz boundedness statement. Bounded cycles in 3x-1 and
5x+1 remain compatible with the consumer. The arithmetic family used in
the contradiction must not be replaced by a single long growing prefix.
