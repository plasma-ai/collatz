---
name: theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_proof
desc: "Argument and exact scope for L7826."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_proof

***

## Actual sources and finite variables

Use \(T(n)=n/2\) for even \(n\), and \((3n+1)/2\) for odd \(n\).
The exact record forest of L7809 has edge
\(S(n)=z>n\), clock \(\kappa_n=3^o/2^m\), carry \(b\) and
identity \(2^mz=3^on+b\). Cemetery means a repeated value before
exiting \([1,n]\); it is decided by a finite integer computation.
Every edge keeps its complete parity congruence and all proper-prefix
inequalities. Record targets other than 2 are congruent to 2 modulo 3.

Fix \(N\ge3\) and active records
\(F_N=\{z:3\le z\le N,\ z\equiv2\pmod3\}\).
For each original \(y<z\) whose own record chain reaches an active
\(z\), use one variable \(q_{y,z}\). These are cumulative discounts,
with \(1\ge q_{y,z_1}\ge q_{y,z_2}\ge\cdots\ge0\) along that
source's active records. The birth at \(y\) has discount one, and
no further removal is made outside \(F_N\).
There are finitely many variables: a source reaching \(z\) as its own
record has \(y<z\le N\). Put

\[
 W_z=1+\sum_{\substack{y<z\\y\in\operatorname{rb}(z)}}h_z(y)^2q_{y,z},
 \qquad A_z=\sum_{S(n)=z}\kappa_n^2W_n.
\]

At an inactive target take \(W_z=1+A_z\). Here and below a source's
current discount is its last active-record variable, or one if none
exists. It is not a product of different unknown cumulative discounts.
The quantities \(A_z,W_z\) are affine in these variables.

## Complete physical suppliers

For \(z\in F_N\) put \(x=(2z-1)/3\) and \(g_z=(2z-1)/(2z)\).
Enumerate every first-hit path to \(z\) through its even predecessor
\(2z\), subject to the entire path lying in \([1,64z]\).
For each source retain its actual label, full path, affine clock and
carry, prior own records, and physical maximum. Add the self-source one.
If \(k\) is the least exponent with \(2^kz>64z\), add the exact
omitted pure-dyadic tail \((4/3)4^{-k}\). This defines \(R_z\).
Those omitted sources have no own record on their descending dyadic
prefix, regardless of their size relative to \(N\); their discount is one. The complete census may include nonfree sources,
such as \(1053\to1580\to790\to395\), with clock \(3/8\).
Its discount is the same variable carried at its earlier record 1580.

For the larger supplier enumerate first-hit paths to \(x\) in
\([1,64z]\) whose past maximum is at least \(z\). Their transported
nonrecord mass is

\[
 H_z=\frac94\sum_y h_x(y)^2q_x(y),
\]

including the analogous exact omitted dyadic birth tail. At a noncyclic
input these sources are disjoint from the charged record cohort, and
\((9/4)x^2f(x)\ge A_z+H_z\). The complete sibling paths are disjoint
from the paths entering through \(x\). Both suppliers are affine in
the same cumulative source variables.

The sufficient payment rows are

\[
 g_z^6A_z-(W_z-1)\le R_z \quad\text{(LP)},
 \qquad
 g_z^6A_z-(W_z-1)\le R_z+(1-g_z^6)H_z \quad\text{(FULL)}. \tag{1}
\]

They are rational linear inequalities. Taking every discount equal to
one is feasible, since then the left side is \(-(1-g_z^6)A_z\le0\).
Together with the source-order inequalities they form a nonempty compact
rational polytope. Every minimum of a rational linear objective is
attained at a rational feasible point.

The marked first-hit identity of L7818 turns (1) into
\(f(Tu)\ge g(u)^8f(u)\) at every noncyclic input. At inactive records
there is no removal; even inputs have no record demand. Thus freezing
outside the active set gives a global paid first-hit observable. It has
\(f(u)\ge u^{-2}\), so \(\Phi=f^{-1/4}\le\sqrt u\), and
\(\sum_y\Phi(y)y^{-2}\le\zeta(3/2)\). The original propagated
measure remains \(\mu_0(y)=y^{-2}\); discounts belong to the observable.

Increasing \(N\) does not change the feasible projection onto the old
variables. Restriction removes higher-record discounts, only increasing
old donor terms; old incoming record cohorts are unchanged. Conversely
an old allocation extends with no new removals. This proves equality of
fixed old-endpoint feasible projections, not monotonicity of any chosen
proportional discount. Indeed the proportional LP construction has
\(\lambda_{59}=0\) at \(N=128\) and \(\lambda_{59}>1/10\) at
\(N=8192\).

## Exact aggregation on noncyclic components

Assume the relevant active endpoints are noncyclic. Divide the column of
\(q_{y,r}\) in all payment rows by its actual \(h_r(y)^2\).
The result depends only on the last active own record \(r\), not \(y\).
Every prefix in its record basin has maximum \(r\). Until the next
active own record all such sources have the same forward suffix, and
\(h_u(y)=h_r(y)h_u(r)\). Census membership is decided by the maximum
of that common suffix and \(r\); the original bound \(y\le r\)
is automatic. A prior occurrence of the endpoint in an original prefix
would create a cycle upon concatenation, excluded by the hypothesis.
The separate pure-dyadic birth tails contain no discount columns.

Consequently, with \(U_r=W_r-1=\sum_yh_r(y)^2q_{y,r}\), the exact
projection is the factored payment system and

\[
 0\le U_z\le A_z,\qquad W_z=1+U_z.
\]

Conversely retain fraction \(U_z/A_z\) of every arriving source at
record \(z\) (zero if \(A_z=0\)). This expands any feasible stock
into cumulative source discounts; birth \(z\) remains one. Numerical
record order suffices for expansion, since all record parents are smaller.
The payment dependency order itself follows actual forward orbits and
need not be numerical order. Noncyclicity makes that finite dependency
graph acyclic. Causal maximal refund therefore constructs a feasible
stock without freezing any endogenous donor variable.

The ordinary 1,2 cycle stays inactive, with \(W_2=13/4\). An unknown
cyclic active component must keep its original source columns. Neither
this factorization nor the finite causal proof is asserted there. The
general polytope (1) does not require such an aggregation or a cycle oracle.

## Two original-source classes and finite cuts

Fix a feasible stock \(W\) and the original cohort \(y\le Y\).
Let \(O_z\) be outside-cohort mass and \(T_z=W_z-O_z\). In increasing
record order set

\[
 A_z^O=\sum_{S(n)=z}\kappa_n^2O_n,\qquad
 O_z=\mathbf1_{z>Y}+\min(A_z^O,W_z-1).                 \tag{2}
\]

This is feasible: \(W_z-1\le A_z\) ensures that the remaining target
mass does not exceed its own arrivals. Proportional retention separately
within the two original classes expands (2) into individual discounts.
For every other allocation with this same \(W\), its outside mass
satisfies the corresponding inequality with \(\le\). Induction gives
\(O'_z\le O_z\), so (2) simultaneously minimizes target mass at every
record. This does not optimize \(W\) itself for a smaller fixed cohort.

At a boundary record \(r\), multiply every ancestor stock by its full
squared record clock \(\tau_z\) to \(r\). Since
\(\tau_z=\kappa_z^2\tau_{S(z)}\), (2) becomes

\[
 \tau_zO_z=\tau_z\mathbf1_{z>Y}
     +\min\left(\tau_z(W_z-1),\sum_{S(n)=z}\tau_nO_n\right).
\]

At a visited vertex either stop and pay its retention capacity, or continue
to all record parents. Each visited vertex also pays its outside birth.
The stopping vertices form an antichain. Induction on this finite tree
proves that \(O_r\) is the minimum of these cut values. Every physical
interval still occurs in the constraints defining \(W\).

The exact expanded FULL witness gives
\(C(256,512)\le1782412453381074/10^{18}<1/256\), whereas the unaged
charge exceeds \(7/1000>1/256\). Sources are not declared bounded when
their paid charge vanishes: at \(Y=32,N=512\), sources 27 and 31
actually cross at \(395\to593\), although a feasible LP allocation
has zero charge for them. These are observable certificates only.

## Source-prefix weak dual

Write the normalized payment rows as \(k_z+\sum_i a_{zi}q_i\le0\)
and a linear objective as \(C_0+\sum_ic_iq_i\). For any prices
\(p_z\ge0\) set

\[
 a_i(p)=c_i+\sum_zp_za_{zi},\qquad K(p)=C_0+\sum_zp_zk_z.
\]

For one original source with \(1\ge q_1\ge\cdots\ge q_m\ge0\),
the vector \(q\) is a convex combination of prefix step vectors, with
weights \(1-q_1,q_1-q_2,\ldots,q_m\). Therefore

\[
 D(p)=K(p)+\sum_y\min_{0\le j\le m_y}\sum_{i=1}^j a_{y,i}(p)
 \le \min_q C(q).                                      \tag{3}
\]

This retains each original source order exactly and requires no rounded
order multipliers. On the source-27 spine to terminal \(Z\), one useful
explicit price on normalized rows is
\(p_{r_j}=(P_J/Z^2)r_j^2/P_j\), with zero price off the spine.
It is a tested weak dual, not a claim that one-spine prices always optimize.
The shared evidence reconstructs (3), all source constraints and physical
first crossings from retained rational discount inputs.
