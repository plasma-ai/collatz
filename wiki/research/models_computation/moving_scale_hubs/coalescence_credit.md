---
name: research/models_computation/moving_scale_hubs/coalescence_credit
title: Complete coalescence credit and integer insertion
desc: Exact signed merger banks and integer-insertion energies retain all original sources; component order and least-source weights do not provide a local payment rule.
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:35:00Z
---

# Complete coalescence credit and integer insertion

Use the original-source quadratic quantities of
[[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_index|L8713]],
with \(\mu=12/5\), \(t=5/12\). The goal is the open uniform joint
birth estimate in
[[research/models_computation/moving_scale_hubs/pair_potential|the whole-target sketch]].
The exact bookkeeping below is author-recorded and supplies no uniform bound.

## First-coalescence bank

At each height retain the original source ranges \([1,A)\), \([A,2A)\).
Write \(b(L,N)=2LN+N^2\), \(D_j=\sum_f b(L_j(f),N_j(f))\).
Every component at the next height is a union of surviving components;
an absorbed component has no successor. Superadditivity of \(b\) gives
nonnegative merger gain \(G_j\) and absorption loss \(H_j\) with
\[
 D_j=D_{j-1}+G_j-H_j,\qquad
 (1-t)B_A=D_0+\sum_{j\ge1}t^j(G_j-H_j).             \tag{1}
\]
For a finite sum through \(J\), the right side has correction
\(-t^{J+1}D_J\). The entire later tail is at most
\(t^{J+1}(2ln+n^2)/(1-t)\), where \(l,n\) original sources survive.
This pays every later merged cross term; repeat visits add no sources.

The complete plus \(A=256\) panel has
\[
 \sum_{j\ge1}t^jG_j=\frac{678637685}{124416},\quad
 \sum_{j\ge1}t^jH_j=\frac{595507105}{746496},\quad
 G-H=\frac{3476319005}{746496}>0.
\]
The net sign is positive also at 512 and 1024, and negative at 2048.
Absorption therefore does not separately dominate merger cost at each scale.
The full sufficient inequality is
\[
 D_0+\sum_{j\ge1}t^j(G_j-H_j)
 \le(\mu-1)E_A+C A^{5/4}.                          \tag{2}
\]
Since \((1-t)\mu=\mu-1\), this is equivalent, after rescaling \(C\),
to \(B_A\le\mu E_A+O(A^{5/4})\). The explicit light and remote
prices of
[[theory/models_computation/moving_scale_hubs/L8714_finite_pair_consumer/_index|L8714]]
relate this sufficient bound to
[[theory/models_computation/moving_scale_hubs/L8715_finite_heavy_pair_bound/_index|the open heavy-component estimate]].
Identity (1) does not prove (2).

## Integer-by-integer component construction

Insert positive integers in increasing order into the functional graph.
Before inserting \(n\), its possible smaller neighbors are the forward
image \(a=n/2\), when \(n\) is even, and the odd inverse
\(b=(2n-c)/q\), when it is a positive odd integer below \(n\).
Self-loops and both directed edges of a two-cycle are included. Each active
component has exactly one outgoing edge and corresponds to a first-exit
fibre. Closed cyclic components are absorbed.

If insertion merges distinct active components of masses \(u,v\), its
change in squared active mass is \(2uv+2u+2v+1\). Annexation to one active
component of mass \(v\) costs \(2v+1\); a singleton costs one. Closing
or joining an absorbed component removes the active squares. Consequently
\[
 E_{2A}-E_A=G_A+W_A-L_A,
\]
where \(G\) counts merger cross terms, \(W\) annexation and new diagonals,
and \(L\) absorbed active energy. Complete plus panels give:

| \(A\) | \(E_A\) | \(E_{2A}\) | \(G_A\) | \(W_A\) | \(L_A\) |
|---|---|---|---|---|---|
| 256 | 2160 | 8185 | 2032 | 4275 | 282 |
| 512 | 8185 | 53320 | 24864 | 20562 | 291 |
| 1024 | 53320 | 240785 | 93014 | 95848 | 1397 |
| 2048 | 240785 | 1092832 | 475844 | 381232 | 5029 |

The ternary inverse address is larger than the even forward address, with
ratio tending to \(4/3\), whereas the quinary ratio tends to \(4/5\).
This literal separation does not order component masses: at plus insertion
\(n=62\), the component of 31 is \(\{31,47\}\), while the component
of 41 is \(\{27,41,54\}\). The larger address has larger mass.

## Least-source prices and all-atom tests

For \(w(m)=\lceil m^{1/4}\rceil\), give an active component \(C\)
the price \(w(\min C)|C|^2\). At a merger, writing
\(w=\min(w_1,w_2)\), its exact change is
\[
 w(2uv+2u+2v+1)-(w_1-w)u^2-(w_2-w)v^2.
\]
The negative terms are legitimate rank credits, but do not locally pay the
merger. At insertion 62 both weights are three: the credit is zero and the
weighted cross term is 36. In the four plus panels, weighted merger gains
are 6170,75664,281284,1436546, while rank credits are 43,741,1491,12329.
Fresh diagonals alone have order \(A^{5/4}\); the annexation and merger
cross terms cannot be discarded.

The all-atom ratio
\[
 U(A)=\max_C |C|\min(C)/A
\]
is tested over every exit component, not just a largest one. At plus cutoffs
256,512,1024,2048,4096 its exact values are
\(297/64,1161/256,3051/512,3267/512,28107/4096\).
A uniform bound remains open. Even combined with the qualitative divergence
of the least exiting start, it does not alone supply a subfloor exponent.

The [[research/models_computation/moving_scale_hubs/fractional_potential|fractional component-price repair]]
keeps complete charges and pays its nonlinear centered term quantitatively.
Its two uniform arithmetic suppliers remain open. The
[[research/models_computation/moving_scale_hubs/evidence/_index|credit-only checker]]
reconstructs the identities and witnesses on all three maps, using only
sources below 4096 and enclosing the whole unresolved quinary future.
