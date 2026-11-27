---
name: theory/models_computation/recursive_capture/L5850_single_run_query_limits/_proof
desc: "Exact argument and scope for L5850."
tags: []
sources: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5850_single_run_query_limits/_proof

***

Write y=P^s(x) and y+1=3^t q with 3 not dividing q. The largest
legal V run has length t and the least endpoint among its prefixes,
m+1=2^t q. Thus (m+1)^2=4^t q^2>=3^t q=y+1. Payment m<n requires
y+1<(n+1)^2. P strictly increases positive y, giving a finite complete
enumeration of s and its maximal V tail. This is a bound for this
one inverse-head shape only.

The undirected S component of 13 in the induced vertex set [0,196] is

    13,15,20,23,27,35,36,41,45,48,51,53,54,60,62,64,68,72,73,77,
    80,82,85,87,94,96,97,110,116,121,128,129,131,142,146,166,172,
    182,194.

Every listed vertex is reachable from 13 in that interval, and the list
is closed under every S,P,U,V edge that remains there. These finite
conditions are checked directly by the evidence against the retained
vertex witness. The component has 39 vertices and none is below 13.
Any capture S^i(13)=S^j(m), m<13, gives an undirected path from 13
to m; therefore its combined forward paths must exceed196.

There is no smaller single-run inverse endpoint at 3, while V(5)=3
and S(3)=5. Resetting the current state to its inverse minimum loses
the actual forward progress and retraces3->5->3. Keeping original 3
fixed instead follows3,5,8,6,1 and captures at 1. This repairs that
example without supplying a universal outer rank.
