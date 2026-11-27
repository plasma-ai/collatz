---
name: theory/g2_divergence/L11815_minimum_peak_join_selection/_proof
title: "Proof of conditional complete minimum-peak joining"
desc: "Finite integer sublevels make the queue fair; literal edge labels preserve one actual common future and closed lower sublevels prove exact finite minima."
tags: []
sources: []
created: "2026-10-29T13:11:24Z"
updated: 2026-10-29T13:17:59Z
---

# Proof of conditional complete minimum-peak joining

***

Use T(x)=(3x+1)/2 for odd x and T(x)=x/2 for even x, with d(x)=v2(x+1) and D(x)=sup_{j>=0}(3d(T^j(x))-2j).

For a fixed actual target r=x_t, put a vertex at each positive integer in
its inverse graph. The only reverse edges are

    y -> 2y;    y -> (2y-1)/3 when the latter is a positive integer.

The price of a finite reverse path is its largest integer. Starting at r,
use a priority queue ordered by that price; retain the least known price
at each integer and settle a vertex once. Stop upon reaching a vertex
0<m<n. A nonpaid multiple of three may be pruned, because all its ancestors are larger repeated doublings.

This has no fixed word-length, odd-count, run-count, or peak budget. If a
paid path exists with peak P, only the finitely many integers <=P can have
priority at most P. The queue cannot postpone its prefixes forever, so it
returns a paid path after finitely many operations. Standard path relaxation,
or induction on the vertices of any competing path, shows that its returned
peak is the minimum possible. This is conditional completeness, not a proof
that the bank is nonempty. When the bank is empty, the queue may run forever.

For each result the program replays the literal output orbit, retains every
native inverse congruence, the full source affine identity, both positive
ordinary originals, the strict ratio m/n, and the actual joining clocks.
At every inverse step it also transports alpha*n+beta and checks the exact
integer numerator modulo the common denominator. No choice of a new source
is made. The reported join certifies the whole actual tail.

The exact retained checks reconstruct these results without using the expected roots as search inputs:

| n | t | m | output length | output odds | extra odds | minimum output peak | settled vertices |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 10459 | 0 | 8263 | 6 | 4 | 4 | 27890 | 7 |
| 247131 | 4 | 180391 | 40 | 26 | 23 | 18745370 | 201 |
| 263259 | 8 | 246527 | 19 | 13 | 7 | 6318242 | 170 |

The program separately exhausts the inverse graph below each reported peak.
At exhaustion it verifies that the retained finite set contains the target,
has no paid vertex, and is closed under every inverse edge staying below
the ceiling, apart from the proved harmless multiple-of-three subtrees.
This finite closed-set certificate proves the lower bound on the peak;
it is not an inference from a timeout. Execution safeguards raise an error.

## Selection across actual positions

The same search can choose the actual meeting position rather than receive
it in advance. Start at n and allow both T(y) and the two inverse edges.
Each reached integer y carries an exact label (L,t) meaning

    T^L(y)=T^t(n).

An inverse step increments L. A forward step decreases L when L>0; when
L=0 it increments t instead. These rules prove the label by induction.
All source and output prefix values in the label lie on the accumulated
path and are bounded by its peak. Thus this is a search inside the grand
orbit of the one unchanged n, with an actual common-future certificate at
every vertex. Conversely every finite actual join gives a finite path in
this graph. The minimum-peak queue is therefore complete conditional on
the existence of a smaller grand-orbit member, with no convergence oracle
for the smaller originals and no predetermined actual-return horizon.

Even if it never pays, it eventually reaches every fixed actual x_t:
the finite path n,...,x_t has a finite peak, and only finitely many positive
integers lie below that peak. Fair visitation of every actual H2 checkpoint
does not itself give a smaller vertex.

The whole-source checks give:

| n | actual meeting t | m | output length | minimum joint source/output peak |
|---:|---:|---:|---:|---:|
| 27 | 59 | 23 | 0 | 4616 |
| 10459 | 0 | 8263 | 6 | 27890 |
| 247131 | 10 | 175937 | 0 | 938330 |
| 263259 | 26 | 168868 | 0 | 2401676 |
| 77671 | 105 | 59173 | 0 | 785412368 |

The zero-length outputs are actual forward descents. In particular the
minimum-peak policy may prefer a later descent to a much more expensive
earlier mixed join. It does not minimize meeting time. Each lower-peak
component is freshly exhausted and checked closed under all three legal
edges. The 77671 case settles 46896 vertices; none of these computations
requires a large forward census. All displayed sources are finite controls,
not a realization of the hypothetical divergent minimum.

## Greedy and native controls

Choosing the odd inverse whenever legal succeeds at 10459 but fails at
the other two fixed-target fixtures. Even after forcing the other first
predecessor of the actual source, it reaches the nonpaid multiples of
three 2468523 and 592335, respectively. The second repaired path is
749675,1499350,2998700,1999133,1332755,888503,592335.
The successful word instead doubles at 888503 before further odd inverses.
This refutes the two specified greedy rules, not all deterministic policies.

The native guard is 2y=c mod q, with odd inverse (2y-c)/q. The exact
checks retain it for signed three and positive five. Complete orbits of
all smaller sources exclude smaller joins for signed-three sources 5 and 17
and positive-five source 5. The latter feeds the cycle beginning at 13;
5 is not itself periodic. Finite peak exhaustion is kept distinct from
these all-length nonpayment certificates.

No proof that the queue must pay on a least divergent H2 original is supplied.
Every finite actual source point is visited eventually if the search keeps
running, but visitation alone does not create a smaller component member.
