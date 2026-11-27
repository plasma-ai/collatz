---
name: theory/models_computation/sparse_transport/L5193_progression_source_transfer/_proof
title: "L5193: Quantitative transport to a fixed source progression — proof"
desc: "A bounded-clock linear-height ancestor lift gives an all-horizon occupation comparison to one coupled boundary progression."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# L5193: Quantitative transport to a fixed source progression — proof

***

Let $T$ be the positive shortcut map. For odd $n$, factor
$n+1=2^k3^sv$ with $(v,6)=1$ and set $\pi(n)=(k+s,v)$; extend $\pi$
through the odd part. The canonical representative of $x=(j,v)$ is
$H_x=2^jv-1$ and its rank is $\rho(x)=2^jv$. Kill the absorbing state
$o=(1,1)$, and put

$$ Q(j,v)=\pi(\operatorname{oddpart}(3^jv-1)),\quad
 (Lf)(x)=\sum_{Qy=x}f(y),\quad w_N(f)=\sum_{t<N}L^tf. $$

The [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|exact quotient construction]]
identifies literal termination with quotient absorption. The operator $L$
contracts $\ell^1$, including on signed inputs.

## Every progression tail has bounded-clock linear-height ancestors

Fix a nonempty positive tail $P$ of a class modulo $2^\alpha3^\beta$,
where $\alpha,\beta\ge0$. Choose $A\in P$ beyond its cutoff. Set
$Z=T^\alpha A$, let $k$ be the odd count in this prefix, and put
$K=k+\beta$. For $y=A+2^\alpha s$, $s\ge0$, the same parity prefix
holds and

$$ T^\alpha y=Z+3^ks. \tag{1} $$

For a positive integer $n$ prime to three choose $g\ge1$ such that

$$ 2^gn\equiv1+3Z\pmod {3^{K+1}},\qquad
 z=(2^gn-1)/3\ge Z. \tag{2} $$

Such exponents exist: two generates the units modulo $3^{K+1}$, of order
$2\cdot3^K$. One proof is the induction
$v_3(4^{3^h}-1)=h+1$, obtained by binomial expansion; the order multiplies
by three at each lift. Now $z$ is a positive odd integer,
$z\equiv Z\pmod {3^K}$ and $T^gz=n$. Take
$s=(z-Z)/3^k$, a nonnegative multiple of $3^\beta$, in (1).
This constructs $y\in P$ with $T^{\alpha+g}y=n$.

The constants can be fixed before $n$. Put

$$
h_0=\max(1,\operatorname{bitlength}(3Z+1)),\quad
E=h_0+2\cdot3^K-1,\quad D=\alpha+E,\quad
C_P=A+1+2^{\alpha+E}.
$$

The interval $[h_0,E]$ contains a representative of every exponent class
in (2), and its lower endpoint guarantees $z\ge Z$. The chosen lift obeys

$$ T^dy=n\ (d\le D),\qquad y+1\le C_P n. \tag{3} $$

Indeed $y\le A+2^\alpha z/3^k\le A+2^{\alpha+E}n$.
Choose one such $y=y(n)$ deterministically. A fixed $y$ is assigned to
at most $D+1$ distinct targets: they are among $T^dy$, $0\le d\le D$.
The constants may be enormous in the progression modulus; no good joint
modulus-height bound is claimed.

Termination on $P$ consequently implies termination of every positive
three-unit. For a multiple of three, strip evens and take one odd step;
this reaches a three-unit. Thus termination on $P$ is equivalent to
termination of every positive integer. The proof applies to a positive
tail, not just to a full residue class. It does not apply to an infinite
intersection of changing congruences or an arbitrary exponential subset.

## Move a full-support source to one fixed coupled progression

Let $a(j,v)=2^{-j}v^{-2}=2^j/\rho(j,v)^2$ and introduce the auxiliary
full-support summable source $c(x)=\rho(x)^{-2}$. Fix any one progression
$P$ of original sources from
[[theory/models_computation/sparse_transport/L5188_injective_shadow_boundary/_index|L5188's fixed-parameter construction]].
Its sources are canonical with $j=2$, so
$a(\pi(y))=4/(y+1)^2$. Write $a_P$ for the restriction to these sources.
The class has modulus of the form $2^\alpha3^\beta$, so (3) applies.

For each canonical $H_x=\rho(x)-1$, set

$$ \eta(H_x)=\begin{cases}H_x,&3\nmid H_x,\\T(H_x),&3\mid H_x.\end{cases} $$

Canonical representatives are zero or one modulo three. In the first
case the target is one modulo three, and in the second it is two modulo
three. Each branch is injective, so $\eta$ is injective. It also satisfies
$\eta(H_x)<2\rho(x)$. Lift this unit to $y\in P$ using (3).
The quotient paths from $x$ and $\pi(y)$ meet after at most one and $D$
edges respectively: a literal prefix projects by counting completed
bursts, without counting intermediate members of a fiber as new edges.

Reassign the whole mass $c(x)$ to $\pi(y)$ and call the positive result
$r_P$. Let $G$ be the $c(x)$-weighted sum of the signed path difference
from $x$ and $\pi(y)$ to their meeting. A path prefix from $u$ to $z$
has coboundary $\delta_u-\delta_z$. All prefixes are absolutely summable
in $\ell^1$, and therefore

$$ c-r_P=(I-L)G,\qquad \|G\|_1\le(D+1)\|c\|_1. \tag{4} $$

The size bound $y+1\le2C_P\rho(x)$ gives
$c(x)\le C_P^2a(\pi(y))$. Target injectivity and bounded lift multiplicity
now imply

$$ 0\le r_P\le M a_P,\qquad M=(D+1)C_P^2. \tag{5} $$

Telescoping (4), using $\|f\|_2\le\|f\|_1$, gives for every $N$

$$ w_N(c)-w_N(r_P)=G-L^NG,\qquad
\|w_N(c)\|_2\le M\|w_N(a_P)\|_2+2(D+1)\|c\|_1. \tag{6} $$

This is an identity of full occupation vectors. Unequal-time mergers
and the synchronous diagonal are retained.

For the fixed progression parameters $p,q,r$ let $h=19+2p+q$ and
$b_P=L^ha_P$, the exact positive boundary source. Put
$P_P=\sum_{t<h}L^ta_P$. Positivity, including the case $N<h$, gives
$w_N(a_P)\le P_P+w_N(b_P)$ and $\|P_P\|_2\le h\|a_P\|_1$.
Consequently

$$ \boxed{\ \|w_N(c)\|_2\le M\|w_N(b_P)\|_2+B\ },\qquad
B=Mh\|a_P\|_1+2(D+1)\|c\|_1<\infty. \tag{QT}
$$

Both constants are independent of $N$. This constructs a comparison
from a positive source on every state to one fixed boundary progression;
it does not bound the latter's occupation. In particular $a/c=2^j$ is
unbounded, so no rate for $a$ follows from a uniform pointwise comparison
with $c$.

## Exact occupation equivalences

For any summable positive measure on a family of sources, its killed
occupation has squared norm $o(N)$ and total occupation in $c_0$ if and
only if every source in its support terminates. If a source of mass
$\gamma>0$ does not terminate, its diagonal alone gives energy at least
$\gamma^2N$. An eventual cycle of length $d$ gives an eventual lower
bound $\gamma^2(N-O(1))^2/d$; a simple ray has mass at least $\gamma$
at infinitely many points. The cycle makes total occupation infinite
on its cycle, and the ray prevents membership in $c_0$.

Conversely, a terminating killed path has no repeated state. The total
occupation of a finite source set has finite support, and the remaining
sup-norm contribution is at most the omitted source mass. This proves
$c_0$. Also Minkowski and dominated convergence give

$$ \frac{\|w_N(f)\|_2}{\sqrt N}
 \le\sum_y f(y)\sqrt{\frac{\min(N,\tau(y))}{N}}\longrightarrow0. $$

No finite mean stopping time is assumed. Applied to $b_P$, this criterion,
(QT), and the progression theorem make the boundary estimate equivalent
to full positive-integer convergence. Once convergence is known the same
criterion gives the brief's estimate for $a$. Neither equivalence supplies
that estimate.

A fixed-prefix lift has no intrinsic contraction. For example,
$T^3(3+24t)=4+27t$; lifting this target by that same prefix and the empty
suffix returns $3+24t$ exactly. New arithmetic input must pay the positive
boundary source, rather than repeatedly undoing its known prefix.

## Controls and verification

The ancestor mechanism also exists for the control maps with their own
prime moduli. It transports to the native cycles $5$ and $17,41$ for
$3x-1$, and $13$ and $17,27$ for $5x+1$, without eliminating their positive
atoms. Finite source prefixes and signed corrections cannot remove the
quadratic cycle or linear ray lower bounds. The norm consumer needs the
actual positive tail estimate.

The evidence directly constructs progression ancestors, replays literal
paths, and checks signed vector telescoping with all mergers. It is a
finite check of the formulas and controls; the universal statements above
are author-recorded proofs, with no independent review asserted.
