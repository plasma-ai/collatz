---
name: research/spine_potential/reachable_pair_potential/birth_boundary
desc: "Signed original birth coefficients have a uniform absolute tail; their fixed-source limit remains open."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/spine_potential/reachable_pair_potential/birth_boundary

***


## The fixed-source limit is the remaining obligation

The unchanged original measure is \(\mu_0(y)=y^{-2}\).
[[theory/models_computation/pair_trace/L7828_paid_escape_characterization/_index|L7828 reduces no divergence to the zero limit of the complete paid escape]]
\(D_N=E_N+\sum_{y>N}y^{-2}\).
[[theory/models_computation/pair_trace/L7829_causal_escape_optimality/_index|L7829 constructs the canonical optimum on noncyclic active components]]
with exact original-source columns, full congruences, physical cap \(64z\),
and separate pure-dyadic birth tails. These results and the deductions
below have author standing only. Independent review of the adjoint and
aggregation is not supplied by the finite checks.

The boundary has two explicit reductions. First,
[[theory/models_computation/pair_trace/L7836_positive_birth_price_tail/_index|L7836 proves the uniform positive endpoint-birth tail]]
and reduces decay to fixed-price vanishing as a sufficient input. Second,
[[theory/models_computation/pair_trace/L7838_signed_original_birth_boundary/_index|L7838 expands the dual into signed original births]]:

\[
D_N=\sum_{y\ge1}B_y^{(N)},\qquad B_y^{(N)}=d_y^\circ-\Delta_y,
\qquad \left|D_N-\sum_{y\le R}B_y^{(N)}\right|\le\frac{69}{64R}.
\]

Here \(0\le d_y^\circ\le y^{-2}\), and \(\Delta_y\) is the
exact birth-only dyadic debit. This proves uniform absolute tightness
in the **original source label**. It does not prove that the finitely
many coefficients at fixed labels vanish as the physical boundary grows.
A sufficient unresolved input is \(B_y^{(N)}\to0\) for every
fixed source on cycle-free components; another is
\(d_y^\circ\to0\). Neither is established. The original L7830
limit remains the target-equivalent obligation, not a weaker keystone.
Cyclic components retain their original columns and vanish in the unaged
escape by summable domination; no nontrivial cycle is excluded.

## The two tempting cancellations fail

[[theory/models_computation/pair_trace/L7837_quarter_descent_reduced_cost/_index|L7837 gives the exact quarter-descent continuation identity]].
A full even debit cancels a price, but leaves the reduced cost at the
zero-stock point and nonnegative physical-guard corrections. The FULL
\(N=512\) optimum has \(p_{188}=d_{47}/16>0\) and
\(p_{380}=d_{95}/16>0\), although \(p_{47}=p_{95}=0\).
Thus complementarity does not make an arbitrary return an absorbing event.
The identity's one-positive-reduced-cost property suggests following
that actual original history; it supplies no bound on successive such
histories or their accumulated contribution.

A second proposed cancellation would make every original birth coefficient
nonnegative. At \(N=512\) that happens to hold, including the entire
infinite dyadic tail. It does not hold in general.
[[theory/models_computation/pair_trace/L7839_negative_complementary_birth/_index|L7839 gives an actual negative complementary coefficient at original source 37748480]],
using only local complete supplier censuses. Its positive stock forces
zero reduced cost, while its obligatory birth still pays two dyadic
tail charges at the smaller positive-price odd block. The exact
coefficient is negative. Replacing a birth column by an inherited-stock
column would erase precisely these charges.

A weaker sparse-selector counterexample is also retained in the checker.
Set \(v=147455\), \(r=256v\), \(N=r\), and select only \(r\)
and the odd block \(t_j=3^{j+2}2^{14-j}-1\), \(0\le j\le13\).
Set \(p_{t_{13}}=t_{13}^{-2}\) and propagate
\(p_{t_j}=(9/4)a_{t_{j+1}}p_{t_{j+1}}\); determine \(p_r\)
from its raw physical column. The selected orbit reaches the ordinary
cycle in 83 steps. At \(y=2^{15}v=4831805440>64N\), the normalized
tail debit is

\[
r^2p_r+v^2p_v+\frac94v^2(1-a_{t_1})p_{t_1}>1.98,
\]

so \(B_y<-0.98/y^2\). This selector has no asserted primal
complementarity. It refutes the weaker generic-selector positivity rule;
L7839 removes that qualification. A birth-only stock test at the six
lifts \(256\cdot5,256\cdot8,256\cdot11,256\cdot41,
256\cdot47,256\cdot71\) succeeds for bases 8,11,47,71 and is
inconclusive for 5,41. A nonpositive lower bound is not zero actual stock.

## Aggregate floor, not an individual paid-atom floor

For a hypothetical divergent original source \(y\), birth and Bellman,
together with L6000, give \(f_q(x)\ge B^{-8}/y^2\) at its future
endpoints, uniformly over feasible paid allocations. This is a lower
bound on the **whole observable**. It does not bound the single summand
\(h_x(y)^2q_y(x)/x^2\) from below. The exact retained
\(Y=32,N=512\) certificate has
\(q_{27,395}=q_{31,395}=0\) although both sources cross at
\(395\to593\). Other labels can carry the aggregate floor.
No divergent example is exhibited, and a per-label floor for a
hypothetical divergent source is not established.

At \(N=512\), the dual birth coefficients retain that distinction:
\(B_{27}>0\), \(B_{31}=B_{82}=0\), and \(B_{1053}>0\).
The original 27/82 merger is not a replacement of either label.
[[theory/models_computation/pair_trace/L7827_nonfree_refund_repayment/_index|L7827 groups each nonfree liability by original source and prior maximum]]:
1053's donation at 395 and repeated input charges at 593,890,1079 repay
through its previous maximum 1580 at 1619. Nominal donor debits cannot be
counted as permanent drift.

## Next arithmetic question and controls

A possible repair is to group the signed original birth coefficients
using their actual prefix and prior-maximum repayment relation, and
prove an upper bound for the finitely many low original labels. The
first required tests are the 188/47 reduced-cost transmission and the
37748480 negative-birth fixture: the grouping must keep the missing
reduced cost and both tail charges, not assume either is nonnegative
separately. No such grouped upper estimate is yet supplied. Enlarging
an interval optimization alone cannot supply this fixed-source limit.
The noncyclic adjoint argument needs independent scrutiny before greater
reliance on this repair.

Positive carry is used in the resource and tail bounds. The 3x-1 source
boundary is \(16/27\), and its \(5\to7\to10\to5\) cycle
has clock \(9/8\) and negative own slack \(1-(15/14)^6\).
The 5x+1 boundary is \(16/75\), its odd-parent square is \(25/4\)
and diagonal \(3/2\); \(1\to3\to8\to4\to2\to1\)
has clock \(25/32\). No five-map divergence is inferred.
The growing affine ray keeps a positive fixed-source boundary despite
strict loss: tightness in a source label is not vanishing at that label.

Complete integrality checks retain 19 and 56 as distinct sources at 11,
with clocks \(9/16,3/16\), real overlap \(3/16\) and joint
ternary factor \(1/9\), hence overlap \(1/48\). The
\(386\to395\) singleton keeps its 27-step word, 17 odd inputs,
carry 3167899642 and phase \(386\pmod{2^{27}}\). No density,
real interval average or disjoint replacement supplies these terms.
