---
name: theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_history
title: "Actual-path search, disjoint ternary matching and the remaining unit charge"
desc: "Keeping complete paths makes finite zero-certificate search complete; disjoint original-source triples cancel, but their residual need not renew."
created: 2026-10-27T18:55:49Z
updated: 2026-10-27T18:55:49Z
---

# Actual-path search, disjoint ternary matching and the remaining unit charge

These supporting results for [[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_index|L5286]]
have author standing only. Search completeness is proved; success at every
state, a uniform credit estimate and a prescribed height rate remain open.
The [[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
replays both signs of every original source coefficient.

## A finite graph certificate

Let \(T_c(n)=n/2\) for even \(n\), and \((3n+c)/2\) for odd
\(n\), with \(c\in\{1,-1\}\). Fix \(x\ge2\), put
\(a=\lfloor x/2\rfloor\), \(b=\lfloor(3x+1)/2\rfloor\), and
assign each original source \(1\le n\le b\) its single charge

\[
\mu_x(n)=3\mathbf1_{a<n\le x}-1.
\]

The upper endpoint \(b\) is the same for both signs. Write \(e_H(n)\)
for the basis vector at the first actual value at least \(H\), or zero
if the orbit repeats inside \([1,H)\). It includes time-zero exits.
The complete integer source vector is \(d_{x,H}=\sum_{n\le b}\mu_x(n)e_H(n)\),
and its positive mass is \(3C(x,H)\).

Let \(G\) be any finite graph consisting of actual edges \(v\to T_c(v)\)
and containing every original source. Auxiliary vertices have charge zero;
revisiting a source never charges it again. A weak component is either cyclic,
with every vertex having a completed bounded future, or acyclic, with a unique
sink. In the latter case every vertex reaches that sink by recorded edges.
For each acyclic component \(D\), let \(s_D\) be its sink and \(q_D\)
the sum of its original charges. If \(J\) is the largest recorded vertex,
then, for every \(H>\max(J,b)\),

\[
d_{x,H}=\sum_{D\text{ acyclic}}q_D e_H(s_D),\qquad
C(x,H)\le\frac{P(G)}3,\qquad
P(G)=\sum_{D\text{ acyclic}}(q_D)_+.
\tag{1}
\]

This follows by substitution along the recorded paths. In a cyclic component
those paths and the completed cycle stay below \(H\), so its flags vanish.
For acyclic components, \(J\) bounds joining paths only; it says nothing
about the sink's unexamined future.

Add paths of the [decreasing normalizer](_coalescence.md), including both
meeting paths of switches or affine templates and each completed seed cycle.
Keep every edge. To continue, fairly extend the actual sink of every acyclic
component with nonzero charge. Following its first odd run and all following
halvings, then adding the normalizer's paths, is one such extension. If another
extension changes a component's sink before its turn, the newly current sink
must remain eligible for subsequent exploration. Zero-charge components may
wait and remain available for future mergers.

Every surviving active component acquires at least one actual forward edge.
Normalization cannot undo it even if the normalized endpoint returns to an
old label. In an acyclic graph, a relative coordinate satisfying
\(\beta(T_c v)=\beta(v)+1\) is maximal at its unique sink; this justifies
the clock-based implementation's sink selection. It does not justify choosing
among compressed endpoints when intermediate path vertices are missing.

Adding edges only merges components or completes a cycle. Hence \(P(G)\)
is a nonnegative nonincreasing integer. This is monotonicity, not a proof
that it vanishes.

## Completeness of the search

For each true unbounded forward component \(\Gamma\), define

\[
Q_\Gamma(x)=\sum_{\substack{1\le n\le b\\n\in\Gamma}}\mu_x(n).
\]

For a fair expanding actual-path graph \(G_k\),

\[
\lim_{k\to\infty}P(G_k)
=\sum_{\Gamma\text{ unbounded}}(Q_\Gamma(x))_+.
\tag{2}
\]

To prove this, track the finitely many groups containing original charged
vertices. They can merge only finitely many times and never split. After
their partition stabilizes, every surviving nonzero group's actual forward
prefix is extended without bound. A bounded true component must eventually
repeat a recorded vertex, and is then absorbed. Two nonzero groups in one
true unbounded component have forward paths meeting at finite times. Keeping
historical vertices means fair extension must eventually merge them, even
when they reach the meeting point at different exploration times. Thus at
most one nonzero group remains in each such component. Ignored groups have
charge zero and do not alter its total. This proves (2).

The integer monotone sequence reaches its limiting value after finitely many
decreases, with no known bound on when that happens. The same component limit
is obtained by complete first-exit grouping as \(H\to\infty\).
Consequently, if a fixed state has some finite zero certificate, this search
finds one. No assertion that every state has one is proved here.

By L5286 and the
[[theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual/_localization|fixed-state positive-charge argument]],
eventual \(P(G_k)=0\) at every \(x\) is equivalent to boundedness of
all ordinary positive orbits. It is not a strictly weaker keystone.
This rate-free criterion also does not give a ceiling \(H=R^3\).
In finite evidence, a round or size cap retains the explored prefix and
leaves its sink unresolved; it never substitutes for cycle detection.

## An expanding isolated family

Use exactly the decreasing dictionary in [_coalescence.md](_coalescence.md),
with certified seeds through 32, halving, decreasing complete odd steps,
the two-halving switch, smaller direct odd predecessors and its three affine
templates, in that order. For \(t\ge3\), take \(m=5\) if \(t\)
is even and \(m=13\) if it is odd. Put

\[
n_j=9^j8^{t-j}m-5,\qquad 0\le j\le t-2.
\]

Then \(n_0\equiv0\pmod9\) is a terminal root of this dictionary.
For \(j\le t-3\), its first turn has parity word OOE, and

\[
T^2(n_j)=\frac{9n_j+5}{4}=2n_{j+1},\qquad
T^3(n_j)=\frac{9n_j+5}{8}=n_{j+1}.
\tag{3}
\]

All endpoints under consideration retain at least two factors of 8 in
\(n_j+5\). Thus \(\nu_2(n_j+1)=2\), the complete odd step
does not decrease, and the first-turn peak is 2 modulo 4. The two-halving
switch fails. For \(j\ge1\), \(n_j\equiv4\pmod9\) and
\(n_j\equiv1\pmod3\); its first applicable template sends it to
\((8n_j-5)/9=n_{j-1}\). That template's path is exactly the preceding
OOE block. Iterated normalization retraces already retained paths to \(n_0\).
At \(n_0\), the inverse predecessor and all three template classes fail.

Starting with just \(\delta_{n_0}\), after \(j\le t-2\) turns
the graph has exactly \(3j\) edges, one positive unit, no cycle, and
sink \(n_j\). Successive sinks satisfy
\((n_{j+1}+5)/(n_j+5)=9/8\). The last endpoint restriction matters:
with only one remaining factor of 8, its own switch adds a new path.
The statement is \(t-2\) unchanged turns, not \(t-1\).

For fixed \(D=2^d3^e\) and fixed block length \(K\), choose \(j\)
with \(2j\ge e\) and \(t-j-K\) sufficiently large. Both block
endpoints are \(-5\pmod D\), and the second is larger. Therefore
no positive residue-weighted power \(c_{n\bmod D}n^s\), \(s>0\),
strictly contracts every such isolated block. This is a finite-prefix shadow
of the negative cycle \(-5,-7,-10\), not a positive divergent orbit.

It is also not a barrier to the whole signed method. At \(x=n_0\),
the complete initial graph gives the component containing \(n_0\) charge
zero at \(x=6651\), and charge \(-1\) at \(x=20475\), with sinks
7483 and 25915 respectively. Other components remain accounted for. The
following infinite family explains how the top positive source can be paid.

## Disjoint original-source triples

For either ternary sign, select odd \(n\in(a,x]\) with
\(n+c=2^k m\), \(k\ge2\), \(m\) odd, whose first-turn peak
\(Y=3^k m-c\) is 2 modulo 4. Put

\[
v=T_c(n)=\frac{3n+c}{2},\qquad u=Y/2,
\]

and require \(x<v\le b\) and \(x<u\le b\). The three distinct
original sources \(n,v,u\) have charges \(2,-1,-1\) and meet at
\(u\), through a peak \(Y\le2b\). Thus, for every \(H>2b\),

\[
2e_H(n)-e_H(v)-e_H(u)=0.
\tag{4}
\]

These triples are pairwise disjoint. Their positive sources lie at most
\(x\), and their negative sources lie above it. The map \(n\mapsto v\)
is injective; moreover \(2v\equiv c\pmod3\) while
\(2u\equiv-c\pmod3\), so the two partner lists are disjoint.
If two selected sources give the same \(u\), invert their pure odd runs
from the common peak \(2u\). The source with the shorter run is a later
odd iterate of the other. Already the latter's first odd iterate exceeds
\(x\), and the rest of its odd run increases, contradicting that both
sources are at most \(x\). Hence \(n\mapsto u\) is also injective.

Deleting all these disjoint zero vectors from the raw vector is therefore
a valid whole-vector operation, with every remaining coefficient retained.
It pays two positive units per selected source without reusing negatives.

Only \(k=2,3\) occur. For plus the classes and endpoints are
\(n\equiv11\pmod{16}\), \(u=(9n+5)/8\), and
\(n\equiv7\pmod{32}\), \(u=(27n+11)/16\). For minus they are
\(n\equiv5\pmod{16}\), \(u=(9n-5)/8\), and
\(n\equiv25\pmod{32}\), \(u=(27n-11)/16\).
The selection inequalities above define intervals of lengths
\(x/9+O(1)\) and \(2x/9+O(1)\). Thus there are

\[
\frac{x}{16\cdot9}+\frac{2x}{32\cdot9}+O(1)
=\frac{x}{72}+O(1)
\tag{5}
\]

such triples, for either sign. To exclude \(k\ge4\), use
\(n>(2x-c)/3\) and
\(u\ge(81n+65c)/32>(27x+19c)/16\). This exceeds
\(b\le(24x+8)/16\) for plus, and for minus when \(x\ge9\).
A positive minus source with \(k\ge4\) is at least 17, excluding
the remaining small \(x\).

At \(x=n_0\), the isolated expanding family (3) has \(k=2\) and
\(n_0<u=(9n_0+5)/8\le b\). Its top source is paid by (4), no
matter how many isolated turns expand. This is a joint cancellation result,
not a renewal estimate on the remaining vector.

The literal ternary coefficient matters. For the quinary control at \(x=14\),
the original sources \(9,23,29\) follow \(9\to23\to58\to29\)
but have weights \(4,-1,-1\). Their transported sum is
\(2e_H(29)\), not zero. Minus cycles are allowed throughout.

## Exact credit and the one-unit remainder

Adding one actual edge either keeps a component unchanged, merges components,
or completes a cycle. An acyclic merger of opposite charges \(p,-n\)
loses \(\min(p,n)\) positive units; a merger into a completed bounded
component or a completed cycle loses its entire surviving positive mass.
Over any batch, if \(M\) is the actual opposite-sign credit and \(A\)
the actual bounded-component credit, then

\[
P(G_{\rm before})-P(G_{\rm after})=A+M.
\tag{6}
\]

This is an identity, with no positive lower bound on the right side.
For the specified full-source algorithm, \(x=1023\) has positive mass 1
in rounds 1 through 4. Its positive sinks are 1883, 2119, 2683 and 3019.
Their original positive sources of weight 2 are 743, 927, 990, 991;
their original negative sources are 495, 1115, 1255, 1321, 1391, 1486, 1487.
The charge is \(8-7=1\). At round 4 the entire remaining vector is
\(\delta_{3019}\); it is absorbed in round 5, with retained height 95498.

At \(x=8191\), the entire vectors in rounds 7 through 10 are respectively

\[
\delta_{44059}-\delta_{141851},\quad
\delta_{49567}-\delta_{302960},\quad
\delta_{188203},\quad\delta_{22331}.
\]

The positive component contains exactly original sources 7527 with charge 2
and 11291 with charge \(-1\). All four rounds have positive mass 1 and
the same credit account, at height 13557212. Absorption occurs in round 11.
Thus a fixed positive fraction of mass is not always paid in the next one
or three rounds. Even a large decrease of frontier size need not earn credit.

Pure conservative common-future substitutions preserve the total charge of
a single positive unit in its true component. Adding witnessed zero
differences does not change it. A bounded-component certificate or another
argument excluding an unbounded component is needed. These particular units
are bounded, as their later certificates verify; this does not refute the
joint method with absorption.

**Open supplier.** Whenever an actual whole packet has \(P>0\), prove
an actual finite continuation with \(A+M\ge1\), or a complete weighted
upper estimate replacing this per-packet condition. A rate-free all-state
version would suffice by (2), and is equivalent to boundedness. The family
(4) is not automatically available after transport: its two unused original
negative sources cannot be invented anew. A class closed under the actual
residual must include these one-unit packets. A prescribed \(R^3\) ceiling
would require a further height estimate. None of those suppliers is proved.
