---
name: theory/models_computation/pair_trace/L7822_causal_donor_repayment/_proof
desc: "Proof of L7822 with complete source, interval and standing qualifications."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:49:18Z
---

# theory/models_computation/pair_trace/L7822_causal_donor_repayment/_proof

***

## Reflected source budget

Let \(A_{r_j}=\kappa_{r_{j-1}}^2W_{r_{j-1}}+E_j\), with every other
record parent's marked mass included in \(E_j\). Set \(P_0=1\) and
\(P_j=P_{j-1}g_{r_j}^6\kappa_{r_{j-1}}^2\). The recurrence gives exactly

\[
\frac{W_{r_j}}{P_j}
 =\max\left\{\frac1{P_j},
    \frac{W_{r_{j-1}}}{P_{j-1}}
      +\frac{g_{r_j}^6E_j+1-R_{r_j}}{P_j}\right\}.      \tag{1}
\]

The reflection can only increase mass. The chain is an actual distinct
noncyclic prefix, not a succession of unrelated record witnesses.

## Original-source repayment

The donor sets \(D_{r_j}\) are disjoint along this chain. After a first
hit of an earlier chain record, every later chain record is entered
through its odd predecessor, not the sibling. Hitting a later chain
record first and then an earlier one would make the earlier one cyclic.
Neither order permits a second sibling donation by the same source.

For a donor \(y<z\) at \(r_j\), let \(r_l\) be the first subsequent
chain record above \(y\). Before that last step, the concatenated actual
path from \(y\) stays at most \(y\). Therefore \(S(y)=r_l\).
It is an other record parent: equality with \(r_{l-1}\) would make an
earlier chain record cyclic. Its self-source birth, of mass one in
\(W_y\), contributes \(\kappa_y^2\) to \(E_l\). Multiplying the complete
clocks along the same path gives

\[
\frac{g_{r_l}^6\kappa_y^2}{P_l}
 =\frac{h_{r_j}(y)^2/P_j}
        {\prod_{i=j+1}^{l-1}g_{r_i}^6}
 \ge\frac{h_{r_j}(y)^2}{P_j}.                         \tag{2}
\]

Different donors use different original birth terms. Even when several
repay at the same endpoint, the corresponding contributions are distinct
terms of its actual \(E_l\); none is counted twice.

Unrepaid donors have \(y\ge z\). Their propagated charge at the terminal
endpoint is
\((P_J/P_j)h_{r_j}(y)^2/z^2\le y^{-2}\): the additional carry factors
are at most one and the concatenated clock is at most \(z/y\).
All sums converge by this positive-source bound. Telescoping \(1\), using
\(2\) and retaining only unmatched charges, proves

\[
\frac{W_z}{z^2}\ge\frac{P_JW_n}{z^2}
                   -\sum_{y\ge z}y^{-2}.             \tag{3}
\]

The sharper form sums only donors actually outstanding on this chain.
L6000 gives \(L(n)/n\le B\) on the same distinct prefix.
The full squared clock contributes at least \(B^{-2}\), and the
record-final sixth carry product at least \(B^{-6}\). Hence
\(P_J/z^2\ge B^{-8}/n^2\); also
\(\sum_{y\ge z}y^{-2}\le1/(z-1)\). This proves the claim.

## Scope and a first test

On a hypothetical divergent fixed source, \(3\) has a positive lower
limit. It does not assert that such a source exists. It shows why free
donations cannot be counted as permanent net loss while omitting their
later side arrivals. Changing-source deep resets do not settle this
boundary, and the theorem does not prohibit a different nonlocal
construction.

The exact first test uses the free supplier with cutoff \(Y=64z\),
including its infinite pure-dyadic tail, on all fifteen record transitions
from 27 to 4616. It matches 142 original donors to later side-parent
births and retains 126 finite outstanding donors plus exact dyadic tails.
Every repayment is checked inside the complete \(E_l\). The resulting
normalized lower bound is greater than \(9/10000\), and the actual
normalized mass is greater than that bound. All comparisons are rational.

An actual additional, nonfree sibling source is
\(1053\to1580\to790\to395\), with clock \(3/8\) and past record
1580. Its discount for this finite supplier is

\[
q=\frac{9904631805343750107214141757}
        {28189422131324840312832000000}.
\]

It supplies \((9/64)q\) at 395, while \(S(1580)=1619\) joins the later
record chain. This is a first test of an interval state with two
endpoints. A global construction adding such terms must solve their
coupled discounts: changing the later payment can change this donor's
own \(q\). [[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_index|L7826 gives a separate finite coupled construction]]; it does not extend the free-donor error bound of this claim.
