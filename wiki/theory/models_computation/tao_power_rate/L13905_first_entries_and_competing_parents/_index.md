---
name: theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents
desc: |
  First entries into a set with injective iterates have a
  summable power below one even with separate choices of
  clocks. Over all odd endpoints one can retain one parent
  per endpoint and bound the weight through the others.
tags: []
sources: []
id: L13905
statement: |
  Use the positive shortcut T(2v)=v, T(2v+1)=3v+2. Let
  S be odd return and H_n the shortcut time of n odd
  returns. Write I_b=[2^b,2^(b+1)) for integers b>=1.
  Fix .90679804<p<1. If each T^i is injective on Y, let
  B_y(b,D) be 2^(-b) times the number of x in I_b
  first entering Y at y with odd minus even departures
  D before entry, allowing entry at zero. Then
  sum_(y in Y) (sup_(b,D) sqrt(b) B_y(b,D))^p <<_p 1.
  There are eta>0 and one odd parent P(y) at each odd y
  having an S-parent (the cycle parent on cycles) as follows.
  Take integers b,n>=1, h>=0, A=2^(d+1)3^e with integers
  0<=d,e<=eta b and odd a. Group x in I_b congruent to a
  modulo A by S^n x=y and H_n(x)=h. Weight x by sqrt(b) A/x.
  For Sv=y let C(v) be the supremum over these parameters
  of the weight with S^(n-1)x=v and no earlier visit to y.
  Write C_y=sum_(Sv=y) C(v), F_y the same sum excluding P(y).
  Then sup_y C_y + sum_y (C_y F_y)^p + sum_(cyclic y) F_y^p
  <<_p 1. Allowing repeats, let E_y be the group weight with
  S^(n-1)x different from P(y). For t>0, sum_y (sup E_y)^p
  <<_p 1+t^(-p), taking groups of weight at least t at each y.
  For fixed epsilon>0, after possibly decreasing eta, there
  are c>0 and L_y>=0 with sum_y L_y^p <<_(p,epsilon) 1 and
  E_y<=L_y+O_(p,epsilon)(2^(-cb)) at all n>=(1/beta+epsilon)b,
  beta=2-log_2(3), without a group weight cutoff.
  Empty sums and suprema are zero. Use the finite-place rational
  Subspace Theorem and the integer vector checks of L13886.
  [map: shortcut T and odd returns S]
status: proved
tier: 0
depends_on: [L13814, L13822, L13886]
created: 2026-12-16T05:21:10Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_proof|_proof]]: Cut the path at two minima. Bound the mass for a given
duration by a short interval in the logarithm of the starting
value. Sum the contributions of smaller branches at mergers.

***

**One choice of last odd parent at each endpoint works
for all groups above a fixed weight, even if the clocks
and starting intervals are chosen separately.**

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. On
odd sites let $S$ be the next odd iterate, and $H_n(x)$
the number of shortcut steps in $n$ odd returns. Use binary
logarithms and write
$$
 \theta=\log 3,\qquad \beta=2-\theta,\qquad
 I_b=[2^b,2^{b+1})\cap\mathbb Z,\quad b=1,2,\ldots .
$$
Fix $0.90679804<p<1$.

## First entries

Let $Y$ consist of positive integers such that $T^i$ is
injective on $Y$ for each $i\ge0$. For example, take all
cycle sites and one forward path from each component with
no cycle. For $y\in Y$, let $B_y(b,D)$ be the fraction of
$I_b$ first entering $Y$ at $y$ with $D$ more odd than even
departures before entry. Allow entry at time zero. Then
$$
 \sum_{y\in Y}
 \left(\sup_{b,\ D\in\mathbb Z}\sqrt b\,B_y(b,D)\right)^p
       \ll_p 1.                                                 \tag{1}
$$
One can instead prescribe the excess through the first visit
to a further target at or after entry. The target too may be
chosen separately for each $y$. The excess on the path from
$y$ to that visit is fixed, so subtracting it gives a test
included in (1).

## Competing parents

For odd $y$ with a parent under $S$ choose one such $P(y)$,
using the parent on the cycle for a cycle site. There is a
choice and an $\eta>0$ depending only on $p$ for which the
following bounds hold. Take integers $n\ge1$, $h\ge0$ and
$0\le d,e\le\eta b$. For odd $a$ put $A=2^{d+1}3^e$ and
$$
 G_y=\{x\in I_b:x\equiv a\bmod A,\ S^n x=y,\ H_n(x)=h\}.
$$
Use weights $\sqrt b\,A/x$. For each $v$ with $Sv=y$ take
the supremum $C(v)$ of the weight in $G_y$ with $S^{n-1}x=v$
and $S^i x\ne y$ for $0\le i<n$. Each parent can use its own
$b,n,h,a,d,e$. Put
$$
 C_y=\sum_{Sv=y}C(v),\qquad F_y=\sum_{Sv=y,\ v\ne P(y)}C(v).
$$
Then
$$
 \sup_y C_y+\sum_y(C_y F_y)^p+
               \sum_{y\text{ on cycles}}F_y^p\ll_p1.           \tag{2}
$$
For a single group allow repeated visits and write
$$
 E_y=\sqrt b\sum_{\substack{x\in G_y\\S^{n-1}x\ne P(y)}} A/x .
$$
For $t>0$ take the supremum at each $y$ over groups of
total weight at least $t$. Empty sums and suprema are zero.
Allowing every $n\ge1$, we have
$$
                  \sum_y (\sup E_y)^p\ll_p 1+t^{-p}.            \tag{3}
$$
For each fixed $\epsilon>0$, one can also drop the weight
cutoff at $n\ge(1/\beta+\epsilon)b$ after possibly decreasing
$\eta$. There are $c>0$ and $L_y\ge0$ with
$\sum_y L_y^p\ll_{p,\epsilon}1$ such that
$$
                E_y\le L_y+O_{p,\epsilon}(2^{-cb}).             \tag{4}
$$
Discarding a heaviest parent separately in each group only
decreases the remaining weight. These estimates allow large
groups to keep arriving through the same parent. They give no
lower bound on the weight of the other branches.

The constants are ineffective. The estimates use the
finite-place rational Subspace Theorem and the integer vector
checks through [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]].
The proof uses the position estimate in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof (7)]]
for all four bounds. Only (4) also uses the estimate up to
the first tilted minimum in
[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822 (3)]].

## Roadmap

The first-entry estimates are proved with ineffective constants.
