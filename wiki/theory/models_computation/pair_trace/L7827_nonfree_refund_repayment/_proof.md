---
name: theory/models_computation/pair_trace/L7827_nonfree_refund_repayment/_proof
desc: "Argument and exact scope for L7827."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7827_nonfree_refund_repayment/_proof

***

## The marked budget

Use the exact source polytope, first-hit clocks and record forest of L7826.
On a finite noncyclic chain \(r_0=n<\cdots<r_J=z\) set

\[
 A_{r_j}=\kappa_{r_{j-1}}^2W_{r_{j-1}}+E_j,\qquad
 P_0=1,\qquad P_j=P_{j-1}g_{r_j}^6\kappa_{r_{j-1}}^2.
\]

All other parents, with every actual marked original-source term, occur
in \(E_j\). In the LP model the payment row gives

\[
 \frac{W_{r_j}}{P_j}\ge\frac{W_{r_{j-1}}}{P_{j-1}}
       +\frac{g_{r_j}^6E_j+1-R_{r_j}}{P_j}.            \tag{1}
\]

The self-source one cancels the one in \(R\). A source \(y\) can enter
this increasing noncyclic chain through a sibling at most once: a second
such entry would repeat a chain value. Let \(H_y\) be its prior
physical maximum, counting its birth. For a sibling entry at \(r_j\),
\(H_y\ge2r_j\). Its cumulative discount \(q\) cannot change until
its next own record above \(H_y\).

If \(H_y<z\), let \(r_l\) be the first subsequent chain record above
\(H_y\). Then \(S(H_y)=r_l\). Moreover \(H_y\ne r_{l-1}\):
that equality would repeat an earlier noncyclic chain value. The original
source's marked term at \(H_y\), with precisely the same discount,
therefore enters through an other parent in \(E_l\). Clock composition
gives its normalized credit

\[
 \frac{g_{r_l}^6\kappa_{H_y}^2h_{H_y}(y)^2q}{P_l}
 =\frac{h_{r_j}(y)^2q/P_j}{\prod_{j<i<l}g_{r_i}^6}
 \ge\frac{h_{r_j}(y)^2q}{P_j}.                       \tag{2}
\]

Different original labels spend distinct marked terms, even if their
prior maxima or repayment endpoints agree. Thus all credits fit inside
the complete \(E_l\) without double counting.

## Repeated full-input slack

FULL adds \(-(1-g_{r_j}^6)H_{r_j}/P_j\) to the right side of (1).
This term can charge the same original source at several subsequent
nonrecord odd inputs. It must be grouped with its sibling charge before
any original-source tail bound is applied.

Until repayment the same source retains the same \(H_y\) and discount
\(q\). Put \(a_i=1-g_{r_i}^6\) and
\(d_i=h_{r_i}(y)^2q/P_i\). Along the shared actual suffix,

\[
 g_{r_i}^6d_i=d_{i-1},\qquad a_id_i=d_i-d_{i-1}.
\]

Consequently a sibling charge at \(r_j\), followed by all eligible
input charges before repayment, satisfies

\[
 d_j+\sum_{j<i<l}a_id_i=d_{l-1}.
\]

The last term equals the marked credit in (2) at \(r_l\). If the
source first joins through a nonrecord odd input, or was already present
above \(n\), it has input charges only; their sum is at most that same
credit, with an unspent initial margin. Omitting census terms only lowers
the debit. A repaid source subsequently reaches every later chain record
as an own record, so it cannot acquire a new sibling or nonrecord-input
liability there.

## Outstanding terms and the boundary

If a source has not been repaid at \(z\), its prior maximum satisfies
\(H_y\ge z\). Grouping its charges by the preceding telescoping
identity bounds its terminal contribution by

\[
 \frac{h_z(y)^2q}{z^2}\le\frac1{y^2}.
\]

This also covers incomplete census histories and input-only entries.
For pure-dyadic tails, first combine all uses of each original integer
(equivalently group the tails by odd part and exponent) and only then
apply the bound. Applying \(y^{-2}\) separately to repeated charges
would be invalid.

Summing (1), or its FULL counterpart, and paying all matched charges
proves

\[
 \frac{W_z}{z^2}\ge\frac{P_JW_n}{z^2}
                   -\sum_{\text{outstanding }y}\operatorname{charge}_y(z).
                                                               \tag{3}
\]

Outstanding labels need not satisfy \(y\ge z\); their earlier maxima
do. Thus L7822's free-source error \(1/(z-1)\) is not available here.
On a hypothetical infinite noncyclic chain each fixed source that ever
incurs a charge has one finite entry history and one finite prior maximum.
Eventually that maximum is passed. Each source's outstanding contribution
tends to zero and is dominated by \(y^{-2}\). Dominated convergence
removes the outstanding sum. L6000 on the same distinct chain gives
\(P_J/z^2\ge B^{-8}/n^2\), with its stated \(B\), leaving a positive
initial boundary. This is conditional on a hypothetical divergent source;
it does not establish such a source or refute an independent upper bound.

## Exact witnesses and scope

The FULL rational witness at \(Y=64,N=2048\) retains the source-27 chain
to 1619. It matches 327 original sources, groups repeated charges for
15130 labels, and retains 22742 finite outstanding labels and 17 exact
infinite dyadic tails grouped by odd part. The retained initial boundary
exceeds \(9/10000\), and the outstanding charge is below \(9/100000\).
Every repayment is checked inside its actual \(E_l\).

For 1053, the sibling charge at 395 and input charges at 593, 890 and
1079 equal its marked repayment through prior maximum 1580 at 1619
exactly. Source 82 similarly has sibling charge at 41, input charges at
62 and 71, and repayment at 107. Sources entering only through input
slack retain a strict unspent margin where present. The evidence checks
these distinctions with rational arithmetic, including complete tails.

Repeated input slack improves finite allocations, but does not supply
permanent drift after omitting these repayments. The remaining uniform
arithmetic estimate is L7830, not an additional accounting identity.
