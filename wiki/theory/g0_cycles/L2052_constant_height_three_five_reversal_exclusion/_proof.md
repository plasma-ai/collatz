---
name: theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/_proof
desc: "Proof of L2052: Constant-height positive integer sources with three or five reversals per half period are excluded using exact finite envelopes and L328."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/_proof

***

## Return and numerator envelope

Use L2051's block notation. For the slightly weaker normalization
$z_i=d_i/[b(B+1)/g]$, write $F=gc/B^2<1$ and $\beta=3^{2t}/2^{2a}$.
An ordinary positive integer source has $z_i\ge1$ and
$t+kH\le a<2t$. Its recurrence is

$$2^{A_i+A_{i+1}}z_{i+1}
 =3^{n_{i-1}+n_i}z_{i-1}+gcR_i.$$

It is enough to treat $H\ge21$, since L1082 excludes smaller positive heights.
Put $r=\log_2 3$, $s=a/t$, $x_i=n_i/t$, $y_i=A_i/t$, $h=H/t$.
Then $\sum x_i=1$, $\sum y_i=s>r$ and $y_i\ge x_i+h$.

## Three reversals

Direct substitution three times gives

$$z_i=\frac{gc}{\Delta}\left[
2^{a+A_{i+1}}R_{i-1}
+3^{t-n_i}2^{a-A_i}R_i
+3^{t+n_{i-1}}R_{i+1}\right].$$

Using $R_i<2^{A_i-H-n_i}3^{n_i}$,

$$(1-\beta)z_i<F\sum_{j=1}^3 2^{tE_{ij}},$$

where

$$\begin{aligned}
E_{i1}&=h-y_i+(r-1)x_{i-1},\\
E_{i2}&=h-x_i-(s-r),\\
E_{i3}&=h+y_{i+1}-x_{i+1}-rx_i-2(s-r).
\end{aligned}$$

Some row has all three entries at most $-7/135$. To prove it, let $q=11/27$.
If a largest $x_i$ is at least $q$, the block constraints, $h\le(s-1)/3$
and $r<8/5$ give respectively

$$E_{i1}\le-(2-r)x_i\le-22/135,$$
$$E_{i2}\le(r-1)/3-x_i\le-28/135,$$
$$E_{i3}\le r(1-x_i)-1-h\le-7/135.$$

Otherwise the two largest $x_i$ are each at least $8/27$. On both rows,
$E_{i1}\le-7/135$ and $E_{i2}\le-13/135$.
If $x_m$ is the smallest, the sum of their third entries is at most

$$h-3s+3r-1+rx_m\le(2r-4)/3<-4/15.$$

For the first of these inequalities, expand the two third entries and use
the omitted $y$ coordinate's bound $y\ge x+h$; the second uses
$x_m\le1/3$, $h\le(s-1)/3$ and $s\ge r$.
One of the two third entries is below $-2/15$. Thus a source would require

$$1-\beta<3F2^{-7t/135}. \tag{1}$$

For $H\ge21$, $t\ge64$ and $a\ge t+63$. For $64\le t<5000$ let
$q_t=\lfloor7t/135\rfloor$. Exact enumeration of the weaker condition

$$(2^{2a}-3^{2t})2^{q_t}<3\,2^{2a},\quad
3^t<2^a<4^t,\quad a\ge t+63$$

leaves only $(t,a)=(111,176),(147,233)$. The possible heights are respectively
$H=21$ and $21\le H\le28$. The sharper necessary condition

$$(2^{2a}-3^{2t})2^{q_t}B^2<3gc\,2^{2a}$$

fails in every case. Here $g=1$ at $(111,176)$, and at $(147,233)$ it equals
5 for $H=22,26$ and 1 otherwise. The evidence checks all those comparisons
as integers. The scan stops at the first failing $a$ only because its
left/right ratio is increasing in $a$.

## Five reversals

For arbitrary odd $k$, the chronological recurrence edges returning to index
$j$ are $i_q=j+1+2q\pmod k$, $0\le q<k$. Unrolling yields

$$(1-\beta)z_j<F\sum_{q<k}2^{tE_{jq}}, \tag{2}$$
$$E_{jq}=h-y_{i_q+1}+(r-1)x_{i_q}
+\sum_{\ell>q}\left[r(x_{i_\ell-1}+x_{i_\ell})-y_{i_\ell}-y_{i_\ell+1}\right].$$

Every coefficient of $r$ is nonnegative on this domain. Replace $r$ in
these expressions by $8/5$ and relax the domain to

$$x_i,y_i,h\ge0,\quad \sum x_i=1,\quad
79/50\le\sum y_i\le2,\quad x_i-y_i+h\le0. \tag{3}$$

The elementary window $79/50<r<8/5$ is certified by
$3^{50}>2^{79}$ and $3^5<2^8$.

For $k=5$, every point of (3) has a row $j$ with all $E_{jq}\le-6/125$.
This is the finite certificate portion of the proof. Select one entry in
each of the five rows. For each of the $5^5=3125$ selectors, introduce a
free variable $\epsilon$, add $-E_{j,q_j}+\epsilon\le0$, and minimize
$-\epsilon$. All other 11 variables are nonnegative. The seven base
inequalities are $\sum y\le2$, $-\sum y\le-79/50$ and
$x_i-y_i+h\le0$; the equality is $\sum x=1$.

The retained certificate supplies rational multipliers $u\le0$ for the
12 inequalities and a rational multiplier $v$ for the equality. If $A,b$
denote those inequalities, $e$ the equality row, and $c$ the objective,
the verifier checks

$$c-uA-ve\ge0\text{ on nonnegative variables},\qquad
(c-uA-ve)_\epsilon=0,\qquad ub+v\ge6/125.$$

These conditions imply $c\cdot x\ge ub+v$ for every feasible real point.
Every selector passes; the smallest certified bound is exactly $6/125$.
If every row had an entry greater than $-6/125$, choosing those entries
would contradict the associated certificate. This proves the row claim.
No optimization software is needed to replay it.

Equation (2) now makes an integer source require

$$1-\beta<5F2^{-6t/125}. \tag{4}$$

For $H\ge21$, $t\ge106$ and $a\ge t+105$. The weaker exact test

$$(2^{2a}-3^{2t})2^{\lfloor6t/125\rfloor}<5\,2^{2a}$$

has no pairs with $106\le t<5000$, $3^t<2^a<4^t$ and $a\ge t+105$.
The evidence checks the complete domain with the same monotonic stopping rule.

## Infinite tails and scope

L328 gives $a-tr>1/(360t^{133/10})$, hence
$1-\beta>\log2/(360t^{133/10})$ by $1-e^{-u}>u/2$ near zero and
monotonicity elsewhere. For $t\ge5000$ this exceeds both
$6\,2^{-7t/135}$ and $10\,2^{-6t/125}$, stronger than needed for
(1) and (4). With $\log2>69/100$, exact base comparisons are

$$2^{350000}69^{1350}>216000^{1350}5000^{17955},$$
$$2^{300000}69^{1250}>360000^{1250}5000^{16625}.$$

The logarithmic margins increase thereafter: their derivatives are
$(7/135)\log2-13.3/t$ and $(6/125)\log2-13.3/t$, both positive already
at 5000. This closes the tails.

The decisive lower bound $z_i\ge1$ comes from one ordinary integer orbit,
not from rational positivity. For forcing $d$ the recurrence has $dR_i$,
and the small-source product bound also changes. Multiplier five changes
the logarithm window. The literal signed and multiplier controls are
retained with L2050; none is excluded by these inequalities.

**External premise.** The tail consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective bound]]
$|\log_2 3-p/q|>1/(360q^{143/10})$. L328's normalization is independently
reviewed; Rhin's published source proof is consumed as published and is not
verified in the corpus. This argument inherits that qualification.


**Verification record.** Author-recorded proof and exact author checks; no independent review.
