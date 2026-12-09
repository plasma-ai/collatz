---
name: theory/models_computation/L9542_record_power_cut/_proof
desc: "A bijective record decomposition, its power-cut supersolution criterion and sharp odd-spine obstruction to large cut exponents."
tags: []
sources: []
created: 2026-10-28T05:32:03Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/L9542_record_power_cut/_proof

Author-recorded proof; no independent verification is claimed.

## Exact record tree

Let $T(x)=x/2$ for even positive $x$ and $(3x+1)/2$ for odd $x$.
A strict sub-$y$ path has endpoint $y$ and every preceding value in
$[1,y-1]$. Its values are distinct: a repetition would force an earlier
occurrence of $y$. Include the length-zero path. Define

$$D(y)=\max m,\qquad K_{\beta,s}(y)=\sum\frac{\beta^m}{x^s},
\quad 0<\beta<1,\quad s>1,$$

over these literal paths, where $x$ is the source. Each source gives at
most one such path, so both expressions are finite.

Write $\mathcal R(r)=T^{\ell(r)}(r)>r$ for the first subsequent value
strictly above $r$, when one exists, and put
$P(y)=\{(r,\ell(r)):\mathcal R(r)=y\}$. In a nonempty strict sub-$y$
path, let $r$ be the unique maximum of the proper past. Its prefix is a
strict sub-$r$ path and its suffix is exactly the first-record excursion
from $r$. Conversely these paths concatenate. Therefore

$$K(y)=y^{-s}+\sum_{(r,\ell)\in P(y)}\beta^\ell K(r),\qquad
D(y)=\max\bigl(\{0\}\cup\{\ell+D(r):(r,\ell)\in P(y)\}\bigr).$$

The last step to a new record is odd and its input is at most $r$.
Consequently $(2y-1)/3\le r<y$. Every edge retains the full excursion time;
it is never replaced by a unit-time edge.

## Cutting at a power of the endpoint

Fix $0<\theta<1$, let $y>1$ and $M=\lfloor y^\theta\rfloor<y$.
Expand the record renewal until each branch first reaches a record
$r\le M$; branches that terminate earlier contribute only internal source
terms. Denote the boundary pairs $(r,\ell)$ by $B_\theta(y)$, with
$\ell$ the sum of actual edge times to the unchanged root $y$. Since
$\mathcal R$ is a partial function, different branches cannot contain the
same source. Every source in the finite tree occurs once. Thus

$$K(y)=A_y+\sum_{(r,\ell)\in B_\theta(y)}\beta^\ell K(r),\qquad
0\le A_y\le\sum_{z>M}z^{-s}\le\frac{M^{1-s}}{s-1}.$$

The boundary parent $r$ has next record $z>M$, so
$3r+1\ge2z\ge2M+2$. Hence

$$\left\lceil\frac{2M+1}{3}\right\rceil\le r\le M.$$

Assume, uniformly for every sufficiently large integer $y$,

$$Q_{\beta,t,\theta}(y)
=\sum_{(r,\ell)\in B_\theta(y)}\beta^\ell(y/r)^t\le\rho<1.$$

If $\theta(s-1)\ge t$, then $A_y\le c y^{-t}$ eventually, since
$M\ge y^\theta/2$ there. Choose $C_0\ge c/(1-\rho)$ and enlarge it to
cover the finitely many small endpoints. Strong induction, using $r<y$,
gives $K(y)\le(c+\rho C_0)y^{-t}\le C_0y^{-t}$. A condition imposed
only at a chosen subsequence of roots does not justify this induction
unless all required ancestor estimates are supplied too.

## Passage times forced by positive weights

Set $b=\log_2(1/\beta)$. Every nonnegative summand of $Q$ is at most
$\rho$, so contraction forces

$$\ell\ge\frac{t}{b}\log_2(y/r)+\frac{\log_2(1/\rho)}{b}.$$

Conversely, suppose that for fixed $\theta$ and constants $C'>C>0$,
every boundary pair at every sufficiently large integer root obeys
$\ell\ge C'\log_2(y/r)$. Choose $C<C''<C'$ and write
$\varepsilon=C'/C''-1>0$. Select

$$t>\frac{\theta}{(1-\theta)\varepsilon},\qquad
b=t/C'',\qquad \beta=2^{-b},\qquad s>1+t/\theta.$$

Then $b/t=1/C''<1/C$ and each summand is at most
$(y/r)^{-t\varepsilon}\le y^{-(1-\theta)t\varepsilon}$.
There are at most $M\le y^\theta$ distinct boundary sources, whence
$Q(y)\le y^{\theta-(1-\theta)t\varepsilon}\to0$.
This identifies the positive-cut mechanism with a uniform slow-passage
condition up to strict margins. It does not identify it with FAST for
one fixed start.

## Obstruction at and above the critical exponent

Put $L=\log_2(3)$ and $\alpha=L-1$. At root $y_h=3^h-1$ the inverse
record tree contains the all-odd chain

$$r_j=2^j3^{h-j}-1,\quad 0\le j\le h,\qquad T(r_j)=r_{j-1}.$$

Every edge is a first-record step. At $\theta=1/L$,
$\lfloor y_h^\theta\rfloor=2^h-1$: for $a=2^h$, convexity gives
$(a-1)^L<a^L-1<a^L$. Thus this branch first hits the cut at $j=h$.
For $\theta>1/L$ it hits at some $j_h\le h$, with $j_h\to\infty$
because any fixed $r_j/y_h$ stays bounded away from zero while
$y_h^\theta/y_h\to0$. In both cases

$$\frac{y_h}{r_{j_h}}
=\frac{3^h-1}{2^{j_h}3^{h-j_h}-1}>(3/2)^{j_h}.$$

If $t>b/\alpha$, the corresponding summand exceeds
$[\beta(3/2)^t]^{j_h}\to\infty$. Eventual contraction is impossible.
A cut with $\theta<1/L$, such as $1/2$, evades this family; no contraction
theorem for such a cut is asserted.

## Why a free positive CRT lift misses this regime

For any actual path of length $m$ from $x$ to $y$, the shifted one-step
growth bound gives $y+1\le(x+1)(3/2)^m$. If $x\ge2^m$, it follows that
$y+1\le(x+1)x^{L-1}\le2x^L$. If also $x\le y^\theta$ with
$\theta<1/L$, then $y<2y^{\theta L}$, hence

$$y<2^{1/(1-\theta L)}.$$

Thus at every larger cut endpoint the actual boundary source must satisfy
$0<x<2^m$. A prescribed parity word of length $m$ fixes its source modulo
$2^m$ (one new parity bit fixes one new binary source digit), so this $x$
is its least nonnegative residue. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Choosing a larger positive CRT lift of
that word cannot test the asymptotic cut. The missing theorem must control
small actual residues together with their record conditions.

## Integrality and controls

All nodes are actual positive integers in one deterministic orbit segment;
there is no choice of a new lift at a later edge. The renewal identities
also hold for other deterministic maps on positive integers. Their known
cycles do not appear as strict record paths. The coefficient-three
parent bound and the particular odd spine use the stated map. Neither
the identities nor the conditional contraction theorem exclude the native
$3x-1$ and $5x+1$ cycles without additional, unproved rate premises.
