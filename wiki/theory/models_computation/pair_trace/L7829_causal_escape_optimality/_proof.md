---
name: theory/models_computation/pair_trace/L7829_causal_escape_optimality/_proof
desc: "Argument and exact scope for L7829."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7829_causal_escape_optimality/_proof

***

## Scope and primal construction

Use L7826's exact complete physical census, source-column factorization,
full record forest and stocks \(U_z=W_z-1\). Assume all active endpoints
in the finite interval are noncyclic; the ordinary 1,2 cycle is inactive.
Write the aggregate payment rows as

\[
 G_z(U)=k_z-U_z+\sum_{r\ne z}b_{z,r}U_r\le0.
\]

A nonzero dependence from \(r\) to \(z\) follows an actual forward
orbit from \(r\) to \(z\). This relation has no cycle on the finite
active set. In its causal order define

\[
 U_z=\max\left(0,k_z+\sum_{r\ne z}b_{z,r}U_r\right).  \tag{1}
\]

In the source expansion this is maximal paid removal with the suppliers
already determined. Their nonnegativity and \(g_z^6\le1\) imply
\(U_z\le A_z\). Thus L7826 expands (1) into a feasible allocation.
This causal order may have many reversals of numerical record size.

Let \(c_r=r^{-2}\) if \(S(r)>N\), and zero otherwise. The complete
outgoing charge is \(K_N=c_0+\sum_rc_rU_r\), where \(c_0\) is the
sum of the boundary birth terms. For any \(0\le\alpha_r\le1\)
define in reverse causal order

\[
 e_r=c_r+\sum_{z\ne r}b_{z,r}p_z,\qquad p_r=\alpha_re_r. \tag{2}
\]

The key claim is \(e_r\ge0\) for every selector. This does not hold
for an arbitrary signed acyclic matrix. The physical column proof below
uses the actual first-record segments and complete census membership.

## The column of one inherited stock

Put \(a_u=g_u^6\). Follow the actual orbit of a unit inherited stock
at active record \(r\), stopping at its next own record
\(s=S(r)\) if \(s\le N\). If \(S(r)>N\), there is no later active
own record for this stock: keep all future first hits of active endpoints.
A finite set of noncyclic active endpoints has only finitely many such
hits, without an assumed bound on the total orbit length.

Besides the own coefficient \(-1\), its column has:

- Positive coefficient \(a_sh_s(r)^2\) at \(s\), if \(s\le N\).
- Negative coefficient \(-h_u(r)^2\) at a nonrecord active \(u\)
  entered through its even sibling, when the whole physical prefix
  maximum is at most \(64u\).
- In FULL, negative coefficient \(-(1-a_u)h_u(r)^2\) at a nonrecord
  active \(u\) entered through its odd predecessor, with the same
  physical guard. LP omits this last debit.

The last two cases occur before the next active own record, or anywhere
later when that record lies outside \(N\). Pure-dyadic birth tails
are constants, with no inherited-stock column. They must not be counted
as additional inherited unit mass outside the physical census.

Write \(\delta_r(u)\) for the debit before its squared clock.
Then \(0\le\delta_r(u)\le1\), and an odd entry has
\(\delta_r(u)\le1-a_u\). Most importantly, deleting an earlier
prefix only reduces the past maximum. For a common suffix,

\[
 \delta_{\text{earlier history}}(u)
 \le\delta_{\text{later history}}(u).                 \tag{3}
\]

This monotonicity uses the complete census inside the physical interval.
An arbitrary sampled donor list or a frozen external discount field
need not have it. Full affine clocks compose along the same integer
suffix. The evidence separately reconstructs these columns from raw
forward paths, checking \(2^mu=3^or+b\) at every step, and compares
them with the inverse-census columns.

## Positivity of the adjoint

Induct backwards in the finite actual reachability order. Every strict
future active point already satisfies \(0\le p_v\le e_v\).

First suppose \(s=S(r)\le N\). The physical column gives

\[
 e_r=a_sh_s(r)^2p_s
     -\sum_{u\text{ strictly between }r\text{ and }s}
                      \delta_r(u)h_u(r)^2p_u.         \tag{4}
\]

For a strict future active \(v\) before \(s\), follow its own
increasing record chain until \(s\). Let \(F_v\) be the remaining
terminal payoff \(a_sh_s(v)^2p_s\) minus the debits strictly after
\(v\) and before \(s\), retaining \(r\)'s earlier-history census.
We claim \(F_v\ge p_v\). If \(S(v)=s\), (3) gives
\(F_v\ge e_v\ge p_v\). Otherwise let \(t=S(v)<s\). The remaining
payoff beyond \(t\) is at least \(p_t\) by backwards induction on
this increasing record chain. Entry at \(t\) is odd, so its debit is
at most \((1-a_t)p_t\). Earlier-history debits before \(t\) are no
larger than the local ones in \(e_v\). Hence

\[
 F_v\ge h_t(v)^2[p_t-(1-a_t)p_t]
          -(\text{local debits before }t)=e_v\ge p_v.
\]

If \(v\) is the first active point strictly between \(r\) and \(s\),
its entry debit is at most \(p_v\). Factor the clock there in (4):
\(e_r\ge h_v(r)^2(F_v-p_v)\ge0\). If there is no such point,
(4) is a nonnegative terminal payoff directly.

Now suppose \(S(r)>N\). All future active hits are nonrecords relative
to the inherited stock at \(r\). For a future active \(v\), let
\(J_v\) be the debits strictly after \(v\), retaining that same
earlier history. The resource bound is

\[
 p_v+J_v\le v^{-2}.                                  \tag{5}
\]

To prove it, follow \(v\)'s own record chain inside \(N\). At an
exiting last record \(w\), its column equation is
\(e_w=w^{-2}-(\text{its local future debits})\).
Equation (3) and \(p_w\le e_w\) give (5) there. At an interior edge
\(v\to t=S(v)\), compare the earlier-history debits before \(t\)
with the local ones in \(e_v\). Entry at \(t\) costs at most
\((1-a_t)p_t\), and therefore

\[
 p_v+J_v\le p_v-e_v+h_t(v)^2(p_t+J_t)
       \le \frac{h_t(v)^2}{t^2}\le\frac1{v^2}.        \tag{6}
\]

The last inequality is positive affine carry on the actual path.
If the record chain reaches cemetery inside \(N\), every future
boundary cost \(c\) is zero. Reverse causal induction gives zero
prices and reduced costs on that future active set, supplying the other
terminal case of (5).

At the first future active point \(v\) after \(r\), the full debit
from \(r\) is at most
\(h_v(r)^2(p_v+J_v)\le h_v(r)^2/v^2\le r^{-2}\).
Thus \(e_r\ge0\). With no future active point the assertion is
immediate. Finally, if \(S(r)\) is cemetery, the same zero-boundary
argument gives \(e_r=0\). Defining \(p_r=\alpha_re_r\) closes the
reverse induction for all selectors in (2).

## Exact dual optimum

For the primal stock (1), choose \(\alpha_r=1\) if \(U_r>0\) and
zero otherwise. All \(p_r\) and \(e_r-p_r\) are nonnegative.
For every feasible nonnegative stock \(V\), expand

\[
 K_N(V)+\sum_zp_zG_z(V)
 =c_0+\sum_zp_zk_z+\sum_r(e_r-p_r)V_r.
\]

Since \(G_z(V)\le0\), this proves
\(K_N(V)\ge c_0+\sum_zp_zk_z\). Upper retention bounds are not
needed for this dual inequality. At (1), a positive \(U_r\) has tight
payment and \(e_r=p_r\); a zero \(U_r\) has \(p_r=0\).
All complementary terms vanish, giving exact equality with the dual
bound. This proves complete escape optimality.

## Finite evidence and the open limit

For FULL, the independently reconstructed rational payment rows and
exact complementary dual certify:

| Boundary | Stock variables | Rational enclosure for the optimum |
| ---: | ---: | --- |
| 512 | 170 | \(0.00276151408954828<E_N<0.00276151408954831\) |
| 2048 | 682 | \(0.00289169701538330<E_N<0.00289169701538333\) |
| 8192 | 2730 | \(0.00009022019490189<E_N<0.00009022019490190\) |

These terminating decimals denote exact rational endpoints, not rounded
equalities. The checker constructs every stock and reverse price with
rational arithmetic and proves primal equals dual exactly. It checks all
544, 2766 and 11163 original-source columns, respectively; the two smaller
instances also explicitly expand all discounted source weights. Direct
integer paths establish that all tested active endpoints are noncyclic.
The raw forward-column comparison at 512 checks both LP and FULL.

The two first rows refute monotonicity of \(E_N\) without its original
tail. L7828 proves monotonicity of \(D_N=E_N+t_N\), whose zero limit
remains L7830. The theorem selects a finite allocation to study; it gives
no estimate uniform in the boundary or original cohort. It does not
optimize a fixed smaller source cohort or an endpoint-band objective.

The proof consumes noncyclic first hits, closure under active own-record
targets below \(N\), (3), actual clock composition, positive carry and
\(0<a_u\le1\). The minus control reverses the relevant own-slack
sign. The positive affine growing control satisfies the same price-budget
algebra but fails CUT for every \(Y\ge180\). Neither this theorem nor
its finite tests can replace the missing 3x+1 arithmetic decay estimate.
