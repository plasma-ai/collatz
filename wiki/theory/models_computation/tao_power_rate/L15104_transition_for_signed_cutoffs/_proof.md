---
name: theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_proof
desc: |
  Cancel the leading residue sign on each block of odd starts.
  Above the output cutoff replace the phase by the real path
  discount and sum the periodic remainder on odd sites.
tags: []
sources: []
created: 2026-12-25T02:32:53Z
updated: 2026-12-25T02:32:53Z
---

# theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_index|the signed cutoff transition]].
Write $g(x)=v_2(3x+1)$, $\alpha(x)=3x/(3x+1)$,
$h_n(u)=\sum_{i<n}g(S^iu)$ and
$$
 p_n(u)=\prod_{i<n}\alpha(S^iu)=\frac{3^n u}{2^{h_n(u)}S^n u}.
$$
Then $L_z^n$ transports along $S^n$ with multiplier $p_n(u)^z$.
At a site $y$ each gap $g\ge1$ gives at most one parent
$x=(2^g y-1)/3$. Its reciprocal is at most $6\cdot 2^{-g}/y$,
so $L_0 h\le6h$. This ensures absolute convergence at each site.

## The sign on an interval of starts

Put $\sigma(u)=(u\bmod3)-1$, using representatives $0,1,2$.
The sum of $3\cdot 2^{-g}$ over gaps with $2^g u\equiv1\bmod3$
is respectively $0,1,2$ on those three residues. Since
$\alpha(x)/x=3/(2^g u)$ for each parent and
$|\alpha(x)^z-\alpha(x)|\le(1+|z|)/(3x)$, we get
$$
 |D_z(u)|\le7/u,\qquad D_z(u)=\sigma(u)/u+O((1+|z|)/u^2).       \tag{3}
$$

Let $m\ge0$ be an integer, $I$ any interval in $[2^m,2^{m+1})$,
$b=\log_2(1+|z|)$ and $r=\max(0,\min(n,m-b))$. For every $P>0$,
$$
 \left\| L_z^n({\bf1}_I D_z)\right\|_1\ll_P(1+r)^{-P}.          \tag{4}
$$
The first bound of (3) suffices for bounded $r$. For large $r$
the second gives a total remainder $O(2^{b-m})$. Use the shortcut
$T(2v)=v$, $T(2v+1)=3v+2$, and let $J_n$ count odd departures
in its first $n$ steps. The pair $Z_n(u)=(T^n u,J_n(u))$
determines both $S^n u$ and $h_n(u)$. Indeed $h_n(u)\ge n$.
Halve the current site to its odd part to finish the $J_n(u)$
returns, then take $n-J_n(u)$ further returns. The additional
shortcut duration plus $n$ is $h_n(u)$.

Divide the odd $u=2v+1$ in $I$ into blocks of
$D=2^{\lfloor r/2\rfloor}$ consecutive positive indices $v$,
with fewer than $D$ left over. By
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
with step two, modulus three and $n\ge\log_2D$, the joint
law of $v\bmod3$ and $Z_n(u)$ differs from uniform times the
state law by $O_P(r^{-P})$ in first norm on each full block.
The size condition $6\le D^\delta$ holds for large $r$.
Thus the unweighted sums of $\sigma(u)$ by state have first
norm $O_P(D r^{-P})$ since the three signs sum to zero.

The multiplier $p_n(u)^z/u$ is $\lambda^z u^{z-1}$ with
$\lambda=3^n/(2^{h_n(u)}S^nu)$ determined by the state. In
each block with first start $u_0$ freeze $u^{z-1}$ at $u_0$.
If a state occurs at $u$, then throughout $u_0\le v\le u$ we have
$\lambda v\le p_n(u)\le1$. Thus $|\lambda^z u_0^{z-1}|\le2^{-m}$
and the derivative of $\lambda^z v^{z-1}$ has magnitude at most
$2^{b-2m}$ since $\Re z\ge0$. Over all blocks the error is
$O(D2^{b-m})$, and the leftover costs $O(D2^{-m})$. Both are
$O(2^{-r/2})$. The constant terms cost $O_P(r^{-P})$ in
total, proving (4).

## Crossing the two cutoffs

The difference $B_n(X)-P_Yd_n$ has two parts. The part on $y>Y$
uses only $u\le X$ with $u+1>Y(2/3)^n$ since
$Sv+1\le(3/2)(v+1)$. Thus $u>2^{n-1}$. The endpoints of
this range of starts differ by a factor at most $2(3/2)^n$,
so it meets $O(1+n)$ binary intervals. In applying (4) we
first sum over the interval of starts and then restrict the
output to $y>Y$.

The part on $y\le Y$ uses $u>X$. Up to $2^{8n}Y$ this also
meets $O(1+n)$ binary intervals, since $Y/X\le3^n$. In both
parts the indices $m$ satisfy $m-b\ge U-2$. To sum (4) take
$P=A+2$. The terms with $m-b<n$ sum to $O_A(U^{-A})$ by
summing $(1+r)^{-P}$ over consecutive values of $r$. The other terms
cost $O_A((1+n)^{1-P})$ and $U\le n+1$.

Finally set $Z=2^{8n}Y$. For each fixed $y\le Y$ and each
ordered word of $n$ positive gaps with sum $l$, at most one
$u$ can occur. For $u>Z$ the inequalities
$3^n u\le2^l y\le4^n u$ give
$$
 \frac1u\le\frac{4^n}{y}2^{-l/2}
                  \sqrt{\frac{y}{3^n Z}}.
$$
Summing $2^{-l/2}$ over words gives $(1+\sqrt2)^n$. Since
$\sum_{y\le Y}y^{-1/2}\le2\sqrt Y$, (3) bounds the remaining
cost by
$$
 14\left(\frac{4(1+\sqrt2)}{16\sqrt3}\right)^n.
$$
This proves the first bound in (1).

## The periodic tail

Writing $Wf(y)=\sum_{Sx=y}\alpha(x)f(x)$, conditioning on the
first independent gap gives
$$
 \Pi_{i+1}(y)=\sum_{g\ge1,\ 3\mid 2^g y-1}
          3\cdot2^{-g}\Pi_i((2^g y-1)/3).
$$
Thus $W^i h(y)=\Pi_i(y)/y$. Each $\Pi_i$ has period $3^i$,
mean one and values in $[0,2^i]$ by the definition and recurrence.
For $y>3^n$, $i=n,n+1$ and $S^i u=y$ we have
$2S^{i-j}u\ge (2/3)^j(y+1)$ for $1\le j\le i$. Therefore
$$
 0\le-\ln p_i(u)\le\sum_{j=1}^i\frac{2(3/2)^j}{3y}
                 \ll (3/2)^i/y\ll1.
$$
In particular $M_i=L_0^ih\ll W^ih$ there. The difference
$|p_i(u)^z-p_i(u)|$ is at most $(1+|z|)|\ln p_i(u)|$.
Summing over these sites, for $\nabla=\Pi_{n+1}-\Pi_n$ we get
$$
 \sum_{y>3^n}\left|d_n(y)-\frac{\nabla(y)}y\right|
 \ll(1+|z|)(3/2)^n
          \sum_{y>3^n}\frac{\Pi_n(y)+\Pi_{n+1}(y)}{y^2}
 \ll (1+|z|)2^{-n}\ll_A U^{-A}.                               \tag{5}
$$
Indeed each interval $(R,2R]$ for $R\ge3^n$ is covered by a
number of full periods whose total length is $O(R)$.

For completeness $a_n\ll_A(1+n)^{-A}$ follows from the
estimates above. At $z=0$ compare the first bound of (1) at
$X=3^n$ and at $X=7\cdot3^n$. The difference of the two
$B_n$ arrays costs $O_A((1+n)^{-A})$ by (4) on a bounded number
of binary intervals. Hence by (5) the sum of $|\nabla(y)|/y$
on the intervening odd sites has the same bound. These sites
sample every residue modulo $3^{n+1}$ once, so the sum is at
least $3a_n/7$. Also $\Pi_{n+1}(-1)\ge(3/2)\Pi_n(-1)>0$
by the first gap $g=1$, proving $a_n>0$.

## Norms down to exponent one

By (5) and the first bound of (1), $B_n(X)-P_{3^n}d_n$ differs
from $\mathbf{1}_{3^n<y\le Y}\nabla(y)/y$ by $O_A(U^{-A})$ in
first norm. The latter array has bounded supremum since the
periodic recursion applied $n$ times to $\Pi_1-\Pi_0=\sigma$
gives $|\nabla|\le2^n$. So does the former by the error bound.
Taking absolute values to the power $1+q$ costs a bounded
Lipschitz factor uniformly in $q$.

Set $R=3^n$, $f=|\nabla|^{1+q}$ and let $\bar f$ be its
mean over $3R$ residues. Sums of $f$ on odd sites of $(R,Z]$
differ from $(Z-R)\bar f/2$ by $O(R\bar f)$, by full periods
and one remainder. Partial summation gives
$$
 \sum_{R<y\le Y,\ y\ {\rm odd}}\frac{f(y)}{y^{1+q}}
   =\frac{\bar f R^{-q}}2\int_0^L e^{-qs}\,ds
                 +O(\bar f R^{-q}).
$$
Here $\bar f R^{-q}\le a_n$. For $q>0$ the integral is at most
$1/q$. For $0<w\le2^n$,
$$
 q^{-1}w|(w/R)^q-1|
 \le w|\ln(w/R)|\ll (1+n)w+\sqrt w .
$$
Average at $w=|\nabla|$, using zero at $w=0$. Cauchy–Schwarz
bounds the cost of replacing $\bar f R^{-q}$ by $a_n$ in the
main term by $O((1+n)a_n+\sqrt{a_n})$, rapidly decreasing in $n$.
At $q=0$ the coefficient is already $a_n$. This proves (1).
Since $0\le\ln X-L\le n\ln3$, the stated criterion follows.

## Components and site one

Take $z=0$ and first set $n=\lceil\log_3 X\rceil$. After grouping
by component, $B_n(X)$ gives exactly the sums of $D_0$ through
$X$. The grouping contracts the first norm. Apply (1) with
$Y=3^n$ and use
[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|the component estimate of L15020]]
with window length one to obtain the first assertion of (2).

Now let $n,X\to\infty$ independently. The sum over all sites
tends to $\kappa$ by the component estimate, since transport
preserves it and the densities sum to one. At site one, fix
$R\ge2$ and compare $B_n(X)$ and $B_n(R)$ by the first bound
of (1). Both approximate $d_n(1)$ there, so their difference
has upper limit in modulus $O_A((1+\ln R)^{-A})$. For fixed
$R$ the value $B_n(R)(1)$ eventually equals the sum of $D_0$
on starts through $R$ in the component of one, since $S1=1$.
This tends to $\kappa\rho$ as $R\to\infty$ by the first part
of (2). Subtracting proves the last limit.
