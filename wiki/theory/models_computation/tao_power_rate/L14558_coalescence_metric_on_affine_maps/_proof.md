---
name: theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_proof
desc: |
  Agreement of two pairs at one date gives agreement of the
  third pair, so the failure probabilities are subadditive at
  every date. A change of variable reduces each pair to one
  pair of L14311, and one fair step gives the linear relations.
tags: []
sources:
  - "David Leen, Exact rates in Collatz synchronization, version 1, Proposition 2.1, Lemmas 2.2-2.4 and Theorem 7.2"
  - "David Leen, Late synchronization and the geometry of Collatz families, version 1, Theorem 9.4 and Corollary 9.5"
created: 2026-12-24T07:08:48Z
updated: 2026-12-24T09:24:30Z
---

# theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]].
The proof uses
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
for one pair at a time: its constant, its fair tail and its count
on the integers, and
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
for that count on a residue class. The maps $T$ and $J_j$ are
used on all integers, by the same formulas.

## 1. Agreement sets

For $\alpha=(a,I)$ in $M$ and an integer $u$ call
$a+J_j(\alpha(u))$ the *adjusted count* of $\alpha$ at date $j$.
For $\alpha,\beta\in M$ let $A_j(\alpha,\beta)$ be the set of
integers $u$ with $T^j\alpha(u)=T^j\beta(u)$ and equal adjusted
counts at date $j$. Then $\sigma_{\alpha,\beta}(u)$ is the least
$j$ with $u\in A_j(\alpha,\beta)$.

**Persistence.** $A_j(\alpha,\beta)\subseteq A_{j+1}(\alpha,\beta)$.
Equal sites have the same parity and the same image, and both
counts grow by that parity. So $\sigma_{\alpha,\beta}(u)\le m$
exactly when $u\in A_m(\alpha,\beta)$.

**Lifts.** For $j\le m$ the condition $u\in A_j(\alpha,\beta)$
depends only on $u$ modulo $2^m$. Replace $u$ by $u+2^mh$. Then
$\alpha(u)$ changes by $3^a2^mh$, so its first $m$ parities are
unchanged, and each step multiplies the change by $1/2$ or by
$3/2$. At date $j$ the site of $\alpha$ has changed by
$3^{a+J_j(\alpha(u))}2^{m-j}h$, and the site of $\beta$ by
$3^{b+J_j(\beta(u))}2^{m-j}h$. Neither adjusted count changes. At
equal adjusted counts the two changes are equal, so the equality
of the sites is kept or lost for $u$ and $u+2^mh$ together.

Hence $\Pr(\sigma_{\alpha,\beta}>m)$ for $u$ uniform modulo $2^m$
does not depend on the lifts, and it equals the proportion of
$u\notin A_m(\alpha,\beta)$ among any $2^m$ consecutive integers.

## 2. One pair of L14311

Let $a\le b$ and $\delta=(b-a,\ K-3^{b-a}I)$, so that
$\beta=\delta\circ\alpha$. Put $w=\alpha(u)$. Since $3^a$ is odd,
$w$ is uniform modulo $2^m$ when $u$ is. We have
$T^j\beta(u)=T^j\delta(w)$ and
$$
 \bigl(b+J_j(\beta(u))\bigr)-\bigl(a+J_j(\alpha(u))\bigr)
     =(b-a)+J_j(\delta(w))-J_j(w).
$$
The right side is the quantity $D_j$ of L14311 for the pair
$w,\ \delta(w)$. So $\sigma_{\alpha,\beta}(u)$ is the time $\tau$
of L14311 at $w$, and
$$
 \Pr(\sigma_{\alpha,\beta}>m)=\Pr_{\rm fair}(\tau>m)
 \quad\text{for the pair } (b-a,\ K-3^{b-a}I).                   \tag{3}
$$

**The definition (1).** Two readings of (1) exist only when
$a=b$. They are $L(0,k)$ and $L(0,-k)$ with $k=K-I$. For $k\ne0$
the pairs $u,\ u+k$ and $w,\ w-k$ with $w=u+k$ consist of the same
two paths in the other order. The second $D_j$ is the negative of
the first, and $w$ is uniform modulo $2^m$ when $u$ is. By L14311
(1), $L$ is the limit of the fair mean of $|D_m|$. Hence
$L(0,k)=L(0,-k)$ and $d$ is well defined.

**Clause (c).** For $\alpha\ne\beta$ the pair in (3) is not
$(0,0)$. L14311 (1) and equation (3) above give
$\sqrt m\,\Pr(\sigma_{\alpha,\beta}>m)\to2d(\alpha,\beta)/\sqrt\pi$.
The left side is symmetric in $\alpha,\beta$, as it must be.

## 3. The metric

By (1), $d$ is symmetric and $d(\alpha,\alpha)=L(0,0)=0$. For
$\alpha\ne\beta$ the pair in (1) is not $(0,0)$, and L14311 gives
$L>0$ there. It remains to prove the triangle inequality.

Let $\alpha,\beta,\eta\in M$ and let $m\ge0$. If
$u\in A_m(\alpha,\beta)\cap A_m(\beta,\eta)$, then at date $m$
the three sites are equal and the three adjusted counts are equal,
so $u\in A_m(\alpha,\eta)$. Therefore, for $u$ uniform modulo
$2^m$,
$$
 \Pr(\sigma_{\alpha,\eta}>m)\le
 \Pr(\sigma_{\alpha,\beta}>m)+\Pr(\sigma_{\beta,\eta}>m).       \tag{4}
$$
If two of the three maps are equal, the triangle inequality is
clear from symmetry and $d(\alpha,\alpha)=0$. Otherwise multiply
(4) by $\sqrt m$ and let $m\to\infty$. Clause (c) gives
$d(\alpha,\eta)\le d(\alpha,\beta)+d(\beta,\eta)$. So $d$ is a
metric.

**Cuts.** Fix a finite $S\subseteq M$, a date $m$ and an integer
$u$. On $S$ the relation $u\in A_m(\alpha,\beta)$ is an
equivalence relation: it is reflexive and symmetric, and the
implication before (4) is transitivity. If $\alpha,\beta$ lie in
different classes, exactly two classes $P$ contain one of them. So
$$
 \mathbf 1[u\notin A_m(\alpha,\beta)]
     =\tfrac12\sum_{P\ \mathrm{a\ class}}\delta_P(\alpha,\beta)
 \qquad(\alpha,\beta\in S),
$$
and both sides vanish when $\alpha,\beta$ are in one class.
Average over $u$ modulo $2^m$:
$$
 \Pr(\sigma_{\alpha,\beta}>m)
   =\sum_{P\subseteq S}\lambda_m(P)\,\delta_P(\alpha,\beta),
 \qquad \lambda_m(P)=\tfrac12\Pr(P\text{ is a class})\ge0 .   \tag{4a}
$$
The nonnegative combinations of the finitely many $\delta_P$ form
a closed cone of functions on $S\times S$. Multiply (4a) by
$\sqrt{\pi m}/2$ and let $m\to\infty$. By (c) the left side tends
to $d(\alpha,\beta)$ for $\alpha\ne\beta$, and it is zero for
$\alpha=\beta$. So the restriction of $d$ to $S$ lies in the cone.

For one cut and numbers $b_\alpha$, $\alpha\in S$, with
$t=\sum_{\alpha\in P}b_\alpha$ and $b=\sum_{\alpha\in S}b_\alpha$,
$$
 \sum_{\alpha,\beta\in S}b_\alpha b_\beta\,\delta_P(\alpha,\beta)=2t(b-t).
$$
This is $-2t^2\le0$ when $b=0$, and $2t(1-t)\le0$ when $b=1$ and
the $b_\alpha$ are integers. The two inequalities of (a) follow
for $d$ by linearity. This proves (a).

For (2) take the identity, $\delta_1=(a,I)$ and
$\delta_2\circ\delta_1$ with $\delta_2=(b,K)$. Then
$\delta_2\circ\delta_1=(a+b,\ 3^bI+K)$, and the three distances
are $L(a,I)$, $L(b,K)$ and $L(a+b,3^bI+K)$ by (1).

**Clause (b).** If $\deg\alpha\le\deg\beta$ and
$\beta=\delta\circ\alpha$, then
$\beta\circ\eta=\delta\circ(\alpha\circ\eta)$ and
$\deg(\alpha\circ\eta)\le\deg(\beta\circ\eta)$. So (1) gives
the same value $L(\delta)$ for both pairs.

## 4. The lower bounds

Fix $(a,I)\ne(0,0)$ and use the pair $u,\ v=3^au+I$ with $D_j$
and $\tau$ as in L14311. Section 1 of its proof shows that $D_j$
is a martingale on fair bits with steps in $\{-1,0,1\}$, zero
from $\tau$ onward. A step cannot cross zero. So the mean of
$|D_{j+1}|-|D_j|$ is the probability that $D_j=0$ and
$D_{j+1}\ne0$, and
$$
 \mathbb E_{\rm fair}|D_m|
     =a+\sum_{0\le j<m}\Pr_{\rm fair}(D_j=0,\ D_{j+1}\ne0).       \tag{5}
$$
The events for $j<m$ depend on $u$ modulo $2^{j+1}$ only, so (5)
is the same at every fair experiment of length at least $m$. The
right side is nondecreasing in $m$, and its limit is $L(a,I)$ by
L14311 (1). Thus $L(a,I)\ge\mathbb E_{\rm fair}|D_m|\ge a$ for
every $m$.

If $a=0$, then $I\ne0$. While the two parities agree the
difference of the sites is multiplied by $1/2$ or $3/2$. It is
odd at date $\nu_2(I)$, and the next step breaks the tie. So one
term of (5) equals one, and $L(0,I)\ge1$. With (1) this gives
$d(\alpha,\beta)\ge\max(1,|a-b|)$.

At $(a,I)=(0,1)$ and $m=16$ the evidence program computes the
left side of (5) by enumerating $u$ modulo $2^{16}$. The exact
value is $3473/2048$, which is at least $27/16$. This proves (d).

## 5. One fair step

Fix $(a,I)\ne(0,0)$, a length $m\ge1$ and $u=2w+e$ with
$e\in\{0,1\}$, and put $v=3^au+I$. Then $w$ is uniform modulo
$2^{m-1}$ for each $e$.

* $I$ even, $e=0$. Both sites are even. $T(u)=w$ and
  $T(v)=3^aw+I/2$.
* $I$ even, $e=1$. Both sites are odd. $T(u)=3w+2=:y$ and
  $T(v)=3^{a+1}w+(3^{a+1}+3I+1)/2=3^ay+(3I+1-3^a)/2$.
* $I$ odd, $e=0$. Only $v$ is odd. $T(u)=w$ and
  $T(v)=3^{a+1}w+(3I+1)/2$.
* $I$ odd, $e=1$, $a\ge1$. Only $u$ is odd. $T(u)=3w+2=:y$ and
  $T(v)=3^aw+(3^a+I)/2=3^{a-1}y+(I-3^{a-1})/2$.
* $I$ odd, $e=1$, $a=0$. Only $u$ is odd. $T(v)=w+(1+I)/2=:y$
  and $T(u)=3w+2=3y+(1-3I)/2$.

In every case the two sites after the step are $y$ and
$3^{a'}y+I'$ for the pair $(a',I')$ in the statement, and $y$ is
uniform modulo $2^{m-1}$ because it is $w$, $3w+2$ or a
translate of $w$. The count gap of the new pair at its date
$m-1$ equals $D_m$ in the first four cases, since $a'=D_1$. In
the last case the two paths are exchanged, $a'=1=-D_1$, and the
new gap is $-D_m$. If $(a',I')=(0,0)$ the two paths have met and
both gaps stay zero. Hence
$$
 \mathbb E_{\rm fair}|D_m|(a,I)
   =\tfrac12\,\mathbb E_{\rm fair}|D_{m-1}|(a'_0,I'_0)
   +\tfrac12\,\mathbb E_{\rm fair}|D_{m-1}|(a'_1,I'_1),            \tag{6}
$$
where the mean at $(0,0)$ is zero. Let $m\to\infty$ and use
L14311 (1) to get (e).

## 6. The count on the integers

Let $\alpha\ne\beta$ and $a\le b$, exchanging the two maps
otherwise, and let $\delta$ be as in Section 2. For an integer
$n$ put $w=\alpha(n)=3^an+I$. Then $\sigma_{\alpha,\beta}(n)$ is
the time $\tau$ of L14311 for the pair $w,\ \delta(w)$, and
$\beta(n)=\delta(w)$. As $n$ runs over $1,\ldots,X$ with
$\alpha(n),\beta(n)>0$, the integer $w$ runs over the positive
integers at most $Y=3^aX+I$ in the class of $I$ modulo $3^a$ with
$\delta(w)>0$, except for at most $|I|+1$ of them.

If $a=0$ the class is all integers and L14311 (2) applies as it
stands. If $a\ge1$, L14401 gives the same asymptotic for the
probability of permanent failure on one class modulo $3^a$: at
fixed parameters its $P=\operatorname{erf}(L\sqrt{\gamma/\log_2Y})$
is asymptotic to $2L\sqrt{\gamma/(\pi\log_2Y)}$. That part of
L14401 does not use the Subspace Theorem. The class has $X+O(1)$
members up to $Y$,
and $\log_2Y=\log_2X+O(1)$. So the number of $n$ with
$\sigma_{\alpha,\beta}=\infty$ is
$$
 \bigl(2L(\delta)+o(1)\bigr)\sqrt{\frac{\gamma}{\pi\log_2 X}}\,X ,
$$
and $L(\delta)=d(\alpha,\beta)$. This proves (f).
