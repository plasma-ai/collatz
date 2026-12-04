---
name: theory/models_computation/pair_trace/L10717_native_near_unit_certificates/_proof
desc: "Under infinite native realization, positive ordered rows reach the unit floor below the center and approach price one from above."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:50:00Z
---

# theory/models_computation/pair_trace/L10717_native_near_unit_certificates/_proof

***

## Native words and positive flow rows

The three carry alphabets arise respectively from shortcut words
`110/101`, `1110110/1101110`, and `11110111000/11110110100`.
Their parameters satisfy $P>Q$, $Q=2^q$, $P^2<Q^3$ and
$d_2=v_2(C_1-C_0)<q$. Let $r=Q/P$. The hypothesis implies
$x_h=r^{-h}\theta_h$, where
$\theta_h=m+\sum_{j<h}C_jr^j/P\uparrow Z$ and
$m\le\theta_h\le Z\le m+C_{\max}/(P-Q)$.

For fixed $M$, use the graph of length-$M$ carry states and the
length-$(M+1)$ edges that occur infinitely often. After a finite time,
the actual walk stays in a strongly connected graph $G$, and every edge
of $G$ has a representative before $h$. Strong connectivity follows by
following the actual walk between any two recurrent states after the last
occurrence of a transient edge. Retain one earlier representative for each
edge. Write $v=(C_0,\ldots,C_{M-1})$ for its vector, and attach
$K(v,w)=Pv-Qw$ to an edge.

An eventually periodic continuation from the actual state $v_h$ has
occupancies $t_e=P^{-1}\sum_{n:e_n=e}r^n$. These nonnegative rationals
satisfy $\sum_e t_eK(e)=v_h$. If the transient and period lengths are
$a_0,b_0$, a common denominator is
$d=P^{a_0}(P^{b_0}-Q^{b_0})$, which is odd. Placing $d t_e$ at
the earlier edge representatives gives integers $A_j\ge0$ and

$$
\sum_{j<h}A_j(PC_{i+j}-QC_{i+j+1})=dC_{i+h}\quad(i<M).
$$

The row

$$
f=(-PA_0,QA_0-PA_1,\ldots,QA_{h-2}-PA_{h-1},d+QA_{h-1})
$$

kills those $M$ carry rows and has exact value
$W=dx_h+S>0$, $S=\sum A_jC_j$. For $j<h$ its multiplier-weighted
prefix sums are $\sum_{\ell\le j}f_\ell r^{-\ell}=-PA_jr^{-j}\le0$,
and its total is $d r^{-h}>0$. The terminal charge $dx_h$ is essential.
Its pole $\gamma=S/d$ is the discounted value of the chosen continuation;
the continuation constructs a row and is not substituted for the actual
future. Reducing $S/d=s/t$ removes only an odd factor, so the corresponding
row remains an odd-denominator row with value $tx_h+s$.

## Optimal potential and the first departure

The minimum discounted value on $G$ is the unique bounded solution

$$
\gamma(v)=C(v)/P+r\min_{v\to w}\gamma(w).                 \tag{1}
$$

Finite-horizon minima starting at zero increase and are bounded by
$C_{\max}/(P-Q)$. The remaining tail is at most that bound times $r^n$,
so they converge uniformly. The limit solves (1). Two solutions differ
in sup norm by at most $r$ times that norm, proving uniqueness. Choosing
a minimizing successor at each vertex gives an eventually periodic path;
its geometric value solves the selected equations and equals $\gamma$.
Thus all values are positive rational numbers with odd denominator.

Distinct length-$M$ states have different poles. To see this without a
coding premise, expand a pole 2-adically as
$\sum_{j\ge0}C_jQ^j/P^{j+1}$. If two carry words first differ at $\ell<M$,
their difference has valuation $q\ell+d_2<qM$; all later terms have larger
valuation. Distinct successors at a branch therefore have unequal values,
so the minimizing successor is unique. Write
$\ell(v,w)=C(v)/P+r\gamma(w)-\gamma(v)$ and let $\delta>0$ be the
minimum positive slack among nonminimizing edges.

If $G$ is a deterministic cycle, the actual tail is periodic. Its positive
rational pole $s/t$ gives $Q^n\mid tx_h+s>0$ for arbitrarily large $n$,
a contradiction. The same argument excludes following any eventually
periodic minimizing path forever. Thus in the remaining case $G$ branches,
and the first actual nonminimal edge at time $h+L$ has finite $L$.
For $\Gamma_h=r^{-h}(Z-\theta_h)$ the slack identity is

$$
\Gamma_h-\gamma(v_h)
 =\sum_{j\ge0}r^j\ell(v_{h+j},v_{h+j+1})\ge\delta r^L.
$$

The actual source agrees with the optimal pole for at least $L$ carry
positions. Writing that pole $s/t$ in lowest terms gives
$Q^L\mid tx_h+s$ and $0<Q^L\le tx_h+s$. This uses the same ordinary
positive integer; the negative rational pole instead has zero value.
Since $\beta=\log_Q(P/Q)<1/2$,

$$
\Gamma_h-\gamma(v_h)\ge\delta(tx_h+s)^{-\beta}
                       \ge\delta/\sqrt{tx_h+s}.           \tag{2}
$$

## Two poles with all actual phase bits paid

Follow the minimizing path to its first branching vertex, at distance
$j$. Such a vertex occurs within $|G|$ steps: a deterministic closed cycle
inside a strongly connected graph would be the whole graph. Take its
other edge and thereafter follow minimizing successors. The alternative
pole $\gamma_{\rm alt}>\gamma$ first differs in carry position
$\ell=M+j$, whence

$$
v_2(\gamma_{\rm alt}-\gamma)=q\ell+d_2=:R.                \tag{3}
$$

Every path from $v_h$ shares the forced carry prefix before this branch.
Both possible next carries agree modulo $2^{d_2}$. Consequently the
actual $x_h$ has the same residue as both negative poles through all $R$
bits. This is an assertion using the actual future's common phase; the
$M$ carry equations alone provide only $qM$ bits. The possible $R$ are
bounded because the graph is fixed.

Set $\Delta=\gamma_{\rm alt}-\gamma>0$. Choose the smallest positive
odd integer $K$ such that
$\Delta/K<\delta/(2\sqrt{tx_h+s})$, and put
$\gamma_+=\gamma+\Delta/K$. This is a nonnegative rational mixture of
the two flows. Its denominators are odd; (3) keeps its exact valuation.
Since $K\le2\Delta\sqrt{tx_h+s}/\delta+2$, finite graph bounds imply
$\Delta/K\ge c/\sqrt{x_h+1}$ for a constant $c>0$.
Equation (2) yields

$$
J_-:=\theta_h+r^h\gamma
 < J_+:=\theta_h+r^h\gamma_+ < Z.                         \tag{4}
$$

## Saturation at the unit value

Apply [[theory/models_computation/pair_trace/L10716_localized_source_saturation/_index|L10716 to these two actual-phase source forms]],
using $D_h=Q^h2^R$. The interval of available leading coefficients has width

$$
D_h(1/J_--1/J_+)
 \ge c'Q^hr^h/\sqrt{x_h+1}
 \ge c''(Q^{5/2}/P^{3/2})^h\longrightarrow\infty.
$$

Here $x_h\le Zr^{-h}$, the constants depend on $m,G$, and
$P^2<Q^3$ makes the last base exceed $Q^{1/4}>1$.
For all sufficiently large $h$, the interval contains an odd integer $a$.
Then $b=D_h-am\ge0$, $\gcd(a,b)=1$, and odd clearing supplies the claimed
integer row with full primitive source pair $(a,b)$. All $qh+R$ bits remain.

Finally $J=D_h/a\in[J_-,J_+]$ satisfies $m\le J<Z$ and
$0<Z-J\le r^hC_{\max}/(P-Q)$. Dividing by $J\ge m$ proves

$$
1<\frac{aZ}{D_h}\le1+\frac{C_{\max}r^h}{m(P-Q)}.
$$

The approach is from above. This proves neither the strict inequality
$aZ<D_h$ nor exclusion of arbitrary switching. Its hypotheses would already
force divergence; no infinite positive native realizer is supplied.
